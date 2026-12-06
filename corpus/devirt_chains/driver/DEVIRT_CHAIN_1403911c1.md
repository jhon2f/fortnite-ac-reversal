# Devirtualized pseudocode — chain driver_1403911c1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403911c1` |
| seed | `0xaff3bec3b4b1736` |
| insns_emulated | `2970` |
| expected_insns | `2909` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403ec967` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2606 |
| raw mem_writes | 2871 |
| stmts after lifting | 5477 |
| constant-only writes before fold | 3339 |
| constant-only writes after fold  | 3339 |
| byte-stores coalesced | 299 |
| stmts killed by DCE | 2550 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff090
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v5672 - v5668)
    t2 = (v5618 - v5668)
    t3 = (v5224 - v5775)
    t4 = (v5810 + v5775)
    t5 = (v5842 - v5835)
    t6 = (v5852 + v5844)
    t7 = (v5864 + v5897)
    t8 = (v6040 & v6050)
    t9 = (v6029 >> 0x24)
   t10 = zext<?>(v6084)
   t11 = zext<?>(v6100)
   t12 = zext<?>(v6124)
   t13 = (v6125 << 0x24)
   t14 = (v6147 - v6140)
   t15 = (v6157 + v6140)
   t16 = (v6340 - v6333)
   t17 = (v6350 + v6342)
   t18 = (v6366 + v6360)
   t19 = (v7265 & v7239)
   t20 = (v7274 >> 0x1d)
   t21 = (v7287 & v7239)
   t22 = (v7263 >> 0x3a)
   t23 = (v7448 & v7435)
   t24 = (v7406 & v7435)
   t25 = (v7480 >> 0x27)
   t26 = (v7613 >> 0x26)
   t27 = zext<?>(v7644)
   t28 = (v7408 & v7661)
   t29 = (v7678 << 0x27)
   t30 = (v7686 | v7663)
   t31 = (v7693 - v7713)
   t32 = (v7731 + v7721)
   t33 = (v7817 + v7796)
   t34 = (v8871 ^ v8869)
   t35 = (v8875 * v8869)
   t36 = (v8886 >> 0x3c)
   t37 = (v8895 >> 0x20)
   t38 = (v8897 >> (zext<64>(extract<7:0>(v8888)) & 0x3f))
   t39 = (v8904 ^ v8882)
   t40 = (v8920 ^ v8918)
   t41 = (v8922 * v8918)
   t42 = (v8933 >> 0x3c)
   t43 = (v8942 >> 0x20)
   t44 = (v8944 >> (zext<64>(extract<7:0>(v8935)) & 0x3f))
   t45 = (v8911 * v8869)
   t46 = (v8951 ^ v8929)
   t47 = (v8962 * v8918)
   t48 = (v8958 ^ v8969)
   t49 = (v8982 ^ v8980)
   t50 = (v8986 * v8980)
   t51 = (v8997 >> 0x3c)
   t52 = (v9006 >> 0x20)
   t53 = (v9008 >> (zext<64>(extract<7:0>(v8999)) & 0x3f))
   t54 = (v9022 + v8973)
   t55 = (v9015 ^ v8993)
   t56 = (v9032 * v8980)
   t57 = (v9039 ^ v8969)
   t58 = (v9050 ^ v9043)
   t59 = (v9061 ^ v9059)
   t60 = (v9074 * v9059)
   t61 = (v9085 >> 0x3c)
   t62 = (v9094 >> 0x20)
   t63 = (v9096 >> (zext<64>(extract<7:0>(v9087)) & 0x3f))
   t64 = (v9103 ^ v9081)
   t65 = (v9110 * v9059)
   t66 = (v9117 ^ v8969)
   t67 = (v9128 ^ v9121)
   t68 = (v9130 | v9052)
   t69 = concat(0x0, ((v9149 == 1) ? 0x1 : 0x0))
   t70 = (v8984 ^ v9153)
   t71 = (v9155 * v9153)
   t72 = (v9166 >> 0x3c)
   t73 = (v9175 >> 0x20)
   t74 = (v9177 >> (zext<64>(extract<7:0>(v9168)) & 0x3f))
   t75 = (v9184 ^ v9162)
   t76 = (v9312 * v9153)
   t77 = (v9319 ^ v8969)
   t78 = concat(0x0, ((v9338 == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v9363)
   t80 = (v9024 * v9371)
   t81 = (v9623 - v9595)
   t82 = (v9633 + v9595)
   t83 = (v9851 - v9843)
   t84 = (v9861 + v9853)
   t85 = (v9879 ^ v9875)
   t86 = (v9881 * v9875)
   t87 = (v9892 >> 0x3c)
   t88 = (v9901 >> 0x20)
   t89 = (v9903 >> (zext<64>(extract<7:0>(v9894)) & 0x3f))
   t90 = (v9910 ^ v9888)
   t91 = (v9925 * v9875)
   t92 = (v9938 ^ v9936)
   t93 = (v9940 * v9936)
   t94 = (v9951 >> 0x3c)
   t95 = (v9960 >> 0x20)
   t96 = (v9962 >> (zext<64>(extract<7:0>(v9953)) & 0x3f))
   t97 = (v9969 ^ v9947)
   t98 = (v9976 * v9936)
   t99 = (v9983 ^ v9932)
  t100 = (v9994 ^ v9987)
  t101 = (v10005 ^ v10003)
  t102 = (v10007 * v10003)
  t103 = (v10018 >> 0x3c)
  t104 = (v10027 >> 0x20)
  t105 = (v10029 >> (zext<64>(extract<7:0>(v10020)) & 0x3f))
  t106 = (v10036 ^ v10014)
  t107 = (v10043 * v10003)
  t108 = (v10050 ^ v9932)
  t109 = (v10063 ^ v10061)
  t110 = (v10065 * v10061)
  t111 = (v10076 >> 0x3c)
  t112 = (v10085 >> 0x20)
  t113 = (v10087 >> (zext<64>(extract<7:0>(v10078)) & 0x3f))
  t114 = (v10101 ^ v10054)
  t115 = (v10103 | v9996)
  t116 = (v10094 ^ v10072)
  t117 = (v10117 * v10061)
  t118 = (v10124 ^ v9932)
  t119 = (v10135 ^ v10128)
  t120 = (v10155 - v9917)
  t121 = (v10137 | v10110)
  t122 = concat(0x0, ((v10194 == 1) ? 0x1 : 0x0))
  t123 = (v10200 ^ v10198)
  t124 = (v10202 * v10198)
  t125 = (v10213 >> 0x3c)
  t126 = (v10222 >> 0x20)
  t127 = (v10224 >> (zext<64>(extract<7:0>(v10215)) & 0x3f))
  t128 = (v10231 ^ v10209)
  t129 = (v10256 * v10198)
  t130 = (v10263 ^ v9932)
  t131 = (v10285 - v9917)
  t132 = (v10307 ^ v10303)
  t133 = (v10309 * v10303)
  t134 = (v10320 >> 0x3c)
  t135 = (v10329 >> 0x20)
  t136 = (v10331 >> (zext<64>(extract<7:0>(v10322)) & 0x3f))
  t137 = (v10345 + v10295)
  t138 = (v10338 ^ v10316)
  t139 = (v10355 * v10303)
  t140 = (v10368 ^ v10366)
  t141 = (v10370 * v10366)
  t142 = (v10381 >> 0x3c)
  t143 = (v10390 >> 0x20)
  t144 = (v10392 >> (zext<64>(extract<7:0>(v10383)) & 0x3f))
  t145 = (v10399 ^ v10377)
  t146 = (v10406 * v10366)
  t147 = (v10413 ^ v10362)
  t148 = (v10424 ^ v10417)
  t149 = (v10435 ^ v10433)
  t150 = (v10437 * v10433)
  t151 = (v10448 >> 0x3c)
  t152 = (v10457 >> 0x20)
  t153 = (v10459 >> (zext<64>(extract<7:0>(v10450)) & 0x3f))
  t154 = (v10466 ^ v10444)
  t155 = (v10473 * v10433)
  t156 = (v10480 ^ v10362)
  t157 = (v10493 ^ v10491)
  t158 = (v10495 * v10491)
  t159 = (v10506 >> 0x3c)
  t160 = (v10515 >> 0x20)
  t161 = (v10517 >> (zext<64>(extract<7:0>(v10508)) & 0x3f))
  t162 = (v10531 ^ v10484)
  t163 = (v10533 | v10426)
  t164 = (v10524 ^ v10502)
  t165 = (v10547 * v10491)
  t166 = (v10554 ^ v10362)
  t167 = (v10565 ^ v10558)
  t168 = (v10599 - v10591)
  t169 = (v10567 | v10540)
  t170 = concat(0x0, ((v10631 == 1) ? 0x1 : 0x0))
  t171 = (v10699 ^ v10697)
  t172 = (v10701 * v10697)
  t173 = (v10712 >> 0x3c)
  t174 = (v10721 >> 0x20)
  t175 = (v10723 >> (zext<64>(extract<7:0>(v10714)) & 0x3f))
  t176 = (v10730 ^ v10708)
  t177 = (v10737 * v10697)
  t178 = (v10744 ^ v10362)
  t179 = (v10755 - v9917)
  t180 = (v10789 + v10781)
  t181 = (v10591 + v9191)
  t182 = (v10815 + v10807)
  t183 = (v10872 | v10874)
  t184 = (v10894 * v7819)
  t185 = (v10905 + v10305)
  t186 = (v10907 - v10901)
  t187 = (v10901 + v7776)
  t188 = (v10933 + v10925)
  t189 = (v10964 - v10962)
  t190 = (v10981 | v10874)
  t191 = (v10966 * v10995)
  t192 = (v11002 + v10962)
  t193 = concat(extract<63:8>(v10954), 0x1)
  t194 = concat(extract<63:8>(v10954), 0x0)
  t195 = (v11211 - v11209)
  t196 = (v11213 * v10995)
  t197 = (v11221 + v11209)
  t198 = (v11388 * v11390)
  t199 = (v11396 + v11392)
  t200 = (v10748 + v11709)
  t201 = (v11737 + v11729)
  t202 = (v11803 + v10267)
  t203 = (v11841 + v11833)
  t204 = (v11925 * v11390)
  t205 = (v11392 - v11406)
  t206 = (v11939 + v11931)
  t207 = (v11961 + v11953)
  t208 = (v11983 + v11975)
  t209 = (v11927 + v11781)
  t210 = (v11997 + v11406)
  t211 = (v12037 + v12029)
  t212 = (v12039 + v10842)
  t213 = zext<?>(v12153)
  t214 = zext<?>(v12364)
  t215 = zext<?>(v12425)
  t216 = zext<?>(v12756)
  t217 = zext<?>(v12847)
  t218 = (v12900 + v12898)
  t219 = (v12921 + v12898)
  t220 = (v12902 + 0x140003dc3)
  t221 = (v12950 + v12942)
  t222 = (v13001 ^ v12999)
  t223 = (v13020 - v13003)
  t224 = (v13066 + v13012)
  t225 = concat(0x0, ((v13359 == 1) ? 0x1 : 0x0))
  t226 = concat(0x0, (((~(v13389) & ~(v13393)) == 1) ? 0x1 : 0x0))
  t227 = concat(0x0, (((~(v13410) & ~(v13414)) == 1) ? 0x1 : 0x0))
  t228 = concat(0x0, ((v13440 == 1) ? 0x1 : 0x0))
  t229 = (v13066 + v13463)
  t230 = (v13471 - v13342)
  t231 = (v13003 + v12984)
  t232 = (v13487 + v13342)
  t233 = (v13514 | v13397)
  t234 = (v13479 * v13516)
  t235 = (v13506 + v13536)
  t236 = (v13559 ^ v12999)
  t237 = (v13568 - v13561)
  t238 = (v13012 + v13570)
  t239 = (v13570 + v13463)
  t240 = (v13586 - v13605)
  t241 = (v13609 * v13516)
  t242 = (v13561 + v12984)
  t243 = (v13621 + v13605)
  t244 = (v13629 + v13617)
  t245 = (v13656 ^ v12999)
  t246 = (v13658 + v13676)
  t247 = -(v13678)
  t248 = (v13680 + v12974)
  t249 = (v13688 + 0xfffffffffffffee0)
  t250 = (v13704 + v13696)
  t251 = (v13658 + v13714)
  t252 = (v13730 + v13722)
  t253 = (v13732 + v13740)
  t254 = (v13744 * v13416)
  t255 = (v13756 ^ v12999)
  t256 = (v13758 + v13714)
  t257 = (v13765 - v13752)
  t258 = (v13781 + v13773)
  t259 = (v13459 + v13752)
  t260 = (v13783 * v13523)
  t261 = (v13791 + v13799)
  t262 = concat(0x0, (((~(v13833) & ~(v13837)) == 1) ? 0x1 : 0x0))
  t263 = (v13852 ^ v12999)
  t264 = (v13854 + v13714)
  t265 = (v13861 - v13752)
  t266 = (v13869 - v13799)
  t267 = (v13885 + v13877)
  t268 = (v14122 * v13839)
  t269 = (v14139 ^ v12999)
  t270 = (v14390 + v14141)
  t271 = -(v14392)
  t272 = (v14408 + v14400)
  t273 = (v14418 ^ v14420)
  t274 = (v14422 - v14141)
  t275 = (v14410 * v13397)
  t276 = (v14429 - v14437)
  t277 = (v14449 + v14441)
  t278 = (v14437 + v14392)
  t279 = (v14467 + v14459)
  t280 = (v14451 * v13839)
  t281 = (v14469 + v14477)
  t282 = zext<?>(v15341)
  t283 = zext<?>(v15406)
  t284 = (v15456 * v15349)
  t285 = (v15436 - v15468)
  t286 = (v15484 + v15476)
  t287 = (v15486 * v15407)
  t288 = (v15494 + v15468)
  t289 = zext<?>(v15765)
  t290 = zext<?>(v15772)
  t291 = (v15791 - v15498)
  t292 = (v15793 * v15773)
  t293 = (v15910 - v15498)
  t294 = (v15912 - v15801)
  t295 = (v15970 + v15920)
  t296 = zext<?>(v16205)
  t297 = concat(extract<63:8>(v16206), ((((~(v13833) & ~(v13837)) == 1) ? 0x1 : 0x0) & extract<7:0>(v16208)))
  t298 = (v16217 + v15498)
  t299 = (v16227 - v16219)
  t300 = zext<?>(v16238)
  t301 = (v16229 * v16239)
  t302 = (v16332 - v15498)
  t303 = (v16334 - v15801)
  t304 = (v16350 - v16241)
  t305 = (v16366 + v16358)
  t306 = (v16219 + v14861)
  t307 = (v16376 + v16241)
  t308 = (v16384 + v16398)
  t309 = zext<?>(v16429)
  t310 = concat(extract<63:8>(v16430), (extract<7:0>(v16427) ^ 0xa3))
  t311 = concat(extract<63:8>(v16430), ((extract<7:0>(v16427) ^ 0xa3) + 0xd4))
  t312 = (v16449 >> (zext<64>(((extract<7:0>(v16427) ^ 0xa3) + 0xd4)) & 0x3f))
  t313 = (v14874 - v16451)
  t314 = (v16495 | v16497)
  t315 = (v16506 * v16458)
  t316 = (v16451 + v16524)
  t317 = -(v16528)
  t318 = (v16538 * v16546)
  t319 = (v16524 + v16548)
  t320 = (v16458 - v16552)
  t321 = (v16578 ^ v16427)
  t322 = (v16580 - v16528)
  t323 = (v16587 - v16560)
  t324 = (v16611 + v16603)
  t325 = (v16560 + v16528)
  t326 = (v16613 * v16239)
  t327 = (v16629 - v16656)
  t328 = (v16637 + v16656)
  t329 = (v16722 | v16497)
  t330 = (v16731 | v16493)
  t331 = (v16745 * v16714)
  t332 = -(v16763)
  t333 = (v16714 - v16763)
  t334 = (v16785 * v16239)
  t335 = (v16777 + v16801)
  t336 = (v16813 - v16801)
  t337 = concat(extract<63:8>(v17420), 0x0)
  t338 = (v17518 + v17516)
  t339 = (v17539 - v17520)
  t340 = (v17557 * v17565)
  t341 = (v17567 + v17571)
  t342 = (v17573 * v17575)
  t343 = (v17567 - v17577)
  t344 = (v17589 + v17581)
  t345 = (v17591 * v17599)
  t346 = (v17581 - v17601)
  t347 = (v17605 + v17613)
  t348 = (v17615 + 0x2b683)
  t349 = (v17640 | v17631)
  t350 = (v17647 | v17575)
  t351 = (v17661 | v17654)
  t352 = (v17679 * v17670)
  t353 = (v17710 ^ v17712)
  t354 = concat(extract<63:8>(v17712), ~(extract<7:0>(v17712)))
  t355 = zext<?>(v17724)
  t356 = zext<?>(v17727)
  t357 = (v17728 | v13365)
  t358 = (v17742 | v17631)
  t359 = (v17654 | v17565)
  t360 = (v17803 * v17795)
  t361 = (v17833 - v17835)
  t362 = (v17845 * v17837)
  t363 = (v17714 - v17835)
  t364 = (v17851 - v17847)
  t365 = (v17867 + v17859)
  t366 = (v17835 + v17847)
  t367 = (v17837 - v17847)
  t368 = (v17869 * v17629)
  t369 = (v17877 + v17895)
  t370 = (v17885 - v17895)
  t371 = (v17976 + v17968)
  t372 = (v18009 + v14861)
  t373 = (v18011 + v15892)
  t374 = (v18038 * v17565)
  t375 = (v18052 + v18044)
  t376 = (v18054 * v17893)
  t377 = (v18044 - v18062)
  t378 = (v18066 + v18074)
  t379 = (v18040 + v12984)
  t380 = (v18088 + v17577)
  t381 = (v18096 + v17601)
  t382 = (v18112 + v18062)
  t383 = (v18136 + v18128)
  t384 = (v18138 + v16408)
  t385 = extract<63:56>(v2048)
  t386 = extract<55:48>(v2048)
  t387 = extract<47:40>(v2048)
  t388 = extract<39:32>(v2048)
  t389 = extract<31:24>(v2048)
  t390 = extract<23:16>(v2048)
  t391 = extract<15:8>(v2048)
  t392 = extract<63:56>(v2050)
  t393 = extract<55:48>(v2050)
  t394 = extract<47:40>(v2050)
  t395 = extract<39:32>(v2050)
  t396 = extract<31:24>(v2050)
  t397 = extract<23:16>(v2050)
  t398 = extract<15:8>(v2050)
  t399 = extract<63:56>(v2054)
  t400 = extract<55:48>(v2054)
  t401 = extract<47:40>(v2054)
  t402 = extract<39:32>(v2054)
  t403 = extract<31:24>(v2054)
  t404 = extract<23:16>(v2054)
  t405 = extract<15:8>(v2054)
  t406 = extract<63:56>(v2058)
  t407 = extract<55:48>(v2058)
  t408 = extract<47:40>(v2058)
  t409 = extract<39:32>(v2058)
  t410 = extract<31:24>(v2058)
  t411 = extract<23:16>(v2058)
  t412 = extract<15:8>(v2058)
  t413 = extract<63:56>(v2056)
  t414 = extract<55:48>(v2056)
  t415 = extract<47:40>(v2056)
  t416 = extract<39:32>(v2056)
  t417 = extract<31:24>(v2056)
  t418 = extract<23:16>(v2056)
  t419 = extract<15:8>(v2056)
  t420 = extract<63:56>(v2051)
  t421 = extract<55:48>(v2051)
  t422 = extract<47:40>(v2051)
  t423 = extract<39:32>(v2051)
  t424 = extract<31:24>(v2051)
  t425 = extract<23:16>(v2051)
  t426 = extract<15:8>(v2051)
  t427 = extract<63:56>(v2053)
  t428 = extract<55:48>(v2053)
  t429 = extract<47:40>(v2053)
  t430 = extract<39:32>(v2053)
  t431 = extract<31:24>(v2053)
  t432 = extract<23:16>(v2053)
  t433 = extract<15:8>(v2053)
  t434 = extract<63:56>(v2055)
  t435 = extract<55:48>(v2055)
  t436 = extract<47:40>(v2055)
  t437 = extract<39:32>(v2055)
  t438 = extract<31:24>(v2055)
  t439 = extract<23:16>(v2055)
  t440 = extract<15:8>(v2055)
  t441 = extract<63:56>(v2057)
  t442 = extract<55:48>(v2057)
  t443 = extract<47:40>(v2057)
  t444 = extract<39:32>(v2057)
  t445 = extract<31:24>(v2057)
  t446 = extract<23:16>(v2057)
  t447 = extract<15:8>(v2057)
  t448 = extract<63:56>(v2403)
  t449 = extract<55:48>(v2403)
  t450 = extract<47:40>(v2403)
  t451 = extract<39:32>(v2403)
  t452 = extract<31:24>(v2403)
  t453 = extract<23:16>(v2403)
  t454 = extract<15:8>(v2403)
  t455 = extract<63:56>(v2059)
  t456 = extract<55:48>(v2059)
  t457 = extract<47:40>(v2059)
  t458 = extract<39:32>(v2059)
  t459 = extract<31:24>(v2059)
  t460 = extract<23:16>(v2059)
  t461 = extract<15:8>(v2059)
  t462 = extract<63:56>(v2049)
  t463 = extract<55:48>(v2049)
  t464 = extract<47:40>(v2049)
  t465 = extract<39:32>(v2049)
  t466 = extract<31:24>(v2049)
  t467 = extract<23:16>(v2049)
  t468 = extract<15:8>(v2049)
  t469 = extract<63:56>(v5226)
  t470 = extract<55:48>(v5226)
  t471 = extract<47:40>(v5226)
  t472 = extract<39:32>(v5226)
  t473 = extract<31:24>(v5226)
  t474 = extract<23:16>(v5226)
  t475 = extract<15:8>(v5226)
  t476 = extract<63:56>(v5241)
  t477 = extract<55:48>(v5241)
  t478 = extract<47:40>(v5241)
  t479 = extract<39:32>(v5241)
  t480 = extract<31:24>(v5241)
  t481 = extract<23:16>(v5241)
  t482 = extract<15:8>(v5241)
  t483 = extract<63:56>(v5254)
  t484 = extract<55:48>(v5254)
  t485 = extract<47:40>(v5254)
  t486 = extract<39:32>(v5254)
  t487 = extract<31:24>(v5254)
  t488 = extract<23:16>(v5254)
  t489 = extract<15:8>(v5254)
  t490 = extract<63:56>(v5267)
  t491 = extract<55:48>(v5267)
  t492 = extract<47:40>(v5267)
  t493 = extract<39:32>(v5267)
  t494 = extract<31:24>(v5267)
  t495 = extract<23:16>(v5267)
  t496 = extract<15:8>(v5267)
  t497 = extract<63:56>(v5280)
  t498 = extract<55:48>(v5280)
  t499 = extract<47:40>(v5280)
  t500 = extract<39:32>(v5280)
  t501 = extract<31:24>(v5280)
  t502 = extract<23:16>(v5280)
  t503 = extract<15:8>(v5280)
  t504 = extract<63:56>(v5293)
  t505 = extract<55:48>(v5293)
  t506 = extract<47:40>(v5293)
  t507 = extract<39:32>(v5293)
  t508 = extract<31:24>(v5293)
  t509 = extract<23:16>(v5293)
  t510 = extract<15:8>(v5293)
  t511 = extract<63:56>(v5743)
  t512 = extract<55:48>(v5743)
  t513 = extract<47:40>(v5743)
  t514 = extract<39:32>(v5743)
  t515 = extract<31:24>(v5743)
  t516 = extract<23:16>(v5743)
  t517 = extract<15:8>(v5743)
  t518 = extract<63:56>(v5814)
  t519 = extract<55:48>(v5814)
  t520 = extract<47:40>(v5814)
  t521 = extract<39:32>(v5814)
  t522 = extract<31:24>(v5814)
  t523 = extract<23:16>(v5814)
  t524 = extract<15:8>(v5814)
  t525 = extract<63:56>(v5901)
  t526 = extract<55:48>(v5901)
  t527 = extract<47:40>(v5901)
  t528 = extract<39:32>(v5901)
  t529 = extract<31:24>(v5901)
  t530 = extract<23:16>(v5901)
  t531 = extract<15:8>(v5901)
  t532 = extract<31:0>(v6075)
  t533 = (extract<31:0>(v6075) + zext<?>(v6094))
  t534 = (v6100 - (v6084 + zext<?>(v6118)))
  t535 = extract<63:56>(v6161)
  t536 = extract<55:48>(v6161)
  t537 = extract<47:40>(v6161)
  t538 = extract<39:32>(v6161)
  t539 = extract<31:24>(v6161)
  t540 = extract<23:16>(v6161)
  t541 = extract<15:8>(v6161)
  t542 = extract<63:56>(v6374)
  t543 = extract<55:48>(v6374)
  t544 = extract<47:40>(v6374)
  t545 = extract<39:32>(v6374)
  t546 = extract<31:24>(v6374)
  t547 = extract<23:16>(v6374)
  t548 = extract<15:8>(v6374)
  t549 = extract<63:56>(v6409)
  t550 = extract<55:48>(v6409)
  t551 = extract<47:40>(v6409)
  t552 = extract<39:32>(v6409)
  t553 = extract<31:24>(v6409)
  t554 = extract<23:16>(v6409)
  t555 = extract<15:8>(v6409)
  t556 = extract<63:56>(v6603)
  t557 = extract<55:48>(v6603)
  t558 = extract<47:40>(v6603)
  t559 = extract<39:32>(v6603)
  t560 = extract<31:24>(v6603)
  t561 = extract<23:16>(v6603)
  t562 = extract<15:8>(v6603)
  t563 = extract<63:56>(v7263)
  t564 = extract<55:48>(v7263)
  t565 = extract<47:40>(v7263)
  t566 = extract<39:32>(v7263)
  t567 = extract<31:24>(v7263)
  t568 = extract<23:16>(v7263)
  t569 = extract<15:8>(v7263)
  t570 = extract<63:56>(v7374)
  t571 = extract<55:48>(v7374)
  t572 = extract<47:40>(v7374)
  t573 = extract<39:32>(v7374)
  t574 = extract<31:24>(v7374)
  t575 = extract<23:16>(v7374)
  t576 = extract<15:8>(v7374)
  t577 = (v7473 - v7450)
  t578 = (extract<31:0>(v7482) + zext<?>(v7638))
  t579 = extract<63:56>(v7693)
  t580 = extract<55:48>(v7693)
  t581 = extract<47:40>(v7693)
  t582 = extract<39:32>(v7693)
  t583 = extract<31:24>(v7693)
  t584 = extract<23:16>(v7693)
  t585 = extract<15:8>(v7693)
  t586 = extract<63:56>(v7819)
  t587 = extract<55:48>(v7819)
  t588 = extract<47:40>(v7819)
  t589 = extract<39:32>(v7819)
  t590 = extract<31:24>(v7819)
  t591 = extract<23:16>(v7819)
  t592 = extract<15:8>(v7819)
  t593 = extract<63:56>(v8984)
  t594 = extract<55:48>(v8984)
  t595 = extract<47:40>(v8984)
  t596 = extract<39:32>(v8984)
  t597 = extract<31:24>(v8984)
  t598 = extract<23:16>(v8984)
  t599 = extract<15:8>(v8984)
  t600 = extract<63:56>(v9204)
  t601 = extract<55:48>(v9204)
  t602 = extract<47:40>(v9204)
  t603 = extract<39:32>(v9204)
  t604 = extract<31:24>(v9204)
  t605 = extract<23:16>(v9204)
  t606 = extract<15:8>(v9204)
  t607 = extract<63:56>(v9230)
  t608 = extract<55:48>(v9230)
  t609 = extract<47:40>(v9230)
  t610 = extract<39:32>(v9230)
  t611 = extract<31:24>(v9230)
  t612 = extract<23:16>(v9230)
  t613 = extract<15:8>(v9230)
  t614 = extract<63:56>(v9243)
  t615 = extract<55:48>(v9243)
  t616 = extract<47:40>(v9243)
  t617 = extract<39:32>(v9243)
  t618 = extract<31:24>(v9243)
  t619 = extract<23:16>(v9243)
  t620 = extract<15:8>(v9243)
  t621 = extract<63:56>(v9256)
  t622 = extract<55:48>(v9256)
  t623 = extract<47:40>(v9256)
  t624 = extract<39:32>(v9256)
  t625 = extract<31:24>(v9256)
  t626 = extract<23:16>(v9256)
  t627 = extract<15:8>(v9256)
  t628 = extract<63:56>(v9269)
  t629 = extract<55:48>(v9269)
  t630 = extract<47:40>(v9269)
  t631 = extract<39:32>(v9269)
  t632 = extract<31:24>(v9269)
  t633 = extract<23:16>(v9269)
  t634 = extract<15:8>(v9269)
  t635 = extract<63:56>(v9282)
  t636 = extract<55:48>(v9282)
  t637 = extract<47:40>(v9282)
  t638 = extract<39:32>(v9282)
  t639 = extract<31:24>(v9282)
  t640 = extract<23:16>(v9282)
  t641 = extract<15:8>(v9282)
  t642 = (v9323 - v9330)
  t643 = (extract<31:0>(v9361) & extract<31:0>(v9151))
  t644 = extract<63:56>(v9364)
  t645 = extract<55:48>(v9364)
  t646 = extract<47:40>(v9364)
  t647 = extract<39:32>(v9364)
  t648 = extract<31:24>(v9363)
  t649 = extract<23:16>(v9363)
  t650 = extract<15:8>(v9363)
  t651 = extract<63:56>(v10267)
  t652 = extract<55:48>(v10267)
  t653 = extract<47:40>(v10267)
  t654 = extract<39:32>(v10267)
  t655 = extract<31:24>(v10267)
  t656 = extract<23:16>(v10267)
  t657 = extract<15:8>(v10267)
  t658 = extract<63:56>(v10842)
  t659 = extract<55:48>(v10842)
  t660 = extract<47:40>(v10842)
  t661 = extract<39:32>(v10842)
  t662 = extract<31:24>(v10842)
  t663 = extract<23:16>(v10842)
  t664 = extract<15:8>(v10842)
  t665 = extract<63:56>(v10954)
  t666 = extract<55:48>(v10954)
  t667 = extract<47:40>(v10954)
  t668 = extract<39:32>(v10954)
  t669 = extract<31:24>(v10954)
  t670 = extract<23:16>(v10954)
  t671 = extract<15:8>(v10954)
  t672 = extract<63:56>(v11014)
  t673 = extract<55:48>(v11014)
  t674 = extract<47:40>(v11014)
  t675 = extract<39:32>(v11014)
  t676 = extract<31:24>(v11014)
  t677 = extract<23:16>(v11014)
  t678 = extract<15:8>(v11014)
  t679 = extract<63:56>(v11225)
  t680 = extract<55:48>(v11225)
  t681 = extract<47:40>(v11225)
  t682 = extract<39:32>(v11225)
  t683 = extract<31:24>(v11225)
  t684 = extract<23:16>(v11225)
  t685 = extract<15:8>(v11225)
  t686 = extract<63:56>(v11659)
  t687 = extract<55:48>(v11659)
  t688 = extract<47:40>(v11659)
  t689 = extract<39:32>(v11659)
  t690 = extract<31:24>(v11659)
  t691 = extract<23:16>(v11659)
  t692 = extract<15:8>(v11659)
  t693 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v11662, v11663, v11664, v11665, v11666, v11667, v11668, v11669)
  t694 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v6383, v6384, v6385, v6386, v6387, v6388, v6389, v6390)
  t695 = concat(v6170, v6171, v6172, v6173, v6174, v6175, v6176, v6177, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t696 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v11151, v11152, v11153, v11154, v11155, v11156, v11157, v11158)
  t697 = concat(v11140, v11141, v11142, v11143, v11144, v11145, v11146, v11147, v11129, v11130, v11131, v11132, v11133, v11134, v11135, v11136)
  t698 = extract<63:56>(v12902)
  t699 = extract<55:48>(v12902)
  t700 = extract<47:40>(v12902)
  t701 = extract<39:32>(v12902)
  t702 = extract<31:24>(v12902)
  t703 = extract<23:16>(v12902)
  t704 = extract<15:8>(v12902)
  t705 = extract<63:56>(v12923)
  t706 = extract<55:48>(v12923)
  t707 = extract<47:40>(v12923)
  t708 = extract<39:32>(v12923)
  t709 = extract<31:24>(v12923)
  t710 = extract<23:16>(v12923)
  t711 = extract<15:8>(v12923)
  t712 = extract<63:56>(v12063)
  t713 = extract<55:48>(v12063)
  t714 = extract<47:40>(v12063)
  t715 = extract<39:32>(v12063)
  t716 = extract<31:24>(v12063)
  t717 = extract<23:16>(v12063)
  t718 = extract<15:8>(v12063)
  t719 = (v12999 - v13348)
  t720 = (v12999 - v13378)
  t721 = (v12999 - v13399)
  t722 = (v12999 - v13429)
  t723 = extract<63:56>(v13540)
  t724 = extract<55:48>(v13540)
  t725 = extract<47:40>(v13540)
  t726 = extract<39:32>(v13540)
  t727 = extract<31:24>(v13540)
  t728 = extract<23:16>(v13540)
  t729 = extract<15:8>(v13540)
  t730 = extract<63:56>(v13637)
  t731 = extract<55:48>(v13637)
  t732 = extract<47:40>(v13637)
  t733 = extract<39:32>(v13637)
  t734 = extract<31:24>(v13637)
  t735 = extract<23:16>(v13637)
  t736 = extract<15:8>(v13637)
  t737 = extract<63:56>(v12999)
  t738 = extract<55:48>(v12999)
  t739 = extract<47:40>(v12999)
  t740 = extract<39:32>(v12999)
  t741 = extract<31:24>(v12999)
  t742 = extract<23:16>(v12999)
  t743 = extract<15:8>(v12999)
  t744 = extract<63:56>(v13803)
  t745 = extract<55:48>(v13803)
  t746 = extract<47:40>(v13803)
  t747 = extract<39:32>(v13803)
  t748 = extract<31:24>(v13803)
  t749 = extract<23:16>(v13803)
  t750 = extract<15:8>(v13803)
  t751 = (v12999 - v13822)
  t752 = extract<63:56>(v13887)
  t753 = extract<55:48>(v13887)
  t754 = extract<47:40>(v13887)
  t755 = extract<39:32>(v13887)
  t756 = extract<31:24>(v13887)
  t757 = extract<23:16>(v13887)
  t758 = extract<15:8>(v13887)
  t759 = extract<63:56>(v14124)
  t760 = extract<55:48>(v14124)
  t761 = extract<47:40>(v14124)
  t762 = extract<39:32>(v14124)
  t763 = extract<31:24>(v14124)
  t764 = extract<23:16>(v14124)
  t765 = extract<15:8>(v14124)
  t766 = extract<63:56>(v14481)
  t767 = extract<55:48>(v14481)
  t768 = extract<47:40>(v14481)
  t769 = extract<39:32>(v14481)
  t770 = extract<31:24>(v14481)
  t771 = extract<23:16>(v14481)
  t772 = extract<15:8>(v14481)
  t773 = extract<63:56>(v14861)
  t774 = extract<55:48>(v14861)
  t775 = extract<47:40>(v14861)
  t776 = extract<39:32>(v14861)
  t777 = extract<31:24>(v14861)
  t778 = extract<23:16>(v14861)
  t779 = extract<15:8>(v14861)
  t780 = extract<63:56>(v14876)
  t781 = extract<55:48>(v14876)
  t782 = extract<47:40>(v14876)
  t783 = extract<39:32>(v14876)
  t784 = extract<31:24>(v14876)
  t785 = extract<23:16>(v14876)
  t786 = extract<15:8>(v14876)
  t787 = extract<63:56>(v14904)
  t788 = extract<55:48>(v14904)
  t789 = extract<47:40>(v14904)
  t790 = extract<39:32>(v14904)
  t791 = extract<31:24>(v14904)
  t792 = extract<23:16>(v14904)
  t793 = extract<15:8>(v14904)
  t794 = extract<63:56>(v14917)
  t795 = extract<55:48>(v14917)
  t796 = extract<47:40>(v14917)
  t797 = extract<39:32>(v14917)
  t798 = extract<31:24>(v14917)
  t799 = extract<23:16>(v14917)
  t800 = extract<15:8>(v14917)
  t801 = extract<63:56>(v14956)
  t802 = extract<55:48>(v14956)
  t803 = extract<47:40>(v14956)
  t804 = extract<39:32>(v14956)
  t805 = extract<31:24>(v14956)
  t806 = extract<23:16>(v14956)
  t807 = extract<15:8>(v14956)
  t808 = (0x1 & extract<31:0>(v15339))
  t809 = extract<63:56>(v15342)
  t810 = extract<55:48>(v15342)
  t811 = extract<47:40>(v15342)
  t812 = extract<39:32>(v15342)
  t813 = extract<31:24>(v15341)
  t814 = extract<23:16>(v15341)
  t815 = extract<15:8>(v15341)
  t816 = extract<63:56>(v15407)
  t817 = extract<55:48>(v15407)
  t818 = extract<47:40>(v15407)
  t819 = extract<39:32>(v15407)
  t820 = extract<31:24>(v15406)
  t821 = extract<23:16>(v15406)
  t822 = extract<15:8>(v15406)
  t823 = extract<31:0>(v14420)
  t824 = (v15765 & extract<31:0>(v15770))
  t825 = extract<63:56>(v15773)
  t826 = extract<55:48>(v15773)
  t827 = extract<47:40>(v15773)
  t828 = extract<39:32>(v15773)
  t829 = extract<31:24>(v15772)
  t830 = extract<23:16>(v15772)
  t831 = extract<15:8>(v15772)
  t832 = extract<31:0>(v16203)
  t833 = ((((~(v13833) & ~(v13837)) == 1) ? 0x1 : 0x0) & extract<7:0>(v16208))
  t834 = zext<?>(v16237)
  t835 = extract<63:56>(v16408)
  t836 = extract<55:48>(v16408)
  t837 = extract<47:40>(v16408)
  t838 = extract<39:32>(v16408)
  t839 = extract<31:24>(v16408)
  t840 = extract<23:16>(v16408)
  t841 = extract<15:8>(v16408)
  t842 = extract<31:0>(v16427)
  t843 = extract<63:56>(v16239)
  t844 = extract<55:48>(v16239)
  t845 = extract<47:40>(v16239)
  t846 = extract<39:32>(v16239)
  t847 = extract<31:24>(v16238)
  t848 = extract<23:16>(v16238)
  t849 = extract<15:8>(v16238)
  t850 = extract<63:56>(v16691)
  t851 = extract<55:48>(v16691)
  t852 = extract<47:40>(v16691)
  t853 = extract<39:32>(v16691)
  t854 = extract<31:24>(v16691)
  t855 = extract<23:16>(v16691)
  t856 = extract<15:8>(v16691)
  t857 = extract<63:56>(v16745)
  t858 = extract<55:48>(v16745)
  t859 = extract<47:40>(v16745)
  t860 = extract<39:32>(v16745)
  t861 = extract<31:24>(v16745)
  t862 = extract<23:16>(v16745)
  t863 = extract<15:8>(v16745)
  t864 = extract<63:56>(v16827)
  t865 = extract<55:48>(v16827)
  t866 = extract<47:40>(v16827)
  t867 = extract<39:32>(v16827)
  t868 = extract<31:24>(v16827)
  t869 = extract<23:16>(v16827)
  t870 = extract<15:8>(v16827)
  t871 = extract<63:56>(v17153)
  t872 = extract<55:48>(v17153)
  t873 = extract<47:40>(v17153)
  t874 = extract<39:32>(v17153)
  t875 = extract<31:24>(v17153)
  t876 = extract<23:16>(v17153)
  t877 = extract<15:8>(v17153)
  t878 = extract<63:56>(v17394)
  t879 = extract<55:48>(v17394)
  t880 = extract<47:40>(v17394)
  t881 = extract<39:32>(v17394)
  t882 = extract<31:24>(v17394)
  t883 = extract<23:16>(v17394)
  t884 = extract<15:8>(v17394)
  t885 = extract<63:56>(v17407)
  t886 = extract<55:48>(v17407)
  t887 = extract<47:40>(v17407)
  t888 = extract<39:32>(v17407)
  t889 = extract<31:24>(v17407)
  t890 = extract<23:16>(v17407)
  t891 = extract<15:8>(v17407)
  t892 = extract<63:56>(v17420)
  t893 = extract<55:48>(v17420)
  t894 = extract<47:40>(v17420)
  t895 = extract<39:32>(v17420)
  t896 = extract<31:24>(v17420)
  t897 = extract<23:16>(v17420)
  t898 = extract<15:8>(v17420)
  t899 = extract<63:56>(v17520)
  t900 = extract<55:48>(v17520)
  t901 = extract<47:40>(v17520)
  t902 = extract<39:32>(v17520)
  t903 = extract<31:24>(v17520)
  t904 = extract<23:16>(v17520)
  t905 = extract<15:8>(v17520)
  t906 = extract<63:56>(v17691)
  t907 = extract<55:48>(v17691)
  t908 = extract<47:40>(v17691)
  t909 = extract<39:32>(v17691)
  t910 = extract<31:24>(v17691)
  t911 = extract<23:16>(v17691)
  t912 = extract<15:8>(v17691)
  t913 = ~(extract<7:0>(v17712))
  t914 = zext<?>(v17723)
  t915 = (v17724 & 0x1)
  t916 = extract<63:56>(v17814)
  t917 = extract<55:48>(v17814)
  t918 = extract<47:40>(v17814)
  t919 = extract<39:32>(v17814)
  t920 = extract<31:24>(v17814)
  t921 = extract<23:16>(v17814)
  t922 = extract<15:8>(v17814)
  t923 = extract<63:56>(v17921)
  t924 = extract<55:48>(v17921)
  t925 = extract<47:40>(v17921)
  t926 = extract<39:32>(v17921)
  t927 = extract<31:24>(v17921)
  t928 = extract<23:16>(v17921)
  t929 = extract<15:8>(v17921)
  t930 = extract<63:56>(v17990)
  t931 = extract<55:48>(v17990)
  t932 = extract<47:40>(v17990)
  t933 = extract<39:32>(v17990)
  t934 = extract<31:24>(v17990)
  t935 = extract<23:16>(v17990)
  t936 = extract<15:8>(v17990)
  t937 = extract<63:56>(v18019)
  t938 = extract<55:48>(v18019)
  t939 = extract<47:40>(v18019)
  t940 = extract<39:32>(v18019)
  t941 = extract<31:24>(v18019)
  t942 = extract<23:16>(v18019)
  t943 = extract<15:8>(v18019)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411cb7e1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1422fdb5d: mov rbp, rsp
    rbp = v2770;

    // 0x1422fdb67: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1422fdb6f: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x1422fdb77: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1422fdbae: mov rdi, rcx
    rdi = v2819;

    // 0x1422fdbb1: mov r8, rcx
    r8 = v2819;

    // 0x1422fdbb4: xor rdi, rsi
    rdi = v2821;

    // 0x1422fdbbb: mov rcx, rdi
    rcx = v2834;

    // 0x1422fdbc2: mov rdx, rdi
    rdx = v2834;

    // 0x1422fdbe0: mov rdi, r8
    rdi = v2825;

    // 0x1422fdbe3: mov r15, r8
    r15 = v2825;

    // 0x1422fdbe6: xor rdi, rsi
    rdi = v2882;

    // 0x1422fdbed: mov rcx, rdi
    rcx = v2895;

    // 0x1422fdbf4: mov r8, rdi
    r8 = v2895;

    // 0x1422fdc08: mov r13, r8
    r13 = v2931;

    // 0x1422fdc22: mov rdi, r15
    rdi = v2886;

    // 0x1422fdc29: xor rdi, rdx
    rdi = v2953;

    // 0x1422fdc30: mov rcx, rdi
    rcx = v2975;

    // 0x1422fdc37: mov r8, rdi
    r8 = v2975;

    // 0x1422fdc3e: shr r8, cl
    r8 = v2990;

    // 0x1422fdc5e: or rcx, rsi
    rcx = v2946;

    // 0x1422fdc6e: mov rdi, r15
    rdi = v2886;

    // 0x1422fdc71: xor rdi, rsi
    rdi = v3058;

    // 0x1422fdc78: mov rcx, rdi
    rcx = v3069;

    // 0x1422fdc7f: mov r8, rdi
    r8 = v3069;

    // 0x1422fdcb3: imul rcx, rsi
    rcx = v3126;

    // 0x1422fdcdb: mov rdi, rsi
    rdi = v3185;

    // 0x1422fdd06: mov r13, r11
    r13 = v2796;

    // 0x1422fdd24: mov r15, r10
    r15 = v2792;

    // 0x1422fdd39: imul r9, rsi
    r9 = v3266;

    // 0x1422fdd4e: mov r10, r14
    r10 = v2794;

    // 0x1422fdd51: xor r10, r9
    r10 = v3337;

    // 0x1422fdd58: mov rcx, r10
    rcx = v3348;

    // 0x1422fdd5f: mov rdi, r10
    rdi = v3348;

    // 0x1422fdd73: mov rbx, r14
    rbx = v2794;

    // 0x1422fdd76: xor rbx, r11
    rbx = v3377;

    // 0x1422fdd7d: mov rcx, rbx
    rcx = v3388;

    // 0x1422fdd84: mov r8, rbx
    r8 = v3388;

    // 0x1422fddb6: mov r10, r14
    r10 = v2794;

    // 0x1422fddb9: xor r10, rdi
    r10 = v3456;

    // 0x1422fddc0: mov rcx, r10
    rcx = v3467;

    // 0x1422fddc7: mov r11, r10
    r11 = v3467;

    // 0x1422fddf2: mov r11, r14
    r11 = v2794;

    // 0x1422fddf5: xor r11, rdi
    r11 = v3523;

    // 0x1422fddfc: mov rcx, r11
    rcx = v3534;

    // 0x1422fde03: mov rbx, r11
    rbx = v3534;

    // 0x1422fde37: mov r11, r14
    r11 = v2794;

    // 0x1422fde3a: xor r11, r10
    r11 = v3606;

    // 0x1422fde41: mov rcx, r11
    rcx = v3617;

    // 0x1422fde48: mov rbx, r11
    rbx = v3617;

    // 0x1422fde77: mov r9, rcx
    r9 = v3685;

    // 0x1422fde9e: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3132;

    // 0x1422fdea2: imul rax, rdi
    rax = v3721;

    // 0x1422fdea9: imul rcx, rsi
    rcx = v3743;

    // 0x1422fdec7: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1422fdef4: mov rcx, rsi
    rcx = v3799;

    // 0x1422fdf11: imul rdx, rdi
    rdx = v3840;

    // 0x1422fdf31: add r8, rsi
    r8 = v3850;

    // 0x1422fdf3b: sub rax, rsi
    rax = v3910;

    // 0x1422fdf4b: mov rsi, rcx
    rsi = v3951;

    // 0x1422fdf52: mov rcx, r14
    rcx = v2794;

    // 0x1422fdf63: mov rax, rcx
    rax = v3974;

    // 0x1422fdf69: mov r8, rax
    r8 = v3985;

    // 0x1422fdf73: add rcx, rdx
    rcx = v3986;

    // 0x1422fdf76: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1422fdf7a: add rax, r9
    rax = v4004;

    // 0x1422fdfa7: mov r9, rax
    r9 = v4051;

    // 0x1422fdfaa: mov rdi, rdx
    rdi = v4052;

    // 0x1422fdfbe: add r9, r8
    r9 = v3990;

    // 0x1422fdfee: mov r11, r9
    r11 = v4080;

    // 0x1422fdff5: mov rax, r9
    rax = v4080;

    // 0x1422fe03c: mov rsi, r9
    rsi = v4080;

    // 0x1422fe04f: mov rsi, r9
    rsi = v4080;

    // 0x1422fe0d3: mov r10, rdi
    r10 = v4088;

    // 0x1422fe0e0: mov r9, qword ptr [rbp - 0x28]
    r9 = v3240;

    // 0x1422fe142: btr rdx, 0x3f
    rdx = v4514;

    // 0x1422fe14e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4062;

    // 0x1422fe159: mov rax, rdx
    rax = v4703;

    // 0x1422fe15f: mov rdx, rcx
    rdx = v4723;

    // 0x1422fe17c: mov r10, qword ptr [rbp - 0x18]
    r10 = v3185;

    // 0x1422fe184: add rax, rcx
    rax = v4755;

    // 0x1422fe18e: mov r14, qword ptr [rbp - 0x28]
    r14 = v3240;

    // 0x1422fe195: mov rax, qword ptr [rbp - 0x10]
    rax = v3217;

    // 0x1422fe19b: mov rdi, rcx
    rdi = v4794;

    // 0x1422fe1a2: mov r11, qword ptr [rbp - 0x30]
    r11 = v3132;

    // 0x1422fe1b7: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2886;

    // 0x1422fe1bb: xor rdx, rax
    rdx = v4834;

    // 0x1422fe1c2: mov rcx, rdx
    rcx = v4845;

    // 0x1422fe1c9: mov rsi, rdx
    rsi = v4845;

    // 0x1422fe1e8: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3685;

    // 0x1422fe1ec: sub rdx, rbx
    rdx = v4892;

    // 0x1422fe1fa: sub rsi, rbx
    rsi = v4885;

    // 0x1422fe201: mov rax, rsi
    rax = v4916;

    // 0x1422fe204: sub rax, rdx
    rax = v4935;

    // 0x1422fe21e: mov rax, qword ptr [rbp - 0x70]
    rax = v2794;

    // 0x1422fe222: mov r8, rax
    r8 = v4957;

    // 0x1422fe225: xor r8, rdi
    r8 = v4955;

    // 0x1422fe22c: mov rcx, r8
    rcx = v4968;

    // 0x1422fe233: mov rsi, r8
    rsi = v4968;

    // 0x1422fe241: add r9, rdx
    r9 = v4912;

    // 0x1422fe24e: sub rdx, rbx
    rdx = v5009;

    // 0x1422fe251: sub rdx, r9
    rdx = v5011;

    // 0x1422fe254: mov r15, rdx
    r15 = v5019;

    // 0x1422fe268: mov rdi, rax
    rdi = v4957;

    // 0x1422fe26b: xor rdi, rdx
    rdi = v5040;

    // 0x1422fe272: mov rcx, rdi
    rcx = v5051;

    // 0x1422fe279: mov r8, rdi
    r8 = v5051;

    // 0x1422fe2a4: mov r8, rax
    r8 = v4957;

    // 0x1422fe2a7: mov r12, rax
    r12 = v4957;

    // 0x1422fe2aa: xor r8, rdi
    r8 = v5107;

    // 0x1422fe2b1: mov rcx, r8
    rcx = v5120;

    // 0x1422fe2b8: mov r11, r8
    r11 = v5120;

    // 0x1422fe2f4: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x1422fe2f8: mov rdi, qword ptr [rax + 8]
    rdi = v2048;

    // 0x1422fe2fc: mov r13, qword ptr [rax + 0x30]
    r13 = v2050;

    // 0x1422fe300: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x1422fe30b: mov r10, qword ptr [rax + 0x88]
    r10 = v2058;

    // 0x1422fe312: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x1422fe320: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x1422fe32b: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x1422fe339: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x1422fe347: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x1422fe35c: mov rax, qword ptr [rbp - 0x68]
    rax = v3318;

    // 0x1422fe36e: mov rax, qword ptr [rbp - 0x50]
    rax = v3771;

    // 0x1422fe387: mov rdx, r12
    rdx = v5111;

    // 0x1422fe38a: mov r11, r12
    r11 = v5111;

    // 0x1422fe38d: xor rdx, r14
    rdx = v5331;

    // 0x1422fe394: mov rcx, rdx
    rcx = v5344;

    // 0x1422fe39b: mov rax, rdx
    rax = v5344;

    // 0x1422fe3a5: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3922;

    // 0x1422fe3ac: mov r12, qword ptr [rbp - 0xc0]
    r12 = v4025;

    // 0x1422fe3b3: mov r15, qword ptr [rbp - 0xa8]
    r15 = v4769;

    // 0x1422fe3e2: mov r12, rdx
    r12 = v5436;

    // 0x1422fe3ef: xor r11, rax
    r11 = v5445;

    // 0x1422fe3f6: mov rcx, r11
    rcx = v5454;

    // 0x1422fe3fd: mov rbx, r11
    rbx = v5454;

    // 0x1422fe411: sub rbx, qword ptr [rbp - 0x20]
    rbx = v5494;

    // 0x1422fe415: mov rax, rbx
    rax = v5501;

    // 0x1422fe418: sub rax, r9
    rax = v5509;

    // 0x1422fe41b: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5198;

    // 0x1422fe422: sub rax, rcx
    rax = v5511;

    // 0x1422fe432: add r9, qword ptr [rbp - 0x80]
    r9 = v4006;

    // 0x1422fe436: add r9, rcx
    r9 = v5539;

    // 0x1422fe446: mov r14, qword ptr [rbp - 0x28]
    r14 = v3240;

    // 0x1422fe453: mov rsi, r8
    rsi = v5310;

    // 0x1422fe45d: add rax, rdx
    rax = v5557;

    // 0x1422fe460: mov rcx, rax
    rcx = v5597;

    // 0x1422fe467: sub rdi, rsi
    rdi = v5222;

    // 0x1422fe47c: mov r9, qword ptr [rbp - 0x30]
    r9 = v4816;

    // 0x1422fe480: mov rdx, r9
    rdx = v5646;

    // 0x1422fe483: or rdx, r11
    rdx = v5639;

    // 0x1422fe48a: imul rdx, rdi
    rdx = v5618;

    // 0x1422fe48e: sub r10, rsi
    r10 = v5239;

    // 0x1422fe491: add rsi, rdx
    rsi = v5668;

    // 0x1422fe494: sub r10, rdx
    r10 = t1;

    // 0x1422fe497: sub rdi, rdx
    rdi = t2;

    // 0x1422fe49a: mov rax, qword ptr [rbp - 0x10]
    rax = v5185;

    // 0x1422fe4a2: add rsi, r10
    rsi = v5680;

    // 0x1422fe4a5: sub rdi, r10
    rdi = v5696;

    // 0x1422fe4a8: mov r10, r12
    r10 = v5443;

    // 0x1422fe4b3: add rdi, rsi
    rdi = v5710;

    // 0x1422fe4b6: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x1422fe4c3: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5280;

    // 0x1422fe4ca: sub r13, rsi
    r13 = t3;

    // 0x1422fe4cd: mov rdx, r10
    rdx = v5726;

    // 0x1422fe4d0: or rdx, rax
    rdx = v5704;

    // 0x1422fe4d3: or r11, rdx
    r11 = v5639;

    // 0x1422fe4d6: or r11, r9
    r11 = v5794;

    // 0x1422fe4d9: mov rcx, r9
    rcx = v5646;

    // 0x1422fe4dc: imul r13, r11
    r13 = v5777;

    // 0x1422fe4e0: add r13, rsi
    r13 = t4;

    // 0x1422fe4f5: mov rax, qword ptr [rbp - 0xa0]
    rax = v5226;

    // 0x1422fe4fc: sub rax, rsi
    rax = t5;

    // 0x1422fe509: add rdi, rax
    rdi = t6;

    // 0x1422fe527: or r15, r10
    r15 = v5883;

    // 0x1422fe52a: imul rdi, r15
    rdi = v5854;

    // 0x1422fe52e: add r9, rdi
    r9 = t7;

    // 0x1422fe544: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3799;

    // 0x1422fe54f: mov r13, qword ptr [rbp - 0x38]
    r13 = v4794;

    // 0x1422fe553: mov r10, r13
    r10 = v5930;

    // 0x1422fe564: mov rsi, r10
    rsi = v5934;

    // 0x1422fe56b: add rsi, rax
    rsi = v5926;

    // 0x1422fe584: add rdi, r10
    rdi = v5960;

    // 0x1422fe587: add r9, r10
    r9 = v5964;

    // 0x1422fe58e: add rsi, rdi
    rsi = v5946;

    // 0x1422fe591: sub r9, rdi
    r9 = v5976;

    // 0x1422fe598: add r9, rsi
    r9 = v5988;

    // 0x1422fe5a3: mov rdx, r8
    rdx = v5310;

    // 0x1422fe5a6: mov rax, qword ptr [rbp - 0xb0]
    rax = v5267;

    // 0x1422fe5ad: or rdx, rax
    rdx = v6029;

    // 0x1422fe5b0: lea rsi, [r8 + rax]
    rsi = v6029;

    // 0x1422fe5b4: mov rdi, rsi
    rdi = v6038;

    // 0x1422fe5c4: mov r9, r8
    r9 = v5310;

    // 0x1422fe5ca: and rdi, rdx
    rdi = t8;

    // 0x1422fe5d1: shr rax, 0x24
    rax = t9;

    // 0x1422fe5d8: or r10d, eax
    r10 = t10;

    // 0x1422fe5de: adc r8d, eax
    r8 = t11;

    // 0x1422fe5e7: sbb r8d, r10d
    r8 = t12;

    // 0x1422fe5ea: shl r8, 0x24
    r8 = t13;

    // 0x1422fe5ee: or r8, rsi
    r8 = v6133;

    // 0x1422fe5f1: mov rax, qword ptr [rbp - 0xb8]
    rax = v5241;

    // 0x1422fe5f8: sub rax, r8
    rax = t14;

    // 0x1422fe5fb: imul rax, r11
    rax = v6149;

    // 0x1422fe5ff: add rax, r8
    rax = t15;

    // 0x1422fe618: mov r9, qword ptr [rbp - 0x70]
    r9 = v2794;

    // 0x1422fe62e: mov rdx, r13
    rdx = v6190;

    // 0x1422fe635: add rdx, r8
    rdx = v6186;

    // 0x1422fe64a: add rdi, r13
    rdi = v6210;

    // 0x1422fe651: mov r10, rcx
    r10 = v5808;

    // 0x1422fe654: add rdx, rdi
    rdx = v6228;

    // 0x1422fe657: sub r13, rdi
    r13 = v6210;

    // 0x1422fe662: add rdi, r13
    rdi = v6242;

    // 0x1422fe665: add rdi, qword ptr [rbp - 0x48]
    rdi = v4703;

    // 0x1422fe66d: add r9, r13
    r9 = v6242;

    // 0x1422fe670: mov r8, qword ptr [rbp - 0x10]
    r8 = v5185;

    // 0x1422fe678: add rdx, rdi
    rdx = v6286;

    // 0x1422fe67b: sub r9, rdi
    r9 = v6276;

    // 0x1422fe67e: mov r14, qword ptr [rbp - 0x50]
    r14 = v5443;

    // 0x1422fe686: add r9, rdx
    r9 = v6290;

    // 0x1422fe69f: mov rax, qword ptr [rbp - 0x40]
    rax = v5254;

    // 0x1422fe6a3: sub rax, rdx
    rax = t16;

    // 0x1422fe6b0: add rsi, rax
    rsi = t17;

    // 0x1422fe6b3: imul rsi, r15
    rsi = v6352;

    // 0x1422fe6c4: add rdi, rsi
    rdi = t18;

    // 0x1422fe6cf: mov rax, qword ptr [rbp - 0x58]
    rax = v5293;

    // 0x1422fe6d3: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5316;

    // 0x1422fe6d7: sub rax, rdx
    rax = v6393;

    // 0x1422fe6da: imul rax, r11
    rax = v6397;

    // 0x1422fe6de: add rax, rdx
    rax = v6405;

    // 0x1422fe6fb: sub rbx, rcx
    rbx = v5501;

    // 0x1422fe70b: add rcx, qword ptr [rbp - 0x80]
    rcx = v4006;

    // 0x1422fe720: add rsi, rdx
    rsi = v6470;

    // 0x1422fe735: mov rax, qword ptr [rbp - 0x20]
    rax = v5650;

    // 0x1422fe739: imul rsi, rax
    rsi = v6501;

    // 0x1422fe747: imul rcx, rax
    rcx = v6509;

    // 0x1422fe75c: sub rcx, rax
    rcx = v6511;

    // 0x1422fe770: mov rcx, rsi
    rcx = v6505;

    // 0x1422fe77a: add rcx, rax
    rcx = v6553;

    // 0x1422fe77d: add rcx, rdx
    rcx = v6561;

    // 0x1422fe798: pop rbp
    rbp = v2057;

    // 0x14122af65: mov rbp, rsp
    rbp = v6608;

    // 0x14122af6f: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v6008;

    // 0x14122af77: mov r8, qword ptr [r12 + 0x198]
    r8 = v6482;

    // 0x14122af9a: mov r9, rax
    r9 = v6645;

    // 0x14122afc8: mov rbx, rsi
    rbx = v6693;

    // 0x14122afd9: mov rcx, rdx
    rcx = v6630;

    // 0x14122afdc: mov rax, rdx
    rax = v6630;

    // 0x14122aff1: mov r11, rcx
    r11 = v6710;

    // 0x14122b00e: mov rsi, rdx
    rsi = v6720;

    // 0x14122b011: mov r15, rdx
    r15 = v6720;

    // 0x14122b036: mov rsi, rdx
    rsi = v6830;

    // 0x14122b040: mov rsi, r15
    rsi = v6766;

    // 0x14122b047: mov r15, rsi
    r15 = v6850;

    // 0x14122b083: add r14, rax
    r14 = v6930;

    // 0x14122b086: imul r14, rbx
    r14 = v6938;

    // 0x14122b0c6: mov rsi, rdx
    rsi = v7027;

    // 0x14122b0dd: mov rdx, r10
    rdx = v6708;

    // 0x14122b0f4: sub rdx, rax
    rdx = v7091;

    // 0x14122b107: add r14, rax
    r14 = v7117;

    // 0x14122b10e: add r14, rcx
    r14 = v7125;

    // 0x14122b133: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14122b159: mov r11, rcx
    r11 = v7227;

    // 0x14122b15c: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v6312;

    // 0x14122b169: mov r8, rdx
    r8 = v7237;

    // 0x14122b16c: mov r10, rdx
    r10 = v7237;

    // 0x14122b179: mov rdi, qword ptr [r12 + 0x50]
    rdi = v5901;

    // 0x14122b17e: mov r9, rdi
    r9 = v7263;

    // 0x14122b181: and r9, rcx
    r9 = t19;

    // 0x14122b184: mov r13, rdi
    r13 = v7263;

    // 0x14122b18e: shr r13, 0x1d
    r13 = t20;

    // 0x14122b192: and r13, rcx
    r13 = t21;

    // 0x14122b19c: shr rdi, 0x3a
    rdi = t22;

    // 0x14122b1a4: mov rdx, r8
    rdx = v7256;

    // 0x14122b1af: mov rsi, rdx
    rsi = v7332;

    // 0x14122b1b6: add rsi, r8
    rsi = v7328;

    // 0x14122b1bd: mov rax, r9
    rax = v7353;

    // 0x14122b1c4: add rax, rsi
    rax = v7345;

    // 0x14122b1c7: mov rcx, qword ptr [r12 + 0x100]
    rcx = v6374;

    // 0x14122b1d3: mov r15, rax
    r15 = v7366;

    // 0x14122b1d6: lea r14, [rax + rcx]
    r14 = v7374;

    // 0x14122b1dd: add rax, rax
    rax = v7391;

    // 0x14122b1e0: mov rbx, r14
    rbx = v7389;

    // 0x14122b1e3: sub r14, rax
    r14 = v7389;

    // 0x14122b1ea: imul r11, qword ptr [rbp - 0x28]
    r11 = v7235;

    // 0x14122b204: mov r13, rcx
    r13 = v7374;

    // 0x14122b207: and r13, r11
    r13 = t23;

    // 0x14122b21a: and rbx, r11
    rbx = t24;

    // 0x14122b21d: mov r12, rcx
    r12 = v7374;

    // 0x14122b220: shr r12, 0x27
    r12 = t25;

    // 0x14122b224: mov r11, r15
    r11 = v7466;

    // 0x14122b233: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7237;

    // 0x14122b26a: mov rax, qword ptr [rbp - 0x60]
    rax = v7374;

    // 0x14122b26e: shr rax, 0x26
    rax = t26;

    // 0x14122b27b: adc r11d, r12d
    r11 = t27;

    // 0x14122b27e: add r11d, ecx
    r11 = t27;

    // 0x14122b28b: and r14, rcx
    r14 = t28;

    // 0x14122b291: sbb r11d, r15d
    r11 = t27;

    // 0x14122b294: shl r11, 0x27
    r11 = t29;

    // 0x14122b298: or r11, r14
    r11 = t30;

    // 0x14122b2a2: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7420;

    // 0x14122b2aa: sub r11, rcx
    r11 = t31;

    // 0x14122b2ad: mov rdx, rcx
    rdx = v7713;

    // 0x14122b2ba: add rcx, r11
    rcx = t32;

    // 0x14122b2cf: add rax, rcx
    rax = v7751;

    // 0x14122b2ff: mov rax, qword ptr [rbp - 0xa8]
    rax = v5751;

    // 0x14122b306: mov rax, qword ptr [rax + 8]
    rax = v5743;

    // 0x14122b30a: add rax, rcx
    rax = t33;

    // 0x14122b314: mov r13, qword ptr [rbp - 0x98]
    r13 = v6720;

    // 0x14122b330: mov r12, qword ptr [rbp - 0x50]
    r12 = v6779;

    // 0x14122b338: mov rdx, rcx
    rdx = v7870;

    // 0x14122b34d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6850;

    // 0x14122b368: or r9, rax
    r9 = v7925;

    // 0x14122b378: mov rcx, rdx
    rcx = v7948;

    // 0x14122b37b: mov r11, rdx
    r11 = v7948;

    // 0x14122b3c9: or rdi, rax
    rdi = v8064;

    // 0x14122b3cc: mov rax, r11
    rax = v7952;

    // 0x14122b403: mov rbx, r10
    rbx = v7923;

    // 0x14122b409: or rdx, rax
    rdx = v8182;

    // 0x14122b413: mov r15, r11
    r15 = v7952;

    // 0x14122b416: mov rax, r11
    rax = v7952;

    // 0x14122b43b: mov rdx, rcx
    rdx = v8260;

    // 0x14122b45d: or r10, rax
    r10 = v8311;

    // 0x14122b464: mov rax, r11
    rax = v7952;

    // 0x14122b486: mov rdx, rcx
    rdx = v8387;

    // 0x14122b4a8: or r10, rax
    r10 = v8438;

    // 0x14122b4b2: mov rax, r11
    rax = v7952;

    // 0x14122b4d7: mov rdx, rcx
    rdx = v8514;

    // 0x14122b4f9: or r11, rax
    r11 = v8565;

    // 0x14122b503: mov rax, r15
    rax = v8207;

    // 0x14122b528: mov rdx, rcx
    rdx = v8641;

    // 0x14122b54a: or r11, rax
    r11 = v8692;

    // 0x14122b55b: mov rax, r15
    rax = v8207;

    // 0x14122b576: mov rax, r12
    rax = v7868;

    // 0x14122b597: or rcx, rax
    rcx = v8808;

    // 0x14122b5af: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5751;

    // 0x14122b5b6: mov rcx, qword ptr [r14 + 0x170]
    rcx = v6409;

    // 0x14122b5c7: mov rdx, rcx
    rdx = v8867;

    // 0x14122b5ca: mov rbx, rcx
    rbx = v8867;

    // 0x14122b5cd: xor rdx, rax
    rdx = t34;

    // 0x14122b5d0: imul rdx, rax
    rdx = t35;

    // 0x14122b5d4: mov rcx, rdx
    rcx = v8882;

    // 0x14122b5d7: shr rcx, 0x3c
    rcx = t36;

    // 0x14122b5db: mov rsi, rdx
    rsi = v8882;

    // 0x14122b5de: shr rsi, 0x20
    rsi = t37;

    // 0x14122b5e2: shr rsi, cl
    rsi = t38;

    // 0x14122b5e5: xor rsi, rdx
    rsi = t39;

    // 0x14122b5f2: mov r11, rbx
    r11 = v8873;

    // 0x14122b5f5: xor r11, r8
    r11 = t40;

    // 0x14122b5f8: imul r11, r8
    r11 = t41;

    // 0x14122b5fc: mov rcx, r11
    rcx = v8929;

    // 0x14122b5ff: shr rcx, 0x3c
    rcx = t42;

    // 0x14122b603: mov rdx, r11
    rdx = v8929;

    // 0x14122b606: shr rdx, 0x20
    rdx = t43;

    // 0x14122b60a: shr rdx, cl
    rdx = t44;

    // 0x14122b60d: imul rsi, rax
    rsi = t45;

    // 0x14122b611: xor rdx, r11
    rdx = t46;

    // 0x14122b614: imul rdx, r8
    rdx = t47;

    // 0x14122b618: xor rsi, rdx
    rsi = t48;

    // 0x14122b625: mov r11, rbx
    r11 = v8873;

    // 0x14122b628: mov r15, rbx
    r15 = v8873;

    // 0x14122b62b: xor r11, r8
    r11 = t49;

    // 0x14122b62e: imul r11, r8
    r11 = t50;

    // 0x14122b632: mov rcx, r11
    rcx = v8993;

    // 0x14122b635: shr rcx, 0x3c
    rcx = t51;

    // 0x14122b639: mov rbx, r11
    rbx = v8993;

    // 0x14122b63c: shr rbx, 0x20
    rbx = t52;

    // 0x14122b640: shr rbx, cl
    rbx = t53;

    // 0x14122b64d: add rax, rsi
    rax = t54;

    // 0x14122b650: xor rbx, r11
    rbx = t55;

    // 0x14122b653: imul rbx, r8
    rbx = t56;

    // 0x14122b657: xor rbx, rdx
    rbx = t57;

    // 0x14122b664: xor rsi, rbx
    rsi = t58;

    // 0x14122b671: mov r11, r15
    r11 = v8984;

    // 0x14122b678: xor r11, r8
    r11 = t59;

    // 0x14122b67b: imul r11, r8
    r11 = t60;

    // 0x14122b67f: mov rcx, r11
    rcx = v9081;

    // 0x14122b682: shr rcx, 0x3c
    rcx = t61;

    // 0x14122b686: mov rbx, r11
    rbx = v9081;

    // 0x14122b689: shr rbx, 0x20
    rbx = t62;

    // 0x14122b68d: shr rbx, cl
    rbx = t63;

    // 0x14122b690: xor rbx, r11
    rbx = t64;

    // 0x14122b693: imul rbx, r8
    rbx = t65;

    // 0x14122b697: xor rbx, rdx
    rbx = t66;

    // 0x14122b6a4: xor rcx, rbx
    rcx = t67;

    // 0x14122b6aa: or rcx, rsi
    rcx = t68;

    // 0x14122b6ad: sete r8b
    r8 = t69;

    // 0x14122b6bb: xor r15, rbx
    r15 = t70;

    // 0x14122b6be: imul r15, rbx
    r15 = t71;

    // 0x14122b6c2: mov rcx, r15
    rcx = v9162;

    // 0x14122b6c5: shr rcx, 0x3c
    rcx = t72;

    // 0x14122b6c9: mov r12, r15
    r12 = v9162;

    // 0x14122b6cc: shr r12, 0x20
    r12 = t73;

    // 0x14122b6d0: shr r12, cl
    r12 = t74;

    // 0x14122b6d3: mov rsi, qword ptr [r14]
    rsi = v5605;

    // 0x14122b6da: mov rsi, qword ptr [r14 + 0x30]
    rsi = v5814;

    // 0x14122b6ed: mov rsi, qword ptr [r14 + 0x88]
    rsi = v2058;

    // 0x14122b6f8: mov rsi, qword ptr [r14 + 0xf8]
    rsi = v2053;

    // 0x14122b706: mov rsi, qword ptr [r14 + 0x120]
    rsi = v2057;

    // 0x14122b714: mov rsi, qword ptr [r14 + 0x150]
    rsi = v2403;

    // 0x14122b722: mov rsi, qword ptr [r14 + 0x158]
    rsi = v2059;

    // 0x14122b73a: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7137;

    // 0x14122b73e: mov r11, qword ptr [rbp - 0x20]
    r11 = v7755;

    // 0x14122b746: xor r12, r15
    r12 = t75;

    // 0x14122b749: imul r12, rbx
    r12 = t76;

    // 0x14122b74d: xor r12, rdx
    r12 = t77;

    // 0x14122b75d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7964;

    // 0x14122b76c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8088;

    // 0x14122b779: sete cl
    rcx = t78;

    // 0x14122b77c: and ecx, r8d
    rcx = t79;

    // 0x14122b77f: mov r11, rcx
    r11 = v9364;

    // 0x14122b790: mov rdx, rsi
    rdx = v9357;

    // 0x14122b793: xor rdx, r8
    rdx = v9384;

    // 0x14122b79a: mov rcx, rdx
    rcx = v9395;

    // 0x14122b7a1: mov rdi, rdx
    rdi = v9395;

    // 0x14122b7b8: mov rbx, rsi
    rbx = v9357;

    // 0x14122b7bb: xor rbx, r9
    rbx = v9431;

    // 0x14122b7c2: mov rcx, rbx
    rcx = v9442;

    // 0x14122b7c9: mov rdx, rbx
    rdx = v9442;

    // 0x14122b7eb: mov r9, rsi
    r9 = v9357;

    // 0x14122b7ee: mov r14, rsi
    r14 = v9357;

    // 0x14122b7f1: xor r9, r8
    r9 = v9493;

    // 0x14122b7f8: mov rcx, r9
    rcx = v9506;

    // 0x14122b7ff: mov rbx, r9
    rbx = v9506;

    // 0x14122b816: mov rdi, rcx
    rdi = v9537;

    // 0x14122b83e: imul rax, r11
    rax = t80;

    // 0x14122b842: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6632;

    // 0x14122b848: mov r11, qword ptr [rbp - 0x28]
    r11 = v6693;

    // 0x14122b85d: sub r9, rax
    r9 = t81;

    // 0x14122b860: imul r9, rcx
    r9 = v9625;

    // 0x14122b864: mov rcx, rdi
    rcx = v9544;

    // 0x14122b877: mov r8, r14
    r8 = v9497;

    // 0x14122b87a: mov r15, r14
    r15 = v9497;

    // 0x14122b884: xor r8, rdi
    r8 = v9648;

    // 0x14122b88b: mov rcx, r8
    rcx = v9672;

    // 0x14122b892: mov r14, r8
    r14 = v9672;

    // 0x14122b8a3: mov rcx, r11
    rcx = v9603;

    // 0x14122b8cd: mov rbx, rdi
    rbx = v9754;

    // 0x14122b8de: mov r8, r15
    r8 = v9652;

    // 0x14122b8e1: xor r8, rdi
    r8 = v9774;

    // 0x14122b8e8: mov rcx, r8
    rcx = v9785;

    // 0x14122b8ef: mov r11, r8
    r11 = v9785;

    // 0x14122b907: add r9, rax
    r9 = t82;

    // 0x14122b90a: mov rax, r11
    rax = v9825;

    // 0x14122b90d: sub rax, r9
    rax = t83;

    // 0x14122b91a: add r13, rax
    r13 = t84;

    // 0x14122b92b: mov r11, qword ptr [rbp - 0x10]
    r11 = v9204;

    // 0x14122b92f: mov r8, r11
    r8 = v9877;

    // 0x14122b932: xor r8, rax
    r8 = t85;

    // 0x14122b935: imul r8, rax
    r8 = t86;

    // 0x14122b939: mov rcx, r8
    rcx = v9888;

    // 0x14122b93c: shr rcx, 0x3c
    rcx = t87;

    // 0x14122b940: mov rdi, r8
    rdi = v9888;

    // 0x14122b943: shr rdi, 0x20
    rdi = t88;

    // 0x14122b947: shr rdi, cl
    rdi = t89;

    // 0x14122b94a: add r13, r9
    r13 = v9843;

    // 0x14122b94d: xor rdi, r8
    rdi = t90;

    // 0x14122b950: imul rdi, rax
    rdi = t91;

    // 0x14122b95e: mov r8, r11
    r8 = v9877;

    // 0x14122b961: xor r8, rax
    r8 = t92;

    // 0x14122b964: imul r8, rax
    r8 = t93;

    // 0x14122b968: mov rcx, r8
    rcx = v9947;

    // 0x14122b96b: shr rcx, 0x3c
    rcx = t94;

    // 0x14122b96f: mov r9, r8
    r9 = v9947;

    // 0x14122b972: shr r9, 0x20
    r9 = t95;

    // 0x14122b976: shr r9, cl
    r9 = t96;

    // 0x14122b979: xor r9, r8
    r9 = t97;

    // 0x14122b97c: imul r9, rax
    r9 = t98;

    // 0x14122b980: xor r9, rdi
    r9 = t99;

    // 0x14122b98d: xor rax, r9
    rax = t100;

    // 0x14122b99a: mov rbx, r11
    rbx = v9877;

    // 0x14122b99d: xor rbx, r9
    rbx = t101;

    // 0x14122b9a0: imul rbx, r9
    rbx = t102;

    // 0x14122b9a4: mov rcx, rbx
    rcx = v10014;

    // 0x14122b9a7: shr rcx, 0x3c
    rcx = t103;

    // 0x14122b9ab: mov r8, rbx
    r8 = v10014;

    // 0x14122b9ae: shr r8, 0x20
    r8 = t104;

    // 0x14122b9b2: shr r8, cl
    r8 = t105;

    // 0x14122b9b5: xor r8, rbx
    r8 = t106;

    // 0x14122b9b8: imul r8, r9
    r8 = t107;

    // 0x14122b9bc: xor r8, rdi
    r8 = t108;

    // 0x14122b9c9: mov rbx, r11
    rbx = v9877;

    // 0x14122b9cc: xor rbx, r9
    rbx = t109;

    // 0x14122b9cf: imul rbx, r9
    rbx = t110;

    // 0x14122b9d3: mov rcx, rbx
    rcx = v10072;

    // 0x14122b9d6: shr rcx, 0x3c
    rcx = t111;

    // 0x14122b9da: mov r14, rbx
    r14 = v10072;

    // 0x14122b9dd: shr r14, 0x20
    r14 = t112;

    // 0x14122b9e1: shr r14, cl
    r14 = t113;

    // 0x14122b9ee: xor rcx, r8
    rcx = t114;

    // 0x14122b9f1: or rcx, rax
    rcx = t115;

    // 0x14122b9f4: xor r14, rbx
    r14 = t116;

    // 0x14122b9f7: imul r14, r9
    r14 = t117;

    // 0x14122b9fb: xor r14, rdi
    r14 = t118;

    // 0x14122ba08: xor rax, r14
    rax = t119;

    // 0x14122ba0d: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6967;

    // 0x14122ba1e: sub r14, r13
    r14 = t120;

    // 0x14122ba2f: or rax, rcx
    rax = t121;

    // 0x14122ba32: sete r10b
    r10 = t122;

    // 0x14122ba40: mov r9, r11
    r9 = v9877;

    // 0x14122ba43: xor r9, rax
    r9 = t123;

    // 0x14122ba46: imul r9, rax
    r9 = t124;

    // 0x14122ba4a: mov rcx, r9
    rcx = v10209;

    // 0x14122ba4d: shr rcx, 0x3c
    rcx = t125;

    // 0x14122ba51: mov r8, r9
    r8 = v10209;

    // 0x14122ba54: shr r8, 0x20
    r8 = t126;

    // 0x14122ba58: shr r8, cl
    r8 = t127;

    // 0x14122ba62: xor r8, r9
    r8 = t128;

    // 0x14122ba65: imul r8, rax
    r8 = t129;

    // 0x14122ba69: xor r8, rdi
    r8 = t130;

    // 0x14122ba73: mov rax, r8
    rax = v10267;

    // 0x14122ba76: sub rax, r13
    rax = t131;

    // 0x14122ba79: sub rax, r14
    rax = v10287;

    // 0x14122ba86: mov rdi, qword ptr [rbp - 0x50]
    rdi = v9230;

    // 0x14122ba8a: mov r15, rdi
    r15 = v10305;

    // 0x14122ba8d: xor r15, rbx
    r15 = t132;

    // 0x14122ba90: imul r15, rbx
    r15 = t133;

    // 0x14122ba94: mov rcx, r15
    rcx = v10316;

    // 0x14122ba97: shr rcx, 0x3c
    rcx = t134;

    // 0x14122ba9b: mov r9, r15
    r9 = v10316;

    // 0x14122ba9e: shr r9, 0x20
    r9 = t135;

    // 0x14122baa2: shr r9, cl
    r9 = t136;

    // 0x14122baaf: add rdx, rax
    rdx = t137;

    // 0x14122bab2: xor r9, r15
    r9 = t138;

    // 0x14122bab5: imul r9, rbx
    r9 = t139;

    // 0x14122bac3: mov rbx, rdi
    rbx = v10305;

    // 0x14122bac6: xor rbx, rax
    rbx = t140;

    // 0x14122bac9: imul rbx, rax
    rbx = t141;

    // 0x14122bacd: mov rcx, rbx
    rcx = v10377;

    // 0x14122bad0: shr rcx, 0x3c
    rcx = t142;

    // 0x14122bad4: mov r15, rbx
    r15 = v10377;

    // 0x14122bad7: shr r15, 0x20
    r15 = t143;

    // 0x14122badb: shr r15, cl
    r15 = t144;

    // 0x14122bade: xor r15, rbx
    r15 = t145;

    // 0x14122bae1: imul r15, rax
    r15 = t146;

    // 0x14122bae5: xor r15, r9
    r15 = t147;

    // 0x14122baf2: xor rax, r15
    rax = t148;

    // 0x14122baff: mov r12, rdi
    r12 = v10305;

    // 0x14122bb02: xor r12, r15
    r12 = t149;

    // 0x14122bb05: imul r12, r15
    r12 = t150;

    // 0x14122bb09: mov rcx, r12
    rcx = v10444;

    // 0x14122bb0c: shr rcx, 0x3c
    rcx = t151;

    // 0x14122bb10: mov rbx, r12
    rbx = v10444;

    // 0x14122bb13: shr rbx, 0x20
    rbx = t152;

    // 0x14122bb17: shr rbx, cl
    rbx = t153;

    // 0x14122bb1a: xor rbx, r12
    rbx = t154;

    // 0x14122bb1d: imul rbx, r15
    rbx = t155;

    // 0x14122bb21: xor rbx, r9
    rbx = t156;

    // 0x14122bb2e: mov r11, rdi
    r11 = v10305;

    // 0x14122bb31: xor r11, r15
    r11 = t157;

    // 0x14122bb34: imul r11, r15
    r11 = t158;

    // 0x14122bb38: mov rcx, r11
    rcx = v10502;

    // 0x14122bb3b: shr rcx, 0x3c
    rcx = t159;

    // 0x14122bb3f: mov r12, r11
    r12 = v10502;

    // 0x14122bb42: shr r12, 0x20
    r12 = t160;

    // 0x14122bb46: shr r12, cl
    r12 = t161;

    // 0x14122bb53: xor rcx, rbx
    rcx = t162;

    // 0x14122bb56: or rcx, rax
    rcx = t163;

    // 0x14122bb59: xor r12, r11
    r12 = t164;

    // 0x14122bb5c: imul r12, r15
    r12 = t165;

    // 0x14122bb60: xor r12, r9
    r12 = t166;

    // 0x14122bb6d: xor r11, r12
    r11 = t167;

    // 0x14122bb74: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7027;

    // 0x14122bb81: add rax, r13
    rax = v9917;

    // 0x14122bb8e: sub r12, rax
    r12 = t168;

    // 0x14122bba0: or r11, rcx
    r11 = t169;

    // 0x14122bba3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8189;

    // 0x14122bbaa: mov r11, qword ptr [rbp - 0x88]
    r11 = v8219;

    // 0x14122bbbc: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8318;

    // 0x14122bbc0: mov r11, qword ptr [rbp - 0x78]
    r11 = v8346;

    // 0x14122bbcc: mov rcx, qword ptr [rbp - 0x100]
    rcx = v8473;

    // 0x14122bbd3: mov r8, qword ptr [rbp - 0xc0]
    r8 = v8445;

    // 0x14122bbe7: sete cl
    rcx = t170;

    // 0x14122bbec: mov rsi, rcx
    rsi = v10688;

    // 0x14122bbf9: mov r10, rdi
    r10 = v10305;

    // 0x14122bbfc: xor r10, r11
    r10 = t171;

    // 0x14122bbff: imul r10, r11
    r10 = t172;

    // 0x14122bc03: mov rcx, r10
    rcx = v10708;

    // 0x14122bc06: shr rcx, 0x3c
    rcx = t173;

    // 0x14122bc0a: mov r8, r10
    r8 = v10708;

    // 0x14122bc0d: shr r8, 0x20
    r8 = t174;

    // 0x14122bc11: shr r8, cl
    r8 = t175;

    // 0x14122bc14: xor r8, r10
    r8 = t176;

    // 0x14122bc17: imul r8, r11
    r8 = t177;

    // 0x14122bc1b: xor r8, r9
    r8 = t178;

    // 0x14122bc1e: mov rcx, r8
    rcx = v10748;

    // 0x14122bc21: sub rcx, r13
    rcx = t179;

    // 0x14122bc24: sub rcx, r14
    rcx = v10757;

    // 0x14122bc27: sub rcx, rdx
    rcx = v10765;

    // 0x14122bc2a: sub rcx, r12
    rcx = v10773;

    // 0x14122bc37: add rdx, rcx
    rdx = t180;

    // 0x14122bc3a: add rax, qword ptr [rbp - 0x38]
    rax = t181;

    // 0x14122bc3e: add rax, r12
    rax = v10799;

    // 0x14122bc4b: add rbx, rax
    rbx = t182;

    // 0x14122bc4e: mov r14, rsi
    r14 = v10695;

    // 0x14122bc5c: add rbx, rdx
    rbx = v10817;

    // 0x14122bc63: mov r11, qword ptr [rbp - 0x18]
    r11 = v10165;

    // 0x14122bc67: mov rsi, r11
    rsi = v10861;

    // 0x14122bc6a: or rsi, qword ptr [rbp - 0x58]
    rsi = v9605;

    // 0x14122bc6e: mov rcx, rsi
    rcx = v10865;

    // 0x14122bc71: mov r10, qword ptr [rbp - 0x20]
    r10 = v9364;

    // 0x14122bc75: or rcx, r10
    rcx = t183;

    // 0x14122bc78: mov r12, qword ptr [rbp - 0x40]
    r12 = v10238;

    // 0x14122bc7c: or rcx, r12
    rcx = v10876;

    // 0x14122bc7f: mov r9, qword ptr [rbp - 0x28]
    r9 = v9754;

    // 0x14122bc83: or rcx, r9
    rcx = v10885;

    // 0x14122bc86: imul rcx, qword ptr [rbp - 0x158]
    rcx = t184;

    // 0x14122bc8e: mov rdx, qword ptr [rbp - 0x160]
    rdx = v7796;

    // 0x14122bc95: add rdx, rdi
    rdx = t185;

    // 0x14122bc98: sub rdx, rcx
    rdx = t186;

    // 0x14122bc9b: mov rdi, rdx
    rdi = v10915;

    // 0x14122bc9e: add rcx, qword ptr [rbp - 0xa0]
    rcx = t187;

    // 0x14122bcaf: add rdx, rcx
    rdx = t188;

    // 0x14122bcb2: or r14, r15
    r14 = v10609;

    // 0x14122bcb9: add rdx, rdi
    rdx = v10935;

    // 0x14122bcbc: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7374;

    // 0x14122bcc0: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9204;

    // 0x14122bcc4: sub rdi, rcx
    rdi = t189;

    // 0x14122bcc7: or rsi, r12
    rsi = v10865;

    // 0x14122bcca: or rsi, r14
    rsi = v10974;

    // 0x14122bccd: or rsi, r10
    rsi = t190;

    // 0x14122bcd0: or rsi, r9
    rsi = v10988;

    // 0x14122bcd3: imul rdi, rsi
    rdi = t191;

    // 0x14122bcd7: add rdi, rcx
    rdi = t192;

    // 0x14122bcda: mov r15, rdi
    r15 = v11006;

    // 0x14122bcdd: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v9730;

    // 0x14122bceb: mov rax, qword ptr [rbp - 0x48]
    rax = v6632;

    // 0x14122bcf5: mov rax, qword ptr [rbp - 0xf0]
    rax = v9217;

    // 0x14122bcfc: mov r13, qword ptr [rbp - 0x78]
    r13 = v10671;

    // 0x14122bd00: sub rax, r13
    rax = v11031;

    // 0x14122bd03: or r11, r12
    r11 = v10883;

    // 0x14122bd0d: mov rdi, r14
    rdi = v10943;

    // 0x14122bd10: or rdi, r11
    rdi = v11043;

    // 0x14122bd21: mov rcx, qword ptr [rbp - 0x130]
    rcx = v8572;

    // 0x14122bd28: mov r9, qword ptr [rbp - 0x128]
    r9 = v8600;

    // 0x14122bd37: mov rcx, qword ptr [rbp - 0x120]
    rcx = v8699;

    // 0x14122bd3e: mov r9, qword ptr [rbp - 0x118]
    r9 = v8729;

    // 0x14122bd49: mov r9, qword ptr [rbp - 0x110]
    r9 = v8824;

    // 0x14122bd50: mov r12, qword ptr [rbp - 0x108]
    r12 = v8850;

    // 0x14122bd5f: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5751;

    // 0x14122bd71: setne dl
    rdx = t193;

    // 0x14122bd74: or dl, r11b
    rdx = t193;

    // 0x14122bd77: and dl, r10b
    rdx = t194;

    // 0x14122bd7d: or rdx, rdi
    rdx = v11063;

    // 0x14122bd84: add rax, r13
    rax = v11033;

    // 0x14122bd8b: mov r10, qword ptr [rbp - 0xb0]
    r10 = v7263;

    // 0x14122bd92: mov rax, qword ptr [rbp - 0x30]
    rax = v8984;

    // 0x14122bd96: sub rax, r10
    rax = t195;

    // 0x14122bd99: imul rax, rsi
    rax = t196;

    // 0x14122bd9d: add rax, r10
    rax = t197;

    // 0x14122bda4: mov rax, r10
    rax = v11209;

    // 0x14122bda7: sub rax, rcx
    rax = v11244;

    // 0x14122bdae: add rax, rcx
    rax = v11107;

    // 0x14122bdb5: mov rax, qword ptr [rbp - 0x50]
    rax = v9230;

    // 0x14122bdb9: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10654;

    // 0x14122bdbd: sub rax, rcx
    rax = v11277;

    // 0x14122bdc4: add rax, rcx
    rax = v11279;

    // 0x14122bdce: mov r11, qword ptr [rbp - 0x58]
    r11 = v9605;

    // 0x14122bdd2: or r11, qword ptr [rbp - 0x28]
    r11 = v11312;

    // 0x14122bdd6: mov rcx, qword ptr [rbp - 0x178]
    rcx = v6710;

    // 0x14122bddd: imul rcx, r11
    rcx = v11321;

    // 0x14122bdef: mov r10, rcx
    r10 = v11323;

    // 0x14122be12: add rcx, rax
    rcx = v11335;

    // 0x14122be26: mov r12, qword ptr [rbp - 0xb8]
    r12 = v7237;

    // 0x14122be3b: mov r13, qword ptr [rbp - 0x20]
    r13 = v9364;

    // 0x14122be3f: imul rcx, r13
    rcx = t198;

    // 0x14122be4d: add rbx, rcx
    rbx = t199;

    // 0x14122be50: imul rbx, r11
    rbx = v11398;

    // 0x14122be54: mov r10, r11
    r10 = v11314;

    // 0x14122be69: add r11, rdi
    r11 = v11384;

    // 0x14122be90: add r12, qword ptr [rbp - 0x168]
    r12 = v7693;

    // 0x14122be97: add r15, rdi
    r15 = v11432;

    // 0x14122be9a: add r12, rdi
    r12 = v11448;

    // 0x14122be9d: mov rax, qword ptr [rbp - 0xa0]
    rax = v11043;

    // 0x14122bea8: add r11, r15
    r11 = v11474;

    // 0x14122beab: sub r12, r15
    r12 = v11464;

    // 0x14122beb2: add r12, r11
    r12 = v11478;

    // 0x14122beb5: mov rdi, r9
    rdi = v11126;

    // 0x14122bebf: mov r9, qword ptr [rbp - 0x140]
    r9 = v9243;

    // 0x14122bec6: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11090;

    // 0x14122beca: sub r9, rsi
    r9 = v11519;

    // 0x14122bed1: add r9, rsi
    r9 = v11521;

    // 0x14122bedb: mov r9, qword ptr [rbp - 0x148]
    r9 = v9256;

    // 0x14122bee2: mov r10, qword ptr [rbp - 0xf8]
    r10 = v9497;

    // 0x14122bee9: sub r9, r10
    r9 = v11554;

    // 0x14122bef0: add r9, r10
    r9 = v11556;

    // 0x14122befa: mov r9, qword ptr [rbp - 0x150]
    r9 = v9269;

    // 0x14122bf01: mov r10, qword ptr [rbp - 0x138]
    r10 = v9342;

    // 0x14122bf08: sub r9, r10
    r9 = v11589;

    // 0x14122bf0f: add r9, r10
    r9 = v11591;

    // 0x14122bf19: mov r9, qword ptr [rbp - 0x98]
    r9 = v9282;

    // 0x14122bf20: mov rsi, qword ptr [rbp - 0x90]
    rsi = v10637;

    // 0x14122bf27: sub r9, rsi
    r9 = v11624;

    // 0x14122bf2e: add r9, rsi
    r9 = v11626;

    // 0x14122bf38: mov rdx, qword ptr [rbp - 0x30]
    rdx = v11225;

    // 0x14122bf43: mov r12, rdi
    r12 = v11506;

    // 0x14122bf50: mov r9, qword ptr [rbp - 0x48]
    r9 = v6632;

    // 0x14122bf57: mov rsi, qword ptr [rbp - 0x60]
    rsi = v11113;

    // 0x14122bf5b: sub rdx, rsi
    rdx = v11678;

    // 0x14122bf6f: mov r11, qword ptr [rbp - 0x38]
    r11 = v9191;

    // 0x14122bf73: add r8, r11
    r8 = t200;

    // 0x14122bf76: sub r8, rsi
    r8 = v11711;

    // 0x14122bf7d: sub r8, rdi
    r8 = v11719;

    // 0x14122bf8a: add rdi, r8
    rdi = t201;

    // 0x14122bf8d: mov r14, qword ptr [rbp - 0x88]
    r14 = v10695;

    // 0x14122bf98: add rdi, rdx
    rdi = v11727;

    // 0x14122bfb0: mov r10, qword ptr [rbp - 0x188]
    r10 = v7185;

    // 0x14122bfb7: mov rdi, r11
    rdi = v11709;

    // 0x14122bfdf: add rdi, qword ptr [rbp - 0xe8]
    rdi = t202;

    // 0x14122bfe6: sub rdi, r9
    rdi = v11825;

    // 0x14122bff3: add r8, rdi
    r8 = t203;

    // 0x14122bffb: add r9, rdx
    r9 = v11774;

    // 0x14122c00b: add rdx, r8
    rdx = v11865;

    // 0x14122c029: add rsi, rdx
    rsi = v11795;

    // 0x14122c03e: imul rdx, r13
    rdx = t204;

    // 0x14122c042: sub rcx, rbx
    rcx = t205;

    // 0x14122c04f: add rsi, rcx
    rsi = t206;

    // 0x14122c056: sub rcx, rsi
    rcx = v11931;

    // 0x14122c063: add rdi, rcx
    rdi = t207;

    // 0x14122c06e: sub rcx, rdi
    rcx = v11953;

    // 0x14122c07b: add r8, rcx
    r8 = t208;

    // 0x14122c082: add rdx, r10
    rdx = t209;

    // 0x14122c085: add rdx, rbx
    rdx = t210;

    // 0x14122c088: add rdx, rsi
    rdx = v12005;

    // 0x14122c08b: add rdx, rdi
    rdx = v12013;

    // 0x14122c08e: add rdx, r8
    rdx = v12021;

    // 0x14122c09b: add rax, rdx
    rax = t211;

    // 0x14122c09e: add rax, qword ptr [rbp - 0x68]
    rax = t212;

    // 0x14122c0a9: pop rbp
    rbp = v6603;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v11873;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v11906;

    // 0x14038d65a: mov rsp, r12
    rsp = v11672;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t213;
    zmm0 = t214;
    zmm0 = t215;
    zmm0 = t216;
    zmm0 = t217;

    // 0x14038d691: mov r12, rsp
    r12 = v12870;

    // 0x1421f69d3: mov rax, qword ptr [r12]
    rax = v10842;

    // 0x1421f69e1: add rcx, rax
    rcx = t218;

    // 0x1421f69f2: add rdx, rax
    rdx = t219;

    // 0x1421f69fd: add rcx, qword ptr [r12 + 0xc0]
    rcx = t220;

    // 0x1421f6a0f: add rax, rcx
    rax = t221;

    // 0x141755694: mov rbp, rsp
    rbp = v12962;

    // 0x1417556b2: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v12923;

    // 0x1417556c4: xor r13, rbx
    r13 = t222;

    // 0x1417556e8: mov rsi, rax
    rsi = v13022;

    // 0x1417556eb: mov r9, rax
    r9 = v13022;

    // 0x1417556ee: xor rsi, rdx
    rsi = v13024;

    // 0x1417556f5: mov rcx, rsi
    rcx = v13037;

    // 0x1417556fc: mov rax, rsi
    rax = v13037;

    // 0x141755706: sub rdi, r13
    rdi = t223;

    // 0x14175571a: mov rsi, r9
    rsi = v13028;

    // 0x14175571d: mov r15, r9
    r15 = v13028;

    // 0x141755720: xor rsi, rdx
    rsi = v13085;

    // 0x141755727: mov rcx, rsi
    rcx = v13098;

    // 0x14175572e: mov r9, rsi
    r9 = v13098;

    // 0x141755742: mov r14, r9
    r14 = v13134;

    // 0x14175575c: mov rdx, r15
    rdx = v13089;

    // 0x141755763: xor rdx, rax
    rdx = v13156;

    // 0x14175576a: mov rcx, rdx
    rcx = v13178;

    // 0x141755771: mov r9, rdx
    r9 = v13178;

    // 0x141755798: or rax, rsi
    rax = v13149;

    // 0x1417557a8: mov rsi, r15
    rsi = v13089;

    // 0x1417557ab: xor rsi, rax
    rsi = v13261;

    // 0x1417557b2: mov rcx, rsi
    rcx = v13272;

    // 0x1417557b9: mov r9, rsi
    r9 = v13272;

    // 0x1417557da: lea rax, [rdi + r8]
    rax = t224;

    // 0x1417557e8: imul rax, rcx
    rax = v13329;

    // 0x1417557ec: mov r15, rcx
    r15 = v13335;

    // 0x1417557fe: setb dl
    rdx = t225;

    // 0x141755817: seta dl
    rdx = t226;

    // 0x14175581a: mov rsi, rdx
    rsi = v13395;

    // 0x14175582d: seta r9b
    r9 = t227;

    // 0x141755844: setb dl
    rdx = t228;

    // 0x141755855: mov rcx, r11
    rcx = v13459;

    // 0x14175585b: add rdi, rcx
    rdi = t229;

    // 0x14175585e: sub rdi, rax
    rdi = t230;

    // 0x141755861: add r13, r10
    r13 = t231;

    // 0x14175586b: add r13, rax
    r13 = t232;

    // 0x14175586e: mov rax, rdx
    rax = v13446;

    // 0x141755871: or rax, rsi
    rax = t233;

    // 0x141755874: mov r14, rsi
    r14 = v13397;

    // 0x14175587b: imul rdi, rax
    rdi = t234;

    // 0x14175587f: add r13, rdi
    r13 = t235;

    // 0x141755890: xor rsi, rbx
    rsi = t236;

    // 0x14175589d: sub rdx, rsi
    rdx = t237;

    // 0x1417558a0: add r8, rdx
    r8 = t238;

    // 0x1417558a3: add rdx, rcx
    rdx = t239;

    // 0x1417558aa: imul r8, r15
    r8 = v13578;

    // 0x1417558ae: sub rdx, r8
    rdx = t240;

    // 0x1417558b1: imul rdx, rax
    rdx = t241;

    // 0x1417558b5: add rsi, r10
    rsi = t242;

    // 0x1417558b8: add rsi, r8
    rsi = t243;

    // 0x1417558bb: add rsi, rdx
    rsi = t244;

    // 0x1417558cc: xor rdx, rbx
    rdx = t245;

    // 0x1417558db: lea rcx, [rdx + rax]
    rcx = t246;

    // 0x1417558df: neg rcx
    rcx = t247;

    // 0x1417558e2: add rcx, rbp
    rcx = t248;

    // 0x1417558e5: add rcx, -0x120
    rcx = t249;

    // 0x1417558f6: add rsi, rcx
    rsi = t250;

    // 0x1417558fc: add rdx, rax
    rdx = t251;

    // 0x141755909: add rcx, rdx
    rcx = t252;

    // 0x14175590c: imul rsi, r15
    rsi = v13706;

    // 0x141755910: add rcx, rsi
    rcx = t253;

    // 0x141755913: imul rcx, r9
    rcx = t254;

    // 0x141755921: xor rdx, rbx
    rdx = t255;

    // 0x141755924: add rdx, rax
    rdx = t256;

    // 0x141755927: sub rdx, rcx
    rdx = t257;

    // 0x141755934: add rsi, rdx
    rsi = t258;

    // 0x141755937: add r11, rcx
    r11 = t259;

    // 0x14175593a: imul rsi, r14
    rsi = t260;

    // 0x14175593e: add r11, rsi
    r11 = t261;

    // 0x141755957: seta dil
    rdi = t262;

    // 0x141755969: xor rdx, rbx
    rdx = t263;

    // 0x14175596c: add rdx, rax
    rdx = t264;

    // 0x14175596f: sub rdx, rcx
    rdx = t265;

    // 0x141755972: sub rdx, rsi
    rdx = t266;

    // 0x14175597f: add rax, rdx
    rax = t267;

    // 0x14175598b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v12986;

    // 0x14175598f: mov r8, rdx
    r8 = v13908;

    // 0x14175599d: mov rdi, r15
    rdi = v13919;

    // 0x1417559a7: mov r11, rdx
    r11 = v13908;

    // 0x1417559b8: mov rcx, rdx
    rcx = v13908;

    // 0x1417559c2: mov r13, rdi
    r13 = v13934;

    // 0x1417559cd: mov rsi, r13
    rsi = v13990;

    // 0x1417559d4: add rsi, rdi
    rsi = v13986;

    // 0x1417559d7: mov r10, r15
    r10 = v13964;

    // 0x1417559de: mov r9, r12
    r9 = v12879;

    // 0x1417559e8: mov r12, r10
    r12 = v14013;

    // 0x1417559ef: add r12, rsi
    r12 = v14003;

    // 0x141755a09: mov rax, r12
    rax = v14039;

    // 0x141755a13: add r12, r12
    r12 = v14069;

    // 0x141755a16: mov r14, rdx
    r14 = v14067;

    // 0x141755a19: sub rdx, r12
    rdx = v14067;

    // 0x141755a20: mov r11, qword ptr [rbp - 8]
    r11 = v13919;

    // 0x141755a30: mov r8, qword ptr [rbp - 0x30]
    r8 = v13887;

    // 0x141755a34: imul r8, qword ptr [rbp - 0x10]
    r8 = t268;

    // 0x141755a47: xor r12, qword ptr [rbp - 0x80]
    r12 = t269;

    // 0x141755a5f: mov r11, r9
    r11 = v14063;

    // 0x141755a66: mov r8, rbx
    r8 = v14056;

    // 0x141755ac5: or r8, rdx
    r8 = v14342;

    // 0x141755acf: mov rax, qword ptr [rbp - 0xb8]
    rax = v12984;

    // 0x141755ad6: add rax, r12
    rax = t270;

    // 0x141755ad9: sub r8, rax
    r8 = t271;

    // 0x141755ae6: add rdx, r8
    rdx = t272;

    // 0x141755af3: mov r15, qword ptr [rbp - 0x80]
    r15 = v12999;

    // 0x141755af7: xor rcx, r15
    rcx = t273;

    // 0x141755afa: sub rcx, r12
    rcx = t274;

    // 0x141755afd: imul rdx, qword ptr [rbp - 0x18]
    rdx = t275;

    // 0x141755b02: sub rcx, rdx
    rcx = t276;

    // 0x141755b0f: add rsi, rcx
    rsi = t277;

    // 0x141755b12: add rdx, rax
    rdx = t278;

    // 0x141755b1f: add rax, rdx
    rax = t279;

    // 0x141755b22: imul rsi, qword ptr [rbp - 0x10]
    rsi = t280;

    // 0x141755b27: add rax, rsi
    rax = t281;

    // 0x141755b31: mov r12, qword ptr [rbp - 0xa8]
    r12 = v12879;

    // 0x141755b4a: mov rsi, rax
    rsi = v14502;

    // 0x141755b4d: mov r11, rax
    r11 = v14502;

    // 0x141755b50: xor rsi, rdx
    rsi = v14504;

    // 0x141755b57: mov rcx, rsi
    rcx = v14517;

    // 0x141755b5e: mov rax, rsi
    rax = v14517;

    // 0x141755b72: mov r9, r11
    r9 = v14508;

    // 0x141755b75: xor r9, rdi
    r9 = v14546;

    // 0x141755b7c: mov rcx, r9
    rcx = v14557;

    // 0x141755b83: mov r8, r9
    r8 = v14557;

    // 0x141755bb5: mov rdx, r11
    rdx = v14508;

    // 0x141755bb8: xor rdx, rax
    rdx = v14625;

    // 0x141755bbf: mov rcx, rdx
    rcx = v14636;

    // 0x141755bc6: mov rsi, rdx
    rsi = v14636;

    // 0x141755bf1: mov rsi, r11
    rsi = v14508;

    // 0x141755bfb: xor rsi, rax
    rsi = v14692;

    // 0x141755c02: mov rcx, rsi
    rcx = v14714;

    // 0x141755c09: mov rdi, rsi
    rdi = v14714;

    // 0x141755c3c: mov rsi, r11
    rsi = v14508;

    // 0x141755c3f: xor rsi, rdx
    rsi = v14786;

    // 0x141755c46: mov rcx, rsi
    rcx = v14797;

    // 0x141755c4d: mov rdi, rsi
    rdi = v14797;

    // 0x141755c54: shr rdi, cl
    rdi = v14812;

    // 0x141755c70: mov rdx, qword ptr [r12]
    rdx = v12902;

    // 0x141755c78: mov r13, qword ptr [r12 + 8]
    r13 = v10954;

    // 0x141755c7d: mov rdx, qword ptr [r12 + 0x30]
    rdx = v11014;

    // 0x141755c9a: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v6161;

    // 0x141755ca9: mov rdx, qword ptr [r12 + 0x100]
    rdx = v6374;

    // 0x141755cd3: mov rdx, qword ptr [r12 + 0x170]
    rdx = v11659;

    // 0x141755cec: mov rdx, qword ptr [rbp - 0x20]
    rdx = v13540;

    // 0x141755cf0: mov rcx, qword ptr [rcx + rdx]
    rcx = v5751;

    // 0x141755d05: mov rdx, qword ptr [rbp - 0x78]
    rdx = v13637;

    // 0x141755d09: mov rcx, qword ptr [rcx + rdx]
    rcx = v5751;

    // 0x141755d20: mov rsi, rcx
    rsi = v14990;

    // 0x141755d23: mov rdi, rcx
    rdi = v14990;

    // 0x141755d2d: mov rcx, rsi
    rcx = v15018;

    // 0x141755d34: mov rdx, rsi
    rdx = v15018;

    // 0x141755d4b: mov r9, rdi
    r9 = v15009;

    // 0x141755d4e: mov r10, rdi
    r10 = v15009;

    // 0x141755d58: mov rcx, r9
    rcx = v15067;

    // 0x141755d5f: mov rdi, r9
    rdi = v15067;

    // 0x141755d97: mov rsi, r10
    rsi = v15058;

    // 0x141755da5: mov rcx, rsi
    rcx = v15169;

    // 0x141755dac: mov r9, rsi
    r9 = v15169;

    // 0x141755dcd: mov r8, rcx
    r8 = v15218;

    // 0x141755dde: mov rsi, r10
    rsi = v15058;

    // 0x141755de8: mov rcx, rsi
    rcx = v15249;

    // 0x141755def: mov r9, rsi
    r9 = v15249;

    // 0x141755e1f: mov r10, qword ptr [rbp - 0x70]
    r10 = v13416;

    // 0x141755e23: and ecx, r10d
    rcx = t282;

    // 0x141755e26: mov rdi, rcx
    rdi = v15342;

    // 0x141755e3a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v13089;

    // 0x141755e3e: xor rsi, rax
    rsi = v15362;

    // 0x141755e45: mov rcx, rsi
    rcx = v15373;

    // 0x141755e4c: mov rdx, rsi
    rdx = v15373;

    // 0x141755e4f: mov r9, rsi
    r9 = v15373;

    // 0x141755e59: mov rsi, qword ptr [rbp - 0x50]
    rsi = v13346;

    // 0x141755e5d: and esi, r10d
    rsi = t283;

    // 0x141755e7d: sub rcx, rbx
    rcx = v15454;

    // 0x141755e80: imul rcx, rdi
    rcx = t284;

    // 0x141755e84: add rcx, rbx
    rcx = v15464;

    // 0x141755e87: sub rdx, rcx
    rdx = t285;

    // 0x141755e94: add r14, rdx
    r14 = t286;

    // 0x141755e97: imul r14, rsi
    r14 = t287;

    // 0x141755e9b: add r14, rcx
    r14 = t288;

    // 0x141755ea8: mov rdi, r11
    rdi = v14889;

    // 0x141755eab: xor rdi, rsi
    rdi = v15506;

    // 0x141755eb2: mov rcx, rdi
    rcx = v15517;

    // 0x141755eb9: mov rdx, rdi
    rdx = v15517;

    // 0x141755ed0: mov r10, r11
    r10 = v14889;

    // 0x141755ed3: xor r10, r9
    r10 = v15553;

    // 0x141755eda: mov rcx, r10
    rcx = v15564;

    // 0x141755ee1: mov rdi, r10
    rdi = v15564;

    // 0x141755ee8: shr rdi, cl
    rdi = v15579;

    // 0x141755f03: mov r9, r11
    r9 = v14889;

    // 0x141755f06: xor r9, rsi
    r9 = v15615;

    // 0x141755f0d: mov rcx, r9
    rcx = v15626;

    // 0x141755f14: mov r10, r9
    r10 = v15626;

    // 0x141755f4f: mov r9, r11
    r9 = v14889;

    // 0x141755f52: xor r9, rdi
    r9 = v15698;

    // 0x141755f59: mov rcx, r9
    rcx = v15709;

    // 0x141755f60: mov r10, r9
    r10 = v15709;

    // 0x141755f81: mov eax, r15d
    rax = t289;

    // 0x141755f84: mov r12, r15
    r12 = v14420;

    // 0x141755f87: mov rdi, qword ptr [rbp - 0x18]
    rdi = v13397;

    // 0x141755f8b: and eax, edi
    rax = t290;

    // 0x141755f9b: sub r9, r14
    r9 = t291;

    // 0x141755f9e: imul r9, rax
    r9 = t292;

    // 0x141755fac: mov rbx, r10
    rbx = v15819;

    // 0x141755fb9: xor r11, rsi
    r11 = v15823;

    // 0x141755fc0: mov rcx, r11
    rcx = v15832;

    // 0x141755fc7: mov r10, r11
    r10 = v15832;

    // 0x141755fd3: mov r8, rbx
    r8 = v15861;

    // 0x141755fe8: mov rsi, r10
    rsi = v15892;

    // 0x141755feb: sub rsi, r14
    rsi = t293;

    // 0x141755fee: sub rsi, r9
    rsi = t294;

    // 0x141755ffb: mov rax, qword ptr [rbp - 0x58]
    rax = v12986;

    // 0x141755fff: mov r10, rax
    r10 = v15930;

    // 0x141756002: xor r10, rdi
    r10 = v15928;

    // 0x141756009: mov rcx, r10
    rcx = v15941;

    // 0x141756010: mov r15, r10
    r15 = v15941;

    // 0x141756024: add rdx, rsi
    rdx = t295;

    // 0x141756038: mov rdi, rax
    rdi = v15930;

    // 0x14175603b: xor rdi, rsi
    rdi = v15991;

    // 0x141756042: mov rcx, rdi
    rcx = v16002;

    // 0x141756049: mov r10, rdi
    r10 = v16002;

    // 0x141756074: mov r11, rax
    r11 = v15930;

    // 0x141756077: xor r11, r10
    r11 = v16058;

    // 0x14175607e: mov rcx, r11
    rcx = v16069;

    // 0x141756085: mov rdi, r11
    rdi = v16069;

    // 0x1417560a3: mov r11, rax
    r11 = v15930;

    // 0x1417560a6: xor r11, r10
    r11 = v16116;

    // 0x1417560ad: mov rcx, r11
    rcx = v16127;

    // 0x1417560b4: mov rbx, r11
    rbx = v16127;

    // 0x1417560e9: mov r10, qword ptr [rbp - 0x10]
    r10 = v13839;

    // 0x1417560ed: mov ebx, r10d
    rbx = t296;

    // 0x1417560f0: mov r11, r12
    r11 = v15768;

    // 0x1417560f3: and bl, r11b
    rbx = t297;

    // 0x1417560f6: lea r12, [r9 + rdx]
    r12 = v15801;

    // 0x1417560fa: add r12, r14
    r12 = t298;

    // 0x141756107: sub rsi, r12
    rsi = t299;

    // 0x14175610a: movzx ebx, bl
    rbx = t300;

    // 0x14175610d: imul rsi, rbx
    rsi = t301;

    // 0x14175612b: mov r10, rax
    r10 = v15930;

    // 0x14175612e: xor r10, rdi
    r10 = v16263;

    // 0x141756135: mov rcx, r10
    rcx = v16274;

    // 0x14175613c: mov rax, r10
    rax = v16274;

    // 0x141756157: mov rcx, rax
    rcx = v16314;

    // 0x14175615a: sub rcx, r14
    rcx = t302;

    // 0x14175615d: sub rcx, r9
    rcx = t303;

    // 0x141756160: sub rcx, rdx
    rcx = v16342;

    // 0x141756163: sub rcx, rsi
    rcx = t304;

    // 0x141756170: add rax, rcx
    rax = t305;

    // 0x141756173: add r12, qword ptr [rbp - 8]
    r12 = t306;

    // 0x141756177: add r12, rsi
    r12 = t307;

    // 0x14175617e: mov r15, r8
    r15 = v16256;

    // 0x14175618b: add r12, rcx
    r12 = t308;

    // 0x14175618e: add r12, rax
    r12 = v16400;

    // 0x141756195: mov rsi, r11
    rsi = v16208;

    // 0x141756198: mov ecx, esi
    rcx = t309;

    // 0x14175619a: xor cl, 0xa3
    rcx = t310;

    // 0x14175619d: add cl, 0xd4
    rcx = t311;

    // 0x1417561a0: mov r11, qword ptr [rbp - 0x98]
    r11 = v14973;

    // 0x1417561a7: mov rax, r11
    rax = v16447;

    // 0x1417561aa: shr rax, cl
    rax = t312;

    // 0x1417561ad: sub r13, rax
    r13 = t313;

    // 0x1417561b2: mov rdx, qword ptr [rbp - 0x60]
    rdx = v15298;

    // 0x1417561bd: mov r12, qword ptr [rbp - 0x20]
    r12 = v15134;

    // 0x1417561c4: mov r9, qword ptr [rbp - 0x50]
    r9 = v15407;

    // 0x1417561c8: mov rcx, r9
    rcx = v16493;

    // 0x1417561cb: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v13446;

    // 0x1417561d2: or rcx, rdi
    rcx = t314;

    // 0x1417561d5: or rcx, r12
    rcx = v16499;

    // 0x1417561dc: imul rcx, r13
    rcx = t315;

    // 0x1417561e0: add rax, rcx
    rax = t316;

    // 0x1417561e3: mov rdx, qword ptr [rbp - 0x88]
    rdx = v14891;

    // 0x1417561ea: sub rdx, rax
    rdx = t317;

    // 0x1417561ed: mov r8, qword ptr [rbp - 0x40]
    r8 = v15773;

    // 0x1417561f1: imul rdx, r8
    rdx = t318;

    // 0x1417561f5: add rcx, rdx
    rcx = t319;

    // 0x1417561f8: mov r10, rdx
    r10 = v16548;

    // 0x1417561fb: sub r13, rcx
    r13 = t320;

    // 0x1417561fe: mov rcx, r13
    rcx = v16562;

    // 0x141756201: mov r14, qword ptr [rbp - 0x18]
    r14 = v15861;

    // 0x141756213: xor rdx, rsi
    rdx = t321;

    // 0x141756216: sub rdx, rax
    rdx = t322;

    // 0x141756219: sub rdx, r10
    rdx = t323;

    // 0x14175621c: sub rdx, rcx
    rdx = v16595;

    // 0x141756229: add rsi, rdx
    rsi = t324;

    // 0x14175622c: add r10, rax
    r10 = t325;

    // 0x14175622f: sub r13, rcx
    r13 = v16562;

    // 0x141756232: add r10, rcx
    r10 = v16621;

    // 0x14175623c: imul rsi, rbx
    rsi = t326;

    // 0x141756240: sub r13, rsi
    r13 = t327;

    // 0x141756243: add r10, rsi
    r10 = t328;

    // 0x141756251: add r10, r13
    r10 = v16668;

    // 0x14175625b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v14943;

    // 0x14175625f: mov r13, qword ptr [rbp - 0x28]
    r13 = v14876;

    // 0x141756263: sub r13, rdx
    r13 = v16712;

    // 0x141756266: mov rax, r8
    rax = v16546;

    // 0x141756269: or rax, rdi
    rax = t329;

    // 0x14175626c: or rax, r14
    rax = v16724;

    // 0x14175626f: or rax, r9
    rax = t330;

    // 0x141756272: or rax, r12
    rax = v16738;

    // 0x141756279: imul rax, r13
    rax = t331;

    // 0x14175627d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v12986;

    // 0x141756281: sub rcx, rdx
    rcx = v16767;

    // 0x141756284: add rdx, rax
    rdx = v16763;

    // 0x141756287: sub rcx, rax
    rcx = t332;

    // 0x14175628a: sub r13, rax
    r13 = t333;

    // 0x14175628d: imul rcx, rbx
    rcx = t334;

    // 0x141756291: add rdx, rcx
    rdx = t335;

    // 0x141756294: mov rax, r13
    rax = v16793;

    // 0x141756297: sub rax, rcx
    rax = t336;

    // 0x14175629e: add rax, rdx
    rax = v16805;

    // 0x1417562a5: mov r14, r11
    r14 = v16447;

    // 0x1417562ab: mov r15, qword ptr [rbp - 0xa0]
    r15 = v14930;

    // 0x1417562d1: mov rcx, r11
    rcx = v16447;

    // 0x1417562d8: mov r10, r15
    r10 = v16850;

    // 0x141756313: or r13, r9
    r13 = v17001;

    // 0x141756360: mov rsi, qword ptr [rbp - 0x108]
    rsi = v13803;

    // 0x141756367: mov rdi, qword ptr [rbp - 0x30]
    rdi = v14124;

    // 0x14175636b: mov r12, qword ptr [rbp - 0xe0]
    r12 = v14481;

    // 0x1417563b6: or r9, rax
    r9 = v17265;

    // 0x1417563b9: mov r12, qword ptr [rbp - 0x98]
    r12 = v14973;

    // 0x1417563c4: mov r10, qword ptr [rbp - 0xa0]
    r10 = v14930;

    // 0x1417563db: mov r12, r10
    r12 = v17313;

    // 0x141756404: mov r12, qword ptr [rbp - 0xa8]
    r12 = v12879;

    // 0x14175640b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v16408;

    // 0x141756413: mov rdx, qword ptr [rbp - 0x88]
    rdx = v16691;

    // 0x14175641f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v16827;

    // 0x14175643f: sete dl
    rdx = t337;

    // 0x141756442: and dl, r11b
    rdx = t337;

    // 0x141756445: or dl, cl
    rdx = t337;

    // 0x141756447: xor dl, al
    rdx = t337;

    // 0x141756450: btr r9, 0x3f
    r9 = v17272;

    // 0x141756455: or r9, rax
    r9 = v17497;

    // 0x141756458: mov r14, r9
    r14 = v17507;

    // 0x14175645b: mov rax, qword ptr [rbp - 0x48]
    rax = v15436;

    // 0x14175645f: mov rcx, qword ptr [rbp - 8]
    rcx = v14861;

    // 0x141756463: add rcx, rax
    rcx = t338;

    // 0x141756474: sub rax, rcx
    rax = t339;

    // 0x141756477: mov rdi, qword ptr [rbp - 0x18]
    rdi = v15861;

    // 0x141756490: mov r13, qword ptr [rbp - 0xd8]
    r13 = v15342;

    // 0x141756497: imul rcx, r13
    rcx = t340;

    // 0x1417564a5: lea r15, [rcx + rdx]
    r15 = t341;

    // 0x1417564a9: mov r11, qword ptr [rbp - 0x50]
    r11 = v15407;

    // 0x1417564ad: imul r15, r11
    r15 = t342;

    // 0x1417564b1: sub rcx, r15
    rcx = t343;

    // 0x1417564be: add rdx, rcx
    rdx = t344;

    // 0x1417564c1: mov r10, qword ptr [rbp - 0x40]
    r10 = v15773;

    // 0x1417564c5: imul rdx, r10
    rdx = t345;

    // 0x1417564c9: sub rcx, rdx
    rcx = t346;

    // 0x1417564d6: lea r9, [rcx + rsi]
    r9 = t347;

    // 0x1417564da: add r9, 0x2b683
    r9 = t348;

    // 0x1417564e5: mov r8, qword ptr [rbp - 0xc8]
    r8 = v16239;

    // 0x1417564ec: or rdi, r8
    rdi = v17629;

    // 0x1417564ef: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v16396;

    // 0x1417564f6: or r10, rsi
    r10 = v17599;

    // 0x1417564f9: or r10, rdi
    r10 = t349;

    // 0x1417564fc: or r10, r11
    r10 = t350;

    // 0x1417564ff: mov r11, qword ptr [rbp - 0xb0]
    r11 = v13446;

    // 0x141756506: or r11, r10
    r11 = t351;

    // 0x141756509: or r11, qword ptr [rbp - 0x20]
    r11 = v17663;

    // 0x14175650d: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v14904;

    // 0x141756514: sub rbx, r14
    rbx = v17677;

    // 0x141756517: imul rbx, r11
    rbx = t352;

    // 0x14175651b: add rbx, r14
    rbx = v17687;

    // 0x141756530: mov rbx, qword ptr [rbp - 0x80]
    rbx = v12999;

    // 0x141756534: xor r11, rbx
    r11 = t353;

    // 0x141756537: not bl
    rbx = t354;

    // 0x141756539: movzx ebx, bl
    rbx = t355;

    // 0x14175653c: and ebx, 1
    rbx = t356;

    // 0x14175653f: or rbx, qword ptr [rbp - 0x118]
    rbx = t357;

    // 0x141756546: or rbx, rsi
    rbx = v17735;

    // 0x141756549: or rbx, rdi
    rbx = t358;

    // 0x14175654c: mov rdi, qword ptr [rbp - 0x58]
    rdi = v12986;

    // 0x141756550: mov r14, qword ptr [rbp - 0x110]
    r14 = v14372;

    // 0x141756557: sub rdi, r14
    rdi = v17756;

    // 0x14175655e: add rdi, r14
    rdi = v17758;

    // 0x141756569: mov rdi, qword ptr [rbp - 0x100]
    rdi = v14508;

    // 0x141756570: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v14917;

    // 0x141756577: sub rbx, rdi
    rbx = v17793;

    // 0x14175657a: or r10, r13
    r10 = t359;

    // 0x14175657d: imul r10, rbx
    r10 = t360;

    // 0x141756581: add r10, rdi
    r10 = v17810;

    // 0x14175658c: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v14956;

    // 0x141756593: mov r10, qword ptr [rbp - 0x78]
    r10 = v15058;

    // 0x141756597: sub rbx, r10
    rbx = t361;

    // 0x14175659a: mov r14, qword ptr [rbp - 0x68]
    r14 = v16745;

    // 0x14175659e: imul r14, rbx
    r14 = t362;

    // 0x1417565a2: sub r11, r10
    r11 = t363;

    // 0x1417565a5: sub r11, r14
    r11 = t364;

    // 0x1417565b2: add rdi, r11
    rdi = t365;

    // 0x1417565b5: add r10, r14
    r10 = t366;

    // 0x1417565b8: sub rbx, r14
    rbx = t367;

    // 0x1417565bb: mov r14, r8
    r14 = v17629;

    // 0x1417565be: imul rdi, r8
    rdi = t368;

    // 0x1417565c2: add r10, rdi
    r10 = t369;

    // 0x1417565c5: sub rbx, rdi
    rbx = t370;

    // 0x1417565c8: mov r11, rsi
    r11 = v17638;

    // 0x1417565cf: add rbx, r10
    rbx = v17899;

    // 0x1417565da: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v16314;

    // 0x1417565e5: sub rsi, rax
    rsi = v17942;

    // 0x1417565f5: add rax, qword ptr [rbp - 0x30]
    rax = v17520;

    // 0x141756603: add r8, rax
    r8 = t371;

    // 0x14175660a: add r8, rdi
    r8 = v17978;

    // 0x14175661f: add rax, qword ptr [rbp - 8]
    rax = t372;

    // 0x141756623: add rax, qword ptr [rbp - 0x70]
    rax = t373;

    // 0x141756639: imul rax, r13
    rax = t374;

    // 0x14175663d: sub rcx, r9
    rcx = v17605;

    // 0x14175664a: add rdi, rcx
    rdi = t375;

    // 0x14175664d: imul rdi, r14
    rdi = t376;

    // 0x141756651: sub rcx, rdi
    rcx = t377;

    // 0x14175665e: add rcx, rsi
    rcx = t378;

    // 0x141756665: add rax, qword ptr [rbp - 0xb8]
    rax = t379;

    // 0x14175666c: add rax, r15
    rax = t380;

    // 0x14175666f: add rax, rdx
    rax = t381;

    // 0x141756672: add rax, r9
    rax = v18104;

    // 0x141756675: add rax, rdi
    rax = t382;

    // 0x141756678: add rax, rcx
    rax = v18120;

    // 0x141756685: add rcx, rax
    rcx = t383;

    // 0x141756688: add rcx, qword ptr [rbp - 0x10]
    rcx = t384;

    // 0x141756693: pop rbp
    rbp = v12063;

    // 0x1403ec957: mov rsp, r12
    rsp = v17392;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v17407;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v17420;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v17691;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v17772;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = 0x0;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v17814;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = 0x0;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v17921;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ec967: ret
    rsp = 0x7fff001ff090;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t385;
    *(uint8_t*)0x7fff001fee4e = t386;
    *(uint8_t*)0x7fff001fee4d = t387;
    *(uint8_t*)0x7fff001fee4c = t388;
    *(uint8_t*)0x7fff001fee4b = t389;
    *(uint8_t*)0x7fff001fee4a = t390;
    *(uint8_t*)0x7fff001fee49 = t391;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t392;
    *(uint8_t*)0x7fff001fee76 = t393;
    *(uint8_t*)0x7fff001fee75 = t394;
    *(uint8_t*)0x7fff001fee74 = t395;
    *(uint8_t*)0x7fff001fee73 = t396;
    *(uint8_t*)0x7fff001fee72 = t397;
    *(uint8_t*)0x7fff001fee71 = t398;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t399;
    *(uint8_t*)0x7fff001fee96 = t400;
    *(uint8_t*)0x7fff001fee95 = t401;
    *(uint8_t*)0x7fff001fee94 = t402;
    *(uint8_t*)0x7fff001fee93 = t403;
    *(uint8_t*)0x7fff001fee92 = t404;
    *(uint8_t*)0x7fff001fee91 = t405;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t406;
    *(uint8_t*)0x7fff001feece = t407;
    *(uint8_t*)0x7fff001feecd = t408;
    *(uint8_t*)0x7fff001feecc = t409;
    *(uint8_t*)0x7fff001feecb = t410;
    *(uint8_t*)0x7fff001feeca = t411;
    *(uint8_t*)0x7fff001feec9 = t412;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t413;
    *(uint8_t*)0x7fff001fee26 = t414;
    *(uint8_t*)0x7fff001fee25 = t415;
    *(uint8_t*)0x7fff001fee24 = t416;
    *(uint8_t*)0x7fff001fee23 = t417;
    *(uint8_t*)0x7fff001fee22 = t418;
    *(uint8_t*)0x7fff001fee21 = t419;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t420;
    *(uint8_t*)0x7fff001fef2e = t421;
    *(uint8_t*)0x7fff001fef2d = t422;
    *(uint8_t*)0x7fff001fef2c = t423;
    *(uint8_t*)0x7fff001fef2b = t424;
    *(uint8_t*)0x7fff001fef2a = t425;
    *(uint8_t*)0x7fff001fef29 = t426;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t427;
    *(uint8_t*)0x7fff001fef3e = t428;
    *(uint8_t*)0x7fff001fef3d = t429;
    *(uint8_t*)0x7fff001fef3c = t430;
    *(uint8_t*)0x7fff001fef3b = t431;
    *(uint8_t*)0x7fff001fef3a = t432;
    *(uint8_t*)0x7fff001fef39 = t433;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t434;
    *(uint8_t*)0x7fff001fef46 = t435;
    *(uint8_t*)0x7fff001fef45 = t436;
    *(uint8_t*)0x7fff001fef44 = t437;
    *(uint8_t*)0x7fff001fef43 = t438;
    *(uint8_t*)0x7fff001fef42 = t439;
    *(uint8_t*)0x7fff001fef41 = t440;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t441;
    *(uint8_t*)0x7fff001fef66 = t442;
    *(uint8_t*)0x7fff001fef65 = t443;
    *(uint8_t*)0x7fff001fef64 = t444;
    *(uint8_t*)0x7fff001fef63 = t445;
    *(uint8_t*)0x7fff001fef62 = t446;
    *(uint8_t*)0x7fff001fef61 = t447;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t448;
    *(uint8_t*)0x7fff001fef96 = t449;
    *(uint8_t*)0x7fff001fef95 = t450;
    *(uint8_t*)0x7fff001fef94 = t451;
    *(uint8_t*)0x7fff001fef93 = t452;
    *(uint8_t*)0x7fff001fef92 = t453;
    *(uint8_t*)0x7fff001fef91 = t454;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t455;
    *(uint8_t*)0x7fff001fef9e = t456;
    *(uint8_t*)0x7fff001fef9d = t457;
    *(uint8_t*)0x7fff001fef9c = t458;
    *(uint8_t*)0x7fff001fef9b = t459;
    *(uint8_t*)0x7fff001fef9a = t460;
    *(uint8_t*)0x7fff001fef99 = t461;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t462;
    *(uint8_t*)0x7fff001fefb6 = t463;
    *(uint8_t*)0x7fff001fefb5 = t464;
    *(uint8_t*)0x7fff001fefb4 = t465;
    *(uint8_t*)0x7fff001fefb3 = t466;
    *(uint8_t*)0x7fff001fefb2 = t467;
    *(uint8_t*)0x7fff001fefb1 = t468;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403911d8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411cb7f2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411cb803: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1422fdb5c: push rbp
    *(uint8_t*)0x7fff001fee37 = t441;
    *(uint8_t*)0x7fff001fee36 = t442;
    *(uint8_t*)0x7fff001fee35 = t443;
    *(uint8_t*)0x7fff001fee34 = t444;
    *(uint8_t*)0x7fff001fee33 = t445;
    *(uint8_t*)0x7fff001fee32 = t446;
    *(uint8_t*)0x7fff001fee31 = t447;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1422fdc25: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v2886;

    // 0x1422fdc48: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v2942;

    // 0x1422fdc9d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422fdcaf: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3132;

    // 0x1422fdcc1: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x9fb88af6ca1c85ad;

    // 0x1422fdcd4: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x9fb88af6ca1c85ae;

    // 0x1422fdcde: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3185;

    // 0x1422fdcee: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xd1a480bb2f256e78;

    // 0x1422fdcf5: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3217;

    // 0x1422fdd03: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xd1a480bb2f256e77;

    // 0x1422fdd27: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x1422fdd40: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v3318;

    // 0x1422fde66: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdfa8ab1b8fd26e94;

    // 0x1422fde7a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3685;

    // 0x1422fdeb6: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3771;

    // 0x1422fdecf: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v3799;

    // 0x1422fdf25: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3240;

    // 0x1422fdf34: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v3922;

    // 0x1422fdf4e: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x1422fdf7d: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4006;

    // 0x1422fdf86: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v4025;

    // 0x1422fdfba: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4062;

    // 0x1422fe004: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422fe00c: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422fe01a: mov dword ptr [rbp - 0x48], r8d
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1422fe028: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1422fe05f: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422fe069: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422fe080: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422fe093: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422fe0f8: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422fe106: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422fe11a: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422fe129: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422fe14a: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4703;

    // 0x1422fe187: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4769;

    // 0x1422fe19e: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4794;

    // 0x1422fe1a9: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v4816;

    // 0x1422fe1fd: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4916;

    // 0x1422fe2e2: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5185;

    // 0x1422fe2ea: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v5198;

    // 0x1422fe304: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t469;
    *(uint8_t*)0x7fff001fed96 = t470;
    *(uint8_t*)0x7fff001fed95 = t471;
    *(uint8_t*)0x7fff001fed94 = t472;
    *(uint8_t*)0x7fff001fed93 = t473;
    *(uint8_t*)0x7fff001fed92 = t474;
    *(uint8_t*)0x7fff001fed91 = t475;
    *(uint64_t*)0x7fff001fed90 = v5226;

    // 0x1422fe319: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t476;
    *(uint8_t*)0x7fff001fed7e = t477;
    *(uint8_t*)0x7fff001fed7d = t478;
    *(uint8_t*)0x7fff001fed7c = t479;
    *(uint8_t*)0x7fff001fed7b = t480;
    *(uint8_t*)0x7fff001fed7a = t481;
    *(uint8_t*)0x7fff001fed79 = t482;
    *(uint64_t*)0x7fff001fed78 = v5241;

    // 0x1422fe327: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t483;
    *(uint8_t*)0x7fff001fedf6 = t484;
    *(uint8_t*)0x7fff001fedf5 = t485;
    *(uint8_t*)0x7fff001fedf4 = t486;
    *(uint8_t*)0x7fff001fedf3 = t487;
    *(uint8_t*)0x7fff001fedf2 = t488;
    *(uint8_t*)0x7fff001fedf1 = t489;
    *(uint64_t*)0x7fff001fedf0 = v5254;

    // 0x1422fe332: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t490;
    *(uint8_t*)0x7fff001fed86 = t491;
    *(uint8_t*)0x7fff001fed85 = t492;
    *(uint8_t*)0x7fff001fed84 = t493;
    *(uint8_t*)0x7fff001fed83 = t494;
    *(uint8_t*)0x7fff001fed82 = t495;
    *(uint8_t*)0x7fff001fed81 = t496;
    *(uint64_t*)0x7fff001fed80 = v5267;

    // 0x1422fe340: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t497;
    *(uint8_t*)0x7fff001fed9e = t498;
    *(uint8_t*)0x7fff001fed9d = t499;
    *(uint8_t*)0x7fff001fed9c = t500;
    *(uint8_t*)0x7fff001fed9b = t501;
    *(uint8_t*)0x7fff001fed9a = t502;
    *(uint8_t*)0x7fff001fed99 = t503;
    *(uint64_t*)0x7fff001fed98 = v5280;

    // 0x1422fe34e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t504;
    *(uint8_t*)0x7fff001fedde = t505;
    *(uint8_t*)0x7fff001feddd = t506;
    *(uint8_t*)0x7fff001feddc = t507;
    *(uint8_t*)0x7fff001feddb = t508;
    *(uint8_t*)0x7fff001fedda = t509;
    *(uint8_t*)0x7fff001fedd9 = t510;
    *(uint64_t*)0x7fff001fedd8 = v5293;

    // 0x1422fe376: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5316;

    // 0x1422fe3ba: mov qword ptr [r12 + rcx], r15
    *(uint64_t*)0x7fff001fed50 = v5377;

    // 0x1422fe3d7: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x3bf7c950f7705b4d;

    // 0x1422fe463: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5597;

    // 0x1422fe486: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5650;

    // 0x1422fe4ab: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v5443;

    // 0x1422fe4ba: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v5605;

    // 0x1422fe4be: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t511;
    *(uint8_t*)0x7fff001fee4e = t512;
    *(uint8_t*)0x7fff001fee4d = t513;
    *(uint8_t*)0x7fff001fee4c = t514;
    *(uint8_t*)0x7fff001fee4b = t515;
    *(uint8_t*)0x7fff001fee4a = t516;
    *(uint8_t*)0x7fff001fee49 = t517;
    *(uint64_t*)0x7fff001fee48 = v5743;

    // 0x1422fe4e3: mov qword ptr [r12 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t518;
    *(uint8_t*)0x7fff001fee76 = t519;
    *(uint8_t*)0x7fff001fee75 = t520;
    *(uint8_t*)0x7fff001fee74 = t521;
    *(uint8_t*)0x7fff001fee73 = t522;
    *(uint8_t*)0x7fff001fee72 = t523;
    *(uint8_t*)0x7fff001fee71 = t524;
    *(uint64_t*)0x7fff001fee70 = v5814;

    // 0x1422fe531: mov qword ptr [r12 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t525;
    *(uint8_t*)0x7fff001fee96 = t526;
    *(uint8_t*)0x7fff001fee95 = t527;
    *(uint8_t*)0x7fff001fee94 = t528;
    *(uint8_t*)0x7fff001fee93 = t529;
    *(uint8_t*)0x7fff001fee92 = t530;
    *(uint8_t*)0x7fff001fee91 = t531;
    *(uint64_t*)0x7fff001fee90 = v5901;

    // 0x1422fe59b: mov qword ptr [r12 + 0xa8], r9
    *(uint64_t*)0x7fff001feee8 = v6008;

    // 0x1422fe5d8: or r10d, eax
    *(bytes<0>*)<sym> = t532;

    // 0x1422fe5db: cmp rdi, r9
    *(bytes<0>*)<sym> = v6061;

    // 0x1422fe5de: adc r8d, eax
    *(bytes<0>*)<sym> = t533;

    // 0x1422fe5e4: cmp rdi, rsi
    *(bytes<0>*)<sym> = v6061;

    // 0x1422fe5e7: sbb r8d, r10d
    *(bytes<0>*)<sym> = t534;

    // 0x1422fe602: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t535;
    *(uint8_t*)0x7fff001fef2e = t536;
    *(uint8_t*)0x7fff001fef2d = t537;
    *(uint8_t*)0x7fff001fef2c = t538;
    *(uint8_t*)0x7fff001fef2b = t539;
    *(uint8_t*)0x7fff001fef2a = t540;
    *(uint8_t*)0x7fff001fef29 = t541;
    *(uint64_t*)0x7fff001fef28 = v6161;

    // 0x1422fe689: mov qword ptr [r12 + 0xf0], r9
    *(uint64_t*)0x7fff001fef30 = v6312;

    // 0x1422fe6c7: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t542;
    *(uint8_t*)0x7fff001fef46 = t543;
    *(uint8_t*)0x7fff001fef45 = t544;
    *(uint8_t*)0x7fff001fef44 = t545;
    *(uint8_t*)0x7fff001fef43 = t546;
    *(uint8_t*)0x7fff001fef42 = t547;
    *(uint8_t*)0x7fff001fef41 = t548;
    *(uint64_t*)0x7fff001fef40 = v6374;

    // 0x1422fe6e1: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t549;
    *(uint8_t*)0x7fff001fefb6 = t550;
    *(uint8_t*)0x7fff001fefb5 = t551;
    *(uint8_t*)0x7fff001fefb4 = t552;
    *(uint8_t*)0x7fff001fefb3 = t553;
    *(uint8_t*)0x7fff001fefb2 = t554;
    *(uint8_t*)0x7fff001fefb1 = t555;
    *(uint64_t*)0x7fff001fefb0 = v6409;

    // 0x1422fe723: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v6482;

    // 0x14122af64: push rbp
    *(uint8_t*)0x7fff001fee37 = t556;
    *(uint8_t*)0x7fff001fee36 = t557;
    *(uint8_t*)0x7fff001fee35 = t558;
    *(uint8_t*)0x7fff001fee34 = t559;
    *(uint8_t*)0x7fff001fee33 = t560;
    *(uint8_t*)0x7fff001fee32 = t561;
    *(uint8_t*)0x7fff001fee31 = t562;
    *(uint64_t*)0x7fff001fee30 = v6603;

    // 0x14122af9d: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0xf3;
    *(uint8_t*)0x7fff001fecc6 = 0x85;
    *(uint8_t*)0x7fff001fecc5 = 0xab;
    *(uint8_t*)0x7fff001fecc4 = 0x3b;
    *(uint8_t*)0x7fff001fecc3 = 0x3c;
    *(uint8_t*)0x7fff001fecc2 = 0xfd;
    *(uint8_t*)0x7fff001fecc1 = 0x90;
    *(uint64_t*)0x7fff001fecc0 = v6645;

    // 0x14122afae: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1a67fbb4f0930e45;

    // 0x14122afc1: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1a67fbb4f0930e46;

    // 0x14122afcb: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v6693;

    // 0x14122aff4: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x83;
    *(uint8_t*)0x7fff001fecbe = 0x58;
    *(uint8_t*)0x7fff001fecbd = 0x61;
    *(uint8_t*)0x7fff001fecbc = 0x6d;
    *(uint8_t*)0x7fff001fecbb = 0x18;
    *(uint8_t*)0x7fff001fecba = 0x39;
    *(uint8_t*)0x7fff001fecb9 = 0x30;
    *(uint64_t*)0x7fff001fecb8 = v6710;

    // 0x14122b008: mov dword ptr [rbp - 0x38], esi
    *(uint32_t*)0x7fff001fedf8 = 0x1ff000;

    // 0x14122b014: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v6720;

    // 0x14122b021: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v6779;

    // 0x14122b027: mov dword ptr [rbp - 0x30], edx
    *(uint32_t*)0x7fff001fee00 = 0x3fff8;

    // 0x14122b02c: cmp r14d, 0x40
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x14122b04a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6850;

    // 0x14122b04e: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x3fff8;

    // 0x14122b096: cmp r8, rax
    *(bytes<0>*)<sym> = 0xef28bfebd9a9885c;

    // 0x14122b09c: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6967;

    // 0x14122b0c0: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc5cf4e1437fd51b0;

    // 0x14122b0c9: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v7027;

    // 0x14122b0e7: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x8f;
    *(uint8_t*)0x7fff001fecb6 = 0xd2;
    *(uint8_t*)0x7fff001fecb5 = 0xb6;
    *(uint8_t*)0x7fff001fecb4 = 0x31;
    *(uint8_t*)0x7fff001fecb3 = 0xdb;
    *(uint8_t*)0x7fff001fecb2 = 0x3b;
    *(uint8_t*)0x7fff001fecb1 = 0xa0;
    *(uint64_t*)0x7fff001fecb0 = v7068;

    // 0x14122b111: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v7137;

    // 0x14122b11f: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v6632;

    // 0x14122b13b: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x40;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x3d;
    *(uint64_t*)0x7fff001feca8 = v7185;

    // 0x14122b145: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7198;

    // 0x14122b16f: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7237;

    // 0x14122b187: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t563;
    *(uint8_t*)0x7fff001fed86 = t564;
    *(uint8_t*)0x7fff001fed85 = t565;
    *(uint8_t*)0x7fff001fed84 = t566;
    *(uint8_t*)0x7fff001fed83 = t567;
    *(uint8_t*)0x7fff001fed82 = t568;
    *(uint8_t*)0x7fff001fed81 = t569;
    *(uint64_t*)0x7fff001fed80 = v7263;

    // 0x14122b1cf: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t570;
    *(uint8_t*)0x7fff001fedd6 = t571;
    *(uint8_t*)0x7fff001fedd5 = t572;
    *(uint8_t*)0x7fff001fedd4 = t573;
    *(uint8_t*)0x7fff001fedd3 = t574;
    *(uint8_t*)0x7fff001fedd2 = t575;
    *(uint8_t*)0x7fff001fedd1 = t576;
    *(uint64_t*)0x7fff001fedd0 = v7374;

    // 0x14122b1ef: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v7420;

    // 0x14122b1fd: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v5751;

    // 0x14122b247: cmp r8, rsi
    *(bytes<0>*)<sym> = v7328;

    // 0x14122b258: cmp r15, rsi
    *(bytes<0>*)<sym> = v7466;

    // 0x14122b278: cmp rbx, r13
    *(bytes<0>*)<sym> = t577;

    // 0x14122b27b: adc r11d, r12d
    *(bytes<0>*)<sym> = t578;

    // 0x14122b28e: cmp rbx, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122b29b: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = t579;
    *(uint8_t*)0x7fff001fecce = t580;
    *(uint8_t*)0x7fff001feccd = t581;
    *(uint8_t*)0x7fff001feccc = t582;
    *(uint8_t*)0x7fff001feccb = t583;
    *(uint8_t*)0x7fff001fecca = t584;
    *(uint8_t*)0x7fff001fecc9 = t585;
    *(uint64_t*)0x7fff001fecc8 = v7693;

    // 0x14122b2d2: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7755;

    // 0x14122b2e4: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v7776;

    // 0x14122b2f8: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x68;
    *(uint8_t*)0x7fff001fecd6 = 0xb7;
    *(uint8_t*)0x7fff001fecd5 = 0x50;
    *(uint8_t*)0x7fff001fecd4 = 0xc;
    *(uint8_t*)0x7fff001fecd3 = 0x56;
    *(uint8_t*)0x7fff001fecd2 = 0x47;
    *(uint8_t*)0x7fff001fecd1 = 0x1;
    *(uint64_t*)0x7fff001fecd0 = v7796;

    // 0x14122b30d: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t586;
    *(uint8_t*)0x7fff001fecde = t587;
    *(uint8_t*)0x7fff001fecdd = t588;
    *(uint8_t*)0x7fff001fecdc = t589;
    *(uint8_t*)0x7fff001fecdb = t590;
    *(uint8_t*)0x7fff001fecda = t591;
    *(uint8_t*)0x7fff001fecd9 = t592;
    *(uint64_t*)0x7fff001fecd8 = v7819;

    // 0x14122b329: cmp r9d, 0x48
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x14122b342: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x3fff8;

    // 0x14122b389: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7964;

    // 0x14122b39c: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x50;

    // 0x14122b3b9: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122b3d6: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v8088;

    // 0x14122b3e1: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x58;

    // 0x14122b3f6: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122b40c: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v8189;

    // 0x14122b420: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v8219;

    // 0x14122b430: cmp r10d, 0x60
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x14122b445: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x3fff8;

    // 0x14122b460: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v8318;

    // 0x14122b46e: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v8346;

    // 0x14122b47b: cmp r10d, 0x68
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x14122b490: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x3fff8;

    // 0x14122b4ab: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v8445;

    // 0x14122b4bc: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8473;

    // 0x14122b4cc: cmp r11d, 0x70
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x14122b4e1: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x3fff8;

    // 0x14122b4fc: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf0;
    *(uint64_t*)0x7fff001fed00 = v8572;

    // 0x14122b50d: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8600;

    // 0x14122b51d: cmp r11d, 0x78
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x14122b532: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x3fff8;

    // 0x14122b54d: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v8699;

    // 0x14122b565: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v8729;

    // 0x14122b573: cmp ecx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = 0x80;

    // 0x14122b585: cmp edx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122b59a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v8824;

    // 0x14122b5a8: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8850;

    // 0x14122b674: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t593;
    *(uint8_t*)0x7fff001fee06 = t594;
    *(uint8_t*)0x7fff001fee05 = t595;
    *(uint8_t*)0x7fff001fee04 = t596;
    *(uint8_t*)0x7fff001fee03 = t597;
    *(uint8_t*)0x7fff001fee02 = t598;
    *(uint8_t*)0x7fff001fee01 = t599;
    *(uint64_t*)0x7fff001fee00 = v8984;

    // 0x14122b6d6: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v9191;

    // 0x14122b6de: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t600;
    *(uint8_t*)0x7fff001fee26 = t601;
    *(uint8_t*)0x7fff001fee25 = t602;
    *(uint8_t*)0x7fff001fee24 = t603;
    *(uint8_t*)0x7fff001fee23 = t604;
    *(uint8_t*)0x7fff001fee22 = t605;
    *(uint8_t*)0x7fff001fee21 = t606;
    *(uint64_t*)0x7fff001fee20 = v9204;

    // 0x14122b6e6: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v9217;

    // 0x14122b6f4: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t607;
    *(uint8_t*)0x7fff001fede6 = t608;
    *(uint8_t*)0x7fff001fede5 = t609;
    *(uint8_t*)0x7fff001fede4 = t610;
    *(uint8_t*)0x7fff001fede3 = t611;
    *(uint8_t*)0x7fff001fede2 = t612;
    *(uint8_t*)0x7fff001fede1 = t613;
    *(uint64_t*)0x7fff001fede0 = v9230;

    // 0x14122b6ff: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t614;
    *(uint8_t*)0x7fff001fecf6 = t615;
    *(uint8_t*)0x7fff001fecf5 = t616;
    *(uint8_t*)0x7fff001fecf4 = t617;
    *(uint8_t*)0x7fff001fecf3 = t618;
    *(uint8_t*)0x7fff001fecf2 = t619;
    *(uint8_t*)0x7fff001fecf1 = t620;
    *(uint64_t*)0x7fff001fecf0 = v9243;

    // 0x14122b70d: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t621;
    *(uint8_t*)0x7fff001fecee = t622;
    *(uint8_t*)0x7fff001feced = t623;
    *(uint8_t*)0x7fff001fecec = t624;
    *(uint8_t*)0x7fff001feceb = t625;
    *(uint8_t*)0x7fff001fecea = t626;
    *(uint8_t*)0x7fff001fece9 = t627;
    *(uint64_t*)0x7fff001fece8 = v9256;

    // 0x14122b71b: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t628;
    *(uint8_t*)0x7fff001fece6 = t629;
    *(uint8_t*)0x7fff001fece5 = t630;
    *(uint8_t*)0x7fff001fece4 = t631;
    *(uint8_t*)0x7fff001fece3 = t632;
    *(uint8_t*)0x7fff001fece2 = t633;
    *(uint8_t*)0x7fff001fece1 = t634;
    *(uint64_t*)0x7fff001fece0 = v9269;

    // 0x14122b729: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t635;
    *(uint8_t*)0x7fff001fed9e = t636;
    *(uint8_t*)0x7fff001fed9d = t637;
    *(uint8_t*)0x7fff001fed9c = t638;
    *(uint8_t*)0x7fff001fed9b = t639;
    *(uint8_t*)0x7fff001fed9a = t640;
    *(uint8_t*)0x7fff001fed99 = t641;
    *(uint64_t*)0x7fff001fed98 = v9282;

    // 0x14122b742: mov qword ptr [rcx + rsi], r11
    *(uint64_t*)0x7fff001ff040 = v9299;

    // 0x14122b75a: cmp r12, rcx
    *(bytes<0>*)<sym> = t642;

    // 0x14122b765: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v9342;

    // 0x14122b77c: and ecx, r8d
    *(bytes<0>*)<sym> = t643;

    // 0x14122b782: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t644;
    *(uint8_t*)0x7fff001fee16 = t645;
    *(uint8_t*)0x7fff001fee15 = t646;
    *(uint8_t*)0x7fff001fee14 = t647;
    *(uint8_t*)0x7fff001fee13 = t648;
    *(uint8_t*)0x7fff001fee12 = t649;
    *(uint8_t*)0x7fff001fee11 = t650;
    *(uint64_t*)0x7fff001fee10 = v9364;

    // 0x14122b819: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x52;
    *(uint8_t*)0x7fff001fed56 = 0x4a;
    *(uint8_t*)0x7fff001fed55 = 0x39;
    *(uint8_t*)0x7fff001fed54 = 0x10;
    *(uint8_t*)0x7fff001fed53 = 0x14;
    *(uint8_t*)0x7fff001fed52 = 0x58;
    *(uint8_t*)0x7fff001fed51 = 0x1;
    *(uint64_t*)0x7fff001fed50 = v9537;

    // 0x14122b837: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x3c;
    *(uint8_t*)0x7fff001fed5e = 0x5c;
    *(uint8_t*)0x7fff001fed5d = 0x61;
    *(uint8_t*)0x7fff001fed5c = 0xb9;
    *(uint8_t*)0x7fff001fed5b = 0x4e;
    *(uint8_t*)0x7fff001fed5a = 0xe8;
    *(uint8_t*)0x7fff001fed59 = 0xef;
    *(uint64_t*)0x7fff001fed58 = v9577;

    // 0x14122b84f: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v9605;

    // 0x14122b87d: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9497;

    // 0x14122b8b8: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x61;
    *(uint8_t*)0x7fff001fed66 = 0x75;
    *(uint8_t*)0x7fff001fed65 = 0x1d;
    *(uint8_t*)0x7fff001fed64 = 0xa7;
    *(uint8_t*)0x7fff001fed63 = 0xd4;
    *(uint8_t*)0x7fff001fed62 = 0xf4;
    *(uint8_t*)0x7fff001fed61 = 0x9b;
    *(uint64_t*)0x7fff001fed60 = v9730;

    // 0x14122b8d0: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v9754;

    // 0x14122b903: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v9825;

    // 0x14122ba24: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v10165;

    // 0x14122ba5e: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v10238;

    // 0x14122ba6c: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t651;
    *(uint8_t*)0x7fff001fed4e = t652;
    *(uint8_t*)0x7fff001fed4d = t653;
    *(uint8_t*)0x7fff001fed4c = t654;
    *(uint8_t*)0x7fff001fed4b = t655;
    *(uint8_t*)0x7fff001fed4a = t656;
    *(uint8_t*)0x7fff001fed49 = t657;
    *(uint64_t*)0x7fff001fed48 = v10267;

    // 0x14122bb99: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10609;

    // 0x14122bbb5: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v10637;

    // 0x14122bbc8: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v10654;

    // 0x14122bbde: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v10671;

    // 0x14122bc51: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v10695;

    // 0x14122bc5f: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t658;
    *(uint8_t*)0x7fff001fedce = t659;
    *(uint8_t*)0x7fff001fedcd = t660;
    *(uint8_t*)0x7fff001fedcc = t661;
    *(uint8_t*)0x7fff001fedcb = t662;
    *(uint8_t*)0x7fff001fedca = t663;
    *(uint8_t*)0x7fff001fedc9 = t664;
    *(uint64_t*)0x7fff001fedc8 = v10842;

    // 0x14122bd06: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11043;

    // 0x14122bd33: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11090;

    // 0x14122bd5b: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v11113;

    // 0x14122bd66: mov qword ptr [r9], rbx
    *(uint8_t*)0x7fff001fee47 = t658;
    *(uint8_t*)0x7fff001fee46 = t659;
    *(uint8_t*)0x7fff001fee45 = t660;
    *(uint8_t*)0x7fff001fee44 = t661;
    *(uint8_t*)0x7fff001fee43 = t662;
    *(uint8_t*)0x7fff001fee42 = t663;
    *(uint8_t*)0x7fff001fee41 = t664;
    *(uint64_t*)0x7fff001fee40 = v10842;

    // 0x14122bd69: mov qword ptr [r9 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t665;
    *(uint8_t*)0x7fff001fee4e = t666;
    *(uint8_t*)0x7fff001fee4d = t667;
    *(uint8_t*)0x7fff001fee4c = t668;
    *(uint8_t*)0x7fff001fee4b = t669;
    *(uint8_t*)0x7fff001fee4a = t670;
    *(uint8_t*)0x7fff001fee49 = t671;
    *(uint64_t*)0x7fff001fee48 = v10954;

    // 0x14122bd6d: mov qword ptr [r9 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t672;
    *(uint8_t*)0x7fff001fee76 = t673;
    *(uint8_t*)0x7fff001fee75 = t674;
    *(uint8_t*)0x7fff001fee74 = t675;
    *(uint8_t*)0x7fff001fee73 = t676;
    *(uint8_t*)0x7fff001fee72 = t677;
    *(uint8_t*)0x7fff001fee71 = t678;
    *(uint64_t*)0x7fff001fee70 = v11014;

    // 0x14122bd87: mov qword ptr [r9 + 0x48], rax
    *(uint64_t*)0x7fff001fee88 = v11190;

    // 0x14122bda0: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t679;
    *(uint8_t*)0x7fff001fee06 = t680;
    *(uint8_t*)0x7fff001fee05 = t681;
    *(uint8_t*)0x7fff001fee04 = t682;
    *(uint8_t*)0x7fff001fee03 = t683;
    *(uint8_t*)0x7fff001fee02 = t684;
    *(uint8_t*)0x7fff001fee01 = t685;
    *(uint64_t*)0x7fff001fee00 = v11225;

    // 0x14122bdb1: mov qword ptr [r9 + 0x50], rax
    *(uint64_t*)0x7fff001fee90 = v11258;

    // 0x14122bdc7: mov qword ptr [r9 + 0x88], rax
    *(uint64_t*)0x7fff001feec8 = v11293;

    // 0x14122be15: mov qword ptr [r9 + 0xa8], rcx
    *(uint64_t*)0x7fff001feee8 = v11361;

    // 0x14122beb8: mov qword ptr [r9 + 0xf0], r12
    *(uint64_t*)0x7fff001fef30 = v11498;

    // 0x14122bed4: mov qword ptr [rdi + 0xf8], r9
    *(uint64_t*)0x7fff001fef38 = v11535;

    // 0x14122bef3: mov qword ptr [rdi + 0x120], r9
    *(uint64_t*)0x7fff001fef60 = v11570;

    // 0x14122bf12: mov qword ptr [rdi + 0x150], r9
    *(uint64_t*)0x7fff001fef90 = v11605;

    // 0x14122bf31: mov qword ptr [rdi + 0x158], r9
    *(uint64_t*)0x7fff001fef98 = v11640;

    // 0x14122bf3c: mov qword ptr [rdi + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t686;
    *(uint8_t*)0x7fff001fefb6 = t687;
    *(uint8_t*)0x7fff001fefb5 = t688;
    *(uint8_t*)0x7fff001fefb4 = t689;
    *(uint8_t*)0x7fff001fefb3 = t690;
    *(uint8_t*)0x7fff001fefb2 = t691;
    *(uint8_t*)0x7fff001fefb1 = t692;
    *(uint64_t*)0x7fff001fefb0 = v11659;

    // 0x14122bf9b: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v11753;

    // 0x14122c00e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v11873;

    // 0x14122c02c: mov qword ptr [r12 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v11906;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v12067;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t693;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff047 = v2644;
    *(uint8_t*)0x7fff001ff046 = v2645;
    *(uint8_t*)0x7fff001ff045 = v2646;
    *(uint8_t*)0x7fff001ff044 = v2647;
    *(uint8_t*)0x7fff001ff043 = v2648;
    *(uint8_t*)0x7fff001ff042 = v2649;
    *(uint8_t*)0x7fff001ff041 = v2650;
    *(uint8_t*)0x7fff001ff03f = v11662;
    *(uint8_t*)0x7fff001ff03e = v11663;
    *(uint8_t*)0x7fff001ff03d = v11664;
    *(uint8_t*)0x7fff001ff03c = v11665;
    *(uint8_t*)0x7fff001ff03b = v11666;
    *(uint8_t*)0x7fff001ff03a = v11667;
    *(uint8_t*)0x7fff001ff039 = v11668;
    *(uint128_t*)0x7fff001ff038 = v12153;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t694;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2494;
    *(uint8_t*)0x7fff001fefd6 = v2495;
    *(uint8_t*)0x7fff001fefd5 = v2496;
    *(uint8_t*)0x7fff001fefd4 = v2497;
    *(uint8_t*)0x7fff001fefd3 = v2498;
    *(uint8_t*)0x7fff001fefd2 = v2499;
    *(uint8_t*)0x7fff001fefd1 = v2500;
    *(uint8_t*)0x7fff001fefd0 = v2501;
    *(uint8_t*)0x7fff001fefcf = v6383;
    *(uint8_t*)0x7fff001fefce = v6384;
    *(uint8_t*)0x7fff001fefcd = v6385;
    *(uint8_t*)0x7fff001fefcc = v6386;
    *(uint8_t*)0x7fff001fefcb = v6387;
    *(uint8_t*)0x7fff001fefca = v6388;
    *(uint8_t*)0x7fff001fefc9 = v6389;
    *(uint128_t*)0x7fff001fefc8 = v12364;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t695;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v6170;
    *(uint8_t*)0x7fff001fefb6 = v6171;
    *(uint8_t*)0x7fff001fefb5 = v6172;
    *(uint8_t*)0x7fff001fefb4 = v6173;
    *(uint8_t*)0x7fff001fefb3 = v6174;
    *(uint8_t*)0x7fff001fefb2 = v6175;
    *(uint8_t*)0x7fff001fefb1 = v6176;
    *(uint8_t*)0x7fff001fefaf = v2431;
    *(uint8_t*)0x7fff001fefae = v2432;
    *(uint8_t*)0x7fff001fefad = v2433;
    *(uint8_t*)0x7fff001fefac = v2434;
    *(uint8_t*)0x7fff001fefab = v2435;
    *(uint8_t*)0x7fff001fefaa = v2436;
    *(uint8_t*)0x7fff001fefa9 = v2437;
    *(uint128_t*)0x7fff001fefa8 = v12425;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x3d;
    *(uint128_t*)0x7fff001fef88 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x7f;
    *(uint8_t*)0x7fff001fef74 = 0xff;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x1f;
    *(uint8_t*)0x7fff001fef71 = 0xf0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x2;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t696;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2143;
    *(uint8_t*)0x7fff001fef06 = v2144;
    *(uint8_t*)0x7fff001fef05 = v2145;
    *(uint8_t*)0x7fff001fef04 = v2146;
    *(uint8_t*)0x7fff001fef03 = v2147;
    *(uint8_t*)0x7fff001fef02 = v2148;
    *(uint8_t*)0x7fff001fef01 = v2149;
    *(uint8_t*)0x7fff001feeff = v11151;
    *(uint8_t*)0x7fff001feefe = v11152;
    *(uint8_t*)0x7fff001feefd = v11153;
    *(uint8_t*)0x7fff001feefc = v11154;
    *(uint8_t*)0x7fff001feefb = v11155;
    *(uint8_t*)0x7fff001feefa = v11156;
    *(uint8_t*)0x7fff001feef9 = v11157;
    *(uint128_t*)0x7fff001feef8 = v12756;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t697;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v11140;
    *(uint8_t*)0x7fff001feed6 = v11141;
    *(uint8_t*)0x7fff001feed5 = v11142;
    *(uint8_t*)0x7fff001feed4 = v11143;
    *(uint8_t*)0x7fff001feed3 = v11144;
    *(uint8_t*)0x7fff001feed2 = v11145;
    *(uint8_t*)0x7fff001feed1 = v11146;
    *(uint8_t*)0x7fff001feecf = v11129;
    *(uint8_t*)0x7fff001feece = v11130;
    *(uint8_t*)0x7fff001feecd = v11131;
    *(uint8_t*)0x7fff001feecc = v11132;
    *(uint8_t*)0x7fff001feecb = v11133;
    *(uint8_t*)0x7fff001feeca = v11134;
    *(uint8_t*)0x7fff001feec9 = v11135;
    *(uint128_t*)0x7fff001feec8 = v12847;

    // 0x1421f69e4: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feecf = t698;
    *(uint8_t*)0x7fff001feece = t699;
    *(uint8_t*)0x7fff001feecd = t700;
    *(uint8_t*)0x7fff001feecc = t701;
    *(uint8_t*)0x7fff001feecb = t702;
    *(uint8_t*)0x7fff001feeca = t703;
    *(uint8_t*)0x7fff001feec9 = t704;
    *(uint64_t*)0x7fff001feec8 = v12902;

    // 0x1421f69f5: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff06f = t705;
    *(uint8_t*)0x7fff001ff06e = t706;
    *(uint8_t*)0x7fff001ff06d = t707;
    *(uint8_t*)0x7fff001ff06c = t708;
    *(uint8_t*)0x7fff001ff06b = t709;
    *(uint8_t*)0x7fff001ff06a = t710;
    *(uint8_t*)0x7fff001ff069 = t711;
    *(uint64_t*)0x7fff001ff068 = v12923;

    // 0x141755693: push rbp
    *(uint8_t*)0x7fff001feeb7 = t712;
    *(uint8_t*)0x7fff001feeb6 = t713;
    *(uint8_t*)0x7fff001feeb5 = t714;
    *(uint8_t*)0x7fff001feeb4 = t715;
    *(uint8_t*)0x7fff001feeb3 = t716;
    *(uint8_t*)0x7fff001feeb2 = t717;
    *(uint8_t*)0x7fff001feeb1 = t718;
    *(uint64_t*)0x7fff001feeb0 = v12063;

    // 0x1417556ae: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v12986;

    // 0x14175575f: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fee70 = v13089;

    // 0x141755785: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fee68 = v13145;

    // 0x1417557d7: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417557fb: cmp rbx, rcx
    *(bytes<0>*)<sym> = t719;

    // 0x141755801: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v13365;

    // 0x141755814: cmp rbx, rcx
    *(bytes<0>*)<sym> = t720;

    // 0x14175582a: cmp rbx, rcx
    *(bytes<0>*)<sym> = t721;

    // 0x141755831: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fee40 = v13416;

    // 0x141755841: cmp rbx, rcx
    *(bytes<0>*)<sym> = t722;

    // 0x141755847: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v13446;

    // 0x141755864: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v12984;

    // 0x141755877: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee98 = v13397;

    // 0x141755882: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee97 = t723;
    *(uint8_t*)0x7fff001fee96 = t724;
    *(uint8_t*)0x7fff001fee95 = t725;
    *(uint8_t*)0x7fff001fee94 = t726;
    *(uint8_t*)0x7fff001fee93 = t727;
    *(uint8_t*)0x7fff001fee92 = t728;
    *(uint8_t*)0x7fff001fee91 = t729;
    *(uint64_t*)0x7fff001fee90 = v13540;

    // 0x1417558a6: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fee60 = v13346;

    // 0x1417558be: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fee3f = t730;
    *(uint8_t*)0x7fff001fee3e = t731;
    *(uint8_t*)0x7fff001fee3d = t732;
    *(uint8_t*)0x7fff001fee3c = t733;
    *(uint8_t*)0x7fff001fee3b = t734;
    *(uint8_t*)0x7fff001fee3a = t735;
    *(uint8_t*)0x7fff001fee39 = t736;
    *(uint64_t*)0x7fff001fee38 = v13637;

    // 0x1417558cf: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fee37 = t737;
    *(uint8_t*)0x7fff001fee36 = t738;
    *(uint8_t*)0x7fff001fee35 = t739;
    *(uint8_t*)0x7fff001fee34 = t740;
    *(uint8_t*)0x7fff001fee33 = t741;
    *(uint8_t*)0x7fff001fee32 = t742;
    *(uint8_t*)0x7fff001fee31 = t743;
    *(uint64_t*)0x7fff001fee30 = v12999;

    // 0x141755941: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fedaf = t744;
    *(uint8_t*)0x7fff001fedae = t745;
    *(uint8_t*)0x7fff001fedad = t746;
    *(uint8_t*)0x7fff001fedac = t747;
    *(uint8_t*)0x7fff001fedab = t748;
    *(uint8_t*)0x7fff001fedaa = t749;
    *(uint8_t*)0x7fff001feda9 = t750;
    *(uint64_t*)0x7fff001feda8 = v13803;

    // 0x141755954: cmp rbx, rdx
    *(bytes<0>*)<sym> = t751;

    // 0x14175595b: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001feea0 = v13839;

    // 0x141755982: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee87 = t752;
    *(uint8_t*)0x7fff001fee86 = t753;
    *(uint8_t*)0x7fff001fee85 = t754;
    *(uint8_t*)0x7fff001fee84 = t755;
    *(uint8_t*)0x7fff001fee83 = t756;
    *(uint8_t*)0x7fff001fee82 = t757;
    *(uint8_t*)0x7fff001fee81 = t758;
    *(uint64_t*)0x7fff001fee80 = v13887;

    // 0x1417559a0: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001feea8 = v13919;

    // 0x1417559e1: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v12879;

    // 0x141755a2c: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001feea8 = v14107;

    // 0x141755a39: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee87 = t759;
    *(uint8_t*)0x7fff001fee86 = t760;
    *(uint8_t*)0x7fff001fee85 = t761;
    *(uint8_t*)0x7fff001fee84 = t762;
    *(uint8_t*)0x7fff001fee83 = t763;
    *(uint8_t*)0x7fff001fee82 = t764;
    *(uint8_t*)0x7fff001fee81 = t765;
    *(uint64_t*)0x7fff001fee80 = v14124;

    // 0x141755a58: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee88 = v14150;

    // 0x141755a77: cmp rdi, rsi
    *(bytes<0>*)<sym> = v13986;

    // 0x141755a89: cmp rbx, rsi
    *(bytes<0>*)<sym> = v14056;

    // 0x141755aa4: cmp r14, qword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = v14168;

    // 0x141755abb: cmp r14, rdx
    *(bytes<0>*)<sym> = v14168;

    // 0x141755ac8: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v14372;

    // 0x141755b2a: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fedd7 = t766;
    *(uint8_t*)0x7fff001fedd6 = t767;
    *(uint8_t*)0x7fff001fedd5 = t768;
    *(uint8_t*)0x7fff001fedd4 = t769;
    *(uint8_t*)0x7fff001fedd3 = t770;
    *(uint8_t*)0x7fff001fedd2 = t771;
    *(uint8_t*)0x7fff001fedd1 = t772;
    *(uint64_t*)0x7fff001fedd0 = v14481;

    // 0x141755bf4: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v14508;

    // 0x141755c6d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb083535961f1ffb7;

    // 0x141755c74: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001feeaf = t773;
    *(uint8_t*)0x7fff001feeae = t774;
    *(uint8_t*)0x7fff001feead = t775;
    *(uint8_t*)0x7fff001feeac = t776;
    *(uint8_t*)0x7fff001feeab = t777;
    *(uint8_t*)0x7fff001feeaa = t778;
    *(uint8_t*)0x7fff001feea9 = t779;
    *(uint64_t*)0x7fff001feea8 = v14861;

    // 0x141755c82: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee8f = t780;
    *(uint8_t*)0x7fff001fee8e = t781;
    *(uint8_t*)0x7fff001fee8d = t782;
    *(uint8_t*)0x7fff001fee8c = t783;
    *(uint8_t*)0x7fff001fee8b = t784;
    *(uint8_t*)0x7fff001fee8a = t785;
    *(uint8_t*)0x7fff001fee89 = t786;
    *(uint64_t*)0x7fff001fee88 = v14876;

    // 0x141755c93: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001fee28 = v14891;

    // 0x141755ca2: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fedcf = t787;
    *(uint8_t*)0x7fff001fedce = t788;
    *(uint8_t*)0x7fff001fedcd = t789;
    *(uint8_t*)0x7fff001fedcc = t790;
    *(uint8_t*)0x7fff001fedcb = t791;
    *(uint8_t*)0x7fff001fedca = t792;
    *(uint8_t*)0x7fff001fedc9 = t793;
    *(uint64_t*)0x7fff001fedc8 = v14904;

    // 0x141755cb1: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fedc7 = t794;
    *(uint8_t*)0x7fff001fedc6 = t795;
    *(uint8_t*)0x7fff001fedc5 = t796;
    *(uint8_t*)0x7fff001fedc4 = t797;
    *(uint8_t*)0x7fff001fedc3 = t798;
    *(uint8_t*)0x7fff001fedc2 = t799;
    *(uint8_t*)0x7fff001fedc1 = t800;
    *(uint64_t*)0x7fff001fedc0 = v14917;

    // 0x141755cc0: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14930;

    // 0x141755ccf: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint64_t*)0x7fff001fee78 = v14943;

    // 0x141755cdb: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fedbf = t801;
    *(uint8_t*)0x7fff001fedbe = t802;
    *(uint8_t*)0x7fff001fedbd = t803;
    *(uint8_t*)0x7fff001fedbc = t804;
    *(uint8_t*)0x7fff001fedbb = t805;
    *(uint8_t*)0x7fff001fedba = t806;
    *(uint8_t*)0x7fff001fedb9 = t807;
    *(uint64_t*)0x7fff001fedb8 = v14956;

    // 0x141755cf4: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xee;
    *(uint64_t*)0x7fff001fee18 = v14973;

    // 0x141755d89: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee90 = v15134;

    // 0x141755d9a: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x7f;
    *(uint8_t*)0x7fff001fee3c = 0xff;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x1f;
    *(uint8_t*)0x7fff001fee39 = 0xee;
    *(uint64_t*)0x7fff001fee38 = v15058;

    // 0x141755dd0: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fee48 = v15218;

    // 0x141755e10: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fee57 = 0x5b;
    *(uint8_t*)0x7fff001fee56 = 0xd6;
    *(uint8_t*)0x7fff001fee55 = 0x81;
    *(uint8_t*)0x7fff001fee54 = 0x5;
    *(uint64_t*)0x7fff001fee50 = v15298;

    // 0x141755e23: and ecx, r10d
    *(bytes<0>*)<sym> = t808;

    // 0x141755e29: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001feddf = t809;
    *(uint8_t*)0x7fff001fedde = t810;
    *(uint8_t*)0x7fff001feddd = t811;
    *(uint8_t*)0x7fff001feddc = t812;
    *(uint8_t*)0x7fff001feddb = t813;
    *(uint8_t*)0x7fff001fedda = t814;
    *(uint8_t*)0x7fff001fedd9 = t815;
    *(uint64_t*)0x7fff001fedd8 = v15342;

    // 0x141755e5d: and esi, r10d
    *(bytes<0>*)<sym> = t808;

    // 0x141755e60: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fee67 = t816;
    *(uint8_t*)0x7fff001fee66 = t817;
    *(uint8_t*)0x7fff001fee65 = t818;
    *(uint8_t*)0x7fff001fee64 = t819;
    *(uint8_t*)0x7fff001fee63 = t820;
    *(uint8_t*)0x7fff001fee62 = t821;
    *(uint8_t*)0x7fff001fee61 = t822;
    *(uint64_t*)0x7fff001fee60 = v15407;

    // 0x141755e6f: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fee6f = 0x6;
    *(uint8_t*)0x7fff001fee6e = 0x35;
    *(uint8_t*)0x7fff001fee6d = 0x9f;
    *(uint8_t*)0x7fff001fee6c = 0x26;
    *(uint8_t*)0x7fff001fee6b = 0x6d;
    *(uint8_t*)0x7fff001fee6a = 0xf5;
    *(uint8_t*)0x7fff001fee69 = 0x4a;
    *(uint64_t*)0x7fff001fee68 = v15436;

    // 0x141755f81: mov eax, r15d
    *(bytes<0>*)<sym> = t823;

    // 0x141755f8b: and eax, edi
    *(bytes<0>*)<sym> = t824;

    // 0x141755f8d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fee77 = t825;
    *(uint8_t*)0x7fff001fee76 = t826;
    *(uint8_t*)0x7fff001fee75 = t827;
    *(uint8_t*)0x7fff001fee74 = t828;
    *(uint8_t*)0x7fff001fee73 = t829;
    *(uint8_t*)0x7fff001fee72 = t830;
    *(uint8_t*)0x7fff001fee71 = t831;
    *(uint64_t*)0x7fff001fee70 = v15773;

    // 0x141755fd6: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v15861;

    // 0x141755fe4: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fee47 = 0xfd;
    *(uint8_t*)0x7fff001fee46 = 0x26;
    *(uint8_t*)0x7fff001fee45 = 0x98;
    *(uint8_t*)0x7fff001fee44 = 0xb5;
    *(uint8_t*)0x7fff001fee43 = 0x59;
    *(uint8_t*)0x7fff001fee42 = 0x3b;
    *(uint8_t*)0x7fff001fee41 = 0x84;
    *(uint64_t*)0x7fff001fee40 = v15892;

    // 0x1417560ed: mov ebx, r10d
    *(bytes<0>*)<sym> = t832;

    // 0x14175610a: movzx ebx, bl
    *(bytes<0>*)<sym> = t833;
    *(bytes<0>*)<sym> = t834;

    // 0x141756150: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fede7 = 0x49;
    *(uint8_t*)0x7fff001fede6 = 0xb9;
    *(uint8_t*)0x7fff001fede5 = 0x44;
    *(uint8_t*)0x7fff001fede4 = 0x60;
    *(uint8_t*)0x7fff001fede3 = 0xe7;
    *(uint8_t*)0x7fff001fede2 = 0x4c;
    *(uint8_t*)0x7fff001fede1 = 0x80;
    *(uint64_t*)0x7fff001fede0 = v16314;

    // 0x141756191: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001feea7 = t835;
    *(uint8_t*)0x7fff001feea6 = t836;
    *(uint8_t*)0x7fff001feea5 = t837;
    *(uint8_t*)0x7fff001feea4 = t838;
    *(uint8_t*)0x7fff001feea3 = t839;
    *(uint8_t*)0x7fff001feea2 = t840;
    *(uint8_t*)0x7fff001feea1 = t841;
    *(uint64_t*)0x7fff001feea0 = v16408;

    // 0x141756198: mov ecx, esi
    *(bytes<0>*)<sym> = t842;

    // 0x1417561d8: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v16486;

    // 0x141756235: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fedef = t843;
    *(uint8_t*)0x7fff001fedee = t844;
    *(uint8_t*)0x7fff001feded = t845;
    *(uint8_t*)0x7fff001fedec = t846;
    *(uint8_t*)0x7fff001fedeb = t847;
    *(uint8_t*)0x7fff001fedea = t848;
    *(uint8_t*)0x7fff001fede9 = t849;
    *(uint64_t*)0x7fff001fede8 = v16239;

    // 0x141756246: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v16396;

    // 0x141756254: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fee2f = t850;
    *(uint8_t*)0x7fff001fee2e = t851;
    *(uint8_t*)0x7fff001fee2d = t852;
    *(uint8_t*)0x7fff001fee2c = t853;
    *(uint8_t*)0x7fff001fee2b = t854;
    *(uint8_t*)0x7fff001fee2a = t855;
    *(uint8_t*)0x7fff001fee29 = t856;
    *(uint64_t*)0x7fff001fee28 = v16691;

    // 0x141756275: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fee4f = t857;
    *(uint8_t*)0x7fff001fee4e = t858;
    *(uint8_t*)0x7fff001fee4d = t859;
    *(uint8_t*)0x7fff001fee4c = t860;
    *(uint8_t*)0x7fff001fee4b = t861;
    *(uint8_t*)0x7fff001fee4a = t862;
    *(uint8_t*)0x7fff001fee49 = t863;
    *(uint64_t*)0x7fff001fee48 = v16745;

    // 0x1417562a1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee8f = t864;
    *(uint8_t*)0x7fff001fee8e = t865;
    *(uint8_t*)0x7fff001fee8d = t866;
    *(uint8_t*)0x7fff001fee8c = t867;
    *(uint8_t*)0x7fff001fee8b = t868;
    *(uint8_t*)0x7fff001fee8a = t869;
    *(uint8_t*)0x7fff001fee89 = t870;
    *(uint64_t*)0x7fff001fee88 = v16827;

    // 0x1417562ef: cmp eax, esi
    *(bytes<0>*)<sym> = 0xffe011c0;

    // 0x1417562f7: cmp r13d, esi
    *(bytes<0>*)<sym> = 0xffe011c0;

    // 0x1417562fd: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint32_t*)0x7fff001fee78 = 0x0;

    // 0x141756326: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint32_t*)0x7fff001fee50 = 0x0;

    // 0x141756336: cmp edx, esi
    *(bytes<0>*)<sym> = 0xffe00800;

    // 0x14175633b: mov dword ptr [rbp - 0x8c], r11d
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x141756347: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x1ff800;

    // 0x14175635a: cmp edi, esi
    *(bytes<0>*)<sym> = 0xffe00800;

    // 0x141756372: mov qword ptr [rdi + rsi], r12
    *(uint8_t*)0x7fff001fed8f = t871;
    *(uint8_t*)0x7fff001fed8e = t872;
    *(uint8_t*)0x7fff001fed8d = t873;
    *(uint8_t*)0x7fff001fed8c = t874;
    *(uint8_t*)0x7fff001fed8b = t875;
    *(uint8_t*)0x7fff001fed8a = t876;
    *(uint8_t*)0x7fff001fed89 = t877;
    *(uint64_t*)0x7fff001fed88 = v17153;

    // 0x141756381: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x800;

    // 0x1417563de: cmp dword ptr [rbp - 0x60], edi
    *(bytes<0>*)<sym> = 0xffffffe1;

    // 0x1417563f0: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x1f;

    // 0x141756401: cmp r8d, edi
    *(bytes<0>*)<sym> = 0xffffffe1;

    // 0x14175640f: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001feecf = t878;
    *(uint8_t*)0x7fff001feece = t879;
    *(uint8_t*)0x7fff001feecd = t880;
    *(uint8_t*)0x7fff001feecc = t881;
    *(uint8_t*)0x7fff001feecb = t882;
    *(uint8_t*)0x7fff001feeca = t883;
    *(uint8_t*)0x7fff001feec9 = t884;
    *(uint64_t*)0x7fff001feec8 = v17394;

    // 0x14175641a: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001feed7 = t885;
    *(uint8_t*)0x7fff001feed6 = t886;
    *(uint8_t*)0x7fff001feed5 = t887;
    *(uint8_t*)0x7fff001feed4 = t888;
    *(uint8_t*)0x7fff001feed3 = t889;
    *(uint8_t*)0x7fff001feed2 = t890;
    *(uint8_t*)0x7fff001feed1 = t891;
    *(uint64_t*)0x7fff001feed0 = v17407;

    // 0x141756423: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001feeff = t892;
    *(uint8_t*)0x7fff001feefe = t893;
    *(uint8_t*)0x7fff001feefd = t894;
    *(uint8_t*)0x7fff001feefc = t895;
    *(uint8_t*)0x7fff001feefb = t896;
    *(uint8_t*)0x7fff001feefa = t897;
    *(uint8_t*)0x7fff001feef9 = t898;
    *(uint64_t*)0x7fff001feef8 = v17420;

    // 0x141756438: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x1fffe1;

    // 0x141756466: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee87 = t899;
    *(uint8_t*)0x7fff001fee86 = t900;
    *(uint8_t*)0x7fff001fee85 = t901;
    *(uint8_t*)0x7fff001fee84 = t902;
    *(uint8_t*)0x7fff001fee83 = t903;
    *(uint8_t*)0x7fff001fee82 = t904;
    *(uint8_t*)0x7fff001fee81 = t905;
    *(uint64_t*)0x7fff001fee80 = v17520;

    // 0x14175651e: mov qword ptr [r12 + 0xe8], rbx
    *(uint8_t*)0x7fff001fefb7 = t906;
    *(uint8_t*)0x7fff001fefb6 = t907;
    *(uint8_t*)0x7fff001fefb5 = t908;
    *(uint8_t*)0x7fff001fefb4 = t909;
    *(uint8_t*)0x7fff001fefb3 = t910;
    *(uint8_t*)0x7fff001fefb2 = t911;
    *(uint8_t*)0x7fff001fefb1 = t912;
    *(uint64_t*)0x7fff001fefb0 = v17691;

    // 0x141756539: movzx ebx, bl
    *(bytes<0>*)<sym> = t913;
    *(bytes<0>*)<sym> = t914;

    // 0x14175653c: and ebx, 1
    *(bytes<0>*)<sym> = t915;

    // 0x141756561: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v17772;

    // 0x141756584: mov qword ptr [r12 + 0x100], r10
    *(uint8_t*)0x7fff001fefcf = t916;
    *(uint8_t*)0x7fff001fefce = t917;
    *(uint8_t*)0x7fff001fefcd = t918;
    *(uint8_t*)0x7fff001fefcc = t919;
    *(uint8_t*)0x7fff001fefcb = t920;
    *(uint8_t*)0x7fff001fefca = t921;
    *(uint8_t*)0x7fff001fefc9 = t922;
    *(uint64_t*)0x7fff001fefc8 = v17814;

    // 0x1417565d2: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001ff03f = t923;
    *(uint8_t*)0x7fff001ff03e = t924;
    *(uint8_t*)0x7fff001ff03d = t925;
    *(uint8_t*)0x7fff001ff03c = t926;
    *(uint8_t*)0x7fff001ff03b = t927;
    *(uint8_t*)0x7fff001ff03a = t928;
    *(uint8_t*)0x7fff001ff039 = t929;
    *(uint64_t*)0x7fff001ff038 = v17921;

    // 0x14175660d: mov qword ptr [r12 + 0x198], r8
    *(uint8_t*)0x7fff001ff067 = t930;
    *(uint8_t*)0x7fff001ff066 = t931;
    *(uint8_t*)0x7fff001ff065 = t932;
    *(uint8_t*)0x7fff001ff064 = t933;
    *(uint8_t*)0x7fff001ff063 = t934;
    *(uint8_t*)0x7fff001ff062 = t935;
    *(uint8_t*)0x7fff001ff061 = t936;
    *(uint64_t*)0x7fff001ff060 = v17990;

    // 0x141756627: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff06f = t937;
    *(uint8_t*)0x7fff001ff06e = t938;
    *(uint8_t*)0x7fff001ff06d = t939;
    *(uint8_t*)0x7fff001ff06c = t940;
    *(uint8_t*)0x7fff001ff06b = t941;
    *(uint8_t*)0x7fff001ff06a = t942;
    *(uint8_t*)0x7fff001ff069 = t943;
    *(uint64_t*)0x7fff001ff068 = v18019;

    // 0x1403ec95a: call 0x14038d18e
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x1;
    *(uint8_t*)0x7fff001feec3 = 0x40;
    *(uint8_t*)0x7fff001feec2 = 0x3e;
    *(uint8_t*)0x7fff001feec1 = 0xc9;
    *(uint64_t*)0x7fff001feec0 = 0x1403ec95f;
```
