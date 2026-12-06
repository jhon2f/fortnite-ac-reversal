# Devirtualized pseudocode — chain bdll_1803bf77b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bf77b` |
| seed | `0xab733589b7ba97ff` |
| insns_emulated | `4000` |
| expected_insns | `6313` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180d93540` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3566 |
| raw mem_writes | 2525 |
| stmts after lifting | 6091 |
| constant-only writes before fold | 4471 |
| constant-only writes after fold  | 4471 |
| byte-stores coalesced | 313 |
| stmts killed by DCE | 3206 |
| CSE duplicate RHS avoided | 27 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x0
   rdx = 0x0
   r12 = 0xfd1ca0090d6f54b3
   r13 = 0x0
   rsp = 0x7fff001fea00
   rip = 0x180d93543
```

## CSE common sub-expressions

```
    t1 = (v2809 & v2807)
    t2 = (v2835 & v2807)
    t3 = (v2844 + 0x1c)
    t4 = (v2846 & v2807)
    t5 = (v2861 >> 0x26)
    t6 = zext<?>(v2877)
    t7 = zext<?>(v2911)
    t8 = (v2912 << 0x26)
    t9 = (v2920 | v2854)
   t10 = (v3231 - v2927)
   t11 = (v3968 >> 0x22)
   t12 = (v3970 - v3850)
   t13 = (v4204 - v3850)
   t14 = (v3947 + v4223)
   t15 = (v17774 * v3850)
   t16 = zext<?>(v17780)
   t17 = zext<?>(v17783)
   t18 = zext<?>(v17798)
   t19 = zext<?>(v17801)
   t20 = zext<?>(v17809)
   t21 = zext<?>(v17812)
   t22 = zext<?>(v17821)
   t23 = (v17847 >> 0x1e)
   t24 = zext<?>(v17856)
   t25 = zext<?>(v17859)
   t26 = concat(0x0, (((~(v17885) & ~(v17889)) == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v17893)
   t28 = zext<?>(v17898)
   t29 = zext<?>(v17914)
   t30 = (v17915 << 0x1e)
   t31 = (v17925 | v17822)
   t32 = zext<?>(v17939)
   t33 = (v17954 >> 0x3c)
   t34 = concat(0x0, (extract<7:0>(v17956) + zext<?>(v17965)))
   t35 = concat(0x0, (((~(v17981) & ~(v17985)) == 1) ? 0x1 : 0x0))
   t36 = concat(extract<63:8>(v17822), ((v17994 == 1) ? 0x1 : 0x0))
   t37 = concat(0x0, ((((~(v17885) & ~(v17889)) == 1) ? 0x1 : 0x0) & ((v17994 == 1) ? 0x1 : 0x0)))
   t38 = concat(0x0, (((((~(v17885) & ~(v17889)) == 1) ? 0x1 : 0x0) & ((v17994 == 1) ? 0x1 : 0x0)) | (((~(v17981) & ~(v17985)) == 1) ? 0x1 : 0x0)))
   t39 = concat(0x0, ((((((~(v17885) & ~(v17889)) == 1) ? 0x1 : 0x0) & ((v17994 == 1) ? 0x1 : 0x0)) | (((~(v17981) & ~(v17985)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v17956) + zext<?>(v17965))))
   t40 = zext<?>(v18021)
   t41 = (v18022 << 0x3c)
   t42 = (v17932 & v18031)
   t43 = (v18033 | v18024)
   t44 = (v18049 - v18040)
   t45 = zext<?>(v18307)
   t46 = zext<?>(v18312)
   t47 = zext<?>(v18320)
   t48 = zext<?>(v18323)
   t49 = zext<?>(v18334)
   t50 = zext<?>(v18378)
   t51 = zext<?>(v18389)
   t52 = concat(0x0, ((v18406 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v18414)
   t54 = (v18423 << 0x1e)
   t55 = (v18335 | v18425)
   t56 = concat(0x0, extract<7:0>(v17956))
   t57 = concat(extract<63:8>(v18415), ((v18492 == 1) ? 0x1 : 0x0))
   t58 = concat(0x0, (((v18406 == 1) ? 0x1 : 0x0) & ((v18492 == 1) ? 0x1 : 0x0)))
   t59 = concat(0x0, ((((v18406 == 1) ? 0x1 : 0x0) & ((v18492 == 1) ? 0x1 : 0x0)) + extract<7:0>(v17956)))
   t60 = (v18432 & v18031)
   t61 = zext<?>(v18527)
   t62 = (v18528 << 0x3c)
   t63 = (v18519 | v18530)
   t64 = (v18620 - v18537)
   t65 = (v18926 ^ v18911)
   t66 = (v18930 * v18911)
   t67 = (v18960 >> 0x28)
   t68 = (v18982 >> 0x3c)
   t69 = (v18968 >> (zext<64>(extract<7:0>(v18984)) & 0x3f))
   t70 = (v19000 ^ v18998)
   t71 = (v19002 * v18998)
   t72 = (v19013 >> 0x28)
   t73 = (v19031 >> 0x3c)
   t74 = (v19017 >> (zext<64>(extract<7:0>(v19033)) & 0x3f))
   t75 = (v18991 ^ v18937)
   t76 = (v19063 * v18911)
   t77 = (v19040 ^ v19009)
   t78 = (v19074 * v18998)
   t79 = (v19070 ^ v19085)
   t80 = concat(0x0, ((v19191 == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v19212)
   t82 = (v19230 ^ v19226)
   t83 = (v19232 * v19226)
   t84 = (v19243 >> 0x3c)
   t85 = (v19252 >> 0x28)
   t86 = zext<?>(v19265)
   t87 = (v19258 >> (zext<64>(extract<7:0>(v19245)) & 0x3f))
   t88 = (v19268 ^ v19239)
   t89 = (v19281 * v19226)
   t90 = (v19288 ^ v19174)
   t91 = concat(0x0, ((v19325 == 1) ? 0x1 : 0x0))
   t92 = (v19348 ^ v19346)
   t93 = (v19350 * v19346)
   t94 = (v19361 >> 0x3c)
   t95 = (v19370 >> 0x28)
   t96 = zext<?>(v19381)
   t97 = (v19374 >> (zext<64>(extract<7:0>(v19363)) & 0x3f))
   t98 = (v19384 ^ v19357)
   t99 = (v19391 * v19346)
  t100 = zext<?>(v19402)
  t101 = zext<?>(v19405)
  t102 = (v19398 ^ v19174)
  t103 = concat(0x0, ((v19428 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v19445)
  t105 = (v19455 * v19446)
  t106 = (v19463 - v19457)
  t107 = (v19457 + v19473)
  t108 = (v19578 * v19446)
  t109 = (v19614 + v19624)
  t110 = (v19606 - v19624)
  t111 = (v19661 | v19657)
  t112 = (v19659 + v19657)
  t113 = (v19670 - v19663)
  t114 = (v19678 & v19705)
  t115 = concat(0x0, ((v19723 == 1) ? 0x1 : 0x0))
  t116 = (v19680 & v19705)
  t117 = zext<?>(v19746)
  t118 = (v19747 << 0x26)
  t119 = (v19755 | v19731)
  t120 = (v19500 - v19762)
  t121 = (v19777 + v19762)
  t122 = (v19848 * v19446)
  t123 = (v19886 + v19894)
  t124 = (v19876 - v19894)
  t125 = (v20062 * v19446)
  t126 = (v20154 - v20150)
  t127 = (v20150 + v20101)
  t128 = (v20288 * v19446)
  t129 = (v20183 + v20296)
  t130 = (v19461 - v20296)
  t131 = (v20544 ^ v20540)
  t132 = (v20546 * v20540)
  t133 = (v20557 >> 0x3c)
  t134 = concat(extract<63:8>(v20070), 0x28)
  t135 = zext<?>(v20570)
  t136 = (v20566 >> 0x28)
  t137 = zext<?>(v20580)
  t138 = (v20573 >> (zext<64>(extract<7:0>(v20559)) & 0x3f))
  t139 = (v20583 ^ v20553)
  t140 = (v20590 * v20540)
  t141 = (v20603 ^ v20601)
  t142 = (v20605 * v20601)
  t143 = (v20616 >> 0x3c)
  t144 = zext<?>(v20627)
  t145 = (v20625 >> 0x28)
  t146 = zext<?>(v20637)
  t147 = (v20630 >> (zext<64>(extract<7:0>(v20618)) & 0x3f))
  t148 = (v20640 ^ v20612)
  t149 = (v20647 * v20601)
  t150 = (v20597 ^ v20654)
  t151 = concat(0x0, ((v20705 == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v20709)
  t153 = (v20725 ^ v20723)
  t154 = (v20727 * v20723)
  t155 = zext<?>(v20740)
  t156 = (v20738 >> 0x28)
  t157 = (v20750 >> 0x3c)
  t158 = (v20743 >> (zext<64>(extract<7:0>(v20752)) & 0x3f))
  t159 = (v20759 ^ v20734)
  t160 = (v20766 * v20723)
  t161 = (v20773 ^ v20654)
  t162 = concat(0x0, ((v20799 == 1) ? 0x1 : 0x0))
  t163 = (v20818 ^ v20816)
  t164 = (v20824 * v20816)
  t165 = zext<?>(v20837)
  t166 = (v20835 >> 0x28)
  t167 = (v20847 >> 0x3c)
  t168 = (v20840 >> (zext<64>(extract<7:0>(v20849)) & 0x3f))
  t169 = (v20856 ^ v20831)
  t170 = (v20863 * v20816)
  t171 = concat(extract<63:8>(v20874), (((v20705 == 1) ? 0x1 : 0x0) & ((v20799 == 1) ? 0x1 : 0x0)))
  t172 = concat(extract<63:8>(v20874), ((((v20705 == 1) ? 0x1 : 0x0) & ((v20799 == 1) ? 0x1 : 0x0)) & 0x1))
  t173 = (v20870 ^ v20654)
  t174 = concat(0x0, ((v20912 == 1) ? 0x1 : 0x0))
  t175 = (v20929 ^ v20923)
  t176 = (v20931 * v20923)
  t177 = zext<?>(v20955)
  t178 = (v20953 >> 0x28)
  t179 = (v20965 >> 0x3c)
  t180 = (v20958 >> (zext<64>(extract<7:0>(v20967)) & 0x3f))
  t181 = (v20983 ^ v20981)
  t182 = (v20985 * v20981)
  t183 = zext<?>(v20998)
  t184 = (v20996 >> 0x28)
  t185 = (v21008 >> 0x3c)
  t186 = (v21001 >> (zext<64>(extract<7:0>(v21010)) & 0x3f))
  t187 = zext<?>(v21128)
  t188 = (v20974 ^ v20938)
  t189 = (v21155 * v20923)
  t190 = (v21162 ^ v20654)
  t191 = (v21206 + v21198)
  t192 = (v21017 ^ v20992)
  t193 = (v21216 * v21223)
  t194 = (v21225 ^ v19174)
  t195 = zext<?>(v21236)
  t196 = (v21208 * v21237)
  t197 = (v21267 - v21255)
  t198 = (v21283 + v21275)
  t199 = (v21295 + v21297)
  t200 = zext<?>(v21309)
  t201 = (v21285 * v21310)
  t202 = (v21332 + v21328)
  t203 = (v21348 - v21340)
  t204 = (v21299 + v21328)
  t205 = (v21384 + v21392)
  t206 = (v21695 - v21255)
  t207 = (v21703 - v21328)
  t208 = (v21711 - v21392)
  t209 = (v21727 + v21719)
  t210 = (v21953 | v21237)
  t211 = (v21937 - v21891)
  t212 = (v21962 * v21955)
  t213 = -(v21945)
  t214 = (v21945 + v21970)
  t215 = (v21974 - v21970)
  t216 = (v21970 + v21891)
  t217 = (v22006 - v21998)
  t218 = (v21982 + v22018)
  t219 = (v22008 - v22018)
  t220 = concat(0x4da5caade741a5, ((v19428 == 0) ? 0x1 : 0x0))
  t221 = concat(0x4da5caade741a5, (((v19428 == 0) ? 0x1 : 0x0) | ((v19325 == 0) ? 0x1 : 0x0)))
  t222 = concat(extract<63:8>(v22018), ((v19191 == 0) ? 0x1 : 0x0))
  t223 = concat(0x4da5caade741a5, ((((v19428 == 0) ? 0x1 : 0x0) | ((v19325 == 0) ? 0x1 : 0x0)) | ((v19191 == 0) ? 0x1 : 0x0)))
  t224 = concat(extract<63:8>(v22018), ((v20705 == 0) ? 0x1 : 0x0))
  t225 = concat(extract<63:8>(v22018), (((v20705 == 0) ? 0x1 : 0x0) | ((v20912 == 0) ? 0x1 : 0x0)))
  t226 = concat(0x39c7412e7dd5c2, ((v20799 == 0) ? 0x1 : 0x0))
  t227 = concat(0x39c7412e7dd5c2, (((v20799 == 0) ? 0x1 : 0x0) | (((v20705 == 0) ? 0x1 : 0x0) | ((v20912 == 0) ? 0x1 : 0x0))))
  t228 = zext<?>(v22242)
  t229 = zext<?>(v22246)
  t230 = zext<?>(v22249)
  t231 = zext<?>(v22257)
  t232 = (v22258 * v22085)
  t233 = extract<127:64>((zext<?>(v22258) * 0x24ded55d771e7408))
  t234 = (v22269 + v20231)
  t235 = ((v22274 + v20250) + zext<?>(v22283))
  t236 = (v22319 + v3850)
  t237 = (v22340 + v4223)
  t238 = (v22348 * v21955)
  t239 = (v22321 + v22356)
  t240 = (v22368 - v22356)
  t241 = (v22378 - v22356)
  t242 = (v22360 + v22388)
  t243 = (v22380 - v22388)
  t244 = (v22479 - v22471)
  t245 = (v22481 * v21955)
  t246 = (v22495 - v22471)
  t247 = (v22471 + v22489)
  t248 = (v22497 - v22489)
  t249 = (v22489 + v22467)
  t250 = (v22459 - v22521)
  t251 = (v22505 + v22537)
  t252 = (v22529 - v22537)
  t253 = (v22591 - v22593)
  t254 = (v22595 - v21899)
  t255 = (v22611 + v22603)
  t256 = concat(extract<63:8>(v22613), ((v20799 == 0) ? 0x1 : 0x0))
  t257 = concat(extract<63:8>(v22613), (((v20799 == 0) ? 0x1 : 0x0) | ((v20912 == 0) ? 0x1 : 0x0)))
  t258 = concat(extract<63:8>(v22603), 0x0)
  t259 = concat(extract<63:8>(v22603), ((v20705 == 0) ? 0x1 : 0x0))
  t260 = concat(extract<63:8>(v22603), (((v20705 == 0) ? 0x1 : 0x0) | (((v20799 == 0) ? 0x1 : 0x0) | ((v20912 == 0) ? 0x1 : 0x0))))
  t261 = zext<?>(v22649)
  t262 = zext<?>(v22652)
  t263 = (v22653 | v22662)
  t264 = (v22621 * v22669)
  t265 = (v22676 + v21927)
  t266 = (v22493 - v22593)
  t267 = (v22699 - v19126)
  t268 = (v22717 + v22715)
  t269 = (v22719 * v22669)
  t270 = (v22733 + v22727)
  t271 = (v22196 - v22764)
  t272 = (v22828 * v22764)
  t273 = (v22858 * v21955)
  t274 = (v22842 + v22874)
  t275 = -(v22874)
  t276 = (v22894 + v22878)
  t277 = extract<63:56>(v2059)
  t278 = extract<55:48>(v2059)
  t279 = extract<47:40>(v2059)
  t280 = extract<39:32>(v2059)
  t281 = extract<31:24>(v2059)
  t282 = extract<23:16>(v2059)
  t283 = extract<15:8>(v2059)
  t284 = extract<63:56>(v2050)
  t285 = extract<55:48>(v2050)
  t286 = extract<47:40>(v2050)
  t287 = extract<39:32>(v2050)
  t288 = extract<31:24>(v2050)
  t289 = extract<23:16>(v2050)
  t290 = extract<15:8>(v2050)
  t291 = extract<63:56>(v2056)
  t292 = extract<55:48>(v2056)
  t293 = extract<47:40>(v2056)
  t294 = extract<39:32>(v2056)
  t295 = extract<31:24>(v2056)
  t296 = extract<23:16>(v2056)
  t297 = extract<15:8>(v2056)
  t298 = extract<63:56>(v2048)
  t299 = extract<55:48>(v2048)
  t300 = extract<47:40>(v2048)
  t301 = extract<39:32>(v2048)
  t302 = extract<31:24>(v2048)
  t303 = extract<23:16>(v2048)
  t304 = extract<15:8>(v2048)
  t305 = extract<63:56>(v2049)
  t306 = extract<55:48>(v2049)
  t307 = extract<47:40>(v2049)
  t308 = extract<39:32>(v2049)
  t309 = extract<31:24>(v2049)
  t310 = extract<23:16>(v2049)
  t311 = extract<15:8>(v2049)
  t312 = extract<63:56>(v2055)
  t313 = extract<55:48>(v2055)
  t314 = extract<47:40>(v2055)
  t315 = extract<39:32>(v2055)
  t316 = extract<31:24>(v2055)
  t317 = extract<23:16>(v2055)
  t318 = extract<15:8>(v2055)
  t319 = extract<63:56>(v2054)
  t320 = extract<55:48>(v2054)
  t321 = extract<47:40>(v2054)
  t322 = extract<39:32>(v2054)
  t323 = extract<31:24>(v2054)
  t324 = extract<23:16>(v2054)
  t325 = extract<15:8>(v2054)
  t326 = extract<63:56>(v2051)
  t327 = extract<55:48>(v2051)
  t328 = extract<47:40>(v2051)
  t329 = extract<39:32>(v2051)
  t330 = extract<31:24>(v2051)
  t331 = extract<23:16>(v2051)
  t332 = extract<15:8>(v2051)
  t333 = extract<63:56>(v2247)
  t334 = extract<55:48>(v2247)
  t335 = extract<47:40>(v2247)
  t336 = extract<39:32>(v2247)
  t337 = extract<31:24>(v2247)
  t338 = extract<23:16>(v2247)
  t339 = extract<15:8>(v2247)
  t340 = extract<63:56>(v2058)
  t341 = extract<55:48>(v2058)
  t342 = extract<47:40>(v2058)
  t343 = extract<39:32>(v2058)
  t344 = extract<31:24>(v2058)
  t345 = extract<23:16>(v2058)
  t346 = extract<15:8>(v2058)
  t347 = extract<63:56>(v2053)
  t348 = extract<55:48>(v2053)
  t349 = extract<47:40>(v2053)
  t350 = extract<39:32>(v2053)
  t351 = extract<31:24>(v2053)
  t352 = extract<23:16>(v2053)
  t353 = extract<15:8>(v2053)
  t354 = extract<63:56>(v2057)
  t355 = extract<55:48>(v2057)
  t356 = extract<47:40>(v2057)
  t357 = extract<39:32>(v2057)
  t358 = extract<31:24>(v2057)
  t359 = extract<23:16>(v2057)
  t360 = extract<15:8>(v2057)
  t361 = extract<63:56>(v2792)
  t362 = extract<55:48>(v2792)
  t363 = extract<47:40>(v2792)
  t364 = extract<39:32>(v2792)
  t365 = extract<31:24>(v2792)
  t366 = extract<23:16>(v2792)
  t367 = extract<15:8>(v2792)
  t368 = extract<31:0>(v2863)
  t369 = (v2854 - v2837)
  t370 = (v2877 + zext<?>(v2905))
  t371 = extract<63:56>(v3798)
  t372 = extract<55:48>(v3798)
  t373 = extract<47:40>(v3798)
  t374 = extract<39:32>(v3798)
  t375 = extract<31:24>(v3798)
  t376 = extract<23:16>(v3798)
  t377 = extract<15:8>(v3798)
  t378 = extract<63:56>(v3811)
  t379 = extract<55:48>(v3811)
  t380 = extract<47:40>(v3811)
  t381 = extract<39:32>(v3811)
  t382 = extract<31:24>(v3811)
  t383 = extract<23:16>(v3811)
  t384 = extract<15:8>(v3811)
  t385 = extract<63:56>(v3852)
  t386 = extract<55:48>(v3852)
  t387 = extract<47:40>(v3852)
  t388 = extract<39:32>(v3852)
  t389 = extract<31:24>(v3852)
  t390 = extract<23:16>(v3852)
  t391 = extract<15:8>(v3852)
  t392 = extract<63:56>(v3865)
  t393 = extract<55:48>(v3865)
  t394 = extract<47:40>(v3865)
  t395 = extract<39:32>(v3865)
  t396 = extract<31:24>(v3865)
  t397 = extract<23:16>(v3865)
  t398 = extract<15:8>(v3865)
  t399 = extract<63:56>(v3880)
  t400 = extract<55:48>(v3880)
  t401 = extract<47:40>(v3880)
  t402 = extract<39:32>(v3880)
  t403 = extract<31:24>(v3880)
  t404 = extract<23:16>(v3880)
  t405 = extract<15:8>(v3880)
  t406 = extract<63:56>(v3893)
  t407 = extract<55:48>(v3893)
  t408 = extract<47:40>(v3893)
  t409 = extract<39:32>(v3893)
  t410 = extract<31:24>(v3893)
  t411 = extract<23:16>(v3893)
  t412 = extract<15:8>(v3893)
  t413 = extract<63:56>(v3850)
  t414 = extract<55:48>(v3850)
  t415 = extract<47:40>(v3850)
  t416 = extract<39:32>(v3850)
  t417 = extract<31:24>(v3850)
  t418 = extract<23:16>(v3850)
  t419 = extract<15:8>(v3850)
  t420 = extract<63:56>(v4223)
  t421 = extract<55:48>(v4223)
  t422 = extract<47:40>(v4223)
  t423 = extract<39:32>(v4223)
  t424 = extract<31:24>(v4223)
  t425 = extract<23:16>(v4223)
  t426 = extract<15:8>(v4223)
  t427 = extract<63:56>(v4242)
  t428 = extract<55:48>(v4242)
  t429 = extract<47:40>(v4242)
  t430 = extract<39:32>(v4242)
  t431 = extract<31:24>(v4242)
  t432 = extract<23:16>(v4242)
  t433 = extract<15:8>(v4242)
  t434 = extract<31:0>(v17776)
  t435 = (v17780 & 0x3fffffff)
  t436 = extract<31:24>(v17783)
  t437 = extract<23:16>(v17783)
  t438 = extract<15:8>(v17783)
  t439 = (v17798 & 0x3fffffff)
  t440 = (v17809 + 0x18)
  t441 = (v17812 & 0x3fffffff)
  t442 = extract<31:0>(v17849)
  t443 = (v17856 & 0x3fffffff)
  t444 = extract<31:24>(v17859)
  t445 = extract<23:16>(v17859)
  t446 = extract<15:8>(v17859)
  t447 = -(v17801)
  t448 = extract<31:0>((v17891 + v17849))
  t449 = (v17893 & 0x3fffffff)
  t450 = (v17821 - v17801)
  t451 = (v17893 + zext<?>(v17908))
  t452 = (v17914 & 0x3fffffff)
  t453 = (v17939 - v17898)
  t454 = -(v17898)
  t455 = ((((((~(v17885) & ~(v17889)) == 1) ? 0x1 : 0x0) & ((v17994 == 1) ? 0x1 : 0x0)) | (((~(v17981) & ~(v17985)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v17956) + zext<?>(v17965)))
  t456 = zext<?>(v18020)
  t457 = (v18307 & 0x3fffffff)
  t458 = (v18320 + 0x18)
  t459 = (v18323 & 0x3fffffff)
  t460 = (v18378 & 0x3fffffff)
  t461 = (v18334 - 0x18)
  t462 = (v18378 + extract<31:0>(v18412))
  t463 = (v18414 & 0x3fffffff)
  t464 = ((((v18406 == 1) ? 0x1 : 0x0) & ((v18492 == 1) ? 0x1 : 0x0)) + extract<7:0>(v17956))
  t465 = zext<?>(v18526)
  t466 = extract<63:56>(v18630)
  t467 = extract<55:48>(v18630)
  t468 = extract<47:40>(v18630)
  t469 = extract<39:32>(v18630)
  t470 = extract<31:24>(v18630)
  t471 = extract<23:16>(v18630)
  t472 = extract<15:8>(v18630)
  t473 = extract<63:56>(v18332)
  t474 = extract<55:48>(v18332)
  t475 = extract<47:40>(v18332)
  t476 = extract<39:32>(v18332)
  t477 = extract<31:24>(v18332)
  t478 = extract<23:16>(v18332)
  t479 = extract<15:8>(v18332)
  t480 = (v19167 - v19176)
  t481 = extract<31:0>(v19210)
  t482 = extract<31:0>(v19245)
  t483 = extract<63:56>(v19174)
  t484 = extract<55:48>(v19174)
  t485 = extract<47:40>(v19174)
  t486 = extract<39:32>(v19174)
  t487 = extract<31:24>(v19174)
  t488 = extract<23:16>(v19174)
  t489 = extract<15:8>(v19174)
  t490 = (v19292 - v19310)
  t491 = extract<31:0>(v19363)
  t492 = extract<31:0>(v19329)
  t493 = (v19402 & v19212)
  t494 = (v19413 - v19420)
  t495 = ((v19428 == 1) ? 0x1 : 0x0)
  t496 = extract<31:0>(v19432)
  t497 = ((v19428 == 0) ? 0x1 : 0x0)
  t498 = (v19405 & extract<31:0>(v19432))
  t499 = extract<63:56>(v19628)
  t500 = extract<55:48>(v19628)
  t501 = extract<47:40>(v19628)
  t502 = extract<39:32>(v19628)
  t503 = extract<31:24>(v19628)
  t504 = extract<23:16>(v19628)
  t505 = extract<15:8>(v19628)
  t506 = extract<63:56>(v19690)
  t507 = extract<55:48>(v19690)
  t508 = extract<47:40>(v19690)
  t509 = extract<39:32>(v19690)
  t510 = extract<31:24>(v19690)
  t511 = extract<23:16>(v19690)
  t512 = extract<15:8>(v19690)
  t513 = (v19707 - v19657)
  t514 = (v19707 - v19731)
  t515 = (extract<31:0>(v19729) - zext<?>(v19740))
  t516 = extract<63:56>(v19781)
  t517 = extract<55:48>(v19781)
  t518 = extract<47:40>(v19781)
  t519 = extract<39:32>(v19781)
  t520 = extract<31:24>(v19781)
  t521 = extract<23:16>(v19781)
  t522 = extract<15:8>(v19781)
  t523 = extract<63:56>(v19898)
  t524 = extract<55:48>(v19898)
  t525 = extract<47:40>(v19898)
  t526 = extract<39:32>(v19898)
  t527 = extract<31:24>(v19898)
  t528 = extract<23:16>(v19898)
  t529 = extract<15:8>(v19898)
  t530 = extract<63:56>(v20070)
  t531 = extract<55:48>(v20070)
  t532 = extract<47:40>(v20070)
  t533 = extract<39:32>(v20070)
  t534 = extract<31:24>(v20070)
  t535 = extract<23:16>(v20070)
  t536 = extract<15:8>(v20070)
  t537 = extract<63:56>(v19446)
  t538 = extract<55:48>(v19446)
  t539 = extract<47:40>(v19446)
  t540 = extract<39:32>(v19446)
  t541 = extract<31:24>(v19445)
  t542 = extract<23:16>(v19445)
  t543 = extract<15:8>(v19445)
  t544 = extract<63:56>(v20164)
  t545 = extract<55:48>(v20164)
  t546 = extract<47:40>(v20164)
  t547 = extract<39:32>(v20164)
  t548 = extract<31:24>(v20164)
  t549 = extract<23:16>(v20164)
  t550 = extract<15:8>(v20164)
  t551 = extract<63:56>(v20187)
  t552 = extract<55:48>(v20187)
  t553 = extract<47:40>(v20187)
  t554 = extract<39:32>(v20187)
  t555 = extract<31:24>(v20187)
  t556 = extract<23:16>(v20187)
  t557 = extract<15:8>(v20187)
  t558 = extract<63:56>(v20300)
  t559 = extract<55:48>(v20300)
  t560 = extract<47:40>(v20300)
  t561 = extract<39:32>(v20300)
  t562 = extract<31:24>(v20300)
  t563 = extract<23:16>(v20300)
  t564 = extract<15:8>(v20300)
  t565 = extract<63:56>(v20327)
  t566 = extract<55:48>(v20327)
  t567 = extract<47:40>(v20327)
  t568 = extract<39:32>(v20327)
  t569 = extract<31:24>(v20327)
  t570 = extract<23:16>(v20327)
  t571 = extract<15:8>(v20327)
  t572 = extract<31:0>(v20568)
  t573 = extract<31:0>(v20559)
  t574 = extract<31:0>(v20618)
  t575 = (v20683 - v20690)
  t576 = extract<31:0>(v20707)
  t577 = ((v20705 == 1) ? 0x1 : 0x0)
  t578 = (v20777 - v20784)
  t579 = (v20890 - v20897)
  t580 = extract<31:0>(v20914)
  t581 = extract<63:56>(v20938)
  t582 = extract<55:48>(v20938)
  t583 = extract<47:40>(v20938)
  t584 = extract<39:32>(v20938)
  t585 = extract<31:24>(v20938)
  t586 = extract<23:16>(v20938)
  t587 = extract<15:8>(v20938)
  t588 = ((((v20705 == 1) ? 0x1 : 0x0) & ((v20799 == 1) ? 0x1 : 0x0)) & 0x1)
  t589 = zext<?>(v21127)
  t590 = extract<63:56>(v21166)
  t591 = extract<55:48>(v21166)
  t592 = extract<47:40>(v21166)
  t593 = extract<39:32>(v21166)
  t594 = extract<31:24>(v21166)
  t595 = extract<23:16>(v21166)
  t596 = extract<15:8>(v21166)
  t597 = (v21128 & extract<31:0>(v20914))
  t598 = extract<63:56>(v21237)
  t599 = extract<55:48>(v21237)
  t600 = extract<47:40>(v21237)
  t601 = extract<39:32>(v21237)
  t602 = extract<31:24>(v21236)
  t603 = extract<23:16>(v21236)
  t604 = extract<15:8>(v21236)
  t605 = (v19445 & 0x1)
  t606 = extract<63:56>(v21310)
  t607 = extract<55:48>(v21310)
  t608 = extract<47:40>(v21310)
  t609 = extract<39:32>(v21310)
  t610 = extract<31:24>(v21309)
  t611 = extract<23:16>(v21309)
  t612 = extract<15:8>(v21309)
  t613 = extract<63:56>(v21750)
  t614 = extract<55:48>(v21750)
  t615 = extract<47:40>(v21750)
  t616 = extract<39:32>(v21750)
  t617 = extract<31:24>(v21750)
  t618 = extract<23:16>(v21750)
  t619 = extract<15:8>(v21750)
  t620 = extract<63:56>(v22042)
  t621 = extract<55:48>(v22042)
  t622 = extract<47:40>(v22042)
  t623 = extract<39:32>(v22042)
  t624 = extract<31:24>(v22042)
  t625 = extract<23:16>(v22042)
  t626 = extract<15:8>(v22042)
  t627 = extract<63:56>(v22162)
  t628 = extract<55:48>(v22162)
  t629 = extract<47:40>(v22162)
  t630 = extract<39:32>(v22162)
  t631 = extract<31:24>(v22162)
  t632 = extract<23:16>(v22162)
  t633 = extract<15:8>(v22162)
  t634 = (((v20799 == 0) ? 0x1 : 0x0) | (((v20705 == 0) ? 0x1 : 0x0) | ((v20912 == 0) ? 0x1 : 0x0)))
  t635 = zext<?>(v22241)
  t636 = ((((v19428 == 0) ? 0x1 : 0x0) | ((v19325 == 0) ? 0x1 : 0x0)) | ((v19191 == 0) ? 0x1 : 0x0))
  t637 = zext<?>(v22245)
  t638 = (v22242 & v22246)
  t639 = (v22249 | 0x1)
  t640 = extract<63:56>(v22281)
  t641 = extract<55:48>(v22281)
  t642 = extract<47:40>(v22281)
  t643 = extract<39:32>(v22281)
  t644 = extract<31:24>(v22281)
  t645 = extract<23:16>(v22281)
  t646 = extract<15:8>(v22281)
  t647 = extract<63:56>(v22300)
  t648 = extract<55:48>(v22300)
  t649 = extract<47:40>(v22300)
  t650 = extract<39:32>(v22300)
  t651 = extract<31:24>(v22300)
  t652 = extract<23:16>(v22300)
  t653 = extract<15:8>(v22300)
  t654 = extract<63:56>(v22412)
  t655 = extract<55:48>(v22412)
  t656 = extract<47:40>(v22412)
  t657 = extract<39:32>(v22412)
  t658 = extract<31:24>(v22412)
  t659 = extract<23:16>(v22412)
  t660 = extract<15:8>(v22412)
  t661 = extract<63:56>(v22572)
  t662 = extract<55:48>(v22572)
  t663 = extract<47:40>(v22572)
  t664 = extract<39:32>(v22572)
  t665 = extract<31:24>(v22572)
  t666 = extract<23:16>(v22572)
  t667 = extract<15:8>(v22572)
  t668 = (((v20705 == 0) ? 0x1 : 0x0) | (((v20799 == 0) ? 0x1 : 0x0) | ((v20912 == 0) ? 0x1 : 0x0)))
  t669 = zext<?>(v22648)
  t670 = (v22649 & v22246)
  t671 = extract<63:56>(v22680)
  t672 = extract<55:48>(v22680)
  t673 = extract<47:40>(v22680)
  t674 = extract<39:32>(v22680)
  t675 = extract<31:24>(v22680)
  t676 = extract<23:16>(v22680)
  t677 = extract<15:8>(v22680)
  t678 = extract<63:56>(v22741)
  t679 = extract<55:48>(v22741)
  t680 = extract<47:40>(v22741)
  t681 = extract<39:32>(v22741)
  t682 = extract<31:24>(v22741)
  t683 = extract<23:16>(v22741)
  t684 = extract<15:8>(v22741)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d39b3a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d8fa54: mov rbp, rsp
    rbp = v2770;

    // 0x180d8fa57: sub rsp, 0x430
    rsp = 0x7fff001fea00;

    // 0x180d8fa5e: mov r8, qword ptr [r12 + 0xb8]
    r8 = v2054;

    // 0x180d8fa6d: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x180d8fa7f: mov rax, r8
    rax = v2792;

    // 0x180d8fa82: and rax, rdx
    rax = t1;

    // 0x180d8fa97: lea rsi, [rcx + r8]
    rsi = v2792;

    // 0x180d8fa9b: and rsi, rdx
    rsi = t2;

    // 0x180d8fa9e: lea rdi, [rcx + r8]
    rdi = v2792;

    // 0x180d8faa2: add rdi, 0x1c
    rdi = t3;

    // 0x180d8faa6: and rdi, rdx
    rdi = t4;

    // 0x180d8faa9: mov rdx, r8
    rdx = v2792;

    // 0x180d8faac: shr rdx, 0x26
    rdx = t5;

    // 0x180d8fab4: add ecx, edx
    rcx = t6;

    // 0x180d8fac1: adc edx, ecx
    rdx = t7;

    // 0x180d8fac3: shl rdx, 0x26
    rdx = t8;

    // 0x180d8fac7: or rdx, rdi
    rdx = t9;

    // 0x180d8faca: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x180d8fb1e: mov r8, rdi
    r8 = v2973;

    // 0x180d8fb21: mov r9, rdi
    r9 = v2973;

    // 0x180d8fb24: xor r8, rsi
    r8 = v2994;

    // 0x180d8fb2b: mov rax, r8
    rax = v3007;

    // 0x180d8fb32: mov rdi, r8
    rdi = v3007;

    // 0x180d8fb51: mov r8, r9
    r8 = v2998;

    // 0x180d8fb54: mov r10, r9
    r10 = v2998;

    // 0x180d8fb57: xor r8, rsi
    r8 = v3051;

    // 0x180d8fb5e: mov rax, r8
    rax = v3064;

    // 0x180d8fb65: mov r9, r8
    r9 = v3064;

    // 0x180d8fb70: shr r9, cl
    r9 = v3081;

    // 0x180d8fb7a: mov r13, r9
    r13 = v3104;

    // 0x180d8fb87: mov r9, r10
    r9 = v3055;

    // 0x180d8fb91: xor r9, rsi
    r9 = v3110;

    // 0x180d8fb98: mov rax, r9
    rax = v3132;

    // 0x180d8fb9f: mov r8, r9
    r8 = v3132;

    // 0x180d8fbbd: xor r10, r9
    r10 = v3174;

    // 0x180d8fbc4: mov rax, r10
    rax = v3183;

    // 0x180d8fbcb: mov r11, r10
    r11 = v3183;

    // 0x180d8fbeb: sub rsi, rdx
    rsi = t10;

    // 0x180d8fbee: imul rsi, r15
    rsi = v3233;

    // 0x180d8fc22: mov r9, rcx
    r9 = v3314;

    // 0x180d8fc7e: mov r8, rax
    r8 = v3410;

    // 0x180d8fc81: mov r13, rax
    r13 = v3410;

    // 0x180d8fc8b: mov rax, r8
    rax = v3425;

    // 0x180d8fc92: mov r9, r8
    r9 = v3425;

    // 0x180d8fc9d: shr r9, cl
    r9 = v3442;

    // 0x180d8fca3: mov r11, r9
    r11 = v3458;

    // 0x180d8fcb0: mov r10, r13
    r10 = v3416;

    // 0x180d8fcba: mov rax, r10
    rax = v3478;

    // 0x180d8fcc1: mov r8, r10
    r8 = v3478;

    // 0x180d8fce7: mov r9, r13
    r9 = v3416;

    // 0x180d8fcf8: mov rax, r9
    rax = v3555;

    // 0x180d8fcff: mov r10, r9
    r10 = v3555;

    // 0x180d8fd4f: mov r9, r13
    r9 = v3416;

    // 0x180d8fd59: mov rax, r9
    rax = v3666;

    // 0x180d8fd60: mov r10, r9
    r10 = v3666;

    // 0x180d8fdab: add rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180d8fdb7: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180d8fdc2: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180d8fdcb: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180d8fdef: mov r9, qword ptr [r12 + 0x78]
    r9 = v2048;

    // 0x180d8fdf4: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180d8fe03: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180d8fe12: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x180d8fe1a: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180d8fe29: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180d8fe6d: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x180d8fe82: mov rax, r9
    rax = v3850;

    // 0x180d8fe85: shr rax, cl
    rax = t11;

    // 0x180d8fe94: sub rax, r9
    rax = t12;

    // 0x180d8feb0: sub rdx, rax
    rdx = v4020;

    // 0x180d8febd: imul rdx, rcx
    rdx = v4022;

    // 0x180d8fec1: add rdx, rax
    rdx = v4043;

    // 0x180d8fec4: mov rsi, rdx
    rsi = v4047;

    // 0x180d8fedb: mov r11, rbx
    r11 = v2934;

    // 0x180d8ff09: add rcx, rdx
    rcx = v4109;

    // 0x180d8ff1c: mov rbx, rdx
    rbx = v4146;

    // 0x180d8ff2c: mov r10, rcx
    r10 = v4158;

    // 0x180d8ff4a: mov rdx, rsi
    rdx = v4055;

    // 0x180d8ff57: sub rdx, r9
    rdx = t13;

    // 0x180d8ff61: add rdi, rdx
    rdi = t14;

    // 0x180d8ff6b: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x180d8ff70: imul rbx, r15
    rbx = v4154;

    // 0x180d8ff7f: add rdx, qword ptr [rbp - 0x98]
    rdx = v4278;

    // 0x180d9005c: mov r13, rax
    r13 = v4179;

    // 0x180d9012f: mov r9, rsi
    r9 = v4952;

    // 0x180d90132: xor r9, r8
    r9 = v4959;

    // 0x180d90139: mov rax, r9
    rax = v4970;

    // 0x180d90140: mov rdi, r9
    rdi = v4970;

    // 0x180d9015c: mov rbx, rsi
    rbx = v4952;

    // 0x180d9015f: xor rbx, r11
    rbx = v5005;

    // 0x180d90166: mov rax, rbx
    rax = v5016;

    // 0x180d9016d: mov r10, rbx
    r10 = v5016;

    // 0x180d90196: mov rbx, rsi
    rbx = v4952;

    // 0x180d90199: xor rbx, r11
    rbx = v5078;

    // 0x180d901a0: mov rax, rbx
    rax = v5089;

    // 0x180d901a7: mov r8, rbx
    r8 = v5089;

    // 0x180d901d6: xor rsi, r10
    rsi = v5149;

    // 0x180d901dd: mov rax, rsi
    rax = v5158;

    // 0x180d901e4: mov r11, rsi
    r11 = v5158;

    // 0x180d9021f: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3919;

    // 0x180d9028a: mov rax, qword ptr [rbp - 0x130]
    rax = v2934;

    // 0x180d90297: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4480;

    // 0x180d902cb: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4335;

    // 0x180d9031a: mov r15, rdx
    r15 = v5642;

    // 0x180d90324: mov rax, r13
    rax = v4625;

    // 0x180d90327: mov r10, r13
    r10 = v4625;

    // 0x180d90332: mov rcx, r14
    rcx = v5248;

    // 0x180d90335: mov r8, r14
    r8 = v5248;

    // 0x180d90355: mov rax, rsi
    rax = v5525;

    // 0x180d90451: mov rdi, rax
    rdi = v6130;

    // 0x180d90454: xor rdi, r8
    rdi = v6137;

    // 0x180d9045b: mov rdx, rdi
    rdx = v6148;

    // 0x180d90462: mov r13, rdi
    r13 = v6148;

    // 0x180d9047d: mov rdx, rax
    rdx = v6130;

    // 0x180d90480: xor rdx, rdi
    rdx = v6188;

    // 0x180d90487: mov rsi, rdx
    rsi = v6199;

    // 0x180d9048e: mov r10, rdx
    r10 = v6199;

    // 0x180d904b4: mov rdi, rax
    rdi = v6130;

    // 0x180d904b7: xor rdi, r9
    rdi = v6254;

    // 0x180d904be: mov rdx, rdi
    rdx = v6265;

    // 0x180d904c5: mov r8, rdi
    r8 = v6265;

    // 0x180d90501: xor rax, rdi
    rax = v6334;

    // 0x180d90508: mov rdx, rax
    rdx = v6343;

    // 0x180d9050f: mov r8, rax
    r8 = v6343;

    // 0x180d90548: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3919;

    // 0x180d9055a: mov rsi, rcx
    rsi = v6448;

    // 0x180d9057f: mov rdi, rsi
    rdi = v6468;

    // 0x180d90599: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5417;

    // 0x180d905de: mov rdi, rbx
    rdi = v6654;

    // 0x180d905e1: xor rdi, rsi
    rdi = v6661;

    // 0x180d905e8: mov rax, rdi
    rax = v6672;

    // 0x180d905ef: mov r8, rdi
    r8 = v6672;

    // 0x180d9060e: mov rdi, rbx
    rdi = v6654;

    // 0x180d90611: xor rdi, rsi
    rdi = v6716;

    // 0x180d90618: mov rax, rdi
    rax = v6727;

    // 0x180d9061f: mov r10, rdi
    r10 = v6727;

    // 0x180d9064e: mov r8, rbx
    r8 = v6654;

    // 0x180d90651: xor r8, rdi
    r8 = v6787;

    // 0x180d90658: mov rax, r8
    rax = v6798;

    // 0x180d9065f: mov r9, r8
    r9 = v6798;

    // 0x180d90691: xor rbx, rsi
    rbx = v6865;

    // 0x180d90698: mov rax, rbx
    rax = v6874;

    // 0x180d9069f: mov rdi, rbx
    rdi = v6874;

    // 0x180d906d4: mov r12, qword ptr [rbp - 0xb8]
    r12 = v5642;

    // 0x180d906f5: mov r13, qword ptr [rbp - 0x130]
    r13 = v2934;

    // 0x180d90717: mov rax, qword ptr [rbp - 0x188]
    rax = v4498;

    // 0x180d90722: mov rdi, rax
    rdi = v7044;

    // 0x180d90752: mov r9, qword ptr [rbp - 0xf0]
    r9 = v6069;

    // 0x180d90771: mov r15, r9
    r15 = v7109;

    // 0x180d9077d: mov r10, qword ptr [rbp - 0x120]
    r10 = v4480;

    // 0x180d90865: mov r12, qword ptr [rbp - 0x18]
    r12 = v4625;

    // 0x180d90869: mov rsi, r12
    rsi = v7562;

    // 0x180d90870: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3919;

    // 0x180d90877: mov rdx, r8
    rdx = v7573;

    // 0x180d90889: mov r15, qword ptr [rbp - 0x88]
    r15 = v4335;

    // 0x180d90890: mov rsi, r15
    rsi = v7603;

    // 0x180d908a9: mov rsi, r15
    rsi = v7603;

    // 0x180d908b7: mov r9, r12
    r9 = v7562;

    // 0x180d908be: mov rsi, r8
    rsi = v7573;

    // 0x180d908c1: mov r10, r8
    r10 = v7573;

    // 0x180d908e0: mov rdi, r10
    rdi = v7674;

    // 0x180d908e7: mov r8, r12
    r8 = v7562;

    // 0x180d908ea: mov r11, r12
    r11 = v7562;

    // 0x180d9091e: mov rsi, r15
    rsi = v7603;

    // 0x180d9092c: mov r9, r10
    r9 = v7674;

    // 0x180d9093a: mov rsi, r15
    rsi = v7603;

    // 0x180d90948: mov rdi, r11
    rdi = v7744;

    // 0x180d90a29: mov r9, rdi
    r9 = v8221;

    // 0x180d90a2c: xor r9, r8
    r9 = v8228;

    // 0x180d90a33: mov rax, r9
    rax = v8239;

    // 0x180d90a3a: mov rsi, r9
    rsi = v8239;

    // 0x180d90a59: mov r11, rdi
    r11 = v8221;

    // 0x180d90a5c: xor r11, r10
    r11 = v8281;

    // 0x180d90a63: mov rax, r11
    rax = v8292;

    // 0x180d90a6a: mov r9, r11
    r9 = v8292;

    // 0x180d90a90: mov r10, rdi
    r10 = v8221;

    // 0x180d90a93: xor r10, r8
    r10 = v8347;

    // 0x180d90a9a: mov rax, r10
    rax = v8358;

    // 0x180d90aa1: mov r11, r10
    r11 = v8358;

    // 0x180d90add: xor rdi, r9
    rdi = v8427;

    // 0x180d90ae4: mov rax, rdi
    rax = v8436;

    // 0x180d90aeb: mov r10, rdi
    r10 = v8436;

    // 0x180d90af6: shr r10, cl
    r10 = v8453;

    // 0x180d90b1d: mov rdx, qword ptr [rbp - 0x198]
    rdx = v6448;

    // 0x180d90b2e: mov r9, rdx
    r9 = v8534;

    // 0x180d90b39: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3919;

    // 0x180d90b40: mov rdi, r11
    rdi = v8575;

    // 0x180d90b47: mov r14, qword ptr [rbp - 0x18]
    r14 = v4625;

    // 0x180d90b4b: mov r13, r14
    r13 = v8586;

    // 0x180d90b90: mov rax, qword ptr [rbp - 0x20]
    rax = v5417;

    // 0x180d90b94: mov r8, qword ptr [rbp - 0x90]
    r8 = v7779;

    // 0x180d90bc7: mov rax, r15
    rax = v7603;

    // 0x180d90be1: mov r9, r11
    r9 = v8575;

    // 0x180d90be4: mov rcx, r11
    rcx = v8575;

    // 0x180d90beb: mov rdi, r15
    rdi = v7603;

    // 0x180d90bf9: mov r11, r14
    r11 = v8586;

    // 0x180d90c1d: mov rax, qword ptr [rbp - 0xf8]
    rax = v3906;

    // 0x180d90c27: mov rcx, r9
    rcx = v8821;

    // 0x180d90c30: mov rax, r14
    rax = v8586;

    // 0x180d90c5f: mov rsi, r15
    rsi = v7603;

    // 0x180d90c62: mov rcx, r15
    rcx = v7603;

    // 0x180d90c70: mov rdi, r9
    rdi = v8821;

    // 0x180d90c73: mov r15, r9
    r15 = v8821;

    // 0x180d90c7a: mov rcx, rsi
    rcx = v9023;

    // 0x180d90c88: mov rcx, r14
    rcx = v8586;

    // 0x180d90d6b: mov r11, r10
    r11 = v9429;

    // 0x180d90d6e: xor r11, rax
    r11 = v9436;

    // 0x180d90d75: mov rsi, r11
    rsi = v9447;

    // 0x180d90d82: mov rcx, r11
    rcx = v9447;

    // 0x180d90d96: mov r9, r10
    r9 = v9429;

    // 0x180d90d99: xor r9, rax
    r9 = v9480;

    // 0x180d90da0: mov rax, r9
    rax = v9491;

    // 0x180d90da9: mov rcx, r9
    rcx = v9491;

    // 0x180d90dbd: mov r8, r10
    r8 = v9429;

    // 0x180d90dc0: xor r8, rcx
    r8 = v9522;

    // 0x180d90dc7: mov rdi, r8
    rdi = v9533;

    // 0x180d90dd0: mov rcx, r8
    rcx = v9533;

    // 0x180d90de4: xor r10, r12
    r10 = v9564;

    // 0x180d90deb: mov rdx, r10
    rdx = v9573;

    // 0x180d90df4: mov rcx, r10
    rcx = v9573;

    // 0x180d90dfe: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3906;

    // 0x180d90e0a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4625;

    // 0x180d90e0e: mov r13, qword ptr [rbp - 0x88]
    r13 = v4335;

    // 0x180d90ecc: mov rdx, qword ptr [rbp - 0x220]
    rdx = v8991;

    // 0x180d90f0e: mov rdx, rdi
    rdx = v9937;

    // 0x180d90f11: xor rdx, rax
    rdx = v9944;

    // 0x180d90f18: mov r10, rdx
    r10 = v9955;

    // 0x180d90f24: mov rcx, rdx
    rcx = v9955;

    // 0x180d90f38: mov rbx, rdi
    rbx = v9937;

    // 0x180d90f3b: xor rbx, rcx
    rbx = v9988;

    // 0x180d90f42: mov r15, rbx
    r15 = v9999;

    // 0x180d90f4a: mov rcx, rbx
    rcx = v9999;

    // 0x180d90f5e: mov r12, rdi
    r12 = v9937;

    // 0x180d90f61: xor r12, r9
    r12 = v10030;

    // 0x180d90f68: mov r14, r12
    r14 = v10041;

    // 0x180d90f70: mov rcx, r12
    rcx = v10041;

    // 0x180d90f84: xor rdi, r8
    rdi = v10072;

    // 0x180d90f8b: mov rax, rdi
    rax = v10081;

    // 0x180d90f93: mov rcx, rdi
    rcx = v10081;

    // 0x180d91010: mov r15, qword ptr [rbp - 0xb0]
    r15 = v8898;

    // 0x180d9104a: mov rax, qword ptr [rbp - 0x178]
    rax = v7797;

    // 0x180d91055: mov rsi, rax
    rsi = v10312;

    // 0x180d91086: mov rsi, qword ptr [rbp - 0x170]
    rsi = v9299;

    // 0x180d910b6: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7779;

    // 0x180d91106: mov rax, qword ptr [rbp - 0x198]
    rax = v6448;

    // 0x180d91118: mov rdx, rax
    rdx = v10613;

    // 0x180d9118c: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3906;

    // 0x180d91198: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4558;

    // 0x180d911a6: mov r12, qword ptr [rbp - 0x88]
    r12 = v4335;

    // 0x180d911b0: mov rax, rsi
    rax = v10847;

    // 0x180d911b8: mov r13, rax
    r13 = v10881;

    // 0x180d911bf: mov rcx, r12
    rcx = v10877;

    // 0x180d911fa: mov r14, qword ptr [rbp - 0x128]
    r14 = v4578;

    // 0x180d91243: mov r10, r14
    r10 = v10987;

    // 0x180d9124c: mov r11, r10
    r11 = v11088;

    // 0x180d912f1: mov r9, rsi
    r9 = v11341;

    // 0x180d912f4: xor r9, rdi
    r9 = v11348;

    // 0x180d912fb: mov rax, r9
    rax = v11359;

    // 0x180d91302: mov r8, r9
    r8 = v11359;

    // 0x180d91323: mov r10, rsi
    r10 = v11341;

    // 0x180d91326: xor r10, r9
    r10 = v11405;

    // 0x180d9132d: mov rax, r10
    rax = v11416;

    // 0x180d91334: mov rdi, r10
    rdi = v11416;

    // 0x180d91362: mov r10, rsi
    r10 = v11341;

    // 0x180d91365: xor r10, r8
    r10 = v11476;

    // 0x180d9136c: mov rax, r10
    rax = v11487;

    // 0x180d91373: mov r11, r10
    r11 = v11487;

    // 0x180d913a4: xor rsi, r9
    rsi = v11554;

    // 0x180d913ab: mov rax, rsi
    rax = v11563;

    // 0x180d913b2: mov r10, rsi
    r10 = v11563;

    // 0x180d91449: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v5529;

    // 0x180d91457: mov rsi, rcx
    rsi = v11837;

    // 0x180d91476: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5569;

    // 0x180d91496: mov r8, r9
    r8 = v11931;

    // 0x180d914a0: mov r9, r13
    r9 = v10898;

    // 0x180d914a3: mov rax, r13
    rax = v10898;

    // 0x180d914aa: mov rsi, qword ptr [rbp - 0x168]
    rsi = v5743;

    // 0x180d914d4: mov r15, r13
    r15 = v10898;

    // 0x180d914e8: mov r11, qword ptr [rbp - 0x108]
    r11 = v5781;

    // 0x180d9156c: mov rsi, r11
    rsi = v12148;

    // 0x180d915c3: mov r14, r10
    r14 = v12380;

    // 0x180d915c6: xor r14, rcx
    r14 = v12387;

    // 0x180d915cd: mov rdx, r14
    rdx = v12398;

    // 0x180d915da: mov rcx, r14
    rcx = v12398;

    // 0x180d915ee: mov r11, r10
    r11 = v12380;

    // 0x180d915f1: xor r11, rcx
    r11 = v12431;

    // 0x180d915f8: mov r9, r11
    r9 = v12442;

    // 0x180d91601: mov rcx, r11
    rcx = v12442;

    // 0x180d91615: mov rdi, r10
    rdi = v12380;

    // 0x180d91618: xor rdi, rcx
    rdi = v12473;

    // 0x180d9161f: mov rsi, rdi
    rsi = v12484;

    // 0x180d9162a: mov rcx, rdi
    rcx = v12484;

    // 0x180d9163e: xor r10, r13
    r10 = v12523;

    // 0x180d91645: mov r8, r10
    r8 = v12532;

    // 0x180d91656: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4335;

    // 0x180d9165d: mov r12, r15
    r12 = v12023;

    // 0x180d9166a: mov r15, rcx
    r15 = v12572;

    // 0x180d9167b: mov rcx, r10
    rcx = v12532;

    // 0x180d9172e: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v11989;

    // 0x180d91749: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4339;

    // 0x180d917ca: mov rsi, rdi
    rsi = v13039;

    // 0x180d917cd: xor rsi, rax
    rsi = v13046;

    // 0x180d917d4: mov rdx, rsi
    rdx = v13057;

    // 0x180d917df: mov rcx, rsi
    rcx = v13057;

    // 0x180d917f3: mov r10, rdi
    r10 = v13039;

    // 0x180d917f6: xor r10, r9
    r10 = v13090;

    // 0x180d917fd: mov r11, r10
    r11 = v13101;

    // 0x180d91805: mov rcx, r10
    rcx = v13101;

    // 0x180d91819: mov r14, rdi
    r14 = v13039;

    // 0x180d9181c: xor r14, r8
    r14 = v13132;

    // 0x180d91823: mov r15, r14
    r15 = v13143;

    // 0x180d9182b: mov rcx, r14
    rcx = v13143;

    // 0x180d9183f: xor rdi, r13
    rdi = v13174;

    // 0x180d91846: mov rax, rdi
    rax = v13183;

    // 0x180d9184e: mov rcx, rdi
    rcx = v13183;

    // 0x180d918b1: mov rdi, qword ptr [rbp - 0x158]
    rdi = v12915;

    // 0x180d918cf: mov rax, qword ptr [rbp - 0xa0]
    rax = v11931;

    // 0x180d918dc: mov rsi, rax
    rsi = v13354;

    // 0x180d918fa: mov r14, rsi
    r14 = v13363;

    // 0x180d9193e: mov r9, qword ptr [rbp - 0x1f0]
    r9 = v12248;

    // 0x180d9196f: mov r9, qword ptr [rbp - 0x108]
    r9 = v12943;

    // 0x180d91a27: mov rcx, qword ptr [rbp - 0x190]
    rcx = v11259;

    // 0x180d91a5b: mov rdi, qword ptr [rbp - 0x2a0]
    rdi = v11803;

    // 0x180d91a7b: mov rax, rdi
    rax = v14004;

    // 0x180d91aa0: mov rdx, qword ptr [rbp - 0x158]
    rdx = v12915;

    // 0x180d91afa: mov rax, qword ptr [rbp - 0x238]
    rax = v3837;

    // 0x180d91b18: mov rsi, rax
    rsi = v14201;

    // 0x180d91b2f: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3906;

    // 0x180d91b36: mov rdx, r9
    rdx = v14281;

    // 0x180d91b3d: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v7607;

    // 0x180d91b4b: mov rdi, rcx
    rdi = v14298;

    // 0x180d91b76: mov rdi, r9
    rdi = v14281;

    // 0x180d91b79: mov r14, r9
    r14 = v14281;

    // 0x180d91b80: mov r9, qword ptr [rbp - 0xc8]
    r9 = v7645;

    // 0x180d91ba8: mov rbx, r9
    rbx = v14439;

    // 0x180d91bb2: mov rdi, r14
    rdi = v14369;

    // 0x180d91bb9: mov r8, qword ptr [rbp - 0x1d8]
    r8 = v7827;

    // 0x180d91be0: mov r8, r14
    r8 = v14369;

    // 0x180d91bf4: mov r14, qword ptr [rbp - 0x1e8]
    r14 = v7865;

    // 0x180d91c72: mov rcx, r14
    rcx = v14644;

    // 0x180d91cbf: mov r8, rsi
    r8 = v14872;

    // 0x180d91cc2: xor r8, rax
    r8 = v14879;

    // 0x180d91cc9: mov rdx, r8
    rdx = v14890;

    // 0x180d91cd4: mov rcx, r8
    rcx = v14890;

    // 0x180d91ce8: mov r11, rsi
    r11 = v14872;

    // 0x180d91ceb: xor r11, rcx
    r11 = v14923;

    // 0x180d91cf2: mov r9, r11
    r9 = v14934;

    // 0x180d91cfa: mov rcx, r11
    rcx = v14934;

    // 0x180d91d0e: mov r15, rsi
    r15 = v14872;

    // 0x180d91d11: xor r15, r14
    r15 = v14965;

    // 0x180d91d18: mov r12, r15
    r12 = v14976;

    // 0x180d91d23: mov rcx, r15
    rcx = v14976;

    // 0x180d91d37: xor rsi, r10
    rsi = v15015;

    // 0x180d91d3e: mov r13, rsi
    r13 = v15024;

    // 0x180d91d4e: mov rdi, qword ptr [rbp - 0x88]
    rdi = v12572;

    // 0x180d91d62: mov rcx, rsi
    rcx = v15024;

    // 0x180d91deb: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3906;

    // 0x180d91df2: mov rax, r10
    rax = v15265;

    // 0x180d91df9: mov r9, qword ptr [rbp - 0x298]
    r9 = v8783;

    // 0x180d91e24: mov rax, qword ptr [rbp - 0x20]
    rax = v5417;

    // 0x180d91e28: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v14439;

    // 0x180d91e69: mov rdx, r10
    rdx = v15265;

    // 0x180d91e70: mov rdi, qword ptr [rbp - 0x150]
    rdi = v8834;

    // 0x180d91e8e: mov r15, rdi
    r15 = v15500;

    // 0x180d91e98: mov rax, r10
    rax = v15265;

    // 0x180d91e9b: mov rsi, r10
    rsi = v15265;

    // 0x180d91ea2: mov rdx, qword ptr [rbp - 0x290]
    rdx = v9027;

    // 0x180d91ebb: mov r14, qword ptr [rbp - 0x208]
    r14 = v9058;

    // 0x180d91f10: mov r10, r14
    r10 = v15575;

    // 0x180d91f5a: mov rsi, r10
    rsi = v15700;

    // 0x180d91faf: mov r10, r9
    r10 = v15932;

    // 0x180d91fb2: xor r10, rax
    r10 = v15939;

    // 0x180d91fb9: mov r12, r10
    r12 = v15950;

    // 0x180d91fc6: mov rcx, r10
    rcx = v15950;

    // 0x180d91fda: mov rdi, r9
    rdi = v15932;

    // 0x180d91fdd: xor rdi, rax
    rdi = v15983;

    // 0x180d91fe4: mov rax, rdi
    rax = v15994;

    // 0x180d91fed: mov rcx, rdi
    rcx = v15994;

    // 0x180d92001: mov rsi, r9
    rsi = v15932;

    // 0x180d92004: xor rsi, rcx
    rsi = v16025;

    // 0x180d9200b: mov rdx, rsi
    rdx = v16036;

    // 0x180d92014: mov rcx, rsi
    rcx = v16036;

    // 0x180d92028: xor r9, r14
    r9 = v16067;

    // 0x180d9202f: mov rbx, r9
    rbx = v16076;

    // 0x180d92038: mov rcx, r9
    rcx = v16076;

    // 0x180d92050: mov r11, qword ptr [rbp - 0x88]
    r11 = v12572;

    // 0x180d9212c: mov rdx, rbx
    rdx = v16398;

    // 0x180d9212f: xor rdx, rax
    rdx = v16405;

    // 0x180d92136: mov r10, rdx
    r10 = v16416;

    // 0x180d9213f: mov rcx, rdx
    rcx = v16416;

    // 0x180d92153: mov r9, rbx
    r9 = v16398;

    // 0x180d92156: xor r9, rdi
    r9 = v16447;

    // 0x180d9215d: mov r12, r9
    r12 = v16458;

    // 0x180d92166: mov rcx, r9
    rcx = v16458;

    // 0x180d9216d: shr r12, cl
    r12 = v16466;

    // 0x180d9217a: mov r14, rbx
    r14 = v16398;

    // 0x180d9217d: xor r14, r11
    r14 = v16489;

    // 0x180d92184: mov r15, r14
    r15 = v16500;

    // 0x180d9218d: mov rcx, r14
    rcx = v16500;

    // 0x180d921a1: xor rbx, rsi
    rbx = v16531;

    // 0x180d921a8: mov rax, rbx
    rax = v16540;

    // 0x180d921b1: mov rcx, rbx
    rcx = v16540;

    // 0x180d92223: mov rax, qword ptr [rbp - 0x150]
    rax = v15500;

    // 0x180d92230: mov rdx, rax
    rdx = v16700;

    // 0x180d92247: mov r11, rdx
    r11 = v16709;

    // 0x180d92254: mov rdi, qword ptr [rbp - 0x88]
    rdi = v16138;

    // 0x180d92261: mov rax, qword ptr [rbp - 0x1d8]
    rax = v14487;

    // 0x180d9226c: mov rdx, rax
    rdx = v16769;

    // 0x180d92297: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v15800;

    // 0x180d922b4: mov r15, rdi
    r15 = v16759;

    // 0x180d922c5: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v14439;

    // 0x180d922db: mov rdi, rdx
    rdi = v16922;

    // 0x180d92315: mov rax, qword ptr [rbp - 0xf8]
    rax = v3906;

    // 0x180d92326: mov rdx, qword ptr [rbp - 0x168]
    rdx = v13873;

    // 0x180d92333: mov rdx, rax
    rdx = v17073;

    // 0x180d92381: mov rdx, qword ptr [rbp - 0x20]
    rdx = v15351;

    // 0x180d92394: mov rax, rdx
    rax = v17252;

    // 0x180d9239c: mov rsi, qword ptr [rbp - 0x158]
    rsi = v12915;

    // 0x180d92447: mov rax, qword ptr [rbp - 0x238]
    rax = v3837;

    // 0x180d9249d: mov rdi, qword ptr [rbp - 0x130]
    rdi = v2934;

    // 0x180d924a7: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4109;

    // 0x180d924d6: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v4263;

    // 0x180d924dd: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v4280;

    // 0x180d924f1: imul rdx, r13
    rdx = v17666;

    // 0x180d924f9: mov r12, qword ptr [rbp - 0x80]
    r12 = v3878;

    // 0x180d92527: imul rdi, qword ptr [rbp - 0xc0]
    rdi = t15;

    // 0x180d9252f: mov ecx, edi
    rcx = t16;

    // 0x180d92531: and ecx, r8d
    rcx = t17;

    // 0x180d92537: lea r11d, [rdx + rdi]
    r11 = t18;

    // 0x180d9253b: and r11d, r8d
    r11 = t19;

    // 0x180d9253e: lea r9d, [rdx + rdi]
    r9 = t20;

    // 0x180d92542: add r9d, 0x18
    r9 = t21;

    // 0x180d92546: and r9d, r8d
    r9 = t22;

    // 0x180d92549: mov rsi, rdx
    rsi = v17761;

    // 0x180d92555: mov rax, rdi
    rax = v17776;

    // 0x180d92558: shr rax, 0x1e
    rax = t23;

    // 0x180d9255c: mov ecx, eax
    rcx = t24;

    // 0x180d9255e: and ecx, r8d
    rcx = t25;

    // 0x180d92570: seta r8b
    r8 = t26;

    // 0x180d92574: lea r10d, [r8 + rax]
    r10 = t27;

    // 0x180d92578: lea r15d, [r10 + rsi]
    r15 = t27;

    // 0x180d9257c: and r15d, r14d
    r15 = t28;

    // 0x180d92582: adc esi, r10d
    rsi = t29;

    // 0x180d92585: mov r11d, esi
    r11 = t29;

    // 0x180d92588: shl rsi, 0x1e
    rsi = t30;

    // 0x180d9258c: or rsi, r9
    rsi = t31;

    // 0x180d9258f: and r11d, r14d
    r11 = t32;

    // 0x180d92596: mov r14, rdi
    r14 = v17776;

    // 0x180d92599: shr r14, 0x3c
    r14 = t33;

    // 0x180d925a0: adc dl, r14b
    rdx = t34;

    // 0x180d925a6: seta bl
    rbx = t35;

    // 0x180d925b0: sete r9b
    r9 = t36;

    // 0x180d925b4: and r8b, r9b
    r8 = t37;

    // 0x180d925b7: or r8b, bl
    r8 = t38;

    // 0x180d925ba: add r8b, dl
    r8 = t39;

    // 0x180d925bd: movzx edx, r8b
    rdx = t40;

    // 0x180d925c1: shl rdx, 0x3c
    rdx = t41;

    // 0x180d925cf: and rsi, r9
    rsi = t42;

    // 0x180d925d2: or rsi, rdx
    rsi = t43;

    // 0x180d925dc: mov rdx, r8
    rdx = v18047;

    // 0x180d925df: sub rdx, rsi
    rdx = t44;

    // 0x180d925e2: imul rdx, r13
    rdx = v18051;

    // 0x180d925f1: mov rsi, r12
    rsi = v17741;

    // 0x180d925f7: mov rdx, qword ptr [rbp - 0x160]
    rdx = v4158;

    // 0x180d92605: mov r11, qword ptr [rbp - 0x200]
    r11 = v3392;

    // 0x180d92610: mov rbx, rdx
    rbx = v18100;

    // 0x180d92627: sub rdx, rbx
    rdx = v18115;

    // 0x180d9263a: mov rdx, r8
    rdx = v18141;

    // 0x180d9263d: mov r12, r8
    r12 = v18141;

    // 0x180d92647: sub rdx, rbx
    rdx = v18149;

    // 0x180d9264a: lea r8, [rbx + rcx]
    r8 = v18065;

    // 0x180d9264e: mov r10, qword ptr [rbp - 0x228]
    r10 = v2967;

    // 0x180d92655: imul rsi, r10
    rsi = v18133;

    // 0x180d9265f: imul rdx, qword ptr [rbp - 0x10]
    rdx = v18188;

    // 0x180d92668: mov rdx, r15
    rdx = v18200;

    // 0x180d9268e: add r8, rdx
    r8 = v18245;

    // 0x180d92695: sub r12, r8
    r12 = v18151;

    // 0x180d92698: add r8, rcx
    r8 = v18065;

    // 0x180d926a2: imul r12, r10
    r12 = v18265;

    // 0x180d926aa: lea esi, [r15 + rdi]
    rsi = t45;

    // 0x180d926b3: and esi, edx
    rsi = t46;

    // 0x180d926b5: lea r11d, [r15 + rdi]
    r11 = t47;

    // 0x180d926b9: add r11d, 0x18
    r11 = t48;

    // 0x180d926bd: mov r10, rdi
    r10 = v17776;

    // 0x180d926c0: and r11d, edx
    r11 = t49;

    // 0x180d926c8: mov rbx, r15
    rbx = v18200;

    // 0x180d926d9: add eax, ebx
    rax = t50;

    // 0x180d926db: mov edi, eax
    rdi = t50;

    // 0x180d926dd: and edi, ecx
    rdi = t51;

    // 0x180d926e5: setb sil
    rsi = t52;

    // 0x180d926e9: add eax, esi
    rax = t53;

    // 0x180d926eb: mov r12, rax
    r12 = v18415;

    // 0x180d926ee: shl r12, 0x1e
    r12 = t54;

    // 0x180d926f2: or r11, r12
    r11 = t55;

    // 0x180d926f9: add r15b, r14b
    r15 = t56;

    // 0x180d92714: sete al
    rax = t57;

    // 0x180d92717: and sil, al
    rsi = t58;

    // 0x180d9271a: add sil, r15b
    rsi = t59;

    // 0x180d9271d: add sil, dl
    rsi = t59;

    // 0x180d92720: and r11, r9
    r11 = t60;

    // 0x180d92723: movzx eax, sil
    rax = t61;

    // 0x180d92727: shl rax, 0x3c
    rax = t62;

    // 0x180d9272b: or r11, rax
    r11 = t63;

    // 0x180d9273d: mov rdx, rax
    rdx = v18546;

    // 0x180d92746: mov rax, qword ptr [rbp - 0x168]
    rax = v13873;

    // 0x180d92752: mov r14, rsi
    r14 = v18554;

    // 0x180d9275b: mov r9, rdx
    r9 = v18550;

    // 0x180d92777: sub rsi, r11
    rsi = t64;

    // 0x180d9277a: imul rsi, qword ptr [rbp - 0x20]
    rsi = v18622;

    // 0x180d92783: mov r8, r13
    r8 = v18063;

    // 0x180d92820: mov rdx, r10
    rdx = v18332;

    // 0x180d92827: mov rsi, r10
    rsi = v18332;

    // 0x180d9282e: xor rsi, r8
    rsi = t65;

    // 0x180d92831: imul rsi, r8
    rsi = t66;

    // 0x180d92835: mov r14, qword ptr [rbp - 0x130]
    r14 = v2934;

    // 0x180d92845: mov rax, rsi
    rax = v18937;

    // 0x180d92850: shr rax, cl
    rax = t67;

    // 0x180d92856: mov rcx, rsi
    rcx = v18937;

    // 0x180d92859: shr rcx, 0x3c
    rcx = t68;

    // 0x180d9285d: shr rax, cl
    rax = t69;

    // 0x180d9286a: mov r15, rdx
    r15 = v18913;

    // 0x180d9286d: xor r15, r10
    r15 = t70;

    // 0x180d92870: imul r15, r10
    r15 = t71;

    // 0x180d92874: mov rdx, r15
    rdx = v19009;

    // 0x180d92879: shr rdx, cl
    rdx = t72;

    // 0x180d92883: mov rcx, r15
    rcx = v19009;

    // 0x180d92886: shr rcx, 0x3c
    rcx = t73;

    // 0x180d9288a: shr rdx, cl
    rdx = t74;

    // 0x180d92898: xor rax, rsi
    rax = t75;

    // 0x180d9289b: imul rax, r8
    rax = t76;

    // 0x180d9289f: xor rdx, r15
    rdx = t77;

    // 0x180d928a2: imul rdx, r10
    rdx = t78;

    // 0x180d928a6: mov rsi, rdx
    rsi = v19081;

    // 0x180d928db: mov r10, rcx
    r10 = v19146;

    // 0x180d928e5: xor rax, rsi
    rax = t79;

    // 0x180d928e8: mov rbx, rsi
    rbx = v19085;

    // 0x180d928fa: mov rax, qword ptr [rbp - 0x18]
    rax = v18292;

    // 0x180d928fe: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v18273;

    // 0x180d9290c: sete dl
    rdx = t80;

    // 0x180d9290f: mov r9d, edx
    r9 = t81;

    // 0x180d92929: mov r12, qword ptr [rbp - 0x58]
    r12 = v18332;

    // 0x180d9292d: mov rsi, r12
    rsi = v19228;

    // 0x180d92930: xor rsi, rax
    rsi = t82;

    // 0x180d92933: imul rsi, rax
    rsi = t83;

    // 0x180d92937: mov rdx, rsi
    rdx = v19239;

    // 0x180d9293a: shr rdx, 0x3c
    rdx = t84;

    // 0x180d9293e: mov r8, rsi
    r8 = v19239;

    // 0x180d9294b: shr r8, cl
    r8 = t85;

    // 0x180d9294e: mov ecx, edx
    rcx = t86;

    // 0x180d92950: shr r8, cl
    r8 = t87;

    // 0x180d92953: mov rcx, qword ptr [rbp - 0x30]
    rcx = v18630;

    // 0x180d9295b: xor r8, rsi
    r8 = t88;

    // 0x180d9295e: imul r8, rax
    r8 = t89;

    // 0x180d92962: xor r8, rbx
    r8 = t90;

    // 0x180d9297b: sete cl
    rcx = t91;

    // 0x180d9297e: mov r15, rcx
    r15 = v19327;

    // 0x180d92999: mov rsi, r12
    rsi = v19228;

    // 0x180d9299c: xor rsi, rax
    rsi = t92;

    // 0x180d9299f: imul rsi, rax
    rsi = t93;

    // 0x180d929a3: mov rdx, rsi
    rdx = v19357;

    // 0x180d929a6: shr rdx, 0x3c
    rdx = t94;

    // 0x180d929aa: mov rdi, rsi
    rdi = v19357;

    // 0x180d929b0: shr rdi, cl
    rdi = t95;

    // 0x180d929b3: mov ecx, edx
    rcx = t96;

    // 0x180d929b5: shr rdi, cl
    rdi = t97;

    // 0x180d929b8: xor rdi, rsi
    rdi = t98;

    // 0x180d929bb: imul rdi, rax
    rdi = t99;

    // 0x180d929bf: mov r13d, r15d
    r13 = t100;

    // 0x180d929c2: and r13d, r9d
    r13 = t101;

    // 0x180d929c5: xor rdi, rbx
    rdi = t102;

    // 0x180d929da: sete al
    rax = t103;

    // 0x180d929e7: and r13d, eax
    r13 = t104;

    // 0x180d929ea: mov rbx, qword ptr [rbp - 0x50]
    rbx = v18069;

    // 0x180d929f2: imul rax, r13
    rax = t105;

    // 0x180d929f6: mov r15, qword ptr [rbp - 0x148]
    r15 = v18141;

    // 0x180d929fd: mov rcx, r15
    rcx = v19461;

    // 0x180d92a00: sub rcx, rax
    rcx = t106;

    // 0x180d92a0a: add rax, rdi
    rax = t107;

    // 0x180d92a0d: imul rcx, qword ptr [rbp - 0x20]
    rcx = v19465;

    // 0x180d92a1c: mov rdx, r14
    rdx = v18941;

    // 0x180d92a47: mov r9, rdx
    r9 = v19489;

    // 0x180d92a77: mov r10, qword ptr [rbp - 0x200]
    r10 = v3392;

    // 0x180d92a82: imul rdx, r13
    rdx = t108;

    // 0x180d92a86: sub rdx, rcx
    rdx = v19592;

    // 0x180d92a89: mov rax, r15
    rax = v19461;

    // 0x180d92a8c: sub rax, rcx
    rax = v19604;

    // 0x180d92a8f: add rcx, rdi
    rcx = v19473;

    // 0x180d92a92: mov r8, qword ptr [rbp - 0x228]
    r8 = v2967;

    // 0x180d92a99: imul rdx, r8
    rdx = v19596;

    // 0x180d92a9d: add rcx, rdx
    rcx = t109;

    // 0x180d92aa7: sub rax, rdx
    rax = t110;

    // 0x180d92aaa: mov rdi, rax
    rdi = v19647;

    // 0x180d92ab7: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3850;

    // 0x180d92abe: mov rcx, rdx
    rcx = v19659;

    // 0x180d92ac1: or rcx, rax
    rcx = t111;

    // 0x180d92ac4: add rdx, rax
    rdx = t112;

    // 0x180d92ac7: mov rsi, rdx
    rsi = v19670;

    // 0x180d92aca: sub rdx, rcx
    rdx = t113;

    // 0x180d92acd: mov r11, qword ptr [rbp - 0x10]
    r11 = v17691;

    // 0x180d92ad1: imul rdi, r11
    rdi = v19655;

    // 0x180d92ae6: and rsi, rdi
    rsi = t114;

    // 0x180d92aee: setb cl
    rcx = t115;

    // 0x180d92af1: and rdx, rdi
    rdx = t116;

    // 0x180d92af7: sbb ecx, 0
    rcx = t117;

    // 0x180d92afa: shl rcx, 0x26
    rcx = t118;

    // 0x180d92afe: or rcx, rdx
    rcx = t119;

    // 0x180d92b01: sub r14, rcx
    r14 = t120;

    // 0x180d92b04: imul r14, r8
    r14 = v19769;

    // 0x180d92b08: add r14, rcx
    r14 = t121;

    // 0x180d92b1f: mov r14, rbx
    r14 = v19453;

    // 0x180d92b4f: mov rsi, r10
    rsi = v19586;

    // 0x180d92b56: imul rdx, r13
    rdx = t122;

    // 0x180d92b5a: sub rdx, rcx
    rdx = v19862;

    // 0x180d92b5d: mov rax, r15
    rax = v19461;

    // 0x180d92b60: sub rax, rcx
    rax = v19874;

    // 0x180d92b6a: add rcx, r10
    rcx = v19884;

    // 0x180d92b6d: imul rdx, r8
    rdx = v19866;

    // 0x180d92b71: add rcx, rdx
    rcx = t123;

    // 0x180d92b7b: sub rax, rdx
    rax = t124;

    // 0x180d92b7e: mov rbx, rax
    rbx = v19917;

    // 0x180d92b8e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3878;

    // 0x180d92baf: imul rcx, r8
    rcx = v19956;

    // 0x180d92c04: imul rbx, r11
    rbx = v19925;

    // 0x180d92c13: mov r11, rsi
    r11 = v19856;

    // 0x180d92c16: mov rsi, r15
    rsi = v19461;

    // 0x180d92c19: sub rsi, rdx
    rsi = v20091;

    // 0x180d92c1c: mov rax, r10
    rax = v19884;

    // 0x180d92c1f: add rdx, r10
    rdx = v19884;

    // 0x180d92c29: imul rsi, r8
    rsi = v20093;

    // 0x180d92c34: mov r10, r8
    r10 = v19622;

    // 0x180d92c3b: imul rcx, r13
    rcx = t125;

    // 0x180d92c3f: mov rsi, r15
    rsi = v19461;

    // 0x180d92c42: sub rsi, rcx
    rsi = t126;

    // 0x180d92c45: add rcx, rax
    rcx = t127;

    // 0x180d92c4f: mov rdx, rax
    rdx = v20101;

    // 0x180d92c52: mov rdi, qword ptr [rbp - 0x20]
    rdi = v17724;

    // 0x180d92c56: imul rsi, rdi
    rsi = v20156;

    // 0x180d92cb3: imul rcx, r13
    rcx = t128;

    // 0x180d92cb7: add rdx, rcx
    rdx = t129;

    // 0x180d92cc1: sub r15, rcx
    r15 = t130;

    // 0x180d92cc4: imul r15, rdi
    r15 = v20319;

    // 0x180d92cd9: mov rcx, qword ptr [rbp - 0x218]
    rcx = v3416;

    // 0x180d92ce7: mov rdx, rcx
    rdx = v20353;

    // 0x180d92cee: mov rdi, rcx
    rdi = v20353;

    // 0x180d92cf1: mov rsi, rcx
    rsi = v20353;

    // 0x180d92d0a: mov r8, rdi
    r8 = v20397;

    // 0x180d92d17: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3055;

    // 0x180d92d1e: xor rsi, rax
    rsi = v20403;

    // 0x180d92d25: mov rdx, rsi
    rdx = v20414;

    // 0x180d92d2c: mov rdi, rsi
    rdi = v20414;

    // 0x180d92d6b: sub rdi, rax
    rdi = v20476;

    // 0x180d92d7f: add rcx, rax
    rcx = v20493;

    // 0x180d92d82: mov r11, rcx
    r11 = v20519;

    // 0x180d92d96: mov r9, qword ptr [rbp - 0x68]
    r9 = v3798;

    // 0x180d92d9a: mov rdi, r9
    rdi = v20542;

    // 0x180d92d9d: xor rdi, rsi
    rdi = t131;

    // 0x180d92da0: imul rdi, rsi
    rdi = t132;

    // 0x180d92da4: mov rdx, rdi
    rdx = v20553;

    // 0x180d92da7: shr rdx, 0x3c
    rdx = t133;

    // 0x180d92dab: mov rax, rdi
    rax = v20553;

    // 0x180d92dae: mov bl, byte ptr [rbp - 0xe8]
    rbx = t134;

    // 0x180d92db4: mov ecx, ebx
    rcx = t135;

    // 0x180d92db6: shr rax, cl
    rax = t136;

    // 0x180d92db9: mov ecx, edx
    rcx = t137;

    // 0x180d92dbb: shr rax, cl
    rax = t138;

    // 0x180d92dbe: xor rax, rdi
    rax = t139;

    // 0x180d92dc1: imul rax, rsi
    rax = t140;

    // 0x180d92dcf: mov r8, r9
    r8 = v20542;

    // 0x180d92dd2: xor r8, rsi
    r8 = t141;

    // 0x180d92dd5: imul r8, rsi
    r8 = t142;

    // 0x180d92dd9: mov rdx, r8
    rdx = v20612;

    // 0x180d92ddc: shr rdx, 0x3c
    rdx = t143;

    // 0x180d92de0: mov rdi, r8
    rdi = v20612;

    // 0x180d92de3: mov ecx, ebx
    rcx = t144;

    // 0x180d92de5: shr rdi, cl
    rdi = t145;

    // 0x180d92de8: mov ecx, edx
    rcx = t146;

    // 0x180d92dea: shr rdi, cl
    rdi = t147;

    // 0x180d92ded: xor rdi, r8
    rdi = t148;

    // 0x180d92df0: imul rdi, rsi
    rdi = t149;

    // 0x180d92df4: mov rcx, r11
    rcx = v20527;

    // 0x180d92e09: xor rax, rdi
    rax = t150;

    // 0x180d92e1b: sete dl
    rdx = t151;

    // 0x180d92e1e: mov r11d, edx
    r11 = t152;

    // 0x180d92e35: mov rdx, r9
    rdx = v20542;

    // 0x180d92e38: xor rdx, rax
    rdx = t153;

    // 0x180d92e3b: imul rdx, rax
    rdx = t154;

    // 0x180d92e3f: mov rsi, rdx
    rsi = v20734;

    // 0x180d92e42: mov ecx, ebx
    rcx = t155;

    // 0x180d92e44: shr rsi, cl
    rsi = t156;

    // 0x180d92e47: mov rcx, rdx
    rcx = v20734;

    // 0x180d92e4a: shr rcx, 0x3c
    rcx = t157;

    // 0x180d92e4e: shr rsi, cl
    rsi = t158;

    // 0x180d92e51: xor rsi, rdx
    rsi = t159;

    // 0x180d92e54: imul rsi, rax
    rsi = t160;

    // 0x180d92e58: xor rsi, rdi
    rsi = t161;

    // 0x180d92e6a: sete cl
    rcx = t162;

    // 0x180d92e6d: mov r8, rcx
    r8 = v20801;

    // 0x180d92e81: mov rdx, r9
    rdx = v20542;

    // 0x180d92e88: xor rdx, rax
    rdx = t163;

    // 0x180d92e8b: imul rdx, rax
    rdx = t164;

    // 0x180d92e8f: mov rsi, rdx
    rsi = v20831;

    // 0x180d92e92: mov ecx, ebx
    rcx = t165;

    // 0x180d92e94: shr rsi, cl
    rsi = t166;

    // 0x180d92e97: mov rcx, rdx
    rcx = v20831;

    // 0x180d92e9a: shr rcx, 0x3c
    rcx = t167;

    // 0x180d92e9e: shr rsi, cl
    rsi = t168;

    // 0x180d92ea1: xor rsi, rdx
    rsi = t169;

    // 0x180d92ea4: imul rsi, rax
    rsi = t170;

    // 0x180d92ea8: mov r14d, r11d
    r14 = t152;

    // 0x180d92eab: and r14b, r8b
    r14 = t171;

    // 0x180d92eae: and r14b, r10b
    r14 = t172;

    // 0x180d92eb1: xor rsi, rdi
    rsi = t173;

    // 0x180d92ec3: sete cl
    rcx = t174;

    // 0x180d92eda: mov rax, r9
    rax = v20542;

    // 0x180d92edd: xor rax, r11
    rax = t175;

    // 0x180d92ee0: imul rax, r11
    rax = t176;

    // 0x180d92ee8: mov r15, rax
    r15 = v20938;

    // 0x180d92eeb: mov ecx, ebx
    rcx = t177;

    // 0x180d92eed: shr r15, cl
    r15 = t178;

    // 0x180d92ef0: mov rcx, rax
    rcx = v20938;

    // 0x180d92ef3: shr rcx, 0x3c
    rcx = t179;

    // 0x180d92ef7: shr r15, cl
    r15 = t180;

    // 0x180d92f04: mov r12, qword ptr [rbp - 0x58]
    r12 = v18332;

    // 0x180d92f08: xor r12, rcx
    r12 = t181;

    // 0x180d92f0b: imul r12, rcx
    r12 = t182;

    // 0x180d92f0f: mov r9, r12
    r9 = v20992;

    // 0x180d92f12: mov ecx, ebx
    rcx = t183;

    // 0x180d92f14: shr r9, cl
    r9 = t184;

    // 0x180d92f17: mov rcx, r12
    rcx = v20992;

    // 0x180d92f1a: shr rcx, 0x3c
    rcx = t185;

    // 0x180d92f1e: shr r9, cl
    r9 = t186;

    // 0x180d92f2b: mov r10, qword ptr [rbp - 0x40]
    r10 = v2805;

    // 0x180d92f2f: mov rdx, r10
    rdx = v21026;

    // 0x180d92f32: xor rdx, rax
    rdx = v21024;

    // 0x180d92f39: mov r8, qword ptr [rbp - 0x130]
    r8 = v2934;

    // 0x180d92f49: mov rax, rdx
    rax = v21037;

    // 0x180d92f51: mov rcx, rdx
    rcx = v21037;

    // 0x180d92f65: xor r10, rcx
    r10 = v21087;

    // 0x180d92f6c: mov rsi, r10
    rsi = v21096;

    // 0x180d92f74: mov rcx, r10
    rcx = v21096;

    // 0x180d92f7e: movzx r14d, r14b
    r14 = t187;

    // 0x180d92f85: mov r13, qword ptr [rbp - 0x10]
    r13 = v17691;

    // 0x180d92f97: xor r15, qword ptr [rbp - 0x68]
    r15 = t188;

    // 0x180d92f9b: imul r15, r11
    r15 = t189;

    // 0x180d92f9f: xor r15, rdi
    r15 = t190;

    // 0x180d92fa9: mov rcx, r15
    rcx = v21166;

    // 0x180d92fac: mov r11, qword ptr [rbp - 0xe0]
    r11 = v20519;

    // 0x180d92fb3: sub rcx, r11
    rcx = v21184;

    // 0x180d92fb6: mov r15, qword ptr [rbp - 0x140]
    r15 = v20668;

    // 0x180d92fbd: sub rcx, r15
    rcx = v21188;

    // 0x180d92fca: add rdi, rcx
    rdi = t191;

    // 0x180d92fcd: xor r9, r12
    r9 = t192;

    // 0x180d92fda: imul r9, rcx
    r9 = t193;

    // 0x180d92fde: xor r9, qword ptr [rbp - 0x250]
    r9 = t194;

    // 0x180d92fe5: and r14d, dword ptr [rbp - 0x1b8]
    r14 = t195;

    // 0x180d92ff3: imul rdi, r14
    rdi = t196;

    // 0x180d92ff7: sub r9, r11
    r9 = v21229;

    // 0x180d92ffa: sub r9, r15
    r9 = v21259;

    // 0x180d92ffd: sub r9, rdi
    r9 = t197;

    // 0x180d9300a: add r12, r9
    r12 = t198;

    // 0x180d9300d: mov rcx, qword ptr [rbp - 0x320]
    rcx = v3785;

    // 0x180d93014: lea r9, [r11 + rcx]
    r9 = v21293;

    // 0x180d93018: lea rcx, [r15 + rdi]
    rcx = v21255;

    // 0x180d9301c: add r9, rcx
    r9 = t199;

    // 0x180d9301f: mov r15, qword ptr [rbp - 0x38]
    r15 = v19446;

    // 0x180d93023: and r15d, dword ptr [rbp - 0x228]
    r15 = t200;

    // 0x180d9302e: imul r12, r15
    r12 = t201;

    // 0x180d93032: add rcx, r11
    rcx = v21297;

    // 0x180d93035: add rcx, r12
    rcx = t202;

    // 0x180d93042: sub r15, rcx
    r15 = t203;

    // 0x180d93067: add r9, r12
    r9 = t204;

    // 0x180d9306a: imul r15, r8
    r15 = v21350;

    // 0x180d9306e: add r9, r15
    r9 = t205;

    // 0x180d9308b: mov r14, qword ptr [rbp - 0x40]
    r14 = v2805;

    // 0x180d9308f: mov r8, r14
    r8 = v21423;

    // 0x180d9309d: xor r8, rdx
    r8 = v21421;

    // 0x180d930a4: mov r10, r8
    r10 = v21440;

    // 0x180d930ac: mov rcx, r8
    rcx = v21440;

    // 0x180d930df: mov r8, r14
    r8 = v21423;

    // 0x180d930e2: xor r8, rdx
    r8 = v21515;

    // 0x180d930e9: mov r10, r8
    r10 = v21526;

    // 0x180d930f1: mov rcx, r8
    rcx = v21526;

    // 0x180d9312b: mov r11, r14
    r11 = v21423;

    // 0x180d9312e: mov rax, r14
    rax = v21423;

    // 0x180d93131: xor r11, r10
    r11 = v21610;

    // 0x180d93138: mov r14, r11
    r14 = v21623;

    // 0x180d93140: mov rcx, r11
    rcx = v21623;

    // 0x180d9315e: mov rcx, r14
    rcx = v21667;

    // 0x180d93161: sub rcx, qword ptr [rbp - 0xe0]
    rcx = v21685;

    // 0x180d93168: sub rcx, qword ptr [rbp - 0x140]
    rcx = v21687;

    // 0x180d9316f: sub rcx, rdi
    rcx = t206;

    // 0x180d93172: sub rcx, r12
    rcx = t207;

    // 0x180d93175: sub rcx, r15
    rcx = t208;

    // 0x180d93182: add rsi, rcx
    rsi = t209;

    // 0x180d9318c: mov r13, rdx
    r13 = v21737;

    // 0x180d9318f: add rsi, r9
    rsi = v21396;

    // 0x180d9319e: mov r9, qword ptr [rbp - 0x18]
    r9 = v19197;

    // 0x180d931a2: mov rdx, r9
    rdx = v21771;

    // 0x180d931a5: or rdx, rcx
    rdx = v21769;

    // 0x180d931ab: lea rsi, [r9 + rcx]
    rsi = v21769;

    // 0x180d931c6: mov rdx, qword ptr [rbp - 0x230]
    rdx = v4030;

    // 0x180d931d3: mov rsi, qword ptr [rbp - 0x338]
    rsi = v3301;

    // 0x180d931f9: or rcx, rdi
    rcx = v21856;

    // 0x180d931fc: mov r14, qword ptr [rbp - 0x2d8]
    r14 = v3811;

    // 0x180d93203: sub r14, rcx
    r14 = v21879;

    // 0x180d93206: mov rdx, r14
    rdx = v21881;

    // 0x180d93209: imul rdx, r9
    rdx = v21889;

    // 0x180d93217: mov r12, qword ptr [rbp - 0x130]
    r12 = v2934;

    // 0x180d93236: mov r11, rdi
    r11 = v21927;

    // 0x180d93239: sub r11, rcx
    r11 = v21935;

    // 0x180d9323c: add rcx, rdx
    rcx = v21891;

    // 0x180d9323f: mov r15, qword ptr [rbp - 0x38]
    r15 = v21310;

    // 0x180d93243: or r15, qword ptr [rbp - 0x218]
    r15 = t210;

    // 0x180d9324a: sub r11, rdx
    r11 = t211;

    // 0x180d9324d: imul r11, r15
    r11 = t212;

    // 0x180d93251: sub rax, rcx
    rax = t213;

    // 0x180d93254: add rcx, r11
    rcx = t214;

    // 0x180d93257: sub rax, r11
    rax = t215;

    // 0x180d9325a: add r11, rdx
    r11 = t216;

    // 0x180d9325d: mov rdx, r14
    rdx = v21881;

    // 0x180d93260: sub rdx, r11
    rdx = t217;

    // 0x180d93263: mov r10, qword ptr [rbp - 0x208]
    r10 = v21142;

    // 0x180d9326a: imul rax, r10
    rax = v21990;

    // 0x180d9326e: add rcx, rax
    rcx = t218;

    // 0x180d93271: sub rdx, rax
    rdx = t219;

    // 0x180d93278: add rdx, rcx
    rdx = v22022;

    // 0x180d93282: mov r11, qword ptr [rbp - 0x238]
    r11 = v3837;

    // 0x180d9329a: mov rcx, qword ptr [rbp - 0x2f8]
    rcx = v3824;

    // 0x180d932bb: mov bl, byte ptr [rbp - 0x75]
    rbx = t220;

    // 0x180d932be: or bl, byte ptr [rbp - 0x240]
    rbx = t221;

    // 0x180d932c8: mov al, byte ptr [rbp - 0x248]
    rax = t222;

    // 0x180d932ce: or al, r11b
    rax = t222;

    // 0x180d932d1: or bl, al
    rbx = t223;

    // 0x180d932d3: mov al, byte ptr [rbp - 0x20]
    rax = t224;

    // 0x180d932d6: or al, byte ptr [rbp - 0x30]
    rax = t225;

    // 0x180d932d9: or r11b, byte ptr [rbp - 0x50]
    r11 = t226;

    // 0x180d932dd: or r11b, al
    r11 = t227;

    // 0x180d932e0: mov rax, qword ptr [rbp - 0x398]
    rax = v19628;

    // 0x180d932e7: mov rsi, qword ptr [rbp - 0x390]
    rsi = v19690;

    // 0x180d932ee: mov r14, qword ptr [rbp - 0x388]
    r14 = v19781;

    // 0x180d932f9: mov rax, qword ptr [rbp - 0x380]
    rax = v19898;

    // 0x180d93300: mov rsi, qword ptr [rbp - 0x378]
    rsi = v19997;

    // 0x180d93307: mov r14, qword ptr [rbp - 0x370]
    r14 = v20070;

    // 0x180d93312: mov rax, qword ptr [rbp - 0x368]
    rax = v20103;

    // 0x180d93319: mov rsi, qword ptr [rbp - 0x360]
    rsi = v20122;

    // 0x180d93320: mov rsi, qword ptr [rsi + rax]
    rsi = v22177;

    // 0x180d93324: mov r14, qword ptr [rbp - 0x10]
    r14 = v17691;

    // 0x180d93343: movzx eax, r11b
    rax = t228;

    // 0x180d93347: movzx r14d, bl
    r14 = t229;

    // 0x180d9334b: and eax, r14d
    rax = t230;

    // 0x180d9334e: or eax, r8d
    rax = t231;

    // 0x180d93355: mul rdx
    rax = t232;
    rdx = t233;

    // 0x180d93358: or rdx, rcx
    rdx = v22270;

    // 0x180d9335b: add rax, qword ptr [rbp - 0x1b0]
    rax = t234;

    // 0x180d93369: adc rdx, qword ptr [rbp - 0x210]
    rdx = t235;

    // 0x180d93377: mov r11, qword ptr [rbp - 0x3f0]
    r11 = v4047;

    // 0x180d9337e: add r11, qword ptr [rbp - 0xc0]
    r11 = t236;

    // 0x180d9339f: add rcx, qword ptr [rbp - 0x3f8]
    rcx = t237;

    // 0x180d933a6: imul rcx, r15
    rcx = t238;

    // 0x180d933aa: add r11, rcx
    r11 = t239;

    // 0x180d933ad: mov rdx, qword ptr [rbp - 0x2b0]
    rdx = v4242;

    // 0x180d933b4: sub rdx, rcx
    rdx = t240;

    // 0x180d933b7: mov rax, qword ptr [rbp - 0x2e0]
    rax = v4204;

    // 0x180d933be: sub rax, rcx
    rax = t241;

    // 0x180d933c1: imul rdx, r10
    rdx = v22370;

    // 0x180d933c5: add r11, rdx
    r11 = t242;

    // 0x180d933c8: sub rax, rdx
    rax = t243;

    // 0x180d933cf: add rax, r11
    rax = v22392;

    // 0x180d933e2: mov r8, qword ptr [rbp - 0x18]
    r8 = v19197;

    // 0x180d933e9: mov rcx, qword ptr [rbp - 0x2e8]
    rcx = v3852;

    // 0x180d933f0: sub rcx, r8
    rcx = v22457;

    // 0x180d933f3: imul r9, rcx
    r9 = v22459;

    // 0x180d933f7: add r8, r9
    r8 = v22467;

    // 0x180d933fa: mov r11, qword ptr [rbp - 0x2b8]
    r11 = v3893;

    // 0x180d93401: sub r11, r8
    r11 = t244;

    // 0x180d93404: imul r11, r15
    r11 = t245;

    // 0x180d93408: mov rdx, qword ptr [rbp - 0x2d0]
    rdx = v2792;

    // 0x180d9340f: mov rax, rdx
    rax = v22493;

    // 0x180d93412: sub rax, r8
    rax = t246;

    // 0x180d93415: add r8, r11
    r8 = t247;

    // 0x180d93418: sub rax, r11
    rax = t248;

    // 0x180d9341b: add r11, r9
    r11 = t249;

    // 0x180d9341e: sub rcx, r11
    rcx = t250;

    // 0x180d93421: imul rax, r10
    rax = v22513;

    // 0x180d93425: add r8, rax
    r8 = t251;

    // 0x180d93428: sub rcx, rax
    rcx = t252;

    // 0x180d93436: add rcx, r8
    rcx = v22541;

    // 0x180d93440: mov rax, qword ptr [rbp - 0x2c0]
    rax = v3865;

    // 0x180d93447: mov r8, qword ptr [rbp - 0x80]
    r8 = v3878;

    // 0x180d9344b: sub rax, r8
    rax = t253;

    // 0x180d9344e: sub rax, qword ptr [rbp - 0x68]
    rax = t254;

    // 0x180d9345c: add rcx, rax
    rcx = t255;

    // 0x180d9345f: mov r9, rcx
    r9 = v22613;

    // 0x180d93462: mov cl, byte ptr [rbp - 0x50]
    rcx = t256;

    // 0x180d93465: or cl, byte ptr [rbp - 0x30]
    rcx = t257;

    // 0x180d93468: mov al, byte ptr [rbp - 0x48]
    rax = t258;

    // 0x180d9346b: or al, byte ptr [rbp - 0x20]
    rax = t259;

    // 0x180d9346e: or al, cl
    rax = t260;

    // 0x180d93470: movzx ecx, al
    rcx = t261;

    // 0x180d93473: and ecx, r14d
    rcx = t262;

    // 0x180d93476: mov rax, r13
    rax = v21748;

    // 0x180d93479: or rax, r10
    rax = v22016;

    // 0x180d9347c: or rcx, rax
    rcx = t263;

    // 0x180d9347f: imul r9, rcx
    r9 = t264;

    // 0x180d93483: add r9, rdi
    r9 = t265;

    // 0x180d9348d: sub rdx, r8
    rdx = t266;

    // 0x180d93490: sub rdx, qword ptr [rbp - 0x3b0]
    rdx = t267;

    // 0x180d93497: mov rdi, rdx
    rdi = v22707;

    // 0x180d934a4: add rdx, rdi
    rdx = t268;

    // 0x180d934a7: imul rdx, rcx
    rdx = t269;

    // 0x180d934ab: mov rcx, qword ptr [rbp - 0x160]
    rcx = v19146;

    // 0x180d934b5: add rcx, rdx
    rcx = t270;

    // 0x180d934bf: mov r9, qword ptr [rbp - 0x2f0]
    r9 = v3731;

    // 0x180d934c6: mov rdx, r9
    rdx = v22760;

    // 0x180d934c9: mov rdi, qword ptr [rbp - 0x2c8]
    rdi = v3880;

    // 0x180d934f0: add rcx, rdi
    rcx = v22764;

    // 0x180d934f3: sub rsi, rdi
    rsi = t271;

    // 0x180d934f6: add rsi, r10
    rsi = v22790;

    // 0x180d934f9: mov r11, qword ptr [rbp - 0x200]
    r11 = v3392;

    // 0x180d93500: imul rsi, r11
    rsi = 0x0;

    // 0x180d93504: add rcx, rsi
    rcx = v22782;

    // 0x180d93507: sub r10, rsi
    r10 = v22778;

    // 0x180d93514: imul rdx, rdi
    rdx = t272;

    // 0x180d93518: mov rdi, r10
    rdi = v22820;

    // 0x180d9351b: mov r8, qword ptr [rbp - 0x230]
    r8 = v4030;

    // 0x180d93522: imul rdi, r8
    rdi = 0x0;

    // 0x180d93526: add rcx, rdi
    rcx = v22812;

    // 0x180d93529: add rdx, r10
    rdx = v22830;

    // 0x180d9352c: sub rdx, rdi
    rdx = v22850;

    // 0x180d9352f: sub r10, rdi
    r10 = v22820;

    // 0x180d93532: imul rdx, r15
    rdx = t273;

    // 0x180d93536: add rcx, rdx
    rcx = t274;

    // 0x180d93539: sub r10, rdx
    r10 = t275;

    // 0x180d9353c: imul r10, rax
    r10 = v22886;

    // 0x180d93540: add r10, rcx
    r10 = t276;

    // 0x1803bf783: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xf7;
    *(uint64_t*)0x7fff001fee38 = 0x1803bf788;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t277;
    *(uint8_t*)0x7fff001fee4e = t278;
    *(uint8_t*)0x7fff001fee4d = t279;
    *(uint8_t*)0x7fff001fee4c = t280;
    *(uint8_t*)0x7fff001fee4b = t281;
    *(uint8_t*)0x7fff001fee4a = t282;
    *(uint8_t*)0x7fff001fee49 = t283;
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
    *(uint8_t*)0x7fff001fee7f = t284;
    *(uint8_t*)0x7fff001fee7e = t285;
    *(uint8_t*)0x7fff001fee7d = t286;
    *(uint8_t*)0x7fff001fee7c = t287;
    *(uint8_t*)0x7fff001fee7b = t288;
    *(uint8_t*)0x7fff001fee7a = t289;
    *(uint8_t*)0x7fff001fee79 = t290;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t291;
    *(uint8_t*)0x7fff001fee26 = t292;
    *(uint8_t*)0x7fff001fee25 = t293;
    *(uint8_t*)0x7fff001fee24 = t294;
    *(uint8_t*)0x7fff001fee23 = t295;
    *(uint8_t*)0x7fff001fee22 = t296;
    *(uint8_t*)0x7fff001fee21 = t297;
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
    *(uint8_t*)0x7fff001feebf = t298;
    *(uint8_t*)0x7fff001feebe = t299;
    *(uint8_t*)0x7fff001feebd = t300;
    *(uint8_t*)0x7fff001feebc = t301;
    *(uint8_t*)0x7fff001feebb = t302;
    *(uint8_t*)0x7fff001feeba = t303;
    *(uint8_t*)0x7fff001feeb9 = t304;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t305;
    *(uint8_t*)0x7fff001feec6 = t306;
    *(uint8_t*)0x7fff001feec5 = t307;
    *(uint8_t*)0x7fff001feec4 = t308;
    *(uint8_t*)0x7fff001feec3 = t309;
    *(uint8_t*)0x7fff001feec2 = t310;
    *(uint8_t*)0x7fff001feec1 = t311;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t312;
    *(uint8_t*)0x7fff001feee6 = t313;
    *(uint8_t*)0x7fff001feee5 = t314;
    *(uint8_t*)0x7fff001feee4 = t315;
    *(uint8_t*)0x7fff001feee3 = t316;
    *(uint8_t*)0x7fff001feee2 = t317;
    *(uint8_t*)0x7fff001feee1 = t318;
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
    *(uint8_t*)0x7fff001feeff = t319;
    *(uint8_t*)0x7fff001feefe = t320;
    *(uint8_t*)0x7fff001feefd = t321;
    *(uint8_t*)0x7fff001feefc = t322;
    *(uint8_t*)0x7fff001feefb = t323;
    *(uint8_t*)0x7fff001feefa = t324;
    *(uint8_t*)0x7fff001feef9 = t325;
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
    *(uint8_t*)0x7fff001fef0f = t326;
    *(uint8_t*)0x7fff001fef0e = t327;
    *(uint8_t*)0x7fff001fef0d = t328;
    *(uint8_t*)0x7fff001fef0c = t329;
    *(uint8_t*)0x7fff001fef0b = t330;
    *(uint8_t*)0x7fff001fef0a = t331;
    *(uint8_t*)0x7fff001fef09 = t332;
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
    *(uint8_t*)0x7fff001fef37 = t333;
    *(uint8_t*)0x7fff001fef36 = t334;
    *(uint8_t*)0x7fff001fef35 = t335;
    *(uint8_t*)0x7fff001fef34 = t336;
    *(uint8_t*)0x7fff001fef33 = t337;
    *(uint8_t*)0x7fff001fef32 = t338;
    *(uint8_t*)0x7fff001fef31 = t339;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t340;
    *(uint8_t*)0x7fff001fef66 = t341;
    *(uint8_t*)0x7fff001fef65 = t342;
    *(uint8_t*)0x7fff001fef64 = t343;
    *(uint8_t*)0x7fff001fef63 = t344;
    *(uint8_t*)0x7fff001fef62 = t345;
    *(uint8_t*)0x7fff001fef61 = t346;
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
    *(uint8_t*)0x7fff001fef7f = t347;
    *(uint8_t*)0x7fff001fef7e = t348;
    *(uint8_t*)0x7fff001fef7d = t349;
    *(uint8_t*)0x7fff001fef7c = t350;
    *(uint8_t*)0x7fff001fef7b = t351;
    *(uint8_t*)0x7fff001fef7a = t352;
    *(uint8_t*)0x7fff001fef79 = t353;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t354;
    *(uint8_t*)0x7fff001fefbe = t355;
    *(uint8_t*)0x7fff001fefbd = t356;
    *(uint8_t*)0x7fff001fefbc = t357;
    *(uint8_t*)0x7fff001fefbb = t358;
    *(uint8_t*)0x7fff001fefba = t359;
    *(uint8_t*)0x7fff001fefb9 = t360;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803bf792: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d39b4b: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xe4;
    *(uint8_t*)0x7fff001fee46 = 0x6d;
    *(uint8_t*)0x7fff001fee45 = 0xdd;
    *(uint8_t*)0x7fff001fee44 = 0x87;
    *(uint8_t*)0x7fff001fee43 = 0xec;
    *(uint8_t*)0x7fff001fee42 = 0xe7;
    *(uint8_t*)0x7fff001fee41 = 0x66;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d39b5c: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xfd;
    *(uint8_t*)0x7fff001fefde = 0x1c;
    *(uint8_t*)0x7fff001fefdd = 0xa0;
    *(uint8_t*)0x7fff001fefdc = 0x9;
    *(uint8_t*)0x7fff001fefdb = 0xd;
    *(uint8_t*)0x7fff001fefda = 0x6f;
    *(uint8_t*)0x7fff001fefd9 = 0x54;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d8fa53: push rbp
    *(uint8_t*)0x7fff001fee37 = t354;
    *(uint8_t*)0x7fff001fee36 = t355;
    *(uint8_t*)0x7fff001fee35 = t356;
    *(uint8_t*)0x7fff001fee34 = t357;
    *(uint8_t*)0x7fff001fee33 = t358;
    *(uint8_t*)0x7fff001fee32 = t359;
    *(uint8_t*)0x7fff001fee31 = t360;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d8fa66: mov qword ptr [rbp - 0x2d0], r8
    *(uint8_t*)0x7fff001feb67 = t361;
    *(uint8_t*)0x7fff001feb66 = t362;
    *(uint8_t*)0x7fff001feb65 = t363;
    *(uint8_t*)0x7fff001feb64 = t364;
    *(uint8_t*)0x7fff001feb63 = t365;
    *(uint8_t*)0x7fff001feb62 = t366;
    *(uint8_t*)0x7fff001feb61 = t367;
    *(uint64_t*)0x7fff001feb60 = v2792;

    // 0x180d8fa93: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x180d8fab4: add ecx, edx
    *(bytes<0>*)<sym> = t368;

    // 0x180d8fab8: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8fabe: cmp rdi, rsi
    *(bytes<0>*)<sym> = t369;

    // 0x180d8fac1: adc edx, ecx
    *(bytes<0>*)<sym> = t370;

    // 0x180d8fadc: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x7148958647098491;

    // 0x180d8fadf: setb byte ptr [rbp - 0x48]
    *(uint8_t*)0x7fff001fede8 = 0x0;

    // 0x180d8faf0: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x7148958647098492;

    // 0x180d8fb8a: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3055;

    // 0x180d8fbf2: mov qword ptr [rbp - 0x140], r13
    *(uint64_t*)0x7fff001fecf0 = v3108;

    // 0x180d8fc11: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6ba21012dbf32b28;

    // 0x180d8fc18: mov qword ptr [rbp - 0x338], r9
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v3301;

    // 0x180d8fc37: mov qword ptr [rbp - 0x328], rcx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v3334;

    // 0x180d8fc52: mov qword ptr [rbp - 0x330], r8
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v3363;

    // 0x180d8fc65: mov qword ptr [rbp - 0x200], r9
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3392;

    // 0x180d8fcea: mov qword ptr [rbp - 0x218], r13
    *(uint64_t*)0x7fff001fec18 = v3416;

    // 0x180d8fd05: mov byte ptr [rbp - 0x28], r14b
    *(uint8_t*)0x7fff001fee08 = 0xde;

    // 0x180d8fd28: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v3511;

    // 0x180d8fd82: cmp r10, rax
    *(bytes<0>*)<sym> = 0x6080b77af6d9ee37;

    // 0x180d8fd8f: mov qword ptr [rbp - 0x2f0], rax
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v3731;

    // 0x180d8fda4: mov qword ptr [rbp - 0x400], r12
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x7f;
    *(uint8_t*)0x7fff001fea34 = 0xff;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x1f;
    *(uint8_t*)0x7fff001fea31 = 0xee;
    *(uint64_t*)0x7fff001fea30 = v2673;

    // 0x180d8fdb0: mov qword ptr [rbp - 0x418], rax
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x1;
    *(uint8_t*)0x7fff001fea1b = 0x7f;
    *(uint8_t*)0x7fff001fea1a = 0xff;
    *(uint8_t*)0x7fff001fea19 = 0xb6;
    *(uint64_t*)0x7fff001fea18 = v3766;

    // 0x180d8fdbb: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = 0xe4;
    *(uint8_t*)0x7fff001feb16 = 0x6d;
    *(uint8_t*)0x7fff001feb15 = 0xdd;
    *(uint8_t*)0x7fff001feb14 = 0x87;
    *(uint8_t*)0x7fff001feb13 = 0xec;
    *(uint8_t*)0x7fff001feb12 = 0xe7;
    *(uint8_t*)0x7fff001feb11 = 0x66;
    *(uint64_t*)0x7fff001feb10 = v3785;

    // 0x180d8fdc7: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t371;
    *(uint8_t*)0x7fff001fedce = t372;
    *(uint8_t*)0x7fff001fedcd = t373;
    *(uint8_t*)0x7fff001fedcc = t374;
    *(uint8_t*)0x7fff001fedcb = t375;
    *(uint8_t*)0x7fff001fedca = t376;
    *(uint8_t*)0x7fff001fedc9 = t377;
    *(uint64_t*)0x7fff001fedc8 = v3798;

    // 0x180d8fdd0: mov qword ptr [rbp - 0x2d8], rax
    *(uint8_t*)0x7fff001feb5f = t378;
    *(uint8_t*)0x7fff001feb5e = t379;
    *(uint8_t*)0x7fff001feb5d = t380;
    *(uint8_t*)0x7fff001feb5c = t381;
    *(uint8_t*)0x7fff001feb5b = t382;
    *(uint8_t*)0x7fff001feb5a = t383;
    *(uint8_t*)0x7fff001feb59 = t384;
    *(uint64_t*)0x7fff001feb58 = v3811;

    // 0x180d8fddc: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v3824;

    // 0x180d8fde8: mov qword ptr [rbp - 0x238], r13
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v3837;

    // 0x180d8fdfc: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = t385;
    *(uint8_t*)0x7fff001feb4e = t386;
    *(uint8_t*)0x7fff001feb4d = t387;
    *(uint8_t*)0x7fff001feb4c = t388;
    *(uint8_t*)0x7fff001feb4b = t389;
    *(uint8_t*)0x7fff001feb4a = t390;
    *(uint8_t*)0x7fff001feb49 = t391;
    *(uint64_t*)0x7fff001feb48 = v3852;

    // 0x180d8fe0b: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = t392;
    *(uint8_t*)0x7fff001feb76 = t393;
    *(uint8_t*)0x7fff001feb75 = t394;
    *(uint8_t*)0x7fff001feb74 = t395;
    *(uint8_t*)0x7fff001feb73 = t396;
    *(uint8_t*)0x7fff001feb72 = t397;
    *(uint8_t*)0x7fff001feb71 = t398;
    *(uint64_t*)0x7fff001feb70 = v3865;

    // 0x180d8fe22: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb6f = t399;
    *(uint8_t*)0x7fff001feb6e = t400;
    *(uint8_t*)0x7fff001feb6d = t401;
    *(uint8_t*)0x7fff001feb6c = t402;
    *(uint8_t*)0x7fff001feb6b = t403;
    *(uint8_t*)0x7fff001feb6a = t404;
    *(uint8_t*)0x7fff001feb69 = t405;
    *(uint64_t*)0x7fff001feb68 = v3880;

    // 0x180d8fe31: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = t406;
    *(uint8_t*)0x7fff001feb7e = t407;
    *(uint8_t*)0x7fff001feb7d = t408;
    *(uint8_t*)0x7fff001feb7c = t409;
    *(uint8_t*)0x7fff001feb7b = t410;
    *(uint8_t*)0x7fff001feb7a = t411;
    *(uint8_t*)0x7fff001feb79 = t412;
    *(uint64_t*)0x7fff001feb78 = v3893;

    // 0x180d8fe40: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v3906;

    // 0x180d8fe57: mov qword ptr [rbp - 0x410], rax
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint64_t*)0x7fff001fea20 = v3921;

    // 0x180d8fe66: mov qword ptr [rbp - 0x408], rax
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v3934;

    // 0x180d8fe88: mov qword ptr [rbp - 0x228], r15
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v2967;

    // 0x180d8fe97: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t413;
    *(uint8_t*)0x7fff001fed76 = t414;
    *(uint8_t*)0x7fff001fed75 = t415;
    *(uint8_t*)0x7fff001fed74 = t416;
    *(uint8_t*)0x7fff001fed73 = t417;
    *(uint8_t*)0x7fff001fed72 = t418;
    *(uint8_t*)0x7fff001fed71 = t419;
    *(uint64_t*)0x7fff001fed70 = v3850;

    // 0x180d8feb6: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v4030;

    // 0x180d8fec7: mov qword ptr [rbp - 0x3f0], rdx
    *(uint8_t*)0x7fff001fea47 = 0x70;
    *(uint8_t*)0x7fff001fea46 = 0x40;
    *(uint8_t*)0x7fff001fea45 = 0x29;
    *(uint8_t*)0x7fff001fea44 = 0xb7;
    *(uint8_t*)0x7fff001fea43 = 0xf1;
    *(uint8_t*)0x7fff001fea42 = 0xa3;
    *(uint8_t*)0x7fff001fea41 = 0x3d;
    *(uint64_t*)0x7fff001fea40 = v4047;

    // 0x180d8fede: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0xfd;
    *(uint8_t*)0x7fff001fed06 = 0x1c;
    *(uint8_t*)0x7fff001fed05 = 0xa0;
    *(uint8_t*)0x7fff001fed04 = 0x9;
    *(uint8_t*)0x7fff001fed03 = 0xd;
    *(uint8_t*)0x7fff001fed02 = 0x6f;
    *(uint8_t*)0x7fff001fed01 = 0x54;
    *(uint64_t*)0x7fff001fed00 = v2934;

    // 0x180d8fefb: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v3878;

    // 0x180d8ff02: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xff;
    *(uint8_t*)0x7fff001fed4e = 0xff;
    *(uint8_t*)0x7fff001fed4d = 0xff;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0xff;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xfa;
    *(uint64_t*)0x7fff001fed48 = v4109;

    // 0x180d8ff2f: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v4158;

    // 0x180d8ff50: mov qword ptr [rbp - 0x2e0], rdx
    *(uint64_t*)0x7fff001feb50 = v4204;

    // 0x180d8ff5a: mov qword ptr [rbp - 0x3f8], rdx
    *(uint8_t*)0x7fff001fea3f = t420;
    *(uint8_t*)0x7fff001fea3e = t421;
    *(uint8_t*)0x7fff001fea3d = t422;
    *(uint8_t*)0x7fff001fea3c = t423;
    *(uint8_t*)0x7fff001fea3b = t424;
    *(uint8_t*)0x7fff001fea3a = t425;
    *(uint8_t*)0x7fff001fea39 = t426;
    *(uint64_t*)0x7fff001fea38 = v4223;

    // 0x180d8ff64: mov qword ptr [rbp - 0x2b0], rdi
    *(uint8_t*)0x7fff001feb87 = t427;
    *(uint8_t*)0x7fff001feb86 = t428;
    *(uint8_t*)0x7fff001feb85 = t429;
    *(uint8_t*)0x7fff001feb84 = t430;
    *(uint8_t*)0x7fff001feb83 = t431;
    *(uint8_t*)0x7fff001feb82 = t432;
    *(uint8_t*)0x7fff001feb81 = t433;
    *(uint64_t*)0x7fff001feb80 = v4242;

    // 0x180d8ff74: mov qword ptr [rbp - 0x1b8], rbx
    *(uint64_t*)0x7fff001fec78 = v4263;

    // 0x180d8ff86: mov qword ptr [rbp - 0x1b0], rdx
    *(uint64_t*)0x7fff001fec80 = v4280;

    // 0x180d8ff97: mov dword ptr [rbp - 0x210], edx
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x180d8ffb3: mov qword ptr [rbp - 0x158], rsi
    *(uint64_t*)0x7fff001fecd8 = v4339;

    // 0x180d8ffcd: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8ffd8: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8ffe5: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v3919;

    // 0x180d90004: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4480;

    // 0x180d9000f: mov qword ptr [rbp - 0x188], rsi
    *(uint64_t*)0x7fff001feca8 = v4498;

    // 0x180d90028: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v4335;

    // 0x180d90035: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v4558;

    // 0x180d90042: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4578;

    // 0x180d90065: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d90079: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d90084: test bl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d9009d: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d900b8: cmp r10b, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x180d900c5: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d900d2: test sil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d900e3: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x3c;

    // 0x180d900e9: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v4863;

    // 0x180d900f4: mov dword ptr [rbp - 0x1a4], esi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint32_t*)0x7fff001fec8c = 0x0;

    // 0x180d9010c: mov dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x180d90263: mov dword ptr [rbp - 0x74], r8d
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x180d90284: mov byte ptr [rbp - 0x100], dl
    *(uint8_t*)0x7fff001fed30 = 0x0;

    // 0x180d90293: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5417;

    // 0x180d902d7: mov qword ptr [rbp - 0x1f0], rcx
    *(uint64_t*)0x7fff001fec40 = v5529;

    // 0x180d902f1: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v5569;

    // 0x180d9030b: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d90310: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d9031d: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v5642;

    // 0x180d9032a: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v4625;

    // 0x180d9035c: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v5743;

    // 0x180d90376: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v5781;

    // 0x180d90388: cmp bl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d9039b: cmp r13b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d903a6: test bl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d903ba: cmp al, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d903cc: cmp r8b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d903d9: test r10b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d903ea: cmp al, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x180d903fa: cmp r8b, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d90402: test dl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d9040f: mov qword ptr [rbp - 0x3e8], rax
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v6047;

    // 0x180d9041f: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6069;

    // 0x180d9042e: mov dword ptr [rbp - 0x314], ecx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint32_t*)0x7fff001feb1c = 0x0;

    // 0x180d90553: mov qword ptr [rbp - 0x198], rcx
    *(uint64_t*)0x7fff001fec98 = v6448;

    // 0x180d90582: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6468;

    // 0x180d905a0: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0xd6f54c2;

    // 0x180d905bf: mov dword ptr [rbp - 0x190], ecx
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x180d906e4: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6964;

    // 0x180d9070d: mov byte ptr [rbp - 0x78], r15b
    *(uint8_t*)0x7fff001fedb8 = 0x0;

    // 0x180d90725: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v7044;

    // 0x180d907b7: cmp sil, 1
    *(bytes<0>*)<sym> = 0x3e;

    // 0x180d907c9: cmp dil, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d907d1: test al, 0x3f
    *(bytes<0>*)<sym> = 0x3f;

    // 0x180d907fa: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x180d90897: mov qword ptr [rbp - 0x1e0], rsi
    *(uint64_t*)0x7fff001fec50 = v7607;

    // 0x180d908b0: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v7645;

    // 0x180d908ce: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d908da: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d90905: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7779;

    // 0x180d90910: mov qword ptr [rbp - 0x178], rdi
    *(uint64_t*)0x7fff001fecb8 = v7797;

    // 0x180d90925: mov qword ptr [rbp - 0x1d8], rsi
    *(uint64_t*)0x7fff001fec58 = v7827;

    // 0x180d90941: mov qword ptr [rbp - 0x1e8], rsi
    *(uint64_t*)0x7fff001fec48 = v7865;

    // 0x180d90955: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d90969: cmp r10b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d90974: test dl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d9098a: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d9099c: cmp bl, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x180d909ae: cmp bl, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d909b5: test r11b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d909c2: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d909cf: test dil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d909d7: mov qword ptr [rbp - 0x3e0], rdi
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v8116;

    // 0x180d909ec: mov dword ptr [rbp - 0x30c], eax
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint32_t*)0x7fff001feb24 = 0x0;

    // 0x180d90a06: mov dword ptr [rbp - 0x310], eax
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint8_t*)0x7fff001feb20 = 0x0;
    *(uint32_t*)0x7fff001feb20 = 0x0;

    // 0x180d90b64: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v8557;

    // 0x180d90b89: mov byte ptr [rbp - 0x1f8], dil
    *(uint8_t*)0x7fff001fec38 = 0x0;

    // 0x180d90bb6: mov dword ptr [rbp - 0x138], ecx
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x180d90bce: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint64_t*)0x7fff001feb98 = v8783;

    // 0x180d90bf2: mov qword ptr [rbp - 0x150], rdi
    *(uint64_t*)0x7fff001fece0 = v8834;

    // 0x180d90c06: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d90c0c: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d90c16: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v8898;

    // 0x180d90c4f: mov qword ptr [rbp - 0x220], r11
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v8991;

    // 0x180d90c69: mov qword ptr [rbp - 0x290], rcx
    *(uint64_t*)0x7fff001feba0 = v9027;

    // 0x180d90c81: mov qword ptr [rbp - 0x208], rcx
    *(uint64_t*)0x7fff001fec28 = v9058;

    // 0x180d90c9d: cmp r13b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d90cb2: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d90cbd: test r8b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d90cd2: cmp al, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x180d90cdb: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d90cf1: test bl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d90d01: cmp bl, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d90d0a: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d90d11: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v9299;

    // 0x180d90d1f: test cl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d90d30: mov qword ptr [rbp - 0x3d8], rax
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v9361;

    // 0x180d90d45: mov dword ptr [rbp - 0x308], eax
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint8_t*)0x7fff001feb28 = 0x0;
    *(uint32_t*)0x7fff001feb28 = 0x0;

    // 0x180d90eb2: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9624;

    // 0x180d90ef5: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x180d91034: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10245;

    // 0x180d91058: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v10312;

    // 0x180d910de: cmp dl, 1
    *(bytes<0>*)<sym> = 0x3e;

    // 0x180d910f0: cmp dil, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d910f7: test al, 0x3f
    *(bytes<0>*)<sym> = 0x3f;

    // 0x180d9111b: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v10613;

    // 0x180d91189: mov dword ptr [rbp - 0x6c], ecx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x180d911c6: mov qword ptr [rbp - 0x288], rcx
    *(uint64_t*)0x7fff001feba8 = v10912;

    // 0x180d91212: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91227: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91232: test dil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91256: mov byte ptr [rbp - 0x77], r10b
    *(uint8_t*)0x7fff001fedb9 = 0x0;

    // 0x180d91260: cmp r10b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91271: cmp bl, r10b
    *(bytes<0>*)<sym> = 0x1;

    // 0x180d9127c: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91282: mov byte ptr [rbp - 0x76], r9b
    *(uint8_t*)0x7fff001fedba = 0x0;

    // 0x180d91290: test r11b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d912a1: cmp bl, r10b
    *(bytes<0>*)<sym> = 0x3c;

    // 0x180d912a7: mov dword ptr [rbp - 0x300], ecx
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint8_t*)0x7fff001feb30 = 0x0;
    *(uint32_t*)0x7fff001feb30 = 0x0;

    // 0x180d912be: mov qword ptr [rbp - 0x190], r14
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v11259;

    // 0x180d912ce: mov dword ptr [rbp - 0x304], eax
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint32_t*)0x7fff001feb2c = 0x0;

    // 0x180d91402: mov dword ptr [rbp - 0xd4], esi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x180d9143c: mov qword ptr [rbp - 0x2a0], rdx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v11803;

    // 0x180d91483: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91489: cmp sil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91499: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v11931;

    // 0x180d914c1: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v11989;

    // 0x180d914e6: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91500: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d9150b: test al, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d9151f: cmp dil, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x180d9152d: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91542: test bl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91552: cmp bl, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d9155b: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91562: mov qword ptr [rbp - 0x1f0], r10
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v12248;

    // 0x180d91575: test sil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91589: mov qword ptr [rbp - 0x3d0], rcx
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v12312;

    // 0x180d9159d: mov dword ptr [rbp - 0x2fc], ecx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint32_t*)0x7fff001feb34 = 0x0;

    // 0x180d91663: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v12572;

    // 0x180d91704: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v12592;

    // 0x180d91726: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180d9175b: cmp dil, byte ptr [rbp - 0x2a8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91768: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d9176e: mov qword ptr [rbp - 0x158], rsi
    *(uint64_t*)0x7fff001fecd8 = v12915;

    // 0x180d91798: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v12943;

    // 0x180d918fd: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v13363;

    // 0x180d91915: mov qword ptr [rbp - 0x2a8], rdi
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v13423;

    // 0x180d9199c: cmp bl, 1
    *(bytes<0>*)<sym> = 0x3e;

    // 0x180d919ae: cmp dil, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d919b5: test al, 0x3f
    *(bytes<0>*)<sym> = 0x3f;

    // 0x180d919d6: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x180d91a20: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v13873;

    // 0x180d91ab1: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v14073;

    // 0x180d91b5b: mov dword ptr [rbp - 0x278], r8d
    *(uint32_t*)0x7fff001febb8 = 0x0;

    // 0x180d91b66: mov qword ptr [rbp - 0x280], rsi
    *(uint64_t*)0x7fff001febb0 = v14333;

    // 0x180d91b8d: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91b98: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91bab: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v14439;

    // 0x180d91bce: mov qword ptr [rbp - 0x1d8], r10
    *(uint64_t*)0x7fff001fec58 = v14487;

    // 0x180d91bf2: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91c0c: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91c17: test bl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91c2c: cmp bl, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x180d91c36: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91c4a: test bl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91c5a: cmp bl, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91c63: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91c69: mov dword ptr [rbp - 0x1a0], edi
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x180d91c7a: test cl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91c8b: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v14804;

    // 0x180d91ca0: mov dword ptr [rbp - 0x2a0], eax
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint32_t*)0x7fff001feb90 = 0x0;

    // 0x180d91de0: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v15062;

    // 0x180d91e21: mov byte ptr [rbp - 0x6c], dl
    *(uint8_t*)0x7fff001fedc4 = 0x0;

    // 0x180d91e36: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v15351;

    // 0x180d91e4b: mov dword ptr [rbp - 0x258], ecx
    *(uint32_t*)0x7fff001febd8 = 0x0;

    // 0x180d91e7c: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91e81: cmp cl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91e91: mov qword ptr [rbp - 0x150], rdi
    *(uint64_t*)0x7fff001fece0 = v15500;

    // 0x180d91ed5: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91ee8: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91ef3: test dil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91f09: cmp cl, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x180d91f19: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91f2b: test r8b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91f3e: cmp r8b, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91f49: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91f50: mov qword ptr [rbp - 0x1e0], r9
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v15800;

    // 0x180d91f63: test sil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d91f74: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v15864;

    // 0x180d91f89: mov dword ptr [rbp - 0x298], eax
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint32_t*)0x7fff001feb98 = 0x0;

    // 0x180d920e7: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v16138;

    // 0x180d92113: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x180d9224a: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v16709;

    // 0x180d9226f: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v16769;

    // 0x180d92301: cmp al, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x180d9230f: cmp r13b, dl
    *(bytes<0>*)<sym> = 0x3c;

    // 0x180d92336: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v17073;

    // 0x180d923b5: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v17280;

    // 0x180d92477: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d92483: cmp edi, dword ptr [rbp - 0x210]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d924cb: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x1cc226ffb64edc4;

    // 0x180d924d2: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v17691;

    // 0x180d924e4: mov dword ptr [rsi + rdi], eax
    *(uint32_t*)0x7fff001feae0 = 0x0;

    // 0x180d924f5: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v17724;

    // 0x180d9252f: mov ecx, edi
    *(bytes<0>*)<sym> = t434;

    // 0x180d92531: and ecx, r8d
    *(bytes<0>*)<sym> = t435;

    // 0x180d92534: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = t436;
    *(uint8_t*)0x7fff001fedfa = t437;
    *(uint8_t*)0x7fff001fedf9 = t438;
    *(uint32_t*)0x7fff001fedf8 = v17783;

    // 0x180d92537: lea r11d, [rdx + rdi]
    *(bytes<0>*)<sym> = t434;

    // 0x180d9253b: and r11d, r8d
    *(bytes<0>*)<sym> = t439;

    // 0x180d9253e: lea r9d, [rdx + rdi]
    *(bytes<0>*)<sym> = t434;

    // 0x180d92542: add r9d, 0x18
    *(bytes<0>*)<sym> = t440;

    // 0x180d92546: and r9d, r8d
    *(bytes<0>*)<sym> = t441;

    // 0x180d9255c: mov ecx, eax
    *(bytes<0>*)<sym> = t442;

    // 0x180d9255e: and ecx, r8d
    *(bytes<0>*)<sym> = t443;

    // 0x180d92561: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = t444;
    *(uint8_t*)0x7fff001fee02 = t445;
    *(uint8_t*)0x7fff001fee01 = t446;
    *(uint32_t*)0x7fff001fee00 = v17859;

    // 0x180d9256d: cmp r10d, r11d
    *(bytes<0>*)<sym> = t447;

    // 0x180d92574: lea r10d, [r8 + rax]
    *(bytes<0>*)<sym> = t448;

    // 0x180d9257c: and r15d, r14d
    *(bytes<0>*)<sym> = t449;

    // 0x180d9257f: cmp r9d, r11d
    *(bytes<0>*)<sym> = t450;

    // 0x180d92582: adc esi, r10d
    *(bytes<0>*)<sym> = t451;

    // 0x180d9258f: and r11d, r14d
    *(bytes<0>*)<sym> = t452;

    // 0x180d9259d: cmp r11d, r15d
    *(bytes<0>*)<sym> = t453;

    // 0x180d925a3: cmp ebx, r15d
    *(bytes<0>*)<sym> = t454;

    // 0x180d925a9: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t449;

    // 0x180d925bd: movzx edx, r8b
    *(bytes<0>*)<sym> = t455;
    *(bytes<0>*)<sym> = t456;

    // 0x180d92601: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x6;
    *(uint64_t*)0x7fff001fede0 = v18069;

    // 0x180d92640: mov qword ptr [rbp - 0x148], r8
    *(uint64_t*)0x7fff001fece8 = v18141;

    // 0x180d92680: cmp r8, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d9269b: mov qword ptr [rbp - 0x1b8], r8
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x7f;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint64_t*)0x7fff001fec78 = v18273;

    // 0x180d926a6: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v18292;

    // 0x180d926aa: lea esi, [r15 + rdi]
    *(bytes<0>*)<sym> = t434;

    // 0x180d926b3: and esi, edx
    *(bytes<0>*)<sym> = t457;

    // 0x180d926b5: lea r11d, [r15 + rdi]
    *(bytes<0>*)<sym> = t434;

    // 0x180d926b9: add r11d, 0x18
    *(bytes<0>*)<sym> = t458;

    // 0x180d926c0: and r11d, edx
    *(bytes<0>*)<sym> = t459;

    // 0x180d926d1: cmp dword ptr [rbp - 0x38], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d926d9: add eax, ebx
    *(bytes<0>*)<sym> = t442;

    // 0x180d926dd: and edi, ecx
    *(bytes<0>*)<sym> = t460;

    // 0x180d926e1: cmp r11d, 0x18
    *(bytes<0>*)<sym> = t461;

    // 0x180d926e9: add eax, esi
    *(bytes<0>*)<sym> = t462;

    // 0x180d926fc: cmp dword ptr [rbp - 0x30], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d92702: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d9270f: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t463;

    // 0x180d92723: movzx eax, sil
    *(bytes<0>*)<sym> = t464;
    *(bytes<0>*)<sym> = t465;

    // 0x180d9277f: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t466;
    *(uint8_t*)0x7fff001fee06 = t467;
    *(uint8_t*)0x7fff001fee05 = t468;
    *(uint8_t*)0x7fff001fee04 = t469;
    *(uint8_t*)0x7fff001fee03 = t470;
    *(uint8_t*)0x7fff001fee02 = t471;
    *(uint8_t*)0x7fff001fee01 = t472;
    *(uint64_t*)0x7fff001fee00 = v18630;

    // 0x180d927a0: mov qword ptr [rbp - 0x3b8], r9
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v18583;

    // 0x180d927ad: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d927b5: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d927db: mov qword ptr [rbp - 0x1b0], r8
    *(uint64_t*)0x7fff001fec80 = v18792;

    // 0x180d927ea: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v18817;

    // 0x180d927ee: cmp r12b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d927f7: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d92805: cmp r13b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d92814: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d92823: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t473;
    *(uint8_t*)0x7fff001fedde = t474;
    *(uint8_t*)0x7fff001feddd = t475;
    *(uint8_t*)0x7fff001feddc = t476;
    *(uint8_t*)0x7fff001feddb = t477;
    *(uint8_t*)0x7fff001fedda = t478;
    *(uint8_t*)0x7fff001fedd9 = t479;
    *(uint64_t*)0x7fff001fedd8 = v18332;

    // 0x180d928c7: mov qword ptr [rbp - 0x3b0], rdx
    *(uint8_t*)0x7fff001fea87 = 0x6b;
    *(uint8_t*)0x7fff001fea86 = 0x10;
    *(uint8_t*)0x7fff001fea85 = 0xb2;
    *(uint8_t*)0x7fff001fea84 = 0x9;
    *(uint8_t*)0x7fff001fea83 = 0xce;
    *(uint8_t*)0x7fff001fea82 = 0xd6;
    *(uint8_t*)0x7fff001fea81 = 0x84;
    *(uint64_t*)0x7fff001fea80 = v19126;

    // 0x180d928de: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v19146;

    // 0x180d928f7: cmp rax, rcx
    *(bytes<0>*)<sym> = t480;

    // 0x180d92908: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v19197;

    // 0x180d9290f: mov r9d, edx
    *(bytes<0>*)<sym> = t481;

    // 0x180d92912: mov dword ptr [rbp - 0x1c0], edx
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint32_t*)0x7fff001fec70 = t481;

    // 0x180d9294e: mov ecx, edx
    *(bytes<0>*)<sym> = t482;

    // 0x180d92965: mov qword ptr [rbp - 0x250], rbx
    *(uint8_t*)0x7fff001febe7 = t483;
    *(uint8_t*)0x7fff001febe6 = t484;
    *(uint8_t*)0x7fff001febe5 = t485;
    *(uint8_t*)0x7fff001febe4 = t486;
    *(uint8_t*)0x7fff001febe3 = t487;
    *(uint8_t*)0x7fff001febe2 = t488;
    *(uint8_t*)0x7fff001febe1 = t489;
    *(uint64_t*)0x7fff001febe0 = v19174;

    // 0x180d92978: cmp r8, rax
    *(bytes<0>*)<sym> = t490;

    // 0x180d92981: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v19327;

    // 0x180d929b3: mov ecx, edx
    *(bytes<0>*)<sym> = t491;

    // 0x180d929bf: mov r13d, r15d
    *(bytes<0>*)<sym> = t492;

    // 0x180d929c2: and r13d, r9d
    *(bytes<0>*)<sym> = t493;

    // 0x180d929d2: cmp rdi, rax
    *(bytes<0>*)<sym> = t494;

    // 0x180d929dd: mov dword ptr [rbp - 0xcc], eax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = t495;
    *(uint32_t*)0x7fff001fed64 = t496;

    // 0x180d929e3: setne byte ptr [rbp - 0x75]
    *(uint8_t*)0x7fff001fedbb = t497;
    *(uint8_t*)0x7fff001fedbb = t497;

    // 0x180d929e7: and r13d, eax
    *(bytes<0>*)<sym> = t498;

    // 0x180d92a2f: mov qword ptr [rbp - 0x3a8], r12
    *(uint8_t*)0x7fff001fea8f = 0x80;
    *(uint8_t*)0x7fff001fea8e = 0xd2;
    *(uint8_t*)0x7fff001fea8d = 0x8c;
    *(uint8_t*)0x7fff001fea8c = 0xc6;
    *(uint8_t*)0x7fff001fea8b = 0x17;
    *(uint8_t*)0x7fff001fea8a = 0x37;
    *(uint8_t*)0x7fff001fea89 = 0x96;
    *(uint64_t*)0x7fff001fea88 = v19491;

    // 0x180d92a36: mov qword ptr [rcx + rax], r14
    *(uint64_t*)0x7fff001feae0 = v19500;

    // 0x180d92aa0: mov qword ptr [rbp - 0x398], rcx
    *(uint8_t*)0x7fff001fea9f = t499;
    *(uint8_t*)0x7fff001fea9e = t500;
    *(uint8_t*)0x7fff001fea9d = t501;
    *(uint8_t*)0x7fff001fea9c = t502;
    *(uint8_t*)0x7fff001fea9b = t503;
    *(uint8_t*)0x7fff001fea9a = t504;
    *(uint8_t*)0x7fff001fea99 = t505;
    *(uint64_t*)0x7fff001fea98 = v19628;

    // 0x180d92ad5: mov qword ptr [rbp - 0x390], rdi
    *(uint8_t*)0x7fff001feaa7 = t506;
    *(uint8_t*)0x7fff001feaa6 = t507;
    *(uint8_t*)0x7fff001feaa5 = t508;
    *(uint8_t*)0x7fff001feaa4 = t509;
    *(uint8_t*)0x7fff001feaa3 = t510;
    *(uint8_t*)0x7fff001feaa2 = t511;
    *(uint8_t*)0x7fff001feaa1 = t512;
    *(uint64_t*)0x7fff001feaa0 = v19690;

    // 0x180d92aeb: cmp rsi, rax
    *(bytes<0>*)<sym> = t513;

    // 0x180d92af4: cmp rsi, rdx
    *(bytes<0>*)<sym> = t514;

    // 0x180d92af7: sbb ecx, 0
    *(bytes<0>*)<sym> = t515;

    // 0x180d92b0b: mov qword ptr [rbp - 0x388], r14
    *(uint8_t*)0x7fff001feaaf = t516;
    *(uint8_t*)0x7fff001feaae = t517;
    *(uint8_t*)0x7fff001feaad = t518;
    *(uint8_t*)0x7fff001feaac = t519;
    *(uint8_t*)0x7fff001feaab = t520;
    *(uint8_t*)0x7fff001feaaa = t521;
    *(uint8_t*)0x7fff001feaa9 = t522;
    *(uint64_t*)0x7fff001feaa8 = v19781;

    // 0x180d92b74: mov qword ptr [rbp - 0x380], rcx
    *(uint8_t*)0x7fff001feab7 = t523;
    *(uint8_t*)0x7fff001feab6 = t524;
    *(uint8_t*)0x7fff001feab5 = t525;
    *(uint8_t*)0x7fff001feab4 = t526;
    *(uint8_t*)0x7fff001feab3 = t527;
    *(uint8_t*)0x7fff001feab2 = t528;
    *(uint8_t*)0x7fff001feab1 = t529;
    *(uint64_t*)0x7fff001feab0 = v19898;

    // 0x180d92ba8: mov qword ptr [rbp - 0x3a0], rdi
    *(uint8_t*)0x7fff001fea97 = 0x33;
    *(uint8_t*)0x7fff001fea96 = 0x15;
    *(uint8_t*)0x7fff001fea95 = 0x8;
    *(uint8_t*)0x7fff001fea94 = 0x5b;
    *(uint8_t*)0x7fff001fea93 = 0x78;
    *(uint8_t*)0x7fff001fea92 = 0xa4;
    *(uint8_t*)0x7fff001fea91 = 0xdb;
    *(uint64_t*)0x7fff001fea90 = v19964;

    // 0x180d92bc3: mov qword ptr [rbp - 0x378], rax
    *(uint8_t*)0x7fff001feabf = 0x95;
    *(uint8_t*)0x7fff001feabe = 0xd2;
    *(uint8_t*)0x7fff001feabd = 0xa3;
    *(uint8_t*)0x7fff001feabc = 0x66;
    *(uint8_t*)0x7fff001feabb = 0x7b;
    *(uint8_t*)0x7fff001feaba = 0x1f;
    *(uint8_t*)0x7fff001feab9 = 0x24;
    *(uint64_t*)0x7fff001feab8 = v19997;

    // 0x180d92c08: mov qword ptr [rbp - 0x370], rbx
    *(uint8_t*)0x7fff001feac7 = t530;
    *(uint8_t*)0x7fff001feac6 = t531;
    *(uint8_t*)0x7fff001feac5 = t532;
    *(uint8_t*)0x7fff001feac4 = t533;
    *(uint8_t*)0x7fff001feac3 = t534;
    *(uint8_t*)0x7fff001feac2 = t535;
    *(uint8_t*)0x7fff001feac1 = t536;
    *(uint64_t*)0x7fff001feac0 = v20070;

    // 0x180d92c22: mov qword ptr [rbp - 0x368], rdx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x7f;
    *(uint8_t*)0x7fff001feacc = 0xff;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x1f;
    *(uint8_t*)0x7fff001feac9 = 0xea;
    *(uint64_t*)0x7fff001feac8 = v20103;

    // 0x180d92c2d: mov qword ptr [rbp - 0x360], rsi
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v20122;

    // 0x180d92c37: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t537;
    *(uint8_t*)0x7fff001fedfe = t538;
    *(uint8_t*)0x7fff001fedfd = t539;
    *(uint8_t*)0x7fff001fedfc = t540;
    *(uint8_t*)0x7fff001fedfb = t541;
    *(uint8_t*)0x7fff001fedfa = t542;
    *(uint8_t*)0x7fff001fedf9 = t543;
    *(uint64_t*)0x7fff001fedf8 = v19446;

    // 0x180d92c48: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = t544;
    *(uint8_t*)0x7fff001febd6 = t545;
    *(uint8_t*)0x7fff001febd5 = t546;
    *(uint8_t*)0x7fff001febd4 = t547;
    *(uint8_t*)0x7fff001febd3 = t548;
    *(uint8_t*)0x7fff001febd2 = t549;
    *(uint8_t*)0x7fff001febd1 = t550;
    *(uint64_t*)0x7fff001febd0 = v20164;

    // 0x180d92c5a: mov qword ptr [rbp - 0x258], rsi
    *(uint8_t*)0x7fff001febdf = t551;
    *(uint8_t*)0x7fff001febde = t552;
    *(uint8_t*)0x7fff001febdd = t553;
    *(uint8_t*)0x7fff001febdc = t554;
    *(uint8_t*)0x7fff001febdb = t555;
    *(uint8_t*)0x7fff001febda = t556;
    *(uint8_t*)0x7fff001febd9 = t557;
    *(uint64_t*)0x7fff001febd8 = v20187;

    // 0x180d92c6e: mov qword ptr [rbp - 0x358], rsi
    *(uint8_t*)0x7fff001feadf = 0xc6;
    *(uint8_t*)0x7fff001feade = 0x38;
    *(uint8_t*)0x7fff001feadd = 0xbe;
    *(uint8_t*)0x7fff001feadc = 0xd1;
    *(uint8_t*)0x7fff001feadb = 0x82;
    *(uint8_t*)0x7fff001feada = 0x2a;
    *(uint8_t*)0x7fff001fead9 = 0x3d;
    *(uint64_t*)0x7fff001fead8 = v20204;

    // 0x180d92c84: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0xdb;
    *(uint8_t*)0x7fff001fec86 = 0x21;
    *(uint8_t*)0x7fff001fec85 = 0x2a;
    *(uint8_t*)0x7fff001fec84 = 0xa2;
    *(uint8_t*)0x7fff001fec83 = 0x88;
    *(uint8_t*)0x7fff001fec82 = 0xe1;
    *(uint8_t*)0x7fff001fec81 = 0x8b;
    *(uint64_t*)0x7fff001fec80 = v20231;

    // 0x180d92c8f: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0xff;
    *(uint8_t*)0x7fff001fec26 = 0xff;
    *(uint8_t*)0x7fff001fec25 = 0xff;
    *(uint8_t*)0x7fff001fec24 = 0xff;
    *(uint8_t*)0x7fff001fec23 = 0xff;
    *(uint8_t*)0x7fff001fec22 = 0xff;
    *(uint8_t*)0x7fff001fec21 = 0xff;
    *(uint64_t*)0x7fff001fec20 = v20250;

    // 0x180d92cba: mov qword ptr [rbp - 0x278], rdx
    *(uint8_t*)0x7fff001febbf = t558;
    *(uint8_t*)0x7fff001febbe = t559;
    *(uint8_t*)0x7fff001febbd = t560;
    *(uint8_t*)0x7fff001febbc = t561;
    *(uint8_t*)0x7fff001febbb = t562;
    *(uint8_t*)0x7fff001febba = t563;
    *(uint8_t*)0x7fff001febb9 = t564;
    *(uint64_t*)0x7fff001febb8 = v20300;

    // 0x180d92cc8: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = t565;
    *(uint8_t*)0x7fff001fecee = t566;
    *(uint8_t*)0x7fff001feced = t567;
    *(uint8_t*)0x7fff001fecec = t568;
    *(uint8_t*)0x7fff001feceb = t569;
    *(uint8_t*)0x7fff001fecea = t570;
    *(uint8_t*)0x7fff001fece9 = t571;
    *(uint64_t*)0x7fff001fece8 = v20327;

    // 0x180d92d41: mov qword ptr [rbp - 0x280], r8
    *(uint8_t*)0x7fff001febb7 = 0x81;
    *(uint8_t*)0x7fff001febb6 = 0xd0;
    *(uint8_t*)0x7fff001febb5 = 0xaa;
    *(uint8_t*)0x7fff001febb4 = 0x37;
    *(uint8_t*)0x7fff001febb3 = 0xcc;
    *(uint8_t*)0x7fff001febb2 = 0xd0;
    *(uint8_t*)0x7fff001febb1 = 0x1e;
    *(uint64_t*)0x7fff001febb0 = v20447;

    // 0x180d92d85: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v20519;

    // 0x180d92db4: mov ecx, ebx
    *(bytes<0>*)<sym> = t572;

    // 0x180d92db9: mov ecx, edx
    *(bytes<0>*)<sym> = t573;

    // 0x180d92de3: mov ecx, ebx
    *(bytes<0>*)<sym> = t572;

    // 0x180d92de8: mov ecx, edx
    *(bytes<0>*)<sym> = t574;

    // 0x180d92e02: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v20668;

    // 0x180d92e18: cmp rax, rcx
    *(bytes<0>*)<sym> = t575;

    // 0x180d92e1e: mov r11d, edx
    *(bytes<0>*)<sym> = t576;

    // 0x180d92e21: mov dword ptr [rbp - 0x19c], edx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = t577;
    *(uint32_t*)0x7fff001fec94 = t576;

    // 0x180d92e42: mov ecx, ebx
    *(bytes<0>*)<sym> = t572;

    // 0x180d92e67: cmp rsi, rax
    *(bytes<0>*)<sym> = t578;

    // 0x180d92e70: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v20801;

    // 0x180d92e92: mov ecx, ebx
    *(bytes<0>*)<sym> = t572;

    // 0x180d92ec0: cmp rsi, rax
    *(bytes<0>*)<sym> = t579;

    // 0x180d92ec6: mov dword ptr [rbp - 0x1b8], ecx
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint32_t*)0x7fff001fec78 = t580;

    // 0x180d92ee4: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t581;
    *(uint8_t*)0x7fff001fedce = t582;
    *(uint8_t*)0x7fff001fedcd = t583;
    *(uint8_t*)0x7fff001fedcc = t584;
    *(uint8_t*)0x7fff001fedcb = t585;
    *(uint8_t*)0x7fff001fedca = t586;
    *(uint8_t*)0x7fff001fedc9 = t587;
    *(uint64_t*)0x7fff001fedc8 = v20938;

    // 0x180d92eeb: mov ecx, ebx
    *(bytes<0>*)<sym> = t572;

    // 0x180d92f12: mov ecx, ebx
    *(bytes<0>*)<sym> = t572;

    // 0x180d92f7e: movzx r14d, r14b
    *(bytes<0>*)<sym> = t588;
    *(bytes<0>*)<sym> = t589;

    // 0x180d92f90: mov qword ptr [rbp - 0x208], r8
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v21142;

    // 0x180d92fa2: mov qword ptr [rbp - 0x268], r15
    *(uint8_t*)0x7fff001febcf = t590;
    *(uint8_t*)0x7fff001febce = t591;
    *(uint8_t*)0x7fff001febcd = t592;
    *(uint8_t*)0x7fff001febcc = t593;
    *(uint8_t*)0x7fff001febcb = t594;
    *(uint8_t*)0x7fff001febca = t595;
    *(uint8_t*)0x7fff001febc9 = t596;
    *(uint64_t*)0x7fff001febc8 = v21166;

    // 0x180d92fe5: and r14d, dword ptr [rbp - 0x1b8]
    *(bytes<0>*)<sym> = t597;

    // 0x180d92fec: mov qword ptr [rbp - 0x218], r14
    *(uint8_t*)0x7fff001fec1f = t598;
    *(uint8_t*)0x7fff001fec1e = t599;
    *(uint8_t*)0x7fff001fec1d = t600;
    *(uint8_t*)0x7fff001fec1c = t601;
    *(uint8_t*)0x7fff001fec1b = t602;
    *(uint8_t*)0x7fff001fec1a = t603;
    *(uint8_t*)0x7fff001fec19 = t604;
    *(uint64_t*)0x7fff001fec18 = v21237;

    // 0x180d93023: and r15d, dword ptr [rbp - 0x228]
    *(bytes<0>*)<sym> = t605;

    // 0x180d9302a: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t606;
    *(uint8_t*)0x7fff001fedfe = t607;
    *(uint8_t*)0x7fff001fedfd = t608;
    *(uint8_t*)0x7fff001fedfc = t609;
    *(uint8_t*)0x7fff001fedfb = t610;
    *(uint8_t*)0x7fff001fedfa = t611;
    *(uint8_t*)0x7fff001fedf9 = t612;
    *(uint64_t*)0x7fff001fedf8 = v21310;

    // 0x180d9307e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xe1e3dde106c987d;

    // 0x180d930cc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3d1eba9f7ddd8310;

    // 0x180d9311a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xcf62bee00f417459;

    // 0x180d93157: mov qword ptr [rbp - 0x250], r14
    *(uint8_t*)0x7fff001febe7 = 0x90;
    *(uint8_t*)0x7fff001febe6 = 0xd8;
    *(uint8_t*)0x7fff001febe5 = 0xf5;
    *(uint8_t*)0x7fff001febe4 = 0x71;
    *(uint8_t*)0x7fff001febe3 = 0x66;
    *(uint8_t*)0x7fff001febe2 = 0xf7;
    *(uint8_t*)0x7fff001febe1 = 0x55;
    *(uint64_t*)0x7fff001febe0 = v21667;

    // 0x180d93192: mov qword ptr [rbp - 0x3c8], rsi
    *(uint8_t*)0x7fff001fea6f = t613;
    *(uint8_t*)0x7fff001fea6e = t614;
    *(uint8_t*)0x7fff001fea6d = t615;
    *(uint8_t*)0x7fff001fea6c = t616;
    *(uint8_t*)0x7fff001fea6b = t617;
    *(uint8_t*)0x7fff001fea6a = t618;
    *(uint8_t*)0x7fff001fea69 = t619;
    *(uint64_t*)0x7fff001fea68 = v21750;

    // 0x180d931b1: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d931c0: cmp rsi, rcx
    *(bytes<0>*)<sym> = v21790;

    // 0x180d93221: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x76;
    *(uint8_t*)0x7fff001fedce = 0x3f;
    *(uint8_t*)0x7fff001fedcd = 0x6e;
    *(uint8_t*)0x7fff001fedcc = 0x4f;
    *(uint8_t*)0x7fff001fedcb = 0x26;
    *(uint8_t*)0x7fff001fedca = 0x52;
    *(uint8_t*)0x7fff001fedc9 = 0xab;
    *(uint64_t*)0x7fff001fedc8 = v21899;

    // 0x180d9327b: mov qword ptr [rbp - 0x2d8], rdx
    *(uint8_t*)0x7fff001feb5f = t620;
    *(uint8_t*)0x7fff001feb5e = t621;
    *(uint8_t*)0x7fff001feb5d = t622;
    *(uint8_t*)0x7fff001feb5c = t623;
    *(uint8_t*)0x7fff001feb5b = t624;
    *(uint8_t*)0x7fff001feb5a = t625;
    *(uint8_t*)0x7fff001feb59 = t626;
    *(uint64_t*)0x7fff001feb58 = v22042;

    // 0x180d932f5: mov qword ptr [rsi + rax], r14
    *(uint8_t*)0x7fff001feae7 = t627;
    *(uint8_t*)0x7fff001feae6 = t628;
    *(uint8_t*)0x7fff001feae5 = t629;
    *(uint8_t*)0x7fff001feae4 = t630;
    *(uint8_t*)0x7fff001feae3 = t631;
    *(uint8_t*)0x7fff001feae2 = t632;
    *(uint8_t*)0x7fff001feae1 = t633;
    *(uint64_t*)0x7fff001feae0 = v22162;

    // 0x180d9330e: mov qword ptr [r14 + rax], rsi
    *(uint8_t*)0x7fff001feae7 = 0x95;
    *(uint8_t*)0x7fff001feae6 = 0xd2;
    *(uint8_t*)0x7fff001feae5 = 0xa3;
    *(uint8_t*)0x7fff001feae4 = 0x66;
    *(uint8_t*)0x7fff001feae3 = 0x7b;
    *(uint8_t*)0x7fff001feae2 = 0x1f;
    *(uint8_t*)0x7fff001feae1 = 0x24;
    *(uint64_t*)0x7fff001feae0 = v22177;

    // 0x180d9333f: mov dword ptr [rbp - 0x58], r8d
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x180d93343: movzx eax, r11b
    *(bytes<0>*)<sym> = t634;
    *(bytes<0>*)<sym> = t635;

    // 0x180d93347: movzx r14d, bl
    *(bytes<0>*)<sym> = t636;
    *(bytes<0>*)<sym> = t637;

    // 0x180d9334b: and eax, r14d
    *(bytes<0>*)<sym> = t638;

    // 0x180d9334e: or eax, r8d
    *(bytes<0>*)<sym> = t639;

    // 0x180d93362: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = t640;
    *(uint8_t*)0x7fff001febee = t641;
    *(uint8_t*)0x7fff001febed = t642;
    *(uint8_t*)0x7fff001febec = t643;
    *(uint8_t*)0x7fff001febeb = t644;
    *(uint8_t*)0x7fff001febea = t645;
    *(uint8_t*)0x7fff001febe9 = t646;
    *(uint64_t*)0x7fff001febe8 = v22281;

    // 0x180d93370: mov qword ptr [rbp - 0x240], rdx
    *(uint8_t*)0x7fff001febf7 = t647;
    *(uint8_t*)0x7fff001febf6 = t648;
    *(uint8_t*)0x7fff001febf5 = t649;
    *(uint8_t*)0x7fff001febf4 = t650;
    *(uint8_t*)0x7fff001febf3 = t651;
    *(uint8_t*)0x7fff001febf2 = t652;
    *(uint8_t*)0x7fff001febf1 = t653;
    *(uint64_t*)0x7fff001febf0 = v22300;

    // 0x180d933d2: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = t654;
    *(uint8_t*)0x7fff001feb56 = t655;
    *(uint8_t*)0x7fff001feb55 = t656;
    *(uint8_t*)0x7fff001feb54 = t657;
    *(uint8_t*)0x7fff001feb53 = t658;
    *(uint8_t*)0x7fff001feb52 = t659;
    *(uint8_t*)0x7fff001feb51 = t660;
    *(uint64_t*)0x7fff001feb50 = v22412;

    // 0x180d9342b: mov qword ptr [rbp - 0x3c0], r13
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v21748;

    // 0x180d93439: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = t661;
    *(uint8_t*)0x7fff001feb4e = t662;
    *(uint8_t*)0x7fff001feb4d = t663;
    *(uint8_t*)0x7fff001feb4c = t664;
    *(uint8_t*)0x7fff001feb4b = t665;
    *(uint8_t*)0x7fff001feb4a = t666;
    *(uint8_t*)0x7fff001feb49 = t667;
    *(uint64_t*)0x7fff001feb48 = v22572;

    // 0x180d93470: movzx ecx, al
    *(bytes<0>*)<sym> = t668;
    *(bytes<0>*)<sym> = t669;

    // 0x180d93473: and ecx, r14d
    *(bytes<0>*)<sym> = t670;

    // 0x180d93486: mov qword ptr [rbp - 0x2c0], r9
    *(uint8_t*)0x7fff001feb77 = t671;
    *(uint8_t*)0x7fff001feb76 = t672;
    *(uint8_t*)0x7fff001feb75 = t673;
    *(uint8_t*)0x7fff001feb74 = t674;
    *(uint8_t*)0x7fff001feb73 = t675;
    *(uint8_t*)0x7fff001feb72 = t676;
    *(uint8_t*)0x7fff001feb71 = t677;
    *(uint64_t*)0x7fff001feb70 = v22680;

    // 0x180d934b8: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t678;
    *(uint8_t*)0x7fff001fecd6 = t679;
    *(uint8_t*)0x7fff001fecd5 = t680;
    *(uint8_t*)0x7fff001fecd4 = t681;
    *(uint8_t*)0x7fff001fecd3 = t682;
    *(uint8_t*)0x7fff001fecd2 = t683;
    *(uint8_t*)0x7fff001fecd1 = t684;
    *(uint64_t*)0x7fff001fecd0 = v22741;
```
