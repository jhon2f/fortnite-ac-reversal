# Devirtualized pseudocode — chain bdll_1803d4fef

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d4fef` |
| seed | `0x19a0c4e6136ffac6` |
| insns_emulated | `4000` |
| expected_insns | `1052` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbd44e96d98a8f1ca` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2000 |
| raw mem_writes | 6098 |
| stmts after lifting | 4718 |
| constant-only writes before fold | 2612 |
| constant-only writes after fold  | 2612 |
| byte-stores coalesced | 263 |
| stmts killed by DCE | 2048 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.61 |

## Final register state (meta.final_regs)

```
   rax = 0x4cfc2be1d4a032e2
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xbd44e96d98a8f1cc
```

## CSE common sub-expressions

```
    t1 = (v4567 ^ v4563)
    t2 = (v4569 * v4563)
    t3 = (v4580 >> 0x3c)
    t4 = (v4589 >> 0x20)
    t5 = (v4591 >> (zext<64>(extract<7:0>(v4582)) & 0x3f))
    t6 = (v4607 ^ v4605)
    t7 = (v4609 * v4605)
    t8 = (v4620 >> 0x3c)
    t9 = (v4629 >> 0x20)
   t10 = (v4631 >> (zext<64>(extract<7:0>(v4622)) & 0x3f))
   t11 = (v4598 ^ v4576)
   t12 = (v4645 * v4563)
   t13 = (v4638 ^ v4616)
   t14 = (v4656 * v4605)
   t15 = (v4669 ^ v4667)
   t16 = (v4671 * v4667)
   t17 = (v4682 >> 0x3c)
   t18 = (v4691 >> 0x20)
   t19 = (v4693 >> (zext<64>(extract<7:0>(v4684)) & 0x3f))
   t20 = (v4700 ^ v4678)
   t21 = (v4707 * v4667)
   t22 = (v4714 ^ v4652)
   t23 = (v4727 ^ v4725)
   t24 = (v4729 * v4725)
   t25 = (v4740 >> 0x3c)
   t26 = (v4749 >> 0x20)
   t27 = (v4751 >> (zext<64>(extract<7:0>(v4742)) & 0x3f))
   t28 = (v4765 ^ v4718)
   t29 = (v4758 ^ v4736)
   t30 = (v4774 * v4725)
   t31 = (v4781 ^ v4652)
   t32 = (v4792 ^ v4785)
   t33 = (v4663 ^ v4652)
   t34 = (v4819 + v4801)
   t35 = (v4794 | v4767)
   t36 = concat(0x0, ((v4841 == 1) ? 0x1 : 0x0))
   t37 = (v4847 ^ v4845)
   t38 = (v4849 * v4845)
   t39 = (v4860 >> 0x3c)
   t40 = (v4869 >> 0x20)
   t41 = (v4871 >> (zext<64>(extract<7:0>(v4862)) & 0x3f))
   t42 = (v4878 ^ v4856)
   t43 = (v4885 * v4845)
   t44 = (v4892 ^ v4652)
   t45 = concat(0x0, ((v4918 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4941)
   t47 = (v4821 * v4949)
   t48 = (v5175 - v5147)
   t49 = concat(extract<63:8>(v4949), 0x0)
   t50 = (v5185 + v5147)
   t51 = (v5374 - v5381)
   t52 = (v5397 + v5389)
   t53 = (v5702 - v5451)
   t54 = (v5816 ^ v5812)
   t55 = (v5818 * v5812)
   t56 = (v5829 >> 0x3c)
   t57 = (v5838 >> 0x20)
   t58 = (v5840 >> (zext<64>(extract<7:0>(v5831)) & 0x3f))
   t59 = (v5847 ^ v5825)
   t60 = (v5874 * v5812)
   t61 = (v5887 ^ v5885)
   t62 = (v5889 * v5885)
   t63 = (v5900 >> 0x3c)
   t64 = (v5909 >> 0x20)
   t65 = (v5911 >> (zext<64>(extract<7:0>(v5902)) & 0x3f))
   t66 = (v5918 ^ v5896)
   t67 = (v5925 * v5885)
   t68 = (v5932 ^ v5881)
   t69 = (v5943 ^ v5936)
   t70 = (v5954 ^ v5952)
   t71 = (v5956 * v5952)
   t72 = (v5967 >> 0x3c)
   t73 = (v5976 >> 0x20)
   t74 = (v5978 >> (zext<64>(extract<7:0>(v5969)) & 0x3f))
   t75 = (v5985 ^ v5963)
   t76 = (v5992 * v5952)
   t77 = (v5999 ^ v5881)
   t78 = (v6012 ^ v6010)
   t79 = (v6014 * v6010)
   t80 = (v6025 >> 0x3c)
   t81 = (v6034 >> 0x20)
   t82 = (v6036 >> (zext<64>(extract<7:0>(v6027)) & 0x3f))
   t83 = (v6050 ^ v6003)
   t84 = (v6052 | v5945)
   t85 = (v6043 ^ v6021)
   t86 = (v6066 * v6010)
   t87 = (v6073 ^ v5881)
   t88 = (v6084 ^ v6077)
   t89 = (v6093 - v5451)
   t90 = (v6103 + v6111)
   t91 = (v6146 - v6138)
   t92 = (v6086 | v6059)
   t93 = concat(0x0, ((v6167 == 1) ? 0x1 : 0x0))
   t94 = (v6184 ^ v6182)
   t95 = (v6186 * v6182)
   t96 = (v6197 >> 0x3c)
   t97 = (v6206 >> 0x20)
   t98 = (v6208 >> (zext<64>(extract<7:0>(v6199)) & 0x3f))
   t99 = (v6215 ^ v6193)
  t100 = (v6222 * v6182)
  t101 = (v6229 ^ v5881)
  t102 = (v6251 - v5451)
  t103 = (v6285 + v6277)
  t104 = (v6138 + v3906)
  t105 = (v6303 + v6326)
  t106 = (v6363 - v6361)
  t107 = (v6414 - v6361)
  t108 = (v6577 - v6570)
  t109 = (v6579 + v6587)
  t110 = concat(extract<63:8>(v6872), 0x0)
  t111 = (v7056 - v7054)
  t112 = (v7089 + v4801)
  t113 = (v7111 * v7113)
  t114 = (v7091 * v7113)
  t115 = (v7125 * v7113)
  t116 = (v7148 * v7113)
  t117 = (v7113 * v7101)
  t118 = (v7158 * v7154)
  t119 = (v7160 + v7103)
  t120 = (v7172 * v7154)
  t121 = (v7227 - v7225)
  t122 = zext<?>(v7262)
  t123 = (v7263 ^ v7191)
  t124 = (v7107 - v7115)
  t125 = (v7267 + v7283)
  t126 = (v7283 - v7301)
  t127 = (v7347 + v7174)
  t128 = (v7164 + v7359)
  t129 = (v7174 - v7359)
  t130 = (v7381 + v7371)
  t131 = (v7446 - v7444)
  t132 = (v7516 - v7514)
  t133 = (v7551 - v7549)
  t134 = (v7586 + v7305)
  t135 = zext<?>(v7598)
  t136 = (v7599 + v7305)
  t137 = (v7301 + v7115)
  t138 = (v7663 + v7655)
  t139 = (v7744 - v7119)
  t140 = (v7746 + v7754)
  t141 = -(v7119)
  t142 = (v7778 - v7776)
  t143 = (v7794 + v7786)
  t144 = (v7119 + v7776)
  t145 = (v7820 + v7812)
  t146 = (v7874 + v6233)
  t147 = (v7936 + v7150)
  t148 = (v7150 - v7946)
  t149 = (v7958 + v7950)
  t150 = (v7992 + v7984)
  t151 = (v8006 + v7888)
  t152 = (v8008 + v7946)
  t153 = (v8048 + v8040)
  t154 = (v8050 + v6336)
  t155 = zext<?>(v9510)
  t156 = (v9515 ^ v9513)
  t157 = (v9517 * v9513)
  t158 = (v9528 >> 0x3c)
  t159 = (v9537 >> 0x20)
  t160 = (v9539 >> (zext<64>(extract<7:0>(v9530)) & 0x3f))
  t161 = (v9546 ^ v9524)
  t162 = (v9560 * v9513)
  t163 = (v9573 ^ v9571)
  t164 = (v9575 * v9571)
  t165 = (v9586 >> 0x3c)
  t166 = (v9595 >> 0x20)
  t167 = (v9597 >> (zext<64>(extract<7:0>(v9588)) & 0x3f))
  t168 = (v9604 ^ v9582)
  t169 = (v9611 * v9571)
  t170 = (v9567 ^ v9618)
  t171 = (v9629 ^ v9622)
  t172 = (v9640 ^ v9638)
  t173 = (v9653 * v9638)
  t174 = (v9664 >> 0x3c)
  t175 = (v9673 >> 0x20)
  t176 = (v9675 >> (zext<64>(extract<7:0>(v9666)) & 0x3f))
  t177 = (v9682 ^ v9660)
  t178 = (v9689 * v9638)
  t179 = (v9696 ^ v9618)
  t180 = (v9718 ^ v9700)
  t181 = (v9720 | v9631)
  t182 = concat(0x0, ((v9759 == 1) ? 0x1 : 0x0))
  t183 = (v9511 ^ v9763)
  t184 = (v9765 * v9763)
  t185 = (v9776 >> 0x3c)
  t186 = (v9785 >> 0x20)
  t187 = (v9787 >> (zext<64>(extract<7:0>(v9778)) & 0x3f))
  t188 = (v9794 ^ v9772)
  t189 = (v9801 * v9763)
  t190 = (v9808 ^ v9618)
  t191 = concat(0x0, ((v9827 == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v9833)
  t193 = (v9729 * v9834)
  t194 = (v9852 + v9739)
  t195 = (v9881 - v9866)
  t196 = (v9897 + v9889)
  t197 = (v9866 + v9737)
  t198 = (v10352 * v10370)
  t199 = (v10372 + v10362)
  t200 = (v10360 + v10409)
  t201 = (v10401 - v10409)
  t202 = (v10429 + v10421)
  t203 = (v10535 * v10370)
  t204 = (v10648 - v10635)
  t205 = (v10672 ^ v10668)
  t206 = (v10674 * v10668)
  t207 = (v10685 >> 0x3c)
  t208 = (v10694 >> 0x20)
  t209 = (v10696 >> (zext<64>(extract<7:0>(v10687)) & 0x3f))
  t210 = (v10712 ^ v10710)
  t211 = (v10714 * v10710)
  t212 = (v10725 >> 0x3c)
  t213 = (v10734 >> 0x20)
  t214 = (v10736 >> (zext<64>(extract<7:0>(v10727)) & 0x3f))
  t215 = (v10703 ^ v10681)
  t216 = (v10750 * v10668)
  t217 = (v10743 ^ v10721)
  t218 = (v10761 * v10710)
  t219 = (v10774 ^ v10772)
  t220 = (v10776 * v10772)
  t221 = (v10787 >> 0x3c)
  t222 = (v10796 >> 0x20)
  t223 = (v10798 >> (zext<64>(extract<7:0>(v10789)) & 0x3f))
  t224 = (v10805 ^ v10783)
  t225 = (v10812 * v10772)
  t226 = (v10819 ^ v10757)
  t227 = (v10832 ^ v10830)
  t228 = (v10834 * v10830)
  t229 = (v10845 >> 0x3c)
  t230 = (v10854 >> 0x20)
  t231 = (v10856 >> (zext<64>(extract<7:0>(v10847)) & 0x3f))
  t232 = (v10870 ^ v10823)
  t233 = (v10863 ^ v10841)
  t234 = (v10879 * v10830)
  t235 = (v10886 ^ v10757)
  t236 = (v10897 ^ v10890)
  t237 = (v10768 ^ v10757)
  t238 = (v10924 + v10906)
  t239 = (v10899 | v10872)
  t240 = concat(0x0, ((v10946 == 1) ? 0x1 : 0x0))
  t241 = (v10952 ^ v10950)
  t242 = (v10954 * v10950)
  t243 = (v10965 >> 0x3c)
  t244 = (v10974 >> 0x20)
  t245 = (v10976 >> (zext<64>(extract<7:0>(v10967)) & 0x3f))
  t246 = (v10983 ^ v10961)
  t247 = (v10990 * v10950)
  t248 = (v10997 ^ v10757)
  t249 = concat(0x0, ((v11023 == 1) ? 0x1 : 0x0))
  t250 = zext<?>(v11046)
  t251 = (v10926 * v11054)
  t252 = (v11280 - v11252)
  t253 = concat(extract<63:8>(v11054), 0x0)
  t254 = (v10635 + v11398)
  t255 = (v11290 + v11252)
  t256 = (v11479 - v11486)
  t257 = (v11502 + v11494)
  t258 = (v11807 - v11556)
  t259 = (v11852 ^ v11850)
  t260 = (v11854 * v11850)
  t261 = (v11865 >> 0x3c)
  t262 = (v11874 >> 0x20)
  t263 = (v11876 >> (zext<64>(extract<7:0>(v11867)) & 0x3f))
  t264 = zext<?>(v11897)
  t265 = (v11883 ^ v11861)
  t266 = (v11905 * v11850)
  t267 = (v11922 ^ v11918)
  t268 = (v11924 * v11918)
  t269 = (v11935 >> 0x3c)
  t270 = (v11944 >> 0x20)
  t271 = (v11946 >> (zext<64>(extract<7:0>(v11937)) & 0x3f))
  t272 = (v11916 ^ v9618)
  t273 = (v11953 ^ v11931)
  t274 = (v11980 * v11918)
  t275 = (v11993 ^ v11991)
  t276 = (v11995 * v11991)
  t277 = (v12006 >> 0x3c)
  t278 = (v12015 >> 0x20)
  t279 = (v12017 >> (zext<64>(extract<7:0>(v12008)) & 0x3f))
  t280 = (v12024 ^ v12002)
  t281 = (v12031 * v11991)
  t282 = (v12038 ^ v11987)
  t283 = (v12049 ^ v12042)
  t284 = (v12060 ^ v12058)
  t285 = (v12062 * v12058)
  t286 = (v12073 >> 0x3c)
  t287 = (v12082 >> 0x20)
  t288 = (v12084 >> (zext<64>(extract<7:0>(v12075)) & 0x3f))
  t289 = (v12091 ^ v12069)
  t290 = (v12098 * v12058)
  t291 = (v12105 ^ v11987)
  t292 = (v12118 ^ v12116)
  t293 = (v12120 * v12116)
  t294 = (v12131 >> 0x3c)
  t295 = (v12140 >> 0x20)
  t296 = (v12142 >> (zext<64>(extract<7:0>(v12133)) & 0x3f))
  t297 = (v12156 ^ v12109)
  t298 = (v12158 | v12051)
  t299 = (v12149 ^ v12127)
  t300 = (v12172 * v12116)
  t301 = (v12179 ^ v11987)
  t302 = (v12190 ^ v12183)
  t303 = (v12199 - v11556)
  t304 = (v12201 - v11830)
  t305 = (v12209 + v12217)
  t306 = (v12219 * v11898)
  t307 = (v11830 + v12227)
  t308 = (v12242 + v11556)
  t309 = (v12252 - v12244)
  t310 = (v12192 | v12165)
  t311 = concat(0x0, ((v12273 == 1) ? 0x1 : 0x0))
  t312 = (v12290 ^ v12288)
  t313 = (v12292 * v12288)
  t314 = (v12303 >> 0x3c)
  t315 = (v12312 >> 0x20)
  t316 = (v12314 >> (zext<64>(extract<7:0>(v12305)) & 0x3f))
  t317 = (v12321 ^ v12299)
  t318 = (v12328 * v12288)
  t319 = (v12335 ^ v11987)
  t320 = (v12357 - v11556)
  t321 = (v12359 - v11830)
  t322 = (v12367 - v12227)
  t323 = (v12391 + v12383)
  t324 = (v12244 + v10011)
  t325 = (v12409 + v12432)
  t326 = (v12469 - v12467)
  t327 = (v12564 | v11898)
  t328 = (v12655 * v12647)
  t329 = concat(extract<63:8>(v12978), 0x0)
  t330 = (v13111 * v13104)
  t331 = (v13133 + v13119)
  t332 = -(v13160)
  t333 = (v13195 + v10906)
  t334 = (v13215 + v13213)
  t335 = (v13217 * v13219)
  t336 = (v13197 * v13219)
  t337 = (v13231 * v13219)
  t338 = (v13254 * v13219)
  t339 = (v13219 * v13207)
  t340 = (v13264 * v13260)
  t341 = (v13266 + v13209)
  t342 = (v13278 * v13260)
  t343 = (v13333 - v13331)
  t344 = zext<?>(v13368)
  t345 = (v13369 ^ v13297)
  t346 = (v13213 - v13221)
  t347 = (v13373 + v13389)
  t348 = (v13389 - v13407)
  t349 = (v13419 + v13411)
  t350 = (v13453 + v13280)
  t351 = (v13270 + v13465)
  t352 = (v13280 - v13465)
  t353 = (v13493 * v13477)
  t354 = (v13487 + v13477)
  t355 = (v13469 + v13495)
  t356 = (v13499 - v13495)
  t357 = (v13552 - v13550)
  t358 = (v13622 - v13620)
  t359 = (v13657 - v13655)
  t360 = zext<?>(v13704)
  t361 = (v13705 + v13411)
  t362 = (v13407 + v13221)
  t363 = (v13696 - v13723)
  t364 = (v13707 - v13723)
  t365 = (v13715 + v13723)
  t366 = (v13725 * v13491)
  t367 = (v13733 - v13749)
  t368 = (v13741 + v13749)
  t369 = (v13769 + v13761)
  t370 = (v13850 - v13225)
  t371 = (v13852 + v13860)
  t372 = (v13862 * v13491)
  t373 = -(v13225)
  t374 = (v13874 - v13870)
  t375 = (v13884 - v13882)
  t376 = (v13900 + v13892)
  t377 = (v13225 + v13882)
  t378 = (v13910 + v13870)
  t379 = (v13926 + v13918)
  t380 = (v13980 + v12339)
  t381 = (v14042 + v13256)
  t382 = (v13256 - v14052)
  t383 = (v14064 + v14056)
  t384 = (v14056 - v14074)
  t385 = (v13491 * v14078)
  t386 = (v14078 - v14086)
  t387 = (v14098 + v14090)
  t388 = (v14112 + v13994)
  t389 = (v14114 + v14052)
  t390 = (v14122 + v14074)
  t391 = (v14130 + v14086)
  t392 = (v14154 + v14146)
  t393 = (v14156 + v12442)
  t394 = (v14216 * v14350)
  t395 = (v14356 >> 0x20)
  t396 = (v14365 >> 0x3c)
  t397 = (v14358 >> (zext<64>(extract<7:0>(v14367)) & 0x3f))
  t398 = (v14374 ^ v14352)
  t399 = (v14381 * v14350)
  t400 = (v14388 ^ v14346)
  t401 = (v14399 * v14392)
  t402 = -(v14401)
  t403 = (v14417 * v14392)
  t404 = -(v14419)
  t405 = (v14435 * v14392)
  t406 = -(v14437)
  t407 = (v14453 * v14392)
  t408 = (v14459 ^ v14346)
  t409 = (v14461 ^ v14455)
  t410 = (v14475 * v14392)
  t411 = (v14481 - v14477)
  t412 = extract<63:56>(v2059)
  t413 = extract<55:48>(v2059)
  t414 = extract<47:40>(v2059)
  t415 = extract<39:32>(v2059)
  t416 = extract<31:24>(v2059)
  t417 = extract<23:16>(v2059)
  t418 = extract<15:8>(v2059)
  t419 = extract<63:56>(v2050)
  t420 = extract<55:48>(v2050)
  t421 = extract<47:40>(v2050)
  t422 = extract<39:32>(v2050)
  t423 = extract<31:24>(v2050)
  t424 = extract<23:16>(v2050)
  t425 = extract<15:8>(v2050)
  t426 = extract<63:56>(v2056)
  t427 = extract<55:48>(v2056)
  t428 = extract<47:40>(v2056)
  t429 = extract<39:32>(v2056)
  t430 = extract<31:24>(v2056)
  t431 = extract<23:16>(v2056)
  t432 = extract<15:8>(v2056)
  t433 = extract<63:56>(v2048)
  t434 = extract<55:48>(v2048)
  t435 = extract<47:40>(v2048)
  t436 = extract<39:32>(v2048)
  t437 = extract<31:24>(v2048)
  t438 = extract<23:16>(v2048)
  t439 = extract<15:8>(v2048)
  t440 = extract<63:56>(v2049)
  t441 = extract<55:48>(v2049)
  t442 = extract<47:40>(v2049)
  t443 = extract<39:32>(v2049)
  t444 = extract<31:24>(v2049)
  t445 = extract<23:16>(v2049)
  t446 = extract<15:8>(v2049)
  t447 = extract<63:56>(v2055)
  t448 = extract<55:48>(v2055)
  t449 = extract<47:40>(v2055)
  t450 = extract<39:32>(v2055)
  t451 = extract<31:24>(v2055)
  t452 = extract<23:16>(v2055)
  t453 = extract<15:8>(v2055)
  t454 = extract<63:56>(v2054)
  t455 = extract<55:48>(v2054)
  t456 = extract<47:40>(v2054)
  t457 = extract<39:32>(v2054)
  t458 = extract<31:24>(v2054)
  t459 = extract<23:16>(v2054)
  t460 = extract<15:8>(v2054)
  t461 = extract<63:56>(v2051)
  t462 = extract<55:48>(v2051)
  t463 = extract<47:40>(v2051)
  t464 = extract<39:32>(v2051)
  t465 = extract<31:24>(v2051)
  t466 = extract<23:16>(v2051)
  t467 = extract<15:8>(v2051)
  t468 = extract<63:56>(v2247)
  t469 = extract<55:48>(v2247)
  t470 = extract<47:40>(v2247)
  t471 = extract<39:32>(v2247)
  t472 = extract<31:24>(v2247)
  t473 = extract<23:16>(v2247)
  t474 = extract<15:8>(v2247)
  t475 = extract<63:56>(v2058)
  t476 = extract<55:48>(v2058)
  t477 = extract<47:40>(v2058)
  t478 = extract<39:32>(v2058)
  t479 = extract<31:24>(v2058)
  t480 = extract<23:16>(v2058)
  t481 = extract<15:8>(v2058)
  t482 = extract<63:56>(v2053)
  t483 = extract<55:48>(v2053)
  t484 = extract<47:40>(v2053)
  t485 = extract<39:32>(v2053)
  t486 = extract<31:24>(v2053)
  t487 = extract<23:16>(v2053)
  t488 = extract<15:8>(v2053)
  t489 = extract<63:56>(v2057)
  t490 = extract<55:48>(v2057)
  t491 = extract<47:40>(v2057)
  t492 = extract<39:32>(v2057)
  t493 = extract<31:24>(v2057)
  t494 = extract<23:16>(v2057)
  t495 = extract<15:8>(v2057)
  t496 = extract<63:56>(v3919)
  t497 = extract<55:48>(v3919)
  t498 = extract<47:40>(v3919)
  t499 = extract<39:32>(v3919)
  t500 = extract<31:24>(v3919)
  t501 = extract<23:16>(v3919)
  t502 = extract<15:8>(v3919)
  t503 = extract<63:56>(v3932)
  t504 = extract<55:48>(v3932)
  t505 = extract<47:40>(v3932)
  t506 = extract<39:32>(v3932)
  t507 = extract<31:24>(v3932)
  t508 = extract<23:16>(v3932)
  t509 = extract<15:8>(v3932)
  t510 = extract<63:56>(v3958)
  t511 = extract<55:48>(v3958)
  t512 = extract<47:40>(v3958)
  t513 = extract<39:32>(v3958)
  t514 = extract<31:24>(v3958)
  t515 = extract<23:16>(v3958)
  t516 = extract<15:8>(v3958)
  t517 = extract<63:56>(v3971)
  t518 = extract<55:48>(v3971)
  t519 = extract<47:40>(v3971)
  t520 = extract<39:32>(v3971)
  t521 = extract<31:24>(v3971)
  t522 = extract<23:16>(v3971)
  t523 = extract<15:8>(v3971)
  t524 = extract<63:56>(v3984)
  t525 = extract<55:48>(v3984)
  t526 = extract<47:40>(v3984)
  t527 = extract<39:32>(v3984)
  t528 = extract<31:24>(v3984)
  t529 = extract<23:16>(v3984)
  t530 = extract<15:8>(v3984)
  t531 = extract<63:56>(v3997)
  t532 = extract<55:48>(v3997)
  t533 = extract<47:40>(v3997)
  t534 = extract<39:32>(v3997)
  t535 = extract<31:24>(v3997)
  t536 = extract<23:16>(v3997)
  t537 = extract<15:8>(v3997)
  t538 = extract<63:56>(v4010)
  t539 = extract<55:48>(v4010)
  t540 = extract<47:40>(v4010)
  t541 = extract<39:32>(v4010)
  t542 = extract<31:24>(v4010)
  t543 = extract<23:16>(v4010)
  t544 = extract<15:8>(v4010)
  t545 = extract<63:56>(v4036)
  t546 = extract<55:48>(v4036)
  t547 = extract<47:40>(v4036)
  t548 = extract<39:32>(v4036)
  t549 = extract<31:24>(v4036)
  t550 = extract<23:16>(v4036)
  t551 = extract<15:8>(v4036)
  t552 = extract<63:56>(v4049)
  t553 = extract<55:48>(v4049)
  t554 = extract<47:40>(v4049)
  t555 = extract<39:32>(v4049)
  t556 = extract<31:24>(v4049)
  t557 = extract<23:16>(v4049)
  t558 = extract<15:8>(v4049)
  t559 = extract<63:56>(v4062)
  t560 = extract<55:48>(v4062)
  t561 = extract<47:40>(v4062)
  t562 = extract<39:32>(v4062)
  t563 = extract<31:24>(v4062)
  t564 = extract<23:16>(v4062)
  t565 = extract<15:8>(v4062)
  t566 = extract<63:56>(v4801)
  t567 = extract<55:48>(v4801)
  t568 = extract<47:40>(v4801)
  t569 = extract<39:32>(v4801)
  t570 = extract<31:24>(v4801)
  t571 = extract<23:16>(v4801)
  t572 = extract<15:8>(v4801)
  t573 = (v4896 - v4903)
  t574 = (extract<31:0>(v4939) & extract<31:0>(v4843))
  t575 = extract<63:56>(v4942)
  t576 = extract<55:48>(v4942)
  t577 = extract<47:40>(v4942)
  t578 = extract<39:32>(v4942)
  t579 = extract<31:24>(v4941)
  t580 = extract<23:16>(v4941)
  t581 = extract<15:8>(v4941)
  t582 = extract<63:56>(v6233)
  t583 = extract<55:48>(v6233)
  t584 = extract<47:40>(v6233)
  t585 = extract<39:32>(v6233)
  t586 = extract<31:24>(v6233)
  t587 = extract<23:16>(v6233)
  t588 = extract<15:8>(v6233)
  t589 = extract<63:56>(v6336)
  t590 = extract<55:48>(v6336)
  t591 = extract<47:40>(v6336)
  t592 = extract<39:32>(v6336)
  t593 = extract<31:24>(v6336)
  t594 = extract<23:16>(v6336)
  t595 = extract<15:8>(v6336)
  t596 = extract<63:56>(v6395)
  t597 = extract<55:48>(v6395)
  t598 = extract<47:40>(v6395)
  t599 = extract<39:32>(v6395)
  t600 = extract<31:24>(v6395)
  t601 = extract<23:16>(v6395)
  t602 = extract<15:8>(v6395)
  t603 = extract<63:56>(v6511)
  t604 = extract<55:48>(v6511)
  t605 = extract<47:40>(v6511)
  t606 = extract<39:32>(v6511)
  t607 = extract<31:24>(v6511)
  t608 = extract<23:16>(v6511)
  t609 = extract<15:8>(v6511)
  t610 = extract<63:56>(v6846)
  t611 = extract<55:48>(v6846)
  t612 = extract<47:40>(v6846)
  t613 = extract<39:32>(v6846)
  t614 = extract<31:24>(v6846)
  t615 = extract<23:16>(v6846)
  t616 = extract<15:8>(v6846)
  t617 = extract<63:56>(v6859)
  t618 = extract<55:48>(v6859)
  t619 = extract<47:40>(v6859)
  t620 = extract<39:32>(v6859)
  t621 = extract<31:24>(v6859)
  t622 = extract<23:16>(v6859)
  t623 = extract<15:8>(v6859)
  t624 = extract<63:56>(v6872)
  t625 = extract<55:48>(v6872)
  t626 = extract<47:40>(v6872)
  t627 = extract<39:32>(v6872)
  t628 = extract<31:24>(v6872)
  t629 = extract<23:16>(v6872)
  t630 = extract<15:8>(v6872)
  t631 = extract<63:56>(v6560)
  t632 = extract<55:48>(v6560)
  t633 = extract<47:40>(v6560)
  t634 = extract<39:32>(v6560)
  t635 = extract<31:24>(v6560)
  t636 = extract<23:16>(v6560)
  t637 = extract<15:8>(v6560)
  t638 = extract<63:56>(v7070)
  t639 = extract<55:48>(v7070)
  t640 = extract<47:40>(v7070)
  t641 = extract<39:32>(v7070)
  t642 = extract<31:24>(v7070)
  t643 = extract<23:16>(v7070)
  t644 = extract<15:8>(v7070)
  t645 = extract<63:56>(v7133)
  t646 = extract<55:48>(v7133)
  t647 = extract<47:40>(v7133)
  t648 = extract<39:32>(v7133)
  t649 = extract<31:24>(v7133)
  t650 = extract<23:16>(v7133)
  t651 = extract<15:8>(v7133)
  t652 = extract<63:56>(v7243)
  t653 = extract<55:48>(v7243)
  t654 = extract<47:40>(v7243)
  t655 = extract<39:32>(v7243)
  t656 = extract<31:24>(v7243)
  t657 = extract<23:16>(v7243)
  t658 = extract<15:8>(v7243)
  t659 = (extract<31:0>(v7225) * 0xf2255b4b)
  t660 = extract<63:56>(v7423)
  t661 = extract<55:48>(v7423)
  t662 = extract<47:40>(v7423)
  t663 = extract<39:32>(v7423)
  t664 = extract<31:24>(v7423)
  t665 = extract<23:16>(v7423)
  t666 = extract<15:8>(v7423)
  t667 = extract<63:56>(v7460)
  t668 = extract<55:48>(v7460)
  t669 = extract<47:40>(v7460)
  t670 = extract<39:32>(v7460)
  t671 = extract<31:24>(v7460)
  t672 = extract<23:16>(v7460)
  t673 = extract<15:8>(v7460)
  t674 = extract<63:56>(v7530)
  t675 = extract<55:48>(v7530)
  t676 = extract<47:40>(v7530)
  t677 = extract<39:32>(v7530)
  t678 = extract<31:24>(v7530)
  t679 = extract<23:16>(v7530)
  t680 = extract<15:8>(v7530)
  t681 = extract<63:56>(v7565)
  t682 = extract<55:48>(v7565)
  t683 = extract<47:40>(v7565)
  t684 = extract<39:32>(v7565)
  t685 = extract<31:24>(v7565)
  t686 = extract<23:16>(v7565)
  t687 = extract<15:8>(v7565)
  t688 = extract<31:0>(v7444)
  t689 = extract<63:56>(v7677)
  t690 = extract<55:48>(v7677)
  t691 = extract<47:40>(v7677)
  t692 = extract<39:32>(v7677)
  t693 = extract<31:24>(v7677)
  t694 = extract<23:16>(v7677)
  t695 = extract<15:8>(v7677)
  t696 = extract<63:56>(v7696)
  t697 = extract<55:48>(v7696)
  t698 = extract<47:40>(v7696)
  t699 = extract<39:32>(v7696)
  t700 = extract<31:24>(v7696)
  t701 = extract<23:16>(v7696)
  t702 = extract<15:8>(v7696)
  t703 = extract<63:56>(v7834)
  t704 = extract<55:48>(v7834)
  t705 = extract<47:40>(v7834)
  t706 = extract<39:32>(v7834)
  t707 = extract<31:24>(v7834)
  t708 = extract<23:16>(v7834)
  t709 = extract<15:8>(v7834)
  t710 = extract<63:56>(v8094)
  t711 = extract<55:48>(v8094)
  t712 = extract<47:40>(v8094)
  t713 = extract<39:32>(v8094)
  t714 = extract<31:24>(v8094)
  t715 = extract<23:16>(v8094)
  t716 = extract<15:8>(v8094)
  t717 = extract<63:56>(v8148)
  t718 = extract<55:48>(v8148)
  t719 = extract<47:40>(v8148)
  t720 = extract<39:32>(v8148)
  t721 = extract<31:24>(v8148)
  t722 = extract<23:16>(v8148)
  t723 = extract<15:8>(v8148)
  t724 = extract<63:56>(v8100)
  t725 = extract<55:48>(v8100)
  t726 = extract<47:40>(v8100)
  t727 = extract<39:32>(v8100)
  t728 = extract<31:24>(v8100)
  t729 = extract<23:16>(v8100)
  t730 = extract<15:8>(v8100)
  t731 = extract<63:56>(v8226)
  t732 = extract<55:48>(v8226)
  t733 = extract<47:40>(v8226)
  t734 = extract<39:32>(v8226)
  t735 = extract<31:24>(v8226)
  t736 = extract<23:16>(v8226)
  t737 = extract<15:8>(v8226)
  t738 = extract<63:56>(v8128)
  t739 = extract<55:48>(v8128)
  t740 = extract<47:40>(v8128)
  t741 = extract<39:32>(v8128)
  t742 = extract<31:24>(v8128)
  t743 = extract<23:16>(v8128)
  t744 = extract<15:8>(v8128)
  t745 = extract<63:56>(v8116)
  t746 = extract<55:48>(v8116)
  t747 = extract<47:40>(v8116)
  t748 = extract<39:32>(v8116)
  t749 = extract<31:24>(v8116)
  t750 = extract<23:16>(v8116)
  t751 = extract<15:8>(v8116)
  t752 = extract<63:56>(v8120)
  t753 = extract<55:48>(v8120)
  t754 = extract<47:40>(v8120)
  t755 = extract<39:32>(v8120)
  t756 = extract<31:24>(v8120)
  t757 = extract<23:16>(v8120)
  t758 = extract<15:8>(v8120)
  t759 = extract<63:56>(v8353)
  t760 = extract<55:48>(v8353)
  t761 = extract<47:40>(v8353)
  t762 = extract<39:32>(v8353)
  t763 = extract<31:24>(v8353)
  t764 = extract<23:16>(v8353)
  t765 = extract<15:8>(v8353)
  t766 = extract<63:56>(v8122)
  t767 = extract<55:48>(v8122)
  t768 = extract<47:40>(v8122)
  t769 = extract<39:32>(v8122)
  t770 = extract<31:24>(v8122)
  t771 = extract<23:16>(v8122)
  t772 = extract<15:8>(v8122)
  t773 = extract<63:56>(v8350)
  t774 = extract<55:48>(v8350)
  t775 = extract<47:40>(v8350)
  t776 = extract<39:32>(v8350)
  t777 = extract<31:24>(v8350)
  t778 = extract<23:16>(v8350)
  t779 = extract<15:8>(v8350)
  t780 = extract<63:56>(v8136)
  t781 = extract<55:48>(v8136)
  t782 = extract<47:40>(v8136)
  t783 = extract<39:32>(v8136)
  t784 = extract<31:24>(v8136)
  t785 = extract<23:16>(v8136)
  t786 = extract<15:8>(v8136)
  t787 = extract<63:56>(v8140)
  t788 = extract<55:48>(v8140)
  t789 = extract<47:40>(v8140)
  t790 = extract<39:32>(v8140)
  t791 = extract<31:24>(v8140)
  t792 = extract<23:16>(v8140)
  t793 = extract<15:8>(v8140)
  t794 = extract<63:56>(v8514)
  t795 = extract<55:48>(v8514)
  t796 = extract<47:40>(v8514)
  t797 = extract<39:32>(v8514)
  t798 = extract<31:24>(v8514)
  t799 = extract<23:16>(v8514)
  t800 = extract<15:8>(v8514)
  t801 = extract<63:56>(v8150)
  t802 = extract<55:48>(v8150)
  t803 = extract<47:40>(v8150)
  t804 = extract<39:32>(v8150)
  t805 = extract<31:24>(v8150)
  t806 = extract<23:16>(v8150)
  t807 = extract<15:8>(v8150)
  t808 = extract<63:56>(v9497)
  t809 = extract<55:48>(v9497)
  t810 = extract<47:40>(v9497)
  t811 = extract<39:32>(v9497)
  t812 = extract<31:24>(v9497)
  t813 = extract<23:16>(v9497)
  t814 = extract<15:8>(v9497)
  t815 = extract<31:0>(v9497)
  t816 = extract<63:56>(v9511)
  t817 = extract<55:48>(v9511)
  t818 = extract<47:40>(v9511)
  t819 = extract<39:32>(v9511)
  t820 = extract<63:56>(v9618)
  t821 = extract<55:48>(v9618)
  t822 = extract<47:40>(v9618)
  t823 = extract<39:32>(v9618)
  t824 = extract<31:24>(v9618)
  t825 = extract<23:16>(v9618)
  t826 = extract<15:8>(v9618)
  t827 = (v9812 - v9819)
  t828 = (extract<31:0>(v9831) & extract<31:0>(v9761))
  t829 = extract<63:56>(v9834)
  t830 = extract<55:48>(v9834)
  t831 = extract<47:40>(v9834)
  t832 = extract<39:32>(v9834)
  t833 = extract<31:24>(v9833)
  t834 = extract<23:16>(v9833)
  t835 = extract<15:8>(v9833)
  t836 = extract<63:56>(v9909)
  t837 = extract<55:48>(v9909)
  t838 = extract<47:40>(v9909)
  t839 = extract<39:32>(v9909)
  t840 = extract<31:24>(v9909)
  t841 = extract<23:16>(v9909)
  t842 = extract<15:8>(v9909)
  t843 = extract<63:56>(v10024)
  t844 = extract<55:48>(v10024)
  t845 = extract<47:40>(v10024)
  t846 = extract<39:32>(v10024)
  t847 = extract<31:24>(v10024)
  t848 = extract<23:16>(v10024)
  t849 = extract<15:8>(v10024)
  t850 = extract<63:56>(v10037)
  t851 = extract<55:48>(v10037)
  t852 = extract<47:40>(v10037)
  t853 = extract<39:32>(v10037)
  t854 = extract<31:24>(v10037)
  t855 = extract<23:16>(v10037)
  t856 = extract<15:8>(v10037)
  t857 = extract<63:56>(v10089)
  t858 = extract<55:48>(v10089)
  t859 = extract<47:40>(v10089)
  t860 = extract<39:32>(v10089)
  t861 = extract<31:24>(v10089)
  t862 = extract<23:16>(v10089)
  t863 = extract<15:8>(v10089)
  t864 = extract<63:56>(v10102)
  t865 = extract<55:48>(v10102)
  t866 = extract<47:40>(v10102)
  t867 = extract<39:32>(v10102)
  t868 = extract<31:24>(v10102)
  t869 = extract<23:16>(v10102)
  t870 = extract<15:8>(v10102)
  t871 = extract<63:56>(v10115)
  t872 = extract<55:48>(v10115)
  t873 = extract<47:40>(v10115)
  t874 = extract<39:32>(v10115)
  t875 = extract<31:24>(v10115)
  t876 = extract<23:16>(v10115)
  t877 = extract<15:8>(v10115)
  t878 = extract<63:56>(v10141)
  t879 = extract<55:48>(v10141)
  t880 = extract<47:40>(v10141)
  t881 = extract<39:32>(v10141)
  t882 = extract<31:24>(v10141)
  t883 = extract<23:16>(v10141)
  t884 = extract<15:8>(v10141)
  t885 = extract<63:56>(v10154)
  t886 = extract<55:48>(v10154)
  t887 = extract<47:40>(v10154)
  t888 = extract<39:32>(v10154)
  t889 = extract<31:24>(v10154)
  t890 = extract<23:16>(v10154)
  t891 = extract<15:8>(v10154)
  t892 = extract<63:56>(v10167)
  t893 = extract<55:48>(v10167)
  t894 = extract<47:40>(v10167)
  t895 = extract<39:32>(v10167)
  t896 = extract<31:24>(v10167)
  t897 = extract<23:16>(v10167)
  t898 = extract<15:8>(v10167)
  t899 = extract<63:56>(v10906)
  t900 = extract<55:48>(v10906)
  t901 = extract<47:40>(v10906)
  t902 = extract<39:32>(v10906)
  t903 = extract<31:24>(v10906)
  t904 = extract<23:16>(v10906)
  t905 = extract<15:8>(v10906)
  t906 = (v11001 - v11008)
  t907 = (extract<31:0>(v11044) & extract<31:0>(v10948))
  t908 = extract<63:56>(v11047)
  t909 = extract<55:48>(v11047)
  t910 = extract<47:40>(v11047)
  t911 = extract<39:32>(v11047)
  t912 = extract<31:24>(v11046)
  t913 = extract<23:16>(v11046)
  t914 = extract<15:8>(v11046)
  t915 = (v9833 & 0x1)
  t916 = extract<63:56>(v11960)
  t917 = extract<55:48>(v11960)
  t918 = extract<47:40>(v11960)
  t919 = extract<39:32>(v11960)
  t920 = extract<31:24>(v11960)
  t921 = extract<23:16>(v11960)
  t922 = extract<15:8>(v11960)
  t923 = extract<63:56>(v12339)
  t924 = extract<55:48>(v12339)
  t925 = extract<47:40>(v12339)
  t926 = extract<39:32>(v12339)
  t927 = extract<31:24>(v12339)
  t928 = extract<23:16>(v12339)
  t929 = extract<15:8>(v12339)
  t930 = extract<63:56>(v12442)
  t931 = extract<55:48>(v12442)
  t932 = extract<47:40>(v12442)
  t933 = extract<39:32>(v12442)
  t934 = extract<31:24>(v12442)
  t935 = extract<23:16>(v12442)
  t936 = extract<15:8>(v12442)
  t937 = extract<63:56>(v12501)
  t938 = extract<55:48>(v12501)
  t939 = extract<47:40>(v12501)
  t940 = extract<39:32>(v12501)
  t941 = extract<31:24>(v12501)
  t942 = extract<23:16>(v12501)
  t943 = extract<15:8>(v12501)
  t944 = extract<63:56>(v11898)
  t945 = extract<55:48>(v11898)
  t946 = extract<47:40>(v11898)
  t947 = extract<39:32>(v11898)
  t948 = extract<31:24>(v11897)
  t949 = extract<23:16>(v11897)
  t950 = extract<15:8>(v11897)
  t951 = extract<63:56>(v12593)
  t952 = extract<55:48>(v12593)
  t953 = extract<47:40>(v12593)
  t954 = extract<39:32>(v12593)
  t955 = extract<31:24>(v12593)
  t956 = extract<23:16>(v12593)
  t957 = extract<15:8>(v12593)
  t958 = extract<63:56>(v12617)
  t959 = extract<55:48>(v12617)
  t960 = extract<47:40>(v12617)
  t961 = extract<39:32>(v12617)
  t962 = extract<31:24>(v12617)
  t963 = extract<23:16>(v12617)
  t964 = extract<15:8>(v12617)
  t965 = extract<63:56>(v12952)
  t966 = extract<55:48>(v12952)
  t967 = extract<47:40>(v12952)
  t968 = extract<39:32>(v12952)
  t969 = extract<31:24>(v12952)
  t970 = extract<23:16>(v12952)
  t971 = extract<15:8>(v12952)
  t972 = extract<63:56>(v12965)
  t973 = extract<55:48>(v12965)
  t974 = extract<47:40>(v12965)
  t975 = extract<39:32>(v12965)
  t976 = extract<31:24>(v12965)
  t977 = extract<23:16>(v12965)
  t978 = extract<15:8>(v12965)
  t979 = extract<63:56>(v12978)
  t980 = extract<55:48>(v12978)
  t981 = extract<47:40>(v12978)
  t982 = extract<39:32>(v12978)
  t983 = extract<31:24>(v12978)
  t984 = extract<23:16>(v12978)
  t985 = extract<15:8>(v12978)
  t986 = extract<63:56>(v12666)
  t987 = extract<55:48>(v12666)
  t988 = extract<47:40>(v12666)
  t989 = extract<39:32>(v12666)
  t990 = extract<31:24>(v12666)
  t991 = extract<23:16>(v12666)
  t992 = extract<15:8>(v12666)
  t993 = extract<63:56>(v13141)
  t994 = extract<55:48>(v13141)
  t995 = extract<47:40>(v13141)
  t996 = extract<39:32>(v13141)
  t997 = extract<31:24>(v13141)
  t998 = extract<23:16>(v13141)
  t999 = extract<15:8>(v13141)
  t1000 = extract<63:56>(v13176)
  t1001 = extract<55:48>(v13176)
  t1002 = extract<47:40>(v13176)
  t1003 = extract<39:32>(v13176)
  t1004 = extract<31:24>(v13176)
  t1005 = extract<23:16>(v13176)
  t1006 = extract<15:8>(v13176)
  t1007 = extract<63:56>(v13239)
  t1008 = extract<55:48>(v13239)
  t1009 = extract<47:40>(v13239)
  t1010 = extract<39:32>(v13239)
  t1011 = extract<31:24>(v13239)
  t1012 = extract<23:16>(v13239)
  t1013 = extract<15:8>(v13239)
  t1014 = extract<63:56>(v13349)
  t1015 = extract<55:48>(v13349)
  t1016 = extract<47:40>(v13349)
  t1017 = extract<39:32>(v13349)
  t1018 = extract<31:24>(v13349)
  t1019 = extract<23:16>(v13349)
  t1020 = extract<15:8>(v13349)
  t1021 = (extract<31:0>(v13331) * 0xbbd243e1)
  t1022 = extract<63:56>(v13429)
  t1023 = extract<55:48>(v13429)
  t1024 = extract<47:40>(v13429)
  t1025 = extract<39:32>(v13429)
  t1026 = extract<31:24>(v13429)
  t1027 = extract<23:16>(v13429)
  t1028 = extract<15:8>(v13429)
  t1029 = extract<63:56>(v13529)
  t1030 = extract<55:48>(v13529)
  t1031 = extract<47:40>(v13529)
  t1032 = extract<39:32>(v13529)
  t1033 = extract<31:24>(v13529)
  t1034 = extract<23:16>(v13529)
  t1035 = extract<15:8>(v13529)
  t1036 = extract<63:56>(v13566)
  t1037 = extract<55:48>(v13566)
  t1038 = extract<47:40>(v13566)
  t1039 = extract<39:32>(v13566)
  t1040 = extract<31:24>(v13566)
  t1041 = extract<23:16>(v13566)
  t1042 = extract<15:8>(v13566)
  t1043 = extract<63:56>(v13636)
  t1044 = extract<55:48>(v13636)
  t1045 = extract<47:40>(v13636)
  t1046 = extract<39:32>(v13636)
  t1047 = extract<31:24>(v13636)
  t1048 = extract<23:16>(v13636)
  t1049 = extract<15:8>(v13636)
  t1050 = extract<63:56>(v13671)
  t1051 = extract<55:48>(v13671)
  t1052 = extract<47:40>(v13671)
  t1053 = extract<39:32>(v13671)
  t1054 = extract<31:24>(v13671)
  t1055 = extract<23:16>(v13671)
  t1056 = extract<15:8>(v13671)
  t1057 = extract<31:0>(v13550)
  t1058 = extract<63:56>(v13783)
  t1059 = extract<55:48>(v13783)
  t1060 = extract<47:40>(v13783)
  t1061 = extract<39:32>(v13783)
  t1062 = extract<31:24>(v13783)
  t1063 = extract<23:16>(v13783)
  t1064 = extract<15:8>(v13783)
  t1065 = extract<63:56>(v13802)
  t1066 = extract<55:48>(v13802)
  t1067 = extract<47:40>(v13802)
  t1068 = extract<39:32>(v13802)
  t1069 = extract<31:24>(v13802)
  t1070 = extract<23:16>(v13802)
  t1071 = extract<15:8>(v13802)
  t1072 = extract<63:56>(v13940)
  t1073 = extract<55:48>(v13940)
  t1074 = extract<47:40>(v13940)
  t1075 = extract<39:32>(v13940)
  t1076 = extract<31:24>(v13940)
  t1077 = extract<23:16>(v13940)
  t1078 = extract<15:8>(v13940)
  t1079 = extract<63:56>(v14226)
  t1080 = extract<55:48>(v14226)
  t1081 = extract<47:40>(v14226)
  t1082 = extract<39:32>(v14226)
  t1083 = extract<31:24>(v14226)
  t1084 = extract<23:16>(v14226)
  t1085 = extract<15:8>(v14226)
  t1086 = extract<63:56>(v14242)
  t1087 = extract<55:48>(v14242)
  t1088 = extract<47:40>(v14242)
  t1089 = extract<39:32>(v14242)
  t1090 = extract<31:24>(v14242)
  t1091 = extract<23:16>(v14242)
  t1092 = extract<15:8>(v14242)
  t1093 = extract<63:56>(v14200)
  t1094 = extract<55:48>(v14200)
  t1095 = extract<47:40>(v14200)
  t1096 = extract<39:32>(v14200)
  t1097 = extract<31:24>(v14200)
  t1098 = extract<23:16>(v14200)
  t1099 = extract<15:8>(v14200)
  t1100 = extract<63:56>(v14256)
  t1101 = extract<55:48>(v14256)
  t1102 = extract<47:40>(v14256)
  t1103 = extract<39:32>(v14256)
  t1104 = extract<31:24>(v14256)
  t1105 = extract<23:16>(v14256)
  t1106 = extract<15:8>(v14256)
  t1107 = extract<63:56>(v14234)
  t1108 = extract<55:48>(v14234)
  t1109 = extract<47:40>(v14234)
  t1110 = extract<39:32>(v14234)
  t1111 = extract<31:24>(v14234)
  t1112 = extract<23:16>(v14234)
  t1113 = extract<15:8>(v14234)
  t1114 = extract<7:0>(v14477)
  t1115 = (0x2 * extract<7:0>(v14477))
  t1116 = (0x3 * extract<7:0>(v14477))
  t1117 = (0x4 * extract<7:0>(v14477))
  t1118 = (0x5 * extract<7:0>(v14477))
  t1119 = (0x6 * extract<7:0>(v14477))
  t1120 = (0x7 * extract<7:0>(v14477))
  t1121 = (0x8 * extract<7:0>(v14477))
  t1122 = (0x9 * extract<7:0>(v14477))
  t1123 = (0xa * extract<7:0>(v14477))
  t1124 = (0xb * extract<7:0>(v14477))
  t1125 = (0xc * extract<7:0>(v14477))
  t1126 = (0xd * extract<7:0>(v14477))
  t1127 = (0xe * extract<7:0>(v14477))
  t1128 = (0xf * extract<7:0>(v14477))
  t1129 = (0x10 * extract<7:0>(v14477))
  t1130 = (0x11 * extract<7:0>(v14477))
  t1131 = (0x12 * extract<7:0>(v14477))
  t1132 = (0x13 * extract<7:0>(v14477))
  t1133 = (0x14 * extract<7:0>(v14477))
  t1134 = (0x15 * extract<7:0>(v14477))
  t1135 = (0x16 * extract<7:0>(v14477))
  t1136 = (0x17 * extract<7:0>(v14477))
  t1137 = (0x18 * extract<7:0>(v14477))
  t1138 = (0x19 * extract<7:0>(v14477))
  t1139 = (0x1a * extract<7:0>(v14477))
  t1140 = (0x1b * extract<7:0>(v14477))
  t1141 = (0x1c * extract<7:0>(v14477))
  t1142 = (0x1d * extract<7:0>(v14477))
  t1143 = (0x1e * extract<7:0>(v14477))
  t1144 = (0x1f * extract<7:0>(v14477))
  t1145 = (0x20 * extract<7:0>(v14477))
  t1146 = (0x21 * extract<7:0>(v14477))
  t1147 = (0x22 * extract<7:0>(v14477))
  t1148 = (0x23 * extract<7:0>(v14477))
  t1149 = (0x24 * extract<7:0>(v14477))
  t1150 = (0x25 * extract<7:0>(v14477))
  t1151 = (0x26 * extract<7:0>(v14477))
  t1152 = (0x27 * extract<7:0>(v14477))
  t1153 = (0x28 * extract<7:0>(v14477))
  t1154 = (0x29 * extract<7:0>(v14477))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180bfe331: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807e665c: mov rbp, rsp
    rbp = v2770;

    // 0x1807e6666: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x1807e666e: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1807e67fc: mov rbx, r15
    rbx = v2792;

    // 0x1807e6815: mov r9, r15
    r9 = v2792;

    // 0x1807e6854: mov rdx, r12
    rdx = v2673;

    // 0x1807e6873: mov rax, qword ptr [rdx + 0x170]
    rax = v2411;

    // 0x1807e688e: mov rax, r14
    rax = v3407;

    // 0x1807e6891: xor rax, r13
    rax = v3409;

    // 0x1807e6898: mov rcx, rax
    rcx = v3420;

    // 0x1807e689f: mov rsi, rax
    rsi = v3420;

    // 0x1807e68a9: or r10, r12
    r10 = v3387;

    // 0x1807e68bd: mov r12, r14
    r12 = v3407;

    // 0x1807e68c0: xor r12, rax
    r12 = v3467;

    // 0x1807e68c7: mov rcx, r12
    rcx = v3478;

    // 0x1807e68ce: mov rdx, r12
    rdx = v3478;

    // 0x1807e68f9: mov rsi, r14
    rsi = v3407;

    // 0x1807e6900: xor rsi, rax
    rsi = v3534;

    // 0x1807e6907: mov rcx, rsi
    rcx = v3556;

    // 0x1807e690e: mov r12, rsi
    r12 = v3556;

    // 0x1807e694a: or rax, r13
    rax = v3527;

    // 0x1807e695b: xor r14, rsi
    r14 = v3659;

    // 0x1807e6962: mov rcx, r14
    rcx = v3668;

    // 0x1807e6969: mov r13, r14
    r13 = v3668;

    // 0x1807e6999: imul r15, rax
    r15 = v3625;

    // 0x1807e69a0: mov r13, qword ptr [rbp - 0x18]
    r13 = v3213;

    // 0x1807e69b2: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2794;

    // 0x1807e69bf: sub rax, r15
    rax = v3776;

    // 0x1807e69cf: mov rsi, r11
    rsi = v3633;

    // 0x1807e69d2: add r15, r11
    r15 = v3633;

    // 0x1807e69d9: mov r15, qword ptr [rbp - 0x20]
    r15 = v2813;

    // 0x1807e6a0e: mov rdx, rcx
    rdx = v3767;

    // 0x1807e6a15: mov r11, r10
    r11 = v3889;

    // 0x1807e6a1c: mov rax, qword ptr [rbp - 0xa8]
    rax = v2673;

    // 0x1807e6a23: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1807e6a2d: mov rcx, qword ptr [rax + 8]
    rcx = v2059;

    // 0x1807e6a38: mov rcx, qword ptr [rax + 0x38]
    rcx = v2050;

    // 0x1807e6a40: mov rcx, qword ptr [rax + 0x50]
    rcx = v2234;

    // 0x1807e6a4b: mov rcx, qword ptr [rax + 0x78]
    rcx = v2048;

    // 0x1807e6a56: mov rcx, qword ptr [rax + 0x80]
    rcx = v2049;

    // 0x1807e6a64: mov rcx, qword ptr [rax + 0xb8]
    rcx = v2054;

    // 0x1807e6a72: mov rcx, qword ptr [rax + 0xc8]
    rcx = v2051;

    // 0x1807e6a80: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2247;

    // 0x1807e6a9c: mov rcx, qword ptr [rax + 0x120]
    rcx = v2058;

    // 0x1807e6aaa: mov rcx, qword ptr [rax + 0x138]
    rcx = v2053;

    // 0x1807e6ab8: mov rcx, qword ptr [rax + 0x178]
    rcx = v2057;

    // 0x1807e6ad4: mov rax, qword ptr [rbp - 0x48]
    rax = v2845;

    // 0x1807e6ae9: mov r14, rdx
    r14 = v3887;

    // 0x1807e6aec: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2792;

    // 0x1807e6af3: mov rdx, r10
    rdx = v4112;

    // 0x1807e6b09: imul rcx, r11
    rcx = v4134;

    // 0x1807e6b16: mov r11, r10
    r11 = v4112;

    // 0x1807e6b2d: mov r10, rax
    r10 = v4178;

    // 0x1807e6b57: or r8, rax
    r8 = v4231;

    // 0x1807e6b6b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3729;

    // 0x1807e6b6f: imul rax, rsi
    rax = v4247;

    // 0x1807e6b8d: add r12, rax
    r12 = v4255;

    // 0x1807e6b90: sub rdx, rax
    rdx = v4296;

    // 0x1807e6be2: add rax, rcx
    rax = v4422;

    // 0x1807e6bec: mov rcx, qword ptr [rbp - 8]
    rcx = v3025;

    // 0x1807e6bf0: mov rcx, qword ptr [rcx + r14]
    rcx = v4088;

    // 0x1807e6bfb: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3048;

    // 0x1807e6bff: mov rcx, qword ptr [rcx + r14]
    rcx = v4088;

    // 0x1807e6c07: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3071;

    // 0x1807e6c0b: mov rcx, qword ptr [rcx + r14]
    rcx = v4088;

    // 0x1807e6c13: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3094;

    // 0x1807e6c17: mov rcx, qword ptr [rcx + r14]
    rcx = v4088;

    // 0x1807e6c22: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3117;

    // 0x1807e6c26: mov rcx, qword ptr [rcx + r14]
    rcx = v4088;

    // 0x1807e6c31: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3140;

    // 0x1807e6c35: mov rcx, qword ptr [rcx + r14]
    rcx = v4088;

    // 0x1807e6c40: imul rax, rsi
    rax = v4430;

    // 0x1807e6c44: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3183;

    // 0x1807e6c4b: or rcx, r15
    rcx = v4534;

    // 0x1807e6c54: imul r14, rcx
    r14 = v4551;

    // 0x1807e6c62: mov r15, qword ptr [rbp - 0xc0]
    r15 = v4010;

    // 0x1807e6c69: mov r11, r15
    r11 = v4565;

    // 0x1807e6c6c: xor r11, rdx
    r11 = t1;

    // 0x1807e6c6f: imul r11, rdx
    r11 = t2;

    // 0x1807e6c73: mov rcx, r11
    rcx = v4576;

    // 0x1807e6c76: shr rcx, 0x3c
    rcx = t3;

    // 0x1807e6c7a: mov r9, r11
    r9 = v4576;

    // 0x1807e6c7d: shr r9, 0x20
    r9 = t4;

    // 0x1807e6c81: shr r9, cl
    r9 = t5;

    // 0x1807e6c8e: mov rbx, r15
    rbx = v4565;

    // 0x1807e6c91: xor rbx, rdi
    rbx = t6;

    // 0x1807e6c94: imul rbx, rdi
    rbx = t7;

    // 0x1807e6c98: mov rcx, rbx
    rcx = v4616;

    // 0x1807e6c9b: shr rcx, 0x3c
    rcx = t8;

    // 0x1807e6c9f: mov r10, rbx
    r10 = v4616;

    // 0x1807e6ca2: shr r10, 0x20
    r10 = t9;

    // 0x1807e6ca6: shr r10, cl
    r10 = t10;

    // 0x1807e6ca9: xor r9, r11
    r9 = t11;

    // 0x1807e6cac: imul r9, rdx
    r9 = t12;

    // 0x1807e6cb0: xor r10, rbx
    r10 = t13;

    // 0x1807e6cb3: imul r10, rdi
    r10 = t14;

    // 0x1807e6cc1: mov r11, r15
    r11 = v4565;

    // 0x1807e6cc4: xor r11, rdi
    r11 = t15;

    // 0x1807e6cc7: imul r11, rdi
    r11 = t16;

    // 0x1807e6ccb: mov rcx, r11
    rcx = v4678;

    // 0x1807e6cce: shr rcx, 0x3c
    rcx = t17;

    // 0x1807e6cd2: mov rdx, r11
    rdx = v4678;

    // 0x1807e6cd5: shr rdx, 0x20
    rdx = t18;

    // 0x1807e6cd9: shr rdx, cl
    rdx = t19;

    // 0x1807e6cdc: xor rdx, r11
    rdx = t20;

    // 0x1807e6cdf: imul rdx, rdi
    rdx = t21;

    // 0x1807e6ce3: xor rdx, r9
    rdx = t22;

    // 0x1807e6cf0: mov r11, r15
    r11 = v4565;

    // 0x1807e6cf3: xor r11, rdi
    r11 = t23;

    // 0x1807e6cf6: imul r11, rdi
    r11 = t24;

    // 0x1807e6cfa: mov rcx, r11
    rcx = v4736;

    // 0x1807e6cfd: shr rcx, 0x3c
    rcx = t25;

    // 0x1807e6d01: mov rbx, r11
    rbx = v4736;

    // 0x1807e6d04: shr rbx, 0x20
    rbx = t26;

    // 0x1807e6d08: shr rbx, cl
    rbx = t27;

    // 0x1807e6d15: xor rcx, rdx
    rcx = t28;

    // 0x1807e6d18: xor rbx, r11
    rbx = t29;

    // 0x1807e6d1b: imul rbx, rdi
    rbx = t30;

    // 0x1807e6d1f: xor rbx, r9
    rbx = t31;

    // 0x1807e6d2c: xor rdi, rbx
    rdi = t32;

    // 0x1807e6d2f: xor r10, r9
    r10 = t33;

    // 0x1807e6d43: add rdx, r10
    rdx = t34;

    // 0x1807e6d48: or rdi, rcx
    rdi = t35;

    // 0x1807e6d4b: sete bl
    rbx = t36;

    // 0x1807e6d58: mov r11, r15
    r11 = v4565;

    // 0x1807e6d5b: xor r11, rdi
    r11 = t37;

    // 0x1807e6d5e: imul r11, rdi
    r11 = t38;

    // 0x1807e6d62: mov rcx, r11
    rcx = v4856;

    // 0x1807e6d65: shr rcx, 0x3c
    rcx = t39;

    // 0x1807e6d69: mov r15, r11
    r15 = v4856;

    // 0x1807e6d6c: shr r15, 0x20
    r15 = t40;

    // 0x1807e6d70: shr r15, cl
    r15 = t41;

    // 0x1807e6d73: xor r15, r11
    r15 = t42;

    // 0x1807e6d76: imul r15, rdi
    r15 = t43;

    // 0x1807e6d7a: xor r15, r9
    r15 = t44;

    // 0x1807e6d8c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3804;

    // 0x1807e6d90: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3825;

    // 0x1807e6d94: mov rcx, qword ptr [rsi + rcx]
    rcx = v4088;

    // 0x1807e6da0: sete dil
    rdi = t45;

    // 0x1807e6da4: and edi, ebx
    rdi = t46;

    // 0x1807e6da6: mov rbx, rdi
    rbx = v4942;

    // 0x1807e6db7: mov r9, r15
    r9 = v4937;

    // 0x1807e6dba: xor r9, r8
    r9 = v4962;

    // 0x1807e6dc1: mov rcx, r9
    rcx = v4973;

    // 0x1807e6dc8: mov rsi, r9
    rsi = v4973;

    // 0x1807e6ddc: mov r10, r15
    r10 = v4937;

    // 0x1807e6ddf: xor r10, rdi
    r10 = v5002;

    // 0x1807e6de6: mov rcx, r10
    rcx = v5013;

    // 0x1807e6ded: mov r11, r10
    r11 = v5013;

    // 0x1807e6e1f: mov r8, r15
    r8 = v4937;

    // 0x1807e6e22: xor r8, rdi
    r8 = v5080;

    // 0x1807e6e29: mov rcx, r8
    rcx = v5091;

    // 0x1807e6e30: mov r10, r8
    r10 = v5091;

    // 0x1807e6e51: imul rdx, rbx
    rdx = t47;

    // 0x1807e6e55: mov r13, qword ptr [rbp - 0xa0]
    r13 = v2794;

    // 0x1807e6e5f: mov r11, qword ptr [rbp - 0x78]
    r11 = v3889;

    // 0x1807e6e74: sub r8, rdx
    r8 = t48;

    // 0x1807e6e77: imul r8, rdi
    r8 = v5177;

    // 0x1807e6e7e: sete bl
    rbx = t49;

    // 0x1807e6e8b: mov r9, r15
    r9 = v4937;

    // 0x1807e6e92: xor r9, rdi
    r9 = v5198;

    // 0x1807e6e99: mov rcx, r9
    rcx = v5220;

    // 0x1807e6ea0: mov r10, r9
    r10 = v5220;

    // 0x1807e6eb1: mov r9, r11
    r9 = v5155;

    // 0x1807e6edc: mov r10, rdi
    r10 = v5299;

    // 0x1807e6eed: mov r9, r15
    r9 = v4937;

    // 0x1807e6ef0: xor r9, rdi
    r9 = v5305;

    // 0x1807e6ef7: mov rcx, r9
    rcx = v5316;

    // 0x1807e6efe: mov r11, r9
    r11 = v5316;

    // 0x1807e6f19: add r8, rdx
    r8 = t50;

    // 0x1807e6f1c: sub r11, r8
    r11 = t51;

    // 0x1807e6f29: add r15, r11
    r15 = t52;

    // 0x1807e6f36: mov rsi, rbx
    rsi = v5297;

    // 0x1807e6f40: mov rcx, rsi
    rcx = v5418;

    // 0x1807e6f47: mov rdx, rsi
    rdx = v5418;

    // 0x1807e6f55: add r15, r8
    r15 = v5381;

    // 0x1807e6f69: mov rdi, rbx
    rdi = v5297;

    // 0x1807e6f73: mov rcx, rdi
    rcx = v5481;

    // 0x1807e6f7a: mov rax, rdi
    rax = v5481;

    // 0x1807e6f98: mov rdi, rbx
    rdi = v5297;

    // 0x1807e6fa6: mov rcx, rdi
    rcx = v5550;

    // 0x1807e6fad: mov r8, rdi
    r8 = v5550;

    // 0x1807e6fe8: mov rdi, rbx
    rdi = v5297;

    // 0x1807e6ff2: mov rcx, rdi
    rcx = v5633;

    // 0x1807e6ff9: mov r8, rdi
    r8 = v5633;

    // 0x1807e701a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3213;

    // 0x1807e7023: mov rbx, r13
    rbx = v5151;

    // 0x1807e7030: sub r9, r15
    r9 = t53;

    // 0x1807e7052: mov r8, qword ptr [rbp - 0x68]
    r8 = v3407;

    // 0x1807e7056: xor r8, rax
    r8 = v5745;

    // 0x1807e705d: mov rcx, r8
    rcx = v5756;

    // 0x1807e7064: mov rdx, r8
    rdx = v5756;

    // 0x1807e707c: mov rdi, rdx
    rdi = v5806;

    // 0x1807e7089: mov r13, qword ptr [rbp - 0xe8]
    r13 = v3997;

    // 0x1807e7090: mov rsi, r13
    rsi = v5814;

    // 0x1807e7093: xor rsi, rdx
    rsi = t54;

    // 0x1807e7096: imul rsi, rdx
    rsi = t55;

    // 0x1807e709a: mov rcx, rsi
    rcx = v5825;

    // 0x1807e709d: shr rcx, 0x3c
    rcx = t56;

    // 0x1807e70a1: mov rax, rsi
    rax = v5825;

    // 0x1807e70a4: shr rax, 0x20
    rax = t57;

    // 0x1807e70a8: shr rax, cl
    rax = t58;

    // 0x1807e70af: mov r8, rdi
    r8 = v5854;

    // 0x1807e70b6: xor rax, rsi
    rax = t59;

    // 0x1807e70b9: imul rax, rdx
    rax = t60;

    // 0x1807e70c7: mov rsi, r13
    rsi = v5814;

    // 0x1807e70ca: xor rsi, rdx
    rsi = t61;

    // 0x1807e70cd: imul rsi, rdx
    rsi = t62;

    // 0x1807e70d1: mov rcx, rsi
    rcx = v5896;

    // 0x1807e70d4: shr rcx, 0x3c
    rcx = t63;

    // 0x1807e70d8: mov rdi, rsi
    rdi = v5896;

    // 0x1807e70db: shr rdi, 0x20
    rdi = t64;

    // 0x1807e70df: shr rdi, cl
    rdi = t65;

    // 0x1807e70e2: xor rdi, rsi
    rdi = t66;

    // 0x1807e70e5: imul rdi, rdx
    rdi = t67;

    // 0x1807e70e9: xor rdi, rax
    rdi = t68;

    // 0x1807e70f6: xor rdx, rdi
    rdx = t69;

    // 0x1807e7103: mov r11, r13
    r11 = v5814;

    // 0x1807e7106: xor r11, rdi
    r11 = t70;

    // 0x1807e7109: imul r11, rdi
    r11 = t71;

    // 0x1807e710d: mov rcx, r11
    rcx = v5963;

    // 0x1807e7110: shr rcx, 0x3c
    rcx = t72;

    // 0x1807e7114: mov rsi, r11
    rsi = v5963;

    // 0x1807e7117: shr rsi, 0x20
    rsi = t73;

    // 0x1807e711b: shr rsi, cl
    rsi = t74;

    // 0x1807e711e: xor rsi, r11
    rsi = t75;

    // 0x1807e7121: imul rsi, rdi
    rsi = t76;

    // 0x1807e7125: xor rsi, rax
    rsi = t77;

    // 0x1807e7132: mov r11, r13
    r11 = v5814;

    // 0x1807e7135: xor r11, rdi
    r11 = t78;

    // 0x1807e7138: imul r11, rdi
    r11 = t79;

    // 0x1807e713c: mov rcx, r11
    rcx = v6021;

    // 0x1807e713f: shr rcx, 0x3c
    rcx = t80;

    // 0x1807e7143: mov r14, r11
    r14 = v6021;

    // 0x1807e7146: shr r14, 0x20
    r14 = t81;

    // 0x1807e714a: shr r14, cl
    r14 = t82;

    // 0x1807e7157: xor rcx, rsi
    rcx = t83;

    // 0x1807e715a: or rcx, rdx
    rcx = t84;

    // 0x1807e715d: xor r14, r11
    r14 = t85;

    // 0x1807e7160: imul r14, rdi
    r14 = t86;

    // 0x1807e7164: xor r14, rax
    r14 = t87;

    // 0x1807e7171: xor rdi, r14
    rdi = t88;

    // 0x1807e7174: mov rsi, r8
    rsi = v5861;

    // 0x1807e7177: sub rsi, r15
    rsi = t89;

    // 0x1807e717a: sub rsi, r9
    rsi = v6095;

    // 0x1807e7187: add rsi, rdx
    rsi = t90;

    // 0x1807e718e: mov r8, qword ptr [rbp - 0x20]
    r8 = v2813;

    // 0x1807e719c: add r14, r15
    r14 = v5451;

    // 0x1807e71a9: sub rdx, r14
    rdx = t91;

    // 0x1807e71b4: or rdi, rcx
    rdi = t92;

    // 0x1807e71bc: sete cl
    rcx = t93;

    // 0x1807e71c2: mov r11, rcx
    r11 = v6173;

    // 0x1807e71cf: mov r8, r13
    r8 = v5814;

    // 0x1807e71d2: xor r8, rdi
    r8 = t94;

    // 0x1807e71d5: imul r8, rdi
    r8 = t95;

    // 0x1807e71d9: mov rcx, r8
    rcx = v6193;

    // 0x1807e71dc: shr rcx, 0x3c
    rcx = t96;

    // 0x1807e71e0: mov r13, r8
    r13 = v6193;

    // 0x1807e71e3: shr r13, 0x20
    r13 = t97;

    // 0x1807e71e7: shr r13, cl
    r13 = t98;

    // 0x1807e71ea: xor r13, r8
    r13 = t99;

    // 0x1807e71ed: imul r13, rdi
    r13 = t100;

    // 0x1807e71f1: xor r13, rax
    r13 = t101;

    // 0x1807e71f8: mov rax, r13
    rax = v6233;

    // 0x1807e71fb: sub rax, r15
    rax = t102;

    // 0x1807e71fe: sub rax, r9
    rax = v6253;

    // 0x1807e7201: sub rax, rsi
    rax = v6261;

    // 0x1807e7204: sub rax, rdx
    rax = v6269;

    // 0x1807e7211: add rcx, rax
    rcx = t103;

    // 0x1807e7214: add r14, qword ptr [rbp - 0xd8]
    r14 = t104;

    // 0x1807e721b: add r14, rdx
    r14 = v6295;

    // 0x1807e7230: add r14, rax
    r14 = t105;

    // 0x1807e7233: add r14, rcx
    r14 = v6328;

    // 0x1807e723c: mov r8, rbx
    r8 = v5700;

    // 0x1807e7241: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3919;

    // 0x1807e7248: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4472;

    // 0x1807e724c: sub rdx, rcx
    rdx = t106;

    // 0x1807e724f: or r10, r11
    r10 = v6180;

    // 0x1807e725a: add rdx, rcx
    rdx = v6361;

    // 0x1807e7261: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3932;

    // 0x1807e7265: sub rdx, rcx
    rdx = t107;

    // 0x1807e7270: mov r13, r10
    r13 = v6373;

    // 0x1807e7273: or r13, r9
    r13 = v6426;

    // 0x1807e7276: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3857;

    // 0x1807e727d: or r9, rdi
    r9 = v6442;

    // 0x1807e7280: or rdi, qword ptr [rbp - 8]
    rdi = v5712;

    // 0x1807e7284: or rdi, r13
    rdi = v6435;

    // 0x1807e7287: mov rsi, r12
    rsi = v5792;

    // 0x1807e728e: or rdi, r12
    rdi = v5792;

    // 0x1807e7291: mov r12, qword ptr [rbp - 0x28]
    r12 = v5345;

    // 0x1807e7295: or rdi, r12
    rdi = v6485;

    // 0x1807e729f: mov rax, rdx
    rax = v6416;

    // 0x1807e72a6: add rax, rcx
    rax = v6361;

    // 0x1807e72ad: or r13, qword ptr [rbp - 0xc8]
    r13 = v3183;

    // 0x1807e72b4: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4937;

    // 0x1807e72b8: mov rax, qword ptr [rbp - 0xf8]
    rax = v3958;

    // 0x1807e72bf: sub rax, rcx
    rax = v6539;

    // 0x1807e72c2: or r13, rsi
    r13 = v6530;

    // 0x1807e72c5: imul r13, rax
    r13 = v6541;

    // 0x1807e72c9: add r13, rcx
    r13 = v6556;

    // 0x1807e72d9: mov r8, qword ptr [rbp - 0x100]
    r8 = v3971;

    // 0x1807e72e0: sub r8, rbx
    r8 = t108;

    // 0x1807e72ed: add r8, rax
    r8 = t109;

    // 0x1807e72f0: or r9, r12
    r9 = v6485;

    // 0x1807e72f7: mov r10, qword ptr [rbp - 0x50]
    r10 = v4924;

    // 0x1807e7329: mov r15, r10
    r15 = v6608;

    // 0x1807e7330: mov r14, r10
    r14 = v6608;

    // 0x1807e7333: mov r12, r10
    r12 = v6608;

    // 0x1807e7370: mov rax, r12
    rax = v6678;

    // 0x1807e7394: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x1807e739b: mov rax, qword ptr [rbp - 0x20]
    rax = v6336;

    // 0x1807e73a3: mov rax, qword ptr [rbp - 0x30]
    rax = v6395;

    // 0x1807e73ac: mov rax, qword ptr [rbp - 0x38]
    rax = v6511;

    // 0x1807e73ba: seta al
    rax = t110;

    // 0x1807e73ec: add rbx, r9
    rbx = v6570;

    // 0x1807e73f5: sub r8, r9
    r8 = v6589;

    // 0x1807e73fd: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5792;

    // 0x1807e7401: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6373;

    // 0x1807e7405: or rcx, rdx
    rcx = v6996;

    // 0x1807e7408: sub r8, rax
    r8 = v6982;

    // 0x1807e740f: add rax, rbx
    rax = v6958;

    // 0x1807e741f: add rcx, r8
    rcx = v7013;

    // 0x1807e742a: mov rax, qword ptr [rbp - 0x110]
    rax = v3984;

    // 0x1807e7431: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4924;

    // 0x1807e7435: sub rcx, rax
    rcx = t111;

    // 0x1807e743c: add rcx, rax
    rcx = v7054;

    // 0x1807e7451: add r9, qword ptr [rbp - 0x108]
    r9 = t112;

    // 0x1807e7462: mov r15, qword ptr [rbp - 0xd0]
    r15 = v2792;

    // 0x1807e7477: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3394;

    // 0x1807e747e: lea rbx, [r10 + r13]
    rbx = v7107;

    // 0x1807e7482: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4942;

    // 0x1807e7486: imul rbx, rcx
    rbx = t113;

    // 0x1807e748a: imul r9, rcx
    r9 = t114;

    // 0x1807e749f: imul rdx, rcx
    rdx = t115;

    // 0x1807e74b1: imul r14, rcx
    r14 = t116;

    // 0x1807e74b5: imul rcx, r15
    rcx = t117;

    // 0x1807e74c3: imul rdx, rcx
    rdx = t118;

    // 0x1807e74c7: add rdx, rax
    rdx = t119;

    // 0x1807e74d4: imul rsi, rcx
    rsi = t120;

    // 0x1807e74e2: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2794;

    // 0x1807e7517: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4062;

    // 0x1807e751e: mov rax, qword ptr [rbp - 0x40]
    rax = v4457;

    // 0x1807e7522: sub rax, rcx
    rax = t121;

    // 0x1807e7525: mov r11, qword ptr [rbp - 0x10]
    r11 = v6373;

    // 0x1807e752d: add rax, rcx
    rax = v7225;

    // 0x1807e7534: imul ecx, r8d
    rcx = t122;

    // 0x1807e7538: xor rcx, rdi
    rcx = t123;

    // 0x1807e753b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5345;

    // 0x1807e753f: or rdi, qword ptr [rbp - 8]
    rdi = v5712;

    // 0x1807e7543: sub r13, rbx
    r13 = t124;

    // 0x1807e7546: add rcx, r13
    rcx = t125;

    // 0x1807e7549: mov rax, qword ptr [rbp - 0x58]
    rax = v5157;

    // 0x1807e754d: imul rcx, rax
    rcx = v7291;

    // 0x1807e7551: sub r13, rcx
    r13 = t126;

    // 0x1807e7554: mov r8, r10
    r8 = v7109;

    // 0x1807e7557: add r8, r13
    r8 = v7305;

    // 0x1807e7565: or rdi, rax
    rdi = v7299;

    // 0x1807e7576: add r8, rsi
    r8 = t127;

    // 0x1807e7579: imul r8, rdi
    r8 = v7351;

    // 0x1807e757d: add rdx, r8
    rdx = t128;

    // 0x1807e7580: sub rsi, r8
    rsi = t129;

    // 0x1807e7591: mov r10, qword ptr [rbp - 0x18]
    r10 = v5792;

    // 0x1807e7595: mov r8, r10
    r8 = v7385;

    // 0x1807e759c: add rdi, rsi
    rdi = t130;

    // 0x1807e759f: add rdx, r8
    rdx = v7363;

    // 0x1807e75a2: sub rdi, r8
    rdi = v7393;

    // 0x1807e75a5: mov r8, r11
    r8 = v7237;

    // 0x1807e75ac: add rdi, rdx
    rdi = v7401;

    // 0x1807e75af: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2673;

    // 0x1807e75bd: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4010;

    // 0x1807e75c4: mov rax, qword ptr [rbp - 0x120]
    rax = v4442;

    // 0x1807e75cb: sub rax, rsi
    rax = t131;

    // 0x1807e75d2: add rax, rsi
    rax = v7444;

    // 0x1807e75dc: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4023;

    // 0x1807e75e3: mov rax, qword ptr [rbp - 0x118]
    rax = v4502;

    // 0x1807e75f1: add rax, rdx
    rax = v7479;

    // 0x1807e75fb: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4036;

    // 0x1807e7602: mov rax, qword ptr [rbp - 0x90]
    rax = v4487;

    // 0x1807e7609: sub rax, rdx
    rax = t132;

    // 0x1807e7610: add rax, rdx
    rax = v7514;

    // 0x1807e761a: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4049;

    // 0x1807e7621: mov rax, qword ptr [rbp - 0x98]
    rax = v4517;

    // 0x1807e7628: sub rax, rdx
    rax = t133;

    // 0x1807e762f: add rax, rdx
    rax = v7549;

    // 0x1807e7648: add rdx, r13
    rdx = t134;

    // 0x1807e764b: mov esi, esi
    rsi = t135;

    // 0x1807e764d: add rsi, r13
    rsi = t136;

    // 0x1807e7650: add rcx, rbx
    rcx = t137;

    // 0x1807e7653: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v7323;

    // 0x1807e765a: sub rdx, rdi
    rdx = v7590;

    // 0x1807e765d: sub rsi, rdi
    rsi = v7601;

    // 0x1807e7660: add rcx, rdi
    rcx = v7609;

    // 0x1807e7667: sub rsi, rdx
    rsi = v7627;

    // 0x1807e766a: add rcx, rdx
    rcx = v7635;

    // 0x1807e7677: add rdx, rcx
    rdx = t138;

    // 0x1807e767e: add rdx, rsi
    rdx = v7665;

    // 0x1807e7688: mov rax, qword ptr [rbp - 0x40]
    rax = v7243;

    // 0x1807e7693: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4075;

    // 0x1807e769a: mov rax, qword ptr [rbp - 0x48]
    rax = v4937;

    // 0x1807e769e: sub rcx, rax
    rcx = v7709;

    // 0x1807e76a9: add rcx, rax
    rcx = v7711;

    // 0x1807e76b3: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5854;

    // 0x1807e76b7: sub rsi, r9
    rsi = t139;

    // 0x1807e76c4: add rsi, rcx
    rsi = t140;

    // 0x1807e76cb: sub rax, r9
    rax = t141;

    // 0x1807e76ce: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3906;

    // 0x1807e76d5: sub rax, rsi
    rax = v7768;

    // 0x1807e76d8: sub rax, rdi
    rax = t142;

    // 0x1807e76e5: add rcx, rax
    rcx = t143;

    // 0x1807e76e8: add r9, rdi
    r9 = t144;

    // 0x1807e76eb: add r9, rsi
    r9 = v7804;

    // 0x1807e76f8: add rdx, r9
    rdx = t145;

    // 0x1807e76ff: add rdx, rcx
    rdx = v7822;

    // 0x1807e7727: add rax, qword ptr [rbp - 0x68]
    rax = t146;

    // 0x1807e7730: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3945;

    // 0x1807e7747: add rcx, rax
    rcx = v7900;

    // 0x1807e7751: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5345;

    // 0x1807e7755: or rcx, qword ptr [rbp - 0x58]
    rcx = v5157;

    // 0x1807e7763: add rax, r14
    rax = t147;

    // 0x1807e7766: imul rax, rcx
    rax = v7938;

    // 0x1807e776a: sub r14, rax
    r14 = t148;

    // 0x1807e7777: add rcx, r14
    rcx = t149;

    // 0x1807e777f: sub r14, rcx
    r14 = v7950;

    // 0x1807e7786: sub r14, r10
    r14 = v7972;

    // 0x1807e7793: add rdx, r14
    rdx = t150;

    // 0x1807e779a: mov r8, qword ptr [rbp - 0x38]
    r8 = v7133;

    // 0x1807e779e: add r8, rsi
    r8 = t151;

    // 0x1807e77a1: add r8, rax
    r8 = t152;

    // 0x1807e77a4: add r8, rcx
    r8 = v8016;

    // 0x1807e77a7: add r8, r10
    r8 = v8024;

    // 0x1807e77aa: add r8, rdx
    r8 = v8032;

    // 0x1807e77b7: add rax, r8
    rax = t153;

    // 0x1807e77ba: add rax, qword ptr [rbp - 0x20]
    rax = t154;

    // 0x1807e77be: mov r12, r11
    r12 = v7431;

    // 0x1807e77c8: pop rbp
    rbp = v2057;

    // 0x1803d951c: mov rsp, r12
    rsp = v8066;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6859;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6872;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6560;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7035;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7070;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7460;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7495;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7530;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7565;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7677;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7696;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7725;

    // 0x180390143: pop rax
    rax = v8148;

    // 0x18039025e: pop rbx
    rbx = v8128;

    // 0x18039025f: pop rax
    rax = v8226;

    // 0x1803901b4: pop rax
    rax = v8353;

    // 0x18158903e: mov rax, qword ptr [r12]
    rax = v8780;

    // 0x1807e665c: mov rbp, rsp
    rbp = v8873;

    // 0x1807e6666: mov r15, qword ptr [r12 + 0xc0]
    r15 = v8501;

    // 0x1807e666e: mov rdx, qword ptr [r12 + 0x198]
    rdx = v8834;

    // 0x1807e67fc: mov rbx, r15
    rbx = v8895;

    // 0x1807e6815: mov r9, r15
    r9 = v8895;

    // 0x1807e6854: mov rdx, r12
    rdx = v8776;

    // 0x1807e6873: mov rax, qword ptr [rdx + 0x170]
    rax = v8514;

    // 0x1807e6881: mov r14d, eax
    r14 = t155;

    // 0x1807e688e: mov rax, r14
    rax = v9511;

    // 0x1807e6891: xor rax, r13
    rax = t156;

    // 0x1807e6894: imul rax, r13
    rax = t157;

    // 0x1807e6898: mov rcx, rax
    rcx = v9524;

    // 0x1807e689b: shr rcx, 0x3c
    rcx = t158;

    // 0x1807e689f: mov rsi, rax
    rsi = v9524;

    // 0x1807e68a2: shr rsi, 0x20
    rsi = t159;

    // 0x1807e68a6: shr rsi, cl
    rsi = t160;

    // 0x1807e68a9: or r10, r12
    r10 = v9490;

    // 0x1807e68ac: xor rsi, rax
    rsi = t161;

    // 0x1807e68af: imul rsi, r13
    rsi = t162;

    // 0x1807e68bd: mov r12, r14
    r12 = v9511;

    // 0x1807e68c0: xor r12, rax
    r12 = t163;

    // 0x1807e68c3: imul r12, rax
    r12 = t164;

    // 0x1807e68c7: mov rcx, r12
    rcx = v9582;

    // 0x1807e68ca: shr rcx, 0x3c
    rcx = t165;

    // 0x1807e68ce: mov rdx, r12
    rdx = v9582;

    // 0x1807e68d1: shr rdx, 0x20
    rdx = t166;

    // 0x1807e68d5: shr rdx, cl
    rdx = t167;

    // 0x1807e68d8: xor rdx, r12
    rdx = t168;

    // 0x1807e68db: imul rdx, rax
    rdx = t169;

    // 0x1807e68df: xor rsi, rdx
    rsi = t170;

    // 0x1807e68ec: xor r13, rsi
    r13 = t171;

    // 0x1807e68f9: mov rsi, r14
    rsi = v9511;

    // 0x1807e6900: xor rsi, rax
    rsi = t172;

    // 0x1807e6903: imul rsi, rax
    rsi = t173;

    // 0x1807e6907: mov rcx, rsi
    rcx = v9660;

    // 0x1807e690a: shr rcx, 0x3c
    rcx = t174;

    // 0x1807e690e: mov r12, rsi
    r12 = v9660;

    // 0x1807e6911: shr r12, 0x20
    r12 = t175;

    // 0x1807e6915: shr r12, cl
    r12 = t176;

    // 0x1807e6918: xor r12, rsi
    r12 = t177;

    // 0x1807e691b: imul r12, rax
    r12 = t178;

    // 0x1807e691f: xor r12, rdx
    r12 = t179;

    // 0x1807e6930: xor rax, r12
    rax = t180;

    // 0x1807e694a: or rax, r13
    rax = t181;

    // 0x1807e694d: sete r12b
    r12 = t182;

    // 0x1807e695b: xor r14, rsi
    r14 = t183;

    // 0x1807e695e: imul r14, rsi
    r14 = t184;

    // 0x1807e6962: mov rcx, r14
    rcx = v9772;

    // 0x1807e6965: shr rcx, 0x3c
    rcx = t185;

    // 0x1807e6969: mov r13, r14
    r13 = v9772;

    // 0x1807e696c: shr r13, 0x20
    r13 = t186;

    // 0x1807e6970: shr r13, cl
    r13 = t187;

    // 0x1807e6973: xor r13, r14
    r13 = t188;

    // 0x1807e6976: imul r13, rsi
    r13 = t189;

    // 0x1807e697a: xor r13, rdx
    r13 = t190;

    // 0x1807e698f: sete al
    rax = t191;

    // 0x1807e6992: and eax, r12d
    rax = t192;

    // 0x1807e6999: imul r15, rax
    r15 = t193;

    // 0x1807e699d: add r15, r10
    r15 = t194;

    // 0x1807e69a0: mov r13, qword ptr [rbp - 0x18]
    r13 = v9316;

    // 0x1807e69a4: imul r15, r13
    r15 = v9856;

    // 0x1807e69b2: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8897;

    // 0x1807e69bf: sub rax, r15
    rax = t195;

    // 0x1807e69cc: add rdx, rax
    rdx = t196;

    // 0x1807e69cf: mov rsi, r11
    rsi = v9737;

    // 0x1807e69d2: add r15, r11
    r15 = t197;

    // 0x1807e69d9: mov r15, qword ptr [rbp - 0x20]
    r15 = v8916;

    // 0x1807e6a0e: mov rdx, rcx
    rdx = v9872;

    // 0x1807e6a15: mov r11, r10
    r11 = v9994;

    // 0x1807e6a1c: mov rax, qword ptr [rbp - 0xa8]
    rax = v8776;

    // 0x1807e6a23: mov rcx, qword ptr [rax]
    rcx = v8813;

    // 0x1807e6a2d: mov rcx, qword ptr [rax + 8]
    rcx = v8094;

    // 0x1807e6a38: mov rcx, qword ptr [rax + 0x38]
    rcx = v8100;

    // 0x1807e6a40: mov rcx, qword ptr [rax + 0x50]
    rcx = v8337;

    // 0x1807e6a4b: mov rcx, qword ptr [rax + 0x78]
    rcx = v8160;

    // 0x1807e6a56: mov rcx, qword ptr [rax + 0x80]
    rcx = v8110;

    // 0x1807e6a64: mov rcx, qword ptr [rax + 0xb8]
    rcx = v8120;

    // 0x1807e6a72: mov rcx, qword ptr [rax + 0xc8]
    rcx = v8122;

    // 0x1807e6a80: mov rcx, qword ptr [rax + 0xf0]
    rcx = v8350;

    // 0x1807e6a8e: mov rcx, qword ptr [rax + 0xf8]
    rcx = v8130;

    // 0x1807e6a9c: mov rcx, qword ptr [rax + 0x120]
    rcx = v8136;

    // 0x1807e6aaa: mov rcx, qword ptr [rax + 0x138]
    rcx = v8140;

    // 0x1807e6ab8: mov rcx, qword ptr [rax + 0x178]
    rcx = v8150;

    // 0x1807e6ac6: mov rcx, qword ptr [rax + 0x190]
    rcx = v8154;

    // 0x1807e6ad4: mov rax, qword ptr [rbp - 0x48]
    rax = v8948;

    // 0x1807e6ae9: mov r14, rdx
    r14 = v9992;

    // 0x1807e6aec: mov r10, qword ptr [rbp - 0xd0]
    r10 = v8895;

    // 0x1807e6af3: mov rdx, r10
    rdx = v10217;

    // 0x1807e6b09: imul rcx, r11
    rcx = v10239;

    // 0x1807e6b16: mov r11, r10
    r11 = v10217;

    // 0x1807e6b2d: mov r10, rax
    r10 = v10283;

    // 0x1807e6b57: or r8, rax
    r8 = v10336;

    // 0x1807e6b6b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9834;

    // 0x1807e6b6f: imul rax, rsi
    rax = t198;

    // 0x1807e6b73: add rax, r8
    rax = t199;

    // 0x1807e6b89: imul rax, r13
    rax = v10376;

    // 0x1807e6b8d: add r12, rax
    r12 = t200;

    // 0x1807e6b90: sub rdx, rax
    rdx = t201;

    // 0x1807e6b9d: add r8, rdx
    r8 = t202;

    // 0x1807e6be2: add rax, rcx
    rax = v10527;

    // 0x1807e6bec: mov rcx, qword ptr [rbp - 8]
    rcx = v9128;

    // 0x1807e6bf0: mov rcx, qword ptr [rcx + r14]
    rcx = v10193;

    // 0x1807e6bfb: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9151;

    // 0x1807e6bff: mov rcx, qword ptr [rcx + r14]
    rcx = v10193;

    // 0x1807e6c07: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9174;

    // 0x1807e6c0b: mov rcx, qword ptr [rcx + r14]
    rcx = v10193;

    // 0x1807e6c13: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9197;

    // 0x1807e6c17: mov rcx, qword ptr [rcx + r14]
    rcx = v10193;

    // 0x1807e6c22: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9220;

    // 0x1807e6c26: mov rcx, qword ptr [rcx + r14]
    rcx = v10193;

    // 0x1807e6c31: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9243;

    // 0x1807e6c35: mov rcx, qword ptr [rcx + r14]
    rcx = v10193;

    // 0x1807e6c40: imul rax, rsi
    rax = t203;

    // 0x1807e6c44: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v9286;

    // 0x1807e6c4b: or rcx, r15
    rcx = v9928;

    // 0x1807e6c51: sub r14, rax
    r14 = t204;

    // 0x1807e6c62: mov r15, qword ptr [rbp - 0xc0]
    r15 = v10115;

    // 0x1807e6c69: mov r11, r15
    r11 = v10670;

    // 0x1807e6c6c: xor r11, rdx
    r11 = t205;

    // 0x1807e6c6f: imul r11, rdx
    r11 = t206;

    // 0x1807e6c73: mov rcx, r11
    rcx = v10681;

    // 0x1807e6c76: shr rcx, 0x3c
    rcx = t207;

    // 0x1807e6c7a: mov r9, r11
    r9 = v10681;

    // 0x1807e6c7d: shr r9, 0x20
    r9 = t208;

    // 0x1807e6c81: shr r9, cl
    r9 = t209;

    // 0x1807e6c8e: mov rbx, r15
    rbx = v10670;

    // 0x1807e6c91: xor rbx, rdi
    rbx = t210;

    // 0x1807e6c94: imul rbx, rdi
    rbx = t211;

    // 0x1807e6c98: mov rcx, rbx
    rcx = v10721;

    // 0x1807e6c9b: shr rcx, 0x3c
    rcx = t212;

    // 0x1807e6c9f: mov r10, rbx
    r10 = v10721;

    // 0x1807e6ca2: shr r10, 0x20
    r10 = t213;

    // 0x1807e6ca6: shr r10, cl
    r10 = t214;

    // 0x1807e6ca9: xor r9, r11
    r9 = t215;

    // 0x1807e6cac: imul r9, rdx
    r9 = t216;

    // 0x1807e6cb0: xor r10, rbx
    r10 = t217;

    // 0x1807e6cb3: imul r10, rdi
    r10 = t218;

    // 0x1807e6cc1: mov r11, r15
    r11 = v10670;

    // 0x1807e6cc4: xor r11, rdi
    r11 = t219;

    // 0x1807e6cc7: imul r11, rdi
    r11 = t220;

    // 0x1807e6ccb: mov rcx, r11
    rcx = v10783;

    // 0x1807e6cce: shr rcx, 0x3c
    rcx = t221;

    // 0x1807e6cd2: mov rdx, r11
    rdx = v10783;

    // 0x1807e6cd5: shr rdx, 0x20
    rdx = t222;

    // 0x1807e6cd9: shr rdx, cl
    rdx = t223;

    // 0x1807e6cdc: xor rdx, r11
    rdx = t224;

    // 0x1807e6cdf: imul rdx, rdi
    rdx = t225;

    // 0x1807e6ce3: xor rdx, r9
    rdx = t226;

    // 0x1807e6cf0: mov r11, r15
    r11 = v10670;

    // 0x1807e6cf3: xor r11, rdi
    r11 = t227;

    // 0x1807e6cf6: imul r11, rdi
    r11 = t228;

    // 0x1807e6cfa: mov rcx, r11
    rcx = v10841;

    // 0x1807e6cfd: shr rcx, 0x3c
    rcx = t229;

    // 0x1807e6d01: mov rbx, r11
    rbx = v10841;

    // 0x1807e6d04: shr rbx, 0x20
    rbx = t230;

    // 0x1807e6d08: shr rbx, cl
    rbx = t231;

    // 0x1807e6d15: xor rcx, rdx
    rcx = t232;

    // 0x1807e6d18: xor rbx, r11
    rbx = t233;

    // 0x1807e6d1b: imul rbx, rdi
    rbx = t234;

    // 0x1807e6d1f: xor rbx, r9
    rbx = t235;

    // 0x1807e6d2c: xor rdi, rbx
    rdi = t236;

    // 0x1807e6d2f: xor r10, r9
    r10 = t237;

    // 0x1807e6d43: add rdx, r10
    rdx = t238;

    // 0x1807e6d48: or rdi, rcx
    rdi = t239;

    // 0x1807e6d4b: sete bl
    rbx = t240;

    // 0x1807e6d58: mov r11, r15
    r11 = v10670;

    // 0x1807e6d5b: xor r11, rdi
    r11 = t241;

    // 0x1807e6d5e: imul r11, rdi
    r11 = t242;

    // 0x1807e6d62: mov rcx, r11
    rcx = v10961;

    // 0x1807e6d65: shr rcx, 0x3c
    rcx = t243;

    // 0x1807e6d69: mov r15, r11
    r15 = v10961;

    // 0x1807e6d6c: shr r15, 0x20
    r15 = t244;

    // 0x1807e6d70: shr r15, cl
    r15 = t245;

    // 0x1807e6d73: xor r15, r11
    r15 = t246;

    // 0x1807e6d76: imul r15, rdi
    r15 = t247;

    // 0x1807e6d7a: xor r15, r9
    r15 = t248;

    // 0x1807e6d8c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v9909;

    // 0x1807e6d90: mov rsi, qword ptr [rbp - 0x60]
    rsi = v9930;

    // 0x1807e6da0: sete dil
    rdi = t249;

    // 0x1807e6da4: and edi, ebx
    rdi = t250;

    // 0x1807e6da6: mov rbx, rdi
    rbx = v11047;

    // 0x1807e6db7: mov r9, r15
    r9 = v11042;

    // 0x1807e6dba: xor r9, r8
    r9 = v11067;

    // 0x1807e6dc1: mov rcx, r9
    rcx = v11078;

    // 0x1807e6dc8: mov rsi, r9
    rsi = v11078;

    // 0x1807e6ddc: mov r10, r15
    r10 = v11042;

    // 0x1807e6ddf: xor r10, rdi
    r10 = v11107;

    // 0x1807e6de6: mov rcx, r10
    rcx = v11118;

    // 0x1807e6ded: mov r11, r10
    r11 = v11118;

    // 0x1807e6e1f: mov r8, r15
    r8 = v11042;

    // 0x1807e6e22: xor r8, rdi
    r8 = v11185;

    // 0x1807e6e29: mov rcx, r8
    rcx = v11196;

    // 0x1807e6e30: mov r10, r8
    r10 = v11196;

    // 0x1807e6e51: imul rdx, rbx
    rdx = t251;

    // 0x1807e6e55: mov r13, qword ptr [rbp - 0xa0]
    r13 = v8897;

    // 0x1807e6e5f: mov r11, qword ptr [rbp - 0x78]
    r11 = v9994;

    // 0x1807e6e74: sub r8, rdx
    r8 = t252;

    // 0x1807e6e77: imul r8, rdi
    r8 = v11282;

    // 0x1807e6e7e: sete bl
    rbx = t253;

    // 0x1807e6e8b: mov r9, r15
    r9 = v11042;

    // 0x1807e6e92: xor r9, rdi
    r9 = v11303;

    // 0x1807e6e99: mov rcx, r9
    rcx = v11325;

    // 0x1807e6ea0: mov r10, r9
    r10 = v11325;

    // 0x1807e6eb1: mov r9, r11
    r9 = v11260;

    // 0x1807e6ed0: lea rax, [rax + rcx]
    rax = t254;

    // 0x1807e6edc: mov r10, rdi
    r10 = v11404;

    // 0x1807e6eed: mov r9, r15
    r9 = v11042;

    // 0x1807e6ef0: xor r9, rdi
    r9 = v11410;

    // 0x1807e6ef7: mov rcx, r9
    rcx = v11421;

    // 0x1807e6efe: mov r11, r9
    r11 = v11421;

    // 0x1807e6f19: add r8, rdx
    r8 = t255;

    // 0x1807e6f1c: sub r11, r8
    r11 = t256;

    // 0x1807e6f29: add r15, r11
    r15 = t257;

    // 0x1807e6f36: mov rsi, rbx
    rsi = v11402;

    // 0x1807e6f39: xor rsi, rax
    rsi = v11512;

    // 0x1807e6f40: mov rcx, rsi
    rcx = v11523;

    // 0x1807e6f47: mov rdx, rsi
    rdx = v11523;

    // 0x1807e6f55: add r15, r8
    r15 = v11486;

    // 0x1807e6f69: mov rdi, rbx
    rdi = v11402;

    // 0x1807e6f6c: xor rdi, rsi
    rdi = v11575;

    // 0x1807e6f73: mov rcx, rdi
    rcx = v11586;

    // 0x1807e6f7a: mov rax, rdi
    rax = v11586;

    // 0x1807e6f98: mov rdi, rbx
    rdi = v11402;

    // 0x1807e6f9f: xor rdi, rsi
    rdi = v11633;

    // 0x1807e6fa6: mov rcx, rdi
    rcx = v11655;

    // 0x1807e6fad: mov r8, rdi
    r8 = v11655;

    // 0x1807e6fe8: mov rdi, rbx
    rdi = v11402;

    // 0x1807e6feb: xor rdi, rsi
    rdi = v11727;

    // 0x1807e6ff2: mov rcx, rdi
    rcx = v11738;

    // 0x1807e6ff9: mov r8, rdi
    r8 = v11738;

    // 0x1807e701a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9316;

    // 0x1807e7023: mov rbx, r13
    rbx = v11256;

    // 0x1807e7030: sub r9, r15
    r9 = t258;

    // 0x1807e703a: imul r9, rcx
    r9 = v11809;

    // 0x1807e7052: mov r8, qword ptr [rbp - 0x68]
    r8 = v9511;

    // 0x1807e7056: xor r8, rax
    r8 = t259;

    // 0x1807e7059: imul r8, rax
    r8 = t260;

    // 0x1807e705d: mov rcx, r8
    rcx = v11861;

    // 0x1807e7060: shr rcx, 0x3c
    rcx = t261;

    // 0x1807e7064: mov rdx, r8
    rdx = v11861;

    // 0x1807e7067: shr rdx, 0x20
    rdx = t262;

    // 0x1807e706b: shr rdx, cl
    rdx = t263;

    // 0x1807e706e: or r12d, dword ptr [rbp - 0x10]
    r12 = t192;

    // 0x1807e7072: and r12d, edi
    r12 = t264;

    // 0x1807e7075: xor rdx, r8
    rdx = t265;

    // 0x1807e7078: imul rdx, rax
    rdx = t266;

    // 0x1807e707c: mov rdi, rdx
    rdi = v11912;

    // 0x1807e7089: mov r13, qword ptr [rbp - 0xe8]
    r13 = v10102;

    // 0x1807e7090: mov rsi, r13
    rsi = v11920;

    // 0x1807e7093: xor rsi, rdx
    rsi = t267;

    // 0x1807e7096: imul rsi, rdx
    rsi = t268;

    // 0x1807e709a: mov rcx, rsi
    rcx = v11931;

    // 0x1807e709d: shr rcx, 0x3c
    rcx = t269;

    // 0x1807e70a1: mov rax, rsi
    rax = v11931;

    // 0x1807e70a4: shr rax, 0x20
    rax = t270;

    // 0x1807e70a8: shr rax, cl
    rax = t271;

    // 0x1807e70ab: xor rdi, qword ptr [rbp - 0x70]
    rdi = t272;

    // 0x1807e70af: mov r8, rdi
    r8 = v11960;

    // 0x1807e70b6: xor rax, rsi
    rax = t273;

    // 0x1807e70b9: imul rax, rdx
    rax = t274;

    // 0x1807e70c7: mov rsi, r13
    rsi = v11920;

    // 0x1807e70ca: xor rsi, rdx
    rsi = t275;

    // 0x1807e70cd: imul rsi, rdx
    rsi = t276;

    // 0x1807e70d1: mov rcx, rsi
    rcx = v12002;

    // 0x1807e70d4: shr rcx, 0x3c
    rcx = t277;

    // 0x1807e70d8: mov rdi, rsi
    rdi = v12002;

    // 0x1807e70db: shr rdi, 0x20
    rdi = t278;

    // 0x1807e70df: shr rdi, cl
    rdi = t279;

    // 0x1807e70e2: xor rdi, rsi
    rdi = t280;

    // 0x1807e70e5: imul rdi, rdx
    rdi = t281;

    // 0x1807e70e9: xor rdi, rax
    rdi = t282;

    // 0x1807e70f6: xor rdx, rdi
    rdx = t283;

    // 0x1807e7103: mov r11, r13
    r11 = v11920;

    // 0x1807e7106: xor r11, rdi
    r11 = t284;

    // 0x1807e7109: imul r11, rdi
    r11 = t285;

    // 0x1807e710d: mov rcx, r11
    rcx = v12069;

    // 0x1807e7110: shr rcx, 0x3c
    rcx = t286;

    // 0x1807e7114: mov rsi, r11
    rsi = v12069;

    // 0x1807e7117: shr rsi, 0x20
    rsi = t287;

    // 0x1807e711b: shr rsi, cl
    rsi = t288;

    // 0x1807e711e: xor rsi, r11
    rsi = t289;

    // 0x1807e7121: imul rsi, rdi
    rsi = t290;

    // 0x1807e7125: xor rsi, rax
    rsi = t291;

    // 0x1807e7132: mov r11, r13
    r11 = v11920;

    // 0x1807e7135: xor r11, rdi
    r11 = t292;

    // 0x1807e7138: imul r11, rdi
    r11 = t293;

    // 0x1807e713c: mov rcx, r11
    rcx = v12127;

    // 0x1807e713f: shr rcx, 0x3c
    rcx = t294;

    // 0x1807e7143: mov r14, r11
    r14 = v12127;

    // 0x1807e7146: shr r14, 0x20
    r14 = t295;

    // 0x1807e714a: shr r14, cl
    r14 = t296;

    // 0x1807e7157: xor rcx, rsi
    rcx = t297;

    // 0x1807e715a: or rcx, rdx
    rcx = t298;

    // 0x1807e715d: xor r14, r11
    r14 = t299;

    // 0x1807e7160: imul r14, rdi
    r14 = t300;

    // 0x1807e7164: xor r14, rax
    r14 = t301;

    // 0x1807e7171: xor rdi, r14
    rdi = t302;

    // 0x1807e7174: mov rsi, r8
    rsi = v11967;

    // 0x1807e7177: sub rsi, r15
    rsi = t303;

    // 0x1807e717a: sub rsi, r9
    rsi = t304;

    // 0x1807e7187: add rsi, rdx
    rsi = t305;

    // 0x1807e718a: imul rsi, r12
    rsi = t306;

    // 0x1807e718e: mov r8, qword ptr [rbp - 0x20]
    r8 = v8916;

    // 0x1807e7198: lea r14, [r9 + rsi]
    r14 = t307;

    // 0x1807e719c: add r14, r15
    r14 = t308;

    // 0x1807e71a9: sub rdx, r14
    rdx = t309;

    // 0x1807e71b4: or rdi, rcx
    rdi = t310;

    // 0x1807e71bc: sete cl
    rcx = t311;

    // 0x1807e71c2: mov r11, rcx
    r11 = v12279;

    // 0x1807e71cf: mov r8, r13
    r8 = v11920;

    // 0x1807e71d2: xor r8, rdi
    r8 = t312;

    // 0x1807e71d5: imul r8, rdi
    r8 = t313;

    // 0x1807e71d9: mov rcx, r8
    rcx = v12299;

    // 0x1807e71dc: shr rcx, 0x3c
    rcx = t314;

    // 0x1807e71e0: mov r13, r8
    r13 = v12299;

    // 0x1807e71e3: shr r13, 0x20
    r13 = t315;

    // 0x1807e71e7: shr r13, cl
    r13 = t316;

    // 0x1807e71ea: xor r13, r8
    r13 = t317;

    // 0x1807e71ed: imul r13, rdi
    r13 = t318;

    // 0x1807e71f1: xor r13, rax
    r13 = t319;

    // 0x1807e71f8: mov rax, r13
    rax = v12339;

    // 0x1807e71fb: sub rax, r15
    rax = t320;

    // 0x1807e71fe: sub rax, r9
    rax = t321;

    // 0x1807e7201: sub rax, rsi
    rax = t322;

    // 0x1807e7204: sub rax, rdx
    rax = v12375;

    // 0x1807e7211: add rcx, rax
    rcx = t323;

    // 0x1807e7214: add r14, qword ptr [rbp - 0xd8]
    r14 = t324;

    // 0x1807e721b: add r14, rdx
    r14 = v12401;

    // 0x1807e7230: add r14, rax
    r14 = t325;

    // 0x1807e7233: add r14, rcx
    r14 = v12434;

    // 0x1807e723c: mov r8, rbx
    r8 = v11805;

    // 0x1807e7241: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v10024;

    // 0x1807e7248: mov rdx, qword ptr [rbp - 0x30]
    rdx = v10577;

    // 0x1807e724c: sub rdx, rcx
    rdx = t326;

    // 0x1807e724f: or r10, r11
    r10 = v12286;

    // 0x1807e725a: add rdx, rcx
    rdx = v12467;

    // 0x1807e7261: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10037;

    // 0x1807e7270: mov r13, r10
    r13 = v12479;

    // 0x1807e7273: or r13, r9
    r13 = v12532;

    // 0x1807e7276: mov rdi, qword ptr [rbp - 0x88]
    rdi = v9962;

    // 0x1807e727d: or r9, rdi
    r9 = v12548;

    // 0x1807e7280: or rdi, qword ptr [rbp - 8]
    rdi = v11817;

    // 0x1807e7284: or rdi, r13
    rdi = v12557;

    // 0x1807e7287: mov rsi, r12
    rsi = v11898;

    // 0x1807e728e: or rdi, r12
    rdi = t327;

    // 0x1807e7291: mov r12, qword ptr [rbp - 0x28]
    r12 = v11450;

    // 0x1807e7295: or rdi, r12
    rdi = v12584;

    // 0x1807e729f: mov rax, rdx
    rax = v12522;

    // 0x1807e72a6: add rax, rcx
    rax = v12467;

    // 0x1807e72ad: or r13, qword ptr [rbp - 0xc8]
    r13 = v9286;

    // 0x1807e72b4: mov rcx, qword ptr [rbp - 0x48]
    rcx = v11042;

    // 0x1807e72b8: mov rax, qword ptr [rbp - 0xf8]
    rax = v10063;

    // 0x1807e72bf: sub rax, rcx
    rax = v12645;

    // 0x1807e72c2: or r13, rsi
    r13 = v12571;

    // 0x1807e72c5: imul r13, rax
    r13 = t328;

    // 0x1807e72c9: add r13, rcx
    r13 = v12662;

    // 0x1807e72d9: mov r8, qword ptr [rbp - 0x100]
    r8 = v10076;

    // 0x1807e72f0: or r9, r12
    r9 = v12591;

    // 0x1807e72f7: mov r10, qword ptr [rbp - 0x50]
    r10 = v11029;

    // 0x1807e7329: mov r15, r10
    r15 = v12714;

    // 0x1807e7330: mov r14, r10
    r14 = v12714;

    // 0x1807e7333: mov r12, r10
    r12 = v12714;

    // 0x1807e7370: mov rax, r12
    rax = v12784;

    // 0x1807e7394: mov r12, qword ptr [rbp - 0xa8]
    r12 = v8776;

    // 0x1807e739b: mov rax, qword ptr [rbp - 0x20]
    rax = v12442;

    // 0x1807e73a3: mov rax, qword ptr [rbp - 0x30]
    rax = v12501;

    // 0x1807e73ac: mov rax, qword ptr [rbp - 0x38]
    rax = v12617;

    // 0x1807e73ba: seta al
    rax = t329;

    // 0x1807e73e9: add rax, rcx
    rax = v13054;

    // 0x1807e73ec: add rbx, r9
    rbx = v12676;

    // 0x1807e73f5: sub r8, r9
    r8 = v12695;

    // 0x1807e73f8: imul rax, qword ptr [rbp - 8]
    rax = v13080;

    // 0x1807e73fd: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11898;

    // 0x1807e7401: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12479;

    // 0x1807e7405: or rcx, rdx
    rcx = v13100;

    // 0x1807e740b: imul r8, rcx
    r8 = t330;

    // 0x1807e741f: add rcx, r8
    rcx = t331;

    // 0x1807e742a: mov rax, qword ptr [rbp - 0x110]
    rax = v10089;

    // 0x1807e7431: mov rcx, qword ptr [rbp - 0x50]
    rcx = v11029;

    // 0x1807e7435: sub rcx, rax
    rcx = t332;

    // 0x1807e743c: add rcx, rax
    rcx = v13160;

    // 0x1807e7451: add r9, qword ptr [rbp - 0x108]
    r9 = t333;

    // 0x1807e7462: mov r15, qword ptr [rbp - 0xd0]
    r15 = v8895;

    // 0x1807e7477: mov r10, qword ptr [rbp - 0xb0]
    r10 = v9497;

    // 0x1807e747e: lea rbx, [r10 + r13]
    rbx = t334;

    // 0x1807e7482: mov rcx, qword ptr [rbp - 0x80]
    rcx = v11047;

    // 0x1807e7486: imul rbx, rcx
    rbx = t335;

    // 0x1807e748a: imul r9, rcx
    r9 = t336;

    // 0x1807e749f: imul rdx, rcx
    rdx = t337;

    // 0x1807e74b1: imul r14, rcx
    r14 = t338;

    // 0x1807e74b5: imul rcx, r15
    rcx = t339;

    // 0x1807e74c3: imul rdx, rcx
    rdx = t340;

    // 0x1807e74c7: add rdx, rax
    rdx = t341;

    // 0x1807e74d4: imul rsi, rcx
    rsi = t342;

    // 0x1807e74e2: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8897;

    // 0x1807e7517: mov rcx, qword ptr [rbp - 0x128]
    rcx = v10167;

    // 0x1807e751e: mov rax, qword ptr [rbp - 0x40]
    rax = v10562;

    // 0x1807e7522: sub rax, rcx
    rax = t343;

    // 0x1807e7525: mov r11, qword ptr [rbp - 0x10]
    r11 = v12479;

    // 0x1807e752d: add rax, rcx
    rax = v13331;

    // 0x1807e7534: imul ecx, r8d
    rcx = t344;

    // 0x1807e7538: xor rcx, rdi
    rcx = t345;

    // 0x1807e753b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v11450;

    // 0x1807e753f: or rdi, qword ptr [rbp - 8]
    rdi = v11817;

    // 0x1807e7543: sub r13, rbx
    r13 = t346;

    // 0x1807e7546: add rcx, r13
    rcx = t347;

    // 0x1807e7549: mov rax, qword ptr [rbp - 0x58]
    rax = v11262;

    // 0x1807e754d: imul rcx, rax
    rcx = v13397;

    // 0x1807e7551: sub r13, rcx
    r13 = t348;

    // 0x1807e7554: mov r8, r10
    r8 = v13215;

    // 0x1807e7557: add r8, r13
    r8 = t349;

    // 0x1807e755a: imul r8, rdi
    r8 = v13421;

    // 0x1807e7565: or rdi, rax
    rdi = v13382;

    // 0x1807e7576: add r8, rsi
    r8 = t350;

    // 0x1807e7579: imul r8, rdi
    r8 = v13457;

    // 0x1807e757d: add rdx, r8
    rdx = t351;

    // 0x1807e7580: sub rsi, r8
    rsi = t352;

    // 0x1807e7591: mov r10, qword ptr [rbp - 0x18]
    r10 = v11898;

    // 0x1807e7595: mov r8, r10
    r8 = v13491;

    // 0x1807e7598: imul r8, rsi
    r8 = t353;

    // 0x1807e759c: add rdi, rsi
    rdi = t354;

    // 0x1807e759f: add rdx, r8
    rdx = t355;

    // 0x1807e75a2: sub rdi, r8
    rdi = t356;

    // 0x1807e75a5: mov r8, r11
    r8 = v13343;

    // 0x1807e75ac: add rdi, rdx
    rdi = v13507;

    // 0x1807e75af: mov r11, qword ptr [rbp - 0xa8]
    r11 = v8776;

    // 0x1807e75bd: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v10115;

    // 0x1807e75c4: mov rax, qword ptr [rbp - 0x120]
    rax = v10547;

    // 0x1807e75cb: sub rax, rsi
    rax = t357;

    // 0x1807e75d2: add rax, rsi
    rax = v13550;

    // 0x1807e75dc: mov rdx, qword ptr [rbp - 0x130]
    rdx = v10128;

    // 0x1807e75e3: mov rax, qword ptr [rbp - 0x118]
    rax = v10607;

    // 0x1807e75f1: add rax, rdx
    rax = v13585;

    // 0x1807e75fb: mov rdx, qword ptr [rbp - 0x138]
    rdx = v10141;

    // 0x1807e7602: mov rax, qword ptr [rbp - 0x90]
    rax = v10592;

    // 0x1807e7609: sub rax, rdx
    rax = t358;

    // 0x1807e7610: add rax, rdx
    rax = v13620;

    // 0x1807e761a: mov rdx, qword ptr [rbp - 0x140]
    rdx = v10154;

    // 0x1807e7621: mov rax, qword ptr [rbp - 0x98]
    rax = v10622;

    // 0x1807e7628: sub rax, rdx
    rax = t359;

    // 0x1807e762f: add rax, rdx
    rax = v13655;

    // 0x1807e7648: add rdx, r13
    rdx = v13411;

    // 0x1807e764b: mov esi, esi
    rsi = t360;

    // 0x1807e764d: add rsi, r13
    rsi = t361;

    // 0x1807e7650: add rcx, rbx
    rcx = t362;

    // 0x1807e7653: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v13429;

    // 0x1807e765a: sub rdx, rdi
    rdx = t363;

    // 0x1807e765d: sub rsi, rdi
    rsi = t364;

    // 0x1807e7660: add rcx, rdi
    rcx = t365;

    // 0x1807e7663: imul rdx, r10
    rdx = t366;

    // 0x1807e7667: sub rsi, rdx
    rsi = t367;

    // 0x1807e766a: add rcx, rdx
    rcx = t368;

    // 0x1807e7677: add rdx, rcx
    rdx = t369;

    // 0x1807e767e: add rdx, rsi
    rdx = v13771;

    // 0x1807e7688: mov rax, qword ptr [rbp - 0x40]
    rax = v13349;

    // 0x1807e7693: mov rcx, qword ptr [rbp - 0x148]
    rcx = v10180;

    // 0x1807e769a: mov rax, qword ptr [rbp - 0x48]
    rax = v11042;

    // 0x1807e769e: sub rcx, rax
    rcx = v13815;

    // 0x1807e76a9: add rcx, rax
    rcx = v13817;

    // 0x1807e76b3: mov rsi, qword ptr [rbp - 0x70]
    rsi = v11960;

    // 0x1807e76b7: sub rsi, r9
    rsi = t370;

    // 0x1807e76c4: add rsi, rcx
    rsi = t371;

    // 0x1807e76c7: imul rsi, r10
    rsi = t372;

    // 0x1807e76cb: sub rax, r9
    rax = t373;

    // 0x1807e76ce: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v10011;

    // 0x1807e76d5: sub rax, rsi
    rax = t374;

    // 0x1807e76d8: sub rax, rdi
    rax = t375;

    // 0x1807e76e5: add rcx, rax
    rcx = t376;

    // 0x1807e76e8: add r9, rdi
    r9 = t377;

    // 0x1807e76eb: add r9, rsi
    r9 = t378;

    // 0x1807e76f8: add rdx, r9
    rdx = t379;

    // 0x1807e76ff: add rdx, rcx
    rdx = v13928;

    // 0x1807e7727: add rax, qword ptr [rbp - 0x68]
    rax = t380;

    // 0x1807e7730: mov rsi, qword ptr [rbp - 0x150]
    rsi = v10050;

    // 0x1807e7747: add rcx, rax
    rcx = v14006;

    // 0x1807e7751: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11450;

    // 0x1807e7755: or rcx, qword ptr [rbp - 0x58]
    rcx = v11262;

    // 0x1807e7763: add rax, r14
    rax = t381;

    // 0x1807e7766: imul rax, rcx
    rax = v14044;

    // 0x1807e776a: sub r14, rax
    r14 = t382;

    // 0x1807e7777: add rcx, r14
    rcx = t383;

    // 0x1807e777a: imul rcx, qword ptr [rbp - 8]
    rcx = v14066;

    // 0x1807e777f: sub r14, rcx
    r14 = t384;

    // 0x1807e7782: imul r10, r14
    r10 = t385;

    // 0x1807e7786: sub r14, r10
    r14 = t386;

    // 0x1807e7793: add rdx, r14
    rdx = t387;

    // 0x1807e779a: mov r8, qword ptr [rbp - 0x38]
    r8 = v13239;

    // 0x1807e779e: add r8, rsi
    r8 = t388;

    // 0x1807e77a1: add r8, rax
    r8 = t389;

    // 0x1807e77a4: add r8, rcx
    r8 = t390;

    // 0x1807e77a7: add r8, r10
    r8 = t391;

    // 0x1807e77aa: add r8, rdx
    r8 = v14138;

    // 0x1807e77b7: add rax, r8
    rax = t392;

    // 0x1807e77ba: add rax, qword ptr [rbp - 0x20]
    rax = t393;

    // 0x1807e77be: mov r12, r11
    r12 = v13537;

    // 0x1807e77c8: pop rbp
    rbp = v8150;

    // 0x1803af3d4: mov rsp, r12
    rsp = v14172;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v12965;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12978;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12666;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13141;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8161;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8116;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v13176;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8122;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v13566;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v13601;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v13636;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v13671;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13783;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v13802;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v13831;

    // 0x18019d6fd: mov rdi, rdx
    rdi = v14216;

    // 0x18019d700: mov rsi, rcx
    rsi = v14214;

    // 0x18019d70d: imul rdx, rax
    rdx = t394;

    // 0x18019d711: mov r14, rdx
    r14 = v14352;

    // 0x18019d714: shr r14, 0x20
    r14 = t395;

    // 0x18019d718: mov rcx, rdx
    rcx = v14352;

    // 0x18019d71b: shr rcx, 0x3c
    rcx = t396;

    // 0x18019d71f: shr r14, cl
    r14 = t397;

    // 0x18019d722: xor r14, rdx
    r14 = t398;

    // 0x18019d725: imul r14, rax
    r14 = t399;

    // 0x18019d729: xor r14, rdi
    r14 = t400;

    // 0x18019d736: imul rax, r14
    rax = t401;

    // 0x18019d741: neg rax
    rax = t402;

    // 0x18019d744: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019d752: imul rax, r14
    rax = t403;

    // 0x18019d75d: neg rax
    rax = t404;

    // 0x18019d760: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019d76e: imul rax, r14
    rax = t405;

    // 0x18019d779: neg rax
    rax = t406;

    // 0x18019d77c: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x18019d78a: imul rax, r14
    rax = t407;

    // 0x18019d798: xor r8, rdi
    r8 = t408;

    // 0x18019d79b: xor r8, rax
    r8 = t409;

    // 0x18019d7a8: imul rax, r14
    rax = t410;

    // 0x18019d7b3: sub r9, rax
    r9 = t411;

    // 0x18019d7b6: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t412;
    *(uint8_t*)0x7fff001fee4e = t413;
    *(uint8_t*)0x7fff001fee4d = t414;
    *(uint8_t*)0x7fff001fee4c = t415;
    *(uint8_t*)0x7fff001fee4b = t416;
    *(uint8_t*)0x7fff001fee4a = t417;
    *(uint8_t*)0x7fff001fee49 = t418;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t419;
    *(uint8_t*)0x7fff001fee7e = t420;
    *(uint8_t*)0x7fff001fee7d = t421;
    *(uint8_t*)0x7fff001fee7c = t422;
    *(uint8_t*)0x7fff001fee7b = t423;
    *(uint8_t*)0x7fff001fee7a = t424;
    *(uint8_t*)0x7fff001fee79 = t425;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t426;
    *(uint8_t*)0x7fff001fee26 = t427;
    *(uint8_t*)0x7fff001fee25 = t428;
    *(uint8_t*)0x7fff001fee24 = t429;
    *(uint8_t*)0x7fff001fee23 = t430;
    *(uint8_t*)0x7fff001fee22 = t431;
    *(uint8_t*)0x7fff001fee21 = t432;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t433;
    *(uint8_t*)0x7fff001feebe = t434;
    *(uint8_t*)0x7fff001feebd = t435;
    *(uint8_t*)0x7fff001feebc = t436;
    *(uint8_t*)0x7fff001feebb = t437;
    *(uint8_t*)0x7fff001feeba = t438;
    *(uint8_t*)0x7fff001feeb9 = t439;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t440;
    *(uint8_t*)0x7fff001feec6 = t441;
    *(uint8_t*)0x7fff001feec5 = t442;
    *(uint8_t*)0x7fff001feec4 = t443;
    *(uint8_t*)0x7fff001feec3 = t444;
    *(uint8_t*)0x7fff001feec2 = t445;
    *(uint8_t*)0x7fff001feec1 = t446;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t447;
    *(uint8_t*)0x7fff001feee6 = t448;
    *(uint8_t*)0x7fff001feee5 = t449;
    *(uint8_t*)0x7fff001feee4 = t450;
    *(uint8_t*)0x7fff001feee3 = t451;
    *(uint8_t*)0x7fff001feee2 = t452;
    *(uint8_t*)0x7fff001feee1 = t453;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t454;
    *(uint8_t*)0x7fff001feefe = t455;
    *(uint8_t*)0x7fff001feefd = t456;
    *(uint8_t*)0x7fff001feefc = t457;
    *(uint8_t*)0x7fff001feefb = t458;
    *(uint8_t*)0x7fff001feefa = t459;
    *(uint8_t*)0x7fff001feef9 = t460;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t461;
    *(uint8_t*)0x7fff001fef0e = t462;
    *(uint8_t*)0x7fff001fef0d = t463;
    *(uint8_t*)0x7fff001fef0c = t464;
    *(uint8_t*)0x7fff001fef0b = t465;
    *(uint8_t*)0x7fff001fef0a = t466;
    *(uint8_t*)0x7fff001fef09 = t467;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t468;
    *(uint8_t*)0x7fff001fef36 = t469;
    *(uint8_t*)0x7fff001fef35 = t470;
    *(uint8_t*)0x7fff001fef34 = t471;
    *(uint8_t*)0x7fff001fef33 = t472;
    *(uint8_t*)0x7fff001fef32 = t473;
    *(uint8_t*)0x7fff001fef31 = t474;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t475;
    *(uint8_t*)0x7fff001fef66 = t476;
    *(uint8_t*)0x7fff001fef65 = t477;
    *(uint8_t*)0x7fff001fef64 = t478;
    *(uint8_t*)0x7fff001fef63 = t479;
    *(uint8_t*)0x7fff001fef62 = t480;
    *(uint8_t*)0x7fff001fef61 = t481;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t482;
    *(uint8_t*)0x7fff001fef7e = t483;
    *(uint8_t*)0x7fff001fef7d = t484;
    *(uint8_t*)0x7fff001fef7c = t485;
    *(uint8_t*)0x7fff001fef7b = t486;
    *(uint8_t*)0x7fff001fef7a = t487;
    *(uint8_t*)0x7fff001fef79 = t488;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t489;
    *(uint8_t*)0x7fff001fefbe = t490;
    *(uint8_t*)0x7fff001fefbd = t491;
    *(uint8_t*)0x7fff001fefbc = t492;
    *(uint8_t*)0x7fff001fefbb = t493;
    *(uint8_t*)0x7fff001fefba = t494;
    *(uint8_t*)0x7fff001fefb9 = t495;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803d5006: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180bfe342: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180bfe353: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1807e665b: push rbp
    *(uint8_t*)0x7fff001fee37 = t489;
    *(uint8_t*)0x7fff001fee36 = t490;
    *(uint8_t*)0x7fff001fee35 = t491;
    *(uint8_t*)0x7fff001fee34 = t492;
    *(uint8_t*)0x7fff001fee33 = t493;
    *(uint8_t*)0x7fff001fee32 = t494;
    *(uint8_t*)0x7fff001fee31 = t495;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807e6682: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xbbd3185e8d9daa30;

    // 0x1807e66bc: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2845;

    // 0x1807e6777: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2813;

    // 0x1807e6786: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3025;

    // 0x1807e6791: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3048;

    // 0x1807e679c: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3071;

    // 0x1807e67a7: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3094;

    // 0x1807e67b2: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v3117;

    // 0x1807e67bd: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v3140;

    // 0x1807e67cd: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x1807e67d4: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf03c37e374ab539b;

    // 0x1807e67da: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3183;

    // 0x1807e67ed: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf03c37e374ab539c;

    // 0x1807e67f3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3213;

    // 0x1807e6818: mov qword ptr [rbp - 0xd0], r15
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x1807e6835: cmp r10d, esi
    *(bytes<0>*)<sym> = 0xf0;

    // 0x1807e684d: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807e6857: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x1807e687a: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3394;

    // 0x1807e68fc: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v3407;

    // 0x1807e6922: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3514;

    // 0x1807e6987: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807e6995: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3729;

    // 0x1807e69d5: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v3804;

    // 0x1807e69e1: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3825;

    // 0x1807e69f1: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x26ff4ee48f76fe05;

    // 0x1807e69f7: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3857;

    // 0x1807e6a0b: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x26ff4ee48f76fe06;

    // 0x1807e6a18: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v3889;

    // 0x1807e6a26: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3906;

    // 0x1807e6a31: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t496;
    *(uint8_t*)0x7fff001fed46 = t497;
    *(uint8_t*)0x7fff001fed45 = t498;
    *(uint8_t*)0x7fff001fed44 = t499;
    *(uint8_t*)0x7fff001fed43 = t500;
    *(uint8_t*)0x7fff001fed42 = t501;
    *(uint8_t*)0x7fff001fed41 = t502;
    *(uint64_t*)0x7fff001fed40 = v3919;

    // 0x1807e6a3c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t503;
    *(uint8_t*)0x7fff001fedfe = t504;
    *(uint8_t*)0x7fff001fedfd = t505;
    *(uint8_t*)0x7fff001fedfc = t506;
    *(uint8_t*)0x7fff001fedfb = t507;
    *(uint8_t*)0x7fff001fedfa = t508;
    *(uint8_t*)0x7fff001fedf9 = t509;
    *(uint64_t*)0x7fff001fedf8 = v3932;

    // 0x1807e6a44: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v3945;

    // 0x1807e6a4f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t510;
    *(uint8_t*)0x7fff001fed3e = t511;
    *(uint8_t*)0x7fff001fed3d = t512;
    *(uint8_t*)0x7fff001fed3c = t513;
    *(uint8_t*)0x7fff001fed3b = t514;
    *(uint8_t*)0x7fff001fed3a = t515;
    *(uint8_t*)0x7fff001fed39 = t516;
    *(uint64_t*)0x7fff001fed38 = v3958;

    // 0x1807e6a5d: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t517;
    *(uint8_t*)0x7fff001fed36 = t518;
    *(uint8_t*)0x7fff001fed35 = t519;
    *(uint8_t*)0x7fff001fed34 = t520;
    *(uint8_t*)0x7fff001fed33 = t521;
    *(uint8_t*)0x7fff001fed32 = t522;
    *(uint8_t*)0x7fff001fed31 = t523;
    *(uint64_t*)0x7fff001fed30 = v3971;

    // 0x1807e6a6b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t524;
    *(uint8_t*)0x7fff001fed26 = t525;
    *(uint8_t*)0x7fff001fed25 = t526;
    *(uint8_t*)0x7fff001fed24 = t527;
    *(uint8_t*)0x7fff001fed23 = t528;
    *(uint8_t*)0x7fff001fed22 = t529;
    *(uint8_t*)0x7fff001fed21 = t530;
    *(uint64_t*)0x7fff001fed20 = v3984;

    // 0x1807e6a79: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t531;
    *(uint8_t*)0x7fff001fed4e = t532;
    *(uint8_t*)0x7fff001fed4d = t533;
    *(uint8_t*)0x7fff001fed4c = t534;
    *(uint8_t*)0x7fff001fed4b = t535;
    *(uint8_t*)0x7fff001fed4a = t536;
    *(uint8_t*)0x7fff001fed49 = t537;
    *(uint64_t*)0x7fff001fed48 = v3997;

    // 0x1807e6a87: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t538;
    *(uint8_t*)0x7fff001fed76 = t539;
    *(uint8_t*)0x7fff001fed75 = t540;
    *(uint8_t*)0x7fff001fed74 = t541;
    *(uint8_t*)0x7fff001fed73 = t542;
    *(uint8_t*)0x7fff001fed72 = t543;
    *(uint8_t*)0x7fff001fed71 = t544;
    *(uint64_t*)0x7fff001fed70 = v4010;

    // 0x1807e6a95: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v4023;

    // 0x1807e6aa3: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t545;
    *(uint8_t*)0x7fff001fecfe = t546;
    *(uint8_t*)0x7fff001fecfd = t547;
    *(uint8_t*)0x7fff001fecfc = t548;
    *(uint8_t*)0x7fff001fecfb = t549;
    *(uint8_t*)0x7fff001fecfa = t550;
    *(uint8_t*)0x7fff001fecf9 = t551;
    *(uint64_t*)0x7fff001fecf8 = v4036;

    // 0x1807e6ab1: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t552;
    *(uint8_t*)0x7fff001fecf6 = t553;
    *(uint8_t*)0x7fff001fecf5 = t554;
    *(uint8_t*)0x7fff001fecf4 = t555;
    *(uint8_t*)0x7fff001fecf3 = t556;
    *(uint8_t*)0x7fff001fecf2 = t557;
    *(uint8_t*)0x7fff001fecf1 = t558;
    *(uint64_t*)0x7fff001fecf0 = v4049;

    // 0x1807e6abf: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t559;
    *(uint8_t*)0x7fff001fed0e = t560;
    *(uint8_t*)0x7fff001fed0d = t561;
    *(uint8_t*)0x7fff001fed0c = t562;
    *(uint8_t*)0x7fff001fed0b = t563;
    *(uint8_t*)0x7fff001fed0a = t564;
    *(uint8_t*)0x7fff001fed09 = t565;
    *(uint64_t*)0x7fff001fed08 = v4062;

    // 0x1807e6acd: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v4075;

    // 0x1807e6ad8: mov qword ptr [r8 + rsi], rax
    *(uint64_t*)0x7fff001fed50 = v4088;

    // 0x1807e6b23: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x1807e6b37: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x3fff8;

    // 0x1807e6baf: cmp eax, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0x30;

    // 0x1807e6bc5: cmp ecx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807e6bf4: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v4442;

    // 0x1807e6c03: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4457;

    // 0x1807e6c0f: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4472;

    // 0x1807e6c1b: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4487;

    // 0x1807e6c2a: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v4502;

    // 0x1807e6c39: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4517;

    // 0x1807e6d32: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t566;
    *(uint8_t*)0x7fff001fed2e = t567;
    *(uint8_t*)0x7fff001fed2d = t568;
    *(uint8_t*)0x7fff001fed2c = t569;
    *(uint8_t*)0x7fff001fed2b = t570;
    *(uint8_t*)0x7fff001fed2a = t571;
    *(uint8_t*)0x7fff001fed29 = t572;
    *(uint64_t*)0x7fff001fed28 = v4801;

    // 0x1807e6d89: cmp r15, rcx
    *(bytes<0>*)<sym> = t573;

    // 0x1807e6d98: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4924;

    // 0x1807e6da4: and edi, ebx
    *(bytes<0>*)<sym> = t574;

    // 0x1807e6da9: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t575;
    *(uint8_t*)0x7fff001fedb6 = t576;
    *(uint8_t*)0x7fff001fedb5 = t577;
    *(uint8_t*)0x7fff001fedb4 = t578;
    *(uint8_t*)0x7fff001fedb3 = t579;
    *(uint8_t*)0x7fff001fedb2 = t580;
    *(uint8_t*)0x7fff001fedb1 = t581;
    *(uint64_t*)0x7fff001fedb0 = v4942;

    // 0x1807e6e66: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v5157;

    // 0x1807e6e8e: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v4937;

    // 0x1807e6ec6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7b7065fd8caf2aa7;

    // 0x1807e6f0b: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v5345;

    // 0x1807e6f9b: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v5297;

    // 0x1807e7036: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5712;

    // 0x1807e70b2: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v5854;

    // 0x1807e71f4: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t582;
    *(uint8_t*)0x7fff001fedce = t583;
    *(uint8_t*)0x7fff001fedcd = t584;
    *(uint8_t*)0x7fff001fedcc = t585;
    *(uint8_t*)0x7fff001fedcb = t586;
    *(uint8_t*)0x7fff001fedca = t587;
    *(uint8_t*)0x7fff001fedc9 = t588;
    *(uint64_t*)0x7fff001fedc8 = v6233;

    // 0x1807e721e: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v6180;

    // 0x1807e7236: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t589;
    *(uint8_t*)0x7fff001fee16 = t590;
    *(uint8_t*)0x7fff001fee15 = t591;
    *(uint8_t*)0x7fff001fee14 = t592;
    *(uint8_t*)0x7fff001fee13 = t593;
    *(uint8_t*)0x7fff001fee12 = t594;
    *(uint8_t*)0x7fff001fee11 = t595;
    *(uint64_t*)0x7fff001fee10 = v6336;

    // 0x1807e7256: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v6373;

    // 0x1807e725d: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t596;
    *(uint8_t*)0x7fff001fee06 = t597;
    *(uint8_t*)0x7fff001fee05 = t598;
    *(uint8_t*)0x7fff001fee04 = t599;
    *(uint8_t*)0x7fff001fee03 = t600;
    *(uint8_t*)0x7fff001fee02 = t601;
    *(uint8_t*)0x7fff001fee01 = t602;
    *(uint64_t*)0x7fff001fee00 = v6395;

    // 0x1807e728a: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v5792;

    // 0x1807e7298: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v6487;

    // 0x1807e72a9: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t603;
    *(uint8_t*)0x7fff001fedfe = t604;
    *(uint8_t*)0x7fff001fedfd = t605;
    *(uint8_t*)0x7fff001fedfc = t606;
    *(uint8_t*)0x7fff001fedfb = t607;
    *(uint8_t*)0x7fff001fedfa = t608;
    *(uint8_t*)0x7fff001fedf9 = t609;
    *(uint64_t*)0x7fff001fedf8 = v6511;

    // 0x1807e7343: cmp esi, edx
    *(bytes<0>*)<sym> = 0xe5a0b8e4;

    // 0x1807e734a: cmp edi, esi
    *(bytes<0>*)<sym> = 0x1cff8f40;

    // 0x1807e7377: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x564d980;

    // 0x1807e737e: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x564d980;

    // 0x1807e7391: cmp r11d, esi
    *(bytes<0>*)<sym> = 0xffb7ff5d;

    // 0x1807e739f: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t610;
    *(uint8_t*)0x7fff001fee46 = t611;
    *(uint8_t*)0x7fff001fee45 = t612;
    *(uint8_t*)0x7fff001fee44 = t613;
    *(uint8_t*)0x7fff001fee43 = t614;
    *(uint8_t*)0x7fff001fee42 = t615;
    *(uint8_t*)0x7fff001fee41 = t616;
    *(uint64_t*)0x7fff001fee40 = v6846;

    // 0x1807e73a7: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t617;
    *(uint8_t*)0x7fff001fee4e = t618;
    *(uint8_t*)0x7fff001fee4d = t619;
    *(uint8_t*)0x7fff001fee4c = t620;
    *(uint8_t*)0x7fff001fee4b = t621;
    *(uint8_t*)0x7fff001fee4a = t622;
    *(uint8_t*)0x7fff001fee49 = t623;
    *(uint64_t*)0x7fff001fee48 = v6859;

    // 0x1807e73b0: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t624;
    *(uint8_t*)0x7fff001fee7e = t625;
    *(uint8_t*)0x7fff001fee7d = t626;
    *(uint8_t*)0x7fff001fee7c = t627;
    *(uint8_t*)0x7fff001fee7b = t628;
    *(uint8_t*)0x7fff001fee7a = t629;
    *(uint8_t*)0x7fff001fee79 = t630;
    *(uint64_t*)0x7fff001fee78 = v6872;

    // 0x1807e73b5: mov qword ptr [r12 + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t631;
    *(uint8_t*)0x7fff001feebe = t632;
    *(uint8_t*)0x7fff001feebd = t633;
    *(uint8_t*)0x7fff001feebc = t634;
    *(uint8_t*)0x7fff001feebb = t635;
    *(uint8_t*)0x7fff001feeba = t636;
    *(uint8_t*)0x7fff001feeb9 = t637;
    *(uint64_t*)0x7fff001feeb8 = v6560;

    // 0x1807e7422: mov qword ptr [r12 + 0x80], rcx
    *(uint64_t*)0x7fff001feec0 = v7035;

    // 0x1807e743f: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t638;
    *(uint8_t*)0x7fff001feefe = t639;
    *(uint8_t*)0x7fff001feefd = t640;
    *(uint8_t*)0x7fff001feefc = t641;
    *(uint8_t*)0x7fff001feefb = t642;
    *(uint8_t*)0x7fff001feefa = t643;
    *(uint8_t*)0x7fff001feef9 = t644;
    *(uint64_t*)0x7fff001feef8 = v7070;

    // 0x1807e74a3: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t645;
    *(uint8_t*)0x7fff001fedfe = t646;
    *(uint8_t*)0x7fff001fedfd = t647;
    *(uint8_t*)0x7fff001fedfc = t648;
    *(uint8_t*)0x7fff001fedfb = t649;
    *(uint8_t*)0x7fff001fedfa = t650;
    *(uint8_t*)0x7fff001fedf9 = t651;
    *(uint64_t*)0x7fff001fedf8 = v7133;

    // 0x1807e7530: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t652;
    *(uint8_t*)0x7fff001fedf6 = t653;
    *(uint8_t*)0x7fff001fedf5 = t654;
    *(uint8_t*)0x7fff001fedf4 = t655;
    *(uint8_t*)0x7fff001fedf3 = t656;
    *(uint8_t*)0x7fff001fedf2 = t657;
    *(uint8_t*)0x7fff001fedf1 = t658;
    *(uint64_t*)0x7fff001fedf0 = v7243;

    // 0x1807e7534: imul ecx, r8d
    *(bytes<0>*)<sym> = t659;

    // 0x1807e755e: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v7323;

    // 0x1807e75b6: mov qword ptr [r11 + 0xc0], rdi
    *(uint8_t*)0x7fff001fef07 = t660;
    *(uint8_t*)0x7fff001fef06 = t661;
    *(uint8_t*)0x7fff001fef05 = t662;
    *(uint8_t*)0x7fff001fef04 = t663;
    *(uint8_t*)0x7fff001fef03 = t664;
    *(uint8_t*)0x7fff001fef02 = t665;
    *(uint8_t*)0x7fff001fef01 = t666;
    *(uint64_t*)0x7fff001fef00 = v7423;

    // 0x1807e75d5: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t667;
    *(uint8_t*)0x7fff001fef36 = t668;
    *(uint8_t*)0x7fff001fef35 = t669;
    *(uint8_t*)0x7fff001fef34 = t670;
    *(uint8_t*)0x7fff001fef33 = t671;
    *(uint8_t*)0x7fff001fef32 = t672;
    *(uint8_t*)0x7fff001fef31 = t673;
    *(uint64_t*)0x7fff001fef30 = v7460;

    // 0x1807e75f4: mov qword ptr [r11 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v7495;

    // 0x1807e7613: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t674;
    *(uint8_t*)0x7fff001fef66 = t675;
    *(uint8_t*)0x7fff001fef65 = t676;
    *(uint8_t*)0x7fff001fef64 = t677;
    *(uint8_t*)0x7fff001fef63 = t678;
    *(uint8_t*)0x7fff001fef62 = t679;
    *(uint8_t*)0x7fff001fef61 = t680;
    *(uint64_t*)0x7fff001fef60 = v7530;

    // 0x1807e7632: mov qword ptr [r11 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t681;
    *(uint8_t*)0x7fff001fef7e = t682;
    *(uint8_t*)0x7fff001fef7d = t683;
    *(uint8_t*)0x7fff001fef7c = t684;
    *(uint8_t*)0x7fff001fef7b = t685;
    *(uint8_t*)0x7fff001fef7a = t686;
    *(uint8_t*)0x7fff001fef79 = t687;
    *(uint64_t*)0x7fff001fef78 = v7565;

    // 0x1807e764b: mov esi, esi
    *(bytes<0>*)<sym> = t688;

    // 0x1807e7681: mov qword ptr [r11 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t689;
    *(uint8_t*)0x7fff001fefb6 = t690;
    *(uint8_t*)0x7fff001fefb5 = t691;
    *(uint8_t*)0x7fff001fefb4 = t692;
    *(uint8_t*)0x7fff001fefb3 = t693;
    *(uint8_t*)0x7fff001fefb2 = t694;
    *(uint8_t*)0x7fff001fefb1 = t695;
    *(uint64_t*)0x7fff001fefb0 = v7677;

    // 0x1807e768c: mov qword ptr [r11 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t696;
    *(uint8_t*)0x7fff001fefbe = t697;
    *(uint8_t*)0x7fff001fefbd = t698;
    *(uint8_t*)0x7fff001fefbc = t699;
    *(uint8_t*)0x7fff001fefbb = t700;
    *(uint8_t*)0x7fff001fefba = t701;
    *(uint8_t*)0x7fff001fefb9 = t702;
    *(uint64_t*)0x7fff001fefb8 = v7696;

    // 0x1807e76ac: mov qword ptr [r11 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v7725;

    // 0x1807e7702: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t703;
    *(uint8_t*)0x7fff001fefde = t704;
    *(uint8_t*)0x7fff001fefdd = t705;
    *(uint8_t*)0x7fff001fefdc = t706;
    *(uint8_t*)0x7fff001fefdb = t707;
    *(uint8_t*)0x7fff001fefda = t708;
    *(uint8_t*)0x7fff001fefd9 = t709;
    *(uint64_t*)0x7fff001fefd8 = v7834;

    // 0x1807e7716: mov qword ptr [r11 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7855;

    // 0x1807e774a: mov qword ptr [r11 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7908;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t710;
    *(uint8_t*)0x7fff001fee4e = t711;
    *(uint8_t*)0x7fff001fee4d = t712;
    *(uint8_t*)0x7fff001fee4c = t713;
    *(uint8_t*)0x7fff001fee4b = t714;
    *(uint8_t*)0x7fff001fee4a = t715;
    *(uint8_t*)0x7fff001fee49 = t716;
    *(uint64_t*)0x7fff001fee48 = v8094;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t717;
    *(uint8_t*)0x7fff001fee36 = t718;
    *(uint8_t*)0x7fff001fee35 = t719;
    *(uint8_t*)0x7fff001fee34 = t720;
    *(uint8_t*)0x7fff001fee33 = t721;
    *(uint8_t*)0x7fff001fee32 = t722;
    *(uint8_t*)0x7fff001fee31 = t723;
    *(uint64_t*)0x7fff001fee30 = v8148;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8212;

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
    *(uint8_t*)0x7fff001fee7f = t724;
    *(uint8_t*)0x7fff001fee7e = t725;
    *(uint8_t*)0x7fff001fee7d = t726;
    *(uint8_t*)0x7fff001fee7c = t727;
    *(uint8_t*)0x7fff001fee7b = t728;
    *(uint8_t*)0x7fff001fee7a = t729;
    *(uint8_t*)0x7fff001fee79 = t730;
    *(uint64_t*)0x7fff001fee78 = v8100;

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
    *(uint8_t*)0x7fff001fee2f = t731;
    *(uint8_t*)0x7fff001fee2e = t732;
    *(uint8_t*)0x7fff001fee2d = t733;
    *(uint8_t*)0x7fff001fee2c = t734;
    *(uint8_t*)0x7fff001fee2b = t735;
    *(uint8_t*)0x7fff001fee2a = t736;
    *(uint8_t*)0x7fff001fee29 = t737;
    *(uint64_t*)0x7fff001fee28 = v8226;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t738;
    *(uint8_t*)0x7fff001fee26 = t739;
    *(uint8_t*)0x7fff001fee25 = t740;
    *(uint8_t*)0x7fff001fee24 = t741;
    *(uint8_t*)0x7fff001fee23 = t742;
    *(uint8_t*)0x7fff001fee22 = t743;
    *(uint8_t*)0x7fff001fee21 = t744;
    *(uint64_t*)0x7fff001fee20 = v8128;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v8337;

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
    *(uint64_t*)0x7fff001feeb8 = v8160;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v8110;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8161;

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
    *(uint8_t*)0x7fff001feee7 = t745;
    *(uint8_t*)0x7fff001feee6 = t746;
    *(uint8_t*)0x7fff001feee5 = t747;
    *(uint8_t*)0x7fff001feee4 = t748;
    *(uint8_t*)0x7fff001feee3 = t749;
    *(uint8_t*)0x7fff001feee2 = t750;
    *(uint8_t*)0x7fff001feee1 = t751;
    *(uint64_t*)0x7fff001feee0 = v8116;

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
    *(uint8_t*)0x7fff001feeff = t752;
    *(uint8_t*)0x7fff001feefe = t753;
    *(uint8_t*)0x7fff001feefd = t754;
    *(uint8_t*)0x7fff001feefc = t755;
    *(uint8_t*)0x7fff001feefb = t756;
    *(uint8_t*)0x7fff001feefa = t757;
    *(uint8_t*)0x7fff001feef9 = t758;
    *(uint64_t*)0x7fff001feef8 = v8120;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t759;
    *(uint8_t*)0x7fff001fee36 = t760;
    *(uint8_t*)0x7fff001fee35 = t761;
    *(uint8_t*)0x7fff001fee34 = t762;
    *(uint8_t*)0x7fff001fee33 = t763;
    *(uint8_t*)0x7fff001fee32 = t764;
    *(uint8_t*)0x7fff001fee31 = t765;
    *(uint64_t*)0x7fff001fee30 = v8353;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v8501;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t766;
    *(uint8_t*)0x7fff001fef0e = t767;
    *(uint8_t*)0x7fff001fef0d = t768;
    *(uint8_t*)0x7fff001fef0c = t769;
    *(uint8_t*)0x7fff001fef0b = t770;
    *(uint8_t*)0x7fff001fef0a = t771;
    *(uint8_t*)0x7fff001fef09 = t772;
    *(uint64_t*)0x7fff001fef08 = v8122;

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
    *(uint8_t*)0x7fff001fef37 = t773;
    *(uint8_t*)0x7fff001fef36 = t774;
    *(uint8_t*)0x7fff001fef35 = t775;
    *(uint8_t*)0x7fff001fef34 = t776;
    *(uint8_t*)0x7fff001fef33 = t777;
    *(uint8_t*)0x7fff001fef32 = t778;
    *(uint8_t*)0x7fff001fef31 = t779;
    *(uint64_t*)0x7fff001fef30 = v8350;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v8130;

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
    *(uint8_t*)0x7fff001fef67 = t780;
    *(uint8_t*)0x7fff001fef66 = t781;
    *(uint8_t*)0x7fff001fef65 = t782;
    *(uint8_t*)0x7fff001fef64 = t783;
    *(uint8_t*)0x7fff001fef63 = t784;
    *(uint8_t*)0x7fff001fef62 = t785;
    *(uint8_t*)0x7fff001fef61 = t786;
    *(uint64_t*)0x7fff001fef60 = v8136;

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
    *(uint8_t*)0x7fff001fef7f = t787;
    *(uint8_t*)0x7fff001fef7e = t788;
    *(uint8_t*)0x7fff001fef7d = t789;
    *(uint8_t*)0x7fff001fef7c = t790;
    *(uint8_t*)0x7fff001fef7b = t791;
    *(uint8_t*)0x7fff001fef7a = t792;
    *(uint8_t*)0x7fff001fef79 = t793;
    *(uint64_t*)0x7fff001fef78 = v8140;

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
    *(uint8_t*)0x7fff001fefb7 = t794;
    *(uint8_t*)0x7fff001fefb6 = t795;
    *(uint8_t*)0x7fff001fefb5 = t796;
    *(uint8_t*)0x7fff001fefb4 = t797;
    *(uint8_t*)0x7fff001fefb3 = t798;
    *(uint8_t*)0x7fff001fefb2 = t799;
    *(uint8_t*)0x7fff001fefb1 = t800;
    *(uint64_t*)0x7fff001fefb0 = v8514;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t801;
    *(uint8_t*)0x7fff001fefbe = t802;
    *(uint8_t*)0x7fff001fefbd = t803;
    *(uint8_t*)0x7fff001fefbc = t804;
    *(uint8_t*)0x7fff001fefbb = t805;
    *(uint8_t*)0x7fff001fefba = t806;
    *(uint8_t*)0x7fff001fefb9 = t807;
    *(uint64_t*)0x7fff001fefb8 = v8150;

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
    *(uint64_t*)0x7fff001fefd0 = v8154;

    // 0x1803d9545: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8780;

    // 0x18158904f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8813;

    // 0x181589060: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8834;

    // 0x1807e665b: push rbp
    *(uint8_t*)0x7fff001fee37 = t801;
    *(uint8_t*)0x7fff001fee36 = t802;
    *(uint8_t*)0x7fff001fee35 = t803;
    *(uint8_t*)0x7fff001fee34 = t804;
    *(uint8_t*)0x7fff001fee33 = t805;
    *(uint8_t*)0x7fff001fee32 = t806;
    *(uint8_t*)0x7fff001fee31 = t807;
    *(uint64_t*)0x7fff001fee30 = v8150;

    // 0x1807e6682: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe0fab508bb2a51a6;

    // 0x1807e66bc: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v8948;

    // 0x1807e6777: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8916;

    // 0x1807e6786: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v9128;

    // 0x1807e6791: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v9151;

    // 0x1807e679c: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v9174;

    // 0x1807e67a7: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v9197;

    // 0x1807e67b2: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v9220;

    // 0x1807e67bd: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v9243;

    // 0x1807e67cd: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0xd7;
    *(uint8_t*)0x7fff001fed96 = 0x66;
    *(uint8_t*)0x7fff001fed95 = 0xe1;
    *(uint8_t*)0x7fff001fed94 = 0xbd;
    *(uint8_t*)0x7fff001fed93 = 0x7;
    *(uint8_t*)0x7fff001fed92 = 0x63;
    *(uint8_t*)0x7fff001fed91 = 0x15;
    *(uint64_t*)0x7fff001fed90 = v8897;

    // 0x1807e67d4: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x1563d48da237fb11;

    // 0x1807e67da: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9286;

    // 0x1807e67ed: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x1563d48da237fb12;

    // 0x1807e67f3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9316;

    // 0x1807e6805: mov dword ptr [rbp - 0x98], edx
    *(uint32_t*)0x7fff001fed98 = 0x1ff000;

    // 0x1807e6818: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v8895;

    // 0x1807e682a: mov dword ptr [rbp - 0x90], ecx
    *(uint32_t*)0x7fff001feda0 = 0x3fff8;

    // 0x1807e6835: cmp r10d, esi
    *(bytes<0>*)<sym> = 0xf0;

    // 0x1807e684d: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807e6857: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v8776;

    // 0x1807e687a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t808;
    *(uint8_t*)0x7fff001fed86 = t809;
    *(uint8_t*)0x7fff001fed85 = t810;
    *(uint8_t*)0x7fff001fed84 = t811;
    *(uint8_t*)0x7fff001fed83 = t812;
    *(uint8_t*)0x7fff001fed82 = t813;
    *(uint8_t*)0x7fff001fed81 = t814;
    *(uint64_t*)0x7fff001fed80 = v9497;

    // 0x1807e6881: mov r14d, eax
    *(bytes<0>*)<sym> = t815;

    // 0x1807e68fc: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t816;
    *(uint8_t*)0x7fff001fedce = t817;
    *(uint8_t*)0x7fff001fedcd = t818;
    *(uint8_t*)0x7fff001fedcc = t819;
    *(uint8_t*)0x7fff001fedcb = t812;
    *(uint8_t*)0x7fff001fedca = t813;
    *(uint8_t*)0x7fff001fedc9 = t814;
    *(uint64_t*)0x7fff001fedc8 = v9511;

    // 0x1807e6922: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t820;
    *(uint8_t*)0x7fff001fedc6 = t821;
    *(uint8_t*)0x7fff001fedc5 = t822;
    *(uint8_t*)0x7fff001fedc4 = t823;
    *(uint8_t*)0x7fff001fedc3 = t824;
    *(uint8_t*)0x7fff001fedc2 = t825;
    *(uint8_t*)0x7fff001fedc1 = t826;
    *(uint64_t*)0x7fff001fedc0 = v9618;

    // 0x1807e6987: cmp r13, rax
    *(bytes<0>*)<sym> = t827;

    // 0x1807e6992: and eax, r12d
    *(bytes<0>*)<sym> = t828;

    // 0x1807e6995: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t829;
    *(uint8_t*)0x7fff001fee26 = t830;
    *(uint8_t*)0x7fff001fee25 = t831;
    *(uint8_t*)0x7fff001fee24 = t832;
    *(uint8_t*)0x7fff001fee23 = t833;
    *(uint8_t*)0x7fff001fee22 = t834;
    *(uint8_t*)0x7fff001fee21 = t835;
    *(uint64_t*)0x7fff001fee20 = v9834;

    // 0x1807e69d5: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t836;
    *(uint8_t*)0x7fff001fedb6 = t837;
    *(uint8_t*)0x7fff001fedb5 = t838;
    *(uint8_t*)0x7fff001fedb4 = t839;
    *(uint8_t*)0x7fff001fedb3 = t840;
    *(uint8_t*)0x7fff001fedb2 = t841;
    *(uint8_t*)0x7fff001fedb1 = t842;
    *(uint64_t*)0x7fff001fedb0 = v9909;

    // 0x1807e69e1: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v9930;

    // 0x1807e69f1: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x4c26eb8ebd03a57b;

    // 0x1807e69f7: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v9962;

    // 0x1807e6a0b: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x4c26eb8ebd03a57c;

    // 0x1807e6a18: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v9994;

    // 0x1807e6a26: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x83;
    *(uint8_t*)0x7fff001fed5e = 0x22;
    *(uint8_t*)0x7fff001fed5d = 0xb7;
    *(uint8_t*)0x7fff001fed5c = 0x5b;
    *(uint8_t*)0x7fff001fed5b = 0xdc;
    *(uint8_t*)0x7fff001fed5a = 0xf8;
    *(uint8_t*)0x7fff001fed59 = 0xa6;
    *(uint64_t*)0x7fff001fed58 = v10011;

    // 0x1807e6a31: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t843;
    *(uint8_t*)0x7fff001fed46 = t844;
    *(uint8_t*)0x7fff001fed45 = t845;
    *(uint8_t*)0x7fff001fed44 = t846;
    *(uint8_t*)0x7fff001fed43 = t847;
    *(uint8_t*)0x7fff001fed42 = t848;
    *(uint8_t*)0x7fff001fed41 = t849;
    *(uint64_t*)0x7fff001fed40 = v10024;

    // 0x1807e6a3c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t850;
    *(uint8_t*)0x7fff001fedfe = t851;
    *(uint8_t*)0x7fff001fedfd = t852;
    *(uint8_t*)0x7fff001fedfc = t853;
    *(uint8_t*)0x7fff001fedfb = t854;
    *(uint8_t*)0x7fff001fedfa = t855;
    *(uint8_t*)0x7fff001fedf9 = t856;
    *(uint64_t*)0x7fff001fedf8 = v10037;

    // 0x1807e6a44: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x7f;
    *(uint8_t*)0x7fff001fece2 = 0xff;
    *(uint8_t*)0x7fff001fece1 = 0xb6;
    *(uint64_t*)0x7fff001fece0 = v10050;

    // 0x1807e6a4f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x80;
    *(uint8_t*)0x7fff001fed3a = 0x3d;
    *(uint8_t*)0x7fff001fed39 = 0x95;
    *(uint64_t*)0x7fff001fed38 = v10063;

    // 0x1807e6a5d: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10076;

    // 0x1807e6a6b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t857;
    *(uint8_t*)0x7fff001fed26 = t858;
    *(uint8_t*)0x7fff001fed25 = t859;
    *(uint8_t*)0x7fff001fed24 = t860;
    *(uint8_t*)0x7fff001fed23 = t861;
    *(uint8_t*)0x7fff001fed22 = t862;
    *(uint8_t*)0x7fff001fed21 = t863;
    *(uint64_t*)0x7fff001fed20 = v10089;

    // 0x1807e6a79: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t864;
    *(uint8_t*)0x7fff001fed4e = t865;
    *(uint8_t*)0x7fff001fed4d = t866;
    *(uint8_t*)0x7fff001fed4c = t867;
    *(uint8_t*)0x7fff001fed4b = t868;
    *(uint8_t*)0x7fff001fed4a = t869;
    *(uint8_t*)0x7fff001fed49 = t870;
    *(uint64_t*)0x7fff001fed48 = v10102;

    // 0x1807e6a87: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t871;
    *(uint8_t*)0x7fff001fed76 = t872;
    *(uint8_t*)0x7fff001fed75 = t873;
    *(uint8_t*)0x7fff001fed74 = t874;
    *(uint8_t*)0x7fff001fed73 = t875;
    *(uint8_t*)0x7fff001fed72 = t876;
    *(uint8_t*)0x7fff001fed71 = t877;
    *(uint64_t*)0x7fff001fed70 = v10115;

    // 0x1807e6a95: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v10128;

    // 0x1807e6aa3: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t878;
    *(uint8_t*)0x7fff001fecfe = t879;
    *(uint8_t*)0x7fff001fecfd = t880;
    *(uint8_t*)0x7fff001fecfc = t881;
    *(uint8_t*)0x7fff001fecfb = t882;
    *(uint8_t*)0x7fff001fecfa = t883;
    *(uint8_t*)0x7fff001fecf9 = t884;
    *(uint64_t*)0x7fff001fecf8 = v10141;

    // 0x1807e6ab1: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t885;
    *(uint8_t*)0x7fff001fecf6 = t886;
    *(uint8_t*)0x7fff001fecf5 = t887;
    *(uint8_t*)0x7fff001fecf4 = t888;
    *(uint8_t*)0x7fff001fecf3 = t889;
    *(uint8_t*)0x7fff001fecf2 = t890;
    *(uint8_t*)0x7fff001fecf1 = t891;
    *(uint64_t*)0x7fff001fecf0 = v10154;

    // 0x1807e6abf: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t892;
    *(uint8_t*)0x7fff001fed0e = t893;
    *(uint8_t*)0x7fff001fed0d = t894;
    *(uint8_t*)0x7fff001fed0c = t895;
    *(uint8_t*)0x7fff001fed0b = t896;
    *(uint8_t*)0x7fff001fed0a = t897;
    *(uint8_t*)0x7fff001fed09 = t898;
    *(uint64_t*)0x7fff001fed08 = v10167;

    // 0x1807e6acd: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v10180;

    // 0x1807e6ad8: mov qword ptr [r8 + rsi], rax
    *(uint8_t*)0x7fff001fed57 = 0xdf;
    *(uint8_t*)0x7fff001fed56 = 0x84;
    *(uint8_t*)0x7fff001fed55 = 0xfe;
    *(uint8_t*)0x7fff001fed54 = 0x99;
    *(uint8_t*)0x7fff001fed53 = 0x1f;
    *(uint8_t*)0x7fff001fed52 = 0x4b;
    *(uint8_t*)0x7fff001fed51 = 0xd1;
    *(uint64_t*)0x7fff001fed50 = v10193;

    // 0x1807e6b23: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x1807e6b37: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x3fff8;

    // 0x1807e6baf: cmp eax, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0x30;

    // 0x1807e6bc5: cmp ecx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807e6bf4: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xdf;
    *(uint8_t*)0x7fff001fed16 = 0x84;
    *(uint8_t*)0x7fff001fed15 = 0xfe;
    *(uint8_t*)0x7fff001fed14 = 0x99;
    *(uint8_t*)0x7fff001fed13 = 0x1f;
    *(uint8_t*)0x7fff001fed12 = 0x4b;
    *(uint8_t*)0x7fff001fed11 = 0xd1;
    *(uint64_t*)0x7fff001fed10 = v10547;

    // 0x1807e6c03: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v10562;

    // 0x1807e6c0f: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v10577;

    // 0x1807e6c1b: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xdf;
    *(uint8_t*)0x7fff001feda6 = 0x84;
    *(uint8_t*)0x7fff001feda5 = 0xfe;
    *(uint8_t*)0x7fff001feda4 = 0x99;
    *(uint8_t*)0x7fff001feda3 = 0x1f;
    *(uint8_t*)0x7fff001feda2 = 0x4b;
    *(uint8_t*)0x7fff001feda1 = 0xd1;
    *(uint64_t*)0x7fff001feda0 = v10592;

    // 0x1807e6c2a: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xdf;
    *(uint8_t*)0x7fff001fed1e = 0x84;
    *(uint8_t*)0x7fff001fed1d = 0xfe;
    *(uint8_t*)0x7fff001fed1c = 0x99;
    *(uint8_t*)0x7fff001fed1b = 0x1f;
    *(uint8_t*)0x7fff001fed1a = 0x4b;
    *(uint8_t*)0x7fff001fed19 = 0xd1;
    *(uint64_t*)0x7fff001fed18 = v10607;

    // 0x1807e6c39: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xdf;
    *(uint8_t*)0x7fff001fed9e = 0x84;
    *(uint8_t*)0x7fff001fed9d = 0xfe;
    *(uint8_t*)0x7fff001fed9c = 0x99;
    *(uint8_t*)0x7fff001fed9b = 0x1f;
    *(uint8_t*)0x7fff001fed9a = 0x4b;
    *(uint8_t*)0x7fff001fed99 = 0xd1;
    *(uint64_t*)0x7fff001fed98 = v10622;

    // 0x1807e6d32: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t899;
    *(uint8_t*)0x7fff001fed2e = t900;
    *(uint8_t*)0x7fff001fed2d = t901;
    *(uint8_t*)0x7fff001fed2c = t902;
    *(uint8_t*)0x7fff001fed2b = t903;
    *(uint8_t*)0x7fff001fed2a = t904;
    *(uint8_t*)0x7fff001fed29 = t905;
    *(uint64_t*)0x7fff001fed28 = v10906;

    // 0x1807e6d89: cmp r15, rcx
    *(bytes<0>*)<sym> = t906;

    // 0x1807e6d98: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11029;

    // 0x1807e6da4: and edi, ebx
    *(bytes<0>*)<sym> = t907;

    // 0x1807e6da9: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t908;
    *(uint8_t*)0x7fff001fedb6 = t909;
    *(uint8_t*)0x7fff001fedb5 = t910;
    *(uint8_t*)0x7fff001fedb4 = t911;
    *(uint8_t*)0x7fff001fedb3 = t912;
    *(uint8_t*)0x7fff001fedb2 = t913;
    *(uint8_t*)0x7fff001fedb1 = t914;
    *(uint64_t*)0x7fff001fedb0 = v11047;

    // 0x1807e6e66: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11262;

    // 0x1807e6e8e: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11042;

    // 0x1807e6ec6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7b7065fd8caf2aa7;

    // 0x1807e6f0b: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11450;

    // 0x1807e6f9b: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11402;

    // 0x1807e7036: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v11817;

    // 0x1807e7072: and r12d, edi
    *(bytes<0>*)<sym> = t915;

    // 0x1807e70b2: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t916;
    *(uint8_t*)0x7fff001fedc6 = t917;
    *(uint8_t*)0x7fff001fedc5 = t918;
    *(uint8_t*)0x7fff001fedc4 = t919;
    *(uint8_t*)0x7fff001fedc3 = t920;
    *(uint8_t*)0x7fff001fedc2 = t921;
    *(uint8_t*)0x7fff001fedc1 = t922;
    *(uint64_t*)0x7fff001fedc0 = v11960;

    // 0x1807e71f4: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t923;
    *(uint8_t*)0x7fff001fedce = t924;
    *(uint8_t*)0x7fff001fedcd = t925;
    *(uint8_t*)0x7fff001fedcc = t926;
    *(uint8_t*)0x7fff001fedcb = t927;
    *(uint8_t*)0x7fff001fedca = t928;
    *(uint8_t*)0x7fff001fedc9 = t929;
    *(uint64_t*)0x7fff001fedc8 = v12339;

    // 0x1807e721e: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12286;

    // 0x1807e7236: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t930;
    *(uint8_t*)0x7fff001fee16 = t931;
    *(uint8_t*)0x7fff001fee15 = t932;
    *(uint8_t*)0x7fff001fee14 = t933;
    *(uint8_t*)0x7fff001fee13 = t934;
    *(uint8_t*)0x7fff001fee12 = t935;
    *(uint8_t*)0x7fff001fee11 = t936;
    *(uint64_t*)0x7fff001fee10 = v12442;

    // 0x1807e7256: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12479;

    // 0x1807e725d: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t937;
    *(uint8_t*)0x7fff001fee06 = t938;
    *(uint8_t*)0x7fff001fee05 = t939;
    *(uint8_t*)0x7fff001fee04 = t940;
    *(uint8_t*)0x7fff001fee03 = t941;
    *(uint8_t*)0x7fff001fee02 = t942;
    *(uint8_t*)0x7fff001fee01 = t943;
    *(uint64_t*)0x7fff001fee00 = v12501;

    // 0x1807e728a: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t944;
    *(uint8_t*)0x7fff001fee1e = t945;
    *(uint8_t*)0x7fff001fee1d = t946;
    *(uint8_t*)0x7fff001fee1c = t947;
    *(uint8_t*)0x7fff001fee1b = t948;
    *(uint8_t*)0x7fff001fee1a = t949;
    *(uint8_t*)0x7fff001fee19 = t950;
    *(uint64_t*)0x7fff001fee18 = v11898;

    // 0x1807e7298: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t951;
    *(uint8_t*)0x7fff001fedae = t952;
    *(uint8_t*)0x7fff001fedad = t953;
    *(uint8_t*)0x7fff001fedac = t954;
    *(uint8_t*)0x7fff001fedab = t955;
    *(uint8_t*)0x7fff001fedaa = t956;
    *(uint8_t*)0x7fff001feda9 = t957;
    *(uint64_t*)0x7fff001feda8 = v12593;

    // 0x1807e72a9: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t958;
    *(uint8_t*)0x7fff001fedfe = t959;
    *(uint8_t*)0x7fff001fedfd = t960;
    *(uint8_t*)0x7fff001fedfc = t961;
    *(uint8_t*)0x7fff001fedfb = t962;
    *(uint8_t*)0x7fff001fedfa = t963;
    *(uint8_t*)0x7fff001fedf9 = t964;
    *(uint64_t*)0x7fff001fedf8 = v12617;

    // 0x1807e7343: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807e734a: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807e7377: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807e737e: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807e7391: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807e739f: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t965;
    *(uint8_t*)0x7fff001fee46 = t966;
    *(uint8_t*)0x7fff001fee45 = t967;
    *(uint8_t*)0x7fff001fee44 = t968;
    *(uint8_t*)0x7fff001fee43 = t969;
    *(uint8_t*)0x7fff001fee42 = t970;
    *(uint8_t*)0x7fff001fee41 = t971;
    *(uint64_t*)0x7fff001fee40 = v12952;

    // 0x1807e73a7: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t972;
    *(uint8_t*)0x7fff001fee4e = t973;
    *(uint8_t*)0x7fff001fee4d = t974;
    *(uint8_t*)0x7fff001fee4c = t975;
    *(uint8_t*)0x7fff001fee4b = t976;
    *(uint8_t*)0x7fff001fee4a = t977;
    *(uint8_t*)0x7fff001fee49 = t978;
    *(uint64_t*)0x7fff001fee48 = v12965;

    // 0x1807e73b0: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t979;
    *(uint8_t*)0x7fff001fee7e = t980;
    *(uint8_t*)0x7fff001fee7d = t981;
    *(uint8_t*)0x7fff001fee7c = t982;
    *(uint8_t*)0x7fff001fee7b = t983;
    *(uint8_t*)0x7fff001fee7a = t984;
    *(uint8_t*)0x7fff001fee79 = t985;
    *(uint64_t*)0x7fff001fee78 = v12978;

    // 0x1807e73b5: mov qword ptr [r12 + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t986;
    *(uint8_t*)0x7fff001feebe = t987;
    *(uint8_t*)0x7fff001feebd = t988;
    *(uint8_t*)0x7fff001feebc = t989;
    *(uint8_t*)0x7fff001feebb = t990;
    *(uint8_t*)0x7fff001feeba = t991;
    *(uint8_t*)0x7fff001feeb9 = t992;
    *(uint64_t*)0x7fff001feeb8 = v12666;

    // 0x1807e7422: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t993;
    *(uint8_t*)0x7fff001feec6 = t994;
    *(uint8_t*)0x7fff001feec5 = t995;
    *(uint8_t*)0x7fff001feec4 = t996;
    *(uint8_t*)0x7fff001feec3 = t997;
    *(uint8_t*)0x7fff001feec2 = t998;
    *(uint8_t*)0x7fff001feec1 = t999;
    *(uint64_t*)0x7fff001feec0 = v13141;

    // 0x1807e743f: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t1000;
    *(uint8_t*)0x7fff001feefe = t1001;
    *(uint8_t*)0x7fff001feefd = t1002;
    *(uint8_t*)0x7fff001feefc = t1003;
    *(uint8_t*)0x7fff001feefb = t1004;
    *(uint8_t*)0x7fff001feefa = t1005;
    *(uint8_t*)0x7fff001feef9 = t1006;
    *(uint64_t*)0x7fff001feef8 = v13176;

    // 0x1807e74a3: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t1007;
    *(uint8_t*)0x7fff001fedfe = t1008;
    *(uint8_t*)0x7fff001fedfd = t1009;
    *(uint8_t*)0x7fff001fedfc = t1010;
    *(uint8_t*)0x7fff001fedfb = t1011;
    *(uint8_t*)0x7fff001fedfa = t1012;
    *(uint8_t*)0x7fff001fedf9 = t1013;
    *(uint64_t*)0x7fff001fedf8 = v13239;

    // 0x1807e7530: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t1014;
    *(uint8_t*)0x7fff001fedf6 = t1015;
    *(uint8_t*)0x7fff001fedf5 = t1016;
    *(uint8_t*)0x7fff001fedf4 = t1017;
    *(uint8_t*)0x7fff001fedf3 = t1018;
    *(uint8_t*)0x7fff001fedf2 = t1019;
    *(uint8_t*)0x7fff001fedf1 = t1020;
    *(uint64_t*)0x7fff001fedf0 = v13349;

    // 0x1807e7534: imul ecx, r8d
    *(bytes<0>*)<sym> = t1021;

    // 0x1807e755e: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t1022;
    *(uint8_t*)0x7fff001fed86 = t1023;
    *(uint8_t*)0x7fff001fed85 = t1024;
    *(uint8_t*)0x7fff001fed84 = t1025;
    *(uint8_t*)0x7fff001fed83 = t1026;
    *(uint8_t*)0x7fff001fed82 = t1027;
    *(uint8_t*)0x7fff001fed81 = t1028;
    *(uint64_t*)0x7fff001fed80 = v13429;

    // 0x1807e75b6: mov qword ptr [r11 + 0xc0], rdi
    *(uint8_t*)0x7fff001fef07 = t1029;
    *(uint8_t*)0x7fff001fef06 = t1030;
    *(uint8_t*)0x7fff001fef05 = t1031;
    *(uint8_t*)0x7fff001fef04 = t1032;
    *(uint8_t*)0x7fff001fef03 = t1033;
    *(uint8_t*)0x7fff001fef02 = t1034;
    *(uint8_t*)0x7fff001fef01 = t1035;
    *(uint64_t*)0x7fff001fef00 = v13529;

    // 0x1807e75d5: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t1036;
    *(uint8_t*)0x7fff001fef36 = t1037;
    *(uint8_t*)0x7fff001fef35 = t1038;
    *(uint8_t*)0x7fff001fef34 = t1039;
    *(uint8_t*)0x7fff001fef33 = t1040;
    *(uint8_t*)0x7fff001fef32 = t1041;
    *(uint8_t*)0x7fff001fef31 = t1042;
    *(uint64_t*)0x7fff001fef30 = v13566;

    // 0x1807e75f4: mov qword ptr [r11 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v13601;

    // 0x1807e7613: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t1043;
    *(uint8_t*)0x7fff001fef66 = t1044;
    *(uint8_t*)0x7fff001fef65 = t1045;
    *(uint8_t*)0x7fff001fef64 = t1046;
    *(uint8_t*)0x7fff001fef63 = t1047;
    *(uint8_t*)0x7fff001fef62 = t1048;
    *(uint8_t*)0x7fff001fef61 = t1049;
    *(uint64_t*)0x7fff001fef60 = v13636;

    // 0x1807e7632: mov qword ptr [r11 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t1050;
    *(uint8_t*)0x7fff001fef7e = t1051;
    *(uint8_t*)0x7fff001fef7d = t1052;
    *(uint8_t*)0x7fff001fef7c = t1053;
    *(uint8_t*)0x7fff001fef7b = t1054;
    *(uint8_t*)0x7fff001fef7a = t1055;
    *(uint8_t*)0x7fff001fef79 = t1056;
    *(uint64_t*)0x7fff001fef78 = v13671;

    // 0x1807e764b: mov esi, esi
    *(bytes<0>*)<sym> = t1057;

    // 0x1807e7681: mov qword ptr [r11 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t1058;
    *(uint8_t*)0x7fff001fefb6 = t1059;
    *(uint8_t*)0x7fff001fefb5 = t1060;
    *(uint8_t*)0x7fff001fefb4 = t1061;
    *(uint8_t*)0x7fff001fefb3 = t1062;
    *(uint8_t*)0x7fff001fefb2 = t1063;
    *(uint8_t*)0x7fff001fefb1 = t1064;
    *(uint64_t*)0x7fff001fefb0 = v13783;

    // 0x1807e768c: mov qword ptr [r11 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t1065;
    *(uint8_t*)0x7fff001fefbe = t1066;
    *(uint8_t*)0x7fff001fefbd = t1067;
    *(uint8_t*)0x7fff001fefbc = t1068;
    *(uint8_t*)0x7fff001fefbb = t1069;
    *(uint8_t*)0x7fff001fefba = t1070;
    *(uint8_t*)0x7fff001fefb9 = t1071;
    *(uint64_t*)0x7fff001fefb8 = v13802;

    // 0x1807e76ac: mov qword ptr [r11 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v13831;

    // 0x1807e7702: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1072;
    *(uint8_t*)0x7fff001fefde = t1073;
    *(uint8_t*)0x7fff001fefdd = t1074;
    *(uint8_t*)0x7fff001fefdc = t1075;
    *(uint8_t*)0x7fff001fefdb = t1076;
    *(uint8_t*)0x7fff001fefda = t1077;
    *(uint8_t*)0x7fff001fefd9 = t1078;
    *(uint64_t*)0x7fff001fefd8 = v13940;

    // 0x1807e7716: mov qword ptr [r11 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v13961;

    // 0x1807e774a: mov qword ptr [r11 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v14014;

    // 0x1803af3d7: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xf3;
    *(uint64_t*)0x7fff001fee38 = 0x1803af3dc;

    // 0x1803af3e4: call 0x18019d6f3
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xf3;
    *(uint64_t*)0x7fff001feff8 = 0x1803af3e9;

    // 0x18019d6f3: push r14
    *(uint8_t*)0x7fff001feff7 = t1079;
    *(uint8_t*)0x7fff001feff6 = t1080;
    *(uint8_t*)0x7fff001feff5 = t1081;
    *(uint8_t*)0x7fff001feff4 = t1082;
    *(uint8_t*)0x7fff001feff3 = t1083;
    *(uint8_t*)0x7fff001feff2 = t1084;
    *(uint8_t*)0x7fff001feff1 = t1085;
    *(uint64_t*)0x7fff001feff0 = v14226;

    // 0x18019d6f5: push rsi
    *(uint8_t*)0x7fff001fefef = t1086;
    *(uint8_t*)0x7fff001fefee = t1087;
    *(uint8_t*)0x7fff001fefed = t1088;
    *(uint8_t*)0x7fff001fefec = t1089;
    *(uint8_t*)0x7fff001fefeb = t1090;
    *(uint8_t*)0x7fff001fefea = t1091;
    *(uint8_t*)0x7fff001fefe9 = t1092;
    *(uint64_t*)0x7fff001fefe8 = v14242;

    // 0x18019d6f6: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1093;
    *(uint8_t*)0x7fff001fefe6 = t1094;
    *(uint8_t*)0x7fff001fefe5 = t1095;
    *(uint8_t*)0x7fff001fefe4 = t1096;
    *(uint8_t*)0x7fff001fefe3 = t1097;
    *(uint8_t*)0x7fff001fefe2 = t1098;
    *(uint8_t*)0x7fff001fefe1 = t1099;
    *(uint64_t*)0x7fff001fefe0 = v14200;

    // 0x18019d6f7: push rbp
    *(uint8_t*)0x7fff001fefdf = t1100;
    *(uint8_t*)0x7fff001fefde = t1101;
    *(uint8_t*)0x7fff001fefdd = t1102;
    *(uint8_t*)0x7fff001fefdc = t1103;
    *(uint8_t*)0x7fff001fefdb = t1104;
    *(uint8_t*)0x7fff001fefda = t1105;
    *(uint8_t*)0x7fff001fefd9 = t1106;
    *(uint64_t*)0x7fff001fefd8 = v14256;

    // 0x18019d6f8: push rbx
    *(uint8_t*)0x7fff001fefd7 = t1107;
    *(uint8_t*)0x7fff001fefd6 = t1108;
    *(uint8_t*)0x7fff001fefd5 = t1109;
    *(uint8_t*)0x7fff001fefd4 = t1110;
    *(uint8_t*)0x7fff001fefd3 = t1111;
    *(uint8_t*)0x7fff001fefd2 = t1112;
    *(uint8_t*)0x7fff001fefd1 = t1113;
    *(uint64_t*)0x7fff001fefd0 = v14234;

    // 0x18019d7b6: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x19;
    *(uint8_t*)0x7fff001fef99 = 0xd7;
    *(uint64_t*)0x7fff001fef98 = 0x18019d7b9;

    // 0xbd44e96d98a8e446: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1114;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1114;

    // 0xbd44e96d98a8e448: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1115;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1115;

    // 0xbd44e96d98a8e44a: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1116;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1116;

    // 0xbd44e96d98a8e44c: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1117;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1117;

    // 0xbd44e96d98a8e44e: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1118;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1118;

    // 0xbd44e96d98a8e450: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1119;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1119;

    // 0xbd44e96d98a8e452: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1120;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1120;

    // 0xbd44e96d98a8e454: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1121;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1121;

    // 0xbd44e96d98a8e456: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1122;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1122;

    // 0xbd44e96d98a8e458: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1123;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1123;

    // 0xbd44e96d98a8e45a: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1124;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1124;

    // 0xbd44e96d98a8e45c: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1125;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1125;

    // 0xbd44e96d98a8e45e: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1126;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1126;

    // 0xbd44e96d98a8e460: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1127;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1127;

    // 0xbd44e96d98a8e462: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1128;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1128;

    // 0xbd44e96d98a8e464: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1129;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1129;

    // 0xbd44e96d98a8e466: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1130;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1130;

    // 0xbd44e96d98a8e468: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1131;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1131;

    // 0xbd44e96d98a8e46a: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1132;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1132;

    // 0xbd44e96d98a8e46c: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1133;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1133;

    // 0xbd44e96d98a8e46e: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1134;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1134;

    // 0xbd44e96d98a8e470: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1135;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1135;

    // 0xbd44e96d98a8e472: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1136;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1136;

    // 0xbd44e96d98a8e474: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1137;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1137;

    // 0xbd44e96d98a8e476: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1138;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1138;

    // 0xbd44e96d98a8e478: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1139;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1139;

    // 0xbd44e96d98a8e47a: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1140;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1140;

    // 0xbd44e96d98a8e47c: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1141;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1141;

    // 0xbd44e96d98a8e47e: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1142;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1142;

    // 0xbd44e96d98a8e480: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1143;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1143;

    // 0xbd44e96d98a8e482: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1144;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1144;

    // 0xbd44e96d98a8e484: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1145;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1145;

    // 0xbd44e96d98a8e486: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1146;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1146;

    // 0xbd44e96d98a8e488: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1147;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1147;

    // 0xbd44e96d98a8e48a: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1148;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1148;

    // 0xbd44e96d98a8e48c: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1149;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1149;

    // 0xbd44e96d98a8e48e: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1150;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1150;

    // 0xbd44e96d98a8e490: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1151;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1151;

    // 0xbd44e96d98a8e492: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1152;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1152;

    // 0xbd44e96d98a8e494: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1153;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1153;

    // 0xbd44e96d98a8e496: add byte ptr [rax], al
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1154;
    *(uint8_t*)0x4cfc2be1d4a032e2 = t1154;
```
