# Devirtualized pseudocode — chain bdll_1803f4b53

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f4b53` |
| seed | `0x33954fb1fd1bb437` |
| insns_emulated | `4000` |
| expected_insns | `1127` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180c8ea05` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3574 |
| raw mem_writes | 3587 |
| stmts after lifting | 7161 |
| constant-only writes before fold | 4459 |
| constant-only writes after fold  | 4459 |
| byte-stores coalesced | 368 |
| stmts killed by DCE | 3757 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0xbb133111eb
   rcx = 0x0
   rdx = 0x887ec5de63d3f074
   r12 = 0x0
   r13 = 0xffffffffff
   rsp = 0x7fff001fed00
   rip = 0x180c8ea0b
```

## CSE common sub-expressions

```
    t1 = (v2857 - v2844)
    t2 = (v2859 - v2850)
    t3 = (v2886 + v2878)
    t4 = (v2850 + v2844)
    t5 = (v3549 - v3041)
    t6 = (v3539 + v3927)
    t7 = (v3929 - v3923)
    t8 = (v3530 + v3945)
    t9 = (v3947 + v3923)
   t10 = (v3999 - v3992)
   t11 = (v4009 + v4001)
   t12 = (v3992 + v3945)
   t13 = (v4285 - v4201)
   t14 = (v4287 + v4278)
   t15 = (v4303 + v4295)
   t16 = (v4375 ^ v3200)
   t17 = (v6640 - v6642)
   t18 = (v6654 + v6644)
   t19 = (v6669 + v6661)
   t20 = (v6683 * v6638)
   t21 = (v6679 + v6642)
   t22 = (v6685 - v6689)
   t23 = (v6699 + v6691)
   t24 = (v6451 - v6723)
   t25 = (v6731 - v6642)
   t26 = (v6671 - v6723)
   t27 = (v6715 + v6755)
   t28 = (v6739 - v6755)
   t29 = (v6755 + v6723)
   t30 = -(v6795)
   t31 = (v6848 - v6846)
   t32 = (v6889 + v6871)
   t33 = (v6904 - v6891)
   t34 = (v6906 + v6925)
   t35 = (v6850 - v6968)
   t36 = (v6993 - v6954)
   t37 = (v6995 + v6986)
   t38 = (v7017 - v6954)
   t39 = (v7019 - v6964)
   t40 = (v7003 - v6964)
   t41 = (v7055 - v7043)
   t42 = (v7071 + v7063)
   t43 = (v7097 - v7081)
   t44 = (v7573 - v7584)
   t45 = (v7598 + v6925)
   t46 = (v6925 - v7610)
   t47 = (v7622 - v7584)
   t48 = (v7624 + v7594)
   t49 = (v7640 + v7614)
   t50 = (v7642 - v2844)
   t51 = (v7650 - v6871)
   t52 = (v7598 + v7614)
   t53 = (v7614 + v6906)
   t54 = (v7610 + v7584)
   t55 = (v7720 - v7746)
   t56 = (v7728 - v7746)
   t57 = (v7736 + v7746)
   t58 = (v7796 + v7788)
   t59 = (v7840 - v7833)
   t60 = (v7850 + v7842)
   t61 = (v7871 + v7886)
   t62 = -(v7969)
   t63 = (v7979 + v7969)
   t64 = (v8746 * v8744)
   t65 = (v8752 >> 0x20)
   t66 = (v8761 >> 0x3c)
   t67 = (v8754 >> (zext<64>(extract<7:0>(v8763)) & 0x3f))
   t68 = (v9781 - v9587)
   t69 = (v9813 + v9791)
   t70 = (v10010 - v9587)
   t71 = (v9813 + v10012)
   t72 = (v10031 - v9962)
   t73 = (v9593 + v9587)
   t74 = (v10047 + v9962)
   t75 = (v10965 + v10957)
   t76 = (v10957 + v10012)
   t77 = (v10979 - v10975)
   t78 = (v10948 + v10055)
   t79 = (v10995 + v10975)
   t80 = (v11038 + v11708)
   t81 = (v11038 + v11716)
   t82 = (v11718 - v11712)
   t83 = (v11029 + v11734)
   t84 = (v11736 + v11712)
   t85 = (v11848 + v11840)
   t86 = (v11840 + v11716)
   t87 = (v11862 - v11858)
   t88 = (v11831 + v11734)
   t89 = (v11878 + v11858)
   t90 = (v13369 - v13367)
   t91 = (v13420 + v13367)
   t92 = (v14123 * v14125)
   t93 = (v14127 - v14131)
   t94 = (v14125 - v14131)
   t95 = (v14131 + v14143)
   t96 = (v14147 - v14143)
   t97 = (v14133 - v14143)
   t98 = (v14185 + v14211)
   t99 = (v14201 - v14211)
  t100 = (v14303 - v14297)
  t101 = (v14319 + v14297)
  t102 = (v14350 - v14352)
  t103 = (v14362 + v14352)
  t104 = (v14438 + v14445)
  t105 = (v14495 + v14447)
  t106 = (v14497 + v14599)
  t107 = zext<?>(v14627)
  t108 = zext<?>(v14635)
  t109 = zext<?>(v14638)
  t110 = (v14646 >> 0x1e)
  t111 = zext<?>(v14655)
  t112 = zext<?>(v14658)
  t113 = concat(0x0, (((~(v14684) & ~(v14688)) == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v14692)
  t115 = zext<?>(v14701)
  t116 = zext<?>(v14710)
  t117 = (v14702 << 0x1e)
  t118 = (v14639 | v14718)
  t119 = (v14625 >> 0x3c)
  t120 = concat(0x0, extract<7:0>(v14732))
  t121 = concat(0x7fff001fee, (((~(v14756) & ~(v14760)) == 1) ? 0x1 : 0x0))
  t122 = concat(extract<63:8>(v14659), ((v14888 == 1) ? 0x1 : 0x0))
  t123 = concat(0x0, ((((~(v14684) & ~(v14688)) == 1) ? 0x1 : 0x0) & ((v14888 == 1) ? 0x1 : 0x0)))
  t124 = concat(0x0, (((((~(v14684) & ~(v14688)) == 1) ? 0x1 : 0x0) & ((v14888 == 1) ? 0x1 : 0x0)) | (((~(v14756) & ~(v14760)) == 1) ? 0x1 : 0x0)))
  t125 = concat(0x0, ((((((~(v14684) & ~(v14688)) == 1) ? 0x1 : 0x0) & ((v14888 == 1) ? 0x1 : 0x0)) | (((~(v14756) & ~(v14760)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v14732)))
  t126 = (v14914 & v14725)
  t127 = zext<?>(v14924)
  t128 = (v14925 << 0x3c)
  t129 = (v14916 | v14927)
  t130 = (v14934 + v14941)
  t131 = (v14943 + v14615)
  t132 = (v15863 - v15861)
  t133 = (v15899 + v15878)
  t134 = (v15914 + v15906)
  t135 = (v16512 - v15865)
  t136 = (v16522 - v16505)
  t137 = (v16532 + v16524)
  t138 = (v16505 + v15878)
  t139 = (v16550 + v16542)
  t140 = (v16552 + v16560)
  t141 = (v16632 - v16625)
  t142 = (v16653 + v16645)
  t143 = (v16625 + v17124)
  t144 = (v17134 + v17126)
  t145 = (v17136 + v17171)
  t146 = (v17194 - v17187)
  t147 = (v17204 + v17196)
  t148 = (v17187 + v17124)
  t149 = (v17224 + v17214)
  t150 = (v17226 + v17234)
  t151 = (v17467 - v17458)
  t152 = (v17477 + v17469)
  t153 = (v17458 + v17222)
  t154 = (v17495 + v17487)
  t155 = (v17497 + v17505)
  t156 = (v17685 - v17678)
  t157 = (v17695 + v17687)
  t158 = (v17678 + v17222)
  t159 = (v17713 + v17705)
  t160 = (v17715 + v17723)
  t161 = (v17465 - v17874)
  t162 = (v17889 + v17881)
  t163 = (v17874 + v17222)
  t164 = (v17911 + v17903)
  t165 = (v17913 + v17899)
  t166 = (v19368 ^ v19364)
  t167 = (v19370 * v19364)
  t168 = (v19381 >> 0x3c)
  t169 = (v19390 >> 0x20)
  t170 = (v19392 >> (zext<64>(extract<7:0>(v19383)) & 0x3f))
  t171 = (v19399 ^ v19377)
  t172 = (v19415 ^ v19413)
  t173 = (v19417 * v19413)
  t174 = (v19428 >> 0x3c)
  t175 = (v19437 >> 0x20)
  t176 = (v19439 >> (zext<64>(extract<7:0>(v19430)) & 0x3f))
  t177 = (v19406 * v19364)
  t178 = (v19446 ^ v19424)
  t179 = (v19457 * v19413)
  t180 = (v19464 ^ v19453)
  t181 = concat(0x24ae124dec82b9, ((v19517 == 1) ? 0x1 : 0x0))
  t182 = (v19527 ^ v19525)
  t183 = (v19529 * v19525)
  t184 = (v19540 >> 0x3c)
  t185 = (v19549 >> 0x20)
  t186 = (v19551 >> (zext<64>(extract<7:0>(v19542)) & 0x3f))
  t187 = (v19558 ^ v19536)
  t188 = (v19580 * v19525)
  t189 = (v19587 ^ v19453)
  t190 = concat(0xed41c1e3a74d9b, ((v19606 == 1) ? 0x1 : 0x0))
  t191 = (v19616 ^ v19614)
  t192 = (v19618 * v19614)
  t193 = (v19629 >> 0x3c)
  t194 = (v19638 >> 0x20)
  t195 = (v19640 >> (zext<64>(extract<7:0>(v19631)) & 0x3f))
  t196 = (v19647 ^ v19625)
  t197 = (v19654 * v19614)
  t198 = (v19661 ^ v19453)
  t199 = concat(extract<63:8>(v19502), ((v19680 == 1) ? 0x1 : 0x0))
  t200 = (v19366 ^ v19688)
  t201 = (v19690 * v19688)
  t202 = (v19701 >> 0x3c)
  t203 = (v19710 >> 0x20)
  t204 = (v19712 >> (zext<64>(extract<7:0>(v19703)) & 0x3f))
  t205 = (v19719 ^ v19697)
  t206 = (v19752 * v19688)
  t207 = (v19759 ^ v19453)
  t208 = (v19772 - v19770)
  t209 = (v19822 + v19774)
  t210 = concat(0xed41c1e3a74d9b, (((v19606 == 1) ? 0x1 : 0x0) & ((v19517 == 1) ? 0x1 : 0x0)))
  t211 = concat(0xed41c1e3a74d9b, ((((v19606 == 1) ? 0x1 : 0x0) & ((v19517 == 1) ? 0x1 : 0x0)) & ((v19680 == 1) ? 0x1 : 0x0)))
  t212 = zext<?>(v19878)
  t213 = zext<?>(v19883)
  t214 = (v19824 * v19884)
  t215 = (v19897 - v19891)
  t216 = (v19953 + v19905)
  t217 = (v19991 - v19891)
  t218 = (v20014 - v20010)
  t219 = (v20030 + v20022)
  t220 = (v20040 + v19891)
  t221 = (v20048 + v20010)
  t222 = (v20064 + v20056)
  t223 = (v20066 + v20083)
  t224 = (v20269 | v19895)
  t225 = (v20284 | v20251)
  t226 = (v20378 | v20371)
  t227 = (v20387 * v20380)
  t228 = (v20393 + v20389)
  t229 = (v20395 * v15798)
  t230 = (v20418 * v20380)
  t231 = (v20424 + v20420)
  t232 = (v20426 * v15924)
  t233 = (v20449 * v20451)
  t234 = (v20453 * v20291)
  t235 = (v20457 + v20451)
  t236 = (v20490 * v20371)
  t237 = (v20508 * v20488)
  t238 = -(v20492)
  t239 = (v20514 - v20492)
  t240 = (v20522 + v20546)
  t241 = (v20538 - v20546)
  t242 = (v20566 + v20550)
  t243 = concat(0x4b97d422e103be, ((v19517 == 1) ? 0x1 : 0x0))
  t244 = concat(0x4b97d422e103be, (((v19517 == 1) ? 0x1 : 0x0) & ((v19680 == 1) ? 0x1 : 0x0)))
  t245 = concat(0x4b97d422e103be, ((((v19517 == 1) ? 0x1 : 0x0) & ((v19680 == 1) ? 0x1 : 0x0)) & ((v19606 == 1) ? 0x1 : 0x0)))
  t246 = zext<?>(v20644)
  t247 = zext<?>(v20649)
  t248 = (v20682 | v20657)
  t249 = (v20714 | v20689)
  t250 = (v20876 | v20291)
  t251 = (v20883 * v20839)
  t252 = (v20896 + v20890)
  t253 = (v20925 + v15824)
  t254 = (v20975 - v20973)
  t255 = (v20985 + v20977)
  t256 = (v20997 - v20959)
  t257 = (v20999 + v19763)
  t258 = -(v21027)
  t259 = (v21045 + v21037)
  t260 = (v21067 + v21059)
  t261 = (v21091 - v21079)
  t262 = (v21107 + v21099)
  t263 = (v21109 * v19895)
  t264 = (v21059 - v21079)
  t265 = (v21121 - v21117)
  t266 = (v21137 + v21129)
  t267 = (v21155 + v21079)
  t268 = (v21163 + v21117)
  t269 = (v21179 + v21171)
  t270 = (v21181 + v21189)
  t271 = (v21702 * v19895)
  t272 = (v21692 - v21710)
  t273 = (v21722 + v21714)
  t274 = (v21752 + v21710)
  t275 = (v21760 + v21732)
  t276 = (v21776 + v21768)
  t277 = (v21778 + v20087)
  t278 = (v21876 - v21833)
  t279 = (v21878 - v21850)
  t280 = (v21905 + v21897)
  t281 = (v21850 + v21833)
  t282 = (v21959 ^ v21957)
  t283 = (v21961 * v21957)
  t284 = (v21972 >> 0x3c)
  t285 = (v21981 >> 0x20)
  t286 = (v21983 >> (zext<64>(extract<7:0>(v21974)) & 0x3f))
  t287 = (v21992 ^ v21968)
  t288 = (v22018 * v21957)
  t289 = (v22031 ^ v22029)
  t290 = (v22033 * v22029)
  t291 = (v22044 >> 0x3c)
  t292 = (v22053 >> 0x20)
  t293 = (v22055 >> (zext<64>(extract<7:0>(v22046)) & 0x3f))
  t294 = (v22062 ^ v22040)
  t295 = (v22069 * v22029)
  t296 = (v22087 ^ v22025)
  t297 = concat(0x0, ((v22113 == 1) ? 0x1 : 0x0))
  t298 = (v21831 ^ v22117)
  t299 = (v22121 * v22117)
  t300 = (v22132 >> 0x3c)
  t301 = (v22141 >> 0x20)
  t302 = (v22143 >> (zext<64>(extract<7:0>(v22134)) & 0x3f))
  t303 = (v22150 ^ v22128)
  t304 = (v22157 * v22117)
  t305 = (v22164 ^ v22025)
  t306 = concat(0x0, ((v22208 == 1) ? 0x1 : 0x0))
  t307 = (v22214 ^ v22212)
  t308 = (v22229 * v22212)
  t309 = (v22240 >> 0x3c)
  t310 = (v22249 >> 0x20)
  t311 = (v22251 >> (zext<64>(extract<7:0>(v22242)) & 0x3f))
  t312 = (v22258 ^ v22236)
  t313 = (v22265 * v22212)
  t314 = (v22272 ^ v22025)
  t315 = concat(0x0, ((v22298 == 1) ? 0x1 : 0x0))
  t316 = zext<?>(v22303)
  t317 = (v22308 ^ v22306)
  t318 = (v22312 * v22306)
  t319 = (v22323 >> 0x3c)
  t320 = (v22332 >> 0x20)
  t321 = (v22334 >> (zext<64>(extract<7:0>(v22325)) & 0x3f))
  t322 = zext<?>(v22348)
  t323 = (v22341 ^ v22319)
  t324 = (v22374 * v22306)
  t325 = (v22387 ^ v22385)
  t326 = (v22389 * v22385)
  t327 = (v22400 >> 0x3c)
  t328 = (v22409 >> 0x20)
  t329 = (v22411 >> (zext<64>(extract<7:0>(v22402)) & 0x3f))
  t330 = (v22418 ^ v22396)
  t331 = (v22425 * v22385)
  t332 = (v22381 ^ v22432)
  t333 = (v22445 ^ v22443)
  t334 = (v22458 * v22443)
  t335 = (v22469 >> 0x3c)
  t336 = (v22478 >> 0x20)
  t337 = (v22480 >> (zext<64>(extract<7:0>(v22471)) & 0x3f))
  t338 = (v22494 ^ v22436)
  t339 = (v22487 ^ v22465)
  t340 = (v22503 * v22443)
  t341 = (v22510 ^ v22432)
  t342 = (v22532 ^ v22514)
  t343 = (v22534 | v22496)
  t344 = concat(extract<63:8>(v22025), ((v22546 == 1) ? 0x1 : 0x0))
  t345 = (v22552 ^ v22550)
  t346 = (v22554 * v22550)
  t347 = (v22565 >> 0x3c)
  t348 = (v22574 >> 0x20)
  t349 = (v22576 >> (zext<64>(extract<7:0>(v22567)) & 0x3f))
  t350 = (v22583 ^ v22561)
  t351 = (v22590 * v22550)
  t352 = concat(extract<63:8>(v22025), 0x0)
  t353 = (v22597 ^ v22432)
  t354 = concat(0x0, ((v22634 == 1) ? 0x1 : 0x0))
  t355 = (v22666 ^ v22664)
  t356 = (v22668 * v22664)
  t357 = (v22679 >> 0x3c)
  t358 = (v22688 >> 0x20)
  t359 = (v22690 >> (zext<64>(extract<7:0>(v22681)) & 0x3f))
  t360 = (v22697 ^ v22675)
  t361 = (v22713 ^ v22711)
  t362 = (v22715 * v22711)
  t363 = (v22726 >> 0x3c)
  t364 = (v22735 >> 0x20)
  t365 = (v22737 >> (zext<64>(extract<7:0>(v22728)) & 0x3f))
  t366 = (v22704 * v22664)
  t367 = (v22744 ^ v22722)
  t368 = (v22755 * v22711)
  t369 = (v22751 ^ v22762)
  t370 = concat(0x0, ((v22788 == 1) ? 0x1 : 0x0))
  t371 = (v22805 ^ v22792)
  t372 = (v22807 * v22792)
  t373 = (v22818 >> 0x3c)
  t374 = (v22827 >> 0x20)
  t375 = (v22829 >> (zext<64>(extract<7:0>(v22820)) & 0x3f))
  t376 = (v22836 ^ v22814)
  t377 = (v22843 * v22792)
  t378 = (v22850 ^ v22762)
  t379 = concat(0x0, ((v22894 == 1) ? 0x1 : 0x0))
  t380 = (v22900 ^ v22898)
  t381 = (v22902 * v22898)
  t382 = (v22913 >> 0x3c)
  t383 = (v22922 >> 0x20)
  t384 = (v22924 >> (zext<64>(extract<7:0>(v22915)) & 0x3f))
  t385 = (v22931 ^ v22909)
  t386 = (v22938 * v22898)
  t387 = (v22945 ^ v22762)
  t388 = concat(0x0, ((v22964 == 1) ? 0x1 : 0x0))
  t389 = zext<?>(v22970)
  t390 = (v23049 * v20570)
  t391 = (v23202 - v23193)
  t392 = (v23212 + v23204)
  t393 = (v23193 + v23226)
  t394 = (v23518 - v23226)
  t395 = (v23545 + v23530)
  t396 = (v23545 + v23200)
  t397 = (v23768 - v23764)
  t398 = (v23509 + v23520)
  t399 = (v23784 + v23764)
  t400 = extract<63:56>(v2059)
  t401 = extract<55:48>(v2059)
  t402 = extract<47:40>(v2059)
  t403 = extract<39:32>(v2059)
  t404 = extract<31:24>(v2059)
  t405 = extract<23:16>(v2059)
  t406 = extract<15:8>(v2059)
  t407 = extract<63:56>(v2050)
  t408 = extract<55:48>(v2050)
  t409 = extract<47:40>(v2050)
  t410 = extract<39:32>(v2050)
  t411 = extract<31:24>(v2050)
  t412 = extract<23:16>(v2050)
  t413 = extract<15:8>(v2050)
  t414 = extract<63:56>(v2056)
  t415 = extract<55:48>(v2056)
  t416 = extract<47:40>(v2056)
  t417 = extract<39:32>(v2056)
  t418 = extract<31:24>(v2056)
  t419 = extract<23:16>(v2056)
  t420 = extract<15:8>(v2056)
  t421 = extract<63:56>(v2048)
  t422 = extract<55:48>(v2048)
  t423 = extract<47:40>(v2048)
  t424 = extract<39:32>(v2048)
  t425 = extract<31:24>(v2048)
  t426 = extract<23:16>(v2048)
  t427 = extract<15:8>(v2048)
  t428 = extract<63:56>(v2049)
  t429 = extract<55:48>(v2049)
  t430 = extract<47:40>(v2049)
  t431 = extract<39:32>(v2049)
  t432 = extract<31:24>(v2049)
  t433 = extract<23:16>(v2049)
  t434 = extract<15:8>(v2049)
  t435 = extract<63:56>(v2055)
  t436 = extract<55:48>(v2055)
  t437 = extract<47:40>(v2055)
  t438 = extract<39:32>(v2055)
  t439 = extract<31:24>(v2055)
  t440 = extract<23:16>(v2055)
  t441 = extract<15:8>(v2055)
  t442 = extract<63:56>(v2054)
  t443 = extract<55:48>(v2054)
  t444 = extract<47:40>(v2054)
  t445 = extract<39:32>(v2054)
  t446 = extract<31:24>(v2054)
  t447 = extract<23:16>(v2054)
  t448 = extract<15:8>(v2054)
  t449 = extract<63:56>(v2051)
  t450 = extract<55:48>(v2051)
  t451 = extract<47:40>(v2051)
  t452 = extract<39:32>(v2051)
  t453 = extract<31:24>(v2051)
  t454 = extract<23:16>(v2051)
  t455 = extract<15:8>(v2051)
  t456 = extract<63:56>(v2247)
  t457 = extract<55:48>(v2247)
  t458 = extract<47:40>(v2247)
  t459 = extract<39:32>(v2247)
  t460 = extract<31:24>(v2247)
  t461 = extract<23:16>(v2247)
  t462 = extract<15:8>(v2247)
  t463 = extract<63:56>(v2058)
  t464 = extract<55:48>(v2058)
  t465 = extract<47:40>(v2058)
  t466 = extract<39:32>(v2058)
  t467 = extract<31:24>(v2058)
  t468 = extract<23:16>(v2058)
  t469 = extract<15:8>(v2058)
  t470 = extract<63:56>(v2053)
  t471 = extract<55:48>(v2053)
  t472 = extract<47:40>(v2053)
  t473 = extract<39:32>(v2053)
  t474 = extract<31:24>(v2053)
  t475 = extract<23:16>(v2053)
  t476 = extract<15:8>(v2053)
  t477 = extract<63:56>(v2057)
  t478 = extract<55:48>(v2057)
  t479 = extract<47:40>(v2057)
  t480 = extract<39:32>(v2057)
  t481 = extract<31:24>(v2057)
  t482 = extract<23:16>(v2057)
  t483 = extract<15:8>(v2057)
  t484 = extract<63:56>(v2859)
  t485 = extract<55:48>(v2859)
  t486 = extract<47:40>(v2859)
  t487 = extract<39:32>(v2859)
  t488 = extract<31:24>(v2859)
  t489 = extract<23:16>(v2859)
  t490 = extract<15:8>(v2859)
  t491 = extract<63:56>(v2844)
  t492 = extract<55:48>(v2844)
  t493 = extract<47:40>(v2844)
  t494 = extract<39:32>(v2844)
  t495 = extract<31:24>(v2844)
  t496 = extract<23:16>(v2844)
  t497 = extract<15:8>(v2844)
  t498 = extract<63:56>(v3083)
  t499 = extract<55:48>(v3083)
  t500 = extract<47:40>(v3083)
  t501 = extract<39:32>(v3083)
  t502 = extract<31:24>(v3083)
  t503 = extract<23:16>(v3083)
  t504 = extract<15:8>(v3083)
  t505 = extract<63:56>(v3109)
  t506 = extract<55:48>(v3109)
  t507 = extract<47:40>(v3109)
  t508 = extract<39:32>(v3109)
  t509 = extract<31:24>(v3109)
  t510 = extract<23:16>(v3109)
  t511 = extract<15:8>(v3109)
  t512 = extract<63:56>(v3135)
  t513 = extract<55:48>(v3135)
  t514 = extract<47:40>(v3135)
  t515 = extract<39:32>(v3135)
  t516 = extract<31:24>(v3135)
  t517 = extract<23:16>(v3135)
  t518 = extract<15:8>(v3135)
  t519 = extract<63:56>(v3148)
  t520 = extract<55:48>(v3148)
  t521 = extract<47:40>(v3148)
  t522 = extract<39:32>(v3148)
  t523 = extract<31:24>(v3148)
  t524 = extract<23:16>(v3148)
  t525 = extract<15:8>(v3148)
  t526 = extract<63:56>(v3174)
  t527 = extract<55:48>(v3174)
  t528 = extract<47:40>(v3174)
  t529 = extract<39:32>(v3174)
  t530 = extract<31:24>(v3174)
  t531 = extract<23:16>(v3174)
  t532 = extract<15:8>(v3174)
  t533 = extract<63:56>(v3187)
  t534 = extract<55:48>(v3187)
  t535 = extract<47:40>(v3187)
  t536 = extract<39:32>(v3187)
  t537 = extract<31:24>(v3187)
  t538 = extract<23:16>(v3187)
  t539 = extract<15:8>(v3187)
  t540 = extract<63:56>(v3200)
  t541 = extract<55:48>(v3200)
  t542 = extract<47:40>(v3200)
  t543 = extract<39:32>(v3200)
  t544 = extract<31:24>(v3200)
  t545 = extract<23:16>(v3200)
  t546 = extract<15:8>(v3200)
  t547 = extract<63:56>(v3969)
  t548 = extract<55:48>(v3969)
  t549 = extract<47:40>(v3969)
  t550 = extract<39:32>(v3969)
  t551 = extract<31:24>(v3969)
  t552 = extract<23:16>(v3969)
  t553 = extract<15:8>(v3969)
  t554 = extract<63:56>(v4031)
  t555 = extract<55:48>(v4031)
  t556 = extract<47:40>(v4031)
  t557 = extract<39:32>(v4031)
  t558 = extract<31:24>(v4031)
  t559 = extract<23:16>(v4031)
  t560 = extract<15:8>(v4031)
  t561 = extract<63:56>(v4594)
  t562 = extract<55:48>(v4594)
  t563 = extract<47:40>(v4594)
  t564 = extract<39:32>(v4594)
  t565 = extract<31:24>(v4594)
  t566 = extract<23:16>(v4594)
  t567 = extract<15:8>(v4594)
  t568 = extract<63:56>(v6827)
  t569 = extract<55:48>(v6827)
  t570 = extract<47:40>(v6827)
  t571 = extract<39:32>(v6827)
  t572 = extract<31:24>(v6827)
  t573 = extract<23:16>(v6827)
  t574 = extract<15:8>(v6827)
  t575 = extract<63:56>(v6891)
  t576 = extract<55:48>(v6891)
  t577 = extract<47:40>(v6891)
  t578 = extract<39:32>(v6891)
  t579 = extract<31:24>(v6891)
  t580 = extract<23:16>(v6891)
  t581 = extract<15:8>(v6891)
  t582 = extract<63:56>(v6906)
  t583 = extract<55:48>(v6906)
  t584 = extract<47:40>(v6906)
  t585 = extract<39:32>(v6906)
  t586 = extract<31:24>(v6906)
  t587 = extract<23:16>(v6906)
  t588 = extract<15:8>(v6906)
  t589 = extract<63:56>(v7139)
  t590 = extract<55:48>(v7139)
  t591 = extract<47:40>(v7139)
  t592 = extract<39:32>(v7139)
  t593 = extract<31:24>(v7139)
  t594 = extract<23:16>(v7139)
  t595 = extract<15:8>(v7139)
  t596 = extract<63:56>(v7273)
  t597 = extract<55:48>(v7273)
  t598 = extract<47:40>(v7273)
  t599 = extract<39:32>(v7273)
  t600 = extract<31:24>(v7273)
  t601 = extract<23:16>(v7273)
  t602 = extract<15:8>(v7273)
  t603 = extract<63:56>(v7483)
  t604 = extract<55:48>(v7483)
  t605 = extract<47:40>(v7483)
  t606 = extract<39:32>(v7483)
  t607 = extract<31:24>(v7483)
  t608 = extract<23:16>(v7483)
  t609 = extract<15:8>(v7483)
  t610 = extract<63:56>(v6817)
  t611 = extract<55:48>(v6817)
  t612 = extract<47:40>(v6817)
  t613 = extract<39:32>(v6817)
  t614 = extract<31:24>(v6817)
  t615 = extract<23:16>(v6817)
  t616 = extract<15:8>(v6817)
  t617 = extract<63:56>(v7528)
  t618 = extract<55:48>(v7528)
  t619 = extract<47:40>(v7528)
  t620 = extract<39:32>(v7528)
  t621 = extract<31:24>(v7528)
  t622 = extract<23:16>(v7528)
  t623 = extract<15:8>(v7528)
  t624 = extract<63:56>(v7812)
  t625 = extract<55:48>(v7812)
  t626 = extract<47:40>(v7812)
  t627 = extract<39:32>(v7812)
  t628 = extract<31:24>(v7812)
  t629 = extract<23:16>(v7812)
  t630 = extract<15:8>(v7812)
  t631 = extract<63:56>(v7890)
  t632 = extract<55:48>(v7890)
  t633 = extract<47:40>(v7890)
  t634 = extract<39:32>(v7890)
  t635 = extract<31:24>(v7890)
  t636 = extract<23:16>(v7890)
  t637 = extract<15:8>(v7890)
  t638 = extract<63:56>(v7952)
  t639 = extract<55:48>(v7952)
  t640 = extract<47:40>(v7952)
  t641 = extract<39:32>(v7952)
  t642 = extract<31:24>(v7952)
  t643 = extract<23:16>(v7952)
  t644 = extract<15:8>(v7952)
  t645 = extract<63:56>(v7983)
  t646 = extract<55:48>(v7983)
  t647 = extract<47:40>(v7983)
  t648 = extract<39:32>(v7983)
  t649 = extract<31:24>(v7983)
  t650 = extract<23:16>(v7983)
  t651 = extract<15:8>(v7983)
  t652 = extract<63:56>(v8632)
  t653 = extract<55:48>(v8632)
  t654 = extract<47:40>(v8632)
  t655 = extract<39:32>(v8632)
  t656 = extract<31:24>(v8632)
  t657 = extract<23:16>(v8632)
  t658 = extract<15:8>(v8632)
  t659 = extract<63:56>(v8648)
  t660 = extract<55:48>(v8648)
  t661 = extract<47:40>(v8648)
  t662 = extract<39:32>(v8648)
  t663 = extract<31:24>(v8648)
  t664 = extract<23:16>(v8648)
  t665 = extract<15:8>(v8648)
  t666 = extract<63:56>(v8606)
  t667 = extract<55:48>(v8606)
  t668 = extract<47:40>(v8606)
  t669 = extract<39:32>(v8606)
  t670 = extract<31:24>(v8606)
  t671 = extract<23:16>(v8606)
  t672 = extract<15:8>(v8606)
  t673 = extract<63:56>(v8640)
  t674 = extract<55:48>(v8640)
  t675 = extract<47:40>(v8640)
  t676 = extract<39:32>(v8640)
  t677 = extract<31:24>(v8640)
  t678 = extract<23:16>(v8640)
  t679 = extract<15:8>(v8640)
  t680 = extract<63:56>(v8816)
  t681 = extract<55:48>(v8816)
  t682 = extract<47:40>(v8816)
  t683 = extract<39:32>(v8816)
  t684 = extract<31:24>(v8816)
  t685 = extract<23:16>(v8816)
  t686 = extract<15:8>(v8816)
  t687 = extract<63:56>(v8612)
  t688 = extract<55:48>(v8612)
  t689 = extract<47:40>(v8612)
  t690 = extract<39:32>(v8612)
  t691 = extract<31:24>(v8612)
  t692 = extract<23:16>(v8612)
  t693 = extract<15:8>(v8612)
  t694 = extract<63:56>(v8813)
  t695 = extract<55:48>(v8813)
  t696 = extract<47:40>(v8813)
  t697 = extract<39:32>(v8813)
  t698 = extract<31:24>(v8813)
  t699 = extract<23:16>(v8813)
  t700 = extract<15:8>(v8813)
  t701 = extract<63:56>(v8628)
  t702 = extract<55:48>(v8628)
  t703 = extract<47:40>(v8628)
  t704 = extract<39:32>(v8628)
  t705 = extract<31:24>(v8628)
  t706 = extract<23:16>(v8628)
  t707 = extract<15:8>(v8628)
  t708 = extract<63:56>(v8822)
  t709 = extract<55:48>(v8822)
  t710 = extract<47:40>(v8822)
  t711 = extract<39:32>(v8822)
  t712 = extract<31:24>(v8822)
  t713 = extract<23:16>(v8822)
  t714 = extract<15:8>(v8822)
  t715 = extract<63:56>(v8770)
  t716 = extract<55:48>(v8770)
  t717 = extract<47:40>(v8770)
  t718 = extract<39:32>(v8770)
  t719 = extract<31:24>(v8770)
  t720 = extract<23:16>(v8770)
  t721 = extract<15:8>(v8770)
  t722 = extract<63:56>(v9014)
  t723 = extract<55:48>(v9014)
  t724 = extract<47:40>(v9014)
  t725 = extract<39:32>(v9014)
  t726 = extract<31:24>(v9014)
  t727 = extract<23:16>(v9014)
  t728 = extract<15:8>(v9014)
  t729 = extract<63:56>(v8819)
  t730 = extract<55:48>(v8819)
  t731 = extract<47:40>(v8819)
  t732 = extract<39:32>(v8819)
  t733 = extract<31:24>(v8819)
  t734 = extract<23:16>(v8819)
  t735 = extract<15:8>(v8819)
  t736 = extract<63:56>(v8652)
  t737 = extract<55:48>(v8652)
  t738 = extract<47:40>(v8652)
  t739 = extract<39:32>(v8652)
  t740 = extract<31:24>(v8652)
  t741 = extract<23:16>(v8652)
  t742 = extract<15:8>(v8652)
  t743 = extract<63:56>(v8662)
  t744 = extract<55:48>(v8662)
  t745 = extract<47:40>(v8662)
  t746 = extract<39:32>(v8662)
  t747 = extract<31:24>(v8662)
  t748 = extract<23:16>(v8662)
  t749 = extract<15:8>(v8662)
  t750 = extract<63:56>(v9783)
  t751 = extract<55:48>(v9783)
  t752 = extract<47:40>(v9783)
  t753 = extract<39:32>(v9783)
  t754 = extract<31:24>(v9783)
  t755 = extract<23:16>(v9783)
  t756 = extract<15:8>(v9783)
  t757 = extract<63:56>(v10012)
  t758 = extract<55:48>(v10012)
  t759 = extract<47:40>(v10012)
  t760 = extract<39:32>(v10012)
  t761 = extract<31:24>(v10012)
  t762 = extract<23:16>(v10012)
  t763 = extract<15:8>(v10012)
  t764 = extract<63:56>(v9587)
  t765 = extract<55:48>(v9587)
  t766 = extract<47:40>(v9587)
  t767 = extract<39:32>(v9587)
  t768 = extract<31:24>(v9587)
  t769 = extract<23:16>(v9587)
  t770 = extract<15:8>(v9587)
  t771 = extract<63:56>(v10836)
  t772 = extract<55:48>(v10836)
  t773 = extract<47:40>(v10836)
  t774 = extract<39:32>(v10836)
  t775 = extract<31:24>(v10836)
  t776 = extract<23:16>(v10836)
  t777 = extract<15:8>(v10836)
  t778 = extract<63:56>(v10888)
  t779 = extract<55:48>(v10888)
  t780 = extract<47:40>(v10888)
  t781 = extract<39:32>(v10888)
  t782 = extract<31:24>(v10888)
  t783 = extract<23:16>(v10888)
  t784 = extract<15:8>(v10888)
  t785 = extract<63:56>(v10901)
  t786 = extract<55:48>(v10901)
  t787 = extract<47:40>(v10901)
  t788 = extract<39:32>(v10901)
  t789 = extract<31:24>(v10901)
  t790 = extract<23:16>(v10901)
  t791 = extract<15:8>(v10901)
  t792 = extract<63:56>(v10914)
  t793 = extract<55:48>(v10914)
  t794 = extract<47:40>(v10914)
  t795 = extract<39:32>(v10914)
  t796 = extract<31:24>(v10914)
  t797 = extract<23:16>(v10914)
  t798 = extract<15:8>(v10914)
  t799 = extract<63:56>(v13424)
  t800 = extract<55:48>(v13424)
  t801 = extract<47:40>(v13424)
  t802 = extract<39:32>(v13424)
  t803 = extract<31:24>(v13424)
  t804 = extract<23:16>(v13424)
  t805 = extract<15:8>(v13424)
  t806 = extract<63:56>(v14235)
  t807 = extract<55:48>(v14235)
  t808 = extract<47:40>(v14235)
  t809 = extract<39:32>(v14235)
  t810 = extract<31:24>(v14235)
  t811 = extract<23:16>(v14235)
  t812 = extract<15:8>(v14235)
  t813 = extract<63:56>(v14331)
  t814 = extract<55:48>(v14331)
  t815 = extract<47:40>(v14331)
  t816 = extract<39:32>(v14331)
  t817 = extract<31:24>(v14331)
  t818 = extract<23:16>(v14331)
  t819 = extract<15:8>(v14331)
  t820 = extract<63:56>(v14366)
  t821 = extract<55:48>(v14366)
  t822 = extract<47:40>(v14366)
  t823 = extract<39:32>(v14366)
  t824 = extract<31:24>(v14366)
  t825 = extract<23:16>(v14366)
  t826 = extract<15:8>(v14366)
  t827 = (extract<31:0>(v14445) & 0x3fffffff)
  t828 = extract<31:0>((v14583 + v14625))
  t829 = (v14635 & 0x3fffffff)
  t830 = extract<31:0>(v14648)
  t831 = (v14655 & 0x3fffffff)
  t832 = (v14627 - v14638)
  t833 = extract<31:0>(v14690)
  t834 = (extract<31:0>(v14648) + v14692)
  t835 = (0x3fffffff & v14701)
  t836 = (v14658 - v14710)
  t837 = extract<63:56>(v14777)
  t838 = extract<55:48>(v14777)
  t839 = extract<47:40>(v14777)
  t840 = extract<39:32>(v14777)
  t841 = extract<31:24>(v14777)
  t842 = extract<23:16>(v14777)
  t843 = extract<15:8>(v14777)
  t844 = extract<63:56>(v14829)
  t845 = extract<55:48>(v14829)
  t846 = extract<47:40>(v14829)
  t847 = extract<39:32>(v14829)
  t848 = extract<31:24>(v14829)
  t849 = extract<23:16>(v14829)
  t850 = extract<15:8>(v14829)
  t851 = extract<63:56>(v14842)
  t852 = extract<55:48>(v14842)
  t853 = extract<47:40>(v14842)
  t854 = extract<39:32>(v14842)
  t855 = extract<31:24>(v14842)
  t856 = extract<23:16>(v14842)
  t857 = extract<15:8>(v14842)
  t858 = extract<63:56>(v14855)
  t859 = extract<55:48>(v14855)
  t860 = extract<47:40>(v14855)
  t861 = extract<39:32>(v14855)
  t862 = extract<31:24>(v14855)
  t863 = extract<23:16>(v14855)
  t864 = extract<15:8>(v14855)
  t865 = (v14692 & 0x3fffffff)
  t866 = ((((((~(v14684) & ~(v14688)) == 1) ? 0x1 : 0x0) & ((v14888 == 1) ? 0x1 : 0x0)) | (((~(v14756) & ~(v14760)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v14732))
  t867 = zext<?>(v14923)
  t868 = extract<63:56>(v15745)
  t869 = extract<55:48>(v15745)
  t870 = extract<47:40>(v15745)
  t871 = extract<39:32>(v15745)
  t872 = extract<31:24>(v15745)
  t873 = extract<23:16>(v15745)
  t874 = extract<15:8>(v15745)
  t875 = extract<63:56>(v15798)
  t876 = extract<55:48>(v15798)
  t877 = extract<47:40>(v15798)
  t878 = extract<39:32>(v15798)
  t879 = extract<31:24>(v15798)
  t880 = extract<23:16>(v15798)
  t881 = extract<15:8>(v15798)
  t882 = extract<63:56>(v15824)
  t883 = extract<55:48>(v15824)
  t884 = extract<47:40>(v15824)
  t885 = extract<39:32>(v15824)
  t886 = extract<31:24>(v15824)
  t887 = extract<23:16>(v15824)
  t888 = extract<15:8>(v15824)
  t889 = extract<63:56>(v15878)
  t890 = extract<55:48>(v15878)
  t891 = extract<47:40>(v15878)
  t892 = extract<39:32>(v15878)
  t893 = extract<31:24>(v15878)
  t894 = extract<23:16>(v15878)
  t895 = extract<15:8>(v15878)
  t896 = extract<63:56>(v15941)
  t897 = extract<55:48>(v15941)
  t898 = extract<47:40>(v15941)
  t899 = extract<39:32>(v15941)
  t900 = extract<31:24>(v15941)
  t901 = extract<23:16>(v15941)
  t902 = extract<15:8>(v15941)
  t903 = extract<63:56>(v15954)
  t904 = extract<55:48>(v15954)
  t905 = extract<47:40>(v15954)
  t906 = extract<39:32>(v15954)
  t907 = extract<31:24>(v15954)
  t908 = extract<23:16>(v15954)
  t909 = extract<15:8>(v15954)
  t910 = extract<63:56>(v15969)
  t911 = extract<55:48>(v15969)
  t912 = extract<47:40>(v15969)
  t913 = extract<39:32>(v15969)
  t914 = extract<31:24>(v15969)
  t915 = extract<23:16>(v15969)
  t916 = extract<15:8>(v15969)
  t917 = extract<63:56>(v16514)
  t918 = extract<55:48>(v16514)
  t919 = extract<47:40>(v16514)
  t920 = extract<39:32>(v16514)
  t921 = extract<31:24>(v16514)
  t922 = extract<23:16>(v16514)
  t923 = extract<15:8>(v16514)
  t924 = extract<63:56>(v17295)
  t925 = extract<55:48>(v17295)
  t926 = extract<47:40>(v17295)
  t927 = extract<39:32>(v17295)
  t928 = extract<31:24>(v17295)
  t929 = extract<23:16>(v17295)
  t930 = extract<15:8>(v17295)
  t931 = extract<63:56>(v17556)
  t932 = extract<55:48>(v17556)
  t933 = extract<47:40>(v17556)
  t934 = extract<39:32>(v17556)
  t935 = extract<31:24>(v17556)
  t936 = extract<23:16>(v17556)
  t937 = extract<15:8>(v17556)
  t938 = extract<63:56>(v17774)
  t939 = extract<55:48>(v17774)
  t940 = extract<47:40>(v17774)
  t941 = extract<39:32>(v17774)
  t942 = extract<31:24>(v17774)
  t943 = extract<23:16>(v17774)
  t944 = extract<15:8>(v17774)
  t945 = extract<63:56>(v17980)
  t946 = extract<55:48>(v17980)
  t947 = extract<47:40>(v17980)
  t948 = extract<39:32>(v17980)
  t949 = extract<31:24>(v17980)
  t950 = extract<23:16>(v17980)
  t951 = extract<15:8>(v17980)
  t952 = (v19502 - v19509)
  t953 = ((v19517 == 1) ? 0x1 : 0x0)
  t954 = (v19591 - v19598)
  t955 = (v19665 - v19672)
  t956 = ((((v19606 == 1) ? 0x1 : 0x0) & ((v19517 == 1) ? 0x1 : 0x0)) & ((v19680 == 1) ? 0x1 : 0x0))
  t957 = zext<?>(v19877)
  t958 = (v19878 & 0x1)
  t959 = extract<63:56>(v20087)
  t960 = extract<55:48>(v20087)
  t961 = extract<47:40>(v20087)
  t962 = extract<39:32>(v20087)
  t963 = extract<31:24>(v20087)
  t964 = extract<23:16>(v20087)
  t965 = extract<15:8>(v20087)
  t966 = extract<63:56>(v19895)
  t967 = extract<55:48>(v19895)
  t968 = extract<47:40>(v19895)
  t969 = extract<39:32>(v19895)
  t970 = extract<31:24>(v19883)
  t971 = extract<23:16>(v19883)
  t972 = extract<15:8>(v19883)
  t973 = extract<63:56>(v20095)
  t974 = extract<55:48>(v20095)
  t975 = extract<47:40>(v20095)
  t976 = extract<39:32>(v20095)
  t977 = extract<31:24>(v20095)
  t978 = extract<23:16>(v20095)
  t979 = extract<15:8>(v20095)
  t980 = extract<63:56>(v20403)
  t981 = extract<55:48>(v20403)
  t982 = extract<47:40>(v20403)
  t983 = extract<39:32>(v20403)
  t984 = extract<31:24>(v20403)
  t985 = extract<23:16>(v20403)
  t986 = extract<15:8>(v20403)
  t987 = extract<63:56>(v20434)
  t988 = extract<55:48>(v20434)
  t989 = extract<47:40>(v20434)
  t990 = extract<39:32>(v20434)
  t991 = extract<31:24>(v20434)
  t992 = extract<23:16>(v20434)
  t993 = extract<15:8>(v20434)
  t994 = extract<63:56>(v20461)
  t995 = extract<55:48>(v20461)
  t996 = extract<47:40>(v20461)
  t997 = extract<39:32>(v20461)
  t998 = extract<31:24>(v20461)
  t999 = extract<23:16>(v20461)
  t1000 = extract<15:8>(v20461)
  t1001 = ((((v19517 == 1) ? 0x1 : 0x0) & ((v19680 == 1) ? 0x1 : 0x0)) & ((v19606 == 1) ? 0x1 : 0x0))
  t1002 = zext<?>(v20643)
  t1003 = (v20644 & 0x1)
  t1004 = extract<63:56>(v20570)
  t1005 = extract<55:48>(v20570)
  t1006 = extract<47:40>(v20570)
  t1007 = extract<39:32>(v20570)
  t1008 = extract<31:24>(v20570)
  t1009 = extract<23:16>(v20570)
  t1010 = extract<15:8>(v20570)
  t1011 = extract<63:56>(v20904)
  t1012 = extract<55:48>(v20904)
  t1013 = extract<47:40>(v20904)
  t1014 = extract<39:32>(v20904)
  t1015 = extract<31:24>(v20904)
  t1016 = extract<23:16>(v20904)
  t1017 = extract<15:8>(v20904)
  t1018 = extract<63:56>(v21193)
  t1019 = extract<55:48>(v21193)
  t1020 = extract<47:40>(v21193)
  t1021 = extract<39:32>(v21193)
  t1022 = extract<31:24>(v21193)
  t1023 = extract<23:16>(v21193)
  t1024 = extract<15:8>(v21193)
  t1025 = extract<63:56>(v21804)
  t1026 = extract<55:48>(v21804)
  t1027 = extract<47:40>(v21804)
  t1028 = extract<39:32>(v21804)
  t1029 = extract<31:24>(v21804)
  t1030 = extract<23:16>(v21804)
  t1031 = extract<15:8>(v21804)
  t1032 = extract<63:56>(v21833)
  t1033 = extract<55:48>(v21833)
  t1034 = extract<47:40>(v21833)
  t1035 = extract<39:32>(v21833)
  t1036 = extract<31:24>(v21833)
  t1037 = extract<23:16>(v21833)
  t1038 = extract<15:8>(v21833)
  t1039 = extract<63:56>(v21878)
  t1040 = extract<55:48>(v21878)
  t1041 = extract<47:40>(v21878)
  t1042 = extract<39:32>(v21878)
  t1043 = extract<31:24>(v21878)
  t1044 = extract<23:16>(v21878)
  t1045 = extract<15:8>(v21878)
  t1046 = (v22091 - v22098)
  t1047 = extract<63:56>(v22025)
  t1048 = extract<55:48>(v22025)
  t1049 = extract<47:40>(v22025)
  t1050 = extract<39:32>(v22025)
  t1051 = extract<31:24>(v22025)
  t1052 = extract<23:16>(v22025)
  t1053 = extract<15:8>(v22025)
  t1054 = (v22175 - v22193)
  t1055 = extract<63:56>(v22119)
  t1056 = extract<55:48>(v22119)
  t1057 = extract<47:40>(v22119)
  t1058 = extract<39:32>(v22119)
  t1059 = extract<31:24>(v22119)
  t1060 = extract<23:16>(v22119)
  t1061 = extract<15:8>(v22119)
  t1062 = (v22276 - v22283)
  t1063 = extract<7:0>(v22216)
  t1064 = zext<?>(v22302)
  t1065 = (extract<31:0>(v22300) & extract<31:0>(v22210))
  t1066 = extract<63:56>(v22310)
  t1067 = extract<55:48>(v22310)
  t1068 = extract<47:40>(v22310)
  t1069 = extract<39:32>(v22310)
  t1070 = extract<31:24>(v22303)
  t1071 = extract<23:16>(v22303)
  t1072 = extract<15:8>(v22303)
  t1073 = extract<63:56>(v22432)
  t1074 = extract<55:48>(v22432)
  t1075 = extract<47:40>(v22432)
  t1076 = extract<39:32>(v22432)
  t1077 = extract<31:24>(v22432)
  t1078 = extract<23:16>(v22432)
  t1079 = extract<15:8>(v22432)
  t1080 = (v22619 - v22626)
  t1081 = (v22766 - v22773)
  t1082 = extract<63:56>(v22662)
  t1083 = extract<55:48>(v22662)
  t1084 = extract<47:40>(v22662)
  t1085 = extract<39:32>(v22662)
  t1086 = extract<31:24>(v22662)
  t1087 = extract<23:16>(v22662)
  t1088 = extract<15:8>(v22662)
  t1089 = extract<63:56>(v22762)
  t1090 = extract<55:48>(v22762)
  t1091 = extract<47:40>(v22762)
  t1092 = extract<39:32>(v22762)
  t1093 = extract<31:24>(v22762)
  t1094 = extract<23:16>(v22762)
  t1095 = extract<15:8>(v22762)
  t1096 = (v22861 - v22879)
  t1097 = (v22949 - v22956)
  t1098 = (extract<31:0>(v22968) & extract<31:0>(v22896))
  t1099 = extract<63:56>(v23068)
  t1100 = extract<55:48>(v23068)
  t1101 = extract<47:40>(v23068)
  t1102 = extract<39:32>(v23068)
  t1103 = extract<31:24>(v23068)
  t1104 = extract<23:16>(v23068)
  t1105 = extract<15:8>(v23068)
  t1106 = extract<63:56>(v23083)
  t1107 = extract<55:48>(v23083)
  t1108 = extract<47:40>(v23083)
  t1109 = extract<39:32>(v23083)
  t1110 = extract<31:24>(v23083)
  t1111 = extract<23:16>(v23083)
  t1112 = extract<15:8>(v23083)
  t1113 = extract<63:56>(v23109)
  t1114 = extract<55:48>(v23109)
  t1115 = extract<47:40>(v23109)
  t1116 = extract<39:32>(v23109)
  t1117 = extract<31:24>(v23109)
  t1118 = extract<23:16>(v23109)
  t1119 = extract<15:8>(v23109)
  t1120 = extract<63:56>(v23148)
  t1121 = extract<55:48>(v23148)
  t1122 = extract<47:40>(v23148)
  t1123 = extract<39:32>(v23148)
  t1124 = extract<31:24>(v23148)
  t1125 = extract<23:16>(v23148)
  t1126 = extract<15:8>(v23148)
  t1127 = extract<63:56>(v23161)
  t1128 = extract<55:48>(v23161)
  t1129 = extract<47:40>(v23161)
  t1130 = extract<39:32>(v23161)
  t1131 = extract<31:24>(v23161)
  t1132 = extract<23:16>(v23161)
  t1133 = extract<15:8>(v23161)
  t1134 = extract<63:56>(v23522)
  t1135 = extract<55:48>(v23522)
  t1136 = extract<47:40>(v23522)
  t1137 = extract<39:32>(v23522)
  t1138 = extract<31:24>(v23522)
  t1139 = extract<23:16>(v23522)
  t1140 = extract<15:8>(v23522)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18011f347: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18063ac07: mov rbp, rsp
    rbp = v2809;

    // 0x18063ac11: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18063ac1c: mov r9, qword ptr [r12 + 0x178]
    r9 = v2057;

    // 0x18063ac24: mov rdi, qword ptr [r12 + 0x1b0]
    rdi = v2770;

    // 0x18063ac3d: sub rsi, r9
    rsi = t1;

    // 0x18063ac44: sub rsi, rcx
    rsi = t2;

    // 0x18063ac51: add rdx, rsi
    rdx = t3;

    // 0x18063ac7f: mov r8, rax
    r8 = v2943;

    // 0x18063aca8: mov rsi, rdi
    rsi = v2846;

    // 0x18063acba: or rax, r8
    rax = v2945;

    // 0x18063acc5: add rcx, r9
    rcx = t4;

    // 0x18063acc8: mov r10, r9
    r10 = v2844;

    // 0x18063accf: add rcx, rdx
    rcx = v3033;

    // 0x18063aceb: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18063acf7: mov rax, qword ptr [r12 + 0x10]
    rax = v2109;

    // 0x18063ad03: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18063ad0f: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18063ad1b: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18063ad27: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18063ad36: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x18063ad42: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18063ad51: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x18063ad60: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18063ad6f: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x18063ad7b: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x18063ad8a: mov rax, qword ptr [r12 + 0x1a8]
    rax = v2755;

    // 0x18063adb1: mov r9, rdi
    r9 = v3254;

    // 0x18063adb4: xor r9, r8
    r9 = v3256;

    // 0x18063adbb: mov rcx, r9
    rcx = v3267;

    // 0x18063adc2: mov rdx, r9
    rdx = v3267;

    // 0x18063add9: mov rbx, rdi
    rbx = v3254;

    // 0x18063addc: xor rbx, r11
    rbx = v3303;

    // 0x18063ade3: mov rcx, rbx
    rcx = v3314;

    // 0x18063adea: mov r9, rbx
    r9 = v3314;

    // 0x18063ae0c: mov r11, rdi
    r11 = v3254;

    // 0x18063ae0f: xor r11, r8
    r11 = v3365;

    // 0x18063ae16: mov rcx, r11
    rcx = v3376;

    // 0x18063ae1d: mov rbx, r11
    rbx = v3376;

    // 0x18063ae58: mov r11, rdi
    r11 = v3254;

    // 0x18063ae5b: xor r11, r8
    r11 = v3448;

    // 0x18063ae62: mov rcx, r11
    rcx = v3459;

    // 0x18063ae69: mov rbx, r11
    rbx = v3459;

    // 0x18063ae94: mov rdx, rsi
    rdx = v2994;

    // 0x18063aeb5: sub r8, r10
    r8 = t5;

    // 0x18063aebf: mov r10, rdi
    r10 = v3254;

    // 0x18063aec6: mov r11, rdi
    r11 = v3254;

    // 0x18063af7b: imul r8, rax
    r8 = v3557;

    // 0x18063af7f: mov rax, qword ptr [rbp - 0x10]
    rax = v2859;

    // 0x18063af83: add rsi, rax
    rsi = t6;

    // 0x18063af86: sub rsi, r8
    rsi = t7;

    // 0x18063af89: mov r9, qword ptr [rbp - 0x68]
    r9 = v2844;

    // 0x18063af8d: add r14, r9
    r14 = t8;

    // 0x18063af90: add r14, r8
    r14 = t9;

    // 0x18063af93: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3011;

    // 0x18063af9b: add r14, rsi
    r14 = v3955;

    // 0x18063afac: mov r11, qword ptr [rbp - 0x28]
    r11 = v2994;

    // 0x18063afb3: mov rsi, rax
    rsi = v3927;

    // 0x18063afb6: sub rsi, rdx
    rsi = t10;

    // 0x18063afc3: add rax, rsi
    rax = t11;

    // 0x18063afca: add rdx, r9
    rdx = t12;

    // 0x18063afcd: add rdx, rax
    rdx = v4023;

    // 0x18063afd4: mov rax, qword ptr [rbp - 0x30]
    rax = v3213;

    // 0x18063afd8: mov rcx, rax
    rcx = v4050;

    // 0x18063afe2: mov r10, qword ptr [rbp - 0x18]
    r10 = v2943;

    // 0x18063aff8: mov rdx, rax
    rdx = v4050;

    // 0x18063affe: mov rcx, rax
    rcx = v4050;

    // 0x18063b009: mov r8, rax
    r8 = v4050;

    // 0x18063b01f: add rbx, rdi
    rbx = v4137;

    // 0x18063b022: mov rax, r10
    rax = v4064;

    // 0x18063b03f: mov r10, r12
    r10 = v4054;

    // 0x18063b042: add rdi, rdx
    rdi = v4193;

    // 0x18063b054: mov r12, rax
    r12 = v4153;

    // 0x18063b065: add r15, rcx
    r15 = v4260;

    // 0x18063b075: mov rdx, r9
    rdx = v3945;

    // 0x18063b078: sub rdx, r10
    rdx = t13;

    // 0x18063b07b: add rdx, rcx
    rdx = t14;

    // 0x18063b088: add rax, rdx
    rax = t15;

    // 0x18063b08b: mov r13, rax
    r13 = v4305;

    // 0x18063b09b: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3161;

    // 0x18063b0b2: mov r9, rcx
    r9 = v4344;

    // 0x18063b0c2: mov r14, r11
    r14 = v3990;

    // 0x18063b0d2: mov r11, rax
    r11 = v4367;

    // 0x18063b0df: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3239;

    // 0x18063b0e6: mov rdx, r8
    rdx = v4379;

    // 0x18063b0f0: mov rcx, rdx
    rcx = v4390;

    // 0x18063b0f7: mov rsi, rdx
    rsi = v4390;

    // 0x18063b10e: mov r10, r8
    r10 = v4379;

    // 0x18063b118: mov rcx, r10
    rcx = v4437;

    // 0x18063b11f: mov rax, r10
    rax = v4437;

    // 0x18063b13e: mov rdi, r8
    rdi = v4379;

    // 0x18063b148: mov rcx, rdi
    rcx = v4492;

    // 0x18063b14f: mov r10, rdi
    r10 = v4492;

    // 0x18063b160: mov rcx, r12
    rcx = v4235;

    // 0x18063b16a: mov r12, r14
    r12 = v4363;

    // 0x18063b192: xor r11, qword ptr [rbp - 0xd8]
    r11 = t16;

    // 0x18063b1da: mov r10, r8
    r10 = v4379;

    // 0x18063b1e4: mov rcx, r10
    rcx = v4687;

    // 0x18063b1eb: mov r13, r10
    r13 = v4687;

    // 0x18063b229: mov r11, r8
    r11 = v4379;

    // 0x18063b233: mov rcx, r11
    rcx = v4790;

    // 0x18063b23a: mov r13, r11
    r13 = v4790;

    // 0x18063b272: mov r14, rax
    r14 = v4871;

    // 0x18063b283: mov r11, r8
    r11 = v4379;

    // 0x18063b28d: mov rcx, r11
    rcx = v4902;

    // 0x18063b294: mov r10, r11
    r10 = v4902;

    // 0x18063b2a8: mov rax, r8
    rax = v4379;

    // 0x18063b2b2: mov rcx, rax
    rcx = v4942;

    // 0x18063b2b9: mov r13, rax
    r13 = v4942;

    // 0x18063b2eb: mov rsi, r8
    rsi = v4379;

    // 0x18063b2f5: mov rcx, rsi
    rcx = v5020;

    // 0x18063b2fc: mov r11, rsi
    r11 = v5020;

    // 0x18063b334: mov rdx, r8
    rdx = v4379;

    // 0x18063b33e: mov rcx, rdx
    rcx = v5107;

    // 0x18063b345: mov r11, rdx
    r11 = v5107;

    // 0x18063b370: mov rcx, qword ptr [rbp - 8]
    rcx = v3969;

    // 0x18063b382: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4031;

    // 0x18063b395: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3213;

    // 0x18063b399: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4066;

    // 0x18063b3af: mov rdi, rax
    rdi = v5219;

    // 0x18063b3c7: mov rcx, r8
    rcx = v5248;

    // 0x18063b3ce: mov rsi, r8
    rsi = v5248;

    // 0x18063b3e9: mov rax, rsi
    rax = v5288;

    // 0x18063b3ec: sub rax, r9
    rax = v5306;

    // 0x18063b40a: mov rsi, r11
    rsi = v5168;

    // 0x18063b40d: xor rsi, rax
    rsi = v5330;

    // 0x18063b414: mov rcx, rsi
    rcx = v5341;

    // 0x18063b41b: mov r8, rsi
    r8 = v5341;

    // 0x18063b425: add rdx, r9
    rdx = v5076;

    // 0x18063b439: mov rdi, r11
    rdi = v5168;

    // 0x18063b43c: mov r9, r11
    r9 = v5168;

    // 0x18063b43f: xor rdi, rsi
    rdi = v5389;

    // 0x18063b446: mov rcx, rdi
    rcx = v5402;

    // 0x18063b44d: mov rax, rdi
    rax = v5402;

    // 0x18063b474: mov r13, r12
    r13 = v5464;

    // 0x18063b477: sub r13, rdx
    r13 = v5466;

    // 0x18063b47a: imul r13, rcx
    r13 = v5468;

    // 0x18063b4a4: mov rbx, r11
    rbx = v5168;

    // 0x18063b4a7: xor rbx, r8
    rbx = v5516;

    // 0x18063b4ae: mov rcx, rbx
    rcx = v5527;

    // 0x18063b4b5: mov r14, rbx
    r14 = v5527;

    // 0x18063b4c3: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4220;

    // 0x18063b4c7: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3213;

    // 0x18063b50f: mov r15, r9
    r15 = v5393;

    // 0x18063b516: xor r9, r8
    r9 = v5636;

    // 0x18063b51d: mov rcx, r9
    rcx = v5658;

    // 0x18063b524: mov r10, r9
    r10 = v5658;

    // 0x18063b568: mov rdi, r8
    rdi = v5750;

    // 0x18063b579: mov r9, r15
    r9 = v5638;

    // 0x18063b57c: xor r9, r8
    r9 = v5770;

    // 0x18063b583: mov rcx, r9
    rcx = v5781;

    // 0x18063b58a: mov rsi, r9
    rsi = v5781;

    // 0x18063b5a5: mov rax, rsi
    rax = v5821;

    // 0x18063b5a8: sub rax, rdx
    rax = v5839;

    // 0x18063b5bb: mov rax, qword ptr [rbp - 0x40]
    rax = v3910;

    // 0x18063b5cd: lea rcx, [r10 + r13]
    rcx = v5476;

    // 0x18063b5d5: lea r8, [rcx + rdx]
    r8 = v5893;

    // 0x18063b5e0: add r8, r12
    r8 = v5906;

    // 0x18063b5ed: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3213;

    // 0x18063b5f1: mov r14, rdi
    r14 = v5930;

    // 0x18063b5f4: xor r14, r9
    r14 = v5928;

    // 0x18063b5fb: mov rcx, r14
    rcx = v5941;

    // 0x18063b602: mov rax, r14
    rax = v5941;

    // 0x18063b62a: mov r9, rdi
    r9 = v5930;

    // 0x18063b62d: xor r9, r8
    r9 = v5991;

    // 0x18063b634: mov rcx, r9
    rcx = v6002;

    // 0x18063b63b: mov r14, r9
    r14 = v6002;

    // 0x18063b642: shr r14, cl
    r14 = v6017;

    // 0x18063b666: mov r14, rdi
    r14 = v5930;

    // 0x18063b669: xor r14, r9
    r14 = v6058;

    // 0x18063b670: mov rcx, r14
    rcx = v6069;

    // 0x18063b677: mov r15, r14
    r15 = v6069;

    // 0x18063b698: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2994;

    // 0x18063b69f: mov r14, qword ptr [rbp - 0x18]
    r14 = v2943;

    // 0x18063b6c2: mov r14, rdi
    r14 = v5930;

    // 0x18063b6c5: xor r14, r9
    r14 = v6160;

    // 0x18063b6cc: mov rcx, r14
    rcx = v6171;

    // 0x18063b6d3: mov r15, r14
    r15 = v6171;

    // 0x18063b6f7: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4564;

    // 0x18063b703: mov r11, r9
    r11 = v6248;

    // 0x18063b710: xor rdi, r9
    rdi = v6252;

    // 0x18063b717: mov rcx, rdi
    rcx = v6261;

    // 0x18063b71e: mov r14, rdi
    r14 = v6261;

    // 0x18063b739: mov rax, r14
    rax = v6310;

    // 0x18063b73c: sub rax, rdx
    rax = v6317;

    // 0x18063b742: sub rax, r10
    rax = v6327;

    // 0x18063b745: sub rax, r12
    rax = v6335;

    // 0x18063b748: sub rax, rbx
    rax = v6343;

    // 0x18063b758: add rdx, qword ptr [rbp - 0xe0]
    rdx = v2831;

    // 0x18063b763: add rdx, r12
    rdx = v6377;

    // 0x18063b766: add rdx, rbx
    rdx = v6385;

    // 0x18063b77e: add rax, rcx
    rax = v6403;

    // 0x18063b785: mov r12, qword ptr [rbp - 0x28]
    r12 = v2994;

    // 0x18063b78e: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3083;

    // 0x18063b795: mov rcx, r9
    rcx = v6451;

    // 0x18063b798: sub rcx, qword ptr [rbp - 8]
    rcx = v6453;

    // 0x18063b79c: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2998;

    // 0x18063b7a7: or r15, rsi
    r15 = v6138;

    // 0x18063b7b4: mov r13, qword ptr [rbp - 0x40]
    r13 = v5880;

    // 0x18063b7b8: mov rax, r13
    rax = v6503;

    // 0x18063b7bb: or rax, r11
    rax = v6505;

    // 0x18063b7be: or r15, rax
    r15 = v6507;

    // 0x18063b7c8: or r15, rdx
    r15 = v6514;

    // 0x18063b7cb: mov r8, qword ptr [rbp - 0x48]
    r8 = v5750;

    // 0x18063b7cf: or r15, r8
    r15 = v6532;

    // 0x18063b7d2: imul r15, rcx
    r15 = v6455;

    // 0x18063b7d6: mov rcx, rsi
    rcx = v6138;

    // 0x18063b7d9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5446;

    // 0x18063b7dd: or rcx, rdx
    rcx = v6554;

    // 0x18063b7e7: or rcx, qword ptr [rbp - 0x80]
    rcx = v6563;

    // 0x18063b7f2: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5219;

    // 0x18063b7f6: or rcx, rbx
    rcx = v6577;

    // 0x18063b7fc: or rcx, r8
    rcx = v6593;

    // 0x18063b809: imul rax, rcx
    rax = v6607;

    // 0x18063b81a: imul rcx, qword ptr [rbp - 0x98]
    rcx = v3096;

    // 0x18063b829: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2844;

    // 0x18063b82d: mov rax, rdi
    rax = v6638;

    // 0x18063b830: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3109;

    // 0x18063b837: sub rax, r10
    rax = t17;

    // 0x18063b847: add rcx, rax
    rcx = t18;

    // 0x18063b854: add r11, rcx
    r11 = t19;

    // 0x18063b857: imul rdx, r11
    rdx = v6671;

    // 0x18063b865: imul rsi, rdi
    rsi = t20;

    // 0x18063b869: lea rax, [rdx + r10]
    rax = t21;

    // 0x18063b86d: sub rsi, rax
    rsi = t22;

    // 0x18063b87a: add rcx, rsi
    rcx = t23;

    // 0x18063b881: mov rsi, r8
    rsi = v6539;

    // 0x18063b884: add rax, rcx
    rax = v6689;

    // 0x18063b887: add rcx, rdx
    rcx = v6679;

    // 0x18063b88a: sub r9, rcx
    r9 = t24;

    // 0x18063b88d: sub r9, r10
    r9 = t25;

    // 0x18063b890: sub r11, rcx
    r11 = t26;

    // 0x18063b893: imul r11, r13
    r11 = v6747;

    // 0x18063b897: add rax, r11
    rax = t27;

    // 0x18063b89a: sub r9, r11
    r9 = t28;

    // 0x18063b89d: add r11, rcx
    r11 = t29;

    // 0x18063b8a5: add rax, r9
    rax = v6759;

    // 0x18063b8a8: add r11, r9
    r11 = v6775;

    // 0x18063b8ab: neg r11
    r11 = t30;

    // 0x18063b8ae: mov r12, qword ptr [rbp - 0x38]
    r12 = v6292;

    // 0x18063b8b6: add r11, rax
    r11 = v6787;

    // 0x18063b8b9: mov r9, qword ptr [rbp - 8]
    r9 = v5393;

    // 0x18063b8bd: add r15, r9
    r15 = v6548;

    // 0x18063b8c7: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3226;

    // 0x18063b8ce: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3135;

    // 0x18063b8d5: sub r10, rdx
    r10 = t31;

    // 0x18063b8d8: mov rax, rbx
    rax = v6584;

    // 0x18063b8db: or rax, qword ptr [rbp - 0x58]
    rax = v4871;

    // 0x18063b8e9: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2994;

    // 0x18063b8f7: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2844;

    // 0x18063b8fb: lea r8, [rbx + rcx]
    r8 = t32;

    // 0x18063b906: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3148;

    // 0x18063b90d: sub rcx, r8
    rcx = t33;

    // 0x18063b921: add rcx, r8
    rcx = t34;

    // 0x18063b930: lea rcx, [rdx + rax]
    rcx = v6846;

    // 0x18063b937: imul r9, qword ptr [rbp - 0x10]
    r9 = v6956;

    // 0x18063b93c: add rax, r9
    rax = v6964;

    // 0x18063b93f: sub r10, rax
    r10 = t35;

    // 0x18063b94f: mov rdx, rbx
    rdx = v6889;

    // 0x18063b952: sub rdx, rcx
    rdx = t36;

    // 0x18063b955: add rdx, rax
    rdx = t37;

    // 0x18063b958: mov rax, r10
    rax = v6976;

    // 0x18063b95f: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3083;

    // 0x18063b966: sub rsi, rcx
    rsi = t38;

    // 0x18063b969: sub rsi, r9
    rsi = t39;

    // 0x18063b96c: sub rsi, rax
    rsi = v7027;

    // 0x18063b96f: imul rsi, r13
    rsi = v7035;

    // 0x18063b973: sub rdx, r9
    rdx = t40;

    // 0x18063b976: sub rdx, rax
    rdx = v7047;

    // 0x18063b979: sub rdx, rsi
    rdx = t41;

    // 0x18063b986: add rdi, rdx
    rdi = t42;

    // 0x18063b989: add rsi, rax
    rsi = v7043;

    // 0x18063b98f: mov rax, r10
    rax = v6976;

    // 0x18063b992: sub rax, rsi
    rax = t43;

    // 0x18063b995: add r9, rsi
    r9 = v7081;

    // 0x18063b99d: sub rax, rdi
    rax = v7099;

    // 0x18063b9a0: add r9, rdi
    r9 = v7107;

    // 0x18063b9a7: add r9, rax
    r9 = v7127;

    // 0x18063b9ae: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5174;

    // 0x18063b9df: mov rdx, rdi
    rdx = v7158;

    // 0x18063b9ec: mov rax, rdi
    rax = v7158;

    // 0x18063ba02: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4594;

    // 0x18063ba06: mov r12, qword ptr [rbp - 0x110]
    r12 = v4579;

    // 0x18063ba34: mov rcx, rdi
    rcx = v7158;

    // 0x18063ba75: mov r15, qword ptr [rbp - 0x130]
    r15 = v2673;

    // 0x18063ba7c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6426;

    // 0x18063ba83: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6827;

    // 0x18063ba8e: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6623;

    // 0x18063baa1: mov rdx, qword ptr [rbp - 8]
    rdx = v7139;

    // 0x18063bac5: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6891;

    // 0x18063bacc: mov r9, qword ptr [rbp - 0x80]
    r9 = v6935;

    // 0x18063bad0: add rdi, r9
    rdi = v7580;

    // 0x18063bae1: sub rdx, rdi
    rdx = t44;

    // 0x18063bae4: lea rax, [rdx + r8]
    rax = t45;

    // 0x18063bae8: mov r12, qword ptr [rbp - 0x10]
    r12 = v5446;

    // 0x18063baec: imul rax, r12
    rax = v7606;

    // 0x18063baf0: sub r8, rax
    r8 = t46;

    // 0x18063baf3: mov rcx, r8
    rcx = v7614;

    // 0x18063baf6: sub rcx, rdi
    rcx = t47;

    // 0x18063baf9: add rcx, rsi
    rcx = t48;

    // 0x18063bafc: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3187;

    // 0x18063bb03: add rsi, r8
    rsi = t49;

    // 0x18063bb06: sub rsi, qword ptr [rbp - 0x68]
    rsi = t50;

    // 0x18063bb0a: sub rsi, qword ptr [rbp - 0xa8]
    rsi = t51;

    // 0x18063bb11: add rdx, r8
    rdx = t52;

    // 0x18063bb14: add r8, qword ptr [rbp - 0xb8]
    r8 = t53;

    // 0x18063bb1b: sub rsi, r9
    rsi = v7658;

    // 0x18063bb1e: sub r8, r9
    r8 = v7674;

    // 0x18063bb21: add rax, rdi
    rax = t54;

    // 0x18063bb24: mov r9, qword ptr [rbp - 0x48]
    r9 = v5750;

    // 0x18063bb2c: sub rdx, rcx
    rdx = v7666;

    // 0x18063bb2f: sub rsi, rcx
    rsi = v7682;

    // 0x18063bb32: sub r8, rcx
    r8 = v7690;

    // 0x18063bb35: add rax, rcx
    rax = v7698;

    // 0x18063bb38: mov r10, qword ptr [rbp - 0x40]
    r10 = v5880;

    // 0x18063bb3c: imul rdx, r10
    rdx = v7712;

    // 0x18063bb40: sub rsi, rdx
    rsi = t55;

    // 0x18063bb43: sub r8, rdx
    r8 = t56;

    // 0x18063bb46: add rax, rdx
    rax = t57;

    // 0x18063bb49: mov r13, qword ptr [rbp - 0x20]
    r13 = v6138;

    // 0x18063bb51: sub r8, rsi
    r8 = v7758;

    // 0x18063bb54: add rax, rsi
    rax = v7766;

    // 0x18063bb61: add rcx, rax
    rcx = t58;

    // 0x18063bb64: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6292;

    // 0x18063bb6c: add rcx, r8
    rcx = v7798;

    // 0x18063bb84: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3174;

    // 0x18063bb8b: sub rdx, rax
    rdx = t59;

    // 0x18063bb98: add rcx, rdx
    rcx = t60;

    // 0x18063bb9b: mov rsi, qword ptr [rbp - 0x148]
    rsi = v2913;

    // 0x18063bba2: or rsi, qword ptr [rbp - 0x78]
    rsi = v7860;

    // 0x18063bbb3: or rsi, rbx
    rsi = v7862;

    // 0x18063bbb6: imul rcx, rsi
    rcx = v7852;

    // 0x18063bbba: add rdx, rcx
    rdx = t61;

    // 0x18063bbc4: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5731;

    // 0x18063bbd2: mov rax, qword ptr [rbp - 0x100]
    rax = v5614;

    // 0x18063bbe0: or rax, rcx
    rax = v7920;

    // 0x18063bbe3: mov rcx, rax
    rcx = v7927;

    // 0x18063bbf0: imul rax, rcx
    rax = v7936;

    // 0x18063bc01: imul rcx, qword ptr [rbp - 0xd8]
    rcx = v3200;

    // 0x18063bc10: mov rax, qword ptr [rbp - 0x30]
    rax = v3213;

    // 0x18063bc14: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4594;

    // 0x18063bc18: sub rax, rcx
    rax = t62;

    // 0x18063bc1b: imul rax, rsi
    rax = v7971;

    // 0x18063bc1f: add rax, rcx
    rax = t63;

    // 0x18063bc3a: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5219;

    // 0x18063bc4c: sub rcx, rax
    rcx = v8018;

    // 0x18063bc53: add rcx, rax
    rcx = v8014;

    // 0x18063bc60: sub rax, rcx
    rax = v8040;

    // 0x18063bc6d: add rdx, rcx
    rdx = v8050;

    // 0x18063bc74: add rdx, rax
    rdx = v8052;

    // 0x18063bc7e: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3064;

    // 0x18063bc93: sub rax, rcx
    rax = v8089;

    // 0x18063bc9a: add rax, rcx
    rax = v8085;

    // 0x18063bca7: sub rcx, rax
    rcx = v8111;

    // 0x18063bcb4: add rdx, rax
    rdx = v8121;

    // 0x18063bcbb: add rdx, rcx
    rdx = v8123;

    // 0x18063bce4: sub rcx, rax
    rcx = v8168;

    // 0x18063bceb: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2831;

    // 0x18063bcf5: sub r14, rax
    r14 = v8184;

    // 0x18063bcf8: sub r14, rcx
    r14 = v8192;

    // 0x18063bd08: add rcx, rax
    rcx = v8164;

    // 0x18063bd15: add rax, rcx
    rax = v8226;

    // 0x18063bd1c: add rax, rdx
    rax = v8228;

    // 0x18063bd26: mov r11, qword ptr [rbp - 0x158]
    r11 = v3122;

    // 0x18063bd2d: mov rax, qword ptr [rbp - 0x118]
    rax = v5288;

    // 0x18063bd37: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4612;

    // 0x18063bd41: mov rcx, rax
    rcx = v8273;

    // 0x18063bd55: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5821;

    // 0x18063bd5f: sub rcx, rax
    rcx = v8299;

    // 0x18063bd62: mov r8, rcx
    r8 = v8307;

    // 0x18063bd79: add rdx, rax
    rdx = v8327;

    // 0x18063bd89: add rax, rcx
    rax = v8349;

    // 0x18063bd9d: mov rax, qword ptr [rbp - 0x58]
    rax = v4871;

    // 0x18063bdaf: add rcx, rsi
    rcx = v8384;

    // 0x18063bdb6: sub rsi, rcx
    rsi = v8380;

    // 0x18063bdc3: lea rdi, [rsi + rdx]
    rdi = v8406;

    // 0x18063bdc7: imul rdi, r12
    rdi = v8408;

    // 0x18063bde3: sub rsi, r8
    rsi = v8420;

    // 0x18063bded: sub rsi, rdx
    rsi = v8440;

    // 0x18063be01: sub rsi, r9
    rsi = v8460;

    // 0x18063be15: add rax, r11
    rax = v8259;

    // 0x18063be18: add rax, rcx
    rax = v8504;

    // 0x18063be1e: add rax, r8
    rax = v8520;

    // 0x18063be21: add rax, rdx
    rax = v8528;

    // 0x18063be24: add rax, r9
    rax = v8536;

    // 0x18063be27: add rax, r10
    rax = v8544;

    // 0x18063be3b: mov r12, r15
    r12 = v7468;

    // 0x18063be45: pop rbp
    rbp = v2057;

    // 0x1803dee5a: mov rsp, r12
    rsp = v8578;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7483;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6817;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7528;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7812;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7890;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7952;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7983;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1801f552f: mov rsi, rdx
    rsi = v8622;

    // 0x1801f5532: mov rax, rcx
    rax = v8620;

    // 0x1801f553f: mov r14, rsi
    r14 = v8740;

    // 0x1801f5542: imul r14, rdx
    r14 = t64;

    // 0x1801f5546: mov r9, r14
    r9 = v8748;

    // 0x1801f5549: shr r9, 0x20
    r9 = t65;

    // 0x1801f554d: mov rcx, r14
    rcx = v8748;

    // 0x1801f5550: shr rcx, 0x3c
    rcx = t66;

    // 0x1801f5554: shr r9, cl
    r9 = t67;

    // 0x1801f5557: mov rdi, r8
    rdi = v8612;

    // 0x1801f576c: pop rbx
    rbx = v8640;

    // 0x1801f576d: pop rdi
    rdi = v8606;

    // 0x1801f576e: pop rsi
    rsi = v8648;

    // 0x1801f576f: pop r14
    r14 = v8632;

    // 0x180390143: pop rax
    rax = v8798;

    // 0x18039025e: pop rbx
    rbx = v8813;

    // 0x18039025f: pop rax
    rax = v8890;

    // 0x1803901b4: pop rax
    rax = v9017;

    // 0x180d0fc10: mov rax, qword ptr [r12]
    rax = v9444;

    // 0x18108817f: mov rbp, rsp
    rbp = v9563;

    // 0x181088189: mov r11, qword ptr [r12 + 0x170]
    r11 = v9178;

    // 0x181088191: mov r8, qword ptr [r12 + 0x178]
    r8 = v8662;

    // 0x181088199: mov r15, qword ptr [r12 + 0x1a8]
    r15 = v9524;

    // 0x1810881bc: mov rdx, rcx
    rdx = v9600;

    // 0x1810881bf: mov r10, rcx
    r10 = v9600;

    // 0x1810881c2: xor rdx, rax
    rdx = v9602;

    // 0x1810881c9: mov rcx, rdx
    rcx = v9615;

    // 0x1810881d0: mov rdi, rdx
    rdi = v9615;

    // 0x1810881e8: mov r9, rdi
    r9 = v9653;

    // 0x1810881f5: mov rdx, r10
    rdx = v9606;

    // 0x1810881f8: mov rbx, r10
    rbx = v9606;

    // 0x1810881fb: xor rdx, rax
    rdx = v9659;

    // 0x181088202: mov rcx, rdx
    rcx = v9672;

    // 0x181088209: mov rdi, rdx
    rdi = v9672;

    // 0x18108821d: mov r10, r9
    r10 = v9657;

    // 0x181088237: mov rax, rbx
    rax = v9663;

    // 0x18108823e: xor rax, rdx
    rax = v9730;

    // 0x181088245: mov rcx, rax
    rcx = v9752;

    // 0x18108824c: mov rdi, rax
    rdi = v9752;

    // 0x181088256: mov rcx, r14
    rcx = v9644;

    // 0x181088259: sub rcx, r8
    rcx = t68;

    // 0x18108825c: mov r14, rcx
    r14 = v9783;

    // 0x18108827a: mov r13, r10
    r13 = v9719;

    // 0x181088290: or rcx, r9
    rcx = v9723;

    // 0x1810882a0: mov r9, rbx
    r9 = v9663;

    // 0x1810882a3: xor r9, rdi
    r9 = v9870;

    // 0x1810882aa: mov rcx, r9
    rcx = v9881;

    // 0x1810882b1: mov r10, r9
    r10 = v9881;

    // 0x1810882d2: lea rcx, [rax + r14]
    rcx = t69;

    // 0x1810882e5: imul rcx, rdi
    rcx = v9938;

    // 0x181088319: sub rdx, r8
    rdx = t70;

    // 0x181088320: add rax, rdx
    rax = t71;

    // 0x181088323: sub rax, rcx
    rax = t72;

    // 0x181088326: add rsi, r8
    rsi = t73;

    // 0x181088329: mov r15, r8
    r15 = v9587;

    // 0x181088333: add rsi, rcx
    rsi = t74;

    // 0x18108833a: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v9509;

    // 0x18108834c: mov r9, rcx
    r9 = v10080;

    // 0x18108834f: mov rdx, rcx
    rdx = v10080;

    // 0x181088359: mov rcx, r9
    rcx = v10095;

    // 0x181088360: mov r8, r9
    r8 = v10095;

    // 0x18108836a: add rsi, rax
    rsi = v10068;

    // 0x181088374: mov r10, r8
    r10 = v10139;

    // 0x181088381: mov rdi, rdx
    rdi = v10086;

    // 0x181088384: mov r8, rdx
    r8 = v10086;

    // 0x18108838e: mov rcx, rdi
    rcx = v10158;

    // 0x181088395: mov r9, rdi
    r9 = v10158;

    // 0x1810883a9: mov rax, r10
    rax = v10143;

    // 0x1810883c3: mov r10, r8
    r10 = v10149;

    // 0x1810883d4: mov rcx, r10
    rcx = v10238;

    // 0x1810883db: mov r9, r10
    r9 = v10238;

    // 0x1810883fd: mov r10, r8
    r10 = v10149;

    // 0x181088407: mov rcx, r10
    rcx = v10307;

    // 0x18108840e: mov r8, r12
    r8 = v9440;

    // 0x181088411: mov r12, r10
    r12 = v10307;

    // 0x181088452: mov rax, r11
    rax = v9585;

    // 0x181088455: mov r10, r11
    r10 = v9585;

    // 0x181088458: xor r10, rdi
    r10 = v10394;

    // 0x18108845f: mov rcx, r10
    rcx = v10407;

    // 0x181088466: mov r11, r10
    r11 = v10407;

    // 0x181088481: mov r10, rax
    r10 = v10396;

    // 0x181088484: xor r10, rdi
    r10 = v10447;

    // 0x18108848b: mov rcx, r10
    rcx = v10458;

    // 0x181088492: mov r12, r10
    r12 = v10458;

    // 0x1810884c4: mov r12, rax
    r12 = v10396;

    // 0x1810884ce: xor r12, rdi
    r12 = v10524;

    // 0x1810884d5: mov rcx, r12
    rcx = v10546;

    // 0x1810884dc: mov r13, r12
    r13 = v10546;

    // 0x18108851c: xor rax, rdi
    rax = v10641;

    // 0x181088523: mov rcx, rax
    rcx = v10650;

    // 0x18108852a: mov r13, rax
    r13 = v10650;

    // 0x181088559: mov rcx, rax
    rcx = v10718;

    // 0x181088576: or rax, rcx
    rax = v10772;

    // 0x181088583: imul rcx, rax
    rcx = v10781;

    // 0x18108859b: imul rax, qword ptr [r8 + 0x10]
    rax = v8876;

    // 0x1810885a7: mov rax, qword ptr [r8]
    rax = v9477;

    // 0x1810885b1: mov rax, qword ptr [r8 + 8]
    rax = v8816;

    // 0x1810885b9: mov rax, qword ptr [r8 + 0x50]
    rax = v9001;

    // 0x1810885c4: mov rax, qword ptr [r8 + 0x78]
    rax = v8779;

    // 0x1810885cc: mov rax, qword ptr [r8 + 0x80]
    rax = v8744;

    // 0x1810885d7: mov rax, qword ptr [r8 + 0xa0]
    rax = v8628;

    // 0x1810885e2: mov rax, qword ptr [r8 + 0xf0]
    rax = v9014;

    // 0x1810885ed: mov rax, qword ptr [r8 + 0x120]
    rax = v8819;

    // 0x1810885f8: mov rax, qword ptr [r8 + 0x198]
    rax = v9496;

    // 0x181088610: mov r11, qword ptr [rax + rsi]
    r11 = v3122;

    // 0x18108861e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v9589;

    // 0x181088632: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9783;

    // 0x181088636: add rdx, rcx
    rdx = t75;

    // 0x181088639: imul rdx, qword ptr [rbp - 0x18]
    rdx = v10967;

    // 0x18108863e: add rcx, qword ptr [rbp - 8]
    rcx = t76;

    // 0x181088642: sub rcx, rdx
    rcx = t77;

    // 0x181088645: add rax, r15
    rax = t78;

    // 0x181088648: add rax, rdx
    rax = t79;

    // 0x18108864f: add rax, rcx
    rax = v11003;

    // 0x18108865c: mov rcx, qword ptr [rcx + rax]
    rcx = v3122;

    // 0x181088693: mov rdi, r11
    rdi = v10942;

    // 0x1810886b4: mov rdx, rcx
    rdx = v11025;

    // 0x1810886b7: mov r8, rcx
    r8 = v11025;

    // 0x1810886c5: mov rcx, rdx
    rcx = v11141;

    // 0x1810886f7: or rsi, r13
    rsi = v11077;

    // 0x181088762: or rsi, r10
    rsi = v11385;

    // 0x18108876f: mov r12, rsi
    r12 = v11401;

    // 0x181088772: xor r12, r10
    r12 = v11408;

    // 0x181088779: mov rcx, r12
    rcx = v11419;

    // 0x181088780: mov r9, r12
    r9 = v11419;

    // 0x181088794: mov rdx, rsi
    rdx = v11401;

    // 0x181088797: xor rdx, rax
    rdx = v11448;

    // 0x18108879e: mov rcx, rdx
    rcx = v11459;

    // 0x1810887a5: mov r13, rdx
    r13 = v11459;

    // 0x1810887d7: mov r10, rsi
    r10 = v11401;

    // 0x1810887da: xor r10, rdx
    r10 = v11526;

    // 0x1810887e1: mov rcx, r10
    rcx = v11537;

    // 0x1810887e8: mov r12, r10
    r12 = v11537;

    // 0x18108880c: or rcx, rax
    rcx = v11519;

    // 0x18108881d: mov rdx, rsi
    rdx = v11401;

    // 0x181088820: xor rdx, rax
    rdx = v11609;

    // 0x181088827: mov rcx, rdx
    rcx = v11620;

    // 0x18108882e: mov r12, rdx
    r12 = v11620;

    // 0x18108885c: mov rcx, r15
    rcx = v11681;

    // 0x18108886a: mov r11, qword ptr [rbp - 0x10]
    r11 = v9783;

    // 0x18108886e: lea rax, [rbx + r11]
    rax = t80;

    // 0x181088872: imul rax, rcx
    rax = v11710;

    // 0x181088876: mov r8, qword ptr [rbp - 8]
    r8 = v10012;

    // 0x18108887a: add rbx, r8
    rbx = t81;

    // 0x18108887d: sub rbx, rax
    rbx = t82;

    // 0x181088880: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v9587;

    // 0x181088887: add r14, rdx
    r14 = t83;

    // 0x18108888a: add r14, rax
    r14 = t84;

    // 0x18108888d: mov r13, qword ptr [rbp - 0xc0]
    r13 = v10008;

    // 0x181088898: add r14, rbx
    r14 = v11744;

    // 0x1810888a5: mov rax, qword ptr [rax + r14]
    rax = v3122;

    // 0x1810888ba: imul rdi, rcx
    rdi = v11783;

    // 0x1810888d2: mov r14, qword ptr [r10 + rdi]
    r14 = v3122;

    // 0x1810888e0: mov rbx, qword ptr [rbp - 0x50]
    rbx = v9589;

    // 0x1810888f4: mov rdi, r11
    rdi = v11708;

    // 0x1810888f7: add rdi, rax
    rdi = t85;

    // 0x1810888fa: imul rdi, rcx
    rdi = v11850;

    // 0x1810888fe: add rax, r8
    rax = t86;

    // 0x181088901: sub rax, rdi
    rax = t87;

    // 0x181088904: add r10, rdx
    r10 = t88;

    // 0x181088907: add r10, rdi
    r10 = t89;

    // 0x181088918: xor rsi, rdx
    rsi = v11898;

    // 0x18108891f: mov rcx, rsi
    rcx = v11907;

    // 0x181088926: mov rdi, rsi
    rdi = v11907;

    // 0x181088930: add r10, rax
    r10 = v11886;

    // 0x18108893d: mov r11, rdi
    r11 = v11955;

    // 0x181088951: mov rsi, r14
    rsi = v11825;

    // 0x18108895b: mov rcx, rsi
    rcx = v11986;

    // 0x181088962: mov rdx, rsi
    rdx = v11986;

    // 0x181088976: mov r8, r14
    r8 = v11825;

    // 0x181088980: mov rcx, r8
    rcx = v12026;

    // 0x181088987: mov r9, r8
    r9 = v12026;

    // 0x1810889ac: imul rax, r15
    rax = v12079;

    // 0x1810889dd: mov r8, r14
    r8 = v11825;

    // 0x1810889e7: mov rcx, r8
    rcx = v12149;

    // 0x1810889ee: mov r9, r8
    r9 = v12149;

    // 0x181088a2f: mov r8, r14
    r8 = v11825;

    // 0x181088a39: mov rcx, r8
    rcx = v12252;

    // 0x181088a40: mov r9, r8
    r9 = v12252;

    // 0x181088a75: mov r9, rdi
    r9 = v12336;

    // 0x181088a82: mov r8, r14
    r8 = v11825;

    // 0x181088a8c: mov rcx, r8
    rcx = v12351;

    // 0x181088a93: mov r11, r8
    r11 = v12351;

    // 0x181088ab5: mov rcx, r11
    rcx = v12409;

    // 0x181088ad2: mov r8, qword ptr [rbp - 0x48]
    r8 = v9663;

    // 0x181088ad6: xor r8, rsi
    r8 = v12447;

    // 0x181088add: mov rcx, r8
    rcx = v12458;

    // 0x181088ae4: mov rdi, r8
    rdi = v12458;

    // 0x181088b01: add r14, rax
    r14 = v12087;

    // 0x181088b04: mov rax, rdi
    rax = v12498;

    // 0x181088b21: mov rdx, qword ptr [rbp - 0x90]
    rdx = v10396;

    // 0x181088b28: mov rdi, rdx
    rdi = v12550;

    // 0x181088b2b: xor rdi, rsi
    rdi = v12548;

    // 0x181088b32: mov rcx, rdi
    rcx = v12561;

    // 0x181088b39: mov rax, rdi
    rax = v12561;

    // 0x181088b4d: mov r9, rdx
    r9 = v12550;

    // 0x181088b50: xor r9, r8
    r9 = v12590;

    // 0x181088b57: mov rcx, r9
    rcx = v12601;

    // 0x181088b5e: mov r11, r9
    r11 = v12601;

    // 0x181088b82: lea r8, [r14 + r12]
    r8 = v12520;

    // 0x181088bb6: mov r9, rdx
    r9 = v12550;

    // 0x181088bb9: xor r9, rdi
    r9 = v12716;

    // 0x181088bc0: mov rcx, r9
    rcx = v12727;

    // 0x181088bc7: mov r11, r9
    r11 = v12727;

    // 0x181088bfb: mov r11, rdx
    r11 = v12550;

    // 0x181088bfe: xor r11, r9
    r11 = v12800;

    // 0x181088c05: mov rcx, r11
    rcx = v12811;

    // 0x181088c0c: mov r15, r11
    r15 = v12811;

    // 0x181088c37: mov rcx, qword ptr [rcx + r10]
    rcx = v3122;

    // 0x181088c4b: mov r10, rcx
    r10 = v12894;

    // 0x181088c58: mov r9, rdx
    r9 = v12550;

    // 0x181088c5b: xor r9, rdi
    r9 = v12903;

    // 0x181088c62: mov rcx, r9
    rcx = v12914;

    // 0x181088c69: mov r11, r9
    r11 = v12914;

    // 0x181088c84: mov rcx, r11
    rcx = v12954;

    // 0x181088c8a: sub rcx, r12
    rcx = v12974;

    // 0x181088c8d: sub rcx, rsi
    rcx = v12982;

    // 0x181088ca1: mov r15, r10
    r15 = v12901;

    // 0x181088cba: mov r11, qword ptr [rbp - 0x60]
    r11 = v10381;

    // 0x181088ccb: mov r9, qword ptr [rbp - 0xb8]
    r9 = v10149;

    // 0x181088cd9: mov rcx, r9
    rcx = v13064;

    // 0x181088ce0: mov r10, r9
    r10 = v13064;

    // 0x181088cf9: mov rdi, r10
    rdi = v13104;

    // 0x181088cff: sub rdi, r12
    rdi = v13124;

    // 0x181088d02: sub rdi, rsi
    rdi = v13132;

    // 0x181088d05: sub rdi, rax
    rdi = v13140;

    // 0x181088d12: xor rdx, r9
    rdx = v13156;

    // 0x181088d19: mov rcx, rdx
    rcx = v13165;

    // 0x181088d20: mov rbx, rdx
    rbx = v13165;

    // 0x181088d46: mov rdi, rbx
    rdi = v13215;

    // 0x181088d4c: sub rdi, r12
    rdi = v13235;

    // 0x181088d57: sub rdi, rsi
    rdi = v13243;

    // 0x181088d5a: sub rdi, rax
    rdi = v13266;

    // 0x181088d5d: sub rdi, rcx
    rdi = v13274;

    // 0x181088d74: add r8, rsi
    r8 = v13300;

    // 0x181088d77: add r8, rax
    r8 = v13308;

    // 0x181088d7a: add r8, rcx
    r8 = v13316;

    // 0x181088d8a: mov rax, qword ptr [rbp - 0xa0]
    rax = v10718;

    // 0x181088d95: add rcx, rdx
    rcx = v13334;

    // 0x181088d9c: mov rcx, qword ptr [rbp - 0x98]
    rcx = v10942;

    // 0x181088da3: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10836;

    // 0x181088da7: sub rdx, rcx
    rdx = t90;

    // 0x181088daa: mov r14, r15
    r14 = v13012;

    // 0x181088dad: or r14, qword ptr [rbp - 8]
    r14 = v12656;

    // 0x181088db1: or r14, rax
    r14 = v13342;

    // 0x181088db4: or r14, r11
    r14 = v13046;

    // 0x181088db7: mov r10, r14
    r10 = v13395;

    // 0x181088dba: or r10, qword ptr [rbp - 0x18]
    r10 = v9944;

    // 0x181088dbe: or r10, qword ptr [rbp - 0x10]
    r10 = v13404;

    // 0x181088dc2: mov rax, rdx
    rax = v13371;

    // 0x181088dc5: imul rax, r10
    rax = v13418;

    // 0x181088dc9: add rax, rcx
    rax = t91;

    // 0x181088dd0: mov r13, qword ptr [rbp - 0x28]
    r13 = v12870;

    // 0x181088dfc: mov rdi, r13
    rdi = v13443;

    // 0x181088e03: mov rdx, r13
    rdx = v13443;

    // 0x181088e49: mov r12, r13
    r12 = v13443;

    // 0x181088ea8: mov rax, qword ptr [rbp - 0x68]
    rax = v10862;

    // 0x181088eaf: mov r11, qword ptr [rbp - 0x88]
    r11 = v11681;

    // 0x181088eb6: mov rdx, r11
    rdx = v13803;

    // 0x181088eb9: or rdx, r10
    rdx = v13805;

    // 0x181088ebc: imul rax, rdx
    rax = v13795;

    // 0x181088ec7: mov r15, qword ptr [rbp - 0x100]
    r15 = v11025;

    // 0x181088ed1: mov rcx, qword ptr [rbp - 0x98]
    rcx = v10942;

    // 0x181088efc: mov rdi, qword ptr [rbp - 0x120]
    rdi = v11141;

    // 0x181088f07: mov r12, rdi
    r12 = v13912;

    // 0x181088f0a: mov r9, qword ptr [rbp - 0x110]
    r9 = v11097;

    // 0x181088f1c: or r8, rcx
    r8 = v13944;

    // 0x181088f21: mov rcx, r9
    rcx = v13924;

    // 0x181088f2e: mov r9, rcx
    r9 = v13983;

    // 0x181088f6b: or r8, rcx
    r8 = v14109;

    // 0x181088f78: mov rdi, qword ptr [rbp - 0x70]
    rdi = v10888;

    // 0x181088f7c: imul rax, rdi
    rax = t92;

    // 0x181088f80: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v11825;

    // 0x181088f87: sub rax, rsi
    rax = t93;

    // 0x181088f8a: mov rcx, r11
    rcx = v13803;

    // 0x181088f8d: imul rcx, rax
    rcx = v14133;

    // 0x181088f91: sub rdi, rsi
    rdi = t94;

    // 0x181088f94: add rsi, rcx
    rsi = t95;

    // 0x181088f97: sub rdi, rcx
    rdi = t96;

    // 0x181088f9a: sub rax, rcx
    rax = t97;

    // 0x181088f9d: mov rcx, rdi
    rcx = v14163;

    // 0x181088fa5: add rsi, rcx
    rsi = v14155;

    // 0x181088fa8: sub rax, rcx
    rax = v14171;

    // 0x181088fab: sub rdi, rcx
    rdi = v14163;

    // 0x181088fae: mov rbx, qword ptr [rbp - 0x18]
    rbx = v9944;

    // 0x181088fb2: imul rax, rbx
    rax = v14193;

    // 0x181088fb6: add rsi, rax
    rsi = t98;

    // 0x181088fb9: sub rdi, rax
    rdi = t99;

    // 0x181088fc0: add rdi, rsi
    rdi = v14215;

    // 0x181088fc7: mov rax, qword ptr [rbp - 0x78]
    rax = v10875;

    // 0x181088fcb: sub rax, r8
    rax = v14254;

    // 0x181088fce: imul rax, rdx
    rax = v14256;

    // 0x181088fd2: add rax, r8
    rax = v14264;

    // 0x181088fd9: mov rsi, r15
    rsi = v13837;

    // 0x181088fdc: sub rsi, r8
    rsi = v14287;

    // 0x181088fdf: imul rsi, r11
    rsi = v14289;

    // 0x181088fe3: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10901;

    // 0x181088fe7: sub rcx, r8
    rcx = v14301;

    // 0x181088fea: sub rcx, rsi
    rcx = t100;

    // 0x181088fed: imul rcx, r10
    rcx = v14311;

    // 0x181088ff1: add rcx, rsi
    rcx = t101;

    // 0x181088ff4: add rcx, r8
    rcx = v14323;

    // 0x181088ffb: mov rax, qword ptr [rbp - 0x20]
    rax = v10914;

    // 0x181088fff: mov rcx, qword ptr [rbp - 0x28]
    rcx = v12870;

    // 0x181089003: sub rax, rcx
    rax = t102;

    // 0x181089006: imul rax, rdx
    rax = v14354;

    // 0x18108900a: add rax, rcx
    rax = t103;

    // 0x181089011: mov rsi, qword ptr [rbp - 0x90]
    rsi = v10396;

    // 0x181089018: mov r11, rsi
    r11 = v14385;

    // 0x18108901b: mov rax, qword ptr [rbp - 0xf8]
    rax = v11768;

    // 0x181089025: imul r11, rdx
    r11 = v14391;

    // 0x18108902c: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v12114;

    // 0x18108903a: mov r12, qword ptr [rbp - 0xe8]
    r12 = v12212;

    // 0x181089041: or r12, rbx
    r12 = v14420;

    // 0x181089055: mov r10, qword ptr [rbp - 0xa8]
    r10 = v9587;

    // 0x18108905c: add rax, r10
    rax = t104;

    // 0x181089069: mov r9, rsi
    r9 = v14385;

    // 0x18108906c: xor r9, r8
    r9 = v14455;

    // 0x181089073: mov rcx, r9
    rcx = v14466;

    // 0x18108907a: mov rdi, r9
    rdi = v14466;

    // 0x18108908e: add rdx, rax
    rdx = t105;

    // 0x1810890a2: xor rsi, rax
    rsi = v14516;

    // 0x1810890a9: mov rcx, rsi
    rcx = v14525;

    // 0x1810890b0: mov r8, rsi
    r8 = v14525;

    // 0x1810890e8: imul rdi, r12
    rdi = v14591;

    // 0x1810890f6: imul rcx, r12
    rcx = v14597;

    // 0x1810890fa: add rdx, rcx
    rdx = t106;

    // 0x181089102: sub rcx, rdx
    rcx = v14599;

    // 0x18108910a: mov rsi, r10
    rsi = v14445;

    // 0x18108910d: and r10d, eax
    r10 = t107;

    // 0x181089110: lea r14d, [r8 + rsi]
    r14 = t108;

    // 0x181089114: and r14d, eax
    r14 = t109;

    // 0x181089117: mov r15, rsi
    r15 = v14625;

    // 0x18108911a: shr r15, 0x1e
    r15 = t110;

    // 0x18108911e: mov ebx, r15d
    rbx = t111;

    // 0x181089121: and ebx, eax
    rbx = t112;

    // 0x181089123: mov r9, r8
    r9 = v14583;

    // 0x181089130: seta r13b
    r13 = t113;

    // 0x181089134: add r9d, r13d
    r9 = t114;

    // 0x181089137: add r15d, r9d
    r15 = t115;

    // 0x18108913a: and eax, r15d
    rax = t116;

    // 0x18108913d: shl r15, 0x1e
    r15 = t117;

    // 0x181089141: or r14, r15
    r14 = t118;

    // 0x181089144: shr rsi, 0x3c
    rsi = t119;

    // 0x18108914c: add r8b, sil
    r8 = t120;

    // 0x181089151: mov rax, qword ptr [rbp - 0x138]
    rax = v10320;

    // 0x181089158: mov rsi, qword ptr [rbp - 0x30]
    rsi = v13348;

    // 0x18108915f: mov rsi, qword ptr [rbp - 0x58]
    rsi = v13424;

    // 0x181089167: mov rsi, qword ptr [rbp - 0x140]
    rsi = v10808;

    // 0x181089172: mov rsi, qword ptr [rbp - 0x68]
    rsi = v13818;

    // 0x18108917a: mov rsi, qword ptr [rbp - 0x78]
    rsi = v14268;

    // 0x181089185: mov rsi, qword ptr [rbp - 0x70]
    rsi = v14235;

    // 0x181089190: mov rsi, qword ptr [rbp - 0x80]
    rsi = v14331;

    // 0x18108919b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v14366;

    // 0x1810891ad: mov r11, rax
    r11 = v14762;

    // 0x1810891b0: seta al
    rax = t121;

    // 0x1810891ba: sete bl
    rbx = t122;

    // 0x1810891bd: and r13b, bl
    r13 = t123;

    // 0x1810891c0: or r13b, al
    r13 = t124;

    // 0x1810891c3: add r13b, r8b
    r13 = t125;

    // 0x1810891d0: and rax, r14
    rax = t126;

    // 0x1810891d3: movzx esi, r13b
    rsi = t127;

    // 0x1810891d7: shl rsi, 0x3c
    rsi = t128;

    // 0x1810891db: or rax, rsi
    rax = t129;

    // 0x1810891e8: add rax, rsi
    rax = t130;

    // 0x1810891eb: add rax, rcx
    rax = t131;

    // 0x1810891ee: mov r14, qword ptr [rbp - 0xc8]
    r14 = v12901;

    // 0x1810891f9: mov r8, rcx
    r8 = v14615;

    // 0x1810891fc: sub r8, rax
    r8 = v14965;

    // 0x181089213: mov r13, qword ptr [rbp - 0x60]
    r13 = v13046;

    // 0x18108921b: sub rcx, rax
    rcx = v14985;

    // 0x18108921e: sub rcx, r9
    rcx = v14999;

    // 0x181089224: add rdx, rdi
    rdx = v14593;

    // 0x181089227: add rdx, rax
    rdx = v15023;

    // 0x18108922a: add rdx, r9
    rdx = v15031;

    // 0x18108923a: mov r9, qword ptr [rbp - 0xa0]
    r9 = v10718;

    // 0x181089245: add rax, rcx
    rax = v15049;

    // 0x18108924f: mov r15, qword ptr [rbp - 0x150]
    r15 = v10849;

    // 0x181089256: mov r10, qword ptr [rbp - 0xb0]
    r10 = v10823;

    // 0x181089261: mov rax, qword ptr [rbp - 0xe0]
    rax = v12954;

    // 0x181089282: imul rsi, r12
    rsi = v15108;

    // 0x181089296: mov rbx, qword ptr [rbp - 8]
    rbx = v12656;

    // 0x18108929e: sub rsi, rax
    rsi = v15110;

    // 0x1810892a8: mov rdi, rsi
    rdi = v15138;

    // 0x1810892ab: sub rdi, rdx
    rdi = v15158;

    // 0x1810892c6: sub rsi, rdx
    rsi = v15178;

    // 0x1810892c9: sub rsi, r8
    rsi = v15190;

    // 0x1810892e3: imul rsi, r12
    rsi = v15216;

    // 0x1810892e7: add rax, rsi
    rax = v15218;

    // 0x1810892ea: add rax, rdx
    rax = v15222;

    // 0x1810892ed: add rax, r8
    rax = v15230;

    // 0x181089301: add rdx, rdi
    rdx = v15248;

    // 0x181089315: imul rax, r12
    rax = v15279;

    // 0x181089323: imul rdx, r12
    rdx = v15285;

    // 0x181089327: mov rdi, qword ptr [rbp - 0x40]
    rdi = v13215;

    // 0x181089342: sub rdi, rcx
    rdi = v15311;

    // 0x181089352: add rcx, rax
    rcx = v15281;

    // 0x181089366: mov r12, r9
    r12 = v15057;

    // 0x181089369: add rax, rdx
    rax = v15351;

    // 0x181089373: mov rcx, qword ptr [rbp - 0x130]
    rcx = v11955;

    // 0x18108937a: mov rdx, qword ptr [rbp - 0x128]
    rdx = v12409;

    // 0x181089391: mov rsi, qword ptr [rbp - 0x10]
    rsi = v12380;

    // 0x181089399: add rax, rcx
    rax = v15384;

    // 0x18108939c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v12498;

    // 0x1810893b0: mov r9, qword ptr [rbp - 0x18]
    r9 = v9944;

    // 0x1810893b8: mov rdx, qword ptr [rbp - 0x38]
    rdx = v13104;

    // 0x1810893bf: sub rdx, rcx
    rdx = v15448;

    // 0x1810893c2: mov rdi, rdx
    rdi = v15456;

    // 0x1810893d5: add rax, rcx
    rax = v15476;

    // 0x1810893e9: add rcx, rdx
    rcx = v15494;

    // 0x1810893fd: mov rcx, qword ptr [rbp - 0x88]
    rcx = v11681;

    // 0x181089404: imul rdx, rcx
    rdx = v15525;

    // 0x181089423: imul rcx, rsi
    rcx = v15547;

    // 0x181089427: sub rdx, rax
    rdx = v15529;

    // 0x181089431: sub rdx, rsi
    rdx = v15553;

    // 0x181089445: sub rdx, rdi
    rdx = v15573;

    // 0x181089459: sub rdx, r8
    rdx = v15595;

    // 0x18108946d: sub rdx, r9
    rdx = v15617;

    // 0x181089484: add rcx, rax
    rcx = v15661;

    // 0x181089487: add rcx, rsi
    rcx = v15669;

    // 0x18108948a: add rcx, rdi
    rcx = v15677;

    // 0x18108948d: add rcx, r8
    rcx = v15685;

    // 0x181089490: add rcx, r9
    rcx = v15693;

    // 0x181089493: add rcx, r10
    rcx = v15701;

    // 0x1810894a7: mov r12, r11
    r12 = v14879;

    // 0x1810894b1: pop rbp
    rbp = v8662;

    // 0x180b9e106: mov rbp, rsp
    rbp = v15750;

    // 0x180b9e110: mov rax, qword ptr [r12]
    rax = v14764;

    // 0x180b9e11b: mov rax, qword ptr [r12 + 0x10]
    rax = v14790;

    // 0x180b9e124: mov rax, qword ptr [r12 + 0x38]
    rax = v8612;

    // 0x180b9e130: mov rax, qword ptr [r12 + 0x50]
    rax = v9001;

    // 0x180b9e13c: mov rcx, qword ptr [r12 + 0x178]
    rcx = v8662;

    // 0x180b9e144: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v15506;

    // 0x180b9e175: mov rsi, rcx
    rsi = v15824;

    // 0x180b9e178: mov r11, rcx
    r11 = v15824;

    // 0x180b9e182: sub rsi, rbx
    rsi = t132;

    // 0x180b9e196: add rax, rsi
    rax = t133;

    // 0x180b9e1a3: add rcx, rax
    rcx = t134;

    // 0x180b9e1a6: mov rax, qword ptr [r12 + 0x80]
    rax = v14816;

    // 0x180b9e1b5: imul rcx, r15
    rcx = v15916;

    // 0x180b9e1b9: mov rax, qword ptr [r12 + 0xa0]
    rax = v14829;

    // 0x180b9e1c8: mov rax, qword ptr [r12 + 0xb8]
    rax = v8822;

    // 0x180b9e1d4: mov r9, qword ptr [r12 + 0xf8]
    r9 = v8642;

    // 0x180b9e1dc: mov rdx, qword ptr [r12 + 0x120]
    rdx = v14855;

    // 0x180b9e209: mov rax, qword ptr [r12 + 0x170]
    rax = v14403;

    // 0x180b9e218: mov rax, qword ptr [r12 + 0x198]
    rax = v15063;

    // 0x180b9e227: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v15260;

    // 0x180b9e236: mov rax, qword ptr [r12 + 0x1a8]
    rax = v15365;

    // 0x180b9e253: mov rdi, rcx
    rdi = v16060;

    // 0x180b9e256: mov r8, rcx
    r8 = v16060;

    // 0x180b9e259: xor rdi, rdx
    rdi = v16062;

    // 0x180b9e260: mov rcx, rdi
    rcx = v16075;

    // 0x180b9e267: mov rsi, rdi
    rsi = v16075;

    // 0x180b9e27e: mov rdi, r8
    rdi = v16066;

    // 0x180b9e281: mov r10, r8
    r10 = v16066;

    // 0x180b9e284: xor rdi, rax
    rdi = v16111;

    // 0x180b9e28b: mov rcx, rdi
    rcx = v16124;

    // 0x180b9e292: mov r8, rdi
    r8 = v16124;

    // 0x180b9e2b7: mov r13, r8
    r13 = v16182;

    // 0x180b9e2dc: mov r8, r10
    r8 = v16115;

    // 0x180b9e2df: mov rax, r10
    rax = v16115;

    // 0x180b9e2e6: xor r8, rsi
    r8 = v16221;

    // 0x180b9e2ed: mov rcx, r8
    rcx = v16245;

    // 0x180b9e2f4: mov r10, r8
    r10 = v16245;

    // 0x180b9e308: mov rdi, r13
    rdi = v16193;

    // 0x180b9e325: mov r13, rsi
    r13 = v16322;

    // 0x180b9e339: xor rax, rsi
    rax = v16337;

    // 0x180b9e340: mov rcx, rax
    rcx = v16346;

    // 0x180b9e347: mov r10, rax
    r10 = v16346;

    // 0x180b9e383: mov rcx, r13
    rcx = v16425;

    // 0x180b9e386: imul rcx, rdx
    rcx = v16166;

    // 0x180b9e3ba: imul r8, r13
    r8 = v16457;

    // 0x180b9e3d5: sub rbx, r11
    rbx = t135;

    // 0x180b9e3d8: mov rsi, rbx
    rsi = v16514;

    // 0x180b9e3db: sub rsi, rdx
    rsi = t136;

    // 0x180b9e3e8: add r8, rsi
    r8 = t137;

    // 0x180b9e3eb: add rdx, qword ptr [rbp - 0x10]
    rdx = t138;

    // 0x180b9e3f9: add rsi, rdx
    rsi = t139;

    // 0x180b9e3fc: imul r8, r13
    r8 = v16534;

    // 0x180b9e404: add rsi, r8
    rsi = t140;

    // 0x180b9e40b: imul rcx, r15
    rcx = v16465;

    // 0x180b9e417: imul rax, r15
    rax = v16495;

    // 0x180b9e41f: imul rsi, r15
    rsi = v16575;

    // 0x180b9e434: mov rsi, rbx
    rsi = v16514;

    // 0x180b9e43b: sub rsi, rdx
    rsi = t141;

    // 0x180b9e448: add rax, rsi
    rax = t142;

    // 0x180b9e44b: mov rsi, rcx
    rsi = v16606;

    // 0x180b9e465: mov r8, r11
    r8 = v16600;

    // 0x180b9e468: sub r8, rcx
    r8 = v16693;

    // 0x180b9e48c: or r11, r8
    r11 = v16717;

    // 0x180b9e499: mov r8, r11
    r8 = v16771;

    // 0x180b9e49c: xor r8, rsi
    r8 = v16778;

    // 0x180b9e4a3: mov rcx, r8
    rcx = v16789;

    // 0x180b9e4aa: mov rdi, r8
    rdi = v16789;

    // 0x180b9e4c1: mov r10, r11
    r10 = v16771;

    // 0x180b9e4c4: xor r10, r8
    r10 = v16825;

    // 0x180b9e4cb: mov rcx, r10
    rcx = v16836;

    // 0x180b9e4d2: mov r15, r10
    r15 = v16836;

    // 0x180b9e4ea: mov r9, rdi
    r9 = v16865;

    // 0x180b9e512: mov r8, r11
    r8 = v16771;

    // 0x180b9e51c: xor r8, rsi
    r8 = v16917;

    // 0x180b9e523: mov rcx, r8
    rcx = v16939;

    // 0x180b9e52a: mov r10, r8
    r10 = v16939;

    // 0x180b9e53b: mov r15, r9
    r15 = v16887;

    // 0x180b9e558: mov r9, rsi
    r9 = v17016;

    // 0x180b9e56c: mov r8, r11
    r8 = v16771;

    // 0x180b9e56f: xor r8, rsi
    r8 = v17031;

    // 0x180b9e576: mov rcx, r8
    rcx = v17042;

    // 0x180b9e57d: mov r10, r8
    r10 = v17042;

    // 0x180b9e5af: mov r10, qword ptr [rbp - 0x10]
    r10 = v15878;

    // 0x180b9e5b3: add rdx, r10
    rdx = t143;

    // 0x180b9e5c0: add rsi, rdx
    rsi = t144;

    // 0x180b9e5c3: mov rdi, r9
    rdi = v17082;

    // 0x180b9e5cf: imul rax, rdi
    rax = v16655;

    // 0x180b9e5d3: add rsi, rax
    rsi = t145;

    // 0x180b9e5e0: mov r11, r14
    r11 = v15826;

    // 0x180b9e5e6: mov rdx, rbx
    rdx = v16514;

    // 0x180b9e5e9: sub rdx, rax
    rdx = t146;

    // 0x180b9e5f6: add r8, rdx
    r8 = t147;

    // 0x180b9e5f9: add rax, r10
    rax = t148;

    // 0x180b9e5fc: mov rbx, r10
    rbx = v17124;

    // 0x180b9e609: add rcx, rax
    rcx = t149;

    // 0x180b9e60c: imul r8, rdi
    r8 = v17206;

    // 0x180b9e610: add rcx, r8
    rcx = t150;

    // 0x180b9e613: mov r8, rcx
    r8 = v17238;

    // 0x180b9e616: mov r15, qword ptr [rbp - 0x40]
    r15 = v15859;

    // 0x180b9e61a: imul rsi, r15
    rsi = v17175;

    // 0x180b9e622: mov r13, qword ptr [rsi + rax]
    r13 = v16606;

    // 0x180b9e630: mov rax, r13
    rax = v17256;

    // 0x180b9e636: add rax, rax
    rax = v17262;

    // 0x180b9e639: add rdx, r13
    rdx = v17258;

    // 0x180b9e63c: mov rsi, rdx
    rsi = v17277;

    // 0x180b9e63f: sub rdx, rax
    rdx = v17277;

    // 0x180b9e642: imul r8, r15
    r8 = v17246;

    // 0x180b9e64a: mov r10, r13
    r10 = v17256;

    // 0x180b9e65d: mov r14, r13
    r14 = v17256;

    // 0x180b9e664: mov r9, r13
    r9 = v17256;

    // 0x180b9e6b5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v16514;

    // 0x180b9e6b9: mov r8, rcx
    r8 = v17465;

    // 0x180b9e6bc: sub r8, rdx
    r8 = t151;

    // 0x180b9e6c9: add r12, r8
    r12 = t152;

    // 0x180b9e6cc: add rdx, rbx
    rdx = t153;

    // 0x180b9e6d9: add rax, rdx
    rax = t154;

    // 0x180b9e6dc: imul r12, rdi
    r12 = v17479;

    // 0x180b9e6e0: add rax, r12
    rax = t155;

    // 0x180b9e6e3: mov rsi, rax
    rsi = v17509;

    // 0x180b9e6f3: add rdx, rdx
    rdx = v17521;

    // 0x180b9e700: add r12, r13
    r12 = v17536;

    // 0x180b9e703: mov rax, r12
    rax = v17538;

    // 0x180b9e706: sub r12, rdx
    r12 = v17538;

    // 0x180b9e709: imul rsi, r15
    rsi = v17517;

    // 0x180b9e753: mov r8, r11
    r8 = v17185;

    // 0x180b9e760: mov rdx, rcx
    rdx = v17465;

    // 0x180b9e763: sub rdx, rax
    rdx = t156;

    // 0x180b9e770: add r12, rdx
    r12 = t157;

    // 0x180b9e773: add rax, rbx
    rax = t158;

    // 0x180b9e780: add rdx, rax
    rdx = t159;

    // 0x180b9e783: imul r12, rdi
    r12 = v17697;

    // 0x180b9e787: add rdx, r12
    rdx = t160;

    // 0x180b9e78a: mov rsi, rdx
    rsi = v17727;

    // 0x180b9e79a: add rax, rax
    rax = v17739;

    // 0x180b9e7a7: add rdx, r13
    rdx = v17754;

    // 0x180b9e7aa: mov r12, rdx
    r12 = v17756;

    // 0x180b9e7ad: sub rdx, rax
    rdx = v17756;

    // 0x180b9e7b0: imul rsi, r15
    rsi = v17735;

    // 0x180b9e7bb: mov r11, r15
    r11 = v17248;

    // 0x180b9e801: sub rcx, rax
    rcx = t161;

    // 0x180b9e80e: add rdx, rcx
    rdx = t162;

    // 0x180b9e811: imul rdx, rdi
    rdx = v17891;

    // 0x180b9e815: add rax, rbx
    rax = t163;

    // 0x180b9e822: add rsi, rax
    rsi = t164;

    // 0x180b9e825: add rsi, rdx
    rsi = t165;

    // 0x180b9e832: mov rdx, r13
    rdx = v17256;

    // 0x180b9e838: add rdx, rdx
    rdx = v17933;

    // 0x180b9e83b: add r13, rax
    r13 = v17929;

    // 0x180b9e83e: mov rdi, r13
    rdi = v17948;

    // 0x180b9e841: sub r13, rdx
    r13 = v17948;

    // 0x180b9e84a: imul rsi, r11
    rsi = v17921;

    // 0x180b9e878: mov r11, r14
    r11 = v18050;

    // 0x180b9e87b: mov r8, qword ptr [rbp - 0xa8]
    r8 = v16021;

    // 0x180b9e882: mov rdx, r8
    rdx = v18060;

    // 0x180b9e896: mov rcx, rdx
    rcx = v18073;

    // 0x180b9e89d: mov rax, rdx
    rax = v18073;

    // 0x180b9e8bf: mov rdi, r8
    rdi = v18060;

    // 0x180b9e8c2: mov r14, r8
    r14 = v18060;

    // 0x180b9e8cc: mov rcx, rdi
    rcx = v18140;

    // 0x180b9e8d3: mov r8, rdi
    r8 = v18140;

    // 0x180b9e8e7: mov rbx, r14
    rbx = v18131;

    // 0x180b9e8ea: mov r12, r14
    r12 = v18131;

    // 0x180b9e8f4: mov rcx, rbx
    rcx = v18182;

    // 0x180b9e8fb: mov r14, rbx
    r14 = v18182;

    // 0x180b9e905: mov rcx, r8
    rcx = v18162;

    // 0x180b9e953: mov rbx, r12
    rbx = v18173;

    // 0x180b9e95d: mov rcx, rbx
    rcx = v18310;

    // 0x180b9e964: mov r14, rbx
    r14 = v18310;

    // 0x180b9e99b: mov r14, r12
    r14 = v18173;

    // 0x180b9e9a5: mov rcx, r14
    rcx = v18397;

    // 0x180b9e9ac: mov r12, r14
    r12 = v18397;

    // 0x180b9e9fb: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v16008;

    // 0x180b9ea02: mov rdi, rdx
    rdi = v18519;

    // 0x180b9ea05: xor rdi, rax
    rdi = v18517;

    // 0x180b9ea0c: mov rcx, rdi
    rcx = v18530;

    // 0x180b9ea13: mov r9, rdi
    r9 = v18530;

    // 0x180b9ea2e: mov rbx, rdx
    rbx = v18519;

    // 0x180b9ea31: xor rbx, rdi
    rbx = v18570;

    // 0x180b9ea38: mov rcx, rbx
    rcx = v18581;

    // 0x180b9ea3f: mov rax, rbx
    rax = v18581;

    // 0x180b9ea5d: mov rbx, rdx
    rbx = v18519;

    // 0x180b9ea60: xor rbx, rdi
    rbx = v18628;

    // 0x180b9ea67: mov rcx, rbx
    rcx = v18639;

    // 0x180b9ea6e: mov r14, rbx
    r14 = v18639;

    // 0x180b9eabb: mov rbx, rdx
    rbx = v18519;

    // 0x180b9eabe: mov rsi, rdx
    rsi = v18519;

    // 0x180b9eac1: xor rbx, rdi
    rbx = v18744;

    // 0x180b9eac8: mov rcx, rbx
    rcx = v18757;

    // 0x180b9eacf: mov r14, rbx
    r14 = v18757;

    // 0x180b9eaff: mov rbx, rsi
    rbx = v18748;

    // 0x180b9eb02: xor rbx, rdi
    rbx = v18823;

    // 0x180b9eb09: mov rcx, rbx
    rcx = v18834;

    // 0x180b9eb10: mov r14, rbx
    r14 = v18834;

    // 0x180b9eb1c: mov rsi, rdx
    rsi = v18863;

    // 0x180b9eb34: mov rax, r14
    rax = v18894;

    // 0x180b9eb37: sub rax, r8
    rax = v18912;

    // 0x180b9eb51: mov r12, qword ptr [rbp - 0xb0]
    r12 = v16047;

    // 0x180b9eb58: mov r9, r12
    r9 = v18934;

    // 0x180b9eb62: mov rcx, r9
    rcx = v18945;

    // 0x180b9eb69: mov rdx, r9
    rdx = v18945;

    // 0x180b9eb7d: mov rax, r12
    rax = v18934;

    // 0x180b9eb80: mov r13, r12
    r13 = v18934;

    // 0x180b9eb8a: mov rcx, rax
    rcx = v18987;

    // 0x180b9eb91: mov r12, rax
    r12 = v18987;

    // 0x180b9ebc3: mov r9, r13
    r9 = v18978;

    // 0x180b9ebcd: mov rcx, r9
    rcx = v19065;

    // 0x180b9ebd4: mov r14, r9
    r14 = v19065;

    // 0x180b9ec0c: mov r9, r13
    r9 = v18978;

    // 0x180b9ec16: mov rcx, r9
    rcx = v19152;

    // 0x180b9ec1d: mov r14, r9
    r14 = v19152;

    // 0x180b9ec2b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v17295;

    // 0x180b9ec2f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v17438;

    // 0x180b9ec53: mov r9, rcx
    r9 = v19233;

    // 0x180b9ec60: mov rsi, r13
    rsi = v18978;

    // 0x180b9ec6a: mov rcx, rsi
    rcx = v19248;

    // 0x180b9ec71: mov r14, rsi
    r14 = v19248;

    // 0x180b9ec93: add rbx, r8
    rbx = v18724;

    // 0x180b9ec96: mov rax, r14
    rax = v19306;

    // 0x180b9ec99: sub rax, rbx
    rax = v19332;

    // 0x180b9ecad: add rdx, rbx
    rdx = v19324;

    // 0x180b9ecba: mov r9, qword ptr [rbp - 0x28]
    r9 = v15954;

    // 0x180b9ecbe: mov rdi, r9
    rdi = v19366;

    // 0x180b9ecc1: xor rdi, rsi
    rdi = t166;

    // 0x180b9ecc4: imul rdi, rsi
    rdi = t167;

    // 0x180b9ecc8: mov rcx, rdi
    rcx = v19377;

    // 0x180b9eccb: shr rcx, 0x3c
    rcx = t168;

    // 0x180b9eccf: mov rax, rdi
    rax = v19377;

    // 0x180b9ecd2: shr rax, 0x20
    rax = t169;

    // 0x180b9ecd6: shr rax, cl
    rax = t170;

    // 0x180b9ecd9: xor rax, rdi
    rax = t171;

    // 0x180b9ece6: mov r8, r9
    r8 = v19366;

    // 0x180b9ece9: xor r8, rdi
    r8 = t172;

    // 0x180b9ecec: imul r8, rdi
    r8 = t173;

    // 0x180b9ecf0: mov rcx, r8
    rcx = v19424;

    // 0x180b9ecf3: shr rcx, 0x3c
    rcx = t174;

    // 0x180b9ecf7: mov rbx, r8
    rbx = v19424;

    // 0x180b9ecfa: shr rbx, 0x20
    rbx = t175;

    // 0x180b9ecfe: shr rbx, cl
    rbx = t176;

    // 0x180b9ed01: imul rax, rsi
    rax = t177;

    // 0x180b9ed05: xor rbx, r8
    rbx = t178;

    // 0x180b9ed08: imul rbx, rdi
    rbx = t179;

    // 0x180b9ed0c: mov rcx, qword ptr [rbp - 0x98]
    rcx = v17185;

    // 0x180b9ed24: sub rsi, rdx
    rsi = v19488;

    // 0x180b9ed27: imul rsi, rcx
    rsi = v19490;

    // 0x180b9ed2b: xor rbx, rax
    rbx = t180;

    // 0x180b9ed3b: sete r13b
    r13 = t181;

    // 0x180b9ed4d: mov r8, r9
    r8 = v19366;

    // 0x180b9ed50: xor r8, rdi
    r8 = t182;

    // 0x180b9ed53: imul r8, rdi
    r8 = t183;

    // 0x180b9ed57: mov rcx, r8
    rcx = v19536;

    // 0x180b9ed5a: shr rcx, 0x3c
    rcx = t184;

    // 0x180b9ed5e: mov r14, r8
    r14 = v19536;

    // 0x180b9ed61: shr r14, 0x20
    r14 = t185;

    // 0x180b9ed65: shr r14, cl
    r14 = t186;

    // 0x180b9ed68: mov rcx, qword ptr [rbp - 0x50]
    rcx = v17556;

    // 0x180b9ed6c: mov r12, qword ptr [rbp - 0x48]
    r12 = v17645;

    // 0x180b9ed74: xor r14, r8
    r14 = t187;

    // 0x180b9ed77: imul r14, rdi
    r14 = t188;

    // 0x180b9ed7b: xor r14, rax
    r14 = t189;

    // 0x180b9ed8b: sete r12b
    r12 = t190;

    // 0x180b9ed9d: mov r8, r9
    r8 = v19366;

    // 0x180b9eda0: xor r8, rdi
    r8 = t191;

    // 0x180b9eda3: imul r8, rdi
    r8 = t192;

    // 0x180b9eda7: mov rcx, r8
    rcx = v19625;

    // 0x180b9edaa: shr rcx, 0x3c
    rcx = t193;

    // 0x180b9edae: mov r14, r8
    r14 = v19625;

    // 0x180b9edb1: shr r14, 0x20
    r14 = t194;

    // 0x180b9edb5: shr r14, cl
    r14 = t195;

    // 0x180b9edb8: xor r14, r8
    r14 = t196;

    // 0x180b9edbb: imul r14, rdi
    r14 = t197;

    // 0x180b9edbf: xor r14, rax
    r14 = t198;

    // 0x180b9edcf: sete bl
    rbx = t199;

    // 0x180b9eddf: xor r9, r8
    r9 = t200;

    // 0x180b9ede2: imul r9, r8
    r9 = t201;

    // 0x180b9ede6: mov rcx, r9
    rcx = v19697;

    // 0x180b9ede9: shr rcx, 0x3c
    rcx = t202;

    // 0x180b9eded: mov rdi, r9
    rdi = v19697;

    // 0x180b9edf0: shr rdi, 0x20
    rdi = t203;

    // 0x180b9edf4: shr rdi, cl
    rdi = t204;

    // 0x180b9edf7: mov r14, qword ptr [rbp - 0xd0]
    r14 = v17774;

    // 0x180b9ee02: mov r10, qword ptr [rbp - 0xc8]
    r10 = v17980;

    // 0x180b9ee0d: xor rdi, r9
    rdi = t205;

    // 0x180b9ee10: imul rdi, r8
    rdi = t206;

    // 0x180b9ee14: xor rdi, rax
    rdi = t207;

    // 0x180b9ee17: lea rax, [rdx + rsi]
    rax = v19498;

    // 0x180b9ee1b: mov r14, rdi
    r14 = v19763;

    // 0x180b9ee1e: sub r14, rax
    r14 = t208;

    // 0x180b9ee2b: mov r9, qword ptr [rbp - 0xc0]
    r9 = v16771;

    // 0x180b9ee32: xor r9, r15
    r9 = v19782;

    // 0x180b9ee39: mov rcx, r9
    rcx = v19793;

    // 0x180b9ee40: mov r8, r9
    r8 = v19793;

    // 0x180b9ee54: add r10, r14
    r10 = t209;

    // 0x180b9ee62: mov r11, r8
    r11 = v19843;

    // 0x180b9ee69: and r12b, r13b
    r12 = t210;

    // 0x180b9ee6c: and r12b, bl
    r12 = t211;

    // 0x180b9ee6f: movzx ecx, r12b
    rcx = t212;

    // 0x180b9ee73: mov r13, qword ptr [rbp - 0x40]
    r13 = v15859;

    // 0x180b9ee77: and ecx, r13d
    rcx = t213;

    // 0x180b9ee7a: imul r10, rcx
    r10 = t214;

    // 0x180b9ee7e: mov r12, rcx
    r12 = v19884;

    // 0x180b9ee84: sub r11, r10
    r11 = t215;

    // 0x180b9ee91: mov r9, qword ptr [rbp - 0x60]
    r9 = v16115;

    // 0x180b9ee95: xor r9, r15
    r9 = v19913;

    // 0x180b9ee9c: mov rcx, r9
    rcx = v19924;

    // 0x180b9eea3: mov r14, r9
    r14 = v19924;

    // 0x180b9eeb7: add rcx, r11
    rcx = t216;

    // 0x180b9eec8: mov r11, r14
    r11 = v19974;

    // 0x180b9eecb: sub r11, rdx
    r11 = v19981;

    // 0x180b9eed1: mov r8, qword ptr [rbp - 0x68]
    r8 = v17146;

    // 0x180b9eed5: mov rsi, r13
    rsi = v19881;

    // 0x180b9eedb: imul rcx, r8
    rcx = v19955;

    // 0x180b9eedf: sub r11, r10
    r11 = t217;

    // 0x180b9eee2: sub r11, rcx
    r11 = t218;

    // 0x180b9eeef: add rdx, r11
    rdx = t219;

    // 0x180b9eef9: add rax, r10
    rax = t220;

    // 0x180b9eefc: add rax, rcx
    rax = t221;

    // 0x180b9ef09: add rcx, rax
    rcx = t222;

    // 0x180b9ef0c: mov rbx, qword ptr [rbp - 0x70]
    rbx = v16425;

    // 0x180b9ef12: imul rdx, rbx
    rdx = v20032;

    // 0x180b9ef16: add rcx, rdx
    rcx = t223;

    // 0x180b9ef19: mov r10, rcx
    r10 = v20087;

    // 0x180b9ef2b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v15785;

    // 0x180b9ef35: mov rcx, rdx
    rcx = v20126;

    // 0x180b9ef38: mov rsi, rdx
    rsi = v20126;

    // 0x180b9ef42: or rdx, rcx
    rdx = v20155;

    // 0x180b9ef53: mov rax, rsi
    rax = v20146;

    // 0x180b9ef59: mov rsi, rax
    rsi = v20172;

    // 0x180b9ef64: add rdx, rsi
    rdx = v20157;

    // 0x180b9ef67: sub rcx, rsi
    rcx = v20186;

    // 0x180b9ef6a: sub rax, rsi
    rax = v20172;

    // 0x180b9ef72: add rdx, rcx
    rdx = v20194;

    // 0x180b9ef75: sub rax, rcx
    rax = v20210;

    // 0x180b9ef78: mov rcx, r8
    rcx = v20003;

    // 0x180b9ef86: mov r15, qword ptr [rbp - 0x20]
    r15 = v19470;

    // 0x180b9ef8a: mov r9, r12
    r9 = v19895;

    // 0x180b9ef91: or r15, r12
    r15 = t224;

    // 0x180b9ef94: or r15, rcx
    r15 = t225;

    // 0x180b9ef97: mov r11, rcx
    r11 = v20251;

    // 0x180b9efa2: add rax, rdx
    rax = v20222;

    // 0x180b9efa5: mov r13, qword ptr [rbp - 0x100]
    r13 = v15735;

    // 0x180b9efb4: mov r12, qword ptr [rbp - 0x98]
    r12 = v17185;

    // 0x180b9efc9: mov rcx, rsi
    rcx = v20362;

    // 0x180b9efcc: or rcx, r9
    rcx = v20271;

    // 0x180b9efcf: mov rdx, r11
    rdx = v20298;

    // 0x180b9efd2: or rdx, rcx
    rdx = t226;

    // 0x180b9efdf: imul r10, rdx
    r10 = t227;

    // 0x180b9efed: add r11, r10
    r11 = t228;

    // 0x180b9eff0: imul r11, qword ptr [rbp - 0x150]
    r11 = t229;

    // 0x180b9f006: imul r10, rdx
    r10 = t230;

    // 0x180b9f014: add rdx, r10
    rdx = t231;

    // 0x180b9f017: imul rdx, qword ptr [rbp - 0x130]
    rdx = t232;

    // 0x180b9f030: mov rax, qword ptr [rbp - 0x138]
    rax = v15941;

    // 0x180b9f037: imul rdx, rax
    rdx = t233;

    // 0x180b9f03b: imul rdx, r15
    rdx = t234;

    // 0x180b9f03f: add rdx, rax
    rdx = t235;

    // 0x180b9f053: mov r10, qword ptr [rbp - 0x120]
    r10 = v16600;

    // 0x180b9f05e: mov r9, qword ptr [rbp - 0x140]
    r9 = v15969;

    // 0x180b9f065: lea r11, [rdx + r9]
    r11 = v20488;

    // 0x180b9f069: imul r11, rcx
    r11 = t236;

    // 0x180b9f093: imul r10, r9
    r10 = t237;

    // 0x180b9f097: add r10, rdx
    r10 = v20510;

    // 0x180b9f09a: add rcx, r11
    rcx = v20492;

    // 0x180b9f09d: sub rax, r11
    rax = t238;

    // 0x180b9f0a0: sub r10, r11
    r10 = t239;

    // 0x180b9f0a3: imul rax, r8
    rax = v20530;

    // 0x180b9f0a7: add rcx, rax
    rcx = t240;

    // 0x180b9f0aa: sub r10, rax
    r10 = t241;

    // 0x180b9f0ad: imul r10, rbx
    r10 = v20558;

    // 0x180b9f0b1: add r10, rcx
    r10 = t242;

    // 0x180b9f0c1: mov rax, qword ptr [rbp - 0x158]
    rax = v15995;

    // 0x180b9f0d5: mov rcx, qword ptr [rbp - 0x160]
    rcx = v15982;

    // 0x180b9f0ef: mov al, byte ptr [rbp - 1]
    rax = t243;

    // 0x180b9f0f2: and al, byte ptr [rbp - 0x48]
    rax = t244;

    // 0x180b9f0f5: and al, byte ptr [rbp - 0x50]
    rax = t245;

    // 0x180b9f0f8: movzx eax, al
    rax = t246;

    // 0x180b9f0fb: mov r8, qword ptr [rbp - 0x40]
    r8 = v15859;

    // 0x180b9f0ff: and eax, r8d
    rax = t247;

    // 0x180b9f102: or rax, rsi
    rax = v20650;

    // 0x180b9f105: mov rbx, qword ptr [rbp - 0x128]
    rbx = v16322;

    // 0x180b9f11d: or rbx, rax
    rbx = t248;

    // 0x180b9f129: mov rax, qword ptr [rbp - 0x118]
    rax = v17016;

    // 0x180b9f138: or rax, rbx
    rax = t249;

    // 0x180b9f13b: mov rsi, rax
    rsi = v20721;

    // 0x180b9f145: add rdx, rcx
    rdx = v20735;

    // 0x180b9f148: add rax, r11
    rax = v20580;

    // 0x180b9f14b: adc rdx, r9
    rdx = v20597;

    // 0x180b9f187: mov rsi, r12
    rsi = v20347;

    // 0x180b9f18d: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v16008;

    // 0x180b9f1a4: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v18286;

    // 0x180b9f1b2: mov r9, qword ptr [rbp - 0xe0]
    r9 = v18468;

    // 0x180b9f1bc: mov r12, qword ptr [rbp - 0x10]
    r12 = v18863;

    // 0x180b9f1c0: or r9, r12
    r9 = v20858;

    // 0x180b9f1c3: mov r8, qword ptr [rbp - 0x18]
    r8 = v19277;

    // 0x180b9f1c7: or r9, r8
    r9 = v20867;

    // 0x180b9f1ca: or r9, r15
    r9 = t250;

    // 0x180b9f1cd: imul r9, rcx
    r9 = t251;

    // 0x180b9f1de: add rcx, r9
    rcx = t252;

    // 0x180b9f212: add rcx, qword ptr [rbp - 0x148]
    rcx = t253;

    // 0x180b9f219: mov r9, qword ptr [rbp - 0x38]
    r9 = v18706;

    // 0x180b9f221: lea rdx, [rcx + r10]
    rdx = v20959;

    // 0x180b9f225: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v16021;

    // 0x180b9f22c: sub rsi, rdx
    rsi = t254;

    // 0x180b9f239: add rax, rsi
    rax = t255;

    // 0x180b9f23c: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v15772;

    // 0x180b9f243: mov rsi, rbx
    rsi = v20995;

    // 0x180b9f246: sub rsi, rcx
    rsi = t256;

    // 0x180b9f249: add rsi, rdi
    rsi = t257;

    // 0x180b9f24c: sub rsi, r10
    rsi = v21007;

    // 0x180b9f253: mov rdi, rdx
    rdi = v20973;

    // 0x180b9f256: neg rdi
    rdi = t258;

    // 0x180b9f259: sub rdi, rax
    rdi = v21029;

    // 0x180b9f266: add rcx, rdi
    rcx = t259;

    // 0x180b9f26d: sub rdi, rcx
    rdi = v21037;

    // 0x180b9f27a: add r10, rdi
    r10 = t260;

    // 0x180b9f27d: mov r8, qword ptr [rbp - 0x20]
    r8 = v19470;

    // 0x180b9f281: imul r10, r8
    r10 = v21069;

    // 0x180b9f285: sub rsi, rax
    rsi = v21015;

    // 0x180b9f288: sub rsi, rcx
    rsi = v21083;

    // 0x180b9f28b: sub rsi, r10
    rsi = t261;

    // 0x180b9f298: add r11, rsi
    r11 = t262;

    // 0x180b9f29b: imul r11, qword ptr [rbp - 0x28]
    r11 = t263;

    // 0x180b9f2a0: sub rdi, r10
    rdi = t264;

    // 0x180b9f2a3: sub rdi, r11
    rdi = t265;

    // 0x180b9f2b0: add rsi, rdi
    rsi = t266;

    // 0x180b9f2b3: add rax, rdx
    rax = v20973;

    // 0x180b9f2b6: add rax, rcx
    rax = v21147;

    // 0x180b9f2b9: add rax, r10
    rax = t267;

    // 0x180b9f2bc: add rax, r11
    rax = t268;

    // 0x180b9f2c9: add rcx, rax
    rcx = t269;

    // 0x180b9f2cc: imul rsi, qword ptr [rbp - 0x30]
    rsi = v21139;

    // 0x180b9f2d1: add rcx, rsi
    rcx = t270;

    // 0x180b9f2f0: mov r15, qword ptr [rbp - 0x170]
    r15 = v15811;

    // 0x180b9f2f7: lea rcx, [r15 + rax]
    rcx = v21226;

    // 0x180b9f2fb: mov rsi, qword ptr [rbp - 0x168]
    rsi = v16034;

    // 0x180b9f319: add rcx, rdx
    rcx = v21228;

    // 0x180b9f322: mov rsi, rcx
    rsi = v21278;

    // 0x180b9f328: mov r12, rbx
    r12 = v20995;

    // 0x180b9f338: mov rbx, qword ptr [rbp - 0x18]
    rbx = v19277;

    // 0x180b9f340: sub rsi, rdi
    rsi = v21288;

    // 0x180b9f350: imul r10, r8
    r10 = v21324;

    // 0x180b9f354: sub rcx, rdi
    rcx = v21278;

    // 0x180b9f36b: imul r11, qword ptr [rbp - 0x68]
    r11 = v21362;

    // 0x180b9f370: sub r14, rdi
    r14 = v21270;

    // 0x180b9f38b: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v18894;

    // 0x180b9f392: mov r9, qword ptr [rbp - 0xd8]
    r9 = v19306;

    // 0x180b9f3ad: add rcx, rsi
    rcx = v21412;

    // 0x180b9f3c0: add rax, r12
    rax = v21296;

    // 0x180b9f3c6: add rax, rdx
    rax = v21472;

    // 0x180b9f3c9: add rax, rdi
    rax = v21480;

    // 0x180b9f3df: add rdx, r8
    rdx = v21514;

    // 0x180b9f3f3: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v16047;

    // 0x180b9f401: mov rdi, rbx
    rdi = v21308;

    // 0x180b9f404: add rax, rdx
    rax = v21543;

    // 0x180b9f414: mov rsi, qword ptr [rbp - 0x20]
    rsi = v19470;

    // 0x180b9f418: imul rdx, rsi
    rdx = v21569;

    // 0x180b9f433: imul r9, rsi
    r9 = v21448;

    // 0x180b9f44b: mov rcx, qword ptr [rbp - 0x38]
    rcx = v18706;

    // 0x180b9f46b: add rcx, rdx
    rcx = v21649;

    // 0x180b9f473: or rdi, rsi
    rdi = v21577;

    // 0x180b9f476: sub rdx, rcx
    rdx = v21645;

    // 0x180b9f483: add rsi, rdx
    rsi = v21678;

    // 0x180b9f486: imul rsi, rdi
    rsi = v21680;

    // 0x180b9f49a: imul rdi, qword ptr [rbp - 0x28]
    rdi = t271;

    // 0x180b9f49f: sub rdx, rdi
    rdx = t272;

    // 0x180b9f4ac: add r8, rdx
    r8 = t273;

    // 0x180b9f4af: imul r8, qword ptr [rbp - 0x30]
    r8 = v21724;

    // 0x180b9f4b4: add rax, r15
    rax = v21226;

    // 0x180b9f4b7: add rax, rcx
    rax = v21736;

    // 0x180b9f4bd: add rax, rdi
    rax = t274;

    // 0x180b9f4c0: add rax, r8
    rax = t275;

    // 0x180b9f4cd: add rcx, rax
    rcx = t276;

    // 0x180b9f4d0: add rcx, qword ptr [rbp - 0x60]
    rcx = t277;

    // 0x180b9f4d4: mov r12, r13
    r12 = v20323;

    // 0x180b9f4de: pop rbp
    rbp = v15745;

    // 0x180c8e352: mov rbp, rsp
    rbp = v21809;

    // 0x180c8e355: sub rsp, 0x130
    rsp = 0x7fff001fed00;

    // 0x180c8e35c: mov r9, qword ptr [r12 + 0x170]
    r9 = v20904;

    // 0x180c8e364: mov rsi, qword ptr [r12 + 0x178]
    rsi = v8662;

    // 0x180c8e370: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v21522;

    // 0x180c8e39e: sub rcx, rsi
    rcx = t278;

    // 0x180c8e3a5: sub rcx, r14
    rcx = t279;

    // 0x180c8e3b2: add rdx, rcx
    rdx = t280;

    // 0x180c8e3b9: add r14, rsi
    r14 = t281;

    // 0x180c8e3bc: add r14, rdx
    r14 = v21919;

    // 0x180c8e3cc: mov r10, rdi
    r10 = v21846;

    // 0x180c8e3dd: mov r8, r9
    r8 = v21831;

    // 0x180c8e3e0: xor r8, rdi
    r8 = t282;

    // 0x180c8e3e3: imul r8, rdi
    r8 = t283;

    // 0x180c8e3e7: mov rcx, r8
    rcx = v21968;

    // 0x180c8e3ea: shr rcx, 0x3c
    rcx = t284;

    // 0x180c8e3ee: mov rbx, r8
    rbx = v21968;

    // 0x180c8e3f1: shr rbx, 0x20
    rbx = t285;

    // 0x180c8e3ff: shr rbx, cl
    rbx = t286;

    // 0x180c8e409: xor rbx, r8
    rbx = t287;

    // 0x180c8e40c: imul rbx, rdi
    rbx = t288;

    // 0x180c8e41a: mov rsi, r9
    rsi = v21831;

    // 0x180c8e41d: xor rsi, rdi
    rsi = t289;

    // 0x180c8e420: imul rsi, rdi
    rsi = t290;

    // 0x180c8e424: mov rcx, rsi
    rcx = v22040;

    // 0x180c8e427: shr rcx, 0x3c
    rcx = t291;

    // 0x180c8e42b: mov r8, rsi
    r8 = v22040;

    // 0x180c8e42e: shr r8, 0x20
    r8 = t292;

    // 0x180c8e432: shr r8, cl
    r8 = t293;

    // 0x180c8e435: xor r8, rsi
    r8 = t294;

    // 0x180c8e438: mov rsi, rax
    rsi = v21874;

    // 0x180c8e441: imul r8, rdi
    r8 = t295;

    // 0x180c8e445: xor r8, rbx
    r8 = t296;

    // 0x180c8e457: sete dil
    rdi = t297;

    // 0x180c8e465: mov r11, r9
    r11 = v21831;

    // 0x180c8e468: xor r9, r8
    r9 = t298;

    // 0x180c8e46b: imul r9, r8
    r9 = t299;

    // 0x180c8e46f: mov rcx, r9
    rcx = v22128;

    // 0x180c8e472: shr rcx, 0x3c
    rcx = t300;

    // 0x180c8e476: mov r10, r9
    r10 = v22128;

    // 0x180c8e479: shr r10, 0x20
    r10 = t301;

    // 0x180c8e47d: shr r10, cl
    r10 = t302;

    // 0x180c8e480: xor r10, r9
    r10 = t303;

    // 0x180c8e483: imul r10, r8
    r10 = t304;

    // 0x180c8e489: xor r10, rbx
    r10 = t305;

    // 0x180c8e49f: sete al
    rax = t306;

    // 0x180c8e4ac: mov r9, r11
    r9 = v22119;

    // 0x180c8e4af: mov r15, r11
    r15 = v22119;

    // 0x180c8e4b9: xor r9, r8
    r9 = t307;

    // 0x180c8e4bc: imul r9, r8
    r9 = t308;

    // 0x180c8e4c0: mov rcx, r9
    rcx = v22236;

    // 0x180c8e4c3: shr rcx, 0x3c
    rcx = t309;

    // 0x180c8e4c7: mov r10, r9
    r10 = v22236;

    // 0x180c8e4ca: shr r10, 0x20
    r10 = t310;

    // 0x180c8e4ce: shr r10, cl
    r10 = t311;

    // 0x180c8e4d1: xor r10, r9
    r10 = t312;

    // 0x180c8e4d4: imul r10, r8
    r10 = t313;

    // 0x180c8e4d8: xor r10, rbx
    r10 = t314;

    // 0x180c8e4eb: sete r11b
    r11 = t315;

    // 0x180c8e4ef: movzx ecx, r15b
    rcx = t316;

    // 0x180c8e4fd: mov r10, rcx
    r10 = v22304;

    // 0x180c8e500: mov r15, rcx
    r15 = v22304;

    // 0x180c8e503: xor r10, r9
    r10 = t317;

    // 0x180c8e506: imul r10, r9
    r10 = t318;

    // 0x180c8e50a: mov rcx, r10
    rcx = v22319;

    // 0x180c8e50d: shr rcx, 0x3c
    rcx = t319;

    // 0x180c8e511: mov r8, r10
    r8 = v22319;

    // 0x180c8e514: shr r8, 0x20
    r8 = t320;

    // 0x180c8e518: shr r8, cl
    r8 = t321;

    // 0x180c8e51b: and r11d, eax
    r11 = t322;

    // 0x180c8e528: xor r8, r10
    r8 = t323;

    // 0x180c8e52b: imul r8, r9
    r8 = t324;

    // 0x180c8e539: mov r9, r15
    r9 = v22310;

    // 0x180c8e53c: xor r9, rdi
    r9 = t325;

    // 0x180c8e53f: imul r9, rdi
    r9 = t326;

    // 0x180c8e543: mov rcx, r9
    rcx = v22396;

    // 0x180c8e546: shr rcx, 0x3c
    rcx = t327;

    // 0x180c8e54a: mov rax, r9
    rax = v22396;

    // 0x180c8e54d: shr rax, 0x20
    rax = t328;

    // 0x180c8e551: shr rax, cl
    rax = t329;

    // 0x180c8e554: xor rax, r9
    rax = t330;

    // 0x180c8e557: imul rax, rdi
    rax = t331;

    // 0x180c8e55b: xor r8, rax
    r8 = t332;

    // 0x180c8e568: mov r9, r15
    r9 = v22310;

    // 0x180c8e572: xor r9, rdi
    r9 = t333;

    // 0x180c8e575: imul r9, rdi
    r9 = t334;

    // 0x180c8e579: mov rcx, r9
    rcx = v22465;

    // 0x180c8e57c: shr rcx, 0x3c
    rcx = t335;

    // 0x180c8e580: mov r10, r9
    r10 = v22465;

    // 0x180c8e583: shr r10, 0x20
    r10 = t336;

    // 0x180c8e587: shr r10, cl
    r10 = t337;

    // 0x180c8e594: xor rcx, r8
    rcx = t338;

    // 0x180c8e597: xor r10, r9
    r10 = t339;

    // 0x180c8e59a: imul r10, rdi
    r10 = t340;

    // 0x180c8e59e: xor r10, rax
    r10 = t341;

    // 0x180c8e5af: xor rdi, r10
    rdi = t342;

    // 0x180c8e5b2: or rdi, rcx
    rdi = t343;

    // 0x180c8e5b5: sete bl
    rbx = t344;

    // 0x180c8e5c2: mov r8, r15
    r8 = v22310;

    // 0x180c8e5c5: xor r8, rdi
    r8 = t345;

    // 0x180c8e5c8: imul r8, rdi
    r8 = t346;

    // 0x180c8e5cc: mov rcx, r8
    rcx = v22561;

    // 0x180c8e5cf: shr rcx, 0x3c
    rcx = t347;

    // 0x180c8e5d3: mov r9, r8
    r9 = v22561;

    // 0x180c8e5d6: shr r9, 0x20
    r9 = t348;

    // 0x180c8e5da: shr r9, cl
    r9 = t349;

    // 0x180c8e5dd: xor r9, r8
    r9 = t350;

    // 0x180c8e5e0: imul r9, rdi
    r9 = t351;

    // 0x180c8e5e8: and bl, sil
    rbx = t352;

    // 0x180c8e5eb: xor r9, rax
    r9 = t353;

    // 0x180c8e600: sete dil
    rdi = t354;

    // 0x180c8e609: mov r15, rdi
    r15 = v22642;

    // 0x180c8e613: mov rax, qword ptr [r12 + 0x198]
    rax = v21193;

    // 0x180c8e625: mov r9, rax
    r9 = v22662;

    // 0x180c8e628: xor r9, rdi
    r9 = t355;

    // 0x180c8e62b: imul r9, rdi
    r9 = t356;

    // 0x180c8e62f: mov rcx, r9
    rcx = v22675;

    // 0x180c8e632: shr rcx, 0x3c
    rcx = t357;

    // 0x180c8e636: mov r8, r9
    r8 = v22675;

    // 0x180c8e639: shr r8, 0x20
    r8 = t358;

    // 0x180c8e63d: shr r8, cl
    r8 = t359;

    // 0x180c8e640: xor r8, r9
    r8 = t360;

    // 0x180c8e64d: mov r10, rax
    r10 = v22662;

    // 0x180c8e650: xor r10, r9
    r10 = t361;

    // 0x180c8e653: imul r10, r9
    r10 = t362;

    // 0x180c8e657: mov rcx, r10
    rcx = v22722;

    // 0x180c8e65a: shr rcx, 0x3c
    rcx = t363;

    // 0x180c8e65e: mov rdx, r10
    rdx = v22722;

    // 0x180c8e661: shr rdx, 0x20
    rdx = t364;

    // 0x180c8e665: shr rdx, cl
    rdx = t365;

    // 0x180c8e668: imul r8, rdi
    r8 = t366;

    // 0x180c8e66c: xor rdx, r10
    rdx = t367;

    // 0x180c8e66f: imul rdx, r9
    rdx = t368;

    // 0x180c8e673: xor r8, rdx
    r8 = t369;

    // 0x180c8e685: sete dil
    rdi = t370;

    // 0x180c8e69a: mov r9, rax
    r9 = v22662;

    // 0x180c8e69d: xor r9, r8
    r9 = t371;

    // 0x180c8e6a0: imul r9, r8
    r9 = t372;

    // 0x180c8e6a4: mov rcx, r9
    rcx = v22814;

    // 0x180c8e6a7: shr rcx, 0x3c
    rcx = t373;

    // 0x180c8e6ab: mov r10, r9
    r10 = v22814;

    // 0x180c8e6ae: shr r10, 0x20
    r10 = t374;

    // 0x180c8e6b2: shr r10, cl
    r10 = t375;

    // 0x180c8e6b5: xor r10, r9
    r10 = t376;

    // 0x180c8e6b8: imul r10, r8
    r10 = t377;

    // 0x180c8e6be: xor r10, rdx
    r10 = t378;

    // 0x180c8e6d7: sete bl
    rbx = t379;

    // 0x180c8e6e4: mov r9, rax
    r9 = v22662;

    // 0x180c8e6e7: xor r9, r8
    r9 = t380;

    // 0x180c8e6ea: imul r9, r8
    r9 = t381;

    // 0x180c8e6ee: mov rcx, r9
    rcx = v22909;

    // 0x180c8e6f1: shr rcx, 0x3c
    rcx = t382;

    // 0x180c8e6f5: mov r10, r9
    r10 = v22909;

    // 0x180c8e6f8: shr r10, 0x20
    r10 = t383;

    // 0x180c8e6fc: shr r10, cl
    r10 = t384;

    // 0x180c8e6ff: xor r10, r9
    r10 = t385;

    // 0x180c8e702: imul r10, r8
    r10 = t386;

    // 0x180c8e706: xor r10, rdx
    r10 = t387;

    // 0x180c8e71b: sete al
    rax = t388;

    // 0x180c8e71e: and eax, ebx
    rax = t389;

    // 0x180c8e731: or r11, rsi
    r11 = v22996;

    // 0x180c8e734: or r11, rax
    r11 = v22978;

    // 0x180c8e737: or r11, r15
    r11 = v22649;

    // 0x180c8e759: add rsi, rcx
    rsi = v23047;

    // 0x180c8e763: imul rsi, qword ptr [r12 + 0x120]
    rsi = t390;

    // 0x180c8e773: mov rax, qword ptr [r12]
    rax = v20095;

    // 0x180c8e77b: mov rax, qword ptr [r12 + 0x10]
    rax = v20315;

    // 0x180c8e784: mov rax, qword ptr [r12 + 0x38]
    rax = v20403;

    // 0x180c8e78d: mov rcx, qword ptr [r12 + 0x50]
    rcx = v9001;

    // 0x180c8e799: mov rax, qword ptr [r12 + 0x78]
    rax = v14803;

    // 0x180c8e7a2: mov rcx, qword ptr [r12 + 0x80]
    rcx = v20434;

    // 0x180c8e7b1: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v8770;

    // 0x180c8e7c7: mov rax, qword ptr [rbp - 8]
    rax = v21999;

    // 0x180c8e7d9: mov r13, qword ptr [rbp - 0x18]
    r13 = v21846;

    // 0x180c8e7e0: mov r15, qword ptr [rbp - 0x20]
    r15 = v21878;

    // 0x180c8e7e4: mov rcx, r15
    rcx = v23200;

    // 0x180c8e7e7: sub rcx, rax
    rcx = t391;

    // 0x180c8e7f4: add rdx, rcx
    rdx = t392;

    // 0x180c8e7fc: mov r11, qword ptr [rbp - 0x70]
    r11 = v21833;

    // 0x180c8e800: add rax, r11
    rax = t393;

    // 0x180c8e803: add rax, rdx
    rax = v23228;

    // 0x180c8e81e: mov rsi, r10
    rsi = v23246;

    // 0x180c8e821: xor rsi, rdx
    rsi = v23248;

    // 0x180c8e828: mov rcx, rsi
    rcx = v23259;

    // 0x180c8e82f: mov rax, rsi
    rax = v23259;

    // 0x180c8e84a: mov rdi, r10
    rdi = v23246;

    // 0x180c8e84d: xor rdi, rsi
    rdi = v23299;

    // 0x180c8e854: mov rcx, rdi
    rcx = v23310;

    // 0x180c8e85b: mov rdx, rdi
    rdx = v23310;

    // 0x180c8e862: shr rdx, cl
    rdx = v23325;

    // 0x180c8e879: mov rdi, r10
    rdi = v23246;

    // 0x180c8e87c: xor rdi, rsi
    rdi = v23357;

    // 0x180c8e883: mov rcx, rdi
    rcx = v23368;

    // 0x180c8e88a: mov r9, rdi
    r9 = v23368;

    // 0x180c8e8c5: mov rsi, r10
    rsi = v23246;

    // 0x180c8e8c8: xor rsi, rdx
    rsi = v23440;

    // 0x180c8e8cf: mov rcx, rsi
    rcx = v23451;

    // 0x180c8e8d6: mov rdi, rsi
    rdi = v23451;

    // 0x180c8e904: lea r14, [rbp - 0x130]
    r14 = 0x7fff001fed00;

    // 0x180c8e90b: mov rcx, r14
    rcx = v23516;

    // 0x180c8e90e: mov rsi, r11
    rsi = v23226;

    // 0x180c8e911: sub rcx, r11
    rcx = t394;

    // 0x180c8e914: mov r9, rcx
    r9 = v23522;

    // 0x180c8e92e: setne bl
    rbx = 0x1;

    // 0x180c8e931: mov rcx, r10
    rcx = v23246;

    // 0x180c8e93c: movabs r13, 0xffffffffff
    r13 = 0xffffffffff;

    // 0x180c8e946: mov r12, r10
    r12 = v23246;

    // 0x180c8e949: and r12, r13
    r12 = 0x0;

    // 0x180c8e950: mov rax, r10
    rax = v23246;

    // 0x180c8e95f: sub r8, r10
    r8 = v23621;

    // 0x180c8e962: mov r11, r10
    r11 = v23246;

    // 0x180c8e981: and r10d, 1
    r10 = 0x0;

    // 0x180c8e985: mov rax, r11
    rax = v23631;

    // 0x180c8e999: and r8b, bl
    r8 = 0x1;

    // 0x180c8e9a9: lea rax, [rdi + r9]
    rax = t395;

    // 0x180c8e9ad: imul rax, rcx
    rax = v23762;

    // 0x180c8e9b1: add rdi, r15
    rdi = t396;

    // 0x180c8e9b4: sub rdi, rax
    rdi = t397;

    // 0x180c8e9b7: add rdx, rsi
    rdx = t398;

    // 0x180c8e9ba: add rdx, rax
    rdx = t399;

    // 0x180c8e9c2: add rdx, rdi
    rdx = v23792;

    // 0x180c8e9cf: mov r15, qword ptr [rax + rdx]
    r15 = v15924;

    // 0x180c8e9da: mov rax, r15
    rax = v23814;

    // 0x180c8e9dd: and rax, r13
    rax = 0xbb133111eb;

    // 0x180c8e9f6: or r15, rdi
    r15 = 0x94d049bb133111e3;

    // 0x180c8e9f9: mov rcx, r11
    rcx = v23631;

    // 0x180c8ea05: and edi, 0xfffff
    rdi = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t400;
    *(uint8_t*)0x7fff001fee4e = t401;
    *(uint8_t*)0x7fff001fee4d = t402;
    *(uint8_t*)0x7fff001fee4c = t403;
    *(uint8_t*)0x7fff001fee4b = t404;
    *(uint8_t*)0x7fff001fee4a = t405;
    *(uint8_t*)0x7fff001fee49 = t406;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t407;
    *(uint8_t*)0x7fff001fee7e = t408;
    *(uint8_t*)0x7fff001fee7d = t409;
    *(uint8_t*)0x7fff001fee7c = t410;
    *(uint8_t*)0x7fff001fee7b = t411;
    *(uint8_t*)0x7fff001fee7a = t412;
    *(uint8_t*)0x7fff001fee79 = t413;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t414;
    *(uint8_t*)0x7fff001fee26 = t415;
    *(uint8_t*)0x7fff001fee25 = t416;
    *(uint8_t*)0x7fff001fee24 = t417;
    *(uint8_t*)0x7fff001fee23 = t418;
    *(uint8_t*)0x7fff001fee22 = t419;
    *(uint8_t*)0x7fff001fee21 = t420;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t421;
    *(uint8_t*)0x7fff001feebe = t422;
    *(uint8_t*)0x7fff001feebd = t423;
    *(uint8_t*)0x7fff001feebc = t424;
    *(uint8_t*)0x7fff001feebb = t425;
    *(uint8_t*)0x7fff001feeba = t426;
    *(uint8_t*)0x7fff001feeb9 = t427;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t428;
    *(uint8_t*)0x7fff001feec6 = t429;
    *(uint8_t*)0x7fff001feec5 = t430;
    *(uint8_t*)0x7fff001feec4 = t431;
    *(uint8_t*)0x7fff001feec3 = t432;
    *(uint8_t*)0x7fff001feec2 = t433;
    *(uint8_t*)0x7fff001feec1 = t434;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t435;
    *(uint8_t*)0x7fff001feee6 = t436;
    *(uint8_t*)0x7fff001feee5 = t437;
    *(uint8_t*)0x7fff001feee4 = t438;
    *(uint8_t*)0x7fff001feee3 = t439;
    *(uint8_t*)0x7fff001feee2 = t440;
    *(uint8_t*)0x7fff001feee1 = t441;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t442;
    *(uint8_t*)0x7fff001feefe = t443;
    *(uint8_t*)0x7fff001feefd = t444;
    *(uint8_t*)0x7fff001feefc = t445;
    *(uint8_t*)0x7fff001feefb = t446;
    *(uint8_t*)0x7fff001feefa = t447;
    *(uint8_t*)0x7fff001feef9 = t448;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t449;
    *(uint8_t*)0x7fff001fef0e = t450;
    *(uint8_t*)0x7fff001fef0d = t451;
    *(uint8_t*)0x7fff001fef0c = t452;
    *(uint8_t*)0x7fff001fef0b = t453;
    *(uint8_t*)0x7fff001fef0a = t454;
    *(uint8_t*)0x7fff001fef09 = t455;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t456;
    *(uint8_t*)0x7fff001fef36 = t457;
    *(uint8_t*)0x7fff001fef35 = t458;
    *(uint8_t*)0x7fff001fef34 = t459;
    *(uint8_t*)0x7fff001fef33 = t460;
    *(uint8_t*)0x7fff001fef32 = t461;
    *(uint8_t*)0x7fff001fef31 = t462;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t463;
    *(uint8_t*)0x7fff001fef66 = t464;
    *(uint8_t*)0x7fff001fef65 = t465;
    *(uint8_t*)0x7fff001fef64 = t466;
    *(uint8_t*)0x7fff001fef63 = t467;
    *(uint8_t*)0x7fff001fef62 = t468;
    *(uint8_t*)0x7fff001fef61 = t469;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t470;
    *(uint8_t*)0x7fff001fef7e = t471;
    *(uint8_t*)0x7fff001fef7d = t472;
    *(uint8_t*)0x7fff001fef7c = t473;
    *(uint8_t*)0x7fff001fef7b = t474;
    *(uint8_t*)0x7fff001fef7a = t475;
    *(uint8_t*)0x7fff001fef79 = t476;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t477;
    *(uint8_t*)0x7fff001fefbe = t478;
    *(uint8_t*)0x7fff001fefbd = t479;
    *(uint8_t*)0x7fff001fefbc = t480;
    *(uint8_t*)0x7fff001fefbb = t481;
    *(uint8_t*)0x7fff001fefba = t482;
    *(uint8_t*)0x7fff001fefb9 = t483;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803f4b6a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18011f358: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18011f366: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18011f378: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x18011f38a: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x18011f39f: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x18063ac06: push rbp
    *(uint8_t*)0x7fff001fee37 = t477;
    *(uint8_t*)0x7fff001fee36 = t478;
    *(uint8_t*)0x7fff001fee35 = t479;
    *(uint8_t*)0x7fff001fee34 = t480;
    *(uint8_t*)0x7fff001fee33 = t481;
    *(uint8_t*)0x7fff001fee32 = t482;
    *(uint8_t*)0x7fff001fee31 = t483;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18063ac15: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v2831;

    // 0x18063ac40: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t484;
    *(uint8_t*)0x7fff001fee26 = t485;
    *(uint8_t*)0x7fff001fee25 = t486;
    *(uint8_t*)0x7fff001fee24 = t487;
    *(uint8_t*)0x7fff001fee23 = t488;
    *(uint8_t*)0x7fff001fee22 = t489;
    *(uint8_t*)0x7fff001fee21 = t490;
    *(uint64_t*)0x7fff001fee20 = v2859;

    // 0x18063ac60: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xfa501bf0f851973d;

    // 0x18063ac66: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v2913;

    // 0x18063ac79: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xfa501bf0f851973e;

    // 0x18063ac82: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2943;

    // 0x18063ac92: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x5ad4ca36d9dc5a7c;

    // 0x18063ac98: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x18063aca5: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x5ad4ca36d9dc5a7b;

    // 0x18063acb3: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v2998;

    // 0x18063acbd: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3011;

    // 0x18063accb: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t491;
    *(uint8_t*)0x7fff001fedce = t492;
    *(uint8_t*)0x7fff001fedcd = t493;
    *(uint8_t*)0x7fff001fedcc = t494;
    *(uint8_t*)0x7fff001fedcb = t495;
    *(uint8_t*)0x7fff001fedca = t496;
    *(uint8_t*)0x7fff001fedc9 = t497;
    *(uint64_t*)0x7fff001fedc8 = v2844;

    // 0x18063ace4: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v3064;

    // 0x18063acf0: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t498;
    *(uint8_t*)0x7fff001fed6e = t499;
    *(uint8_t*)0x7fff001fed6d = t500;
    *(uint8_t*)0x7fff001fed6c = t501;
    *(uint8_t*)0x7fff001fed6b = t502;
    *(uint8_t*)0x7fff001fed6a = t503;
    *(uint8_t*)0x7fff001fed69 = t504;
    *(uint64_t*)0x7fff001fed68 = v3083;

    // 0x18063acfc: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3096;

    // 0x18063ad08: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t505;
    *(uint8_t*)0x7fff001fed96 = t506;
    *(uint8_t*)0x7fff001fed95 = t507;
    *(uint8_t*)0x7fff001fed94 = t508;
    *(uint8_t*)0x7fff001fed93 = t509;
    *(uint8_t*)0x7fff001fed92 = t510;
    *(uint8_t*)0x7fff001fed91 = t511;
    *(uint64_t*)0x7fff001fed90 = v3109;

    // 0x18063ad14: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v3122;

    // 0x18063ad20: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t512;
    *(uint8_t*)0x7fff001fed8e = t513;
    *(uint8_t*)0x7fff001fed8d = t514;
    *(uint8_t*)0x7fff001fed8c = t515;
    *(uint8_t*)0x7fff001fed8b = t516;
    *(uint8_t*)0x7fff001fed8a = t517;
    *(uint8_t*)0x7fff001fed89 = t518;
    *(uint64_t*)0x7fff001fed88 = v3135;

    // 0x18063ad2f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t519;
    *(uint8_t*)0x7fff001fed7e = t520;
    *(uint8_t*)0x7fff001fed7d = t521;
    *(uint8_t*)0x7fff001fed7c = t522;
    *(uint8_t*)0x7fff001fed7b = t523;
    *(uint8_t*)0x7fff001fed7a = t524;
    *(uint8_t*)0x7fff001fed79 = t525;
    *(uint64_t*)0x7fff001fed78 = v3148;

    // 0x18063ad3e: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3161;

    // 0x18063ad4a: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t526;
    *(uint8_t*)0x7fff001fecf6 = t527;
    *(uint8_t*)0x7fff001fecf5 = t528;
    *(uint8_t*)0x7fff001fecf4 = t529;
    *(uint8_t*)0x7fff001fecf3 = t530;
    *(uint8_t*)0x7fff001fecf2 = t531;
    *(uint8_t*)0x7fff001fecf1 = t532;
    *(uint64_t*)0x7fff001fecf0 = v3174;

    // 0x18063ad59: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t533;
    *(uint8_t*)0x7fff001fecfe = t534;
    *(uint8_t*)0x7fff001fecfd = t535;
    *(uint8_t*)0x7fff001fecfc = t536;
    *(uint8_t*)0x7fff001fecfb = t537;
    *(uint8_t*)0x7fff001fecfa = t538;
    *(uint8_t*)0x7fff001fecf9 = t539;
    *(uint64_t*)0x7fff001fecf8 = v3187;

    // 0x18063ad68: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t540;
    *(uint8_t*)0x7fff001fed5e = t541;
    *(uint8_t*)0x7fff001fed5d = t542;
    *(uint8_t*)0x7fff001fed5c = t543;
    *(uint8_t*)0x7fff001fed5b = t544;
    *(uint8_t*)0x7fff001fed5a = t545;
    *(uint8_t*)0x7fff001fed59 = t546;
    *(uint64_t*)0x7fff001fed58 = v3200;

    // 0x18063ad77: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3213;

    // 0x18063ad83: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3226;

    // 0x18063ad92: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3239;

    // 0x18063ae97: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2994;

    // 0x18063aecd: mov qword ptr [rbp - 0x130], r12
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x18063aefd: mov qword ptr [rbp - 0x120], r9
    *(uint64_t*)0x7fff001fed10 = v3643;

    // 0x18063af09: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18063af1e: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x8;

    // 0x18063af2d: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18063af40: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18063af4e: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18063af77: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3910;

    // 0x18063af9e: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = t547;
    *(uint8_t*)0x7fff001fee2e = t548;
    *(uint8_t*)0x7fff001fee2d = t549;
    *(uint8_t*)0x7fff001fee2c = t550;
    *(uint8_t*)0x7fff001fee2b = t551;
    *(uint8_t*)0x7fff001fee2a = t552;
    *(uint8_t*)0x7fff001fee29 = t553;
    *(uint64_t*)0x7fff001fee28 = v3969;

    // 0x18063afd0: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t554;
    *(uint8_t*)0x7fff001fee26 = t555;
    *(uint8_t*)0x7fff001fee25 = t556;
    *(uint8_t*)0x7fff001fee24 = t557;
    *(uint8_t*)0x7fff001fee23 = t558;
    *(uint8_t*)0x7fff001fee22 = t559;
    *(uint8_t*)0x7fff001fee21 = t560;
    *(uint64_t*)0x7fff001fee20 = v4031;

    // 0x18063afea: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4066;

    // 0x18063b00f: cmp rbx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18063b030: cmp rdi, rdx
    *(bytes<0>*)<sym> = v4161;

    // 0x18063b050: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4220;

    // 0x18063b057: cmp r15, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18063b183: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v4564;

    // 0x18063b18b: mov qword ptr [rbp - 0x110], r9
    *(uint64_t*)0x7fff001fed20 = v4579;

    // 0x18063b199: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t561;
    *(uint8_t*)0x7fff001fedd6 = t562;
    *(uint8_t*)0x7fff001fedd5 = t563;
    *(uint8_t*)0x7fff001fedd4 = t564;
    *(uint8_t*)0x7fff001fedd3 = t565;
    *(uint8_t*)0x7fff001fedd2 = t566;
    *(uint8_t*)0x7fff001fedd1 = t567;
    *(uint64_t*)0x7fff001fedd0 = v4594;

    // 0x18063b1a0: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v4612;

    // 0x18063b1c9: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4663;

    // 0x18063b211: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4750;

    // 0x18063b25a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5cd0cafe2b9b9551;

    // 0x18063b260: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4854;

    // 0x18063b275: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4871;

    // 0x18063b363: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf723ade23a92d7f5;

    // 0x18063b38a: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v5174;

    // 0x18063b39d: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fedc0 = v5189;

    // 0x18063b3a1: mov qword ptr [rbx + rax], rcx
    *(uint64_t*)0x7fff001fedc0 = v5189;

    // 0x18063b3b2: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5219;

    // 0x18063b3e2: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v5288;

    // 0x18063b466: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5446;

    // 0x18063b493: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v5503;

    // 0x18063b4cb: mov qword ptr [rcx + r11], rdi
    *(uint64_t*)0x7fff001fedc0 = v5560;

    // 0x18063b4d5: mov word ptr [r15 + r11], cx
    *(uint16_t*)0x7fff001fedc0 = 0x17b3;

    // 0x18063b4f8: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v5614;

    // 0x18063b512: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v5393;

    // 0x18063b54a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc610074f387ae299;

    // 0x18063b551: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v5731;

    // 0x18063b56b: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v5750;

    // 0x18063b59e: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v5821;

    // 0x18063b5c9: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5880;

    // 0x18063b5d1: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v5893;

    // 0x18063b6f4: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8ec763196d5080fc;

    // 0x18063b6fb: mov qword ptr [rcx + r11], rdi
    *(uint64_t*)0x7fff001fedc0 = v5930;

    // 0x18063b776: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v6292;

    // 0x18063b781: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6426;

    // 0x18063b7a3: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6138;

    // 0x18063b7b0: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v6485;

    // 0x18063b7c1: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v6514;

    // 0x18063b822: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v6623;

    // 0x18063b8c0: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t568;
    *(uint8_t*)0x7fff001fed96 = t569;
    *(uint8_t*)0x7fff001fed95 = t570;
    *(uint8_t*)0x7fff001fed94 = t571;
    *(uint8_t*)0x7fff001fed93 = t572;
    *(uint8_t*)0x7fff001fed92 = t573;
    *(uint8_t*)0x7fff001fed91 = t574;
    *(uint64_t*)0x7fff001fed90 = v6827;

    // 0x18063b8f0: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v6871;

    // 0x18063b8ff: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t575;
    *(uint8_t*)0x7fff001fedae = t576;
    *(uint8_t*)0x7fff001fedad = t577;
    *(uint8_t*)0x7fff001fedac = t578;
    *(uint8_t*)0x7fff001fedab = t579;
    *(uint8_t*)0x7fff001fedaa = t580;
    *(uint8_t*)0x7fff001feda9 = t581;
    *(uint64_t*)0x7fff001feda8 = v6891;

    // 0x18063b910: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t582;
    *(uint8_t*)0x7fff001fed7e = t583;
    *(uint8_t*)0x7fff001fed7d = t584;
    *(uint8_t*)0x7fff001fed7c = t585;
    *(uint8_t*)0x7fff001fed7b = t586;
    *(uint8_t*)0x7fff001fed7a = t587;
    *(uint8_t*)0x7fff001fed79 = t588;
    *(uint64_t*)0x7fff001fed78 = v6906;

    // 0x18063b928: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v6935;

    // 0x18063b9aa: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t589;
    *(uint8_t*)0x7fff001fee2e = t590;
    *(uint8_t*)0x7fff001fee2d = t591;
    *(uint8_t*)0x7fff001fee2c = t592;
    *(uint8_t*)0x7fff001fee2b = t593;
    *(uint8_t*)0x7fff001fee2a = t594;
    *(uint8_t*)0x7fff001fee29 = t595;
    *(uint64_t*)0x7fff001fee28 = v7139;

    // 0x18063b9fb: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18063ba11: mov qword ptr [r12 + r15], rsi
    *(uint8_t*)0x7fff001fedc7 = t596;
    *(uint8_t*)0x7fff001fedc6 = t597;
    *(uint8_t*)0x7fff001fedc5 = t598;
    *(uint8_t*)0x7fff001fedc4 = t599;
    *(uint8_t*)0x7fff001fedc3 = t600;
    *(uint8_t*)0x7fff001fedc2 = t601;
    *(uint8_t*)0x7fff001fedc1 = t602;
    *(uint64_t*)0x7fff001fedc0 = v7273;

    // 0x18063ba15: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0xcf50fc;

    // 0x18063ba4f: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18063ba63: cmp eax, 0xfcf6eb
    *(bytes<0>*)<sym> = 0x0;

    // 0x18063ba72: cmp edx, r13d
    *(bytes<0>*)<sym> = 0xb2726f;

    // 0x18063ba80: mov qword ptr [r15], rdx
    *(uint64_t*)0x7fff001fee40 = v7470;

    // 0x18063ba8a: mov qword ptr [r15 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t603;
    *(uint8_t*)0x7fff001fee4e = t604;
    *(uint8_t*)0x7fff001fee4d = t605;
    *(uint8_t*)0x7fff001fee4c = t606;
    *(uint8_t*)0x7fff001fee4b = t607;
    *(uint8_t*)0x7fff001fee4a = t608;
    *(uint8_t*)0x7fff001fee49 = t609;
    *(uint64_t*)0x7fff001fee48 = v7483;

    // 0x18063ba95: mov qword ptr [r15 + 0x10], rdx
    *(uint64_t*)0x7fff001fee50 = v7496;

    // 0x18063ba99: mov qword ptr [r15 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t610;
    *(uint8_t*)0x7fff001fee7e = t611;
    *(uint8_t*)0x7fff001fee7d = t612;
    *(uint8_t*)0x7fff001fee7c = t613;
    *(uint8_t*)0x7fff001fee7b = t614;
    *(uint8_t*)0x7fff001fee7a = t615;
    *(uint8_t*)0x7fff001fee79 = t616;
    *(uint64_t*)0x7fff001fee78 = v6817;

    // 0x18063baa5: mov qword ptr [r15 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t617;
    *(uint8_t*)0x7fff001feebe = t618;
    *(uint8_t*)0x7fff001feebd = t619;
    *(uint8_t*)0x7fff001feebc = t620;
    *(uint8_t*)0x7fff001feebb = t621;
    *(uint8_t*)0x7fff001feeba = t622;
    *(uint8_t*)0x7fff001feeb9 = t623;
    *(uint64_t*)0x7fff001feeb8 = v7528;

    // 0x18063bb6f: mov qword ptr [r15 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t624;
    *(uint8_t*)0x7fff001feec6 = t625;
    *(uint8_t*)0x7fff001feec5 = t626;
    *(uint8_t*)0x7fff001feec4 = t627;
    *(uint8_t*)0x7fff001feec3 = t628;
    *(uint8_t*)0x7fff001feec2 = t629;
    *(uint8_t*)0x7fff001feec1 = t630;
    *(uint64_t*)0x7fff001feec0 = v7812;

    // 0x18063bbbd: mov qword ptr [r15 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t631;
    *(uint8_t*)0x7fff001fef0e = t632;
    *(uint8_t*)0x7fff001fef0d = t633;
    *(uint8_t*)0x7fff001fef0c = t634;
    *(uint8_t*)0x7fff001fef0b = t635;
    *(uint8_t*)0x7fff001fef0a = t636;
    *(uint8_t*)0x7fff001fef09 = t637;
    *(uint64_t*)0x7fff001fef08 = v7890;

    // 0x18063bc09: mov qword ptr [r15 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t638;
    *(uint8_t*)0x7fff001fef66 = t639;
    *(uint8_t*)0x7fff001fef65 = t640;
    *(uint8_t*)0x7fff001fef64 = t641;
    *(uint8_t*)0x7fff001fef63 = t642;
    *(uint8_t*)0x7fff001fef62 = t643;
    *(uint8_t*)0x7fff001fef61 = t644;
    *(uint64_t*)0x7fff001fef60 = v7952;

    // 0x18063bc22: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t645;
    *(uint8_t*)0x7fff001fefb6 = t646;
    *(uint8_t*)0x7fff001fefb5 = t647;
    *(uint8_t*)0x7fff001fefb4 = t648;
    *(uint8_t*)0x7fff001fefb3 = t649;
    *(uint8_t*)0x7fff001fefb2 = t650;
    *(uint8_t*)0x7fff001fefb1 = t651;
    *(uint64_t*)0x7fff001fefb0 = v7983;

    // 0x18063bc77: mov qword ptr [r15 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8064;

    // 0x18063bcbe: mov qword ptr [r15 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8135;

    // 0x18063bd1f: mov qword ptr [r15 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8240;

    // 0x18063bd8c: mov qword ptr [r15 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v8357;

    // 0x1803dee6a: call 0x1801f5526
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xee;
    *(uint64_t*)0x7fff001feff8 = 0x1803dee6f;

    // 0x1801f5526: push r14
    *(uint8_t*)0x7fff001feff7 = t652;
    *(uint8_t*)0x7fff001feff6 = t653;
    *(uint8_t*)0x7fff001feff5 = t654;
    *(uint8_t*)0x7fff001feff4 = t655;
    *(uint8_t*)0x7fff001feff3 = t656;
    *(uint8_t*)0x7fff001feff2 = t657;
    *(uint8_t*)0x7fff001feff1 = t658;
    *(uint64_t*)0x7fff001feff0 = v8632;

    // 0x1801f5528: push rsi
    *(uint8_t*)0x7fff001fefef = t659;
    *(uint8_t*)0x7fff001fefee = t660;
    *(uint8_t*)0x7fff001fefed = t661;
    *(uint8_t*)0x7fff001fefec = t662;
    *(uint8_t*)0x7fff001fefeb = t663;
    *(uint8_t*)0x7fff001fefea = t664;
    *(uint8_t*)0x7fff001fefe9 = t665;
    *(uint64_t*)0x7fff001fefe8 = v8648;

    // 0x1801f5529: push rdi
    *(uint8_t*)0x7fff001fefe7 = t666;
    *(uint8_t*)0x7fff001fefe6 = t667;
    *(uint8_t*)0x7fff001fefe5 = t668;
    *(uint8_t*)0x7fff001fefe4 = t669;
    *(uint8_t*)0x7fff001fefe3 = t670;
    *(uint8_t*)0x7fff001fefe2 = t671;
    *(uint8_t*)0x7fff001fefe1 = t672;
    *(uint64_t*)0x7fff001fefe0 = v8606;

    // 0x1801f552a: push rbx
    *(uint8_t*)0x7fff001fefdf = t673;
    *(uint8_t*)0x7fff001fefde = t674;
    *(uint8_t*)0x7fff001fefdd = t675;
    *(uint8_t*)0x7fff001fefdc = t676;
    *(uint8_t*)0x7fff001fefdb = t677;
    *(uint8_t*)0x7fff001fefda = t678;
    *(uint8_t*)0x7fff001fefd9 = t679;
    *(uint64_t*)0x7fff001fefd8 = v8640;

    // 0x1801f555d: cmp rcx, qword ptr [r8 + 8]
    *(bytes<0>*)<sym> = v8779;

    // 0x1801f5567: test rax, rax
    *(bytes<0>*)<sym> = v8742;

    // 0x1803dee77: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xee;
    *(uint64_t*)0x7fff001fee38 = 0x1803dee7c;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t680;
    *(uint8_t*)0x7fff001fee4e = t681;
    *(uint8_t*)0x7fff001fee4d = t682;
    *(uint8_t*)0x7fff001fee4c = t683;
    *(uint8_t*)0x7fff001fee4b = t684;
    *(uint8_t*)0x7fff001fee4a = t685;
    *(uint8_t*)0x7fff001fee49 = t686;
    *(uint64_t*)0x7fff001fee48 = v8816;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v8798;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v8876;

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
    *(uint8_t*)0x7fff001fee7f = t687;
    *(uint8_t*)0x7fff001fee7e = t688;
    *(uint8_t*)0x7fff001fee7d = t689;
    *(uint8_t*)0x7fff001fee7c = t690;
    *(uint8_t*)0x7fff001fee7b = t691;
    *(uint8_t*)0x7fff001fee7a = t692;
    *(uint8_t*)0x7fff001fee79 = t693;
    *(uint64_t*)0x7fff001fee78 = v8612;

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
    *(uint64_t*)0x7fff001fee28 = v8890;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t694;
    *(uint8_t*)0x7fff001fee26 = t695;
    *(uint8_t*)0x7fff001fee25 = t696;
    *(uint8_t*)0x7fff001fee24 = t697;
    *(uint8_t*)0x7fff001fee23 = t698;
    *(uint8_t*)0x7fff001fee22 = t699;
    *(uint8_t*)0x7fff001fee21 = t700;
    *(uint64_t*)0x7fff001fee20 = v8813;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v9001;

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
    *(uint64_t*)0x7fff001feeb8 = v8779;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v8744;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8624;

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
    *(uint8_t*)0x7fff001feee7 = t701;
    *(uint8_t*)0x7fff001feee6 = t702;
    *(uint8_t*)0x7fff001feee5 = t703;
    *(uint8_t*)0x7fff001feee4 = t704;
    *(uint8_t*)0x7fff001feee3 = t705;
    *(uint8_t*)0x7fff001feee2 = t706;
    *(uint8_t*)0x7fff001feee1 = t707;
    *(uint64_t*)0x7fff001feee0 = v8628;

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
    *(uint8_t*)0x7fff001feeff = t708;
    *(uint8_t*)0x7fff001feefe = t709;
    *(uint8_t*)0x7fff001feefd = t710;
    *(uint8_t*)0x7fff001feefc = t711;
    *(uint8_t*)0x7fff001feefb = t712;
    *(uint8_t*)0x7fff001feefa = t713;
    *(uint8_t*)0x7fff001feef9 = t714;
    *(uint64_t*)0x7fff001feef8 = v8822;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v9017;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v9165;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t715;
    *(uint8_t*)0x7fff001fef0e = t716;
    *(uint8_t*)0x7fff001fef0d = t717;
    *(uint8_t*)0x7fff001fef0c = t718;
    *(uint8_t*)0x7fff001fef0b = t719;
    *(uint8_t*)0x7fff001fef0a = t720;
    *(uint8_t*)0x7fff001fef09 = t721;
    *(uint64_t*)0x7fff001fef08 = v8770;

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
    *(uint8_t*)0x7fff001fef37 = t722;
    *(uint8_t*)0x7fff001fef36 = t723;
    *(uint8_t*)0x7fff001fef35 = t724;
    *(uint8_t*)0x7fff001fef34 = t725;
    *(uint8_t*)0x7fff001fef33 = t726;
    *(uint8_t*)0x7fff001fef32 = t727;
    *(uint8_t*)0x7fff001fef31 = t728;
    *(uint64_t*)0x7fff001fef30 = v9014;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8642;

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
    *(uint8_t*)0x7fff001fef67 = t729;
    *(uint8_t*)0x7fff001fef66 = t730;
    *(uint8_t*)0x7fff001fef65 = t731;
    *(uint8_t*)0x7fff001fef64 = t732;
    *(uint8_t*)0x7fff001fef63 = t733;
    *(uint8_t*)0x7fff001fef62 = t734;
    *(uint8_t*)0x7fff001fef61 = t735;
    *(uint64_t*)0x7fff001fef60 = v8819;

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
    *(uint8_t*)0x7fff001fef7f = t736;
    *(uint8_t*)0x7fff001fef7e = t737;
    *(uint8_t*)0x7fff001fef7d = t738;
    *(uint8_t*)0x7fff001fef7c = t739;
    *(uint8_t*)0x7fff001fef7b = t740;
    *(uint8_t*)0x7fff001fef7a = t741;
    *(uint8_t*)0x7fff001fef79 = t742;
    *(uint64_t*)0x7fff001fef78 = v8652;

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
    *(uint64_t*)0x7fff001fefb0 = v9178;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t743;
    *(uint8_t*)0x7fff001fefbe = t744;
    *(uint8_t*)0x7fff001fefbd = t745;
    *(uint8_t*)0x7fff001fefbc = t746;
    *(uint8_t*)0x7fff001fefbb = t747;
    *(uint8_t*)0x7fff001fefba = t748;
    *(uint8_t*)0x7fff001fefb9 = t749;
    *(uint64_t*)0x7fff001fefb8 = v8662;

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
    *(uint64_t*)0x7fff001fefd0 = v8666;

    // 0x1803dee86: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9444;

    // 0x180d0fc21: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9477;

    // 0x180d0fc2f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9496;

    // 0x180d0fc41: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v9509;

    // 0x180d0fc56: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v9524;

    // 0x18108817e: push rbp
    *(uint8_t*)0x7fff001fee37 = t743;
    *(uint8_t*)0x7fff001fee36 = t744;
    *(uint8_t*)0x7fff001fee35 = t745;
    *(uint8_t*)0x7fff001fee34 = t746;
    *(uint8_t*)0x7fff001fee33 = t747;
    *(uint8_t*)0x7fff001fee32 = t748;
    *(uint8_t*)0x7fff001fee31 = t749;
    *(uint64_t*)0x7fff001fee30 = v8662;

    // 0x18108823a: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v9663;

    // 0x18108825f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t750;
    *(uint8_t*)0x7fff001fee26 = t751;
    *(uint8_t*)0x7fff001fee25 = t752;
    *(uint8_t*)0x7fff001fee24 = t753;
    *(uint8_t*)0x7fff001fee23 = t754;
    *(uint8_t*)0x7fff001fee22 = t755;
    *(uint8_t*)0x7fff001fee21 = t756;
    *(uint64_t*)0x7fff001fee20 = v9783;

    // 0x18108827d: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v9719;

    // 0x1810882cf: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810882e1: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v9944;

    // 0x1810882f3: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v9589;

    // 0x1810882f7: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xbce70701b38c3e6d;

    // 0x18108830b: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xbce70701b38c3e6e;

    // 0x18108831c: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t757;
    *(uint8_t*)0x7fff001fee2e = t758;
    *(uint8_t*)0x7fff001fee2d = t759;
    *(uint8_t*)0x7fff001fee2c = t760;
    *(uint8_t*)0x7fff001fee2b = t761;
    *(uint8_t*)0x7fff001fee2a = t762;
    *(uint8_t*)0x7fff001fee29 = t763;
    *(uint64_t*)0x7fff001fee28 = v10012;

    // 0x18108832c: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t764;
    *(uint8_t*)0x7fff001fed8e = t765;
    *(uint8_t*)0x7fff001fed8d = t766;
    *(uint8_t*)0x7fff001fed8c = t767;
    *(uint8_t*)0x7fff001fed8b = t768;
    *(uint8_t*)0x7fff001fed8a = t769;
    *(uint8_t*)0x7fff001fed89 = t770;
    *(uint64_t*)0x7fff001fed88 = v9587;

    // 0x1810883c6: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v10149;

    // 0x1810883ef: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v10205;

    // 0x181088444: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v10381;

    // 0x1810884b3: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x48ae792f3bad0825;

    // 0x1810884c7: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v10396;

    // 0x1810884f0: mov qword ptr [rbp - 0xc0], r14
    *(uint64_t*)0x7fff001fed70 = v10008;

    // 0x1810884fa: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v10443;

    // 0x18108850b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4b63f45bfc1ec479;

    // 0x181088548: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd49c0583ab48a3d0;

    // 0x18108855c: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v10718;

    // 0x181088566: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v10738;

    // 0x181088594: mov qword ptr [rbp - 0x138], r8
    *(uint64_t*)0x7fff001fecf8 = v10320;

    // 0x1810885a0: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v10808;

    // 0x1810885aa: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v10823;

    // 0x1810885b5: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t771;
    *(uint8_t*)0x7fff001fedde = t772;
    *(uint8_t*)0x7fff001feddd = t773;
    *(uint8_t*)0x7fff001feddc = t774;
    *(uint8_t*)0x7fff001feddb = t775;
    *(uint8_t*)0x7fff001fedda = t776;
    *(uint8_t*)0x7fff001fedd9 = t777;
    *(uint64_t*)0x7fff001fedd8 = v10836;

    // 0x1810885bd: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v10849;

    // 0x1810885c8: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v10862;

    // 0x1810885d3: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v10875;

    // 0x1810885de: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t778;
    *(uint8_t*)0x7fff001fedc6 = t779;
    *(uint8_t*)0x7fff001fedc5 = t780;
    *(uint8_t*)0x7fff001fedc4 = t781;
    *(uint8_t*)0x7fff001fedc3 = t782;
    *(uint8_t*)0x7fff001fedc2 = t783;
    *(uint8_t*)0x7fff001fedc1 = t784;
    *(uint64_t*)0x7fff001fedc0 = v10888;

    // 0x1810885e9: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t785;
    *(uint8_t*)0x7fff001fedb6 = t786;
    *(uint8_t*)0x7fff001fedb5 = t787;
    *(uint8_t*)0x7fff001fedb4 = t788;
    *(uint8_t*)0x7fff001fedb3 = t789;
    *(uint8_t*)0x7fff001fedb2 = t790;
    *(uint8_t*)0x7fff001fedb1 = t791;
    *(uint64_t*)0x7fff001fedb0 = v10901;

    // 0x1810885f4: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t792;
    *(uint8_t*)0x7fff001fee16 = t793;
    *(uint8_t*)0x7fff001fee15 = t794;
    *(uint8_t*)0x7fff001fee14 = t795;
    *(uint8_t*)0x7fff001fee13 = t796;
    *(uint8_t*)0x7fff001fee12 = t797;
    *(uint8_t*)0x7fff001fee11 = t798;
    *(uint64_t*)0x7fff001fee10 = v10914;

    // 0x1810885ff: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v10927;

    // 0x181088696: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v10942;

    // 0x1810886a4: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v11097;

    // 0x1810886ba: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v11025;

    // 0x1810886c8: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v11141;

    // 0x1810886d2: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x3ffb669;

    // 0x1810886db: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x4997;

    // 0x181088704: mov qword ptr [rbp - 0x108], r11
    *(uint64_t*)0x7fff001fed28 = v11239;

    // 0x18108870f: mov qword ptr [rbp - 0x118], r8
    *(uint64_t*)0x7fff001fed18 = v11257;

    // 0x181088719: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x5f;

    // 0x181088723: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3ffffa1;

    // 0x181088737: test r12d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3ffffa0;

    // 0x18108884c: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108885f: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v11681;

    // 0x1810888a9: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v11768;

    // 0x181088940: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v11955;

    // 0x1810889c5: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v12114;

    // 0x1810889d6: mov qword ptr [rbp - 0xd0], r14
    *(uint64_t*)0x7fff001fed60 = v11825;

    // 0x181088a15: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v12212;

    // 0x181088a63: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe023d35fe1ab4ec7;

    // 0x181088a6a: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v12323;

    // 0x181088aa0: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v12380;

    // 0x181088aae: mov qword ptr [rbp - 0x128], r11
    *(uint64_t*)0x7fff001fed08 = v12409;

    // 0x181088af9: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v12498;

    // 0x181088b7e: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v12656;

    // 0x181088ba6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181088bea: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181088c2a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181088c3b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v12870;

    // 0x181088c7d: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v12954;

    // 0x181088ca4: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v12901;

    // 0x181088cab: cmp qword ptr [rbp - 0x38], 0
    *(bytes<0>*)<sym> = v10738;

    // 0x181088cf5: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v13104;

    // 0x181088d42: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v13215;

    // 0x181088d4f: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v13046;

    // 0x181088d98: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v13348;

    // 0x181088dcc: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t799;
    *(uint8_t*)0x7fff001fedde = t800;
    *(uint8_t*)0x7fff001feddd = t801;
    *(uint8_t*)0x7fff001feddc = t802;
    *(uint8_t*)0x7fff001feddb = t803;
    *(uint8_t*)0x7fff001fedda = t804;
    *(uint8_t*)0x7fff001fedd9 = t805;
    *(uint64_t*)0x7fff001fedd8 = v13424;

    // 0x181088e12: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xffffb669;

    // 0x181088e1a: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xfd64db40;

    // 0x181088e5d: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x60;

    // 0x181088e6a: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x60;

    // 0x181088e7f: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0xffffff6d;

    // 0x181088ec3: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v13818;

    // 0x181088eee: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x4997;

    // 0x181088ef6: test ecx, ecx
    *(bytes<0>*)<sym> = 0x4997;

    // 0x181088f2c: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x3ffffa0;

    // 0x181088f36: test r12d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x60;

    // 0x181088f48: test r9d, r9d
    *(bytes<0>*)<sym> = 0x3ffffa0;

    // 0x181088fc3: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t806;
    *(uint8_t*)0x7fff001fedc6 = t807;
    *(uint8_t*)0x7fff001fedc5 = t808;
    *(uint8_t*)0x7fff001fedc4 = t809;
    *(uint8_t*)0x7fff001fedc3 = t810;
    *(uint8_t*)0x7fff001fedc2 = t811;
    *(uint8_t*)0x7fff001fedc1 = t812;
    *(uint64_t*)0x7fff001fedc0 = v14235;

    // 0x181088fd5: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v14268;

    // 0x181088ff7: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t813;
    *(uint8_t*)0x7fff001fedb6 = t814;
    *(uint8_t*)0x7fff001fedb5 = t815;
    *(uint8_t*)0x7fff001fedb4 = t816;
    *(uint8_t*)0x7fff001fedb3 = t817;
    *(uint8_t*)0x7fff001fedb2 = t818;
    *(uint8_t*)0x7fff001fedb1 = t819;
    *(uint64_t*)0x7fff001fedb0 = v14331;

    // 0x18108900d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t820;
    *(uint8_t*)0x7fff001fee16 = t821;
    *(uint8_t*)0x7fff001fee15 = t822;
    *(uint8_t*)0x7fff001fee14 = t823;
    *(uint8_t*)0x7fff001fee13 = t824;
    *(uint8_t*)0x7fff001fee12 = t825;
    *(uint8_t*)0x7fff001fee11 = t826;
    *(uint64_t*)0x7fff001fee10 = v14366;

    // 0x18108910d: and r10d, eax
    *(bytes<0>*)<sym> = t827;

    // 0x181089110: lea r14d, [r8 + rsi]
    *(bytes<0>*)<sym> = t828;

    // 0x181089114: and r14d, eax
    *(bytes<0>*)<sym> = t829;

    // 0x18108911e: mov ebx, r15d
    *(bytes<0>*)<sym> = t830;

    // 0x181089121: and ebx, eax
    *(bytes<0>*)<sym> = t831;

    // 0x18108912d: cmp r10d, r14d
    *(bytes<0>*)<sym> = t832;

    // 0x181089134: add r9d, r13d
    *(bytes<0>*)<sym> = t833;

    // 0x181089137: add r15d, r9d
    *(bytes<0>*)<sym> = t834;

    // 0x18108913a: and eax, r15d
    *(bytes<0>*)<sym> = t835;

    // 0x18108914f: cmp ebx, eax
    *(bytes<0>*)<sym> = t836;

    // 0x18108915c: mov qword ptr [rax], rsi
    *(uint64_t*)0x7fff001fee40 = v14764;

    // 0x181089163: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t837;
    *(uint8_t*)0x7fff001fee4e = t838;
    *(uint8_t*)0x7fff001fee4d = t839;
    *(uint8_t*)0x7fff001fee4c = t840;
    *(uint8_t*)0x7fff001fee4b = t841;
    *(uint8_t*)0x7fff001fee4a = t842;
    *(uint8_t*)0x7fff001fee49 = t843;
    *(uint64_t*)0x7fff001fee48 = v14777;

    // 0x18108916e: mov qword ptr [rax + 0x10], rsi
    *(uint64_t*)0x7fff001fee50 = v14790;

    // 0x181089176: mov qword ptr [rax + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v14803;

    // 0x18108917e: mov qword ptr [rax + 0x80], rsi
    *(uint64_t*)0x7fff001feec0 = v14816;

    // 0x181089189: mov qword ptr [rax + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t844;
    *(uint8_t*)0x7fff001feee6 = t845;
    *(uint8_t*)0x7fff001feee5 = t846;
    *(uint8_t*)0x7fff001feee4 = t847;
    *(uint8_t*)0x7fff001feee3 = t848;
    *(uint8_t*)0x7fff001feee2 = t849;
    *(uint8_t*)0x7fff001feee1 = t850;
    *(uint64_t*)0x7fff001feee0 = v14829;

    // 0x181089194: mov qword ptr [rax + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t851;
    *(uint8_t*)0x7fff001fef36 = t852;
    *(uint8_t*)0x7fff001fef35 = t853;
    *(uint8_t*)0x7fff001fef34 = t854;
    *(uint8_t*)0x7fff001fef33 = t855;
    *(uint8_t*)0x7fff001fef32 = t856;
    *(uint8_t*)0x7fff001fef31 = t857;
    *(uint64_t*)0x7fff001fef30 = v14842;

    // 0x18108919f: mov qword ptr [rax + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t858;
    *(uint8_t*)0x7fff001fef66 = t859;
    *(uint8_t*)0x7fff001fef65 = t860;
    *(uint8_t*)0x7fff001fef64 = t861;
    *(uint8_t*)0x7fff001fef63 = t862;
    *(uint8_t*)0x7fff001fef62 = t863;
    *(uint8_t*)0x7fff001fef61 = t864;
    *(uint64_t*)0x7fff001fef60 = v14855;

    // 0x1810891a6: mov qword ptr [rax + 0x170], r11
    *(uint64_t*)0x7fff001fefb0 = v14403;

    // 0x1810891b3: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t865;

    // 0x1810891d3: movzx esi, r13b
    *(bytes<0>*)<sym> = t866;
    *(bytes<0>*)<sym> = t867;

    // 0x181089248: mov qword ptr [r11 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v15063;

    // 0x181089304: mov qword ptr [r11 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v15260;

    // 0x18108936c: mov qword ptr [r11 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v15365;

    // 0x1810893ec: mov qword ptr [r11 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v15506;

    // 0x180b9e105: push rbp
    *(uint8_t*)0x7fff001fee37 = t868;
    *(uint8_t*)0x7fff001fee36 = t869;
    *(uint8_t*)0x7fff001fee35 = t870;
    *(uint8_t*)0x7fff001fee34 = t871;
    *(uint8_t*)0x7fff001fee33 = t872;
    *(uint8_t*)0x7fff001fee32 = t873;
    *(uint8_t*)0x7fff001fee31 = t874;
    *(uint64_t*)0x7fff001fee30 = v15745;

    // 0x180b9e114: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v15772;

    // 0x180b9e120: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v15785;

    // 0x180b9e129: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t875;
    *(uint8_t*)0x7fff001fece6 = t876;
    *(uint8_t*)0x7fff001fece5 = t877;
    *(uint8_t*)0x7fff001fece4 = t878;
    *(uint8_t*)0x7fff001fece3 = t879;
    *(uint8_t*)0x7fff001fece2 = t880;
    *(uint8_t*)0x7fff001fece1 = t881;
    *(uint64_t*)0x7fff001fece0 = v15798;

    // 0x180b9e135: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x7f;
    *(uint8_t*)0x7fff001fecc2 = 0xff;
    *(uint8_t*)0x7fff001fecc1 = 0xb6;
    *(uint64_t*)0x7fff001fecc0 = v15811;

    // 0x180b9e156: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1738a33f2c82c8e5;

    // 0x180b9e16a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1738a33f2c82c8e6;

    // 0x180b9e17b: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t882;
    *(uint8_t*)0x7fff001fecee = t883;
    *(uint8_t*)0x7fff001feced = t884;
    *(uint8_t*)0x7fff001fecec = t885;
    *(uint8_t*)0x7fff001feceb = t886;
    *(uint8_t*)0x7fff001fecea = t887;
    *(uint8_t*)0x7fff001fece9 = t888;
    *(uint64_t*)0x7fff001fece8 = v15824;

    // 0x180b9e185: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t889;
    *(uint8_t*)0x7fff001fee26 = t890;
    *(uint8_t*)0x7fff001fee25 = t891;
    *(uint8_t*)0x7fff001fee24 = t892;
    *(uint8_t*)0x7fff001fee23 = t893;
    *(uint8_t*)0x7fff001fee22 = t894;
    *(uint8_t*)0x7fff001fee21 = t895;
    *(uint64_t*)0x7fff001fee20 = v15878;

    // 0x180b9e1ae: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x94;
    *(uint8_t*)0x7fff001fed06 = 0xd0;
    *(uint8_t*)0x7fff001fed05 = 0x49;
    *(uint8_t*)0x7fff001fed04 = 0xbb;
    *(uint8_t*)0x7fff001fed03 = 0x13;
    *(uint8_t*)0x7fff001fed02 = 0x31;
    *(uint8_t*)0x7fff001fed01 = 0x11;
    *(uint64_t*)0x7fff001fed00 = v15924;

    // 0x180b9e1c1: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t896;
    *(uint8_t*)0x7fff001fecfe = t897;
    *(uint8_t*)0x7fff001fecfd = t898;
    *(uint8_t*)0x7fff001fecfc = t899;
    *(uint8_t*)0x7fff001fecfb = t900;
    *(uint8_t*)0x7fff001fecfa = t901;
    *(uint8_t*)0x7fff001fecf9 = t902;
    *(uint64_t*)0x7fff001fecf8 = v15941;

    // 0x180b9e1d0: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t903;
    *(uint8_t*)0x7fff001fee0e = t904;
    *(uint8_t*)0x7fff001fee0d = t905;
    *(uint8_t*)0x7fff001fee0c = t906;
    *(uint8_t*)0x7fff001fee0b = t907;
    *(uint8_t*)0x7fff001fee0a = t908;
    *(uint8_t*)0x7fff001fee09 = t909;
    *(uint64_t*)0x7fff001fee08 = v15954;

    // 0x180b9e1e4: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t910;
    *(uint8_t*)0x7fff001fecf6 = t911;
    *(uint8_t*)0x7fff001fecf5 = t912;
    *(uint8_t*)0x7fff001fecf4 = t913;
    *(uint8_t*)0x7fff001fecf3 = t914;
    *(uint8_t*)0x7fff001fecf2 = t915;
    *(uint8_t*)0x7fff001fecf1 = t916;
    *(uint64_t*)0x7fff001fecf0 = v15969;

    // 0x180b9e1f3: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v15982;

    // 0x180b9e202: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v15995;

    // 0x180b9e211: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v16008;

    // 0x180b9e220: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v16021;

    // 0x180b9e22f: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0xcd;
    *(uint8_t*)0x7fff001fecce = 0xb6;
    *(uint8_t*)0x7fff001feccd = 0x58;
    *(uint8_t*)0x7fff001feccc = 0xf4;
    *(uint8_t*)0x7fff001feccb = 0x5a;
    *(uint8_t*)0x7fff001fecca = 0x66;
    *(uint8_t*)0x7fff001fecc9 = 0xfc;
    *(uint64_t*)0x7fff001fecc8 = v16034;

    // 0x180b9e23e: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v16047;

    // 0x180b9e2c6: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b9e2cc: mov dword ptr [rbp - 0x90], ebx
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x180b9e2e2: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v16115;

    // 0x180b9e30b: mov qword ptr [rbp - 0x110], r13
    *(uint64_t*)0x7fff001fed20 = v16193;

    // 0x180b9e31e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b9e328: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v16322;

    // 0x180b9e36a: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b9e376: mov dword ptr [rbp - 0x8c], esi
    *(uint32_t*)0x7fff001feda4 = 0x1;

    // 0x180b9e400: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v16425;

    // 0x180b9e407: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v15859;

    // 0x180b9e423: mov qword ptr [rsi + rdx], rcx
    *(uint64_t*)0x7fff001fecb8 = v16606;

    // 0x180b9e437: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t917;
    *(uint8_t*)0x7fff001fedfe = t918;
    *(uint8_t*)0x7fff001fedfd = t919;
    *(uint8_t*)0x7fff001fedfc = t920;
    *(uint8_t*)0x7fff001fedfb = t921;
    *(uint8_t*)0x7fff001fedfa = t922;
    *(uint8_t*)0x7fff001fedf9 = t923;
    *(uint64_t*)0x7fff001fedf8 = v16514;

    // 0x180b9e45e: mov qword ptr [rbp - 0x120], r11
    *(uint64_t*)0x7fff001fed10 = v16600;

    // 0x180b9e476: cmp r8, rsi
    *(bytes<0>*)<sym> = v16717;

    // 0x180b9e47d: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180b9e4f9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b9e502: mov dword ptr [rbp - 0x88], esi
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x1;

    // 0x180b9e515: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v16771;

    // 0x180b9e53e: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v16887;

    // 0x180b9e551: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b9e55b: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v17016;

    // 0x180b9e5a0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b9e5a9: mov dword ptr [rbp - 0x84], esi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint32_t*)0x7fff001fedac = 0x1;

    // 0x180b9e5c8: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v17146;

    // 0x180b9e646: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t924;
    *(uint8_t*)0x7fff001fee16 = t925;
    *(uint8_t*)0x7fff001fee15 = t926;
    *(uint8_t*)0x7fff001fee14 = t927;
    *(uint8_t*)0x7fff001fee13 = t928;
    *(uint8_t*)0x7fff001fee12 = t929;
    *(uint8_t*)0x7fff001fee11 = t930;
    *(uint64_t*)0x7fff001fee10 = v17295;

    // 0x180b9e678: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed30 = v15735;

    // 0x180b9e682: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b9e68c: cmp rsi, r10
    *(bytes<0>*)<sym> = v17321;

    // 0x180b9e6a4: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v17438;

    // 0x180b9e70d: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t931;
    *(uint8_t*)0x7fff001fede6 = t932;
    *(uint8_t*)0x7fff001fede5 = t933;
    *(uint8_t*)0x7fff001fede4 = t934;
    *(uint8_t*)0x7fff001fede3 = t935;
    *(uint8_t*)0x7fff001fede2 = t936;
    *(uint8_t*)0x7fff001fede1 = t937;
    *(uint64_t*)0x7fff001fede0 = v17556;

    // 0x180b9e727: cmp rax, r10
    *(bytes<0>*)<sym> = v17573;

    // 0x180b9e733: cmp rax, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b9e745: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v17645;

    // 0x180b9e756: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v17185;

    // 0x180b9e7b4: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t938;
    *(uint8_t*)0x7fff001fed66 = t939;
    *(uint8_t*)0x7fff001fed65 = t940;
    *(uint8_t*)0x7fff001fed64 = t941;
    *(uint8_t*)0x7fff001fed63 = t942;
    *(uint8_t*)0x7fff001fed62 = t943;
    *(uint8_t*)0x7fff001fed61 = t944;
    *(uint64_t*)0x7fff001fed60 = v17774;

    // 0x180b9e7d3: cmp r12, r10
    *(bytes<0>*)<sym> = v17793;

    // 0x180b9e7e0: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b9e84e: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t945;
    *(uint8_t*)0x7fff001fed6e = t946;
    *(uint8_t*)0x7fff001fed6d = t947;
    *(uint8_t*)0x7fff001fed6c = t948;
    *(uint8_t*)0x7fff001fed6b = t949;
    *(uint8_t*)0x7fff001fed6a = t950;
    *(uint8_t*)0x7fff001fed69 = t951;
    *(uint64_t*)0x7fff001fed68 = v17980;

    // 0x180b9e85e: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b9e867: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b9e919: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v18235;

    // 0x180b9e942: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v18286;

    // 0x180b9e98a: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v18373;

    // 0x180b9e9ce: cmp r12, rax
    *(bytes<0>*)<sym> = 0x48317b64b9114256;

    // 0x180b9e9d4: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v18468;

    // 0x180b9e9e0: mov dword ptr [rbp - 0x7c], edx
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x180b9e9ee: mov dword ptr [rbp - 0x80], eax
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x180b9eaa1: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v18706;

    // 0x180b9eaef: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6dbb5031c2eb33d;

    // 0x180b9eb1f: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v18863;

    // 0x180b9eb2d: mov qword ptr [rbp - 0xf8], r14
    *(uint64_t*)0x7fff001fed38 = v18894;

    // 0x180b9ec33: mov qword ptr [rcx + r15], rsi
    *(uint64_t*)0x7fff001fecb8 = v19185;

    // 0x180b9ec4d: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc9446d225c2e4ab6;

    // 0x180b9ec7e: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v19277;

    // 0x180b9ec8c: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0xfa;
    *(uint8_t*)0x7fff001fed5e = 0xc5;
    *(uint8_t*)0x7fff001fed5d = 0x7c;
    *(uint8_t*)0x7fff001fed5c = 0x9a;
    *(uint8_t*)0x7fff001fed5b = 0xd6;
    *(uint8_t*)0x7fff001fed5a = 0xfd;
    *(uint8_t*)0x7fff001fed59 = 0x93;
    *(uint64_t*)0x7fff001fed58 = v19306;

    // 0x180b9ed16: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v19470;

    // 0x180b9ed38: cmp rbx, rcx
    *(bytes<0>*)<sym> = t952;

    // 0x180b9ed3f: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = t953;
    *(uint8_t*)0x7fff001fee2f = t953;

    // 0x180b9ed70: mov qword ptr [rcx + r15], r12
    *(uint64_t*)0x7fff001fecb8 = v19567;

    // 0x180b9ed88: cmp r14, rcx
    *(bytes<0>*)<sym> = t954;

    // 0x180b9edcc: cmp r14, rcx
    *(bytes<0>*)<sym> = t955;

    // 0x180b9edfe: mov qword ptr [r14 + r15], r10
    *(uint64_t*)0x7fff001fecb8 = v17865;

    // 0x180b9ee09: mov qword ptr [r10 + r15], r11
    *(uint8_t*)0x7fff001fecbf = 0x62;
    *(uint8_t*)0x7fff001fecbe = 0x9c;
    *(uint8_t*)0x7fff001fecbd = 0xa2;
    *(uint8_t*)0x7fff001fecbc = 0x84;
    *(uint8_t*)0x7fff001fecbb = 0x5f;
    *(uint8_t*)0x7fff001fecba = 0xe0;
    *(uint8_t*)0x7fff001fecb9 = 0x30;
    *(uint64_t*)0x7fff001fecb8 = v18109;

    // 0x180b9ee65: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v19843;

    // 0x180b9ee6f: movzx ecx, r12b
    *(bytes<0>*)<sym> = t956;
    *(bytes<0>*)<sym> = t957;

    // 0x180b9ee77: and ecx, r13d
    *(bytes<0>*)<sym> = t958;

    // 0x180b9ef1c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t959;
    *(uint8_t*)0x7fff001fedd6 = t960;
    *(uint8_t*)0x7fff001fedd5 = t961;
    *(uint8_t*)0x7fff001fedd4 = t962;
    *(uint8_t*)0x7fff001fedd3 = t963;
    *(uint8_t*)0x7fff001fedd2 = t964;
    *(uint8_t*)0x7fff001fedd1 = t965;
    *(uint64_t*)0x7fff001fedd0 = v20087;

    // 0x180b9ef7b: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v20003;

    // 0x180b9ef82: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v20076;

    // 0x180b9ef8d: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t966;
    *(uint8_t*)0x7fff001fee0e = t967;
    *(uint8_t*)0x7fff001fee0d = t968;
    *(uint8_t*)0x7fff001fee0c = t969;
    *(uint8_t*)0x7fff001fee0b = t970;
    *(uint8_t*)0x7fff001fee0a = t971;
    *(uint8_t*)0x7fff001fee09 = t972;
    *(uint64_t*)0x7fff001fee08 = v19895;

    // 0x180b9ef9a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v20251;

    // 0x180b9efac: mov qword ptr [r13], r10
    *(uint8_t*)0x7fff001fee47 = t973;
    *(uint8_t*)0x7fff001fee46 = t974;
    *(uint8_t*)0x7fff001fee45 = t975;
    *(uint8_t*)0x7fff001fee44 = t976;
    *(uint8_t*)0x7fff001fee43 = t977;
    *(uint8_t*)0x7fff001fee42 = t978;
    *(uint8_t*)0x7fff001fee41 = t979;
    *(uint64_t*)0x7fff001fee40 = v20095;

    // 0x180b9efb0: mov qword ptr [r13 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v20315;

    // 0x180b9eff8: mov qword ptr [r13 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t980;
    *(uint8_t*)0x7fff001fee7e = t981;
    *(uint8_t*)0x7fff001fee7d = t982;
    *(uint8_t*)0x7fff001fee7c = t983;
    *(uint8_t*)0x7fff001fee7b = t984;
    *(uint8_t*)0x7fff001fee7a = t985;
    *(uint8_t*)0x7fff001fee79 = t986;
    *(uint64_t*)0x7fff001fee78 = v20403;

    // 0x180b9f01f: mov qword ptr [r13 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t987;
    *(uint8_t*)0x7fff001feec6 = t988;
    *(uint8_t*)0x7fff001feec5 = t989;
    *(uint8_t*)0x7fff001feec4 = t990;
    *(uint8_t*)0x7fff001feec3 = t991;
    *(uint8_t*)0x7fff001feec2 = t992;
    *(uint8_t*)0x7fff001feec1 = t993;
    *(uint64_t*)0x7fff001feec0 = v20434;

    // 0x180b9f042: mov qword ptr [r13 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t994;
    *(uint8_t*)0x7fff001feee6 = t995;
    *(uint8_t*)0x7fff001feee5 = t996;
    *(uint8_t*)0x7fff001feee4 = t997;
    *(uint8_t*)0x7fff001feee3 = t998;
    *(uint8_t*)0x7fff001feee2 = t999;
    *(uint8_t*)0x7fff001feee1 = t1000;
    *(uint64_t*)0x7fff001feee0 = v20461;

    // 0x180b9f0f8: movzx eax, al
    *(bytes<0>*)<sym> = t1001;
    *(bytes<0>*)<sym> = t1002;

    // 0x180b9f0ff: and eax, r8d
    *(bytes<0>*)<sym> = t1003;

    // 0x180b9f168: mov qword ptr [r13 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t1004;
    *(uint8_t*)0x7fff001fef66 = t1005;
    *(uint8_t*)0x7fff001fef65 = t1006;
    *(uint8_t*)0x7fff001fef64 = t1007;
    *(uint8_t*)0x7fff001fef63 = t1008;
    *(uint8_t*)0x7fff001fef62 = t1009;
    *(uint8_t*)0x7fff001fef61 = t1010;
    *(uint64_t*)0x7fff001fef60 = v20570;

    // 0x180b9f16f: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v20775;

    // 0x180b9f176: mov qword ptr [r13 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v20765;

    // 0x180b9f1e1: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1011;
    *(uint8_t*)0x7fff001fefb6 = t1012;
    *(uint8_t*)0x7fff001fefb5 = t1013;
    *(uint8_t*)0x7fff001fefb4 = t1014;
    *(uint8_t*)0x7fff001fefb3 = t1015;
    *(uint8_t*)0x7fff001fefb2 = t1016;
    *(uint8_t*)0x7fff001fefb1 = t1017;
    *(uint64_t*)0x7fff001fefb0 = v20904;

    // 0x180b9f2d4: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1018;
    *(uint8_t*)0x7fff001fefde = t1019;
    *(uint8_t*)0x7fff001fefdd = t1020;
    *(uint8_t*)0x7fff001fefdc = t1021;
    *(uint8_t*)0x7fff001fefdb = t1022;
    *(uint8_t*)0x7fff001fefda = t1023;
    *(uint8_t*)0x7fff001fefd9 = t1024;
    *(uint64_t*)0x7fff001fefd8 = v21193;

    // 0x180b9f3e2: mov qword ptr [r13 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xc3;
    *(uint8_t*)0x7fff001fefe6 = 0xcc;
    *(uint8_t*)0x7fff001fefe5 = 0x48;
    *(uint8_t*)0x7fff001fefe4 = 0x94;
    *(uint8_t*)0x7fff001fefe3 = 0xbd;
    *(uint8_t*)0x7fff001fefe2 = 0x1f;
    *(uint8_t*)0x7fff001fefe1 = 0xb5;
    *(uint64_t*)0x7fff001fefe0 = v21522;

    // 0x180b9f41f: mov qword ptr [r13 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x14;
    *(uint8_t*)0x7fff001fefee = 0x30;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0xb2;
    *(uint8_t*)0x7fff001fefeb = 0x64;
    *(uint8_t*)0x7fff001fefea = 0x95;
    *(uint8_t*)0x7fff001fefe9 = 0x7e;
    *(uint64_t*)0x7fff001fefe8 = v21583;

    // 0x180b9f43a: mov qword ptr [r13 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0x8e;
    *(uint8_t*)0x7fff001feff6 = 0x5b;
    *(uint8_t*)0x7fff001feff5 = 0xb8;
    *(uint8_t*)0x7fff001feff4 = 0x32;
    *(uint8_t*)0x7fff001feff3 = 0x5a;
    *(uint8_t*)0x7fff001feff2 = 0xff;
    *(uint8_t*)0x7fff001feff1 = 0xd8;
    *(uint64_t*)0x7fff001feff0 = v21616;

    // 0x180c8e351: push rbp
    *(uint8_t*)0x7fff001fee37 = t1025;
    *(uint8_t*)0x7fff001fee36 = t1026;
    *(uint8_t*)0x7fff001fee35 = t1027;
    *(uint8_t*)0x7fff001fee34 = t1028;
    *(uint8_t*)0x7fff001fee33 = t1029;
    *(uint8_t*)0x7fff001fee32 = t1030;
    *(uint8_t*)0x7fff001fee31 = t1031;
    *(uint64_t*)0x7fff001fee30 = v21804;

    // 0x180c8e36c: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t1032;
    *(uint8_t*)0x7fff001fedc6 = t1033;
    *(uint8_t*)0x7fff001fedc5 = t1034;
    *(uint8_t*)0x7fff001fedc4 = t1035;
    *(uint8_t*)0x7fff001fedc3 = t1036;
    *(uint8_t*)0x7fff001fedc2 = t1037;
    *(uint8_t*)0x7fff001fedc1 = t1038;
    *(uint64_t*)0x7fff001fedc0 = v21833;

    // 0x180c8e391: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf82382686eaabc52;

    // 0x180c8e3a1: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t1039;
    *(uint8_t*)0x7fff001fee16 = t1040;
    *(uint8_t*)0x7fff001fee15 = t1041;
    *(uint8_t*)0x7fff001fee14 = t1042;
    *(uint8_t*)0x7fff001fee13 = t1043;
    *(uint8_t*)0x7fff001fee12 = t1044;
    *(uint8_t*)0x7fff001fee11 = t1045;
    *(uint64_t*)0x7fff001fee10 = v21878;

    // 0x180c8e3cf: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0xc3;
    *(uint8_t*)0x7fff001fee1e = 0xcc;
    *(uint8_t*)0x7fff001fee1d = 0x48;
    *(uint8_t*)0x7fff001fee1c = 0x94;
    *(uint8_t*)0x7fff001fee1b = 0xbd;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xb5;
    *(uint64_t*)0x7fff001fee18 = v21846;

    // 0x180c8e405: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v21999;

    // 0x180c8e454: cmp r8, rcx
    *(bytes<0>*)<sym> = t1046;

    // 0x180c8e48c: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t1047;
    *(uint8_t*)0x7fff001fede6 = t1048;
    *(uint8_t*)0x7fff001fede5 = t1049;
    *(uint8_t*)0x7fff001fede4 = t1050;
    *(uint8_t*)0x7fff001fede3 = t1051;
    *(uint8_t*)0x7fff001fede2 = t1052;
    *(uint8_t*)0x7fff001fede1 = t1053;
    *(uint64_t*)0x7fff001fede0 = v22025;

    // 0x180c8e49c: cmp r10, rcx
    *(bytes<0>*)<sym> = t1054;

    // 0x180c8e4b2: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t1055;
    *(uint8_t*)0x7fff001fed7e = t1056;
    *(uint8_t*)0x7fff001fed7d = t1057;
    *(uint8_t*)0x7fff001fed7c = t1058;
    *(uint8_t*)0x7fff001fed7b = t1059;
    *(uint8_t*)0x7fff001fed7a = t1060;
    *(uint8_t*)0x7fff001fed79 = t1061;
    *(uint64_t*)0x7fff001fed78 = v22119;

    // 0x180c8e4e8: cmp r10, rcx
    *(bytes<0>*)<sym> = t1062;

    // 0x180c8e4ef: movzx ecx, r15b
    *(bytes<0>*)<sym> = t1063;
    *(bytes<0>*)<sym> = t1064;

    // 0x180c8e51b: and r11d, eax
    *(bytes<0>*)<sym> = t1065;

    // 0x180c8e521: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v22356;

    // 0x180c8e56b: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t1066;
    *(uint8_t*)0x7fff001fed8e = t1067;
    *(uint8_t*)0x7fff001fed8d = t1068;
    *(uint8_t*)0x7fff001fed8c = t1069;
    *(uint8_t*)0x7fff001fed8b = t1070;
    *(uint8_t*)0x7fff001fed8a = t1071;
    *(uint8_t*)0x7fff001fed89 = t1072;
    *(uint64_t*)0x7fff001fed88 = v22310;

    // 0x180c8e5a1: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t1073;
    *(uint8_t*)0x7fff001fedee = t1074;
    *(uint8_t*)0x7fff001feded = t1075;
    *(uint8_t*)0x7fff001fedec = t1076;
    *(uint8_t*)0x7fff001fedeb = t1077;
    *(uint8_t*)0x7fff001fedea = t1078;
    *(uint8_t*)0x7fff001fede9 = t1079;
    *(uint64_t*)0x7fff001fede8 = v22432;

    // 0x180c8e5e4: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v22076;

    // 0x180c8e5f8: cmp r9, rcx
    *(bytes<0>*)<sym> = t1080;

    // 0x180c8e60c: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v22642;

    // 0x180c8e682: cmp r8, rcx
    *(bytes<0>*)<sym> = t1081;

    // 0x180c8e693: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t1082;
    *(uint8_t*)0x7fff001fed3e = t1083;
    *(uint8_t*)0x7fff001fed3d = t1084;
    *(uint8_t*)0x7fff001fed3c = t1085;
    *(uint8_t*)0x7fff001fed3b = t1086;
    *(uint8_t*)0x7fff001fed3a = t1087;
    *(uint8_t*)0x7fff001fed39 = t1088;
    *(uint64_t*)0x7fff001fed38 = v22662;

    // 0x180c8e6c1: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t1089;
    *(uint8_t*)0x7fff001fed46 = t1090;
    *(uint8_t*)0x7fff001fed45 = t1091;
    *(uint8_t*)0x7fff001fed44 = t1092;
    *(uint8_t*)0x7fff001fed43 = t1093;
    *(uint8_t*)0x7fff001fed42 = t1094;
    *(uint8_t*)0x7fff001fed41 = t1095;
    *(uint64_t*)0x7fff001fed40 = v22762;

    // 0x180c8e6d4: cmp r10, rcx
    *(bytes<0>*)<sym> = t1096;

    // 0x180c8e713: cmp r10, rcx
    *(bytes<0>*)<sym> = t1097;

    // 0x180c8e71e: and eax, ebx
    *(bytes<0>*)<sym> = t1098;

    // 0x180c8e722: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v22978;

    // 0x180c8e72d: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v22996;

    // 0x180c8e73a: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v23023;

    // 0x180c8e75c: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v21794;

    // 0x180c8e76c: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t1099;
    *(uint8_t*)0x7fff001fed1e = t1100;
    *(uint8_t*)0x7fff001fed1d = t1101;
    *(uint8_t*)0x7fff001fed1c = t1102;
    *(uint8_t*)0x7fff001fed1b = t1103;
    *(uint8_t*)0x7fff001fed1a = t1104;
    *(uint8_t*)0x7fff001fed19 = t1105;
    *(uint64_t*)0x7fff001fed18 = v23068;

    // 0x180c8e777: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t1106;
    *(uint8_t*)0x7fff001fedd6 = t1107;
    *(uint8_t*)0x7fff001fedd5 = t1108;
    *(uint8_t*)0x7fff001fedd4 = t1109;
    *(uint8_t*)0x7fff001fedd3 = t1110;
    *(uint8_t*)0x7fff001fedd2 = t1111;
    *(uint8_t*)0x7fff001fedd1 = t1112;
    *(uint64_t*)0x7fff001fedd0 = v23083;

    // 0x180c8e780: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v23096;

    // 0x180c8e789: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t1113;
    *(uint8_t*)0x7fff001fedce = t1114;
    *(uint8_t*)0x7fff001fedcd = t1115;
    *(uint8_t*)0x7fff001fedcc = t1116;
    *(uint8_t*)0x7fff001fedcb = t1117;
    *(uint8_t*)0x7fff001fedca = t1118;
    *(uint8_t*)0x7fff001fedc9 = t1119;
    *(uint64_t*)0x7fff001fedc8 = v23109;

    // 0x180c8e792: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v23122;

    // 0x180c8e79e: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v23135;

    // 0x180c8e7aa: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t1120;
    *(uint8_t*)0x7fff001fed26 = t1121;
    *(uint8_t*)0x7fff001fed25 = t1122;
    *(uint8_t*)0x7fff001fed24 = t1123;
    *(uint8_t*)0x7fff001fed23 = t1124;
    *(uint8_t*)0x7fff001fed22 = t1125;
    *(uint8_t*)0x7fff001fed21 = t1126;
    *(uint64_t*)0x7fff001fed20 = v23148;

    // 0x180c8e7b9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t1127;
    *(uint8_t*)0x7fff001fedbe = t1128;
    *(uint8_t*)0x7fff001fedbd = t1129;
    *(uint8_t*)0x7fff001fedbc = t1130;
    *(uint8_t*)0x7fff001fedbb = t1131;
    *(uint8_t*)0x7fff001fedba = t1132;
    *(uint8_t*)0x7fff001fedb9 = t1133;
    *(uint64_t*)0x7fff001fedb8 = v23161;

    // 0x180c8e7cb: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0xffffffffffffffdf = 0x0;
    *(uint8_t*)0xffffffffffffffde = 0x0;
    *(uint8_t*)0xffffffffffffffdd = 0x0;
    *(uint8_t*)0xffffffffffffffdc = 0x0;
    *(uint8_t*)0xffffffffffffffdb = 0x0;
    *(uint8_t*)0xffffffffffffffda = 0x0;
    *(uint8_t*)0xffffffffffffffd9 = 0x0;
    *(uint64_t*)0xffffffffffffffd8 = v23176;

    // 0x180c8e917: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t1134;
    *(uint8_t*)0x7fff001fed6e = t1135;
    *(uint8_t*)0x7fff001fed6d = t1136;
    *(uint8_t*)0x7fff001fed6c = t1137;
    *(uint8_t*)0x7fff001fed6b = t1138;
    *(uint8_t*)0x7fff001fed6a = t1139;
    *(uint8_t*)0x7fff001fed69 = t1140;
    *(uint64_t*)0x7fff001fed68 = v23522;

    // 0x180c8e938: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v23564;

    // 0x180c8e94c: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v23586;

    // 0x180c8e968: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180c8e973: cmp r8, rax
    *(bytes<0>*)<sym> = v23633;

    // 0x180c8e9a5: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v23749;

    // 0x180c8e9d3: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x94;
    *(uint8_t*)0x7fff001feda6 = 0xd0;
    *(uint8_t*)0x7fff001feda5 = 0x49;
    *(uint8_t*)0x7fff001feda4 = 0xbb;
    *(uint8_t*)0x7fff001feda3 = 0x13;
    *(uint8_t*)0x7fff001feda2 = 0x31;
    *(uint8_t*)0x7fff001feda1 = 0x11;
    *(uint64_t*)0x7fff001feda0 = v23814;

    // 0x180c8e9eb: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfffffffffffffff8;

    // 0x180c8e9fc: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v23631;
```
