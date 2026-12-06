# Devirtualized pseudocode — chain driver_1403c928d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c928d` |
| seed | `0xd4dc1614e50cd782` |
| insns_emulated | `3352` |
| expected_insns | `884` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8cd5f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 837 |
| raw mem_writes | 5906 |
| stmts after lifting | 2015 |
| constant-only writes before fold | 1105 |
| constant-only writes after fold  | 1105 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 553 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.77 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8cd61
```

## CSE common sub-expressions

```
    t1 = (0x8 + v2805)
    t2 = (v2805 >> 0x25)
    t3 = (v2820 & v2829)
    t4 = zext<?>(v2846)
    t5 = (v2847 << 0x25)
    t6 = (v2855 | v2831)
    t7 = (v3009 - v2862)
    t8 = (v4574 ^ v4570)
    t9 = (v4576 * v4570)
   t10 = (v4587 >> 0x3c)
   t11 = (v4596 >> 0x20)
   t12 = (v4598 >> (zext<64>(extract<7:0>(v4589)) & 0x3f))
   t13 = (v4605 ^ v4583)
   t14 = (v4632 * v4570)
   t15 = (v4645 ^ v4643)
   t16 = (v4649 * v4643)
   t17 = (v4660 >> 0x3c)
   t18 = (v4669 >> 0x20)
   t19 = (v4671 >> (zext<64>(extract<7:0>(v4662)) & 0x3f))
   t20 = (v4678 ^ v4656)
   t21 = (v4685 * v4643)
   t22 = (v4692 ^ v4639)
   t23 = (v4703 ^ v4696)
   t24 = (v4714 ^ v4712)
   t25 = (v4716 * v4712)
   t26 = (v4727 >> 0x3c)
   t27 = (v4736 >> 0x20)
   t28 = (v4738 >> (zext<64>(extract<7:0>(v4729)) & 0x3f))
   t29 = (v4745 ^ v4723)
   t30 = (v4752 * v4712)
   t31 = (v4759 ^ v4639)
   t32 = (v4770 ^ v4763)
   t33 = (v4772 | v4705)
   t34 = concat(0x0, ((v4805 == 1) ? 0x1 : 0x0))
   t35 = (v4811 ^ v4809)
   t36 = (v4813 * v4809)
   t37 = (v4824 >> 0x3c)
   t38 = (v4833 >> 0x20)
   t39 = (v4835 >> (zext<64>(extract<7:0>(v4826)) & 0x3f))
   t40 = (v4842 ^ v4820)
   t41 = (v4849 * v4809)
   t42 = (v4856 ^ v4639)
   t43 = concat(0x0, ((v4875 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v4881)
   t45 = (v4904 ^ v4902)
   t46 = (v4906 * v4902)
   t47 = (v4917 >> 0x3c)
   t48 = (v4926 >> 0x20)
   t49 = (v4928 >> (zext<64>(extract<7:0>(v4919)) & 0x3f))
   t50 = (v4935 ^ v4913)
   t51 = (v4942 * v4902)
   t52 = (v4949 ^ v4639)
   t53 = (v4953 - v4789)
   t54 = (v4968 + v4960)
   t55 = (v4970 * v4889)
   t56 = (v4978 + v4789)
   t57 = (v5275 - v4982)
   t58 = (v5378 - v4982)
   t59 = (v5380 - v5285)
   t60 = (v5396 + v5388)
   t61 = (v5517 - v4982)
   t62 = (v5519 - v5289)
   t63 = (v5554 + v5546)
   t64 = (v5568 + v4982)
   t65 = (v5581 + v5564)
   t66 = (v5595 ^ v5591)
   t67 = (v5597 * v5591)
   t68 = (v5608 >> 0x3c)
   t69 = (v5617 >> 0x20)
   t70 = (v5619 >> (zext<64>(extract<7:0>(v5610)) & 0x3f))
   t71 = (v5633 - v5583)
   t72 = (v5626 ^ v5604)
   t73 = (v5643 * v5591)
   t74 = (v5656 ^ v5654)
   t75 = (v5658 * v5654)
   t76 = (v5669 >> 0x3c)
   t77 = (v5678 >> 0x20)
   t78 = (v5680 >> (zext<64>(extract<7:0>(v5671)) & 0x3f))
   t79 = (v5687 ^ v5665)
   t80 = (v5694 * v5654)
   t81 = (v5701 ^ v5650)
   t82 = (v5714 ^ v5712)
   t83 = (v5716 * v5712)
   t84 = (v5727 >> 0x3c)
   t85 = (v5736 >> 0x20)
   t86 = (v5738 >> (zext<64>(extract<7:0>(v5729)) & 0x3f))
   t87 = (v5752 ^ v5705)
   t88 = (v5745 ^ v5723)
   t89 = (v5761 * v5712)
   t90 = (v5768 ^ v5650)
   t91 = (v5779 ^ v5772)
   t92 = (v5781 | v5754)
   t93 = (v5797 ^ v5795)
   t94 = (v5799 * v5795)
   t95 = (v5810 >> 0x3c)
   t96 = (v5819 >> 0x20)
   t97 = (v5821 >> (zext<64>(extract<7:0>(v5812)) & 0x3f))
   t98 = (v5828 ^ v5806)
   t99 = (v5835 * v5795)
  t100 = (v5842 ^ v5650)
  t101 = (v5853 ^ v5846)
  t102 = (v5855 | v5788)
  t103 = concat(0x0, ((v5902 == 1) ? 0x1 : 0x0))
  t104 = (v5908 ^ v5906)
  t105 = (v5910 * v5906)
  t106 = (v5921 >> 0x3c)
  t107 = (v5930 >> 0x20)
  t108 = (v5932 >> (zext<64>(extract<7:0>(v5923)) & 0x3f))
  t109 = zext<?>(v5963)
  t110 = (v5939 ^ v5917)
  t111 = (v5982 * v5906)
  t112 = (v5989 ^ v5650)
  t113 = (v6011 - v4982)
  t114 = (v6013 - v5289)
  t115 = (v6029 - v5564)
  t116 = (v6037 - v5886)
  t117 = (v6053 + v6045)
  t118 = (v4982 + v6063)
  t119 = (v6065 + v5568)
  t120 = (v6073 + v5564)
  t121 = (v6081 + v5886)
  t122 = (v6097 + v6089)
  t123 = (v6055 * v5964)
  t124 = (v6099 + v6107)
  t125 = zext<?>(v6130)
  t126 = zext<?>(v6133)
  t127 = (v6134 + v6134)
  t128 = (v6149 + v5593)
  t129 = (v6151 - v6141)
  t130 = (v6153 & v6163)
  t131 = (v6172 >> 0x23)
  t132 = (v6181 >> 0x22)
  t133 = zext<?>(v6190)
  t134 = zext<?>(v6206)
  t135 = (v6155 & v6163)
  t136 = zext<?>(v6230)
  t137 = zext<?>(v6239)
  t138 = (v6240 << 0x23)
  t139 = (v6248 | v6215)
  t140 = (v6264 & v5593)
  t141 = (v6266 + v6266)
  t142 = (v6262 + v5593)
  t143 = (v6281 - v6273)
  t144 = (v5593 >> 0x24)
  t145 = (v6304 >> 0x24)
  t146 = zext<?>(v6313)
  t147 = (v6321 | v6323)
  t148 = (v6332 - v6255)
  t149 = (v6325 * v6334)
  t150 = (v6255 + v6342)
  t151 = (v6354 & v6356)
  t152 = (v6285 & v6356)
  t153 = (v6283 >> 0x25)
  t154 = (v6295 >> 0x25)
  t155 = zext<?>(v6394)
  t156 = (v6287 & v6356)
  t157 = zext<?>(v6418)
  t158 = (v6419 << 0x25)
  t159 = (v6403 - v6346)
  t160 = (v6434 + v6427)
  t161 = (v6537 * v4882)
  t162 = (v6531 - v6545)
  t163 = (v6568 + v6560)
  t164 = (v6560 - v6580)
  t165 = (v6592 + v6584)
  t166 = (v6625 + v6617)
  t167 = (v6342 + v6646)
  t168 = (v6334 - v6650)
  t169 = (v6666 - v6346)
  t170 = (v6346 + v6646)
  t171 = (v6668 - v6646)
  t172 = (v6676 + v6694)
  t173 = (v6684 - v6694)
  t174 = (v6658 - v6694)
  t175 = (v6698 + v6724)
  t176 = (v6736 - v6724)
  t177 = (v6738 * v6746)
  t178 = (v6748 + v6728)
  t179 = (v6819 * v6808)
  t180 = (v6827 + v6817)
  t181 = (v6866 | v6746)
  t182 = (v6880 | v4882)
  t183 = (v6887 | v6639)
  t184 = (v6901 * v6894)
  t185 = (v6907 + v6903)
  t186 = (v6909 * v3480)
  t187 = (v6932 * v6894)
  t188 = (v6938 + v6934)
  t189 = (v6940 * v3493)
  t190 = (v6963 * v6894)
  t191 = (v6969 + v6965)
  t192 = (v6971 * v3506)
  t193 = (v7003 | v6746)
  t194 = (v7012 | v6639)
  t195 = (v7019 * v7030)
  t196 = (v6497 + v5993)
  t197 = (v7061 - v6525)
  t198 = (v7077 + v7069)
  t199 = (v7079 * v6746)
  t200 = (v7097 + v7105)
  t201 = (v6617 - v6635)
  t202 = (v7176 + v7168)
  t203 = (v7168 - v7186)
  t204 = (v7190 + v7198)
  t205 = (v7200 * v6746)
  t206 = (v7212 + v6545)
  t207 = (v7220 + v6580)
  t208 = (v7236 + v6635)
  t209 = (v7244 + v7186)
  t210 = (v7252 + v7208)
  t211 = (v7268 + v7260)
  t212 = (v7270 + v6111)
  t213 = extract<63:56>(v2048)
  t214 = extract<55:48>(v2048)
  t215 = extract<47:40>(v2048)
  t216 = extract<39:32>(v2048)
  t217 = extract<31:24>(v2048)
  t218 = extract<23:16>(v2048)
  t219 = extract<15:8>(v2048)
  t220 = extract<63:56>(v2050)
  t221 = extract<55:48>(v2050)
  t222 = extract<47:40>(v2050)
  t223 = extract<39:32>(v2050)
  t224 = extract<31:24>(v2050)
  t225 = extract<23:16>(v2050)
  t226 = extract<15:8>(v2050)
  t227 = extract<63:56>(v2054)
  t228 = extract<55:48>(v2054)
  t229 = extract<47:40>(v2054)
  t230 = extract<39:32>(v2054)
  t231 = extract<31:24>(v2054)
  t232 = extract<23:16>(v2054)
  t233 = extract<15:8>(v2054)
  t234 = extract<63:56>(v2058)
  t235 = extract<55:48>(v2058)
  t236 = extract<47:40>(v2058)
  t237 = extract<39:32>(v2058)
  t238 = extract<31:24>(v2058)
  t239 = extract<23:16>(v2058)
  t240 = extract<15:8>(v2058)
  t241 = extract<63:56>(v2056)
  t242 = extract<55:48>(v2056)
  t243 = extract<47:40>(v2056)
  t244 = extract<39:32>(v2056)
  t245 = extract<31:24>(v2056)
  t246 = extract<23:16>(v2056)
  t247 = extract<15:8>(v2056)
  t248 = extract<63:56>(v2051)
  t249 = extract<55:48>(v2051)
  t250 = extract<47:40>(v2051)
  t251 = extract<39:32>(v2051)
  t252 = extract<31:24>(v2051)
  t253 = extract<23:16>(v2051)
  t254 = extract<15:8>(v2051)
  t255 = extract<63:56>(v2053)
  t256 = extract<55:48>(v2053)
  t257 = extract<47:40>(v2053)
  t258 = extract<39:32>(v2053)
  t259 = extract<31:24>(v2053)
  t260 = extract<23:16>(v2053)
  t261 = extract<15:8>(v2053)
  t262 = extract<63:56>(v2055)
  t263 = extract<55:48>(v2055)
  t264 = extract<47:40>(v2055)
  t265 = extract<39:32>(v2055)
  t266 = extract<31:24>(v2055)
  t267 = extract<23:16>(v2055)
  t268 = extract<15:8>(v2055)
  t269 = extract<63:56>(v2057)
  t270 = extract<55:48>(v2057)
  t271 = extract<47:40>(v2057)
  t272 = extract<39:32>(v2057)
  t273 = extract<31:24>(v2057)
  t274 = extract<23:16>(v2057)
  t275 = extract<15:8>(v2057)
  t276 = extract<63:56>(v2403)
  t277 = extract<55:48>(v2403)
  t278 = extract<47:40>(v2403)
  t279 = extract<39:32>(v2403)
  t280 = extract<31:24>(v2403)
  t281 = extract<23:16>(v2403)
  t282 = extract<15:8>(v2403)
  t283 = extract<63:56>(v2059)
  t284 = extract<55:48>(v2059)
  t285 = extract<47:40>(v2059)
  t286 = extract<39:32>(v2059)
  t287 = extract<31:24>(v2059)
  t288 = extract<23:16>(v2059)
  t289 = extract<15:8>(v2059)
  t290 = extract<63:56>(v2049)
  t291 = extract<55:48>(v2049)
  t292 = extract<47:40>(v2049)
  t293 = extract<39:32>(v2049)
  t294 = extract<31:24>(v2049)
  t295 = extract<23:16>(v2049)
  t296 = extract<15:8>(v2049)
  t297 = extract<63:56>(v2805)
  t298 = extract<55:48>(v2805)
  t299 = extract<47:40>(v2805)
  t300 = extract<39:32>(v2805)
  t301 = extract<31:24>(v2805)
  t302 = extract<23:16>(v2805)
  t303 = extract<15:8>(v2805)
  t304 = (v2831 - 0x8)
  t305 = (extract<31:0>(v2822) + zext<?>(v2840))
  t306 = extract<63:56>(v3428)
  t307 = extract<55:48>(v3428)
  t308 = extract<47:40>(v3428)
  t309 = extract<39:32>(v3428)
  t310 = extract<31:24>(v3428)
  t311 = extract<23:16>(v3428)
  t312 = extract<15:8>(v3428)
  t313 = extract<63:56>(v3454)
  t314 = extract<55:48>(v3454)
  t315 = extract<47:40>(v3454)
  t316 = extract<39:32>(v3454)
  t317 = extract<31:24>(v3454)
  t318 = extract<23:16>(v3454)
  t319 = extract<15:8>(v3454)
  t320 = extract<63:56>(v3480)
  t321 = extract<55:48>(v3480)
  t322 = extract<47:40>(v3480)
  t323 = extract<39:32>(v3480)
  t324 = extract<31:24>(v3480)
  t325 = extract<23:16>(v3480)
  t326 = extract<15:8>(v3480)
  t327 = extract<63:56>(v3493)
  t328 = extract<55:48>(v3493)
  t329 = extract<47:40>(v3493)
  t330 = extract<39:32>(v3493)
  t331 = extract<31:24>(v3493)
  t332 = extract<23:16>(v3493)
  t333 = extract<15:8>(v3493)
  t334 = extract<63:56>(v3506)
  t335 = extract<55:48>(v3506)
  t336 = extract<47:40>(v3506)
  t337 = extract<39:32>(v3506)
  t338 = extract<31:24>(v3506)
  t339 = extract<23:16>(v3506)
  t340 = extract<15:8>(v3506)
  t341 = extract<63:56>(v3519)
  t342 = extract<55:48>(v3519)
  t343 = extract<47:40>(v3519)
  t344 = extract<39:32>(v3519)
  t345 = extract<31:24>(v3519)
  t346 = extract<23:16>(v3519)
  t347 = extract<15:8>(v3519)
  t348 = (v4860 - v4867)
  t349 = (extract<31:0>(v4879) & extract<31:0>(v4807))
  t350 = extract<63:56>(v4882)
  t351 = extract<55:48>(v4882)
  t352 = extract<47:40>(v4882)
  t353 = extract<39:32>(v4882)
  t354 = extract<31:24>(v4881)
  t355 = extract<23:16>(v4881)
  t356 = extract<15:8>(v4881)
  t357 = extract<63:56>(v5289)
  t358 = extract<55:48>(v5289)
  t359 = extract<47:40>(v5289)
  t360 = extract<39:32>(v5289)
  t361 = extract<31:24>(v5289)
  t362 = extract<23:16>(v5289)
  t363 = extract<15:8>(v5289)
  t364 = extract<63:56>(v5568)
  t365 = extract<55:48>(v5568)
  t366 = extract<47:40>(v5568)
  t367 = extract<39:32>(v5568)
  t368 = extract<31:24>(v5568)
  t369 = extract<23:16>(v5568)
  t370 = extract<15:8>(v5568)
  t371 = (extract<31:0>(v5904) & 0x1)
  t372 = extract<63:56>(v5964)
  t373 = extract<55:48>(v5964)
  t374 = extract<47:40>(v5964)
  t375 = extract<39:32>(v5964)
  t376 = extract<31:24>(v5963)
  t377 = extract<23:16>(v5963)
  t378 = extract<15:8>(v5963)
  t379 = extract<63:56>(v5993)
  t380 = extract<55:48>(v5993)
  t381 = extract<47:40>(v5993)
  t382 = extract<39:32>(v5993)
  t383 = extract<31:24>(v5993)
  t384 = extract<23:16>(v5993)
  t385 = extract<15:8>(v5993)
  t386 = extract<63:56>(v6111)
  t387 = extract<55:48>(v6111)
  t388 = extract<47:40>(v6111)
  t389 = extract<39:32>(v6111)
  t390 = extract<31:24>(v6111)
  t391 = extract<23:16>(v6111)
  t392 = extract<15:8>(v6111)
  t393 = extract<31:0>(v5593)
  t394 = (v6130 & 0xd0a0a64a)
  t395 = (extract<31:0>(v6183) & 0x1d1e5659)
  t396 = (v6165 - v6149)
  t397 = (extract<31:0>(v6174) + zext<?>(v6200))
  t398 = (v6165 - v6215)
  t399 = (v6206 - (v6190 + zext<?>(v6224)))
  t400 = (v6230 + 0xe8f2b2c)
  t401 = (extract<31:0>(v6306) & extract<31:0>(v6297))
  t402 = (v6365 - v6358)
  t403 = ((extract<31:0>(v6379) + extract<31:0>(v6372)) + zext<?>(v6388))
  t404 = (v6365 - v6403)
  t405 = (v6394 - (v6313 + zext<?>(v6412)))
  t406 = extract<63:56>(v6545)
  t407 = extract<55:48>(v6545)
  t408 = extract<47:40>(v6545)
  t409 = extract<39:32>(v6545)
  t410 = extract<31:24>(v6545)
  t411 = extract<23:16>(v6545)
  t412 = extract<15:8>(v6545)
  t413 = extract<63:56>(v6762)
  t414 = extract<55:48>(v6762)
  t415 = extract<47:40>(v6762)
  t416 = extract<39:32>(v6762)
  t417 = extract<31:24>(v6762)
  t418 = extract<23:16>(v6762)
  t419 = extract<15:8>(v6762)
  t420 = extract<63:56>(v6752)
  t421 = extract<55:48>(v6752)
  t422 = extract<47:40>(v6752)
  t423 = extract<39:32>(v6752)
  t424 = extract<31:24>(v6752)
  t425 = extract<23:16>(v6752)
  t426 = extract<15:8>(v6752)
  t427 = extract<63:56>(v6831)
  t428 = extract<55:48>(v6831)
  t429 = extract<47:40>(v6831)
  t430 = extract<39:32>(v6831)
  t431 = extract<31:24>(v6831)
  t432 = extract<23:16>(v6831)
  t433 = extract<15:8>(v6831)
  t434 = extract<63:56>(v6917)
  t435 = extract<55:48>(v6917)
  t436 = extract<47:40>(v6917)
  t437 = extract<39:32>(v6917)
  t438 = extract<31:24>(v6917)
  t439 = extract<23:16>(v6917)
  t440 = extract<15:8>(v6917)
  t441 = extract<63:56>(v6948)
  t442 = extract<55:48>(v6948)
  t443 = extract<47:40>(v6948)
  t444 = extract<39:32>(v6948)
  t445 = extract<31:24>(v6948)
  t446 = extract<23:16>(v6948)
  t447 = extract<15:8>(v6948)
  t448 = extract<63:56>(v6979)
  t449 = extract<55:48>(v6979)
  t450 = extract<47:40>(v6979)
  t451 = extract<39:32>(v6979)
  t452 = extract<31:24>(v6979)
  t453 = extract<23:16>(v6979)
  t454 = extract<15:8>(v6979)
  t455 = extract<63:56>(v7042)
  t456 = extract<55:48>(v7042)
  t457 = extract<47:40>(v7042)
  t458 = extract<39:32>(v7042)
  t459 = extract<31:24>(v7042)
  t460 = extract<23:16>(v7042)
  t461 = extract<15:8>(v7042)
  t462 = extract<63:56>(v7109)
  t463 = extract<55:48>(v7109)
  t464 = extract<47:40>(v7109)
  t465 = extract<39:32>(v7109)
  t466 = extract<31:24>(v7109)
  t467 = extract<23:16>(v7109)
  t468 = extract<15:8>(v7109)
  t469 = extract<7:0>(v7346)
  t470 = (0x2 * extract<7:0>(v7346))
  t471 = (0x3 * extract<7:0>(v7346))
  t472 = (0x4 * extract<7:0>(v7346))
  t473 = (0x5 * extract<7:0>(v7346))
  t474 = (0x6 * extract<7:0>(v7346))
  t475 = (0x7 * extract<7:0>(v7346))
  t476 = (0x8 * extract<7:0>(v7346))
  t477 = (0x9 * extract<7:0>(v7346))
  t478 = (0xa * extract<7:0>(v7346))
  t479 = (0xb * extract<7:0>(v7346))
  t480 = (0xc * extract<7:0>(v7346))
  t481 = (0xd * extract<7:0>(v7346))
  t482 = (0xe * extract<7:0>(v7346))
  t483 = (0xf * extract<7:0>(v7346))
  t484 = (0x10 * extract<7:0>(v7346))
  t485 = (0x11 * extract<7:0>(v7346))
  t486 = (0x12 * extract<7:0>(v7346))
  t487 = (0x13 * extract<7:0>(v7346))
  t488 = (0x14 * extract<7:0>(v7346))
  t489 = (0x15 * extract<7:0>(v7346))
  t490 = (0x16 * extract<7:0>(v7346))
  t491 = (0x17 * extract<7:0>(v7346))
  t492 = (0x18 * extract<7:0>(v7346))
  t493 = (0x19 * extract<7:0>(v7346))
  t494 = (0x1a * extract<7:0>(v7346))
  t495 = (0x1b * extract<7:0>(v7346))
  t496 = (0x1c * extract<7:0>(v7346))
  t497 = (0x1d * extract<7:0>(v7346))
  t498 = (0x1e * extract<7:0>(v7346))
  t499 = (0x1f * extract<7:0>(v7346))
  t500 = (0x20 * extract<7:0>(v7346))
  t501 = (0x21 * extract<7:0>(v7346))
  t502 = (0x22 * extract<7:0>(v7346))
  t503 = (0x23 * extract<7:0>(v7346))
  t504 = (0x24 * extract<7:0>(v7346))
  t505 = (0x25 * extract<7:0>(v7346))
  t506 = (0x26 * extract<7:0>(v7346))
  t507 = (0x27 * extract<7:0>(v7346))
  t508 = (0x28 * extract<7:0>(v7346))
  t509 = (0x29 * extract<7:0>(v7346))
  t510 = (0x2a * extract<7:0>(v7346))
  t511 = (0x2b * extract<7:0>(v7346))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141820cfd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ba2201: mov rbp, rsp
    rbp = v2770;

    // 0x141ba220b: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141ba2217: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x141ba2223: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141ba222b: lea rcx, [r8 + 8]
    rcx = t1;

    // 0x141ba222f: shr r8, 0x25
    r8 = t2;

    // 0x141ba223d: and rcx, rax
    rcx = t3;

    // 0x141ba2244: adc r8d, 0
    r8 = t4;

    // 0x141ba2248: shl r8, 0x25
    r8 = t5;

    // 0x141ba224c: or r8, rcx
    r8 = t6;

    // 0x141ba22b1: mov rcx, rdx
    rcx = v2987;

    // 0x141ba22b4: or rcx, rax
    rcx = v2916;

    // 0x141ba22be: sub rdi, r8
    rdi = t7;

    // 0x141ba22c1: imul rdi, rcx
    rdi = v3011;

    // 0x141ba22e0: mov rcx, r9
    rcx = v3045;

    // 0x141ba22f3: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141ba230f: mov r11, rax
    r11 = v3086;

    // 0x141ba2312: xor r11, r10
    r11 = v3088;

    // 0x141ba2319: mov rcx, r11
    rcx = v3099;

    // 0x141ba2320: mov rdx, r11
    rdx = v3099;

    // 0x141ba2337: mov r15, rax
    r15 = v3086;

    // 0x141ba233a: xor r15, r14
    r15 = v3135;

    // 0x141ba2341: mov rcx, r15
    rcx = v3146;

    // 0x141ba2348: mov r13, r15
    r13 = v3146;

    // 0x141ba2383: mov r14, rax
    r14 = v3086;

    // 0x141ba238a: xor r14, rdx
    r14 = v3226;

    // 0x141ba2391: mov rcx, r14
    rcx = v3248;

    // 0x141ba2398: mov r15, r14
    r15 = v3248;

    // 0x141ba23c7: or rcx, r10
    rcx = v3206;

    // 0x141ba23d7: mov r14, rax
    r14 = v3086;

    // 0x141ba23da: xor r14, r10
    r14 = v3340;

    // 0x141ba23e1: mov rcx, r14
    rcx = v3351;

    // 0x141ba23e8: mov r15, r14
    r15 = v3351;

    // 0x141ba240c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141ba2414: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141ba2426: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141ba2435: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141ba2444: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141ba2450: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141ba245f: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141ba246e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141ba24c2: mov r9, rsi
    r9 = v3532;

    // 0x141ba24c5: xor r9, rdx
    r9 = v3596;

    // 0x141ba24cc: mov rcx, r9
    rcx = v3607;

    // 0x141ba24d3: mov rax, r9
    rax = v3607;

    // 0x141ba24e7: mov r14, rsi
    r14 = v3532;

    // 0x141ba24ea: xor r14, r10
    r14 = v3636;

    // 0x141ba24f1: mov rcx, r14
    rcx = v3647;

    // 0x141ba24f8: mov r15, r14
    r15 = v3647;

    // 0x141ba24ff: shr r15, cl
    r15 = v3662;

    // 0x141ba2531: mov r10, rsi
    r10 = v3532;

    // 0x141ba2534: xor r10, rdx
    r10 = v3714;

    // 0x141ba253b: mov rcx, r10
    rcx = v3736;

    // 0x141ba2542: mov r14, r10
    r14 = v3736;

    // 0x141ba2567: imul rbx, qword ptr [rbp - 0x30]
    rbx = v3065;

    // 0x141ba256e: or rcx, r9
    rcx = v3707;

    // 0x141ba257e: xor rsi, r9
    rsi = v3823;

    // 0x141ba2585: mov rcx, rsi
    rcx = v3832;

    // 0x141ba258c: mov r14, rsi
    r14 = v3832;

    // 0x141ba25cf: imul r11, rax
    r11 = v3588;

    // 0x141ba25e5: mov rax, qword ptr [rbp - 0x28]
    rax = v2818;

    // 0x141ba25ef: sub rdx, rcx
    rdx = v3964;

    // 0x141ba2603: add rbx, rcx
    rbx = v3990;

    // 0x141ba2606: imul rsi, qword ptr [rbp - 0x10]
    rsi = v3982;

    // 0x141ba261c: mov rcx, rax
    rcx = v3955;

    // 0x141ba2644: mov r11, qword ptr [rbp - 0x88]
    r11 = v3073;

    // 0x141ba264b: mov rdi, r11
    rdi = v4069;

    // 0x141ba2651: mov rcx, r11
    rcx = v4069;

    // 0x141ba2666: mov rsi, r12
    rsi = v4107;

    // 0x141ba2674: mov r15, rdx
    r15 = v4120;

    // 0x141ba2682: add r15, rbx
    r15 = v4133;

    // 0x141ba2685: mov r14, r15
    r14 = v4137;

    // 0x141ba2688: add r15, rsi
    r15 = v4113;

    // 0x141ba2698: add rax, rax
    rax = v4157;

    // 0x141ba26a5: add rsi, r15
    rsi = v4172;

    // 0x141ba26a8: mov r9, rsi
    r9 = v4174;

    // 0x141ba26ab: sub rsi, rax
    rsi = v4174;

    // 0x141ba26d3: mov r12, qword ptr [rbp - 8]
    r12 = v2946;

    // 0x141ba26d7: imul r10, r12
    r10 = v4059;

    // 0x141ba26fb: mov r11, rax
    r11 = v4272;

    // 0x141ba2750: mov rax, r11
    rax = v4428;

    // 0x141ba2770: mov rdi, rax
    rdi = v4484;

    // 0x141ba277d: mov r8, qword ptr [rbp - 0x18]
    r8 = v3086;

    // 0x141ba2781: xor r8, rax
    r8 = v4494;

    // 0x141ba2788: mov rcx, r8
    rcx = v4505;

    // 0x141ba278f: mov rsi, r8
    rsi = v4505;

    // 0x141ba2799: imul rdx, qword ptr [rbp - 0x10]
    rdx = v4474;

    // 0x141ba27ac: mov r8, rsi
    r8 = v4564;

    // 0x141ba27b9: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2805;

    // 0x141ba27bd: mov rsi, rdi
    rsi = v4572;

    // 0x141ba27c0: xor rsi, rdx
    rsi = t8;

    // 0x141ba27c3: imul rsi, rdx
    rsi = t9;

    // 0x141ba27c7: mov rcx, rsi
    rcx = v4583;

    // 0x141ba27ca: shr rcx, 0x3c
    rcx = t10;

    // 0x141ba27ce: mov rax, rsi
    rax = v4583;

    // 0x141ba27d1: shr rax, 0x20
    rax = t11;

    // 0x141ba27d5: shr rax, cl
    rax = t12;

    // 0x141ba27db: mov r9, r8
    r9 = v4612;

    // 0x141ba27e5: xor rax, rsi
    rax = t13;

    // 0x141ba27e8: imul rax, rdx
    rax = t14;

    // 0x141ba27f6: mov rsi, rdi
    rsi = v4572;

    // 0x141ba27f9: mov r10, rdi
    r10 = v4572;

    // 0x141ba27fc: xor rsi, rdx
    rsi = t15;

    // 0x141ba27ff: imul rsi, rdx
    rsi = t16;

    // 0x141ba2803: mov rcx, rsi
    rcx = v4656;

    // 0x141ba2806: shr rcx, 0x3c
    rcx = t17;

    // 0x141ba280a: mov r8, rsi
    r8 = v4656;

    // 0x141ba280d: shr r8, 0x20
    r8 = t18;

    // 0x141ba2811: shr r8, cl
    r8 = t19;

    // 0x141ba2814: xor r8, rsi
    r8 = t20;

    // 0x141ba2817: imul r8, rdx
    r8 = t21;

    // 0x141ba281b: xor r8, rax
    r8 = t22;

    // 0x141ba2828: xor rdi, r8
    rdi = t23;

    // 0x141ba2835: mov rsi, r10
    rsi = v4647;

    // 0x141ba2838: xor rsi, rdx
    rsi = t24;

    // 0x141ba283b: imul rsi, rdx
    rsi = t25;

    // 0x141ba283f: mov rcx, rsi
    rcx = v4723;

    // 0x141ba2842: shr rcx, 0x3c
    rcx = t26;

    // 0x141ba2846: mov r8, rsi
    r8 = v4723;

    // 0x141ba2849: shr r8, 0x20
    r8 = t27;

    // 0x141ba284d: shr r8, cl
    r8 = t28;

    // 0x141ba2850: xor r8, rsi
    r8 = t29;

    // 0x141ba2853: imul r8, rdx
    r8 = t30;

    // 0x141ba2857: xor r8, rax
    r8 = t31;

    // 0x141ba2864: xor rcx, r8
    rcx = t32;

    // 0x141ba2874: imul rsi, qword ptr [rbp - 0x30]
    rsi = v4781;

    // 0x141ba287b: or rcx, rdi
    rcx = t33;

    // 0x141ba287e: sete dl
    rdx = t34;

    // 0x141ba288b: mov r8, r10
    r8 = v4647;

    // 0x141ba288e: xor r8, rdi
    r8 = t35;

    // 0x141ba2891: imul r8, rdi
    r8 = t36;

    // 0x141ba2895: mov rcx, r8
    rcx = v4820;

    // 0x141ba2898: shr rcx, 0x3c
    rcx = t37;

    // 0x141ba289c: mov r9, r8
    r9 = v4820;

    // 0x141ba289f: shr r9, 0x20
    r9 = t38;

    // 0x141ba28a3: shr r9, cl
    r9 = t39;

    // 0x141ba28a6: xor r9, r8
    r9 = t40;

    // 0x141ba28a9: imul r9, rdi
    r9 = t41;

    // 0x141ba28ad: xor r9, rax
    r9 = t42;

    // 0x141ba28c2: sete cl
    rcx = t43;

    // 0x141ba28c5: and ecx, edx
    rcx = t44;

    // 0x141ba28c7: mov r9, rcx
    r9 = v4882;

    // 0x141ba28d8: mov rdi, r10
    rdi = v4647;

    // 0x141ba28db: xor rdi, rdx
    rdi = t45;

    // 0x141ba28de: imul rdi, rdx
    rdi = t46;

    // 0x141ba28e2: mov rcx, rdi
    rcx = v4913;

    // 0x141ba28e5: shr rcx, 0x3c
    rcx = t47;

    // 0x141ba28e9: mov r8, rdi
    r8 = v4913;

    // 0x141ba28ec: shr r8, 0x20
    r8 = t48;

    // 0x141ba28f0: shr r8, cl
    r8 = t49;

    // 0x141ba28f3: xor r8, rdi
    r8 = t50;

    // 0x141ba28f6: imul r8, rdx
    r8 = t51;

    // 0x141ba28fa: xor r8, rax
    r8 = t52;

    // 0x141ba28fd: sub r8, rsi
    r8 = t53;

    // 0x141ba290a: add rdx, r8
    rdx = t54;

    // 0x141ba290d: imul rdx, r9
    rdx = t55;

    // 0x141ba2911: add rdx, rsi
    rdx = t56;

    // 0x141ba291e: mov r10, qword ptr [rbp - 0x40]
    r10 = v3441;

    // 0x141ba2922: mov rdi, r10
    rdi = v4992;

    // 0x141ba292c: mov rcx, rdi
    rcx = v5003;

    // 0x141ba2933: mov rax, rdi
    rax = v5003;

    // 0x141ba294a: mov r9, r10
    r9 = v4992;

    // 0x141ba2954: mov rcx, r9
    rcx = v5050;

    // 0x141ba295b: mov rdi, r9
    rdi = v5050;

    // 0x141ba297d: mov r8, r10
    r8 = v4992;

    // 0x141ba2987: mov rcx, r8
    rcx = v5112;

    // 0x141ba298e: mov r9, r8
    r9 = v5112;

    // 0x141ba29c9: mov r8, r10
    r8 = v4992;

    // 0x141ba29d3: mov rcx, r8
    rcx = v5195;

    // 0x141ba29da: mov r9, r8
    r9 = v5195;

    // 0x141ba29fb: mov r14, qword ptr [rbp - 0x28]
    r14 = v2818;

    // 0x141ba2a02: mov r9, r12
    r9 = v4257;

    // 0x141ba2a16: sub r8, rdx
    r8 = t57;

    // 0x141ba2a19: imul r8, rdi
    r8 = v5277;

    // 0x141ba2a1d: mov rbx, r8
    rbx = v5285;

    // 0x141ba2a29: mov r11, rdi
    r11 = v5305;

    // 0x141ba2a36: mov rdi, r10
    rdi = v4992;

    // 0x141ba2a40: mov rcx, rdi
    rcx = v5320;

    // 0x141ba2a47: mov r10, rdi
    r10 = v5320;

    // 0x141ba2a5f: mov rax, r10
    rax = v5360;

    // 0x141ba2a62: sub rax, rdx
    rax = t58;

    // 0x141ba2a65: sub rax, r8
    rax = t59;

    // 0x141ba2a72: add r8, rax
    r8 = t60;

    // 0x141ba2a7f: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3532;

    // 0x141ba2a86: xor rsi, rax
    rsi = v5406;

    // 0x141ba2a8d: mov rcx, rsi
    rcx = v5417;

    // 0x141ba2a94: mov r10, rsi
    r10 = v5417;

    // 0x141ba2aa8: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3893;

    // 0x141ba2ac6: mov rax, r10
    rax = v5495;

    // 0x141ba2ac9: sub rax, rdx
    rax = t61;

    // 0x141ba2ad3: sub rax, rbx
    rax = t62;

    // 0x141ba2ad6: sub rax, r8
    rax = v5538;

    // 0x141ba2ae3: add r9, rax
    r9 = t63;

    // 0x141ba2ae6: imul r9, rcx
    r9 = v5556;

    // 0x141ba2aea: lea rax, [rbx + r8]
    rax = v5289;

    // 0x141ba2af5: lea r11, [rax + rdx]
    r11 = t64;

    // 0x141ba2af9: add r11, r9
    r11 = t65;

    // 0x141ba2b06: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3454;

    // 0x141ba2b0d: mov r15, r13
    r15 = v5593;

    // 0x141ba2b10: xor r15, rbx
    r15 = t66;

    // 0x141ba2b13: imul r15, rbx
    r15 = t67;

    // 0x141ba2b17: mov rcx, r15
    rcx = v5604;

    // 0x141ba2b1a: shr rcx, 0x3c
    rcx = t68;

    // 0x141ba2b1e: mov rax, r15
    rax = v5604;

    // 0x141ba2b21: shr rax, 0x20
    rax = t69;

    // 0x141ba2b25: shr rax, cl
    rax = t70;

    // 0x141ba2b32: sub rdi, r11
    rdi = t71;

    // 0x141ba2b35: xor rax, r15
    rax = t72;

    // 0x141ba2b38: imul rax, rbx
    rax = t73;

    // 0x141ba2b46: mov r15, r13
    r15 = v5593;

    // 0x141ba2b49: xor r15, rbx
    r15 = t74;

    // 0x141ba2b4c: imul r15, rbx
    r15 = t75;

    // 0x141ba2b50: mov rcx, r15
    rcx = v5665;

    // 0x141ba2b53: shr rcx, 0x3c
    rcx = t76;

    // 0x141ba2b57: mov r11, r15
    r11 = v5665;

    // 0x141ba2b5a: shr r11, 0x20
    r11 = t77;

    // 0x141ba2b5e: shr r11, cl
    r11 = t78;

    // 0x141ba2b61: xor r11, r15
    r11 = t79;

    // 0x141ba2b64: imul r11, rbx
    r11 = t80;

    // 0x141ba2b68: xor r11, rax
    r11 = t81;

    // 0x141ba2b75: mov r15, r13
    r15 = v5593;

    // 0x141ba2b78: xor r15, rbx
    r15 = t82;

    // 0x141ba2b7b: imul r15, rbx
    r15 = t83;

    // 0x141ba2b7f: mov rcx, r15
    rcx = v5723;

    // 0x141ba2b82: shr rcx, 0x3c
    rcx = t84;

    // 0x141ba2b86: mov r12, r15
    r12 = v5723;

    // 0x141ba2b89: shr r12, 0x20
    r12 = t85;

    // 0x141ba2b8d: shr r12, cl
    r12 = t86;

    // 0x141ba2b9a: xor rcx, r11
    rcx = t87;

    // 0x141ba2b9d: xor r12, r15
    r12 = t88;

    // 0x141ba2ba0: imul r12, rbx
    r12 = t89;

    // 0x141ba2ba4: xor r12, rax
    r12 = t90;

    // 0x141ba2bb1: xor r11, r12
    r11 = t91;

    // 0x141ba2bb4: or r11, rcx
    r11 = t92;

    // 0x141ba2bc1: mov r15, r13
    r15 = v5593;

    // 0x141ba2bc4: xor r15, rbx
    r15 = t93;

    // 0x141ba2bc7: imul r15, rbx
    r15 = t94;

    // 0x141ba2bcb: mov rcx, r15
    rcx = v5806;

    // 0x141ba2bce: shr rcx, 0x3c
    rcx = t95;

    // 0x141ba2bd2: mov r12, r15
    r12 = v5806;

    // 0x141ba2bd5: shr r12, 0x20
    r12 = t96;

    // 0x141ba2bd9: shr r12, cl
    r12 = t97;

    // 0x141ba2bdc: xor r12, r15
    r12 = t98;

    // 0x141ba2bdf: imul r12, rbx
    r12 = t99;

    // 0x141ba2be3: xor r12, rax
    r12 = t100;

    // 0x141ba2bf0: xor rcx, r12
    rcx = t101;

    // 0x141ba2bf3: mov r15, qword ptr [rbp - 0x10]
    r15 = v2916;

    // 0x141ba2c05: imul rdi, r10
    rdi = v5635;

    // 0x141ba2c0b: or rcx, r11
    rcx = t102;

    // 0x141ba2c0e: sete sil
    rsi = t103;

    // 0x141ba2c1c: mov rbx, r13
    rbx = v5593;

    // 0x141ba2c1f: xor rbx, r11
    rbx = t104;

    // 0x141ba2c22: imul rbx, r11
    rbx = t105;

    // 0x141ba2c26: mov rcx, rbx
    rcx = v5917;

    // 0x141ba2c29: shr rcx, 0x3c
    rcx = t106;

    // 0x141ba2c2d: mov r12, rbx
    r12 = v5917;

    // 0x141ba2c30: shr r12, 0x20
    r12 = t107;

    // 0x141ba2c34: shr r12, cl
    r12 = t108;

    // 0x141ba2c41: mov r14, qword ptr [rbp - 0x50]
    r14 = v4010;

    // 0x141ba2c45: mov r10, qword ptr [rbp - 0x38]
    r10 = v4538;

    // 0x141ba2c4d: and esi, r15d
    rsi = t109;

    // 0x141ba2c54: xor r12, rbx
    r12 = t110;

    // 0x141ba2c57: imul r12, r11
    r12 = t111;

    // 0x141ba2c5b: xor r12, rax
    r12 = t112;

    // 0x141ba2c62: mov rax, r12
    rax = v5993;

    // 0x141ba2c65: sub rax, rdx
    rax = t113;

    // 0x141ba2c68: sub rax, qword ptr [rbp - 0xa0]
    rax = t114;

    // 0x141ba2c6f: sub rax, r8
    rax = v6021;

    // 0x141ba2c72: sub rax, r9
    rax = t115;

    // 0x141ba2c75: sub rax, rdi
    rax = t116;

    // 0x141ba2c82: add rcx, rax
    rcx = t117;

    // 0x141ba2c85: mov r14, qword ptr [rbp - 0x58]
    r14 = v3415;

    // 0x141ba2c89: add rdx, r14
    rdx = t118;

    // 0x141ba2c8c: add rdx, qword ptr [rbp - 0xa8]
    rdx = t119;

    // 0x141ba2c93: add rdx, r9
    rdx = t120;

    // 0x141ba2c96: add rdx, rdi
    rdx = t121;

    // 0x141ba2ca3: add rax, rdx
    rax = t122;

    // 0x141ba2ca6: imul rcx, rsi
    rcx = t123;

    // 0x141ba2caa: add rax, rcx
    rax = t124;

    // 0x141ba2cb1: mov ecx, r13d
    rcx = t125;

    // 0x141ba2cb4: and ecx, 0xd0a0a64a
    rcx = t126;

    // 0x141ba2cba: add rcx, rcx
    rcx = t127;

    // 0x141ba2cc7: lea rax, [rsi + r13]
    rax = t128;

    // 0x141ba2ccb: mov rdi, rax
    rdi = v6151;

    // 0x141ba2cce: sub rax, rcx
    rax = t129;

    // 0x141ba2cdb: and rdi, rcx
    rdi = t130;

    // 0x141ba2cde: mov rdx, r13
    rdx = v5593;

    // 0x141ba2ce1: shr rdx, 0x23
    rdx = t131;

    // 0x141ba2ce5: mov r8, r13
    r8 = v5593;

    // 0x141ba2ce8: shr r8, 0x22
    r8 = t132;

    // 0x141ba2cec: and r8d, 0x1d1e5659
    r8 = t133;

    // 0x141ba2cf6: adc edx, 0
    rdx = t134;

    // 0x141ba2cf9: and rax, rcx
    rax = t135;

    // 0x141ba2cff: sbb edx, r8d
    rdx = t136;

    // 0x141ba2d02: add edx, 0xe8f2b2c
    rdx = t137;

    // 0x141ba2d08: shl rdx, 0x23
    rdx = t138;

    // 0x141ba2d0c: or rdx, rax
    rdx = t139;

    // 0x141ba2d0f: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3480;

    // 0x141ba2d13: mov rax, rcx
    rax = v6262;

    // 0x141ba2d16: and rax, r13
    rax = t140;

    // 0x141ba2d19: add rax, rax
    rax = t141;

    // 0x141ba2d1c: lea r11, [rcx + r13]
    r11 = t142;

    // 0x141ba2d20: mov r8, rcx
    r8 = v6262;

    // 0x141ba2d23: mov rcx, r11
    rcx = v6281;

    // 0x141ba2d26: sub r11, rax
    r11 = t143;

    // 0x141ba2d29: mov rax, r13
    rax = v5593;

    // 0x141ba2d2c: shr r13, 0x24
    r13 = t144;

    // 0x141ba2d30: mov rsi, r8
    rsi = v6283;

    // 0x141ba2d33: shr rsi, 0x24
    rsi = t145;

    // 0x141ba2d37: and esi, r13d
    rsi = t146;

    // 0x141ba2d3a: mov r15, qword ptr [rbp - 0x18]
    r15 = v4882;

    // 0x141ba2d3e: mov r10, qword ptr [rbp - 0x30]
    r10 = v3551;

    // 0x141ba2d42: or r15, r10
    r15 = t147;

    // 0x141ba2d45: mov r12, qword ptr [rbp - 0x60]
    r12 = v3428;

    // 0x141ba2d49: sub r12, rdx
    r12 = t148;

    // 0x141ba2d4c: imul r15, r12
    r15 = t149;

    // 0x141ba2d50: add rdx, r15
    rdx = t150;

    // 0x141ba2d53: mov rdi, r8
    rdi = v6283;

    // 0x141ba2d60: and rdi, rbx
    rdi = t151;

    // 0x141ba2d63: and rcx, rbx
    rcx = t152;

    // 0x141ba2d66: shr r8, 0x25
    r8 = t153;

    // 0x141ba2d6a: shr rax, 0x25
    rax = t154;

    // 0x141ba2d71: adc eax, r8d
    rax = t155;

    // 0x141ba2d74: and r11, rbx
    r11 = t156;

    // 0x141ba2d7a: sbb eax, esi
    rax = t157;

    // 0x141ba2d7c: shl rax, 0x25
    rax = t158;

    // 0x141ba2d80: sub r11, rdx
    r11 = t159;

    // 0x141ba2d83: add r11, rax
    r11 = t160;

    // 0x141ba2d90: mov r8, r14
    r8 = v6063;

    // 0x141ba2d9a: mov rax, qword ptr [rbp - 0xb0]
    rax = v5446;

    // 0x141ba2db6: sub r8, rbx
    r8 = v6452;

    // 0x141ba2dca: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5466;

    // 0x141ba2dce: imul r13, rcx
    r13 = v6515;

    // 0x141ba2ddc: imul rsi, r10
    rsi = v6529;

    // 0x141ba2ded: imul rdi, qword ptr [rbp - 0x18]
    rdi = t161;

    // 0x141ba2df6: sub rsi, rdi
    rsi = t162;

    // 0x141ba2e03: add r14, rsi
    r14 = t163;

    // 0x141ba2e06: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5257;

    // 0x141ba2e0a: imul r14, rdi
    r14 = v6570;

    // 0x141ba2e0e: sub rsi, r14
    rsi = t164;

    // 0x141ba2e1b: add r9, rsi
    r9 = t165;

    // 0x141ba2e26: sub rsi, r9
    rsi = v6584;

    // 0x141ba2e33: add r10, rsi
    r10 = t166;

    // 0x141ba2e36: imul r10, rcx
    r10 = v6627;

    // 0x141ba2e3a: or rcx, rax
    rcx = v6523;

    // 0x141ba2e3d: imul r11, rdi
    r11 = v6442;

    // 0x141ba2e41: add r15, r11
    r15 = t167;

    // 0x141ba2e44: sub r12, r15
    r12 = t168;

    // 0x141ba2e47: mov r15, qword ptr [rbp - 0x78]
    r15 = v2805;

    // 0x141ba2e4b: sub r15, rdx
    r15 = t169;

    // 0x141ba2e4e: add rdx, r11
    rdx = t170;

    // 0x141ba2e51: sub r15, r11
    r15 = t171;

    // 0x141ba2e54: mov r11, r12
    r11 = v6658;

    // 0x141ba2e57: imul r11, rcx
    r11 = v6692;

    // 0x141ba2e5b: add rdx, r11
    rdx = t172;

    // 0x141ba2e5e: sub r15, r11
    r15 = t173;

    // 0x141ba2e61: sub r12, r11
    r12 = t174;

    // 0x141ba2e64: mov rax, qword ptr [rbp - 0x48]
    rax = v5873;

    // 0x141ba2e68: imul r15, rax
    r15 = v6706;

    // 0x141ba2e6c: add rdx, r15
    rdx = t175;

    // 0x141ba2e6f: mov r11, r12
    r11 = v6714;

    // 0x141ba2e72: sub r11, r15
    r11 = t176;

    // 0x141ba2e75: mov r9, qword ptr [rbp - 0x38]
    r9 = v5964;

    // 0x141ba2e79: imul r11, r9
    r11 = t177;

    // 0x141ba2e7d: add r11, rdx
    r11 = t178;

    // 0x141ba2e80: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2673;

    // 0x141ba2e84: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6111;

    // 0x141ba2e8f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2818;

    // 0x141ba2e9b: mov r11, qword ptr [rbp - 0x100]
    r11 = v2886;

    // 0x141ba2ea2: or r11, rdx
    r11 = v6792;

    // 0x141ba2ea5: or r11, r9
    r11 = v6746;

    // 0x141ba2ea8: mov r15, qword ptr [rbp - 0x88]
    r15 = v3073;

    // 0x141ba2eaf: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4428;

    // 0x141ba2eb9: imul r15, r11
    r15 = t179;

    // 0x141ba2ebd: add r15, r12
    r15 = t180;

    // 0x141ba2ec7: mov r11, qword ptr [rbp - 0x20]
    r11 = v5257;

    // 0x141ba2ecb: or r11, rax
    r11 = v6850;

    // 0x141ba2ece: or r11, qword ptr [rbp - 0xf8]
    r11 = v6852;

    // 0x141ba2ed5: or r11, qword ptr [rbp - 0xf0]
    r11 = v6859;

    // 0x141ba2edc: or r11, r9
    r11 = t181;

    // 0x141ba2edf: or r11, qword ptr [rbp - 0xd0]
    r11 = v6873;

    // 0x141ba2ee6: or r11, qword ptr [rbp - 0x18]
    r11 = t182;

    // 0x141ba2eea: or r11, rcx
    r11 = t183;

    // 0x141ba2ef7: imul r15, r11
    r15 = t184;

    // 0x141ba2f05: add r12, r15
    r12 = t185;

    // 0x141ba2f08: imul r12, qword ptr [rbp - 0x80]
    r12 = t186;

    // 0x141ba2f1e: imul r15, r11
    r15 = t187;

    // 0x141ba2f2c: add r12, r15
    r12 = t188;

    // 0x141ba2f2f: imul r12, qword ptr [rbp - 0xd8]
    r12 = t189;

    // 0x141ba2f48: imul r15, r11
    r15 = t190;

    // 0x141ba2f56: add r11, r15
    r11 = t191;

    // 0x141ba2f59: imul r11, qword ptr [rbp - 0xe0]
    r11 = t192;

    // 0x141ba2f68: mov r11, qword ptr [rbp - 0x108]
    r11 = v2987;

    // 0x141ba2f6f: or r11, rdx
    r11 = v6792;

    // 0x141ba2f72: or r11, rax
    r11 = v6722;

    // 0x141ba2f75: mov r15, rax
    r15 = v6722;

    // 0x141ba2f78: or r11, r9
    r11 = t193;

    // 0x141ba2f7b: or r11, rcx
    r11 = t194;

    // 0x141ba2f7e: mov rax, qword ptr [rbp - 0x90]
    rax = v3532;

    // 0x141ba2f85: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3519;

    // 0x141ba2f8c: sub rdx, rax
    rdx = v7028;

    // 0x141ba2f8f: imul r11, rdx
    r11 = t195;

    // 0x141ba2f93: add r11, rax
    r11 = v7038;

    // 0x141ba2f9d: add r8, qword ptr [rbp - 0x50]
    r8 = t196;

    // 0x141ba2fa1: sub r8, r13
    r8 = t197;

    // 0x141ba2fae: add rax, r8
    rax = t198;

    // 0x141ba2fb1: add r13, rbx
    r13 = v6525;

    // 0x141ba2fc1: imul rax, r9
    rax = t199;

    // 0x141ba2fc5: add rcx, rax
    rcx = t200;

    // 0x141ba2fe0: mov rax, qword ptr [rbp - 0x60]
    rax = v6478;

    // 0x141ba2ffc: imul rax, qword ptr [rbp - 0x30]
    rax = v7162;

    // 0x141ba3001: sub rsi, r10
    rsi = t201;

    // 0x141ba300e: add rcx, rsi
    rcx = t202;

    // 0x141ba3011: imul rcx, r15
    rcx = v7178;

    // 0x141ba3015: sub rsi, rcx
    rsi = t203;

    // 0x141ba3022: add rsi, rdx
    rsi = t204;

    // 0x141ba3025: imul rsi, r9
    rsi = t205;

    // 0x141ba3030: add rax, qword ptr [rbp - 8]
    rax = t206;

    // 0x141ba3034: add rax, r14
    rax = t207;

    // 0x141ba3037: add rax, qword ptr [rbp - 0x58]
    rax = v7228;

    // 0x141ba303b: add rax, r10
    rax = t208;

    // 0x141ba303e: add rax, rcx
    rax = t209;

    // 0x141ba3041: add rax, rsi
    rax = t210;

    // 0x141ba304e: add rcx, rax
    rcx = t211;

    // 0x141ba3051: add rcx, qword ptr [rbp - 0x10]
    rcx = t212;

    // 0x141ba3055: mov r12, rdi
    r12 = v6760;

    // 0x141ba305f: pop rbp
    rbp = v2057;

    // 0x1403f70cd: mov rsp, r12
    rsp = v7286;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6752;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rax = v6831;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6917;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6948;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6979;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v7042;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f70dd: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t213;
    *(uint8_t*)0x7fff001fee4e = t214;
    *(uint8_t*)0x7fff001fee4d = t215;
    *(uint8_t*)0x7fff001fee4c = t216;
    *(uint8_t*)0x7fff001fee4b = t217;
    *(uint8_t*)0x7fff001fee4a = t218;
    *(uint8_t*)0x7fff001fee49 = t219;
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
    *(uint8_t*)0x7fff001fee77 = t220;
    *(uint8_t*)0x7fff001fee76 = t221;
    *(uint8_t*)0x7fff001fee75 = t222;
    *(uint8_t*)0x7fff001fee74 = t223;
    *(uint8_t*)0x7fff001fee73 = t224;
    *(uint8_t*)0x7fff001fee72 = t225;
    *(uint8_t*)0x7fff001fee71 = t226;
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
    *(uint8_t*)0x7fff001fee97 = t227;
    *(uint8_t*)0x7fff001fee96 = t228;
    *(uint8_t*)0x7fff001fee95 = t229;
    *(uint8_t*)0x7fff001fee94 = t230;
    *(uint8_t*)0x7fff001fee93 = t231;
    *(uint8_t*)0x7fff001fee92 = t232;
    *(uint8_t*)0x7fff001fee91 = t233;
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
    *(uint8_t*)0x7fff001feecf = t234;
    *(uint8_t*)0x7fff001feece = t235;
    *(uint8_t*)0x7fff001feecd = t236;
    *(uint8_t*)0x7fff001feecc = t237;
    *(uint8_t*)0x7fff001feecb = t238;
    *(uint8_t*)0x7fff001feeca = t239;
    *(uint8_t*)0x7fff001feec9 = t240;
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
    *(uint8_t*)0x7fff001fee27 = t241;
    *(uint8_t*)0x7fff001fee26 = t242;
    *(uint8_t*)0x7fff001fee25 = t243;
    *(uint8_t*)0x7fff001fee24 = t244;
    *(uint8_t*)0x7fff001fee23 = t245;
    *(uint8_t*)0x7fff001fee22 = t246;
    *(uint8_t*)0x7fff001fee21 = t247;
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
    *(uint8_t*)0x7fff001fef2f = t248;
    *(uint8_t*)0x7fff001fef2e = t249;
    *(uint8_t*)0x7fff001fef2d = t250;
    *(uint8_t*)0x7fff001fef2c = t251;
    *(uint8_t*)0x7fff001fef2b = t252;
    *(uint8_t*)0x7fff001fef2a = t253;
    *(uint8_t*)0x7fff001fef29 = t254;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t255;
    *(uint8_t*)0x7fff001fef3e = t256;
    *(uint8_t*)0x7fff001fef3d = t257;
    *(uint8_t*)0x7fff001fef3c = t258;
    *(uint8_t*)0x7fff001fef3b = t259;
    *(uint8_t*)0x7fff001fef3a = t260;
    *(uint8_t*)0x7fff001fef39 = t261;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t262;
    *(uint8_t*)0x7fff001fef46 = t263;
    *(uint8_t*)0x7fff001fef45 = t264;
    *(uint8_t*)0x7fff001fef44 = t265;
    *(uint8_t*)0x7fff001fef43 = t266;
    *(uint8_t*)0x7fff001fef42 = t267;
    *(uint8_t*)0x7fff001fef41 = t268;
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
    *(uint8_t*)0x7fff001fef67 = t269;
    *(uint8_t*)0x7fff001fef66 = t270;
    *(uint8_t*)0x7fff001fef65 = t271;
    *(uint8_t*)0x7fff001fef64 = t272;
    *(uint8_t*)0x7fff001fef63 = t273;
    *(uint8_t*)0x7fff001fef62 = t274;
    *(uint8_t*)0x7fff001fef61 = t275;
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
    *(uint8_t*)0x7fff001fef97 = t276;
    *(uint8_t*)0x7fff001fef96 = t277;
    *(uint8_t*)0x7fff001fef95 = t278;
    *(uint8_t*)0x7fff001fef94 = t279;
    *(uint8_t*)0x7fff001fef93 = t280;
    *(uint8_t*)0x7fff001fef92 = t281;
    *(uint8_t*)0x7fff001fef91 = t282;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t283;
    *(uint8_t*)0x7fff001fef9e = t284;
    *(uint8_t*)0x7fff001fef9d = t285;
    *(uint8_t*)0x7fff001fef9c = t286;
    *(uint8_t*)0x7fff001fef9b = t287;
    *(uint8_t*)0x7fff001fef9a = t288;
    *(uint8_t*)0x7fff001fef99 = t289;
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
    *(uint8_t*)0x7fff001fefb7 = t290;
    *(uint8_t*)0x7fff001fefb6 = t291;
    *(uint8_t*)0x7fff001fefb5 = t292;
    *(uint8_t*)0x7fff001fefb4 = t293;
    *(uint8_t*)0x7fff001fefb3 = t294;
    *(uint8_t*)0x7fff001fefb2 = t295;
    *(uint8_t*)0x7fff001fefb1 = t296;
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

    // 0x1403c92a4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141820d0e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141820d1f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ba2200: push rbp
    *(uint8_t*)0x7fff001fee37 = t269;
    *(uint8_t*)0x7fff001fee36 = t270;
    *(uint8_t*)0x7fff001fee35 = t271;
    *(uint8_t*)0x7fff001fee34 = t272;
    *(uint8_t*)0x7fff001fee33 = t273;
    *(uint8_t*)0x7fff001fee32 = t274;
    *(uint8_t*)0x7fff001fee31 = t275;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ba2213: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x141ba221f: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t297;
    *(uint8_t*)0x7fff001fedbe = t298;
    *(uint8_t*)0x7fff001fedbd = t299;
    *(uint8_t*)0x7fff001fedbc = t300;
    *(uint8_t*)0x7fff001fedbb = t301;
    *(uint8_t*)0x7fff001fedba = t302;
    *(uint8_t*)0x7fff001fedb9 = t303;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x141ba2240: cmp rcx, 8
    *(bytes<0>*)<sym> = t304;

    // 0x141ba2244: adc r8d, 0
    *(bytes<0>*)<sym> = t305;

    // 0x141ba225b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x283bc9c4e01dc2d1;

    // 0x141ba2261: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2886;

    // 0x141ba2274: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x283bc9c4e01dc2d2;

    // 0x141ba227a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2916;

    // 0x141ba228a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x46c0c12fb4e7a4d6;

    // 0x141ba2290: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2946;

    // 0x141ba22a0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x46c0c12fb4e7a4d5;

    // 0x141ba22a3: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0xc8;
    *(uint8_t*)0x7fff001fee0e = 0x67;
    *(uint8_t*)0x7fff001fee0d = 0x8f;
    *(uint8_t*)0x7fff001fee0c = 0xe8;
    *(uint8_t*)0x7fff001fee0b = 0x23;
    *(uint8_t*)0x7fff001fee0a = 0x60;
    *(uint8_t*)0x7fff001fee09 = 0xca;
    *(uint64_t*)0x7fff001fee08 = v2818;

    // 0x141ba22aa: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2987;

    // 0x141ba22d2: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3025;

    // 0x141ba22fb: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3073;

    // 0x141ba2372: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3213;

    // 0x141ba2386: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3086;

    // 0x141ba23be: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3311;

    // 0x141ba2409: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ba2410: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3415;

    // 0x141ba2419: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t306;
    *(uint8_t*)0x7fff001fedd6 = t307;
    *(uint8_t*)0x7fff001fedd5 = t308;
    *(uint8_t*)0x7fff001fedd4 = t309;
    *(uint8_t*)0x7fff001fedd3 = t310;
    *(uint8_t*)0x7fff001fedd2 = t311;
    *(uint8_t*)0x7fff001fedd1 = t312;
    *(uint64_t*)0x7fff001fedd0 = v3428;

    // 0x141ba2422: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3441;

    // 0x141ba242e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t313;
    *(uint8_t*)0x7fff001fed7e = t314;
    *(uint8_t*)0x7fff001fed7d = t315;
    *(uint8_t*)0x7fff001fed7c = t316;
    *(uint8_t*)0x7fff001fed7b = t317;
    *(uint8_t*)0x7fff001fed7a = t318;
    *(uint8_t*)0x7fff001fed79 = t319;
    *(uint64_t*)0x7fff001fed78 = v3454;

    // 0x141ba243d: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3467;

    // 0x141ba244c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t320;
    *(uint8_t*)0x7fff001fedb6 = t321;
    *(uint8_t*)0x7fff001fedb5 = t322;
    *(uint8_t*)0x7fff001fedb4 = t323;
    *(uint8_t*)0x7fff001fedb3 = t324;
    *(uint8_t*)0x7fff001fedb2 = t325;
    *(uint8_t*)0x7fff001fedb1 = t326;
    *(uint64_t*)0x7fff001fedb0 = v3480;

    // 0x141ba2458: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t327;
    *(uint8_t*)0x7fff001fed5e = t328;
    *(uint8_t*)0x7fff001fed5d = t329;
    *(uint8_t*)0x7fff001fed5c = t330;
    *(uint8_t*)0x7fff001fed5b = t331;
    *(uint8_t*)0x7fff001fed5a = t332;
    *(uint8_t*)0x7fff001fed59 = t333;
    *(uint64_t*)0x7fff001fed58 = v3493;

    // 0x141ba2467: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t334;
    *(uint8_t*)0x7fff001fed56 = t335;
    *(uint8_t*)0x7fff001fed55 = t336;
    *(uint8_t*)0x7fff001fed54 = t337;
    *(uint8_t*)0x7fff001fed53 = t338;
    *(uint8_t*)0x7fff001fed52 = t339;
    *(uint8_t*)0x7fff001fed51 = t340;
    *(uint64_t*)0x7fff001fed50 = v3506;

    // 0x141ba2476: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t341;
    *(uint8_t*)0x7fff001fed4e = t342;
    *(uint8_t*)0x7fff001fed4d = t343;
    *(uint8_t*)0x7fff001fed4c = t344;
    *(uint8_t*)0x7fff001fed4b = t345;
    *(uint8_t*)0x7fff001fed4a = t346;
    *(uint8_t*)0x7fff001fed49 = t347;
    *(uint64_t*)0x7fff001fed48 = v3519;

    // 0x141ba2485: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3534;

    // 0x141ba2496: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3551;

    // 0x141ba252a: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3532;

    // 0x141ba2553: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3683;

    // 0x141ba25aa: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ba25b7: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3893;

    // 0x141ba260e: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v4010;

    // 0x141ba265b: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x141ba2704: cmp rbx, r14
    *(bytes<0>*)<sym> = v4133;

    // 0x141ba270a: cmp rax, r14
    *(bytes<0>*)<sym> = v4272;

    // 0x141ba2722: cmp r9, r15
    *(bytes<0>*)<sym> = v4288;

    // 0x141ba272b: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ba273f: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0xb4;
    *(uint8_t*)0x7fff001fed6e = 0x73;
    *(uint8_t*)0x7fff001fed6d = 0xee;
    *(uint8_t*)0x7fff001fed6c = 0x7a;
    *(uint8_t*)0x7fff001fed6b = 0xc7;
    *(uint8_t*)0x7fff001fed6a = 0xc8;
    *(uint8_t*)0x7fff001fed69 = 0xba;
    *(uint64_t*)0x7fff001fed68 = v4428;

    // 0x141ba27a1: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4538;

    // 0x141ba27de: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0xc5;
    *(uint8_t*)0x7fff001fed76 = 0xf4;
    *(uint8_t*)0x7fff001fed75 = 0x56;
    *(uint8_t*)0x7fff001fed74 = 0xfb;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x61;
    *(uint8_t*)0x7fff001fed71 = 0xc6;
    *(uint64_t*)0x7fff001fed70 = v4612;

    // 0x141ba28ba: cmp r9, rcx
    *(bytes<0>*)<sym> = t348;

    // 0x141ba28c5: and ecx, edx
    *(bytes<0>*)<sym> = t349;

    // 0x141ba28ca: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t350;
    *(uint8_t*)0x7fff001fee1e = t351;
    *(uint8_t*)0x7fff001fee1d = t352;
    *(uint8_t*)0x7fff001fee1c = t353;
    *(uint8_t*)0x7fff001fee1b = t354;
    *(uint8_t*)0x7fff001fee1a = t355;
    *(uint8_t*)0x7fff001fee19 = t356;
    *(uint64_t*)0x7fff001fee18 = v4882;

    // 0x141ba2a08: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5257;

    // 0x141ba2a5b: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x9f;
    *(uint8_t*)0x7fff001fedf6 = 0xb;
    *(uint8_t*)0x7fff001fedf5 = 0x78;
    *(uint8_t*)0x7fff001fedf4 = 0x9e;
    *(uint8_t*)0x7fff001fedf3 = 0xe8;
    *(uint8_t*)0x7fff001fedf2 = 0xd1;
    *(uint8_t*)0x7fff001fedf1 = 0x2d;
    *(uint64_t*)0x7fff001fedf0 = v5360;

    // 0x141ba2aa1: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5446;

    // 0x141ba2aaf: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5466;

    // 0x141ba2abe: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v5495;

    // 0x141ba2acc: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t357;
    *(uint8_t*)0x7fff001fed96 = t358;
    *(uint8_t*)0x7fff001fed95 = t359;
    *(uint8_t*)0x7fff001fed94 = t360;
    *(uint8_t*)0x7fff001fed93 = t361;
    *(uint8_t*)0x7fff001fed92 = t362;
    *(uint8_t*)0x7fff001fed91 = t363;
    *(uint64_t*)0x7fff001fed90 = v5289;

    // 0x141ba2aee: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t364;
    *(uint8_t*)0x7fff001fed8e = t365;
    *(uint8_t*)0x7fff001fed8d = t366;
    *(uint8_t*)0x7fff001fed8c = t367;
    *(uint8_t*)0x7fff001fed8b = t368;
    *(uint8_t*)0x7fff001fed8a = t369;
    *(uint8_t*)0x7fff001fed89 = t370;
    *(uint64_t*)0x7fff001fed88 = v5568;

    // 0x141ba2c01: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5873;

    // 0x141ba2c49: mov qword ptr [rcx + r14], r10
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v5950;

    // 0x141ba2c4d: and esi, r15d
    *(bytes<0>*)<sym> = t371;

    // 0x141ba2c50: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t372;
    *(uint8_t*)0x7fff001fedfe = t373;
    *(uint8_t*)0x7fff001fedfd = t374;
    *(uint8_t*)0x7fff001fedfc = t375;
    *(uint8_t*)0x7fff001fedfb = t376;
    *(uint8_t*)0x7fff001fedfa = t377;
    *(uint8_t*)0x7fff001fedf9 = t378;
    *(uint64_t*)0x7fff001fedf8 = v5964;

    // 0x141ba2c5e: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t379;
    *(uint8_t*)0x7fff001fede6 = t380;
    *(uint8_t*)0x7fff001fede5 = t381;
    *(uint8_t*)0x7fff001fede4 = t382;
    *(uint8_t*)0x7fff001fede3 = t383;
    *(uint8_t*)0x7fff001fede2 = t384;
    *(uint8_t*)0x7fff001fede1 = t385;
    *(uint64_t*)0x7fff001fede0 = v5993;

    // 0x141ba2cad: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t386;
    *(uint8_t*)0x7fff001fee26 = t387;
    *(uint8_t*)0x7fff001fee25 = t388;
    *(uint8_t*)0x7fff001fee24 = t389;
    *(uint8_t*)0x7fff001fee23 = t390;
    *(uint8_t*)0x7fff001fee22 = t391;
    *(uint8_t*)0x7fff001fee21 = t392;
    *(uint64_t*)0x7fff001fee20 = v6111;

    // 0x141ba2cb1: mov ecx, r13d
    *(bytes<0>*)<sym> = t393;

    // 0x141ba2cb4: and ecx, 0xd0a0a64a
    *(bytes<0>*)<sym> = t394;

    // 0x141ba2cec: and r8d, 0x1d1e5659
    *(bytes<0>*)<sym> = t395;

    // 0x141ba2cf3: cmp rdi, rsi
    *(bytes<0>*)<sym> = t396;

    // 0x141ba2cf6: adc edx, 0
    *(bytes<0>*)<sym> = t397;

    // 0x141ba2cfc: cmp rdi, rax
    *(bytes<0>*)<sym> = t398;

    // 0x141ba2cff: sbb edx, r8d
    *(bytes<0>*)<sym> = t399;

    // 0x141ba2d02: add edx, 0xe8f2b2c
    *(bytes<0>*)<sym> = t400;

    // 0x141ba2d37: and esi, r13d
    *(bytes<0>*)<sym> = t401;

    // 0x141ba2d6e: cmp rcx, rdi
    *(bytes<0>*)<sym> = t402;

    // 0x141ba2d71: adc eax, r8d
    *(bytes<0>*)<sym> = t403;

    // 0x141ba2d77: cmp rcx, r11
    *(bytes<0>*)<sym> = t404;

    // 0x141ba2d7a: sbb eax, esi
    *(bytes<0>*)<sym> = t405;

    // 0x141ba2db2: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0xd;
    *(uint8_t*)0x7fff001fedd6 = 0x93;
    *(uint8_t*)0x7fff001fedd5 = 0x61;
    *(uint8_t*)0x7fff001fedd4 = 0xf4;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x35;
    *(uint8_t*)0x7fff001fedd1 = 0xbe;
    *(uint64_t*)0x7fff001fedd0 = v6478;

    // 0x141ba2df2: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t406;
    *(uint8_t*)0x7fff001fee2e = t407;
    *(uint8_t*)0x7fff001fee2d = t408;
    *(uint8_t*)0x7fff001fee2c = t409;
    *(uint8_t*)0x7fff001fee2b = t410;
    *(uint8_t*)0x7fff001fee2a = t411;
    *(uint8_t*)0x7fff001fee29 = t412;
    *(uint64_t*)0x7fff001fee28 = v6545;

    // 0x141ba2e22: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6602;

    // 0x141ba2e88: mov qword ptr [rdi], rdx
    *(uint8_t*)0x7fff001fee47 = t413;
    *(uint8_t*)0x7fff001fee46 = t414;
    *(uint8_t*)0x7fff001fee45 = t415;
    *(uint8_t*)0x7fff001fee44 = t416;
    *(uint8_t*)0x7fff001fee43 = t417;
    *(uint8_t*)0x7fff001fee42 = t418;
    *(uint8_t*)0x7fff001fee41 = t419;
    *(uint64_t*)0x7fff001fee40 = v6762;

    // 0x141ba2e8b: mov qword ptr [rdi + 8], r11
    *(uint8_t*)0x7fff001fee4f = t420;
    *(uint8_t*)0x7fff001fee4e = t421;
    *(uint8_t*)0x7fff001fee4d = t422;
    *(uint8_t*)0x7fff001fee4c = t423;
    *(uint8_t*)0x7fff001fee4b = t424;
    *(uint8_t*)0x7fff001fee4a = t425;
    *(uint8_t*)0x7fff001fee49 = t426;
    *(uint64_t*)0x7fff001fee48 = v6752;

    // 0x141ba2ec0: mov qword ptr [rdi + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t427;
    *(uint8_t*)0x7fff001fef36 = t428;
    *(uint8_t*)0x7fff001fef35 = t429;
    *(uint8_t*)0x7fff001fef34 = t430;
    *(uint8_t*)0x7fff001fef33 = t431;
    *(uint8_t*)0x7fff001fef32 = t432;
    *(uint8_t*)0x7fff001fef31 = t433;
    *(uint64_t*)0x7fff001fef30 = v6831;

    // 0x141ba2f0d: mov qword ptr [rdi + 0xf8], r12
    *(uint8_t*)0x7fff001fef3f = t434;
    *(uint8_t*)0x7fff001fef3e = t435;
    *(uint8_t*)0x7fff001fef3d = t436;
    *(uint8_t*)0x7fff001fef3c = t437;
    *(uint8_t*)0x7fff001fef3b = t438;
    *(uint8_t*)0x7fff001fef3a = t439;
    *(uint8_t*)0x7fff001fef39 = t440;
    *(uint64_t*)0x7fff001fef38 = v6917;

    // 0x141ba2f37: mov qword ptr [rdi + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t441;
    *(uint8_t*)0x7fff001fef46 = t442;
    *(uint8_t*)0x7fff001fef45 = t443;
    *(uint8_t*)0x7fff001fef44 = t444;
    *(uint8_t*)0x7fff001fef43 = t445;
    *(uint8_t*)0x7fff001fef42 = t446;
    *(uint8_t*)0x7fff001fef41 = t447;
    *(uint64_t*)0x7fff001fef40 = v6948;

    // 0x141ba2f61: mov qword ptr [rdi + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t448;
    *(uint8_t*)0x7fff001fef66 = t449;
    *(uint8_t*)0x7fff001fef65 = t450;
    *(uint8_t*)0x7fff001fef64 = t451;
    *(uint8_t*)0x7fff001fef63 = t452;
    *(uint8_t*)0x7fff001fef62 = t453;
    *(uint8_t*)0x7fff001fef61 = t454;
    *(uint64_t*)0x7fff001fef60 = v6979;

    // 0x141ba2f96: mov qword ptr [rdi + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t455;
    *(uint8_t*)0x7fff001fefb6 = t456;
    *(uint8_t*)0x7fff001fefb5 = t457;
    *(uint8_t*)0x7fff001fefb4 = t458;
    *(uint8_t*)0x7fff001fefb3 = t459;
    *(uint8_t*)0x7fff001fefb2 = t460;
    *(uint8_t*)0x7fff001fefb1 = t461;
    *(uint64_t*)0x7fff001fefb0 = v7042;

    // 0x141ba2fc8: mov qword ptr [rdi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t462;
    *(uint8_t*)0x7fff001fefde = t463;
    *(uint8_t*)0x7fff001fefdd = t464;
    *(uint8_t*)0x7fff001fefdc = t465;
    *(uint8_t*)0x7fff001fefdb = t466;
    *(uint8_t*)0x7fff001fefda = t467;
    *(uint8_t*)0x7fff001fefd9 = t468;
    *(uint64_t*)0x7fff001fefd8 = v7109;

    // 0x141ba2fd9: mov qword ptr [rdi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xdd;
    *(uint8_t*)0x7fff001fefe6 = 0xf0;
    *(uint8_t*)0x7fff001fefe5 = 0x82;
    *(uint8_t*)0x7fff001fefe4 = 0xbf;
    *(uint8_t*)0x7fff001fefe3 = 0xcc;
    *(uint8_t*)0x7fff001fefe2 = 0x81;
    *(uint8_t*)0x7fff001fefe1 = 0xa4;
    *(uint64_t*)0x7fff001fefe0 = v7128;

    // 0x141ba2feb: mov qword ptr [rdi + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xd3;
    *(uint8_t*)0x7fff001fefee = 0x87;
    *(uint8_t*)0x7fff001fefed = 0xb8;
    *(uint8_t*)0x7fff001fefec = 0xef;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x97;
    *(uint8_t*)0x7fff001fefe9 = 0x85;
    *(uint64_t*)0x7fff001fefe8 = v7143;

    // 0x1403f70d0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x70;
    *(uint64_t*)0x7fff001fee38 = 0x1403f70d5;

    // 0x1403f70dd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x70;
    *(uint64_t*)0x7fff001feff8 = 0x1403f70e1;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t469;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t469;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t470;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t470;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t471;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t471;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t472;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t472;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t473;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t473;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t474;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t474;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t475;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t475;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t476;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t476;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t477;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t477;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t478;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t478;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t479;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t479;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t480;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t480;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t481;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t481;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t482;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t482;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t483;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t483;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t484;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t484;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t485;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t485;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t486;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t486;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t487;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t487;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t488;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t488;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t489;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t489;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t490;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t490;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t491;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t491;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t492;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t492;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t493;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t493;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t494;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t494;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t495;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t495;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t496;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t496;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t497;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t497;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t498;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t498;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t499;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t499;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t500;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t500;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t501;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t501;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t502;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t502;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t503;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t503;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t504;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t504;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t505;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t505;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t506;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t506;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t507;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t507;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t508;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t508;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t509;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t509;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t510;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t510;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t511;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t511;
```
