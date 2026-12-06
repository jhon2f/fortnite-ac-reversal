# Devirtualized pseudocode — chain driver_140475149

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140475149` |
| seed | `0x1694e4fdb8b6b841` |
| insns_emulated | `4000` |
| expected_insns | `2035` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa99c168b1c34e828` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1934 |
| raw mem_writes | 5816 |
| stmts after lifting | 7750 |
| constant-only writes before fold | 5880 |
| constant-only writes after fold  | 5880 |
| byte-stores coalesced | 223 |
| stmts killed by DCE | 5198 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x1df3bbdf43
   rcx = 0xfbad62
   rdx = 0x1df3bbdf43
   r12 = 0x404bbea393a30cbb
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0xa99c168b1c34e82a
```

## CSE common sub-expressions

```
    t1 = (v2990 + v2051)
    t2 = (v4526 ^ v4522)
    t3 = (v4528 * v4522)
    t4 = (v4539 >> 0x3c)
    t5 = (v4548 >> 0x20)
    t6 = (v4550 >> (zext<64>(extract<7:0>(v4541)) & 0x3f))
    t7 = (v4557 ^ v4535)
    t8 = (v4573 ^ v4571)
    t9 = (v4577 * v4571)
   t10 = (v4588 >> 0x3c)
   t11 = (v4597 >> 0x20)
   t12 = (v4599 >> (zext<64>(extract<7:0>(v4590)) & 0x3f))
   t13 = (v4564 * v4522)
   t14 = (v4606 ^ v4584)
   t15 = (v4617 * v4571)
   t16 = (v4624 ^ v4613)
   t17 = (v4637 ^ v4635)
   t18 = (v4639 * v4635)
   t19 = (v4650 >> 0x3c)
   t20 = (v4659 >> 0x20)
   t21 = (v4661 >> (zext<64>(extract<7:0>(v4652)) & 0x3f))
   t22 = (v4675 + v4628)
   t23 = (v4668 ^ v4646)
   t24 = (v4685 * v4635)
   t25 = (v4692 ^ v4613)
   t26 = (v4703 ^ v4696)
   t27 = (v4714 ^ v4712)
   t28 = (v4716 * v4712)
   t29 = (v4727 >> 0x3c)
   t30 = (v4736 >> 0x20)
   t31 = (v4738 >> (zext<64>(extract<7:0>(v4729)) & 0x3f))
   t32 = (v4745 ^ v4723)
   t33 = (v4752 * v4712)
   t34 = (v4759 ^ v4613)
   t35 = (v4770 ^ v4763)
   t36 = (v4772 | v4705)
   t37 = concat(0x0, ((v4808 == 1) ? 0x1 : 0x0))
   t38 = (v4814 ^ v4812)
   t39 = (v4816 * v4812)
   t40 = (v4827 >> 0x3c)
   t41 = (v4836 >> 0x20)
   t42 = (v4838 >> (zext<64>(extract<7:0>(v4829)) & 0x3f))
   t43 = (v4845 ^ v4823)
   t44 = (v4852 * v4812)
   t45 = (v4859 ^ v4613)
   t46 = concat(0x0, ((v4885 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4889)
   t48 = (v4890 * v4677)
   t49 = (v5151 - v4939)
   t50 = (v5161 + v4939)
   t51 = (v5358 - v5350)
   t52 = (v5368 + v5360)
   t53 = (v5664 - v5382)
   t54 = (v5778 - v5382)
   t55 = (v5780 - v5678)
   t56 = (v5796 + v5788)
   t57 = concat(extract<63:8>(v5788), 0x0)
   t58 = (v5912 - v5382)
   t59 = (v5919 - v5678)
   t60 = (v5943 + v5935)
   t61 = (v5666 - v5678)
   t62 = (v5382 + v3024)
   t63 = (v5970 + v5678)
   t64 = (v6024 + v6016)
   t65 = (v6068 * v6070)
   t66 = (v6199 * v6197)
   t67 = (v6201 + v6072)
   t68 = (v6193 * v6066)
   t69 = (v6217 * v6070)
   t70 = (v6232 + v6219)
   t71 = (v6248 + v6240)
   t72 = (v6258 * v6197)
   t73 = (v6250 + v6213)
   t74 = (v6260 + v6213)
   t75 = (v6357 - v6359)
   t76 = -(v6457)
   t77 = (v6502 - v6457)
   t78 = (v6504 - v6476)
   t79 = (v6520 + v6476)
   t80 = (v6457 + v6524)
   t81 = -(v6524)
   t82 = (v6573 - v6359)
   t83 = (v6587 * v6359)
   t84 = (v6589 - v6583)
   t85 = (v6601 + v6583)
   t86 = (v6369 + v6359)
   t87 = (v6571 + v6605)
   t88 = -(v6605)
   t89 = (v6678 + v2994)
   t90 = (v6950 - v6948)
   t91 = -(v6948)
   t92 = (v6966 - v6960)
   t93 = (v6982 + v6960)
   t94 = (v6948 + v6986)
   t95 = -(v6986)
   t96 = (v7033 - v7035)
   t97 = (v7063 + v7035)
   t98 = (v7088 - v7086)
   t99 = -(v7086)
  t100 = (v7100 - v7108)
  t101 = (v7124 * v7086)
  t102 = (v7086 + v7108)
  t103 = (v7126 - v7108)
  t104 = (v7130 + v7120)
  t105 = (v7138 - v7120)
  t106 = (v7174 - v7176)
  t107 = (v7188 + v7176)
  t108 = (v7211 - v7213)
  t109 = (v7223 + v7213)
  t110 = (v7248 * v7250)
  t111 = (v7264 * v7262)
  t112 = (v7266 + v7252)
  t113 = (v7258 * v7246)
  t114 = (v7434 * v7250)
  t115 = (v7436 + v7811)
  t116 = (v7813 + v7804)
  t117 = (v7821 + v7829)
  t118 = (v7844 * v7846)
  t119 = (v7848 + v7811)
  t120 = (v8229 + v7597)
  t121 = (v8247 + v8237)
  t122 = (v8298 ^ v8496)
  t123 = (v8500 * v8496)
  t124 = (v8511 >> 0x3c)
  t125 = (v8520 >> 0x20)
  t126 = (v8522 >> (zext<64>(extract<7:0>(v8513)) & 0x3f))
  t127 = (v8529 ^ v8507)
  t128 = (v8545 ^ v8543)
  t129 = (v8549 * v8543)
  t130 = (v8560 >> 0x3c)
  t131 = (v8569 >> 0x20)
  t132 = (v8571 >> (zext<64>(extract<7:0>(v8562)) & 0x3f))
  t133 = (v8536 * v8496)
  t134 = (v8578 ^ v8556)
  t135 = (v8589 * v8543)
  t136 = (v8585 ^ v8596)
  t137 = (v8607 ^ v8600)
  t138 = concat(0x0, ((v8621 == 0) ? 0x1 : 0x0))
  t139 = (v8660 ^ v8647)
  t140 = (v8662 * v8647)
  t141 = (v8673 >> 0x3c)
  t142 = (v8682 >> 0x20)
  t143 = (v8684 >> (zext<64>(extract<7:0>(v8675)) & 0x3f))
  t144 = (v8691 ^ v8669)
  t145 = (v8698 * v8647)
  t146 = (v8705 ^ v8596)
  t147 = (v8727 ^ v8709)
  t148 = concat(0x0, ((v8741 == 0) ? 0x1 : 0x0))
  t149 = (v8769 ^ v8767)
  t150 = (v8771 * v8767)
  t151 = (v8782 >> 0x3c)
  t152 = (v8791 >> 0x20)
  t153 = (v8793 >> (zext<64>(extract<7:0>(v8784)) & 0x3f))
  t154 = (v8800 ^ v8778)
  t155 = (v8807 * v8767)
  t156 = (v8814 ^ v8596)
  t157 = (v8825 ^ v8818)
  t158 = concat(0x0, ((v8839 == 0) ? 0x1 : 0x0))
  t159 = (v9175 | v8852)
  t160 = (v8754 | v9177)
  t161 = (v9184 | v8483)
  t162 = (v9258 * v9251)
  t163 = (v9264 + v9260)
  t164 = (v9289 * v9276)
  t165 = (v9291 + v7649)
  t166 = (v9274 * v7736)
  t167 = (v9804 ^ v9802)
  t168 = (v9806 * v9802)
  t169 = (v9817 >> 0x3c)
  t170 = (v9826 >> 0x20)
  t171 = (v9828 >> (zext<64>(extract<7:0>(v9819)) & 0x3f))
  t172 = (v9835 ^ v9813)
  t173 = (v9854 * v9802)
  t174 = (v9867 ^ v9865)
  t175 = (v9869 * v9865)
  t176 = (v9880 >> 0x3c)
  t177 = (v9889 >> 0x20)
  t178 = (v9891 >> (zext<64>(extract<7:0>(v9882)) & 0x3f))
  t179 = (v9907 ^ v9905)
  t180 = (v9909 * v9905)
  t181 = (v9920 >> 0x3c)
  t182 = (v9929 >> 0x20)
  t183 = (v9931 >> (zext<64>(extract<7:0>(v9922)) & 0x3f))
  t184 = (v9898 ^ v9876)
  t185 = (v9945 * v9865)
  t186 = (v9938 ^ v9916)
  t187 = (v9956 * v9905)
  t188 = (v9861 ^ v9952)
  t189 = (v9985 + v9967)
  t190 = (v9963 ^ v9952)
  t191 = (v10002 ^ v9995)
  t192 = concat(0x0, ((v10016 == 0) ? 0x1 : 0x0))
  t193 = (v10033 ^ v10031)
  t194 = (v10035 * v10031)
  t195 = (v10046 >> 0x3c)
  t196 = (v10055 >> 0x20)
  t197 = (v10057 >> (zext<64>(extract<7:0>(v10048)) & 0x3f))
  t198 = (v10064 ^ v10042)
  t199 = (v10168 * v10031)
  t200 = (v10175 ^ v9952)
  t201 = (v10186 ^ v10179)
  t202 = concat(0x0, ((v10200 == 0) ? 0x1 : 0x0))
  t203 = (v10195 | v10011)
  t204 = concat(0x0, ((v10227 == 1) ? 0x1 : 0x0))
  t205 = (v9800 ^ v10261)
  t206 = (v10263 * v10261)
  t207 = (v10274 >> 0x3c)
  t208 = (v10283 >> 0x20)
  t209 = (v10285 >> (zext<64>(extract<7:0>(v10276)) & 0x3f))
  t210 = (v10292 ^ v10270)
  t211 = (v10312 * v10261)
  t212 = (v10319 ^ v9952)
  t213 = concat(0x0, ((v10345 == 0) ? 0x1 : 0x0))
  t214 = concat(0x0, ((v10345 == 1) ? 0x1 : 0x0))
  t215 = zext<?>(v10364)
  t216 = (v10378 ^ v10374)
  t217 = (v10380 * v10374)
  t218 = (v10391 >> 0x3c)
  t219 = (v10400 >> 0x20)
  t220 = (v10402 >> (zext<64>(extract<7:0>(v10393)) & 0x3f))
  t221 = (v10409 ^ v10387)
  t222 = (v10425 ^ v10423)
  t223 = (v10427 * v10423)
  t224 = (v10438 >> 0x3c)
  t225 = (v10447 >> 0x20)
  t226 = (v10449 >> (zext<64>(extract<7:0>(v10440)) & 0x3f))
  t227 = (v10416 * v10374)
  t228 = (v10456 ^ v10434)
  t229 = (v10467 * v10423)
  t230 = (v10474 ^ v10463)
  t231 = (v10487 ^ v10485)
  t232 = (v10489 * v10485)
  t233 = (v10500 >> 0x3c)
  t234 = (v10509 >> 0x20)
  t235 = (v10511 >> (zext<64>(extract<7:0>(v10502)) & 0x3f))
  t236 = (v10525 ^ v10478)
  t237 = (v10518 ^ v10496)
  t238 = (v10534 * v10485)
  t239 = (v10541 ^ v10463)
  t240 = (v10552 ^ v10545)
  t241 = (v10554 | v10527)
  t242 = (v10570 ^ v10568)
  t243 = (v10574 * v10568)
  t244 = (v10585 >> 0x3c)
  t245 = (v10594 >> 0x20)
  t246 = (v10596 >> (zext<64>(extract<7:0>(v10587)) & 0x3f))
  t247 = (v10603 ^ v10581)
  t248 = (v10610 * v10568)
  t249 = (v10617 ^ v10463)
  t250 = (v10628 ^ v10621)
  t251 = (v9987 * v10372)
  t252 = (v10654 - v10637)
  t253 = (v10630 | v10561)
  t254 = concat(0x0, ((v10686 == 1) ? 0x1 : 0x0))
  t255 = (v10714 ^ v10712)
  t256 = (v10716 * v10712)
  t257 = (v10727 >> 0x3c)
  t258 = (v10736 >> 0x20)
  t259 = (v10738 >> (zext<64>(extract<7:0>(v10729)) & 0x3f))
  t260 = (v10745 ^ v10723)
  t261 = (v10752 * v10712)
  t262 = (v10759 ^ v10463)
  t263 = (v10789 - v10781)
  t264 = (v10799 + v10791)
  t265 = (v10821 | v8616)
  t266 = (v10858 - v10813)
  t267 = (v10823 | v8834)
  t268 = concat(0x0, ((v10886 == 1) ? 0x1 : 0x0))
  t269 = (v10912 ^ v10910)
  t270 = (v10914 * v10910)
  t271 = (v10925 >> 0x3c)
  t272 = (v10934 >> 0x20)
  t273 = (v10936 >> (zext<64>(extract<7:0>(v10927)) & 0x3f))
  t274 = (v10943 ^ v10921)
  t275 = (v10950 * v10910)
  t276 = (v10957 ^ v8596)
  t277 = (v10979 - v10813)
  t278 = (v11037 + v10989)
  t279 = (v11079 - v10813)
  t280 = (v11105 - v11071)
  t281 = (v11129 + v11121)
  t282 = (v11071 + v10073)
  t283 = (v11147 + v11161)
  t284 = (v11261 * v11263)
  t285 = (v11483 * v9276)
  t286 = concat(extract<63:8>(v10372), 0xaa)
  t287 = (v11529 + v11485)
  t288 = (v11554 * v11556)
  t289 = (v11615 * v11556)
  t290 = (v11649 * v11556)
  t291 = (v11651 * v11586)
  t292 = concat(0x0, (((v8621 == 0) ? 0x1 : 0x0) | v8862))
  t293 = concat(extract<63:8>(v10372), 0xab)
  t294 = concat(0x0, (((v8741 == 0) ? 0x1 : 0x0) | 0x1))
  t295 = concat(0x0, ((((v8741 == 0) ? 0x1 : 0x0) | 0x1) | (((v8621 == 0) ? 0x1 : 0x0) | v8862)))
  t296 = concat(0x0, (((((v8741 == 0) ? 0x1 : 0x0) | 0x1) | (((v8621 == 0) ? 0x1 : 0x0) | v8862)) & 0xab))
  t297 = zext<?>(v11762)
  t298 = (v11772 * v11765)
  t299 = (v11778 + v11774)
  t300 = (v11780 + 0x1)
  t301 = (v11788 * v8300)
  t302 = (v11810 | v10347)
  t303 = (v11819 | v11812)
  t304 = (v12000 * v10372)
  t305 = (v12008 + v11991)
  t306 = (v12020 - v12012)
  t307 = (v12108 - v12012)
  t308 = (v12147 + v12139)
  t309 = (v12225 + v12217)
  t310 = (v12286 * v12288)
  t311 = (v11847 * v12288)
  t312 = (v12300 * v12294)
  t313 = (v12302 + v12290)
  t314 = (v12288 * v12298)
  t315 = (v12294 * v12284)
  t316 = (v12318 + v12314)
  t317 = (v12788 * v12790)
  t318 = (v12796 * v12790)
  t319 = (v12937 - v12944)
  t320 = (v12946 - v12954)
  t321 = (v12964 + v12956)
  t322 = (v12986 - v12978)
  t323 = (v12996 + v12988)
  t324 = (v13012 - v13010)
  t325 = (v11058 - v12978)
  t326 = (v13050 + v13042)
  t327 = (v13010 + v12944)
  t328 = (v13080 + v13072)
  t329 = (v13109 + v10763)
  t330 = (v13125 + v13123)
  t331 = (v13135 + v13127)
  t332 = (v13164 * v12754)
  t333 = (v13170 * v12754)
  t334 = (v13176 + v13172)
  t335 = (v13198 + v13190)
  t336 = (v13220 + v13212)
  t337 = (v13234 + v13242)
  t338 = (v13244 + 0xf0bee)
  t339 = (v13166 + v13123)
  t340 = (v13304 + v13296)
  t341 = (v13306 + v12576)
  t342 = extract<63:56>(v2048)
  t343 = extract<55:48>(v2048)
  t344 = extract<47:40>(v2048)
  t345 = extract<39:32>(v2048)
  t346 = extract<31:24>(v2048)
  t347 = extract<23:16>(v2048)
  t348 = extract<15:8>(v2048)
  t349 = extract<63:56>(v2050)
  t350 = extract<55:48>(v2050)
  t351 = extract<47:40>(v2050)
  t352 = extract<39:32>(v2050)
  t353 = extract<31:24>(v2050)
  t354 = extract<23:16>(v2050)
  t355 = extract<15:8>(v2050)
  t356 = extract<63:56>(v2054)
  t357 = extract<55:48>(v2054)
  t358 = extract<47:40>(v2054)
  t359 = extract<39:32>(v2054)
  t360 = extract<31:24>(v2054)
  t361 = extract<23:16>(v2054)
  t362 = extract<15:8>(v2054)
  t363 = extract<63:56>(v2058)
  t364 = extract<55:48>(v2058)
  t365 = extract<47:40>(v2058)
  t366 = extract<39:32>(v2058)
  t367 = extract<31:24>(v2058)
  t368 = extract<23:16>(v2058)
  t369 = extract<15:8>(v2058)
  t370 = extract<63:56>(v2056)
  t371 = extract<55:48>(v2056)
  t372 = extract<47:40>(v2056)
  t373 = extract<39:32>(v2056)
  t374 = extract<31:24>(v2056)
  t375 = extract<23:16>(v2056)
  t376 = extract<15:8>(v2056)
  t377 = extract<63:56>(v2051)
  t378 = extract<55:48>(v2051)
  t379 = extract<47:40>(v2051)
  t380 = extract<39:32>(v2051)
  t381 = extract<31:24>(v2051)
  t382 = extract<23:16>(v2051)
  t383 = extract<15:8>(v2051)
  t384 = extract<63:56>(v2053)
  t385 = extract<55:48>(v2053)
  t386 = extract<47:40>(v2053)
  t387 = extract<39:32>(v2053)
  t388 = extract<31:24>(v2053)
  t389 = extract<23:16>(v2053)
  t390 = extract<15:8>(v2053)
  t391 = extract<63:56>(v2055)
  t392 = extract<55:48>(v2055)
  t393 = extract<47:40>(v2055)
  t394 = extract<39:32>(v2055)
  t395 = extract<31:24>(v2055)
  t396 = extract<23:16>(v2055)
  t397 = extract<15:8>(v2055)
  t398 = extract<63:56>(v2057)
  t399 = extract<55:48>(v2057)
  t400 = extract<47:40>(v2057)
  t401 = extract<39:32>(v2057)
  t402 = extract<31:24>(v2057)
  t403 = extract<23:16>(v2057)
  t404 = extract<15:8>(v2057)
  t405 = extract<63:56>(v2403)
  t406 = extract<55:48>(v2403)
  t407 = extract<47:40>(v2403)
  t408 = extract<39:32>(v2403)
  t409 = extract<31:24>(v2403)
  t410 = extract<23:16>(v2403)
  t411 = extract<15:8>(v2403)
  t412 = extract<63:56>(v2059)
  t413 = extract<55:48>(v2059)
  t414 = extract<47:40>(v2059)
  t415 = extract<39:32>(v2059)
  t416 = extract<31:24>(v2059)
  t417 = extract<23:16>(v2059)
  t418 = extract<15:8>(v2059)
  t419 = extract<63:56>(v2049)
  t420 = extract<55:48>(v2049)
  t421 = extract<47:40>(v2049)
  t422 = extract<39:32>(v2049)
  t423 = extract<31:24>(v2049)
  t424 = extract<23:16>(v2049)
  t425 = extract<15:8>(v2049)
  t426 = extract<63:56>(v2994)
  t427 = extract<55:48>(v2994)
  t428 = extract<47:40>(v2994)
  t429 = extract<39:32>(v2994)
  t430 = extract<31:24>(v2994)
  t431 = extract<23:16>(v2994)
  t432 = extract<15:8>(v2994)
  t433 = extract<63:56>(v3037)
  t434 = extract<55:48>(v3037)
  t435 = extract<47:40>(v3037)
  t436 = extract<39:32>(v3037)
  t437 = extract<31:24>(v3037)
  t438 = extract<23:16>(v3037)
  t439 = extract<15:8>(v3037)
  t440 = extract<63:56>(v3050)
  t441 = extract<55:48>(v3050)
  t442 = extract<47:40>(v3050)
  t443 = extract<39:32>(v3050)
  t444 = extract<31:24>(v3050)
  t445 = extract<23:16>(v3050)
  t446 = extract<15:8>(v3050)
  t447 = extract<63:56>(v3076)
  t448 = extract<55:48>(v3076)
  t449 = extract<47:40>(v3076)
  t450 = extract<39:32>(v3076)
  t451 = extract<31:24>(v3076)
  t452 = extract<23:16>(v3076)
  t453 = extract<15:8>(v3076)
  t454 = extract<63:56>(v3089)
  t455 = extract<55:48>(v3089)
  t456 = extract<47:40>(v3089)
  t457 = extract<39:32>(v3089)
  t458 = extract<31:24>(v3089)
  t459 = extract<23:16>(v3089)
  t460 = extract<15:8>(v3089)
  t461 = extract<63:56>(v3128)
  t462 = extract<55:48>(v3128)
  t463 = extract<47:40>(v3128)
  t464 = extract<39:32>(v3128)
  t465 = extract<31:24>(v3128)
  t466 = extract<23:16>(v3128)
  t467 = extract<15:8>(v3128)
  t468 = extract<63:56>(v3141)
  t469 = extract<55:48>(v3141)
  t470 = extract<47:40>(v3141)
  t471 = extract<39:32>(v3141)
  t472 = extract<31:24>(v3141)
  t473 = extract<23:16>(v3141)
  t474 = extract<15:8>(v3141)
  t475 = extract<63:56>(v3154)
  t476 = extract<55:48>(v3154)
  t477 = extract<47:40>(v3154)
  t478 = extract<39:32>(v3154)
  t479 = extract<31:24>(v3154)
  t480 = extract<23:16>(v3154)
  t481 = extract<15:8>(v3154)
  t482 = extract<63:56>(v3167)
  t483 = extract<55:48>(v3167)
  t484 = extract<47:40>(v3167)
  t485 = extract<39:32>(v3167)
  t486 = extract<31:24>(v3167)
  t487 = extract<23:16>(v3167)
  t488 = extract<15:8>(v3167)
  t489 = extract<63:56>(v3180)
  t490 = extract<55:48>(v3180)
  t491 = extract<47:40>(v3180)
  t492 = extract<39:32>(v3180)
  t493 = extract<31:24>(v3180)
  t494 = extract<23:16>(v3180)
  t495 = extract<15:8>(v3180)
  t496 = extract<63:56>(v3193)
  t497 = extract<55:48>(v3193)
  t498 = extract<47:40>(v3193)
  t499 = extract<39:32>(v3193)
  t500 = extract<31:24>(v3193)
  t501 = extract<23:16>(v3193)
  t502 = extract<15:8>(v3193)
  t503 = (v4863 - v4870)
  t504 = (extract<31:0>(v4887) & extract<31:0>(v4810))
  t505 = extract<63:56>(v6040)
  t506 = extract<55:48>(v6040)
  t507 = extract<47:40>(v6040)
  t508 = extract<39:32>(v6040)
  t509 = extract<31:24>(v6040)
  t510 = extract<23:16>(v6040)
  t511 = extract<15:8>(v6040)
  t512 = extract<63:56>(v6306)
  t513 = extract<55:48>(v6306)
  t514 = extract<47:40>(v6306)
  t515 = extract<39:32>(v6306)
  t516 = extract<31:24>(v6306)
  t517 = extract<23:16>(v6306)
  t518 = extract<15:8>(v6306)
  t519 = extract<63:56>(v6552)
  t520 = extract<55:48>(v6552)
  t521 = extract<47:40>(v6552)
  t522 = extract<39:32>(v6552)
  t523 = extract<31:24>(v6552)
  t524 = extract<23:16>(v6552)
  t525 = extract<15:8>(v6552)
  t526 = extract<63:56>(v6613)
  t527 = extract<55:48>(v6613)
  t528 = extract<47:40>(v6613)
  t529 = extract<39:32>(v6613)
  t530 = extract<31:24>(v6613)
  t531 = extract<23:16>(v6613)
  t532 = extract<15:8>(v6613)
  t533 = extract<63:56>(v6659)
  t534 = extract<55:48>(v6659)
  t535 = extract<47:40>(v6659)
  t536 = extract<39:32>(v6659)
  t537 = extract<31:24>(v6659)
  t538 = extract<23:16>(v6659)
  t539 = extract<15:8>(v6659)
  t540 = extract<63:56>(v7067)
  t541 = extract<55:48>(v7067)
  t542 = extract<47:40>(v7067)
  t543 = extract<39:32>(v7067)
  t544 = extract<31:24>(v7067)
  t545 = extract<23:16>(v7067)
  t546 = extract<15:8>(v7067)
  t547 = extract<63:56>(v7192)
  t548 = extract<55:48>(v7192)
  t549 = extract<47:40>(v7192)
  t550 = extract<39:32>(v7192)
  t551 = extract<31:24>(v7192)
  t552 = extract<23:16>(v7192)
  t553 = extract<15:8>(v7192)
  t554 = extract<63:56>(v7227)
  t555 = extract<55:48>(v7227)
  t556 = extract<47:40>(v7227)
  t557 = extract<39:32>(v7227)
  t558 = extract<31:24>(v7227)
  t559 = extract<23:16>(v7227)
  t560 = extract<15:8>(v7227)
  t561 = extract<63:56>(v7270)
  t562 = extract<55:48>(v7270)
  t563 = extract<47:40>(v7270)
  t564 = extract<39:32>(v7270)
  t565 = extract<31:24>(v7270)
  t566 = extract<23:16>(v7270)
  t567 = extract<15:8>(v7270)
  t568 = extract<63:56>(v7289)
  t569 = extract<55:48>(v7289)
  t570 = extract<47:40>(v7289)
  t571 = extract<39:32>(v7289)
  t572 = extract<31:24>(v7289)
  t573 = extract<23:16>(v7289)
  t574 = extract<15:8>(v7289)
  t575 = extract<63:56>(v7597)
  t576 = extract<55:48>(v7597)
  t577 = extract<47:40>(v7597)
  t578 = extract<39:32>(v7597)
  t579 = extract<31:24>(v7597)
  t580 = extract<23:16>(v7597)
  t581 = extract<15:8>(v7597)
  t582 = extract<63:56>(v7610)
  t583 = extract<55:48>(v7610)
  t584 = extract<47:40>(v7610)
  t585 = extract<39:32>(v7610)
  t586 = extract<31:24>(v7610)
  t587 = extract<23:16>(v7610)
  t588 = extract<15:8>(v7610)
  t589 = extract<63:56>(v7623)
  t590 = extract<55:48>(v7623)
  t591 = extract<47:40>(v7623)
  t592 = extract<39:32>(v7623)
  t593 = extract<31:24>(v7623)
  t594 = extract<23:16>(v7623)
  t595 = extract<15:8>(v7623)
  t596 = extract<63:56>(v7649)
  t597 = extract<55:48>(v7649)
  t598 = extract<47:40>(v7649)
  t599 = extract<39:32>(v7649)
  t600 = extract<31:24>(v7649)
  t601 = extract<23:16>(v7649)
  t602 = extract<15:8>(v7649)
  t603 = extract<63:56>(v7662)
  t604 = extract<55:48>(v7662)
  t605 = extract<47:40>(v7662)
  t606 = extract<39:32>(v7662)
  t607 = extract<31:24>(v7662)
  t608 = extract<23:16>(v7662)
  t609 = extract<15:8>(v7662)
  t610 = extract<63:56>(v7025)
  t611 = extract<55:48>(v7025)
  t612 = extract<47:40>(v7025)
  t613 = extract<39:32>(v7025)
  t614 = extract<31:24>(v7025)
  t615 = extract<23:16>(v7025)
  t616 = extract<15:8>(v7025)
  t617 = extract<63:56>(v7712)
  t618 = extract<55:48>(v7712)
  t619 = extract<47:40>(v7712)
  t620 = extract<39:32>(v7712)
  t621 = extract<31:24>(v7712)
  t622 = extract<23:16>(v7712)
  t623 = extract<15:8>(v7712)
  t624 = extract<63:56>(v7166)
  t625 = extract<55:48>(v7166)
  t626 = extract<47:40>(v7166)
  t627 = extract<39:32>(v7166)
  t628 = extract<31:24>(v7166)
  t629 = extract<23:16>(v7166)
  t630 = extract<15:8>(v7166)
  t631 = extract<63:56>(v7736)
  t632 = extract<55:48>(v7736)
  t633 = extract<47:40>(v7736)
  t634 = extract<39:32>(v7736)
  t635 = extract<31:24>(v7736)
  t636 = extract<23:16>(v7736)
  t637 = extract<15:8>(v7736)
  t638 = extract<63:56>(v7749)
  t639 = extract<55:48>(v7749)
  t640 = extract<47:40>(v7749)
  t641 = extract<39:32>(v7749)
  t642 = extract<31:24>(v7749)
  t643 = extract<23:16>(v7749)
  t644 = extract<15:8>(v7749)
  t645 = extract<63:56>(v7890)
  t646 = extract<55:48>(v7890)
  t647 = extract<47:40>(v7890)
  t648 = extract<39:32>(v7890)
  t649 = extract<31:24>(v7890)
  t650 = extract<23:16>(v7890)
  t651 = extract<15:8>(v7890)
  t652 = extract<63:56>(v8271)
  t653 = extract<55:48>(v8271)
  t654 = extract<47:40>(v8271)
  t655 = extract<39:32>(v8271)
  t656 = extract<31:24>(v8271)
  t657 = extract<23:16>(v8271)
  t658 = extract<15:8>(v8271)
  t659 = extract<63:56>(v8616)
  t660 = extract<55:48>(v8616)
  t661 = extract<47:40>(v8616)
  t662 = extract<39:32>(v8616)
  t663 = extract<31:24>(v8616)
  t664 = extract<23:16>(v8616)
  t665 = extract<15:8>(v8616)
  t666 = extract<63:56>(v8547)
  t667 = extract<55:48>(v8547)
  t668 = extract<47:40>(v8547)
  t669 = extract<39:32>(v8547)
  t670 = extract<31:24>(v8547)
  t671 = extract<23:16>(v8547)
  t672 = extract<15:8>(v8547)
  t673 = extract<63:56>(v8596)
  t674 = extract<55:48>(v8596)
  t675 = extract<47:40>(v8596)
  t676 = extract<39:32>(v8596)
  t677 = extract<31:24>(v8596)
  t678 = extract<23:16>(v8596)
  t679 = extract<15:8>(v8596)
  t680 = extract<63:56>(v8736)
  t681 = extract<55:48>(v8736)
  t682 = extract<47:40>(v8736)
  t683 = extract<39:32>(v8736)
  t684 = extract<31:24>(v8736)
  t685 = extract<23:16>(v8736)
  t686 = extract<15:8>(v8736)
  t687 = extract<63:56>(v8834)
  t688 = extract<55:48>(v8834)
  t689 = extract<47:40>(v8834)
  t690 = extract<39:32>(v8834)
  t691 = extract<31:24>(v8834)
  t692 = extract<23:16>(v8834)
  t693 = extract<15:8>(v8834)
  t694 = extract<63:56>(v9276)
  t695 = extract<55:48>(v9276)
  t696 = extract<47:40>(v9276)
  t697 = extract<39:32>(v9276)
  t698 = extract<31:24>(v9276)
  t699 = extract<23:16>(v9276)
  t700 = extract<15:8>(v9276)
  t701 = extract<63:56>(v9295)
  t702 = extract<55:48>(v9295)
  t703 = extract<47:40>(v9295)
  t704 = extract<39:32>(v9295)
  t705 = extract<31:24>(v9295)
  t706 = extract<23:16>(v9295)
  t707 = extract<15:8>(v9295)
  t708 = extract<63:56>(v9343)
  t709 = extract<55:48>(v9343)
  t710 = extract<47:40>(v9343)
  t711 = extract<39:32>(v9343)
  t712 = extract<31:24>(v9343)
  t713 = extract<23:16>(v9343)
  t714 = extract<15:8>(v9343)
  t715 = extract<63:56>(v9967)
  t716 = extract<55:48>(v9967)
  t717 = extract<47:40>(v9967)
  t718 = extract<39:32>(v9967)
  t719 = extract<31:24>(v9967)
  t720 = extract<23:16>(v9967)
  t721 = extract<15:8>(v9967)
  t722 = extract<63:56>(v10073)
  t723 = extract<55:48>(v10073)
  t724 = extract<47:40>(v10073)
  t725 = extract<39:32>(v10073)
  t726 = extract<31:24>(v10073)
  t727 = extract<23:16>(v10073)
  t728 = extract<15:8>(v10073)
  t729 = extract<63:56>(v10086)
  t730 = extract<55:48>(v10086)
  t731 = extract<47:40>(v10086)
  t732 = extract<39:32>(v10086)
  t733 = extract<31:24>(v10086)
  t734 = extract<23:16>(v10086)
  t735 = extract<15:8>(v10086)
  t736 = extract<63:56>(v10099)
  t737 = extract<55:48>(v10099)
  t738 = extract<47:40>(v10099)
  t739 = extract<39:32>(v10099)
  t740 = extract<31:24>(v10099)
  t741 = extract<23:16>(v10099)
  t742 = extract<15:8>(v10099)
  t743 = extract<63:56>(v10125)
  t744 = extract<55:48>(v10125)
  t745 = extract<47:40>(v10125)
  t746 = extract<39:32>(v10125)
  t747 = extract<31:24>(v10125)
  t748 = extract<23:16>(v10125)
  t749 = extract<15:8>(v10125)
  t750 = extract<63:56>(v10138)
  t751 = extract<55:48>(v10138)
  t752 = extract<47:40>(v10138)
  t753 = extract<39:32>(v10138)
  t754 = extract<31:24>(v10138)
  t755 = extract<23:16>(v10138)
  t756 = extract<15:8>(v10138)
  t757 = (v10323 - v10330)
  t758 = (extract<31:0>(v10362) & extract<31:0>(v10259))
  t759 = extract<63:56>(v10763)
  t760 = extract<55:48>(v10763)
  t761 = extract<47:40>(v10763)
  t762 = extract<39:32>(v10763)
  t763 = extract<31:24>(v10763)
  t764 = extract<23:16>(v10763)
  t765 = extract<15:8>(v10763)
  t766 = extract<63:56>(v10961)
  t767 = extract<55:48>(v10961)
  t768 = extract<47:40>(v10961)
  t769 = extract<39:32>(v10961)
  t770 = extract<31:24>(v10961)
  t771 = extract<23:16>(v10961)
  t772 = extract<15:8>(v10961)
  t773 = extract<63:56>(v11171)
  t774 = extract<55:48>(v11171)
  t775 = extract<47:40>(v11171)
  t776 = extract<39:32>(v11171)
  t777 = extract<31:24>(v11171)
  t778 = extract<23:16>(v11171)
  t779 = extract<15:8>(v11171)
  t780 = extract<63:56>(v10372)
  t781 = extract<55:48>(v10372)
  t782 = extract<47:40>(v10372)
  t783 = extract<39:32>(v10372)
  t784 = extract<31:24>(v10364)
  t785 = extract<23:16>(v10364)
  t786 = extract<15:8>(v10364)
  t787 = extract<63:56>(v11533)
  t788 = extract<55:48>(v11533)
  t789 = extract<47:40>(v11533)
  t790 = extract<39:32>(v11533)
  t791 = extract<31:24>(v11533)
  t792 = extract<23:16>(v11533)
  t793 = extract<15:8>(v11533)
  t794 = extract<63:56>(v11701)
  t795 = extract<55:48>(v11701)
  t796 = extract<47:40>(v11701)
  t797 = extract<39:32>(v11701)
  t798 = extract<31:24>(v11701)
  t799 = extract<23:16>(v11701)
  t800 = extract<15:8>(v11701)
  t801 = (((((v8741 == 0) ? 0x1 : 0x0) | 0x1) | (((v8621 == 0) ? 0x1 : 0x0) | v8862)) & 0xab)
  t802 = zext<?>(v11761)
  t803 = extract<63:56>(v11795)
  t804 = extract<55:48>(v11795)
  t805 = extract<47:40>(v11795)
  t806 = extract<39:32>(v11795)
  t807 = extract<31:24>(v11795)
  t808 = extract<23:16>(v11795)
  t809 = extract<15:8>(v11795)
  t810 = extract<63:56>(v12265)
  t811 = extract<55:48>(v12265)
  t812 = extract<47:40>(v12265)
  t813 = extract<39:32>(v12265)
  t814 = extract<31:24>(v12265)
  t815 = extract<23:16>(v12265)
  t816 = extract<15:8>(v12265)
  t817 = extract<63:56>(v12576)
  t818 = extract<55:48>(v12576)
  t819 = extract<47:40>(v12576)
  t820 = extract<39:32>(v12576)
  t821 = extract<31:24>(v12576)
  t822 = extract<23:16>(v12576)
  t823 = extract<15:8>(v12576)
  t824 = extract<63:56>(v12613)
  t825 = extract<55:48>(v12613)
  t826 = extract<47:40>(v12613)
  t827 = extract<39:32>(v12613)
  t828 = extract<31:24>(v12613)
  t829 = extract<23:16>(v12613)
  t830 = extract<15:8>(v12613)
  t831 = extract<63:56>(v12626)
  t832 = extract<55:48>(v12626)
  t833 = extract<47:40>(v12626)
  t834 = extract<39:32>(v12626)
  t835 = extract<31:24>(v12626)
  t836 = extract<23:16>(v12626)
  t837 = extract<15:8>(v12626)
  t838 = extract<63:56>(v12639)
  t839 = extract<55:48>(v12639)
  t840 = extract<47:40>(v12639)
  t841 = extract<39:32>(v12639)
  t842 = extract<31:24>(v12639)
  t843 = extract<23:16>(v12639)
  t844 = extract<15:8>(v12639)
  t845 = extract<63:56>(v12241)
  t846 = extract<55:48>(v12241)
  t847 = extract<47:40>(v12241)
  t848 = extract<39:32>(v12241)
  t849 = extract<31:24>(v12241)
  t850 = extract<23:16>(v12241)
  t851 = extract<15:8>(v12241)
  t852 = extract<63:56>(v12676)
  t853 = extract<55:48>(v12676)
  t854 = extract<47:40>(v12676)
  t855 = extract<39:32>(v12676)
  t856 = extract<31:24>(v12676)
  t857 = extract<23:16>(v12676)
  t858 = extract<15:8>(v12676)
  t859 = extract<63:56>(v12372)
  t860 = extract<55:48>(v12372)
  t861 = extract<47:40>(v12372)
  t862 = extract<39:32>(v12372)
  t863 = extract<31:24>(v12372)
  t864 = extract<23:16>(v12372)
  t865 = extract<15:8>(v12372)
  t866 = extract<63:56>(v12700)
  t867 = extract<55:48>(v12700)
  t868 = extract<47:40>(v12700)
  t869 = extract<39:32>(v12700)
  t870 = extract<31:24>(v12700)
  t871 = extract<23:16>(v12700)
  t872 = extract<15:8>(v12700)
  t873 = extract<63:56>(v13090)
  t874 = extract<55:48>(v13090)
  t875 = extract<47:40>(v13090)
  t876 = extract<39:32>(v13090)
  t877 = extract<31:24>(v13090)
  t878 = extract<23:16>(v13090)
  t879 = extract<15:8>(v13090)
  t880 = extract<63:56>(v13145)
  t881 = extract<55:48>(v13145)
  t882 = extract<47:40>(v13145)
  t883 = extract<39:32>(v13145)
  t884 = extract<31:24>(v13145)
  t885 = extract<23:16>(v13145)
  t886 = extract<15:8>(v13145)
  t887 = extract<63:56>(v13386)
  t888 = extract<55:48>(v13386)
  t889 = extract<47:40>(v13386)
  t890 = extract<39:32>(v13386)
  t891 = extract<31:24>(v13386)
  t892 = extract<23:16>(v13386)
  t893 = extract<15:8>(v13386)
  t894 = extract<63:56>(v13362)
  t895 = extract<55:48>(v13362)
  t896 = extract<47:40>(v13362)
  t897 = extract<39:32>(v13362)
  t898 = extract<31:24>(v13362)
  t899 = extract<23:16>(v13362)
  t900 = extract<15:8>(v13362)
  t901 = extract<63:56>(v13384)
  t902 = extract<55:48>(v13384)
  t903 = extract<47:40>(v13384)
  t904 = extract<39:32>(v13384)
  t905 = extract<31:24>(v13384)
  t906 = extract<23:16>(v13384)
  t907 = extract<15:8>(v13384)
  t908 = extract<63:56>(v13370)
  t909 = extract<55:48>(v13370)
  t910 = extract<47:40>(v13370)
  t911 = extract<39:32>(v13370)
  t912 = extract<31:24>(v13370)
  t913 = extract<23:16>(v13370)
  t914 = extract<15:8>(v13370)
  t915 = extract<63:56>(v13402)
  t916 = extract<55:48>(v13402)
  t917 = extract<47:40>(v13402)
  t918 = extract<39:32>(v13402)
  t919 = extract<31:24>(v13402)
  t920 = extract<23:16>(v13402)
  t921 = extract<15:8>(v13402)
  t922 = extract<63:56>(v13392)
  t923 = extract<55:48>(v13392)
  t924 = extract<47:40>(v13392)
  t925 = extract<39:32>(v13392)
  t926 = extract<31:24>(v13392)
  t927 = extract<23:16>(v13392)
  t928 = extract<15:8>(v13392)
  t929 = extract<63:56>(v13400)
  t930 = extract<55:48>(v13400)
  t931 = extract<47:40>(v13400)
  t932 = extract<39:32>(v13400)
  t933 = extract<31:24>(v13400)
  t934 = extract<23:16>(v13400)
  t935 = extract<15:8>(v13400)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400d59f9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416af30c: mov rbp, rsp
    rbp = v2783;

    // 0x1416af316: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1416af31e: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x1416af33a: mov rax, rcx
    rax = v2818;

    // 0x1416af33d: mov rbx, rcx
    rbx = v2818;

    // 0x1416af343: mov rcx, rax
    rcx = v2824;

    // 0x1416af396: mov r14, r8
    r14 = v2918;

    // 0x1416af3b2: imul rdi, rcx
    rdi = v2844;

    // 0x1416af3e0: mov r10, r9
    r10 = v2805;

    // 0x1416af3e7: add r10, qword ptr [r12 + 0xe8]
    r10 = t1;

    // 0x1416af3fd: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x1416af408: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x1416af414: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x1416af426: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x1416af42f: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1416af43b: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1416af44a: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x1416af459: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x1416af468: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x1416af477: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1416af483: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1416af492: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1416af4a1: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1416af4b0: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2729;

    // 0x1416af4da: mov rdi, rax
    rdi = v2824;

    // 0x1416af4ed: imul r8, rcx
    r8 = v3253;

    // 0x1416af501: mov rdx, qword ptr [rdi + rdx]
    rdx = v2978;

    // 0x1416af519: mov rdi, rax
    rdi = v2824;

    // 0x1416af52c: imul r8, rcx
    r8 = v3317;

    // 0x1416af540: mov rdx, qword ptr [rdi + rdx]
    rdx = v2978;

    // 0x1416af558: mov rdi, rax
    rdi = v2824;

    // 0x1416af56b: imul r8, rcx
    r8 = v3381;

    // 0x1416af57f: mov rdx, qword ptr [rdi + rdx]
    rdx = v2978;

    // 0x1416af597: mov rdi, rax
    rdi = v2824;

    // 0x1416af5aa: imul r8, rcx
    r8 = v3445;

    // 0x1416af5be: mov rdx, qword ptr [rdi + rdx]
    rdx = v2978;

    // 0x1416af5d6: mov rdi, rax
    rdi = v2824;

    // 0x1416af5e9: imul r8, rcx
    r8 = v3509;

    // 0x1416af5fd: mov rdx, qword ptr [rdi + rdx]
    rdx = v2978;

    // 0x1416af622: imul rdi, rcx
    rdi = v3571;

    // 0x1416af626: mov rsi, r9
    rsi = v2805;

    // 0x1416af639: mov rax, qword ptr [rax + rdx]
    rax = v2978;

    // 0x1416af662: mov rax, rdi
    rax = v3627;

    // 0x1416af675: mov rdx, rbx
    rdx = v2822;

    // 0x1416af693: add rax, r8
    rax = v3686;

    // 0x1416af6c0: mov r8, rdi
    r8 = v3627;

    // 0x1416af6d7: mov rbx, r11
    rbx = v3694;

    // 0x1416af6e1: add rcx, r9
    rcx = v3786;

    // 0x1416af6e4: mov r11, r10
    r11 = v3732;

    // 0x1416af6eb: imul r11, r14
    r11 = v3802;

    // 0x1416af731: mov r8, rdi
    r8 = v3627;

    // 0x1416af74b: add rcx, r9
    rcx = v3919;

    // 0x1416af74e: imul r12, r14
    r12 = v3867;

    // 0x1416af766: imul rax, r15
    rax = v3705;

    // 0x1416af787: mov rbx, rax
    rbx = v3972;

    // 0x1416af78a: xor rbx, r10
    rbx = v3991;

    // 0x1416af791: mov rcx, rbx
    rcx = v4002;

    // 0x1416af798: mov r13, rbx
    r13 = v4002;

    // 0x1416af7c0: mov rbx, rax
    rbx = v3972;

    // 0x1416af7c3: xor rbx, r10
    rbx = v4052;

    // 0x1416af7ca: mov rcx, rbx
    rcx = v4063;

    // 0x1416af7d1: mov rdi, rbx
    rdi = v4063;

    // 0x1416af7ef: mov rbx, rax
    rbx = v3972;

    // 0x1416af7f9: xor rbx, r10
    rbx = v4110;

    // 0x1416af800: mov rcx, rbx
    rcx = v4132;

    // 0x1416af807: mov r14, rbx
    r14 = v4132;

    // 0x1416af83a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3829;

    // 0x1416af83e: imul rdi, r15
    rdi = v4213;

    // 0x1416af850: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3949;

    // 0x1416af854: imul rcx, r15
    rcx = v4249;

    // 0x1416af886: xor rax, r10
    rax = v4313;

    // 0x1416af88d: mov rcx, rax
    rcx = v4322;

    // 0x1416af894: mov r14, rax
    r14 = v4322;

    // 0x1416af8d6: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3694;

    // 0x1416af8da: or rcx, rax
    rcx = v4396;

    // 0x1416af8e0: imul rcx, r9
    rcx = v4033;

    // 0x1416af901: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2807;

    // 0x1416af92d: mov r9, qword ptr [rbp - 0x30]
    r9 = v3089;

    // 0x1416af931: mov r8, r9
    r8 = v4524;

    // 0x1416af934: xor r8, rdi
    r8 = t2;

    // 0x1416af937: imul r8, rdi
    r8 = t3;

    // 0x1416af93b: mov rcx, r8
    rcx = v4535;

    // 0x1416af93e: shr rcx, 0x3c
    rcx = t4;

    // 0x1416af942: mov rdx, r8
    rdx = v4535;

    // 0x1416af945: shr rdx, 0x20
    rdx = t5;

    // 0x1416af949: shr rdx, cl
    rdx = t6;

    // 0x1416af94c: xor rdx, r8
    rdx = t7;

    // 0x1416af959: mov r10, r9
    r10 = v4524;

    // 0x1416af95c: mov r11, r9
    r11 = v4524;

    // 0x1416af95f: xor r10, r8
    r10 = t8;

    // 0x1416af962: imul r10, r8
    r10 = t9;

    // 0x1416af966: mov rcx, r10
    rcx = v4584;

    // 0x1416af969: shr rcx, 0x3c
    rcx = t10;

    // 0x1416af96d: mov r9, r10
    r9 = v4584;

    // 0x1416af970: shr r9, 0x20
    r9 = t11;

    // 0x1416af974: shr r9, cl
    r9 = t12;

    // 0x1416af977: imul rdx, rdi
    rdx = t13;

    // 0x1416af97b: xor r9, r10
    r9 = t14;

    // 0x1416af97e: imul r9, r8
    r9 = t15;

    // 0x1416af982: xor r9, rdx
    r9 = t16;

    // 0x1416af98f: mov r10, r11
    r10 = v4575;

    // 0x1416af992: xor r10, rdi
    r10 = t17;

    // 0x1416af995: imul r10, rdi
    r10 = t18;

    // 0x1416af999: mov rcx, r10
    rcx = v4646;

    // 0x1416af99c: shr rcx, 0x3c
    rcx = t19;

    // 0x1416af9a0: mov rbx, r10
    rbx = v4646;

    // 0x1416af9a3: shr rbx, 0x20
    rbx = t20;

    // 0x1416af9a7: shr rbx, cl
    rbx = t21;

    // 0x1416af9b4: add r8, r9
    r8 = t22;

    // 0x1416af9b7: xor rbx, r10
    rbx = t23;

    // 0x1416af9ba: imul rbx, rdi
    rbx = t24;

    // 0x1416af9be: xor rbx, rdx
    rbx = t25;

    // 0x1416af9cb: xor rdi, rbx
    rdi = t26;

    // 0x1416af9d8: mov r10, r11
    r10 = v4575;

    // 0x1416af9db: xor r10, r9
    r10 = t27;

    // 0x1416af9de: imul r10, r9
    r10 = t28;

    // 0x1416af9e2: mov rcx, r10
    rcx = v4723;

    // 0x1416af9e5: shr rcx, 0x3c
    rcx = t29;

    // 0x1416af9e9: mov rbx, r10
    rbx = v4723;

    // 0x1416af9ec: shr rbx, 0x20
    rbx = t30;

    // 0x1416af9f0: shr rbx, cl
    rbx = t31;

    // 0x1416af9f3: xor rbx, r10
    rbx = t32;

    // 0x1416af9f6: imul rbx, r9
    rbx = t33;

    // 0x1416af9fa: xor rbx, rdx
    rbx = t34;

    // 0x1416afa07: xor rcx, rbx
    rcx = t35;

    // 0x1416afa0a: imul rax, r15
    rax = v4474;

    // 0x1416afa0e: mov r13, r15
    r13 = v2899;

    // 0x1416afa1a: or rcx, rdi
    rcx = t36;

    // 0x1416afa1d: sete bl
    rbx = t37;

    // 0x1416afa2a: mov r9, r11
    r9 = v4575;

    // 0x1416afa2d: xor r9, rdi
    r9 = t38;

    // 0x1416afa30: imul r9, rdi
    r9 = t39;

    // 0x1416afa34: mov rcx, r9
    rcx = v4823;

    // 0x1416afa37: shr rcx, 0x3c
    rcx = t40;

    // 0x1416afa3b: mov r10, r9
    r10 = v4823;

    // 0x1416afa3e: shr r10, 0x20
    r10 = t41;

    // 0x1416afa42: shr r10, cl
    r10 = t42;

    // 0x1416afa45: xor r10, r9
    r10 = t43;

    // 0x1416afa48: imul r10, rdi
    r10 = t44;

    // 0x1416afa4c: xor r10, rdx
    r10 = t45;

    // 0x1416afa5e: sete dil
    rdi = t46;

    // 0x1416afa62: and edi, ebx
    rdi = t47;

    // 0x1416afa6e: mov rax, qword ptr [rbp - 0x28]
    rax = v3539;

    // 0x1416afa72: mov r10, rax
    r10 = v4899;

    // 0x1416afa7c: mov rcx, r10
    rcx = v4910;

    // 0x1416afa83: mov rdx, r10
    rdx = v4910;

    // 0x1416afa8d: imul rdi, r8
    rdi = t48;

    // 0x1416afaa2: mov r10, rax
    r10 = v4899;

    // 0x1416afaa5: mov r11, rax
    r11 = v4899;

    // 0x1416afaaf: mov rcx, r10
    rcx = v4967;

    // 0x1416afab6: mov r8, r10
    r8 = v4967;

    // 0x1416afad7: mov r10, rax
    r10 = v5016;

    // 0x1416afaeb: mov r9, r11
    r9 = v4958;

    // 0x1416afaf5: mov rcx, r9
    rcx = v5047;

    // 0x1416afafc: mov rbx, r9
    rbx = v5047;

    // 0x1416afb24: mov r15, rsi
    r15 = v4484;

    // 0x1416afb32: mov rax, qword ptr [rbp - 0x38]
    rax = v2920;

    // 0x1416afb49: sub r9, rdi
    r9 = t49;

    // 0x1416afb4c: imul r9, rcx
    r9 = v5153;

    // 0x1416afb50: mov rcx, r10
    rcx = v5023;

    // 0x1416afb63: mov r14, r11
    r14 = v4958;

    // 0x1416afb6d: mov rcx, r14
    rcx = v5187;

    // 0x1416afb74: mov r12, r14
    r12 = v5187;

    // 0x1416afb87: mov rdx, rax
    rdx = v5227;

    // 0x1416afba9: mov r14, r11
    r14 = v4958;

    // 0x1416afbb3: mov rcx, r14
    rcx = v5272;

    // 0x1416afbba: mov rsi, r14
    rsi = v5272;

    // 0x1416afbde: add r9, rdi
    r9 = t50;

    // 0x1416afbe1: mov rcx, rsi
    rcx = v5332;

    // 0x1416afbe4: sub rcx, r9
    rcx = t51;

    // 0x1416afbf1: add rsi, rcx
    rsi = t52;

    // 0x1416afbf8: add rsi, r9
    rsi = v5350;

    // 0x1416afc05: mov r12, qword ptr [rbp - 0x50]
    r12 = v3063;

    // 0x1416afc09: mov r9, r12
    r9 = v5392;

    // 0x1416afc13: mov rcx, r9
    rcx = v5403;

    // 0x1416afc1a: mov rdi, r9
    rdi = v5403;

    // 0x1416afc2e: mov r14, r12
    r14 = v5392;

    // 0x1416afc31: mov rax, r12
    rax = v5392;

    // 0x1416afc3b: mov rcx, r14
    rcx = v5445;

    // 0x1416afc42: mov r12, r14
    r12 = v5445;

    // 0x1416afc74: mov rbx, rax
    rbx = v5436;

    // 0x1416afc7e: mov rcx, rbx
    rcx = v5523;

    // 0x1416afc85: mov r14, rbx
    r14 = v5523;

    // 0x1416afcb0: mov r14, rax
    r14 = v5436;

    // 0x1416afcb3: mov rdx, rax
    rdx = v5436;

    // 0x1416afcbd: mov rcx, r14
    rcx = v5592;

    // 0x1416afcc4: mov r12, r14
    r12 = v5592;

    // 0x1416afcf8: sub r8, rsi
    r8 = t53;

    // 0x1416afcff: mov r9, r8
    r9 = v5666;

    // 0x1416afd02: imul r9, r15
    r9 = v5676;

    // 0x1416afd1f: mov r14, rdx
    r14 = v5583;

    // 0x1416afd29: mov rcx, r14
    rcx = v5720;

    // 0x1416afd30: mov rdx, r14
    rdx = v5720;

    // 0x1416afd4b: mov rcx, rdx
    rcx = v5760;

    // 0x1416afd4e: sub rcx, rsi
    rcx = t54;

    // 0x1416afd51: sub rcx, r9
    rcx = t55;

    // 0x1416afd5e: add rdi, rcx
    rdi = t56;

    // 0x1416afd61: mov r11, r13
    r11 = v4783;

    // 0x1416afd6b: mov r13, rax
    r13 = v5808;

    // 0x1416afd75: mov rax, qword ptr [rbp - 0x58]
    rax = v4378;

    // 0x1416afd7d: sete cl
    rcx = t57;

    // 0x1416afd80: and cl, r11b
    rcx = t57;

    // 0x1416afd86: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4300;

    // 0x1416afd99: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3972;

    // 0x1416afda0: xor r14, rbx
    r14 = v5861;

    // 0x1416afda7: mov rcx, r14
    rcx = v5872;

    // 0x1416afdae: mov r12, r14
    r12 = v5872;

    // 0x1416afdc3: sub r12, rsi
    r12 = t58;

    // 0x1416afdc6: sub r12, r9
    r12 = t59;

    // 0x1416afdc9: sub r12, rdi
    r12 = v5927;

    // 0x1416afdd6: add rax, r12
    rax = t60;

    // 0x1416afdd9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3694;

    // 0x1416afde0: sub r8, r9
    r8 = t61;

    // 0x1416afde3: add rsi, qword ptr [rbp - 0xf0]
    rsi = t62;

    // 0x1416afdea: add rsi, r9
    rsi = t63;

    // 0x1416afded: sub r8, rdi
    r8 = v5962;

    // 0x1416afdf0: add rsi, rdi
    rsi = v5978;

    // 0x1416afdf7: mov r12, rdx
    r12 = v5854;

    // 0x1416afdfa: sub r8, rax
    r8 = v5986;

    // 0x1416afdfd: add rsi, rax
    rsi = v5994;

    // 0x1416afe0a: add rax, rsi
    rax = t64;

    // 0x1416afe14: add rax, r8
    rax = v6026;

    // 0x1416afe30: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3037;

    // 0x1416afe37: imul r11, r14
    r11 = t65;

    // 0x1416afe3b: or r13, r15
    r13 = v5674;

    // 0x1416afe59: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4215;

    // 0x1416afe5d: mov r9, qword ptr [rbp - 0x118]
    r9 = v4194;

    // 0x1416afe6c: mov r9, qword ptr [rbp - 0x18]
    r9 = v4251;

    // 0x1416afe70: mov r10, qword ptr [rbp - 0x110]
    r10 = v4230;

    // 0x1416afe8a: mov r9, rdx
    r9 = v6171;

    // 0x1416afe8d: or r9, r13
    r9 = v6076;

    // 0x1416afe94: imul r9, r14
    r9 = v6070;

    // 0x1416afea2: mov rdi, r9
    rdi = v6193;

    // 0x1416afea5: imul rdi, r10
    rdi = t66;

    // 0x1416afea9: add rdi, r11
    rdi = t67;

    // 0x1416afeac: imul r9, r8
    r9 = t68;

    // 0x1416afeb4: imul r8, r14
    r8 = t69;

    // 0x1416afecd: add r11, r8
    r11 = t70;

    // 0x1416afeda: add r8, r11
    r8 = t71;

    // 0x1416afedd: mov r11, r14
    r11 = v6070;

    // 0x1416afee0: imul r11, r10
    r11 = t72;

    // 0x1416afee4: add r8, r9
    r8 = t73;

    // 0x1416afee7: add r11, r9
    r11 = t74;

    // 0x1416afeee: mov rbx, r12
    rbx = v6006;

    // 0x1416afef1: add rdi, r8
    rdi = v6205;

    // 0x1416afef4: sub r11, r8
    r11 = v6272;

    // 0x1416afefb: add r11, rdi
    r11 = v6286;

    // 0x1416aff05: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2869;

    // 0x1416aff09: or rax, rcx
    rax = v6325;

    // 0x1416aff0c: mov r12, rsi
    r12 = v6034;

    // 0x1416aff0f: or rcx, rsi
    rcx = v6034;

    // 0x1416aff12: or rcx, qword ptr [rbp - 0x130]
    rcx = v4396;

    // 0x1416aff20: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3050;

    // 0x1416aff24: mov r13, qword ptr [rbp - 0x30]
    r13 = v3089;

    // 0x1416aff28: sub rdi, r13
    rdi = t75;

    // 0x1416aff2b: imul rcx, rdi
    rcx = v6361;

    // 0x1416aff2f: mov r8, qword ptr [rbp - 0x50]
    r8 = v3063;

    // 0x1416aff33: mov r10, qword ptr [rbp - 0x28]
    r10 = v3539;

    // 0x1416aff3a: mov r14, qword ptr [rbp - 0xc8]
    r14 = v5674;

    // 0x1416aff41: or rsi, r14
    rsi = v6385;

    // 0x1416aff44: mov r9, rbx
    r9 = v6284;

    // 0x1416aff47: mov rdi, rbx
    rdi = v6284;

    // 0x1416aff4a: mov r15, qword ptr [rbp - 0xc0]
    r15 = v5808;

    // 0x1416aff51: or rdi, r15
    rdi = v6398;

    // 0x1416aff54: or rsi, rdi
    rsi = v6387;

    // 0x1416aff57: or rdx, rsi
    rdx = v6407;

    // 0x1416aff5e: imul r8, rdx
    r8 = v6377;

    // 0x1416aff69: mov r8, qword ptr [rbp - 0x20]
    r8 = v6125;

    // 0x1416aff6d: mov r10, qword ptr [rbp - 0x78]
    r10 = v3076;

    // 0x1416aff71: sub r8, r10
    r8 = t76;

    // 0x1416aff74: mov r11, qword ptr [rbp - 0x98]
    r11 = v5133;

    // 0x1416aff7b: or r11, qword ptr [rbp - 0x38]
    r11 = v6467;

    // 0x1416aff7f: imul r8, r11
    r8 = v6459;

    // 0x1416aff83: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6076;

    // 0x1416aff87: or rbx, r9
    rbx = v6480;

    // 0x1416aff8a: mov rdx, r9
    rdx = v6394;

    // 0x1416aff94: mov r9, qword ptr [rbp - 0x40]
    r9 = v3154;

    // 0x1416aff98: sub r9, r10
    r9 = t77;

    // 0x1416aff9b: sub r9, r8
    r9 = t78;

    // 0x1416aff9e: imul r9, rbx
    r9 = v6512;

    // 0x1416affa2: add r9, r8
    r9 = t79;

    // 0x1416affa5: add r10, r9
    r10 = t80;

    // 0x1416affa8: neg r9
    r9 = t81;

    // 0x1416affaf: add r9, r10
    r9 = v6532;

    // 0x1416affb6: mov r8, r13
    r8 = v6359;

    // 0x1416affb9: mov r9, qword ptr [rbp - 0x158]
    r9 = v3475;

    // 0x1416affc0: sub r9, r13
    r9 = t82;

    // 0x1416affc3: imul r9, r11
    r9 = v6575;

    // 0x1416affd1: imul r10, r13
    r10 = t83;

    // 0x1416affd5: sub r10, r9
    r10 = t84;

    // 0x1416affd8: imul r10, r14
    r10 = v6593;

    // 0x1416affdc: add r10, r9
    r10 = t85;

    // 0x1416affdf: add rcx, r13
    rcx = t86;

    // 0x1416affe6: add r8, r10
    r8 = t87;

    // 0x1416affe9: or rdi, r12
    rdi = v6334;

    // 0x1416affec: neg r10
    r10 = t88;

    // 0x1416afff3: add r10, r8
    r10 = v6632;

    // 0x1416b0004: add rdi, qword ptr [rbp - 0x88]
    rdi = t89;

    // 0x1416b000b: or rax, r15
    rax = v6398;

    // 0x1416b001c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2807;

    // 0x1416b0030: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2805;

    // 0x1416b003e: sub r8, rax
    r8 = v6725;

    // 0x1416b0060: sub r8, rax
    r8 = v6757;

    // 0x1416b0063: sub r8, rdi
    r8 = v6761;

    // 0x1416b0081: add rax, r8
    rax = v6789;

    // 0x1416b0084: add rax, rdi
    rax = v6793;

    // 0x1416b0098: add rdx, r9
    rdx = v6811;

    // 0x1416b00a2: mov rdi, r11
    rdi = v6469;

    // 0x1416b00a5: mov r8, qword ptr [rbp - 0x160]
    r8 = v3115;

    // 0x1416b00cc: add rax, r8
    rax = v6844;

    // 0x1416b00dc: sub rdi, r8
    rdi = v6872;

    // 0x1416b00ec: add r8, rdx
    r8 = v6858;

    // 0x1416b00f3: add rax, r8
    rax = v6905;

    // 0x1416b00f6: sub rdx, r8
    rdx = v6858;

    // 0x1416b00fd: add rdx, rax
    rdx = v6909;

    // 0x1416b0104: mov rax, qword ptr [rbp - 0x178]
    rax = v3128;

    // 0x1416b010b: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3603;

    // 0x1416b0112: sub rdi, rax
    rdi = t90;

    // 0x1416b0115: imul rdi, r11
    rdi = v6952;

    // 0x1416b0119: mov r8, qword ptr [rbp - 0x18]
    r8 = v6142;

    // 0x1416b011d: sub r8, rax
    r8 = t91;

    // 0x1416b0120: sub r8, rdi
    r8 = t92;

    // 0x1416b0123: imul r8, rbx
    r8 = v6974;

    // 0x1416b0127: add r8, rdi
    r8 = t93;

    // 0x1416b012a: add rax, r8
    rax = t94;

    // 0x1416b012d: neg r8
    r8 = t95;

    // 0x1416b0138: add r8, rax
    r8 = v6994;

    // 0x1416b013b: mov rax, qword ptr [rbp - 0x90]
    rax = v3141;

    // 0x1416b0142: mov rdi, qword ptr [rbp - 0x188]
    rdi = v3206;

    // 0x1416b0149: sub rax, rdi
    rax = t96;

    // 0x1416b0156: imul rsi, rax
    rsi = v7037;

    // 0x1416b015a: add rsi, rdi
    rsi = t97;

    // 0x1416b0164: mov rax, qword ptr [rbp - 0x40]
    rax = v3154;

    // 0x1416b0168: mov rdi, qword ptr [rbp - 0x170]
    rdi = v3347;

    // 0x1416b016f: sub rdi, rax
    rdi = t98;

    // 0x1416b0172: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6125;

    // 0x1416b0176: sub rcx, rax
    rcx = t99;

    // 0x1416b0179: imul rdi, r11
    rdi = v7090;

    // 0x1416b017d: sub rcx, rdi
    rcx = t100;

    // 0x1416b0180: imul rcx, rbx
    rcx = v7112;

    // 0x1416b018e: imul r14, rax
    r14 = t101;

    // 0x1416b0192: add rax, rdi
    rax = t102;

    // 0x1416b0195: sub r14, rdi
    r14 = t103;

    // 0x1416b0198: add rax, rcx
    rax = t104;

    // 0x1416b019b: sub r14, rcx
    r14 = t105;

    // 0x1416b01a2: add r14, rax
    r14 = v7146;

    // 0x1416b01a5: mov rax, qword ptr [rbp - 0xb0]
    rax = v3167;

    // 0x1416b01ac: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3283;

    // 0x1416b01b3: sub rax, rdx
    rax = t106;

    // 0x1416b01b6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6414;

    // 0x1416b01ba: imul rax, rcx
    rax = v7178;

    // 0x1416b01be: add rax, rdx
    rax = t107;

    // 0x1416b01c8: mov rax, qword ptr [rbp - 0xb8]
    rax = v3180;

    // 0x1416b01cf: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3411;

    // 0x1416b01d6: sub rax, rdx
    rax = t108;

    // 0x1416b01d9: imul rax, rcx
    rax = v7215;

    // 0x1416b01dd: add rax, rdx
    rax = t109;

    // 0x1416b01f5: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3193;

    // 0x1416b01fc: imul rcx, r9
    rcx = t110;

    // 0x1416b0200: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6175;

    // 0x1416b0204: imul rsi, r9
    rsi = v7250;

    // 0x1416b0212: mov rdx, rsi
    rdx = v7258;

    // 0x1416b0215: imul rdx, r11
    rdx = t111;

    // 0x1416b0219: add rdx, rcx
    rdx = t112;

    // 0x1416b0220: imul rsi, rax
    rsi = t113;

    // 0x1416b0232: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3972;

    // 0x1416b0239: mov rdx, rdi
    rdx = v7306;

    // 0x1416b023c: xor rdx, rax
    rdx = v7304;

    // 0x1416b0243: mov rcx, rdx
    rcx = v7317;

    // 0x1416b024a: mov rsi, rdx
    rsi = v7317;

    // 0x1416b0265: mov rdx, rdi
    rdx = v7306;

    // 0x1416b0268: xor rdx, rax
    rdx = v7357;

    // 0x1416b026f: mov rcx, rdx
    rcx = v7368;

    // 0x1416b0272: mov rdi, rdx
    rdi = v7368;

    // 0x1416b02a8: imul rcx, r9
    rcx = t114;

    // 0x1416b02bd: mov rax, r10
    rax = v6719;

    // 0x1416b02ca: mov rdi, rsi
    rdi = v7426;

    // 0x1416b02e2: mov r13, qword ptr [rbp - 0x150]
    r13 = v4503;

    // 0x1416b02e9: mov r12, qword ptr [rbp - 0x148]
    r12 = v4779;

    // 0x1416b0312: mov r12, qword ptr [rbp - 0x138]
    r12 = v2673;

    // 0x1416b0319: mov r10, qword ptr [rbp - 0x68]
    r10 = v6040;

    // 0x1416b0321: mov r11, qword ptr [rbp - 0xa8]
    r11 = v6306;

    // 0x1416b032d: mov r11, qword ptr [rbp - 0x80]
    r11 = v6613;

    // 0x1416b0336: mov r11, qword ptr [rbp - 0x50]
    r11 = v6436;

    // 0x1416b033f: mov r11, qword ptr [rbp - 0x28]
    r11 = v6552;

    // 0x1416b0348: mov r11, qword ptr [rbp - 0x30]
    r11 = v6659;

    // 0x1416b0354: mov r11, qword ptr [rbp - 0x88]
    r11 = v6823;

    // 0x1416b0363: mov r11, qword ptr [rbp - 0x78]
    r11 = v6929;

    // 0x1416b0377: mov r8, qword ptr [rbp - 0x90]
    r8 = v7067;

    // 0x1416b038e: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7192;

    // 0x1416b039d: mov r8, qword ptr [rbp - 0xb8]
    r8 = v7227;

    // 0x1416b03ce: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7289;

    // 0x1416b03d2: add rcx, rsi
    rcx = t115;

    // 0x1416b03d5: add rcx, rax
    rcx = t116;

    // 0x1416b03dc: add rcx, rdx
    rcx = t117;

    // 0x1416b03df: mov rax, qword ptr [rbp - 0xe8]
    rax = v3193;

    // 0x1416b03f0: imul rax, rdx
    rax = t118;

    // 0x1416b03f4: add rax, rsi
    rax = t119;

    // 0x1416b03f7: mov r11, qword ptr [rbp - 0xa0]
    r11 = v6394;

    // 0x1416b0402: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7270;

    // 0x1416b0406: add rdx, rcx
    rdx = v7866;

    // 0x1416b0409: sub rax, rcx
    rax = v7852;

    // 0x1416b040c: mov r14, qword ptr [rbp - 0x60]
    r14 = v6334;

    // 0x1416b0414: add rax, rdx
    rax = v7868;

    // 0x1416b041f: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3024;

    // 0x1416b0426: mov rax, rdx
    rax = v7909;

    // 0x1416b0429: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6142;

    // 0x1416b042d: sub rax, rsi
    rax = v7911;

    // 0x1416b043d: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5674;

    // 0x1416b0444: imul rcx, rdi
    rcx = v7925;

    // 0x1416b0448: add rsi, rcx
    rsi = v7935;

    // 0x1416b0462: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v5808;

    // 0x1416b046d: add rsi, rcx
    rsi = v7939;

    // 0x1416b0470: sub rax, rcx
    rax = v7947;

    // 0x1416b0484: add rcx, rsi
    rcx = v7979;

    // 0x1416b04c8: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3102;

    // 0x1416b04df: add rcx, rax
    rcx = v8084;

    // 0x1416b04f4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6469;

    // 0x1416b04fb: imul rax, rcx
    rax = v8111;

    // 0x1416b0510: imul r9, rcx
    r9 = v8121;

    // 0x1416b0522: imul rdx, rdi
    rdx = v8135;

    // 0x1416b053a: sub r9, rsi
    r9 = v8141;

    // 0x1416b054e: sub r9, rdi
    r9 = v8163;

    // 0x1416b055e: add rax, rsi
    rax = v8213;

    // 0x1416b0561: add rax, rdi
    rax = v8221;

    // 0x1416b0564: add rax, r10
    rax = t120;

    // 0x1416b0571: add rcx, r9
    rcx = v8245;

    // 0x1416b0574: add rcx, rax
    rcx = t121;

    // 0x1416b057e: pop rbp
    rbp = v2057;

    // 0x1429f8212: mov rbp, rsp
    rbp = v8276;

    // 0x1429f821c: mov r8, qword ptr [r12 + 0x30]
    r8 = v7623;

    // 0x1429f8221: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1429f8229: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v7688;

    // 0x1429f8238: mov r14, qword ptr [r12 + 0x198]
    r14 = v8009;

    // 0x1429f825f: mov rdi, rcx
    rdi = v8343;

    // 0x1429f8277: mov rax, rdx
    rax = v8371;

    // 0x1429f8291: add r9, rcx
    r9 = v8403;

    // 0x1429f82df: mov rax, r8
    rax = v8298;

    // 0x1429f82e2: xor r8, rdi
    r8 = t122;

    // 0x1429f82e5: imul r8, rdi
    r8 = t123;

    // 0x1429f82e9: mov rcx, r8
    rcx = v8507;

    // 0x1429f82ec: shr rcx, 0x3c
    rcx = t124;

    // 0x1429f82f0: mov rsi, r8
    rsi = v8507;

    // 0x1429f82f3: shr rsi, 0x20
    rsi = t125;

    // 0x1429f82f7: shr rsi, cl
    rsi = t126;

    // 0x1429f82fa: xor rsi, r8
    rsi = t127;

    // 0x1429f8307: mov r9, rax
    r9 = v8498;

    // 0x1429f830a: mov r11, rax
    r11 = v8498;

    // 0x1429f830d: xor r9, r8
    r9 = t128;

    // 0x1429f8310: imul r9, r8
    r9 = t129;

    // 0x1429f8314: mov rcx, r9
    rcx = v8556;

    // 0x1429f8317: shr rcx, 0x3c
    rcx = t130;

    // 0x1429f831b: mov r10, r9
    r10 = v8556;

    // 0x1429f831e: shr r10, 0x20
    r10 = t131;

    // 0x1429f8322: shr r10, cl
    r10 = t132;

    // 0x1429f8325: imul rsi, rdi
    rsi = t133;

    // 0x1429f8329: xor r10, r9
    r10 = t134;

    // 0x1429f832c: imul r10, r8
    r10 = t135;

    // 0x1429f8330: xor rsi, r10
    rsi = t136;

    // 0x1429f833f: xor rdi, rsi
    rdi = t137;

    // 0x1429f8346: setne al
    rax = t138;

    // 0x1429f835e: mov rdi, r11
    rdi = v8547;

    // 0x1429f8361: xor rdi, rsi
    rdi = t139;

    // 0x1429f8364: imul rdi, rsi
    rdi = t140;

    // 0x1429f8368: mov rcx, rdi
    rcx = v8669;

    // 0x1429f836b: shr rcx, 0x3c
    rcx = t141;

    // 0x1429f836f: mov r8, rdi
    r8 = v8669;

    // 0x1429f8372: shr r8, 0x20
    r8 = t142;

    // 0x1429f8376: shr r8, cl
    r8 = t143;

    // 0x1429f8379: xor r8, rdi
    r8 = t144;

    // 0x1429f837c: imul r8, rsi
    r8 = t145;

    // 0x1429f8380: xor r8, r10
    r8 = t146;

    // 0x1429f8394: xor rsi, r8
    rsi = t147;

    // 0x1429f839b: setne r13b
    r13 = t148;

    // 0x1429f83b0: mov rdi, r11
    rdi = v8547;

    // 0x1429f83b3: xor rdi, rsi
    rdi = t149;

    // 0x1429f83b6: imul rdi, rsi
    rdi = t150;

    // 0x1429f83ba: mov rcx, rdi
    rcx = v8778;

    // 0x1429f83bd: shr rcx, 0x3c
    rcx = t151;

    // 0x1429f83c1: mov r8, rdi
    r8 = v8778;

    // 0x1429f83c4: shr r8, 0x20
    r8 = t152;

    // 0x1429f83c8: shr r8, cl
    r8 = t153;

    // 0x1429f83cb: xor r8, rdi
    r8 = t154;

    // 0x1429f83ce: imul r8, rsi
    r8 = t155;

    // 0x1429f83d2: xor r8, r10
    r8 = t156;

    // 0x1429f83e2: xor rsi, r8
    rsi = t157;

    // 0x1429f83e9: setne r11b
    r11 = t158;

    // 0x1429f83f4: mov rcx, qword ptr [r12 + 0x48]
    rcx = v7636;

    // 0x1429f8403: mov rdi, rcx
    rdi = v8865;

    // 0x1429f8406: mov r10, rcx
    r10 = v8865;

    // 0x1429f8410: mov rcx, rdi
    rcx = v8880;

    // 0x1429f8417: mov rax, rdi
    rax = v8880;

    // 0x1429f8432: mov rdi, r10
    rdi = v8871;

    // 0x1429f843c: mov rcx, rdi
    rcx = v8931;

    // 0x1429f8443: mov r8, rdi
    r8 = v8931;

    // 0x1429f846e: mov r9, r10
    r9 = v8871;

    // 0x1429f847c: mov rcx, r9
    rcx = v9009;

    // 0x1429f8483: mov rdi, r9
    rdi = v9009;

    // 0x1429f84a5: mov r9, r10
    r9 = v8871;

    // 0x1429f84af: mov rcx, r9
    rcx = v9078;

    // 0x1429f84b6: mov r10, r9
    r10 = v9078;

    // 0x1429f84f7: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v8634;

    // 0x1429f84fe: or rsi, r11
    rsi = t159;

    // 0x1429f8501: or r13, rsi
    r13 = t160;

    // 0x1429f8504: mov rax, r8
    rax = v9173;

    // 0x1429f8515: mov rcx, rax
    rcx = v9193;

    // 0x1429f8518: or rcx, rsi
    rcx = v9211;

    // 0x1429f8522: or r13, qword ptr [rbp - 0x40]
    r13 = t161;

    // 0x1429f8526: or r13, rcx
    r13 = v9244;

    // 0x1429f8533: imul rcx, r13
    rcx = t162;

    // 0x1429f8541: add rsi, rcx
    rsi = t163;

    // 0x1429f8544: mov rdi, rsi
    rdi = v9266;

    // 0x1429f8547: mov rsi, qword ptr [r12 + 0x120]
    rsi = v7166;

    // 0x1429f8560: imul rcx, rsi
    rcx = t164;

    // 0x1429f8564: add rcx, qword ptr [r12 + 0x50]
    rcx = t165;

    // 0x1429f857d: mov rcx, rdx
    rcx = v8371;

    // 0x1429f8590: imul rdi, qword ptr [r12 + 0x150]
    rdi = t166;

    // 0x1429f85a0: mov r9, qword ptr [rbp - 0x18]
    r9 = v8343;

    // 0x1429f85c9: sub rcx, rsi
    rcx = v9387;

    // 0x1429f85d9: mov r8, qword ptr [rbp - 0xc0]
    r8 = v8300;

    // 0x1429f85e3: add r11, rsi
    r11 = v9415;

    // 0x1429f85ea: add r11, rdi
    r11 = v9423;

    // 0x1429f85fa: mov rcx, rdx
    rcx = v8371;

    // 0x1429f8621: sub rcx, rsi
    rcx = v9485;

    // 0x1429f8634: add r13, rsi
    r13 = v9511;

    // 0x1429f863b: add r13, rdi
    r13 = v9519;

    // 0x1429f865b: mov rdx, rcx
    rdx = v9558;

    // 0x1429f868b: mov rsi, r8
    rsi = v9413;

    // 0x1429f8698: sub r8, rdx
    r8 = v9616;

    // 0x1429f86ac: mov rbx, rax
    rbx = v9589;

    // 0x1429f86b6: sub rcx, rdx
    rcx = v9558;

    // 0x1429f86b9: sub rcx, rdi
    rcx = v9659;

    // 0x1429f86c3: add r10, rdx
    r10 = v9679;

    // 0x1429f86c6: add r10, rdi
    r10 = v9687;

    // 0x1429f86c9: add r10, rcx
    r10 = v9695;

    // 0x1429f8701: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1429f8720: mov rsi, qword ptr [r12 + 0x100]
    rsi = v7712;

    // 0x1429f8732: mov r9, rsi
    r9 = v9800;

    // 0x1429f8735: xor r9, r8
    r9 = t167;

    // 0x1429f8738: imul r9, r8
    r9 = t168;

    // 0x1429f873c: mov rcx, r9
    rcx = v9813;

    // 0x1429f873f: shr rcx, 0x3c
    rcx = t169;

    // 0x1429f8743: mov rdx, r9
    rdx = v9813;

    // 0x1429f8746: shr rdx, 0x20
    rdx = t170;

    // 0x1429f874a: shr rdx, cl
    rdx = t171;

    // 0x1429f8751: add rdi, rax
    rdi = v9792;

    // 0x1429f8754: xor rdx, r9
    rdx = t172;

    // 0x1429f8757: imul rdx, r8
    rdx = t173;

    // 0x1429f8765: mov r9, rsi
    r9 = v9800;

    // 0x1429f8768: xor r9, r8
    r9 = t174;

    // 0x1429f876b: imul r9, r8
    r9 = t175;

    // 0x1429f876f: mov rcx, r9
    rcx = v9876;

    // 0x1429f8772: shr rcx, 0x3c
    rcx = t176;

    // 0x1429f8776: mov rax, r9
    rax = v9876;

    // 0x1429f8779: shr rax, 0x20
    rax = t177;

    // 0x1429f877d: shr rax, cl
    rax = t178;

    // 0x1429f878a: mov r15, rsi
    r15 = v9800;

    // 0x1429f878d: xor r15, rbx
    r15 = t179;

    // 0x1429f8790: imul r15, rbx
    r15 = t180;

    // 0x1429f8794: mov rcx, r15
    rcx = v9916;

    // 0x1429f8797: shr rcx, 0x3c
    rcx = t181;

    // 0x1429f879b: mov r14, r15
    r14 = v9916;

    // 0x1429f879e: shr r14, 0x20
    r14 = t182;

    // 0x1429f87a2: shr r14, cl
    r14 = t183;

    // 0x1429f87a5: xor rax, r9
    rax = t184;

    // 0x1429f87a8: imul rax, r8
    rax = t185;

    // 0x1429f87ac: xor r14, r15
    r14 = t186;

    // 0x1429f87af: imul r14, rbx
    r14 = t187;

    // 0x1429f87b3: xor rdx, rax
    rdx = t188;

    // 0x1429f87c7: add r12, rdx
    r12 = t189;

    // 0x1429f87ca: xor r14, rax
    r14 = t190;

    // 0x1429f87d9: xor r15, r14
    r15 = t191;

    // 0x1429f87dc: setne cl
    rcx = t192;

    // 0x1429f87f0: mov rdx, rsi
    rdx = v9800;

    // 0x1429f87f3: xor rdx, rbx
    rdx = t193;

    // 0x1429f87f6: imul rdx, rbx
    rdx = t194;

    // 0x1429f87fa: mov rcx, rdx
    rcx = v10042;

    // 0x1429f87fd: shr rcx, 0x3c
    rcx = t195;

    // 0x1429f8801: mov r14, rdx
    r14 = v10042;

    // 0x1429f8804: shr r14, 0x20
    r14 = t196;

    // 0x1429f8808: shr r14, cl
    r14 = t197;

    // 0x1429f880b: mov r8, qword ptr [rbp - 0xb8]
    r8 = v7595;

    // 0x1429f8812: mov rcx, qword ptr [r8]
    rcx = v7597;

    // 0x1429f881c: mov rcx, qword ptr [r8 + 8]
    rcx = v7610;

    // 0x1429f8827: mov rcx, qword ptr [r8 + 0x88]
    rcx = v7662;

    // 0x1429f8832: mov rcx, qword ptr [r8 + 0xe8]
    rcx = v7675;

    // 0x1429f8840: mov rcx, qword ptr [r8 + 0xf8]
    rcx = v7025;

    // 0x1429f884e: mov rcx, qword ptr [r8 + 0x170]
    rcx = v7890;

    // 0x1429f8866: mov r9, qword ptr [rbp - 0x10]
    r9 = v8411;

    // 0x1429f886a: mov r8, qword ptr [rbp - 0x38]
    r8 = v8432;

    // 0x1429f8872: xor r14, rdx
    r14 = t198;

    // 0x1429f8875: imul r14, rbx
    r14 = t199;

    // 0x1429f8879: xor r14, rax
    r14 = t200;

    // 0x1429f8888: xor rcx, r14
    rcx = t201;

    // 0x1429f888b: setne dl
    rdx = t202;

    // 0x1429f8897: or rcx, r15
    rcx = t203;

    // 0x1429f88c1: sete bl
    rbx = t204;

    // 0x1429f88ce: xor rsi, rdx
    rsi = t205;

    // 0x1429f88d1: imul rsi, rdx
    rsi = t206;

    // 0x1429f88d5: mov rcx, rsi
    rcx = v10270;

    // 0x1429f88d8: shr rcx, 0x3c
    rcx = t207;

    // 0x1429f88dc: mov r11, rsi
    r11 = v10270;

    // 0x1429f88df: shr r11, 0x20
    r11 = t208;

    // 0x1429f88e3: shr r11, cl
    r11 = t209;

    // 0x1429f88f4: xor r11, rsi
    r11 = t210;

    // 0x1429f88f7: imul r11, rdx
    r11 = t211;

    // 0x1429f88fb: xor r11, rax
    r11 = t212;

    // 0x1429f890d: setne cl
    rcx = t213;

    // 0x1429f891c: sete al
    rax = t214;

    // 0x1429f891f: and eax, ebx
    rax = t215;

    // 0x1429f8921: mov r11, rax
    r11 = v10365;

    // 0x1429f892e: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8547;

    // 0x1429f8932: mov rsi, rbx
    rsi = v10376;

    // 0x1429f8935: xor rsi, rdx
    rsi = t216;

    // 0x1429f8938: imul rsi, rdx
    rsi = t217;

    // 0x1429f893c: mov rcx, rsi
    rcx = v10387;

    // 0x1429f893f: shr rcx, 0x3c
    rcx = t218;

    // 0x1429f8943: mov rax, rsi
    rax = v10387;

    // 0x1429f8946: shr rax, 0x20
    rax = t219;

    // 0x1429f894a: shr rax, cl
    rax = t220;

    // 0x1429f894d: xor rax, rsi
    rax = t221;

    // 0x1429f895a: mov r10, rbx
    r10 = v10376;

    // 0x1429f895d: xor r10, rdi
    r10 = t222;

    // 0x1429f8960: imul r10, rdi
    r10 = t223;

    // 0x1429f8964: mov rcx, r10
    rcx = v10434;

    // 0x1429f8967: shr rcx, 0x3c
    rcx = t224;

    // 0x1429f896b: mov rsi, r10
    rsi = v10434;

    // 0x1429f896e: shr rsi, 0x20
    rsi = t225;

    // 0x1429f8972: shr rsi, cl
    rsi = t226;

    // 0x1429f8975: imul rax, rdx
    rax = t227;

    // 0x1429f8979: xor rsi, r10
    rsi = t228;

    // 0x1429f897c: imul rsi, rdi
    rsi = t229;

    // 0x1429f8980: xor rsi, rax
    rsi = t230;

    // 0x1429f898d: mov rdi, rbx
    rdi = v10376;

    // 0x1429f8990: xor rdi, rdx
    rdi = t231;

    // 0x1429f8993: imul rdi, rdx
    rdi = t232;

    // 0x1429f8997: mov rcx, rdi
    rcx = v10496;

    // 0x1429f899a: shr rcx, 0x3c
    rcx = t233;

    // 0x1429f899e: mov r10, rdi
    r10 = v10496;

    // 0x1429f89a1: shr r10, 0x20
    r10 = t234;

    // 0x1429f89a5: shr r10, cl
    r10 = t235;

    // 0x1429f89b2: xor rcx, rsi
    rcx = t236;

    // 0x1429f89b5: xor r10, rdi
    r10 = t237;

    // 0x1429f89b8: imul r10, rdx
    r10 = t238;

    // 0x1429f89bc: xor r10, rax
    r10 = t239;

    // 0x1429f89c9: xor rsi, r10
    rsi = t240;

    // 0x1429f89cc: or rsi, rcx
    rsi = t241;

    // 0x1429f89d9: mov rdi, rbx
    rdi = v10376;

    // 0x1429f89dc: mov r14, rbx
    r14 = v10376;

    // 0x1429f89df: xor rdi, rdx
    rdi = t242;

    // 0x1429f89e2: imul rdi, rdx
    rdi = t243;

    // 0x1429f89e6: mov rcx, rdi
    rcx = v10581;

    // 0x1429f89e9: shr rcx, 0x3c
    rcx = t244;

    // 0x1429f89ed: mov r10, rdi
    r10 = v10581;

    // 0x1429f89f0: shr r10, 0x20
    r10 = t245;

    // 0x1429f89f4: shr r10, cl
    r10 = t246;

    // 0x1429f89f7: xor r10, rdi
    r10 = t247;

    // 0x1429f89fa: imul r10, rdx
    r10 = t248;

    // 0x1429f89fe: xor r10, rax
    r10 = t249;

    // 0x1429f8a0b: xor rcx, r10
    rcx = t250;

    // 0x1429f8a0e: imul r12, r11
    r12 = t251;

    // 0x1429f8a12: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8343;

    // 0x1429f8a18: mov r8, qword ptr [rbp - 0x70]
    r8 = v8315;

    // 0x1429f8a29: sub rdx, r12
    rdx = t252;

    // 0x1429f8a38: or rcx, rsi
    rcx = t253;

    // 0x1429f8a40: sete cl
    rcx = t254;

    // 0x1429f8a45: mov r9, rcx
    r9 = v10692;

    // 0x1429f8a56: mov rdi, r14
    rdi = v10572;

    // 0x1429f8a59: xor rdi, rsi
    rdi = t255;

    // 0x1429f8a5c: imul rdi, rsi
    rdi = t256;

    // 0x1429f8a60: mov rcx, rdi
    rcx = v10723;

    // 0x1429f8a63: shr rcx, 0x3c
    rcx = t257;

    // 0x1429f8a67: mov r10, rdi
    r10 = v10723;

    // 0x1429f8a6a: shr r10, 0x20
    r10 = t258;

    // 0x1429f8a6e: shr r10, cl
    r10 = t259;

    // 0x1429f8a71: xor r10, rdi
    r10 = t260;

    // 0x1429f8a74: imul r10, rsi
    r10 = t261;

    // 0x1429f8a78: xor r10, rax
    r10 = t262;

    // 0x1429f8a82: add rdx, r12
    rdx = v10637;

    // 0x1429f8a85: mov rax, r10
    rax = v10763;

    // 0x1429f8a88: sub rax, rdx
    rax = t263;

    // 0x1429f8a95: add rdi, rax
    rdi = t264;

    // 0x1429f8a9c: add rdi, rdx
    rdi = v10781;

    // 0x1429f8a9f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8736;

    // 0x1429f8aa3: or rdx, qword ptr [rbp - 0x28]
    rdx = t265;

    // 0x1429f8aa7: mov rcx, r8
    rcx = v10645;

    // 0x1429f8ab1: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v9589;

    // 0x1429f8abc: mov r9, r8
    r9 = v10645;

    // 0x1429f8ac9: sub r10, rdi
    r10 = t266;

    // 0x1429f8ad6: or rdx, qword ptr [rbp - 0x60]
    rdx = t267;

    // 0x1429f8ada: sete al
    rax = t268;

    // 0x1429f8adf: mov r8, rax
    r8 = v10890;

    // 0x1429f8af0: mov rdx, r14
    rdx = v10572;

    // 0x1429f8af3: xor rdx, rax
    rdx = t269;

    // 0x1429f8af6: imul rdx, rax
    rdx = t270;

    // 0x1429f8afa: mov rcx, rdx
    rcx = v10921;

    // 0x1429f8afd: shr rcx, 0x3c
    rcx = t271;

    // 0x1429f8b01: mov rsi, rdx
    rsi = v10921;

    // 0x1429f8b04: shr rsi, 0x20
    rsi = t272;

    // 0x1429f8b08: shr rsi, cl
    rsi = t273;

    // 0x1429f8b0b: xor rsi, rdx
    rsi = t274;

    // 0x1429f8b0e: imul rsi, rax
    rsi = t275;

    // 0x1429f8b12: xor rsi, qword ptr [rbp - 0x68]
    rsi = t276;

    // 0x1429f8b1a: mov rax, rsi
    rax = v10961;

    // 0x1429f8b1d: sub rax, rdi
    rax = t277;

    // 0x1429f8b20: sub rax, r10
    rax = v10981;

    // 0x1429f8b2d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8871;

    // 0x1429f8b38: mov rcx, rsi
    rcx = v11008;

    // 0x1429f8b3f: mov r13, rsi
    r13 = v11008;

    // 0x1429f8b53: add rcx, rax
    rcx = t278;

    // 0x1429f8b69: add rsi, rdi
    rsi = v10813;

    // 0x1429f8b6c: mov rax, r13
    rax = v11058;

    // 0x1429f8b6f: sub rax, rdi
    rax = t279;

    // 0x1429f8b72: sub rax, r10
    rax = v11081;

    // 0x1429f8b75: sub rax, rcx
    rax = v11089;

    // 0x1429f8b82: sub rcx, rsi
    rcx = t280;

    // 0x1429f8b85: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9211;

    // 0x1429f8b8d: sub rax, rcx
    rax = v11097;

    // 0x1429f8b9a: add rdx, rax
    rdx = t281;

    // 0x1429f8b9d: add rsi, qword ptr [rbp - 0xd0]
    rsi = t282;

    // 0x1429f8ba4: add rsi, rcx
    rsi = v11139;

    // 0x1429f8ba7: mov r14, qword ptr [rbp - 0x80]
    r14 = v9193;

    // 0x1429f8bb9: add rsi, rax
    rsi = t283;

    // 0x1429f8bbc: add rsi, rdx
    rsi = v11163;

    // 0x1429f8bcc: mov rax, qword ptr [rbp - 0x38]
    rax = v10231;

    // 0x1429f8bda: mov rcx, r11
    rcx = v10372;

    // 0x1429f8bfd: add rdi, rax
    rdi = v11209;

    // 0x1429f8c00: sub rdx, rax
    rdx = v11241;

    // 0x1429f8c0d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v10086;

    // 0x1429f8c14: imul rax, rcx
    rax = t284;

    // 0x1429f8c18: lea rsi, [rdx + rcx]
    rsi = v11263;

    // 0x1429f8c1c: add rax, rdx
    rax = v11265;

    // 0x1429f8c23: mov r12, r15
    r12 = v10868;

    // 0x1429f8c26: mov rbx, qword ptr [rbp - 0x10]
    rbx = v10664;

    // 0x1429f8c2a: or r12, rbx
    r12 = v11292;

    // 0x1429f8c2d: mov r8, qword ptr [rbp - 0x18]
    r8 = v10692;

    // 0x1429f8c31: mov rdx, r8
    rdx = v11301;

    // 0x1429f8c34: or rdx, r12
    rdx = v11294;

    // 0x1429f8c3b: mov rcx, rsi
    rcx = v11269;

    // 0x1429f8c42: add rdi, rcx
    rdi = v11325;

    // 0x1429f8c45: sub rax, rcx
    rax = v11271;

    // 0x1429f8c48: sub rsi, rcx
    rsi = v11269;

    // 0x1429f8c4b: mov r9, qword ptr [rbp - 0x20]
    r9 = v10890;

    // 0x1429f8c53: add rdi, rax
    rdi = v11355;

    // 0x1429f8c56: mov rcx, rsi
    rcx = v11345;

    // 0x1429f8c59: sub rcx, rax
    rcx = v11367;

    // 0x1429f8c5c: mov rsi, qword ptr [rbp - 0x88]
    rsi = v9226;

    // 0x1429f8c67: add rcx, rdi
    rcx = v11359;

    // 0x1429f8c6e: mov rax, r11
    rax = v10372;

    // 0x1429f8c71: mov r10, qword ptr [rbp - 0xb0]
    r10 = v10246;

    // 0x1429f8c98: mov rax, qword ptr [rbp - 0x30]
    rax = v8547;

    // 0x1429f8c9c: sub rax, r10
    rax = v11422;

    // 0x1429f8c9f: add rdx, rax
    rdx = v11424;

    // 0x1429f8ca2: or r12, r9
    r12 = v11353;

    // 0x1429f8ca5: or r12, rsi
    r12 = v11377;

    // 0x1429f8ca8: mov rdi, r8
    rdi = v11301;

    // 0x1429f8cab: or r12, r8
    r12 = v11301;

    // 0x1429f8cb2: add rcx, r10
    rcx = v11404;

    // 0x1429f8cb5: add r12, rcx
    r12 = v11467;

    // 0x1429f8cc2: imul rax, qword ptr [rbp - 0xd8]
    rax = t285;

    // 0x1429f8ccd: mov r11b, byte ptr [rbp - 1]
    r11 = t286;

    // 0x1429f8cda: or rdx, r14
    rdx = v11502;

    // 0x1429f8ce1: mov rcx, qword ptr [rbp - 0x90]
    rcx = v9295;

    // 0x1429f8ce8: imul rcx, rdx
    rcx = v11527;

    // 0x1429f8cec: add rcx, rax
    rcx = t287;

    // 0x1429f8d04: mov r8, qword ptr [rbp - 0x78]
    r8 = v10099;

    // 0x1429f8d08: imul rdx, r8
    rdx = t288;

    // 0x1429f8d0c: or rbx, rdi
    rbx = v11454;

    // 0x1429f8d13: mov rax, rbx
    rax = v11562;

    // 0x1429f8d24: mov rcx, rax
    rcx = v11582;

    // 0x1429f8d2b: add rcx, rdx
    rcx = v11558;

    // 0x1429f8d32: mov rdx, r9
    rdx = v11353;

    // 0x1429f8d35: or rdx, r15
    rdx = v10868;

    // 0x1429f8d42: imul rsi, r8
    rsi = t289;

    // 0x1429f8d46: add rsi, rax
    rsi = v11617;

    // 0x1429f8d4d: add rcx, rsi
    rcx = v11594;

    // 0x1429f8d50: sub rax, rsi
    rax = v11602;

    // 0x1429f8d5d: mov rsi, r8
    rsi = v11556;

    // 0x1429f8d60: imul rdx, r8
    rdx = t290;

    // 0x1429f8d64: imul rsi, rdi
    rsi = t291;

    // 0x1429f8d68: add rdx, rax
    rdx = v11653;

    // 0x1429f8d6b: add rsi, rax
    rsi = v11657;

    // 0x1429f8d73: add rcx, rdx
    rcx = v11633;

    // 0x1429f8d76: sub rsi, rdx
    rsi = v11669;

    // 0x1429f8d7d: add rsi, rcx
    rsi = v11681;

    // 0x1429f8d84: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8634;

    // 0x1429f8d8b: or cl, byte ptr [rbp - 0x110]
    rcx = t292;

    // 0x1429f8d91: mov rax, qword ptr [rbp - 0x40]
    rax = v8483;

    // 0x1429f8d95: or r11b, al
    r11 = t293;

    // 0x1429f8d98: mov rdx, qword ptr [rbp - 0x108]
    rdx = v8754;

    // 0x1429f8d9f: or dl, al
    rdx = t294;

    // 0x1429f8da1: or dl, cl
    rdx = t295;

    // 0x1429f8da3: and dl, r11b
    rdx = t296;

    // 0x1429f8da6: movzx eax, dl
    rax = t297;

    // 0x1429f8da9: or rax, qword ptr [rbp - 0x88]
    rax = v11763;

    // 0x1429f8dba: imul rcx, rax
    rcx = t298;

    // 0x1429f8dc8: add rax, rcx
    rax = t299;

    // 0x1429f8dcb: inc rax
    rax = t300;

    // 0x1429f8dce: imul rax, qword ptr [rbp - 0xc0]
    rax = t301;

    // 0x1429f8dda: mov rax, qword ptr [rbp - 0x100]
    rax = v10202;

    // 0x1429f8de1: or rax, qword ptr [rbp - 0xf8]
    rax = t302;

    // 0x1429f8de8: mov r15, qword ptr [rbp - 0xf0]
    r15 = v10018;

    // 0x1429f8def: or r15, rax
    r15 = t303;

    // 0x1429f8e00: mov r8, qword ptr [rbp - 0x98]
    r8 = v10112;

    // 0x1429f8e0b: or r15, r9
    r15 = v11821;

    // 0x1429f8e0e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v11305;

    // 0x1429f8e12: or r15, rdx
    r15 = v11838;

    // 0x1429f8e23: mov rdi, rdx
    rdi = v11854;

    // 0x1429f8e2a: add rdi, rcx
    rdi = v11834;

    // 0x1429f8e3f: add rax, rdx
    rax = v11880;

    // 0x1429f8e46: mov r10, r9
    r10 = v11353;

    // 0x1429f8e49: add rdi, rax
    rdi = v11866;

    // 0x1429f8e4c: sub rdx, rax
    rdx = v11874;

    // 0x1429f8e61: add rax, rdx
    rax = v11916;

    // 0x1429f8e64: add r8, rdx
    r8 = v11920;

    // 0x1429f8e67: mov r11, qword ptr [rbp - 0x48]
    r11 = v9211;

    // 0x1429f8e6f: add rdi, rax
    rdi = v11898;

    // 0x1429f8e72: sub r8, rax
    r8 = v11932;

    // 0x1429f8e75: mov r9, qword ptr [rbp - 0x80]
    r9 = v9193;

    // 0x1429f8e7d: add r8, rdi
    r8 = v11946;

    // 0x1429f8e91: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8315;

    // 0x1429f8ea5: imul r8, qword ptr [rbp - 0xa8]
    r8 = t304;

    // 0x1429f8ead: add r8, rax
    r8 = t305;

    // 0x1429f8eba: sub rdx, r8
    rdx = t306;

    // 0x1429f8ec7: mov rax, qword ptr [rbp - 0x140]
    rax = v8302;

    // 0x1429f8ee0: add rax, rdx
    rax = v12022;

    // 0x1429f8ee3: add rsi, rdx
    rsi = v12022;

    // 0x1429f8ee6: add rdi, rdx
    rdi = v12022;

    // 0x1429f8ee9: mov rbx, qword ptr [rbp - 0x10]
    rbx = v11562;

    // 0x1429f8ef1: sub rsi, rbx
    rsi = v12052;

    // 0x1429f8ef9: sub rdi, rbx
    rdi = v12060;

    // 0x1429f8efc: sub rdi, rsi
    rdi = v12086;

    // 0x1429f8f10: sub rdx, r8
    rdx = t307;

    // 0x1429f8f13: sub rdx, rbx
    rdx = v12115;

    // 0x1429f8f16: sub rdx, rsi
    rdx = v12123;

    // 0x1429f8f19: sub rdx, rdi
    rdx = v12131;

    // 0x1429f8f26: add rcx, rdx
    rcx = t308;

    // 0x1429f8f29: sub rax, rbx
    rax = v12044;

    // 0x1429f8f2c: add rbx, r8
    rbx = v12012;

    // 0x1429f8f2f: sub rax, rsi
    rax = v12157;

    // 0x1429f8f32: add rbx, rsi
    rbx = v12165;

    // 0x1429f8f35: sub rax, rdi
    rax = v12173;

    // 0x1429f8f38: add rbx, rdi
    rbx = v12181;

    // 0x1429f8f3f: sub rax, rcx
    rax = v12189;

    // 0x1429f8f42: add rbx, rcx
    rbx = v12197;

    // 0x1429f8f4f: add r14, rbx
    r14 = t309;

    // 0x1429f8f52: mov rdx, r9
    rdx = v11962;

    // 0x1429f8f59: add r14, rax
    r14 = v12227;

    // 0x1429f8f5c: mov rax, qword ptr [rbp - 0xa0]
    rax = v10125;

    // 0x1429f8f63: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v10246;

    // 0x1429f8f6a: sub rax, rcx
    rax = v12249;

    // 0x1429f8f6d: imul rax, qword ptr [rbp - 0x30]
    rax = v12253;

    // 0x1429f8f72: add rax, rcx
    rax = v12261;

    // 0x1429f8f8a: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v9276;

    // 0x1429f8f91: imul rcx, rdi
    rcx = t310;

    // 0x1429f8f95: imul r15, rdi
    r15 = t311;

    // 0x1429f8fa7: imul r8, r15
    r8 = t312;

    // 0x1429f8fab: add r8, rcx
    r8 = t313;

    // 0x1429f8fae: imul rdi, rsi
    rdi = t314;

    // 0x1429f8fb2: imul r15, rax
    r15 = t315;

    // 0x1429f8fb6: add r15, rdi
    r15 = t316;

    // 0x1429f8fc3: mov r9, qword ptr [rbp - 0x38]
    r9 = v10231;

    // 0x1429f8fcb: add rax, r15
    rax = v12322;

    // 0x1429f8fce: lea rdi, [r15 + r9]
    rdi = v12322;

    // 0x1429f8fd6: sub rax, rdi
    rax = v12338;

    // 0x1429f8fd9: add rdi, r8
    rdi = v12306;

    // 0x1429f8fe0: add rdi, rax
    rdi = v12360;

    // 0x1429f8fe3: mov rcx, r9
    rcx = v12332;

    // 0x1429f9008: or r11, rsi
    r11 = v12418;

    // 0x1429f9054: mov r10, qword ptr [rbp - 0xb8]
    r10 = v7595;

    // 0x1429f905b: mov rbx, qword ptr [rbp - 0x60]
    rbx = v11171;

    // 0x1429f9062: mov rax, qword ptr [rbp - 0x58]
    rax = v11383;

    // 0x1429f906e: mov rax, qword ptr [rbp - 0x90]
    rax = v11533;

    // 0x1429f9079: mov rax, qword ptr [rbp - 0x78]
    rax = v11701;

    // 0x1429f9084: mov rax, qword ptr [rbp - 0x40]
    rax = v11795;

    // 0x1429f908f: mov rax, qword ptr [rbp - 0x98]
    rax = v11968;

    // 0x1429f90a4: mov rax, qword ptr [rbp - 0xa0]
    rax = v12265;

    // 0x1429f90b9: mov rax, qword ptr [rbp - 0x130]
    rax = v9343;

    // 0x1429f90de: or rax, rcx
    rax = v12738;

    // 0x1429f90e1: mov rdx, rax
    rdx = v12745;

    // 0x1429f90e4: mov r14, qword ptr [rbp - 0xa8]
    r14 = v10372;

    // 0x1429f910b: add rcx, rax
    rcx = v12745;

    // 0x1429f910e: sub rsi, rax
    rsi = v12768;

    // 0x1429f911b: mov rdi, qword ptr [rbp - 0x120]
    rdi = v10138;

    // 0x1429f9122: imul rax, rdi
    rax = t317;

    // 0x1429f9130: imul rdx, rdi
    rdx = t318;

    // 0x1429f9134: add rdi, rsi
    rdi = v12790;

    // 0x1429f9137: add rax, rsi
    rax = v12792;

    // 0x1429f913a: add rdx, rsi
    rdx = v12798;

    // 0x1429f913d: mov rsi, rdi
    rsi = v12802;

    // 0x1429f9140: mov r15, qword ptr [rbp - 0x10]
    r15 = v11562;

    // 0x1429f9148: sub rax, rsi
    rax = v12810;

    // 0x1429f914b: mov r9, qword ptr [rbp - 0x28]
    r9 = v10868;

    // 0x1429f9153: sub rdx, rsi
    rdx = v12818;

    // 0x1429f9156: add rsi, rax
    rsi = v12844;

    // 0x1429f9159: sub rdx, rax
    rdx = v12848;

    // 0x1429f915c: add rcx, rsi
    rcx = v12856;

    // 0x1429f915f: sub rdi, rsi
    rdi = v12802;

    // 0x1429f9162: mov r12, qword ptr [rbp - 0x20]
    r12 = v10890;

    // 0x1429f916a: add rcx, rdx
    rcx = v12890;

    // 0x1429f916d: sub rdi, rdx
    rdi = v12880;

    // 0x1429f9170: mov r11, qword ptr [rbp - 0x88]
    r11 = v9226;

    // 0x1429f917b: add rdi, rcx
    rdi = v12894;

    // 0x1429f9193: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v10073;

    // 0x1429f919a: sub rax, rdi
    rax = t319;

    // 0x1429f919d: mov rdx, qword ptr [rbp - 0x128]
    rdx = v9967;

    // 0x1429f91a4: sub rax, rdx
    rax = t320;

    // 0x1429f91b1: add rcx, rax
    rcx = t321;

    // 0x1429f91b8: add rcx, rdx
    rcx = v12954;

    // 0x1429f91bb: mov rdx, qword ptr [rbp - 0x68]
    rdx = v10961;

    // 0x1429f91bf: sub rdx, rcx
    rdx = t322;

    // 0x1429f91cc: add rax, rdx
    rax = t323;

    // 0x1429f91d3: lea rdx, [rcx + rax]
    rdx = v12978;

    // 0x1429f91e1: sub rsi, rdx
    rsi = t324;

    // 0x1429f91e9: sub r13, rcx
    r13 = t325;

    // 0x1429f91ec: sub r13, rax
    r13 = v13026;

    // 0x1429f91ef: sub r13, rsi
    r13 = v13034;

    // 0x1429f91fc: add rax, r13
    rax = t326;

    // 0x1429f9204: add rdx, rdi
    rdx = t327;

    // 0x1429f9207: add rdx, rsi
    rdx = v13064;

    // 0x1429f9214: add rcx, rdx
    rcx = t328;

    // 0x1429f9217: add rcx, rax
    rcx = v13082;

    // 0x1429f922b: add rax, qword ptr [rbp - 0x118]
    rax = t329;

    // 0x1429f9237: mov r8, qword ptr [rbp - 0x138]
    r8 = v9769;

    // 0x1429f923e: mov rdx, rdi
    rdx = v12944;

    // 0x1429f9241: add rdx, r8
    rdx = t330;

    // 0x1429f924e: add rcx, rdx
    rcx = t331;

    // 0x1429f9251: add rcx, rax
    rcx = v13137;

    // 0x1429f9265: imul rax, r14
    rax = t332;

    // 0x1429f9273: imul rcx, r14
    rcx = t333;

    // 0x1429f9281: add rdx, rcx
    rdx = t334;

    // 0x1429f9288: sub rcx, rdx
    rcx = v13172;

    // 0x1429f9295: add rsi, rcx
    rsi = t335;

    // 0x1429f929c: sub rcx, rsi
    rcx = v13190;

    // 0x1429f92a9: add rdi, rcx
    rdi = t336;

    // 0x1429f92b0: sub rcx, rdi
    rcx = v13212;

    // 0x1429f92bd: add rcx, r9
    rcx = t337;

    // 0x1429f92c0: add rcx, 0xf0bee
    rcx = t338;

    // 0x1429f92cb: add rax, r8
    rax = t339;

    // 0x1429f92ce: add rax, rdx
    rax = v13264;

    // 0x1429f92d1: add rax, rsi
    rax = v13272;

    // 0x1429f92d4: add rax, rdi
    rax = v13280;

    // 0x1429f92d7: add rax, rcx
    rax = v13288;

    // 0x1429f92e4: add rcx, rax
    rcx = t340;

    // 0x1429f92e7: add rcx, rbx
    rcx = t341;

    // 0x1429f92ea: mov r12, r10
    r12 = v12574;

    // 0x1429f92f4: pop rbp
    rbp = v8271;

    // 0x1403a2305: mov rsp, r12
    rsp = v13322;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12589;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11475;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7636;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12613;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12626;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12652;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12241;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12676;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7712;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12372;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12700;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7749;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12916;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14013c99c: mov rdi, r8
    rdi = v13356;

    // 0x14013c99f: mov rsi, rcx
    rsi = v13350;

    // 0x14013c9ac: mov r15, r8
    r15 = v13356;

    // 0x14013c9b3: mov r8, r15
    r8 = v13540;

    // 0x14013c9ba: mov rcx, r15
    rcx = v13540;

    // 0x14013c9c8: or rsi, rdx
    rsi = v13406;

    // 0x14013c9e4: mov rbx, r9
    rbx = v13380;

    // 0x14013c9e7: xor r15, r8
    r15 = v13540;

    // 0x14013c9ee: xor r15, rdi
    r15 = v13601;

    // 0x14013c9f1: movabs r14, 0x9eb23f4c47de992b
    r14 = 0x9eb23f4c47de992b;

    // 0x14013c9fb: movabs r12, 0x404bbea393a30cbb
    r12 = 0x404bbea393a30cbb;

    // 0x14013cb17: mov r11, rdx
    r11 = v13616;

    // 0x14013cb1a: shl r11, cl
    r11 = 0x0;

    // 0x14013cb35: xor rax, rcx
    rax = v13702;

    // 0x14013cb3b: cmovne rax, r11
    rax = v13704;

    // 0x14013cb43: xor r8, rdi
    r8 = v13626;

    // 0x14013cb46: xor r8, r10
    r8 = v13724;

    // 0x14013cb4b: and ecx, 0x7ffffff
    rcx = 0xfbad62;

    // 0x14013cb51: shr rax, 0x1b
    rax = 0x1df3bbdf43;

    // 0x14013cb60: sub r10, r9
    r10 = v13758;

    // 0x14013cb63: mov rdx, rax
    rdx = v13747;

    // 0x14013cb66: mov r9, rsi
    r9 = v13576;

    // 0x14013cb69: call r10
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t342;
    *(uint8_t*)0x7fff001fee4e = t343;
    *(uint8_t*)0x7fff001fee4d = t344;
    *(uint8_t*)0x7fff001fee4c = t345;
    *(uint8_t*)0x7fff001fee4b = t346;
    *(uint8_t*)0x7fff001fee4a = t347;
    *(uint8_t*)0x7fff001fee49 = t348;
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
    *(uint8_t*)0x7fff001fee77 = t349;
    *(uint8_t*)0x7fff001fee76 = t350;
    *(uint8_t*)0x7fff001fee75 = t351;
    *(uint8_t*)0x7fff001fee74 = t352;
    *(uint8_t*)0x7fff001fee73 = t353;
    *(uint8_t*)0x7fff001fee72 = t354;
    *(uint8_t*)0x7fff001fee71 = t355;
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
    *(uint8_t*)0x7fff001fee97 = t356;
    *(uint8_t*)0x7fff001fee96 = t357;
    *(uint8_t*)0x7fff001fee95 = t358;
    *(uint8_t*)0x7fff001fee94 = t359;
    *(uint8_t*)0x7fff001fee93 = t360;
    *(uint8_t*)0x7fff001fee92 = t361;
    *(uint8_t*)0x7fff001fee91 = t362;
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
    *(uint8_t*)0x7fff001feecf = t363;
    *(uint8_t*)0x7fff001feece = t364;
    *(uint8_t*)0x7fff001feecd = t365;
    *(uint8_t*)0x7fff001feecc = t366;
    *(uint8_t*)0x7fff001feecb = t367;
    *(uint8_t*)0x7fff001feeca = t368;
    *(uint8_t*)0x7fff001feec9 = t369;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t370;
    *(uint8_t*)0x7fff001fee26 = t371;
    *(uint8_t*)0x7fff001fee25 = t372;
    *(uint8_t*)0x7fff001fee24 = t373;
    *(uint8_t*)0x7fff001fee23 = t374;
    *(uint8_t*)0x7fff001fee22 = t375;
    *(uint8_t*)0x7fff001fee21 = t376;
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
    *(uint8_t*)0x7fff001fef2f = t377;
    *(uint8_t*)0x7fff001fef2e = t378;
    *(uint8_t*)0x7fff001fef2d = t379;
    *(uint8_t*)0x7fff001fef2c = t380;
    *(uint8_t*)0x7fff001fef2b = t381;
    *(uint8_t*)0x7fff001fef2a = t382;
    *(uint8_t*)0x7fff001fef29 = t383;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t384;
    *(uint8_t*)0x7fff001fef3e = t385;
    *(uint8_t*)0x7fff001fef3d = t386;
    *(uint8_t*)0x7fff001fef3c = t387;
    *(uint8_t*)0x7fff001fef3b = t388;
    *(uint8_t*)0x7fff001fef3a = t389;
    *(uint8_t*)0x7fff001fef39 = t390;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t391;
    *(uint8_t*)0x7fff001fef46 = t392;
    *(uint8_t*)0x7fff001fef45 = t393;
    *(uint8_t*)0x7fff001fef44 = t394;
    *(uint8_t*)0x7fff001fef43 = t395;
    *(uint8_t*)0x7fff001fef42 = t396;
    *(uint8_t*)0x7fff001fef41 = t397;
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
    *(uint8_t*)0x7fff001fef67 = t398;
    *(uint8_t*)0x7fff001fef66 = t399;
    *(uint8_t*)0x7fff001fef65 = t400;
    *(uint8_t*)0x7fff001fef64 = t401;
    *(uint8_t*)0x7fff001fef63 = t402;
    *(uint8_t*)0x7fff001fef62 = t403;
    *(uint8_t*)0x7fff001fef61 = t404;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t405;
    *(uint8_t*)0x7fff001fef96 = t406;
    *(uint8_t*)0x7fff001fef95 = t407;
    *(uint8_t*)0x7fff001fef94 = t408;
    *(uint8_t*)0x7fff001fef93 = t409;
    *(uint8_t*)0x7fff001fef92 = t410;
    *(uint8_t*)0x7fff001fef91 = t411;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t412;
    *(uint8_t*)0x7fff001fef9e = t413;
    *(uint8_t*)0x7fff001fef9d = t414;
    *(uint8_t*)0x7fff001fef9c = t415;
    *(uint8_t*)0x7fff001fef9b = t416;
    *(uint8_t*)0x7fff001fef9a = t417;
    *(uint8_t*)0x7fff001fef99 = t418;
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
    *(uint8_t*)0x7fff001fefb7 = t419;
    *(uint8_t*)0x7fff001fefb6 = t420;
    *(uint8_t*)0x7fff001fefb5 = t421;
    *(uint8_t*)0x7fff001fefb4 = t422;
    *(uint8_t*)0x7fff001fefb3 = t423;
    *(uint8_t*)0x7fff001fefb2 = t424;
    *(uint8_t*)0x7fff001fefb1 = t425;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140475160: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400d5a0a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400d5a18: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400d5a2d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1416af30b: push rbp
    *(uint8_t*)0x7fff001fee37 = t398;
    *(uint8_t*)0x7fff001fee36 = t399;
    *(uint8_t*)0x7fff001fee35 = t400;
    *(uint8_t*)0x7fff001fee34 = t401;
    *(uint8_t*)0x7fff001fee33 = t402;
    *(uint8_t*)0x7fff001fee32 = t403;
    *(uint8_t*)0x7fff001fee31 = t404;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416af363: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3e239ee5cdea499b;

    // 0x1416af36a: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v2869;

    // 0x1416af37b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3e239ee5cdea499c;

    // 0x1416af38f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6f014bad80d6a898;

    // 0x1416af3a3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6f014bad80d6a897;

    // 0x1416af3ef: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t426;
    *(uint8_t*)0x7fff001fedae = t427;
    *(uint8_t*)0x7fff001fedad = t428;
    *(uint8_t*)0x7fff001fedac = t429;
    *(uint8_t*)0x7fff001fedab = t430;
    *(uint8_t*)0x7fff001fedaa = t431;
    *(uint8_t*)0x7fff001feda9 = t432;
    *(uint64_t*)0x7fff001feda8 = v2994;

    // 0x1416af3f6: mov qword ptr [rbp - 0x138], r12
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x1416af401: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v3024;

    // 0x1416af40d: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t433;
    *(uint8_t*)0x7fff001fed8e = t434;
    *(uint8_t*)0x7fff001fed8d = t435;
    *(uint8_t*)0x7fff001fed8c = t436;
    *(uint8_t*)0x7fff001fed8b = t437;
    *(uint8_t*)0x7fff001fed8a = t438;
    *(uint8_t*)0x7fff001fed89 = t439;
    *(uint64_t*)0x7fff001fed88 = v3037;

    // 0x1416af419: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t440;
    *(uint8_t*)0x7fff001fedc6 = t441;
    *(uint8_t*)0x7fff001fedc5 = t442;
    *(uint8_t*)0x7fff001fedc4 = t443;
    *(uint8_t*)0x7fff001fedc3 = t444;
    *(uint8_t*)0x7fff001fedc2 = t445;
    *(uint8_t*)0x7fff001fedc1 = t446;
    *(uint64_t*)0x7fff001fedc0 = v3050;

    // 0x1416af422: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3063;

    // 0x1416af42b: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t447;
    *(uint8_t*)0x7fff001fedbe = t448;
    *(uint8_t*)0x7fff001fedbd = t449;
    *(uint8_t*)0x7fff001fedbc = t450;
    *(uint8_t*)0x7fff001fedbb = t451;
    *(uint8_t*)0x7fff001fedba = t452;
    *(uint8_t*)0x7fff001fedb9 = t453;
    *(uint64_t*)0x7fff001fedb8 = v3076;

    // 0x1416af437: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t454;
    *(uint8_t*)0x7fff001fee06 = t455;
    *(uint8_t*)0x7fff001fee05 = t456;
    *(uint8_t*)0x7fff001fee04 = t457;
    *(uint8_t*)0x7fff001fee03 = t458;
    *(uint8_t*)0x7fff001fee02 = t459;
    *(uint8_t*)0x7fff001fee01 = t460;
    *(uint64_t*)0x7fff001fee00 = v3089;

    // 0x1416af443: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v3102;

    // 0x1416af452: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3115;

    // 0x1416af461: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t461;
    *(uint8_t*)0x7fff001fecbe = t462;
    *(uint8_t*)0x7fff001fecbd = t463;
    *(uint8_t*)0x7fff001fecbc = t464;
    *(uint8_t*)0x7fff001fecbb = t465;
    *(uint8_t*)0x7fff001fecba = t466;
    *(uint8_t*)0x7fff001fecb9 = t467;
    *(uint64_t*)0x7fff001fecb8 = v3128;

    // 0x1416af470: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t468;
    *(uint8_t*)0x7fff001feda6 = t469;
    *(uint8_t*)0x7fff001feda5 = t470;
    *(uint8_t*)0x7fff001feda4 = t471;
    *(uint8_t*)0x7fff001feda3 = t472;
    *(uint8_t*)0x7fff001feda2 = t473;
    *(uint8_t*)0x7fff001feda1 = t474;
    *(uint64_t*)0x7fff001feda0 = v3141;

    // 0x1416af47f: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t475;
    *(uint8_t*)0x7fff001fedf6 = t476;
    *(uint8_t*)0x7fff001fedf5 = t477;
    *(uint8_t*)0x7fff001fedf4 = t478;
    *(uint8_t*)0x7fff001fedf3 = t479;
    *(uint8_t*)0x7fff001fedf2 = t480;
    *(uint8_t*)0x7fff001fedf1 = t481;
    *(uint64_t*)0x7fff001fedf0 = v3154;

    // 0x1416af48b: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t482;
    *(uint8_t*)0x7fff001fed86 = t483;
    *(uint8_t*)0x7fff001fed85 = t484;
    *(uint8_t*)0x7fff001fed84 = t485;
    *(uint8_t*)0x7fff001fed83 = t486;
    *(uint8_t*)0x7fff001fed82 = t487;
    *(uint8_t*)0x7fff001fed81 = t488;
    *(uint64_t*)0x7fff001fed80 = v3167;

    // 0x1416af49a: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t489;
    *(uint8_t*)0x7fff001fed7e = t490;
    *(uint8_t*)0x7fff001fed7d = t491;
    *(uint8_t*)0x7fff001fed7c = t492;
    *(uint8_t*)0x7fff001fed7b = t493;
    *(uint8_t*)0x7fff001fed7a = t494;
    *(uint8_t*)0x7fff001fed79 = t495;
    *(uint64_t*)0x7fff001fed78 = v3180;

    // 0x1416af4a9: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t496;
    *(uint8_t*)0x7fff001fed4e = t497;
    *(uint8_t*)0x7fff001fed4d = t498;
    *(uint8_t*)0x7fff001fed4c = t499;
    *(uint8_t*)0x7fff001fed4b = t500;
    *(uint8_t*)0x7fff001fed4a = t501;
    *(uint8_t*)0x7fff001fed49 = t502;
    *(uint64_t*)0x7fff001fed48 = v3193;

    // 0x1416af4b8: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0xee;
    *(uint8_t*)0x7fff001fecae = 0x7d;
    *(uint8_t*)0x7fff001fecad = 0x46;
    *(uint8_t*)0x7fff001fecac = 0x44;
    *(uint8_t*)0x7fff001fecab = 0x1b;
    *(uint8_t*)0x7fff001fecaa = 0x96;
    *(uint8_t*)0x7fff001feca9 = 0x18;
    *(uint64_t*)0x7fff001feca8 = v3206;

    // 0x1416af4c9: mov qword ptr [rdi + rdx], r8
    *(uint64_t*)0x7fff001fed38 = v2978;

    // 0x1416af505: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0xb7;
    *(uint8_t*)0x7fff001feca6 = 0xe6;
    *(uint8_t*)0x7fff001feca5 = 0x15;
    *(uint8_t*)0x7fff001feca4 = 0x8b;
    *(uint8_t*)0x7fff001feca3 = 0x66;
    *(uint8_t*)0x7fff001feca2 = 0xbe;
    *(uint8_t*)0x7fff001feca1 = 0xa7;
    *(uint64_t*)0x7fff001feca0 = v3283;

    // 0x1416af544: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0xb7;
    *(uint8_t*)0x7fff001fecc6 = 0xe6;
    *(uint8_t*)0x7fff001fecc5 = 0x15;
    *(uint8_t*)0x7fff001fecc4 = 0x8b;
    *(uint8_t*)0x7fff001fecc3 = 0x66;
    *(uint8_t*)0x7fff001fecc2 = 0xbe;
    *(uint8_t*)0x7fff001fecc1 = 0xa7;
    *(uint64_t*)0x7fff001fecc0 = v3347;

    // 0x1416af583: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0xb7;
    *(uint8_t*)0x7fff001fecb6 = 0xe6;
    *(uint8_t*)0x7fff001fecb5 = 0x15;
    *(uint8_t*)0x7fff001fecb4 = 0x8b;
    *(uint8_t*)0x7fff001fecb3 = 0x66;
    *(uint8_t*)0x7fff001fecb2 = 0xbe;
    *(uint8_t*)0x7fff001fecb1 = 0xa7;
    *(uint64_t*)0x7fff001fecb0 = v3411;

    // 0x1416af5c2: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0xb7;
    *(uint8_t*)0x7fff001fecde = 0xe6;
    *(uint8_t*)0x7fff001fecdd = 0x15;
    *(uint8_t*)0x7fff001fecdc = 0x8b;
    *(uint8_t*)0x7fff001fecdb = 0x66;
    *(uint8_t*)0x7fff001fecda = 0xbe;
    *(uint8_t*)0x7fff001fecd9 = 0xa7;
    *(uint64_t*)0x7fff001fecd8 = v3475;

    // 0x1416af601: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3539;

    // 0x1416af63d: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0xb7;
    *(uint8_t*)0x7fff001fecce = 0xe6;
    *(uint8_t*)0x7fff001feccd = 0x15;
    *(uint8_t*)0x7fff001feccc = 0x8b;
    *(uint8_t*)0x7fff001feccb = 0x66;
    *(uint8_t*)0x7fff001fecca = 0xbe;
    *(uint8_t*)0x7fff001fecc9 = 0xa7;
    *(uint64_t*)0x7fff001fecc8 = v3603;

    // 0x1416af65b: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x1416af6da: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3694;

    // 0x1416af6e7: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v2920;

    // 0x1416af6ff: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3829;

    // 0x1416af72d: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x1416af762: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3949;

    // 0x1416af7f2: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3972;

    // 0x1416af81e: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4163;

    // 0x1416af833: mov qword ptr [rbp - 0x118], r11
    *(uint64_t*)0x7fff001fed18 = v4194;

    // 0x1416af842: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4215;

    // 0x1416af849: mov qword ptr [rbp - 0x110], r12
    *(uint64_t*)0x7fff001fed20 = v4230;

    // 0x1416af858: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4251;

    // 0x1416af85c: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v4048;

    // 0x1416af875: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4300;

    // 0x1416af8b7: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4378;

    // 0x1416af8be: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v4396;

    // 0x1416af8cf: mov qword ptr [rbp - 0x128], r10
    *(uint64_t*)0x7fff001fed08 = v4423;

    // 0x1416af91c: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x25;
    *(uint8_t*)0x7fff001fece1 = 0xf8;
    *(uint64_t*)0x7fff001fece0 = v4503;

    // 0x1416afa11: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xff;
    *(uint8_t*)0x7fff001fecee = 0xff;
    *(uint8_t*)0x7fff001feced = 0xff;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0xff;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xff;
    *(uint64_t*)0x7fff001fece8 = v4779;

    // 0x1416afa5b: cmp r10, rcx
    *(bytes<0>*)<sym> = t503;

    // 0x1416afa62: and edi, ebx
    *(bytes<0>*)<sym> = t504;

    // 0x1416afada: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v5016;

    // 0x1416afb1d: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v5096;

    // 0x1416afb38: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5133;

    // 0x1416afbc9: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5303;

    // 0x1416afbd7: mov qword ptr [rbp - 0x140], rsi
    *(uint64_t*)0x7fff001fecf0 = v5332;

    // 0x1416afd06: mov qword ptr [rbp - 0xc8], r15
    *(uint64_t*)0x7fff001fed68 = v5674;

    // 0x1416afd44: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v5760;

    // 0x1416afd6e: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v5808;

    // 0x1416afe17: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t505;
    *(uint8_t*)0x7fff001fedce = t506;
    *(uint8_t*)0x7fff001fedcd = t507;
    *(uint8_t*)0x7fff001fedcc = t508;
    *(uint8_t*)0x7fff001fedcb = t509;
    *(uint8_t*)0x7fff001fedca = t510;
    *(uint8_t*)0x7fff001fedc9 = t511;
    *(uint64_t*)0x7fff001fedc8 = v6040;

    // 0x1416afe3e: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v6076;

    // 0x1416afe68: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6125;

    // 0x1416afe7b: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v6142;

    // 0x1416afe90: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v6175;

    // 0x1416afefe: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t512;
    *(uint8_t*)0x7fff001fed8e = t513;
    *(uint8_t*)0x7fff001fed8d = t514;
    *(uint8_t*)0x7fff001fed8c = t515;
    *(uint8_t*)0x7fff001fed8b = t516;
    *(uint8_t*)0x7fff001fed8a = t517;
    *(uint8_t*)0x7fff001fed89 = t518;
    *(uint64_t*)0x7fff001fed88 = v6306;

    // 0x1416aff5a: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v6414;

    // 0x1416aff65: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v6436;

    // 0x1416aff8d: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v6394;

    // 0x1416affb2: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t519;
    *(uint8_t*)0x7fff001fee0e = t520;
    *(uint8_t*)0x7fff001fee0d = t521;
    *(uint8_t*)0x7fff001fee0c = t522;
    *(uint8_t*)0x7fff001fee0b = t523;
    *(uint8_t*)0x7fff001fee0a = t524;
    *(uint8_t*)0x7fff001fee09 = t525;
    *(uint64_t*)0x7fff001fee08 = v6552;

    // 0x1416affe2: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t526;
    *(uint8_t*)0x7fff001fedb6 = t527;
    *(uint8_t*)0x7fff001fedb5 = t528;
    *(uint8_t*)0x7fff001fedb4 = t529;
    *(uint8_t*)0x7fff001fedb3 = t530;
    *(uint8_t*)0x7fff001fedb2 = t531;
    *(uint8_t*)0x7fff001fedb1 = t532;
    *(uint64_t*)0x7fff001fedb0 = v6613;

    // 0x1416afff6: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t533;
    *(uint8_t*)0x7fff001fee06 = t534;
    *(uint8_t*)0x7fff001fee05 = t535;
    *(uint8_t*)0x7fff001fee04 = t536;
    *(uint8_t*)0x7fff001fee03 = t537;
    *(uint8_t*)0x7fff001fee02 = t538;
    *(uint8_t*)0x7fff001fee01 = t539;
    *(uint64_t*)0x7fff001fee00 = v6659;

    // 0x1416b009b: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v6823;

    // 0x1416b0100: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v6929;

    // 0x1416b0134: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v6334;

    // 0x1416b014c: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v6469;

    // 0x1416b015d: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t540;
    *(uint8_t*)0x7fff001feda6 = t541;
    *(uint8_t*)0x7fff001feda5 = t542;
    *(uint8_t*)0x7fff001feda4 = t543;
    *(uint8_t*)0x7fff001feda3 = t544;
    *(uint8_t*)0x7fff001feda2 = t545;
    *(uint8_t*)0x7fff001feda1 = t546;
    *(uint64_t*)0x7fff001feda0 = v7067;

    // 0x1416b01c1: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t547;
    *(uint8_t*)0x7fff001fed86 = t548;
    *(uint8_t*)0x7fff001fed85 = t549;
    *(uint8_t*)0x7fff001fed84 = t550;
    *(uint8_t*)0x7fff001fed83 = t551;
    *(uint8_t*)0x7fff001fed82 = t552;
    *(uint8_t*)0x7fff001fed81 = t553;
    *(uint64_t*)0x7fff001fed80 = v7192;

    // 0x1416b01e0: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t554;
    *(uint8_t*)0x7fff001fed7e = t555;
    *(uint8_t*)0x7fff001fed7d = t556;
    *(uint8_t*)0x7fff001fed7c = t557;
    *(uint8_t*)0x7fff001fed7b = t558;
    *(uint8_t*)0x7fff001fed7a = t559;
    *(uint8_t*)0x7fff001fed79 = t560;
    *(uint64_t*)0x7fff001fed78 = v7227;

    // 0x1416b021c: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t561;
    *(uint8_t*)0x7fff001fedf6 = t562;
    *(uint8_t*)0x7fff001fedf5 = t563;
    *(uint8_t*)0x7fff001fedf4 = t564;
    *(uint8_t*)0x7fff001fedf3 = t565;
    *(uint8_t*)0x7fff001fedf2 = t566;
    *(uint8_t*)0x7fff001fedf1 = t567;
    *(uint64_t*)0x7fff001fedf0 = v7270;

    // 0x1416b0224: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t568;
    *(uint8_t*)0x7fff001fee26 = t569;
    *(uint8_t*)0x7fff001fee25 = t570;
    *(uint8_t*)0x7fff001fee24 = t571;
    *(uint8_t*)0x7fff001fee23 = t572;
    *(uint8_t*)0x7fff001fee22 = t573;
    *(uint8_t*)0x7fff001fee21 = t574;
    *(uint64_t*)0x7fff001fee20 = v7289;

    // 0x1416b02d4: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0xfea98f56;

    // 0x1416b02f0: mov qword ptr [r12 + rbx], r13
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x40;
    *(uint8_t*)0x7fff001fec9a = 0x25;
    *(uint8_t*)0x7fff001fec99 = 0xf8;
    *(uint64_t*)0x7fff001fec98 = v7506;

    // 0x1416b030f: cmp r11d, edx
    *(bytes<0>*)<sym> = 0xfc36d7b6;

    // 0x1416b031d: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t575;
    *(uint8_t*)0x7fff001fee46 = t576;
    *(uint8_t*)0x7fff001fee45 = t577;
    *(uint8_t*)0x7fff001fee44 = t578;
    *(uint8_t*)0x7fff001fee43 = t579;
    *(uint8_t*)0x7fff001fee42 = t580;
    *(uint8_t*)0x7fff001fee41 = t581;
    *(uint64_t*)0x7fff001fee40 = v7597;

    // 0x1416b0328: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t582;
    *(uint8_t*)0x7fff001fee4e = t583;
    *(uint8_t*)0x7fff001fee4d = t584;
    *(uint8_t*)0x7fff001fee4c = t585;
    *(uint8_t*)0x7fff001fee4b = t586;
    *(uint8_t*)0x7fff001fee4a = t587;
    *(uint8_t*)0x7fff001fee49 = t588;
    *(uint64_t*)0x7fff001fee48 = v7610;

    // 0x1416b0331: mov qword ptr [r12 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t589;
    *(uint8_t*)0x7fff001fee76 = t590;
    *(uint8_t*)0x7fff001fee75 = t591;
    *(uint8_t*)0x7fff001fee74 = t592;
    *(uint8_t*)0x7fff001fee73 = t593;
    *(uint8_t*)0x7fff001fee72 = t594;
    *(uint8_t*)0x7fff001fee71 = t595;
    *(uint64_t*)0x7fff001fee70 = v7623;

    // 0x1416b033a: mov qword ptr [r12 + 0x48], r11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7636;

    // 0x1416b0343: mov qword ptr [r12 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t596;
    *(uint8_t*)0x7fff001fee96 = t597;
    *(uint8_t*)0x7fff001fee95 = t598;
    *(uint8_t*)0x7fff001fee94 = t599;
    *(uint8_t*)0x7fff001fee93 = t600;
    *(uint8_t*)0x7fff001fee92 = t601;
    *(uint8_t*)0x7fff001fee91 = t602;
    *(uint64_t*)0x7fff001fee90 = v7649;

    // 0x1416b034c: mov qword ptr [r12 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t603;
    *(uint8_t*)0x7fff001feece = t604;
    *(uint8_t*)0x7fff001feecd = t605;
    *(uint8_t*)0x7fff001feecc = t606;
    *(uint8_t*)0x7fff001feecb = t607;
    *(uint8_t*)0x7fff001feeca = t608;
    *(uint8_t*)0x7fff001feec9 = t609;
    *(uint64_t*)0x7fff001feec8 = v7662;

    // 0x1416b035b: mov qword ptr [r12 + 0xe8], r11
    *(uint64_t*)0x7fff001fef28 = v7675;

    // 0x1416b0367: mov qword ptr [r12 + 0xf0], r11
    *(uint64_t*)0x7fff001fef30 = v7688;

    // 0x1416b036f: mov qword ptr [r12 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t610;
    *(uint8_t*)0x7fff001fef3e = t611;
    *(uint8_t*)0x7fff001fef3d = t612;
    *(uint8_t*)0x7fff001fef3c = t613;
    *(uint8_t*)0x7fff001fef3b = t614;
    *(uint8_t*)0x7fff001fef3a = t615;
    *(uint8_t*)0x7fff001fef39 = t616;
    *(uint64_t*)0x7fff001fef38 = v7025;

    // 0x1416b037e: mov qword ptr [r12 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t617;
    *(uint8_t*)0x7fff001fef46 = t618;
    *(uint8_t*)0x7fff001fef45 = t619;
    *(uint8_t*)0x7fff001fef44 = t620;
    *(uint8_t*)0x7fff001fef43 = t621;
    *(uint8_t*)0x7fff001fef42 = t622;
    *(uint8_t*)0x7fff001fef41 = t623;
    *(uint64_t*)0x7fff001fef40 = v7712;

    // 0x1416b0386: mov qword ptr [r12 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t624;
    *(uint8_t*)0x7fff001fef66 = t625;
    *(uint8_t*)0x7fff001fef65 = t626;
    *(uint8_t*)0x7fff001fef64 = t627;
    *(uint8_t*)0x7fff001fef63 = t628;
    *(uint8_t*)0x7fff001fef62 = t629;
    *(uint8_t*)0x7fff001fef61 = t630;
    *(uint64_t*)0x7fff001fef60 = v7166;

    // 0x1416b0395: mov qword ptr [r12 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t631;
    *(uint8_t*)0x7fff001fef96 = t632;
    *(uint8_t*)0x7fff001fef95 = t633;
    *(uint8_t*)0x7fff001fef94 = t634;
    *(uint8_t*)0x7fff001fef93 = t635;
    *(uint8_t*)0x7fff001fef92 = t636;
    *(uint8_t*)0x7fff001fef91 = t637;
    *(uint64_t*)0x7fff001fef90 = v7736;

    // 0x1416b03a4: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t638;
    *(uint8_t*)0x7fff001fef9e = t639;
    *(uint8_t*)0x7fff001fef9d = t640;
    *(uint8_t*)0x7fff001fef9c = t641;
    *(uint8_t*)0x7fff001fef9b = t642;
    *(uint8_t*)0x7fff001fef9a = t643;
    *(uint8_t*)0x7fff001fef99 = t644;
    *(uint64_t*)0x7fff001fef98 = v7749;

    // 0x1416b03b1: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3c9284a;

    // 0x1416b0417: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t645;
    *(uint8_t*)0x7fff001fefb6 = t646;
    *(uint8_t*)0x7fff001fefb5 = t647;
    *(uint8_t*)0x7fff001fefb4 = t648;
    *(uint8_t*)0x7fff001fefb3 = t649;
    *(uint8_t*)0x7fff001fefb2 = t650;
    *(uint8_t*)0x7fff001fefb1 = t651;
    *(uint64_t*)0x7fff001fefb0 = v7890;

    // 0x1416b0487: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8009;

    // 0x1416b04aa: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8039;

    // 0x1416b04e2: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8092;

    // 0x1429f8211: push rbp
    *(uint8_t*)0x7fff001fee37 = t652;
    *(uint8_t*)0x7fff001fee36 = t653;
    *(uint8_t*)0x7fff001fee35 = t654;
    *(uint8_t*)0x7fff001fee34 = t655;
    *(uint8_t*)0x7fff001fee33 = t656;
    *(uint8_t*)0x7fff001fee32 = t657;
    *(uint8_t*)0x7fff001fee31 = t658;
    *(uint64_t*)0x7fff001fee30 = v8271;

    // 0x1429f8231: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v8302;

    // 0x1429f8259: cmp r14, rax
    *(bytes<0>*)<sym> = 0xdebd95112734a216;

    // 0x1429f8262: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8343;

    // 0x1429f826d: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v8300;

    // 0x1429f8294: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v8411;

    // 0x1429f82a6: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8432;

    // 0x1429f82b7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x41f87fa821ef3244;

    // 0x1429f82ca: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x77f7c1bab7199bf3;

    // 0x1429f82d1: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v8483;

    // 0x1429f8342: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t659;
    *(uint8_t*)0x7fff001fee0e = t660;
    *(uint8_t*)0x7fff001fee0d = t661;
    *(uint8_t*)0x7fff001fee0c = t662;
    *(uint8_t*)0x7fff001fee0b = t663;
    *(uint8_t*)0x7fff001fee0a = t664;
    *(uint8_t*)0x7fff001fee09 = t665;
    *(uint64_t*)0x7fff001fee08 = v8616;

    // 0x1429f8349: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8634;

    // 0x1429f835a: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t666;
    *(uint8_t*)0x7fff001fee06 = t667;
    *(uint8_t*)0x7fff001fee05 = t668;
    *(uint8_t*)0x7fff001fee04 = t669;
    *(uint8_t*)0x7fff001fee03 = t670;
    *(uint8_t*)0x7fff001fee02 = t671;
    *(uint8_t*)0x7fff001fee01 = t672;
    *(uint64_t*)0x7fff001fee00 = v8547;

    // 0x1429f8383: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t673;
    *(uint8_t*)0x7fff001fedce = t674;
    *(uint8_t*)0x7fff001fedcd = t675;
    *(uint8_t*)0x7fff001fedcc = t676;
    *(uint8_t*)0x7fff001fedcb = t677;
    *(uint8_t*)0x7fff001fedca = t678;
    *(uint8_t*)0x7fff001fedc9 = t679;
    *(uint64_t*)0x7fff001fedc8 = v8596;

    // 0x1429f8397: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t680;
    *(uint8_t*)0x7fff001fee16 = t681;
    *(uint8_t*)0x7fff001fee15 = t682;
    *(uint8_t*)0x7fff001fee14 = t683;
    *(uint8_t*)0x7fff001fee13 = t684;
    *(uint8_t*)0x7fff001fee12 = t685;
    *(uint8_t*)0x7fff001fee11 = t686;
    *(uint64_t*)0x7fff001fee10 = v8736;

    // 0x1429f839f: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8754;

    // 0x1429f83e5: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t687;
    *(uint8_t*)0x7fff001fedd6 = t688;
    *(uint8_t*)0x7fff001fedd5 = t689;
    *(uint8_t*)0x7fff001fedd4 = t690;
    *(uint8_t*)0x7fff001fedd3 = t691;
    *(uint8_t*)0x7fff001fedd2 = t692;
    *(uint8_t*)0x7fff001fedd1 = t693;
    *(uint64_t*)0x7fff001fedd0 = v8834;

    // 0x1429f83ed: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8852;

    // 0x1429f8471: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v8871;

    // 0x1429f8497: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v8916;

    // 0x1429f850a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9193;

    // 0x1429f8511: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9211;

    // 0x1429f851b: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9226;

    // 0x1429f854f: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t694;
    *(uint8_t*)0x7fff001fed5e = t695;
    *(uint8_t*)0x7fff001fed5d = t696;
    *(uint8_t*)0x7fff001fed5c = t697;
    *(uint8_t*)0x7fff001fed5b = t698;
    *(uint8_t*)0x7fff001fed5a = t699;
    *(uint8_t*)0x7fff001fed59 = t700;
    *(uint64_t*)0x7fff001fed58 = v9276;

    // 0x1429f8569: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t701;
    *(uint8_t*)0x7fff001feda6 = t702;
    *(uint8_t*)0x7fff001feda5 = t703;
    *(uint8_t*)0x7fff001feda4 = t704;
    *(uint8_t*)0x7fff001feda3 = t705;
    *(uint8_t*)0x7fff001feda2 = t706;
    *(uint8_t*)0x7fff001feda1 = t707;
    *(uint64_t*)0x7fff001feda0 = v9295;

    // 0x1429f8599: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t708;
    *(uint8_t*)0x7fff001fed06 = t709;
    *(uint8_t*)0x7fff001fed05 = t710;
    *(uint8_t*)0x7fff001fed04 = t711;
    *(uint8_t*)0x7fff001fed03 = t712;
    *(uint8_t*)0x7fff001fed02 = t713;
    *(uint8_t*)0x7fff001fed01 = t714;
    *(uint64_t*)0x7fff001fed00 = v9343;

    // 0x1429f85b2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x41f87fa821ef3243;

    // 0x1429f85b5: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1429f866e: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x77f7c1bab7199bf4;

    // 0x1429f86af: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9589;

    // 0x1429f86d6: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x2b;
    *(uint8_t*)0x7fff001fedc6 = 0x8a;
    *(uint8_t*)0x7fff001fedc5 = 0x2e;
    *(uint8_t*)0x7fff001fedc4 = 0x25;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x9d;
    *(uint8_t*)0x7fff001fedc1 = 0xcc;
    *(uint64_t*)0x7fff001fedc0 = v8315;

    // 0x1429f86fa: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v7595;

    // 0x1429f8709: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v9769;

    // 0x1429f87b6: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t715;
    *(uint8_t*)0x7fff001fed0e = t716;
    *(uint8_t*)0x7fff001fed0d = t717;
    *(uint8_t*)0x7fff001fed0c = t718;
    *(uint8_t*)0x7fff001fed0b = t719;
    *(uint8_t*)0x7fff001fed0a = t720;
    *(uint8_t*)0x7fff001fed09 = t721;
    *(uint64_t*)0x7fff001fed08 = v9967;

    // 0x1429f87df: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v10018;

    // 0x1429f8815: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t722;
    *(uint8_t*)0x7fff001fed66 = t723;
    *(uint8_t*)0x7fff001fed65 = t724;
    *(uint8_t*)0x7fff001fed64 = t725;
    *(uint8_t*)0x7fff001fed63 = t726;
    *(uint8_t*)0x7fff001fed62 = t727;
    *(uint8_t*)0x7fff001fed61 = t728;
    *(uint64_t*)0x7fff001fed60 = v10073;

    // 0x1429f8820: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t729;
    *(uint8_t*)0x7fff001fed4e = t730;
    *(uint8_t*)0x7fff001fed4d = t731;
    *(uint8_t*)0x7fff001fed4c = t732;
    *(uint8_t*)0x7fff001fed4b = t733;
    *(uint8_t*)0x7fff001fed4a = t734;
    *(uint8_t*)0x7fff001fed49 = t735;
    *(uint64_t*)0x7fff001fed48 = v10086;

    // 0x1429f882e: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t736;
    *(uint8_t*)0x7fff001fedbe = t737;
    *(uint8_t*)0x7fff001fedbd = t738;
    *(uint8_t*)0x7fff001fedbc = t739;
    *(uint8_t*)0x7fff001fedbb = t740;
    *(uint8_t*)0x7fff001fedba = t741;
    *(uint8_t*)0x7fff001fedb9 = t742;
    *(uint64_t*)0x7fff001fedb8 = v10099;

    // 0x1429f8839: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v10112;

    // 0x1429f8847: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t743;
    *(uint8_t*)0x7fff001fed96 = t744;
    *(uint8_t*)0x7fff001fed95 = t745;
    *(uint8_t*)0x7fff001fed94 = t746;
    *(uint8_t*)0x7fff001fed93 = t747;
    *(uint8_t*)0x7fff001fed92 = t748;
    *(uint8_t*)0x7fff001fed91 = t749;
    *(uint64_t*)0x7fff001fed90 = v10125;

    // 0x1429f8855: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t750;
    *(uint8_t*)0x7fff001fed16 = t751;
    *(uint8_t*)0x7fff001fed15 = t752;
    *(uint8_t*)0x7fff001fed14 = t753;
    *(uint8_t*)0x7fff001fed13 = t754;
    *(uint8_t*)0x7fff001fed12 = t755;
    *(uint8_t*)0x7fff001fed11 = t756;
    *(uint64_t*)0x7fff001fed10 = v10138;

    // 0x1429f886e: mov qword ptr [rcx + r9], r8
    *(uint8_t*)0x7fff001ff1f7 = 0x0;
    *(uint8_t*)0x7fff001ff1f6 = 0x0;
    *(uint8_t*)0x7fff001ff1f5 = 0x0;
    *(uint8_t*)0x7fff001ff1f4 = 0x0;
    *(uint8_t*)0x7fff001ff1f3 = 0x0;
    *(uint8_t*)0x7fff001ff1f2 = 0x0;
    *(uint8_t*)0x7fff001ff1f1 = 0x0;
    *(uint64_t*)0x7fff001ff1f0 = v10155;

    // 0x1429f888e: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10202;

    // 0x1429f88a8: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10231;

    // 0x1429f88ba: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10246;

    // 0x1429f88f0: mov qword ptr [rcx + r10], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x13;
    *(uint8_t*)0x7fff001ff009 = 0xc9;
    *(uint64_t*)0x7fff001ff008 = v9846;

    // 0x1429f890a: cmp r11, rax
    *(bytes<0>*)<sym> = t757;

    // 0x1429f8910: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v10347;

    // 0x1429f891f: and eax, ebx
    *(bytes<0>*)<sym> = t758;

    // 0x1429f8a30: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v10664;

    // 0x1429f8a48: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10692;

    // 0x1429f8a7b: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t759;
    *(uint8_t*)0x7fff001fed1e = t760;
    *(uint8_t*)0x7fff001fed1d = t761;
    *(uint8_t*)0x7fff001fed1c = t762;
    *(uint8_t*)0x7fff001fed1b = t763;
    *(uint8_t*)0x7fff001fed1a = t764;
    *(uint8_t*)0x7fff001fed19 = t765;
    *(uint64_t*)0x7fff001fed18 = v10763;

    // 0x1429f8aae: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xaa;

    // 0x1429f8ae2: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10890;

    // 0x1429f8b16: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t766;
    *(uint8_t*)0x7fff001fedce = t767;
    *(uint8_t*)0x7fff001fedcd = t768;
    *(uint8_t*)0x7fff001fedcc = t769;
    *(uint8_t*)0x7fff001fedcb = t770;
    *(uint8_t*)0x7fff001fedca = t771;
    *(uint8_t*)0x7fff001fedc9 = t772;
    *(uint64_t*)0x7fff001fedc8 = v10961;

    // 0x1429f8bbf: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t773;
    *(uint8_t*)0x7fff001fedd6 = t774;
    *(uint8_t*)0x7fff001fedd5 = t775;
    *(uint8_t*)0x7fff001fedd4 = t776;
    *(uint8_t*)0x7fff001fedd3 = t777;
    *(uint8_t*)0x7fff001fedd2 = t778;
    *(uint8_t*)0x7fff001fedd1 = t779;
    *(uint64_t*)0x7fff001fedd0 = v11171;

    // 0x1429f8bd3: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t780;
    *(uint8_t*)0x7fff001fed8e = t781;
    *(uint8_t*)0x7fff001fed8d = t782;
    *(uint8_t*)0x7fff001fed8c = t783;
    *(uint8_t*)0x7fff001fed8b = t784;
    *(uint8_t*)0x7fff001fed8a = t785;
    *(uint8_t*)0x7fff001fed89 = t786;
    *(uint64_t*)0x7fff001fed88 = v10372;

    // 0x1429f8c1f: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10868;

    // 0x1429f8c37: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11305;

    // 0x1429f8c6a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11383;

    // 0x1429f8cdd: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11509;

    // 0x1429f8cef: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t787;
    *(uint8_t*)0x7fff001feda6 = t788;
    *(uint8_t*)0x7fff001feda5 = t789;
    *(uint8_t*)0x7fff001feda4 = t790;
    *(uint8_t*)0x7fff001feda3 = t791;
    *(uint8_t*)0x7fff001feda2 = t792;
    *(uint8_t*)0x7fff001feda1 = t793;
    *(uint64_t*)0x7fff001feda0 = v11533;

    // 0x1429f8d0f: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11562;

    // 0x1429f8d80: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t794;
    *(uint8_t*)0x7fff001fedbe = t795;
    *(uint8_t*)0x7fff001fedbd = t796;
    *(uint8_t*)0x7fff001fedbc = t797;
    *(uint8_t*)0x7fff001fedbb = t798;
    *(uint8_t*)0x7fff001fedba = t799;
    *(uint8_t*)0x7fff001fedb9 = t800;
    *(uint64_t*)0x7fff001fedb8 = v11701;

    // 0x1429f8da6: movzx eax, dl
    *(bytes<0>*)<sym> = t801;
    *(bytes<0>*)<sym> = t802;

    // 0x1429f8dd6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t803;
    *(uint8_t*)0x7fff001fedf6 = t804;
    *(uint8_t*)0x7fff001fedf5 = t805;
    *(uint8_t*)0x7fff001fedf4 = t806;
    *(uint8_t*)0x7fff001fedf3 = t807;
    *(uint8_t*)0x7fff001fedf2 = t808;
    *(uint8_t*)0x7fff001fedf1 = t809;
    *(uint64_t*)0x7fff001fedf0 = v11795;

    // 0x1429f8e80: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf1;
    *(uint64_t*)0x7fff001fed98 = v11968;

    // 0x1429f8f75: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t810;
    *(uint8_t*)0x7fff001fed96 = t811;
    *(uint8_t*)0x7fff001fed95 = t812;
    *(uint8_t*)0x7fff001fed94 = t813;
    *(uint8_t*)0x7fff001fed93 = t814;
    *(uint8_t*)0x7fff001fed92 = t815;
    *(uint8_t*)0x7fff001fed91 = t816;
    *(uint64_t*)0x7fff001fed90 = v12265;

    // 0x1429f9027: cmp esi, r8d
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x1429f903a: cmp r10d, esi
    *(bytes<0>*)<sym> = 0xfff00001;

    // 0x1429f9044: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0xfffff;

    // 0x1429f9051: cmp esi, r9d
    *(bytes<0>*)<sym> = 0xfffff;

    // 0x1429f905f: mov qword ptr [r10], rbx
    *(uint8_t*)0x7fff001fee47 = t817;
    *(uint8_t*)0x7fff001fee46 = t818;
    *(uint8_t*)0x7fff001fee45 = t819;
    *(uint8_t*)0x7fff001fee44 = t820;
    *(uint8_t*)0x7fff001fee43 = t821;
    *(uint8_t*)0x7fff001fee42 = t822;
    *(uint8_t*)0x7fff001fee41 = t823;
    *(uint64_t*)0x7fff001fee40 = v12576;

    // 0x1429f9066: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v12589;

    // 0x1429f906a: mov qword ptr [r10 + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v11475;

    // 0x1429f9075: mov qword ptr [r10 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t824;
    *(uint8_t*)0x7fff001fee96 = t825;
    *(uint8_t*)0x7fff001fee95 = t826;
    *(uint8_t*)0x7fff001fee94 = t827;
    *(uint8_t*)0x7fff001fee93 = t828;
    *(uint8_t*)0x7fff001fee92 = t829;
    *(uint8_t*)0x7fff001fee91 = t830;
    *(uint64_t*)0x7fff001fee90 = v12613;

    // 0x1429f907d: mov qword ptr [r10 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t831;
    *(uint8_t*)0x7fff001feece = t832;
    *(uint8_t*)0x7fff001feecd = t833;
    *(uint8_t*)0x7fff001feecc = t834;
    *(uint8_t*)0x7fff001feecb = t835;
    *(uint8_t*)0x7fff001feeca = t836;
    *(uint8_t*)0x7fff001feec9 = t837;
    *(uint64_t*)0x7fff001feec8 = v12626;

    // 0x1429f9088: mov qword ptr [r10 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t838;
    *(uint8_t*)0x7fff001feeee = t839;
    *(uint8_t*)0x7fff001feeed = t840;
    *(uint8_t*)0x7fff001feeec = t841;
    *(uint8_t*)0x7fff001feeeb = t842;
    *(uint8_t*)0x7fff001feeea = t843;
    *(uint8_t*)0x7fff001feee9 = t844;
    *(uint64_t*)0x7fff001feee8 = v12639;

    // 0x1429f9096: mov qword ptr [r10 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x7f;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xf1;
    *(uint64_t*)0x7fff001fef28 = v12652;

    // 0x1429f909d: mov qword ptr [r10 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t845;
    *(uint8_t*)0x7fff001fef36 = t846;
    *(uint8_t*)0x7fff001fef35 = t847;
    *(uint8_t*)0x7fff001fef34 = t848;
    *(uint8_t*)0x7fff001fef33 = t849;
    *(uint8_t*)0x7fff001fef32 = t850;
    *(uint8_t*)0x7fff001fef31 = t851;
    *(uint64_t*)0x7fff001fef30 = v12241;

    // 0x1429f90ab: mov qword ptr [r10 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t852;
    *(uint8_t*)0x7fff001fef3e = t853;
    *(uint8_t*)0x7fff001fef3d = t854;
    *(uint8_t*)0x7fff001fef3c = t855;
    *(uint8_t*)0x7fff001fef3b = t856;
    *(uint8_t*)0x7fff001fef3a = t857;
    *(uint8_t*)0x7fff001fef39 = t858;
    *(uint64_t*)0x7fff001fef38 = v12676;

    // 0x1429f90b2: mov qword ptr [r10 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t859;
    *(uint8_t*)0x7fff001fef66 = t860;
    *(uint8_t*)0x7fff001fef65 = t861;
    *(uint8_t*)0x7fff001fef64 = t862;
    *(uint8_t*)0x7fff001fef63 = t863;
    *(uint8_t*)0x7fff001fef62 = t864;
    *(uint8_t*)0x7fff001fef61 = t865;
    *(uint64_t*)0x7fff001fef60 = v12372;

    // 0x1429f90c0: mov qword ptr [r10 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t866;
    *(uint8_t*)0x7fff001fef96 = t867;
    *(uint8_t*)0x7fff001fef95 = t868;
    *(uint8_t*)0x7fff001fef94 = t869;
    *(uint8_t*)0x7fff001fef93 = t870;
    *(uint8_t*)0x7fff001fef92 = t871;
    *(uint8_t*)0x7fff001fef91 = t872;
    *(uint64_t*)0x7fff001fef90 = v12700;

    // 0x1429f917e: mov qword ptr [r10 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12916;

    // 0x1429f921a: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t873;
    *(uint8_t*)0x7fff001fefde = t874;
    *(uint8_t*)0x7fff001fefdd = t875;
    *(uint8_t*)0x7fff001fefdc = t876;
    *(uint8_t*)0x7fff001fefdb = t877;
    *(uint8_t*)0x7fff001fefda = t878;
    *(uint8_t*)0x7fff001fefd9 = t879;
    *(uint64_t*)0x7fff001fefd8 = v13090;

    // 0x1429f9254: mov qword ptr [r10 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t880;
    *(uint8_t*)0x7fff001fefe6 = t881;
    *(uint8_t*)0x7fff001fefe5 = t882;
    *(uint8_t*)0x7fff001fefe4 = t883;
    *(uint8_t*)0x7fff001fefe3 = t884;
    *(uint8_t*)0x7fff001fefe2 = t885;
    *(uint8_t*)0x7fff001fefe1 = t886;
    *(uint64_t*)0x7fff001fefe0 = v13145;

    // 0x1403a2308: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x23;
    *(uint64_t*)0x7fff001fee38 = 0x1403a230d;

    // 0x1403a2315: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x23;
    *(uint64_t*)0x7fff001feff8 = 0x1403a2319;

    // 0x14013c98c: push r15
    *(uint8_t*)0x7fff001feff7 = t887;
    *(uint8_t*)0x7fff001feff6 = t888;
    *(uint8_t*)0x7fff001feff5 = t889;
    *(uint8_t*)0x7fff001feff4 = t890;
    *(uint8_t*)0x7fff001feff3 = t891;
    *(uint8_t*)0x7fff001feff2 = t892;
    *(uint8_t*)0x7fff001feff1 = t893;
    *(uint64_t*)0x7fff001feff0 = v13386;

    // 0x14013c98e: push r14
    *(uint8_t*)0x7fff001fefef = t894;
    *(uint8_t*)0x7fff001fefee = t895;
    *(uint8_t*)0x7fff001fefed = t896;
    *(uint8_t*)0x7fff001fefec = t897;
    *(uint8_t*)0x7fff001fefeb = t898;
    *(uint8_t*)0x7fff001fefea = t899;
    *(uint8_t*)0x7fff001fefe9 = t900;
    *(uint64_t*)0x7fff001fefe8 = v13362;

    // 0x14013c990: push r13
    *(uint8_t*)0x7fff001fefe7 = t901;
    *(uint8_t*)0x7fff001fefe6 = t902;
    *(uint8_t*)0x7fff001fefe5 = t903;
    *(uint8_t*)0x7fff001fefe4 = t904;
    *(uint8_t*)0x7fff001fefe3 = t905;
    *(uint8_t*)0x7fff001fefe2 = t906;
    *(uint8_t*)0x7fff001fefe1 = t907;
    *(uint64_t*)0x7fff001fefe0 = v13384;

    // 0x14013c992: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v13360;

    // 0x14013c994: push rsi
    *(uint8_t*)0x7fff001fefd7 = t908;
    *(uint8_t*)0x7fff001fefd6 = t909;
    *(uint8_t*)0x7fff001fefd5 = t910;
    *(uint8_t*)0x7fff001fefd4 = t911;
    *(uint8_t*)0x7fff001fefd3 = t912;
    *(uint8_t*)0x7fff001fefd2 = t913;
    *(uint8_t*)0x7fff001fefd1 = t914;
    *(uint64_t*)0x7fff001fefd0 = v13370;

    // 0x14013c995: push rdi
    *(uint8_t*)0x7fff001fefcf = t915;
    *(uint8_t*)0x7fff001fefce = t916;
    *(uint8_t*)0x7fff001fefcd = t917;
    *(uint8_t*)0x7fff001fefcc = t918;
    *(uint8_t*)0x7fff001fefcb = t919;
    *(uint8_t*)0x7fff001fefca = t920;
    *(uint8_t*)0x7fff001fefc9 = t921;
    *(uint64_t*)0x7fff001fefc8 = v13402;

    // 0x14013c996: push rbp
    *(uint8_t*)0x7fff001fefc7 = t922;
    *(uint8_t*)0x7fff001fefc6 = t923;
    *(uint8_t*)0x7fff001fefc5 = t924;
    *(uint8_t*)0x7fff001fefc4 = t925;
    *(uint8_t*)0x7fff001fefc3 = t926;
    *(uint8_t*)0x7fff001fefc2 = t927;
    *(uint8_t*)0x7fff001fefc1 = t928;
    *(uint64_t*)0x7fff001fefc0 = v13392;

    // 0x14013c997: push rbx
    *(uint8_t*)0x7fff001fefbf = t929;
    *(uint8_t*)0x7fff001fefbe = t930;
    *(uint8_t*)0x7fff001fefbd = t931;
    *(uint8_t*)0x7fff001fefbc = t932;
    *(uint8_t*)0x7fff001fefbb = t933;
    *(uint8_t*)0x7fff001fefba = t934;
    *(uint8_t*)0x7fff001fefb9 = t935;
    *(uint64_t*)0x7fff001fefb8 = v13400;

    // 0x14013c9cb: cmp byte ptr [rsi + 0x20], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x14013ca09: test rdx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14013ca4d: cmp rbx, rax
    *(bytes<0>*)<sym> = v13592;

    // 0x14013ca57: cmp rbx, rax
    *(bytes<0>*)<sym> = v13592;

    // 0x14013ca5f: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14013cb38: test rdx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14013cb69: call r10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x13;
    *(uint8_t*)0x7fff001fef89 = 0xcb;
    *(uint64_t*)0x7fff001fef88 = 0x14013cb6c;

    // 0xa99c168b1c34e828: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = 0x84;
```
