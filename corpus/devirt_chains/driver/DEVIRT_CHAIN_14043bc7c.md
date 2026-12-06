# Devirtualized pseudocode — chain driver_14043bc7c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043bc7c` |
| seed | `0x90b3b2d1424975dd` |
| insns_emulated | `4000` |
| expected_insns | `6200` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14178387d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3506 |
| raw mem_writes | 3462 |
| stmts after lifting | 6968 |
| constant-only writes before fold | 4643 |
| constant-only writes after fold  | 4643 |
| byte-stores coalesced | 381 |
| stmts killed by DCE | 3645 |
| CSE duplicate RHS avoided | 35 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x1
   rdx = 0x98e058bc
   r12 = 0x150a3c13cbf01044
   r13 = 0x0
   rsp = 0x7fff001fec80
   rip = 0x141783880
```

## CSE common sub-expressions

```
    t1 = (v3119 ^ v3117)
    t2 = (v3123 * v3117)
    t3 = (v3134 >> 0x3c)
    t4 = (v3160 >> 0xa)
    t5 = zext<?>(v3171)
    t6 = (v3164 >> (zext<64>(extract<7:0>(v3136)) & 0x3f))
    t7 = (v3174 ^ v3130)
    t8 = (v3197 * v3117)
    t9 = (v3210 ^ v3208)
   t10 = (v3212 * v3208)
   t11 = (v3223 >> 0x3c)
   t12 = (v3232 >> 0xa)
   t13 = zext<?>(v3243)
   t14 = (v3236 >> (zext<64>(extract<7:0>(v3225)) & 0x3f))
   t15 = (v3246 ^ v3219)
   t16 = (v3253 * v3208)
   t17 = (v3204 ^ v3260)
   t18 = concat(extract<63:8>(v3260), ((v3281 == 1) ? 0x1 : 0x0))
   t19 = (v3291 ^ v3289)
   t20 = (v3304 * v3289)
   t21 = (v3315 >> 0x3c)
   t22 = (v3324 >> 0xa)
   t23 = zext<?>(v3339)
   t24 = (v3332 >> (zext<64>(extract<7:0>(v3317)) & 0x3f))
   t25 = (v3342 ^ v3311)
   t26 = (v3349 * v3289)
   t27 = (v3356 ^ v3271)
   t28 = concat(0x0, ((v3395 == 1) ? 0x1 : 0x0))
   t29 = (v3414 ^ v3412)
   t30 = (v3416 * v3412)
   t31 = (v3427 >> 0x3c)
   t32 = (v3436 >> 0xa)
   t33 = zext<?>(v3447)
   t34 = (v3440 >> (zext<64>(extract<7:0>(v3429)) & 0x3f))
   t35 = (v3450 ^ v3423)
   t36 = (v3457 * v3412)
   t37 = zext<?>(v3468)
   t38 = concat(extract<63:8>(v3469), (((v3281 == 1) ? 0x1 : 0x0) & ((v3395 == 1) ? 0x1 : 0x0)))
   t39 = concat(extract<63:8>(v3469), 0x0)
   t40 = (v3464 ^ v3367)
   t41 = concat(0x0, ((v3500 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v6701)
   t43 = zext<?>(v6712)
   t44 = zext<?>(v6725)
   t45 = (v6774 - v6772)
   t46 = (v6799 - v6772)
   t47 = (v7694 ^ v7690)
   t48 = (v7696 * v7690)
   t49 = (v7707 >> 0x3c)
   t50 = (v7716 >> 0x34)
   t51 = zext<?>(v7729)
   t52 = (v7722 >> (zext<64>(extract<7:0>(v7709)) & 0x3f))
   t53 = (v7732 ^ v7703)
   t54 = (v7739 * v7690)
   t55 = (v7752 ^ v7750)
   t56 = (v7754 * v7750)
   t57 = (v7765 >> 0x3c)
   t58 = (v7774 >> 0x34)
   t59 = zext<?>(v7785)
   t60 = (v7778 >> (zext<64>(extract<7:0>(v7767)) & 0x3f))
   t61 = (v7788 ^ v7761)
   t62 = (v7795 * v7750)
   t63 = (v7746 ^ v7802)
   t64 = (v7813 ^ v7806)
   t65 = (v7835 ^ v7833)
   t66 = (v7837 * v7833)
   t67 = (v7848 >> 0x3c)
   t68 = (v7857 >> 0x34)
   t69 = zext<?>(v7868)
   t70 = (v7861 >> (zext<64>(extract<7:0>(v7850)) & 0x3f))
   t71 = (v7871 ^ v7844)
   t72 = (v7878 * v7833)
   t73 = (v7885 ^ v7802)
   t74 = (v7900 ^ v7893)
   t75 = concat(0x0, ((v7914 == 1) ? 0x1 : 0x0))
   t76 = (v7931 ^ v7929)
   t77 = (v7933 * v7929)
   t78 = (v7944 >> 0x3c)
   t79 = (v7953 >> 0x34)
   t80 = zext<?>(v7964)
   t81 = (v7957 >> (zext<64>(extract<7:0>(v7946)) & 0x3f))
   t82 = (v7967 ^ v7940)
   t83 = (v7974 * v7929)
   t84 = (v7981 ^ v7802)
   t85 = (v7992 ^ v7985)
   t86 = (v7909 | v7815)
   t87 = (v8012 | v7994)
   t88 = concat(0x0, ((v8024 == 0) ? 0x1 : 0x0))
   t89 = (v8191 ^ v8187)
   t90 = (v8193 * v8187)
   t91 = (v8204 >> 0x3c)
   t92 = concat(extract<63:8>(v7940), 0x7c)
   t93 = zext<?>(v8217)
   t94 = (v8213 >> 0x3c)
   t95 = zext<?>(v8227)
   t96 = (v8220 >> (zext<64>(extract<7:0>(v8206)) & 0x3f))
   t97 = (v8230 ^ v8200)
   t98 = (v8237 * v8187)
   t99 = (v8250 ^ v8248)
  t100 = (v8252 * v8248)
  t101 = (v8263 >> 0x3c)
  t102 = zext<?>(v8274)
  t103 = (v8272 >> 0x3c)
  t104 = zext<?>(v8284)
  t105 = (v8277 >> (zext<64>(extract<7:0>(v8265)) & 0x3f))
  t106 = (v8287 ^ v8259)
  t107 = (v8294 * v8248)
  t108 = (v8301 ^ v8244)
  t109 = (v8312 ^ v8305)
  t110 = (v8323 ^ v8321)
  t111 = (v8325 * v8321)
  t112 = (v8336 >> 0x3c)
  t113 = zext<?>(v8347)
  t114 = (v8345 >> 0x3c)
  t115 = zext<?>(v8357)
  t116 = (v8350 >> (zext<64>(extract<7:0>(v8338)) & 0x3f))
  t117 = (v8360 ^ v8332)
  t118 = (v8367 * v8321)
  t119 = (v8374 ^ v8244)
  t120 = (v8385 ^ v8378)
  t121 = (v8387 | v8314)
  t122 = (v8403 ^ v8401)
  t123 = (v8405 * v8401)
  t124 = (v8416 >> 0x3c)
  t125 = zext<?>(v8429)
  t126 = (v8425 >> 0x3c)
  t127 = zext<?>(v8439)
  t128 = (v8432 >> (zext<64>(extract<7:0>(v8418)) & 0x3f))
  t129 = (v8442 ^ v8427)
  t130 = (v8449 * v8401)
  t131 = (v8456 ^ v8244)
  t132 = (v8467 ^ v8460)
  t133 = (v8469 | v8394)
  t134 = zext<?>(v8492)
  t135 = zext<?>(v8511)
  t136 = concat(0x0, ((v8485 == 0) ? 0x1 : 0x0))
  t137 = zext<?>(v8585)
  t138 = (v8715 ^ v8711)
  t139 = (v8717 * v8711)
  t140 = (v8728 >> 0x3c)
  t141 = (v8737 >> 0xa)
  t142 = zext<?>(v8748)
  t143 = (v8741 >> (zext<64>(extract<7:0>(v8730)) & 0x3f))
  t144 = (v8751 ^ v8724)
  t145 = (v8768 * v8711)
  t146 = (v8775 ^ v3271)
  t147 = (v8844 + v8836)
  t148 = (v8917 & v8913)
  t149 = (v8919 + v8919)
  t150 = (v8913 + v8713)
  t151 = (v8934 - v8926)
  t152 = (v8954 & v8952)
  t153 = (v8942 & v8952)
  t154 = (v8944 & v8952)
  t155 = (v8977 >> 0x23)
  t156 = (v8915 >> 0x22)
  t157 = zext<?>(v8993)
  t158 = concat(0x0, (((~(v9010) & ~(v9014)) == 1) ? 0x1 : 0x0))
  t159 = zext<?>(v9035)
  t160 = zext<?>(v9057)
  t161 = zext<?>(v9089)
  t162 = zext<?>(v9098)
  t163 = (v9099 << 0x23)
  t164 = (v9107 | v8970)
  t165 = (v9121 - v9114)
  t166 = (v9149 | v7815)
  t167 = concat(0x0, ((v9156 == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v9162)
  t169 = (v9179 | v9170)
  t170 = (v9220 * v9202)
  t171 = (v9222 + v9114)
  t172 = (v9163 | v9133)
  t173 = -(v9581)
  t174 = (v9607 * v9600)
  t175 = (v9609 + v9581)
  t176 = (v9571 - v9615)
  t177 = -(v9615)
  t178 = (v9583 - v9655)
  t179 = (v9908 - v9910)
  t180 = (v9920 + v9910)
  t181 = (v9932 + v9910)
  t182 = (v9934 + v9904)
  t183 = (v9956 + v9950)
  t184 = (v10324 + v9581)
  t185 = (v10326 + 0x8)
  t186 = concat(0x0, ((v10345 == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v10363)
  t188 = (v10364 << 0x23)
  t189 = (v10351 + v10372)
  t190 = (v10379 + 0x8)
  t191 = (v10395 - v10387)
  t192 = (v10397 * v9202)
  t193 = (v10405 + v10387)
  t194 = zext<?>(v10470)
  t195 = concat(extract<63:8>(v10471), (((v3500 == 1) ? 0x1 : 0x0) & ((v3281 == 1) ? 0x1 : 0x0)))
  t196 = concat(extract<63:8>(v10471), 0x0)
  t197 = (v10564 * v10566)
  t198 = (v10566 - v10387)
  t199 = (v9613 * v10572)
  t200 = (v10387 + v10580)
  t201 = (v10592 - v10584)
  t202 = (v10568 - v10584)
  t203 = (v10572 - v10632)
  t204 = (v11844 ^ v11842)
  t205 = (v11848 * v11842)
  t206 = (v11859 >> 0x3c)
  t207 = (v11885 >> 0x20)
  t208 = zext<?>(v11896)
  t209 = (v11889 >> (zext<64>(extract<7:0>(v11861)) & 0x3f))
  t210 = (v11899 ^ v11855)
  t211 = (v11906 * v11842)
  t212 = (v11919 ^ v11917)
  t213 = (v11921 * v11917)
  t214 = (v11932 >> 0x3c)
  t215 = (v11941 >> 0x20)
  t216 = zext<?>(v11952)
  t217 = (v11945 >> (zext<64>(extract<7:0>(v11934)) & 0x3f))
  t218 = (v11955 ^ v11928)
  t219 = (v11962 * v11917)
  t220 = (v11913 ^ v11969)
  t221 = concat(0x0, ((v12015 == 1) ? 0x1 : 0x0))
  t222 = (v12045 ^ v12030)
  t223 = (v12047 * v12030)
  t224 = (v12058 >> 0x3c)
  t225 = (v12067 >> 0x20)
  t226 = zext<?>(v12082)
  t227 = (v12075 >> (zext<64>(extract<7:0>(v12060)) & 0x3f))
  t228 = (v12085 ^ v12054)
  t229 = (v12092 * v12030)
  t230 = (v12099 ^ v11969)
  t231 = concat(0x5c8f48a546d691, ((v12131 == 1) ? 0x1 : 0x0))
  t232 = (v12145 ^ v12143)
  t233 = (v12147 * v12143)
  t234 = (v12158 >> 0x3c)
  t235 = (v12167 >> 0x20)
  t236 = zext<?>(v12178)
  t237 = (v12171 >> (zext<64>(extract<7:0>(v12160)) & 0x3f))
  t238 = (v12181 ^ v12154)
  t239 = (v12188 * v12143)
  t240 = zext<?>(v12199)
  t241 = concat(extract<63:8>(v12200), (((v12015 == 1) ? 0x1 : 0x0) & ((v12131 == 1) ? 0x1 : 0x0)))
  t242 = concat(extract<63:8>(v12200), ((((v12015 == 1) ? 0x1 : 0x0) & ((v12131 == 1) ? 0x1 : 0x0)) & 0x1))
  t243 = (v12195 ^ v12103)
  t244 = concat(0x0, ((v12238 == 1) ? 0x1 : 0x0))
  t245 = zext<?>(v12564)
  t246 = zext<?>(v12567)
  t247 = (v13141 * v13134)
  t248 = (v13147 + v13143)
  t249 = concat(0x0, ((v12238 == 0) ? 0x1 : 0x0))
  t250 = concat(extract<63:8>(v13149), ((v12131 == 0) ? 0x1 : 0x0))
  t251 = concat(extract<63:8>(v13149), (((v12131 == 0) ? 0x1 : 0x0) | ((v12015 == 0) ? 0x1 : 0x0)))
  t252 = concat(extract<63:8>(v13149), ((((v12131 == 0) ? 0x1 : 0x0) | ((v12015 == 0) ? 0x1 : 0x0)) | ((v12238 == 0) ? 0x1 : 0x0)))
  t253 = zext<?>(v13183)
  t254 = (v13218 * v13211)
  t255 = (v13224 + v13220)
  t256 = (v13157 * v9760)
  t257 = zext<?>(v15424)
  t258 = zext<?>(v15427)
  t259 = zext<?>(v15448)
  t260 = zext<?>(v15736)
  t261 = zext<?>(v15745)
  t262 = zext<?>(v15748)
  t263 = (v19807 ^ v19805)
  t264 = (v19809 * v19805)
  t265 = (v19820 >> 0x3c)
  t266 = concat(extract<63:8>(v19816), 0x20)
  t267 = (v19829 >> 0x20)
  t268 = zext<?>(v19842)
  t269 = (v19835 >> (zext<64>(extract<7:0>(v19822)) & 0x3f))
  t270 = (v19845 ^ v19831)
  t271 = (v19852 * v19805)
  t272 = (v19859 ^ v11969)
  t273 = (v19939 - v19931)
  t274 = (v19949 + v19941)
  t275 = (v19951 * v12568)
  t276 = (v19959 + v19931)
  t277 = (v19971 - v19963)
  t278 = (v20000 - v19998)
  t279 = (v20070 - v20016)
  t280 = (v20091 - v19963)
  t281 = (v20147 + v20139)
  t282 = (v19963 + v13297)
  t283 = (v20189 + v20181)
  t284 = (v20282 - v20273)
  t285 = (v20284 + v20292)
  t286 = (v20469 & v20280)
  t287 = (v20480 | v20471)
  t288 = (v20494 * v20487)
  t289 = (v20273 + v20309)
  t290 = (v20496 - v20500)
  t291 = (v20508 + v20516)
  t292 = (v20294 - v20309)
  t293 = (v20554 + v20546)
  t294 = (v20591 & 0xffffffffffffff00)
  t295 = (v20600 | v20593)
  t296 = (v20609 * v20602)
  t297 = (v20611 - v20589)
  t298 = (v20627 * v20589)
  t299 = (v20629 - v20623)
  t300 = (v20633 * v12568)
  t301 = (v20623 + v20589)
  t302 = (v20623 + v20641)
  t303 = -(v20649)
  t304 = (v20665 - v20647)
  t305 = (v20647 - v20675)
  t306 = (v20685 + v20675)
  t307 = (v20697 * v20689)
  t308 = (v20699 + v20667)
  t309 = (v20745 + v20737)
  t310 = (v20641 + v20645)
  t311 = zext<?>(v21576)
  t312 = concat(extract<63:8>(v21577), (((v12238 == 1) ? 0x1 : 0x0) & ((v12131 == 1) ? 0x1 : 0x0)))
  t313 = concat(extract<63:8>(v21577), ((((v12238 == 1) ? 0x1 : 0x0) & ((v12131 == 1) ? 0x1 : 0x0)) & 0x1))
  t314 = zext<?>(v21606)
  t315 = zext<?>(v21676)
  t316 = zext<?>(v21679)
  t317 = zext<?>(v21682)
  t318 = zext<?>(v21720)
  t319 = (v21721 * v21560)
  t320 = extract<127:64>((zext<?>(v21721) * 0x592626f2ef561826))
  t321 = (v21730 + v11335)
  t322 = ((v21739 + v11354) + zext<?>(v21749))
  t323 = (v21787 - v21791)
  t324 = (v21855 + v19863)
  t325 = (v21918 * v21926)
  t326 = (v21934 * v21926)
  t327 = (v21946 * v21926)
  t328 = (v21963 * v21926)
  t329 = (v21865 * v21926)
  t330 = (v21994 * v21926)
  t331 = (v21926 * v21789)
  t332 = (v22021 * v22017)
  t333 = (v22027 * v22017)
  t334 = (v21801 + v21791)
  t335 = (v22041 * v22033)
  t336 = (v22047 - v21980)
  t337 = (v21980 + v21807)
  t338 = (v22089 - v21928)
  t339 = (v22105 + v22097)
  t340 = (v22131 + v22123)
  t341 = (v21928 + v21847)
  t342 = (v22097 + v20091)
  t343 = (v22195 - v22179)
  t344 = (v22219 + v22211)
  t345 = (v22043 - v13375)
  t346 = (v22229 + v22029)
  t347 = (v21984 - v22002)
  t348 = (v22259 + v22251)
  t349 = (v22281 + v22273)
  t350 = (v22303 + v22295)
  t351 = (v22327 + v22319)
  t352 = (v22023 + v13375)
  t353 = (v22418 + v22410)
  t354 = (v21942 + v21885)
  t355 = (v22455 - v22447)
  t356 = (v22465 + v22447)
  t357 = (v22498 + v21965)
  t358 = (v22508 + v21948)
  t359 = (v22547 + v22070)
  t360 = (v22576 + v22002)
  t361 = (v22624 + v22616)
  t362 = (v22626 + v20205)
  t363 = (v22726 ^ v22703)
  t364 = (v22728 + v22707)
  t365 = (v22743 + v22735)
  t366 = zext<?>(v22754)
  t367 = (v22759 ^ v22757)
  t368 = (v22761 * v22757)
  t369 = (v22772 >> 0x3c)
  t370 = zext<?>(v22781)
  t371 = concat(extract<63:8>(v22782), (extract<7:0>(v22703) ^ 0x18))
  t372 = concat(extract<63:8>(v22782), ((extract<7:0>(v22703) ^ 0x18) + 0x8d))
  t373 = zext<?>(v22801)
  t374 = (v22799 >> (zext<64>(((extract<7:0>(v22703) ^ 0x18) + 0x8d)) & 0x3f))
  t375 = zext<?>(v22811)
  t376 = (v22804 >> (zext<64>(extract<7:0>(v22774)) & 0x3f))
  t377 = (v22814 ^ v22768)
  t378 = (v22832 ^ v22828)
  t379 = (v22834 * v22828)
  t380 = (v22845 >> 0x3c)
  t381 = zext<?>(v22856)
  t382 = (v22854 >> (zext<64>(((extract<7:0>(v22703) ^ 0x18) + 0x8d)) & 0x3f))
  t383 = zext<?>(v22866)
  t384 = (v22859 >> (zext<64>(extract<7:0>(v22847)) & 0x3f))
  t385 = (v22821 * v22757)
  t386 = (v22869 ^ v22841)
  t387 = (v22880 * v22828)
  t388 = (v22876 ^ v22887)
  t389 = (v22900 ^ v22891)
  t390 = concat(0x0, ((v22914 == 0) ? 0x1 : 0x0))
  t391 = (v22931 ^ v22929)
  t392 = (v22944 * v22929)
  t393 = (v22955 >> 0x3c)
  t394 = zext<?>(v22966)
  t395 = (v22964 >> (zext<64>(((extract<7:0>(v22703) ^ 0x18) + 0x8d)) & 0x3f))
  t396 = zext<?>(v22980)
  t397 = (v22973 >> (zext<64>(extract<7:0>(v22957)) & 0x3f))
  t398 = (v22983 ^ v22951)
  t399 = (v22990 * v22929)
  t400 = (v22997 ^ v22898)
  t401 = (v23019 ^ v23012)
  t402 = concat(0x0, ((v23033 == 0) ? 0x1 : 0x0))
  t403 = (v23028 | v22909)
  t404 = concat(0x0, ((v23060 == 1) ? 0x1 : 0x0))
  t405 = (v23066 ^ v23064)
  t406 = (v23068 * v23064)
  t407 = (v23079 >> 0x3c)
  t408 = zext<?>(v23090)
  t409 = (v23088 >> (zext<64>(((extract<7:0>(v22703) ^ 0x18) + 0x8d)) & 0x3f))
  t410 = zext<?>(v23100)
  t411 = (v23093 >> (zext<64>(extract<7:0>(v23081)) & 0x3f))
  t412 = (v23103 ^ v23075)
  t413 = (v23110 * v23064)
  t414 = (v23117 ^ v22898)
  t415 = concat(0x0, ((v23143 == 0) ? 0x1 : 0x0))
  t416 = concat(0x0, ((v23143 == 1) ? 0x1 : 0x0))
  t417 = zext<?>(v23162)
  t418 = (v22745 * v23163)
  t419 = concat(0x0, (((~(v23207) & ~(v23211)) == 1) ? 0x1 : 0x0))
  t420 = concat(0x0, (((~(v23237) & ~(v23241)) == 1) ? 0x1 : 0x0))
  t421 = concat(0x0, ((v23267 == 1) ? 0x1 : 0x0))
  t422 = (v23299 * v23297)
  t423 = (v23318 ^ v23316)
  t424 = (v23322 * v23316)
  t425 = (v23333 >> 0x3c)
  t426 = zext<?>(v23342)
  t427 = concat(extract<63:8>(v23343), (extract<7:0>(v22703) ^ 0x8f))
  t428 = concat(extract<63:8>(v23343), ((extract<7:0>(v22703) ^ 0x8f) + 0xc6))
  t429 = zext<?>(v23362)
  t430 = (v23360 >> (zext<64>(((extract<7:0>(v22703) ^ 0x8f) + 0xc6)) & 0x3f))
  t431 = zext<?>(v23372)
  t432 = (v23365 >> (zext<64>(extract<7:0>(v23335)) & 0x3f))
  t433 = (v23375 ^ v23329)
  t434 = (v23404 ^ v23389)
  t435 = (v23406 * v23389)
  t436 = (v23417 >> 0x3c)
  t437 = zext<?>(v23428)
  t438 = (v23426 >> (zext<64>(((extract<7:0>(v22703) ^ 0x8f) + 0xc6)) & 0x3f))
  t439 = zext<?>(v23438)
  t440 = (v23431 >> (zext<64>(extract<7:0>(v23419)) & 0x3f))
  t441 = (v23382 * v23316)
  t442 = (v23441 ^ v23413)
  t443 = (v23452 * v23389)
  t444 = (v23463 | v23213)
  t445 = (v23495 - v23181)
  t446 = (v23497 * v23465)
  t447 = (v23297 * v23520)
  t448 = (v23526 + v23522)
  t449 = (v23459 ^ v23448)
  t450 = (v23554 ^ v23547)
  t451 = concat(0x0, ((v23568 == 0) ? 0x1 : 0x0))
  t452 = (v23587 ^ v23583)
  t453 = (v23589 * v23583)
  t454 = (v23600 >> 0x3c)
  t455 = zext<?>(v23615)
  t456 = (v23609 >> (zext<64>(((extract<7:0>(v22703) ^ 0x8f) + 0xc6)) & 0x3f))
  t457 = zext<?>(v23625)
  t458 = (v23618 >> (zext<64>(extract<7:0>(v23602)) & 0x3f))
  t459 = (v23628 ^ v23596)
  t460 = (v23635 * v23583)
  t461 = (v23642 ^ v23448)
  t462 = (v23653 ^ v23646)
  t463 = concat(0x0, ((v23667 == 0) ? 0x1 : 0x0))
  t464 = (v23662 | v23563)
  t465 = concat(0x0, ((v23694 == 1) ? 0x1 : 0x0))
  t466 = (v23700 ^ v23698)
  t467 = (v23702 * v23698)
  t468 = (v23713 >> 0x3c)
  t469 = zext<?>(v23724)
  t470 = (v23722 >> (zext<64>(((extract<7:0>(v22703) ^ 0x8f) + 0xc6)) & 0x3f))
  t471 = zext<?>(v23734)
  t472 = (v23727 >> (zext<64>(extract<7:0>(v23715)) & 0x3f))
  t473 = extract<63:56>(v2048)
  t474 = extract<55:48>(v2048)
  t475 = extract<47:40>(v2048)
  t476 = extract<39:32>(v2048)
  t477 = extract<31:24>(v2048)
  t478 = extract<23:16>(v2048)
  t479 = extract<15:8>(v2048)
  t480 = extract<63:56>(v2050)
  t481 = extract<55:48>(v2050)
  t482 = extract<47:40>(v2050)
  t483 = extract<39:32>(v2050)
  t484 = extract<31:24>(v2050)
  t485 = extract<23:16>(v2050)
  t486 = extract<15:8>(v2050)
  t487 = extract<63:56>(v2054)
  t488 = extract<55:48>(v2054)
  t489 = extract<47:40>(v2054)
  t490 = extract<39:32>(v2054)
  t491 = extract<31:24>(v2054)
  t492 = extract<23:16>(v2054)
  t493 = extract<15:8>(v2054)
  t494 = extract<63:56>(v2058)
  t495 = extract<55:48>(v2058)
  t496 = extract<47:40>(v2058)
  t497 = extract<39:32>(v2058)
  t498 = extract<31:24>(v2058)
  t499 = extract<23:16>(v2058)
  t500 = extract<15:8>(v2058)
  t501 = extract<63:56>(v2056)
  t502 = extract<55:48>(v2056)
  t503 = extract<47:40>(v2056)
  t504 = extract<39:32>(v2056)
  t505 = extract<31:24>(v2056)
  t506 = extract<23:16>(v2056)
  t507 = extract<15:8>(v2056)
  t508 = extract<63:56>(v2051)
  t509 = extract<55:48>(v2051)
  t510 = extract<47:40>(v2051)
  t511 = extract<39:32>(v2051)
  t512 = extract<31:24>(v2051)
  t513 = extract<23:16>(v2051)
  t514 = extract<15:8>(v2051)
  t515 = extract<63:56>(v2053)
  t516 = extract<55:48>(v2053)
  t517 = extract<47:40>(v2053)
  t518 = extract<39:32>(v2053)
  t519 = extract<31:24>(v2053)
  t520 = extract<23:16>(v2053)
  t521 = extract<15:8>(v2053)
  t522 = extract<63:56>(v2055)
  t523 = extract<55:48>(v2055)
  t524 = extract<47:40>(v2055)
  t525 = extract<39:32>(v2055)
  t526 = extract<31:24>(v2055)
  t527 = extract<23:16>(v2055)
  t528 = extract<15:8>(v2055)
  t529 = extract<63:56>(v2057)
  t530 = extract<55:48>(v2057)
  t531 = extract<47:40>(v2057)
  t532 = extract<39:32>(v2057)
  t533 = extract<31:24>(v2057)
  t534 = extract<23:16>(v2057)
  t535 = extract<15:8>(v2057)
  t536 = extract<63:56>(v2403)
  t537 = extract<55:48>(v2403)
  t538 = extract<47:40>(v2403)
  t539 = extract<39:32>(v2403)
  t540 = extract<31:24>(v2403)
  t541 = extract<23:16>(v2403)
  t542 = extract<15:8>(v2403)
  t543 = extract<63:56>(v2059)
  t544 = extract<55:48>(v2059)
  t545 = extract<47:40>(v2059)
  t546 = extract<39:32>(v2059)
  t547 = extract<31:24>(v2059)
  t548 = extract<23:16>(v2059)
  t549 = extract<15:8>(v2059)
  t550 = extract<63:56>(v2049)
  t551 = extract<55:48>(v2049)
  t552 = extract<47:40>(v2049)
  t553 = extract<39:32>(v2049)
  t554 = extract<31:24>(v2049)
  t555 = extract<23:16>(v2049)
  t556 = extract<15:8>(v2049)
  t557 = extract<31:0>(v3136)
  t558 = extract<31:0>(v3225)
  t559 = (v3264 - v3273)
  t560 = ((v3281 == 1) ? 0x1 : 0x0)
  t561 = extract<63:56>(v3121)
  t562 = extract<55:48>(v3121)
  t563 = extract<47:40>(v3121)
  t564 = extract<39:32>(v3121)
  t565 = extract<31:24>(v3121)
  t566 = extract<23:16>(v3121)
  t567 = extract<15:8>(v3121)
  t568 = extract<31:0>(v3317)
  t569 = extract<63:56>(v3271)
  t570 = extract<55:48>(v3271)
  t571 = extract<47:40>(v3271)
  t572 = extract<39:32>(v3271)
  t573 = extract<31:24>(v3271)
  t574 = extract<23:16>(v3271)
  t575 = extract<15:8>(v3271)
  t576 = (v3360 - v3380)
  t577 = extract<31:0>(v3429)
  t578 = extract<31:0>(v3283)
  t579 = (v3485 - v3492)
  t580 = ((v3500 == 1) ? 0x1 : 0x0)
  t581 = extract<31:0>(v3508)
  t582 = extract<63:56>(v3791)
  t583 = extract<55:48>(v3791)
  t584 = extract<47:40>(v3791)
  t585 = extract<39:32>(v3791)
  t586 = extract<31:24>(v3791)
  t587 = extract<23:16>(v3791)
  t588 = extract<15:8>(v3791)
  t589 = extract<63:56>(v3927)
  t590 = extract<55:48>(v3927)
  t591 = extract<47:40>(v3927)
  t592 = extract<39:32>(v3927)
  t593 = extract<31:24>(v3927)
  t594 = extract<23:16>(v3927)
  t595 = extract<15:8>(v3927)
  t596 = extract<63:56>(v3940)
  t597 = extract<55:48>(v3940)
  t598 = extract<47:40>(v3940)
  t599 = extract<39:32>(v3940)
  t600 = extract<31:24>(v3940)
  t601 = extract<23:16>(v3940)
  t602 = extract<15:8>(v3940)
  t603 = extract<63:56>(v3966)
  t604 = extract<55:48>(v3966)
  t605 = extract<47:40>(v3966)
  t606 = extract<39:32>(v3966)
  t607 = extract<31:24>(v3966)
  t608 = extract<23:16>(v3966)
  t609 = extract<15:8>(v3966)
  t610 = extract<63:56>(v3979)
  t611 = extract<55:48>(v3979)
  t612 = extract<47:40>(v3979)
  t613 = extract<39:32>(v3979)
  t614 = extract<31:24>(v3979)
  t615 = extract<23:16>(v3979)
  t616 = extract<15:8>(v3979)
  t617 = extract<63:56>(v3992)
  t618 = extract<55:48>(v3992)
  t619 = extract<47:40>(v3992)
  t620 = extract<39:32>(v3992)
  t621 = extract<31:24>(v3992)
  t622 = extract<23:16>(v3992)
  t623 = extract<15:8>(v3992)
  t624 = extract<63:56>(v4018)
  t625 = extract<55:48>(v4018)
  t626 = extract<47:40>(v4018)
  t627 = extract<39:32>(v4018)
  t628 = extract<31:24>(v4018)
  t629 = extract<23:16>(v4018)
  t630 = extract<15:8>(v4018)
  t631 = extract<63:56>(v4057)
  t632 = extract<55:48>(v4057)
  t633 = extract<47:40>(v4057)
  t634 = extract<39:32>(v4057)
  t635 = extract<31:24>(v4057)
  t636 = extract<23:16>(v4057)
  t637 = extract<15:8>(v4057)
  t638 = (0xcc8 - extract<31:0>(v6699))
  t639 = (v6701 + 0x36300000)
  t640 = extract<31:0>(v6699)
  t641 = extract<31:24>(v6699)
  t642 = extract<23:16>(v6699)
  t643 = extract<15:8>(v6699)
  t644 = extract<63:56>(v6817)
  t645 = extract<55:48>(v6817)
  t646 = extract<47:40>(v6817)
  t647 = extract<39:32>(v6817)
  t648 = extract<31:24>(v6817)
  t649 = extract<23:16>(v6817)
  t650 = extract<15:8>(v6817)
  t651 = extract<63:56>(v7128)
  t652 = extract<55:48>(v7128)
  t653 = extract<47:40>(v7128)
  t654 = extract<39:32>(v7128)
  t655 = extract<31:24>(v7128)
  t656 = extract<23:16>(v7128)
  t657 = extract<15:8>(v7128)
  t658 = extract<31:0>(v7709)
  t659 = extract<31:0>(v7767)
  t660 = extract<63:56>(v7815)
  t661 = extract<55:48>(v7815)
  t662 = extract<47:40>(v7815)
  t663 = extract<39:32>(v7815)
  t664 = extract<31:24>(v7815)
  t665 = extract<23:16>(v7815)
  t666 = extract<15:8>(v7815)
  t667 = extract<31:0>(v7850)
  t668 = extract<31:0>(v7946)
  t669 = extract<63:56>(v7994)
  t670 = extract<55:48>(v7994)
  t671 = extract<47:40>(v7994)
  t672 = extract<39:32>(v7994)
  t673 = extract<31:24>(v7994)
  t674 = extract<23:16>(v7994)
  t675 = extract<15:8>(v7994)
  t676 = extract<31:0>(v8215)
  t677 = extract<31:0>(v8206)
  t678 = extract<31:0>(v8265)
  t679 = extract<31:0>(v8338)
  t680 = extract<31:0>(v8418)
  t681 = extract<15:0>(v6699)
  t682 = zext<?>(v8491)
  t683 = extract<63:56>(v8493)
  t684 = extract<55:48>(v8493)
  t685 = extract<47:40>(v8493)
  t686 = extract<39:32>(v8493)
  t687 = extract<31:24>(v8492)
  t688 = extract<23:16>(v8492)
  t689 = zext<?>(v8510)
  t690 = extract<63:56>(v8512)
  t691 = extract<55:48>(v8512)
  t692 = extract<47:40>(v8512)
  t693 = extract<39:32>(v8512)
  t694 = extract<31:24>(v8511)
  t695 = extract<23:16>(v8511)
  t696 = extract<31:0>(v8730)
  t697 = (extract<31:0>(v8986) & 0x1383d196)
  t698 = (v8970 - v8963)
  t699 = (extract<31:0>(v9016) | v8993)
  t700 = (v8963 - v8956)
  t701 = (extract<31:0>(v8979) + zext<?>(v9045))
  t702 = (v9057 - v9035)
  t703 = (v9089 + 0x9c1e8cb)
  t704 = (extract<31:0>(v9160) & extract<31:0>(v9158))
  t705 = extract<63:56>(v9202)
  t706 = extract<55:48>(v9202)
  t707 = extract<47:40>(v9202)
  t708 = extract<39:32>(v9202)
  t709 = extract<31:24>(v9202)
  t710 = extract<23:16>(v9202)
  t711 = extract<15:8>(v9202)
  t712 = extract<63:56>(v9226)
  t713 = extract<55:48>(v9226)
  t714 = extract<47:40>(v9226)
  t715 = extract<39:32>(v9226)
  t716 = extract<31:24>(v9226)
  t717 = extract<23:16>(v9226)
  t718 = extract<15:8>(v9226)
  t719 = extract<63:56>(v10144)
  t720 = extract<55:48>(v10144)
  t721 = extract<47:40>(v10144)
  t722 = extract<39:32>(v10144)
  t723 = extract<31:24>(v10144)
  t724 = extract<23:16>(v10144)
  t725 = extract<15:8>(v10144)
  t726 = extract<63:56>(v9697)
  t727 = extract<55:48>(v9697)
  t728 = extract<47:40>(v9697)
  t729 = extract<39:32>(v9697)
  t730 = extract<31:24>(v9697)
  t731 = extract<23:16>(v9697)
  t732 = extract<15:8>(v9697)
  t733 = extract<63:56>(v9760)
  t734 = extract<55:48>(v9760)
  t735 = extract<47:40>(v9760)
  t736 = extract<39:32>(v9760)
  t737 = extract<31:24>(v9760)
  t738 = extract<23:16>(v9760)
  t739 = extract<15:8>(v9760)
  t740 = extract<63:56>(v9924)
  t741 = extract<55:48>(v9924)
  t742 = extract<47:40>(v9924)
  t743 = extract<39:32>(v9924)
  t744 = extract<31:24>(v9924)
  t745 = extract<23:16>(v9924)
  t746 = extract<15:8>(v9924)
  t747 = extract<63:56>(v9964)
  t748 = extract<55:48>(v9964)
  t749 = extract<47:40>(v9964)
  t750 = extract<39:32>(v9964)
  t751 = extract<31:24>(v9964)
  t752 = extract<23:16>(v9964)
  t753 = extract<15:8>(v9964)
  t754 = (v10328 - 0x8)
  t755 = (v10351 - v10324)
  t756 = (extract<31:0>(v10353) + zext<?>(v10357))
  t757 = extract<63:56>(v10409)
  t758 = extract<55:48>(v10409)
  t759 = extract<47:40>(v10409)
  t760 = extract<39:32>(v10409)
  t761 = extract<31:24>(v10409)
  t762 = extract<23:16>(v10409)
  t763 = extract<15:8>(v10409)
  t764 = extract<63:56>(v10529)
  t765 = extract<55:48>(v10529)
  t766 = extract<47:40>(v10529)
  t767 = extract<39:32>(v10529)
  t768 = extract<31:24>(v10529)
  t769 = extract<23:16>(v10529)
  t770 = extract<15:8>(v10529)
  t771 = extract<63:56>(v10674)
  t772 = extract<55:48>(v10674)
  t773 = extract<47:40>(v10674)
  t774 = extract<39:32>(v10674)
  t775 = extract<31:24>(v10674)
  t776 = extract<23:16>(v10674)
  t777 = extract<15:8>(v10674)
  t778 = extract<63:56>(v11139)
  t779 = extract<55:48>(v11139)
  t780 = extract<47:40>(v11139)
  t781 = extract<39:32>(v11139)
  t782 = extract<31:24>(v11139)
  t783 = extract<23:16>(v11139)
  t784 = extract<15:8>(v11139)
  t785 = extract<31:0>(v11861)
  t786 = extract<31:0>(v11934)
  t787 = (v11993 - v12000)
  t788 = ((v12015 == 1) ? 0x1 : 0x0)
  t789 = extract<31:0>(v12017)
  t790 = extract<63:56>(v11846)
  t791 = extract<55:48>(v11846)
  t792 = extract<47:40>(v11846)
  t793 = extract<39:32>(v11846)
  t794 = extract<31:24>(v11846)
  t795 = extract<23:16>(v11846)
  t796 = extract<15:8>(v11846)
  t797 = extract<31:0>(v12060)
  t798 = extract<63:56>(v11969)
  t799 = extract<55:48>(v11969)
  t800 = extract<47:40>(v11969)
  t801 = extract<39:32>(v11969)
  t802 = extract<31:24>(v11969)
  t803 = extract<23:16>(v11969)
  t804 = extract<15:8>(v11969)
  t805 = (v12116 - v12123)
  t806 = ((v12131 == 1) ? 0x1 : 0x0)
  t807 = extract<31:0>(v12160)
  t808 = (v12216 - v12223)
  t809 = extract<31:0>(v12240)
  t810 = ((((v12015 == 1) ? 0x1 : 0x0) & ((v12131 == 1) ? 0x1 : 0x0)) & 0x1)
  t811 = zext<?>(v12563)
  t812 = (v12564 & extract<31:0>(v12240))
  t813 = extract<63:56>(v12568)
  t814 = extract<55:48>(v12568)
  t815 = extract<47:40>(v12568)
  t816 = extract<39:32>(v12568)
  t817 = extract<31:24>(v12567)
  t818 = extract<23:16>(v12567)
  t819 = extract<15:8>(v12567)
  t820 = ((((v12131 == 0) ? 0x1 : 0x0) | ((v12015 == 0) ? 0x1 : 0x0)) | ((v12238 == 0) ? 0x1 : 0x0))
  t821 = zext<?>(v13182)
  t822 = extract<63:56>(v13184)
  t823 = extract<55:48>(v13184)
  t824 = extract<47:40>(v13184)
  t825 = extract<39:32>(v13184)
  t826 = extract<31:24>(v13183)
  t827 = extract<23:16>(v13183)
  t828 = extract<15:8>(v13183)
  t829 = extract<63:56>(v13242)
  t830 = extract<55:48>(v13242)
  t831 = extract<47:40>(v13242)
  t832 = extract<39:32>(v13242)
  t833 = extract<31:24>(v13242)
  t834 = extract<23:16>(v13242)
  t835 = extract<15:8>(v13242)
  t836 = extract<63:56>(v13310)
  t837 = extract<55:48>(v13310)
  t838 = extract<47:40>(v13310)
  t839 = extract<39:32>(v13310)
  t840 = extract<31:24>(v13310)
  t841 = extract<23:16>(v13310)
  t842 = extract<15:8>(v13310)
  t843 = extract<63:56>(v13323)
  t844 = extract<55:48>(v13323)
  t845 = extract<47:40>(v13323)
  t846 = extract<39:32>(v13323)
  t847 = extract<31:24>(v13323)
  t848 = extract<23:16>(v13323)
  t849 = extract<15:8>(v13323)
  t850 = extract<63:56>(v13375)
  t851 = extract<55:48>(v13375)
  t852 = extract<47:40>(v13375)
  t853 = extract<39:32>(v13375)
  t854 = extract<31:24>(v13375)
  t855 = extract<23:16>(v13375)
  t856 = extract<15:8>(v13375)
  t857 = extract<31:0>(v15422)
  t858 = (v15424 & 0xffffff00)
  t859 = (v15427 | 0x1)
  t860 = (0x3178e - v15448)
  t861 = extract<31:0>((v15729 + v15737))
  t862 = (v15745 + 0xc0880000)
  t863 = extract<31:24>(v15448)
  t864 = extract<23:16>(v15448)
  t865 = extract<15:8>(v15448)
  t866 = extract<7:0>(v15448)
  t867 = extract<31:0>(v19822)
  t868 = extract<63:56>(v19863)
  t869 = extract<55:48>(v19863)
  t870 = extract<47:40>(v19863)
  t871 = extract<39:32>(v19863)
  t872 = extract<31:24>(v19863)
  t873 = extract<23:16>(v19863)
  t874 = extract<15:8>(v19863)
  t875 = extract<63:56>(v20205)
  t876 = extract<55:48>(v20205)
  t877 = extract<47:40>(v20205)
  t878 = extract<39:32>(v20205)
  t879 = extract<31:24>(v20205)
  t880 = extract<23:16>(v20205)
  t881 = extract<15:8>(v20205)
  t882 = extract<63:56>(v20570)
  t883 = extract<55:48>(v20570)
  t884 = extract<47:40>(v20570)
  t885 = extract<39:32>(v20570)
  t886 = extract<31:24>(v20570)
  t887 = extract<23:16>(v20570)
  t888 = extract<15:8>(v20570)
  t889 = extract<63:56>(v21355)
  t890 = extract<55:48>(v21355)
  t891 = extract<47:40>(v21355)
  t892 = extract<39:32>(v21355)
  t893 = extract<31:24>(v21355)
  t894 = extract<23:16>(v21355)
  t895 = extract<15:8>(v21355)
  t896 = extract<63:56>(v21368)
  t897 = extract<55:48>(v21368)
  t898 = extract<47:40>(v21368)
  t899 = extract<39:32>(v21368)
  t900 = extract<31:24>(v21368)
  t901 = extract<23:16>(v21368)
  t902 = extract<15:8>(v21368)
  t903 = extract<63:56>(v20811)
  t904 = extract<55:48>(v20811)
  t905 = extract<47:40>(v20811)
  t906 = extract<39:32>(v20811)
  t907 = extract<31:24>(v20811)
  t908 = extract<23:16>(v20811)
  t909 = extract<15:8>(v20811)
  t910 = extract<63:56>(v21392)
  t911 = extract<55:48>(v21392)
  t912 = extract<47:40>(v21392)
  t913 = extract<39:32>(v21392)
  t914 = extract<31:24>(v21392)
  t915 = extract<23:16>(v21392)
  t916 = extract<15:8>(v21392)
  t917 = extract<31:0>(v21599)
  t918 = ((((v12238 == 1) ? 0x1 : 0x0) & ((v12131 == 1) ? 0x1 : 0x0)) & 0x1)
  t919 = zext<?>(v21675)
  t920 = (v21679 & v21676)
  t921 = (v21682 | 0x1)
  t922 = extract<63:56>(v21755)
  t923 = extract<55:48>(v21755)
  t924 = extract<47:40>(v21755)
  t925 = extract<39:32>(v21755)
  t926 = extract<31:24>(v21755)
  t927 = extract<23:16>(v21755)
  t928 = extract<15:8>(v21755)
  t929 = extract<63:56>(v21747)
  t930 = extract<55:48>(v21747)
  t931 = extract<47:40>(v21747)
  t932 = extract<39:32>(v21747)
  t933 = extract<31:24>(v21747)
  t934 = extract<23:16>(v21747)
  t935 = extract<15:8>(v21747)
  t936 = extract<63:56>(v21948)
  t937 = extract<55:48>(v21948)
  t938 = extract<47:40>(v21948)
  t939 = extract<39:32>(v21948)
  t940 = extract<31:24>(v21948)
  t941 = extract<23:16>(v21948)
  t942 = extract<15:8>(v21948)
  t943 = extract<63:56>(v21965)
  t944 = extract<55:48>(v21965)
  t945 = extract<47:40>(v21965)
  t946 = extract<39:32>(v21965)
  t947 = extract<31:24>(v21965)
  t948 = extract<23:16>(v21965)
  t949 = extract<15:8>(v21965)
  t950 = extract<63:56>(v22002)
  t951 = extract<55:48>(v22002)
  t952 = extract<47:40>(v22002)
  t953 = extract<39:32>(v22002)
  t954 = extract<31:24>(v22002)
  t955 = extract<23:16>(v22002)
  t956 = extract<15:8>(v22002)
  t957 = extract<63:56>(v22049)
  t958 = extract<55:48>(v22049)
  t959 = extract<47:40>(v22049)
  t960 = extract<39:32>(v22049)
  t961 = extract<31:24>(v22049)
  t962 = extract<23:16>(v22049)
  t963 = extract<15:8>(v22049)
  t964 = extract<63:56>(v22070)
  t965 = extract<55:48>(v22070)
  t966 = extract<47:40>(v22070)
  t967 = extract<39:32>(v22070)
  t968 = extract<31:24>(v22070)
  t969 = extract<23:16>(v22070)
  t970 = extract<15:8>(v22070)
  t971 = extract<63:56>(v22389)
  t972 = extract<55:48>(v22389)
  t973 = extract<47:40>(v22389)
  t974 = extract<39:32>(v22389)
  t975 = extract<31:24>(v22389)
  t976 = extract<23:16>(v22389)
  t977 = extract<15:8>(v22389)
  t978 = extract<63:56>(v22428)
  t979 = extract<55:48>(v22428)
  t980 = extract<47:40>(v22428)
  t981 = extract<39:32>(v22428)
  t982 = extract<31:24>(v22428)
  t983 = extract<23:16>(v22428)
  t984 = extract<15:8>(v22428)
  t985 = extract<63:56>(v22479)
  t986 = extract<55:48>(v22479)
  t987 = extract<47:40>(v22479)
  t988 = extract<39:32>(v22479)
  t989 = extract<31:24>(v22479)
  t990 = extract<23:16>(v22479)
  t991 = extract<15:8>(v22479)
  t992 = extract<63:56>(v22522)
  t993 = extract<55:48>(v22522)
  t994 = extract<47:40>(v22522)
  t995 = extract<39:32>(v22522)
  t996 = extract<31:24>(v22522)
  t997 = extract<23:16>(v22522)
  t998 = extract<15:8>(v22522)
  t999 = extract<63:56>(v22557)
  t1000 = extract<55:48>(v22557)
  t1001 = extract<47:40>(v22557)
  t1002 = extract<39:32>(v22557)
  t1003 = extract<31:24>(v22557)
  t1004 = extract<23:16>(v22557)
  t1005 = extract<15:8>(v22557)
  t1006 = extract<63:56>(v22650)
  t1007 = extract<55:48>(v22650)
  t1008 = extract<47:40>(v22650)
  t1009 = extract<39:32>(v22650)
  t1010 = extract<31:24>(v22650)
  t1011 = extract<23:16>(v22650)
  t1012 = extract<15:8>(v22650)
  t1013 = extract<63:56>(v22690)
  t1014 = extract<55:48>(v22690)
  t1015 = extract<47:40>(v22690)
  t1016 = extract<39:32>(v22690)
  t1017 = extract<31:24>(v22690)
  t1018 = extract<23:16>(v22690)
  t1019 = extract<15:8>(v22690)
  t1020 = extract<7:0>(v22690)
  t1021 = zext<?>(v22753)
  t1022 = extract<31:0>(v22703)
  t1023 = extract<31:0>(v22791)
  t1024 = extract<31:0>(v22774)
  t1025 = extract<31:0>(v22847)
  t1026 = extract<63:56>(v22830)
  t1027 = extract<55:48>(v22830)
  t1028 = extract<47:40>(v22830)
  t1029 = extract<39:32>(v22830)
  t1030 = extract<31:24>(v22754)
  t1031 = extract<23:16>(v22754)
  t1032 = extract<15:8>(v22754)
  t1033 = extract<31:0>(v22957)
  t1034 = extract<63:56>(v22898)
  t1035 = extract<55:48>(v22898)
  t1036 = extract<47:40>(v22898)
  t1037 = extract<39:32>(v22898)
  t1038 = extract<31:24>(v22898)
  t1039 = extract<23:16>(v22898)
  t1040 = extract<15:8>(v22898)
  t1041 = extract<31:0>(v23081)
  t1042 = (v23121 - v23128)
  t1043 = (extract<31:0>(v23160) & extract<31:0>(v23062))
  t1044 = extract<63:56>(v23163)
  t1045 = extract<55:48>(v23163)
  t1046 = extract<47:40>(v23163)
  t1047 = extract<39:32>(v23163)
  t1048 = extract<31:24>(v23162)
  t1049 = extract<23:16>(v23162)
  t1050 = extract<15:8>(v23162)
  t1051 = extract<63:56>(v23181)
  t1052 = extract<55:48>(v23181)
  t1053 = extract<47:40>(v23181)
  t1054 = extract<39:32>(v23181)
  t1055 = extract<31:24>(v23181)
  t1056 = extract<23:16>(v23181)
  t1057 = extract<15:8>(v23181)
  t1058 = (v22703 - v23196)
  t1059 = (v22703 - v23226)
  t1060 = (v22703 - v23256)
  t1061 = extract<63:56>(v22703)
  t1062 = extract<55:48>(v22703)
  t1063 = extract<47:40>(v22703)
  t1064 = extract<39:32>(v22703)
  t1065 = extract<31:24>(v22703)
  t1066 = extract<23:16>(v22703)
  t1067 = extract<15:8>(v22703)
  t1068 = extract<63:56>(v23297)
  t1069 = extract<55:48>(v23297)
  t1070 = extract<47:40>(v23297)
  t1071 = extract<39:32>(v23297)
  t1072 = extract<31:24>(v23297)
  t1073 = extract<23:16>(v23297)
  t1074 = extract<15:8>(v23297)
  t1075 = extract<31:0>(v23352)
  t1076 = extract<31:0>(v23335)
  t1077 = extract<31:0>(v23419)
  t1078 = extract<63:56>(v23505)
  t1079 = extract<55:48>(v23505)
  t1080 = extract<47:40>(v23505)
  t1081 = extract<39:32>(v23505)
  t1082 = extract<31:24>(v23505)
  t1083 = extract<23:16>(v23505)
  t1084 = extract<15:8>(v23505)
  t1085 = extract<63:56>(v23528)
  t1086 = extract<55:48>(v23528)
  t1087 = extract<47:40>(v23528)
  t1088 = extract<39:32>(v23528)
  t1089 = extract<31:24>(v23528)
  t1090 = extract<23:16>(v23528)
  t1091 = extract<15:8>(v23528)
  t1092 = extract<31:0>(v23602)
  t1093 = extract<31:0>(v23715)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140115ef0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140744ff1: mov rbp, rsp
    rbp = v2770;

    // 0x140744ffb: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x14074506b: mov rsi, rcx
    rsi = v2915;

    // 0x140745087: mov rax, rcx
    rax = v2947;

    // 0x14074508a: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1407450b4: mov rcx, rdx
    rcx = v2964;

    // 0x1407450c7: or rsi, rax
    rsi = v2917;

    // 0x1407450ce: mov r13, rax
    r13 = v2949;

    // 0x1407450d5: imul rdx, rsi
    rdx = v3006;

    // 0x1407450ed: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140745106: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140745118: mov r10, rcx
    r10 = v3115;

    // 0x14074511b: mov rax, rcx
    rax = v3115;

    // 0x14074511e: xor r10, r9
    r10 = t1;

    // 0x140745121: imul r10, r9
    r10 = t2;

    // 0x140745125: mov rdx, r10
    rdx = v3130;

    // 0x140745128: shr rdx, 0x3c
    rdx = t3;

    // 0x140745137: mov rsi, r10
    rsi = v3130;

    // 0x14074513d: shr rsi, cl
    rsi = t4;

    // 0x140745140: mov ecx, edx
    rcx = t5;

    // 0x140745142: shr rsi, cl
    rsi = t6;

    // 0x14074514f: xor rsi, r10
    rsi = t7;

    // 0x140745152: imul rsi, r9
    rsi = t8;

    // 0x140745160: mov r9, rax
    r9 = v3121;

    // 0x140745163: xor r9, r8
    r9 = t9;

    // 0x140745166: imul r9, r8
    r9 = t10;

    // 0x14074516a: mov rdx, r9
    rdx = v3219;

    // 0x14074516d: shr rdx, 0x3c
    rdx = t11;

    // 0x140745171: mov r10, r9
    r10 = v3219;

    // 0x140745177: shr r10, cl
    r10 = t12;

    // 0x14074517a: mov ecx, edx
    rcx = t13;

    // 0x14074517c: shr r10, cl
    r10 = t14;

    // 0x14074517f: xor r10, r9
    r10 = t15;

    // 0x140745182: imul r10, r8
    r10 = t16;

    // 0x140745186: xor rsi, r10
    rsi = t17;

    // 0x140745189: mov r11, r10
    r11 = v3260;

    // 0x140745199: sete r10b
    r10 = t18;

    // 0x1407451ab: mov r8, rax
    r8 = v3121;

    // 0x1407451b5: xor r8, rsi
    r8 = t19;

    // 0x1407451b8: imul r8, rsi
    r8 = t20;

    // 0x1407451bc: mov rdx, r8
    rdx = v3311;

    // 0x1407451bf: shr rdx, 0x3c
    rdx = t21;

    // 0x1407451c3: mov r9, r8
    r9 = v3311;

    // 0x1407451d0: shr r9, cl
    r9 = t22;

    // 0x1407451d3: mov ecx, edx
    rcx = t23;

    // 0x1407451d5: shr r9, cl
    r9 = t24;

    // 0x1407451d8: xor r9, r8
    r9 = t25;

    // 0x1407451db: imul r9, rsi
    r9 = t26;

    // 0x1407451df: xor r9, r11
    r9 = t27;

    // 0x1407451e2: mov r14, r11
    r14 = v3271;

    // 0x1407451fb: sete dl
    rdx = t28;

    // 0x1407451fe: mov r11, rdx
    r11 = v3397;

    // 0x140745212: mov r8, rax
    r8 = v3121;

    // 0x140745215: xor r8, rsi
    r8 = t29;

    // 0x140745218: imul r8, rsi
    r8 = t30;

    // 0x14074521c: mov rdx, r8
    rdx = v3423;

    // 0x14074521f: shr rdx, 0x3c
    rdx = t31;

    // 0x140745223: mov r9, r8
    r9 = v3423;

    // 0x140745229: shr r9, cl
    r9 = t32;

    // 0x14074522c: mov ecx, edx
    rcx = t33;

    // 0x14074522e: shr r9, cl
    r9 = t34;

    // 0x140745231: xor r9, r8
    r9 = t35;

    // 0x140745234: imul r9, rsi
    r9 = t36;

    // 0x140745238: mov ecx, r10d
    rcx = t37;

    // 0x14074523b: and cl, r11b
    rcx = t38;

    // 0x14074523e: and cl, r13b
    rcx = t39;

    // 0x140745241: xor r9, r14
    r9 = t40;

    // 0x14074525b: sete r8b
    r8 = t41;

    // 0x140745283: or rcx, rsi
    rcx = v3546;

    // 0x140745290: imul rdx, rcx
    rdx = v3571;

    // 0x1407452a1: mov r15, rsi
    r15 = v3579;

    // 0x1407452ae: imul rdx, rcx
    rdx = v3589;

    // 0x1407452bf: mov r14, rcx
    r14 = v3597;

    // 0x1407452e9: mov r9, rdi
    r9 = v3637;

    // 0x1407452f3: mov rsi, r9
    rsi = v3650;

    // 0x140745300: mov r8, r9
    r8 = v3650;

    // 0x140745324: mov rbx, rdi
    rbx = v3637;

    // 0x14074532e: mov rsi, rbx
    rsi = v3721;

    // 0x140745335: mov r13, rbx
    r13 = v3721;

    // 0x140745342: xor r8, r9
    r8 = v3650;

    // 0x140745349: xor r13, rbx
    r13 = v3721;

    // 0x140745360: imul r14, qword ptr [r12 + 0x158]
    r14 = v2059;

    // 0x14074539d: mov r11, rdi
    r11 = v3637;

    // 0x1407453a7: mov rsi, r11
    rsi = v3864;

    // 0x1407453ae: mov r9, r11
    r9 = v3864;

    // 0x1407453c8: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1407453d3: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1407453df: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1407453eb: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1407453fa: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140745409: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140745418: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140745436: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140745463: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14074547c: mov rax, qword ptr [rbp - 0x20]
    rax = v3057;

    // 0x140745486: xor r9, r11
    r9 = v3864;

    // 0x1407454c9: mov rsi, rdi
    rsi = v4166;

    // 0x1407454d0: mov r8, rdi
    r8 = v4166;

    // 0x1407454de: xor r8, rdi
    r8 = v4166;

    // 0x14074550f: mov rdx, rcx
    rdx = v4251;

    // 0x140745520: mov rax, r14
    rax = v4268;

    // 0x140745523: sub rax, r10
    rax = v4276;

    // 0x140745526: add r10, r11
    r10 = v4266;

    // 0x140745529: mov r8, qword ptr [rbp - 0x28]
    r8 = v3014;

    // 0x14074552d: imul rax, r8
    rax = v4278;

    // 0x140745546: mov r13, qword ptr [rbp - 0x48]
    r13 = v2792;

    // 0x140745561: mov rax, r14
    rax = v4268;

    // 0x140745564: sub rax, rcx
    rax = v4346;

    // 0x140745567: add rcx, r11
    rcx = v4266;

    // 0x14074556a: imul rax, r8
    rax = v4348;

    // 0x140745593: mov rax, r14
    rax = v4268;

    // 0x140745596: sub rax, rcx
    rax = v4401;

    // 0x140745599: add rcx, r11
    rcx = v4266;

    // 0x14074559c: imul rax, r8
    rax = v4403;

    // 0x1407455c4: mov rax, r14
    rax = v4268;

    // 0x1407455c7: sub rax, rcx
    rax = v4456;

    // 0x1407455ca: add rcx, r11
    rcx = v4266;

    // 0x1407455cd: imul rax, r8
    rax = v4458;

    // 0x1407455fc: mov rax, r14
    rax = v4268;

    // 0x1407455ff: sub rax, rcx
    rax = v4522;

    // 0x140745602: add rcx, r11
    rcx = v4266;

    // 0x140745605: imul rax, r8
    rax = v4524;

    // 0x140745609: mov r10, r8
    r10 = v4294;

    // 0x140745637: mov r8, rdx
    r8 = v4262;

    // 0x14074563a: mov rax, r14
    rax = v4268;

    // 0x14074563d: sub rax, rcx
    rax = v4592;

    // 0x140745640: add rcx, r11
    rcx = v4266;

    // 0x140745643: imul rax, r10
    rax = v4594;

    // 0x140745647: mov rbx, r10
    rbx = v4544;

    // 0x14074566b: mov r10, qword ptr [rbp - 0x38]
    r10 = v2951;

    // 0x14074568f: mov rax, rsi
    rax = v4650;

    // 0x140745699: mov rdx, r14
    rdx = v4268;

    // 0x14074569c: sub rdx, rax
    rdx = v4691;

    // 0x14074569f: add rax, r11
    rax = v4266;

    // 0x1407456a2: mov r15, rbx
    r15 = v4614;

    // 0x1407456a5: imul rdx, rbx
    rdx = v4693;

    // 0x1407456ba: mov rcx, r10
    rcx = v4640;

    // 0x1407456c3: mov r10, rcx
    r10 = v4737;

    // 0x1407456db: mov rbx, r8
    rbx = v4590;

    // 0x1407456e2: mov rax, r14
    rax = v4268;

    // 0x1407456e9: sub rax, rcx
    rax = v4793;

    // 0x1407456ec: add rcx, r11
    rcx = v4266;

    // 0x1407456ef: imul rax, r15
    rax = v4806;

    // 0x14074572c: mov r10, r9
    r10 = v4368;

    // 0x14074572f: mov r11, rdi
    r11 = v4423;

    // 0x14074573b: mov r9, r8
    r9 = v4879;

    // 0x14074574f: sub r14, r12
    r14 = v4268;

    // 0x140745756: add r12, rax
    r12 = v4946;

    // 0x140745759: imul r14, r15
    r14 = v4938;

    // 0x14074576a: mov r14, r10
    r14 = v4888;

    // 0x14074582a: mov rax, qword ptr [rbp - 0x120]
    rax = v4478;

    // 0x14074583e: mov rdx, rax
    rdx = v5253;

    // 0x14074584e: mov r10, qword ptr [rbp - 0x20]
    r10 = v4590;

    // 0x140745856: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4268;

    // 0x14074585a: sub rsi, r14
    rsi = v5308;

    // 0x140745861: add r14, rax
    r14 = v5318;

    // 0x140745864: imul rsi, qword ptr [rbp - 0x28]
    rsi = v5310;

    // 0x140745870: mov rsi, rdx
    rsi = v5275;

    // 0x1407458d5: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5131;

    // 0x1407458e8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4956;

    // 0x1407458fc: mov r12, qword ptr [rbp - 0x48]
    r12 = v2792;

    // 0x140745918: mov rax, qword ptr [rbp - 0x18]
    rax = v4268;

    // 0x14074591c: sub rax, rcx
    rax = v5588;

    // 0x14074591f: mov r10, rcx
    r10 = v5584;

    // 0x140745922: imul rax, qword ptr [rbp - 0x28]
    rax = v5590;

    // 0x14074592b: mov r13, qword ptr [rbp - 0x118]
    r13 = v4546;

    // 0x140745935: mov rax, qword ptr [rbp - 0x110]
    rax = v4300;

    // 0x140745942: mov r9, rax
    r9 = v5619;

    // 0x140745947: mov r11, rsi
    r11 = v5621;

    // 0x14074595c: add r10, rax
    r10 = v5670;

    // 0x1407459cb: mov r8, rdi
    r8 = v5809;

    // 0x1407459e6: mov r8, qword ptr [rbp - 0x50]
    r8 = v5328;

    // 0x140745a0c: mov r11, qword ptr [rbp - 0x38]
    r11 = v2951;

    // 0x140745a2d: mov r8, rax
    r8 = v5952;

    // 0x140745a30: mov r15, rax
    r15 = v5952;

    // 0x140745a33: xor r8, rbx
    r8 = v5954;

    // 0x140745a3a: mov rsi, r8
    rsi = v5967;

    // 0x140745a48: mov r9, r8
    r9 = v5967;

    // 0x140745a6c: mov r14, r15
    r14 = v5958;

    // 0x140745a6f: xor r14, r10
    r14 = v6027;

    // 0x140745a76: mov rsi, r14
    rsi = v6038;

    // 0x140745a7d: mov r12, r14
    r12 = v6038;

    // 0x140745a8a: xor r9, r8
    r9 = v5967;

    // 0x140745a9c: mov rsi, r11
    rsi = v5923;

    // 0x140745aa9: mov r11, rsi
    r11 = v6104;

    // 0x140745ad6: mov r14, r15
    r14 = v5958;

    // 0x140745add: xor r14, r8
    r14 = v6161;

    // 0x140745ae4: mov rsi, r14
    rsi = v6183;

    // 0x140745aeb: mov r12, r14
    r12 = v6183;

    // 0x140745b37: mov r14, r15
    r14 = v5958;

    // 0x140745b3a: xor r14, r10
    r14 = v6294;

    // 0x140745b41: mov rsi, r14
    rsi = v6305;

    // 0x140745b48: mov r12, r14
    r12 = v6305;

    // 0x140745b52: shr r12, cl
    r12 = v6322;

    // 0x140745b9a: add rsi, rdx
    rsi = v6407;

    // 0x140745ba7: mov r9, qword ptr [rbp - 0x48]
    r9 = v2792;

    // 0x140745bd0: add rax, rdi
    rax = v6462;

    // 0x140745bd3: sub rax, rsi
    rax = v6474;

    // 0x140745bd6: mov r11, qword ptr [rbp - 0x58]
    r11 = v2841;

    // 0x140745bde: add rax, rsi
    rax = v6456;

    // 0x140745be1: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4616;

    // 0x140745c10: lea r10, [rax + rbp]
    r10 = v2782;

    // 0x140745c46: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5842;

    // 0x140745c5a: mov r8, qword ptr [rbp - 0x18]
    r8 = v5600;

    // 0x140745c5e: mov rbx, qword ptr [rbp - 0x98]
    rbx = v5672;

    // 0x140745c70: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3966;

    // 0x140745c77: sub esi, edx
    rsi = t42;

    // 0x140745c79: lea ecx, [r14 + rsi]
    rcx = t42;

    // 0x140745c7d: add ecx, 0x36300000
    rcx = t43;

    // 0x140745c87: add ecx, edx
    rcx = t44;

    // 0x140745ca7: mov r13, qword ptr [rbp - 0x90]
    r13 = v5925;

    // 0x140745cb9: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3992;

    // 0x140745cc4: sub r8, rsi
    r8 = t45;

    // 0x140745ccb: mov rdx, qword ptr [rbp - 0x130]
    rdx = v2811;

    // 0x140745cd2: or rdx, r11
    rdx = v6788;

    // 0x140745cd5: mov r10, r11
    r10 = v6490;

    // 0x140745cdf: sub r14, rsi
    r14 = t46;

    // 0x140745ce2: sub r14, r8
    r14 = v6801;

    // 0x140745ce5: imul r14, rdx
    r14 = v6809;

    // 0x140745cf5: sub rax, rcx
    rax = v6764;

    // 0x140745cf8: imul rax, rdx
    rax = v6847;

    // 0x140745d00: add rbx, rcx
    rbx = v6859;

    // 0x140745d1a: mov rdx, r13
    rdx = v6760;

    // 0x140745d2d: mov r14, qword ptr [rbp - 0x78]
    r14 = v6104;

    // 0x140745d45: add rdx, rcx
    rdx = v6935;

    // 0x140745d55: mov rbx, r9
    rbx = v6429;

    // 0x140745d6e: add rcx, rdi
    rcx = v6462;

    // 0x140745d71: mov r12, qword ptr [rbp - 0x40]
    r12 = v2871;

    // 0x140745d79: sub rcx, rdx
    rcx = v6988;

    // 0x140745d80: add rcx, rdx
    rcx = v6998;

    // 0x140745d83: mov r9, rcx
    r9 = v7014;

    // 0x140745dc8: add rcx, rdx
    rcx = v7070;

    // 0x140745def: add r8, rsi
    r8 = v6772;

    // 0x140745df6: lea rax, [r9 + rbp]
    rax = v2782;

    // 0x140745e0a: mov rax, qword ptr [rbp - 0x68]
    rax = v2949;

    // 0x140745e2e: mov rsi, rbx
    rsi = v6964;

    // 0x140745e5d: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3093;

    // 0x140745e64: mov rax, rdx
    rax = v7279;

    // 0x140745e67: xor rax, r10
    rax = v7277;

    // 0x140745e6e: mov rdi, rax
    rdi = v7290;

    // 0x140745e7d: mov r8, rax
    r8 = v7290;

    // 0x140745e8d: mov r11, r8
    r11 = v7338;

    // 0x140745e9a: mov r8, rdx
    r8 = v7279;

    // 0x140745e9d: mov r9, rdx
    r9 = v7279;

    // 0x140745ea0: xor r8, rax
    r8 = v7347;

    // 0x140745ea7: mov rdi, r8
    rdi = v7360;

    // 0x140745eae: mov rdx, r8
    rdx = v7360;

    // 0x140745ec9: mov r14, r9
    r14 = v7351;

    // 0x140745ecc: xor r14, rbx
    r14 = v7397;

    // 0x140745ed3: mov rdi, r14
    rdi = v7408;

    // 0x140745eda: mov r10, r14
    r10 = v7408;

    // 0x140745f02: mov r8, r9
    r8 = v7351;

    // 0x140745f05: xor r8, rax
    r8 = v7470;

    // 0x140745f0c: mov rdi, r8
    rdi = v7481;

    // 0x140745f13: mov rbx, r8
    rbx = v7481;

    // 0x140745f1d: shr rbx, cl
    rbx = v7498;

    // 0x140745f6d: mov r10, r9
    r10 = v7351;

    // 0x140745f70: xor r10, r8
    r10 = v7594;

    // 0x140745f77: mov rdi, r10
    rdi = v7605;

    // 0x140745f7e: mov r14, r10
    r14 = v7605;

    // 0x140745fac: mov r14, rcx
    r14 = v7670;

    // 0x140745fc0: mov r13, qword ptr [rbp - 0x1a0]
    r13 = v3121;

    // 0x140745fc7: mov r8, r13
    r8 = v7692;

    // 0x140745fca: xor r8, rdx
    r8 = t47;

    // 0x140745fcd: imul r8, rdx
    r8 = t48;

    // 0x140745fd1: mov rsi, r8
    rsi = v7703;

    // 0x140745fd4: shr rsi, 0x3c
    rsi = t49;

    // 0x140745fd8: mov rdi, r8
    rdi = v7703;

    // 0x140745fe2: shr rdi, cl
    rdi = t50;

    // 0x140745fe5: mov ecx, esi
    rcx = t51;

    // 0x140745fe7: shr rdi, cl
    rdi = t52;

    // 0x140745fea: xor rdi, r8
    rdi = t53;

    // 0x140745fed: imul rdi, rdx
    rdi = t54;

    // 0x140745ffb: mov r10, r13
    r10 = v7692;

    // 0x140745ffe: xor r10, r8
    r10 = t55;

    // 0x140746001: imul r10, r8
    r10 = t56;

    // 0x140746005: mov rsi, r10
    rsi = v7761;

    // 0x140746008: shr rsi, 0x3c
    rsi = t57;

    // 0x14074600c: mov rdx, r10
    rdx = v7761;

    // 0x140746012: shr rdx, cl
    rdx = t58;

    // 0x140746015: mov ecx, esi
    rcx = t59;

    // 0x140746017: shr rdx, cl
    rdx = t60;

    // 0x14074601a: xor rdx, r10
    rdx = t61;

    // 0x14074601d: imul rdx, r8
    rdx = t62;

    // 0x140746021: xor rdi, rdx
    rdi = t63;

    // 0x14074602e: xor r9, rdi
    r9 = t64;

    // 0x140746042: mov r8, r13
    r8 = v7692;

    // 0x140746045: xor r8, rdi
    r8 = t65;

    // 0x140746048: imul r8, rdi
    r8 = t66;

    // 0x14074604c: mov rsi, r8
    rsi = v7844;

    // 0x14074604f: shr rsi, 0x3c
    rsi = t67;

    // 0x140746053: mov r10, r8
    r10 = v7844;

    // 0x140746059: shr r10, cl
    r10 = t68;

    // 0x14074605c: mov ecx, esi
    rcx = t69;

    // 0x14074605e: shr r10, cl
    r10 = t70;

    // 0x140746061: xor r10, r8
    r10 = t71;

    // 0x140746064: imul r10, rdi
    r10 = t72;

    // 0x14074606c: xor r10, rdx
    r10 = t73;

    // 0x14074607b: xor r8, r10
    r8 = t74;

    // 0x14074607e: sete cl
    rcx = t75;

    // 0x140746092: mov rbx, r13
    rbx = v7692;

    // 0x140746095: xor rbx, r10
    rbx = t76;

    // 0x140746098: imul rbx, r10
    rbx = t77;

    // 0x14074609c: mov rsi, rbx
    rsi = v7940;

    // 0x14074609f: shr rsi, 0x3c
    rsi = t78;

    // 0x1407460a3: mov r14, rbx
    r14 = v7940;

    // 0x1407460a9: shr r14, cl
    r14 = t79;

    // 0x1407460ac: mov ecx, esi
    rcx = t80;

    // 0x1407460ae: shr r14, cl
    r14 = t81;

    // 0x1407460b1: xor r14, rbx
    r14 = t82;

    // 0x1407460b4: imul r14, r10
    r14 = t83;

    // 0x1407460b8: xor r14, rdx
    r14 = t84;

    // 0x1407460c5: xor rcx, r14
    rcx = t85;

    // 0x1407460cf: or r8, r9
    r8 = t86;

    // 0x1407460d2: or r8, rcx
    r8 = t87;

    // 0x1407460da: setne cl
    rcx = t88;

    // 0x1407460dd: mov rdi, r12
    rdi = v6996;

    // 0x1407460e2: mov r9, rcx
    r9 = v8032;

    // 0x1407460f6: mov r8, qword ptr [rbp - 0x60]
    r8 = v5958;

    // 0x1407460fa: xor r8, rdx
    r8 = v8052;

    // 0x140746101: mov rsi, r8
    rsi = v8063;

    // 0x140746108: mov r10, r8
    r10 = v8063;

    // 0x140746116: mov r11, qword ptr [rbp - 0x28]
    r11 = v6390;

    // 0x14074613a: sub r8, r15
    r8 = v8145;

    // 0x140746141: add r8, r15
    r8 = v7889;

    // 0x140746144: mov rcx, r10
    rcx = v8127;

    // 0x140746147: sub rcx, r8
    rcx = v8167;

    // 0x140746161: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3940;

    // 0x140746168: mov r14, r10
    r14 = v8189;

    // 0x14074616b: xor r14, r9
    r14 = t89;

    // 0x14074616e: imul r14, r9
    r14 = t90;

    // 0x140746172: mov rsi, r14
    rsi = v8200;

    // 0x140746175: shr rsi, 0x3c
    rsi = t91;

    // 0x140746179: mov rdx, r14
    rdx = v8200;

    // 0x14074617c: mov bl, byte ptr [rbp - 1]
    rbx = t92;

    // 0x14074617f: mov ecx, ebx
    rcx = t93;

    // 0x140746181: shr rdx, cl
    rdx = t94;

    // 0x140746184: mov ecx, esi
    rcx = t95;

    // 0x140746186: shr rdx, cl
    rdx = t96;

    // 0x140746189: xor rdx, r14
    rdx = t97;

    // 0x14074618c: imul rdx, r9
    rdx = t98;

    // 0x14074619a: mov r14, r10
    r14 = v8189;

    // 0x14074619d: xor r14, r9
    r14 = t99;

    // 0x1407461a0: imul r14, r9
    r14 = t100;

    // 0x1407461a4: mov rsi, r14
    rsi = v8259;

    // 0x1407461a7: shr rsi, 0x3c
    rsi = t101;

    // 0x1407461ab: mov r12, r14
    r12 = v8259;

    // 0x1407461ae: mov ecx, ebx
    rcx = t102;

    // 0x1407461b0: shr r12, cl
    r12 = t103;

    // 0x1407461b3: mov ecx, esi
    rcx = t104;

    // 0x1407461b5: shr r12, cl
    r12 = t105;

    // 0x1407461b8: xor r12, r14
    r12 = t106;

    // 0x1407461bb: imul r12, r9
    r12 = t107;

    // 0x1407461bf: xor r12, rdx
    r12 = t108;

    // 0x1407461cc: xor r9, r12
    r9 = t109;

    // 0x1407461d9: mov rsi, r10
    rsi = v8189;

    // 0x1407461dc: xor rsi, rax
    rsi = t110;

    // 0x1407461df: imul rsi, rax
    rsi = t111;

    // 0x1407461e3: mov r14, rsi
    r14 = v8332;

    // 0x1407461e6: shr r14, 0x3c
    r14 = t112;

    // 0x1407461ea: mov r12, rsi
    r12 = v8332;

    // 0x1407461ed: mov ecx, ebx
    rcx = t113;

    // 0x1407461ef: shr r12, cl
    r12 = t114;

    // 0x1407461f2: mov ecx, r14d
    rcx = t115;

    // 0x1407461f5: shr r12, cl
    r12 = t116;

    // 0x1407461f8: xor r12, rsi
    r12 = t117;

    // 0x1407461fb: imul r12, rax
    r12 = t118;

    // 0x1407461ff: xor r12, rdx
    r12 = t119;

    // 0x14074620c: xor r14, r12
    r14 = t120;

    // 0x14074620f: or r14, r9
    r14 = t121;

    // 0x14074621c: mov rcx, r10
    rcx = v8189;

    // 0x14074621f: xor rcx, rax
    rcx = t122;

    // 0x140746222: imul rcx, rax
    rcx = t123;

    // 0x140746226: mov rsi, rcx
    rsi = v8412;

    // 0x140746229: shr rsi, 0x3c
    rsi = t124;

    // 0x14074622d: mov r9, rcx
    r9 = v8412;

    // 0x140746230: mov r10, rcx
    r10 = v8412;

    // 0x140746233: mov ecx, ebx
    rcx = t125;

    // 0x140746235: shr r9, cl
    r9 = t126;

    // 0x140746238: mov ecx, esi
    rcx = t127;

    // 0x14074623a: shr r9, cl
    r9 = t128;

    // 0x14074623d: xor r9, r10
    r9 = t129;

    // 0x140746240: imul r9, rax
    r9 = t130;

    // 0x140746244: xor r9, rdx
    r9 = t131;

    // 0x140746251: xor rcx, r9
    rcx = t132;

    // 0x140746258: or rcx, r14
    rcx = t133;

    // 0x14074625b: mov rax, qword ptr [rbp - 0x70]
    rax = v6817;

    // 0x14074625f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7128;

    // 0x140746263: movzx eax, word ptr [rax + rcx]
    rax = t134;

    // 0x140746275: mov rax, qword ptr [rbp - 0x168]
    rax = v6875;

    // 0x14074627c: movzx eax, word ptr [rcx + rax]
    rax = t135;

    // 0x14074628c: setne al
    rax = t136;

    // 0x14074628f: add rdi, r8
    rdi = v8159;

    // 0x140746292: mov r10, qword ptr [rbp - 0x58]
    r10 = v2841;

    // 0x140746299: mov r11, rax
    r11 = v8539;

    // 0x1407462aa: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3637;

    // 0x1407462b8: mov rsi, rax
    rsi = v8570;

    // 0x1407462bf: mov r9, rax
    r9 = v8570;

    // 0x1407462c2: mov ecx, ebx
    rcx = t137;

    // 0x1407462cc: mov r15, qword ptr [rbp - 0x20]
    r15 = v4590;

    // 0x1407462d3: xor r9, rax
    r9 = v8570;

    // 0x1407462e5: mov r14, rdi
    r14 = v8529;

    // 0x1407462eb: mov rsi, r14
    rsi = v8644;

    // 0x1407462f2: mov rcx, r9
    rcx = v8624;

    // 0x1407462f5: sub rcx, rdi
    rcx = v8658;

    // 0x1407462f8: sub rcx, rsi
    rcx = v8660;

    // 0x140746314: sub r14, r11
    r14 = v8644;

    // 0x140746321: mov r10, r13
    r10 = v7692;

    // 0x140746324: mov rdx, r13
    rdx = v7692;

    // 0x140746327: xor rdx, r8
    rdx = t138;

    // 0x14074632a: imul rdx, r8
    rdx = t139;

    // 0x14074632e: mov rax, rdx
    rax = v8724;

    // 0x140746331: shr rax, 0x3c
    rax = t140;

    // 0x140746335: mov r13, rdx
    r13 = v8724;

    // 0x14074633e: shr r13, cl
    r13 = t141;

    // 0x140746341: mov ecx, eax
    rcx = t142;

    // 0x140746343: shr r13, cl
    r13 = t143;

    // 0x140746350: add rcx, r14
    rcx = v8758;

    // 0x140746353: xor r13, rdx
    r13 = t144;

    // 0x140746356: imul r13, r8
    r13 = t145;

    // 0x14074635a: xor r13, qword ptr [rbp - 0xb8]
    r13 = t146;

    // 0x140746361: sub r13, rdi
    r13 = v8779;

    // 0x140746364: sub r13, rsi
    r13 = v8786;

    // 0x140746367: sub r13, r12
    r13 = v8794;

    // 0x14074636a: mov rax, qword ptr [rbp - 0x68]
    rax = v2949;

    // 0x140746375: mov r9, rax
    r9 = v8812;

    // 0x14074637f: sub r13, rcx
    r13 = v8802;

    // 0x14074638c: add rax, r13
    rax = t147;

    // 0x14074638f: add rdi, qword ptr [rbp - 0x138]
    rdi = v3914;

    // 0x140746396: add rdi, r11
    rdi = v8854;

    // 0x140746399: add rdi, rcx
    rdi = v8862;

    // 0x1407463a9: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3526;

    // 0x1407463b4: add rcx, rax
    rcx = v8880;

    // 0x1407463c5: mov rsi, r10
    rsi = v8713;

    // 0x1407463c8: mov rcx, r10
    rcx = v8713;

    // 0x1407463cb: and rcx, rax
    rcx = t148;

    // 0x1407463ce: add rcx, rcx
    rcx = t149;

    // 0x1407463d1: add rax, r10
    rax = t150;

    // 0x1407463d4: mov rdx, rax
    rdx = v8934;

    // 0x1407463d7: sub rax, rcx
    rax = t151;

    // 0x1407463e4: mov rdi, r10
    rdi = v8713;

    // 0x1407463e7: and rdi, rcx
    rdi = t152;

    // 0x1407463ea: and rdx, rcx
    rdx = t153;

    // 0x1407463ed: and rax, rcx
    rax = t154;

    // 0x1407463f0: mov rcx, r10
    rcx = v8713;

    // 0x1407463f3: shr rcx, 0x23
    rcx = t155;

    // 0x1407463f7: shr rsi, 0x22
    rsi = t156;

    // 0x1407463fb: and esi, 0x1383d196
    rsi = t157;

    // 0x140746407: seta r8b
    r8 = t158;

    // 0x14074640b: mov rbx, qword ptr [rbp - 0x178]
    rbx = v7082;

    // 0x140746412: mov r14, qword ptr [rbp - 0x170]
    r14 = v7149;

    // 0x140746419: mov r10, qword ptr [rbp - 0x148]
    r10 = v7178;

    // 0x140746424: or r8d, esi
    r8 = t159;

    // 0x140746437: adc ecx, 0
    rcx = t160;

    // 0x140746441: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7193;

    // 0x140746449: sub ecx, r8d
    rcx = t161;

    // 0x14074644c: add ecx, 0x9c1e8cb
    rcx = t162;

    // 0x140746452: shl rcx, 0x23
    rcx = t163;

    // 0x140746456: or rcx, rax
    rcx = t164;

    // 0x140746459: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3927;

    // 0x140746460: sub rdi, rcx
    rdi = t165;

    // 0x140746463: mov rax, r9
    rax = v8823;

    // 0x140746466: mov rsi, qword ptr [rbp - 0x130]
    rsi = v2811;

    // 0x14074646d: or rax, rsi
    rax = v9133;

    // 0x140746472: mov r8, qword ptr [rbp - 0x150]
    r8 = v7994;

    // 0x140746479: or r8, qword ptr [rbp - 0x158]
    r8 = t166;

    // 0x140746480: sete dl
    rdx = t167;

    // 0x140746483: mov r10, qword ptr [rbp - 0x160]
    r10 = v7916;

    // 0x14074648a: and r10d, edx
    r10 = t168;

    // 0x14074648d: or rax, r11
    rax = v9135;

    // 0x140746490: mov rdx, r10
    rdx = v9163;

    // 0x140746493: or rdx, qword ptr [rbp - 0x10]
    rdx = v9177;

    // 0x140746497: or rdx, rax
    rdx = t169;

    // 0x14074649a: mov r9, qword ptr [rbp - 0x28]
    r9 = v8098;

    // 0x14074649e: or r15, r9
    r15 = v9193;

    // 0x1407464a1: or r15, rdx
    r15 = v9186;

    // 0x1407464ab: mov rdx, rdi
    rdx = v9123;

    // 0x1407464ae: imul rdx, r15
    rdx = t170;

    // 0x1407464b2: add rdx, rcx
    rdx = t171;

    // 0x1407464bc: or r10, rsi
    r10 = t172;

    // 0x1407464bf: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4300;

    // 0x1407464c8: mov rdi, qword ptr [rbp - 0x188]
    rdi = v5621;

    // 0x1407464d5: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4546;

    // 0x1407464de: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v4616;

    // 0x1407464ea: add rcx, rcx
    rcx = v9280;

    // 0x1407464f1: mov rcx, rsi
    rcx = v9252;

    // 0x1407464f4: mov rdi, qword ptr [rbp - 0x128]
    rdi = v4423;

    // 0x140746502: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v4888;

    // 0x140746509: mov r11, rsi
    r11 = v9319;

    // 0x14074650f: mov r8, qword ptr [rbp - 0x120]
    r8 = v4478;

    // 0x140746516: mov rdx, r8
    rdx = v9331;

    // 0x14074653c: add rdi, rdi
    rdi = v9402;

    // 0x140746552: mov rsi, qword ptr [rbp - 0x198]
    rsi = v5247;

    // 0x14074655d: add rdx, rcx
    rdx = v9468;

    // 0x140746560: add rsi, rsi
    rsi = v9470;

    // 0x140746563: sub rdx, rsi
    rdx = v9477;

    // 0x140746588: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3093;

    // 0x14074659f: or rdx, rcx
    rdx = v9555;

    // 0x1407465be: mov r15, qword ptr [rbp - 0x70]
    r15 = v8493;

    // 0x1407465c2: sub r13, r15
    r13 = t173;

    // 0x1407465c5: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8539;

    // 0x1407465c9: or r10, rsi
    r10 = v9245;

    // 0x1407465cc: or r10, r9
    r10 = v9593;

    // 0x1407465cf: mov rdi, r13
    rdi = v9583;

    // 0x1407465d2: imul rdi, r10
    rdi = t174;

    // 0x1407465d6: mov rbx, r10
    rbx = v9600;

    // 0x1407465d9: lea r8, [rdi + r15]
    r8 = t175;

    // 0x1407465dd: sub rcx, r8
    rcx = t176;

    // 0x1407465e0: mov r9, qword ptr [rbp - 0x20]
    r9 = v8606;

    // 0x1407465e8: sub rdx, r8
    rdx = t177;

    // 0x1407465eb: add r8, rcx
    r8 = v9615;

    // 0x1407465ee: sub rdx, rcx
    rdx = v9631;

    // 0x1407465f1: add rcx, rdi
    rcx = v9609;

    // 0x1407465f4: sub r13, rcx
    r13 = t178;

    // 0x1407465f7: mov r10, qword ptr [rbp - 0xb8]
    r10 = v8812;

    // 0x140746602: add r8, rdx
    r8 = v9639;

    // 0x140746605: sub r13, rdx
    r13 = v9663;

    // 0x140746610: add r13, r8
    r13 = v9677;

    // 0x140746613: mov rcx, qword ptr [rbp - 0x190]
    rcx = v6265;

    // 0x140746621: mov r12, qword ptr [rbp - 0x180]
    r12 = v6373;

    // 0x14074662b: or r12, rsi
    r12 = v9716;

    // 0x140746631: or r12, r9
    r12 = v9730;

    // 0x14074663e: imul rax, r12
    rax = v9744;

    // 0x14074664f: imul rdx, qword ptr [rbp - 0x108]
    rdx = v3966;

    // 0x140746661: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5958;

    // 0x140746665: mov r8, rsi
    r8 = v9766;

    // 0x140746668: xor r8, rdi
    r8 = v9764;

    // 0x14074666f: mov rax, r8
    rax = v9777;

    // 0x140746676: mov r14, r8
    r14 = v9777;

    // 0x140746699: mov rcx, rsi
    rcx = v9766;

    // 0x14074669c: xor rcx, rdi
    rcx = v9823;

    // 0x1407466a3: mov rax, rcx
    rax = v9834;

    // 0x1407466aa: mov r8, rcx
    r8 = v9834;

    // 0x1407466ad: mov rsi, rcx
    rsi = v9834;

    // 0x1407466ee: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v3979;

    // 0x1407466f5: mov rax, qword ptr [rbp - 0x100]
    rax = v3992;

    // 0x1407466fc: sub rsi, rax
    rsi = t179;

    // 0x1407466ff: imul rsi, r12
    rsi = v9912;

    // 0x140746703: add rsi, rax
    rsi = t180;

    // 0x140746710: add r8, rax
    r8 = t181;

    // 0x140746713: add r8, rdi
    r8 = t182;

    // 0x140746716: imul r8, r12
    r8 = v9942;

    // 0x140746727: add rax, r8
    rax = t183;

    // 0x14074672a: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v4879;

    // 0x140746734: mov rcx, r11
    rcx = v9323;

    // 0x14074673a: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2792;

    // 0x14074674c: add rdi, rdi
    rdi = v10009;

    // 0x140746762: lea r8, [rcx + rdi]
    r8 = v10042;

    // 0x140746766: mov r12, rcx
    r12 = v9984;

    // 0x14074679a: mov r12, qword ptr [rbp - 0x1c0]
    r12 = v2673;

    // 0x1407467a1: mov r8, qword ptr [rbp - 0x40]
    r8 = v8894;

    // 0x1407467a9: mov r8, qword ptr [rbp - 0xd0]
    r8 = v9226;

    // 0x1407467cd: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v3776;

    // 0x1407467ea: or rcx, r14
    rcx = v10081;

    // 0x1407467ed: mov rax, qword ptr [rbp - 0x238]
    rax = v2915;

    // 0x1407467f4: or rax, r10
    rax = v10236;

    // 0x1407467f7: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v4234;

    // 0x140746801: mov rax, qword ptr [rbp - 0x1e0]
    rax = v4128;

    // 0x14074680f: or rax, rdx
    rax = v10256;

    // 0x140746812: mov rdi, rax
    rdi = v10263;

    // 0x140746831: add rdx, qword ptr [rbp - 0x1f0]
    rdx = v10280;

    // 0x140746838: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3526;

    // 0x14074683f: or rdi, r14
    rdi = v10270;

    // 0x140746842: imul rdx, rdi
    rdx = v10284;

    // 0x140746851: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8512;

    // 0x140746858: lea rax, [rdx + r15]
    rax = t184;

    // 0x14074685c: add rax, 8
    rax = t185;

    // 0x140746866: lea rax, [rdx + r15]
    rax = t184;

    // 0x14074686a: setb cl
    rcx = t186;

    // 0x140746870: adc ecx, 0
    rcx = t187;

    // 0x140746873: shl rcx, 0x23
    rcx = t188;

    // 0x140746877: add rax, rcx
    rax = t189;

    // 0x14074687a: add rax, 8
    rax = t190;

    // 0x14074687e: mov rcx, qword ptr [rbp - 0x200]
    rcx = v4018;

    // 0x140746885: sub rcx, rax
    rcx = t191;

    // 0x140746888: imul rcx, qword ptr [rbp - 0xc0]
    rcx = t192;

    // 0x140746890: add rcx, rax
    rcx = t193;

    // 0x14074689b: mov r8, qword ptr [rbp - 0x208]
    r8 = v4044;

    // 0x1407468b3: mov rdi, qword ptr [rbp - 0x210]
    rdi = v4031;

    // 0x1407468cd: mov r8, rdi
    r8 = v10460;

    // 0x1407468d0: mov ecx, dword ptr [rbp - 0xdc]
    rcx = t194;

    // 0x1407468d6: and cl, byte ptr [rbp - 2]
    rcx = t195;

    // 0x1407468d9: and cl, byte ptr [rbp - 0x68]
    rcx = t196;

    // 0x1407468df: mov rdi, qword ptr [rbp - 0x230]
    rdi = v3397;

    // 0x1407468e8: or rdi, qword ptr [rbp - 0x228]
    rdi = v3546;

    // 0x1407468ef: imul r8, rdi
    r8 = v10468;

    // 0x1407468f3: imul rdi, rdx
    rdi = v10452;

    // 0x1407468ff: mov rcx, qword ptr [rbp - 0x220]
    rcx = v3791;

    // 0x140746928: mov rcx, qword ptr [rbp - 0x218]
    rcx = v4057;

    // 0x14074692f: imul rdx, rcx
    rdx = t197;

    // 0x140746933: sub rcx, rax
    rcx = t198;

    // 0x140746936: imul rbx, rcx
    rbx = t199;

    // 0x14074693a: add rax, rbx
    rax = t200;

    // 0x140746947: sub rdi, rax
    rdi = t201;

    // 0x14074694a: mov r15, qword ptr [rbp - 0x20]
    r15 = v8606;

    // 0x140746952: sub rdx, rax
    rdx = t202;

    // 0x140746955: add rax, rdi
    rax = v10584;

    // 0x140746958: sub rdx, rdi
    rdx = v10608;

    // 0x14074695b: add rdi, rbx
    rdi = v10580;

    // 0x14074695e: sub rcx, rdi
    rcx = t203;

    // 0x140746965: mov rbx, r10
    rbx = v9671;

    // 0x140746968: add rax, rdx
    rax = v10616;

    // 0x14074696b: sub rcx, rdx
    rcx = v10640;

    // 0x140746972: add rcx, rax
    rcx = v10654;

    // 0x140746987: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3914;

    // 0x1407469a6: mov r11, qword ptr [rbp - 0x88]
    r11 = v7670;

    // 0x1407469be: sub rdi, rax
    rdi = v10695;

    // 0x1407469c4: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8098;

    // 0x1407469cc: add rax, rcx
    rax = v10757;

    // 0x1407469cf: sub rdi, rcx
    rdi = v10739;

    // 0x1407469e0: mov r8, rax
    r8 = v10761;

    // 0x1407469e6: mov r13, qword ptr [rbp - 0x10]
    r13 = v8539;

    // 0x1407469ee: sub rdi, r8
    rdi = v10769;

    // 0x1407469f8: sub rdi, rcx
    rdi = v10803;

    // 0x140746a08: add r8, rax
    r8 = v10761;

    // 0x140746a0b: add r8, rcx
    r8 = v10819;

    // 0x140746a18: add rax, r8
    rax = v10857;

    // 0x140746a1f: add rax, r9
    rax = v10859;

    // 0x140746a7c: add rcx, rdx
    rcx = v10939;

    // 0x140746a87: sub rdx, rcx
    rdx = v10935;

    // 0x140746a94: add rdi, rdx
    rdi = v10961;

    // 0x140746a9b: sub rdx, rdi
    rdx = v10953;

    // 0x140746a9e: mov rsi, r13
    rsi = v10797;

    // 0x140746aa5: sub rdx, rsi
    rdx = v10975;

    // 0x140746aa8: mov r10, rsi
    r10 = v10985;

    // 0x140746ab5: add r8, rdx
    r8 = v10999;

    // 0x140746abc: sub rdx, r8
    rdx = v10989;

    // 0x140746ac9: add r9, rdx
    r9 = v11021;

    // 0x140746ad0: sub rdx, r9
    rdx = v11013;

    // 0x140746add: add rsi, rdx
    rsi = v11043;

    // 0x140746ae4: add rax, qword ptr [rbp - 0x140]
    rax = v3953;

    // 0x140746aeb: add rax, rcx
    rax = v11057;

    // 0x140746aee: add rax, rdi
    rax = v11065;

    // 0x140746af1: add rax, r10
    rax = v11073;

    // 0x140746af4: add rax, r8
    rax = v11081;

    // 0x140746af7: add rax, r9
    rax = v11089;

    // 0x140746afa: add rax, rsi
    rax = v11097;

    // 0x140746b15: pop rbp
    rbp = v2057;

    // 0x141d4ea08: mov rbp, rsp
    rbp = v11144;

    // 0x141d4ea12: mov rsi, qword ptr [r12 + 0x1b0]
    rsi = v10731;

    // 0x141d4ea4b: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141d4ea78: imul rdx, rdi
    rdx = v11254;

    // 0x141d4ea7c: mov r14, rdi
    r14 = v11208;

    // 0x141d4eaea: mov rcx, rsi
    rcx = v11166;

    // 0x141d4eb05: mov rdi, rax
    rdi = v11431;

    // 0x141d4eb08: mov r8, rax
    r8 = v11431;

    // 0x141d4eb12: mov rsi, rdi
    rsi = v11446;

    // 0x141d4eb1b: mov r9, rcx
    r9 = v11420;

    // 0x141d4eb2a: mov rax, rdi
    rax = v11446;

    // 0x141d4eb37: xor rax, rdi
    rax = v11446;

    // 0x141d4eb48: mov rdi, r8
    rdi = v11437;

    // 0x141d4eb4b: mov r10, r8
    r10 = v11437;

    // 0x141d4eb55: mov rsi, rdi
    rsi = v11527;

    // 0x141d4eb5c: mov r8, rdi
    r8 = v11527;

    // 0x141d4eb69: xor r8, rdi
    r8 = v11527;

    // 0x141d4eb73: mov r15, r9
    r15 = v11461;

    // 0x141d4eb86: mov rdx, rax
    rdx = v11510;

    // 0x141d4ebae: mov r8, r10
    r8 = v11518;

    // 0x141d4ebb1: mov r11, r10
    r11 = v11518;

    // 0x141d4ebc2: mov rsi, r8
    rsi = v11658;

    // 0x141d4ebc9: mov r9, r8
    r9 = v11658;

    // 0x141d4ebdf: xor r9, r8
    r9 = v11658;

    // 0x141d4ec0d: mov r8, r11
    r8 = v11638;

    // 0x141d4ec17: mov rsi, r8
    rsi = v11756;

    // 0x141d4ec1e: mov r9, r8
    r9 = v11756;

    // 0x141d4ec2c: xor r9, r8
    r9 = v11756;

    // 0x141d4ec50: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141d4ec5f: mov r9, rcx
    r9 = v11840;

    // 0x141d4ec62: mov rdx, rcx
    rdx = v11840;

    // 0x141d4ec65: xor r9, r8
    r9 = t204;

    // 0x141d4ec68: imul r9, r8
    r9 = t205;

    // 0x141d4ec6c: mov rsi, r9
    rsi = v11855;

    // 0x141d4ec6f: shr rsi, 0x3c
    rsi = t206;

    // 0x141d4ec7e: mov rdi, r9
    rdi = v11855;

    // 0x141d4ec84: shr rdi, cl
    rdi = t207;

    // 0x141d4ec87: mov ecx, esi
    rcx = t208;

    // 0x141d4ec89: shr rdi, cl
    rdi = t209;

    // 0x141d4ec8c: xor rdi, r9
    rdi = t210;

    // 0x141d4ec8f: imul rdi, r8
    rdi = t211;

    // 0x141d4ec9d: mov r9, rdx
    r9 = v11846;

    // 0x141d4eca0: xor r9, r8
    r9 = t212;

    // 0x141d4eca3: imul r9, r8
    r9 = t213;

    // 0x141d4eca7: mov rsi, r9
    rsi = v11928;

    // 0x141d4ecaa: shr rsi, 0x3c
    rsi = t214;

    // 0x141d4ecae: mov r11, r9
    r11 = v11928;

    // 0x141d4ecb4: shr r11, cl
    r11 = t215;

    // 0x141d4ecb7: mov ecx, esi
    rcx = t216;

    // 0x141d4ecb9: shr r11, cl
    r11 = t217;

    // 0x141d4ecbc: xor r11, r9
    r11 = t218;

    // 0x141d4ecbf: imul r11, r8
    r11 = t219;

    // 0x141d4eccf: xor rdi, r11
    rdi = t220;

    // 0x141d4ece1: sete al
    rax = t221;

    // 0x141d4ecfb: mov r10, rdx
    r10 = v11846;

    // 0x141d4ed05: mov r8, rdx
    r8 = v11846;

    // 0x141d4ed08: xor r8, rdi
    r8 = t222;

    // 0x141d4ed0b: imul r8, rdi
    r8 = t223;

    // 0x141d4ed0f: mov rsi, r8
    rsi = v12054;

    // 0x141d4ed12: shr rsi, 0x3c
    rsi = t224;

    // 0x141d4ed16: mov r9, r8
    r9 = v12054;

    // 0x141d4ed20: shr r9, cl
    r9 = t225;

    // 0x141d4ed23: mov ecx, esi
    rcx = t226;

    // 0x141d4ed25: shr r9, cl
    r9 = t227;

    // 0x141d4ed28: xor r9, r8
    r9 = t228;

    // 0x141d4ed2b: imul r9, rdi
    r9 = t229;

    // 0x141d4ed2f: mov rdx, r11
    rdx = v11969;

    // 0x141d4ed39: xor r9, r11
    r9 = t230;

    // 0x141d4ed50: sete r15b
    r15 = t231;

    // 0x141d4ed62: mov r9, r10
    r9 = v12032;

    // 0x141d4ed65: xor r9, rdi
    r9 = t232;

    // 0x141d4ed68: imul r9, rdi
    r9 = t233;

    // 0x141d4ed6c: mov rsi, r9
    rsi = v12154;

    // 0x141d4ed6f: shr rsi, 0x3c
    rsi = t234;

    // 0x141d4ed73: mov r11, r9
    r11 = v12154;

    // 0x141d4ed79: shr r11, cl
    r11 = t235;

    // 0x141d4ed7c: mov ecx, esi
    rcx = t236;

    // 0x141d4ed7e: shr r11, cl
    r11 = t237;

    // 0x141d4ed81: xor r11, r9
    r11 = t238;

    // 0x141d4ed84: imul r11, rdi
    r11 = t239;

    // 0x141d4ed88: mov r10d, eax
    r10 = t240;

    // 0x141d4ed8b: and r10b, r15b
    r10 = t241;

    // 0x141d4ed8e: and r10b, r14b
    r10 = t242;

    // 0x141d4ed91: xor r11, rdx
    r11 = t243;

    // 0x141d4eda3: sete dl
    rdx = t244;

    // 0x141d4edb0: mov rax, qword ptr [r12 + 0x1a0]
    rax = v10890;

    // 0x141d4edc2: mov r15, rax
    r15 = v12253;

    // 0x141d4edcc: mov rdi, r15
    rdi = v12266;

    // 0x141d4edd3: mov r9, qword ptr [rbp - 0x70]
    r9 = v11461;

    // 0x141d4edde: mov r11, r15
    r11 = v12266;

    // 0x141d4edfc: mov r15, rax
    r15 = v12253;

    // 0x141d4ee06: mov rdi, r15
    rdi = v12332;

    // 0x141d4ee0d: mov rbx, r12
    rbx = v10129;

    // 0x141d4ee17: mov r12, r15
    r12 = v12332;

    // 0x141d4ee45: mov r12, rax
    r12 = v12253;

    // 0x141d4ee56: mov rdi, r12
    rdi = v12427;

    // 0x141d4ee5d: mov r13, r12
    r13 = v12427;

    // 0x141d4ee95: mov rdi, rax
    rdi = v12503;

    // 0x141d4ee9c: mov r13, rax
    r13 = v12503;

    // 0x141d4eea6: shr r13, cl
    r13 = v12520;

    // 0x141d4eec0: movzx eax, r10b
    rax = t245;

    // 0x141d4eec4: and eax, edx
    rax = t246;

    // 0x141d4ef0b: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v11518;

    // 0x141d4ef12: mov r14, r8
    r14 = v12657;

    // 0x141d4ef1c: mov rdi, r14
    rdi = v12668;

    // 0x141d4ef23: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v11463;

    // 0x141d4ef2d: mov r11, r14
    r11 = v12668;

    // 0x141d4ef44: mov r12, r8
    r12 = v12657;

    // 0x141d4ef4e: mov rdi, r12
    rdi = v12722;

    // 0x141d4ef55: mov rax, r12
    rax = v12722;

    // 0x141d4ef70: mov rcx, rax
    rcx = v12773;

    // 0x141d4ef79: mov r12, qword ptr [rbp - 0x30]
    r12 = v11390;

    // 0x141d4ef86: mov rbx, rcx
    rbx = v12777;

    // 0x141d4efa7: mov r14, r8
    r14 = v12657;

    // 0x141d4efb1: mov rdi, r14
    rdi = v12838;

    // 0x141d4efb8: mov r15, r14
    r15 = v12838;

    // 0x141d4efc9: shr r15, cl
    r15 = v12866;

    // 0x141d4f005: mov rdi, r8
    rdi = v12946;

    // 0x141d4f00c: mov r12, r8
    r12 = v12946;

    // 0x141d4f03e: mov rdi, rcx
    rdi = v13018;

    // 0x141d4f060: or rdx, rsi
    rdx = v13067;

    // 0x141d4f063: mov r8, rsi
    r8 = v13067;

    // 0x141d4f070: or rdx, rcx
    rdx = v13089;

    // 0x141d4f073: or rdx, rdi
    rdx = v13025;

    // 0x141d4f07d: or rdx, qword ptr [rbp - 0xa8]
    rdx = v12568;

    // 0x141d4f08b: or rdx, rax
    rdx = v13116;

    // 0x141d4f098: imul rsi, rdx
    rsi = t247;

    // 0x141d4f0a6: add rdx, rsi
    rdx = t248;

    // 0x141d4f0a9: mov rsi, rdx
    rsi = v13149;

    // 0x141d4f0ac: or cl, byte ptr [rbp - 0x80]
    rcx = t249;

    // 0x141d4f0af: mov dl, byte ptr [rbp - 0xc0]
    rdx = t250;

    // 0x141d4f0b5: or dl, byte ptr [rbp - 0x88]
    rdx = t251;

    // 0x141d4f0bb: or dl, cl
    rdx = t252;

    // 0x141d4f0bd: movzx ecx, dl
    rcx = t253;

    // 0x141d4f0c7: or rcx, r8
    rcx = v13184;

    // 0x141d4f0ca: or rcx, rdi
    rcx = v13197;

    // 0x141d4f0cd: or rcx, rax
    rcx = v13204;

    // 0x141d4f0da: imul rdx, rcx
    rdx = t254;

    // 0x141d4f0e8: add rax, rdx
    rax = t255;

    // 0x141d4f0f3: movsd xmm1, qword ptr [rbp - 0x1e0]
    zmm1 = 0xffffffffffffffff;

    // 0x141d4f0fb: movlhps xmm0, xmm1
    zmm0 = 0xffffffffffffffffa6d9d90d10a9e7da;

    // 0x141d4f0fe: mov r9, qword ptr [rbp - 0x148]
    r9 = v10129;

    // 0x141d4f105: imul rsi, qword ptr [r9 + 0xf8]
    rsi = t256;

    // 0x141d4f135: add rax, qword ptr [r9 + 0xc0]
    rax = v2390;

    // 0x141d4f143: mov rax, qword ptr [r9]
    rax = v10131;

    // 0x141d4f14d: mov rax, qword ptr [r9 + 0x30]
    rax = v2050;

    // 0x141d4f158: mov rax, qword ptr [r9 + 0xf0]
    rax = v9697;

    // 0x141d4f166: mov rax, qword ptr [r9 + 0x128]
    rax = v10305;

    // 0x141d4f174: mov rax, qword ptr [r9 + 0x168]
    rax = v10521;

    // 0x141d4f182: mov rax, qword ptr [r9 + 0x160]
    rax = v10513;

    // 0x141d4f190: mov rax, qword ptr [r9 + 0x170]
    rax = v10674;

    // 0x141d4f19e: mov rax, qword ptr [r9 + 0x198]
    rax = v10871;

    // 0x141d4f1b6: mov rax, qword ptr [rbp - 8]
    rax = v11287;

    // 0x141d4f1c8: mov r11, qword ptr [rbp - 0x70]
    r11 = v11461;

    // 0x141d4f1e0: mov r8, qword ptr [rbp - 0xa0]
    r8 = v11210;

    // 0x141d4f1e7: mov rcx, r8
    rcx = v13456;

    // 0x141d4f1f8: mov r9, rcx
    r9 = v13462;

    // 0x141d4f1fb: mov r15, qword ptr [rbp - 0x30]
    r15 = v11390;

    // 0x141d4f322: mov rsi, rax
    rsi = v13772;

    // 0x141d4f342: mov r12, rax
    r12 = v13801;

    // 0x141d4f345: mov rax, r15
    rax = v13474;

    // 0x141d4f367: mov r8, r14
    r8 = v13460;

    // 0x141d4f38d: mov rbx, qword ptr [rbp - 0x20]
    rbx = v13601;

    // 0x141d4f395: mov rcx, qword ptr [rbp - 8]
    rcx = v13639;

    // 0x141d4f3ac: mov rcx, r13
    rcx = v13704;

    // 0x141d4f404: mov r8, r14
    r8 = v13885;

    // 0x141d4f436: mov rax, r9
    rax = v13840;

    // 0x141d4f4b9: mov r14, qword ptr [rbp - 0x60]
    r14 = v13472;

    // 0x141d4f51c: mov r12, r13
    r12 = v14385;

    // 0x141d4f579: mov r11, rax
    r11 = v14575;

    // 0x141d4f5d7: mov rcx, qword ptr [rbp - 8]
    rcx = v13901;

    // 0x141d4f5df: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v13916;

    // 0x141d4f5ee: mov rcx, qword ptr [rbp - 0x50]
    rcx = v13723;

    // 0x141d4f5f2: mov rdi, qword ptr [rbp - 0x78]
    rdi = v13941;

    // 0x141d4f606: mov r13, qword ptr [rbp - 0x70]
    r13 = v11461;

    // 0x141d4f61d: mov r11, rcx
    r11 = v14796;

    // 0x141d4f620: mov rcx, rsi
    rcx = v14738;

    // 0x141d4f625: mov r8, qword ptr [rbp - 0xf0]
    r8 = v13817;

    // 0x141d4f634: mov r9, rcx
    r9 = v14806;

    // 0x141d4f63e: mov r10, r8
    r10 = v14810;

    // 0x141d4f64c: mov r8, rax
    r8 = v14862;

    // 0x141d4f659: mov rdi, rax
    rdi = v14884;

    // 0x141d4f68a: mov r8, qword ptr [rbp - 0x30]
    r8 = v11390;

    // 0x141d4f713: mov r10, qword ptr [rbp - 0x38]
    r10 = v13956;

    // 0x141d4f734: mov rdx, qword ptr [rbp - 0x68]
    rdx = v11225;

    // 0x141d4f78b: sub rax, rcx
    rax = v15293;

    // 0x141d4f79b: mov rax, qword ptr [rbp - 0xa0]
    rax = v11210;

    // 0x141d4f7a5: add r9, rcx
    r9 = v15321;

    // 0x141d4f7ac: add r9, rdx
    r9 = v15329;

    // 0x141d4f7b6: mov rsi, qword ptr [rbp - 0x48]
    rsi = v13437;

    // 0x141d4f7d0: mov r9, rsi
    r9 = v15377;

    // 0x141d4f7d8: mov rdx, qword ptr [rbp - 0x40]
    rdx = v13027;

    // 0x141d4f7df: mov rax, qword ptr [rbp - 0x1b8]
    rax = v13323;

    // 0x141d4f7e6: mov ebx, eax
    rbx = t257;

    // 0x141d4f7e8: and ebx, 0xffffff00
    rbx = t258;

    // 0x141d4f7f8: or ebx, eax
    rbx = t259;

    // 0x141d4f84b: mov rcx, r9
    rcx = v15400;

    // 0x141d4f8b7: sub r11d, ebx
    r11 = t260;

    // 0x141d4f8ba: lea eax, [r14 + r11]
    rax = t261;

    // 0x141d4f8be: add eax, 0xc0880000
    rax = t262;

    // 0x141d4f8c7: add eax, ebx
    rax = t259;

    // 0x141d4f8d9: mov r13, qword ptr [rbp - 0x70]
    r13 = v11461;

    // 0x141d4f8e0: mov rsi, qword ptr [rbp - 0x60]
    rsi = v13472;

    // 0x141d4f940: mov rax, qword ptr [rbp - 0x80]
    rax = v13840;

    // 0x141d4f951: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v14359;

    // 0x141d4f970: mov r13, qword ptr [rbp - 0x1a8]
    r13 = v13834;

    // 0x141d4f98a: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v14806;

    // 0x141d4f9bf: mov r8, qword ptr [rbp - 0xf0]
    r8 = v13817;

    // 0x141d4f9c9: mov rsi, qword ptr [rbp - 0x48]
    rsi = v15400;

    // 0x141d4f9e1: mov r9, rcx
    r9 = v15971;

    // 0x141d4fa18: mov rax, qword ptr [rbp - 0x120]
    rax = v14385;

    // 0x141d4fa3a: mov rcx, rax
    rcx = v16224;

    // 0x141d4fa49: mov r14, rdx
    r14 = v16288;

    // 0x141d4fa4c: mov rdx, r9
    rdx = v16104;

    // 0x141d4fa74: mov rax, qword ptr [rbp - 0xb0]
    rax = v14359;

    // 0x141d4fa89: mov r9, qword ptr [rbp - 0x80]
    r9 = v13840;

    // 0x141d4fb2d: mov rax, qword ptr [rbp - 0x30]
    rax = v11390;

    // 0x141d4fb31: mov rsi, qword ptr [rbp - 0x68]
    rsi = v15799;

    // 0x141d4fb3d: mov r8, qword ptr [rbp - 0xa0]
    r8 = v15867;

    // 0x141d4fb5e: mov rdi, qword ptr [rbp - 0x118]
    rdi = v15920;

    // 0x141d4fb72: mov r10, qword ptr [rbp - 0x1f0]
    r10 = v15983;

    // 0x141d4fb86: mov r8, qword ptr [rbp - 0x38]
    r8 = v16084;

    // 0x141d4fb94: mov r8, qword ptr [rbp - 0x40]
    r8 = v16145;

    // 0x141d4fba5: mov r8, qword ptr [rbp - 0x60]
    r8 = v16196;

    // 0x141d4fbbc: mov r8, qword ptr [rbp - 0x28]
    r8 = v16251;

    // 0x141d4fbee: mov rcx, qword ptr [rbp - 0x50]
    rcx = v14862;

    // 0x141d4fbf2: mov rbx, qword ptr [rbp - 0x1a0]
    rbx = v15542;

    // 0x141d4fc17: mov rsi, qword ptr [rbp - 0x128]
    rsi = v14265;

    // 0x141d4fc1e: mov r8, qword ptr [rbp - 0x208]
    r8 = v14418;

    // 0x141d4fc3f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v14884;

    // 0x141d4fca5: mov r8, qword ptr [rbp - 0x38]
    r8 = v16853;

    // 0x141d4fd05: mov r15, qword ptr [rbp - 0x40]
    r15 = v16885;

    // 0x141d4fd12: mov rax, qword ptr [rbp - 0x1a0]
    rax = v15542;

    // 0x141d4fd6d: mov r12, qword ptr [rbp - 0x60]
    r12 = v16917;

    // 0x141d4fd7a: mov r10, qword ptr [rbp - 0x50]
    r10 = v17053;

    // 0x141d4fd93: mov rax, r15
    rax = v17443;

    // 0x141d4fde0: mov rdi, qword ptr [rbp - 0x78]
    rdi = v17157;

    // 0x141d4fe28: mov r12, qword ptr [rbp - 0x210]
    r12 = v14575;

    // 0x141d4feaf: mov rax, qword ptr [rbp - 0x28]
    rax = v16961;

    // 0x141d4fee8: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v16683;

    // 0x141d4fefe: mov r9, rdi
    r9 = v18292;

    // 0x141d4ff1c: mov r8, qword ptr [rbp - 0x238]
    r8 = v13995;

    // 0x141d4ff43: mov rdx, qword ptr [rbp - 0x200]
    rdx = v16296;

    // 0x141d50089: mov r9, qword ptr [rbp - 0x240]
    r9 = v14692;

    // 0x141d50090: mov r11, qword ptr [rbp - 0x220]
    r11 = v14953;

    // 0x141d50111: mov r12, qword ptr [rbp - 0x258]
    r12 = v14436;

    // 0x141d50123: mov rsi, qword ptr [rbp - 0x230]
    rsi = v15121;

    // 0x141d5012a: mov r8, qword ptr [rbp - 0x218]
    r8 = v15221;

    // 0x141d50223: mov rbx, qword ptr [rbp - 0x250]
    rbx = v14973;

    // 0x141d50252: mov rdx, qword ptr [rbp - 0x248]
    rdx = v15341;

    // 0x141d50259: mov edi, dword ptr [rbp - 0x178]
    rdi = t259;

    // 0x141d5029d: mov r9, rax
    r9 = v19678;

    // 0x141d502a0: mov rcx, qword ptr [rbp - 0x228]
    rcx = v15829;

    // 0x141d502a7: mov rsi, qword ptr [rbp - 0x68]
    rsi = v16765;

    // 0x141d502b9: mov r11, qword ptr [rbp - 0x1b0]
    r11 = v11518;

    // 0x141d502c0: mov r8, r11
    r8 = v19705;

    // 0x141d502ca: mov rdi, r8
    rdi = v19716;

    // 0x141d502d1: mov rax, r8
    rax = v19716;

    // 0x141d502ed: xor rax, r8
    rax = v19716;

    // 0x141d502fb: mov r8, rax
    r8 = v19785;

    // 0x141d5030c: mov rcx, qword ptr [rbp - 0x2a0]
    rcx = v11846;

    // 0x141d50313: xor rcx, rsi
    rcx = t263;

    // 0x141d50316: imul rcx, rsi
    rcx = t264;

    // 0x141d5031a: mov rdx, rcx
    rdx = v19816;

    // 0x141d5031d: shr rdx, 0x3c
    rdx = t265;

    // 0x141d50321: mov rax, rcx
    rax = v19816;

    // 0x141d50324: mov rdi, rcx
    rdi = v19816;

    // 0x141d50327: mov cl, byte ptr [rbp - 0xa]
    rcx = t266;

    // 0x141d5032a: shr rax, cl
    rax = t267;

    // 0x141d5032d: mov ecx, edx
    rcx = t268;

    // 0x141d5032f: shr rax, cl
    rax = t269;

    // 0x141d50332: xor rax, rdi
    rax = t270;

    // 0x141d50335: imul rax, rsi
    rax = t271;

    // 0x141d50339: xor rax, qword ptr [rbp - 0x298]
    rax = t272;

    // 0x141d50359: mov rbx, qword ptr [rbp - 0x70]
    rbx = v11461;

    // 0x141d50373: sub rdx, rcx
    rdx = v19917;

    // 0x141d50376: imul rdx, rsi
    rdx = v19919;

    // 0x141d5037a: add rdx, rcx
    rdx = v19927;

    // 0x141d5037d: mov rcx, rax
    rcx = v19863;

    // 0x141d50380: sub rcx, rdx
    rcx = t273;

    // 0x141d5038d: add r9, rcx
    r9 = t274;

    // 0x141d50390: imul r9, qword ptr [rbp - 0xa8]
    r9 = t275;

    // 0x141d50398: add r9, rdx
    r9 = t276;

    // 0x141d503a5: sub rsi, r9
    rsi = t277;

    // 0x141d503b4: lea r8, [r9 + rsi]
    r8 = v19963;

    // 0x141d503c2: sub rdi, r8
    rdi = t278;

    // 0x141d503c5: mov r13, qword ptr [rbp - 0x130]
    r13 = v12781;

    // 0x141d503d0: add r8, rdi
    r8 = v19998;

    // 0x141d503dd: mov rcx, r11
    rcx = v19705;

    // 0x141d503e7: mov rax, rcx
    rax = v20035;

    // 0x141d503ee: mov rdx, rcx
    rdx = v20035;

    // 0x141d503f1: mov r11, rcx
    r11 = v20035;

    // 0x141d503f4: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v12683;

    // 0x141d5040d: sub rcx, r8
    rcx = t279;

    // 0x141d50425: mov r10, qword ptr [rbp - 0x138]
    r10 = v13067;

    // 0x141d50430: sub rdx, r9
    rdx = t280;

    // 0x141d50433: sub rdx, rsi
    rdx = v20115;

    // 0x141d50436: sub rdx, rdi
    rdx = v20123;

    // 0x141d50439: sub rdx, rcx
    rdx = v20131;

    // 0x141d50446: add r8, rdx
    r8 = t281;

    // 0x141d50449: add r9, qword ptr [rbp - 0x1c8]
    r9 = t282;

    // 0x141d50450: add r9, rsi
    r9 = v20157;

    // 0x141d50453: add r9, rdi
    r9 = v20165;

    // 0x141d50456: add r9, rcx
    r9 = v20173;

    // 0x141d50463: add rcx, r9
    rcx = t283;

    // 0x141d50466: mov r9, qword ptr [rbp - 0x140]
    r9 = v13025;

    // 0x141d50471: add rcx, r8
    rcx = v20191;

    // 0x141d50478: mov rdx, qword ptr [rbp - 0x260]
    rdx = v15256;

    // 0x141d5047f: or rdx, qword ptr [rbp - 0x288]
    rdx = v20224;

    // 0x141d50492: mov rax, qword ptr [rbp - 0x1d0]
    rax = v12605;

    // 0x141d504b1: mov r8, qword ptr [rbp - 0x278]
    r8 = v13310;

    // 0x141d504b8: mov rax, r8
    rax = v20280;

    // 0x141d504bb: sub rax, rcx
    rax = t284;

    // 0x141d504c8: add rax, rsi
    rax = t285;

    // 0x141d504cb: or rdx, r13
    rdx = v20226;

    // 0x141d504ce: imul rdx, rax
    rdx = v20294;

    // 0x141d504dd: mov r11, rsi
    r11 = v20315;

    // 0x141d50536: and rdi, r8
    rdi = t286;

    // 0x141d50546: or rsi, rdi
    rsi = t287;

    // 0x141d50553: imul rdi, rsi
    rdi = t288;

    // 0x141d50557: add rcx, rdx
    rcx = t289;

    // 0x141d5055a: sub rdi, rcx
    rdi = t290;

    // 0x141d50567: add rdi, rsi
    rdi = t291;

    // 0x141d5056a: sub rax, rdx
    rax = t292;

    // 0x141d50571: sub rax, rdi
    rax = v20526;

    // 0x141d50574: add rdi, rcx
    rdi = v20500;

    // 0x141d50581: add rcx, rdi
    rcx = t293;

    // 0x141d50584: mov r15, r9
    r15 = v20199;

    // 0x141d5058b: add rcx, rax
    rcx = v20556;

    // 0x141d50592: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v13323;

    // 0x141d50599: mov rax, rdx
    rax = v20589;

    // 0x141d5059c: and rax, 0xffffffffffffff00
    rax = t294;

    // 0x141d505a2: mov rcx, qword ptr [rbp - 0x268]
    rcx = v15435;

    // 0x141d505a9: or rcx, rax
    rcx = t295;

    // 0x141d505b6: imul rax, rcx
    rax = t296;

    // 0x141d505ba: sub rax, rdx
    rax = t297;

    // 0x141d505bd: imul rax, qword ptr [rbp - 0x68]
    rax = v20615;

    // 0x141d505cc: imul r9, rdx
    r9 = t298;

    // 0x141d505d0: sub r9, rax
    r9 = t299;

    // 0x141d505d3: imul r9, qword ptr [rbp - 0xa8]
    r9 = t300;

    // 0x141d505db: lea rcx, [rax + rdx]
    rcx = t301;

    // 0x141d505df: mov rsi, rdx
    rsi = v20589;

    // 0x141d505e2: add rax, r9
    rax = t302;

    // 0x141d505e5: neg rax
    rax = t303;

    // 0x141d505e8: mov rdx, rax
    rdx = v20657;

    // 0x141d505eb: sub rdx, rsi
    rdx = t304;

    // 0x141d505ee: mov rdi, qword ptr [rbp - 0x290]
    rdi = v13388;

    // 0x141d505f5: sub rsi, rdi
    rsi = t305;

    // 0x141d505f8: imul rsi, r14
    rsi = v20677;

    // 0x141d505fc: add rsi, rdi
    rsi = t306;

    // 0x141d50609: imul rdi, rsi
    rdi = t307;

    // 0x141d5060d: add rdi, rdx
    rdi = t308;

    // 0x141d50615: sub rax, rdi
    rax = v20657;

    // 0x141d50618: mov rsi, rax
    rsi = v20715;

    // 0x141d5061f: sub rdx, rdi
    rdx = v20667;

    // 0x141d50622: sub rdx, rsi
    rdx = v20729;

    // 0x141d5062f: add r8, rdx
    r8 = t309;

    // 0x141d50632: add r9, rcx
    r9 = t310;

    // 0x141d50635: add r9, rdi
    r9 = v20755;

    // 0x141d50638: sub rax, rsi
    rax = v20715;

    // 0x141d5063b: add r9, rsi
    r9 = v20763;

    // 0x141d50642: sub rax, r8
    rax = v20771;

    // 0x141d50645: add r9, r8
    r9 = v20779;

    // 0x141d5064c: add r9, rax
    r9 = v20799;

    // 0x141d5065d: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v13336;

    // 0x141d50668: mov rdx, qword ptr [rbp - 0x88]
    rdx = v13184;

    // 0x141d5066f: or rdx, r13
    rdx = v20829;

    // 0x141d50680: mov rsi, rdx
    rsi = v20838;

    // 0x141d50687: add rsi, rcx
    rsi = v20825;

    // 0x141d506a1: add rax, rdx
    rax = v20869;

    // 0x141d506a8: mov rdx, qword ptr [rbp - 0x80]
    rdx = v13840;

    // 0x141d506ba: mov rsi, qword ptr [rbp - 0x270]
    rsi = v14062;

    // 0x141d506ef: mov r15, rdx
    r15 = v20999;

    // 0x141d506f2: mov r12, qword ptr [rbp - 0x1a8]
    r12 = v13834;

    // 0x141d506fd: mov r11, qword ptr [rbp - 0xc0]
    r11 = v13846;

    // 0x141d50775: mov r15, qword ptr [rbp - 0xa0]
    r15 = v16782;

    // 0x141d50783: mov r11, qword ptr [rbp - 0x48]
    r11 = v19756;

    // 0x141d5079d: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v21019;

    // 0x141d507c7: mov r11, qword ptr [rbp - 0x148]
    r11 = v10129;

    // 0x141d507ce: mov rcx, qword ptr [rbp - 8]
    rcx = v20205;

    // 0x141d507d5: mov rcx, qword ptr [rbp - 0x40]
    rcx = v20570;

    // 0x141d507e4: mov rcx, qword ptr [rbp - 0x2b8]
    rcx = v13242;

    // 0x141d507f2: mov rcx, qword ptr [rbp - 0x2b0]
    rcx = v13257;

    // 0x141d5081a: or r10, rax
    r10 = v21436;

    // 0x141d5082b: add rax, qword ptr [rbp - 0x18]
    rax = v21461;

    // 0x141d5082f: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v13336;

    // 0x141d50844: add rcx, qword ptr [rbp - 0x88]
    rcx = v20869;

    // 0x141d50853: mov rdx, qword ptr [rbp - 0x38]
    rdx = v20850;

    // 0x141d50857: add rdx, rax
    rdx = v21489;

    // 0x141d5085a: sub rcx, rax
    rcx = v21481;

    // 0x141d5085d: mov r8, qword ptr [rbp - 0x140]
    r8 = v13025;

    // 0x141d50868: add rcx, rdx
    rcx = v21495;

    // 0x141d50872: mov rdx, qword ptr [rbp - 0x2c0]
    rdx = v13362;

    // 0x141d5088a: mov r9, qword ptr [rbp - 0x2c8]
    r9 = v13349;

    // 0x141d508a4: mov esi, dword ptr [rbp - 0x188]
    rsi = t311;

    // 0x141d508aa: and sil, byte ptr [rbp - 0xb]
    rsi = t312;

    // 0x141d508ae: mov r10, qword ptr [rbp - 0x70]
    r10 = v11461;

    // 0x141d508b8: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v11208;

    // 0x141d508bf: and sil, dl
    rsi = t313;

    // 0x141d508c2: mov edi, esi
    rdi = t314;

    // 0x141d508cb: mov rdx, r10
    rdx = v21586;

    // 0x141d508ee: movzx eax, dil
    rax = t315;

    // 0x141d508f2: mov edx, dword ptr [rbp - 0x18c]
    rdx = t316;

    // 0x141d508f8: and edx, eax
    rdx = t317;

    // 0x141d508fa: mov rax, qword ptr [rbp - 0x1d0]
    rax = v12605;

    // 0x141d50909: or eax, edx
    rax = t317;

    // 0x141d5090e: or eax, esi
    rax = t318;

    // 0x141d50910: mov rsi, rax
    rsi = v21721;

    // 0x141d50913: mul rcx
    rax = t319;
    rdx = t320;

    // 0x141d5091a: add rdx, r9
    rdx = v21731;

    // 0x141d5091d: add rax, qword ptr [rbp - 0x1e8]
    rax = t321;

    // 0x141d50924: adc rdx, qword ptr [rbp - 0x1e0]
    rdx = t322;

    // 0x141d50939: mov rax, qword ptr [rbp - 0xc8]
    rax = v13375;

    // 0x141d50940: mov rdi, rax
    rdi = v21785;

    // 0x141d50943: mov r10, rax
    r10 = v21785;

    // 0x141d50946: mov r8, qword ptr [rbp - 0x2d0]
    r8 = v12253;

    // 0x141d5094d: sub rdi, r8
    rdi = t323;

    // 0x141d50950: imul rdi, qword ptr [rbp - 0x60]
    rdi = v21793;

    // 0x141d5095f: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v13297;

    // 0x141d5096d: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v11975;

    // 0x141d50982: sub rax, rcx
    rax = v21831;

    // 0x141d50985: mov rsi, qword ptr [rbp - 0x68]
    rsi = v19899;

    // 0x141d50989: imul rax, rsi
    rax = v21833;

    // 0x141d5098d: add rax, rcx
    rax = v21843;

    // 0x141d5099a: add rcx, qword ptr [rbp - 0x20]
    rcx = t324;

    // 0x141d5099e: mov r11, rcx
    r11 = v21857;

    // 0x141d509bc: mov rcx, rsi
    rcx = v21841;

    // 0x141d509bf: imul rdx, rsi
    rdx = v21875;

    // 0x141d509c3: mov r15, rdx
    r15 = v21885;

    // 0x141d509d7: add rsi, r14
    rsi = v21902;

    // 0x141d509da: imul rsi, rcx
    rsi = v21904;

    // 0x141d509eb: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v12568;

    // 0x141d509f2: imul rdx, rcx
    rdx = t325;

    // 0x141d50a03: imul rbx, rcx
    rbx = t326;

    // 0x141d50a11: imul r15, rcx
    r15 = t327;

    // 0x141d50a23: imul r15, rcx
    r15 = t328;

    // 0x141d50a2e: imul r11, rcx
    r11 = t329;

    // 0x141d50a42: imul r15, rcx
    r15 = t330;

    // 0x141d50a4a: imul rcx, r10
    rcx = t331;

    // 0x141d50a58: imul r15, rcx
    r15 = t332;

    // 0x141d50a66: imul r12, rcx
    r12 = t333;

    // 0x141d50a6a: add rdi, r8
    rdi = t334;

    // 0x141d50a77: imul rcx, rdi
    rcx = t335;

    // 0x141d50a85: sub rdi, r11
    rdi = t336;

    // 0x141d50a8f: mov rdi, r9
    rdi = v21807;

    // 0x141d50a92: add r11, r9
    r11 = t337;

    // 0x141d50a9f: sub rdi, rdx
    rdi = t338;

    // 0x141d50aac: add r8, rdi
    r8 = t339;

    // 0x141d50aaf: mov r11, qword ptr [rbp - 0x28]
    r11 = v19981;

    // 0x141d50ab7: mov r9, rdi
    r9 = v22097;

    // 0x141d50aba: sub r9, r8
    r9 = v22121;

    // 0x141d50ac7: add r10, r9
    r10 = t340;

    // 0x141d50aca: add rdx, rax
    rdx = t341;

    // 0x141d50acd: add rdi, qword ptr [rbp - 0xb8]
    rdi = t342;

    // 0x141d50ad4: add rdx, r8
    rdx = v22141;

    // 0x141d50ad7: sub rdi, r8
    rdi = v22149;

    // 0x141d50ada: mov r13, qword ptr [rbp - 0x130]
    r13 = v12781;

    // 0x141d50ae5: add rdx, r10
    rdx = v22157;

    // 0x141d50ae8: sub rdi, r10
    rdi = v22165;

    // 0x141d50af5: sub rax, rdx
    rax = t343;

    // 0x141d50af8: mov r10, qword ptr [rbp - 0x138]
    r10 = v13067;

    // 0x141d50b03: sub rdi, rax
    rdi = v22187;

    // 0x141d50b10: add r8, rdi
    r8 = t344;

    // 0x141d50b13: sub rcx, qword ptr [rbp - 0xc8]
    rcx = t345;

    // 0x141d50b1a: add rcx, r12
    rcx = t346;

    // 0x141d50b1d: mov rdi, r11
    rdi = v22115;

    // 0x141d50b24: sub r14, qword ptr [rbp - 0x30]
    r14 = t347;

    // 0x141d50b32: add r11, r14
    r11 = t348;

    // 0x141d50b39: sub r14, r11
    r14 = v22251;

    // 0x141d50b46: add r9, r14
    r9 = t349;

    // 0x141d50b4d: sub r14, r9
    r14 = v22273;

    // 0x141d50b5a: add rdi, r14
    rdi = t350;

    // 0x141d50b61: mov r13, r10
    r13 = v22205;

    // 0x141d50b64: sub r14, rdi
    r14 = v22295;

    // 0x141d50b71: add r10, r14
    r10 = t351;

    // 0x141d50b74: mov r14, qword ptr [rbp - 0x140]
    r14 = v13025;

    // 0x141d50b83: or r14, r13
    r14 = v22317;

    // 0x141d50b86: or r14, qword ptr [rbp - 0x130]
    r14 = v12781;

    // 0x141d50b8d: sub r12, rcx
    r12 = v22029;

    // 0x141d50b94: add r15, qword ptr [rbp - 0xc8]
    r15 = t352;

    // 0x141d50b9b: add r15, rcx
    r15 = v22373;

    // 0x141d50b9e: add r15, r12
    r15 = v22381;

    // 0x141d50ba1: mov r12, qword ptr [rbp - 0x148]
    r12 = v10129;

    // 0x141d50bb0: add rax, rdx
    rax = v22179;

    // 0x141d50bbd: add rcx, rax
    rcx = t353;

    // 0x141d50bc0: add rcx, r8
    rcx = v22420;

    // 0x141d50bcb: add rbx, qword ptr [rbp - 0xd0]
    rbx = t354;

    // 0x141d50bdc: sub rax, rbx
    rax = t355;

    // 0x141d50be9: add rcx, rbx
    rcx = t356;

    // 0x141d50bf0: add rcx, rax
    rcx = v22467;

    // 0x141d50c05: add rax, qword ptr [rbp - 0xd8]
    rax = t357;

    // 0x141d50c16: add rcx, qword ptr [rbp - 0x70]
    rcx = t358;

    // 0x141d50c1e: add rcx, rax
    rcx = v22510;

    // 0x141d50c29: mov rcx, qword ptr [rbp - 0x88]
    rcx = v22049;

    // 0x141d50c3e: add rax, qword ptr [rbp - 0xa8]
    rax = t359;

    // 0x141d50c45: add rax, rcx
    rax = v22549;

    // 0x141d50c57: add rsi, qword ptr [rbp - 0x30]
    rsi = t360;

    // 0x141d50c5b: add rsi, r11
    rsi = v22584;

    // 0x141d50c5e: add rsi, r9
    rsi = v22592;

    // 0x141d50c61: add rsi, rdi
    rsi = v22600;

    // 0x141d50c64: add rsi, r10
    rsi = v22608;

    // 0x141d50c71: add rax, rsi
    rax = t361;

    // 0x141d50c74: add rax, qword ptr [rbp - 8]
    rax = t362;

    // 0x141d50c7f: pop rbp
    rbp = v11139;

    // 0x141783513: mov rbp, rsp
    rbp = v22655;

    // 0x141783516: sub rsp, 0x1b0
    rsp = 0x7fff001fec80;

    // 0x14178351d: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x14178352c: mov rcx, qword ptr [r12 + 0x198]
    rcx = v22428;

    // 0x14178353b: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v22479;

    // 0x14178355b: xor rax, r15
    rax = t363;

    // 0x14178355e: add rax, r9
    rax = t364;

    // 0x14178356b: add r9, rax
    r9 = t365;

    // 0x14178356e: movzx eax, cl
    rax = t366;

    // 0x14178357b: mov r8, rax
    r8 = v22755;

    // 0x14178357e: xor r8, rsi
    r8 = t367;

    // 0x141783581: imul r8, rsi
    r8 = t368;

    // 0x141783585: mov rdx, r8
    rdx = v22768;

    // 0x141783588: shr rdx, 0x3c
    rdx = t369;

    // 0x14178358c: mov ebx, r15d
    rbx = t370;

    // 0x14178358f: xor bl, 0x18
    rbx = t371;

    // 0x141783592: add bl, 0x8d
    rbx = t372;

    // 0x141783595: mov r10, r8
    r10 = v22768;

    // 0x141783598: mov ecx, ebx
    rcx = t373;

    // 0x14178359a: shr r10, cl
    r10 = t374;

    // 0x14178359d: mov ecx, edx
    rcx = t375;

    // 0x14178359f: shr r10, cl
    r10 = t376;

    // 0x1417835a2: xor r10, r8
    r10 = t377;

    // 0x1417835af: mov rdi, rax
    rdi = v22755;

    // 0x1417835b2: mov r14, rax
    r14 = v22755;

    // 0x1417835b5: xor r14, r11
    r14 = t378;

    // 0x1417835b8: imul r14, r11
    r14 = t379;

    // 0x1417835bc: mov rdx, r14
    rdx = v22841;

    // 0x1417835bf: shr rdx, 0x3c
    rdx = t380;

    // 0x1417835c3: mov rax, r14
    rax = v22841;

    // 0x1417835c6: mov ecx, ebx
    rcx = t381;

    // 0x1417835c8: shr rax, cl
    rax = t382;

    // 0x1417835cb: mov ecx, edx
    rcx = t383;

    // 0x1417835cd: shr rax, cl
    rax = t384;

    // 0x1417835d0: imul r10, rsi
    r10 = t385;

    // 0x1417835d4: xor rax, r14
    rax = t386;

    // 0x1417835d7: imul rax, r11
    rax = t387;

    // 0x1417835db: xor r10, rax
    r10 = t388;

    // 0x1417835de: mov r8, rax
    r8 = v22887;

    // 0x1417835ed: xor r11, r10
    r11 = t389;

    // 0x1417835f0: setne al
    rax = t390;

    // 0x141783604: mov r10, rdi
    r10 = v22830;

    // 0x14178360b: xor r10, rsi
    r10 = t391;

    // 0x14178360e: imul r10, rsi
    r10 = t392;

    // 0x141783612: mov rdx, r10
    rdx = v22951;

    // 0x141783615: shr rdx, 0x3c
    rdx = t393;

    // 0x141783619: mov r14, r10
    r14 = v22951;

    // 0x14178361c: mov ecx, ebx
    rcx = t394;

    // 0x141783624: shr r14, cl
    r14 = t395;

    // 0x141783627: mov ecx, edx
    rcx = t396;

    // 0x141783629: shr r14, cl
    r14 = t397;

    // 0x14178362c: xor r14, r10
    r14 = t398;

    // 0x14178362f: imul r14, rsi
    r14 = t399;

    // 0x141783637: xor r14, r8
    r14 = t400;

    // 0x141783646: xor rcx, r14
    rcx = t401;

    // 0x141783649: setne al
    rax = t402;

    // 0x141783655: or rcx, r11
    rcx = t403;

    // 0x141783658: sete sil
    rsi = t404;

    // 0x141783666: mov r11, rdi
    r11 = v22830;

    // 0x141783669: xor r11, r10
    r11 = t405;

    // 0x14178366c: imul r11, r10
    r11 = t406;

    // 0x141783670: mov rdx, r11
    rdx = v23075;

    // 0x141783673: shr rdx, 0x3c
    rdx = t407;

    // 0x141783677: mov r14, r11
    r14 = v23075;

    // 0x14178367a: mov ecx, ebx
    rcx = t408;

    // 0x14178367c: shr r14, cl
    r14 = t409;

    // 0x14178367f: mov ecx, edx
    rcx = t410;

    // 0x141783681: shr r14, cl
    r14 = t411;

    // 0x141783684: xor r14, r11
    r14 = t412;

    // 0x141783687: imul r14, r10
    r14 = t413;

    // 0x14178368b: xor r14, r8
    r14 = t414;

    // 0x14178369d: setne al
    rax = t415;

    // 0x1417836ac: sete al
    rax = t416;

    // 0x1417836af: and eax, esi
    rax = t417;

    // 0x1417836b5: imul r9, rax
    r9 = t418;

    // 0x1417836cc: seta dil
    rdi = t419;

    // 0x1417836e3: seta al
    rax = t420;

    // 0x1417836fd: setb al
    rax = t421;

    // 0x141783707: mov r8, qword ptr [r12 + 0xf0]
    r8 = v20811;

    // 0x141783719: imul rcx, r8
    rcx = t422;

    // 0x14178372e: mov r10, rcx
    r10 = v23301;

    // 0x141783731: mov r13, rcx
    r13 = v23301;

    // 0x141783734: xor r10, r14
    r10 = t423;

    // 0x141783737: imul r10, r14
    r10 = t424;

    // 0x14178373b: mov rsi, r10
    rsi = v23329;

    // 0x14178373e: shr rsi, 0x3c
    rsi = t425;

    // 0x141783742: mov edx, r15d
    rdx = t426;

    // 0x141783745: xor dl, 0x8f
    rdx = t427;

    // 0x141783748: add dl, 0xc6
    rdx = t428;

    // 0x14178374b: mov r11, r10
    r11 = v23329;

    // 0x14178374e: mov ecx, edx
    rcx = t429;

    // 0x141783750: shr r11, cl
    r11 = t430;

    // 0x141783753: mov ecx, esi
    rcx = t431;

    // 0x141783755: shr r11, cl
    r11 = t432;

    // 0x141783758: xor r11, r10
    r11 = t433;

    // 0x141783765: mov rbx, r12
    rbx = v22397;

    // 0x14178376c: mov r12, r13
    r12 = v23320;

    // 0x14178376f: xor r12, r15
    r12 = t434;

    // 0x141783772: imul r12, r15
    r12 = t435;

    // 0x141783776: mov rsi, r12
    rsi = v23413;

    // 0x141783779: shr rsi, 0x3c
    rsi = t436;

    // 0x14178377d: mov r10, r12
    r10 = v23413;

    // 0x141783780: mov ecx, edx
    rcx = t437;

    // 0x141783782: shr r10, cl
    r10 = t438;

    // 0x141783785: mov ecx, esi
    rcx = t439;

    // 0x141783787: shr r10, cl
    r10 = t440;

    // 0x14178378a: imul r11, r14
    r11 = t441;

    // 0x14178378e: xor r10, r12
    r10 = t442;

    // 0x141783791: imul r10, r15
    r10 = t443;

    // 0x141783795: mov r14, rax
    r14 = v23284;

    // 0x141783798: or r14, rdi
    r14 = t444;

    // 0x1417837a2: lea rdi, [rbp - 0x128]
    rdi = 0x7fff001fed08;

    // 0x1417837b3: mov rcx, rax
    rcx = v23476;

    // 0x1417837b6: sub rcx, r9
    rcx = t445;

    // 0x1417837b9: imul rcx, r14
    rcx = t446;

    // 0x1417837cb: imul r8, rax
    r8 = t447;

    // 0x1417837cf: mov rax, qword ptr [rbx + 0x100]
    rax = v9924;

    // 0x1417837d6: add rax, r8
    rax = t448;

    // 0x1417837e0: xor r10, r11
    r10 = t449;

    // 0x1417837ef: xor r12, r10
    r12 = t450;

    // 0x1417837f2: setne al
    rax = t451;

    // 0x141783806: mov rbx, r13
    rbx = v23320;

    // 0x141783809: mov r15, r13
    r15 = v23320;

    // 0x14178380c: xor r15, r10
    r15 = t452;

    // 0x14178380f: imul r15, r10
    r15 = t453;

    // 0x141783813: mov rsi, r15
    rsi = v23596;

    // 0x141783816: shr rsi, 0x3c
    rsi = t454;

    // 0x14178381a: mov r13, r15
    r13 = v23596;

    // 0x141783820: mov ecx, edx
    rcx = t455;

    // 0x141783822: shr r13, cl
    r13 = t456;

    // 0x141783825: mov ecx, esi
    rcx = t457;

    // 0x141783827: shr r13, cl
    r13 = t458;

    // 0x14178382a: xor r13, r15
    r13 = t459;

    // 0x14178382d: imul r13, r10
    r13 = t460;

    // 0x141783831: xor r13, r11
    r13 = t461;

    // 0x141783840: xor rcx, r13
    rcx = t462;

    // 0x141783843: setne sil
    rsi = t463;

    // 0x141783851: or rcx, r12
    rcx = t464;

    // 0x141783854: sete r15b
    r15 = t465;

    // 0x141783858: movabs r10, 0xeed2e764c8b2b299
    r10 = 0xeed2e764c8b2b299;

    // 0x141783862: mov r12, rbx
    r12 = v23585;

    // 0x141783865: xor r12, r10
    r12 = t466;

    // 0x141783868: imul r12, r10
    r12 = t467;

    // 0x14178386c: mov rsi, r12
    rsi = v23709;

    // 0x14178386f: shr rsi, 0x3c
    rsi = t468;

    // 0x141783873: mov r13, r12
    r13 = v23709;

    // 0x141783876: mov ecx, edx
    rcx = t469;

    // 0x141783878: shr r13, cl
    r13 = t470;

    // 0x14178387b: mov ecx, esi
    rcx = t471;

    // 0x14178387d: shr r13, cl
    r13 = t472;

    // 0x14043bc84: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xbc;
    *(uint64_t*)0x7fff001fee38 = 0x14043bc89;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t473;
    *(uint8_t*)0x7fff001fee4e = t474;
    *(uint8_t*)0x7fff001fee4d = t475;
    *(uint8_t*)0x7fff001fee4c = t476;
    *(uint8_t*)0x7fff001fee4b = t477;
    *(uint8_t*)0x7fff001fee4a = t478;
    *(uint8_t*)0x7fff001fee49 = t479;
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
    *(uint8_t*)0x7fff001fee77 = t480;
    *(uint8_t*)0x7fff001fee76 = t481;
    *(uint8_t*)0x7fff001fee75 = t482;
    *(uint8_t*)0x7fff001fee74 = t483;
    *(uint8_t*)0x7fff001fee73 = t484;
    *(uint8_t*)0x7fff001fee72 = t485;
    *(uint8_t*)0x7fff001fee71 = t486;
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
    *(uint8_t*)0x7fff001fee97 = t487;
    *(uint8_t*)0x7fff001fee96 = t488;
    *(uint8_t*)0x7fff001fee95 = t489;
    *(uint8_t*)0x7fff001fee94 = t490;
    *(uint8_t*)0x7fff001fee93 = t491;
    *(uint8_t*)0x7fff001fee92 = t492;
    *(uint8_t*)0x7fff001fee91 = t493;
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
    *(uint8_t*)0x7fff001feecf = t494;
    *(uint8_t*)0x7fff001feece = t495;
    *(uint8_t*)0x7fff001feecd = t496;
    *(uint8_t*)0x7fff001feecc = t497;
    *(uint8_t*)0x7fff001feecb = t498;
    *(uint8_t*)0x7fff001feeca = t499;
    *(uint8_t*)0x7fff001feec9 = t500;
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
    *(uint8_t*)0x7fff001fee27 = t501;
    *(uint8_t*)0x7fff001fee26 = t502;
    *(uint8_t*)0x7fff001fee25 = t503;
    *(uint8_t*)0x7fff001fee24 = t504;
    *(uint8_t*)0x7fff001fee23 = t505;
    *(uint8_t*)0x7fff001fee22 = t506;
    *(uint8_t*)0x7fff001fee21 = t507;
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
    *(uint8_t*)0x7fff001fef2f = t508;
    *(uint8_t*)0x7fff001fef2e = t509;
    *(uint8_t*)0x7fff001fef2d = t510;
    *(uint8_t*)0x7fff001fef2c = t511;
    *(uint8_t*)0x7fff001fef2b = t512;
    *(uint8_t*)0x7fff001fef2a = t513;
    *(uint8_t*)0x7fff001fef29 = t514;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t515;
    *(uint8_t*)0x7fff001fef3e = t516;
    *(uint8_t*)0x7fff001fef3d = t517;
    *(uint8_t*)0x7fff001fef3c = t518;
    *(uint8_t*)0x7fff001fef3b = t519;
    *(uint8_t*)0x7fff001fef3a = t520;
    *(uint8_t*)0x7fff001fef39 = t521;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t522;
    *(uint8_t*)0x7fff001fef46 = t523;
    *(uint8_t*)0x7fff001fef45 = t524;
    *(uint8_t*)0x7fff001fef44 = t525;
    *(uint8_t*)0x7fff001fef43 = t526;
    *(uint8_t*)0x7fff001fef42 = t527;
    *(uint8_t*)0x7fff001fef41 = t528;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t529;
    *(uint8_t*)0x7fff001fef66 = t530;
    *(uint8_t*)0x7fff001fef65 = t531;
    *(uint8_t*)0x7fff001fef64 = t532;
    *(uint8_t*)0x7fff001fef63 = t533;
    *(uint8_t*)0x7fff001fef62 = t534;
    *(uint8_t*)0x7fff001fef61 = t535;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t536;
    *(uint8_t*)0x7fff001fef96 = t537;
    *(uint8_t*)0x7fff001fef95 = t538;
    *(uint8_t*)0x7fff001fef94 = t539;
    *(uint8_t*)0x7fff001fef93 = t540;
    *(uint8_t*)0x7fff001fef92 = t541;
    *(uint8_t*)0x7fff001fef91 = t542;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t543;
    *(uint8_t*)0x7fff001fef9e = t544;
    *(uint8_t*)0x7fff001fef9d = t545;
    *(uint8_t*)0x7fff001fef9c = t546;
    *(uint8_t*)0x7fff001fef9b = t547;
    *(uint8_t*)0x7fff001fef9a = t548;
    *(uint8_t*)0x7fff001fef99 = t549;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t550;
    *(uint8_t*)0x7fff001fefb6 = t551;
    *(uint8_t*)0x7fff001fefb5 = t552;
    *(uint8_t*)0x7fff001fefb4 = t553;
    *(uint8_t*)0x7fff001fefb3 = t554;
    *(uint8_t*)0x7fff001fefb2 = t555;
    *(uint8_t*)0x7fff001fefb1 = t556;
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

    // 0x14043bc93: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140115f01: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140115f12: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140744ff0: push rbp
    *(uint8_t*)0x7fff001fee37 = t529;
    *(uint8_t*)0x7fff001fee36 = t530;
    *(uint8_t*)0x7fff001fee35 = t531;
    *(uint8_t*)0x7fff001fee34 = t532;
    *(uint8_t*)0x7fff001fee33 = t533;
    *(uint8_t*)0x7fff001fee32 = t534;
    *(uint8_t*)0x7fff001fee31 = t535;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14074500f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf491abb29179b91d;

    // 0x140745015: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v2811;

    // 0x140745028: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd3e0a3d509e8f2f0;

    // 0x14074502e: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2841;

    // 0x14074503e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf491abb29179b91e;

    // 0x140745044: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2871;

    // 0x140745052: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x750885d6847d7609;

    // 0x140745065: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd3e0a3d509e8f2ef;

    // 0x14074506e: mov qword ptr [rbp - 0x238], rcx
    *(uint64_t*)0x7fff001febf8 = v2915;

    // 0x140745081: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x750885d6847d760a;

    // 0x1407450a9: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v2964;

    // 0x1407450b0: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2951;

    // 0x1407450ca: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3014;

    // 0x1407450d1: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2949;

    // 0x1407450df: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3057;

    // 0x1407450f5: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3093;

    // 0x140745140: mov ecx, edx
    *(bytes<0>*)<sym> = t557;

    // 0x14074514c: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0xcd;

    // 0x14074517a: mov ecx, edx
    *(bytes<0>*)<sym> = t558;

    // 0x140745196: cmp rsi, rcx
    *(bytes<0>*)<sym> = t559;

    // 0x14074519d: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee2e = t560;
    *(uint8_t*)0x7fff001fee2e = t560;

    // 0x1407451ae: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t561;
    *(uint8_t*)0x7fff001fec96 = t562;
    *(uint8_t*)0x7fff001fec95 = t563;
    *(uint8_t*)0x7fff001fec94 = t564;
    *(uint8_t*)0x7fff001fec93 = t565;
    *(uint8_t*)0x7fff001fec92 = t566;
    *(uint8_t*)0x7fff001fec91 = t567;
    *(uint64_t*)0x7fff001fec90 = v3121;

    // 0x1407451d3: mov ecx, edx
    *(bytes<0>*)<sym> = t568;

    // 0x1407451e5: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t569;
    *(uint8_t*)0x7fff001fed7e = t570;
    *(uint8_t*)0x7fff001fed7d = t571;
    *(uint8_t*)0x7fff001fed7c = t572;
    *(uint8_t*)0x7fff001fed7b = t573;
    *(uint8_t*)0x7fff001fed7a = t574;
    *(uint8_t*)0x7fff001fed79 = t575;
    *(uint64_t*)0x7fff001fed78 = v3271;

    // 0x1407451f8: cmp r9, rcx
    *(bytes<0>*)<sym> = t576;

    // 0x140745201: mov qword ptr [rbp - 0x230], rdx
    *(uint64_t*)0x7fff001fec00 = v3397;

    // 0x14074522c: mov ecx, edx
    *(bytes<0>*)<sym> = t577;

    // 0x140745238: mov ecx, r10d
    *(bytes<0>*)<sym> = t578;

    // 0x14074524e: cmp r9, rdx
    *(bytes<0>*)<sym> = t579;

    // 0x14074525f: mov dword ptr [rbp - 0xdc], r8d
    *(uint8_t*)0x7fff001fed54 = t580;
    *(uint32_t*)0x7fff001fed54 = t581;

    // 0x14074526f: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v3526;

    // 0x14074527c: mov qword ptr [rbp - 0x228], rcx
    *(uint64_t*)0x7fff001fec08 = v3546;

    // 0x1407452cc: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x140745359: mov qword ptr [rbp - 0x1e8], r15
    *(uint64_t*)0x7fff001fec48 = v3776;

    // 0x140745369: mov qword ptr [rbp - 0x220], r14
    *(uint8_t*)0x7fff001fec17 = t582;
    *(uint8_t*)0x7fff001fec16 = t583;
    *(uint8_t*)0x7fff001fec15 = t584;
    *(uint8_t*)0x7fff001fec14 = t585;
    *(uint8_t*)0x7fff001fec13 = t586;
    *(uint8_t*)0x7fff001fec12 = t587;
    *(uint8_t*)0x7fff001fec11 = t588;
    *(uint64_t*)0x7fff001fec10 = v3791;

    // 0x140745385: mov qword ptr [rbp - 0x1f8], rcx
    *(uint64_t*)0x7fff001fec38 = v3829;

    // 0x140745396: mov qword ptr [rbp - 0x1b0], rdi
    *(uint64_t*)0x7fff001fec80 = v3637;

    // 0x1407453c1: mov qword ptr [rbp - 0x1c0], r12
    *(uint64_t*)0x7fff001fec70 = v2673;

    // 0x1407453cc: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v3914;

    // 0x1407453d8: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t589;
    *(uint8_t*)0x7fff001fed66 = t590;
    *(uint8_t*)0x7fff001fed65 = t591;
    *(uint8_t*)0x7fff001fed64 = t592;
    *(uint8_t*)0x7fff001fed63 = t593;
    *(uint8_t*)0x7fff001fed62 = t594;
    *(uint8_t*)0x7fff001fed61 = t595;
    *(uint64_t*)0x7fff001fed60 = v3927;

    // 0x1407453e4: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t596;
    *(uint8_t*)0x7fff001fed86 = t597;
    *(uint8_t*)0x7fff001fed85 = t598;
    *(uint8_t*)0x7fff001fed84 = t599;
    *(uint8_t*)0x7fff001fed83 = t600;
    *(uint8_t*)0x7fff001fed82 = t601;
    *(uint8_t*)0x7fff001fed81 = t602;
    *(uint64_t*)0x7fff001fed80 = v3940;

    // 0x1407453f3: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v3953;

    // 0x140745402: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t603;
    *(uint8_t*)0x7fff001fed2e = t604;
    *(uint8_t*)0x7fff001fed2d = t605;
    *(uint8_t*)0x7fff001fed2c = t606;
    *(uint8_t*)0x7fff001fed2b = t607;
    *(uint8_t*)0x7fff001fed2a = t608;
    *(uint8_t*)0x7fff001fed29 = t609;
    *(uint64_t*)0x7fff001fed28 = v3966;

    // 0x140745411: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t610;
    *(uint8_t*)0x7fff001fec66 = t611;
    *(uint8_t*)0x7fff001fec65 = t612;
    *(uint8_t*)0x7fff001fec64 = t613;
    *(uint8_t*)0x7fff001fec63 = t614;
    *(uint8_t*)0x7fff001fec62 = t615;
    *(uint8_t*)0x7fff001fec61 = t616;
    *(uint64_t*)0x7fff001fec60 = v3979;

    // 0x140745420: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t617;
    *(uint8_t*)0x7fff001fed36 = t618;
    *(uint8_t*)0x7fff001fed35 = t619;
    *(uint8_t*)0x7fff001fed34 = t620;
    *(uint8_t*)0x7fff001fed33 = t621;
    *(uint8_t*)0x7fff001fed32 = t622;
    *(uint8_t*)0x7fff001fed31 = t623;
    *(uint64_t*)0x7fff001fed30 = v3992;

    // 0x14074542f: mov qword ptr [rbp - 0x1f0], rcx
    *(uint64_t*)0x7fff001fec40 = v4005;

    // 0x14074543e: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = t624;
    *(uint8_t*)0x7fff001fec36 = t625;
    *(uint8_t*)0x7fff001fec35 = t626;
    *(uint8_t*)0x7fff001fec34 = t627;
    *(uint8_t*)0x7fff001fec33 = t628;
    *(uint8_t*)0x7fff001fec32 = t629;
    *(uint8_t*)0x7fff001fec31 = t630;
    *(uint64_t*)0x7fff001fec30 = v4018;

    // 0x14074544d: mov qword ptr [rbp - 0x210], rcx
    *(uint64_t*)0x7fff001fec20 = v4031;

    // 0x14074545c: mov qword ptr [rbp - 0x208], rcx
    *(uint64_t*)0x7fff001fec28 = v4044;

    // 0x14074546b: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = t631;
    *(uint8_t*)0x7fff001fec1e = t632;
    *(uint8_t*)0x7fff001fec1d = t633;
    *(uint8_t*)0x7fff001fec1c = t634;
    *(uint8_t*)0x7fff001fec1b = t635;
    *(uint8_t*)0x7fff001fec1a = t636;
    *(uint8_t*)0x7fff001fec19 = t637;
    *(uint64_t*)0x7fff001fec18 = v4057;

    // 0x14074548d: mov qword ptr [rbp - 0x1b8], r13
    *(uint64_t*)0x7fff001fec78 = v3772;

    // 0x1407454a9: mov qword ptr [rbp - 0x1e0], rax
    *(uint64_t*)0x7fff001fec50 = v4128;

    // 0x1407454f4: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd15b79491a71971b;

    // 0x1407454fa: mov qword ptr [rbp - 0x1d8], rdx
    *(uint64_t*)0x7fff001fec58 = v4234;

    // 0x140745535: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v4300;

    // 0x1407455d4: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v4478;

    // 0x14074560f: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v4546;

    // 0x14074564d: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4616;

    // 0x1407456a9: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fed40 = v4669;

    // 0x1407456c6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4737;

    // 0x1407456de: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4590;

    // 0x1407456e5: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v4268;

    // 0x140745732: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v4423;

    // 0x14074573e: mov qword ptr [rbp - 0x1c8], r8
    *(uint64_t*)0x7fff001fec68 = v4879;

    // 0x14074575d: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v4956;

    // 0x14074576d: mov qword ptr [rbp - 0x1a8], r10
    *(uint64_t*)0x7fff001fec88 = v4888;

    // 0x1407457a6: cmp edx, eax
    *(bytes<0>*)<sym> = 0x19a;

    // 0x1407457ad: cmp edx, r8d
    *(bytes<0>*)<sym> = 0xcd;

    // 0x1407457ca: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v5131;

    // 0x1407457d3: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407457d8: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x5055;

    // 0x140745837: mov qword ptr [rbp - 0x198], rbx
    *(uint64_t*)0x7fff001fec98 = v5247;

    // 0x140745869: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v5328;

    // 0x1407458a2: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x102;

    // 0x1407458aa: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x10493;

    // 0x1407458c8: cmp edi, edx
    *(bytes<0>*)<sym> = 0xac;

    // 0x1407458d3: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xffff045e;

    // 0x140745927: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5600;

    // 0x14074594a: mov qword ptr [rbp - 0x188], rsi
    *(uint64_t*)0x7fff001feca8 = v5621;

    // 0x14074595f: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v5672;

    // 0x1407459a2: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x19a;

    // 0x1407459a9: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0xcd;

    // 0x1407459d6: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v5842;

    // 0x1407459df: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407459ee: cmp eax, esi
    *(bytes<0>*)<sym> = 0x2000;

    // 0x140745a13: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v5925;

    // 0x140745aac: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v6104;

    // 0x140745ac5: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v6148;

    // 0x140745ad9: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v5958;

    // 0x140745b05: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v6078;

    // 0x140745b1c: mov qword ptr [rbp - 0x190], rsi
    *(uint64_t*)0x7fff001feca0 = v6265;

    // 0x140745b6b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x91ecad3e4d9dc02f;

    // 0x140745b72: mov qword ptr [rbp - 0x180], rsi
    *(uint64_t*)0x7fff001fecb0 = v6373;

    // 0x140745c3a: cmp esi, r8d
    *(bytes<0>*)<sym> = 0xfffffff6;

    // 0x140745c43: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xc05;

    // 0x140745c77: sub esi, edx
    *(bytes<0>*)<sym> = t638;

    // 0x140745c7d: add ecx, 0x36300000
    *(bytes<0>*)<sym> = t639;

    // 0x140745c87: add ecx, edx
    *(bytes<0>*)<sym> = t640;

    // 0x140745c89: mov dword ptr [rax + r10], ecx
    *(uint8_t*)0x7fff001fed43 = t641;
    *(uint8_t*)0x7fff001fed42 = t642;
    *(uint8_t*)0x7fff001fed41 = t643;
    *(uint32_t*)0x7fff001fed40 = v6725;

    // 0x140745ce9: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t644;
    *(uint8_t*)0x7fff001fedc6 = t645;
    *(uint8_t*)0x7fff001fedc5 = t646;
    *(uint8_t*)0x7fff001fedc4 = t647;
    *(uint8_t*)0x7fff001fedc3 = t648;
    *(uint8_t*)0x7fff001fedc2 = t649;
    *(uint8_t*)0x7fff001fedc1 = t650;
    *(uint64_t*)0x7fff001fedc0 = v6817;

    // 0x140745cf1: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v6390;

    // 0x140745d06: mov qword ptr [rbp - 0x168], rbx
    *(uint64_t*)0x7fff001fecc8 = v6875;

    // 0x140745dcb: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v7082;

    // 0x140745df2: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t651;
    *(uint8_t*)0x7fff001fee26 = t652;
    *(uint8_t*)0x7fff001fee25 = t653;
    *(uint8_t*)0x7fff001fee24 = t654;
    *(uint8_t*)0x7fff001fee23 = t655;
    *(uint8_t*)0x7fff001fee22 = t656;
    *(uint8_t*)0x7fff001fee21 = t657;
    *(uint64_t*)0x7fff001fee20 = v7128;

    // 0x140745e00: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v7149;

    // 0x140745e12: mov qword ptr [rbp - 0x148], r9
    *(uint64_t*)0x7fff001fece8 = v7178;

    // 0x140745e1d: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v7193;

    // 0x140745e31: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v7210;

    // 0x140745e47: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7239;

    // 0x140745e4f: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7258;

    // 0x140745f47: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v7550;

    // 0x140745f9f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8d3fa6fd8c451721;

    // 0x140745faf: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v7670;

    // 0x140745fe5: mov ecx, esi
    *(bytes<0>*)<sym> = t658;

    // 0x140746015: mov ecx, esi
    *(bytes<0>*)<sym> = t659;

    // 0x140746031: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t660;
    *(uint8_t*)0x7fff001fecde = t661;
    *(uint8_t*)0x7fff001fecdd = t662;
    *(uint8_t*)0x7fff001fecdc = t663;
    *(uint8_t*)0x7fff001fecdb = t664;
    *(uint8_t*)0x7fff001fecda = t665;
    *(uint8_t*)0x7fff001fecd9 = t666;
    *(uint64_t*)0x7fff001fecd8 = v7815;

    // 0x14074605c: mov ecx, esi
    *(bytes<0>*)<sym> = t667;

    // 0x140746081: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v7916;

    // 0x1407460ac: mov ecx, esi
    *(bytes<0>*)<sym> = t668;

    // 0x1407460c8: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t669;
    *(uint8_t*)0x7fff001fece6 = t670;
    *(uint8_t*)0x7fff001fece5 = t671;
    *(uint8_t*)0x7fff001fece4 = t672;
    *(uint8_t*)0x7fff001fece3 = t673;
    *(uint8_t*)0x7fff001fece2 = t674;
    *(uint8_t*)0x7fff001fece1 = t675;
    *(uint64_t*)0x7fff001fece0 = v7994;

    // 0x1407460e5: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v8032;

    // 0x14074611d: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v8098;

    // 0x14074612c: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v8127;

    // 0x14074617f: mov ecx, ebx
    *(bytes<0>*)<sym> = t676;

    // 0x140746184: mov ecx, esi
    *(bytes<0>*)<sym> = t677;

    // 0x1407461ae: mov ecx, ebx
    *(bytes<0>*)<sym> = t676;

    // 0x1407461b3: mov ecx, esi
    *(bytes<0>*)<sym> = t678;

    // 0x1407461ed: mov ecx, ebx
    *(bytes<0>*)<sym> = t676;

    // 0x1407461f2: mov ecx, r14d
    *(bytes<0>*)<sym> = t679;

    // 0x140746233: mov ecx, ebx
    *(bytes<0>*)<sym> = t676;

    // 0x140746238: mov ecx, esi
    *(bytes<0>*)<sym> = t680;

    // 0x140746263: movzx eax, word ptr [rax + rcx]
    *(bytes<0>*)<sym> = t681;
    *(bytes<0>*)<sym> = t682;

    // 0x140746267: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t683;
    *(uint8_t*)0x7fff001fedc6 = t684;
    *(uint8_t*)0x7fff001fedc5 = t685;
    *(uint8_t*)0x7fff001fedc4 = t686;
    *(uint8_t*)0x7fff001fedc3 = t687;
    *(uint8_t*)0x7fff001fedc2 = t688;
    *(uint8_t*)0x7fff001fedc1 = t643;
    *(uint64_t*)0x7fff001fedc0 = v8493;

    // 0x14074627c: movzx eax, word ptr [rcx + rax]
    *(bytes<0>*)<sym> = t681;
    *(bytes<0>*)<sym> = t689;

    // 0x140746280: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t690;
    *(uint8_t*)0x7fff001fed86 = t691;
    *(uint8_t*)0x7fff001fed85 = t692;
    *(uint8_t*)0x7fff001fed84 = t693;
    *(uint8_t*)0x7fff001fed83 = t694;
    *(uint8_t*)0x7fff001fed82 = t695;
    *(uint8_t*)0x7fff001fed81 = t643;
    *(uint64_t*)0x7fff001fed80 = v8512;

    // 0x14074629c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8539;

    // 0x1407462c2: mov ecx, ebx
    *(bytes<0>*)<sym> = t676;

    // 0x1407462e1: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v8624;

    // 0x14074630c: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v8606;

    // 0x140746341: mov ecx, eax
    *(bytes<0>*)<sym> = t696;

    // 0x140746378: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v8812;

    // 0x1407463b7: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v8894;

    // 0x1407463fb: and esi, 0x1383d196
    *(bytes<0>*)<sym> = t697;

    // 0x140746404: cmp rax, rdx
    *(bytes<0>*)<sym> = t698;

    // 0x140746420: mov qword ptr [r10 + r14], rbx
    *(uint64_t*)0x7fff001fed40 = v9018;

    // 0x140746424: or r8d, esi
    *(bytes<0>*)<sym> = t699;

    // 0x140746427: cmp rdx, rdi
    *(bytes<0>*)<sym> = t700;

    // 0x140746437: adc ecx, 0
    *(bytes<0>*)<sym> = t701;

    // 0x140746445: movups xmmword ptr [rsi + rdx], xmm0
    *(uint128_t*)0x7fff001fed40 = 0x9a66307c8ce00f1a;

    // 0x140746449: sub ecx, r8d
    *(bytes<0>*)<sym> = t702;

    // 0x14074644c: add ecx, 0x9c1e8cb
    *(bytes<0>*)<sym> = t703;

    // 0x14074648a: and r10d, edx
    *(bytes<0>*)<sym> = t704;

    // 0x1407464a4: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t705;
    *(uint8_t*)0x7fff001fed76 = t706;
    *(uint8_t*)0x7fff001fed75 = t707;
    *(uint8_t*)0x7fff001fed74 = t708;
    *(uint8_t*)0x7fff001fed73 = t709;
    *(uint8_t*)0x7fff001fed72 = t710;
    *(uint8_t*)0x7fff001fed71 = t711;
    *(uint64_t*)0x7fff001fed70 = v9202;

    // 0x1407464b5: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t712;
    *(uint8_t*)0x7fff001fed66 = t713;
    *(uint8_t*)0x7fff001fed65 = t714;
    *(uint8_t*)0x7fff001fed64 = t715;
    *(uint8_t*)0x7fff001fed63 = t716;
    *(uint8_t*)0x7fff001fed62 = t717;
    *(uint8_t*)0x7fff001fed61 = t718;
    *(uint64_t*)0x7fff001fed60 = v9226;

    // 0x14074677b: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140746786: cmp r14, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14074678d: cmp r11, qword ptr [rbp - 0x128]
    *(bytes<0>*)<sym> = 0xcd;

    // 0x140746797: cmp r11, r12
    *(bytes<0>*)<sym> = v9323;

    // 0x1407467a5: mov qword ptr [r12], r8
    *(uint64_t*)0x7fff001fee40 = v10131;

    // 0x1407467b0: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t719;
    *(uint8_t*)0x7fff001fee4e = t720;
    *(uint8_t*)0x7fff001fee4d = t721;
    *(uint8_t*)0x7fff001fee4c = t722;
    *(uint8_t*)0x7fff001fee4b = t723;
    *(uint8_t*)0x7fff001fee4a = t724;
    *(uint8_t*)0x7fff001fee49 = t725;
    *(uint64_t*)0x7fff001fee48 = v10144;

    // 0x1407467b5: mov qword ptr [r12 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t726;
    *(uint8_t*)0x7fff001fef36 = t727;
    *(uint8_t*)0x7fff001fef35 = t728;
    *(uint8_t*)0x7fff001fef34 = t729;
    *(uint8_t*)0x7fff001fef33 = t730;
    *(uint8_t*)0x7fff001fef32 = t731;
    *(uint8_t*)0x7fff001fef31 = t732;
    *(uint64_t*)0x7fff001fef30 = v9697;

    // 0x1407467bd: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t733;
    *(uint8_t*)0x7fff001fef3e = t734;
    *(uint8_t*)0x7fff001fef3d = t735;
    *(uint8_t*)0x7fff001fef3c = t736;
    *(uint8_t*)0x7fff001fef3b = t737;
    *(uint8_t*)0x7fff001fef3a = t738;
    *(uint8_t*)0x7fff001fef39 = t739;
    *(uint64_t*)0x7fff001fef38 = v9760;

    // 0x1407467c5: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t740;
    *(uint8_t*)0x7fff001fef46 = t741;
    *(uint8_t*)0x7fff001fef45 = t742;
    *(uint8_t*)0x7fff001fef44 = t743;
    *(uint8_t*)0x7fff001fef43 = t744;
    *(uint8_t*)0x7fff001fef42 = t745;
    *(uint8_t*)0x7fff001fef41 = t746;
    *(uint64_t*)0x7fff001fef40 = v9924;

    // 0x1407467d4: mov qword ptr [r12 + 0x108], rdx
    *(uint64_t*)0x7fff001fef48 = v10190;

    // 0x1407467de: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t747;
    *(uint8_t*)0x7fff001fef66 = t748;
    *(uint8_t*)0x7fff001fef65 = t749;
    *(uint8_t*)0x7fff001fef64 = t750;
    *(uint8_t*)0x7fff001fef63 = t751;
    *(uint8_t*)0x7fff001fef62 = t752;
    *(uint8_t*)0x7fff001fef61 = t753;
    *(uint64_t*)0x7fff001fef60 = v9964;

    // 0x140746849: mov qword ptr [r12 + 0x128], rdx
    *(uint64_t*)0x7fff001fef68 = v10305;

    // 0x140746862: cmp rax, 8
    *(bytes<0>*)<sym> = t754;

    // 0x14074686d: cmp rax, rdx
    *(bytes<0>*)<sym> = t755;

    // 0x140746870: adc ecx, 0
    *(bytes<0>*)<sym> = t756;

    // 0x140746893: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t757;
    *(uint8_t*)0x7fff001fef96 = t758;
    *(uint8_t*)0x7fff001fef95 = t759;
    *(uint8_t*)0x7fff001fef94 = t760;
    *(uint8_t*)0x7fff001fef93 = t761;
    *(uint8_t*)0x7fff001fef92 = t762;
    *(uint8_t*)0x7fff001fef91 = t763;
    *(uint64_t*)0x7fff001fef90 = v10409;

    // 0x1407468d0: mov ecx, dword ptr [rbp - 0xdc]
    *(bytes<0>*)<sym> = t581;

    // 0x140746906: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t764;
    *(uint8_t*)0x7fff001fef9e = t765;
    *(uint8_t*)0x7fff001fef9d = t766;
    *(uint8_t*)0x7fff001fef9c = t767;
    *(uint8_t*)0x7fff001fef9b = t768;
    *(uint8_t*)0x7fff001fef9a = t769;
    *(uint8_t*)0x7fff001fef99 = t770;
    *(uint64_t*)0x7fff001fef98 = v10529;

    // 0x14074690e: mov qword ptr [r12 + 0x168], r8
    *(uint64_t*)0x7fff001fefa8 = v10521;

    // 0x140746916: mov qword ptr [r12 + 0x160], rdi
    *(uint64_t*)0x7fff001fefa0 = v10513;

    // 0x140746975: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t771;
    *(uint8_t*)0x7fff001fefb6 = t772;
    *(uint8_t*)0x7fff001fefb5 = t773;
    *(uint8_t*)0x7fff001fefb4 = t774;
    *(uint8_t*)0x7fff001fefb3 = t775;
    *(uint8_t*)0x7fff001fefb2 = t776;
    *(uint8_t*)0x7fff001fefb1 = t777;
    *(uint64_t*)0x7fff001fefb0 = v10674;

    // 0x140746a22: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10871;

    // 0x140746a34: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10890;

    // 0x140746a46: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v10903;

    // 0x140746a4e: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v10731;

    // 0x141d4ea07: push rbp
    *(uint8_t*)0x7fff001fee37 = t778;
    *(uint8_t*)0x7fff001fee36 = t779;
    *(uint8_t*)0x7fff001fee35 = t780;
    *(uint8_t*)0x7fff001fee34 = t781;
    *(uint8_t*)0x7fff001fee33 = t782;
    *(uint8_t*)0x7fff001fee32 = t783;
    *(uint8_t*)0x7fff001fee31 = t784;
    *(uint64_t*)0x7fff001fee30 = v11139;

    // 0x141d4ea31: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x302ebd75e80e443;

    // 0x141d4ea44: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x302ebd75e80e444;

    // 0x141d4ea53: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v11210;

    // 0x141d4ea64: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v11225;

    // 0x141d4ea7f: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v11208;

    // 0x141d4ea8c: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v11287;

    // 0x141d4ea9d: mov qword ptr [rbp - 0x2e0], rdi
    *(uint8_t*)0x7fff001feb57 = 0x19;
    *(uint8_t*)0x7fff001feb56 = 0xef;
    *(uint8_t*)0x7fff001feb55 = 0x3e;
    *(uint8_t*)0x7fff001feb54 = 0xa8;
    *(uint8_t*)0x7fff001feb53 = 0xae;
    *(uint8_t*)0x7fff001feb52 = 0xb4;
    *(uint8_t*)0x7fff001feb51 = 0xea;
    *(uint64_t*)0x7fff001feb50 = v11308;

    // 0x141d4eab3: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0xa6;
    *(uint8_t*)0x7fff001fec4e = 0xd9;
    *(uint8_t*)0x7fff001fec4d = 0xd9;
    *(uint8_t*)0x7fff001fec4c = 0xd;
    *(uint8_t*)0x7fff001fec4b = 0x10;
    *(uint8_t*)0x7fff001fec4a = 0xa9;
    *(uint8_t*)0x7fff001fec49 = 0xe7;
    *(uint64_t*)0x7fff001fec48 = v11335;

    // 0x141d4eabe: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0xff;
    *(uint8_t*)0x7fff001fec56 = 0xff;
    *(uint8_t*)0x7fff001fec55 = 0xff;
    *(uint8_t*)0x7fff001fec54 = 0xff;
    *(uint8_t*)0x7fff001fec53 = 0xff;
    *(uint8_t*)0x7fff001fec52 = 0xff;
    *(uint8_t*)0x7fff001fec51 = 0xff;
    *(uint64_t*)0x7fff001fec50 = v11354;

    // 0x141d4ead1: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xf3bf2664555afbb4;

    // 0x141d4ead7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v11390;

    // 0x141d4eae7: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xf8f4a9d4723ef9d4;

    // 0x141d4eaf0: mov dword ptr [rbp - 0xd8], eax
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x141d4eb20: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v11463;

    // 0x141d4eb76: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v11461;

    // 0x141d4eb95: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb2f0ecbf082d6a5c;

    // 0x141d4eb9e: mov dword ptr [rbp - 0x194], esi
    *(uint32_t*)0x7fff001fec9c = 0x0;

    // 0x141d4ebb4: mov qword ptr [rbp - 0x1b0], r10
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x60;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x4;
    *(uint64_t*)0x7fff001fec80 = v11518;

    // 0x141d4ebd1: mov dword ptr [rbp - 0x180], ebx
    *(uint8_t*)0x7fff001fecb3 = 0x46;
    *(uint8_t*)0x7fff001fecb2 = 0xd6;
    *(uint8_t*)0x7fff001fecb1 = 0x91;
    *(uint32_t*)0x7fff001fecb0 = 0x46d691fe;

    // 0x141d4ebe9: mov qword ptr [rbp - 0x2a8], rdx
    *(uint8_t*)0x7fff001feb8f = 0x77;
    *(uint8_t*)0x7fff001feb8e = 0xed;
    *(uint8_t*)0x7fff001feb8d = 0x5a;
    *(uint8_t*)0x7fff001feb8c = 0x78;
    *(uint8_t*)0x7fff001feb8b = 0xe7;
    *(uint8_t*)0x7fff001feb8a = 0x4b;
    *(uint8_t*)0x7fff001feb89 = 0xe;
    *(uint64_t*)0x7fff001feb88 = v11604;

    // 0x141d4ebfa: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x612aafe2d096939f;

    // 0x141d4ec44: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x687220f840a714b5;

    // 0x141d4ec4a: mov dword ptr [rbp - 0x190], eax
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x141d4ec87: mov ecx, esi
    *(bytes<0>*)<sym> = t785;

    // 0x141d4ecb7: mov ecx, esi
    *(bytes<0>*)<sym> = t786;

    // 0x141d4ecc8: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v11975;

    // 0x141d4ecde: cmp rdi, rcx
    *(bytes<0>*)<sym> = t787;

    // 0x141d4ece4: mov dword ptr [rbp - 0x18c], eax
    *(uint8_t*)0x7fff001feca4 = t788;
    *(uint32_t*)0x7fff001feca4 = t789;

    // 0x141d4ecfe: mov qword ptr [rbp - 0x2a0], rdx
    *(uint8_t*)0x7fff001feb97 = t790;
    *(uint8_t*)0x7fff001feb96 = t791;
    *(uint8_t*)0x7fff001feb95 = t792;
    *(uint8_t*)0x7fff001feb94 = t793;
    *(uint8_t*)0x7fff001feb93 = t794;
    *(uint8_t*)0x7fff001feb92 = t795;
    *(uint8_t*)0x7fff001feb91 = t796;
    *(uint64_t*)0x7fff001feb90 = v11846;

    // 0x141d4ed23: mov ecx, esi
    *(bytes<0>*)<sym> = t797;

    // 0x141d4ed32: mov qword ptr [rbp - 0x298], r11
    *(uint8_t*)0x7fff001feb9f = t798;
    *(uint8_t*)0x7fff001feb9e = t799;
    *(uint8_t*)0x7fff001feb9d = t800;
    *(uint8_t*)0x7fff001feb9c = t801;
    *(uint8_t*)0x7fff001feb9b = t802;
    *(uint8_t*)0x7fff001feb9a = t803;
    *(uint8_t*)0x7fff001feb99 = t804;
    *(uint64_t*)0x7fff001feb98 = v11969;

    // 0x141d4ed46: cmp r9, rcx
    *(bytes<0>*)<sym> = t805;

    // 0x141d4ed54: mov byte ptr [rbp - 0xb], r15b
    *(uint8_t*)0x7fff001fee25 = t806;
    *(uint8_t*)0x7fff001fee25 = t806;

    // 0x141d4ed7c: mov ecx, esi
    *(bytes<0>*)<sym> = t807;

    // 0x141d4ed88: mov r10d, eax
    *(bytes<0>*)<sym> = t789;

    // 0x141d4eda0: cmp r11, rcx
    *(bytes<0>*)<sym> = t808;

    // 0x141d4eda6: mov dword ptr [rbp - 0x188], edx
    *(uint32_t*)0x7fff001feca8 = t809;

    // 0x141d4ee10: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v10129;

    // 0x141d4ee48: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = 0x1a;
    *(uint8_t*)0x7fff001feb66 = 0x36;
    *(uint8_t*)0x7fff001feb65 = 0x12;
    *(uint8_t*)0x7fff001feb64 = 0xd1;
    *(uint8_t*)0x7fff001feb63 = 0xb;
    *(uint8_t*)0x7fff001feb62 = 0x2a;
    *(uint8_t*)0x7fff001feb61 = 0xca;
    *(uint64_t*)0x7fff001feb60 = v12253;

    // 0x141d4eec0: movzx eax, r10b
    *(bytes<0>*)<sym> = t810;
    *(bytes<0>*)<sym> = t811;

    // 0x141d4eec4: and eax, edx
    *(bytes<0>*)<sym> = t812;

    // 0x141d4eec6: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t813;
    *(uint8_t*)0x7fff001fed8e = t814;
    *(uint8_t*)0x7fff001fed8d = t815;
    *(uint8_t*)0x7fff001fed8c = t816;
    *(uint8_t*)0x7fff001fed8b = t817;
    *(uint8_t*)0x7fff001fed8a = t818;
    *(uint8_t*)0x7fff001fed89 = t819;
    *(uint64_t*)0x7fff001fed88 = v12568;

    // 0x141d4eee7: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x3;
    *(uint8_t*)0x7fff001fec62 = 0x86;
    *(uint8_t*)0x7fff001fec61 = 0x21;
    *(uint64_t*)0x7fff001fec60 = v12605;

    // 0x141d4eefb: mov dword ptr [rbp - 0x184], ebx
    *(uint32_t*)0x7fff001fecac = 0x1;

    // 0x141d4ef96: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xcafa4b76707bc227;

    // 0x141d4efbb: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v12683;

    // 0x141d4efd9: mov qword ptr [rbp - 0x280], rbx
    *(uint8_t*)0x7fff001febb7 = 0xec;
    *(uint8_t*)0x7fff001febb6 = 0xf1;
    *(uint8_t*)0x7fff001febb5 = 0x84;
    *(uint8_t*)0x7fff001febb4 = 0x40;
    *(uint8_t*)0x7fff001febb3 = 0x95;
    *(uint8_t*)0x7fff001febb2 = 0xb3;
    *(uint8_t*)0x7fff001febb1 = 0x75;
    *(uint64_t*)0x7fff001febb0 = v12806;

    // 0x141d4efed: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6bd8d80835cd758f;

    // 0x141d4f02d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xcdb5d92a4d26fd7c;

    // 0x141d4f048: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v13027;

    // 0x141d4f04f: mov qword ptr [rbp - 0x288], rdx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v13040;

    // 0x141d4f066: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v13067;

    // 0x141d4f076: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v13025;

    // 0x141d4f084: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v12781;

    // 0x141d4f0bd: movzx ecx, dl
    *(bytes<0>*)<sym> = t820;
    *(bytes<0>*)<sym> = t821;

    // 0x141d4f0c0: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t822;
    *(uint8_t*)0x7fff001fedae = t823;
    *(uint8_t*)0x7fff001fedad = t824;
    *(uint8_t*)0x7fff001fedac = t825;
    *(uint8_t*)0x7fff001fedab = t826;
    *(uint8_t*)0x7fff001fedaa = t827;
    *(uint8_t*)0x7fff001feda9 = t828;
    *(uint64_t*)0x7fff001feda8 = v13184;

    // 0x141d4f10d: mov qword ptr [rbp - 0x2b8], rsi
    *(uint8_t*)0x7fff001feb7f = t829;
    *(uint8_t*)0x7fff001feb7e = t830;
    *(uint8_t*)0x7fff001feb7d = t831;
    *(uint8_t*)0x7fff001feb7c = t832;
    *(uint8_t*)0x7fff001feb7b = t833;
    *(uint8_t*)0x7fff001feb7a = t834;
    *(uint8_t*)0x7fff001feb79 = t835;
    *(uint64_t*)0x7fff001feb78 = v13242;

    // 0x141d4f11c: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v13257;

    // 0x141d4f13c: mov qword ptr [rbp - 0x2d8], rax
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x1;
    *(uint8_t*)0x7fff001feb5b = 0x40;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x3d;
    *(uint64_t*)0x7fff001feb58 = v13278;

    // 0x141d4f146: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x6d;
    *(uint8_t*)0x7fff001fec6e = 0xbf;
    *(uint8_t*)0x7fff001fec6d = 0x3f;
    *(uint8_t*)0x7fff001fec6c = 0xa5;
    *(uint8_t*)0x7fff001fec6b = 0xa0;
    *(uint8_t*)0x7fff001fec6a = 0xd9;
    *(uint8_t*)0x7fff001fec69 = 0xb4;
    *(uint64_t*)0x7fff001fec68 = v13297;

    // 0x141d4f151: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = t836;
    *(uint8_t*)0x7fff001febbe = t837;
    *(uint8_t*)0x7fff001febbd = t838;
    *(uint8_t*)0x7fff001febbc = t839;
    *(uint8_t*)0x7fff001febbb = t840;
    *(uint8_t*)0x7fff001febba = t841;
    *(uint8_t*)0x7fff001febb9 = t842;
    *(uint64_t*)0x7fff001febb8 = v13310;

    // 0x141d4f15f: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t843;
    *(uint8_t*)0x7fff001fec7e = t844;
    *(uint8_t*)0x7fff001fec7d = t845;
    *(uint8_t*)0x7fff001fec7c = t846;
    *(uint8_t*)0x7fff001fec7b = t847;
    *(uint8_t*)0x7fff001fec7a = t848;
    *(uint8_t*)0x7fff001fec79 = t849;
    *(uint64_t*)0x7fff001fec78 = v13323;

    // 0x141d4f16d: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v13336;

    // 0x141d4f17b: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v13349;

    // 0x141d4f189: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v13362;

    // 0x141d4f197: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t850;
    *(uint8_t*)0x7fff001fed6e = t851;
    *(uint8_t*)0x7fff001fed6d = t852;
    *(uint8_t*)0x7fff001fed6c = t853;
    *(uint8_t*)0x7fff001fed6b = t854;
    *(uint8_t*)0x7fff001fed6a = t855;
    *(uint8_t*)0x7fff001fed69 = t856;
    *(uint64_t*)0x7fff001fed68 = v13375;

    // 0x141d4f1a5: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x9;
    *(uint8_t*)0x7fff001feba6 = 0xfa;
    *(uint8_t*)0x7fff001feba5 = 0x36;
    *(uint8_t*)0x7fff001feba4 = 0xe9;
    *(uint8_t*)0x7fff001feba3 = 0x9c;
    *(uint8_t*)0x7fff001feba2 = 0xc3;
    *(uint8_t*)0x7fff001feba1 = 0xcc;
    *(uint64_t*)0x7fff001feba0 = v13388;

    // 0x141d4f1ba: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fed2f = 0xff;
    *(uint8_t*)0x7fff001fed2e = 0xff;
    *(uint8_t*)0x7fff001fed2d = 0xff;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0xff;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint128_t*)0x7fff001fed20 = 0xffffffffffffffffa6d9d90d10a9e7da;

    // 0x141d4f1dc: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v13437;

    // 0x141d4f284: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v13601;

    // 0x141d4f2a5: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v13639;

    // 0x141d4f2fd: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v13723;

    // 0x141d4f30e: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v13472;

    // 0x141d4f350: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v13817;

    // 0x141d4f370: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v13846;

    // 0x141d4f381: mov dword ptr [rbp - 0x17c], ebx
    *(uint8_t*)0x7fff001fecb7 = 0x21;
    *(uint8_t*)0x7fff001fecb6 = 0x53;
    *(uint8_t*)0x7fff001fecb5 = 0xcf;
    *(uint8_t*)0x7fff001fecb4 = 0x70;
    *(uint32_t*)0x7fff001fecb4 = 0x2153cf70;

    // 0x141d4f39d: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v13901;

    // 0x141d4f3a5: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint64_t*)0x7fff001fed38 = v13916;

    // 0x141d4f3b6: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v13941;

    // 0x141d4f3be: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v13956;

    // 0x141d4f3d8: mov qword ptr [rbp - 0x238], r12
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v13995;

    // 0x141d4f3ef: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x10;
    *(uint8_t*)0x7fff001fec8a = 0xa9;
    *(uint8_t*)0x7fff001fec89 = 0xe7;
    *(uint64_t*)0x7fff001fec88 = v13834;

    // 0x141d4f421: mov qword ptr [rbp - 0x270], r8
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v14062;

    // 0x141d4f439: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v13840;

    // 0x141d4f441: mov dword ptr [rbp - 0xe4], r9d
    *(uint32_t*)0x7fff001fed4c = 0x42a;

    // 0x141d4f459: mov dword ptr [rbp - 0x16c], eax
    *(uint32_t*)0x7fff001fecc4 = 0x854;

    // 0x141d4f461: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x3cf70;

    // 0x141d4f468: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x1e7b8;

    // 0x141d4f48b: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint64_t*)0x7fff001fed08 = v14265;

    // 0x141d4f495: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d4f4a0: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d4f506: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v14418;

    // 0x141d4f512: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v14436;

    // 0x141d4f51f: mov qword ptr [rbp - 0x120], r13
    *(uint64_t*)0x7fff001fed10 = v14385;

    // 0x141d4f530: mov dword ptr [rbp - 0x170], eax
    *(uint32_t*)0x7fff001fecc0 = 0x11a54;

    // 0x141d4f561: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v14359;

    // 0x141d4f57c: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0xa;
    *(uint64_t*)0x7fff001fec20 = v14575;

    // 0x141d4f587: mov dword ptr [rbp - 0x164], r8d
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x8;
    *(uint8_t*)0x7fff001feccc = 0x54;
    *(uint32_t*)0x7fff001feccc = 0x854;

    // 0x141d4f594: mov dword ptr [rbp - 0x174], eax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x14;
    *(uint8_t*)0x7fff001fecbc = 0xc4;
    *(uint32_t*)0x7fff001fecbc = 0x14c4;

    // 0x141d4f59d: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x20420;

    // 0x141d4f5a4: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x1e7b8;

    // 0x141d4f5c0: mov qword ptr [rbp - 0x240], rbx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x2;
    *(uint8_t*)0x7fff001febf1 = 0x2d;
    *(uint64_t*)0x7fff001febf0 = v14692;

    // 0x141d4f5c7: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x1a158;

    // 0x141d4f5cd: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x2d0ad;

    // 0x141d4f5f6: mov qword ptr [rdi + r9], rcx
    *(uint64_t*)0x7fff001fed20 = v14752;

    // 0x141d4f637: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x10;
    *(uint8_t*)0x7fff001fec3a = 0xa9;
    *(uint8_t*)0x7fff001fec39 = 0xe7;
    *(uint64_t*)0x7fff001fec38 = v14806;

    // 0x141d4f64f: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v14862;

    // 0x141d4f65c: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v14884;

    // 0x141d4f666: mov dword ptr [rbp - 0x160], eax
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x8;
    *(uint32_t*)0x7fff001fecd0 = 0x854;

    // 0x141d4f672: mov dword ptr [rbp - 0x168], ecx
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x8;
    *(uint32_t*)0x7fff001fecc8 = 0x854;

    // 0x141d4f683: mov qword ptr [rbp - 0x220], rdx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x16;
    *(uint8_t*)0x7fff001fec12 = 0xe0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v14953;

    // 0x141d4f692: mov qword ptr [rbp - 0x250], r11
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v14973;

    // 0x141d4f6ab: mov dword ptr [rbp - 0x15c], edx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x1;
    *(uint8_t*)0x7fff001fecd5 = 0xe7;
    *(uint8_t*)0x7fff001fecd4 = 0xb8;
    *(uint32_t*)0x7fff001fecd4 = 0x1e7b8;

    // 0x141d4f6d9: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x1e7b8;

    // 0x141d4f6e6: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x3cf70;

    // 0x141d4f6ff: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x3;
    *(uint8_t*)0x7fff001fec01 = 0xe7;
    *(uint64_t*)0x7fff001fec00 = v15121;

    // 0x141d4f706: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d4f71e: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d4f74b: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v15221;

    // 0x141d4f75e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf8f4a9d4723ef9d3;

    // 0x141d4f764: mov qword ptr [rbp - 0x260], rdx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v15256;

    // 0x141d4f7af: mov qword ptr [rbp - 0x248], r9
    *(uint8_t*)0x7fff001febef = 0x30;
    *(uint8_t*)0x7fff001febee = 0xa1;
    *(uint8_t*)0x7fff001febed = 0xdb;
    *(uint8_t*)0x7fff001febec = 0x5;
    *(uint8_t*)0x7fff001febeb = 0xdf;
    *(uint8_t*)0x7fff001febea = 0xdc;
    *(uint8_t*)0x7fff001febe9 = 0x6c;
    *(uint64_t*)0x7fff001febe8 = v15341;

    // 0x141d4f7e6: mov ebx, eax
    *(bytes<0>*)<sym> = t857;

    // 0x141d4f7e8: and ebx, 0xffffff00
    *(bytes<0>*)<sym> = t858;

    // 0x141d4f7f1: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v15435;

    // 0x141d4f7f8: or ebx, eax
    *(bytes<0>*)<sym> = t859;

    // 0x141d4f805: mov dword ptr [rbp - 0x150], r8d
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x2;
    *(uint8_t*)0x7fff001fece1 = 0x91;
    *(uint32_t*)0x7fff001fece0 = 0x291a4;

    // 0x141d4f844: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x4;
    *(uint64_t*)0x7fff001fec90 = v15542;

    // 0x141d4f84e: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v15400;

    // 0x141d4f859: mov dword ptr [rbp - 0x154], r9d
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x37;
    *(uint8_t*)0x7fff001fecdc = 0xe6;
    *(uint32_t*)0x7fff001fecdc = 0x37e6;

    // 0x141d4f870: mov dword ptr [rbp - 0x158], eax
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x6f;
    *(uint32_t*)0x7fff001fecd8 = 0x6fcd;

    // 0x141d4f879: cmp r14d, edx
    *(bytes<0>*)<sym> = 0xfffd0340;

    // 0x141d4f881: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0xfffde7b8;

    // 0x141d4f89d: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0xffff3fe0;

    // 0x141d4f8a4: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x3761c;

    // 0x141d4f8b7: sub r11d, ebx
    *(bytes<0>*)<sym> = t860;

    // 0x141d4f8ba: lea eax, [r14 + r11]
    *(bytes<0>*)<sym> = t861;

    // 0x141d4f8be: add eax, 0xc0880000
    *(bytes<0>*)<sym> = t862;

    // 0x141d4f8c9: mov dword ptr [rbp - 0x178], eax
    *(uint8_t*)0x7fff001fecbb = t863;
    *(uint8_t*)0x7fff001fecba = t864;
    *(uint8_t*)0x7fff001fecb9 = t865;
    *(uint32_t*)0x7fff001fecb8 = v15448;

    // 0x141d4f8f4: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v15799;

    // 0x141d4f912: mov qword ptr [rbp - 0x228], rdx
    *(uint8_t*)0x7fff001fec0f = 0x66;
    *(uint8_t*)0x7fff001fec0e = 0xa3;
    *(uint8_t*)0x7fff001fec0d = 0x3f;
    *(uint8_t*)0x7fff001fec0c = 0x5f;
    *(uint8_t*)0x7fff001fec0b = 0x18;
    *(uint8_t*)0x7fff001fec0a = 0x60;
    *(uint8_t*)0x7fff001fec09 = 0xab;
    *(uint64_t*)0x7fff001fec08 = v15829;

    // 0x141d4f936: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v15867;

    // 0x141d4f966: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v15920;

    // 0x141d4f99a: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x10;
    *(uint8_t*)0x7fff001fec42 = 0xa9;
    *(uint8_t*)0x7fff001fec41 = 0xe7;
    *(uint64_t*)0x7fff001fec40 = v15983;

    // 0x141d4f9a6: mov dword ptr [rbp - 0x14c], r11d
    *(uint8_t*)0x7fff001fece7 = 0x21;
    *(uint8_t*)0x7fff001fece6 = 0x53;
    *(uint8_t*)0x7fff001fece5 = 0xcf;
    *(uint8_t*)0x7fff001fece4 = 0x70;
    *(uint32_t*)0x7fff001fece4 = 0x2153cf70;

    // 0x141d4f9da: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v16084;

    // 0x141d4f9f5: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v16145;

    // 0x141d4fa0e: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v16196;

    // 0x141d4fa33: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v16251;

    // 0x141d4fafd: mov qword ptr [rbp - 0x200], r14
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0xf6;
    *(uint8_t*)0x7fff001fec32 = 0x13;
    *(uint8_t*)0x7fff001fec31 = 0x8b;
    *(uint64_t*)0x7fff001fec30 = v16296;

    // 0x141d4fb08: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0xf6;
    *(uint8_t*)0x7fff001fed42 = 0x14;
    *(uint8_t*)0x7fff001fed41 = 0xb9;
    *(uint64_t*)0x7fff001fed40 = v16683;

    // 0x141d4fb39: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v16765;

    // 0x141d4fb48: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v16782;

    // 0x141d4fb8d: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v16853;

    // 0x141d4fb9b: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v16885;

    // 0x141d4fb9f: and dword ptr [rbp - 0xe0], eax
    *(uint32_t*)0x7fff001fed50 = 0x3cf70;

    // 0x141d4fbac: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v16917;

    // 0x141d4fbb0: and dword ptr [rbp - 0xdc], eax
    *(uint32_t*)0x7fff001fed54 = 0x3abf8;

    // 0x141d4fbb6: and dword ptr [rbp - 0xf8], eax
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x2;
    *(uint8_t*)0x7fff001fed39 = 0x91;
    *(uint32_t*)0x7fff001fed38 = 0x291a4;

    // 0x141d4fbc3: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v16961;

    // 0x141d4fbcc: mov dword ptr [rbp - 0x120], ebx
    *(uint32_t*)0x7fff001fed10 = 0x38bf0;

    // 0x141d4fbd6: mov dword ptr [rbp - 0x8c], r15d
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0xc;
    *(uint32_t*)0x7fff001feda4 = 0xc;

    // 0x141d4fbdf: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x2;
    *(uint8_t*)0x7fff001feda1 = 0xbe;
    *(uint32_t*)0x7fff001feda0 = 0x2be36;

    // 0x141d4fbfd: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v17053;

    // 0x141d4fc04: cmp dword ptr [rbp - 0x94], r12d
    *(bytes<0>*)<sym> = 0xfffe1848;

    // 0x141d4fc11: cmp edi, r9d
    *(bytes<0>*)<sym> = 0xfffe1848;

    // 0x141d4fc2d: mov dword ptr [rbp - 0x94], edx
    *(uint8_t*)0x7fff001fed9f = 0xf5;
    *(uint8_t*)0x7fff001fed9e = 0x18;
    *(uint8_t*)0x7fff001fed9d = 0x6f;
    *(uint8_t*)0x7fff001fed9c = 0x2c;
    *(uint32_t*)0x7fff001fed9c = 0xf5186f2c;

    // 0x141d4fc4d: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v17157;

    // 0x141d4fc56: cmp edi, r12d
    *(bytes<0>*)<sym> = 0xfffc3090;

    // 0x141d4fc5e: cmp dword ptr [rbp - 0x98], r13d
    *(bytes<0>*)<sym> = 0xfffe1848;

    // 0x141d4fc68: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x141d4fc70: cmp r10d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d4fc77: mov dword ptr [rbp - 0x128], eax
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x141d4fc86: mov dword ptr [rbp - 0x118], r14d
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x141d4fcad: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0xfffe1848;

    // 0x141d4fcb3: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x141d4fcbb: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0xfffc3090;

    // 0x141d4fcc1: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x141d4fcf6: cmp dword ptr [rbp - 0x15c], r10d
    *(bytes<0>*)<sym> = 0xfffe1848;

    // 0x141d4fd00: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x141d4fd09: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d4fd0f: mov dword ptr [rbp - 0x54], eax
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x141d4fd45: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x854;

    // 0x141d4fd5f: cmp dword ptr [rbp - 0x150], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d4fd68: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x141d4fd71: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0xfffc3090;

    // 0x141d4fd77: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x141d4fdd3: cmp dword ptr [rbp - 0x28], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d4fdd9: mov dword ptr [rbp - 8], eax
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x141d4fe25: mov dword ptr [rbp - 0x50], ebx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x141d4fe73: cmp edx, dword ptr [rbp - 0x170]
    *(bytes<0>*)<sym> = 0x291a4;

    // 0x141d4fed1: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x2008;

    // 0x141d4fefc: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x20480;

    // 0x141d4ff0b: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0xffff8bf0;

    // 0x141d4ff90: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x11180;

    // 0x141d4ff97: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0xfffee8cb;

    // 0x141d4ffb5: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xfffe4404;

    // 0x141d4ffbb: cmp esi, r10d
    *(bytes<0>*)<sym> = 0xfffd633b;

    // 0x141d50068: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0xf6800000;

    // 0x141d50074: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x389c000;

    // 0x141d50081: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x168ed;

    // 0x141d50102: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x208;

    // 0x141d5011c: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x3490e;

    // 0x141d50177: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x35cba;

    // 0x141d50182: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x34;

    // 0x141d5021c: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xf7e44000;

    // 0x141d5022a: mov dword ptr [rbx + r14], esi
    *(uint32_t*)0x7fff001fed20 = 0x2b07e710;

    // 0x141d50233: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x490000;

    // 0x141d50240: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0xa051;

    // 0x141d5025f: mov dword ptr [rcx + rdx], edi
    *(uint8_t*)0x7fff001ff02b = t863;
    *(uint8_t*)0x7fff001ff02a = t864;
    *(uint8_t*)0x7fff001ff029 = t865;
    *(uint8_t*)0x7fff001ff028 = t866;
    *(uint32_t*)0x7fff001ff028 = v15448;

    // 0x141d50282: mov dword ptr [rbp - 0x40], edi
    *(uint32_t*)0x7fff001fedf0 = 0x32ab;

    // 0x141d5028f: cmp sil, 2
    *(bytes<0>*)<sym> = 0xb;

    // 0x141d50298: cmp sil, dl
    *(bytes<0>*)<sym> = 0x4;

    // 0x141d502ab: mov qword ptr [rsi + r14], rcx
    *(uint64_t*)0x7fff001fed20 = v19688;

    // 0x141d502e9: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v19756;

    // 0x141d502fe: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v19785;

    // 0x141d5032d: mov ecx, edx
    *(bytes<0>*)<sym> = t867;

    // 0x141d50340: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t868;
    *(uint8_t*)0x7fff001fee16 = t869;
    *(uint8_t*)0x7fff001fee15 = t870;
    *(uint8_t*)0x7fff001fee14 = t871;
    *(uint8_t*)0x7fff001fee13 = t872;
    *(uint8_t*)0x7fff001fee12 = t873;
    *(uint8_t*)0x7fff001fee11 = t874;
    *(uint64_t*)0x7fff001fee10 = v19863;

    // 0x141d50365: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v19899;

    // 0x141d503ac: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v19981;

    // 0x141d5041e: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v20091;

    // 0x141d50474: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t875;
    *(uint8_t*)0x7fff001fee2e = t876;
    *(uint8_t*)0x7fff001fee2d = t877;
    *(uint8_t*)0x7fff001fee2c = t878;
    *(uint8_t*)0x7fff001fee2b = t879;
    *(uint8_t*)0x7fff001fee2a = t880;
    *(uint8_t*)0x7fff001fee29 = t881;
    *(uint64_t*)0x7fff001fee28 = v20205;

    // 0x141d504a0: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v20253;

    // 0x141d504da: cmp esi, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x34000;

    // 0x141d50519: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x2;

    // 0x141d5051f: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x4;

    // 0x141d5058e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t882;
    *(uint8_t*)0x7fff001fedf6 = t883;
    *(uint8_t*)0x7fff001fedf5 = t884;
    *(uint8_t*)0x7fff001fedf4 = t885;
    *(uint8_t*)0x7fff001fedf3 = t886;
    *(uint8_t*)0x7fff001fedf2 = t887;
    *(uint8_t*)0x7fff001fedf1 = t888;
    *(uint64_t*)0x7fff001fedf0 = v20570;

    // 0x141d5068a: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v20850;

    // 0x141d50692: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v20869;

    // 0x141d506a4: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v20890;

    // 0x141d50708: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v21019;

    // 0x141d50713: cmp eax, edi
    *(bytes<0>*)<sym> = 0xf561848;

    // 0x141d5071a: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xfeac3090;

    // 0x141d5073a: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x141d5073d: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x15186f2c;

    // 0x141d50750: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d50764: mov dword ptr [rbp - 0x78], r11d
    *(uint32_t*)0x7fff001fedb8 = 0x7;

    // 0x141d5076f: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x141d50797: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x141d507af: cmp dword ptr [rbp - 0x78], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d507c4: cmp ebx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x7;

    // 0x141d507d2: mov qword ptr [r11], rcx
    *(uint8_t*)0x7fff001fee47 = t889;
    *(uint8_t*)0x7fff001fee46 = t890;
    *(uint8_t*)0x7fff001fee45 = t891;
    *(uint8_t*)0x7fff001fee44 = t892;
    *(uint8_t*)0x7fff001fee43 = t893;
    *(uint8_t*)0x7fff001fee42 = t894;
    *(uint8_t*)0x7fff001fee41 = t895;
    *(uint64_t*)0x7fff001fee40 = v21355;

    // 0x141d507d9: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t896;
    *(uint8_t*)0x7fff001fee76 = t897;
    *(uint8_t*)0x7fff001fee75 = t898;
    *(uint8_t*)0x7fff001fee74 = t899;
    *(uint8_t*)0x7fff001fee73 = t900;
    *(uint8_t*)0x7fff001fee72 = t901;
    *(uint8_t*)0x7fff001fee71 = t902;
    *(uint64_t*)0x7fff001fee70 = v21368;

    // 0x141d507dd: mov qword ptr [r11 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t903;
    *(uint8_t*)0x7fff001fef36 = t904;
    *(uint8_t*)0x7fff001fef35 = t905;
    *(uint8_t*)0x7fff001fef34 = t906;
    *(uint8_t*)0x7fff001fef33 = t907;
    *(uint8_t*)0x7fff001fef32 = t908;
    *(uint8_t*)0x7fff001fef31 = t909;
    *(uint64_t*)0x7fff001fef30 = v20811;

    // 0x141d507eb: mov qword ptr [r11 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t910;
    *(uint8_t*)0x7fff001fef3e = t911;
    *(uint8_t*)0x7fff001fef3d = t912;
    *(uint8_t*)0x7fff001fef3c = t913;
    *(uint8_t*)0x7fff001fef3b = t914;
    *(uint8_t*)0x7fff001fef3a = t915;
    *(uint8_t*)0x7fff001fef39 = t916;
    *(uint64_t*)0x7fff001fef38 = v21392;

    // 0x141d507f9: mov qword ptr [r11 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v21405;

    // 0x141d5086b: mov qword ptr [r11 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v21517;

    // 0x141d508a4: mov esi, dword ptr [rbp - 0x188]
    *(bytes<0>*)<sym> = t809;

    // 0x141d508c2: mov edi, esi
    *(bytes<0>*)<sym> = t917;

    // 0x141d508ee: movzx eax, dil
    *(bytes<0>*)<sym> = t918;
    *(bytes<0>*)<sym> = t919;

    // 0x141d508f2: mov edx, dword ptr [rbp - 0x18c]
    *(bytes<0>*)<sym> = t789;

    // 0x141d508f8: and edx, eax
    *(bytes<0>*)<sym> = t920;

    // 0x141d5090e: or eax, esi
    *(bytes<0>*)<sym> = t921;

    // 0x141d5092b: mov qword ptr [r11 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t922;
    *(uint8_t*)0x7fff001fefae = t923;
    *(uint8_t*)0x7fff001fefad = t924;
    *(uint8_t*)0x7fff001fefac = t925;
    *(uint8_t*)0x7fff001fefab = t926;
    *(uint8_t*)0x7fff001fefaa = t927;
    *(uint8_t*)0x7fff001fefa9 = t928;
    *(uint64_t*)0x7fff001fefa8 = v21755;

    // 0x141d50932: mov qword ptr [r11 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t929;
    *(uint8_t*)0x7fff001fefa6 = t930;
    *(uint8_t*)0x7fff001fefa5 = t931;
    *(uint8_t*)0x7fff001fefa4 = t932;
    *(uint8_t*)0x7fff001fefa3 = t933;
    *(uint8_t*)0x7fff001fefa2 = t934;
    *(uint8_t*)0x7fff001fefa1 = t935;
    *(uint64_t*)0x7fff001fefa0 = v21747;

    // 0x141d509c6: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xed;
    *(uint8_t*)0x7fff001fed66 = 0xf6;
    *(uint8_t*)0x7fff001fed65 = 0xc4;
    *(uint8_t*)0x7fff001fed64 = 0x65;
    *(uint8_t*)0x7fff001fed63 = 0x5c;
    *(uint8_t*)0x7fff001fed62 = 0xd3;
    *(uint8_t*)0x7fff001fed61 = 0xa;
    *(uint64_t*)0x7fff001fed60 = v21885;

    // 0x141d50a15: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t936;
    *(uint8_t*)0x7fff001fedc6 = t937;
    *(uint8_t*)0x7fff001fedc5 = t938;
    *(uint8_t*)0x7fff001fedc4 = t939;
    *(uint8_t*)0x7fff001fedc3 = t940;
    *(uint8_t*)0x7fff001fedc2 = t941;
    *(uint8_t*)0x7fff001fedc1 = t942;
    *(uint64_t*)0x7fff001fedc0 = v21948;

    // 0x141d50a27: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = t943;
    *(uint8_t*)0x7fff001fed5e = t944;
    *(uint8_t*)0x7fff001fed5d = t945;
    *(uint8_t*)0x7fff001fed5c = t946;
    *(uint8_t*)0x7fff001fed5b = t947;
    *(uint8_t*)0x7fff001fed5a = t948;
    *(uint8_t*)0x7fff001fed59 = t949;
    *(uint64_t*)0x7fff001fed58 = v21965;

    // 0x141d50a46: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t950;
    *(uint8_t*)0x7fff001fee06 = t951;
    *(uint8_t*)0x7fff001fee05 = t952;
    *(uint8_t*)0x7fff001fee04 = t953;
    *(uint8_t*)0x7fff001fee03 = t954;
    *(uint8_t*)0x7fff001fee02 = t955;
    *(uint8_t*)0x7fff001fee01 = t956;
    *(uint64_t*)0x7fff001fee00 = v22002;

    // 0x141d50a88: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t957;
    *(uint8_t*)0x7fff001fedae = t958;
    *(uint8_t*)0x7fff001fedad = t959;
    *(uint8_t*)0x7fff001fedac = t960;
    *(uint8_t*)0x7fff001fedab = t961;
    *(uint8_t*)0x7fff001fedaa = t962;
    *(uint8_t*)0x7fff001feda9 = t963;
    *(uint64_t*)0x7fff001feda8 = v22049;

    // 0x141d50a95: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t964;
    *(uint8_t*)0x7fff001fed8e = t965;
    *(uint8_t*)0x7fff001fed8d = t966;
    *(uint8_t*)0x7fff001fed8c = t967;
    *(uint8_t*)0x7fff001fed8b = t968;
    *(uint8_t*)0x7fff001fed8a = t969;
    *(uint8_t*)0x7fff001fed89 = t970;
    *(uint64_t*)0x7fff001fed88 = v22070;

    // 0x141d50ba8: mov qword ptr [r12 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t971;
    *(uint8_t*)0x7fff001fefb6 = t972;
    *(uint8_t*)0x7fff001fefb5 = t973;
    *(uint8_t*)0x7fff001fefb4 = t974;
    *(uint8_t*)0x7fff001fefb3 = t975;
    *(uint8_t*)0x7fff001fefb2 = t976;
    *(uint8_t*)0x7fff001fefb1 = t977;
    *(uint64_t*)0x7fff001fefb0 = v22389;

    // 0x141d50bc3: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t978;
    *(uint8_t*)0x7fff001fefde = t979;
    *(uint8_t*)0x7fff001fefdd = t980;
    *(uint8_t*)0x7fff001fefdc = t981;
    *(uint8_t*)0x7fff001fefdb = t982;
    *(uint8_t*)0x7fff001fefda = t983;
    *(uint8_t*)0x7fff001fefd9 = t984;
    *(uint64_t*)0x7fff001fefd8 = v22428;

    // 0x141d50bf3: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t985;
    *(uint8_t*)0x7fff001fefe6 = t986;
    *(uint8_t*)0x7fff001fefe5 = t987;
    *(uint8_t*)0x7fff001fefe4 = t988;
    *(uint8_t*)0x7fff001fefe3 = t989;
    *(uint8_t*)0x7fff001fefe2 = t990;
    *(uint8_t*)0x7fff001fefe1 = t991;
    *(uint64_t*)0x7fff001fefe0 = v22479;

    // 0x141d50c21: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t992;
    *(uint8_t*)0x7fff001fefee = t993;
    *(uint8_t*)0x7fff001fefed = t994;
    *(uint8_t*)0x7fff001fefec = t995;
    *(uint8_t*)0x7fff001fefeb = t996;
    *(uint8_t*)0x7fff001fefea = t997;
    *(uint8_t*)0x7fff001fefe9 = t998;
    *(uint64_t*)0x7fff001fefe8 = v22522;

    // 0x141d50c48: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t999;
    *(uint8_t*)0x7fff001feff6 = t1000;
    *(uint8_t*)0x7fff001feff5 = t1001;
    *(uint8_t*)0x7fff001feff4 = t1002;
    *(uint8_t*)0x7fff001feff3 = t1003;
    *(uint8_t*)0x7fff001feff2 = t1004;
    *(uint8_t*)0x7fff001feff1 = t1005;
    *(uint64_t*)0x7fff001feff0 = v22557;

    // 0x141783512: push rbp
    *(uint8_t*)0x7fff001fee37 = t1006;
    *(uint8_t*)0x7fff001fee36 = t1007;
    *(uint8_t*)0x7fff001fee35 = t1008;
    *(uint8_t*)0x7fff001fee34 = t1009;
    *(uint8_t*)0x7fff001fee33 = t1010;
    *(uint8_t*)0x7fff001fee32 = t1011;
    *(uint8_t*)0x7fff001fee31 = t1012;
    *(uint64_t*)0x7fff001fee30 = v22650;

    // 0x141783525: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v22677;

    // 0x141783534: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t1013;
    *(uint8_t*)0x7fff001fed1e = t1014;
    *(uint8_t*)0x7fff001fed1d = t1015;
    *(uint8_t*)0x7fff001fed1c = t1016;
    *(uint8_t*)0x7fff001fed1b = t1017;
    *(uint8_t*)0x7fff001fed1a = t1018;
    *(uint8_t*)0x7fff001fed19 = t1019;
    *(uint64_t*)0x7fff001fed18 = v22690;

    // 0x14178354d: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0xff;
    *(uint8_t*)0x7fff001fee06 = 0xff;
    *(uint8_t*)0x7fff001fee05 = 0x80;
    *(uint8_t*)0x7fff001fee04 = 0x2;
    *(uint8_t*)0x7fff001fee03 = 0x3f;
    *(uint8_t*)0x7fff001fee02 = 0xe0;
    *(uint8_t*)0x7fff001fee01 = 0x50;
    *(uint64_t*)0x7fff001fee00 = v22707;

    // 0x14178356e: movzx eax, cl
    *(bytes<0>*)<sym> = t1020;
    *(bytes<0>*)<sym> = t1021;

    // 0x14178358c: mov ebx, r15d
    *(bytes<0>*)<sym> = t1022;

    // 0x141783598: mov ecx, ebx
    *(bytes<0>*)<sym> = t1023;

    // 0x14178359d: mov ecx, edx
    *(bytes<0>*)<sym> = t1024;

    // 0x1417835c6: mov ecx, ebx
    *(bytes<0>*)<sym> = t1023;

    // 0x1417835cb: mov ecx, edx
    *(bytes<0>*)<sym> = t1025;

    // 0x1417835f3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v22916;

    // 0x141783607: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t1026;
    *(uint8_t*)0x7fff001fedce = t1027;
    *(uint8_t*)0x7fff001fedcd = t1028;
    *(uint8_t*)0x7fff001fedcc = t1029;
    *(uint8_t*)0x7fff001fedcb = t1030;
    *(uint8_t*)0x7fff001fedca = t1031;
    *(uint8_t*)0x7fff001fedc9 = t1032;
    *(uint64_t*)0x7fff001fedc8 = v22830;

    // 0x14178361c: mov ecx, ebx
    *(bytes<0>*)<sym> = t1023;

    // 0x141783627: mov ecx, edx
    *(bytes<0>*)<sym> = t1033;

    // 0x141783633: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t1034;
    *(uint8_t*)0x7fff001fee26 = t1035;
    *(uint8_t*)0x7fff001fee25 = t1036;
    *(uint8_t*)0x7fff001fee24 = t1037;
    *(uint8_t*)0x7fff001fee23 = t1038;
    *(uint8_t*)0x7fff001fee22 = t1039;
    *(uint8_t*)0x7fff001fee21 = t1040;
    *(uint64_t*)0x7fff001fee20 = v22898;

    // 0x14178364c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v23035;

    // 0x14178367a: mov ecx, ebx
    *(bytes<0>*)<sym> = t1023;

    // 0x14178367f: mov ecx, edx
    *(bytes<0>*)<sym> = t1041;

    // 0x14178369a: cmp r14, rcx
    *(bytes<0>*)<sym> = t1042;

    // 0x1417836a0: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v23145;

    // 0x1417836af: and eax, esi
    *(bytes<0>*)<sym> = t1043;

    // 0x1417836b1: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t1044;
    *(uint8_t*)0x7fff001fedfe = t1045;
    *(uint8_t*)0x7fff001fedfd = t1046;
    *(uint8_t*)0x7fff001fedfc = t1047;
    *(uint8_t*)0x7fff001fedfb = t1048;
    *(uint8_t*)0x7fff001fedfa = t1049;
    *(uint8_t*)0x7fff001fedf9 = t1050;
    *(uint64_t*)0x7fff001fedf8 = v23163;

    // 0x1417836b9: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t1051;
    *(uint8_t*)0x7fff001fedee = t1052;
    *(uint8_t*)0x7fff001feded = t1053;
    *(uint8_t*)0x7fff001fedec = t1054;
    *(uint8_t*)0x7fff001fedeb = t1055;
    *(uint8_t*)0x7fff001fedea = t1056;
    *(uint8_t*)0x7fff001fede9 = t1057;
    *(uint64_t*)0x7fff001fede8 = v23181;

    // 0x1417836c9: cmp r15, rcx
    *(bytes<0>*)<sym> = t1058;

    // 0x1417836d0: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v23213;

    // 0x1417836e0: cmp r15, rcx
    *(bytes<0>*)<sym> = t1059;

    // 0x1417836e6: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v23243;

    // 0x1417836f6: cmp r15, rcx
    *(bytes<0>*)<sym> = t1060;

    // 0x1417836f9: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t1061;
    *(uint8_t*)0x7fff001fedde = t1062;
    *(uint8_t*)0x7fff001feddd = t1063;
    *(uint8_t*)0x7fff001feddc = t1064;
    *(uint8_t*)0x7fff001feddb = t1065;
    *(uint8_t*)0x7fff001fedda = t1066;
    *(uint8_t*)0x7fff001fedd9 = t1067;
    *(uint64_t*)0x7fff001fedd8 = v22703;

    // 0x141783700: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v23284;

    // 0x14178371d: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = t1068;
    *(uint8_t*)0x7fff001fecc6 = t1069;
    *(uint8_t*)0x7fff001fecc5 = t1070;
    *(uint8_t*)0x7fff001fecc4 = t1071;
    *(uint8_t*)0x7fff001fecc3 = t1072;
    *(uint8_t*)0x7fff001fecc2 = t1073;
    *(uint8_t*)0x7fff001fecc1 = t1074;
    *(uint64_t*)0x7fff001fecc0 = v23297;

    // 0x141783742: mov edx, r15d
    *(bytes<0>*)<sym> = t1022;

    // 0x14178374e: mov ecx, edx
    *(bytes<0>*)<sym> = t1075;

    // 0x141783753: mov ecx, esi
    *(bytes<0>*)<sym> = t1076;

    // 0x141783768: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v22397;

    // 0x141783780: mov ecx, edx
    *(bytes<0>*)<sym> = t1075;

    // 0x141783785: mov ecx, esi
    *(bytes<0>*)<sym> = t1077;

    // 0x1417837ac: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xff;
    *(uint8_t*)0x7fff001fed56 = 0xff;
    *(uint8_t*)0x7fff001fed55 = 0xff;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0xff;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v23476;

    // 0x1417837bd: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t1078;
    *(uint8_t*)0x7fff001fedbe = t1079;
    *(uint8_t*)0x7fff001fedbd = t1080;
    *(uint8_t*)0x7fff001fedbc = t1081;
    *(uint8_t*)0x7fff001fedbb = t1082;
    *(uint8_t*)0x7fff001fedba = t1083;
    *(uint8_t*)0x7fff001fedb9 = t1084;
    *(uint64_t*)0x7fff001fedb8 = v23505;

    // 0x1417837d9: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t1085;
    *(uint8_t*)0x7fff001fecae = t1086;
    *(uint8_t*)0x7fff001fecad = t1087;
    *(uint8_t*)0x7fff001fecac = t1088;
    *(uint8_t*)0x7fff001fecab = t1089;
    *(uint8_t*)0x7fff001fecaa = t1090;
    *(uint8_t*)0x7fff001feca9 = t1091;
    *(uint64_t*)0x7fff001feca8 = v23528;

    // 0x1417837f5: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v23570;

    // 0x141783820: mov ecx, edx
    *(bytes<0>*)<sym> = t1075;

    // 0x141783825: mov ecx, esi
    *(bytes<0>*)<sym> = t1092;

    // 0x141783847: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v23669;

    // 0x141783876: mov ecx, edx
    *(bytes<0>*)<sym> = t1075;

    // 0x14178387b: mov ecx, esi
    *(bytes<0>*)<sym> = t1093;
```
