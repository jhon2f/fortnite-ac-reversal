# Devirtualized pseudocode — chain driver_1403cabde

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cabde` |
| seed | `0x39a926b1a8dc5676` |
| insns_emulated | `4000` |
| expected_insns | `6420` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1406327e4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3515 |
| raw mem_writes | 2897 |
| stmts after lifting | 6412 |
| constant-only writes before fold | 4267 |
| constant-only writes after fold  | 4267 |
| byte-stores coalesced | 311 |
| stmts killed by DCE | 3384 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x555c15a3e725e05b
   rcx = 0x0
   rdx = 0xfffffffffffffdc0
   r12 = 0x7fff001fee40
   r13 = 0x1
   rsp = 0x7fff001fecb8
   rip = 0x1406327e7
```

## CSE common sub-expressions

```
    t1 = (v2949 ^ v2947)
    t2 = (v2951 * v2947)
    t3 = (v2962 >> 0x3c)
    t4 = (v2971 >> 0x20)
    t5 = (v2973 >> (zext<64>(extract<7:0>(v2964)) & 0x3f))
    t6 = (v2980 ^ v2958)
    t7 = (v3010 * v2947)
    t8 = (v3023 ^ v3021)
    t9 = (v3025 * v3021)
   t10 = (v3036 >> 0x3c)
   t11 = (v3045 >> 0x20)
   t12 = (v3047 >> (zext<64>(extract<7:0>(v3038)) & 0x3f))
   t13 = (v3054 ^ v3032)
   t14 = (v3061 * v3021)
   t15 = (v3017 ^ v3068)
   t16 = (v3083 ^ v3081)
   t17 = (v3096 * v3081)
   t18 = (v3107 >> 0x3c)
   t19 = (v3116 >> 0x20)
   t20 = (v3118 >> (zext<64>(extract<7:0>(v3109)) & 0x3f))
   t21 = (v3132 ^ v3072)
   t22 = (v3125 ^ v3103)
   t23 = (v3141 * v3081)
   t24 = (v3148 ^ v3079)
   t25 = (v3172 ^ v3152)
   t26 = (v3174 | v3134)
   t27 = concat(0x0, ((v3213 == 1) ? 0x1 : 0x0))
   t28 = (v2792 ^ v3217)
   t29 = (v3219 * v3217)
   t30 = (v3230 >> 0x3c)
   t31 = (v3239 >> 0x20)
   t32 = (v3241 >> (zext<64>(extract<7:0>(v3232)) & 0x3f))
   t33 = (v3248 ^ v3226)
   t34 = (v3255 * v3217)
   t35 = (v3262 ^ v3159)
   t36 = concat(0x0, ((v3281 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3471)
   t38 = (v3529 * v2997)
   t39 = (v3542 + v3489)
   t40 = (v3521 * v3924)
   t41 = (v3916 + v3942)
   t42 = (v6325 & v6327)
   t43 = (0x209 + v6323)
   t44 = (v6336 & v6327)
   t45 = (v6323 >> 0x26)
   t46 = zext<?>(v6360)
   t47 = (v6361 << 0x26)
   t48 = (v6369 | v6338)
   t49 = (v6398 & v6394)
   t50 = (v6409 & v6394)
   t51 = (v6418 - v6420)
   t52 = (v6432 - v6376)
   t53 = (v6434 * v6442)
   t54 = (v6422 + v6444)
   t55 = (v6480 >> 0x2a)
   t56 = zext<?>(v6497)
   t57 = (v6498 << 0x2a)
   t58 = (v6506 | v6411)
   t59 = (v6524 & v6327)
   t60 = (v6520 >> 0x26)
   t61 = zext<?>(v6548)
   t62 = (v6549 << 0x26)
   t63 = (v6557 | v6526)
   t64 = (v6571 - v6564)
   t65 = (v6564 - v6513)
   t66 = (v6573 * v6442)
   t67 = (v6589 + v6581)
   t68 = (v7195 - v7187)
   t69 = (v7205 + v7197)
   t70 = (v7207 + v6444)
   t71 = (v7846 * v7848)
   t72 = (v7850 + v3481)
   t73 = (v8050 * v7848)
   t74 = (v8062 + v8058)
   t75 = (v8101 + v8093)
   t76 = (v8223 ^ v8219)
   t77 = (v8225 * v8219)
   t78 = (v8236 >> 0x3c)
   t79 = (v8245 >> 0x20)
   t80 = (v8247 >> (zext<64>(extract<7:0>(v8238)) & 0x3f))
   t81 = (v8254 ^ v8232)
   t82 = (v8272 ^ v8270)
   t83 = (v8274 * v8270)
   t84 = (v8285 >> 0x3c)
   t85 = (v8294 >> 0x20)
   t86 = (v8296 >> (zext<64>(extract<7:0>(v8287)) & 0x3f))
   t87 = (v8268 * v8219)
   t88 = (v8303 ^ v8281)
   t89 = (v8314 * v8270)
   t90 = (v8327 ^ v8325)
   t91 = (v8329 * v8325)
   t92 = (v8340 >> 0x3c)
   t93 = (v8349 >> 0x20)
   t94 = (v8351 >> (zext<64>(extract<7:0>(v8342)) & 0x3f))
   t95 = (v8358 ^ v8336)
   t96 = (v8365 * v8325)
   t97 = (v8372 ^ v8321)
   t98 = (v8383 ^ v8376)
   t99 = (v8394 ^ v8392)
  t100 = (v8396 * v8392)
  t101 = (v8407 >> 0x3c)
  t102 = (v8416 >> 0x20)
  t103 = (v8418 >> (zext<64>(extract<7:0>(v8409)) & 0x3f))
  t104 = (v8425 ^ v8403)
  t105 = (v8432 * v8392)
  t106 = (v8439 ^ v8321)
  t107 = (v8450 ^ v8443)
  t108 = (v8310 ^ v8321)
  t109 = (v8498 + v8480)
  t110 = (v8452 | v8385)
  t111 = concat(0x0, ((v8520 == 1) ? 0x1 : 0x0))
  t112 = (v8526 ^ v8524)
  t113 = (v8528 * v8524)
  t114 = (v8539 >> 0x3c)
  t115 = (v8548 >> 0x20)
  t116 = (v8550 >> (zext<64>(extract<7:0>(v8541)) & 0x3f))
  t117 = (v8557 ^ v8535)
  t118 = (v8564 * v8524)
  t119 = (v8571 ^ v8321)
  t120 = concat(0x0, ((v8590 == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v8598)
  t122 = (v8500 * v8606)
  t123 = (v8670 - v8677)
  t124 = (v8689 + v8681)
  t125 = (v8833 - v8743)
  t126 = (v9130 - v8743)
  t127 = (v9150 ^ v9148)
  t128 = (v9152 * v9148)
  t129 = (v9163 >> 0x3c)
  t130 = (v9172 >> 0x20)
  t131 = (v9174 >> (zext<64>(extract<7:0>(v9165)) & 0x3f))
  t132 = (v9188 + v9140)
  t133 = (v9181 ^ v9159)
  t134 = (v9198 * v9148)
  t135 = (v9205 ^ v3079)
  t136 = (v9209 - v8743)
  t137 = (v9312 ^ v9308)
  t138 = (v9314 * v9308)
  t139 = (v9325 >> 0x3c)
  t140 = (v9334 >> 0x20)
  t141 = (v9336 >> (zext<64>(extract<7:0>(v9327)) & 0x3f))
  t142 = (v9350 + v9300)
  t143 = (v9343 ^ v9321)
  t144 = (v9360 * v9308)
  t145 = (v9373 ^ v9371)
  t146 = (v9375 * v9371)
  t147 = (v9386 >> 0x3c)
  t148 = (v9395 >> 0x20)
  t149 = (v9397 >> (zext<64>(extract<7:0>(v9388)) & 0x3f))
  t150 = (v9404 ^ v9382)
  t151 = (v9411 * v9371)
  t152 = (v9418 ^ v9367)
  t153 = concat(0x0, ((v9468 == 1) ? 0x1 : 0x0))
  t154 = (v9474 ^ v9472)
  t155 = (v9476 * v9472)
  t156 = (v9487 >> 0x3c)
  t157 = (v9496 >> 0x20)
  t158 = (v9498 >> (zext<64>(extract<7:0>(v9489)) & 0x3f))
  t159 = (v9505 ^ v9483)
  t160 = (v9519 * v9472)
  t161 = (v9526 ^ v9367)
  t162 = concat(0x0, ((v9552 == 1) ? 0x1 : 0x0))
  t163 = (v9558 ^ v9556)
  t164 = (v9560 * v9556)
  t165 = (v9571 >> 0x3c)
  t166 = (v9580 >> 0x20)
  t167 = (v9582 >> (zext<64>(extract<7:0>(v9573)) & 0x3f))
  t168 = (v9589 ^ v9567)
  t169 = (v9596 * v9556)
  t170 = (v9603 ^ v9367)
  t171 = concat(0x0, ((v9622 == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v9628)
  t173 = (v9310 ^ v9645)
  t174 = (v9647 * v9645)
  t175 = (v9658 >> 0x3c)
  t176 = (v9667 >> 0x20)
  t177 = (v9669 >> (zext<64>(extract<7:0>(v9660)) & 0x3f))
  t178 = (v9676 ^ v9654)
  t179 = (v9683 * v9645)
  t180 = (v9690 ^ v9367)
  t181 = (v9712 - v8743)
  t182 = (v9754 + v9746)
  t183 = (v8743 + v3283)
  t184 = (v9796 + v9788)
  t185 = (v9842 * v9844)
  t186 = (v9850 * v9844)
  t187 = (v9858 * v9856)
  t188 = (v9860 + v9846)
  t189 = (v9852 * v9840)
  t190 = (v9876 * v9844)
  t191 = (v9844 * v9856)
  t192 = (v9878 + v9872)
  t193 = (v9882 + v9872)
  t194 = (v10121 - v10128)
  t195 = (v10130 + v10138)
  t196 = (v10177 - v10181)
  t197 = (v10191 + v10183)
  t198 = (v10223 ^ v10221)
  t199 = (v10225 * v10221)
  t200 = (v10236 >> 0x3c)
  t201 = (v10245 >> 0x20)
  t202 = (v10247 >> (zext<64>(extract<7:0>(v10238)) & 0x3f))
  t203 = (v10213 + v10138)
  t204 = (v10271 ^ v10269)
  t205 = (v10273 * v10269)
  t206 = (v10284 >> 0x3c)
  t207 = (v10293 >> 0x20)
  t208 = (v10295 >> (zext<64>(extract<7:0>(v10286)) & 0x3f))
  t209 = (v10254 ^ v10232)
  t210 = (v10309 * v10221)
  t211 = (v10302 ^ v10280)
  t212 = (v10320 * v10269)
  t213 = (v10327 ^ v10316)
  t214 = (v10338 ^ v10331)
  t215 = (v10340 * v10347)
  t216 = (v10349 - v10181)
  t217 = (v10385 + v10377)
  t218 = (v10475 * v10468)
  t219 = (v10481 + v10477)
  t220 = (v10483 * v3309)
  t221 = -(v10571)
  t222 = concat(extract<63:8>(v10331), 0x0)
  t223 = concat(extract<63:8>(v17271), 0x0)
  t224 = (v17733 + v10619)
  t225 = (v17745 * v17747)
  t226 = (v17753 * v17747)
  t227 = (v17759 * v17747)
  t228 = (v18169 * v18151)
  t229 = (v18163 * v18151)
  t230 = (v18237 * v18151)
  t231 = -(v18713)
  t232 = (v18699 * v18713)
  t233 = (v18695 - v18735)
  t234 = -(v18735)
  t235 = (v18689 - v18735)
  t236 = (v18934 + v8480)
  t237 = (v18936 * v18944)
  t238 = (v18952 - v18946)
  t239 = (v18974 - v18966)
  t240 = (v18984 + v18976)
  t241 = (v18950 - v18966)
  t242 = (v19018 - v18966)
  t243 = (v19046 + v19044)
  t244 = (v19060 - v18966)
  t245 = (v19096 + v19094)
  t246 = (v18966 + v3283)
  t247 = (v19142 + v19134)
  t248 = (v19171 * v18944)
  t249 = (v19177 * v18944)
  t250 = (v19183 + v19179)
  t251 = (v19197 + v19205)
  t252 = (v19213 + v19221)
  t253 = (v19205 + v19229)
  t254 = (v19221 + v19249)
  t255 = (v19277 + v19269)
  t256 = (v19173 + v3335)
  t257 = (v19339 + v9821)
  t258 = (v19355 + v19347)
  t259 = (v19417 ^ v19415)
  t260 = (v19428 - v19419)
  t261 = (v19455 + v19447)
  t262 = concat(0x0, (((~(v19476) & ~(v19480)) == 1) ? 0x1 : 0x0))
  t263 = concat(0x0, (((~(v19510) & ~(v19514)) == 1) ? 0x1 : 0x0))
  t264 = concat(0x0, ((v19540 == 1) ? 0x1 : 0x0))
  t265 = (v19546 | v19484)
  t266 = (v19457 * v19559)
  t267 = (v19419 + v19413)
  t268 = (v19583 + v19568)
  t269 = (v19767 ^ v19415)
  t270 = (v19769 + v19748)
  t271 = (v19784 + v19776)
  t272 = (v20202 * v19559)
  t273 = (v20246 ^ v19415)
  t274 = (v19714 - v20177)
  t275 = (v20255 + v20248)
  t276 = (v20271 + v20263)
  t277 = (v20273 * v19566)
  t278 = (v20318 ^ v19415)
  t279 = (v20320 + v19748)
  t280 = (v20335 + v20327)
  t281 = (v20345 ^ v19415)
  t282 = (v20362 - v20347)
  t283 = (v20372 + v20364)
  t284 = (v20386 * v20394)
  t285 = (v20400 ^ v19415)
  t286 = (v20402 - v20347)
  t287 = (v20409 - v20396)
  t288 = (v20425 + v20417)
  t289 = (v20347 + v19413)
  t290 = (v20435 + v20396)
  t291 = (v20427 * v19566)
  t292 = (v20443 + v20451)
  t293 = (v20652 ^ v19415)
  t294 = (v20661 - v20654)
  t295 = (v20354 + v20663)
  t296 = (v20663 + v19428)
  t297 = (v20654 + v19413)
  t298 = (v20785 - v20801)
  t299 = (v20793 + v20801)
  t300 = (v20816 * v20394)
  t301 = (v20824 + v20832)
  t302 = (v20844 ^ v19415)
  t303 = (v20846 + v19748)
  t304 = (v20861 + v20853)
  t305 = (v20894 * v19559)
  t306 = (v20917 ^ v19415)
  t307 = (v20941 + v20919)
  t308 = (v21008 ^ v21004)
  t309 = (v21010 * v21004)
  t310 = (v21021 >> 0x3c)
  t311 = (v21030 >> 0x20)
  t312 = (v21032 >> (zext<64>(extract<7:0>(v21023)) & 0x3f))
  t313 = (v21039 ^ v21017)
  t314 = (v21068 * v21004)
  t315 = (v21081 ^ v21079)
  t316 = (v21083 * v21079)
  t317 = (v21094 >> 0x3c)
  t318 = (v21103 >> 0x20)
  t319 = (v21105 >> (zext<64>(extract<7:0>(v21096)) & 0x3f))
  t320 = (v21112 ^ v21090)
  t321 = (v21119 * v21079)
  t322 = (v21126 ^ v21075)
  t323 = (v21139 ^ v21137)
  t324 = (v21141 * v21137)
  t325 = (v21152 >> 0x3c)
  t326 = (v21161 >> 0x20)
  t327 = (v21163 >> (zext<64>(extract<7:0>(v21154)) & 0x3f))
  t328 = (v21177 ^ v21130)
  t329 = (v21170 ^ v21148)
  t330 = (v21186 * v21137)
  t331 = (v21193 ^ v21075)
  t332 = (v21204 ^ v21197)
  t333 = (v21206 | v21179)
  t334 = concat(0x0, ((v21239 == 1) ? 0x1 : 0x0))
  t335 = (v21245 ^ v21243)
  t336 = (v21247 * v21243)
  t337 = (v21258 >> 0x3c)
  t338 = (v21267 >> 0x20)
  t339 = (v21269 >> (zext<64>(extract<7:0>(v21260)) & 0x3f))
  t340 = (v21276 ^ v21254)
  t341 = (v21283 * v21243)
  t342 = (v21290 ^ v21075)
  t343 = concat(0x0, ((v21309 == 1) ? 0x1 : 0x0))
  t344 = zext<?>(v21315)
  t345 = (v21338 ^ v21336)
  t346 = (v21340 * v21336)
  t347 = (v21351 >> 0x3c)
  t348 = (v21360 >> 0x20)
  t349 = (v21362 >> (zext<64>(extract<7:0>(v21353)) & 0x3f))
  t350 = (v21369 ^ v21347)
  t351 = (v21376 * v21336)
  t352 = (v21383 ^ v21075)
  t353 = (v21405 - v21223)
  t354 = (v21415 + v21407)
  t355 = (v21417 * v21323)
  t356 = (v21433 ^ v21429)
  t357 = (v21435 * v21429)
  t358 = (v21446 >> 0x3c)
  t359 = (v21455 >> 0x20)
  t360 = (v21457 >> (zext<64>(extract<7:0>(v21448)) & 0x3f))
  t361 = (v21425 + v21223)
  t362 = (v21464 ^ v21442)
  t363 = (v21479 * v21429)
  t364 = (v21492 ^ v21490)
  t365 = (v21494 * v21490)
  t366 = (v21505 >> 0x3c)
  t367 = (v21514 >> 0x20)
  t368 = (v21516 >> (zext<64>(extract<7:0>(v21507)) & 0x3f))
  t369 = (v21523 ^ v21501)
  t370 = (v21530 * v21490)
  t371 = zext<?>(v21543)
  t372 = concat(extract<63:8>(v21544), ((((~(v19510) & ~(v19514)) == 1) ? 0x1 : 0x0) & extract<7:0>(v20926)))
  t373 = (v21553 - v21471)
  t374 = zext<?>(v21564)
  t375 = (v21555 * v21565)
  t376 = (v21486 ^ v21537)
  t377 = concat(0x0, ((v21604 == 1) ? 0x1 : 0x0))
  t378 = (v21610 ^ v21608)
  t379 = (v21612 * v21608)
  t380 = (v21623 >> 0x3c)
  t381 = (v21632 >> 0x20)
  t382 = (v21634 >> (zext<64>(extract<7:0>(v21625)) & 0x3f))
  t383 = (v21641 ^ v21619)
  t384 = (v21648 * v21608)
  t385 = zext<?>(v21659)
  t386 = (v21655 ^ v21537)
  t387 = concat(0x0, ((v21689 == 1) ? 0x1 : 0x0))
  t388 = (v21710 ^ v21708)
  t389 = (v21712 * v21708)
  t390 = (v21723 >> 0x3c)
  t391 = (v21732 >> 0x20)
  t392 = (v21734 >> (zext<64>(extract<7:0>(v21725)) & 0x3f))
  t393 = (v21741 ^ v21719)
  t394 = (v21763 * v21708)
  t395 = (v21770 ^ v21537)
  t396 = concat(0x0, ((v21789 == 1) ? 0x1 : 0x0))
  t397 = zext<?>(v21795)
  t398 = (v21807 ^ v21805)
  t399 = (v21809 * v21805)
  t400 = (v21820 >> 0x3c)
  t401 = (v21829 >> 0x20)
  t402 = (v21831 >> (zext<64>(extract<7:0>(v21822)) & 0x3f))
  t403 = zext<?>(v21845)
  t404 = (v21838 ^ v21816)
  t405 = (v21864 * v21805)
  t406 = (v21871 ^ v21537)
  t407 = (v21893 - v21471)
  t408 = (v21895 - v21578)
  t409 = (v21911 + v21903)
  t410 = (v21913 * v21846)
  t411 = (v21992 - v21471)
  t412 = (v22003 - v21578)
  t413 = (v22011 - v21999)
  t414 = (v22027 + v22019)
  t415 = (v21578 + v21999)
  t416 = (v22041 + v21471)
  t417 = (v22064 - v22056)
  t418 = concat(extract<63:8>(v22265), (extract<7:0>(v22265) & (((~(v19476) & ~(v19480)) == 1) ? 0x1 : 0x0)))
  t419 = zext<?>(v22277)
  t420 = (v22066 * v22278)
  t421 = (v22439 - v21471)
  t422 = (v22446 - v21578)
  t423 = (v22454 - v21999)
  t424 = (v22470 - v22280)
  t425 = (v22486 + v22478)
  t426 = (v21471 + v19400)
  t427 = (v22496 + v22041)
  t428 = (v22512 + v22280)
  t429 = (v22528 + v22520)
  t430 = -(v22563)
  t431 = (v22577 * v22563)
  t432 = (v22610 * v22612)
  t433 = (v22631 * v22612)
  t434 = (v22637 * v22618)
  t435 = (v22639 + v22633)
  t436 = (v22662 | v21316)
  t437 = (v22684 * v22671)
  t438 = (v22690 + v22686)
  t439 = (v22692 * v22700)
  t440 = (v22686 - v22702)
  t441 = (v22725 + v22717)
  t442 = (v22727 * v22735)
  t443 = (v22717 - v22737)
  t444 = (v22749 + v22741)
  t445 = (v22773 + v22765)
  t446 = (v22775 * v22284)
  t447 = (v22765 - v22785)
  t448 = (v22799 + v22789)
  t449 = (v22809 | v22700)
  t450 = (v22822 | v22829)
  t451 = (v22843 | v21316)
  t452 = (v22845 | v20778)
  t453 = (v22602 * v22898)
  t454 = (v22905 + v22583)
  t455 = (v22941 ^ v22943)
  t456 = concat(extract<63:8>(v22943), (extract<7:0>(v22943) ^ 0xd4))
  t457 = concat(extract<63:8>(v22943), ((extract<7:0>(v22943) ^ 0xd4) + 0xc2))
  t458 = (v22969 & 0xffffffffffffff00)
  t459 = zext<?>(v22979)
  t460 = (v22980 | v22971)
  t461 = (v22989 * v22982)
  t462 = (v22995 * v22982)
  t463 = (v22997 + v22967)
  t464 = (v23001 * v22861)
  t465 = (v23009 + v22991)
  t466 = (v23032 * v22614)
  t467 = (v23034 + v19623)
  t468 = (v23065 - v22945)
  t469 = (v23075 + v23067)
  t470 = (v23077 * v22861)
  t471 = (v23089 + v22945)
  t472 = (v23091 + v23085)
  t473 = (v23140 * v23148)
  t474 = (v22829 | v23154)
  t475 = (v23128 - v23150)
  t476 = (v23171 * v23156)
  t477 = (v23150 + v23122)
  t478 = (v23183 - v23179)
  t479 = (v23191 + v23179)
  t480 = (v23199 * v22898)
  t481 = (v23207 + v23215)
  t482 = -(v23309)
  t483 = (v23313 * v22898)
  t484 = (v23321 + v23309)
  t485 = (v23344 * v23148)
  t486 = (v23421 | v19546)
  t487 = (v23423 | v20032)
  t488 = (v23430 | v19921)
  t489 = (v23437 | v22898)
  t490 = (v23451 - v23453)
  t491 = (v23444 * v23455)
  t492 = (v23463 + v23453)
  t493 = (v23500 - v23496)
  t494 = (v23510 + v23502)
  t495 = (v23512 * v21316)
  t496 = (v23520 + v23496)
  t497 = (v23532 - v23524)
  t498 = (v23534 * v23154)
  t499 = (v23542 + v23524)
  t500 = (v23554 - v23546)
  t501 = (v23564 + v23556)
  t502 = (v23566 * v21846)
  t503 = (v23574 + v23546)
  t504 = (v23586 - v23578)
  t505 = (v23588 * v22783)
  t506 = (v23578 + v19400)
  t507 = (v23608 + v23600)
  t508 = (v23610 + v23596)
  t509 = (v23348 + v19636)
  t510 = (v23637 + v22702)
  t511 = (v23645 + v22737)
  t512 = (v23661 + v22785)
  t513 = (v23685 + v23677)
  t514 = (v23687 + v22542)
  t515 = (v23779 ^ v23777)
  t516 = concat(0x0, (((~(v23813) & ~(v23817)) == 1) ? 0x1 : 0x0))
  t517 = (v23833 - v23781)
  t518 = (v23843 + v23835)
  t519 = (v23845 * v23819)
  t520 = (v23781 + v23821)
  t521 = (v23870 + v23866)
  t522 = extract<63:56>(v2048)
  t523 = extract<55:48>(v2048)
  t524 = extract<47:40>(v2048)
  t525 = extract<39:32>(v2048)
  t526 = extract<31:24>(v2048)
  t527 = extract<23:16>(v2048)
  t528 = extract<15:8>(v2048)
  t529 = extract<63:56>(v2050)
  t530 = extract<55:48>(v2050)
  t531 = extract<47:40>(v2050)
  t532 = extract<39:32>(v2050)
  t533 = extract<31:24>(v2050)
  t534 = extract<23:16>(v2050)
  t535 = extract<15:8>(v2050)
  t536 = extract<63:56>(v2054)
  t537 = extract<55:48>(v2054)
  t538 = extract<47:40>(v2054)
  t539 = extract<39:32>(v2054)
  t540 = extract<31:24>(v2054)
  t541 = extract<23:16>(v2054)
  t542 = extract<15:8>(v2054)
  t543 = extract<63:56>(v2058)
  t544 = extract<55:48>(v2058)
  t545 = extract<47:40>(v2058)
  t546 = extract<39:32>(v2058)
  t547 = extract<31:24>(v2058)
  t548 = extract<23:16>(v2058)
  t549 = extract<15:8>(v2058)
  t550 = extract<63:56>(v2056)
  t551 = extract<55:48>(v2056)
  t552 = extract<47:40>(v2056)
  t553 = extract<39:32>(v2056)
  t554 = extract<31:24>(v2056)
  t555 = extract<23:16>(v2056)
  t556 = extract<15:8>(v2056)
  t557 = extract<63:56>(v2051)
  t558 = extract<55:48>(v2051)
  t559 = extract<47:40>(v2051)
  t560 = extract<39:32>(v2051)
  t561 = extract<31:24>(v2051)
  t562 = extract<23:16>(v2051)
  t563 = extract<15:8>(v2051)
  t564 = extract<63:56>(v2053)
  t565 = extract<55:48>(v2053)
  t566 = extract<47:40>(v2053)
  t567 = extract<39:32>(v2053)
  t568 = extract<31:24>(v2053)
  t569 = extract<23:16>(v2053)
  t570 = extract<15:8>(v2053)
  t571 = extract<63:56>(v2055)
  t572 = extract<55:48>(v2055)
  t573 = extract<47:40>(v2055)
  t574 = extract<39:32>(v2055)
  t575 = extract<31:24>(v2055)
  t576 = extract<23:16>(v2055)
  t577 = extract<15:8>(v2055)
  t578 = extract<63:56>(v2057)
  t579 = extract<55:48>(v2057)
  t580 = extract<47:40>(v2057)
  t581 = extract<39:32>(v2057)
  t582 = extract<31:24>(v2057)
  t583 = extract<23:16>(v2057)
  t584 = extract<15:8>(v2057)
  t585 = extract<63:56>(v2403)
  t586 = extract<55:48>(v2403)
  t587 = extract<47:40>(v2403)
  t588 = extract<39:32>(v2403)
  t589 = extract<31:24>(v2403)
  t590 = extract<23:16>(v2403)
  t591 = extract<15:8>(v2403)
  t592 = extract<63:56>(v2059)
  t593 = extract<55:48>(v2059)
  t594 = extract<47:40>(v2059)
  t595 = extract<39:32>(v2059)
  t596 = extract<31:24>(v2059)
  t597 = extract<23:16>(v2059)
  t598 = extract<15:8>(v2059)
  t599 = extract<63:56>(v2049)
  t600 = extract<55:48>(v2049)
  t601 = extract<47:40>(v2049)
  t602 = extract<39:32>(v2049)
  t603 = extract<31:24>(v2049)
  t604 = extract<23:16>(v2049)
  t605 = extract<15:8>(v2049)
  t606 = extract<63:56>(v2792)
  t607 = extract<55:48>(v2792)
  t608 = extract<47:40>(v2792)
  t609 = extract<39:32>(v2792)
  t610 = extract<31:24>(v2792)
  t611 = extract<23:16>(v2792)
  t612 = extract<15:8>(v2792)
  t613 = extract<63:56>(v3079)
  t614 = extract<55:48>(v3079)
  t615 = extract<47:40>(v3079)
  t616 = extract<39:32>(v3079)
  t617 = extract<31:24>(v3079)
  t618 = extract<23:16>(v3079)
  t619 = extract<15:8>(v3079)
  t620 = (v3266 - v3273)
  t621 = extract<63:56>(v3296)
  t622 = extract<55:48>(v3296)
  t623 = extract<47:40>(v3296)
  t624 = extract<39:32>(v3296)
  t625 = extract<31:24>(v3296)
  t626 = extract<23:16>(v3296)
  t627 = extract<15:8>(v3296)
  t628 = extract<63:56>(v3309)
  t629 = extract<55:48>(v3309)
  t630 = extract<47:40>(v3309)
  t631 = extract<39:32>(v3309)
  t632 = extract<31:24>(v3309)
  t633 = extract<23:16>(v3309)
  t634 = extract<15:8>(v3309)
  t635 = extract<63:56>(v3322)
  t636 = extract<55:48>(v3322)
  t637 = extract<47:40>(v3322)
  t638 = extract<39:32>(v3322)
  t639 = extract<31:24>(v3322)
  t640 = extract<23:16>(v3322)
  t641 = extract<15:8>(v3322)
  t642 = extract<63:56>(v3348)
  t643 = extract<55:48>(v3348)
  t644 = extract<47:40>(v3348)
  t645 = extract<39:32>(v3348)
  t646 = extract<31:24>(v3348)
  t647 = extract<23:16>(v3348)
  t648 = extract<15:8>(v3348)
  t649 = extract<63:56>(v3374)
  t650 = extract<55:48>(v3374)
  t651 = extract<47:40>(v3374)
  t652 = extract<39:32>(v3374)
  t653 = extract<31:24>(v3374)
  t654 = extract<23:16>(v3374)
  t655 = extract<15:8>(v3374)
  t656 = extract<63:56>(v3400)
  t657 = extract<55:48>(v3400)
  t658 = extract<47:40>(v3400)
  t659 = extract<39:32>(v3400)
  t660 = extract<31:24>(v3400)
  t661 = extract<23:16>(v3400)
  t662 = extract<15:8>(v3400)
  t663 = extract<63:56>(v3426)
  t664 = extract<55:48>(v3426)
  t665 = extract<47:40>(v3426)
  t666 = extract<39:32>(v3426)
  t667 = extract<31:24>(v3426)
  t668 = extract<23:16>(v3426)
  t669 = extract<15:8>(v3426)
  t670 = extract<63:56>(v3439)
  t671 = extract<55:48>(v3439)
  t672 = extract<47:40>(v3439)
  t673 = extract<39:32>(v3439)
  t674 = extract<31:24>(v3439)
  t675 = extract<23:16>(v3439)
  t676 = extract<15:8>(v3439)
  t677 = (extract<31:0>(v3469) & extract<31:0>(v3215))
  t678 = extract<63:56>(v3472)
  t679 = extract<55:48>(v3472)
  t680 = extract<47:40>(v3472)
  t681 = extract<39:32>(v3472)
  t682 = extract<31:24>(v3471)
  t683 = extract<23:16>(v3471)
  t684 = extract<15:8>(v3471)
  t685 = extract<63:56>(v3924)
  t686 = extract<55:48>(v3924)
  t687 = extract<47:40>(v3924)
  t688 = extract<39:32>(v3924)
  t689 = (v6338 - v6329)
  t690 = (extract<31:0>(v6345) + zext<?>(v6354))
  t691 = extract<63:56>(v6376)
  t692 = extract<55:48>(v6376)
  t693 = extract<47:40>(v6376)
  t694 = extract<39:32>(v6376)
  t695 = extract<31:24>(v6376)
  t696 = extract<23:16>(v6376)
  t697 = extract<15:8>(v6376)
  t698 = extract<63:56>(v6444)
  t699 = extract<55:48>(v6444)
  t700 = extract<47:40>(v6444)
  t701 = extract<39:32>(v6444)
  t702 = extract<31:24>(v6444)
  t703 = extract<23:16>(v6444)
  t704 = extract<15:8>(v6444)
  t705 = extract<31:0>(v6482)
  t706 = (extract<31:0>(v6533) + zext<?>(v6542))
  t707 = extract<63:56>(v8480)
  t708 = extract<55:48>(v8480)
  t709 = extract<47:40>(v8480)
  t710 = extract<39:32>(v8480)
  t711 = extract<31:24>(v8480)
  t712 = extract<23:16>(v8480)
  t713 = extract<15:8>(v8480)
  t714 = (v8575 - v8582)
  t715 = (extract<31:0>(v8596) & extract<31:0>(v8522))
  t716 = extract<63:56>(v8599)
  t717 = extract<55:48>(v8599)
  t718 = extract<47:40>(v8599)
  t719 = extract<39:32>(v8599)
  t720 = extract<31:24>(v8598)
  t721 = extract<23:16>(v8598)
  t722 = extract<15:8>(v8598)
  t723 = extract<63:56>(v9209)
  t724 = extract<55:48>(v9209)
  t725 = extract<47:40>(v9209)
  t726 = extract<39:32>(v9209)
  t727 = extract<31:24>(v9209)
  t728 = extract<23:16>(v9209)
  t729 = extract<15:8>(v9209)
  t730 = (v9446 - v9453)
  t731 = (v9530 - v9537)
  t732 = (v9607 - v9614)
  t733 = (extract<31:0>(v9626) & extract<31:0>(v9554))
  t734 = extract<63:56>(v9694)
  t735 = extract<55:48>(v9694)
  t736 = extract<47:40>(v9694)
  t737 = extract<39:32>(v9694)
  t738 = extract<31:24>(v9694)
  t739 = extract<23:16>(v9694)
  t740 = extract<15:8>(v9694)
  t741 = extract<63:56>(v9821)
  t742 = extract<55:48>(v9821)
  t743 = extract<47:40>(v9821)
  t744 = extract<39:32>(v9821)
  t745 = extract<31:24>(v9821)
  t746 = extract<23:16>(v9821)
  t747 = extract<15:8>(v9821)
  t748 = extract<63:56>(v10027)
  t749 = extract<55:48>(v10027)
  t750 = extract<47:40>(v10027)
  t751 = extract<39:32>(v10027)
  t752 = extract<31:24>(v10027)
  t753 = extract<23:16>(v10027)
  t754 = extract<15:8>(v10027)
  t755 = extract<63:56>(v10435)
  t756 = extract<55:48>(v10435)
  t757 = extract<47:40>(v10435)
  t758 = extract<39:32>(v10435)
  t759 = extract<31:24>(v10435)
  t760 = extract<23:16>(v10435)
  t761 = extract<15:8>(v10435)
  t762 = extract<63:56>(v10491)
  t763 = extract<55:48>(v10491)
  t764 = extract<47:40>(v10491)
  t765 = extract<39:32>(v10491)
  t766 = extract<31:24>(v10491)
  t767 = extract<23:16>(v10491)
  t768 = extract<15:8>(v10491)
  t769 = extract<63:56>(v10600)
  t770 = extract<55:48>(v10600)
  t771 = extract<47:40>(v10600)
  t772 = extract<39:32>(v10600)
  t773 = extract<31:24>(v10600)
  t774 = extract<23:16>(v10600)
  t775 = extract<15:8>(v10600)
  t776 = extract<63:56>(v10619)
  t777 = extract<55:48>(v10619)
  t778 = extract<47:40>(v10619)
  t779 = extract<39:32>(v10619)
  t780 = extract<31:24>(v10619)
  t781 = extract<23:16>(v10619)
  t782 = extract<15:8>(v10619)
  t783 = extract<63:56>(v17232)
  t784 = extract<55:48>(v17232)
  t785 = extract<47:40>(v17232)
  t786 = extract<39:32>(v17232)
  t787 = extract<31:24>(v17232)
  t788 = extract<23:16>(v17232)
  t789 = extract<15:8>(v17232)
  t790 = extract<63:56>(v17245)
  t791 = extract<55:48>(v17245)
  t792 = extract<47:40>(v17245)
  t793 = extract<39:32>(v17245)
  t794 = extract<31:24>(v17245)
  t795 = extract<23:16>(v17245)
  t796 = extract<15:8>(v17245)
  t797 = extract<63:56>(v17258)
  t798 = extract<55:48>(v17258)
  t799 = extract<47:40>(v17258)
  t800 = extract<39:32>(v17258)
  t801 = extract<31:24>(v17258)
  t802 = extract<23:16>(v17258)
  t803 = extract<15:8>(v17258)
  t804 = extract<63:56>(v17271)
  t805 = extract<55:48>(v17271)
  t806 = extract<47:40>(v17271)
  t807 = extract<39:32>(v17271)
  t808 = extract<31:24>(v17271)
  t809 = extract<23:16>(v17271)
  t810 = extract<15:8>(v17271)
  t811 = extract<63:56>(v17871)
  t812 = extract<55:48>(v17871)
  t813 = extract<47:40>(v17871)
  t814 = extract<39:32>(v17871)
  t815 = extract<31:24>(v17871)
  t816 = extract<23:16>(v17871)
  t817 = extract<15:8>(v17871)
  t818 = extract<63:56>(v18301)
  t819 = extract<55:48>(v18301)
  t820 = extract<47:40>(v18301)
  t821 = extract<39:32>(v18301)
  t822 = extract<31:24>(v18301)
  t823 = extract<23:16>(v18301)
  t824 = extract<15:8>(v18301)
  t825 = extract<63:56>(v18915)
  t826 = extract<55:48>(v18915)
  t827 = extract<47:40>(v18915)
  t828 = extract<39:32>(v18915)
  t829 = extract<31:24>(v18915)
  t830 = extract<23:16>(v18915)
  t831 = extract<15:8>(v18915)
  t832 = extract<63:56>(v19152)
  t833 = extract<55:48>(v19152)
  t834 = extract<47:40>(v19152)
  t835 = extract<39:32>(v19152)
  t836 = extract<31:24>(v19152)
  t837 = extract<23:16>(v19152)
  t838 = extract<15:8>(v19152)
  t839 = extract<63:56>(v19373)
  t840 = extract<55:48>(v19373)
  t841 = extract<47:40>(v19373)
  t842 = extract<39:32>(v19373)
  t843 = extract<31:24>(v19373)
  t844 = extract<23:16>(v19373)
  t845 = extract<15:8>(v19373)
  t846 = extract<63:56>(v19400)
  t847 = extract<55:48>(v19400)
  t848 = extract<47:40>(v19400)
  t849 = extract<39:32>(v19400)
  t850 = extract<31:24>(v19400)
  t851 = extract<23:16>(v19400)
  t852 = extract<15:8>(v19400)
  t853 = (v19415 - v19465)
  t854 = extract<63:56>(v19486)
  t855 = extract<55:48>(v19486)
  t856 = extract<47:40>(v19486)
  t857 = extract<39:32>(v19486)
  t858 = extract<31:24>(v19486)
  t859 = extract<23:16>(v19486)
  t860 = extract<15:8>(v19486)
  t861 = (v19415 - v19499)
  t862 = (v19415 - v19529)
  t863 = extract<63:56>(v19559)
  t864 = extract<55:48>(v19559)
  t865 = extract<47:40>(v19559)
  t866 = extract<39:32>(v19559)
  t867 = extract<31:24>(v19559)
  t868 = extract<23:16>(v19559)
  t869 = extract<15:8>(v19559)
  t870 = extract<63:56>(v19610)
  t871 = extract<55:48>(v19610)
  t872 = extract<47:40>(v19610)
  t873 = extract<39:32>(v19610)
  t874 = extract<31:24>(v19610)
  t875 = extract<23:16>(v19610)
  t876 = extract<15:8>(v19610)
  t877 = extract<63:56>(v19623)
  t878 = extract<55:48>(v19623)
  t879 = extract<47:40>(v19623)
  t880 = extract<39:32>(v19623)
  t881 = extract<31:24>(v19623)
  t882 = extract<23:16>(v19623)
  t883 = extract<15:8>(v19623)
  t884 = extract<63:56>(v19649)
  t885 = extract<55:48>(v19649)
  t886 = extract<47:40>(v19649)
  t887 = extract<39:32>(v19649)
  t888 = extract<31:24>(v19649)
  t889 = extract<23:16>(v19649)
  t890 = extract<15:8>(v19649)
  t891 = extract<63:56>(v19688)
  t892 = extract<55:48>(v19688)
  t893 = extract<47:40>(v19688)
  t894 = extract<39:32>(v19688)
  t895 = extract<31:24>(v19688)
  t896 = extract<23:16>(v19688)
  t897 = extract<15:8>(v19688)
  t898 = extract<63:56>(v19714)
  t899 = extract<55:48>(v19714)
  t900 = extract<47:40>(v19714)
  t901 = extract<39:32>(v19714)
  t902 = extract<31:24>(v19714)
  t903 = extract<23:16>(v19714)
  t904 = extract<15:8>(v19714)
  t905 = extract<63:56>(v19727)
  t906 = extract<55:48>(v19727)
  t907 = extract<47:40>(v19727)
  t908 = extract<39:32>(v19727)
  t909 = extract<31:24>(v19727)
  t910 = extract<23:16>(v19727)
  t911 = extract<15:8>(v19727)
  t912 = extract<63:56>(v20902)
  t913 = extract<55:48>(v20902)
  t914 = extract<47:40>(v20902)
  t915 = extract<39:32>(v20902)
  t916 = extract<31:24>(v20902)
  t917 = extract<23:16>(v20902)
  t918 = extract<15:8>(v20902)
  t919 = extract<63:56>(v19415)
  t920 = extract<55:48>(v19415)
  t921 = extract<47:40>(v19415)
  t922 = extract<39:32>(v19415)
  t923 = extract<31:24>(v19415)
  t924 = extract<23:16>(v19415)
  t925 = extract<15:8>(v19415)
  t926 = (v21294 - v21301)
  t927 = (extract<31:0>(v21313) & extract<31:0>(v21241))
  t928 = extract<63:56>(v21316)
  t929 = extract<55:48>(v21316)
  t930 = extract<47:40>(v21316)
  t931 = extract<39:32>(v21316)
  t932 = extract<31:24>(v21315)
  t933 = extract<23:16>(v21315)
  t934 = extract<15:8>(v21315)
  t935 = extract<63:56>(v21387)
  t936 = extract<55:48>(v21387)
  t937 = extract<47:40>(v21387)
  t938 = extract<39:32>(v21387)
  t939 = extract<31:24>(v21387)
  t940 = extract<23:16>(v21387)
  t941 = extract<15:8>(v21387)
  t942 = extract<31:0>(v21541)
  t943 = ((((~(v19510) & ~(v19514)) == 1) ? 0x1 : 0x0) & extract<7:0>(v20926))
  t944 = zext<?>(v21563)
  t945 = extract<63:56>(v21565)
  t946 = extract<55:48>(v21565)
  t947 = extract<47:40>(v21565)
  t948 = extract<39:32>(v21565)
  t949 = extract<31:24>(v21564)
  t950 = extract<23:16>(v21564)
  t951 = extract<15:8>(v21564)
  t952 = (v21582 - v21589)
  t953 = (extract<31:0>(v21606) & extract<31:0>(v21541))
  t954 = (v21667 - v21674)
  t955 = extract<63:56>(v20949)
  t956 = extract<55:48>(v20949)
  t957 = extract<47:40>(v20949)
  t958 = extract<39:32>(v20949)
  t959 = extract<31:24>(v20949)
  t960 = extract<23:16>(v20949)
  t961 = extract<15:8>(v20949)
  t962 = (v21774 - v21781)
  t963 = (extract<31:0>(v21793) & extract<31:0>(v21706))
  t964 = (v21795 & v21659)
  t965 = extract<63:56>(v21846)
  t966 = extract<55:48>(v21846)
  t967 = extract<47:40>(v21846)
  t968 = extract<39:32>(v21846)
  t969 = extract<31:24>(v21845)
  t970 = extract<23:16>(v21845)
  t971 = extract<15:8>(v21845)
  t972 = extract<63:56>(v21875)
  t973 = extract<55:48>(v21875)
  t974 = extract<47:40>(v21875)
  t975 = extract<39:32>(v21875)
  t976 = extract<31:24>(v21875)
  t977 = extract<23:16>(v21875)
  t978 = extract<15:8>(v21875)
  t979 = extract<63:56>(v22041)
  t980 = extract<55:48>(v22041)
  t981 = extract<47:40>(v22041)
  t982 = extract<39:32>(v22041)
  t983 = extract<31:24>(v22041)
  t984 = extract<23:16>(v22041)
  t985 = extract<15:8>(v22041)
  t986 = (extract<7:0>(v22265) & (((~(v19476) & ~(v19480)) == 1) ? 0x1 : 0x0))
  t987 = zext<?>(v22276)
  t988 = extract<63:56>(v22542)
  t989 = extract<55:48>(v22542)
  t990 = extract<47:40>(v22542)
  t991 = extract<39:32>(v22542)
  t992 = extract<31:24>(v22542)
  t993 = extract<23:16>(v22542)
  t994 = extract<15:8>(v22542)
  t995 = extract<63:56>(v22583)
  t996 = extract<55:48>(v22583)
  t997 = extract<47:40>(v22583)
  t998 = extract<39:32>(v22583)
  t999 = extract<31:24>(v22583)
  t1000 = extract<23:16>(v22583)
  t1001 = extract<15:8>(v22583)
  t1002 = extract<63:56>(v22614)
  t1003 = extract<55:48>(v22614)
  t1004 = extract<47:40>(v22614)
  t1005 = extract<39:32>(v22614)
  t1006 = extract<31:24>(v22614)
  t1007 = extract<23:16>(v22614)
  t1008 = extract<15:8>(v22614)
  t1009 = extract<63:56>(v22643)
  t1010 = extract<55:48>(v22643)
  t1011 = extract<47:40>(v22643)
  t1012 = extract<39:32>(v22643)
  t1013 = extract<31:24>(v22643)
  t1014 = extract<23:16>(v22643)
  t1015 = extract<15:8>(v22643)
  t1016 = extract<63:56>(v22664)
  t1017 = extract<55:48>(v22664)
  t1018 = extract<47:40>(v22664)
  t1019 = extract<39:32>(v22664)
  t1020 = extract<31:24>(v22664)
  t1021 = extract<23:16>(v22664)
  t1022 = extract<15:8>(v22664)
  t1023 = extract<63:56>(v22702)
  t1024 = extract<55:48>(v22702)
  t1025 = extract<47:40>(v22702)
  t1026 = extract<39:32>(v22702)
  t1027 = extract<31:24>(v22702)
  t1028 = extract<23:16>(v22702)
  t1029 = extract<15:8>(v22702)
  t1030 = extract<63:56>(v22783)
  t1031 = extract<55:48>(v22783)
  t1032 = extract<47:40>(v22783)
  t1033 = extract<39:32>(v22783)
  t1034 = extract<31:24>(v22277)
  t1035 = extract<23:16>(v22277)
  t1036 = extract<15:8>(v22277)
  t1037 = extract<63:56>(v22917)
  t1038 = extract<55:48>(v22917)
  t1039 = extract<47:40>(v22917)
  t1040 = extract<39:32>(v22917)
  t1041 = extract<31:24>(v22917)
  t1042 = extract<23:16>(v22917)
  t1043 = extract<15:8>(v22917)
  t1044 = extract<63:56>(v22909)
  t1045 = extract<55:48>(v22909)
  t1046 = extract<47:40>(v22909)
  t1047 = extract<39:32>(v22909)
  t1048 = extract<31:24>(v22909)
  t1049 = extract<23:16>(v22909)
  t1050 = extract<15:8>(v22909)
  t1051 = ((extract<7:0>(v22943) ^ 0xd4) + 0xc2)
  t1052 = zext<?>(v22978)
  t1053 = extract<63:56>(v23013)
  t1054 = extract<55:48>(v23013)
  t1055 = extract<47:40>(v23013)
  t1056 = extract<39:32>(v23013)
  t1057 = extract<31:24>(v23013)
  t1058 = extract<23:16>(v23013)
  t1059 = extract<15:8>(v23013)
  t1060 = extract<63:56>(v23046)
  t1061 = extract<55:48>(v23046)
  t1062 = extract<47:40>(v23046)
  t1063 = extract<39:32>(v23046)
  t1064 = extract<31:24>(v23046)
  t1065 = extract<23:16>(v23046)
  t1066 = extract<15:8>(v23046)
  t1067 = extract<63:56>(v23099)
  t1068 = extract<55:48>(v23099)
  t1069 = extract<47:40>(v23099)
  t1070 = extract<39:32>(v23099)
  t1071 = extract<31:24>(v23099)
  t1072 = extract<23:16>(v23099)
  t1073 = extract<15:8>(v23099)
  t1074 = extract<63:56>(v23219)
  t1075 = extract<55:48>(v23219)
  t1076 = extract<47:40>(v23219)
  t1077 = extract<39:32>(v23219)
  t1078 = extract<31:24>(v23219)
  t1079 = extract<23:16>(v23219)
  t1080 = extract<15:8>(v23219)
  t1081 = extract<63:56>(v23325)
  t1082 = extract<55:48>(v23325)
  t1083 = extract<47:40>(v23325)
  t1084 = extract<39:32>(v23325)
  t1085 = extract<31:24>(v23325)
  t1086 = extract<23:16>(v23325)
  t1087 = extract<15:8>(v23325)
  t1088 = extract<63:56>(v23467)
  t1089 = extract<55:48>(v23467)
  t1090 = extract<47:40>(v23467)
  t1091 = extract<39:32>(v23467)
  t1092 = extract<31:24>(v23467)
  t1093 = extract<23:16>(v23467)
  t1094 = extract<15:8>(v23467)
  t1095 = extract<63:56>(v23618)
  t1096 = extract<55:48>(v23618)
  t1097 = extract<47:40>(v23618)
  t1098 = extract<39:32>(v23618)
  t1099 = extract<31:24>(v23618)
  t1100 = extract<23:16>(v23618)
  t1101 = extract<15:8>(v23618)
  t1102 = extract<63:56>(v23711)
  t1103 = extract<55:48>(v23711)
  t1104 = extract<47:40>(v23711)
  t1105 = extract<39:32>(v23711)
  t1106 = extract<31:24>(v23711)
  t1107 = extract<23:16>(v23711)
  t1108 = extract<15:8>(v23711)
  t1109 = extract<63:56>(v23738)
  t1110 = extract<55:48>(v23738)
  t1111 = extract<47:40>(v23738)
  t1112 = extract<39:32>(v23738)
  t1113 = extract<31:24>(v23738)
  t1114 = extract<23:16>(v23738)
  t1115 = extract<15:8>(v23738)
  t1116 = extract<63:56>(v23751)
  t1117 = extract<55:48>(v23751)
  t1118 = extract<47:40>(v23751)
  t1119 = extract<39:32>(v23751)
  t1120 = extract<31:24>(v23751)
  t1121 = extract<23:16>(v23751)
  t1122 = extract<15:8>(v23751)
  t1123 = extract<63:56>(v23764)
  t1124 = extract<55:48>(v23764)
  t1125 = extract<47:40>(v23764)
  t1126 = extract<39:32>(v23764)
  t1127 = extract<31:24>(v23764)
  t1128 = extract<23:16>(v23764)
  t1129 = extract<15:8>(v23764)
  t1130 = (v23777 - v23788)
  t1131 = ((v23792 == 1) ? 0x1 : 0x0)
  t1132 = (v23777 - v23802)
  t1133 = extract<63:56>(v23853)
  t1134 = extract<55:48>(v23853)
  t1135 = extract<47:40>(v23853)
  t1136 = extract<39:32>(v23853)
  t1137 = extract<31:24>(v23853)
  t1138 = extract<23:16>(v23853)
  t1139 = extract<15:8>(v23853)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ada144: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1406ecf2c: mov rbp, rsp
    rbp = v2770;

    // 0x1406ecf36: mov r13, qword ptr [r12 + 0x30]
    r13 = v2050;

    // 0x1406ecf3b: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x1406ecf43: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1406ecf94: add rdx, rcx
    rdx = v2880;

    // 0x1406ecfb2: mov rdi, r14
    rdi = v2907;

    // 0x1406ecfc9: mov r9, r13
    r9 = v2792;

    // 0x1406ecfcc: xor r9, r8
    r9 = t1;

    // 0x1406ecfcf: imul r9, r8
    r9 = t2;

    // 0x1406ecfd3: mov rcx, r9
    rcx = v2958;

    // 0x1406ecfd6: shr rcx, 0x3c
    rcx = t3;

    // 0x1406ecfda: mov rax, r9
    rax = v2958;

    // 0x1406ecfdd: shr rax, 0x20
    rax = t4;

    // 0x1406ecfe1: shr rax, cl
    rax = t5;

    // 0x1406ecff1: mov r15, rcx
    r15 = v2989;

    // 0x1406ecff8: xor rax, r9
    rax = t6;

    // 0x1406ecffb: imul rax, r8
    rax = t7;

    // 0x1406ed009: mov r8, r13
    r8 = v2792;

    // 0x1406ed00c: xor r8, rdi
    r8 = t8;

    // 0x1406ed00f: imul r8, rdi
    r8 = t9;

    // 0x1406ed013: mov rcx, r8
    rcx = v3032;

    // 0x1406ed016: shr rcx, 0x3c
    rcx = t10;

    // 0x1406ed01a: mov r9, r8
    r9 = v3032;

    // 0x1406ed01d: shr r9, 0x20
    r9 = t11;

    // 0x1406ed021: shr r9, cl
    r9 = t12;

    // 0x1406ed024: xor r9, r8
    r9 = t13;

    // 0x1406ed027: imul r9, rdi
    r9 = t14;

    // 0x1406ed02b: xor rax, r9
    rax = t15;

    // 0x1406ed02e: mov r10, r9
    r10 = v3068;

    // 0x1406ed03b: mov r8, r13
    r8 = v2792;

    // 0x1406ed042: xor r8, rdi
    r8 = t16;

    // 0x1406ed045: imul r8, rdi
    r8 = t17;

    // 0x1406ed049: mov rcx, r8
    rcx = v3103;

    // 0x1406ed04c: shr rcx, 0x3c
    rcx = t18;

    // 0x1406ed050: mov r9, r8
    r9 = v3103;

    // 0x1406ed053: shr r9, 0x20
    r9 = t19;

    // 0x1406ed057: shr r9, cl
    r9 = t20;

    // 0x1406ed064: xor rcx, rax
    rcx = t21;

    // 0x1406ed067: xor r9, r8
    r9 = t22;

    // 0x1406ed06a: imul r9, rdi
    r9 = t23;

    // 0x1406ed06e: xor r9, r10
    r9 = t24;

    // 0x1406ed071: mov r11, r10
    r11 = v3079;

    // 0x1406ed085: xor r8, r9
    r8 = t25;

    // 0x1406ed088: mov rax, rbx
    rax = v2794;

    // 0x1406ed09a: or r8, rcx
    r8 = t26;

    // 0x1406ed09d: sete dil
    rdi = t27;

    // 0x1406ed0ab: xor r13, r8
    r13 = t28;

    // 0x1406ed0ae: imul r13, r8
    r13 = t29;

    // 0x1406ed0b2: mov rcx, r13
    rcx = v3226;

    // 0x1406ed0b5: shr rcx, 0x3c
    rcx = t30;

    // 0x1406ed0b9: mov r10, r13
    r10 = v3226;

    // 0x1406ed0bc: shr r10, 0x20
    r10 = t31;

    // 0x1406ed0c0: shr r10, cl
    r10 = t32;

    // 0x1406ed0c3: xor r10, r13
    r10 = t33;

    // 0x1406ed0c6: imul r10, r8
    r10 = t34;

    // 0x1406ed0ca: xor r10, r11
    r10 = t35;

    // 0x1406ed0da: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1406ed0e5: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1406ed0f1: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1406ed0fa: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1406ed106: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1406ed115: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1406ed124: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1406ed133: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1406ed151: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1406ed16f: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1406ed17e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1406ed1a8: sete r13b
    r13 = t36;

    // 0x1406ed1ac: and r13d, edi
    r13 = t37;

    // 0x1406ed1bc: mov r8, rcx
    r8 = v3481;

    // 0x1406ed1e1: mov rcx, r13
    rcx = v3472;

    // 0x1406ed1eb: imul rcx, r15
    rcx = t38;

    // 0x1406ed1ef: add rcx, r8
    rcx = t39;

    // 0x1406ed1f2: mov r14, qword ptr [rbp - 0x10]
    r14 = v2835;

    // 0x1406ed208: add rcx, r9
    rcx = v3562;

    // 0x1406ed221: mov r15, rdi
    r15 = v3596;

    // 0x1406ed22e: mov r8, r9
    r8 = v3560;

    // 0x1406ed231: mov r11, r9
    r11 = v3560;

    // 0x1406ed234: xor r8, rdi
    r8 = v3600;

    // 0x1406ed23b: mov rcx, r8
    rcx = v3613;

    // 0x1406ed242: mov r9, r8
    r9 = v3613;

    // 0x1406ed25d: mov r10, r11
    r10 = v3604;

    // 0x1406ed260: mov rbx, r11
    rbx = v3604;

    // 0x1406ed263: xor r10, r8
    r10 = v3653;

    // 0x1406ed26a: mov rcx, r10
    rcx = v3666;

    // 0x1406ed271: mov rdi, r10
    rdi = v3666;

    // 0x1406ed2a3: xor r11, r10
    r11 = v3722;

    // 0x1406ed2aa: mov rcx, r11
    rcx = v3742;

    // 0x1406ed2b1: mov r9, r11
    r9 = v3742;

    // 0x1406ed2cf: mov r11, rbx
    r11 = v3657;

    // 0x1406ed2d2: xor r11, r10
    r11 = v3789;

    // 0x1406ed2d9: mov rcx, r11
    rcx = v3800;

    // 0x1406ed2e0: mov rbx, r11
    rbx = v3800;

    // 0x1406ed333: or r15d, r13d
    r15 = t37;

    // 0x1406ed33d: imul rdx, r15
    rdx = t40;

    // 0x1406ed341: add rax, rdx
    rax = t41;

    // 0x1406ed398: mov r11, r8
    r11 = v3971;

    // 0x1406ed3a6: mov rdx, rax
    rdx = v4008;

    // 0x1406ed478: add r8, rdx
    r8 = v4412;

    // 0x1406ed593: mov rax, qword ptr [rbp - 8]
    rax = v4499;

    // 0x1406ed622: mov r14, r10
    r14 = v5109;

    // 0x1406ed63a: mov r9, qword ptr [rbp - 0x88]
    r9 = v4821;

    // 0x1406ed653: mov r10, qword ptr [rbp - 8]
    r10 = v4917;

    // 0x1406ed6ed: mov r10, qword ptr [rbp - 0x118]
    r10 = v4647;

    // 0x1406ed6f8: mov r11, qword ptr [rbp - 8]
    r11 = v4917;

    // 0x1406ed71a: mov r13, qword ptr [rbp - 0x150]
    r13 = v5035;

    // 0x1406ed725: mov rax, qword ptr [rbp - 0x148]
    rax = v5062;

    // 0x1406ed7ce: mov r15, qword ptr [rbp - 0xf8]
    r15 = v5109;

    // 0x1406ed836: mov rcx, r13
    rcx = v5657;

    // 0x1406ed940: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3426;

    // 0x1406ed947: mov rax, rsi
    rax = v6323;

    // 0x1406ed954: and rax, r10
    rax = t42;

    // 0x1406ed957: lea rcx, [rsi + 0x209]
    rcx = t43;

    // 0x1406ed95e: and rcx, r10
    rcx = t44;

    // 0x1406ed961: shr rsi, 0x26
    rsi = t45;

    // 0x1406ed968: adc esi, 0
    rsi = t46;

    // 0x1406ed96b: shl rsi, 0x26
    rsi = t47;

    // 0x1406ed96f: or rsi, rcx
    rsi = t48;

    // 0x1406ed983: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v3400;

    // 0x1406ed98a: mov rcx, rdx
    rcx = v6396;

    // 0x1406ed98d: and rcx, rax
    rcx = t49;

    // 0x1406ed990: mov r8, qword ptr [rbp - 0x198]
    r8 = v3454;

    // 0x1406ed997: lea rdi, [r8 + rdx]
    rdi = v6396;

    // 0x1406ed99b: and rdi, rax
    rdi = t50;

    // 0x1406ed99e: mov rax, rsi
    rax = v6376;

    // 0x1406ed9a8: sub rax, r14
    rax = t51;

    // 0x1406ed9b2: mov r11, r9
    r11 = v6430;

    // 0x1406ed9b5: sub r11, rsi
    r11 = t52;

    // 0x1406ed9b8: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3924;

    // 0x1406ed9bf: imul r11, rbx
    r11 = t53;

    // 0x1406ed9ca: add rax, r11
    rax = t54;

    // 0x1406ed9cd: mov r11, qword ptr [rbp - 0x10]
    r11 = v2835;

    // 0x1406ed9d9: mov rsi, rdx
    rsi = v6396;

    // 0x1406ed9dc: shr rsi, 0x2a
    rsi = t55;

    // 0x1406ed9e3: adc esi, r8d
    rsi = t56;

    // 0x1406ed9e6: shl rsi, 0x2a
    rsi = t57;

    // 0x1406ed9ea: or rsi, rdi
    rsi = t58;

    // 0x1406ed9ed: mov r8, qword ptr [rbp - 0x20]
    r8 = v2792;

    // 0x1406ed9f1: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3604;

    // 0x1406ed9f8: lea rcx, [rdx + r8]
    rcx = v6520;

    // 0x1406ed9fc: and rcx, r10
    rcx = t59;

    // 0x1406ed9ff: shr r8, 0x26
    r8 = t60;

    // 0x1406eda06: adc r8d, 0
    r8 = t61;

    // 0x1406eda0a: shl r8, 0x26
    r8 = t62;

    // 0x1406eda0e: or r8, rcx
    r8 = t63;

    // 0x1406eda11: mov rdi, r9
    rdi = v6430;

    // 0x1406eda14: sub rdi, r8
    rdi = t64;

    // 0x1406eda17: sub r8, rsi
    r8 = t65;

    // 0x1406eda1a: imul rdi, rbx
    rdi = t66;

    // 0x1406eda1e: add rdi, r8
    rdi = t67;

    // 0x1406eda21: mov rcx, rdx
    rcx = v6522;

    // 0x1406eda35: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2796;

    // 0x1406eda66: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3954;

    // 0x1406edb26: mov rdx, qword ptr [rbp - 0x118]
    rdx = v6776;

    // 0x1406edb73: mov r13, qword ptr [rbp - 0x10]
    r13 = v2835;

    // 0x1406edb8b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2796;

    // 0x1406edb92: mov r15, qword ptr [rbp - 0x78]
    r15 = v2794;

    // 0x1406edb99: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6376;

    // 0x1406edba0: sub rdx, rax
    rdx = t68;

    // 0x1406edbad: add rcx, rdx
    rcx = t69;

    // 0x1406edbb0: add rcx, qword ptr [rbp - 0x88]
    rcx = t70;

    // 0x1406edbbb: mov r14, r13
    r14 = v7148;

    // 0x1406edbbe: add rcx, rax
    rcx = v7187;

    // 0x1406edbf3: mov r9, rbx
    r9 = v7239;

    // 0x1406edbf6: xor r9, r8
    r9 = v7268;

    // 0x1406edbfd: mov rcx, r9
    rcx = v7279;

    // 0x1406edc04: mov rdi, r9
    rdi = v7279;

    // 0x1406edc0b: shr rdi, cl
    rdi = v7294;

    // 0x1406edc2c: mov r9, rbx
    r9 = v7239;

    // 0x1406edc2f: xor r9, r8
    r9 = v7329;

    // 0x1406edc36: mov rcx, r9
    rcx = v7340;

    // 0x1406edc3d: mov rax, r9
    rax = v7340;

    // 0x1406edc68: mov r9, rbx
    r9 = v7239;

    // 0x1406edc6b: xor r9, rdi
    r9 = v7396;

    // 0x1406edc72: mov rcx, r9
    rcx = v7407;

    // 0x1406edc79: mov r10, r9
    r10 = v7407;

    // 0x1406edcb4: mov r9, rbx
    r9 = v7239;

    // 0x1406edcb7: xor r9, r8
    r9 = v7490;

    // 0x1406edcbe: mov rcx, r9
    rcx = v7501;

    // 0x1406edcc5: mov r10, r9
    r10 = v7501;

    // 0x1406edcfe: mov rdi, r10
    rdi = v7573;

    // 0x1406edd04: mov rcx, rdi
    rcx = v7577;

    // 0x1406edd07: mov r11, rdi
    r11 = v7577;

    // 0x1406edd0a: sub rcx, rsi
    rcx = v7585;

    // 0x1406edd0d: add rsi, r12
    rsi = v7250;

    // 0x1406edd10: mov rax, r14
    rax = v7227;

    // 0x1406edd22: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3954;

    // 0x1406edd9e: mov r9, qword ptr [rbp - 0x58]
    r9 = v2989;

    // 0x1406edda2: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3924;

    // 0x1406edda9: imul r9, r14
    r9 = t71;

    // 0x1406eddad: add r9, qword ptr [rbp - 0x40]
    r9 = t72;

    // 0x1406eddb5: mov rdx, rax
    rdx = v7605;

    // 0x1406ede0f: mov r9, qword ptr [rbp - 0x28]
    r9 = v2796;

    // 0x1406ede33: mov r8, qword ptr [rbp - 0x90]
    r8 = v2907;

    // 0x1406ede4a: imul rdi, r14
    rdi = t73;

    // 0x1406ede51: add rcx, rdi
    rcx = t74;

    // 0x1406ede5f: sub rcx, rsi
    rcx = v8070;

    // 0x1406ede6c: add rdi, rcx
    rdi = t75;

    // 0x1406ede8c: mov rcx, r12
    rcx = v7250;

    // 0x1406ede8f: add rsi, r12
    rsi = v7250;

    // 0x1406ede96: add rcx, r8
    rcx = v8138;

    // 0x1406edea0: sub r11, r8
    r11 = v7587;

    // 0x1406edea3: mov r15, r11
    r15 = v8171;

    // 0x1406eded8: mov r12, qword ptr [rbp - 0x48]
    r12 = v3322;

    // 0x1406ededc: mov r9, r12
    r9 = v8221;

    // 0x1406ededf: xor r9, r8
    r9 = t76;

    // 0x1406edee2: imul r9, r8
    r9 = t77;

    // 0x1406edee6: mov rcx, r9
    rcx = v8232;

    // 0x1406edee9: shr rcx, 0x3c
    rcx = t78;

    // 0x1406edeed: mov r10, r9
    r10 = v8232;

    // 0x1406edef0: shr r10, 0x20
    r10 = t79;

    // 0x1406edef4: shr r10, cl
    r10 = t80;

    // 0x1406edef7: xor r10, r9
    r10 = t81;

    // 0x1406edefa: mov r14, r10
    r14 = v8261;

    // 0x1406edf07: mov r11, r12
    r11 = v8221;

    // 0x1406edf0a: xor r11, r10
    r11 = t82;

    // 0x1406edf0d: imul r11, r10
    r11 = t83;

    // 0x1406edf11: mov rcx, r11
    rcx = v8281;

    // 0x1406edf14: shr rcx, 0x3c
    rcx = t84;

    // 0x1406edf18: mov r9, r11
    r9 = v8281;

    // 0x1406edf1b: shr r9, 0x20
    r9 = t85;

    // 0x1406edf1f: shr r9, cl
    r9 = t86;

    // 0x1406edf22: imul r14, r8
    r14 = t87;

    // 0x1406edf26: xor r9, r11
    r9 = t88;

    // 0x1406edf29: imul r9, r10
    r9 = t89;

    // 0x1406edf37: mov r10, r12
    r10 = v8221;

    // 0x1406edf3a: xor r10, r8
    r10 = t90;

    // 0x1406edf3d: imul r10, r8
    r10 = t91;

    // 0x1406edf41: mov rcx, r10
    rcx = v8336;

    // 0x1406edf44: shr rcx, 0x3c
    rcx = t92;

    // 0x1406edf48: mov r11, r10
    r11 = v8336;

    // 0x1406edf4b: shr r11, 0x20
    r11 = t93;

    // 0x1406edf4f: shr r11, cl
    r11 = t94;

    // 0x1406edf52: xor r11, r10
    r11 = t95;

    // 0x1406edf55: imul r11, r8
    r11 = t96;

    // 0x1406edf59: xor r11, r9
    r11 = t97;

    // 0x1406edf66: xor r10, r11
    r10 = t98;

    // 0x1406edf73: mov r11, r12
    r11 = v8221;

    // 0x1406edf76: xor r11, r8
    r11 = t99;

    // 0x1406edf79: imul r11, r8
    r11 = t100;

    // 0x1406edf7d: mov rcx, r11
    rcx = v8403;

    // 0x1406edf80: shr rcx, 0x3c
    rcx = t101;

    // 0x1406edf84: mov rbx, r11
    rbx = v8403;

    // 0x1406edf87: shr rbx, 0x20
    rbx = t102;

    // 0x1406edf8b: shr rbx, cl
    rbx = t103;

    // 0x1406edf8e: xor rbx, r11
    rbx = t104;

    // 0x1406edf91: imul rbx, r8
    rbx = t105;

    // 0x1406edf95: xor rbx, r9
    rbx = t106;

    // 0x1406edfa2: xor rcx, rbx
    rcx = t107;

    // 0x1406edfa5: mov r13, rdx
    r13 = v7866;

    // 0x1406edfb7: xor r14, r9
    r14 = t108;

    // 0x1406edfcb: add r8, r14
    r8 = t109;

    // 0x1406edfd0: or rcx, r10
    rcx = t110;

    // 0x1406edfd3: sete bl
    rbx = t111;

    // 0x1406edfe0: mov r14, r12
    r14 = v8221;

    // 0x1406edfe3: xor r14, r10
    r14 = t112;

    // 0x1406edfe6: imul r14, r10
    r14 = t113;

    // 0x1406edfea: mov rcx, r14
    rcx = v8535;

    // 0x1406edfed: shr rcx, 0x3c
    rcx = t114;

    // 0x1406edff1: mov r11, r14
    r11 = v8535;

    // 0x1406edff4: shr r11, 0x20
    r11 = t115;

    // 0x1406edff8: shr r11, cl
    r11 = t116;

    // 0x1406edffb: xor r11, r14
    r11 = t117;

    // 0x1406edffe: imul r11, r10
    r11 = t118;

    // 0x1406ee002: xor r11, r9
    r11 = t119;

    // 0x1406ee01b: sete cl
    rcx = t120;

    // 0x1406ee01e: and ecx, ebx
    rcx = t121;

    // 0x1406ee020: mov rdx, rcx
    rdx = v8599;

    // 0x1406ee034: mov rax, qword ptr [rbp - 8]
    rax = v7239;

    // 0x1406ee038: xor rax, rdi
    rax = v8619;

    // 0x1406ee03f: mov rcx, rax
    rcx = v8630;

    // 0x1406ee046: mov r9, rax
    r9 = v8630;

    // 0x1406ee05e: imul r8, rdx
    r8 = t122;

    // 0x1406ee062: sub r9, r8
    r9 = t123;

    // 0x1406ee06f: add rax, r9
    rax = t124;

    // 0x1406ee084: mov rdi, rsi
    rdi = v8592;

    // 0x1406ee087: xor rdi, rdx
    rdi = v8703;

    // 0x1406ee08e: mov rcx, rdi
    rcx = v8714;

    // 0x1406ee095: mov r10, rdi
    r10 = v8714;

    // 0x1406ee09f: add rax, r8
    rax = v8677;

    // 0x1406ee0b3: mov r8, rsi
    r8 = v8592;

    // 0x1406ee0b6: xor r8, rdx
    r8 = v8762;

    // 0x1406ee0bd: mov rcx, r8
    rcx = v8773;

    // 0x1406ee0c4: mov rdi, r8
    rdi = v8773;

    // 0x1406ee0d5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2796;

    // 0x1406ee0ed: sub r9, rax
    r9 = t125;

    // 0x1406ee0f0: mov rdx, r9
    rdx = v8835;

    // 0x1406ee116: mov r10, rsi
    r10 = v8592;

    // 0x1406ee119: xor r10, r8
    r10 = v8875;

    // 0x1406ee120: mov rcx, r10
    rcx = v8886;

    // 0x1406ee127: mov r11, r10
    r11 = v8886;

    // 0x1406ee15c: mov r11, rsi
    r11 = v8592;

    // 0x1406ee15f: xor r11, r10
    r11 = v8959;

    // 0x1406ee166: mov rcx, r11
    rcx = v8970;

    // 0x1406ee16d: mov r14, r11
    r14 = v8970;

    // 0x1406ee174: shr r14, cl
    r14 = v8985;

    // 0x1406ee19f: mov r11, rsi
    r11 = v8592;

    // 0x1406ee1a2: xor r11, r10
    r11 = v9036;

    // 0x1406ee1a9: mov rcx, r11
    rcx = v9047;

    // 0x1406ee1b0: mov r14, r11
    r14 = v9047;

    // 0x1406ee1d8: mov rdi, r14
    rdi = v9112;

    // 0x1406ee1db: sub rdi, rax
    rdi = t126;

    // 0x1406ee1de: sub rdi, rdx
    rdi = v9132;

    // 0x1406ee1eb: mov r11, qword ptr [rbp - 0x20]
    r11 = v2792;

    // 0x1406ee1ef: xor r11, r10
    r11 = t127;

    // 0x1406ee1f2: imul r11, r10
    r11 = t128;

    // 0x1406ee1f6: mov rcx, r11
    rcx = v9159;

    // 0x1406ee1f9: shr rcx, 0x3c
    rcx = t129;

    // 0x1406ee1fd: mov rbx, r11
    rbx = v9159;

    // 0x1406ee200: shr rbx, 0x20
    rbx = t130;

    // 0x1406ee204: shr rbx, cl
    rbx = t131;

    // 0x1406ee211: add r8, rdi
    r8 = t132;

    // 0x1406ee214: xor rbx, r11
    rbx = t133;

    // 0x1406ee217: imul rbx, r10
    rbx = t134;

    // 0x1406ee21b: xor rbx, qword ptr [rbp - 0x108]
    rbx = t135;

    // 0x1406ee22d: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3888;

    // 0x1406ee246: sub r9, rdi
    r9 = v8835;

    // 0x1406ee24d: sub rbx, rax
    rbx = t136;

    // 0x1406ee250: sub rbx, rdx
    rbx = v9276;

    // 0x1406ee253: sub rbx, r8
    rbx = v9284;

    // 0x1406ee256: sub rbx, r9
    rbx = v9292;

    // 0x1406ee263: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3374;

    // 0x1406ee26a: mov r15, rdx
    r15 = v9310;

    // 0x1406ee26d: xor r15, r14
    r15 = t137;

    // 0x1406ee270: imul r15, r14
    r15 = t138;

    // 0x1406ee274: mov rcx, r15
    rcx = v9321;

    // 0x1406ee277: shr rcx, 0x3c
    rcx = t139;

    // 0x1406ee27b: mov r11, r15
    r11 = v9321;

    // 0x1406ee27e: shr r11, 0x20
    r11 = t140;

    // 0x1406ee282: shr r11, cl
    r11 = t141;

    // 0x1406ee28f: add r10, rbx
    r10 = t142;

    // 0x1406ee292: xor r11, r15
    r11 = t143;

    // 0x1406ee295: imul r11, r14
    r11 = t144;

    // 0x1406ee2a3: mov r14, rdx
    r14 = v9310;

    // 0x1406ee2a6: xor r14, rbx
    r14 = t145;

    // 0x1406ee2a9: imul r14, rbx
    r14 = t146;

    // 0x1406ee2ad: mov rcx, r14
    rcx = v9382;

    // 0x1406ee2b0: shr rcx, 0x3c
    rcx = t147;

    // 0x1406ee2b4: mov r15, r14
    r15 = v9382;

    // 0x1406ee2b7: shr r15, 0x20
    r15 = t148;

    // 0x1406ee2bb: shr r15, cl
    r15 = t149;

    // 0x1406ee2be: xor r15, r14
    r15 = t150;

    // 0x1406ee2c1: imul r15, rbx
    r15 = t151;

    // 0x1406ee2c5: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3472;

    // 0x1406ee2da: xor r15, r11
    r15 = t152;

    // 0x1406ee2ec: sete bl
    rbx = t153;

    // 0x1406ee2f9: mov r15, rdx
    r15 = v9310;

    // 0x1406ee2fc: xor r15, r14
    r15 = t154;

    // 0x1406ee2ff: imul r15, r14
    r15 = t155;

    // 0x1406ee303: mov rcx, r15
    rcx = v9483;

    // 0x1406ee306: shr rcx, 0x3c
    rcx = t156;

    // 0x1406ee30a: mov r12, r15
    r12 = v9483;

    // 0x1406ee30d: shr r12, 0x20
    r12 = t157;

    // 0x1406ee311: shr r12, cl
    r12 = t158;

    // 0x1406ee317: xor r12, r15
    r12 = t159;

    // 0x1406ee31a: imul r12, r14
    r12 = t160;

    // 0x1406ee31e: xor r12, r11
    r12 = t161;

    // 0x1406ee331: sete r14b
    r14 = t162;

    // 0x1406ee33f: mov r12, rdx
    r12 = v9310;

    // 0x1406ee342: xor r12, r15
    r12 = t163;

    // 0x1406ee345: imul r12, r15
    r12 = t164;

    // 0x1406ee349: mov rcx, r12
    rcx = v9567;

    // 0x1406ee34c: shr rcx, 0x3c
    rcx = t165;

    // 0x1406ee350: mov r13, r12
    r13 = v9567;

    // 0x1406ee353: shr r13, 0x20
    r13 = t166;

    // 0x1406ee357: shr r13, cl
    r13 = t167;

    // 0x1406ee35a: xor r13, r12
    r13 = t168;

    // 0x1406ee35d: imul r13, r15
    r13 = t169;

    // 0x1406ee361: xor r13, r11
    r13 = t170;

    // 0x1406ee376: sete cl
    rcx = t171;

    // 0x1406ee379: and ecx, r14d
    rcx = t172;

    // 0x1406ee37e: mov r14, rcx
    r14 = v9636;

    // 0x1406ee38b: xor rdx, rbx
    rdx = t173;

    // 0x1406ee38e: imul rdx, rbx
    rdx = t174;

    // 0x1406ee392: mov rcx, rdx
    rcx = v9654;

    // 0x1406ee395: shr rcx, 0x3c
    rcx = t175;

    // 0x1406ee399: mov r15, rdx
    r15 = v9654;

    // 0x1406ee39c: shr r15, 0x20
    r15 = t176;

    // 0x1406ee3a0: shr r15, cl
    r15 = t177;

    // 0x1406ee3a3: xor r15, rdx
    r15 = t178;

    // 0x1406ee3a6: imul r15, rbx
    r15 = t179;

    // 0x1406ee3aa: xor r15, r11
    r15 = t180;

    // 0x1406ee3b4: mov rcx, r15
    rcx = v9694;

    // 0x1406ee3b7: sub rcx, rax
    rcx = t181;

    // 0x1406ee3ba: sub rcx, qword ptr [rbp - 8]
    rcx = v9714;

    // 0x1406ee3be: sub rcx, r8
    rcx = v9722;

    // 0x1406ee3c1: sub rcx, r9
    rcx = v9730;

    // 0x1406ee3c4: sub rcx, r10
    rcx = v9738;

    // 0x1406ee3d1: add r8, rcx
    r8 = t182;

    // 0x1406ee3d4: add rax, qword ptr [rbp - 0x1a8]
    rax = t183;

    // 0x1406ee3db: add rax, rdi
    rax = v9764;

    // 0x1406ee3de: add rax, r9
    rax = v9772;

    // 0x1406ee3e1: add rax, r10
    rax = v9780;

    // 0x1406ee3ee: add rcx, rax
    rcx = t184;

    // 0x1406ee3fc: add rcx, r8
    rcx = v9798;

    // 0x1406ee414: mov rbx, qword ptr [rbp - 0x160]
    rbx = v3296;

    // 0x1406ee41b: imul r8, rbx
    r8 = t185;

    // 0x1406ee41f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8599;

    // 0x1406ee426: imul rcx, rbx
    rcx = t186;

    // 0x1406ee434: mov rax, rcx
    rax = v9852;

    // 0x1406ee437: imul rax, rdx
    rax = t187;

    // 0x1406ee43b: add rax, r8
    rax = t188;

    // 0x1406ee43e: imul rcx, rdi
    rcx = t189;

    // 0x1406ee446: imul rdi, rbx
    rdi = t190;

    // 0x1406ee44a: imul rbx, rdx
    rbx = t191;

    // 0x1406ee44e: add rdi, rcx
    rdi = t192;

    // 0x1406ee451: add rbx, rcx
    rbx = t193;

    // 0x1406ee454: add rdi, rsi
    rdi = v9886;

    // 0x1406ee45f: add rax, rdi
    rax = v9864;

    // 0x1406ee462: sub rbx, rdi
    rbx = v9894;

    // 0x1406ee465: mov r10, qword ptr [rbp - 0xd8]
    r10 = v8815;

    // 0x1406ee46c: mov r9, r10
    r9 = v9930;

    // 0x1406ee46f: or r9, r14
    r9 = v9643;

    // 0x1406ee472: or r9, qword ptr [rbp - 0x100]
    r9 = v9424;

    // 0x1406ee479: mov r13, qword ptr [rbp - 0x120]
    r13 = v9233;

    // 0x1406ee480: or r9, r13
    r9 = v9948;

    // 0x1406ee483: mov rcx, r9
    rcx = v9950;

    // 0x1406ee486: mov r12, qword ptr [rbp - 0x88]
    r12 = v9083;

    // 0x1406ee48d: or rcx, r12
    rcx = v9959;

    // 0x1406ee490: mov rdx, rcx
    rdx = v9961;

    // 0x1406ee4a4: mov r8, rsi
    r8 = v8592;

    // 0x1406ee4a7: xor r8, rdi
    r8 = v9981;

    // 0x1406ee4ae: mov rcx, r8
    rcx = v9992;

    // 0x1406ee4b5: mov r14, r8
    r14 = v9992;

    // 0x1406ee4bf: mov rcx, rbx
    rcx = v9922;

    // 0x1406ee4c6: add rcx, rax
    rcx = v9914;

    // 0x1406ee4d7: mov r8, r14
    r8 = v10053;

    // 0x1406ee4e8: xor rsi, rdi
    rsi = v10070;

    // 0x1406ee4ef: mov rcx, rsi
    rcx = v10079;

    // 0x1406ee4f6: mov r15, rsi
    r15 = v10079;

    // 0x1406ee515: mov r14, qword ptr [rbp - 0x20]
    r14 = v2792;

    // 0x1406ee519: sub rdx, r14
    rdx = t194;

    // 0x1406ee526: lea rcx, [rdx + rax]
    rcx = t195;

    // 0x1406ee52e: mov rsi, r15
    rsi = v10115;

    // 0x1406ee553: lea rdi, [rcx + r14]
    rdi = v10128;

    // 0x1406ee557: sub r10, rdi
    r10 = t196;

    // 0x1406ee564: add r8, r10
    r8 = t197;

    // 0x1406ee567: sub rdx, rcx
    rdx = v10130;

    // 0x1406ee56e: sub rdx, r8
    rdx = v10201;

    // 0x1406ee57b: mov rbx, r14
    rbx = v10128;

    // 0x1406ee57e: xor rbx, r10
    rbx = t198;

    // 0x1406ee581: imul rbx, r10
    rbx = t199;

    // 0x1406ee585: mov rcx, rbx
    rcx = v10232;

    // 0x1406ee588: shr rcx, 0x3c
    rcx = t200;

    // 0x1406ee58c: mov r11, rbx
    r11 = v10232;

    // 0x1406ee58f: shr r11, 0x20
    r11 = t201;

    // 0x1406ee593: shr r11, cl
    r11 = t202;

    // 0x1406ee596: add rdx, rax
    rdx = t203;

    // 0x1406ee5a3: mov rax, r14
    rax = v10128;

    // 0x1406ee5a6: xor rax, rsi
    rax = t204;

    // 0x1406ee5a9: imul rax, rsi
    rax = t205;

    // 0x1406ee5ad: mov rcx, rax
    rcx = v10280;

    // 0x1406ee5b0: shr rcx, 0x3c
    rcx = t206;

    // 0x1406ee5b4: mov r14, rax
    r14 = v10280;

    // 0x1406ee5b7: shr r14, 0x20
    r14 = t207;

    // 0x1406ee5bb: shr r14, cl
    r14 = t208;

    // 0x1406ee5be: xor r11, rbx
    r11 = t209;

    // 0x1406ee5c1: imul r11, r10
    r11 = t210;

    // 0x1406ee5c5: xor r14, rax
    r14 = t211;

    // 0x1406ee5c8: imul r14, rsi
    r14 = t212;

    // 0x1406ee5cc: xor r14, r11
    r14 = t213;

    // 0x1406ee5d9: xor rcx, r14
    rcx = t214;

    // 0x1406ee5e6: imul rcx, rax
    rcx = t215;

    // 0x1406ee5ea: sub rcx, rdi
    rcx = t216;

    // 0x1406ee5ed: lea rsi, [rdi + r8]
    rsi = v10181;

    // 0x1406ee5f1: sub rcx, r8
    rcx = v10353;

    // 0x1406ee5f4: mov rdi, rdx
    rdi = v10261;

    // 0x1406ee5fb: sub rcx, rdi
    rcx = v10363;

    // 0x1406ee608: add r8, rcx
    r8 = t217;

    // 0x1406ee60b: add rsi, rdi
    rsi = v10361;

    // 0x1406ee60e: sub rdx, rdi
    rdx = v10261;

    // 0x1406ee619: add rsi, r8
    rsi = v10395;

    // 0x1406ee61c: sub rdx, r8
    rdx = v10403;

    // 0x1406ee627: add rdx, rsi
    rdx = v10415;

    // 0x1406ee631: or r9, qword ptr [rbp - 0xa0]
    r9 = v8599;

    // 0x1406ee638: or r9, qword ptr [rbp - 0x98]
    r9 = v10454;

    // 0x1406ee63f: or r9, r12
    r9 = v10461;

    // 0x1406ee64c: imul rcx, r9
    rcx = t218;

    // 0x1406ee65a: add rax, rcx
    rax = t219;

    // 0x1406ee65d: imul rax, qword ptr [rbp - 0x80]
    rax = t220;

    // 0x1406ee673: mov rax, qword ptr [rbp - 0x10]
    rax = v10148;

    // 0x1406ee6a4: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v8815;

    // 0x1406ee6ab: mov r8, qword ptr [rbp - 0x188]
    r8 = v3348;

    // 0x1406ee6d9: add rdi, r8
    rdi = v10571;

    // 0x1406ee6e3: sub r9, r8
    r9 = t221;

    // 0x1406ee715: seta r14b
    r14 = t222;

    // 0x1406ee79d: mov rax, qword ptr [rbp - 0x28]
    rax = v2796;

    // 0x1406ee7ac: mov rsi, qword ptr [rbp - 0x10]
    rsi = v10148;

    // 0x1406ee7cd: mov r10, qword ptr [rbp - 8]
    r10 = v10053;

    // 0x1406ee7ee: mov r8, rdx
    r8 = v11035;

    // 0x1406ee81c: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3986;

    // 0x1406ee826: mov r14, rdi
    r14 = v11094;

    // 0x1406ee854: mov rsi, r8
    rsi = v11043;

    // 0x1406ee861: mov rsi, r10
    rsi = v11017;

    // 0x1406ee885: mov rsi, r15
    rsi = v11067;

    // 0x1406ee955: mov rax, qword ptr [rbp - 0x190]
    rax = v4071;

    // 0x1406ee975: mov rax, rdx
    rax = v11634;

    // 0x1406ee991: mov r14, rax
    r14 = v11681;

    // 0x1406eea3f: mov rax, r10
    rax = v12022;

    // 0x1406eea4f: mov rcx, r15
    rcx = v11067;

    // 0x1406eea65: add r10, rcx
    r10 = v12060;

    // 0x1406eea6c: add r10, rax
    r10 = v12040;

    // 0x1406eea6f: mov rax, qword ptr [rbp - 8]
    rax = v11190;

    // 0x1406eea7e: mov rax, qword ptr [rbp - 0x28]
    rax = v2796;

    // 0x1406eebe6: mov r11, r14
    r11 = v12656;

    // 0x1406eec5e: mov r12, qword ptr [rbp - 0x20]
    r12 = v12348;

    // 0x1406eec8a: mov rax, r12
    rax = v12914;

    // 0x1406eec91: mov r12, qword ptr [rbp - 0x10]
    r12 = v10148;

    // 0x1406eecb2: mov rcx, qword ptr [rbp - 8]
    rcx = v12656;

    // 0x1406eed54: mov r8, qword ptr [rbp - 0xe0]
    r8 = v12628;

    // 0x1406eed5e: mov r11, r8
    r11 = v13231;

    // 0x1406eee04: mov r9, qword ptr [rbp - 8]
    r9 = v12990;

    // 0x1406eee32: mov r14, r9
    r14 = v13495;

    // 0x1406eee90: mov rax, qword ptr [rbp - 0x20]
    rax = v12860;

    // 0x1406eee9d: mov rdx, rax
    rdx = v13739;

    // 0x1406eeea0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10148;

    // 0x1406eeeaa: mov rax, qword ptr [rbp - 0x28]
    rax = v12151;

    // 0x1406eefce: mov rbx, r10
    rbx = v14223;

    // 0x1406eefd5: mov rax, qword ptr [rbp - 0x60]
    rax = v12914;

    // 0x1406eefdc: mov r10, qword ptr [rbp - 0x90]
    r10 = v13507;

    // 0x1406eefe7: mov r8, r12
    r8 = v13721;

    // 0x1406ef08c: mov r14, rcx
    r14 = v14493;

    // 0x1406ef0c3: mov rdi, rdx
    rdi = v14523;

    // 0x1406ef1a0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v14223;

    // 0x1406ef1b0: mov r15, qword ptr [rbp - 0xe8]
    r15 = v13683;

    // 0x1406ef1bd: mov rax, qword ptr [rbp - 0x1c8]
    rax = v13721;

    // 0x1406ef1cc: mov rdi, rax
    rdi = v14987;

    // 0x1406ef1fc: mov r9, qword ptr [rbp - 0x90]
    r9 = v13507;

    // 0x1406ef342: mov r8, qword ptr [rbp - 0x130]
    r8 = v11035;

    // 0x1406ef37e: mov rax, qword ptr [rbp - 0x140]
    rax = v11148;

    // 0x1406ef39c: mov r14, rax
    r14 = v15672;

    // 0x1406ef3ac: mov r10, rax
    r10 = v15692;

    // 0x1406ef3d1: mov rdi, r10
    rdi = v15768;

    // 0x1406ef420: mov rax, qword ptr [rbp - 0x28]
    rax = v12151;

    // 0x1406ef428: mov r8, rax
    r8 = v15916;

    // 0x1406ef455: mov rdi, rdx
    rdi = v15983;

    // 0x1406ef45e: mov rcx, r8
    rcx = v15925;

    // 0x1406ef48b: mov r10, rax
    r10 = v16065;

    // 0x1406ef4c0: mov r12, rdi
    r12 = v15989;

    // 0x1406ef517: mov rcx, qword ptr [rbp - 0x38]
    rcx = v15679;

    // 0x1406ef51e: mov rax, qword ptr [rbp - 0x10]
    rax = v15768;

    // 0x1406ef59d: mov r8, qword ptr [rbp - 0x50]
    r8 = v15894;

    // 0x1406ef602: mov rdi, qword ptr [rbp - 0x28]
    rdi = v16000;

    // 0x1406ef626: mov rax, qword ptr [rbp - 0x10]
    rax = v16363;

    // 0x1406ef6a6: mov rax, qword ptr [rbp - 0x138]
    rax = v16396;

    // 0x1406ef6da: mov rdi, qword ptr [rbp - 0x220]
    rdi = v8152;

    // 0x1406ef6e1: mov r9, qword ptr [rbp - 0x218]
    r9 = v8200;

    // 0x1406ef6e8: mov r11, qword ptr [rbp - 0x210]
    r11 = v8465;

    // 0x1406ef712: mov r11, qword ptr [rbp - 0xf0]
    r11 = v16613;

    // 0x1406ef73c: mov r9, qword ptr [rbp - 0x50]
    r9 = v15894;

    // 0x1406ef74c: mov r10, r9
    r10 = v17156;

    // 0x1406ef76c: mov rsi, qword ptr [rbp - 0x170]
    rsi = v2673;

    // 0x1406ef773: mov rdx, qword ptr [rbp - 0x110]
    rdx = v9821;

    // 0x1406ef77d: mov rdx, qword ptr [rbp - 0x160]
    rdx = v10027;

    // 0x1406ef788: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v10435;

    // 0x1406ef793: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v10491;

    // 0x1406ef79e: seta dl
    rdx = t223;

    // 0x1406ef7d5: mov rcx, qword ptr [rbp - 0x148]
    rcx = v6720;

    // 0x1406ef808: mov r14, qword ptr [rbp - 0x118]
    r14 = v6776;

    // 0x1406ef8b3: add rax, qword ptr [rbp - 0x1f0]
    rax = t224;

    // 0x1406ef8c4: mov rdi, qword ptr [rbp - 0x188]
    rdi = v3348;

    // 0x1406ef8cb: imul rsi, rdi
    rsi = t225;

    // 0x1406ef8d9: imul rcx, rdi
    rcx = t226;

    // 0x1406ef8e7: imul rdx, rdi
    rdx = t227;

    // 0x1406ef8eb: mov r13, qword ptr [rbp - 0x88]
    r13 = v9083;

    // 0x1406ef8f6: mov rdi, qword ptr [rbp - 0x1f8]
    rdi = v10579;

    // 0x1406ef8fd: sub rdi, rax
    rdi = v17771;

    // 0x1406ef900: add rsi, rdi
    rsi = v17749;

    // 0x1406ef903: add rcx, rdi
    rcx = v17755;

    // 0x1406ef906: add rdx, rdi
    rdx = v17761;

    // 0x1406ef909: add rax, qword ptr [rbp - 0x200]
    rax = v10600;

    // 0x1406ef910: mov r14, qword ptr [rbp - 0x120]
    r14 = v9233;

    // 0x1406ef91b: sub rcx, rsi
    rcx = v17789;

    // 0x1406ef91e: sub rdx, rsi
    rdx = v17797;

    // 0x1406ef921: add rax, rsi
    rax = v17805;

    // 0x1406ef924: mov r15, qword ptr [rbp - 0x100]
    r15 = v9424;

    // 0x1406ef92f: sub rdx, rcx
    rdx = v17827;

    // 0x1406ef932: add rax, rcx
    rax = v17835;

    // 0x1406ef935: mov r12, qword ptr [rbp - 0x108]
    r12 = v9643;

    // 0x1406ef940: add rax, rdx
    rax = v17857;

    // 0x1406ef943: mov rcx, qword ptr [rbp - 0x170]
    rcx = v2673;

    // 0x1406ef95b: mov rsi, qword ptr [rbp - 0x198]
    rsi = v3454;

    // 0x1406ef962: mov rax, rsi
    rax = v17894;

    // 0x1406ef969: add rax, qword ptr [rbp - 0x250]
    rax = v3361;

    // 0x1406ef985: mov rsi, rax
    rsi = v17902;

    // 0x1406ef990: add rdx, rsi
    rdx = v17929;

    // 0x1406ef993: sub rcx, rsi
    rcx = v17923;

    // 0x1406ef996: sub rax, rsi
    rax = v17902;

    // 0x1406ef9a1: add rdx, rcx
    rdx = v17957;

    // 0x1406ef9a4: sub rax, rcx
    rax = v17949;

    // 0x1406ef9af: add rax, rdx
    rax = v17961;

    // 0x1406ef9b2: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v8815;

    // 0x1406ef9b9: mov rdi, rbx
    rdi = v17989;

    // 0x1406ef9bc: mov r10, qword ptr [rbp - 0x258]
    r10 = v3387;

    // 0x1406ef9f1: add rdx, r8
    rdx = v18001;

    // 0x1406ef9f4: mov rcx, r13
    rcx = v17765;

    // 0x1406ef9ff: sub r8, rcx
    r8 = v18001;

    // 0x1406efa02: add rsi, r8
    rsi = v18035;

    // 0x1406efa09: sub rdx, rcx
    rdx = v18017;

    // 0x1406efa0c: sub rdx, rsi
    rdx = v18055;

    // 0x1406efa0f: add rdi, r10
    rdi = v17993;

    // 0x1406efa20: add r9, r8
    r9 = v18035;

    // 0x1406efa23: add rcx, rdi
    rcx = v18071;

    // 0x1406efa26: sub r9, rsi
    r9 = v18085;

    // 0x1406efa29: add rcx, rsi
    rcx = v18051;

    // 0x1406efa30: sub r9, rdx
    r9 = v18101;

    // 0x1406efa33: add rcx, rdx
    rcx = v18117;

    // 0x1406efa3a: add rcx, r9
    rcx = v18137;

    // 0x1406efa3d: mov r8, rbx
    r8 = v17989;

    // 0x1406efa40: mov r11, qword ptr [rbp - 0x1a0]
    r11 = v3400;

    // 0x1406efa71: imul rsi, r11
    rsi = t228;

    // 0x1406efa75: add rsi, r9
    rsi = v18171;

    // 0x1406efa78: mov rdx, r13
    rdx = v17765;

    // 0x1406efa7f: imul rdi, r11
    rdi = t229;

    // 0x1406efa83: sub r9, rdx
    r9 = v18159;

    // 0x1406efa86: add rdi, r9
    rdi = v18189;

    // 0x1406efa8d: sub rsi, rdx
    rsi = v18175;

    // 0x1406efa90: sub rsi, rdi
    rsi = v18213;

    // 0x1406efa93: add r8, r11
    r8 = v18151;

    // 0x1406efaa0: imul r10, r11
    r10 = t230;

    // 0x1406efaa4: add r10, r9
    r10 = v18239;

    // 0x1406efaa7: add rdx, r8
    rdx = v18229;

    // 0x1406efaaa: sub r10, rdi
    r10 = v18243;

    // 0x1406efaad: add rdx, rdi
    rdx = v18251;

    // 0x1406efab4: sub r10, rsi
    r10 = v18259;

    // 0x1406efab7: add rdx, rsi
    rdx = v18267;

    // 0x1406efabe: mov r13, r12
    r13 = v17865;

    // 0x1406efac1: add rdx, r10
    rdx = v18287;

    // 0x1406efac4: mov r8, qword ptr [rbp - 0x240]
    r8 = v4008;

    // 0x1406efacb: mov r10, qword ptr [rbp - 0x190]
    r10 = v4071;

    // 0x1406efad2: add r8, r10
    r8 = v18311;

    // 0x1406efad5: mov rsi, r8
    rsi = v18313;

    // 0x1406efad8: sub rsi, qword ptr [rbp - 0x248]
    rsi = v18321;

    // 0x1406efae8: mov r12, qword ptr [rbp - 0x170]
    r12 = v2673;

    // 0x1406efb16: or rsi, rdi
    rsi = v18388;

    // 0x1406efb27: mov rdi, r10
    rdi = v18311;

    // 0x1406efb2a: mov r10, qword ptr [rbp - 0x1d0]
    r10 = v11681;

    // 0x1406efb31: add rdi, r10
    rdi = v18419;

    // 0x1406efb34: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v11643;

    // 0x1406efb3b: add rcx, rcx
    rcx = v18429;

    // 0x1406efb3e: mov rsi, rdi
    rsi = v18421;

    // 0x1406efb41: sub rsi, rcx
    rsi = v18439;

    // 0x1406efb44: mov r8, qword ptr [rbp - 0x260]
    r8 = v3413;

    // 0x1406efb4b: sub rax, r8
    rax = v18413;

    // 0x1406efb6f: or rsi, rcx
    rsi = v18514;

    // 0x1406efbaa: add r8, rax
    r8 = v18459;

    // 0x1406efbad: sub rcx, r8
    rcx = v18530;

    // 0x1406efbb0: mov r11, qword ptr [rbp - 0x88]
    r11 = v9083;

    // 0x1406efbbb: add rax, rcx
    rax = v18570;

    // 0x1406efbbe: sub rdx, rax
    rdx = v18536;

    // 0x1406efbc1: sub rsi, rax
    rsi = v18542;

    // 0x1406efbc4: sub rdi, rax
    rdi = v18548;

    // 0x1406efbc7: add rcx, r8
    rcx = v18552;

    // 0x1406efbce: sub rsi, rdx
    rsi = v18590;

    // 0x1406efbd1: sub rdi, rdx
    rdi = v18598;

    // 0x1406efbd4: add rcx, rdx
    rcx = v18614;

    // 0x1406efbdb: sub rdi, rsi
    rdi = v18626;

    // 0x1406efbde: add rcx, rsi
    rcx = v18642;

    // 0x1406efbe5: add rcx, rdi
    rcx = v18662;

    // 0x1406efbfa: mov rdx, qword ptr [rbp - 0x158]
    rdx = v7975;

    // 0x1406efc21: mov r8, qword ptr [rbp - 0x168]
    r8 = v3604;

    // 0x1406efc30: mov rsi, qword ptr [rbp - 0x268]
    rsi = v3439;

    // 0x1406efc37: mov r9, qword ptr [rbp - 0xf8]
    r9 = v7611;

    // 0x1406efc3e: sub r9, rsi
    r9 = t231;

    // 0x1406efc41: mov r10, qword ptr [rbp - 0x98]
    r10 = v7562;

    // 0x1406efc4c: imul rcx, rsi
    rcx = t232;

    // 0x1406efc50: add rsi, r9
    rsi = v18713;

    // 0x1406efc53: sub rdx, rsi
    rdx = t233;

    // 0x1406efc5a: add r9, rdx
    r9 = v18751;

    // 0x1406efc5d: sub rcx, r9
    rcx = v18731;

    // 0x1406efc60: sub rdi, rsi
    rdi = t234;

    // 0x1406efc63: sub r8, rsi
    r8 = t234;

    // 0x1406efc66: sub rax, rsi
    rax = t235;

    // 0x1406efc69: add rsi, rdx
    rsi = v18735;

    // 0x1406efc6c: sub rdi, rdx
    rdi = v18771;

    // 0x1406efc6f: sub r8, rdx
    r8 = v18779;

    // 0x1406efc72: sub rax, rdx
    rax = v18787;

    // 0x1406efc79: add rsi, rdi
    rsi = v18795;

    // 0x1406efc7c: sub r8, rdi
    r8 = v18811;

    // 0x1406efc7f: sub rcx, rdi
    rcx = v18763;

    // 0x1406efc82: sub rax, rdi
    rax = v18819;

    // 0x1406efc89: add rsi, r8
    rsi = v18831;

    // 0x1406efc8c: sub rcx, r8
    rcx = v18847;

    // 0x1406efc8f: sub rax, r8
    rax = v18855;

    // 0x1406efc96: add rsi, rcx
    rsi = v18867;

    // 0x1406efc99: sub rax, rcx
    rax = v18883;

    // 0x1406efca0: add rax, rsi
    rax = v18895;

    // 0x1406efcb5: add rdx, qword ptr [rbp - 0x150]
    rdx = t236;

    // 0x1406efcbc: mov r8, qword ptr [rbp - 0xa0]
    r8 = v8599;

    // 0x1406efcc3: imul rdx, r8
    rdx = t237;

    // 0x1406efcd1: mov rax, rcx
    rax = v18950;

    // 0x1406efcd4: sub rax, rdx
    rax = t238;

    // 0x1406efcdb: add rax, rdx
    rax = v18946;

    // 0x1406efcde: mov rsi, qword ptr [rbp - 0x238]
    rsi = v9112;

    // 0x1406efce5: sub rsi, rax
    rsi = t239;

    // 0x1406efcf2: add rdx, rsi
    rdx = t240;

    // 0x1406efcf9: sub rcx, rax
    rcx = t241;

    // 0x1406efcfc: sub rcx, rdx
    rcx = v18998;

    // 0x1406efd03: mov rsi, qword ptr [rbp - 0x230]
    rsi = v9209;

    // 0x1406efd0a: sub rsi, rax
    rsi = t242;

    // 0x1406efd0d: sub rsi, rdx
    rsi = v19020;

    // 0x1406efd10: sub rsi, rcx
    rsi = v19028;

    // 0x1406efd13: mov rdi, rsi
    rdi = v19036;

    // 0x1406efd20: add rsi, rdi
    rsi = t243;

    // 0x1406efd27: mov rdi, qword ptr [rbp - 0x228]
    rdi = v9694;

    // 0x1406efd2e: sub rdi, rax
    rdi = t244;

    // 0x1406efd31: sub rdi, rdx
    rdi = v19062;

    // 0x1406efd34: sub rdi, rcx
    rdi = v19070;

    // 0x1406efd37: sub rdi, rsi
    rdi = v19078;

    // 0x1406efd3a: mov r9, rdi
    r9 = v19086;

    // 0x1406efd47: add rdi, r9
    rdi = t245;

    // 0x1406efd4a: add rax, qword ptr [rbp - 0x1a8]
    rax = t246;

    // 0x1406efd51: add rax, rdx
    rax = v19106;

    // 0x1406efd54: add rax, rcx
    rax = v19114;

    // 0x1406efd5b: add rax, rsi
    rax = v19122;

    // 0x1406efd68: add rcx, rax
    rcx = t247;

    // 0x1406efd6b: add rcx, rdi
    rcx = v19144;

    // 0x1406efd80: imul rax, r8
    rax = t248;

    // 0x1406efd8e: imul rsi, r8
    rsi = t249;

    // 0x1406efd9c: add rcx, rsi
    rcx = t250;

    // 0x1406efda3: sub rsi, rcx
    rsi = v19179;

    // 0x1406efdb0: lea r8, [rsi + rdx]
    r8 = t251;

    // 0x1406efdb8: sub rsi, r8
    rsi = v19197;

    // 0x1406efdc5: lea r9, [rsi + rdi]
    r9 = t252;

    // 0x1406efdcd: sub rsi, r9
    rsi = v19213;

    // 0x1406efdd0: add rdx, rsi
    rdx = t253;

    // 0x1406efdd7: sub rsi, rdx
    rsi = v19229;

    // 0x1406efdda: add rdi, rsi
    rdi = t254;

    // 0x1406efde1: sub rsi, rdi
    rsi = v19249;

    // 0x1406efdee: add r10, rsi
    r10 = t255;

    // 0x1406efdf5: add rax, qword ptr [rbp - 0x1b0]
    rax = t256;

    // 0x1406efdfc: add rax, rcx
    rax = v19291;

    // 0x1406efdff: add rax, r8
    rax = v19299;

    // 0x1406efe02: add rax, r9
    rax = v19307;

    // 0x1406efe05: add rax, rdx
    rax = v19315;

    // 0x1406efe08: add rax, rdi
    rax = v19323;

    // 0x1406efe0b: add rax, r10
    rax = v19331;

    // 0x1406efe0e: add rax, qword ptr [rbp - 0x110]
    rax = t257;

    // 0x1406efe1f: add rcx, rax
    rcx = t258;

    // 0x1406efe29: pop rbp
    rbp = v2057;

    // 0x140ac100a: mov rbp, rsp
    rbp = v19378;

    // 0x140ac1014: mov rax, qword ptr [r12]
    rax = v17232;

    // 0x140ac101f: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x140ac1027: mov r11, qword ptr [r12 + 0x198]
    r11 = v19152;

    // 0x140ac1039: xor rcx, r11
    rcx = t259;

    // 0x140ac104a: sub rdi, rcx
    rdi = t260;

    // 0x140ac1057: add rax, rdi
    rax = t261;

    // 0x140ac1069: seta sil
    rsi = t262;

    // 0x140ac106d: mov r9, rsi
    r9 = v19482;

    // 0x140ac1070: mov rsi, qword ptr [r12 + 8]
    rsi = v17245;

    // 0x140ac1088: seta dl
    rdx = t263;

    // 0x140ac109e: setb sil
    rsi = t264;

    // 0x140ac10a9: or rsi, r9
    rsi = t265;

    // 0x140ac10ac: mov r13, r9
    r13 = v19484;

    // 0x140ac10af: imul rax, rsi
    rax = t266;

    // 0x140ac10b7: add rcx, r14
    rcx = t267;

    // 0x140ac10ba: add rcx, rax
    rcx = t268;

    // 0x140ac10c4: mov rax, qword ptr [r12 + 0x30]
    rax = v17258;

    // 0x140ac10d0: mov rax, qword ptr [r12 + 0x50]
    rax = v17271;

    // 0x140ac10d9: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140ac10e8: mov rax, qword ptr [r12 + 0xe8]
    rax = v17871;

    // 0x140ac10f7: mov rax, qword ptr [r12 + 0xf0]
    rax = v17981;

    // 0x140ac1106: mov rax, qword ptr [r12 + 0x108]
    rax = v18141;

    // 0x140ac1115: mov rax, qword ptr [r12 + 0x120]
    rax = v18301;

    // 0x140ac1124: mov rax, qword ptr [r12 + 0x128]
    rax = v18666;

    // 0x140ac1133: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x140ac113f: mov rax, qword ptr [r12 + 0x170]
    rax = v18915;

    // 0x140ac1163: mov rcx, r14
    rcx = v19413;

    // 0x140ac1177: xor rax, r11
    rax = t269;

    // 0x140ac117a: add rax, rcx
    rax = t270;

    // 0x140ac1187: add r10, rax
    r10 = t271;

    // 0x140ac1194: mov r8, rdi
    r8 = v19742;

    // 0x140ac119e: mov rcx, r8
    rcx = v19805;

    // 0x140ac11a5: mov r9, r8
    r9 = v19805;

    // 0x140ac11bc: mov r15, rdi
    r15 = v19742;

    // 0x140ac11c6: mov rcx, r15
    rcx = v19852;

    // 0x140ac11cd: mov r8, r15
    r8 = v19852;

    // 0x140ac11e5: mov r12, r8
    r12 = v19892;

    // 0x140ac120b: mov rbx, rdi
    rbx = v19742;

    // 0x140ac120e: mov r8, rdi
    r8 = v19742;

    // 0x140ac121c: mov rcx, rbx
    rcx = v19958;

    // 0x140ac1223: mov r15, rbx
    r15 = v19958;

    // 0x140ac1267: mov r9, r8
    r9 = v19938;

    // 0x140ac1271: mov rcx, r9
    rcx = v20072;

    // 0x140ac1278: mov r15, r9
    r15 = v20072;

    // 0x140ac12b3: mov rdi, rax
    rdi = v20153;

    // 0x140ac12c1: mov rax, r8
    rax = v20177;

    // 0x140ac12d2: sub rax, r10
    rax = v20183;

    // 0x140ac12d5: add r10, r15
    r10 = v20181;

    // 0x140ac12dc: imul rax, rsi
    rax = t272;

    // 0x140ac12f5: xor rax, r11
    rax = t273;

    // 0x140ac12f8: sub rdx, r8
    rdx = t274;

    // 0x140ac12fb: add rdx, rax
    rdx = t275;

    // 0x140ac1308: add rax, rdx
    rax = t276;

    // 0x140ac130f: imul rax, r13
    rax = t277;

    // 0x140ac133b: xor rax, r11
    rax = t278;

    // 0x140ac133e: add rax, qword ptr [rbp - 0x20]
    rax = t279;

    // 0x140ac134c: add rdx, rax
    rdx = t280;

    // 0x140ac1359: xor rcx, r11
    rcx = t281;

    // 0x140ac135f: mov rax, r15
    rax = v20354;

    // 0x140ac1362: sub rax, rcx
    rax = t282;

    // 0x140ac136f: add r10, rax
    r10 = t283;

    // 0x140ac1376: add r10, rdx
    r10 = v20374;

    // 0x140ac1379: mov r8, qword ptr [rbp - 0x28]
    r8 = v19516;

    // 0x140ac137d: imul r10, r8
    r10 = t284;

    // 0x140ac138b: xor rax, r11
    rax = t285;

    // 0x140ac138e: sub rax, rcx
    rax = t286;

    // 0x140ac1391: sub rax, r10
    rax = t287;

    // 0x140ac139e: add rdx, rax
    rdx = t288;

    // 0x140ac13a1: add rcx, r14
    rcx = t289;

    // 0x140ac13a4: add rcx, r10
    rcx = t290;

    // 0x140ac13a7: imul rdx, r13
    rdx = t291;

    // 0x140ac13ab: add rcx, rdx
    rcx = t292;

    // 0x140ac13c6: mov rdx, r9
    rdx = v20465;

    // 0x140ac13c9: xor rdx, rsi
    rdx = v20467;

    // 0x140ac13d0: mov rcx, rdx
    rcx = v20478;

    // 0x140ac13d7: mov r10, rdx
    r10 = v20478;

    // 0x140ac13de: shr r10, cl
    r10 = v20493;

    // 0x140ac13eb: mov rax, r9
    rax = v20465;

    // 0x140ac13ee: xor rax, rbx
    rax = v20507;

    // 0x140ac13f5: mov rcx, rax
    rcx = v20518;

    // 0x140ac13fc: mov r13, rax
    r13 = v20518;

    // 0x140ac142e: mov rsi, r9
    rsi = v20465;

    // 0x140ac1431: xor rsi, rax
    rsi = v20585;

    // 0x140ac1438: mov rcx, rsi
    rcx = v20596;

    // 0x140ac143f: mov rbx, rsi
    rbx = v20596;

    // 0x140ac146a: xor r13, r11
    r13 = t293;

    // 0x140ac1477: sub rbx, r13
    rbx = t294;

    // 0x140ac147a: add r15, rbx
    r15 = t295;

    // 0x140ac147f: or rcx, rdx
    rcx = v20578;

    // 0x140ac1490: mov rax, r9
    rax = v20465;

    // 0x140ac1497: xor rax, rdx
    rax = v20695;

    // 0x140ac149e: mov rcx, rax
    rcx = v20717;

    // 0x140ac14a5: mov rsi, rax
    rsi = v20717;

    // 0x140ac14d3: add rbx, qword ptr [rbp - 0x30]
    rbx = t296;

    // 0x140ac14d7: add r13, r14
    r13 = t297;

    // 0x140ac14da: imul r15, r12
    r15 = v20671;

    // 0x140ac14e2: sub rbx, r15
    rbx = t298;

    // 0x140ac14e5: add r13, r15
    r13 = t299;

    // 0x140ac14e8: imul rbx, r8
    rbx = t300;

    // 0x140ac14ec: add r13, rbx
    r13 = t301;

    // 0x140ac14f9: xor rax, r11
    rax = t302;

    // 0x140ac14fc: add rax, qword ptr [rbp - 0x20]
    rax = t303;

    // 0x140ac150a: add rcx, rax
    rcx = t304;

    // 0x140ac1516: mov rax, qword ptr [rbp - 0x18]
    rax = v20183;

    // 0x140ac151a: sub rax, rcx
    rax = v20892;

    // 0x140ac151d: imul rax, qword ptr [rbp - 0x58]
    rax = t305;

    // 0x140ac1530: xor rax, r11
    rax = t306;

    // 0x140ac1533: mov r15, r11
    r15 = v19415;

    // 0x140ac154b: add rdi, rax
    rdi = t307;

    // 0x140ac1558: xor r9, rsi
    r9 = v20957;

    // 0x140ac155f: mov rcx, r9
    rcx = v20966;

    // 0x140ac1566: mov rdx, r9
    rdx = v20966;

    // 0x140ac156d: shr rdx, cl
    rdx = v20981;

    // 0x140ac1573: mov r14, rdx
    r14 = v20995;

    // 0x140ac1580: mov r11, qword ptr [rbp - 0x68]
    r11 = v19623;

    // 0x140ac1584: mov rbx, r11
    rbx = v21006;

    // 0x140ac1587: xor rbx, rdx
    rbx = t308;

    // 0x140ac158a: imul rbx, rdx
    rbx = t309;

    // 0x140ac158e: mov rcx, rbx
    rcx = v21017;

    // 0x140ac1591: shr rcx, 0x3c
    rcx = t310;

    // 0x140ac1595: mov rax, rbx
    rax = v21017;

    // 0x140ac1598: shr rax, 0x20
    rax = t311;

    // 0x140ac159c: shr rax, cl
    rax = t312;

    // 0x140ac15aa: xor rax, rbx
    rax = t313;

    // 0x140ac15ad: imul rax, rdx
    rax = t314;

    // 0x140ac15bb: mov r10, r11
    r10 = v21006;

    // 0x140ac15be: xor r10, rdx
    r10 = t315;

    // 0x140ac15c1: imul r10, rdx
    r10 = t316;

    // 0x140ac15c5: mov rcx, r10
    rcx = v21090;

    // 0x140ac15c8: shr rcx, 0x3c
    rcx = t317;

    // 0x140ac15cc: mov rsi, r10
    rsi = v21090;

    // 0x140ac15cf: shr rsi, 0x20
    rsi = t318;

    // 0x140ac15d3: shr rsi, cl
    rsi = t319;

    // 0x140ac15d6: xor rsi, r10
    rsi = t320;

    // 0x140ac15d9: imul rsi, rdx
    rsi = t321;

    // 0x140ac15dd: xor rsi, rax
    rsi = t322;

    // 0x140ac15ea: mov r10, r11
    r10 = v21006;

    // 0x140ac15ed: xor r10, rdx
    r10 = t323;

    // 0x140ac15f0: imul r10, rdx
    r10 = t324;

    // 0x140ac15f4: mov rcx, r10
    rcx = v21148;

    // 0x140ac15f7: shr rcx, 0x3c
    rcx = t325;

    // 0x140ac15fb: mov rbx, r10
    rbx = v21148;

    // 0x140ac15fe: shr rbx, 0x20
    rbx = t326;

    // 0x140ac1602: shr rbx, cl
    rbx = t327;

    // 0x140ac160f: xor rcx, rsi
    rcx = t328;

    // 0x140ac1612: xor rbx, r10
    rbx = t329;

    // 0x140ac1615: imul rbx, rdx
    rbx = t330;

    // 0x140ac1619: xor rbx, rax
    rbx = t331;

    // 0x140ac1626: xor rdx, rbx
    rdx = t332;

    // 0x140ac1636: imul rsi, r12
    rsi = v21215;

    // 0x140ac163c: or rdx, rcx
    rdx = t333;

    // 0x140ac163f: sete bl
    rbx = t334;

    // 0x140ac164c: mov r10, r11
    r10 = v21006;

    // 0x140ac164f: xor r10, rdx
    r10 = t335;

    // 0x140ac1652: imul r10, rdx
    r10 = t336;

    // 0x140ac1656: mov rcx, r10
    rcx = v21254;

    // 0x140ac1659: shr rcx, 0x3c
    rcx = t337;

    // 0x140ac165d: mov r14, r10
    r14 = v21254;

    // 0x140ac1660: shr r14, 0x20
    r14 = t338;

    // 0x140ac1664: shr r14, cl
    r14 = t339;

    // 0x140ac1667: xor r14, r10
    r14 = t340;

    // 0x140ac166a: imul r14, rdx
    r14 = t341;

    // 0x140ac166e: xor r14, rax
    r14 = t342;

    // 0x140ac1683: sete cl
    rcx = t343;

    // 0x140ac1686: and ecx, ebx
    rcx = t344;

    // 0x140ac1688: mov r8, rcx
    r8 = v21316;

    // 0x140ac1699: mov r10, r11
    r10 = v21006;

    // 0x140ac169c: xor r10, rdx
    r10 = t345;

    // 0x140ac169f: imul r10, rdx
    r10 = t346;

    // 0x140ac16a3: mov rcx, r10
    rcx = v21347;

    // 0x140ac16a6: shr rcx, 0x3c
    rcx = t347;

    // 0x140ac16aa: mov r11, r10
    r11 = v21347;

    // 0x140ac16ad: shr r11, 0x20
    r11 = t348;

    // 0x140ac16b1: shr r11, cl
    r11 = t349;

    // 0x140ac16b4: xor r11, r10
    r11 = t350;

    // 0x140ac16b7: imul r11, rdx
    r11 = t351;

    // 0x140ac16bb: xor r11, rax
    r11 = t352;

    // 0x140ac16c5: mov rcx, r11
    rcx = v21387;

    // 0x140ac16c8: sub rcx, rsi
    rcx = t353;

    // 0x140ac16d5: add rdx, rcx
    rdx = t354;

    // 0x140ac16d8: imul rdx, r8
    rdx = t355;

    // 0x140ac16e6: mov r11, qword ptr [rbp - 0x50]
    r11 = v19714;

    // 0x140ac16ea: mov r10, r11
    r10 = v21431;

    // 0x140ac16ed: xor r10, rax
    r10 = t356;

    // 0x140ac16f0: imul r10, rax
    r10 = t357;

    // 0x140ac16f4: mov rcx, r10
    rcx = v21442;

    // 0x140ac16f7: shr rcx, 0x3c
    rcx = t358;

    // 0x140ac16fb: mov rbx, r10
    rbx = v21442;

    // 0x140ac16fe: shr rbx, 0x20
    rbx = t359;

    // 0x140ac1702: shr rbx, cl
    rbx = t360;

    // 0x140ac1705: add rdx, rsi
    rdx = t361;

    // 0x140ac1708: xor rbx, r10
    rbx = t362;

    // 0x140ac170b: imul rbx, rax
    rbx = t363;

    // 0x140ac1719: mov rsi, r11
    rsi = v21431;

    // 0x140ac171c: xor rsi, rax
    rsi = t364;

    // 0x140ac171f: imul rsi, rax
    rsi = t365;

    // 0x140ac1723: mov rcx, rsi
    rcx = v21501;

    // 0x140ac1726: shr rcx, 0x3c
    rcx = t366;

    // 0x140ac172a: mov r10, rsi
    r10 = v21501;

    // 0x140ac172d: shr r10, 0x20
    r10 = t367;

    // 0x140ac1731: shr r10, cl
    r10 = t368;

    // 0x140ac1734: xor r10, rsi
    r10 = t369;

    // 0x140ac1737: imul r10, rax
    r10 = t370;

    // 0x140ac173b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v19516;

    // 0x140ac173f: mov ecx, esi
    rcx = t371;

    // 0x140ac1741: and cl, r15b
    rcx = t372;

    // 0x140ac174e: sub r8, rdx
    r8 = t373;

    // 0x140ac1751: movzx eax, cl
    rax = t374;

    // 0x140ac1758: imul r8, rax
    r8 = t375;

    // 0x140ac175c: xor rbx, r10
    rbx = t376;

    // 0x140ac176f: sete r15b
    r15 = t377;

    // 0x140ac177d: mov rbx, r11
    rbx = v21431;

    // 0x140ac1780: xor rbx, rax
    rbx = t378;

    // 0x140ac1783: imul rbx, rax
    rbx = t379;

    // 0x140ac1787: mov rcx, rbx
    rcx = v21619;

    // 0x140ac178a: shr rcx, 0x3c
    rcx = t380;

    // 0x140ac178e: mov r14, rbx
    r14 = v21619;

    // 0x140ac1791: shr r14, 0x20
    r14 = t381;

    // 0x140ac1795: shr r14, cl
    r14 = t382;

    // 0x140ac1798: xor r14, rbx
    r14 = t383;

    // 0x140ac179b: imul r14, rax
    r14 = t384;

    // 0x140ac179f: and r15d, esi
    r15 = t385;

    // 0x140ac17a2: xor r14, r10
    r14 = t386;

    // 0x140ac17c9: sete bl
    rbx = t387;

    // 0x140ac17d6: mov r14, r11
    r14 = v21431;

    // 0x140ac17d9: xor r14, rax
    r14 = t388;

    // 0x140ac17dc: imul r14, rax
    r14 = t389;

    // 0x140ac17e0: mov rcx, r14
    rcx = v21719;

    // 0x140ac17e3: shr rcx, 0x3c
    rcx = t390;

    // 0x140ac17e7: mov r13, r14
    r13 = v21719;

    // 0x140ac17ea: shr r13, 0x20
    r13 = t391;

    // 0x140ac17ee: shr r13, cl
    r13 = t392;

    // 0x140ac17f1: mov rcx, qword ptr [rbp - 8]
    rcx = v20181;

    // 0x140ac17f5: mov r9, qword ptr [rbp - 0x18]
    r9 = v20902;

    // 0x140ac17fd: xor r13, r14
    r13 = t393;

    // 0x140ac1800: imul r13, rax
    r13 = t394;

    // 0x140ac1804: xor r13, r10
    r13 = t395;

    // 0x140ac1819: sete al
    rax = t396;

    // 0x140ac181c: and eax, ebx
    rax = t397;

    // 0x140ac181e: mov rbx, rax
    rbx = v21796;

    // 0x140ac182b: mov rdi, r11
    rdi = v21431;

    // 0x140ac182e: xor rdi, rax
    rdi = t398;

    // 0x140ac1831: imul rdi, rax
    rdi = t399;

    // 0x140ac1835: mov rcx, rdi
    rcx = v21816;

    // 0x140ac1838: shr rcx, 0x3c
    rcx = t400;

    // 0x140ac183c: mov r9, rdi
    r9 = v21816;

    // 0x140ac183f: shr r9, 0x20
    r9 = t401;

    // 0x140ac1843: shr r9, cl
    r9 = t402;

    // 0x140ac1846: and ebx, r15d
    rbx = t403;

    // 0x140ac184d: xor r9, rdi
    r9 = t404;

    // 0x140ac1850: imul r9, rax
    r9 = t405;

    // 0x140ac1854: xor r9, r10
    r9 = t406;

    // 0x140ac185b: mov rcx, r9
    rcx = v21875;

    // 0x140ac185e: sub rcx, rdx
    rcx = t407;

    // 0x140ac1861: sub rcx, r8
    rcx = t408;

    // 0x140ac186e: add rdi, rcx
    rdi = t409;

    // 0x140ac187b: mov r10, qword ptr [rbp - 0x40]
    r10 = v19742;

    // 0x140ac1886: mov rcx, r10
    rcx = v21932;

    // 0x140ac188d: mov r9, r10
    r9 = v21932;

    // 0x140ac1894: shr r9, cl
    r9 = v21947;

    // 0x140ac1897: mov rcx, qword ptr [rbp - 0x10]
    rcx = v20153;

    // 0x140ac18ac: imul rdi, rbx
    rdi = t410;

    // 0x140ac18b0: sub r9, rdx
    r9 = t411;

    // 0x140ac18b3: sub r9, r8
    r9 = t412;

    // 0x140ac18b6: sub r9, rdi
    r9 = t413;

    // 0x140ac18c3: add rsi, r9
    rsi = t414;

    // 0x140ac18ca: lea rax, [r8 + rdi]
    rax = t415;

    // 0x140ac18d2: lea rcx, [rax + rdx]
    rcx = t416;

    // 0x140ac18d6: add rcx, rsi
    rcx = v22054;

    // 0x140ac18e3: sub r10, rcx
    r10 = t417;

    // 0x140ac18f0: mov r15, qword ptr [rbp - 0x78]
    r15 = v20465;

    // 0x140ac18f4: mov r11, r15
    r11 = v22076;

    // 0x140ac18f7: xor r11, r9
    r11 = v22074;

    // 0x140ac18fe: mov rcx, r11
    rcx = v22087;

    // 0x140ac1905: mov r14, r11
    r14 = v22087;

    // 0x140ac190c: shr r14, cl
    r14 = v22102;

    // 0x140ac1919: mov rax, r15
    rax = v22076;

    // 0x140ac191c: mov r12, r15
    r12 = v22076;

    // 0x140ac191f: xor rax, rbx
    rax = v22116;

    // 0x140ac1926: mov rcx, rax
    rcx = v22129;

    // 0x140ac192d: mov r15, rax
    r15 = v22129;

    // 0x140ac195f: mov r15, r12
    r15 = v22120;

    // 0x140ac1962: mov r11, r12
    r11 = v22120;

    // 0x140ac1965: xor r11, rax
    r11 = v22196;

    // 0x140ac196c: mov rcx, r11
    rcx = v22209;

    // 0x140ac1973: mov rbx, r11
    rbx = v22209;

    // 0x140ac1994: mov rcx, qword ptr [rbp - 0x80]
    rcx = v19415;

    // 0x140ac1998: mov r11, qword ptr [rbp - 0x48]
    r11 = v19566;

    // 0x140ac199c: and cl, r11b
    rcx = t418;

    // 0x140ac199f: movzx ecx, cl
    rcx = t419;

    // 0x140ac19a2: imul r10, rcx
    r10 = t420;

    // 0x140ac19a6: mov r12, rcx
    r12 = v22278;

    // 0x140ac19bc: mov r11, r15
    r11 = v22198;

    // 0x140ac19bf: xor r11, r9
    r11 = v22302;

    // 0x140ac19c6: mov rcx, r11
    rcx = v22313;

    // 0x140ac19cd: mov rbx, r11
    rbx = v22313;

    // 0x140ac1a05: mov r9, r15
    r9 = v22198;

    // 0x140ac1a08: xor r9, rax
    r9 = v22388;

    // 0x140ac1a0f: mov rcx, r9
    rcx = v22399;

    // 0x140ac1a16: mov rbx, r9
    rbx = v22399;

    // 0x140ac1a1d: shr rbx, cl
    rbx = v22414;

    // 0x140ac1a2a: sub rbx, rdx
    rbx = t421;

    // 0x140ac1a2d: sub rbx, r8
    rbx = t422;

    // 0x140ac1a30: sub rbx, rdi
    rbx = t423;

    // 0x140ac1a33: sub rbx, rsi
    rbx = v22462;

    // 0x140ac1a36: sub rbx, r10
    rbx = t424;

    // 0x140ac1a43: add rax, rbx
    rax = t425;

    // 0x140ac1a46: add rdx, qword ptr [rbp - 0x98]
    rdx = t426;

    // 0x140ac1a4d: add rdx, qword ptr [rbp - 8]
    rdx = t427;

    // 0x140ac1a51: add rdx, rsi
    rdx = v22504;

    // 0x140ac1a54: add rdx, r10
    rdx = t428;

    // 0x140ac1a61: add rcx, rdx
    rcx = t429;

    // 0x140ac1a68: add rcx, rax
    rcx = v22530;

    // 0x140ac1a6f: mov rax, r15
    rax = v22198;

    // 0x140ac1a72: mov rcx, qword ptr [rbp - 0x60]
    rcx = v19486;

    // 0x140ac1a76: sub rax, rcx
    rax = t430;

    // 0x140ac1a88: imul r13, rcx
    r13 = t431;

    // 0x140ac1a8c: add rcx, rax
    rcx = v22563;

    // 0x140ac1a93: sub r13, rax
    r13 = v22579;

    // 0x140ac1a96: mov rax, r12
    rax = v22284;

    // 0x140ac1a99: mov rcx, qword ptr [rbp - 0x68]
    rcx = v19623;

    // 0x140ac1a9d: imul rax, rcx
    rax = t432;

    // 0x140ac1aa1: mov rsi, rax
    rsi = v22614;

    // 0x140ac1ab2: imul rax, rcx
    rax = t433;

    // 0x140ac1ac0: imul rcx, rsi
    rcx = t434;

    // 0x140ac1ac4: add rcx, rax
    rcx = t435;

    // 0x140ac1acb: mov rax, qword ptr [rbp - 0x70]
    rax = v20778;

    // 0x140ac1acf: or rax, qword ptr [rbp - 0x20]
    rax = t436;

    // 0x140ac1ad3: mov rcx, rax
    rcx = v22664;

    // 0x140ac1ae7: imul rax, rcx
    rax = t437;

    // 0x140ac1af5: add rcx, rax
    rcx = t438;

    // 0x140ac1af8: mov rsi, qword ptr [rbp - 0x30]
    rsi = v21565;

    // 0x140ac1afc: imul rcx, rsi
    rcx = t439;

    // 0x140ac1b04: sub rax, rcx
    rax = t440;

    // 0x140ac1b11: add r15, rax
    r15 = t441;

    // 0x140ac1b14: mov rcx, qword ptr [rbp - 0x18]
    rcx = v21846;

    // 0x140ac1b18: imul r15, rcx
    r15 = t442;

    // 0x140ac1b1c: sub rax, r15
    rax = t443;

    // 0x140ac1b29: add r14, rax
    r14 = t444;

    // 0x140ac1b2c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v21963;

    // 0x140ac1b34: sub rax, r14
    rax = v22741;

    // 0x140ac1b41: add rbx, rax
    rbx = t445;

    // 0x140ac1b44: mov rdx, r12
    rdx = v22284;

    // 0x140ac1b47: imul rbx, r12
    rbx = t446;

    // 0x140ac1b4b: sub rax, rbx
    rax = t447;

    // 0x140ac1b4e: mov r12, qword ptr [rbp - 0xd0]
    r12 = v18348;

    // 0x140ac1b5f: add r8, rax
    r8 = t448;

    // 0x140ac1b62: mov r10, rdx
    r10 = v22783;

    // 0x140ac1b69: or r10, rsi
    r10 = t449;

    // 0x140ac1b6c: or rdi, rcx
    rdi = v22735;

    // 0x140ac1b6f: or r10, rdi
    r10 = t450;

    // 0x140ac1b72: mov rsi, r10
    rsi = v22836;

    // 0x140ac1b75: or rsi, qword ptr [rbp - 0x20]
    rsi = t451;

    // 0x140ac1b79: or rsi, qword ptr [rbp - 0x70]
    rsi = t452;

    // 0x140ac1b7d: mov rax, r11
    rax = v22381;

    // 0x140ac1b80: or rsi, r11
    rsi = v22852;

    // 0x140ac1b83: mov r11, qword ptr [rbp - 0x48]
    r11 = v22643;

    // 0x140ac1b8b: or r10, rax
    r10 = v22836;

    // 0x140ac1b96: mov r8, rax
    r8 = v22859;

    // 0x140ac1b99: or r8, rdx
    r8 = v22783;

    // 0x140ac1b9c: imul r13, r8
    r13 = t453;

    // 0x140ac1ba0: add r13, qword ptr [rbp - 0x28]
    r13 = t454;

    // 0x140ac1ba4: mov rax, qword ptr [rbp - 8]
    rax = v22542;

    // 0x140ac1bbb: mov rax, qword ptr [rbp - 0x80]
    rax = v19415;

    // 0x140ac1bbf: xor r9, rax
    r9 = t455;

    // 0x140ac1bc2: xor al, 0xd4
    rax = t456;

    // 0x140ac1bc4: add al, 0xc2
    rax = t457;

    // 0x140ac1bc6: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v19610;

    // 0x140ac1bcd: mov rcx, rdx
    rcx = v22967;

    // 0x140ac1bd0: and rcx, 0xffffffffffffff00
    rcx = t458;

    // 0x140ac1bd7: movzx eax, al
    rax = t459;

    // 0x140ac1bda: or rax, rcx
    rax = t460;

    // 0x140ac1be7: imul rcx, rax
    rcx = t461;

    // 0x140ac1bf5: imul r13, rax
    r13 = t462;

    // 0x140ac1bf9: add r13, rdx
    r13 = t463;

    // 0x140ac1bfc: imul r13, rsi
    r13 = t464;

    // 0x140ac1c00: add r13, rcx
    r13 = t465;

    // 0x140ac1c12: imul rax, qword ptr [rbp - 0x60]
    rax = t466;

    // 0x140ac1c17: add rax, qword ptr [rbp - 0x68]
    rax = t467;

    // 0x140ac1c1b: add r11, rax
    r11 = v23038;

    // 0x140ac1c23: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v19649;

    // 0x140ac1c2a: sub rcx, r9
    rcx = t468;

    // 0x140ac1c37: add rax, rcx
    rax = t469;

    // 0x140ac1c3a: imul rax, rsi
    rax = t470;

    // 0x140ac1c48: add rcx, r9
    rcx = t471;

    // 0x140ac1c4b: add rcx, rax
    rcx = t472;

    // 0x140ac1c60: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v21693;

    // 0x140ac1c83: mov r9, qword ptr [rbp - 0x88]
    r9 = v19662;

    // 0x140ac1c8e: add rsi, rcx
    rsi = v23128;

    // 0x140ac1c91: mov r13, qword ptr [rbp - 0xa0]
    r13 = v22664;

    // 0x140ac1c98: imul rsi, r13
    rsi = t473;

    // 0x140ac1c9c: mov r11, qword ptr [rbp - 0x30]
    r11 = v21565;

    // 0x140ac1ca0: or rdi, r11
    rdi = t474;

    // 0x140ac1ca3: sub rcx, rsi
    rcx = t475;

    // 0x140ac1ca6: add r9, rcx
    r9 = v23163;

    // 0x140ac1ca9: imul r9, rdi
    r9 = t476;

    // 0x140ac1cad: add rcx, qword ptr [rbp - 0xb8]
    rcx = v23163;

    // 0x140ac1cb4: add rsi, rax
    rsi = t477;

    // 0x140ac1cb7: sub rcx, r9
    rcx = t478;

    // 0x140ac1cba: add rsi, r9
    rsi = t479;

    // 0x140ac1cbd: imul rcx, r8
    rcx = t480;

    // 0x140ac1cc1: add rsi, rcx
    rsi = t481;

    // 0x140ac1cd6: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v19675;

    // 0x140ac1ce1: mov rcx, r13
    rcx = v23148;

    // 0x140ac1cf6: add rdx, rax
    rdx = v23242;

    // 0x140ac1d15: add rsi, rax
    rsi = v23268;

    // 0x140ac1d1c: add rsi, rdx
    rsi = v23258;

    // 0x140ac1d27: mov rax, qword ptr [rbp - 0x100]
    rax = v19688;

    // 0x140ac1d2e: mov rcx, qword ptr [rbp - 0x78]
    rcx = v20465;

    // 0x140ac1d32: sub rcx, rax
    rcx = t482;

    // 0x140ac1d35: imul rcx, r8
    rcx = t483;

    // 0x140ac1d39: add rcx, rax
    rcx = t484;

    // 0x140ac1d4e: mov rax, r13
    rax = v23148;

    // 0x140ac1d51: imul r9, r13
    r9 = t485;

    // 0x140ac1d5f: mov rsi, qword ptr [rbp - 0x108]
    rsi = v19701;

    // 0x140ac1d7c: add rdx, rcx
    rdx = v23356;

    // 0x140ac1d9b: add rsi, rcx
    rsi = v23380;

    // 0x140ac1da2: add rsi, rdx
    rsi = v23370;

    // 0x140ac1dad: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v20136;

    // 0x140ac1db4: or rcx, qword ptr [rbp - 0x118]
    rcx = t486;

    // 0x140ac1dbb: or rcx, qword ptr [rbp - 0xd8]
    rcx = t487;

    // 0x140ac1dc2: or rcx, qword ptr [rbp - 0xf0]
    rcx = t488;

    // 0x140ac1dc9: or rcx, r8
    rcx = t489;

    // 0x140ac1dcc: mov rax, qword ptr [rbp - 0x110]
    rax = v19727;

    // 0x140ac1dd3: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v20233;

    // 0x140ac1dda: sub rax, rdx
    rax = t490;

    // 0x140ac1ddd: imul rcx, rax
    rcx = t491;

    // 0x140ac1de1: add rcx, rdx
    rcx = t492;

    // 0x140ac1dfa: imul rax, qword ptr [rbp - 0x70]
    rax = v23488;

    // 0x140ac1dff: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v21387;

    // 0x140ac1e06: sub rdx, rax
    rdx = t493;

    // 0x140ac1e13: add rcx, rdx
    rcx = t494;

    // 0x140ac1e16: imul rcx, qword ptr [rbp - 0x20]
    rcx = t495;

    // 0x140ac1e1b: add rcx, rax
    rcx = t496;

    // 0x140ac1e28: sub rax, rcx
    rax = t497;

    // 0x140ac1e2b: imul rax, r11
    rax = t498;

    // 0x140ac1e2f: add rax, rcx
    rax = t499;

    // 0x140ac1e32: mov rdx, qword ptr [rbp - 0x50]
    rdx = v21875;

    // 0x140ac1e36: sub rdx, rax
    rdx = t500;

    // 0x140ac1e43: add rcx, rdx
    rcx = t501;

    // 0x140ac1e46: imul rcx, qword ptr [rbp - 0x18]
    rcx = t502;

    // 0x140ac1e4b: add rcx, rax
    rcx = t503;

    // 0x140ac1e58: sub rax, rcx
    rax = t504;

    // 0x140ac1e5b: imul rax, qword ptr [rbp - 0x38]
    rax = t505;

    // 0x140ac1e60: add rcx, qword ptr [rbp - 0x98]
    rcx = t506;

    // 0x140ac1e71: add rdx, rcx
    rdx = t507;

    // 0x140ac1e74: add rdx, rax
    rdx = t508;

    // 0x140ac1e7f: add r9, qword ptr [rbp - 0x90]
    r9 = t509;

    // 0x140ac1e86: add r9, qword ptr [rbp - 0x40]
    r9 = t510;

    // 0x140ac1e8a: add r9, r15
    r9 = t511;

    // 0x140ac1e8d: add r9, r14
    r9 = v23653;

    // 0x140ac1e90: add r9, rbx
    r9 = t512;

    // 0x140ac1e93: add r9, qword ptr [rbp - 0x10]
    r9 = v23669;

    // 0x140ac1ea1: add rax, r9
    rax = t513;

    // 0x140ac1ea4: add rax, qword ptr [rbp - 8]
    rax = t514;

    // 0x140ac1eaf: pop rbp
    rbp = v19373;

    // 0x14063274a: mov rbp, rsp
    rbp = v23716;

    // 0x14063274d: sub rsp, 0x178
    rsp = 0x7fff001fecb8;

    // 0x140632754: mov rax, qword ptr [r12]
    rax = v22917;

    // 0x14063275f: mov rax, qword ptr [r12 + 8]
    rax = v22909;

    // 0x140632768: mov r8, qword ptr [r12 + 0x30]
    r8 = v23013;

    // 0x140632774: mov r14, qword ptr [r12 + 0x198]
    r14 = v23618;

    // 0x140632786: xor rax, r14
    rax = t515;

    // 0x1406327aa: seta r11b
    r11 = t516;

    // 0x1406327ae: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x1406327ba: sub rdx, rbx
    rdx = 0xfffffffffffffdc0;

    // 0x1406327bd: mov rcx, rdx
    rcx = v23825;

    // 0x1406327c0: sub rcx, rax
    rcx = t517;

    // 0x1406327cd: add rsi, rcx
    rsi = t518;

    // 0x1406327d0: mov rcx, qword ptr [r12 + 0x50]
    rcx = v23046;

    // 0x1406327d9: imul rsi, r11
    rsi = t519;

    // 0x1406327dd: add rax, rbx
    rax = t520;

    // 0x1406327e4: add rax, rsi
    rax = t521;

    // 0x1403cabe6: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xab;
    *(uint64_t*)0x7fff001fee38 = 0x1403cabeb;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t522;
    *(uint8_t*)0x7fff001fee4e = t523;
    *(uint8_t*)0x7fff001fee4d = t524;
    *(uint8_t*)0x7fff001fee4c = t525;
    *(uint8_t*)0x7fff001fee4b = t526;
    *(uint8_t*)0x7fff001fee4a = t527;
    *(uint8_t*)0x7fff001fee49 = t528;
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
    *(uint8_t*)0x7fff001fee77 = t529;
    *(uint8_t*)0x7fff001fee76 = t530;
    *(uint8_t*)0x7fff001fee75 = t531;
    *(uint8_t*)0x7fff001fee74 = t532;
    *(uint8_t*)0x7fff001fee73 = t533;
    *(uint8_t*)0x7fff001fee72 = t534;
    *(uint8_t*)0x7fff001fee71 = t535;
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
    *(uint8_t*)0x7fff001fee97 = t536;
    *(uint8_t*)0x7fff001fee96 = t537;
    *(uint8_t*)0x7fff001fee95 = t538;
    *(uint8_t*)0x7fff001fee94 = t539;
    *(uint8_t*)0x7fff001fee93 = t540;
    *(uint8_t*)0x7fff001fee92 = t541;
    *(uint8_t*)0x7fff001fee91 = t542;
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
    *(uint8_t*)0x7fff001feecf = t543;
    *(uint8_t*)0x7fff001feece = t544;
    *(uint8_t*)0x7fff001feecd = t545;
    *(uint8_t*)0x7fff001feecc = t546;
    *(uint8_t*)0x7fff001feecb = t547;
    *(uint8_t*)0x7fff001feeca = t548;
    *(uint8_t*)0x7fff001feec9 = t549;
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
    *(uint8_t*)0x7fff001fee27 = t550;
    *(uint8_t*)0x7fff001fee26 = t551;
    *(uint8_t*)0x7fff001fee25 = t552;
    *(uint8_t*)0x7fff001fee24 = t553;
    *(uint8_t*)0x7fff001fee23 = t554;
    *(uint8_t*)0x7fff001fee22 = t555;
    *(uint8_t*)0x7fff001fee21 = t556;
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
    *(uint8_t*)0x7fff001fef2f = t557;
    *(uint8_t*)0x7fff001fef2e = t558;
    *(uint8_t*)0x7fff001fef2d = t559;
    *(uint8_t*)0x7fff001fef2c = t560;
    *(uint8_t*)0x7fff001fef2b = t561;
    *(uint8_t*)0x7fff001fef2a = t562;
    *(uint8_t*)0x7fff001fef29 = t563;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t564;
    *(uint8_t*)0x7fff001fef3e = t565;
    *(uint8_t*)0x7fff001fef3d = t566;
    *(uint8_t*)0x7fff001fef3c = t567;
    *(uint8_t*)0x7fff001fef3b = t568;
    *(uint8_t*)0x7fff001fef3a = t569;
    *(uint8_t*)0x7fff001fef39 = t570;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t571;
    *(uint8_t*)0x7fff001fef46 = t572;
    *(uint8_t*)0x7fff001fef45 = t573;
    *(uint8_t*)0x7fff001fef44 = t574;
    *(uint8_t*)0x7fff001fef43 = t575;
    *(uint8_t*)0x7fff001fef42 = t576;
    *(uint8_t*)0x7fff001fef41 = t577;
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
    *(uint8_t*)0x7fff001fef67 = t578;
    *(uint8_t*)0x7fff001fef66 = t579;
    *(uint8_t*)0x7fff001fef65 = t580;
    *(uint8_t*)0x7fff001fef64 = t581;
    *(uint8_t*)0x7fff001fef63 = t582;
    *(uint8_t*)0x7fff001fef62 = t583;
    *(uint8_t*)0x7fff001fef61 = t584;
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
    *(uint8_t*)0x7fff001fef97 = t585;
    *(uint8_t*)0x7fff001fef96 = t586;
    *(uint8_t*)0x7fff001fef95 = t587;
    *(uint8_t*)0x7fff001fef94 = t588;
    *(uint8_t*)0x7fff001fef93 = t589;
    *(uint8_t*)0x7fff001fef92 = t590;
    *(uint8_t*)0x7fff001fef91 = t591;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t592;
    *(uint8_t*)0x7fff001fef9e = t593;
    *(uint8_t*)0x7fff001fef9d = t594;
    *(uint8_t*)0x7fff001fef9c = t595;
    *(uint8_t*)0x7fff001fef9b = t596;
    *(uint8_t*)0x7fff001fef9a = t597;
    *(uint8_t*)0x7fff001fef99 = t598;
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
    *(uint8_t*)0x7fff001fefb7 = t599;
    *(uint8_t*)0x7fff001fefb6 = t600;
    *(uint8_t*)0x7fff001fefb5 = t601;
    *(uint8_t*)0x7fff001fefb4 = t602;
    *(uint8_t*)0x7fff001fefb3 = t603;
    *(uint8_t*)0x7fff001fefb2 = t604;
    *(uint8_t*)0x7fff001fefb1 = t605;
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

    // 0x1403cabf5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ada155: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ada166: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1406ecf2b: push rbp
    *(uint8_t*)0x7fff001fee37 = t578;
    *(uint8_t*)0x7fff001fee36 = t579;
    *(uint8_t*)0x7fff001fee35 = t580;
    *(uint8_t*)0x7fff001fee34 = t581;
    *(uint8_t*)0x7fff001fee33 = t582;
    *(uint8_t*)0x7fff001fee32 = t583;
    *(uint8_t*)0x7fff001fee31 = t584;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1406ecf64: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe907b3eefe33322e;

    // 0x1406ecf67: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2796;

    // 0x1406ecf6f: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2835;

    // 0x1406ecfae: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v2794;

    // 0x1406ecfb5: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v2907;

    // 0x1406ecff4: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2989;

    // 0x1406ed03e: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t606;
    *(uint8_t*)0x7fff001fee16 = t607;
    *(uint8_t*)0x7fff001fee15 = t608;
    *(uint8_t*)0x7fff001fee14 = t609;
    *(uint8_t*)0x7fff001fee13 = t610;
    *(uint8_t*)0x7fff001fee12 = t611;
    *(uint8_t*)0x7fff001fee11 = t612;
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x1406ed074: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t613;
    *(uint8_t*)0x7fff001fed2e = t614;
    *(uint8_t*)0x7fff001fed2d = t615;
    *(uint8_t*)0x7fff001fed2c = t616;
    *(uint8_t*)0x7fff001fed2b = t617;
    *(uint8_t*)0x7fff001fed2a = t618;
    *(uint8_t*)0x7fff001fed29 = t619;
    *(uint64_t*)0x7fff001fed28 = v3079;

    // 0x1406ed0d7: cmp r10, rcx
    *(bytes<0>*)<sym> = t620;

    // 0x1406ed0de: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x2;
    *(uint8_t*)0x7fff001fec8e = 0xb;
    *(uint8_t*)0x7fff001fec8d = 0xab;
    *(uint8_t*)0x7fff001fec8c = 0x1c;
    *(uint8_t*)0x7fff001fec8b = 0x7a;
    *(uint8_t*)0x7fff001fec8a = 0x3;
    *(uint8_t*)0x7fff001fec89 = 0xe0;
    *(uint64_t*)0x7fff001fec88 = v3283;

    // 0x1406ed0ea: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t621;
    *(uint8_t*)0x7fff001fecd6 = t622;
    *(uint8_t*)0x7fff001fecd5 = t623;
    *(uint8_t*)0x7fff001fecd4 = t624;
    *(uint8_t*)0x7fff001fecd3 = t625;
    *(uint8_t*)0x7fff001fecd2 = t626;
    *(uint8_t*)0x7fff001fecd1 = t627;
    *(uint64_t*)0x7fff001fecd0 = v3296;

    // 0x1406ed0f6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t628;
    *(uint8_t*)0x7fff001fedb6 = t629;
    *(uint8_t*)0x7fff001fedb5 = t630;
    *(uint8_t*)0x7fff001fedb4 = t631;
    *(uint8_t*)0x7fff001fedb3 = t632;
    *(uint8_t*)0x7fff001fedb2 = t633;
    *(uint8_t*)0x7fff001fedb1 = t634;
    *(uint64_t*)0x7fff001fedb0 = v3309;

    // 0x1406ed102: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t635;
    *(uint8_t*)0x7fff001fedee = t636;
    *(uint8_t*)0x7fff001feded = t637;
    *(uint8_t*)0x7fff001fedec = t638;
    *(uint8_t*)0x7fff001fedeb = t639;
    *(uint8_t*)0x7fff001fedea = t640;
    *(uint8_t*)0x7fff001fede9 = t641;
    *(uint64_t*)0x7fff001fede8 = v3322;

    // 0x1406ed10e: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x1;
    *(uint8_t*)0x7fff001fec83 = 0x40;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x3d;
    *(uint64_t*)0x7fff001fec80 = v3335;

    // 0x1406ed11d: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t642;
    *(uint8_t*)0x7fff001fecae = t643;
    *(uint8_t*)0x7fff001fecad = t644;
    *(uint8_t*)0x7fff001fecac = t645;
    *(uint8_t*)0x7fff001fecab = t646;
    *(uint8_t*)0x7fff001fecaa = t647;
    *(uint8_t*)0x7fff001feca9 = t648;
    *(uint64_t*)0x7fff001feca8 = v3348;

    // 0x1406ed12c: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v3361;

    // 0x1406ed13b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t649;
    *(uint8_t*)0x7fff001fed26 = t650;
    *(uint8_t*)0x7fff001fed25 = t651;
    *(uint8_t*)0x7fff001fed24 = t652;
    *(uint8_t*)0x7fff001fed23 = t653;
    *(uint8_t*)0x7fff001fed22 = t654;
    *(uint8_t*)0x7fff001fed21 = t655;
    *(uint64_t*)0x7fff001fed20 = v3374;

    // 0x1406ed14a: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v3387;

    // 0x1406ed159: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t656;
    *(uint8_t*)0x7fff001fec96 = t657;
    *(uint8_t*)0x7fff001fec95 = t658;
    *(uint8_t*)0x7fff001fec94 = t659;
    *(uint8_t*)0x7fff001fec93 = t660;
    *(uint8_t*)0x7fff001fec92 = t661;
    *(uint8_t*)0x7fff001fec91 = t662;
    *(uint64_t*)0x7fff001fec90 = v3400;

    // 0x1406ed168: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v3413;

    // 0x1406ed177: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t663;
    *(uint8_t*)0x7fff001fed9e = t664;
    *(uint8_t*)0x7fff001fed9d = t665;
    *(uint8_t*)0x7fff001fed9c = t666;
    *(uint8_t*)0x7fff001fed9b = t667;
    *(uint8_t*)0x7fff001fed9a = t668;
    *(uint8_t*)0x7fff001fed99 = t669;
    *(uint64_t*)0x7fff001fed98 = v3426;

    // 0x1406ed186: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = t670;
    *(uint8_t*)0x7fff001febce = t671;
    *(uint8_t*)0x7fff001febcd = t672;
    *(uint8_t*)0x7fff001febcc = t673;
    *(uint8_t*)0x7fff001febcb = t674;
    *(uint8_t*)0x7fff001febca = t675;
    *(uint8_t*)0x7fff001febc9 = t676;
    *(uint64_t*)0x7fff001febc8 = v3439;

    // 0x1406ed19b: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3454;

    // 0x1406ed1ac: and r13d, edi
    *(bytes<0>*)<sym> = t677;

    // 0x1406ed1bf: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3481;

    // 0x1406ed1e4: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = t678;
    *(uint8_t*)0x7fff001fed36 = t679;
    *(uint8_t*)0x7fff001fed35 = t680;
    *(uint8_t*)0x7fff001fed34 = t681;
    *(uint8_t*)0x7fff001fed33 = t682;
    *(uint8_t*)0x7fff001fed32 = t683;
    *(uint8_t*)0x7fff001fed31 = t684;
    *(uint64_t*)0x7fff001fed30 = v3472;

    // 0x1406ed21a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xffffffc000007fff;

    // 0x1406ed29c: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3604;

    // 0x1406ed31c: mov qword ptr [rbp - 0x120], r15
    *(uint64_t*)0x7fff001fed10 = v3888;

    // 0x1406ed336: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = t685;
    *(uint8_t*)0x7fff001fed5e = t686;
    *(uint8_t*)0x7fff001fed5d = t687;
    *(uint8_t*)0x7fff001fed5c = t688;
    *(uint8_t*)0x7fff001fed5b = t682;
    *(uint8_t*)0x7fff001fed5a = t683;
    *(uint8_t*)0x7fff001fed59 = t684;
    *(uint64_t*)0x7fff001fed58 = v3924;

    // 0x1406ed348: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3954;

    // 0x1406ed36c: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3986;

    // 0x1406ed389: mov qword ptr [rbp - 0x248], rdx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v4035;

    // 0x1406ed3a9: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v4008;

    // 0x1406ed3bf: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4071;

    // 0x1406ed3d8: cmp di, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ed3e1: cmp cx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ed40b: cmp bx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ed422: cmp r10w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ed42d: test esi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ed4b1: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4499;

    // 0x1406ed4be: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ed4c4: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x1406ed4fc: mov dword ptr [rbp - 0xc8], r11d
    *(uint32_t*)0x7fff001fed68 = 0x41f6;

    // 0x1406ed50f: mov qword ptr [rbp - 0x118], r14
    *(uint64_t*)0x7fff001fed18 = v4647;

    // 0x1406ed519: mov dword ptr [rbp - 0xf8], eax
    *(uint32_t*)0x7fff001fed38 = 0x8b;

    // 0x1406ed52f: cmp di, r10w
    *(bytes<0>*)<sym> = 0x2000;

    // 0x1406ed539: cmp r14w, r10w
    *(bytes<0>*)<sym> = 0x4000;

    // 0x1406ed544: mov dword ptr [rbp - 0xcc], edi
    *(uint32_t*)0x7fff001fed64 = 0x1;

    // 0x1406ed551: cmp r9w, r12w
    *(bytes<0>*)<sym> = 0x12cf;

    // 0x1406ed563: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ed56a: test ecx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ed57d: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v4821;

    // 0x1406ed5ad: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4917;

    // 0x1406ed5f4: mov qword ptr [rbp - 0x150], r11
    *(uint64_t*)0x7fff001fece0 = v5035;

    // 0x1406ed606: mov qword ptr [rbp - 0x148], r11
    *(uint64_t*)0x7fff001fece8 = v5062;

    // 0x1406ed61a: cmp r9w, ax
    *(bytes<0>*)<sym> = 0xba61;

    // 0x1406ed625: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v5109;

    // 0x1406ed65a: mov dword ptr [rbp - 0xc4], r10d
    *(uint32_t*)0x7fff001fed6c = 0x3e469b;

    // 0x1406ed66a: mov dword ptr [rbp - 0x158], r10d
    *(uint32_t*)0x7fff001fecd8 = 0x469b;

    // 0x1406ed688: cmp r11w, cx
    *(bytes<0>*)<sym> = 0x3698;

    // 0x1406ed693: test edi, 0x7fff
    *(bytes<0>*)<sym> = 0x4968;

    // 0x1406ed6a3: test ebx, 0x7fff
    *(bytes<0>*)<sym> = 0x7d33;

    // 0x1406ed6b5: cmp r15w, cx
    *(bytes<0>*)<sym> = 0xfd33;

    // 0x1406ed721: cmp r13w, ax
    *(bytes<0>*)<sym> = 0xfcea;

    // 0x1406ed74b: cmp r8w, ax
    *(bytes<0>*)<sym> = 0x2000;

    // 0x1406ed7bd: cmp dword ptr [rbp - 0x158], 0x3e0a
    *(bytes<0>*)<sym> = 0x891;

    // 0x1406ed7db: cmp di, si
    *(bytes<0>*)<sym> = 0xf76f;

    // 0x1406ed7e8: test cx, cx
    *(bytes<0>*)<sym> = 0x22;

    // 0x1406ed7f0: cmp ax, si
    *(bytes<0>*)<sym> = 0xffde;

    // 0x1406ed813: cmp r10w, ax
    *(bytes<0>*)<sym> = 0x5050;

    // 0x1406ed819: cmp r10w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ed87a: cmp bx, di
    *(bytes<0>*)<sym> = 0x22bd;

    // 0x1406ed894: cmp di, si
    *(bytes<0>*)<sym> = 0x1192;

    // 0x1406ed8f1: cmp dx, cx
    *(bytes<0>*)<sym> = 0x9c00;

    // 0x1406ed902: cmp si, bx
    *(bytes<0>*)<sym> = 0x1bf;

    // 0x1406ed91f: test esi, 0x7fff
    *(bytes<0>*)<sym> = 0x12df;

    // 0x1406ed965: cmp rcx, rax
    *(bytes<0>*)<sym> = t689;

    // 0x1406ed968: adc esi, 0
    *(bytes<0>*)<sym> = t690;

    // 0x1406ed972: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t691;
    *(uint8_t*)0x7fff001fed9e = t692;
    *(uint8_t*)0x7fff001fed9d = t693;
    *(uint8_t*)0x7fff001fed9c = t694;
    *(uint8_t*)0x7fff001fed9b = t695;
    *(uint8_t*)0x7fff001fed9a = t696;
    *(uint8_t*)0x7fff001fed99 = t697;
    *(uint64_t*)0x7fff001fed98 = v6376;

    // 0x1406ed9c3: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t698;
    *(uint8_t*)0x7fff001fedae = t699;
    *(uint8_t*)0x7fff001fedad = t700;
    *(uint8_t*)0x7fff001fedac = t701;
    *(uint8_t*)0x7fff001fedab = t702;
    *(uint8_t*)0x7fff001fedaa = t703;
    *(uint8_t*)0x7fff001feda9 = t704;
    *(uint64_t*)0x7fff001feda8 = v6444;

    // 0x1406ed9e0: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ed9e3: adc esi, r8d
    *(bytes<0>*)<sym> = t705;

    // 0x1406eda03: cmp rcx, rdx
    *(bytes<0>*)<sym> = v6526;

    // 0x1406eda06: adc r8d, 0
    *(bytes<0>*)<sym> = t706;

    // 0x1406eda4d: cmp r8b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406eda55: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0x3;

    // 0x1406eda9b: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v6776;

    // 0x1406edac5: cmp r11b, r8b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x1406edad0: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x1406edaf3: mov qword ptr [rbp - 0x148], r13
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0xed;
    *(uint8_t*)0x7fff001fecea = 0x68;
    *(uint8_t*)0x7fff001fece9 = 0x54;
    *(uint64_t*)0x7fff001fece8 = v6720;

    // 0x1406edb1f: cmp r10b, r14b
    *(bytes<0>*)<sym> = 0xff;

    // 0x1406edb31: test r13b, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x1406edb3f: cmp r12b, r14b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x1406edb4b: test cl, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x1406edb7e: mov byte ptr [rdi + rsi], al
    *(uint8_t*)0x0 = 0x0;

    // 0x1406edc8d: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v7376;

    // 0x1406edce3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8989c3293080a42d;

    // 0x1406edd1b: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v7611;

    // 0x1406edd2f: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v7239;

    // 0x1406edd5b: cmp bx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406edd69: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406edd7d: cmp r8w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406edd84: cmp r8w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406eddcf: cmp di, 1
    *(bytes<0>*)<sym> = 0x67ca;

    // 0x1406edde7: cmp si, 1
    *(bytes<0>*)<sym> = 0x77de;

    // 0x1406eddfa: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x49;
    *(uint8_t*)0x7fff001fecda = 0x6f;
    *(uint8_t*)0x7fff001fecd9 = 0xe7;
    *(uint64_t*)0x7fff001fecd8 = v7975;

    // 0x1406ede01: mov dword ptr [r9 + r10], r8d
    *(uint32_t*)0x7fff001fed08 = 0x496fe7cb;

    // 0x1406ede54: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v7562;

    // 0x1406ede99: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x7f;
    *(uint8_t*)0x7fff001fec14 = 0xff;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x1f;
    *(uint8_t*)0x7fff001fec11 = 0xec;
    *(uint64_t*)0x7fff001fec10 = v8152;

    // 0x1406edec7: mov qword ptr [rbp - 0x218], r8
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x1;
    *(uint8_t*)0x7fff001fec1b = 0x40;
    *(uint8_t*)0x7fff001fec1a = 0x1b;
    *(uint8_t*)0x7fff001fec19 = 0xd;
    *(uint64_t*)0x7fff001fec18 = v8200;

    // 0x1406edfb0: mov qword ptr [rbp - 0x210], r15
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v8465;

    // 0x1406edfba: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = t707;
    *(uint8_t*)0x7fff001fece6 = t708;
    *(uint8_t*)0x7fff001fece5 = t709;
    *(uint8_t*)0x7fff001fece4 = t710;
    *(uint8_t*)0x7fff001fece3 = t711;
    *(uint8_t*)0x7fff001fece2 = t712;
    *(uint8_t*)0x7fff001fece1 = t713;
    *(uint64_t*)0x7fff001fece0 = v8480;

    // 0x1406ee00f: cmp r11, rcx
    *(bytes<0>*)<sym> = t714;

    // 0x1406ee01e: and ecx, ebx
    *(bytes<0>*)<sym> = t715;

    // 0x1406ee023: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t716;
    *(uint8_t*)0x7fff001fed96 = t717;
    *(uint8_t*)0x7fff001fed95 = t718;
    *(uint8_t*)0x7fff001fed94 = t719;
    *(uint8_t*)0x7fff001fed93 = t720;
    *(uint8_t*)0x7fff001fed92 = t721;
    *(uint8_t*)0x7fff001fed91 = t722;
    *(uint64_t*)0x7fff001fed90 = v8599;

    // 0x1406ee0dc: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v8815;

    // 0x1406ee106: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ee14b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ee18e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ee1c0: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v9083;

    // 0x1406ee1d1: mov qword ptr [rbp - 0x238], r14
    *(uint8_t*)0x7fff001febff = 0x5a;
    *(uint8_t*)0x7fff001febfe = 0xc4;
    *(uint8_t*)0x7fff001febfd = 0x83;
    *(uint8_t*)0x7fff001febfc = 0x6;
    *(uint8_t*)0x7fff001febfb = 0xb7;
    *(uint8_t*)0x7fff001febfa = 0x9d;
    *(uint8_t*)0x7fff001febf9 = 0xf0;
    *(uint64_t*)0x7fff001febf8 = v9112;

    // 0x1406ee222: mov qword ptr [rbp - 0x230], rbx
    *(uint8_t*)0x7fff001fec07 = t723;
    *(uint8_t*)0x7fff001fec06 = t724;
    *(uint8_t*)0x7fff001fec05 = t725;
    *(uint8_t*)0x7fff001fec04 = t726;
    *(uint8_t*)0x7fff001fec03 = t727;
    *(uint8_t*)0x7fff001fec02 = t728;
    *(uint8_t*)0x7fff001fec01 = t729;
    *(uint64_t*)0x7fff001fec00 = v9209;

    // 0x1406ee237: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v9233;

    // 0x1406ee23e: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v8845;

    // 0x1406ee2cf: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v9424;

    // 0x1406ee2e9: cmp r15, rcx
    *(bytes<0>*)<sym> = t730;

    // 0x1406ee32e: cmp r12, rcx
    *(bytes<0>*)<sym> = t731;

    // 0x1406ee36e: cmp r13, rcx
    *(bytes<0>*)<sym> = t732;

    // 0x1406ee379: and ecx, r14d
    *(bytes<0>*)<sym> = t733;

    // 0x1406ee3ad: mov qword ptr [rbp - 0x228], r15
    *(uint8_t*)0x7fff001fec0f = t734;
    *(uint8_t*)0x7fff001fec0e = t735;
    *(uint8_t*)0x7fff001fec0d = t736;
    *(uint8_t*)0x7fff001fec0c = t737;
    *(uint8_t*)0x7fff001fec0b = t738;
    *(uint8_t*)0x7fff001fec0a = t739;
    *(uint8_t*)0x7fff001fec09 = t740;
    *(uint64_t*)0x7fff001fec08 = v9694;

    // 0x1406ee3f1: mov qword ptr [rbp - 0x108], r14
    *(uint64_t*)0x7fff001fed28 = v9643;

    // 0x1406ee3ff: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t741;
    *(uint8_t*)0x7fff001fed26 = t742;
    *(uint8_t*)0x7fff001fed25 = t743;
    *(uint8_t*)0x7fff001fed24 = t744;
    *(uint8_t*)0x7fff001fed23 = t745;
    *(uint8_t*)0x7fff001fed22 = t746;
    *(uint8_t*)0x7fff001fed21 = t747;
    *(uint64_t*)0x7fff001fed20 = v9821;

    // 0x1406ee493: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v9961;

    // 0x1406ee4c9: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t748;
    *(uint8_t*)0x7fff001fecd6 = t749;
    *(uint8_t*)0x7fff001fecd5 = t750;
    *(uint8_t*)0x7fff001fecd4 = t751;
    *(uint8_t*)0x7fff001fecd3 = t752;
    *(uint8_t*)0x7fff001fecd2 = t753;
    *(uint8_t*)0x7fff001fecd1 = t754;
    *(uint64_t*)0x7fff001fecd0 = v10027;

    // 0x1406ee4da: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v10053;

    // 0x1406ee534: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v10148;

    // 0x1406ee62a: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = t755;
    *(uint8_t*)0x7fff001fec56 = t756;
    *(uint8_t*)0x7fff001fec55 = t757;
    *(uint8_t*)0x7fff001fec54 = t758;
    *(uint8_t*)0x7fff001fec53 = t759;
    *(uint8_t*)0x7fff001fec52 = t760;
    *(uint8_t*)0x7fff001fec51 = t761;
    *(uint64_t*)0x7fff001fec50 = v10435;

    // 0x1406ee662: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t762;
    *(uint8_t*)0x7fff001fec5e = t763;
    *(uint8_t*)0x7fff001fec5d = t764;
    *(uint8_t*)0x7fff001fec5c = t765;
    *(uint8_t*)0x7fff001fec5b = t766;
    *(uint8_t*)0x7fff001fec5a = t767;
    *(uint8_t*)0x7fff001fec59 = t768;
    *(uint64_t*)0x7fff001fec58 = v10491;

    // 0x1406ee6c4: mov qword ptr [rbp - 0x1f8], r9
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v10579;

    // 0x1406ee6dc: mov qword ptr [rbp - 0x200], rdi
    *(uint8_t*)0x7fff001fec37 = t769;
    *(uint8_t*)0x7fff001fec36 = t770;
    *(uint8_t*)0x7fff001fec35 = t771;
    *(uint8_t*)0x7fff001fec34 = t772;
    *(uint8_t*)0x7fff001fec33 = t773;
    *(uint8_t*)0x7fff001fec32 = t774;
    *(uint8_t*)0x7fff001fec31 = t775;
    *(uint64_t*)0x7fff001fec30 = v10600;

    // 0x1406ee6e6: mov qword ptr [rbp - 0x1f0], r9
    *(uint8_t*)0x7fff001fec47 = t776;
    *(uint8_t*)0x7fff001fec46 = t777;
    *(uint8_t*)0x7fff001fec45 = t778;
    *(uint8_t*)0x7fff001fec44 = t779;
    *(uint8_t*)0x7fff001fec43 = t780;
    *(uint8_t*)0x7fff001fec42 = t781;
    *(uint8_t*)0x7fff001fec41 = t782;
    *(uint64_t*)0x7fff001fec40 = v10619;

    // 0x1406ee712: cmp r11b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ee71d: cmp sil, bl
    *(bytes<0>*)<sym> = 0xf9;

    // 0x1406ee752: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ee75c: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ee76a: cmp r13b, bl
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1406ee776: test dil, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x1406ee797: mov dword ptr [rbp - 0x17c], eax
    *(uint8_t*)0x7fff001fecb7 = 0xf0;
    *(uint8_t*)0x7fff001fecb6 = 0x94;
    *(uint8_t*)0x7fff001fecb5 = 0x19;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint32_t*)0x7fff001fecb4 = 0xf0941900;

    // 0x1406ee7f1: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0xf6;
    *(uint8_t*)0x7fff001fed06 = 0xa8;
    *(uint8_t*)0x7fff001fed05 = 0xe3;
    *(uint8_t*)0x7fff001fed04 = 0xc0;
    *(uint64_t*)0x7fff001fed00 = v11035;

    // 0x1406ee848: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v11148;

    // 0x1406ee85a: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v11170;

    // 0x1406ee86a: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v11190;

    // 0x1406ee88b: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v11235;

    // 0x1406ee89f: cmp r14b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ee8a6: cmp bl, al
    *(bytes<0>*)<sym> = 0xf9;

    // 0x1406ee8ac: cmp bl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ee8d0: cmp dil, al
    *(bytes<0>*)<sym> = 0xf9;

    // 0x1406ee8f6: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1406ee900: cmp al, r13b
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1406ee90a: test r9b, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x1406ee918: cmp al, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ee928: cmp bl, r13b
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1406ee92e: test r8b, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x1406ee964: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v11643;

    // 0x1406ee994: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v11681;

    // 0x1406ee9ad: cmp si, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ee9b6: cmp bx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ee9ef: cmp ax, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ee9f9: test r11d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406eea09: cmp si, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406eea14: test ecx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406eea9a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v12151;

    // 0x1406eeaa7: mov dword ptr [rbp - 0x90], eax
    *(uint32_t*)0x7fff001feda0 = 0x6a;

    // 0x1406eeb0f: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v12348;

    // 0x1406eebba: cmp word ptr [rbp - 0x48], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406eebc7: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v12628;

    // 0x1406eebe9: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v12656;

    // 0x1406eec0e: cmp word ptr [rbp - 0x60], si
    *(bytes<0>*)<sym> = 0xf900;

    // 0x1406eec46: cmp cx, si
    *(bytes<0>*)<sym> = 0xfb80;

    // 0x1406eec65: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v12860;

    // 0x1406eec8d: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v12914;

    // 0x1406eeca7: cmp cx, si
    *(bytes<0>*)<sym> = 0xda61;

    // 0x1406eecb9: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v12990;

    // 0x1406eecbf: cmp ax, si
    *(bytes<0>*)<sym> = 0xf5d4;

    // 0x1406eed3d: cmp word ptr [rbp - 0x68], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406eed46: test dword ptr [rbp - 0xb4], 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406eed89: cmp r13w, r14w
    *(bytes<0>*)<sym> = 0xf3b5;

    // 0x1406eed97: cmp r8w, word ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0x2c00;

    // 0x1406eeda4: cmp r13w, r8w
    *(bytes<0>*)<sym> = 0xf700;

    // 0x1406eedb1: cmp cx, word ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = 0xf300;

    // 0x1406eedbc: cmp di, cx
    *(bytes<0>*)<sym> = 0xe600;

    // 0x1406eedc7: cmp r8w, di
    *(bytes<0>*)<sym> = 0x3043;

    // 0x1406eee11: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v13507;

    // 0x1406eee2b: test r9d, 0x7fff
    *(bytes<0>*)<sym> = 0x41f6;

    // 0x1406eee45: cmp r8w, cx
    *(bytes<0>*)<sym> = 0xbe0a;

    // 0x1406eee50: cmp ax, cx
    *(bytes<0>*)<sym> = 0xfe18;

    // 0x1406eee56: test esi, 0x7fff
    *(bytes<0>*)<sym> = 0x1e8;

    // 0x1406eee75: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v13683;

    // 0x1406eef2b: mov dword ptr [rbp - 0xa8], r8d
    *(uint32_t*)0x7fff001fed88 = 0x42;

    // 0x1406eefb0: mov dword ptr [rbp - 0xb0], ebx
    *(uint32_t*)0x7fff001fed80 = 0x22200;

    // 0x1406eefc6: cmp cx, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406eefd1: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v14223;

    // 0x1406eefea: mov qword ptr [rbp - 0x1c8], r12
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x7b;
    *(uint8_t*)0x7fff001fec69 = 0xb;
    *(uint64_t*)0x7fff001fec68 = v13721;

    // 0x1406eeffc: mov dword ptr [rbp - 0x178], ecx
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x4;
    *(uint32_t*)0x7fff001fecb8 = 0x4;

    // 0x1406ef01d: mov dword ptr [rbp - 0xbc], edx
    *(uint32_t*)0x7fff001fed74 = 0xf6;

    // 0x1406ef02b: cmp di, dx
    *(bytes<0>*)<sym> = 0x9537;

    // 0x1406ef031: mov dword ptr [rbp - 0xb8], ecx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1406ef03a: cmp si, dx
    *(bytes<0>*)<sym> = 0xea7e;

    // 0x1406ef04f: mov dword ptr [rbp - 0xb4], ecx
    *(uint32_t*)0x7fff001fed7c = 0x7c01;

    // 0x1406ef060: mov dword ptr [rbp - 0xac], ecx
    *(uint32_t*)0x7fff001fed84 = 0x7bfd;

    // 0x1406ef078: mov dword ptr [rbp - 0x174], edi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint32_t*)0x7fff001fecbc = 0x0;

    // 0x1406ef084: cmp word ptr [rbp - 0x10], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ef08f: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v14493;

    // 0x1406ef0e7: mov dword ptr [rbp - 0x58], r14d
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1406ef0f0: mov dword ptr [rbp - 0xa4], ebx
    *(uint32_t*)0x7fff001fed8c = 0xe60;

    // 0x1406ef10c: cmp word ptr [rbp - 0xe0], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ef11e: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ef124: mov dword ptr [rbp - 0xe0], ecx
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1406ef14e: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0xa46;

    // 0x1406ef15d: cmp ax, word ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0xd800;

    // 0x1406ef164: mov dword ptr [rbp - 0x64], ecx
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x1406ef16e: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1406ef181: mov dword ptr [rbp - 8], eax
    *(uint32_t*)0x7fff001fee28 = 0xe60;

    // 0x1406ef195: cmp ax, word ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ef1d9: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v15005;

    // 0x1406ef1f2: cmp word ptr [rbp - 0xbc], cx
    *(bytes<0>*)<sym> = 0x84f5;

    // 0x1406ef20d: test r9d, 0x7fff
    *(bytes<0>*)<sym> = 0x7b0b;

    // 0x1406ef21e: cmp ax, cx
    *(bytes<0>*)<sym> = 0xfffc;

    // 0x1406ef231: test eax, 0x7fff
    *(bytes<0>*)<sym> = 0x7ffc;

    // 0x1406ef263: cmp dx, word ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0xe200;

    // 0x1406ef276: cmp word ptr [rbp - 0x38], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ef27e: cmp r10w, word ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ef28d: cmp cx, r10w
    *(bytes<0>*)<sym> = 0xe60;

    // 0x1406ef2ea: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x18d0;

    // 0x1406ef2f9: test edi, 0x7fff
    *(bytes<0>*)<sym> = 0x6730;

    // 0x1406ef309: cmp ax, r8w
    *(bytes<0>*)<sym> = 0xb9a0;

    // 0x1406ef310: test edx, 0x7fff
    *(bytes<0>*)<sym> = 0x4660;

    // 0x1406ef3b4: cmp di, r14w
    *(bytes<0>*)<sym> = 0xdd43;

    // 0x1406ef3b8: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v15679;

    // 0x1406ef3d4: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v15768;

    // 0x1406ef3db: mov dword ptr [rbp - 0x60], edx
    *(uint32_t*)0x7fff001fedd0 = 0x252d;

    // 0x1406ef3e8: cmp si, dx
    *(bytes<0>*)<sym> = 0xee6e;

    // 0x1406ef3ee: test ecx, 0x7fff
    *(bytes<0>*)<sym> = 0x1192;

    // 0x1406ef401: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0xf8;

    // 0x1406ef416: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v15894;

    // 0x1406ef42e: mov dword ptr [rbp - 0x14], ecx
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x1406ef46e: mov dword ptr [rbp - 0x80], edx
    *(uint32_t*)0x7fff001fedb0 = 0x28;

    // 0x1406ef484: mov dword ptr [rbp - 0x6c], r14d
    *(uint32_t*)0x7fff001fedc4 = 0x6a;

    // 0x1406ef48e: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v16065;

    // 0x1406ef497: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v16000;

    // 0x1406ef4a3: mov dword ptr [rbp - 0x70], esi
    *(uint32_t*)0x7fff001fedc0 = 0x11;

    // 0x1406ef4ab: mov dword ptr [rbp - 0xe8], edx
    *(uint32_t*)0x7fff001fed48 = 0x27;

    // 0x1406ef4b1: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v16118;

    // 0x1406ef4c7: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v16161;

    // 0x1406ef4f0: mov dword ptr [rbp - 0xf0], ecx
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1406ef50e: mov dword ptr [rbp - 0x130], eax
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x8;
    *(uint8_t*)0x7fff001fed01 = 0x13;
    *(uint32_t*)0x7fff001fed00 = 0x81300;

    // 0x1406ef52d: mov dword ptr [rbp - 0x68], edi
    *(uint32_t*)0x7fff001fedc8 = 0x5b;

    // 0x1406ef539: cmp word ptr [rbp - 0x40], r11w
    *(bytes<0>*)<sym> = 0xec00;

    // 0x1406ef542: mov dword ptr [rbp - 0xc0], r12d
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1406ef54f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v16363;

    // 0x1406ef560: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v16396;

    // 0x1406ef569: cmp r11w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ef572: mov dword ptr [rbp - 0x140], ecx
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x1406ef5b9: mov dword ptr [rbp - 0x2c], r11d
    *(uint32_t*)0x7fff001fee04 = 0x1aac;

    // 0x1406ef5c9: mov dword ptr [rbp - 0x78], r15d
    *(uint32_t*)0x7fff001fedb8 = 0x1400;

    // 0x1406ef5da: mov dword ptr [rbp - 0x40], r8d
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1406ef5e1: cmp word ptr [rbp - 0xf0], di
    *(bytes<0>*)<sym> = 0xec00;

    // 0x1406ef5ec: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v16613;

    // 0x1406ef5f6: cmp r15w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ef617: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0xe36;

    // 0x1406ef62e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v16700;

    // 0x1406ef643: mov dword ptr [rbp - 0x28], r11d
    *(uint32_t*)0x7fff001fee08 = 0xd56;

    // 0x1406ef652: shr dword ptr [rbp - 0x38], 7
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1406ef66e: cmp dx, r14w
    *(bytes<0>*)<sym> = 0xe400;

    // 0x1406ef6bd: cmp ax, r9w
    *(bytes<0>*)<sym> = 0xef6b;

    // 0x1406ef6c5: cmp di, word ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x1880;

    // 0x1406ef6d1: cmp r10w, di
    *(bytes<0>*)<sym> = 0x1300;

    // 0x1406ef6ef: mov qword ptr [r11 + rdi], r9
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x40;
    *(uint8_t*)0x7fff001fec7a = 0x1b;
    *(uint8_t*)0x7fff001fec79 = 0xd;
    *(uint64_t*)0x7fff001fec78 = v16996;

    // 0x1406ef6f9: cmp ax, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ef702: cmp word ptr [rbp - 0x2c], r10w
    *(bytes<0>*)<sym> = 0xec95;

    // 0x1406ef74f: cmp word ptr [rbp - 0x40], si
    *(bytes<0>*)<sym> = 0xf2aa;

    // 0x1406ef75a: test edx, 0x7fff
    *(bytes<0>*)<sym> = 0xd56;

    // 0x1406ef769: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ef77a: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001fee47 = t783;
    *(uint8_t*)0x7fff001fee46 = t784;
    *(uint8_t*)0x7fff001fee45 = t785;
    *(uint8_t*)0x7fff001fee44 = t786;
    *(uint8_t*)0x7fff001fee43 = t787;
    *(uint8_t*)0x7fff001fee42 = t788;
    *(uint8_t*)0x7fff001fee41 = t789;
    *(uint64_t*)0x7fff001fee40 = v17232;

    // 0x1406ef784: mov qword ptr [rsi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t790;
    *(uint8_t*)0x7fff001fee4e = t791;
    *(uint8_t*)0x7fff001fee4d = t792;
    *(uint8_t*)0x7fff001fee4c = t793;
    *(uint8_t*)0x7fff001fee4b = t794;
    *(uint8_t*)0x7fff001fee4a = t795;
    *(uint8_t*)0x7fff001fee49 = t796;
    *(uint64_t*)0x7fff001fee48 = v17245;

    // 0x1406ef78f: mov qword ptr [rsi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t797;
    *(uint8_t*)0x7fff001fee76 = t798;
    *(uint8_t*)0x7fff001fee75 = t799;
    *(uint8_t*)0x7fff001fee74 = t800;
    *(uint8_t*)0x7fff001fee73 = t801;
    *(uint8_t*)0x7fff001fee72 = t802;
    *(uint8_t*)0x7fff001fee71 = t803;
    *(uint64_t*)0x7fff001fee70 = v17258;

    // 0x1406ef79a: mov qword ptr [rsi + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t804;
    *(uint8_t*)0x7fff001fee96 = t805;
    *(uint8_t*)0x7fff001fee95 = t806;
    *(uint8_t*)0x7fff001fee94 = t807;
    *(uint8_t*)0x7fff001fee93 = t808;
    *(uint8_t*)0x7fff001fee92 = t809;
    *(uint8_t*)0x7fff001fee91 = t810;
    *(uint64_t*)0x7fff001fee90 = v17271;

    // 0x1406ef7a1: test r12d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ef812: cmp dil, bl
    *(bytes<0>*)<sym> = 0xfe;

    // 0x1406ef81d: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ef852: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0xff;

    // 0x1406ef85c: test r14b, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x1406ef86a: cmp r11b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ef875: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ef94a: mov qword ptr [rcx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t811;
    *(uint8_t*)0x7fff001fef2e = t812;
    *(uint8_t*)0x7fff001fef2d = t813;
    *(uint8_t*)0x7fff001fef2c = t814;
    *(uint8_t*)0x7fff001fef2b = t815;
    *(uint8_t*)0x7fff001fef2a = t816;
    *(uint8_t*)0x7fff001fef29 = t817;
    *(uint64_t*)0x7fff001fef28 = v17871;

    // 0x1406efae1: cmp r10, r8
    *(bytes<0>*)<sym> = v18311;

    // 0x1406efaef: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v17981;

    // 0x1406efaf7: cmp r8, rsi
    *(bytes<0>*)<sym> = v18313;

    // 0x1406efafd: mov qword ptr [r12 + 0x108], rcx
    *(uint64_t*)0x7fff001fef48 = v18141;

    // 0x1406efb54: cmp r10, rdi
    *(bytes<0>*)<sym> = v18419;

    // 0x1406efb5a: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t818;
    *(uint8_t*)0x7fff001fef66 = t819;
    *(uint8_t*)0x7fff001fef65 = t820;
    *(uint8_t*)0x7fff001fef64 = t821;
    *(uint8_t*)0x7fff001fef63 = t822;
    *(uint8_t*)0x7fff001fef62 = t823;
    *(uint8_t*)0x7fff001fef61 = t824;
    *(uint64_t*)0x7fff001fef60 = v18301;

    // 0x1406efb62: cmp rdi, rsi
    *(bytes<0>*)<sym> = v18421;

    // 0x1406efbe8: mov qword ptr [r12 + 0x128], rcx
    *(uint64_t*)0x7fff001fef68 = v18666;

    // 0x1406efca3: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t825;
    *(uint8_t*)0x7fff001fefb6 = t826;
    *(uint8_t*)0x7fff001fefb5 = t827;
    *(uint8_t*)0x7fff001fefb4 = t828;
    *(uint8_t*)0x7fff001fefb3 = t829;
    *(uint8_t*)0x7fff001fefb2 = t830;
    *(uint8_t*)0x7fff001fefb1 = t831;
    *(uint64_t*)0x7fff001fefb0 = v18915;

    // 0x1406efd6e: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t832;
    *(uint8_t*)0x7fff001fefde = t833;
    *(uint8_t*)0x7fff001fefdd = t834;
    *(uint8_t*)0x7fff001fefdc = t835;
    *(uint8_t*)0x7fff001fefdb = t836;
    *(uint8_t*)0x7fff001fefda = t837;
    *(uint8_t*)0x7fff001fefd9 = t838;
    *(uint64_t*)0x7fff001fefd8 = v19152;

    // 0x140ac1009: push rbp
    *(uint8_t*)0x7fff001fee37 = t839;
    *(uint8_t*)0x7fff001fee36 = t840;
    *(uint8_t*)0x7fff001fee35 = t841;
    *(uint8_t*)0x7fff001fee34 = t842;
    *(uint8_t*)0x7fff001fee33 = t843;
    *(uint8_t*)0x7fff001fee32 = t844;
    *(uint8_t*)0x7fff001fee31 = t845;
    *(uint64_t*)0x7fff001fee30 = v19373;

    // 0x140ac1018: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t846;
    *(uint8_t*)0x7fff001fed9e = t847;
    *(uint8_t*)0x7fff001fed9d = t848;
    *(uint8_t*)0x7fff001fed9c = t849;
    *(uint8_t*)0x7fff001fed9b = t850;
    *(uint8_t*)0x7fff001fed9a = t851;
    *(uint8_t*)0x7fff001fed99 = t852;
    *(uint64_t*)0x7fff001fed98 = v19400;

    // 0x140ac1046: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v19428;

    // 0x140ac1066: cmp r11, rdi
    *(bytes<0>*)<sym> = t853;

    // 0x140ac1075: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t854;
    *(uint8_t*)0x7fff001fedd6 = t855;
    *(uint8_t*)0x7fff001fedd5 = t856;
    *(uint8_t*)0x7fff001fedd4 = t857;
    *(uint8_t*)0x7fff001fedd3 = t858;
    *(uint8_t*)0x7fff001fedd2 = t859;
    *(uint8_t*)0x7fff001fedd1 = t860;
    *(uint64_t*)0x7fff001fedd0 = v19486;

    // 0x140ac1085: cmp r11, rdi
    *(bytes<0>*)<sym> = t861;

    // 0x140ac108b: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v19516;

    // 0x140ac109b: cmp r11, rdi
    *(bytes<0>*)<sym> = t862;

    // 0x140ac10a2: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v19546;

    // 0x140ac10b3: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t863;
    *(uint8_t*)0x7fff001fedde = t864;
    *(uint8_t*)0x7fff001feddd = t865;
    *(uint8_t*)0x7fff001feddc = t866;
    *(uint8_t*)0x7fff001feddb = t867;
    *(uint8_t*)0x7fff001fedda = t868;
    *(uint8_t*)0x7fff001fedd9 = t869;
    *(uint64_t*)0x7fff001fedd8 = v19559;

    // 0x140ac10bd: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v18348;

    // 0x140ac10c9: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t870;
    *(uint8_t*)0x7fff001fed56 = t871;
    *(uint8_t*)0x7fff001fed55 = t872;
    *(uint8_t*)0x7fff001fed54 = t873;
    *(uint8_t*)0x7fff001fed53 = t874;
    *(uint8_t*)0x7fff001fed52 = t875;
    *(uint8_t*)0x7fff001fed51 = t876;
    *(uint64_t*)0x7fff001fed50 = v19610;

    // 0x140ac10d5: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t877;
    *(uint8_t*)0x7fff001fedce = t878;
    *(uint8_t*)0x7fff001fedcd = t879;
    *(uint8_t*)0x7fff001fedcc = t880;
    *(uint8_t*)0x7fff001fedcb = t881;
    *(uint8_t*)0x7fff001fedca = t882;
    *(uint8_t*)0x7fff001fedc9 = t883;
    *(uint64_t*)0x7fff001fedc8 = v19623;

    // 0x140ac10e1: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v19636;

    // 0x140ac10f0: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t884;
    *(uint8_t*)0x7fff001fed4e = t885;
    *(uint8_t*)0x7fff001fed4d = t886;
    *(uint8_t*)0x7fff001fed4c = t887;
    *(uint8_t*)0x7fff001fed4b = t888;
    *(uint8_t*)0x7fff001fed4a = t889;
    *(uint8_t*)0x7fff001fed49 = t890;
    *(uint64_t*)0x7fff001fed48 = v19649;

    // 0x140ac10ff: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v19662;

    // 0x140ac110e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v19675;

    // 0x140ac111d: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t891;
    *(uint8_t*)0x7fff001fed36 = t892;
    *(uint8_t*)0x7fff001fed35 = t893;
    *(uint8_t*)0x7fff001fed34 = t894;
    *(uint8_t*)0x7fff001fed33 = t895;
    *(uint8_t*)0x7fff001fed32 = t896;
    *(uint8_t*)0x7fff001fed31 = t897;
    *(uint64_t*)0x7fff001fed30 = v19688;

    // 0x140ac112c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v19701;

    // 0x140ac113b: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t898;
    *(uint8_t*)0x7fff001fede6 = t899;
    *(uint8_t*)0x7fff001fede5 = t900;
    *(uint8_t*)0x7fff001fede4 = t901;
    *(uint8_t*)0x7fff001fede3 = t902;
    *(uint8_t*)0x7fff001fede2 = t903;
    *(uint8_t*)0x7fff001fede1 = t904;
    *(uint64_t*)0x7fff001fede0 = v19714;

    // 0x140ac1147: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t905;
    *(uint8_t*)0x7fff001fed26 = t906;
    *(uint8_t*)0x7fff001fed25 = t907;
    *(uint8_t*)0x7fff001fed24 = t908;
    *(uint8_t*)0x7fff001fed23 = t909;
    *(uint8_t*)0x7fff001fed22 = t910;
    *(uint8_t*)0x7fff001fed21 = t911;
    *(uint64_t*)0x7fff001fed20 = v19727;

    // 0x140ac1169: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v19748;

    // 0x140ac11fa: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v19921;

    // 0x140ac1211: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v19742;

    // 0x140ac1237: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v19903;

    // 0x140ac124e: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v20032;

    // 0x140ac1298: cmp r15, rax
    *(bytes<0>*)<sym> = 0x54510e85cdf5dda8;

    // 0x140ac129e: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v20136;

    // 0x140ac12b6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v20153;

    // 0x140ac12ce: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v20183;

    // 0x140ac12d8: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v20181;

    // 0x140ac12e4: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x49;
    *(uint8_t*)0x7fff001fed72 = 0x6f;
    *(uint8_t*)0x7fff001fed71 = 0xe7;
    *(uint64_t*)0x7fff001fed70 = v20233;

    // 0x140ac130b: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v19566;

    // 0x140ac1325: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v20298;

    // 0x140ac132c: mov word ptr [rax + r8], cx
    *(uint8_t*)0x276 = 0x0;
    *(uint8_t*)0x275 = 0x0;
    *(uint16_t*)0x275 = 0x0;

    // 0x140ac1493: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v20465;

    // 0x140ac14c3: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ac14de: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v20778;

    // 0x140ac1512: add qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v20181;

    // 0x140ac1522: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t912;
    *(uint8_t*)0x7fff001fee1e = t913;
    *(uint8_t*)0x7fff001fee1d = t914;
    *(uint8_t*)0x7fff001fee1c = t915;
    *(uint8_t*)0x7fff001fee1b = t916;
    *(uint8_t*)0x7fff001fee1a = t917;
    *(uint8_t*)0x7fff001fee19 = t918;
    *(uint64_t*)0x7fff001fee18 = v20902;

    // 0x140ac1536: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t919;
    *(uint8_t*)0x7fff001fedb6 = t920;
    *(uint8_t*)0x7fff001fedb5 = t921;
    *(uint8_t*)0x7fff001fedb4 = t922;
    *(uint8_t*)0x7fff001fedb3 = t923;
    *(uint8_t*)0x7fff001fedb2 = t924;
    *(uint8_t*)0x7fff001fedb1 = t925;
    *(uint64_t*)0x7fff001fedb0 = v19415;

    // 0x140ac15a6: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0xf2;
    *(uint8_t*)0x7fff001fedde = 0xd5;
    *(uint8_t*)0x7fff001feddd = 0xd7;
    *(uint8_t*)0x7fff001feddc = 0xd8;
    *(uint8_t*)0x7fff001feddb = 0x76;
    *(uint8_t*)0x7fff001fedda = 0x5;
    *(uint8_t*)0x7fff001fedd9 = 0xb0;
    *(uint64_t*)0x7fff001fedd8 = v21050;

    // 0x140ac167b: cmp r14, rcx
    *(bytes<0>*)<sym> = t926;

    // 0x140ac1686: and ecx, ebx
    *(bytes<0>*)<sym> = t927;

    // 0x140ac168b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t928;
    *(uint8_t*)0x7fff001fee16 = t929;
    *(uint8_t*)0x7fff001fee15 = t930;
    *(uint8_t*)0x7fff001fee14 = t931;
    *(uint8_t*)0x7fff001fee13 = t932;
    *(uint8_t*)0x7fff001fee12 = t933;
    *(uint8_t*)0x7fff001fee11 = t934;
    *(uint64_t*)0x7fff001fee10 = v21316;

    // 0x140ac16be: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t935;
    *(uint8_t*)0x7fff001fed86 = t936;
    *(uint8_t*)0x7fff001fed85 = t937;
    *(uint8_t*)0x7fff001fed84 = t938;
    *(uint8_t*)0x7fff001fed83 = t939;
    *(uint8_t*)0x7fff001fed82 = t940;
    *(uint8_t*)0x7fff001fed81 = t941;
    *(uint64_t*)0x7fff001fed80 = v21387;

    // 0x140ac173f: mov ecx, esi
    *(bytes<0>*)<sym> = t942;

    // 0x140ac1751: movzx eax, cl
    *(bytes<0>*)<sym> = t943;
    *(bytes<0>*)<sym> = t944;

    // 0x140ac1754: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t945;
    *(uint8_t*)0x7fff001fee06 = t946;
    *(uint8_t*)0x7fff001fee05 = t947;
    *(uint8_t*)0x7fff001fee04 = t948;
    *(uint8_t*)0x7fff001fee03 = t949;
    *(uint8_t*)0x7fff001fee02 = t950;
    *(uint8_t*)0x7fff001fee01 = t951;
    *(uint64_t*)0x7fff001fee00 = v21565;

    // 0x140ac176c: cmp rbx, rcx
    *(bytes<0>*)<sym> = t952;

    // 0x140ac179f: and r15d, esi
    *(bytes<0>*)<sym> = t953;

    // 0x140ac17b1: cmp r14, rcx
    *(bytes<0>*)<sym> = t954;

    // 0x140ac17c2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x49;
    *(uint8_t*)0x7fff001fed8a = 0x6f;
    *(uint8_t*)0x7fff001fed89 = 0xe7;
    *(uint64_t*)0x7fff001fed88 = v21693;

    // 0x140ac17f9: mov qword ptr [r9 + rcx], rdi
    *(uint8_t*)0x7fff001fed0f = t955;
    *(uint8_t*)0x7fff001fed0e = t956;
    *(uint8_t*)0x7fff001fed0d = t957;
    *(uint8_t*)0x7fff001fed0c = t958;
    *(uint8_t*)0x7fff001fed0b = t959;
    *(uint8_t*)0x7fff001fed0a = t960;
    *(uint8_t*)0x7fff001fed09 = t961;
    *(uint64_t*)0x7fff001fed08 = v20949;

    // 0x140ac1811: cmp r13, rcx
    *(bytes<0>*)<sym> = t962;

    // 0x140ac181c: and eax, ebx
    *(bytes<0>*)<sym> = t963;

    // 0x140ac1846: and ebx, r15d
    *(bytes<0>*)<sym> = t964;

    // 0x140ac1849: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t965;
    *(uint8_t*)0x7fff001fee1e = t966;
    *(uint8_t*)0x7fff001fee1d = t967;
    *(uint8_t*)0x7fff001fee1c = t968;
    *(uint8_t*)0x7fff001fee1b = t969;
    *(uint8_t*)0x7fff001fee1a = t970;
    *(uint8_t*)0x7fff001fee19 = t971;
    *(uint64_t*)0x7fff001fee18 = v21846;

    // 0x140ac1857: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t972;
    *(uint8_t*)0x7fff001fede6 = t973;
    *(uint8_t*)0x7fff001fede5 = t974;
    *(uint8_t*)0x7fff001fede4 = t975;
    *(uint8_t*)0x7fff001fede3 = t976;
    *(uint8_t*)0x7fff001fede2 = t977;
    *(uint8_t*)0x7fff001fede1 = t978;
    *(uint64_t*)0x7fff001fede0 = v21875;

    // 0x140ac189d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v21963;

    // 0x140ac18ce: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t979;
    *(uint8_t*)0x7fff001fee2e = t980;
    *(uint8_t*)0x7fff001fee2d = t981;
    *(uint8_t*)0x7fff001fee2c = t982;
    *(uint8_t*)0x7fff001fee2b = t983;
    *(uint8_t*)0x7fff001fee2a = t984;
    *(uint8_t*)0x7fff001fee29 = t985;
    *(uint64_t*)0x7fff001fee28 = v22041;

    // 0x140ac199f: movzx ecx, cl
    *(bytes<0>*)<sym> = t986;
    *(bytes<0>*)<sym> = t987;

    // 0x140ac19ee: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd5881a8f756f11f4;

    // 0x140ac1a6b: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t988;
    *(uint8_t*)0x7fff001fee2e = t989;
    *(uint8_t*)0x7fff001fee2d = t990;
    *(uint8_t*)0x7fff001fee2c = t991;
    *(uint8_t*)0x7fff001fee2b = t992;
    *(uint8_t*)0x7fff001fee2a = t993;
    *(uint8_t*)0x7fff001fee29 = t994;
    *(uint64_t*)0x7fff001fee28 = v22542;

    // 0x140ac1a8f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t995;
    *(uint8_t*)0x7fff001fee0e = t996;
    *(uint8_t*)0x7fff001fee0d = t997;
    *(uint8_t*)0x7fff001fee0c = t998;
    *(uint8_t*)0x7fff001fee0b = t999;
    *(uint8_t*)0x7fff001fee0a = t1000;
    *(uint8_t*)0x7fff001fee09 = t1001;
    *(uint64_t*)0x7fff001fee08 = v22583;

    // 0x140ac1aa4: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t1002;
    *(uint8_t*)0x7fff001fedd6 = t1003;
    *(uint8_t*)0x7fff001fedd5 = t1004;
    *(uint8_t*)0x7fff001fedd4 = t1005;
    *(uint8_t*)0x7fff001fedd3 = t1006;
    *(uint8_t*)0x7fff001fedd2 = t1007;
    *(uint8_t*)0x7fff001fedd1 = t1008;
    *(uint64_t*)0x7fff001fedd0 = v22614;

    // 0x140ac1ac7: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t1009;
    *(uint8_t*)0x7fff001fedee = t1010;
    *(uint8_t*)0x7fff001feded = t1011;
    *(uint8_t*)0x7fff001fedec = t1012;
    *(uint8_t*)0x7fff001fedeb = t1013;
    *(uint8_t*)0x7fff001fedea = t1014;
    *(uint8_t*)0x7fff001fede9 = t1015;
    *(uint64_t*)0x7fff001fede8 = v22643;

    // 0x140ac1ad6: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t1016;
    *(uint8_t*)0x7fff001fed96 = t1017;
    *(uint8_t*)0x7fff001fed95 = t1018;
    *(uint8_t*)0x7fff001fed94 = t1019;
    *(uint8_t*)0x7fff001fed93 = t1020;
    *(uint8_t*)0x7fff001fed92 = t1021;
    *(uint8_t*)0x7fff001fed91 = t1022;
    *(uint64_t*)0x7fff001fed90 = v22664;

    // 0x140ac1b00: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t1023;
    *(uint8_t*)0x7fff001fedf6 = t1024;
    *(uint8_t*)0x7fff001fedf5 = t1025;
    *(uint8_t*)0x7fff001fedf4 = t1026;
    *(uint8_t*)0x7fff001fedf3 = t1027;
    *(uint8_t*)0x7fff001fedf2 = t1028;
    *(uint8_t*)0x7fff001fedf1 = t1029;
    *(uint64_t*)0x7fff001fedf0 = v22702;

    // 0x140ac1b65: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t1030;
    *(uint8_t*)0x7fff001fedfe = t1031;
    *(uint8_t*)0x7fff001fedfd = t1032;
    *(uint8_t*)0x7fff001fedfc = t1033;
    *(uint8_t*)0x7fff001fedfb = t1034;
    *(uint8_t*)0x7fff001fedfa = t1035;
    *(uint8_t*)0x7fff001fedf9 = t1036;
    *(uint64_t*)0x7fff001fedf8 = v22783;

    // 0x140ac1b92: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v22881;

    // 0x140ac1ba8: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t1037;
    *(uint8_t*)0x7fff001fee46 = t1038;
    *(uint8_t*)0x7fff001fee45 = t1039;
    *(uint8_t*)0x7fff001fee44 = t1040;
    *(uint8_t*)0x7fff001fee43 = t1041;
    *(uint8_t*)0x7fff001fee42 = t1042;
    *(uint8_t*)0x7fff001fee41 = t1043;
    *(uint64_t*)0x7fff001fee40 = v22917;

    // 0x140ac1bac: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t1044;
    *(uint8_t*)0x7fff001fee4e = t1045;
    *(uint8_t*)0x7fff001fee4d = t1046;
    *(uint8_t*)0x7fff001fee4c = t1047;
    *(uint8_t*)0x7fff001fee4b = t1048;
    *(uint8_t*)0x7fff001fee4a = t1049;
    *(uint8_t*)0x7fff001fee49 = t1050;
    *(uint64_t*)0x7fff001fee48 = v22909;

    // 0x140ac1bd7: movzx eax, al
    *(bytes<0>*)<sym> = t1051;
    *(bytes<0>*)<sym> = t1052;

    // 0x140ac1c03: mov qword ptr [r12 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t1053;
    *(uint8_t*)0x7fff001fee76 = t1054;
    *(uint8_t*)0x7fff001fee75 = t1055;
    *(uint8_t*)0x7fff001fee74 = t1056;
    *(uint8_t*)0x7fff001fee73 = t1057;
    *(uint8_t*)0x7fff001fee72 = t1058;
    *(uint8_t*)0x7fff001fee71 = t1059;
    *(uint64_t*)0x7fff001fee70 = v23013;

    // 0x140ac1c1e: mov qword ptr [r12 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t1060;
    *(uint8_t*)0x7fff001fee96 = t1061;
    *(uint8_t*)0x7fff001fee95 = t1062;
    *(uint8_t*)0x7fff001fee94 = t1063;
    *(uint8_t*)0x7fff001fee93 = t1064;
    *(uint8_t*)0x7fff001fee92 = t1065;
    *(uint8_t*)0x7fff001fee91 = t1066;
    *(uint64_t*)0x7fff001fee90 = v23046;

    // 0x140ac1c4e: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t1067;
    *(uint8_t*)0x7fff001fef2e = t1068;
    *(uint8_t*)0x7fff001fef2d = t1069;
    *(uint8_t*)0x7fff001fef2c = t1070;
    *(uint8_t*)0x7fff001fef2b = t1071;
    *(uint8_t*)0x7fff001fef2a = t1072;
    *(uint8_t*)0x7fff001fef29 = t1073;
    *(uint64_t*)0x7fff001fef28 = v23099;

    // 0x140ac1cc4: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t1074;
    *(uint8_t*)0x7fff001fef36 = t1075;
    *(uint8_t*)0x7fff001fef35 = t1076;
    *(uint8_t*)0x7fff001fef34 = t1077;
    *(uint8_t*)0x7fff001fef33 = t1078;
    *(uint8_t*)0x7fff001fef32 = t1079;
    *(uint8_t*)0x7fff001fef31 = t1080;
    *(uint64_t*)0x7fff001fef30 = v23219;

    // 0x140ac1d1f: mov qword ptr [r12 + 0x108], rsi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v23290;

    // 0x140ac1d3c: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t1081;
    *(uint8_t*)0x7fff001fef66 = t1082;
    *(uint8_t*)0x7fff001fef65 = t1083;
    *(uint8_t*)0x7fff001fef64 = t1084;
    *(uint8_t*)0x7fff001fef63 = t1085;
    *(uint8_t*)0x7fff001fef62 = t1086;
    *(uint8_t*)0x7fff001fef61 = t1087;
    *(uint64_t*)0x7fff001fef60 = v23325;

    // 0x140ac1da5: mov qword ptr [r12 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v23402;

    // 0x140ac1de4: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1088;
    *(uint8_t*)0x7fff001fefb6 = t1089;
    *(uint8_t*)0x7fff001fefb5 = t1090;
    *(uint8_t*)0x7fff001fefb4 = t1091;
    *(uint8_t*)0x7fff001fefb3 = t1092;
    *(uint8_t*)0x7fff001fefb2 = t1093;
    *(uint8_t*)0x7fff001fefb1 = t1094;
    *(uint64_t*)0x7fff001fefb0 = v23467;

    // 0x140ac1e77: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1095;
    *(uint8_t*)0x7fff001fefde = t1096;
    *(uint8_t*)0x7fff001fefdd = t1097;
    *(uint8_t*)0x7fff001fefdc = t1098;
    *(uint8_t*)0x7fff001fefdb = t1099;
    *(uint8_t*)0x7fff001fefda = t1100;
    *(uint8_t*)0x7fff001fefd9 = t1101;
    *(uint64_t*)0x7fff001fefd8 = v23618;

    // 0x140632749: push rbp
    *(uint8_t*)0x7fff001fee37 = t1102;
    *(uint8_t*)0x7fff001fee36 = t1103;
    *(uint8_t*)0x7fff001fee35 = t1104;
    *(uint8_t*)0x7fff001fee34 = t1105;
    *(uint8_t*)0x7fff001fee33 = t1106;
    *(uint8_t*)0x7fff001fee32 = t1107;
    *(uint8_t*)0x7fff001fee31 = t1108;
    *(uint64_t*)0x7fff001fee30 = v23711;

    // 0x140632758: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t1109;
    *(uint8_t*)0x7fff001fed86 = t1110;
    *(uint8_t*)0x7fff001fed85 = t1111;
    *(uint8_t*)0x7fff001fed84 = t1112;
    *(uint8_t*)0x7fff001fed83 = t1113;
    *(uint8_t*)0x7fff001fed82 = t1114;
    *(uint8_t*)0x7fff001fed81 = t1115;
    *(uint64_t*)0x7fff001fed80 = v23738;

    // 0x140632764: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t1116;
    *(uint8_t*)0x7fff001fee06 = t1117;
    *(uint8_t*)0x7fff001fee05 = t1118;
    *(uint8_t*)0x7fff001fee04 = t1119;
    *(uint8_t*)0x7fff001fee03 = t1120;
    *(uint8_t*)0x7fff001fee02 = t1121;
    *(uint8_t*)0x7fff001fee01 = t1122;
    *(uint64_t*)0x7fff001fee00 = v23751;

    // 0x14063276d: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t1123;
    *(uint8_t*)0x7fff001fece6 = t1124;
    *(uint8_t*)0x7fff001fece5 = t1125;
    *(uint8_t*)0x7fff001fece4 = t1126;
    *(uint8_t*)0x7fff001fece3 = t1127;
    *(uint8_t*)0x7fff001fece2 = t1128;
    *(uint8_t*)0x7fff001fece1 = t1129;
    *(uint64_t*)0x7fff001fece0 = v23764;

    // 0x140632793: cmp r14, rcx
    *(bytes<0>*)<sym> = t1130;

    // 0x140632796: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = t1131;
    *(uint8_t*)0x7fff001fee2b = t1131;

    // 0x1406327a7: cmp r14, rcx
    *(bytes<0>*)<sym> = t1132;

    // 0x1406327d5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t1133;
    *(uint8_t*)0x7fff001fedb6 = t1134;
    *(uint8_t*)0x7fff001fedb5 = t1135;
    *(uint8_t*)0x7fff001fedb4 = t1136;
    *(uint8_t*)0x7fff001fedb3 = t1137;
    *(uint8_t*)0x7fff001fedb2 = t1138;
    *(uint8_t*)0x7fff001fedb1 = t1139;
    *(uint64_t*)0x7fff001fedb0 = v23853;

    // 0x1406327e0: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xf0;
    *(uint64_t*)0x7fff001fee10 = v23821;
```
