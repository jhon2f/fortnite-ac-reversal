# Devirtualized pseudocode — chain driver_140438839

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140438839` |
| seed | `0xdefab8b264406c5f` |
| insns_emulated | `1105` |
| expected_insns | `1954` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1000 |
| raw mem_writes | 1172 |
| stmts after lifting | 2172 |
| constant-only writes before fold | 1269 |
| constant-only writes after fold  | 1269 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 677 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2824 + v2818)
    t2 = (v2949 - v2939)
    t3 = (v2961 + v2953)
    t4 = (v3137 - v3135)
    t5 = (v3128 + v3139)
    t6 = (v3195 + v3147)
    t7 = (v2818 - v3561)
    t8 = (v3563 + v3554)
    t9 = (v3579 + v3267)
   t10 = (v3571 - v3602)
   t11 = (v3614 + v3606)
   t12 = (v3602 + v3561)
   t13 = (v3640 + v3139)
   t14 = (v3666 + v3658)
   t15 = (v3682 - v3676)
   t16 = (v3676 + v4020)
   t17 = (v4729 ^ v4725)
   t18 = (v4731 * v4725)
   t19 = (v4742 >> 0x3c)
   t20 = (v4751 >> 0x20)
   t21 = (v4753 >> (zext<64>(extract<7:0>(v4744)) & 0x3f))
   t22 = (v4769 ^ v4767)
   t23 = (v4771 * v4767)
   t24 = (v4782 >> 0x3c)
   t25 = (v4791 >> 0x20)
   t26 = (v4793 >> (zext<64>(extract<7:0>(v4784)) & 0x3f))
   t27 = (v4760 ^ v4738)
   t28 = (v4807 * v4725)
   t29 = (v4800 ^ v4778)
   t30 = (v4818 * v4767)
   t31 = (v4814 ^ v4825)
   t32 = (v4836 + v4829)
   t33 = (v4848 ^ v4846)
   t34 = (v4850 * v4846)
   t35 = (v4861 >> 0x3c)
   t36 = (v4870 >> 0x20)
   t37 = (v4872 >> (zext<64>(extract<7:0>(v4863)) & 0x3f))
   t38 = (v4879 ^ v4857)
   t39 = (v4886 * v4846)
   t40 = (v4893 ^ v4825)
   t41 = (v4904 ^ v4897)
   t42 = (v4915 ^ v4913)
   t43 = (v4917 * v4913)
   t44 = (v4928 >> 0x3c)
   t45 = (v4937 >> 0x20)
   t46 = (v4939 >> (zext<64>(extract<7:0>(v4930)) & 0x3f))
   t47 = (v4946 ^ v4924)
   t48 = (v4953 * v4913)
   t49 = (v4960 ^ v4825)
   t50 = (v4971 ^ v4964)
   t51 = (v4973 | v4906)
   t52 = concat(0x0, ((v4992 == 1) ? 0x1 : 0x0))
   t53 = (v4998 ^ v4996)
   t54 = (v5000 * v4996)
   t55 = (v5011 >> 0x3c)
   t56 = (v5020 >> 0x20)
   t57 = (v5022 >> (zext<64>(extract<7:0>(v5013)) & 0x3f))
   t58 = (v5029 ^ v5007)
   t59 = (v5036 * v4996)
   t60 = (v5043 ^ v4825)
   t61 = concat(0x0, ((v5062 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v5068)
   t63 = (v4838 * v5076)
   t64 = (v5306 - v5280)
   t65 = (v5316 + v5280)
   t66 = (v5509 - v5501)
   t67 = (v5519 + v5511)
   t68 = (v5598 - v5609)
   t69 = (v5625 + v5617)
   t70 = (v5609 + v5706)
   t71 = (v5723 - v5721)
   t72 = (v5750 - v5609)
   t73 = (v5752 - v5706)
   t74 = (v5776 + v5768)
   t75 = (v5790 ^ v5786)
   t76 = (v5792 * v5786)
   t77 = (v5803 >> 0x3c)
   t78 = (v5812 >> 0x20)
   t79 = (v5814 >> (zext<64>(extract<7:0>(v5805)) & 0x3f))
   t80 = (v5830 ^ v5828)
   t81 = (v5832 * v5828)
   t82 = (v5843 >> 0x3c)
   t83 = (v5852 >> 0x20)
   t84 = (v5854 >> (zext<64>(extract<7:0>(v5845)) & 0x3f))
   t85 = (v5821 ^ v5799)
   t86 = (v5868 * v5786)
   t87 = (v5861 ^ v5839)
   t88 = (v5879 * v5828)
   t89 = (v5886 ^ v5875)
   t90 = (v5897 ^ v5890)
   t91 = (v5908 ^ v5906)
   t92 = (v5910 * v5906)
   t93 = (v5921 >> 0x3c)
   t94 = (v5930 >> 0x20)
   t95 = (v5932 >> (zext<64>(extract<7:0>(v5923)) & 0x3f))
   t96 = (v5939 ^ v5917)
   t97 = (v5946 * v5906)
   t98 = (v5953 ^ v5875)
   t99 = (v5964 ^ v5957)
  t100 = (v5975 ^ v5973)
  t101 = (v5977 * v5973)
  t102 = (v5988 >> 0x3c)
  t103 = (v5997 >> 0x20)
  t104 = (v5999 >> (zext<64>(extract<7:0>(v5990)) & 0x3f))
  t105 = (v5966 | v5899)
  t106 = (v6006 ^ v5984)
  t107 = (v6020 * v5973)
  t108 = (v6027 ^ v5875)
  t109 = (v6038 ^ v6031)
  t110 = (v6040 | v6013)
  t111 = concat(0x0, ((v6078 == 1) ? 0x1 : 0x0))
  t112 = (v6095 ^ v6093)
  t113 = (v6097 * v6093)
  t114 = (v6108 >> 0x3c)
  t115 = (v6117 >> 0x20)
  t116 = (v6119 >> (zext<64>(extract<7:0>(v6110)) & 0x3f))
  t117 = (v6126 ^ v6104)
  t118 = (v6133 * v6093)
  t119 = (v6140 ^ v5875)
  t120 = (v6151 - v5609)
  t121 = (v6153 - v5706)
  t122 = (v6185 + v6177)
  t123 = (v5721 + v2792)
  t124 = (v6219 + v6211)
  t125 = (v6276 - v6269)
  t126 = (v6278 + v6306)
  t127 = (v6306 - v6310)
  t128 = (v6352 - v6269)
  t129 = (v6344 + v6278)
  t130 = (v6310 + v6269)
  t131 = (v6396 - v6422)
  t132 = (v6404 - v6422)
  t133 = (v6412 + v6422)
  t134 = (v6472 + v6464)
  t135 = (v6505 - v6512)
  t136 = (v6522 + v6514)
  t137 = (v6538 - v6512)
  t138 = (v6545 - v6532)
  t139 = (v6563 + v6555)
  t140 = (v6553 + v6577)
  t141 = -(v6577)
  t142 = (v6631 * v6633)
  t143 = -(v6745)
  t144 = (v6792 & v6790)
  t145 = (v6776 & v6790)
  t146 = (v6765 >> 0x26)
  t147 = zext<?>(v6824)
  t148 = zext<?>(v6840)
  t149 = zext<?>(v6864)
  t150 = (v6865 << 0x26)
  t151 = (v6880 + v6873)
  t152 = (v6888 - v6786)
  t153 = (v6745 + v6908)
  t154 = -(v6908)
  t155 = (v7190 - v7040)
  t156 = (v7202 * v7204)
  t157 = (v7210 + v7206)
  t158 = (v7206 - v7222)
  t159 = (v7240 + v7232)
  t160 = -(v7200)
  t161 = (v7267 - v7228)
  t162 = (v7228 + v7200)
  t163 = (v7287 + v7283)
  t164 = -(v7283)
  t165 = (v7394 + v7386)
  t166 = (v7500 * v7204)
  t167 = (v7232 - v7252)
  t168 = (v7514 + v7506)
  t169 = (v7536 + v7528)
  t170 = (v7558 + v7550)
  t171 = (v7502 + v3044)
  t172 = (v7572 + v7222)
  t173 = (v7580 + v7252)
  t174 = (v7612 + v6246)
  t175 = (v7628 + v7620)
  t176 = (v7804 * v7802)
  t177 = (v7810 >> 0x20)
  t178 = (v7819 >> 0x3c)
  t179 = (v7812 >> (zext<64>(extract<7:0>(v7821)) & 0x3f))
  t180 = (v7828 ^ v7806)
  t181 = (v7837 * v7802)
  t182 = (v7844 ^ v7798)
  t183 = (v7800 << 0x30)
  t184 = (v7855 | v7694)
  t185 = (v7869 * v7848)
  t186 = -(v7871)
  t187 = (v7887 * v7848)
  t188 = (v7893 ^ v7798)
  t189 = (v7895 ^ v7889)
  t190 = (v7909 * v7848)
  t191 = (v7915 - v7911)
  t192 = (v7981 * v7979)
  t193 = (v7987 >> 0x20)
  t194 = (v7996 >> 0x3c)
  t195 = (v7989 >> (zext<64>(extract<7:0>(v7998)) & 0x3f))
  t196 = (v8005 ^ v7983)
  t197 = (v8012 * v7979)
  t198 = (v8019 ^ v7977)
  t199 = (v8030 * v8023)
  t200 = (v8036 ^ v8032)
  t201 = (v8045 * v8023)
  t202 = (v8051 ^ v8047)
  t203 = (v8060 * v8023)
  t204 = (v8066 ^ v8062)
  t205 = (v8085 * v7975)
  t206 = extract<127:64>((zext<?>(v8085) * zext<?>(v7975)))
  t207 = extract<63:0>(bvudiv(concat(v8088, v8087), 0x0))
  t208 = extract<63:0>(bvurem(concat(v8088, v8087), 0x0))
  t209 = extract<63:56>(v2048)
  t210 = extract<55:48>(v2048)
  t211 = extract<47:40>(v2048)
  t212 = extract<39:32>(v2048)
  t213 = extract<31:24>(v2048)
  t214 = extract<23:16>(v2048)
  t215 = extract<15:8>(v2048)
  t216 = extract<63:56>(v2050)
  t217 = extract<55:48>(v2050)
  t218 = extract<47:40>(v2050)
  t219 = extract<39:32>(v2050)
  t220 = extract<31:24>(v2050)
  t221 = extract<23:16>(v2050)
  t222 = extract<15:8>(v2050)
  t223 = extract<63:56>(v2054)
  t224 = extract<55:48>(v2054)
  t225 = extract<47:40>(v2054)
  t226 = extract<39:32>(v2054)
  t227 = extract<31:24>(v2054)
  t228 = extract<23:16>(v2054)
  t229 = extract<15:8>(v2054)
  t230 = extract<63:56>(v2058)
  t231 = extract<55:48>(v2058)
  t232 = extract<47:40>(v2058)
  t233 = extract<39:32>(v2058)
  t234 = extract<31:24>(v2058)
  t235 = extract<23:16>(v2058)
  t236 = extract<15:8>(v2058)
  t237 = extract<63:56>(v2056)
  t238 = extract<55:48>(v2056)
  t239 = extract<47:40>(v2056)
  t240 = extract<39:32>(v2056)
  t241 = extract<31:24>(v2056)
  t242 = extract<23:16>(v2056)
  t243 = extract<15:8>(v2056)
  t244 = extract<63:56>(v2051)
  t245 = extract<55:48>(v2051)
  t246 = extract<47:40>(v2051)
  t247 = extract<39:32>(v2051)
  t248 = extract<31:24>(v2051)
  t249 = extract<23:16>(v2051)
  t250 = extract<15:8>(v2051)
  t251 = extract<63:56>(v2053)
  t252 = extract<55:48>(v2053)
  t253 = extract<47:40>(v2053)
  t254 = extract<39:32>(v2053)
  t255 = extract<31:24>(v2053)
  t256 = extract<23:16>(v2053)
  t257 = extract<15:8>(v2053)
  t258 = extract<63:56>(v2055)
  t259 = extract<55:48>(v2055)
  t260 = extract<47:40>(v2055)
  t261 = extract<39:32>(v2055)
  t262 = extract<31:24>(v2055)
  t263 = extract<23:16>(v2055)
  t264 = extract<15:8>(v2055)
  t265 = extract<63:56>(v2057)
  t266 = extract<55:48>(v2057)
  t267 = extract<47:40>(v2057)
  t268 = extract<39:32>(v2057)
  t269 = extract<31:24>(v2057)
  t270 = extract<23:16>(v2057)
  t271 = extract<15:8>(v2057)
  t272 = extract<63:56>(v2403)
  t273 = extract<55:48>(v2403)
  t274 = extract<47:40>(v2403)
  t275 = extract<39:32>(v2403)
  t276 = extract<31:24>(v2403)
  t277 = extract<23:16>(v2403)
  t278 = extract<15:8>(v2403)
  t279 = extract<63:56>(v2059)
  t280 = extract<55:48>(v2059)
  t281 = extract<47:40>(v2059)
  t282 = extract<39:32>(v2059)
  t283 = extract<31:24>(v2059)
  t284 = extract<23:16>(v2059)
  t285 = extract<15:8>(v2059)
  t286 = extract<63:56>(v2049)
  t287 = extract<55:48>(v2049)
  t288 = extract<47:40>(v2049)
  t289 = extract<39:32>(v2049)
  t290 = extract<31:24>(v2049)
  t291 = extract<23:16>(v2049)
  t292 = extract<15:8>(v2049)
  t293 = extract<63:56>(v2805)
  t294 = extract<55:48>(v2805)
  t295 = extract<47:40>(v2805)
  t296 = extract<39:32>(v2805)
  t297 = extract<31:24>(v2805)
  t298 = extract<23:16>(v2805)
  t299 = extract<15:8>(v2805)
  t300 = extract<63:56>(v2992)
  t301 = extract<55:48>(v2992)
  t302 = extract<47:40>(v2992)
  t303 = extract<39:32>(v2992)
  t304 = extract<31:24>(v2992)
  t305 = extract<23:16>(v2992)
  t306 = extract<15:8>(v2992)
  t307 = extract<63:56>(v3005)
  t308 = extract<55:48>(v3005)
  t309 = extract<47:40>(v3005)
  t310 = extract<39:32>(v3005)
  t311 = extract<31:24>(v3005)
  t312 = extract<23:16>(v3005)
  t313 = extract<15:8>(v3005)
  t314 = extract<63:56>(v3018)
  t315 = extract<55:48>(v3018)
  t316 = extract<47:40>(v3018)
  t317 = extract<39:32>(v3018)
  t318 = extract<31:24>(v3018)
  t319 = extract<23:16>(v3018)
  t320 = extract<15:8>(v3018)
  t321 = extract<63:56>(v3057)
  t322 = extract<55:48>(v3057)
  t323 = extract<47:40>(v3057)
  t324 = extract<39:32>(v3057)
  t325 = extract<31:24>(v3057)
  t326 = extract<23:16>(v3057)
  t327 = extract<15:8>(v3057)
  t328 = extract<63:56>(v3083)
  t329 = extract<55:48>(v3083)
  t330 = extract<47:40>(v3083)
  t331 = extract<39:32>(v3083)
  t332 = extract<31:24>(v3083)
  t333 = extract<23:16>(v3083)
  t334 = extract<15:8>(v3083)
  t335 = extract<63:56>(v3096)
  t336 = extract<55:48>(v3096)
  t337 = extract<47:40>(v3096)
  t338 = extract<39:32>(v3096)
  t339 = extract<31:24>(v3096)
  t340 = extract<23:16>(v3096)
  t341 = extract<15:8>(v3096)
  t342 = extract<63:56>(v3109)
  t343 = extract<55:48>(v3109)
  t344 = extract<47:40>(v3109)
  t345 = extract<39:32>(v3109)
  t346 = extract<31:24>(v3109)
  t347 = extract<23:16>(v3109)
  t348 = extract<15:8>(v3109)
  t349 = (v5047 - v5054)
  t350 = (extract<31:0>(v5066) & extract<31:0>(v4994))
  t351 = extract<63:56>(v5069)
  t352 = extract<55:48>(v5069)
  t353 = extract<47:40>(v5069)
  t354 = extract<39:32>(v5069)
  t355 = extract<31:24>(v5068)
  t356 = extract<23:16>(v5068)
  t357 = extract<15:8>(v5068)
  t358 = extract<63:56>(v6246)
  t359 = extract<55:48>(v6246)
  t360 = extract<47:40>(v6246)
  t361 = extract<39:32>(v6246)
  t362 = extract<31:24>(v6246)
  t363 = extract<23:16>(v6246)
  t364 = extract<15:8>(v6246)
  t365 = extract<31:0>(v6815)
  t366 = (v6801 - v6794)
  t367 = (extract<31:0>(v6815) + zext<?>(v6834))
  t368 = (v6840 - (v6824 + zext<?>(v6858)))
  t369 = extract<63:56>(v7072)
  t370 = extract<55:48>(v7072)
  t371 = extract<47:40>(v7072)
  t372 = extract<39:32>(v7072)
  t373 = extract<31:24>(v7072)
  t374 = extract<23:16>(v7072)
  t375 = extract<15:8>(v7072)
  t376 = extract<63:56>(v6495)
  t377 = extract<55:48>(v6495)
  t378 = extract<47:40>(v6495)
  t379 = extract<39:32>(v6495)
  t380 = extract<31:24>(v6495)
  t381 = extract<23:16>(v6495)
  t382 = extract<15:8>(v6495)
  t383 = extract<63:56>(v6616)
  t384 = extract<55:48>(v6616)
  t385 = extract<47:40>(v6616)
  t386 = extract<39:32>(v6616)
  t387 = extract<31:24>(v6616)
  t388 = extract<23:16>(v6616)
  t389 = extract<15:8>(v6616)
  t390 = extract<63:56>(v6643)
  t391 = extract<55:48>(v6643)
  t392 = extract<47:40>(v6643)
  t393 = extract<39:32>(v6643)
  t394 = extract<31:24>(v6643)
  t395 = extract<23:16>(v6643)
  t396 = extract<15:8>(v6643)
  t397 = extract<63:56>(v6936)
  t398 = extract<55:48>(v6936)
  t399 = extract<47:40>(v6936)
  t400 = extract<39:32>(v6936)
  t401 = extract<31:24>(v6936)
  t402 = extract<23:16>(v6936)
  t403 = extract<15:8>(v6936)
  t404 = extract<63:56>(v7171)
  t405 = extract<55:48>(v7171)
  t406 = extract<47:40>(v7171)
  t407 = extract<39:32>(v7171)
  t408 = extract<31:24>(v7171)
  t409 = extract<23:16>(v7171)
  t410 = extract<15:8>(v7171)
  t411 = extract<63:56>(v7319)
  t412 = extract<55:48>(v7319)
  t413 = extract<47:40>(v7319)
  t414 = extract<39:32>(v7319)
  t415 = extract<31:24>(v7319)
  t416 = extract<23:16>(v7319)
  t417 = extract<15:8>(v7319)
  t418 = extract<63:56>(v7676)
  t419 = extract<55:48>(v7676)
  t420 = extract<47:40>(v7676)
  t421 = extract<39:32>(v7676)
  t422 = extract<31:24>(v7676)
  t423 = extract<23:16>(v7676)
  t424 = extract<15:8>(v7676)
  t425 = extract<63:56>(v7684)
  t426 = extract<55:48>(v7684)
  t427 = extract<47:40>(v7684)
  t428 = extract<39:32>(v7684)
  t429 = extract<31:24>(v7684)
  t430 = extract<23:16>(v7684)
  t431 = extract<15:8>(v7684)
  t432 = extract<63:56>(v7716)
  t433 = extract<55:48>(v7716)
  t434 = extract<47:40>(v7716)
  t435 = extract<39:32>(v7716)
  t436 = extract<31:24>(v7716)
  t437 = extract<23:16>(v7716)
  t438 = extract<15:8>(v7716)
  t439 = extract<63:56>(v7714)
  t440 = extract<55:48>(v7714)
  t441 = extract<47:40>(v7714)
  t442 = extract<39:32>(v7714)
  t443 = extract<31:24>(v7714)
  t444 = extract<23:16>(v7714)
  t445 = extract<15:8>(v7714)
  t446 = extract<63:56>(v7798)
  t447 = extract<55:48>(v7798)
  t448 = extract<47:40>(v7798)
  t449 = extract<39:32>(v7798)
  t450 = extract<31:24>(v7798)
  t451 = extract<23:16>(v7798)
  t452 = extract<15:8>(v7798)
  t453 = extract<63:56>(v7835)
  t454 = extract<55:48>(v7835)
  t455 = extract<47:40>(v7835)
  t456 = extract<39:32>(v7835)
  t457 = extract<31:24>(v7835)
  t458 = extract<23:16>(v7835)
  t459 = extract<15:8>(v7835)
  t460 = extract<63:56>(v7848)
  t461 = extract<55:48>(v7848)
  t462 = extract<47:40>(v7848)
  t463 = extract<39:32>(v7848)
  t464 = extract<31:24>(v7848)
  t465 = extract<23:16>(v7848)
  t466 = extract<15:8>(v7848)
  t467 = (v8053 & v8038)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140037724: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a30aa7: mov rbp, rsp
    rbp = v2770;

    // 0x141a30ab1: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141a30abc: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141a30ac5: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141a30acd: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141a30b06: mov r9, rdi
    r9 = v2862;

    // 0x141a30b37: mov rsi, rdi
    rsi = v2924;

    // 0x141a30b41: add rax, rdx
    rax = t1;

    // 0x141a30b4b: mov rcx, rdi
    rcx = v2947;

    // 0x141a30b4e: mov r13, rdi
    r13 = v2947;

    // 0x141a30b51: sub rcx, rax
    rcx = t2;

    // 0x141a30b5e: add r8, rcx
    r8 = t3;

    // 0x141a30b61: mov rdi, rsi
    rdi = v2926;

    // 0x141a30b64: or rdi, r9
    rdi = v2864;

    // 0x141a30b6b: add r8, rax
    r8 = v2939;

    // 0x141a30b6e: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141a30b7a: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141a30b83: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141a30b92: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141a30b9e: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141a30baa: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141a30bb9: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141a30bc8: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141a30bd7: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141a30be6: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141a30c14: mov r9, rdx
    r9 = v2818;

    // 0x141a30c17: sub r9, rsi
    r9 = t4;

    // 0x141a30c1a: add r10, r9
    r10 = t5;

    // 0x141a30c27: mov r14, r15
    r14 = v3124;

    // 0x141a30c2a: xor r14, r11
    r14 = v3155;

    // 0x141a30c31: mov rcx, r14
    rcx = v3166;

    // 0x141a30c38: mov r8, r14
    r8 = v3166;

    // 0x141a30c4c: add rax, r10
    rax = t6;

    // 0x141a30c60: mov r11, r15
    r11 = v3124;

    // 0x141a30c63: xor r11, r10
    r11 = v3216;

    // 0x141a30c6a: mov rcx, r11
    rcx = v3227;

    // 0x141a30c71: mov r14, r11
    r14 = v3227;

    // 0x141a30c8c: mov r13, r14
    r13 = v3263;

    // 0x141a30cb2: mov r11, r15
    r11 = v3124;

    // 0x141a30cb9: mov r14, r15
    r14 = v3124;

    // 0x141a30cbc: xor r14, r8
    r14 = v3324;

    // 0x141a30cc3: mov rcx, r14
    rcx = v3348;

    // 0x141a30cca: mov r15, r14
    r15 = v3348;

    // 0x141a30d00: or rcx, r10
    rcx = v3304;

    // 0x141a30d11: mov r14, r11
    r14 = v3326;

    // 0x141a30d14: xor r14, r10
    r14 = v3451;

    // 0x141a30d1b: mov rcx, r14
    rcx = v3462;

    // 0x141a30d22: mov r15, r14
    r15 = v3462;

    // 0x141a30d5c: mov r8, rcx
    r8 = v3543;

    // 0x141a30d73: sub rdx, r13
    rdx = t7;

    // 0x141a30d76: add rdx, rcx
    rdx = t8;

    // 0x141a30d79: imul rax, r8
    rax = v3197;

    // 0x141a30d81: add rax, rsi
    rax = t9;

    // 0x141a30d84: imul rax, qword ptr [rbp - 0x10]
    rax = v3594;

    // 0x141a30d89: sub rdx, rax
    rdx = t10;

    // 0x141a30d96: add rcx, rdx
    rcx = t11;

    // 0x141a30d99: add rax, r13
    rax = t12;

    // 0x141a30db6: add rax, r9
    rax = t13;

    // 0x141a30dc3: add r10, rax
    r10 = t14;

    // 0x141a30dc6: imul r10, r8
    r10 = v3668;

    // 0x141a30dd1: sub r13, r10
    r13 = t15;

    // 0x141a30ddf: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3044;

    // 0x141a30de3: mov rdi, rcx
    rdi = v3713;

    // 0x141a30e1a: mov rcx, r15
    rcx = v3772;

    // 0x141a30e37: mov r12, rdx
    r12 = v3636;

    // 0x141a30e3a: mov r14, rdx
    r14 = v3636;

    // 0x141a30e3d: xor r14, r11
    r14 = v3800;

    // 0x141a30e44: mov rcx, r14
    rcx = v3813;

    // 0x141a30e4b: mov rsi, r14
    rsi = v3813;

    // 0x141a30e5f: xor rdx, r8
    rdx = v3842;

    // 0x141a30e66: mov rcx, rdx
    rcx = v3851;

    // 0x141a30e6d: mov rax, rdx
    rax = v3851;

    // 0x141a30e95: mov r11, rcx
    r11 = v3911;

    // 0x141a30ea9: mov rdx, r12
    rdx = v3802;

    // 0x141a30eac: xor rdx, rax
    rdx = v3931;

    // 0x141a30eb3: mov rcx, rdx
    rcx = v3942;

    // 0x141a30eba: mov r8, rdx
    r8 = v3942;

    // 0x141a30eed: add r10, rcx
    r10 = t16;

    // 0x141a30ef0: imul r9, qword ptr [rbp - 0x20]
    r9 = v3755;

    // 0x141a30ef5: mov r14, qword ptr [rbp - 0x50]
    r14 = v3267;

    // 0x141a30efc: imul r9, qword ptr [rbp - 0x10]
    r9 = v4036;

    // 0x141a30f04: or rax, r11
    rax = v3918;

    // 0x141a30f19: mov rdx, r12
    rdx = v3802;

    // 0x141a30f1c: xor rdx, rax
    rdx = v4064;

    // 0x141a30f23: mov rcx, rdx
    rcx = v4086;

    // 0x141a30f2a: mov r11, rdx
    r11 = v4086;

    // 0x141a30f62: imul rbx, rax
    rbx = v3792;

    // 0x141a30f66: mov r10, rax
    r10 = v4168;

    // 0x141a30f69: mov r8, qword ptr [rbp - 0x68]
    r8 = v3044;

    // 0x141a30f6d: mov rcx, r8
    rcx = v4181;

    // 0x141a30f94: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2862;

    // 0x141a30fb1: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2820;

    // 0x141a30fc9: mov r9, qword ptr [rbp - 0x20]
    r9 = v3550;

    // 0x141a30fcd: imul rax, r9
    rax = v4271;

    // 0x141a30ff8: imul rsi, r10
    rsi = v4312;

    // 0x141a30fff: mov r11, qword ptr [rbp - 0x10]
    r11 = v2894;

    // 0x141a31003: imul rax, r11
    rax = v4285;

    // 0x141a31033: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3031;

    // 0x141a31037: mov rcx, rsi
    rcx = v4409;

    // 0x141a3105e: mov rcx, r14
    rcx = v4413;

    // 0x141a31064: mov r15, rsi
    r15 = v4409;

    // 0x141a31067: mov rsi, rcx
    rsi = v4452;

    // 0x141a3106a: mov r12, rcx
    r12 = v4452;

    // 0x141a3107d: imul rdx, r9
    rdx = v4433;

    // 0x141a31081: mov r14, r9
    r14 = v4279;

    // 0x141a310a4: imul rsi, r10
    rsi = v4517;

    // 0x141a310ae: imul rcx, r11
    rcx = v4490;

    // 0x141a310c8: mov r9, rdi
    r9 = v4231;

    // 0x141a310cf: add rax, rsi
    rax = v4575;

    // 0x141a310fc: imul rsi, r11
    rsi = v4625;

    // 0x141a3110d: mov r12, rbx
    r12 = v4252;

    // 0x141a3113a: add rdx, rdi
    rdx = v4692;

    // 0x141a31155: mov r10, qword ptr [rbp - 0x80]
    r10 = v3005;

    // 0x141a31159: mov rdi, r10
    rdi = v4727;

    // 0x141a3115c: xor rdi, rsi
    rdi = t17;

    // 0x141a3115f: imul rdi, rsi
    rdi = t18;

    // 0x141a31163: mov rcx, rdi
    rcx = v4738;

    // 0x141a31166: shr rcx, 0x3c
    rcx = t19;

    // 0x141a3116a: mov rdx, rdi
    rdx = v4738;

    // 0x141a3116d: shr rdx, 0x20
    rdx = t20;

    // 0x141a31171: shr rdx, cl
    rdx = t21;

    // 0x141a3117e: mov r9, r10
    r9 = v4727;

    // 0x141a31181: xor r9, r8
    r9 = t22;

    // 0x141a31184: imul r9, r8
    r9 = t23;

    // 0x141a31188: mov rcx, r9
    rcx = v4778;

    // 0x141a3118b: shr rcx, 0x3c
    rcx = t24;

    // 0x141a3118f: mov rax, r9
    rax = v4778;

    // 0x141a31192: shr rax, 0x20
    rax = t25;

    // 0x141a31196: shr rax, cl
    rax = t26;

    // 0x141a31199: xor rdx, rdi
    rdx = t27;

    // 0x141a3119c: imul rdx, rsi
    rdx = t28;

    // 0x141a311a0: xor rax, r9
    rax = t29;

    // 0x141a311a3: imul rax, r8
    rax = t30;

    // 0x141a311a7: xor rdx, rax
    rdx = t31;

    // 0x141a311b4: add r13, rdx
    r13 = t32;

    // 0x141a311c1: mov rsi, r10
    rsi = v4727;

    // 0x141a311c4: xor rsi, rdx
    rsi = t33;

    // 0x141a311c7: imul rsi, rdx
    rsi = t34;

    // 0x141a311cb: mov rcx, rsi
    rcx = v4857;

    // 0x141a311ce: shr rcx, 0x3c
    rcx = t35;

    // 0x141a311d2: mov rdi, rsi
    rdi = v4857;

    // 0x141a311d5: shr rdi, 0x20
    rdi = t36;

    // 0x141a311d9: shr rdi, cl
    rdi = t37;

    // 0x141a311dc: xor rdi, rsi
    rdi = t38;

    // 0x141a311df: imul rdi, rdx
    rdi = t39;

    // 0x141a311e3: xor rdi, rax
    rdi = t40;

    // 0x141a311f0: xor rsi, rdi
    rsi = t41;

    // 0x141a311fd: mov rdi, r10
    rdi = v4727;

    // 0x141a31200: xor rdi, rdx
    rdi = t42;

    // 0x141a31203: imul rdi, rdx
    rdi = t43;

    // 0x141a31207: mov rcx, rdi
    rcx = v4924;

    // 0x141a3120a: shr rcx, 0x3c
    rcx = t44;

    // 0x141a3120e: mov r8, rdi
    r8 = v4924;

    // 0x141a31211: shr r8, 0x20
    r8 = t45;

    // 0x141a31215: shr r8, cl
    r8 = t46;

    // 0x141a31218: xor r8, rdi
    r8 = t47;

    // 0x141a3121b: imul r8, rdx
    r8 = t48;

    // 0x141a3121f: xor r8, rax
    r8 = t49;

    // 0x141a3122c: xor rcx, r8
    rcx = t50;

    // 0x141a31231: or rcx, rsi
    rcx = t51;

    // 0x141a31234: sete dl
    rdx = t52;

    // 0x141a31241: mov rdi, r10
    rdi = v4727;

    // 0x141a31244: xor rdi, rsi
    rdi = t53;

    // 0x141a31247: imul rdi, rsi
    rdi = t54;

    // 0x141a3124b: mov rcx, rdi
    rcx = v5007;

    // 0x141a3124e: shr rcx, 0x3c
    rcx = t55;

    // 0x141a31252: mov r8, rdi
    r8 = v5007;

    // 0x141a31255: shr r8, 0x20
    r8 = t56;

    // 0x141a31259: shr r8, cl
    r8 = t57;

    // 0x141a3125c: xor r8, rdi
    r8 = t58;

    // 0x141a3125f: imul r8, rsi
    r8 = t59;

    // 0x141a31263: xor r8, rax
    r8 = t60;

    // 0x141a31278: sete al
    rax = t61;

    // 0x141a3127b: and eax, edx
    rax = t62;

    // 0x141a3127d: mov r10, rax
    r10 = v5069;

    // 0x141a31291: mov rax, qword ptr [rbp - 0x78]
    rax = v3802;

    // 0x141a31295: mov rdi, rax
    rdi = v5091;

    // 0x141a31298: xor rdi, rsi
    rdi = v5089;

    // 0x141a3129f: mov rcx, rdi
    rcx = v5102;

    // 0x141a312a6: mov rdx, rdi
    rdx = v5102;

    // 0x141a312ba: mov r9, rax
    r9 = v5091;

    // 0x141a312bd: mov rbx, rax
    rbx = v5091;

    // 0x141a312c0: xor r9, r8
    r9 = v5131;

    // 0x141a312c7: mov rcx, r9
    rcx = v5144;

    // 0x141a312ce: mov rax, r9
    rax = v5144;

    // 0x141a31300: mov rdi, rbx
    rdi = v5135;

    // 0x141a31303: mov r15, rbx
    r15 = v5135;

    // 0x141a31306: xor rdi, rdx
    rdi = v5211;

    // 0x141a3130d: mov rcx, rdi
    rcx = v5224;

    // 0x141a31314: mov r8, rdi
    r8 = v5224;

    // 0x141a31335: imul r13, r10
    r13 = t63;

    // 0x141a3133c: mov r9, r11
    r9 = v4351;

    // 0x141a31350: sub rdx, r13
    rdx = t64;

    // 0x141a31353: imul rdx, rdi
    rdx = v5308;

    // 0x141a31367: mov rdi, r15
    rdi = v5215;

    // 0x141a3136a: xor rdi, rsi
    rdi = v5329;

    // 0x141a31371: mov rcx, rdi
    rcx = v5340;

    // 0x141a31378: mov r8, rdi
    r8 = v5340;

    // 0x141a313ac: mov r11, rsi
    r11 = v5412;

    // 0x141a313bd: mov rdi, r15
    rdi = v5215;

    // 0x141a313c0: xor rdi, rsi
    rdi = v5432;

    // 0x141a313c7: mov rcx, rdi
    rcx = v5443;

    // 0x141a313ce: mov r8, rdi
    r8 = v5443;

    // 0x141a313e9: add rdx, r13
    rdx = t65;

    // 0x141a313ec: mov rcx, r8
    rcx = v5483;

    // 0x141a313ef: sub rcx, rdx
    rcx = t66;

    // 0x141a313fc: add r8, rcx
    r8 = t67;

    // 0x141a31410: mov rax, qword ptr [rbp - 0x48]
    rax = v3124;

    // 0x141a31414: xor rax, rsi
    rax = v5547;

    // 0x141a3141b: mov rcx, rax
    rcx = v5558;

    // 0x141a31422: mov rdi, rax
    rdi = v5558;

    // 0x141a3143b: add r8, rdx
    r8 = v5501;

    // 0x141a3143e: sub rdi, r8
    rdi = t68;

    // 0x141a3144b: add r11, rdi
    r11 = t69;

    // 0x141a31458: mov rsi, r15
    rsi = v5215;

    // 0x141a3145b: xor rsi, rdx
    rsi = v5635;

    // 0x141a31462: mov rcx, rsi
    rcx = v5646;

    // 0x141a31469: mov rax, rsi
    rax = v5646;

    // 0x141a31481: mov rsi, rax
    rsi = v5686;

    // 0x141a31488: imul r11, r14
    r11 = v5627;

    // 0x141a3148c: mov r10, qword ptr [rbp - 0x18]
    r10 = v2862;

    // 0x141a31496: lea r15, [r8 + r11]
    r15 = t70;

    // 0x141a314a4: sub rdx, r15
    rdx = t71;

    // 0x141a314b2: mov rcx, rsi
    rcx = v5693;

    // 0x141a314b5: sub rcx, r8
    rcx = t72;

    // 0x141a314b8: sub rcx, r11
    rcx = t73;

    // 0x141a314bb: sub rcx, rdx
    rcx = v5760;

    // 0x141a314c8: add rsi, rcx
    rsi = t74;

    // 0x141a314d5: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3018;

    // 0x141a314dc: mov rbx, r9
    rbx = v5788;

    // 0x141a314df: xor rbx, rdi
    rbx = t75;

    // 0x141a314e2: imul rbx, rdi
    rbx = t76;

    // 0x141a314e6: mov rcx, rbx
    rcx = v5799;

    // 0x141a314e9: shr rcx, 0x3c
    rcx = t77;

    // 0x141a314ed: mov r14, rbx
    r14 = v5799;

    // 0x141a314f0: shr r14, 0x20
    r14 = t78;

    // 0x141a314f4: shr r14, cl
    r14 = t79;

    // 0x141a31501: mov rax, r9
    rax = v5788;

    // 0x141a31504: xor rax, r12
    rax = t80;

    // 0x141a31507: imul rax, r12
    rax = t81;

    // 0x141a3150b: mov rcx, rax
    rcx = v5839;

    // 0x141a3150e: shr rcx, 0x3c
    rcx = t82;

    // 0x141a31512: mov r13, rax
    r13 = v5839;

    // 0x141a31515: shr r13, 0x20
    r13 = t83;

    // 0x141a31519: shr r13, cl
    r13 = t84;

    // 0x141a3151c: xor r14, rbx
    r14 = t85;

    // 0x141a3151f: imul r14, rdi
    r14 = t86;

    // 0x141a31523: xor r13, rax
    r13 = t87;

    // 0x141a31526: imul r13, r12
    r13 = t88;

    // 0x141a3152a: xor r13, r14
    r13 = t89;

    // 0x141a31537: xor rdi, r13
    rdi = t90;

    // 0x141a31544: mov rbx, r9
    rbx = v5788;

    // 0x141a31547: xor rbx, rax
    rbx = t91;

    // 0x141a3154a: imul rbx, rax
    rbx = t92;

    // 0x141a3154e: mov rcx, rbx
    rcx = v5917;

    // 0x141a31551: shr rcx, 0x3c
    rcx = t93;

    // 0x141a31555: mov r12, rbx
    r12 = v5917;

    // 0x141a31558: shr r12, 0x20
    r12 = t94;

    // 0x141a3155c: shr r12, cl
    r12 = t95;

    // 0x141a3155f: xor r12, rbx
    r12 = t96;

    // 0x141a31562: imul r12, rax
    r12 = t97;

    // 0x141a31566: xor r12, r14
    r12 = t98;

    // 0x141a31573: xor r13, r12
    r13 = t99;

    // 0x141a31580: mov rbx, r9
    rbx = v5788;

    // 0x141a31583: xor rbx, rax
    rbx = t100;

    // 0x141a31586: imul rbx, rax
    rbx = t101;

    // 0x141a3158a: mov rcx, rbx
    rcx = v5984;

    // 0x141a3158d: shr rcx, 0x3c
    rcx = t102;

    // 0x141a31591: mov r12, rbx
    r12 = v5984;

    // 0x141a31594: shr r12, 0x20
    r12 = t103;

    // 0x141a31598: shr r12, cl
    r12 = t104;

    // 0x141a3159b: or r13, rdi
    r13 = t105;

    // 0x141a3159e: xor r12, rbx
    r12 = t106;

    // 0x141a315a1: imul r12, rax
    r12 = t107;

    // 0x141a315a5: xor r12, r14
    r12 = t108;

    // 0x141a315b2: xor rax, r12
    rax = t109;

    // 0x141a315b5: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4179;

    // 0x141a315c0: mov r12, rcx
    r12 = v6049;

    // 0x141a315c7: or rax, r13
    rax = t110;

    // 0x141a315cf: sete al
    rax = t111;

    // 0x141a315d5: mov r10, rax
    r10 = v6084;

    // 0x141a315e2: mov rdi, r9
    rdi = v5788;

    // 0x141a315e5: xor rdi, rax
    rdi = t112;

    // 0x141a315e8: imul rdi, rax
    rdi = t113;

    // 0x141a315ec: mov rcx, rdi
    rcx = v6104;

    // 0x141a315ef: shr rcx, 0x3c
    rcx = t114;

    // 0x141a315f3: mov r13, rdi
    r13 = v6104;

    // 0x141a315f6: shr r13, 0x20
    r13 = t115;

    // 0x141a315fa: shr r13, cl
    r13 = t116;

    // 0x141a315fd: xor r13, rdi
    r13 = t117;

    // 0x141a31600: imul r13, rax
    r13 = t118;

    // 0x141a31604: xor r13, r14
    r13 = t119;

    // 0x141a31607: mov rax, r13
    rax = v6144;

    // 0x141a3160a: sub rax, r8
    rax = t120;

    // 0x141a3160d: sub rax, r11
    rax = t121;

    // 0x141a31610: sub rax, rdx
    rax = v6161;

    // 0x141a31613: sub rax, rsi
    rax = v6169;

    // 0x141a31620: add rcx, rax
    rcx = t122;

    // 0x141a31623: add r15, qword ptr [rbp - 0x88]
    r15 = t123;

    // 0x141a3162a: add r15, rdx
    r15 = v6195;

    // 0x141a3162d: add r15, rsi
    r15 = v6203;

    // 0x141a3163a: add rax, r15
    rax = t124;

    // 0x141a31641: mov r15, r10
    r15 = v6091;

    // 0x141a31648: add rax, rcx
    rax = v6221;

    // 0x141a31659: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2820;

    // 0x141a31660: mov r9, qword ptr [rbp - 0x30]
    r9 = v2805;

    // 0x141a31664: sub r9, rsi
    r9 = t125;

    // 0x141a31667: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5288;

    // 0x141a3166b: or rcx, qword ptr [rbp - 0x38]
    rcx = v6286;

    // 0x141a3167d: lea rdx, [r9 + rax]
    rdx = t126;

    // 0x141a31681: imul rdx, rcx
    rdx = v6308;

    // 0x141a31687: mov r10, rdi
    r10 = v6267;

    // 0x141a31690: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4237;

    // 0x141a31697: mov rdi, r11
    rdi = v6333;

    // 0x141a3169d: sub rax, rdx
    rax = t127;

    // 0x141a316a0: mov r8, rax
    r8 = v6344;

    // 0x141a316a3: sub r8, rsi
    r8 = t128;

    // 0x141a316a6: add rdi, r8
    rdi = v6354;

    // 0x141a316b2: mov r14, r11
    r14 = v6333;

    // 0x141a316b8: add r14, r8
    r14 = v6354;

    // 0x141a316bb: add rax, r9
    rax = t129;

    // 0x141a316be: add rdx, rsi
    rdx = t130;

    // 0x141a316c1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5529;

    // 0x141a316c5: imul rdi, rcx
    rdi = v6362;

    // 0x141a316c9: sub r14, rdi
    r14 = t131;

    // 0x141a316cc: sub rax, rdi
    rax = t132;

    // 0x141a316cf: add rdx, rdi
    rdx = t133;

    // 0x141a316d2: mov r8, qword ptr [rbp - 0x10]
    r8 = v5733;

    // 0x141a316da: sub rax, r14
    rax = v6434;

    // 0x141a316dd: add rdx, r14
    rdx = v6442;

    // 0x141a316ea: add rbx, rdx
    rbx = t134;

    // 0x141a316ed: or r12, r15
    r12 = v6233;

    // 0x141a316f4: mov r15, r12
    r15 = v6482;

    // 0x141a316f7: add rbx, rax
    rbx = v6474;

    // 0x141a31707: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2992;

    // 0x141a3170e: sub rax, rsi
    rax = t135;

    // 0x141a3171b: add rdx, rax
    rdx = t136;

    // 0x141a3171e: imul rdx, rcx
    rdx = v6524;

    // 0x141a3172f: sub rax, rsi
    rax = t137;

    // 0x141a31732: mov rcx, rsi
    rcx = v6512;

    // 0x141a31735: sub rax, rdx
    rax = t138;

    // 0x141a31742: add r9, rax
    r9 = t139;

    // 0x141a31749: add r9, rdx
    r9 = v6532;

    // 0x141a3174c: add rcx, r9
    rcx = t140;

    // 0x141a3174f: neg r9
    r9 = t141;

    // 0x141a3175a: add r9, rcx
    r9 = v6585;

    // 0x141a3175d: or r15, r8
    r15 = v6450;

    // 0x141a3176a: mov rax, qword ptr [rbp - 0x80]
    rax = v3005;

    // 0x141a3176e: imul r10, rax
    r10 = t142;

    // 0x141a31776: add r10, rax
    r10 = v6633;

    // 0x141a31779: mov rdx, r11
    rdx = v6333;

    // 0x141a3177c: mov r8, r11
    r8 = v6333;

    // 0x141a31798: and r12, rcx
    r12 = v6673;

    // 0x141a317b6: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3057;

    // 0x141a317bd: sub rcx, r11
    rcx = t143;

    // 0x141a317c0: add rcx, rax
    rcx = v6747;

    // 0x141a317c3: mov rax, rdx
    rax = v6651;

    // 0x141a317c6: mov r12, qword ptr [rbp - 0x108]
    r12 = v3083;

    // 0x141a317cd: or rax, r12
    rax = v6765;

    // 0x141a317d0: lea r14, [rdx + r12]
    r14 = v6765;

    // 0x141a317d4: mov r8, r14
    r8 = v6774;

    // 0x141a317da: imul rcx, qword ptr [rbp - 0x20]
    rcx = v6755;

    // 0x141a317e9: mov rsi, r12
    rsi = v6765;

    // 0x141a317ec: and rsi, rdi
    rsi = t144;

    // 0x141a317ef: and r8, rdi
    r8 = t145;

    // 0x141a317f6: shr r12, 0x26
    r12 = t146;

    // 0x141a317fc: or eax, r12d
    rax = t147;

    // 0x141a31802: adc edx, r12d
    rdx = t148;

    // 0x141a3180b: sbb edx, eax
    rdx = t149;

    // 0x141a3180d: shl rdx, 0x26
    rdx = t150;

    // 0x141a31811: sub r14, r11
    r14 = t143;

    // 0x141a31814: add r14, rdx
    r14 = t151;

    // 0x141a31817: sub r14, rcx
    r14 = t152;

    // 0x141a3181f: add r14, rcx
    r14 = v6786;

    // 0x141a31822: add r11, r14
    r11 = t153;

    // 0x141a31825: neg r14
    r14 = t154;

    // 0x141a3182d: add r14, r11
    r14 = v6916;

    // 0x141a3183a: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2820;

    // 0x141a31841: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3070;

    // 0x141a31858: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3311;

    // 0x141a3185f: or rdx, qword ptr [rbp - 0x118]
    rdx = v2924;

    // 0x141a31866: or rdx, qword ptr [rbp - 0xe8]
    rdx = v3526;

    // 0x141a3186d: or rdx, qword ptr [rbp - 0xf0]
    rdx = v3422;

    // 0x141a31874: or rdx, r15
    rdx = v6624;

    // 0x141a31888: add rcx, rdx
    rcx = v7011;

    // 0x141a3188b: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4146;

    // 0x141a31892: or rdi, qword ptr [rbp - 0xc8]
    rdi = v3911;

    // 0x141a3189d: mov r8, qword ptr [rbp - 0x120]
    r8 = v3096;

    // 0x141a318a4: mov rdx, r8
    rdx = v7040;

    // 0x141a318a7: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3802;

    // 0x141a318ab: sub rdx, rsi
    rdx = v7042;

    // 0x141a318b5: or rdi, qword ptr [rbp - 0xd0]
    rdi = v4002;

    // 0x141a318bc: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x141a318c3: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6246;

    // 0x141a318f5: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6091;

    // 0x141a318fb: imul rax, rdx
    rax = v7046;

    // 0x141a318ff: add rax, rsi
    rax = v7167;

    // 0x141a3190a: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3109;

    // 0x141a31911: sub rdx, r8
    rdx = t155;

    // 0x141a31914: mov r9, r8
    r9 = v7040;

    // 0x141a31921: mov r11, qword ptr [rbp - 0xa8]
    r11 = v5069;

    // 0x141a31928: imul rcx, r11
    rcx = t156;

    // 0x141a31936: add rax, rcx
    rax = t157;

    // 0x141a31939: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6288;

    // 0x141a3193d: imul rax, rsi
    rax = v7212;

    // 0x141a31941: mov r8, rdx
    r8 = v7192;

    // 0x141a31944: imul rsi, rdx
    rsi = v7192;

    // 0x141a31948: sub rcx, rax
    rcx = t158;

    // 0x141a31955: add rdx, rcx
    rdx = t159;

    // 0x141a31958: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5529;

    // 0x141a3195c: imul rdx, rdi
    rdx = v7242;

    // 0x141a31960: mov r14, qword ptr [rbp - 0x10]
    r14 = v5733;

    // 0x141a31964: or rdi, r14
    rdi = v7250;

    // 0x141a31967: mov r10, qword ptr [rbp - 0x50]
    r10 = v4387;

    // 0x141a3196b: sub r10, r9
    r10 = t160;

    // 0x141a3196e: sub r10, rsi
    r10 = t161;

    // 0x141a31971: imul r10, rdi
    r10 = v7275;

    // 0x141a31975: lea rdi, [rsi + r9]
    rdi = t162;

    // 0x141a3197c: mov rsi, r8
    rsi = v7289;

    // 0x141a3197f: add rdi, r10
    rdi = t163;

    // 0x141a31982: sub rsi, r10
    rsi = t164;

    // 0x141a3198a: add rsi, rdi
    rsi = v7299;

    // 0x141a319ab: sub r13, rsi
    r13 = v6144;

    // 0x141a319ae: mov r9, qword ptr [rbp - 0x88]
    r9 = v2792;

    // 0x141a319b5: add rsi, r9
    rsi = v7360;

    // 0x141a319c5: mov r10, qword ptr [rbp - 0x60]
    r10 = v6049;

    // 0x141a319cd: sub r13, rdi
    r13 = v7352;

    // 0x141a319da: add r8, r13
    r8 = t165;

    // 0x141a319dd: add rdi, rsi
    rdi = v7362;

    // 0x141a319f1: add rsi, r8
    rsi = v7414;

    // 0x141a31a43: imul rsi, r11
    rsi = t166;

    // 0x141a31a47: sub rcx, rdx
    rcx = t167;

    // 0x141a31a54: add rdi, rcx
    rdi = t168;

    // 0x141a31a5b: sub rcx, rdi
    rcx = v7506;

    // 0x141a31a68: add r8, rcx
    r8 = t169;

    // 0x141a31a6f: sub rcx, r8
    rcx = v7528;

    // 0x141a31a7c: add r9, rcx
    r9 = t170;

    // 0x141a31a83: add rsi, qword ptr [rbp - 0x68]
    rsi = t171;

    // 0x141a31a87: add rsi, rax
    rsi = t172;

    // 0x141a31a8a: add rsi, rdx
    rsi = t173;

    // 0x141a31a8d: add rsi, rdi
    rsi = v7588;

    // 0x141a31a90: add rsi, r8
    rsi = v7596;

    // 0x141a31a93: add rsi, r9
    rsi = v7604;

    // 0x141a31a96: add rsi, qword ptr [rbp - 0x18]
    rsi = t174;

    // 0x141a31aa4: add rax, rsi
    rax = t175;

    // 0x141a31aae: pop rbp
    rbp = v2057;

    // 0x1403b1c37: mov rsp, r12
    rsp = v7070;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6495;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6616;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6643;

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
    r9 = v6936;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7019;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7171;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7319;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7670;

    // 0x14014ff7b: mov rax, rcx
    rax = v7664;

    // 0x14014ff88: mov r10, rsi
    r10 = v7798;

    // 0x14014ff8b: imul r10, r8
    r10 = t176;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7806;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t177;

    // 0x14014ff96: mov rcx, r10
    rcx = v7806;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t178;

    // 0x14014ff9d: shr rbx, cl
    rbx = t179;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7720;

    // 0x14014ffa3: xor rbx, r10
    rbx = t180;

    // 0x14014ffa6: imul rbx, r8
    rbx = t181;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t182;

    // 0x14014ffad: shl rax, 0x30
    rax = t183;

    // 0x14014ffb1: or rax, r9
    rax = t184;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t185;

    // 0x14014ffc9: neg rcx
    rcx = t186;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t187;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t188;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t189;

    // 0x14014fff8: imul rdx, rbx
    rdx = t190;

    // 0x140150003: sub r9, rdx
    r9 = t191;

    // 0x140150006: mov rdx, rax
    rdx = v7862;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v7925;

    // 0x140097d94: mov rax, rcx
    rax = v7902;

    // 0x140097da1: mov r10, rcx
    r10 = v7902;

    // 0x140097da4: imul r10, rdx
    r10 = t192;

    // 0x140097da8: mov rsi, r10
    rsi = v7983;

    // 0x140097dab: shr rsi, 0x20
    rsi = t193;

    // 0x140097daf: mov rcx, r10
    rcx = v7983;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t194;

    // 0x140097db6: shr rsi, cl
    rsi = t195;

    // 0x140097db9: xor rsi, r10
    rsi = t196;

    // 0x140097dbc: imul rsi, rdx
    rsi = t197;

    // 0x140097dc0: xor rsi, rax
    rsi = t198;

    // 0x140097dcd: imul rax, rsi
    rax = t199;

    // 0x140097ddb: xor rcx, rax
    rcx = t200;

    // 0x140097de8: imul rax, rsi
    rax = t201;

    // 0x140097df6: xor r11, rax
    r11 = t202;

    // 0x140097e03: imul rax, rsi
    rax = t203;

    // 0x140097e11: xor rsi, rax
    rsi = t204;

    // 0x140097e14: mov r10, rcx
    r10 = v8038;

    // 0x140097e1c: mov rax, r10
    rax = v8075;

    // 0x140097e1f: mul r9
    rax = t205;
    rdx = t206;

    // 0x140097e22: div r8
    rax = t207;
    rdx = t208;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t209;
    *(uint8_t*)0x7fff001fee4e = t210;
    *(uint8_t*)0x7fff001fee4d = t211;
    *(uint8_t*)0x7fff001fee4c = t212;
    *(uint8_t*)0x7fff001fee4b = t213;
    *(uint8_t*)0x7fff001fee4a = t214;
    *(uint8_t*)0x7fff001fee49 = t215;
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
    *(uint8_t*)0x7fff001fee77 = t216;
    *(uint8_t*)0x7fff001fee76 = t217;
    *(uint8_t*)0x7fff001fee75 = t218;
    *(uint8_t*)0x7fff001fee74 = t219;
    *(uint8_t*)0x7fff001fee73 = t220;
    *(uint8_t*)0x7fff001fee72 = t221;
    *(uint8_t*)0x7fff001fee71 = t222;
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
    *(uint8_t*)0x7fff001fee97 = t223;
    *(uint8_t*)0x7fff001fee96 = t224;
    *(uint8_t*)0x7fff001fee95 = t225;
    *(uint8_t*)0x7fff001fee94 = t226;
    *(uint8_t*)0x7fff001fee93 = t227;
    *(uint8_t*)0x7fff001fee92 = t228;
    *(uint8_t*)0x7fff001fee91 = t229;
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
    *(uint8_t*)0x7fff001feecf = t230;
    *(uint8_t*)0x7fff001feece = t231;
    *(uint8_t*)0x7fff001feecd = t232;
    *(uint8_t*)0x7fff001feecc = t233;
    *(uint8_t*)0x7fff001feecb = t234;
    *(uint8_t*)0x7fff001feeca = t235;
    *(uint8_t*)0x7fff001feec9 = t236;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t237;
    *(uint8_t*)0x7fff001fee26 = t238;
    *(uint8_t*)0x7fff001fee25 = t239;
    *(uint8_t*)0x7fff001fee24 = t240;
    *(uint8_t*)0x7fff001fee23 = t241;
    *(uint8_t*)0x7fff001fee22 = t242;
    *(uint8_t*)0x7fff001fee21 = t243;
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
    *(uint8_t*)0x7fff001fef2f = t244;
    *(uint8_t*)0x7fff001fef2e = t245;
    *(uint8_t*)0x7fff001fef2d = t246;
    *(uint8_t*)0x7fff001fef2c = t247;
    *(uint8_t*)0x7fff001fef2b = t248;
    *(uint8_t*)0x7fff001fef2a = t249;
    *(uint8_t*)0x7fff001fef29 = t250;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t251;
    *(uint8_t*)0x7fff001fef3e = t252;
    *(uint8_t*)0x7fff001fef3d = t253;
    *(uint8_t*)0x7fff001fef3c = t254;
    *(uint8_t*)0x7fff001fef3b = t255;
    *(uint8_t*)0x7fff001fef3a = t256;
    *(uint8_t*)0x7fff001fef39 = t257;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t258;
    *(uint8_t*)0x7fff001fef46 = t259;
    *(uint8_t*)0x7fff001fef45 = t260;
    *(uint8_t*)0x7fff001fef44 = t261;
    *(uint8_t*)0x7fff001fef43 = t262;
    *(uint8_t*)0x7fff001fef42 = t263;
    *(uint8_t*)0x7fff001fef41 = t264;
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
    *(uint8_t*)0x7fff001fef67 = t265;
    *(uint8_t*)0x7fff001fef66 = t266;
    *(uint8_t*)0x7fff001fef65 = t267;
    *(uint8_t*)0x7fff001fef64 = t268;
    *(uint8_t*)0x7fff001fef63 = t269;
    *(uint8_t*)0x7fff001fef62 = t270;
    *(uint8_t*)0x7fff001fef61 = t271;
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
    *(uint8_t*)0x7fff001fef97 = t272;
    *(uint8_t*)0x7fff001fef96 = t273;
    *(uint8_t*)0x7fff001fef95 = t274;
    *(uint8_t*)0x7fff001fef94 = t275;
    *(uint8_t*)0x7fff001fef93 = t276;
    *(uint8_t*)0x7fff001fef92 = t277;
    *(uint8_t*)0x7fff001fef91 = t278;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t279;
    *(uint8_t*)0x7fff001fef9e = t280;
    *(uint8_t*)0x7fff001fef9d = t281;
    *(uint8_t*)0x7fff001fef9c = t282;
    *(uint8_t*)0x7fff001fef9b = t283;
    *(uint8_t*)0x7fff001fef9a = t284;
    *(uint8_t*)0x7fff001fef99 = t285;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t286;
    *(uint8_t*)0x7fff001fefb6 = t287;
    *(uint8_t*)0x7fff001fefb5 = t288;
    *(uint8_t*)0x7fff001fefb4 = t289;
    *(uint8_t*)0x7fff001fefb3 = t290;
    *(uint8_t*)0x7fff001fefb2 = t291;
    *(uint8_t*)0x7fff001fefb1 = t292;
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

    // 0x140438850: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140037735: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140037746: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141a30aa6: push rbp
    *(uint8_t*)0x7fff001fee37 = t265;
    *(uint8_t*)0x7fff001fee36 = t266;
    *(uint8_t*)0x7fff001fee35 = t267;
    *(uint8_t*)0x7fff001fee34 = t268;
    *(uint8_t*)0x7fff001fee33 = t269;
    *(uint8_t*)0x7fff001fee32 = t270;
    *(uint8_t*)0x7fff001fee31 = t271;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a30ab5: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x95;
    *(uint8_t*)0x7fff001fedae = 0xf4;
    *(uint8_t*)0x7fff001fedad = 0x3e;
    *(uint8_t*)0x7fff001fedac = 0x25;
    *(uint8_t*)0x7fff001fedab = 0x4e;
    *(uint8_t*)0x7fff001fedaa = 0xdc;
    *(uint8_t*)0x7fff001feda9 = 0xb3;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x141a30ac1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t293;
    *(uint8_t*)0x7fff001fee06 = t294;
    *(uint8_t*)0x7fff001fee05 = t295;
    *(uint8_t*)0x7fff001fee04 = t296;
    *(uint8_t*)0x7fff001fee03 = t297;
    *(uint8_t*)0x7fff001fee02 = t298;
    *(uint8_t*)0x7fff001fee01 = t299;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x141a30aec: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfbbcb6fbd6aa3d75;

    // 0x141a30aef: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141a30aff: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfbbcb6fbd6aa3d76;

    // 0x141a30b09: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2862;

    // 0x141a30b19: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x2611fe0df1c24108;

    // 0x141a30b20: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2894;

    // 0x141a30b30: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x2611fe0df1c24107;

    // 0x141a30b3a: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2924;

    // 0x141a30b73: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t300;
    *(uint8_t*)0x7fff001fed56 = t301;
    *(uint8_t*)0x7fff001fed55 = t302;
    *(uint8_t*)0x7fff001fed54 = t303;
    *(uint8_t*)0x7fff001fed53 = t304;
    *(uint8_t*)0x7fff001fed52 = t305;
    *(uint8_t*)0x7fff001fed51 = t306;
    *(uint64_t*)0x7fff001fed50 = v2992;

    // 0x141a30b7f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t307;
    *(uint8_t*)0x7fff001fedb6 = t308;
    *(uint8_t*)0x7fff001fedb5 = t309;
    *(uint8_t*)0x7fff001fedb4 = t310;
    *(uint8_t*)0x7fff001fedb3 = t311;
    *(uint8_t*)0x7fff001fedb2 = t312;
    *(uint8_t*)0x7fff001fedb1 = t313;
    *(uint64_t*)0x7fff001fedb0 = v3005;

    // 0x141a30b8b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t314;
    *(uint8_t*)0x7fff001fed7e = t315;
    *(uint8_t*)0x7fff001fed7d = t316;
    *(uint8_t*)0x7fff001fed7c = t317;
    *(uint8_t*)0x7fff001fed7b = t318;
    *(uint8_t*)0x7fff001fed7a = t319;
    *(uint8_t*)0x7fff001fed79 = t320;
    *(uint64_t*)0x7fff001fed78 = v3018;

    // 0x141a30b9a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3031;

    // 0x141a30ba6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v3044;

    // 0x141a30bb2: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t321;
    *(uint8_t*)0x7fff001fed3e = t322;
    *(uint8_t*)0x7fff001fed3d = t323;
    *(uint8_t*)0x7fff001fed3c = t324;
    *(uint8_t*)0x7fff001fed3b = t325;
    *(uint8_t*)0x7fff001fed3a = t326;
    *(uint8_t*)0x7fff001fed39 = t327;
    *(uint64_t*)0x7fff001fed38 = v3057;

    // 0x141a30bc1: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3070;

    // 0x141a30bd0: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t328;
    *(uint8_t*)0x7fff001fed2e = t329;
    *(uint8_t*)0x7fff001fed2d = t330;
    *(uint8_t*)0x7fff001fed2c = t331;
    *(uint8_t*)0x7fff001fed2b = t332;
    *(uint8_t*)0x7fff001fed2a = t333;
    *(uint8_t*)0x7fff001fed29 = t334;
    *(uint64_t*)0x7fff001fed28 = v3083;

    // 0x141a30bdf: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t335;
    *(uint8_t*)0x7fff001fed16 = t336;
    *(uint8_t*)0x7fff001fed15 = t337;
    *(uint8_t*)0x7fff001fed14 = t338;
    *(uint8_t*)0x7fff001fed13 = t339;
    *(uint8_t*)0x7fff001fed12 = t340;
    *(uint8_t*)0x7fff001fed11 = t341;
    *(uint64_t*)0x7fff001fed10 = v3096;

    // 0x141a30bee: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t342;
    *(uint8_t*)0x7fff001fed0e = t343;
    *(uint8_t*)0x7fff001fed0d = t344;
    *(uint8_t*)0x7fff001fed0c = t345;
    *(uint8_t*)0x7fff001fed0b = t346;
    *(uint8_t*)0x7fff001fed0a = t347;
    *(uint8_t*)0x7fff001fed09 = t348;
    *(uint64_t*)0x7fff001fed08 = v3109;

    // 0x141a30c85: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3267;

    // 0x141a30ca1: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3311;

    // 0x141a30cb5: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v3124;

    // 0x141a30cde: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v3293;

    // 0x141a30cf6: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3422;

    // 0x141a30d43: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a30d4a: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3526;

    // 0x141a30d7d: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3550;

    // 0x141a30db2: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x87;
    *(uint8_t*)0x7fff001fedde = 0xe8;
    *(uint8_t*)0x7fff001feddd = 0xbc;
    *(uint8_t*)0x7fff001feddc = 0xb1;
    *(uint8_t*)0x7fff001feddb = 0xe4;
    *(uint8_t*)0x7fff001fedda = 0x8;
    *(uint8_t*)0x7fff001fedd9 = 0x93;
    *(uint64_t*)0x7fff001fedd8 = v2820;

    // 0x141a30dd8: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x141a30de9: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3717;

    // 0x141a30e98: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3911;

    // 0x141a30ece: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x38;
    *(uint8_t*)0x7fff001fed9e = 0x6c;
    *(uint8_t*)0x7fff001fed9d = 0x5b;
    *(uint8_t*)0x7fff001fed9c = 0x36;
    *(uint8_t*)0x7fff001fed9b = 0x8a;
    *(uint8_t*)0x7fff001fed9a = 0x2a;
    *(uint8_t*)0x7fff001fed99 = 0x9f;
    *(uint64_t*)0x7fff001fed98 = v3887;

    // 0x141a30ee2: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4002;

    // 0x141a30f15: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3802;

    // 0x141a30f34: mov qword ptr [r13 + r10], r12
    *(uint8_t*)0xdf = 0x0;
    *(uint8_t*)0xde = 0x0;
    *(uint8_t*)0xdd = 0x0;
    *(uint8_t*)0xdc = 0x0;
    *(uint8_t*)0xdb = 0x0;
    *(uint8_t*)0xda = 0x0;
    *(uint8_t*)0xd9 = 0x0;
    *(uint64_t*)0xd8 = v3802;

    // 0x141a30f50: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4146;

    // 0x141a30fa0: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4237;

    // 0x141a30ff4: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v4179;

    // 0x141a31022: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4387;

    // 0x141a31147: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4704;

    // 0x141a31270: cmp r8, rax
    *(bytes<0>*)<sym> = t349;

    // 0x141a3127b: and eax, edx
    *(bytes<0>*)<sym> = t350;

    // 0x141a31280: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t351;
    *(uint8_t*)0x7fff001fed8e = t352;
    *(uint8_t*)0x7fff001fed8d = t353;
    *(uint8_t*)0x7fff001fed8c = t354;
    *(uint8_t*)0x7fff001fed8b = t355;
    *(uint8_t*)0x7fff001fed8a = t356;
    *(uint8_t*)0x7fff001fed89 = t357;
    *(uint64_t*)0x7fff001fed88 = v5069;

    // 0x141a31342: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v5288;

    // 0x141a3139b: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x11afb986860ba349;

    // 0x141a313af: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5412;

    // 0x141a313e2: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x6;
    *(uint8_t*)0x7fff001fed96 = 0x35;
    *(uint8_t*)0x7fff001fed95 = 0x56;
    *(uint8_t*)0x7fff001fed94 = 0x42;
    *(uint8_t*)0x7fff001fed93 = 0x6a;
    *(uint8_t*)0x7fff001fed92 = 0x40;
    *(uint8_t*)0x7fff001fed91 = 0x9d;
    *(uint64_t*)0x7fff001fed90 = v5483;

    // 0x141a31402: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5529;

    // 0x141a31484: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x38;
    *(uint8_t*)0x7fff001fedee = 0x67;
    *(uint8_t*)0x7fff001feded = 0x5c;
    *(uint8_t*)0x7fff001fedec = 0xbb;
    *(uint8_t*)0x7fff001fedeb = 0xbb;
    *(uint8_t*)0x7fff001fedea = 0x99;
    *(uint8_t*)0x7fff001fede9 = 0xed;
    *(uint64_t*)0x7fff001fede8 = v5686;

    // 0x141a314aa: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5733;

    // 0x141a315c3: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6049;

    // 0x141a31644: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6091;

    // 0x141a3164b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t358;
    *(uint8_t*)0x7fff001fee1e = t359;
    *(uint8_t*)0x7fff001fee1d = t360;
    *(uint8_t*)0x7fff001fee1c = t361;
    *(uint8_t*)0x7fff001fee1b = t362;
    *(uint8_t*)0x7fff001fee1a = t363;
    *(uint8_t*)0x7fff001fee19 = t364;
    *(uint64_t*)0x7fff001fee18 = v6246;

    // 0x141a3166f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6288;

    // 0x141a31752: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6482;

    // 0x141a3179d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a317a9: cmp r12, rcx
    *(bytes<0>*)<sym> = v6675;

    // 0x141a317fc: or eax, r12d
    *(bytes<0>*)<sym> = t365;

    // 0x141a317ff: cmp r8, rsi
    *(bytes<0>*)<sym> = t366;

    // 0x141a31802: adc edx, r12d
    *(bytes<0>*)<sym> = t367;

    // 0x141a31808: cmp r8, r14
    *(bytes<0>*)<sym> = v6801;

    // 0x141a3180b: sbb edx, eax
    *(bytes<0>*)<sym> = t368;

    // 0x141a318c7: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t369;
    *(uint8_t*)0x7fff001fee46 = t370;
    *(uint8_t*)0x7fff001fee45 = t371;
    *(uint8_t*)0x7fff001fee44 = t372;
    *(uint8_t*)0x7fff001fee43 = t373;
    *(uint8_t*)0x7fff001fee42 = t374;
    *(uint8_t*)0x7fff001fee41 = t375;
    *(uint64_t*)0x7fff001fee40 = v7072;

    // 0x141a318cb: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t376;
    *(uint8_t*)0x7fff001fee4e = t377;
    *(uint8_t*)0x7fff001fee4d = t378;
    *(uint8_t*)0x7fff001fee4c = t379;
    *(uint8_t*)0x7fff001fee4b = t380;
    *(uint8_t*)0x7fff001fee4a = t381;
    *(uint8_t*)0x7fff001fee49 = t382;
    *(uint64_t*)0x7fff001fee48 = v6495;

    // 0x141a318d0: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t383;
    *(uint8_t*)0x7fff001fee76 = t384;
    *(uint8_t*)0x7fff001fee75 = t385;
    *(uint8_t*)0x7fff001fee74 = t386;
    *(uint8_t*)0x7fff001fee73 = t387;
    *(uint8_t*)0x7fff001fee72 = t388;
    *(uint8_t*)0x7fff001fee71 = t389;
    *(uint64_t*)0x7fff001fee70 = v6616;

    // 0x141a318d5: mov qword ptr [r12 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t390;
    *(uint8_t*)0x7fff001fee96 = t391;
    *(uint8_t*)0x7fff001fee95 = t392;
    *(uint8_t*)0x7fff001fee94 = t393;
    *(uint8_t*)0x7fff001fee93 = t394;
    *(uint8_t*)0x7fff001fee92 = t395;
    *(uint8_t*)0x7fff001fee91 = t396;
    *(uint64_t*)0x7fff001fee90 = v6643;

    // 0x141a318da: mov qword ptr [r12 + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t397;
    *(uint8_t*)0x7fff001fef2e = t398;
    *(uint8_t*)0x7fff001fef2d = t399;
    *(uint8_t*)0x7fff001fef2c = t400;
    *(uint8_t*)0x7fff001fef2b = t401;
    *(uint8_t*)0x7fff001fef2a = t402;
    *(uint8_t*)0x7fff001fef29 = t403;
    *(uint64_t*)0x7fff001fef28 = v6936;

    // 0x141a318e2: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v7019;

    // 0x141a31902: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t404;
    *(uint8_t*)0x7fff001fef96 = t405;
    *(uint8_t*)0x7fff001fef95 = t406;
    *(uint8_t*)0x7fff001fef94 = t407;
    *(uint8_t*)0x7fff001fef93 = t408;
    *(uint8_t*)0x7fff001fef92 = t409;
    *(uint8_t*)0x7fff001fef91 = t410;
    *(uint64_t*)0x7fff001fef90 = v7171;

    // 0x141a3198d: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t411;
    *(uint8_t*)0x7fff001fefb6 = t412;
    *(uint8_t*)0x7fff001fefb5 = t413;
    *(uint8_t*)0x7fff001fefb4 = t414;
    *(uint8_t*)0x7fff001fefb3 = t415;
    *(uint8_t*)0x7fff001fefb2 = t416;
    *(uint8_t*)0x7fff001fefb1 = t417;
    *(uint64_t*)0x7fff001fefb0 = v7319;

    // 0x141a319f4: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v7426;

    // 0x141a31a06: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v7445;

    // 0x141a31a18: mov qword ptr [r12 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v7458;

    // 0x141a31a31: mov qword ptr [r12 + 0x1b0], rsi
    *(uint64_t*)0x7fff001feff0 = v7481;

    // 0x1403b1c3a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x1c;
    *(uint64_t*)0x7fff001fee38 = 0x1403b1c3f;

    // 0x1403b1c47: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x1c;
    *(uint64_t*)0x7fff001feff8 = 0x1403b1c4b;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t418;
    *(uint8_t*)0x7fff001feff6 = t419;
    *(uint8_t*)0x7fff001feff5 = t420;
    *(uint8_t*)0x7fff001feff4 = t421;
    *(uint8_t*)0x7fff001feff3 = t422;
    *(uint8_t*)0x7fff001feff2 = t423;
    *(uint8_t*)0x7fff001feff1 = t424;
    *(uint64_t*)0x7fff001feff0 = v7676;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t425;
    *(uint8_t*)0x7fff001fefee = t426;
    *(uint8_t*)0x7fff001fefed = t427;
    *(uint8_t*)0x7fff001fefec = t428;
    *(uint8_t*)0x7fff001fefeb = t429;
    *(uint8_t*)0x7fff001fefea = t430;
    *(uint8_t*)0x7fff001fefe9 = t431;
    *(uint64_t*)0x7fff001fefe8 = v7684;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t432;
    *(uint8_t*)0x7fff001fefe6 = t433;
    *(uint8_t*)0x7fff001fefe5 = t434;
    *(uint8_t*)0x7fff001fefe4 = t435;
    *(uint8_t*)0x7fff001fefe3 = t436;
    *(uint8_t*)0x7fff001fefe2 = t437;
    *(uint8_t*)0x7fff001fefe1 = t438;
    *(uint64_t*)0x7fff001fefe0 = v7716;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t439;
    *(uint8_t*)0x7fff001fefde = t440;
    *(uint8_t*)0x7fff001fefdd = t441;
    *(uint8_t*)0x7fff001fefdc = t442;
    *(uint8_t*)0x7fff001fefdb = t443;
    *(uint8_t*)0x7fff001fefda = t444;
    *(uint8_t*)0x7fff001fefd9 = t445;
    *(uint64_t*)0x7fff001fefd8 = v7714;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t446;
    *(uint8_t*)0x7fff001fefa6 = t447;
    *(uint8_t*)0x7fff001fefa5 = t448;
    *(uint8_t*)0x7fff001fefa4 = t449;
    *(uint8_t*)0x7fff001fefa3 = t450;
    *(uint8_t*)0x7fff001fefa2 = t451;
    *(uint8_t*)0x7fff001fefa1 = t452;
    *(uint64_t*)0x7fff001fefa0 = v7798;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t453;
    *(uint8_t*)0x7fff001fef9e = t454;
    *(uint8_t*)0x7fff001fef9d = t455;
    *(uint8_t*)0x7fff001fef9c = t456;
    *(uint8_t*)0x7fff001fef9b = t457;
    *(uint8_t*)0x7fff001fef9a = t458;
    *(uint8_t*)0x7fff001fef99 = t459;
    *(uint64_t*)0x7fff001fef98 = v7835;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t460;
    *(uint8_t*)0x7fff001fef96 = t461;
    *(uint8_t*)0x7fff001fef95 = t462;
    *(uint8_t*)0x7fff001fef94 = t463;
    *(uint8_t*)0x7fff001fef93 = t464;
    *(uint8_t*)0x7fff001fef92 = t465;
    *(uint8_t*)0x7fff001fef91 = t466;
    *(uint64_t*)0x7fff001fef90 = v7848;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t467;
```
