# Devirtualized pseudocode — chain driver_14040753a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040753a` |
| seed | `0x83f8618f23e99ffb` |
| insns_emulated | `4000` |
| expected_insns | `4208` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1412f102a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3633 |
| raw mem_writes | 2771 |
| stmts after lifting | 6404 |
| constant-only writes before fold | 3989 |
| constant-only writes after fold  | 3989 |
| byte-stores coalesced | 295 |
| stmts killed by DCE | 3079 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feba0
   rip = 0x1412f102e
```

## CSE common sub-expressions

```
    t1 = (v9428 ^ v9424)
    t2 = (v9430 * v9424)
    t3 = (v9441 >> 0x3c)
    t4 = (v9450 >> 0x20)
    t5 = (v9452 >> (zext<64>(extract<7:0>(v9443)) & 0x3f))
    t6 = (v9459 ^ v9437)
    t7 = (v9484 * v9424)
    t8 = (v9497 ^ v9495)
    t9 = (v9499 * v9495)
   t10 = (v9510 >> 0x3c)
   t11 = (v9519 >> 0x20)
   t12 = (v9521 >> (zext<64>(extract<7:0>(v9512)) & 0x3f))
   t13 = (v9528 ^ v9506)
   t14 = (v9535 * v9495)
   t15 = (v9542 ^ v9491)
   t16 = (v9553 ^ v9546)
   t17 = (v9564 ^ v9562)
   t18 = (v9566 * v9562)
   t19 = (v9577 >> 0x3c)
   t20 = (v9586 >> 0x20)
   t21 = (v9588 >> (zext<64>(extract<7:0>(v9579)) & 0x3f))
   t22 = (v9595 ^ v9573)
   t23 = (v9602 * v9562)
   t24 = (v9609 ^ v9491)
   t25 = (v9622 ^ v9620)
   t26 = (v9626 * v9620)
   t27 = (v9637 >> 0x3c)
   t28 = (v9646 >> 0x20)
   t29 = (v9648 >> (zext<64>(extract<7:0>(v9639)) & 0x3f))
   t30 = (v9662 ^ v9613)
   t31 = (v9664 | v9555)
   t32 = (v9655 ^ v9633)
   t33 = (v9678 * v9620)
   t34 = (v9685 ^ v9491)
   t35 = (v9696 ^ v9689)
   t36 = (v9698 | v9671)
   t37 = concat(0x0, ((v9829 == 1) ? 0x1 : 0x0))
   t38 = (v9835 ^ v9833)
   t39 = (v9837 * v9833)
   t40 = (v9848 >> 0x3c)
   t41 = (v9857 >> 0x20)
   t42 = (v9859 >> (zext<64>(extract<7:0>(v9850)) & 0x3f))
   t43 = (v9866 ^ v9844)
   t44 = (v9879 * v9833)
   t45 = (v9886 ^ v9491)
   t46 = (v9982 + v9974)
   t47 = (v10060 * v10052)
   t48 = (v10287 - v10265)
   t49 = (v10305 + v10303)
   t50 = concat(extract<63:8>(v10303), 0x1)
   t51 = concat(extract<63:8>(v10269), 0x0)
   t52 = (v10812 - v10806)
   t53 = (v11021 * v11017)
   t54 = (v11027 * v11019)
   t55 = (v11019 * v11038)
   t56 = (v11278 * v3410)
   t57 = (v11677 * v3449)
   t58 = (v12047 - v11861)
   t59 = (v12065 + v11837)
   t60 = (v12643 * v12645)
   t61 = (v12645 - v12667)
   t62 = -(v12683)
   t63 = (v12651 - v12683)
   t64 = (v12743 - v12739)
   t65 = (v12771 + v12739)
   t66 = (v13076 + v13074)
   t67 = (v13765 ^ v13763)
   t68 = (v13769 * v13763)
   t69 = (v13780 >> 0x3c)
   t70 = (v13789 >> 0x20)
   t71 = (v13791 >> (zext<64>(extract<7:0>(v13782)) & 0x3f))
   t72 = (v13798 ^ v13776)
   t73 = (v13805 * v13763)
   t74 = (v13818 ^ v13816)
   t75 = (v13822 * v13816)
   t76 = (v13833 >> 0x3c)
   t77 = (v13842 >> 0x20)
   t78 = (v13844 >> (zext<64>(extract<7:0>(v13835)) & 0x3f))
   t79 = (v13851 ^ v13829)
   t80 = (v13858 * v13816)
   t81 = (v13812 ^ v13865)
   t82 = concat(0x0, ((v13913 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v13917)
   t84 = (v13929 ^ v13927)
   t85 = (v13942 * v13927)
   t86 = (v13953 >> 0x3c)
   t87 = (v13962 >> 0x20)
   t88 = (v13964 >> (zext<64>(extract<7:0>(v13955)) & 0x3f))
   t89 = (v13971 ^ v13949)
   t90 = (v13978 * v13927)
   t91 = (v13985 ^ v13865)
   t92 = concat(0x0, ((v14022 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v14026)
   t94 = (v14038 ^ v14036)
   t95 = (v14040 * v14036)
   t96 = (v14051 >> 0x3c)
   t97 = (v14060 >> 0x20)
   t98 = (v14062 >> (zext<64>(extract<7:0>(v14053)) & 0x3f))
   t99 = (v14069 ^ v14047)
  t100 = (v14076 * v14036)
  t101 = zext<?>(v14089)
  t102 = (v14083 ^ v13865)
  t103 = concat(0x0, ((v14119 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v14123)
  t105 = zext<?>(v14172)
  t106 = zext<?>(v14191)
  t107 = (v13448 * v14192)
  t108 = (v14164 + v14199)
  t109 = zext<?>(v14887)
  t110 = (v14620 * v14888)
  t111 = (v14895 + v14628)
  t112 = (v14969 * v14888)
  t113 = (v14987 + v14979)
  t114 = (v15005 >> 0x23)
  t115 = (v15003 + 0x18)
  t116 = (v15014 & v14926)
  t117 = zext<?>(v15037)
  t118 = (v15038 << 0x23)
  t119 = (v15046 | v15022)
  t120 = (v14965 - v15053)
  t121 = (v15053 - v15060)
  t122 = (v15093 + v15115)
  t123 = (v15119 & v14926)
  t124 = (v15115 >> 0x23)
  t125 = zext<?>(v15537)
  t126 = zext<?>(v15565)
  t127 = (v15503 & v15494)
  t128 = zext<?>(v15589)
  t129 = (v15590 << 0x23)
  t130 = (v15598 | v15574)
  t131 = (v15614 ^ v15612)
  t132 = (v15616 * v15612)
  t133 = (v15627 >> 0x3c)
  t134 = (v15636 >> 0x20)
  t135 = (v15638 >> (zext<64>(extract<7:0>(v15629)) & 0x3f))
  t136 = (v15645 ^ v15623)
  t137 = (v15663 ^ v15661)
  t138 = (v15667 * v15661)
  t139 = (v15678 >> 0x3c)
  t140 = (v15687 >> 0x20)
  t141 = (v15689 >> (zext<64>(extract<7:0>(v15680)) & 0x3f))
  t142 = (v15659 * v15612)
  t143 = (v15696 ^ v15674)
  t144 = (v15707 * v15661)
  t145 = (v15714 ^ v15703)
  t146 = concat(0x0, ((v15740 == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v15744)
  t148 = (v15756 ^ v15754)
  t149 = (v15769 * v15754)
  t150 = (v15780 >> 0x3c)
  t151 = (v15789 >> 0x20)
  t152 = (v15791 >> (zext<64>(extract<7:0>(v15782)) & 0x3f))
  t153 = (v15798 ^ v15776)
  t154 = (v15805 * v15754)
  t155 = (v15812 ^ v15703)
  t156 = concat(0x0, ((v15851 == 1) ? 0x1 : 0x0))
  t157 = (v15870 ^ v15868)
  t158 = (v15872 * v15868)
  t159 = (v15883 >> 0x3c)
  t160 = (v15892 >> 0x20)
  t161 = (v15894 >> (zext<64>(extract<7:0>(v15885)) & 0x3f))
  t162 = (v15901 ^ v15879)
  t163 = (v15908 * v15868)
  t164 = zext<?>(v15919)
  t165 = (v15915 ^ v15823)
  t166 = concat(0x0, ((v15942 == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v15955)
  t168 = zext<?>(v15976)
  t169 = (v15984 * v15977)
  t170 = (v15986 + v15085)
  t171 = zext<?>(v16423)
  t172 = (v16025 * v16424)
  t173 = (v16395 + v16442)
  t174 = (v16489 ^ v16485)
  t175 = (v16491 * v16485)
  t176 = (v16502 >> 0x3c)
  t177 = (v16511 >> 0x20)
  t178 = (v16513 >> (zext<64>(extract<7:0>(v16504)) & 0x3f))
  t179 = (v16529 ^ v16527)
  t180 = (v16531 * v16527)
  t181 = (v16542 >> 0x3c)
  t182 = (v16551 >> 0x20)
  t183 = (v16553 >> (zext<64>(extract<7:0>(v16544)) & 0x3f))
  t184 = (v16520 ^ v16498)
  t185 = (v16567 * v16485)
  t186 = (v16560 ^ v16538)
  t187 = (v16578 * v16527)
  t188 = (v16585 ^ v16574)
  t189 = (v16596 ^ v16589)
  t190 = (v16607 ^ v16605)
  t191 = (v16609 * v16605)
  t192 = (v16620 >> 0x3c)
  t193 = (v16629 >> 0x20)
  t194 = (v16631 >> (zext<64>(extract<7:0>(v16622)) & 0x3f))
  t195 = (v16638 ^ v16616)
  t196 = (v16645 * v16605)
  t197 = (v16652 ^ v16574)
  t198 = (v16663 ^ v16656)
  t199 = (v16665 | v16598)
  t200 = concat(0x0, ((v16690 == 1) ? 0x1 : 0x0))
  t201 = (v16487 ^ v16694)
  t202 = (v16696 * v16694)
  t203 = (v16707 >> 0x3c)
  t204 = (v16716 >> 0x20)
  t205 = (v16718 >> (zext<64>(extract<7:0>(v16709)) & 0x3f))
  t206 = (v16725 ^ v16703)
  t207 = (v16732 * v16694)
  t208 = (v16739 ^ v16574)
  t209 = concat(0x0, ((v16758 == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v16779)
  t211 = (v16477 * v16787)
  t212 = (v16826 - v16822)
  t213 = (v16842 + v16834)
  t214 = (v16814 * v16852)
  t215 = (v16844 + v16854)
  t216 = (v16868 + v16822)
  t217 = (v16950 * v16852)
  t218 = (v16923 * v16787)
  t219 = (v16979 - v16962)
  t220 = (v16995 + v16987)
  t221 = (v16997 + v16958)
  t222 = (v17013 + v16962)
  t223 = (v17343 ^ v17341)
  t224 = (v17345 * v17341)
  t225 = (v17356 >> 0x3c)
  t226 = (v17365 >> 0x20)
  t227 = (v17367 >> (zext<64>(extract<7:0>(v17358)) & 0x3f))
  t228 = (v17374 ^ v17352)
  t229 = (v17392 ^ v17388)
  t230 = (v17394 * v17388)
  t231 = (v17405 >> 0x3c)
  t232 = (v17414 >> 0x20)
  t233 = (v17416 >> (zext<64>(extract<7:0>(v17407)) & 0x3f))
  t234 = (v17381 * v17341)
  t235 = (v17430 ^ v16574)
  t236 = (v17423 ^ v17401)
  t237 = (v17454 * v17388)
  t238 = (v17467 ^ v17465)
  t239 = (v17469 * v17465)
  t240 = (v17480 >> 0x3c)
  t241 = (v17489 >> 0x20)
  t242 = (v17491 >> (zext<64>(extract<7:0>(v17482)) & 0x3f))
  t243 = (v17498 ^ v17476)
  t244 = (v17505 * v17465)
  t245 = (v17461 ^ v17512)
  t246 = (v17525 ^ v17523)
  t247 = (v17529 * v17523)
  t248 = (v17540 >> 0x3c)
  t249 = (v17549 >> 0x20)
  t250 = (v17551 >> (zext<64>(extract<7:0>(v17542)) & 0x3f))
  t251 = (v17565 ^ v17516)
  t252 = (v17558 ^ v17536)
  t253 = (v17574 * v17523)
  t254 = (v17581 ^ v17512)
  t255 = (v17592 ^ v17585)
  t256 = (v17601 + v17441)
  t257 = (v17594 | v17567)
  t258 = concat(0x0, ((v17623 == 1) ? 0x1 : 0x0))
  t259 = (v17527 ^ v17627)
  t260 = (v17629 * v17627)
  t261 = (v17640 >> 0x3c)
  t262 = (v17649 >> 0x20)
  t263 = (v17651 >> (zext<64>(extract<7:0>(v17642)) & 0x3f))
  t264 = (v17658 ^ v17636)
  t265 = (v17665 * v17627)
  t266 = (v17672 ^ v17512)
  t267 = concat(0x0, ((v17691 == 1) ? 0x1 : 0x0))
  t268 = zext<?>(v17697)
  t269 = (v17820 | v17705)
  t270 = (v17603 * v17822)
  t271 = (v17864 - v17840)
  t272 = (v18182 - v18174)
  t273 = (v18192 + v18184)
  t274 = (v18303 - v18295)
  t275 = (v18313 + v18305)
  t276 = (v18325 ^ v18323)
  t277 = (v18327 * v18323)
  t278 = (v18338 >> 0x3c)
  t279 = (v18347 >> 0x20)
  t280 = (v18349 >> (zext<64>(extract<7:0>(v18340)) & 0x3f))
  t281 = (v18356 ^ v18334)
  t282 = (v18363 * v18323)
  t283 = (v18370 ^ v15703)
  t284 = (v18418 - v18416)
  t285 = (v18468 + v18420)
  t286 = (v18531 - v18295)
  t287 = (v18557 + v18549)
  t288 = (v18569 ^ v18567)
  t289 = (v18571 * v18567)
  t290 = (v18582 >> 0x3c)
  t291 = (v18591 >> 0x20)
  t292 = (v18593 >> (zext<64>(extract<7:0>(v18584)) & 0x3f))
  t293 = (v18600 ^ v18578)
  t294 = (v18607 * v18567)
  t295 = (v18614 ^ v13865)
  t296 = (v18660 - v18295)
  t297 = (v18694 + v18686)
  t298 = (v18773 - v18295)
  t299 = (v18839 + v18831)
  t300 = (v18416 + v14291)
  t301 = (v19465 * v19467)
  t302 = (v19469 - v19458)
  t303 = (v19473 * v17822)
  t304 = (v19481 + v19458)
  t305 = (v19467 - v19485)
  t306 = -(v19525)
  t307 = (v19597 ^ v19593)
  t308 = (v19599 * v19593)
  t309 = (v19610 >> 0x3c)
  t310 = (v19619 >> 0x20)
  t311 = (v19621 >> (zext<64>(extract<7:0>(v19612)) & 0x3f))
  t312 = (v19628 ^ v19606)
  t313 = (v19646 ^ v19644)
  t314 = (v19648 * v19644)
  t315 = (v19659 >> 0x3c)
  t316 = (v19668 >> 0x20)
  t317 = (v19670 >> (zext<64>(extract<7:0>(v19661)) & 0x3f))
  t318 = (v19642 * v19593)
  t319 = (v19677 ^ v19655)
  t320 = (v19699 * v19644)
  t321 = zext<?>(v19732)
  t322 = zext<?>(v19735)
  t323 = zext<?>(v19743)
  t324 = zext<?>(v19751)
  t325 = zext<?>(v19762)
  t326 = zext<?>(v19824)
  t327 = zext<?>(v19832)
  t328 = zext<?>(v19956)
  t329 = zext<?>(v19964)
  t330 = zext<?>(v20150)
  t331 = zext<?>(v20158)
  t332 = zext<?>(v20580)
  t333 = (v21001 * v20995)
  t334 = (v21003 + v21007)
  t335 = zext<?>(v21430)
  t336 = zext<?>(v21433)
  t337 = zext<?>(v21441)
  t338 = zext<?>(v21551)
  t339 = zext<?>(v21563)
  t340 = (0x8ef79 + (v21655 + v21657))
  t341 = (v21720 * v15665)
  t342 = (v21722 + v21732)
  t343 = (v21785 << 0x23)
  t344 = (v21787 + v15121)
  t345 = (v21804 * v21802)
  t346 = (v21810 + v21806)
  t347 = (v21910 * v21912)
  t348 = (v21940 * v21912)
  t349 = (v22017 * v22013)
  t350 = (v22005 + v22019)
  t351 = (v22031 * v22015)
  t352 = (v22037 * v22015)
  t353 = (v22050 * v22048)
  t354 = (v22185 | v16787)
  t355 = (v22213 * v22161)
  t356 = (v22226 + v22220)
  t357 = (v22244 * v22246)
  t358 = (v22270 * v22246)
  t359 = (v22643 ^ v19684)
  t360 = (v22652 ^ v22645)
  t361 = (v22654 * v22627)
  t362 = (v22707 + v22661)
  t363 = (v22797 ^ v22793)
  t364 = (v22799 * v22793)
  t365 = (v22810 >> 0x3c)
  t366 = (v22819 >> 0x20)
  t367 = (v22821 >> (zext<64>(extract<7:0>(v22812)) & 0x3f))
  t368 = (v22828 ^ v22806)
  t369 = (v22795 ^ v22842)
  t370 = (v22844 * v22842)
  t371 = (v22855 >> 0x3c)
  t372 = (v22864 >> 0x20)
  t373 = (v22866 >> (zext<64>(extract<7:0>(v22857)) & 0x3f))
  t374 = (v22835 * v22793)
  t375 = (v22873 ^ v22851)
  t376 = (v22884 * v22842)
  t377 = (v22891 ^ v22880)
  t378 = (v22902 ^ v22895)
  t379 = (v22904 * v22627)
  t380 = (v23081 + v23073)
  t381 = extract<63:56>(v2048)
  t382 = extract<55:48>(v2048)
  t383 = extract<47:40>(v2048)
  t384 = extract<39:32>(v2048)
  t385 = extract<31:24>(v2048)
  t386 = extract<23:16>(v2048)
  t387 = extract<15:8>(v2048)
  t388 = extract<63:56>(v2050)
  t389 = extract<55:48>(v2050)
  t390 = extract<47:40>(v2050)
  t391 = extract<39:32>(v2050)
  t392 = extract<31:24>(v2050)
  t393 = extract<23:16>(v2050)
  t394 = extract<15:8>(v2050)
  t395 = extract<63:56>(v2054)
  t396 = extract<55:48>(v2054)
  t397 = extract<47:40>(v2054)
  t398 = extract<39:32>(v2054)
  t399 = extract<31:24>(v2054)
  t400 = extract<23:16>(v2054)
  t401 = extract<15:8>(v2054)
  t402 = extract<63:56>(v2058)
  t403 = extract<55:48>(v2058)
  t404 = extract<47:40>(v2058)
  t405 = extract<39:32>(v2058)
  t406 = extract<31:24>(v2058)
  t407 = extract<23:16>(v2058)
  t408 = extract<15:8>(v2058)
  t409 = extract<63:56>(v2056)
  t410 = extract<55:48>(v2056)
  t411 = extract<47:40>(v2056)
  t412 = extract<39:32>(v2056)
  t413 = extract<31:24>(v2056)
  t414 = extract<23:16>(v2056)
  t415 = extract<15:8>(v2056)
  t416 = extract<63:56>(v2051)
  t417 = extract<55:48>(v2051)
  t418 = extract<47:40>(v2051)
  t419 = extract<39:32>(v2051)
  t420 = extract<31:24>(v2051)
  t421 = extract<23:16>(v2051)
  t422 = extract<15:8>(v2051)
  t423 = extract<63:56>(v2053)
  t424 = extract<55:48>(v2053)
  t425 = extract<47:40>(v2053)
  t426 = extract<39:32>(v2053)
  t427 = extract<31:24>(v2053)
  t428 = extract<23:16>(v2053)
  t429 = extract<15:8>(v2053)
  t430 = extract<63:56>(v2055)
  t431 = extract<55:48>(v2055)
  t432 = extract<47:40>(v2055)
  t433 = extract<39:32>(v2055)
  t434 = extract<31:24>(v2055)
  t435 = extract<23:16>(v2055)
  t436 = extract<15:8>(v2055)
  t437 = extract<63:56>(v2057)
  t438 = extract<55:48>(v2057)
  t439 = extract<47:40>(v2057)
  t440 = extract<39:32>(v2057)
  t441 = extract<31:24>(v2057)
  t442 = extract<23:16>(v2057)
  t443 = extract<15:8>(v2057)
  t444 = extract<63:56>(v2403)
  t445 = extract<55:48>(v2403)
  t446 = extract<47:40>(v2403)
  t447 = extract<39:32>(v2403)
  t448 = extract<31:24>(v2403)
  t449 = extract<23:16>(v2403)
  t450 = extract<15:8>(v2403)
  t451 = extract<63:56>(v2059)
  t452 = extract<55:48>(v2059)
  t453 = extract<47:40>(v2059)
  t454 = extract<39:32>(v2059)
  t455 = extract<31:24>(v2059)
  t456 = extract<23:16>(v2059)
  t457 = extract<15:8>(v2059)
  t458 = extract<63:56>(v2049)
  t459 = extract<55:48>(v2049)
  t460 = extract<47:40>(v2049)
  t461 = extract<39:32>(v2049)
  t462 = extract<31:24>(v2049)
  t463 = extract<23:16>(v2049)
  t464 = extract<15:8>(v2049)
  t465 = extract<63:56>(v3332)
  t466 = extract<55:48>(v3332)
  t467 = extract<47:40>(v3332)
  t468 = extract<39:32>(v3332)
  t469 = extract<31:24>(v3332)
  t470 = extract<23:16>(v3332)
  t471 = extract<15:8>(v3332)
  t472 = extract<63:56>(v3371)
  t473 = extract<55:48>(v3371)
  t474 = extract<47:40>(v3371)
  t475 = extract<39:32>(v3371)
  t476 = extract<31:24>(v3371)
  t477 = extract<23:16>(v3371)
  t478 = extract<15:8>(v3371)
  t479 = extract<63:56>(v3397)
  t480 = extract<55:48>(v3397)
  t481 = extract<47:40>(v3397)
  t482 = extract<39:32>(v3397)
  t483 = extract<31:24>(v3397)
  t484 = extract<23:16>(v3397)
  t485 = extract<15:8>(v3397)
  t486 = extract<63:56>(v3410)
  t487 = extract<55:48>(v3410)
  t488 = extract<47:40>(v3410)
  t489 = extract<39:32>(v3410)
  t490 = extract<31:24>(v3410)
  t491 = extract<23:16>(v3410)
  t492 = extract<15:8>(v3410)
  t493 = extract<63:56>(v3436)
  t494 = extract<55:48>(v3436)
  t495 = extract<47:40>(v3436)
  t496 = extract<39:32>(v3436)
  t497 = extract<31:24>(v3436)
  t498 = extract<23:16>(v3436)
  t499 = extract<15:8>(v3436)
  t500 = extract<63:56>(v3449)
  t501 = extract<55:48>(v3449)
  t502 = extract<47:40>(v3449)
  t503 = extract<39:32>(v3449)
  t504 = extract<31:24>(v3449)
  t505 = extract<23:16>(v3449)
  t506 = extract<15:8>(v3449)
  t507 = extract<63:56>(v3462)
  t508 = extract<55:48>(v3462)
  t509 = extract<47:40>(v3462)
  t510 = extract<39:32>(v3462)
  t511 = extract<31:24>(v3462)
  t512 = extract<23:16>(v3462)
  t513 = extract<15:8>(v3462)
  t514 = extract<63:56>(v3501)
  t515 = extract<55:48>(v3501)
  t516 = extract<47:40>(v3501)
  t517 = extract<39:32>(v3501)
  t518 = extract<31:24>(v3501)
  t519 = extract<23:16>(v3501)
  t520 = extract<15:8>(v3501)
  t521 = extract<63:56>(v9890)
  t522 = extract<55:48>(v9890)
  t523 = extract<47:40>(v9890)
  t524 = extract<39:32>(v9890)
  t525 = extract<31:24>(v9890)
  t526 = extract<23:16>(v9890)
  t527 = extract<15:8>(v9890)
  t528 = extract<63:56>(v10382)
  t529 = extract<55:48>(v10382)
  t530 = extract<47:40>(v10382)
  t531 = extract<39:32>(v10382)
  t532 = extract<31:24>(v10382)
  t533 = extract<23:16>(v10382)
  t534 = extract<15:8>(v10382)
  t535 = extract<63:56>(v10842)
  t536 = extract<55:48>(v10842)
  t537 = extract<47:40>(v10842)
  t538 = extract<39:32>(v10842)
  t539 = extract<31:24>(v10842)
  t540 = extract<23:16>(v10842)
  t541 = extract<15:8>(v10842)
  t542 = extract<63:56>(v11262)
  t543 = extract<55:48>(v11262)
  t544 = extract<47:40>(v11262)
  t545 = extract<39:32>(v11262)
  t546 = extract<31:24>(v11262)
  t547 = extract<23:16>(v11262)
  t548 = extract<15:8>(v11262)
  t549 = extract<63:56>(v11286)
  t550 = extract<55:48>(v11286)
  t551 = extract<47:40>(v11286)
  t552 = extract<39:32>(v11286)
  t553 = extract<31:24>(v11286)
  t554 = extract<23:16>(v11286)
  t555 = extract<15:8>(v11286)
  t556 = extract<63:56>(v11615)
  t557 = extract<55:48>(v11615)
  t558 = extract<47:40>(v11615)
  t559 = extract<39:32>(v11615)
  t560 = extract<31:24>(v11615)
  t561 = extract<23:16>(v11615)
  t562 = extract<15:8>(v11615)
  t563 = extract<63:56>(v11685)
  t564 = extract<55:48>(v11685)
  t565 = extract<47:40>(v11685)
  t566 = extract<39:32>(v11685)
  t567 = extract<31:24>(v11685)
  t568 = extract<23:16>(v11685)
  t569 = extract<15:8>(v11685)
  t570 = extract<63:56>(v12787)
  t571 = extract<55:48>(v12787)
  t572 = extract<47:40>(v12787)
  t573 = extract<39:32>(v12787)
  t574 = extract<31:24>(v12787)
  t575 = extract<23:16>(v12787)
  t576 = extract<15:8>(v12787)
  t577 = extract<63:56>(v13323)
  t578 = extract<55:48>(v13323)
  t579 = extract<47:40>(v13323)
  t580 = extract<39:32>(v13323)
  t581 = extract<31:24>(v13323)
  t582 = extract<23:16>(v13323)
  t583 = extract<15:8>(v13323)
  t584 = (v13891 - v13898)
  t585 = extract<31:0>(v13915)
  t586 = extract<63:56>(v13820)
  t587 = extract<55:48>(v13820)
  t588 = extract<47:40>(v13820)
  t589 = extract<39:32>(v13820)
  t590 = extract<31:24>(v13820)
  t591 = extract<23:16>(v13820)
  t592 = extract<15:8>(v13820)
  t593 = extract<63:56>(v13865)
  t594 = extract<55:48>(v13865)
  t595 = extract<47:40>(v13865)
  t596 = extract<39:32>(v13865)
  t597 = extract<31:24>(v13865)
  t598 = extract<23:16>(v13865)
  t599 = extract<15:8>(v13865)
  t600 = (v13989 - v14007)
  t601 = extract<31:0>(v14024)
  t602 = ((v14022 == 1) ? 0x1 : 0x0)
  t603 = (v14026 & v13917)
  t604 = (v14097 - v14104)
  t605 = extract<31:0>(v14121)
  t606 = ((v14119 == 1) ? 0x1 : 0x0)
  t607 = (v14089 & v14123)
  t608 = extract<63:56>(v14173)
  t609 = extract<55:48>(v14173)
  t610 = extract<47:40>(v14173)
  t611 = extract<39:32>(v14173)
  t612 = extract<31:24>(v14172)
  t613 = extract<23:16>(v14172)
  t614 = extract<15:8>(v14172)
  t615 = (v14172 | 0x1)
  t616 = extract<63:56>(v14304)
  t617 = extract<55:48>(v14304)
  t618 = extract<47:40>(v14304)
  t619 = extract<39:32>(v14304)
  t620 = extract<31:24>(v14304)
  t621 = extract<23:16>(v14304)
  t622 = extract<15:8>(v14304)
  t623 = extract<63:56>(v14356)
  t624 = extract<55:48>(v14356)
  t625 = extract<47:40>(v14356)
  t626 = extract<39:32>(v14356)
  t627 = extract<31:24>(v14356)
  t628 = extract<23:16>(v14356)
  t629 = extract<15:8>(v14356)
  t630 = extract<63:56>(v14369)
  t631 = extract<55:48>(v14369)
  t632 = extract<47:40>(v14369)
  t633 = extract<39:32>(v14369)
  t634 = extract<31:24>(v14369)
  t635 = extract<23:16>(v14369)
  t636 = extract<15:8>(v14369)
  t637 = extract<63:56>(v14395)
  t638 = extract<55:48>(v14395)
  t639 = extract<47:40>(v14395)
  t640 = extract<39:32>(v14395)
  t641 = extract<31:24>(v14395)
  t642 = extract<23:16>(v14395)
  t643 = extract<15:8>(v14395)
  t644 = extract<63:56>(v14421)
  t645 = extract<55:48>(v14421)
  t646 = extract<47:40>(v14421)
  t647 = extract<39:32>(v14421)
  t648 = extract<31:24>(v14421)
  t649 = extract<23:16>(v14421)
  t650 = extract<15:8>(v14421)
  t651 = extract<63:56>(v14460)
  t652 = extract<55:48>(v14460)
  t653 = extract<47:40>(v14460)
  t654 = extract<39:32>(v14460)
  t655 = extract<31:24>(v14460)
  t656 = extract<23:16>(v14460)
  t657 = extract<15:8>(v14460)
  t658 = (v14191 | 0x1)
  t659 = extract<63:56>(v14888)
  t660 = extract<55:48>(v14888)
  t661 = extract<47:40>(v14888)
  t662 = extract<39:32>(v14888)
  t663 = extract<31:24>(v14887)
  t664 = extract<23:16>(v14887)
  t665 = extract<15:8>(v14887)
  t666 = (v15022 - 0x18)
  t667 = (extract<31:0>(v15007) + zext<?>(v15031))
  t668 = extract<63:56>(v15066)
  t669 = extract<55:48>(v15066)
  t670 = extract<47:40>(v15066)
  t671 = extract<39:32>(v15066)
  t672 = extract<31:24>(v15066)
  t673 = extract<23:16>(v15066)
  t674 = extract<15:8>(v15066)
  t675 = extract<63:56>(v15121)
  t676 = extract<55:48>(v15121)
  t677 = extract<47:40>(v15121)
  t678 = extract<39:32>(v15121)
  t679 = extract<31:24>(v15121)
  t680 = extract<23:16>(v15121)
  t681 = extract<15:8>(v15121)
  t682 = (v15121 - v15527)
  t683 = ((0x8402c9c + extract<31:0>(v15511)) + zext<?>(v15531))
  t684 = extract<63:56>(v15538)
  t685 = extract<55:48>(v15538)
  t686 = extract<47:40>(v15538)
  t687 = extract<39:32>(v15538)
  t688 = extract<31:24>(v15537)
  t689 = extract<23:16>(v15537)
  t690 = extract<15:8>(v15537)
  t691 = ((v15537 + 0xffffffff) + 0x1)
  t692 = (v15565 + zext<?>(v15583))
  t693 = (v15718 - v15725)
  t694 = extract<31:0>(v15742)
  t695 = ((v15740 == 1) ? 0x1 : 0x0)
  t696 = extract<63:56>(v15665)
  t697 = extract<55:48>(v15665)
  t698 = extract<47:40>(v15665)
  t699 = extract<39:32>(v15665)
  t700 = extract<31:24>(v15665)
  t701 = extract<23:16>(v15665)
  t702 = extract<15:8>(v15665)
  t703 = extract<63:56>(v15703)
  t704 = extract<55:48>(v15703)
  t705 = extract<47:40>(v15703)
  t706 = extract<39:32>(v15703)
  t707 = extract<31:24>(v15703)
  t708 = extract<23:16>(v15703)
  t709 = extract<15:8>(v15703)
  t710 = (v15816 - v15836)
  t711 = (extract<31:0>(v15855) & v15744)
  t712 = (v15927 - v15934)
  t713 = extract<31:0>(v15946)
  t714 = (v15919 & extract<31:0>(v15946))
  t715 = extract<63:56>(v15956)
  t716 = extract<55:48>(v15956)
  t717 = extract<47:40>(v15956)
  t718 = extract<39:32>(v15956)
  t719 = extract<31:24>(v15955)
  t720 = extract<23:16>(v15955)
  t721 = extract<15:8>(v15955)
  t722 = (v14887 | v15955)
  t723 = (v15976 | 0x1)
  t724 = extract<63:56>(v16424)
  t725 = extract<55:48>(v16424)
  t726 = extract<47:40>(v16424)
  t727 = extract<39:32>(v16424)
  t728 = extract<31:24>(v16423)
  t729 = extract<23:16>(v16423)
  t730 = extract<15:8>(v16423)
  t731 = (v16743 - v16750)
  t732 = (extract<31:0>(v16777) & extract<31:0>(v16692))
  t733 = extract<63:56>(v16787)
  t734 = extract<55:48>(v16787)
  t735 = extract<47:40>(v16787)
  t736 = extract<39:32>(v16787)
  t737 = extract<31:24>(v16779)
  t738 = extract<23:16>(v16779)
  t739 = extract<15:8>(v16779)
  t740 = extract<63:56>(v17035)
  t741 = extract<55:48>(v17035)
  t742 = extract<47:40>(v17035)
  t743 = extract<39:32>(v17035)
  t744 = extract<31:24>(v17035)
  t745 = extract<23:16>(v17035)
  t746 = extract<15:8>(v17035)
  t747 = extract<63:56>(v17434)
  t748 = extract<55:48>(v17434)
  t749 = extract<47:40>(v17434)
  t750 = extract<39:32>(v17434)
  t751 = extract<31:24>(v17434)
  t752 = extract<23:16>(v17434)
  t753 = extract<15:8>(v17434)
  t754 = (v17676 - v17683)
  t755 = (extract<31:0>(v17695) & extract<31:0>(v17625))
  t756 = extract<63:56>(v17698)
  t757 = extract<55:48>(v17698)
  t758 = extract<47:40>(v17698)
  t759 = extract<39:32>(v17698)
  t760 = extract<31:24>(v17697)
  t761 = extract<23:16>(v17697)
  t762 = extract<15:8>(v17697)
  t763 = extract<63:56>(v17822)
  t764 = extract<55:48>(v17822)
  t765 = extract<47:40>(v17822)
  t766 = extract<39:32>(v17822)
  t767 = extract<31:24>(v17822)
  t768 = extract<23:16>(v17822)
  t769 = extract<15:8>(v17822)
  t770 = extract<63:56>(v18374)
  t771 = extract<55:48>(v18374)
  t772 = extract<47:40>(v18374)
  t773 = extract<39:32>(v18374)
  t774 = extract<31:24>(v18374)
  t775 = extract<23:16>(v18374)
  t776 = extract<15:8>(v18374)
  t777 = extract<63:56>(v18618)
  t778 = extract<55:48>(v18618)
  t779 = extract<47:40>(v18618)
  t780 = extract<39:32>(v18618)
  t781 = extract<31:24>(v18618)
  t782 = extract<23:16>(v18618)
  t783 = extract<15:8>(v18618)
  t784 = extract<63:56>(v18905)
  t785 = extract<55:48>(v18905)
  t786 = extract<47:40>(v18905)
  t787 = extract<39:32>(v18905)
  t788 = extract<31:24>(v18905)
  t789 = extract<23:16>(v18905)
  t790 = extract<15:8>(v18905)
  t791 = extract<63:56>(v19553)
  t792 = extract<55:48>(v19553)
  t793 = extract<47:40>(v19553)
  t794 = extract<39:32>(v19553)
  t795 = extract<31:24>(v19553)
  t796 = extract<23:16>(v19553)
  t797 = extract<15:8>(v19553)
  t798 = extract<63:56>(v19574)
  t799 = extract<55:48>(v19574)
  t800 = extract<47:40>(v19574)
  t801 = extract<39:32>(v19574)
  t802 = extract<31:24>(v19574)
  t803 = extract<23:16>(v19574)
  t804 = extract<15:8>(v19574)
  t805 = extract<63:56>(v19684)
  t806 = extract<55:48>(v19684)
  t807 = extract<47:40>(v19684)
  t808 = extract<39:32>(v19684)
  t809 = extract<31:24>(v19684)
  t810 = extract<23:16>(v19684)
  t811 = extract<15:8>(v19684)
  t812 = extract<63:56>(v19706)
  t813 = extract<55:48>(v19706)
  t814 = extract<47:40>(v19706)
  t815 = extract<39:32>(v19706)
  t816 = extract<31:24>(v19706)
  t817 = extract<23:16>(v19706)
  t818 = extract<15:8>(v19706)
  t819 = extract<31:0>(v19706)
  t820 = (v19732 ^ extract<31:0>(v19684))
  t821 = (v19735 ^ 0x8f5db23f)
  t822 = (v19743 + 0xa0e9e839)
  t823 = (v19751 & 0x7f)
  t824 = (v19751 >> 0x7)
  t825 = (v19824 & 0x7f)
  t826 = extract<31:24>(v19762)
  t827 = extract<23:16>(v19762)
  t828 = extract<15:8>(v19762)
  t829 = (v19751 >> 0xe)
  t830 = (v19956 & 0x7f)
  t831 = extract<31:24>(v19964)
  t832 = extract<23:16>(v19964)
  t833 = extract<15:8>(v19964)
  t834 = extract<31:24>(v19832)
  t835 = extract<23:16>(v19832)
  t836 = extract<15:8>(v19832)
  t837 = (v19751 >> 0x15)
  t838 = (v20150 & 0x7f)
  t839 = (v19751 >> 0x1c)
  t840 = extract<63:56>(v21078)
  t841 = extract<55:48>(v21078)
  t842 = extract<47:40>(v21078)
  t843 = extract<39:32>(v21078)
  t844 = extract<31:24>(v21078)
  t845 = extract<23:16>(v21078)
  t846 = extract<15:8>(v21078)
  t847 = (v21430 & extract<31:0>(v13915))
  t848 = (extract<31:0>(v21561) & extract<31:0>(v15946))
  t849 = extract<63:56>(v21659)
  t850 = extract<55:48>(v21659)
  t851 = extract<47:40>(v21659)
  t852 = extract<39:32>(v21659)
  t853 = extract<31:24>(v21659)
  t854 = extract<23:16>(v21659)
  t855 = extract<15:8>(v21659)
  t856 = extract<63:56>(v21685)
  t857 = extract<55:48>(v21685)
  t858 = extract<47:40>(v21685)
  t859 = extract<39:32>(v21685)
  t860 = extract<31:24>(v21685)
  t861 = extract<23:16>(v21685)
  t862 = extract<15:8>(v21685)
  t863 = extract<63:56>(v21973)
  t864 = extract<55:48>(v21973)
  t865 = extract<47:40>(v21973)
  t866 = extract<39:32>(v21973)
  t867 = extract<31:24>(v21973)
  t868 = extract<23:16>(v21973)
  t869 = extract<15:8>(v21973)
  t870 = extract<63:56>(v22119)
  t871 = extract<55:48>(v22119)
  t872 = extract<47:40>(v22119)
  t873 = extract<39:32>(v22119)
  t874 = extract<31:24>(v22119)
  t875 = extract<23:16>(v22119)
  t876 = extract<15:8>(v22119)
  t877 = extract<63:56>(v22292)
  t878 = extract<55:48>(v22292)
  t879 = extract<47:40>(v22292)
  t880 = extract<39:32>(v22292)
  t881 = extract<31:24>(v22292)
  t882 = extract<23:16>(v22292)
  t883 = extract<15:8>(v22292)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410f163b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c3f5d0: mov rbp, rsp
    rbp = v2770;

    // 0x141c3f5da: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141c3f5e2: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141c3f5f1: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141c3f621: mov rsi, rcx
    rsi = v2831;

    // 0x141c3f624: mov r8, rcx
    r8 = v2831;

    // 0x141c3f627: xor rsi, rdx
    rsi = v2833;

    // 0x141c3f62e: mov rcx, rsi
    rcx = v2846;

    // 0x141c3f635: mov rdi, rsi
    rdi = v2846;

    // 0x141c3f642: mov r15, r9
    r15 = v2875;

    // 0x141c3f650: mov r10, rdi
    r10 = v2903;

    // 0x141c3f65d: mov rdi, r8
    rdi = v2837;

    // 0x141c3f660: mov r9, r8
    r9 = v2837;

    // 0x141c3f663: xor rdi, rsi
    rdi = v2909;

    // 0x141c3f66a: mov rcx, rdi
    rcx = v2922;

    // 0x141c3f671: mov r8, rdi
    r8 = v2922;

    // 0x141c3f692: mov rbx, r10
    rbx = v2907;

    // 0x141c3f6b3: mov r8, r9
    r8 = v2913;

    // 0x141c3f6b6: mov r10, r9
    r10 = v2913;

    // 0x141c3f6c0: xor r8, rsi
    r8 = v2994;

    // 0x141c3f6c7: mov rcx, r8
    rcx = v3018;

    // 0x141c3f6ce: mov r9, r8
    r9 = v3018;

    // 0x141c3f6fc: or rcx, rdi
    rcx = v2983;

    // 0x141c3f70d: mov r8, r10
    r8 = v2998;

    // 0x141c3f710: xor r8, rdi
    r8 = v3105;

    // 0x141c3f717: mov rcx, r8
    rcx = v3116;

    // 0x141c3f71e: mov r9, r8
    r9 = v3116;

    // 0x141c3f752: imul rcx, rdi
    rcx = v3188;

    // 0x141c3f756: mov r9, rdi
    r9 = v3181;

    // 0x141c3f777: mov rsi, r8
    rsi = v3226;

    // 0x141c3f77a: mov r10, r8
    r10 = v3226;

    // 0x141c3f798: mov r8, rdi
    r8 = v3224;

    // 0x141c3f79f: add rax, rdx
    rax = v3286;

    // 0x141c3f7a2: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141c3f7ad: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141c3f7d1: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141c3f7e9: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141c3f7f5: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141c3f804: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141c3f813: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141c3f822: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141c3f831: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141c3f85e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141c3f8aa: mov r13, rcx
    r13 = v3542;

    // 0x141c3f8ad: mov rdi, rcx
    rdi = v3542;

    // 0x141c3f8cc: mov rsi, rdx
    rsi = v3615;

    // 0x141c3f8d3: or rax, rsi
    rax = v3564;

    // 0x141c3f8d6: mov rsi, rdi
    rsi = v3573;

    // 0x141c3f8d9: mov r14, rdi
    r14 = v3573;

    // 0x141c3f8e7: mov rdi, rsi
    rdi = v3659;

    // 0x141c3f90f: or rax, rsi
    rax = v3719;

    // 0x141c3f919: mov rcx, r15
    rcx = v3733;

    // 0x141c3f91f: imul rcx, r9
    rcx = v3737;

    // 0x141c3f923: mov rdx, r10
    rdx = v3230;

    // 0x141c3f941: mov rdx, rcx
    rdx = v3779;

    // 0x141c3f944: mov r11, rcx
    r11 = v3779;

    // 0x141c3f947: xor rdx, rax
    rdx = v3781;

    // 0x141c3f94e: mov rcx, rdx
    rcx = v3794;

    // 0x141c3f955: mov rsi, rdx
    rsi = v3794;

    // 0x141c3f966: mov rdi, rsi
    rdi = v3830;

    // 0x141c3f973: mov rdx, r11
    rdx = v3785;

    // 0x141c3f976: xor rdx, rax
    rdx = v3836;

    // 0x141c3f97d: mov rcx, rdx
    rcx = v3847;

    // 0x141c3f984: mov rsi, rdx
    rsi = v3847;

    // 0x141c3f998: mov r8, rdi
    r8 = v3834;

    // 0x141c3f9b2: mov rsi, r11
    rsi = v3785;

    // 0x141c3f9b5: xor rsi, rdx
    rsi = v3905;

    // 0x141c3f9bc: mov rcx, rsi
    rcx = v3916;

    // 0x141c3f9c3: mov rdi, rsi
    rdi = v3916;

    // 0x141c3fa09: mov rdx, r11
    rdx = v3785;

    // 0x141c3fa0c: xor rdx, rax
    rdx = v4019;

    // 0x141c3fa13: mov rcx, rdx
    rcx = v4030;

    // 0x141c3fa1a: mov rsi, rdx
    rsi = v4030;

    // 0x141c3fa5a: mov rdx, r11
    rdx = v3785;

    // 0x141c3fa5d: xor rdx, rax
    rdx = v4115;

    // 0x141c3fa64: mov rcx, rdx
    rcx = v4126;

    // 0x141c3fa6b: mov rsi, rdx
    rsi = v4126;

    // 0x141c3fa86: mov rdx, r11
    rdx = v3785;

    // 0x141c3fa89: xor rdx, rax
    rdx = v4166;

    // 0x141c3fa90: mov rcx, rdx
    rcx = v4177;

    // 0x141c3fa97: mov rdi, rdx
    rdi = v4177;

    // 0x141c3faca: mov r10, rax
    r10 = v4245;

    // 0x141c3faea: mov rdi, rdx
    rdi = v4235;

    // 0x141c3faed: mov r12, rdx
    r12 = v4235;

    // 0x141c3fb0c: mov r9, rsi
    r9 = v4278;

    // 0x141c3fb7b: mov rsi, r11
    rsi = v3785;

    // 0x141c3fb7e: xor rsi, rdx
    rsi = v4497;

    // 0x141c3fb85: mov rcx, rsi
    rcx = v4508;

    // 0x141c3fb8c: mov r9, rsi
    r9 = v4508;

    // 0x141c3fb99: mov rbx, r9
    rbx = v4537;

    // 0x141c3fba6: mov r9, r11
    r9 = v3785;

    // 0x141c3fba9: xor r11, rsi
    r11 = v4546;

    // 0x141c3fbb0: mov rcx, r11
    rcx = v4557;

    // 0x141c3fbb7: mov r13, r11
    r13 = v4557;

    // 0x141c3fbf9: mov rsi, r9
    rsi = v4548;

    // 0x141c3fbfc: xor rsi, rdx
    rsi = v4638;

    // 0x141c3fc03: mov rcx, rsi
    rcx = v4649;

    // 0x141c3fc0a: mov r11, rsi
    r11 = v4649;

    // 0x141c3fc1b: mov r13, rbx
    r13 = v4586;

    // 0x141c3fc50: mov rsi, r9
    rsi = v4548;

    // 0x141c3fc53: xor rsi, rdx
    rsi = v4747;

    // 0x141c3fc5a: mov rcx, rsi
    rcx = v4758;

    // 0x141c3fc61: mov r11, rsi
    r11 = v4758;

    // 0x141c3fcaa: mov r13, r9
    r13 = v4548;

    // 0x141c3fcad: xor r13, rsi
    r13 = v4852;

    // 0x141c3fcb4: mov rcx, r13
    rcx = v4874;

    // 0x141c3fcbb: mov r11, r13
    r11 = v4874;

    // 0x141c3fcd2: xor r9, r13
    r9 = v4910;

    // 0x141c3fcd9: mov rcx, r9
    rcx = v4919;

    // 0x141c3fce0: mov rax, r9
    rax = v4919;

    // 0x141c3fd18: mov r9, rax
    r9 = v4991;

    // 0x141c3fd1f: mov r10, qword ptr [rbp - 0x98]
    r10 = v3573;

    // 0x141c3fd33: mov r13, r15
    r13 = v4981;

    // 0x141c3fd45: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3575;

    // 0x141c3fd4c: mov rax, rsi
    rax = v5060;

    // 0x141c3fd5a: mov rax, r15
    rax = v4981;

    // 0x141c3fd82: mov rax, rsi
    rax = v5166;

    // 0x141c3fd9d: add rdx, rdi
    rdx = v5192;

    // 0x141c3fdb4: add rdx, rcx
    rdx = v5194;

    // 0x141c3fdb7: add rdi, rcx
    rdi = v5218;

    // 0x141c3fdba: sub r13, rcx
    r13 = v5224;

    // 0x141c3fdc5: add rdx, rdi
    rdx = v5232;

    // 0x141c3fdc8: sub r13, rdi
    r13 = v5248;

    // 0x141c3fdcb: mov rax, qword ptr [rbp - 0x38]
    rax = v4235;

    // 0x141c3fdd7: mov r11, r10
    r11 = v5011;

    // 0x141c3fe0e: mov r14, rbx
    r14 = v5183;

    // 0x141c3fe16: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4086;

    // 0x141c3fe2c: mov r13, rax
    r13 = v5407;

    // 0x141c3fe3d: mov rdi, rcx
    rdi = v5405;

    // 0x141c3fe40: mov r10, rcx
    r10 = v5405;

    // 0x141c3fe43: xor rdi, rax
    rdi = v5422;

    // 0x141c3fe4a: mov rcx, rdi
    rcx = v5435;

    // 0x141c3fe51: mov rdx, rdi
    rdx = v5435;

    // 0x141c3fe6c: mov r8, r10
    r8 = v5426;

    // 0x141c3fe6f: xor r8, rdi
    r8 = v5475;

    // 0x141c3fe76: mov rcx, r8
    rcx = v5486;

    // 0x141c3fe7d: mov rax, r8
    rax = v5486;

    // 0x141c3fea8: mov r8, r10
    r8 = v5426;

    // 0x141c3feab: mov rbx, r10
    rbx = v5426;

    // 0x141c3feb2: xor r8, rdx
    r8 = v5542;

    // 0x141c3feb9: mov rcx, r8
    rcx = v5566;

    // 0x141c3fec0: mov r10, r8
    r10 = v5566;

    // 0x141c3fee3: or rcx, rdi
    rcx = v5535;

    // 0x141c3fef3: mov r8, rbx
    r8 = v5546;

    // 0x141c3fef6: xor r8, rdi
    r8 = v5638;

    // 0x141c3fefd: mov rcx, r8
    rcx = v5649;

    // 0x141c3ff04: mov rbx, r8
    rbx = v5649;

    // 0x141c3ff36: mov rdx, r10
    rdx = v5715;

    // 0x141c3ff39: or rdx, r13
    rdx = v5732;

    // 0x141c3ff47: mov rcx, rax
    rcx = v5752;

    // 0x141c3ff4d: mov r8, rcx
    r8 = v5756;

    // 0x141c3ff50: imul r8, rdx
    r8 = v5764;

    // 0x141c3ff66: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5060;

    // 0x141c3ff6c: mov r11, rbx
    r11 = v5806;

    // 0x141c3ff96: imul rax, r10
    rax = v5882;

    // 0x141c3ffa5: add r8, rdi
    r8 = v5766;

    // 0x141c3ffb5: lea rdx, [r9 + rdi]
    rdx = v5770;

    // 0x141c3ffb9: sub rax, rdi
    rax = v5932;

    // 0x141c3ffbc: mov r12, qword ptr [rbp - 0x58]
    r12 = v3181;

    // 0x141c3ffc4: add rdx, rcx
    rdx = v5940;

    // 0x141c3ffc7: sub rax, rcx
    rax = v5942;

    // 0x141c3ffdc: mov rdi, rcx
    rdi = v5976;

    // 0x141c3ffdf: mov r11, rcx
    r11 = v5976;

    // 0x141c3ffe2: xor rdi, rsi
    rdi = v5978;

    // 0x141c3ffe9: mov rcx, rdi
    rcx = v5991;

    // 0x141c3fff0: mov rdx, rdi
    rdx = v5991;

    // 0x141c40007: mov r9, r11
    r9 = v5982;

    // 0x141c4000a: xor r9, r8
    r9 = v6027;

    // 0x141c40011: mov rcx, r9
    rcx = v6038;

    // 0x141c40018: mov rdi, r9
    rdi = v6038;

    // 0x141c4003a: mov r8, r11
    r8 = v5982;

    // 0x141c4003d: mov rbx, r11
    rbx = v5982;

    // 0x141c40047: xor r8, rsi
    r8 = v6089;

    // 0x141c4004e: mov rcx, r8
    rcx = v6113;

    // 0x141c40055: mov r9, r8
    r9 = v6113;

    // 0x141c4008d: mov r9, qword ptr [rbp - 0x90]
    r9 = v2807;

    // 0x141c40097: mov r13, qword ptr [rbp - 0x48]
    r13 = v2875;

    // 0x141c4009b: mov rdi, r13
    rdi = v6189;

    // 0x141c400a1: mov r15, rax
    r15 = v6182;

    // 0x141c400b3: or r11, rcx
    r11 = v6144;

    // 0x141c400c4: xor rbx, r11
    rbx = v6229;

    // 0x141c400cb: mov rcx, rbx
    rcx = v6238;

    // 0x141c400d2: mov r14, rbx
    r14 = v6238;

    // 0x141c400fa: mov rax, qword ptr [rbp - 0x10]
    rax = v5734;

    // 0x141c40101: or rcx, r10
    rcx = v6304;

    // 0x141c40104: mov rdx, rax
    rdx = v6313;

    // 0x141c4010b: imul rdx, rdi
    rdx = v6205;

    // 0x141c4010f: mov rsi, rcx
    rsi = v6320;

    // 0x141c40112: imul rsi, rdi
    rsi = v6205;

    // 0x141c40119: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4991;

    // 0x141c40124: sub rdi, rsi
    rdi = v6364;

    // 0x141c40127: mov r11, r12
    r11 = v5950;

    // 0x141c4012e: mov r8, qword ptr [rbp - 0x40]
    r8 = v3243;

    // 0x141c40132: mov r10, r8
    r10 = v6386;

    // 0x141c4013b: sub r10, rsi
    r10 = v6398;

    // 0x141c4013e: sub r10, rdi
    r10 = v6406;

    // 0x141c4014e: mov r14, qword ptr [rbp - 0x70]
    r14 = v2792;

    // 0x141c40158: add r15, rsi
    r15 = v6442;

    // 0x141c4015b: add r15, rdi
    r15 = v6450;

    // 0x141c4015e: mov r12, qword ptr [rbp - 0x28]
    r12 = v3224;

    // 0x141c40166: add r15, r10
    r15 = v6458;

    // 0x141c4017a: mov rsi, r9
    rsi = v6180;

    // 0x141c4017d: mov rdx, r13
    rdx = v6189;

    // 0x141c40190: mov r15, rax
    r15 = v6313;

    // 0x141c40193: imul r15, rdx
    r15 = v6514;

    // 0x141c40197: mov r9, rcx
    r9 = v6320;

    // 0x141c4019a: imul r9, rdx
    r9 = v6514;

    // 0x141c401a8: sub rdx, r9
    rdx = v6546;

    // 0x141c401b5: sub r8, r9
    r8 = v6574;

    // 0x141c401b8: sub r8, rdx
    r8 = v6582;

    // 0x141c401c1: mov r13, r14
    r13 = v6432;

    // 0x141c401c7: add rdi, r9
    rdi = v6616;

    // 0x141c401ca: add rdi, rdx
    rdi = v6624;

    // 0x141c401d1: add rdi, r8
    rdi = v6632;

    // 0x141c401e2: mov r14, rsi
    r14 = v6500;

    // 0x141c401e8: mov r8, qword ptr [rbp - 0x48]
    r8 = v2875;

    // 0x141c401ec: mov rdi, r8
    rdi = v6674;

    // 0x141c401ff: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6313;

    // 0x141c40203: mov r9, rsi
    r9 = v6696;

    // 0x141c40206: imul r9, rdx
    r9 = v6688;

    // 0x141c4020a: mov rdi, rcx
    rdi = v6320;

    // 0x141c4020d: imul rdi, rdx
    rdi = v6688;

    // 0x141c4021b: sub rdx, rdi
    rdx = v6722;

    // 0x141c4021e: add rdi, r9
    rdi = v6700;

    // 0x141c40238: sub r9, rdx
    r9 = v6767;

    // 0x141c4024e: add rax, rdx
    rax = v6801;

    // 0x141c40255: add rax, r10
    rax = v6809;

    // 0x141c4026c: mov rdi, r8
    rdi = v6674;

    // 0x141c4027f: mov rax, rsi
    rax = v6696;

    // 0x141c40282: imul rax, rdx
    rax = v6861;

    // 0x141c40286: imul rcx, rdx
    rcx = v6861;

    // 0x141c40294: sub rdx, rcx
    rdx = v6891;

    // 0x141c40297: add rcx, rax
    rcx = v6871;

    // 0x141c402b1: sub rax, rdx
    rax = v6936;

    // 0x141c402c1: mov rax, r9
    rax = v6842;

    // 0x141c402ca: add rax, rdx
    rax = v6972;

    // 0x141c402d1: add rax, rdi
    rax = v6980;

    // 0x141c4031d: add rcx, rdx
    rcx = v7057;

    // 0x141c40331: mov r13, qword ptr [rbp - 0x68]
    r13 = v4548;

    // 0x141c40335: mov rdx, r13
    rdx = v7090;

    // 0x141c40338: xor rdx, rax
    rdx = v7088;

    // 0x141c4033f: mov rcx, rdx
    rcx = v7101;

    // 0x141c40346: mov rdi, rdx
    rdi = v7101;

    // 0x141c40368: mov rax, qword ptr [rbp - 0x88]
    rax = v5982;

    // 0x141c40373: or rax, r13
    rax = v7090;

    // 0x141c40380: mov r9, rax
    r9 = v7167;

    // 0x141c40383: xor r9, rdi
    r9 = v7174;

    // 0x141c4038a: mov rcx, r9
    rcx = v7185;

    // 0x141c40391: mov rdx, r9
    rdx = v7185;

    // 0x141c403a5: mov r11, rax
    r11 = v7167;

    // 0x141c403a8: xor r11, r10
    r11 = v7214;

    // 0x141c403af: mov rcx, r11
    rcx = v7225;

    // 0x141c403b6: mov rbx, r11
    rbx = v7225;

    // 0x141c403e8: mov r10, rax
    r10 = v7167;

    // 0x141c403eb: xor r10, rdi
    r10 = v7292;

    // 0x141c403f2: mov rcx, r10
    rcx = v7303;

    // 0x141c403f9: mov r11, r10
    r11 = v7303;

    // 0x141c4043c: mov r10, rax
    r10 = v7167;

    // 0x141c4043f: xor r10, r9
    r10 = v7390;

    // 0x141c40446: mov rcx, r10
    rcx = v7401;

    // 0x141c4044d: mov r11, r10
    r11 = v7401;

    // 0x141c4047a: mov r11, rcx
    r11 = v7475;

    // 0x141c40487: xor rax, r10
    rax = v7479;

    // 0x141c4048e: mov rcx, rax
    rcx = v7488;

    // 0x141c40495: mov r9, rax
    r9 = v7488;

    // 0x141c4049c: shr r9, cl
    r9 = v7503;

    // 0x141c404a2: mov rbx, r11
    rbx = v7517;

    // 0x141c404b3: mov r11, r13
    r11 = v7090;

    // 0x141c404ba: mov rax, qword ptr [rbp - 0x50]
    rax = v5426;

    // 0x141c404cc: mov r10, rdi
    r10 = v7566;

    // 0x141c404cf: xor r10, rdx
    r10 = v7568;

    // 0x141c404d6: mov rcx, r10
    rcx = v7579;

    // 0x141c404dd: mov rax, r10
    rax = v7579;

    // 0x141c404f4: mov r14, rcx
    r14 = v7610;

    // 0x141c4050f: mov r9, rdi
    r9 = v7566;

    // 0x141c40512: xor r9, rdx
    r9 = v7642;

    // 0x141c40519: mov rcx, r9
    rcx = v7653;

    // 0x141c40520: mov r10, r9
    r10 = v7653;

    // 0x141c40531: sub r14, rsi
    r14 = v7618;

    // 0x141c40564: mov r10, rdi
    r10 = v7566;

    // 0x141c40567: xor r10, rdx
    r10 = v7747;

    // 0x141c4056e: mov rcx, r10
    rcx = v7758;

    // 0x141c40575: mov rbx, r10
    rbx = v7758;

    // 0x141c405af: mov r10, rdi
    r10 = v7566;

    // 0x141c405b2: xor r10, r9
    r10 = v7834;

    // 0x141c405b9: mov rcx, r10
    rcx = v7845;

    // 0x141c405c0: mov rbx, r10
    rbx = v7845;

    // 0x141c405f2: mov r15, rcx
    r15 = v7910;

    // 0x141c40603: mov r9, rdi
    r9 = v7566;

    // 0x141c40606: xor r9, rdx
    r9 = v7930;

    // 0x141c4060d: mov rcx, r9
    rcx = v7941;

    // 0x141c40614: mov r10, r9
    r10 = v7941;

    // 0x141c40628: mov r12, r10
    r12 = v7981;

    // 0x141c4063c: mov r9, r13
    r9 = v7090;

    // 0x141c4063f: xor r9, rdx
    r9 = v8001;

    // 0x141c40646: mov rcx, r9
    rcx = v8012;

    // 0x141c4064d: mov rax, r9
    rax = v8012;

    // 0x141c40664: mov rbx, r13
    rbx = v7090;

    // 0x141c40667: xor rbx, r10
    rbx = v8048;

    // 0x141c4066e: mov rcx, rbx
    rcx = v8059;

    // 0x141c40675: mov r9, rbx
    r9 = v8059;

    // 0x141c40697: mov r10, r13
    r10 = v7090;

    // 0x141c4069a: xor r10, rdx
    r10 = v8110;

    // 0x141c406a1: mov rcx, r10
    rcx = v8121;

    // 0x141c406a8: mov rbx, r10
    rbx = v8121;

    // 0x141c406d6: add rsi, r14
    rsi = v7712;

    // 0x141c406d9: sub r12, rsi
    r12 = v7988;

    // 0x141c406ed: mov rdx, r12
    rdx = v8212;

    // 0x141c40709: mov r14, r13
    r14 = v7090;

    // 0x141c4070c: xor r14, r10
    r14 = v8245;

    // 0x141c40713: mov rcx, r14
    rcx = v8256;

    // 0x141c4071a: mov r15, r14
    r15 = v8256;

    // 0x141c40742: mov r12, r10
    r12 = v8320;

    // 0x141c4074f: mov r15, r13
    r15 = v7090;

    // 0x141c40752: xor r15, r14
    r15 = v8324;

    // 0x141c40759: mov rcx, r15
    rcx = v8335;

    // 0x141c40760: mov r10, r15
    r10 = v8335;

    // 0x141c4077b: add rsi, rdx
    rsi = v8216;

    // 0x141c4077e: sub r10, rsi
    r10 = v8393;

    // 0x141c4078b: mov r14, r13
    r14 = v7090;

    // 0x141c4078e: xor r14, rbx
    r14 = v8416;

    // 0x141c40795: mov rcx, r14
    rcx = v8427;

    // 0x141c4079c: mov r9, r14
    r9 = v8427;

    // 0x141c407c9: add rsi, rax
    rsi = v8484;

    // 0x141c407cc: sub r9, rsi
    r9 = v8477;

    // 0x141c407cf: add r11, qword ptr [rbp - 0x88]
    r11 = v5982;

    // 0x141c407e0: mov r14, r11
    r14 = v8515;

    // 0x141c407e3: xor r14, rbx
    r14 = v8523;

    // 0x141c407ea: mov rcx, r14
    rcx = v8534;

    // 0x141c407f1: mov r10, r14
    r10 = v8534;

    // 0x141c40819: mov r14, r11
    r14 = v8515;

    // 0x141c4081c: xor r14, rbx
    r14 = v8584;

    // 0x141c40823: mov rcx, r14
    rcx = v8595;

    // 0x141c4082a: mov r9, r14
    r9 = v8595;

    // 0x141c40840: mov r15, rax
    r15 = v8635;

    // 0x141c40868: mov rbx, r11
    rbx = v8515;

    // 0x141c4086b: xor rbx, r10
    rbx = v8672;

    // 0x141c40872: mov rcx, rbx
    rcx = v8683;

    // 0x141c40879: mov r13, rbx
    r13 = v8683;

    // 0x141c408b3: mov r14, r11
    r14 = v8515;

    // 0x141c408b6: xor r14, r10
    r14 = v8759;

    // 0x141c408bd: mov rcx, r14
    rcx = v8770;

    // 0x141c408c4: mov r13, r14
    r13 = v8770;

    // 0x141c408ef: mov rax, qword ptr [rbp - 0x38]
    rax = v6472;

    // 0x141c4090c: mov rax, rcx
    rax = v8852;

    // 0x141c4091d: xor r11, r10
    r11 = v8872;

    // 0x141c40924: mov rcx, r11
    rcx = v8881;

    // 0x141c4092b: mov r8, r11
    r8 = v8881;

    // 0x141c40938: mov r12, r8
    r12 = v8910;

    // 0x141c40945: mov rbx, rdi
    rbx = v7566;

    // 0x141c40948: xor rbx, r11
    rbx = v8919;

    // 0x141c4094f: mov rcx, rbx
    rcx = v8930;

    // 0x141c40956: mov r8, rbx
    r8 = v8930;

    // 0x141c4097f: mov r10, rdi
    r10 = v7566;

    // 0x141c40982: xor r10, r9
    r10 = v8992;

    // 0x141c40989: mov rcx, r10
    rcx = v9003;

    // 0x141c40990: mov rbx, r10
    rbx = v9003;

    // 0x141c409a1: mov r11, rsi
    r11 = v8499;

    // 0x141c409a4: add r11, r15
    r11 = v8639;

    // 0x141c409a7: sub r12, r11
    r12 = v8963;

    // 0x141c409e0: mov rbx, rdi
    rbx = v7566;

    // 0x141c409e3: xor rbx, r10
    rbx = v9106;

    // 0x141c409ea: mov rcx, rbx
    rcx = v9117;

    // 0x141c409f1: mov r14, rbx
    r14 = v9117;

    // 0x141c409f8: shr r14, cl
    r14 = v9132;

    // 0x141c40a05: mov rax, qword ptr [rbp - 0x40]
    rax = v6644;

    // 0x141c40a3b: mov r10, rdi
    r10 = v7566;

    // 0x141c40a3e: xor r10, r9
    r10 = v9208;

    // 0x141c40a45: mov rcx, r10
    rcx = v9219;

    // 0x141c40a4c: mov rbx, r10
    rbx = v9219;

    // 0x141c40a8c: xor rdi, rsi
    rdi = v9302;

    // 0x141c40a93: mov rcx, rdi
    rcx = v9311;

    // 0x141c40a9a: mov r9, rdi
    r9 = v9311;

    // 0x141c40aa1: shr r9, cl
    r9 = v9326;

    // 0x141c40aa7: mov r10, r9
    r10 = v9340;

    // 0x141c40ab4: mov r9, qword ptr [rbp - 0x130]
    r9 = v2913;

    // 0x141c40abb: xor r9, rdi
    r9 = v9349;

    // 0x141c40ac2: mov rcx, r9
    rcx = v9360;

    // 0x141c40ac9: mov rdx, r9
    rdx = v9360;

    // 0x141c40ada: mov rax, r10
    rax = v9393;

    // 0x141c40af5: mov r12, qword ptr [rbp - 0x118]
    r12 = v3397;

    // 0x141c40afc: mov r8, r12
    r8 = v9426;

    // 0x141c40aff: xor r8, rdi
    r8 = t1;

    // 0x141c40b02: imul r8, rdi
    r8 = t2;

    // 0x141c40b06: mov rcx, r8
    rcx = v9437;

    // 0x141c40b09: shr rcx, 0x3c
    rcx = t3;

    // 0x141c40b0d: mov rsi, r8
    rsi = v9437;

    // 0x141c40b10: shr rsi, 0x20
    rsi = t4;

    // 0x141c40b14: shr rsi, cl
    rsi = t5;

    // 0x141c40b25: xor rsi, r8
    rsi = t6;

    // 0x141c40b28: imul rsi, rdi
    rsi = t7;

    // 0x141c40b36: mov r8, r12
    r8 = v9426;

    // 0x141c40b39: xor r8, rdi
    r8 = t8;

    // 0x141c40b3c: imul r8, rdi
    r8 = t9;

    // 0x141c40b40: mov rcx, r8
    rcx = v9506;

    // 0x141c40b43: shr rcx, 0x3c
    rcx = t10;

    // 0x141c40b47: mov r9, r8
    r9 = v9506;

    // 0x141c40b4a: shr r9, 0x20
    r9 = t11;

    // 0x141c40b4e: shr r9, cl
    r9 = t12;

    // 0x141c40b51: xor r9, r8
    r9 = t13;

    // 0x141c40b54: imul r9, rdi
    r9 = t14;

    // 0x141c40b58: xor r9, rsi
    r9 = t15;

    // 0x141c40b65: xor rdi, r9
    rdi = t16;

    // 0x141c40b72: mov r10, r12
    r10 = v9426;

    // 0x141c40b75: xor r10, r9
    r10 = t17;

    // 0x141c40b78: imul r10, r9
    r10 = t18;

    // 0x141c40b7c: mov rcx, r10
    rcx = v9573;

    // 0x141c40b7f: shr rcx, 0x3c
    rcx = t19;

    // 0x141c40b83: mov r8, r10
    r8 = v9573;

    // 0x141c40b86: shr r8, 0x20
    r8 = t20;

    // 0x141c40b8a: shr r8, cl
    r8 = t21;

    // 0x141c40b8d: xor r8, r10
    r8 = t22;

    // 0x141c40b90: imul r8, r9
    r8 = t23;

    // 0x141c40b94: xor r8, rsi
    r8 = t24;

    // 0x141c40ba1: mov r10, r12
    r10 = v9426;

    // 0x141c40ba4: mov r15, r12
    r15 = v9426;

    // 0x141c40ba7: xor r10, r9
    r10 = t25;

    // 0x141c40baa: imul r10, r9
    r10 = t26;

    // 0x141c40bae: mov rcx, r10
    rcx = v9633;

    // 0x141c40bb1: shr rcx, 0x3c
    rcx = t27;

    // 0x141c40bb5: mov rbx, r10
    rbx = v9633;

    // 0x141c40bb8: shr rbx, 0x20
    rbx = t28;

    // 0x141c40bbc: shr rbx, cl
    rbx = t29;

    // 0x141c40bc9: xor rcx, r8
    rcx = t30;

    // 0x141c40bcc: or rcx, rdi
    rcx = t31;

    // 0x141c40bcf: xor rbx, r10
    rbx = t32;

    // 0x141c40bd2: imul rbx, r9
    rbx = t33;

    // 0x141c40bd6: xor rbx, rsi
    rbx = t34;

    // 0x141c40be3: xor r10, rbx
    r10 = t35;

    // 0x141c40be6: mov r14, qword ptr [rbp - 0x150]
    r14 = v9071;

    // 0x141c40bed: add r11, r14
    r11 = v9705;

    // 0x141c40bf0: mov rdi, rax
    rdi = v9400;

    // 0x141c40bf3: sub rdi, r11
    rdi = v9715;

    // 0x141c40c07: add r11, rdi
    r11 = v9735;

    // 0x141c40c0a: mov r9, rdx
    r9 = v9466;

    // 0x141c40c0d: sub r9, r11
    r9 = v9747;

    // 0x141c40c1d: mov r12, qword ptr [rbp - 0x58]
    r12 = v3181;

    // 0x141c40c25: mov rax, qword ptr [rbp - 0x90]
    rax = v2807;

    // 0x141c40c2c: mov r13, qword ptr [rbp - 0x28]
    r13 = v3224;

    // 0x141c40c37: add r11, r9
    r11 = v9769;

    // 0x141c40c44: sub r8, r11
    r8 = v9803;

    // 0x141c40c4d: or r10, rcx
    r10 = t36;

    // 0x141c40c50: sete al
    rax = t37;

    // 0x141c40c5d: mov rbx, r15
    rbx = v9624;

    // 0x141c40c60: xor rbx, r10
    rbx = t38;

    // 0x141c40c63: imul rbx, r10
    rbx = t39;

    // 0x141c40c67: mov rcx, rbx
    rcx = v9844;

    // 0x141c40c6a: shr rcx, 0x3c
    rcx = t40;

    // 0x141c40c6e: mov rdx, rbx
    rdx = v9844;

    // 0x141c40c71: shr rdx, 0x20
    rdx = t41;

    // 0x141c40c75: shr rdx, cl
    rdx = t42;

    // 0x141c40c82: mov r15, qword ptr [rbp - 0xd0]
    r15 = v6821;

    // 0x141c40c89: mov r15, qword ptr [rcx + r15]
    r15 = v8831;

    // 0x141c40c8d: xor rdx, rbx
    rdx = t43;

    // 0x141c40c90: imul rdx, r10
    rdx = t44;

    // 0x141c40c94: xor rdx, rsi
    rdx = t45;

    // 0x141c40c9e: mov rcx, rdx
    rcx = v9890;

    // 0x141c40ca1: sub rcx, qword ptr [rbp - 0x170]
    rcx = v9908;

    // 0x141c40ca8: sub rcx, qword ptr [rbp - 0xc8]
    rcx = v9910;

    // 0x141c40caf: sub rcx, qword ptr [rbp - 0x168]
    rcx = v9918;

    // 0x141c40cb6: sub rcx, qword ptr [rbp - 0x160]
    rcx = v9926;

    // 0x141c40cbd: sub rcx, qword ptr [rbp - 0x158]
    rcx = v9934;

    // 0x141c40cc4: sub rcx, r14
    rcx = v9942;

    // 0x141c40cc7: sub rcx, rdi
    rcx = v9950;

    // 0x141c40cca: sub rcx, r9
    rcx = v9958;

    // 0x141c40ccd: sub rcx, r8
    rcx = v9966;

    // 0x141c40cda: add rdx, rcx
    rdx = t46;

    // 0x141c40cdd: add r11, qword ptr [rbp - 0x138]
    r11 = v3319;

    // 0x141c40ce4: add r11, r8
    r11 = v9992;

    // 0x141c40cf7: mov r11, r13
    r11 = v9775;

    // 0x141c40cfe: mov rbx, rax
    rbx = v10018;

    // 0x141c40d01: add rcx, rdx
    rcx = v10010;

    // 0x141c40d15: mov r8, qword ptr [rbp - 0x68]
    r8 = v4548;

    // 0x141c40d1d: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3332;

    // 0x141c40d24: mov r14, rdi
    r14 = v10060;

    // 0x141c40d27: imul rdi, rax
    rdi = t47;

    // 0x141c40d2b: mov rdx, r15
    rdx = v9877;

    // 0x141c40d2e: sub r8, r15
    r8 = v10056;

    // 0x141c40d31: mov r15, qword ptr [rbp - 0x20]
    r15 = v7517;

    // 0x141c40d35: or r15, qword ptr [rbp - 0x10]
    r15 = v7910;

    // 0x141c40d39: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5407;

    // 0x141c40d3d: or rcx, r15
    rcx = v10087;

    // 0x141c40d4c: mov r13, rdx
    r13 = v10068;

    // 0x141c40d56: sub r14, rax
    r14 = v10062;

    // 0x141c40d59: mov r10, qword ptr [rbp - 0x78]
    r10 = v8364;

    // 0x141c40d61: add rcx, r14
    rcx = v10136;

    // 0x141c40d6e: mov r9, qword ptr [rbp - 0x90]
    r9 = v2807;

    // 0x141c40d78: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2792;

    // 0x141c40d7c: sub rsi, rcx
    rsi = v10159;

    // 0x141c40d82: mov rdx, rsi
    rdx = v10169;

    // 0x141c40d85: sub r8, rcx
    r8 = v10070;

    // 0x141c40d88: mov rsi, rdi
    rsi = v10064;

    // 0x141c40d8b: sub rsi, rcx
    rsi = v10187;

    // 0x141c40d96: mov rdi, qword ptr [rbp - 0x48]
    rdi = v8852;

    // 0x141c40d9a: or rdi, qword ptr [rbp - 0x80]
    rdi = v9284;

    // 0x141c40da2: sub r8, rcx
    r8 = v10179;

    // 0x141c40da9: sub rsi, r13
    rsi = v10189;

    // 0x141c40dac: sub rsi, rcx
    rsi = v10241;

    // 0x141c40daf: sub rsi, r8
    rsi = v10249;

    // 0x141c40db2: imul rsi, r12
    rsi = v10257;

    // 0x141c40db6: mov rdi, rsi
    rdi = v10265;

    // 0x141c40db9: sub rdx, r13
    rdx = v10177;

    // 0x141c40dbc: sub rdx, rcx
    rdx = v10271;

    // 0x141c40dbf: sub rdx, r8
    rdx = v10279;

    // 0x141c40dc2: sub rdx, rsi
    rdx = t48;

    // 0x141c40dc5: mov rsi, rdx
    rsi = v10295;

    // 0x141c40dd2: add rdx, rsi
    rdx = t49;

    // 0x141c40dd5: add r14, rax
    r14 = v10111;

    // 0x141c40dd8: add r14, rcx
    r14 = v10205;

    // 0x141c40ddb: add r14, r8
    r14 = v10237;

    // 0x141c40dde: add r14, rdi
    r14 = v10269;

    // 0x141c40de8: mov rax, rbx
    rax = v10031;

    // 0x141c40deb: or rax, qword ptr [rbp - 0x40]
    rax = v9777;

    // 0x141c40df7: add r14, rdx
    r14 = v10339;

    // 0x141c40e2f: mov rax, r11
    rax = v10025;

    // 0x141c40e38: or rax, rbx
    rax = v10031;

    // 0x141c40e47: mov sil, byte ptr [rbp - 3]
    rsi = t50;

    // 0x141c40e4b: or sil, byte ptr [rbp - 2]
    rsi = t50;

    // 0x141c40e4f: or sil, byte ptr [rbp - 1]
    rsi = t50;

    // 0x141c40e53: mov dil, byte ptr [rbp - 4]
    rdi = t51;

    // 0x141c40e57: or dil, byte ptr [rbp - 0xc0]
    rdi = t51;

    // 0x141c40e62: or dil, r13b
    rdi = t51;

    // 0x141c40e68: mov r8, r10
    r8 = v10134;

    // 0x141c40e70: mov r10, qword ptr [rbp - 0x188]
    r10 = v7457;

    // 0x141c40e89: and dil, sil
    rdi = t51;

    // 0x141c40e8c: and dil, bl
    rdi = t51;

    // 0x141c40e95: or rdi, rax
    rdi = v10455;

    // 0x141c40eb7: mov rax, rdi
    rax = v10580;

    // 0x141c40ebd: add rdx, rsi
    rdx = v10600;

    // 0x141c40eca: add rax, rsi
    rax = v10621;

    // 0x141c40ed7: adc rsi, rdx
    rsi = v10631;

    // 0x141c40ee4: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v6992;

    // 0x141c40eeb: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v7069;

    // 0x141c40ef6: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3358;

    // 0x141c40f01: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3345;

    // 0x141c40f16: add rdx, rdi
    rdx = v10666;

    // 0x141c40f19: add rdx, rsi
    rdx = v10660;

    // 0x141c40f23: mov rax, qword ptr [rbp - 0x1d0]
    rax = v4823;

    // 0x141c40f31: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3573;

    // 0x141c40f38: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3371;

    // 0x141c40f3f: sub rsi, rdx
    rsi = v10724;

    // 0x141c40f42: mov rdi, qword ptr [rbp - 0x68]
    rdi = v10211;

    // 0x141c40f46: or rdi, qword ptr [rbp - 0x58]
    rdi = v3181;

    // 0x141c40f5c: mov rax, qword ptr [rbp - 0x30]
    rax = v10089;

    // 0x141c40f6d: mov rax, r9
    rax = v10779;

    // 0x141c40f70: or rax, rdi
    rax = v10797;

    // 0x141c40f73: imul rax, rsi
    rax = v10726;

    // 0x141c40f77: mov r11, qword ptr [rbp - 0x128]
    r11 = v3449;

    // 0x141c40f7e: sub r11, rdx
    r11 = v10810;

    // 0x141c40f81: sub r11, rax
    r11 = t52;

    // 0x141c40f84: add rax, rdx
    rax = v10806;

    // 0x141c40f87: mov r9, qword ptr [rbp - 0x70]
    r9 = v10360;

    // 0x141c40f8f: add r11, rax
    r11 = v10828;

    // 0x141c40fa4: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4245;

    // 0x141c40fb2: mov r12, r8
    r12 = v10519;

    // 0x141c40fb5: mov r10, qword ptr [rbp - 0x60]
    r10 = v4991;

    // 0x141c40fef: or r13, r9
    r13 = v10836;

    // 0x141c4100a: add rcx, rax
    rcx = v10992;

    // 0x141c41026: mov r8, qword ptr [rbp - 0x118]
    r8 = v3397;

    // 0x141c4102d: mov rax, r8
    rax = v11019;

    // 0x141c41030: imul rax, rdx
    rax = t53;

    // 0x141c41037: imul rdx, r8
    rdx = t54;

    // 0x141c41045: imul r8, rcx
    r8 = t55;

    // 0x141c41049: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5426;

    // 0x141c41051: add rcx, rax
    rcx = v11023;

    // 0x141c41054: lea rsi, [rbx + rax]
    rsi = v11023;

    // 0x141c41058: mov rax, rdi
    rax = v10868;

    // 0x141c4105f: add r8, rax
    r8 = v11040;

    // 0x141c41062: sub rcx, rax
    rcx = v11050;

    // 0x141c41069: add rax, r15
    rax = v11082;

    // 0x141c4106c: sub rdx, rax
    rdx = v11034;

    // 0x141c4106f: mov rdi, rdx
    rdi = v11094;

    // 0x141c41076: sub rcx, r15
    rcx = v11074;

    // 0x141c41079: sub rcx, rdi
    rcx = v11108;

    // 0x141c4107c: add rax, rdi
    rax = v11104;

    // 0x141c4107f: sub rsi, rax
    rsi = v11058;

    // 0x141c41086: sub rcx, rsi
    rcx = v11116;

    // 0x141c4108e: sub rdx, rdi
    rdx = v11094;

    // 0x141c41091: sub rdx, rsi
    rdx = v11156;

    // 0x141c41094: add r15, r8
    r15 = v11066;

    // 0x141c41097: add r15, rdi
    r15 = v11172;

    // 0x141c4109d: sub rax, rsi
    rax = v11188;

    // 0x141c410a0: add r15, rsi
    r15 = v11180;

    // 0x141c410a3: sub rax, rcx
    rax = v11196;

    // 0x141c410a6: sub rdx, rcx
    rdx = v11164;

    // 0x141c410a9: add r15, rcx
    r15 = v11204;

    // 0x141c410b1: sub rdx, rax
    rdx = v11220;

    // 0x141c410b4: add r15, rax
    r15 = v11228;

    // 0x141c410b7: mov r10, r9
    r10 = v10836;

    // 0x141c410be: add r15, rdx
    r15 = v11248;

    // 0x141c410d9: add r12, rax
    r12 = v11276;

    // 0x141c410dc: imul r12, qword ptr [rbp - 0x1f0]
    r12 = t56;

    // 0x141c410e4: mov rax, rbx
    rax = v11044;

    // 0x141c410f6: mov rdi, rsi
    rdi = v11312;

    // 0x141c41105: or rcx, rdi
    rcx = v11322;

    // 0x141c41140: mov r8, qword ptr [rbp - 0x120]
    r8 = v2673;

    // 0x141c41147: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v10033;

    // 0x141c41155: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v10694;

    // 0x141c41160: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v10670;

    // 0x141c4116f: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v11002;

    // 0x141c4119b: or rcx, rsi
    rcx = v11571;

    // 0x141c4119e: mov rax, qword ptr [rbp - 0x28]
    rax = v10736;

    // 0x141c411a2: or rax, r10
    rax = v11585;

    // 0x141c411ac: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v3436;

    // 0x141c411b3: sub rdx, rcx
    rdx = v11601;

    // 0x141c411b6: imul rdx, rax
    rdx = v11603;

    // 0x141c411ba: add rdx, rcx
    rdx = v11611;

    // 0x141c411c4: mov rcx, qword ptr [rbp - 0x208]
    rcx = v2794;

    // 0x141c411cb: mov rdx, qword ptr [rbp - 0x180]
    rdx = v8831;

    // 0x141c411d2: sub rcx, rdx
    rcx = v11634;

    // 0x141c411d9: add rcx, rdx
    rcx = v11636;

    // 0x141c411fb: add rdi, rax
    rdi = v11675;

    // 0x141c411fe: imul rdi, qword ptr [rbp - 0x128]
    rdi = t57;

    // 0x141c41210: mov r9, qword ptr [rbp - 0x88]
    r9 = v5982;

    // 0x141c41217: mov rsi, r9
    rsi = v11691;

    // 0x141c4121a: xor rsi, rax
    rsi = v11689;

    // 0x141c41221: mov rcx, rsi
    rcx = v11702;

    // 0x141c41228: mov rdx, rsi
    rdx = v11702;

    // 0x141c41243: xor r9, rdi
    r9 = v11742;

    // 0x141c4124a: mov rcx, r9
    rcx = v11751;

    // 0x141c41251: mov r8, r9
    r8 = v11751;

    // 0x141c4128a: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3573;

    // 0x141c412a1: mov r14, qword ptr [rbp - 0xf8]
    r14 = v4245;

    // 0x141c412ac: mov r13, rdx
    r13 = v11839;

    // 0x141c412bd: add rax, r14
    rax = v11820;

    // 0x141c412da: mov r11, qword ptr [rbp - 0x50]
    r11 = v5426;

    // 0x141c412de: mov r10, r11
    r10 = v11889;

    // 0x141c412e1: xor r10, rdi
    r10 = v11887;

    // 0x141c412e8: mov rcx, r10
    rcx = v11900;

    // 0x141c412ef: mov r8, r10
    r8 = v11900;

    // 0x141c41306: xor r11, r10
    r11 = v11936;

    // 0x141c4130d: mov rcx, r11
    rcx = v11945;

    // 0x141c41314: mov rbx, r11
    rbx = v11945;

    // 0x141c41339: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7517;

    // 0x141c41348: sub rcx, rsi
    rcx = v12015;

    // 0x141c41358: mov r12, rdi
    r12 = v12033;

    // 0x141c41360: mov r15, qword ptr [rbp - 0x200]
    r15 = v3462;

    // 0x141c41367: sub r15, rax
    r15 = t58;

    // 0x141c4136a: sub r15, rsi
    r15 = v12049;

    // 0x141c4136d: sub r15, r12
    r15 = v12057;

    // 0x141c41370: add r15, r9
    r15 = t59;

    // 0x141c41373: add r14, rsi
    r14 = v12007;

    // 0x141c41376: sub r13, r14
    r13 = v11853;

    // 0x141c41380: mov r8, r15
    r8 = v12073;

    // 0x141c41392: mov r13, qword ptr [rbp - 0x130]
    r13 = v2913;

    // 0x141c41399: mov r11, r13
    r11 = v12116;

    // 0x141c4139c: xor r11, r9
    r11 = v12114;

    // 0x141c413a3: mov rcx, r11
    rcx = v12127;

    // 0x141c413aa: mov r10, r11
    r10 = v12127;

    // 0x141c413b4: sub rdi, r12
    rdi = v12033;

    // 0x141c413b7: sub rdi, r8
    rdi = v12156;

    // 0x141c413c4: xor r13, rbx
    r13 = v12172;

    // 0x141c413cb: mov rcx, r13
    rcx = v12181;

    // 0x141c413d2: mov r14, r13
    r14 = v12181;

    // 0x141c41408: mov r10, qword ptr [rbp - 0x98]
    r10 = v12089;

    // 0x141c4140f: sub r10, r12
    r10 = v12254;

    // 0x141c41415: sub r9, rsi
    r9 = v12264;

    // 0x141c4141c: sub r9, r12
    r9 = v12272;

    // 0x141c4141f: sub r10, r8
    r10 = v12256;

    // 0x141c41422: mov r11, qword ptr [rbp - 0x60]
    r11 = v4991;

    // 0x141c4142a: sub rdx, rcx
    rdx = v11879;

    // 0x141c4142d: sub rdx, r8
    rdx = v12304;

    // 0x141c41430: sub rdx, r10
    rdx = v12312;

    // 0x141c41438: sub rdi, r10
    rdi = v12164;

    // 0x141c4143b: sub rdi, rdx
    rdi = v12332;

    // 0x141c41443: sub r9, r8
    r9 = v12282;

    // 0x141c41446: sub r9, r10
    r9 = v12352;

    // 0x141c41449: sub r9, rdx
    r9 = v12360;

    // 0x141c4144c: sub r9, rdi
    r9 = v12368;

    // 0x141c4145c: add r10, r8
    r10 = v12110;

    // 0x141c4145f: add rax, rcx
    rax = v11861;

    // 0x141c41462: sub r15, r10
    r15 = v12073;

    // 0x141c41465: add rax, r10
    rax = v12402;

    // 0x141c41468: sub r15, rdx
    r15 = v12410;

    // 0x141c4146b: add rax, rdx
    rax = v12418;

    // 0x141c4146e: sub r15, rdi
    r15 = v12426;

    // 0x141c41471: add rax, rdi
    rax = v12434;

    // 0x141c41474: mov r14, qword ptr [rbp - 0x58]
    r14 = v3181;

    // 0x141c4147c: sub r15, rsi
    r15 = v12442;

    // 0x141c4147f: add rax, rsi
    rax = v12450;

    // 0x141c4148f: mov r9, qword ptr [rbp - 0x70]
    r9 = v10360;

    // 0x141c41497: add rcx, r15
    rcx = v12492;

    // 0x141c4149a: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x141c414b3: mov r10, qword ptr [rbp - 0xd8]
    r10 = v10580;

    // 0x141c414c8: mov rax, r10
    rax = v12519;

    // 0x141c414ce: add rdx, rcx
    rdx = v12521;

    // 0x141c414db: add rax, rcx
    rax = v12542;

    // 0x141c414e8: adc rcx, rdx
    rcx = v12552;

    // 0x141c414eb: mov rdx, qword ptr [rbp - 0x210]
    rdx = v3488;

    // 0x141c414f6: mov rsi, qword ptr [rbp - 0x218]
    rsi = v3475;

    // 0x141c41504: add rdx, rsi
    rdx = v12570;

    // 0x141c41507: add rdx, rcx
    rdx = v12564;

    // 0x141c4151a: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2807;

    // 0x141c41527: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5426;

    // 0x141c41537: mov rsi, qword ptr [rbp - 0x220]
    rsi = v3501;

    // 0x141c4153e: imul rax, rsi
    rax = t60;

    // 0x141c41542: sub rax, rdi
    rax = v12647;

    // 0x141c41545: mov rbx, qword ptr [rbp - 0x30]
    rbx = v10089;

    // 0x141c41549: mov rdx, rbx
    rdx = v12659;

    // 0x141c4154c: imul rdx, rax
    rdx = v12651;

    // 0x141c41550: lea rcx, [rdi + rdx]
    rcx = v12663;

    // 0x141c41554: sub rsi, rcx
    rsi = t61;

    // 0x141c41557: mov r13, qword ptr [rbp - 0x78]
    r13 = v8364;

    // 0x141c4155f: add rdx, rsi
    rdx = v12663;

    // 0x141c41562: mov r8, qword ptr [rbp - 0x178]
    r8 = v10068;

    // 0x141c41569: sub r8, rdx
    r8 = t62;

    // 0x141c4156c: sub r8, rdi
    r8 = v12693;

    // 0x141c4156f: sub rax, rdx
    rax = t63;

    // 0x141c41572: neg rdx
    rdx = t62;

    // 0x141c41579: sub rax, rdx
    rax = v12709;

    // 0x141c4157c: mov r15, qword ptr [rbp - 0x28]
    r15 = v10736;

    // 0x141c41580: imul rax, r15
    rax = v12729;

    // 0x141c41584: sub r8, rdx
    r8 = v12701;

    // 0x141c41587: sub r8, rax
    r8 = t64;

    // 0x141c4158e: add rsi, rcx
    rsi = v12667;

    // 0x141c41591: add rsi, rdx
    rsi = v12763;

    // 0x141c41594: add rsi, rax
    rsi = t65;

    // 0x141c41597: add rsi, r8
    rsi = v12779;

    // 0x141c415ba: mov rax, r10
    rax = v12519;

    // 0x141c415c0: add rdx, rcx
    rdx = v12808;

    // 0x141c415cd: add rax, rcx
    rax = v12829;

    // 0x141c415da: adc rcx, rdx
    rcx = v12839;

    // 0x141c415dd: mov rdx, qword ptr [rbp - 0x228]
    rdx = v3527;

    // 0x141c415e8: mov rsi, qword ptr [rbp - 0x230]
    rsi = v3514;

    // 0x141c415f6: add rdx, rsi
    rdx = v12857;

    // 0x141c415f9: add rdx, rcx
    rdx = v12851;

    // 0x141c4160c: mov rax, qword ptr [rbp - 0x1c8]
    rax = v7610;

    // 0x141c41618: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v7981;

    // 0x141c4161f: sub rdx, rax
    rdx = v12910;

    // 0x141c41634: add rdx, rax
    rdx = v12906;

    // 0x141c41637: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v8963;

    // 0x141c4163e: sub rcx, rdx
    rcx = v12942;

    // 0x141c41653: mov rax, qword ptr [rbp - 0x198]
    rax = v9393;

    // 0x141c4165a: sub rax, rdx
    rax = v12966;

    // 0x141c4165d: sub rax, rcx
    rax = v12968;

    // 0x141c41672: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v9466;

    // 0x141c41679: sub rdi, rdx
    rdi = v12998;

    // 0x141c4167c: sub rdi, rcx
    rdi = v13000;

    // 0x141c4167f: sub rdi, rax
    rdi = v13008;

    // 0x141c41682: mov rsi, rax
    rsi = v12994;

    // 0x141c41696: mov rax, qword ptr [rbp - 0xd0]
    rax = v9890;

    // 0x141c4169d: sub rax, rdx
    rax = v13040;

    // 0x141c416a0: sub rax, rcx
    rax = v13042;

    // 0x141c416a3: sub rax, rsi
    rax = v13050;

    // 0x141c416a6: sub rax, rdi
    rax = v13058;

    // 0x141c416a9: mov r8, rax
    r8 = v13066;

    // 0x141c416b6: add rax, r8
    rax = t66;

    // 0x141c416b9: add rdx, qword ptr [rbp - 0x138]
    rdx = v3319;

    // 0x141c416c0: add rdx, rcx
    rdx = v13086;

    // 0x141c416c3: add rdx, rsi
    rdx = v13094;

    // 0x141c416c6: mov r10, qword ptr [rbp - 0xc8]
    r10 = v10031;

    // 0x141c416d1: add rdx, rdi
    rdx = v13102;

    // 0x141c416e1: add rcx, rax
    rcx = v13126;

    // 0x141c41700: imul rax, rbx
    rax = v13155;

    // 0x141c41715: sub rax, rdx
    rax = v13157;

    // 0x141c41718: mov rsi, rax
    rsi = v13175;

    // 0x141c4171f: sub rax, rsi
    rax = v13175;

    // 0x141c4172a: sub rax, rdi
    rax = v13189;

    // 0x141c4173f: imul rbx, rcx
    rbx = v13153;

    // 0x141c41743: sub rax, r8
    rax = v13203;

    // 0x141c41754: add rbx, rdx
    rbx = v13249;

    // 0x141c41757: add rbx, rsi
    rbx = v13257;

    // 0x141c4175a: add rbx, rdi
    rbx = v13265;

    // 0x141c4175d: add rbx, r8
    rbx = v13273;

    // 0x141c41760: add rbx, rax
    rbx = v13281;

    // 0x141c4177e: pop rbp
    rbp = v2057;

    // 0x1412ef03f: mov rbp, rsp
    rbp = v13328;

    // 0x1412ef042: sub rsp, 0x290
    rsp = 0x7fff001feba0;

    // 0x1412ef049: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1412ef051: mov r9, qword ptr [r12 + 0xf0]
    r9 = v11650;

    // 0x1412ef059: mov rcx, qword ptr [r12 + 0x198]
    rcx = v13134;

    // 0x1412ef0b7: mov rsi, r9
    rsi = v13352;

    // 0x1412ef0ba: xor rsi, rax
    rsi = v13456;

    // 0x1412ef0c1: mov rcx, rsi
    rcx = v13467;

    // 0x1412ef0c8: mov rbx, rsi
    rbx = v13467;

    // 0x1412ef0dc: mov r10, r9
    r10 = v13352;

    // 0x1412ef0df: xor r10, r8
    r10 = v13496;

    // 0x1412ef0e6: mov rcx, r10
    rcx = v13507;

    // 0x1412ef0ed: mov r11, r10
    r11 = v13507;

    // 0x1412ef127: mov rsi, r9
    rsi = v13352;

    // 0x1412ef12a: xor rsi, rax
    rsi = v13581;

    // 0x1412ef131: mov rcx, rsi
    rcx = v13592;

    // 0x1412ef138: mov r8, rsi
    r8 = v13592;

    // 0x1412ef172: mov rsi, r9
    rsi = v13352;

    // 0x1412ef175: xor rsi, rax
    rsi = v13666;

    // 0x1412ef17c: mov rcx, rsi
    rcx = v13677;

    // 0x1412ef183: mov r8, rsi
    r8 = v13677;

    // 0x1412ef1b8: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1412ef1ca: mov r10, rax
    r10 = v13761;

    // 0x1412ef1cd: mov rbx, rax
    rbx = v13761;

    // 0x1412ef1d0: xor r10, r8
    r10 = t67;

    // 0x1412ef1d3: imul r10, r8
    r10 = t68;

    // 0x1412ef1d7: mov rcx, r10
    rcx = v13776;

    // 0x1412ef1da: shr rcx, 0x3c
    rcx = t69;

    // 0x1412ef1de: mov rax, r10
    rax = v13776;

    // 0x1412ef1e1: shr rax, 0x20
    rax = t70;

    // 0x1412ef1e5: shr rax, cl
    rax = t71;

    // 0x1412ef1e8: xor rax, r10
    rax = t72;

    // 0x1412ef1eb: imul rax, r8
    rax = t73;

    // 0x1412ef1f9: mov r10, rbx
    r10 = v13767;

    // 0x1412ef1fc: mov r13, rbx
    r13 = v13767;

    // 0x1412ef1ff: xor r10, r8
    r10 = t74;

    // 0x1412ef202: imul r10, r8
    r10 = t75;

    // 0x1412ef206: mov rcx, r10
    rcx = v13829;

    // 0x1412ef209: shr rcx, 0x3c
    rcx = t76;

    // 0x1412ef20d: mov r15, r10
    r15 = v13829;

    // 0x1412ef210: shr r15, 0x20
    r15 = t77;

    // 0x1412ef214: shr r15, cl
    r15 = t78;

    // 0x1412ef217: xor r15, r10
    r15 = t79;

    // 0x1412ef21a: imul r15, r8
    r15 = t80;

    // 0x1412ef225: mov rbx, rcx
    rbx = v13871;

    // 0x1412ef22c: xor rax, r15
    rax = t81;

    // 0x1412ef23e: sete sil
    rsi = t82;

    // 0x1412ef242: mov r10d, esi
    r10 = t83;

    // 0x1412ef255: mov rsi, r13
    rsi = v13820;

    // 0x1412ef25f: xor rsi, rax
    rsi = t84;

    // 0x1412ef262: imul rsi, rax
    rsi = t85;

    // 0x1412ef266: mov rcx, rsi
    rcx = v13949;

    // 0x1412ef269: shr rcx, 0x3c
    rcx = t86;

    // 0x1412ef26d: mov r8, rsi
    r8 = v13949;

    // 0x1412ef270: shr r8, 0x20
    r8 = t87;

    // 0x1412ef274: shr r8, cl
    r8 = t88;

    // 0x1412ef277: xor r8, rsi
    r8 = t89;

    // 0x1412ef27a: imul r8, rax
    r8 = t90;

    // 0x1412ef27e: xor r8, r15
    r8 = t91;

    // 0x1412ef297: sete cl
    rcx = t92;

    // 0x1412ef29a: mov r11d, ecx
    r11 = t93;

    // 0x1412ef2ad: mov rsi, r13
    rsi = v13820;

    // 0x1412ef2b0: xor rsi, rax
    rsi = t94;

    // 0x1412ef2b3: imul rsi, rax
    rsi = t95;

    // 0x1412ef2b7: mov rcx, rsi
    rcx = v14047;

    // 0x1412ef2ba: shr rcx, 0x3c
    rcx = t96;

    // 0x1412ef2be: mov r8, rsi
    r8 = v14047;

    // 0x1412ef2c1: shr r8, 0x20
    r8 = t97;

    // 0x1412ef2c5: shr r8, cl
    r8 = t98;

    // 0x1412ef2c8: xor r8, rsi
    r8 = t99;

    // 0x1412ef2cb: imul r8, rax
    r8 = t100;

    // 0x1412ef2cf: mov esi, r11d
    rsi = t93;

    // 0x1412ef2d2: and esi, r10d
    rsi = t101;

    // 0x1412ef2d5: xor r8, r15
    r8 = t102;

    // 0x1412ef2e7: sete cl
    rcx = t103;

    // 0x1412ef2ea: mov eax, ecx
    rax = t104;

    // 0x1412ef310: and esi, eax
    rsi = t105;

    // 0x1412ef316: or esi, ebx
    rsi = t106;

    // 0x1412ef318: imul rdi, rsi
    rdi = t107;

    // 0x1412ef31c: mov r14, rsi
    r14 = v14192;

    // 0x1412ef31f: add rcx, rdi
    rcx = t108;

    // 0x1412ef331: mov rbx, r9
    rbx = v13352;

    // 0x1412ef33e: mov rdx, r9
    rdx = v13352;

    // 0x1412ef341: mov r15, r9
    r15 = v13352;

    // 0x1412ef35d: or r8, rax
    r8 = v14230;

    // 0x1412ef360: mov rax, qword ptr [r12]
    rax = v11450;

    // 0x1412ef36b: mov rax, qword ptr [r12 + 8]
    rax = v10382;

    // 0x1412ef374: mov rax, qword ptr [r12 + 0x18]
    rax = v11474;

    // 0x1412ef380: mov rax, qword ptr [r12 + 0x10]
    rax = v11487;

    // 0x1412ef38c: mov rax, qword ptr [r12 + 0x48]
    rax = v11511;

    // 0x1412ef398: mov rax, qword ptr [r12 + 0x50]
    rax = v11262;

    // 0x1412ef3a4: mov rax, qword ptr [r12 + 0x88]
    rax = v11286;

    // 0x1412ef3b3: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1412ef3c2: mov rax, qword ptr [r12 + 0xf8]
    rax = v11685;

    // 0x1412ef3d1: mov rax, qword ptr [r12 + 0x150]
    rax = v12496;

    // 0x1412ef3e0: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1412ef3ef: mov rax, qword ptr [r12 + 0x168]
    rax = v12587;

    // 0x1412ef3fe: mov rax, qword ptr [r12 + 0x160]
    rax = v12574;

    // 0x1412ef40d: mov rax, qword ptr [r12 + 0x170]
    rax = v12787;

    // 0x1412ef41c: mov rax, qword ptr [r12 + 0x180]
    rax = v12874;

    // 0x1412ef42b: mov rax, qword ptr [r12 + 0x178]
    rax = v12861;

    // 0x1412ef43a: mov r13, r10
    r13 = v14133;

    // 0x1412ef43d: mov rax, qword ptr [rcx + r10]
    rax = v10670;

    // 0x1412ef44b: mov r11, rax
    r11 = v14501;

    // 0x1412ef44e: mov r9, rax
    r9 = v14501;

    // 0x1412ef451: xor r11, rsi
    r11 = v14503;

    // 0x1412ef458: mov rcx, r11
    rcx = v14516;

    // 0x1412ef45f: mov rax, r11
    rax = v14516;

    // 0x1412ef47a: mov r10, r9
    r10 = v14507;

    // 0x1412ef47d: xor r10, r12
    r10 = v14556;

    // 0x1412ef484: mov rcx, r10
    rcx = v14567;

    // 0x1412ef48b: mov rdi, r10
    rdi = v14567;

    // 0x1412ef4d9: mov rsi, r9
    rsi = v14507;

    // 0x1412ef4e3: xor rsi, rax
    rsi = v14671;

    // 0x1412ef4ea: mov rcx, rsi
    rcx = v14693;

    // 0x1412ef4f1: mov r10, rsi
    r10 = v14693;

    // 0x1412ef505: mov r13, rdi
    r13 = v14614;

    // 0x1412ef52f: mov rsi, r9
    rsi = v14507;

    // 0x1412ef532: xor rsi, rax
    rsi = v14779;

    // 0x1412ef539: mov rcx, rsi
    rcx = v14790;

    // 0x1412ef540: mov r10, rsi
    r10 = v14790;

    // 0x1412ef57d: or r14d, eax
    r14 = t109;

    // 0x1412ef580: imul r11, r14
    r11 = t110;

    // 0x1412ef588: add r11, r8
    r11 = t111;

    // 0x1412ef58b: mov rcx, qword ptr [rbp - 0x38]
    rcx = v13384;

    // 0x1412ef5ae: or rdx, rax
    rdx = v14928;

    // 0x1412ef5b8: mov rax, rdi
    rax = v14965;

    // 0x1412ef5c8: imul rax, r14
    rax = t112;

    // 0x1412ef5cc: add rax, rdx
    rax = t113;

    // 0x1412ef5d3: mov rcx, qword ptr [rbp - 0x180]
    rcx = v14356;

    // 0x1412ef5da: mov r14, rcx
    r14 = v15003;

    // 0x1412ef5dd: shr r14, 0x23
    r14 = t114;

    // 0x1412ef5e1: add rcx, 0x18
    rcx = t115;

    // 0x1412ef5e5: and rcx, r8
    rcx = t116;

    // 0x1412ef5ec: adc r14d, 0
    r14 = t117;

    // 0x1412ef5f0: shl r14, 0x23
    r14 = t118;

    // 0x1412ef5f4: or r14, rcx
    r14 = t119;

    // 0x1412ef5f7: mov rcx, rsi
    rcx = v14977;

    // 0x1412ef602: sub rdi, r14
    rdi = t120;

    // 0x1412ef609: sub r14, rcx
    r14 = t121;

    // 0x1412ef60c: mov rax, qword ptr [rbp - 0xd8]
    rax = v14343;

    // 0x1412ef613: mov rdi, rax
    rdi = v15093;

    // 0x1412ef61d: mov r13, qword ptr [rbp - 0xc0]
    r13 = v14421;

    // 0x1412ef624: lea r9, [rax + r13]
    r9 = t122;

    // 0x1412ef628: mov rax, r9
    rax = v15117;

    // 0x1412ef62b: and rax, r8
    rax = t123;

    // 0x1412ef700: mov rax, rdi
    rax = v15464;

    // 0x1412ef706: mov rcx, rax
    rcx = v15484;

    // 0x1412ef716: sub r9, rdi
    r9 = v15117;

    // 0x1412ef719: shr r13, 0x23
    r13 = t124;

    // 0x1412ef71d: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v14343;

    // 0x1412ef728: mov r8, qword ptr [rbp - 0x28]
    r8 = v15097;

    // 0x1412ef733: adc edi, r13d
    rdi = t125;

    // 0x1412ef741: adc edi, -1
    rdi = t126;

    // 0x1412ef744: and r9, rsi
    r9 = t127;

    // 0x1412ef74a: adc edi, 0
    rdi = t128;

    // 0x1412ef74d: shl rdi, 0x23
    rdi = t129;

    // 0x1412ef751: or rdi, r9
    rdi = t130;

    // 0x1412ef75e: mov rdx, rdi
    rdx = v15605;

    // 0x1412ef761: xor rdx, rax
    rdx = t131;

    // 0x1412ef764: imul rdx, rax
    rdx = t132;

    // 0x1412ef768: mov rcx, rdx
    rcx = v15623;

    // 0x1412ef76b: shr rcx, 0x3c
    rcx = t133;

    // 0x1412ef76f: mov rsi, rdx
    rsi = v15623;

    // 0x1412ef772: shr rsi, 0x20
    rsi = t134;

    // 0x1412ef776: shr rsi, cl
    rsi = t135;

    // 0x1412ef779: xor rsi, rdx
    rsi = t136;

    // 0x1412ef77c: mov r9, rsi
    r9 = v15652;

    // 0x1412ef789: mov rsi, rdi
    rsi = v15605;

    // 0x1412ef78c: mov r8, rdi
    r8 = v15605;

    // 0x1412ef78f: xor rsi, rdx
    rsi = t137;

    // 0x1412ef792: imul rsi, rdx
    rsi = t138;

    // 0x1412ef796: mov rcx, rsi
    rcx = v15674;

    // 0x1412ef799: shr rcx, 0x3c
    rcx = t139;

    // 0x1412ef79d: mov rdi, rsi
    rdi = v15674;

    // 0x1412ef7a0: shr rdi, 0x20
    rdi = t140;

    // 0x1412ef7a4: shr rdi, cl
    rdi = t141;

    // 0x1412ef7a7: imul r9, rax
    r9 = t142;

    // 0x1412ef7ab: xor rdi, rsi
    rdi = t143;

    // 0x1412ef7ae: imul rdi, rdx
    rdi = t144;

    // 0x1412ef7b2: xor rdi, r9
    rdi = t145;

    // 0x1412ef7c4: sete cl
    rcx = t146;

    // 0x1412ef7c7: mov edi, ecx
    rdi = t147;

    // 0x1412ef7d9: mov rdx, r8
    rdx = v15665;

    // 0x1412ef7e3: xor rdx, rax
    rdx = t148;

    // 0x1412ef7e6: imul rdx, rax
    rdx = t149;

    // 0x1412ef7ea: mov rcx, rdx
    rcx = v15776;

    // 0x1412ef7ed: shr rcx, 0x3c
    rcx = t150;

    // 0x1412ef7f1: mov rsi, rdx
    rsi = v15776;

    // 0x1412ef7f4: shr rsi, 0x20
    rsi = t151;

    // 0x1412ef7f8: shr rsi, cl
    rsi = t152;

    // 0x1412ef7fb: xor rsi, rdx
    rsi = t153;

    // 0x1412ef7fe: imul rsi, rax
    rsi = t154;

    // 0x1412ef802: xor rsi, r9
    rsi = t155;

    // 0x1412ef805: mov r10, r9
    r10 = v15703;

    // 0x1412ef81e: sete cl
    rcx = t156;

    // 0x1412ef821: mov r9, rcx
    r9 = v15853;

    // 0x1412ef835: mov rdx, r8
    rdx = v15665;

    // 0x1412ef838: xor rdx, rax
    rdx = t157;

    // 0x1412ef83b: imul rdx, rax
    rdx = t158;

    // 0x1412ef83f: mov rcx, rdx
    rcx = v15879;

    // 0x1412ef842: shr rcx, 0x3c
    rcx = t159;

    // 0x1412ef846: mov rsi, rdx
    rsi = v15879;

    // 0x1412ef849: shr rsi, 0x20
    rsi = t160;

    // 0x1412ef84d: shr rsi, cl
    rsi = t161;

    // 0x1412ef850: xor rsi, rdx
    rsi = t162;

    // 0x1412ef853: imul rsi, rax
    rsi = t163;

    // 0x1412ef857: and r9d, edi
    r9 = t164;

    // 0x1412ef85a: xor rsi, r10
    rsi = t165;

    // 0x1412ef86f: sete al
    rax = t166;

    // 0x1412ef878: and r9d, eax
    r9 = t167;

    // 0x1412ef87f: mov r10, qword ptr [rbp - 0x18]
    r10 = v14888;

    // 0x1412ef883: or r10d, r9d
    r10 = t168;

    // 0x1412ef886: mov rax, qword ptr [rbp - 0x40]
    rax = v15066;

    // 0x1412ef88a: imul rax, r10
    rax = t169;

    // 0x1412ef88e: add rax, r14
    rax = t170;

    // 0x1412ef891: mov rcx, rax
    rcx = v15990;

    // 0x1412ef89e: mov r14, qword ptr [rbp - 0x168]
    r14 = v13354;

    // 0x1412ef8a8: mov r9, qword ptr [rbp - 0x48]
    r9 = v13408;

    // 0x1412ef8ac: mov rax, r9
    rax = v16011;

    // 0x1412ef8d8: mov rdx, rax
    rdx = v16039;

    // 0x1412ef8db: mov r8, rax
    r8 = v16039;

    // 0x1412ef8de: xor rdx, rsi
    rdx = v16041;

    // 0x1412ef8e5: mov rcx, rdx
    rcx = v16054;

    // 0x1412ef8ec: mov rax, rdx
    rax = v16054;

    // 0x1412ef903: mov rdx, r8
    rdx = v16045;

    // 0x1412ef906: xor r8, rdi
    r8 = v16090;

    // 0x1412ef90d: mov rcx, r8
    rcx = v16101;

    // 0x1412ef914: mov rbx, r8
    rbx = v16101;

    // 0x1412ef92c: mov r8, rbx
    r8 = v16141;

    // 0x1412ef954: mov rsi, rdx
    rsi = v16092;

    // 0x1412ef95e: xor rsi, rax
    rsi = v16182;

    // 0x1412ef965: mov rcx, rsi
    rcx = v16204;

    // 0x1412ef96c: mov rdi, rsi
    rdi = v16204;

    // 0x1412ef980: mov r15, r8
    r15 = v16152;

    // 0x1412ef9af: mov rsi, rdx
    rsi = v16092;

    // 0x1412ef9b2: xor rsi, rax
    rsi = v16292;

    // 0x1412ef9b9: mov rcx, rsi
    rcx = v16303;

    // 0x1412ef9c0: mov rdi, rsi
    rdi = v16303;

    // 0x1412efa08: mov rax, r10
    rax = v15977;

    // 0x1412efa0b: or eax, esi
    rax = t171;

    // 0x1412efa11: imul r11, rax
    r11 = t172;

    // 0x1412efa15: add rdx, r11
    rdx = t173;

    // 0x1412efa25: mov rcx, r9
    rcx = v16011;

    // 0x1412efa28: mov r13, r9
    r13 = v16011;

    // 0x1412efa45: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v14421;

    // 0x1412efa4c: mov rbx, rsi
    rbx = v16487;

    // 0x1412efa4f: xor rbx, rdi
    rbx = t174;

    // 0x1412efa52: imul rbx, rdi
    rbx = t175;

    // 0x1412efa56: mov rcx, rbx
    rcx = v16498;

    // 0x1412efa59: shr rcx, 0x3c
    rcx = t176;

    // 0x1412efa5d: mov r10, rbx
    r10 = v16498;

    // 0x1412efa60: shr r10, 0x20
    r10 = t177;

    // 0x1412efa64: shr r10, cl
    r10 = t178;

    // 0x1412efa71: mov rax, rsi
    rax = v16487;

    // 0x1412efa74: xor rax, r8
    rax = t179;

    // 0x1412efa77: imul rax, r8
    rax = t180;

    // 0x1412efa7b: mov rcx, rax
    rcx = v16538;

    // 0x1412efa7e: shr rcx, 0x3c
    rcx = t181;

    // 0x1412efa82: mov r9, rax
    r9 = v16538;

    // 0x1412efa85: shr r9, 0x20
    r9 = t182;

    // 0x1412efa89: shr r9, cl
    r9 = t183;

    // 0x1412efa8c: xor r10, rbx
    r10 = t184;

    // 0x1412efa8f: imul r10, rdi
    r10 = t185;

    // 0x1412efa93: xor r9, rax
    r9 = t186;

    // 0x1412efa96: imul r9, r8
    r9 = t187;

    // 0x1412efa9a: xor r9, r10
    r9 = t188;

    // 0x1412efaa7: xor rax, r9
    rax = t189;

    // 0x1412efab4: mov r8, rsi
    r8 = v16487;

    // 0x1412efab7: xor r8, rdi
    r8 = t190;

    // 0x1412efaba: imul r8, rdi
    r8 = t191;

    // 0x1412efabe: mov rcx, r8
    rcx = v16616;

    // 0x1412efac1: shr rcx, 0x3c
    rcx = t192;

    // 0x1412efac5: mov r9, r8
    r9 = v16616;

    // 0x1412efac8: shr r9, 0x20
    r9 = t193;

    // 0x1412efacc: shr r9, cl
    r9 = t194;

    // 0x1412efacf: xor r9, r8
    r9 = t195;

    // 0x1412efad2: imul r9, rdi
    r9 = t196;

    // 0x1412efad6: xor r9, r10
    r9 = t197;

    // 0x1412efae3: xor rcx, r9
    rcx = t198;

    // 0x1412efae6: mov r15, qword ptr [rbp - 0x38]
    r15 = v13384;

    // 0x1412efaf0: or rcx, rax
    rcx = t199;

    // 0x1412efaf3: sete dil
    rdi = t200;

    // 0x1412efb01: xor rsi, rax
    rsi = t201;

    // 0x1412efb04: imul rsi, rax
    rsi = t202;

    // 0x1412efb08: mov rcx, rsi
    rcx = v16703;

    // 0x1412efb0b: shr rcx, 0x3c
    rcx = t203;

    // 0x1412efb0f: mov r9, rsi
    r9 = v16703;

    // 0x1412efb12: shr r9, 0x20
    r9 = t204;

    // 0x1412efb16: shr r9, cl
    r9 = t205;

    // 0x1412efb19: xor r9, rsi
    r9 = t206;

    // 0x1412efb1c: imul r9, rax
    r9 = t207;

    // 0x1412efb20: xor r9, r10
    r9 = t208;

    // 0x1412efb37: mov rax, qword ptr [rdx + rax]
    rax = v10670;

    // 0x1412efb47: sete cl
    rcx = t209;

    // 0x1412efb4a: and ecx, edi
    rcx = t210;

    // 0x1412efb4c: mov r8, rcx
    r8 = v16780;

    // 0x1412efb59: mov rbx, r14
    rbx = v16002;

    // 0x1412efb5f: mov r14, r13
    r14 = v16465;

    // 0x1412efb62: mov rdx, r13
    rdx = v16465;

    // 0x1412efb75: imul r12, r8
    r12 = t211;

    // 0x1412efb7c: sub rcx, r12
    rcx = t212;

    // 0x1412efb89: add rdx, rcx
    rdx = t213;

    // 0x1412efb8c: mov rax, qword ptr [rbp - 0x18]
    rax = v16424;

    // 0x1412efb90: imul rdi, rax
    rdi = t214;

    // 0x1412efb94: add rdx, rdi
    rdx = t215;

    // 0x1412efb97: mov r13, qword ptr [rbp - 0x58]
    r13 = v13350;

    // 0x1412efb9e: add r11, r12
    r11 = t216;

    // 0x1412efba5: add r11, rdx
    r11 = v16876;

    // 0x1412efbb2: mov rsi, qword ptr [rcx + r11]
    rsi = v8963;

    // 0x1412efbc3: mov r11, r14
    r11 = v16800;

    // 0x1412efbc6: mov rdx, r14
    rdx = v16800;

    // 0x1412efbf6: imul rdi, rax
    rdi = t217;

    // 0x1412efbfa: imul rcx, r8
    rcx = t218;

    // 0x1412efbfe: mov r14, r8
    r14 = v16787;

    // 0x1412efc0b: sub rdx, rcx
    rdx = t219;

    // 0x1412efc18: add r8, rdx
    r8 = t220;

    // 0x1412efc1b: add r8, rdi
    r8 = t221;

    // 0x1412efc21: add r9, rcx
    r9 = t222;

    // 0x1412efc28: mov r12, r15
    r12 = v16672;

    // 0x1412efc2b: add r9, r8
    r9 = v17021;

    // 0x1412efc35: mov rax, qword ptr [rbp - 0xa0]
    rax = v16762;

    // 0x1412efc4b: mov rcx, rax
    rcx = v17054;

    // 0x1412efc5c: mov r8, rdx
    r8 = v17090;

    // 0x1412efc63: add r8, rdi
    r8 = v17072;

    // 0x1412efc76: mov r8, rax
    r8 = v17054;

    // 0x1412efc9c: mov r13, rbx
    r13 = v16791;

    // 0x1412efc9f: mov rbx, rsi
    rbx = v16898;

    // 0x1412efcc1: mov rdx, r9
    rdx = v17193;

    // 0x1412efcc8: add rcx, rsi
    rcx = v16898;

    // 0x1412efccb: add rcx, rdx
    rcx = v17210;

    // 0x1412efcd1: mov rdx, rsi
    rdx = v16898;

    // 0x1412efcd4: mov r15, rsi
    r15 = v16898;

    // 0x1412efd13: add rcx, rdx
    rcx = v17310;

    // 0x1412efd27: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v14421;

    // 0x1412efd2e: xor rdx, rdi
    rdx = t223;

    // 0x1412efd31: imul rdx, rdi
    rdx = t224;

    // 0x1412efd35: mov rcx, rdx
    rcx = v17352;

    // 0x1412efd38: shr rcx, 0x3c
    rcx = t225;

    // 0x1412efd3c: mov rsi, rdx
    rsi = v17352;

    // 0x1412efd3f: shr rsi, 0x20
    rsi = t226;

    // 0x1412efd43: shr rsi, cl
    rsi = t227;

    // 0x1412efd46: xor rsi, rdx
    rsi = t228;

    // 0x1412efd53: mov r9, qword ptr [rbp - 0xd0]
    r9 = v13820;

    // 0x1412efd5a: mov r8, r9
    r8 = v17390;

    // 0x1412efd5d: xor r8, rdx
    r8 = t229;

    // 0x1412efd60: imul r8, rdx
    r8 = t230;

    // 0x1412efd64: mov rcx, r8
    rcx = v17401;

    // 0x1412efd67: shr rcx, 0x3c
    rcx = t231;

    // 0x1412efd6b: mov rbx, r8
    rbx = v17401;

    // 0x1412efd6e: shr rbx, 0x20
    rbx = t232;

    // 0x1412efd72: shr rbx, cl
    rbx = t233;

    // 0x1412efd75: imul rsi, rdi
    rsi = t234;

    // 0x1412efd79: xor rsi, r10
    rsi = t235;

    // 0x1412efd7c: mov r10, rsi
    r10 = v17434;

    // 0x1412efd86: xor rbx, r8
    rbx = t236;

    // 0x1412efd89: imul rbx, rdx
    rbx = t237;

    // 0x1412efd97: mov rsi, r9
    rsi = v17390;

    // 0x1412efd9a: xor rsi, rdx
    rsi = t238;

    // 0x1412efd9d: imul rsi, rdx
    rsi = t239;

    // 0x1412efda1: mov rcx, rsi
    rcx = v17476;

    // 0x1412efda4: shr rcx, 0x3c
    rcx = t240;

    // 0x1412efda8: mov r11, rsi
    r11 = v17476;

    // 0x1412efdab: shr r11, 0x20
    r11 = t241;

    // 0x1412efdaf: shr r11, cl
    r11 = t242;

    // 0x1412efdb2: xor r11, rsi
    r11 = t243;

    // 0x1412efdb5: imul r11, rdx
    r11 = t244;

    // 0x1412efdb9: xor rbx, r11
    rbx = t245;

    // 0x1412efdc6: mov rsi, r9
    rsi = v17390;

    // 0x1412efdc9: mov r8, r9
    r8 = v17390;

    // 0x1412efdcc: xor rsi, rdx
    rsi = t246;

    // 0x1412efdcf: imul rsi, rdx
    rsi = t247;

    // 0x1412efdd3: mov rcx, rsi
    rcx = v17536;

    // 0x1412efdd6: shr rcx, 0x3c
    rcx = t248;

    // 0x1412efdda: mov rdi, rsi
    rdi = v17536;

    // 0x1412efddd: shr rdi, 0x20
    rdi = t249;

    // 0x1412efde1: shr rdi, cl
    rdi = t250;

    // 0x1412efdee: xor rcx, rbx
    rcx = t251;

    // 0x1412efdf1: xor rdi, rsi
    rdi = t252;

    // 0x1412efdf4: imul rdi, rdx
    rdi = t253;

    // 0x1412efdf8: xor rdi, r11
    rdi = t254;

    // 0x1412efe05: xor rdx, rdi
    rdx = t255;

    // 0x1412efe12: add rsi, r10
    rsi = t256;

    // 0x1412efe17: or rdx, rcx
    rdx = t257;

    // 0x1412efe1a: sete dil
    rdi = t258;

    // 0x1412efe28: xor r8, rdx
    r8 = t259;

    // 0x1412efe2b: imul r8, rdx
    r8 = t260;

    // 0x1412efe2f: mov rcx, r8
    rcx = v17636;

    // 0x1412efe32: shr rcx, 0x3c
    rcx = t261;

    // 0x1412efe36: mov r9, r8
    r9 = v17636;

    // 0x1412efe39: shr r9, 0x20
    r9 = t262;

    // 0x1412efe3d: shr r9, cl
    r9 = t263;

    // 0x1412efe40: xor r9, r8
    r9 = t264;

    // 0x1412efe43: imul r9, rdx
    r9 = t265;

    // 0x1412efe47: xor r9, r11
    r9 = t266;

    // 0x1412efe5c: sete cl
    rcx = t267;

    // 0x1412efe5f: and ecx, edi
    rcx = t268;

    // 0x1412efe61: mov r10, rcx
    r10 = v17698;

    // 0x1412efe75: mov rdx, rax
    rdx = v17054;

    // 0x1412efe78: xor rdx, rdi
    rdx = v17718;

    // 0x1412efe7f: mov rcx, rdx
    rcx = v17729;

    // 0x1412efe86: mov rbx, rdx
    rbx = v17729;

    // 0x1412efe9d: mov r8, rax
    r8 = v17054;

    // 0x1412efea0: xor r8, rdx
    r8 = v17765;

    // 0x1412efea7: mov rcx, r8
    rcx = v17776;

    // 0x1412efeae: mov r9, r8
    r9 = v17776;

    // 0x1412efec3: mov rcx, r14
    rcx = v16966;

    // 0x1412efec6: or rcx, r10
    rcx = t269;

    // 0x1412efecd: imul rsi, rcx
    rsi = t270;

    // 0x1412efee5: sub r11, rsi
    r11 = t271;

    // 0x1412eff01: mov r9, rdx
    r9 = v17902;

    // 0x1412eff12: mov rdi, rax
    rdi = v17054;

    // 0x1412eff15: xor rdi, rdx
    rdi = v17917;

    // 0x1412eff1c: mov rcx, rdi
    rcx = v17928;

    // 0x1412eff23: mov r8, rdi
    r8 = v17928;

    // 0x1412eff5c: mov rdi, rax
    rdi = v17054;

    // 0x1412eff5f: xor rdi, rdx
    rdi = v18003;

    // 0x1412eff66: mov rcx, rdi
    rcx = v18014;

    // 0x1412eff6d: mov r8, rdi
    r8 = v18014;

    // 0x1412eff74: shr r8, cl
    r8 = v18029;

    // 0x1412effb2: xor rax, rdx
    rax = v18107;

    // 0x1412effb9: mov rcx, rax
    rcx = v18116;

    // 0x1412effc0: mov rdi, rax
    rdi = v18116;

    // 0x1412effdb: add r11, rsi
    r11 = v17840;

    // 0x1412effde: mov rcx, rdi
    rcx = v18156;

    // 0x1412effe1: sub rcx, r11
    rcx = t272;

    // 0x1412effee: add rax, rcx
    rax = t273;

    // 0x1412efffb: mov rsi, qword ptr [rbp - 0x178]
    rsi = v16092;

    // 0x1412f0002: xor rsi, rdx
    rsi = v18202;

    // 0x1412f0009: mov rcx, rsi
    rcx = v18213;

    // 0x1412f0010: mov rdi, rsi
    rdi = v18213;

    // 0x1412f003e: add rax, r11
    rax = v18174;

    // 0x1412f0041: mov rcx, rdi
    rcx = v18253;

    // 0x1412f0044: sub rcx, rax
    rcx = t274;

    // 0x1412f0051: add rdx, rcx
    rdx = t275;

    // 0x1412f005e: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v15665;

    // 0x1412f0065: xor rdi, rsi
    rdi = t276;

    // 0x1412f0068: imul rdi, rsi
    rdi = t277;

    // 0x1412f006c: mov rcx, rdi
    rcx = v18334;

    // 0x1412f006f: shr rcx, 0x3c
    rcx = t278;

    // 0x1412f0073: mov r8, rdi
    r8 = v18334;

    // 0x1412f0076: shr r8, 0x20
    r8 = t279;

    // 0x1412f007a: shr r8, cl
    r8 = t280;

    // 0x1412f007d: xor r8, rdi
    r8 = t281;

    // 0x1412f0080: imul r8, rsi
    r8 = t282;

    // 0x1412f0084: xor r8, qword ptr [rbp - 0xb0]
    r8 = t283;

    // 0x1412f0092: mov rcx, qword ptr [rbp - 0x30]
    rcx = v16403;

    // 0x1412f00a1: lea r14, [rax + rdx]
    r14 = v18295;

    // 0x1412f00a5: mov rdi, r8
    rdi = v18374;

    // 0x1412f00a8: sub rdi, r14
    rdi = t284;

    // 0x1412f00b5: mov r9, qword ptr [rbp - 0x190]
    r9 = v14507;

    // 0x1412f00bc: xor r9, r8
    r9 = v18428;

    // 0x1412f00c3: mov rcx, r9
    rcx = v18439;

    // 0x1412f00ca: mov r10, r9
    r10 = v18439;

    // 0x1412f00d1: shr r10, cl
    r10 = v18454;

    // 0x1412f00de: add rsi, rdi
    rsi = t285;

    // 0x1412f00f3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v15956;

    // 0x1412f0102: mov rcx, r10
    rcx = v18489;

    // 0x1412f0105: sub rcx, rax
    rcx = t286;

    // 0x1412f0108: sub rcx, rdx
    rcx = v18533;

    // 0x1412f010b: sub rcx, rsi
    rcx = v18541;

    // 0x1412f0118: add r8, rcx
    r8 = t287;

    // 0x1412f0125: mov r9, qword ptr [rbp - 0xd0]
    r9 = v13820;

    // 0x1412f012c: xor r9, rdi
    r9 = t288;

    // 0x1412f012f: imul r9, rdi
    r9 = t289;

    // 0x1412f0133: mov rcx, r9
    rcx = v18578;

    // 0x1412f0136: shr rcx, 0x3c
    rcx = t290;

    // 0x1412f013a: mov r10, r9
    r10 = v18578;

    // 0x1412f013d: shr r10, 0x20
    r10 = t291;

    // 0x1412f0141: shr r10, cl
    r10 = t292;

    // 0x1412f0144: xor r10, r9
    r10 = t293;

    // 0x1412f0147: imul r10, rdi
    r10 = t294;

    // 0x1412f014b: xor r10, qword ptr [rbp - 0x88]
    r10 = t295;

    // 0x1412f0159: mov rcx, qword ptr [rbp - 0x70]
    rcx = v14869;

    // 0x1412f0168: mov rcx, r10
    rcx = v18618;

    // 0x1412f016b: sub rcx, rax
    rcx = t296;

    // 0x1412f016e: sub rcx, rdx
    rcx = v18662;

    // 0x1412f0171: sub rcx, rsi
    rcx = v18670;

    // 0x1412f0174: sub rcx, r8
    rcx = v18678;

    // 0x1412f0181: add r9, rcx
    r9 = t297;

    // 0x1412f018e: mov r10, qword ptr [rbp - 0x188]
    r10 = v13352;

    // 0x1412f0195: xor r10, rdi
    r10 = v18704;

    // 0x1412f019c: mov rcx, r10
    rcx = v18715;

    // 0x1412f01a3: mov r11, r10
    r11 = v18715;

    // 0x1412f01c2: mov rcx, r11
    rcx = v18755;

    // 0x1412f01c5: sub rcx, rax
    rcx = t298;

    // 0x1412f01c8: sub rcx, rdx
    rcx = v18775;

    // 0x1412f01cb: mov rax, qword ptr [rbp - 0x68]
    rax = v14173;

    // 0x1412f01da: sub rcx, rsi
    rcx = v18783;

    // 0x1412f01dd: sub rcx, r8
    rcx = v18815;

    // 0x1412f01e0: sub rcx, r9
    rcx = v18823;

    // 0x1412f01ed: add rax, rcx
    rax = t299;

    // 0x1412f01f0: add r14, qword ptr [rbp - 0x1a8]
    r14 = t300;

    // 0x1412f01f7: add r14, rsi
    r14 = v18849;

    // 0x1412f01fa: add r14, r8
    r14 = v18857;

    // 0x1412f01fd: add r14, r9
    r14 = v18865;

    // 0x1412f0200: mov rcx, qword ptr [rbp - 0x60]
    rcx = v13871;

    // 0x1412f020f: add r14, rax
    r14 = v18873;

    // 0x1412f021e: mov rdi, r15
    rdi = v17235;

    // 0x1412f0240: mov r10, r15
    r10 = v17235;

    // 0x1412f0247: mov r9, r15
    r9 = v17235;

    // 0x1412f0289: mov r8, r15
    r8 = v17235;

    // 0x1412f0316: mov r15, qword ptr [rbp - 0x98]
    r15 = v17235;

    // 0x1412f037d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v14304;

    // 0x1412f0381: imul rax, rsi
    rax = t301;

    // 0x1412f0385: sub rax, r14
    rax = t302;

    // 0x1412f0388: imul rax, qword ptr [rbp - 0x58]
    rax = t303;

    // 0x1412f038d: add rax, r14
    rax = t304;

    // 0x1412f0390: mov rdx, qword ptr [rbp - 0x48]
    rdx = v18273;

    // 0x1412f0394: or rdx, qword ptr [rbp - 0x18]
    rdx = v17846;

    // 0x1412f039f: sub rsi, rax
    rsi = t305;

    // 0x1412f03a6: add rsi, rax
    rsi = v19485;

    // 0x1412f03b3: mov rax, qword ptr [rbp - 0x80]
    rax = v15464;

    // 0x1412f03bb: sub rax, rsi
    rax = t306;

    // 0x1412f03c3: lea rcx, [rsi + rax]
    rcx = v19525;

    // 0x1412f03ce: neg rsi
    rsi = t306;

    // 0x1412f03d1: sub rsi, rax
    rsi = v19566;

    // 0x1412f03e5: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v15665;

    // 0x1412f03ec: mov rdx, rdi
    rdx = v19595;

    // 0x1412f03ef: xor rdx, rax
    rdx = t307;

    // 0x1412f03f2: imul rdx, rax
    rdx = t308;

    // 0x1412f03f6: mov rcx, rdx
    rcx = v19606;

    // 0x1412f03f9: shr rcx, 0x3c
    rcx = t309;

    // 0x1412f03fd: mov rsi, rdx
    rsi = v19606;

    // 0x1412f0400: shr rsi, 0x20
    rsi = t310;

    // 0x1412f0404: shr rsi, cl
    rsi = t311;

    // 0x1412f0407: xor rsi, rdx
    rsi = t312;

    // 0x1412f040a: mov r8, rsi
    r8 = v19635;

    // 0x1412f0417: mov rsi, rdi
    rsi = v19595;

    // 0x1412f041a: xor rsi, rdx
    rsi = t313;

    // 0x1412f041d: imul rsi, rdx
    rsi = t314;

    // 0x1412f0421: mov rcx, rsi
    rcx = v19655;

    // 0x1412f0424: shr rcx, 0x3c
    rcx = t315;

    // 0x1412f0428: mov r9, rsi
    r9 = v19655;

    // 0x1412f042b: shr r9, 0x20
    r9 = t316;

    // 0x1412f042f: shr r9, cl
    r9 = t317;

    // 0x1412f0432: imul r8, rax
    r8 = t318;

    // 0x1412f043d: xor r9, rsi
    r9 = t319;

    // 0x1412f0440: imul r9, rdx
    r9 = t320;

    // 0x1412f0455: mov ecx, r9d
    rcx = t321;

    // 0x1412f0458: xor ecx, r8d
    rcx = t322;

    // 0x1412f045b: xor ecx, 0x8f5db23f
    rcx = t323;

    // 0x1412f0461: add ecx, 0xa0e9e839
    rcx = t324;

    // 0x1412f0467: mov eax, ecx
    rax = t324;

    // 0x1412f0469: and eax, 0x7f
    rax = t325;

    // 0x1412f046c: mov esi, eax
    rsi = t325;

    // 0x1412f0480: mov edx, eax
    rdx = t325;

    // 0x1412f0482: mov ebx, eax
    rbx = t325;

    // 0x1412f0491: mov edx, ecx
    rdx = t324;

    // 0x1412f0493: shr edx, 7
    rdx = t326;

    // 0x1412f0496: and edx, 0x7f
    rdx = t327;

    // 0x1412f0499: mov edi, edx
    rdi = t327;

    // 0x1412f049b: mov r14d, edx
    r14 = t327;

    // 0x1412f04a4: mov r12, rdi
    r12 = v19844;

    // 0x1412f04c3: mov rdx, qword ptr [rbp - 0x50]
    rdx = v15224;

    // 0x1412f04ce: mov edi, ebx
    rdi = t325;

    // 0x1412f04e0: mov edi, ecx
    rdi = t324;

    // 0x1412f04e2: shr edi, 0xe
    rdi = t328;

    // 0x1412f04e5: and edi, 0x7f
    rdi = t329;

    // 0x1412f04e8: mov edx, edi
    rdx = t329;

    // 0x1412f04ea: mov r10d, edi
    r10 = t329;

    // 0x1412f0501: mov edi, r14d
    rdi = t327;

    // 0x1412f0504: mov r11d, r14d
    r11 = t327;

    // 0x1412f0537: mov r8d, ebx
    r8 = t325;

    // 0x1412f054c: mov rbx, qword ptr [rbp - 0x80]
    rbx = v19798;

    // 0x1412f0557: mov edx, r10d
    rdx = t329;

    // 0x1412f056e: mov r9d, ecx
    r9 = t324;

    // 0x1412f0571: shr r9d, 0x15
    r9 = t330;

    // 0x1412f0575: and r9d, 0x7f
    r9 = t331;

    // 0x1412f0579: mov edx, r9d
    rdx = t331;

    // 0x1412f0589: mov r12d, r11d
    r12 = t327;

    // 0x1412f05c9: mov rax, qword ptr [rbp - 0x210]
    rax = v15186;

    // 0x1412f05d0: mov r10, qword ptr [rbp - 0x148]
    r10 = v19939;

    // 0x1412f05e2: mov rdi, qword ptr [rbp - 0x160]
    rdi = v20034;

    // 0x1412f0641: mov rax, qword ptr [rbp - 0x150]
    rax = v20019;

    // 0x1412f068b: mov esi, dword ptr [rbp - 0x88]
    rsi = t329;

    // 0x1412f06a3: mov esi, dword ptr [rbp - 0x90]
    rsi = t325;

    // 0x1412f06b6: shr ecx, 0x1c
    rcx = t332;

    // 0x1412f06d9: mov r13, qword ptr [rbp - 0x158]
    r13 = v20130;

    // 0x1412f06e9: mov r11, qword ptr [rbp - 0x148]
    r11 = v19939;

    // 0x1412f072e: mov r10, qword ptr [rbp - 0x160]
    r10 = v20034;

    // 0x1412f07c4: mov rdx, qword ptr [rbp - 0x20]
    rdx = v14304;

    // 0x1412f07c8: imul rdx, rax
    rdx = t333;

    // 0x1412f07cc: mov rax, qword ptr [rbp - 0x1c8]
    rax = v19574;

    // 0x1412f07d3: add r15, rax
    r15 = v21007;

    // 0x1412f07d6: add rdx, rax
    rdx = t334;

    // 0x1412f07de: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v19553;

    // 0x1412f07e5: add rcx, r15
    rcx = v21029;

    // 0x1412f07e8: sub rdx, r15
    rdx = v21017;

    // 0x1412f07eb: mov rax, qword ptr [rbp - 0x68]
    rax = v18793;

    // 0x1412f07ef: or rax, qword ptr [rbp - 0x60]
    rax = v18883;

    // 0x1412f07f3: or rax, qword ptr [rbp - 0x70]
    rax = v18638;

    // 0x1412f07ff: add rdx, rcx
    rdx = v21031;

    // 0x1412f0810: mov r13, qword ptr [rbp - 0x248]
    r13 = v14330;

    // 0x1412f0817: mov rax, r13
    rax = v21099;

    // 0x1412f081d: mov r10, rax
    r10 = v21103;

    // 0x1412f082e: add rdx, rax
    rdx = v21112;

    // 0x1412f0831: mov r15, qword ptr [rbp - 0x250]
    r15 = v14317;

    // 0x1412f083c: add r8, rdx
    r8 = v21116;

    // 0x1412f083f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v17846;

    // 0x1412f0843: mov r11, rcx
    r11 = v21138;

    // 0x1412f0862: mov rax, r11
    rax = v21142;

    // 0x1412f0868: mov r12, rax
    r12 = v21156;

    // 0x1412f086b: add rdx, rdi
    rdx = v21148;

    // 0x1412f086e: mov rdi, rcx
    rdi = v21138;

    // 0x1412f0879: add rsi, rdx
    rsi = v21163;

    // 0x1412f087c: add r12, r10
    r12 = v21108;

    // 0x1412f089a: mov rax, r13
    rax = v21099;

    // 0x1412f08a0: mov r10, rax
    r10 = v21215;

    // 0x1412f08a3: add rdx, r9
    rdx = v21207;

    // 0x1412f08aa: add r8, rdx
    r8 = v21222;

    // 0x1412f08c5: mov rax, r11
    rax = v21142;

    // 0x1412f08cb: mov r11, rax
    r11 = v21252;

    // 0x1412f08ce: add rdx, r9
    rdx = v21244;

    // 0x1412f08d5: add rdi, rdx
    rdi = v21259;

    // 0x1412f08d8: add r10, rax
    r10 = v21252;

    // 0x1412f08de: mov rax, qword ptr [rbp - 0x40]
    rax = v17902;

    // 0x1412f08ee: mov rcx, qword ptr [rbp - 0x38]
    rcx = v13384;

    // 0x1412f0902: add r12, r10
    r12 = v21337;

    // 0x1412f0920: mov rax, r13
    rax = v21099;

    // 0x1412f0926: mov r9, rax
    r9 = v21367;

    // 0x1412f0929: add rdx, rbx
    rdx = v21359;

    // 0x1412f092c: mov rax, r15
    rax = v21124;

    // 0x1412f0933: add rax, rdx
    rax = v21374;

    // 0x1412f0936: add r9, r11
    r9 = v21257;

    // 0x1412f093c: sub r9, r10
    r9 = v21396;

    // 0x1412f093f: sbb rax, r8
    rax = v21404;

    // 0x1412f0942: mov r8, rax
    r8 = v21420;

    // 0x1412f0945: mov edi, dword ptr [rbp - 0x134]
    rdi = t335;

    // 0x1412f094b: and edi, dword ptr [rbp - 0x138]
    rdi = t336;

    // 0x1412f0951: mov eax, dword ptr [rbp - 0x13c]
    rax = t337;

    // 0x1412f09a1: mov ebx, dword ptr [rbp - 0x124]
    rbx = t338;

    // 0x1412f09a9: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v15853;

    // 0x1412f09b0: and ecx, dword ptr [rbp - 0x120]
    rcx = t339;

    // 0x1412f09c4: mov rax, rcx
    rax = v21585;

    // 0x1412f09ce: add rdx, r8
    rdx = v21610;

    // 0x1412f09d1: add rax, r12
    rax = v21341;

    // 0x1412f09e1: mov rsi, qword ptr [rbp - 0x208]
    rsi = v17035;

    // 0x1412f09e8: mov rdi, qword ptr [rbp - 0x200]
    rdi = v17322;

    // 0x1412f09fd: mov rsi, qword ptr [rbp - 0x1d8]
    rsi = v18905;

    // 0x1412f0a04: lea rcx, [rcx + rsi + 0x8ef79]
    rcx = t340;

    // 0x1412f0a10: mov r15, qword ptr [rbp - 0xe0]
    r15 = v12504;

    // 0x1412f0a1a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v21078;

    // 0x1412f0a34: imul rdx, qword ptr [rbp - 0xc8]
    rdx = t341;

    // 0x1412f0a46: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v14343;

    // 0x1412f0a4d: mov rcx, rsi
    rcx = v21728;

    // 0x1412f0a54: add rdx, rcx
    rdx = t342;

    // 0x1412f0a57: mov r14, qword ptr [rbp - 0x18]
    r14 = v17846;

    // 0x1412f0a66: mov rdi, rsi
    rdi = v21728;

    // 0x1412f0a69: sub rax, rdx
    rax = v21757;

    // 0x1412f0a6c: mov r11, qword ptr [rbp - 0x48]
    r11 = v18273;

    // 0x1412f0a74: add rax, rdx
    rax = v21746;

    // 0x1412f0a77: mov rdx, qword ptr [rbp - 0x240]
    rdx = v15538;

    // 0x1412f0a7e: shl rdx, 0x23
    rdx = t343;

    // 0x1412f0a82: add rdx, qword ptr [rbp - 0x170]
    rdx = t344;

    // 0x1412f0a89: mov rsi, rdx
    rsi = v21794;

    // 0x1412f0a96: imul rdx, rsi
    rdx = t345;

    // 0x1412f0a9a: sub rcx, rax
    rcx = v21732;

    // 0x1412f0a9d: add rcx, rdx
    rcx = t346;

    // 0x1412f0abc: add rdx, rax
    rdx = v21828;

    // 0x1412f0abf: sub rsi, rax
    rsi = v21834;

    // 0x1412f0ac2: mov rax, qword ptr [rbp - 0x28]
    rax = v18509;

    // 0x1412f0ac6: or rax, qword ptr [rbp - 0x30]
    rax = v18394;

    // 0x1412f0ace: add rdx, rcx
    rdx = v21838;

    // 0x1412f0ad1: sub rsi, rcx
    rsi = v21846;

    // 0x1412f0ad4: mov r9, qword ptr [rbp - 0x10]
    r9 = v21056;

    // 0x1412f0adc: add rsi, rdx
    rsi = v21867;

    // 0x1412f0af1: mov r8, qword ptr [rbp - 0x180]
    r8 = v14356;

    // 0x1412f0af8: imul rdx, r8
    rdx = t347;

    // 0x1412f0afc: mov r10, qword ptr [rbp - 0xb0]
    r10 = v19495;

    // 0x1412f0b03: mov rsi, r10
    rsi = v21918;

    // 0x1412f0b18: add rdi, rdx
    rdi = v21914;

    // 0x1412f0b25: imul rdx, r8
    rdx = t348;

    // 0x1412f0b2d: add rsi, rdx
    rsi = v21942;

    // 0x1412f0b30: mov rcx, r9
    rcx = v21883;

    // 0x1412f0b33: or rcx, rax
    rcx = v21856;

    // 0x1412f0b3a: mov rbx, rcx
    rbx = v21960;

    // 0x1412f0b3d: add rsi, rdi
    rsi = v21932;

    // 0x1412f0b4e: mov r9, qword ptr [rbp - 0x168]
    r9 = v13354;

    // 0x1412f0b6f: mov rdi, qword ptr [rbp - 0x268]
    rdi = v14369;

    // 0x1412f0b76: mov rsi, rdi
    rsi = v22015;

    // 0x1412f0b79: imul rsi, rcx
    rsi = t349;

    // 0x1412f0b7d: add rdx, rsi
    rdx = t350;

    // 0x1412f0b8a: imul rsi, rdi
    rsi = t351;

    // 0x1412f0b91: imul rcx, rdi
    rcx = t352;

    // 0x1412f0b95: mov r8, rdi
    r8 = v22015;

    // 0x1412f0ba2: imul rdi, r8
    rdi = t353;

    // 0x1412f0baa: add rsi, rdx
    rsi = v22033;

    // 0x1412f0bad: sub rcx, rdx
    rcx = v22044;

    // 0x1412f0bb0: sub rdi, rdx
    rdi = v22052;

    // 0x1412f0bb7: add rsi, rcx
    rsi = v22060;

    // 0x1412f0bba: sub rdi, rcx
    rdi = v22076;

    // 0x1412f0bc5: add rdi, rsi
    rdi = v22088;

    // 0x1412f0bdc: mov r9, qword ptr [rbp - 0x188]
    r9 = v13352;

    // 0x1412f0be3: mov rdx, r9
    rdx = v22147;

    // 0x1412f0bf6: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v17698;

    // 0x1412f0bfd: or rdx, r14
    rdx = v22169;

    // 0x1412f0c00: or rdx, qword ptr [rbp - 0x60]
    rdx = v22171;

    // 0x1412f0c04: or rdx, qword ptr [rbp - 0x68]
    rdx = v22178;

    // 0x1412f0c08: or rdx, qword ptr [rbp - 0x1f8]
    rdx = t354;

    // 0x1412f0c0f: or rdx, qword ptr [rbp - 0x70]
    rdx = v22192;

    // 0x1412f0c13: or rdx, rax
    rdx = v22199;

    // 0x1412f0c16: or rdx, r11
    rdx = v22206;

    // 0x1412f0c19: imul rdx, rsi
    rdx = t355;

    // 0x1412f0c2a: add r11, rdx
    r11 = t356;

    // 0x1412f0c3b: mov rsi, qword ptr [rbp - 0x270]
    rsi = v14395;

    // 0x1412f0c42: imul rcx, rsi
    rcx = t357;

    // 0x1412f0c58: add rdx, rcx
    rdx = v22248;

    // 0x1412f0c65: imul rcx, rsi
    rcx = t358;

    // 0x1412f0c6d: add r10, rcx
    r10 = v22272;

    // 0x1412f0c74: add r10, rdx
    r10 = v22262;

    // 0x1412f0c85: mov r15, qword ptr [rbp - 0x278]
    r15 = v14408;

    // 0x1412f0c90: mov rdx, qword ptr [rbp - 0x58]
    rdx = v17822;

    // 0x1412f0ca6: add rax, rcx
    rax = v22315;

    // 0x1412f0cd7: mov rsi, r9
    rsi = v22147;

    // 0x1412f0cda: xor r9, rdx
    r9 = v22357;

    // 0x1412f0ce1: mov rcx, r9
    rcx = v22368;

    // 0x1412f0ce8: mov r10, r9
    r10 = v22368;

    // 0x1412f0d03: xor rsi, rdx
    rsi = v22408;

    // 0x1412f0d0a: mov rcx, rsi
    rcx = v22417;

    // 0x1412f0d11: mov r9, rsi
    r9 = v22417;

    // 0x1412f0d32: add rdi, r8
    rdi = v22341;

    // 0x1412f0d35: add r15, r8
    r15 = v22341;

    // 0x1412f0d46: mov rsi, qword ptr [rbp - 0x178]
    rsi = v16092;

    // 0x1412f0d4d: mov r10, rsi
    r10 = v22495;

    // 0x1412f0d50: xor r10, r9
    r10 = v22493;

    // 0x1412f0d57: mov rcx, r10
    rcx = v22506;

    // 0x1412f0d5e: mov r8, r10
    r8 = v22506;

    // 0x1412f0d68: add rax, rdi
    rax = v22489;

    // 0x1412f0d6b: sub r15, rdi
    r15 = v22481;

    // 0x1412f0d7f: xor rsi, rdi
    rsi = v22562;

    // 0x1412f0d86: mov rcx, rsi
    rcx = v22571;

    // 0x1412f0d8d: mov r9, rsi
    r9 = v22571;

    // 0x1412f0dc9: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v19706;

    // 0x1412f0dd0: xor rcx, qword ptr [rbp - 0x1e0]
    rcx = t359;

    // 0x1412f0de1: xor r10, rcx
    r10 = t360;

    // 0x1412f0de4: imul r10, r8
    r10 = t361;

    // 0x1412f0df2: mov rsi, qword ptr [rbp - 0x190]
    rsi = v14507;

    // 0x1412f0df9: mov r12, rsi
    r12 = v22667;

    // 0x1412f0dfc: xor r12, r14
    r12 = v22665;

    // 0x1412f0e03: mov rcx, r12
    rcx = v22678;

    // 0x1412f0e0a: mov rbx, r12
    rbx = v22678;

    // 0x1412f0e1e: add r9, r10
    r9 = t362;

    // 0x1412f0e32: xor rsi, r10
    rsi = v22728;

    // 0x1412f0e39: mov rcx, rsi
    rcx = v22737;

    // 0x1412f0e40: mov r14, rsi
    r14 = v22737;

    // 0x1412f0e6b: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v13820;

    // 0x1412f0e72: mov r12, rsi
    r12 = v22795;

    // 0x1412f0e75: xor r12, rbx
    r12 = t363;

    // 0x1412f0e78: imul r12, rbx
    r12 = t364;

    // 0x1412f0e7c: mov rcx, r12
    rcx = v22806;

    // 0x1412f0e7f: shr rcx, 0x3c
    rcx = t365;

    // 0x1412f0e83: mov r14, r12
    r14 = v22806;

    // 0x1412f0e86: shr r14, 0x20
    r14 = t366;

    // 0x1412f0e8a: shr r14, cl
    r14 = t367;

    // 0x1412f0e8d: xor r14, r12
    r14 = t368;

    // 0x1412f0e9a: xor rsi, r12
    rsi = t369;

    // 0x1412f0e9d: imul rsi, r12
    rsi = t370;

    // 0x1412f0ea1: mov rcx, rsi
    rcx = v22851;

    // 0x1412f0ea4: shr rcx, 0x3c
    rcx = t371;

    // 0x1412f0ea8: mov r13, rsi
    r13 = v22851;

    // 0x1412f0eab: shr r13, 0x20
    r13 = t372;

    // 0x1412f0eaf: shr r13, cl
    r13 = t373;

    // 0x1412f0eb2: imul r14, rbx
    r14 = t374;

    // 0x1412f0eb6: xor r13, rsi
    r13 = t375;

    // 0x1412f0eb9: imul r13, r12
    r13 = t376;

    // 0x1412f0ebd: xor r13, r14
    r13 = t377;

    // 0x1412f0eca: xor rbx, r13
    rbx = t378;

    // 0x1412f0ede: imul rbx, r8
    rbx = t379;

    // 0x1412f0ee6: mov r8, r15
    r8 = v22543;

    // 0x1412f0ee9: add rcx, r15
    rcx = v22543;

    // 0x1412f0ef1: add r10, r15
    r10 = v22921;

    // 0x1412f0ef4: add rbx, r15
    rbx = v22925;

    // 0x1412f0ef7: add rdx, r15
    rdx = v22929;

    // 0x1412f0efa: sub r8, rcx
    r8 = v22933;

    // 0x1412f0efd: add rdi, r8
    rdi = v22971;

    // 0x1412f0f05: sub r8, rdi
    r8 = v22971;

    // 0x1412f0f08: add r9, r8
    r9 = v22709;

    // 0x1412f0f10: sub r10, rcx
    r10 = v22947;

    // 0x1412f0f13: sub r10, rdi
    r10 = v23011;

    // 0x1412f0f16: sub r10, r9
    r10 = v23019;

    // 0x1412f0f2b: sub rbx, rcx
    rbx = v22955;

    // 0x1412f0f2e: sub rbx, rdi
    rbx = v23049;

    // 0x1412f0f31: sub rbx, r9
    rbx = v23057;

    // 0x1412f0f34: sub rbx, r8
    rbx = v23065;

    // 0x1412f0f41: add r10, rbx
    r10 = t380;

    // 0x1412f0f44: add rax, rcx
    rax = v22943;

    // 0x1412f0f47: sub rdx, rcx
    rdx = v22963;

    // 0x1412f0f4a: add rax, rdi
    rax = v22987;

    // 0x1412f0f4d: sub rdx, rdi
    rdx = v23099;

    // 0x1412f0f50: add rax, r9
    rax = v23007;

    // 0x1412f0f53: sub rdx, r9
    rdx = v23115;

    // 0x1412f0f56: add rax, r8
    rax = v23045;

    // 0x1412f0f59: sub rdx, r8
    rdx = v23131;

    // 0x1412f0f61: add rax, r10
    rax = v23155;

    // 0x1412f0f64: sub rdx, r10
    rdx = v23147;

    // 0x1412f0f79: add r8, rax
    r8 = v23159;

    // 0x1412f0f86: mov r13, qword ptr [rbp - 0x280]
    r13 = v14447;

    // 0x1412f0f9b: mov rax, r13
    rax = v23199;

    // 0x1412f0fa1: mov rcx, rax
    rcx = v23209;

    // 0x1412f0fa4: add rdx, r9
    rdx = v23201;

    // 0x1412f0fa7: mov r15, qword ptr [rbp - 0x198]
    r15 = v14434;

    // 0x1412f0fb2: add rdi, rdx
    rdi = v23216;

    // 0x1412f0fb5: mov r14, qword ptr [rbp - 0x18]
    r14 = v17846;

    // 0x1412f0fb9: mov r10, r14
    r10 = v23238;

    // 0x1412f0fbc: imul r10, r13
    r10 = 0x0;

    // 0x1412f0fca: mov rax, r10
    rax = v23242;

    // 0x1412f0fd0: mov r9, rax
    r9 = v23250;

    // 0x1412f0fe1: add rdx, rax
    rdx = v23259;

    // 0x1412f0fe4: imul r14, r15
    r14 = 0x0;

    // 0x1412f0fec: add rbx, rdx
    rbx = v23263;

    // 0x1412f0fef: add r9, rcx
    r9 = v23214;

    // 0x1412f0ff2: adc rbx, rdi
    rbx = 0x0;

    // 0x1412f0fff: mov rax, r13
    rax = v23199;

    // 0x1412f1005: mov rcx, rax
    rcx = v23307;

    // 0x1412f1012: imul rax, r13
    rax = 0x0;

    // 0x1412f1016: add rdx, rax
    rdx = v23316;

    // 0x1412f101d: add r12, rdx
    r12 = v23320;

    // 0x1412f102a: imul rdi, r10
    rdi = 0x0;

    // 0x140407542: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x75;
    *(uint64_t*)0x7fff001fee38 = 0x140407547;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t381;
    *(uint8_t*)0x7fff001fee4e = t382;
    *(uint8_t*)0x7fff001fee4d = t383;
    *(uint8_t*)0x7fff001fee4c = t384;
    *(uint8_t*)0x7fff001fee4b = t385;
    *(uint8_t*)0x7fff001fee4a = t386;
    *(uint8_t*)0x7fff001fee49 = t387;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t388;
    *(uint8_t*)0x7fff001fee76 = t389;
    *(uint8_t*)0x7fff001fee75 = t390;
    *(uint8_t*)0x7fff001fee74 = t391;
    *(uint8_t*)0x7fff001fee73 = t392;
    *(uint8_t*)0x7fff001fee72 = t393;
    *(uint8_t*)0x7fff001fee71 = t394;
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
    *(uint8_t*)0x7fff001fee97 = t395;
    *(uint8_t*)0x7fff001fee96 = t396;
    *(uint8_t*)0x7fff001fee95 = t397;
    *(uint8_t*)0x7fff001fee94 = t398;
    *(uint8_t*)0x7fff001fee93 = t399;
    *(uint8_t*)0x7fff001fee92 = t400;
    *(uint8_t*)0x7fff001fee91 = t401;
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
    *(uint8_t*)0x7fff001feecf = t402;
    *(uint8_t*)0x7fff001feece = t403;
    *(uint8_t*)0x7fff001feecd = t404;
    *(uint8_t*)0x7fff001feecc = t405;
    *(uint8_t*)0x7fff001feecb = t406;
    *(uint8_t*)0x7fff001feeca = t407;
    *(uint8_t*)0x7fff001feec9 = t408;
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
    *(uint8_t*)0x7fff001fee27 = t409;
    *(uint8_t*)0x7fff001fee26 = t410;
    *(uint8_t*)0x7fff001fee25 = t411;
    *(uint8_t*)0x7fff001fee24 = t412;
    *(uint8_t*)0x7fff001fee23 = t413;
    *(uint8_t*)0x7fff001fee22 = t414;
    *(uint8_t*)0x7fff001fee21 = t415;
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
    *(uint8_t*)0x7fff001fef2f = t416;
    *(uint8_t*)0x7fff001fef2e = t417;
    *(uint8_t*)0x7fff001fef2d = t418;
    *(uint8_t*)0x7fff001fef2c = t419;
    *(uint8_t*)0x7fff001fef2b = t420;
    *(uint8_t*)0x7fff001fef2a = t421;
    *(uint8_t*)0x7fff001fef29 = t422;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t423;
    *(uint8_t*)0x7fff001fef3e = t424;
    *(uint8_t*)0x7fff001fef3d = t425;
    *(uint8_t*)0x7fff001fef3c = t426;
    *(uint8_t*)0x7fff001fef3b = t427;
    *(uint8_t*)0x7fff001fef3a = t428;
    *(uint8_t*)0x7fff001fef39 = t429;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t430;
    *(uint8_t*)0x7fff001fef46 = t431;
    *(uint8_t*)0x7fff001fef45 = t432;
    *(uint8_t*)0x7fff001fef44 = t433;
    *(uint8_t*)0x7fff001fef43 = t434;
    *(uint8_t*)0x7fff001fef42 = t435;
    *(uint8_t*)0x7fff001fef41 = t436;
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
    *(uint8_t*)0x7fff001fef67 = t437;
    *(uint8_t*)0x7fff001fef66 = t438;
    *(uint8_t*)0x7fff001fef65 = t439;
    *(uint8_t*)0x7fff001fef64 = t440;
    *(uint8_t*)0x7fff001fef63 = t441;
    *(uint8_t*)0x7fff001fef62 = t442;
    *(uint8_t*)0x7fff001fef61 = t443;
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
    *(uint8_t*)0x7fff001fef97 = t444;
    *(uint8_t*)0x7fff001fef96 = t445;
    *(uint8_t*)0x7fff001fef95 = t446;
    *(uint8_t*)0x7fff001fef94 = t447;
    *(uint8_t*)0x7fff001fef93 = t448;
    *(uint8_t*)0x7fff001fef92 = t449;
    *(uint8_t*)0x7fff001fef91 = t450;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t451;
    *(uint8_t*)0x7fff001fef9e = t452;
    *(uint8_t*)0x7fff001fef9d = t453;
    *(uint8_t*)0x7fff001fef9c = t454;
    *(uint8_t*)0x7fff001fef9b = t455;
    *(uint8_t*)0x7fff001fef9a = t456;
    *(uint8_t*)0x7fff001fef99 = t457;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t458;
    *(uint8_t*)0x7fff001fefb6 = t459;
    *(uint8_t*)0x7fff001fefb5 = t460;
    *(uint8_t*)0x7fff001fefb4 = t461;
    *(uint8_t*)0x7fff001fefb3 = t462;
    *(uint8_t*)0x7fff001fefb2 = t463;
    *(uint8_t*)0x7fff001fefb1 = t464;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x140407551: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410f164c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410f165d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c3f5cf: push rbp
    *(uint8_t*)0x7fff001fee37 = t437;
    *(uint8_t*)0x7fff001fee36 = t438;
    *(uint8_t*)0x7fff001fee35 = t439;
    *(uint8_t*)0x7fff001fee34 = t440;
    *(uint8_t*)0x7fff001fee33 = t441;
    *(uint8_t*)0x7fff001fee32 = t442;
    *(uint8_t*)0x7fff001fee31 = t443;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c3f5ea: mov qword ptr [rbp - 0x208], rcx
    *(uint64_t*)0x7fff001fec28 = v2794;

    // 0x141c3f606: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v2807;

    // 0x141c3f645: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v2875;

    // 0x141c3f6b9: mov qword ptr [rbp - 0x130], r9
    *(uint64_t*)0x7fff001fed00 = v2913;

    // 0x141c3f6e2: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v2979;

    // 0x141c3f73c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3f748: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x141c3f759: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3181;

    // 0x141c3f769: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xa1b876a0bd257a7c;

    // 0x141c3f77d: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x141c3f784: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3243;

    // 0x141c3f79b: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3224;

    // 0x141c3f7a6: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v3319;

    // 0x141c3f7b2: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t465;
    *(uint8_t*)0x7fff001fed5e = t466;
    *(uint8_t*)0x7fff001fed5d = t467;
    *(uint8_t*)0x7fff001fed5c = t468;
    *(uint8_t*)0x7fff001fed5b = t469;
    *(uint8_t*)0x7fff001fed5a = t470;
    *(uint8_t*)0x7fff001fed59 = t471;
    *(uint64_t*)0x7fff001fed58 = v3332;

    // 0x141c3f7be: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3345;

    // 0x141c3f7ca: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3358;

    // 0x141c3f7d6: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t472;
    *(uint8_t*)0x7fff001fed46 = t473;
    *(uint8_t*)0x7fff001fed45 = t474;
    *(uint8_t*)0x7fff001fed44 = t475;
    *(uint8_t*)0x7fff001fed43 = t476;
    *(uint8_t*)0x7fff001fed42 = t477;
    *(uint8_t*)0x7fff001fed41 = t478;
    *(uint64_t*)0x7fff001fed40 = v3371;

    // 0x141c3f7e2: mov qword ptr [rbp - 0x1e8], rcx
    *(uint64_t*)0x7fff001fec48 = v3384;

    // 0x141c3f7ee: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t479;
    *(uint8_t*)0x7fff001fed1e = t480;
    *(uint8_t*)0x7fff001fed1d = t481;
    *(uint8_t*)0x7fff001fed1c = t482;
    *(uint8_t*)0x7fff001fed1b = t483;
    *(uint8_t*)0x7fff001fed1a = t484;
    *(uint8_t*)0x7fff001fed19 = t485;
    *(uint64_t*)0x7fff001fed18 = v3397;

    // 0x141c3f7fd: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = t486;
    *(uint8_t*)0x7fff001fec46 = t487;
    *(uint8_t*)0x7fff001fec45 = t488;
    *(uint8_t*)0x7fff001fec44 = t489;
    *(uint8_t*)0x7fff001fec43 = t490;
    *(uint8_t*)0x7fff001fec42 = t491;
    *(uint8_t*)0x7fff001fec41 = t492;
    *(uint64_t*)0x7fff001fec40 = v3410;

    // 0x141c3f80c: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v3423;

    // 0x141c3f81b: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = t493;
    *(uint8_t*)0x7fff001fec3e = t494;
    *(uint8_t*)0x7fff001fec3d = t495;
    *(uint8_t*)0x7fff001fec3c = t496;
    *(uint8_t*)0x7fff001fec3b = t497;
    *(uint8_t*)0x7fff001fec3a = t498;
    *(uint8_t*)0x7fff001fec39 = t499;
    *(uint64_t*)0x7fff001fec38 = v3436;

    // 0x141c3f82a: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t500;
    *(uint8_t*)0x7fff001fed0e = t501;
    *(uint8_t*)0x7fff001fed0d = t502;
    *(uint8_t*)0x7fff001fed0c = t503;
    *(uint8_t*)0x7fff001fed0b = t504;
    *(uint8_t*)0x7fff001fed0a = t505;
    *(uint8_t*)0x7fff001fed09 = t506;
    *(uint64_t*)0x7fff001fed08 = v3449;

    // 0x141c3f839: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = t507;
    *(uint8_t*)0x7fff001fec36 = t508;
    *(uint8_t*)0x7fff001fec35 = t509;
    *(uint8_t*)0x7fff001fec34 = t510;
    *(uint8_t*)0x7fff001fec33 = t511;
    *(uint8_t*)0x7fff001fec32 = t512;
    *(uint8_t*)0x7fff001fec31 = t513;
    *(uint64_t*)0x7fff001fec30 = v3462;

    // 0x141c3f848: mov qword ptr [rbp - 0x218], rcx
    *(uint64_t*)0x7fff001fec18 = v3475;

    // 0x141c3f857: mov qword ptr [rbp - 0x210], rcx
    *(uint64_t*)0x7fff001fec20 = v3488;

    // 0x141c3f866: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = t514;
    *(uint8_t*)0x7fff001fec16 = t515;
    *(uint8_t*)0x7fff001fec15 = t516;
    *(uint8_t*)0x7fff001fec14 = t517;
    *(uint8_t*)0x7fff001fec13 = t518;
    *(uint8_t*)0x7fff001fec12 = t519;
    *(uint8_t*)0x7fff001fec11 = t520;
    *(uint64_t*)0x7fff001fec10 = v3501;

    // 0x141c3f875: mov qword ptr [rbp - 0x230], rcx
    *(uint64_t*)0x7fff001fec00 = v3514;

    // 0x141c3f884: mov qword ptr [rbp - 0x228], rcx
    *(uint64_t*)0x7fff001fec08 = v3527;

    // 0x141c3f8be: cmp eax, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3f8c8: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v3575;

    // 0x141c3f8dc: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3573;

    // 0x141c3f8ea: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3659;

    // 0x141c3f8f0: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3f9d7: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v3894;

    // 0x141c3f9ed: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3990;

    // 0x141c3fa3d: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4086;

    // 0x141c3facd: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4245;

    // 0x141c3fae3: mov qword ptr [rbp - 0x120], r12
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x141c3faf0: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4235;

    // 0x141c3fafa: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v4311;

    // 0x141c3fb0a: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3fb0f: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v4278;

    // 0x141c3fb27: mov dword ptr [rbp - 0x14], esi
    *(uint32_t*)0x7fff001fee1c = 0x6ddabe;

    // 0x141c3fb38: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3fb41: test r14d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3fbe0: mov qword ptr [rbp - 0x1e0], rax
    *(uint64_t*)0x7fff001fec50 = v4614;

    // 0x141c3fc1e: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v4586;

    // 0x141c3fc34: mov qword ptr [rbp - 0x1d8], rax
    *(uint64_t*)0x7fff001fec58 = v4718;

    // 0x141c3fc89: mov qword ptr [rbp - 0x1d0], rax
    *(uint64_t*)0x7fff001fec60 = v4823;

    // 0x141c3fca6: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v4548;

    // 0x141c3fd1b: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4991;

    // 0x141c3fd3c: cmp dword ptr [rbp - 0x10], ecx
    *(bytes<0>*)<sym> = 0xff800042;

    // 0x141c3fd4f: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5060;

    // 0x141c3fd69: cmp dword ptr [rbp - 0x50], esi
    *(bytes<0>*)<sym> = 0xfff16d2c;

    // 0x141c3fd71: test r13d, 0x7fffff
    *(bytes<0>*)<sym> = 0xe92d4;

    // 0x141c3fde7: cmp r9d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = 0x4;

    // 0x141c3fe01: cmp eax, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3fe2f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5407;

    // 0x141c3feae: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v5426;

    // 0x141c3ff25: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3ff3c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5734;

    // 0x141c3ff60: cmp edi, 4
    *(bytes<0>*)<sym> = 0x7fffbe;

    // 0x141c3ff79: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0xe92d4;

    // 0x141c40040: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v5982;

    // 0x141c400f2: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c40107: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6313;

    // 0x141c40169: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v6472;

    // 0x141c401d4: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v6644;

    // 0x141c40258: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v6821;

    // 0x141c402d4: mov qword ptr [rbp - 0x1b0], rax
    *(uint64_t*)0x7fff001fec80 = v6992;

    // 0x141c40320: mov qword ptr [rbp - 0x1a8], rcx
    *(uint64_t*)0x7fff001fec88 = v7069;

    // 0x141c40427: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v7370;

    // 0x141c40470: mov qword ptr [rbp - 0x188], r8
    *(uint64_t*)0x7fff001feca8 = v7457;

    // 0x141c404a5: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v7517;

    // 0x141c404f7: mov qword ptr [rbp - 0x1c8], rcx
    *(uint64_t*)0x7fff001fec68 = v7610;

    // 0x141c40534: mov qword ptr [rbp - 0x170], rsi
    *(uint64_t*)0x7fff001fecc0 = v7359;

    // 0x141c4053f: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v7712;

    // 0x141c405de: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfd04ca85cd85e4bb;

    // 0x141c405f5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7910;

    // 0x141c4062b: mov qword ptr [rbp - 0x1c0], r10
    *(uint64_t*)0x7fff001fec70 = v7981;

    // 0x141c406f0: mov qword ptr [rbp - 0x168], r12
    *(uint64_t*)0x7fff001fecc8 = v8212;

    // 0x141c4073b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe3f11c3ce285a61f;

    // 0x141c4076d: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v8364;

    // 0x141c407c2: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v8484;

    // 0x141c40843: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v8635;

    // 0x141c408e2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x31eba3b1e0e6cddb;

    // 0x141c408f7: mov qword ptr [rbp - 0x180], rdx
    *(uint64_t*)0x7fff001fecb0 = v8831;

    // 0x141c4090f: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v8852;

    // 0x141c40967: mov qword ptr [rbp - 0x1b8], r12
    *(uint64_t*)0x7fff001fec78 = v8963;

    // 0x141c409bb: mov qword ptr [rbp - 0x150], r12
    *(uint64_t*)0x7fff001fece0 = v9071;

    // 0x141c409d2: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x141c40a09: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed30 = v8831;

    // 0x141c40a6a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa19874ad773b88ca;

    // 0x141c40a7e: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v9284;

    // 0x141c40add: mov qword ptr [rbp - 0x198], r10
    *(uint64_t*)0x7fff001fec98 = v9393;

    // 0x141c40b1e: mov qword ptr [rbp - 0x1a0], rdx
    *(uint64_t*)0x7fff001fec90 = v9466;

    // 0x141c40c33: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v9777;

    // 0x141c40c97: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t521;
    *(uint8_t*)0x7fff001fed66 = t522;
    *(uint8_t*)0x7fff001fed65 = t523;
    *(uint8_t*)0x7fff001fed64 = t524;
    *(uint8_t*)0x7fff001fed63 = t525;
    *(uint8_t*)0x7fff001fed62 = t526;
    *(uint8_t*)0x7fff001fed61 = t527;
    *(uint64_t*)0x7fff001fed60 = v9890;

    // 0x141c40d04: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v10033;

    // 0x141c40d40: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v10089;

    // 0x141c40d4f: mov qword ptr [rbp - 0x178], rdx
    *(uint64_t*)0x7fff001fecb8 = v10068;

    // 0x141c40d9e: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v10211;

    // 0x141c40de1: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v10031;

    // 0x141c40def: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v10360;

    // 0x141c40e98: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v10580;

    // 0x141c40ef2: mov qword ptr [rdx + rdi], r9
    *(uint64_t*)0x7fff001fed30 = v10645;

    // 0x141c40f0f: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v10670;

    // 0x141c40f1c: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v10694;

    // 0x141c40f4a: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v10736;

    // 0x141c40f66: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v10779;

    // 0x141c41015: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v11002;

    // 0x141c4111c: cmp edi, r8d
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x141c4112b: cmp esi, edi
    *(bytes<0>*)<sym> = 0xfffffff1;

    // 0x141c4113e: cmp edi, edx
    *(bytes<0>*)<sym> = 0xf;

    // 0x141c4114e: mov qword ptr [r8], rdx
    *(uint64_t*)0x7fff001fee40 = v11450;

    // 0x141c41151: mov qword ptr [r8 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t528;
    *(uint8_t*)0x7fff001fee4e = t529;
    *(uint8_t*)0x7fff001fee4d = t530;
    *(uint8_t*)0x7fff001fee4c = t531;
    *(uint8_t*)0x7fff001fee4b = t532;
    *(uint8_t*)0x7fff001fee4a = t533;
    *(uint8_t*)0x7fff001fee49 = t534;
    *(uint64_t*)0x7fff001fee48 = v10382;

    // 0x141c4115c: mov qword ptr [r8 + 0x18], rdx
    *(uint64_t*)0x7fff001fee58 = v11474;

    // 0x141c41167: mov qword ptr [r8 + 0x10], rdx
    *(uint64_t*)0x7fff001fee50 = v11487;

    // 0x141c4116b: mov qword ptr [r8 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t535;
    *(uint8_t*)0x7fff001fee76 = t536;
    *(uint8_t*)0x7fff001fee75 = t537;
    *(uint8_t*)0x7fff001fee74 = t538;
    *(uint8_t*)0x7fff001fee73 = t539;
    *(uint8_t*)0x7fff001fee72 = t540;
    *(uint8_t*)0x7fff001fee71 = t541;
    *(uint64_t*)0x7fff001fee70 = v10842;

    // 0x141c41176: mov qword ptr [r8 + 0x48], rdx
    *(uint64_t*)0x7fff001fee88 = v11511;

    // 0x141c4117a: mov qword ptr [r8 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t542;
    *(uint8_t*)0x7fff001fee96 = t543;
    *(uint8_t*)0x7fff001fee95 = t544;
    *(uint8_t*)0x7fff001fee94 = t545;
    *(uint8_t*)0x7fff001fee93 = t546;
    *(uint8_t*)0x7fff001fee92 = t547;
    *(uint8_t*)0x7fff001fee91 = t548;
    *(uint64_t*)0x7fff001fee90 = v11262;

    // 0x141c4117e: mov qword ptr [r8 + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t549;
    *(uint8_t*)0x7fff001feece = t550;
    *(uint8_t*)0x7fff001feecd = t551;
    *(uint8_t*)0x7fff001feecc = t552;
    *(uint8_t*)0x7fff001feecb = t553;
    *(uint8_t*)0x7fff001feeca = t554;
    *(uint8_t*)0x7fff001feec9 = t555;
    *(uint64_t*)0x7fff001feec8 = v11286;

    // 0x141c411bd: mov qword ptr [r8 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t556;
    *(uint8_t*)0x7fff001fef2e = t557;
    *(uint8_t*)0x7fff001fef2d = t558;
    *(uint8_t*)0x7fff001fef2c = t559;
    *(uint8_t*)0x7fff001fef2b = t560;
    *(uint8_t*)0x7fff001fef2a = t561;
    *(uint8_t*)0x7fff001fef29 = t562;
    *(uint64_t*)0x7fff001fef28 = v11615;

    // 0x141c411dc: mov qword ptr [r8 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11650;

    // 0x141c41232: mov qword ptr [r8 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t563;
    *(uint8_t*)0x7fff001fef3e = t564;
    *(uint8_t*)0x7fff001fef3d = t565;
    *(uint8_t*)0x7fff001fef3c = t566;
    *(uint8_t*)0x7fff001fef3b = t567;
    *(uint8_t*)0x7fff001fef3a = t568;
    *(uint8_t*)0x7fff001fef39 = t569;
    *(uint64_t*)0x7fff001fef38 = v11685;

    // 0x141c41379: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v12089;

    // 0x141c414a1: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v12496;

    // 0x141c4150a: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v12587;

    // 0x141c41512: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v12574;

    // 0x141c4159a: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t570;
    *(uint8_t*)0x7fff001fefb6 = t571;
    *(uint8_t*)0x7fff001fefb5 = t572;
    *(uint8_t*)0x7fff001fefb4 = t573;
    *(uint8_t*)0x7fff001fefb3 = t574;
    *(uint8_t*)0x7fff001fefb2 = t575;
    *(uint8_t*)0x7fff001fefb1 = t576;
    *(uint64_t*)0x7fff001fefb0 = v12787;

    // 0x141c415fc: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v12874;

    // 0x141c41604: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v12861;

    // 0x141c416e4: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x3e;
    *(uint8_t*)0x7fff001fefde = 0x80;
    *(uint8_t*)0x7fff001fefdd = 0xed;
    *(uint8_t*)0x7fff001fefdc = 0x90;
    *(uint8_t*)0x7fff001fefdb = 0xf4;
    *(uint8_t*)0x7fff001fefda = 0x77;
    *(uint8_t*)0x7fff001fefd9 = 0xa7;
    *(uint64_t*)0x7fff001fefd8 = v13134;

    // 0x1412ef03e: push rbp
    *(uint8_t*)0x7fff001fee37 = t577;
    *(uint8_t*)0x7fff001fee36 = t578;
    *(uint8_t*)0x7fff001fee35 = t579;
    *(uint8_t*)0x7fff001fee34 = t580;
    *(uint8_t*)0x7fff001fee33 = t581;
    *(uint8_t*)0x7fff001fee32 = t582;
    *(uint8_t*)0x7fff001fee31 = t583;
    *(uint64_t*)0x7fff001fee30 = v13323;

    // 0x1412ef061: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x3e;
    *(uint8_t*)0x7fff001fecce = 0x80;
    *(uint8_t*)0x7fff001feccd = 0xed;
    *(uint8_t*)0x7fff001feccc = 0x90;
    *(uint8_t*)0x7fff001feccb = 0xf4;
    *(uint8_t*)0x7fff001fecca = 0x77;
    *(uint8_t*)0x7fff001fecc9 = 0xa7;
    *(uint64_t*)0x7fff001fecc8 = v13354;

    // 0x1412ef074: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x8bdbd08312ed67c8;

    // 0x1412ef07a: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v13384;

    // 0x1412ef095: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v13408;

    // 0x1412ef099: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v13350;

    // 0x1412ef112: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412ef119: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1412ef14c: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x96;
    *(uint8_t*)0x7fff001feda6 = 0x8;
    *(uint8_t*)0x7fff001feda5 = 0x98;
    *(uint8_t*)0x7fff001feda4 = 0xf5;
    *(uint64_t*)0x7fff001feda0 = v13543;

    // 0x1412ef15d: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412ef164: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1412ef1a9: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412ef1b2: mov dword ptr [rbp - 0x140], ecx
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x1;

    // 0x1412ef228: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v13871;

    // 0x1412ef23b: cmp rax, rcx
    *(bytes<0>*)<sym> = t584;

    // 0x1412ef242: mov r10d, esi
    *(bytes<0>*)<sym> = t585;

    // 0x1412ef245: mov dword ptr [rbp - 0x138], esi
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = t585;

    // 0x1412ef258: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t586;
    *(uint8_t*)0x7fff001fed66 = t587;
    *(uint8_t*)0x7fff001fed65 = t588;
    *(uint8_t*)0x7fff001fed64 = t589;
    *(uint8_t*)0x7fff001fed63 = t590;
    *(uint8_t*)0x7fff001fed62 = t591;
    *(uint8_t*)0x7fff001fed61 = t592;
    *(uint64_t*)0x7fff001fed60 = v13820;

    // 0x1412ef281: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t593;
    *(uint8_t*)0x7fff001fedae = t594;
    *(uint8_t*)0x7fff001fedad = t595;
    *(uint8_t*)0x7fff001fedac = t596;
    *(uint8_t*)0x7fff001fedab = t597;
    *(uint8_t*)0x7fff001fedaa = t598;
    *(uint8_t*)0x7fff001feda9 = t599;
    *(uint64_t*)0x7fff001feda8 = v13865;

    // 0x1412ef294: cmp r8, rax
    *(bytes<0>*)<sym> = t600;

    // 0x1412ef29a: mov r11d, ecx
    *(bytes<0>*)<sym> = t601;

    // 0x1412ef29d: mov dword ptr [rbp - 0x13c], ecx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = t602;
    *(uint32_t*)0x7fff001fecf4 = t601;

    // 0x1412ef2d2: and esi, r10d
    *(bytes<0>*)<sym> = t603;

    // 0x1412ef2e4: cmp r8, rax
    *(bytes<0>*)<sym> = t604;

    // 0x1412ef2ea: mov eax, ecx
    *(bytes<0>*)<sym> = t605;

    // 0x1412ef2ec: mov dword ptr [rbp - 0x134], ecx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = t606;
    *(uint32_t*)0x7fff001fecfc = t605;

    // 0x1412ef2fc: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v14135;

    // 0x1412ef310: and esi, eax
    *(bytes<0>*)<sym> = t607;

    // 0x1412ef312: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t608;
    *(uint8_t*)0x7fff001fedce = t609;
    *(uint8_t*)0x7fff001fedcd = t610;
    *(uint8_t*)0x7fff001fedcc = t611;
    *(uint8_t*)0x7fff001fedcb = t612;
    *(uint8_t*)0x7fff001fedca = t613;
    *(uint8_t*)0x7fff001fedc9 = t614;
    *(uint64_t*)0x7fff001fedc8 = v14173;

    // 0x1412ef316: or esi, ebx
    *(bytes<0>*)<sym> = t615;

    // 0x1412ef344: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v13352;

    // 0x1412ef34f: cmp rax, rbx
    *(bytes<0>*)<sym> = v14230;

    // 0x1412ef364: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x62;
    *(uint8_t*)0x7fff001fec8e = 0x1c;
    *(uint8_t*)0x7fff001fec8d = 0xf8;
    *(uint8_t*)0x7fff001fec8c = 0xa8;
    *(uint8_t*)0x7fff001fec8b = 0xfc;
    *(uint8_t*)0x7fff001fec8a = 0x59;
    *(uint8_t*)0x7fff001fec89 = 0x17;
    *(uint64_t*)0x7fff001fec88 = v14291;

    // 0x1412ef370: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t616;
    *(uint8_t*)0x7fff001fee16 = t617;
    *(uint8_t*)0x7fff001fee15 = t618;
    *(uint8_t*)0x7fff001fee14 = t619;
    *(uint8_t*)0x7fff001fee13 = t620;
    *(uint8_t*)0x7fff001fee12 = t621;
    *(uint8_t*)0x7fff001fee11 = t622;
    *(uint64_t*)0x7fff001fee10 = v14304;

    // 0x1412ef379: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v14317;

    // 0x1412ef385: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v14330;

    // 0x1412ef391: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x42;
    *(uint8_t*)0x7fff001fed5e = 0x1;
    *(uint8_t*)0x7fff001fed5d = 0x64;
    *(uint8_t*)0x7fff001fed5c = 0xe3;
    *(uint8_t*)0x7fff001fed5b = 0x9d;
    *(uint8_t*)0x7fff001fed5a = 0x83;
    *(uint8_t*)0x7fff001fed59 = 0x94;
    *(uint64_t*)0x7fff001fed58 = v14343;

    // 0x1412ef39d: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t623;
    *(uint8_t*)0x7fff001fecb6 = t624;
    *(uint8_t*)0x7fff001fecb5 = t625;
    *(uint8_t*)0x7fff001fecb4 = t626;
    *(uint8_t*)0x7fff001fecb3 = t627;
    *(uint8_t*)0x7fff001fecb2 = t628;
    *(uint8_t*)0x7fff001fecb1 = t629;
    *(uint64_t*)0x7fff001fecb0 = v14356;

    // 0x1412ef3ac: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = t630;
    *(uint8_t*)0x7fff001febce = t631;
    *(uint8_t*)0x7fff001febcd = t632;
    *(uint8_t*)0x7fff001febcc = t633;
    *(uint8_t*)0x7fff001febcb = t634;
    *(uint8_t*)0x7fff001febca = t635;
    *(uint8_t*)0x7fff001febc9 = t636;
    *(uint64_t*)0x7fff001febc8 = v14369;

    // 0x1412ef3bb: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x1;
    *(uint8_t*)0x7fff001fec83 = 0x40;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x3d;
    *(uint64_t*)0x7fff001fec80 = v14382;

    // 0x1412ef3ca: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = t637;
    *(uint8_t*)0x7fff001febc6 = t638;
    *(uint8_t*)0x7fff001febc5 = t639;
    *(uint8_t*)0x7fff001febc4 = t640;
    *(uint8_t*)0x7fff001febc3 = t641;
    *(uint8_t*)0x7fff001febc2 = t642;
    *(uint8_t*)0x7fff001febc1 = t643;
    *(uint64_t*)0x7fff001febc0 = v14395;

    // 0x1412ef3d9: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v14408;

    // 0x1412ef3e8: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t644;
    *(uint8_t*)0x7fff001fed76 = t645;
    *(uint8_t*)0x7fff001fed75 = t646;
    *(uint8_t*)0x7fff001fed74 = t647;
    *(uint8_t*)0x7fff001fed73 = t648;
    *(uint8_t*)0x7fff001fed72 = t649;
    *(uint8_t*)0x7fff001fed71 = t650;
    *(uint64_t*)0x7fff001fed70 = v14421;

    // 0x1412ef3f7: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v14434;

    // 0x1412ef406: mov qword ptr [rbp - 0x280], rax
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v14447;

    // 0x1412ef415: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = t651;
    *(uint8_t*)0x7fff001febae = t652;
    *(uint8_t*)0x7fff001febad = t653;
    *(uint8_t*)0x7fff001febac = t654;
    *(uint8_t*)0x7fff001febab = t655;
    *(uint8_t*)0x7fff001febaa = t656;
    *(uint8_t*)0x7fff001feba9 = t657;
    *(uint64_t*)0x7fff001feba8 = v14460;

    // 0x1412ef424: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v14473;

    // 0x1412ef433: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v14486;

    // 0x1412ef469: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v12504;

    // 0x1412ef4bf: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412ef4c9: mov dword ptr [rbp - 0x12c], esi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint32_t*)0x7fff001fed04 = 0x1;

    // 0x1412ef4dc: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v14507;

    // 0x1412ef508: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0xc5;
    *(uint8_t*)0x7fff001fedbe = 0x82;
    *(uint8_t*)0x7fff001fedbd = 0xaa;
    *(uint8_t*)0x7fff001fedbc = 0x75;
    *(uint64_t*)0x7fff001fedb8 = v14614;

    // 0x1412ef518: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412ef51f: mov dword ptr [rbp - 0x130], edi
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x1;

    // 0x1412ef563: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412ef56e: mov dword ptr [rbp - 0x128], ecx
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x1;

    // 0x1412ef579: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v14869;

    // 0x1412ef57d: or r14d, eax
    *(bytes<0>*)<sym> = t658;

    // 0x1412ef584: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t659;
    *(uint8_t*)0x7fff001fee1e = t660;
    *(uint8_t*)0x7fff001fee1d = t661;
    *(uint8_t*)0x7fff001fee1c = t662;
    *(uint8_t*)0x7fff001fee1b = t663;
    *(uint8_t*)0x7fff001fee1a = t664;
    *(uint8_t*)0x7fff001fee19 = t665;
    *(uint64_t*)0x7fff001fee18 = v14888;

    // 0x1412ef5a4: cmp rax, rbx
    *(bytes<0>*)<sym> = v14928;

    // 0x1412ef5e8: cmp rcx, 0x18
    *(bytes<0>*)<sym> = t666;

    // 0x1412ef5ec: adc r14d, 0
    *(bytes<0>*)<sym> = t667;

    // 0x1412ef605: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t668;
    *(uint8_t*)0x7fff001fedf6 = t669;
    *(uint8_t*)0x7fff001fedf5 = t670;
    *(uint8_t*)0x7fff001fedf4 = t671;
    *(uint8_t*)0x7fff001fedf3 = t672;
    *(uint8_t*)0x7fff001fedf2 = t673;
    *(uint8_t*)0x7fff001fedf1 = t674;
    *(uint64_t*)0x7fff001fedf0 = v15066;

    // 0x1412ef619: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v15097;

    // 0x1412ef62e: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t675;
    *(uint8_t*)0x7fff001fecc6 = t676;
    *(uint8_t*)0x7fff001fecc5 = t677;
    *(uint8_t*)0x7fff001fecc4 = t678;
    *(uint8_t*)0x7fff001fecc3 = t679;
    *(uint8_t*)0x7fff001fecc2 = t680;
    *(uint8_t*)0x7fff001fecc1 = t681;
    *(uint64_t*)0x7fff001fecc0 = v15121;

    // 0x1412ef659: mov qword ptr [rbp - 0x210], rdi
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v15186;

    // 0x1412ef670: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v15224;

    // 0x1412ef677: test r10d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412ef685: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412ef6a7: mov dword ptr [rbp - 0x10c], esi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x1412ef6b4: mov dword ptr [rbp - 0x110], eax
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint8_t*)0x7fff001fed20 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x1412ef6ba: cmp r8w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412ef6c1: test r10d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412ef6d1: test edx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412ef6fc: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v15464;

    // 0x1412ef72c: cmp qword ptr [rbp - 0x170], r8
    *(bytes<0>*)<sym> = t682;

    // 0x1412ef733: adc edi, r13d
    *(bytes<0>*)<sym> = t683;

    // 0x1412ef736: mov qword ptr [rbp - 0x240], rdi
    *(uint8_t*)0x7fff001febf7 = t684;
    *(uint8_t*)0x7fff001febf6 = t685;
    *(uint8_t*)0x7fff001febf5 = t686;
    *(uint8_t*)0x7fff001febf4 = t687;
    *(uint8_t*)0x7fff001febf3 = t688;
    *(uint8_t*)0x7fff001febf2 = t689;
    *(uint8_t*)0x7fff001febf1 = t690;
    *(uint64_t*)0x7fff001febf0 = v15538;

    // 0x1412ef73d: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1412ef741: adc edi, -1
    *(bytes<0>*)<sym> = t691;

    // 0x1412ef747: cmp r9, rcx
    *(bytes<0>*)<sym> = v15574;

    // 0x1412ef74a: adc edi, 0
    *(bytes<0>*)<sym> = t692;

    // 0x1412ef7c1: cmp rdi, rax
    *(bytes<0>*)<sym> = t693;

    // 0x1412ef7c7: mov edi, ecx
    *(bytes<0>*)<sym> = t694;

    // 0x1412ef7c9: mov dword ptr [rbp - 0x124], ecx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = t695;
    *(uint32_t*)0x7fff001fed0c = t694;

    // 0x1412ef7dc: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t696;
    *(uint8_t*)0x7fff001fed6e = t697;
    *(uint8_t*)0x7fff001fed6d = t698;
    *(uint8_t*)0x7fff001fed6c = t699;
    *(uint8_t*)0x7fff001fed6b = t700;
    *(uint8_t*)0x7fff001fed6a = t701;
    *(uint8_t*)0x7fff001fed69 = t702;
    *(uint64_t*)0x7fff001fed68 = v15665;

    // 0x1412ef808: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t703;
    *(uint8_t*)0x7fff001fed86 = t704;
    *(uint8_t*)0x7fff001fed85 = t705;
    *(uint8_t*)0x7fff001fed84 = t706;
    *(uint8_t*)0x7fff001fed83 = t707;
    *(uint8_t*)0x7fff001fed82 = t708;
    *(uint8_t*)0x7fff001fed81 = t709;
    *(uint64_t*)0x7fff001fed80 = v15703;

    // 0x1412ef81b: cmp rsi, rax
    *(bytes<0>*)<sym> = t710;

    // 0x1412ef824: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v15853;

    // 0x1412ef857: and r9d, edi
    *(bytes<0>*)<sym> = t711;

    // 0x1412ef867: cmp rsi, rax
    *(bytes<0>*)<sym> = t712;

    // 0x1412ef872: mov dword ptr [rbp - 0x120], eax
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = t713;

    // 0x1412ef878: and r9d, eax
    *(bytes<0>*)<sym> = t714;

    // 0x1412ef87b: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t715;
    *(uint8_t*)0x7fff001fee0e = t716;
    *(uint8_t*)0x7fff001fee0d = t717;
    *(uint8_t*)0x7fff001fee0c = t718;
    *(uint8_t*)0x7fff001fee0b = t719;
    *(uint8_t*)0x7fff001fee0a = t720;
    *(uint8_t*)0x7fff001fee09 = t721;
    *(uint64_t*)0x7fff001fee08 = v15956;

    // 0x1412ef883: or r10d, r9d
    *(bytes<0>*)<sym> = t722;

    // 0x1412ef93b: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412ef944: mov dword ptr [rbp - 0x118], esi
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x1;

    // 0x1412ef957: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v16092;

    // 0x1412ef983: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x6c;
    *(uint8_t*)0x7fff001fed8e = 0x1e;
    *(uint8_t*)0x7fff001fed8d = 0x6d;
    *(uint8_t*)0x7fff001fed8c = 0x1a;
    *(uint64_t*)0x7fff001fed88 = v16152;

    // 0x1412ef996: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412ef99f: mov dword ptr [rbp - 0x11c], ecx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint32_t*)0x7fff001fed14 = 0x1;

    // 0x1412ef9e5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412ef9eb: mov dword ptr [rbp - 0x114], ecx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint32_t*)0x7fff001fed1c = 0x1;

    // 0x1412efa04: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v16403;

    // 0x1412efa0b: or eax, esi
    *(bytes<0>*)<sym> = t723;

    // 0x1412efa0d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t724;
    *(uint8_t*)0x7fff001fee1e = t725;
    *(uint8_t*)0x7fff001fee1d = t726;
    *(uint8_t*)0x7fff001fee1c = t727;
    *(uint8_t*)0x7fff001fee1b = t728;
    *(uint8_t*)0x7fff001fee1a = t729;
    *(uint8_t*)0x7fff001fee19 = t730;
    *(uint64_t*)0x7fff001fee18 = v16424;

    // 0x1412efb2d: cmp r9, rax
    *(bytes<0>*)<sym> = t731;

    // 0x1412efb3b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v16762;

    // 0x1412efb4a: and ecx, edi
    *(bytes<0>*)<sym> = t732;

    // 0x1412efc01: mov qword ptr [rbp - 0x1f8], r8
    *(uint8_t*)0x7fff001fec3f = t733;
    *(uint8_t*)0x7fff001fec3e = t734;
    *(uint8_t*)0x7fff001fec3d = t735;
    *(uint8_t*)0x7fff001fec3c = t736;
    *(uint8_t*)0x7fff001fec3b = t737;
    *(uint8_t*)0x7fff001fec3a = t738;
    *(uint8_t*)0x7fff001fec39 = t739;
    *(uint64_t*)0x7fff001fec38 = v16787;

    // 0x1412efc2e: mov qword ptr [rbp - 0x208], r9
    *(uint8_t*)0x7fff001fec2f = t740;
    *(uint8_t*)0x7fff001fec2e = t741;
    *(uint8_t*)0x7fff001fec2d = t742;
    *(uint8_t*)0x7fff001fec2c = t743;
    *(uint8_t*)0x7fff001fec2b = t744;
    *(uint8_t*)0x7fff001fec2a = t745;
    *(uint8_t*)0x7fff001fec29 = t746;
    *(uint64_t*)0x7fff001fec28 = v17035;

    // 0x1412efcbb: cmp rcx, rdi
    *(bytes<0>*)<sym> = v17111;

    // 0x1412efcde: cmp rcx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412efd16: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x1;
    *(uint8_t*)0x7fff001fec33 = 0x40;
    *(uint8_t*)0x7fff001fec32 = 0x1b;
    *(uint8_t*)0x7fff001fec31 = 0xd;
    *(uint64_t*)0x7fff001fec30 = v17322;

    // 0x1412efd7f: mov qword ptr [rbp - 0x260], rsi
    *(uint8_t*)0x7fff001febd7 = t747;
    *(uint8_t*)0x7fff001febd6 = t748;
    *(uint8_t*)0x7fff001febd5 = t749;
    *(uint8_t*)0x7fff001febd4 = t750;
    *(uint8_t*)0x7fff001febd3 = t751;
    *(uint8_t*)0x7fff001febd2 = t752;
    *(uint8_t*)0x7fff001febd1 = t753;
    *(uint64_t*)0x7fff001febd0 = v17434;

    // 0x1412efe54: cmp r9, rcx
    *(bytes<0>*)<sym> = t754;

    // 0x1412efe5f: and ecx, edi
    *(bytes<0>*)<sym> = t755;

    // 0x1412efe64: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = t756;
    *(uint8_t*)0x7fff001fec46 = t757;
    *(uint8_t*)0x7fff001fec45 = t758;
    *(uint8_t*)0x7fff001fec44 = t759;
    *(uint8_t*)0x7fff001fec43 = t760;
    *(uint8_t*)0x7fff001fec42 = t761;
    *(uint8_t*)0x7fff001fec41 = t762;
    *(uint64_t*)0x7fff001fec40 = v17698;

    // 0x1412efec9: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t763;
    *(uint8_t*)0x7fff001fedde = t764;
    *(uint8_t*)0x7fff001feddd = t765;
    *(uint8_t*)0x7fff001feddc = t766;
    *(uint8_t*)0x7fff001feddb = t767;
    *(uint8_t*)0x7fff001fedda = t768;
    *(uint8_t*)0x7fff001fedd9 = t769;
    *(uint64_t*)0x7fff001fedd8 = v17822;

    // 0x1412efed7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v17846;

    // 0x1412efefb: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd2a37300d829e915;

    // 0x1412eff04: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v17902;

    // 0x1412eff43: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x63b6c3209a014ffe;

    // 0x1412eff4c: mov dword ptr [rbp - 0x108], edx
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x1412eff99: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf9d26d5b273d9fc0;

    // 0x1412effa2: mov dword ptr [rbp - 0x104], edx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x1412effd4: mov qword ptr [rbp - 0x258], rdi
    *(uint8_t*)0x7fff001febdf = 0xb9;
    *(uint8_t*)0x7fff001febde = 0xec;
    *(uint8_t*)0x7fff001febdd = 0xee;
    *(uint8_t*)0x7fff001febdc = 0x93;
    *(uint8_t*)0x7fff001febdb = 0x3e;
    *(uint8_t*)0x7fff001febda = 0x45;
    *(uint8_t*)0x7fff001febd9 = 0x17;
    *(uint64_t*)0x7fff001febd8 = v18156;

    // 0x1412f0028: mov qword ptr [rbp - 0x238], rdi
    *(uint8_t*)0x7fff001febff = 0x75;
    *(uint8_t*)0x7fff001febfe = 0x89;
    *(uint8_t*)0x7fff001febfd = 0xe9;
    *(uint8_t*)0x7fff001febfc = 0x20;
    *(uint8_t*)0x7fff001febfb = 0xa;
    *(uint8_t*)0x7fff001febfa = 0x62;
    *(uint8_t*)0x7fff001febf9 = 0xc3;
    *(uint64_t*)0x7fff001febf8 = v18253;

    // 0x1412f0036: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v18273;

    // 0x1412f008b: mov qword ptr [rbp - 0x230], r8
    *(uint8_t*)0x7fff001fec07 = t770;
    *(uint8_t*)0x7fff001fec06 = t771;
    *(uint8_t*)0x7fff001fec05 = t772;
    *(uint8_t*)0x7fff001fec04 = t773;
    *(uint8_t*)0x7fff001fec03 = t774;
    *(uint8_t*)0x7fff001fec02 = t775;
    *(uint8_t*)0x7fff001fec01 = t776;
    *(uint64_t*)0x7fff001fec00 = v18374;

    // 0x1412f0099: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v18394;

    // 0x1412f00ec: mov qword ptr [rbp - 0x228], r10
    *(uint8_t*)0x7fff001fec0f = 0x24;
    *(uint8_t*)0x7fff001fec0e = 0x2;
    *(uint8_t*)0x7fff001fec0d = 0xe1;
    *(uint8_t*)0x7fff001fec0c = 0x81;
    *(uint8_t*)0x7fff001fec0b = 0x25;
    *(uint8_t*)0x7fff001fec0a = 0x1e;
    *(uint8_t*)0x7fff001fec09 = 0x1;
    *(uint64_t*)0x7fff001fec08 = v18489;

    // 0x1412f00fa: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v18509;

    // 0x1412f0152: mov qword ptr [rbp - 0x220], r10
    *(uint8_t*)0x7fff001fec17 = t777;
    *(uint8_t*)0x7fff001fec16 = t778;
    *(uint8_t*)0x7fff001fec15 = t779;
    *(uint8_t*)0x7fff001fec14 = t780;
    *(uint8_t*)0x7fff001fec13 = t781;
    *(uint8_t*)0x7fff001fec12 = t782;
    *(uint8_t*)0x7fff001fec11 = t783;
    *(uint64_t*)0x7fff001fec10 = v18618;

    // 0x1412f0160: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v18638;

    // 0x1412f01bb: mov qword ptr [rbp - 0x218], r11
    *(uint8_t*)0x7fff001fec1f = 0xcb;
    *(uint8_t*)0x7fff001fec1e = 0x54;
    *(uint8_t*)0x7fff001fec1d = 0x1;
    *(uint8_t*)0x7fff001fec1c = 0xb0;
    *(uint8_t*)0x7fff001fec1b = 0xfa;
    *(uint8_t*)0x7fff001fec1a = 0xb0;
    *(uint8_t*)0x7fff001fec19 = 0xe1;
    *(uint64_t*)0x7fff001fec18 = v18755;

    // 0x1412f01d2: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v18793;

    // 0x1412f0207: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v18883;

    // 0x1412f0212: mov qword ptr [rbp - 0x1d8], r14
    *(uint8_t*)0x7fff001fec5f = t784;
    *(uint8_t*)0x7fff001fec5e = t785;
    *(uint8_t*)0x7fff001fec5d = t786;
    *(uint8_t*)0x7fff001fec5c = t787;
    *(uint8_t*)0x7fff001fec5b = t788;
    *(uint8_t*)0x7fff001fec5a = t789;
    *(uint8_t*)0x7fff001fec59 = t790;
    *(uint64_t*)0x7fff001fec58 = v18905;

    // 0x1412f0257: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x17cf0;

    // 0x1412f025f: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xfffd16a0;

    // 0x1412f028c: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x8b;
    *(uint8_t*)0x7fff001fed9e = 0x25;
    *(uint8_t*)0x7fff001fed9d = 0x3;
    *(uint8_t*)0x7fff001fed9c = 0x10;
    *(uint64_t*)0x7fff001fed98 = v17235;

    // 0x1412f02a4: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0xfff8869e;

    // 0x1412f02ad: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x18869e;

    // 0x1412f02ca: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0xef7e8;

    // 0x1412f02de: cmp eax, r14d
    *(bytes<0>*)<sym> = 0xef7e8;

    // 0x1412f0321: cmp eax, esi
    *(bytes<0>*)<sym> = 0x2c941;

    // 0x1412f032d: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x2c941;

    // 0x1412f034d: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x1bff7f;

    // 0x1412f035a: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xfffbff7f;

    // 0x1412f0398: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v19495;

    // 0x1412f03c7: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t791;
    *(uint8_t*)0x7fff001fec66 = t792;
    *(uint8_t*)0x7fff001fec65 = t793;
    *(uint8_t*)0x7fff001fec64 = t794;
    *(uint8_t*)0x7fff001fec63 = t795;
    *(uint8_t*)0x7fff001fec62 = t796;
    *(uint8_t*)0x7fff001fec61 = t797;
    *(uint64_t*)0x7fff001fec60 = v19553;

    // 0x1412f03d4: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = t798;
    *(uint8_t*)0x7fff001fec6e = t799;
    *(uint8_t*)0x7fff001fec6d = t800;
    *(uint8_t*)0x7fff001fec6c = t801;
    *(uint8_t*)0x7fff001fec6b = t802;
    *(uint8_t*)0x7fff001fec6a = t803;
    *(uint8_t*)0x7fff001fec69 = t804;
    *(uint64_t*)0x7fff001fec68 = v19574;

    // 0x1412f0436: mov qword ptr [rbp - 0x1e0], r8
    *(uint8_t*)0x7fff001fec57 = t805;
    *(uint8_t*)0x7fff001fec56 = t806;
    *(uint8_t*)0x7fff001fec55 = t807;
    *(uint8_t*)0x7fff001fec54 = t808;
    *(uint8_t*)0x7fff001fec53 = t809;
    *(uint8_t*)0x7fff001fec52 = t810;
    *(uint8_t*)0x7fff001fec51 = t811;
    *(uint64_t*)0x7fff001fec50 = v19684;

    // 0x1412f0444: mov qword ptr [rbp - 0x1e8], r9
    *(uint8_t*)0x7fff001fec4f = t812;
    *(uint8_t*)0x7fff001fec4e = t813;
    *(uint8_t*)0x7fff001fec4d = t814;
    *(uint8_t*)0x7fff001fec4c = t815;
    *(uint8_t*)0x7fff001fec4b = t816;
    *(uint8_t*)0x7fff001fec4a = t817;
    *(uint8_t*)0x7fff001fec49 = t818;
    *(uint64_t*)0x7fff001fec48 = v19706;

    // 0x1412f0455: mov ecx, r9d
    *(bytes<0>*)<sym> = t819;

    // 0x1412f0458: xor ecx, r8d
    *(bytes<0>*)<sym> = t820;

    // 0x1412f045b: xor ecx, 0x8f5db23f
    *(bytes<0>*)<sym> = t821;

    // 0x1412f0461: add ecx, 0xa0e9e839
    *(bytes<0>*)<sym> = t822;

    // 0x1412f0469: and eax, 0x7f
    *(bytes<0>*)<sym> = t823;

    // 0x1412f0488: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v19798;

    // 0x1412f0493: shr edx, 7
    *(bytes<0>*)<sym> = t824;

    // 0x1412f0496: and edx, 0x7f
    *(bytes<0>*)<sym> = t825;

    // 0x1412f04c0: mov dword ptr [rbp - 8], edi
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1412f04ca: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v19912;

    // 0x1412f04d0: mov dword ptr [rbp - 0x90], ebx
    *(uint8_t*)0x7fff001feda3 = t826;
    *(uint8_t*)0x7fff001feda2 = t827;
    *(uint8_t*)0x7fff001feda1 = t828;
    *(uint32_t*)0x7fff001feda0 = v19762;

    // 0x1412f04d9: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v19939;

    // 0x1412f04e2: shr edi, 0xe
    *(bytes<0>*)<sym> = t829;

    // 0x1412f04e5: and edi, 0x7f
    *(bytes<0>*)<sym> = t830;

    // 0x1412f04ed: mov dword ptr [rbp - 0x88], edi
    *(uint8_t*)0x7fff001fedab = t831;
    *(uint8_t*)0x7fff001fedaa = t832;
    *(uint8_t*)0x7fff001feda9 = t833;
    *(uint32_t*)0x7fff001feda8 = v19964;

    // 0x1412f04f7: mov dword ptr [rbp - 0x78], edx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1412f04fa: mov dword ptr [rbp - 0x100], r13d
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x1412f0507: mov dword ptr [rbp - 0xf8], r14d
    *(uint8_t*)0x7fff001fed3b = t834;
    *(uint8_t*)0x7fff001fed3a = t835;
    *(uint8_t*)0x7fff001fed39 = t836;
    *(uint32_t*)0x7fff001fed38 = v19832;

    // 0x1412f050e: mov dword ptr [rbp - 0xfc], r9d
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x1412f0519: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v20019;

    // 0x1412f0524: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v20034;

    // 0x1412f0553: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v20099;

    // 0x1412f0567: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v20130;

    // 0x1412f0571: shr r9d, 0x15
    *(bytes<0>*)<sym> = t837;

    // 0x1412f0575: and r9d, 0x7f
    *(bytes<0>*)<sym> = t838;

    // 0x1412f0598: mov qword ptr [rbp - 0x1c0], r11
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v20194;

    // 0x1412f05a2: cmp si, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f05b6: cmp ax, word ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f05c1: cmp r15w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f05ec: mov dword ptr [rbp - 0xec], edi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x1412f0608: mov dword ptr [rbp - 0xf4], r13d
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x1412f0618: mov dword ptr [rbp - 0xf0], r8d
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1412f0638: test eax, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f066b: cmp ax, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f0688: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1412f0695: mov dword ptr [rbp - 0x88], esi
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1412f06b0: mov dword ptr [rbp - 0x90], esi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1412f06b6: shr ecx, 0x1c
    *(bytes<0>*)<sym> = t839;

    // 0x1412f06c0: shr dword ptr [rbp - 0xa0], 7
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1412f06c7: shr dword ptr [rbp - 0xa8], 7
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1412f06d2: shr dword ptr [rbp - 0x98], 7
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1412f06fa: cmp r11w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f0701: mov dword ptr [rbp - 0x50], ebx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1412f0715: cmp si, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f0726: cmp r8w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f0755: cmp r11w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f075e: cmp r14w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f0791: cmp r8w, word ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f07f7: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v21056;

    // 0x1412f0802: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t840;
    *(uint8_t*)0x7fff001fee16 = t841;
    *(uint8_t*)0x7fff001fee15 = t842;
    *(uint8_t*)0x7fff001fee14 = t843;
    *(uint8_t*)0x7fff001fee13 = t844;
    *(uint8_t*)0x7fff001fee12 = t845;
    *(uint8_t*)0x7fff001fee11 = t846;
    *(uint64_t*)0x7fff001fee10 = v21078;

    // 0x1412f08f6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v21315;

    // 0x1412f0945: mov edi, dword ptr [rbp - 0x134]
    *(bytes<0>*)<sym> = t605;

    // 0x1412f094b: and edi, dword ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = t847;

    // 0x1412f0951: mov eax, dword ptr [rbp - 0x13c]
    *(bytes<0>*)<sym> = t601;

    // 0x1412f09a1: mov ebx, dword ptr [rbp - 0x124]
    *(bytes<0>*)<sym> = t694;

    // 0x1412f09b0: and ecx, dword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = t848;

    // 0x1412f09bd: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v21585;

    // 0x1412f09ef: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x40;
    *(uint8_t*)0x7fff001fec7a = 0x1b;
    *(uint8_t*)0x7fff001fec79 = 0xd;
    *(uint64_t*)0x7fff001fec78 = v21642;

    // 0x1412f0a0c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t849;
    *(uint8_t*)0x7fff001fedfe = t850;
    *(uint8_t*)0x7fff001fedfd = t851;
    *(uint8_t*)0x7fff001fedfc = t852;
    *(uint8_t*)0x7fff001fedfb = t853;
    *(uint8_t*)0x7fff001fedfa = t854;
    *(uint8_t*)0x7fff001fedf9 = t855;
    *(uint64_t*)0x7fff001fedf8 = v21659;

    // 0x1412f0a17: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fee47 = t849;
    *(uint8_t*)0x7fff001fee46 = t850;
    *(uint8_t*)0x7fff001fee45 = t851;
    *(uint8_t*)0x7fff001fee44 = t852;
    *(uint8_t*)0x7fff001fee43 = t853;
    *(uint8_t*)0x7fff001fee42 = t854;
    *(uint8_t*)0x7fff001fee41 = t855;
    *(uint64_t*)0x7fff001fee40 = v21659;

    // 0x1412f0a1e: mov qword ptr [r15 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t856;
    *(uint8_t*)0x7fff001fee4e = t857;
    *(uint8_t*)0x7fff001fee4d = t858;
    *(uint8_t*)0x7fff001fee4c = t859;
    *(uint8_t*)0x7fff001fee4b = t860;
    *(uint8_t*)0x7fff001fee4a = t861;
    *(uint8_t*)0x7fff001fee49 = t862;
    *(uint64_t*)0x7fff001fee48 = v21685;

    // 0x1412f0a22: mov qword ptr [r15 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v21630;

    // 0x1412f0a26: mov qword ptr [r15 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v21622;

    // 0x1412f0adf: mov qword ptr [r15 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v21889;

    // 0x1412f0b40: mov qword ptr [r15 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t863;
    *(uint8_t*)0x7fff001fee96 = t864;
    *(uint8_t*)0x7fff001fee95 = t865;
    *(uint8_t*)0x7fff001fee94 = t866;
    *(uint8_t*)0x7fff001fee93 = t867;
    *(uint8_t*)0x7fff001fee92 = t868;
    *(uint8_t*)0x7fff001fee91 = t869;
    *(uint64_t*)0x7fff001fee90 = v21973;

    // 0x1412f0bc1: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v21971;

    // 0x1412f0bc8: mov qword ptr [r15 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t870;
    *(uint8_t*)0x7fff001feece = t871;
    *(uint8_t*)0x7fff001feecd = t872;
    *(uint8_t*)0x7fff001feecc = t873;
    *(uint8_t*)0x7fff001feecb = t874;
    *(uint8_t*)0x7fff001feeca = t875;
    *(uint8_t*)0x7fff001feec9 = t876;
    *(uint64_t*)0x7fff001feec8 = v22119;

    // 0x1412f0c77: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t877;
    *(uint8_t*)0x7fff001fee16 = t878;
    *(uint8_t*)0x7fff001fee15 = t879;
    *(uint8_t*)0x7fff001fee14 = t880;
    *(uint8_t*)0x7fff001fee13 = t881;
    *(uint8_t*)0x7fff001fee12 = t882;
    *(uint8_t*)0x7fff001fee11 = t883;
    *(uint64_t*)0x7fff001fee10 = v22292;
```
