# Devirtualized pseudocode — chain driver_14044ca43

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044ca43` |
| seed | `0x8a21a08e1ce8aa65` |
| insns_emulated | `4000` |
| expected_insns | `1802` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x10b0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1673 |
| raw mem_writes | 5806 |
| stmts after lifting | 3287 |
| constant-only writes before fold | 1758 |
| constant-only writes after fold  | 1758 |
| byte-stores coalesced | 145 |
| stmts killed by DCE | 1127 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.09 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1000
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x10b2
```

## CSE common sub-expressions

```
    t1 = (v3453 * v3055)
    t2 = zext<?>(v3472)
    t3 = zext<?>(v3475)
    t4 = zext<?>(v3483)
    t5 = zext<?>(v3493)
    t6 = (v3455 >> 0x1f)
    t7 = concat(0x0, (((~(v3510) & ~(v3514)) == 1) ? 0x1 : 0x0))
    t8 = zext<?>(v3527)
    t9 = zext<?>(v3547)
   t10 = zext<?>(v3555)
   t11 = zext<?>(v3570)
   t12 = zext<?>(v3579)
   t13 = (v3869 & v3865)
   t14 = (v3867 >> 0x1c)
   t15 = (v3903 & v3865)
   t16 = zext<?>(v4036)
   t17 = (v4087 >> 0x15)
   t18 = zext<?>(v4114)
   t19 = zext<?>(v4117)
   t20 = zext<?>(v4125)
   t21 = zext<?>(v4133)
   t22 = (v4141 >> 0x16)
   t23 = zext<?>(v4157)
   t24 = zext<?>(v4160)
   t25 = zext<?>(v4212)
   t26 = zext<?>(v4236)
   t27 = (v4228 << 0x16)
   t28 = (v4134 | v4244)
   t29 = (v4019 >> 0x2c)
   t30 = concat(0x0, (((~(v4296) & ~(v4300)) == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v4335)
   t32 = (v4347 >> 0x38)
   t33 = (v4488 >> 0x2b)
   t34 = zext<?>(v4582)
   t35 = zext<?>(v4599)
   t36 = (v4616 & v4251)
   t37 = (v4608 << 0x2c)
   t38 = (v4618 | v4625)
   t39 = (v4632 - v4650)
   t40 = (v4662 + v4650)
   t41 = (v5116 - v4666)
   t42 = (v6700 - v6702)
   t43 = (v6847 + v6702)
   t44 = (v6874 - v6853)
   t45 = (v6876 + v6865)
   t46 = (v6495 - v6853)
   t47 = (v6884 - v6902)
   t48 = (v6914 + v6906)
   t49 = (v6902 + v6853)
   t50 = (v7297 ^ v7295)
   t51 = (v7299 * v7295)
   t52 = (v7310 >> 0x3c)
   t53 = (v7319 >> 0x20)
   t54 = (v7321 >> (zext<64>(extract<7:0>(v7312)) & 0x3f))
   t55 = (v7328 ^ v7306)
   t56 = (v7353 * v7295)
   t57 = (v7366 ^ v7364)
   t58 = (v7368 * v7364)
   t59 = (v7379 >> 0x3c)
   t60 = (v7388 >> 0x20)
   t61 = (v7390 >> (zext<64>(extract<7:0>(v7381)) & 0x3f))
   t62 = (v7397 ^ v7375)
   t63 = (v7404 * v7364)
   t64 = (v7360 ^ v7411)
   t65 = (v7422 ^ v7415)
   t66 = (v7433 ^ v7431)
   t67 = (v7435 * v7431)
   t68 = (v7446 >> 0x3c)
   t69 = (v7455 >> 0x20)
   t70 = (v7457 >> (zext<64>(extract<7:0>(v7448)) & 0x3f))
   t71 = (v7464 ^ v7442)
   t72 = (v7471 * v7431)
   t73 = (v7478 ^ v7411)
   t74 = (v7491 ^ v7489)
   t75 = (v7493 * v7489)
   t76 = (v7504 >> 0x3c)
   t77 = (v7513 >> 0x20)
   t78 = (v7515 >> (zext<64>(extract<7:0>(v7506)) & 0x3f))
   t79 = (v7529 ^ v7482)
   t80 = (v7531 | v7424)
   t81 = (v7522 ^ v7500)
   t82 = (v7545 * v7489)
   t83 = (v7552 ^ v7411)
   t84 = (v7563 ^ v7556)
   t85 = (v7565 | v7538)
   t86 = concat(0x0, ((v7688 == 1) ? 0x1 : 0x0))
   t87 = (v7709 ^ v7707)
   t88 = (v7711 * v7707)
   t89 = (v7722 >> 0x3c)
   t90 = (v7731 >> 0x20)
   t91 = (v7733 >> (zext<64>(extract<7:0>(v7724)) & 0x3f))
   t92 = zext<?>(v7760)
   t93 = (v7740 ^ v7718)
   t94 = (v7781 * v7707)
   t95 = (v7796 ^ v7792)
   t96 = (v7798 * v7792)
   t97 = (v7809 >> 0x3c)
   t98 = (v7818 >> 0x20)
   t99 = (v7820 >> (zext<64>(extract<7:0>(v7811)) & 0x3f))
  t100 = (v7788 ^ v7411)
  t101 = (v7827 ^ v7805)
  t102 = (v7854 * v7792)
  t103 = (v7867 ^ v7865)
  t104 = (v7869 * v7865)
  t105 = (v7880 >> 0x3c)
  t106 = (v7889 >> 0x20)
  t107 = (v7891 >> (zext<64>(extract<7:0>(v7882)) & 0x3f))
  t108 = (v7898 ^ v7876)
  t109 = (v7905 * v7865)
  t110 = (v7912 ^ v7861)
  t111 = (v7923 ^ v7916)
  t112 = (v7934 ^ v7932)
  t113 = (v7938 * v7932)
  t114 = (v7949 >> 0x3c)
  t115 = (v7958 >> 0x20)
  t116 = (v7960 >> (zext<64>(extract<7:0>(v7951)) & 0x3f))
  t117 = (v7967 ^ v7945)
  t118 = (v7974 * v7932)
  t119 = (v7981 ^ v7861)
  t120 = (v7992 ^ v7985)
  t121 = (v8009 + v7841)
  t122 = (v8011 + v8001)
  t123 = (v8019 * v7768)
  t124 = (v8001 - v8027)
  t125 = (v8052 + v8044)
  t126 = (v7994 | v7925)
  t127 = concat(extract<63:8>(v7925), ((v8084 == 1) ? 0x1 : 0x0))
  t128 = concat(extract<63:8>(v7925), 0x0)
  t129 = (v8097 ^ v8095)
  t130 = (v8099 * v8095)
  t131 = (v8110 >> 0x3c)
  t132 = (v8119 >> 0x20)
  t133 = (v8121 >> (zext<64>(extract<7:0>(v8112)) & 0x3f))
  t134 = (v8128 ^ v8106)
  t135 = (v8135 * v8095)
  t136 = (v8142 ^ v7861)
  t137 = concat(0x0, ((v8168 == 1) ? 0x1 : 0x0))
  t138 = (v8174 ^ v8172)
  t139 = (v8176 * v8172)
  t140 = (v8187 >> 0x3c)
  t141 = (v8196 >> 0x20)
  t142 = (v8198 >> (zext<64>(extract<7:0>(v8189)) & 0x3f))
  t143 = (v8205 ^ v8183)
  t144 = (v8232 * v8172)
  t145 = (v8239 ^ v7861)
  t146 = (v8044 + v8243)
  t147 = (v8271 + v8263)
  t148 = (v8339 + v8289)
  t149 = (v8044 + v8703)
  t150 = (v8753 + v8745)
  t151 = (v8791 + v8027)
  t152 = (v8937 * v8939)
  t153 = (v8941 + v8933)
  t154 = (v8927 + v8955)
  t155 = (v8933 - v8955)
  t156 = (v8988 + v8967)
  t157 = (v8967 + v8939)
  t158 = (v9010 - v9006)
  t159 = (v9020 * v7761)
  t160 = (v9035 + v8967)
  t161 = (v9043 - v9006)
  t162 = (v9051 - v9022)
  t163 = (v9067 + v9059)
  t164 = (v8959 + v9006)
  t165 = (v9077 + v9091)
  t166 = (v9012 - v9091)
  t167 = (v9135 * v8939)
  t168 = (v9128 + v8967)
  t169 = (v9137 + v8967)
  t170 = (v9141 - v9006)
  t171 = (v9149 - v9006)
  t172 = (v9157 - v9022)
  t173 = (v9165 - v9022)
  t174 = (v9282 * v9284)
  t175 = (v9296 * v9292)
  t176 = (v9298 + v9286)
  t177 = (v9310 * v9292)
  t178 = (v9318 * v9316)
  t179 = (v9326 + v9320)
  t180 = (v9341 + v9333)
  t181 = (v9320 + v2907)
  t182 = (v9359 * v9284)
  t183 = (v9370 * v9284)
  t184 = (v9343 + v9312)
  t185 = (v9312 - v9384)
  t186 = (v9366 + v9390)
  t187 = (v9351 + v9390)
  t188 = (v9372 + v9390)
  t189 = (v9384 + v9302)
  t190 = (v9398 * v9439)
  t191 = (v9406 - v9446)
  t192 = (v9414 - v9446)
  t193 = (v9422 + v9446)
  t194 = (v9667 * v9669)
  t195 = (v9669 + v9659)
  t196 = (v9671 + v9659)
  t197 = (v9675 - v9705)
  t198 = (v9683 - v9705)
  t199 = (v9733 | v9388)
  t200 = (v9709 * v9739)
  t201 = (v9717 - v9757)
  t202 = (v9725 + v9757)
  t203 = (v9824 * v9828)
  t204 = (v9836 * v9822)
  t205 = (v9830 * v9858)
  t206 = (v9875 * v9822)
  t207 = (v9822 * v9858)
  t208 = (v9877 + v9832)
  t209 = (v9832 - v9931)
  t210 = (v9935 + v9881)
  t211 = zext<?>(v9957)
  t212 = zext<?>(v9965)
  t213 = zext<?>(v9970)
  t214 = (v9735 * v9943)
  t215 = zext<?>(v10005)
  t216 = zext<?>(v10013)
  t217 = (v10023 >> 0x1f)
  t218 = zext<?>(v10050)
  t219 = zext<?>(v10053)
  t220 = concat(0x0, (((~(v10070) & ~(v10074)) == 1) ? 0x1 : 0x0))
  t221 = concat(0x0, (((~(v10087) & ~(v10091)) == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v10095)
  t223 = zext<?>(v10106)
  t224 = zext<?>(v10114)
  t225 = zext<?>(v10123)
  t226 = zext<?>(v10132)
  t227 = (v10124 << 0x1f)
  t228 = (v10014 | v10140)
  t229 = (v9955 >> 0x3e)
  t230 = concat(0x0, (0x1 | extract<7:0>(v10154)))
  t231 = concat(0x40f8f1, (((~(v10179) & ~(v10183)) == 1) ? 0x1 : 0x0))
  t232 = zext<?>(v10187)
  t233 = concat(extract<63:8>(v10188), ((v10201 == 1) ? 0x1 : 0x0))
  t234 = concat(0x0, ((((~(v10070) & ~(v10074)) == 1) ? 0x1 : 0x0) & ((v10201 == 1) ? 0x1 : 0x0)))
  t235 = concat(0x0, (((((~(v10070) & ~(v10074)) == 1) ? 0x1 : 0x0) & ((v10201 == 1) ? 0x1 : 0x0)) | (((~(v10179) & ~(v10183)) == 1) ? 0x1 : 0x0)))
  t236 = concat(extract<63:8>(v10107), (((~(v10221) & ~(v10225)) == 1) ? 0x1 : 0x0))
  t237 = zext<?>(v10229)
  t238 = zext<?>(v10238)
  t239 = concat(extract<63:8>(v10239), ((v10252 == 1) ? 0x1 : 0x0))
  t240 = concat(0x0, (0x1 + extract<7:0>(v10154)))
  t241 = concat(0x0, ((0x1 + extract<7:0>(v10154)) + (((((~(v10070) & ~(v10074)) == 1) ? 0x1 : 0x0) & ((v10201 == 1) ? 0x1 : 0x0)) | (((~(v10179) & ~(v10183)) == 1) ? 0x1 : 0x0))))
  t242 = concat(0x0, ((((~(v10087) & ~(v10091)) == 1) ? 0x1 : 0x0) & ((v10252 == 1) ? 0x1 : 0x0)))
  t243 = concat(0x0, (((((~(v10087) & ~(v10091)) == 1) ? 0x1 : 0x0) & ((v10252 == 1) ? 0x1 : 0x0)) | (((~(v10221) & ~(v10225)) == 1) ? 0x1 : 0x0)))
  t244 = concat(0x0, ((((((~(v10087) & ~(v10091)) == 1) ? 0x1 : 0x0) & ((v10252 == 1) ? 0x1 : 0x0)) | (((~(v10221) & ~(v10225)) == 1) ? 0x1 : 0x0)) + (0x1 | extract<7:0>(v10154))))
  t245 = concat(0x0, (((0x1 + extract<7:0>(v10154)) + (((((~(v10070) & ~(v10074)) == 1) ? 0x1 : 0x0) & ((v10201 == 1) ? 0x1 : 0x0)) | (((~(v10179) & ~(v10183)) == 1) ? 0x1 : 0x0))) - ((((((~(v10087) & ~(v10091)) == 1) ? 0x1 : 0x0) & ((v10252 == 1) ? 0x1 : 0x0)) | (((~(v10221) & ~(v10225)) == 1) ? 0x1 : 0x0)) + (0x1 | extract<7:0>(v10154)))))
  t246 = (v10302 & v10147)
  t247 = zext<?>(v10312)
  t248 = (v10313 << 0x3e)
  t249 = (v10304 + v10315)
  t250 = (v9905 - v9931)
  t251 = (v10330 + v10322)
  t252 = (v10346 + v9843)
  t253 = (v10348 + v9931)
  t254 = (v10338 - v10364)
  t255 = (v9943 - v10364)
  t256 = (v10356 + v10364)
  t257 = (v10454 + v10476)
  t258 = (v10432 + v10480)
  t259 = (v10444 - v10480)
  t260 = (v10506 * v7761)
  t261 = (v10476 + v10508)
  t262 = (v10520 - v10512)
  t263 = (v10490 + v10542)
  t264 = (v10498 - v10542)
  t265 = sext<?>(v3555)
  t266 = (v10562 - v10488)
  t267 = (v10570 - v10508)
  t268 = (v10678 | v9739)
  t269 = zext<?>(v10703)
  t270 = zext<?>(v10713)
  t271 = concat(extract<63:8>(v10704), (extract<7:0>(v10703) | extract<7:0>((v10711 + v10711))))
  t272 = zext<?>(v10724)
  t273 = zext<?>(v10727)
  t274 = zext<?>(v10735)
  t275 = zext<?>(v10743)
  t276 = zext<?>(v10748)
  t277 = zext<?>(v10756)
  t278 = zext<?>(v10770)
  t279 = zext<?>(v10778)
  t280 = zext<?>(v10788)
  t281 = zext<?>(v10796)
  t282 = zext<?>(v10806)
  t283 = (v10814 - v10671)
  t284 = (v10816 + v10824)
  t285 = (v10694 * v10826)
  t286 = zext<?>(v10838)
  t287 = zext<?>(v10846)
  t288 = zext<?>(v10854)
  t289 = zext<?>(v10862)
  t290 = zext<?>(v10865)
  t291 = zext<?>(v10881)
  t292 = zext<?>(v10892)
  t293 = zext<?>(v10900)
  t294 = zext<?>(v10903)
  t295 = zext<?>(v10912)
  t296 = zext<?>(v10920)
  t297 = concat(0x0, ((v10937 == 1) ? 0x1 : 0x0))
  t298 = zext<?>(v10947)
  t299 = concat(extract<63:8>(v10955), (extract<7:0>(v3527) & 0x1))
  t300 = concat(extract<63:8>(v10955), -((extract<7:0>(v3527) & 0x1)))
  t301 = zext<?>(v10973)
  t302 = zext<?>(v10976)
  t303 = zext<?>(v10984)
  t304 = concat(0x0, (((~(v11001) & ~(v11005)) == 1) ? 0x1 : 0x0))
  t305 = zext<?>(v11097)
  t306 = zext<?>(v11100)
  t307 = zext<?>(v11111)
  t308 = zext<?>(v11119)
  t309 = zext<?>(v11128)
  t310 = (v11137 << 0x1f)
  t311 = (v10921 | v11139)
  t312 = concat(extract<63:8>(v11101), (extract<7:0>(v11100) >> 0x2))
  t313 = concat(extract<63:8>(v11129), ((v11165 == 1) ? 0x1 : 0x0))
  t314 = concat(0x0, (((v10937 == 1) ? 0x1 : 0x0) & ((v11165 == 1) ? 0x1 : 0x0)))
  t315 = concat(0x0, ((((v10937 == 1) ? 0x1 : 0x0) & ((v11165 == 1) ? 0x1 : 0x0)) + (extract<7:0>(v11100) >> 0x2)))
  t316 = (v11184 & v11146)
  t317 = zext<?>(v11194)
  t318 = (v11195 << 0x3e)
  t319 = (v11197 + v10824)
  t320 = (v10671 + v10834)
  t321 = (v11186 - v11212)
  t322 = (v11204 + v11220)
  t323 = (v10826 - v10834)
  t324 = (v11266 + v11258)
  t325 = (v11347 * v11349)
  t326 = (v11349 + v11339)
  t327 = (v11351 + v11339)
  t328 = (v11355 * v11371)
  t329 = (v11325 + v11373)
  t330 = (v11363 - v11373)
  t331 = (v11466 + v11458)
  t332 = (v11468 * v11371)
  t333 = (v11458 + v3455)
  t334 = (v11480 - v11476)
  t335 = (v11476 + v11438)
  t336 = (v11527 * v11529)
  t337 = (v11531 - v11535)
  t338 = (v11537 + v11545)
  t339 = (v11535 + v11555)
  t340 = (v11567 - v11559)
  t341 = (v11577 + v11569)
  t342 = (v11587 & 0xffffffffffffff00)
  t343 = (v11589 + v5029)
  t344 = (v11610 * v11529)
  t345 = (v11529 - v11559)
  t346 = (v11616 - v11606)
  t347 = (v11624 + v11545)
  t348 = (v11545 - v11559)
  t349 = (v11596 + v11640)
  t350 = (v11640 - v11606)
  t351 = (v11664 + v11656)
  t352 = (v11612 + v11656)
  t353 = (v11555 + v3158)
  t354 = (v11648 - v11606)
  t355 = (v11682 + v11606)
  t356 = (v11706 * v11708)
  t357 = (v11690 - v11710)
  t358 = (v11632 - v11710)
  t359 = (v11730 - v11710)
  t360 = (v11674 - v11710)
  t361 = (v11698 + v11710)
  t362 = (v11869 + v7834)
  t363 = (v11871 + v11881)
  t364 = (v11885 * v11708)
  t365 = (v11881 - v11893)
  t366 = (v11905 - v11907)
  t367 = (v11917 + v11909)
  t368 = (v11897 + v8703)
  t369 = (v11947 + v11939)
  t370 = (v11963 + v11893)
  t371 = (v11987 + v11979)
  t372 = (v12022 + v8243)
  t373 = (v12095 * v11708)
  t374 = (v12087 - v12103)
  t375 = (v12115 + v12107)
  t376 = (v12137 + v12129)
  t377 = (v12159 + v12151)
  t378 = (v12183 + v12181)
  t379 = (v12205 + v12103)
  t380 = (v12253 + v12245)
  t381 = (v12255 + v8827)
  t382 = extract<63:56>(v2048)
  t383 = extract<55:48>(v2048)
  t384 = extract<47:40>(v2048)
  t385 = extract<39:32>(v2048)
  t386 = extract<31:24>(v2048)
  t387 = extract<23:16>(v2048)
  t388 = extract<15:8>(v2048)
  t389 = extract<63:56>(v2050)
  t390 = extract<55:48>(v2050)
  t391 = extract<47:40>(v2050)
  t392 = extract<39:32>(v2050)
  t393 = extract<31:24>(v2050)
  t394 = extract<23:16>(v2050)
  t395 = extract<15:8>(v2050)
  t396 = extract<63:56>(v2054)
  t397 = extract<55:48>(v2054)
  t398 = extract<47:40>(v2054)
  t399 = extract<39:32>(v2054)
  t400 = extract<31:24>(v2054)
  t401 = extract<23:16>(v2054)
  t402 = extract<15:8>(v2054)
  t403 = extract<63:56>(v2058)
  t404 = extract<55:48>(v2058)
  t405 = extract<47:40>(v2058)
  t406 = extract<39:32>(v2058)
  t407 = extract<31:24>(v2058)
  t408 = extract<23:16>(v2058)
  t409 = extract<15:8>(v2058)
  t410 = extract<63:56>(v2056)
  t411 = extract<55:48>(v2056)
  t412 = extract<47:40>(v2056)
  t413 = extract<39:32>(v2056)
  t414 = extract<31:24>(v2056)
  t415 = extract<23:16>(v2056)
  t416 = extract<15:8>(v2056)
  t417 = extract<63:56>(v2051)
  t418 = extract<55:48>(v2051)
  t419 = extract<47:40>(v2051)
  t420 = extract<39:32>(v2051)
  t421 = extract<31:24>(v2051)
  t422 = extract<23:16>(v2051)
  t423 = extract<15:8>(v2051)
  t424 = extract<63:56>(v2053)
  t425 = extract<55:48>(v2053)
  t426 = extract<47:40>(v2053)
  t427 = extract<39:32>(v2053)
  t428 = extract<31:24>(v2053)
  t429 = extract<23:16>(v2053)
  t430 = extract<15:8>(v2053)
  t431 = extract<63:56>(v2055)
  t432 = extract<55:48>(v2055)
  t433 = extract<47:40>(v2055)
  t434 = extract<39:32>(v2055)
  t435 = extract<31:24>(v2055)
  t436 = extract<23:16>(v2055)
  t437 = extract<15:8>(v2055)
  t438 = extract<63:56>(v2057)
  t439 = extract<55:48>(v2057)
  t440 = extract<47:40>(v2057)
  t441 = extract<39:32>(v2057)
  t442 = extract<31:24>(v2057)
  t443 = extract<23:16>(v2057)
  t444 = extract<15:8>(v2057)
  t445 = extract<63:56>(v2403)
  t446 = extract<55:48>(v2403)
  t447 = extract<47:40>(v2403)
  t448 = extract<39:32>(v2403)
  t449 = extract<31:24>(v2403)
  t450 = extract<23:16>(v2403)
  t451 = extract<15:8>(v2403)
  t452 = extract<63:56>(v2059)
  t453 = extract<55:48>(v2059)
  t454 = extract<47:40>(v2059)
  t455 = extract<39:32>(v2059)
  t456 = extract<31:24>(v2059)
  t457 = extract<23:16>(v2059)
  t458 = extract<15:8>(v2059)
  t459 = extract<63:56>(v2049)
  t460 = extract<55:48>(v2049)
  t461 = extract<47:40>(v2049)
  t462 = extract<39:32>(v2049)
  t463 = extract<31:24>(v2049)
  t464 = extract<23:16>(v2049)
  t465 = extract<15:8>(v2049)
  t466 = extract<63:56>(v2805)
  t467 = extract<55:48>(v2805)
  t468 = extract<47:40>(v2805)
  t469 = extract<39:32>(v2805)
  t470 = extract<31:24>(v2805)
  t471 = extract<23:16>(v2805)
  t472 = extract<15:8>(v2805)
  t473 = extract<63:56>(v2818)
  t474 = extract<55:48>(v2818)
  t475 = extract<47:40>(v2818)
  t476 = extract<39:32>(v2818)
  t477 = extract<31:24>(v2818)
  t478 = extract<23:16>(v2818)
  t479 = extract<15:8>(v2818)
  t480 = extract<63:56>(v2951)
  t481 = extract<55:48>(v2951)
  t482 = extract<47:40>(v2951)
  t483 = extract<39:32>(v2951)
  t484 = extract<31:24>(v2951)
  t485 = extract<23:16>(v2951)
  t486 = extract<15:8>(v2951)
  t487 = extract<63:56>(v2964)
  t488 = extract<55:48>(v2964)
  t489 = extract<47:40>(v2964)
  t490 = extract<39:32>(v2964)
  t491 = extract<31:24>(v2964)
  t492 = extract<23:16>(v2964)
  t493 = extract<15:8>(v2964)
  t494 = extract<63:56>(v2990)
  t495 = extract<55:48>(v2990)
  t496 = extract<47:40>(v2990)
  t497 = extract<39:32>(v2990)
  t498 = extract<31:24>(v2990)
  t499 = extract<23:16>(v2990)
  t500 = extract<15:8>(v2990)
  t501 = extract<63:56>(v3016)
  t502 = extract<55:48>(v3016)
  t503 = extract<47:40>(v3016)
  t504 = extract<39:32>(v3016)
  t505 = extract<31:24>(v3016)
  t506 = extract<23:16>(v3016)
  t507 = extract<15:8>(v3016)
  t508 = extract<63:56>(v3029)
  t509 = extract<55:48>(v3029)
  t510 = extract<47:40>(v3029)
  t511 = extract<39:32>(v3029)
  t512 = extract<31:24>(v3029)
  t513 = extract<23:16>(v3029)
  t514 = extract<15:8>(v3029)
  t515 = extract<63:56>(v3042)
  t516 = extract<55:48>(v3042)
  t517 = extract<47:40>(v3042)
  t518 = extract<39:32>(v3042)
  t519 = extract<31:24>(v3042)
  t520 = extract<23:16>(v3042)
  t521 = extract<15:8>(v3042)
  t522 = extract<63:56>(v3055)
  t523 = extract<55:48>(v3055)
  t524 = extract<47:40>(v3055)
  t525 = extract<39:32>(v3055)
  t526 = extract<31:24>(v3055)
  t527 = extract<23:16>(v3055)
  t528 = extract<15:8>(v3055)
  t529 = extract<63:56>(v3068)
  t530 = extract<55:48>(v3068)
  t531 = extract<47:40>(v3068)
  t532 = extract<39:32>(v3068)
  t533 = extract<31:24>(v3068)
  t534 = extract<23:16>(v3068)
  t535 = extract<15:8>(v3068)
  t536 = extract<63:56>(v3455)
  t537 = extract<55:48>(v3455)
  t538 = extract<47:40>(v3455)
  t539 = extract<39:32>(v3455)
  t540 = extract<31:24>(v3455)
  t541 = extract<23:16>(v3455)
  t542 = extract<15:8>(v3455)
  t543 = extract<31:0>(v3455)
  t544 = (v3472 & 0x7fffffff)
  t545 = extract<31:0>((0x1 + v3455))
  t546 = extract<31:24>((0x1 + v3455))
  t547 = extract<23:16>((0x1 + v3455))
  t548 = extract<15:8>((0x1 + v3455))
  t549 = extract<7:0>((0x1 + v3455))
  t550 = (v3483 & 0x7fffffff)
  t551 = (v3475 - v3493)
  t552 = extract<31:24>(v3493)
  t553 = extract<23:16>(v3493)
  t554 = extract<15:8>(v3493)
  t555 = extract<7:0>(v3493)
  t556 = (extract<31:0>(v3525) + extract<31:0>(v3501))
  t557 = extract<63:56>(v3528)
  t558 = extract<55:48>(v3528)
  t559 = extract<47:40>(v3528)
  t560 = extract<39:32>(v3528)
  t561 = extract<31:24>(v3527)
  t562 = extract<23:16>(v3527)
  t563 = extract<15:8>(v3527)
  t564 = (v3527 << 0x1f)
  t565 = (v3547 | v3493)
  t566 = extract<31:24>(v3555)
  t567 = extract<23:16>(v3555)
  t568 = extract<15:8>(v3555)
  t569 = extract<7:0>(v3555)
  t570 = (v3555 - 0xc0acd631)
  t571 = (v3570 + 0xc0acd62d)
  t572 = extract<63:56>(v3871)
  t573 = extract<55:48>(v3871)
  t574 = extract<47:40>(v3871)
  t575 = extract<39:32>(v3871)
  t576 = extract<31:24>(v3871)
  t577 = extract<23:16>(v3871)
  t578 = extract<15:8>(v3871)
  t579 = extract<31:0>(v4019)
  t580 = (v4114 & 0x3fffff)
  t581 = (v4036 & 0x3fffff)
  t582 = extract<31:0>(v4143)
  t583 = (extract<31:0>(v4143) & 0x3fffff)
  t584 = (v4157 & 0x3fffff)
  t585 = (0x3fffff & v4157)
  t586 = extract<63:56>(v4251)
  t587 = extract<55:48>(v4251)
  t588 = extract<47:40>(v4251)
  t589 = extract<39:32>(v4251)
  t590 = extract<31:24>(v4251)
  t591 = extract<23:16>(v4251)
  t592 = extract<15:8>(v4251)
  t593 = extract<63:56>(v4269)
  t594 = extract<55:48>(v4269)
  t595 = extract<47:40>(v4269)
  t596 = extract<39:32>(v4269)
  t597 = extract<31:24>(v4269)
  t598 = extract<23:16>(v4269)
  t599 = extract<15:8>(v4269)
  t600 = (v4160 - v4212)
  t601 = extract<31:0>(v4302)
  t602 = extract<31:0>(v4269)
  t603 = (v4582 + v4335)
  t604 = extract<63:56>(v4632)
  t605 = extract<55:48>(v4632)
  t606 = extract<47:40>(v4632)
  t607 = extract<39:32>(v4632)
  t608 = extract<31:24>(v4632)
  t609 = extract<23:16>(v4632)
  t610 = extract<15:8>(v4632)
  t611 = extract<63:56>(v5130)
  t612 = extract<55:48>(v5130)
  t613 = extract<47:40>(v5130)
  t614 = extract<39:32>(v5130)
  t615 = extract<31:24>(v5130)
  t616 = extract<23:16>(v5130)
  t617 = extract<15:8>(v5130)
  t618 = (extract<31:0>(v7705) & 0x1)
  t619 = extract<63:56>(v7761)
  t620 = extract<55:48>(v7761)
  t621 = extract<47:40>(v7761)
  t622 = extract<39:32>(v7761)
  t623 = extract<31:24>(v7760)
  t624 = extract<23:16>(v7760)
  t625 = extract<15:8>(v7760)
  t626 = extract<63:56>(v7834)
  t627 = extract<55:48>(v7834)
  t628 = extract<47:40>(v7834)
  t629 = extract<39:32>(v7834)
  t630 = extract<31:24>(v7834)
  t631 = extract<23:16>(v7834)
  t632 = extract<15:8>(v7834)
  t633 = (v8146 - v8153)
  t634 = extract<63:56>(v8243)
  t635 = extract<55:48>(v8243)
  t636 = extract<47:40>(v8243)
  t637 = extract<39:32>(v8243)
  t638 = extract<31:24>(v8243)
  t639 = extract<23:16>(v8243)
  t640 = extract<15:8>(v8243)
  t641 = extract<63:56>(v8827)
  t642 = extract<55:48>(v8827)
  t643 = extract<47:40>(v8827)
  t644 = extract<39:32>(v8827)
  t645 = extract<31:24>(v8827)
  t646 = extract<23:16>(v8827)
  t647 = extract<15:8>(v8827)
  t648 = extract<63:56>(v9263)
  t649 = extract<55:48>(v9263)
  t650 = extract<47:40>(v9263)
  t651 = extract<39:32>(v9263)
  t652 = extract<31:24>(v9263)
  t653 = extract<23:16>(v9263)
  t654 = extract<15:8>(v9263)
  t655 = extract<63:56>(v9500)
  t656 = extract<55:48>(v9500)
  t657 = extract<47:40>(v9500)
  t658 = extract<39:32>(v9500)
  t659 = extract<31:24>(v9500)
  t660 = extract<23:16>(v9500)
  t661 = extract<15:8>(v9500)
  t662 = extract<63:56>(v9739)
  t663 = extract<55:48>(v9739)
  t664 = extract<47:40>(v9739)
  t665 = extract<39:32>(v9739)
  t666 = extract<31:24>(v9739)
  t667 = extract<23:16>(v9739)
  t668 = extract<15:8>(v9739)
  t669 = extract<63:56>(v9801)
  t670 = extract<55:48>(v9801)
  t671 = extract<47:40>(v9801)
  t672 = extract<39:32>(v9801)
  t673 = extract<31:24>(v9801)
  t674 = extract<23:16>(v9801)
  t675 = extract<15:8>(v9801)
  t676 = extract<63:56>(v9843)
  t677 = extract<55:48>(v9843)
  t678 = extract<47:40>(v9843)
  t679 = extract<39:32>(v9843)
  t680 = extract<31:24>(v9843)
  t681 = extract<23:16>(v9843)
  t682 = extract<15:8>(v9843)
  t683 = extract<63:56>(v9860)
  t684 = extract<55:48>(v9860)
  t685 = extract<47:40>(v9860)
  t686 = extract<39:32>(v9860)
  t687 = extract<31:24>(v9860)
  t688 = extract<23:16>(v9860)
  t689 = extract<15:8>(v9860)
  t690 = (0xee5de5c6 | extract<31:0>(v9955))
  t691 = extract<31:0>((v9584 + v9955))
  t692 = (v9965 - v9957)
  t693 = extract<63:56>(v9979)
  t694 = extract<55:48>(v9979)
  t695 = extract<47:40>(v9979)
  t696 = extract<39:32>(v9979)
  t697 = extract<31:24>(v9979)
  t698 = extract<23:16>(v9979)
  t699 = extract<15:8>(v9979)
  t700 = (v9965 & 0x7fffffff)
  t701 = (v9970 & 0x7fffffff)
  t702 = extract<31:0>((v10034 + v10025))
  t703 = (0xc0f8f18d | extract<31:0>(v10025))
  t704 = (0x6e5de5c6 - v10005)
  t705 = (v10013 - v10005)
  t706 = (v10050 + extract<31:0>(v10076))
  t707 = (v10095 & 0x7fffffff)
  t708 = (v10095 - v10053)
  t709 = (v10114 - extract<31:0>(v10093))
  t710 = (0x7fffffff & v10123)
  t711 = (0x40f8f18d - v10106)
  t712 = (extract<31:0>(v10025) + extract<31:0>(v10076))
  t713 = (v10187 & 0x7fffffff)
  t714 = (v10132 - v10106)
  t715 = (v10053 + extract<31:0>(v10093))
  t716 = -(v10229)
  t717 = (v10238 & 0x7fffffff)
  t718 = (((0x1 + extract<7:0>(v10154)) + (((((~(v10070) & ~(v10074)) == 1) ? 0x1 : 0x0) & ((v10201 == 1) ? 0x1 : 0x0)) | (((~(v10179) & ~(v10183)) == 1) ? 0x1 : 0x0))) - ((((((~(v10087) & ~(v10091)) == 1) ? 0x1 : 0x0) & ((v10252 == 1) ? 0x1 : 0x0)) | (((~(v10221) & ~(v10225)) == 1) ? 0x1 : 0x0)) + (0x1 | extract<7:0>(v10154))))
  t719 = zext<?>(v10311)
  t720 = extract<63:56>(v10650)
  t721 = extract<55:48>(v10650)
  t722 = extract<47:40>(v10650)
  t723 = extract<39:32>(v10650)
  t724 = extract<31:24>(v10650)
  t725 = extract<23:16>(v10650)
  t726 = extract<15:8>(v10650)
  t727 = (v3493 >> 0x1e)
  t728 = extract<31:0>((v10711 + v10711))
  t729 = (extract<7:0>(v10703) | extract<7:0>((v10711 + v10711)))
  t730 = zext<?>(v10723)
  t731 = (v10724 << 0x1e)
  t732 = (v10727 >>a 0x1e)
  t733 = extract<31:0>((v10736 * 0x8))
  t734 = (v10743 & 0x3fff8)
  t735 = (v10735 & 0x3fff8)
  t736 = (v3483 >> 0x1b)
  t737 = (v10770 & 0x7)
  t738 = (v10756 << 0xf)
  t739 = (v10788 | v10748)
  t740 = (v10796 | v10778)
  t741 = (v3483 & 0x7fff)
  t742 = (v10838 << 0x3)
  t743 = (v3483 & 0x7ff8000)
  t744 = extract<31:0>((v10847 + (v10855 * 0x8)))
  t745 = (v10796 & 0x3ffffff8)
  t746 = (v10862 - v10846)
  t747 = (v10806 + zext<?>(v10875))
  t748 = (v10881 << 0x1e)
  t749 = extract<31:0>((v10893 + v10863))
  t750 = (v10900 + 0xc)
  t751 = (v10881 & 0x3fffffff)
  t752 = (v10903 & 0x7ffffffc)
  t753 = (v10920 - 0xc)
  t754 = (v10912 >> 0x1)
  t755 = -((extract<7:0>(v3527) & 0x1))
  t756 = zext<?>(v10972)
  t757 = (v10973 & 0xf)
  t758 = (v10756 >> 0xf)
  t759 = (v10748 - v10865)
  t760 = (v10912 - v10865)
  t761 = extract<63:56>(v11019)
  t762 = extract<55:48>(v11019)
  t763 = extract<47:40>(v11019)
  t764 = extract<39:32>(v11019)
  t765 = extract<31:24>(v11019)
  t766 = extract<23:16>(v11019)
  t767 = extract<15:8>(v11019)
  t768 = extract<63:56>(v11032)
  t769 = extract<55:48>(v11032)
  t770 = extract<47:40>(v11032)
  t771 = extract<39:32>(v11032)
  t772 = extract<31:24>(v11032)
  t773 = extract<23:16>(v11032)
  t774 = extract<15:8>(v11032)
  t775 = extract<63:56>(v11045)
  t776 = extract<55:48>(v11045)
  t777 = extract<47:40>(v11045)
  t778 = extract<39:32>(v11045)
  t779 = extract<31:24>(v11045)
  t780 = extract<23:16>(v11045)
  t781 = extract<15:8>(v11045)
  t782 = extract<63:56>(v11058)
  t783 = extract<55:48>(v11058)
  t784 = extract<47:40>(v11058)
  t785 = extract<39:32>(v11058)
  t786 = extract<31:24>(v11058)
  t787 = extract<23:16>(v11058)
  t788 = extract<15:8>(v11058)
  t789 = extract<63:56>(v10426)
  t790 = extract<55:48>(v10426)
  t791 = extract<47:40>(v10426)
  t792 = extract<39:32>(v10426)
  t793 = extract<31:24>(v10426)
  t794 = extract<23:16>(v10426)
  t795 = extract<15:8>(v10426)
  t796 = extract<63:56>(v11082)
  t797 = extract<55:48>(v11082)
  t798 = extract<47:40>(v11082)
  t799 = extract<39:32>(v11082)
  t800 = extract<31:24>(v11082)
  t801 = extract<23:16>(v11082)
  t802 = extract<15:8>(v11082)
  t803 = extract<31:0>((v10985 + (v10977 * 0x8)))
  t804 = ((extract<31:0>(v11007) + v11097) + zext<?>(v11011))
  t805 = (v11100 << 0x1d)
  t806 = (v11111 + v10947)
  t807 = (v11119 + extract<31:0>(v10943))
  t808 = (v11128 & 0x7fffffff)
  t809 = ((((v10937 == 1) ? 0x1 : 0x0) & ((v11165 == 1) ? 0x1 : 0x0)) + (extract<7:0>(v11100) >> 0x2))
  t810 = zext<?>(v11193)
  t811 = extract<63:56>(v11280)
  t812 = extract<55:48>(v11280)
  t813 = extract<47:40>(v11280)
  t814 = extract<39:32>(v11280)
  t815 = extract<31:24>(v11280)
  t816 = extract<23:16>(v11280)
  t817 = extract<15:8>(v11280)
  t818 = extract<63:56>(v11399)
  t819 = extract<55:48>(v11399)
  t820 = extract<47:40>(v11399)
  t821 = extract<39:32>(v11399)
  t822 = extract<31:24>(v11399)
  t823 = extract<23:16>(v11399)
  t824 = extract<15:8>(v11399)
  t825 = extract<63:56>(v11508)
  t826 = extract<55:48>(v11508)
  t827 = extract<47:40>(v11508)
  t828 = extract<39:32>(v11508)
  t829 = extract<31:24>(v11508)
  t830 = extract<23:16>(v11508)
  t831 = extract<15:8>(v11508)
  t832 = extract<63:56>(v11850)
  t833 = extract<55:48>(v11850)
  t834 = extract<47:40>(v11850)
  t835 = extract<39:32>(v11850)
  t836 = extract<31:24>(v11850)
  t837 = extract<23:16>(v11850)
  t838 = extract<15:8>(v11850)
  t839 = extract<63:56>(v12001)
  t840 = extract<55:48>(v12001)
  t841 = extract<47:40>(v12001)
  t842 = extract<39:32>(v12001)
  t843 = extract<31:24>(v12001)
  t844 = extract<23:16>(v12001)
  t845 = extract<15:8>(v12001)
  t846 = extract<63:56>(v12030)
  t847 = extract<55:48>(v12030)
  t848 = extract<47:40>(v12030)
  t849 = extract<39:32>(v12030)
  t850 = extract<31:24>(v12030)
  t851 = extract<23:16>(v12030)
  t852 = extract<15:8>(v12030)
  t853 = extract<7:0>(v12329)
  t854 = (0x2 * extract<7:0>(v12329))
  t855 = (0x3 * extract<7:0>(v12329))
  t856 = (0x4 * extract<7:0>(v12329))
  t857 = (0x5 * extract<7:0>(v12329))
  t858 = (0x6 * extract<7:0>(v12329))
  t859 = (0x7 * extract<7:0>(v12329))
  t860 = (0x8 * extract<7:0>(v12329))
  t861 = (0x9 * extract<7:0>(v12329))
  t862 = (0xa * extract<7:0>(v12329))
  t863 = (0xb * extract<7:0>(v12329))
  t864 = (0xc * extract<7:0>(v12329))
  t865 = (0xd * extract<7:0>(v12329))
  t866 = (0xe * extract<7:0>(v12329))
  t867 = (0xf * extract<7:0>(v12329))
  t868 = (0x10 * extract<7:0>(v12329))
  t869 = (0x11 * extract<7:0>(v12329))
  t870 = (0x12 * extract<7:0>(v12329))
  t871 = (0x13 * extract<7:0>(v12329))
  t872 = (0x14 * extract<7:0>(v12329))
  t873 = (0x15 * extract<7:0>(v12329))
  t874 = (0x16 * extract<7:0>(v12329))
  t875 = (0x17 * extract<7:0>(v12329))
  t876 = (0x18 * extract<7:0>(v12329))
  t877 = (0x19 * extract<7:0>(v12329))
  t878 = (0x1a * extract<7:0>(v12329))
  t879 = (0x1b * extract<7:0>(v12329))
  t880 = (0x1c * extract<7:0>(v12329))
  t881 = (0x1d * extract<7:0>(v12329))
  t882 = (0x1e * extract<7:0>(v12329))
  t883 = (0x1f * extract<7:0>(v12329))
  t884 = (0x20 * extract<7:0>(v12329))
  t885 = (0x21 * extract<7:0>(v12329))
  t886 = (0x22 * extract<7:0>(v12329))
  t887 = (0x23 * extract<7:0>(v12329))
  t888 = (0x24 * extract<7:0>(v12329))
  t889 = (0x25 * extract<7:0>(v12329))
  t890 = (0x26 * extract<7:0>(v12329))
  t891 = (0x27 * extract<7:0>(v12329))
  t892 = (0x28 * extract<7:0>(v12329))
  t893 = (0x29 * extract<7:0>(v12329))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141c21a7e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140da6971: mov rbp, rsp
    rbp = v2770;

    // 0x140da697b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140da6986: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140da6992: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140da699e: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x140da69a6: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140da69de: mov r8, rdi
    r8 = v2873;

    // 0x140da69eb: mov rdx, rdi
    rdx = v2879;

    // 0x140da6a0a: imul rsi, r8
    rsi = v2899;

    // 0x140da6a18: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140da6a24: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140da6a30: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140da6a3c: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x140da6a4b: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140da6a57: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x140da6a63: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x140da6a72: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140da6a81: mov r15, qword ptr [r12 + 0x158]
    r15 = v2059;

    // 0x140da6a90: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140da6aba: mov rdx, rdi
    rdx = v2879;

    // 0x140da6acd: imul rsi, r8
    rsi = v3108;

    // 0x140da6b0d: mov rax, qword ptr [rdx + rax]
    rax = v3158;

    // 0x140da6b22: mov rax, rdi
    rax = v2879;

    // 0x140da6b6c: add rdx, rsi
    rdx = v3287;

    // 0x140da6b7c: mov r9, rdi
    r9 = v2879;

    // 0x140da6bd2: sub rdx, rsi
    rdx = v3390;

    // 0x140da6be5: add rcx, rsi
    rcx = v3416;

    // 0x140da6bec: add rcx, r8
    rcx = v3424;

    // 0x140da6c02: imul r8, r15
    r8 = t1;

    // 0x140da6c13: mov esi, r8d
    rsi = t2;

    // 0x140da6c16: and esi, r9d
    rsi = t3;

    // 0x140da6c19: lea ebx, [r8 + 1]
    rbx = t4;

    // 0x140da6c23: and ebx, r9d
    rbx = t5;

    // 0x140da6c26: shr r8, 0x1f
    r8 = t6;

    // 0x140da6c37: seta sil
    rsi = t7;

    // 0x140da6c3b: add esi, r8d
    rsi = t8;

    // 0x140da6c45: shl esi, 0x1f
    rsi = t9;

    // 0x140da6c48: or esi, ebx
    rsi = t10;

    // 0x140da6c50: sub esi, edx
    rsi = t11;

    // 0x140da6c52: add esi, 0xc0acd62d
    rsi = t12;

    // 0x140da6c7d: mov rcx, rdi
    rcx = v2879;

    // 0x140da6c93: mov rsi, rax
    rsi = v3370;

    // 0x140da6c9e: imul rdx, rax
    rdx = v3638;

    // 0x140da6cde: imul rdx, qword ptr [rbp - 8]
    rdx = v3749;

    // 0x140da6d0a: sub rdi, rcx
    rdi = v3800;

    // 0x140da6d1d: add rdx, rcx
    rdx = v3826;

    // 0x140da6d24: add rdx, rax
    rdx = v3834;

    // 0x140da6d30: mov r14, qword ptr [rbp - 0xf8]
    r14 = v3029;

    // 0x140da6d37: mov rcx, r14
    rcx = v3867;

    // 0x140da6d3a: and rcx, rax
    rcx = t13;

    // 0x140da6d3d: mov r13, qword ptr [rbp - 0x48]
    r13 = v3003;

    // 0x140da6d41: mov rdx, r13
    rdx = v3878;

    // 0x140da6d4e: shr r14, 0x1c
    r14 = t14;

    // 0x140da6d52: and r14, rax
    r14 = t15;

    // 0x140da6d59: mov rax, rcx
    rax = v3871;

    // 0x140da6d5c: mov rsi, rdx
    rsi = v3882;

    // 0x140da6d67: mov rdx, rax
    rdx = v3943;

    // 0x140da6d6e: mov rax, rcx
    rax = v3871;

    // 0x140da6d7d: mov r11, r14
    r11 = v3910;

    // 0x140da6d84: mov rdi, r11
    rdi = v3986;

    // 0x140da6d8b: add rdi, rdx
    rdi = v3947;

    // 0x140da6d8e: mov rsi, rdi
    rsi = v3999;

    // 0x140da6d91: add rdi, rax
    rdi = v3977;

    // 0x140da6d96: mov r10, qword ptr [rbp - 0x78]
    r10 = v3016;

    // 0x140da6d9f: lea r9d, [rdi + r10]
    r9 = t16;

    // 0x140da6daa: mov r12d, r9d
    r12 = t16;

    // 0x140da6dad: sub r9d, eax
    r9 = t16;

    // 0x140da6dc7: mov rax, r10
    rax = v4019;

    // 0x140da6dca: shr rax, 0x15
    rax = t17;

    // 0x140da6dce: mov rsi, rdi
    rsi = v4009;

    // 0x140da6ddc: mov r15d, r10d
    r15 = t18;

    // 0x140da6ddf: and r15d, ebx
    r15 = t19;

    // 0x140da6de2: and r12d, ebx
    r12 = t20;

    // 0x140da6de5: and r9d, ebx
    r9 = t21;

    // 0x140da6de8: mov rdx, r10
    rdx = v4019;

    // 0x140da6deb: shr rdx, 0x16
    rdx = t22;

    // 0x140da6df3: lea eax, [rsi + rdx]
    rax = t23;

    // 0x140da6df6: and edx, ebx
    rdx = t24;

    // 0x140da6e0a: add eax, ecx
    rax = t23;

    // 0x140da6e0c: mov r12d, eax
    r12 = t23;

    // 0x140da6e0f: and r12d, ebx
    r12 = t25;

    // 0x140da6e12: sub eax, edi
    rax = t23;

    // 0x140da6e14: sub eax, r15d
    rax = t23;

    // 0x140da6e17: and ebx, eax
    rbx = t26;

    // 0x140da6e19: shl rax, 0x16
    rax = t27;

    // 0x140da6e1d: or r9, rax
    r9 = t28;

    // 0x140da6e27: shr r10, 0x2c
    r10 = t29;

    // 0x140da6e37: seta al
    rax = t30;

    // 0x140da6e4c: or r9d, eax
    r9 = t31;

    // 0x140da6e53: mov rax, qword ptr [rbp - 0xf8]
    rax = v3029;

    // 0x140da6e5a: shr rax, 0x38
    rax = t32;

    // 0x140da6e62: mov r13, qword ptr [rbp - 0x48]
    r13 = v3003;

    // 0x140da6e6f: mov rsi, r8
    rsi = v4080;

    // 0x140da6e7a: mov r10, qword ptr [rbp - 0x10]
    r10 = v3962;

    // 0x140da6e84: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4062;

    // 0x140da6eb0: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3016;

    // 0x140da6eb4: shr rcx, 0x2b
    rcx = t33;

    // 0x140da6ede: add esi, dword ptr [rbp - 0xb8]
    rsi = t34;

    // 0x140da6ee4: add esi, eax
    rsi = t34;

    // 0x140da6ee6: add esi, r9d
    rsi = t35;

    // 0x140da6ee9: sub esi, ebx
    rsi = t35;

    // 0x140da6ef5: and rax, qword ptr [rbp - 0xe8]
    rax = t36;

    // 0x140da6efc: shl rsi, 0x2c
    rsi = t37;

    // 0x140da6f00: or rax, rsi
    rax = t38;

    // 0x140da6f0a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3190;

    // 0x140da6f0e: sub rax, rcx
    rax = t39;

    // 0x140da6f11: mov r15, qword ptr [rbp - 8]
    r15 = v2875;

    // 0x140da6f15: imul rax, r15
    rax = v4652;

    // 0x140da6f19: add rax, rcx
    rax = t40;

    // 0x140da6f1c: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3003;

    // 0x140da6f2b: mov r12, qword ptr [rbp - 0x40]
    r12 = v2833;

    // 0x140da6f42: add rsi, rdx
    rsi = v4710;

    // 0x140da6f45: mov rdx, rdi
    rdx = v4674;

    // 0x140da6f55: add rdx, rsi
    rdx = v4714;

    // 0x140da6f7d: mov r9, rdx
    r9 = v4742;

    // 0x140da6f84: mov r8, rdx
    r8 = v4742;

    // 0x140da6fc6: mov r11, rdx
    r11 = v4742;

    // 0x140da7011: mov r9, qword ptr [rbp - 0x28]
    r9 = v3691;

    // 0x140da7050: mov rcx, rdx
    rcx = v5098;

    // 0x140da7053: sub rcx, rax
    rcx = t41;

    // 0x140da705b: add rcx, rax
    rcx = v4666;

    // 0x140da7068: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3846;

    // 0x140da7084: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2977;

    // 0x140da709b: imul rdx, r15
    rdx = v5184;

    // 0x140da70d7: mov r11, qword ptr [rsi + rdx]
    r11 = v3158;

    // 0x140da70f2: mov rdx, rax
    rdx = v5265;

    // 0x140da70fc: mov rcx, rdx
    rcx = v5283;

    // 0x140da7103: mov rdi, rdx
    rdi = v5283;

    // 0x140da711a: mov r10, rax
    r10 = v5265;

    // 0x140da7124: mov rcx, r10
    rcx = v5330;

    // 0x140da712b: mov rdx, r10
    rdx = v5330;

    // 0x140da7146: mov rcx, r11
    rcx = v5261;

    // 0x140da7174: mov r15, rbx
    r15 = v5441;

    // 0x140da719c: mov rbx, rax
    rbx = v5265;

    // 0x140da71a6: mov rcx, rbx
    rcx = v5496;

    // 0x140da71ad: mov r14, rbx
    r14 = v5496;

    // 0x140da71e7: mov rcx, rax
    rcx = v5568;

    // 0x140da71ee: mov rbx, rax
    rbx = v5568;

    // 0x140da723e: mov rcx, r15
    rcx = v5448;

    // 0x140da7252: mov rdx, r12
    rdx = v5241;

    // 0x140da726b: mov rsi, r11
    rsi = v5261;

    // 0x140da7428: mov rax, r11
    rax = v6495;

    // 0x140da742e: mov r12, qword ptr [rbp - 8]
    r12 = v2875;

    // 0x140da7432: imul rax, r12
    rax = v6499;

    // 0x140da7444: mov rsi, rbx
    rsi = v6513;

    // 0x140da744e: mov rcx, rsi
    rcx = v6526;

    // 0x140da7455: mov rax, rsi
    rax = v6526;

    // 0x140da7470: mov rsi, rbx
    rsi = v6513;

    // 0x140da747a: mov rcx, rsi
    rcx = v6577;

    // 0x140da7481: mov r8, rsi
    r8 = v6577;

    // 0x140da74ac: mov rsi, rbx
    rsi = v6513;

    // 0x140da74b6: mov rcx, rsi
    rcx = v6644;

    // 0x140da74bd: mov r8, rsi
    r8 = v6644;

    // 0x140da74e5: mov r15, qword ptr [rbp - 0x68]
    r15 = v2964;

    // 0x140da74e9: sub rdx, r15
    rdx = t42;

    // 0x140da74f1: mov r10, rsi
    r10 = v6714;

    // 0x140da750e: mov r8, rbx
    r8 = v6513;

    // 0x140da7518: mov rcx, r8
    rcx = v6761;

    // 0x140da751f: mov r9, r8
    r9 = v6761;

    // 0x140da7551: or rax, r10
    rax = v6721;

    // 0x140da7554: imul rdx, rax
    rdx = v6704;

    // 0x140da7558: mov r10, rax
    r10 = v6840;

    // 0x140da755b: add rdx, r15
    rdx = t43;

    // 0x140da7568: mov r8, qword ptr [rbp - 0x40]
    r8 = v2833;

    // 0x140da756f: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2977;

    // 0x140da7573: mov rcx, rsi
    rcx = v6872;

    // 0x140da7576: sub rcx, rdx
    rcx = t44;

    // 0x140da7579: add rcx, rax
    rcx = t45;

    // 0x140da757c: mov rdi, r11
    rdi = v6495;

    // 0x140da757f: sub r11, rdx
    r11 = t46;

    // 0x140da7582: imul r11, r12
    r11 = v6894;

    // 0x140da7586: sub rcx, r11
    rcx = t47;

    // 0x140da7593: add r12, rcx
    r12 = t48;

    // 0x140da7596: add r11, rdx
    r11 = t49;

    // 0x140da75a6: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2831;

    // 0x140da75e4: mov rdx, rbx
    rdx = v6513;

    // 0x140da75ee: mov rcx, rdx
    rcx = v7007;

    // 0x140da75f5: mov rax, rdx
    rax = v7007;

    // 0x140da760c: mov r8, rbx
    r8 = v6513;

    // 0x140da7616: mov rcx, r8
    rcx = v7054;

    // 0x140da761d: mov rdx, r8
    rdx = v7054;

    // 0x140da763f: mov rdi, rbx
    rdi = v6513;

    // 0x140da764d: mov rcx, rdi
    rcx = v7127;

    // 0x140da7654: mov r8, rdi
    r8 = v7127;

    // 0x140da7682: mov rax, qword ptr [rbp - 0x18]
    rax = v3370;

    // 0x140da76a0: mov rdi, rbx
    rdi = v6513;

    // 0x140da76aa: mov rcx, rdi
    rcx = v7229;

    // 0x140da76b1: mov r8, rdi
    r8 = v7229;

    // 0x140da76e1: mov rdi, r15
    rdi = v6702;

    // 0x140da76e4: xor rdi, rsi
    rdi = t50;

    // 0x140da76e7: imul rdi, rsi
    rdi = t51;

    // 0x140da76eb: mov rcx, rdi
    rcx = v7306;

    // 0x140da76ee: shr rcx, 0x3c
    rcx = t52;

    // 0x140da76f2: mov rdx, rdi
    rdx = v7306;

    // 0x140da76f5: shr rdx, 0x20
    rdx = t53;

    // 0x140da76f9: shr rdx, cl
    rdx = t54;

    // 0x140da7705: xor rdx, rdi
    rdx = t55;

    // 0x140da7708: imul rdx, rsi
    rdx = t56;

    // 0x140da7716: mov rsi, r15
    rsi = v6702;

    // 0x140da7719: xor rsi, rax
    rsi = t57;

    // 0x140da771c: imul rsi, rax
    rsi = t58;

    // 0x140da7720: mov rcx, rsi
    rcx = v7375;

    // 0x140da7723: shr rcx, 0x3c
    rcx = t59;

    // 0x140da7727: mov r8, rsi
    r8 = v7375;

    // 0x140da772a: shr r8, 0x20
    r8 = t60;

    // 0x140da772e: shr r8, cl
    r8 = t61;

    // 0x140da7731: xor r8, rsi
    r8 = t62;

    // 0x140da7734: imul r8, rax
    r8 = t63;

    // 0x140da7738: xor rdx, r8
    rdx = t64;

    // 0x140da7745: xor rax, rdx
    rax = t65;

    // 0x140da7752: mov rdi, r15
    rdi = v6702;

    // 0x140da7755: xor rdi, rsi
    rdi = t66;

    // 0x140da7758: imul rdi, rsi
    rdi = t67;

    // 0x140da775c: mov rcx, rdi
    rcx = v7442;

    // 0x140da775f: shr rcx, 0x3c
    rcx = t68;

    // 0x140da7763: mov rdx, rdi
    rdx = v7442;

    // 0x140da7766: shr rdx, 0x20
    rdx = t69;

    // 0x140da776a: shr rdx, cl
    rdx = t70;

    // 0x140da776d: xor rdx, rdi
    rdx = t71;

    // 0x140da7770: imul rdx, rsi
    rdx = t72;

    // 0x140da7774: xor rdx, r8
    rdx = t73;

    // 0x140da7781: mov rdi, r15
    rdi = v6702;

    // 0x140da7784: xor rdi, rsi
    rdi = t74;

    // 0x140da7787: imul rdi, rsi
    rdi = t75;

    // 0x140da778b: mov rcx, rdi
    rcx = v7500;

    // 0x140da778e: shr rcx, 0x3c
    rcx = t76;

    // 0x140da7792: mov r9, rdi
    r9 = v7500;

    // 0x140da7795: shr r9, 0x20
    r9 = t77;

    // 0x140da7799: shr r9, cl
    r9 = t78;

    // 0x140da77a6: xor rcx, rdx
    rcx = t79;

    // 0x140da77a9: or rcx, rax
    rcx = t80;

    // 0x140da77ac: xor r9, rdi
    r9 = t81;

    // 0x140da77af: imul r9, rsi
    r9 = t82;

    // 0x140da77b3: xor r9, r8
    r9 = t83;

    // 0x140da77c0: xor rax, r9
    rax = t84;

    // 0x140da77c3: or r10, rbx
    r10 = v6851;

    // 0x140da77d0: mov rsi, r10
    rsi = v7572;

    // 0x140da77d3: mov rdi, r10
    rdi = v7572;

    // 0x140da77da: imul rsi, rdx
    rsi = v7579;

    // 0x140da77e2: mov r10, qword ptr [rbp - 8]
    r10 = v2875;

    // 0x140da77ff: imul rsi, rdi
    rsi = v7626;

    // 0x140da7818: imul rdi, rdx
    rdi = v7640;

    // 0x140da7825: or rax, rcx
    rax = t85;

    // 0x140da7828: mov rax, qword ptr [r12 + r11]
    rax = v3158;

    // 0x140da7830: sete dl
    rdx = t86;

    // 0x140da7833: mov r9, rdx
    r9 = v7703;

    // 0x140da7840: mov rdx, r15
    rdx = v6702;

    // 0x140da7843: xor rdx, rax
    rdx = t87;

    // 0x140da7846: imul rdx, rax
    rdx = t88;

    // 0x140da784a: mov rcx, rdx
    rcx = v7718;

    // 0x140da784d: shr rcx, 0x3c
    rcx = t89;

    // 0x140da7851: mov r11, rdx
    r11 = v7718;

    // 0x140da7854: shr r11, 0x20
    r11 = t90;

    // 0x140da7858: shr r11, cl
    r11 = t91;

    // 0x140da7866: and r9d, r10d
    r9 = t92;

    // 0x140da7869: mov r14, r9
    r14 = v7761;

    // 0x140da7870: xor r11, rdx
    r11 = t93;

    // 0x140da7873: imul r11, rax
    r11 = t94;

    // 0x140da7881: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3016;

    // 0x140da7885: mov r10, rdx
    r10 = v7794;

    // 0x140da7888: xor r10, r9
    r10 = t95;

    // 0x140da788b: imul r10, r9
    r10 = t96;

    // 0x140da788f: mov rcx, r10
    rcx = v7805;

    // 0x140da7892: shr rcx, 0x3c
    rcx = t97;

    // 0x140da7896: mov rax, r10
    rax = v7805;

    // 0x140da7899: shr rax, 0x20
    rax = t98;

    // 0x140da789d: shr rax, cl
    rax = t99;

    // 0x140da78a0: xor r11, r8
    r11 = t100;

    // 0x140da78a3: mov r15, r11
    r15 = v7834;

    // 0x140da78ad: xor rax, r10
    rax = t101;

    // 0x140da78b0: imul rax, r9
    rax = t102;

    // 0x140da78be: mov r9, rdx
    r9 = v7794;

    // 0x140da78c1: xor r9, r8
    r9 = t103;

    // 0x140da78c4: imul r9, r8
    r9 = t104;

    // 0x140da78c8: mov rcx, r9
    rcx = v7876;

    // 0x140da78cb: shr rcx, 0x3c
    rcx = t105;

    // 0x140da78cf: mov r10, r9
    r10 = v7876;

    // 0x140da78d2: shr r10, 0x20
    r10 = t106;

    // 0x140da78d6: shr r10, cl
    r10 = t107;

    // 0x140da78d9: xor r10, r9
    r10 = t108;

    // 0x140da78dc: imul r10, r8
    r10 = t109;

    // 0x140da78e0: xor r10, rax
    r10 = t110;

    // 0x140da78ed: xor r8, r10
    r8 = t111;

    // 0x140da78fa: mov r10, rdx
    r10 = v7794;

    // 0x140da78fd: mov r12, rdx
    r12 = v7794;

    // 0x140da7900: xor r10, r9
    r10 = t112;

    // 0x140da7903: imul r10, r9
    r10 = t113;

    // 0x140da7907: mov rcx, r10
    rcx = v7945;

    // 0x140da790a: shr rcx, 0x3c
    rcx = t114;

    // 0x140da790e: mov r11, r10
    r11 = v7945;

    // 0x140da7911: shr r11, 0x20
    r11 = t115;

    // 0x140da7915: shr r11, cl
    r11 = t116;

    // 0x140da7918: xor r11, r10
    r11 = t117;

    // 0x140da791b: imul r11, r9
    r11 = t118;

    // 0x140da791f: xor r11, rax
    r11 = t119;

    // 0x140da792c: xor rcx, r11
    rcx = t120;

    // 0x140da793c: add rbx, r15
    rbx = t121;

    // 0x140da793f: add rbx, rsi
    rbx = t122;

    // 0x140da7942: imul rbx, r14
    rbx = t123;

    // 0x140da7946: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3261;

    // 0x140da794d: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2833;

    // 0x140da7954: sub rsi, rbx
    rsi = t124;

    // 0x140da7961: add r11, rsi
    r11 = t125;

    // 0x140da7970: or rcx, r8
    rcx = t126;

    // 0x140da7973: sete r8b
    r8 = t127;

    // 0x140da7977: and r8b, dl
    r8 = t128;

    // 0x140da7984: mov r10, r12
    r10 = v7936;

    // 0x140da7987: xor r10, r9
    r10 = t129;

    // 0x140da798a: imul r10, r9
    r10 = t130;

    // 0x140da798e: mov rcx, r10
    rcx = v8106;

    // 0x140da7991: shr rcx, 0x3c
    rcx = t131;

    // 0x140da7995: mov r14, r10
    r14 = v8106;

    // 0x140da7998: shr r14, 0x20
    r14 = t132;

    // 0x140da799c: shr r14, cl
    r14 = t133;

    // 0x140da799f: xor r14, r10
    r14 = t134;

    // 0x140da79a2: imul r14, r9
    r14 = t135;

    // 0x140da79a6: xor r14, rax
    r14 = t136;

    // 0x140da79b8: sete dl
    rdx = t137;

    // 0x140da79c5: mov r10, r12
    r10 = v7936;

    // 0x140da79c8: xor r10, r9
    r10 = t138;

    // 0x140da79cb: imul r10, r9
    r10 = t139;

    // 0x140da79cf: mov rcx, r10
    rcx = v8183;

    // 0x140da79d2: shr rcx, 0x3c
    rcx = t140;

    // 0x140da79d6: mov r14, r10
    r14 = v8183;

    // 0x140da79d9: shr r14, 0x20
    r14 = t141;

    // 0x140da79dd: shr r14, cl
    r14 = t142;

    // 0x140da79ea: xor r14, r10
    r14 = t143;

    // 0x140da79ed: imul r14, r9
    r14 = t144;

    // 0x140da79f1: xor r14, rax
    r14 = t145;

    // 0x140da79fb: lea rax, [rsi + r14]
    rax = t146;

    // 0x140da79ff: sub rax, r11
    rax = v8261;

    // 0x140da7a0c: add r10, rax
    r10 = t147;

    // 0x140da7a17: mov r9, rsi
    r9 = v8044;

    // 0x140da7a1a: sub r9, r8
    r9 = v8287;

    // 0x140da7a27: mov rax, qword ptr [rbp - 0x48]
    rax = v3003;

    // 0x140da7a2b: mov r15, rax
    r15 = v8299;

    // 0x140da7a2e: xor r15, r14
    r15 = v8297;

    // 0x140da7a35: mov rcx, r15
    rcx = v8310;

    // 0x140da7a3c: mov r12, r15
    r12 = v8310;

    // 0x140da7a50: add rdx, r9
    rdx = t148;

    // 0x140da7a64: mov r14, rax
    r14 = v8299;

    // 0x140da7a67: mov r13, rax
    r13 = v8299;

    // 0x140da7a6a: xor r14, r9
    r14 = v8360;

    // 0x140da7a71: mov rcx, r14
    rcx = v8373;

    // 0x140da7a78: mov r15, r14
    r15 = v8373;

    // 0x140da7a89: mov r14, qword ptr [rbp - 0x18]
    r14 = v3370;

    // 0x140da7ac2: mov r15, r13
    r15 = v8364;

    // 0x140da7ac5: mov rdi, r13
    rdi = v8364;

    // 0x140da7ac8: xor r15, r14
    r15 = v8474;

    // 0x140da7acf: mov rcx, r15
    rcx = v8487;

    // 0x140da7ad6: mov r13, r15
    r13 = v8487;

    // 0x140da7b08: mov rax, rdi
    rax = v8478;

    // 0x140da7b0b: xor rax, r15
    rax = v8553;

    // 0x140da7b12: mov rcx, rax
    rcx = v8564;

    // 0x140da7b19: mov r13, rax
    r13 = v8564;

    // 0x140da7b48: mov r15, rax
    r15 = v8632;

    // 0x140da7b59: mov r9, rdi
    r9 = v8478;

    // 0x140da7b5c: xor r9, rax
    r9 = v8652;

    // 0x140da7b63: mov rcx, r9
    rcx = v8663;

    // 0x140da7b6a: mov r14, r9
    r14 = v8663;

    // 0x140da7b85: add rsi, r14
    rsi = t149;

    // 0x140da7b88: sub rsi, r11
    rsi = v8721;

    // 0x140da7b8b: sub rsi, r10
    rsi = v8729;

    // 0x140da7b8e: sub rsi, rdx
    rsi = v8737;

    // 0x140da7b9b: add rax, rsi
    rax = t150;

    // 0x140da7b9e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2792;

    // 0x140da7bc4: add rcx, rbx
    rcx = t151;

    // 0x140da7bc7: add rcx, r8
    rcx = v8799;

    // 0x140da7bca: add rcx, rdx
    rcx = v8807;

    // 0x140da7bd1: add rcx, rax
    rcx = v8815;

    // 0x140da7bd8: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6513;

    // 0x140da7c2a: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2805;

    // 0x140da7c31: imul rcx, r14
    rcx = t152;

    // 0x140da7c35: add rcx, r8
    rcx = t153;

    // 0x140da7c38: mov r13, qword ptr [rbp - 0x60]
    r13 = v7572;

    // 0x140da7c3c: imul rcx, r13
    rcx = v8945;

    // 0x140da7c40: add rdx, rcx
    rdx = t154;

    // 0x140da7c43: sub r8, rcx
    r8 = t155;

    // 0x140da7c50: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2833;

    // 0x140da7c64: add rdi, r8
    rdi = t156;

    // 0x140da7c67: mov r15, qword ptr [rbp - 0x28]
    r15 = v7648;

    // 0x140da7c6b: imul rdi, r15
    rdi = v8996;

    // 0x140da7c6f: lea rsi, [r8 + r14]
    rsi = t157;

    // 0x140da7c73: sub rsi, rdi
    rsi = t158;

    // 0x140da7c76: mov r11, rsi
    r11 = v9012;

    // 0x140da7c79: imul r11, qword ptr [rbp - 8]
    r11 = t159;

    // 0x140da7c8f: add rcx, r8
    rcx = t160;

    // 0x140da7c92: sub rcx, rdi
    rcx = t161;

    // 0x140da7c95: sub rcx, r11
    rcx = t162;

    // 0x140da7ca2: add r9, rcx
    r9 = t163;

    // 0x140da7ca5: add rdx, rdi
    rdx = t164;

    // 0x140da7ca8: mov r12, qword ptr [rbp - 0x30]
    r12 = v8062;

    // 0x140da7cb0: lea rcx, [r11 + r9]
    rcx = v9022;

    // 0x140da7cb4: add rdx, rcx
    rdx = t165;

    // 0x140da7cb7: sub rsi, rcx
    rsi = t166;

    // 0x140da7cc2: mov r10, qword ptr [rbp - 0x70]
    r10 = v5261;

    // 0x140da7cd3: imul rcx, r14
    rcx = t167;

    // 0x140da7cd7: add r10, r8
    r10 = t168;

    // 0x140da7cda: add rcx, r8
    rcx = t169;

    // 0x140da7cdd: sub r10, rdi
    r10 = t170;

    // 0x140da7ce0: sub rcx, rdi
    rcx = t171;

    // 0x140da7ce3: sub r10, r11
    r10 = t172;

    // 0x140da7ce6: sub rcx, r11
    rcx = t173;

    // 0x140da7ce9: sub r10, r9
    r10 = v9173;

    // 0x140da7cec: sub rcx, r9
    rcx = v9181;

    // 0x140da7cef: mov r9, qword ptr [rbp - 0x68]
    r9 = v8214;

    // 0x140da7cf7: add rdx, rsi
    rdx = v9093;

    // 0x140da7cfa: sub r10, rsi
    r10 = v9189;

    // 0x140da7cfd: sub rcx, rsi
    rcx = v9197;

    // 0x140da7d00: mov r14, qword ptr [rbp - 0x38]
    r14 = v8424;

    // 0x140da7d08: add rdx, r10
    rdx = v9211;

    // 0x140da7d0b: sub rcx, r10
    rcx = v9227;

    // 0x140da7d0e: mov r10, qword ptr [rbp - 0x18]
    r10 = v8632;

    // 0x140da7d16: add rcx, rdx
    rcx = v9241;

    // 0x140da7d2a: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2818;

    // 0x140da7d31: imul rcx, r8
    rcx = t174;

    // 0x140da7d35: mov rdx, r13
    rdx = v8953;

    // 0x140da7d38: imul rdx, r8
    rdx = v9284;

    // 0x140da7d46: imul rax, rdx
    rax = t175;

    // 0x140da7d4a: add rax, rcx
    rax = t176;

    // 0x140da7d57: imul rsi, rdx
    rsi = t177;

    // 0x140da7d65: mov rcx, r8
    rcx = v9284;

    // 0x140da7d68: imul rcx, rdx
    rcx = t178;

    // 0x140da7d79: add rdi, rcx
    rdi = t179;

    // 0x140da7d86: add r13, rdi
    r13 = t180;

    // 0x140da7d89: add rcx, qword ptr [rbp - 0xd8]
    rcx = t181;

    // 0x140da7d93: imul rdx, r8
    rdx = t182;

    // 0x140da7da1: imul rdi, r8
    rdi = t183;

    // 0x140da7da5: add r13, rsi
    r13 = t184;

    // 0x140da7da8: imul r13, r15
    r13 = v9376;

    // 0x140da7dac: mov r8, r15
    r8 = v9004;

    // 0x140da7daf: sub rsi, r13
    rsi = t185;

    // 0x140da7db2: add rdx, rsi
    rdx = t186;

    // 0x140da7db5: add rcx, rsi
    rcx = t187;

    // 0x140da7db8: add rdi, rsi
    rdi = t188;

    // 0x140da7dbb: add r13, rax
    r13 = t189;

    // 0x140da7dbe: mov r15, qword ptr [rbp - 8]
    r15 = v7761;

    // 0x140da7dc2: or r15, r12
    r15 = v9430;

    // 0x140da7dc5: or r15, r9
    r15 = v9432;

    // 0x140da7dc8: imul rdx, r15
    rdx = t190;

    // 0x140da7dcc: sub rcx, rdx
    rcx = t191;

    // 0x140da7dcf: sub rdi, rdx
    rdi = t192;

    // 0x140da7dd2: add r13, rdx
    r13 = t193;

    // 0x140da7dd9: sub rdi, rcx
    rdi = v9458;

    // 0x140da7ddc: add r13, rcx
    r13 = v9466;

    // 0x140da7ddf: mov r9, r10
    r9 = v9257;

    // 0x140da7de6: add r13, rdi
    r13 = v9486;

    // 0x140da7df0: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5973;

    // 0x140da7dfb: mov rax, qword ptr [rbp - 0xa0]
    rax = v5448;

    // 0x140da7e12: mov rax, qword ptr [rbp - 0x138]
    rax = v6379;

    // 0x140da7e20: mov rsi, rcx
    rsi = v9555;

    // 0x140da7e2a: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5868;

    // 0x140da7e35: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5261;

    // 0x140da7e50: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6300;

    // 0x140da7e5b: or rax, rcx
    rax = v9604;

    // 0x140da7e70: mov rdx, rsi
    rdx = v9562;

    // 0x140da7e77: add rsi, rax
    rsi = v9562;

    // 0x140da7e7e: add rax, rdx
    rax = v9643;

    // 0x140da7e8b: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2951;

    // 0x140da7e92: imul rcx, rdx
    rcx = t194;

    // 0x140da7e96: add rdx, rax
    rdx = t195;

    // 0x140da7e99: add rcx, rax
    rcx = t196;

    // 0x140da7eb8: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7572;

    // 0x140da7ebc: imul rax, rdi
    rax = v9693;

    // 0x140da7ec0: sub rdx, rax
    rdx = t197;

    // 0x140da7ec3: sub rcx, rax
    rcx = t198;

    // 0x140da7ec9: mov rax, r15
    rax = v9439;

    // 0x140da7ecc: mov r10, r15
    r10 = v9439;

    // 0x140da7ecf: mov rsi, r8
    rsi = v9388;

    // 0x140da7ed2: or rax, r8
    rax = t199;

    // 0x140da7ed9: imul rdx, rax
    rdx = t200;

    // 0x140da7edd: sub rcx, rdx
    rcx = t201;

    // 0x140da7ee0: add r11, rdx
    r11 = t202;

    // 0x140da7ee3: mov rax, r9
    rax = v9494;

    // 0x140da7ee6: or rax, r14
    rax = v9235;

    // 0x140da7ef4: add r11, rcx
    r11 = v9769;

    // 0x140da7efe: mov r8, rdi
    r8 = v9703;

    // 0x140da7f01: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2990;

    // 0x140da7f08: imul r8, rcx
    r8 = v9822;

    // 0x140da7f16: mov rdx, r8
    rdx = v9824;

    // 0x140da7f19: imul r8, rax
    r8 = t203;

    // 0x140da7f20: imul rax, rcx
    rax = t204;

    // 0x140da7f35: imul rdx, rax
    rdx = t205;

    // 0x140da7f44: imul r9, rcx
    r9 = t206;

    // 0x140da7f48: imul rcx, rax
    rcx = t207;

    // 0x140da7f61: add r9, r8
    r9 = t208;

    // 0x140da7f71: add r12, r9
    r12 = v9905;

    // 0x140da7f74: imul r12, rsi
    r12 = v9923;

    // 0x140da7f78: sub r8, r12
    r8 = t209;

    // 0x140da7f7b: add r8, rcx
    r8 = t210;

    // 0x140da7f7e: mov rdi, rbx
    rdi = v9584;

    // 0x140da7f83: mov r13, qword ptr [rbp - 0xf8]
    r13 = v3029;

    // 0x140da7f8a: or eax, r13d
    rax = t211;

    // 0x140da7f8d: lea r11d, [rbx + r13]
    r11 = t212;

    // 0x140da7f91: mov ebx, r11d
    rbx = t212;

    // 0x140da7f94: sub r11d, eax
    r11 = t213;

    // 0x140da7f97: imul r10, r8
    r10 = t214;

    // 0x140da7fab: and ebx, eax
    rbx = t215;

    // 0x140da7fad: and r11d, eax
    r11 = t216;

    // 0x140da7fb6: mov rsi, r13
    rsi = v9955;

    // 0x140da7fb9: shr rsi, 0x1f
    rsi = t217;

    // 0x140da7fbd: mov rax, rdi
    rax = v9951;

    // 0x140da7fca: lea r10d, [rax + rsi]
    r10 = t218;

    // 0x140da7fce: or eax, esi
    rax = t219;

    // 0x140da7fd4: seta dl
    rdx = t220;

    // 0x140da7fdc: seta cl
    rcx = t221;

    // 0x140da7fdf: add r10d, edx
    r10 = t222;

    // 0x140da7fe2: mov ebx, r10d
    rbx = t222;

    // 0x140da7fe5: and ebx, r14d
    rbx = t223;

    // 0x140da7fe8: sub r10d, eax
    r10 = t224;

    // 0x140da7feb: sub r10d, ecx
    r10 = t225;

    // 0x140da7fee: and r14d, r10d
    r14 = t226;

    // 0x140da7ff1: shl r10, 0x1f
    r10 = t227;

    // 0x140da7ff5: or r11, r10
    r11 = t228;

    // 0x140da7ff8: shr r13, 0x3e
    r13 = t229;

    // 0x140da8003: or r10b, r13b
    r10 = t230;

    // 0x140da8009: seta r15b
    r15 = t231;

    // 0x140da800d: add esi, edx
    rsi = t232;

    // 0x140da8015: sete sil
    rsi = t233;

    // 0x140da8019: and dl, sil
    rdx = t234;

    // 0x140da801c: or dl, r15b
    rdx = t235;

    // 0x140da8022: seta bl
    rbx = t236;

    // 0x140da8025: add eax, ecx
    rax = t237;

    // 0x140da8027: neg eax
    rax = t238;

    // 0x140da802e: sete al
    rax = t239;

    // 0x140da8031: add dil, r13b
    rdi = t240;

    // 0x140da8034: add dil, dl
    rdi = t241;

    // 0x140da8037: and cl, al
    rcx = t242;

    // 0x140da8039: or cl, bl
    rcx = t243;

    // 0x140da803b: add cl, r10b
    rcx = t244;

    // 0x140da803e: sub dil, cl
    rdi = t245;

    // 0x140da804b: and rax, r11
    rax = t246;

    // 0x140da804e: movzx ecx, dil
    rcx = t247;

    // 0x140da8052: shl rcx, 0x3e
    rcx = t248;

    // 0x140da8056: add rax, rcx
    rax = t249;

    // 0x140da8059: sub r9, r12
    r9 = t250;

    // 0x140da805c: add r9, rax
    r9 = t251;

    // 0x140da805f: mov rax, qword ptr [rbp - 0x90]
    rax = v9860;

    // 0x140da8066: add rax, qword ptr [rbp - 0x98]
    rax = t252;

    // 0x140da806d: add rax, r12
    rax = t253;

    // 0x140da8070: mov rcx, qword ptr [rbp - 0x88]
    rcx = v9979;

    // 0x140da8077: sub r9, rcx
    r9 = t254;

    // 0x140da807a: sub r8, rcx
    r8 = t255;

    // 0x140da807d: add rax, rcx
    rax = t256;

    // 0x140da8080: mov r10, qword ptr [rbp - 0x38]
    r10 = v8424;

    // 0x140da8088: sub r8, r9
    r8 = v10374;

    // 0x140da808b: add rax, r9
    rax = v10382;

    // 0x140da808e: mov r11, qword ptr [rbp - 0x18]
    r11 = v8632;

    // 0x140da8096: add rax, r8
    rax = v10404;

    // 0x140da8099: mov r12, rax
    r12 = v10418;

    // 0x140da80a6: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7690;

    // 0x140da80bc: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3003;

    // 0x140da80c0: add rdi, rcx
    rdi = v10438;

    // 0x140da80c3: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7572;

    // 0x140da80c7: imul rdx, rdi
    rdx = v10444;

    // 0x140da80ce: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4632;

    // 0x140da80d5: add rsi, rcx
    rsi = v10466;

    // 0x140da80d8: imul rsi, qword ptr [rbp - 0x28]
    rsi = v10468;

    // 0x140da80dd: add rdx, rsi
    rdx = t257;

    // 0x140da80e0: mov r8, rsi
    r8 = v10476;

    // 0x140da80e3: add rax, rdx
    rax = t258;

    // 0x140da80e6: sub rdi, rdx
    rdi = t259;

    // 0x140da80e9: mov rdx, rdi
    rdx = v10498;

    // 0x140da80ec: imul rdx, qword ptr [rbp - 8]
    rdx = t260;

    // 0x140da80f1: add rsi, rdx
    rsi = t261;

    // 0x140da80f4: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5098;

    // 0x140da80fb: sub r9, rsi
    r9 = t262;

    // 0x140da80fe: add r9, rcx
    r9 = v10522;

    // 0x140da8106: lea rsi, [rdx + r9]
    rsi = v10508;

    // 0x140da810a: add rax, rsi
    rax = t263;

    // 0x140da810d: sub rdi, rsi
    rdi = t264;

    // 0x140da8110: movsxd rsi, dword ptr [rbp - 0x104]
    rsi = t265;

    // 0x140da8117: add rsi, rcx
    rsi = v10560;

    // 0x140da811a: sub rsi, r8
    rsi = t266;

    // 0x140da811d: sub rsi, rdx
    rsi = t267;

    // 0x140da8120: sub rsi, r9
    rsi = v10578;

    // 0x140da8123: mov rcx, rdi
    rcx = v10552;

    // 0x140da812b: add rax, rcx
    rax = v10544;

    // 0x140da812e: sub rsi, rcx
    rsi = v10586;

    // 0x140da8131: sub rdi, rcx
    rdi = v10552;

    // 0x140da8138: add rax, rsi
    rax = v10600;

    // 0x140da813b: mov rcx, rdi
    rcx = v10616;

    // 0x140da813e: sub rcx, rsi
    rcx = v10636;

    // 0x140da8145: add rcx, rax
    rcx = v10628;

    // 0x140da815a: mov r13, qword ptr [rbp - 0xa8]
    r13 = v6714;

    // 0x140da8161: or r13, qword ptr [rbp - 0x20]
    r13 = t268;

    // 0x140da8165: or r13, qword ptr [rbp - 0x128]
    r13 = v10680;

    // 0x140da816c: or r13, qword ptr [rbp - 0xb0]
    r13 = v10687;

    // 0x140da8173: mov edx, dword ptr [rbp - 0x108]
    rdx = t5;

    // 0x140da8179: shr edx, 0x1e
    rdx = t269;

    // 0x140da817c: mov r14, qword ptr [rbp - 0x158]
    r14 = v3528;

    // 0x140da8183: lea ecx, [r14 + r14]
    rcx = t270;

    // 0x140da8187: or dl, cl
    rdx = t271;

    // 0x140da8189: movzx edx, dl
    rdx = t272;

    // 0x140da818c: shl edx, 0x1e
    rdx = t273;

    // 0x140da818f: sar edx, 0x1e
    rdx = t274;

    // 0x140da8192: lea ebx, [rdx*8]
    rbx = t275;

    // 0x140da819e: and ebx, ecx
    rbx = t276;

    // 0x140da81a0: and edx, ecx
    rdx = t277;

    // 0x140da81a2: mov ecx, dword ptr [rbp - 0x10c]
    rcx = t4;

    // 0x140da81a8: mov esi, ecx
    rsi = t4;

    // 0x140da81aa: mov edi, ecx
    rdi = t4;

    // 0x140da81ac: shr ecx, 0x1b
    rcx = t278;

    // 0x140da81af: and ecx, 7
    rcx = t279;

    // 0x140da81b2: mov r9d, edx
    r9 = t277;

    // 0x140da81b5: shl r9d, 0xf
    r9 = t280;

    // 0x140da81b9: or r9d, ebx
    r9 = t281;

    // 0x140da81bc: mov r8d, r9d
    r8 = t281;

    // 0x140da81bf: or r9d, ecx
    r9 = t282;

    // 0x140da81c2: mov r15, qword ptr [rbp - 0x78]
    r15 = v3016;

    // 0x140da81c6: sub r15, rax
    r15 = t283;

    // 0x140da81d3: add r15, rcx
    r15 = t284;

    // 0x140da81d6: imul r13, r15
    r13 = t285;

    // 0x140da81da: and esi, 0x7fff
    rsi = t286;

    // 0x140da81e0: shl esi, 3
    rsi = t287;

    // 0x140da81e3: and edi, 0x7ff8000
    rdi = t288;

    // 0x140da81e9: lea edi, [rsi + rdi*8]
    rdi = t289;

    // 0x140da81ec: and r8d, 0x3ffffff8
    r8 = t290;

    // 0x140da81f5: adc r9d, 0
    r9 = t291;

    // 0x140da81f9: mov r10d, r9d
    r10 = t291;

    // 0x140da81fc: shl r9d, 0x1e
    r9 = t292;

    // 0x140da8200: lea esi, [r9 + rdi]
    rsi = t293;

    // 0x140da8204: add esi, 0xc
    rsi = t294;

    // 0x140da8207: and r10d, 0x3fffffff
    r10 = t295;

    // 0x140da820e: and esi, 0x7ffffffc
    rsi = t296;

    // 0x140da8219: setb dil
    rdi = t297;

    // 0x140da821d: mov r11d, r10d
    r11 = t295;

    // 0x140da8220: shr r11d, 1
    r11 = t298;

    // 0x140da8223: mov r9, r14
    r9 = v10711;

    // 0x140da8226: and r9b, 1
    r9 = t299;

    // 0x140da822a: neg r9b
    r9 = t300;

    // 0x140da822d: movzx r14d, r9b
    r14 = t301;

    // 0x140da8231: and r14d, 0xf
    r14 = t302;

    // 0x140da8235: shr edx, 0xf
    rdx = t303;

    // 0x140da823e: seta r9b
    r9 = t304;

    // 0x140da8245: mov r8, qword ptr [rbp - 0x150]
    r8 = v2673;

    // 0x140da824c: mov r10, qword ptr [rbp - 0x10]
    r10 = v8827;

    // 0x140da8253: mov r10, qword ptr [rbp - 0xc8]
    r10 = v9263;

    // 0x140da825e: mov r10, qword ptr [rbp - 0xd0]
    r10 = v9500;

    // 0x140da8269: mov r10, qword ptr [rbp - 0xa0]
    r10 = v9801;

    // 0x140da827b: mov r10, qword ptr [rbp - 0x48]
    r10 = v10650;

    // 0x140da8286: mov r12, r8
    r12 = v11017;

    // 0x140da8289: lea edx, [rdx + r14*8]
    rdx = t305;

    // 0x140da828d: adc r9d, edx
    r9 = t306;

    // 0x140da8290: mov edx, r9d
    rdx = t306;

    // 0x140da8293: shl edx, 0x1d
    rdx = t307;

    // 0x140da8296: add edx, r11d
    rdx = t308;

    // 0x140da8299: add edx, edi
    rdx = t309;

    // 0x140da829b: mov r8, rdx
    r8 = v11129;

    // 0x140da829e: shl r8, 0x1f
    r8 = t310;

    // 0x140da82a2: or rsi, r8
    rsi = t311;

    // 0x140da82a5: shr r9b, 2
    r9 = t312;

    // 0x140da82af: sete dl
    rdx = t313;

    // 0x140da82b2: and dil, dl
    rdi = t314;

    // 0x140da82b5: add dil, r9b
    rdi = t315;

    // 0x140da82c2: and rdx, rsi
    rdx = t316;

    // 0x140da82c5: movzx esi, dil
    rsi = t317;

    // 0x140da82c9: shl rsi, 0x3e
    rsi = t318;

    // 0x140da82cd: add rsi, rcx
    rsi = t319;

    // 0x140da82d0: add rax, r13
    rax = t320;

    // 0x140da82d3: sub rdx, rax
    rdx = t321;

    // 0x140da82d6: add rsi, rdx
    rsi = t322;

    // 0x140da82d9: sub r15, r13
    r15 = t323;

    // 0x140da82dc: mov rbx, qword ptr [rbp - 0x38]
    rbx = v8424;

    // 0x140da82e4: sub r15, rsi
    r15 = v11236;

    // 0x140da82e7: add rsi, rax
    rsi = v11212;

    // 0x140da82f4: add rax, rsi
    rax = t324;

    // 0x140da82fc: add rax, r15
    rax = v11268;

    // 0x140da8311: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v9555;

    // 0x140da832a: mov r13, qword ptr [rbp - 0x60]
    r13 = v7572;

    // 0x140da832e: imul rdx, r13
    rdx = v11301;

    // 0x140da835e: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3042;

    // 0x140da8365: imul rcx, rdx
    rcx = t325;

    // 0x140da8369: add rdx, rax
    rdx = t326;

    // 0x140da836c: add rcx, rax
    rcx = t327;

    // 0x140da836f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v9739;

    // 0x140da8373: imul rdx, rdi
    rdx = t328;

    // 0x140da8377: add rsi, rdx
    rsi = t329;

    // 0x140da837a: sub rcx, rdx
    rcx = t330;

    // 0x140da837d: mov r8, qword ptr [rbp - 0xe0]
    r8 = v9779;

    // 0x140da8388: add rcx, rsi
    rcx = v11377;

    // 0x140da839d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6513;

    // 0x140da83a5: mov rcx, r13
    rcx = v11313;

    // 0x140da83a8: imul rcx, rsi
    rcx = v11420;

    // 0x140da83dc: mov rax, qword ptr [rbp - 0x168]
    rax = v3055;

    // 0x140da83e3: add rax, rsi
    rax = t331;

    // 0x140da83e6: imul rax, rdi
    rax = t332;

    // 0x140da83ea: add rsi, qword ptr [rbp - 0x160]
    rsi = t333;

    // 0x140da83f1: sub rsi, rax
    rsi = t334;

    // 0x140da83f8: add rax, rdx
    rax = t335;

    // 0x140da83fb: add rax, rsi
    rax = v11500;

    // 0x140da8410: mov r8, qword ptr [rbp - 0x180]
    r8 = v3068;

    // 0x140da8417: imul rax, r8
    rax = t336;

    // 0x140da841b: mov r9, qword ptr [rbp - 0x178]
    r9 = v3138;

    // 0x140da8422: sub rax, r9
    rax = t337;

    // 0x140da842f: add rax, rsi
    rax = t338;

    // 0x140da8432: imul rax, r13
    rax = v11547;

    // 0x140da8436: add r9, rax
    r9 = t339;

    // 0x140da8439: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v9887;

    // 0x140da8440: sub rcx, r9
    rcx = t340;

    // 0x140da844d: add rdx, rcx
    rdx = t341;

    // 0x140da8450: mov rcx, r8
    rcx = v11529;

    // 0x140da8453: and rcx, 0xffffffffffffff00
    rcx = t342;

    // 0x140da845a: add rcx, qword ptr [rbp - 0xe8]
    rcx = t343;

    // 0x140da8461: mov r15, qword ptr [rbp - 0x28]
    r15 = v7648;

    // 0x140da8465: imul rdx, r15
    rdx = v11579;

    // 0x140da8473: imul rdi, r8
    rdi = t344;

    // 0x140da8477: sub r8, r9
    r8 = t345;

    // 0x140da847a: sub r8, rdx
    r8 = t346;

    // 0x140da847d: add r8, rsi
    r8 = t347;

    // 0x140da8480: sub rsi, r9
    rsi = t348;

    // 0x140da8483: add rcx, rsi
    rcx = t349;

    // 0x140da8486: sub rsi, rdx
    rsi = t350;

    // 0x140da8489: mov r9, qword ptr [rbp - 0x58]
    r9 = v7690;

    // 0x140da848d: add r9, rsi
    r9 = t351;

    // 0x140da8490: add rdi, rsi
    rdi = t352;

    // 0x140da8493: add rax, qword ptr [rbp - 0x188]
    rax = t353;

    // 0x140da849a: sub rcx, rdx
    rcx = t354;

    // 0x140da849d: add rax, rdx
    rax = t355;

    // 0x140da84a0: mov rdx, r8
    rdx = v11632;

    // 0x140da84a3: mov r10, qword ptr [rbp - 8]
    r10 = v7761;

    // 0x140da84a7: imul rdx, r10
    rdx = t356;

    // 0x140da84ab: sub rcx, rdx
    rcx = t357;

    // 0x140da84ae: sub r8, rdx
    r8 = t358;

    // 0x140da84b1: mov rsi, r9
    rsi = v11666;

    // 0x140da84b4: sub rsi, rdx
    rsi = t359;

    // 0x140da84b7: sub rdi, rdx
    rdi = t360;

    // 0x140da84ba: add rax, rdx
    rax = t361;

    // 0x140da84bd: mov r14, qword ptr [rbp - 0x30]
    r14 = v8062;

    // 0x140da84c5: sub r8, rcx
    r8 = v11722;

    // 0x140da84c8: sub rsi, rcx
    rsi = v11732;

    // 0x140da84cb: sub rdi, rcx
    rdi = v11740;

    // 0x140da84ce: add rax, rcx
    rax = v11748;

    // 0x140da84d1: mov r11, qword ptr [rbp - 0x68]
    r11 = v8214;

    // 0x140da84d9: sub rsi, r8
    rsi = v11770;

    // 0x140da84dc: sub rdi, r8
    rdi = v11778;

    // 0x140da84df: add rax, r8
    rax = v11786;

    // 0x140da84e6: sub rdi, rsi
    rdi = v11808;

    // 0x140da84e9: add rax, rsi
    rax = v11816;

    // 0x140da84ec: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8632;

    // 0x140da84f4: add rax, rdi
    rax = v11836;

    // 0x140da8509: add rax, qword ptr [rbp - 0x148]
    rax = t362;

    // 0x140da851a: imul rcx, r13
    rcx = v11879;

    // 0x140da851e: add rax, rcx
    rax = t363;

    // 0x140da8521: imul rax, r10
    rax = t364;

    // 0x140da8525: sub rcx, rax
    rcx = t365;

    // 0x140da8528: mov rdx, rcx
    rdx = v11897;

    // 0x140da852b: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2792;

    // 0x140da8532: sub rdx, rdi
    rdx = t366;

    // 0x140da853f: add rsi, rdx
    rsi = t367;

    // 0x140da8542: add rcx, qword ptr [rbp - 0x130]
    rcx = t368;

    // 0x140da854d: sub rcx, rsi
    rcx = v11927;

    // 0x140da855a: add rdx, rcx
    rdx = t369;

    // 0x140da8567: imul rcx, r13
    rcx = v11957;

    // 0x140da856e: add rcx, rax
    rcx = t370;

    // 0x140da8571: add rcx, rsi
    rcx = v11971;

    // 0x140da857e: add rax, rcx
    rax = t371;

    // 0x140da8585: add rax, rdx
    rax = v11989;

    // 0x140da859d: add rax, qword ptr [rbp - 0x140]
    rax = t372;

    // 0x140da85b6: imul r8, r13
    r8 = v12042;

    // 0x140da85cf: imul rcx, r15
    rcx = v12067;

    // 0x140da85d3: mov rax, r13
    rax = v11313;

    // 0x140da85e0: imul rax, r9
    rax = v12081;

    // 0x140da85ea: imul r9, r10
    r9 = t373;

    // 0x140da85ee: sub r8, r9
    r8 = t374;

    // 0x140da85fb: add rdx, r8
    rdx = t375;

    // 0x140da8602: sub r8, rdx
    r8 = v12107;

    // 0x140da860f: add rsi, r8
    rsi = t376;

    // 0x140da8616: sub r8, rsi
    r8 = v12129;

    // 0x140da8623: add rdi, r8
    rdi = t377;

    // 0x140da862b: sub r8, rdi
    r8 = v12151;

    // 0x140da862e: mov r10, r8
    r10 = v12173;

    // 0x140da863b: add r8, r10
    r8 = t378;

    // 0x140da8649: add rax, r9
    rax = t379;

    // 0x140da864c: add rax, rdx
    rax = v12213;

    // 0x140da864f: add rax, rsi
    rax = v12221;

    // 0x140da8652: add rax, rdi
    rax = v12229;

    // 0x140da8655: add rax, r8
    rax = v12237;

    // 0x140da8662: add rcx, rax
    rcx = t380;

    // 0x140da8665: add rcx, qword ptr [rbp - 0x10]
    rcx = t381;

    // 0x140da8670: pop rbp
    rbp = v2057;

    // 0x14045759e: mov rsp, r12
    rsp = v11095;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11032;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11045;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11058;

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
    r9 = v10426;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11082;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11280;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11399;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11508;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11850;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404575ae: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t382;
    *(uint8_t*)0x7fff001fee4e = t383;
    *(uint8_t*)0x7fff001fee4d = t384;
    *(uint8_t*)0x7fff001fee4c = t385;
    *(uint8_t*)0x7fff001fee4b = t386;
    *(uint8_t*)0x7fff001fee4a = t387;
    *(uint8_t*)0x7fff001fee49 = t388;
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
    *(uint8_t*)0x7fff001fee77 = t389;
    *(uint8_t*)0x7fff001fee76 = t390;
    *(uint8_t*)0x7fff001fee75 = t391;
    *(uint8_t*)0x7fff001fee74 = t392;
    *(uint8_t*)0x7fff001fee73 = t393;
    *(uint8_t*)0x7fff001fee72 = t394;
    *(uint8_t*)0x7fff001fee71 = t395;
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
    *(uint8_t*)0x7fff001fee97 = t396;
    *(uint8_t*)0x7fff001fee96 = t397;
    *(uint8_t*)0x7fff001fee95 = t398;
    *(uint8_t*)0x7fff001fee94 = t399;
    *(uint8_t*)0x7fff001fee93 = t400;
    *(uint8_t*)0x7fff001fee92 = t401;
    *(uint8_t*)0x7fff001fee91 = t402;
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
    *(uint8_t*)0x7fff001feecf = t403;
    *(uint8_t*)0x7fff001feece = t404;
    *(uint8_t*)0x7fff001feecd = t405;
    *(uint8_t*)0x7fff001feecc = t406;
    *(uint8_t*)0x7fff001feecb = t407;
    *(uint8_t*)0x7fff001feeca = t408;
    *(uint8_t*)0x7fff001feec9 = t409;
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
    *(uint8_t*)0x7fff001fee27 = t410;
    *(uint8_t*)0x7fff001fee26 = t411;
    *(uint8_t*)0x7fff001fee25 = t412;
    *(uint8_t*)0x7fff001fee24 = t413;
    *(uint8_t*)0x7fff001fee23 = t414;
    *(uint8_t*)0x7fff001fee22 = t415;
    *(uint8_t*)0x7fff001fee21 = t416;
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
    *(uint8_t*)0x7fff001fef2f = t417;
    *(uint8_t*)0x7fff001fef2e = t418;
    *(uint8_t*)0x7fff001fef2d = t419;
    *(uint8_t*)0x7fff001fef2c = t420;
    *(uint8_t*)0x7fff001fef2b = t421;
    *(uint8_t*)0x7fff001fef2a = t422;
    *(uint8_t*)0x7fff001fef29 = t423;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t424;
    *(uint8_t*)0x7fff001fef3e = t425;
    *(uint8_t*)0x7fff001fef3d = t426;
    *(uint8_t*)0x7fff001fef3c = t427;
    *(uint8_t*)0x7fff001fef3b = t428;
    *(uint8_t*)0x7fff001fef3a = t429;
    *(uint8_t*)0x7fff001fef39 = t430;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t431;
    *(uint8_t*)0x7fff001fef46 = t432;
    *(uint8_t*)0x7fff001fef45 = t433;
    *(uint8_t*)0x7fff001fef44 = t434;
    *(uint8_t*)0x7fff001fef43 = t435;
    *(uint8_t*)0x7fff001fef42 = t436;
    *(uint8_t*)0x7fff001fef41 = t437;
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
    *(uint8_t*)0x7fff001fef67 = t438;
    *(uint8_t*)0x7fff001fef66 = t439;
    *(uint8_t*)0x7fff001fef65 = t440;
    *(uint8_t*)0x7fff001fef64 = t441;
    *(uint8_t*)0x7fff001fef63 = t442;
    *(uint8_t*)0x7fff001fef62 = t443;
    *(uint8_t*)0x7fff001fef61 = t444;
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
    *(uint8_t*)0x7fff001fef97 = t445;
    *(uint8_t*)0x7fff001fef96 = t446;
    *(uint8_t*)0x7fff001fef95 = t447;
    *(uint8_t*)0x7fff001fef94 = t448;
    *(uint8_t*)0x7fff001fef93 = t449;
    *(uint8_t*)0x7fff001fef92 = t450;
    *(uint8_t*)0x7fff001fef91 = t451;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t452;
    *(uint8_t*)0x7fff001fef9e = t453;
    *(uint8_t*)0x7fff001fef9d = t454;
    *(uint8_t*)0x7fff001fef9c = t455;
    *(uint8_t*)0x7fff001fef9b = t456;
    *(uint8_t*)0x7fff001fef9a = t457;
    *(uint8_t*)0x7fff001fef99 = t458;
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
    *(uint8_t*)0x7fff001fefb7 = t459;
    *(uint8_t*)0x7fff001fefb6 = t460;
    *(uint8_t*)0x7fff001fefb5 = t461;
    *(uint8_t*)0x7fff001fefb4 = t462;
    *(uint8_t*)0x7fff001fefb3 = t463;
    *(uint8_t*)0x7fff001fefb2 = t464;
    *(uint8_t*)0x7fff001fefb1 = t465;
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

    // 0x14044ca5a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141c21a8f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141c21aa0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140da6970: push rbp
    *(uint8_t*)0x7fff001fee37 = t438;
    *(uint8_t*)0x7fff001fee36 = t439;
    *(uint8_t*)0x7fff001fee35 = t440;
    *(uint8_t*)0x7fff001fee34 = t441;
    *(uint8_t*)0x7fff001fee33 = t442;
    *(uint8_t*)0x7fff001fee32 = t443;
    *(uint8_t*)0x7fff001fee31 = t444;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140da697f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x59;
    *(uint8_t*)0x7fff001fed1e = 0x59;
    *(uint8_t*)0x7fff001fed1d = 0xa0;
    *(uint8_t*)0x7fff001fed1c = 0xc6;
    *(uint8_t*)0x7fff001fed1b = 0xe7;
    *(uint8_t*)0x7fff001fed1a = 0xb9;
    *(uint8_t*)0x7fff001fed19 = 0xc0;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x140da698b: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t466;
    *(uint8_t*)0x7fff001fed6e = t467;
    *(uint8_t*)0x7fff001fed6d = t468;
    *(uint8_t*)0x7fff001fed6c = t469;
    *(uint8_t*)0x7fff001fed6b = t470;
    *(uint8_t*)0x7fff001fed6a = t471;
    *(uint8_t*)0x7fff001fed69 = t472;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x140da6997: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t473;
    *(uint8_t*)0x7fff001fed66 = t474;
    *(uint8_t*)0x7fff001fed65 = t475;
    *(uint8_t*)0x7fff001fed64 = t476;
    *(uint8_t*)0x7fff001fed63 = t477;
    *(uint8_t*)0x7fff001fed62 = t478;
    *(uint8_t*)0x7fff001fed61 = t479;
    *(uint64_t*)0x7fff001fed60 = v2818;

    // 0x140da69c5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf649bd0fdef2fab;

    // 0x140da69d7: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xf649bd0fdef2fac;

    // 0x140da6a03: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v2907;

    // 0x140da6a0e: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2875;

    // 0x140da6a1d: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t480;
    *(uint8_t*)0x7fff001fed56 = t481;
    *(uint8_t*)0x7fff001fed55 = t482;
    *(uint8_t*)0x7fff001fed54 = t483;
    *(uint8_t*)0x7fff001fed53 = t484;
    *(uint8_t*)0x7fff001fed52 = t485;
    *(uint8_t*)0x7fff001fed51 = t486;
    *(uint64_t*)0x7fff001fed50 = v2951;

    // 0x140da6a2c: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t487;
    *(uint8_t*)0x7fff001fedce = t488;
    *(uint8_t*)0x7fff001fedcd = t489;
    *(uint8_t*)0x7fff001fedcc = t490;
    *(uint8_t*)0x7fff001fedcb = t491;
    *(uint8_t*)0x7fff001fedca = t492;
    *(uint8_t*)0x7fff001fedc9 = t493;
    *(uint64_t*)0x7fff001fedc8 = v2964;

    // 0x140da6a38: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v2977;

    // 0x140da6a44: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t494;
    *(uint8_t*)0x7fff001fed46 = t495;
    *(uint8_t*)0x7fff001fed45 = t496;
    *(uint8_t*)0x7fff001fed44 = t497;
    *(uint8_t*)0x7fff001fed43 = t498;
    *(uint8_t*)0x7fff001fed42 = t499;
    *(uint8_t*)0x7fff001fed41 = t500;
    *(uint64_t*)0x7fff001fed40 = v2990;

    // 0x140da6a53: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3003;

    // 0x140da6a5f: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t501;
    *(uint8_t*)0x7fff001fedbe = t502;
    *(uint8_t*)0x7fff001fedbd = t503;
    *(uint8_t*)0x7fff001fedbc = t504;
    *(uint8_t*)0x7fff001fedbb = t505;
    *(uint8_t*)0x7fff001fedba = t506;
    *(uint8_t*)0x7fff001fedb9 = t507;
    *(uint64_t*)0x7fff001fedb8 = v3016;

    // 0x140da6a6b: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t508;
    *(uint8_t*)0x7fff001fed3e = t509;
    *(uint8_t*)0x7fff001fed3d = t510;
    *(uint8_t*)0x7fff001fed3c = t511;
    *(uint8_t*)0x7fff001fed3b = t512;
    *(uint8_t*)0x7fff001fed3a = t513;
    *(uint8_t*)0x7fff001fed39 = t514;
    *(uint64_t*)0x7fff001fed38 = v3029;

    // 0x140da6a7a: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t515;
    *(uint8_t*)0x7fff001fecc6 = t516;
    *(uint8_t*)0x7fff001fecc5 = t517;
    *(uint8_t*)0x7fff001fecc4 = t518;
    *(uint8_t*)0x7fff001fecc3 = t519;
    *(uint8_t*)0x7fff001fecc2 = t520;
    *(uint8_t*)0x7fff001fecc1 = t521;
    *(uint64_t*)0x7fff001fecc0 = v3042;

    // 0x140da6a89: mov qword ptr [rbp - 0x168], r15
    *(uint8_t*)0x7fff001feccf = t522;
    *(uint8_t*)0x7fff001fecce = t523;
    *(uint8_t*)0x7fff001feccd = t524;
    *(uint8_t*)0x7fff001feccc = t525;
    *(uint8_t*)0x7fff001feccb = t526;
    *(uint8_t*)0x7fff001fecca = t527;
    *(uint8_t*)0x7fff001fecc9 = t528;
    *(uint64_t*)0x7fff001fecc8 = v3055;

    // 0x140da6a98: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t529;
    *(uint8_t*)0x7fff001fecb6 = t530;
    *(uint8_t*)0x7fff001fecb5 = t531;
    *(uint8_t*)0x7fff001fecb4 = t532;
    *(uint8_t*)0x7fff001fecb3 = t533;
    *(uint8_t*)0x7fff001fecb2 = t534;
    *(uint8_t*)0x7fff001fecb1 = t535;
    *(uint64_t*)0x7fff001fecb0 = v3068;

    // 0x140da6ae4: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x6b;
    *(uint8_t*)0x7fff001fecbe = 0x26;
    *(uint8_t*)0x7fff001fecbd = 0x78;
    *(uint8_t*)0x7fff001fecbc = 0x8e;
    *(uint8_t*)0x7fff001fecbb = 0x23;
    *(uint8_t*)0x7fff001fecba = 0x88;
    *(uint8_t*)0x7fff001fecb9 = 0x79;
    *(uint64_t*)0x7fff001fecb8 = v3138;

    // 0x140da6af8: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x60;
    *(uint8_t*)0x7fff001fecae = 0x7c;
    *(uint8_t*)0x7fff001fecad = 0x78;
    *(uint8_t*)0x7fff001fecac = 0xc6;
    *(uint8_t*)0x7fff001fecab = 0xee;
    *(uint8_t*)0x7fff001fecaa = 0x5d;
    *(uint8_t*)0x7fff001feca9 = 0xe5;
    *(uint64_t*)0x7fff001feca8 = v3158;

    // 0x140da6b09: mov qword ptr [rdx + rax], rsi
    *(uint64_t*)0x7fff001fed30 = v3158;

    // 0x140da6b11: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3190;

    // 0x140da6b3f: cmp r11, rax
    *(bytes<0>*)<sym> = 0xcb6a49dff15e87ef;

    // 0x140da6b53: cmp r11, r8
    *(bytes<0>*)<sym> = 0xcb6a49dff15e87f0;

    // 0x140da6b5d: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v3261;

    // 0x140da6bae: cmp r11, r8
    *(bytes<0>*)<sym> = 0x8cb85c0c723bcc9a;

    // 0x140da6bbe: mov dword ptr [r8 + rdx], ebx
    *(uint8_t*)0x7fff001ff02b = 0x80;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x0;
    *(uint32_t*)0x7fff001ff028 = 0x80000000;

    // 0x140da6c06: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t536;
    *(uint8_t*)0x7fff001fecd6 = t537;
    *(uint8_t*)0x7fff001fecd5 = t538;
    *(uint8_t*)0x7fff001fecd4 = t539;
    *(uint8_t*)0x7fff001fecd3 = t540;
    *(uint8_t*)0x7fff001fecd2 = t541;
    *(uint8_t*)0x7fff001fecd1 = t542;
    *(uint64_t*)0x7fff001fecd0 = v3455;

    // 0x140da6c13: mov esi, r8d
    *(bytes<0>*)<sym> = t543;

    // 0x140da6c16: and esi, r9d
    *(bytes<0>*)<sym> = t544;

    // 0x140da6c19: lea ebx, [r8 + 1]
    *(bytes<0>*)<sym> = t545;

    // 0x140da6c1d: mov dword ptr [rbp - 0x10c], ebx
    *(uint8_t*)0x7fff001fed27 = t546;
    *(uint8_t*)0x7fff001fed26 = t547;
    *(uint8_t*)0x7fff001fed25 = t548;
    *(uint8_t*)0x7fff001fed24 = t549;
    *(uint32_t*)0x7fff001fed24 = v3483;

    // 0x140da6c23: and ebx, r9d
    *(bytes<0>*)<sym> = t550;

    // 0x140da6c2a: cmp esi, ebx
    *(bytes<0>*)<sym> = t551;

    // 0x140da6c2c: mov dword ptr [rbp - 0x108], ebx
    *(uint8_t*)0x7fff001fed2b = t552;
    *(uint8_t*)0x7fff001fed2a = t553;
    *(uint8_t*)0x7fff001fed29 = t554;
    *(uint8_t*)0x7fff001fed28 = t555;
    *(uint32_t*)0x7fff001fed28 = v3493;

    // 0x140da6c3b: add esi, r8d
    *(bytes<0>*)<sym> = t556;

    // 0x140da6c3e: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t557;
    *(uint8_t*)0x7fff001fecde = t558;
    *(uint8_t*)0x7fff001fecdd = t559;
    *(uint8_t*)0x7fff001fecdc = t560;
    *(uint8_t*)0x7fff001fecdb = t561;
    *(uint8_t*)0x7fff001fecda = t562;
    *(uint8_t*)0x7fff001fecd9 = t563;
    *(uint64_t*)0x7fff001fecd8 = v3528;

    // 0x140da6c45: shl esi, 0x1f
    *(bytes<0>*)<sym> = t564;

    // 0x140da6c48: or esi, ebx
    *(bytes<0>*)<sym> = t565;

    // 0x140da6c4a: mov dword ptr [rbp - 0x104], esi
    *(uint8_t*)0x7fff001fed2f = t566;
    *(uint8_t*)0x7fff001fed2e = t567;
    *(uint8_t*)0x7fff001fed2d = t568;
    *(uint8_t*)0x7fff001fed2c = t569;
    *(uint32_t*)0x7fff001fed2c = v3555;

    // 0x140da6c50: sub esi, edx
    *(bytes<0>*)<sym> = t570;

    // 0x140da6c52: add esi, 0xc0acd62d
    *(bytes<0>*)<sym> = t571;

    // 0x140da6c6d: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x4;
    *(uint32_t*)0x7fff001ff020 = 0x4;

    // 0x140da6c96: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3370;

    // 0x140da6ca2: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v2831;

    // 0x140da6cac: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3691;

    // 0x140da6cca: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x42;
    *(uint8_t*)0x7fff001fedf6 = 0xde;
    *(uint8_t*)0x7fff001fedf5 = 0x8a;
    *(uint8_t*)0x7fff001fedf4 = 0xe7;
    *(uint8_t*)0x7fff001fedf3 = 0x2f;
    *(uint8_t*)0x7fff001fedf2 = 0x3c;
    *(uint8_t*)0x7fff001fedf1 = 0x5;
    *(uint64_t*)0x7fff001fedf0 = v2833;

    // 0x140da6d27: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3846;

    // 0x140da6d55: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t572;
    *(uint8_t*)0x7fff001fedc6 = t573;
    *(uint8_t*)0x7fff001fedc5 = t574;
    *(uint8_t*)0x7fff001fedc4 = t575;
    *(uint8_t*)0x7fff001fedc3 = t576;
    *(uint8_t*)0x7fff001fedc2 = t577;
    *(uint8_t*)0x7fff001fedc1 = t578;
    *(uint64_t*)0x7fff001fedc0 = v3871;

    // 0x140da6d5f: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3882;

    // 0x140da6d6a: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3943;

    // 0x140da6d75: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3962;

    // 0x140da6d9f: lea r9d, [rdi + r10]
    *(bytes<0>*)<sym> = t579;

    // 0x140da6da3: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2673;

    // 0x140da6dbd: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v4062;

    // 0x140da6ddc: mov r15d, r10d
    *(bytes<0>*)<sym> = t579;

    // 0x140da6ddf: and r15d, ebx
    *(bytes<0>*)<sym> = t580;

    // 0x140da6de2: and r12d, ebx
    *(bytes<0>*)<sym> = t581;

    // 0x140da6de5: and r9d, ebx
    *(bytes<0>*)<sym> = t581;

    // 0x140da6df3: lea eax, [rsi + rdx]
    *(bytes<0>*)<sym> = t582;

    // 0x140da6df6: and edx, ebx
    *(bytes<0>*)<sym> = t583;

    // 0x140da6dfa: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140da6e03: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140da6e0f: and r12d, ebx
    *(bytes<0>*)<sym> = t584;

    // 0x140da6e17: and ebx, eax
    *(bytes<0>*)<sym> = t585;

    // 0x140da6e20: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t586;
    *(uint8_t*)0x7fff001fed4e = t587;
    *(uint8_t*)0x7fff001fed4d = t588;
    *(uint8_t*)0x7fff001fed4c = t589;
    *(uint8_t*)0x7fff001fed4b = t590;
    *(uint8_t*)0x7fff001fed4a = t591;
    *(uint8_t*)0x7fff001fed49 = t592;
    *(uint64_t*)0x7fff001fed48 = v4251;

    // 0x140da6e2b: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t593;
    *(uint8_t*)0x7fff001fed7e = t594;
    *(uint8_t*)0x7fff001fed7d = t595;
    *(uint8_t*)0x7fff001fed7c = t596;
    *(uint8_t*)0x7fff001fed7b = t597;
    *(uint8_t*)0x7fff001fed7a = t598;
    *(uint8_t*)0x7fff001fed79 = t599;
    *(uint64_t*)0x7fff001fed78 = v4269;

    // 0x140da6e34: cmp edx, r12d
    *(bytes<0>*)<sym> = t600;

    // 0x140da6e3f: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140da6e4c: or r9d, eax
    *(bytes<0>*)<sym> = t601;

    // 0x140da6e8b: cmp qword ptr [rbp - 0x58], rdx
    *(bytes<0>*)<sym> = v3943;

    // 0x140da6e9e: cmp r8, rdx
    *(bytes<0>*)<sym> = v4080;

    // 0x140da6ec0: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140da6ecd: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140da6ede: add esi, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t602;

    // 0x140da6ee6: add esi, r9d
    *(bytes<0>*)<sym> = t603;

    // 0x140da6f03: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t604;
    *(uint8_t*)0x7fff001fed76 = t605;
    *(uint8_t*)0x7fff001fed75 = t606;
    *(uint8_t*)0x7fff001fed74 = t607;
    *(uint8_t*)0x7fff001fed73 = t608;
    *(uint8_t*)0x7fff001fed72 = t609;
    *(uint8_t*)0x7fff001fed71 = t610;
    *(uint64_t*)0x7fff001fed70 = v4632;

    // 0x140da6f94: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140da6f9d: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140da6fd4: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140da6fdb: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140da6ff2: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140da7000: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140da701a: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5029;

    // 0x140da7049: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x95;
    *(uint8_t*)0x7fff001fed7e = 0x37;
    *(uint8_t*)0x7fff001fed7d = 0x66;
    *(uint8_t*)0x7fff001fed7c = 0x91;
    *(uint8_t*)0x7fff001fed7b = 0xa7;
    *(uint8_t*)0x7fff001fed7a = 0x60;
    *(uint8_t*)0x7fff001fed79 = 0xd9;
    *(uint64_t*)0x7fff001fed78 = v5098;

    // 0x140da706c: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001ff00f = t611;
    *(uint8_t*)0x7fff001ff00e = t612;
    *(uint8_t*)0x7fff001ff00d = t613;
    *(uint8_t*)0x7fff001ff00c = t614;
    *(uint8_t*)0x7fff001ff00b = t615;
    *(uint8_t*)0x7fff001ff00a = t616;
    *(uint8_t*)0x7fff001ff009 = t617;
    *(uint64_t*)0x7fff001ff008 = v5130;

    // 0x140da7186: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x285a32260175857e;

    // 0x140da718f: mov dword ptr [rbp - 0x30], ebx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x140da71cb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x266dded2df8bdb3f;

    // 0x140da720c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xeff50ef030fa6812;

    // 0x140da7217: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x140da7225: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5647;

    // 0x140da7233: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x25c6000;

    // 0x140da7241: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v5448;

    // 0x140da7261: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0xfe000000;

    // 0x140da7267: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x60;
    *(uint8_t*)0x7fff001fedc6 = 0x7c;
    *(uint8_t*)0x7fff001fedc5 = 0x78;
    *(uint8_t*)0x7fff001fedc4 = 0xc6;
    *(uint8_t*)0x7fff001fedc3 = 0xee;
    *(uint8_t*)0x7fff001fedc2 = 0x5d;
    *(uint8_t*)0x7fff001fedc1 = 0xe5;
    *(uint64_t*)0x7fff001fedc0 = v5261;

    // 0x140da728b: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0xfe5de5c6;

    // 0x140da7292: mov dword ptr [rbp - 0x58], edi
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x140da729d: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x1;

    // 0x140da72a8: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x140da72f4: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v5868;

    // 0x140da7315: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v5973;

    // 0x140da7332: mov dword ptr [rbp - 0xb0], ecx
    *(uint32_t*)0x7fff001fed80 = 0x31bb977;

    // 0x140da7338: cmp r14d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x4;

    // 0x140da735b: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140da7361: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x977;

    // 0x140da737a: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x31e31bc;

    // 0x140da7382: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x31e31bc;

    // 0x140da7394: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xfce1cc00;

    // 0x140da73a8: test r10d, 0x3fffc01
    *(bytes<0>*)<sym> = 0xe1cc00;

    // 0x140da73b8: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v6300;

    // 0x140da73c1: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140da73cd: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x3000000;

    // 0x140da73df: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x6;
    *(uint64_t*)0x7fff001fecf8 = v6379;

    // 0x140da73e6: cmp r15d, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140da74f4: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6714;

    // 0x140da753d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x18cba5053ad135ae;

    // 0x140da754a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6822;

    // 0x140da7642: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0xee;
    *(uint8_t*)0x7fff001fede2 = 0x5d;
    *(uint8_t*)0x7fff001fede1 = 0xe5;
    *(uint64_t*)0x7fff001fede0 = v6513;

    // 0x140da76d1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1efea38087ae6d37;

    // 0x140da76fe: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7335;

    // 0x140da77d6: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7572;

    // 0x140da77de: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7596;

    // 0x140da7814: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7648;

    // 0x140da781c: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0xfc;
    *(uint8_t*)0x7fff001fed16 = 0x1b;
    *(uint8_t*)0x7fff001fed15 = 0x82;
    *(uint8_t*)0x7fff001fed14 = 0x81;
    *(uint8_t*)0x7fff001fed13 = 0x79;
    *(uint8_t*)0x7fff001fed12 = 0xd7;
    *(uint8_t*)0x7fff001fed11 = 0xe0;
    *(uint64_t*)0x7fff001fed10 = v7661;

    // 0x140da782c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x60;
    *(uint8_t*)0x7fff001fedde = 0x7c;
    *(uint8_t*)0x7fff001feddd = 0x78;
    *(uint8_t*)0x7fff001feddc = 0xc6;
    *(uint8_t*)0x7fff001feddb = 0xee;
    *(uint8_t*)0x7fff001fedda = 0x5d;
    *(uint8_t*)0x7fff001fedd9 = 0xe5;
    *(uint64_t*)0x7fff001fedd8 = v7690;

    // 0x140da7862: mov qword ptr [r14 + rcx], r13
    *(uint8_t*)0x7fff001fed37 = 0xbb;
    *(uint8_t*)0x7fff001fed36 = 0x55;
    *(uint8_t*)0x7fff001fed35 = 0xc3;
    *(uint8_t*)0x7fff001fed34 = 0x8e;
    *(uint8_t*)0x7fff001fed33 = 0xfe;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0x14;
    *(uint64_t*)0x7fff001fed30 = v6988;

    // 0x140da7866: and r9d, r10d
    *(bytes<0>*)<sym> = t618;

    // 0x140da786c: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t619;
    *(uint8_t*)0x7fff001fee2e = t620;
    *(uint8_t*)0x7fff001fee2d = t621;
    *(uint8_t*)0x7fff001fee2c = t622;
    *(uint8_t*)0x7fff001fee2b = t623;
    *(uint8_t*)0x7fff001fee2a = t624;
    *(uint8_t*)0x7fff001fee29 = t625;
    *(uint64_t*)0x7fff001fee28 = v7761;

    // 0x140da78a6: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = t626;
    *(uint8_t*)0x7fff001fecee = t627;
    *(uint8_t*)0x7fff001feced = t628;
    *(uint8_t*)0x7fff001fecec = t629;
    *(uint8_t*)0x7fff001feceb = t630;
    *(uint8_t*)0x7fff001fecea = t631;
    *(uint8_t*)0x7fff001fece9 = t632;
    *(uint64_t*)0x7fff001fece8 = v7834;

    // 0x140da7968: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8062;

    // 0x140da79b5: cmp r14, rcx
    *(bytes<0>*)<sym> = t633;

    // 0x140da79e6: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8214;

    // 0x140da79f4: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = t634;
    *(uint8_t*)0x7fff001fecf6 = t635;
    *(uint8_t*)0x7fff001fecf5 = t636;
    *(uint8_t*)0x7fff001fecf4 = t637;
    *(uint8_t*)0x7fff001fecf3 = t638;
    *(uint8_t*)0x7fff001fecf2 = t639;
    *(uint8_t*)0x7fff001fecf1 = t640;
    *(uint64_t*)0x7fff001fecf0 = v8243;

    // 0x140da7a96: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8424;

    // 0x140da7aae: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x195459037ec58b2c;

    // 0x140da7af7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x75ed724e6dbd1b2a;

    // 0x140da7b37: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe90032597e71e565;

    // 0x140da7b4b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8632;

    // 0x140da7b7e: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x59;
    *(uint8_t*)0x7fff001fed06 = 0xe9;
    *(uint8_t*)0x7fff001fed05 = 0x47;
    *(uint8_t*)0x7fff001fed04 = 0x62;
    *(uint8_t*)0x7fff001fed03 = 0x8f;
    *(uint8_t*)0x7fff001fed02 = 0x54;
    *(uint8_t*)0x7fff001fed01 = 0x64;
    *(uint64_t*)0x7fff001fed00 = v8703;

    // 0x140da7bd4: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t641;
    *(uint8_t*)0x7fff001fee26 = t642;
    *(uint8_t*)0x7fff001fee25 = t643;
    *(uint8_t*)0x7fff001fee24 = t644;
    *(uint8_t*)0x7fff001fee23 = t645;
    *(uint8_t*)0x7fff001fee22 = t646;
    *(uint8_t*)0x7fff001fee21 = t647;
    *(uint64_t*)0x7fff001fee20 = v8827;

    // 0x140da7bf1: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x1;

    // 0x140da7d19: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t648;
    *(uint8_t*)0x7fff001fed6e = t649;
    *(uint8_t*)0x7fff001fed6d = t650;
    *(uint8_t*)0x7fff001fed6c = t651;
    *(uint8_t*)0x7fff001fed6b = t652;
    *(uint8_t*)0x7fff001fed6a = t653;
    *(uint8_t*)0x7fff001fed69 = t654;
    *(uint64_t*)0x7fff001fed68 = v9263;

    // 0x140da7de9: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t655;
    *(uint8_t*)0x7fff001fed66 = t656;
    *(uint8_t*)0x7fff001fed65 = t657;
    *(uint8_t*)0x7fff001fed64 = t658;
    *(uint8_t*)0x7fff001fed63 = t659;
    *(uint8_t*)0x7fff001fed62 = t660;
    *(uint8_t*)0x7fff001fed61 = t661;
    *(uint64_t*)0x7fff001fed60 = v9500;

    // 0x140da7e23: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x61;
    *(uint8_t*)0x7fff001fed5e = 0x7c;
    *(uint8_t*)0x7fff001fed5d = 0x6e;
    *(uint8_t*)0x7fff001fed5c = 0xe5;
    *(uint8_t*)0x7fff001fed5b = 0xde;
    *(uint8_t*)0x7fff001fed5a = 0x5c;
    *(uint8_t*)0x7fff001fed59 = 0x60;
    *(uint64_t*)0x7fff001fed58 = v9555;

    // 0x140da7ed5: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t662;
    *(uint8_t*)0x7fff001fee16 = t663;
    *(uint8_t*)0x7fff001fee15 = t664;
    *(uint8_t*)0x7fff001fee14 = t665;
    *(uint8_t*)0x7fff001fee13 = t666;
    *(uint8_t*)0x7fff001fee12 = t667;
    *(uint8_t*)0x7fff001fee11 = t668;
    *(uint64_t*)0x7fff001fee10 = v9739;

    // 0x140da7ee9: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9779;

    // 0x140da7ef7: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t669;
    *(uint8_t*)0x7fff001fed96 = t670;
    *(uint8_t*)0x7fff001fed95 = t671;
    *(uint8_t*)0x7fff001fed94 = t672;
    *(uint8_t*)0x7fff001fed93 = t673;
    *(uint8_t*)0x7fff001fed92 = t674;
    *(uint8_t*)0x7fff001fed91 = t675;
    *(uint64_t*)0x7fff001fed90 = v9801;

    // 0x140da7f24: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t676;
    *(uint8_t*)0x7fff001fed9e = t677;
    *(uint8_t*)0x7fff001fed9d = t678;
    *(uint8_t*)0x7fff001fed9c = t679;
    *(uint8_t*)0x7fff001fed9b = t680;
    *(uint8_t*)0x7fff001fed9a = t681;
    *(uint8_t*)0x7fff001fed99 = t682;
    *(uint64_t*)0x7fff001fed98 = v9843;

    // 0x140da7f39: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t683;
    *(uint8_t*)0x7fff001feda6 = t684;
    *(uint8_t*)0x7fff001feda5 = t685;
    *(uint8_t*)0x7fff001feda4 = t686;
    *(uint8_t*)0x7fff001feda3 = t687;
    *(uint8_t*)0x7fff001feda2 = t688;
    *(uint8_t*)0x7fff001feda1 = t689;
    *(uint64_t*)0x7fff001feda0 = v9860;

    // 0x140da7f5a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xf6;
    *(uint8_t*)0x7fff001fed46 = 0xde;
    *(uint8_t*)0x7fff001fed45 = 0x5a;
    *(uint8_t*)0x7fff001fed44 = 0x16;
    *(uint8_t*)0x7fff001fed43 = 0x2e;
    *(uint8_t*)0x7fff001fed42 = 0x23;
    *(uint8_t*)0x7fff001fed41 = 0xd9;
    *(uint64_t*)0x7fff001fed40 = v9887;

    // 0x140da7f8a: or eax, r13d
    *(bytes<0>*)<sym> = t690;

    // 0x140da7f8d: lea r11d, [rbx + r13]
    *(bytes<0>*)<sym> = t691;

    // 0x140da7f94: sub r11d, eax
    *(bytes<0>*)<sym> = t692;

    // 0x140da7f9b: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t693;
    *(uint8_t*)0x7fff001fedae = t694;
    *(uint8_t*)0x7fff001fedad = t695;
    *(uint8_t*)0x7fff001fedac = t696;
    *(uint8_t*)0x7fff001fedab = t697;
    *(uint8_t*)0x7fff001fedaa = t698;
    *(uint8_t*)0x7fff001feda9 = t699;
    *(uint64_t*)0x7fff001feda8 = v9979;

    // 0x140da7fab: and ebx, eax
    *(bytes<0>*)<sym> = t700;

    // 0x140da7fad: and r11d, eax
    *(bytes<0>*)<sym> = t701;

    // 0x140da7fca: lea r10d, [rax + rsi]
    *(bytes<0>*)<sym> = t702;

    // 0x140da7fce: or eax, esi
    *(bytes<0>*)<sym> = t703;

    // 0x140da7fd2: cmp ecx, ebx
    *(bytes<0>*)<sym> = t704;

    // 0x140da7fd9: cmp r11d, ebx
    *(bytes<0>*)<sym> = t705;

    // 0x140da7fdf: add r10d, edx
    *(bytes<0>*)<sym> = t706;

    // 0x140da7fe5: and ebx, r14d
    *(bytes<0>*)<sym> = t707;

    // 0x140da7fe8: sub r10d, eax
    *(bytes<0>*)<sym> = t708;

    // 0x140da7feb: sub r10d, ecx
    *(bytes<0>*)<sym> = t709;

    // 0x140da7fee: and r14d, r10d
    *(bytes<0>*)<sym> = t710;

    // 0x140da8006: cmp r15d, ebx
    *(bytes<0>*)<sym> = t711;

    // 0x140da800d: add esi, edx
    *(bytes<0>*)<sym> = t712;

    // 0x140da800f: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t713;

    // 0x140da801f: cmp r14d, ebx
    *(bytes<0>*)<sym> = t714;

    // 0x140da8025: add eax, ecx
    *(bytes<0>*)<sym> = t715;

    // 0x140da8027: neg eax
    *(bytes<0>*)<sym> = t716;

    // 0x140da8029: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = t717;

    // 0x140da804e: movzx ecx, dil
    *(bytes<0>*)<sym> = t718;
    *(bytes<0>*)<sym> = t719;

    // 0x140da8148: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t720;
    *(uint8_t*)0x7fff001fedee = t721;
    *(uint8_t*)0x7fff001feded = t722;
    *(uint8_t*)0x7fff001fedec = t723;
    *(uint8_t*)0x7fff001fedeb = t724;
    *(uint8_t*)0x7fff001fedea = t725;
    *(uint8_t*)0x7fff001fede9 = t726;
    *(uint64_t*)0x7fff001fede8 = v10650;

    // 0x140da8179: shr edx, 0x1e
    *(bytes<0>*)<sym> = t727;

    // 0x140da8183: lea ecx, [r14 + r14]
    *(bytes<0>*)<sym> = t728;

    // 0x140da8189: movzx edx, dl
    *(bytes<0>*)<sym> = t729;
    *(bytes<0>*)<sym> = t730;

    // 0x140da818c: shl edx, 0x1e
    *(bytes<0>*)<sym> = t731;

    // 0x140da818f: sar edx, 0x1e
    *(bytes<0>*)<sym> = t732;

    // 0x140da8192: lea ebx, [rdx*8]
    *(bytes<0>*)<sym> = t733;

    // 0x140da819e: and ebx, ecx
    *(bytes<0>*)<sym> = t734;

    // 0x140da81a0: and edx, ecx
    *(bytes<0>*)<sym> = t735;

    // 0x140da81ac: shr ecx, 0x1b
    *(bytes<0>*)<sym> = t736;

    // 0x140da81af: and ecx, 7
    *(bytes<0>*)<sym> = t737;

    // 0x140da81b5: shl r9d, 0xf
    *(bytes<0>*)<sym> = t738;

    // 0x140da81b9: or r9d, ebx
    *(bytes<0>*)<sym> = t739;

    // 0x140da81bf: or r9d, ecx
    *(bytes<0>*)<sym> = t740;

    // 0x140da81da: and esi, 0x7fff
    *(bytes<0>*)<sym> = t741;

    // 0x140da81e0: shl esi, 3
    *(bytes<0>*)<sym> = t742;

    // 0x140da81e3: and edi, 0x7ff8000
    *(bytes<0>*)<sym> = t743;

    // 0x140da81e9: lea edi, [rsi + rdi*8]
    *(bytes<0>*)<sym> = t744;

    // 0x140da81ec: and r8d, 0x3ffffff8
    *(bytes<0>*)<sym> = t745;

    // 0x140da81f3: cmp edi, esi
    *(bytes<0>*)<sym> = t746;

    // 0x140da81f5: adc r9d, 0
    *(bytes<0>*)<sym> = t747;

    // 0x140da81fc: shl r9d, 0x1e
    *(bytes<0>*)<sym> = t748;

    // 0x140da8200: lea esi, [r9 + rdi]
    *(bytes<0>*)<sym> = t749;

    // 0x140da8204: add esi, 0xc
    *(bytes<0>*)<sym> = t750;

    // 0x140da8207: and r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t751;

    // 0x140da820e: and esi, 0x7ffffffc
    *(bytes<0>*)<sym> = t752;

    // 0x140da8216: cmp esi, 0xc
    *(bytes<0>*)<sym> = t753;

    // 0x140da8220: shr r11d, 1
    *(bytes<0>*)<sym> = t754;

    // 0x140da822d: movzx r14d, r9b
    *(bytes<0>*)<sym> = t755;
    *(bytes<0>*)<sym> = t756;

    // 0x140da8231: and r14d, 0xf
    *(bytes<0>*)<sym> = t757;

    // 0x140da8235: shr edx, 0xf
    *(bytes<0>*)<sym> = t758;

    // 0x140da823b: cmp ebx, r8d
    *(bytes<0>*)<sym> = t759;

    // 0x140da8242: cmp r10d, r8d
    *(bytes<0>*)<sym> = t760;

    // 0x140da8250: mov qword ptr [r8], r10
    *(uint8_t*)0x7fff001fee47 = t761;
    *(uint8_t*)0x7fff001fee46 = t762;
    *(uint8_t*)0x7fff001fee45 = t763;
    *(uint8_t*)0x7fff001fee44 = t764;
    *(uint8_t*)0x7fff001fee43 = t765;
    *(uint8_t*)0x7fff001fee42 = t766;
    *(uint8_t*)0x7fff001fee41 = t767;
    *(uint64_t*)0x7fff001fee40 = v11019;

    // 0x140da825a: mov qword ptr [r8 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t768;
    *(uint8_t*)0x7fff001fee4e = t769;
    *(uint8_t*)0x7fff001fee4d = t770;
    *(uint8_t*)0x7fff001fee4c = t771;
    *(uint8_t*)0x7fff001fee4b = t772;
    *(uint8_t*)0x7fff001fee4a = t773;
    *(uint8_t*)0x7fff001fee49 = t774;
    *(uint64_t*)0x7fff001fee48 = v11032;

    // 0x140da8265: mov qword ptr [r8 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t775;
    *(uint8_t*)0x7fff001fee76 = t776;
    *(uint8_t*)0x7fff001fee75 = t777;
    *(uint8_t*)0x7fff001fee74 = t778;
    *(uint8_t*)0x7fff001fee73 = t779;
    *(uint8_t*)0x7fff001fee72 = t780;
    *(uint8_t*)0x7fff001fee71 = t781;
    *(uint64_t*)0x7fff001fee70 = v11045;

    // 0x140da8270: mov qword ptr [r8 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t782;
    *(uint8_t*)0x7fff001fee96 = t783;
    *(uint8_t*)0x7fff001fee95 = t784;
    *(uint8_t*)0x7fff001fee94 = t785;
    *(uint8_t*)0x7fff001fee93 = t786;
    *(uint8_t*)0x7fff001fee92 = t787;
    *(uint8_t*)0x7fff001fee91 = t788;
    *(uint64_t*)0x7fff001fee90 = v11058;

    // 0x140da8274: mov qword ptr [r8 + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t789;
    *(uint8_t*)0x7fff001fef2e = t790;
    *(uint8_t*)0x7fff001fef2d = t791;
    *(uint8_t*)0x7fff001fef2c = t792;
    *(uint8_t*)0x7fff001fef2b = t793;
    *(uint8_t*)0x7fff001fef2a = t794;
    *(uint8_t*)0x7fff001fef29 = t795;
    *(uint64_t*)0x7fff001fef28 = v10426;

    // 0x140da827f: mov qword ptr [r8 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t796;
    *(uint8_t*)0x7fff001fef36 = t797;
    *(uint8_t*)0x7fff001fef35 = t798;
    *(uint8_t*)0x7fff001fef34 = t799;
    *(uint8_t*)0x7fff001fef33 = t800;
    *(uint8_t*)0x7fff001fef32 = t801;
    *(uint8_t*)0x7fff001fef31 = t802;
    *(uint64_t*)0x7fff001fef30 = v11082;

    // 0x140da8289: lea edx, [rdx + r14*8]
    *(bytes<0>*)<sym> = t803;

    // 0x140da828d: adc r9d, edx
    *(bytes<0>*)<sym> = t804;

    // 0x140da8293: shl edx, 0x1d
    *(bytes<0>*)<sym> = t805;

    // 0x140da8296: add edx, r11d
    *(bytes<0>*)<sym> = t806;

    // 0x140da8299: add edx, edi
    *(bytes<0>*)<sym> = t807;

    // 0x140da82a9: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t808;

    // 0x140da82c5: movzx esi, dil
    *(bytes<0>*)<sym> = t809;
    *(bytes<0>*)<sym> = t810;

    // 0x140da82ff: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t811;
    *(uint8_t*)0x7fff001fef3e = t812;
    *(uint8_t*)0x7fff001fef3d = t813;
    *(uint8_t*)0x7fff001fef3c = t814;
    *(uint8_t*)0x7fff001fef3b = t815;
    *(uint8_t*)0x7fff001fef3a = t816;
    *(uint8_t*)0x7fff001fef39 = t817;
    *(uint64_t*)0x7fff001fef38 = v11280;

    // 0x140da838b: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t818;
    *(uint8_t*)0x7fff001fef66 = t819;
    *(uint8_t*)0x7fff001fef65 = t820;
    *(uint8_t*)0x7fff001fef64 = t821;
    *(uint8_t*)0x7fff001fef63 = t822;
    *(uint8_t*)0x7fff001fef62 = t823;
    *(uint8_t*)0x7fff001fef61 = t824;
    *(uint64_t*)0x7fff001fef60 = v11399;

    // 0x140da83fe: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t825;
    *(uint8_t*)0x7fff001fef9e = t826;
    *(uint8_t*)0x7fff001fef9d = t827;
    *(uint8_t*)0x7fff001fef9c = t828;
    *(uint8_t*)0x7fff001fef9b = t829;
    *(uint8_t*)0x7fff001fef9a = t830;
    *(uint8_t*)0x7fff001fef99 = t831;
    *(uint64_t*)0x7fff001fef98 = v11508;

    // 0x140da84f7: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t832;
    *(uint8_t*)0x7fff001fefb6 = t833;
    *(uint8_t*)0x7fff001fefb5 = t834;
    *(uint8_t*)0x7fff001fefb4 = t835;
    *(uint8_t*)0x7fff001fefb3 = t836;
    *(uint8_t*)0x7fff001fefb2 = t837;
    *(uint8_t*)0x7fff001fefb1 = t838;
    *(uint64_t*)0x7fff001fefb0 = v11850;

    // 0x140da8588: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t839;
    *(uint8_t*)0x7fff001fefde = t840;
    *(uint8_t*)0x7fff001fefdd = t841;
    *(uint8_t*)0x7fff001fefdc = t842;
    *(uint8_t*)0x7fff001fefdb = t843;
    *(uint8_t*)0x7fff001fefda = t844;
    *(uint8_t*)0x7fff001fefd9 = t845;
    *(uint64_t*)0x7fff001fefd8 = v12001;

    // 0x140da85ba: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t846;
    *(uint8_t*)0x7fff001fefe6 = t847;
    *(uint8_t*)0x7fff001fefe5 = t848;
    *(uint8_t*)0x7fff001fefe4 = t849;
    *(uint8_t*)0x7fff001fefe3 = t850;
    *(uint8_t*)0x7fff001fefe2 = t851;
    *(uint8_t*)0x7fff001fefe1 = t852;
    *(uint64_t*)0x7fff001fefe0 = v12030;

    // 0x1404575a1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x75;
    *(uint64_t*)0x7fff001fee38 = 0x1404575a6;

    // 0x1404575ae: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x75;
    *(uint64_t*)0x7fff001feff8 = 0x1404575b2;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;
```
