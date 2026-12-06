# Devirtualized pseudocode — chain driver_1403e8c62

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e8c62` |
| seed | `0xf0ec91c7b24468f3` |
| insns_emulated | `4000` |
| expected_insns | `10353` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14080f7ca` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3526 |
| raw mem_writes | 3342 |
| stmts after lifting | 6868 |
| constant-only writes before fold | 5080 |
| constant-only writes after fold  | 5080 |
| byte-stores coalesced | 338 |
| stmts killed by DCE | 3069 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0xff
   rcx = 0xd
   rdx = 0x0
   r12 = 0x51aec27a94ccd8cd
   r13 = 0xb652b6edc58b69ab
   rsp = 0x7fff001fe780
   rip = 0x14080f7cd
```

## CSE common sub-expressions

```
    t1 = (v18251 ^ v18247)
    t2 = (v18253 * v18247)
    t3 = (v18264 >> 0x3c)
    t4 = (v18273 >> 0x20)
    t5 = (v18275 >> (zext<64>(extract<7:0>(v18266)) & 0x3f))
    t6 = (v18291 ^ v18289)
    t7 = (v18293 * v18289)
    t8 = (v18304 >> 0x3c)
    t9 = (v18313 >> 0x20)
   t10 = (v18315 >> (zext<64>(extract<7:0>(v18306)) & 0x3f))
   t11 = (v18331 ^ v18329)
   t12 = (v18333 * v18329)
   t13 = (v18344 >> 0x3c)
   t14 = (v18353 >> 0x20)
   t15 = (v18355 >> (zext<64>(extract<7:0>(v18346)) & 0x3f))
   t16 = (v18249 ^ v18369)
   t17 = (v18371 * v18369)
   t18 = (v18382 >> 0x3c)
   t19 = (v18391 >> 0x20)
   t20 = (v18393 >> (zext<64>(extract<7:0>(v18384)) & 0x3f))
   t21 = (v18282 ^ v18260)
   t22 = (v18633 * v18640)
   t23 = (v18322 ^ v18300)
   t24 = (v18646 * v18653)
   t25 = (v18655 ^ v18642)
   t26 = (v18666 ^ v18659)
   t27 = (v18362 ^ v18340)
   t28 = (v18675 * v18682)
   t29 = (v18684 ^ v18642)
   t30 = (v18695 ^ v18688)
   t31 = (v18697 | v18668)
   t32 = (v18400 ^ v18378)
   t33 = (v18711 * v18718)
   t34 = (v18720 ^ v18642)
   t35 = (v18731 ^ v18724)
   t36 = (v18733 | v18704)
   t37 = concat(0x0, ((v18851 == 1) ? 0x1 : 0x0))
   t38 = (v18857 ^ v18855)
   t39 = (v18859 * v18855)
   t40 = (v18870 >> 0x3c)
   t41 = (v18879 >> 0x20)
   t42 = (v18881 >> (zext<64>(extract<7:0>(v18872)) & 0x3f))
   t43 = (v18899 ^ v18895)
   t44 = (v18901 * v18895)
   t45 = (v18912 >> 0x3c)
   t46 = (v18921 >> 0x20)
   t47 = (v18923 >> (zext<64>(extract<7:0>(v18914)) & 0x3f))
   t48 = (v18939 ^ v18937)
   t49 = (v18941 * v18937)
   t50 = (v18952 >> 0x3c)
   t51 = (v18961 >> 0x20)
   t52 = (v18963 >> (zext<64>(extract<7:0>(v18954)) & 0x3f))
   t53 = (v18888 ^ v18866)
   t54 = (v18977 * v18984)
   t55 = (v18986 ^ v18642)
   t56 = (v18997 - v17682)
   t57 = (v19018 - v18740)
   t58 = (v19026 - v18824)
   t59 = (v19042 + v19034)
   t60 = (v18930 ^ v18908)
   t61 = (v19052 * v18895)
   t62 = (v18970 ^ v18948)
   t63 = (v19063 * v18937)
   t64 = zext<?>(v19076)
   t65 = (v19044 * v19077)
   t66 = (v19070 ^ v19059)
   t67 = concat(extract<63:8>(v18948), ((v19114 == 1) ? 0x1 : 0x0))
   t68 = (v19120 ^ v19116)
   t69 = (v19128 * v19116)
   t70 = (v19139 >> 0x3c)
   t71 = (v19148 >> 0x20)
   t72 = (v19150 >> (zext<64>(extract<7:0>(v19141)) & 0x3f))
   t73 = (v19157 ^ v19135)
   t74 = (v19164 * v19116)
   t75 = (v19171 ^ v19059)
   t76 = concat(0x0, ((v19197 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v19201)
   t78 = (v19213 ^ v19211)
   t79 = (v19217 * v19211)
   t80 = (v19228 >> 0x3c)
   t81 = (v19237 >> 0x20)
   t82 = (v19239 >> (zext<64>(extract<7:0>(v19230)) & 0x3f))
   t83 = (v19246 ^ v19224)
   t84 = (v19253 * v19211)
   t85 = concat(extract<63:8>(v18948), (((v19114 == 1) ? 0x1 : 0x0) & ((v19197 == 1) ? 0x1 : 0x0)))
   t86 = concat(extract<63:8>(v18948), ((((v19114 == 1) ? 0x1 : 0x0) & ((v19197 == 1) ? 0x1 : 0x0)) & 0x1))
   t87 = (v19260 ^ v19059)
   t88 = concat(0x0, ((v19300 == 1) ? 0x1 : 0x0))
   t89 = (v19315 ^ v19311)
   t90 = (v19317 * v19311)
   t91 = (v19328 >> 0x3c)
   t92 = (v19337 >> 0x20)
   t93 = (v19339 >> (zext<64>(extract<7:0>(v19330)) & 0x3f))
   t94 = (v19355 ^ v19353)
   t95 = (v19357 * v19353)
   t96 = (v19368 >> 0x3c)
   t97 = (v19377 >> 0x20)
   t98 = (v19379 >> (zext<64>(extract<7:0>(v19370)) & 0x3f))
   t99 = (v19215 ^ v19393)
  t100 = (v19395 * v19393)
  t101 = (v19406 >> 0x3c)
  t102 = (v19415 >> 0x20)
  t103 = (v19417 >> (zext<64>(extract<7:0>(v19408)) & 0x3f))
  t104 = zext<?>(v19432)
  t105 = (v19459 ^ v19324)
  t106 = (v19461 * v19468)
  t107 = (v19470 ^ v19059)
  t108 = (v19474 - v17682)
  t109 = (v19500 - v18740)
  t110 = (v19508 - v19516)
  t111 = (v19518 - v19095)
  t112 = (v19545 + v19537)
  t113 = zext<?>(v19555)
  t114 = (v19547 * v19556)
  t115 = (v19516 + v19095)
  t116 = (v19602 + v19589)
  t117 = (v19604 + v19574)
  t118 = (v19620 - v19612)
  t119 = (v19386 ^ v19364)
  t120 = (v19630 * v19353)
  t121 = (v19424 ^ v19402)
  t122 = (v19641 * v19663)
  t123 = (v19637 ^ v19665)
  t124 = concat(extract<63:8>(v19589), ((v19684 == 1) ? 0x1 : 0x0))
  t125 = (v19688 ^ v19686)
  t126 = (v19696 * v19686)
  t127 = (v19707 >> 0x3c)
  t128 = (v19716 >> 0x20)
  t129 = (v19718 >> (zext<64>(extract<7:0>(v19709)) & 0x3f))
  t130 = (v19725 ^ v19703)
  t131 = (v19732 * v19686)
  t132 = (v19739 ^ v19665)
  t133 = concat(0x0, ((v19765 == 1) ? 0x1 : 0x0))
  t134 = (v19784 ^ v19782)
  t135 = (v19786 * v19782)
  t136 = (v19797 >> 0x3c)
  t137 = (v19806 >> 0x20)
  t138 = (v19808 >> (zext<64>(extract<7:0>(v19799)) & 0x3f))
  t139 = (v19815 ^ v19793)
  t140 = concat(extract<63:8>(v19589), (((v19684 == 1) ? 0x1 : 0x0) & ((v19765 == 1) ? 0x1 : 0x0)))
  t141 = concat(extract<63:8>(v19589), ((((v19684 == 1) ? 0x1 : 0x0) & ((v19765 == 1) ? 0x1 : 0x0)) & 0x1))
  t142 = (v19822 * v19782)
  t143 = (v19843 ^ v19665)
  t144 = concat(0x0, ((v19869 == 1) ? 0x1 : 0x0))
  t145 = (v19313 ^ v19880)
  t146 = (v19882 * v19880)
  t147 = (v19893 >> 0x3c)
  t148 = (v19902 >> 0x20)
  t149 = (v19904 >> (zext<64>(extract<7:0>(v19895)) & 0x3f))
  t150 = zext<?>(v20004)
  t151 = (v20024 ^ v19889)
  t152 = (v20026 * v20033)
  t153 = (v20035 ^ v19665)
  t154 = (v20039 - v20057)
  t155 = (v20067 - v18740)
  t156 = (v20075 - v18824)
  t157 = (v20083 - v19095)
  t158 = (v20091 - v20099)
  t159 = (v20101 - v20109)
  t160 = (v20119 + v20111)
  t161 = (v20139 + v19589)
  t162 = (v20147 + v20099)
  t163 = (v20155 + v20109)
  t164 = (v20173 + v20171)
  t165 = zext<?>(v20183)
  t166 = (v20121 * v20184)
  t167 = (v20175 + v20191)
  t168 = (v20264 - v20257)
  t169 = (v20266 - v20304)
  t170 = (v20368 | v18757)
  t171 = (v20370 | v19556)
  t172 = (v20312 * v20377)
  t173 = -(v20384)
  t174 = (v20409 - v20427)
  t175 = (v20417 + v20427)
  t176 = (v20431 * v20184)
  t177 = (v20439 + v20447)
  t178 = (v20470 - v19966)
  t179 = (v20472 - v20506)
  t180 = (v20522 * v20388)
  t181 = (v20545 - v20583)
  t182 = (v20567 - v20583)
  t183 = (v20575 + v20583)
  t184 = (v20595 - v20613)
  t185 = (v20603 + v20613)
  t186 = (v20617 * v20184)
  t187 = (v20625 + v20633)
  t188 = -(v20671)
  t189 = (v20691 - v20681)
  t190 = (v20681 + v20671)
  t191 = (v20699 * v20184)
  t192 = (v20726 + v20707)
  t193 = (v20749 * v20751)
  t194 = (v20753 * v20184)
  t195 = (v20757 + v20751)
  t196 = zext<?>(v20818)
  t197 = zext<?>(v20821)
  t198 = (v20829 >> 0x1a)
  t199 = concat(0x0, ((v20847 == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v20855)
  t201 = (v20864 << 0x1a)
  t202 = (v20822 | v20866)
  t203 = (v20671 >> 0x34)
  t204 = concat(0x0, ((v20899 == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v21126)
  t206 = zext<?>(v21134)
  t207 = (v21143 & v20873)
  t208 = (v21135 << 0x34)
  t209 = (v21145 | v21152)
  t210 = (v21206 - v21190)
  t211 = (v21208 * v20377)
  t212 = (v21198 + v21216)
  t213 = (v21216 + v21190)
  t214 = (v21236 | v19446)
  t215 = -(v21228)
  t216 = (v21256 * v21238)
  t217 = (v21264 + v21220)
  t218 = extract<63:56>(v2048)
  t219 = extract<55:48>(v2048)
  t220 = extract<47:40>(v2048)
  t221 = extract<39:32>(v2048)
  t222 = extract<31:24>(v2048)
  t223 = extract<23:16>(v2048)
  t224 = extract<15:8>(v2048)
  t225 = extract<63:56>(v2050)
  t226 = extract<55:48>(v2050)
  t227 = extract<47:40>(v2050)
  t228 = extract<39:32>(v2050)
  t229 = extract<31:24>(v2050)
  t230 = extract<23:16>(v2050)
  t231 = extract<15:8>(v2050)
  t232 = extract<63:56>(v2054)
  t233 = extract<55:48>(v2054)
  t234 = extract<47:40>(v2054)
  t235 = extract<39:32>(v2054)
  t236 = extract<31:24>(v2054)
  t237 = extract<23:16>(v2054)
  t238 = extract<15:8>(v2054)
  t239 = extract<63:56>(v2058)
  t240 = extract<55:48>(v2058)
  t241 = extract<47:40>(v2058)
  t242 = extract<39:32>(v2058)
  t243 = extract<31:24>(v2058)
  t244 = extract<23:16>(v2058)
  t245 = extract<15:8>(v2058)
  t246 = extract<63:56>(v2056)
  t247 = extract<55:48>(v2056)
  t248 = extract<47:40>(v2056)
  t249 = extract<39:32>(v2056)
  t250 = extract<31:24>(v2056)
  t251 = extract<23:16>(v2056)
  t252 = extract<15:8>(v2056)
  t253 = extract<63:56>(v2051)
  t254 = extract<55:48>(v2051)
  t255 = extract<47:40>(v2051)
  t256 = extract<39:32>(v2051)
  t257 = extract<31:24>(v2051)
  t258 = extract<23:16>(v2051)
  t259 = extract<15:8>(v2051)
  t260 = extract<63:56>(v2053)
  t261 = extract<55:48>(v2053)
  t262 = extract<47:40>(v2053)
  t263 = extract<39:32>(v2053)
  t264 = extract<31:24>(v2053)
  t265 = extract<23:16>(v2053)
  t266 = extract<15:8>(v2053)
  t267 = extract<63:56>(v2055)
  t268 = extract<55:48>(v2055)
  t269 = extract<47:40>(v2055)
  t270 = extract<39:32>(v2055)
  t271 = extract<31:24>(v2055)
  t272 = extract<23:16>(v2055)
  t273 = extract<15:8>(v2055)
  t274 = extract<63:56>(v2057)
  t275 = extract<55:48>(v2057)
  t276 = extract<47:40>(v2057)
  t277 = extract<39:32>(v2057)
  t278 = extract<31:24>(v2057)
  t279 = extract<23:16>(v2057)
  t280 = extract<15:8>(v2057)
  t281 = extract<63:56>(v2403)
  t282 = extract<55:48>(v2403)
  t283 = extract<47:40>(v2403)
  t284 = extract<39:32>(v2403)
  t285 = extract<31:24>(v2403)
  t286 = extract<23:16>(v2403)
  t287 = extract<15:8>(v2403)
  t288 = extract<63:56>(v2059)
  t289 = extract<55:48>(v2059)
  t290 = extract<47:40>(v2059)
  t291 = extract<39:32>(v2059)
  t292 = extract<31:24>(v2059)
  t293 = extract<23:16>(v2059)
  t294 = extract<15:8>(v2059)
  t295 = extract<63:56>(v2049)
  t296 = extract<55:48>(v2049)
  t297 = extract<47:40>(v2049)
  t298 = extract<39:32>(v2049)
  t299 = extract<31:24>(v2049)
  t300 = extract<23:16>(v2049)
  t301 = extract<15:8>(v2049)
  t302 = extract<63:56>(v3790)
  t303 = extract<55:48>(v3790)
  t304 = extract<47:40>(v3790)
  t305 = extract<39:32>(v3790)
  t306 = extract<31:24>(v3790)
  t307 = extract<23:16>(v3790)
  t308 = extract<15:8>(v3790)
  t309 = extract<63:56>(v3829)
  t310 = extract<55:48>(v3829)
  t311 = extract<47:40>(v3829)
  t312 = extract<39:32>(v3829)
  t313 = extract<31:24>(v3829)
  t314 = extract<23:16>(v3829)
  t315 = extract<15:8>(v3829)
  t316 = extract<63:56>(v3842)
  t317 = extract<55:48>(v3842)
  t318 = extract<47:40>(v3842)
  t319 = extract<39:32>(v3842)
  t320 = extract<31:24>(v3842)
  t321 = extract<23:16>(v3842)
  t322 = extract<15:8>(v3842)
  t323 = extract<63:56>(v3855)
  t324 = extract<55:48>(v3855)
  t325 = extract<47:40>(v3855)
  t326 = extract<39:32>(v3855)
  t327 = extract<31:24>(v3855)
  t328 = extract<23:16>(v3855)
  t329 = extract<15:8>(v3855)
  t330 = extract<63:56>(v3881)
  t331 = extract<55:48>(v3881)
  t332 = extract<47:40>(v3881)
  t333 = extract<39:32>(v3881)
  t334 = extract<31:24>(v3881)
  t335 = extract<23:16>(v3881)
  t336 = extract<15:8>(v3881)
  t337 = extract<63:56>(v3907)
  t338 = extract<55:48>(v3907)
  t339 = extract<47:40>(v3907)
  t340 = extract<39:32>(v3907)
  t341 = extract<31:24>(v3907)
  t342 = extract<23:16>(v3907)
  t343 = extract<15:8>(v3907)
  t344 = extract<63:56>(v3946)
  t345 = extract<55:48>(v3946)
  t346 = extract<47:40>(v3946)
  t347 = extract<39:32>(v3946)
  t348 = extract<31:24>(v3946)
  t349 = extract<23:16>(v3946)
  t350 = extract<15:8>(v3946)
  t351 = extract<63:56>(v3974)
  t352 = extract<55:48>(v3974)
  t353 = extract<47:40>(v3974)
  t354 = extract<39:32>(v3974)
  t355 = extract<31:24>(v3974)
  t356 = extract<23:16>(v3974)
  t357 = extract<15:8>(v3974)
  t358 = extract<63:56>(v4013)
  t359 = extract<55:48>(v4013)
  t360 = extract<47:40>(v4013)
  t361 = extract<39:32>(v4013)
  t362 = extract<31:24>(v4013)
  t363 = extract<23:16>(v4013)
  t364 = extract<15:8>(v4013)
  t365 = extract<63:56>(v18990)
  t366 = extract<55:48>(v18990)
  t367 = extract<47:40>(v18990)
  t368 = extract<39:32>(v18990)
  t369 = extract<31:24>(v18990)
  t370 = extract<23:16>(v18990)
  t371 = extract<15:8>(v18990)
  t372 = (extract<31:0>(v18853) & 0x1)
  t373 = extract<63:56>(v19077)
  t374 = extract<55:48>(v19077)
  t375 = extract<47:40>(v19077)
  t376 = extract<39:32>(v19077)
  t377 = extract<31:24>(v19076)
  t378 = extract<23:16>(v19076)
  t379 = extract<15:8>(v19076)
  t380 = (v19099 - v19106)
  t381 = (v19175 - v19182)
  t382 = extract<31:0>(v19199)
  t383 = (v19278 - v19285)
  t384 = extract<31:0>(v19302)
  t385 = ((((v19114 == 1) ? 0x1 : 0x0) & ((v19197 == 1) ? 0x1 : 0x0)) & 0x1)
  t386 = zext<?>(v19431)
  t387 = extract<63:56>(v19474)
  t388 = extract<55:48>(v19474)
  t389 = extract<47:40>(v19474)
  t390 = extract<39:32>(v19474)
  t391 = extract<31:24>(v19474)
  t392 = extract<23:16>(v19474)
  t393 = extract<15:8>(v19474)
  t394 = extract<63:56>(v19095)
  t395 = extract<55:48>(v19095)
  t396 = extract<47:40>(v19095)
  t397 = extract<39:32>(v19095)
  t398 = extract<31:24>(v19095)
  t399 = extract<23:16>(v19095)
  t400 = extract<15:8>(v19095)
  t401 = (v19432 & extract<31:0>(v19302))
  t402 = extract<63:56>(v19556)
  t403 = extract<55:48>(v19556)
  t404 = extract<47:40>(v19556)
  t405 = extract<39:32>(v19556)
  t406 = extract<31:24>(v19555)
  t407 = extract<23:16>(v19555)
  t408 = extract<15:8>(v19555)
  t409 = extract<63:56>(v19574)
  t410 = extract<55:48>(v19574)
  t411 = extract<47:40>(v19574)
  t412 = extract<39:32>(v19574)
  t413 = extract<31:24>(v19574)
  t414 = extract<23:16>(v19574)
  t415 = extract<15:8>(v19574)
  t416 = extract<63:56>(v19589)
  t417 = extract<55:48>(v19589)
  t418 = extract<47:40>(v19589)
  t419 = extract<39:32>(v19589)
  t420 = extract<31:24>(v19589)
  t421 = extract<23:16>(v19589)
  t422 = extract<15:8>(v19589)
  t423 = extract<63:56>(v19648)
  t424 = extract<55:48>(v19648)
  t425 = extract<47:40>(v19648)
  t426 = extract<39:32>(v19648)
  t427 = extract<31:24>(v19648)
  t428 = extract<23:16>(v19648)
  t429 = extract<15:8>(v19648)
  t430 = (v19669 - v19676)
  t431 = (v19743 - v19750)
  t432 = (v19847 - v19854)
  t433 = extract<31:0>(v19871)
  t434 = ((((v19684 == 1) ? 0x1 : 0x0) & ((v19765 == 1) ? 0x1 : 0x0)) & 0x1)
  t435 = zext<?>(v20003)
  t436 = extract<63:56>(v20039)
  t437 = extract<55:48>(v20039)
  t438 = extract<47:40>(v20039)
  t439 = extract<39:32>(v20039)
  t440 = extract<31:24>(v20039)
  t441 = extract<23:16>(v20039)
  t442 = extract<15:8>(v20039)
  t443 = (v20004 & extract<31:0>(v19871))
  t444 = extract<63:56>(v20195)
  t445 = extract<55:48>(v20195)
  t446 = extract<47:40>(v20195)
  t447 = extract<39:32>(v20195)
  t448 = extract<31:24>(v20195)
  t449 = extract<23:16>(v20195)
  t450 = extract<15:8>(v20195)
  t451 = extract<63:56>(v20377)
  t452 = extract<55:48>(v20377)
  t453 = extract<47:40>(v20377)
  t454 = extract<39:32>(v20377)
  t455 = extract<31:24>(v20377)
  t456 = extract<23:16>(v20377)
  t457 = extract<15:8>(v20377)
  t458 = extract<63:56>(v20451)
  t459 = extract<55:48>(v20451)
  t460 = extract<47:40>(v20451)
  t461 = extract<39:32>(v20451)
  t462 = extract<31:24>(v20451)
  t463 = extract<23:16>(v20451)
  t464 = extract<15:8>(v20451)
  t465 = extract<63:56>(v20637)
  t466 = extract<55:48>(v20637)
  t467 = extract<47:40>(v20637)
  t468 = extract<39:32>(v20637)
  t469 = extract<31:24>(v20637)
  t470 = extract<23:16>(v20637)
  t471 = extract<15:8>(v20637)
  t472 = extract<63:56>(v20184)
  t473 = extract<55:48>(v20184)
  t474 = extract<47:40>(v20184)
  t475 = extract<39:32>(v20184)
  t476 = extract<31:24>(v20183)
  t477 = extract<23:16>(v20183)
  t478 = extract<15:8>(v20183)
  t479 = extract<63:56>(v20730)
  t480 = extract<55:48>(v20730)
  t481 = extract<47:40>(v20730)
  t482 = extract<39:32>(v20730)
  t483 = extract<31:24>(v20730)
  t484 = extract<23:16>(v20730)
  t485 = extract<15:8>(v20730)
  t486 = extract<63:56>(v20761)
  t487 = extract<55:48>(v20761)
  t488 = extract<47:40>(v20761)
  t489 = extract<39:32>(v20761)
  t490 = extract<31:24>(v20761)
  t491 = extract<23:16>(v20761)
  t492 = extract<15:8>(v20761)
  t493 = extract<63:56>(v20782)
  t494 = extract<55:48>(v20782)
  t495 = extract<47:40>(v20782)
  t496 = extract<39:32>(v20782)
  t497 = extract<31:24>(v20782)
  t498 = extract<23:16>(v20782)
  t499 = extract<15:8>(v20782)
  t500 = extract<31:0>((v20671 + v20816))
  t501 = (v20818 & 0x3ffffff)
  t502 = (v20821 - 0x108)
  t503 = (extract<31:0>(v20831) + extract<31:0>(v20853))
  t504 = (v20855 & 0x3ffffff)
  t505 = (extract<31:0>(v20901) & extract<31:0>(v20853))
  t506 = (v21126 + extract<31:0>(v20880))
  t507 = extract<63:56>(v21238)
  t508 = extract<55:48>(v21238)
  t509 = extract<47:40>(v21238)
  t510 = extract<39:32>(v21238)
  t511 = extract<31:24>(v21238)
  t512 = extract<23:16>(v21238)
  t513 = extract<15:8>(v21238)
  t514 = extract<63:56>(v21268)
  t515 = extract<55:48>(v21268)
  t516 = extract<47:40>(v21268)
  t517 = extract<39:32>(v21268)
  t518 = extract<31:24>(v21268)
  t519 = extract<23:16>(v21268)
  t520 = extract<15:8>(v21268)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142122db2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14080b69d: mov rbp, rsp
    rbp = v2770;

    // 0x14080b6a0: sub rsp, 0x6b0
    rsp = 0x7fff001fe780;

    // 0x14080b6ac: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14080b6b4: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x14080b737: mov rax, r14
    rax = v2792;

    // 0x14080b74d: mov rdx, r10
    rdx = v3002;

    // 0x14080b76a: mov rcx, r10
    rcx = v3002;

    // 0x14080b784: mov rcx, r10
    rcx = v3002;

    // 0x14080b79f: mov rcx, r14
    rcx = v2792;

    // 0x14080b7b1: or rax, rcx
    rax = v3153;

    // 0x14080b7ce: or rax, rcx
    rax = v3169;

    // 0x14080b7d1: mov rcx, r10
    rcx = v3002;

    // 0x14080b7df: mov rdx, rcx
    rdx = v3194;

    // 0x14080b7e6: or rdx, rax
    rdx = v3185;

    // 0x14080b7e9: mov rcx, r10
    rcx = v3002;

    // 0x14080b7f0: mov rax, rcx
    rax = v3230;

    // 0x14080b7f3: mov r8, rcx
    r8 = v3230;

    // 0x14080b80e: or rdx, rax
    rdx = v3252;

    // 0x14080b81b: mov rsi, rdx
    rsi = v3268;

    // 0x14080b81e: mov r9, rdx
    r9 = v3268;

    // 0x14080b821: xor rsi, rax
    rsi = v3275;

    // 0x14080b828: mov rcx, rsi
    rcx = v3288;

    // 0x14080b82f: mov rdx, rsi
    rdx = v3288;

    // 0x14080b846: mov rdi, r9
    rdi = v3279;

    // 0x14080b849: mov r13, r9
    r13 = v3279;

    // 0x14080b853: xor rdi, rsi
    rdi = v3324;

    // 0x14080b85a: mov rcx, rdi
    rcx = v3348;

    // 0x14080b861: mov r9, rdi
    r9 = v3348;

    // 0x14080b876: mov rax, r11
    rax = v2937;

    // 0x14080b880: imul rax, rbx
    rax = v3392;

    // 0x14080b899: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2839;

    // 0x14080b8b1: imul rdi, rbx
    rdi = v3441;

    // 0x14080b8c5: mov rbx, rcx
    rbx = v3474;

    // 0x14080b8cf: mov rcx, r14
    rcx = v2792;

    // 0x14080b8dd: mov rcx, r10
    rcx = v3002;

    // 0x14080b8f0: mov rsi, r8
    rsi = v3239;

    // 0x14080b926: mov rsi, r13
    rsi = v3328;

    // 0x14080b929: xor rsi, rdx
    rsi = v3592;

    // 0x14080b930: mov rcx, rsi
    rcx = v3603;

    // 0x14080b937: mov r8, rsi
    r8 = v3603;

    // 0x14080b94b: mov r15, r9
    r15 = v3388;

    // 0x14080b97a: mov rsi, r13
    rsi = v3328;

    // 0x14080b97d: xor rsi, rdx
    rsi = v3691;

    // 0x14080b984: mov rcx, rsi
    rcx = v3702;

    // 0x14080b98b: mov r9, rsi
    r9 = v3702;

    // 0x14080b9b4: movups xmm0, xmmword ptr [r12 + 0xd8]
    zmm0 = 0x0;

    // 0x14080b9bd: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14080b9c8: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14080b9e9: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14080b9f5: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14080ba01: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14080ba10: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14080ba1f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14080ba2e: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14080ba3d: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x14080ba67: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14080ba8d: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14080baba: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14080bae7: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2876;

    // 0x14080bb00: mov rax, r14
    rax = v2792;

    // 0x14080bb11: mov rdx, r10
    rdx = v3002;

    // 0x14080bb25: mov rcx, r10
    rcx = v3002;

    // 0x14080bb46: mov rcx, r10
    rcx = v3002;

    // 0x14080bb5e: pshufd xmm2, xmm1, 0xee
    zmm2 = 0x0;

    // 0x14080bb67: mov rcx, r8
    rcx = v3972;

    // 0x14080bb73: mov rax, rsi
    rax = v4235;

    // 0x14080bb81: mov rcx, rdx
    rcx = v4256;

    // 0x14080bb8f: or r11, rcx
    r11 = v4271;

    // 0x14080bba1: mov r10, rsi
    r10 = v4235;

    // 0x14080bbda: or r11, rax
    r11 = v4394;

    // 0x14080bbe6: mov rax, rcx
    rax = v4427;

    // 0x14080bbe9: mov rdx, rcx
    rdx = v4427;

    // 0x14080bbfd: or r11, rax
    r11 = v4433;

    // 0x14080bc57: or r11, rax
    r11 = v4582;

    // 0x14080bc60: mov rax, qword ptr [rbp - 0x30]
    rax = v2796;

    // 0x14080bc96: or r11, rcx
    r11 = v4671;

    // 0x14080bcd3: or r11, rax
    r11 = v4762;

    // 0x14080bcd6: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3959;

    // 0x14080bd00: mov rcx, rdi
    rcx = v4821;

    // 0x14080bd14: or r11, rcx
    r11 = v4838;

    // 0x14080bd33: mov rdi, rsi
    rdi = v4235;

    // 0x14080bd3e: mov rdi, rdx
    rdi = v4802;

    // 0x14080bd69: or r11, rax
    r11 = v4969;

    // 0x14080bd76: mov r10, r11
    r10 = v4985;

    // 0x14080bd79: mov r15, r11
    r15 = v4985;

    // 0x14080bd7c: xor r10, rdi
    r10 = v4992;

    // 0x14080bd83: mov rcx, r10
    rcx = v5005;

    // 0x14080bd8a: mov rax, r10
    rax = v5005;

    // 0x14080bda1: mov r14, r11
    r14 = v4985;

    // 0x14080bda4: xor r14, r10
    r14 = v5041;

    // 0x14080bdab: mov rcx, r14
    rcx = v5052;

    // 0x14080bdb2: mov r9, r14
    r9 = v5052;

    // 0x14080bdca: mov r11, r9
    r11 = v5092;

    // 0x14080bdfa: mov rdi, r15
    rdi = v4996;

    // 0x14080bdfd: xor rdi, rax
    rdi = v5133;

    // 0x14080be04: mov rcx, rdi
    rcx = v5155;

    // 0x14080be0b: mov r10, rdi
    r10 = v5155;

    // 0x14080be4e: mov rdi, r15
    rdi = v4996;

    // 0x14080be51: xor rdi, rax
    rdi = v5248;

    // 0x14080be58: mov rcx, rdi
    rcx = v5259;

    // 0x14080be5f: mov r10, rdi
    r10 = v5259;

    // 0x14080be99: mov r13, r8
    r13 = v4785;

    // 0x14080be9c: mov rax, r8
    rax = v4785;

    // 0x14080beaa: mov r10, rsi
    r10 = v4235;

    // 0x14080beb1: mov rcx, rdx
    rcx = v4802;

    // 0x14080beca: mov rdi, rsi
    rdi = v4235;

    // 0x14080bed8: mov rdi, rdx
    rdi = v4802;

    // 0x14080bf03: mov rcx, r13
    rcx = v5347;

    // 0x14080bf17: mov r9, rsi
    r9 = v4235;

    // 0x14080bf1e: mov rdi, rdx
    rdi = v4802;

    // 0x14080bf47: mov r11, rsi
    r11 = v4235;

    // 0x14080bf55: mov r12, rdx
    r12 = v4802;

    // 0x14080bf92: mov r14, qword ptr [rbp - 0x40]
    r14 = v3972;

    // 0x14080bfe9: mov rax, r14
    rax = v5731;

    // 0x14080c011: mov rax, r14
    rax = v5731;

    // 0x14080c054: mov rcx, r8
    rcx = v6048;

    // 0x14080c062: or rbx, rcx
    rbx = v6063;

    // 0x14080c0ae: or rbx, rax
    rbx = v6183;

    // 0x14080c0b1: mov rcx, r13
    rcx = v5347;

    // 0x14080c0b8: mov rax, rdx
    rax = v4802;

    // 0x14080c0c4: mov rcx, rdi
    rcx = v6232;

    // 0x14080c0c7: mov r8, rdi
    r8 = v6232;

    // 0x14080c0e2: or rbx, rcx
    rbx = v6249;

    // 0x14080c0e5: mov r12, rsi
    r12 = v4235;

    // 0x14080c0f0: mov rcx, r14
    rcx = v5731;

    // 0x14080c0f8: mov r9, rdx
    r9 = v4802;

    // 0x14080c0ff: mov rdi, rsi
    rdi = v4235;

    // 0x14080c13d: or rbx, rax
    rbx = v6391;

    // 0x14080c148: mov rax, rcx
    rax = v6424;

    // 0x14080c14b: mov r8, rcx
    r8 = v6424;

    // 0x14080c166: or rbx, rax
    rbx = v6441;

    // 0x14080c1b8: or rbx, rax
    rbx = v6572;

    // 0x14080c1cc: mov rcx, r8
    rcx = v6621;

    // 0x14080c1e7: or rbx, rcx
    rbx = v6636;

    // 0x14080c21e: mov rcx, rbx
    rcx = v6652;

    // 0x14080c22e: or rcx, rax
    rcx = v6756;

    // 0x14080c23b: mov r8, rcx
    r8 = v6774;

    // 0x14080c23e: mov rbx, rcx
    rbx = v6774;

    // 0x14080c241: xor r8, r9
    r8 = v6781;

    // 0x14080c248: mov rcx, r8
    rcx = v6794;

    // 0x14080c24f: mov rax, r8
    rax = v6794;

    // 0x14080c266: mov r15, rbx
    r15 = v6785;

    // 0x14080c269: xor r15, r8
    r15 = v6830;

    // 0x14080c270: mov rcx, r15
    rcx = v6841;

    // 0x14080c277: mov rsi, r15
    rsi = v6841;

    // 0x14080c2bb: mov r8, rbx
    r8 = v6785;

    // 0x14080c2be: xor r8, rax
    r8 = v6922;

    // 0x14080c2c5: mov rcx, r8
    rcx = v6944;

    // 0x14080c2cc: mov r9, r8
    r9 = v6944;

    // 0x14080c309: mov r8, rbx
    r8 = v6785;

    // 0x14080c30c: xor r8, rax
    r8 = v7028;

    // 0x14080c313: mov rcx, r8
    rcx = v7039;

    // 0x14080c31a: mov r9, r8
    r9 = v7039;

    // 0x14080c349: mov rcx, r14
    rcx = v5731;

    // 0x14080c38a: mov rcx, r14
    rcx = v5731;

    // 0x14080c3c0: mov rdi, r13
    rdi = v5347;

    // 0x14080c3f8: mov rcx, rdx
    rcx = v4802;

    // 0x14080c40a: mov r8, rcx
    r8 = v7379;

    // 0x14080c42d: mov rdi, rdx
    rdi = v4802;

    // 0x14080c4ab: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2792;

    // 0x14080c4b8: mov r8, qword ptr [rbp - 0x178]
    r8 = v4054;

    // 0x14080c4ca: mov rcx, rsi
    rcx = v7680;

    // 0x14080c4d8: or r10, rcx
    r10 = v7695;

    // 0x14080c4e8: mov rbx, r8
    rbx = v7661;

    // 0x14080c518: or r10, rax
    r10 = v7810;

    // 0x14080c545: or r10, rsi
    r10 = v7859;

    // 0x14080c57b: or r10, rax
    r10 = v7946;

    // 0x14080c590: mov rcx, rsi
    rcx = v7997;

    // 0x14080c5ab: or r10, rcx
    r10 = v8012;

    // 0x14080c5c9: mov rdx, r12
    rdx = v8057;

    // 0x14080c5f1: or r10, rax
    r10 = v8139;

    // 0x14080c5fe: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4863;

    // 0x14080c623: or r10, rcx
    r10 = v8192;

    // 0x14080c64a: mov rcx, r10
    rcx = v8208;

    // 0x14080c65a: or rcx, rax
    rcx = v8272;

    // 0x14080c667: mov rdx, rcx
    rdx = v8290;

    // 0x14080c66a: mov rdi, rcx
    rdi = v8290;

    // 0x14080c66d: xor rdx, rax
    rdx = v8297;

    // 0x14080c674: mov rcx, rdx
    rcx = v8310;

    // 0x14080c67b: mov rsi, rdx
    rsi = v8310;

    // 0x14080c688: mov r10, rsi
    r10 = v8339;

    // 0x14080c695: mov rsi, rdi
    rsi = v8301;

    // 0x14080c698: mov rbx, rdi
    rbx = v8301;

    // 0x14080c69b: xor rsi, rdx
    rsi = v8348;

    // 0x14080c6a2: mov rcx, rsi
    rcx = v8361;

    // 0x14080c6a9: mov rdi, rsi
    rdi = v8361;

    // 0x14080c6e5: mov rdx, rbx
    rdx = v8352;

    // 0x14080c6e8: mov r13, rbx
    r13 = v8352;

    // 0x14080c6f2: xor rdx, rax
    rdx = v8440;

    // 0x14080c6f9: mov rcx, rdx
    rcx = v8464;

    // 0x14080c700: mov rsi, rdx
    rsi = v8464;

    // 0x14080c73f: mov rdx, r13
    rdx = v8444;

    // 0x14080c742: xor rdx, rax
    rdx = v8550;

    // 0x14080c749: mov rcx, rdx
    rcx = v8561;

    // 0x14080c750: mov rsi, rdx
    rsi = v8561;

    // 0x14080c79d: mov r13, qword ptr [rbp - 0xf0]
    r13 = v2956;

    // 0x14080c7a4: imul r13, rax
    r13 = v8677;

    // 0x14080c7a8: mov rcx, rax
    rcx = v8670;

    // 0x14080c7af: mov r11, qword ptr [rbp - 0x78]
    r11 = v2937;

    // 0x14080c7ba: mov rax, qword ptr [rbp - 8]
    rax = v2897;

    // 0x14080c7d2: imul rax, rcx
    rax = v8726;

    // 0x14080c7d6: mov r10, qword ptr [rbp - 0x80]
    r10 = v3441;

    // 0x14080c7e4: mov r12, qword ptr [rbp - 0x18]
    r12 = v3933;

    // 0x14080c7e8: mov rcx, r12
    rcx = v8756;

    // 0x14080c7f6: mov rdx, r12
    rdx = v8756;

    // 0x14080c806: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3920;

    // 0x14080c80d: mov rdx, rbx
    rdx = v8812;

    // 0x14080c827: mov rsi, r12
    rsi = v8756;

    // 0x14080c840: mov r14, r12
    r14 = v8756;

    // 0x14080c847: or r14, rcx
    r14 = v8891;

    // 0x14080c84a: mov rcx, r12
    rcx = v8756;

    // 0x14080c869: or r14, rcx
    r14 = v8934;

    // 0x14080c86c: mov rcx, rbx
    rcx = v8812;

    // 0x14080c881: or r14, rcx
    r14 = v8977;

    // 0x14080c884: mov rdx, r12
    rdx = v8756;

    // 0x14080c88b: mov rcx, rdx
    rcx = v9000;

    // 0x14080c88e: mov r9, rdx
    r9 = v9000;

    // 0x14080c89f: or r14, rcx
    r14 = v9022;

    // 0x14080c8ac: mov rdi, r14
    rdi = v9036;

    // 0x14080c8af: xor rdi, rsi
    rdi = v9043;

    // 0x14080c8b6: mov rcx, rdi
    rcx = v9054;

    // 0x14080c8bd: mov rdx, rdi
    rdx = v9054;

    // 0x14080c8d4: mov rdi, r14
    rdi = v9036;

    // 0x14080c8d7: mov r15, r14
    r15 = v9036;

    // 0x14080c8da: xor rdi, r8
    rdi = v9090;

    // 0x14080c8e1: mov rcx, rdi
    rcx = v9103;

    // 0x14080c8e8: mov r14, rdi
    r14 = v9103;

    // 0x14080c8f9: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2835;

    // 0x14080c900: imul r11, rcx
    r11 = v8698;

    // 0x14080c904: imul r10, rcx
    r10 = v8740;

    // 0x14080c92e: mov rcx, r12
    rcx = v8756;

    // 0x14080c93d: mov rcx, r9
    rcx = v9009;

    // 0x14080c971: mov r9, rsi
    r9 = v9277;

    // 0x14080c98c: mov rsi, r15
    rsi = v9094;

    // 0x14080c98f: xor rsi, rdx
    rsi = v9292;

    // 0x14080c996: mov rcx, rsi
    rcx = v9314;

    // 0x14080c99d: mov r8, rsi
    r8 = v9314;

    // 0x14080c9a4: shr r8, cl
    r8 = v9329;

    // 0x14080c9d0: mov rsi, rcx
    rsi = v9391;

    // 0x14080c9e4: mov rax, r15
    rax = v9094;

    // 0x14080c9e7: xor rax, r8
    rax = v9406;

    // 0x14080c9ee: mov rcx, rax
    rcx = v9417;

    // 0x14080c9f5: mov rdx, rax
    rdx = v9417;

    // 0x14080ca02: or rsi, r9
    rsi = v9279;

    // 0x14080ca05: mov rdi, rsi
    rdi = v9453;

    // 0x14080ca28: mov rdx, rcx
    rdx = v9501;

    // 0x14080ca32: mov rcx, rbx
    rcx = v8812;

    // 0x14080ca40: mov rax, rbx
    rax = v8812;

    // 0x14080ca43: mov r11, rbx
    r11 = v8812;

    // 0x14080ca65: mov rax, r12
    rax = v8756;

    // 0x14080ca99: mov r9, rsi
    r9 = v9669;

    // 0x14080ca9c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3816;

    // 0x14080caa3: mov rcx, r8
    rcx = v9678;

    // 0x14080cabb: mov rcx, r12
    rcx = v9697;

    // 0x14080cacf: mov rsi, rcx
    rsi = v9708;

    // 0x14080cad2: mov rcx, r10
    rcx = v9716;

    // 0x14080cad9: or r9, rcx
    r9 = v9733;

    // 0x14080cadc: pshufd xmm1, xmm1, 0xee
    zmm1 = 0x0;

    // 0x14080cae1: or rdi, rdx
    rdi = v9503;

    // 0x14080cae4: mov r15, rdi
    r15 = v9749;

    // 0x14080caec: mov rcx, r14
    rcx = v9758;

    // 0x14080cb0a: mov rdx, r14
    rdx = v9758;

    // 0x14080cb15: mov rdx, r12
    rdx = v9697;

    // 0x14080cb3f: or r9, rax
    r9 = v9872;

    // 0x14080cb64: mov rdx, rsi
    rdx = v9929;

    // 0x14080cb78: or r9, rdx
    r9 = v9946;

    // 0x14080cbc2: or r9, rax
    r9 = v10060;

    // 0x14080cbc5: mov rsi, r11
    rsi = v9538;

    // 0x14080cbcd: mov rdx, qword ptr [rbp - 0x58]
    rdx = v9264;

    // 0x14080cbde: mov rcx, r10
    rcx = v10115;

    // 0x14080cbe1: mov r11, r10
    r11 = v10115;

    // 0x14080cbfc: or r9, rcx
    r9 = v10132;

    // 0x14080cc06: mov rcx, rsi
    rcx = v10083;

    // 0x14080cc4b: or r9, rax
    r9 = v10261;

    // 0x14080cc4e: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3803;

    // 0x14080cc52: mov rcx, rsi
    rcx = v10284;

    // 0x14080cc5e: mov r10, r14
    r10 = v9758;

    // 0x14080cc76: mov r11, r10
    r11 = v10312;

    // 0x14080cc79: mov r10, rbx
    r10 = v10320;

    // 0x14080cc8d: or r9, r10
    r9 = v10337;

    // 0x14080cc9e: mov r10, r14
    r10 = v9758;

    // 0x14080cca1: mov r13, r14
    r13 = v9758;

    // 0x14080cccc: or r9, rax
    r9 = v10432;

    // 0x14080ccd9: mov r10, r9
    r10 = v10448;

    // 0x14080ccdc: xor r10, rax
    r10 = v10455;

    // 0x14080cce3: mov rcx, r10
    rcx = v10466;

    // 0x14080ccea: mov rdi, r10
    rdi = v10466;

    // 0x14080cd01: mov r10, r9
    r10 = v10448;

    // 0x14080cd04: xor r10, rbx
    r10 = v10502;

    // 0x14080cd0b: mov rcx, r10
    rcx = v10513;

    // 0x14080cd12: mov r11, r10
    r11 = v10513;

    // 0x14080cd3c: mov rbx, rcx
    rbx = v10581;

    // 0x14080cd57: mov r10, r9
    r10 = v10448;

    // 0x14080cd5a: xor r10, rax
    r10 = v10596;

    // 0x14080cd61: mov rcx, r10
    rcx = v10618;

    // 0x14080cd68: mov r11, r10
    r11 = v10618;

    // 0x14080cd79: or r15, rbx
    r15 = v10583;

    // 0x14080cda2: mov r11, r9
    r11 = v10448;

    // 0x14080cda5: xor r11, r10
    r11 = v10702;

    // 0x14080cdac: mov rcx, r11
    rcx = v10713;

    // 0x14080cdb3: mov rbx, r11
    rbx = v10713;

    // 0x14080cddc: or rcx, rax
    rcx = v10700;

    // 0x14080cde6: or r15, rcx
    r15 = v10774;

    // 0x14080ce2b: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3816;

    // 0x14080ce45: mov r9, rsi
    r9 = v10964;

    // 0x14080ce52: mov r10, rcx
    r10 = v10981;

    // 0x14080ceb7: mov rcx, r15
    rcx = v10935;

    // 0x14080cebe: mov rax, r12
    rax = v9697;

    // 0x14080cecc: mov r11, rdx
    r11 = v11172;

    // 0x14080cee4: mov rcx, r13
    rcx = v10387;

    // 0x14080ceef: mov rsi, r15
    rsi = v10935;

    // 0x14080cef6: mov rdx, r13
    rdx = v10387;

    // 0x14080cef9: mov r8, r13
    r8 = v10387;

    // 0x14080cf00: mov r10, r12
    r10 = v9697;

    // 0x14080cf35: mov r9, qword ptr [rbp - 0x68]
    r9 = v3803;

    // 0x14080cf39: mov rsi, r9
    rsi = v11354;

    // 0x14080cf40: mov rax, r13
    rax = v10387;

    // 0x14080cf51: mov r11, r10
    r11 = v11382;

    // 0x14080cf6d: mov rsi, r9
    rsi = v11354;

    // 0x14080cf70: mov rdi, r9
    rdi = v11354;

    // 0x14080cf77: mov r10, r13
    r10 = v10387;

    // 0x14080cfaf: mov rsi, r15
    rsi = v10935;

    // 0x14080cfc3: mov rsi, r12
    rsi = v9697;

    // 0x14080cfe1: mov r10, rsi
    r10 = v11602;

    // 0x14080cff6: or r14, r11
    r14 = v11622;

    // 0x14080cff9: mov rsi, r12
    rsi = v9697;

    // 0x14080d02b: or r14, rax
    r14 = v11692;

    // 0x14080d03c: mov r13, qword ptr [rbp - 0x58]
    r13 = v9264;

    // 0x14080d06d: or r14, r11
    r14 = v11763;

    // 0x14080d0a1: or r14, rax
    r14 = v11842;

    // 0x14080d0a4: mov r10, rdi
    r10 = v11439;

    // 0x14080d0a7: mov rax, rdi
    rax = v11439;

    // 0x14080d0b3: mov rax, rsi
    rax = v11895;

    // 0x14080d0ce: or r14, rax
    r14 = v11910;

    // 0x14080d0d6: mov rax, r10
    rax = v11876;

    // 0x14080d10b: or r14, rax
    r14 = v12023;

    // 0x14080d10e: mov rcx, r15
    rcx = v10935;

    // 0x14080d11a: mov rdx, r12
    rdx = v9697;

    // 0x14080d130: mov rsi, rdx
    rsi = v12072;

    // 0x14080d133: mov rdx, r10
    rdx = v12080;

    // 0x14080d147: or r14, rdx
    r14 = v12097;

    // 0x14080d158: mov rdx, r8
    rdx = v11247;

    // 0x14080d176: mov rcx, r14
    rcx = v12113;

    // 0x14080d186: or rcx, rax
    rcx = v12190;

    // 0x14080d193: mov rdx, rcx
    rdx = v12208;

    // 0x14080d196: mov rbx, rcx
    rbx = v12208;

    // 0x14080d199: xor rdx, rax
    rdx = v12215;

    // 0x14080d1a0: mov rcx, rdx
    rcx = v12228;

    // 0x14080d1a7: mov rsi, rdx
    rsi = v12228;

    // 0x14080d1b4: mov r11, rsi
    r11 = v12257;

    // 0x14080d1c1: mov rsi, rbx
    rsi = v12219;

    // 0x14080d1c4: xor rsi, rdx
    rsi = v12266;

    // 0x14080d1cb: mov rcx, rsi
    rcx = v12277;

    // 0x14080d1d2: mov r10, rsi
    r10 = v12277;

    // 0x14080d214: mov rdx, rbx
    rdx = v12219;

    // 0x14080d217: xor rdx, rax
    rdx = v12358;

    // 0x14080d21e: mov rcx, rdx
    rcx = v12380;

    // 0x14080d225: mov rsi, rdx
    rsi = v12380;

    // 0x14080d260: mov rdx, rbx
    rdx = v12219;

    // 0x14080d263: xor rdx, rax
    rdx = v12468;

    // 0x14080d26a: mov rcx, rdx
    rcx = v12479;

    // 0x14080d271: mov rsi, rdx
    rsi = v12479;

    // 0x14080d2ed: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3920;

    // 0x14080d379: mov rsi, r8
    rsi = v11247;

    // 0x14080d3c2: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3803;

    // 0x14080d3c6: mov rax, rbx
    rax = v13038;

    // 0x14080d3cd: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v9762;

    // 0x14080d3f2: mov rax, rdx
    rax = v13049;

    // 0x14080d3f9: mov rdx, rax
    rdx = v13107;

    // 0x14080d3fc: mov rax, rbx
    rax = v13038;

    // 0x14080d3ff: mov r15, rbx
    r15 = v13038;

    // 0x14080d44e: or rcx, r8
    rcx = v13252;

    // 0x14080d482: or rcx, rax
    rcx = v13325;

    // 0x14080d491: mov rax, rsi
    rax = v13365;

    // 0x14080d4ac: or rcx, rax
    rcx = v13380;

    // 0x14080d4ed: or rcx, rax
    rcx = v13493;

    // 0x14080d532: or rcx, rsi
    rcx = v13582;

    // 0x14080d551: mov rsi, rdx
    rsi = v13646;

    // 0x14080d56c: or rcx, rsi
    rcx = v13667;

    // 0x14080d56f: mov r12, qword ptr [rbp - 0x70]
    r12 = v11247;

    // 0x14080d57d: mov rdx, r9
    rdx = v13713;

    // 0x14080d598: or rcx, rdx
    rcx = v13728;

    // 0x14080d5b6: mov rax, rdx
    rax = v13799;

    // 0x14080d5b9: mov r10, rdx
    r10 = v13799;

    // 0x14080d5d4: or rcx, rax
    rcx = v13816;

    // 0x14080d5e1: mov rsi, rcx
    rsi = v13832;

    // 0x14080d5e4: mov r14, rcx
    r14 = v13832;

    // 0x14080d5e7: xor rsi, rdx
    rsi = v13839;

    // 0x14080d5ee: mov rcx, rsi
    rcx = v13852;

    // 0x14080d5f5: mov rax, rsi
    rax = v13852;

    // 0x14080d609: mov r8, r14
    r8 = v13843;

    // 0x14080d60c: mov r15, r14
    r15 = v13843;

    // 0x14080d60f: xor r8, rdi
    r8 = v13881;

    // 0x14080d616: mov rcx, r8
    rcx = v13894;

    // 0x14080d61d: mov r14, r8
    r14 = v13894;

    // 0x14080d638: mov r8, r14
    r8 = v13941;

    // 0x14080d64d: mov rdi, rdx
    rdi = v13971;

    // 0x14080d661: mov r14, r15
    r14 = v13885;

    // 0x14080d66b: mov rdx, r15
    rdx = v13885;

    // 0x14080d66e: xor rdx, rax
    rdx = v13986;

    // 0x14080d675: mov rcx, rdx
    rcx = v14010;

    // 0x14080d67c: mov rsi, rdx
    rsi = v14010;

    // 0x14080d690: mov r15, r8
    r15 = v13952;

    // 0x14080d6ac: mov r8, rcx
    r8 = v14087;

    // 0x14080d6c0: mov rdx, r14
    rdx = v13988;

    // 0x14080d6c3: xor rdx, rax
    rdx = v14102;

    // 0x14080d6ca: mov rcx, rdx
    rcx = v14113;

    // 0x14080d6d1: mov rsi, rdx
    rsi = v14113;

    // 0x14080d701: mov rcx, qword ptr [rbp - 0x60]
    rcx = v10792;

    // 0x14080d705: or rcx, rdi
    rcx = v13973;

    // 0x14080d708: or r8, rax
    r8 = v14172;

    // 0x14080d70f: or rcx, r8
    rcx = v14194;

    // 0x14080d712: or rcx, qword ptr [rbp - 0x138]
    rcx = v12345;

    // 0x14080d719: mov rax, qword ptr [rbp - 0x48]
    rax = v12455;

    // 0x14080d71d: or rax, qword ptr [rbp - 0x3a8]
    rax = v12543;

    // 0x14080d728: or rcx, rax
    rcx = v14228;

    // 0x14080d72f: mov rax, rcx
    rax = v14246;

    // 0x14080d732: or rax, qword ptr [rbp - 0x50]
    rax = v8670;

    // 0x14080d736: mov rdx, qword ptr [rbp - 0x168]
    rdx = v9175;

    // 0x14080d73d: mov rcx, qword ptr [rbp - 8]
    rcx = v2897;

    // 0x14080d744: imul rax, rcx
    rax = v14277;

    // 0x14080d74f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9155;

    // 0x14080d75d: imul rdx, qword ptr [rbp - 0x98]
    rdx = v14297;

    // 0x14080d786: mov rax, qword ptr [rbp - 0x190]
    rax = v9633;

    // 0x14080d790: mov rcx, qword ptr [rbp - 0x108]
    rcx = v9000;

    // 0x14080d7af: mov rax, qword ptr [rbp - 0x130]
    rax = v9540;

    // 0x14080d7ba: or rcx, rax
    rcx = v14422;

    // 0x14080d7bd: mov rax, qword ptr [rbp - 0x198]
    rax = v8787;

    // 0x14080d7d5: or rcx, rax
    rcx = v14438;

    // 0x14080d7d8: mov r11, qword ptr [rbp - 0x40]
    r11 = v8760;

    // 0x14080d7e0: or r11, rcx
    r11 = v14454;

    // 0x14080d7e3: mov rax, qword ptr [rbp - 0x170]
    rax = v9196;

    // 0x14080d7f5: mov rdx, rbx
    rdx = v13735;

    // 0x14080d7fb: or r11, rax
    r11 = v14490;

    // 0x14080d808: mov rbx, r11
    rbx = v14506;

    // 0x14080d80b: xor rbx, rax
    rbx = v14513;

    // 0x14080d819: mov rcx, rbx
    rcx = v14524;

    // 0x14080d838: mov rbx, r11
    rbx = v14506;

    // 0x14080d83b: xor rbx, rax
    rbx = v14573;

    // 0x14080d849: mov rcx, rbx
    rcx = v14584;

    // 0x14080d868: mov rbx, r11
    rbx = v14506;

    // 0x14080d86b: xor rbx, rax
    rbx = v14633;

    // 0x14080d879: mov rcx, rbx
    rcx = v14644;

    // 0x14080d898: xor r11, rax
    r11 = v14693;

    // 0x14080d8a6: mov rcx, r11
    rcx = v14702;

    // 0x14080d8bb: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3933;

    // 0x14080d8c2: mov rax, qword ptr [rbp - 0x208]
    rax = v8959;

    // 0x14080d8da: mov rax, qword ptr [rbp - 0xa0]
    rax = v8916;

    // 0x14080d8ef: mov rax, qword ptr [rbp - 0x200]
    rax = v9518;

    // 0x14080d903: add rbx, qword ptr [rbp - 0x290]
    rbx = v11622;

    // 0x14080d917: add rbx, qword ptr [rbp - 0x278]
    rbx = v11692;

    // 0x14080d925: mov rdi, rsi
    rdi = v14445;

    // 0x14080d928: or rbx, r9
    rbx = v14862;

    // 0x14080d92b: mov rax, r10
    rax = v13803;

    // 0x14080d93f: or rbx, rax
    rbx = v14887;

    // 0x14080d942: mov rax, qword ptr [rbp - 0x378]
    rax = v13365;

    // 0x14080d95a: or rbx, rax
    rbx = v14912;

    // 0x14080d95d: mov rax, qword ptr [rbp - 0xd8]
    rax = v13480;

    // 0x14080d975: or rbx, rax
    rbx = v14937;

    // 0x14080d978: mov rax, qword ptr [rbp - 0x1d8]
    rax = v11895;

    // 0x14080d986: or rbx, rax
    rbx = v14962;

    // 0x14080d989: mov rax, qword ptr [rbp - 0xe8]
    rax = v12010;

    // 0x14080d994: mov r14, r12
    r14 = v13823;

    // 0x14080d99a: or rbx, rax
    rbx = v14985;

    // 0x14080d9a7: mov r15, rbx
    r15 = v15001;

    // 0x14080d9aa: xor r15, rax
    r15 = v15008;

    // 0x14080d9b8: mov rcx, r15
    rcx = v15019;

    // 0x14080d9d7: mov r15, rbx
    r15 = v15001;

    // 0x14080d9da: xor r15, rax
    r15 = v15068;

    // 0x14080d9e8: mov rcx, r15
    rcx = v15079;

    // 0x14080da07: mov r15, rbx
    r15 = v15001;

    // 0x14080da0a: xor r15, rax
    r15 = v15128;

    // 0x14080da18: mov rcx, r15
    rcx = v15139;

    // 0x14080da37: xor rbx, rax
    rbx = v15188;

    // 0x14080da3e: mov rcx, rbx
    rcx = v15197;

    // 0x14080da45: mov rax, rbx
    rax = v15197;

    // 0x14080da56: mov rax, qword ptr [rbp - 0x388]
    rax = v10248;

    // 0x14080da70: mov r15, qword ptr [rbp - 0x180]
    r15 = v9929;

    // 0x14080da82: mov rax, qword ptr [rbp - 0x3e8]
    rax = v10047;

    // 0x14080daa5: mov rcx, qword ptr [rbp - 0x380]
    rcx = v12080;

    // 0x14080dab4: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v12177;

    // 0x14080dac9: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v10320;

    // 0x14080dad8: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v10419;

    // 0x14080daff: or rax, rcx
    rax = v15432;

    // 0x14080db17: or rax, rcx
    rax = v15459;

    // 0x14080db1d: add rax, qword ptr [rbp - 0x270]
    rax = v11763;

    // 0x14080db27: add rax, qword ptr [rbp - 0x268]
    rax = v11842;

    // 0x14080db31: add rax, qword ptr [rbp - 0x4c8]
    rax = v13582;

    // 0x14080db3b: add rax, qword ptr [rbp - 0x4c0]
    rax = v13667;

    // 0x14080db42: mov rcx, qword ptr [rbp - 0x148]
    rcx = v10964;

    // 0x14080db50: or rax, rcx
    rax = v15542;

    // 0x14080db53: mov rcx, qword ptr [rbp - 0x3c8]
    rcx = v11088;

    // 0x14080db61: or rax, rcx
    rax = v15565;

    // 0x14080db6e: mov r11, rax
    r11 = v15579;

    // 0x14080db71: xor r11, rcx
    r11 = v15586;

    // 0x14080db7f: mov rcx, r11
    rcx = v15597;

    // 0x14080db97: mov r10, rax
    r10 = v15579;

    // 0x14080db9a: xor r10, rcx
    r10 = v15635;

    // 0x14080dba8: mov rcx, r10
    rcx = v15646;

    // 0x14080dbc0: mov r12, rax
    r12 = v15579;

    // 0x14080dbc3: xor r12, rcx
    r12 = v15684;

    // 0x14080dbca: mov rcx, r12
    rcx = v15695;

    // 0x14080dbd1: mov r14, r12
    r14 = v15695;

    // 0x14080dbe5: xor rax, rcx
    rax = v15724;

    // 0x14080dbec: mov rcx, rax
    rcx = v15733;

    // 0x14080dbf3: mov r8, rax
    r8 = v15733;

    // 0x14080dc07: mov rdx, qword ptr [rbp - 0x38]
    rdx = v14327;

    // 0x14080dc19: mov r9, qword ptr [rbp - 0x30]
    r9 = v2796;

    // 0x14080dc20: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2794;

    // 0x14080dc27: mov rcx, r15
    rcx = v15796;

    // 0x14080dc55: mov rcx, qword ptr [rbp - 8]
    rcx = v2897;

    // 0x14080dc7f: lea rsi, [rdi + rcx]
    rsi = v15841;

    // 0x14080dc93: imul rcx, qword ptr [rbp - 0x50]
    rcx = v15904;

    // 0x14080dc98: mov r13, qword ptr [rbp - 0x10]
    r13 = v2839;

    // 0x14080dcbf: imul r13, qword ptr [rbp - 0x98]
    r13 = v15936;

    // 0x14080dcdd: add rdi, qword ptr [rbp - 8]
    rdi = v15991;

    // 0x14080dce7: mov r13, qword ptr [rbp - 0xd0]
    r13 = v14363;

    // 0x14080dcee: imul rsi, r13
    rsi = v15983;

    // 0x14080dd2b: mov rcx, qword ptr [rbp - 0x168]
    rcx = v14555;

    // 0x14080dd47: mov rsi, qword ptr [rbp - 0x4b0]
    rsi = v14615;

    // 0x14080dd66: mov rdx, rcx
    rdx = v16137;

    // 0x14080dd76: mov rdx, qword ptr [rbp - 0x4a0]
    rdx = v14675;

    // 0x14080dd95: mov rdi, rdx
    rdi = v16170;

    // 0x14080dda5: or rdx, rcx
    rdx = v16148;

    // 0x14080dda8: mov rcx, qword ptr [rbp - 0x490]
    rcx = v14733;

    // 0x14080ddc7: mov rsi, rcx
    rsi = v16210;

    // 0x14080ddd7: or rcx, rdx
    rcx = v16188;

    // 0x14080ddda: mov rdx, qword ptr [rbp - 0x480]
    rdx = v15050;

    // 0x14080ddf6: mov rdi, qword ptr [rbp - 0x470]
    rdi = v15110;

    // 0x14080de15: mov rsi, rdx
    rsi = v16265;

    // 0x14080de25: or rdx, rcx
    rdx = v16228;

    // 0x14080de28: mov rcx, qword ptr [rbp - 0x460]
    rcx = v15170;

    // 0x14080de47: mov rsi, rcx
    rsi = v16305;

    // 0x14080de57: mov rsi, qword ptr [rbp - 0x458]
    rsi = v15219;

    // 0x14080de7f: or rbx, rcx
    rbx = v16316;

    // 0x14080de82: or rbx, rdx
    rbx = v16283;

    // 0x14080def4: mov r14, qword ptr [rbp - 0x38]
    r14 = v15820;

    // 0x14080def8: imul r14, r13
    r14 = v16459;

    // 0x14080df31: mov rdi, qword ptr [rbp - 0x188]
    rdi = v9716;

    // 0x14080df4c: mov rax, qword ptr [rbp - 0x3f8]
    rax = v9859;

    // 0x14080dfb1: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v11382;

    // 0x14080dfbc: or rax, rcx
    rax = v16690;

    // 0x14080dfcc: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v11510;

    // 0x14080dfd7: or rax, rcx
    rax = v16715;

    // 0x14080dfda: mov rcx, qword ptr [rbp - 0x390]
    rcx = v11172;

    // 0x14080dff2: or rax, rcx
    rax = v16731;

    // 0x14080e002: mov rcx, qword ptr [rbp - 0x78]
    rcx = v11318;

    // 0x14080e00a: or rax, rcx
    rax = v16765;

    // 0x14080e00d: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v13059;

    // 0x14080e025: or rax, rcx
    rax = v16781;

    // 0x14080e035: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v13180;

    // 0x14080e040: or rax, rcx
    rax = v16815;

    // 0x14080e043: mov rcx, qword ptr [rbp - 0x398]
    rcx = v13239;

    // 0x14080e05b: or rax, rcx
    rax = v16831;

    // 0x14080e06b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v13312;

    // 0x14080e073: or rax, rcx
    rax = v16865;

    // 0x14080e080: mov r11, rax
    r11 = v16872;

    // 0x14080e083: xor r11, r8
    r11 = v16879;

    // 0x14080e08a: mov rcx, r11
    rcx = v16890;

    // 0x14080e091: mov rdx, r11
    rdx = v16890;

    // 0x14080e0a5: mov r10, rax
    r10 = v16872;

    // 0x14080e0a8: xor r10, rdi
    r10 = v16919;

    // 0x14080e0af: mov rcx, r10
    rcx = v16930;

    // 0x14080e0b6: mov r12, r10
    r12 = v16930;

    // 0x14080e0de: or r8, rbx
    r8 = v16361;

    // 0x14080e0eb: mov r10, rax
    r10 = v16872;

    // 0x14080e0ee: xor r10, rdi
    r10 = v17004;

    // 0x14080e0f5: mov rcx, r10
    rcx = v17015;

    // 0x14080e0fc: mov r11, r10
    r11 = v17015;

    // 0x14080e127: xor rax, r10
    rax = v17071;

    // 0x14080e12e: mov rcx, rax
    rcx = v17080;

    // 0x14080e135: mov r11, rax
    r11 = v17080;

    // 0x14080e156: or rax, rdi
    rax = v17064;

    // 0x14080e159: or rax, r8
    rax = v16997;

    // 0x14080e15c: or rax, r9
    rax = v16403;

    // 0x14080e161: or rax, r15
    rax = v16432;

    // 0x14080e169: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8670;

    // 0x14080e16f: imul rsi, qword ptr [rbp - 0x10]
    rsi = v16088;

    // 0x14080e17e: mov r8, qword ptr [rbp - 0x30]
    r8 = v2796;

    // 0x14080e1a9: imul rdx, qword ptr [rbp - 0x98]
    rdx = v17237;

    // 0x14080e1c4: mov r9, rsi
    r9 = v17267;

    // 0x14080e1fb: imul rsi, rdi
    rsi = v17324;

    // 0x14080e236: mov rdi, rcx
    rdi = v17389;

    // 0x14080e239: imul rdx, r13
    rdx = v17363;

    // 0x14080e247: mov r8, qword ptr [rbp - 0x1f8]
    r8 = v9094;

    // 0x14080e24e: xor r8, rsi
    r8 = v17403;

    // 0x14080e255: mov rcx, r8
    rcx = v17414;

    // 0x14080e25c: mov rax, r8
    rax = v17414;

    // 0x14080e288: mov rdi, qword ptr [rbp - 0x2a8]
    rdi = v10448;

    // 0x14080e28f: xor rdi, rsi
    rdi = v17480;

    // 0x14080e296: mov rcx, rdi
    rcx = v17491;

    // 0x14080e29d: mov rdx, rdi
    rdx = v17491;

    // 0x14080e2b8: mov r8, qword ptr [rbp - 0x298]
    r8 = v12219;

    // 0x14080e2bf: xor r8, rdi
    r8 = v17531;

    // 0x14080e2c6: mov rcx, r8
    rcx = v17542;

    // 0x14080e2cd: mov rsi, r8
    rsi = v17542;

    // 0x14080e2f6: mov r8, qword ptr [rbp - 0x260]
    r8 = v13885;

    // 0x14080e2fd: xor r8, rdi
    r8 = v17596;

    // 0x14080e304: mov rcx, r8
    rcx = v17607;

    // 0x14080e30b: mov r11, r8
    r11 = v17607;

    // 0x14080e335: mov rbx, r11
    rbx = v17682;

    // 0x14080e346: mov r11, qword ptr [rbp - 0x178]
    r11 = v4054;

    // 0x14080e34d: mov rsi, r11
    rsi = v17705;

    // 0x14080e350: xor rsi, rdx
    rsi = v17703;

    // 0x14080e357: mov rcx, rsi
    rcx = v17716;

    // 0x14080e35e: mov rax, rsi
    rax = v17716;

    // 0x14080e375: mov rdi, r11
    rdi = v17705;

    // 0x14080e378: xor rdi, rsi
    rdi = v17752;

    // 0x14080e37f: mov rcx, rdi
    rcx = v17763;

    // 0x14080e386: mov r8, rdi
    r8 = v17763;

    // 0x14080e39b: imul r9, r13
    r9 = v17275;

    // 0x14080e3cc: mov r8, rdx
    r8 = v17867;

    // 0x14080e3e0: mov rsi, r11
    rsi = v17705;

    // 0x14080e3e3: xor rsi, rdx
    rsi = v17882;

    // 0x14080e3ea: mov rcx, rsi
    rcx = v17893;

    // 0x14080e3f1: mov rdi, rsi
    rdi = v17893;

    // 0x14080e425: mov rdi, r11
    rdi = v17705;

    // 0x14080e428: xor rdi, rdx
    rdi = v17956;

    // 0x14080e42f: mov rcx, rdi
    rcx = v17967;

    // 0x14080e436: mov rsi, rdi
    rsi = v17967;

    // 0x14080e471: mov r9, qword ptr [rbp - 0x90]
    r9 = v3279;

    // 0x14080e478: xor r9, rcx
    r9 = v18049;

    // 0x14080e486: mov rcx, r9
    rcx = v18060;

    // 0x14080e49e: mov r15, qword ptr [rbp - 0xc0]
    r15 = v4996;

    // 0x14080e4a5: xor r15, rcx
    r15 = v18098;

    // 0x14080e4b3: mov rcx, r15
    rcx = v18109;

    // 0x14080e4cb: mov r11, qword ptr [rbp - 0xb8]
    r11 = v6785;

    // 0x14080e4d2: xor r11, rcx
    r11 = v18147;

    // 0x14080e4e0: mov rcx, r11
    rcx = v18158;

    // 0x14080e4fb: mov r14, qword ptr [rbp - 0x88]
    r14 = v8352;

    // 0x14080e502: xor r14, rcx
    r14 = v18198;

    // 0x14080e510: mov rcx, r14
    rcx = v18209;

    // 0x14080e528: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3842;

    // 0x14080e52f: mov r13, rsi
    r13 = v18249;

    // 0x14080e532: xor r13, rcx
    r13 = t1;

    // 0x14080e535: imul r13, rcx
    r13 = t2;

    // 0x14080e539: mov rcx, r13
    rcx = v18260;

    // 0x14080e53c: shr rcx, 0x3c
    rcx = t3;

    // 0x14080e540: mov r12, r13
    r12 = v18260;

    // 0x14080e543: shr r12, 0x20
    r12 = t4;

    // 0x14080e547: shr r12, cl
    r12 = t5;

    // 0x14080e554: mov r10, rsi
    r10 = v18249;

    // 0x14080e557: xor r10, rcx
    r10 = t6;

    // 0x14080e55a: imul r10, rcx
    r10 = t7;

    // 0x14080e55e: mov rcx, r10
    rcx = v18300;

    // 0x14080e561: shr rcx, 0x3c
    rcx = t8;

    // 0x14080e565: mov rdi, r10
    rdi = v18300;

    // 0x14080e568: shr rdi, 0x20
    rdi = t9;

    // 0x14080e56c: shr rdi, cl
    rdi = t10;

    // 0x14080e579: mov r8, rsi
    r8 = v18249;

    // 0x14080e57c: xor r8, rax
    r8 = t11;

    // 0x14080e57f: imul r8, rax
    r8 = t12;

    // 0x14080e583: mov rcx, r8
    rcx = v18340;

    // 0x14080e586: shr rcx, 0x3c
    rcx = t13;

    // 0x14080e58a: mov rdx, r8
    rdx = v18340;

    // 0x14080e58d: shr rdx, 0x20
    rdx = t14;

    // 0x14080e591: shr rdx, cl
    rdx = t15;

    // 0x14080e59e: xor rsi, rax
    rsi = t16;

    // 0x14080e5a1: imul rsi, rax
    rsi = t17;

    // 0x14080e5a5: mov rcx, rsi
    rcx = v18378;

    // 0x14080e5a8: shr rcx, 0x3c
    rcx = t18;

    // 0x14080e5ac: mov rax, rsi
    rax = v18378;

    // 0x14080e5af: shr rax, 0x20
    rax = t19;

    // 0x14080e5b3: shr rax, cl
    rax = t20;

    // 0x14080e5bc: or rbx, qword ptr [rbp - 0x158]
    rbx = v9453;

    // 0x14080e5c3: or rbx, qword ptr [rbp - 0x230]
    rbx = v9501;

    // 0x14080e5ca: or rbx, qword ptr [rbp - 0x228]
    rbx = v10581;

    // 0x14080e5d1: or rbx, qword ptr [rbp - 0x220]
    rbx = v10774;

    // 0x14080e5d8: or rbx, qword ptr [rbp - 0x120]
    rbx = v13971;

    // 0x14080e5df: or rbx, qword ptr [rbp - 0x68]
    rbx = v14194;

    // 0x14080e5e3: or rbx, qword ptr [rbp - 0x138]
    rbx = v12345;

    // 0x14080e5ea: or rbx, qword ptr [rbp - 0x58]
    rbx = v14228;

    // 0x14080e671: mov r11, qword ptr [rbp - 8]
    r11 = v17682;

    // 0x14080e67b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v17824;

    // 0x14080e683: sub r9, rcx
    r9 = v18599;

    // 0x14080e686: mov r14, rcx
    r14 = v18609;

    // 0x14080e696: xor r12, r13
    r12 = t21;

    // 0x14080e6a3: imul r12, rcx
    r12 = t22;

    // 0x14080e6a7: xor rdi, r10
    rdi = t23;

    // 0x14080e6b4: imul rdi, rcx
    rdi = t24;

    // 0x14080e6b8: xor rdi, r12
    rdi = t25;

    // 0x14080e6c5: xor rcx, rdi
    rcx = t26;

    // 0x14080e6c8: xor rdx, r8
    rdx = t27;

    // 0x14080e6d5: imul rdx, rdi
    rdx = t28;

    // 0x14080e6d9: xor rdx, r12
    rdx = t29;

    // 0x14080e6e6: xor rdi, rdx
    rdi = t30;

    // 0x14080e6e9: or rdi, rcx
    rdi = t31;

    // 0x14080e6ec: xor rax, rsi
    rax = t32;

    // 0x14080e6f9: imul rax, rcx
    rax = t33;

    // 0x14080e6fd: xor rax, r12
    rax = t34;

    // 0x14080e70a: xor rcx, rax
    rcx = t35;

    // 0x14080e70d: imul rbx, qword ptr [rbp - 0x50]
    rbx = v18625;

    // 0x14080e716: mov rax, qword ptr [rbp - 0x30]
    rax = v2796;

    // 0x14080e727: lea rdx, [r14 + rbx]
    rdx = v18740;

    // 0x14080e732: mov r13, r14
    r13 = v18621;

    // 0x14080e74e: imul r9, rax
    r9 = v18816;

    // 0x14080e758: or rcx, rdi
    rcx = t36;

    // 0x14080e75b: sete al
    rax = t37;

    // 0x14080e768: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3842;

    // 0x14080e76f: xor rsi, rcx
    rsi = t38;

    // 0x14080e772: imul rsi, rcx
    rsi = t39;

    // 0x14080e776: mov rcx, rsi
    rcx = v18866;

    // 0x14080e779: shr rcx, 0x3c
    rcx = t40;

    // 0x14080e77d: mov r8, rsi
    r8 = v18866;

    // 0x14080e780: shr r8, 0x20
    r8 = t41;

    // 0x14080e784: shr r8, cl
    r8 = t42;

    // 0x14080e791: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3974;

    // 0x14080e798: mov r10, rdi
    r10 = v18897;

    // 0x14080e79b: xor r10, rdx
    r10 = t43;

    // 0x14080e79e: imul r10, rdx
    r10 = t44;

    // 0x14080e7a2: mov rcx, r10
    rcx = v18908;

    // 0x14080e7a5: shr rcx, 0x3c
    rcx = t45;

    // 0x14080e7a9: mov r15, r10
    r15 = v18908;

    // 0x14080e7ac: shr r15, 0x20
    r15 = t46;

    // 0x14080e7b0: shr r15, cl
    r15 = t47;

    // 0x14080e7bd: mov rbx, rdi
    rbx = v18897;

    // 0x14080e7c0: xor rbx, r11
    rbx = t48;

    // 0x14080e7c3: imul rbx, r11
    rbx = t49;

    // 0x14080e7c7: mov rcx, rbx
    rcx = v18948;

    // 0x14080e7ca: shr rcx, 0x3c
    rcx = t50;

    // 0x14080e7ce: mov r14, rbx
    r14 = v18948;

    // 0x14080e7d1: shr r14, 0x20
    r14 = t51;

    // 0x14080e7d5: shr r14, cl
    r14 = t52;

    // 0x14080e7d8: xor r8, rsi
    r8 = t53;

    // 0x14080e7e5: imul r8, rcx
    r8 = t54;

    // 0x14080e7e9: xor r8, r12
    r8 = t55;

    // 0x14080e7ec: mov rcx, r8
    rcx = v18990;

    // 0x14080e7f6: sub rcx, qword ptr [rbp - 8]
    rcx = t56;

    // 0x14080e7fa: sub rcx, r13
    rcx = v19010;

    // 0x14080e7fd: sub rcx, qword ptr [rbp - 0x60]
    rcx = t57;

    // 0x14080e801: sub rcx, r9
    rcx = t58;

    // 0x14080e80e: add r9, rcx
    r9 = t59;

    // 0x14080e811: xor r15, r10
    r15 = t60;

    // 0x14080e814: imul r15, rdx
    r15 = t61;

    // 0x14080e818: xor r14, rbx
    r14 = t62;

    // 0x14080e81b: imul r14, r11
    r14 = t63;

    // 0x14080e81f: mov r10, qword ptr [rbp - 0x98]
    r10 = v2835;

    // 0x14080e826: and eax, r10d
    rax = t64;

    // 0x14080e830: imul r9, rax
    r9 = t65;

    // 0x14080e834: xor r14, r15
    r14 = t66;

    // 0x14080e84e: mov rax, rdi
    rax = v18897;

    // 0x14080e851: mov rsi, rdi
    rsi = v18897;

    // 0x14080e854: sete bl
    rbx = t67;

    // 0x14080e85d: xor rsi, rdx
    rsi = t68;

    // 0x14080e860: imul rsi, rdx
    rsi = t69;

    // 0x14080e864: mov rcx, rsi
    rcx = v19135;

    // 0x14080e867: shr rcx, 0x3c
    rcx = t70;

    // 0x14080e86b: mov rdi, rsi
    rdi = v19135;

    // 0x14080e86e: shr rdi, 0x20
    rdi = t71;

    // 0x14080e872: shr rdi, cl
    rdi = t72;

    // 0x14080e875: xor rdi, rsi
    rdi = t73;

    // 0x14080e878: imul rdi, rdx
    rdi = t74;

    // 0x14080e87c: xor rdi, r15
    rdi = t75;

    // 0x14080e88e: sete dl
    rdx = t76;

    // 0x14080e891: mov r8d, edx
    r8 = t77;

    // 0x14080e8a4: mov rsi, rax
    rsi = v19118;

    // 0x14080e8a7: mov r11, rax
    r11 = v19118;

    // 0x14080e8aa: xor rsi, rdx
    rsi = t78;

    // 0x14080e8ad: imul rsi, rdx
    rsi = t79;

    // 0x14080e8b1: mov rcx, rsi
    rcx = v19224;

    // 0x14080e8b4: shr rcx, 0x3c
    rcx = t80;

    // 0x14080e8b8: mov rdi, rsi
    rdi = v19224;

    // 0x14080e8bb: shr rdi, 0x20
    rdi = t81;

    // 0x14080e8bf: shr rdi, cl
    rdi = t82;

    // 0x14080e8c2: xor rdi, rsi
    rdi = t83;

    // 0x14080e8c5: imul rdi, rdx
    rdi = t84;

    // 0x14080e8c9: and bl, r8b
    rbx = t85;

    // 0x14080e8cc: and bl, r10b
    rbx = t86;

    // 0x14080e8cf: xor rdi, r15
    rdi = t87;

    // 0x14080e8e1: sete al
    rax = t88;

    // 0x14080e8f4: mov r10, r11
    r10 = v19215;

    // 0x14080e8f7: mov rsi, r11
    rsi = v19215;

    // 0x14080e8fa: xor rsi, rcx
    rsi = t89;

    // 0x14080e8fd: imul rsi, rcx
    rsi = t90;

    // 0x14080e901: mov rcx, rsi
    rcx = v19324;

    // 0x14080e904: shr rcx, 0x3c
    rcx = t91;

    // 0x14080e908: mov r13, rsi
    r13 = v19324;

    // 0x14080e90b: shr r13, 0x20
    r13 = t92;

    // 0x14080e90f: shr r13, cl
    r13 = t93;

    // 0x14080e91c: mov r12, r11
    r12 = v19215;

    // 0x14080e91f: xor r12, r8
    r12 = t94;

    // 0x14080e922: imul r12, r8
    r12 = t95;

    // 0x14080e926: mov rcx, r12
    rcx = v19364;

    // 0x14080e929: shr rcx, 0x3c
    rcx = t96;

    // 0x14080e92d: mov rdi, r12
    rdi = v19364;

    // 0x14080e930: shr rdi, 0x20
    rdi = t97;

    // 0x14080e934: shr rdi, cl
    rdi = t98;

    // 0x14080e941: xor r11, rcx
    r11 = t99;

    // 0x14080e944: imul r11, rcx
    r11 = t100;

    // 0x14080e948: mov rcx, r11
    rcx = v19402;

    // 0x14080e94b: shr rcx, 0x3c
    rcx = t101;

    // 0x14080e94f: mov r14, r11
    r14 = v19402;

    // 0x14080e952: shr r14, 0x20
    r14 = t102;

    // 0x14080e956: shr r14, cl
    r14 = t103;

    // 0x14080e959: movzx ebx, bl
    rbx = t104;

    // 0x14080e95c: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v14363;

    // 0x14080e972: mov rcx, r13
    rcx = v19346;

    // 0x14080e975: xor rcx, rsi
    rcx = t105;

    // 0x14080e982: imul rcx, rsi
    rcx = t106;

    // 0x14080e986: xor rcx, r15
    rcx = t107;

    // 0x14080e990: sub rcx, qword ptr [rbp - 8]
    rcx = t108;

    // 0x14080e994: sub rcx, qword ptr [rbp - 0x10]
    rcx = v19492;

    // 0x14080e998: sub rcx, qword ptr [rbp - 0x60]
    rcx = t109;

    // 0x14080e99c: mov rsi, qword ptr [rbp - 0x58]
    rsi = v18824;

    // 0x14080e9a0: sub rcx, rsi
    rcx = t110;

    // 0x14080e9aa: sub rcx, r9
    rcx = t111;

    // 0x14080e9b7: add r15, rcx
    r15 = t112;

    // 0x14080e9ba: and ebx, dword ptr [rbp - 0x178]
    rbx = t113;

    // 0x14080e9c7: imul r15, rbx
    r15 = t114;

    // 0x14080e9d2: lea rbx, [rsi + r9]
    rbx = t115;

    // 0x14080e9dd: mov rcx, qword ptr [rbp - 0x38]
    rcx = v18801;

    // 0x14080e9e1: add rcx, rbx
    rcx = t116;

    // 0x14080e9e4: add rcx, r15
    rcx = t117;

    // 0x14080e9f1: sub rsi, rcx
    rsi = t118;

    // 0x14080e9f4: xor rdi, r12
    rdi = t119;

    // 0x14080e9f7: imul rdi, r8
    rdi = t120;

    // 0x14080e9fb: xor r14, r11
    r14 = t121;

    // 0x14080e9fe: imul rsi, rax
    rsi = v19622;

    // 0x14080ea13: imul r14, rax
    r14 = t122;

    // 0x14080ea17: xor rdi, r14
    rdi = t123;

    // 0x14080ea31: mov rdi, r10
    rdi = v19313;

    // 0x14080ea34: sete bl
    rbx = t124;

    // 0x14080ea3d: xor rdi, rsi
    rdi = t125;

    // 0x14080ea40: imul rdi, rsi
    rdi = t126;

    // 0x14080ea44: mov rcx, rdi
    rcx = v19703;

    // 0x14080ea47: shr rcx, 0x3c
    rcx = t127;

    // 0x14080ea4b: mov r9, rdi
    r9 = v19703;

    // 0x14080ea4e: shr r9, 0x20
    r9 = t128;

    // 0x14080ea52: shr r9, cl
    r9 = t129;

    // 0x14080ea55: xor r9, rdi
    r9 = t130;

    // 0x14080ea58: imul r9, rsi
    r9 = t131;

    // 0x14080ea5c: xor r9, r14
    r9 = t132;

    // 0x14080ea6e: sete sil
    rsi = t133;

    // 0x14080ea72: mov r8, rsi
    r8 = v19767;

    // 0x14080ea83: mov rsi, r10
    rsi = v19313;

    // 0x14080ea86: xor rsi, r9
    rsi = t134;

    // 0x14080ea89: imul rsi, r9
    rsi = t135;

    // 0x14080ea8d: mov rcx, rsi
    rcx = v19793;

    // 0x14080ea90: shr rcx, 0x3c
    rcx = t136;

    // 0x14080ea94: mov rdi, rsi
    rdi = v19793;

    // 0x14080ea97: shr rdi, 0x20
    rdi = t137;

    // 0x14080ea9b: shr rdi, cl
    rdi = t138;

    // 0x14080ea9e: xor rdi, rsi
    rdi = t139;

    // 0x14080eaa1: and bl, r8b
    rbx = t140;

    // 0x14080eaa4: and bl, dl
    rbx = t141;

    // 0x14080eaa6: imul rdi, r9
    rdi = t142;

    // 0x14080eaaa: xor rdi, r14
    rdi = t143;

    // 0x14080eabd: sete r11b
    r11 = t144;

    // 0x14080ead2: xor r10, rax
    r10 = t145;

    // 0x14080ead5: imul r10, rax
    r10 = t146;

    // 0x14080ead9: mov rcx, r10
    rcx = v19889;

    // 0x14080eadc: shr rcx, 0x3c
    rcx = t147;

    // 0x14080eae0: mov rdi, r10
    rdi = v19889;

    // 0x14080eae3: shr rdi, 0x20
    rdi = t148;

    // 0x14080eae7: shr rdi, cl
    rdi = t149;

    // 0x14080eb05: mov rax, qword ptr [rbp - 0x30]
    rax = v2796;

    // 0x14080eb17: mov rsi, r15
    rsi = v19939;

    // 0x14080eb1f: mov r8, rax
    r8 = v19930;

    // 0x14080eb28: mov r13, qword ptr [rbp - 0x1e0]
    r13 = v3894;

    // 0x14080eb35: movzx r9d, bl
    r9 = t150;

    // 0x14080eb43: mov rax, qword ptr [rbp - 0x148]
    rax = v16029;

    // 0x14080eb55: mov rcx, rdi
    rcx = v19911;

    // 0x14080eb58: xor rcx, r10
    rcx = t151;

    // 0x14080eb65: imul rcx, rax
    rcx = t152;

    // 0x14080eb69: xor rcx, r14
    rcx = t153;

    // 0x14080eb73: mov rdi, qword ptr [rbp - 8]
    rdi = v17682;

    // 0x14080eb77: sub rcx, rdi
    rcx = t154;

    // 0x14080eb7a: sub rcx, qword ptr [rbp - 0x10]
    rcx = v20059;

    // 0x14080eb7e: sub rcx, qword ptr [rbp - 0x60]
    rcx = t155;

    // 0x14080eb82: sub rcx, qword ptr [rbp - 0x58]
    rcx = t156;

    // 0x14080eb86: sub rcx, qword ptr [rbp - 0x268]
    rcx = t157;

    // 0x14080eb8d: mov rdx, qword ptr [rbp - 0x260]
    rdx = v19574;

    // 0x14080eb94: sub rcx, rdx
    rcx = t158;

    // 0x14080eb97: mov r10, qword ptr [rbp - 0x258]
    r10 = v19648;

    // 0x14080eb9e: sub rcx, r10
    rcx = t159;

    // 0x14080ebab: add rax, rcx
    rax = t160;

    // 0x14080ebae: mov rcx, rdi
    rcx = v20057;

    // 0x14080ebbf: add rcx, qword ptr [rbp - 0x158]
    rcx = t161;

    // 0x14080ebc6: add rcx, rdx
    rcx = t162;

    // 0x14080ebc9: add rcx, r10
    rcx = t163;

    // 0x14080ebcc: mov rdx, rcx
    rdx = v20163;

    // 0x14080ebd9: add rcx, rdx
    rcx = t164;

    // 0x14080ebdc: and r9d, r11d
    r9 = t165;

    // 0x14080ebdf: imul rax, r9
    rax = t166;

    // 0x14080ebe3: add rcx, rax
    rcx = t167;

    // 0x14080ec0f: mov rax, r15
    rax = v19939;

    // 0x14080ec15: mov r11, qword ptr [rbp - 0x2c0]
    r11 = v3790;

    // 0x14080ec1c: sub r11, rax
    r11 = t168;

    // 0x14080ec1f: mov r8, qword ptr [rbp - 0x68]
    r8 = v18463;

    // 0x14080ec23: mov rcx, r8
    rcx = v20274;

    // 0x14080ec2a: add rax, rcx
    rax = v20257;

    // 0x14080ec30: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8670;

    // 0x14080ec34: imul rbx, rdi
    rbx = v20290;

    // 0x14080ec38: add rcx, rbx
    rcx = v20300;

    // 0x14080ec3b: sub r11, rcx
    r11 = t169;

    // 0x14080ec48: mov rdx, qword ptr [rbp - 0x140]
    rdx = v17214;

    // 0x14080ec62: mov rax, qword ptr [rbp - 0xb8]
    rax = v19077;

    // 0x14080ec69: or rax, qword ptr [rbp - 0xc0]
    rax = t170;

    // 0x14080ec70: or rax, qword ptr [rbp - 0x88]
    rax = t171;

    // 0x14080ec77: imul r11, rax
    r11 = t172;

    // 0x14080ec7b: mov r14, rax
    r14 = v20377;

    // 0x14080ec82: sub rdx, r11
    rdx = t173;

    // 0x14080ec85: sub rcx, r11
    rcx = t173;

    // 0x14080ec88: add rbx, r11
    rbx = v20384;

    // 0x14080ec8b: mov r11, qword ptr [rbp - 0x90]
    r11 = v19446;

    // 0x14080ec92: imul rdx, r11
    rdx = v20401;

    // 0x14080ec96: sub rcx, rdx
    rcx = t174;

    // 0x14080ec99: add rbx, rdx
    rbx = t175;

    // 0x14080ec9c: imul rcx, r9
    rcx = t176;

    // 0x14080eca0: add rbx, rcx
    rbx = t177;

    // 0x14080ecaa: mov rcx, qword ptr [rbp - 0x2b8]
    rcx = v3829;

    // 0x14080ecb1: sub rcx, rsi
    rcx = t178;

    // 0x14080ecb4: mov rax, r8
    rax = v20274;

    // 0x14080ecbb: add rsi, rax
    rsi = v19966;

    // 0x14080ecc1: imul r15, rdi
    r15 = v20494;

    // 0x14080ecc5: add rax, r15
    rax = v20502;

    // 0x14080ecc8: sub rcx, rax
    rcx = t179;

    // 0x14080eccb: mov rdx, rcx
    rdx = v20514;

    // 0x14080ecd5: mov rax, r12
    rax = v19996;

    // 0x14080ecf5: imul rdx, r14
    rdx = t180;

    // 0x14080ecf9: sub rax, rdx
    rax = t181;

    // 0x14080ecfc: sub rcx, rdx
    rcx = t182;

    // 0x14080ecff: add r15, rdx
    r15 = t183;

    // 0x14080ed02: mov rdx, r11
    rdx = v20425;

    // 0x14080ed05: imul rax, r11
    rax = v20587;

    // 0x14080ed09: sub rcx, rax
    rcx = t184;

    // 0x14080ed0c: add r15, rax
    r15 = t185;

    // 0x14080ed0f: imul rcx, r9
    rcx = t186;

    // 0x14080ed13: add r15, rcx
    r15 = t187;

    // 0x14080ed27: mov rax, rsi
    rax = v20656;

    // 0x14080ed2a: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3842;

    // 0x14080ed31: sub rax, r11
    rax = t188;

    // 0x14080ed34: imul rax, rdx
    rax = v20673;

    // 0x14080ed46: sub rcx, r11
    rcx = t188;

    // 0x14080ed49: sub rcx, rax
    rcx = t189;

    // 0x14080ed4c: add rax, r11
    rax = t190;

    // 0x14080ed56: imul rcx, r9
    rcx = t191;

    // 0x14080ed5a: add rcx, rax
    rcx = t192;

    // 0x14080ed6e: mov rax, qword ptr [rbp - 0x3a0]
    rax = v3855;

    // 0x14080ed75: imul rcx, rax
    rcx = t193;

    // 0x14080ed79: imul rcx, r9
    rcx = t194;

    // 0x14080ed7d: add rcx, rax
    rcx = t195;

    // 0x14080ed87: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3881;

    // 0x14080ed8e: sub rax, qword ptr [rbp - 0x100]
    rax = v20780;

    // 0x14080eda9: lea r10d, [r11 + rax]
    r10 = t196;

    // 0x14080edad: and r10d, 0x3ffffff
    r10 = t197;

    // 0x14080edb4: mov rcx, r11
    rcx = v20671;

    // 0x14080edb7: shr rcx, 0x1a
    rcx = t198;

    // 0x14080edc0: setb bl
    rbx = t199;

    // 0x14080edc3: add ecx, ebx
    rcx = t200;

    // 0x14080edc5: mov rax, rcx
    rax = v20856;

    // 0x14080edc8: shl rax, 0x1a
    rax = t201;

    // 0x14080edcc: or r10, rax
    r10 = t202;

    // 0x14080edcf: shr r11, 0x34
    r11 = t203;

    // 0x14080eddc: sete r8b
    r8 = t204;

    // 0x14080ede0: mov rax, qword ptr [rbp - 0x4d8]
    rax = v11829;

    // 0x14080edfa: mov r9, qword ptr [rbp - 0x4f0]
    r9 = v10981;

    // 0x14080ee25: mov r14, r9
    r14 = v20961;

    // 0x14080ee28: xor r14, rax
    r14 = v20968;

    // 0x14080ee2f: mov rcx, r14
    rcx = v20979;

    // 0x14080ee36: mov r12, r14
    r12 = v20979;

    // 0x14080ee3d: shr r12, cl
    r12 = v20994;

    // 0x14080ee4a: mov rdi, r9
    rdi = v20961;

    // 0x14080ee4d: xor rdi, rax
    rdi = v21008;

    // 0x14080ee54: mov rcx, rdi
    rcx = v21019;

    // 0x14080ee5b: mov r13, rdi
    r13 = v21019;

    // 0x14080ee6f: mov rsi, r9
    rsi = v20961;

    // 0x14080ee72: xor rsi, rax
    rsi = v21048;

    // 0x14080ee79: mov rcx, rsi
    rcx = v21059;

    // 0x14080ee80: mov rdx, rsi
    rdx = v21059;

    // 0x14080ee94: xor r9, r15
    r9 = v21088;

    // 0x14080ee9b: mov rcx, r9
    rcx = v21097;

    // 0x14080eea2: mov rax, r9
    rax = v21097;

    // 0x14080eeac: and r8d, ebx
    r8 = t205;

    // 0x14080eeaf: add r8d, r11d
    r8 = t206;

    // 0x14080eebc: and rcx, r10
    rcx = t207;

    // 0x14080eebf: shl r8, 0x34
    r8 = t208;

    // 0x14080eec3: or rcx, r8
    rcx = t209;

    // 0x14080eec6: mov r10, qword ptr [rbp - 0x100]
    r10 = v20011;

    // 0x14080eecd: sub rcx, r10
    rcx = v21159;

    // 0x14080eed0: mov r8, qword ptr [rbp - 8]
    r8 = v20801;

    // 0x14080eed4: sub rcx, r8
    rcx = v21168;

    // 0x14080eed7: imul rcx, qword ptr [rbp - 0x50]
    rcx = v21178;

    // 0x14080eedc: add rcx, r8
    rcx = v21186;

    // 0x14080eedf: add r10, rcx
    r10 = v21190;

    // 0x14080eee2: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v20782;

    // 0x14080eee9: sub r8, rcx
    r8 = t210;

    // 0x14080eeec: imul r8, qword ptr [rbp - 0x58]
    r8 = t211;

    // 0x14080eef1: add r10, r8
    r10 = t212;

    // 0x14080eef4: add r8, rcx
    r8 = t213;

    // 0x14080eef7: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v20184;

    // 0x14080eefe: or rcx, qword ptr [rbp - 0x90]
    rcx = t214;

    // 0x14080ef0c: neg r8
    r8 = t215;

    // 0x14080ef0f: imul r8, rcx
    r8 = t216;

    // 0x14080ef13: add r8, r10
    r8 = t217;

    // 0x14080ef70: or rsi, rcx
    rsi = v21322;

    // 0x14080ef8a: or rcx, rsi
    rcx = v21358;

    // 0x14080ef91: mov rax, qword ptr [rbp - 0x4d0]
    rax = v13555;

    // 0x14080efa1: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v13646;

    // 0x14080efc7: mov rdx, rax
    rdx = v21447;

    // 0x14080efca: xor rdx, r12
    rdx = v21454;

    // 0x14080efd1: mov rcx, rdx
    rcx = v21465;

    // 0x14080efd8: mov rsi, rdx
    rsi = v21465;

    // 0x14080efdf: shr rsi, cl
    rsi = v21480;

    // 0x14080efec: mov rdi, rax
    rdi = v21447;

    // 0x14080efef: xor rdi, r9
    rdi = v21494;

    // 0x14080eff6: mov rcx, rdi
    rcx = v21505;

    // 0x14080effd: mov r8, rdi
    r8 = v21505;

    // 0x14080f011: mov r11, rax
    r11 = v21447;

    // 0x14080f014: xor r11, r10
    r11 = v21534;

    // 0x14080f01b: mov rcx, r11
    rcx = v21545;

    // 0x14080f022: mov rbx, r11
    rbx = v21545;

    // 0x14080f036: xor rax, r14
    rax = v21574;

    // 0x14080f03d: mov rcx, rax
    rcx = v21583;

    // 0x14080f044: mov r15, rax
    r15 = v21583;

    // 0x14080f083: or rdx, rcx
    rdx = v21643;

    // 0x14080f09d: or rcx, rdx
    rcx = v21677;

    // 0x14080f0a4: mov rdx, qword ptr [rbp - 0x180]
    rdx = v15269;

    // 0x14080f0cb: mov r8, rdx
    r8 = v21747;

    // 0x14080f0ce: xor r8, rax
    r8 = v21754;

    // 0x14080f0d5: mov rcx, r8
    rcx = v21765;

    // 0x14080f0dc: mov r9, r8
    r9 = v21765;

    // 0x14080f0f0: mov rbx, rdx
    rbx = v21747;

    // 0x14080f0f3: xor rbx, r10
    rbx = v21794;

    // 0x14080f0fa: mov rcx, rbx
    rcx = v21805;

    // 0x14080f101: mov r11, rbx
    r11 = v21805;

    // 0x14080f115: mov r14, rdx
    r14 = v21747;

    // 0x14080f118: xor r14, rdi
    r14 = v21834;

    // 0x14080f11f: mov rcx, r14
    rcx = v21845;

    // 0x14080f126: mov r15, r14
    r15 = v21845;

    // 0x14080f13a: xor rdx, r12
    rdx = v21874;

    // 0x14080f141: mov rcx, rdx
    rcx = v21883;

    // 0x14080f148: mov r13, rdx
    r13 = v21883;

    // 0x14080f18e: or rcx, rax
    rcx = v21959;

    // 0x14080f1a8: or rax, rcx
    rax = v21993;

    // 0x14080f1c0: mov r12, qword ptr [rbp - 0x500]
    r12 = v10115;

    // 0x14080f1d8: mov rcx, qword ptr [rbp - 0x388]
    rcx = v10248;

    // 0x14080f1ff: mov rsi, r12
    rsi = v22123;

    // 0x14080f202: xor rsi, r13
    rsi = v22130;

    // 0x14080f209: mov rcx, rsi
    rcx = v22141;

    // 0x14080f210: mov rdx, rsi
    rdx = v22141;

    // 0x14080f224: mov rdi, r12
    rdi = v22123;

    // 0x14080f227: xor rdi, r8
    rdi = v22170;

    // 0x14080f22e: mov rcx, rdi
    rcx = v22181;

    // 0x14080f235: mov r9, rdi
    r9 = v22181;

    // 0x14080f249: mov r11, r12
    r11 = v22123;

    // 0x14080f24c: xor r11, r10
    r11 = v22210;

    // 0x14080f253: mov rcx, r11
    rcx = v22221;

    // 0x14080f25a: mov rbx, r11
    rbx = v22221;

    // 0x14080f26e: xor r12, r14
    r12 = v22250;

    // 0x14080f275: mov rcx, r12
    rcx = v22259;

    // 0x14080f27c: mov r15, r12
    r15 = v22259;

    // 0x14080f2bb: or rsi, rcx
    rsi = v22319;

    // 0x14080f2d5: or rcx, rsi
    rcx = v22353;

    // 0x14080f2e0: mov rsi, qword ptr [rbp - 0x4f8]
    rsi = v11589;

    // 0x14080f2f0: mov rax, qword ptr [rbp - 0x3d0]
    rax = v11679;

    // 0x14080f314: mov rax, rsi
    rax = v22454;

    // 0x14080f317: mov r13, rsi
    r13 = v22454;

    // 0x14080f31a: xor rax, r12
    rax = v22461;

    // 0x14080f321: mov rcx, rax
    rcx = v22474;

    // 0x14080f328: mov rsi, rax
    rsi = v22474;

    // 0x14080f33c: mov rdi, r13
    rdi = v22465;

    // 0x14080f33f: xor rdi, r9
    rdi = v22503;

    // 0x14080f346: mov rcx, rdi
    rcx = v22514;

    // 0x14080f34d: mov r8, rdi
    r8 = v22514;

    // 0x14080f361: mov r11, r13
    r11 = v22465;

    // 0x14080f364: xor r11, r10
    r11 = v22543;

    // 0x14080f36b: mov rcx, r11
    rcx = v22554;

    // 0x14080f372: mov rbx, r11
    rbx = v22554;

    // 0x14080f386: xor r13, r14
    r13 = v22583;

    // 0x14080f38d: mov rcx, r13
    rcx = v22592;

    // 0x14080f394: mov r15, r13
    r15 = v22592;

    // 0x14080f3d3: or rcx, rax
    rcx = v22652;

    // 0x14080f3ed: or rax, rcx
    rax = v22686;

    // 0x14080f3f3: mov r15, qword ptr [rbp - 0x188]
    r15 = v16523;

    // 0x14080f423: mov r8, r15
    r8 = v22758;

    // 0x14080f426: xor r8, rax
    r8 = v22765;

    // 0x14080f42d: mov rcx, r8
    rcx = v22776;

    // 0x14080f434: mov r9, r8
    r9 = v22776;

    // 0x14080f446: mov r10, r15
    r10 = v22758;

    // 0x14080f453: xor r10, r12
    r10 = v22825;

    // 0x14080f45a: mov rcx, r10
    rcx = v22834;

    // 0x14080f461: mov rdx, r10
    rdx = v22834;

    // 0x14080f475: mov r11, r15
    r11 = v22758;

    // 0x14080f478: xor r11, rdi
    r11 = v22863;

    // 0x14080f47f: mov rcx, r11
    rcx = v22874;

    // 0x14080f486: mov rbx, r11
    rbx = v22874;

    // 0x14080f49a: xor r15, rsi
    r15 = v22903;

    // 0x14080f4a1: mov rcx, r15
    rcx = v22912;

    // 0x14080f4a8: mov r14, r15
    r14 = v22912;

    // 0x14080f4e7: or rcx, rax
    rcx = v22972;

    // 0x14080f501: or rax, rcx
    rax = v23006;

    // 0x14080f507: mov rcx, qword ptr [rbp - 0x390]
    rcx = v11172;

    // 0x14080f511: mov r9, qword ptr [rbp - 0x130]
    r9 = v9540;

    // 0x14080f523: mov rax, qword ptr [rbp - 0x78]
    rax = v11318;

    // 0x14080f542: mov rax, r9
    rax = v23101;

    // 0x14080f545: xor rax, rsi
    rax = v23108;

    // 0x14080f54c: mov rcx, rax
    rcx = v23119;

    // 0x14080f553: mov r11, rax
    r11 = v23119;

    // 0x14080f567: mov r14, r9
    r14 = v23101;

    // 0x14080f56a: xor r14, r10
    r14 = v23148;

    // 0x14080f571: mov rcx, r14
    rcx = v23159;

    // 0x14080f578: mov r15, r14
    r15 = v23159;

    // 0x14080f58c: mov r12, r9
    r12 = v23101;

    // 0x14080f58f: xor r12, rdi
    r12 = v23188;

    // 0x14080f596: mov rcx, r12
    rcx = v23199;

    // 0x14080f59d: mov r13, r12
    r13 = v23199;

    // 0x14080f5b1: xor r9, rbx
    r9 = v23228;

    // 0x14080f5b8: mov rcx, r9
    rcx = v23237;

    // 0x14080f5bf: mov r8, r9
    r8 = v23237;

    // 0x14080f607: or rcx, rax
    rcx = v23316;

    // 0x14080f621: or rax, rcx
    rax = v23350;

    // 0x14080f628: mov rdx, qword ptr [rbp - 0x380]
    rdx = v12080;

    // 0x14080f638: mov rax, qword ptr [rbp - 0x1a0]
    rax = v12177;

    // 0x14080f65c: mov r9, rdx
    r9 = v23437;

    // 0x14080f65f: xor r9, rsi
    r9 = v23444;

    // 0x14080f666: mov rcx, r9
    rcx = v23455;

    // 0x14080f66d: mov rax, r9
    rax = v23455;

    // 0x14080f681: mov r11, rdx
    r11 = v23437;

    // 0x14080f684: xor r11, r10
    r11 = v23484;

    // 0x14080f68b: mov rcx, r11
    rcx = v23495;

    // 0x14080f692: mov rdi, r11
    rdi = v23495;

    // 0x14080f6a6: mov r15, rdx
    r15 = v23437;

    // 0x14080f6a9: xor r15, r14
    r15 = v23524;

    // 0x14080f6ac: imul r15, r14
    r15 = 0x5182e45aca051a9;

    // 0x14080f6b0: mov rcx, r15
    rcx = v23535;

    // 0x14080f6b7: mov rbx, r15
    rbx = v23535;

    // 0x14080f6be: shr rbx, cl
    rbx = v23550;

    // 0x14080f6cb: xor rdx, r13
    rdx = v23564;

    // 0x14080f6d2: mov rcx, rdx
    rcx = v23573;

    // 0x14080f6d9: mov r12, rdx
    r12 = v23573;

    // 0x14080f708: xor rbx, rax
    rbx = 0x620b9d169f2d696b;

    // 0x14080f718: or rsi, rcx
    rsi = v23633;

    // 0x14080f722: xor r12, rax
    r12 = 0x51aec27a94ccd8cd;

    // 0x14080f736: or rax, rsi
    rax = v23667;

    // 0x14080f742: or al, byte ptr [rbp - 8]
    rax = 0xff;

    // 0x14080f745: mov rcx, qword ptr [rbp - 0x4e0]
    rcx = v13713;

    // 0x14080f74f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3933;

    // 0x14080f75c: mov rcx, qword ptr [rbp - 0x128]
    rcx = v13799;

    // 0x14080f774: and edx, ecx
    rdx = 0x0;

    // 0x14080f776: movabs r13, 0xb652b6edc58b69ab
    r13 = 0xb652b6edc58b69ab;

    // 0x14080f780: mov r8, rdx
    r8 = v23792;

    // 0x14080f783: xor r8, r13
    r8 = v23799;

    // 0x14080f786: imul r8, r13
    r8 = 0x6c5ca72b194fb839;

    // 0x14080f78a: mov rcx, r8
    rcx = v23810;

    // 0x14080f791: mov r9, r8
    r9 = v23810;

    // 0x14080f798: shr r9, cl
    r9 = 0x1b1729c;

    // 0x14080f79b: movabs r10, 0x15b3bb2ed2a94a33
    r10 = 0x15b3bb2ed2a94a33;

    // 0x14080f7a5: mov r14, rdx
    r14 = v23792;

    // 0x14080f7a8: xor r14, r10
    r14 = v23839;

    // 0x14080f7ab: imul r14, r10
    r14 = 0xd5e95a02b8d78629;

    // 0x14080f7af: mov rcx, r14
    rcx = v23850;

    // 0x14080f7b2: shr rcx, 0x3c
    rcx = 0xd;

    // 0x14080f7b6: mov r11, r14
    r11 = v23850;

    // 0x14080f7bd: shr r11, cl
    r11 = 0x6af4a;

    // 0x14080f7c0: movabs rsi, 0xa4ae9c6e45b629d1
    rsi = 0xa4ae9c6e45b629d1;

    // 0x14080f7ca: mov rdi, rdx
    rdi = v23792;

    // 0x1403e8c6a: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x8c;
    *(uint64_t*)0x7fff001fee38 = 0x1403e8c6f;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t218;
    *(uint8_t*)0x7fff001fee4e = t219;
    *(uint8_t*)0x7fff001fee4d = t220;
    *(uint8_t*)0x7fff001fee4c = t221;
    *(uint8_t*)0x7fff001fee4b = t222;
    *(uint8_t*)0x7fff001fee4a = t223;
    *(uint8_t*)0x7fff001fee49 = t224;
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
    *(uint8_t*)0x7fff001fee77 = t225;
    *(uint8_t*)0x7fff001fee76 = t226;
    *(uint8_t*)0x7fff001fee75 = t227;
    *(uint8_t*)0x7fff001fee74 = t228;
    *(uint8_t*)0x7fff001fee73 = t229;
    *(uint8_t*)0x7fff001fee72 = t230;
    *(uint8_t*)0x7fff001fee71 = t231;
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
    *(uint8_t*)0x7fff001fee97 = t232;
    *(uint8_t*)0x7fff001fee96 = t233;
    *(uint8_t*)0x7fff001fee95 = t234;
    *(uint8_t*)0x7fff001fee94 = t235;
    *(uint8_t*)0x7fff001fee93 = t236;
    *(uint8_t*)0x7fff001fee92 = t237;
    *(uint8_t*)0x7fff001fee91 = t238;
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
    *(uint8_t*)0x7fff001feecf = t239;
    *(uint8_t*)0x7fff001feece = t240;
    *(uint8_t*)0x7fff001feecd = t241;
    *(uint8_t*)0x7fff001feecc = t242;
    *(uint8_t*)0x7fff001feecb = t243;
    *(uint8_t*)0x7fff001feeca = t244;
    *(uint8_t*)0x7fff001feec9 = t245;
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
    *(uint8_t*)0x7fff001fee27 = t246;
    *(uint8_t*)0x7fff001fee26 = t247;
    *(uint8_t*)0x7fff001fee25 = t248;
    *(uint8_t*)0x7fff001fee24 = t249;
    *(uint8_t*)0x7fff001fee23 = t250;
    *(uint8_t*)0x7fff001fee22 = t251;
    *(uint8_t*)0x7fff001fee21 = t252;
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
    *(uint8_t*)0x7fff001fef2f = t253;
    *(uint8_t*)0x7fff001fef2e = t254;
    *(uint8_t*)0x7fff001fef2d = t255;
    *(uint8_t*)0x7fff001fef2c = t256;
    *(uint8_t*)0x7fff001fef2b = t257;
    *(uint8_t*)0x7fff001fef2a = t258;
    *(uint8_t*)0x7fff001fef29 = t259;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t260;
    *(uint8_t*)0x7fff001fef3e = t261;
    *(uint8_t*)0x7fff001fef3d = t262;
    *(uint8_t*)0x7fff001fef3c = t263;
    *(uint8_t*)0x7fff001fef3b = t264;
    *(uint8_t*)0x7fff001fef3a = t265;
    *(uint8_t*)0x7fff001fef39 = t266;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t267;
    *(uint8_t*)0x7fff001fef46 = t268;
    *(uint8_t*)0x7fff001fef45 = t269;
    *(uint8_t*)0x7fff001fef44 = t270;
    *(uint8_t*)0x7fff001fef43 = t271;
    *(uint8_t*)0x7fff001fef42 = t272;
    *(uint8_t*)0x7fff001fef41 = t273;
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
    *(uint8_t*)0x7fff001fef67 = t274;
    *(uint8_t*)0x7fff001fef66 = t275;
    *(uint8_t*)0x7fff001fef65 = t276;
    *(uint8_t*)0x7fff001fef64 = t277;
    *(uint8_t*)0x7fff001fef63 = t278;
    *(uint8_t*)0x7fff001fef62 = t279;
    *(uint8_t*)0x7fff001fef61 = t280;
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
    *(uint8_t*)0x7fff001fef97 = t281;
    *(uint8_t*)0x7fff001fef96 = t282;
    *(uint8_t*)0x7fff001fef95 = t283;
    *(uint8_t*)0x7fff001fef94 = t284;
    *(uint8_t*)0x7fff001fef93 = t285;
    *(uint8_t*)0x7fff001fef92 = t286;
    *(uint8_t*)0x7fff001fef91 = t287;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t288;
    *(uint8_t*)0x7fff001fef9e = t289;
    *(uint8_t*)0x7fff001fef9d = t290;
    *(uint8_t*)0x7fff001fef9c = t291;
    *(uint8_t*)0x7fff001fef9b = t292;
    *(uint8_t*)0x7fff001fef9a = t293;
    *(uint8_t*)0x7fff001fef99 = t294;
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
    *(uint8_t*)0x7fff001fefb7 = t295;
    *(uint8_t*)0x7fff001fefb6 = t296;
    *(uint8_t*)0x7fff001fefb5 = t297;
    *(uint8_t*)0x7fff001fefb4 = t298;
    *(uint8_t*)0x7fff001fefb3 = t299;
    *(uint8_t*)0x7fff001fefb2 = t300;
    *(uint8_t*)0x7fff001fefb1 = t301;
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

    // 0x1403e8c79: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142122dc3: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x2e;
    *(uint8_t*)0x7fff001fee46 = 0x85;
    *(uint8_t*)0x7fff001fee45 = 0x8d;
    *(uint8_t*)0x7fff001fee44 = 0x79;
    *(uint8_t*)0x7fff001fee43 = 0x35;
    *(uint8_t*)0x7fff001fee42 = 0xba;
    *(uint8_t*)0x7fff001fee41 = 0x79;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142122dd4: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xda;
    *(uint8_t*)0x7fff001fefde = 0x6c;
    *(uint8_t*)0x7fff001fefdd = 0xde;
    *(uint8_t*)0x7fff001fefdc = 0x68;
    *(uint8_t*)0x7fff001fefdb = 0x91;
    *(uint8_t*)0x7fff001fefda = 0x59;
    *(uint8_t*)0x7fff001fefd9 = 0xfd;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14080b69c: push rbp
    *(uint8_t*)0x7fff001fee37 = t274;
    *(uint8_t*)0x7fff001fee36 = t275;
    *(uint8_t*)0x7fff001fee35 = t276;
    *(uint8_t*)0x7fff001fee34 = t277;
    *(uint8_t*)0x7fff001fee33 = t278;
    *(uint8_t*)0x7fff001fee32 = t279;
    *(uint8_t*)0x7fff001fee31 = t280;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14080b6bc: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0xda;
    *(uint8_t*)0x7fff001fee06 = 0x6c;
    *(uint8_t*)0x7fff001fee05 = 0xde;
    *(uint8_t*)0x7fff001fee04 = 0x68;
    *(uint8_t*)0x7fff001fee03 = 0x91;
    *(uint8_t*)0x7fff001fee02 = 0x59;
    *(uint8_t*)0x7fff001fee01 = 0xfd;
    *(uint64_t*)0x7fff001fee00 = v2796;

    // 0x14080b6d9: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x461f2fb0726fd28c;

    // 0x14080b6e9: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2839;

    // 0x14080b700: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2876;

    // 0x14080b70e: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2897;

    // 0x14080b712: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v2794;

    // 0x14080b729: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v2937;

    // 0x14080b730: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v2956;

    // 0x14080b73e: mov qword ptr [rbp - 0x3d8], rax
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v2977;

    // 0x14080b754: mov qword ptr [rbp - 0x620], rdx
    *(uint8_t*)0x7fff001fe817 = 0x0;
    *(uint8_t*)0x7fff001fe816 = 0x0;
    *(uint8_t*)0x7fff001fe815 = 0x0;
    *(uint8_t*)0x7fff001fe814 = 0x0;
    *(uint8_t*)0x7fff001fe813 = 0x0;
    *(uint8_t*)0x7fff001fe812 = 0x0;
    *(uint8_t*)0x7fff001fe811 = 0x0;
    *(uint64_t*)0x7fff001fe810 = v3006;

    // 0x14080b762: mov dword ptr [rbp - 0x32c], edx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint32_t*)0x7fff001feb04 = 0x0;

    // 0x14080b771: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v3049;

    // 0x14080b78c: mov qword ptr [rbp - 0x608], rcx
    *(uint8_t*)0x7fff001fe82f = 0x0;
    *(uint8_t*)0x7fff001fe82e = 0x0;
    *(uint8_t*)0x7fff001fe82d = 0x0;
    *(uint8_t*)0x7fff001fe82c = 0x0;
    *(uint8_t*)0x7fff001fe82b = 0x0;
    *(uint8_t*)0x7fff001fe82a = 0x0;
    *(uint8_t*)0x7fff001fe829 = 0x0;
    *(uint64_t*)0x7fff001fe828 = v3092;

    // 0x14080b7a6: mov qword ptr [rbp - 0x3f0], rcx
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v3135;

    // 0x14080b7d8: mov qword ptr [rbp - 0x400], rcx
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v3194;

    // 0x14080b7f6: mov qword ptr [rbp - 0x5c0], rcx
    *(uint8_t*)0x7fff001fe877 = 0x0;
    *(uint8_t*)0x7fff001fe876 = 0x0;
    *(uint8_t*)0x7fff001fe875 = 0x0;
    *(uint8_t*)0x7fff001fe874 = 0x0;
    *(uint8_t*)0x7fff001fe873 = 0x0;
    *(uint8_t*)0x7fff001fe872 = 0x0;
    *(uint8_t*)0x7fff001fe871 = 0x0;
    *(uint64_t*)0x7fff001fe870 = v3230;

    // 0x14080b84c: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v3279;

    // 0x14080b879: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2835;

    // 0x14080b892: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v3411;

    // 0x14080b8ad: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v3441;

    // 0x14080b8c8: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3474;

    // 0x14080b8d6: mov qword ptr [rbp - 0x598], rcx
    *(uint8_t*)0x7fff001fe89f = 0x0;
    *(uint8_t*)0x7fff001fe89e = 0x0;
    *(uint8_t*)0x7fff001fe89d = 0x0;
    *(uint8_t*)0x7fff001fe89c = 0x0;
    *(uint8_t*)0x7fff001fe89b = 0x0;
    *(uint8_t*)0x7fff001fe89a = 0x0;
    *(uint8_t*)0x7fff001fe899 = 0x0;
    *(uint64_t*)0x7fff001fe898 = v3497;

    // 0x14080b8e4: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v3517;

    // 0x14080b8f6: mov qword ptr [rbp - 0x628], rsi
    *(uint8_t*)0x7fff001fe80f = 0x0;
    *(uint8_t*)0x7fff001fe80e = 0x0;
    *(uint8_t*)0x7fff001fe80d = 0x0;
    *(uint8_t*)0x7fff001fe80c = 0x0;
    *(uint8_t*)0x7fff001fe80b = 0x0;
    *(uint8_t*)0x7fff001fe80a = 0x0;
    *(uint8_t*)0x7fff001fe809 = 0x0;
    *(uint64_t*)0x7fff001fe808 = v3539;

    // 0x14080b90c: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080b916: mov dword ptr [rbp - 0x350], esi
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint8_t*)0x7fff001feae0 = 0x1;
    *(uint32_t*)0x7fff001feae0 = 0x1;

    // 0x14080b94e: mov qword ptr [rbp - 0x2d8], r9
    *(uint64_t*)0x7fff001feb58 = v3388;

    // 0x14080b961: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080b96a: mov dword ptr [rbp - 0x354], edx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x1;
    *(uint32_t*)0x7fff001feadc = 0x1;

    // 0x14080b9b1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080b9c1: mov qword ptr [rbp - 0x448], rcx
    *(uint8_t*)0x7fff001fe9ef = 0x2e;
    *(uint8_t*)0x7fff001fe9ee = 0x85;
    *(uint8_t*)0x7fff001fe9ed = 0x8d;
    *(uint8_t*)0x7fff001fe9ec = 0x79;
    *(uint8_t*)0x7fff001fe9eb = 0x35;
    *(uint8_t*)0x7fff001fe9ea = 0xba;
    *(uint8_t*)0x7fff001fe9e9 = 0x79;
    *(uint64_t*)0x7fff001fe9e8 = v3777;

    // 0x14080b9cd: mov qword ptr [rbp - 0x2c0], rcx
    *(uint8_t*)0x7fff001feb77 = t302;
    *(uint8_t*)0x7fff001feb76 = t303;
    *(uint8_t*)0x7fff001feb75 = t304;
    *(uint8_t*)0x7fff001feb74 = t305;
    *(uint8_t*)0x7fff001feb73 = t306;
    *(uint8_t*)0x7fff001feb72 = t307;
    *(uint8_t*)0x7fff001feb71 = t308;
    *(uint64_t*)0x7fff001feb70 = v3790;

    // 0x14080b9d9: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3803;

    // 0x14080b9e2: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3816;

    // 0x14080b9ee: mov qword ptr [rbp - 0x2b8], rcx
    *(uint8_t*)0x7fff001feb7f = t309;
    *(uint8_t*)0x7fff001feb7e = t310;
    *(uint8_t*)0x7fff001feb7d = t311;
    *(uint8_t*)0x7fff001feb7c = t312;
    *(uint8_t*)0x7fff001feb7b = t313;
    *(uint8_t*)0x7fff001feb7a = t314;
    *(uint8_t*)0x7fff001feb79 = t315;
    *(uint64_t*)0x7fff001feb78 = v3829;

    // 0x14080b9fa: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t316;
    *(uint8_t*)0x7fff001fed6e = t317;
    *(uint8_t*)0x7fff001fed6d = t318;
    *(uint8_t*)0x7fff001fed6c = t319;
    *(uint8_t*)0x7fff001fed6b = t320;
    *(uint8_t*)0x7fff001fed6a = t321;
    *(uint8_t*)0x7fff001fed69 = t322;
    *(uint64_t*)0x7fff001fed68 = v3842;

    // 0x14080ba09: mov qword ptr [rbp - 0x3a0], rcx
    *(uint8_t*)0x7fff001fea97 = t323;
    *(uint8_t*)0x7fff001fea96 = t324;
    *(uint8_t*)0x7fff001fea95 = t325;
    *(uint8_t*)0x7fff001fea94 = t326;
    *(uint8_t*)0x7fff001fea93 = t327;
    *(uint8_t*)0x7fff001fea92 = t328;
    *(uint8_t*)0x7fff001fea91 = t329;
    *(uint64_t*)0x7fff001fea90 = v3855;

    // 0x14080ba18: mov qword ptr [rbp - 0x450], rcx
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x1;
    *(uint8_t*)0x7fff001fe9e3 = 0x40;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x3d;
    *(uint64_t*)0x7fff001fe9e0 = v3868;

    // 0x14080ba27: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t330;
    *(uint8_t*)0x7fff001fec86 = t331;
    *(uint8_t*)0x7fff001fec85 = t332;
    *(uint8_t*)0x7fff001fec84 = t333;
    *(uint8_t*)0x7fff001fec83 = t334;
    *(uint8_t*)0x7fff001fec82 = t335;
    *(uint8_t*)0x7fff001fec81 = t336;
    *(uint64_t*)0x7fff001fec80 = v3881;

    // 0x14080ba36: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3894;

    // 0x14080ba45: mov qword ptr [rbp - 0x5d0], rcx
    *(uint8_t*)0x7fff001fe867 = t337;
    *(uint8_t*)0x7fff001fe866 = t338;
    *(uint8_t*)0x7fff001fe865 = t339;
    *(uint8_t*)0x7fff001fe864 = t340;
    *(uint8_t*)0x7fff001fe863 = t341;
    *(uint8_t*)0x7fff001fe862 = t342;
    *(uint8_t*)0x7fff001fe861 = t343;
    *(uint64_t*)0x7fff001fe860 = v3907;

    // 0x14080ba54: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3920;

    // 0x14080ba63: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3933;

    // 0x14080ba6f: mov qword ptr [rbp - 0x5d8], rcx
    *(uint8_t*)0x7fff001fe85f = t344;
    *(uint8_t*)0x7fff001fe85e = t345;
    *(uint8_t*)0x7fff001fe85d = t346;
    *(uint8_t*)0x7fff001fe85c = t347;
    *(uint8_t*)0x7fff001fe85b = t348;
    *(uint8_t*)0x7fff001fe85a = t349;
    *(uint8_t*)0x7fff001fe859 = t350;
    *(uint64_t*)0x7fff001fe858 = v3946;

    // 0x14080ba7e: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3959;

    // 0x14080ba95: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t351;
    *(uint8_t*)0x7fff001fed36 = t352;
    *(uint8_t*)0x7fff001fed35 = t353;
    *(uint8_t*)0x7fff001fed34 = t354;
    *(uint8_t*)0x7fff001fed33 = t355;
    *(uint8_t*)0x7fff001fed32 = t356;
    *(uint8_t*)0x7fff001fed31 = t357;
    *(uint64_t*)0x7fff001fed30 = v3974;

    // 0x14080baa4: mov qword ptr [rbp - 0x638], rcx
    *(uint8_t*)0x7fff001fe7ff = 0x0;
    *(uint8_t*)0x7fff001fe7fe = 0x0;
    *(uint8_t*)0x7fff001fe7fd = 0x0;
    *(uint8_t*)0x7fff001fe7fc = 0x0;
    *(uint8_t*)0x7fff001fe7fb = 0x0;
    *(uint8_t*)0x7fff001fe7fa = 0x0;
    *(uint8_t*)0x7fff001fe7f9 = 0x0;
    *(uint64_t*)0x7fff001fe7f8 = v3987;

    // 0x14080bab3: mov qword ptr [rbp - 0x630], rcx
    *(uint8_t*)0x7fff001fe807 = 0x0;
    *(uint8_t*)0x7fff001fe806 = 0x0;
    *(uint8_t*)0x7fff001fe805 = 0x0;
    *(uint8_t*)0x7fff001fe804 = 0x0;
    *(uint8_t*)0x7fff001fe803 = 0x0;
    *(uint8_t*)0x7fff001fe802 = 0x0;
    *(uint8_t*)0x7fff001fe801 = 0x0;
    *(uint64_t*)0x7fff001fe800 = v4000;

    // 0x14080bac2: mov qword ptr [rbp - 0x640], rcx
    *(uint8_t*)0x7fff001fe7f7 = t358;
    *(uint8_t*)0x7fff001fe7f6 = t359;
    *(uint8_t*)0x7fff001fe7f5 = t360;
    *(uint8_t*)0x7fff001fe7f4 = t361;
    *(uint8_t*)0x7fff001fe7f3 = t362;
    *(uint8_t*)0x7fff001fe7f2 = t363;
    *(uint8_t*)0x7fff001fe7f1 = t364;
    *(uint64_t*)0x7fff001fe7f0 = v4013;

    // 0x14080bad1: mov qword ptr [rbp - 0x688], rcx
    *(uint8_t*)0x7fff001fe7af = 0x0;
    *(uint8_t*)0x7fff001fe7ae = 0x0;
    *(uint8_t*)0x7fff001fe7ad = 0x0;
    *(uint8_t*)0x7fff001fe7ac = 0x0;
    *(uint8_t*)0x7fff001fe7ab = 0x0;
    *(uint8_t*)0x7fff001fe7aa = 0x0;
    *(uint8_t*)0x7fff001fe7a9 = 0x0;
    *(uint64_t*)0x7fff001fe7a8 = v4026;

    // 0x14080bae0: mov qword ptr [rbp - 0x680], rcx
    *(uint8_t*)0x7fff001fe7b7 = 0x0;
    *(uint8_t*)0x7fff001fe7b6 = 0x0;
    *(uint8_t*)0x7fff001fe7b5 = 0x0;
    *(uint8_t*)0x7fff001fe7b4 = 0x0;
    *(uint8_t*)0x7fff001fe7b3 = 0x0;
    *(uint8_t*)0x7fff001fe7b2 = 0x0;
    *(uint8_t*)0x7fff001fe7b1 = 0x0;
    *(uint64_t*)0x7fff001fe7b0 = v4039;

    // 0x14080bafa: mov dword ptr [rbp - 0x34c], edx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x1;
    *(uint32_t*)0x7fff001feae4 = 0x1;

    // 0x14080bb07: mov qword ptr [rbp - 0x3e0], rax
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v4071;

    // 0x14080bb1d: mov dword ptr [rbp - 0x320], ecx
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint8_t*)0x7fff001feb10 = 0x0;
    *(uint32_t*)0x7fff001feb10 = 0x0;

    // 0x14080bb28: mov qword ptr [rbp - 0x600], r10
    *(uint8_t*)0x7fff001fe837 = 0x0;
    *(uint8_t*)0x7fff001fe836 = 0x0;
    *(uint8_t*)0x7fff001fe835 = 0x0;
    *(uint8_t*)0x7fff001fe834 = 0x0;
    *(uint8_t*)0x7fff001fe833 = 0x0;
    *(uint8_t*)0x7fff001fe832 = 0x0;
    *(uint8_t*)0x7fff001fe831 = 0x0;
    *(uint64_t*)0x7fff001fe830 = v3002;

    // 0x14080bb33: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v4136;

    // 0x14080bb4d: mov qword ptr [rbp - 0x408], rcx
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v4179;

    // 0x14080bb63: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3972;

    // 0x14080bb84: mov qword ptr [rbp - 0x5a8], rdx
    *(uint8_t*)0x7fff001fe88f = 0x0;
    *(uint8_t*)0x7fff001fe88e = 0x0;
    *(uint8_t*)0x7fff001fe88d = 0x0;
    *(uint8_t*)0x7fff001fe88c = 0x0;
    *(uint8_t*)0x7fff001fe88b = 0x0;
    *(uint8_t*)0x7fff001fe88a = 0x0;
    *(uint8_t*)0x7fff001fe889 = 0x0;
    *(uint64_t*)0x7fff001fe888 = v4256;

    // 0x14080bbab: mov byte ptr [rbp - 0x27], dl
    *(uint8_t*)0x7fff001fee09 = 0x0;

    // 0x14080bbae: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080bbb5: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080bbc2: mov qword ptr [rbp - 0x440], rax
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x0;
    *(uint8_t*)0x7fff001fe9f4 = 0x0;
    *(uint8_t*)0x7fff001fe9f3 = 0x0;
    *(uint8_t*)0x7fff001fe9f2 = 0x0;
    *(uint8_t*)0x7fff001fe9f1 = 0x0;
    *(uint64_t*)0x7fff001fe9f0 = v4381;

    // 0x14080bc10: mov qword ptr [rbp - 0xd8], r14
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x14080bc24: mov qword ptr [rbp - 0x538], rdx
    *(uint8_t*)0x7fff001fe8ff = 0x0;
    *(uint8_t*)0x7fff001fe8fe = 0x0;
    *(uint8_t*)0x7fff001fe8fd = 0x0;
    *(uint8_t*)0x7fff001fe8fc = 0x0;
    *(uint8_t*)0x7fff001fe8fb = 0x0;
    *(uint8_t*)0x7fff001fe8fa = 0x0;
    *(uint8_t*)0x7fff001fe8f9 = 0x0;
    *(uint64_t*)0x7fff001fe8f8 = v4511;

    // 0x14080bc2b: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080bc31: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080bc3f: mov qword ptr [rbp - 0x530], rax
    *(uint8_t*)0x7fff001fe907 = 0x0;
    *(uint8_t*)0x7fff001fe906 = 0x0;
    *(uint8_t*)0x7fff001fe905 = 0x0;
    *(uint8_t*)0x7fff001fe904 = 0x0;
    *(uint8_t*)0x7fff001fe903 = 0x0;
    *(uint8_t*)0x7fff001fe902 = 0x0;
    *(uint8_t*)0x7fff001fe901 = 0x0;
    *(uint64_t*)0x7fff001fe900 = v4569;

    // 0x14080bc70: mov qword ptr [rbp - 0x178], r15
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4054;

    // 0x14080bca2: mov dword ptr [rbp - 0x314], r9d
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint32_t*)0x7fff001feb1c = 0x0;

    // 0x14080bcb2: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080bcbb: mov qword ptr [rbp - 0x548], rax
    *(uint8_t*)0x7fff001fe8ef = 0x0;
    *(uint8_t*)0x7fff001fe8ee = 0x0;
    *(uint8_t*)0x7fff001fe8ed = 0x0;
    *(uint8_t*)0x7fff001fe8ec = 0x0;
    *(uint8_t*)0x7fff001fe8eb = 0x0;
    *(uint8_t*)0x7fff001fe8ea = 0x0;
    *(uint8_t*)0x7fff001fe8e9 = 0x0;
    *(uint64_t*)0x7fff001fe8e8 = v4749;

    // 0x14080bcf6: mov qword ptr [rbp - 0x540], rdi
    *(uint8_t*)0x7fff001fe8f7 = 0x0;
    *(uint8_t*)0x7fff001fe8f6 = 0x0;
    *(uint8_t*)0x7fff001fe8f5 = 0x0;
    *(uint8_t*)0x7fff001fe8f4 = 0x0;
    *(uint8_t*)0x7fff001fe8f3 = 0x0;
    *(uint8_t*)0x7fff001fe8f2 = 0x0;
    *(uint8_t*)0x7fff001fe8f1 = 0x0;
    *(uint64_t*)0x7fff001fe8f0 = v4821;

    // 0x14080bd1c: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4863;

    // 0x14080bd2c: mov dword ptr [rbp - 0x360], r9d
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint8_t*)0x7fff001fead0 = 0x0;
    *(uint32_t*)0x7fff001fead0 = 0x0;

    // 0x14080bd3a: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4906;

    // 0x14080bd48: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080bd51: mov qword ptr [rbp - 0x418], rax
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v4956;

    // 0x14080bdd9: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080bde3: mov dword ptr [rbp - 0x348], edi
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint8_t*)0x7fff001feae8 = 0x1;
    *(uint32_t*)0x7fff001feae8 = 0x1;

    // 0x14080bdf3: mov qword ptr [rbp - 0xc0], r15
    *(uint64_t*)0x7fff001fed70 = v4996;

    // 0x14080be22: mov qword ptr [rbp - 0x2d0], r11
    *(uint64_t*)0x7fff001feb60 = v5103;

    // 0x14080be35: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080be3e: mov dword ptr [rbp - 0x344], ecx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x1;
    *(uint32_t*)0x7fff001feaec = 0x1;

    // 0x14080be7d: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080be88: mov dword ptr [rbp - 0x340], eax
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint8_t*)0x7fff001feaf0 = 0x1;
    *(uint32_t*)0x7fff001feaf0 = 0x1;

    // 0x14080beba: mov qword ptr [rbp - 0x570], rax
    *(uint8_t*)0x7fff001fe8c7 = 0x0;
    *(uint8_t*)0x7fff001fe8c6 = 0x0;
    *(uint8_t*)0x7fff001fe8c5 = 0x0;
    *(uint8_t*)0x7fff001fe8c4 = 0x0;
    *(uint8_t*)0x7fff001fe8c3 = 0x0;
    *(uint8_t*)0x7fff001fe8c2 = 0x0;
    *(uint8_t*)0x7fff001fe8c1 = 0x0;
    *(uint64_t*)0x7fff001fe8c0 = v5385;

    // 0x14080bed1: mov qword ptr [rbp - 0x1a0], rdi
    *(uint64_t*)0x7fff001fec90 = v5428;

    // 0x14080bee1: cmp al, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080bee8: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080bef2: mov qword ptr [rbp - 0x568], r8
    *(uint8_t*)0x7fff001fe8cf = 0x0;
    *(uint8_t*)0x7fff001fe8ce = 0x0;
    *(uint8_t*)0x7fff001fe8cd = 0x0;
    *(uint8_t*)0x7fff001fe8cc = 0x0;
    *(uint8_t*)0x7fff001fe8cb = 0x0;
    *(uint8_t*)0x7fff001fe8ca = 0x0;
    *(uint8_t*)0x7fff001fe8c9 = 0x0;
    *(uint64_t*)0x7fff001fe8c8 = v5494;

    // 0x14080bf35: mov qword ptr [rbp - 0x658], rdi
    *(uint8_t*)0x7fff001fe7df = 0x0;
    *(uint8_t*)0x7fff001fe7de = 0x0;
    *(uint8_t*)0x7fff001fe7dd = 0x0;
    *(uint8_t*)0x7fff001fe7dc = 0x0;
    *(uint8_t*)0x7fff001fe7db = 0x0;
    *(uint8_t*)0x7fff001fe7da = 0x0;
    *(uint8_t*)0x7fff001fe7d9 = 0x0;
    *(uint64_t*)0x7fff001fe7d8 = v5587;

    // 0x14080bf40: mov qword ptr [rbp - 0x550], r8
    *(uint8_t*)0x7fff001fe8e7 = 0x0;
    *(uint8_t*)0x7fff001fe8e6 = 0x0;
    *(uint8_t*)0x7fff001fe8e5 = 0x0;
    *(uint8_t*)0x7fff001fe8e4 = 0x0;
    *(uint8_t*)0x7fff001fe8e3 = 0x0;
    *(uint8_t*)0x7fff001fe8e2 = 0x0;
    *(uint8_t*)0x7fff001fe8e1 = 0x0;
    *(uint64_t*)0x7fff001fe8e0 = v5605;

    // 0x14080bf4e: mov qword ptr [rbp - 0x678], r12
    *(uint8_t*)0x7fff001fe7bf = 0x0;
    *(uint8_t*)0x7fff001fe7be = 0x0;
    *(uint8_t*)0x7fff001fe7bd = 0x7f;
    *(uint8_t*)0x7fff001fe7bc = 0xff;
    *(uint8_t*)0x7fff001fe7bb = 0x0;
    *(uint8_t*)0x7fff001fe7ba = 0x1f;
    *(uint8_t*)0x7fff001fe7b9 = 0xee;
    *(uint64_t*)0x7fff001fe7b8 = v2673;

    // 0x14080bf5f: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080bf68: mov dword ptr [rbp - 0x364], ecx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint32_t*)0x7fff001feacc = 0x0;

    // 0x14080bf71: mov dword ptr [rbp - 0x318], ecx
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint8_t*)0x7fff001feb18 = 0x0;
    *(uint32_t*)0x7fff001feb18 = 0x0;

    // 0x14080bf7b: mov qword ptr [rbp - 0x660], rax
    *(uint8_t*)0x7fff001fe7d7 = 0x0;
    *(uint8_t*)0x7fff001fe7d6 = 0x0;
    *(uint8_t*)0x7fff001fe7d5 = 0x0;
    *(uint8_t*)0x7fff001fe7d4 = 0x0;
    *(uint8_t*)0x7fff001fe7d3 = 0x0;
    *(uint8_t*)0x7fff001fe7d2 = 0x0;
    *(uint8_t*)0x7fff001fe7d1 = 0x0;
    *(uint64_t*)0x7fff001fe7d0 = v5698;

    // 0x14080bfa1: mov qword ptr [rbp - 0x580], rcx
    *(uint8_t*)0x7fff001fe8b7 = 0x0;
    *(uint8_t*)0x7fff001fe8b6 = 0x0;
    *(uint8_t*)0x7fff001fe8b5 = 0x0;
    *(uint8_t*)0x7fff001fe8b4 = 0x0;
    *(uint8_t*)0x7fff001fe8b3 = 0x0;
    *(uint8_t*)0x7fff001fe8b2 = 0x0;
    *(uint8_t*)0x7fff001fe8b1 = 0x0;
    *(uint64_t*)0x7fff001fe8b0 = v5739;

    // 0x14080bfbd: mov dword ptr [rbp - 0x36c], r12d
    *(uint8_t*)0x7fff001feac7 = 0x91;
    *(uint8_t*)0x7fff001feac6 = 0x59;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint32_t*)0x7fff001feac4 = 0x91590000;

    // 0x14080bfce: cmp r12b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080bfd7: mov dword ptr [rbp - 0x1bc], eax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint32_t*)0x7fff001fec74 = 0x0;

    // 0x14080bff8: mov dword ptr [rbp - 0x328], ecx
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint8_t*)0x7fff001feb08 = 0x0;
    *(uint32_t*)0x7fff001feb08 = 0x0;

    // 0x14080c01b: mov byte ptr [rbp - 0x26], cl
    *(uint8_t*)0x7fff001fee0a = 0x0;

    // 0x14080c01e: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c023: cmp r9b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080c02f: mov dword ptr [rbp - 0x1c0], eax
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x14080c057: mov qword ptr [rbp - 0x588], r8
    *(uint8_t*)0x7fff001fe8af = 0x0;
    *(uint8_t*)0x7fff001fe8ae = 0x0;
    *(uint8_t*)0x7fff001fe8ad = 0x0;
    *(uint8_t*)0x7fff001fe8ac = 0x0;
    *(uint8_t*)0x7fff001fe8ab = 0x0;
    *(uint8_t*)0x7fff001fe8aa = 0x0;
    *(uint8_t*)0x7fff001fe8a9 = 0x0;
    *(uint64_t*)0x7fff001fe8a8 = v6048;

    // 0x14080c081: mov byte ptr [rbp - 0x25], r15b
    *(uint8_t*)0x7fff001fee0b = 0x0;

    // 0x14080c085: cmp r15b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c08b: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080c096: mov qword ptr [rbp - 0x438], rax
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x0;
    *(uint8_t*)0x7fff001fe9fc = 0x0;
    *(uint8_t*)0x7fff001fe9fb = 0x0;
    *(uint8_t*)0x7fff001fe9fa = 0x0;
    *(uint8_t*)0x7fff001fe9f9 = 0x0;
    *(uint64_t*)0x7fff001fe9f8 = v6170;

    // 0x14080c0ca: mov qword ptr [rbp - 0x560], rdi
    *(uint8_t*)0x7fff001fe8d7 = 0x0;
    *(uint8_t*)0x7fff001fe8d6 = 0x0;
    *(uint8_t*)0x7fff001fe8d5 = 0x0;
    *(uint8_t*)0x7fff001fe8d4 = 0x0;
    *(uint8_t*)0x7fff001fe8d3 = 0x0;
    *(uint8_t*)0x7fff001fe8d2 = 0x0;
    *(uint8_t*)0x7fff001fe8d1 = 0x0;
    *(uint64_t*)0x7fff001fe8d0 = v6232;

    // 0x14080c10d: mov byte ptr [rbp - 0x23], r15b
    *(uint8_t*)0x7fff001fee0d = 0x0;

    // 0x14080c111: cmp r15b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c117: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080c125: mov qword ptr [rbp - 0x428], rax
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x0;
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x0;
    *(uint8_t*)0x7fff001fea09 = 0x0;
    *(uint64_t*)0x7fff001fea08 = v6378;

    // 0x14080c14e: mov qword ptr [rbp - 0x528], rcx
    *(uint8_t*)0x7fff001fe90f = 0x0;
    *(uint8_t*)0x7fff001fe90e = 0x0;
    *(uint8_t*)0x7fff001fe90d = 0x0;
    *(uint8_t*)0x7fff001fe90c = 0x0;
    *(uint8_t*)0x7fff001fe90b = 0x0;
    *(uint8_t*)0x7fff001fe90a = 0x0;
    *(uint8_t*)0x7fff001fe909 = 0x0;
    *(uint64_t*)0x7fff001fe908 = v6424;

    // 0x14080c187: mov byte ptr [rbp - 0x22], r8b
    *(uint8_t*)0x7fff001fee0e = 0x0;

    // 0x14080c18b: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c192: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080c1a0: mov qword ptr [rbp - 0x410], rax
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint64_t*)0x7fff001fea20 = v6559;

    // 0x14080c1cf: mov qword ptr [rbp - 0x578], r8
    *(uint8_t*)0x7fff001fe8bf = 0x0;
    *(uint8_t*)0x7fff001fe8be = 0x0;
    *(uint8_t*)0x7fff001fe8bd = 0x0;
    *(uint8_t*)0x7fff001fe8bc = 0x0;
    *(uint8_t*)0x7fff001fe8bb = 0x0;
    *(uint8_t*)0x7fff001fe8ba = 0x0;
    *(uint8_t*)0x7fff001fe8b9 = 0x0;
    *(uint64_t*)0x7fff001fe8b8 = v6621;

    // 0x14080c1fe: mov byte ptr [rbp - 0x24], r9b
    *(uint8_t*)0x7fff001fee0c = 0x0;

    // 0x14080c202: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c208: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080c213: mov qword ptr [rbp - 0x430], rax
    *(uint8_t*)0x7fff001fea07 = 0x0;
    *(uint8_t*)0x7fff001fea06 = 0x0;
    *(uint8_t*)0x7fff001fea05 = 0x0;
    *(uint8_t*)0x7fff001fea04 = 0x0;
    *(uint8_t*)0x7fff001fea03 = 0x0;
    *(uint8_t*)0x7fff001fea02 = 0x0;
    *(uint8_t*)0x7fff001fea01 = 0x0;
    *(uint64_t*)0x7fff001fea00 = v6743;

    // 0x14080c29c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c2a3: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v6909;

    // 0x14080c2b4: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v6785;

    // 0x14080c2e0: mov qword ptr [rbp - 0x2c8], rsi
    *(uint64_t*)0x7fff001feb68 = v6881;

    // 0x14080c2f3: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c2f9: mov dword ptr [rbp - 0x238], ecx
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint8_t*)0x7fff001febf8 = 0x1;
    *(uint32_t*)0x7fff001febf8 = 0x1;

    // 0x14080c33b: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c342: mov dword ptr [rbp - 0x330], r15d
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint8_t*)0x7fff001feb00 = 0x1;
    *(uint32_t*)0x7fff001feb00 = 0x1;

    // 0x14080c360: mov dword ptr [rbp - 0x31c], ecx
    *(uint8_t*)0x7fff001feb17 = 0xe6;
    *(uint8_t*)0x7fff001feb16 = 0x31;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint32_t*)0x7fff001feb14 = 0xe6310000;

    // 0x14080c370: cmp cl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c379: mov qword ptr [rbp - 0x590], rax
    *(uint8_t*)0x7fff001fe8a7 = 0x0;
    *(uint8_t*)0x7fff001fe8a6 = 0x0;
    *(uint8_t*)0x7fff001fe8a5 = 0x0;
    *(uint8_t*)0x7fff001fe8a4 = 0x0;
    *(uint8_t*)0x7fff001fe8a3 = 0xe6;
    *(uint8_t*)0x7fff001fe8a2 = 0x31;
    *(uint8_t*)0x7fff001fe8a1 = 0x0;
    *(uint64_t*)0x7fff001fe8a0 = v7167;

    // 0x14080c3a5: mov qword ptr [rbp - 0x670], r12
    *(uint8_t*)0x7fff001fe7c7 = 0x0;
    *(uint8_t*)0x7fff001fe7c6 = 0x0;
    *(uint8_t*)0x7fff001fe7c5 = 0x0;
    *(uint8_t*)0x7fff001fe7c4 = 0x0;
    *(uint8_t*)0x7fff001fe7c3 = 0x0;
    *(uint8_t*)0x7fff001fe7c2 = 0x0;
    *(uint8_t*)0x7fff001fe7c1 = 0x0;
    *(uint64_t*)0x7fff001fe7c0 = v7236;

    // 0x14080c3b0: mov qword ptr [rbp - 0x5a0], r10
    *(uint8_t*)0x7fff001fe897 = 0x0;
    *(uint8_t*)0x7fff001fe896 = 0x0;
    *(uint8_t*)0x7fff001fe895 = 0x0;
    *(uint8_t*)0x7fff001fe894 = 0x0;
    *(uint8_t*)0x7fff001fe893 = 0x0;
    *(uint8_t*)0x7fff001fe892 = 0x0;
    *(uint8_t*)0x7fff001fe891 = 0x0;
    *(uint64_t*)0x7fff001fe890 = v7254;

    // 0x14080c3ba: cmp r12b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c3d0: mov dword ptr [rbp - 0x370], edi
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint8_t*)0x7fff001feac0 = 0x0;
    *(uint32_t*)0x7fff001feac0 = 0x0;

    // 0x14080c3d9: mov dword ptr [rbp - 0x324], edi
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint32_t*)0x7fff001feb0c = 0x0;

    // 0x14080c3e3: mov qword ptr [rbp - 0x668], rcx
    *(uint8_t*)0x7fff001fe7cf = 0x0;
    *(uint8_t*)0x7fff001fe7ce = 0x0;
    *(uint8_t*)0x7fff001fe7cd = 0x0;
    *(uint8_t*)0x7fff001fe7cc = 0x0;
    *(uint8_t*)0x7fff001fe7cb = 0x0;
    *(uint8_t*)0x7fff001fe7ca = 0x0;
    *(uint8_t*)0x7fff001fe7c9 = 0x0;
    *(uint64_t*)0x7fff001fe7c8 = v7333;

    // 0x14080c404: mov dword ptr [rbp - 0x30c], esi
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint32_t*)0x7fff001feb24 = 0x0;

    // 0x14080c426: mov qword ptr [rbp - 0x650], r8
    *(uint8_t*)0x7fff001fe7e7 = 0x0;
    *(uint8_t*)0x7fff001fe7e6 = 0x0;
    *(uint8_t*)0x7fff001fe7e5 = 0x0;
    *(uint8_t*)0x7fff001fe7e4 = 0x0;
    *(uint8_t*)0x7fff001fe7e3 = 0x0;
    *(uint8_t*)0x7fff001fe7e2 = 0x0;
    *(uint8_t*)0x7fff001fe7e1 = 0x0;
    *(uint64_t*)0x7fff001fe7e0 = v7432;

    // 0x14080c437: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c440: mov dword ptr [rbp - 0x1b8], eax
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x14080c480: mov dword ptr [rbp - 0x304], esi
    *(uint8_t*)0x7fff001feb2f = 0xe6;
    *(uint8_t*)0x7fff001feb2e = 0x31;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint32_t*)0x7fff001feb2c = 0xe6310000;

    // 0x14080c48e: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c497: mov dword ptr [rbp - 0x300], eax
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint8_t*)0x7fff001feb30 = 0x0;
    *(uint32_t*)0x7fff001feb30 = 0x0;

    // 0x14080c4cd: mov qword ptr [rbp - 0x510], rsi
    *(uint8_t*)0x7fff001fe927 = 0x0;
    *(uint8_t*)0x7fff001fe926 = 0x0;
    *(uint8_t*)0x7fff001fe925 = 0x0;
    *(uint8_t*)0x7fff001fe924 = 0x0;
    *(uint8_t*)0x7fff001fe923 = 0x0;
    *(uint8_t*)0x7fff001fe922 = 0x0;
    *(uint8_t*)0x7fff001fe921 = 0x0;
    *(uint64_t*)0x7fff001fe920 = v7680;

    // 0x14080c4f5: mov byte ptr [rbp - 0x1a], r8b
    *(uint8_t*)0x7fff001fee16 = 0x0;

    // 0x14080c4f9: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c4ff: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080c50a: mov qword ptr [rbp - 0x3b0], rax
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v7797;

    // 0x14080c54f: mov dword ptr [rbp - 0x308], edi
    *(uint8_t*)0x7fff001feb2b = 0xe6;
    *(uint8_t*)0x7fff001feb2a = 0x31;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint8_t*)0x7fff001feb28 = 0x0;
    *(uint32_t*)0x7fff001feb28 = 0xe6310000;

    // 0x14080c55b: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c563: mov qword ptr [rbp - 0x520], rax
    *(uint8_t*)0x7fff001fe917 = 0x0;
    *(uint8_t*)0x7fff001fe916 = 0x0;
    *(uint8_t*)0x7fff001fe915 = 0x0;
    *(uint8_t*)0x7fff001fe914 = 0x0;
    *(uint8_t*)0x7fff001fe913 = 0x0;
    *(uint8_t*)0x7fff001fe912 = 0x0;
    *(uint8_t*)0x7fff001fe911 = 0x0;
    *(uint64_t*)0x7fff001fe910 = v7933;

    // 0x14080c593: mov qword ptr [rbp - 0x518], rsi
    *(uint8_t*)0x7fff001fe91f = 0x0;
    *(uint8_t*)0x7fff001fe91e = 0x0;
    *(uint8_t*)0x7fff001fe91d = 0x0;
    *(uint8_t*)0x7fff001fe91c = 0x0;
    *(uint8_t*)0x7fff001fe91b = 0x0;
    *(uint8_t*)0x7fff001fe91a = 0x0;
    *(uint8_t*)0x7fff001fe919 = 0x0;
    *(uint64_t*)0x7fff001fe918 = v7997;

    // 0x14080c5c2: mov byte ptr [rbp - 0x1b], sil
    *(uint8_t*)0x7fff001fee15 = 0x0;

    // 0x14080c5c6: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c5cf: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080c5d9: mov qword ptr [rbp - 0x3b8], rax
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v8126;

    // 0x14080c60b: mov qword ptr [rbp - 0x558], rcx
    *(uint8_t*)0x7fff001fe8df = 0x0;
    *(uint8_t*)0x7fff001fe8de = 0x0;
    *(uint8_t*)0x7fff001fe8dd = 0x0;
    *(uint8_t*)0x7fff001fe8dc = 0x0;
    *(uint8_t*)0x7fff001fe8db = 0x0;
    *(uint8_t*)0x7fff001fe8da = 0x0;
    *(uint8_t*)0x7fff001fe8d9 = 0x0;
    *(uint64_t*)0x7fff001fe8d8 = v8179;

    // 0x14080c62d: mov dword ptr [rbp - 0x368], edx
    *(uint8_t*)0x7fff001feacb = 0xe6;
    *(uint8_t*)0x7fff001feaca = 0x31;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint8_t*)0x7fff001feac8 = 0x0;
    *(uint32_t*)0x7fff001feac8 = 0xe6310000;

    // 0x14080c636: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c63f: mov qword ptr [rbp - 0x420], rax
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint64_t*)0x7fff001fea10 = v8259;

    // 0x14080c6cd: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c6d5: mov dword ptr [rbp - 0x33c], ecx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x1;
    *(uint32_t*)0x7fff001feaf4 = 0x1;

    // 0x14080c6eb: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v8352;

    // 0x14080c714: mov qword ptr [rbp - 0x160], r10
    *(uint64_t*)0x7fff001fecd0 = v8390;

    // 0x14080c727: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c72f: mov dword ptr [rbp - 0x338], ecx
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint8_t*)0x7fff001feaf8 = 0x1;
    *(uint32_t*)0x7fff001feaf8 = 0x1;

    // 0x14080c76e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c779: mov dword ptr [rbp - 0x334], ecx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x1;
    *(uint32_t*)0x7fff001feafc = 0x1;

    // 0x14080c7ab: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8670;

    // 0x14080c7ef: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8760;

    // 0x14080c7fd: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v8787;

    // 0x14080c814: mov qword ptr [rbp - 0x508], rdx
    *(uint8_t*)0x7fff001fe92f = 0x0;
    *(uint8_t*)0x7fff001fe92e = 0x0;
    *(uint8_t*)0x7fff001fe92d = 0x0;
    *(uint8_t*)0x7fff001fe92c = 0x0;
    *(uint8_t*)0x7fff001fe92b = 0x0;
    *(uint8_t*)0x7fff001fe92a = 0x0;
    *(uint8_t*)0x7fff001fe929 = 0x0;
    *(uint64_t*)0x7fff001fe928 = v8816;

    // 0x14080c82e: mov qword ptr [rbp - 0x218], rsi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v8859;

    // 0x14080c838: mov dword ptr [rbp - 0x118], esi
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x14080c851: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8916;

    // 0x14080c873: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v8959;

    // 0x14080c891: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9000;

    // 0x14080c916: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v9155;

    // 0x14080c927: mov qword ptr [rbp - 0x168], rsi
    *(uint64_t*)0x7fff001fecc8 = v9175;

    // 0x14080c936: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v9196;

    // 0x14080c948: mov qword ptr [rbp - 0x5c8], rcx
    *(uint8_t*)0x7fff001fe86f = 0x0;
    *(uint8_t*)0x7fff001fe86e = 0x0;
    *(uint8_t*)0x7fff001fe86d = 0x0;
    *(uint8_t*)0x7fff001fe86c = 0x0;
    *(uint8_t*)0x7fff001fe86b = 0x0;
    *(uint8_t*)0x7fff001fe86a = 0x0;
    *(uint8_t*)0x7fff001fe869 = 0x0;
    *(uint64_t*)0x7fff001fe868 = v9218;

    // 0x14080c962: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c969: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v9264;

    // 0x14080c974: mov qword ptr [rbp - 0x5e0], rsi
    *(uint8_t*)0x7fff001fe857 = 0x0;
    *(uint8_t*)0x7fff001fe856 = 0x0;
    *(uint8_t*)0x7fff001fe855 = 0x0;
    *(uint8_t*)0x7fff001fe854 = 0x0;
    *(uint8_t*)0x7fff001fe853 = 0x0;
    *(uint8_t*)0x7fff001fe852 = 0x0;
    *(uint8_t*)0x7fff001fe851 = 0x0;
    *(uint64_t*)0x7fff001fe850 = v9277;

    // 0x14080c985: mov qword ptr [rbp - 0x1f8], r15
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint64_t*)0x7fff001fec38 = v9094;

    // 0x14080c9b7: mov qword ptr [rbp - 0x2e0], r14
    *(uint64_t*)0x7fff001feb50 = v9236;

    // 0x14080c9ca: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c9d3: mov qword ptr [rbp - 0x5e8], rcx
    *(uint8_t*)0x7fff001fe84f = 0x0;
    *(uint8_t*)0x7fff001fe84e = 0x0;
    *(uint8_t*)0x7fff001fe84d = 0x0;
    *(uint8_t*)0x7fff001fe84c = 0x0;
    *(uint8_t*)0x7fff001fe84b = 0x0;
    *(uint8_t*)0x7fff001fe84a = 0x0;
    *(uint8_t*)0x7fff001fe849 = 0x0;
    *(uint64_t*)0x7fff001fe848 = v9391;

    // 0x14080ca08: mov qword ptr [rbp - 0x158], rsi
    *(uint64_t*)0x7fff001fecd8 = v9453;

    // 0x14080ca22: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080ca2b: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v9501;

    // 0x14080ca39: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v9518;

    // 0x14080ca4a: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v9540;

    // 0x14080ca5d: mov dword ptr [rbp - 0x2fc], ecx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint32_t*)0x7fff001feb34 = 0x0;

    // 0x14080ca6c: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v9592;

    // 0x14080ca83: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v9633;

    // 0x14080cac8: mov qword ptr [rbp - 0x188], r10
    *(uint64_t*)0x7fff001feca8 = v9716;

    // 0x14080caf3: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v9762;

    // 0x14080cb03: mov qword ptr [rbp - 0x610], rsi
    *(uint8_t*)0x7fff001fe827 = 0x0;
    *(uint8_t*)0x7fff001fe826 = 0x0;
    *(uint8_t*)0x7fff001fe825 = 0x0;
    *(uint8_t*)0x7fff001fe824 = 0x0;
    *(uint8_t*)0x7fff001fe823 = 0x0;
    *(uint8_t*)0x7fff001fe822 = 0x0;
    *(uint8_t*)0x7fff001fe821 = 0x0;
    *(uint64_t*)0x7fff001fe820 = v9789;

    // 0x14080cb11: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v9809;

    // 0x14080cb1f: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080cb27: mov qword ptr [rbp - 0x3f8], rax
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint64_t*)0x7fff001fea38 = v9859;

    // 0x14080cb5a: mov qword ptr [rbp - 0x180], rsi
    *(uint64_t*)0x7fff001fecb0 = v9929;

    // 0x14080cb89: mov dword ptr [rbp - 0x358], r10d
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint8_t*)0x7fff001fead8 = 0x0;
    *(uint32_t*)0x7fff001fead8 = 0x0;

    // 0x14080cb96: mov dword ptr [rbp - 0x48], edx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x14080cba2: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080cbaa: mov qword ptr [rbp - 0x3e8], rax
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v10047;

    // 0x14080cbe4: mov qword ptr [rbp - 0x500], r10
    *(uint8_t*)0x7fff001fe937 = 0x0;
    *(uint8_t*)0x7fff001fe936 = 0x0;
    *(uint8_t*)0x7fff001fe935 = 0x0;
    *(uint8_t*)0x7fff001fe934 = 0x0;
    *(uint8_t*)0x7fff001fe933 = 0x0;
    *(uint8_t*)0x7fff001fe932 = 0x0;
    *(uint8_t*)0x7fff001fe931 = 0x0;
    *(uint64_t*)0x7fff001fe930 = v10115;

    // 0x14080cc22: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080cc28: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080cc33: mov qword ptr [rbp - 0x388], rax
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v10248;

    // 0x14080cc6f: mov qword ptr [rbp - 0x1e8], rbx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v10320;

    // 0x14080cc97: mov qword ptr [rbp - 0x648], r11
    *(uint8_t*)0x7fff001fe7ef = 0x0;
    *(uint8_t*)0x7fff001fe7ee = 0x0;
    *(uint8_t*)0x7fff001fe7ed = 0x0;
    *(uint8_t*)0x7fff001fe7ec = 0x0;
    *(uint8_t*)0x7fff001fe7eb = 0x0;
    *(uint8_t*)0x7fff001fe7ea = 0x0;
    *(uint8_t*)0x7fff001fe7e9 = 0x0;
    *(uint64_t*)0x7fff001fe7e8 = v10367;

    // 0x14080ccab: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080ccb4: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v10419;

    // 0x14080cd36: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080cd3f: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v10581;

    // 0x14080cd50: mov qword ptr [rbp - 0x2a8], r9
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v10448;

    // 0x14080cd7f: mov qword ptr [rbp - 0x2b0], rdi
    *(uint8_t*)0x7fff001feb87 = 0x3d;
    *(uint8_t*)0x7fff001feb86 = 0x4f;
    *(uint8_t*)0x7fff001feb85 = 0x39;
    *(uint8_t*)0x7fff001feb84 = 0x8;
    *(uint64_t*)0x7fff001feb80 = v10542;

    // 0x14080cd92: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080cdd1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080cddf: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v10774;

    // 0x14080cde9: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v10792;

    // 0x14080cdf9: mov dword ptr [rbp - 0x150], ecx
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x14080ce0c: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080ce12: cmp r8b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080ce1e: mov dword ptr [rbp - 0xf4], esi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x14080ce48: mov qword ptr [rbp - 0x148], rsi
    *(uint64_t*)0x7fff001fece8 = v10964;

    // 0x14080ce55: mov qword ptr [rbp - 0x4f0], rcx
    *(uint8_t*)0x7fff001fe947 = 0x0;
    *(uint8_t*)0x7fff001fe946 = 0x0;
    *(uint8_t*)0x7fff001fe945 = 0x0;
    *(uint8_t*)0x7fff001fe944 = 0x0;
    *(uint8_t*)0x7fff001fe943 = 0x0;
    *(uint8_t*)0x7fff001fe942 = 0x0;
    *(uint8_t*)0x7fff001fe941 = 0x0;
    *(uint64_t*)0x7fff001fe940 = v10981;

    // 0x14080ce68: mov dword ptr [rbp - 0x120], esi
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x14080ce7a: mov byte ptr [rbp - 0x1c], bl
    *(uint8_t*)0x7fff001fee14 = 0x0;

    // 0x14080ce7d: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080ce82: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080ce8e: mov qword ptr [rbp - 0x3c8], rcx
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v11088;

    // 0x14080ce98: mov dword ptr [rbp - 0x2f8], ecx
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint8_t*)0x7fff001feb38 = 0x0;
    *(uint32_t*)0x7fff001feb38 = 0x0;

    // 0x14080cea1: mov qword ptr [rbp - 0x618], rax
    *(uint8_t*)0x7fff001fe81f = 0x0;
    *(uint8_t*)0x7fff001fe81e = 0x0;
    *(uint8_t*)0x7fff001fe81d = 0x0;
    *(uint8_t*)0x7fff001fe81c = 0x0;
    *(uint8_t*)0x7fff001fe81b = 0x0;
    *(uint8_t*)0x7fff001fe81a = 0x0;
    *(uint8_t*)0x7fff001fe819 = 0x0;
    *(uint64_t*)0x7fff001fe818 = v11115;

    // 0x14080cecf: mov qword ptr [rbp - 0x390], rdx
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v11172;

    // 0x14080cf0d: mov byte ptr [rbp - 0x1e], bl
    *(uint8_t*)0x7fff001fee12 = 0x0;

    // 0x14080cf10: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080cf16: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080cf23: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11318;

    // 0x14080cf54: mov qword ptr [rbp - 0x1d0], r10
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v11382;

    // 0x14080cf84: mov byte ptr [rbp - 0x20], bl
    *(uint8_t*)0x7fff001fee10 = 0x0;

    // 0x14080cf87: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080cf8d: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080cf9a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v11510;

    // 0x14080cfd6: mov qword ptr [rbp - 0x4f8], r11
    *(uint8_t*)0x7fff001fe93f = 0x0;
    *(uint8_t*)0x7fff001fe93e = 0x0;
    *(uint8_t*)0x7fff001fe93d = 0x0;
    *(uint8_t*)0x7fff001fe93c = 0x0;
    *(uint8_t*)0x7fff001fe93b = 0x0;
    *(uint8_t*)0x7fff001fe93a = 0x0;
    *(uint8_t*)0x7fff001fe939 = 0x0;
    *(uint64_t*)0x7fff001fe938 = v11589;

    // 0x14080cfe4: mov qword ptr [rbp - 0x5f0], rsi
    *(uint8_t*)0x7fff001fe847 = 0x0;
    *(uint8_t*)0x7fff001fe846 = 0x0;
    *(uint8_t*)0x7fff001fe845 = 0x0;
    *(uint8_t*)0x7fff001fe844 = 0x0;
    *(uint8_t*)0x7fff001fe843 = 0x0;
    *(uint8_t*)0x7fff001fe842 = 0x0;
    *(uint8_t*)0x7fff001fe841 = 0x0;
    *(uint64_t*)0x7fff001fe840 = v11602;

    // 0x14080cfef: mov qword ptr [rbp - 0x290], r11
    *(uint64_t*)0x7fff001feba0 = v11622;

    // 0x14080d003: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d00c: mov qword ptr [rbp - 0x3d0], rax
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v11679;

    // 0x14080d017: mov qword ptr [rbp - 0x278], rax
    *(uint64_t*)0x7fff001febb8 = v11692;

    // 0x14080d04f: mov dword ptr [rbp - 0x280], esi
    *(uint32_t*)0x7fff001febb0 = 0x0;

    // 0x14080d059: mov qword ptr [rbp - 0x270], r11
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v11763;

    // 0x14080d079: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d082: mov qword ptr [rbp - 0x4d8], rax
    *(uint8_t*)0x7fff001fe95f = 0x0;
    *(uint8_t*)0x7fff001fe95e = 0x0;
    *(uint8_t*)0x7fff001fe95d = 0x0;
    *(uint8_t*)0x7fff001fe95c = 0x0;
    *(uint8_t*)0x7fff001fe95b = 0x0;
    *(uint8_t*)0x7fff001fe95a = 0x0;
    *(uint8_t*)0x7fff001fe959 = 0x0;
    *(uint64_t*)0x7fff001fe958 = v11829;

    // 0x14080d08d: mov qword ptr [rbp - 0x268], rax
    *(uint64_t*)0x7fff001febc8 = v11842;

    // 0x14080d0b6: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v11895;

    // 0x14080d0e2: mov byte ptr [rbp - 0x21], bl
    *(uint8_t*)0x7fff001fee0f = 0x0;

    // 0x14080d0e5: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d0e9: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080d0f3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v12010;

    // 0x14080d129: mov qword ptr [rbp - 0x380], r10
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v12080;

    // 0x14080d151: mov qword ptr [rbp - 0x5f8], rsi
    *(uint8_t*)0x7fff001fe83f = 0x0;
    *(uint8_t*)0x7fff001fe83e = 0x0;
    *(uint8_t*)0x7fff001fe83d = 0x0;
    *(uint8_t*)0x7fff001fe83c = 0x0;
    *(uint8_t*)0x7fff001fe83b = 0x0;
    *(uint8_t*)0x7fff001fe83a = 0x0;
    *(uint8_t*)0x7fff001fe839 = 0x0;
    *(uint64_t*)0x7fff001fe838 = v12127;

    // 0x14080d163: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d16b: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v12177;

    // 0x14080d1f6: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d1fc: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v12345;

    // 0x14080d20d: mov qword ptr [rbp - 0x298], rbx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint64_t*)0x7fff001feb98 = v12219;

    // 0x14080d236: mov qword ptr [rbp - 0x2a0], r11
    *(uint8_t*)0x7fff001feb97 = 0xfb;
    *(uint8_t*)0x7fff001feb96 = 0xb0;
    *(uint8_t*)0x7fff001feb95 = 0xd6;
    *(uint8_t*)0x7fff001feb94 = 0x70;
    *(uint8_t*)0x7fff001feb93 = 0xf0;
    *(uint8_t*)0x7fff001feb92 = 0x8c;
    *(uint8_t*)0x7fff001feb91 = 0x99;
    *(uint64_t*)0x7fff001feb90 = v12306;

    // 0x14080d24c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d252: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12455;

    // 0x14080d291: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d297: mov qword ptr [rbp - 0x3a8], rcx
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v12543;

    // 0x14080d2c0: mov dword ptr [rbp - 0x140], esi
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x14080d2db: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d2fe: mov qword ptr [rbp - 0x3c0], r10
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v12696;

    // 0x14080d323: mov dword ptr [rbp - 0x2ec], esi
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint32_t*)0x7fff001feb44 = 0x0;

    // 0x14080d338: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d340: mov dword ptr [rbp - 0x2e8], eax
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint8_t*)0x7fff001feb48 = 0x0;
    *(uint32_t*)0x7fff001feb48 = 0x0;

    // 0x14080d367: mov dword ptr [rbp - 0x2e4], ebx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint32_t*)0x7fff001feb4c = 0x0;

    // 0x14080d37c: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v11247;

    // 0x14080d39a: mov byte ptr [rbp - 0x19], bl
    *(uint8_t*)0x7fff001fee17 = 0x0;

    // 0x14080d39d: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d3a3: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080d3b0: mov dword ptr [rbp - 0x1b4], eax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint32_t*)0x7fff001fec7c = 0x0;

    // 0x14080d3dd: mov qword ptr [rbp - 0x1c8], r8
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v13059;

    // 0x14080d40c: mov byte ptr [rbp - 0x1f], bl
    *(uint8_t*)0x7fff001fee11 = 0x0;

    // 0x14080d40f: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d413: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080d41e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13180;

    // 0x14080d443: mov qword ptr [rbp - 0x398], r8
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v13239;

    // 0x14080d45a: mov dword ptr [rbp - 0x35c], r10d
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint32_t*)0x7fff001fead4 = 0x0;

    // 0x14080d464: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d46d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v13312;

    // 0x14080d494: mov qword ptr [rbp - 0x378], rsi
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v13365;

    // 0x14080d4c1: mov byte ptr [rbp - 0x1d], bl
    *(uint8_t*)0x7fff001fee13 = 0x0;

    // 0x14080d4c4: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d4c9: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080d4d5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v13480;

    // 0x14080d50a: mov qword ptr [rbp - 0x4d0], rsi
    *(uint8_t*)0x7fff001fe967 = 0x0;
    *(uint8_t*)0x7fff001fe966 = 0x0;
    *(uint8_t*)0x7fff001fe965 = 0x0;
    *(uint8_t*)0x7fff001fe964 = 0x0;
    *(uint8_t*)0x7fff001fe963 = 0x0;
    *(uint8_t*)0x7fff001fe962 = 0x0;
    *(uint8_t*)0x7fff001fe961 = 0x0;
    *(uint64_t*)0x7fff001fe960 = v13555;

    // 0x14080d514: mov dword ptr [rbp - 0x310], edx
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint8_t*)0x7fff001feb20 = 0x0;
    *(uint32_t*)0x7fff001feb20 = 0x0;

    // 0x14080d51e: mov qword ptr [rbp - 0x4c8], rsi
    *(uint8_t*)0x7fff001fe96f = 0x0;
    *(uint8_t*)0x7fff001fe96e = 0x0;
    *(uint8_t*)0x7fff001fe96d = 0x0;
    *(uint8_t*)0x7fff001fe96c = 0x0;
    *(uint8_t*)0x7fff001fe96b = 0x0;
    *(uint8_t*)0x7fff001fe96a = 0x0;
    *(uint8_t*)0x7fff001fe969 = 0x0;
    *(uint64_t*)0x7fff001fe968 = v13582;

    // 0x14080d53c: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d544: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v13646;

    // 0x14080d558: mov qword ptr [rbp - 0x4c0], rsi
    *(uint8_t*)0x7fff001fe977 = 0x0;
    *(uint8_t*)0x7fff001fe976 = 0x0;
    *(uint8_t*)0x7fff001fe975 = 0x0;
    *(uint8_t*)0x7fff001fe974 = 0x0;
    *(uint8_t*)0x7fff001fe973 = 0x0;
    *(uint8_t*)0x7fff001fe972 = 0x0;
    *(uint8_t*)0x7fff001fe971 = 0x0;
    *(uint64_t*)0x7fff001fe970 = v13667;

    // 0x14080d580: mov qword ptr [rbp - 0x4e0], r9
    *(uint8_t*)0x7fff001fe957 = 0x0;
    *(uint8_t*)0x7fff001fe956 = 0x0;
    *(uint8_t*)0x7fff001fe955 = 0x0;
    *(uint8_t*)0x7fff001fe954 = 0x0;
    *(uint8_t*)0x7fff001fe953 = 0x0;
    *(uint8_t*)0x7fff001fe952 = 0x0;
    *(uint8_t*)0x7fff001fe951 = 0x0;
    *(uint64_t*)0x7fff001fe950 = v13713;

    // 0x14080d5a3: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v13758;

    // 0x14080d5aa: cmp r12b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d5bc: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v13799;

    // 0x14080d647: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d650: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v13971;

    // 0x14080d664: mov qword ptr [rbp - 0x260], r15
    *(uint64_t*)0x7fff001febd0 = v13885;

    // 0x14080d693: mov qword ptr [rbp - 0x258], r8
    *(uint64_t*)0x7fff001febd8 = v13952;

    // 0x14080d6a6: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d6af: mov qword ptr [rbp - 0x5b8], rcx
    *(uint8_t*)0x7fff001fe87f = 0x0;
    *(uint8_t*)0x7fff001fe87e = 0x0;
    *(uint8_t*)0x7fff001fe87d = 0x0;
    *(uint8_t*)0x7fff001fe87c = 0x0;
    *(uint8_t*)0x7fff001fe87b = 0x0;
    *(uint8_t*)0x7fff001fe87a = 0x0;
    *(uint8_t*)0x7fff001fe879 = 0x0;
    *(uint64_t*)0x7fff001fe878 = v14087;

    // 0x14080d6ef: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d6fa: mov qword ptr [rbp - 0x5b0], rax
    *(uint8_t*)0x7fff001fe887 = 0x0;
    *(uint8_t*)0x7fff001fe886 = 0x0;
    *(uint8_t*)0x7fff001fe885 = 0x0;
    *(uint8_t*)0x7fff001fe884 = 0x0;
    *(uint8_t*)0x7fff001fe883 = 0x0;
    *(uint8_t*)0x7fff001fe882 = 0x0;
    *(uint8_t*)0x7fff001fe881 = 0x0;
    *(uint64_t*)0x7fff001fe880 = v14172;

    // 0x14080d70b: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v14194;

    // 0x14080d724: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v14228;

    // 0x14080d72b: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v14246;

    // 0x14080d768: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v14327;

    // 0x14080d778: cmp qword ptr [rbp - 0x30], rax
    *(bytes<0>*)<sym> = 0x1a4fadf5481d4856;

    // 0x14080d77f: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v14363;

    // 0x14080d7ea: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v14477;

    // 0x14080d812: mov qword ptr [rbp - 0x170], rbx
    *(uint64_t*)0x7fff001fecc0 = v14524;

    // 0x14080d827: mov qword ptr [rbp - 0x168], rbx
    *(uint64_t*)0x7fff001fecc8 = v14555;

    // 0x14080d842: mov qword ptr [rbp - 0x4b8], rbx
    *(uint8_t*)0x7fff001fe97f = 0xee;
    *(uint8_t*)0x7fff001fe97e = 0x82;
    *(uint8_t*)0x7fff001fe97d = 0x6;
    *(uint8_t*)0x7fff001fe97c = 0xa5;
    *(uint8_t*)0x7fff001fe97b = 0xe6;
    *(uint8_t*)0x7fff001fe97a = 0xc1;
    *(uint8_t*)0x7fff001fe979 = 0x5f;
    *(uint64_t*)0x7fff001fe978 = v14584;

    // 0x14080d857: mov qword ptr [rbp - 0x4b0], rbx
    *(uint8_t*)0x7fff001fe987 = 0x0;
    *(uint8_t*)0x7fff001fe986 = 0x0;
    *(uint8_t*)0x7fff001fe985 = 0x0;
    *(uint8_t*)0x7fff001fe984 = 0x0;
    *(uint8_t*)0x7fff001fe983 = 0x0;
    *(uint8_t*)0x7fff001fe982 = 0x3;
    *(uint8_t*)0x7fff001fe981 = 0xba;
    *(uint64_t*)0x7fff001fe980 = v14615;

    // 0x14080d872: mov qword ptr [rbp - 0x4a8], rbx
    *(uint8_t*)0x7fff001fe98f = 0x6b;
    *(uint8_t*)0x7fff001fe98e = 0xba;
    *(uint8_t*)0x7fff001fe98d = 0x1a;
    *(uint8_t*)0x7fff001fe98c = 0x4c;
    *(uint8_t*)0x7fff001fe98b = 0x1;
    *(uint8_t*)0x7fff001fe98a = 0x91;
    *(uint8_t*)0x7fff001fe989 = 0x89;
    *(uint64_t*)0x7fff001fe988 = v14644;

    // 0x14080d887: mov qword ptr [rbp - 0x4a0], rbx
    *(uint8_t*)0x7fff001fe997 = 0x0;
    *(uint8_t*)0x7fff001fe996 = 0x0;
    *(uint8_t*)0x7fff001fe995 = 0x0;
    *(uint8_t*)0x7fff001fe994 = 0x0;
    *(uint8_t*)0x7fff001fe993 = 0x1;
    *(uint8_t*)0x7fff001fe992 = 0xae;
    *(uint8_t*)0x7fff001fe991 = 0xe8;
    *(uint64_t*)0x7fff001fe990 = v14675;

    // 0x14080d89f: mov qword ptr [rbp - 0x498], r11
    *(uint8_t*)0x7fff001fe99f = 0x71;
    *(uint8_t*)0x7fff001fe99e = 0x52;
    *(uint8_t*)0x7fff001fe99d = 0xc5;
    *(uint8_t*)0x7fff001fe99c = 0xf1;
    *(uint8_t*)0x7fff001fe99b = 0x3;
    *(uint8_t*)0x7fff001fe99a = 0x91;
    *(uint8_t*)0x7fff001fe999 = 0xaf;
    *(uint64_t*)0x7fff001fe998 = v14702;

    // 0x14080d8b4: mov qword ptr [rbp - 0x490], r11
    *(uint8_t*)0x7fff001fe9a7 = 0x0;
    *(uint8_t*)0x7fff001fe9a6 = 0x0;
    *(uint8_t*)0x7fff001fe9a5 = 0x0;
    *(uint8_t*)0x7fff001fe9a4 = 0x0;
    *(uint8_t*)0x7fff001fe9a3 = 0x0;
    *(uint8_t*)0x7fff001fe9a2 = 0xe2;
    *(uint8_t*)0x7fff001fe9a1 = 0xa5;
    *(uint64_t*)0x7fff001fe9a0 = v14733;

    // 0x14080d8d2: mov dword ptr [rbp - 0x2f4], ecx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint32_t*)0x7fff001feb3c = 0x0;

    // 0x14080d9b1: mov qword ptr [rbp - 0x488], r15
    *(uint8_t*)0x7fff001fe9af = 0x14;
    *(uint8_t*)0x7fff001fe9ae = 0x8;
    *(uint8_t*)0x7fff001fe9ad = 0xc2;
    *(uint8_t*)0x7fff001fe9ac = 0xae;
    *(uint8_t*)0x7fff001fe9ab = 0xd4;
    *(uint8_t*)0x7fff001fe9aa = 0x4f;
    *(uint8_t*)0x7fff001fe9a9 = 0x70;
    *(uint64_t*)0x7fff001fe9a8 = v15019;

    // 0x14080d9c6: mov qword ptr [rbp - 0x480], r15
    *(uint8_t*)0x7fff001fe9b7 = 0x0;
    *(uint8_t*)0x7fff001fe9b6 = 0x0;
    *(uint8_t*)0x7fff001fe9b5 = 0x0;
    *(uint8_t*)0x7fff001fe9b4 = 0x0;
    *(uint8_t*)0x7fff001fe9b3 = 0xa;
    *(uint8_t*)0x7fff001fe9b2 = 0x4;
    *(uint8_t*)0x7fff001fe9b1 = 0x61;
    *(uint64_t*)0x7fff001fe9b0 = v15050;

    // 0x14080d9e1: mov qword ptr [rbp - 0x478], r15
    *(uint8_t*)0x7fff001fe9bf = 0x45;
    *(uint8_t*)0x7fff001fe9be = 0xfb;
    *(uint8_t*)0x7fff001fe9bd = 0xc1;
    *(uint8_t*)0x7fff001fe9bc = 0xe3;
    *(uint8_t*)0x7fff001fe9bb = 0x44;
    *(uint8_t*)0x7fff001fe9ba = 0x9e;
    *(uint8_t*)0x7fff001fe9b9 = 0xf9;
    *(uint64_t*)0x7fff001fe9b8 = v15079;

    // 0x14080d9f6: mov qword ptr [rbp - 0x470], r15
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x0;
    *(uint8_t*)0x7fff001fe9c4 = 0x0;
    *(uint8_t*)0x7fff001fe9c3 = 0x4;
    *(uint8_t*)0x7fff001fe9c2 = 0x5f;
    *(uint8_t*)0x7fff001fe9c1 = 0xbc;
    *(uint64_t*)0x7fff001fe9c0 = v15110;

    // 0x14080da11: mov qword ptr [rbp - 0x468], r15
    *(uint8_t*)0x7fff001fe9cf = 0x16;
    *(uint8_t*)0x7fff001fe9ce = 0x9d;
    *(uint8_t*)0x7fff001fe9cd = 0x65;
    *(uint8_t*)0x7fff001fe9cc = 0xe2;
    *(uint8_t*)0x7fff001fe9cb = 0xad;
    *(uint8_t*)0x7fff001fe9ca = 0x84;
    *(uint8_t*)0x7fff001fe9c9 = 0x4;
    *(uint64_t*)0x7fff001fe9c8 = v15139;

    // 0x14080da26: mov qword ptr [rbp - 0x460], r15
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x0;
    *(uint8_t*)0x7fff001fe9d4 = 0x0;
    *(uint8_t*)0x7fff001fe9d3 = 0xb;
    *(uint8_t*)0x7fff001fe9d2 = 0x4e;
    *(uint8_t*)0x7fff001fe9d1 = 0xb2;
    *(uint64_t*)0x7fff001fe9d0 = v15170;

    // 0x14080da4f: mov qword ptr [rbp - 0x458], rax
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x2;
    *(uint8_t*)0x7fff001fe9da = 0x98;
    *(uint8_t*)0x7fff001fe9d9 = 0x5;
    *(uint64_t*)0x7fff001fe9d8 = v15219;

    // 0x14080da69: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v15254;

    // 0x14080da7b: mov qword ptr [rbp - 0x180], r15
    *(uint64_t*)0x7fff001fecb0 = v15269;

    // 0x14080da90: mov dword ptr [rbp - 0x2f0], r12d
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint8_t*)0x7fff001feb40 = 0x0;
    *(uint32_t*)0x7fff001feb40 = 0x0;

    // 0x14080daf4: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v15419;

    // 0x14080db09: mov qword ptr [rbp - 0x4e8], rcx
    *(uint8_t*)0x7fff001fe94f = 0x0;
    *(uint8_t*)0x7fff001fe94e = 0x0;
    *(uint8_t*)0x7fff001fe94d = 0x0;
    *(uint8_t*)0x7fff001fe94c = 0x0;
    *(uint8_t*)0x7fff001fe94b = 0x0;
    *(uint8_t*)0x7fff001fe94a = 0x0;
    *(uint8_t*)0x7fff001fe949 = 0x0;
    *(uint64_t*)0x7fff001fe948 = v15446;

    // 0x14080db78: mov qword ptr [rbp - 0x110], r11
    *(uint64_t*)0x7fff001fed20 = v15597;

    // 0x14080dba1: mov qword ptr [rbp - 0x150], r10
    *(uint64_t*)0x7fff001fece0 = v15646;

    // 0x14080dc0b: movups xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001fe78f = 0x0;
    *(uint8_t*)0x7fff001fe78e = 0x0;
    *(uint8_t*)0x7fff001fe78d = 0x0;
    *(uint8_t*)0x7fff001fe78c = 0x0;
    *(uint8_t*)0x7fff001fe78b = 0x0;
    *(uint8_t*)0x7fff001fe78a = 0x0;
    *(uint8_t*)0x7fff001fe789 = 0x0;
    *(uint8_t*)0x7fff001fe788 = 0x0;
    *(uint8_t*)0x7fff001fe787 = 0x0;
    *(uint8_t*)0x7fff001fe786 = 0x0;
    *(uint8_t*)0x7fff001fe785 = 0x0;
    *(uint8_t*)0x7fff001fe784 = 0x0;
    *(uint8_t*)0x7fff001fe783 = 0x0;
    *(uint8_t*)0x7fff001fe782 = 0x0;
    *(uint8_t*)0x7fff001fe781 = 0x0;
    *(uint128_t*)0x7fff001fe780 = 0x0;

    // 0x14080dc44: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v15820;

    // 0x14080dc6e: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v15868;

    // 0x14080dcf5: mov qword ptr [rbp - 0x148], rdi
    *(uint64_t*)0x7fff001fece8 = v16029;

    // 0x14080dd06: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v16050;

    // 0x14080dd27: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v16088;

    // 0x14080df01: and qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = 0x0;

    // 0x14080df14: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080df3b: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v16523;

    // 0x14080df45: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v16541;

    // 0x14080df5a: mov dword ptr [rbp - 0x270], r8d
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint32_t*)0x7fff001febc0 = 0x0;

    // 0x14080e194: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v17214;

    // 0x14080e1ca: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xe7;
    *(uint64_t*)0x7fff001fecc0 = v17277;

    // 0x14080e269: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x23;
    *(uint8_t*)0x7fff001fecc9 = 0xce;
    *(uint64_t*)0x7fff001fecc8 = v17443;

    // 0x14080e338: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v17682;

    // 0x14080e39f: mov qword ptr [rbp - 0x2e0], r9
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x8;
    *(uint64_t*)0x7fff001feb50 = v17807;

    // 0x14080e3b3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v17824;

    // 0x14080e3c6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd09813fdc8082c0a;

    // 0x14080e3cf: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v17867;

    // 0x14080e40f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x12d3d03eb7dbb3f2;

    // 0x14080e415: mov byte ptr [rbp - 0xf4], bl
    *(uint8_t*)0x7fff001fed3c = 0x0;

    // 0x14080e45b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x9eab26b83cac13f5;

    // 0x14080e461: mov dword ptr [rbp - 0x1f8], edx
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x14080e47f: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v18060;

    // 0x14080e4ac: mov qword ptr [rbp - 0xc0], r15
    *(uint64_t*)0x7fff001fed70 = v18109;

    // 0x14080e4d9: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v18158;

    // 0x14080e509: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v18209;

    // 0x14080e5ee: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v18463;

    // 0x14080e712: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v18740;

    // 0x14080e720: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v18757;

    // 0x14080e72b: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v18775;

    // 0x14080e735: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v18621;

    // 0x14080e73d: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v18801;

    // 0x14080e752: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v18824;

    // 0x14080e7ef: mov qword ptr [rbp - 0x2d8], r8
    *(uint8_t*)0x7fff001feb5f = t365;
    *(uint8_t*)0x7fff001feb5e = t366;
    *(uint8_t*)0x7fff001feb5d = t367;
    *(uint8_t*)0x7fff001feb5c = t368;
    *(uint8_t*)0x7fff001feb5b = t369;
    *(uint8_t*)0x7fff001feb5a = t370;
    *(uint8_t*)0x7fff001feb59 = t371;
    *(uint64_t*)0x7fff001feb58 = v18990;

    // 0x14080e826: and eax, r10d
    *(bytes<0>*)<sym> = t372;

    // 0x14080e829: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t373;
    *(uint8_t*)0x7fff001fed7e = t374;
    *(uint8_t*)0x7fff001fed7d = t375;
    *(uint8_t*)0x7fff001fed7c = t376;
    *(uint8_t*)0x7fff001fed7b = t377;
    *(uint8_t*)0x7fff001fed7a = t378;
    *(uint8_t*)0x7fff001fed79 = t379;
    *(uint64_t*)0x7fff001fed78 = v19077;

    // 0x14080e841: cmp r14, rcx
    *(bytes<0>*)<sym> = t380;

    // 0x14080e88b: cmp rdi, rcx
    *(bytes<0>*)<sym> = t381;

    // 0x14080e891: mov r8d, edx
    *(bytes<0>*)<sym> = t382;

    // 0x14080e894: mov dword ptr [rbp - 0x2b0], edx
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint32_t*)0x7fff001feb80 = t382;

    // 0x14080e8de: cmp rdi, rcx
    *(bytes<0>*)<sym> = t383;

    // 0x14080e8e4: mov dword ptr [rbp - 0x178], eax
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = t384;

    // 0x14080e959: movzx ebx, bl
    *(bytes<0>*)<sym> = t385;
    *(bytes<0>*)<sym> = t386;

    // 0x14080e96b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v19446;

    // 0x14080e989: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = t387;
    *(uint8_t*)0x7fff001feb66 = t388;
    *(uint8_t*)0x7fff001feb65 = t389;
    *(uint8_t*)0x7fff001feb64 = t390;
    *(uint8_t*)0x7fff001feb63 = t391;
    *(uint8_t*)0x7fff001feb62 = t392;
    *(uint8_t*)0x7fff001feb61 = t393;
    *(uint64_t*)0x7fff001feb60 = v19474;

    // 0x14080e9a3: mov qword ptr [rbp - 0x268], r9
    *(uint8_t*)0x7fff001febcf = t394;
    *(uint8_t*)0x7fff001febce = t395;
    *(uint8_t*)0x7fff001febcd = t396;
    *(uint8_t*)0x7fff001febcc = t397;
    *(uint8_t*)0x7fff001febcb = t398;
    *(uint8_t*)0x7fff001febca = t399;
    *(uint8_t*)0x7fff001febc9 = t400;
    *(uint64_t*)0x7fff001febc8 = v19095;

    // 0x14080e9ba: and ebx, dword ptr [rbp - 0x178]
    *(bytes<0>*)<sym> = t401;

    // 0x14080e9c0: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t402;
    *(uint8_t*)0x7fff001fedae = t403;
    *(uint8_t*)0x7fff001fedad = t404;
    *(uint8_t*)0x7fff001fedac = t405;
    *(uint8_t*)0x7fff001fedab = t406;
    *(uint8_t*)0x7fff001fedaa = t407;
    *(uint8_t*)0x7fff001feda9 = t408;
    *(uint64_t*)0x7fff001feda8 = v19556;

    // 0x14080e9cb: mov qword ptr [rbp - 0x260], r15
    *(uint8_t*)0x7fff001febd7 = t409;
    *(uint8_t*)0x7fff001febd6 = t410;
    *(uint8_t*)0x7fff001febd5 = t411;
    *(uint8_t*)0x7fff001febd4 = t412;
    *(uint8_t*)0x7fff001febd3 = t413;
    *(uint8_t*)0x7fff001febd2 = t414;
    *(uint8_t*)0x7fff001febd1 = t415;
    *(uint64_t*)0x7fff001febd0 = v19574;

    // 0x14080e9d6: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = t416;
    *(uint8_t*)0x7fff001fecde = t417;
    *(uint8_t*)0x7fff001fecdd = t418;
    *(uint8_t*)0x7fff001fecdc = t419;
    *(uint8_t*)0x7fff001fecdb = t420;
    *(uint8_t*)0x7fff001fecda = t421;
    *(uint8_t*)0x7fff001fecd9 = t422;
    *(uint64_t*)0x7fff001fecd8 = v19589;

    // 0x14080ea02: mov qword ptr [rbp - 0x258], rsi
    *(uint8_t*)0x7fff001febdf = t423;
    *(uint8_t*)0x7fff001febde = t424;
    *(uint8_t*)0x7fff001febdd = t425;
    *(uint8_t*)0x7fff001febdc = t426;
    *(uint8_t*)0x7fff001febdb = t427;
    *(uint8_t*)0x7fff001febda = t428;
    *(uint8_t*)0x7fff001febd9 = t429;
    *(uint64_t*)0x7fff001febd8 = v19648;

    // 0x14080ea24: cmp rdi, rcx
    *(bytes<0>*)<sym> = t430;

    // 0x14080ea6b: cmp r9, rcx
    *(bytes<0>*)<sym> = t431;

    // 0x14080ea75: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v19767;

    // 0x14080eaba: cmp rdi, rcx
    *(bytes<0>*)<sym> = t432;

    // 0x14080eac1: mov dword ptr [rbp - 0x298], r11d
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint32_t*)0x7fff001feb98 = t433;

    // 0x14080eb35: movzx r9d, bl
    *(bytes<0>*)<sym> = t434;
    *(bytes<0>*)<sym> = t435;

    // 0x14080eb4e: mov qword ptr [rbp - 0x100], rbx
    *(uint64_t*)0x7fff001fed30 = v20011;

    // 0x14080eb6c: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = t436;
    *(uint8_t*)0x7fff001feb6e = t437;
    *(uint8_t*)0x7fff001feb6d = t438;
    *(uint8_t*)0x7fff001feb6c = t439;
    *(uint8_t*)0x7fff001feb6b = t440;
    *(uint8_t*)0x7fff001feb6a = t441;
    *(uint8_t*)0x7fff001feb69 = t442;
    *(uint64_t*)0x7fff001feb68 = v20039;

    // 0x14080ebdc: and r9d, r11d
    *(bytes<0>*)<sym> = t443;

    // 0x14080ebe6: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t444;
    *(uint8_t*)0x7fff001fedd6 = t445;
    *(uint8_t*)0x7fff001fedd5 = t446;
    *(uint8_t*)0x7fff001fedd4 = t447;
    *(uint8_t*)0x7fff001fedd3 = t448;
    *(uint8_t*)0x7fff001fedd2 = t449;
    *(uint8_t*)0x7fff001fedd1 = t450;
    *(uint64_t*)0x7fff001fedd0 = v20195;

    // 0x14080ebf7: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x31;
    *(uint8_t*)0x7fff001fee26 = 0xa0;
    *(uint8_t*)0x7fff001fee25 = 0x5b;
    *(uint8_t*)0x7fff001fee24 = 0xf2;
    *(uint8_t*)0x7fff001fee23 = 0x59;
    *(uint8_t*)0x7fff001fee22 = 0x9d;
    *(uint8_t*)0x7fff001fee21 = 0x4c;
    *(uint64_t*)0x7fff001fee20 = v20216;

    // 0x14080ec08: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x5d;
    *(uint8_t*)0x7fff001fecee = 0xf6;
    *(uint8_t*)0x7fff001feced = 0x2a;
    *(uint8_t*)0x7fff001fecec = 0x48;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x73;
    *(uint8_t*)0x7fff001fece9 = 0x66;
    *(uint64_t*)0x7fff001fece8 = v20236;

    // 0x14080ec7e: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t451;
    *(uint8_t*)0x7fff001fedde = t452;
    *(uint8_t*)0x7fff001feddd = t453;
    *(uint8_t*)0x7fff001feddc = t454;
    *(uint8_t*)0x7fff001feddb = t455;
    *(uint8_t*)0x7fff001fedda = t456;
    *(uint8_t*)0x7fff001fedd9 = t457;
    *(uint64_t*)0x7fff001fedd8 = v20377;

    // 0x14080eca3: mov qword ptr [rbp - 0x2c0], rbx
    *(uint8_t*)0x7fff001feb77 = t458;
    *(uint8_t*)0x7fff001feb76 = t459;
    *(uint8_t*)0x7fff001feb75 = t460;
    *(uint8_t*)0x7fff001feb74 = t461;
    *(uint8_t*)0x7fff001feb73 = t462;
    *(uint8_t*)0x7fff001feb72 = t463;
    *(uint8_t*)0x7fff001feb71 = t464;
    *(uint64_t*)0x7fff001feb70 = v20451;

    // 0x14080ecce: mov qword ptr [rbp - 0x288], r12
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v19996;

    // 0x14080ed16: mov qword ptr [rbp - 0x2b8], r15
    *(uint8_t*)0x7fff001feb7f = t465;
    *(uint8_t*)0x7fff001feb7e = t466;
    *(uint8_t*)0x7fff001feb7d = t467;
    *(uint8_t*)0x7fff001feb7c = t468;
    *(uint8_t*)0x7fff001feb7b = t469;
    *(uint8_t*)0x7fff001feb7a = t470;
    *(uint8_t*)0x7fff001feb79 = t471;
    *(uint64_t*)0x7fff001feb78 = v20637;

    // 0x14080ed20: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v20656;

    // 0x14080ed4f: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t472;
    *(uint8_t*)0x7fff001fed86 = t473;
    *(uint8_t*)0x7fff001fed85 = t474;
    *(uint8_t*)0x7fff001fed84 = t475;
    *(uint8_t*)0x7fff001fed83 = t476;
    *(uint8_t*)0x7fff001fed82 = t477;
    *(uint8_t*)0x7fff001fed81 = t478;
    *(uint64_t*)0x7fff001fed80 = v20184;

    // 0x14080ed5d: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t479;
    *(uint8_t*)0x7fff001fecd6 = t480;
    *(uint8_t*)0x7fff001fecd5 = t481;
    *(uint8_t*)0x7fff001fecd4 = t482;
    *(uint8_t*)0x7fff001fecd3 = t483;
    *(uint8_t*)0x7fff001fecd2 = t484;
    *(uint8_t*)0x7fff001fecd1 = t485;
    *(uint64_t*)0x7fff001fecd0 = v20730;

    // 0x14080ed80: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t486;
    *(uint8_t*)0x7fff001fecde = t487;
    *(uint8_t*)0x7fff001fecdd = t488;
    *(uint8_t*)0x7fff001fecdc = t489;
    *(uint8_t*)0x7fff001fecdb = t490;
    *(uint8_t*)0x7fff001fecda = t491;
    *(uint8_t*)0x7fff001fecd9 = t492;
    *(uint64_t*)0x7fff001fecd8 = v20761;

    // 0x14080ed95: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t493;
    *(uint8_t*)0x7fff001fec86 = t494;
    *(uint8_t*)0x7fff001fec85 = t495;
    *(uint8_t*)0x7fff001fec84 = t496;
    *(uint8_t*)0x7fff001fec83 = t497;
    *(uint8_t*)0x7fff001fec82 = t498;
    *(uint8_t*)0x7fff001fec81 = t499;
    *(uint64_t*)0x7fff001fec80 = v20782;

    // 0x14080eda0: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v20801;

    // 0x14080eda9: lea r10d, [r11 + rax]
    *(bytes<0>*)<sym> = t500;

    // 0x14080edad: and r10d, 0x3ffffff
    *(bytes<0>*)<sym> = t501;

    // 0x14080edbd: cmp r10d, eax
    *(bytes<0>*)<sym> = t502;

    // 0x14080edc3: add ecx, ebx
    *(bytes<0>*)<sym> = t503;

    // 0x14080edd6: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t504;

    // 0x14080edf3: mov qword ptr [rbp - 0x280], rax
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v20920;

    // 0x14080eeac: and r8d, ebx
    *(bytes<0>*)<sym> = t505;

    // 0x14080eeaf: add r8d, r11d
    *(bytes<0>*)<sym> = t506;

    // 0x14080ef05: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t507;
    *(uint8_t*)0x7fff001fed36 = t508;
    *(uint8_t*)0x7fff001fed35 = t509;
    *(uint8_t*)0x7fff001fed34 = t510;
    *(uint8_t*)0x7fff001fed33 = t511;
    *(uint8_t*)0x7fff001fed32 = t512;
    *(uint8_t*)0x7fff001fed31 = t513;
    *(uint64_t*)0x7fff001fed30 = v21238;

    // 0x14080ef16: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = t514;
    *(uint8_t*)0x7fff001fec86 = t515;
    *(uint8_t*)0x7fff001fec85 = t516;
    *(uint8_t*)0x7fff001fec84 = t517;
    *(uint8_t*)0x7fff001fec83 = t518;
    *(uint8_t*)0x7fff001fec82 = t519;
    *(uint8_t*)0x7fff001fec81 = t520;
    *(uint64_t*)0x7fff001fec80 = v21268;

    // 0x14080f1ce: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v22076;
```
