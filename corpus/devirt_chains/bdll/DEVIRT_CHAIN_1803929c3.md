# Devirtualized pseudocode — chain bdll_1803929c3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803929c3` |
| seed | `0x9144c9288856e891` |
| insns_emulated | `9625` |
| expected_insns | `5704` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa7a9e26ed3948c00` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 6129 |
| raw mem_writes | 9303 |
| stmts after lifting | 9654 |
| constant-only writes before fold | 7158 |
| constant-only writes after fold  | 7158 |
| byte-stores coalesced | 463 |
| stmts killed by DCE | 5937 |
| CSE duplicate RHS avoided | 77 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.06 |

## Final register state (meta.final_regs)

```
   rax = 0xa7a9e26ed394751e
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef68
   rip = 0xa7a9e26ed3948c02
```

## CSE common sub-expressions

```
    t1 = (v2813 * v2792)
    t2 = (v2967 * v2792)
    t3 = (v2969 + v2782)
    t4 = (v2979 + 0xfffffffffffffca0)
    t5 = (v2995 - v2806)
    t6 = (v3011 + v3003)
    t7 = (v3023 + v2806)
    t8 = (v3031 + v3122)
    t9 = (v3743 - v3658)
   t10 = (v3759 + v3751)
   t11 = (v3781 + v3658)
   t12 = (v16555 - v16551)
   t13 = (v16565 + v16557)
   t14 = zext<?>(v16953)
   t15 = zext<?>(v16958)
   t16 = (v16966 >> 0x1e)
   t17 = concat(0x0, ((v16995 == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v17003)
   t19 = (v17006 << 0x1e)
   t20 = (v17008 | v16959)
   t21 = (v17022 >> 0x3c)
   t22 = concat(extract<63:8>(v16959), ((v17047 == 1) ? 0x1 : 0x0))
   t23 = concat(0x0, (((v16995 == 1) ? 0x1 : 0x0) & ((v17047 == 1) ? 0x1 : 0x0)))
   t24 = concat(0x0, ((((v16995 == 1) ? 0x1 : 0x0) & ((v17047 == 1) ? 0x1 : 0x0)) + extract<7:0>(v17024)))
   t25 = zext<?>(v17067)
   t26 = (v17068 << 0x3c)
   t27 = (v17015 & v17077)
   t28 = (v17079 | v17070)
   t29 = (v17097 + v16557)
   t30 = (v17112 + v17104)
   t31 = (v16551 - v17086)
   t32 = (v16853 - v17086)
   t33 = (v17144 + v17086)
   t34 = (v17148 - v17144)
   t35 = (v19014 * v18988)
   t36 = -(v18988)
   t37 = (v19071 + v19052)
   t38 = (v19034 + v19089)
   t39 = -(v19089)
   t40 = (v19118 + v19093)
   t41 = (v19506 + v19498)
   t42 = (v19535 + v19498)
   t43 = (v19537 - v19522)
   t44 = (v19557 - v19522)
   t45 = (v19490 + v19573)
   t46 = (v19597 - v19573)
   t47 = (v19589 + v19607)
   t48 = (v19599 - v19607)
   t49 = (v19629 + v19613)
   t50 = zext<?>(v19656)
   t51 = zext<?>(v19665)
   t52 = concat(0x0, ((v19682 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v19692)
   t54 = (v19701 << 0x1e)
   t55 = (v19666 | v19703)
   t56 = concat(extract<63:8>(v19703), ((v19722 == 1) ? 0x1 : 0x0))
   t57 = concat(0x0, (((v19682 == 1) ? 0x1 : 0x0) & ((v19722 == 1) ? 0x1 : 0x0)))
   t58 = concat(0x0, ((((v19682 == 1) ? 0x1 : 0x0) & ((v19722 == 1) ? 0x1 : 0x0)) + v17039))
   t59 = (v19710 & v19454)
   t60 = zext<?>(v19749)
   t61 = (v19750 << 0x3c)
   t62 = (v19741 | v19752)
   t63 = -(v19759)
   t64 = (v19794 * v19796)
   t65 = (v19802 * v19796)
   t66 = (v19796 + v19786)
   t67 = (v19798 + v19786)
   t68 = (v19824 - v19818)
   t69 = (v19808 - v19818)
   t70 = (v19804 + v19786)
   t71 = (v19870 - v19818)
   t72 = (v19786 + v19890)
   t73 = (v19897 - v19818)
   t74 = (v19862 + v19818)
   t75 = (v19953 + v19977)
   t76 = (v19961 - v19987)
   t77 = (v19969 + v19987)
   t78 = (v19999 + v20007)
   t79 = (v20207 - v19905)
   t80 = (v20217 + v20209)
   t81 = (v20460 >> 0x30)
   t82 = (v20489 >> 0x18)
   t83 = zext<?>(v20498)
   t84 = zext<?>(v20528)
   t85 = zext<?>(v20541)
   t86 = concat(0x0, (((~(v20558) & ~(v20562)) == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v20566)
   t88 = zext<?>(v20603)
   t89 = concat(0x0, (((~(v20643) & ~(v20647)) == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v20651)
   t91 = concat(0x0, ((v20666 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v20670)
   t93 = zext<?>(v20678)
   t94 = zext<?>(v20692)
   t95 = zext<?>(v20719)
   t96 = zext<?>(v20735)
   t97 = zext<?>(v20778)
   t98 = zext<?>(v20883)
   t99 = zext<?>(v20912)
  t100 = zext<?>(v20920)
  t101 = concat(0x0, (((~(v20953) & ~(v20957)) == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v20968)
  t103 = zext<?>(v20981)
  t104 = concat(0x0, (((~(v20998) & ~(v21002)) == 1) ? 0x1 : 0x0))
  t105 = concat(0x0, ((v21025 == 1) ? 0x1 : 0x0))
  t106 = (v20768 << 0x18)
  t107 = (v20736 | v21029)
  t108 = (v20900 << 0x30)
  t109 = (v21036 & v21050)
  t110 = (v21052 | v21043)
  t111 = (v21068 ^ v21066)
  t112 = (v21070 * v21066)
  t113 = concat(extract<63:8>(v20720), 0xec)
  t114 = zext<?>(v21085)
  t115 = (v21081 >> 0x2c)
  t116 = (v21095 >> 0x3c)
  t117 = (v21088 >> (zext<64>(extract<7:0>(v21097)) & 0x3f))
  t118 = (v21113 ^ v21111)
  t119 = (v21115 * v21111)
  t120 = zext<?>(v21128)
  t121 = (v21126 >> 0x2c)
  t122 = (v21138 >> 0x3c)
  t123 = (v21131 >> (zext<64>(extract<7:0>(v21140)) & 0x3f))
  t124 = (v21156 ^ v21154)
  t125 = (v21158 * v21154)
  t126 = zext<?>(v21171)
  t127 = (v21169 >> 0x2c)
  t128 = (v21181 >> 0x3c)
  t129 = (v21174 >> (zext<64>(extract<7:0>(v21183)) & 0x3f))
  t130 = (v21059 ^ v21197)
  t131 = (v21199 * v21197)
  t132 = zext<?>(v21212)
  t133 = (v21210 >> 0x2c)
  t134 = (v21222 >> 0x3c)
  t135 = (v21215 >> (zext<64>(extract<7:0>(v21224)) & 0x3f))
  t136 = zext<?>(v21238)
  t137 = zext<?>(v21246)
  t138 = zext<?>(v21254)
  t139 = zext<?>(v21265)
  t140 = zext<?>(v21273)
  t141 = concat(0x0, extract<7:0>(v21273))
  t142 = concat(extract<63:8>(v21290), (extract<7:0>(v21273) ^ extract<7:0>(v20920)))
  t143 = concat(extract<63:8>(v21290), ((extract<7:0>(v21273) ^ extract<7:0>(v20920)) & extract<7:0>(v21273)))
  t144 = concat(extract<63:8>(v21290), (((extract<7:0>(v21273) ^ extract<7:0>(v20920)) & extract<7:0>(v21273)) ^ extract<7:0>(v20920)))
  t145 = (v21104 ^ v21077)
  t146 = (v21313 * v21320)
  t147 = (v21147 ^ v21122)
  t148 = (v21326 * v21333)
  t149 = (v21335 ^ v21322)
  t150 = (v21346 ^ v21339)
  t151 = (v21190 ^ v21165)
  t152 = (v21355 * v21362)
  t153 = (v21364 ^ v21322)
  t154 = (v21375 ^ v21368)
  t155 = (v21377 | v21348)
  t156 = (v21231 ^ v21206)
  t157 = (v21391 * v21197)
  t158 = (v21398 ^ v21322)
  t159 = (v21409 ^ v21402)
  t160 = (v21411 | v21384)
  t161 = concat(extract<63:8>(v21290), ~((((extract<7:0>(v21273) ^ extract<7:0>(v20920)) & extract<7:0>(v21273)) ^ extract<7:0>(v20920))))
  t162 = concat(extract<63:8>(v21402), ((v21423 == 0) ? 0x1 : 0x0))
  t163 = concat(extract<63:8>(v21402), (((v21423 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v21273) ^ extract<7:0>(v20920)) & extract<7:0>(v21273)) ^ extract<7:0>(v20920)))))
  t164 = concat(extract<63:8>(v21274), (extract<7:0>(v21273) ^ (((v21423 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v21273) ^ extract<7:0>(v20920)) & extract<7:0>(v21273)) ^ extract<7:0>(v20920))))))
  t165 = concat(extract<63:8>(v21274), ((extract<7:0>(v21273) ^ (((v21423 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v21273) ^ extract<7:0>(v20920)) & extract<7:0>(v21273)) ^ extract<7:0>(v20920))))) & extract<7:0>(v21273)))
  t166 = concat(extract<63:8>(v21274), (((extract<7:0>(v21273) ^ (((v21423 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v21273) ^ extract<7:0>(v20920)) & extract<7:0>(v21273)) ^ extract<7:0>(v20920))))) & extract<7:0>(v21273)) ^ (((v21423 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v21273) ^ extract<7:0>(v20920)) & extract<7:0>(v21273)) ^ extract<7:0>(v20920))))))
  t167 = zext<?>(v21469)
  t168 = (v21472 * v21487)
  t169 = (v21489 + v21517)
  t170 = (v31551 ^ v31549)
  t171 = (v31553 * v31549)
  t172 = (v31564 >> 0x3c)
  t173 = (v31584 >> 0x20)
  t174 = zext<?>(v31595)
  t175 = (v31588 >> (zext<64>(extract<7:0>(v31566)) & 0x3f))
  t176 = (v31598 ^ v31560)
  t177 = (v31605 * v31549)
  t178 = (v31618 ^ v31616)
  t179 = (v31620 * v31616)
  t180 = (v31631 >> 0x3c)
  t181 = (v31640 >> 0x20)
  t182 = zext<?>(v31653)
  t183 = (v31646 >> (zext<64>(extract<7:0>(v31633)) & 0x3f))
  t184 = (v31656 ^ v31627)
  t185 = (v31330 ^ v31670)
  t186 = (v31685 * v31670)
  t187 = (v31696 >> 0x3c)
  t188 = (v31705 >> 0x20)
  t189 = zext<?>(v31720)
  t190 = (v31713 >> (zext<64>(extract<7:0>(v31698)) & 0x3f))
  t191 = (v31663 * v31616)
  t192 = (v31736 ^ v31734)
  t193 = (v31738 * v31734)
  t194 = (v31749 >> 0x3c)
  t195 = (v31758 >> 0x20)
  t196 = zext<?>(v31769)
  t197 = (v31762 >> (zext<64>(extract<7:0>(v31751)) & 0x3f))
  t198 = (v31723 ^ v31692)
  t199 = (v31779 * v31670)
  t200 = (v31772 ^ v31745)
  t201 = (v31790 * v31734)
  t202 = (v31612 ^ v31730)
  t203 = (v31786 ^ v31730)
  t204 = (v31797 ^ v31730)
  t205 = concat(0x0, ((v31855 == 1) ? 0x1 : 0x0))
  t206 = concat(0x0, ((v31855 == 0) ? 0x1 : 0x0))
  t207 = concat(0x0, ((v31890 == 1) ? 0x1 : 0x0))
  t208 = concat(0x0, ((v31890 == 0) ? 0x1 : 0x0))
  t209 = concat(0x0, ((v31936 == 1) ? 0x1 : 0x0))
  t210 = concat(0x0, ((v31936 == 0) ? 0x1 : 0x0))
  t211 = (v32368 | v32361)
  t212 = (v31866 | v32370)
  t213 = (v32422 * v32415)
  t214 = (v32428 + v32424)
  t215 = (v32545 + v32547)
  t216 = (v32551 & v32549)
  t217 = (v32560 >> 0x2a)
  t218 = zext<?>(v32577)
  t219 = (v32578 << 0x2a)
  t220 = (v32553 - v32453)
  t221 = (v32593 + v32586)
  t222 = (v32545 - v32453)
  t223 = (v32618 + v32611)
  t224 = (v32626 - v32634)
  t225 = (v32646 + v32638)
  t226 = (v32634 + v33706)
  t227 = zext<?>(v33896)
  t228 = zext<?>(v33901)
  t229 = zext<?>(v33904)
  t230 = zext<?>(v33912)
  t231 = zext<?>(v33915)
  t232 = zext<?>(v33934)
  t233 = zext<?>(v33942)
  t234 = (v33965 ^ v33963)
  t235 = (v33967 * v33963)
  t236 = (v33978 >> 0x3c)
  t237 = concat(extract<63:8>(v33974), 0xa0)
  t238 = (v33987 >> 0x20)
  t239 = zext<?>(v34000)
  t240 = (v33993 >> (zext<64>(extract<7:0>(v33980)) & 0x3f))
  t241 = (v34003 ^ v33989)
  t242 = (v34010 * v33963)
  t243 = (v34017 ^ v31730)
  t244 = zext<?>(v34030)
  t245 = (v34070 + v34021)
  t246 = (v34021 - v33888)
  t247 = (v34099 - v34064)
  t248 = (v34115 + v34107)
  t249 = concat(extract<63:8>(v34001), 0x2e)
  t250 = (v34117 * v33950)
  t251 = (v34064 + v34187)
  t252 = (v34191 + v33888)
  t253 = (v34227 - v34187)
  t254 = (v34243 - v34193)
  t255 = (v34267 + v34259)
  t256 = (v34193 + v34078)
  t257 = (v34293 + v34285)
  t258 = (v34364 * v34366)
  t259 = (v34366 * v34389)
  t260 = (v34395 * v34385)
  t261 = (v34385 * v34362)
  t262 = (v34401 + v34391)
  t263 = (v34481 * v34483)
  t264 = (v34062 | v33943)
  t265 = (v34383 | v34536)
  t266 = (v34543 * v34483)
  t267 = (v34556 * v34554)
  t268 = (v34558 + v34485)
  t269 = (v34550 * v34479)
  t270 = (v34574 * v34483)
  t271 = (v34483 * v34554)
  t272 = (v34576 + v34584)
  t273 = (v34586 + v34570)
  t274 = (v34580 + v34570)
  t275 = (v34584 - v34672)
  t276 = (v34674 * v34536)
  t277 = -(v34672)
  t278 = (v34682 + v34672)
  t279 = (v34694 - v34682)
  t280 = (v34397 + v34368)
  t281 = (v34499 + v34737)
  t282 = (v34897 - v34904)
  t283 = (v34914 + v34906)
  t284 = zext<?>(v35206)
  t285 = zext<?>(v35289)
  t286 = zext<?>(v35294)
  t287 = zext<?>(v35303)
  t288 = zext<?>(v35441)
  t289 = zext<?>(v35446)
  t290 = zext<?>(v35459)
  t291 = zext<?>(v35485)
  t292 = zext<?>(v35488)
  t293 = zext<?>(v35493)
  t294 = (v35483 >> 0x20)
  t295 = zext<?>(v35516)
  t296 = zext<?>(v35525)
  t297 = zext<?>(v35530)
  t298 = (v35584 * v33943)
  t299 = (v35574 - v35592)
  t300 = (v35604 + v35596)
  t301 = (v35626 + v35618)
  t302 = (v35664 + v35592)
  t303 = (v35696 + v35688)
  t304 = (v35698 + v34307)
  t305 = (v35942 * v35940)
  t306 = (v35948 >> 0x20)
  t307 = (v35957 >> 0x3c)
  t308 = (v35950 >> (zext<64>(extract<7:0>(v35959)) & 0x3f))
  t309 = (v35966 ^ v35944)
  t310 = (v35977 * v35940)
  t311 = (v35986 ^ v35924)
  t312 = (v35984 * v35990)
  t313 = (v35975 ^ v35924)
  t314 = (v36020 ^ v36016)
  t315 = (v35973 * v35990)
  t316 = (v35932 ^ v35924)
  t317 = (v36038 ^ v36034)
  t318 = (v35930 * v35990)
  t319 = (v36052 ^ v35928)
  t320 = (v35938 * v35990)
  t321 = -(v36063)
  t322 = (v36079 * v35990)
  t323 = -(v36081)
  t324 = (v36097 * v35990)
  t325 = -(v36099)
  t326 = (v35936 * v35990)
  t327 = -(v36115)
  t328 = (v35934 * v35990)
  t329 = (v36135 - v36131)
  t330 = extract<63:56>(v2059)
  t331 = extract<55:48>(v2059)
  t332 = extract<47:40>(v2059)
  t333 = extract<39:32>(v2059)
  t334 = extract<31:24>(v2059)
  t335 = extract<23:16>(v2059)
  t336 = extract<15:8>(v2059)
  t337 = extract<63:56>(v2050)
  t338 = extract<55:48>(v2050)
  t339 = extract<47:40>(v2050)
  t340 = extract<39:32>(v2050)
  t341 = extract<31:24>(v2050)
  t342 = extract<23:16>(v2050)
  t343 = extract<15:8>(v2050)
  t344 = extract<63:56>(v2056)
  t345 = extract<55:48>(v2056)
  t346 = extract<47:40>(v2056)
  t347 = extract<39:32>(v2056)
  t348 = extract<31:24>(v2056)
  t349 = extract<23:16>(v2056)
  t350 = extract<15:8>(v2056)
  t351 = extract<63:56>(v2048)
  t352 = extract<55:48>(v2048)
  t353 = extract<47:40>(v2048)
  t354 = extract<39:32>(v2048)
  t355 = extract<31:24>(v2048)
  t356 = extract<23:16>(v2048)
  t357 = extract<15:8>(v2048)
  t358 = extract<63:56>(v2049)
  t359 = extract<55:48>(v2049)
  t360 = extract<47:40>(v2049)
  t361 = extract<39:32>(v2049)
  t362 = extract<31:24>(v2049)
  t363 = extract<23:16>(v2049)
  t364 = extract<15:8>(v2049)
  t365 = extract<63:56>(v2055)
  t366 = extract<55:48>(v2055)
  t367 = extract<47:40>(v2055)
  t368 = extract<39:32>(v2055)
  t369 = extract<31:24>(v2055)
  t370 = extract<23:16>(v2055)
  t371 = extract<15:8>(v2055)
  t372 = extract<63:56>(v2054)
  t373 = extract<55:48>(v2054)
  t374 = extract<47:40>(v2054)
  t375 = extract<39:32>(v2054)
  t376 = extract<31:24>(v2054)
  t377 = extract<23:16>(v2054)
  t378 = extract<15:8>(v2054)
  t379 = extract<63:56>(v2051)
  t380 = extract<55:48>(v2051)
  t381 = extract<47:40>(v2051)
  t382 = extract<39:32>(v2051)
  t383 = extract<31:24>(v2051)
  t384 = extract<23:16>(v2051)
  t385 = extract<15:8>(v2051)
  t386 = extract<63:56>(v2247)
  t387 = extract<55:48>(v2247)
  t388 = extract<47:40>(v2247)
  t389 = extract<39:32>(v2247)
  t390 = extract<31:24>(v2247)
  t391 = extract<23:16>(v2247)
  t392 = extract<15:8>(v2247)
  t393 = extract<63:56>(v2058)
  t394 = extract<55:48>(v2058)
  t395 = extract<47:40>(v2058)
  t396 = extract<39:32>(v2058)
  t397 = extract<31:24>(v2058)
  t398 = extract<23:16>(v2058)
  t399 = extract<15:8>(v2058)
  t400 = extract<63:56>(v2053)
  t401 = extract<55:48>(v2053)
  t402 = extract<47:40>(v2053)
  t403 = extract<39:32>(v2053)
  t404 = extract<31:24>(v2053)
  t405 = extract<23:16>(v2053)
  t406 = extract<15:8>(v2053)
  t407 = extract<63:56>(v2057)
  t408 = extract<55:48>(v2057)
  t409 = extract<47:40>(v2057)
  t410 = extract<39:32>(v2057)
  t411 = extract<31:24>(v2057)
  t412 = extract<23:16>(v2057)
  t413 = extract<15:8>(v2057)
  t414 = extract<63:56>(v2792)
  t415 = extract<55:48>(v2792)
  t416 = extract<47:40>(v2792)
  t417 = extract<39:32>(v2792)
  t418 = extract<31:24>(v2792)
  t419 = extract<23:16>(v2792)
  t420 = extract<15:8>(v2792)
  t421 = extract<63:56>(v2815)
  t422 = extract<55:48>(v2815)
  t423 = extract<47:40>(v2815)
  t424 = extract<39:32>(v2815)
  t425 = extract<31:24>(v2815)
  t426 = extract<23:16>(v2815)
  t427 = extract<15:8>(v2815)
  t428 = extract<63:56>(v3539)
  t429 = extract<55:48>(v3539)
  t430 = extract<47:40>(v3539)
  t431 = extract<39:32>(v3539)
  t432 = extract<31:24>(v3539)
  t433 = extract<23:16>(v3539)
  t434 = extract<15:8>(v3539)
  t435 = extract<63:56>(v3593)
  t436 = extract<55:48>(v3593)
  t437 = extract<47:40>(v3593)
  t438 = extract<39:32>(v3593)
  t439 = extract<31:24>(v3593)
  t440 = extract<23:16>(v3593)
  t441 = extract<15:8>(v3593)
  t442 = extract<63:56>(v3619)
  t443 = extract<55:48>(v3619)
  t444 = extract<47:40>(v3619)
  t445 = extract<39:32>(v3619)
  t446 = extract<31:24>(v3619)
  t447 = extract<23:16>(v3619)
  t448 = extract<15:8>(v3619)
  t449 = extract<63:56>(v3645)
  t450 = extract<55:48>(v3645)
  t451 = extract<47:40>(v3645)
  t452 = extract<39:32>(v3645)
  t453 = extract<31:24>(v3645)
  t454 = extract<23:16>(v3645)
  t455 = extract<15:8>(v3645)
  t456 = extract<63:56>(v3658)
  t457 = extract<55:48>(v3658)
  t458 = extract<47:40>(v3658)
  t459 = extract<39:32>(v3658)
  t460 = extract<31:24>(v3658)
  t461 = extract<23:16>(v3658)
  t462 = extract<15:8>(v3658)
  t463 = extract<63:56>(v3836)
  t464 = extract<55:48>(v3836)
  t465 = extract<47:40>(v3836)
  t466 = extract<39:32>(v3836)
  t467 = extract<31:24>(v3836)
  t468 = extract<23:16>(v3836)
  t469 = extract<15:8>(v3836)
  t470 = extract<63:56>(v3853)
  t471 = extract<55:48>(v3853)
  t472 = extract<47:40>(v3853)
  t473 = extract<39:32>(v3853)
  t474 = extract<31:24>(v3853)
  t475 = extract<23:16>(v3853)
  t476 = extract<15:8>(v3853)
  t477 = extract<31:0>((v16553 + v16951))
  t478 = (v16953 & 0x3fffffff)
  t479 = extract<63:56>(v16968)
  t480 = extract<55:48>(v16968)
  t481 = extract<47:40>(v16968)
  t482 = extract<39:32>(v16968)
  t483 = extract<31:24>(v16968)
  t484 = extract<23:16>(v16968)
  t485 = extract<15:8>(v16968)
  t486 = (v16958 - 0x10e8)
  t487 = extract<31:0>((v17001 + v16968))
  t488 = extract<63:56>(v17024)
  t489 = extract<55:48>(v17024)
  t490 = extract<47:40>(v17024)
  t491 = extract<39:32>(v17024)
  t492 = extract<31:24>(v17024)
  t493 = extract<23:16>(v17024)
  t494 = extract<15:8>(v17024)
  t495 = (v17003 & 0x3fffffff)
  t496 = ((((v16995 == 1) ? 0x1 : 0x0) & ((v17047 == 1) ? 0x1 : 0x0)) + extract<7:0>(v17024))
  t497 = zext<?>(v17066)
  t498 = extract<63:56>(v19122)
  t499 = extract<55:48>(v19122)
  t500 = extract<47:40>(v19122)
  t501 = extract<39:32>(v19122)
  t502 = extract<31:24>(v19122)
  t503 = extract<23:16>(v19122)
  t504 = extract<15:8>(v19122)
  t505 = extract<63:56>(v19633)
  t506 = extract<55:48>(v19633)
  t507 = extract<47:40>(v19633)
  t508 = extract<39:32>(v19633)
  t509 = extract<31:24>(v19633)
  t510 = extract<23:16>(v19633)
  t511 = extract<15:8>(v19633)
  t512 = (extract<31:0>(v19654) + 0xff0)
  t513 = (v19656 & 0x3fffffff)
  t514 = (v19665 - 0xff0)
  t515 = (extract<31:0>(v19690) + extract<31:0>(v19688))
  t516 = (v19692 & 0x3fffffff)
  t517 = ((((v19682 == 1) ? 0x1 : 0x0) & ((v19722 == 1) ? 0x1 : 0x0)) + v17039)
  t518 = zext<?>(v19748)
  t519 = extract<63:56>(v20011)
  t520 = extract<55:48>(v20011)
  t521 = extract<47:40>(v20011)
  t522 = extract<39:32>(v20011)
  t523 = extract<31:24>(v20011)
  t524 = extract<23:16>(v20011)
  t525 = extract<15:8>(v20011)
  t526 = extract<63:56>(v20255)
  t527 = extract<55:48>(v20255)
  t528 = extract<47:40>(v20255)
  t529 = extract<39:32>(v20255)
  t530 = extract<31:24>(v20255)
  t531 = extract<23:16>(v20255)
  t532 = extract<15:8>(v20255)
  t533 = extract<63:56>(v20385)
  t534 = extract<55:48>(v20385)
  t535 = extract<47:40>(v20385)
  t536 = extract<39:32>(v20385)
  t537 = extract<31:24>(v20385)
  t538 = extract<23:16>(v20385)
  t539 = extract<15:8>(v20385)
  t540 = extract<63:56>(v20462)
  t541 = extract<55:48>(v20462)
  t542 = extract<47:40>(v20462)
  t543 = extract<39:32>(v20462)
  t544 = extract<31:24>(v20462)
  t545 = extract<23:16>(v20462)
  t546 = extract<15:8>(v20462)
  t547 = extract<31:0>(v20491)
  t548 = extract<31:0>(v20458)
  t549 = (v20528 & 0xffffff)
  t550 = -(v20541)
  t551 = (v20498 + extract<31:0>(v20564))
  t552 = (v20566 & 0xffffff)
  t553 = -(v20603)
  t554 = extract<31:0>((v20564 + v20491))
  t555 = (v20651 & 0xffffff)
  t556 = (extract<31:0>(v20668) & extract<31:0>(v20564))
  t557 = (v20670 | extract<31:0>(v20649))
  t558 = (v20692 & 0xffffff)
  t559 = (v20678 + extract<31:0>(v20462))
  t560 = (v20883 & 0xffff)
  t561 = (v20912 >> 0xf)
  t562 = -(v20719)
  t563 = extract<31:0>(v20959)
  t564 = (extract<31:0>(v20491) + extract<31:0>(v20959))
  t565 = (v20968 & 0xffffff)
  t566 = -(v20981)
  t567 = extract<31:0>(v21004)
  t568 = extract<31:0>(v21083)
  t569 = (extract<31:0>(v21027) & extract<31:0>(v20959))
  t570 = (v21238 | extract<31:0>(v21004))
  t571 = (v21246 + extract<31:0>(v20462))
  t572 = (v21254 & 0xffff)
  t573 = (v21265 >> 0xf)
  t574 = (((extract<7:0>(v21273) ^ (((v21423 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v21273) ^ extract<7:0>(v20920)) & extract<7:0>(v21273)) ^ extract<7:0>(v20920))))) & extract<7:0>(v21273)) ^ (((v21423 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v21273) ^ extract<7:0>(v20920)) & extract<7:0>(v21273)) ^ extract<7:0>(v20920)))))
  t575 = zext<?>(v21468)
  t576 = extract<63:56>(v30365)
  t577 = extract<55:48>(v30365)
  t578 = extract<47:40>(v30365)
  t579 = extract<39:32>(v30365)
  t580 = extract<31:24>(v30365)
  t581 = extract<23:16>(v30365)
  t582 = extract<15:8>(v30365)
  t583 = extract<63:56>(v30378)
  t584 = extract<55:48>(v30378)
  t585 = extract<47:40>(v30378)
  t586 = extract<39:32>(v30378)
  t587 = extract<31:24>(v30378)
  t588 = extract<23:16>(v30378)
  t589 = extract<15:8>(v30378)
  t590 = extract<63:56>(v30391)
  t591 = extract<55:48>(v30391)
  t592 = extract<47:40>(v30391)
  t593 = extract<39:32>(v30391)
  t594 = extract<31:24>(v30391)
  t595 = extract<23:16>(v30391)
  t596 = extract<15:8>(v30391)
  t597 = extract<63:56>(v30460)
  t598 = extract<55:48>(v30460)
  t599 = extract<47:40>(v30460)
  t600 = extract<39:32>(v30460)
  t601 = extract<31:24>(v30460)
  t602 = extract<23:16>(v30460)
  t603 = extract<15:8>(v30460)
  t604 = extract<63:56>(v30754)
  t605 = extract<55:48>(v30754)
  t606 = extract<47:40>(v30754)
  t607 = extract<39:32>(v30754)
  t608 = extract<31:24>(v30754)
  t609 = extract<23:16>(v30754)
  t610 = extract<15:8>(v30754)
  t611 = extract<63:56>(v31292)
  t612 = extract<55:48>(v31292)
  t613 = extract<47:40>(v31292)
  t614 = extract<39:32>(v31292)
  t615 = extract<31:24>(v31292)
  t616 = extract<23:16>(v31292)
  t617 = extract<15:8>(v31292)
  t618 = extract<31:0>(v31566)
  t619 = extract<31:0>(v31633)
  t620 = extract<63:56>(v31330)
  t621 = extract<55:48>(v31330)
  t622 = extract<47:40>(v31330)
  t623 = extract<39:32>(v31330)
  t624 = extract<31:24>(v31330)
  t625 = extract<23:16>(v31330)
  t626 = extract<15:8>(v31330)
  t627 = extract<31:0>(v31698)
  t628 = extract<31:0>(v31751)
  t629 = extract<63:56>(v31730)
  t630 = extract<55:48>(v31730)
  t631 = extract<47:40>(v31730)
  t632 = extract<39:32>(v31730)
  t633 = extract<31:24>(v31730)
  t634 = extract<23:16>(v31730)
  t635 = extract<15:8>(v31730)
  t636 = (v31826 - v31833)
  t637 = extract<31:0>(v31857)
  t638 = (v31819 - v31868)
  t639 = ((v31890 == 1) ? 0x1 : 0x0)
  t640 = extract<31:0>(v31892)
  t641 = (v31812 - v31914)
  t642 = extract<31:0>(v31938)
  t643 = (v32553 - v32547)
  t644 = (extract<31:0>(v32562) + zext<?>(v32571))
  t645 = extract<63:56>(v33243)
  t646 = extract<55:48>(v33243)
  t647 = extract<47:40>(v33243)
  t648 = extract<39:32>(v33243)
  t649 = extract<31:24>(v33243)
  t650 = extract<23:16>(v33243)
  t651 = extract<15:8>(v33243)
  t652 = extract<63:56>(v33269)
  t653 = extract<55:48>(v33269)
  t654 = extract<47:40>(v33269)
  t655 = extract<39:32>(v33269)
  t656 = extract<31:24>(v33269)
  t657 = extract<23:16>(v33269)
  t658 = extract<15:8>(v33269)
  t659 = extract<63:56>(v33282)
  t660 = extract<55:48>(v33282)
  t661 = extract<47:40>(v33282)
  t662 = extract<39:32>(v33282)
  t663 = extract<31:24>(v33282)
  t664 = extract<23:16>(v33282)
  t665 = extract<15:8>(v33282)
  t666 = extract<63:56>(v33295)
  t667 = extract<55:48>(v33295)
  t668 = extract<47:40>(v33295)
  t669 = extract<39:32>(v33295)
  t670 = extract<31:24>(v33295)
  t671 = extract<23:16>(v33295)
  t672 = extract<15:8>(v33295)
  t673 = extract<63:56>(v33308)
  t674 = extract<55:48>(v33308)
  t675 = extract<47:40>(v33308)
  t676 = extract<39:32>(v33308)
  t677 = extract<31:24>(v33308)
  t678 = extract<23:16>(v33308)
  t679 = extract<15:8>(v33308)
  t680 = extract<63:56>(v33321)
  t681 = extract<55:48>(v33321)
  t682 = extract<47:40>(v33321)
  t683 = extract<39:32>(v33321)
  t684 = extract<31:24>(v33321)
  t685 = extract<23:16>(v33321)
  t686 = extract<15:8>(v33321)
  t687 = (v33896 & v33901)
  t688 = (v33901 & v33912)
  t689 = extract<31:24>(v33915)
  t690 = extract<23:16>(v33915)
  t691 = extract<15:8>(v33915)
  t692 = (v33912 & 0x1)
  t693 = (v33904 & v33934)
  t694 = extract<63:56>(v33943)
  t695 = extract<55:48>(v33943)
  t696 = extract<47:40>(v33943)
  t697 = extract<39:32>(v33943)
  t698 = extract<31:24>(v33942)
  t699 = extract<23:16>(v33942)
  t700 = extract<15:8>(v33942)
  t701 = extract<31:0>(v33980)
  t702 = (v33896 & 0x1)
  t703 = extract<31:24>(v34030)
  t704 = extract<23:16>(v34030)
  t705 = extract<15:8>(v34030)
  t706 = extract<7:0>(v34030)
  t707 = extract<63:56>(v34080)
  t708 = extract<55:48>(v34080)
  t709 = extract<47:40>(v34080)
  t710 = extract<39:32>(v34080)
  t711 = extract<31:24>(v34080)
  t712 = extract<23:16>(v34080)
  t713 = extract<15:8>(v34080)
  t714 = extract<63:56>(v34307)
  t715 = extract<55:48>(v34307)
  t716 = extract<47:40>(v34307)
  t717 = extract<39:32>(v34307)
  t718 = extract<31:24>(v34307)
  t719 = extract<23:16>(v34307)
  t720 = extract<15:8>(v34307)
  t721 = extract<63:56>(v34368)
  t722 = extract<55:48>(v34368)
  t723 = extract<47:40>(v34368)
  t724 = extract<39:32>(v34368)
  t725 = extract<31:24>(v34368)
  t726 = extract<23:16>(v34368)
  t727 = extract<15:8>(v34368)
  t728 = extract<63:56>(v34648)
  t729 = extract<55:48>(v34648)
  t730 = extract<47:40>(v34648)
  t731 = extract<39:32>(v34648)
  t732 = extract<31:24>(v34648)
  t733 = extract<23:16>(v34648)
  t734 = extract<15:8>(v34648)
  t735 = extract<63:56>(v34644)
  t736 = extract<55:48>(v34644)
  t737 = extract<47:40>(v34644)
  t738 = extract<39:32>(v34644)
  t739 = extract<31:24>(v34644)
  t740 = extract<23:16>(v34644)
  t741 = extract<15:8>(v34644)
  t742 = extract<63:56>(v34718)
  t743 = extract<55:48>(v34718)
  t744 = extract<47:40>(v34718)
  t745 = extract<39:32>(v34718)
  t746 = extract<31:24>(v34718)
  t747 = extract<23:16>(v34718)
  t748 = extract<15:8>(v34718)
  t749 = extract<63:56>(v34863)
  t750 = extract<55:48>(v34863)
  t751 = extract<47:40>(v34863)
  t752 = extract<39:32>(v34863)
  t753 = extract<31:24>(v34863)
  t754 = extract<23:16>(v34863)
  t755 = extract<15:8>(v34863)
  t756 = extract<63:56>(v34928)
  t757 = extract<55:48>(v34928)
  t758 = extract<47:40>(v34928)
  t759 = extract<39:32>(v34928)
  t760 = extract<31:24>(v34928)
  t761 = extract<23:16>(v34928)
  t762 = extract<15:8>(v34928)
  t763 = (v33915 & v34030)
  t764 = (0x664b3894 * v35206)
  t765 = (0xc7c06c89 - v35289)
  t766 = (v35289 + 0x803f7a81)
  t767 = extract<31:24>(v35303)
  t768 = extract<23:16>(v35303)
  t769 = extract<15:8>(v35303)
  t770 = (0xe716d39e * v35206)
  t771 = (0x46f9be05 - v35441)
  t772 = (v35441 + 0x1)
  t773 = extract<31:24>(v35459)
  t774 = extract<23:16>(v35459)
  t775 = extract<15:8>(v35459)
  t776 = extract<7:0>(v35459)
  t777 = extract<31:0>((0xfffffffff4a0bfb9 + v35483))
  t778 = (v35485 * v35206)
  t779 = (v35488 + 0xb5f4047)
  t780 = extract<31:24>(v35493)
  t781 = extract<23:16>(v35493)
  t782 = extract<15:8>(v35493)
  t783 = (extract<31:0>(v35509) + 0x623de63d)
  t784 = (v35516 * v35206)
  t785 = (v35525 + 0x9dc219c3)
  t786 = extract<31:24>(v35530)
  t787 = extract<23:16>(v35530)
  t788 = extract<15:8>(v35530)
  t789 = extract<7:0>(v35530)
  t790 = extract<63:56>(v35764)
  t791 = extract<55:48>(v35764)
  t792 = extract<47:40>(v35764)
  t793 = extract<39:32>(v35764)
  t794 = extract<31:24>(v35764)
  t795 = extract<23:16>(v35764)
  t796 = extract<15:8>(v35764)
  t797 = extract<63:56>(v35768)
  t798 = extract<55:48>(v35768)
  t799 = extract<47:40>(v35768)
  t800 = extract<31:24>(v35768)
  t801 = extract<23:16>(v35768)
  t802 = extract<15:8>(v35768)
  t803 = extract<63:56>(v35788)
  t804 = extract<55:48>(v35788)
  t805 = extract<47:40>(v35788)
  t806 = extract<39:32>(v35788)
  t807 = extract<31:24>(v35788)
  t808 = extract<23:16>(v35788)
  t809 = extract<15:8>(v35788)
  t810 = extract<63:56>(v35784)
  t811 = extract<55:48>(v35784)
  t812 = extract<47:40>(v35784)
  t813 = extract<39:32>(v35784)
  t814 = extract<31:24>(v35784)
  t815 = extract<23:16>(v35784)
  t816 = extract<15:8>(v35784)
  t817 = extract<63:56>(v35742)
  t818 = extract<55:48>(v35742)
  t819 = extract<47:40>(v35742)
  t820 = extract<39:32>(v35742)
  t821 = extract<31:24>(v35742)
  t822 = extract<23:16>(v35742)
  t823 = extract<15:8>(v35742)
  t824 = extract<63:56>(v35798)
  t825 = extract<55:48>(v35798)
  t826 = extract<47:40>(v35798)
  t827 = extract<39:32>(v35798)
  t828 = extract<31:24>(v35798)
  t829 = extract<23:16>(v35798)
  t830 = extract<15:8>(v35798)
  t831 = extract<63:56>(v35776)
  t832 = extract<55:48>(v35776)
  t833 = extract<47:40>(v35776)
  t834 = extract<39:32>(v35776)
  t835 = extract<31:24>(v35776)
  t836 = extract<23:16>(v35776)
  t837 = extract<15:8>(v35776)
  t838 = extract<63:56>(v35926)
  t839 = extract<55:48>(v35926)
  t840 = extract<47:40>(v35926)
  t841 = extract<39:32>(v35926)
  t842 = extract<31:24>(v35926)
  t843 = extract<23:16>(v35926)
  t844 = extract<15:8>(v35926)
  t845 = extract<7:0>(v36137)
  t846 = (0x2 * extract<7:0>(v36137))
  t847 = (0x3 * extract<7:0>(v36137))
  t848 = (0x4 * extract<7:0>(v36137))
  t849 = (0x5 * extract<7:0>(v36137))
  t850 = (0x6 * extract<7:0>(v36137))
  t851 = (0x7 * extract<7:0>(v36137))
  t852 = (0x8 * extract<7:0>(v36137))
  t853 = (0x9 * extract<7:0>(v36137))
  t854 = (0xa * extract<7:0>(v36137))
  t855 = (0xb * extract<7:0>(v36137))
  t856 = (0xc * extract<7:0>(v36137))
  t857 = (0xd * extract<7:0>(v36137))
  t858 = (0xe * extract<7:0>(v36137))
  t859 = (0xf * extract<7:0>(v36137))
  t860 = (0x10 * extract<7:0>(v36137))
  t861 = (0x11 * extract<7:0>(v36137))
  t862 = (0x12 * extract<7:0>(v36137))
  t863 = (0x13 * extract<7:0>(v36137))
  t864 = (0x14 * extract<7:0>(v36137))
  t865 = (0x15 * extract<7:0>(v36137))
  t866 = (0x16 * extract<7:0>(v36137))
  t867 = (0x17 * extract<7:0>(v36137))
  t868 = (0x18 * extract<7:0>(v36137))
  t869 = (0x19 * extract<7:0>(v36137))
  t870 = (0x1a * extract<7:0>(v36137))
  t871 = (0x1b * extract<7:0>(v36137))
  t872 = (0x1c * extract<7:0>(v36137))
  t873 = (0x1d * extract<7:0>(v36137))
  t874 = (0x1e * extract<7:0>(v36137))
  t875 = (0x1f * extract<7:0>(v36137))
  t876 = (0x20 * extract<7:0>(v36137))
  t877 = (0x21 * extract<7:0>(v36137))
  t878 = (0x22 * extract<7:0>(v36137))
  t879 = (0x23 * extract<7:0>(v36137))
  t880 = (0x24 * extract<7:0>(v36137))
  t881 = (0x25 * extract<7:0>(v36137))
  t882 = (0x26 * extract<7:0>(v36137))
  t883 = (0x27 * extract<7:0>(v36137))
  t884 = (0x28 * extract<7:0>(v36137))
  t885 = (0x29 * extract<7:0>(v36137))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1809c2b58: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18177b94f: mov rbp, rsp
    rbp = v2770;

    // 0x18177b959: mov r11, qword ptr [r12 + 0x78]
    r11 = v2048;

    // 0x18177b95e: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2411;

    // 0x18177b974: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x18177b993: imul rcx, r11
    rcx = t1;

    // 0x18177b99e: mov r9, rcx
    r9 = v2815;

    // 0x18177b9d5: mov r8, rdi
    r8 = v2890;

    // 0x18177ba0c: mov r10, rdi
    r10 = v2952;

    // 0x18177ba20: imul rcx, r11
    rcx = t2;

    // 0x18177ba32: add rcx, rbp
    rcx = t3;

    // 0x18177ba35: add rcx, -0x360
    rcx = t4;

    // 0x18177ba3c: add rdi, rcx
    rdi = v2987;

    // 0x18177ba3f: sub rdi, rax
    rdi = t5;

    // 0x18177ba4c: add rsi, rdi
    rsi = t6;

    // 0x18177ba57: add rdx, r9
    rdx = v2830;

    // 0x18177ba5a: add rdx, rax
    rdx = t7;

    // 0x18177ba5d: or r10, r8
    r10 = v2892;

    // 0x18177ba71: mov r8, rcx
    r8 = v3021;

    // 0x18177ba74: mov r9, rcx
    r9 = v3021;

    // 0x18177ba77: xor r8, rdi
    r8 = v3057;

    // 0x18177ba7e: mov rax, r8
    rax = v3070;

    // 0x18177ba88: mov r13, r14
    r13 = v2802;

    // 0x18177ba93: mov r14, r8
    r14 = v3070;

    // 0x18177baa1: imul rsi, r10
    rsi = v3013;

    // 0x18177baa5: add rdx, rsi
    rdx = t8;

    // 0x18177bab9: mov r8, r9
    r8 = v3061;

    // 0x18177babc: mov r11, r9
    r11 = v3061;

    // 0x18177babf: xor r8, rdi
    r8 = v3145;

    // 0x18177bac6: mov rax, r8
    rax = v3158;

    // 0x18177bacd: mov rsi, r8
    rsi = v3158;

    // 0x18177baf3: xor r9, r8
    r9 = v3202;

    // 0x18177bafa: mov rax, r9
    rax = v3222;

    // 0x18177bb01: mov rdi, r9
    rdi = v3222;

    // 0x18177bb23: mov r10, r11
    r10 = v3149;

    // 0x18177bb26: xor r10, r9
    r10 = v3266;

    // 0x18177bb2d: mov rax, r10
    rax = v3277;

    // 0x18177bb34: mov r11, r10
    r11 = v3277;

    // 0x18177bbd1: mov rcx, r12
    rcx = v2673;

    // 0x18177bbdb: add rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18177bbe7: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18177bbf2: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18177bc27: mov rax, qword ptr [rcx + 0x80]
    rax = v2049;

    // 0x18177bc35: mov rax, qword ptr [rcx + 0xc0]
    rax = v2398;

    // 0x18177bc43: mov rax, qword ptr [rcx + 0xc8]
    rax = v2051;

    // 0x18177bc5f: mov rax, qword ptr [rcx + 0x138]
    rax = v2053;

    // 0x18177bc6d: mov rdi, qword ptr [rcx + 0x178]
    rdi = v2057;

    // 0x18177bcbe: add rcx, rbp
    rcx = v2782;

    // 0x18177bcd2: sub rcx, rdi
    rcx = t9;

    // 0x18177bcdf: add rdx, rcx
    rdx = t10;

    // 0x18177bce2: mov r8, rdx
    r8 = v3761;

    // 0x18177bcf2: mov rdx, rcx
    rdx = v3773;

    // 0x18177bd2a: imul r8, qword ptr [rbp - 0x150]
    r8 = v3769;

    // 0x18177bd39: lea r8, [rdx + rdi]
    r8 = t11;

    // 0x18177bd3d: add r8, rax
    r8 = v3851;

    // 0x18177bd58: mov r10, rdx
    r10 = v3888;

    // 0x18177bda7: mov r14, r8
    r14 = v4021;

    // 0x18177be0c: mov rdx, r15
    rdx = v3794;

    // 0x18177be18: mov rsi, r15
    rsi = v3794;

    // 0x18177be1f: mov rdi, rcx
    rdi = v4247;

    // 0x18177be22: mov r8, r13
    r8 = v3085;

    // 0x18177be3e: mov rax, qword ptr [rbp - 0x50]
    rax = v3888;

    // 0x18177be4b: mov r10, r15
    r10 = v3794;

    // 0x18177bed5: mov rdi, rsi
    rdi = v4555;

    // 0x18177bed8: xor rdi, r9
    rdi = v4562;

    // 0x18177bedf: mov rax, rdi
    rax = v4573;

    // 0x18177bee6: mov r12, r13
    r12 = v3085;

    // 0x18177bef8: mov r8, rdi
    r8 = v4573;

    // 0x18177bf13: mov r11, rsi
    r11 = v4555;

    // 0x18177bf16: xor r11, r10
    r11 = v4641;

    // 0x18177bf1d: mov rax, r11
    rax = v4652;

    // 0x18177bf24: mov rdi, r11
    rdi = v4652;

    // 0x18177bf4a: mov r10, rsi
    r10 = v4555;

    // 0x18177bf4d: xor r10, r9
    r10 = v4707;

    // 0x18177bf54: mov rax, r10
    rax = v4718;

    // 0x18177bf5b: mov r11, r10
    r11 = v4718;

    // 0x18177bf9b: xor rsi, r10
    rsi = v4791;

    // 0x18177bfa2: mov rax, rsi
    rax = v4800;

    // 0x18177bfa9: mov r9, rsi
    r9 = v4800;

    // 0x18177c020: mov r15, qword ptr [rbp - 0x40]
    r15 = v3591;

    // 0x18177c024: mov rdx, r15
    rdx = v5008;

    // 0x18177c02f: mov r11, qword ptr [rbp - 0x90]
    r11 = v3794;

    // 0x18177c036: mov rdi, r11
    rdi = v5030;

    // 0x18177c068: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3888;

    // 0x18177c06c: mov rax, rbx
    rax = v5126;

    // 0x18177c0ae: mov rsi, r15
    rsi = v5008;

    // 0x18177c148: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5012;

    // 0x18177c155: mov r13, rax
    r13 = v5476;

    // 0x18177c16d: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v5298;

    // 0x18177c186: mov rax, qword ptr [rbp - 0x50]
    rax = v3888;

    // 0x18177c195: mov r9, r11
    r9 = v5030;

    // 0x18177c198: mov rax, r11
    rax = v5030;

    // 0x18177c19f: mov r10, qword ptr [rbp - 0x40]
    r10 = v3591;

    // 0x18177c1a3: mov rdx, r10
    rdx = v5600;

    // 0x18177c1f4: mov rdx, r10
    rdx = v5600;

    // 0x18177c201: mov rsi, rdx
    rsi = v5740;

    // 0x18177c22e: mov r9, r8
    r9 = v5817;

    // 0x18177c231: xor r9, rsi
    r9 = v5824;

    // 0x18177c238: mov rax, r9
    rax = v5835;

    // 0x18177c23f: mov r14, r9
    r14 = v5835;

    // 0x18177c25c: mov r11, r8
    r11 = v5817;

    // 0x18177c25f: xor r11, r10
    r11 = v5877;

    // 0x18177c266: mov rax, r11
    rax = v5888;

    // 0x18177c26d: mov r9, r11
    r9 = v5888;

    // 0x18177c292: mov r10, r8
    r10 = v5817;

    // 0x18177c295: xor r10, rsi
    r10 = v5943;

    // 0x18177c29c: mov rax, r10
    rax = v5954;

    // 0x18177c2a3: mov r11, r10
    r11 = v5954;

    // 0x18177c2de: xor r8, r9
    r8 = v6023;

    // 0x18177c2e5: mov rax, r8
    rax = v6032;

    // 0x18177c2ec: mov r10, r8
    r10 = v6032;

    // 0x18177c31d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5760;

    // 0x18177c327: mov r9, rcx
    r9 = v6117;

    // 0x18177c348: mov r10, r9
    r10 = v6135;

    // 0x18177c35b: mov rax, qword ptr [rbp - 0x98]
    rax = v3085;

    // 0x18177c3c2: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4947;

    // 0x18177c3fa: mov r14, r8
    r14 = v6429;

    // 0x18177c3fd: xor r14, r15
    r14 = v6436;

    // 0x18177c404: mov rax, r14
    rax = v6447;

    // 0x18177c40b: mov rbx, r14
    rbx = v6447;

    // 0x18177c427: mov r12, r8
    r12 = v6429;

    // 0x18177c42a: xor r12, r11
    r12 = v6482;

    // 0x18177c431: mov rax, r12
    rax = v6493;

    // 0x18177c438: mov r9, r12
    r9 = v6493;

    // 0x18177c461: mov r12, r8
    r12 = v6429;

    // 0x18177c464: xor r12, r11
    r12 = v6555;

    // 0x18177c46b: mov rax, r12
    rax = v6566;

    // 0x18177c472: mov rsi, r12
    rsi = v6566;

    // 0x18177c4a1: xor r8, r11
    r8 = v6626;

    // 0x18177c4a8: mov rax, r8
    rax = v6635;

    // 0x18177c4af: mov rbx, r8
    rbx = v6635;

    // 0x18177c4f3: mov r8, qword ptr [rbp - 0x98]
    r8 = v3085;

    // 0x18177c55c: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3591;

    // 0x18177c560: mov rax, rdi
    rax = v6931;

    // 0x18177c567: mov r12, qword ptr [rbp - 0x90]
    r12 = v3794;

    // 0x18177c56e: mov rcx, r12
    rcx = v6942;

    // 0x18177c582: mov r13, qword ptr [rbp - 0x50]
    r13 = v3888;

    // 0x18177c586: mov rsi, r13
    rsi = v6974;

    // 0x18177c59e: mov rsi, rdi
    rsi = v6931;

    // 0x18177c5a1: mov r15, rdi
    r15 = v6931;

    // 0x18177c5a8: mov rdi, r13
    rdi = v6974;

    // 0x18177c5b6: mov rdi, r12
    rdi = v6942;

    // 0x18177c5da: mov r14, r10
    r14 = v7061;

    // 0x18177c609: mov r10, r15
    r10 = v7014;

    // 0x18177c61b: mov r13, r12
    r13 = v6942;

    // 0x18177c61e: mov r15, r12
    r15 = v6942;

    // 0x18177c674: mov rdx, r15
    rdx = v7295;

    // 0x18177c690: mov r12, qword ptr [rbp - 0x300]
    r12 = v7134;

    // 0x18177c6a5: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3591;

    // 0x18177c6ad: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3888;

    // 0x18177c6bc: mov rdi, r13
    rdi = v7199;

    // 0x18177c719: mov rax, qword ptr [rbp - 0xe8]
    rax = v5740;

    // 0x18177c726: mov rbx, rax
    rbx = v7607;

    // 0x18177c745: mov r10, rsi
    r10 = v7643;

    // 0x18177c748: xor r10, r9
    r10 = v7650;

    // 0x18177c74f: mov rax, r10
    rax = v7661;

    // 0x18177c756: mov r8, r10
    r8 = v7661;

    // 0x18177c77e: mov r10, rsi
    r10 = v7643;

    // 0x18177c781: xor r10, r9
    r10 = v7721;

    // 0x18177c788: mov rax, r10
    rax = v7732;

    // 0x18177c78f: mov rdi, r10
    rdi = v7732;

    // 0x18177c7be: mov r10, rsi
    r10 = v7643;

    // 0x18177c7c1: xor r10, r8
    r10 = v7792;

    // 0x18177c7c8: mov rax, r10
    rax = v7803;

    // 0x18177c7cf: mov r11, r10
    r11 = v7803;

    // 0x18177c801: xor rsi, r9
    rsi = v7870;

    // 0x18177c808: mov rax, rsi
    rax = v7879;

    // 0x18177c80f: mov r10, rsi
    r10 = v7879;

    // 0x18177c85c: mov rax, qword ptr [rbp - 0x18]
    rax = v4947;

    // 0x18177c876: mov rax, qword ptr [rbp - 0x40]
    rax = v3591;

    // 0x18177c87a: mov rdx, rax
    rdx = v8064;

    // 0x18177c881: mov r9, rdx
    r9 = v8068;

    // 0x18177c88b: mov rdi, r13
    rdi = v7199;

    // 0x18177c8ca: mov r15, qword ptr [rbp - 0x50]
    r15 = v3888;

    // 0x18177c8ce: mov rcx, r15
    rcx = v8179;

    // 0x18177c8f0: mov rcx, r15
    rcx = v8179;

    // 0x18177c8fe: mov rdx, r13
    rdx = v7199;

    // 0x18177c901: mov r14, r13
    r14 = v7199;

    // 0x18177c908: mov rcx, rax
    rcx = v8064;

    // 0x18177c94e: mov r8, rax
    r8 = v8064;

    // 0x18177c955: mov r12, r15
    r12 = v8179;

    // 0x18177c99f: mov rsi, qword ptr [rbp - 0x140]
    rsi = v8068;

    // 0x18177c9ac: mov r9, rsi
    r9 = v8523;

    // 0x18177c9c8: mov r14, qword ptr [rbp - 0x70]
    r14 = v8338;

    // 0x18177c9e2: mov rcx, r15
    rcx = v8179;

    // 0x18177c9e5: mov rax, qword ptr [rbp - 0x90]
    rax = v3794;

    // 0x18177c9fc: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3578;

    // 0x18177ca03: mov rdx, r15
    rdx = v8651;

    // 0x18177ca06: mov rax, qword ptr [rbp - 0x40]
    rax = v3591;

    // 0x18177ca76: mov rbx, r10
    rbx = v8814;

    // 0x18177ca79: xor rbx, rax
    rbx = v8821;

    // 0x18177ca80: mov rdx, rbx
    rdx = v8832;

    // 0x18177ca8b: mov rcx, rbx
    rcx = v8832;

    // 0x18177ca92: shr rdx, cl
    rdx = v8842;

    // 0x18177ca9f: mov r9, r10
    r9 = v8814;

    // 0x18177caa2: xor r9, rcx
    r9 = v8865;

    // 0x18177caa9: mov rdi, r9
    rdi = v8876;

    // 0x18177cab1: mov rcx, r9
    rcx = v8876;

    // 0x18177cac5: mov r11, r10
    r11 = v8814;

    // 0x18177cac8: xor r11, rcx
    r11 = v8907;

    // 0x18177cacf: mov rsi, r11
    rsi = v8918;

    // 0x18177cad7: mov rcx, r11
    rcx = v8918;

    // 0x18177caeb: xor r10, r12
    r10 = v8949;

    // 0x18177caf2: mov r8, r10
    r8 = v8958;

    // 0x18177cafa: mov rcx, r10
    rcx = v8958;

    // 0x18177cb04: mov rax, qword ptr [rbp - 0x40]
    rax = v3591;

    // 0x18177cb0d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3794;

    // 0x18177cb14: mov r15, qword ptr [rbp - 0x50]
    r15 = v3888;

    // 0x18177cb2e: mov r15, rax
    r15 = v9009;

    // 0x18177cbc8: mov rax, qword ptr [rbp - 0x98]
    rax = v3085;

    // 0x18177cc32: mov rax, qword ptr [rbp - 0x1c8]
    rax = v8554;

    // 0x18177cc79: mov r8, rbx
    r8 = v9482;

    // 0x18177cc7c: xor r8, rax
    r8 = v9489;

    // 0x18177cc83: mov rdi, r8
    rdi = v9500;

    // 0x18177cc8e: mov rcx, r8
    rcx = v9500;

    // 0x18177cca2: mov r10, rbx
    r10 = v9482;

    // 0x18177cca5: xor r10, rcx
    r10 = v9533;

    // 0x18177ccac: mov r11, r10
    r11 = v9544;

    // 0x18177ccb4: mov rcx, r10
    rcx = v9544;

    // 0x18177ccc8: mov rsi, rbx
    rsi = v9482;

    // 0x18177cccb: xor rsi, rcx
    rsi = v9575;

    // 0x18177ccd2: mov r13, rsi
    r13 = v9586;

    // 0x18177ccda: mov rcx, rsi
    rcx = v9586;

    // 0x18177ccee: xor rbx, rax
    rbx = v9617;

    // 0x18177ccf5: mov r14, rbx
    r14 = v9626;

    // 0x18177ccfd: mov rax, qword ptr [rbp - 0xe8]
    rax = v5740;

    // 0x18177cd0f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3085;

    // 0x18177cd48: mov rcx, rbx
    rcx = v9626;

    // 0x18177cdc9: mov r8, qword ptr [rbp - 0x50]
    r8 = v3888;

    // 0x18177cdcd: mov rcx, r8
    rcx = v9885;

    // 0x18177ce25: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3578;

    // 0x18177ce31: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4303;

    // 0x18177ce3d: mov rcx, r8
    rcx = v9885;

    // 0x18177ce8c: mov r10, r8
    r10 = v9885;

    // 0x18177ce91: mov r15, rdi
    r15 = v10031;

    // 0x18177ceef: mov rdx, r11
    rdx = v10311;

    // 0x18177cef2: xor rdx, rax
    rdx = v10318;

    // 0x18177cef9: mov rax, rdx
    rax = v10329;

    // 0x18177cf00: mov r9, rdx
    r9 = v10329;

    // 0x18177cf1c: mov rbx, r11
    rbx = v10311;

    // 0x18177cf1f: xor rbx, rax
    rbx = v10364;

    // 0x18177cf26: mov rax, rbx
    rax = v10375;

    // 0x18177cf2d: mov r14, rbx
    r14 = v10375;

    // 0x18177cf51: mov r12, r11
    r12 = v10311;

    // 0x18177cf54: xor r12, rax
    r12 = v10424;

    // 0x18177cf5b: mov rax, r12
    rax = v10435;

    // 0x18177cf62: mov r13, r12
    r13 = v10435;

    // 0x18177cf80: xor r11, r15
    r11 = v10477;

    // 0x18177cf87: mov rax, r11
    rax = v10486;

    // 0x18177cf8e: mov r8, r11
    r8 = v10486;

    // 0x18177cf99: shr r8, cl
    r8 = v10503;

    // 0x18177d066: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3578;

    // 0x18177d06d: mov rax, r9
    rax = v10784;

    // 0x18177d074: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5130;

    // 0x18177d0ae: mov r11, r9
    r11 = v10784;

    // 0x18177d0b9: mov r14, qword ptr [rbp - 0xe0]
    r14 = v5190;

    // 0x18177d164: mov rsi, rdx
    rsi = v11165;

    // 0x18177d173: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3578;

    // 0x18177d17a: mov rdx, r11
    rdx = v11188;

    // 0x18177d181: mov r8, qword ptr [rbp - 0x110]
    r8 = v5571;

    // 0x18177d1e5: mov rdi, rbx
    rdi = v11339;

    // 0x18177d1e8: xor rdi, rax
    rdi = v11346;

    // 0x18177d1ef: mov r14, rdi
    r14 = v11357;

    // 0x18177d1fc: mov rcx, rdi
    rcx = v11357;

    // 0x18177d210: mov rdx, rbx
    rdx = v11339;

    // 0x18177d213: xor rdx, rcx
    rdx = v11390;

    // 0x18177d21a: mov r15, rdx
    r15 = v11401;

    // 0x18177d223: mov rcx, rdx
    rcx = v11401;

    // 0x18177d237: mov rsi, rbx
    rsi = v11339;

    // 0x18177d23a: xor rsi, rax
    rsi = v11432;

    // 0x18177d241: mov r13, rsi
    r13 = v11443;

    // 0x18177d24a: mov rcx, rsi
    rcx = v11443;

    // 0x18177d25e: xor rbx, rax
    rbx = v11474;

    // 0x18177d265: mov r10, rbx
    r10 = v11483;

    // 0x18177d26e: mov rcx, rbx
    rcx = v11483;

    // 0x18177d280: mov r9, qword ptr [rbp - 0x50]
    r9 = v3888;

    // 0x18177d325: mov rcx, r9
    rcx = v11548;

    // 0x18177d363: mov r13, r11
    r13 = v11188;

    // 0x18177d372: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3905;

    // 0x18177d442: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3085;

    // 0x18177d4e6: mov r9, r10
    r9 = v12373;

    // 0x18177d4e9: xor r9, r12
    r9 = v12380;

    // 0x18177d4f0: mov r11, r9
    r11 = v12391;

    // 0x18177d4fb: mov rcx, r9
    rcx = v12391;

    // 0x18177d50f: mov r8, r10
    r8 = v12373;

    // 0x18177d512: xor r8, rcx
    r8 = v12424;

    // 0x18177d519: mov r15, r8
    r15 = v12435;

    // 0x18177d521: mov rcx, r8
    rcx = v12435;

    // 0x18177d535: mov rsi, r10
    rsi = v12373;

    // 0x18177d538: xor rsi, rcx
    rsi = v12466;

    // 0x18177d53f: mov rdx, rsi
    rdx = v12477;

    // 0x18177d547: mov rcx, rsi
    rcx = v12477;

    // 0x18177d55b: xor r10, r13
    r10 = v12508;

    // 0x18177d562: mov rdi, r10
    rdi = v12517;

    // 0x18177d56a: mov rcx, r10
    rcx = v12517;

    // 0x18177d634: mov rsi, qword ptr [rbp - 0x220]
    rsi = v10765;

    // 0x18177d652: mov rax, rsi
    rax = v12842;

    // 0x18177d655: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3085;

    // 0x18177d6cf: mov rcx, qword ptr [rbp - 0x110]
    rcx = v11875;

    // 0x18177d71a: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3578;

    // 0x18177d721: mov r14, r10
    r14 = v13155;

    // 0x18177d728: mov r15, qword ptr [rbp - 0x248]
    r15 = v6978;

    // 0x18177d759: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v3565;

    // 0x18177d7ad: mov r12, qword ptr [rbp - 0x1c0]
    r12 = v7025;

    // 0x18177d7ba: mov rsi, r10
    rsi = v13155;

    // 0x18177d7bd: mov rcx, r10
    rcx = v13155;

    // 0x18177d7ef: mov r11, r10
    r11 = v13441;

    // 0x18177d7fa: mov rax, rcx
    rax = v13361;

    // 0x18177d801: mov r13, qword ptr [rbp - 0x250]
    r13 = v7181;

    // 0x18177d82b: mov rdi, r12
    rdi = v13372;

    // 0x18177d845: mov rdx, r13
    rdx = v13473;

    // 0x18177d865: mov rax, qword ptr [rbp - 0x240]
    rax = v7434;

    // 0x18177d8e8: mov r8, rdx
    r8 = v13840;

    // 0x18177d8eb: xor r8, rax
    r8 = v13847;

    // 0x18177d8f2: mov rsi, r8
    rsi = v13858;

    // 0x18177d8fd: mov rcx, r8
    rcx = v13858;

    // 0x18177d911: mov r10, rdx
    r10 = v13840;

    // 0x18177d914: xor r10, rcx
    r10 = v13891;

    // 0x18177d91b: mov rbx, r10
    rbx = v13902;

    // 0x18177d923: mov rcx, r10
    rcx = v13902;

    // 0x18177d937: mov r14, rdx
    r14 = v13840;

    // 0x18177d93a: xor r14, r11
    r14 = v13933;

    // 0x18177d941: mov r15, r14
    r15 = v13944;

    // 0x18177d949: mov rcx, r14
    rcx = v13944;

    // 0x18177d95d: xor rdx, r12
    rdx = v13975;

    // 0x18177d964: mov r13, rdx
    r13 = v13984;

    // 0x18177d96c: mov rcx, rdx
    rcx = v13984;

    // 0x18177d97e: mov r9, qword ptr [rbp - 0x50]
    r9 = v11530;

    // 0x18177da12: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3578;

    // 0x18177da19: mov r14, rdi
    r14 = v14218;

    // 0x18177da20: mov r11, qword ptr [rbp - 0x228]
    r11 = v8183;

    // 0x18177da5d: mov rax, qword ptr [rbp - 0x18]
    rax = v4947;

    // 0x18177da61: mov rsi, qword ptr [rbp - 0x90]
    rsi = v13624;

    // 0x18177daab: mov rax, rdi
    rax = v14218;

    // 0x18177daae: mov r9, rdi
    r9 = v14218;

    // 0x18177dab5: mov r15, qword ptr [rbp - 0x120]
    r15 = v8234;

    // 0x18177daf6: mov rsi, r9
    rsi = v14429;

    // 0x18177dafd: mov r13, qword ptr [rbp - 0x88]
    r13 = v8383;

    // 0x18177db36: mov rcx, r13
    rcx = v14538;

    // 0x18177db66: mov r8, rcx
    r8 = v14729;

    // 0x18177db75: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3578;

    // 0x18177db80: mov r9, qword ptr [rbp - 0x170]
    r9 = v8633;

    // 0x18177dbf2: mov r8, r10
    r8 = v14905;

    // 0x18177dbf5: xor r8, rax
    r8 = v14912;

    // 0x18177dbfc: mov rdi, r8
    rdi = v14923;

    // 0x18177dc07: mov rcx, r8
    rcx = v14923;

    // 0x18177dc1b: mov rsi, r10
    rsi = v14905;

    // 0x18177dc1e: xor rsi, rcx
    rsi = v14956;

    // 0x18177dc25: mov rbx, rsi
    rbx = v14967;

    // 0x18177dc2d: mov rcx, rsi
    rcx = v14967;

    // 0x18177dc41: mov rdx, r10
    rdx = v14905;

    // 0x18177dc44: xor rdx, rcx
    rdx = v14998;

    // 0x18177dc4b: mov r15, rdx
    r15 = v15009;

    // 0x18177dc53: mov rcx, rdx
    rcx = v15009;

    // 0x18177dc67: xor r10, r14
    r10 = v15040;

    // 0x18177dc6e: mov r13, r10
    r13 = v15049;

    // 0x18177dc76: mov rcx, r10
    rcx = v15049;

    // 0x18177dc88: mov r11, qword ptr [rbp - 0x50]
    r11 = v11530;

    // 0x18177dd13: mov r13, r11
    r13 = v15096;

    // 0x18177dd2c: mov r14, qword ptr [rbp - 0x98]
    r14 = v3085;

    // 0x18177dd95: mov rax, qword ptr [rbp - 0x88]
    rax = v14665;

    // 0x18177dde3: mov rbx, r10
    rbx = v15548;

    // 0x18177dde6: xor rbx, rax
    rbx = v15555;

    // 0x18177dded: mov r8, rbx
    r8 = v15566;

    // 0x18177ddfa: mov rcx, rbx
    rcx = v15566;

    // 0x18177de0e: mov r9, r10
    r9 = v15548;

    // 0x18177de11: xor r9, rcx
    r9 = v15599;

    // 0x18177de18: mov rsi, r9
    rsi = v15610;

    // 0x18177de21: mov rcx, r9
    rcx = v15610;

    // 0x18177de2b: mov rax, qword ptr [rbp - 0xb0]
    rax = v3578;

    // 0x18177de5d: mov rdi, r10
    rdi = v15548;

    // 0x18177de60: xor rdi, rcx
    rdi = v15688;

    // 0x18177de67: mov rdx, rdi
    rdx = v15699;

    // 0x18177de80: mov rcx, rdi
    rcx = v15699;

    // 0x18177de94: xor r10, r14
    r10 = v15765;

    // 0x18177de9b: mov rax, r10
    rax = v15774;

    // 0x18177debe: mov rcx, r10
    rcx = v15774;

    // 0x18177df53: mov rdx, qword ptr [rbp - 0x18]
    rdx = v14315;

    // 0x18177df68: mov rax, rdx
    rax = v16030;

    // 0x18177df7e: mov rsi, qword ptr [rbp - 0x110]
    rsi = v11875;

    // 0x18177dfd7: mov rdi, qword ptr [rbp - 0x90]
    rdi = v13624;

    // 0x18177e024: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v3565;

    // 0x18177e079: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3821;

    // 0x18177e080: mov rdi, r10
    rdi = v16437;

    // 0x18177e083: xor rdi, rsi
    rdi = v16435;

    // 0x18177e08a: mov rax, rdi
    rax = v16448;

    // 0x18177e091: mov rdx, rdi
    rdx = v16448;

    // 0x18177e0af: mov r8, r10
    r8 = v16437;

    // 0x18177e0b2: mov r11, r10
    r11 = v16437;

    // 0x18177e0b5: xor r8, rdi
    r8 = v16490;

    // 0x18177e0bc: mov rax, r8
    rax = v16503;

    // 0x18177e0c3: mov r10, r8
    r10 = v16503;

    // 0x18177e0e3: mov r14, qword ptr [rbp - 0x1b8]
    r14 = v3658;

    // 0x18177e0ea: mov rdi, r14
    rdi = v16553;

    // 0x18177e0ed: sub rdi, rsi
    rdi = t12;

    // 0x18177e0f0: mov r15, qword ptr [rbp - 0x238]
    r15 = v3773;

    // 0x18177e0f7: add r15, rdi
    r15 = t13;

    // 0x18177e11d: mov r10, r11
    r10 = v16494;

    // 0x18177e120: mov r13, r11
    r13 = v16494;

    // 0x18177e123: xor r10, r8
    r10 = v16611;

    // 0x18177e12a: mov rax, r10
    rax = v16624;

    // 0x18177e131: mov r11, r10
    r11 = v16624;

    // 0x18177e17a: mov r10, r13
    r10 = v16615;

    // 0x18177e17d: xor r10, r9
    r10 = v16731;

    // 0x18177e184: mov rax, r10
    rax = v16742;

    // 0x18177e18b: mov r11, r10
    r11 = v16742;

    // 0x18177e199: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3836;

    // 0x18177e1a0: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3853;

    // 0x18177e1d8: mov r9, r15
    r9 = v16567;

    // 0x18177e1df: mov rdx, rax
    rdx = v16838;

    // 0x18177e1e9: mov rax, r8
    rax = v16853;

    // 0x18177e1ef: mov rcx, rax
    rcx = v16857;

    // 0x18177e1f2: sub rcx, r9
    rcx = v16865;

    // 0x18177e1f5: add r9, rsi
    r9 = v16551;

    // 0x18177e1f8: mov r10, r9
    r10 = v16875;

    // 0x18177e1fb: mov r9, qword ptr [rbp - 0x150]
    r9 = v3039;

    // 0x18177e202: imul rcx, r9
    rcx = v16867;

    // 0x18177e211: mov rbx, rdx
    rbx = v16851;

    // 0x18177e21b: sub rax, rcx
    rax = v16857;

    // 0x18177e21e: imul rax, r9
    rax = v16918;

    // 0x18177e222: add rcx, rsi
    rcx = v16551;

    // 0x18177e231: lea ecx, [r14 + rax]
    rcx = t14;

    // 0x18177e23a: and ecx, edx
    rcx = t15;

    // 0x18177e23c: mov rdx, r14
    rdx = v16553;

    // 0x18177e23f: shr rdx, 0x1e
    rdx = t16;

    // 0x18177e24f: setb r9b
    r9 = t17;

    // 0x18177e253: lea r10d, [r9 + rdx]
    r10 = t18;

    // 0x18177e257: mov rax, r10
    rax = v17004;

    // 0x18177e25a: shl rax, 0x1e
    rax = t19;

    // 0x18177e25e: or rax, rcx
    rax = t20;

    // 0x18177e261: mov rdx, r14
    rdx = v16553;

    // 0x18177e264: shr rdx, 0x3c
    rdx = t21;

    // 0x18177e276: sete cl
    rcx = t22;

    // 0x18177e279: and r9b, cl
    r9 = t23;

    // 0x18177e27c: add r9b, dl
    r9 = t24;

    // 0x18177e27f: movzx ecx, r9b
    rcx = t25;

    // 0x18177e283: shl rcx, 0x3c
    rcx = t26;

    // 0x18177e291: and rax, rdx
    rax = t27;

    // 0x18177e294: or rax, rcx
    rax = t28;

    // 0x18177e2a1: mov r15, qword ptr [rbp - 0x98]
    r15 = v3085;

    // 0x18177e2ab: add rcx, rdi
    rcx = t29;

    // 0x18177e2b8: add rdi, rcx
    rdi = t30;

    // 0x18177e2bb: sub rsi, rax
    rsi = t31;

    // 0x18177e2c2: add rdi, rsi
    rdi = v17122;

    // 0x18177e2c5: mov r13, qword ptr [rbp - 0xa0]
    r13 = v2922;

    // 0x18177e2cc: imul rdi, r13
    rdi = v17134;

    // 0x18177e2d0: sub r8, rax
    r8 = t32;

    // 0x18177e2d3: lea rsi, [rdi + rax]
    rsi = t33;

    // 0x18177e2d7: sub r8, rdi
    r8 = t34;

    // 0x18177e2e4: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3061;

    // 0x18177e2eb: xor rcx, rdi
    rcx = v17166;

    // 0x18177e2f2: mov rax, rcx
    rax = v17177;

    // 0x18177e2f9: mov r9, rcx
    r9 = v17177;

    // 0x18177e2fc: mov r10, rcx
    r10 = v17177;

    // 0x18177e30d: imul r8, qword ptr [rbp - 0x1d0]
    r8 = v17158;

    // 0x18177e327: mov rbx, r9
    rbx = v17229;

    // 0x18177e33b: mov rsi, rax
    rsi = v17216;

    // 0x18177e33e: mov rdx, rax
    rdx = v17216;

    // 0x18177e341: xor rsi, rdi
    rsi = v17249;

    // 0x18177e348: mov rax, rsi
    rax = v17262;

    // 0x18177e34f: mov r9, rsi
    r9 = v17262;

    // 0x18177e36a: mov r10, rdx
    r10 = v17253;

    // 0x18177e36d: xor r10, r8
    r10 = v17302;

    // 0x18177e374: mov rax, r10
    rax = v17313;

    // 0x18177e37b: mov rsi, r10
    rsi = v17313;

    // 0x18177e3b9: sub rdi, r8
    rdi = v17384;

    // 0x18177e3c6: imul rdi, rax
    rdi = v17386;

    // 0x18177e3ee: mov r10, rdx
    r10 = v17253;

    // 0x18177e3f1: mov r15, rdx
    r15 = v17253;

    // 0x18177e3f4: xor r10, r9
    r10 = v17446;

    // 0x18177e3fb: mov rax, r10
    rax = v17459;

    // 0x18177e402: mov r11, r10
    r11 = v17459;

    // 0x18177e440: mov r10, r15
    r10 = v17450;

    // 0x18177e443: xor r10, r9
    r10 = v17543;

    // 0x18177e44a: mov rax, r10
    rax = v17565;

    // 0x18177e451: mov r11, r10
    r11 = v17565;

    // 0x18177e48b: xor r15, r9
    r15 = v17644;

    // 0x18177e492: mov rax, r15
    rax = v17653;

    // 0x18177e499: mov r14, r15
    r14 = v17653;

    // 0x18177e4ae: mov rdx, rax
    rdx = v17695;

    // 0x18177e4c9: add rdi, r8
    rdi = v17407;

    // 0x18177e4cc: mov rsi, r14
    rsi = v17726;

    // 0x18177e4dc: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3821;

    // 0x18177e4e3: xor r10, r8
    r10 = v17762;

    // 0x18177e4ea: mov rax, r10
    rax = v17773;

    // 0x18177e4f1: mov rbx, r10
    rbx = v17773;

    // 0x18177e522: add r12, rdi
    r12 = v17744;

    // 0x18177e525: mov rax, rbx
    rax = v17827;

    // 0x18177e542: mov r14, qword ptr [rbp - 0x38]
    r14 = v2794;

    // 0x18177e546: mov rdi, r14
    rdi = v17879;

    // 0x18177e549: xor rdi, rsi
    rdi = v17877;

    // 0x18177e550: mov rdx, rdi
    rdx = v17890;

    // 0x18177e557: mov r9, qword ptr [rbp - 0x98]
    r9 = v3085;

    // 0x18177e567: mov rax, rdi
    rax = v17890;

    // 0x18177e581: mov r10, r14
    r10 = v17879;

    // 0x18177e584: xor r10, r8
    r10 = v17949;

    // 0x18177e58b: mov rdx, r10
    rdx = v17960;

    // 0x18177e592: mov rdi, r10
    rdi = v17960;

    // 0x18177e5aa: mov rcx, qword ptr [rbp - 0x88]
    rcx = v16851;

    // 0x18177e5c9: mov r10, qword ptr [rbp - 0x1d0]
    r10 = v2890;

    // 0x18177e5d3: lea rsi, [r12 + r11]
    rsi = v17849;

    // 0x18177e5f5: imul rdx, rcx
    rdx = v18069;

    // 0x18177e612: mov r9, rdx
    r9 = v18129;

    // 0x18177e626: mov rsi, r14
    rsi = v17879;

    // 0x18177e629: xor rsi, rax
    rsi = v18144;

    // 0x18177e630: mov rdx, rsi
    rdx = v18155;

    // 0x18177e637: mov r8, rsi
    r8 = v18155;

    // 0x18177e670: mov rdx, r14
    rdx = v17879;

    // 0x18177e673: xor rdx, rax
    rdx = v18222;

    // 0x18177e67a: mov rsi, rdx
    rsi = v18233;

    // 0x18177e682: mov rcx, rdx
    rcx = v18233;

    // 0x18177e6c1: mov r13, r14
    r13 = v17879;

    // 0x18177e6c4: xor r13, rax
    r13 = v18324;

    // 0x18177e6cb: mov r8, r13
    r8 = v18335;

    // 0x18177e6d3: mov rcx, r13
    rcx = v18335;

    // 0x18177e6e7: mov rax, r14
    rax = v17879;

    // 0x18177e6ea: xor rax, r15
    rax = v18366;

    // 0x18177e6f1: mov r10, rax
    r10 = v18377;

    // 0x18177e6f9: mov rcx, rax
    rcx = v18377;

    // 0x18177e70d: mov rdx, r14
    rdx = v17879;

    // 0x18177e710: xor rdx, r9
    rdx = v18408;

    // 0x18177e717: mov rsi, rdx
    rsi = v18419;

    // 0x18177e723: mov rcx, rdx
    rcx = v18419;

    // 0x18177e72a: shr rsi, cl
    rsi = v18427;

    // 0x18177e72d: mov rcx, r8
    rcx = v18359;

    // 0x18177e74e: mov r13, qword ptr [rbp - 0x138]
    r13 = v18028;

    // 0x18177e755: sub rcx, r13
    rcx = v18485;

    // 0x18177e77e: imul rdi, r11
    rdi = v18513;

    // 0x18177e782: mov r15, r11
    r15 = v18543;

    // 0x18177e7a1: mov r9, rcx
    r9 = v18591;

    // 0x18177e7b5: mov rdx, r14
    rdx = v17879;

    // 0x18177e7b8: xor rdx, rax
    rdx = v18606;

    // 0x18177e7bf: mov r8, rdx
    r8 = v18617;

    // 0x18177e7c7: mov rcx, rdx
    rcx = v18617;

    // 0x18177e7f2: mov rdx, r14
    rdx = v17879;

    // 0x18177e7f5: mov r11, r14
    r11 = v17879;

    // 0x18177e800: xor rdx, rax
    rdx = v18676;

    // 0x18177e807: mov r8, rdx
    r8 = v18695;

    // 0x18177e80f: mov rcx, rdx
    rcx = v18695;

    // 0x18177e854: mov r8, r11
    r8 = v18680;

    // 0x18177e857: xor r8, rdx
    r8 = v18788;

    // 0x18177e85e: mov r10, r8
    r10 = v18799;

    // 0x18177e86a: mov rcx, r8
    rcx = v18799;

    // 0x18177e885: mov rax, r10
    rax = v18843;

    // 0x18177e88b: sub rax, r13
    rax = v18863;

    // 0x18177e88e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v18090;

    // 0x18177e8a5: mov rax, qword ptr [rbp - 0x150]
    rax = v18054;

    // 0x18177e8d4: add rax, rcx
    rax = v18957;

    // 0x18177e8de: mov r12, qword ptr [rbp - 0x1a0]
    r12 = v17695;

    // 0x18177e8e5: mov rax, r12
    rax = v18984;

    // 0x18177e8e8: mov rdx, qword ptr [rbp - 0x258]
    rdx = v3539;

    // 0x18177e90f: add rcx, rdx
    rcx = v18988;

    // 0x18177e91c: imul rax, rdx
    rax = t35;

    // 0x18177e920: add rax, rdi
    rax = v19016;

    // 0x18177e923: mov r11, qword ptr [rbp - 0x88]
    r11 = v18010;

    // 0x18177e92e: add rcx, rax
    rcx = v19006;

    // 0x18177e931: sub rdi, rax
    rdi = v19002;

    // 0x18177e934: mov rax, rdi
    rax = v19042;

    // 0x18177e937: sub rax, rdx
    rax = t36;

    // 0x18177e958: add rsi, rax
    rsi = t37;

    // 0x18177e95b: mov r13, qword ptr [rbp - 0x110]
    r13 = v18077;

    // 0x18177e962: imul rsi, r13
    rsi = v19079;

    // 0x18177e966: add rcx, rsi
    rcx = t38;

    // 0x18177e969: sub rdi, rsi
    rdi = t39;

    // 0x18177e96c: mov rax, r15
    rax = v18554;

    // 0x18177e96f: or rax, r9
    rax = v19109;

    // 0x18177e972: imul rdi, rax
    rdi = v19101;

    // 0x18177e976: add rdi, rcx
    rdi = t40;

    // 0x18177e985: mov rdi, qword ptr [rbp - 0x20]
    rdi = v17450;

    // 0x18177e98d: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v13247;

    // 0x18177e9b5: mov rdx, rdi
    rdx = v19143;

    // 0x18177e9c7: mov r8, rdi
    r8 = v19143;

    // 0x18177e9ca: mov r10, rdi
    r10 = v19143;

    // 0x18177e9ff: mov r9, r10
    r9 = v19237;

    // 0x18177ea55: mov rdi, rcx
    rdi = v19463;

    // 0x18177ea58: mov r9, qword ptr [rbp - 0x290]
    r9 = v3470;

    // 0x18177ea7f: add rdx, rcx
    rdx = v19463;

    // 0x18177ea85: mov rdi, qword ptr [rbp - 0x298]
    rdi = v2792;

    // 0x18177ea8c: add rdi, rsi
    rdi = t41;

    // 0x18177ea8f: mov rcx, rdi
    rcx = v19508;

    // 0x18177ea92: mov r10, rdi
    r10 = v19508;

    // 0x18177ea95: mov rbx, qword ptr [rbp - 0x1a8]
    rbx = v17394;

    // 0x18177ea9c: imul rcx, rbx
    rcx = v19516;

    // 0x18177eaa0: mov rdi, r12
    rdi = v18984;

    // 0x18177eaa3: or rdi, r11
    rdi = v19028;

    // 0x18177eaa6: mov r8, qword ptr [rbp - 0x100]
    r8 = v2815;

    // 0x18177eaad: add r8, rsi
    r8 = t42;

    // 0x18177eab0: sub r8, rcx
    r8 = t43;

    // 0x18177eab7: add rsi, qword ptr [rbp - 0x38]
    rsi = v19498;

    // 0x18177eabb: sub rsi, rcx
    rsi = t44;

    // 0x18177eabe: add rcx, r8
    rcx = v19522;

    // 0x18177eac1: sub rsi, r8
    rsi = v19565;

    // 0x18177eac4: add rdx, rcx
    rdx = t45;

    // 0x18177eac7: mov rdi, r10
    rdi = v19518;

    // 0x18177eaca: sub rdi, rcx
    rdi = t46;

    // 0x18177eacd: imul rsi, r13
    rsi = v19581;

    // 0x18177ead1: mov r11, r13
    r11 = v19087;

    // 0x18177ead4: add rdx, rsi
    rdx = t47;

    // 0x18177ead7: sub rdi, rsi
    rdi = t48;

    // 0x18177eada: imul rdi, rax
    rdi = v19621;

    // 0x18177eade: add rdi, rdx
    rdi = t49;

    // 0x18177eaed: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v3658;

    // 0x18177eaf4: add ecx, edx
    rcx = t50;

    // 0x18177eaf6: and ecx, r14d
    rcx = t51;

    // 0x18177eafd: setb sil
    rsi = t52;

    // 0x18177eb01: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v16968;

    // 0x18177eb08: add edi, esi
    rdi = t53;

    // 0x18177eb0a: mov rdx, rdi
    rdx = v19693;

    // 0x18177eb0d: shl rdx, 0x1e
    rdx = t54;

    // 0x18177eb11: or rcx, rdx
    rcx = t55;

    // 0x18177eb1a: sete dl
    rdx = t56;

    // 0x18177eb1d: and sil, dl
    rsi = t57;

    // 0x18177eb20: add sil, byte ptr [rbp - 0x1e0]
    rsi = t58;

    // 0x18177eb27: and rcx, r15
    rcx = t59;

    // 0x18177eb2a: movzx edx, sil
    rdx = t60;

    // 0x18177eb2e: shl rdx, 0x3c
    rdx = t61;

    // 0x18177eb32: or rcx, rdx
    rcx = t62;

    // 0x18177eb35: mov rsi, r9
    rsi = v19472;

    // 0x18177eb38: mov r14, r9
    r14 = v19472;

    // 0x18177eb5b: sub rdx, rcx
    rdx = t63;

    // 0x18177eb68: mov rsi, qword ptr [rbp - 0x260]
    rsi = v3593;

    // 0x18177eb6f: imul rdi, rsi
    rdi = t64;

    // 0x18177eb7d: imul r8, rsi
    r8 = t65;

    // 0x18177eb81: add rsi, rdx
    rsi = t66;

    // 0x18177eb84: mov r9, rsi
    r9 = v19808;

    // 0x18177eb87: imul r9, rbx
    r9 = v19816;

    // 0x18177eb8b: mov r15, rbx
    r15 = v19520;

    // 0x18177eb8e: add rdi, rdx
    rdi = t67;

    // 0x18177eb91: sub rdi, r9
    rdi = t68;

    // 0x18177eb94: mov rbx, r12
    rbx = v18984;

    // 0x18177eb9b: sub rsi, r9
    rsi = t69;

    // 0x18177eb9e: sub rsi, rdi
    rsi = v19846;

    // 0x18177eba1: add r13, rcx
    r13 = v19759;

    // 0x18177eba4: add r8, rdx
    r8 = t70;

    // 0x18177eba7: sub r8, r9
    r8 = t71;

    // 0x18177ebb4: mov r10, qword ptr [rbp - 0x98]
    r10 = v3085;

    // 0x18177ebbe: add rdx, rcx
    rdx = t72;

    // 0x18177ebc1: mov r12, rcx
    r12 = v19890;

    // 0x18177ebc4: sub rdx, r9
    rdx = t73;

    // 0x18177ebc7: add r13, r9
    r13 = t74;

    // 0x18177ebca: sub r8, rdi
    r8 = v19878;

    // 0x18177ebcd: sub rdx, rdi
    rdx = v19907;

    // 0x18177ebd0: add r13, rdi
    r13 = v19915;

    // 0x18177ebd3: mov r9, qword ptr [rbp - 0x88]
    r9 = v18010;

    // 0x18177ebde: sub rdx, r8
    rdx = v19931;

    // 0x18177ebe1: sub rsi, r8
    rsi = v19854;

    // 0x18177ebe4: add r13, r8
    r13 = v19939;

    // 0x18177ebf1: add rdx, rcx
    rdx = t75;

    // 0x18177ebf4: imul rdx, r11
    rdx = v19979;

    // 0x18177ebf8: sub rsi, rdx
    rsi = t76;

    // 0x18177ebfb: add r13, rdx
    r13 = t77;

    // 0x18177ebfe: imul rsi, rax
    rsi = v19991;

    // 0x18177ec02: add r13, rsi
    r13 = t78;

    // 0x18177ec0c: mov rdx, r15
    rdx = v19822;

    // 0x18177ec0f: mov r8, r15
    r8 = v19822;

    // 0x18177ec15: or rdx, qword ptr [rbp - 0x270]
    rdx = v20034;

    // 0x18177ec23: or rdx, qword ptr [rbp - 0x280]
    rdx = v20048;

    // 0x18177ec2d: or rdx, r9
    rdx = v20062;

    // 0x18177ec30: or rdx, rbx
    rdx = v20069;

    // 0x18177ec3d: imul rsi, rdx
    rsi = v20083;

    // 0x18177ec4e: imul rdx, qword ptr [rbp - 0x268]
    rdx = v3606;

    // 0x18177ec5d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v16598;

    // 0x18177ec68: mov rdx, qword ptr [rbp - 0x2b0]
    rdx = v2952;

    // 0x18177ec6f: or rdx, r11
    rdx = v19611;

    // 0x18177ec7c: or rdx, rsi
    rdx = v20139;

    // 0x18177ec7f: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3619;

    // 0x18177ec86: mov r11, qword ptr [rbp - 0x20]
    r11 = v17450;

    // 0x18177ec8a: sub rsi, r11
    rsi = v20153;

    // 0x18177ec8d: imul rdx, rsi
    rdx = v20157;

    // 0x18177ec91: mov rdi, rdx
    rdi = v20165;

    // 0x18177ec94: mov rdx, qword ptr [rbp - 0x118]
    rdx = v13000;

    // 0x18177eca5: mov rsi, qword ptr [rbp - 0x188]
    rsi = v2860;

    // 0x18177ecac: or rsi, rdx
    rsi = v20173;

    // 0x18177ecaf: or rsi, rax
    rsi = v19111;

    // 0x18177ecb2: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3645;

    // 0x18177ecb9: sub rdx, r12
    rdx = t79;

    // 0x18177ecc6: add rax, rdx
    rax = t80;

    // 0x18177ecc9: mov rdx, qword ptr [rbp - 0x2a0]
    rdx = v3632;

    // 0x18177ecd0: mov r9, qword ptr [rbp - 0x38]
    r9 = v2794;

    // 0x18177ecd4: sub rdx, r9
    rdx = v20227;

    // 0x18177ecd7: imul rdx, rsi
    rdx = v20231;

    // 0x18177ecdb: imul rax, rsi
    rax = v20219;

    // 0x18177ece2: add r12, rax
    r12 = v20243;

    // 0x18177ed0a: add rsi, rax
    rsi = v20276;

    // 0x18177ed0d: mov rcx, r9
    rcx = v20229;

    // 0x18177ed10: mov r15, r9
    r15 = v20229;

    // 0x18177ed23: imul r9, r8
    r9 = v20319;

    // 0x18177ed53: add rdi, r11
    rdi = v20169;

    // 0x18177ed5d: add rdx, rcx
    rdx = v20239;

    // 0x18177ed72: mov rax, r11
    rax = v20155;

    // 0x18177ed80: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2815;

    // 0x18177ed87: mov rax, rcx
    rax = v20458;

    // 0x18177ed8a: shr rax, 0x30
    rax = t81;

    // 0x18177ed92: mov r9, r11
    r9 = v20155;

    // 0x18177ed99: mov rdi, rcx
    rdi = v20458;

    // 0x18177ed9c: shr rdi, 0x18
    rdi = t82;

    // 0x18177eda0: mov r12d, edi
    r12 = t83;

    // 0x18177eda3: sub r12d, r9d
    r12 = t83;

    // 0x18177edb2: mov edx, ecx
    rdx = t84;

    // 0x18177edb4: sub edx, r11d
    rdx = t84;

    // 0x18177edb7: mov r13, r11
    r13 = v20155;

    // 0x18177edba: and edx, esi
    rdx = t85;

    // 0x18177edc1: seta r10b
    r10 = t86;

    // 0x18177edc5: add r12d, r10d
    r12 = t87;

    // 0x18177edcf: sub r12d, ebx
    r12 = t87;

    // 0x18177edd2: mov esi, r12d
    rsi = t87;

    // 0x18177edda: and esi, eax
    rsi = t88;

    // 0x18177edeb: seta r11b
    r11 = t89;

    // 0x18177edef: lea r14d, [r10 + rdi]
    r14 = t90;

    // 0x18177edfc: sete al
    rax = t91;

    // 0x18177edff: and eax, r10d
    rax = t92;

    // 0x18177ee02: or eax, r11d
    rax = t93;

    // 0x18177ee05: mov r8, qword ptr [rbp - 0x68]
    r8 = v16938;

    // 0x18177ee0f: add r8d, ecx
    r8 = t94;

    // 0x18177ee1e: mov r10d, r8d
    r10 = t94;

    // 0x18177ee21: and r10d, ecx
    r10 = t95;

    // 0x18177ee24: sub r8d, r13d
    r8 = t94;

    // 0x18177ee27: and r8d, ecx
    r8 = t96;

    // 0x18177ee34: add r12d, r11d
    r12 = t87;

    // 0x18177ee37: add r12d, r13d
    r12 = t87;

    // 0x18177ee3a: mov edx, r12d
    rdx = t87;

    // 0x18177ee3d: and edx, ecx
    rdx = t97;

    // 0x18177ee6e: add eax, dword ptr [rbp - 0x18]
    rax = t98;

    // 0x18177ee71: add eax, edx
    rax = t98;

    // 0x18177ee73: sub eax, esi
    rax = t98;

    // 0x18177ee75: mov r9d, eax
    r9 = t98;

    // 0x18177ee7d: and r9d, ecx
    r9 = t99;

    // 0x18177ee80: shr r9d, 0xf
    r9 = t100;

    // 0x18177ee8e: seta cl
    rcx = t101;

    // 0x18177ee94: add edi, ecx
    rdi = t102;

    // 0x18177ee96: lea ecx, [rdi + r11]
    rcx = t102;

    // 0x18177ee9f: and ecx, edx
    rcx = t103;

    // 0x18177eea6: seta dl
    rdx = t104;

    // 0x18177eeb7: sete bl
    rbx = t105;

    // 0x18177eeba: shl r12, 0x18
    r12 = t106;

    // 0x18177eebe: or r8, r12
    r8 = t107;

    // 0x18177eec1: shl rax, 0x30
    rax = t108;

    // 0x18177eecf: and r8, rcx
    r8 = t109;

    // 0x18177eed2: or r8, rax
    r8 = t110;

    // 0x18177eedf: mov rdi, r8
    rdi = v21059;

    // 0x18177eee2: xor rdi, rax
    rdi = t111;

    // 0x18177eee5: imul rdi, rax
    rdi = t112;

    // 0x18177eee9: mov r11, rdi
    r11 = v21077;

    // 0x18177eeec: mov r10b, byte ptr [rbp - 0x28]
    r10 = t113;

    // 0x18177eef0: mov ecx, r10d
    rcx = t114;

    // 0x18177eef3: shr r11, cl
    r11 = t115;

    // 0x18177eef6: mov rcx, rdi
    rcx = v21077;

    // 0x18177eef9: shr rcx, 0x3c
    rcx = t116;

    // 0x18177eefd: shr r11, cl
    r11 = t117;

    // 0x18177ef0a: mov r13, r8
    r13 = v21059;

    // 0x18177ef0d: xor r13, rcx
    r13 = t118;

    // 0x18177ef10: imul r13, rcx
    r13 = t119;

    // 0x18177ef14: mov r14, r13
    r14 = v21122;

    // 0x18177ef17: mov ecx, r10d
    rcx = t120;

    // 0x18177ef1a: shr r14, cl
    r14 = t121;

    // 0x18177ef1d: mov rcx, r13
    rcx = v21122;

    // 0x18177ef20: shr rcx, 0x3c
    rcx = t122;

    // 0x18177ef24: shr r14, cl
    r14 = t123;

    // 0x18177ef31: mov rsi, r8
    rsi = v21059;

    // 0x18177ef34: xor rsi, rcx
    rsi = t124;

    // 0x18177ef37: imul rsi, rcx
    rsi = t125;

    // 0x18177ef3b: mov rdx, rsi
    rdx = v21165;

    // 0x18177ef3e: mov ecx, r10d
    rcx = t126;

    // 0x18177ef41: shr rdx, cl
    rdx = t127;

    // 0x18177ef44: mov rcx, rsi
    rcx = v21165;

    // 0x18177ef47: shr rcx, 0x3c
    rcx = t128;

    // 0x18177ef4b: shr rdx, cl
    rdx = t129;

    // 0x18177ef58: xor r8, r12
    r8 = t130;

    // 0x18177ef5b: imul r8, r12
    r8 = t131;

    // 0x18177ef5f: mov rax, r8
    rax = v21206;

    // 0x18177ef62: mov ecx, r10d
    rcx = t132;

    // 0x18177ef65: shr rax, cl
    rax = t133;

    // 0x18177ef68: mov rcx, r8
    rcx = v21206;

    // 0x18177ef6b: shr rcx, 0x3c
    rcx = t134;

    // 0x18177ef6f: shr rax, cl
    rax = t135;

    // 0x18177ef72: and ebx, dword ptr [rbp - 0x68]
    rbx = t136;

    // 0x18177ef75: or ebx, dword ptr [rbp - 0x100]
    rbx = t137;

    // 0x18177ef7b: add ebx, dword ptr [rbp - 0x18]
    rbx = t138;

    // 0x18177ef83: and ebx, ecx
    rbx = t139;

    // 0x18177ef85: shr ebx, 0xf
    rbx = t140;

    // 0x18177ef8c: xor r10b, bl
    r10 = t141;

    // 0x18177ef8f: mov ecx, ebx
    rcx = t140;

    // 0x18177ef91: xor cl, r9b
    rcx = t142;

    // 0x18177ef94: and cl, r10b
    rcx = t143;

    // 0x18177ef97: xor cl, r9b
    rcx = t144;

    // 0x18177ef9a: xor r11, rdi
    r11 = t145;

    // 0x18177efa7: imul r11, rdi
    r11 = t146;

    // 0x18177efab: xor r14, r13
    r14 = t147;

    // 0x18177efb8: imul r14, rdi
    r14 = t148;

    // 0x18177efbc: xor r14, r11
    r14 = t149;

    // 0x18177efc9: xor rdi, r14
    rdi = t150;

    // 0x18177efcc: xor rdx, rsi
    rdx = t151;

    // 0x18177efd9: imul rdx, rsi
    rdx = t152;

    // 0x18177efdd: xor rdx, r11
    rdx = t153;

    // 0x18177efea: xor rsi, rdx
    rsi = t154;

    // 0x18177efed: or rsi, rdi
    rsi = t155;

    // 0x18177eff0: xor rax, r8
    rax = t156;

    // 0x18177eff3: imul rax, r12
    rax = t157;

    // 0x18177eff7: xor rax, r11
    rax = t158;

    // 0x18177f004: xor rdx, rax
    rdx = t159;

    // 0x18177f007: or rdx, rsi
    rdx = t160;

    // 0x18177f00a: not cl
    rcx = t161;

    // 0x18177f00c: setne al
    rax = t162;

    // 0x18177f00f: and al, cl
    rax = t163;

    // 0x18177f011: xor bl, al
    rbx = t164;

    // 0x18177f013: and bl, r10b
    rbx = t165;

    // 0x18177f016: xor bl, al
    rbx = t166;

    // 0x18177f018: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3821;

    // 0x18177f01f: mov rcx, r11
    rcx = v21457;

    // 0x18177f029: movzx eax, bl
    rax = t167;

    // 0x18177f02c: or rax, rcx
    rax = v21470;

    // 0x18177f040: imul rax, rcx
    rax = t168;

    // 0x18177f044: mov rdi, qword ptr [rbp - 0x58]
    rdi = v20348;

    // 0x18177f048: mov rdx, rdi
    rdx = v21493;

    // 0x18177f04e: mov r8, qword ptr [rbp - 0x180]
    r8 = v20423;

    // 0x18177f055: sub rdx, r8
    rdx = v21497;

    // 0x18177f065: add rax, rdx
    rax = t169;

    // 0x18177f070: sub r15, r8
    r15 = v21479;

    // 0x18177f073: sub r15, rax
    r15 = v21537;

    // 0x18177f079: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v18543;

    // 0x18177f087: imul r15, rsi
    r15 = v21553;

    // 0x18177f08b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2794;

    // 0x18177f093: add rsi, rdx
    rsi = v21517;

    // 0x18177f096: mov rcx, r8
    rcx = v21505;

    // 0x18177f099: add rcx, rdi
    rcx = v21493;

    // 0x18177f09c: sub rsi, rax
    rsi = v21580;

    // 0x18177f09f: add rcx, rax
    rcx = v21590;

    // 0x18177f0bd: add rax, rsi
    rax = v21640;

    // 0x18177f0d9: mov r9, rcx
    r9 = v21681;

    // 0x18177f0dc: mov r10, qword ptr [rbp - 0x2f0]
    r10 = v3660;

    // 0x18177f0ff: mov rax, rcx
    rax = v21692;

    // 0x18177f105: add rdx, rsi
    rdx = v21698;

    // 0x18177f108: mov rsi, qword ptr [rbp - 0x2f8]
    rsi = v3673;

    // 0x18177f117: add r8, rdx
    r8 = v21711;

    // 0x18177f11a: add rax, r10
    rax = v21690;

    // 0x18177f12e: mov r8, rsi
    r8 = v21719;

    // 0x18177f145: mov rax, rcx
    rax = v21692;

    // 0x18177f156: add rdx, rsi
    rdx = v21799;

    // 0x18177f15d: add r9, rdx
    r9 = v21803;

    // 0x18177f167: sub rax, r10
    rax = v21783;

    // 0x18177f171: sbb r9, r8
    r9 = v21815;

    // 0x18177f185: mov rdx, r11
    rdx = v21457;

    // 0x18177f188: xor rdx, rax
    rdx = v21872;

    // 0x18177f18f: mov rsi, rdx
    rsi = v21883;

    // 0x18177f19c: mov rcx, rdx
    rcx = v21883;

    // 0x18177f1b0: mov rcx, r11
    rcx = v21457;

    // 0x18177f1b3: xor rcx, r9
    rcx = v21916;

    // 0x18177f1ba: mov rdi, rcx
    rdi = v21927;

    // 0x18177f1bd: mov r8, rcx
    r8 = v21927;

    // 0x18177f1c6: mov rcx, r8
    rcx = v21933;

    // 0x18177f1e8: mov rcx, qword ptr [rbp - 0x2c0]
    rcx = v3552;

    // 0x18177f231: mov r9, rax
    r9 = v22096;

    // 0x18177f244: mov rax, qword ptr [rbp - 0x288]
    rax = v4255;

    // 0x18177f252: mov rsi, rax
    rsi = v22144;

    // 0x18177f278: mov rdi, rax
    rdi = v22187;

    // 0x18177f282: mov rsi, rdi
    rsi = v22207;

    // 0x18177f28b: mov rcx, rdi
    rcx = v22207;

    // 0x18177f29f: mov r10, rax
    r10 = v22187;

    // 0x18177f2a9: mov r11, r10
    r11 = v22249;

    // 0x18177f2b2: mov rcx, r10
    rcx = v22249;

    // 0x18177f2c6: mov rbx, rax
    rbx = v22187;

    // 0x18177f2d0: mov r14, rbx
    r14 = v22291;

    // 0x18177f2d9: mov rcx, rbx
    rcx = v22291;

    // 0x18177f2f4: mov r12, rax
    r12 = v22331;

    // 0x18177f2fd: mov rcx, rax
    rcx = v22331;

    // 0x18177f3ce: mov rax, qword ptr [rbp - 0x98]
    rax = v3085;

    // 0x18177f3e3: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4223;

    // 0x18177f425: mov rax, qword ptr [rbp - 0x330]
    rax = v5484;

    // 0x18177f45f: mov rsi, rbx
    rsi = v22794;

    // 0x18177f469: mov rdx, rsi
    rdx = v22812;

    // 0x18177f475: mov rcx, rsi
    rcx = v22812;

    // 0x18177f489: mov r8, rbx
    r8 = v22794;

    // 0x18177f493: mov r15, r8
    r15 = v22856;

    // 0x18177f49b: mov rcx, r8
    rcx = v22856;

    // 0x18177f4af: mov r12, rbx
    r12 = v22794;

    // 0x18177f4b9: mov r13, r12
    r13 = v22898;

    // 0x18177f4c1: mov rcx, r12
    rcx = v22898;

    // 0x18177f4dc: mov r14, rbx
    r14 = v22938;

    // 0x18177f4e4: mov rcx, rbx
    rcx = v22938;

    // 0x18177f4eb: shr r14, cl
    r14 = v22946;

    // 0x18177f4f6: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5760;

    // 0x18177f578: mov r9, rcx
    r9 = v22983;

    // 0x18177f58f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v22619;

    // 0x18177f5a7: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5542;

    // 0x18177f5b0: mov rdi, qword ptr [rbp - 0x38]
    rdi = v22096;

    // 0x18177f5f7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v22066;

    // 0x18177f62b: mov r10, rdi
    r10 = v23391;

    // 0x18177f635: mov r12, r10
    r12 = v23409;

    // 0x18177f642: mov rcx, r10
    rcx = v23409;

    // 0x18177f656: mov r9, rdi
    r9 = v23391;

    // 0x18177f660: mov rbx, r9
    rbx = v23453;

    // 0x18177f669: mov rcx, r9
    rcx = v23453;

    // 0x18177f67d: mov rsi, rdi
    rsi = v23391;

    // 0x18177f687: mov rdx, rsi
    rdx = v23495;

    // 0x18177f6c7: mov rcx, rsi
    rcx = v23495;

    // 0x18177f6e2: mov r15, rdi
    r15 = v23607;

    // 0x18177f70a: mov rcx, rdi
    rcx = v23607;

    // 0x18177f7ae: mov rsi, qword ptr [rbp - 0x68]
    rsi = v21982;

    // 0x18177f7ce: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v23313;

    // 0x18177f7fc: mov rax, qword ptr [rbp - 0x328]
    rax = v7314;

    // 0x18177f814: mov rcx, rax
    rcx = v23983;

    // 0x18177f83b: mov rdi, rax
    rdi = v24028;

    // 0x18177f845: mov r9, rdi
    r9 = v24046;

    // 0x18177f852: mov rcx, rdi
    rcx = v24046;

    // 0x18177f866: mov r11, rax
    r11 = v24028;

    // 0x18177f870: mov rdx, r11
    rdx = v24090;

    // 0x18177f879: mov rcx, r11
    rcx = v24090;

    // 0x18177f88d: mov rbx, rax
    rbx = v24028;

    // 0x18177f897: mov r14, rbx
    r14 = v24132;

    // 0x18177f8a0: mov rcx, rbx
    rcx = v24132;

    // 0x18177f8bb: mov r12, rax
    r12 = v24172;

    // 0x18177f8c4: mov rcx, rax
    rcx = v24172;

    // 0x18177f8d6: mov r8, qword ptr [rbp - 0x2a8]
    r8 = v7616;

    // 0x18177f97c: mov rax, qword ptr [rbp - 0xa8]
    rax = v22619;

    // 0x18177f983: mov rdx, qword ptr [rbp - 0x148]
    rdx = v7406;

    // 0x18177f9bd: mov rax, qword ptr [rbp - 0x320]
    rax = v8538;

    // 0x18177f9fc: mov rsi, r14
    rsi = v24569;

    // 0x18177fa06: mov r9, rsi
    r9 = v24587;

    // 0x18177fa11: mov rcx, rsi
    rcx = v24587;

    // 0x18177fa25: mov r8, r14
    r8 = v24569;

    // 0x18177fa2f: mov r12, r8
    r12 = v24631;

    // 0x18177fa37: mov rcx, r8
    rcx = v24631;

    // 0x18177fa4b: mov r11, r14
    r11 = v24569;

    // 0x18177fa55: mov r13, r11
    r13 = v24673;

    // 0x18177fa5d: mov rcx, r11
    rcx = v24673;

    // 0x18177fa78: mov rax, r14
    rax = v24713;

    // 0x18177fa80: mov rcx, r14
    rcx = v24713;

    // 0x18177fa92: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9046;

    // 0x18177fb12: mov rsi, rdx
    rsi = v24758;

    // 0x18177fb32: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8591;

    // 0x18177fb38: mov rdi, qword ptr [rbp - 0x38]
    rdi = v22096;

    // 0x18177fb5f: mov r12, rsi
    r12 = v24913;

    // 0x18177fba9: mov r14, r13
    r14 = v25126;

    // 0x18177fbb3: mov r10, r14
    r10 = v25144;

    // 0x18177fbc0: mov rcx, r14
    rcx = v25144;

    // 0x18177fbd4: mov r9, r13
    r9 = v25126;

    // 0x18177fbde: mov rdi, r9
    rdi = v25188;

    // 0x18177fbe7: mov rcx, r9
    rcx = v25188;

    // 0x18177fbfb: mov rsi, r13
    rsi = v25126;

    // 0x18177fc05: mov rdx, rsi
    rdx = v25230;

    // 0x18177fc0e: mov r11, qword ptr [rbp - 0xe8]
    r11 = v9643;

    // 0x18177fc31: mov rcx, rsi
    rcx = v25230;

    // 0x18177fc4c: mov r12, r13
    r12 = v25318;

    // 0x18177fc73: mov rcx, r13
    rcx = v25318;

    // 0x18177fd16: mov rsi, qword ptr [rbp - 0x68]
    rsi = v21982;

    // 0x18177fd7b: mov rax, qword ptr [rbp - 0x318]
    rax = v10192;

    // 0x18177fd93: mov rcx, rax
    rcx = v25749;

    // 0x18177fdb1: mov rdx, rax
    rdx = v25794;

    // 0x18177fdc5: mov rdi, rdx
    rdi = v25812;

    // 0x18177fdd2: mov rcx, rdx
    rcx = v25812;

    // 0x18177fde6: mov r8, rax
    r8 = v25794;

    // 0x18177fdf0: mov r9, r8
    r9 = v25856;

    // 0x18177fdf9: mov rcx, r8
    rcx = v25856;

    // 0x18177fe0d: mov r11, rax
    r11 = v25794;

    // 0x18177fe17: mov rbx, r11
    rbx = v25898;

    // 0x18177fe20: mov rcx, r11
    rcx = v25898;

    // 0x18177fe27: shr rbx, cl
    rbx = v25906;

    // 0x18177fe3b: mov r15, rax
    r15 = v25938;

    // 0x18177fe44: mov rcx, rax
    rcx = v25938;

    // 0x18177fe4b: shr r15, cl
    r15 = v25946;

    // 0x18177fef5: mov rax, qword ptr [rbp - 0xa8]
    rax = v22619;

    // 0x18177fefc: mov rdx, qword ptr [rbp - 0x140]
    rdx = v12077;

    // 0x18177ff39: mov rax, qword ptr [rbp - 0x310]
    rax = v11173;

    // 0x18177ff79: mov rdi, r9
    rdi = v26324;

    // 0x18177ff83: mov r8, rdi
    r8 = v26342;

    // 0x18177ff8e: mov rcx, rdi
    rcx = v26342;

    // 0x18177ffa2: mov r14, r9
    r14 = v26324;

    // 0x18177ffac: mov rsi, r14
    rsi = v26386;

    // 0x18177ffb4: mov rcx, r14
    rcx = v26386;

    // 0x18177ffbb: shr rsi, cl
    rsi = v26394;

    // 0x18177ffc8: mov r11, r9
    r11 = v26324;

    // 0x18177ffd2: mov r13, r11
    r13 = v26428;

    // 0x18177ffda: mov rcx, r11
    rcx = v26428;

    // 0x18177fff5: mov rax, r9
    rax = v26468;

    // 0x18177fffd: mov rcx, r9
    rcx = v26468;

    // 0x181780004: shr rax, cl
    rax = v26476;

    // 0x18178000f: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v11548;

    // 0x181780092: mov rdi, rdx
    rdi = v26513;

    // 0x1817800b2: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v11134;

    // 0x1817800bb: mov rsi, qword ptr [rbp - 0x38]
    rsi = v22096;

    // 0x1817800e8: mov rbx, rdi
    rbx = v26668;

    // 0x181780130: mov r10, rdi
    r10 = v26887;

    // 0x18178013a: mov r13, r10
    r13 = v26905;

    // 0x181780145: mov rcx, r10
    rcx = v26905;

    // 0x181780159: mov r9, rdi
    r9 = v26887;

    // 0x181780163: mov r8, r9
    r8 = v26949;

    // 0x18178016b: mov rcx, r9
    rcx = v26949;

    // 0x18178017f: mov rsi, rdi
    rsi = v26887;

    // 0x181780189: mov rdx, rsi
    rdx = v26991;

    // 0x181780191: mov rcx, rsi
    rcx = v26991;

    // 0x1817801ac: mov r12, rdi
    r12 = v27031;

    // 0x1817801b4: mov rcx, rdi
    rcx = v27031;

    // 0x18178028b: mov rsi, qword ptr [rbp - 0x68]
    rsi = v21982;

    // 0x1817802d8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v25705;

    // 0x1817802f0: mov rax, qword ptr [rbp - 0x250]
    rax = v13727;

    // 0x181780308: mov rdx, rax
    rdx = v27498;

    // 0x18178032a: mov r9, rax
    r9 = v27541;

    // 0x181780334: mov rdx, r9
    rdx = v27559;

    // 0x181780341: mov rcx, r9
    rcx = v27559;

    // 0x181780355: mov r8, rax
    r8 = v27541;

    // 0x18178035f: mov r10, r8
    r10 = v27603;

    // 0x181780368: mov rcx, r8
    rcx = v27603;

    // 0x18178037c: mov rbx, rax
    rbx = v27541;

    // 0x181780386: mov r14, rbx
    r14 = v27645;

    // 0x18178038f: mov rcx, rbx
    rcx = v27645;

    // 0x1817803aa: mov r12, rax
    r12 = v27685;

    // 0x1817803b3: mov rcx, rax
    rcx = v27685;

    // 0x1817803c5: mov r11, qword ptr [rbp - 0x230]
    r11 = v14031;

    // 0x181780464: mov rax, qword ptr [rbp - 0xa8]
    rax = v22619;

    // 0x1817804a9: mov rax, qword ptr [rbp - 0x228]
    rax = v14737;

    // 0x1817804e8: mov rdx, r9
    rdx = v28079;

    // 0x1817804f2: mov r8, rdx
    r8 = v28097;

    // 0x1817804fd: mov rcx, rdx
    rcx = v28097;

    // 0x181780511: mov rbx, r9
    rbx = v28079;

    // 0x18178051b: mov rsi, rbx
    rsi = v28141;

    // 0x181780523: mov rcx, rbx
    rcx = v28141;

    // 0x181780537: mov r12, r9
    r12 = v28079;

    // 0x181780541: mov r13, r12
    r13 = v28183;

    // 0x181780549: mov rcx, r12
    rcx = v28183;

    // 0x181780564: mov r14, r9
    r14 = v28223;

    // 0x18178056c: mov rcx, r9
    rcx = v28223;

    // 0x18178057e: mov r10, qword ptr [rbp - 0x50]
    r10 = v15096;

    // 0x18178060d: mov rsi, r10
    rsi = v28268;

    // 0x18178061f: mov rcx, qword ptr [rbp - 0x190]
    rcx = v14700;

    // 0x181780626: mov rdx, qword ptr [rbp - 0x38]
    rdx = v22096;

    // 0x181780650: mov rdi, rsi
    rdi = v28425;

    // 0x18178065e: mov rax, qword ptr [rbp - 0x90]
    rax = v13624;

    // 0x181780665: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v27921;

    // 0x181780672: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v27971;

    // 0x1817806b3: mov r8, rdi
    r8 = v28660;

    // 0x1817806bd: mov r9, r8
    r9 = v28678;

    // 0x1817806ca: mov rcx, r8
    rcx = v28678;

    // 0x1817806de: mov rsi, rdi
    rsi = v28660;

    // 0x1817806e8: mov rbx, rsi
    rbx = v28722;

    // 0x1817806f1: mov rcx, rsi
    rcx = v28722;

    // 0x181780705: mov rdx, rdi
    rdx = v28660;

    // 0x18178070f: mov rax, rdx
    rax = v28764;

    // 0x181780718: mov rcx, rdx
    rcx = v28764;

    // 0x181780733: mov r12, rdi
    r12 = v28804;

    // 0x18178073c: mov rcx, rdi
    rcx = v28804;

    // 0x1817807a9: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v15650;

    // 0x1817807c7: mov r9, qword ptr [rbp - 0x50]
    r9 = v15096;

    // 0x18178080a: mov rdi, qword ptr [rbp - 0x68]
    rdi = v21982;

    // 0x181780828: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v27952;

    // 0x18178083d: mov rax, rcx
    rax = v29163;

    // 0x181780854: mov r9, qword ptr [rbp - 0x300]
    r9 = v7134;

    // 0x18178085e: mov r11, qword ptr [rbp - 0x2a8]
    r11 = v24393;

    // 0x18178089c: mov rsi, qword ptr [rbp - 0x70]
    rsi = v27454;

    // 0x1817808a7: mov r12, rdx
    r12 = v29287;

    // 0x1817808b3: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v25685;

    // 0x1817808ba: mov rcx, rdx
    rcx = v29318;

    // 0x1817808c1: or rsi, rcx
    rsi = v29322;

    // 0x1817808c4: mov rcx, rsi
    rcx = v29329;

    // 0x1817808d4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v25672;

    // 0x1817808dc: or rsi, rcx
    rsi = v29349;

    // 0x1817808ec: mov rcx, qword ptr [rbp - 0x60]
    rcx = v27423;

    // 0x1817808f4: or rsi, rcx
    rsi = v29374;

    // 0x181780904: mov rsi, r12
    rsi = v29291;

    // 0x18178090b: or rcx, rsi
    rcx = v29399;

    // 0x181780930: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v3565;

    // 0x181780937: mov rsi, rdi
    rsi = v29472;

    // 0x18178093a: add rsi, rcx
    rsi = v29406;

    // 0x18178093d: mov r8, rsi
    r8 = v29476;

    // 0x181780944: mov rsi, qword ptr [rbp - 0x2c0]
    rsi = v3552;

    // 0x181780952: or rax, rdx
    rax = v29318;

    // 0x181780960: mov rsi, qword ptr [rbp - 0x118]
    rsi = v20173;

    // 0x18178096b: mov rdx, r13
    rdx = v29501;

    // 0x18178097a: mov rdx, r8
    rdx = v29484;

    // 0x18178097d: sub rdx, rcx
    rdx = v29563;

    // 0x181780984: sbb r13, rax
    r13 = v29501;

    // 0x1817809a0: mov r12, r11
    r12 = v29204;

    // 0x1817809e8: mov rdi, qword ptr [rbp - 0x2b8]
    rdi = v7369;

    // 0x181780a1f: mov rdx, rax
    rdx = v29780;

    // 0x181780a9e: mov rax, qword ptr [rbp - 0x60]
    rax = v27423;

    // 0x181780aa5: mov rdx, qword ptr [rbp - 0x38]
    rdx = v29287;

    // 0x181780abd: mov r10, qword ptr [rbp - 0xe8]
    r10 = v25685;

    // 0x181780acc: mov r9, qword ptr [rbp - 0x80]
    r9 = v25672;

    // 0x181780ad0: mov r8, r9
    r8 = v30041;

    // 0x181780add: or rcx, r8
    rcx = v30045;

    // 0x181780aed: mov rcx, rax
    rcx = v29985;

    // 0x181780af4: or rbx, rcx
    rbx = v30077;

    // 0x181780af7: mov r14, qword ptr [rbp - 0x2c0]
    r14 = v3552;

    // 0x181780afe: mov rcx, r14
    rcx = v30091;

    // 0x181780b05: mov r8, rdx
    r8 = v29989;

    // 0x181780b0c: add r8, rcx
    r8 = v30095;

    // 0x181780b1c: mov rbx, qword ptr [rbp - 0x2b8]
    rbx = v29745;

    // 0x181780b23: mov rdi, qword ptr [rbp - 0x48]
    rdi = v29780;

    // 0x181780b5e: or rsi, r9
    rsi = v30217;

    // 0x181780b6e: mov rsi, rax
    rsi = v29985;

    // 0x181780b75: or rdx, rsi
    rdx = v30249;

    // 0x181780b78: mov rax, qword ptr [rbp - 0x18]
    rax = v28563;

    // 0x181780b9a: or rsi, rax
    rsi = v30300;

    // 0x181780ba4: mov rdx, qword ptr [rbp - 0x20]
    rdx = v29476;

    // 0x181780baf: mov rdi, qword ptr [rbp - 0x50]
    rdi = v29545;

    // 0x181780bb3: mov rax, rdi
    rax = v30338;

    // 0x181780bb6: sbb rax, qword ptr [rbp - 0x158]
    rax = v30340;

    // 0x181780bbd: mov r10, qword ptr [rbp - 0x340]
    r10 = v2673;

    // 0x181780bc4: mov rbx, qword ptr [rbp - 0x150]
    rbx = v18965;

    // 0x181780bce: mov rax, qword ptr [rbp - 0x258]
    rax = v19122;

    // 0x181780bd9: mov rax, qword ptr [rbp - 0x298]
    rax = v19633;

    // 0x181780be4: mov rax, qword ptr [rbp - 0x260]
    rax = v20011;

    // 0x181780bf2: mov rax, qword ptr [rbp - 0x280]
    rax = v20099;

    // 0x181780c0b: mov r8, qword ptr [rbp - 0x28]
    r8 = v29565;

    // 0x181780c12: sbb rdi, r13
    rdi = v30338;

    // 0x181780c15: sbb rcx, rsi
    rcx = v30417;

    // 0x181780c18: mov rax, qword ptr [rbp - 0x2b0]
    rax = v20385;

    // 0x181780c2a: or rcx, r13
    rcx = v30427;

    // 0x181780c37: mov rdi, r8
    rdi = v30434;

    // 0x181780c3a: mov rax, r8
    rax = v30434;

    // 0x181780c4e: add rdx, rdi
    rdx = v30493;

    // 0x181780c55: add rcx, rdx
    rcx = v30504;

    // 0x181780c58: add rax, qword ptr [rbp - 0x268]
    rax = v21834;

    // 0x181780c66: mov r8, qword ptr [rbp - 0x88]
    r8 = v18010;

    // 0x181780c75: mov r15, qword ptr [rbp - 0x178]
    r15 = v21737;

    // 0x181780c7c: add r15, rax
    r15 = v30546;

    // 0x181780c7f: mov r14, qword ptr [rbp - 0x180]
    r14 = v21756;

    // 0x181780c95: mov rdi, qword ptr [rbp - 0x1d0]
    rdi = v2890;

    // 0x181780ca2: mov r9, qword ptr [rbp - 0x160]
    r9 = v18129;

    // 0x181780cac: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3085;

    // 0x181780cb8: mov r12, qword ptr [rbp - 0x270]
    r12 = v21783;

    // 0x181780cbf: sub r12, rax
    r12 = v30615;

    // 0x181780cc2: mov rdx, qword ptr [rbp - 0x278]
    rdx = v21815;

    // 0x181780cc9: sbb rdx, rcx
    rdx = v30625;

    // 0x181780ccc: mov rax, qword ptr [rbp - 0x2a0]
    rax = v20404;

    // 0x181780cda: mov rcx, rdx
    rcx = v30627;

    // 0x181780cdd: mov r13, rdx
    r13 = v30627;

    // 0x181780ce8: add r15, r9
    r15 = v30656;

    // 0x181780cfd: mov r11, qword ptr [rbp - 0x200]
    r11 = v18591;

    // 0x181780d07: mov rax, qword ptr [rbp - 0x2f0]
    rax = v3660;

    // 0x181780d1f: add rdx, rsi
    rdx = v30705;

    // 0x181780d22: mov rsi, qword ptr [rbp - 0x2f8]
    rsi = v3673;

    // 0x181780d2d: add rsi, rdx
    rsi = v30716;

    // 0x181780d30: add rax, r12
    rax = v30617;

    // 0x181780d36: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v20255;

    // 0x181780d44: sub rax, r9
    rax = v30738;

    // 0x181780d47: sbb rsi, rcx
    rsi = v30746;

    // 0x181780d4a: mov rcx, qword ptr [rbp - 0x188]
    rcx = v21644;

    // 0x181780d60: add rax, r15
    rax = v30660;

    // 0x181780d7e: mov rcx, qword ptr [rbp - 0x238]
    rcx = v17229;

    // 0x181780d88: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v17394;

    // 0x181780d8f: imul rax, r9
    rax = v30846;

    // 0x181780d96: mov rdx, qword ptr [rbp - 0x170]
    rdx = v17726;

    // 0x181780dad: mov r15, qword ptr [rbp - 0x1a0]
    r15 = v17695;

    // 0x181780db8: mov rdx, qword ptr [rbp - 0x218]
    rdx = v17827;

    // 0x181780dc2: sub rdx, rcx
    rdx = v30896;

    // 0x181780dc5: mov rsi, rdx
    rsi = v30904;

    // 0x181780dd5: mov rdi, qword ptr [rbp - 0x208]
    rdi = v18843;

    // 0x181780ddf: mov rsi, qword ptr [rbp - 0x308]
    rsi = v3526;

    // 0x181780de9: add rax, rcx
    rax = v30936;

    // 0x181780dec: sub rdi, rcx
    rdi = v30926;

    // 0x181780df3: add rax, rdx
    rax = v30944;

    // 0x181780df6: sub rdi, rdx
    rdi = v30952;

    // 0x181780e06: mov r11, qword ptr [rbp - 0x1b0]
    r11 = v18543;

    // 0x181780e0d: imul rcx, r11
    rcx = v30982;

    // 0x181780e31: mov r14, qword ptr [rbp - 0x138]
    r14 = v18933;

    // 0x181780e3c: add rax, rdx
    rax = v31024;

    // 0x181780e7d: add rcx, rax
    rcx = v31092;

    // 0x181780e87: imul rcx, r9
    rcx = v31102;

    // 0x181780e9f: sub rax, rdx
    rax = v31114;

    // 0x181780eb4: sub rax, rdi
    rax = v31136;

    // 0x181780ec4: imul r8, qword ptr [rbp - 0x110]
    r8 = v31162;

    // 0x181780edc: imul r9, r11
    r9 = v31184;

    // 0x181780ef1: add rcx, rdx
    rcx = v31216;

    // 0x181780ef4: add rcx, rdi
    rcx = v31224;

    // 0x181780efd: add rcx, rax
    rcx = v31248;

    // 0x181780f10: mov r12, r10
    r12 = v30350;

    // 0x181780f1a: pop rbp
    rbp = v2057;

    // 0x180b6df7f: mov rbp, rsp
    rbp = v31297;

    // 0x180b6df8d: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x180b6df92: mov r15, qword ptr [r12 + 0x198]
    r15 = v31038;

    // 0x180b6df9a: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v31067;

    // 0x180b6dfb4: mov r8, rcx
    r8 = v31353;

    // 0x180b6dfcb: mov rsi, r15
    rsi = v31332;

    // 0x180b6dfe4: mov rdx, r15
    rdx = v31332;

    // 0x180b6e039: mov r8, r11
    r8 = v31330;

    // 0x180b6e03c: xor r8, rdi
    r8 = t170;

    // 0x180b6e03f: imul r8, rdi
    r8 = t171;

    // 0x180b6e043: mov rdx, r8
    rdx = v31560;

    // 0x180b6e046: shr rdx, 0x3c
    rdx = t172;

    // 0x180b6e04d: mov r13, r10
    r13 = v31334;

    // 0x180b6e053: mov rsi, r8
    rsi = v31560;

    // 0x180b6e058: shr rsi, cl
    rsi = t173;

    // 0x180b6e05b: mov ecx, edx
    rcx = t174;

    // 0x180b6e05d: shr rsi, cl
    rsi = t175;

    // 0x180b6e060: xor rsi, r8
    rsi = t176;

    // 0x180b6e063: imul rsi, rdi
    rsi = t177;

    // 0x180b6e071: mov rdi, r11
    rdi = v31330;

    // 0x180b6e074: xor rdi, r10
    rdi = t178;

    // 0x180b6e077: imul rdi, r10
    rdi = t179;

    // 0x180b6e07b: mov rdx, rdi
    rdx = v31627;

    // 0x180b6e07e: shr rdx, 0x3c
    rdx = t180;

    // 0x180b6e082: mov r12, rdi
    r12 = v31627;

    // 0x180b6e08a: shr r12, cl
    r12 = t181;

    // 0x180b6e08d: mov ecx, edx
    rcx = t182;

    // 0x180b6e08f: shr r12, cl
    r12 = t183;

    // 0x180b6e092: xor r12, rdi
    r12 = t184;

    // 0x180b6e09f: mov rax, r11
    rax = v31330;

    // 0x180b6e0a6: xor r11, r9
    r11 = t185;

    // 0x180b6e0a9: imul r11, r9
    r11 = t186;

    // 0x180b6e0ad: mov rdx, r11
    rdx = v31692;

    // 0x180b6e0b0: shr rdx, 0x3c
    rdx = t187;

    // 0x180b6e0b4: mov rdi, r11
    rdi = v31692;

    // 0x180b6e0bc: shr rdi, cl
    rdi = t188;

    // 0x180b6e0bf: mov ecx, edx
    rcx = t189;

    // 0x180b6e0c1: shr rdi, cl
    rdi = t190;

    // 0x180b6e0c4: imul r12, r10
    r12 = t191;

    // 0x180b6e0d2: mov rbx, rax
    rbx = v31672;

    // 0x180b6e0d5: xor rbx, r10
    rbx = t192;

    // 0x180b6e0d8: imul rbx, r10
    rbx = t193;

    // 0x180b6e0dc: mov rdx, rbx
    rdx = v31745;

    // 0x180b6e0df: shr rdx, 0x3c
    rdx = t194;

    // 0x180b6e0e3: mov r14, rbx
    r14 = v31745;

    // 0x180b6e0e9: shr r14, cl
    r14 = t195;

    // 0x180b6e0ec: mov ecx, edx
    rcx = t196;

    // 0x180b6e0ee: shr r14, cl
    r14 = t197;

    // 0x180b6e0f1: xor rdi, r11
    rdi = t198;

    // 0x180b6e0f4: imul rdi, r9
    rdi = t199;

    // 0x180b6e0f8: xor r14, rbx
    r14 = t200;

    // 0x180b6e0fb: imul r14, r10
    r14 = t201;

    // 0x180b6e103: xor rsi, r12
    rsi = t202;

    // 0x180b6e106: xor rdi, r12
    rdi = t203;

    // 0x180b6e109: xor r14, r12
    r14 = t204;

    // 0x180b6e11e: sete al
    rax = t205;

    // 0x180b6e124: setne r10b
    r10 = t206;

    // 0x180b6e139: sete al
    rax = t207;

    // 0x180b6e13f: setne dl
    rdx = t208;

    // 0x180b6e158: sete al
    rax = t209;

    // 0x180b6e15e: setne r12b
    r12 = t210;

    // 0x180b6e16c: mov r8, r15
    r8 = v31332;

    // 0x180b6e16f: mov rbx, r15
    rbx = v31332;

    // 0x180b6e179: mov rsi, rbx
    rsi = v31962;

    // 0x180b6e180: mov rdx, r13
    rdx = v31575;

    // 0x180b6e18f: mov rdi, rbx
    rdi = v31962;

    // 0x180b6e1ae: mov rbx, r15
    rbx = v31332;

    // 0x180b6e1b8: mov rsi, rbx
    rsi = v32045;

    // 0x180b6e1bf: mov r9, rbx
    r9 = v32045;

    // 0x180b6e1d4: mov r15, qword ptr [rbp - 0x80]
    r15 = v31353;

    // 0x180b6e1e0: mov rdx, r9
    rdx = v32085;

    // 0x180b6e205: mov r11, r8
    r11 = v31951;

    // 0x180b6e20f: mov rsi, r11
    rsi = v32146;

    // 0x180b6e216: mov r14, r11
    r14 = v32146;

    // 0x180b6e260: mov r14, r8
    r14 = v31951;

    // 0x180b6e263: mov r13, r8
    r13 = v31951;

    // 0x180b6e26d: mov rsi, r14
    rsi = v32262;

    // 0x180b6e274: mov r15, r14
    r15 = v32262;

    // 0x180b6e2b5: or r12, qword ptr [rbp - 0x30]
    r12 = v31947;

    // 0x180b6e2b9: mov rax, qword ptr [rbp - 0x28]
    rax = v31901;

    // 0x180b6e2bd: or rax, r12
    rax = t211;

    // 0x180b6e2c0: or r10, rax
    r10 = t212;

    // 0x180b6e2ca: or rcx, rax
    rcx = v32384;

    // 0x180b6e2d4: or r10, rcx
    r10 = v32377;

    // 0x180b6e2e1: imul rcx, r10
    rcx = t213;

    // 0x180b6e2ef: add rax, rcx
    rax = t214;

    // 0x180b6e2fc: mov rbx, qword ptr [rbp - 0x38]
    rbx = v31575;

    // 0x180b6e303: mov r8, qword ptr [rbp - 0x78]
    r8 = v31282;

    // 0x180b6e307: mov rdx, qword ptr [r8 + 0xc0]
    rdx = v30404;

    // 0x180b6e337: mov r9, qword ptr [rbp - 0x80]
    r9 = v31353;

    // 0x180b6e355: mov rdi, rdx
    rdi = v32530;

    // 0x180b6e35c: mov rcx, qword ptr [r8 + 0x178]
    rcx = v2057;

    // 0x180b6e368: lea rsi, [rcx + rdx]
    rsi = t215;

    // 0x180b6e376: and r10, rsi
    r10 = t216;

    // 0x180b6e379: mov rsi, rcx
    rsi = v32545;

    // 0x180b6e37c: shr rsi, 0x2a
    rsi = t217;

    // 0x180b6e383: adc esi, 0
    rsi = t218;

    // 0x180b6e386: shl rsi, 0x2a
    rsi = t219;

    // 0x180b6e38a: sub r10, r11
    r10 = t220;

    // 0x180b6e38d: add r10, rsi
    r10 = t221;

    // 0x180b6e39d: sub rcx, r11
    rcx = t222;

    // 0x180b6e3a0: add rcx, rdx
    rcx = t223;

    // 0x180b6e3a3: imul r10, rdi
    r10 = v32601;

    // 0x180b6e3a7: sub rcx, r10
    rcx = t224;

    // 0x180b6e3b4: add rax, rcx
    rax = t225;

    // 0x180b6e3c1: mov rdi, r13
    rdi = v32253;

    // 0x180b6e3c4: mov r8, r13
    r8 = v32253;

    // 0x180b6e3ce: mov rsi, r8
    rsi = v32669;

    // 0x180b6e3db: mov rdx, r8
    rdx = v32669;

    // 0x180b6e3f5: mov r14, r13
    r14 = v32253;

    // 0x180b6e3ff: mov rsi, r14
    rsi = v32735;

    // 0x180b6e406: mov r13, r14
    r13 = v32735;

    // 0x180b6e421: mov r15, rdi
    r15 = v32658;

    // 0x180b6e42b: mov rsi, r15
    rsi = v32783;

    // 0x180b6e432: mov r12, r15
    r12 = v32783;

    // 0x180b6e492: mov r15, rdi
    r15 = v32658;

    // 0x180b6e49c: mov rsi, r15
    rsi = v32928;

    // 0x180b6e4a3: mov r12, r15
    r12 = v32928;

    // 0x180b6e4dd: mov r13, rdi
    r13 = v32658;

    // 0x180b6e4e7: mov rsi, r13
    rsi = v33019;

    // 0x180b6e4ee: mov r12, r13
    r12 = v33019;

    // 0x180b6e544: mov rax, qword ptr [rbp - 0x38]
    rax = v31575;

    // 0x180b6e55b: mov r14, rdi
    r14 = v32658;

    // 0x180b6e565: mov rsi, r14
    rsi = v33176;

    // 0x180b6e56e: mov r12, rax
    r12 = v33151;

    // 0x180b6e577: mov r8, r14
    r8 = v33176;

    // 0x180b6e584: mov rax, qword ptr [rbp - 0x78]
    rax = v31282;

    // 0x180b6e588: mov rcx, qword ptr [rax]
    rcx = v30352;

    // 0x180b6e592: mov rcx, qword ptr [rax + 0x38]
    rcx = v30365;

    // 0x180b6e59d: mov rcx, qword ptr [rax + 0x50]
    rcx = v2234;

    // 0x180b6e5a8: mov rcx, qword ptr [rax + 0x78]
    rcx = v30378;

    // 0x180b6e5b3: mov rcx, qword ptr [rax + 0x80]
    rcx = v30391;

    // 0x180b6e5c1: mov rcx, qword ptr [rax + 0xb8]
    rcx = v2054;

    // 0x180b6e5cf: mov rcx, qword ptr [rax + 0xc8]
    rcx = v30460;

    // 0x180b6e5dd: mov rcx, qword ptr [rax + 0x120]
    rcx = v2058;

    // 0x180b6e5e4: mov rsi, qword ptr [rax + 0x170]
    rsi = v30783;

    // 0x180b6e607: mov rax, qword ptr [rbp - 0x20]
    rax = v31504;

    // 0x180b6e615: mov rax, qword ptr [rbp - 0x48]
    rax = v32498;

    // 0x180b6e62e: mov rdx, rdi
    rdx = v32658;

    // 0x180b6e638: mov rsi, rdx
    rsi = v33401;

    // 0x180b6e63f: mov r9, rdx
    r9 = v33401;

    // 0x180b6e66d: sub r12, r11
    r12 = v33468;

    // 0x180b6e67a: imul r12, rax
    r12 = v33470;

    // 0x180b6e6a3: mov r13, rdi
    r13 = v32658;

    // 0x180b6e6a6: mov r9, rdi
    r9 = v32658;

    // 0x180b6e6b0: mov rsi, r9
    rsi = v33541;

    // 0x180b6e6b7: mov r14, r9
    r14 = v33541;

    // 0x180b6e6f5: mov r14, rdi
    r14 = v32658;

    // 0x180b6e6ff: mov rsi, r14
    rsi = v33638;

    // 0x180b6e706: mov r15, r14
    r15 = v33638;

    // 0x180b6e733: lea rcx, [r10 + rcx]
    rcx = t226;

    // 0x180b6e737: mov rdi, qword ptr [rbp - 0x40]
    rdi = v32838;

    // 0x180b6e757: mov r9, r13
    r9 = v33530;

    // 0x180b6e768: mov rsi, r9
    rsi = v33758;

    // 0x180b6e76f: mov r10, r9
    r10 = v33758;

    // 0x180b6e783: mov rbx, rcx
    rbx = v33800;

    // 0x180b6e790: add r12, r11
    r12 = v33491;

    // 0x180b6e79d: mov r11, qword ptr [rbp - 0xb0]
    r11 = v33230;

    // 0x180b6e7c5: add rdx, r12
    rdx = v33827;

    // 0x180b6e7c8: mov edi, dword ptr [rbp - 4]
    rdi = t227;

    // 0x180b6e7cb: mov esi, edi
    rsi = t227;

    // 0x180b6e7cd: mov eax, dword ptr [rbp - 8]
    rax = t228;

    // 0x180b6e7d0: and esi, eax
    rsi = t229;

    // 0x180b6e7d2: mov ecx, dword ptr [rbp - 0x10]
    rcx = t230;

    // 0x180b6e7d5: and eax, ecx
    rax = t231;

    // 0x180b6e7da: mov eax, ecx
    rax = t230;

    // 0x180b6e7dc: mov r10, qword ptr [rbp - 0x50]
    r10 = v32530;

    // 0x180b6e7e0: and eax, r10d
    rax = t232;

    // 0x180b6e7e3: and esi, eax
    rsi = t233;

    // 0x180b6e7e5: mov r12, rsi
    r12 = v33943;

    // 0x180b6e7f6: mov rcx, qword ptr [rbp - 0x18]
    rcx = v31330;

    // 0x180b6e7fa: xor rcx, rax
    rcx = t234;

    // 0x180b6e7fd: imul rcx, rax
    rcx = t235;

    // 0x180b6e801: mov rsi, rcx
    rsi = v33974;

    // 0x180b6e804: shr rsi, 0x3c
    rsi = t236;

    // 0x180b6e808: mov r9, rcx
    r9 = v33974;

    // 0x180b6e80b: mov r8, rcx
    r8 = v33974;

    // 0x180b6e80e: mov cl, byte ptr [rbp - 0x70]
    rcx = t237;

    // 0x180b6e811: shr r9, cl
    r9 = t238;

    // 0x180b6e814: mov ecx, esi
    rcx = t239;

    // 0x180b6e816: shr r9, cl
    r9 = t240;

    // 0x180b6e819: xor r9, r8
    r9 = t241;

    // 0x180b6e81c: imul r9, rax
    r9 = t242;

    // 0x180b6e820: xor r9, qword ptr [rbp - 0x68]
    r9 = t243;

    // 0x180b6e824: mov rax, r10
    rax = v33932;

    // 0x180b6e827: and edi, eax
    rdi = t244;

    // 0x180b6e83f: imul r8, rdi
    r8 = v34054;

    // 0x180b6e850: mov rsi, r11
    rsi = v33837;

    // 0x180b6e853: add rax, r9
    rax = t245;

    // 0x180b6e85a: sub r9, rdx
    r9 = t246;

    // 0x180b6e85d: sub r9, r8
    r9 = t247;

    // 0x180b6e86a: add r11, r9
    r11 = t248;

    // 0x180b6e86d: mov r9, r13
    r9 = v33530;

    // 0x180b6e881: mov rax, r9
    rax = v34136;

    // 0x180b6e888: mov r15, r9
    r15 = v34136;

    // 0x180b6e88b: mov cl, byte ptr [rbp - 0x60]
    rcx = t249;

    // 0x180b6e8a1: imul r11, r12
    r11 = t250;

    // 0x180b6e8a5: lea rax, [r8 + r11]
    rax = t251;

    // 0x180b6e8a9: add rax, rdx
    rax = t252;

    // 0x180b6e8c2: sub r15, r11
    r15 = t253;

    // 0x180b6e8cf: sub rdx, rax
    rdx = t254;

    // 0x180b6e8d2: mov r12, qword ptr [rbp - 0x30]
    r12 = v32384;

    // 0x180b6e8da: sub r15, rdx
    r15 = v34235;

    // 0x180b6e8e7: add r8, r15
    r8 = t255;

    // 0x180b6e8ea: add rax, rsi
    rax = t256;

    // 0x180b6e8ed: add rax, rdx
    rax = v34277;

    // 0x180b6e8fa: add rcx, rax
    rcx = t257;

    // 0x180b6e905: add rcx, r8
    rcx = v34295;

    // 0x180b6e90c: mov rax, qword ptr [rbp - 0x108]
    rax = v32995;

    // 0x180b6e91a: mov r8, qword ptr [rbp - 0xe8]
    r8 = v33087;

    // 0x180b6e921: mov r10, qword ptr [rbp - 0xd0]
    r10 = v33478;

    // 0x180b6e928: or r8, r10
    r8 = v34335;

    // 0x180b6e92e: mov r14, rbx
    r14 = v33807;

    // 0x180b6e931: or r8, rbx
    r8 = v34346;

    // 0x180b6e942: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v33282;

    // 0x180b6e949: imul rcx, rsi
    rcx = t258;

    // 0x180b6e951: mov rcx, r8
    rcx = v34355;

    // 0x180b6e954: imul r8, rsi
    r8 = v34366;

    // 0x180b6e962: imul rsi, rdx
    rsi = t259;

    // 0x180b6e96a: imul r9, r8
    r9 = t260;

    // 0x180b6e96e: imul r8, rax
    r8 = t261;

    // 0x180b6e972: add r8, rsi
    r8 = t262;

    // 0x180b6e975: mov rbx, r8
    rbx = v34405;

    // 0x180b6e991: add rax, r11
    rax = v34421;

    // 0x180b6e994: imul rax, r10
    rax = v34423;

    // 0x180b6e9c2: mov r10, qword ptr [rbp - 0xe0]
    r10 = v33243;

    // 0x180b6e9c9: imul rdx, r10
    rdx = t263;

    // 0x180b6e9cd: mov rax, qword ptr [rbp - 0x20]
    rax = v33712;

    // 0x180b6e9d1: add rax, r8
    rax = v34405;

    // 0x180b6e9d4: imul rax, rdi
    rax = v34491;

    // 0x180b6e9d8: sub r11, rsi
    r11 = v34446;

    // 0x180b6e9e8: imul rsi, rdi
    rsi = v34513;

    // 0x180b6e9f0: or rdi, qword ptr [rbp - 0x10]
    rdi = t264;

    // 0x180b6e9f4: or rcx, rdi
    rcx = t265;

    // 0x180b6e9f7: imul rcx, r10
    rcx = t266;

    // 0x180b6ea05: mov r15, rcx
    r15 = v34550;

    // 0x180b6ea08: imul r15, r8
    r15 = t267;

    // 0x180b6ea0c: add r15, rdx
    r15 = t268;

    // 0x180b6ea0f: imul rcx, r14
    rcx = t269;

    // 0x180b6ea17: imul rdx, r10
    rdx = t270;

    // 0x180b6ea1b: imul r10, r8
    r10 = t271;

    // 0x180b6ea1f: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v33295;

    // 0x180b6ea26: add rdx, rsi
    rdx = t272;

    // 0x180b6ea29: add rdx, rcx
    rdx = t273;

    // 0x180b6ea2c: add r10, rcx
    r10 = t274;

    // 0x180b6ea33: add r15, rdx
    r15 = v34562;

    // 0x180b6ea36: sub r10, rdx
    r10 = v34602;

    // 0x180b6ea39: mov r14, qword ptr [rbp - 0x88]
    r14 = v32343;

    // 0x180b6ea44: add r10, r15
    r10 = v34614;

    // 0x180b6ea47: mov rcx, r10
    rcx = v34636;

    // 0x180b6ea4a: mov r10, qword ptr [rbp - 0x78]
    r10 = v31282;

    // 0x180b6ea4e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v34307;

    // 0x180b6ea59: mov r8, qword ptr [rbp - 0xf8]
    r8 = v33269;

    // 0x180b6ea60: sub rsi, r8
    rsi = t275;

    // 0x180b6ea63: imul rsi, rdi
    rsi = t276;

    // 0x180b6ea71: mov rdx, qword ptr [rbp - 0x20]
    rdx = v33712;

    // 0x180b6ea79: sub rdx, r8
    rdx = t277;

    // 0x180b6ea7c: lea rdi, [rsi + r8]
    rdi = t278;

    // 0x180b6ea80: sub rdx, rsi
    rdx = t279;

    // 0x180b6ea83: mov r8, qword ptr [rbp - 0x138]
    r8 = v32397;

    // 0x180b6ea8e: add rdx, rdi
    rdx = v34702;

    // 0x180b6ea95: add r9, qword ptr [rbp - 0x50]
    r9 = t280;

    // 0x180b6ea99: add rcx, rbx
    rcx = v34413;

    // 0x180b6eaa6: mov rdi, qword ptr [rbp - 0x100]
    rdi = v33353;

    // 0x180b6eab1: add rdi, rbx
    rdi = v34413;

    // 0x180b6eab4: add rdx, rbx
    rdx = v34413;

    // 0x180b6eac0: add rax, r9
    rax = t281;

    // 0x180b6eac3: mov rsi, qword ptr [rbp - 0x10]
    rsi = v33943;

    // 0x180b6eacb: sub rdi, rcx
    rdi = v34785;

    // 0x180b6eace: sub rdx, rcx
    rdx = v34793;

    // 0x180b6ead1: add rax, rcx
    rax = v34801;

    // 0x180b6ead8: sub rdx, rdi
    rdx = v34823;

    // 0x180b6eadb: add rax, rdi
    rax = v34831;

    // 0x180b6eae2: add rax, rdx
    rax = v34851;

    // 0x180b6eaec: mov rax, qword ptr [rbp - 0x140]
    rax = v32481;

    // 0x180b6eb08: mov rdx, qword ptr [rbp - 0x110]
    rdx = v33308;

    // 0x180b6eb0f: sub rax, rdx
    rax = t282;

    // 0x180b6eb1c: add rcx, rax
    rcx = t283;

    // 0x180b6eb23: add rcx, rdx
    rcx = v34904;

    // 0x180b6eb2d: mov rax, rsi
    rax = v34809;

    // 0x180b6eb30: mov r8, qword ptr [rbp - 0x118]
    r8 = v33323;

    // 0x180b6eb61: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v33530;

    // 0x180b6eb6c: sub rdx, r8
    rdx = v34963;

    // 0x180b6eb6f: add rdi, rdx
    rdi = v34969;

    // 0x180b6eb72: add rax, rdx
    rax = v34971;

    // 0x180b6eb75: add rcx, r8
    rcx = v34949;

    // 0x180b6eb7c: sub rax, rdi
    rax = v34991;

    // 0x180b6eb7f: add rcx, rdi
    rcx = v35007;

    // 0x180b6eb86: add rcx, rax
    rcx = v35027;

    // 0x180b6eb9a: mov rcx, qword ptr [rbp - 0x128]
    rcx = v33336;

    // 0x180b6eba9: add rax, rcx
    rax = v35052;

    // 0x180b6ebbd: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v33230;

    // 0x180b6ebce: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v33256;

    // 0x180b6ec0e: mov r12, qword ptr [rbp - 0x28]
    r12 = v33120;

    // 0x180b6ec29: mov esi, dword ptr [rbp - 8]
    rsi = t231;

    // 0x180b6ec2c: and esi, dword ptr [rbp - 4]
    rsi = t284;

    // 0x180b6ec68: imul ecx, esi
    rcx = t285;

    // 0x180b6ec6b: sub ebx, ecx
    rbx = t286;

    // 0x180b6ec6d: add ecx, r8d
    rcx = t287;

    // 0x180b6ec74: add ecx, ebx
    rcx = t287;

    // 0x180b6ecb8: imul eax, esi
    rax = t288;

    // 0x180b6ecbb: sub r13d, eax
    r13 = t289;

    // 0x180b6ecc2: add eax, ecx
    rax = t290;

    // 0x180b6ecc4: add eax, r13d
    rax = t290;

    // 0x180b6ecce: mov rcx, qword ptr [rbp - 0x70]
    rcx = v34080;

    // 0x180b6ecd2: lea eax, [rcx - 0xb5f4047]
    rax = t291;

    // 0x180b6ecd8: imul eax, esi
    rax = t292;

    // 0x180b6ecdb: add eax, 0xb5f4047
    rax = t293;

    // 0x180b6ece7: shr rcx, 0x20
    rcx = t294;

    // 0x180b6eceb: add ecx, 0x623de63d
    rcx = t295;

    // 0x180b6ecf1: imul ecx, esi
    rcx = t296;

    // 0x180b6ecf4: add ecx, 0x9dc219c3
    rcx = t297;

    // 0x180b6ed0c: mov rax, qword ptr [rbp - 0xc8]
    rax = v33847;

    // 0x180b6ed28: mov rdi, qword ptr [rbp - 0x58]
    rdi = v34521;

    // 0x180b6ed3c: imul rcx, qword ptr [rbp - 0x10]
    rcx = t298;

    // 0x180b6ed41: sub r11, rcx
    r11 = t299;

    // 0x180b6ed4e: add rdx, r11
    rdx = t300;

    // 0x180b6ed56: sub r11, rdx
    r11 = v35596;

    // 0x180b6ed63: add rsi, r11
    rsi = t301;

    // 0x180b6ed6e: add rax, qword ptr [rbp - 0xb8]
    rax = v33256;

    // 0x180b6ed79: add rax, qword ptr [rbp - 0x60]
    rax = v35648;

    // 0x180b6ed80: add rax, rcx
    rax = t302;

    // 0x180b6ed83: add rax, rdx
    rax = v35672;

    // 0x180b6ed86: add rax, rsi
    rax = v35680;

    // 0x180b6ed93: add rcx, rax
    rcx = t303;

    // 0x180b6ed96: add rcx, qword ptr [rbp - 0x18]
    rcx = t304;

    // 0x180b6ed9a: mov r12, r10
    r12 = v34646;

    // 0x180b6eda4: pop rbp
    rbp = v31292;

    // 0x18039d04e: mov rsp, r12
    rsp = v35714;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v34644;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v34718;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v34863;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v34882;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v34928;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v30635;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v30754;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v35031;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v35062;

    // 0x180185c29: mov r15, rdx
    r15 = v35758;

    // 0x180185c2c: mov r8, rcx
    r8 = v35756;

    // 0x180185c2f: movabs r10, 0xf384325fc887ed70
    r10 = 0xf384325fc887ed70;

    // 0x180185c75: mov rax, r15
    rax = v35924;

    // 0x180185c78: imul rax, rdx
    rax = t305;

    // 0x180185c7c: mov rbp, rax
    rbp = v35944;

    // 0x180185c7f: shr rbp, 0x20
    rbp = t306;

    // 0x180185c83: mov rcx, rax
    rcx = v35944;

    // 0x180185c86: shr rcx, 0x3c
    rcx = t307;

    // 0x180185c8a: shr rbp, cl
    rbp = t308;

    // 0x180185ca1: xor rbp, rax
    rbp = t309;

    // 0x180185cae: imul rbp, rdx
    rbp = t310;

    // 0x180185cb2: xor rbp, r15
    rbp = t311;

    // 0x180185e2a: imul rax, rbp
    rax = t312;

    // 0x180185e2e: xor r14, r15
    r14 = t313;

    // 0x180185e31: xor r14, rax
    r14 = t314;

    // 0x180185e34: imul rsi, rbp
    rsi = t315;

    // 0x180185e38: xor rbx, r15
    rbx = t316;

    // 0x180185e3b: xor rbx, rsi
    rbx = t317;

    // 0x180185e3e: imul rdi, rbp
    rdi = t318;

    // 0x180185e42: xor rdi, r10
    rdi = t319;

    // 0x180185e45: imul r12, rbp
    r12 = t320;

    // 0x180185e50: neg r12
    r12 = t321;

    // 0x180185e53: mov r15, qword ptr [rax + r12]
    r15 = 0x0;

    // 0x180185e61: imul rax, rbp
    rax = t322;

    // 0x180185e6c: neg rax
    rax = t323;

    // 0x180185e6f: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185e7d: imul rax, rbp
    rax = t324;

    // 0x180185e88: neg rax
    rax = t325;

    // 0x180185e8b: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x180185e8f: imul r13, rbp
    r13 = t326;

    // 0x180185e9a: neg r13
    r13 = t327;

    // 0x180185e9d: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x180185ea1: imul r9, rbp
    r9 = t328;

    // 0x180185eac: sub rax, r9
    rax = t329;

    // 0x180185eaf: mov r8, r14
    r8 = v36027;

    // 0x180185eb2: call rax
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t330;
    *(uint8_t*)0x7fff001fee4e = t331;
    *(uint8_t*)0x7fff001fee4d = t332;
    *(uint8_t*)0x7fff001fee4c = t333;
    *(uint8_t*)0x7fff001fee4b = t334;
    *(uint8_t*)0x7fff001fee4a = t335;
    *(uint8_t*)0x7fff001fee49 = t336;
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
    *(uint8_t*)0x7fff001fee7f = t337;
    *(uint8_t*)0x7fff001fee7e = t338;
    *(uint8_t*)0x7fff001fee7d = t339;
    *(uint8_t*)0x7fff001fee7c = t340;
    *(uint8_t*)0x7fff001fee7b = t341;
    *(uint8_t*)0x7fff001fee7a = t342;
    *(uint8_t*)0x7fff001fee79 = t343;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t344;
    *(uint8_t*)0x7fff001fee26 = t345;
    *(uint8_t*)0x7fff001fee25 = t346;
    *(uint8_t*)0x7fff001fee24 = t347;
    *(uint8_t*)0x7fff001fee23 = t348;
    *(uint8_t*)0x7fff001fee22 = t349;
    *(uint8_t*)0x7fff001fee21 = t350;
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
    *(uint8_t*)0x7fff001feebf = t351;
    *(uint8_t*)0x7fff001feebe = t352;
    *(uint8_t*)0x7fff001feebd = t353;
    *(uint8_t*)0x7fff001feebc = t354;
    *(uint8_t*)0x7fff001feebb = t355;
    *(uint8_t*)0x7fff001feeba = t356;
    *(uint8_t*)0x7fff001feeb9 = t357;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t358;
    *(uint8_t*)0x7fff001feec6 = t359;
    *(uint8_t*)0x7fff001feec5 = t360;
    *(uint8_t*)0x7fff001feec4 = t361;
    *(uint8_t*)0x7fff001feec3 = t362;
    *(uint8_t*)0x7fff001feec2 = t363;
    *(uint8_t*)0x7fff001feec1 = t364;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t365;
    *(uint8_t*)0x7fff001feee6 = t366;
    *(uint8_t*)0x7fff001feee5 = t367;
    *(uint8_t*)0x7fff001feee4 = t368;
    *(uint8_t*)0x7fff001feee3 = t369;
    *(uint8_t*)0x7fff001feee2 = t370;
    *(uint8_t*)0x7fff001feee1 = t371;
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
    *(uint8_t*)0x7fff001feeff = t372;
    *(uint8_t*)0x7fff001feefe = t373;
    *(uint8_t*)0x7fff001feefd = t374;
    *(uint8_t*)0x7fff001feefc = t375;
    *(uint8_t*)0x7fff001feefb = t376;
    *(uint8_t*)0x7fff001feefa = t377;
    *(uint8_t*)0x7fff001feef9 = t378;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t379;
    *(uint8_t*)0x7fff001fef0e = t380;
    *(uint8_t*)0x7fff001fef0d = t381;
    *(uint8_t*)0x7fff001fef0c = t382;
    *(uint8_t*)0x7fff001fef0b = t383;
    *(uint8_t*)0x7fff001fef0a = t384;
    *(uint8_t*)0x7fff001fef09 = t385;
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
    *(uint8_t*)0x7fff001fef37 = t386;
    *(uint8_t*)0x7fff001fef36 = t387;
    *(uint8_t*)0x7fff001fef35 = t388;
    *(uint8_t*)0x7fff001fef34 = t389;
    *(uint8_t*)0x7fff001fef33 = t390;
    *(uint8_t*)0x7fff001fef32 = t391;
    *(uint8_t*)0x7fff001fef31 = t392;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t393;
    *(uint8_t*)0x7fff001fef66 = t394;
    *(uint8_t*)0x7fff001fef65 = t395;
    *(uint8_t*)0x7fff001fef64 = t396;
    *(uint8_t*)0x7fff001fef63 = t397;
    *(uint8_t*)0x7fff001fef62 = t398;
    *(uint8_t*)0x7fff001fef61 = t399;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t400;
    *(uint8_t*)0x7fff001fef7e = t401;
    *(uint8_t*)0x7fff001fef7d = t402;
    *(uint8_t*)0x7fff001fef7c = t403;
    *(uint8_t*)0x7fff001fef7b = t404;
    *(uint8_t*)0x7fff001fef7a = t405;
    *(uint8_t*)0x7fff001fef79 = t406;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t407;
    *(uint8_t*)0x7fff001fefbe = t408;
    *(uint8_t*)0x7fff001fefbd = t409;
    *(uint8_t*)0x7fff001fefbc = t410;
    *(uint8_t*)0x7fff001fefbb = t411;
    *(uint8_t*)0x7fff001fefba = t412;
    *(uint8_t*)0x7fff001fefb9 = t413;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803929da: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1809c2b69: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1809c2b7a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18177b94e: push rbp
    *(uint8_t*)0x7fff001fee37 = t407;
    *(uint8_t*)0x7fff001fee36 = t408;
    *(uint8_t*)0x7fff001fee35 = t409;
    *(uint8_t*)0x7fff001fee34 = t410;
    *(uint8_t*)0x7fff001fee33 = t411;
    *(uint8_t*)0x7fff001fee32 = t412;
    *(uint8_t*)0x7fff001fee31 = t413;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18177b997: mov qword ptr [rbp - 0x298], r11
    *(uint8_t*)0x7fff001feb9f = t414;
    *(uint8_t*)0x7fff001feb9e = t415;
    *(uint8_t*)0x7fff001feb9d = t416;
    *(uint8_t*)0x7fff001feb9c = t417;
    *(uint8_t*)0x7fff001feb9b = t418;
    *(uint8_t*)0x7fff001feb9a = t419;
    *(uint8_t*)0x7fff001feb99 = t420;
    *(uint64_t*)0x7fff001feb98 = v2792;

    // 0x18177b9a1: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t421;
    *(uint8_t*)0x7fff001fed36 = t422;
    *(uint8_t*)0x7fff001fed35 = t423;
    *(uint8_t*)0x7fff001fed34 = t424;
    *(uint8_t*)0x7fff001fed33 = t425;
    *(uint8_t*)0x7fff001fed32 = t426;
    *(uint8_t*)0x7fff001fed31 = t427;
    *(uint64_t*)0x7fff001fed30 = v2815;

    // 0x18177b9b4: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4e96815b04963f29;

    // 0x18177b9bb: mov qword ptr [rbp - 0x188], rdi
    *(uint64_t*)0x7fff001feca8 = v2860;

    // 0x18177b9ce: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4e96815b04963f2a;

    // 0x18177b9d8: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v2890;

    // 0x18177b9eb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6cd0db14c7dfc9a2;

    // 0x18177b9f2: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v2922;

    // 0x18177ba05: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6cd0db14c7dfc9a1;

    // 0x18177ba0f: mov qword ptr [rbp - 0x2b0], rdi
    *(uint64_t*)0x7fff001feb80 = v2952;

    // 0x18177ba60: mov qword ptr [rbp - 0x150], r10
    *(uint64_t*)0x7fff001fece0 = v3039;

    // 0x18177baec: mov qword ptr [rbp - 0x138], r9
    *(uint64_t*)0x7fff001fecf8 = v3061;

    // 0x18177bb4d: mov qword ptr [rbp - 0x1b0], r14
    *(uint64_t*)0x7fff001fec80 = v3141;

    // 0x18177bb6c: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb3d1cf5ab4416d4f;

    // 0x18177bb72: mov qword ptr [rbp - 0x280], rcx
    *(uint64_t*)0x7fff001febb0 = v3381;

    // 0x18177bb8f: mov qword ptr [rbp - 0x278], rcx
    *(uint64_t*)0x7fff001febb8 = v3412;

    // 0x18177bba9: mov qword ptr [rbp - 0x270], rdi
    *(uint64_t*)0x7fff001febc0 = v3441;

    // 0x18177bbbc: mov qword ptr [rbp - 0x290], r8
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v3470;

    // 0x18177bbd4: mov qword ptr [rbp - 0x340], r12
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x7f;
    *(uint8_t*)0x7fff001feaf4 = 0xff;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x1f;
    *(uint8_t*)0x7fff001feaf1 = 0xee;
    *(uint64_t*)0x7fff001feaf0 = v2673;

    // 0x18177bbe0: mov qword ptr [rbp - 0x348], rax
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x1;
    *(uint8_t*)0x7fff001feaeb = 0x7f;
    *(uint8_t*)0x7fff001feaea = 0xff;
    *(uint8_t*)0x7fff001feae9 = 0xb6;
    *(uint64_t*)0x7fff001feae8 = v3507;

    // 0x18177bbeb: mov qword ptr [rbp - 0x308], rax
    *(uint8_t*)0x7fff001feb2f = 0xd;
    *(uint8_t*)0x7fff001feb2e = 0x21;
    *(uint8_t*)0x7fff001feb2d = 0xa0;
    *(uint8_t*)0x7fff001feb2c = 0x3;
    *(uint8_t*)0x7fff001feb2b = 0xa7;
    *(uint8_t*)0x7fff001feb2a = 0x6e;
    *(uint8_t*)0x7fff001feb29 = 0x5a;
    *(uint64_t*)0x7fff001feb28 = v3526;

    // 0x18177bbf7: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = t428;
    *(uint8_t*)0x7fff001febde = t429;
    *(uint8_t*)0x7fff001febdd = t430;
    *(uint8_t*)0x7fff001febdc = t431;
    *(uint8_t*)0x7fff001febdb = t432;
    *(uint8_t*)0x7fff001febda = t433;
    *(uint8_t*)0x7fff001febd9 = t434;
    *(uint64_t*)0x7fff001febd8 = v3539;

    // 0x18177bc03: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v3552;

    // 0x18177bc0f: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3565;

    // 0x18177bc1b: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3578;

    // 0x18177bc2e: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = t435;
    *(uint8_t*)0x7fff001febd6 = t436;
    *(uint8_t*)0x7fff001febd5 = t437;
    *(uint8_t*)0x7fff001febd4 = t438;
    *(uint8_t*)0x7fff001febd3 = t439;
    *(uint8_t*)0x7fff001febd2 = t440;
    *(uint8_t*)0x7fff001febd1 = t441;
    *(uint64_t*)0x7fff001febd0 = v3593;

    // 0x18177bc3c: mov qword ptr [rbp - 0x268], rax
    *(uint64_t*)0x7fff001febc8 = v3606;

    // 0x18177bc4a: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t442;
    *(uint8_t*)0x7fff001fecbe = t443;
    *(uint8_t*)0x7fff001fecbd = t444;
    *(uint8_t*)0x7fff001fecbc = t445;
    *(uint8_t*)0x7fff001fecbb = t446;
    *(uint8_t*)0x7fff001fecba = t447;
    *(uint8_t*)0x7fff001fecb9 = t448;
    *(uint64_t*)0x7fff001fecb8 = v3619;

    // 0x18177bc58: mov qword ptr [rbp - 0x2a0], rax
    *(uint64_t*)0x7fff001feb90 = v3632;

    // 0x18177bc66: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t449;
    *(uint8_t*)0x7fff001fecb6 = t450;
    *(uint8_t*)0x7fff001fecb5 = t451;
    *(uint8_t*)0x7fff001fecb4 = t452;
    *(uint8_t*)0x7fff001fecb3 = t453;
    *(uint8_t*)0x7fff001fecb2 = t454;
    *(uint8_t*)0x7fff001fecb1 = t455;
    *(uint64_t*)0x7fff001fecb0 = v3645;

    // 0x18177bc7b: mov qword ptr [rbp - 0x2f0], rax
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v3660;

    // 0x18177bc89: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v3673;

    // 0x18177bcb6: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x18177bcc8: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = t456;
    *(uint8_t*)0x7fff001fec7e = t457;
    *(uint8_t*)0x7fff001fec7d = t458;
    *(uint8_t*)0x7fff001fec7c = t459;
    *(uint8_t*)0x7fff001fec7b = t460;
    *(uint8_t*)0x7fff001fec7a = t461;
    *(uint8_t*)0x7fff001fec79 = t462;
    *(uint64_t*)0x7fff001fec78 = v3658;

    // 0x18177bcf5: mov qword ptr [rbp - 0x238], rcx
    *(uint64_t*)0x7fff001febf8 = v3773;

    // 0x18177bd23: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3821;

    // 0x18177bd32: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = t463;
    *(uint8_t*)0x7fff001fec8e = t464;
    *(uint8_t*)0x7fff001fec8d = t465;
    *(uint8_t*)0x7fff001fec8c = t466;
    *(uint8_t*)0x7fff001fec8b = t467;
    *(uint8_t*)0x7fff001fec8a = t468;
    *(uint8_t*)0x7fff001fec89 = t469;
    *(uint64_t*)0x7fff001fec88 = v3836;

    // 0x18177bd40: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = t470;
    *(uint8_t*)0x7fff001fec96 = t471;
    *(uint8_t*)0x7fff001fec95 = t472;
    *(uint8_t*)0x7fff001fec94 = t473;
    *(uint8_t*)0x7fff001fec93 = t474;
    *(uint8_t*)0x7fff001fec92 = t475;
    *(uint8_t*)0x7fff001fec91 = t476;
    *(uint64_t*)0x7fff001fec90 = v3853;

    // 0x18177bd5b: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3888;

    // 0x18177bd62: mov qword ptr [rbp - 0x190], rax
    *(uint64_t*)0x7fff001feca0 = v3905;

    // 0x18177bd80: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177bd8b: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177bdce: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177bdd7: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177bde2: cmp r11b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177bdec: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177be45: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4303;

    // 0x18177be4e: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v3794;

    // 0x18177be65: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v3591;

    // 0x18177be6f: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177be74: mov qword ptr [rbp - 0x288], rdi
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v4255;

    // 0x18177be80: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177be8f: cmp dx, cx
    *(bytes<0>*)<sym> = 0x101;

    // 0x18177be95: mov dword ptr [rbp - 0x12c], edi
    *(uint32_t*)0x7fff001fed04 = 0x0;

    // 0x18177bee9: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v3085;

    // 0x18177bfe3: mov dword ptr [rbp - 0x2e8], r15d
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint8_t*)0x7fff001feb48 = 0x0;
    *(uint32_t*)0x7fff001feb48 = 0x0;

    // 0x18177c009: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4947;

    // 0x18177c00d: mov qword ptr [rbp - 0x108], r14
    *(uint64_t*)0x7fff001fed28 = v4223;

    // 0x18177c02b: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v5012;

    // 0x18177c073: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v5130;

    // 0x18177c096: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v5190;

    // 0x18177c0bc: cmp al, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177c0c3: cmp r10b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177c0e5: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v5298;

    // 0x18177c111: cmp r14b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177c11b: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177c129: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177c13b: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177c179: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v5542;

    // 0x18177c18e: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v5571;

    // 0x18177c1bc: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177c1c1: mov qword ptr [rbp - 0x330], r13
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v5484;

    // 0x18177c1ce: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177c1e0: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177c1e6: mov dword ptr [rbp - 0x2e4], r8d
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint32_t*)0x7fff001feb4c = 0x0;

    // 0x18177c1fa: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v5740;

    // 0x18177c208: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v5760;

    // 0x18177c39e: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177c4ed: mov dword ptr [rbp - 0xd0], esi
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x18177c58d: mov qword ptr [rbp - 0x248], rsi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint64_t*)0x7fff001febe8 = v6978;

    // 0x18177c5af: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v7025;

    // 0x18177c5cb: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177c5d5: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177c5f3: mov qword ptr [rbp - 0x300], r14
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v7134;

    // 0x18177c614: mov qword ptr [rbp - 0x250], r13
    *(uint64_t*)0x7fff001febe0 = v7181;

    // 0x18177c62b: cmp r8b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177c635: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177c643: cmp r14b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177c650: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177c67a: mov qword ptr [rbp - 0x338], rdx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v7350;

    // 0x18177c684: mov qword ptr [rbp - 0x2b8], rdx
    *(uint64_t*)0x7fff001feb78 = v7369;

    // 0x18177c6b5: mov qword ptr [rbp - 0x240], rdx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v7434;

    // 0x18177c6d1: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177c6d8: mov qword ptr [rbp - 0x328], r10
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v7314;

    // 0x18177c6e4: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177c6f7: cmp ax, cx
    *(bytes<0>*)<sym> = 0x101;

    // 0x18177c6fd: mov dword ptr [rbp - 0x2dc], ecx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint32_t*)0x7fff001feb54 = 0x0;

    // 0x18177c707: mov dword ptr [rbp - 0x2e0], ecx
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint8_t*)0x7fff001feb50 = 0x0;
    *(uint32_t*)0x7fff001feb50 = 0x0;

    // 0x18177c844: mov qword ptr [rbp - 0x2a8], rbx
    *(uint64_t*)0x7fff001feb88 = v7616;

    // 0x18177c860: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v7406;

    // 0x18177c884: mov qword ptr [rbp - 0x140], rdx
    *(uint64_t*)0x7fff001fecf0 = v8068;

    // 0x18177c8a0: mov dword ptr [rbp - 0x198], esi
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x18177c8b6: mov dword ptr [rbp - 0x118], ecx
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x18177c8d5: mov qword ptr [rbp - 0x228], rcx
    *(uint64_t*)0x7fff001fec08 = v8183;

    // 0x18177c8f7: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v8234;

    // 0x18177c91b: cmp r9b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177c922: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177c93f: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v8338;

    // 0x18177c95c: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v8383;

    // 0x18177c96d: cmp sil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177c977: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177c983: cmp r11b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177c98e: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177c9bb: mov qword ptr [rbp - 0x1c8], r14
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v8554;

    // 0x18177c9d3: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v8591;

    // 0x18177c9f5: mov qword ptr [rbp - 0x170], r15
    *(uint64_t*)0x7fff001fecc0 = v8633;

    // 0x18177ca1f: cmp si, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177ca24: mov qword ptr [rbp - 0x320], r8
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v8538;

    // 0x18177ca30: cmp si, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177ca41: cmp ax, dx
    *(bytes<0>*)<sym> = 0x101;

    // 0x18177ca44: mov dword ptr [rbp - 0x2d4], edx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint32_t*)0x7fff001feb5c = 0x0;

    // 0x18177ca50: mov dword ptr [rbp - 0x2d8], eax
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint8_t*)0x7fff001feb58 = 0x0;
    *(uint32_t*)0x7fff001feb58 = 0x0;

    // 0x18177cbe6: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v9046;

    // 0x18177cc25: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177cd08: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v9643;

    // 0x18177cdd4: mov qword ptr [rbp - 0x218], rcx
    *(uint64_t*)0x7fff001fec18 = v9889;

    // 0x18177ce1f: mov dword ptr [rbp - 0x230], ecx
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x18177ce4d: mov dword ptr [rbp - 0x90], edx
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x18177ce82: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177ce96: mov qword ptr [rbp - 0x318], rdx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v10192;

    // 0x18177cead: cmp cx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177ceb0: mov dword ptr [rbp - 0x2cc], edi
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint32_t*)0x7fff001feb64 = 0x0;

    // 0x18177ceba: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177cec1: mov dword ptr [rbp - 0x2d0], eax
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint8_t*)0x7fff001feb60 = 0x0;
    *(uint32_t*)0x7fff001feb60 = 0x0;

    // 0x18177d025: mov dword ptr [rbp - 0x194], edi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint32_t*)0x7fff001fec9c = 0x0;

    // 0x18177d05f: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v10765;

    // 0x18177d089: mov dword ptr [rbp - 0xf0], esi
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x18177d0c7: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177d0ce: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177d106: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177d10f: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177d11d: cmp r10b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177d127: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177d14e: mov qword ptr [rbp - 0xd8], r15
    *(uint64_t*)0x7fff001fed58 = v11134;

    // 0x18177d196: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177d19c: mov qword ptr [rbp - 0x310], rsi
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v11173;

    // 0x18177d1a7: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177d1aa: mov dword ptr [rbp - 0x2c4], ecx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint32_t*)0x7fff001feb6c = 0x0;

    // 0x18177d1bd: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177d1c3: mov dword ptr [rbp - 0x2c8], eax
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint8_t*)0x7fff001feb68 = 0x0;
    *(uint32_t*)0x7fff001feb68 = 0x0;

    // 0x18177d287: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v11530;

    // 0x18177d328: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v11548;

    // 0x18177d382: cmp byte ptr [rbp - 0x140], dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177d390: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177d3a6: mov qword ptr [rbp - 0x110], r10
    *(uint64_t*)0x7fff001fed20 = v11875;

    // 0x18177d3d0: cmp sil, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177d3da: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177d3e6: cmp r15b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177d3f1: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177d42d: mov qword ptr [rbp - 0x140], rbx
    *(uint64_t*)0x7fff001fecf0 = v12077;

    // 0x18177d483: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177d57d: mov dword ptr [rbp - 0xbc], eax
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x18177d6c2: mov qword ptr [rbp - 0x118], r8
    *(uint64_t*)0x7fff001fed18 = v13000;

    // 0x18177d769: mov qword ptr [rbp - 0x1f8], r8
    *(uint64_t*)0x7fff001fec38 = v13247;

    // 0x18177d77a: mov dword ptr [rbp - 0x208], r9d
    *(uint32_t*)0x7fff001fec28 = 0x0;

    // 0x18177d788: mov dword ptr [rbp - 0x160], ebx
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x18177d791: mov dword ptr [rbp - 0x200], r8d
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x18177d79c: mov qword ptr [rbp - 0x210], rdi
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v13314;

    // 0x18177d7cb: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177d7d4: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177d80e: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177d817: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177d825: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177d834: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177d85a: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v13624;

    // 0x18177d88f: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177d89c: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v13727;

    // 0x18177d8b0: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177d8b7: cmp cx, dx
    *(bytes<0>*)<sym> = 0x101;

    // 0x18177d8bc: mov dword ptr [rbp - 0x240], edx
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x18177d8c6: mov dword ptr [rbp - 0x248], eax
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint32_t*)0x7fff001febe8 = 0x0;

    // 0x18177da07: mov qword ptr [rbp - 0x230], r9
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v14031;

    // 0x18177da38: mov dword ptr [rbp - 0x1c0], ecx
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x18177da6f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v14315;

    // 0x18177da84: mov dword ptr [rbp - 0x1e0], ecx
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x18177dac9: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177dacf: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177db0a: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177db12: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177db1c: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177db28: test r15b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177db40: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v14665;

    // 0x18177db53: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v14700;

    // 0x18177db98: cmp ax, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177db9e: mov qword ptr [rbp - 0x228], r8
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v14737;

    // 0x18177dbaf: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177dbb2: mov dword ptr [rbp - 0x220], ecx
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x18177dbc6: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177dbcc: mov dword ptr [rbp - 0x128], eax
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x18177dd71: mov dword ptr [rbp - 0x170], esi
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x18177dd85: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177ddbd: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v15096;

    // 0x18177de3f: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v15650;

    // 0x18177e052: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177e05e: cmp ecx, dword ptr [rbp - 0x160]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177e10f: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v16598;

    // 0x18177e149: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v16536;

    // 0x18177e15f: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v16702;

    // 0x18177e1a7: mov dword ptr [rax + rcx], ebx
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint8_t*)0x7fff001fead0 = 0x0;
    *(uint32_t*)0x7fff001fead0 = 0x0;

    // 0x18177e1c0: cmp r11, rax
    *(bytes<0>*)<sym> = 0x9a52f4a30c2f006;

    // 0x18177e1c6: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v16821;

    // 0x18177e214: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v16851;

    // 0x18177e228: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v16938;

    // 0x18177e231: lea ecx, [r14 + rax]
    *(bytes<0>*)<sym> = t477;

    // 0x18177e23a: and ecx, edx
    *(bytes<0>*)<sym> = t478;

    // 0x18177e243: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = t479;
    *(uint8_t*)0x7fff001fec4e = t480;
    *(uint8_t*)0x7fff001fec4d = t481;
    *(uint8_t*)0x7fff001fec4c = t482;
    *(uint8_t*)0x7fff001fec4b = t483;
    *(uint8_t*)0x7fff001fec4a = t484;
    *(uint8_t*)0x7fff001fec49 = t485;
    *(uint64_t*)0x7fff001fec48 = v16968;

    // 0x18177e24d: cmp ecx, eax
    *(bytes<0>*)<sym> = t486;

    // 0x18177e253: lea r10d, [r9 + rdx]
    *(bytes<0>*)<sym> = t487;

    // 0x18177e268: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = t488;
    *(uint8_t*)0x7fff001fec56 = t489;
    *(uint8_t*)0x7fff001fec55 = t490;
    *(uint8_t*)0x7fff001fec54 = t491;
    *(uint8_t*)0x7fff001fec53 = t492;
    *(uint8_t*)0x7fff001fec52 = t493;
    *(uint8_t*)0x7fff001fec51 = t494;
    *(uint64_t*)0x7fff001fec50 = v17024;

    // 0x18177e26f: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t495;

    // 0x18177e27f: movzx ecx, r9b
    *(bytes<0>*)<sym> = t496;
    *(bytes<0>*)<sym> = t497;

    // 0x18177e32a: mov qword ptr [rbp - 0x238], r9
    *(uint8_t*)0x7fff001febff = 0x1b;
    *(uint8_t*)0x7fff001febfe = 0x9f;
    *(uint8_t*)0x7fff001febfd = 0xfd;
    *(uint8_t*)0x7fff001febfc = 0xf6;
    *(uint8_t*)0x7fff001febfb = 0x35;
    *(uint8_t*)0x7fff001febfa = 0x39;
    *(uint8_t*)0x7fff001febf9 = 0xbf;
    *(uint64_t*)0x7fff001febf8 = v17229;

    // 0x18177e3bf: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v17394;

    // 0x18177e3d9: cmp r9, rax
    *(bytes<0>*)<sym> = 0x880dffa4a1334ba0;

    // 0x18177e429: cmp r11, rax
    *(bytes<0>*)<sym> = 0x53eda77c523f2283;

    // 0x18177e42f: mov dword ptr [rbp - 0xc], edx
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x18177e43c: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v17450;

    // 0x18177e475: cmp r11, rax
    *(bytes<0>*)<sym> = 0x58b4a2a1519a7c64;

    // 0x18177e4b1: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v17695;

    // 0x18177e4c2: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = 0x89;
    *(uint8_t*)0x7fff001fecc6 = 0xef;
    *(uint8_t*)0x7fff001fecc5 = 0x3b;
    *(uint8_t*)0x7fff001fecc4 = 0x6d;
    *(uint8_t*)0x7fff001fecc3 = 0xd4;
    *(uint8_t*)0x7fff001fecc2 = 0x9d;
    *(uint8_t*)0x7fff001fecc1 = 0xcf;
    *(uint64_t*)0x7fff001fecc0 = v17726;

    // 0x18177e517: mov qword ptr [rbp - 0x218], rbx
    *(uint8_t*)0x7fff001fec1f = 0xf2;
    *(uint8_t*)0x7fff001fec1e = 0xec;
    *(uint8_t*)0x7fff001fec1d = 0x28;
    *(uint8_t*)0x7fff001fec1c = 0xbf;
    *(uint8_t*)0x7fff001fec1b = 0x53;
    *(uint8_t*)0x7fff001fec1a = 0x3f;
    *(uint8_t*)0x7fff001fec19 = 0xee;
    *(uint64_t*)0x7fff001fec18 = v17827;

    // 0x18177e5b4: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v18010;

    // 0x18177e5bf: mov qword ptr [rbp - 0x138], r11
    *(uint64_t*)0x7fff001fecf8 = v18028;

    // 0x18177e5d7: mov qword ptr [rbp - 0x150], rsi
    *(uint64_t*)0x7fff001fece0 = v18054;

    // 0x18177e5ee: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v18077;

    // 0x18177e5f9: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v18090;

    // 0x18177e60c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177e615: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v18129;

    // 0x18177e658: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177e6ab: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177e6b1: mov dword ptr [rbp - 0xec], ecx
    *(uint32_t*)0x7fff001fed44 = 0x1;

    // 0x18177e744: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0xb0;
    *(uint8_t*)0x7fff001fecce = 0xcc;
    *(uint8_t*)0x7fff001feccd = 0xb2;
    *(uint8_t*)0x7fff001feccc = 0x48;
    *(uint8_t*)0x7fff001feccb = 0x31;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0x75;
    *(uint64_t*)0x7fff001fecc8 = v18467;

    // 0x18177e785: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v18543;

    // 0x18177e79b: cmp r10, rax
    *(bytes<0>*)<sym> = 0x73a23a87a324d82a;

    // 0x18177e7a4: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v18591;

    // 0x18177e7e5: cmp r8, rax
    *(bytes<0>*)<sym> = 0x9dc9ae9624fe2786;

    // 0x18177e83b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x77d5bfc62aa9c52e;

    // 0x18177e844: mov dword ptr [rbp - 0x124], edx
    *(uint32_t*)0x7fff001fed0c = 0x0;

    // 0x18177e87e: mov qword ptr [rbp - 0x208], r10
    *(uint8_t*)0x7fff001fec2f = 0xef;
    *(uint8_t*)0x7fff001fec2e = 0x8;
    *(uint8_t*)0x7fff001fec2d = 0xb5;
    *(uint8_t*)0x7fff001fec2c = 0x62;
    *(uint8_t*)0x7fff001fec2b = 0xae;
    *(uint8_t*)0x7fff001fec2a = 0x72;
    *(uint8_t*)0x7fff001fec29 = 0x93;
    *(uint64_t*)0x7fff001fec28 = v18843;

    // 0x18177e8c0: mov qword ptr [rbp - 0x138], r9
    *(uint64_t*)0x7fff001fecf8 = v18933;

    // 0x18177e8d7: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xec;
    *(uint8_t*)0x7fff001fece6 = 0x35;
    *(uint8_t*)0x7fff001fece5 = 0x97;
    *(uint8_t*)0x7fff001fece4 = 0xc5;
    *(uint8_t*)0x7fff001fece3 = 0x99;
    *(uint8_t*)0x7fff001fece2 = 0x46;
    *(uint8_t*)0x7fff001fece1 = 0x9f;
    *(uint64_t*)0x7fff001fece0 = v18965;

    // 0x18177e979: mov qword ptr [rbp - 0x258], rdi
    *(uint8_t*)0x7fff001febdf = t498;
    *(uint8_t*)0x7fff001febde = t499;
    *(uint8_t*)0x7fff001febdd = t500;
    *(uint8_t*)0x7fff001febdc = t501;
    *(uint8_t*)0x7fff001febdb = t502;
    *(uint8_t*)0x7fff001febda = t503;
    *(uint8_t*)0x7fff001febd9 = t504;
    *(uint64_t*)0x7fff001febd8 = v19122;

    // 0x18177e9da: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177e9e0: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x12c3f693;

    // 0x18177ea11: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177ea1c: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177ea30: cmp edx, esi
    *(bytes<0>*)<sym> = 0x2f665de9;

    // 0x18177eae1: mov qword ptr [rbp - 0x298], rdi
    *(uint8_t*)0x7fff001feb9f = t505;
    *(uint8_t*)0x7fff001feb9e = t506;
    *(uint8_t*)0x7fff001feb9d = t507;
    *(uint8_t*)0x7fff001feb9c = t508;
    *(uint8_t*)0x7fff001feb9b = t509;
    *(uint8_t*)0x7fff001feb9a = t510;
    *(uint8_t*)0x7fff001feb99 = t511;
    *(uint64_t*)0x7fff001feb98 = v19633;

    // 0x18177eaf4: add ecx, edx
    *(bytes<0>*)<sym> = t512;

    // 0x18177eaf6: and ecx, r14d
    *(bytes<0>*)<sym> = t513;

    // 0x18177eafb: cmp ecx, edx
    *(bytes<0>*)<sym> = t514;

    // 0x18177eb08: add edi, esi
    *(bytes<0>*)<sym> = t515;

    // 0x18177eb14: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t516;

    // 0x18177eb2a: movzx edx, sil
    *(bytes<0>*)<sym> = t517;
    *(bytes<0>*)<sym> = t518;

    // 0x18177ec05: mov qword ptr [rbp - 0x260], r13
    *(uint8_t*)0x7fff001febd7 = t519;
    *(uint8_t*)0x7fff001febd6 = t520;
    *(uint8_t*)0x7fff001febd5 = t521;
    *(uint8_t*)0x7fff001febd4 = t522;
    *(uint8_t*)0x7fff001febd3 = t523;
    *(uint8_t*)0x7fff001febd2 = t524;
    *(uint8_t*)0x7fff001febd1 = t525;
    *(uint64_t*)0x7fff001febd0 = v20011;

    // 0x18177ec56: mov qword ptr [rbp - 0x280], rdx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x7f;
    *(uint8_t*)0x7fff001febb4 = 0xff;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x1f;
    *(uint8_t*)0x7fff001febb1 = 0xf0;
    *(uint64_t*)0x7fff001febb0 = v20099;

    // 0x18177ec9e: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v20173;

    // 0x18177ece5: mov qword ptr [rbp - 0x1b8], r12
    *(uint8_t*)0x7fff001fec7f = t526;
    *(uint8_t*)0x7fff001fec7e = t527;
    *(uint8_t*)0x7fff001fec7d = t528;
    *(uint8_t*)0x7fff001fec7c = t529;
    *(uint8_t*)0x7fff001fec7b = t530;
    *(uint8_t*)0x7fff001fec7a = t531;
    *(uint8_t*)0x7fff001fec79 = t532;
    *(uint64_t*)0x7fff001fec78 = v20255;

    // 0x18177ed27: mov qword ptr [rbp - 0x188], r9
    *(uint64_t*)0x7fff001feca8 = v20327;

    // 0x18177ed3f: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v20348;

    // 0x18177ed56: mov qword ptr [rbp - 0x2b0], rdi
    *(uint8_t*)0x7fff001feb87 = t533;
    *(uint8_t*)0x7fff001feb86 = t534;
    *(uint8_t*)0x7fff001feb85 = t535;
    *(uint8_t*)0x7fff001feb84 = t536;
    *(uint8_t*)0x7fff001feb83 = t537;
    *(uint8_t*)0x7fff001feb82 = t538;
    *(uint8_t*)0x7fff001feb81 = t539;
    *(uint64_t*)0x7fff001feb80 = v20385;

    // 0x18177ed60: mov qword ptr [rbp - 0x2a0], rdx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x60;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x4;
    *(uint64_t*)0x7fff001feb90 = v20404;

    // 0x18177ed6b: mov qword ptr [rbp - 0x180], rsi
    *(uint64_t*)0x7fff001fecb0 = v20423;

    // 0x18177ed79: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v20440;

    // 0x18177ed8e: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t540;
    *(uint8_t*)0x7fff001fee1e = t541;
    *(uint8_t*)0x7fff001fee1d = t542;
    *(uint8_t*)0x7fff001fee1c = t543;
    *(uint8_t*)0x7fff001fee1b = t544;
    *(uint8_t*)0x7fff001fee1a = t545;
    *(uint8_t*)0x7fff001fee19 = t546;
    *(uint64_t*)0x7fff001fee18 = v20462;

    // 0x18177eda0: mov r12d, edi
    *(bytes<0>*)<sym> = t547;

    // 0x18177edb2: mov edx, ecx
    *(bytes<0>*)<sym> = t548;

    // 0x18177edba: and edx, esi
    *(bytes<0>*)<sym> = t549;

    // 0x18177edbf: cmp eax, edx
    *(bytes<0>*)<sym> = t550;

    // 0x18177edc5: add r12d, r10d
    *(bytes<0>*)<sym> = t551;

    // 0x18177edca: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177edda: and esi, eax
    *(bytes<0>*)<sym> = t552;

    // 0x18177ede8: cmp r9d, esi
    *(bytes<0>*)<sym> = t553;

    // 0x18177edef: lea r14d, [r10 + rdi]
    *(bytes<0>*)<sym> = t554;

    // 0x18177edf5: test r14d, 0xffffff
    *(bytes<0>*)<sym> = t555;

    // 0x18177edff: and eax, r10d
    *(bytes<0>*)<sym> = t556;

    // 0x18177ee02: or eax, r11d
    *(bytes<0>*)<sym> = t557;

    // 0x18177ee0f: add r8d, ecx
    *(bytes<0>*)<sym> = t548;

    // 0x18177ee21: and r10d, ecx
    *(bytes<0>*)<sym> = t558;

    // 0x18177ee27: and r8d, ecx
    *(bytes<0>*)<sym> = t558;

    // 0x18177ee2d: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177ee3d: and edx, ecx
    *(bytes<0>*)<sym> = t552;

    // 0x18177ee41: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177ee5a: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177ee6e: add eax, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t559;

    // 0x18177ee7d: and r9d, ecx
    *(bytes<0>*)<sym> = t560;

    // 0x18177ee80: shr r9d, 0xf
    *(bytes<0>*)<sym> = t561;

    // 0x18177ee8b: cmp r14d, r10d
    *(bytes<0>*)<sym> = t562;

    // 0x18177ee91: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = t563;

    // 0x18177ee94: add edi, ecx
    *(bytes<0>*)<sym> = t564;

    // 0x18177ee9f: and ecx, edx
    *(bytes<0>*)<sym> = t565;

    // 0x18177eea3: cmp r11d, ecx
    *(bytes<0>*)<sym> = t566;

    // 0x18177eea9: mov dword ptr [rbp - 0x100], edx
    *(uint32_t*)0x7fff001fed30 = t567;

    // 0x18177eeb1: test edi, 0xffffff
    *(bytes<0>*)<sym> = t565;

    // 0x18177eef0: mov ecx, r10d
    *(bytes<0>*)<sym> = t568;

    // 0x18177ef17: mov ecx, r10d
    *(bytes<0>*)<sym> = t568;

    // 0x18177ef3e: mov ecx, r10d
    *(bytes<0>*)<sym> = t568;

    // 0x18177ef62: mov ecx, r10d
    *(bytes<0>*)<sym> = t568;

    // 0x18177ef72: and ebx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t569;

    // 0x18177ef75: or ebx, dword ptr [rbp - 0x100]
    *(bytes<0>*)<sym> = t570;

    // 0x18177ef7b: add ebx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t571;

    // 0x18177ef83: and ebx, ecx
    *(bytes<0>*)<sym> = t572;

    // 0x18177ef85: shr ebx, 0xf
    *(bytes<0>*)<sym> = t573;

    // 0x18177f029: movzx eax, bl
    *(bytes<0>*)<sym> = t574;
    *(bytes<0>*)<sym> = t575;

    // 0x18177f0c0: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v21644;

    // 0x18177f11d: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v21737;

    // 0x18177f127: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v21756;

    // 0x18177f14b: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v21783;

    // 0x18177f160: mov qword ptr [rbp - 0x278], r9
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v21815;

    // 0x18177f16a: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v21834;

    // 0x18177f174: mov qword ptr [rbp - 0x1f8], r9
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v21853;

    // 0x18177f1df: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v21982;

    // 0x18177f1f2: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v22004;

    // 0x18177f221: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v22066;

    // 0x18177f234: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v22096;

    // 0x18177f241: mov dword ptr [rbp - 0x58], esi
    *(uint32_t*)0x7fff001fedd8 = 0xb7;

    // 0x18177f24f: cmp ax, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177f31e: mov dword ptr [rbp - 0x20], r8d
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x18177f3dc: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v22619;

    // 0x18177f406: mov dword ptr [rbp - 0x108], esi
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x18177f436: cmp ax, word ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177f5f0: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v23313;

    // 0x18177f606: cmp bx, word ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177f80d: cmp ax, word ptr [rbp - 0x2dc]
    *(bytes<0>*)<sym> = 0xb7;

    // 0x18177f96b: mov qword ptr [rbp - 0x2a8], r8
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v24393;

    // 0x18177f9ce: cmp ax, word ptr [rbp - 0x2d4]
    *(bytes<0>*)<sym> = 0xb7;

    // 0x18177fb71: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x18177fb80: cmp si, word ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177fd54: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v25672;

    // 0x18177fd5f: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v25685;

    // 0x18177fd6b: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v25705;

    // 0x18177fd8c: cmp ax, word ptr [rbp - 0x2cc]
    *(bytes<0>*)<sym> = 0xb7;

    // 0x18177ff1f: mov dword ptr [rbp - 0xf8], esi
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x18177ff4a: cmp ax, word ptr [rbp - 0x2c4]
    *(bytes<0>*)<sym> = 0xb7;

    // 0x1817800fa: mov dword ptr [rbp - 0xd8], ecx
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x181780110: cmp ax, cx
    *(bytes<0>*)<sym> = 0xb7;

    // 0x1817802cc: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v27423;

    // 0x1817802e0: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v27454;

    // 0x181780301: cmp ax, word ptr [rbp - 0x240]
    *(bytes<0>*)<sym> = 0xb7;

    // 0x181780473: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v27921;

    // 0x18178047c: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v27952;

    // 0x181780489: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v27971;

    // 0x1817804ba: cmp ax, word ptr [rbp - 0x220]
    *(bytes<0>*)<sym> = 0xb7;

    // 0x18178066e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v28563;

    // 0x18178067e: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x181780692: cmp cx, word ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817808aa: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v29287;

    // 0x181780940: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v29476;

    // 0x181780976: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v29545;

    // 0x181780980: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v29565;

    // 0x181780a06: mov qword ptr [rbp - 0x2b8], rdi
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v29745;

    // 0x181780a22: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v29780;

    // 0x181780ba8: cmp rdx, qword ptr [rbp - 0x1d8]
    *(bytes<0>*)<sym> = v30328;

    // 0x181780bcb: mov qword ptr [r10], rbx
    *(uint64_t*)0x7fff001fee40 = v30352;

    // 0x181780bd5: mov qword ptr [r10 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t576;
    *(uint8_t*)0x7fff001fee7e = t577;
    *(uint8_t*)0x7fff001fee7d = t578;
    *(uint8_t*)0x7fff001fee7c = t579;
    *(uint8_t*)0x7fff001fee7b = t580;
    *(uint8_t*)0x7fff001fee7a = t581;
    *(uint8_t*)0x7fff001fee79 = t582;
    *(uint64_t*)0x7fff001fee78 = v30365;

    // 0x181780be0: mov qword ptr [r10 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t583;
    *(uint8_t*)0x7fff001feebe = t584;
    *(uint8_t*)0x7fff001feebd = t585;
    *(uint8_t*)0x7fff001feebc = t586;
    *(uint8_t*)0x7fff001feebb = t587;
    *(uint8_t*)0x7fff001feeba = t588;
    *(uint8_t*)0x7fff001feeb9 = t589;
    *(uint64_t*)0x7fff001feeb8 = v30378;

    // 0x181780beb: mov qword ptr [r10 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t590;
    *(uint8_t*)0x7fff001feec6 = t591;
    *(uint8_t*)0x7fff001feec5 = t592;
    *(uint8_t*)0x7fff001feec4 = t593;
    *(uint8_t*)0x7fff001feec3 = t594;
    *(uint8_t*)0x7fff001feec2 = t595;
    *(uint8_t*)0x7fff001feec1 = t596;
    *(uint64_t*)0x7fff001feec0 = v30391;

    // 0x181780bf9: mov qword ptr [r10 + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v30404;

    // 0x181780c0f: cmp rdx, r8
    *(bytes<0>*)<sym> = v30328;

    // 0x181780c1f: mov qword ptr [r10 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t597;
    *(uint8_t*)0x7fff001fef0e = t598;
    *(uint8_t*)0x7fff001fef0d = t599;
    *(uint8_t*)0x7fff001fef0c = t600;
    *(uint8_t*)0x7fff001fef0b = t601;
    *(uint8_t*)0x7fff001fef0a = t602;
    *(uint8_t*)0x7fff001fef09 = t603;
    *(uint64_t*)0x7fff001fef08 = v30460;

    // 0x181780cd3: mov qword ptr [r10 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v30635;

    // 0x181780d3d: mov qword ptr [r10 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t604;
    *(uint8_t*)0x7fff001fef7e = t605;
    *(uint8_t*)0x7fff001fef7d = t606;
    *(uint8_t*)0x7fff001fef7c = t607;
    *(uint8_t*)0x7fff001fef7b = t608;
    *(uint8_t*)0x7fff001fef7a = t609;
    *(uint8_t*)0x7fff001fef79 = t610;
    *(uint64_t*)0x7fff001fef78 = v30754;

    // 0x181780d51: mov qword ptr [r10 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v30783;

    // 0x181780d66: mov qword ptr [r10 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v30804;

    // 0x181780d6d: mov qword ptr [r10 + 0x188], rsi
    *(uint64_t*)0x7fff001fefc8 = v30812;

    // 0x181780e3f: mov qword ptr [r10 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v31038;

    // 0x181780e5a: mov qword ptr [r10 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v31067;

    // 0x180b6df7e: push rbp
    *(uint8_t*)0x7fff001fee37 = t611;
    *(uint8_t*)0x7fff001fee36 = t612;
    *(uint8_t*)0x7fff001fee35 = t613;
    *(uint8_t*)0x7fff001fee34 = t614;
    *(uint8_t*)0x7fff001fee33 = t615;
    *(uint8_t*)0x7fff001fee32 = t616;
    *(uint8_t*)0x7fff001fee31 = t617;
    *(uint64_t*)0x7fff001fee30 = v31292;

    // 0x180b6df89: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v31282;

    // 0x180b6dfae: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe7009e2d95c6b1d0;

    // 0x180b6dfb7: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v31353;

    // 0x180b6dfd6: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x40;

    // 0x180b6dfeb: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b6e015: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v31504;

    // 0x180b6e025: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x47edb14617e5923;

    // 0x180b6e02b: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v31536;

    // 0x180b6e05b: mov ecx, edx
    *(bytes<0>*)<sym> = t618;

    // 0x180b6e08d: mov ecx, edx
    *(bytes<0>*)<sym> = t619;

    // 0x180b6e0a2: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t620;
    *(uint8_t*)0x7fff001fee1e = t621;
    *(uint8_t*)0x7fff001fee1d = t622;
    *(uint8_t*)0x7fff001fee1c = t623;
    *(uint8_t*)0x7fff001fee1b = t624;
    *(uint8_t*)0x7fff001fee1a = t625;
    *(uint8_t*)0x7fff001fee19 = t626;
    *(uint64_t*)0x7fff001fee18 = v31330;

    // 0x180b6e0bf: mov ecx, edx
    *(bytes<0>*)<sym> = t627;

    // 0x180b6e0ec: mov ecx, edx
    *(bytes<0>*)<sym> = t628;

    // 0x180b6e0ff: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t629;
    *(uint8_t*)0x7fff001fedce = t630;
    *(uint8_t*)0x7fff001fedcd = t631;
    *(uint8_t*)0x7fff001fedcc = t632;
    *(uint8_t*)0x7fff001fedcb = t633;
    *(uint8_t*)0x7fff001fedca = t634;
    *(uint8_t*)0x7fff001fedc9 = t635;
    *(uint64_t*)0x7fff001fedc8 = v31730;

    // 0x180b6e11b: cmp r14, rcx
    *(bytes<0>*)<sym> = t636;

    // 0x180b6e121: mov dword ptr [rbp - 8], eax
    *(uint32_t*)0x7fff001fee28 = t637;

    // 0x180b6e136: cmp rdi, rcx
    *(bytes<0>*)<sym> = t638;

    // 0x180b6e13c: mov dword ptr [rbp - 4], eax
    *(uint8_t*)0x7fff001fee2c = t639;
    *(uint32_t*)0x7fff001fee2c = t640;

    // 0x180b6e142: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v31901;

    // 0x180b6e155: cmp rsi, rcx
    *(bytes<0>*)<sym> = t641;

    // 0x180b6e15b: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = t642;

    // 0x180b6e183: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0xcd;
    *(uint8_t*)0x7fff001fedfe = 0xdb;
    *(uint8_t*)0x7fff001fedfd = 0x4e;
    *(uint8_t*)0x7fff001fedfc = 0xad;
    *(uint8_t*)0x7fff001fedfb = 0x1c;
    *(uint8_t*)0x7fff001fedfa = 0xba;
    *(uint8_t*)0x7fff001fedf9 = 0x93;
    *(uint64_t*)0x7fff001fedf8 = v31575;

    // 0x180b6e1ef: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf6125e31e5a47268;

    // 0x180b6e1f5: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x180b6e23a: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v32107;

    // 0x180b6e24a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6d718855c23495ec;

    // 0x180b6e250: mov dword ptr [rbp - 0xa4], eax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x180b6e296: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbfc003d3963f224b;

    // 0x180b6e2a2: mov dword ptr [rbp - 0xa0], esi
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x180b6e2ae: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v32343;

    // 0x180b6e2c6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v32384;

    // 0x180b6e2cd: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v32397;

    // 0x180b6e330: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v32481;

    // 0x180b6e33f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v32498;

    // 0x180b6e34f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x47edb14617e5924;

    // 0x180b6e358: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v32530;

    // 0x180b6e380: cmp r10, rdx
    *(bytes<0>*)<sym> = t643;

    // 0x180b6e383: adc esi, 0
    *(bytes<0>*)<sym> = t644;

    // 0x180b6e451: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v32838;

    // 0x180b6e458: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = 0xbd;
    *(uint8_t*)0x7fff001fed06 = 0x2c;
    *(uint8_t*)0x7fff001fed05 = 0x25;
    *(uint8_t*)0x7fff001fed04 = 0xf8;
    *(uint8_t*)0x7fff001fed03 = 0xd7;
    *(uint8_t*)0x7fff001fed02 = 0x31;
    *(uint8_t*)0x7fff001fed01 = 0xfd;
    *(uint64_t*)0x7fff001fed00 = v32853;

    // 0x180b6e481: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v32904;

    // 0x180b6e4cc: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v32995;

    // 0x180b6e511: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x59b872ae4903b497;

    // 0x180b6e517: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v33087;

    // 0x180b6e530: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v33120;

    // 0x180b6e548: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x417d62c48ba39878;

    // 0x180b6e58b: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xec;
    *(uint8_t*)0x7fff001fed86 = 0x35;
    *(uint8_t*)0x7fff001fed85 = 0x97;
    *(uint8_t*)0x7fff001fed84 = 0xc5;
    *(uint8_t*)0x7fff001fed83 = 0x99;
    *(uint8_t*)0x7fff001fed82 = 0x46;
    *(uint8_t*)0x7fff001fed81 = 0x9f;
    *(uint64_t*)0x7fff001fed80 = v33230;

    // 0x180b6e596: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t645;
    *(uint8_t*)0x7fff001fed56 = t646;
    *(uint8_t*)0x7fff001fed55 = t647;
    *(uint8_t*)0x7fff001fed54 = t648;
    *(uint8_t*)0x7fff001fed53 = t649;
    *(uint8_t*)0x7fff001fed52 = t650;
    *(uint8_t*)0x7fff001fed51 = t651;
    *(uint64_t*)0x7fff001fed50 = v33243;

    // 0x180b6e5a1: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x7f;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xb6;
    *(uint64_t*)0x7fff001fed78 = v33256;

    // 0x180b6e5ac: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t652;
    *(uint8_t*)0x7fff001fed3e = t653;
    *(uint8_t*)0x7fff001fed3d = t654;
    *(uint8_t*)0x7fff001fed3c = t655;
    *(uint8_t*)0x7fff001fed3b = t656;
    *(uint8_t*)0x7fff001fed3a = t657;
    *(uint8_t*)0x7fff001fed39 = t658;
    *(uint64_t*)0x7fff001fed38 = v33269;

    // 0x180b6e5ba: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t659;
    *(uint8_t*)0x7fff001fed5e = t660;
    *(uint8_t*)0x7fff001fed5d = t661;
    *(uint8_t*)0x7fff001fed5c = t662;
    *(uint8_t*)0x7fff001fed5b = t663;
    *(uint8_t*)0x7fff001fed5a = t664;
    *(uint8_t*)0x7fff001fed59 = t665;
    *(uint64_t*)0x7fff001fed58 = v33282;

    // 0x180b6e5c8: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t666;
    *(uint8_t*)0x7fff001fed46 = t667;
    *(uint8_t*)0x7fff001fed45 = t668;
    *(uint8_t*)0x7fff001fed44 = t669;
    *(uint8_t*)0x7fff001fed43 = t670;
    *(uint8_t*)0x7fff001fed42 = t671;
    *(uint8_t*)0x7fff001fed41 = t672;
    *(uint64_t*)0x7fff001fed40 = v33295;

    // 0x180b6e5d6: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t673;
    *(uint8_t*)0x7fff001fed26 = t674;
    *(uint8_t*)0x7fff001fed25 = t675;
    *(uint8_t*)0x7fff001fed24 = t676;
    *(uint8_t*)0x7fff001fed23 = t677;
    *(uint8_t*)0x7fff001fed22 = t678;
    *(uint8_t*)0x7fff001fed21 = t679;
    *(uint64_t*)0x7fff001fed20 = v33308;

    // 0x180b6e5eb: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v33323;

    // 0x180b6e5f9: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v33336;

    // 0x180b6e60e: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v33353;

    // 0x180b6e619: mov qword ptr [rax + rsi], rcx
    *(uint8_t*)0x7fff001feda7 = t680;
    *(uint8_t*)0x7fff001feda6 = t681;
    *(uint8_t*)0x7fff001feda5 = t682;
    *(uint8_t*)0x7fff001feda4 = t683;
    *(uint8_t*)0x7fff001feda3 = t684;
    *(uint8_t*)0x7fff001feda2 = t685;
    *(uint8_t*)0x7fff001feda1 = t686;
    *(uint64_t*)0x7fff001feda0 = v33321;

    // 0x180b6e656: mov dword ptr [rbp - 0x98], r15d
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x180b6e660: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x180b6e673: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v33478;

    // 0x180b6e68d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2d523e76302baf9d;

    // 0x180b6e693: mov dword ptr [rbp - 0x9c], edx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x180b6e6df: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x757442dd0ac9b917;

    // 0x180b6e6e5: mov dword ptr [rbp - 0x94], edx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x180b6e729: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7ae5ddfce0d57d6d;

    // 0x180b6e73f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v33712;

    // 0x180b6e74a: mov dword ptr [rbp - 0x40], esi
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x180b6e75a: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0xe0;
    *(uint8_t*)0x7fff001fed76 = 0x90;
    *(uint8_t*)0x7fff001fed75 = 0x1c;
    *(uint8_t*)0x7fff001fed74 = 0x74;
    *(uint8_t*)0x7fff001fed73 = 0xbd;
    *(uint8_t*)0x7fff001fed72 = 0x47;
    *(uint8_t*)0x7fff001fed71 = 0x43;
    *(uint64_t*)0x7fff001fed70 = v33530;

    // 0x180b6e7aa: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xd0;
    *(uint8_t*)0x7fff001fed6e = 0x3c;
    *(uint8_t*)0x7fff001fed6d = 0x77;
    *(uint8_t*)0x7fff001fed6c = 0xec;
    *(uint8_t*)0x7fff001fed6b = 0x4f;
    *(uint8_t*)0x7fff001fed6a = 0x20;
    *(uint8_t*)0x7fff001fed69 = 0x4f;
    *(uint64_t*)0x7fff001fed68 = v33847;

    // 0x180b6e7c8: mov edi, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t640;

    // 0x180b6e7cd: mov eax, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t637;

    // 0x180b6e7d0: and esi, eax
    *(bytes<0>*)<sym> = t687;

    // 0x180b6e7d2: mov ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t642;

    // 0x180b6e7d5: and eax, ecx
    *(bytes<0>*)<sym> = t688;

    // 0x180b6e7d7: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = t689;
    *(uint8_t*)0x7fff001fee2a = t690;
    *(uint8_t*)0x7fff001fee29 = t691;
    *(uint32_t*)0x7fff001fee28 = v33915;

    // 0x180b6e7e0: and eax, r10d
    *(bytes<0>*)<sym> = t692;

    // 0x180b6e7e3: and esi, eax
    *(bytes<0>*)<sym> = t693;

    // 0x180b6e7e8: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t694;
    *(uint8_t*)0x7fff001fee26 = t695;
    *(uint8_t*)0x7fff001fee25 = t696;
    *(uint8_t*)0x7fff001fee24 = t697;
    *(uint8_t*)0x7fff001fee23 = t698;
    *(uint8_t*)0x7fff001fee22 = t699;
    *(uint8_t*)0x7fff001fee21 = t700;
    *(uint64_t*)0x7fff001fee20 = v33943;

    // 0x180b6e814: mov ecx, esi
    *(bytes<0>*)<sym> = t701;

    // 0x180b6e827: and edi, eax
    *(bytes<0>*)<sym> = t702;

    // 0x180b6e829: mov dword ptr [rbp - 4], edi
    *(uint8_t*)0x7fff001fee2f = t703;
    *(uint8_t*)0x7fff001fee2e = t704;
    *(uint8_t*)0x7fff001fee2d = t705;
    *(uint8_t*)0x7fff001fee2c = t706;
    *(uint32_t*)0x7fff001fee2c = v34030;

    // 0x180b6e856: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t707;
    *(uint8_t*)0x7fff001fedc6 = t708;
    *(uint8_t*)0x7fff001fedc5 = t709;
    *(uint8_t*)0x7fff001fedc4 = t710;
    *(uint8_t*)0x7fff001fedc3 = t711;
    *(uint8_t*)0x7fff001fedc2 = t712;
    *(uint8_t*)0x7fff001fedc1 = t713;
    *(uint64_t*)0x7fff001fedc0 = v34080;

    // 0x180b6e908: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t714;
    *(uint8_t*)0x7fff001fee1e = t715;
    *(uint8_t*)0x7fff001fee1d = t716;
    *(uint8_t*)0x7fff001fee1c = t717;
    *(uint8_t*)0x7fff001fee1b = t718;
    *(uint8_t*)0x7fff001fee1a = t719;
    *(uint8_t*)0x7fff001fee19 = t720;
    *(uint64_t*)0x7fff001fee18 = v34307;

    // 0x180b6e94d: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t721;
    *(uint8_t*)0x7fff001fede6 = t722;
    *(uint8_t*)0x7fff001fede5 = t723;
    *(uint8_t*)0x7fff001fede4 = t724;
    *(uint8_t*)0x7fff001fede3 = t725;
    *(uint8_t*)0x7fff001fede2 = t726;
    *(uint8_t*)0x7fff001fede1 = t727;
    *(uint64_t*)0x7fff001fede0 = v34368;

    // 0x180b6e998: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x2a;
    *(uint8_t*)0x7fff001fedce = 0xd4;
    *(uint8_t*)0x7fff001fedcd = 0xfb;
    *(uint8_t*)0x7fff001fedcc = 0xeb;
    *(uint8_t*)0x7fff001fedcb = 0xd5;
    *(uint8_t*)0x7fff001fedca = 0x97;
    *(uint8_t*)0x7fff001fedc9 = 0x5c;
    *(uint64_t*)0x7fff001fedc8 = v34431;

    // 0x180b6e9b0: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v34464;

    // 0x180b6e9ec: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x67;
    *(uint8_t*)0x7fff001feddd = 0x49;
    *(uint8_t*)0x7fff001feddc = 0x9d;
    *(uint8_t*)0x7fff001feddb = 0x93;
    *(uint8_t*)0x7fff001fedda = 0x4d;
    *(uint8_t*)0x7fff001fedd9 = 0x67;
    *(uint64_t*)0x7fff001fedd8 = v34521;

    // 0x180b6ea52: mov qword ptr [r10], rdx
    *(uint8_t*)0x7fff001fee47 = t728;
    *(uint8_t*)0x7fff001fee46 = t729;
    *(uint8_t*)0x7fff001fee45 = t730;
    *(uint8_t*)0x7fff001fee44 = t731;
    *(uint8_t*)0x7fff001fee43 = t732;
    *(uint8_t*)0x7fff001fee42 = t733;
    *(uint8_t*)0x7fff001fee41 = t734;
    *(uint64_t*)0x7fff001fee40 = v34648;

    // 0x180b6ea55: mov qword ptr [r10 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t735;
    *(uint8_t*)0x7fff001fee7e = t736;
    *(uint8_t*)0x7fff001fee7d = t737;
    *(uint8_t*)0x7fff001fee7c = t738;
    *(uint8_t*)0x7fff001fee7b = t739;
    *(uint8_t*)0x7fff001fee7a = t740;
    *(uint8_t*)0x7fff001fee79 = t741;
    *(uint64_t*)0x7fff001fee78 = v34644;

    // 0x180b6ea91: mov qword ptr [r10 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t742;
    *(uint8_t*)0x7fff001feebe = t743;
    *(uint8_t*)0x7fff001feebd = t744;
    *(uint8_t*)0x7fff001feebc = t745;
    *(uint8_t*)0x7fff001feebb = t746;
    *(uint8_t*)0x7fff001feeba = t747;
    *(uint8_t*)0x7fff001feeb9 = t748;
    *(uint64_t*)0x7fff001feeb8 = v34718;

    // 0x180b6eae5: mov qword ptr [r10 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t749;
    *(uint8_t*)0x7fff001feec6 = t750;
    *(uint8_t*)0x7fff001feec5 = t751;
    *(uint8_t*)0x7fff001feec4 = t752;
    *(uint8_t*)0x7fff001feec3 = t753;
    *(uint8_t*)0x7fff001feec2 = t754;
    *(uint8_t*)0x7fff001feec1 = t755;
    *(uint64_t*)0x7fff001feec0 = v34863;

    // 0x180b6eaf3: mov qword ptr [r10 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v34882;

    // 0x180b6eb26: mov qword ptr [r10 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t756;
    *(uint8_t*)0x7fff001fef0e = t757;
    *(uint8_t*)0x7fff001fef0d = t758;
    *(uint8_t*)0x7fff001fef0c = t759;
    *(uint8_t*)0x7fff001fef0b = t760;
    *(uint8_t*)0x7fff001fef0a = t761;
    *(uint8_t*)0x7fff001fef09 = t762;
    *(uint64_t*)0x7fff001fef08 = v34928;

    // 0x180b6eb89: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v35031;

    // 0x180b6ebac: mov qword ptr [r10 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v35062;

    // 0x180b6ec2c: and esi, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t763;

    // 0x180b6ec68: imul ecx, esi
    *(bytes<0>*)<sym> = t764;

    // 0x180b6ec6b: sub ebx, ecx
    *(bytes<0>*)<sym> = t765;

    // 0x180b6ec6d: add ecx, r8d
    *(bytes<0>*)<sym> = t766;

    // 0x180b6ec76: mov dword ptr [r10 + 0x198], ecx
    *(uint8_t*)0x7fff001fefdb = t767;
    *(uint8_t*)0x7fff001fefda = t768;
    *(uint8_t*)0x7fff001fefd9 = t769;
    *(uint32_t*)0x7fff001fefd8 = v35303;

    // 0x180b6ecb8: imul eax, esi
    *(bytes<0>*)<sym> = t770;

    // 0x180b6ecbb: sub r13d, eax
    *(bytes<0>*)<sym> = t771;

    // 0x180b6ecc2: add eax, ecx
    *(bytes<0>*)<sym> = t772;

    // 0x180b6ecc7: mov dword ptr [r10 + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = t773;
    *(uint8_t*)0x7fff001fefde = t774;
    *(uint8_t*)0x7fff001fefdd = t775;
    *(uint8_t*)0x7fff001fefdc = t776;
    *(uint32_t*)0x7fff001fefdc = v35459;

    // 0x180b6ecd2: lea eax, [rcx - 0xb5f4047]
    *(bytes<0>*)<sym> = t777;

    // 0x180b6ecd8: imul eax, esi
    *(bytes<0>*)<sym> = t778;

    // 0x180b6ecdb: add eax, 0xb5f4047
    *(bytes<0>*)<sym> = t779;

    // 0x180b6ece0: mov dword ptr [r10 + 0x1a0], eax
    *(uint8_t*)0x7fff001fefe3 = t780;
    *(uint8_t*)0x7fff001fefe2 = t781;
    *(uint8_t*)0x7fff001fefe1 = t782;
    *(uint32_t*)0x7fff001fefe0 = v35493;

    // 0x180b6eceb: add ecx, 0x623de63d
    *(bytes<0>*)<sym> = t783;

    // 0x180b6ecf1: imul ecx, esi
    *(bytes<0>*)<sym> = t784;

    // 0x180b6ecf4: add ecx, 0x9dc219c3
    *(bytes<0>*)<sym> = t785;

    // 0x180b6ecfa: mov dword ptr [r10 + 0x1a4], ecx
    *(uint8_t*)0x7fff001fefe7 = t786;
    *(uint8_t*)0x7fff001fefe6 = t787;
    *(uint8_t*)0x7fff001fefe5 = t788;
    *(uint8_t*)0x7fff001fefe4 = t789;
    *(uint32_t*)0x7fff001fefe4 = v35530;

    // 0x180b6ed01: mov dword ptr [r10 + 0x1a8], 0xe78b0ad4
    *(uint32_t*)0x7fff001fefe8 = 0xe78b0ad4;

    // 0x180b6ed13: mov qword ptr [r10 + 0x1ac], rax
    *(uint64_t*)0x7fff001fefec = v35553;

    // 0x18039d051: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xd0;
    *(uint64_t*)0x7fff001fee38 = 0x18039d056;

    // 0x18039d05e: call 0x180185c19
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xd0;
    *(uint64_t*)0x7fff001feff8 = 0x18039d063;

    // 0x180185c19: push r15
    *(uint8_t*)0x7fff001feff7 = t790;
    *(uint8_t*)0x7fff001feff6 = t791;
    *(uint8_t*)0x7fff001feff5 = t792;
    *(uint8_t*)0x7fff001feff4 = t793;
    *(uint8_t*)0x7fff001feff3 = t794;
    *(uint8_t*)0x7fff001feff2 = t795;
    *(uint8_t*)0x7fff001feff1 = t796;
    *(uint64_t*)0x7fff001feff0 = v35764;

    // 0x180185c1b: push r14
    *(uint8_t*)0x7fff001fefef = t797;
    *(uint8_t*)0x7fff001fefee = t798;
    *(uint8_t*)0x7fff001fefed = t799;
    *(uint8_t*)0x7fff001fefeb = t800;
    *(uint8_t*)0x7fff001fefea = t801;
    *(uint8_t*)0x7fff001fefe9 = t802;
    *(uint64_t*)0x7fff001fefe8 = v35768;

    // 0x180185c1d: push r13
    *(uint8_t*)0x7fff001fefe7 = t803;
    *(uint8_t*)0x7fff001fefe6 = t804;
    *(uint8_t*)0x7fff001fefe5 = t805;
    *(uint8_t*)0x7fff001fefe4 = t806;
    *(uint8_t*)0x7fff001fefe3 = t807;
    *(uint8_t*)0x7fff001fefe2 = t808;
    *(uint8_t*)0x7fff001fefe1 = t809;
    *(uint64_t*)0x7fff001fefe0 = v35788;

    // 0x180185c1f: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v35778;

    // 0x180185c21: push rsi
    *(uint8_t*)0x7fff001fefd7 = t810;
    *(uint8_t*)0x7fff001fefd6 = t811;
    *(uint8_t*)0x7fff001fefd5 = t812;
    *(uint8_t*)0x7fff001fefd4 = t813;
    *(uint8_t*)0x7fff001fefd3 = t814;
    *(uint8_t*)0x7fff001fefd2 = t815;
    *(uint8_t*)0x7fff001fefd1 = t816;
    *(uint64_t*)0x7fff001fefd0 = v35784;

    // 0x180185c22: push rdi
    *(uint8_t*)0x7fff001fefcf = t817;
    *(uint8_t*)0x7fff001fefce = t818;
    *(uint8_t*)0x7fff001fefcd = t819;
    *(uint8_t*)0x7fff001fefcc = t820;
    *(uint8_t*)0x7fff001fefcb = t821;
    *(uint8_t*)0x7fff001fefca = t822;
    *(uint8_t*)0x7fff001fefc9 = t823;
    *(uint64_t*)0x7fff001fefc8 = v35742;

    // 0x180185c23: push rbp
    *(uint8_t*)0x7fff001fefc7 = t824;
    *(uint8_t*)0x7fff001fefc6 = t825;
    *(uint8_t*)0x7fff001fefc5 = t826;
    *(uint8_t*)0x7fff001fefc4 = t827;
    *(uint8_t*)0x7fff001fefc3 = t828;
    *(uint8_t*)0x7fff001fefc2 = t829;
    *(uint8_t*)0x7fff001fefc1 = t830;
    *(uint64_t*)0x7fff001fefc0 = v35798;

    // 0x180185c24: push rbx
    *(uint8_t*)0x7fff001fefbf = t831;
    *(uint8_t*)0x7fff001fefbe = t832;
    *(uint8_t*)0x7fff001fefbd = t833;
    *(uint8_t*)0x7fff001fefbc = t834;
    *(uint8_t*)0x7fff001fefbb = t835;
    *(uint8_t*)0x7fff001fefba = t836;
    *(uint8_t*)0x7fff001fefb9 = t837;
    *(uint64_t*)0x7fff001fefb8 = v35776;

    // 0x180185cb5: test r8, r8
    *(bytes<0>*)<sym> = v35926;

    // 0x180185cb8: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = t838;
    *(uint8_t*)0x7fff001fef9e = t839;
    *(uint8_t*)0x7fff001fef9d = t840;
    *(uint8_t*)0x7fff001fef9c = t841;
    *(uint8_t*)0x7fff001fef9b = t842;
    *(uint8_t*)0x7fff001fef9a = t843;
    *(uint8_t*)0x7fff001fef99 = t844;
    *(uint64_t*)0x7fff001fef98 = v35926;

    // 0x180185eb2: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x18;
    *(uint8_t*)0x7fff001fef69 = 0x5e;
    *(uint64_t*)0x7fff001fef68 = 0x180185eb4;

    // 0xa7a9e26ed394751e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t845;
    *(uint8_t*)0xa7a9e26ed394751e = t845;

    // 0xa7a9e26ed3947520: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t846;
    *(uint8_t*)0xa7a9e26ed394751e = t846;

    // 0xa7a9e26ed3947522: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t847;
    *(uint8_t*)0xa7a9e26ed394751e = t847;

    // 0xa7a9e26ed3947524: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t848;
    *(uint8_t*)0xa7a9e26ed394751e = t848;

    // 0xa7a9e26ed3947526: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t849;
    *(uint8_t*)0xa7a9e26ed394751e = t849;

    // 0xa7a9e26ed3947528: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t850;
    *(uint8_t*)0xa7a9e26ed394751e = t850;

    // 0xa7a9e26ed394752a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t851;
    *(uint8_t*)0xa7a9e26ed394751e = t851;

    // 0xa7a9e26ed394752c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t852;
    *(uint8_t*)0xa7a9e26ed394751e = t852;

    // 0xa7a9e26ed394752e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t853;
    *(uint8_t*)0xa7a9e26ed394751e = t853;

    // 0xa7a9e26ed3947530: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t854;
    *(uint8_t*)0xa7a9e26ed394751e = t854;

    // 0xa7a9e26ed3947532: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t855;
    *(uint8_t*)0xa7a9e26ed394751e = t855;

    // 0xa7a9e26ed3947534: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t856;
    *(uint8_t*)0xa7a9e26ed394751e = t856;

    // 0xa7a9e26ed3947536: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t857;
    *(uint8_t*)0xa7a9e26ed394751e = t857;

    // 0xa7a9e26ed3947538: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t858;
    *(uint8_t*)0xa7a9e26ed394751e = t858;

    // 0xa7a9e26ed394753a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t859;
    *(uint8_t*)0xa7a9e26ed394751e = t859;

    // 0xa7a9e26ed394753c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t860;
    *(uint8_t*)0xa7a9e26ed394751e = t860;

    // 0xa7a9e26ed394753e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t861;
    *(uint8_t*)0xa7a9e26ed394751e = t861;

    // 0xa7a9e26ed3947540: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t862;
    *(uint8_t*)0xa7a9e26ed394751e = t862;

    // 0xa7a9e26ed3947542: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t863;
    *(uint8_t*)0xa7a9e26ed394751e = t863;

    // 0xa7a9e26ed3947544: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t864;
    *(uint8_t*)0xa7a9e26ed394751e = t864;

    // 0xa7a9e26ed3947546: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t865;
    *(uint8_t*)0xa7a9e26ed394751e = t865;

    // 0xa7a9e26ed3947548: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t866;
    *(uint8_t*)0xa7a9e26ed394751e = t866;

    // 0xa7a9e26ed394754a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t867;
    *(uint8_t*)0xa7a9e26ed394751e = t867;

    // 0xa7a9e26ed394754c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t868;
    *(uint8_t*)0xa7a9e26ed394751e = t868;

    // 0xa7a9e26ed394754e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t869;
    *(uint8_t*)0xa7a9e26ed394751e = t869;

    // 0xa7a9e26ed3947550: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t870;
    *(uint8_t*)0xa7a9e26ed394751e = t870;

    // 0xa7a9e26ed3947552: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t871;
    *(uint8_t*)0xa7a9e26ed394751e = t871;

    // 0xa7a9e26ed3947554: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t872;
    *(uint8_t*)0xa7a9e26ed394751e = t872;

    // 0xa7a9e26ed3947556: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t873;
    *(uint8_t*)0xa7a9e26ed394751e = t873;

    // 0xa7a9e26ed3947558: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t874;
    *(uint8_t*)0xa7a9e26ed394751e = t874;

    // 0xa7a9e26ed394755a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t875;
    *(uint8_t*)0xa7a9e26ed394751e = t875;

    // 0xa7a9e26ed394755c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t876;
    *(uint8_t*)0xa7a9e26ed394751e = t876;

    // 0xa7a9e26ed394755e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t877;
    *(uint8_t*)0xa7a9e26ed394751e = t877;

    // 0xa7a9e26ed3947560: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t878;
    *(uint8_t*)0xa7a9e26ed394751e = t878;

    // 0xa7a9e26ed3947562: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t879;
    *(uint8_t*)0xa7a9e26ed394751e = t879;

    // 0xa7a9e26ed3947564: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t880;
    *(uint8_t*)0xa7a9e26ed394751e = t880;

    // 0xa7a9e26ed3947566: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t881;
    *(uint8_t*)0xa7a9e26ed394751e = t881;

    // 0xa7a9e26ed3947568: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t882;
    *(uint8_t*)0xa7a9e26ed394751e = t882;

    // 0xa7a9e26ed394756a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t883;
    *(uint8_t*)0xa7a9e26ed394751e = t883;

    // 0xa7a9e26ed394756c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t884;
    *(uint8_t*)0xa7a9e26ed394751e = t884;

    // 0xa7a9e26ed394756e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t885;
    *(uint8_t*)0xa7a9e26ed394751e = t885;
```
