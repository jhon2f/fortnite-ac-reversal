# Devirtualized pseudocode — chain driver_14046515a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046515a` |
| seed | `0xbcadbcc5e85cf853` |
| insns_emulated | `2441` |
| expected_insns | `2380` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140407c8f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2119 |
| raw mem_writes | 2530 |
| stmts after lifting | 4649 |
| constant-only writes before fold | 2632 |
| constant-only writes after fold  | 2632 |
| byte-stores coalesced | 262 |
| stmts killed by DCE | 2039 |
| CSE duplicate RHS avoided | 32 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff070
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3296 ^ v3294)
    t2 = (v3298 * v3294)
    t3 = (v3309 >> 0x3c)
    t4 = (v3318 >> 0x20)
    t5 = (v3320 >> (zext<64>(extract<7:0>(v3311)) & 0x3f))
    t6 = (v3327 ^ v3305)
    t7 = (v3345 * v3294)
    t8 = (v3358 ^ v3356)
    t9 = (v3360 * v3356)
   t10 = (v3371 >> 0x3c)
   t11 = (v3380 >> 0x20)
   t12 = (v3382 >> (zext<64>(extract<7:0>(v3373)) & 0x3f))
   t13 = (v3389 ^ v3367)
   t14 = (v3396 * v3356)
   t15 = (v3403 ^ v3352)
   t16 = (v3416 ^ v3414)
   t17 = (v3418 * v3414)
   t18 = (v3429 >> 0x3c)
   t19 = (v3438 >> 0x20)
   t20 = (v3440 >> (zext<64>(extract<7:0>(v3431)) & 0x3f))
   t21 = (v3454 ^ v3407)
   t22 = (v3447 ^ v3425)
   t23 = (v3463 * v3414)
   t24 = (v3470 ^ v3352)
   t25 = (v3481 ^ v3474)
   t26 = (v3483 | v3456)
   t27 = concat(extract<63:8>(v3547), ((v3552 == 1) ? 0x1 : 0x0))
   t28 = (v3558 ^ v3556)
   t29 = (v3560 * v3556)
   t30 = (v3571 >> 0x3c)
   t31 = (v3580 >> 0x20)
   t32 = (v3582 >> (zext<64>(extract<7:0>(v3573)) & 0x3f))
   t33 = (v3589 ^ v3567)
   t34 = (v3596 * v3556)
   t35 = (v3603 ^ v3352)
   t36 = concat(0x0, ((v3636 == 1) ? 0x1 : 0x0))
   t37 = (v3644 ^ v3642)
   t38 = (v3646 * v3642)
   t39 = (v3657 >> 0x3c)
   t40 = (v3666 >> 0x20)
   t41 = (v3668 >> (zext<64>(extract<7:0>(v3659)) & 0x3f))
   t42 = (v3675 ^ v3653)
   t43 = (v3691 * v3642)
   t44 = (v3698 ^ v3352)
   t45 = (v3725 + v3717)
   t46 = (v3831 - v3838)
   t47 = (v3884 - v3891)
   t48 = zext<?>(v3957)
   t49 = zext<?>(v3960)
   t50 = zext<?>(v3970)
   t51 = zext<?>(v3973)
   t52 = zext<?>(v3981)
   t53 = zext<?>(v3990)
   t54 = zext<?>(v3999)
   t55 = zext<?>(v4007)
   t56 = zext<?>(v4016)
   t57 = zext<?>(v4025)
   t58 = zext<?>(v4034)
   t59 = (v4042 >> 0x17)
   t60 = zext<?>(v4051)
   t61 = zext<?>(v4054)
   t62 = (v4069 >> 0x16)
   t63 = zext<?>(v4078)
   t64 = concat(0x0, (((~(v4095) & ~(v4099)) == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v4111)
   t66 = zext<?>(v4122)
   t67 = zext<?>(v4131)
   t68 = (v4132 << 0x17)
   t69 = (v4035 | v4142)
   t70 = zext<?>(v4156)
   t71 = zext<?>(v4164)
   t72 = (v4172 >> 0x2e)
   t73 = (v3290 >> 0x2d)
   t74 = zext<?>(v4188)
   t75 = zext<?>(v4196)
   t76 = zext<?>(v4204)
   t77 = concat(0x0, ((v4225 == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v4229)
   t79 = concat(0x0, (((~(v4246) & ~(v4250)) == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v4288)
   t81 = zext<?>(v4296)
   t82 = zext<?>(v4360)
   t83 = zext<?>(v4369)
   t84 = (v4378 & v4149)
   t85 = zext<?>(v4387)
   t86 = (v4388 << 0x2e)
   t87 = (v4380 - v4256)
   t88 = (v4403 + v4396)
   t89 = (v4254 - v4475)
   t90 = (v6837 ^ v6835)
   t91 = (v6839 * v6835)
   t92 = (v6850 >> 0x3c)
   t93 = (v6859 >> 0x20)
   t94 = (v6861 >> (zext<64>(extract<7:0>(v6852)) & 0x3f))
   t95 = (v6868 ^ v6846)
   t96 = (v6884 ^ v6882)
   t97 = (v6886 * v6882)
   t98 = (v6897 >> 0x3c)
   t99 = (v6906 >> 0x20)
  t100 = (v6908 >> (zext<64>(extract<7:0>(v6899)) & 0x3f))
  t101 = (v6875 * v6835)
  t102 = (v6915 ^ v6893)
  t103 = (v6926 * v6882)
  t104 = (v6922 ^ v6933)
  t105 = (v6946 ^ v6944)
  t106 = (v6948 * v6944)
  t107 = (v6959 >> 0x3c)
  t108 = (v6968 >> 0x20)
  t109 = (v6970 >> (zext<64>(extract<7:0>(v6961)) & 0x3f))
  t110 = (v6984 + v6937)
  t111 = (v6977 ^ v6955)
  t112 = (v6994 * v6944)
  t113 = (v7001 ^ v6933)
  t114 = (v7012 ^ v7005)
  t115 = (v7023 ^ v7021)
  t116 = (v7025 * v7021)
  t117 = (v7036 >> 0x3c)
  t118 = (v7045 >> 0x20)
  t119 = (v7047 >> (zext<64>(extract<7:0>(v7038)) & 0x3f))
  t120 = (v7054 ^ v7032)
  t121 = (v7061 * v7021)
  t122 = (v7068 ^ v6933)
  t123 = (v7079 ^ v7072)
  t124 = (v7081 | v7014)
  t125 = concat(0x0, ((v7123 == 1) ? 0x1 : 0x0))
  t126 = (v6281 ^ v7127)
  t127 = (v7129 * v7127)
  t128 = (v7140 >> 0x3c)
  t129 = (v7149 >> 0x20)
  t130 = (v7151 >> (zext<64>(extract<7:0>(v7142)) & 0x3f))
  t131 = (v7158 ^ v7136)
  t132 = (v7165 * v7127)
  t133 = (v7172 ^ v6933)
  t134 = concat(0x0, ((v7198 == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v7202)
  t136 = (v7212 ^ v7210)
  t137 = (v7214 * v7210)
  t138 = (v7225 >> 0x3c)
  t139 = (v7234 >> 0x20)
  t140 = (v7236 >> (zext<64>(extract<7:0>(v7227)) & 0x3f))
  t141 = (v7203 * v6986)
  t142 = (v7243 ^ v7221)
  t143 = (v7254 * v7210)
  t144 = (v7267 ^ v7265)
  t145 = (v7269 * v7265)
  t146 = (v7280 >> 0x3c)
  t147 = (v7289 >> 0x20)
  t148 = (v7291 >> (zext<64>(extract<7:0>(v7282)) & 0x3f))
  t149 = (v7298 ^ v7276)
  t150 = (v7305 * v7265)
  t151 = (v7261 ^ v7312)
  t152 = (v7323 ^ v7316)
  t153 = (v7334 ^ v7332)
  t154 = (v7336 * v7332)
  t155 = (v7347 >> 0x3c)
  t156 = (v7356 >> 0x20)
  t157 = (v7358 >> (zext<64>(extract<7:0>(v7349)) & 0x3f))
  t158 = (v7365 ^ v7343)
  t159 = (v7372 * v7332)
  t160 = (v7379 ^ v7312)
  t161 = (v7392 ^ v7390)
  t162 = (v7405 * v7390)
  t163 = (v7416 >> 0x3c)
  t164 = (v7425 >> 0x20)
  t165 = (v7427 >> (zext<64>(extract<7:0>(v7418)) & 0x3f))
  t166 = (v7441 ^ v7383)
  t167 = (v7443 | v7325)
  t168 = (v7434 ^ v7412)
  t169 = (v7457 * v7390)
  t170 = (v7464 ^ v7312)
  t171 = (v7475 ^ v7468)
  t172 = (v7495 - v7250)
  t173 = (v7497 + 0x3bbb4)
  t174 = (v7477 | v7450)
  t175 = concat(0x0, ((v7546 == 1) ? 0x1 : 0x0))
  t176 = (v6240 ^ v7572)
  t177 = (v7574 * v7572)
  t178 = (v7585 >> 0x3c)
  t179 = (v7594 >> 0x20)
  t180 = (v7596 >> (zext<64>(extract<7:0>(v7587)) & 0x3f))
  t181 = (v7603 ^ v7581)
  t182 = (v7610 * v7572)
  t183 = (v7617 ^ v7312)
  t184 = (v7250 + v6201)
  t185 = (v7660 - v7652)
  t186 = (v7670 + v7662)
  t187 = (v7927 - v7919)
  t188 = (v8119 - v7919)
  t189 = (v8142 + v8134)
  t190 = (v8156 ^ v8152)
  t191 = (v8158 * v8152)
  t192 = (v8169 >> 0x3c)
  t193 = (v8178 >> 0x20)
  t194 = (v8180 >> (zext<64>(extract<7:0>(v8171)) & 0x3f))
  t195 = (v8219 - v8211)
  t196 = (v8187 ^ v8165)
  t197 = (v8229 * v8152)
  t198 = (v8242 ^ v8240)
  t199 = (v8244 * v8240)
  t200 = (v8255 >> 0x3c)
  t201 = (v8264 >> 0x20)
  t202 = (v8266 >> (zext<64>(extract<7:0>(v8257)) & 0x3f))
  t203 = (v8273 ^ v8251)
  t204 = (v8280 * v8240)
  t205 = (v8287 ^ v8236)
  t206 = (v8298 ^ v8291)
  t207 = (v8309 ^ v8307)
  t208 = (v8311 * v8307)
  t209 = (v8322 >> 0x3c)
  t210 = (v8331 >> 0x20)
  t211 = (v8333 >> (zext<64>(extract<7:0>(v8324)) & 0x3f))
  t212 = (v8340 ^ v8318)
  t213 = (v8347 * v8307)
  t214 = (v8354 ^ v8236)
  t215 = (v8367 ^ v8365)
  t216 = (v8369 * v8365)
  t217 = (v8380 >> 0x3c)
  t218 = (v8389 >> 0x20)
  t219 = (v8391 >> (zext<64>(extract<7:0>(v8382)) & 0x3f))
  t220 = (v8405 ^ v8358)
  t221 = (v8407 | v8300)
  t222 = (v8398 ^ v8376)
  t223 = (v8421 * v8365)
  t224 = (v8428 ^ v8236)
  t225 = (v8439 ^ v8432)
  t226 = (v8441 | v8414)
  t227 = concat(0x0, ((v8499 == 1) ? 0x1 : 0x0))
  t228 = (v8505 ^ v8503)
  t229 = (v8507 * v8503)
  t230 = (v8518 >> 0x3c)
  t231 = (v8527 >> 0x20)
  t232 = (v8529 >> (zext<64>(extract<7:0>(v8520)) & 0x3f))
  t233 = (v8536 ^ v8514)
  t234 = (v8550 * v8503)
  t235 = (v8557 ^ v8236)
  t236 = (v8579 - v7919)
  t237 = (v8613 + v8605)
  t238 = (v8649 + v8661)
  t239 = (v8753 - v8755)
  t240 = (v8779 + v8755)
  t241 = (v8802 - v8800)
  t242 = concat(extract<63:8>(v7919), 0x1)
  t243 = concat(extract<63:8>(v8792), 0x1)
  t244 = (v8945 + v8800)
  t245 = (v9374 + v9372)
  t246 = (v9408 + v9400)
  t247 = (v9450 + v9372)
  t248 = (v9452 - v9443)
  t249 = (v9470 + v9468)
  t250 = (v9517 + v7639)
  t251 = (v9634 + v8671)
  t252 = zext<?>(v9748)
  t253 = zext<?>(v9899)
  t254 = zext<?>(v9960)
  t255 = zext<?>(v9991)
  t256 = zext<?>(v10022)
  t257 = zext<?>(v10293)
  t258 = zext<?>(v10354)
  t259 = zext<?>(v10445)
  t260 = (v10498 + v10496)
  t261 = (v10519 + v10496)
  t262 = (v10500 + 0x140003dc3)
  t263 = (v10548 + v10540)
  t264 = concat(0x0, ((v10796 == 1) ? 0x1 : 0x0))
  t265 = concat(0x0, (((~(v10822) & ~(v10826)) == 1) ? 0x1 : 0x0))
  t266 = (v10843 ^ v10584)
  t267 = (v10852 + v10845)
  t268 = (v10854 + v10864)
  t269 = (v10872 * v10830)
  t270 = (v10778 + v10880)
  t271 = concat(0x0, (((~(v10917) & ~(v10921)) == 1) ? 0x1 : 0x0))
  t272 = (v10936 - v10884)
  t273 = (v10938 * v10923)
  t274 = (v10884 + v10946)
  t275 = concat(0x0, (((~(v10983) & ~(v10987)) == 1) ? 0x1 : 0x0))
  t276 = (v11002 ^ v10584)
  t277 = (v11004 + v10864)
  t278 = (v11024 - v10880)
  t279 = (v11032 - v10946)
  t280 = (v11048 + v11040)
  t281 = (v11050 * v10989)
  t282 = (v11170 ^ v11011)
  t283 = (v11853 - v11172)
  t284 = (v11855 + v11678)
  t285 = (v11863 * v10828)
  t286 = (v11855 + v12068)
  t287 = (v12086 - v11865)
  t288 = (v11865 + v11172)
  t289 = (v12110 + v12102)
  t290 = (v12094 * v10989)
  t291 = (v12112 + v12120)
  t292 = (v12360 * v12368)
  t293 = (v12496 * v12368)
  t294 = (v12637 * v12368)
  t295 = (v12770 ^ v12768)
  t296 = (v12772 * v12768)
  t297 = (v12783 >> 0x3c)
  t298 = (v12792 >> 0x20)
  t299 = (v12794 >> (zext<64>(extract<7:0>(v12785)) & 0x3f))
  t300 = (v12801 ^ v12779)
  t301 = (v12817 ^ v12815)
  t302 = (v12819 * v12815)
  t303 = (v12830 >> 0x3c)
  t304 = (v12839 >> 0x20)
  t305 = (v12841 >> (zext<64>(extract<7:0>(v12832)) & 0x3f))
  t306 = (v12808 * v12768)
  t307 = (v12848 ^ v12826)
  t308 = (v12859 * v12815)
  t309 = (v12855 ^ v12866)
  t310 = (v12879 ^ v12877)
  t311 = (v12881 * v12877)
  t312 = (v12892 >> 0x3c)
  t313 = (v12901 >> 0x20)
  t314 = (v12903 >> (zext<64>(extract<7:0>(v12894)) & 0x3f))
  t315 = (v12917 + v12870)
  t316 = (v12910 ^ v12888)
  t317 = (v12927 * v12877)
  t318 = (v12934 ^ v12866)
  t319 = (v12945 ^ v12938)
  t320 = (v12956 ^ v12954)
  t321 = (v12958 * v12954)
  t322 = (v12969 >> 0x3c)
  t323 = (v12978 >> 0x20)
  t324 = (v12980 >> (zext<64>(extract<7:0>(v12971)) & 0x3f))
  t325 = (v12987 ^ v12965)
  t326 = (v12994 * v12954)
  t327 = (v13001 ^ v12866)
  t328 = (v13012 ^ v13005)
  t329 = (v13021 * v12368)
  t330 = (v13014 | v12947)
  t331 = concat(0x0, ((v13056 == 1) ? 0x1 : 0x0))
  t332 = (v12214 ^ v13060)
  t333 = (v13062 * v13060)
  t334 = (v13073 >> 0x3c)
  t335 = (v13082 >> 0x20)
  t336 = (v13084 >> (zext<64>(extract<7:0>(v13075)) & 0x3f))
  t337 = (v13091 ^ v13069)
  t338 = (v13098 * v13060)
  t339 = (v13105 ^ v12866)
  t340 = concat(0x0, ((v13131 == 1) ? 0x1 : 0x0))
  t341 = zext<?>(v13135)
  t342 = (v13136 * v12919)
  t343 = concat(0x0, ((((~(v10822) & ~(v10826)) == 1) ? 0x1 : 0x0) & extract<7:0>(v13419)))
  t344 = (v13428 - v13183)
  t345 = (v13430 + 0x3bbb4)
  t346 = zext<?>(v13447)
  t347 = (v13438 * v13448)
  t348 = (v13183 + v12134)
  t349 = (v13183 + v13461)
  t350 = (v13595 - v13587)
  t351 = (v13605 + v13597)
  t352 = zext<?>(v13843)
  t353 = concat(extract<63:8>(v13844), (extract<7:0>(v13419) & (((~(v10917) & ~(v10921)) == 1) ? 0x1 : 0x0)))
  t354 = (v13863 - v13855)
  t355 = zext<?>(v13874)
  t356 = (v13865 * v13875)
  t357 = (v14057 - v13855)
  t358 = (v14064 - v13888)
  t359 = (v14080 + v14072)
  t360 = (v14094 ^ v14090)
  t361 = (v14096 * v14090)
  t362 = (v14107 >> 0x3c)
  t363 = (v14116 >> 0x20)
  t364 = (v14118 >> (zext<64>(extract<7:0>(v14109)) & 0x3f))
  t365 = (v14136 + v13855)
  t366 = (v14157 - v14149)
  t367 = (v14125 ^ v14103)
  t368 = (v14167 * v14090)
  t369 = (v14180 ^ v14178)
  t370 = (v14182 * v14178)
  t371 = (v14193 >> 0x3c)
  t372 = (v14202 >> 0x20)
  t373 = (v14204 >> (zext<64>(extract<7:0>(v14195)) & 0x3f))
  t374 = (v14211 ^ v14189)
  t375 = (v14218 * v14178)
  t376 = (v14225 ^ v14174)
  t377 = (v14236 ^ v14229)
  t378 = (v14247 ^ v14245)
  t379 = (v14249 * v14245)
  t380 = (v14260 >> 0x3c)
  t381 = (v14269 >> 0x20)
  t382 = (v14271 >> (zext<64>(extract<7:0>(v14262)) & 0x3f))
  t383 = (v14278 ^ v14256)
  t384 = (v14285 * v14245)
  t385 = (v14292 ^ v14174)
  t386 = (v14305 ^ v14303)
  t387 = (v14307 * v14303)
  t388 = (v14318 >> 0x3c)
  t389 = (v14327 >> 0x20)
  t390 = (v14329 >> (zext<64>(extract<7:0>(v14320)) & 0x3f))
  t391 = (v14343 ^ v14296)
  t392 = (v14345 | v14238)
  t393 = (v14336 ^ v14314)
  t394 = (v14359 * v14303)
  t395 = (v14366 ^ v14174)
  t396 = (v14377 ^ v14370)
  t397 = zext<?>(v14388)
  t398 = concat(extract<63:8>(v14389), (extract<7:0>(v14386) ^ 0x1))
  t399 = zext<?>(v14400)
  t400 = concat(extract<63:8>(v14401), ((((~(v10983) & ~(v10987)) == 1) ? 0x1 : 0x0) & extract<7:0>(v14386)))
  t401 = zext<?>(v14411)
  t402 = (v14159 * v14412)
  t403 = (v14379 | v14352)
  t404 = concat(0x0, ((v14441 == 1) ? 0x1 : 0x0))
  t405 = (v14447 ^ v14445)
  t406 = (v14449 * v14445)
  t407 = (v14460 >> 0x3c)
  t408 = (v14469 >> 0x20)
  t409 = (v14471 >> (zext<64>(extract<7:0>(v14462)) & 0x3f))
  t410 = zext<?>(v14485)
  t411 = (v14478 ^ v14456)
  t412 = (v14493 * v14445)
  t413 = (v14500 ^ v14174)
  t414 = (v14522 - v13855)
  t415 = (v14524 - v13888)
  t416 = (v14540 - v14425)
  t417 = (v14556 + v14548)
  t418 = (v14566 + v13574)
  t419 = (v14576 + v14136)
  t420 = (v14584 + v14425)
  t421 = (v14558 * v14486)
  t422 = (v14592 + v14604)
  t423 = (v14606 + v14600)
  t424 = concat(0xea372a36a2ea24, ((v10962 == 1) ? 0x1 : 0x0))
  t425 = concat(0xea372a36a2ea24, (((v10962 == 1) ? 0x1 : 0x0) | (extract<7:0>(v14386) ^ 0x1)))
  t426 = zext<?>(v14661)
  t427 = zext<?>(v14664)
  t428 = zext<?>(v14667)
  t429 = zext<?>(v14684)
  t430 = zext<?>(v14693)
  t431 = zext<?>(v14696)
  t432 = zext<?>(v14716)
  t433 = zext<?>(v14724)
  t434 = (v14725 * v14708)
  t435 = (v14765 | v14767)
  t436 = concat(extract<63:8>(v13855), ((v10896 == 1) ? 0x1 : 0x0))
  t437 = concat(extract<63:8>(v14662), (v14660 | ((v10896 == 1) ? 0x1 : 0x0)))
  t438 = concat(extract<63:8>(v14745), 0x1)
  t439 = concat(extract<63:8>(v14745), (0x1 | ((v10896 == 1) ? 0x1 : 0x0)))
  t440 = concat(extract<63:8>(v14745), ((0x1 | ((v10896 == 1) ? 0x1 : 0x0)) & (v14660 | ((v10896 == 1) ? 0x1 : 0x0))))
  t441 = zext<?>(v14890)
  t442 = (v14891 | v14769)
  t443 = (v14893 * v14757)
  t444 = -(v14830)
  t445 = (v14935 | v14767)
  t446 = (v14937 | v14486)
  t447 = (v14944 | v14951)
  t448 = (v14925 * v14960)
  t449 = (v14969 + v14830)
  t450 = (v14994 * v14960)
  t451 = (v14998 + v10588)
  t452 = (v15050 * v14933)
  t453 = -(v15066)
  t454 = (v15058 - v15066)
  t455 = (v15094 * v14933)
  t456 = (v15096 * v15102)
  t457 = (v15104 + v15108)
  t458 = (v15110 + 0xb14a9)
  t459 = (v15145 + v15126)
  t460 = (v15147 * v14951)
  t461 = (v15159 * v15078)
  t462 = (v15070 + v15166)
  t463 = (v15086 - v15166)
  t464 = (v15078 - v15166)
  t465 = (v15178 * v15194)
  t466 = (v15170 + v15196)
  t467 = (v15186 - v15196)
  t468 = (v15208 * v14486)
  t469 = (v15216 + v15200)
  t470 = -(v15241)
  t471 = (v15243 * v14960)
  t472 = (v15251 + v15241)
  t473 = -(v15276)
  t474 = (v15278 * v14960)
  t475 = (v15286 + v15276)
  t476 = (v15311 - v15313)
  t477 = (v15329 + v15327)
  t478 = (v15331 - v15313)
  t479 = (v15363 + v15355)
  t480 = (v15365 * v14486)
  t481 = (v15373 + v15347)
  t482 = (v15396 ^ v10584)
  t483 = (v15405 + v15327)
  t484 = (v15407 - v15398)
  t485 = (v15425 + v15423)
  t486 = (v15439 + v15398)
  t487 = (v15472 + v13574)
  t488 = (v15499 - v15155)
  t489 = (v15509 + v15501)
  t490 = (v15511 * v15194)
  t491 = (v15501 - v15519)
  t492 = (v15533 + v15531)
  t493 = (v15535 * v14486)
  t494 = (v15098 + v15470)
  t495 = (v15555 + v15155)
  t496 = (v15563 + v15519)
  t497 = (v15571 + v15543)
  t498 = (v15587 + v15579)
  t499 = (v15589 + v14614)
  t500 = extract<63:56>(v2048)
  t501 = extract<55:48>(v2048)
  t502 = extract<47:40>(v2048)
  t503 = extract<39:32>(v2048)
  t504 = extract<31:24>(v2048)
  t505 = extract<23:16>(v2048)
  t506 = extract<15:8>(v2048)
  t507 = extract<63:56>(v2050)
  t508 = extract<55:48>(v2050)
  t509 = extract<47:40>(v2050)
  t510 = extract<39:32>(v2050)
  t511 = extract<31:24>(v2050)
  t512 = extract<23:16>(v2050)
  t513 = extract<15:8>(v2050)
  t514 = extract<63:56>(v2054)
  t515 = extract<55:48>(v2054)
  t516 = extract<47:40>(v2054)
  t517 = extract<39:32>(v2054)
  t518 = extract<31:24>(v2054)
  t519 = extract<23:16>(v2054)
  t520 = extract<15:8>(v2054)
  t521 = extract<63:56>(v2058)
  t522 = extract<55:48>(v2058)
  t523 = extract<47:40>(v2058)
  t524 = extract<39:32>(v2058)
  t525 = extract<31:24>(v2058)
  t526 = extract<23:16>(v2058)
  t527 = extract<15:8>(v2058)
  t528 = extract<63:56>(v2056)
  t529 = extract<55:48>(v2056)
  t530 = extract<47:40>(v2056)
  t531 = extract<39:32>(v2056)
  t532 = extract<31:24>(v2056)
  t533 = extract<23:16>(v2056)
  t534 = extract<15:8>(v2056)
  t535 = extract<63:56>(v2051)
  t536 = extract<55:48>(v2051)
  t537 = extract<47:40>(v2051)
  t538 = extract<39:32>(v2051)
  t539 = extract<31:24>(v2051)
  t540 = extract<23:16>(v2051)
  t541 = extract<15:8>(v2051)
  t542 = extract<63:56>(v2053)
  t543 = extract<55:48>(v2053)
  t544 = extract<47:40>(v2053)
  t545 = extract<39:32>(v2053)
  t546 = extract<31:24>(v2053)
  t547 = extract<23:16>(v2053)
  t548 = extract<15:8>(v2053)
  t549 = extract<63:56>(v2055)
  t550 = extract<55:48>(v2055)
  t551 = extract<47:40>(v2055)
  t552 = extract<39:32>(v2055)
  t553 = extract<31:24>(v2055)
  t554 = extract<23:16>(v2055)
  t555 = extract<15:8>(v2055)
  t556 = extract<63:56>(v2057)
  t557 = extract<55:48>(v2057)
  t558 = extract<47:40>(v2057)
  t559 = extract<39:32>(v2057)
  t560 = extract<31:24>(v2057)
  t561 = extract<23:16>(v2057)
  t562 = extract<15:8>(v2057)
  t563 = extract<63:56>(v2403)
  t564 = extract<55:48>(v2403)
  t565 = extract<47:40>(v2403)
  t566 = extract<39:32>(v2403)
  t567 = extract<31:24>(v2403)
  t568 = extract<23:16>(v2403)
  t569 = extract<15:8>(v2403)
  t570 = extract<63:56>(v2059)
  t571 = extract<55:48>(v2059)
  t572 = extract<47:40>(v2059)
  t573 = extract<39:32>(v2059)
  t574 = extract<31:24>(v2059)
  t575 = extract<23:16>(v2059)
  t576 = extract<15:8>(v2059)
  t577 = extract<63:56>(v2049)
  t578 = extract<55:48>(v2049)
  t579 = extract<47:40>(v2049)
  t580 = extract<39:32>(v2049)
  t581 = extract<31:24>(v2049)
  t582 = extract<23:16>(v2049)
  t583 = extract<15:8>(v2049)
  t584 = (v3614 - v3621)
  t585 = extract<31:0>(v3290)
  t586 = (v3957 & 0x7fffff)
  t587 = (v3970 & 0x10bfbf)
  t588 = (v3973 + v3973)
  t589 = (0x10bfbf + extract<31:0>(v3290))
  t590 = (v3990 & 0x7fffff)
  t591 = -(v3981)
  t592 = (v4007 + extract<31:0>(v3290))
  t593 = (v4016 + 0x10bfbf)
  t594 = (v4025 & 0x7fffff)
  t595 = extract<31:0>(v4044)
  t596 = (v4051 & 0x7fffff)
  t597 = extract<31:24>(v4054)
  t598 = extract<23:16>(v4054)
  t599 = extract<15:8>(v4054)
  t600 = extract<7:0>(v4054)
  t601 = (extract<31:0>(v4071) & 0x27a19c)
  t602 = (v4034 - v3999)
  t603 = (v3999 - v3960)
  t604 = ((extract<31:0>(v4044) + 0x13d0ce) + zext<?>(v4105))
  t605 = (v4111 - v4078)
  t606 = (v4122 - extract<31:0>(v4101))
  t607 = (v4131 & 0x7fffff)
  t608 = (v4111 & 0x7fffff)
  t609 = (extract<31:0>(v4181) & 0x71fe)
  t610 = (v4078 | extract<31:0>(v4101))
  t611 = -(v4196)
  t612 = (v4204 & 0x7fffff)
  t613 = (extract<31:0>(v4227) & extract<31:0>(v4101))
  t614 = (v4156 - v4164)
  t615 = extract<63:56>(v4258)
  t616 = extract<55:48>(v4258)
  t617 = extract<47:40>(v4258)
  t618 = extract<39:32>(v4258)
  t619 = extract<31:24>(v4258)
  t620 = extract<23:16>(v4258)
  t621 = extract<15:8>(v4258)
  t622 = (extract<31:0>(v4252) | v4229)
  t623 = (v4288 | v4188)
  t624 = (v4164 - v4054)
  t625 = extract<63:56>(v3859)
  t626 = extract<55:48>(v3859)
  t627 = extract<47:40>(v3859)
  t628 = extract<39:32>(v3859)
  t629 = extract<31:24>(v3859)
  t630 = extract<23:16>(v3859)
  t631 = extract<15:8>(v3859)
  t632 = extract<63:56>(v3916)
  t633 = extract<55:48>(v3916)
  t634 = extract<47:40>(v3916)
  t635 = extract<39:32>(v3916)
  t636 = extract<31:24>(v3916)
  t637 = extract<23:16>(v3916)
  t638 = extract<15:8>(v3916)
  t639 = (extract<31:0>(v4174) + zext<?>(v4306))
  t640 = (v4360 - v4296)
  t641 = (v4369 + 0x38ff)
  t642 = extract<63:56>(v4425)
  t643 = extract<55:48>(v4425)
  t644 = extract<47:40>(v4425)
  t645 = extract<39:32>(v4425)
  t646 = extract<31:24>(v4425)
  t647 = extract<23:16>(v4425)
  t648 = extract<15:8>(v4425)
  t649 = extract<63:56>(v4489)
  t650 = extract<55:48>(v4489)
  t651 = extract<47:40>(v4489)
  t652 = extract<39:32>(v4489)
  t653 = extract<31:24>(v4489)
  t654 = extract<23:16>(v4489)
  t655 = extract<15:8>(v4489)
  t656 = extract<63:56>(v4622)
  t657 = extract<55:48>(v4622)
  t658 = extract<47:40>(v4622)
  t659 = extract<39:32>(v4622)
  t660 = extract<31:24>(v4622)
  t661 = extract<23:16>(v4622)
  t662 = extract<15:8>(v4622)
  t663 = extract<63:56>(v6214)
  t664 = extract<55:48>(v6214)
  t665 = extract<47:40>(v6214)
  t666 = extract<39:32>(v6214)
  t667 = extract<31:24>(v6214)
  t668 = extract<23:16>(v6214)
  t669 = extract<15:8>(v6214)
  t670 = extract<63:56>(v6227)
  t671 = extract<55:48>(v6227)
  t672 = extract<47:40>(v6227)
  t673 = extract<39:32>(v6227)
  t674 = extract<31:24>(v6227)
  t675 = extract<23:16>(v6227)
  t676 = extract<15:8>(v6227)
  t677 = extract<63:56>(v6255)
  t678 = extract<55:48>(v6255)
  t679 = extract<47:40>(v6255)
  t680 = extract<39:32>(v6255)
  t681 = extract<31:24>(v6255)
  t682 = extract<23:16>(v6255)
  t683 = extract<15:8>(v6255)
  t684 = extract<63:56>(v6268)
  t685 = extract<55:48>(v6268)
  t686 = extract<47:40>(v6268)
  t687 = extract<39:32>(v6268)
  t688 = extract<31:24>(v6268)
  t689 = extract<23:16>(v6268)
  t690 = extract<15:8>(v6268)
  t691 = (v7176 - v7183)
  t692 = (extract<31:0>(v7200) & extract<31:0>(v7125))
  t693 = extract<63:56>(v6240)
  t694 = extract<55:48>(v6240)
  t695 = extract<47:40>(v6240)
  t696 = extract<39:32>(v6240)
  t697 = extract<31:24>(v6240)
  t698 = extract<23:16>(v6240)
  t699 = extract<15:8>(v6240)
  t700 = extract<63:56>(v7621)
  t701 = extract<55:48>(v7621)
  t702 = extract<47:40>(v7621)
  t703 = extract<39:32>(v7621)
  t704 = extract<31:24>(v7621)
  t705 = extract<23:16>(v7621)
  t706 = extract<15:8>(v7621)
  t707 = extract<63:56>(v7639)
  t708 = extract<55:48>(v7639)
  t709 = extract<47:40>(v7639)
  t710 = extract<39:32>(v7639)
  t711 = extract<31:24>(v7639)
  t712 = extract<23:16>(v7639)
  t713 = extract<15:8>(v7639)
  t714 = extract<63:56>(v8561)
  t715 = extract<55:48>(v8561)
  t716 = extract<47:40>(v8561)
  t717 = extract<39:32>(v8561)
  t718 = extract<31:24>(v8561)
  t719 = extract<23:16>(v8561)
  t720 = extract<15:8>(v8561)
  t721 = extract<63:56>(v8671)
  t722 = extract<55:48>(v8671)
  t723 = extract<47:40>(v8671)
  t724 = extract<39:32>(v8671)
  t725 = extract<31:24>(v8671)
  t726 = extract<23:16>(v8671)
  t727 = extract<15:8>(v8671)
  t728 = extract<63:56>(v8792)
  t729 = extract<55:48>(v8792)
  t730 = extract<47:40>(v8792)
  t731 = extract<39:32>(v8792)
  t732 = extract<31:24>(v8792)
  t733 = extract<23:16>(v8792)
  t734 = extract<15:8>(v8792)
  t735 = extract<63:56>(v8949)
  t736 = extract<55:48>(v8949)
  t737 = extract<47:40>(v8949)
  t738 = extract<39:32>(v8949)
  t739 = extract<31:24>(v8949)
  t740 = extract<23:16>(v8949)
  t741 = extract<15:8>(v8949)
  t742 = extract<63:56>(v9525)
  t743 = extract<55:48>(v9525)
  t744 = extract<47:40>(v9525)
  t745 = extract<39:32>(v9525)
  t746 = extract<31:24>(v9525)
  t747 = extract<23:16>(v9525)
  t748 = extract<15:8>(v9525)
  t749 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v4498, v4499, v4500, v4501, v4502, v4503, v4504, v4505)
  t750 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t751 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t752 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v9274, v9275, v9276, v9277, v9278, v9279, v9280, v9281)
  t753 = concat(v4434, v4435, v4436, v4437, v4438, v4439, v4440, v4441, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t754 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v8958, v8959, v8960, v8961, v8962, v8963, v8964, v8965)
  t755 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v4337, v4338, v4339, v4340, v4341, v4342, v4343, v4344)
  t756 = concat(v8910, v8911, v8912, v8913, v8914, v8915, v8916, v8917, v8899, v8900, v8901, v8902, v8903, v8904, v8905, v8906)
  t757 = extract<63:56>(v10500)
  t758 = extract<55:48>(v10500)
  t759 = extract<47:40>(v10500)
  t760 = extract<39:32>(v10500)
  t761 = extract<31:24>(v10500)
  t762 = extract<23:16>(v10500)
  t763 = extract<15:8>(v10500)
  t764 = extract<63:56>(v10521)
  t765 = extract<55:48>(v10521)
  t766 = extract<47:40>(v10521)
  t767 = extract<39:32>(v10521)
  t768 = extract<31:24>(v10521)
  t769 = extract<23:16>(v10521)
  t770 = extract<15:8>(v10521)
  t771 = extract<63:56>(v9658)
  t772 = extract<55:48>(v9658)
  t773 = extract<47:40>(v9658)
  t774 = extract<39:32>(v9658)
  t775 = extract<31:24>(v9658)
  t776 = extract<23:16>(v9658)
  t777 = extract<15:8>(v9658)
  t778 = (v10584 - v10785)
  t779 = extract<31:0>(v10802)
  t780 = (v10584 - v10811)
  t781 = (v10584 - v10892)
  t782 = ((v10896 == 1) ? 0x1 : 0x0)
  t783 = (v10584 - v10906)
  t784 = (v10584 - v10958)
  t785 = (v10584 - v10972)
  t786 = extract<63:56>(v10584)
  t787 = extract<55:48>(v10584)
  t788 = extract<47:40>(v10584)
  t789 = extract<39:32>(v10584)
  t790 = extract<31:24>(v10584)
  t791 = extract<23:16>(v10584)
  t792 = extract<15:8>(v10584)
  t793 = extract<63:56>(v11155)
  t794 = extract<55:48>(v11155)
  t795 = extract<47:40>(v11155)
  t796 = extract<39:32>(v11155)
  t797 = extract<31:24>(v11155)
  t798 = extract<23:16>(v11155)
  t799 = extract<15:8>(v11155)
  t800 = extract<63:56>(v11172)
  t801 = extract<55:48>(v11172)
  t802 = extract<47:40>(v11172)
  t803 = extract<39:32>(v11172)
  t804 = extract<31:24>(v11172)
  t805 = extract<23:16>(v11172)
  t806 = extract<15:8>(v11172)
  t807 = extract<63:56>(v12134)
  t808 = extract<55:48>(v12134)
  t809 = extract<47:40>(v12134)
  t810 = extract<39:32>(v12134)
  t811 = extract<31:24>(v12134)
  t812 = extract<23:16>(v12134)
  t813 = extract<15:8>(v12134)
  t814 = extract<63:56>(v12147)
  t815 = extract<55:48>(v12147)
  t816 = extract<47:40>(v12147)
  t817 = extract<39:32>(v12147)
  t818 = extract<31:24>(v12147)
  t819 = extract<23:16>(v12147)
  t820 = extract<15:8>(v12147)
  t821 = extract<63:56>(v12160)
  t822 = extract<55:48>(v12160)
  t823 = extract<47:40>(v12160)
  t824 = extract<39:32>(v12160)
  t825 = extract<31:24>(v12160)
  t826 = extract<23:16>(v12160)
  t827 = extract<15:8>(v12160)
  t828 = extract<63:56>(v12124)
  t829 = extract<55:48>(v12124)
  t830 = extract<47:40>(v12124)
  t831 = extract<39:32>(v12124)
  t832 = extract<31:24>(v12124)
  t833 = extract<23:16>(v12124)
  t834 = extract<15:8>(v12124)
  t835 = extract<63:56>(v12370)
  t836 = extract<55:48>(v12370)
  t837 = extract<47:40>(v12370)
  t838 = extract<39:32>(v12370)
  t839 = extract<31:24>(v12370)
  t840 = extract<23:16>(v12370)
  t841 = extract<15:8>(v12370)
  t842 = extract<63:56>(v12504)
  t843 = extract<55:48>(v12504)
  t844 = extract<47:40>(v12504)
  t845 = extract<39:32>(v12504)
  t846 = extract<31:24>(v12504)
  t847 = extract<23:16>(v12504)
  t848 = extract<15:8>(v12504)
  t849 = extract<63:56>(v12645)
  t850 = extract<55:48>(v12645)
  t851 = extract<47:40>(v12645)
  t852 = extract<39:32>(v12645)
  t853 = extract<31:24>(v12645)
  t854 = extract<23:16>(v12645)
  t855 = extract<15:8>(v12645)
  t856 = extract<63:56>(v13029)
  t857 = extract<55:48>(v13029)
  t858 = extract<47:40>(v13029)
  t859 = extract<39:32>(v13029)
  t860 = extract<31:24>(v13029)
  t861 = extract<23:16>(v13029)
  t862 = extract<15:8>(v13029)
  t863 = (v13109 - v13116)
  t864 = (extract<31:0>(v13133) & extract<31:0>(v13058))
  t865 = ((((~(v10822) & ~(v10826)) == 1) ? 0x1 : 0x0) & extract<7:0>(v13419))
  t866 = zext<?>(v13446)
  t867 = extract<63:56>(v13448)
  t868 = extract<55:48>(v13448)
  t869 = extract<47:40>(v13448)
  t870 = extract<39:32>(v13448)
  t871 = extract<31:24>(v13447)
  t872 = extract<23:16>(v13447)
  t873 = extract<15:8>(v13447)
  t874 = extract<63:56>(v13461)
  t875 = extract<55:48>(v13461)
  t876 = extract<47:40>(v13461)
  t877 = extract<39:32>(v13461)
  t878 = extract<31:24>(v13461)
  t879 = extract<23:16>(v13461)
  t880 = extract<15:8>(v13461)
  t881 = extract<63:56>(v13574)
  t882 = extract<55:48>(v13574)
  t883 = extract<47:40>(v13574)
  t884 = extract<39:32>(v13574)
  t885 = extract<31:24>(v13574)
  t886 = extract<23:16>(v13574)
  t887 = extract<15:8>(v13574)
  t888 = extract<31:0>(v13419)
  t889 = (extract<7:0>(v13419) & (((~(v10917) & ~(v10921)) == 1) ? 0x1 : 0x0))
  t890 = zext<?>(v13873)
  t891 = extract<63:56>(v13875)
  t892 = extract<55:48>(v13875)
  t893 = extract<47:40>(v13875)
  t894 = extract<39:32>(v13875)
  t895 = extract<31:24>(v13874)
  t896 = extract<23:16>(v13874)
  t897 = extract<15:8>(v13874)
  t898 = extract<63:56>(v14136)
  t899 = extract<55:48>(v14136)
  t900 = extract<47:40>(v14136)
  t901 = extract<39:32>(v14136)
  t902 = extract<31:24>(v14136)
  t903 = extract<23:16>(v14136)
  t904 = extract<15:8>(v14136)
  t905 = extract<31:0>(v14386)
  t906 = extract<31:0>(v14398)
  t907 = ((((~(v10983) & ~(v10987)) == 1) ? 0x1 : 0x0) & extract<7:0>(v14386))
  t908 = zext<?>(v14410)
  t909 = extract<63:56>(v14412)
  t910 = extract<55:48>(v14412)
  t911 = extract<47:40>(v14412)
  t912 = extract<39:32>(v14412)
  t913 = extract<31:24>(v14411)
  t914 = extract<23:16>(v14411)
  t915 = extract<15:8>(v14411)
  t916 = (extract<31:0>(v14443) & extract<31:0>(v14398))
  t917 = extract<63:56>(v14504)
  t918 = extract<55:48>(v14504)
  t919 = extract<47:40>(v14504)
  t920 = extract<39:32>(v14504)
  t921 = extract<31:24>(v14504)
  t922 = extract<23:16>(v14504)
  t923 = extract<15:8>(v14504)
  t924 = extract<63:56>(v14614)
  t925 = extract<55:48>(v14614)
  t926 = extract<47:40>(v14614)
  t927 = extract<39:32>(v14614)
  t928 = extract<31:24>(v14614)
  t929 = extract<23:16>(v14614)
  t930 = extract<15:8>(v14614)
  t931 = extract<63:56>(v14633)
  t932 = extract<55:48>(v14633)
  t933 = extract<47:40>(v14633)
  t934 = extract<39:32>(v14633)
  t935 = (extract<7:0>(v14386) ^ 0x1)
  t936 = zext<?>(v14660)
  t937 = (v14664 | v14661)
  t938 = (v14667 | v13874)
  t939 = (((v10962 == 1) ? 0x1 : 0x0) | (extract<7:0>(v14386) ^ 0x1))
  t940 = zext<?>(v14692)
  t941 = (v14693 & v14684)
  t942 = (v14696 & 0x1)
  t943 = (v14716 | v14485)
  t944 = extract<63:56>(v14796)
  t945 = extract<55:48>(v14796)
  t946 = extract<47:40>(v14796)
  t947 = extract<39:32>(v14796)
  t948 = extract<31:24>(v14796)
  t949 = extract<23:16>(v14796)
  t950 = extract<15:8>(v14796)
  t951 = extract<63:56>(v14813)
  t952 = extract<55:48>(v14813)
  t953 = extract<47:40>(v14813)
  t954 = extract<39:32>(v14813)
  t955 = extract<31:24>(v14813)
  t956 = extract<23:16>(v14813)
  t957 = extract<15:8>(v14813)
  t958 = extract<63:56>(v14836)
  t959 = extract<55:48>(v14836)
  t960 = extract<47:40>(v14836)
  t961 = extract<39:32>(v14836)
  t962 = extract<31:24>(v14836)
  t963 = extract<23:16>(v14836)
  t964 = extract<15:8>(v14836)
  t965 = extract<63:56>(v14745)
  t966 = extract<55:48>(v14745)
  t967 = extract<47:40>(v14745)
  t968 = extract<39:32>(v14745)
  t969 = extract<31:24>(v14745)
  t970 = extract<23:16>(v14745)
  t971 = extract<15:8>(v14745)
  t972 = ((0x1 | ((v10896 == 1) ? 0x1 : 0x0)) & (v14660 | ((v10896 == 1) ? 0x1 : 0x0)))
  t973 = zext<?>(v14889)
  t974 = extract<63:56>(v14904)
  t975 = extract<55:48>(v14904)
  t976 = extract<47:40>(v14904)
  t977 = extract<39:32>(v14904)
  t978 = extract<31:24>(v14904)
  t979 = extract<23:16>(v14904)
  t980 = extract<15:8>(v14904)
  t981 = extract<63:56>(v14973)
  t982 = extract<55:48>(v14973)
  t983 = extract<47:40>(v14973)
  t984 = extract<39:32>(v14973)
  t985 = extract<31:24>(v14973)
  t986 = extract<23:16>(v14973)
  t987 = extract<15:8>(v14973)
  t988 = extract<63:56>(v15002)
  t989 = extract<55:48>(v15002)
  t990 = extract<47:40>(v15002)
  t991 = extract<39:32>(v15002)
  t992 = extract<31:24>(v15002)
  t993 = extract<23:16>(v15002)
  t994 = extract<15:8>(v15002)
  t995 = extract<63:56>(v15126)
  t996 = extract<55:48>(v15126)
  t997 = extract<47:40>(v15126)
  t998 = extract<39:32>(v15126)
  t999 = extract<31:24>(v15126)
  t1000 = extract<23:16>(v15126)
  t1001 = extract<15:8>(v15126)
  t1002 = extract<63:56>(v15220)
  t1003 = extract<55:48>(v15220)
  t1004 = extract<47:40>(v15220)
  t1005 = extract<39:32>(v15220)
  t1006 = extract<31:24>(v15220)
  t1007 = extract<23:16>(v15220)
  t1008 = extract<15:8>(v15220)
  t1009 = extract<63:56>(v15255)
  t1010 = extract<55:48>(v15255)
  t1011 = extract<47:40>(v15255)
  t1012 = extract<39:32>(v15255)
  t1013 = extract<31:24>(v15255)
  t1014 = extract<23:16>(v15255)
  t1015 = extract<15:8>(v15255)
  t1016 = extract<63:56>(v15290)
  t1017 = extract<55:48>(v15290)
  t1018 = extract<47:40>(v15290)
  t1019 = extract<39:32>(v15290)
  t1020 = extract<31:24>(v15290)
  t1021 = extract<23:16>(v15290)
  t1022 = extract<15:8>(v15290)
  t1023 = extract<63:56>(v15377)
  t1024 = extract<55:48>(v15377)
  t1025 = extract<47:40>(v15377)
  t1026 = extract<39:32>(v15377)
  t1027 = extract<31:24>(v15377)
  t1028 = extract<23:16>(v15377)
  t1029 = extract<15:8>(v15377)
  t1030 = extract<63:56>(v15449)
  t1031 = extract<55:48>(v15449)
  t1032 = extract<47:40>(v15449)
  t1033 = extract<39:32>(v15449)
  t1034 = extract<31:24>(v15449)
  t1035 = extract<23:16>(v15449)
  t1036 = extract<15:8>(v15449)
  t1037 = extract<63:56>(v15480)
  t1038 = extract<55:48>(v15480)
  t1039 = extract<47:40>(v15480)
  t1040 = extract<39:32>(v15480)
  t1041 = extract<31:24>(v15480)
  t1042 = extract<23:16>(v15480)
  t1043 = extract<15:8>(v15480)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f7f57c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1426662d5: mov rbp, rsp
    rbp = v2770;

    // 0x1426662dc: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1426662e8: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x1426662f0: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x1426662f8: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x142666336: mov r11, rax
    r11 = v2859;

    // 0x142666368: mov rax, r10
    rax = v2807;

    // 0x14266636b: xor rax, rsi
    rax = v2918;

    // 0x142666372: mov rcx, rax
    rcx = v2929;

    // 0x142666379: mov rdx, rax
    rdx = v2929;

    // 0x142666390: mov r8, r10
    r8 = v2807;

    // 0x142666393: xor r8, rdi
    r8 = v2965;

    // 0x14266639a: mov rcx, r8
    rcx = v2976;

    // 0x1426663a1: mov rax, r8
    rax = v2976;

    // 0x1426663c3: mov rdi, r10
    rdi = v2807;

    // 0x1426663c6: mov r14, r10
    r14 = v2807;

    // 0x1426663c9: xor rdi, rsi
    rdi = v3027;

    // 0x1426663d0: mov rcx, rdi
    rcx = v3040;

    // 0x1426663d7: mov r10, rdi
    r10 = v3040;

    // 0x14266640f: mov rdi, r14
    rdi = v3031;

    // 0x142666416: xor rdi, rsi
    rdi = v3106;

    // 0x14266641d: mov rcx, rdi
    rcx = v3128;

    // 0x142666424: mov r10, rdi
    r10 = v3128;

    // 0x142666460: mov rsi, r14
    rsi = v3031;

    // 0x142666463: xor rsi, rdx
    rsi = v3215;

    // 0x14266646a: mov rcx, rsi
    rcx = v3226;

    // 0x142666471: mov r10, rsi
    r10 = v3226;

    // 0x142666494: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1426664a6: mov r11, rsi
    r11 = v3290;

    // 0x1426664a9: xor r11, r10
    r11 = t1;

    // 0x1426664ac: imul r11, r10
    r11 = t2;

    // 0x1426664b0: mov rcx, r11
    rcx = v3305;

    // 0x1426664b3: shr rcx, 0x3c
    rcx = t3;

    // 0x1426664b7: mov rax, r11
    rax = v3305;

    // 0x1426664ba: shr rax, 0x20
    rax = t4;

    // 0x1426664be: shr rax, cl
    rax = t5;

    // 0x1426664c7: xor rax, r11
    rax = t6;

    // 0x1426664ca: imul rax, r10
    rax = t7;

    // 0x1426664d8: mov r10, rsi
    r10 = v3290;

    // 0x1426664db: xor r10, r8
    r10 = t8;

    // 0x1426664de: imul r10, r8
    r10 = t9;

    // 0x1426664e2: mov rcx, r10
    rcx = v3367;

    // 0x1426664e5: shr rcx, 0x3c
    rcx = t10;

    // 0x1426664e9: mov rdi, r10
    rdi = v3367;

    // 0x1426664ec: shr rdi, 0x20
    rdi = t11;

    // 0x1426664f0: shr rdi, cl
    rdi = t12;

    // 0x1426664f3: xor rdi, r10
    rdi = t13;

    // 0x1426664f6: imul rdi, r8
    rdi = t14;

    // 0x1426664fa: xor rdi, rax
    rdi = t15;

    // 0x142666507: mov r10, rsi
    r10 = v3290;

    // 0x14266650a: xor r10, r8
    r10 = t16;

    // 0x14266650d: imul r10, r8
    r10 = t17;

    // 0x142666511: mov rcx, r10
    rcx = v3425;

    // 0x142666514: shr rcx, 0x3c
    rcx = t18;

    // 0x142666518: mov r11, r10
    r11 = v3425;

    // 0x14266651b: shr r11, 0x20
    r11 = t19;

    // 0x14266651f: shr r11, cl
    r11 = t20;

    // 0x14266652c: xor rcx, rdi
    rcx = t21;

    // 0x14266652f: xor r11, r10
    r11 = t22;

    // 0x142666532: imul r11, r8
    r11 = t23;

    // 0x142666536: xor r11, rax
    r11 = t24;

    // 0x142666543: xor rdi, r11
    rdi = t25;

    // 0x142666546: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x14266654a: add r8, rdx
    r8 = v3490;

    // 0x14266654d: mov r13, r8
    r13 = v3492;

    // 0x142666568: sub r14, rdx
    r14 = v3533;

    // 0x14266656f: or rdi, rcx
    rdi = t26;

    // 0x142666572: sete dil
    rdi = t27;

    // 0x142666580: mov r10, rsi
    r10 = v3290;

    // 0x142666583: xor r10, r8
    r10 = t28;

    // 0x142666586: imul r10, r8
    r10 = t29;

    // 0x14266658a: mov rcx, r10
    rcx = v3567;

    // 0x14266658d: shr rcx, 0x3c
    rcx = t30;

    // 0x142666591: mov r11, r10
    r11 = v3567;

    // 0x142666594: shr r11, 0x20
    r11 = t31;

    // 0x142666598: shr r11, cl
    r11 = t32;

    // 0x14266659b: xor r11, r10
    r11 = t33;

    // 0x14266659e: imul r11, r8
    r11 = t34;

    // 0x1426665a5: xor r11, rax
    r11 = t35;

    // 0x1426665b7: sete dil
    rdi = t36;

    // 0x1426665bb: mov r11, rdi
    r11 = v3638;

    // 0x1426665c8: mov r8, rsi
    r8 = v3290;

    // 0x1426665cb: xor r8, rdi
    r8 = t37;

    // 0x1426665ce: imul r8, rdi
    r8 = t38;

    // 0x1426665d2: mov rcx, r8
    rcx = v3653;

    // 0x1426665d5: shr rcx, 0x3c
    rcx = t39;

    // 0x1426665d9: mov r10, r8
    r10 = v3653;

    // 0x1426665dc: shr r10, 0x20
    r10 = t40;

    // 0x1426665e0: shr r10, cl
    r10 = t41;

    // 0x1426665e9: xor r10, r8
    r10 = t42;

    // 0x1426665ec: imul r10, rdi
    r10 = t43;

    // 0x1426665f0: xor r10, rax
    r10 = t44;

    // 0x1426665f3: sub r10, rdx
    r10 = v3702;

    // 0x1426665f6: sub r10, r14
    r10 = v3709;

    // 0x142666603: add rax, r10
    rax = t45;

    // 0x142666606: add r14, r13
    r14 = v3500;

    // 0x14266661e: add rcx, rax
    rcx = v3745;

    // 0x142666656: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14266665b: sub r15, rax
    r15 = t46;

    // 0x14266665e: or r11, qword ptr [rbp - 0x18]
    r11 = v3515;

    // 0x142666666: add r15, rax
    r15 = v3838;

    // 0x142666677: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14266667c: sub rbx, rax
    rbx = t47;

    // 0x142666687: add rbx, rax
    rbx = v3891;

    // 0x1426666a2: add rcx, rax
    rcx = v3930;

    // 0x1426666b4: mov ecx, esi
    rcx = t48;

    // 0x1426666b6: and ecx, r11d
    rcx = t49;

    // 0x1426666be: mov edx, esi
    rdx = t50;

    // 0x1426666c0: and edx, eax
    rdx = t51;

    // 0x1426666c2: add edx, edx
    rdx = t52;

    // 0x1426666c4: add eax, esi
    rax = t53;

    // 0x1426666c6: and eax, r11d
    rax = t54;

    // 0x1426666c9: neg edx
    rdx = t55;

    // 0x1426666cb: add edx, esi
    rdx = t56;

    // 0x1426666cd: add edx, 0x10bfbf
    rdx = t57;

    // 0x1426666d3: and edx, r11d
    rdx = t58;

    // 0x1426666d6: mov r14, rsi
    r14 = v3290;

    // 0x1426666d9: shr r14, 0x17
    r14 = t59;

    // 0x1426666dd: mov edi, r14d
    rdi = t60;

    // 0x1426666e0: and edi, r11d
    rdi = t61;

    // 0x1426666e6: mov r9, rsi
    r9 = v3290;

    // 0x1426666e9: shr r9, 0x16
    r9 = t62;

    // 0x1426666ed: and r9d, 0x27a19c
    r9 = t63;

    // 0x1426666f8: seta dil
    rdi = t64;

    // 0x1426666fe: adc r14d, 0x13d0ce
    r14 = t65;

    // 0x142666705: mov eax, r14d
    rax = t65;

    // 0x142666708: sub eax, r9d
    rax = t66;

    // 0x14266670b: sub eax, edi
    rax = t67;

    // 0x14266670d: mov r8d, eax
    r8 = t67;

    // 0x142666710: shl rax, 0x17
    rax = t68;

    // 0x142666714: or rdx, rax
    rdx = t69;

    // 0x142666717: and r8d, r11d
    r8 = t70;

    // 0x14266671a: and r14d, r11d
    r14 = t71;

    // 0x14266671d: mov r11, rsi
    r11 = v3290;

    // 0x142666720: shr r11, 0x2e
    r11 = t72;

    // 0x142666724: shr rsi, 0x2d
    rsi = t73;

    // 0x142666728: and esi, 0x71fe
    rsi = t74;

    // 0x14266672e: or r9d, edi
    r9 = t75;

    // 0x142666731: neg r9d
    r9 = t76;

    // 0x14266673d: sete cl
    rcx = t77;

    // 0x142666740: and ecx, edi
    rcx = t78;

    // 0x142666747: seta al
    rax = t79;

    // 0x14266674a: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x142666752: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x14266675a: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x14266676a: mov r10, qword ptr [rbp - 0x60]
    r10 = v2899;

    // 0x14266676e: mov r13, qword ptr [rbp - 0x50]
    r13 = v3184;

    // 0x142666777: or eax, ecx
    rax = t80;

    // 0x142666779: or eax, esi
    rax = t81;

    // 0x14266677f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3768;

    // 0x142666791: mov rcx, qword ptr [rbp - 8]
    rcx = v3940;

    // 0x14266679d: adc r11d, 0
    r11 = t82;

    // 0x1426667a1: sub r11d, eax
    r11 = t83;

    // 0x1426667ae: and rax, rdx
    rax = t84;

    // 0x1426667b1: add r11d, 0x38ff
    r11 = t85;

    // 0x1426667b8: shl r11, 0x2e
    r11 = t86;

    // 0x1426667bc: sub rax, r8
    rax = t87;

    // 0x1426667bf: add rax, r11
    rax = t88;

    // 0x1426667c2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3848;

    // 0x1426667ca: add rax, r8
    rax = v4256;

    // 0x1426667ed: add rcx, rax
    rcx = v4450;

    // 0x1426667fd: mov rax, qword ptr [rbp - 0x20]
    rax = v4258;

    // 0x142666801: sub rdi, rax
    rdi = t89;

    // 0x142666808: add rdi, rax
    rdi = v4475;

    // 0x142666845: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3515;

    // 0x142666862: mov rdx, rcx
    rdx = v4560;

    // 0x14266686f: add rcx, rdx
    rcx = v4566;

    // 0x142666877: add rax, qword ptr [rbp - 0x40]
    rax = v2805;

    // 0x14266687b: add rax, rcx
    rax = v4580;

    // 0x142666892: pop rbp
    rbp = v2057;

    // 0x141d549c8: mov rbp, rsp
    rbp = v4627;

    // 0x141d549d2: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v4347;

    // 0x141d549da: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v4523;

    // 0x141d54a0d: mov r8, rcx
    r8 = v4655;

    // 0x141d54a10: mov rsi, rcx
    rsi = v4655;

    // 0x141d54a41: mov rax, rsi
    rax = v4701;

    // 0x141d54a67: or r14, rax
    r14 = v4838;

    // 0x141d54a91: mov rsi, rcx
    rsi = v4895;

    // 0x141d54ab2: mov rcx, rdx
    rcx = v4649;

    // 0x141d54abf: add r14, rax
    r14 = v4845;

    // 0x141d54af8: add r14, rdx
    r14 = v4951;

    // 0x141d54b31: mov r10, rdi
    r10 = v4651;

    // 0x141d54b3b: sub rsi, rax
    rsi = v5091;

    // 0x141d54b3e: sub rsi, rdx
    rsi = v5099;

    // 0x141d54b4e: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v4460;

    // 0x141d54b62: mov rdi, rdx
    rdi = v5125;

    // 0x141d54b76: mov rcx, r9
    rcx = v5163;

    // 0x141d54b84: mov r15, rsi
    r15 = v5176;

    // 0x141d54b96: add r15, r11
    r15 = v5189;

    // 0x141d54b99: mov r11, r15
    r11 = v5204;

    // 0x141d54b9c: add r15, rcx
    r15 = v5169;

    // 0x141d54c00: mov r13, r15
    r13 = v5214;

    // 0x141d54c54: mov r8, qword ptr [rbp - 0x98]
    r8 = v5125;

    // 0x141d54c5b: mov rax, r8
    rax = v5487;

    // 0x141d54c73: mov rax, rbx
    rax = v5266;

    // 0x141d54ce2: mov r15, rcx
    r15 = v5738;

    // 0x141d54cf1: mov rcx, r8
    rcx = v5487;

    // 0x141d54cf7: mov r11, r8
    r11 = v5487;

    // 0x141d54cfa: mov r13, r8
    r13 = v5487;

    // 0x141d54d16: mov r12, r9
    r12 = v5802;

    // 0x141d54d1d: add r12, rax
    r12 = v5787;

    // 0x141d54d27: mov rbx, rsi
    rbx = v5823;

    // 0x141d54d2e: add rbx, r12
    rbx = v5815;

    // 0x141d54d39: add rcx, rcx
    rcx = v5846;

    // 0x141d54d42: add r8, rbx
    r8 = v5861;

    // 0x141d54d45: mov rdi, r8
    rdi = v5863;

    // 0x141d54d48: sub r8, rcx
    r8 = v5863;

    // 0x141d54d7c: lea rdx, [rcx + r15]
    rdx = v5745;

    // 0x141d54d8f: mov rax, r13
    rax = v5771;

    // 0x141d54db9: mov rax, r10
    rax = v5890;

    // 0x141d54e07: add rcx, rax
    rcx = v6135;

    // 0x141d54e0a: sub rcx, rdx
    rcx = v6153;

    // 0x141d54e0d: add rdx, qword ptr [rbp - 0x18]
    rdx = v5239;

    // 0x141d54e23: add rax, rcx
    rax = v6187;

    // 0x141d54e26: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2673;

    // 0x141d54e2d: mov r12, qword ptr [rcx]
    r12 = v4312;

    // 0x141d54e37: mov rdx, qword ptr [rcx + 8]
    rdx = v3859;

    // 0x141d54e42: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2054;

    // 0x141d54e4a: mov r13, qword ptr [rcx + 0x88]
    r13 = v2058;

    // 0x141d54e51: mov rdx, qword ptr [rcx + 0xc0]
    rdx = v2390;

    // 0x141d54e5f: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x141d54e6d: mov rdx, qword ptr [rcx + 0x158]
    rdx = v2059;

    // 0x141d54e7b: mov r11, qword ptr [rcx + 0x170]
    r11 = v4489;

    // 0x141d54e82: mov rcx, qword ptr [rcx + 0x198]
    rcx = v4508;

    // 0x141d54e8d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5222;

    // 0x141d54e95: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4655;

    // 0x141d54ea9: mov r9, qword ptr [rbp - 0x58]
    r9 = v4714;

    // 0x141d54ec7: mov r8, qword ptr [rbp - 0x50]
    r8 = v4793;

    // 0x141d54ee6: or rsi, rax
    rsi = v6398;

    // 0x141d54ef4: mov rax, r10
    rax = v6423;

    // 0x141d54efa: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4895;

    // 0x141d54f09: mov rsi, rdx
    rsi = v6309;

    // 0x141d54f1b: mov rdx, rcx
    rdx = v6480;

    // 0x141d54f3c: or rdi, rdx
    rdi = v6536;

    // 0x141d54f46: mov rax, r10
    rax = v6423;

    // 0x141d54f69: mov rdx, rcx
    rdx = v6612;

    // 0x141d54f8a: or rdi, rdx
    rdi = v6668;

    // 0x141d54f9a: mov rax, r10
    rax = v6423;

    // 0x141d54fb3: mov rsi, r9
    rsi = v6330;

    // 0x141d54fb8: mov rcx, rsi
    rcx = v6746;

    // 0x141d54fd9: or rdx, rcx
    rdx = v6801;

    // 0x141d54fdc: mov r14, rdx
    r14 = v6815;

    // 0x141d54fed: mov rdx, r11
    rdx = v6281;

    // 0x141d54ff0: xor rdx, rax
    rdx = t90;

    // 0x141d54ff3: imul rdx, rax
    rdx = t91;

    // 0x141d54ff7: mov rcx, rdx
    rcx = v6846;

    // 0x141d54ffa: shr rcx, 0x3c
    rcx = t92;

    // 0x141d54ffe: mov rsi, rdx
    rsi = v6846;

    // 0x141d55001: shr rsi, 0x20
    rsi = t93;

    // 0x141d55005: shr rsi, cl
    rsi = t94;

    // 0x141d55008: xor rsi, rdx
    rsi = t95;

    // 0x141d55015: mov r8, r11
    r8 = v6281;

    // 0x141d55018: xor r8, rdi
    r8 = t96;

    // 0x141d5501b: imul r8, rdi
    r8 = t97;

    // 0x141d5501f: mov rcx, r8
    rcx = v6893;

    // 0x141d55022: shr rcx, 0x3c
    rcx = t98;

    // 0x141d55026: mov rdx, r8
    rdx = v6893;

    // 0x141d55029: shr rdx, 0x20
    rdx = t99;

    // 0x141d5502d: shr rdx, cl
    rdx = t100;

    // 0x141d55030: imul rsi, rax
    rsi = t101;

    // 0x141d55034: xor rdx, r8
    rdx = t102;

    // 0x141d55037: imul rdx, rdi
    rdx = t103;

    // 0x141d5503b: xor rsi, rdx
    rsi = t104;

    // 0x141d55048: mov r8, r11
    r8 = v6281;

    // 0x141d5504b: xor r8, rdi
    r8 = t105;

    // 0x141d5504e: imul r8, rdi
    r8 = t106;

    // 0x141d55052: mov rcx, r8
    rcx = v6955;

    // 0x141d55055: shr rcx, 0x3c
    rcx = t107;

    // 0x141d55059: mov r9, r8
    r9 = v6955;

    // 0x141d5505c: shr r9, 0x20
    r9 = t108;

    // 0x141d55060: shr r9, cl
    r9 = t109;

    // 0x141d5506d: add rax, rsi
    rax = t110;

    // 0x141d55070: xor r9, r8
    r9 = t111;

    // 0x141d55073: imul r9, rdi
    r9 = t112;

    // 0x141d55077: xor r9, rdx
    r9 = t113;

    // 0x141d55084: xor rdi, r9
    rdi = t114;

    // 0x141d55091: mov r8, r11
    r8 = v6281;

    // 0x141d55094: xor r8, rsi
    r8 = t115;

    // 0x141d55097: imul r8, rsi
    r8 = t116;

    // 0x141d5509b: mov rcx, r8
    rcx = v7032;

    // 0x141d5509e: shr rcx, 0x3c
    rcx = t117;

    // 0x141d550a2: mov r9, r8
    r9 = v7032;

    // 0x141d550a5: shr r9, 0x20
    r9 = t118;

    // 0x141d550a9: shr r9, cl
    r9 = t119;

    // 0x141d550ac: xor r9, r8
    r9 = t120;

    // 0x141d550af: imul r9, rsi
    r9 = t121;

    // 0x141d550b3: xor r9, rdx
    r9 = t122;

    // 0x141d550c0: xor rcx, r9
    rcx = t123;

    // 0x141d550d3: or rcx, rdi
    rcx = t124;

    // 0x141d550d6: sete sil
    rsi = t125;

    // 0x141d550e4: xor r11, rdi
    r11 = t126;

    // 0x141d550e7: imul r11, rdi
    r11 = t127;

    // 0x141d550eb: mov rcx, r11
    rcx = v7136;

    // 0x141d550ee: shr rcx, 0x3c
    rcx = t128;

    // 0x141d550f2: mov r9, r11
    r9 = v7136;

    // 0x141d550f5: shr r9, 0x20
    r9 = t129;

    // 0x141d550f9: shr r9, cl
    r9 = t130;

    // 0x141d550fc: xor r9, r11
    r9 = t131;

    // 0x141d550ff: imul r9, rdi
    r9 = t132;

    // 0x141d55103: xor r9, rdx
    r9 = t133;

    // 0x141d55116: sete r14b
    r14 = t134;

    // 0x141d5511a: and r14d, esi
    r14 = t135;

    // 0x141d55127: mov rdi, r13
    rdi = v6240;

    // 0x141d5512a: xor rdi, rdx
    rdi = t136;

    // 0x141d5512d: imul rdi, rdx
    rdi = t137;

    // 0x141d55131: mov rcx, rdi
    rcx = v7221;

    // 0x141d55134: shr rcx, 0x3c
    rcx = t138;

    // 0x141d55138: mov rsi, rdi
    rsi = v7221;

    // 0x141d5513b: shr rsi, 0x20
    rsi = t139;

    // 0x141d5513f: shr rsi, cl
    rsi = t140;

    // 0x141d55142: imul r14, rax
    r14 = t141;

    // 0x141d55146: xor rsi, rdi
    rsi = t142;

    // 0x141d55149: imul rsi, rdx
    rsi = t143;

    // 0x141d55157: mov rdi, r13
    rdi = v6240;

    // 0x141d5515a: xor rdi, rdx
    rdi = t144;

    // 0x141d5515d: imul rdi, rdx
    rdi = t145;

    // 0x141d55161: mov rcx, rdi
    rcx = v7276;

    // 0x141d55164: shr rcx, 0x3c
    rcx = t146;

    // 0x141d55168: mov rax, rdi
    rax = v7276;

    // 0x141d5516b: shr rax, 0x20
    rax = t147;

    // 0x141d5516f: shr rax, cl
    rax = t148;

    // 0x141d55172: xor rax, rdi
    rax = t149;

    // 0x141d55175: imul rax, rdx
    rax = t150;

    // 0x141d55179: xor rsi, rax
    rsi = t151;

    // 0x141d55186: xor rdx, rsi
    rdx = t152;

    // 0x141d55193: mov r9, r13
    r9 = v6240;

    // 0x141d55196: xor r9, rdi
    r9 = t153;

    // 0x141d55199: imul r9, rdi
    r9 = t154;

    // 0x141d5519d: mov rcx, r9
    rcx = v7343;

    // 0x141d551a0: shr rcx, 0x3c
    rcx = t155;

    // 0x141d551a4: mov rsi, r9
    rsi = v7343;

    // 0x141d551a7: shr rsi, 0x20
    rsi = t156;

    // 0x141d551ab: shr rsi, cl
    rsi = t157;

    // 0x141d551ae: xor rsi, r9
    rsi = t158;

    // 0x141d551b1: imul rsi, rdi
    rsi = t159;

    // 0x141d551b5: xor rsi, rax
    rsi = t160;

    // 0x141d551c2: mov r9, r13
    r9 = v6240;

    // 0x141d551cc: xor r9, rdi
    r9 = t161;

    // 0x141d551cf: imul r9, rdi
    r9 = t162;

    // 0x141d551d3: mov rcx, r9
    rcx = v7412;

    // 0x141d551d6: shr rcx, 0x3c
    rcx = t163;

    // 0x141d551da: mov r10, r9
    r10 = v7412;

    // 0x141d551dd: shr r10, 0x20
    r10 = t164;

    // 0x141d551e1: shr r10, cl
    r10 = t165;

    // 0x141d551ee: xor rcx, rsi
    rcx = t166;

    // 0x141d551f1: or rcx, rdx
    rcx = t167;

    // 0x141d551f4: xor r10, r9
    r10 = t168;

    // 0x141d551f7: imul r10, rdi
    r10 = t169;

    // 0x141d551fb: xor r10, rax
    r10 = t170;

    // 0x141d55208: xor rdx, r10
    rdx = t171;

    // 0x141d5520b: mov rsi, rbx
    rsi = v6435;

    // 0x141d5520e: mov r8, qword ptr [rbp - 0x80]
    r8 = v4651;

    // 0x141d5521f: sub r9, r14
    r9 = t172;

    // 0x141d55222: add r9, 0x3bbb4
    r9 = t173;

    // 0x141d55238: or rdx, rcx
    rdx = t174;

    // 0x141d55240: sete cl
    rcx = t175;

    // 0x141d55245: mov rbx, rcx
    rbx = v7552;

    // 0x141d55259: xor r13, rdx
    r13 = t176;

    // 0x141d5525c: imul r13, rdx
    r13 = t177;

    // 0x141d55260: mov rcx, r13
    rcx = v7581;

    // 0x141d55263: shr rcx, 0x3c
    rcx = t178;

    // 0x141d55267: mov rdi, r13
    rdi = v7581;

    // 0x141d5526a: shr rdi, 0x20
    rdi = t179;

    // 0x141d5526e: shr rdi, cl
    rdi = t180;

    // 0x141d55271: xor rdi, r13
    rdi = t181;

    // 0x141d55274: imul rdi, rdx
    rdi = t182;

    // 0x141d55278: xor rdi, rax
    rdi = t183;

    // 0x141d5527f: lea rax, [r14 + r12]
    rax = t184;

    // 0x141d55287: add r14, r9
    r14 = v7250;

    // 0x141d5528a: mov rax, rdi
    rax = v7621;

    // 0x141d5528d: sub rax, r14
    rax = t185;

    // 0x141d5529a: add r15, rax
    r15 = t186;

    // 0x141d552a7: mov r10, qword ptr [rbp - 0x38]
    r10 = v6283;

    // 0x141d552ab: mov rsi, r10
    rsi = v7682;

    // 0x141d552b5: mov rcx, rsi
    rcx = v7693;

    // 0x141d552bc: mov rax, rsi
    rax = v7693;

    // 0x141d552d0: mov r9, r10
    r9 = v7682;

    // 0x141d552d3: mov r11, r10
    r11 = v7682;

    // 0x141d552dd: mov rcx, r9
    rcx = v7735;

    // 0x141d552e4: mov r10, r9
    r10 = v7735;

    // 0x141d5530c: mov r10, rcx
    r10 = v7795;

    // 0x141d55320: mov rsi, r11
    rsi = v7726;

    // 0x141d5532a: mov rcx, rsi
    rcx = v7826;

    // 0x141d55331: mov rdi, rsi
    rdi = v7826;

    // 0x141d55364: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4990;

    // 0x141d5536b: add r14, r15
    r14 = v7652;

    // 0x141d55378: sub r15, r14
    r15 = t187;

    // 0x141d55389: mov rcx, r10
    rcx = v7802;

    // 0x141d5539f: mov rdi, r11
    rdi = v7726;

    // 0x141d553a9: mov rcx, rdi
    rcx = v7983;

    // 0x141d553b0: mov r10, rdi
    r10 = v7983;

    // 0x141d553e9: mov rdi, r11
    rdi = v7726;

    // 0x141d553f3: mov rcx, rdi
    rcx = v8070;

    // 0x141d553fa: mov r10, rdi
    r10 = v8070;

    // 0x141d55414: sub r10, r14
    r10 = t188;

    // 0x141d55417: sub r10, r15
    r10 = v8126;

    // 0x141d55424: add r11, r10
    r11 = t189;

    // 0x141d55431: mov r12, qword ptr [rbp - 0x10]
    r12 = v6227;

    // 0x141d55435: mov r10, r12
    r10 = v8154;

    // 0x141d55438: xor r10, rax
    r10 = t190;

    // 0x141d5543b: imul r10, rax
    r10 = t191;

    // 0x141d5543f: mov rcx, r10
    rcx = v8165;

    // 0x141d55442: shr rcx, 0x3c
    rcx = t192;

    // 0x141d55446: mov rdx, r10
    rdx = v8165;

    // 0x141d55449: shr rdx, 0x20
    rdx = t193;

    // 0x141d5544d: shr rdx, cl
    rdx = t194;

    // 0x141d5545f: add rcx, r14
    rcx = v7919;

    // 0x141d5546c: sub r9, rcx
    r9 = t195;

    // 0x141d5546f: xor rdx, r10
    rdx = t196;

    // 0x141d55472: imul rdx, rax
    rdx = t197;

    // 0x141d55480: mov r10, r12
    r10 = v8154;

    // 0x141d55483: xor r10, rax
    r10 = t198;

    // 0x141d55486: imul r10, rax
    r10 = t199;

    // 0x141d5548a: mov rcx, r10
    rcx = v8251;

    // 0x141d5548d: shr rcx, 0x3c
    rcx = t200;

    // 0x141d55491: mov rbx, r10
    rbx = v8251;

    // 0x141d55494: shr rbx, 0x20
    rbx = t201;

    // 0x141d55498: shr rbx, cl
    rbx = t202;

    // 0x141d5549b: xor rbx, r10
    rbx = t203;

    // 0x141d5549e: imul rbx, rax
    rbx = t204;

    // 0x141d554a2: xor rbx, rdx
    rbx = t205;

    // 0x141d554af: xor rsi, rbx
    rsi = t206;

    // 0x141d554bc: mov rax, r12
    rax = v8154;

    // 0x141d554bf: xor rax, rbx
    rax = t207;

    // 0x141d554c2: imul rax, rbx
    rax = t208;

    // 0x141d554c6: mov rcx, rax
    rcx = v8318;

    // 0x141d554c9: shr rcx, 0x3c
    rcx = t209;

    // 0x141d554cd: mov r10, rax
    r10 = v8318;

    // 0x141d554d0: shr r10, 0x20
    r10 = t210;

    // 0x141d554d4: shr r10, cl
    r10 = t211;

    // 0x141d554d7: xor r10, rax
    r10 = t212;

    // 0x141d554da: imul r10, rbx
    r10 = t213;

    // 0x141d554de: xor r10, rdx
    r10 = t214;

    // 0x141d554eb: mov rax, r12
    rax = v8154;

    // 0x141d554ee: xor rax, rdi
    rax = t215;

    // 0x141d554f1: imul rax, rdi
    rax = t216;

    // 0x141d554f5: mov rcx, rax
    rcx = v8376;

    // 0x141d554f8: shr rcx, 0x3c
    rcx = t217;

    // 0x141d554fc: mov rbx, rax
    rbx = v8376;

    // 0x141d554ff: shr rbx, 0x20
    rbx = t218;

    // 0x141d55503: shr rbx, cl
    rbx = t219;

    // 0x141d55510: xor rcx, r10
    rcx = t220;

    // 0x141d55513: or rcx, rsi
    rcx = t221;

    // 0x141d55516: xor rbx, rax
    rbx = t222;

    // 0x141d55519: imul rbx, rdi
    rbx = t223;

    // 0x141d5551d: xor rbx, rdx
    rbx = t224;

    // 0x141d5552a: xor rax, rbx
    rax = t225;

    // 0x141d5552d: mov rdi, r8
    rdi = v7486;

    // 0x141d55535: mov r8, qword ptr [rbp - 0x40]
    r8 = v5056;

    // 0x141d5554e: or rax, rcx
    rax = t226;

    // 0x141d55551: sete r10b
    r10 = t227;

    // 0x141d5555f: mov rdi, r12
    rdi = v8154;

    // 0x141d55562: xor rdi, rsi
    rdi = t228;

    // 0x141d55565: imul rdi, rsi
    rdi = t229;

    // 0x141d55569: mov rcx, rdi
    rcx = v8514;

    // 0x141d5556c: shr rcx, 0x3c
    rcx = t230;

    // 0x141d55570: mov rax, rdi
    rax = v8514;

    // 0x141d55573: shr rax, 0x20
    rax = t231;

    // 0x141d55577: shr rax, cl
    rax = t232;

    // 0x141d5557d: xor rax, rdi
    rax = t233;

    // 0x141d55580: imul rax, rsi
    rax = t234;

    // 0x141d55584: xor rax, rdx
    rax = t235;

    // 0x141d5558b: mov rcx, rax
    rcx = v8561;

    // 0x141d5558e: sub rcx, r14
    rcx = t236;

    // 0x141d55591: sub rcx, r15
    rcx = v8581;

    // 0x141d55594: sub rcx, r11
    rcx = v8589;

    // 0x141d55597: sub rcx, r9
    rcx = v8597;

    // 0x141d555a4: add rdx, rcx
    rdx = t237;

    // 0x141d555a7: mov r12, qword ptr [rbp - 0x28]
    r12 = v7526;

    // 0x141d555ab: add r12, qword ptr [rbp - 0x20]
    r12 = v7639;

    // 0x141d555af: add r12, qword ptr [rbp - 0x48]
    r12 = v8625;

    // 0x141d555b3: add r12, qword ptr [rbp - 0xa0]
    r12 = v8633;

    // 0x141d555ba: add r12, r9
    r12 = v8641;

    // 0x141d555cb: add r12, rax
    r12 = t238;

    // 0x141d555ce: add r12, rdx
    r12 = v8663;

    // 0x141d555d5: or r13, qword ptr [rbp - 0xa8]
    r13 = v7937;

    // 0x141d555ef: mov r15, qword ptr [rbp - 0xb8]
    r15 = v7552;

    // 0x141d55603: mov rdx, qword ptr [rbp - 0x108]
    rdx = v6214;

    // 0x141d5560a: mov r13, qword ptr [rbp - 0xd0]
    r13 = v6240;

    // 0x141d55611: sub rdx, r13
    rdx = t239;

    // 0x141d5561b: imul r8, rdx
    r8 = v8757;

    // 0x141d5561f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8039;

    // 0x141d5562d: add r8, r13
    r8 = t240;

    // 0x141d55630: mov r9, qword ptr [rbp - 0x38]
    r9 = v6283;

    // 0x141d55634: mov rax, qword ptr [rbp - 0x10]
    rax = v6227;

    // 0x141d55638: sub rax, r9
    rax = t241;

    // 0x141d5563b: mov r11, r10
    r11 = v8543;

    // 0x141d5563e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8470;

    // 0x141d55642: or r11, rcx
    r11 = v8814;

    // 0x141d55645: mov r14b, byte ptr [rbp - 1]
    r14 = t242;

    // 0x141d55653: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6405;

    // 0x141d55657: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6437;

    // 0x141d55663: mov rdx, qword ptr [rbp - 0x100]
    rdx = v6543;

    // 0x141d5566a: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v6571;

    // 0x141d55679: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v6675;

    // 0x141d55680: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v6712;

    // 0x141d5568b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6815;

    // 0x141d5568f: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v7096;

    // 0x141d5569e: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2673;

    // 0x141d556ac: setne r8b
    r8 = t243;

    // 0x141d556b0: or r8b, r14b
    r8 = t243;

    // 0x141d556b3: and r8b, bl
    r8 = t243;

    // 0x141d556ba: or r8, r11
    r8 = v8936;

    // 0x141d556bd: imul r8, rax
    r8 = v8804;

    // 0x141d556c1: add r8, r9
    r8 = t244;

    // 0x141d556c8: mov r8, r13
    r8 = v8755;

    // 0x141d556cb: sub r8, rsi
    r8 = v8968;

    // 0x141d556ce: mov r14, qword ptr [rbp - 0x18]
    r14 = v7513;

    // 0x141d556d2: mov r13, r14
    r13 = v8978;

    // 0x141d556d5: or r13, rcx
    r13 = v8814;

    // 0x141d556d8: or r13, r10
    r13 = v8543;

    // 0x141d556db: mov r11, qword ptr [rbp - 0x48]
    r11 = v8690;

    // 0x141d556df: or r13, r11
    r13 = v8996;

    // 0x141d556e2: or r13, r15
    r13 = v8728;

    // 0x141d556e5: mov rbx, r15
    rbx = v8728;

    // 0x141d556ec: add r8, rsi
    r8 = v8877;

    // 0x141d5570c: add r8, qword ptr [rbp - 0x88]
    r8 = v4655;

    // 0x141d55724: mov r8, qword ptr [rbp - 0x98]
    r8 = v5125;

    // 0x141d55739: mov r12, r8
    r12 = v9068;

    // 0x141d55747: mov r8, qword ptr [rbp - 0x118]
    r8 = v5738;

    // 0x141d5574e: add r8, r12
    r8 = v9093;

    // 0x141d55751: add r12, qword ptr [rbp - 0x110]
    r12 = v6135;

    // 0x141d5575c: add r9, r8
    r9 = v9111;

    // 0x141d5575f: sub r15, r8
    r15 = v9089;

    // 0x141d55762: sub r12, r8
    r12 = v9103;

    // 0x141d5576f: mov rsi, r14
    rsi = v8978;

    // 0x141d5578e: lea rcx, [rsi + rax]
    rcx = v9153;

    // 0x141d55799: mov rdi, rbx
    rdi = v9012;

    // 0x141d557a0: sub rsi, rcx
    rsi = v9149;

    // 0x141d557b1: add rbx, rsi
    rbx = v9190;

    // 0x141d557b8: or r11, rdi
    r11 = v9165;

    // 0x141d557bf: add r9, r11
    r9 = v9211;

    // 0x141d557c2: sub r12, r11
    r12 = v9131;

    // 0x141d557c5: sub r15, r11
    r15 = v9123;

    // 0x141d557c8: mov r14, qword ptr [rbp - 0x30]
    r14 = v8470;

    // 0x141d557d0: add r9, r12
    r9 = v9241;

    // 0x141d557d3: sub r15, r12
    r15 = v9231;

    // 0x141d557da: add r15, r9
    r15 = v9245;

    // 0x141d557e4: mov r9, qword ptr [rbp - 0x120]
    r9 = v6255;

    // 0x141d557eb: mov rax, qword ptr [rbp - 0x70]
    rax = v8843;

    // 0x141d557ef: sub r9, rax
    r9 = v9284;

    // 0x141d557f6: add r9, rax
    r9 = v9286;

    // 0x141d55800: mov rsi, qword ptr [rbp - 0x128]
    rsi = v6268;

    // 0x141d55807: mov rax, qword ptr [rbp - 0x10]
    rax = v8860;

    // 0x141d5580b: sub rsi, rax
    rsi = v9319;

    // 0x141d55812: add rsi, rax
    rsi = v9321;

    // 0x141d5581c: mov r12, rdx
    r12 = v8896;

    // 0x141d55829: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8883;

    // 0x141d5582d: sub rsi, rdx
    rsi = v9356;

    // 0x141d55834: mov r9, qword ptr [rbp - 0xe0]
    r9 = v6201;

    // 0x141d5583b: mov rax, qword ptr [rbp - 0x40]
    rax = v8561;

    // 0x141d5583f: add rax, r9
    rax = t245;

    // 0x141d55842: sub rax, rdx
    rax = v9376;

    // 0x141d55845: add rdx, rsi
    rdx = v9368;

    // 0x141d55848: sub rax, rsi
    rax = v9384;

    // 0x141d55855: add rsi, rax
    rsi = t246;

    // 0x141d5585c: add rsi, rdx
    rsi = v9392;

    // 0x141d55875: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7621;

    // 0x141d55879: add rdx, r9
    rdx = t247;

    // 0x141d5587c: sub rdx, rax
    rdx = t248;

    // 0x141d5587f: mov rsi, rdx
    rsi = v9460;

    // 0x141d5588c: add rdx, rsi
    rdx = t249;

    // 0x141d558a0: add rsi, rdx
    rsi = v9486;

    // 0x141d558b5: mov rsi, qword ptr [rbp - 0x130]
    rsi = v6242;

    // 0x141d558bf: add rax, qword ptr [rbp - 0x20]
    rax = t250;

    // 0x141d558cb: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9171;

    // 0x141d558cf: sub rdx, rbx
    rdx = v9544;

    // 0x141d558dc: add rax, rdx
    rax = v9554;

    // 0x141d558e3: sub rdx, rax
    rdx = v9546;

    // 0x141d558e6: mov r9, rdx
    r9 = v9568;

    // 0x141d558f3: add rdx, r9
    rdx = v9578;

    // 0x141d558fa: add r8, rsi
    r8 = v9515;

    // 0x141d558fd: add r8, rcx
    r8 = v9592;

    // 0x141d55900: add r8, rbx
    r8 = v9600;

    // 0x141d55903: add r8, rax
    r8 = v9608;

    // 0x141d55906: add r8, rdx
    r8 = v9616;

    // 0x141d55916: add rax, qword ptr [rbp - 0x28]
    rax = t251;

    // 0x141d55921: pop rbp
    rbp = v4622;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v9494;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v9525;

    // 0x14038d65a: mov rsp, r12
    rsp = v9354;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t252;
    zmm0 = t253;
    zmm0 = t254;
    zmm0 = t255;
    zmm0 = t256;
    zmm0 = t257;
    zmm0 = t258;
    zmm0 = t259;

    // 0x14038d691: mov r12, rsp
    r12 = v10468;

    // 0x1420336c3: mov rax, qword ptr [r12]
    rax = v8671;

    // 0x1420336d1: add rcx, rax
    rcx = t260;

    // 0x1420336e2: add rdx, rax
    rdx = t261;

    // 0x1420336ed: add rcx, qword ptr [r12 + 0xc0]
    rcx = t262;

    // 0x1420336ff: add rax, rcx
    rax = t263;

    // 0x141d549c8: mov rbp, rsp
    rbp = v10560;

    // 0x141d549da: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v10521;

    // 0x141d54a0d: mov r8, rcx
    r8 = v10588;

    // 0x141d54a10: mov rsi, rcx
    rsi = v10588;

    // 0x141d54a41: mov rax, rsi
    rax = v10634;

    // 0x141d54a79: setb cl
    rcx = t264;

    // 0x141d54a8e: seta cl
    rcx = t265;

    // 0x141d54a91: mov rsi, rcx
    rsi = v10828;

    // 0x141d54aa2: xor rcx, rdi
    rcx = t266;

    // 0x141d54aaf: add rax, rcx
    rax = t267;

    // 0x141d54ab2: mov rcx, rdx
    rcx = v10582;

    // 0x141d54ab8: add rax, rcx
    rax = t268;

    // 0x141d54abb: imul rax, rsi
    rax = t269;

    // 0x141d54abf: add r14, rax
    r14 = t270;

    // 0x141d54ae2: seta sil
    rsi = t271;

    // 0x141d54af1: sub rdx, r14
    rdx = t272;

    // 0x141d54af4: imul rdx, rsi
    rdx = t273;

    // 0x141d54af8: add r14, rdx
    r14 = t274;

    // 0x141d54b1c: seta r8b
    r8 = t275;

    // 0x141d54b2e: xor rsi, rdi
    rsi = t276;

    // 0x141d54b31: mov r10, rdi
    r10 = v10584;

    // 0x141d54b38: add rsi, rcx
    rsi = t277;

    // 0x141d54b3b: sub rsi, rax
    rsi = t278;

    // 0x141d54b3e: sub rsi, rdx
    rsi = t279;

    // 0x141d54b4b: add rax, rsi
    rax = t280;

    // 0x141d54b62: mov rdi, rdx
    rdi = v11058;

    // 0x141d54b76: mov rcx, r9
    rcx = v11096;

    // 0x141d54b84: mov r15, rsi
    r15 = v11109;

    // 0x141d54b96: add r15, r11
    r15 = v11122;

    // 0x141d54b99: mov r11, r15
    r11 = v11137;

    // 0x141d54b9c: add r15, rcx
    r15 = v11102;

    // 0x141d54b9f: imul rax, r8
    rax = t281;

    // 0x141d54bb1: xor rax, r10
    rax = t282;

    // 0x141d54c00: mov r13, r15
    r13 = v11147;

    // 0x141d54c54: mov r8, qword ptr [rbp - 0x98]
    r8 = v11058;

    // 0x141d54c5b: mov rax, r8
    rax = v11420;

    // 0x141d54c73: mov rax, rbx
    rax = v11199;

    // 0x141d54ce2: mov r15, rcx
    r15 = v11671;

    // 0x141d54cf1: mov rcx, r8
    rcx = v11420;

    // 0x141d54cf7: mov r11, r8
    r11 = v11420;

    // 0x141d54cfa: mov r13, r8
    r13 = v11420;

    // 0x141d54d16: mov r12, r9
    r12 = v11735;

    // 0x141d54d1d: add r12, rax
    r12 = v11720;

    // 0x141d54d27: mov rbx, rsi
    rbx = v11756;

    // 0x141d54d2e: add rbx, r12
    rbx = v11748;

    // 0x141d54d39: add rcx, rcx
    rcx = v11779;

    // 0x141d54d42: add r8, rbx
    r8 = v11794;

    // 0x141d54d45: mov rdi, r8
    rdi = v11796;

    // 0x141d54d48: sub r8, rcx
    r8 = v11796;

    // 0x141d54d78: sub rcx, qword ptr [rbp - 0x18]
    rcx = t283;

    // 0x141d54d7c: lea rdx, [rcx + r15]
    rdx = t284;

    // 0x141d54d80: imul rdx, qword ptr [rbp - 0x20]
    rdx = t285;

    // 0x141d54d8f: mov rax, r13
    rax = v11704;

    // 0x141d54db9: mov rax, r10
    rax = v11823;

    // 0x141d54e07: add rcx, rax
    rcx = t286;

    // 0x141d54e0a: sub rcx, rdx
    rcx = t287;

    // 0x141d54e0d: add rdx, qword ptr [rbp - 0x18]
    rdx = t288;

    // 0x141d54e1b: add rax, rdx
    rax = t289;

    // 0x141d54e1e: imul rcx, qword ptr [rbp - 0x40]
    rcx = t290;

    // 0x141d54e23: add rax, rcx
    rax = t291;

    // 0x141d54e26: mov rcx, qword ptr [rbp - 0x90]
    rcx = v10477;

    // 0x141d54e2d: mov r12, qword ptr [rcx]
    r12 = v10500;

    // 0x141d54e37: mov rdx, qword ptr [rcx + 8]
    rdx = v8792;

    // 0x141d54e42: mov rdx, qword ptr [rcx + 0x50]
    rdx = v8949;

    // 0x141d54e7b: mov r11, qword ptr [rcx + 0x170]
    r11 = v4489;

    // 0x141d54e8d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v11155;

    // 0x141d54e95: mov rdx, qword ptr [rbp - 0x88]
    rdx = v10588;

    // 0x141d54ea9: mov r9, qword ptr [rbp - 0x58]
    r9 = v10647;

    // 0x141d54ec7: mov r8, qword ptr [rbp - 0x50]
    r8 = v10726;

    // 0x141d54ef4: mov rax, r10
    rax = v12356;

    // 0x141d54efa: mov rbx, qword ptr [rbp - 0x20]
    rbx = v10828;

    // 0x141d54efe: imul rax, rbx
    rax = t292;

    // 0x141d54f09: mov rsi, rdx
    rsi = v12242;

    // 0x141d54f1b: mov rdx, rcx
    rdx = v12413;

    // 0x141d54f46: mov rax, r10
    rax = v12356;

    // 0x141d54f4c: imul rax, rbx
    rax = t293;

    // 0x141d54f69: mov rdx, rcx
    rdx = v12545;

    // 0x141d54f9a: mov rax, r10
    rax = v12356;

    // 0x141d54fa0: imul rax, rbx
    rax = t294;

    // 0x141d54fb3: mov rsi, r9
    rsi = v12263;

    // 0x141d54fb8: mov rcx, rsi
    rcx = v12679;

    // 0x141d54fdc: mov r14, rdx
    r14 = v12748;

    // 0x141d54fed: mov rdx, r11
    rdx = v12214;

    // 0x141d54ff0: xor rdx, rax
    rdx = t295;

    // 0x141d54ff3: imul rdx, rax
    rdx = t296;

    // 0x141d54ff7: mov rcx, rdx
    rcx = v12779;

    // 0x141d54ffa: shr rcx, 0x3c
    rcx = t297;

    // 0x141d54ffe: mov rsi, rdx
    rsi = v12779;

    // 0x141d55001: shr rsi, 0x20
    rsi = t298;

    // 0x141d55005: shr rsi, cl
    rsi = t299;

    // 0x141d55008: xor rsi, rdx
    rsi = t300;

    // 0x141d55015: mov r8, r11
    r8 = v12214;

    // 0x141d55018: xor r8, rdi
    r8 = t301;

    // 0x141d5501b: imul r8, rdi
    r8 = t302;

    // 0x141d5501f: mov rcx, r8
    rcx = v12826;

    // 0x141d55022: shr rcx, 0x3c
    rcx = t303;

    // 0x141d55026: mov rdx, r8
    rdx = v12826;

    // 0x141d55029: shr rdx, 0x20
    rdx = t304;

    // 0x141d5502d: shr rdx, cl
    rdx = t305;

    // 0x141d55030: imul rsi, rax
    rsi = t306;

    // 0x141d55034: xor rdx, r8
    rdx = t307;

    // 0x141d55037: imul rdx, rdi
    rdx = t308;

    // 0x141d5503b: xor rsi, rdx
    rsi = t309;

    // 0x141d55048: mov r8, r11
    r8 = v12214;

    // 0x141d5504b: xor r8, rdi
    r8 = t310;

    // 0x141d5504e: imul r8, rdi
    r8 = t311;

    // 0x141d55052: mov rcx, r8
    rcx = v12888;

    // 0x141d55055: shr rcx, 0x3c
    rcx = t312;

    // 0x141d55059: mov r9, r8
    r9 = v12888;

    // 0x141d5505c: shr r9, 0x20
    r9 = t313;

    // 0x141d55060: shr r9, cl
    r9 = t314;

    // 0x141d5506d: add rax, rsi
    rax = t315;

    // 0x141d55070: xor r9, r8
    r9 = t316;

    // 0x141d55073: imul r9, rdi
    r9 = t317;

    // 0x141d55077: xor r9, rdx
    r9 = t318;

    // 0x141d55084: xor rdi, r9
    rdi = t319;

    // 0x141d55091: mov r8, r11
    r8 = v12214;

    // 0x141d55094: xor r8, rsi
    r8 = t320;

    // 0x141d55097: imul r8, rsi
    r8 = t321;

    // 0x141d5509b: mov rcx, r8
    rcx = v12965;

    // 0x141d5509e: shr rcx, 0x3c
    rcx = t322;

    // 0x141d550a2: mov r9, r8
    r9 = v12965;

    // 0x141d550a5: shr r9, 0x20
    r9 = t323;

    // 0x141d550a9: shr r9, cl
    r9 = t324;

    // 0x141d550ac: xor r9, r8
    r9 = t325;

    // 0x141d550af: imul r9, rsi
    r9 = t326;

    // 0x141d550b3: xor r9, rdx
    r9 = t327;

    // 0x141d550c0: xor rcx, r9
    rcx = t328;

    // 0x141d550c6: imul r10, rbx
    r10 = t329;

    // 0x141d550d3: or rcx, rdi
    rcx = t330;

    // 0x141d550d6: sete sil
    rsi = t331;

    // 0x141d550e4: xor r11, rdi
    r11 = t332;

    // 0x141d550e7: imul r11, rdi
    r11 = t333;

    // 0x141d550eb: mov rcx, r11
    rcx = v13069;

    // 0x141d550ee: shr rcx, 0x3c
    rcx = t334;

    // 0x141d550f2: mov r9, r11
    r9 = v13069;

    // 0x141d550f5: shr r9, 0x20
    r9 = t335;

    // 0x141d550f9: shr r9, cl
    r9 = t336;

    // 0x141d550fc: xor r9, r11
    r9 = t337;

    // 0x141d550ff: imul r9, rdi
    r9 = t338;

    // 0x141d55103: xor r9, rdx
    r9 = t339;

    // 0x141d55116: sete r14b
    r14 = t340;

    // 0x141d5511a: and r14d, esi
    r14 = t341;

    // 0x141d55127: mov rdi, r13
    rdi = v12173;

    // 0x141d5512a: xor rdi, rdx
    rdi = v13143;

    // 0x141d55131: mov rcx, rdi
    rcx = v13154;

    // 0x141d55138: mov rsi, rdi
    rsi = v13154;

    // 0x141d55142: imul r14, rax
    r14 = t342;

    // 0x141d55157: mov rdi, r13
    rdi = v12173;

    // 0x141d5515a: xor rdi, rdx
    rdi = v13198;

    // 0x141d55161: mov rcx, rdi
    rcx = v13209;

    // 0x141d55168: mov rax, rdi
    rax = v13209;

    // 0x141d55193: mov r9, r13
    r9 = v12173;

    // 0x141d55196: xor r9, rdi
    r9 = v13265;

    // 0x141d5519d: mov rcx, r9
    rcx = v13276;

    // 0x141d551a4: mov rsi, r9
    rsi = v13276;

    // 0x141d551c2: mov r9, r13
    r9 = v12173;

    // 0x141d551cc: xor r9, rdi
    r9 = v13323;

    // 0x141d551d3: mov rcx, r9
    rcx = v13345;

    // 0x141d551da: mov r10, r9
    r10 = v13345;

    // 0x141d5520b: mov rsi, rbx
    rsi = v12368;

    // 0x141d5520e: mov r8, qword ptr [rbp - 0x80]
    r8 = v10584;

    // 0x141d55212: and bl, r8b
    rbx = t343;

    // 0x141d5521f: sub r9, r14
    r9 = t344;

    // 0x141d55222: add r9, 0x3bbb4
    r9 = t345;

    // 0x141d55229: movzx edi, bl
    rdi = t346;

    // 0x141d55230: imul r9, rdi
    r9 = t347;

    // 0x141d55245: mov rbx, rcx
    rbx = v13487;

    // 0x141d55259: xor r13, rdx
    r13 = v13507;

    // 0x141d55260: mov rcx, r13
    rcx = v13516;

    // 0x141d55267: mov rdi, r13
    rdi = v13516;

    // 0x141d5527f: lea rax, [r14 + r12]
    rax = t348;

    // 0x141d55287: add r14, r9
    r14 = t349;

    // 0x141d5528a: mov rax, rdi
    rax = v13556;

    // 0x141d5528d: sub rax, r14
    rax = t350;

    // 0x141d5529a: add r15, rax
    r15 = t351;

    // 0x141d552a7: mov r10, qword ptr [rbp - 0x38]
    r10 = v12216;

    // 0x141d552ab: mov rsi, r10
    rsi = v13617;

    // 0x141d552ae: xor rsi, rdx
    rsi = v13615;

    // 0x141d552b5: mov rcx, rsi
    rcx = v13628;

    // 0x141d552bc: mov rax, rsi
    rax = v13628;

    // 0x141d552d0: mov r9, r10
    r9 = v13617;

    // 0x141d552d3: mov r11, r10
    r11 = v13617;

    // 0x141d552d6: xor r9, rdi
    r9 = v13657;

    // 0x141d552dd: mov rcx, r9
    rcx = v13670;

    // 0x141d552e4: mov r10, r9
    r10 = v13670;

    // 0x141d552eb: shr r10, cl
    r10 = v13685;

    // 0x141d5530c: mov r10, rcx
    r10 = v13730;

    // 0x141d55320: mov rsi, r11
    rsi = v13661;

    // 0x141d55323: xor rsi, rdx
    rsi = v13750;

    // 0x141d5532a: mov rcx, rsi
    rcx = v13761;

    // 0x141d55331: mov rdi, rsi
    rdi = v13761;

    // 0x141d55361: mov ecx, r8d
    rcx = t352;

    // 0x141d55364: mov rsi, qword ptr [rbp - 0x30]
    rsi = v10923;

    // 0x141d55368: and cl, sil
    rcx = t353;

    // 0x141d5536b: add r14, r15
    r14 = v13587;

    // 0x141d55378: sub r15, r14
    r15 = t354;

    // 0x141d5537b: movzx ecx, cl
    rcx = t355;

    // 0x141d55385: imul r15, rcx
    r15 = t356;

    // 0x141d55389: mov rcx, r10
    rcx = v13737;

    // 0x141d5539f: mov rdi, r11
    rdi = v13661;

    // 0x141d553a2: xor rdi, rsi
    rdi = v13910;

    // 0x141d553a9: mov rcx, rdi
    rcx = v13921;

    // 0x141d553b0: mov r10, rdi
    r10 = v13921;

    // 0x141d553e9: mov rdi, r11
    rdi = v13661;

    // 0x141d553ec: xor rdi, rsi
    rdi = v13997;

    // 0x141d553f3: mov rcx, rdi
    rcx = v14008;

    // 0x141d553fa: mov r10, rdi
    r10 = v14008;

    // 0x141d55414: sub r10, r14
    r10 = t357;

    // 0x141d55417: sub r10, r15
    r10 = t358;

    // 0x141d55424: add r11, r10
    r11 = t359;

    // 0x141d55431: mov r12, qword ptr [rbp - 0x10]
    r12 = v12160;

    // 0x141d55435: mov r10, r12
    r10 = v14092;

    // 0x141d55438: xor r10, rax
    r10 = t360;

    // 0x141d5543b: imul r10, rax
    r10 = t361;

    // 0x141d5543f: mov rcx, r10
    rcx = v14103;

    // 0x141d55442: shr rcx, 0x3c
    rcx = t362;

    // 0x141d55446: mov rdx, r10
    rdx = v14103;

    // 0x141d55449: shr rdx, 0x20
    rdx = t363;

    // 0x141d5544d: shr rdx, cl
    rdx = t364;

    // 0x141d55454: lea rcx, [r15 + r11]
    rcx = v13888;

    // 0x141d5545f: add rcx, r14
    rcx = t365;

    // 0x141d5546c: sub r9, rcx
    r9 = t366;

    // 0x141d5546f: xor rdx, r10
    rdx = t367;

    // 0x141d55472: imul rdx, rax
    rdx = t368;

    // 0x141d55480: mov r10, r12
    r10 = v14092;

    // 0x141d55483: xor r10, rax
    r10 = t369;

    // 0x141d55486: imul r10, rax
    r10 = t370;

    // 0x141d5548a: mov rcx, r10
    rcx = v14189;

    // 0x141d5548d: shr rcx, 0x3c
    rcx = t371;

    // 0x141d55491: mov rbx, r10
    rbx = v14189;

    // 0x141d55494: shr rbx, 0x20
    rbx = t372;

    // 0x141d55498: shr rbx, cl
    rbx = t373;

    // 0x141d5549b: xor rbx, r10
    rbx = t374;

    // 0x141d5549e: imul rbx, rax
    rbx = t375;

    // 0x141d554a2: xor rbx, rdx
    rbx = t376;

    // 0x141d554af: xor rsi, rbx
    rsi = t377;

    // 0x141d554bc: mov rax, r12
    rax = v14092;

    // 0x141d554bf: xor rax, rbx
    rax = t378;

    // 0x141d554c2: imul rax, rbx
    rax = t379;

    // 0x141d554c6: mov rcx, rax
    rcx = v14256;

    // 0x141d554c9: shr rcx, 0x3c
    rcx = t380;

    // 0x141d554cd: mov r10, rax
    r10 = v14256;

    // 0x141d554d0: shr r10, 0x20
    r10 = t381;

    // 0x141d554d4: shr r10, cl
    r10 = t382;

    // 0x141d554d7: xor r10, rax
    r10 = t383;

    // 0x141d554da: imul r10, rbx
    r10 = t384;

    // 0x141d554de: xor r10, rdx
    r10 = t385;

    // 0x141d554eb: mov rax, r12
    rax = v14092;

    // 0x141d554ee: xor rax, rdi
    rax = t386;

    // 0x141d554f1: imul rax, rdi
    rax = t387;

    // 0x141d554f5: mov rcx, rax
    rcx = v14314;

    // 0x141d554f8: shr rcx, 0x3c
    rcx = t388;

    // 0x141d554fc: mov rbx, rax
    rbx = v14314;

    // 0x141d554ff: shr rbx, 0x20
    rbx = t389;

    // 0x141d55503: shr rbx, cl
    rbx = t390;

    // 0x141d55510: xor rcx, r10
    rcx = t391;

    // 0x141d55513: or rcx, rsi
    rcx = t392;

    // 0x141d55516: xor rbx, rax
    rbx = t393;

    // 0x141d55519: imul rbx, rdi
    rbx = t394;

    // 0x141d5551d: xor rbx, rdx
    rbx = t395;

    // 0x141d5552a: xor rax, rbx
    rax = t396;

    // 0x141d5552d: mov rdi, r8
    rdi = v13419;

    // 0x141d55530: mov ebx, edi
    rbx = t397;

    // 0x141d55532: xor bl, 1
    rbx = t398;

    // 0x141d55535: mov r8, qword ptr [rbp - 0x40]
    r8 = v10989;

    // 0x141d55539: mov esi, r8d
    rsi = t399;

    // 0x141d5553c: and sil, dil
    rsi = t400;

    // 0x141d5553f: movzx esi, sil
    rsi = t401;

    // 0x141d55547: imul r9, rsi
    r9 = t402;

    // 0x141d5554e: or rax, rcx
    rax = t403;

    // 0x141d55551: sete r10b
    r10 = t404;

    // 0x141d5555f: mov rdi, r12
    rdi = v14092;

    // 0x141d55562: xor rdi, rsi
    rdi = t405;

    // 0x141d55565: imul rdi, rsi
    rdi = t406;

    // 0x141d55569: mov rcx, rdi
    rcx = v14456;

    // 0x141d5556c: shr rcx, 0x3c
    rcx = t407;

    // 0x141d55570: mov rax, rdi
    rax = v14456;

    // 0x141d55573: shr rax, 0x20
    rax = t408;

    // 0x141d55577: shr rax, cl
    rax = t409;

    // 0x141d5557a: and r10d, r8d
    r10 = t410;

    // 0x141d5557d: xor rax, rdi
    rax = t411;

    // 0x141d55580: imul rax, rsi
    rax = t412;

    // 0x141d55584: xor rax, rdx
    rax = t413;

    // 0x141d5558b: mov rcx, rax
    rcx = v14504;

    // 0x141d5558e: sub rcx, r14
    rcx = t414;

    // 0x141d55591: sub rcx, r15
    rcx = t415;

    // 0x141d55594: sub rcx, r11
    rcx = v14532;

    // 0x141d55597: sub rcx, r9
    rcx = t416;

    // 0x141d555a4: add rdx, rcx
    rdx = t417;

    // 0x141d555a7: mov r12, qword ptr [rbp - 0x28]
    r12 = v13461;

    // 0x141d555ab: add r12, qword ptr [rbp - 0x20]
    r12 = t418;

    // 0x141d555af: add r12, qword ptr [rbp - 0x48]
    r12 = v14568;

    // 0x141d555b3: add r12, qword ptr [rbp - 0xa0]
    r12 = t419;

    // 0x141d555ba: add r12, r9
    r12 = t420;

    // 0x141d555bd: imul rdx, r10
    rdx = t421;

    // 0x141d555cb: add r12, rax
    r12 = t422;

    // 0x141d555ce: add r12, rdx
    r12 = t423;

    // 0x141d555d5: or r13, qword ptr [rbp - 0xa8]
    r13 = v13875;

    // 0x141d555e0: mov sil, byte ptr [rbp - 0x70]
    rsi = t424;

    // 0x141d555e4: or sil, bl
    rsi = t425;

    // 0x141d555e7: movzx ebx, bl
    rbx = t426;

    // 0x141d555ea: mov edx, dword ptr [rbp - 0x78]
    rdx = t427;

    // 0x141d555ed: or edx, ebx
    rdx = t428;

    // 0x141d555ef: mov r15, qword ptr [rbp - 0xb8]
    r15 = v13487;

    // 0x141d555f6: or edx, r15d
    rdx = t428;

    // 0x141d555f9: or edx, r13d
    rdx = t429;

    // 0x141d555fc: movzx r8d, sil
    r8 = t430;

    // 0x141d55600: and r8d, edx
    r8 = t431;

    // 0x141d55603: mov rdx, qword ptr [rbp - 0x108]
    rdx = v12147;

    // 0x141d5560a: mov r13, qword ptr [rbp - 0xd0]
    r13 = v12173;

    // 0x141d55611: sub rdx, r13
    rdx = v14704;

    // 0x141d55614: and r8d, 1
    r8 = t432;

    // 0x141d55618: or r8d, r10d
    r8 = t433;

    // 0x141d5561b: imul r8, rdx
    r8 = t434;

    // 0x141d5561f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v13977;

    // 0x141d5562d: add r8, r13
    r8 = v14732;

    // 0x141d55630: mov r9, qword ptr [rbp - 0x38]
    r9 = v12216;

    // 0x141d55634: mov rax, qword ptr [rbp - 0x10]
    rax = v12160;

    // 0x141d55638: sub rax, r9
    rax = v14755;

    // 0x141d5563b: mov r11, r10
    r11 = v14486;

    // 0x141d5563e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v14412;

    // 0x141d55642: or r11, rcx
    r11 = t435;

    // 0x141d55645: mov r14b, byte ptr [rbp - 1]
    r14 = t436;

    // 0x141d55649: or bl, r14b
    rbx = t437;

    // 0x141d55653: mov rdx, qword ptr [rbp - 0x68]
    rdx = v12338;

    // 0x141d55657: mov rsi, qword ptr [rbp - 0x60]
    rsi = v12370;

    // 0x141d5565b: mov rdx, qword ptr [rsi + rdx]
    rdx = v12124;

    // 0x141d55663: mov rdx, qword ptr [rbp - 0x100]
    rdx = v12476;

    // 0x141d5566a: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v12504;

    // 0x141d55671: mov rdx, qword ptr [rdi + rdx]
    rdx = v12124;

    // 0x141d55679: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v12608;

    // 0x141d55680: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v12645;

    // 0x141d55687: mov rsi, qword ptr [rdi + rdx]
    rsi = v12124;

    // 0x141d5568b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v12748;

    // 0x141d5568f: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v13029;

    // 0x141d55696: mov rdx, qword ptr [rdi + rdx]
    rdx = v12124;

    // 0x141d5569e: mov rdx, qword ptr [rbp - 0x90]
    rdx = v10477;

    // 0x141d556ac: setne r8b
    r8 = t438;

    // 0x141d556b0: or r8b, r14b
    r8 = t439;

    // 0x141d556b3: and r8b, bl
    r8 = t440;

    // 0x141d556b6: movzx r8d, r8b
    r8 = t441;

    // 0x141d556ba: or r8, r11
    r8 = t442;

    // 0x141d556bd: imul r8, rax
    r8 = t443;

    // 0x141d556c1: add r8, r9
    r8 = v14900;

    // 0x141d556c8: mov r8, r13
    r8 = v14706;

    // 0x141d556cb: sub r8, rsi
    r8 = t444;

    // 0x141d556ce: mov r14, qword ptr [rbp - 0x18]
    r14 = v13448;

    // 0x141d556d2: mov r13, r14
    r13 = v14933;

    // 0x141d556d5: or r13, rcx
    r13 = t445;

    // 0x141d556d8: or r13, r10
    r13 = t446;

    // 0x141d556db: mov r11, qword ptr [rbp - 0x48]
    r11 = v14633;

    // 0x141d556df: or r13, r11
    r13 = t447;

    // 0x141d556e2: or r13, r15
    r13 = v14953;

    // 0x141d556e5: mov rbx, r15
    rbx = v14675;

    // 0x141d556e8: imul r8, r13
    r8 = t448;

    // 0x141d556ec: add r8, rsi
    r8 = t449;

    // 0x141d55708: imul r8, r13
    r8 = t450;

    // 0x141d5570c: add r8, qword ptr [rbp - 0x88]
    r8 = t451;

    // 0x141d55724: mov r8, qword ptr [rbp - 0x98]
    r8 = v11058;

    // 0x141d55739: mov r12, r8
    r12 = v15023;

    // 0x141d55747: mov r8, qword ptr [rbp - 0x118]
    r8 = v11671;

    // 0x141d5574e: add r8, r12
    r8 = v15048;

    // 0x141d55751: add r12, qword ptr [rbp - 0x110]
    r12 = v12068;

    // 0x141d55758: imul r8, r14
    r8 = t452;

    // 0x141d5575c: add r9, r8
    r9 = v15066;

    // 0x141d5575f: sub r15, r8
    r15 = t453;

    // 0x141d55762: sub r12, r8
    r12 = t454;

    // 0x141d5576f: mov rsi, r14
    rsi = v14933;

    // 0x141d55772: imul r8, r14
    r8 = t455;

    // 0x141d55780: imul rsi, rdi
    rsi = t456;

    // 0x141d5578e: lea rcx, [rsi + rax]
    rcx = t457;

    // 0x141d55792: add rcx, 0xb14a9
    rcx = t458;

    // 0x141d55799: mov rdi, rbx
    rdi = v14967;

    // 0x141d557a0: sub rsi, rcx
    rsi = v15104;

    // 0x141d557b1: add rbx, rsi
    rbx = t459;

    // 0x141d557b4: imul rbx, r11
    rbx = t460;

    // 0x141d557b8: or r11, rdi
    r11 = v14951;

    // 0x141d557bb: imul r11, r15
    r11 = t461;

    // 0x141d557bf: add r9, r11
    r9 = t462;

    // 0x141d557c2: sub r12, r11
    r12 = t463;

    // 0x141d557c5: sub r15, r11
    r15 = t464;

    // 0x141d557c8: mov r14, qword ptr [rbp - 0x30]
    r14 = v14412;

    // 0x141d557cc: imul r12, r14
    r12 = t465;

    // 0x141d557d0: add r9, r12
    r9 = t466;

    // 0x141d557d3: sub r15, r12
    r15 = t467;

    // 0x141d557d6: imul r15, r10
    r15 = t468;

    // 0x141d557da: add r15, r9
    r15 = t469;

    // 0x141d557e4: mov r9, qword ptr [rbp - 0x120]
    r9 = v12188;

    // 0x141d557eb: mov rax, qword ptr [rbp - 0x70]
    rax = v14796;

    // 0x141d557ef: sub r9, rax
    r9 = t470;

    // 0x141d557f2: imul r9, r13
    r9 = t471;

    // 0x141d557f6: add r9, rax
    r9 = t472;

    // 0x141d55800: mov rsi, qword ptr [rbp - 0x128]
    rsi = v12201;

    // 0x141d55807: mov rax, qword ptr [rbp - 0x10]
    rax = v14813;

    // 0x141d5580b: sub rsi, rax
    rsi = t473;

    // 0x141d5580e: imul rsi, r13
    rsi = t474;

    // 0x141d55812: add rsi, rax
    rsi = t475;

    // 0x141d5581c: mov r12, rdx
    r12 = v14849;

    // 0x141d55829: mov rdx, qword ptr [rbp - 0x78]
    rdx = v14836;

    // 0x141d5582d: sub rsi, rdx
    rsi = t476;

    // 0x141d55834: mov r9, qword ptr [rbp - 0xe0]
    r9 = v12134;

    // 0x141d5583b: mov rax, qword ptr [rbp - 0x40]
    rax = v14504;

    // 0x141d5583f: add rax, r9
    rax = t477;

    // 0x141d55842: sub rax, rdx
    rax = t478;

    // 0x141d55845: add rdx, rsi
    rdx = v15313;

    // 0x141d55848: sub rax, rsi
    rax = v15339;

    // 0x141d55855: add rsi, rax
    rsi = t479;

    // 0x141d55858: imul rsi, r10
    rsi = t480;

    // 0x141d5585c: add rsi, rdx
    rsi = t481;

    // 0x141d55871: xor rax, qword ptr [rbp - 0x80]
    rax = t482;

    // 0x141d55875: mov rdx, qword ptr [rbp - 0x58]
    rdx = v13556;

    // 0x141d55879: add rdx, r9
    rdx = t483;

    // 0x141d5587c: sub rdx, rax
    rdx = t484;

    // 0x141d5587f: mov rsi, rdx
    rsi = v15415;

    // 0x141d5588c: add rdx, rsi
    rdx = t485;

    // 0x141d5589d: add rsi, rax
    rsi = t486;

    // 0x141d558a0: add rsi, rdx
    rsi = v15441;

    // 0x141d558b5: mov rsi, qword ptr [rbp - 0x130]
    rsi = v12175;

    // 0x141d558bf: add rax, qword ptr [rbp - 0x20]
    rax = t487;

    // 0x141d558cb: mov rdx, qword ptr [rbp - 0x18]
    rdx = v15126;

    // 0x141d558cf: sub rdx, rbx
    rdx = t488;

    // 0x141d558dc: add rax, rdx
    rax = t489;

    // 0x141d558df: imul rax, r14
    rax = t490;

    // 0x141d558e3: sub rdx, rax
    rdx = t491;

    // 0x141d558e6: mov r9, rdx
    r9 = v15523;

    // 0x141d558f3: add rdx, r9
    rdx = t492;

    // 0x141d558f6: imul rdx, r10
    rdx = t493;

    // 0x141d558fa: add r8, rsi
    r8 = t494;

    // 0x141d558fd: add r8, rcx
    r8 = v15547;

    // 0x141d55900: add r8, rbx
    r8 = t495;

    // 0x141d55903: add r8, rax
    r8 = t496;

    // 0x141d55906: add r8, rdx
    r8 = t497;

    // 0x141d55913: add rax, r8
    rax = t498;

    // 0x141d55916: add rax, qword ptr [rbp - 0x28]
    rax = t499;

    // 0x141d55921: pop rbp
    rbp = v9658;

    // 0x140407c7f: mov rsp, r12
    rsp = v15309;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14745;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v3916;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v14904;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v14973;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v4425;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15220;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v15255;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v15290;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v4489;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140407c8f: ret
    rsp = 0x7fff001ff070;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t500;
    *(uint8_t*)0x7fff001fee4e = t501;
    *(uint8_t*)0x7fff001fee4d = t502;
    *(uint8_t*)0x7fff001fee4c = t503;
    *(uint8_t*)0x7fff001fee4b = t504;
    *(uint8_t*)0x7fff001fee4a = t505;
    *(uint8_t*)0x7fff001fee49 = t506;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t507;
    *(uint8_t*)0x7fff001fee76 = t508;
    *(uint8_t*)0x7fff001fee75 = t509;
    *(uint8_t*)0x7fff001fee74 = t510;
    *(uint8_t*)0x7fff001fee73 = t511;
    *(uint8_t*)0x7fff001fee72 = t512;
    *(uint8_t*)0x7fff001fee71 = t513;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t514;
    *(uint8_t*)0x7fff001fee96 = t515;
    *(uint8_t*)0x7fff001fee95 = t516;
    *(uint8_t*)0x7fff001fee94 = t517;
    *(uint8_t*)0x7fff001fee93 = t518;
    *(uint8_t*)0x7fff001fee92 = t519;
    *(uint8_t*)0x7fff001fee91 = t520;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t521;
    *(uint8_t*)0x7fff001feece = t522;
    *(uint8_t*)0x7fff001feecd = t523;
    *(uint8_t*)0x7fff001feecc = t524;
    *(uint8_t*)0x7fff001feecb = t525;
    *(uint8_t*)0x7fff001feeca = t526;
    *(uint8_t*)0x7fff001feec9 = t527;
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
    *(uint8_t*)0x7fff001fee27 = t528;
    *(uint8_t*)0x7fff001fee26 = t529;
    *(uint8_t*)0x7fff001fee25 = t530;
    *(uint8_t*)0x7fff001fee24 = t531;
    *(uint8_t*)0x7fff001fee23 = t532;
    *(uint8_t*)0x7fff001fee22 = t533;
    *(uint8_t*)0x7fff001fee21 = t534;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t535;
    *(uint8_t*)0x7fff001fef2e = t536;
    *(uint8_t*)0x7fff001fef2d = t537;
    *(uint8_t*)0x7fff001fef2c = t538;
    *(uint8_t*)0x7fff001fef2b = t539;
    *(uint8_t*)0x7fff001fef2a = t540;
    *(uint8_t*)0x7fff001fef29 = t541;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t542;
    *(uint8_t*)0x7fff001fef3e = t543;
    *(uint8_t*)0x7fff001fef3d = t544;
    *(uint8_t*)0x7fff001fef3c = t545;
    *(uint8_t*)0x7fff001fef3b = t546;
    *(uint8_t*)0x7fff001fef3a = t547;
    *(uint8_t*)0x7fff001fef39 = t548;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t549;
    *(uint8_t*)0x7fff001fef46 = t550;
    *(uint8_t*)0x7fff001fef45 = t551;
    *(uint8_t*)0x7fff001fef44 = t552;
    *(uint8_t*)0x7fff001fef43 = t553;
    *(uint8_t*)0x7fff001fef42 = t554;
    *(uint8_t*)0x7fff001fef41 = t555;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t556;
    *(uint8_t*)0x7fff001fef66 = t557;
    *(uint8_t*)0x7fff001fef65 = t558;
    *(uint8_t*)0x7fff001fef64 = t559;
    *(uint8_t*)0x7fff001fef63 = t560;
    *(uint8_t*)0x7fff001fef62 = t561;
    *(uint8_t*)0x7fff001fef61 = t562;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t563;
    *(uint8_t*)0x7fff001fef96 = t564;
    *(uint8_t*)0x7fff001fef95 = t565;
    *(uint8_t*)0x7fff001fef94 = t566;
    *(uint8_t*)0x7fff001fef93 = t567;
    *(uint8_t*)0x7fff001fef92 = t568;
    *(uint8_t*)0x7fff001fef91 = t569;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t570;
    *(uint8_t*)0x7fff001fef9e = t571;
    *(uint8_t*)0x7fff001fef9d = t572;
    *(uint8_t*)0x7fff001fef9c = t573;
    *(uint8_t*)0x7fff001fef9b = t574;
    *(uint8_t*)0x7fff001fef9a = t575;
    *(uint8_t*)0x7fff001fef99 = t576;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t577;
    *(uint8_t*)0x7fff001fefb6 = t578;
    *(uint8_t*)0x7fff001fefb5 = t579;
    *(uint8_t*)0x7fff001fefb4 = t580;
    *(uint8_t*)0x7fff001fefb3 = t581;
    *(uint8_t*)0x7fff001fefb2 = t582;
    *(uint8_t*)0x7fff001fefb1 = t583;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140465171: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f7f58d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f7f59e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1426662d4: push rbp
    *(uint8_t*)0x7fff001fee37 = t556;
    *(uint8_t*)0x7fff001fee36 = t557;
    *(uint8_t*)0x7fff001fee35 = t558;
    *(uint8_t*)0x7fff001fee34 = t559;
    *(uint8_t*)0x7fff001fee33 = t560;
    *(uint8_t*)0x7fff001fee32 = t561;
    *(uint8_t*)0x7fff001fee31 = t562;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1426662e4: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2792;

    // 0x14266630c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xbb8083d5d29df350;

    // 0x142666353: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x14266635a: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2899;

    // 0x142666412: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v3031;

    // 0x142666449: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3184;

    // 0x142666491: cmp r10, rax
    *(bytes<0>*)<sym> = 0xdcf288009c5afe21;

    // 0x142666550: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3492;

    // 0x14266655a: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3515;

    // 0x1426665b4: cmp r11, rcx
    *(bytes<0>*)<sym> = t584;

    // 0x142666616: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3684;

    // 0x142666621: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3768;

    // 0x14266667f: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3848;

    // 0x1426666aa: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3940;

    // 0x1426666b4: mov ecx, esi
    *(bytes<0>*)<sym> = t585;

    // 0x1426666b6: and ecx, r11d
    *(bytes<0>*)<sym> = t586;

    // 0x1426666be: mov edx, esi
    *(bytes<0>*)<sym> = t585;

    // 0x1426666c0: and edx, eax
    *(bytes<0>*)<sym> = t587;

    // 0x1426666c2: add edx, edx
    *(bytes<0>*)<sym> = t588;

    // 0x1426666c4: add eax, esi
    *(bytes<0>*)<sym> = t589;

    // 0x1426666c6: and eax, r11d
    *(bytes<0>*)<sym> = t590;

    // 0x1426666c9: neg edx
    *(bytes<0>*)<sym> = t591;

    // 0x1426666cb: add edx, esi
    *(bytes<0>*)<sym> = t592;

    // 0x1426666cd: add edx, 0x10bfbf
    *(bytes<0>*)<sym> = t593;

    // 0x1426666d3: and edx, r11d
    *(bytes<0>*)<sym> = t594;

    // 0x1426666dd: mov edi, r14d
    *(bytes<0>*)<sym> = t595;

    // 0x1426666e0: and edi, r11d
    *(bytes<0>*)<sym> = t596;

    // 0x1426666e3: mov dword ptr [rbp - 0xc], edi
    *(uint8_t*)0x7fff001fee27 = t597;
    *(uint8_t*)0x7fff001fee26 = t598;
    *(uint8_t*)0x7fff001fee25 = t599;
    *(uint8_t*)0x7fff001fee24 = t600;
    *(uint32_t*)0x7fff001fee24 = v4054;

    // 0x1426666ed: and r9d, 0x27a19c
    *(bytes<0>*)<sym> = t601;

    // 0x1426666f6: cmp edx, eax
    *(bytes<0>*)<sym> = t602;

    // 0x1426666fc: cmp eax, ecx
    *(bytes<0>*)<sym> = t603;

    // 0x1426666fe: adc r14d, 0x13d0ce
    *(bytes<0>*)<sym> = t604;

    // 0x142666708: sub eax, r9d
    *(bytes<0>*)<sym> = t605;

    // 0x14266670b: sub eax, edi
    *(bytes<0>*)<sym> = t606;

    // 0x142666717: and r8d, r11d
    *(bytes<0>*)<sym> = t607;

    // 0x14266671a: and r14d, r11d
    *(bytes<0>*)<sym> = t608;

    // 0x142666728: and esi, 0x71fe
    *(bytes<0>*)<sym> = t609;

    // 0x14266672e: or r9d, edi
    *(bytes<0>*)<sym> = t610;

    // 0x142666731: neg r9d
    *(bytes<0>*)<sym> = t611;

    // 0x142666736: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t612;

    // 0x142666740: and ecx, edi
    *(bytes<0>*)<sym> = t613;

    // 0x142666744: cmp r8d, r14d
    *(bytes<0>*)<sym> = t614;

    // 0x142666762: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t615;
    *(uint8_t*)0x7fff001fee16 = t616;
    *(uint8_t*)0x7fff001fee15 = t617;
    *(uint8_t*)0x7fff001fee14 = t618;
    *(uint8_t*)0x7fff001fee13 = t619;
    *(uint8_t*)0x7fff001fee12 = t620;
    *(uint8_t*)0x7fff001fee11 = t621;
    *(uint64_t*)0x7fff001fee10 = v4258;

    // 0x142666772: mov qword ptr [r13 + r9], r10
    *(uint64_t*)0x7fff001fedc8 = v4273;

    // 0x142666777: or eax, ecx
    *(bytes<0>*)<sym> = t622;

    // 0x142666779: or eax, esi
    *(bytes<0>*)<sym> = t623;

    // 0x14266677b: cmp r14d, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t624;

    // 0x142666783: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fee40 = v4312;

    // 0x142666787: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t625;
    *(uint8_t*)0x7fff001fee4e = t626;
    *(uint8_t*)0x7fff001fee4d = t627;
    *(uint8_t*)0x7fff001fee4c = t628;
    *(uint8_t*)0x7fff001fee4b = t629;
    *(uint8_t*)0x7fff001fee4a = t630;
    *(uint8_t*)0x7fff001fee49 = t631;
    *(uint64_t*)0x7fff001fee48 = v3859;

    // 0x14266678c: mov qword ptr [r12 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t632;
    *(uint8_t*)0x7fff001fee76 = t633;
    *(uint8_t*)0x7fff001fee75 = t634;
    *(uint8_t*)0x7fff001fee74 = t635;
    *(uint8_t*)0x7fff001fee73 = t636;
    *(uint8_t*)0x7fff001fee72 = t637;
    *(uint8_t*)0x7fff001fee71 = t638;
    *(uint64_t*)0x7fff001fee70 = v3916;

    // 0x142666795: mov qword ptr [r12 + 0xa8], rcx
    *(uint64_t*)0x7fff001feee8 = v4347;

    // 0x14266679d: adc r11d, 0
    *(bytes<0>*)<sym> = t639;

    // 0x1426667a1: sub r11d, eax
    *(bytes<0>*)<sym> = t640;

    // 0x1426667b1: add r11d, 0x38ff
    *(bytes<0>*)<sym> = t641;

    // 0x1426667cd: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t642;
    *(uint8_t*)0x7fff001fef2e = t643;
    *(uint8_t*)0x7fff001fef2d = t644;
    *(uint8_t*)0x7fff001fef2c = t645;
    *(uint8_t*)0x7fff001fef2b = t646;
    *(uint8_t*)0x7fff001fef2a = t647;
    *(uint8_t*)0x7fff001fef29 = t648;
    *(uint64_t*)0x7fff001fef28 = v4425;

    // 0x1426667f5: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v4460;

    // 0x14266680b: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t649;
    *(uint8_t*)0x7fff001fefb6 = t650;
    *(uint8_t*)0x7fff001fefb5 = t651;
    *(uint8_t*)0x7fff001fefb4 = t652;
    *(uint8_t*)0x7fff001fefb3 = t653;
    *(uint8_t*)0x7fff001fefb2 = t654;
    *(uint8_t*)0x7fff001fefb1 = t655;
    *(uint64_t*)0x7fff001fefb0 = v4489;

    // 0x14266681d: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v4508;

    // 0x142666833: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v4523;

    // 0x141d549c7: push rbp
    *(uint8_t*)0x7fff001fee37 = t656;
    *(uint8_t*)0x7fff001fee36 = t657;
    *(uint8_t*)0x7fff001fee35 = t658;
    *(uint8_t*)0x7fff001fee34 = t659;
    *(uint8_t*)0x7fff001fee33 = t660;
    *(uint8_t*)0x7fff001fee32 = t661;
    *(uint8_t*)0x7fff001fee31 = t662;
    *(uint64_t*)0x7fff001fee30 = v4622;

    // 0x141d549f0: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x90;
    *(uint8_t*)0x7fff001fecfe = 0xf7;
    *(uint8_t*)0x7fff001fecfd = 0xed;
    *(uint8_t*)0x7fff001fecfc = 0x57;
    *(uint8_t*)0x7fff001fecfb = 0xf2;
    *(uint8_t*)0x7fff001fecfa = 0x45;
    *(uint8_t*)0x7fff001fecf9 = 0x90;
    *(uint64_t*)0x7fff001fecf8 = v4649;

    // 0x141d54a03: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x1ff000;

    // 0x141d54a13: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4655;

    // 0x141d54a1e: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v4714;

    // 0x141d54a2a: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x1fffc0;

    // 0x141d54a2d: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x40;

    // 0x141d54a48: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4793;

    // 0x141d54a4c: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d54a76: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf8844f1c39b24035;

    // 0x141d54a7c: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x141d54a8b: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf8844f1c39b24036;

    // 0x141d54a94: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4895;

    // 0x141d54acc: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xc432d78366a867c7;

    // 0x141d54adf: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xc432d78366a867c8;

    // 0x141d54ae6: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4990;

    // 0x141d54b05: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x9cc052495e729f47;

    // 0x141d54b19: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x9cc052495e729f48;

    // 0x141d54b20: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v5056;

    // 0x141d54b34: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v4651;

    // 0x141d54b56: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v5125;

    // 0x141d54b92: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v5189;

    // 0x141d54ba3: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v5222;

    // 0x141d54bb4: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5239;

    // 0x141d54beb: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x141d54c0d: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x141d54c1d: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d54c23: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x3340ae;

    // 0x141d54c7c: cmp qword ptr [rbp - 0x38], r11
    *(bytes<0>*)<sym> = v5189;

    // 0x141d54c84: cmp rbx, r11
    *(bytes<0>*)<sym> = v5266;

    // 0x141d54ca5: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d54cb4: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d54cc0: cmp r13d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x303e55;

    // 0x141d54ce5: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xe5;
    *(uint8_t*)0x7fff001fed1e = 0xed;
    *(uint8_t*)0x7fff001fed1d = 0x4c;
    *(uint8_t*)0x7fff001fed1c = 0xf;
    *(uint8_t*)0x7fff001fed1b = 0x95;
    *(uint8_t*)0x7fff001fed1a = 0x73;
    *(uint8_t*)0x7fff001fed19 = 0x40;
    *(uint64_t*)0x7fff001fed18 = v5738;

    // 0x141d54d0b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5787;

    // 0x141d54d88: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d54dc3: cmp qword ptr [rbp - 0x10], r12
    *(bytes<0>*)<sym> = v5787;

    // 0x141d54dcb: cmp r10, r12
    *(bytes<0>*)<sym> = v5890;

    // 0x141d54dec: cmp rdi, rbx
    *(bytes<0>*)<sym> = v5906;

    // 0x141d54e00: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xb4;
    *(uint8_t*)0x7fff001fed26 = 0x73;
    *(uint8_t*)0x7fff001fed25 = 0xee;
    *(uint8_t*)0x7fff001fed24 = 0x7a;
    *(uint8_t*)0x7fff001fed23 = 0xc7;
    *(uint8_t*)0x7fff001fed22 = 0xc8;
    *(uint8_t*)0x7fff001fed21 = 0xba;
    *(uint64_t*)0x7fff001fed20 = v6135;

    // 0x141d54e30: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v6201;

    // 0x141d54e3b: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t663;
    *(uint8_t*)0x7fff001fed2e = t664;
    *(uint8_t*)0x7fff001fed2d = t665;
    *(uint8_t*)0x7fff001fed2c = t666;
    *(uint8_t*)0x7fff001fed2b = t667;
    *(uint8_t*)0x7fff001fed2a = t668;
    *(uint8_t*)0x7fff001fed29 = t669;
    *(uint64_t*)0x7fff001fed28 = v6214;

    // 0x141d54e46: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t670;
    *(uint8_t*)0x7fff001fee26 = t671;
    *(uint8_t*)0x7fff001fee25 = t672;
    *(uint8_t*)0x7fff001fee24 = t673;
    *(uint8_t*)0x7fff001fee23 = t674;
    *(uint8_t*)0x7fff001fee22 = t675;
    *(uint8_t*)0x7fff001fee21 = t676;
    *(uint64_t*)0x7fff001fee20 = v6227;

    // 0x141d54e58: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v6242;

    // 0x141d54e66: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t677;
    *(uint8_t*)0x7fff001fed16 = t678;
    *(uint8_t*)0x7fff001fed15 = t679;
    *(uint8_t*)0x7fff001fed14 = t680;
    *(uint8_t*)0x7fff001fed13 = t681;
    *(uint8_t*)0x7fff001fed12 = t682;
    *(uint8_t*)0x7fff001fed11 = t683;
    *(uint64_t*)0x7fff001fed10 = v6255;

    // 0x141d54e74: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t684;
    *(uint8_t*)0x7fff001fed0e = t685;
    *(uint8_t*)0x7fff001fed0d = t686;
    *(uint8_t*)0x7fff001fed0c = t687;
    *(uint8_t*)0x7fff001fed0b = t688;
    *(uint8_t*)0x7fff001fed0a = t689;
    *(uint8_t*)0x7fff001fed09 = t690;
    *(uint64_t*)0x7fff001fed08 = v6268;

    // 0x141d54e89: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v6283;

    // 0x141d54e91: mov qword ptr [rcx + r14], rax
    *(uint64_t*)0x7fff001ff040 = v6191;

    // 0x141d54ea6: cmp esi, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x48;

    // 0x141d54ec4: cmp ecx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d54ee9: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v6405;

    // 0x141d54f02: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v6437;

    // 0x141d54f11: cmp edi, 0x50
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x141d54f27: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x1fffc0;

    // 0x141d54f3f: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v6543;

    // 0x141d54f50: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6571;

    // 0x141d54f5f: cmp edi, 0x58
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x141d54f75: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x1fffc0;

    // 0x141d54f8d: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v6675;

    // 0x141d54fa4: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6712;

    // 0x141d54fad: cmp edx, 0x60
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x141d54fc4: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x1fffc0;

    // 0x141d54fdf: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v6815;

    // 0x141d550ca: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v7096;

    // 0x141d55113: cmp r9, rcx
    *(bytes<0>*)<sym> = t691;

    // 0x141d5511a: and r14d, esi
    *(bytes<0>*)<sym> = t692;

    // 0x141d551c5: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t693;
    *(uint8_t*)0x7fff001fed66 = t694;
    *(uint8_t*)0x7fff001fed65 = t695;
    *(uint8_t*)0x7fff001fed64 = t696;
    *(uint8_t*)0x7fff001fed63 = t697;
    *(uint8_t*)0x7fff001fed62 = t698;
    *(uint8_t*)0x7fff001fed61 = t699;
    *(uint64_t*)0x7fff001fed60 = v6240;

    // 0x141d5522c: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v7513;

    // 0x141d55234: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v7526;

    // 0x141d55248: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v7552;

    // 0x141d5527b: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t700;
    *(uint8_t*)0x7fff001fedde = t701;
    *(uint8_t*)0x7fff001feddd = t702;
    *(uint8_t*)0x7fff001feddc = t703;
    *(uint8_t*)0x7fff001feddb = t704;
    *(uint8_t*)0x7fff001fedda = t705;
    *(uint8_t*)0x7fff001fedd9 = t706;
    *(uint64_t*)0x7fff001fedd8 = v7621;

    // 0x141d55283: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t707;
    *(uint8_t*)0x7fff001fee16 = t708;
    *(uint8_t*)0x7fff001fee15 = t709;
    *(uint8_t*)0x7fff001fee14 = t710;
    *(uint8_t*)0x7fff001fee13 = t711;
    *(uint8_t*)0x7fff001fee12 = t712;
    *(uint8_t*)0x7fff001fee11 = t713;
    *(uint64_t*)0x7fff001fee10 = v7639;

    // 0x141d5530f: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v7795;

    // 0x141d55352: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v7875;

    // 0x141d5535d: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v7893;

    // 0x141d5537e: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v7937;

    // 0x141d553d4: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v8039;

    // 0x141d55458: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v8198;

    // 0x141d55543: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v8470;

    // 0x141d55587: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t714;
    *(uint8_t*)0x7fff001fedf6 = t715;
    *(uint8_t*)0x7fff001fedf5 = t716;
    *(uint8_t*)0x7fff001fedf4 = t717;
    *(uint8_t*)0x7fff001fedf3 = t718;
    *(uint8_t*)0x7fff001fedf2 = t719;
    *(uint8_t*)0x7fff001fedf1 = t720;
    *(uint64_t*)0x7fff001fedf0 = v8561;

    // 0x141d555d1: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t721;
    *(uint8_t*)0x7fff001fee0e = t722;
    *(uint8_t*)0x7fff001fee0d = t723;
    *(uint8_t*)0x7fff001fee0c = t724;
    *(uint8_t*)0x7fff001fee0b = t725;
    *(uint8_t*)0x7fff001fee0a = t726;
    *(uint8_t*)0x7fff001fee09 = t727;
    *(uint64_t*)0x7fff001fee08 = v8671;

    // 0x141d555dc: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v8690;

    // 0x141d5565f: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v8843;

    // 0x141d55675: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8860;

    // 0x141d5569a: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v8883;

    // 0x141d556a5: mov qword ptr [rdx], r12
    *(uint8_t*)0x7fff001fee47 = t721;
    *(uint8_t*)0x7fff001fee46 = t722;
    *(uint8_t*)0x7fff001fee45 = t723;
    *(uint8_t*)0x7fff001fee44 = t724;
    *(uint8_t*)0x7fff001fee43 = t725;
    *(uint8_t*)0x7fff001fee42 = t726;
    *(uint8_t*)0x7fff001fee41 = t727;
    *(uint64_t*)0x7fff001fee40 = v8671;

    // 0x141d556a8: mov qword ptr [rdx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t728;
    *(uint8_t*)0x7fff001fee4e = t729;
    *(uint8_t*)0x7fff001fee4d = t730;
    *(uint8_t*)0x7fff001fee4c = t731;
    *(uint8_t*)0x7fff001fee4b = t732;
    *(uint8_t*)0x7fff001fee4a = t733;
    *(uint8_t*)0x7fff001fee49 = t734;
    *(uint64_t*)0x7fff001fee48 = v8792;

    // 0x141d556c4: mov qword ptr [rdx + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t735;
    *(uint8_t*)0x7fff001fee96 = t736;
    *(uint8_t*)0x7fff001fee95 = t737;
    *(uint8_t*)0x7fff001fee94 = t738;
    *(uint8_t*)0x7fff001fee93 = t739;
    *(uint8_t*)0x7fff001fee92 = t740;
    *(uint8_t*)0x7fff001fee91 = t741;
    *(uint64_t*)0x7fff001fee90 = v8949;

    // 0x141d556ef: mov qword ptr [rdx + 0x88], r8
    *(uint64_t*)0x7fff001feec8 = v9018;

    // 0x141d55713: mov qword ptr [rdx + 0xa8], r8
    *(uint64_t*)0x7fff001feee8 = v9047;

    // 0x141d557a3: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v9171;

    // 0x141d557dd: mov qword ptr [rdx + 0xf0], r15
    *(uint64_t*)0x7fff001fef30 = v9265;

    // 0x141d557f9: mov qword ptr [rdx + 0x150], r9
    *(uint64_t*)0x7fff001fef90 = v9300;

    // 0x141d55815: mov qword ptr [rdx + 0x158], rsi
    *(uint64_t*)0x7fff001fef98 = v9335;

    // 0x141d5585f: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v9422;

    // 0x141d558a3: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v9494;

    // 0x141d558c3: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t742;
    *(uint8_t*)0x7fff001fefee = t743;
    *(uint8_t*)0x7fff001fefed = t744;
    *(uint8_t*)0x7fff001fefec = t745;
    *(uint8_t*)0x7fff001fefeb = t746;
    *(uint8_t*)0x7fff001fefea = t747;
    *(uint8_t*)0x7fff001fefe9 = t748;
    *(uint64_t*)0x7fff001fefe8 = v9525;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v9662;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t749;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v2644;
    *(uint8_t*)0x7fff001ff026 = v2645;
    *(uint8_t*)0x7fff001ff025 = v2646;
    *(uint8_t*)0x7fff001ff024 = v2647;
    *(uint8_t*)0x7fff001ff023 = v2648;
    *(uint8_t*)0x7fff001ff022 = v2649;
    *(uint8_t*)0x7fff001ff021 = v2650;
    *(uint8_t*)0x7fff001ff020 = v2651;
    *(uint8_t*)0x7fff001ff01f = v4498;
    *(uint8_t*)0x7fff001ff01e = v4499;
    *(uint8_t*)0x7fff001ff01d = v4500;
    *(uint8_t*)0x7fff001ff01c = v4501;
    *(uint8_t*)0x7fff001ff01b = v4502;
    *(uint8_t*)0x7fff001ff01a = v4503;
    *(uint8_t*)0x7fff001ff019 = v4504;
    *(uint128_t*)0x7fff001ff018 = v9748;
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
    *(bytes<0>*)<sym> = t750;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2535;
    *(uint8_t*)0x7fff001fefd6 = v2536;
    *(uint8_t*)0x7fff001fefd5 = v2537;
    *(uint8_t*)0x7fff001fefd4 = v2538;
    *(uint8_t*)0x7fff001fefd3 = v2539;
    *(uint8_t*)0x7fff001fefd2 = v2540;
    *(uint8_t*)0x7fff001fefd1 = v2541;
    *(uint8_t*)0x7fff001fefd0 = v2542;
    *(uint8_t*)0x7fff001fefcf = v2524;
    *(uint8_t*)0x7fff001fefce = v2525;
    *(uint8_t*)0x7fff001fefcd = v2526;
    *(uint8_t*)0x7fff001fefcc = v2527;
    *(uint8_t*)0x7fff001fefcb = v2528;
    *(uint8_t*)0x7fff001fefca = v2529;
    *(uint8_t*)0x7fff001fefc9 = v2530;
    *(uint128_t*)0x7fff001fefc8 = v9899;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t751;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2494;
    *(uint8_t*)0x7fff001fefb6 = v2495;
    *(uint8_t*)0x7fff001fefb5 = v2496;
    *(uint8_t*)0x7fff001fefb4 = v2497;
    *(uint8_t*)0x7fff001fefb3 = v2498;
    *(uint8_t*)0x7fff001fefb2 = v2499;
    *(uint8_t*)0x7fff001fefb1 = v2500;
    *(uint8_t*)0x7fff001fefaf = v2483;
    *(uint8_t*)0x7fff001fefae = v2484;
    *(uint8_t*)0x7fff001fefad = v2485;
    *(uint8_t*)0x7fff001fefac = v2486;
    *(uint8_t*)0x7fff001fefab = v2487;
    *(uint8_t*)0x7fff001fefaa = v2488;
    *(uint8_t*)0x7fff001fefa9 = v2489;
    *(uint128_t*)0x7fff001fefa8 = v9960;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t752;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2472;
    *(uint8_t*)0x7fff001fefa6 = v2473;
    *(uint8_t*)0x7fff001fefa5 = v2474;
    *(uint8_t*)0x7fff001fefa4 = v2475;
    *(uint8_t*)0x7fff001fefa3 = v2476;
    *(uint8_t*)0x7fff001fefa2 = v2477;
    *(uint8_t*)0x7fff001fefa1 = v2478;
    *(uint8_t*)0x7fff001fef9f = v9274;
    *(uint8_t*)0x7fff001fef9e = v9275;
    *(uint8_t*)0x7fff001fef9d = v9276;
    *(uint8_t*)0x7fff001fef9c = v9277;
    *(uint8_t*)0x7fff001fef9b = v9278;
    *(uint8_t*)0x7fff001fef9a = v9279;
    *(uint8_t*)0x7fff001fef99 = v9280;
    *(uint128_t*)0x7fff001fef98 = v9991;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t753;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v4434;
    *(uint8_t*)0x7fff001fef96 = v4435;
    *(uint8_t*)0x7fff001fef95 = v4436;
    *(uint8_t*)0x7fff001fef94 = v4437;
    *(uint8_t*)0x7fff001fef93 = v4438;
    *(uint8_t*)0x7fff001fef92 = v4439;
    *(uint8_t*)0x7fff001fef91 = v4440;
    *(uint8_t*)0x7fff001fef8f = v2431;
    *(uint8_t*)0x7fff001fef8e = v2432;
    *(uint8_t*)0x7fff001fef8d = v2433;
    *(uint8_t*)0x7fff001fef8c = v2434;
    *(uint8_t*)0x7fff001fef8b = v2435;
    *(uint8_t*)0x7fff001fef8a = v2436;
    *(uint8_t*)0x7fff001fef89 = v2437;
    *(uint128_t*)0x7fff001fef88 = v10022;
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
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x3d;
    *(uint128_t*)0x7fff001fef68 = 0x140003dc3;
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
    *(uint128_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef38 = 0x2;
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
    *(bytes<0>*)<sym> = t754;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2184;
    *(uint8_t*)0x7fff001fef06 = v2185;
    *(uint8_t*)0x7fff001fef05 = v2186;
    *(uint8_t*)0x7fff001fef04 = v2187;
    *(uint8_t*)0x7fff001fef03 = v2188;
    *(uint8_t*)0x7fff001fef02 = v2189;
    *(uint8_t*)0x7fff001fef01 = v2190;
    *(uint8_t*)0x7fff001feeff = v8958;
    *(uint8_t*)0x7fff001feefe = v8959;
    *(uint8_t*)0x7fff001feefd = v8960;
    *(uint8_t*)0x7fff001feefc = v8961;
    *(uint8_t*)0x7fff001feefb = v8962;
    *(uint8_t*)0x7fff001feefa = v8963;
    *(uint8_t*)0x7fff001feef9 = v8964;
    *(uint128_t*)0x7fff001feef8 = v10293;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x60;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x4;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t755;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feee7 = v2143;
    *(uint8_t*)0x7fff001feee6 = v2144;
    *(uint8_t*)0x7fff001feee5 = v2145;
    *(uint8_t*)0x7fff001feee4 = v2146;
    *(uint8_t*)0x7fff001feee3 = v2147;
    *(uint8_t*)0x7fff001feee2 = v2148;
    *(uint8_t*)0x7fff001feee1 = v2149;
    *(uint8_t*)0x7fff001feee0 = v2150;
    *(uint8_t*)0x7fff001feedf = v4337;
    *(uint8_t*)0x7fff001feede = v4338;
    *(uint8_t*)0x7fff001feedd = v4339;
    *(uint8_t*)0x7fff001feedc = v4340;
    *(uint8_t*)0x7fff001feedb = v4341;
    *(uint8_t*)0x7fff001feeda = v4342;
    *(uint8_t*)0x7fff001feed9 = v4343;
    *(uint128_t*)0x7fff001feed8 = v10354;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t756;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v8910;
    *(uint8_t*)0x7fff001feeb6 = v8911;
    *(uint8_t*)0x7fff001feeb5 = v8912;
    *(uint8_t*)0x7fff001feeb4 = v8913;
    *(uint8_t*)0x7fff001feeb3 = v8914;
    *(uint8_t*)0x7fff001feeb2 = v8915;
    *(uint8_t*)0x7fff001feeb1 = v8916;
    *(uint8_t*)0x7fff001feeaf = v8899;
    *(uint8_t*)0x7fff001feeae = v8900;
    *(uint8_t*)0x7fff001feead = v8901;
    *(uint8_t*)0x7fff001feeac = v8902;
    *(uint8_t*)0x7fff001feeab = v8903;
    *(uint8_t*)0x7fff001feeaa = v8904;
    *(uint8_t*)0x7fff001feea9 = v8905;
    *(uint128_t*)0x7fff001feea8 = v10445;

    // 0x1420336d4: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feeaf = t757;
    *(uint8_t*)0x7fff001feeae = t758;
    *(uint8_t*)0x7fff001feead = t759;
    *(uint8_t*)0x7fff001feeac = t760;
    *(uint8_t*)0x7fff001feeab = t761;
    *(uint8_t*)0x7fff001feeaa = t762;
    *(uint8_t*)0x7fff001feea9 = t763;
    *(uint64_t*)0x7fff001feea8 = v10500;

    // 0x1420336e5: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff04f = t764;
    *(uint8_t*)0x7fff001ff04e = t765;
    *(uint8_t*)0x7fff001ff04d = t766;
    *(uint8_t*)0x7fff001ff04c = t767;
    *(uint8_t*)0x7fff001ff04b = t768;
    *(uint8_t*)0x7fff001ff04a = t769;
    *(uint8_t*)0x7fff001ff049 = t770;
    *(uint64_t*)0x7fff001ff048 = v10521;

    // 0x141d549c7: push rbp
    *(uint8_t*)0x7fff001fee97 = t771;
    *(uint8_t*)0x7fff001fee96 = t772;
    *(uint8_t*)0x7fff001fee95 = t773;
    *(uint8_t*)0x7fff001fee94 = t774;
    *(uint8_t*)0x7fff001fee93 = t775;
    *(uint8_t*)0x7fff001fee92 = t776;
    *(uint8_t*)0x7fff001fee91 = t777;
    *(uint64_t*)0x7fff001fee90 = v9658;

    // 0x141d549f0: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v10582;

    // 0x141d54a03: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee68 = 0x3fe9000;

    // 0x141d54a13: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fee0f = 0x6d;
    *(uint8_t*)0x7fff001fee0e = 0xcd;
    *(uint8_t*)0x7fff001fee0d = 0xc4;
    *(uint8_t*)0x7fff001fee0c = 0xa0;
    *(uint8_t*)0x7fff001fee0b = 0xa3;
    *(uint8_t*)0x7fff001fee0a = 0xfe;
    *(uint8_t*)0x7fff001fee09 = 0x90;
    *(uint64_t*)0x7fff001fee08 = v10588;

    // 0x141d54a1e: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fee38 = v10647;

    // 0x141d54a2a: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fee28 = 0x3712828;

    // 0x141d54a2d: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x40;

    // 0x141d54a48: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fee40 = v10726;

    // 0x141d54a4c: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d54a76: cmp rdi, rax
    *(bytes<0>*)<sym> = t778;

    // 0x141d54a7c: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fee18 = t779;

    // 0x141d54a8b: cmp rdi, rax
    *(bytes<0>*)<sym> = t780;

    // 0x141d54a94: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee70 = v10828;

    // 0x141d54acc: cmp rdi, rdx
    *(bytes<0>*)<sym> = t781;

    // 0x141d54acf: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee8f = t782;
    *(uint8_t*)0x7fff001fee8f = t782;

    // 0x141d54adf: cmp rdi, rdx
    *(bytes<0>*)<sym> = t783;

    // 0x141d54ae6: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee60 = v10923;

    // 0x141d54b05: cmp rdi, rsi
    *(bytes<0>*)<sym> = t784;

    // 0x141d54b19: cmp rdi, rsi
    *(bytes<0>*)<sym> = t785;

    // 0x141d54b20: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fee50 = v10989;

    // 0x141d54b34: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fee17 = t786;
    *(uint8_t*)0x7fff001fee16 = t787;
    *(uint8_t*)0x7fff001fee15 = t788;
    *(uint8_t*)0x7fff001fee14 = t789;
    *(uint8_t*)0x7fff001fee13 = t790;
    *(uint8_t*)0x7fff001fee12 = t791;
    *(uint8_t*)0x7fff001fee11 = t792;
    *(uint64_t*)0x7fff001fee10 = v10584;

    // 0x141d54b56: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11058;

    // 0x141d54b92: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fee58 = v11122;

    // 0x141d54ba3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fee37 = t793;
    *(uint8_t*)0x7fff001fee36 = t794;
    *(uint8_t*)0x7fff001fee35 = t795;
    *(uint8_t*)0x7fff001fee34 = t796;
    *(uint8_t*)0x7fff001fee33 = t797;
    *(uint8_t*)0x7fff001fee32 = t798;
    *(uint8_t*)0x7fff001fee31 = t799;
    *(uint64_t*)0x7fff001fee30 = v11155;

    // 0x141d54bb4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee7f = t800;
    *(uint8_t*)0x7fff001fee7e = t801;
    *(uint8_t*)0x7fff001fee7d = t802;
    *(uint8_t*)0x7fff001fee7c = t803;
    *(uint8_t*)0x7fff001fee7b = t804;
    *(uint8_t*)0x7fff001fee7a = t805;
    *(uint8_t*)0x7fff001fee79 = t806;
    *(uint64_t*)0x7fff001fee78 = v11172;

    // 0x141d54beb: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v10477;

    // 0x141d54c0d: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee80 = 0x0;

    // 0x141d54c1d: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d54c23: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x3340ae;

    // 0x141d54c7c: cmp qword ptr [rbp - 0x38], r11
    *(bytes<0>*)<sym> = v11122;

    // 0x141d54c84: cmp rbx, r11
    *(bytes<0>*)<sym> = v11199;

    // 0x141d54ca5: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d54cb4: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d54cc0: cmp r13d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x303e55;

    // 0x141d54ce5: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed7f = 0xe5;
    *(uint8_t*)0x7fff001fed7e = 0xed;
    *(uint8_t*)0x7fff001fed7d = 0x4c;
    *(uint8_t*)0x7fff001fed7c = 0xf;
    *(uint8_t*)0x7fff001fed7b = 0x95;
    *(uint8_t*)0x7fff001fed7a = 0x73;
    *(uint8_t*)0x7fff001fed79 = 0x40;
    *(uint64_t*)0x7fff001fed78 = v11671;

    // 0x141d54d0b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee80 = v11720;

    // 0x141d54d88: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d54dc3: cmp qword ptr [rbp - 0x10], r12
    *(bytes<0>*)<sym> = v11720;

    // 0x141d54dcb: cmp r10, r12
    *(bytes<0>*)<sym> = v11823;

    // 0x141d54dec: cmp rdi, rbx
    *(bytes<0>*)<sym> = v11839;

    // 0x141d54e00: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed87 = 0xb4;
    *(uint8_t*)0x7fff001fed86 = 0x73;
    *(uint8_t*)0x7fff001fed85 = 0xee;
    *(uint8_t*)0x7fff001fed84 = 0x7a;
    *(uint8_t*)0x7fff001fed83 = 0xc7;
    *(uint8_t*)0x7fff001fed82 = 0xc8;
    *(uint8_t*)0x7fff001fed81 = 0xba;
    *(uint64_t*)0x7fff001fed80 = v12068;

    // 0x141d54e30: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fedb7 = t807;
    *(uint8_t*)0x7fff001fedb6 = t808;
    *(uint8_t*)0x7fff001fedb5 = t809;
    *(uint8_t*)0x7fff001fedb4 = t810;
    *(uint8_t*)0x7fff001fedb3 = t811;
    *(uint8_t*)0x7fff001fedb2 = t812;
    *(uint8_t*)0x7fff001fedb1 = t813;
    *(uint64_t*)0x7fff001fedb0 = v12134;

    // 0x141d54e3b: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed8f = t814;
    *(uint8_t*)0x7fff001fed8e = t815;
    *(uint8_t*)0x7fff001fed8d = t816;
    *(uint8_t*)0x7fff001fed8c = t817;
    *(uint8_t*)0x7fff001fed8b = t818;
    *(uint8_t*)0x7fff001fed8a = t819;
    *(uint8_t*)0x7fff001fed89 = t820;
    *(uint64_t*)0x7fff001fed88 = v12147;

    // 0x141d54e46: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee87 = t821;
    *(uint8_t*)0x7fff001fee86 = t822;
    *(uint8_t*)0x7fff001fee85 = t823;
    *(uint8_t*)0x7fff001fee84 = t824;
    *(uint8_t*)0x7fff001fee83 = t825;
    *(uint8_t*)0x7fff001fee82 = t826;
    *(uint8_t*)0x7fff001fee81 = t827;
    *(uint64_t*)0x7fff001fee80 = v12160;

    // 0x141d54e58: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v12175;

    // 0x141d54e66: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v12188;

    // 0x141d54e74: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v12201;

    // 0x141d54e89: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v12216;

    // 0x141d54e91: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x7fff001fed57 = t828;
    *(uint8_t*)0x7fff001fed56 = t829;
    *(uint8_t*)0x7fff001fed55 = t830;
    *(uint8_t*)0x7fff001fed54 = t831;
    *(uint8_t*)0x7fff001fed53 = t832;
    *(uint8_t*)0x7fff001fed52 = t833;
    *(uint8_t*)0x7fff001fed51 = t834;
    *(uint64_t*)0x7fff001fed50 = v12124;

    // 0x141d54ea6: cmp esi, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x48;

    // 0x141d54ec4: cmp ecx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d54ee9: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fee2f = 0x6d;
    *(uint8_t*)0x7fff001fee2e = 0xcd;
    *(uint8_t*)0x7fff001fee2d = 0xc4;
    *(uint8_t*)0x7fff001fee2c = 0xa0;
    *(uint8_t*)0x7fff001fee2b = 0xa3;
    *(uint8_t*)0x7fff001fee2a = 0xfe;
    *(uint8_t*)0x7fff001fee29 = 0x90;
    *(uint64_t*)0x7fff001fee28 = v12338;

    // 0x141d54f02: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fee37 = t835;
    *(uint8_t*)0x7fff001fee36 = t836;
    *(uint8_t*)0x7fff001fee35 = t837;
    *(uint8_t*)0x7fff001fee34 = t838;
    *(uint8_t*)0x7fff001fee33 = t839;
    *(uint8_t*)0x7fff001fee32 = t840;
    *(uint8_t*)0x7fff001fee31 = t841;
    *(uint64_t*)0x7fff001fee30 = v12370;

    // 0x141d54f11: cmp edi, 0x50
    *(bytes<0>*)<sym> = 0x3fe9000;

    // 0x141d54f27: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3712828;

    // 0x141d54f3f: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed97 = 0x6d;
    *(uint8_t*)0x7fff001fed96 = 0xcd;
    *(uint8_t*)0x7fff001fed95 = 0xc4;
    *(uint8_t*)0x7fff001fed94 = 0xa0;
    *(uint8_t*)0x7fff001fed93 = 0xa3;
    *(uint8_t*)0x7fff001fed92 = 0xfe;
    *(uint8_t*)0x7fff001fed91 = 0x90;
    *(uint64_t*)0x7fff001fed90 = v12476;

    // 0x141d54f50: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed9f = t842;
    *(uint8_t*)0x7fff001fed9e = t843;
    *(uint8_t*)0x7fff001fed9d = t844;
    *(uint8_t*)0x7fff001fed9c = t845;
    *(uint8_t*)0x7fff001fed9b = t846;
    *(uint8_t*)0x7fff001fed9a = t847;
    *(uint8_t*)0x7fff001fed99 = t848;
    *(uint64_t*)0x7fff001fed98 = v12504;

    // 0x141d54f5f: cmp edi, 0x58
    *(bytes<0>*)<sym> = 0x3fe9000;

    // 0x141d54f75: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3712828;

    // 0x141d54f8d: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001feda7 = 0x6d;
    *(uint8_t*)0x7fff001feda6 = 0xcd;
    *(uint8_t*)0x7fff001feda5 = 0xc4;
    *(uint8_t*)0x7fff001feda4 = 0xa0;
    *(uint8_t*)0x7fff001feda3 = 0xa3;
    *(uint8_t*)0x7fff001feda2 = 0xfe;
    *(uint8_t*)0x7fff001feda1 = 0x90;
    *(uint64_t*)0x7fff001feda0 = v12608;

    // 0x141d54fa4: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fedaf = t849;
    *(uint8_t*)0x7fff001fedae = t850;
    *(uint8_t*)0x7fff001fedad = t851;
    *(uint8_t*)0x7fff001fedac = t852;
    *(uint8_t*)0x7fff001fedab = t853;
    *(uint8_t*)0x7fff001fedaa = t854;
    *(uint8_t*)0x7fff001feda9 = t855;
    *(uint64_t*)0x7fff001feda8 = v12645;

    // 0x141d54fad: cmp edx, 0x60
    *(bytes<0>*)<sym> = 0x3fe9000;

    // 0x141d54fc4: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3712828;

    // 0x141d54fdf: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fee47 = 0x6d;
    *(uint8_t*)0x7fff001fee46 = 0xcd;
    *(uint8_t*)0x7fff001fee45 = 0xc4;
    *(uint8_t*)0x7fff001fee44 = 0xa0;
    *(uint8_t*)0x7fff001fee43 = 0xa3;
    *(uint8_t*)0x7fff001fee42 = 0xfe;
    *(uint8_t*)0x7fff001fee41 = 0x90;
    *(uint64_t*)0x7fff001fee40 = v12748;

    // 0x141d550ca: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fedbf = t856;
    *(uint8_t*)0x7fff001fedbe = t857;
    *(uint8_t*)0x7fff001fedbd = t858;
    *(uint8_t*)0x7fff001fedbc = t859;
    *(uint8_t*)0x7fff001fedbb = t860;
    *(uint8_t*)0x7fff001fedba = t861;
    *(uint8_t*)0x7fff001fedb9 = t862;
    *(uint64_t*)0x7fff001fedb8 = v13029;

    // 0x141d55113: cmp r9, rcx
    *(bytes<0>*)<sym> = t863;

    // 0x141d5511a: and r14d, esi
    *(bytes<0>*)<sym> = t864;

    // 0x141d551c5: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v12173;

    // 0x141d55229: movzx edi, bl
    *(bytes<0>*)<sym> = t865;
    *(bytes<0>*)<sym> = t866;

    // 0x141d5522c: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee7f = t867;
    *(uint8_t*)0x7fff001fee7e = t868;
    *(uint8_t*)0x7fff001fee7d = t869;
    *(uint8_t*)0x7fff001fee7c = t870;
    *(uint8_t*)0x7fff001fee7b = t871;
    *(uint8_t*)0x7fff001fee7a = t872;
    *(uint8_t*)0x7fff001fee79 = t873;
    *(uint64_t*)0x7fff001fee78 = v13448;

    // 0x141d55234: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee6f = t874;
    *(uint8_t*)0x7fff001fee6e = t875;
    *(uint8_t*)0x7fff001fee6d = t876;
    *(uint8_t*)0x7fff001fee6c = t877;
    *(uint8_t*)0x7fff001fee6b = t878;
    *(uint8_t*)0x7fff001fee6a = t879;
    *(uint8_t*)0x7fff001fee69 = t880;
    *(uint64_t*)0x7fff001fee68 = v13461;

    // 0x141d55248: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v13487;

    // 0x141d5527b: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001fee3f = 0x4a;
    *(uint8_t*)0x7fff001fee3e = 0x7e;
    *(uint8_t*)0x7fff001fee3d = 0xf8;
    *(uint8_t*)0x7fff001fee3c = 0xa2;
    *(uint8_t*)0x7fff001fee3b = 0xe6;
    *(uint8_t*)0x7fff001fee3a = 0xd1;
    *(uint8_t*)0x7fff001fee39 = 0x2f;
    *(uint64_t*)0x7fff001fee38 = v13556;

    // 0x141d55283: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee77 = t881;
    *(uint8_t*)0x7fff001fee76 = t882;
    *(uint8_t*)0x7fff001fee75 = t883;
    *(uint8_t*)0x7fff001fee74 = t884;
    *(uint8_t*)0x7fff001fee73 = t885;
    *(uint8_t*)0x7fff001fee72 = t886;
    *(uint8_t*)0x7fff001fee71 = t887;
    *(uint64_t*)0x7fff001fee70 = v13574;

    // 0x141d5530f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fedcf = 0x72;
    *(uint8_t*)0x7fff001fedce = 0xf1;
    *(uint8_t*)0x7fff001fedcd = 0xe3;
    *(uint8_t*)0x7fff001fedcc = 0x5c;
    *(uint8_t*)0x7fff001fedcb = 0xc3;
    *(uint8_t*)0x7fff001fedca = 0x5a;
    *(uint8_t*)0x7fff001fedc9 = 0x8c;
    *(uint64_t*)0x7fff001fedc8 = v13730;

    // 0x141d55352: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x68;
    *(uint8_t*)0x7fff001fedd6 = 0xa5;
    *(uint8_t*)0x7fff001fedd5 = 0xbb;
    *(uint8_t*)0x7fff001fedd4 = 0x86;
    *(uint8_t*)0x7fff001fedd3 = 0xc9;
    *(uint8_t*)0x7fff001fedd2 = 0x6d;
    *(uint8_t*)0x7fff001fedd1 = 0x33;
    *(uint64_t*)0x7fff001fedd0 = v13810;

    // 0x141d5535d: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fee48 = v13828;

    // 0x141d55361: mov ecx, r8d
    *(bytes<0>*)<sym> = t888;

    // 0x141d5537b: movzx ecx, cl
    *(bytes<0>*)<sym> = t889;
    *(bytes<0>*)<sym> = t890;

    // 0x141d5537e: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fedef = t891;
    *(uint8_t*)0x7fff001fedee = t892;
    *(uint8_t*)0x7fff001feded = t893;
    *(uint8_t*)0x7fff001fedec = t894;
    *(uint8_t*)0x7fff001fedeb = t895;
    *(uint8_t*)0x7fff001fedea = t896;
    *(uint8_t*)0x7fff001fede9 = t897;
    *(uint64_t*)0x7fff001fede8 = v13875;

    // 0x141d553d4: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fede7 = 0x86;
    *(uint8_t*)0x7fff001fede6 = 0xc4;
    *(uint8_t*)0x7fff001fede5 = 0xd4;
    *(uint8_t*)0x7fff001fede4 = 0x97;
    *(uint8_t*)0x7fff001fede3 = 0x59;
    *(uint8_t*)0x7fff001fede2 = 0x6e;
    *(uint8_t*)0x7fff001fede1 = 0x41;
    *(uint64_t*)0x7fff001fede0 = v13977;

    // 0x141d55458: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fedf7 = t898;
    *(uint8_t*)0x7fff001fedf6 = t899;
    *(uint8_t*)0x7fff001fedf5 = t900;
    *(uint8_t*)0x7fff001fedf4 = t901;
    *(uint8_t*)0x7fff001fedf3 = t902;
    *(uint8_t*)0x7fff001fedf2 = t903;
    *(uint8_t*)0x7fff001fedf1 = t904;
    *(uint64_t*)0x7fff001fedf0 = v14136;

    // 0x141d55530: mov ebx, edi
    *(bytes<0>*)<sym> = t905;

    // 0x141d55539: mov esi, r8d
    *(bytes<0>*)<sym> = t906;

    // 0x141d5553f: movzx esi, sil
    *(bytes<0>*)<sym> = t907;
    *(bytes<0>*)<sym> = t908;

    // 0x141d55543: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee67 = t909;
    *(uint8_t*)0x7fff001fee66 = t910;
    *(uint8_t*)0x7fff001fee65 = t911;
    *(uint8_t*)0x7fff001fee64 = t912;
    *(uint8_t*)0x7fff001fee63 = t913;
    *(uint8_t*)0x7fff001fee62 = t914;
    *(uint8_t*)0x7fff001fee61 = t915;
    *(uint64_t*)0x7fff001fee60 = v14412;

    // 0x141d5557a: and r10d, r8d
    *(bytes<0>*)<sym> = t916;

    // 0x141d55587: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fee57 = t917;
    *(uint8_t*)0x7fff001fee56 = t918;
    *(uint8_t*)0x7fff001fee55 = t919;
    *(uint8_t*)0x7fff001fee54 = t920;
    *(uint8_t*)0x7fff001fee53 = t921;
    *(uint8_t*)0x7fff001fee52 = t922;
    *(uint8_t*)0x7fff001fee51 = t923;
    *(uint64_t*)0x7fff001fee50 = v14504;

    // 0x141d555d1: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee6f = t924;
    *(uint8_t*)0x7fff001fee6e = t925;
    *(uint8_t*)0x7fff001fee6d = t926;
    *(uint8_t*)0x7fff001fee6c = t927;
    *(uint8_t*)0x7fff001fee6b = t928;
    *(uint8_t*)0x7fff001fee6a = t929;
    *(uint8_t*)0x7fff001fee69 = t930;
    *(uint64_t*)0x7fff001fee68 = v14614;

    // 0x141d555dc: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fee4f = t931;
    *(uint8_t*)0x7fff001fee4e = t932;
    *(uint8_t*)0x7fff001fee4d = t933;
    *(uint8_t*)0x7fff001fee4c = t934;
    *(uint8_t*)0x7fff001fee4b = t895;
    *(uint8_t*)0x7fff001fee4a = t896;
    *(uint8_t*)0x7fff001fee49 = t897;
    *(uint64_t*)0x7fff001fee48 = v14633;

    // 0x141d555e7: movzx ebx, bl
    *(bytes<0>*)<sym> = t935;
    *(bytes<0>*)<sym> = t936;

    // 0x141d555ea: mov edx, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t779;

    // 0x141d555ed: or edx, ebx
    *(bytes<0>*)<sym> = t937;

    // 0x141d555f9: or edx, r13d
    *(bytes<0>*)<sym> = t938;

    // 0x141d555fc: movzx r8d, sil
    *(bytes<0>*)<sym> = t939;
    *(bytes<0>*)<sym> = t940;

    // 0x141d55600: and r8d, edx
    *(bytes<0>*)<sym> = t941;

    // 0x141d55614: and r8d, 1
    *(bytes<0>*)<sym> = t942;

    // 0x141d55618: or r8d, r10d
    *(bytes<0>*)<sym> = t943;

    // 0x141d5565f: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fee27 = t944;
    *(uint8_t*)0x7fff001fee26 = t945;
    *(uint8_t*)0x7fff001fee25 = t946;
    *(uint8_t*)0x7fff001fee24 = t947;
    *(uint8_t*)0x7fff001fee23 = t948;
    *(uint8_t*)0x7fff001fee22 = t949;
    *(uint8_t*)0x7fff001fee21 = t950;
    *(uint64_t*)0x7fff001fee20 = v14796;

    // 0x141d55675: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee87 = t951;
    *(uint8_t*)0x7fff001fee86 = t952;
    *(uint8_t*)0x7fff001fee85 = t953;
    *(uint8_t*)0x7fff001fee84 = t954;
    *(uint8_t*)0x7fff001fee83 = t955;
    *(uint8_t*)0x7fff001fee82 = t956;
    *(uint8_t*)0x7fff001fee81 = t957;
    *(uint64_t*)0x7fff001fee80 = v14813;

    // 0x141d5569a: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fee1f = t958;
    *(uint8_t*)0x7fff001fee1e = t959;
    *(uint8_t*)0x7fff001fee1d = t960;
    *(uint8_t*)0x7fff001fee1c = t961;
    *(uint8_t*)0x7fff001fee1b = t962;
    *(uint8_t*)0x7fff001fee1a = t963;
    *(uint8_t*)0x7fff001fee19 = t964;
    *(uint64_t*)0x7fff001fee18 = v14836;

    // 0x141d556a5: mov qword ptr [rdx], r12
    *(uint8_t*)0x7fff001feeaf = t924;
    *(uint8_t*)0x7fff001feeae = t925;
    *(uint8_t*)0x7fff001feead = t926;
    *(uint8_t*)0x7fff001feeac = t927;
    *(uint8_t*)0x7fff001feeab = t928;
    *(uint8_t*)0x7fff001feeaa = t929;
    *(uint8_t*)0x7fff001feea9 = t930;
    *(uint64_t*)0x7fff001feea8 = v14614;

    // 0x141d556a8: mov qword ptr [rdx + 8], r8
    *(uint8_t*)0x7fff001feeb7 = t965;
    *(uint8_t*)0x7fff001feeb6 = t966;
    *(uint8_t*)0x7fff001feeb5 = t967;
    *(uint8_t*)0x7fff001feeb4 = t968;
    *(uint8_t*)0x7fff001feeb3 = t969;
    *(uint8_t*)0x7fff001feeb2 = t970;
    *(uint8_t*)0x7fff001feeb1 = t971;
    *(uint64_t*)0x7fff001feeb0 = v14745;

    // 0x141d556b6: movzx r8d, r8b
    *(bytes<0>*)<sym> = t972;
    *(bytes<0>*)<sym> = t973;

    // 0x141d556c4: mov qword ptr [rdx + 0x50], r8
    *(uint8_t*)0x7fff001feeff = t974;
    *(uint8_t*)0x7fff001feefe = t975;
    *(uint8_t*)0x7fff001feefd = t976;
    *(uint8_t*)0x7fff001feefc = t977;
    *(uint8_t*)0x7fff001feefb = t978;
    *(uint8_t*)0x7fff001feefa = t979;
    *(uint8_t*)0x7fff001feef9 = t980;
    *(uint64_t*)0x7fff001feef8 = v14904;

    // 0x141d556ef: mov qword ptr [rdx + 0x88], r8
    *(uint8_t*)0x7fff001fef37 = t981;
    *(uint8_t*)0x7fff001fef36 = t982;
    *(uint8_t*)0x7fff001fef35 = t983;
    *(uint8_t*)0x7fff001fef34 = t984;
    *(uint8_t*)0x7fff001fef33 = t985;
    *(uint8_t*)0x7fff001fef32 = t986;
    *(uint8_t*)0x7fff001fef31 = t987;
    *(uint64_t*)0x7fff001fef30 = v14973;

    // 0x141d55713: mov qword ptr [rdx + 0xa8], r8
    *(uint8_t*)0x7fff001fef57 = t988;
    *(uint8_t*)0x7fff001fef56 = t989;
    *(uint8_t*)0x7fff001fef55 = t990;
    *(uint8_t*)0x7fff001fef54 = t991;
    *(uint8_t*)0x7fff001fef53 = t992;
    *(uint8_t*)0x7fff001fef52 = t993;
    *(uint8_t*)0x7fff001fef51 = t994;
    *(uint64_t*)0x7fff001fef50 = v15002;

    // 0x141d557a3: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee7f = t995;
    *(uint8_t*)0x7fff001fee7e = t996;
    *(uint8_t*)0x7fff001fee7d = t997;
    *(uint8_t*)0x7fff001fee7c = t998;
    *(uint8_t*)0x7fff001fee7b = t999;
    *(uint8_t*)0x7fff001fee7a = t1000;
    *(uint8_t*)0x7fff001fee79 = t1001;
    *(uint64_t*)0x7fff001fee78 = v15126;

    // 0x141d557dd: mov qword ptr [rdx + 0xf0], r15
    *(uint8_t*)0x7fff001fef9f = t1002;
    *(uint8_t*)0x7fff001fef9e = t1003;
    *(uint8_t*)0x7fff001fef9d = t1004;
    *(uint8_t*)0x7fff001fef9c = t1005;
    *(uint8_t*)0x7fff001fef9b = t1006;
    *(uint8_t*)0x7fff001fef9a = t1007;
    *(uint8_t*)0x7fff001fef99 = t1008;
    *(uint64_t*)0x7fff001fef98 = v15220;

    // 0x141d557f9: mov qword ptr [rdx + 0x150], r9
    *(uint8_t*)0x7fff001fefff = t1009;
    *(uint8_t*)0x7fff001feffe = t1010;
    *(uint8_t*)0x7fff001feffd = t1011;
    *(uint8_t*)0x7fff001feffc = t1012;
    *(uint8_t*)0x7fff001feffb = t1013;
    *(uint8_t*)0x7fff001feffa = t1014;
    *(uint8_t*)0x7fff001feff9 = t1015;
    *(uint64_t*)0x7fff001feff8 = v15255;

    // 0x141d55815: mov qword ptr [rdx + 0x158], rsi
    *(uint8_t*)0x7fff001ff007 = t1016;
    *(uint8_t*)0x7fff001ff006 = t1017;
    *(uint8_t*)0x7fff001ff005 = t1018;
    *(uint8_t*)0x7fff001ff004 = t1019;
    *(uint8_t*)0x7fff001ff003 = t1020;
    *(uint8_t*)0x7fff001ff002 = t1021;
    *(uint8_t*)0x7fff001ff001 = t1022;
    *(uint64_t*)0x7fff001ff000 = v15290;

    // 0x141d5585f: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001ff047 = t1023;
    *(uint8_t*)0x7fff001ff046 = t1024;
    *(uint8_t*)0x7fff001ff045 = t1025;
    *(uint8_t*)0x7fff001ff044 = t1026;
    *(uint8_t*)0x7fff001ff043 = t1027;
    *(uint8_t*)0x7fff001ff042 = t1028;
    *(uint8_t*)0x7fff001ff041 = t1029;
    *(uint64_t*)0x7fff001ff040 = v15377;

    // 0x141d558a3: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001ff04f = t1030;
    *(uint8_t*)0x7fff001ff04e = t1031;
    *(uint8_t*)0x7fff001ff04d = t1032;
    *(uint8_t*)0x7fff001ff04c = t1033;
    *(uint8_t*)0x7fff001ff04b = t1034;
    *(uint8_t*)0x7fff001ff04a = t1035;
    *(uint8_t*)0x7fff001ff049 = t1036;
    *(uint64_t*)0x7fff001ff048 = v15449;

    // 0x141d558c3: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001ff057 = t1037;
    *(uint8_t*)0x7fff001ff056 = t1038;
    *(uint8_t*)0x7fff001ff055 = t1039;
    *(uint8_t*)0x7fff001ff054 = t1040;
    *(uint8_t*)0x7fff001ff053 = t1041;
    *(uint8_t*)0x7fff001ff052 = t1042;
    *(uint8_t*)0x7fff001ff051 = t1043;
    *(uint64_t*)0x7fff001ff050 = v15480;

    // 0x140407c82: call 0x14038d18e
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x1;
    *(uint8_t*)0x7fff001feea3 = 0x40;
    *(uint8_t*)0x7fff001feea2 = 0x40;
    *(uint8_t*)0x7fff001feea1 = 0x7c;
    *(uint64_t*)0x7fff001feea0 = 0x140407c87;
```
