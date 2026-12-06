# Devirtualized pseudocode — chain driver_140464e9b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140464e9b` |
| seed | `0xaa66946909cb308` |
| insns_emulated | `4000` |
| expected_insns | `1220` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14131f06b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3550 |
| raw mem_writes | 4434 |
| stmts after lifting | 7984 |
| constant-only writes before fold | 4925 |
| constant-only writes after fold  | 4925 |
| byte-stores coalesced | 448 |
| stmts killed by DCE | 4077 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0xf24a6b68c2ec59da
   rcx = 0x2a53111b17b7c8e4
   rdx = 0x95e975942c2264e1
   r12 = 0x1
   r13 = 0xbc0e7e4047147f3d
   rsp = 0x7fff001fec30
   rip = 0x14131f06f
```

## CSE common sub-expressions

```
    t1 = (v2824 - v2805)
    t2 = (v3108 + v3076)
    t3 = (v3170 + v3151)
    t4 = (v4122 - v3710)
    t5 = (v4143 + v3710)
    t6 = (v4157 - v4106)
    t7 = (v4167 - v4155)
    t8 = (v4439 + v4159)
    t9 = (v4518 - v4506)
   t10 = (v4536 + v4506)
   t11 = (v4540 + v2795)
   t12 = (v4596 + 0xffffffffffffff50)
   t13 = -(v4540)
   t14 = (v4748 - v4750)
   t15 = (v4752 + v4741)
   t16 = (v4768 + v4760)
   t17 = (v4896 - v4883)
   t18 = (v4883 + v4750)
   t19 = (v6923 ^ v6919)
   t20 = (v6925 * v6919)
   t21 = (v6936 >> 0x3c)
   t22 = (v6945 >> 0x20)
   t23 = (v6947 >> (zext<64>(extract<7:0>(v6938)) & 0x3f))
   t24 = (v6963 ^ v6961)
   t25 = (v6965 * v6961)
   t26 = (v6976 >> 0x3c)
   t27 = (v6985 >> 0x20)
   t28 = (v6987 >> (zext<64>(extract<7:0>(v6978)) & 0x3f))
   t29 = (v6954 ^ v6932)
   t30 = (v7001 * v6919)
   t31 = (v6994 ^ v6972)
   t32 = (v7012 * v6961)
   t33 = (v7008 ^ v7019)
   t34 = (v7030 ^ v7023)
   t35 = (v7041 ^ v7039)
   t36 = (v7043 * v7039)
   t37 = (v7054 >> 0x3c)
   t38 = (v7063 >> 0x20)
   t39 = (v7065 >> (zext<64>(extract<7:0>(v7056)) & 0x3f))
   t40 = (v7072 ^ v7050)
   t41 = (v7079 * v7039)
   t42 = (v7086 ^ v7019)
   t43 = (v7097 ^ v7090)
   t44 = (v7108 ^ v7106)
   t45 = (v7110 * v7106)
   t46 = (v7121 >> 0x3c)
   t47 = (v7130 >> 0x20)
   t48 = (v7132 >> (zext<64>(extract<7:0>(v7123)) & 0x3f))
   t49 = (v7099 | v7032)
   t50 = (v7139 ^ v7117)
   t51 = (v7153 * v7106)
   t52 = (v7160 ^ v7019)
   t53 = (v7171 ^ v7164)
   t54 = (v7173 | v7146)
   t55 = concat(0x0, ((v7209 == 1) ? 0x1 : 0x0))
   t56 = (v6921 ^ v7213)
   t57 = (v7215 * v7213)
   t58 = (v7226 >> 0x3c)
   t59 = (v7235 >> 0x20)
   t60 = (v7237 >> (zext<64>(extract<7:0>(v7228)) & 0x3f))
   t61 = zext<?>(v7251)
   t62 = (v7244 ^ v7222)
   t63 = (v7259 * v7213)
   t64 = (v7266 ^ v7019)
   t65 = (v7270 - v6514)
   t66 = (v7277 - v6775)
   t67 = (v7285 - v7193)
   t68 = (v7293 - v6895)
   t69 = (v7309 + v7301)
   t70 = (v7311 * v7252)
   t71 = (v7353 + v7361)
   t72 = (v7438 - v7431)
   t73 = (v7472 - v7448)
   t74 = (v7488 + v7480)
   t75 = (v7252 | v7191)
   t76 = (v7521 - v7448)
   t77 = (v7529 - v7505)
   t78 = (v7448 + v7557)
   t79 = (v7576 + v7505)
   t80 = (v7537 * v7498)
   t81 = (v7584 + v7592)
   t82 = (v7613 - v7606)
   t83 = (v7623 + v7615)
   t84 = (v7644 + v7606)
   t85 = (v7658 - v7648)
   t86 = (v7673 + v7665)
   t87 = (v7689 - v7648)
   t88 = (v7707 - v7683)
   t89 = (v7723 + v7715)
   t90 = (v7683 + v7648)
   t91 = (v7741 + v7733)
   t92 = (v7725 * v7498)
   t93 = (v7743 + v7751)
   t94 = (v7511 - v7763)
   t95 = (v7781 - v7763)
   t96 = (v7783 - v7775)
   t97 = (v7775 + v7763)
   t98 = (v7807 + v7815)
   t99 = -(v7815)
  t100 = (v7827 * v7498)
  t101 = (v7837 + v7819)
  t102 = (v7871 | v6804)
  t103 = (v7885 * v7878)
  t104 = (v7891 + v7887)
  t105 = (v7903 * v7905)
  t106 = (v7924 * v7918)
  t107 = (v7926 + v7907)
  t108 = (v7905 * v7922)
  t109 = (v7938 + v7944)
  t110 = (v7918 * v7901)
  t111 = (v7963 + v7951)
  t112 = (v7965 + v7959)
  t113 = (v7973 * v7835)
  t114 = (v7981 + v7930)
  t115 = (v7893 * v7547)
  t116 = (v8294 * v7985)
  t117 = (v8359 + v8357)
  t118 = (v8373 - v8369)
  t119 = (v8361 - v8369)
  t120 = (v8369 + v8349)
  t121 = (v8357 + v8407)
  t122 = (v8409 - v8343)
  t123 = (v8347 + v8343)
  t124 = (v8343 + v8349)
  t125 = (v8407 - v8481)
  t126 = (v8540 - v8508)
  t127 = (v8550 - v8560)
  t128 = (v8603 + v8389)
  t129 = (v8596 | v8639)
  t130 = (v8641 | v6804)
  t131 = (v6804 | v8639)
  t132 = (v8572 * v8718)
  t133 = (v8725 + v8564)
  t134 = (v8750 + v3697)
  t135 = (v8752 - v7431)
  t136 = (v8648 * v8760)
  t137 = (v8768 + v7557)
  t138 = (v8391 - v8655)
  t139 = (v8399 + v8655)
  t140 = (v8791 * v8639)
  t141 = (v8799 + v8809)
  t142 = (v8832 - v8427)
  t143 = (v8834 - v8842)
  t144 = (v8854 + v8852)
  t145 = (v8864 + v8842)
  t146 = (v8856 * v8807)
  t147 = (v8866 + v8874)
  t148 = (v8944 * v8807)
  t149 = (v8980 + v8952)
  t150 = (v8996 + v8988)
  t151 = (v8998 + v7365)
  t152 = (v9989 - v9970)
  t153 = (v10273 + v10241)
  t154 = (v11287 - v10875)
  t155 = (v11322 - v11271)
  t156 = (v11332 - v11320)
  t157 = (v11683 - v11671)
  t158 = (v11705 + v9960)
  t159 = (v11761 + 0xffffffffffffff50)
  t160 = -(v11705)
  t161 = (v11913 - v11915)
  t162 = (v11917 + v11906)
  t163 = (v11933 + v11925)
  t164 = (v14088 ^ v14084)
  t165 = (v14090 * v14084)
  t166 = (v14101 >> 0x3c)
  t167 = (v14110 >> 0x20)
  t168 = (v14112 >> (zext<64>(extract<7:0>(v14103)) & 0x3f))
  t169 = (v14128 ^ v14126)
  t170 = (v14130 * v14126)
  t171 = (v14141 >> 0x3c)
  t172 = (v14150 >> 0x20)
  t173 = (v14152 >> (zext<64>(extract<7:0>(v14143)) & 0x3f))
  t174 = (v14119 ^ v14097)
  t175 = (v14166 * v14084)
  t176 = (v14159 ^ v14137)
  t177 = (v14177 * v14126)
  t178 = (v14173 ^ v14184)
  t179 = (v14195 ^ v14188)
  t180 = (v14206 ^ v14204)
  t181 = (v14208 * v14204)
  t182 = (v14219 >> 0x3c)
  t183 = (v14228 >> 0x20)
  t184 = (v14230 >> (zext<64>(extract<7:0>(v14221)) & 0x3f))
  t185 = (v14237 ^ v14215)
  t186 = (v14244 * v14204)
  t187 = (v14251 ^ v14184)
  t188 = (v14262 ^ v14255)
  t189 = (v14273 ^ v14271)
  t190 = (v14275 * v14271)
  t191 = (v14286 >> 0x3c)
  t192 = (v14295 >> 0x20)
  t193 = (v14297 >> (zext<64>(extract<7:0>(v14288)) & 0x3f))
  t194 = (v14264 | v14197)
  t195 = (v14304 ^ v14282)
  t196 = (v14318 * v14271)
  t197 = (v14325 ^ v14184)
  t198 = (v14336 ^ v14329)
  t199 = (v14338 | v14311)
  t200 = concat(0x0, ((v14374 == 1) ? 0x1 : 0x0))
  t201 = (v14086 ^ v14378)
  t202 = (v14380 * v14378)
  t203 = (v14391 >> 0x3c)
  t204 = (v14400 >> 0x20)
  t205 = (v14402 >> (zext<64>(extract<7:0>(v14393)) & 0x3f))
  t206 = (v14409 ^ v14387)
  t207 = (v14423 * v14378)
  t208 = (v14430 ^ v14184)
  t209 = (v14434 - v13679)
  t210 = (v14473 + v14465)
  t211 = (v14602 - v14595)
  t212 = (v14636 - v14612)
  t213 = (v14652 + v14644)
  t214 = (v14673 + v14675)
  t215 = (v14677 - v14595)
  t216 = (v14685 - v14612)
  t217 = (v14612 + v14721)
  t218 = (v14777 - v14770)
  t219 = (v14787 + v14779)
  t220 = (v14808 + v14770)
  t221 = (v14822 - v14812)
  t222 = (v14837 + v14829)
  t223 = (v14853 - v14812)
  t224 = (v14887 + v14879)
  t225 = (v14905 + v14897)
  t226 = (v14675 - v14927)
  t227 = -(v14927)
  t228 = (v14947 - v14939)
  t229 = (v14939 + v14927)
  t230 = (v15067 * v15069)
  t231 = (v15088 * v15082)
  t232 = (v15090 + v15071)
  t233 = (v15069 * v15086)
  t234 = (v15102 + v15108)
  t235 = (v15082 * v15065)
  t236 = (v15127 + v15115)
  t237 = (v15129 + v15123)
  t238 = (v15537 - v15533)
  t239 = (v15525 - v15533)
  t240 = (v15573 - v15507)
  t241 = (v15511 + v15507)
  t242 = (v15767 + v15553)
  t243 = (v15914 + v10862)
  t244 = (v15916 - v14595)
  t245 = (v15932 + v14721)
  t246 = (v15996 - v15591)
  t247 = (v16018 + v16016)
  t248 = (v16451 ^ v16449)
  t249 = (v16453 * v16449)
  t250 = (v16464 >> 0x3c)
  t251 = (v16473 >> 0x20)
  t252 = (v16475 >> (zext<64>(extract<7:0>(v16466)) & 0x3f))
  t253 = (v16482 ^ v16460)
  t254 = (v16498 ^ v16496)
  t255 = (v16500 * v16496)
  t256 = (v16511 >> 0x3c)
  t257 = (v16520 >> 0x20)
  t258 = (v16522 >> (zext<64>(extract<7:0>(v16513)) & 0x3f))
  t259 = (v16489 * v16449)
  t260 = (v16529 ^ v16507)
  t261 = (v16540 * v16496)
  t262 = (v16536 ^ v16547)
  t263 = (v16558 ^ v16551)
  t264 = concat(0x0, ((v16572 == 0) ? 0x1 : 0x0))
  t265 = (v16596 ^ v16594)
  t266 = (v16598 * v16594)
  t267 = (v16609 >> 0x3c)
  t268 = (v16618 >> 0x20)
  t269 = (v16620 >> (zext<64>(extract<7:0>(v16611)) & 0x3f))
  t270 = (v16627 ^ v16605)
  t271 = (v16634 * v16594)
  t272 = (v16641 ^ v16547)
  t273 = (v16663 ^ v16645)
  t274 = concat(0x0, ((v16677 == 0) ? 0x1 : 0x0))
  t275 = (v16694 ^ v16692)
  t276 = (v16696 * v16692)
  t277 = (v16707 >> 0x3c)
  t278 = (v16716 >> 0x20)
  t279 = (v16718 >> (zext<64>(extract<7:0>(v16709)) & 0x3f))
  t280 = (v16725 ^ v16703)
  t281 = (v16732 * v16692)
  t282 = (v16739 ^ v16547)
  t283 = (v16750 ^ v16743)
  t284 = concat(0x0, ((v16764 == 0) ? 0x1 : 0x0))
  t285 = (v16790 ^ v16788)
  t286 = (v16794 * v16788)
  t287 = (v16805 >> 0x3c)
  t288 = (v16814 >> 0x20)
  t289 = (v16816 >> (zext<64>(extract<7:0>(v16807)) & 0x3f))
  t290 = (v16832 ^ v16830)
  t291 = (v16836 * v16830)
  t292 = (v16847 >> 0x3c)
  t293 = (v16856 >> 0x20)
  t294 = (v16858 >> (zext<64>(extract<7:0>(v16849)) & 0x3f))
  t295 = (v16823 ^ v16801)
  t296 = (v16872 * v16788)
  t297 = (v16865 ^ v16843)
  t298 = (v16883 * v16830)
  t299 = (v16879 ^ v16890)
  t300 = (v16901 ^ v16894)
  t301 = (v16912 ^ v16910)
  t302 = (v16925 * v16910)
  t303 = (v16936 >> 0x3c)
  t304 = (v16945 >> 0x20)
  t305 = (v16947 >> (zext<64>(extract<7:0>(v16938)) & 0x3f))
  t306 = (v16954 ^ v16932)
  t307 = (v16961 * v16910)
  t308 = (v16968 ^ v16890)
  t309 = (v16979 ^ v16972)
  t310 = (v16981 | v16903)
  t311 = concat(extract<63:8>(v16999), ((v17004 == 1) ? 0x1 : 0x0))
  t312 = (v17010 ^ v17008)
  t313 = (v17012 * v17008)
  t314 = (v17023 >> 0x3c)
  t315 = (v17032 >> 0x20)
  t316 = (v17034 >> (zext<64>(extract<7:0>(v17025)) & 0x3f))
  t317 = (v17041 ^ v17019)
  t318 = (v17048 * v17008)
  t319 = concat(extract<63:8>(v16999), 0x0)
  t320 = (v17055 ^ v16890)
  t321 = concat(0x0, ((v17081 == 1) ? 0x1 : 0x0))
  t322 = (v17113 ^ v17109)
  t323 = (v17115 * v17109)
  t324 = (v17126 >> 0x3c)
  t325 = (v17135 >> 0x20)
  t326 = (v17137 >> (zext<64>(extract<7:0>(v17128)) & 0x3f))
  t327 = (v16213 ^ v17151)
  t328 = (v17153 * v17151)
  t329 = (v17164 >> 0x3c)
  t330 = (v17173 >> 0x20)
  t331 = (v17175 >> (zext<64>(extract<7:0>(v17166)) & 0x3f))
  t332 = (v17144 ^ v17122)
  t333 = (v17189 * v17109)
  t334 = (v17182 ^ v17160)
  t335 = (v17200 * v17151)
  t336 = (v17207 ^ v17196)
  t337 = (v17218 ^ v17211)
  t338 = (v17240 ^ v17227)
  t339 = (v17242 * v17227)
  t340 = (v17253 >> 0x3c)
  t341 = (v17262 >> 0x20)
  t342 = (v17264 >> (zext<64>(extract<7:0>(v17255)) & 0x3f))
  t343 = (v17271 ^ v17249)
  t344 = (v17278 * v17227)
  t345 = (v17285 ^ v17196)
  t346 = (v17296 ^ v17289)
  t347 = (v17111 ^ v17305)
  t348 = (v17307 * v17305)
  t349 = (v17318 >> 0x3c)
  t350 = (v17327 >> 0x20)
  t351 = (v17329 >> (zext<64>(extract<7:0>(v17320)) & 0x3f))
  t352 = (v17298 | v17220)
  t353 = (v17336 ^ v17314)
  t354 = (v17350 * v17305)
  t355 = (v17357 ^ v17196)
  t356 = (v17368 ^ v17361)
  t357 = (v17370 | v17343)
  t358 = concat(0x0, ((v17389 == 1) ? 0x1 : 0x0))
  t359 = zext<?>(v17393)
  t360 = zext<?>(v17396)
  t361 = zext<?>(v17404)
  t362 = zext<?>(v17412)
  t363 = zext<?>(v17475)
  t364 = zext<?>(v17503)
  t365 = (v17529 * v17511)
  t366 = (v17535 + v17531)
  t367 = (v17537 * v9568)
  t368 = (v18441 | v16567)
  t369 = (v18443 | v16759)
  t370 = concat(0x0, ((v18510 == 1) ? 0x1 : 0x0))
  t371 = (v18555 ^ v18551)
  t372 = (v18557 * v18551)
  t373 = (v18568 >> 0x3c)
  t374 = (v18577 >> 0x20)
  t375 = (v18579 >> (zext<64>(extract<7:0>(v18570)) & 0x3f))
  t376 = (v18586 ^ v18564)
  t377 = (v18593 * v18551)
  t378 = (v18600 ^ v16547)
  t379 = (v18640 + v18632)
  t380 = (v18654 ^ v18650)
  t381 = (v18656 * v18650)
  t382 = (v18667 >> 0x3c)
  t383 = (v18676 >> 0x20)
  t384 = (v18678 >> (zext<64>(extract<7:0>(v18669)) & 0x3f))
  t385 = (v18685 ^ v18663)
  t386 = (v18704 * v18650)
  t387 = (v18711 ^ v16890)
  t388 = (v18765 + v18757)
  t389 = (v18553 ^ v18775)
  t390 = (v18777 * v18775)
  t391 = (v18788 >> 0x3c)
  t392 = (v18797 >> 0x20)
  t393 = (v18799 >> (zext<64>(extract<7:0>(v18790)) & 0x3f))
  t394 = (v18806 ^ v18784)
  t395 = (v18813 * v18775)
  t396 = (v18820 ^ v17196)
  t397 = (v18913 + v18905)
  t398 = zext<?>(v19003)
  t399 = zext<?>(v19006)
  t400 = zext<?>(v19016)
  t401 = zext<?>(v19025)
  t402 = zext<?>(v19033)
  t403 = zext<?>(v19036)
  t404 = zext<?>(v19045)
  t405 = (v19053 >> 0x19)
  t406 = zext<?>(v19064)
  t407 = zext<?>(v19067)
  t408 = (v19075 >> 0x19)
  t409 = concat(0x0, (((~(v19093) & ~(v19097)) == 1) ? 0x1 : 0x0))
  t410 = zext<?>(v19116)
  t411 = zext<?>(v19125)
  t412 = zext<?>(v19128)
  t413 = zext<?>(v19144)
  t414 = zext<?>(v19153)
  t415 = (v19145 << 0x19)
  t416 = (v19046 | v19161)
  t417 = (v19014 >> 0x32)
  t418 = (v19055 >> 0x32)
  t419 = concat(extract<63:16>(v19182), ((extract<15:0>(v19182) + extract<15:0>(v19175)) + zext<?>(v19191)))
  t420 = concat(0x0, (((~(v19214) & ~(v19218)) == 1) ? 0x1 : 0x0))
  t421 = concat(0x0, ((v19234 == 1) ? 0x1 : 0x0))
  t422 = zext<?>(v19238)
  t423 = zext<?>(v19246)
  t424 = zext<?>(v19254)
  t425 = (v19263 & v19168)
  t426 = (v19255 << 0x32)
  t427 = (v19283 + v19272)
  t428 = (v19425 * v17511)
  t429 = (v19431 + v19427)
  t430 = (v19433 * v19441)
  t431 = (v19441 - v19458)
  t432 = (v19474 * v19458)
  t433 = -(v19516)
  t434 = (v19557 + v19538)
  t435 = (v19622 * v19624)
  t436 = (v20558 * v17511)
  t437 = (v20564 + v20560)
  t438 = (v20566 * v17601)
  t439 = (v20770 - v20768)
  t440 = (v20780 + v20772)
  t441 = (v20907 + v18715)
  t442 = (v22469 * v22174)
  t443 = (v22484 + v21908)
  t444 = (v22460 + v22488)
  t445 = (v22501 - v22451)
  t446 = (v22517 + v22509)
  t447 = (v22484 + v22000)
  t448 = (v22539 - v22451)
  t449 = (v22541 - v22527)
  t450 = (v22557 + v22549)
  t451 = (v22569 * v22471)
  t452 = (v22451 + v22571)
  t453 = (v22575 + v22527)
  t454 = (v22594 + v22604)
  t455 = (v22808 + v22488)
  t456 = (v22531 - v22824)
  t457 = (v22824 + v22571)
  t458 = (v23385 - v23387)
  t459 = (v23397 + v23387)
  t460 = (v23970 + v23972)
  t461 = (v23989 + v22571)
  t462 = (v24003 + v24001)
  t463 = (v24007 + v23673)
  t464 = extract<63:56>(v2048)
  t465 = extract<55:48>(v2048)
  t466 = extract<47:40>(v2048)
  t467 = extract<39:32>(v2048)
  t468 = extract<31:24>(v2048)
  t469 = extract<23:16>(v2048)
  t470 = extract<15:8>(v2048)
  t471 = extract<63:56>(v2050)
  t472 = extract<55:48>(v2050)
  t473 = extract<47:40>(v2050)
  t474 = extract<39:32>(v2050)
  t475 = extract<31:24>(v2050)
  t476 = extract<23:16>(v2050)
  t477 = extract<15:8>(v2050)
  t478 = extract<63:56>(v2054)
  t479 = extract<55:48>(v2054)
  t480 = extract<47:40>(v2054)
  t481 = extract<39:32>(v2054)
  t482 = extract<31:24>(v2054)
  t483 = extract<23:16>(v2054)
  t484 = extract<15:8>(v2054)
  t485 = extract<63:56>(v2058)
  t486 = extract<55:48>(v2058)
  t487 = extract<47:40>(v2058)
  t488 = extract<39:32>(v2058)
  t489 = extract<31:24>(v2058)
  t490 = extract<23:16>(v2058)
  t491 = extract<15:8>(v2058)
  t492 = extract<63:56>(v2056)
  t493 = extract<55:48>(v2056)
  t494 = extract<47:40>(v2056)
  t495 = extract<39:32>(v2056)
  t496 = extract<31:24>(v2056)
  t497 = extract<23:16>(v2056)
  t498 = extract<15:8>(v2056)
  t499 = extract<63:56>(v2051)
  t500 = extract<55:48>(v2051)
  t501 = extract<47:40>(v2051)
  t502 = extract<39:32>(v2051)
  t503 = extract<31:24>(v2051)
  t504 = extract<23:16>(v2051)
  t505 = extract<15:8>(v2051)
  t506 = extract<63:56>(v2053)
  t507 = extract<55:48>(v2053)
  t508 = extract<47:40>(v2053)
  t509 = extract<39:32>(v2053)
  t510 = extract<31:24>(v2053)
  t511 = extract<23:16>(v2053)
  t512 = extract<15:8>(v2053)
  t513 = extract<63:56>(v2055)
  t514 = extract<55:48>(v2055)
  t515 = extract<47:40>(v2055)
  t516 = extract<39:32>(v2055)
  t517 = extract<31:24>(v2055)
  t518 = extract<23:16>(v2055)
  t519 = extract<15:8>(v2055)
  t520 = extract<63:56>(v2057)
  t521 = extract<55:48>(v2057)
  t522 = extract<47:40>(v2057)
  t523 = extract<39:32>(v2057)
  t524 = extract<31:24>(v2057)
  t525 = extract<23:16>(v2057)
  t526 = extract<15:8>(v2057)
  t527 = extract<63:56>(v2403)
  t528 = extract<55:48>(v2403)
  t529 = extract<47:40>(v2403)
  t530 = extract<39:32>(v2403)
  t531 = extract<31:24>(v2403)
  t532 = extract<23:16>(v2403)
  t533 = extract<15:8>(v2403)
  t534 = extract<63:56>(v2059)
  t535 = extract<55:48>(v2059)
  t536 = extract<47:40>(v2059)
  t537 = extract<39:32>(v2059)
  t538 = extract<31:24>(v2059)
  t539 = extract<23:16>(v2059)
  t540 = extract<15:8>(v2059)
  t541 = extract<63:56>(v2049)
  t542 = extract<55:48>(v2049)
  t543 = extract<47:40>(v2049)
  t544 = extract<39:32>(v2049)
  t545 = extract<31:24>(v2049)
  t546 = extract<23:16>(v2049)
  t547 = extract<15:8>(v2049)
  t548 = extract<63:56>(v2805)
  t549 = extract<55:48>(v2805)
  t550 = extract<47:40>(v2805)
  t551 = extract<39:32>(v2805)
  t552 = extract<31:24>(v2805)
  t553 = extract<23:16>(v2805)
  t554 = extract<15:8>(v2805)
  t555 = extract<63:56>(v2826)
  t556 = extract<55:48>(v2826)
  t557 = extract<47:40>(v2826)
  t558 = extract<39:32>(v2826)
  t559 = extract<31:24>(v2826)
  t560 = extract<23:16>(v2826)
  t561 = extract<15:8>(v2826)
  t562 = extract<63:56>(v3110)
  t563 = extract<55:48>(v3110)
  t564 = extract<47:40>(v3110)
  t565 = extract<39:32>(v3110)
  t566 = extract<31:24>(v3110)
  t567 = extract<23:16>(v3110)
  t568 = extract<15:8>(v3110)
  t569 = extract<63:56>(v3172)
  t570 = extract<55:48>(v3172)
  t571 = extract<47:40>(v3172)
  t572 = extract<39:32>(v3172)
  t573 = extract<31:24>(v3172)
  t574 = extract<23:16>(v3172)
  t575 = extract<15:8>(v3172)
  t576 = extract<63:56>(v3630)
  t577 = extract<55:48>(v3630)
  t578 = extract<47:40>(v3630)
  t579 = extract<39:32>(v3630)
  t580 = extract<31:24>(v3630)
  t581 = extract<23:16>(v3630)
  t582 = extract<15:8>(v3630)
  t583 = extract<63:56>(v3671)
  t584 = extract<55:48>(v3671)
  t585 = extract<47:40>(v3671)
  t586 = extract<39:32>(v3671)
  t587 = extract<31:24>(v3671)
  t588 = extract<23:16>(v3671)
  t589 = extract<15:8>(v3671)
  t590 = extract<63:56>(v3684)
  t591 = extract<55:48>(v3684)
  t592 = extract<47:40>(v3684)
  t593 = extract<39:32>(v3684)
  t594 = extract<31:24>(v3684)
  t595 = extract<23:16>(v3684)
  t596 = extract<15:8>(v3684)
  t597 = extract<63:56>(v3697)
  t598 = extract<55:48>(v3697)
  t599 = extract<47:40>(v3697)
  t600 = extract<39:32>(v3697)
  t601 = extract<31:24>(v3697)
  t602 = extract<23:16>(v3697)
  t603 = extract<15:8>(v3697)
  t604 = extract<63:56>(v3710)
  t605 = extract<55:48>(v3710)
  t606 = extract<47:40>(v3710)
  t607 = extract<39:32>(v3710)
  t608 = extract<31:24>(v3710)
  t609 = extract<23:16>(v3710)
  t610 = extract<15:8>(v3710)
  t611 = extract<63:56>(v3656)
  t612 = extract<55:48>(v3656)
  t613 = extract<47:40>(v3656)
  t614 = extract<39:32>(v3656)
  t615 = extract<31:24>(v3656)
  t616 = extract<23:16>(v3656)
  t617 = extract<15:8>(v3656)
  t618 = extract<63:56>(v4147)
  t619 = extract<55:48>(v4147)
  t620 = extract<47:40>(v4147)
  t621 = extract<39:32>(v4147)
  t622 = extract<31:24>(v4147)
  t623 = extract<23:16>(v4147)
  t624 = extract<15:8>(v4147)
  t625 = (extract<31:0>(v7211) & 0x1)
  t626 = extract<63:56>(v7365)
  t627 = extract<55:48>(v7365)
  t628 = extract<47:40>(v7365)
  t629 = extract<39:32>(v7365)
  t630 = extract<31:24>(v7365)
  t631 = extract<23:16>(v7365)
  t632 = extract<15:8>(v7365)
  t633 = extract<63:56>(v7835)
  t634 = extract<55:48>(v7835)
  t635 = extract<47:40>(v7835)
  t636 = extract<39:32>(v7835)
  t637 = extract<31:24>(v7835)
  t638 = extract<23:16>(v7835)
  t639 = extract<15:8>(v7835)
  t640 = extract<63:56>(v8170)
  t641 = extract<55:48>(v8170)
  t642 = extract<47:40>(v8170)
  t643 = extract<39:32>(v8170)
  t644 = extract<31:24>(v8170)
  t645 = extract<23:16>(v8170)
  t646 = extract<15:8>(v8170)
  t647 = extract<63:56>(v7596)
  t648 = extract<55:48>(v7596)
  t649 = extract<47:40>(v7596)
  t650 = extract<39:32>(v7596)
  t651 = extract<31:24>(v7596)
  t652 = extract<23:16>(v7596)
  t653 = extract<15:8>(v7596)
  t654 = extract<63:56>(v7755)
  t655 = extract<55:48>(v7755)
  t656 = extract<47:40>(v7755)
  t657 = extract<39:32>(v7755)
  t658 = extract<31:24>(v7755)
  t659 = extract<23:16>(v7755)
  t660 = extract<15:8>(v7755)
  t661 = extract<63:56>(v7841)
  t662 = extract<55:48>(v7841)
  t663 = extract<47:40>(v7841)
  t664 = extract<39:32>(v7841)
  t665 = extract<31:24>(v7841)
  t666 = extract<23:16>(v7841)
  t667 = extract<15:8>(v7841)
  t668 = extract<63:56>(v8075)
  t669 = extract<55:48>(v8075)
  t670 = extract<47:40>(v8075)
  t671 = extract<39:32>(v8075)
  t672 = extract<31:24>(v8075)
  t673 = extract<23:16>(v8075)
  t674 = extract<15:8>(v8075)
  t675 = extract<63:56>(v7998)
  t676 = extract<55:48>(v7998)
  t677 = extract<47:40>(v7998)
  t678 = extract<39:32>(v7998)
  t679 = extract<31:24>(v7998)
  t680 = extract<23:16>(v7998)
  t681 = extract<15:8>(v7998)
  t682 = extract<63:56>(v8306)
  t683 = extract<55:48>(v8306)
  t684 = extract<47:40>(v8306)
  t685 = extract<39:32>(v8306)
  t686 = extract<31:24>(v8306)
  t687 = extract<23:16>(v8306)
  t688 = extract<15:8>(v8306)
  t689 = extract<63:56>(v8427)
  t690 = extract<55:48>(v8427)
  t691 = extract<47:40>(v8427)
  t692 = extract<39:32>(v8427)
  t693 = extract<31:24>(v8427)
  t694 = extract<23:16>(v8427)
  t695 = extract<15:8>(v8427)
  t696 = extract<63:56>(v8446)
  t697 = extract<55:48>(v8446)
  t698 = extract<47:40>(v8446)
  t699 = extract<39:32>(v8446)
  t700 = extract<31:24>(v8446)
  t701 = extract<23:16>(v8446)
  t702 = extract<15:8>(v8446)
  t703 = extract<63:56>(v8659)
  t704 = extract<55:48>(v8659)
  t705 = extract<47:40>(v8659)
  t706 = extract<39:32>(v8659)
  t707 = extract<31:24>(v8659)
  t708 = extract<23:16>(v8659)
  t709 = extract<15:8>(v8659)
  t710 = extract<63:56>(v8729)
  t711 = extract<55:48>(v8729)
  t712 = extract<47:40>(v8729)
  t713 = extract<39:32>(v8729)
  t714 = extract<31:24>(v8729)
  t715 = extract<23:16>(v8729)
  t716 = extract<15:8>(v8729)
  t717 = extract<63:56>(v8772)
  t718 = extract<55:48>(v8772)
  t719 = extract<47:40>(v8772)
  t720 = extract<39:32>(v8772)
  t721 = extract<31:24>(v8772)
  t722 = extract<23:16>(v8772)
  t723 = extract<15:8>(v8772)
  t724 = extract<63:56>(v8813)
  t725 = extract<55:48>(v8813)
  t726 = extract<47:40>(v8813)
  t727 = extract<39:32>(v8813)
  t728 = extract<31:24>(v8813)
  t729 = extract<23:16>(v8813)
  t730 = extract<15:8>(v8813)
  t731 = extract<63:56>(v8878)
  t732 = extract<55:48>(v8878)
  t733 = extract<47:40>(v8878)
  t734 = extract<39:32>(v8878)
  t735 = extract<31:24>(v8878)
  t736 = extract<23:16>(v8878)
  t737 = extract<15:8>(v8878)
  t738 = extract<63:56>(v9076)
  t739 = extract<55:48>(v9076)
  t740 = extract<47:40>(v9076)
  t741 = extract<39:32>(v9076)
  t742 = extract<31:24>(v9076)
  t743 = extract<23:16>(v9076)
  t744 = extract<15:8>(v9076)
  t745 = extract<63:56>(v9052)
  t746 = extract<55:48>(v9052)
  t747 = extract<47:40>(v9052)
  t748 = extract<39:32>(v9052)
  t749 = extract<31:24>(v9052)
  t750 = extract<23:16>(v9052)
  t751 = extract<15:8>(v9052)
  t752 = extract<63:56>(v9060)
  t753 = extract<55:48>(v9060)
  t754 = extract<47:40>(v9060)
  t755 = extract<39:32>(v9060)
  t756 = extract<31:24>(v9060)
  t757 = extract<23:16>(v9060)
  t758 = extract<15:8>(v9060)
  t759 = extract<63:56>(v9092)
  t760 = extract<55:48>(v9092)
  t761 = extract<47:40>(v9092)
  t762 = extract<39:32>(v9092)
  t763 = extract<31:24>(v9092)
  t764 = extract<23:16>(v9092)
  t765 = extract<15:8>(v9092)
  t766 = extract<63:56>(v9090)
  t767 = extract<55:48>(v9090)
  t768 = extract<47:40>(v9090)
  t769 = extract<39:32>(v9090)
  t770 = extract<31:24>(v9090)
  t771 = extract<23:16>(v9090)
  t772 = extract<15:8>(v9090)
  t773 = extract<63:56>(v9188)
  t774 = extract<55:48>(v9188)
  t775 = extract<47:40>(v9188)
  t776 = extract<39:32>(v9188)
  t777 = extract<31:24>(v9188)
  t778 = extract<23:16>(v9188)
  t779 = extract<15:8>(v9188)
  t780 = extract<63:56>(v9046)
  t781 = extract<55:48>(v9046)
  t782 = extract<47:40>(v9046)
  t783 = extract<39:32>(v9046)
  t784 = extract<31:24>(v9046)
  t785 = extract<23:16>(v9046)
  t786 = extract<15:8>(v9046)
  t787 = extract<63:56>(v9050)
  t788 = extract<55:48>(v9050)
  t789 = extract<47:40>(v9050)
  t790 = extract<39:32>(v9050)
  t791 = extract<31:24>(v9050)
  t792 = extract<23:16>(v9050)
  t793 = extract<15:8>(v9050)
  t794 = extract<63:56>(v9217)
  t795 = extract<55:48>(v9217)
  t796 = extract<47:40>(v9217)
  t797 = extract<39:32>(v9217)
  t798 = extract<31:24>(v9217)
  t799 = extract<23:16>(v9217)
  t800 = extract<15:8>(v9217)
  t801 = extract<63:56>(v9214)
  t802 = extract<55:48>(v9214)
  t803 = extract<47:40>(v9214)
  t804 = extract<39:32>(v9214)
  t805 = extract<31:24>(v9214)
  t806 = extract<23:16>(v9214)
  t807 = extract<15:8>(v9214)
  t808 = extract<63:56>(v9208)
  t809 = extract<55:48>(v9208)
  t810 = extract<47:40>(v9208)
  t811 = extract<39:32>(v9208)
  t812 = extract<31:24>(v9208)
  t813 = extract<23:16>(v9208)
  t814 = extract<15:8>(v9208)
  t815 = extract<63:56>(v9070)
  t816 = extract<55:48>(v9070)
  t817 = extract<47:40>(v9070)
  t818 = extract<39:32>(v9070)
  t819 = extract<31:24>(v9070)
  t820 = extract<23:16>(v9070)
  t821 = extract<15:8>(v9070)
  t822 = extract<63:56>(v9074)
  t823 = extract<55:48>(v9074)
  t824 = extract<47:40>(v9074)
  t825 = extract<39:32>(v9074)
  t826 = extract<31:24>(v9074)
  t827 = extract<23:16>(v9074)
  t828 = extract<15:8>(v9074)
  t829 = extract<63:56>(v9220)
  t830 = extract<55:48>(v9220)
  t831 = extract<47:40>(v9220)
  t832 = extract<39:32>(v9220)
  t833 = extract<31:24>(v9220)
  t834 = extract<23:16>(v9220)
  t835 = extract<15:8>(v9220)
  t836 = extract<63:56>(v9082)
  t837 = extract<55:48>(v9082)
  t838 = extract<47:40>(v9082)
  t839 = extract<39:32>(v9082)
  t840 = extract<31:24>(v9082)
  t841 = extract<23:16>(v9082)
  t842 = extract<15:8>(v9082)
  t843 = extract<63:56>(v9568)
  t844 = extract<55:48>(v9568)
  t845 = extract<47:40>(v9568)
  t846 = extract<39:32>(v9568)
  t847 = extract<31:24>(v9568)
  t848 = extract<23:16>(v9568)
  t849 = extract<15:8>(v9568)
  t850 = extract<63:56>(v9211)
  t851 = extract<55:48>(v9211)
  t852 = extract<47:40>(v9211)
  t853 = extract<39:32>(v9211)
  t854 = extract<31:24>(v9211)
  t855 = extract<23:16>(v9211)
  t856 = extract<15:8>(v9211)
  t857 = extract<63:56>(v9096)
  t858 = extract<55:48>(v9096)
  t859 = extract<47:40>(v9096)
  t860 = extract<39:32>(v9096)
  t861 = extract<31:24>(v9096)
  t862 = extract<23:16>(v9096)
  t863 = extract<15:8>(v9096)
  t864 = extract<63:56>(v9970)
  t865 = extract<55:48>(v9970)
  t866 = extract<47:40>(v9970)
  t867 = extract<39:32>(v9970)
  t868 = extract<31:24>(v9970)
  t869 = extract<23:16>(v9970)
  t870 = extract<15:8>(v9970)
  t871 = extract<63:56>(v9991)
  t872 = extract<55:48>(v9991)
  t873 = extract<47:40>(v9991)
  t874 = extract<39:32>(v9991)
  t875 = extract<31:24>(v9991)
  t876 = extract<23:16>(v9991)
  t877 = extract<15:8>(v9991)
  t878 = extract<63:56>(v10275)
  t879 = extract<55:48>(v10275)
  t880 = extract<47:40>(v10275)
  t881 = extract<39:32>(v10275)
  t882 = extract<31:24>(v10275)
  t883 = extract<23:16>(v10275)
  t884 = extract<15:8>(v10275)
  t885 = extract<63:56>(v10337)
  t886 = extract<55:48>(v10337)
  t887 = extract<47:40>(v10337)
  t888 = extract<39:32>(v10337)
  t889 = extract<31:24>(v10337)
  t890 = extract<23:16>(v10337)
  t891 = extract<15:8>(v10337)
  t892 = extract<63:56>(v10795)
  t893 = extract<55:48>(v10795)
  t894 = extract<47:40>(v10795)
  t895 = extract<39:32>(v10795)
  t896 = extract<31:24>(v10795)
  t897 = extract<23:16>(v10795)
  t898 = extract<15:8>(v10795)
  t899 = extract<63:56>(v10808)
  t900 = extract<55:48>(v10808)
  t901 = extract<47:40>(v10808)
  t902 = extract<39:32>(v10808)
  t903 = extract<31:24>(v10808)
  t904 = extract<23:16>(v10808)
  t905 = extract<15:8>(v10808)
  t906 = extract<63:56>(v10836)
  t907 = extract<55:48>(v10836)
  t908 = extract<47:40>(v10836)
  t909 = extract<39:32>(v10836)
  t910 = extract<31:24>(v10836)
  t911 = extract<23:16>(v10836)
  t912 = extract<15:8>(v10836)
  t913 = extract<63:56>(v10849)
  t914 = extract<55:48>(v10849)
  t915 = extract<47:40>(v10849)
  t916 = extract<39:32>(v10849)
  t917 = extract<31:24>(v10849)
  t918 = extract<23:16>(v10849)
  t919 = extract<15:8>(v10849)
  t920 = extract<63:56>(v10862)
  t921 = extract<55:48>(v10862)
  t922 = extract<47:40>(v10862)
  t923 = extract<39:32>(v10862)
  t924 = extract<31:24>(v10862)
  t925 = extract<23:16>(v10862)
  t926 = extract<15:8>(v10862)
  t927 = extract<63:56>(v10875)
  t928 = extract<55:48>(v10875)
  t929 = extract<47:40>(v10875)
  t930 = extract<39:32>(v10875)
  t931 = extract<31:24>(v10875)
  t932 = extract<23:16>(v10875)
  t933 = extract<15:8>(v10875)
  t934 = extract<63:56>(v10821)
  t935 = extract<55:48>(v10821)
  t936 = extract<47:40>(v10821)
  t937 = extract<39:32>(v10821)
  t938 = extract<31:24>(v10821)
  t939 = extract<23:16>(v10821)
  t940 = extract<15:8>(v10821)
  t941 = extract<63:56>(v11312)
  t942 = extract<55:48>(v11312)
  t943 = extract<47:40>(v11312)
  t944 = extract<39:32>(v11312)
  t945 = extract<31:24>(v11312)
  t946 = extract<23:16>(v11312)
  t947 = extract<15:8>(v11312)
  t948 = extract<63:56>(v14760)
  t949 = extract<55:48>(v14760)
  t950 = extract<47:40>(v14760)
  t951 = extract<39:32>(v14760)
  t952 = extract<31:24>(v14760)
  t953 = extract<23:16>(v14760)
  t954 = extract<15:8>(v14760)
  t955 = extract<63:56>(v14919)
  t956 = extract<55:48>(v14919)
  t957 = extract<47:40>(v14919)
  t958 = extract<39:32>(v14919)
  t959 = extract<31:24>(v14919)
  t960 = extract<23:16>(v14919)
  t961 = extract<15:8>(v14919)
  t962 = extract<63:56>(v15005)
  t963 = extract<55:48>(v15005)
  t964 = extract<47:40>(v15005)
  t965 = extract<39:32>(v15005)
  t966 = extract<31:24>(v15005)
  t967 = extract<23:16>(v15005)
  t968 = extract<15:8>(v15005)
  t969 = extract<63:56>(v15162)
  t970 = extract<55:48>(v15162)
  t971 = extract<47:40>(v15162)
  t972 = extract<39:32>(v15162)
  t973 = extract<31:24>(v15162)
  t974 = extract<23:16>(v15162)
  t975 = extract<15:8>(v15162)
  t976 = extract<63:56>(v15591)
  t977 = extract<55:48>(v15591)
  t978 = extract<47:40>(v15591)
  t979 = extract<39:32>(v15591)
  t980 = extract<31:24>(v15591)
  t981 = extract<23:16>(v15591)
  t982 = extract<15:8>(v15591)
  t983 = extract<63:56>(v15610)
  t984 = extract<55:48>(v15610)
  t985 = extract<47:40>(v15610)
  t986 = extract<39:32>(v15610)
  t987 = extract<31:24>(v15610)
  t988 = extract<23:16>(v15610)
  t989 = extract<15:8>(v15610)
  t990 = extract<63:56>(v15936)
  t991 = extract<55:48>(v15936)
  t992 = extract<47:40>(v15936)
  t993 = extract<39:32>(v15936)
  t994 = extract<31:24>(v15936)
  t995 = extract<23:16>(v15936)
  t996 = extract<15:8>(v15936)
  t997 = extract<63:56>(v15977)
  t998 = extract<55:48>(v15977)
  t999 = extract<47:40>(v15977)
  t1000 = extract<39:32>(v15977)
  t1001 = extract<31:24>(v15977)
  t1002 = extract<23:16>(v15977)
  t1003 = extract<15:8>(v15977)
  t1004 = extract<63:56>(v16042)
  t1005 = extract<55:48>(v16042)
  t1006 = extract<47:40>(v16042)
  t1007 = extract<39:32>(v16042)
  t1008 = extract<31:24>(v16042)
  t1009 = extract<23:16>(v16042)
  t1010 = extract<15:8>(v16042)
  t1011 = extract<63:56>(v16186)
  t1012 = extract<55:48>(v16186)
  t1013 = extract<47:40>(v16186)
  t1014 = extract<39:32>(v16186)
  t1015 = extract<31:24>(v16186)
  t1016 = extract<23:16>(v16186)
  t1017 = extract<15:8>(v16186)
  t1018 = extract<63:56>(v16567)
  t1019 = extract<55:48>(v16567)
  t1020 = extract<47:40>(v16567)
  t1021 = extract<39:32>(v16567)
  t1022 = extract<31:24>(v16567)
  t1023 = extract<23:16>(v16567)
  t1024 = extract<15:8>(v16567)
  t1025 = extract<31:0>(v16585)
  t1026 = extract<63:56>(v16547)
  t1027 = extract<55:48>(v16547)
  t1028 = extract<47:40>(v16547)
  t1029 = extract<39:32>(v16547)
  t1030 = extract<31:24>(v16547)
  t1031 = extract<23:16>(v16547)
  t1032 = extract<15:8>(v16547)
  t1033 = extract<63:56>(v16672)
  t1034 = extract<55:48>(v16672)
  t1035 = extract<47:40>(v16672)
  t1036 = extract<39:32>(v16672)
  t1037 = extract<31:24>(v16672)
  t1038 = extract<23:16>(v16672)
  t1039 = extract<15:8>(v16672)
  t1040 = extract<63:56>(v16759)
  t1041 = extract<55:48>(v16759)
  t1042 = extract<47:40>(v16759)
  t1043 = extract<39:32>(v16759)
  t1044 = extract<31:24>(v16759)
  t1045 = extract<23:16>(v16759)
  t1046 = extract<15:8>(v16759)
  t1047 = extract<31:0>(v16777)
  t1048 = extract<63:56>(v16834)
  t1049 = extract<55:48>(v16834)
  t1050 = extract<47:40>(v16834)
  t1051 = extract<39:32>(v16834)
  t1052 = extract<31:24>(v16834)
  t1053 = extract<23:16>(v16834)
  t1054 = extract<15:8>(v16834)
  t1055 = (v17066 - v17073)
  t1056 = extract<63:56>(v17111)
  t1057 = extract<55:48>(v17111)
  t1058 = extract<47:40>(v17111)
  t1059 = extract<39:32>(v17111)
  t1060 = extract<31:24>(v17111)
  t1061 = extract<23:16>(v17111)
  t1062 = extract<15:8>(v17111)
  t1063 = (v17393 | extract<31:0>(v16777))
  t1064 = (extract<31:0>(v16690) | v17396)
  t1065 = (0x1 | v17404)
  t1066 = (0x9d & v17412)
  t1067 = (v17475 & 0x1)
  t1068 = extract<63:56>(v17511)
  t1069 = extract<55:48>(v17511)
  t1070 = extract<47:40>(v17511)
  t1071 = extract<39:32>(v17511)
  t1072 = extract<31:24>(v17503)
  t1073 = extract<23:16>(v17503)
  t1074 = extract<15:8>(v17503)
  t1075 = extract<63:56>(v17547)
  t1076 = extract<55:48>(v17547)
  t1077 = extract<47:40>(v17547)
  t1078 = extract<39:32>(v17547)
  t1079 = extract<31:24>(v17547)
  t1080 = extract<23:16>(v17547)
  t1081 = extract<15:8>(v17547)
  t1082 = extract<63:56>(v17575)
  t1083 = extract<55:48>(v17575)
  t1084 = extract<47:40>(v17575)
  t1085 = extract<39:32>(v17575)
  t1086 = extract<31:24>(v17575)
  t1087 = extract<23:16>(v17575)
  t1088 = extract<15:8>(v17575)
  t1089 = extract<63:56>(v17588)
  t1090 = extract<55:48>(v17588)
  t1091 = extract<47:40>(v17588)
  t1092 = extract<39:32>(v17588)
  t1093 = extract<31:24>(v17588)
  t1094 = extract<23:16>(v17588)
  t1095 = extract<15:8>(v17588)
  t1096 = extract<63:56>(v17601)
  t1097 = extract<55:48>(v17601)
  t1098 = extract<47:40>(v17601)
  t1099 = extract<39:32>(v17601)
  t1100 = extract<31:24>(v17601)
  t1101 = extract<23:16>(v17601)
  t1102 = extract<15:8>(v17601)
  t1103 = extract<63:56>(v17614)
  t1104 = extract<55:48>(v17614)
  t1105 = extract<47:40>(v17614)
  t1106 = extract<39:32>(v17614)
  t1107 = extract<31:24>(v17614)
  t1108 = extract<23:16>(v17614)
  t1109 = extract<15:8>(v17614)
  t1110 = extract<63:56>(v17642)
  t1111 = extract<55:48>(v17642)
  t1112 = extract<47:40>(v17642)
  t1113 = extract<39:32>(v17642)
  t1114 = extract<31:24>(v17642)
  t1115 = extract<23:16>(v17642)
  t1116 = extract<15:8>(v17642)
  t1117 = extract<63:56>(v17668)
  t1118 = extract<55:48>(v17668)
  t1119 = extract<47:40>(v17668)
  t1120 = extract<39:32>(v17668)
  t1121 = extract<31:24>(v17668)
  t1122 = extract<23:16>(v17668)
  t1123 = extract<15:8>(v17668)
  t1124 = extract<63:56>(v18604)
  t1125 = extract<55:48>(v18604)
  t1126 = extract<47:40>(v18604)
  t1127 = extract<39:32>(v18604)
  t1128 = extract<31:24>(v18604)
  t1129 = extract<23:16>(v18604)
  t1130 = extract<15:8>(v18604)
  t1131 = extract<63:56>(v18715)
  t1132 = extract<55:48>(v18715)
  t1133 = extract<47:40>(v18715)
  t1134 = extract<39:32>(v18715)
  t1135 = extract<31:24>(v18715)
  t1136 = extract<23:16>(v18715)
  t1137 = extract<15:8>(v18715)
  t1138 = extract<63:56>(v18974)
  t1139 = extract<55:48>(v18974)
  t1140 = extract<47:40>(v18974)
  t1141 = extract<39:32>(v18974)
  t1142 = extract<31:24>(v18974)
  t1143 = extract<23:16>(v18974)
  t1144 = extract<15:8>(v18974)
  t1145 = extract<31:0>(v19001)
  t1146 = (v19003 & 0x1ffffff)
  t1147 = (extract<31:0>(v18652) + extract<31:0>(v19014))
  t1148 = (v19016 & 0x1ffffff)
  t1149 = extract<31:0>((v19001 + v19014))
  t1150 = (v19033 + 0x4)
  t1151 = (v19036 & 0x1ffffff)
  t1152 = extract<31:0>(v19057)
  t1153 = (v19064 & 0x1ffffff)
  t1154 = (v19006 - v19025)
  t1155 = (extract<31:0>(v19077) + extract<31:0>(v19099))
  t1156 = extract<31:0>((v19117 + v19057))
  t1157 = (v19125 & 0x1ffffff)
  t1158 = (v19045 - v19025)
  t1159 = ((extract<31:0>(v19057) + v19116) + zext<?>(v19138))
  t1160 = (0x1ffffff & v19144)
  t1161 = (v19153 - v19128)
  t1162 = (v19067 - v19128)
  t1163 = (v19116 & 0x1ffffff)
  t1164 = (extract<31:0>(v19236) & extract<31:0>(v19099))
  t1165 = (v19238 | extract<31:0>(v19220))
  t1166 = (v19246 + extract<31:0>(v19197))
  t1167 = extract<63:56>(v19406)
  t1168 = extract<55:48>(v19406)
  t1169 = extract<47:40>(v19406)
  t1170 = extract<39:32>(v19406)
  t1171 = extract<31:24>(v19406)
  t1172 = extract<23:16>(v19406)
  t1173 = extract<15:8>(v19406)
  t1174 = extract<63:56>(v19443)
  t1175 = extract<55:48>(v19443)
  t1176 = extract<47:40>(v19443)
  t1177 = extract<39:32>(v19443)
  t1178 = extract<31:24>(v19443)
  t1179 = extract<23:16>(v19443)
  t1180 = extract<15:8>(v19443)
  t1181 = extract<63:56>(v19480)
  t1182 = extract<55:48>(v19480)
  t1183 = extract<47:40>(v19480)
  t1184 = extract<39:32>(v19480)
  t1185 = extract<31:24>(v19480)
  t1186 = extract<23:16>(v19480)
  t1187 = extract<15:8>(v19480)
  t1188 = extract<63:56>(v19503)
  t1189 = extract<55:48>(v19503)
  t1190 = extract<47:40>(v19503)
  t1191 = extract<39:32>(v19503)
  t1192 = extract<31:24>(v19503)
  t1193 = extract<23:16>(v19503)
  t1194 = extract<15:8>(v19503)
  t1195 = extract<63:56>(v19626)
  t1196 = extract<55:48>(v19626)
  t1197 = extract<47:40>(v19626)
  t1198 = extract<39:32>(v19626)
  t1199 = extract<31:24>(v19626)
  t1200 = extract<23:16>(v19626)
  t1201 = extract<15:8>(v19626)
  t1202 = extract<63:56>(v19883)
  t1203 = extract<55:48>(v19883)
  t1204 = extract<47:40>(v19883)
  t1205 = extract<39:32>(v19883)
  t1206 = extract<31:24>(v19883)
  t1207 = extract<23:16>(v19883)
  t1208 = extract<15:8>(v19883)
  t1209 = extract<63:56>(v19983)
  t1210 = extract<55:48>(v19983)
  t1211 = extract<47:40>(v19983)
  t1212 = extract<39:32>(v19983)
  t1213 = extract<31:24>(v19983)
  t1214 = extract<23:16>(v19983)
  t1215 = extract<15:8>(v19983)
  t1216 = extract<63:56>(v20539)
  t1217 = extract<55:48>(v20539)
  t1218 = extract<47:40>(v20539)
  t1219 = extract<39:32>(v20539)
  t1220 = extract<31:24>(v20539)
  t1221 = extract<23:16>(v20539)
  t1222 = extract<15:8>(v20539)
  t1223 = extract<63:56>(v20574)
  t1224 = extract<55:48>(v20574)
  t1225 = extract<47:40>(v20574)
  t1226 = extract<39:32>(v20574)
  t1227 = extract<31:24>(v20574)
  t1228 = extract<23:16>(v20574)
  t1229 = extract<15:8>(v20574)
  t1230 = extract<63:56>(v20648)
  t1231 = extract<55:48>(v20648)
  t1232 = extract<47:40>(v20648)
  t1233 = extract<39:32>(v20648)
  t1234 = extract<31:24>(v20648)
  t1235 = extract<23:16>(v20648)
  t1236 = extract<15:8>(v20648)
  t1237 = extract<63:56>(v20700)
  t1238 = extract<55:48>(v20700)
  t1239 = extract<47:40>(v20700)
  t1240 = extract<39:32>(v20700)
  t1241 = extract<31:24>(v20700)
  t1242 = extract<23:16>(v20700)
  t1243 = extract<15:8>(v20700)
  t1244 = extract<63:56>(v20915)
  t1245 = extract<55:48>(v20915)
  t1246 = extract<47:40>(v20915)
  t1247 = extract<39:32>(v20915)
  t1248 = extract<31:24>(v20915)
  t1249 = extract<23:16>(v20915)
  t1250 = extract<15:8>(v20915)
  t1251 = extract<63:56>(v21058)
  t1252 = extract<55:48>(v21058)
  t1253 = extract<47:40>(v21058)
  t1254 = extract<39:32>(v21058)
  t1255 = extract<31:24>(v21058)
  t1256 = extract<23:16>(v21058)
  t1257 = extract<15:8>(v21058)
  t1258 = extract<63:56>(v21090)
  t1259 = extract<55:48>(v21090)
  t1260 = extract<47:40>(v21090)
  t1261 = extract<39:32>(v21090)
  t1262 = extract<31:24>(v21090)
  t1263 = extract<23:16>(v21090)
  t1264 = extract<15:8>(v21090)
  t1265 = extract<63:56>(v21044)
  t1266 = extract<55:48>(v21044)
  t1267 = extract<47:40>(v21044)
  t1268 = extract<39:32>(v21044)
  t1269 = extract<31:24>(v21044)
  t1270 = extract<23:16>(v21044)
  t1271 = extract<15:8>(v21044)
  t1272 = extract<63:56>(v21048)
  t1273 = extract<55:48>(v21048)
  t1274 = extract<47:40>(v21048)
  t1275 = extract<39:32>(v21048)
  t1276 = extract<31:24>(v21048)
  t1277 = extract<23:16>(v21048)
  t1278 = extract<15:8>(v21048)
  t1279 = extract<63:56>(v21050)
  t1280 = extract<55:48>(v21050)
  t1281 = extract<47:40>(v21050)
  t1282 = extract<39:32>(v21050)
  t1283 = extract<31:24>(v21050)
  t1284 = extract<23:16>(v21050)
  t1285 = extract<15:8>(v21050)
  t1286 = extract<63:56>(v21169)
  t1287 = extract<55:48>(v21169)
  t1288 = extract<47:40>(v21169)
  t1289 = extract<39:32>(v21169)
  t1290 = extract<31:24>(v21169)
  t1291 = extract<23:16>(v21169)
  t1292 = extract<15:8>(v21169)
  t1293 = extract<63:56>(v21088)
  t1294 = extract<55:48>(v21088)
  t1295 = extract<47:40>(v21088)
  t1296 = extract<39:32>(v21088)
  t1297 = extract<31:24>(v21088)
  t1298 = extract<23:16>(v21088)
  t1299 = extract<15:8>(v21088)
  t1300 = extract<63:56>(v21068)
  t1301 = extract<55:48>(v21068)
  t1302 = extract<47:40>(v21068)
  t1303 = extract<39:32>(v21068)
  t1304 = extract<31:24>(v21068)
  t1305 = extract<23:16>(v21068)
  t1306 = extract<15:8>(v21068)
  t1307 = extract<63:56>(v21072)
  t1308 = extract<55:48>(v21072)
  t1309 = extract<47:40>(v21072)
  t1310 = extract<39:32>(v21072)
  t1311 = extract<31:24>(v21072)
  t1312 = extract<23:16>(v21072)
  t1313 = extract<15:8>(v21072)
  t1314 = extract<63:56>(v21080)
  t1315 = extract<55:48>(v21080)
  t1316 = extract<47:40>(v21080)
  t1317 = extract<39:32>(v21080)
  t1318 = extract<31:24>(v21080)
  t1319 = extract<23:16>(v21080)
  t1320 = extract<15:8>(v21080)
  t1321 = extract<63:56>(v21517)
  t1322 = extract<55:48>(v21517)
  t1323 = extract<47:40>(v21517)
  t1324 = extract<39:32>(v21517)
  t1325 = extract<31:24>(v21517)
  t1326 = extract<23:16>(v21517)
  t1327 = extract<15:8>(v21517)
  t1328 = extract<63:56>(v21166)
  t1329 = extract<55:48>(v21166)
  t1330 = extract<47:40>(v21166)
  t1331 = extract<39:32>(v21166)
  t1332 = extract<31:24>(v21166)
  t1333 = extract<23:16>(v21166)
  t1334 = extract<15:8>(v21166)
  t1335 = extract<63:56>(v22148)
  t1336 = extract<55:48>(v22148)
  t1337 = extract<47:40>(v22148)
  t1338 = extract<39:32>(v22148)
  t1339 = extract<31:24>(v22148)
  t1340 = extract<23:16>(v22148)
  t1341 = extract<15:8>(v22148)
  t1342 = extract<63:56>(v22161)
  t1343 = extract<55:48>(v22161)
  t1344 = extract<47:40>(v22161)
  t1345 = extract<39:32>(v22161)
  t1346 = extract<31:24>(v22161)
  t1347 = extract<23:16>(v22161)
  t1348 = extract<15:8>(v22161)
  t1349 = extract<63:56>(v22176)
  t1350 = extract<55:48>(v22176)
  t1351 = extract<47:40>(v22176)
  t1352 = extract<39:32>(v22176)
  t1353 = extract<31:24>(v22176)
  t1354 = extract<23:16>(v22176)
  t1355 = extract<15:8>(v22176)
  t1356 = extract<63:56>(v22228)
  t1357 = extract<55:48>(v22228)
  t1358 = extract<47:40>(v22228)
  t1359 = extract<39:32>(v22228)
  t1360 = extract<31:24>(v22228)
  t1361 = extract<23:16>(v22228)
  t1362 = extract<15:8>(v22228)
  t1363 = extract<63:56>(v22254)
  t1364 = extract<55:48>(v22254)
  t1365 = extract<47:40>(v22254)
  t1366 = extract<39:32>(v22254)
  t1367 = extract<31:24>(v22254)
  t1368 = extract<23:16>(v22254)
  t1369 = extract<15:8>(v22254)
  t1370 = extract<63:56>(v22280)
  t1371 = extract<55:48>(v22280)
  t1372 = extract<47:40>(v22280)
  t1373 = extract<39:32>(v22280)
  t1374 = extract<31:24>(v22280)
  t1375 = extract<23:16>(v22280)
  t1376 = extract<15:8>(v22280)
  t1377 = extract<63:56>(v22293)
  t1378 = extract<55:48>(v22293)
  t1379 = extract<47:40>(v22293)
  t1380 = extract<39:32>(v22293)
  t1381 = extract<31:24>(v22293)
  t1382 = extract<23:16>(v22293)
  t1383 = extract<15:8>(v22293)
  t1384 = extract<63:56>(v22306)
  t1385 = extract<55:48>(v22306)
  t1386 = extract<47:40>(v22306)
  t1387 = extract<39:32>(v22306)
  t1388 = extract<31:24>(v22306)
  t1389 = extract<23:16>(v22306)
  t1390 = extract<15:8>(v22306)
  t1391 = extract<63:56>(v22174)
  t1392 = extract<55:48>(v22174)
  t1393 = extract<47:40>(v22174)
  t1394 = extract<39:32>(v22174)
  t1395 = extract<31:24>(v22174)
  t1396 = extract<23:16>(v22174)
  t1397 = extract<15:8>(v22174)
  t1398 = extract<63:56>(v22484)
  t1399 = extract<55:48>(v22484)
  t1400 = extract<47:40>(v22484)
  t1401 = extract<39:32>(v22484)
  t1402 = extract<31:24>(v22484)
  t1403 = extract<23:16>(v22484)
  t1404 = extract<15:8>(v22484)
  t1405 = extract<63:56>(v22571)
  t1406 = extract<55:48>(v22571)
  t1407 = extract<47:40>(v22571)
  t1408 = extract<39:32>(v22571)
  t1409 = extract<31:24>(v22571)
  t1410 = extract<23:16>(v22571)
  t1411 = extract<15:8>(v22571)
  t1412 = extract<63:56>(v23401)
  t1413 = extract<55:48>(v23401)
  t1414 = extract<47:40>(v23401)
  t1415 = extract<39:32>(v23401)
  t1416 = extract<31:24>(v23401)
  t1417 = extract<23:16>(v23401)
  t1418 = extract<15:8>(v23401)
  t1419 = extract<63:56>(v23993)
  t1420 = extract<55:48>(v23993)
  t1421 = extract<47:40>(v23993)
  t1422 = extract<39:32>(v23993)
  t1423 = extract<31:24>(v23993)
  t1424 = extract<23:16>(v23993)
  t1425 = extract<15:8>(v23993)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141799ee4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f21d14: mov rbp, rsp
    rbp = v2783;

    // 0x140f21d1e: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140f21d2a: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140f21d32: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x140f21d41: mov rax, rsi
    rax = v2822;

    // 0x140f21d44: sub rax, rcx
    rax = t1;

    // 0x140f21d47: mov r11, rax
    r11 = v2826;

    // 0x140f21d8a: mov r9, rcx
    r9 = v2913;

    // 0x140f21d9e: mov rcx, rdx
    rcx = v2818;

    // 0x140f21da1: mov r8, rdx
    r8 = v2818;

    // 0x140f21daa: mov rdx, rcx
    rdx = v2941;

    // 0x140f21e15: mov rdx, r9
    rdx = v2915;

    // 0x140f21e18: or rdx, r10
    rdx = v2864;

    // 0x140f21e1b: imul rdx, r11
    rdx = v2834;

    // 0x140f21e2c: mov r9, r8
    r9 = v2939;

    // 0x140f21e3a: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x140f21e3f: add r8, rcx
    r8 = t2;

    // 0x140f21e71: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140f21e79: add rcx, r8
    rcx = t3;

    // 0x140f21e87: imul rdi, r10
    rdi = v2972;

    // 0x140f21e8b: imul rsi, r10
    rsi = v2999;

    // 0x140f21e8f: imul rax, r10
    rax = v3026;

    // 0x140f21e93: imul r13, r10
    r13 = v3053;

    // 0x140f21eef: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140f21f08: mov r14, r12
    r14 = v2673;

    // 0x140f21f0b: mov r12, r9
    r12 = v3340;

    // 0x140f21f0e: xor r12, r10
    r12 = v3342;

    // 0x140f21f15: mov rcx, r12
    rcx = v3355;

    // 0x140f21f1c: mov rbx, r12
    rbx = v3355;

    // 0x140f21f44: mov r10, r9
    r10 = v3340;

    // 0x140f21f4b: xor r10, r8
    r10 = v3405;

    // 0x140f21f52: mov rcx, r10
    rcx = v3427;

    // 0x140f21f59: mov r12, r10
    r12 = v3427;

    // 0x140f21f7b: mov r10, r12
    r10 = v3463;

    // 0x140f21fa3: xor r9, r8
    r9 = v3525;

    // 0x140f21faa: mov rcx, r9
    rcx = v3534;

    // 0x140f21fb1: mov r12, r9
    r12 = v3534;

    // 0x140f21fc5: mov rbx, r10
    rbx = v3495;

    // 0x140f21feb: mov rcx, qword ptr [r14]
    rcx = v2710;

    // 0x140f21ff5: mov rcx, qword ptr [r14 + 0x30]
    rcx = v2050;

    // 0x140f2200b: mov r8, qword ptr [r14 + 0x50]
    r8 = v2054;

    // 0x140f2200f: mov rcx, qword ptr [r14 + 0xc0]
    rcx = v2390;

    // 0x140f2201d: mov rcx, qword ptr [r14 + 0xe8]
    rcx = v2051;

    // 0x140f2202b: mov rcx, qword ptr [r14 + 0x100]
    rcx = v2055;

    // 0x140f22039: mov r10, qword ptr [r14 + 0x120]
    r10 = v2057;

    // 0x140f22047: mov r12, qword ptr [r14 + 0x158]
    r12 = v2059;

    // 0x140f2204e: mov rcx, qword ptr [r14 + 0x198]
    rcx = v2729;

    // 0x140f2205c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2805;

    // 0x140f22060: mov r9, qword ptr [rbp - 0x60]
    r9 = v3327;

    // 0x140f22092: mov r14, qword ptr [rbp - 0x50]
    r14 = v3340;

    // 0x140f22096: mov rdx, r14
    rdx = v3792;

    // 0x140f22099: xor rdx, rax
    rdx = v3790;

    // 0x140f220a0: mov rcx, rdx
    rcx = v3803;

    // 0x140f220a7: mov rdi, rdx
    rdi = v3803;

    // 0x140f220dd: imul r11, rcx
    r11 = v3386;

    // 0x140f220e5: imul r11, qword ptr [rbp - 0x20]
    r11 = v3911;

    // 0x140f220ea: mov r9, r11
    r9 = v3919;

    // 0x140f220f7: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2820;

    // 0x140f22130: mov rsi, rax
    rsi = v3973;

    // 0x140f2213d: mov r11, r14
    r11 = v3792;

    // 0x140f22140: mov r8, r14
    r8 = v3792;

    // 0x140f22143: xor r8, rax
    r8 = v3983;

    // 0x140f2214a: mov rcx, r8
    rcx = v3996;

    // 0x140f22151: mov r13, r8
    r13 = v3996;

    // 0x140f22176: mov rdx, r14
    rdx = v3792;

    // 0x140f22179: xor rdx, rax
    rdx = v4055;

    // 0x140f22180: mov rcx, rdx
    rcx = v4066;

    // 0x140f22187: mov rdi, rdx
    rdi = v4066;

    // 0x140f221a2: mov rax, qword ptr [rbp - 8]
    rax = v2864;

    // 0x140f221a6: imul r10, rax
    r10 = v3954;

    // 0x140f221aa: mov rdx, rsi
    rdx = v4025;

    // 0x140f221b4: sub rdx, r12
    rdx = t4;

    // 0x140f221b7: imul rdx, rax
    rdx = v4135;

    // 0x140f221bb: add rdx, r12
    rdx = t5;

    // 0x140f221be: mov rax, qword ptr [rbp - 0x18]
    rax = v2805;

    // 0x140f221c2: mov r8, rax
    r8 = v4155;

    // 0x140f221c5: sub r8, rcx
    r8 = t6;

    // 0x140f221cf: sub rsi, rax
    rsi = t7;

    // 0x140f221d5: mov r12, rdi
    r12 = v4102;

    // 0x140f221fb: mov rax, r14
    rax = v3792;

    // 0x140f221fe: xor rax, r13
    rax = v4215;

    // 0x140f22205: mov rcx, rax
    rcx = v4226;

    // 0x140f2220c: mov r14, rax
    r14 = v4226;

    // 0x140f22246: or rcx, rdi
    rcx = v4195;

    // 0x140f22256: mov rdi, r11
    rdi = v3985;

    // 0x140f22259: xor rdi, rdx
    rdi = v4340;

    // 0x140f22260: mov rcx, rdi
    rcx = v4351;

    // 0x140f22267: mov r9, rdi
    r9 = v4351;

    // 0x140f2229e: imul rsi, rcx
    rsi = v4169;

    // 0x140f222a2: mov r9, rcx
    r9 = v4432;

    // 0x140f222a9: add rsi, r8
    rsi = t8;

    // 0x140f222c0: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3291;

    // 0x140f222d4: mov r14, qword ptr [rbp - 0x30]
    r14 = v2883;

    // 0x140f222d8: imul rsi, r14
    rsi = v4456;

    // 0x140f222dc: mov r11, qword ptr [rbp - 0x38]
    r11 = v3889;

    // 0x140f222e0: imul rax, r11
    rax = v4496;

    // 0x140f222e4: mov r10, qword ptr [rbp - 0x10]
    r10 = v3469;

    // 0x140f222eb: sub rax, rsi
    rax = t9;

    // 0x140f222ee: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3276;

    // 0x140f222f2: imul rax, rdi
    rax = v4526;

    // 0x140f222f6: add rax, rsi
    rax = t10;

    // 0x140f222f9: mov r8, qword ptr [rbp - 0x60]
    r8 = v3327;

    // 0x140f2231c: lea rcx, [rax + rbp]
    rcx = t11;

    // 0x140f22320: add rcx, -0xb0
    rcx = t12;

    // 0x140f22327: neg rax
    rax = t13;

    // 0x140f2232a: imul rax, qword ptr [rbp - 8]
    rax = v4606;

    // 0x140f2233f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3658;

    // 0x140f2237d: imul rcx, r9
    rcx = v4656;

    // 0x140f22384: imul rcx, r14
    rcx = v4695;

    // 0x140f22388: imul rax, r11
    rax = v4683;

    // 0x140f22392: imul rax, rdi
    rax = v4719;

    // 0x140f223a6: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2939;

    // 0x140f223aa: mov r13, qword ptr [rbp - 0x18]
    r13 = v2805;

    // 0x140f223ae: sub rdx, r13
    rdx = t14;

    // 0x140f223b1: add rdx, rcx
    rdx = t15;

    // 0x140f223be: add rcx, rdx
    rcx = t16;

    // 0x140f223c1: mov r12, r8
    r12 = v4548;

    // 0x140f2240e: mov r14, qword ptr [rbp - 8]
    r14 = v2864;

    // 0x140f22412: imul rax, r14
    rax = v4869;

    // 0x140f22416: imul rcx, r11
    rcx = v4770;

    // 0x140f2241a: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3235;

    // 0x140f22421: or rdx, r14
    rdx = v4877;

    // 0x140f22424: mov r14, qword ptr [rbp - 0x28]
    r14 = v2826;

    // 0x140f22428: sub r14, rcx
    r14 = t17;

    // 0x140f2242b: add rcx, r13
    rcx = t18;

    // 0x140f2242e: imul r14, rdx
    r14 = v4898;

    // 0x140f22432: mov r13, r14
    r13 = v4914;

    // 0x140f2248e: mov r13, r15
    r13 = v3927;

    // 0x140f22491: mov r8, qword ptr [rbp - 0x40]
    r8 = v3291;

    // 0x140f224a5: imul rcx, r11
    rcx = v5078;

    // 0x140f224b0: mov rax, r15
    rax = v5090;

    // 0x140f224c3: imul rax, rdx
    rax = v5112;

    // 0x140f224f7: imul rax, r11
    rax = v5165;

    // 0x140f224fb: mov r14, r11
    r14 = v4510;

    // 0x140f224fe: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3469;

    // 0x140f22505: mov r10, qword ptr [rbp - 0x20]
    r10 = v3276;

    // 0x140f22509: imul rax, r10
    rax = v5181;

    // 0x140f2251a: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2941;

    // 0x140f2254b: mov r11, qword ptr [rbp - 8]
    r11 = v2864;

    // 0x140f2255e: imul rdx, r11
    rdx = v5224;

    // 0x140f22583: imul rcx, r11
    rcx = v5324;

    // 0x140f225cc: imul rax, qword ptr [rbp - 0x58]
    rax = v5376;

    // 0x140f225d4: imul rdx, r14
    rdx = v5403;

    // 0x140f225eb: mov r12, qword ptr [rbp - 0x30]
    r12 = v2883;

    // 0x140f225ef: imul rax, r12
    rax = v5415;

    // 0x140f225fc: imul rdx, r10
    rdx = v5466;

    // 0x140f2263d: imul rsi, r10
    rsi = v5540;

    // 0x140f22678: mov r14, r11
    r14 = v5266;

    // 0x140f2267b: imul rdi, r11
    rdi = v5579;

    // 0x140f2268c: mov r11, qword ptr [rbp - 0x60]
    r11 = v3327;

    // 0x140f22690: mov rsi, r11
    rsi = v5629;

    // 0x140f22693: xor rsi, rdi
    rsi = v5627;

    // 0x140f2269a: mov rcx, rsi
    rcx = v5640;

    // 0x140f226a1: mov r10, rsi
    r10 = v5640;

    // 0x140f226b8: mov r9, r11
    r9 = v5629;

    // 0x140f226bb: xor r9, r8
    r9 = v5676;

    // 0x140f226c2: mov rcx, r9
    rcx = v5687;

    // 0x140f226c9: mov rsi, r9
    rsi = v5687;

    // 0x140f226eb: mov r9, r11
    r9 = v5629;

    // 0x140f226ee: xor r9, r8
    r9 = v5738;

    // 0x140f226f5: mov rcx, r9
    rcx = v5749;

    // 0x140f226fc: mov rbx, r9
    rbx = v5749;

    // 0x140f22734: mov r10, r11
    r10 = v5629;

    // 0x140f22737: xor r10, r9
    r10 = v5815;

    // 0x140f2273e: mov rcx, r10
    rcx = v5826;

    // 0x140f22745: mov rbx, r10
    rbx = v5826;

    // 0x140f22766: imul rax, r14
    rax = v5504;

    // 0x140f2277c: mov r9, r11
    r9 = v5629;

    // 0x140f2277f: xor r9, r8
    r9 = v5902;

    // 0x140f22786: mov rcx, r9
    rcx = v5913;

    // 0x140f2278d: mov r10, r9
    r10 = v5913;

    // 0x140f227c1: mov rsi, r11
    rsi = v5629;

    // 0x140f227c4: xor rsi, rdx
    rsi = v5990;

    // 0x140f227cb: mov rcx, rsi
    rcx = v6001;

    // 0x140f227d2: mov r8, rsi
    r8 = v6001;

    // 0x140f227d9: shr r8, cl
    r8 = v6016;

    // 0x140f227f3: mov rdi, r11
    rdi = v5629;

    // 0x140f227f6: xor rdi, rdx
    rdi = v6052;

    // 0x140f227fd: mov rcx, rdi
    rcx = v6063;

    // 0x140f22804: mov rsi, rdi
    rsi = v6063;

    // 0x140f22838: mov r9, r11
    r9 = v5629;

    // 0x140f2283b: xor r9, r8
    r9 = v6139;

    // 0x140f22842: mov rcx, r9
    rcx = v6150;

    // 0x140f22849: mov r10, r9
    r10 = v6150;

    // 0x140f2286a: mov rdx, rcx
    rdx = v6199;

    // 0x140f2287b: mov r9, r11
    r9 = v5629;

    // 0x140f2287e: xor r9, r8
    r9 = v6219;

    // 0x140f22885: mov rcx, r9
    rcx = v6230;

    // 0x140f2288c: mov r10, r9
    r10 = v6230;

    // 0x140f228bf: mov r9, rdx
    r9 = v6320;

    // 0x140f228c6: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4432;

    // 0x140f228db: mov r14, qword ptr [rbp - 0x50]
    r14 = v3340;

    // 0x140f228df: mov rdi, r14
    rdi = v6362;

    // 0x140f228e2: xor rdi, rsi
    rdi = v6360;

    // 0x140f228e9: mov rcx, rdi
    rcx = v6373;

    // 0x140f228f0: mov r8, rdi
    r8 = v6373;

    // 0x140f22912: sub rsi, rax
    rsi = v6420;

    // 0x140f2291c: imul rsi, r9
    rsi = v6430;

    // 0x140f22920: add rsi, rax
    rsi = v6438;

    // 0x140f22933: imul r10, rdx
    r10 = v6460;

    // 0x140f22941: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4953;

    // 0x140f22945: mov r8, rdx
    r8 = v6474;

    // 0x140f2294f: mov rcx, r8
    rcx = v6485;

    // 0x140f22956: mov rdi, r8
    rdi = v6485;

    // 0x140f22974: mov r8, rdx
    r8 = v6474;

    // 0x140f2297e: mov rcx, r8
    rcx = v6544;

    // 0x140f22985: mov rax, r8
    rax = v6544;

    // 0x140f229b0: mov r9, rdx
    r9 = v6474;

    // 0x140f229ba: mov rcx, r9
    rcx = v6611;

    // 0x140f229c1: mov rdi, r9
    rdi = v6611;

    // 0x140f229df: mov r9, rdx
    r9 = v6474;

    // 0x140f229e9: mov rcx, r9
    rcx = v6669;

    // 0x140f229f0: mov r11, r9
    r11 = v6669;

    // 0x140f22a21: mov r11, r13
    r11 = v5064;

    // 0x140f22a27: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3276;

    // 0x140f22a3e: imul rbx, rsi
    rbx = v6767;

    // 0x140f22a4c: mov rax, qword ptr [rbp - 0x38]
    rax = v3889;

    // 0x140f22a5f: mov rdx, r14
    rdx = v6362;

    // 0x140f22a62: xor rdx, rax
    rdx = v6811;

    // 0x140f22a69: mov rcx, rdx
    rcx = v6822;

    // 0x140f22a70: mov rsi, rdx
    rsi = v6822;

    // 0x140f22a9b: imul r9, r13
    r9 = v6887;

    // 0x140f22abd: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2805;

    // 0x140f22ac1: mov rdi, rdx
    rdi = v6921;

    // 0x140f22ac4: xor rdi, rax
    rdi = t19;

    // 0x140f22ac7: imul rdi, rax
    rdi = t20;

    // 0x140f22acb: mov rcx, rdi
    rcx = v6932;

    // 0x140f22ace: shr rcx, 0x3c
    rcx = t21;

    // 0x140f22ad2: mov rsi, rdi
    rsi = v6932;

    // 0x140f22ad5: shr rsi, 0x20
    rsi = t22;

    // 0x140f22ad9: shr rsi, cl
    rsi = t23;

    // 0x140f22ae6: mov r12, rdx
    r12 = v6921;

    // 0x140f22ae9: xor r12, r8
    r12 = t24;

    // 0x140f22aec: imul r12, r8
    r12 = t25;

    // 0x140f22af0: mov rcx, r12
    rcx = v6972;

    // 0x140f22af3: shr rcx, 0x3c
    rcx = t26;

    // 0x140f22af7: mov r14, r12
    r14 = v6972;

    // 0x140f22afa: shr r14, 0x20
    r14 = t27;

    // 0x140f22afe: shr r14, cl
    r14 = t28;

    // 0x140f22b01: xor rsi, rdi
    rsi = t29;

    // 0x140f22b04: imul rsi, rax
    rsi = t30;

    // 0x140f22b08: xor r14, r12
    r14 = t31;

    // 0x140f22b0b: imul r14, r8
    r14 = t32;

    // 0x140f22b0f: xor rsi, r14
    rsi = t33;

    // 0x140f22b1c: xor rax, rsi
    rax = t34;

    // 0x140f22b29: mov rdi, rdx
    rdi = v6921;

    // 0x140f22b2c: xor rdi, rsi
    rdi = t35;

    // 0x140f22b2f: imul rdi, rsi
    rdi = t36;

    // 0x140f22b33: mov rcx, rdi
    rcx = v7050;

    // 0x140f22b36: shr rcx, 0x3c
    rcx = t37;

    // 0x140f22b3a: mov r8, rdi
    r8 = v7050;

    // 0x140f22b3d: shr r8, 0x20
    r8 = t38;

    // 0x140f22b41: shr r8, cl
    r8 = t39;

    // 0x140f22b44: xor r8, rdi
    r8 = t40;

    // 0x140f22b47: imul r8, rsi
    r8 = t41;

    // 0x140f22b4b: xor r8, r14
    r8 = t42;

    // 0x140f22b58: xor rsi, r8
    rsi = t43;

    // 0x140f22b65: mov r8, rdx
    r8 = v6921;

    // 0x140f22b68: xor r8, rdi
    r8 = t44;

    // 0x140f22b6b: imul r8, rdi
    r8 = t45;

    // 0x140f22b6f: mov rcx, r8
    rcx = v7117;

    // 0x140f22b72: shr rcx, 0x3c
    rcx = t46;

    // 0x140f22b76: mov r12, r8
    r12 = v7117;

    // 0x140f22b79: shr r12, 0x20
    r12 = t47;

    // 0x140f22b7d: shr r12, cl
    r12 = t48;

    // 0x140f22b80: or rsi, rax
    rsi = t49;

    // 0x140f22b83: xor r12, r8
    r12 = t50;

    // 0x140f22b86: imul r12, rdi
    r12 = t51;

    // 0x140f22b8a: xor r12, r14
    r12 = t52;

    // 0x140f22b97: xor rax, r12
    rax = t53;

    // 0x140f22b9a: mov r8, qword ptr [rbp - 8]
    r8 = v2864;

    // 0x140f22ba7: imul r15, rdi
    r15 = v6911;

    // 0x140f22bae: or rax, rsi
    rax = t54;

    // 0x140f22bb1: sete r11b
    r11 = t55;

    // 0x140f22bbf: xor rdx, rax
    rdx = t56;

    // 0x140f22bc2: imul rdx, rax
    rdx = t57;

    // 0x140f22bc6: mov rcx, rdx
    rcx = v7222;

    // 0x140f22bc9: shr rcx, 0x3c
    rcx = t58;

    // 0x140f22bcd: mov rsi, rdx
    rsi = v7222;

    // 0x140f22bd0: shr rsi, 0x20
    rsi = t59;

    // 0x140f22bd4: shr rsi, cl
    rsi = t60;

    // 0x140f22bd7: and r11d, r8d
    r11 = t61;

    // 0x140f22bda: xor rsi, rdx
    rsi = t62;

    // 0x140f22bdd: imul rsi, rax
    rsi = t63;

    // 0x140f22be1: xor rsi, r14
    rsi = t64;

    // 0x140f22be4: sub rsi, r10
    rsi = t65;

    // 0x140f22be7: sub rsi, rbx
    rsi = t66;

    // 0x140f22bea: sub rsi, r15
    rsi = t67;

    // 0x140f22bed: sub rsi, r9
    rsi = t68;

    // 0x140f22bfa: add rax, rsi
    rax = t69;

    // 0x140f22c1a: imul rax, r11
    rax = t70;

    // 0x140f22c1e: add rcx, rax
    rcx = t71;

    // 0x140f22c25: mov r12, qword ptr [rbp - 0x68]
    r12 = v2913;

    // 0x140f22c29: or r12, qword ptr [rbp - 0x10]
    r12 = v6747;

    // 0x140f22c31: mov rax, qword ptr [rbp - 0xc8]
    rax = v4415;

    // 0x140f22c38: or rax, qword ptr [rbp - 0xe0]
    rax = v4311;

    // 0x140f22c3f: or r12, qword ptr [rbp - 0xe8]
    r12 = v7386;

    // 0x140f22c46: or r12, rax
    r12 = v7413;

    // 0x140f22c53: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2820;

    // 0x140f22c5d: mov r10, qword ptr [rbp - 0x128]
    r10 = v3110;

    // 0x140f22c64: sub r10, rdx
    r10 = t72;

    // 0x140f22c67: imul r10, r12
    r10 = v7440;

    // 0x140f22c7f: sub rax, r10
    rax = t73;

    // 0x140f22c8c: add rcx, rax
    rcx = t74;

    // 0x140f22c8f: or r11, rdi
    r11 = t75;

    // 0x140f22c92: imul rcx, r13
    rcx = v7490;

    // 0x140f22c96: mov rax, qword ptr [rbp - 0xf8]
    rax = v3076;

    // 0x140f22c9d: mov rbx, qword ptr [rbp - 0x110]
    rbx = v3643;

    // 0x140f22caa: sub rax, r10
    rax = t76;

    // 0x140f22cad: sub rax, rcx
    rax = t77;

    // 0x140f22cba: mov r14, qword ptr [rbp - 0x70]
    r14 = v2939;

    // 0x140f22cc8: add r10, rsi
    r10 = t78;

    // 0x140f22ccb: add r10, rcx
    r10 = t79;

    // 0x140f22cce: imul rax, r11
    rax = t80;

    // 0x140f22cd2: add r10, rax
    r10 = t81;

    // 0x140f22ce2: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3630;

    // 0x140f22ce9: sub rdx, rcx
    rdx = t82;

    // 0x140f22cf6: add rax, rdx
    rax = t83;

    // 0x140f22cfd: imul rax, r12
    rax = v7625;

    // 0x140f22d01: add rax, rcx
    rax = t84;

    // 0x140f22d11: sub rcx, rax
    rcx = t85;

    // 0x140f22d1e: add rsi, rcx
    rsi = t86;

    // 0x140f22d21: imul rsi, r13
    rsi = v7675;

    // 0x140f22d36: sub rcx, rax
    rcx = t87;

    // 0x140f22d39: sub rcx, rsi
    rcx = t88;

    // 0x140f22d46: add rdi, rcx
    rdi = t89;

    // 0x140f22d49: add rsi, rax
    rsi = t90;

    // 0x140f22d56: add r8, rsi
    r8 = t91;

    // 0x140f22d59: imul rdi, r11
    rdi = t92;

    // 0x140f22d5d: add r8, rdi
    r8 = t93;

    // 0x140f22d60: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3697;

    // 0x140f22d67: sub rbx, rdx
    rbx = t94;

    // 0x140f22d6a: mov rax, r12
    rax = v7420;

    // 0x140f22d6d: imul rax, rbx
    rax = v7765;

    // 0x140f22d71: mov r12, rbx
    r12 = v7765;

    // 0x140f22d74: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4953;

    // 0x140f22d78: sub rcx, rdx
    rcx = t95;

    // 0x140f22d7b: sub rcx, rax
    rcx = t96;

    // 0x140f22d81: add rax, rdx
    rax = t97;

    // 0x140f22d84: imul rcx, r13
    rcx = v7791;

    // 0x140f22d88: add rax, rcx
    rax = t98;

    // 0x140f22d8b: sub r12, rcx
    r12 = t99;

    // 0x140f22d8e: mov rdx, r11
    rdx = v7498;

    // 0x140f22d91: imul r12, r11
    r12 = t100;

    // 0x140f22d95: add r12, rax
    r12 = t101;

    // 0x140f22da3: or rcx, qword ptr [rbp - 0xd8]
    rcx = v3235;

    // 0x140f22daa: mov rax, r11
    rax = v7498;

    // 0x140f22dad: or rax, rcx
    rax = v7869;

    // 0x140f22db0: or rax, r13
    rax = t102;

    // 0x140f22dbd: imul rsi, rax
    rsi = t103;

    // 0x140f22dcb: add rdi, rsi
    rdi = t104;

    // 0x140f22ddc: mov r11, qword ptr [rbp - 0x138]
    r11 = v3671;

    // 0x140f22de3: imul rsi, r11
    rsi = t105;

    // 0x140f22de7: or rcx, r13
    rcx = v6804;

    // 0x140f22dea: imul rcx, r11
    rcx = v7905;

    // 0x140f22dfc: imul rax, rcx
    rax = t106;

    // 0x140f22e00: add rax, rsi
    rax = t107;

    // 0x140f22e03: imul r11, r9
    r11 = t108;

    // 0x140f22e14: add r11, rsi
    r11 = t109;

    // 0x140f22e17: imul rcx, rbx
    rcx = t110;

    // 0x140f22e25: add r9, r11
    r9 = t111;

    // 0x140f22e28: add r9, rcx
    r9 = t112;

    // 0x140f22e2b: imul r9, rdx
    r9 = t113;

    // 0x140f22e2f: mov rbx, rdx
    rbx = v7835;

    // 0x140f22e36: add r9, rax
    r9 = t114;

    // 0x140f22e39: mov r11, qword ptr [rbp - 0x60]
    r11 = v3327;

    // 0x140f22e4f: mov rdx, rcx
    rdx = v8042;

    // 0x140f22e5f: or rsi, rdx
    rsi = v8052;

    // 0x140f22e62: imul rdi, r14
    rdi = t115;

    // 0x140f22e86: or rdx, rax
    rdx = v8109;

    // 0x140f22ea5: add r11, rsi
    r11 = v8140;

    // 0x140f22eaa: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6279;

    // 0x140f22eb2: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3344;

    // 0x140f22eb9: mov r14, qword ptr [rbp - 0x18]
    r14 = v7365;

    // 0x140f22eda: mov r8, rdx
    r8 = v8168;

    // 0x140f22ee0: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6126;

    // 0x140f22ee6: or rdi, qword ptr [rbp - 0x68]
    rdi = v7386;

    // 0x140f22eea: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6342;

    // 0x140f22ef1: or rdi, r13
    rdi = v8260;

    // 0x140f22ef4: imul rdi, r11
    rdi = v8144;

    // 0x140f22f05: imul rsi, rbx
    rsi = t116;

    // 0x140f22f09: add rsi, rcx
    rsi = v8302;

    // 0x140f22f13: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4466;

    // 0x140f22f1e: mov r12, qword ptr [rbp - 8]
    r12 = v7420;

    // 0x140f22f22: mov r8, r12
    r8 = v8335;

    // 0x140f22f25: imul r12, qword ptr [rbp - 0x158]
    r12 = v3172;

    // 0x140f22f2d: mov rcx, r12
    rcx = v8339;

    // 0x140f22f3a: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3131;

    // 0x140f22f44: mov r11, qword ptr [rbp - 0x90]
    r11 = v3151;

    // 0x140f22f4b: mov r12, qword ptr [rbp - 0x140]
    r12 = v3710;

    // 0x140f22f52: add r12, r11
    r12 = t117;

    // 0x140f22f55: imul r8, r12
    r8 = v8361;

    // 0x140f22f5c: sub rsi, r8
    rsi = t118;

    // 0x140f22f5f: mov r9, rsi
    r9 = v8381;

    // 0x140f22f62: sub r12, r8
    r12 = t119;

    // 0x140f22f65: add r8, rax
    r8 = t120;

    // 0x140f22f68: mov r14, qword ptr [rbp - 0x148]
    r14 = v3684;

    // 0x140f22f6f: add r11, r14
    r11 = t121;

    // 0x140f22f72: sub r11, rcx
    r11 = t122;

    // 0x140f22f75: mov rsi, r11
    rsi = v8417;

    // 0x140f22f78: add rbx, rcx
    rbx = t123;

    // 0x140f22f82: add rcx, rax
    rcx = t124;

    // 0x140f22f89: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3712;

    // 0x140f22f93: mov r10, qword ptr [rbp - 0x48]
    r10 = v6320;

    // 0x140f22f97: imul rax, r10
    rax = v8467;

    // 0x140f22fab: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4953;

    // 0x140f22fb2: imul rdi, rdx
    rdi = v8500;

    // 0x140f22fb6: mov r11, rdx
    r11 = v8258;

    // 0x140f22fcc: sub r14, rax
    r14 = t125;

    // 0x140f22fd3: sub r14, rdi
    r14 = t126;

    // 0x140f22fd6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6747;

    // 0x140f22fda: imul rdx, rbx
    rdx = v8532;

    // 0x140f22fe1: sub r14, rdx
    r14 = t127;

    // 0x140f22fe4: mov rax, qword ptr [rbp - 0x68]
    rax = v7386;

    // 0x140f22fe8: or rax, qword ptr [rbp - 0xe0]
    rax = v8580;

    // 0x140f22fef: or rax, qword ptr [rbp - 0xc8]
    rax = v8582;

    // 0x140f22ff6: or rax, qword ptr [rbp - 0xe8]
    rax = v8589;

    // 0x140f23007: add rdx, r9
    rdx = t128;

    // 0x140f23014: imul rdi, r10
    rdi = v8613;

    // 0x140f23022: imul r10, rcx
    r10 = v8619;

    // 0x140f23033: imul r9, r11
    r9 = v8627;

    // 0x140f23037: mov r11, qword ptr [rbp - 0x30]
    r11 = v7835;

    // 0x140f2303b: or rax, r11
    rax = t129;

    // 0x140f2303e: or rax, r13
    rax = t130;

    // 0x140f23041: imul rdx, r13
    rdx = v8605;

    // 0x140f23045: imul rsi, r13
    rsi = v8425;

    // 0x140f23060: imul rsi, rbx
    rsi = v8684;

    // 0x140f23074: imul rcx, r13
    rcx = v8706;

    // 0x140f23078: or r13, r11
    r13 = t131;

    // 0x140f2307b: imul r14, r13
    r14 = t132;

    // 0x140f2307f: add r14, r15
    r14 = t133;

    // 0x140f23082: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3344;

    // 0x140f23090: mov r14, qword ptr [rbp - 0xf8]
    r14 = v3076;

    // 0x140f23097: add r14, qword ptr [rbp - 0xc0]
    r14 = t134;

    // 0x140f2309e: sub r14, qword ptr [rbp - 0x20]
    r14 = t135;

    // 0x140f230a2: imul rax, r14
    rax = t136;

    // 0x140f230a6: add rax, qword ptr [rbp - 0x50]
    rax = t137;

    // 0x140f230b1: sub r12, rdx
    r12 = t138;

    // 0x140f230b4: add r8, rdx
    r8 = t139;

    // 0x140f230b7: mov rax, r11
    rax = v8639;

    // 0x140f230ba: imul r12, r11
    r12 = t140;

    // 0x140f230be: add r8, r12
    r8 = t141;

    // 0x140f230c8: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7689;

    // 0x140f230cc: sub rdx, qword ptr [rbp - 0x98]
    rdx = t142;

    // 0x140f230d3: mov r11, qword ptr [rbp - 0x90]
    r11 = v8659;

    // 0x140f230da: sub rdx, r11
    rdx = t143;

    // 0x140f230dd: mov r8, rdx
    r8 = v8844;

    // 0x140f230ea: add rdx, r8
    rdx = t144;

    // 0x140f230ed: mov r8, qword ptr [rbp - 8]
    r8 = v8446;

    // 0x140f230f1: add r8, r11
    r8 = t145;

    // 0x140f230f4: imul rdx, rax
    rdx = t146;

    // 0x140f230f8: add r8, rdx
    r8 = t147;

    // 0x140f2310c: imul rdx, qword ptr [rbp - 0x10]
    rdx = v8897;

    // 0x140f2312c: mov r12, rbx
    r12 = v8737;

    // 0x140f2313f: imul rdx, rax
    rdx = t148;

    // 0x140f23153: add rdi, rdx
    rdi = t149;

    // 0x140f23160: add rax, rdi
    rax = t150;

    // 0x140f23163: add rax, qword ptr [rbp - 0x18]
    rax = t151;

    // 0x140f2316e: pop rbp
    rbp = v2057;

    // 0x14046b58a: mov rsp, r12
    rsp = v8932;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7596;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7755;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7841;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7998;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8306;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8729;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8772;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8813;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8878;

    // 0x14000506b: mov rsi, rcx
    rsi = v9040;

    // 0x14000506e: mov rcx, qword ptr [rsp + 0xa8]
    rcx = v3697;

    // 0x1400050f2: pop rbx
    rbx = v9090;

    // 0x1400050f3: pop rdi
    rdi = v9092;

    // 0x1400050f4: pop rsi
    rsi = v9060;

    // 0x1400050f5: pop r14
    r14 = v9052;

    // 0x1400050f7: pop r15
    r15 = v9076;

    // 0x14038d0ae: pop rax
    rax = v9190;

    // 0x14038d0c9: pop rax
    rax = v9446;

    // 0x14038d18b: pop rbx
    rbx = v9208;

    // 0x14038d18c: pop rax
    rax = v9493;

    // 0x141cdabd1: mov rax, qword ptr [r12]
    rax = v9842;

    // 0x140f21d14: mov rbp, rsp
    rbp = v9948;

    // 0x140f21d1e: mov rcx, qword ptr [r12 + 0x88]
    rcx = v9214;

    // 0x140f21d2a: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v9480;

    // 0x140f21d32: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v9909;

    // 0x140f21d41: mov rax, rsi
    rax = v9987;

    // 0x140f21d44: sub rax, rcx
    rax = t152;

    // 0x140f21d47: mov r11, rax
    r11 = v9991;

    // 0x140f21d8a: mov r9, rcx
    r9 = v10078;

    // 0x140f21d9e: mov rcx, rdx
    rcx = v9983;

    // 0x140f21da1: mov r8, rdx
    r8 = v9983;

    // 0x140f21daa: mov rdx, rcx
    rdx = v10106;

    // 0x140f21e15: mov rdx, r9
    rdx = v10080;

    // 0x140f21e18: or rdx, r10
    rdx = v10029;

    // 0x140f21e2c: mov r9, r8
    r9 = v10104;

    // 0x140f21e3a: mov r8, qword ptr [r12 + 8]
    r8 = v9188;

    // 0x140f21e3f: add r8, rcx
    r8 = t153;

    // 0x140f21e71: mov rcx, qword ptr [r12 + 0x170]
    rcx = v9096;

    // 0x140f21e79: add rcx, r8
    rcx = v10335;

    // 0x140f21eef: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v9571;

    // 0x140f21f08: mov r14, r12
    r14 = v9838;

    // 0x140f21f0b: mov r12, r9
    r12 = v10505;

    // 0x140f21f15: mov rcx, r12
    rcx = v10520;

    // 0x140f21f1c: mov rbx, r12
    rbx = v10520;

    // 0x140f21f44: mov r10, r9
    r10 = v10505;

    // 0x140f21f52: mov rcx, r10
    rcx = v10592;

    // 0x140f21f59: mov r12, r10
    r12 = v10592;

    // 0x140f21f7b: mov r10, r12
    r10 = v10628;

    // 0x140f21faa: mov rcx, r9
    rcx = v10699;

    // 0x140f21fb1: mov r12, r9
    r12 = v10699;

    // 0x140f21fc5: mov rbx, r10
    rbx = v10660;

    // 0x140f21feb: mov rcx, qword ptr [r14]
    rcx = v9875;

    // 0x140f21ff5: mov rcx, qword ptr [r14 + 0x30]
    rcx = v9046;

    // 0x140f22000: mov rcx, qword ptr [r14 + 0x48]
    rcx = v9050;

    // 0x140f2200b: mov r8, qword ptr [r14 + 0x50]
    r8 = v9217;

    // 0x140f2200f: mov rcx, qword ptr [r14 + 0xc0]
    rcx = v9555;

    // 0x140f2201d: mov rcx, qword ptr [r14 + 0xe8]
    rcx = v9070;

    // 0x140f2202b: mov rcx, qword ptr [r14 + 0x100]
    rcx = v9220;

    // 0x140f22039: mov r10, qword ptr [r14 + 0x120]
    r10 = v9082;

    // 0x140f22047: mov r12, qword ptr [r14 + 0x158]
    r12 = v9211;

    // 0x140f2204e: mov rcx, qword ptr [r14 + 0x198]
    rcx = v9894;

    // 0x140f2205c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9970;

    // 0x140f22060: mov r9, qword ptr [rbp - 0x60]
    r9 = v10492;

    // 0x140f22092: mov r14, qword ptr [rbp - 0x50]
    r14 = v10505;

    // 0x140f22096: mov rdx, r14
    rdx = v10957;

    // 0x140f220a0: mov rcx, rdx
    rcx = v10968;

    // 0x140f220a7: mov rdi, rdx
    rdi = v10968;

    // 0x140f220e1: add r11, qword ptr [rbp - 0x10]
    r11 = v10634;

    // 0x140f220ea: mov r9, r11
    r9 = v11084;

    // 0x140f220f7: mov r15, qword ptr [rbp - 0xb8]
    r15 = v9985;

    // 0x140f22105: sub rax, r11
    rax = v11101;

    // 0x140f22130: mov rsi, rax
    rsi = v11138;

    // 0x140f2213d: mov r11, r14
    r11 = v10957;

    // 0x140f22140: mov r8, r14
    r8 = v10957;

    // 0x140f2214a: mov rcx, r8
    rcx = v11161;

    // 0x140f22151: mov r13, r8
    r13 = v11161;

    // 0x140f22176: mov rdx, r14
    rdx = v10957;

    // 0x140f22180: mov rcx, rdx
    rcx = v11231;

    // 0x140f22187: mov rdi, rdx
    rdi = v11231;

    // 0x140f2219f: add r9, rcx
    r9 = v11271;

    // 0x140f221a2: mov rax, qword ptr [rbp - 8]
    rax = v10029;

    // 0x140f221aa: mov rdx, rsi
    rdx = v11190;

    // 0x140f221b4: sub rdx, r12
    rdx = t154;

    // 0x140f221bb: add rdx, r12
    rdx = v10875;

    // 0x140f221be: mov rax, qword ptr [rbp - 0x18]
    rax = v9970;

    // 0x140f221c2: mov r8, rax
    r8 = v11320;

    // 0x140f221c5: sub r8, rcx
    r8 = t155;

    // 0x140f221cf: sub rsi, rax
    rsi = t156;

    // 0x140f221d5: mov r12, rdi
    r12 = v11267;

    // 0x140f221fb: mov rax, r14
    rax = v10957;

    // 0x140f22205: mov rcx, rax
    rcx = v11391;

    // 0x140f2220c: mov r14, rax
    r14 = v11391;

    // 0x140f22256: mov rdi, r11
    rdi = v11150;

    // 0x140f22260: mov rcx, rdi
    rcx = v11516;

    // 0x140f22267: mov r9, rdi
    r9 = v11516;

    // 0x140f222a2: mov r9, rcx
    r9 = v11597;

    // 0x140f222a9: add rsi, r8
    rsi = v11324;

    // 0x140f222c0: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10456;

    // 0x140f222d4: mov r14, qword ptr [rbp - 0x30]
    r14 = v10048;

    // 0x140f222d8: imul rsi, r14
    rsi = v11621;

    // 0x140f222dc: mov r11, qword ptr [rbp - 0x38]
    r11 = v11054;

    // 0x140f222e4: mov r10, qword ptr [rbp - 0x10]
    r10 = v10634;

    // 0x140f222e8: add rax, r10
    rax = v11681;

    // 0x140f222eb: sub rax, rsi
    rax = t157;

    // 0x140f222ee: mov rdi, qword ptr [rbp - 0x20]
    rdi = v10441;

    // 0x140f222f6: add rax, rsi
    rax = v11671;

    // 0x140f222f9: mov r8, qword ptr [rbp - 0x60]
    r8 = v10492;

    // 0x140f2231c: lea rcx, [rax + rbp]
    rcx = t158;

    // 0x140f22320: add rcx, -0xb0
    rcx = t159;

    // 0x140f22327: neg rax
    rax = t160;

    // 0x140f2233f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v10823;

    // 0x140f22381: add rcx, r10
    rcx = v11681;

    // 0x140f22384: imul rcx, r14
    rcx = v11860;

    // 0x140f2238c: add rax, r10
    rax = v11681;

    // 0x140f22396: add rax, rcx
    rax = v11868;

    // 0x140f223a6: mov rdx, qword ptr [rbp - 0x70]
    rdx = v10104;

    // 0x140f223aa: mov r13, qword ptr [rbp - 0x18]
    r13 = v9970;

    // 0x140f223ae: sub rdx, r13
    rdx = t161;

    // 0x140f223b1: add rdx, rcx
    rdx = t162;

    // 0x140f223be: add rcx, rdx
    rcx = t163;

    // 0x140f223c1: mov r12, r8
    r12 = v11713;

    // 0x140f2240e: mov r14, qword ptr [rbp - 8]
    r14 = v10029;

    // 0x140f2241a: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v10400;

    // 0x140f22421: or rdx, r14
    rdx = v12052;

    // 0x140f22424: mov r14, qword ptr [rbp - 0x28]
    r14 = v9991;

    // 0x140f22428: sub r14, rcx
    r14 = v12061;

    // 0x140f2242b: add rcx, r13
    rcx = v11915;

    // 0x140f2242e: imul r14, rdx
    r14 = v12063;

    // 0x140f22432: mov r13, r14
    r13 = v12079;

    // 0x140f2248e: mov r13, r15
    r13 = v11092;

    // 0x140f22491: mov r8, qword ptr [rbp - 0x40]
    r8 = v10456;

    // 0x140f224b0: mov rax, r15
    rax = v12255;

    // 0x140f224bd: add rsi, rcx
    rsi = v12259;

    // 0x140f224c0: sub rax, rcx
    rax = v12261;

    // 0x140f224c3: imul rax, rdx
    rax = v12277;

    // 0x140f224fb: mov r14, r11
    r14 = v11675;

    // 0x140f224fe: mov rbx, qword ptr [rbp - 0x10]
    rbx = v10634;

    // 0x140f22502: add rax, rbx
    rax = v12344;

    // 0x140f22505: mov r10, qword ptr [rbp - 0x20]
    r10 = v10441;

    // 0x140f2251a: mov rdi, qword ptr [rbp - 0x48]
    rdi = v10106;

    // 0x140f22521: sub rcx, rax
    rcx = v12371;

    // 0x140f2254b: mov r11, qword ptr [rbp - 8]
    r11 = v10029;

    // 0x140f2255b: add rax, r15
    rax = v12255;

    // 0x140f225d1: add rax, rbx
    rax = v12344;

    // 0x140f225d8: add rdx, rbx
    rdx = v12344;

    // 0x140f225eb: mov r12, qword ptr [rbp - 0x30]
    r12 = v10048;

    // 0x140f225ef: imul rax, r12
    rax = v12580;

    // 0x140f22600: add r15, rdx
    r15 = v12623;

    // 0x140f22603: sub rcx, rdx
    rcx = v12639;

    // 0x140f22651: sub rdx, rsi
    rdx = v12726;

    // 0x140f22668: add rcx, rsi
    rcx = v12752;

    // 0x140f22678: mov r14, r11
    r14 = v12431;

    // 0x140f2267f: add rdx, rdi
    rdx = v12770;

    // 0x140f2268c: mov r11, qword ptr [rbp - 0x60]
    r11 = v10492;

    // 0x140f22690: mov rsi, r11
    rsi = v12794;

    // 0x140f2269a: mov rcx, rsi
    rcx = v12805;

    // 0x140f226a1: mov r10, rsi
    r10 = v12805;

    // 0x140f226b8: mov r9, r11
    r9 = v12794;

    // 0x140f226c2: mov rcx, r9
    rcx = v12852;

    // 0x140f226c9: mov rsi, r9
    rsi = v12852;

    // 0x140f226eb: mov r9, r11
    r9 = v12794;

    // 0x140f226f5: mov rcx, r9
    rcx = v12914;

    // 0x140f226fc: mov rbx, r9
    rbx = v12914;

    // 0x140f22734: mov r10, r11
    r10 = v12794;

    // 0x140f2273e: mov rcx, r10
    rcx = v12991;

    // 0x140f22745: mov rbx, r10
    rbx = v12991;

    // 0x140f2277c: mov r9, r11
    r9 = v12794;

    // 0x140f22786: mov rcx, r9
    rcx = v13078;

    // 0x140f2278d: mov r10, r9
    r10 = v13078;

    // 0x140f227c1: mov rsi, r11
    rsi = v12794;

    // 0x140f227cb: mov rcx, rsi
    rcx = v13166;

    // 0x140f227d2: mov r8, rsi
    r8 = v13166;

    // 0x140f227f3: mov rdi, r11
    rdi = v12794;

    // 0x140f227fd: mov rcx, rdi
    rcx = v13228;

    // 0x140f22804: mov rsi, rdi
    rsi = v13228;

    // 0x140f22838: mov r9, r11
    r9 = v12794;

    // 0x140f22842: mov rcx, r9
    rcx = v13315;

    // 0x140f22849: mov r10, r9
    r10 = v13315;

    // 0x140f2286a: mov rdx, rcx
    rdx = v13364;

    // 0x140f2287b: mov r9, r11
    r9 = v12794;

    // 0x140f22885: mov rcx, r9
    rcx = v13395;

    // 0x140f2288c: mov r10, r9
    r10 = v13395;

    // 0x140f228bf: mov r9, rdx
    r9 = v13485;

    // 0x140f228c6: mov rdx, qword ptr [rbp - 0x58]
    rdx = v11597;

    // 0x140f228db: mov r14, qword ptr [rbp - 0x50]
    r14 = v10505;

    // 0x140f228df: mov rdi, r14
    rdi = v13527;

    // 0x140f228e9: mov rcx, rdi
    rcx = v13538;

    // 0x140f228f0: mov r8, rdi
    r8 = v13538;

    // 0x140f22912: sub rsi, rax
    rsi = v13585;

    // 0x140f2291c: imul rsi, r9
    rsi = v13595;

    // 0x140f22920: add rsi, rax
    rsi = v13603;

    // 0x140f22941: mov rdx, qword ptr [rbp - 0x28]
    rdx = v12118;

    // 0x140f22945: mov r8, rdx
    r8 = v13639;

    // 0x140f22948: xor r8, rax
    r8 = v13637;

    // 0x140f2294f: mov rcx, r8
    rcx = v13650;

    // 0x140f22956: mov rdi, r8
    rdi = v13650;

    // 0x140f22960: add r10, rsi
    r10 = v13607;

    // 0x140f22974: mov r8, rdx
    r8 = v13639;

    // 0x140f22977: xor r8, rsi
    r8 = v13698;

    // 0x140f2297e: mov rcx, r8
    rcx = v13709;

    // 0x140f22985: mov rax, r8
    rax = v13709;

    // 0x140f229b0: mov r9, rdx
    r9 = v13639;

    // 0x140f229b3: xor r9, r8
    r9 = v13765;

    // 0x140f229ba: mov rcx, r9
    rcx = v13776;

    // 0x140f229c1: mov rdi, r9
    rdi = v13776;

    // 0x140f229df: mov r9, rdx
    r9 = v13639;

    // 0x140f229e2: xor r9, r8
    r9 = v13823;

    // 0x140f229e9: mov rcx, r9
    rcx = v13834;

    // 0x140f229f0: mov r11, r9
    r11 = v13834;

    // 0x140f229f7: shr r11, cl
    r11 = v13849;

    // 0x140f22a21: mov r11, r13
    r11 = v12229;

    // 0x140f22a27: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10441;

    // 0x140f22a4c: mov rax, qword ptr [rbp - 0x38]
    rax = v11054;

    // 0x140f22a5f: mov rdx, r14
    rdx = v13527;

    // 0x140f22a69: mov rcx, rdx
    rcx = v13987;

    // 0x140f22a70: mov rsi, rdx
    rsi = v13987;

    // 0x140f22a8b: sub rsi, rbx
    rsi = v14034;

    // 0x140f22aa3: add rax, r10
    rax = v13679;

    // 0x140f22abd: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9970;

    // 0x140f22ac1: mov rdi, rdx
    rdi = v14086;

    // 0x140f22ac4: xor rdi, rax
    rdi = t164;

    // 0x140f22ac7: imul rdi, rax
    rdi = t165;

    // 0x140f22acb: mov rcx, rdi
    rcx = v14097;

    // 0x140f22ace: shr rcx, 0x3c
    rcx = t166;

    // 0x140f22ad2: mov rsi, rdi
    rsi = v14097;

    // 0x140f22ad5: shr rsi, 0x20
    rsi = t167;

    // 0x140f22ad9: shr rsi, cl
    rsi = t168;

    // 0x140f22ae6: mov r12, rdx
    r12 = v14086;

    // 0x140f22ae9: xor r12, r8
    r12 = t169;

    // 0x140f22aec: imul r12, r8
    r12 = t170;

    // 0x140f22af0: mov rcx, r12
    rcx = v14137;

    // 0x140f22af3: shr rcx, 0x3c
    rcx = t171;

    // 0x140f22af7: mov r14, r12
    r14 = v14137;

    // 0x140f22afa: shr r14, 0x20
    r14 = t172;

    // 0x140f22afe: shr r14, cl
    r14 = t173;

    // 0x140f22b01: xor rsi, rdi
    rsi = t174;

    // 0x140f22b04: imul rsi, rax
    rsi = t175;

    // 0x140f22b08: xor r14, r12
    r14 = t176;

    // 0x140f22b0b: imul r14, r8
    r14 = t177;

    // 0x140f22b0f: xor rsi, r14
    rsi = t178;

    // 0x140f22b1c: xor rax, rsi
    rax = t179;

    // 0x140f22b29: mov rdi, rdx
    rdi = v14086;

    // 0x140f22b2c: xor rdi, rsi
    rdi = t180;

    // 0x140f22b2f: imul rdi, rsi
    rdi = t181;

    // 0x140f22b33: mov rcx, rdi
    rcx = v14215;

    // 0x140f22b36: shr rcx, 0x3c
    rcx = t182;

    // 0x140f22b3a: mov r8, rdi
    r8 = v14215;

    // 0x140f22b3d: shr r8, 0x20
    r8 = t183;

    // 0x140f22b41: shr r8, cl
    r8 = t184;

    // 0x140f22b44: xor r8, rdi
    r8 = t185;

    // 0x140f22b47: imul r8, rsi
    r8 = t186;

    // 0x140f22b4b: xor r8, r14
    r8 = t187;

    // 0x140f22b58: xor rsi, r8
    rsi = t188;

    // 0x140f22b65: mov r8, rdx
    r8 = v14086;

    // 0x140f22b68: xor r8, rdi
    r8 = t189;

    // 0x140f22b6b: imul r8, rdi
    r8 = t190;

    // 0x140f22b6f: mov rcx, r8
    rcx = v14282;

    // 0x140f22b72: shr rcx, 0x3c
    rcx = t191;

    // 0x140f22b76: mov r12, r8
    r12 = v14282;

    // 0x140f22b79: shr r12, 0x20
    r12 = t192;

    // 0x140f22b7d: shr r12, cl
    r12 = t193;

    // 0x140f22b80: or rsi, rax
    rsi = t194;

    // 0x140f22b83: xor r12, r8
    r12 = t195;

    // 0x140f22b86: imul r12, rdi
    r12 = t196;

    // 0x140f22b8a: xor r12, r14
    r12 = t197;

    // 0x140f22b97: xor rax, r12
    rax = t198;

    // 0x140f22b9a: mov r8, qword ptr [rbp - 8]
    r8 = v10029;

    // 0x140f22bae: or rax, rsi
    rax = t199;

    // 0x140f22bb1: sete r11b
    r11 = t200;

    // 0x140f22bbf: xor rdx, rax
    rdx = t201;

    // 0x140f22bc2: imul rdx, rax
    rdx = t202;

    // 0x140f22bc6: mov rcx, rdx
    rcx = v14387;

    // 0x140f22bc9: shr rcx, 0x3c
    rcx = t203;

    // 0x140f22bcd: mov rsi, rdx
    rsi = v14387;

    // 0x140f22bd0: shr rsi, 0x20
    rsi = t204;

    // 0x140f22bd4: shr rsi, cl
    rsi = t205;

    // 0x140f22bda: xor rsi, rdx
    rsi = t206;

    // 0x140f22bdd: imul rsi, rax
    rsi = t207;

    // 0x140f22be1: xor rsi, r14
    rsi = t208;

    // 0x140f22be4: sub rsi, r10
    rsi = t209;

    // 0x140f22be7: sub rsi, rbx
    rsi = v14441;

    // 0x140f22bea: sub rsi, r15
    rsi = v14449;

    // 0x140f22bed: sub rsi, r9
    rsi = v14457;

    // 0x140f22bfa: add rax, rsi
    rax = t210;

    // 0x140f22c04: add r10, rbx
    r10 = v14483;

    // 0x140f22c07: add r10, r9
    r10 = v14491;

    // 0x140f22c0a: add r10, r15
    r10 = v14499;

    // 0x140f22c1e: add rcx, rax
    rcx = v14517;

    // 0x140f22c25: mov r12, qword ptr [rbp - 0x68]
    r12 = v10078;

    // 0x140f22c29: or r12, qword ptr [rbp - 0x10]
    r12 = v13912;

    // 0x140f22c31: mov rax, qword ptr [rbp - 0xc8]
    rax = v11580;

    // 0x140f22c3f: or r12, qword ptr [rbp - 0xe8]
    r12 = v11367;

    // 0x140f22c53: mov r15, qword ptr [rbp - 0xb8]
    r15 = v9985;

    // 0x140f22c5d: mov r10, qword ptr [rbp - 0x128]
    r10 = v10275;

    // 0x140f22c64: sub r10, rdx
    r10 = t211;

    // 0x140f22c67: imul r10, r12
    r10 = v14604;

    // 0x140f22c7f: sub rax, r10
    rax = t212;

    // 0x140f22c8c: add rcx, rax
    rcx = t213;

    // 0x140f22c8f: or r11, rdi
    r11 = v14356;

    // 0x140f22c96: mov rax, qword ptr [rbp - 0xf8]
    rax = v10241;

    // 0x140f22c9d: mov rbx, qword ptr [rbp - 0x110]
    rbx = v10808;

    // 0x140f22ca4: add rax, rbx
    rax = t214;

    // 0x140f22ca7: sub rax, rdx
    rax = t215;

    // 0x140f22caa: sub rax, r10
    rax = t216;

    // 0x140f22cad: sub rax, rcx
    rax = v14693;

    // 0x140f22cba: mov r14, qword ptr [rbp - 0x70]
    r14 = v10104;

    // 0x140f22cc8: add r10, rsi
    r10 = t217;

    // 0x140f22ccb: add r10, rcx
    r10 = v14740;

    // 0x140f22cd2: add r10, rax
    r10 = v14748;

    // 0x140f22ce2: mov rdx, qword ptr [rbp - 0x118]
    rdx = v10795;

    // 0x140f22ce9: sub rdx, rcx
    rdx = t218;

    // 0x140f22cf6: add rax, rdx
    rax = t219;

    // 0x140f22cfd: imul rax, r12
    rax = v14789;

    // 0x140f22d01: add rax, rcx
    rax = t220;

    // 0x140f22d11: sub rcx, rax
    rcx = t221;

    // 0x140f22d1e: add rsi, rcx
    rsi = t222;

    // 0x140f22d36: sub rcx, rax
    rcx = t223;

    // 0x140f22d39: sub rcx, rsi
    rcx = v14871;

    // 0x140f22d46: add rdi, rcx
    rdi = t224;

    // 0x140f22d49: add rsi, rax
    rsi = v14812;

    // 0x140f22d56: add r8, rsi
    r8 = t225;

    // 0x140f22d5d: add r8, rdi
    r8 = v14907;

    // 0x140f22d60: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v10862;

    // 0x140f22d67: sub rbx, rdx
    rbx = t226;

    // 0x140f22d6a: mov rax, r12
    rax = v14584;

    // 0x140f22d6d: imul rax, rbx
    rax = v14929;

    // 0x140f22d71: mov r12, rbx
    r12 = v14929;

    // 0x140f22d74: mov rcx, qword ptr [rbp - 0x28]
    rcx = v12118;

    // 0x140f22d78: sub rcx, rdx
    rcx = t227;

    // 0x140f22d7b: sub rcx, rax
    rcx = t228;

    // 0x140f22d81: add rax, rdx
    rax = t229;

    // 0x140f22d88: add rax, rcx
    rax = v14971;

    // 0x140f22d8b: sub r12, rcx
    r12 = v14963;

    // 0x140f22d8e: mov rdx, r11
    rdx = v14662;

    // 0x140f22d95: add r12, rax
    r12 = v14983;

    // 0x140f22da3: or rcx, qword ptr [rbp - 0xd8]
    rcx = v10400;

    // 0x140f22daa: mov rax, r11
    rax = v14662;

    // 0x140f22dad: or rax, rcx
    rax = v15026;

    // 0x140f22db0: or rax, r13
    rax = v15035;

    // 0x140f22dbd: imul rsi, rax
    rsi = v15049;

    // 0x140f22ddc: mov r11, qword ptr [rbp - 0x138]
    r11 = v10836;

    // 0x140f22de3: imul rsi, r11
    rsi = t230;

    // 0x140f22de7: or rcx, r13
    rcx = v15026;

    // 0x140f22dea: imul rcx, r11
    rcx = v15069;

    // 0x140f22dfc: imul rax, rcx
    rax = t231;

    // 0x140f22e00: add rax, rsi
    rax = t232;

    // 0x140f22e03: imul r11, r9
    r11 = t233;

    // 0x140f22e14: add r11, rsi
    r11 = t234;

    // 0x140f22e17: imul rcx, rbx
    rcx = t235;

    // 0x140f22e25: add r9, r11
    r9 = t236;

    // 0x140f22e28: add r9, rcx
    r9 = t237;

    // 0x140f22e2f: mov rbx, rdx
    rbx = v14999;

    // 0x140f22e36: add r9, rax
    r9 = v15094;

    // 0x140f22e39: mov r11, qword ptr [rbp - 0x60]
    r11 = v10492;

    // 0x140f22e4f: mov rdx, rcx
    rdx = v15206;

    // 0x140f22e62: imul rdi, r14
    rdi = v14711;

    // 0x140f22e86: or rdx, rax
    rdx = v15273;

    // 0x140f22eaa: mov rdx, qword ptr [rbp - 0x78]
    rdx = v13444;

    // 0x140f22eb2: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v10509;

    // 0x140f22eb9: mov r14, qword ptr [rbp - 0x18]
    r14 = v14529;

    // 0x140f22eda: mov r8, rdx
    r8 = v15332;

    // 0x140f22ee0: mov rdi, qword ptr [rbp - 0x40]
    rdi = v13291;

    // 0x140f22ee6: or rdi, qword ptr [rbp - 0x68]
    rdi = v14550;

    // 0x140f22eea: mov rdx, qword ptr [rbp - 0x58]
    rdx = v13507;

    // 0x140f22eee: or rdi, rdx
    rdi = v15422;

    // 0x140f22ef1: or rdi, r13
    rdi = v13969;

    // 0x140f22eff: add rcx, rdi
    rcx = v15298;

    // 0x140f22f02: sub rsi, rdi
    rsi = v15442;

    // 0x140f22f09: add rsi, rcx
    rsi = v15450;

    // 0x140f22f13: mov rsi, qword ptr [rbp - 0x120]
    rsi = v11631;

    // 0x140f22f1e: mov r12, qword ptr [rbp - 8]
    r12 = v14584;

    // 0x140f22f22: mov r8, r12
    r8 = v15499;

    // 0x140f22f25: imul r12, qword ptr [rbp - 0x158]
    r12 = v10337;

    // 0x140f22f2d: mov rcx, r12
    rcx = v15503;

    // 0x140f22f3a: mov rbx, qword ptr [rbp - 0x98]
    rbx = v10296;

    // 0x140f22f44: mov r11, qword ptr [rbp - 0x90]
    r11 = v10316;

    // 0x140f22f4b: mov r12, qword ptr [rbp - 0x140]
    r12 = v10875;

    // 0x140f22f52: add r12, r11
    r12 = v15523;

    // 0x140f22f55: imul r8, r12
    r8 = v15525;

    // 0x140f22f5c: sub rsi, r8
    rsi = t238;

    // 0x140f22f5f: mov r9, rsi
    r9 = v15545;

    // 0x140f22f62: sub r12, r8
    r12 = t239;

    // 0x140f22f65: add r8, rax
    r8 = v15533;

    // 0x140f22f68: mov r14, qword ptr [rbp - 0x148]
    r14 = v10849;

    // 0x140f22f6f: add r11, r14
    r11 = v15571;

    // 0x140f22f72: sub r11, rcx
    r11 = t240;

    // 0x140f22f75: mov rsi, r11
    rsi = v15581;

    // 0x140f22f78: add rbx, rcx
    rbx = t241;

    // 0x140f22f82: add rcx, rax
    rcx = v15507;

    // 0x140f22f89: mov rcx, qword ptr [rbp - 0x150]
    rcx = v10877;

    // 0x140f22f93: mov r10, qword ptr [rbp - 0x48]
    r10 = v13485;

    // 0x140f22f97: imul rax, r10
    rax = v15631;

    // 0x140f22fab: mov rdi, qword ptr [rbp - 0x28]
    rdi = v12118;

    // 0x140f22faf: sub rdi, rax
    rdi = v15662;

    // 0x140f22fb6: mov r11, rdx
    r11 = v15422;

    // 0x140f22fb9: sub rcx, rax
    rcx = v15655;

    // 0x140f22fbc: sub rcx, rdi
    rcx = v15678;

    // 0x140f22fcc: sub r14, rax
    r14 = v15571;

    // 0x140f22fd3: sub r14, rdi
    r14 = v15704;

    // 0x140f22fd6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v13912;

    // 0x140f22fde: add r15, rdx
    r15 = v15724;

    // 0x140f22fe1: sub r14, rdx
    r14 = v15714;

    // 0x140f22fe4: mov rax, qword ptr [rbp - 0x68]
    rax = v14550;

    // 0x140f22fe8: or rax, qword ptr [rbp - 0xe0]
    rax = v11476;

    // 0x140f22ff6: or rax, qword ptr [rbp - 0xe8]
    rax = v15753;

    // 0x140f23007: add rdx, r9
    rdx = t242;

    // 0x140f23014: imul rdi, r10
    rdi = v15777;

    // 0x140f23022: imul r10, rcx
    r10 = v15783;

    // 0x140f23037: mov r11, qword ptr [rbp - 0x30]
    r11 = v14999;

    // 0x140f2303b: or rax, r11
    rax = v15760;

    // 0x140f2303e: or rax, r13
    rax = v15805;

    // 0x140f23050: sub r10, r9
    r10 = v15785;

    // 0x140f23064: sub r10, rsi
    r10 = v15838;

    // 0x140f23078: or r13, r11
    r13 = v15803;

    // 0x140f2307f: add r14, r15
    r14 = v15728;

    // 0x140f23082: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v10509;

    // 0x140f23090: mov r14, qword ptr [rbp - 0xf8]
    r14 = v10241;

    // 0x140f23097: add r14, qword ptr [rbp - 0xc0]
    r14 = t243;

    // 0x140f2309e: sub r14, qword ptr [rbp - 0x20]
    r14 = t244;

    // 0x140f230a2: imul rax, r14
    rax = v15924;

    // 0x140f230a6: add rax, qword ptr [rbp - 0x50]
    rax = t245;

    // 0x140f230b1: sub r12, rdx
    r12 = v15555;

    // 0x140f230b4: add r8, rdx
    r8 = v15563;

    // 0x140f230b7: mov rax, r11
    rax = v15803;

    // 0x140f230be: add r8, r12
    r8 = v15963;

    // 0x140f230c8: mov rdx, qword ptr [rbp - 0x38]
    rdx = v14853;

    // 0x140f230cc: sub rdx, qword ptr [rbp - 0x98]
    rdx = t246;

    // 0x140f230d3: mov r11, qword ptr [rbp - 0x90]
    r11 = v15823;

    // 0x140f230da: sub rdx, r11
    rdx = v15998;

    // 0x140f230dd: mov r8, rdx
    r8 = v16008;

    // 0x140f230ea: add rdx, r8
    rdx = t247;

    // 0x140f230ed: mov r8, qword ptr [rbp - 8]
    r8 = v15610;

    // 0x140f230f1: add r8, r11
    r8 = v16028;

    // 0x140f230f8: add r8, rdx
    r8 = v16030;

    // 0x140f23122: add r8, rdx
    r8 = v16069;

    // 0x140f2312c: mov r12, rbx
    r12 = v15901;

    // 0x140f2312f: sub r10, rcx
    r10 = v15860;

    // 0x140f2314a: add rdi, r9
    rdi = v16120;

    // 0x140f2314d: add rdi, rsi
    rdi = v16128;

    // 0x140f23150: add rdi, rcx
    rdi = v16136;

    // 0x140f23153: add rdi, rdx
    rdi = v16144;

    // 0x140f2316e: pop rbp
    rbp = v9082;

    // 0x1426c71fb: mov rbp, rsp
    rbp = v16191;

    // 0x1426c7205: mov rbx, qword ptr [r12 + 0x88]
    rbx = v9214;

    // 0x1426c720d: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v15239;

    // 0x1426c721c: mov rdx, qword ptr [r12 + 0x198]
    rdx = v16077;

    // 0x1426c7224: mov r11, r12
    r11 = v16096;

    // 0x1426c7261: mov rsi, rcx
    rsi = v16288;

    // 0x1426c7290: add r9, rcx
    r9 = v16346;

    // 0x1426c729f: mov r12, rdx
    r12 = v16228;

    // 0x1426c72e1: mov rsi, rbx
    rsi = v16213;

    // 0x1426c72e4: xor rsi, rdx
    rsi = t248;

    // 0x1426c72e7: imul rsi, rdx
    rsi = t249;

    // 0x1426c72eb: mov rcx, rsi
    rcx = v16460;

    // 0x1426c72ee: shr rcx, 0x3c
    rcx = t250;

    // 0x1426c72f2: mov rax, rsi
    rax = v16460;

    // 0x1426c72f5: shr rax, 0x20
    rax = t251;

    // 0x1426c72f9: shr rax, cl
    rax = t252;

    // 0x1426c72fc: xor rax, rsi
    rax = t253;

    // 0x1426c7309: mov r8, rbx
    r8 = v16213;

    // 0x1426c730c: xor r8, rsi
    r8 = t254;

    // 0x1426c730f: imul r8, rsi
    r8 = t255;

    // 0x1426c7313: mov rcx, r8
    rcx = v16507;

    // 0x1426c7316: shr rcx, 0x3c
    rcx = t256;

    // 0x1426c731a: mov r10, r8
    r10 = v16507;

    // 0x1426c731d: shr r10, 0x20
    r10 = t257;

    // 0x1426c7321: shr r10, cl
    r10 = t258;

    // 0x1426c7324: imul rax, rdx
    rax = t259;

    // 0x1426c7328: xor r10, r8
    r10 = t260;

    // 0x1426c732b: imul r10, rsi
    r10 = t261;

    // 0x1426c732f: xor rax, r10
    rax = t262;

    // 0x1426c733e: xor rcx, rax
    rcx = t263;

    // 0x1426c7345: setne dl
    rdx = t264;

    // 0x1426c7355: mov rdx, rbx
    rdx = v16213;

    // 0x1426c7358: xor rdx, rax
    rdx = t265;

    // 0x1426c735b: imul rdx, rax
    rdx = t266;

    // 0x1426c735f: mov rcx, rdx
    rcx = v16605;

    // 0x1426c7362: shr rcx, 0x3c
    rcx = t267;

    // 0x1426c7366: mov r8, rdx
    r8 = v16605;

    // 0x1426c7369: shr r8, 0x20
    r8 = t268;

    // 0x1426c736d: shr r8, cl
    r8 = t269;

    // 0x1426c7370: xor r8, rdx
    r8 = t270;

    // 0x1426c7373: imul r8, rax
    r8 = t271;

    // 0x1426c7377: xor r8, r10
    r8 = t272;

    // 0x1426c738a: xor rax, r8
    rax = t273;

    // 0x1426c7391: setne dil
    rdi = t274;

    // 0x1426c739f: mov rdx, rbx
    rdx = v16213;

    // 0x1426c73a2: xor rdx, rax
    rdx = t275;

    // 0x1426c73a5: imul rdx, rax
    rdx = t276;

    // 0x1426c73a9: mov rcx, rdx
    rcx = v16703;

    // 0x1426c73ac: shr rcx, 0x3c
    rcx = t277;

    // 0x1426c73b0: mov r8, rdx
    r8 = v16703;

    // 0x1426c73b3: shr r8, 0x20
    r8 = t278;

    // 0x1426c73b7: shr r8, cl
    r8 = t279;

    // 0x1426c73ba: xor r8, rdx
    r8 = t280;

    // 0x1426c73bd: imul r8, rax
    r8 = t281;

    // 0x1426c73c1: xor r8, r10
    r8 = t282;

    // 0x1426c73d0: xor rax, r8
    rax = t283;

    // 0x1426c73da: setne cl
    rcx = t284;

    // 0x1426c73e0: mov rax, qword ptr [r11 + 0x158]
    rax = v15977;

    // 0x1426c73f1: mov rdx, rax
    rdx = v16786;

    // 0x1426c73f4: mov r10, rax
    r10 = v16786;

    // 0x1426c73f7: xor rdx, r14
    rdx = t285;

    // 0x1426c73fa: imul rdx, r14
    rdx = t286;

    // 0x1426c73fe: mov rcx, rdx
    rcx = v16801;

    // 0x1426c7401: shr rcx, 0x3c
    rcx = t287;

    // 0x1426c7405: mov rax, rdx
    rax = v16801;

    // 0x1426c7408: shr rax, 0x20
    rax = t288;

    // 0x1426c740c: shr rax, cl
    rax = t289;

    // 0x1426c7419: mov r8, r10
    r8 = v16792;

    // 0x1426c741c: mov r11, r10
    r11 = v16792;

    // 0x1426c741f: xor r8, r13
    r8 = t290;

    // 0x1426c7422: imul r8, r13
    r8 = t291;

    // 0x1426c7426: mov rcx, r8
    rcx = v16843;

    // 0x1426c7429: shr rcx, 0x3c
    rcx = t292;

    // 0x1426c742d: mov r10, r8
    r10 = v16843;

    // 0x1426c7430: shr r10, 0x20
    r10 = t293;

    // 0x1426c7434: shr r10, cl
    r10 = t294;

    // 0x1426c7437: xor rax, rdx
    rax = t295;

    // 0x1426c743a: imul rax, r14
    rax = t296;

    // 0x1426c743e: xor r10, r8
    r10 = t297;

    // 0x1426c7441: imul r10, r13
    r10 = t298;

    // 0x1426c7445: xor rax, r10
    rax = t299;

    // 0x1426c7452: xor r8, rax
    r8 = t300;

    // 0x1426c745f: mov rdx, r11
    rdx = v16834;

    // 0x1426c7469: xor rdx, rax
    rdx = t301;

    // 0x1426c746c: imul rdx, rax
    rdx = t302;

    // 0x1426c7470: mov rcx, rdx
    rcx = v16932;

    // 0x1426c7473: shr rcx, 0x3c
    rcx = t303;

    // 0x1426c7477: mov r14, rdx
    r14 = v16932;

    // 0x1426c747a: shr r14, 0x20
    r14 = t304;

    // 0x1426c747e: shr r14, cl
    r14 = t305;

    // 0x1426c7481: xor r14, rdx
    r14 = t306;

    // 0x1426c7484: imul r14, rax
    r14 = t307;

    // 0x1426c7488: xor r14, r10
    r14 = t308;

    // 0x1426c7495: xor rax, r14
    rax = t309;

    // 0x1426c749b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v16381;

    // 0x1426c74a2: or rax, r8
    rax = t310;

    // 0x1426c74a5: sete al
    rax = t311;

    // 0x1426c74b2: mov r14, r11
    r14 = v16834;

    // 0x1426c74b5: xor r14, r8
    r14 = t312;

    // 0x1426c74b8: imul r14, r8
    r14 = t313;

    // 0x1426c74bc: mov rcx, r14
    rcx = v17019;

    // 0x1426c74bf: shr rcx, 0x3c
    rcx = t314;

    // 0x1426c74c3: mov r13, r14
    r13 = v17019;

    // 0x1426c74c6: shr r13, 0x20
    r13 = t315;

    // 0x1426c74ca: shr r13, cl
    r13 = t316;

    // 0x1426c74cd: xor r13, r14
    r13 = t317;

    // 0x1426c74d0: imul r13, r8
    r13 = t318;

    // 0x1426c74d4: and al, dl
    rax = t319;

    // 0x1426c74d6: xor r13, r10
    r13 = t320;

    // 0x1426c74eb: sete cl
    rcx = t321;

    // 0x1426c74f3: mov r13, rcx
    r13 = v17089;

    // 0x1426c7507: mov rdx, rbx
    rdx = v16213;

    // 0x1426c750a: mov rax, rbx
    rax = v16213;

    // 0x1426c750d: xor rax, r14
    rax = t322;

    // 0x1426c7510: imul rax, r14
    rax = t323;

    // 0x1426c7514: mov rcx, rax
    rcx = v17122;

    // 0x1426c7517: shr rcx, 0x3c
    rcx = t324;

    // 0x1426c751b: mov r12, rax
    r12 = v17122;

    // 0x1426c751e: shr r12, 0x20
    r12 = t325;

    // 0x1426c7522: shr r12, cl
    r12 = t326;

    // 0x1426c752f: xor rbx, r8
    rbx = t327;

    // 0x1426c7532: imul rbx, r8
    rbx = t328;

    // 0x1426c7536: mov rcx, rbx
    rcx = v17160;

    // 0x1426c7539: shr rcx, 0x3c
    rcx = t329;

    // 0x1426c753d: mov r11, rbx
    r11 = v17160;

    // 0x1426c7540: shr r11, 0x20
    r11 = t330;

    // 0x1426c7544: shr r11, cl
    r11 = t331;

    // 0x1426c7547: xor r12, rax
    r12 = t332;

    // 0x1426c754a: imul r12, r14
    r12 = t333;

    // 0x1426c754e: xor r11, rbx
    r11 = t334;

    // 0x1426c7551: imul r11, r8
    r11 = t335;

    // 0x1426c7555: xor r11, r12
    r11 = t336;

    // 0x1426c7562: xor r14, r11
    r14 = t337;

    // 0x1426c7576: mov r8, rdx
    r8 = v17111;

    // 0x1426c7579: xor r8, rax
    r8 = t338;

    // 0x1426c757c: imul r8, rax
    r8 = t339;

    // 0x1426c7580: mov rcx, r8
    rcx = v17249;

    // 0x1426c7583: shr rcx, 0x3c
    rcx = t340;

    // 0x1426c7587: mov r11, r8
    r11 = v17249;

    // 0x1426c758a: shr r11, 0x20
    r11 = t341;

    // 0x1426c758e: shr r11, cl
    r11 = t342;

    // 0x1426c7591: xor r11, r8
    r11 = t343;

    // 0x1426c7594: imul r11, rax
    r11 = t344;

    // 0x1426c7598: xor r11, r12
    r11 = t345;

    // 0x1426c75a5: xor rax, r11
    rax = t346;

    // 0x1426c75b2: xor rdx, r8
    rdx = t347;

    // 0x1426c75b5: imul rdx, r8
    rdx = t348;

    // 0x1426c75b9: mov rcx, rdx
    rcx = v17314;

    // 0x1426c75bc: shr rcx, 0x3c
    rcx = t349;

    // 0x1426c75c0: mov rbx, rdx
    rbx = v17314;

    // 0x1426c75c3: shr rbx, 0x20
    rbx = t350;

    // 0x1426c75c7: shr rbx, cl
    rbx = t351;

    // 0x1426c75ca: or rax, r14
    rax = t352;

    // 0x1426c75cd: xor rbx, rdx
    rbx = t353;

    // 0x1426c75d0: imul rbx, r8
    rbx = t354;

    // 0x1426c75d4: xor rbx, r12
    rbx = t355;

    // 0x1426c75e1: xor rcx, rbx
    rcx = t356;

    // 0x1426c75e7: or rcx, rax
    rcx = t357;

    // 0x1426c75ea: sete r8b
    r8 = t358;

    // 0x1426c75ee: mov eax, dword ptr [rbp - 0x50]
    rax = t359;

    // 0x1426c75f1: or eax, dword ptr [rbp - 0x48]
    rax = t360;

    // 0x1426c75f4: or edi, eax
    rdi = t361;

    // 0x1426c75f6: or r15d, edi
    r15 = t362;

    // 0x1426c75f9: mov r14, qword ptr [rbp - 8]
    r14 = v16228;

    // 0x1426c760d: mov rcx, r13
    rcx = v17096;

    // 0x1426c7610: or rcx, rdx
    rcx = v17433;

    // 0x1426c7617: or r15d, ecx
    r15 = t362;

    // 0x1426c761d: and ecx, r15d
    rcx = t363;

    // 0x1426c7620: mov rbx, qword ptr [rbp - 0x28]
    rbx = v16436;

    // 0x1426c762e: and ecx, 1
    rcx = t364;

    // 0x1426c7631: or ecx, r8d
    rcx = t364;

    // 0x1426c7645: imul rax, rcx
    rax = t365;

    // 0x1426c7653: add rcx, rax
    rcx = t366;

    // 0x1426c7656: mov rax, qword ptr [rbp - 0xe8]
    rax = v16096;

    // 0x1426c765d: imul rcx, qword ptr [rax + 0x150]
    rcx = t367;

    // 0x1426c766c: mov rcx, qword ptr [rax]
    rcx = v15334;

    // 0x1426c7676: mov rcx, qword ptr [rax + 8]
    rcx = v14760;

    // 0x1426c767e: mov rcx, qword ptr [rax + 0x30]
    rcx = v14919;

    // 0x1426c7686: mov rcx, qword ptr [rax + 0x48]
    rcx = v15005;

    // 0x1426c7691: mov rcx, qword ptr [rax + 0x50]
    rcx = v9217;

    // 0x1426c769c: mov r8, qword ptr [rax + 0xc0]
    r8 = v9555;

    // 0x1426c76a3: mov rcx, qword ptr [rax + 0xf0]
    rcx = v15470;

    // 0x1426c76ae: mov rcx, qword ptr [rax + 0xf8]
    rcx = v9074;

    // 0x1426c76bc: mov rcx, qword ptr [rax + 0x100]
    rcx = v15893;

    // 0x1426c76c7: mov rax, qword ptr [rax + 0x170]
    rax = v16042;

    // 0x1426c7724: mov r15, qword ptr [rbp - 0x10]
    r15 = v16288;

    // 0x1426c772c: add r13, rcx
    r13 = v17706;

    // 0x1426c773f: mov r9, r8
    r9 = v17627;

    // 0x1426c7759: mov r8, qword ptr [rbp - 0xb0]
    r8 = v16305;

    // 0x1426c7763: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v16215;

    // 0x1426c7781: sub rax, rdx
    rax = v17843;

    // 0x1426c7791: add rdx, rsi
    rdx = v17763;

    // 0x1426c7794: mov rax, qword ptr [rbp - 0x18]
    rax = v16381;

    // 0x1426c779c: add rdx, rdi
    rdx = v17869;

    // 0x1426c77b0: mov rdi, r8
    rdi = v17803;

    // 0x1426c77b3: sub rdi, rsi
    rdi = v17905;

    // 0x1426c77c3: add r13, rsi
    r13 = v17813;

    // 0x1426c77ca: add r13, rcx
    r13 = v17925;

    // 0x1426c780b: sub rsi, rdi
    rsi = v17994;

    // 0x1426c7822: add rcx, rdi
    rcx = v18024;

    // 0x1426c7832: add rax, r8
    rax = v18042;

    // 0x1426c7843: mov rax, r11
    rax = v17683;

    // 0x1426c7846: mov r8, r11
    r8 = v17683;

    // 0x1426c7849: xor r8, rdi
    r8 = v18069;

    // 0x1426c7850: mov rcx, r8
    rcx = v18082;

    // 0x1426c7857: mov r11, r8
    r11 = v18082;

    // 0x1426c785e: shr r11, cl
    r11 = v18097;

    // 0x1426c7864: mov rbx, r11
    rbx = v18111;

    // 0x1426c7871: mov r11, rax
    r11 = v18071;

    // 0x1426c7874: xor r11, r8
    r11 = v18120;

    // 0x1426c787b: mov rcx, r11
    rcx = v18131;

    // 0x1426c7882: mov r9, r11
    r9 = v18131;

    // 0x1426c78a1: mov r8, rax
    r8 = v18071;

    // 0x1426c78a4: xor r8, rdi
    r8 = v18175;

    // 0x1426c78ab: mov rcx, r8
    rcx = v18186;

    // 0x1426c78b2: mov r11, r8
    r11 = v18186;

    // 0x1426c78dd: mov r8, rax
    r8 = v18071;

    // 0x1426c78e7: xor r8, rdi
    r8 = v18242;

    // 0x1426c78ee: mov rcx, r8
    rcx = v18264;

    // 0x1426c78f5: mov r11, r8
    r11 = v18264;

    // 0x1426c7941: xor rax, r8
    rax = v18364;

    // 0x1426c7948: mov rcx, rax
    rcx = v18373;

    // 0x1426c794f: mov rbx, rax
    rbx = v18373;

    // 0x1426c797b: mov rcx, qword ptr [rbp - 0x68]
    rcx = v16672;

    // 0x1426c797f: or rcx, qword ptr [rbp - 0x38]
    rcx = t368;

    // 0x1426c7987: mov r15, rax
    r15 = v18434;

    // 0x1426c7991: mov r11, qword ptr [rbp - 8]
    r11 = v16228;

    // 0x1426c7998: mov r8, qword ptr [rbp - 0x10]
    r8 = v16288;

    // 0x1426c79ad: sub r9, rdi
    r9 = v18491;

    // 0x1426c79b4: or rcx, qword ptr [rbp - 0xb8]
    rcx = t369;

    // 0x1426c79d2: sete al
    rax = t370;

    // 0x1426c79d8: mov rdx, rax
    rdx = v18531;

    // 0x1426c79e9: mov rsi, qword ptr [rbp - 0x88]
    rsi = v17111;

    // 0x1426c79f0: mov r8, rsi
    r8 = v18553;

    // 0x1426c79f3: xor r8, rax
    r8 = t371;

    // 0x1426c79f6: imul r8, rax
    r8 = t372;

    // 0x1426c79fa: mov rcx, r8
    rcx = v18564;

    // 0x1426c79fd: shr rcx, 0x3c
    rcx = t373;

    // 0x1426c7a01: mov rbx, r8
    rbx = v18564;

    // 0x1426c7a04: shr rbx, 0x20
    rbx = t374;

    // 0x1426c7a08: shr rbx, cl
    rbx = t375;

    // 0x1426c7a0b: xor rbx, r8
    rbx = t376;

    // 0x1426c7a0e: imul rbx, rax
    rbx = t377;

    // 0x1426c7a12: xor rbx, qword ptr [rbp - 0x70]
    rbx = t378;

    // 0x1426c7a1d: add r9, rdi
    r9 = v18450;

    // 0x1426c7a20: mov rcx, rbx
    rcx = v18604;

    // 0x1426c7a23: sub rcx, r9
    rcx = v18630;

    // 0x1426c7a30: add rax, rcx
    rax = t379;

    // 0x1426c7a3d: mov r14, qword ptr [rbp - 0x98]
    r14 = v16834;

    // 0x1426c7a44: mov r8, r14
    r8 = v18652;

    // 0x1426c7a47: xor r8, rdi
    r8 = t380;

    // 0x1426c7a4a: imul r8, rdi
    r8 = t381;

    // 0x1426c7a4e: mov rcx, r8
    rcx = v18663;

    // 0x1426c7a51: shr rcx, 0x3c
    rcx = t382;

    // 0x1426c7a55: mov rbx, r8
    rbx = v18663;

    // 0x1426c7a58: shr rbx, 0x20
    rbx = t383;

    // 0x1426c7a5c: shr rbx, cl
    rbx = t384;

    // 0x1426c7a63: add rax, r9
    rax = v18622;

    // 0x1426c7a66: xor rbx, r8
    rbx = t385;

    // 0x1426c7a69: imul rbx, rdi
    rbx = t386;

    // 0x1426c7a6d: xor rbx, r10
    rbx = t387;

    // 0x1426c7a81: sub rdi, rax
    rdi = v18733;

    // 0x1426c7a89: mov rcx, rbx
    rcx = v18715;

    // 0x1426c7a8c: sub rcx, rax
    rcx = v18747;

    // 0x1426c7a8f: sub rcx, rdi
    rcx = v18749;

    // 0x1426c7a9c: add r8, rcx
    r8 = t388;

    // 0x1426c7aa9: xor rsi, r10
    rsi = t389;

    // 0x1426c7aac: imul rsi, r10
    rsi = t390;

    // 0x1426c7ab0: mov rcx, rsi
    rcx = v18784;

    // 0x1426c7ab3: shr rcx, 0x3c
    rcx = t391;

    // 0x1426c7ab7: mov r9, rsi
    r9 = v18784;

    // 0x1426c7aba: shr r9, 0x20
    r9 = t392;

    // 0x1426c7abe: shr r9, cl
    r9 = t393;

    // 0x1426c7ac1: xor r9, rsi
    r9 = t394;

    // 0x1426c7ac4: imul r9, r10
    r9 = t395;

    // 0x1426c7ac8: xor r9, r12
    r9 = t396;

    // 0x1426c7ad7: add rcx, rax
    rcx = v18696;

    // 0x1426c7ada: sub r9, rax
    r9 = v18824;

    // 0x1426c7add: sub r9, rdi
    r9 = v18845;

    // 0x1426c7ae0: sub r9, r8
    r9 = v18853;

    // 0x1426c7ae3: mov rax, qword ptr [rbp - 0x28]
    rax = v16436;

    // 0x1426c7afb: sub rax, rcx
    rax = v18891;

    // 0x1426c7b02: sub r9, rax
    r9 = v18861;

    // 0x1426c7b0f: add rdi, r9
    rdi = t397;

    // 0x1426c7b12: add rcx, qword ptr [rbp - 0xf8]
    rcx = v17562;

    // 0x1426c7b19: add rcx, rax
    rcx = v18923;

    // 0x1426c7b31: add rax, rdi
    rax = v18941;

    // 0x1426c7b38: mov rcx, qword ptr [rbp - 0x20]
    rcx = v17575;

    // 0x1426c7b3c: sub rcx, qword ptr [rbp - 0x18]
    rcx = v18972;

    // 0x1426c7b44: mov rax, r15
    rax = v18454;

    // 0x1426c7b50: mov r9, r14
    r9 = v18652;

    // 0x1426c7b53: mov ebx, r9d
    rbx = t398;

    // 0x1426c7b56: and ebx, edi
    rbx = t399;

    // 0x1426c7b58: mov r12, qword ptr [rbp - 0xd8]
    r12 = v17601;

    // 0x1426c7b5f: add r14d, r12d
    r14 = t400;

    // 0x1426c7b62: and r14d, edi
    r14 = t401;

    // 0x1426c7b65: lea ecx, [r9 + r12]
    rcx = t402;

    // 0x1426c7b69: add ecx, 4
    rcx = t403;

    // 0x1426c7b6c: and ecx, edi
    rcx = t404;

    // 0x1426c7b6e: mov r11, r9
    r11 = v19001;

    // 0x1426c7b71: mov r15, r9
    r15 = v19001;

    // 0x1426c7b74: shr r11, 0x19
    r11 = t405;

    // 0x1426c7b78: mov r10d, r11d
    r10 = t406;

    // 0x1426c7b7b: and r10d, edi
    r10 = t407;

    // 0x1426c7b7e: mov r9, r12
    r9 = v19014;

    // 0x1426c7b81: shr r9, 0x19
    r9 = t408;

    // 0x1426c7b8b: seta r8b
    r8 = t409;

    // 0x1426c7b99: mov rdx, qword ptr [rbp - 0x80]
    rdx = v18050;

    // 0x1426c7ba1: add r9d, r8d
    r9 = t410;

    // 0x1426c7ba4: lea edx, [r9 + r11]
    rdx = t411;

    // 0x1426c7ba8: and edx, edi
    rdx = t412;

    // 0x1426c7bad: adc r11d, r9d
    r11 = t413;

    // 0x1426c7bb0: and edi, r11d
    rdi = t414;

    // 0x1426c7bb3: shl r11, 0x19
    r11 = t415;

    // 0x1426c7bb7: or rcx, r11
    rcx = t416;

    // 0x1426c7bba: shr r12, 0x32
    r12 = t417;

    // 0x1426c7bbe: shr r15, 0x32
    r15 = t418;

    // 0x1426c7bc4: adc r15w, r12w
    r15 = t419;

    // 0x1426c7bcd: seta sil
    rsi = t420;

    // 0x1426c7bda: sete dl
    rdx = t421;

    // 0x1426c7bdd: and edx, r8d
    rdx = t422;

    // 0x1426c7be0: or edx, esi
    rdx = t423;

    // 0x1426c7be2: add edx, r15d
    rdx = t424;

    // 0x1426c7bef: and rsi, rcx
    rsi = t425;

    // 0x1426c7bf2: shl rdx, 0x32
    rdx = t426;

    // 0x1426c7bf6: mov r13, qword ptr [rbp - 0x18]
    r13 = v18514;

    // 0x1426c7bfe: sub rsi, rcx
    rsi = v19265;

    // 0x1426c7c01: add rsi, rdx
    rsi = t427;

    // 0x1426c7c04: mov r9, qword ptr [rbp - 0x78]
    r9 = v18473;

    // 0x1426c7c0c: add rax, rsi
    rax = v19301;

    // 0x1426c7c0f: mov r8, qword ptr [rbp - 0x20]
    r8 = v18974;

    // 0x1426c7c13: sub r8, rax
    r8 = v19313;

    // 0x1426c7c16: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v17614;

    // 0x1426c7c1d: sub rdx, rcx
    rdx = v19323;

    // 0x1426c7c20: add rcx, rsi
    rcx = v19301;

    // 0x1426c7c23: sub rdx, rsi
    rdx = v19325;

    // 0x1426c7c26: mov rax, r8
    rax = v19315;

    // 0x1426c7c29: mov r10, qword ptr [rbp - 0x38]
    r10 = v18531;

    // 0x1426c7c31: add rcx, rax
    rcx = v19353;

    // 0x1426c7c34: sub rdx, rax
    rdx = v19341;

    // 0x1426c7c37: sub r8, rax
    r8 = v19315;

    // 0x1426c7c3a: mov rbx, qword ptr [rbp - 0x40]
    rbx = v17433;

    // 0x1426c7c42: add rcx, rdx
    rcx = v19383;

    // 0x1426c7c4c: sub r8, rdx
    r8 = v19373;

    // 0x1426c7c5d: imul rax, qword ptr [rbp - 0xf0]
    rax = t428;

    // 0x1426c7c6f: add rcx, rax
    rcx = t429;

    // 0x1426c7c72: mov r11, qword ptr [rbp - 0xa8]
    r11 = v17642;

    // 0x1426c7c79: imul rcx, r11
    rcx = t430;

    // 0x1426c7c84: mov rax, qword ptr [rbp - 0x60]
    rax = v17588;

    // 0x1426c7c88: sub r11, rax
    r11 = t431;

    // 0x1426c7c8b: mov rsi, r9
    rsi = v19299;

    // 0x1426c7c9c: imul rdx, rax
    rdx = t432;

    // 0x1426c7ca0: sub rdx, r11
    rdx = v19476;

    // 0x1426c7cab: lea rcx, [r11 + rax]
    rcx = v19458;

    // 0x1426c7cb6: mov rcx, rax
    rcx = v19458;

    // 0x1426c7cb9: add r11, rdx
    r11 = v19499;

    // 0x1426c7cbc: mov r8, rdx
    r8 = v19499;

    // 0x1426c7cc2: mov rax, r11
    rax = v19528;

    // 0x1426c7cc5: sub rax, rcx
    rax = t433;

    // 0x1426c7ce3: add rdx, rax
    rdx = t434;

    // 0x1426c7cea: add r8, rdx
    r8 = v19573;

    // 0x1426c7cf1: sub r11, rdx
    r11 = v19528;

    // 0x1426c7cf4: mov r10, r13
    r10 = v19279;

    // 0x1426c7cf7: mov r9, qword ptr [rbp - 0x48]
    r9 = v17655;

    // 0x1426c7cfb: sub r10, r9
    r10 = v19604;

    // 0x1426c7d02: mov rdx, rsi
    rdx = v19468;

    // 0x1426c7d0f: mov r12, qword ptr [rbp - 0x58]
    r12 = v17668;

    // 0x1426c7d13: imul rax, r12
    rax = t435;

    // 0x1426c7d1b: mov r14, qword ptr [rbp - 0xc8]
    r14 = v18071;

    // 0x1426c7d22: sub r12, r14
    r12 = v19624;

    // 0x1426c7d2f: mov rsi, qword ptr [rbp - 0x90]
    rsi = v18434;

    // 0x1426c7d53: mov rbx, r12
    rbx = v19643;

    // 0x1426c7d56: add r14, rsi
    r14 = v19676;

    // 0x1426c7d59: sub r13, r14
    r13 = v19279;

    // 0x1426c7d6a: add rdi, rax
    rdi = v19702;

    // 0x1426c7d6d: mov rcx, rdx
    rcx = v19620;

    // 0x1426c7d78: mov rdi, qword ptr [rbp - 0x30]
    rdi = v17629;

    // 0x1426c7dae: add r8, rcx
    r8 = v19776;

    // 0x1426c7dbf: add rdi, rcx
    rdi = v19790;

    // 0x1426c7dd0: sub rdx, r10
    rdx = v19804;

    // 0x1426c7dd3: mov r9, rdx
    r9 = v19808;

    // 0x1426c7dd6: mov r15, qword ptr [rbp - 0x38]
    r15 = v18531;

    // 0x1426c7dde: add r10, r9
    r10 = v19820;

    // 0x1426c7de5: sub rdx, r9
    rdx = v19808;

    // 0x1426c7df6: mov r9, r14
    r9 = v19682;

    // 0x1426c7e00: mov r14, qword ptr [rbp - 0x10]
    r14 = v19626;

    // 0x1426c7e04: sub r14, r9
    r14 = v19873;

    // 0x1426c7e07: sub r14, r13
    r14 = v19875;

    // 0x1426c7e12: sub r10, r9
    r10 = v19853;

    // 0x1426c7e19: sub r10, r13
    r10 = v19906;

    // 0x1426c7e1c: sub r10, r14
    r10 = v19925;

    // 0x1426c7e2c: add rsi, r13
    rsi = v19698;

    // 0x1426c7e2f: mov rcx, rbx
    rcx = v19680;

    // 0x1426c7e32: sub rcx, rsi
    rcx = v19959;

    // 0x1426c7e35: mov rsi, qword ptr [rbp - 0x40]
    rsi = v17433;

    // 0x1426c7e3d: sub rcx, r14
    rcx = v19961;

    // 0x1426c7e40: sub rcx, r12
    rcx = v19975;

    // 0x1426c7e4a: add r12, r14
    r12 = v19902;

    // 0x1426c7e4d: sub rax, qword ptr [rbp - 0x58]
    rax = v19672;

    // 0x1426c7e5b: lea rcx, [rax + r9]
    rcx = v20018;

    // 0x1426c7e5f: mov rbx, r15
    rbx = v19818;

    // 0x1426c7e6d: sub rax, rcx
    rax = v20010;

    // 0x1426c7e7a: add rcx, rax
    rcx = v20047;

    // 0x1426c7e85: sub rax, rcx
    rax = v20039;

    // 0x1426c7e92: add rcx, rax
    rcx = v20080;

    // 0x1426c7e95: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v17089;

    // 0x1426c7ea7: sub rax, rcx
    rax = v20072;

    // 0x1426c7eaa: add r9, rax
    r9 = v20018;

    // 0x1426c7ead: mov rcx, qword ptr [rbp - 0x68]
    rcx = v18878;

    // 0x1426c7eb9: sub rax, r9
    rax = v20107;

    // 0x1426c7ec6: add r9, rax
    r9 = v20148;

    // 0x1426c7ecd: mov r10, r11
    r10 = v19596;

    // 0x1426c7ed4: mov r9, rsi
    r9 = v20090;

    // 0x1426c7ed7: mov rax, qword ptr [rbp - 0x28]
    rax = v19480;

    // 0x1426c7edb: sub rax, qword ptr [rbp - 0x60]
    rax = v20177;

    // 0x1426c7edf: sub rax, r10
    rax = v20179;

    // 0x1426c7eea: sub r11, r10
    r11 = v19596;

    // 0x1426c7eed: sub r11, rax
    r11 = v20210;

    // 0x1426c7ef0: mov r13, qword ptr [rbp - 0xe0]
    r13 = v17485;

    // 0x1426c7efb: mov r15, r8
    r15 = v19780;

    // 0x1426c7f02: sub rdi, r15
    rdi = v19794;

    // 0x1426c7f05: mov rax, qword ptr [rbp - 0x50]
    rax = v17448;

    // 0x1426c7f09: mov rbx, rax
    rbx = v20246;

    // 0x1426c7f10: sub r8, r15
    r8 = v19780;

    // 0x1426c7f13: sub r8, rbx
    r8 = v20254;

    // 0x1426c7f1a: sub rdi, rbx
    rdi = v20238;

    // 0x1426c7f1d: sub rdi, r8
    rdi = v20274;

    // 0x1426c7f24: mov rsi, qword ptr [rbp - 0x30]
    rsi = v19824;

    // 0x1426c7f37: sub rdx, rax
    rdx = v19843;

    // 0x1426c7f3e: sub rsi, rax
    rsi = v20313;

    // 0x1426c7f41: sub rsi, rdx
    rsi = v20348;

    // 0x1426c7f4c: mov r14, qword ptr [rbp - 0x100]
    r14 = v19983;

    // 0x1426c7f53: mov rsi, r14
    rsi = v20379;

    // 0x1426c7f56: mov rax, r9
    rax = v20175;

    // 0x1426c7f5d: mov r9, qword ptr [rbp - 0x10]
    r9 = v19883;

    // 0x1426c7f61: sub r9, r12
    r9 = v20389;

    // 0x1426c7f64: sub r9, rsi
    r9 = v20391;

    // 0x1426c7f6f: sub r14, rsi
    r14 = v20379;

    // 0x1426c7f72: sub r14, r9
    r14 = v20422;

    // 0x1426c7f79: mov r9, qword ptr [rbp - 8]
    r9 = v20150;

    // 0x1426c7f85: or r13, rcx
    r13 = v20123;

    // 0x1426c7f88: or r13, rax
    r13 = v20383;

    // 0x1426c7f8b: mov r9, qword ptr [rbp - 0x20]
    r9 = v19406;

    // 0x1426c7f93: add r9, qword ptr [rbp - 0xa0]
    r9 = v19387;

    // 0x1426c7f9a: mov r13, qword ptr [rbp - 0xe8]
    r13 = v16096;

    // 0x1426c7fa1: mov rcx, qword ptr [rbp - 0x70]
    rcx = v18953;

    // 0x1426c7fad: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v19503;

    // 0x1426c7fb4: add rcx, qword ptr [rbp - 0x60]
    rcx = v20513;

    // 0x1426c7fb8: add rcx, r10
    rcx = v20515;

    // 0x1426c7fbb: add rcx, qword ptr [rbp - 0x28]
    rcx = v20523;

    // 0x1426c7fbf: add r11, rcx
    r11 = v20531;

    // 0x1426c7fd0: imul r10, qword ptr [rbp - 0xf0]
    r10 = t436;

    // 0x1426c7fe2: add r11, r10
    r11 = t437;

    // 0x1426c7fe5: imul r11, qword ptr [rbp - 0xd8]
    r11 = t438;

    // 0x1426c7ffb: mov rax, qword ptr [rbp - 0x108]
    rax = v19731;

    // 0x1426c8006: add rax, qword ptr [rbp - 0x80]
    rax = v19759;

    // 0x1426c800a: add rax, r15
    rax = v20597;

    // 0x1426c800d: add rax, rbx
    rax = v20605;

    // 0x1426c8010: add rax, r8
    rax = v20613;

    // 0x1426c8013: add rdi, rax
    rdi = v20621;

    // 0x1426c801d: mov rax, qword ptr [rbp - 0x98]
    rax = v19443;

    // 0x1426c802b: mov rax, qword ptr [rbp - 0x48]
    rax = v20294;

    // 0x1426c802f: add rax, qword ptr [rbp - 0x50]
    rax = v20321;

    // 0x1426c8033: add rax, rdx
    rax = v20344;

    // 0x1426c8036: mov rcx, qword ptr [rbp - 0x30]
    rcx = v20364;

    // 0x1426c803a: add rcx, rax
    rcx = v20671;

    // 0x1426c8044: mov rax, qword ptr [rbp - 0x120]
    rax = v17547;

    // 0x1426c8052: mov rax, qword ptr [rbp - 0x18]
    rax = v19698;

    // 0x1426c8056: add rax, qword ptr [rbp - 0xc8]
    rax = v19682;

    // 0x1426c805d: add rax, r12
    rax = v20002;

    // 0x1426c8060: add rax, rsi
    rax = v20385;

    // 0x1426c8063: add rax, qword ptr [rbp - 0x10]
    rax = v20407;

    // 0x1426c8067: add rax, r14
    rax = v20438;

    // 0x1426c8071: mov r12, r13
    r12 = v20487;

    // 0x1426c8074: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v18320;

    // 0x1426c807b: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v18604;

    // 0x1426c8082: sub rdx, rcx
    rdx = t439;

    // 0x1426c808f: add rax, rdx
    rax = t440;

    // 0x1426c8097: add rax, rcx
    rax = v20768;

    // 0x1426c809a: mov rcx, rax
    rcx = v20794;

    // 0x1426c80a0: mov rdx, rcx
    rdx = v20804;

    // 0x1426c80a3: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v17562;

    // 0x1426c80c2: sub rcx, rsi
    rcx = v20804;

    // 0x1426c80da: add rax, rsi
    rax = v20860;

    // 0x1426c80ea: add rcx, rdx
    rcx = v20878;

    // 0x1426c8101: add rax, qword ptr [rbp - 0xb0]
    rax = t441;

    // 0x1426c810f: mov rax, qword ptr [rbp - 0x110]
    rax = v19655;

    // 0x1426c8116: add rax, qword ptr [rbp - 0x118]
    rax = v17627;

    // 0x1426c811d: add rax, qword ptr [rbp - 0x58]
    rax = v20936;

    // 0x1426c8121: add rax, qword ptr [rbp - 0x90]
    rax = v20944;

    // 0x1426c8128: add rax, qword ptr [rbp - 0x40]
    rax = v20952;

    // 0x1426c812c: add rax, qword ptr [rbp - 0x88]
    rax = v20960;

    // 0x1426c8133: add rax, qword ptr [rbp - 0x78]
    rax = v20968;

    // 0x1426c8137: add rax, qword ptr [rbp - 8]
    rax = v20976;

    // 0x1426c813b: mov rcx, rax
    rcx = v20984;

    // 0x1426c8156: pop rbp
    rbp = v16186;

    // 0x1403d30b6: mov rsp, r12
    rsp = v20766;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v20479;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v20539;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v20574;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9217;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9214;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v15162;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v20629;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v20648;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v20681;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v9078;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v15936;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9084;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v20700;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v15977;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v20747;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400042ed: pop rdi
    rdi = v21090;

    // 0x1400042ee: pop rsi
    rsi = v21058;

    // 0x14038d0ae: pop rax
    rax = v21156;

    // 0x14038d0c9: pop rax
    rax = v21395;

    // 0x14038d18b: pop rbx
    rbx = v21088;

    // 0x14038d18c: pop rax
    rax = v21442;

    // 0x14220aae5: mov rax, qword ptr [r12]
    rax = v21791;

    // 0x14131e75a: mov rbp, rsp
    rbp = v21884;

    // 0x14131e75d: sub rsp, 0x200
    rsp = 0x7fff001fec30;

    // 0x14131e764: mov rdi, r12
    rdi = v21787;

    // 0x14131e767: mov r13, qword ptr [r12 + 0xa8]
    r13 = v21429;

    // 0x14131e76f: mov r12, qword ptr [r12 + 0x198]
    r12 = v21845;

    // 0x14131e7cd: mov r15, rsi
    r15 = v21952;

    // 0x14131e7db: mov rsi, rax
    rsi = v21996;

    // 0x14131e7de: mov r10, rax
    r10 = v21996;

    // 0x14131e7e4: mov rcx, rsi
    rcx = v22002;

    // 0x14131e7e7: mov r9, rsi
    r9 = v22002;

    // 0x14131e7fe: imul rsi, r8
    rsi = v22035;

    // 0x14131e802: mov r11, r8
    r11 = v21994;

    // 0x14131e843: mov rsi, qword ptr [rdi]
    rsi = v21824;

    // 0x14131e851: mov rax, qword ptr [rdi + 8]
    rax = v21038;

    // 0x14131e85c: mov rsi, qword ptr [rdi + 0x30]
    rsi = v21044;

    // 0x14131e867: mov rax, qword ptr [rdi + 0x48]
    rax = v21048;

    // 0x14131e872: mov r8, qword ptr [rdi + 0x50]
    r8 = v21050;

    // 0x14131e876: mov rsi, qword ptr [rdi + 0x88]
    rsi = v21169;

    // 0x14131e884: mov rax, qword ptr [rdi + 0xc0]
    rax = v21504;

    // 0x14131e8ae: mov rsi, qword ptr [rdi + 0xe8]
    rsi = v21068;

    // 0x14131e8bc: mov rax, qword ptr [rdi + 0xf0]
    rax = v21520;

    // 0x14131e8ca: mov rsi, qword ptr [rdi + 0xf8]
    rsi = v21072;

    // 0x14131e8d8: mov rax, qword ptr [rdi + 0x100]
    rax = v21074;

    // 0x14131e8e6: mov rsi, qword ptr [rdi + 0x120]
    rsi = v21080;

    // 0x14131e8f4: mov rsi, qword ptr [rdi + 0x150]
    rsi = v21517;

    // 0x14131e902: mov rsi, qword ptr [rdi + 0x158]
    rsi = v21166;

    // 0x14131e92c: mov rsi, qword ptr [rdi + 0x170]
    rsi = v21094;

    // 0x14131e956: mov rsi, r9
    rsi = v22012;

    // 0x14131e969: imul rdi, r11
    rdi = v22400;

    // 0x14131e9aa: mov rax, r8
    rax = v22174;

    // 0x14131e9b4: imul r9, r8
    r9 = t442;

    // 0x14131e9b8: lea r11, [r9 + r13]
    r11 = t443;

    // 0x14131e9c3: add rsi, r11
    rsi = t444;

    // 0x14131e9c6: sub rsi, rdx
    rsi = t445;

    // 0x14131e9d3: add r8, rsi
    r8 = t446;

    // 0x14131e9d6: imul r8, rbx
    r8 = v22519;

    // 0x14131e9da: add r9, r10
    r9 = t447;

    // 0x14131e9dd: mov rsi, r9
    rsi = v22531;

    // 0x14131e9e0: sub rsi, rdx
    rsi = t448;

    // 0x14131e9e3: sub rsi, r8
    rsi = t449;

    // 0x14131e9f0: add r10, rsi
    r10 = t450;

    // 0x14131ea01: imul rdi, rax
    rdi = t451;

    // 0x14131ea05: add rdx, rdi
    rdx = t452;

    // 0x14131ea0f: add rdx, r8
    rdx = t453;

    // 0x14131ea12: mov rax, r15
    rax = v21992;

    // 0x14131ea15: imul r10, r15
    r10 = v22559;

    // 0x14131ea19: add rdx, r10
    rdx = t454;

    // 0x14131ea2c: mov r15, rsi
    r15 = v22618;

    // 0x14131ea75: imul rcx, rbx
    rcx = v22681;

    // 0x14131ea79: mov rsi, r8
    rsi = v22660;

    // 0x14131ea7c: imul rsi, rbx
    rsi = v22704;

    // 0x14131ea9a: mov r15, r10
    r15 = v22712;

    // 0x14131eae5: add rdx, r11
    rdx = t455;

    // 0x14131eae8: imul rdx, rbx
    rdx = v22816;

    // 0x14131eaec: sub r9, rdx
    r9 = t456;

    // 0x14131eaef: add rdx, rdi
    rdx = t457;

    // 0x14131eaf2: imul r9, rax
    r9 = v22828;

    // 0x14131eaf6: mov r10, rax
    r10 = v22602;

    // 0x14131eb0c: mov r9, qword ptr [rbp - 0x18]
    r9 = v22002;

    // 0x14131eb10: mov rdx, r9
    rdx = v22878;

    // 0x14131eb23: mov rax, qword ptr [rbp - 0x10]
    rax = v21994;

    // 0x14131eb27: imul rsi, rax
    rsi = v22892;

    // 0x14131eb62: mov r11, qword ptr [rbp - 0xf0]
    r11 = v22189;

    // 0x14131eb6c: mov rsi, rcx
    rsi = v22959;

    // 0x14131eb7f: imul rdi, rax
    rdi = v22979;

    // 0x14131ebaa: mov rsi, r11
    rsi = v22957;

    // 0x14131ebd0: imul rdi, rbx
    rdi = v23068;

    // 0x14131ebd4: mov rsi, r9
    rsi = v22878;

    // 0x14131ebf0: imul r8, r10
    r8 = v23100;

    // 0x14131ec18: mov rsi, r9
    rsi = v22878;

    // 0x14131ec2b: imul rdi, rbx
    rdi = v23172;

    // 0x14131ec3a: movq xmm1, r14
    zmm1 = 0x0;

    // 0x14131ec3f: punpcklqdq xmm0, xmm1
    zmm0 = 0x8ec37a5f8b8ce6bc;

    // 0x14131ec6f: imul rsi, qword ptr [rbp - 0x10]
    rsi = v23246;

    // 0x14131ecb9: imul rdx, rbx
    rdx = v23317;

    // 0x14131ecbd: mov rcx, r9
    rcx = v22878;

    // 0x14131ecd9: imul rsi, r10
    rsi = v23349;

    // 0x14131ece0: mov rcx, qword ptr [rbp - 0x130]
    rcx = v22174;

    // 0x14131ece7: mov rdx, qword ptr [rbp - 0x108]
    rdx = v22161;

    // 0x14131ecee: sub rcx, rdx
    rcx = t458;

    // 0x14131ecf1: imul rcx, rbx
    rcx = v23389;

    // 0x14131ecf5: add rcx, rdx
    rcx = t459;

    // 0x14131ed30: imul rcx, rbx
    rcx = v23450;

    // 0x14131ed34: mov rax, r9
    rax = v22878;

    // 0x14131ed37: mov rdi, r9
    rdi = v22878;

    // 0x14131ed53: imul rdx, r10
    rdx = v23484;

    // 0x14131ed57: mov r14, r10
    r14 = v22848;

    // 0x14131ed87: imul rdx, rbx
    rdx = v23550;

    // 0x14131ed8b: mov rcx, r9
    rcx = v22878;

    // 0x14131eda7: imul rsi, r14
    rsi = v23582;

    // 0x14131edab: mov r8, r14
    r8 = v23512;

    // 0x14131edb2: add r10, rsi
    r10 = 0x17e8508d9a449576;

    // 0x14131edc5: mov r14, r13
    r14 = v21908;

    // 0x14131edfa: mov r9, r12
    r9 = v21910;

    // 0x14131ee1d: imul rsi, rbx
    rsi = v23722;

    // 0x14131ee21: mov rdx, rdi
    rdx = v23464;

    // 0x14131ee24: mov rcx, rdi
    rcx = v23464;

    // 0x14131ee40: imul rdi, r8
    rdi = v23756;

    // 0x14131ee82: imul r8, rbx
    r8 = v23831;

    // 0x14131ee9d: mov rcx, rdx
    rcx = v23734;

    // 0x14131eea0: mov r8, rdx
    r8 = v23734;

    // 0x14131eeb3: imul rsi, rbx
    rsi = v23895;

    // 0x14131eeeb: mov rax, qword ptr [rbp - 0x140]
    rax = v22280;

    // 0x14131eef2: mov rcx, qword ptr [rbp - 0x138]
    rcx = v22484;

    // 0x14131eef9: lea rsi, [rax + rcx]
    rsi = t460;

    // 0x14131eefd: mov rcx, rbx
    rcx = v21971;

    // 0x14131ef07: imul rsi, rbx
    rsi = v23974;

    // 0x14131ef0b: add rsi, qword ptr [rbp - 0x120]
    rsi = t461;

    // 0x14131ef12: mov rax, qword ptr [rbp - 0x148]
    rax = v22306;

    // 0x14131ef19: mov rdi, qword ptr [rbp - 0x110]
    rdi = v23652;

    // 0x14131ef20: lea rbx, [rdi + rax]
    rbx = t462;

    // 0x14131ef24: imul rbx, rcx
    rbx = v24005;

    // 0x14131ef28: add rbx, r11
    rbx = t463;

    // 0x14131ef3b: imul r13, rcx
    r13 = v23962;

    // 0x14131ef4d: imul r11, r14
    r11 = 0x88903aa2c3a31000;

    // 0x14131ef5b: mov rdi, r11
    rdi = v24051;

    // 0x14131ef5e: and rdi, rax
    rdi = 0xa2c3a31000;

    // 0x14131ef6b: mov rax, r11
    rax = v24051;

    // 0x14131ef97: mov r15, rsi
    r15 = v24126;

    // 0x14131efb1: mov r12, qword ptr [rbp - 0x40]
    r12 = v23512;

    // 0x14131efb5: imul r15, r12
    r15 = v24178;

    // 0x14131efdd: imul rsi, rcx
    rsi = v24243;

    // 0x14131efe1: mov r14, rcx
    r14 = v24209;

    // 0x14131efeb: add rdx, rsi
    rdx = 0x95e975942c2264e1;

    // 0x14131f01c: imul rcx, qword ptr [rbp - 0xe8]
    rcx = v24323;

    // 0x14131f031: mov r13, r9
    r13 = v23694;

    // 0x14131f034: mov r8, qword ptr [rbp - 0xf0]
    r8 = v22189;

    // 0x14131f054: add rsi, rcx
    rsi = 0x7afe9d77e70a3ea5;

    // 0x14131f064: imul r15, r12
    r15 = v24374;

    // 0x14131f068: add rax, r15
    rax = 0xf24a6b68c2ec59da;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t464;
    *(uint8_t*)0x7fff001fee4e = t465;
    *(uint8_t*)0x7fff001fee4d = t466;
    *(uint8_t*)0x7fff001fee4c = t467;
    *(uint8_t*)0x7fff001fee4b = t468;
    *(uint8_t*)0x7fff001fee4a = t469;
    *(uint8_t*)0x7fff001fee49 = t470;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t471;
    *(uint8_t*)0x7fff001fee76 = t472;
    *(uint8_t*)0x7fff001fee75 = t473;
    *(uint8_t*)0x7fff001fee74 = t474;
    *(uint8_t*)0x7fff001fee73 = t475;
    *(uint8_t*)0x7fff001fee72 = t476;
    *(uint8_t*)0x7fff001fee71 = t477;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t478;
    *(uint8_t*)0x7fff001fee96 = t479;
    *(uint8_t*)0x7fff001fee95 = t480;
    *(uint8_t*)0x7fff001fee94 = t481;
    *(uint8_t*)0x7fff001fee93 = t482;
    *(uint8_t*)0x7fff001fee92 = t483;
    *(uint8_t*)0x7fff001fee91 = t484;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t485;
    *(uint8_t*)0x7fff001feece = t486;
    *(uint8_t*)0x7fff001feecd = t487;
    *(uint8_t*)0x7fff001feecc = t488;
    *(uint8_t*)0x7fff001feecb = t489;
    *(uint8_t*)0x7fff001feeca = t490;
    *(uint8_t*)0x7fff001feec9 = t491;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t492;
    *(uint8_t*)0x7fff001fee26 = t493;
    *(uint8_t*)0x7fff001fee25 = t494;
    *(uint8_t*)0x7fff001fee24 = t495;
    *(uint8_t*)0x7fff001fee23 = t496;
    *(uint8_t*)0x7fff001fee22 = t497;
    *(uint8_t*)0x7fff001fee21 = t498;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t499;
    *(uint8_t*)0x7fff001fef2e = t500;
    *(uint8_t*)0x7fff001fef2d = t501;
    *(uint8_t*)0x7fff001fef2c = t502;
    *(uint8_t*)0x7fff001fef2b = t503;
    *(uint8_t*)0x7fff001fef2a = t504;
    *(uint8_t*)0x7fff001fef29 = t505;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t506;
    *(uint8_t*)0x7fff001fef3e = t507;
    *(uint8_t*)0x7fff001fef3d = t508;
    *(uint8_t*)0x7fff001fef3c = t509;
    *(uint8_t*)0x7fff001fef3b = t510;
    *(uint8_t*)0x7fff001fef3a = t511;
    *(uint8_t*)0x7fff001fef39 = t512;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t513;
    *(uint8_t*)0x7fff001fef46 = t514;
    *(uint8_t*)0x7fff001fef45 = t515;
    *(uint8_t*)0x7fff001fef44 = t516;
    *(uint8_t*)0x7fff001fef43 = t517;
    *(uint8_t*)0x7fff001fef42 = t518;
    *(uint8_t*)0x7fff001fef41 = t519;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t520;
    *(uint8_t*)0x7fff001fef66 = t521;
    *(uint8_t*)0x7fff001fef65 = t522;
    *(uint8_t*)0x7fff001fef64 = t523;
    *(uint8_t*)0x7fff001fef63 = t524;
    *(uint8_t*)0x7fff001fef62 = t525;
    *(uint8_t*)0x7fff001fef61 = t526;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t527;
    *(uint8_t*)0x7fff001fef96 = t528;
    *(uint8_t*)0x7fff001fef95 = t529;
    *(uint8_t*)0x7fff001fef94 = t530;
    *(uint8_t*)0x7fff001fef93 = t531;
    *(uint8_t*)0x7fff001fef92 = t532;
    *(uint8_t*)0x7fff001fef91 = t533;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t534;
    *(uint8_t*)0x7fff001fef9e = t535;
    *(uint8_t*)0x7fff001fef9d = t536;
    *(uint8_t*)0x7fff001fef9c = t537;
    *(uint8_t*)0x7fff001fef9b = t538;
    *(uint8_t*)0x7fff001fef9a = t539;
    *(uint8_t*)0x7fff001fef99 = t540;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t541;
    *(uint8_t*)0x7fff001fefb6 = t542;
    *(uint8_t*)0x7fff001fefb5 = t543;
    *(uint8_t*)0x7fff001fefb4 = t544;
    *(uint8_t*)0x7fff001fefb3 = t545;
    *(uint8_t*)0x7fff001fefb2 = t546;
    *(uint8_t*)0x7fff001fefb1 = t547;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140464eb2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141799ef5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141799f03: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141799f18: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140f21d13: push rbp
    *(uint8_t*)0x7fff001fee37 = t520;
    *(uint8_t*)0x7fff001fee36 = t521;
    *(uint8_t*)0x7fff001fee35 = t522;
    *(uint8_t*)0x7fff001fee34 = t523;
    *(uint8_t*)0x7fff001fee33 = t524;
    *(uint8_t*)0x7fff001fee32 = t525;
    *(uint8_t*)0x7fff001fee31 = t526;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f21d26: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t548;
    *(uint8_t*)0x7fff001fee1e = t549;
    *(uint8_t*)0x7fff001fee1d = t550;
    *(uint8_t*)0x7fff001fee1c = t551;
    *(uint8_t*)0x7fff001fee1b = t552;
    *(uint8_t*)0x7fff001fee1a = t553;
    *(uint8_t*)0x7fff001fee19 = t554;
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x140f21d4a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t555;
    *(uint8_t*)0x7fff001fee0e = t556;
    *(uint8_t*)0x7fff001fee0d = t557;
    *(uint8_t*)0x7fff001fee0c = t558;
    *(uint8_t*)0x7fff001fee0b = t559;
    *(uint8_t*)0x7fff001fee0a = t560;
    *(uint8_t*)0x7fff001fee09 = t561;
    *(uint64_t*)0x7fff001fee08 = v2826;

    // 0x140f21d5b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x21d2f59a2036a924;

    // 0x140f21d6e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x77522dc67467b120;

    // 0x140f21d74: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2883;

    // 0x140f21d84: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x77522dc67467b11f;

    // 0x140f21d8d: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v2913;

    // 0x140f21dad: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2941;

    // 0x140f21e2f: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v2939;

    // 0x140f21e33: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v3076;

    // 0x140f21e42: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t562;
    *(uint8_t*)0x7fff001fed0e = t563;
    *(uint8_t*)0x7fff001fed0d = t564;
    *(uint8_t*)0x7fff001fed0c = t565;
    *(uint8_t*)0x7fff001fed0b = t566;
    *(uint8_t*)0x7fff001fed0a = t567;
    *(uint8_t*)0x7fff001fed09 = t568;
    *(uint64_t*)0x7fff001fed08 = v3110;

    // 0x140f21e56: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3131;

    // 0x140f21e6a: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v3151;

    // 0x140f21e7c: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t569;
    *(uint8_t*)0x7fff001fecde = t570;
    *(uint8_t*)0x7fff001fecdd = t571;
    *(uint8_t*)0x7fff001fecdc = t572;
    *(uint8_t*)0x7fff001fecdb = t573;
    *(uint8_t*)0x7fff001fecda = t574;
    *(uint8_t*)0x7fff001fecd9 = t575;
    *(uint64_t*)0x7fff001fecd8 = v3172;

    // 0x140f21e83: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v2864;

    // 0x140f21ea4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x5f6786e0a6e6afc3;

    // 0x140f21eab: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v3235;

    // 0x140f21ebf: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x5f6786e0a6e6afc4;

    // 0x140f21ec2: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v2820;

    // 0x140f21ecd: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3276;

    // 0x140f21edb: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3291;

    // 0x140f21ef7: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3327;

    // 0x140f21f47: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3340;

    // 0x140f21f74: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v3469;

    // 0x140f21f8b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f21fc8: mov qword ptr [rbp - 0x108], r10
    *(uint64_t*)0x7fff001fed28 = v3495;

    // 0x140f21fd9: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f21fdc: mov qword ptr [rbp - 0xd0], r14
    *(uint64_t*)0x7fff001fed60 = v3344;

    // 0x140f21fee: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3617;

    // 0x140f21ff9: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t576;
    *(uint8_t*)0x7fff001fed1e = t577;
    *(uint8_t*)0x7fff001fed1d = t578;
    *(uint8_t*)0x7fff001fed1c = t579;
    *(uint8_t*)0x7fff001fed1b = t580;
    *(uint8_t*)0x7fff001fed1a = t581;
    *(uint8_t*)0x7fff001fed19 = t582;
    *(uint64_t*)0x7fff001fed18 = v3630;

    // 0x140f22004: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v3643;

    // 0x140f22016: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3658;

    // 0x140f22024: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t583;
    *(uint8_t*)0x7fff001fecfe = t584;
    *(uint8_t*)0x7fff001fecfd = t585;
    *(uint8_t*)0x7fff001fecfc = t586;
    *(uint8_t*)0x7fff001fecfb = t587;
    *(uint8_t*)0x7fff001fecfa = t588;
    *(uint8_t*)0x7fff001fecf9 = t589;
    *(uint64_t*)0x7fff001fecf8 = v3671;

    // 0x140f22032: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t590;
    *(uint8_t*)0x7fff001fecee = t591;
    *(uint8_t*)0x7fff001feced = t592;
    *(uint8_t*)0x7fff001fecec = t593;
    *(uint8_t*)0x7fff001feceb = t594;
    *(uint8_t*)0x7fff001fecea = t595;
    *(uint8_t*)0x7fff001fece9 = t596;
    *(uint64_t*)0x7fff001fece8 = v3684;

    // 0x140f22040: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t597;
    *(uint8_t*)0x7fff001fed76 = t598;
    *(uint8_t*)0x7fff001fed75 = t599;
    *(uint8_t*)0x7fff001fed74 = t600;
    *(uint8_t*)0x7fff001fed73 = t601;
    *(uint8_t*)0x7fff001fed72 = t602;
    *(uint8_t*)0x7fff001fed71 = t603;
    *(uint64_t*)0x7fff001fed70 = v3697;

    // 0x140f22055: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v3712;

    // 0x140f2206f: movups xmmword ptr [rdi + r9], xmm0
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint8_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint128_t*)0x7fff001ff050 = 0x0;

    // 0x140f22074: mov qword ptr [rsi + r9], r12
    *(uint8_t*)0x7fff001ff04f = t604;
    *(uint8_t*)0x7fff001ff04e = t605;
    *(uint8_t*)0x7fff001ff04d = t606;
    *(uint8_t*)0x7fff001ff04c = t607;
    *(uint8_t*)0x7fff001ff04b = t608;
    *(uint8_t*)0x7fff001ff04a = t609;
    *(uint8_t*)0x7fff001ff049 = t610;
    *(uint64_t*)0x7fff001ff048 = v3710;

    // 0x140f22078: mov qword ptr [rax + r9], r10
    *(uint8_t*)0x7fff001ff03f = t597;
    *(uint8_t*)0x7fff001ff03e = t598;
    *(uint8_t*)0x7fff001ff03d = t599;
    *(uint8_t*)0x7fff001ff03c = t600;
    *(uint8_t*)0x7fff001ff03b = t601;
    *(uint8_t*)0x7fff001ff03a = t602;
    *(uint8_t*)0x7fff001ff039 = t603;
    *(uint64_t*)0x7fff001ff038 = v3697;

    // 0x140f220b1: mov qword ptr [r13 + r9], r8
    *(uint8_t*)0x7fff001ff02f = t611;
    *(uint8_t*)0x7fff001ff02e = t612;
    *(uint8_t*)0x7fff001ff02d = t613;
    *(uint8_t*)0x7fff001ff02c = t614;
    *(uint8_t*)0x7fff001ff02b = t615;
    *(uint8_t*)0x7fff001ff02a = t616;
    *(uint8_t*)0x7fff001ff029 = t617;
    *(uint64_t*)0x7fff001ff028 = v3656;

    // 0x140f220d1: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f220d9: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3889;

    // 0x140f2215e: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fed00 = v4025;

    // 0x140f221ad: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = t604;
    *(uint8_t*)0x7fff001fecf6 = t605;
    *(uint8_t*)0x7fff001fecf5 = t606;
    *(uint8_t*)0x7fff001fecf4 = t607;
    *(uint8_t*)0x7fff001fecf3 = t608;
    *(uint8_t*)0x7fff001fecf2 = t609;
    *(uint8_t*)0x7fff001fecf1 = t610;
    *(uint64_t*)0x7fff001fecf0 = v3710;

    // 0x140f221ea: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4202;

    // 0x140f22216: mov qword ptr [r10 + r9], rdx
    *(uint8_t*)0x7fff001ff027 = t618;
    *(uint8_t*)0x7fff001ff026 = t619;
    *(uint8_t*)0x7fff001ff025 = t620;
    *(uint8_t*)0x7fff001ff024 = t621;
    *(uint8_t*)0x7fff001ff023 = t622;
    *(uint8_t*)0x7fff001ff022 = t623;
    *(uint8_t*)0x7fff001ff021 = t624;
    *(uint64_t*)0x7fff001ff020 = v4147;

    // 0x140f22221: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed30 = v4184;

    // 0x140f2223d: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4311;

    // 0x140f22287: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f2228d: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v4415;

    // 0x140f222a5: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4432;

    // 0x140f222b9: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v4466;

    // 0x140f2243c: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f22443: cmp r9w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f2244b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4953;

    // 0x140f22562: mov word ptr [rdx + rax], cx
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0xb;
    *(uint16_t*)0x7fff001ff040 = 0xb;

    // 0x140f2258e: mov byte ptr [rcx + r15], al
    *(uint8_t*)0x7fff001ff030 = 0x1;

    // 0x140f22797: mov qword ptr [rax + r15], rdx
    *(uint64_t*)0x7fff001ff008 = v5619;

    // 0x140f227b1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2cabd1556ad5fa1f;

    // 0x140f2282a: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6126;

    // 0x140f2286d: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v6199;

    // 0x140f228ad: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v6279;

    // 0x140f228c2: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v6320;

    // 0x140f228cd: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v6342;

    // 0x140f22a2d: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6747;

    // 0x140f22bd7: and r11d, r8d
    *(bytes<0>*)<sym> = t625;

    // 0x140f22c21: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t626;
    *(uint8_t*)0x7fff001fee1e = t627;
    *(uint8_t*)0x7fff001fee1d = t628;
    *(uint8_t*)0x7fff001fee1c = t629;
    *(uint8_t*)0x7fff001fee1b = t630;
    *(uint8_t*)0x7fff001fee1a = t631;
    *(uint8_t*)0x7fff001fee19 = t632;
    *(uint64_t*)0x7fff001fee18 = v7365;

    // 0x140f22c2d: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v7386;

    // 0x140f22c78: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7431;

    // 0x140f22cc4: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v7557;

    // 0x140f22cf9: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v7420;

    // 0x140f22d32: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7689;

    // 0x140f22e32: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t633;
    *(uint8_t*)0x7fff001fee06 = t634;
    *(uint8_t*)0x7fff001fee05 = t635;
    *(uint8_t*)0x7fff001fee04 = t636;
    *(uint8_t*)0x7fff001fee03 = t637;
    *(uint8_t*)0x7fff001fee02 = t638;
    *(uint8_t*)0x7fff001fee01 = t639;
    *(uint64_t*)0x7fff001fee00 = v7835;

    // 0x140f22e69: cmp eax, edx
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x140f22e6e: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f22ebd: mov qword ptr [rdx], r14
    *(uint8_t*)0x7fff001fee47 = t640;
    *(uint8_t*)0x7fff001fee46 = t641;
    *(uint8_t*)0x7fff001fee45 = t642;
    *(uint8_t*)0x7fff001fee44 = t643;
    *(uint8_t*)0x7fff001fee43 = t644;
    *(uint8_t*)0x7fff001fee42 = t645;
    *(uint8_t*)0x7fff001fee41 = t646;
    *(uint64_t*)0x7fff001fee40 = v8170;

    // 0x140f22ec0: mov qword ptr [rdx + 8], r10
    *(uint8_t*)0x7fff001fee4f = t647;
    *(uint8_t*)0x7fff001fee4e = t648;
    *(uint8_t*)0x7fff001fee4d = t649;
    *(uint8_t*)0x7fff001fee4c = t650;
    *(uint8_t*)0x7fff001fee4b = t651;
    *(uint8_t*)0x7fff001fee4a = t652;
    *(uint8_t*)0x7fff001fee49 = t653;
    *(uint64_t*)0x7fff001fee48 = v7596;

    // 0x140f22ec4: mov qword ptr [rdx + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t654;
    *(uint8_t*)0x7fff001fee76 = t655;
    *(uint8_t*)0x7fff001fee75 = t656;
    *(uint8_t*)0x7fff001fee74 = t657;
    *(uint8_t*)0x7fff001fee73 = t658;
    *(uint8_t*)0x7fff001fee72 = t659;
    *(uint8_t*)0x7fff001fee71 = t660;
    *(uint64_t*)0x7fff001fee70 = v7755;

    // 0x140f22ec8: mov qword ptr [rdx + 0x48], r12
    *(uint8_t*)0x7fff001fee8f = t661;
    *(uint8_t*)0x7fff001fee8e = t662;
    *(uint8_t*)0x7fff001fee8d = t663;
    *(uint8_t*)0x7fff001fee8c = t664;
    *(uint8_t*)0x7fff001fee8b = t665;
    *(uint8_t*)0x7fff001fee8a = t666;
    *(uint8_t*)0x7fff001fee89 = t667;
    *(uint64_t*)0x7fff001fee88 = v7841;

    // 0x140f22ecc: mov qword ptr [rdx + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = t668;
    *(uint8_t*)0x7fff001feeee = t669;
    *(uint8_t*)0x7fff001feeed = t670;
    *(uint8_t*)0x7fff001feeec = t671;
    *(uint8_t*)0x7fff001feeeb = t672;
    *(uint8_t*)0x7fff001feeea = t673;
    *(uint8_t*)0x7fff001feee9 = t674;
    *(uint64_t*)0x7fff001feee8 = v8075;

    // 0x140f22ed3: mov qword ptr [rdx + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t675;
    *(uint8_t*)0x7fff001fef2e = t676;
    *(uint8_t*)0x7fff001fef2d = t677;
    *(uint8_t*)0x7fff001fef2c = t678;
    *(uint8_t*)0x7fff001fef2b = t679;
    *(uint8_t*)0x7fff001fef2a = t680;
    *(uint8_t*)0x7fff001fef29 = t681;
    *(uint64_t*)0x7fff001fef28 = v7998;

    // 0x140f22f0c: mov qword ptr [r8 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t682;
    *(uint8_t*)0x7fff001fef36 = t683;
    *(uint8_t*)0x7fff001fef35 = t684;
    *(uint8_t*)0x7fff001fef34 = t685;
    *(uint8_t*)0x7fff001fef33 = t686;
    *(uint8_t*)0x7fff001fef32 = t687;
    *(uint8_t*)0x7fff001fef31 = t688;
    *(uint64_t*)0x7fff001fef30 = v8306;

    // 0x140f22f7b: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t689;
    *(uint8_t*)0x7fff001fed9e = t690;
    *(uint8_t*)0x7fff001fed9d = t691;
    *(uint8_t*)0x7fff001fed9c = t692;
    *(uint8_t*)0x7fff001fed9b = t693;
    *(uint8_t*)0x7fff001fed9a = t694;
    *(uint8_t*)0x7fff001fed99 = t695;
    *(uint64_t*)0x7fff001fed98 = v8427;

    // 0x140f22f85: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t696;
    *(uint8_t*)0x7fff001fee2e = t697;
    *(uint8_t*)0x7fff001fee2d = t698;
    *(uint8_t*)0x7fff001fee2c = t699;
    *(uint8_t*)0x7fff001fee2b = t700;
    *(uint8_t*)0x7fff001fee2a = t701;
    *(uint8_t*)0x7fff001fee29 = t702;
    *(uint64_t*)0x7fff001fee28 = v8446;

    // 0x140f23049: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t703;
    *(uint8_t*)0x7fff001feda6 = t704;
    *(uint8_t*)0x7fff001feda5 = t705;
    *(uint8_t*)0x7fff001feda4 = t706;
    *(uint8_t*)0x7fff001feda3 = t707;
    *(uint8_t*)0x7fff001feda2 = t708;
    *(uint8_t*)0x7fff001feda1 = t709;
    *(uint64_t*)0x7fff001feda0 = v8659;

    // 0x140f23089: mov qword ptr [rbx + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t710;
    *(uint8_t*)0x7fff001fef46 = t711;
    *(uint8_t*)0x7fff001fef45 = t712;
    *(uint8_t*)0x7fff001fef44 = t713;
    *(uint8_t*)0x7fff001fef43 = t714;
    *(uint8_t*)0x7fff001fef42 = t715;
    *(uint8_t*)0x7fff001fef41 = t716;
    *(uint64_t*)0x7fff001fef40 = v8729;

    // 0x140f230aa: mov qword ptr [rbx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t717;
    *(uint8_t*)0x7fff001fef66 = t718;
    *(uint8_t*)0x7fff001fef65 = t719;
    *(uint8_t*)0x7fff001fef64 = t720;
    *(uint8_t*)0x7fff001fef63 = t721;
    *(uint8_t*)0x7fff001fef62 = t722;
    *(uint8_t*)0x7fff001fef61 = t723;
    *(uint64_t*)0x7fff001fef60 = v8772;

    // 0x140f230c1: mov qword ptr [rbx + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t724;
    *(uint8_t*)0x7fff001fef9e = t725;
    *(uint8_t*)0x7fff001fef9d = t726;
    *(uint8_t*)0x7fff001fef9c = t727;
    *(uint8_t*)0x7fff001fef9b = t728;
    *(uint8_t*)0x7fff001fef9a = t729;
    *(uint8_t*)0x7fff001fef99 = t730;
    *(uint64_t*)0x7fff001fef98 = v8813;

    // 0x140f230fb: mov qword ptr [rbx + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t731;
    *(uint8_t*)0x7fff001fefb6 = t732;
    *(uint8_t*)0x7fff001fefb5 = t733;
    *(uint8_t*)0x7fff001fefb4 = t734;
    *(uint8_t*)0x7fff001fefb3 = t735;
    *(uint8_t*)0x7fff001fefb2 = t736;
    *(uint8_t*)0x7fff001fefb1 = t737;
    *(uint64_t*)0x7fff001fefb0 = v8878;

    // 0x140f23125: mov qword ptr [rbx + 0x198], r8
    *(uint64_t*)0x7fff001fefd8 = v8913;

    // 0x140005060: push r15
    *(uint8_t*)0x7fff001feff7 = t738;
    *(uint8_t*)0x7fff001feff6 = t739;
    *(uint8_t*)0x7fff001feff5 = t740;
    *(uint8_t*)0x7fff001feff4 = t741;
    *(uint8_t*)0x7fff001feff3 = t742;
    *(uint8_t*)0x7fff001feff2 = t743;
    *(uint8_t*)0x7fff001feff1 = t744;
    *(uint64_t*)0x7fff001feff0 = v9076;

    // 0x140005062: push r14
    *(uint8_t*)0x7fff001fefef = t745;
    *(uint8_t*)0x7fff001fefee = t746;
    *(uint8_t*)0x7fff001fefed = t747;
    *(uint8_t*)0x7fff001fefec = t748;
    *(uint8_t*)0x7fff001fefeb = t749;
    *(uint8_t*)0x7fff001fefea = t750;
    *(uint8_t*)0x7fff001fefe9 = t751;
    *(uint64_t*)0x7fff001fefe8 = v9052;

    // 0x140005064: push rsi
    *(uint8_t*)0x7fff001fefe7 = t752;
    *(uint8_t*)0x7fff001fefe6 = t753;
    *(uint8_t*)0x7fff001fefe5 = t754;
    *(uint8_t*)0x7fff001fefe4 = t755;
    *(uint8_t*)0x7fff001fefe3 = t756;
    *(uint8_t*)0x7fff001fefe2 = t757;
    *(uint8_t*)0x7fff001fefe1 = t758;
    *(uint64_t*)0x7fff001fefe0 = v9060;

    // 0x140005065: push rdi
    *(uint8_t*)0x7fff001fefdf = t759;
    *(uint8_t*)0x7fff001fefde = t760;
    *(uint8_t*)0x7fff001fefdd = t761;
    *(uint8_t*)0x7fff001fefdc = t762;
    *(uint8_t*)0x7fff001fefdb = t763;
    *(uint8_t*)0x7fff001fefda = t764;
    *(uint8_t*)0x7fff001fefd9 = t765;
    *(uint64_t*)0x7fff001fefd8 = v9092;

    // 0x140005066: push rbx
    *(uint8_t*)0x7fff001fefd7 = t766;
    *(uint8_t*)0x7fff001fefd6 = t767;
    *(uint8_t*)0x7fff001fefd5 = t768;
    *(uint8_t*)0x7fff001fefd4 = t769;
    *(uint8_t*)0x7fff001fefd3 = t770;
    *(uint8_t*)0x7fff001fefd2 = t771;
    *(uint8_t*)0x7fff001fefd1 = t772;
    *(uint64_t*)0x7fff001fefd0 = v9090;

    // 0x14000507b: test rcx, rcx
    *(bytes<0>*)<sym> = v9188;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t773;
    *(uint8_t*)0x7fff001fee4e = t774;
    *(uint8_t*)0x7fff001fee4d = t775;
    *(uint8_t*)0x7fff001fee4c = t776;
    *(uint8_t*)0x7fff001fee4b = t777;
    *(uint8_t*)0x7fff001fee4a = t778;
    *(uint8_t*)0x7fff001fee49 = t779;
    *(uint64_t*)0x7fff001fee48 = v9188;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t780;
    *(uint8_t*)0x7fff001fee76 = t781;
    *(uint8_t*)0x7fff001fee75 = t782;
    *(uint8_t*)0x7fff001fee74 = t783;
    *(uint8_t*)0x7fff001fee73 = t784;
    *(uint8_t*)0x7fff001fee72 = t785;
    *(uint8_t*)0x7fff001fee71 = t786;
    *(uint64_t*)0x7fff001fee70 = v9046;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = t787;
    *(uint8_t*)0x7fff001fee8e = t788;
    *(uint8_t*)0x7fff001fee8d = t789;
    *(uint8_t*)0x7fff001fee8c = t790;
    *(uint8_t*)0x7fff001fee8b = t791;
    *(uint8_t*)0x7fff001fee8a = t792;
    *(uint8_t*)0x7fff001fee89 = t793;
    *(uint64_t*)0x7fff001fee88 = v9050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t794;
    *(uint8_t*)0x7fff001fee96 = t795;
    *(uint8_t*)0x7fff001fee95 = t796;
    *(uint8_t*)0x7fff001fee94 = t797;
    *(uint8_t*)0x7fff001fee93 = t798;
    *(uint8_t*)0x7fff001fee92 = t799;
    *(uint8_t*)0x7fff001fee91 = t800;
    *(uint64_t*)0x7fff001fee90 = v9217;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t801;
    *(uint8_t*)0x7fff001feece = t802;
    *(uint8_t*)0x7fff001feecd = t803;
    *(uint8_t*)0x7fff001feecc = t804;
    *(uint8_t*)0x7fff001feecb = t805;
    *(uint8_t*)0x7fff001feeca = t806;
    *(uint8_t*)0x7fff001feec9 = t807;
    *(uint64_t*)0x7fff001feec8 = v9214;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v9190;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v9432;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v9446;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v9480;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v9493;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t808;
    *(uint8_t*)0x7fff001fee26 = t809;
    *(uint8_t*)0x7fff001fee25 = t810;
    *(uint8_t*)0x7fff001fee24 = t811;
    *(uint8_t*)0x7fff001fee23 = t812;
    *(uint8_t*)0x7fff001fee22 = t813;
    *(uint8_t*)0x7fff001fee21 = t814;
    *(uint64_t*)0x7fff001fee20 = v9208;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v9555;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t815;
    *(uint8_t*)0x7fff001fef2e = t816;
    *(uint8_t*)0x7fff001fef2d = t817;
    *(uint8_t*)0x7fff001fef2c = t818;
    *(uint8_t*)0x7fff001fef2b = t819;
    *(uint8_t*)0x7fff001fef2a = t820;
    *(uint8_t*)0x7fff001fef29 = t821;
    *(uint64_t*)0x7fff001fef28 = v9070;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v9571;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t822;
    *(uint8_t*)0x7fff001fef3e = t823;
    *(uint8_t*)0x7fff001fef3d = t824;
    *(uint8_t*)0x7fff001fef3c = t825;
    *(uint8_t*)0x7fff001fef3b = t826;
    *(uint8_t*)0x7fff001fef3a = t827;
    *(uint8_t*)0x7fff001fef39 = t828;
    *(uint64_t*)0x7fff001fef38 = v9074;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t829;
    *(uint8_t*)0x7fff001fef46 = t830;
    *(uint8_t*)0x7fff001fef45 = t831;
    *(uint8_t*)0x7fff001fef44 = t832;
    *(uint8_t*)0x7fff001fef43 = t833;
    *(uint8_t*)0x7fff001fef42 = t834;
    *(uint8_t*)0x7fff001fef41 = t835;
    *(uint64_t*)0x7fff001fef40 = v9220;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = v9078;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t836;
    *(uint8_t*)0x7fff001fef66 = t837;
    *(uint8_t*)0x7fff001fef65 = t838;
    *(uint8_t*)0x7fff001fef64 = t839;
    *(uint8_t*)0x7fff001fef63 = t840;
    *(uint8_t*)0x7fff001fef62 = t841;
    *(uint8_t*)0x7fff001fef61 = t842;
    *(uint64_t*)0x7fff001fef60 = v9082;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = v9084;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t843;
    *(uint8_t*)0x7fff001fef96 = t844;
    *(uint8_t*)0x7fff001fef95 = t845;
    *(uint8_t*)0x7fff001fef94 = t846;
    *(uint8_t*)0x7fff001fef93 = t847;
    *(uint8_t*)0x7fff001fef92 = t848;
    *(uint8_t*)0x7fff001fef91 = t849;
    *(uint64_t*)0x7fff001fef90 = v9568;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t850;
    *(uint8_t*)0x7fff001fef9e = t851;
    *(uint8_t*)0x7fff001fef9d = t852;
    *(uint8_t*)0x7fff001fef9c = t853;
    *(uint8_t*)0x7fff001fef9b = t854;
    *(uint8_t*)0x7fff001fef9a = t855;
    *(uint8_t*)0x7fff001fef99 = t856;
    *(uint64_t*)0x7fff001fef98 = v9211;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t857;
    *(uint8_t*)0x7fff001fefb6 = t858;
    *(uint8_t*)0x7fff001fefb5 = t859;
    *(uint8_t*)0x7fff001fefb4 = t860;
    *(uint8_t*)0x7fff001fefb3 = t861;
    *(uint8_t*)0x7fff001fefb2 = t862;
    *(uint8_t*)0x7fff001fefb1 = t863;
    *(uint64_t*)0x7fff001fefb0 = v9096;

    // 0x14046b5b5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9842;

    // 0x141cdabe2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9875;

    // 0x141cdabf0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9894;

    // 0x141cdac05: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v9909;

    // 0x140f21d13: push rbp
    *(uint8_t*)0x7fff001fee37 = t836;
    *(uint8_t*)0x7fff001fee36 = t837;
    *(uint8_t*)0x7fff001fee35 = t838;
    *(uint8_t*)0x7fff001fee34 = t839;
    *(uint8_t*)0x7fff001fee33 = t840;
    *(uint8_t*)0x7fff001fee32 = t841;
    *(uint8_t*)0x7fff001fee31 = t842;
    *(uint64_t*)0x7fff001fee30 = v9082;

    // 0x140f21d26: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t864;
    *(uint8_t*)0x7fff001fee1e = t865;
    *(uint8_t*)0x7fff001fee1d = t866;
    *(uint8_t*)0x7fff001fee1c = t867;
    *(uint8_t*)0x7fff001fee1b = t868;
    *(uint8_t*)0x7fff001fee1a = t869;
    *(uint8_t*)0x7fff001fee19 = t870;
    *(uint64_t*)0x7fff001fee18 = v9970;

    // 0x140f21d4a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t871;
    *(uint8_t*)0x7fff001fee0e = t872;
    *(uint8_t*)0x7fff001fee0d = t873;
    *(uint8_t*)0x7fff001fee0c = t874;
    *(uint8_t*)0x7fff001fee0b = t875;
    *(uint8_t*)0x7fff001fee0a = t876;
    *(uint8_t*)0x7fff001fee09 = t877;
    *(uint64_t*)0x7fff001fee08 = v9991;

    // 0x140f21d5b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xb139d11f486ff44e;

    // 0x140f21d6e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x6b9094b9ca0fc4a;

    // 0x140f21d74: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v10048;

    // 0x140f21d84: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x6b9094b9ca0fc49;

    // 0x140f21d8d: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v10078;

    // 0x140f21dad: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v10106;

    // 0x140f21e2f: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v10104;

    // 0x140f21e33: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v10241;

    // 0x140f21e42: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t878;
    *(uint8_t*)0x7fff001fed0e = t879;
    *(uint8_t*)0x7fff001fed0d = t880;
    *(uint8_t*)0x7fff001fed0c = t881;
    *(uint8_t*)0x7fff001fed0b = t882;
    *(uint8_t*)0x7fff001fed0a = t883;
    *(uint8_t*)0x7fff001fed09 = t884;
    *(uint64_t*)0x7fff001fed08 = v10275;

    // 0x140f21e56: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v10296;

    // 0x140f21e6a: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v10316;

    // 0x140f21e7c: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t885;
    *(uint8_t*)0x7fff001fecde = t886;
    *(uint8_t*)0x7fff001fecdd = t887;
    *(uint8_t*)0x7fff001fecdc = t888;
    *(uint8_t*)0x7fff001fecdb = t889;
    *(uint8_t*)0x7fff001fecda = t890;
    *(uint8_t*)0x7fff001fecd9 = t891;
    *(uint64_t*)0x7fff001fecd8 = v10337;

    // 0x140f21e83: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v10029;

    // 0x140f21ea4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xeece6265cf1ffaed;

    // 0x140f21eab: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v10400;

    // 0x140f21ebf: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xeece6265cf1ffaee;

    // 0x140f21ec2: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v9985;

    // 0x140f21ecd: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v10441;

    // 0x140f21edb: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v10456;

    // 0x140f21ef7: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v10492;

    // 0x140f21f47: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v10505;

    // 0x140f21f74: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v10634;

    // 0x140f21f8b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xae486e18e50d9596;

    // 0x140f21f95: mov dword ptr [rbp - 0x80], r8d
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x140f21fc8: mov qword ptr [rbp - 0x108], r10
    *(uint64_t*)0x7fff001fed28 = v10660;

    // 0x140f21fd9: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x40c8b9485b299a6a;

    // 0x140f21fdc: mov qword ptr [rbp - 0xd0], r14
    *(uint64_t*)0x7fff001fed60 = v10509;

    // 0x140f21fee: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v10782;

    // 0x140f21ff9: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t892;
    *(uint8_t*)0x7fff001fed1e = t893;
    *(uint8_t*)0x7fff001fed1d = t894;
    *(uint8_t*)0x7fff001fed1c = t895;
    *(uint8_t*)0x7fff001fed1b = t896;
    *(uint8_t*)0x7fff001fed1a = t897;
    *(uint8_t*)0x7fff001fed19 = t898;
    *(uint64_t*)0x7fff001fed18 = v10795;

    // 0x140f22004: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t899;
    *(uint8_t*)0x7fff001fed26 = t900;
    *(uint8_t*)0x7fff001fed25 = t901;
    *(uint8_t*)0x7fff001fed24 = t902;
    *(uint8_t*)0x7fff001fed23 = t903;
    *(uint8_t*)0x7fff001fed22 = t904;
    *(uint8_t*)0x7fff001fed21 = t905;
    *(uint64_t*)0x7fff001fed20 = v10808;

    // 0x140f22016: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v10823;

    // 0x140f22024: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t906;
    *(uint8_t*)0x7fff001fecfe = t907;
    *(uint8_t*)0x7fff001fecfd = t908;
    *(uint8_t*)0x7fff001fecfc = t909;
    *(uint8_t*)0x7fff001fecfb = t910;
    *(uint8_t*)0x7fff001fecfa = t911;
    *(uint8_t*)0x7fff001fecf9 = t912;
    *(uint64_t*)0x7fff001fecf8 = v10836;

    // 0x140f22032: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t913;
    *(uint8_t*)0x7fff001fecee = t914;
    *(uint8_t*)0x7fff001feced = t915;
    *(uint8_t*)0x7fff001fecec = t916;
    *(uint8_t*)0x7fff001feceb = t917;
    *(uint8_t*)0x7fff001fecea = t918;
    *(uint8_t*)0x7fff001fece9 = t919;
    *(uint64_t*)0x7fff001fece8 = v10849;

    // 0x140f22040: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t920;
    *(uint8_t*)0x7fff001fed76 = t921;
    *(uint8_t*)0x7fff001fed75 = t922;
    *(uint8_t*)0x7fff001fed74 = t923;
    *(uint8_t*)0x7fff001fed73 = t924;
    *(uint8_t*)0x7fff001fed72 = t925;
    *(uint8_t*)0x7fff001fed71 = t926;
    *(uint64_t*)0x7fff001fed70 = v10862;

    // 0x140f22055: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v10877;

    // 0x140f2206f: movups xmmword ptr [rdi + r9], xmm0
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x140f22074: mov qword ptr [rsi + r9], r12
    *(uint8_t*)0x7fff001fed87 = t927;
    *(uint8_t*)0x7fff001fed86 = t928;
    *(uint8_t*)0x7fff001fed85 = t929;
    *(uint8_t*)0x7fff001fed84 = t930;
    *(uint8_t*)0x7fff001fed83 = t931;
    *(uint8_t*)0x7fff001fed82 = t932;
    *(uint8_t*)0x7fff001fed81 = t933;
    *(uint64_t*)0x7fff001fed80 = v10875;

    // 0x140f22078: mov qword ptr [rax + r9], r10
    *(uint8_t*)0x7fff001fed87 = t920;
    *(uint8_t*)0x7fff001fed86 = t921;
    *(uint8_t*)0x7fff001fed85 = t922;
    *(uint8_t*)0x7fff001fed84 = t923;
    *(uint8_t*)0x7fff001fed83 = t924;
    *(uint8_t*)0x7fff001fed82 = t925;
    *(uint8_t*)0x7fff001fed81 = t926;
    *(uint64_t*)0x7fff001fed80 = v10862;

    // 0x140f22085: mov dword ptr [rbp - 0x78], esi
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x140f220b1: mov qword ptr [r13 + r9], r8
    *(uint8_t*)0x7fff001fed87 = t934;
    *(uint8_t*)0x7fff001fed86 = t935;
    *(uint8_t*)0x7fff001fed85 = t936;
    *(uint8_t*)0x7fff001fed84 = t937;
    *(uint8_t*)0x7fff001fed83 = t938;
    *(uint8_t*)0x7fff001fed82 = t939;
    *(uint8_t*)0x7fff001fed81 = t940;
    *(uint64_t*)0x7fff001fed80 = v10821;

    // 0x140f220d1: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xcbd29cb5977f0ef4;

    // 0x140f220d9: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v11054;

    // 0x140f2215e: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fed00 = v11190;

    // 0x140f221ad: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = t927;
    *(uint8_t*)0x7fff001fecf6 = t928;
    *(uint8_t*)0x7fff001fecf5 = t929;
    *(uint8_t*)0x7fff001fecf4 = t930;
    *(uint8_t*)0x7fff001fecf3 = t931;
    *(uint8_t*)0x7fff001fecf2 = t932;
    *(uint8_t*)0x7fff001fecf1 = t933;
    *(uint64_t*)0x7fff001fecf0 = v10875;

    // 0x140f221ea: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v11367;

    // 0x140f22216: mov qword ptr [r10 + r9], rdx
    *(uint8_t*)0x7fff001fed87 = t941;
    *(uint8_t*)0x7fff001fed86 = t942;
    *(uint8_t*)0x7fff001fed85 = t943;
    *(uint8_t*)0x7fff001fed84 = t944;
    *(uint8_t*)0x7fff001fed83 = t945;
    *(uint8_t*)0x7fff001fed82 = t946;
    *(uint8_t*)0x7fff001fed81 = t947;
    *(uint64_t*)0x7fff001fed80 = v11312;

    // 0x140f22221: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed30 = v11349;

    // 0x140f2223d: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v11476;

    // 0x140f22287: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x806e4979f05c6e19;

    // 0x140f2228d: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v11580;

    // 0x140f222a5: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v11597;

    // 0x140f222b9: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v11631;

    // 0x140f2232f: mov dword ptr [rax + rcx], edx
    *(uint8_t*)0x3 = 0x20;
    *(uint8_t*)0x2 = 0x8;
    *(uint8_t*)0x1 = 0x0;
    *(uint8_t*)0x0 = 0x5;
    *(uint32_t*)0x0 = 0x20080005;

    // 0x140f2243c: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f22443: cmp r9w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f2244b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v12118;

    // 0x140f2247c: mov dword ptr [r13 + rcx], eax
    *(uint32_t*)0x7fff001fed80 = 0x10080005;

    // 0x140f22562: mov word ptr [rdx + rax], cx
    *(uint16_t*)0x7fff001fed80 = 0x54dc;

    // 0x140f22797: mov qword ptr [rax + r15], rdx
    *(uint64_t*)0x7fff001fed90 = v12784;

    // 0x140f227b1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xdce43efdbc317757;

    // 0x140f2282a: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v13291;

    // 0x140f2286d: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v13364;

    // 0x140f228ad: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v13444;

    // 0x140f228c2: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v13485;

    // 0x140f228cd: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v13507;

    // 0x140f22a2d: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v13912;

    // 0x140f22c21: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v14529;

    // 0x140f22c2d: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v14550;

    // 0x140f22c78: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v14595;

    // 0x140f22cc4: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v14721;

    // 0x140f22cf9: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v14584;

    // 0x140f22d32: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v14853;

    // 0x140f22e32: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v14999;

    // 0x140f22e69: cmp eax, edx
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x140f22e6e: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f22ebd: mov qword ptr [rdx], r14
    *(uint64_t*)0x7fff001fee40 = v15334;

    // 0x140f22ec0: mov qword ptr [rdx + 8], r10
    *(uint8_t*)0x7fff001fee4f = t948;
    *(uint8_t*)0x7fff001fee4e = t949;
    *(uint8_t*)0x7fff001fee4d = t950;
    *(uint8_t*)0x7fff001fee4c = t951;
    *(uint8_t*)0x7fff001fee4b = t952;
    *(uint8_t*)0x7fff001fee4a = t953;
    *(uint8_t*)0x7fff001fee49 = t954;
    *(uint64_t*)0x7fff001fee48 = v14760;

    // 0x140f22ec4: mov qword ptr [rdx + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t955;
    *(uint8_t*)0x7fff001fee76 = t956;
    *(uint8_t*)0x7fff001fee75 = t957;
    *(uint8_t*)0x7fff001fee74 = t958;
    *(uint8_t*)0x7fff001fee73 = t959;
    *(uint8_t*)0x7fff001fee72 = t960;
    *(uint8_t*)0x7fff001fee71 = t961;
    *(uint64_t*)0x7fff001fee70 = v14919;

    // 0x140f22ec8: mov qword ptr [rdx + 0x48], r12
    *(uint8_t*)0x7fff001fee8f = t962;
    *(uint8_t*)0x7fff001fee8e = t963;
    *(uint8_t*)0x7fff001fee8d = t964;
    *(uint8_t*)0x7fff001fee8c = t965;
    *(uint8_t*)0x7fff001fee8b = t966;
    *(uint8_t*)0x7fff001fee8a = t967;
    *(uint8_t*)0x7fff001fee89 = t968;
    *(uint64_t*)0x7fff001fee88 = v15005;

    // 0x140f22ecc: mov qword ptr [rdx + 0xa8], rdi
    *(uint64_t*)0x7fff001feee8 = v15239;

    // 0x140f22ed3: mov qword ptr [rdx + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t969;
    *(uint8_t*)0x7fff001fef2e = t970;
    *(uint8_t*)0x7fff001fef2d = t971;
    *(uint8_t*)0x7fff001fef2c = t972;
    *(uint8_t*)0x7fff001fef2b = t973;
    *(uint8_t*)0x7fff001fef2a = t974;
    *(uint8_t*)0x7fff001fef29 = t975;
    *(uint64_t*)0x7fff001fef28 = v15162;

    // 0x140f22f0c: mov qword ptr [r8 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v15470;

    // 0x140f22f7b: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t976;
    *(uint8_t*)0x7fff001fed9e = t977;
    *(uint8_t*)0x7fff001fed9d = t978;
    *(uint8_t*)0x7fff001fed9c = t979;
    *(uint8_t*)0x7fff001fed9b = t980;
    *(uint8_t*)0x7fff001fed9a = t981;
    *(uint8_t*)0x7fff001fed99 = t982;
    *(uint64_t*)0x7fff001fed98 = v15591;

    // 0x140f22f85: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t983;
    *(uint8_t*)0x7fff001fee2e = t984;
    *(uint8_t*)0x7fff001fee2d = t985;
    *(uint8_t*)0x7fff001fee2c = t986;
    *(uint8_t*)0x7fff001fee2b = t987;
    *(uint8_t*)0x7fff001fee2a = t988;
    *(uint8_t*)0x7fff001fee29 = t989;
    *(uint64_t*)0x7fff001fee28 = v15610;

    // 0x140f23049: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v15823;

    // 0x140f23089: mov qword ptr [rbx + 0x100], r14
    *(uint64_t*)0x7fff001fef40 = v15893;

    // 0x140f230aa: mov qword ptr [rbx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t990;
    *(uint8_t*)0x7fff001fef66 = t991;
    *(uint8_t*)0x7fff001fef65 = t992;
    *(uint8_t*)0x7fff001fef64 = t993;
    *(uint8_t*)0x7fff001fef63 = t994;
    *(uint8_t*)0x7fff001fef62 = t995;
    *(uint8_t*)0x7fff001fef61 = t996;
    *(uint64_t*)0x7fff001fef60 = v15936;

    // 0x140f230c1: mov qword ptr [rbx + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t997;
    *(uint8_t*)0x7fff001fef9e = t998;
    *(uint8_t*)0x7fff001fef9d = t999;
    *(uint8_t*)0x7fff001fef9c = t1000;
    *(uint8_t*)0x7fff001fef9b = t1001;
    *(uint8_t*)0x7fff001fef9a = t1002;
    *(uint8_t*)0x7fff001fef99 = t1003;
    *(uint64_t*)0x7fff001fef98 = v15977;

    // 0x140f230fb: mov qword ptr [rbx + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t1004;
    *(uint8_t*)0x7fff001fefb6 = t1005;
    *(uint8_t*)0x7fff001fefb5 = t1006;
    *(uint8_t*)0x7fff001fefb4 = t1007;
    *(uint8_t*)0x7fff001fefb3 = t1008;
    *(uint8_t*)0x7fff001fefb2 = t1009;
    *(uint8_t*)0x7fff001fefb1 = t1010;
    *(uint64_t*)0x7fff001fefb0 = v16042;

    // 0x140f23125: mov qword ptr [rbx + 0x198], r8
    *(uint64_t*)0x7fff001fefd8 = v16077;

    // 0x1426c71fa: push rbp
    *(uint8_t*)0x7fff001fee37 = t1011;
    *(uint8_t*)0x7fff001fee36 = t1012;
    *(uint8_t*)0x7fff001fee35 = t1013;
    *(uint8_t*)0x7fff001fee34 = t1014;
    *(uint8_t*)0x7fff001fee33 = t1015;
    *(uint8_t*)0x7fff001fee32 = t1016;
    *(uint8_t*)0x7fff001fee31 = t1017;
    *(uint64_t*)0x7fff001fee30 = v16186;

    // 0x1426c7215: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v16215;

    // 0x1426c7227: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v16096;

    // 0x1426c7248: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xdd022c60e26862d3;

    // 0x1426c725b: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xdd022c60e26862d4;

    // 0x1426c7264: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v16288;

    // 0x1426c7272: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v16305;

    // 0x1426c72a2: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xb22c15cb34aea946;

    // 0x1426c72a8: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v16381;

    // 0x1426c72b6: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x85876b6922e7301f;

    // 0x1426c72c9: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x85876b6922e73020;

    // 0x1426c72cc: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v16228;

    // 0x1426c72d3: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v16436;

    // 0x1426c7341: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t1018;
    *(uint8_t*)0x7fff001fedfe = t1019;
    *(uint8_t*)0x7fff001fedfd = t1020;
    *(uint8_t*)0x7fff001fedfc = t1021;
    *(uint8_t*)0x7fff001fedfb = t1022;
    *(uint8_t*)0x7fff001fedfa = t1023;
    *(uint8_t*)0x7fff001fedf9 = t1024;
    *(uint64_t*)0x7fff001fedf8 = v16567;

    // 0x1426c7348: mov dword ptr [rbp - 0x50], edx
    *(uint32_t*)0x7fff001fede0 = t1025;

    // 0x1426c737a: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t1026;
    *(uint8_t*)0x7fff001fedc6 = t1027;
    *(uint8_t*)0x7fff001fedc5 = t1028;
    *(uint8_t*)0x7fff001fedc4 = t1029;
    *(uint8_t*)0x7fff001fedc3 = t1030;
    *(uint8_t*)0x7fff001fedc2 = t1031;
    *(uint8_t*)0x7fff001fedc1 = t1032;
    *(uint64_t*)0x7fff001fedc0 = v16547;

    // 0x1426c738d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t1033;
    *(uint8_t*)0x7fff001fedce = t1034;
    *(uint8_t*)0x7fff001fedcd = t1035;
    *(uint8_t*)0x7fff001fedcc = t1036;
    *(uint8_t*)0x7fff001fedcb = t1037;
    *(uint8_t*)0x7fff001fedca = t1038;
    *(uint8_t*)0x7fff001fedc9 = t1039;
    *(uint64_t*)0x7fff001fedc8 = v16672;

    // 0x1426c73d3: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t1040;
    *(uint8_t*)0x7fff001fed7e = t1041;
    *(uint8_t*)0x7fff001fed7d = t1042;
    *(uint8_t*)0x7fff001fed7c = t1043;
    *(uint8_t*)0x7fff001fed7b = t1044;
    *(uint8_t*)0x7fff001fed7a = t1045;
    *(uint8_t*)0x7fff001fed79 = t1046;
    *(uint64_t*)0x7fff001fed78 = v16759;

    // 0x1426c73dd: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = t1047;

    // 0x1426c7462: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t1048;
    *(uint8_t*)0x7fff001fed9e = t1049;
    *(uint8_t*)0x7fff001fed9d = t1050;
    *(uint8_t*)0x7fff001fed9c = t1051;
    *(uint8_t*)0x7fff001fed9b = t1052;
    *(uint8_t*)0x7fff001fed9a = t1053;
    *(uint8_t*)0x7fff001fed99 = t1054;
    *(uint64_t*)0x7fff001fed98 = v16834;

    // 0x1426c74e3: cmp r13, rcx
    *(bytes<0>*)<sym> = t1055;

    // 0x1426c74f6: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v17089;

    // 0x1426c756f: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t1056;
    *(uint8_t*)0x7fff001fedae = t1057;
    *(uint8_t*)0x7fff001fedad = t1058;
    *(uint8_t*)0x7fff001fedac = t1059;
    *(uint8_t*)0x7fff001fedab = t1060;
    *(uint8_t*)0x7fff001fedaa = t1061;
    *(uint8_t*)0x7fff001feda9 = t1062;
    *(uint64_t*)0x7fff001feda8 = v17111;

    // 0x1426c75ee: mov eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t1025;

    // 0x1426c75f1: or eax, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t1063;

    // 0x1426c75f4: or edi, eax
    *(bytes<0>*)<sym> = t1064;

    // 0x1426c75f6: or r15d, edi
    *(bytes<0>*)<sym> = t1065;

    // 0x1426c7609: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v17433;

    // 0x1426c7613: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v17448;

    // 0x1426c761d: and ecx, r15d
    *(bytes<0>*)<sym> = t1066;

    // 0x1426c7627: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v17485;

    // 0x1426c762e: and ecx, 1
    *(bytes<0>*)<sym> = t1067;

    // 0x1426c7634: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t1068;
    *(uint8_t*)0x7fff001fed46 = t1069;
    *(uint8_t*)0x7fff001fed45 = t1070;
    *(uint8_t*)0x7fff001fed44 = t1071;
    *(uint8_t*)0x7fff001fed43 = t1072;
    *(uint8_t*)0x7fff001fed42 = t1073;
    *(uint8_t*)0x7fff001fed41 = t1074;
    *(uint64_t*)0x7fff001fed40 = v17511;

    // 0x1426c7665: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t1075;
    *(uint8_t*)0x7fff001fed16 = t1076;
    *(uint8_t*)0x7fff001fed15 = t1077;
    *(uint8_t*)0x7fff001fed14 = t1078;
    *(uint8_t*)0x7fff001fed13 = t1079;
    *(uint8_t*)0x7fff001fed12 = t1080;
    *(uint8_t*)0x7fff001fed11 = t1081;
    *(uint64_t*)0x7fff001fed10 = v17547;

    // 0x1426c766f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xa9;
    *(uint8_t*)0x7fff001fed3e = 0x65;
    *(uint8_t*)0x7fff001fed3d = 0x30;
    *(uint8_t*)0x7fff001fed3c = 0x7;
    *(uint8_t*)0x7fff001fed3b = 0xaf;
    *(uint8_t*)0x7fff001fed3a = 0xe2;
    *(uint8_t*)0x7fff001fed39 = 0xb4;
    *(uint64_t*)0x7fff001fed38 = v17562;

    // 0x1426c767a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t1082;
    *(uint8_t*)0x7fff001fee16 = t1083;
    *(uint8_t*)0x7fff001fee15 = t1084;
    *(uint8_t*)0x7fff001fee14 = t1085;
    *(uint8_t*)0x7fff001fee13 = t1086;
    *(uint8_t*)0x7fff001fee12 = t1087;
    *(uint8_t*)0x7fff001fee11 = t1088;
    *(uint64_t*)0x7fff001fee10 = v17575;

    // 0x1426c7682: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t1089;
    *(uint8_t*)0x7fff001fedd6 = t1090;
    *(uint8_t*)0x7fff001fedd5 = t1091;
    *(uint8_t*)0x7fff001fedd4 = t1092;
    *(uint8_t*)0x7fff001fedd3 = t1093;
    *(uint8_t*)0x7fff001fedd2 = t1094;
    *(uint8_t*)0x7fff001fedd1 = t1095;
    *(uint64_t*)0x7fff001fedd0 = v17588;

    // 0x1426c768a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t1096;
    *(uint8_t*)0x7fff001fed5e = t1097;
    *(uint8_t*)0x7fff001fed5d = t1098;
    *(uint8_t*)0x7fff001fed5c = t1099;
    *(uint8_t*)0x7fff001fed5b = t1100;
    *(uint8_t*)0x7fff001fed5a = t1101;
    *(uint8_t*)0x7fff001fed59 = t1102;
    *(uint64_t*)0x7fff001fed58 = v17601;

    // 0x1426c7695: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t1103;
    *(uint8_t*)0x7fff001fed96 = t1104;
    *(uint8_t*)0x7fff001fed95 = t1105;
    *(uint8_t*)0x7fff001fed94 = t1106;
    *(uint8_t*)0x7fff001fed93 = t1107;
    *(uint8_t*)0x7fff001fed92 = t1108;
    *(uint8_t*)0x7fff001fed91 = t1109;
    *(uint64_t*)0x7fff001fed90 = v17614;

    // 0x1426c76aa: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v17629;

    // 0x1426c76b5: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t1110;
    *(uint8_t*)0x7fff001fed8e = t1111;
    *(uint8_t*)0x7fff001fed8d = t1112;
    *(uint8_t*)0x7fff001fed8c = t1113;
    *(uint8_t*)0x7fff001fed8b = t1114;
    *(uint8_t*)0x7fff001fed8a = t1115;
    *(uint8_t*)0x7fff001fed89 = t1116;
    *(uint64_t*)0x7fff001fed88 = v17642;

    // 0x1426c76c3: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v17655;

    // 0x1426c76ce: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t1117;
    *(uint8_t*)0x7fff001fedde = t1118;
    *(uint8_t*)0x7fff001feddd = t1119;
    *(uint8_t*)0x7fff001feddc = t1120;
    *(uint8_t*)0x7fff001feddb = t1121;
    *(uint8_t*)0x7fff001fedda = t1122;
    *(uint8_t*)0x7fff001fedd9 = t1123;
    *(uint64_t*)0x7fff001fedd8 = v17668;

    // 0x1426c7742: mov qword ptr [rbp - 0x118], r8
    *(uint64_t*)0x7fff001fed18 = v17627;

    // 0x1426c7835: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v18050;

    // 0x1426c78e0: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v18071;

    // 0x1426c7919: mov qword ptr [rbp - 0xc0], rbx
    *(uint64_t*)0x7fff001fed70 = v18320;

    // 0x1426c796d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x7d8774e2a4c1e3ee;

    // 0x1426c798a: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v18434;

    // 0x1426c799f: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v18473;

    // 0x1426c79c9: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v18514;

    // 0x1426c79db: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v18531;

    // 0x1426c7a16: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t1124;
    *(uint8_t*)0x7fff001fed7e = t1125;
    *(uint8_t*)0x7fff001fed7d = t1126;
    *(uint8_t*)0x7fff001fed7c = t1127;
    *(uint8_t*)0x7fff001fed7b = t1128;
    *(uint8_t*)0x7fff001fed7a = t1129;
    *(uint8_t*)0x7fff001fed79 = t1130;
    *(uint64_t*)0x7fff001fed78 = v18604;

    // 0x1426c7a70: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t1131;
    *(uint8_t*)0x7fff001fed86 = t1132;
    *(uint8_t*)0x7fff001fed85 = t1133;
    *(uint8_t*)0x7fff001fed84 = t1134;
    *(uint8_t*)0x7fff001fed83 = t1135;
    *(uint8_t*)0x7fff001fed82 = t1136;
    *(uint8_t*)0x7fff001fed81 = t1137;
    *(uint64_t*)0x7fff001fed80 = v18715;

    // 0x1426c7aed: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v18878;

    // 0x1426c7b34: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xc8;
    *(uint8_t*)0x7fff001fedc6 = 0x20;
    *(uint8_t*)0x7fff001fedc5 = 0xb1;
    *(uint8_t*)0x7fff001fedc4 = 0x69;
    *(uint8_t*)0x7fff001fedc3 = 0x80;
    *(uint8_t*)0x7fff001fedc2 = 0xf1;
    *(uint8_t*)0x7fff001fedc1 = 0x5e;
    *(uint64_t*)0x7fff001fedc0 = v18953;

    // 0x1426c7b40: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t1138;
    *(uint8_t*)0x7fff001fee16 = t1139;
    *(uint8_t*)0x7fff001fee15 = t1140;
    *(uint8_t*)0x7fff001fee14 = t1141;
    *(uint8_t*)0x7fff001fee13 = t1142;
    *(uint8_t*)0x7fff001fee12 = t1143;
    *(uint8_t*)0x7fff001fee11 = t1144;
    *(uint64_t*)0x7fff001fee10 = v18974;

    // 0x1426c7b53: mov ebx, r9d
    *(bytes<0>*)<sym> = t1145;

    // 0x1426c7b56: and ebx, edi
    *(bytes<0>*)<sym> = t1146;

    // 0x1426c7b5f: add r14d, r12d
    *(bytes<0>*)<sym> = t1147;

    // 0x1426c7b62: and r14d, edi
    *(bytes<0>*)<sym> = t1148;

    // 0x1426c7b65: lea ecx, [r9 + r12]
    *(bytes<0>*)<sym> = t1149;

    // 0x1426c7b69: add ecx, 4
    *(bytes<0>*)<sym> = t1150;

    // 0x1426c7b6c: and ecx, edi
    *(bytes<0>*)<sym> = t1151;

    // 0x1426c7b78: mov r10d, r11d
    *(bytes<0>*)<sym> = t1152;

    // 0x1426c7b7b: and r10d, edi
    *(bytes<0>*)<sym> = t1153;

    // 0x1426c7b88: cmp ebx, r14d
    *(bytes<0>*)<sym> = t1154;

    // 0x1426c7b9d: mov qword ptr [rbx + r13], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x42;
    *(uint64_t*)0x7fff001ff008 = v19103;

    // 0x1426c7ba1: add r9d, r8d
    *(bytes<0>*)<sym> = t1155;

    // 0x1426c7ba4: lea edx, [r9 + r11]
    *(bytes<0>*)<sym> = t1156;

    // 0x1426c7ba8: and edx, edi
    *(bytes<0>*)<sym> = t1157;

    // 0x1426c7baa: cmp ecx, r14d
    *(bytes<0>*)<sym> = t1158;

    // 0x1426c7bad: adc r11d, r9d
    *(bytes<0>*)<sym> = t1159;

    // 0x1426c7bb0: and edi, r11d
    *(bytes<0>*)<sym> = t1160;

    // 0x1426c7bc2: cmp edi, edx
    *(bytes<0>*)<sym> = t1161;

    // 0x1426c7bca: cmp r10d, edx
    *(bytes<0>*)<sym> = t1162;

    // 0x1426c7bd3: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t1163;

    // 0x1426c7bdd: and edx, r8d
    *(bytes<0>*)<sym> = t1164;

    // 0x1426c7be0: or edx, esi
    *(bytes<0>*)<sym> = t1165;

    // 0x1426c7be2: add edx, r15d
    *(bytes<0>*)<sym> = t1166;

    // 0x1426c7c45: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v19387;

    // 0x1426c7c4f: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t1167;
    *(uint8_t*)0x7fff001fee16 = t1168;
    *(uint8_t*)0x7fff001fee15 = t1169;
    *(uint8_t*)0x7fff001fee14 = t1170;
    *(uint8_t*)0x7fff001fee13 = t1171;
    *(uint8_t*)0x7fff001fee12 = t1172;
    *(uint8_t*)0x7fff001fee11 = t1173;
    *(uint64_t*)0x7fff001fee10 = v19406;

    // 0x1426c7c7d: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t1174;
    *(uint8_t*)0x7fff001fed9e = t1175;
    *(uint8_t*)0x7fff001fed9d = t1176;
    *(uint8_t*)0x7fff001fed9c = t1177;
    *(uint8_t*)0x7fff001fed9b = t1178;
    *(uint8_t*)0x7fff001fed9a = t1179;
    *(uint8_t*)0x7fff001fed99 = t1180;
    *(uint64_t*)0x7fff001fed98 = v19443;

    // 0x1426c7ca3: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t1181;
    *(uint8_t*)0x7fff001fee0e = t1182;
    *(uint8_t*)0x7fff001fee0d = t1183;
    *(uint8_t*)0x7fff001fee0c = t1184;
    *(uint8_t*)0x7fff001fee0b = t1185;
    *(uint8_t*)0x7fff001fee0a = t1186;
    *(uint8_t*)0x7fff001fee09 = t1187;
    *(uint64_t*)0x7fff001fee08 = v19480;

    // 0x1426c7caf: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t1188;
    *(uint8_t*)0x7fff001fed8e = t1189;
    *(uint8_t*)0x7fff001fed8d = t1190;
    *(uint8_t*)0x7fff001fed8c = t1191;
    *(uint8_t*)0x7fff001fed8b = t1192;
    *(uint8_t*)0x7fff001fed8a = t1193;
    *(uint8_t*)0x7fff001fed89 = t1194;
    *(uint64_t*)0x7fff001fed88 = v19503;

    // 0x1426c7ced: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v19577;

    // 0x1426c7d17: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t1195;
    *(uint8_t*)0x7fff001fee26 = t1196;
    *(uint8_t*)0x7fff001fee25 = t1197;
    *(uint8_t*)0x7fff001fee24 = t1198;
    *(uint8_t*)0x7fff001fee23 = t1199;
    *(uint8_t*)0x7fff001fee22 = t1200;
    *(uint8_t*)0x7fff001fee21 = t1201;
    *(uint64_t*)0x7fff001fee20 = v19626;

    // 0x1426c7d3a: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v19655;

    // 0x1426c7d74: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v19714;

    // 0x1426c7d8a: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v19731;

    // 0x1426c7d9c: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x20;
    *(uint8_t*)0x7fff001fedb2 = 0x8;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v19759;

    // 0x1426c7de1: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v19824;

    // 0x1426c7df9: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v19682;

    // 0x1426c7e0a: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t1202;
    *(uint8_t*)0x7fff001fee26 = t1203;
    *(uint8_t*)0x7fff001fee25 = t1204;
    *(uint8_t*)0x7fff001fee24 = t1205;
    *(uint8_t*)0x7fff001fee23 = t1206;
    *(uint8_t*)0x7fff001fee22 = t1207;
    *(uint8_t*)0x7fff001fee21 = t1208;
    *(uint64_t*)0x7fff001fee20 = v19883;

    // 0x1426c7e15: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v19698;

    // 0x1426c7e43: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t1209;
    *(uint8_t*)0x7fff001fed36 = t1210;
    *(uint8_t*)0x7fff001fed35 = t1211;
    *(uint8_t*)0x7fff001fed34 = t1212;
    *(uint8_t*)0x7fff001fed33 = t1213;
    *(uint8_t*)0x7fff001fed32 = t1214;
    *(uint8_t*)0x7fff001fed31 = t1215;
    *(uint64_t*)0x7fff001fed30 = v19983;

    // 0x1426c7e66: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v20024;

    // 0x1426c7e81: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v20057;

    // 0x1426c7ea0: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v20092;

    // 0x1426c7eb5: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v20125;

    // 0x1426c7ec9: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v20150;

    // 0x1426c7ee6: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v20195;

    // 0x1426c7f28: add qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v20294;

    // 0x1426c7f33: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v20321;

    // 0x1426c7f48: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v20364;

    // 0x1426c7f6b: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v20407;

    // 0x1426c7f81: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v20444;

    // 0x1426c7fa5: mov qword ptr [r13], rcx
    *(uint64_t*)0x7fff001fee40 = v20489;

    // 0x1426c7fa9: mov qword ptr [r13 + 8], r9
    *(uint64_t*)0x7fff001fee48 = v20479;

    // 0x1426c7fc2: mov qword ptr [r13 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t1216;
    *(uint8_t*)0x7fff001fee76 = t1217;
    *(uint8_t*)0x7fff001fee75 = t1218;
    *(uint8_t*)0x7fff001fee74 = t1219;
    *(uint8_t*)0x7fff001fee73 = t1220;
    *(uint8_t*)0x7fff001fee72 = t1221;
    *(uint8_t*)0x7fff001fee71 = t1222;
    *(uint64_t*)0x7fff001fee70 = v20539;

    // 0x1426c7fed: mov qword ptr [r13 + 0x48], r11
    *(uint8_t*)0x7fff001fee8f = t1223;
    *(uint8_t*)0x7fff001fee8e = t1224;
    *(uint8_t*)0x7fff001fee8d = t1225;
    *(uint8_t*)0x7fff001fee8c = t1226;
    *(uint8_t*)0x7fff001fee8b = t1227;
    *(uint8_t*)0x7fff001fee8a = t1228;
    *(uint8_t*)0x7fff001fee89 = t1229;
    *(uint64_t*)0x7fff001fee88 = v20574;

    // 0x1426c8016: mov qword ptr [r13 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v20629;

    // 0x1426c8024: mov qword ptr [r13 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t1230;
    *(uint8_t*)0x7fff001fef3e = t1231;
    *(uint8_t*)0x7fff001fef3d = t1232;
    *(uint8_t*)0x7fff001fef3c = t1233;
    *(uint8_t*)0x7fff001fef3b = t1234;
    *(uint8_t*)0x7fff001fef3a = t1235;
    *(uint8_t*)0x7fff001fef39 = t1236;
    *(uint64_t*)0x7fff001fef38 = v20648;

    // 0x1426c803d: mov qword ptr [r13 + 0x100], rcx
    *(uint64_t*)0x7fff001fef40 = v20681;

    // 0x1426c804b: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t1237;
    *(uint8_t*)0x7fff001fef96 = t1238;
    *(uint8_t*)0x7fff001fef95 = t1239;
    *(uint8_t*)0x7fff001fef94 = t1240;
    *(uint8_t*)0x7fff001fef93 = t1241;
    *(uint8_t*)0x7fff001fef92 = t1242;
    *(uint8_t*)0x7fff001fef91 = t1243;
    *(uint64_t*)0x7fff001fef90 = v20700;

    // 0x1426c806a: mov qword ptr [r13 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v20747;

    // 0x1426c80ed: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v20886;

    // 0x1426c8108: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t1244;
    *(uint8_t*)0x7fff001fefe6 = t1245;
    *(uint8_t*)0x7fff001fefe5 = t1246;
    *(uint8_t*)0x7fff001fefe4 = t1247;
    *(uint8_t*)0x7fff001fefe3 = t1248;
    *(uint8_t*)0x7fff001fefe2 = t1249;
    *(uint8_t*)0x7fff001fefe1 = t1250;
    *(uint64_t*)0x7fff001fefe0 = v20915;

    // 0x1403d30c6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x30;
    *(uint64_t*)0x7fff001feff8 = 0x1403d30ca;

    // 0x140004280: push rsi
    *(uint8_t*)0x7fff001feff7 = t1251;
    *(uint8_t*)0x7fff001feff6 = t1252;
    *(uint8_t*)0x7fff001feff5 = t1253;
    *(uint8_t*)0x7fff001feff4 = t1254;
    *(uint8_t*)0x7fff001feff3 = t1255;
    *(uint8_t*)0x7fff001feff2 = t1256;
    *(uint8_t*)0x7fff001feff1 = t1257;
    *(uint64_t*)0x7fff001feff0 = v21058;

    // 0x140004281: push rdi
    *(uint8_t*)0x7fff001fefef = t1258;
    *(uint8_t*)0x7fff001fefee = t1259;
    *(uint8_t*)0x7fff001fefed = t1260;
    *(uint8_t*)0x7fff001fefec = t1261;
    *(uint8_t*)0x7fff001fefeb = t1262;
    *(uint8_t*)0x7fff001fefea = t1263;
    *(uint8_t*)0x7fff001fefe9 = t1264;
    *(uint64_t*)0x7fff001fefe8 = v21090;

    // 0x140004286: test rcx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1403d30d2: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x30;
    *(uint64_t*)0x7fff001fee38 = 0x1403d30d7;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v21038;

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
    *(uint8_t*)0x7fff001fee77 = t1265;
    *(uint8_t*)0x7fff001fee76 = t1266;
    *(uint8_t*)0x7fff001fee75 = t1267;
    *(uint8_t*)0x7fff001fee74 = t1268;
    *(uint8_t*)0x7fff001fee73 = t1269;
    *(uint8_t*)0x7fff001fee72 = t1270;
    *(uint8_t*)0x7fff001fee71 = t1271;
    *(uint64_t*)0x7fff001fee70 = v21044;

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
    *(uint8_t*)0x7fff001fee8f = t1272;
    *(uint8_t*)0x7fff001fee8e = t1273;
    *(uint8_t*)0x7fff001fee8d = t1274;
    *(uint8_t*)0x7fff001fee8c = t1275;
    *(uint8_t*)0x7fff001fee8b = t1276;
    *(uint8_t*)0x7fff001fee8a = t1277;
    *(uint8_t*)0x7fff001fee89 = t1278;
    *(uint64_t*)0x7fff001fee88 = v21048;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t1279;
    *(uint8_t*)0x7fff001fee96 = t1280;
    *(uint8_t*)0x7fff001fee95 = t1281;
    *(uint8_t*)0x7fff001fee94 = t1282;
    *(uint8_t*)0x7fff001fee93 = t1283;
    *(uint8_t*)0x7fff001fee92 = t1284;
    *(uint8_t*)0x7fff001fee91 = t1285;
    *(uint64_t*)0x7fff001fee90 = v21050;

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
    *(uint8_t*)0x7fff001feecf = t1286;
    *(uint8_t*)0x7fff001feece = t1287;
    *(uint8_t*)0x7fff001feecd = t1288;
    *(uint8_t*)0x7fff001feecc = t1289;
    *(uint8_t*)0x7fff001feecb = t1290;
    *(uint8_t*)0x7fff001feeca = t1291;
    *(uint8_t*)0x7fff001feec9 = t1292;
    *(uint64_t*)0x7fff001feec8 = v21169;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v21156;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v21381;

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
    *(uint64_t*)0x7fff001fee30 = v21395;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v21429;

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
    *(uint8_t*)0x7fff001fee2a = 0x8;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v21442;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t1293;
    *(uint8_t*)0x7fff001fee26 = t1294;
    *(uint8_t*)0x7fff001fee25 = t1295;
    *(uint8_t*)0x7fff001fee24 = t1296;
    *(uint8_t*)0x7fff001fee23 = t1297;
    *(uint8_t*)0x7fff001fee22 = t1298;
    *(uint8_t*)0x7fff001fee21 = t1299;
    *(uint64_t*)0x7fff001fee20 = v21088;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v21504;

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
    *(uint8_t*)0x7fff001fef2f = t1300;
    *(uint8_t*)0x7fff001fef2e = t1301;
    *(uint8_t*)0x7fff001fef2d = t1302;
    *(uint8_t*)0x7fff001fef2c = t1303;
    *(uint8_t*)0x7fff001fef2b = t1304;
    *(uint8_t*)0x7fff001fef2a = t1305;
    *(uint8_t*)0x7fff001fef29 = t1306;
    *(uint64_t*)0x7fff001fef28 = v21068;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x8;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v21520;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t1307;
    *(uint8_t*)0x7fff001fef3e = t1308;
    *(uint8_t*)0x7fff001fef3d = t1309;
    *(uint8_t*)0x7fff001fef3c = t1310;
    *(uint8_t*)0x7fff001fef3b = t1311;
    *(uint8_t*)0x7fff001fef3a = t1312;
    *(uint8_t*)0x7fff001fef39 = t1313;
    *(uint64_t*)0x7fff001fef38 = v21072;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v21074;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v21076;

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
    *(uint8_t*)0x7fff001fef67 = t1314;
    *(uint8_t*)0x7fff001fef66 = t1315;
    *(uint8_t*)0x7fff001fef65 = t1316;
    *(uint8_t*)0x7fff001fef64 = t1317;
    *(uint8_t*)0x7fff001fef63 = t1318;
    *(uint8_t*)0x7fff001fef62 = t1319;
    *(uint8_t*)0x7fff001fef61 = t1320;
    *(uint64_t*)0x7fff001fef60 = v21080;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v21082;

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
    *(uint8_t*)0x7fff001fef97 = t1321;
    *(uint8_t*)0x7fff001fef96 = t1322;
    *(uint8_t*)0x7fff001fef95 = t1323;
    *(uint8_t*)0x7fff001fef94 = t1324;
    *(uint8_t*)0x7fff001fef93 = t1325;
    *(uint8_t*)0x7fff001fef92 = t1326;
    *(uint8_t*)0x7fff001fef91 = t1327;
    *(uint64_t*)0x7fff001fef90 = v21517;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t1328;
    *(uint8_t*)0x7fff001fef9e = t1329;
    *(uint8_t*)0x7fff001fef9d = t1330;
    *(uint8_t*)0x7fff001fef9c = t1331;
    *(uint8_t*)0x7fff001fef9b = t1332;
    *(uint8_t*)0x7fff001fef9a = t1333;
    *(uint8_t*)0x7fff001fef99 = t1334;
    *(uint64_t*)0x7fff001fef98 = v21166;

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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v21094;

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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403d30e1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v21791;

    // 0x14220aaf6: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x85;
    *(uint8_t*)0x7fff001fee46 = 0x11;
    *(uint8_t*)0x7fff001fee45 = 0x3a;
    *(uint8_t*)0x7fff001fee44 = 0xcd;
    *(uint8_t*)0x7fff001fee43 = 0x92;
    *(uint8_t*)0x7fff001fee42 = 0x1c;
    *(uint8_t*)0x7fff001fee41 = 0xed;
    *(uint64_t*)0x7fff001fee40 = v21824;

    // 0x14220ab07: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xbc;
    *(uint8_t*)0x7fff001fefde = 0xe;
    *(uint8_t*)0x7fff001fefdd = 0x7e;
    *(uint8_t*)0x7fff001fefdc = 0x40;
    *(uint8_t*)0x7fff001fefdb = 0x47;
    *(uint8_t*)0x7fff001fefda = 0x14;
    *(uint8_t*)0x7fff001fefd9 = 0x7f;
    *(uint64_t*)0x7fff001fefd8 = v21845;

    // 0x14131e759: push rbp
    *(uint8_t*)0x7fff001fee37 = t1314;
    *(uint8_t*)0x7fff001fee36 = t1315;
    *(uint8_t*)0x7fff001fee35 = t1316;
    *(uint8_t*)0x7fff001fee34 = t1317;
    *(uint8_t*)0x7fff001fee33 = t1318;
    *(uint8_t*)0x7fff001fee32 = t1319;
    *(uint8_t*)0x7fff001fee31 = t1320;
    *(uint64_t*)0x7fff001fee30 = v21080;

    // 0x14131e78e: cmp r12, rax
    *(bytes<0>*)<sym> = 0x37188271638ede19;

    // 0x14131e791: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14131e7a1: cmp r12, rax
    *(bytes<0>*)<sym> = 0x37188271638ede1a;

    // 0x14131e7b4: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4cf9f643e87e5d54;

    // 0x14131e7c4: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4cf9f643e87e5d53;

    // 0x14131e7ea: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v22002;

    // 0x14131e805: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v21994;

    // 0x14131e83c: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xee;
    *(uint64_t*)0x7fff001fecc8 = v21906;

    // 0x14131e846: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x85;
    *(uint8_t*)0x7fff001fece6 = 0x11;
    *(uint8_t*)0x7fff001fece5 = 0x3a;
    *(uint8_t*)0x7fff001fece4 = 0xcd;
    *(uint8_t*)0x7fff001fece3 = 0x92;
    *(uint8_t*)0x7fff001fece2 = 0x1c;
    *(uint8_t*)0x7fff001fece1 = 0xed;
    *(uint64_t*)0x7fff001fece0 = v22120;

    // 0x14131e855: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v22135;

    // 0x14131e860: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t1335;
    *(uint8_t*)0x7fff001fecb6 = t1336;
    *(uint8_t*)0x7fff001fecb5 = t1337;
    *(uint8_t*)0x7fff001fecb4 = t1338;
    *(uint8_t*)0x7fff001fecb3 = t1339;
    *(uint8_t*)0x7fff001fecb2 = t1340;
    *(uint8_t*)0x7fff001fecb1 = t1341;
    *(uint64_t*)0x7fff001fecb0 = v22148;

    // 0x14131e86b: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t1342;
    *(uint8_t*)0x7fff001fed2e = t1343;
    *(uint8_t*)0x7fff001fed2d = t1344;
    *(uint8_t*)0x7fff001fed2c = t1345;
    *(uint8_t*)0x7fff001fed2b = t1346;
    *(uint8_t*)0x7fff001fed2a = t1347;
    *(uint8_t*)0x7fff001fed29 = t1348;
    *(uint64_t*)0x7fff001fed28 = v22161;

    // 0x14131e87d: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t1349;
    *(uint8_t*)0x7fff001fecae = t1350;
    *(uint8_t*)0x7fff001fecad = t1351;
    *(uint8_t*)0x7fff001fecac = t1352;
    *(uint8_t*)0x7fff001fecab = t1353;
    *(uint8_t*)0x7fff001fecaa = t1354;
    *(uint8_t*)0x7fff001feca9 = t1355;
    *(uint64_t*)0x7fff001feca8 = v22176;

    // 0x14131e88b: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v22189;

    // 0x14131e899: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v22202;

    // 0x14131e8a7: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v22215;

    // 0x14131e8b5: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = t1356;
    *(uint8_t*)0x7fff001fec86 = t1357;
    *(uint8_t*)0x7fff001fec85 = t1358;
    *(uint8_t*)0x7fff001fec84 = t1359;
    *(uint8_t*)0x7fff001fec83 = t1360;
    *(uint8_t*)0x7fff001fec82 = t1361;
    *(uint8_t*)0x7fff001fec81 = t1362;
    *(uint64_t*)0x7fff001fec80 = v22228;

    // 0x14131e8c3: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x8;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v22241;

    // 0x14131e8d1: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = t1363;
    *(uint8_t*)0x7fff001fec66 = t1364;
    *(uint8_t*)0x7fff001fec65 = t1365;
    *(uint8_t*)0x7fff001fec64 = t1366;
    *(uint8_t*)0x7fff001fec63 = t1367;
    *(uint8_t*)0x7fff001fec62 = t1368;
    *(uint8_t*)0x7fff001fec61 = t1369;
    *(uint64_t*)0x7fff001fec60 = v22254;

    // 0x14131e8df: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v22267;

    // 0x14131e8ed: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t1370;
    *(uint8_t*)0x7fff001fecf6 = t1371;
    *(uint8_t*)0x7fff001fecf5 = t1372;
    *(uint8_t*)0x7fff001fecf4 = t1373;
    *(uint8_t*)0x7fff001fecf3 = t1374;
    *(uint8_t*)0x7fff001fecf2 = t1375;
    *(uint8_t*)0x7fff001fecf1 = t1376;
    *(uint64_t*)0x7fff001fecf0 = v22280;

    // 0x14131e8fb: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = t1377;
    *(uint8_t*)0x7fff001fec5e = t1378;
    *(uint8_t*)0x7fff001fec5d = t1379;
    *(uint8_t*)0x7fff001fec5c = t1380;
    *(uint8_t*)0x7fff001fec5b = t1381;
    *(uint8_t*)0x7fff001fec5a = t1382;
    *(uint8_t*)0x7fff001fec59 = t1383;
    *(uint64_t*)0x7fff001fec58 = v22293;

    // 0x14131e909: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t1384;
    *(uint8_t*)0x7fff001fecee = t1385;
    *(uint8_t*)0x7fff001feced = t1386;
    *(uint8_t*)0x7fff001fecec = t1387;
    *(uint8_t*)0x7fff001feceb = t1388;
    *(uint8_t*)0x7fff001fecea = t1389;
    *(uint8_t*)0x7fff001fece9 = t1390;
    *(uint64_t*)0x7fff001fece8 = v22306;

    // 0x14131e917: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v22319;

    // 0x14131e925: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v22332;

    // 0x14131e933: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v22345;

    // 0x14131e9ad: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t1391;
    *(uint8_t*)0x7fff001fed06 = t1392;
    *(uint8_t*)0x7fff001fed05 = t1393;
    *(uint8_t*)0x7fff001fed04 = t1394;
    *(uint8_t*)0x7fff001fed03 = t1395;
    *(uint8_t*)0x7fff001fed02 = t1396;
    *(uint8_t*)0x7fff001fed01 = t1397;
    *(uint64_t*)0x7fff001fed00 = v22174;

    // 0x14131e9bc: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t1398;
    *(uint8_t*)0x7fff001fecfe = t1399;
    *(uint8_t*)0x7fff001fecfd = t1400;
    *(uint8_t*)0x7fff001fecfc = t1401;
    *(uint8_t*)0x7fff001fecfb = t1402;
    *(uint8_t*)0x7fff001fecfa = t1403;
    *(uint8_t*)0x7fff001fecf9 = t1404;
    *(uint64_t*)0x7fff001fecf8 = v22484;

    // 0x14131ea08: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t1405;
    *(uint8_t*)0x7fff001fed16 = t1406;
    *(uint8_t*)0x7fff001fed15 = t1407;
    *(uint8_t*)0x7fff001fed14 = t1408;
    *(uint8_t*)0x7fff001fed13 = t1409;
    *(uint8_t*)0x7fff001fed12 = t1410;
    *(uint8_t*)0x7fff001fed11 = t1411;
    *(uint64_t*)0x7fff001fed10 = v22571;

    // 0x14131ea2f: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = 0xbb;
    *(uint8_t*)0x7fff001fec7e = 0x5;
    *(uint8_t*)0x7fff001fec7d = 0xc6;
    *(uint8_t*)0x7fff001fec7c = 0x52;
    *(uint8_t*)0x7fff001fec7b = 0x27;
    *(uint8_t*)0x7fff001fec7a = 0xcc;
    *(uint8_t*)0x7fff001fec79 = 0xb3;
    *(uint64_t*)0x7fff001fec78 = v22618;

    // 0x14131ea5a: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = 0xbc;
    *(uint8_t*)0x7fff001fec76 = 0x29;
    *(uint8_t*)0x7fff001fec75 = 0x9f;
    *(uint8_t*)0x7fff001fec74 = 0x3d;
    *(uint8_t*)0x7fff001fec73 = 0x6;
    *(uint8_t*)0x7fff001fec72 = 0xd8;
    *(uint8_t*)0x7fff001fec71 = 0x4e;
    *(uint64_t*)0x7fff001fec70 = v22660;

    // 0x14131ea6e: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0xff;
    *(uint8_t*)0x7fff001fec6e = 0xff;
    *(uint8_t*)0x7fff001fec6d = 0xff;
    *(uint8_t*)0x7fff001fec6c = 0xff;
    *(uint8_t*)0x7fff001fec6b = 0xff;
    *(uint8_t*)0x7fff001fec6a = 0xff;
    *(uint8_t*)0x7fff001fec69 = 0xff;
    *(uint64_t*)0x7fff001fec68 = v22681;

    // 0x14131ea9d: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = 0x8e;
    *(uint8_t*)0x7fff001fec96 = 0xc3;
    *(uint8_t*)0x7fff001fec95 = 0x7a;
    *(uint8_t*)0x7fff001fec94 = 0x5f;
    *(uint8_t*)0x7fff001fec93 = 0x8b;
    *(uint8_t*)0x7fff001fec92 = 0x8c;
    *(uint8_t*)0x7fff001fec91 = 0xe6;
    *(uint64_t*)0x7fff001fec90 = v22712;

    // 0x14131eaa7: mov qword ptr [rbp - 0x1a8], r14
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v22722;

    // 0x14131eb4a: mov word ptr [rsi + rcx], dx
    *(uint16_t*)0x7fff001fec30 = 0x72f0;

    // 0x14131eb96: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x92;
    *(uint8_t*)0x7fff001fed32 = 0x65;
    *(uint8_t*)0x7fff001fed31 = 0x72;
    *(uint64_t*)0x7fff001fed30 = v23009;

    // 0x14131ec04: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x92;
    *(uint8_t*)0x7fff001fed1a = 0x65;
    *(uint8_t*)0x7fff001fed19 = 0x72;
    *(uint64_t*)0x7fff001fed18 = v23138;

    // 0x14131ec4d: movdqu xmmword ptr [rsi + rdx], xmm0
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint128_t*)0x7fff001fec30 = 0x8ec37a5f8b8ce6bc;

    // 0x14131ec88: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x8e;
    *(uint8_t*)0x7fff001fed6e = 0xc3;
    *(uint8_t*)0x7fff001fed6d = 0x7a;
    *(uint8_t*)0x7fff001fed6c = 0x5f;
    *(uint8_t*)0x7fff001fed6b = 0x8b;
    *(uint8_t*)0x7fff001fed6a = 0x8c;
    *(uint8_t*)0x7fff001fed69 = 0xe6;
    *(uint64_t*)0x7fff001fed68 = v23276;

    // 0x14131ed02: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fec37 = t1412;
    *(uint8_t*)0x7fff001fec36 = t1413;
    *(uint8_t*)0x7fff001fec35 = t1414;
    *(uint8_t*)0x7fff001fec34 = t1415;
    *(uint8_t*)0x7fff001fec33 = t1416;
    *(uint8_t*)0x7fff001fec32 = t1417;
    *(uint8_t*)0x7fff001fec31 = t1418;
    *(uint64_t*)0x7fff001fec30 = v23401;

    // 0x14131edae: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v23512;

    // 0x14131edd5: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x6b;
    *(uint8_t*)0x7fff001fed26 = 0x38;
    *(uint8_t*)0x7fff001fed25 = 0xf4;
    *(uint8_t*)0x7fff001fed24 = 0x60;
    *(uint8_t*)0x7fff001fed23 = 0x66;
    *(uint8_t*)0x7fff001fed22 = 0x6f;
    *(uint8_t*)0x7fff001fed21 = 0x27;
    *(uint64_t*)0x7fff001fed20 = v23652;

    // 0x14131ede9: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = 0x94;
    *(uint8_t*)0x7fff001fecbe = 0xc7;
    *(uint8_t*)0x7fff001fecbd = 0xb;
    *(uint8_t*)0x7fff001fecbc = 0x9f;
    *(uint8_t*)0x7fff001fecbb = 0x99;
    *(uint8_t*)0x7fff001fecba = 0x90;
    *(uint8_t*)0x7fff001fecb9 = 0xd8;
    *(uint64_t*)0x7fff001fecb8 = v23673;

    // 0x14131ee47: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xff;
    *(uint8_t*)0x7fff001fee06 = 0x14;
    *(uint8_t*)0x7fff001fee05 = 0x36;
    *(uint8_t*)0x7fff001fee04 = 0x59;
    *(uint8_t*)0x7fff001fee03 = 0x90;
    *(uint8_t*)0x7fff001fee02 = 0x29;
    *(uint8_t*)0x7fff001fee01 = 0x6a;
    *(uint64_t*)0x7fff001fee00 = v23784;

    // 0x14131ee89: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x4c;
    *(uint8_t*)0x7fff001fed76 = 0xf5;
    *(uint8_t*)0x7fff001fed75 = 0xd9;
    *(uint8_t*)0x7fff001fed74 = 0x75;
    *(uint8_t*)0x7fff001fed73 = 0x8e;
    *(uint8_t*)0x7fff001fed72 = 0x57;
    *(uint8_t*)0x7fff001fed71 = 0x2d;
    *(uint64_t*)0x7fff001fed70 = v23853;

    // 0x14131eebd: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x39;
    *(uint8_t*)0x7fff001fee0e = 0xce;
    *(uint8_t*)0x7fff001fee0d = 0xd7;
    *(uint8_t*)0x7fff001fee0c = 0xc1;
    *(uint8_t*)0x7fff001fee0b = 0x50;
    *(uint8_t*)0x7fff001fee0a = 0x9c;
    *(uint8_t*)0x7fff001fee09 = 0xbb;
    *(uint64_t*)0x7fff001fee08 = v23915;

    // 0x14131ef00: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v21971;

    // 0x14131ef38: mov dword ptr [rbp - 0x1c], eax
    *(uint8_t*)0x7fff001fee17 = 0xa4;
    *(uint8_t*)0x7fff001fee16 = 0xd2;
    *(uint8_t*)0x7fff001fee15 = 0xef;
    *(uint8_t*)0x7fff001fee14 = 0x5c;
    *(uint32_t*)0x7fff001fee14 = 0xa4d2ef5c;

    // 0x14131ef72: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x88;
    *(uint8_t*)0x7fff001fedf9 = 0x90;
    *(uint64_t*)0x7fff001fedf8 = v24077;

    // 0x14131ef76: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x178;

    // 0x14131ef86: mov qword ptr [r12 + r15], rsi
    *(uint8_t*)0x7fff001fec37 = t1419;
    *(uint8_t*)0x7fff001fec36 = t1420;
    *(uint8_t*)0x7fff001fec35 = t1421;
    *(uint8_t*)0x7fff001fec34 = t1422;
    *(uint8_t*)0x7fff001fec33 = t1423;
    *(uint8_t*)0x7fff001fec32 = t1424;
    *(uint8_t*)0x7fff001fec31 = t1425;
    *(uint64_t*)0x7fff001fec30 = v23993;

    // 0x14131ef9a: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xf0;
    *(uint64_t*)0x7fff001fecc0 = v23648;

    // 0x14131efc5: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1ff9f4bc85809002;

    // 0x14131efe4: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v24209;

    // 0x14131efee: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x95;
    *(uint8_t*)0x7fff001fee26 = 0xe9;
    *(uint8_t*)0x7fff001fee25 = 0x75;
    *(uint8_t*)0x7fff001fee24 = 0x94;
    *(uint8_t*)0x7fff001fee23 = 0x2c;
    *(uint8_t*)0x7fff001fee22 = 0x22;
    *(uint8_t*)0x7fff001fee21 = 0x64;
    *(uint64_t*)0x7fff001fee20 = v24276;

    // 0x14131f06b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xf2;
    *(uint8_t*)0x7fff001fee1e = 0x4a;
    *(uint8_t*)0x7fff001fee1d = 0x6b;
    *(uint8_t*)0x7fff001fee1c = 0x68;
    *(uint8_t*)0x7fff001fee1b = 0xc2;
    *(uint8_t*)0x7fff001fee1a = 0xec;
    *(uint8_t*)0x7fff001fee19 = 0x59;
    *(uint64_t*)0x7fff001fee18 = v24412;
```
