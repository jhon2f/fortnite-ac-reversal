# Devirtualized pseudocode — chain bdll_18039fc1f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039fc1f` |
| seed | `0xb0297c407fef12c4` |
| insns_emulated | `2859` |
| expected_insns | `1451` |
| halt_reason | `cpu_fault=3 (disasm='iretd' va=0x18)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2534 |
| raw mem_writes | 2639 |
| stmts after lifting | 5173 |
| constant-only writes before fold | 3315 |
| constant-only writes after fold  | 3315 |
| byte-stores coalesced | 282 |
| stmts killed by DCE | 2563 |
| CSE duplicate RHS avoided | 27 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x18
```

## CSE common sub-expressions

```
    t1 = (v2831 - v2818)
    t2 = (v2852 - v2824)
    t3 = (v2862 + v2854)
    t4 = (v2824 + v2818)
    t5 = (v2995 + v2991)
    t6 = (v3448 - v2818)
    t7 = (v3493 + v3461)
    t8 = (v3493 + v2833)
    t9 = (v3817 - v3813)
   t10 = (v3430 + v2818)
   t11 = (v3833 + v3813)
   t12 = (v3841 + v3849)
   t13 = (v6065 + v6057)
   t14 = (v6057 + v2833)
   t15 = (v6075 - v6111)
   t16 = (v6048 + v2818)
   t17 = (v6127 + v6111)
   t18 = (v6135 + v6123)
   t19 = (v6598 ^ v6594)
   t20 = (v6600 * v6594)
   t21 = (v6611 >> 0x3c)
   t22 = (v6620 >> 0x20)
   t23 = (v6622 >> (zext<64>(extract<7:0>(v6613)) & 0x3f))
   t24 = (v6638 ^ v6636)
   t25 = (v6642 * v6636)
   t26 = (v6653 >> 0x3c)
   t27 = (v6662 >> 0x20)
   t28 = (v6664 >> (zext<64>(extract<7:0>(v6655)) & 0x3f))
   t29 = (v6629 ^ v6607)
   t30 = (v6678 * v6594)
   t31 = (v6671 ^ v6649)
   t32 = (v6689 * v6636)
   t33 = (v6696 ^ v6685)
   t34 = (v6707 ^ v6700)
   t35 = (v6718 ^ v6716)
   t36 = (v6720 * v6716)
   t37 = (v6731 >> 0x3c)
   t38 = (v6740 >> 0x20)
   t39 = (v6742 >> (zext<64>(extract<7:0>(v6733)) & 0x3f))
   t40 = (v6749 ^ v6727)
   t41 = (v6756 * v6716)
   t42 = (v6763 ^ v6685)
   t43 = (v6774 ^ v6767)
   t44 = (v6776 | v6709)
   t45 = concat(0x0, ((v6799 == 1) ? 0x1 : 0x0))
   t46 = (v6803 ^ v6805)
   t47 = (v6807 * v6805)
   t48 = (v6818 >> 0x3c)
   t49 = (v6827 >> 0x20)
   t50 = (v6829 >> (zext<64>(extract<7:0>(v6820)) & 0x3f))
   t51 = (v6836 ^ v6814)
   t52 = (v6843 * v6805)
   t53 = (v6850 ^ v6685)
   t54 = concat(0x0, ((v6876 == 1) ? 0x1 : 0x0))
   t55 = (v6886 ^ v6884)
   t56 = (v6888 * v6884)
   t57 = (v6899 >> 0x3c)
   t58 = (v6908 >> 0x20)
   t59 = (v6910 >> (zext<64>(extract<7:0>(v6901)) & 0x3f))
   t60 = zext<?>(v6924)
   t61 = (v6917 ^ v6895)
   t62 = (v6945 * v6884)
   t63 = (v6952 ^ v6685)
   t64 = (v6984 + v6976)
   t65 = (v6986 * v6932)
   t66 = (v7304 - v7038)
   t67 = (v7038 + v7585)
   t68 = (v7611 - v7609)
   t69 = (v7609 + v7621)
   t70 = (v7644 - v7636)
   t71 = (v7853 - v7038)
   t72 = (v7855 - v7585)
   t73 = (v7863 - v7621)
   t74 = (v7871 - v7667)
   t75 = (v7887 + v7879)
   t76 = (v7636 + v2805)
   t77 = (v7897 + v7667)
   t78 = (v7913 + v7905)
   t79 = -(v8202)
   t80 = (v8202 + v8220)
   t81 = -(v8224)
   t82 = (v8483 >> 0x34)
   t83 = (v8485 - v8224)
   t84 = (v8224 + v8492)
   t85 = (v8220 + v8492)
   t86 = (v8496 - v8492)
   t87 = -(v8506)
   t88 = (v8504 + v8534)
   t89 = (v8514 - v8534)
   t90 = (v8522 - v8534)
   t91 = (v8538 + v8562)
   t92 = (v8554 - v8562)
   t93 = (v8943 - v8927)
   t94 = (v9019 - v8927)
   t95 = (v9015 + v8927)
   t96 = (v9021 - v9015)
   t97 = (v8945 - v9015)
   t98 = (v9029 + v9049)
   t99 = (v9061 - v9049)
  t100 = (v9252 - v9254)
  t101 = (v9254 + v9266)
  t102 = (v9243 - v9270)
  t103 = (v9307 & v9309)
  t104 = (v9311 - v9270)
  t105 = (v9270 + v9301)
  t106 = (v9266 + v9301)
  t107 = (v9318 - v9301)
  t108 = -(v9334)
  t109 = (v9326 + v9360)
  t110 = (v9342 - v9360)
  t111 = (v9350 - v9360)
  t112 = (v9364 + v9388)
  t113 = (v9380 - v9388)
  t114 = concat(extract<63:8>(v9416), 0x0)
  t115 = concat(extract<63:8>(v9416), v8611)
  t116 = (v9309 - v9305)
  t117 = -(v9523)
  t118 = (v9523 + v9533)
  t119 = -(v9539)
  t120 = -(v9566)
  t121 = (v9566 + v9568)
  t122 = (v9547 + v9568)
  t123 = (v9576 - v9568)
  t124 = -(v9592)
  t125 = (v9584 + v9620)
  t126 = (v9600 - v9620)
  t127 = (v9608 - v9620)
  t128 = (v9624 + v9650)
  t129 = (v9640 - v9650)
  t130 = (v9952 * v9968)
  t131 = (v9974 - v9970)
  t132 = (v9986 + v9976)
  t133 = (v9950 + v9984)
  t134 = (v9996 - v9984)
  t135 = (v10004 + v10020)
  t136 = (v10012 - v10020)
  t137 = (v10040 + v10032)
  t138 = (v10111 + v10103)
  t139 = (v10113 * v9968)
  t140 = (v10131 + v10139)
  t141 = (v10208 * v9968)
  t142 = -(v10216)
  t143 = (v10228 + v10220)
  t144 = (v10220 - v10238)
  t145 = (v10250 + v10242)
  t146 = (v10242 - v10260)
  t147 = (v10272 + v10264)
  t148 = (v10264 - v10282)
  t149 = (v10294 + v10286)
  t150 = (v10308 + v10216)
  t151 = (v10316 + v10238)
  t152 = (v10324 + v10260)
  t153 = (v10332 + v10282)
  t154 = (v10348 + v7927)
  t155 = (v10364 + v10356)
  t156 = (v10572 * v10570)
  t157 = (v10578 >> 0x20)
  t158 = (v10587 >> 0x3c)
  t159 = (v10580 >> (zext<64>(extract<7:0>(v10589)) & 0x3f))
  t160 = (v10596 ^ v10574)
  t161 = (v10607 * v10570)
  t162 = (v10614 ^ v10564)
  t163 = (v10560 << 0x34)
  t164 = (v10625 | v10416)
  t165 = (v10639 * v10618)
  t166 = (v10645 ^ v10641)
  t167 = (v10603 * v10618)
  t168 = (v10674 ^ v10566)
  t169 = zext<?>(v10696)
  t170 = zext<?>(v10701)
  t171 = (v10709 << (zext<64>(extract<7:0>(v10701)) & 0x3f))
  t172 = (v11676 - v11601)
  t173 = (v11697 - v11607)
  t174 = (v11707 + v11699)
  t175 = (v11607 + v11601)
  t176 = (v11734 + v11730)
  t177 = (v12176 - v11601)
  t178 = concat(extract<63:8>(v10446), 0x0)
  t179 = (v12210 + v12600)
  t180 = (v12210 + v11678)
  t181 = (v12608 - v12604)
  t182 = (v12158 + v11601)
  t183 = (v12624 + v12604)
  t184 = (v12632 + v12640)
  t185 = (v13439 - v13381)
  t186 = (v13441 + v13430)
  t187 = (v13449 - v13403)
  t188 = (v13465 + v13457)
  t189 = (v13519 + v13511)
  t190 = (v13533 + v13511)
  t191 = (v13535 - v13529)
  t192 = (v13511 - v13437)
  t193 = (v13565 - v13551)
  t194 = (v13502 + v13437)
  t195 = (v13581 + v13551)
  t196 = (v13573 - v13597)
  t197 = (v13589 + v13597)
  t198 = (v13609 + v13617)
  t199 = (v13555 - v13389)
  t200 = (v13649 + v13642)
  t201 = (v13665 + v13657)
  t202 = (v14644 ^ v14640)
  t203 = (v14646 * v14640)
  t204 = (v14657 >> 0x3c)
  t205 = (v14666 >> 0x20)
  t206 = (v14668 >> (zext<64>(extract<7:0>(v14659)) & 0x3f))
  t207 = (v14684 ^ v14682)
  t208 = (v14686 * v14682)
  t209 = (v14697 >> 0x3c)
  t210 = (v14706 >> 0x20)
  t211 = (v14708 >> (zext<64>(extract<7:0>(v14699)) & 0x3f))
  t212 = (v14675 ^ v14653)
  t213 = (v14722 * v14640)
  t214 = (v14715 ^ v14693)
  t215 = (v14733 * v14682)
  t216 = (v14740 ^ v14729)
  t217 = (v14751 ^ v14744)
  t218 = (v14762 ^ v14760)
  t219 = (v14764 * v14760)
  t220 = (v14775 >> 0x3c)
  t221 = (v14784 >> 0x20)
  t222 = (v14786 >> (zext<64>(extract<7:0>(v14777)) & 0x3f))
  t223 = (v14793 ^ v14771)
  t224 = (v14800 * v14760)
  t225 = (v14807 ^ v14729)
  t226 = (v14818 ^ v14811)
  t227 = (v14829 ^ v14827)
  t228 = (v14831 * v14827)
  t229 = (v14842 >> 0x3c)
  t230 = (v14851 >> 0x20)
  t231 = (v14853 >> (zext<64>(extract<7:0>(v14844)) & 0x3f))
  t232 = (v14820 | v14753)
  t233 = (v14860 ^ v14838)
  t234 = (v14874 * v14827)
  t235 = (v14881 ^ v14729)
  t236 = (v14892 ^ v14885)
  t237 = (v14894 | v14867)
  t238 = concat(0x0, ((v14943 == 1) ? 0x1 : 0x0))
  t239 = (v14642 ^ v14949)
  t240 = (v14951 * v14949)
  t241 = (v14962 >> 0x3c)
  t242 = (v14971 >> 0x20)
  t243 = (v14973 >> (zext<64>(extract<7:0>(v14964)) & 0x3f))
  t244 = zext<?>(v14987)
  t245 = (v14980 ^ v14958)
  t246 = (v14995 * v14949)
  t247 = (v15002 ^ v14729)
  t248 = (v15006 + v14590)
  t249 = (v15021 - v14914)
  t250 = (v15037 + v15029)
  t251 = (v15039 * v14988)
  t252 = (v15089 + v15097)
  t253 = (v15871 * v15873)
  t254 = (v15893 - v15889)
  t255 = -(v15889)
  t256 = (v15911 + v15958)
  t257 = (v15921 - v15958)
  t258 = (v15978 | v14918)
  t259 = (v15970 * v15980)
  t260 = (v15987 + v15962)
  t261 = (v16344 - v16337)
  t262 = (v16337 + v16361)
  t263 = (v16367 - v16361)
  t264 = (v16383 * v15980)
  t265 = (v16391 + v16375)
  t266 = (v16629 + v16621)
  t267 = (v16621 + v11802)
  t268 = (v16647 + v16655)
  t269 = (v16639 - v16655)
  t270 = (v16667 * v15980)
  t271 = (v16695 + v16659)
  t272 = (v16813 * v15980)
  t273 = (v16821 + v16795)
  t274 = (v16864 - v16862)
  t275 = (v16892 * v16866)
  t276 = (v16899 + v16862)
  t277 = (v16979 - v16973)
  t278 = -(v16973)
  t279 = (v17027 * v15980)
  t280 = (v17035 + v17019)
  t281 = (v17060 - v17058)
  t282 = (v17062 + v16688)
  t283 = (v17078 + v17070)
  t284 = (v17133 - v17129)
  t285 = (v17107 + v17135)
  t286 = (v17165 + v17157)
  t287 = (v17129 + v17117)
  t288 = (v17191 + v17183)
  t289 = (v17581 * v14988)
  t290 = (v17627 + v17589)
  t291 = (v17635 + v15112)
  t292 = (v17653 + v17651)
  t293 = extract<63:56>(v2059)
  t294 = extract<55:48>(v2059)
  t295 = extract<47:40>(v2059)
  t296 = extract<39:32>(v2059)
  t297 = extract<31:24>(v2059)
  t298 = extract<23:16>(v2059)
  t299 = extract<15:8>(v2059)
  t300 = extract<63:56>(v2050)
  t301 = extract<55:48>(v2050)
  t302 = extract<47:40>(v2050)
  t303 = extract<39:32>(v2050)
  t304 = extract<31:24>(v2050)
  t305 = extract<23:16>(v2050)
  t306 = extract<15:8>(v2050)
  t307 = extract<63:56>(v2056)
  t308 = extract<55:48>(v2056)
  t309 = extract<47:40>(v2056)
  t310 = extract<39:32>(v2056)
  t311 = extract<31:24>(v2056)
  t312 = extract<23:16>(v2056)
  t313 = extract<15:8>(v2056)
  t314 = extract<63:56>(v2048)
  t315 = extract<55:48>(v2048)
  t316 = extract<47:40>(v2048)
  t317 = extract<39:32>(v2048)
  t318 = extract<31:24>(v2048)
  t319 = extract<23:16>(v2048)
  t320 = extract<15:8>(v2048)
  t321 = extract<63:56>(v2049)
  t322 = extract<55:48>(v2049)
  t323 = extract<47:40>(v2049)
  t324 = extract<39:32>(v2049)
  t325 = extract<31:24>(v2049)
  t326 = extract<23:16>(v2049)
  t327 = extract<15:8>(v2049)
  t328 = extract<63:56>(v2055)
  t329 = extract<55:48>(v2055)
  t330 = extract<47:40>(v2055)
  t331 = extract<39:32>(v2055)
  t332 = extract<31:24>(v2055)
  t333 = extract<23:16>(v2055)
  t334 = extract<15:8>(v2055)
  t335 = extract<63:56>(v2054)
  t336 = extract<55:48>(v2054)
  t337 = extract<47:40>(v2054)
  t338 = extract<39:32>(v2054)
  t339 = extract<31:24>(v2054)
  t340 = extract<23:16>(v2054)
  t341 = extract<15:8>(v2054)
  t342 = extract<63:56>(v2051)
  t343 = extract<55:48>(v2051)
  t344 = extract<47:40>(v2051)
  t345 = extract<39:32>(v2051)
  t346 = extract<31:24>(v2051)
  t347 = extract<23:16>(v2051)
  t348 = extract<15:8>(v2051)
  t349 = extract<63:56>(v2247)
  t350 = extract<55:48>(v2247)
  t351 = extract<47:40>(v2247)
  t352 = extract<39:32>(v2247)
  t353 = extract<31:24>(v2247)
  t354 = extract<23:16>(v2247)
  t355 = extract<15:8>(v2247)
  t356 = extract<63:56>(v2058)
  t357 = extract<55:48>(v2058)
  t358 = extract<47:40>(v2058)
  t359 = extract<39:32>(v2058)
  t360 = extract<31:24>(v2058)
  t361 = extract<23:16>(v2058)
  t362 = extract<15:8>(v2058)
  t363 = extract<63:56>(v2053)
  t364 = extract<55:48>(v2053)
  t365 = extract<47:40>(v2053)
  t366 = extract<39:32>(v2053)
  t367 = extract<31:24>(v2053)
  t368 = extract<23:16>(v2053)
  t369 = extract<15:8>(v2053)
  t370 = extract<63:56>(v2057)
  t371 = extract<55:48>(v2057)
  t372 = extract<47:40>(v2057)
  t373 = extract<39:32>(v2057)
  t374 = extract<31:24>(v2057)
  t375 = extract<23:16>(v2057)
  t376 = extract<15:8>(v2057)
  t377 = extract<63:56>(v2833)
  t378 = extract<55:48>(v2833)
  t379 = extract<47:40>(v2833)
  t380 = extract<39:32>(v2833)
  t381 = extract<31:24>(v2833)
  t382 = extract<23:16>(v2833)
  t383 = extract<15:8>(v2833)
  t384 = extract<63:56>(v2942)
  t385 = extract<55:48>(v2942)
  t386 = extract<47:40>(v2942)
  t387 = extract<39:32>(v2942)
  t388 = extract<31:24>(v2942)
  t389 = extract<23:16>(v2942)
  t390 = extract<15:8>(v2942)
  t391 = extract<63:56>(v3022)
  t392 = extract<55:48>(v3022)
  t393 = extract<47:40>(v3022)
  t394 = extract<39:32>(v3022)
  t395 = extract<31:24>(v3022)
  t396 = extract<23:16>(v3022)
  t397 = extract<15:8>(v3022)
  t398 = extract<63:56>(v3048)
  t399 = extract<55:48>(v3048)
  t400 = extract<47:40>(v3048)
  t401 = extract<39:32>(v3048)
  t402 = extract<31:24>(v3048)
  t403 = extract<23:16>(v3048)
  t404 = extract<15:8>(v3048)
  t405 = extract<63:56>(v3061)
  t406 = extract<55:48>(v3061)
  t407 = extract<47:40>(v3061)
  t408 = extract<39:32>(v3061)
  t409 = extract<31:24>(v3061)
  t410 = extract<23:16>(v3061)
  t411 = extract<15:8>(v3061)
  t412 = extract<63:56>(v3074)
  t413 = extract<55:48>(v3074)
  t414 = extract<47:40>(v3074)
  t415 = extract<39:32>(v3074)
  t416 = extract<31:24>(v3074)
  t417 = extract<23:16>(v3074)
  t418 = extract<15:8>(v3074)
  t419 = extract<63:56>(v3100)
  t420 = extract<55:48>(v3100)
  t421 = extract<47:40>(v3100)
  t422 = extract<39:32>(v3100)
  t423 = extract<31:24>(v3100)
  t424 = extract<23:16>(v3100)
  t425 = extract<15:8>(v3100)
  t426 = extract<63:56>(v3113)
  t427 = extract<55:48>(v3113)
  t428 = extract<47:40>(v3113)
  t429 = extract<39:32>(v3113)
  t430 = extract<31:24>(v3113)
  t431 = extract<23:16>(v3113)
  t432 = extract<15:8>(v3113)
  t433 = extract<63:56>(v3126)
  t434 = extract<55:48>(v3126)
  t435 = extract<47:40>(v3126)
  t436 = extract<39:32>(v3126)
  t437 = extract<31:24>(v3126)
  t438 = extract<23:16>(v3126)
  t439 = extract<15:8>(v3126)
  t440 = extract<63:56>(v3461)
  t441 = extract<55:48>(v3461)
  t442 = extract<47:40>(v3461)
  t443 = extract<39:32>(v3461)
  t444 = extract<31:24>(v3461)
  t445 = extract<23:16>(v3461)
  t446 = extract<15:8>(v3461)
  t447 = extract<63:56>(v2818)
  t448 = extract<55:48>(v2818)
  t449 = extract<47:40>(v2818)
  t450 = extract<39:32>(v2818)
  t451 = extract<31:24>(v2818)
  t452 = extract<23:16>(v2818)
  t453 = extract<15:8>(v2818)
  t454 = extract<63:56>(v6143)
  t455 = extract<55:48>(v6143)
  t456 = extract<47:40>(v6143)
  t457 = extract<39:32>(v6143)
  t458 = extract<31:24>(v6143)
  t459 = extract<23:16>(v6143)
  t460 = extract<15:8>(v6143)
  t461 = (v6854 - v6861)
  t462 = (extract<31:0>(v6882) & extract<31:0>(v6801))
  t463 = extract<63:56>(v6925)
  t464 = extract<55:48>(v6925)
  t465 = extract<47:40>(v6925)
  t466 = extract<39:32>(v6925)
  t467 = extract<31:24>(v6924)
  t468 = extract<23:16>(v6924)
  t469 = extract<15:8>(v6924)
  t470 = extract<63:56>(v6956)
  t471 = extract<55:48>(v6956)
  t472 = extract<47:40>(v6956)
  t473 = extract<39:32>(v6956)
  t474 = extract<31:24>(v6956)
  t475 = extract<23:16>(v6956)
  t476 = extract<15:8>(v6956)
  t477 = extract<63:56>(v7927)
  t478 = extract<55:48>(v7927)
  t479 = extract<47:40>(v7927)
  t480 = extract<39:32>(v7927)
  t481 = extract<31:24>(v7927)
  t482 = extract<23:16>(v7927)
  t483 = extract<15:8>(v7927)
  t484 = extract<63:56>(v8161)
  t485 = extract<55:48>(v8161)
  t486 = extract<47:40>(v8161)
  t487 = extract<39:32>(v8161)
  t488 = extract<31:24>(v8161)
  t489 = extract<23:16>(v8161)
  t490 = extract<15:8>(v8161)
  t491 = extract<63:56>(v9155)
  t492 = extract<55:48>(v9155)
  t493 = extract<47:40>(v9155)
  t494 = extract<39:32>(v9155)
  t495 = extract<31:24>(v9155)
  t496 = extract<23:16>(v9155)
  t497 = extract<15:8>(v9155)
  t498 = extract<63:56>(v8586)
  t499 = extract<55:48>(v8586)
  t500 = extract<47:40>(v8586)
  t501 = extract<39:32>(v8586)
  t502 = extract<31:24>(v8586)
  t503 = extract<23:16>(v8586)
  t504 = extract<15:8>(v8586)
  t505 = extract<63:56>(v9077)
  t506 = extract<55:48>(v9077)
  t507 = extract<47:40>(v9077)
  t508 = extract<39:32>(v9077)
  t509 = extract<31:24>(v9077)
  t510 = extract<23:16>(v9077)
  t511 = extract<15:8>(v9077)
  t512 = extract<63:56>(v9416)
  t513 = extract<55:48>(v9416)
  t514 = extract<47:40>(v9416)
  t515 = extract<39:32>(v9416)
  t516 = extract<31:24>(v9416)
  t517 = extract<23:16>(v9416)
  t518 = extract<15:8>(v9416)
  t519 = extract<63:56>(v9476)
  t520 = extract<55:48>(v9476)
  t521 = extract<47:40>(v9476)
  t522 = extract<39:32>(v9476)
  t523 = extract<31:24>(v9476)
  t524 = extract<23:16>(v9476)
  t525 = extract<15:8>(v9476)
  t526 = extract<63:56>(v9674)
  t527 = extract<55:48>(v9674)
  t528 = extract<47:40>(v9674)
  t529 = extract<39:32>(v9674)
  t530 = extract<31:24>(v9674)
  t531 = extract<23:16>(v9674)
  t532 = extract<15:8>(v9674)
  t533 = extract<63:56>(v9754)
  t534 = extract<55:48>(v9754)
  t535 = extract<47:40>(v9754)
  t536 = extract<39:32>(v9754)
  t537 = extract<31:24>(v9754)
  t538 = extract<23:16>(v9754)
  t539 = extract<15:8>(v9754)
  t540 = extract<63:56>(v10054)
  t541 = extract<55:48>(v10054)
  t542 = extract<47:40>(v10054)
  t543 = extract<31:24>(v10054)
  t544 = extract<23:16>(v10054)
  t545 = extract<15:8>(v10054)
  t546 = extract<63:56>(v10143)
  t547 = extract<55:48>(v10143)
  t548 = extract<47:40>(v10143)
  t549 = extract<31:24>(v10143)
  t550 = extract<23:16>(v10143)
  t551 = extract<15:8>(v10143)
  t552 = extract<63:56>(v10422)
  t553 = extract<55:48>(v10422)
  t554 = extract<47:40>(v10422)
  t555 = extract<39:32>(v10422)
  t556 = extract<31:24>(v10422)
  t557 = extract<23:16>(v10422)
  t558 = extract<15:8>(v10422)
  t559 = extract<63:56>(v10426)
  t560 = extract<55:48>(v10426)
  t561 = extract<47:40>(v10426)
  t562 = extract<31:24>(v10426)
  t563 = extract<23:16>(v10426)
  t564 = extract<15:8>(v10426)
  t565 = extract<63:56>(v10442)
  t566 = extract<55:48>(v10442)
  t567 = extract<47:40>(v10442)
  t568 = extract<31:24>(v10442)
  t569 = extract<23:16>(v10442)
  t570 = extract<15:8>(v10442)
  t571 = extract<63:56>(v10400)
  t572 = extract<55:48>(v10400)
  t573 = extract<47:40>(v10400)
  t574 = extract<39:32>(v10400)
  t575 = extract<31:24>(v10400)
  t576 = extract<23:16>(v10400)
  t577 = extract<15:8>(v10400)
  t578 = extract<63:56>(v10434)
  t579 = extract<55:48>(v10434)
  t580 = extract<47:40>(v10434)
  t581 = extract<39:32>(v10434)
  t582 = extract<31:24>(v10434)
  t583 = extract<23:16>(v10434)
  t584 = extract<15:8>(v10434)
  t585 = (v10558 - v10647)
  t586 = extract<63:56>(v10558)
  t587 = extract<55:48>(v10558)
  t588 = extract<47:40>(v10558)
  t589 = extract<39:32>(v10558)
  t590 = extract<31:24>(v10558)
  t591 = extract<23:16>(v10558)
  t592 = extract<15:8>(v10558)
  t593 = extract<63:56>(v10678)
  t594 = extract<55:48>(v10678)
  t595 = extract<47:40>(v10678)
  t596 = extract<39:32>(v10678)
  t597 = extract<31:24>(v10678)
  t598 = extract<23:16>(v10678)
  t599 = extract<15:8>(v10678)
  t600 = (extract<31:0>(v10618) * 0x9f683947)
  t601 = (0xc3a8354 ^ v10696)
  t602 = (v10713 - 0xf)
  t603 = extract<63:56>(v10780)
  t604 = extract<55:48>(v10780)
  t605 = extract<47:40>(v10780)
  t606 = extract<39:32>(v10780)
  t607 = extract<31:24>(v10780)
  t608 = extract<23:16>(v10780)
  t609 = extract<15:8>(v10780)
  t610 = extract<63:56>(v10736)
  t611 = extract<55:48>(v10736)
  t612 = extract<47:40>(v10736)
  t613 = extract<39:32>(v10736)
  t614 = extract<31:24>(v10736)
  t615 = extract<23:16>(v10736)
  t616 = extract<15:8>(v10736)
  t617 = extract<63:56>(v10713)
  t618 = extract<55:48>(v10713)
  t619 = extract<47:40>(v10713)
  t620 = extract<39:32>(v10713)
  t621 = extract<31:24>(v10713)
  t622 = extract<23:16>(v10713)
  t623 = extract<15:8>(v10713)
  t624 = extract<63:56>(v10860)
  t625 = extract<55:48>(v10860)
  t626 = extract<47:40>(v10860)
  t627 = extract<39:32>(v10860)
  t628 = extract<31:24>(v10860)
  t629 = extract<23:16>(v10860)
  t630 = extract<15:8>(v10860)
  t631 = extract<63:56>(v10777)
  t632 = extract<55:48>(v10777)
  t633 = extract<47:40>(v10777)
  t634 = extract<39:32>(v10777)
  t635 = extract<31:24>(v10777)
  t636 = extract<23:16>(v10777)
  t637 = extract<15:8>(v10777)
  t638 = extract<63:56>(v10720)
  t639 = extract<55:48>(v10720)
  t640 = extract<47:40>(v10720)
  t641 = extract<39:32>(v10720)
  t642 = extract<31:24>(v10720)
  t643 = extract<23:16>(v10720)
  t644 = extract<15:8>(v10720)
  t645 = extract<63:56>(v10722)
  t646 = extract<55:48>(v10722)
  t647 = extract<47:40>(v10722)
  t648 = extract<39:32>(v10722)
  t649 = extract<31:24>(v10722)
  t650 = extract<23:16>(v10722)
  t651 = extract<15:8>(v10722)
  t652 = extract<63:56>(v10647)
  t653 = extract<55:48>(v10647)
  t654 = extract<47:40>(v10647)
  t655 = extract<39:32>(v10647)
  t656 = extract<31:24>(v10647)
  t657 = extract<23:16>(v10647)
  t658 = extract<15:8>(v10647)
  t659 = extract<63:56>(v10792)
  t660 = extract<55:48>(v10792)
  t661 = extract<47:40>(v10792)
  t662 = extract<39:32>(v10792)
  t663 = extract<31:24>(v10792)
  t664 = extract<23:16>(v10792)
  t665 = extract<15:8>(v10792)
  t666 = extract<63:56>(v10789)
  t667 = extract<55:48>(v10789)
  t668 = extract<47:40>(v10789)
  t669 = extract<39:32>(v10789)
  t670 = extract<31:24>(v10789)
  t671 = extract<23:16>(v10789)
  t672 = extract<15:8>(v10789)
  t673 = extract<63:56>(v10987)
  t674 = extract<55:48>(v10987)
  t675 = extract<47:40>(v10987)
  t676 = extract<39:32>(v10987)
  t677 = extract<31:24>(v10987)
  t678 = extract<23:16>(v10987)
  t679 = extract<15:8>(v10987)
  t680 = extract<63:56>(v10984)
  t681 = extract<55:48>(v10984)
  t682 = extract<47:40>(v10984)
  t683 = extract<39:32>(v10984)
  t684 = extract<31:24>(v10984)
  t685 = extract<23:16>(v10984)
  t686 = extract<15:8>(v10984)
  t687 = extract<63:56>(v10783)
  t688 = extract<55:48>(v10783)
  t689 = extract<47:40>(v10783)
  t690 = extract<39:32>(v10783)
  t691 = extract<31:24>(v10783)
  t692 = extract<23:16>(v10783)
  t693 = extract<15:8>(v10783)
  t694 = extract<63:56>(v10446)
  t695 = extract<55:48>(v10446)
  t696 = extract<47:40>(v10446)
  t697 = extract<39:32>(v10446)
  t698 = extract<31:24>(v10446)
  t699 = extract<23:16>(v10446)
  t700 = extract<15:8>(v10446)
  t701 = extract<63:56>(v11148)
  t702 = extract<55:48>(v11148)
  t703 = extract<47:40>(v11148)
  t704 = extract<39:32>(v11148)
  t705 = extract<31:24>(v11148)
  t706 = extract<23:16>(v11148)
  t707 = extract<15:8>(v11148)
  t708 = extract<63:56>(v10456)
  t709 = extract<55:48>(v10456)
  t710 = extract<47:40>(v10456)
  t711 = extract<39:32>(v10456)
  t712 = extract<31:24>(v10456)
  t713 = extract<23:16>(v10456)
  t714 = extract<15:8>(v10456)
  t715 = extract<63:56>(v11575)
  t716 = extract<55:48>(v11575)
  t717 = extract<47:40>(v11575)
  t718 = extract<39:32>(v11575)
  t719 = extract<31:24>(v11575)
  t720 = extract<23:16>(v11575)
  t721 = extract<15:8>(v11575)
  t722 = extract<63:56>(v11678)
  t723 = extract<55:48>(v11678)
  t724 = extract<47:40>(v11678)
  t725 = extract<39:32>(v11678)
  t726 = extract<31:24>(v11678)
  t727 = extract<23:16>(v11678)
  t728 = extract<15:8>(v11678)
  t729 = extract<63:56>(v11717)
  t730 = extract<55:48>(v11717)
  t731 = extract<47:40>(v11717)
  t732 = extract<39:32>(v11717)
  t733 = extract<31:24>(v11717)
  t734 = extract<23:16>(v11717)
  t735 = extract<15:8>(v11717)
  t736 = extract<63:56>(v11750)
  t737 = extract<55:48>(v11750)
  t738 = extract<47:40>(v11750)
  t739 = extract<39:32>(v11750)
  t740 = extract<31:24>(v11750)
  t741 = extract<23:16>(v11750)
  t742 = extract<15:8>(v11750)
  t743 = extract<63:56>(v11763)
  t744 = extract<55:48>(v11763)
  t745 = extract<47:40>(v11763)
  t746 = extract<39:32>(v11763)
  t747 = extract<31:24>(v11763)
  t748 = extract<23:16>(v11763)
  t749 = extract<15:8>(v11763)
  t750 = extract<63:56>(v11802)
  t751 = extract<55:48>(v11802)
  t752 = extract<47:40>(v11802)
  t753 = extract<39:32>(v11802)
  t754 = extract<31:24>(v11802)
  t755 = extract<23:16>(v11802)
  t756 = extract<15:8>(v11802)
  t757 = extract<63:56>(v11828)
  t758 = extract<55:48>(v11828)
  t759 = extract<47:40>(v11828)
  t760 = extract<39:32>(v11828)
  t761 = extract<31:24>(v11828)
  t762 = extract<23:16>(v11828)
  t763 = extract<15:8>(v11828)
  t764 = extract<63:56>(v11841)
  t765 = extract<55:48>(v11841)
  t766 = extract<47:40>(v11841)
  t767 = extract<39:32>(v11841)
  t768 = extract<31:24>(v11841)
  t769 = extract<23:16>(v11841)
  t770 = extract<15:8>(v11841)
  t771 = extract<63:56>(v12178)
  t772 = extract<55:48>(v12178)
  t773 = extract<47:40>(v12178)
  t774 = extract<39:32>(v12178)
  t775 = extract<31:24>(v12178)
  t776 = extract<23:16>(v12178)
  t777 = extract<15:8>(v12178)
  t778 = extract<63:56>(v11601)
  t779 = extract<55:48>(v11601)
  t780 = extract<47:40>(v11601)
  t781 = extract<39:32>(v11601)
  t782 = extract<31:24>(v11601)
  t783 = extract<23:16>(v11601)
  t784 = extract<15:8>(v11601)
  t785 = extract<63:56>(v13621)
  t786 = extract<55:48>(v13621)
  t787 = extract<47:40>(v13621)
  t788 = extract<39:32>(v13621)
  t789 = extract<31:24>(v13621)
  t790 = extract<23:16>(v13621)
  t791 = extract<15:8>(v13621)
  t792 = extract<63:56>(v13916)
  t793 = extract<55:48>(v13916)
  t794 = extract<47:40>(v13916)
  t795 = extract<39:32>(v13916)
  t796 = extract<31:24>(v13916)
  t797 = extract<23:16>(v13916)
  t798 = extract<15:8>(v13916)
  t799 = (extract<31:0>(v14947) & 0x1)
  t800 = extract<63:56>(v14988)
  t801 = extract<55:48>(v14988)
  t802 = extract<47:40>(v14988)
  t803 = extract<39:32>(v14988)
  t804 = extract<31:24>(v14987)
  t805 = extract<23:16>(v14987)
  t806 = extract<15:8>(v14987)
  t807 = extract<63:56>(v15112)
  t808 = extract<55:48>(v15112)
  t809 = extract<47:40>(v15112)
  t810 = extract<39:32>(v15112)
  t811 = extract<31:24>(v15112)
  t812 = extract<23:16>(v15112)
  t813 = extract<15:8>(v15112)
  t814 = extract<63:56>(v16486)
  t815 = extract<55:48>(v16486)
  t816 = extract<47:40>(v16486)
  t817 = extract<39:32>(v16486)
  t818 = extract<31:24>(v16486)
  t819 = extract<23:16>(v16486)
  t820 = extract<15:8>(v16486)
  t821 = extract<63:56>(v15991)
  t822 = extract<55:48>(v15991)
  t823 = extract<47:40>(v15991)
  t824 = extract<39:32>(v15991)
  t825 = extract<31:24>(v15991)
  t826 = extract<23:16>(v15991)
  t827 = extract<15:8>(v15991)
  t828 = extract<63:56>(v16403)
  t829 = extract<55:48>(v16403)
  t830 = extract<47:40>(v16403)
  t831 = extract<39:32>(v16403)
  t832 = extract<31:24>(v16403)
  t833 = extract<23:16>(v16403)
  t834 = extract<15:8>(v16403)
  t835 = extract<63:56>(v16732)
  t836 = extract<55:48>(v16732)
  t837 = extract<47:40>(v16732)
  t838 = extract<39:32>(v16732)
  t839 = extract<31:24>(v16732)
  t840 = extract<23:16>(v16732)
  t841 = extract<15:8>(v16732)
  t842 = extract<63:56>(v16825)
  t843 = extract<55:48>(v16825)
  t844 = extract<47:40>(v16825)
  t845 = extract<39:32>(v16825)
  t846 = extract<31:24>(v16825)
  t847 = extract<23:16>(v16825)
  t848 = extract<15:8>(v16825)
  t849 = extract<63:56>(v16903)
  t850 = extract<55:48>(v16903)
  t851 = extract<47:40>(v16903)
  t852 = extract<39:32>(v16903)
  t853 = extract<31:24>(v16903)
  t854 = extract<23:16>(v16903)
  t855 = extract<15:8>(v16903)
  t856 = extract<63:56>(v17039)
  t857 = extract<55:48>(v17039)
  t858 = extract<47:40>(v17039)
  t859 = extract<39:32>(v17039)
  t860 = extract<31:24>(v17039)
  t861 = extract<23:16>(v17039)
  t862 = extract<15:8>(v17039)
  t863 = extract<63:56>(v17205)
  t864 = extract<55:48>(v17205)
  t865 = extract<47:40>(v17205)
  t866 = extract<31:24>(v17205)
  t867 = extract<23:16>(v17205)
  t868 = extract<15:8>(v17205)
  t869 = extract<7:0>(v17743)
  t870 = (0x2 * extract<7:0>(v17743))
  t871 = (0x3 * extract<7:0>(v17743))
  t872 = (0x4 * extract<7:0>(v17743))
  t873 = (0x5 * extract<7:0>(v17743))
  t874 = (0x6 * extract<7:0>(v17743))
  t875 = (0x7 * extract<7:0>(v17743))
  t876 = (0x8 * extract<7:0>(v17743))
  t877 = (0x9 * extract<7:0>(v17743))
  t878 = (0xa * extract<7:0>(v17743))
  t879 = (0xb * extract<7:0>(v17743))
  t880 = (0xc * extract<7:0>(v17743))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18177b700: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ad197f: mov rbp, rsp
    rbp = v2783;

    // 0x180ad1989: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180ad1994: mov r13, qword ptr [r12 + 0x178]
    r13 = v2057;

    // 0x180ad199c: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x180ad19b8: sub rcx, r13
    rcx = t1;

    // 0x180ad19bf: mov rdx, rcx
    rdx = v2833;

    // 0x180ad19c2: sub rdx, rax
    rdx = t2;

    // 0x180ad19cf: add rcx, rdx
    rcx = t3;

    // 0x180ad1a0f: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x180ad1a38: imul rcx, rdx
    rcx = v2864;

    // 0x180ad1a3c: add rax, r13
    rax = t4;

    // 0x180ad1a3f: add rax, rcx
    rax = t5;

    // 0x180ad1a49: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180ad1a55: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180ad1a61: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180ad1a6d: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180ad1a7c: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180ad1a8b: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180ad1a9a: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180ad1aa9: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180ad1ab8: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180ad1ac7: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180ad1ad6: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x180ad1afd: mov rax, r9
    rax = v3167;

    // 0x180ad1b00: xor rax, r8
    rax = v3169;

    // 0x180ad1b07: mov rcx, rax
    rcx = v3180;

    // 0x180ad1b0e: mov rdx, rax
    rdx = v3180;

    // 0x180ad1b25: mov rdi, r9
    rdi = v3167;

    // 0x180ad1b28: xor rdi, rsi
    rdi = v3216;

    // 0x180ad1b2f: mov rcx, rdi
    rcx = v3227;

    // 0x180ad1b36: mov rax, rdi
    rax = v3227;

    // 0x180ad1b58: mov rdi, r9
    rdi = v3167;

    // 0x180ad1b5b: xor rdi, rsi
    rdi = v3278;

    // 0x180ad1b62: mov rcx, rdi
    rcx = v3289;

    // 0x180ad1b69: mov r8, rdi
    r8 = v3289;

    // 0x180ad1ba4: mov rdi, r9
    rdi = v3167;

    // 0x180ad1ba7: xor rdi, rsi
    rdi = v3361;

    // 0x180ad1bae: mov rcx, rdi
    rcx = v3372;

    // 0x180ad1bb5: mov r8, rdi
    r8 = v3372;

    // 0x180ad1bf5: sub r15, r13
    r15 = t6;

    // 0x180ad1c1a: mov rdx, r9
    rdx = v3167;

    // 0x180ad1c1d: mov rsi, r9
    rsi = v3167;

    // 0x180ad1c24: mov rdi, r9
    rdi = v3167;

    // 0x180ad1c8a: mov r10, rdx
    r10 = v3510;

    // 0x180ad1c8d: mov rsi, rdx
    rsi = v3510;

    // 0x180ad1cbf: lea rdx, [rcx + r15]
    rdx = t7;

    // 0x180ad1cc3: imul rdx, rsi
    rdx = v3811;

    // 0x180ad1cc7: add rcx, qword ptr [rbp - 0x38]
    rcx = t8;

    // 0x180ad1ccb: sub rcx, rdx
    rcx = t9;

    // 0x180ad1cce: add rax, r13
    rax = t10;

    // 0x180ad1cd1: add rax, rdx
    rax = t11;

    // 0x180ad1cd4: imul rcx, qword ptr [rbp - 0x30]
    rcx = v3825;

    // 0x180ad1cd9: add rax, rcx
    rax = t12;

    // 0x180ad1d05: mov rcx, rax
    rcx = v3863;

    // 0x180ad1d08: mov r8, rax
    r8 = v3863;

    // 0x180ad1d18: mov rsi, rcx
    rsi = v3909;

    // 0x180ad1d40: mov rdx, r8
    rdx = v3896;

    // 0x180ad1d75: mov r11, r10
    r11 = v3723;

    // 0x180ad1d86: mov rdx, r11
    rdx = v4075;

    // 0x180ad1deb: mov r9, rax
    r9 = v4271;

    // 0x180ad1e0f: mov r14, rdi
    r14 = v4095;

    // 0x180ad1e85: mov rbx, rcx
    rbx = v4079;

    // 0x180ad1ea8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4312;

    // 0x180ad1efe: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4370;

    // 0x180ad1f3b: mov r15, qword ptr [rbp - 0x148]
    r15 = v4423;

    // 0x180ad1f66: mov r13, qword ptr [rbp - 0x10]
    r13 = v4568;

    // 0x180ad1fb4: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4104;

    // 0x180ad1fed: mov r11, qword ptr [rbp - 0x150]
    r11 = v4679;

    // 0x180ad2045: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4176;

    // 0x180ad204f: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4122;

    // 0x180ad205c: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4196;

    // 0x180ad2066: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4095;

    // 0x180ad208c: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4271;

    // 0x180ad209a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4370;

    // 0x180ad20a1: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4079;

    // 0x180ad214d: or r12, r10
    r12 = v5688;

    // 0x180ad2161: or rdx, r11
    rdx = v5711;

    // 0x180ad216e: mov r9, rdx
    r9 = v5718;

    // 0x180ad2171: xor r9, r8
    r9 = v5725;

    // 0x180ad2178: mov rcx, r9
    rcx = v5736;

    // 0x180ad217f: mov rdi, r9
    rdi = v5736;

    // 0x180ad2186: shr rdi, cl
    rdi = v5751;

    // 0x180ad2193: mov r11, rdx
    r11 = v5718;

    // 0x180ad2196: xor r11, r10
    r11 = v5765;

    // 0x180ad219d: mov rcx, r11
    rcx = v5776;

    // 0x180ad21a4: mov rsi, r11
    rsi = v5776;

    // 0x180ad21d6: mov r9, rdx
    r9 = v5718;

    // 0x180ad21d9: xor r9, rdi
    r9 = v5843;

    // 0x180ad21e0: mov rcx, r9
    rcx = v5854;

    // 0x180ad21e7: mov r10, r9
    r10 = v5854;

    // 0x180ad2215: xor rdx, r8
    rdx = v5917;

    // 0x180ad221c: mov rcx, rdx
    rcx = v5926;

    // 0x180ad2223: mov r9, rdx
    r9 = v5926;

    // 0x180ad225c: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3798;

    // 0x180ad2278: mov r13, qword ptr [rbp - 0xe0]
    r13 = v2820;

    // 0x180ad228f: mov r10, qword ptr [rbp - 0x90]
    r10 = v3461;

    // 0x180ad2296: add r10, rcx
    r10 = t13;

    // 0x180ad2299: add rcx, qword ptr [rbp - 0x38]
    rcx = t14;

    // 0x180ad22a4: mov rdx, r8
    rdx = v6083;

    // 0x180ad22a7: mov r15, qword ptr [rbp - 0x88]
    r15 = v4055;

    // 0x180ad22b4: mov r9, qword ptr [rbp - 0x30]
    r9 = v2978;

    // 0x180ad22b8: imul rdx, r9
    rdx = v6097;

    // 0x180ad22bc: imul r10, rdi
    r10 = v6067;

    // 0x180ad22c0: sub rcx, r10
    rcx = t15;

    // 0x180ad22c3: imul rcx, r9
    rcx = v6115;

    // 0x180ad22c7: add r11, qword ptr [rbp - 0x98]
    r11 = t16;

    // 0x180ad22ce: add r11, r10
    r11 = t17;

    // 0x180ad22d1: add r11, rcx
    r11 = t18;

    // 0x180ad22e5: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3087;

    // 0x180ad22ff: mov rbx, rcx
    rbx = v6191;

    // 0x180ad230c: mov r11, qword ptr [rbp - 0x118]
    r11 = v3152;

    // 0x180ad2313: mov rdi, r11
    rdi = v6203;

    // 0x180ad231d: mov rcx, rdi
    rcx = v6214;

    // 0x180ad2324: mov r8, rdi
    r8 = v6214;

    // 0x180ad232b: shr r8, cl
    r8 = v6229;

    // 0x180ad2331: mov r9, r8
    r9 = v6243;

    // 0x180ad233e: mov r10, r11
    r10 = v6203;

    // 0x180ad2348: mov rcx, r10
    rcx = v6263;

    // 0x180ad234f: mov rdi, r10
    rdi = v6263;

    // 0x180ad236e: mov r8, r11
    r8 = v6203;

    // 0x180ad2378: mov rcx, r8
    rcx = v6318;

    // 0x180ad237f: mov r10, r8
    r10 = v6318;

    // 0x180ad23aa: mov r10, r11
    r10 = v6203;

    // 0x180ad23ad: mov r14, r11
    r14 = v6203;

    // 0x180ad23b7: mov rcx, r10
    rcx = v6387;

    // 0x180ad23be: mov r11, r10
    r11 = v6387;

    // 0x180ad23df: imul rbx, qword ptr [rbp - 0x40]
    rbx = v6199;

    // 0x180ad2411: mov r10, r14
    r10 = v6378;

    // 0x180ad241b: mov rcx, r10
    rcx = v6513;

    // 0x180ad2422: mov r11, r10
    r11 = v6513;

    // 0x180ad244d: mov r9, rcx
    r9 = v6574;

    // 0x180ad2461: mov r14, qword ptr [rbp - 0x110]
    r14 = v2942;

    // 0x180ad2468: mov r10, r14
    r10 = v6596;

    // 0x180ad246b: xor r10, r8
    r10 = t19;

    // 0x180ad246e: imul r10, r8
    r10 = t20;

    // 0x180ad2472: mov rcx, r10
    rcx = v6607;

    // 0x180ad2475: shr rcx, 0x3c
    rcx = t21;

    // 0x180ad2479: mov rdi, r10
    rdi = v6607;

    // 0x180ad247c: shr rdi, 0x20
    rdi = t22;

    // 0x180ad2480: shr rdi, cl
    rdi = t23;

    // 0x180ad248d: mov rbx, r14
    rbx = v6596;

    // 0x180ad2490: mov r12, r14
    r12 = v6596;

    // 0x180ad2493: xor rbx, r11
    rbx = t24;

    // 0x180ad2496: imul rbx, r11
    rbx = t25;

    // 0x180ad249a: mov rcx, rbx
    rcx = v6649;

    // 0x180ad249d: shr rcx, 0x3c
    rcx = t26;

    // 0x180ad24a1: mov r14, rbx
    r14 = v6649;

    // 0x180ad24a4: shr r14, 0x20
    r14 = t27;

    // 0x180ad24a8: shr r14, cl
    r14 = t28;

    // 0x180ad24ab: xor rdi, r10
    rdi = t29;

    // 0x180ad24ae: imul rdi, r8
    rdi = t30;

    // 0x180ad24b2: xor r14, rbx
    r14 = t31;

    // 0x180ad24b5: imul r14, r11
    r14 = t32;

    // 0x180ad24b9: xor r14, rdi
    r14 = t33;

    // 0x180ad24c6: xor r8, r14
    r8 = t34;

    // 0x180ad24d3: mov r11, r12
    r11 = v6640;

    // 0x180ad24d6: xor r11, r10
    r11 = t35;

    // 0x180ad24d9: imul r11, r10
    r11 = t36;

    // 0x180ad24dd: mov rcx, r11
    rcx = v6727;

    // 0x180ad24e0: shr rcx, 0x3c
    rcx = t37;

    // 0x180ad24e4: mov rbx, r11
    rbx = v6727;

    // 0x180ad24e7: shr rbx, 0x20
    rbx = t38;

    // 0x180ad24eb: shr rbx, cl
    rbx = t39;

    // 0x180ad24ee: xor rbx, r11
    rbx = t40;

    // 0x180ad24f1: imul rbx, r10
    rbx = t41;

    // 0x180ad24f5: xor rbx, rdi
    rbx = t42;

    // 0x180ad2502: xor rcx, rbx
    rcx = t43;

    // 0x180ad250b: or rcx, r8
    rcx = t44;

    // 0x180ad250e: sete bl
    rbx = t45;

    // 0x180ad2511: mov r8, r12
    r8 = v6640;

    // 0x180ad251e: xor r8, r9
    r8 = t46;

    // 0x180ad2521: imul r8, r9
    r8 = t47;

    // 0x180ad2525: mov rcx, r8
    rcx = v6814;

    // 0x180ad2528: shr rcx, 0x3c
    rcx = t48;

    // 0x180ad252c: mov r10, r8
    r10 = v6814;

    // 0x180ad252f: shr r10, 0x20
    r10 = t49;

    // 0x180ad2533: shr r10, cl
    r10 = t50;

    // 0x180ad2536: xor r10, r8
    r10 = t51;

    // 0x180ad2539: imul r10, r9
    r10 = t52;

    // 0x180ad253d: xor r10, rdi
    r10 = t53;

    // 0x180ad2558: sete r9b
    r9 = t54;

    // 0x180ad2566: mov rdx, r12
    rdx = v6640;

    // 0x180ad2569: xor rdx, rax
    rdx = t55;

    // 0x180ad256c: imul rdx, rax
    rdx = t56;

    // 0x180ad2570: mov rcx, rdx
    rcx = v6895;

    // 0x180ad2573: shr rcx, 0x3c
    rcx = t57;

    // 0x180ad2577: mov r10, rdx
    r10 = v6895;

    // 0x180ad257a: shr r10, 0x20
    r10 = t58;

    // 0x180ad257e: shr r10, cl
    r10 = t59;

    // 0x180ad2581: and r9d, ebx
    r9 = t60;

    // 0x180ad2584: mov r11, r9
    r11 = v6925;

    // 0x180ad258e: xor r10, rdx
    r10 = t61;

    // 0x180ad2591: imul r10, rax
    r10 = t62;

    // 0x180ad2595: xor r10, rdi
    r10 = t63;

    // 0x180ad259f: mov rax, r10
    rax = v6956;

    // 0x180ad25a2: sub rax, rsi
    rax = v6974;

    // 0x180ad25af: add r9, rax
    r9 = t64;

    // 0x180ad25bc: mov r10, r8
    r10 = v6880;

    // 0x180ad25bf: xor r10, rdx
    r10 = v6994;

    // 0x180ad25c6: mov rcx, r10
    rcx = v7005;

    // 0x180ad25cd: mov rax, r10
    rax = v7005;

    // 0x180ad25d7: imul r9, r11
    r9 = t65;

    // 0x180ad25db: add r9, rsi
    r9 = v7034;

    // 0x180ad25ef: mov r10, r8
    r10 = v6880;

    // 0x180ad25f2: xor r10, rdx
    r10 = v7057;

    // 0x180ad25f9: mov rcx, r10
    rcx = v7068;

    // 0x180ad2600: mov rsi, r10
    rsi = v7068;

    // 0x180ad261e: mov r11, r8
    r11 = v6880;

    // 0x180ad2625: xor r11, r10
    r11 = v7115;

    // 0x180ad262c: mov rcx, r11
    rcx = v7137;

    // 0x180ad2633: mov rdx, r11
    rdx = v7137;

    // 0x180ad264a: mov rbx, rcx
    rbx = v7168;

    // 0x180ad2665: mov r10, r8
    r10 = v6880;

    // 0x180ad2668: xor r10, rsi
    r10 = v7206;

    // 0x180ad266f: mov rcx, r10
    rcx = v7217;

    // 0x180ad2676: mov r11, r10
    r11 = v7217;

    // 0x180ad267d: shr r11, cl
    r11 = v7232;

    // 0x180ad26b6: sub r12, r9
    r12 = t66;

    // 0x180ad26b9: mov r14, r13
    r14 = v6046;

    // 0x180ad26c4: mov r8, rax
    r8 = v7320;

    // 0x180ad26cb: mov rax, rcx
    rax = v7248;

    // 0x180ad26e1: mov rbx, qword ptr [rbp - 0x128]
    rbx = v3139;

    // 0x180ad26e8: mov rsi, rbx
    rsi = v7360;

    // 0x180ad26eb: xor rsi, rdx
    rsi = v7358;

    // 0x180ad26f2: mov rcx, rsi
    rcx = v7371;

    // 0x180ad26f9: mov r13, rsi
    r13 = v7371;

    // 0x180ad2710: mov r11, rbx
    r11 = v7360;

    // 0x180ad2713: xor r11, r10
    r11 = v7407;

    // 0x180ad271a: mov rcx, r11
    rcx = v7418;

    // 0x180ad2721: mov rsi, r11
    rsi = v7418;

    // 0x180ad2743: mov r10, rbx
    r10 = v7360;

    // 0x180ad2746: mov r15, rbx
    r15 = v7360;

    // 0x180ad2749: xor r10, rdx
    r10 = v7469;

    // 0x180ad2750: mov rcx, r10
    rcx = v7482;

    // 0x180ad2757: mov r11, r10
    r11 = v7482;

    // 0x180ad275e: shr r11, cl
    r11 = v7497;

    // 0x180ad2791: mov rdx, r10
    rdx = v7558;

    // 0x180ad2794: or rdx, r8
    rdx = v7565;

    // 0x180ad279b: imul r12, rdx
    r12 = v7306;

    // 0x180ad27ac: lea rax, [r9 + r12]
    rax = t67;

    // 0x180ad27ba: sub rdx, rax
    rdx = t68;

    // 0x180ad27bd: imul rdx, rsi
    rdx = v7613;

    // 0x180ad27c4: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2903;

    // 0x180ad27cb: add rax, rdx
    rax = t69;

    // 0x180ad27d8: sub r8, rax
    r8 = t70;

    // 0x180ad27e3: imul r8, rsi
    r8 = v7646;

    // 0x180ad27f7: mov rsi, r15
    rsi = v7473;

    // 0x180ad27fa: xor r15, r11
    r15 = v7680;

    // 0x180ad2801: mov rcx, r15
    rcx = v7691;

    // 0x180ad2808: mov r14, r15
    r14 = v7691;

    // 0x180ad283c: mov r11, rsi
    r11 = v7682;

    // 0x180ad283f: xor r11, r14
    r11 = v7764;

    // 0x180ad2846: mov rcx, r11
    rcx = v7775;

    // 0x180ad284d: mov rsi, r11
    rsi = v7775;

    // 0x180ad2854: shr rsi, cl
    rsi = v7790;

    // 0x180ad286e: mov rcx, rsi
    rcx = v7835;

    // 0x180ad2871: sub rcx, r9
    rcx = t71;

    // 0x180ad2874: sub rcx, r12
    rcx = t72;

    // 0x180ad2877: sub rcx, rdx
    rcx = t73;

    // 0x180ad287a: sub rcx, r8
    rcx = t74;

    // 0x180ad2887: add rdx, rcx
    rdx = t75;

    // 0x180ad288a: add rax, qword ptr [rbp - 0x138]
    rax = t76;

    // 0x180ad2891: add rax, r8
    rax = t77;

    // 0x180ad289e: add rcx, rax
    rcx = t78;

    // 0x180ad28a5: add rcx, rdx
    rcx = v7915;

    // 0x180ad28ac: mov r8, qword ptr [rbp - 0x38]
    r8 = v6880;

    // 0x180ad28ef: mov r11, rdi
    r11 = v8048;

    // 0x180ad28f6: or rax, r11
    rax = v8058;

    // 0x180ad2927: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6143;

    // 0x180ad2933: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3126;

    // 0x180ad2941: mov r8, qword ptr [rbp - 0x68]
    r8 = v6443;

    // 0x180ad295c: mov r14, qword ptr [rbp - 0x170]
    r14 = v3022;

    // 0x180ad2963: sub rax, r14
    rax = t79;

    // 0x180ad2966: add rax, rdi
    rax = v8204;

    // 0x180ad2969: imul rax, qword ptr [rbp - 0x30]
    rax = v8212;

    // 0x180ad296e: add r14, rax
    r14 = t80;

    // 0x180ad2971: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3863;

    // 0x180ad29a6: mov r11, rcx
    r11 = v8319;

    // 0x180ad29ad: or rdi, r11
    rdi = v8329;

    // 0x180ad29b0: mov r11, qword ptr [rbp - 0x158]
    r11 = v3909;

    // 0x180ad29be: mov r13, r11
    r13 = v8345;

    // 0x180ad29e7: sub rdi, r14
    rdi = t81;

    // 0x180ad29ea: add rdi, rcx
    rdi = v8450;

    // 0x180ad29ed: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2820;

    // 0x180ad29fa: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3113;

    // 0x180ad2a01: shr rdx, cl
    rdx = t82;

    // 0x180ad2a04: imul rdi, r10
    rdi = v8458;

    // 0x180ad2a08: sub rdx, r14
    rdx = t83;

    // 0x180ad2a0b: lea rcx, [r14 + rdi]
    rcx = t84;

    // 0x180ad2a0f: add rax, rdi
    rax = t85;

    // 0x180ad2a12: sub rdx, rdi
    rdx = t86;

    // 0x180ad2a15: neg rax
    rax = t87;

    // 0x180ad2a18: mov rsi, rax
    rsi = v8522;

    // 0x180ad2a1b: mov r8, qword ptr [rbp - 0x48]
    r8 = v7596;

    // 0x180ad2a1f: imul rsi, r8
    rsi = v8530;

    // 0x180ad2a23: add rcx, rsi
    rcx = t88;

    // 0x180ad2a26: sub rdx, rsi
    rdx = t89;

    // 0x180ad2a29: sub rax, rsi
    rax = t90;

    // 0x180ad2a2c: imul rdx, qword ptr [rbp - 0x20]
    rdx = v8546;

    // 0x180ad2a31: add rcx, rdx
    rcx = t91;

    // 0x180ad2a34: sub rax, rdx
    rax = t92;

    // 0x180ad2a3c: add rax, rcx
    rax = v8566;

    // 0x180ad2a7f: mov rdx, r9
    rdx = v8151;

    // 0x180ad2a8f: mov rdi, r9
    rdi = v8151;

    // 0x180ad2ac3: mov r13, r9
    r13 = v8151;

    // 0x180ad2b20: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7286;

    // 0x180ad2b28: mov r9, qword ptr [rbp - 0x180]
    r9 = v3048;

    // 0x180ad2b2f: sub r9, r12
    r9 = t93;

    // 0x180ad2b5a: mov r15, r8
    r15 = v8532;

    // 0x180ad2b63: imul rdx, r9
    rdx = v8945;

    // 0x180ad2b67: mov rdi, qword ptr [rbp - 0x110]
    rdi = v2942;

    // 0x180ad2b6e: sub rdi, r12
    rdi = t94;

    // 0x180ad2b71: lea rsi, [rdx + r12]
    rsi = t95;

    // 0x180ad2b75: sub rdi, rdx
    rdi = t96;

    // 0x180ad2b78: sub r9, rdx
    r9 = t97;

    // 0x180ad2b7b: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7654;

    // 0x180ad2b7f: imul rdi, rbx
    rdi = v9031;

    // 0x180ad2b83: add rsi, rdi
    rsi = t98;

    // 0x180ad2b86: mov rdx, r9
    rdx = v9039;

    // 0x180ad2b89: sub rdx, rdi
    rdx = t99;

    // 0x180ad2b8c: mov r13, qword ptr [rbp - 0x28]
    r13 = v7806;

    // 0x180ad2b94: add rdx, rsi
    rdx = v9053;

    // 0x180ad2b97: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5408;

    // 0x180ad2b9e: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5456;

    // 0x180ad2bb7: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5547;

    // 0x180ad2bc7: or r9, rsi
    r9 = v9099;

    // 0x180ad2bcd: mov r12, qword ptr [rbp - 0x160]
    r12 = v2673;

    // 0x180ad2bd4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7927;

    // 0x180ad2bfa: or r9, rax
    r9 = v9200;

    // 0x180ad2bfd: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5607;

    // 0x180ad2c08: mov rax, qword ptr [rbp - 0xd0]
    rax = v5513;

    // 0x180ad2c0f: or rax, rcx
    rax = v9232;

    // 0x180ad2c26: mov rax, r9
    rax = v9216;

    // 0x180ad2c29: mov rdi, qword ptr [rbp - 0x188]
    rdi = v3061;

    // 0x180ad2c30: sub rax, rdi
    rax = t100;

    // 0x180ad2c33: mov r8, qword ptr [rbp - 0x30]
    r8 = v7320;

    // 0x180ad2c37: imul rax, r8
    rax = v9256;

    // 0x180ad2c3b: add rdi, rax
    rdi = t101;

    // 0x180ad2c42: sub rdx, rdi
    rdx = t102;

    // 0x180ad2c45: add rdx, rsi
    rdx = v9285;

    // 0x180ad2c48: imul rdx, r10
    rdx = v9293;

    // 0x180ad2c4c: mov r14, qword ptr [rbp - 0x130]
    r14 = v3113;

    // 0x180ad2c53: mov rsi, r14
    rsi = v9305;

    // 0x180ad2c56: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3074;

    // 0x180ad2c5d: and rsi, rcx
    rsi = t103;

    // 0x180ad2c60: sub rsi, rdi
    rsi = t104;

    // 0x180ad2c63: add rdi, rdx
    rdi = t105;

    // 0x180ad2c66: add rax, rdx
    rax = t106;

    // 0x180ad2c69: sub rsi, rdx
    rsi = t107;

    // 0x180ad2c6c: neg rax
    rax = t108;

    // 0x180ad2c6f: mov rdx, rax
    rdx = v9350;

    // 0x180ad2c72: imul rdx, r15
    rdx = v9358;

    // 0x180ad2c76: add rdi, rdx
    rdi = t109;

    // 0x180ad2c79: sub rsi, rdx
    rsi = t110;

    // 0x180ad2c7c: sub rax, rdx
    rax = t111;

    // 0x180ad2c7f: imul rsi, rbx
    rsi = v9372;

    // 0x180ad2c83: mov r15, rbx
    r15 = v9047;

    // 0x180ad2c86: add rdi, rsi
    rdi = t112;

    // 0x180ad2c89: sub rax, rsi
    rax = t113;

    // 0x180ad2c8c: mov rdx, r13
    rdx = v9071;

    // 0x180ad2c93: add rax, rdi
    rax = v9394;

    // 0x180ad2c9e: mov al, byte ptr [rbp - 2]
    rax = t114;

    // 0x180ad2ca1: or al, byte ptr [rbp - 8]
    rax = t115;

    // 0x180ad2ca4: mov r13, r14
    r13 = v9305;

    // 0x180ad2ca7: sub rcx, r14
    rcx = t116;

    // 0x180ad2cb0: or rax, rdx
    rax = v9410;

    // 0x180ad2cb3: mov r11, rdx
    r11 = v9410;

    // 0x180ad2cba: add rax, r14
    rax = v9305;

    // 0x180ad2cbd: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2820;

    // 0x180ad2ccc: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6880;

    // 0x180ad2cdb: mov rax, qword ptr [rbp - 0x198]
    rax = v3100;

    // 0x180ad2ce2: sub rdi, rax
    rdi = t117;

    // 0x180ad2ce5: imul rdi, r8
    rdi = v9525;

    // 0x180ad2ce9: mov rbx, r8
    rbx = v9264;

    // 0x180ad2cec: add rax, rdi
    rax = t118;

    // 0x180ad2cef: mov r8, rdi
    r8 = v9533;

    // 0x180ad2cf2: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3863;

    // 0x180ad2cfc: sub rdx, rax
    rdx = t119;

    // 0x180ad2cff: mov rcx, rax
    rcx = v9539;

    // 0x180ad2d02: imul rdx, r10
    rdx = v9558;

    // 0x180ad2d06: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3139;

    // 0x180ad2d0d: mov rax, rsi
    rax = v9572;

    // 0x180ad2d10: sub rax, rcx
    rax = t120;

    // 0x180ad2d13: add rcx, rdx
    rcx = t121;

    // 0x180ad2d16: add r8, rdx
    r8 = t122;

    // 0x180ad2d19: sub rax, rdx
    rax = t123;

    // 0x180ad2d1c: neg r8
    r8 = t124;

    // 0x180ad2d1f: mov rdx, r8
    rdx = v9608;

    // 0x180ad2d22: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7596;

    // 0x180ad2d26: imul rdx, rdi
    rdx = v9616;

    // 0x180ad2d2a: add rcx, rdx
    rcx = t125;

    // 0x180ad2d2d: sub rax, rdx
    rax = t126;

    // 0x180ad2d30: sub r8, rdx
    r8 = t127;

    // 0x180ad2d33: mov r14, r15
    r14 = v9392;

    // 0x180ad2d36: imul rax, r15
    rax = v9632;

    // 0x180ad2d3a: add rcx, rax
    rcx = t128;

    // 0x180ad2d3d: sub r8, rax
    r8 = t129;

    // 0x180ad2d44: add r8, rcx
    r8 = v9654;

    // 0x180ad2d4f: mov rax, qword ptr [rbp - 0xe8]
    rax = v3798;

    // 0x180ad2d5e: mov rcx, rax
    rcx = v9709;

    // 0x180ad2d61: mov rax, r11
    rax = v9470;

    // 0x180ad2d64: mov r15, r11
    r15 = v9470;

    // 0x180ad2d67: or rax, r14
    rax = v9648;

    // 0x180ad2d6d: or rcx, rax
    rcx = v9722;

    // 0x180ad2d7a: imul rdx, rcx
    rdx = v9738;

    // 0x180ad2d8b: imul rcx, r13
    rcx = v9444;

    // 0x180ad2d97: sub r9, rsi
    r9 = v9216;

    // 0x180ad2d9a: imul r9, rbx
    r9 = v9769;

    // 0x180ad2d9e: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4075;

    // 0x180ad2da5: sub rcx, rsi
    rcx = v9781;

    // 0x180ad2da8: mov r8, rsi
    r8 = v9572;

    // 0x180ad2db1: mov rbx, rdi
    rbx = v9618;

    // 0x180ad2db4: imul r10, rcx
    r10 = v9793;

    // 0x180ad2dc6: add r10, rcx
    r10 = v9822;

    // 0x180ad2dd3: mov rcx, rsi
    rcx = v9572;

    // 0x180ad2df7: or r8, rdx
    r8 = v9857;

    // 0x180ad2e07: mov r9, qword ptr [rbp - 0x90]
    r9 = v6574;

    // 0x180ad2e12: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3152;

    // 0x180ad2e1c: mov rdi, qword ptr [rbp - 0x138]
    rdi = v2805;

    // 0x180ad2e23: mov rdx, rdi
    rdx = v9938;

    // 0x180ad2e29: lea rax, [rcx + r8]
    rax = v9905;

    // 0x180ad2e2d: sub rsi, rcx
    rsi = v9930;

    // 0x180ad2e30: sub rdx, rcx
    rdx = v9942;

    // 0x180ad2e33: mov r11, qword ptr [rbp - 0x88]
    r11 = v6925;

    // 0x180ad2e3a: imul rsi, r11
    rsi = t130;

    // 0x180ad2e3e: mov rcx, rdx
    rcx = v9960;

    // 0x180ad2e41: sub rcx, rsi
    rcx = t131;

    // 0x180ad2e44: mov r8, rsi
    r8 = v9970;

    // 0x180ad2e51: add rsi, rcx
    rsi = t132;

    // 0x180ad2e58: add rax, r8
    rax = t133;

    // 0x180ad2e5b: sub rdx, r8
    rdx = t134;

    // 0x180ad2e5e: imul rsi, rbx
    rsi = v9988;

    // 0x180ad2e62: add rax, rsi
    rax = t135;

    // 0x180ad2e65: sub rdx, rsi
    rdx = t136;

    // 0x180ad2e72: add rcx, rdx
    rcx = t137;

    // 0x180ad2e79: add rcx, rax
    rcx = v10024;

    // 0x180ad2e91: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v3035;

    // 0x180ad2ead: mov r8, qword ptr [rbp - 0x98]
    r8 = v6956;

    // 0x180ad2eb4: sub r8, rdx
    r8 = v10101;

    // 0x180ad2ec1: add rsi, r8
    rsi = t138;

    // 0x180ad2ec4: add rdx, rcx
    rdx = v10085;

    // 0x180ad2ed4: imul rsi, r11
    rsi = t139;

    // 0x180ad2ed8: add rcx, rsi
    rcx = t140;

    // 0x180ad2f2a: add rcx, rdx
    rcx = v10206;

    // 0x180ad2f2d: imul rcx, r11
    rcx = t141;

    // 0x180ad2f31: sub rdx, rcx
    rdx = t142;

    // 0x180ad2f3e: add rsi, rdx
    rsi = t143;

    // 0x180ad2f41: imul rsi, qword ptr [rbp - 0x80]
    rsi = v10230;

    // 0x180ad2f46: sub rdx, rsi
    rdx = t144;

    // 0x180ad2f53: add rdi, rdx
    rdi = t145;

    // 0x180ad2f56: imul rdi, rbx
    rdi = v10252;

    // 0x180ad2f5a: sub rdx, rdi
    rdx = t146;

    // 0x180ad2f67: add r8, rdx
    r8 = t147;

    // 0x180ad2f6a: imul r8, r14
    r8 = v10274;

    // 0x180ad2f6e: sub rdx, r8
    rdx = t148;

    // 0x180ad2f7b: add r9, rdx
    r9 = t149;

    // 0x180ad2f82: add rax, r10
    rax = v10083;

    // 0x180ad2f85: add rax, rcx
    rax = t150;

    // 0x180ad2f88: add rax, rsi
    rax = t151;

    // 0x180ad2f8b: add rax, rdi
    rax = t152;

    // 0x180ad2f8e: add rax, r8
    rax = t153;

    // 0x180ad2f91: add rax, r9
    rax = v10340;

    // 0x180ad2f94: add rax, qword ptr [rbp - 0x40]
    rax = t154;

    // 0x180ad2fa2: add rcx, rax
    rcx = t155;

    // 0x180ad2fac: pop rbp
    rbp = v2057;

    // 0x1803912a5: mov rsp, r12
    rsp = v9153;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8586;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9077;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9416;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9476;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9674;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9754;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9836;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x1800117ed: mov rsi, r9
    rsi = v10428;

    // 0x1800117f0: mov rbx, r8
    rbx = v10406;

    // 0x1800117f3: mov rdi, rcx
    rdi = v10414;

    // 0x1800117f6: mov rax, qword ptr [rsp + 0x80]
    rax = v8161;

    // 0x18001181c: mov r15, rax
    r15 = v10564;

    // 0x18001181f: imul r15, r11
    r15 = t156;

    // 0x180011823: mov r8, r15
    r8 = v10574;

    // 0x180011826: shr r8, 0x20
    r8 = t157;

    // 0x18001182a: mov rcx, r15
    rcx = v10574;

    // 0x18001182d: shr rcx, 0x3c
    rcx = t158;

    // 0x180011831: shr r8, cl
    r8 = t159;

    // 0x180011848: xor r8, r15
    r8 = t160;

    // 0x18001184b: imul r8, r11
    r8 = t161;

    // 0x18001184f: xor r8, rax
    r8 = t162;

    // 0x180011852: shl rbx, 0x34
    rbx = t163;

    // 0x180011856: or rbx, rdx
    rbx = t164;

    // 0x180011863: imul rdx, r8
    rdx = t165;

    // 0x180011871: xor r11, rdx
    r11 = t166;

    // 0x18001187d: imul rcx, r8
    rcx = t167;

    // 0x180011881: xor rcx, r10
    rcx = t168;

    // 0x180011888: imul r8d, r14d
    r8 = t169;

    // 0x18001188c: xor r9d, r8d
    r9 = t170;

    // 0x18001188f: mov r8, rsi
    r8 = v10558;

    // 0x180011892: mov ecx, r9d
    rcx = t170;

    // 0x180011895: shl r8, cl
    r8 = t171;

    // 0x180011898: mov rcx, rbx
    rcx = v10632;

    // 0x18001189b: mov rdx, rdi
    rdx = v10562;

    // 0x180291f30: mov rax, rcx
    rax = v10720;

    // 0x180011976: pop rbx
    rbx = v10434;

    // 0x180011977: pop rdi
    rdi = v10400;

    // 0x180011978: pop rsi
    rsi = v10442;

    // 0x180011979: pop r12
    r12 = v10436;

    // 0x18001197b: pop r14
    r14 = v10426;

    // 0x18001197d: pop r15
    r15 = v10422;

    // 0x180390143: pop rax
    rax = v10736;

    // 0x18039025e: pop rbx
    rbx = v10777;

    // 0x18039025f: pop rax
    rax = v10860;

    // 0x1803901b4: pop rax
    rax = v10987;

    // 0x180923ccc: mov rax, qword ptr [r12]
    rax = v11414;

    // 0x1806b1de6: mov rbp, rsp
    rbp = v11540;

    // 0x1806b1df0: mov rax, qword ptr [r12]
    rax = v11447;

    // 0x1806b1dfb: mov rax, qword ptr [r12 + 0x38]
    rax = v10713;

    // 0x1806b1e04: mov rax, qword ptr [r12 + 0x50]
    rax = v10971;

    // 0x1806b1e10: mov r15, qword ptr [r12 + 0x178]
    r15 = v10456;

    // 0x1806b1e18: mov r14, qword ptr [r12 + 0x1ac]
    r14 = v11501;

    // 0x1806b1e58: mov rsi, rdx
    rsi = v11661;

    // 0x1806b1e66: sub rdx, r15
    rdx = t172;

    // 0x1806b1e6d: mov rcx, rdx
    rcx = v11678;

    // 0x1806b1e70: sub rcx, rax
    rcx = t173;

    // 0x1806b1e7d: add rdx, rcx
    rdx = t174;

    // 0x1806b1e80: mov rcx, qword ptr [r12 + 0x78]
    rcx = v10720;

    // 0x1806b1e8c: imul rdx, rsi
    rdx = v11709;

    // 0x1806b1e90: add rax, r15
    rax = t175;

    // 0x1806b1e93: add rax, rdx
    rax = t176;

    // 0x1806b1e96: mov rcx, qword ptr [r12 + 0x80]
    rcx = v10722;

    // 0x1806b1ea5: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v10789;

    // 0x1806b1eb1: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v11135;

    // 0x1806b1ebd: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v10752;

    // 0x1806b1ecc: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v10984;

    // 0x1806b1edb: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v10786;

    // 0x1806b1eea: mov rcx, qword ptr [r12 + 0x120]
    rcx = v10783;

    // 0x1806b1ef9: mov rcx, qword ptr [r12 + 0x170]
    rcx = v11148;

    // 0x1806b1f17: mov rcx, qword ptr [r12 + 0x19c]
    rcx = v11473;

    // 0x1806b1f26: mov rcx, qword ptr [r12 + 0x1a4]
    rcx = v11486;

    // 0x1806b1f3c: mov r9, qword ptr [rcx + rax]
    r9 = v5547;

    // 0x1806b1f4a: mov rdx, r9
    rdx = v11895;

    // 0x1806b1f4d: xor rdx, rax
    rdx = v11897;

    // 0x1806b1f54: mov rcx, rdx
    rcx = v11908;

    // 0x1806b1f5b: mov rsi, rdx
    rsi = v11908;

    // 0x1806b1f72: mov r8, r9
    r8 = v11895;

    // 0x1806b1f75: xor r8, rdi
    r8 = v11944;

    // 0x1806b1f7c: mov rcx, r8
    rcx = v11955;

    // 0x1806b1f83: mov rdx, r8
    rdx = v11955;

    // 0x1806b1fa5: mov rdi, r9
    rdi = v11895;

    // 0x1806b1fa8: xor rdi, rax
    rdi = v12006;

    // 0x1806b1faf: mov rcx, rdi
    rcx = v12017;

    // 0x1806b1fb6: mov r8, rdi
    r8 = v12017;

    // 0x1806b1ff1: mov rdi, r9
    rdi = v11895;

    // 0x1806b1ff4: xor rdi, rsi
    rdi = v12089;

    // 0x1806b1ffb: mov rcx, rdi
    rcx = v12100;

    // 0x1806b2002: mov r8, rdi
    r8 = v12100;

    // 0x1806b203b: sub rdx, r15
    rdx = t177;

    // 0x1806b2064: mov rax, r9
    rax = v11895;

    // 0x1806b2067: mov rdx, r9
    rdx = v11895;

    // 0x1806b206e: mov r8, rdx
    r8 = v12242;

    // 0x1806b2084: mov r11, r9
    r11 = v12262;

    // 0x1806b209d: mov rdx, rax
    rdx = v12238;

    // 0x1806b20ad: mov r9, rdx
    r9 = v12318;

    // 0x1806b20dd: setne r13b
    r13 = t178;

    // 0x1806b20fa: mov rdx, r9
    rdx = v12345;

    // 0x1806b2128: mov r14, qword ptr [rbp - 0x20]
    r14 = v12178;

    // 0x1806b212c: lea rax, [rsi + r14]
    rax = t179;

    // 0x1806b2130: imul rax, rdx
    rax = v12602;

    // 0x1806b2134: add rsi, qword ptr [rbp - 0x18]
    rsi = t180;

    // 0x1806b2138: sub rsi, rax
    rsi = t181;

    // 0x1806b213b: add rcx, r15
    rcx = t182;

    // 0x1806b213e: add rcx, rax
    rcx = t183;

    // 0x1806b2141: imul rsi, qword ptr [rbp - 0x10]
    rsi = v12616;

    // 0x1806b2146: add rcx, rsi
    rcx = t184;

    // 0x1806b2153: mov rax, qword ptr [rax + rcx]
    rax = v5547;

    // 0x1806b216b: mov r12, rax
    r12 = v12654;

    // 0x1806b216e: mov r9, rax
    r9 = v12654;

    // 0x1806b21a3: mov rcx, r9
    rcx = v12678;

    // 0x1806b21d4: mov r9, qword ptr [rbp - 0x38]
    r9 = v12318;

    // 0x1806b21d8: mov r13, r9
    r13 = v12831;

    // 0x1806b21db: xor r13, rdx
    r13 = v12829;

    // 0x1806b21e2: mov rcx, r13
    rcx = v12842;

    // 0x1806b21e9: mov r12, r13
    r12 = v12842;

    // 0x1806b2207: mov rdx, r9
    rdx = v12831;

    // 0x1806b220a: xor rdx, rax
    rdx = v12889;

    // 0x1806b2211: mov rcx, rdx
    rcx = v12900;

    // 0x1806b2218: mov r13, rdx
    r13 = v12900;

    // 0x1806b2243: mov r15, r9
    r15 = v12831;

    // 0x1806b2246: xor r15, rax
    r15 = v12956;

    // 0x1806b224d: mov rcx, r15
    rcx = v12967;

    // 0x1806b2254: mov r13, r15
    r13 = v12967;

    // 0x1806b2272: mov rax, r9
    rax = v12831;

    // 0x1806b2275: xor rax, r8
    rax = v13014;

    // 0x1806b227c: mov rcx, rax
    rcx = v13025;

    // 0x1806b2283: mov r15, rax
    r15 = v13025;

    // 0x1806b230b: mov rdx, qword ptr [rbp - 0x98]
    rdx = v12262;

    // 0x1806b2324: mov rax, qword ptr [rbp - 0x90]
    rax = v12242;

    // 0x1806b234e: mov r13, qword ptr [rbp - 0x58]
    r13 = v12587;

    // 0x1806b235a: imul rax, r8
    rax = v13099;

    // 0x1806b2368: mov rcx, r8
    rcx = v13389;

    // 0x1806b236e: mov r15, qword ptr [rbp - 0x10]
    r15 = v11661;

    // 0x1806b2372: imul rcx, r15
    rcx = v13393;

    // 0x1806b2383: mov rdi, qword ptr [rbp - 0x60]
    rdi = v11603;

    // 0x1806b239b: mov r10, qword ptr [rbp - 0x88]
    r10 = v11601;

    // 0x1806b23a2: mov rsi, r10
    rsi = v13437;

    // 0x1806b23a5: sub rsi, rax
    rsi = t185;

    // 0x1806b23a8: add rsi, rdx
    rsi = t186;

    // 0x1806b23ab: sub rsi, rcx
    rsi = t187;

    // 0x1806b23b8: add rdx, rsi
    rdx = t188;

    // 0x1806b23be: imul rdx, r12
    rdx = v13467;

    // 0x1806b23e4: mov r9, r14
    r9 = v12600;

    // 0x1806b23e7: add r9, rax
    r9 = t189;

    // 0x1806b23ea: imul r9, r13
    r9 = v13521;

    // 0x1806b23ee: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11678;

    // 0x1806b23f2: add rcx, rax
    rcx = t190;

    // 0x1806b23f5: sub rcx, r9
    rcx = t191;

    // 0x1806b23f8: mov r11, r9
    r11 = v13529;

    // 0x1806b23fb: mov r9, rcx
    r9 = v13543;

    // 0x1806b23fe: mov rcx, r10
    rcx = v13437;

    // 0x1806b2401: sub rax, r10
    rax = t192;

    // 0x1806b2404: add rax, rsi
    rax = v13557;

    // 0x1806b2407: sub rax, r11
    rax = t193;

    // 0x1806b240a: add rdx, r10
    rdx = t194;

    // 0x1806b240d: add rdx, r11
    rdx = t195;

    // 0x1806b2410: imul r9, r15
    r9 = v13553;

    // 0x1806b2414: sub rax, r9
    rax = t196;

    // 0x1806b2417: add rdx, r9
    rdx = t197;

    // 0x1806b241a: imul rax, r12
    rax = v13601;

    // 0x1806b241e: add rdx, rax
    rdx = t198;

    // 0x1806b2435: sub rcx, r8
    rcx = t199;

    // 0x1806b2438: add rcx, rax
    rcx = t200;

    // 0x1806b2445: add rax, rcx
    rax = t201;

    // 0x1806b2448: mov r10, rax
    r10 = v13667;

    // 0x1806b2458: mov r11, rdi
    r11 = v13416;

    // 0x1806b245b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11776;

    // 0x1806b2472: mov rbx, rax
    rbx = v13708;

    // 0x1806b247f: mov r9, qword ptr [rbp - 0x80]
    r9 = v11880;

    // 0x1806b2483: mov rax, r9
    rax = v13720;

    // 0x1806b248d: mov rcx, rax
    rcx = v13731;

    // 0x1806b2494: mov rdx, rax
    rdx = v13731;

    // 0x1806b24ab: mov r8, r9
    r8 = v13720;

    // 0x1806b24b5: mov rcx, r8
    rcx = v13778;

    // 0x1806b24bc: mov rax, r8
    rax = v13778;

    // 0x1806b24de: mov rdi, r9
    rdi = v13720;

    // 0x1806b24e8: mov rcx, rdi
    rcx = v13840;

    // 0x1806b24ef: mov r8, rdi
    r8 = v13840;

    // 0x1806b2524: imul r10, r12
    r10 = v13675;

    // 0x1806b252f: imul rbx, r12
    rbx = v13716;

    // 0x1806b2544: mov rdi, r13
    rdi = v13364;

    // 0x1806b2547: mov r12, r13
    r12 = v13364;

    // 0x1806b254a: imul r12, rsi
    r12 = v13946;

    // 0x1806b2568: imul r13, rdi
    r13 = v13969;

    // 0x1806b2581: imul rdi, rsi
    rdi = v13977;

    // 0x1806b2585: mov rbx, rdi
    rbx = v13998;

    // 0x1806b259f: mov rdi, r9
    rdi = v13720;

    // 0x1806b25a9: mov rcx, rdi
    rcx = v14035;

    // 0x1806b25b0: mov r8, rdi
    r8 = v14035;

    // 0x1806b25e2: mov r14, rsi
    r14 = v14105;

    // 0x1806b25f3: mov rsi, r9
    rsi = v13720;

    // 0x1806b25fd: mov rcx, rsi
    rcx = v14136;

    // 0x1806b2604: mov rdi, rsi
    rdi = v14136;

    // 0x1806b2618: mov r11, rdi
    r11 = v14176;

    // 0x1806b262c: mov rsi, r9
    rsi = v13720;

    // 0x1806b2636: mov rcx, rsi
    rcx = v14207;

    // 0x1806b263d: mov rax, rsi
    rax = v14207;

    // 0x1806b2654: mov r8, r9
    r8 = v13720;

    // 0x1806b265e: mov rcx, r8
    rcx = v14254;

    // 0x1806b2665: mov rsi, r8
    rsi = v14254;

    // 0x1806b266c: shr rsi, cl
    rsi = v14269;

    // 0x1806b2687: mov rdi, r9
    rdi = v13720;

    // 0x1806b2691: mov rcx, rdi
    rcx = v14316;

    // 0x1806b2698: mov r8, rdi
    r8 = v14316;

    // 0x1806b269f: shr r8, cl
    r8 = v14331;

    // 0x1806b26f0: mov rdi, r9
    rdi = v13720;

    // 0x1806b26fa: mov rcx, rdi
    rcx = v14438;

    // 0x1806b2701: mov r8, rdi
    r8 = v14438;

    // 0x1806b2730: mov r11, rsi
    r11 = v14501;

    // 0x1806b2741: mov rsi, r9
    rsi = v13720;

    // 0x1806b274b: mov rcx, rsi
    rcx = v14532;

    // 0x1806b2752: mov r8, rsi
    r8 = v14532;

    // 0x1806b276d: sub r13, rbx
    r13 = v14381;

    // 0x1806b2784: mov rax, r13
    rax = v14590;

    // 0x1806b2787: sub rax, r9
    rax = v14620;

    // 0x1806b27a1: mov r10, qword ptr [rbp - 0x40]
    r10 = v11763;

    // 0x1806b27a5: mov rsi, r10
    rsi = v14642;

    // 0x1806b27a8: xor rsi, r11
    rsi = t202;

    // 0x1806b27ab: imul rsi, r11
    rsi = t203;

    // 0x1806b27af: mov rcx, rsi
    rcx = v14653;

    // 0x1806b27b2: shr rcx, 0x3c
    rcx = t204;

    // 0x1806b27b6: mov rdx, rsi
    rdx = v14653;

    // 0x1806b27b9: shr rdx, 0x20
    rdx = t205;

    // 0x1806b27bd: shr rdx, cl
    rdx = t206;

    // 0x1806b27ca: mov rax, r10
    rax = v14642;

    // 0x1806b27cd: xor rax, r14
    rax = t207;

    // 0x1806b27d0: imul rax, r14
    rax = t208;

    // 0x1806b27d4: mov rcx, rax
    rcx = v14693;

    // 0x1806b27d7: shr rcx, 0x3c
    rcx = t209;

    // 0x1806b27db: mov r15, rax
    r15 = v14693;

    // 0x1806b27de: shr r15, 0x20
    r15 = t210;

    // 0x1806b27e2: shr r15, cl
    r15 = t211;

    // 0x1806b27e5: xor rdx, rsi
    rdx = t212;

    // 0x1806b27e8: imul rdx, r11
    rdx = t213;

    // 0x1806b27ec: xor r15, rax
    r15 = t214;

    // 0x1806b27ef: imul r15, r14
    r15 = t215;

    // 0x1806b27f3: xor r15, rdx
    r15 = t216;

    // 0x1806b2800: xor rsi, r15
    rsi = t217;

    // 0x1806b280d: mov r11, r10
    r11 = v14642;

    // 0x1806b2810: xor r11, rax
    r11 = t218;

    // 0x1806b2813: imul r11, rax
    r11 = t219;

    // 0x1806b2817: mov rcx, r11
    rcx = v14771;

    // 0x1806b281a: shr rcx, 0x3c
    rcx = t220;

    // 0x1806b281e: mov r14, r11
    r14 = v14771;

    // 0x1806b2821: shr r14, 0x20
    r14 = t221;

    // 0x1806b2825: shr r14, cl
    r14 = t222;

    // 0x1806b2828: xor r14, r11
    r14 = t223;

    // 0x1806b282b: imul r14, rax
    r14 = t224;

    // 0x1806b282f: xor r14, rdx
    r14 = t225;

    // 0x1806b283c: xor rax, r14
    rax = t226;

    // 0x1806b2849: mov r14, r10
    r14 = v14642;

    // 0x1806b284c: xor r14, r11
    r14 = t227;

    // 0x1806b284f: imul r14, r11
    r14 = t228;

    // 0x1806b2853: mov rcx, r14
    rcx = v14838;

    // 0x1806b2856: shr rcx, 0x3c
    rcx = t229;

    // 0x1806b285a: mov r15, r14
    r15 = v14838;

    // 0x1806b285d: shr r15, 0x20
    r15 = t230;

    // 0x1806b2861: shr r15, cl
    r15 = t231;

    // 0x1806b2864: or rax, rsi
    rax = t232;

    // 0x1806b2867: xor r15, r14
    r15 = t233;

    // 0x1806b286a: imul r15, r11
    r15 = t234;

    // 0x1806b286e: xor r15, rdx
    r15 = t235;

    // 0x1806b287b: xor rcx, r15
    rcx = t236;

    // 0x1806b287e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v13426;

    // 0x1806b288f: imul r8, rsi
    r8 = v14632;

    // 0x1806b2893: mov r15, rsi
    r15 = v14912;

    // 0x1806b289f: or rcx, rax
    rcx = t237;

    // 0x1806b28a2: sete sil
    rsi = t238;

    // 0x1806b28a6: mov r14, rsi
    r14 = v14945;

    // 0x1806b28b3: xor r10, rax
    r10 = t239;

    // 0x1806b28b6: imul r10, rax
    r10 = t240;

    // 0x1806b28ba: mov rcx, r10
    rcx = v14958;

    // 0x1806b28bd: shr rcx, 0x3c
    rcx = t241;

    // 0x1806b28c1: mov rsi, r10
    rsi = v14958;

    // 0x1806b28c4: shr rsi, 0x20
    rsi = t242;

    // 0x1806b28c8: shr rsi, cl
    rsi = t243;

    // 0x1806b28cb: and r14d, edi
    r14 = t244;

    // 0x1806b28ce: xor rsi, r10
    rsi = t245;

    // 0x1806b28d1: imul rsi, rax
    rsi = t246;

    // 0x1806b28d5: xor rsi, rdx
    rsi = t247;

    // 0x1806b28d8: add rsi, r13
    rsi = t248;

    // 0x1806b28db: sub rsi, r9
    rsi = v15013;

    // 0x1806b28de: sub rsi, r8
    rsi = t249;

    // 0x1806b28eb: add rax, rsi
    rax = t250;

    // 0x1806b28fc: add r12, rbx
    r12 = v15055;

    // 0x1806b28ff: add r12, r9
    r12 = v15063;

    // 0x1806b2912: imul rax, r14
    rax = t251;

    // 0x1806b291a: add rcx, rax
    rcx = t252;

    // 0x1806b2926: mov rdx, qword ptr [rbp - 0x70]
    rdx = v13487;

    // 0x1806b2941: mov r9, rdx
    r9 = v15133;

    // 0x1806b295f: mov r8, rdi
    r8 = v15226;

    // 0x1806b2966: or rax, r8
    rax = v15236;

    // 0x1806b296c: mov r12, r9
    r12 = v15179;

    // 0x1806b29a8: or rax, rdx
    rax = v15324;

    // 0x1806b29ab: mov rsi, qword ptr [rbp - 0x78]
    rsi = v12654;

    // 0x1806b29d9: mov r8, rdi
    r8 = v15434;

    // 0x1806b29e0: or rdx, r8
    rdx = v15444;

    // 0x1806b29e3: mov r8, qword ptr [rbp - 0x48]
    r8 = v12691;

    // 0x1806b29f0: mov r10, r8
    r10 = v15460;

    // 0x1806b2a23: mov r10, qword ptr [rbp - 0x38]
    r10 = v12318;

    // 0x1806b2a27: mov r9, r10
    r9 = v15548;

    // 0x1806b2a2a: xor r9, rdi
    r9 = v15546;

    // 0x1806b2a31: mov rcx, r9
    rcx = v15559;

    // 0x1806b2a38: mov r8, r9
    r8 = v15559;

    // 0x1806b2a42: or rdx, rsi
    rdx = v15532;

    // 0x1806b2a56: mov r9, r10
    r9 = v15548;

    // 0x1806b2a59: mov r11, r10
    r11 = v15548;

    // 0x1806b2a5c: xor r9, rdi
    r9 = v15606;

    // 0x1806b2a63: mov rcx, r9
    rcx = v15619;

    // 0x1806b2a6a: mov rsi, r9
    rsi = v15619;

    // 0x1806b2a95: xor r10, r9
    r10 = v15675;

    // 0x1806b2a9c: mov rcx, r10
    rcx = v15684;

    // 0x1806b2aa3: mov r8, r10
    r8 = v15684;

    // 0x1806b2ac1: mov r10, r11
    r10 = v15610;

    // 0x1806b2ac4: xor r10, r9
    r10 = v15731;

    // 0x1806b2acb: mov rcx, r10
    rcx = v15742;

    // 0x1806b2ad2: mov r11, r10
    r11 = v15742;

    // 0x1806b2b03: sub rdx, rax
    rdx = v15588;

    // 0x1806b2b13: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v13621;

    // 0x1806b2b35: add rdx, rax
    rdx = v15340;

    // 0x1806b2b42: mov r9, qword ptr [rbp - 0x50]
    r9 = v11575;

    // 0x1806b2b46: imul rax, r9
    rax = t253;

    // 0x1806b2b4a: sub rax, rdx
    rax = v15875;

    // 0x1806b2b4d: mov rdi, qword ptr [rbp - 0x58]
    rdi = v12587;

    // 0x1806b2b51: imul rax, rdi
    rax = v15879;

    // 0x1806b2b55: sub r9, rdx
    r9 = v15873;

    // 0x1806b2b58: mov rcx, r12
    rcx = v15252;

    // 0x1806b2b5b: sub rcx, rdx
    rcx = v15901;

    // 0x1806b2b5e: lea rsi, [rdx + rax]
    rsi = v15889;

    // 0x1806b2b62: sub r9, rax
    r9 = t254;

    // 0x1806b2b65: sub rcx, rax
    rcx = t255;

    // 0x1806b2b68: mov r8, qword ptr [rbp - 0x28]
    r8 = v14105;

    // 0x1806b2b6c: or r8, qword ptr [rbp - 0x18]
    r8 = v13985;

    // 0x1806b2b74: or r8, qword ptr [rbp - 0x20]
    r8 = v15931;

    // 0x1806b2b78: mov rax, r9
    rax = v15913;

    // 0x1806b2b7b: imul rax, r8
    rax = v15956;

    // 0x1806b2b7f: add rsi, rax
    rsi = t256;

    // 0x1806b2b82: sub rcx, rax
    rcx = t257;

    // 0x1806b2b85: mov r11, r14
    r11 = v14988;

    // 0x1806b2b88: or r11, r15
    r11 = t258;

    // 0x1806b2b8b: imul rcx, r11
    rcx = t259;

    // 0x1806b2b8f: add rcx, rsi
    rcx = t260;

    // 0x1806b2bc6: mov r9, r13
    r9 = v15833;

    // 0x1806b2bd8: mov rsi, r13
    rsi = v15833;

    // 0x1806b2c0d: mov rbx, r13
    rbx = v15833;

    // 0x1806b2c14: mov r15, r13
    r15 = v15833;

    // 0x1806b2c64: mov r9, qword ptr [rbp - 0x110]
    r9 = v11717;

    // 0x1806b2c6b: sub r9, rax
    r9 = t261;

    // 0x1806b2c71: imul r9, r8
    r9 = v16346;

    // 0x1806b2c75: mov rsi, qword ptr [rbp - 0x108]
    rsi = v11815;

    // 0x1806b2c7f: add rax, r9
    rax = t262;

    // 0x1806b2c82: sub rsi, r9
    rsi = t263;

    // 0x1806b2c85: imul rsi, r11
    rsi = t264;

    // 0x1806b2c89: add rsi, rax
    rsi = t265;

    // 0x1806b2c8c: mov r10, rsi
    r10 = v16395;

    // 0x1806b2c8f: mov rax, qword ptr [rbp - 0x38]
    rax = v12318;

    // 0x1806b2ca2: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v13916;

    // 0x1806b2cad: mov rbx, qword ptr [rbp - 0x98]
    rbx = v12262;

    // 0x1806b2cb7: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v13931;

    // 0x1806b2cc8: or rax, rbx
    rax = v16415;

    // 0x1806b2cce: mov r12, qword ptr [rbp - 0x100]
    r12 = v11410;

    // 0x1806b2cd5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v15112;

    // 0x1806b2ce7: mov rcx, qword ptr [rbp - 0x90]
    rcx = v12242;

    // 0x1806b2cfb: or rax, rcx
    rax = v16540;

    // 0x1806b2cfe: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v13238;

    // 0x1806b2d09: mov r15, qword ptr [rbp - 0xf8]
    r15 = v13210;

    // 0x1806b2d10: or r15, rcx
    r15 = v16563;

    // 0x1806b2d1e: or r15, rcx
    r15 = v16572;

    // 0x1806b2d21: mov r14, rax
    r14 = v16547;

    // 0x1806b2d2a: mov rdi, qword ptr [rbp - 0x48]
    rdi = v15841;

    // 0x1806b2d2e: imul r15, rdi
    r15 = v16605;

    // 0x1806b2d32: mov r9, r14
    r9 = v16597;

    // 0x1806b2d38: mov rcx, qword ptr [rbp - 0x118]
    rcx = v11750;

    // 0x1806b2d3f: add rcx, r9
    rcx = t266;

    // 0x1806b2d42: add r9, qword ptr [rbp - 0x120]
    r9 = t267;

    // 0x1806b2d4c: imul rcx, r8
    rcx = v16631;

    // 0x1806b2d50: add r15, rcx
    r15 = t268;

    // 0x1806b2d53: sub r9, rcx
    r9 = t269;

    // 0x1806b2d60: mov rcx, qword ptr [rbp - 0x60]
    rcx = v11603;

    // 0x1806b2d74: imul r9, r11
    r9 = t270;

    // 0x1806b2d7e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v13487;

    // 0x1806b2d85: mov rsi, qword ptr [rbp - 0x78]
    rsi = v12654;

    // 0x1806b2d8c: add r9, r15
    r9 = t271;

    // 0x1806b2d97: sub rsi, rdx
    rsi = v16725;

    // 0x1806b2d9a: mov r15, rdi
    r15 = v16613;

    // 0x1806b2da1: add rsi, rdx
    rsi = v16716;

    // 0x1806b2da4: mov rcx, qword ptr [rbp - 0x128]
    rcx = v11789;

    // 0x1806b2dab: sub rcx, rsi
    rcx = v16773;

    // 0x1806b2dae: imul rcx, r8
    rcx = v16775;

    // 0x1806b2db2: sub r10, rsi
    r10 = v16679;

    // 0x1806b2db5: add rsi, rcx
    rsi = v16783;

    // 0x1806b2dc8: imul rcx, r11
    rcx = t272;

    // 0x1806b2dcc: add rcx, rsi
    rcx = t273;

    // 0x1806b2dd7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v16010;

    // 0x1806b2dde: mov rcx, qword ptr [rbp - 0x150]
    rcx = v11631;

    // 0x1806b2de5: or rcx, rdx
    rcx = v16846;

    // 0x1806b2de8: mov r9, qword ptr [rbp - 0x130]
    r9 = v11854;

    // 0x1806b2def: mov rsi, qword ptr [rbp - 0x138]
    rsi = v11828;

    // 0x1806b2df6: sub rsi, r9
    rsi = t274;

    // 0x1806b2df9: mov rdx, qword ptr [rbp - 0x20]
    rdx = v14501;

    // 0x1806b2dfd: or rcx, rdx
    rcx = v16874;

    // 0x1806b2e00: or rcx, r11
    rcx = v15980;

    // 0x1806b2e03: mov rdi, qword ptr [rbp - 0x28]
    rdi = v14105;

    // 0x1806b2e07: or rcx, rdi
    rcx = v16883;

    // 0x1806b2e0a: imul rcx, rsi
    rcx = t275;

    // 0x1806b2e0e: add rcx, r9
    rcx = t276;

    // 0x1806b2e19: mov rcx, qword ptr [rbp - 0x38]
    rcx = v12318;

    // 0x1806b2e20: imul rcx, r15
    rcx = v16924;

    // 0x1806b2e2a: mov r15, qword ptr [rbp - 0x58]
    r15 = v12587;

    // 0x1806b2e2e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v15931;

    // 0x1806b2e35: mov rsi, qword ptr [rbp - 0x140]
    rsi = v11841;

    // 0x1806b2e3c: add rsi, r14
    rsi = v16963;

    // 0x1806b2e3f: imul rsi, rcx
    rsi = v16965;

    // 0x1806b2e43: mov r8, qword ptr [rbp - 0x148]
    r8 = v11867;

    // 0x1806b2e4a: lea rcx, [r14 + r8]
    rcx = v16977;

    // 0x1806b2e4e: add r14, r13
    r14 = v15833;

    // 0x1806b2e51: add rax, rsi
    rax = v16973;

    // 0x1806b2e54: sub rcx, rsi
    rcx = t277;

    // 0x1806b2e57: sub r14, rsi
    r14 = t278;

    // 0x1806b2e5e: mov r13, rdx
    r13 = v16874;

    // 0x1806b2e61: add rax, rcx
    rax = v16989;

    // 0x1806b2e64: sub r14, rcx
    r14 = v17005;

    // 0x1806b2e67: imul r14, r11
    r14 = t279;

    // 0x1806b2e6b: add r14, rax
    r14 = t280;

    // 0x1806b2e76: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v11562;

    // 0x1806b2e7d: mov rax, qword ptr [rbp - 0x88]
    rax = v11601;

    // 0x1806b2e84: sub rax, rsi
    rax = t281;

    // 0x1806b2e87: add rax, rbx
    rax = t282;

    // 0x1806b2e94: add rcx, rax
    rcx = t283;

    // 0x1806b2e97: mov rax, r8
    rax = v16977;

    // 0x1806b2eae: mov rax, rsi
    rax = v17058;

    // 0x1806b2eb1: mov r9, rsi
    r9 = v17058;

    // 0x1806b2eb7: mov r10, qword ptr [rbp - 0x18]
    r10 = v13985;

    // 0x1806b2ebb: imul rcx, r10
    rcx = v17080;

    // 0x1806b2ebf: mov rsi, rax
    rsi = v17119;

    // 0x1806b2ec2: sub rsi, rcx
    rsi = t284;

    // 0x1806b2ec5: add rdx, rsi
    rdx = t285;

    // 0x1806b2ec8: mov r11, rdi
    r11 = v16890;

    // 0x1806b2ecf: sub rsi, rdx
    rsi = v17135;

    // 0x1806b2edc: add rdi, rsi
    rdi = t286;

    // 0x1806b2edf: add rcx, r9
    rcx = t287;

    // 0x1806b2ee2: add rcx, rdx
    rcx = v17175;

    // 0x1806b2eef: add rdx, rcx
    rdx = t288;

    // 0x1806b2ef6: add rdx, rdi
    rdx = v17193;

    // 0x1806b2f01: mov rdx, r8
    rdx = v16977;

    // 0x1806b2f08: mov rdi, qword ptr [rbp - 0x80]
    rdi = v11880;

    // 0x1806b2f0c: mov rcx, rdi
    rcx = v17233;

    // 0x1806b2f16: mov r8, qword ptr [rbp - 0x158]
    r8 = v11588;

    // 0x1806b2f34: sub rax, rdx
    rax = v17254;

    // 0x1806b2f44: add rdx, r9
    rdx = v17117;

    // 0x1806b2f5b: add rax, rcx
    rax = v17320;

    // 0x1806b2f66: mov rcx, rdi
    rcx = v17233;

    // 0x1806b2f8b: add rcx, rax
    rcx = v17362;

    // 0x1806b2f96: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v14176;

    // 0x1806b2f9d: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v14572;

    // 0x1806b2fb7: mov rdx, rcx
    rdx = v17424;

    // 0x1806b2fcb: add rcx, rax
    rcx = v17436;

    // 0x1806b2ff2: imul r9, r15
    r9 = v17479;

    // 0x1806b2ff6: imul rdi, r15
    rdi = v17471;

    // 0x1806b3007: imul rax, r10
    rax = v17491;

    // 0x1806b301f: sub rdi, rcx
    rdi = v17503;

    // 0x1806b3033: sub rdi, rdx
    rdi = v17525;

    // 0x1806b3043: imul rsi, qword ptr [rbp - 0xc0]
    rsi = v17557;

    // 0x1806b304e: mov r10, rdi
    r10 = v17569;

    // 0x1806b305e: imul rdi, qword ptr [rbp - 0x40]
    rdi = t289;

    // 0x1806b3069: add r9, rcx
    r9 = v17601;

    // 0x1806b306c: add r9, rdx
    r9 = v17609;

    // 0x1806b306f: mov rax, r9
    rax = v17617;

    // 0x1806b3075: add rax, rdi
    rax = t290;

    // 0x1806b3078: add rax, qword ptr [rbp - 0x10]
    rax = t291;

    // 0x1806b307c: mov rcx, rax
    rcx = v17643;

    // 0x1806b3089: add rax, rcx
    rax = t292;

    // 0x1806b3093: pop rbp
    rbp = v10456;

    // 0x1803c68ca: mov rsp, r12
    rsp = v16484;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v10780;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v15991;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v16403;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v16732;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v10647;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10792;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10789;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v16825;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10984;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10786;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v16903;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v10446;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v17039;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10456;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v10738;

    // 0x1803c68da: call qword ptr [rax + 0x178]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t293;
    *(uint8_t*)0x7fff001fee4e = t294;
    *(uint8_t*)0x7fff001fee4d = t295;
    *(uint8_t*)0x7fff001fee4c = t296;
    *(uint8_t*)0x7fff001fee4b = t297;
    *(uint8_t*)0x7fff001fee4a = t298;
    *(uint8_t*)0x7fff001fee49 = t299;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t300;
    *(uint8_t*)0x7fff001fee7e = t301;
    *(uint8_t*)0x7fff001fee7d = t302;
    *(uint8_t*)0x7fff001fee7c = t303;
    *(uint8_t*)0x7fff001fee7b = t304;
    *(uint8_t*)0x7fff001fee7a = t305;
    *(uint8_t*)0x7fff001fee79 = t306;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t307;
    *(uint8_t*)0x7fff001fee26 = t308;
    *(uint8_t*)0x7fff001fee25 = t309;
    *(uint8_t*)0x7fff001fee24 = t310;
    *(uint8_t*)0x7fff001fee23 = t311;
    *(uint8_t*)0x7fff001fee22 = t312;
    *(uint8_t*)0x7fff001fee21 = t313;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t314;
    *(uint8_t*)0x7fff001feebe = t315;
    *(uint8_t*)0x7fff001feebd = t316;
    *(uint8_t*)0x7fff001feebc = t317;
    *(uint8_t*)0x7fff001feebb = t318;
    *(uint8_t*)0x7fff001feeba = t319;
    *(uint8_t*)0x7fff001feeb9 = t320;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t321;
    *(uint8_t*)0x7fff001feec6 = t322;
    *(uint8_t*)0x7fff001feec5 = t323;
    *(uint8_t*)0x7fff001feec4 = t324;
    *(uint8_t*)0x7fff001feec3 = t325;
    *(uint8_t*)0x7fff001feec2 = t326;
    *(uint8_t*)0x7fff001feec1 = t327;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t328;
    *(uint8_t*)0x7fff001feee6 = t329;
    *(uint8_t*)0x7fff001feee5 = t330;
    *(uint8_t*)0x7fff001feee4 = t331;
    *(uint8_t*)0x7fff001feee3 = t332;
    *(uint8_t*)0x7fff001feee2 = t333;
    *(uint8_t*)0x7fff001feee1 = t334;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t335;
    *(uint8_t*)0x7fff001feefe = t336;
    *(uint8_t*)0x7fff001feefd = t337;
    *(uint8_t*)0x7fff001feefc = t338;
    *(uint8_t*)0x7fff001feefb = t339;
    *(uint8_t*)0x7fff001feefa = t340;
    *(uint8_t*)0x7fff001feef9 = t341;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t342;
    *(uint8_t*)0x7fff001fef0e = t343;
    *(uint8_t*)0x7fff001fef0d = t344;
    *(uint8_t*)0x7fff001fef0c = t345;
    *(uint8_t*)0x7fff001fef0b = t346;
    *(uint8_t*)0x7fff001fef0a = t347;
    *(uint8_t*)0x7fff001fef09 = t348;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t349;
    *(uint8_t*)0x7fff001fef36 = t350;
    *(uint8_t*)0x7fff001fef35 = t351;
    *(uint8_t*)0x7fff001fef34 = t352;
    *(uint8_t*)0x7fff001fef33 = t353;
    *(uint8_t*)0x7fff001fef32 = t354;
    *(uint8_t*)0x7fff001fef31 = t355;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t356;
    *(uint8_t*)0x7fff001fef66 = t357;
    *(uint8_t*)0x7fff001fef65 = t358;
    *(uint8_t*)0x7fff001fef64 = t359;
    *(uint8_t*)0x7fff001fef63 = t360;
    *(uint8_t*)0x7fff001fef62 = t361;
    *(uint8_t*)0x7fff001fef61 = t362;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t363;
    *(uint8_t*)0x7fff001fef7e = t364;
    *(uint8_t*)0x7fff001fef7d = t365;
    *(uint8_t*)0x7fff001fef7c = t366;
    *(uint8_t*)0x7fff001fef7b = t367;
    *(uint8_t*)0x7fff001fef7a = t368;
    *(uint8_t*)0x7fff001fef79 = t369;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t370;
    *(uint8_t*)0x7fff001fefbe = t371;
    *(uint8_t*)0x7fff001fefbd = t372;
    *(uint8_t*)0x7fff001fefbc = t373;
    *(uint8_t*)0x7fff001fefbb = t374;
    *(uint8_t*)0x7fff001fefba = t375;
    *(uint8_t*)0x7fff001fefb9 = t376;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x18039fc36: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18177b711: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18177b71f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18177b734: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180ad197e: push rbp
    *(uint8_t*)0x7fff001fee37 = t370;
    *(uint8_t*)0x7fff001fee36 = t371;
    *(uint8_t*)0x7fff001fee35 = t372;
    *(uint8_t*)0x7fff001fee34 = t373;
    *(uint8_t*)0x7fff001fee33 = t374;
    *(uint8_t*)0x7fff001fee32 = t375;
    *(uint8_t*)0x7fff001fee31 = t376;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ad198d: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v2805;

    // 0x180ad19bb: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t377;
    *(uint8_t*)0x7fff001fedfe = t378;
    *(uint8_t*)0x7fff001fedfd = t379;
    *(uint8_t*)0x7fff001fedfc = t380;
    *(uint8_t*)0x7fff001fedfb = t381;
    *(uint8_t*)0x7fff001fedfa = t382;
    *(uint8_t*)0x7fff001fedf9 = t383;
    *(uint64_t*)0x7fff001fedf8 = v2833;

    // 0x180ad19dc: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xc13a82e5055871b;

    // 0x180ad19ef: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xc13a82e5055871c;

    // 0x180ad19f6: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2903;

    // 0x180ad1a06: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x8fad8de6fbd7a3c6;

    // 0x180ad1a0c: mov dword ptr [rbp - 0x48], ebx
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x180ad1a14: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t384;
    *(uint8_t*)0x7fff001fed26 = t385;
    *(uint8_t*)0x7fff001fed25 = t386;
    *(uint8_t*)0x7fff001fed24 = t387;
    *(uint8_t*)0x7fff001fed23 = t388;
    *(uint8_t*)0x7fff001fed22 = t389;
    *(uint8_t*)0x7fff001fed21 = t390;
    *(uint64_t*)0x7fff001fed20 = v2942;

    // 0x180ad1a25: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x8fad8de6fbd7a3c5;

    // 0x180ad1a34: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2978;

    // 0x180ad1a42: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v2673;

    // 0x180ad1a4e: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t391;
    *(uint8_t*)0x7fff001fecc6 = t392;
    *(uint8_t*)0x7fff001fecc5 = t393;
    *(uint8_t*)0x7fff001fecc4 = t394;
    *(uint8_t*)0x7fff001fecc3 = t395;
    *(uint8_t*)0x7fff001fecc2 = t396;
    *(uint8_t*)0x7fff001fecc1 = t397;
    *(uint64_t*)0x7fff001fecc0 = v3022;

    // 0x180ad1a5a: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x7f;
    *(uint8_t*)0x7fff001fec92 = 0xff;
    *(uint8_t*)0x7fff001fec91 = 0xb6;
    *(uint64_t*)0x7fff001fec90 = v3035;

    // 0x180ad1a66: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t398;
    *(uint8_t*)0x7fff001fecb6 = t399;
    *(uint8_t*)0x7fff001fecb5 = t400;
    *(uint8_t*)0x7fff001fecb4 = t401;
    *(uint8_t*)0x7fff001fecb3 = t402;
    *(uint8_t*)0x7fff001fecb2 = t403;
    *(uint8_t*)0x7fff001fecb1 = t404;
    *(uint64_t*)0x7fff001fecb0 = v3048;

    // 0x180ad1a75: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t405;
    *(uint8_t*)0x7fff001fecae = t406;
    *(uint8_t*)0x7fff001fecad = t407;
    *(uint8_t*)0x7fff001fecac = t408;
    *(uint8_t*)0x7fff001fecab = t409;
    *(uint8_t*)0x7fff001fecaa = t410;
    *(uint8_t*)0x7fff001feca9 = t411;
    *(uint64_t*)0x7fff001feca8 = v3061;

    // 0x180ad1a84: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t412;
    *(uint8_t*)0x7fff001feca6 = t413;
    *(uint8_t*)0x7fff001feca5 = t414;
    *(uint8_t*)0x7fff001feca4 = t415;
    *(uint8_t*)0x7fff001feca3 = t416;
    *(uint8_t*)0x7fff001feca2 = t417;
    *(uint8_t*)0x7fff001feca1 = t418;
    *(uint64_t*)0x7fff001feca0 = v3074;

    // 0x180ad1a93: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3087;

    // 0x180ad1aa2: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t419;
    *(uint8_t*)0x7fff001fec9e = t420;
    *(uint8_t*)0x7fff001fec9d = t421;
    *(uint8_t*)0x7fff001fec9c = t422;
    *(uint8_t*)0x7fff001fec9b = t423;
    *(uint8_t*)0x7fff001fec9a = t424;
    *(uint8_t*)0x7fff001fec99 = t425;
    *(uint64_t*)0x7fff001fec98 = v3100;

    // 0x180ad1ab1: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t426;
    *(uint8_t*)0x7fff001fed06 = t427;
    *(uint8_t*)0x7fff001fed05 = t428;
    *(uint8_t*)0x7fff001fed04 = t429;
    *(uint8_t*)0x7fff001fed03 = t430;
    *(uint8_t*)0x7fff001fed02 = t431;
    *(uint8_t*)0x7fff001fed01 = t432;
    *(uint64_t*)0x7fff001fed00 = v3113;

    // 0x180ad1ac0: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t433;
    *(uint8_t*)0x7fff001fecce = t434;
    *(uint8_t*)0x7fff001feccd = t435;
    *(uint8_t*)0x7fff001feccc = t436;
    *(uint8_t*)0x7fff001feccb = t437;
    *(uint8_t*)0x7fff001fecca = t438;
    *(uint8_t*)0x7fff001fecc9 = t439;
    *(uint64_t*)0x7fff001fecc8 = v3126;

    // 0x180ad1acf: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v3139;

    // 0x180ad1ade: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v3152;

    // 0x180ad1be3: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v2820;

    // 0x180ad1bf1: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3448;

    // 0x180ad1bf8: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t440;
    *(uint8_t*)0x7fff001feda6 = t441;
    *(uint8_t*)0x7fff001feda5 = t442;
    *(uint8_t*)0x7fff001feda4 = t443;
    *(uint8_t*)0x7fff001feda3 = t444;
    *(uint8_t*)0x7fff001feda2 = t445;
    *(uint8_t*)0x7fff001feda1 = t446;
    *(uint64_t*)0x7fff001feda0 = v3461;

    // 0x180ad1bff: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t447;
    *(uint8_t*)0x7fff001fed9e = t448;
    *(uint8_t*)0x7fff001fed9d = t449;
    *(uint8_t*)0x7fff001fed9c = t450;
    *(uint8_t*)0x7fff001fed9b = t451;
    *(uint8_t*)0x7fff001fed9a = t452;
    *(uint8_t*)0x7fff001fed99 = t453;
    *(uint64_t*)0x7fff001fed98 = v2818;

    // 0x180ad1c47: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad1c59: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x8;

    // 0x180ad1c69: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad1c7b: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad1cb8: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v3798;

    // 0x180ad1cf5: mov dword ptr [rbp - 0x104], ecx
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x180ad1d0b: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v3863;

    // 0x180ad1d1b: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v3909;

    // 0x180ad1d26: cmp edi, r9d
    *(bytes<0>*)<sym> = 0xfe000008;

    // 0x180ad1d47: cmp eax, esi
    *(bytes<0>*)<sym> = 0xfe000001;

    // 0x180ad1d69: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v4055;

    // 0x180ad1d8d: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v4104;

    // 0x180ad1d96: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4122;

    // 0x180ad1da6: mov dword ptr [rbp - 0x80], edx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x180ad1db8: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v4176;

    // 0x180ad1dce: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v4196;

    // 0x180ad1ddf: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4075;

    // 0x180ad1dee: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v4271;

    // 0x180ad1e05: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4312;

    // 0x180ad1e12: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v4095;

    // 0x180ad1e24: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4370;

    // 0x180ad1e31: mov dword ptr [rbp - 0x50], r15d
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x180ad1e42: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v4423;

    // 0x180ad1e4f: mov dword ptr [rbp - 0x70], edx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x180ad1e56: mov dword ptr [rbp - 0xf8], r15d
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x180ad1e69: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x180ad1e7f: mov dword ptr [rbp - 0x100], ebx
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x180ad1e88: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4079;

    // 0x180ad1e92: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad1e99: mov dword ptr [rbp - 0x78], r11d
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x180ad1ea1: mov dword ptr [rbp - 0xb8], r11d
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x180ad1eaf: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4568;

    // 0x180ad1ec6: mov dword ptr [rbp - 0x58], r14d
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x180ad1ed0: mov dword ptr [rbp - 0xfc], ecx
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x180ad1ef1: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad1ef7: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v4679;

    // 0x180ad1f24: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad1f31: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad1f57: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad1f5d: mov dword ptr [rbp - 0xf4], ecx
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x180ad1fde: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad1feb: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad1ff7: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad2037: cmp esi, edi
    *(bytes<0>*)<sym> = 0xffe;

    // 0x180ad203f: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad2082: cmp dword ptr [rbp - 0xb8], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad20ae: cmp esi, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad20bd: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad20c6: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v5456;

    // 0x180ad20cd: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v5408;

    // 0x180ad20dc: mov dword ptr [rbp - 0xa0], edx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x180ad20eb: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v5513;

    // 0x180ad20fe: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5547;

    // 0x180ad2108: mov dword ptr [rbp - 0xb0], esi
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x180ad211a: mov dword ptr [rbp - 0x14], ebx
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x180ad211d: cmp edx, edi
    *(bytes<0>*)<sym> = 0x2;

    // 0x180ad2125: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v5607;

    // 0x180ad212f: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad2137: mov dword ptr [rbp - 0xc8], eax
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x180ad22d4: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t454;
    *(uint8_t*)0x7fff001fedbe = t455;
    *(uint8_t*)0x7fff001fedbd = t456;
    *(uint8_t*)0x7fff001fedbc = t457;
    *(uint8_t*)0x7fff001fedbb = t458;
    *(uint8_t*)0x7fff001fedba = t459;
    *(uint8_t*)0x7fff001fedb9 = t460;
    *(uint64_t*)0x7fff001fedb8 = v6143;

    // 0x180ad23e4: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v6443;

    // 0x180ad23eb: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v6458;

    // 0x180ad2440: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7df7891185fc181f;

    // 0x180ad2450: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v6574;

    // 0x180ad254d: cmp r10, rcx
    *(bytes<0>*)<sym> = t461;

    // 0x180ad2581: and r9d, ebx
    *(bytes<0>*)<sym> = t462;

    // 0x180ad2587: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t463;
    *(uint8_t*)0x7fff001fedae = t464;
    *(uint8_t*)0x7fff001fedad = t465;
    *(uint8_t*)0x7fff001fedac = t466;
    *(uint8_t*)0x7fff001fedab = t467;
    *(uint8_t*)0x7fff001fedaa = t468;
    *(uint8_t*)0x7fff001feda9 = t469;
    *(uint64_t*)0x7fff001feda8 = v6925;

    // 0x180ad2598: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t470;
    *(uint8_t*)0x7fff001fed9e = t471;
    *(uint8_t*)0x7fff001fed9d = t472;
    *(uint8_t*)0x7fff001fed9c = t473;
    *(uint8_t*)0x7fff001fed9b = t474;
    *(uint8_t*)0x7fff001fed9a = t475;
    *(uint8_t*)0x7fff001fed99 = t476;
    *(uint64_t*)0x7fff001fed98 = v6956;

    // 0x180ad2621: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v6880;

    // 0x180ad264d: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v7168;

    // 0x180ad268d: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v7248;

    // 0x180ad26a8: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v7286;

    // 0x180ad26c7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7320;

    // 0x180ad2797: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v7567;

    // 0x180ad27a8: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v7596;

    // 0x180ad27df: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7654;

    // 0x180ad282b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa70fd2daf3bfa8e2;

    // 0x180ad285c: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v7806;

    // 0x180ad286a: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v7835;

    // 0x180ad28a8: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t477;
    *(uint8_t*)0x7fff001fedf6 = t478;
    *(uint8_t*)0x7fff001fedf5 = t479;
    *(uint8_t*)0x7fff001fedf4 = t480;
    *(uint8_t*)0x7fff001fedf3 = t481;
    *(uint8_t*)0x7fff001fedf2 = t482;
    *(uint8_t*)0x7fff001fedf1 = t483;
    *(uint64_t*)0x7fff001fedf0 = v7927;

    // 0x180ad28de: cmp esi, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180ad28e5: cmp eax, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180ad2904: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad291b: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad2945: mov qword ptr [r8 + rsi], rdx
    *(uint8_t*)0x7fff001ff027 = t484;
    *(uint8_t*)0x7fff001ff026 = t485;
    *(uint8_t*)0x7fff001ff025 = t486;
    *(uint8_t*)0x7fff001ff024 = t487;
    *(uint8_t*)0x7fff001ff023 = t488;
    *(uint8_t*)0x7fff001ff022 = t489;
    *(uint8_t*)0x7fff001ff021 = t490;
    *(uint64_t*)0x7fff001ff020 = v8161;

    // 0x180ad2991: cmp dword ptr [rbp - 0x104], ecx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180ad299c: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180ad29c3: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad29d7: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad2a50: mov dword ptr [rbp - 8], r15d
    *(uint32_t*)0x7fff001fee28 = 0x84;

    // 0x180ad2a9e: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad2aa4: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x1101fb7;

    // 0x180ad2ada: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad2ae8: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad2afb: cmp edx, esi
    *(bytes<0>*)<sym> = 0x1f7a1e8;

    // 0x180ad2bb0: cmp r9d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = 0x29;

    // 0x180ad2bca: cmp ecx, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad2bd8: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t491;
    *(uint8_t*)0x7fff001fee46 = t492;
    *(uint8_t*)0x7fff001fee45 = t493;
    *(uint8_t*)0x7fff001fee44 = t494;
    *(uint8_t*)0x7fff001fee43 = t495;
    *(uint8_t*)0x7fff001fee42 = t496;
    *(uint8_t*)0x7fff001fee41 = t497;
    *(uint64_t*)0x7fff001fee40 = v9155;

    // 0x180ad2bdc: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t498;
    *(uint8_t*)0x7fff001fee7e = t499;
    *(uint8_t*)0x7fff001fee7d = t500;
    *(uint8_t*)0x7fff001fee7c = t501;
    *(uint8_t*)0x7fff001fee7b = t502;
    *(uint8_t*)0x7fff001fee7a = t503;
    *(uint8_t*)0x7fff001fee79 = t504;
    *(uint64_t*)0x7fff001fee78 = v8586;

    // 0x180ad2be1: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t505;
    *(uint8_t*)0x7fff001feebe = t506;
    *(uint8_t*)0x7fff001feebd = t507;
    *(uint8_t*)0x7fff001feebc = t508;
    *(uint8_t*)0x7fff001feebb = t509;
    *(uint8_t*)0x7fff001feeba = t510;
    *(uint8_t*)0x7fff001feeb9 = t511;
    *(uint64_t*)0x7fff001feeb8 = v9077;

    // 0x180ad2c96: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t512;
    *(uint8_t*)0x7fff001feec6 = t513;
    *(uint8_t*)0x7fff001feec5 = t514;
    *(uint8_t*)0x7fff001feec4 = t515;
    *(uint8_t*)0x7fff001feec3 = t516;
    *(uint8_t*)0x7fff001feec2 = t517;
    *(uint8_t*)0x7fff001feec1 = t518;
    *(uint64_t*)0x7fff001feec0 = v9416;

    // 0x180ad2cd3: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t519;
    *(uint8_t*)0x7fff001feefe = t520;
    *(uint8_t*)0x7fff001feefd = t521;
    *(uint8_t*)0x7fff001feefc = t522;
    *(uint8_t*)0x7fff001feefb = t523;
    *(uint8_t*)0x7fff001feefa = t524;
    *(uint8_t*)0x7fff001feef9 = t525;
    *(uint64_t*)0x7fff001feef8 = v9476;

    // 0x180ad2d47: mov qword ptr [r12 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t526;
    *(uint8_t*)0x7fff001fef0e = t527;
    *(uint8_t*)0x7fff001fef0d = t528;
    *(uint8_t*)0x7fff001fef0c = t529;
    *(uint8_t*)0x7fff001fef0b = t530;
    *(uint8_t*)0x7fff001fef0a = t531;
    *(uint8_t*)0x7fff001fef09 = t532;
    *(uint64_t*)0x7fff001fef08 = v9674;

    // 0x180ad2d8f: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t533;
    *(uint8_t*)0x7fff001fef36 = t534;
    *(uint8_t*)0x7fff001fef35 = t535;
    *(uint8_t*)0x7fff001fef34 = t536;
    *(uint8_t*)0x7fff001fef33 = t537;
    *(uint8_t*)0x7fff001fef32 = t538;
    *(uint8_t*)0x7fff001fef31 = t539;
    *(uint64_t*)0x7fff001fef30 = v9754;

    // 0x180ad2de4: cmp rdx, rcx
    *(bytes<0>*)<sym> = v9857;

    // 0x180ad2deb: mov qword ptr [r12 + 0x170], r10
    *(uint64_t*)0x7fff001fefb0 = v9836;

    // 0x180ad2e7c: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t540;
    *(uint8_t*)0x7fff001fefde = t541;
    *(uint8_t*)0x7fff001fefdd = t542;
    *(uint8_t*)0x7fff001fefdb = t543;
    *(uint8_t*)0x7fff001fefda = t544;
    *(uint8_t*)0x7fff001fefd9 = t545;
    *(uint64_t*)0x7fff001fefd8 = v10054;

    // 0x180ad2edb: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t546;
    *(uint8_t*)0x7fff001fefe6 = t547;
    *(uint8_t*)0x7fff001fefe5 = t548;
    *(uint8_t*)0x7fff001fefe3 = t549;
    *(uint8_t*)0x7fff001fefe2 = t550;
    *(uint8_t*)0x7fff001fefe1 = t551;
    *(uint64_t*)0x7fff001fefe0 = v10143;

    // 0x180ad2eed: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v10162;

    // 0x180ad2efc: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v10175;

    // 0x1800117e0: push r15
    *(uint8_t*)0x7fff001feff7 = t552;
    *(uint8_t*)0x7fff001feff6 = t553;
    *(uint8_t*)0x7fff001feff5 = t554;
    *(uint8_t*)0x7fff001feff4 = t555;
    *(uint8_t*)0x7fff001feff3 = t556;
    *(uint8_t*)0x7fff001feff2 = t557;
    *(uint8_t*)0x7fff001feff1 = t558;
    *(uint64_t*)0x7fff001feff0 = v10422;

    // 0x1800117e2: push r14
    *(uint8_t*)0x7fff001fefef = t559;
    *(uint8_t*)0x7fff001fefee = t560;
    *(uint8_t*)0x7fff001fefed = t561;
    *(uint8_t*)0x7fff001fefeb = t562;
    *(uint8_t*)0x7fff001fefea = t563;
    *(uint8_t*)0x7fff001fefe9 = t564;
    *(uint64_t*)0x7fff001fefe8 = v10426;

    // 0x1800117e4: push r12
    *(uint64_t*)0x7fff001fefe0 = v10436;

    // 0x1800117e6: push rsi
    *(uint8_t*)0x7fff001fefdf = t565;
    *(uint8_t*)0x7fff001fefde = t566;
    *(uint8_t*)0x7fff001fefdd = t567;
    *(uint8_t*)0x7fff001fefdb = t568;
    *(uint8_t*)0x7fff001fefda = t569;
    *(uint8_t*)0x7fff001fefd9 = t570;
    *(uint64_t*)0x7fff001fefd8 = v10442;

    // 0x1800117e7: push rdi
    *(uint8_t*)0x7fff001fefd7 = t571;
    *(uint8_t*)0x7fff001fefd6 = t572;
    *(uint8_t*)0x7fff001fefd5 = t573;
    *(uint8_t*)0x7fff001fefd4 = t574;
    *(uint8_t*)0x7fff001fefd3 = t575;
    *(uint8_t*)0x7fff001fefd2 = t576;
    *(uint8_t*)0x7fff001fefd1 = t577;
    *(uint64_t*)0x7fff001fefd0 = v10400;

    // 0x1800117e8: push rbx
    *(uint8_t*)0x7fff001fefcf = t578;
    *(uint8_t*)0x7fff001fefce = t579;
    *(uint8_t*)0x7fff001fefcd = t580;
    *(uint8_t*)0x7fff001fefcc = t581;
    *(uint8_t*)0x7fff001fefcb = t582;
    *(uint8_t*)0x7fff001fefca = t583;
    *(uint8_t*)0x7fff001fefc9 = t584;
    *(uint64_t*)0x7fff001fefc8 = v10434;

    // 0x180011874: cmp rsi, r11
    *(bytes<0>*)<sym> = t585;

    // 0x180011879: mov qword ptr [rbx + 0x10], rsi
    *(uint8_t*)0x17 = t586;
    *(uint8_t*)0x16 = t587;
    *(uint8_t*)0x15 = t588;
    *(uint8_t*)0x14 = t589;
    *(uint8_t*)0x13 = t590;
    *(uint8_t*)0x12 = t591;
    *(uint8_t*)0x11 = t592;
    *(uint64_t*)0x10 = v10558;

    // 0x180011884: mov qword ptr [rbx + 0x18], rcx
    *(uint8_t*)0x1f = t593;
    *(uint8_t*)0x1e = t594;
    *(uint8_t*)0x1d = t595;
    *(uint8_t*)0x1c = t596;
    *(uint8_t*)0x1b = t597;
    *(uint8_t*)0x1a = t598;
    *(uint8_t*)0x19 = t599;
    *(uint64_t*)0x18 = v10678;

    // 0x180011888: imul r8d, r14d
    *(bytes<0>*)<sym> = t600;

    // 0x18001188c: xor r9d, r8d
    *(bytes<0>*)<sym> = t601;

    // 0x18001189e: call 0x180291f30
    *(uint64_t*)0x7fff001fef98 = 0x1800118a3;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = t602;

    // 0x1800118a3: mov word ptr [rbx + rsi*2], 0
    *(uint8_t*)0x1 = 0x0;
    *(uint16_t*)0x0 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t603;
    *(uint8_t*)0x7fff001fee4e = t604;
    *(uint8_t*)0x7fff001fee4d = t605;
    *(uint8_t*)0x7fff001fee4c = t606;
    *(uint8_t*)0x7fff001fee4b = t607;
    *(uint8_t*)0x7fff001fee4a = t608;
    *(uint8_t*)0x7fff001fee49 = t609;
    *(uint64_t*)0x7fff001fee48 = v10780;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t610;
    *(uint8_t*)0x7fff001fee36 = t611;
    *(uint8_t*)0x7fff001fee35 = t612;
    *(uint8_t*)0x7fff001fee34 = t613;
    *(uint8_t*)0x7fff001fee33 = t614;
    *(uint8_t*)0x7fff001fee32 = t615;
    *(uint8_t*)0x7fff001fee31 = t616;
    *(uint64_t*)0x7fff001fee30 = v10736;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v10846;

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
    *(uint8_t*)0x7fff001fee7f = t617;
    *(uint8_t*)0x7fff001fee7e = t618;
    *(uint8_t*)0x7fff001fee7d = t619;
    *(uint8_t*)0x7fff001fee7c = t620;
    *(uint8_t*)0x7fff001fee7b = t621;
    *(uint8_t*)0x7fff001fee7a = t622;
    *(uint8_t*)0x7fff001fee79 = t623;
    *(uint64_t*)0x7fff001fee78 = v10713;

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
    *(uint8_t*)0x7fff001fee2f = t624;
    *(uint8_t*)0x7fff001fee2e = t625;
    *(uint8_t*)0x7fff001fee2d = t626;
    *(uint8_t*)0x7fff001fee2c = t627;
    *(uint8_t*)0x7fff001fee2b = t628;
    *(uint8_t*)0x7fff001fee2a = t629;
    *(uint8_t*)0x7fff001fee29 = t630;
    *(uint64_t*)0x7fff001fee28 = v10860;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t631;
    *(uint8_t*)0x7fff001fee26 = t632;
    *(uint8_t*)0x7fff001fee25 = t633;
    *(uint8_t*)0x7fff001fee24 = t634;
    *(uint8_t*)0x7fff001fee23 = t635;
    *(uint8_t*)0x7fff001fee22 = t636;
    *(uint8_t*)0x7fff001fee21 = t637;
    *(uint64_t*)0x7fff001fee20 = v10777;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v10971;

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
    *(uint8_t*)0x7fff001feebf = t638;
    *(uint8_t*)0x7fff001feebe = t639;
    *(uint8_t*)0x7fff001feebd = t640;
    *(uint8_t*)0x7fff001feebc = t641;
    *(uint8_t*)0x7fff001feebb = t642;
    *(uint8_t*)0x7fff001feeba = t643;
    *(uint8_t*)0x7fff001feeb9 = t644;
    *(uint64_t*)0x7fff001feeb8 = v10720;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t645;
    *(uint8_t*)0x7fff001feec6 = t646;
    *(uint8_t*)0x7fff001feec5 = t647;
    *(uint8_t*)0x7fff001feec4 = t648;
    *(uint8_t*)0x7fff001feec3 = t649;
    *(uint8_t*)0x7fff001feec2 = t650;
    *(uint8_t*)0x7fff001feec1 = t651;
    *(uint64_t*)0x7fff001feec0 = v10722;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = t652;
    *(uint8_t*)0x7fff001feece = t653;
    *(uint8_t*)0x7fff001feecd = t654;
    *(uint8_t*)0x7fff001feecc = t655;
    *(uint8_t*)0x7fff001feecb = t656;
    *(uint8_t*)0x7fff001feeca = t657;
    *(uint8_t*)0x7fff001feec9 = t658;
    *(uint64_t*)0x7fff001feec8 = v10647;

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
    *(uint8_t*)0x7fff001feee7 = t659;
    *(uint8_t*)0x7fff001feee6 = t660;
    *(uint8_t*)0x7fff001feee5 = t661;
    *(uint8_t*)0x7fff001feee4 = t662;
    *(uint8_t*)0x7fff001feee3 = t663;
    *(uint8_t*)0x7fff001feee2 = t664;
    *(uint8_t*)0x7fff001feee1 = t665;
    *(uint64_t*)0x7fff001feee0 = v10792;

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
    *(uint8_t*)0x7fff001feeff = t666;
    *(uint8_t*)0x7fff001feefe = t667;
    *(uint8_t*)0x7fff001feefd = t668;
    *(uint8_t*)0x7fff001feefc = t669;
    *(uint8_t*)0x7fff001feefb = t670;
    *(uint8_t*)0x7fff001feefa = t671;
    *(uint8_t*)0x7fff001feef9 = t672;
    *(uint64_t*)0x7fff001feef8 = v10789;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t673;
    *(uint8_t*)0x7fff001fee36 = t674;
    *(uint8_t*)0x7fff001fee35 = t675;
    *(uint8_t*)0x7fff001fee34 = t676;
    *(uint8_t*)0x7fff001fee33 = t677;
    *(uint8_t*)0x7fff001fee32 = t678;
    *(uint8_t*)0x7fff001fee31 = t679;
    *(uint64_t*)0x7fff001fee30 = v10987;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v11135;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v10752;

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
    *(uint8_t*)0x7fff001fef37 = t680;
    *(uint8_t*)0x7fff001fef36 = t681;
    *(uint8_t*)0x7fff001fef35 = t682;
    *(uint8_t*)0x7fff001fef34 = t683;
    *(uint8_t*)0x7fff001fef33 = t684;
    *(uint8_t*)0x7fff001fef32 = t685;
    *(uint8_t*)0x7fff001fef31 = t686;
    *(uint64_t*)0x7fff001fef30 = v10984;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v10786;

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
    *(uint8_t*)0x7fff001fef67 = t687;
    *(uint8_t*)0x7fff001fef66 = t688;
    *(uint8_t*)0x7fff001fef65 = t689;
    *(uint8_t*)0x7fff001fef64 = t690;
    *(uint8_t*)0x7fff001fef63 = t691;
    *(uint8_t*)0x7fff001fef62 = t692;
    *(uint8_t*)0x7fff001fef61 = t693;
    *(uint64_t*)0x7fff001fef60 = v10783;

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
    *(uint8_t*)0x7fff001fef7f = t694;
    *(uint8_t*)0x7fff001fef7e = t695;
    *(uint8_t*)0x7fff001fef7d = t696;
    *(uint8_t*)0x7fff001fef7c = t697;
    *(uint8_t*)0x7fff001fef7b = t698;
    *(uint8_t*)0x7fff001fef7a = t699;
    *(uint8_t*)0x7fff001fef79 = t700;
    *(uint64_t*)0x7fff001fef78 = v10446;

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
    *(uint8_t*)0x7fff001fefb7 = t701;
    *(uint8_t*)0x7fff001fefb6 = t702;
    *(uint8_t*)0x7fff001fefb5 = t703;
    *(uint8_t*)0x7fff001fefb4 = t704;
    *(uint8_t*)0x7fff001fefb3 = t705;
    *(uint8_t*)0x7fff001fefb2 = t706;
    *(uint8_t*)0x7fff001fefb1 = t707;
    *(uint64_t*)0x7fff001fefb0 = v11148;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t708;
    *(uint8_t*)0x7fff001fefbe = t709;
    *(uint8_t*)0x7fff001fefbd = t710;
    *(uint8_t*)0x7fff001fefbc = t711;
    *(uint8_t*)0x7fff001fefbb = t712;
    *(uint8_t*)0x7fff001fefba = t713;
    *(uint8_t*)0x7fff001fefb9 = t714;
    *(uint64_t*)0x7fff001fefb8 = v10456;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x80;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v10738;

    // 0x1803912d1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v11414;

    // 0x180923cdd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v11447;

    // 0x180923ce1: mov dword ptr [r12 + 0x198], 0x3d131607
    *(uint32_t*)0x7fff001fefd8 = 0x3d131607;

    // 0x180923cf7: mov qword ptr [r12 + 0x19c], rdx
    *(uint64_t*)0x7fff001fefdc = v11473;

    // 0x180923d09: mov qword ptr [r12 + 0x1a4], rdx
    *(uint64_t*)0x7fff001fefe4 = v11486;

    // 0x180923d1e: mov qword ptr [r12 + 0x1ac], rdx
    *(uint64_t*)0x7fff001fefec = v11501;

    // 0x1806b1de5: push rbp
    *(uint8_t*)0x7fff001fee37 = t708;
    *(uint8_t*)0x7fff001fee36 = t709;
    *(uint8_t*)0x7fff001fee35 = t710;
    *(uint8_t*)0x7fff001fee34 = t711;
    *(uint8_t*)0x7fff001fee33 = t712;
    *(uint8_t*)0x7fff001fee32 = t713;
    *(uint8_t*)0x7fff001fee31 = t714;
    *(uint64_t*)0x7fff001fee30 = v10456;

    // 0x1806b1df4: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x7a;
    *(uint8_t*)0x7fff001fed96 = 0xfd;
    *(uint8_t*)0x7fff001fed95 = 0xda;
    *(uint8_t*)0x7fff001fed94 = 0x34;
    *(uint8_t*)0x7fff001fed93 = 0xd8;
    *(uint8_t*)0x7fff001fed92 = 0x67;
    *(uint8_t*)0x7fff001fed91 = 0xca;
    *(uint64_t*)0x7fff001fed90 = v11562;

    // 0x1806b1e00: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t715;
    *(uint8_t*)0x7fff001fede6 = t716;
    *(uint8_t*)0x7fff001fede5 = t717;
    *(uint8_t*)0x7fff001fede4 = t718;
    *(uint8_t*)0x7fff001fede3 = t719;
    *(uint8_t*)0x7fff001fede2 = t720;
    *(uint8_t*)0x7fff001fede1 = t721;
    *(uint64_t*)0x7fff001fede0 = v11575;

    // 0x1806b1e09: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x7f;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xb6;
    *(uint64_t*)0x7fff001fecd8 = v11588;

    // 0x1806b1e39: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1c3e501b31646cdd;

    // 0x1806b1e3f: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v11631;

    // 0x1806b1e52: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1c3e501b31646cde;

    // 0x1806b1e5b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v11661;

    // 0x1806b1e69: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t722;
    *(uint8_t*)0x7fff001fee1e = t723;
    *(uint8_t*)0x7fff001fee1d = t724;
    *(uint8_t*)0x7fff001fee1c = t725;
    *(uint8_t*)0x7fff001fee1b = t726;
    *(uint8_t*)0x7fff001fee1a = t727;
    *(uint8_t*)0x7fff001fee19 = t728;
    *(uint64_t*)0x7fff001fee18 = v11678;

    // 0x1806b1e85: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t729;
    *(uint8_t*)0x7fff001fed26 = t730;
    *(uint8_t*)0x7fff001fed25 = t731;
    *(uint8_t*)0x7fff001fed24 = t732;
    *(uint8_t*)0x7fff001fed23 = t733;
    *(uint8_t*)0x7fff001fed22 = t734;
    *(uint8_t*)0x7fff001fed21 = t735;
    *(uint64_t*)0x7fff001fed20 = v11717;

    // 0x1806b1e9e: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t736;
    *(uint8_t*)0x7fff001fed1e = t737;
    *(uint8_t*)0x7fff001fed1d = t738;
    *(uint8_t*)0x7fff001fed1c = t739;
    *(uint8_t*)0x7fff001fed1b = t740;
    *(uint8_t*)0x7fff001fed1a = t741;
    *(uint8_t*)0x7fff001fed19 = t742;
    *(uint64_t*)0x7fff001fed18 = v11750;

    // 0x1806b1ead: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t743;
    *(uint8_t*)0x7fff001fedf6 = t744;
    *(uint8_t*)0x7fff001fedf5 = t745;
    *(uint8_t*)0x7fff001fedf4 = t746;
    *(uint8_t*)0x7fff001fedf3 = t747;
    *(uint8_t*)0x7fff001fedf2 = t748;
    *(uint8_t*)0x7fff001fedf1 = t749;
    *(uint64_t*)0x7fff001fedf0 = v11763;

    // 0x1806b1eb9: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v11776;

    // 0x1806b1ec5: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x80;
    *(uint8_t*)0x7fff001fed0a = 0x29;
    *(uint8_t*)0x7fff001fed09 = 0x1f;
    *(uint64_t*)0x7fff001fed08 = v11789;

    // 0x1806b1ed4: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t750;
    *(uint8_t*)0x7fff001fed16 = t751;
    *(uint8_t*)0x7fff001fed15 = t752;
    *(uint8_t*)0x7fff001fed14 = t753;
    *(uint8_t*)0x7fff001fed13 = t754;
    *(uint8_t*)0x7fff001fed12 = t755;
    *(uint8_t*)0x7fff001fed11 = t756;
    *(uint64_t*)0x7fff001fed10 = v11802;

    // 0x1806b1ee3: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v11815;

    // 0x1806b1ef2: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t757;
    *(uint8_t*)0x7fff001fecfe = t758;
    *(uint8_t*)0x7fff001fecfd = t759;
    *(uint8_t*)0x7fff001fecfc = t760;
    *(uint8_t*)0x7fff001fecfb = t761;
    *(uint8_t*)0x7fff001fecfa = t762;
    *(uint8_t*)0x7fff001fecf9 = t763;
    *(uint64_t*)0x7fff001fecf8 = v11828;

    // 0x1806b1f01: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t764;
    *(uint8_t*)0x7fff001fecf6 = t765;
    *(uint8_t*)0x7fff001fecf5 = t766;
    *(uint8_t*)0x7fff001fecf4 = t767;
    *(uint8_t*)0x7fff001fecf3 = t768;
    *(uint8_t*)0x7fff001fecf2 = t769;
    *(uint8_t*)0x7fff001fecf1 = t770;
    *(uint64_t*)0x7fff001fecf0 = v11841;

    // 0x1806b1f10: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x3d;
    *(uint8_t*)0x7fff001fed02 = 0x13;
    *(uint8_t*)0x7fff001fed01 = 0x16;
    *(uint64_t*)0x7fff001fed00 = v11854;

    // 0x1806b1f1f: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x36;
    *(uint8_t*)0x7fff001fecee = 0x6b;
    *(uint8_t*)0x7fff001feced = 0x9e;
    *(uint8_t*)0x7fff001fecec = 0xe7;
    *(uint8_t*)0x7fff001feceb = 0x24;
    *(uint8_t*)0x7fff001fecea = 0xb6;
    *(uint8_t*)0x7fff001fece9 = 0xe8;
    *(uint64_t*)0x7fff001fece8 = v11867;

    // 0x1806b1f2e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xcc;
    *(uint8_t*)0x7fff001fedb6 = 0x9c;
    *(uint8_t*)0x7fff001fedb5 = 0xfd;
    *(uint8_t*)0x7fff001fedb4 = 0x24;
    *(uint8_t*)0x7fff001fedb3 = 0x8e;
    *(uint8_t*)0x7fff001fedb2 = 0x18;
    *(uint8_t*)0x7fff001fedb1 = 0x46;
    *(uint64_t*)0x7fff001fedb0 = v11880;

    // 0x1806b2030: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x90;
    *(uint8_t*)0x7fff001fedd6 = 0x9b;
    *(uint8_t*)0x7fff001fedd5 = 0x8;
    *(uint8_t*)0x7fff001fedd4 = 0xec;
    *(uint8_t*)0x7fff001fedd3 = 0xcb;
    *(uint8_t*)0x7fff001fedd2 = 0x9b;
    *(uint8_t*)0x7fff001fedd1 = 0xf5;
    *(uint64_t*)0x7fff001fedd0 = v11603;

    // 0x1806b203e: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t771;
    *(uint8_t*)0x7fff001fee16 = t772;
    *(uint8_t*)0x7fff001fee15 = t773;
    *(uint8_t*)0x7fff001fee14 = t774;
    *(uint8_t*)0x7fff001fee13 = t775;
    *(uint8_t*)0x7fff001fee12 = t776;
    *(uint8_t*)0x7fff001fee11 = t777;
    *(uint64_t*)0x7fff001fee10 = v12178;

    // 0x1806b2042: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t778;
    *(uint8_t*)0x7fff001fedae = t779;
    *(uint8_t*)0x7fff001fedad = t780;
    *(uint8_t*)0x7fff001fedac = t781;
    *(uint8_t*)0x7fff001fedab = t782;
    *(uint8_t*)0x7fff001fedaa = t783;
    *(uint8_t*)0x7fff001feda9 = t784;
    *(uint64_t*)0x7fff001feda8 = v11601;

    // 0x1806b2059: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v11410;

    // 0x1806b2071: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v12242;

    // 0x1806b2087: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v12262;

    // 0x1806b2090: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1806b2097: mov dword ptr [rbp - 0x64], edx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x1806b20b0: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12318;

    // 0x1806b20bd: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806b20ce: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x10;

    // 0x1806b20db: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806b20ed: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806b2124: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12587;

    // 0x1806b2171: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12654;

    // 0x1806b217c: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v12691;

    // 0x1806b2185: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xc0000008;

    // 0x1806b21aa: cmp edx, r12d
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x1806b22d3: cmp eax, r10d
    *(bytes<0>*)<sym> = 0xfff;

    // 0x1806b22e6: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806b2301: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v13210;

    // 0x1806b2308: cmp edx, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806b2315: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v13238;

    // 0x1806b2321: cmp eax, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806b232d: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1806b234b: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1806b2387: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x104f4482be9af2f6;

    // 0x1806b23c6: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v13487;

    // 0x1806b2421: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t785;
    *(uint8_t*)0x7fff001fed6e = t786;
    *(uint8_t*)0x7fff001fed6d = t787;
    *(uint8_t*)0x7fff001fed6c = t788;
    *(uint8_t*)0x7fff001fed6b = t789;
    *(uint8_t*)0x7fff001fed6a = t790;
    *(uint8_t*)0x7fff001fed69 = t791;
    *(uint64_t*)0x7fff001fed68 = v13621;

    // 0x1806b251d: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v13426;

    // 0x1806b2528: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t792;
    *(uint8_t*)0x7fff001fed66 = t793;
    *(uint8_t*)0x7fff001fed65 = t794;
    *(uint8_t*)0x7fff001fed64 = t795;
    *(uint8_t*)0x7fff001fed63 = t796;
    *(uint8_t*)0x7fff001fed62 = t797;
    *(uint8_t*)0x7fff001fed61 = t798;
    *(uint64_t*)0x7fff001fed60 = v13916;

    // 0x1806b2533: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x2;
    *(uint64_t*)0x7fff001fed58 = v13931;

    // 0x1806b257d: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13985;

    // 0x1806b2588: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x73;
    *(uint8_t*)0x7fff001fed86 = 0xa4;
    *(uint8_t*)0x7fff001fed85 = 0xed;
    *(uint8_t*)0x7fff001fed84 = 0x63;
    *(uint8_t*)0x7fff001fed83 = 0x4c;
    *(uint8_t*)0x7fff001fed82 = 0x5a;
    *(uint8_t*)0x7fff001fed81 = 0xf6;
    *(uint64_t*)0x7fff001fed80 = v13998;

    // 0x1806b25d1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7751fcf3e3482005;

    // 0x1806b25e5: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v14105;

    // 0x1806b261b: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0xb5;
    *(uint8_t*)0x7fff001fed4e = 0xcc;
    *(uint8_t*)0x7fff001fed4d = 0x3c;
    *(uint8_t*)0x7fff001fed4c = 0x4e;
    *(uint8_t*)0x7fff001fed4b = 0xb6;
    *(uint8_t*)0x7fff001fed4a = 0x78;
    *(uint8_t*)0x7fff001fed49 = 0x1e;
    *(uint64_t*)0x7fff001fed48 = v14176;

    // 0x1806b271f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x52ce6ab9e1952add;

    // 0x1806b2733: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14501;

    // 0x1806b2766: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x8a;
    *(uint8_t*)0x7fff001fed56 = 0x27;
    *(uint8_t*)0x7fff001fed55 = 0x78;
    *(uint8_t*)0x7fff001fed54 = 0xa9;
    *(uint8_t*)0x7fff001fed53 = 0x2b;
    *(uint8_t*)0x7fff001fed52 = 0xb7;
    *(uint8_t*)0x7fff001fed51 = 0x5c;
    *(uint64_t*)0x7fff001fed50 = v14572;

    // 0x1806b2896: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v14912;

    // 0x1806b28cb: and r14d, edi
    *(bytes<0>*)<sym> = t799;

    // 0x1806b2916: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t800;
    *(uint8_t*)0x7fff001fedf6 = t801;
    *(uint8_t*)0x7fff001fedf5 = t802;
    *(uint8_t*)0x7fff001fedf4 = t803;
    *(uint8_t*)0x7fff001fedf3 = t804;
    *(uint8_t*)0x7fff001fedf2 = t805;
    *(uint8_t*)0x7fff001fedf1 = t806;
    *(uint64_t*)0x7fff001fedf0 = v14988;

    // 0x1806b291d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t807;
    *(uint8_t*)0x7fff001fee26 = t808;
    *(uint8_t*)0x7fff001fee25 = t809;
    *(uint8_t*)0x7fff001fee24 = t810;
    *(uint8_t*)0x7fff001fee23 = t811;
    *(uint8_t*)0x7fff001fee22 = t812;
    *(uint8_t*)0x7fff001fee21 = t813;
    *(uint64_t*)0x7fff001fee20 = v15112;

    // 0x1806b294e: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806b2955: cmp eax, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1806b297f: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806b29c8: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806b29d0: cmp edx, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1806b29fa: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806b2b2d: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v15841;

    // 0x1806b2b70: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v15931;

    // 0x1806b2ba0: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v16010;

    // 0x1806b2be8: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806b2bee: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x11101fb7;

    // 0x1806b2c22: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806b2c2e: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806b2c41: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x392fbd0f;

    // 0x1806b2c98: cmp eax, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = 0x28;

    // 0x1806b2cbe: mov dword ptr [rdi + r9], esi
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x0;

    // 0x1806b2ccb: cmp edx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806b2cd9: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t814;
    *(uint8_t*)0x7fff001fee46 = t815;
    *(uint8_t*)0x7fff001fee45 = t816;
    *(uint8_t*)0x7fff001fee44 = t817;
    *(uint8_t*)0x7fff001fee43 = t818;
    *(uint8_t*)0x7fff001fee42 = t819;
    *(uint8_t*)0x7fff001fee41 = t820;
    *(uint64_t*)0x7fff001fee40 = v16486;

    // 0x1806b2cdd: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t821;
    *(uint8_t*)0x7fff001fee7e = t822;
    *(uint8_t*)0x7fff001fee7d = t823;
    *(uint8_t*)0x7fff001fee7c = t824;
    *(uint8_t*)0x7fff001fee7b = t825;
    *(uint8_t*)0x7fff001fee7a = t826;
    *(uint8_t*)0x7fff001fee79 = t827;
    *(uint64_t*)0x7fff001fee78 = v15991;

    // 0x1806b2ce2: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t828;
    *(uint8_t*)0x7fff001feebe = t829;
    *(uint8_t*)0x7fff001feebd = t830;
    *(uint8_t*)0x7fff001feebc = t831;
    *(uint8_t*)0x7fff001feebb = t832;
    *(uint8_t*)0x7fff001feeba = t833;
    *(uint8_t*)0x7fff001feeb9 = t834;
    *(uint64_t*)0x7fff001feeb8 = v16403;

    // 0x1806b2d8f: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t835;
    *(uint8_t*)0x7fff001feec6 = t836;
    *(uint8_t*)0x7fff001feec5 = t837;
    *(uint8_t*)0x7fff001feec4 = t838;
    *(uint8_t*)0x7fff001feec3 = t839;
    *(uint8_t*)0x7fff001feec2 = t840;
    *(uint8_t*)0x7fff001feec1 = t841;
    *(uint64_t*)0x7fff001feec0 = v16732;

    // 0x1806b2dcf: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t842;
    *(uint8_t*)0x7fff001fef0e = t843;
    *(uint8_t*)0x7fff001fef0d = t844;
    *(uint8_t*)0x7fff001fef0c = t845;
    *(uint8_t*)0x7fff001fef0b = t846;
    *(uint8_t*)0x7fff001fef0a = t847;
    *(uint8_t*)0x7fff001fef09 = t848;
    *(uint64_t*)0x7fff001fef08 = v16825;

    // 0x1806b2e11: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t849;
    *(uint8_t*)0x7fff001fef66 = t850;
    *(uint8_t*)0x7fff001fef65 = t851;
    *(uint8_t*)0x7fff001fef64 = t852;
    *(uint8_t*)0x7fff001fef63 = t853;
    *(uint8_t*)0x7fff001fef62 = t854;
    *(uint8_t*)0x7fff001fef61 = t855;
    *(uint64_t*)0x7fff001fef60 = v16903;

    // 0x1806b2e6e: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t856;
    *(uint8_t*)0x7fff001fefb6 = t857;
    *(uint8_t*)0x7fff001fefb5 = t858;
    *(uint8_t*)0x7fff001fefb4 = t859;
    *(uint8_t*)0x7fff001fefb3 = t860;
    *(uint8_t*)0x7fff001fefb2 = t861;
    *(uint8_t*)0x7fff001fefb1 = t862;
    *(uint64_t*)0x7fff001fefb0 = v17039;

    // 0x1806b2ef9: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t863;
    *(uint8_t*)0x7fff001fefde = t864;
    *(uint8_t*)0x7fff001fefdd = t865;
    *(uint8_t*)0x7fff001fefdb = t866;
    *(uint8_t*)0x7fff001fefda = t867;
    *(uint8_t*)0x7fff001fefd9 = t868;
    *(uint64_t*)0x7fff001fefd8 = v17205;

    // 0x1806b2f5e: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x80;
    *(uint8_t*)0x7fff001fefe2 = 0x39;
    *(uint8_t*)0x7fff001fefe1 = 0x8b;
    *(uint64_t*)0x7fff001fefe0 = v17332;

    // 0x1806b2f8e: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x75;
    *(uint8_t*)0x7fff001fefee = 0xa8;
    *(uint8_t*)0x7fff001fefed = 0xa0;
    *(uint8_t*)0x7fff001fefeb = 0xcc;
    *(uint8_t*)0x7fff001fefea = 0x9c;
    *(uint8_t*)0x7fff001fefe9 = 0xfd;
    *(uint64_t*)0x7fff001fefe8 = v17383;

    // 0x1806b2fce: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = 0x9b;
    *(uint8_t*)0x7fff001feff6 = 0x8d;
    *(uint8_t*)0x7fff001feff5 = 0x4c;
    *(uint8_t*)0x7fff001feff4 = 0x56;
    *(uint8_t*)0x7fff001feff3 = 0x9a;
    *(uint8_t*)0x7fff001feff2 = 0x1;
    *(uint8_t*)0x7fff001feff1 = 0x78;
    *(uint64_t*)0x7fff001feff0 = v17448;

    // 0x1803c68cd: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x68;
    *(uint64_t*)0x7fff001fee38 = 0x1803c68d2;

    // 0x1803c68da: call qword ptr [rax + 0x178]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x68;
    *(uint64_t*)0x7fff001feff8 = 0x1803c68e0;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;
```
