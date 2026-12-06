# Devirtualized pseudocode — chain bdll_18039bb33

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039bb33` |
| seed | `0x6899f7792dbb7750` |
| insns_emulated | `2818` |
| expected_insns | `2757` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803bc1f1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2480 |
| raw mem_writes | 2800 |
| stmts after lifting | 5278 |
| constant-only writes before fold | 3243 |
| constant-only writes after fold  | 3243 |
| byte-stores coalesced | 293 |
| stmts killed by DCE | 2263 |
| CSE duplicate RHS avoided | 30 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.23 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff160
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3278 & v3276)
    t2 = (0x8 + v3274)
    t3 = (v3287 & v3276)
    t4 = (v3296 >> 0x27)
    t5 = zext<?>(v3324)
    t6 = zext<?>(v3327)
    t7 = (v3328 << 0x27)
    t8 = (v3336 | v3289)
    t9 = (v3350 - v3343)
   t10 = zext<?>(v3446)
   t11 = (v3410 & v3276)
   t12 = (v3478 << 0x27)
   t13 = (v3486 | v3463)
   t14 = (v3502 ^ v3500)
   t15 = (v3506 * v3500)
   t16 = (v3517 >> 0x3c)
   t17 = (v3526 >> 0x20)
   t18 = (v3528 >> (zext<64>(extract<7:0>(v3519)) & 0x3f))
   t19 = (v3535 ^ v3513)
   t20 = (v3542 * v3500)
   t21 = (v3555 ^ v3553)
   t22 = (v3557 * v3553)
   t23 = (v3568 >> 0x3c)
   t24 = (v3577 >> 0x20)
   t25 = (v3579 >> (zext<64>(extract<7:0>(v3570)) & 0x3f))
   t26 = (v3586 ^ v3564)
   t27 = (v3593 * v3553)
   t28 = (v3600 ^ v3549)
   t29 = (v3611 ^ v3604)
   t30 = (v3622 ^ v3620)
   t31 = (v3635 * v3620)
   t32 = (v3646 >> 0x3c)
   t33 = (v3655 >> 0x20)
   t34 = (v3657 >> (zext<64>(extract<7:0>(v3648)) & 0x3f))
   t35 = (v3664 ^ v3642)
   t36 = (v3671 * v3620)
   t37 = (v3678 ^ v3549)
   t38 = (v3700 ^ v3682)
   t39 = (v3702 | v3613)
   t40 = concat(0x0, ((v3721 == 1) ? 0x1 : 0x0))
   t41 = (v3727 ^ v3725)
   t42 = (v3729 * v3725)
   t43 = (v3740 >> 0x3c)
   t44 = (v3749 >> 0x20)
   t45 = (v3751 >> (zext<64>(extract<7:0>(v3742)) & 0x3f))
   t46 = (v3758 ^ v3736)
   t47 = (v3955 * v3962)
   t48 = (v3964 ^ v3549)
   t49 = concat(0x0, ((v3983 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v4068)
   t51 = (v3343 - v4078)
   t52 = (v4080 - v3256)
   t53 = (v4096 + v4088)
   t54 = (v4106 * v4076)
   t55 = (v4098 + v4108)
   t56 = (v4235 * v4112)
   t57 = (v4263 + v4271)
   t58 = (v4736 & v4172)
   t59 = (v3819 >> 0x27)
   t60 = (v4764 & v4172)
   t61 = zext<?>(v4801)
   t62 = zext<?>(v4818)
   t63 = (v4827 << 0x27)
   t64 = (v4835 | v4786)
   t65 = (v4851 ^ v4849)
   t66 = (v4853 * v4849)
   t67 = (v4864 >> 0x3c)
   t68 = (v4873 >> 0x20)
   t69 = (v4875 >> (zext<64>(extract<7:0>(v4866)) & 0x3f))
   t70 = (v4882 ^ v4860)
   t71 = (v4898 ^ v4896)
   t72 = (v4900 * v4896)
   t73 = (v4911 >> 0x3c)
   t74 = (v4920 >> 0x20)
   t75 = (v4922 >> (zext<64>(extract<7:0>(v4913)) & 0x3f))
   t76 = (v4889 * v4849)
   t77 = (v4929 ^ v4907)
   t78 = (v4940 * v4896)
   t79 = (v4936 ^ v4947)
   t80 = (v4958 ^ v4951)
   t81 = concat(0x0, ((v4972 == 1) ? 0x1 : 0x0))
   t82 = (v4996 ^ v4994)
   t83 = (v4998 * v4994)
   t84 = (v5009 >> 0x3c)
   t85 = (v5018 >> 0x20)
   t86 = (v5020 >> (zext<64>(extract<7:0>(v5011)) & 0x3f))
   t87 = (v5027 ^ v5005)
   t88 = (v5034 * v4994)
   t89 = (v5041 ^ v4947)
   t90 = (v5052 ^ v5045)
   t91 = concat(0x0, ((v5066 == 1) ? 0x1 : 0x0))
   t92 = (v5079 ^ v5077)
   t93 = (v5081 * v5077)
   t94 = (v5092 >> 0x3c)
   t95 = (v5101 >> 0x20)
   t96 = (v5103 >> (zext<64>(extract<7:0>(v5094)) & 0x3f))
   t97 = (v5110 ^ v5088)
   t98 = (v5117 * v5077)
   t99 = (v5124 ^ v4947)
  t100 = concat(0x0, ((v5157 == 1) ? 0x1 : 0x0))
  t101 = concat(0x0, ((v5157 == 0) ? 0x1 : 0x0))
  t102 = (v5061 | v4967)
  t103 = concat(0x0, ((v5778 == 0) ? 0x1 : 0x0))
  t104 = (v5839 | v5168)
  t105 = (v5846 | v5780)
  t106 = (v5853 | v5753)
  t107 = (v5867 * v5860)
  t108 = (v5815 + v5869)
  t109 = (v5946 & v5935)
  t110 = (v5944 >> 0x27)
  t111 = zext<?>(v5977)
  t112 = (v5978 << 0x27)
  t113 = (v5986 | v5948)
  t114 = (v6000 - v5993)
  t115 = (v6002 * v5860)
  t116 = (v5993 - v6054)
  t117 = (v6010 + v6056)
  t118 = (v4842 ^ v6402)
  t119 = (v6404 * v6402)
  t120 = (v6415 >> 0x3c)
  t121 = (v6424 >> 0x20)
  t122 = (v6426 >> (zext<64>(extract<7:0>(v6417)) & 0x3f))
  t123 = (v6433 ^ v6411)
  t124 = (v6440 * v6402)
  t125 = (v6447 ^ v4947)
  t126 = (v6535 + v6527)
  t127 = zext<?>(v6579)
  t128 = zext<?>(v6582)
  t129 = zext<?>(v6590)
  t130 = zext<?>(v6593)
  t131 = zext<?>(v6603)
  t132 = zext<?>(v6613)
  t133 = zext<?>(v6623)
  t134 = zext<?>(v6700)
  t135 = (v6894 + v6783)
  t136 = (v6907 + v6873)
  t137 = (v6858 + v6783)
  t138 = (v6873 + v6937)
  t139 = (v6970 ^ v6968)
  t140 = (v6972 * v6968)
  t141 = (v6983 >> 0x3c)
  t142 = (v6992 >> 0x20)
  t143 = (v6994 >> (zext<64>(extract<7:0>(v6985)) & 0x3f))
  t144 = (v7008 + v6960)
  t145 = (v7001 ^ v6979)
  t146 = (v7018 * v6968)
  t147 = (v7025 ^ v3549)
  t148 = (v7148 + v7098)
  t149 = concat(0x0, (0x1 | ((v5157 == 0) ? 0x1 : 0x0)))
  t150 = concat(0x0, ((0x1 | ((v5157 == 0) ? 0x1 : 0x0)) | ((v5778 == 0) ? 0x1 : 0x0)))
  t151 = concat(0x0, (((v5778 == 0) ? 0x1 : 0x0) | 0x1))
  t152 = zext<?>(v7891)
  t153 = (v7883 | v7892)
  t154 = (v7908 * v7901)
  t155 = (v7914 + v7910)
  t156 = (v7916 * v3821)
  t157 = concat(extract<63:8>(v7892), (v7890 | ((v5157 == 0) ? 0x1 : 0x0)))
  t158 = zext<?>(v7993)
  t159 = zext<?>(v7997)
  t160 = zext<?>(v8000)
  t161 = zext<?>(v8053)
  t162 = zext<?>(v8058)
  t163 = zext<?>(v8066)
  t164 = (v8086 * v8078)
  t165 = zext<?>(v8263)
  t166 = -(v8264)
  t167 = (v8286 + v6451)
  t168 = (v8296 + v6783)
  t169 = (v8288 + v8341)
  t170 = (v8298 + v8384)
  t171 = (v8412 + v6937)
  t172 = (v8414 + v8422)
  t173 = -(v8278)
  t174 = (v8694 * v8696)
  t175 = (v8797 * v8799)
  t176 = (v9056 + v9064)
  t177 = (v9086 + v9084)
  t178 = zext<?>(v9425)
  t179 = zext<?>(v9756)
  t180 = zext<?>(v9817)
  t181 = zext<?>(v9878)
  t182 = zext<?>(v9909)
  t183 = zext<?>(v10030)
  t184 = concat(v9437, v9438, v9439, v9440, v9441, v9442, v9443, v9444)
  t185 = (v10596 + v10657)
  t186 = (v11963 * v10466)
  t187 = (v11969 >> 0x21)
  t188 = (v12021 & v11999)
  t189 = zext<?>(v12046)
  t190 = zext<?>(v12063)
  t191 = zext<?>(v12093)
  t192 = zext<?>(v12101)
  t193 = (v12116 >> 0x3f)
  t194 = zext<?>(v12125)
  t195 = zext<?>(v12133)
  t196 = concat(extract<63:8>(v12134), (extract<7:0>(v12118) ^ extract<7:0>(v12101)))
  t197 = concat(extract<63:8>(v12134), ((extract<7:0>(v12118) ^ extract<7:0>(v12101)) & extract<7:0>(v12118)))
  t198 = concat(extract<63:8>(v12134), (((extract<7:0>(v12118) ^ extract<7:0>(v12101)) & extract<7:0>(v12118)) ^ extract<7:0>(v12101)))
  t199 = (v12083 << 0x21)
  t200 = (v12157 | v12031)
  t201 = (v12184 ^ v12182)
  t202 = (v12186 * v12182)
  t203 = (v12197 >> 0x3c)
  t204 = (v12206 >> 0x20)
  t205 = (v12208 >> (zext<64>(extract<7:0>(v12199)) & 0x3f))
  t206 = (v12224 ^ v12222)
  t207 = (v12226 * v12222)
  t208 = (v12237 >> 0x3c)
  t209 = (v12246 >> 0x20)
  t210 = (v12248 >> (zext<64>(extract<7:0>(v12239)) & 0x3f))
  t211 = (v12215 ^ v12193)
  t212 = (v12262 * v12182)
  t213 = (v12255 ^ v12233)
  t214 = (v12273 * v12222)
  t215 = (v12280 ^ v12269)
  t216 = (v12291 ^ v12284)
  t217 = (v12302 ^ v12300)
  t218 = (v12304 * v12300)
  t219 = (v12315 >> 0x3c)
  t220 = (v12324 >> 0x20)
  t221 = (v12326 >> (zext<64>(extract<7:0>(v12317)) & 0x3f))
  t222 = (v12333 ^ v12311)
  t223 = (v12340 * v12300)
  t224 = (v12347 ^ v12269)
  t225 = (v12358 ^ v12351)
  t226 = (v12360 | v12293)
  t227 = (v12164 ^ v12374)
  t228 = (v12376 * v12374)
  t229 = (v12387 >> 0x3c)
  t230 = (v12396 >> 0x20)
  t231 = (v12398 >> (zext<64>(extract<7:0>(v12389)) & 0x3f))
  t232 = (v12405 ^ v12383)
  t233 = (v12412 * v12374)
  t234 = (v12419 ^ v12269)
  t235 = (v12430 ^ v12423)
  t236 = (v12432 | v12367)
  t237 = concat(extract<63:8>(v12134), ~((((extract<7:0>(v12118) ^ extract<7:0>(v12101)) & extract<7:0>(v12118)) ^ extract<7:0>(v12101))))
  t238 = concat(extract<63:8>(v12439), ((v12444 == 0) ? 0x1 : 0x0))
  t239 = concat(extract<63:8>(v12439), (((v12444 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v12118) ^ extract<7:0>(v12101)) & extract<7:0>(v12118)) ^ extract<7:0>(v12101)))))
  t240 = concat(extract<63:8>(v12118), (extract<7:0>(v12118) ^ (((v12444 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v12118) ^ extract<7:0>(v12101)) & extract<7:0>(v12118)) ^ extract<7:0>(v12101))))))
  t241 = concat(extract<63:8>(v12118), ((extract<7:0>(v12118) ^ (((v12444 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v12118) ^ extract<7:0>(v12101)) & extract<7:0>(v12118)) ^ extract<7:0>(v12101))))) & extract<7:0>(v12118)))
  t242 = concat(extract<63:8>(v12118), (((extract<7:0>(v12118) ^ (((v12444 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v12118) ^ extract<7:0>(v12101)) & extract<7:0>(v12118)) ^ extract<7:0>(v12101))))) & extract<7:0>(v12118)) ^ (((v12444 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v12118) ^ extract<7:0>(v12101)) & extract<7:0>(v12118)) ^ extract<7:0>(v12101))))))
  t243 = zext<?>(v12479)
  t244 = (v11898 * v12480)
  t245 = (v12493 + v11938)
  t246 = (v12497 - v12517)
  t247 = (v12584 - v12580)
  t248 = (v12580 + v12559)
  t249 = (v12934 * v12480)
  t250 = (v12977 + v12963)
  t251 = (v12981 - v12973)
  t252 = (v13013 - v12999)
  t253 = (v13021 + v12961)
  t254 = (v13045 + v12999)
  t255 = (v13053 + v13061)
  t256 = (v13877 ^ v13873)
  t257 = (v13879 * v13873)
  t258 = (v13890 >> 0x3c)
  t259 = (v13899 >> 0x20)
  t260 = (v13901 >> (zext<64>(extract<7:0>(v13892)) & 0x3f))
  t261 = (v13908 ^ v13886)
  t262 = (v13923 * v13873)
  t263 = (v13936 ^ v13934)
  t264 = (v13940 * v13934)
  t265 = (v13951 >> 0x3c)
  t266 = (v13960 >> 0x20)
  t267 = (v13962 >> (zext<64>(extract<7:0>(v13953)) & 0x3f))
  t268 = (v13969 ^ v13947)
  t269 = (v13976 * v13934)
  t270 = (v13930 ^ v13983)
  t271 = (v13994 ^ v13987)
  t272 = (v13875 ^ v14003)
  t273 = (v14005 * v14003)
  t274 = (v14016 >> 0x3c)
  t275 = (v14025 >> 0x20)
  t276 = (v14027 >> (zext<64>(extract<7:0>(v14018)) & 0x3f))
  t277 = (v14034 ^ v14012)
  t278 = (v14041 * v14003)
  t279 = (v14048 ^ v13983)
  t280 = (v14061 ^ v14059)
  t281 = (v14065 * v14059)
  t282 = (v14076 >> 0x3c)
  t283 = (v14085 >> 0x20)
  t284 = (v14087 >> (zext<64>(extract<7:0>(v14078)) & 0x3f))
  t285 = (v14101 ^ v14052)
  t286 = (v14103 | v13996)
  t287 = (v14094 ^ v14072)
  t288 = (v14117 * v14059)
  t289 = (v14124 ^ v13983)
  t290 = (v14135 ^ v14128)
  t291 = concat(extract<63:8>(v14195), (v12478 & 0x1))
  t292 = zext<?>(v14232)
  t293 = (v14223 * v14233)
  t294 = (v14137 | v14110)
  t295 = concat(0x0, ((v14262 == 1) ? 0x1 : 0x0))
  t296 = (v14270 ^ v14272)
  t297 = (v14274 * v14272)
  t298 = (v14285 >> 0x3c)
  t299 = (v14294 >> 0x20)
  t300 = (v14296 >> (zext<64>(extract<7:0>(v14287)) & 0x3f))
  t301 = (v14303 ^ v14281)
  t302 = (v14310 * v14272)
  t303 = (v14317 ^ v13983)
  t304 = (v14339 - v14208)
  t305 = (v14341 - v14191)
  t306 = (v14349 - v14246)
  t307 = (v14365 + v14357)
  t308 = zext<?>(v14375)
  t309 = (v14367 * v14376)
  t310 = (v14246 + v14394)
  t311 = (v14398 + v14206)
  t312 = (v14419 - v14411)
  t313 = (v14824 - v14246)
  t314 = (v14832 - v14394)
  t315 = (v14840 - v14555)
  t316 = (v14856 + v14848)
  t317 = (v14866 + v14398)
  t318 = (v14874 + v14555)
  t319 = (v14890 + v14882)
  t320 = (v14966 * v10466)
  t321 = concat(extract<63:8>(v14927), 0x0)
  t322 = concat(extract<63:8>(v14848), ((v14262 == 0) ? 0x1 : 0x0))
  t323 = concat(extract<63:8>(v14848), (((v14262 == 0) ? 0x1 : 0x0) & 0xf2))
  t324 = concat(extract<63:8>(v14999), ~(v12478))
  t325 = concat(extract<63:8>(v14999), (~(v12478) & (((v14262 == 0) ? 0x1 : 0x0) & 0xf2)))
  t326 = zext<?>(v15018)
  t327 = (v15019 | v14953)
  t328 = (v14968 * v15021)
  t329 = (v15028 + v11965)
  t330 = (v15081 + v15079)
  t331 = (v15081 + v15125)
  t332 = (v15254 - v15149)
  t333 = (v15262 - v15149)
  t334 = (v15288 - v15149)
  t335 = (v15304 + v15149)
  t336 = (v15312 * v15344)
  t337 = (v15320 - v15346)
  t338 = (v15328 - v15346)
  t339 = (v15336 + v15346)
  t340 = (v15350 * v15374)
  t341 = (v15358 - v15376)
  t342 = (v15366 + v15376)
  t343 = (v15396 + v15388)
  t344 = (v15398 + v15408)
  t345 = (v15498 | v15374)
  t346 = (v15500 | v15518)
  t347 = (v15520 | v15344)
  t348 = (v15534 * v15424)
  t349 = (v15541 + v15420)
  t350 = (v15840 * v14233)
  t351 = (v15856 - v15888)
  t352 = -(v15888)
  t353 = (v15880 + v15888)
  t354 = (v15892 * v14376)
  t355 = (v15900 - v15916)
  t356 = (v15908 + v15916)
  t357 = (v15936 + v15928)
  t358 = (v15938 + v15948)
  t359 = (v16254 * v16270)
  t360 = (v16109 + v16272)
  t361 = (v16262 - v16272)
  t362 = (v16018 + v16276)
  t363 = (v16300 - v16276)
  t364 = (v16284 * v16310)
  t365 = (v16292 + v16312)
  t366 = (v16302 - v16312)
  t367 = (v16332 + v16316)
  t368 = (v16441 * v16270)
  t369 = (v16453 - v16449)
  t370 = (v16449 + v16429)
  t371 = (v16414 - v16477)
  t372 = (v16469 * v16310)
  t373 = (v16461 + v16493)
  t374 = (v16507 - v16493)
  t375 = (v16517 + v16499)
  t376 = (v16556 + v16552)
  t377 = (v16552 - v16566)
  t378 = (v16578 + v16570)
  t379 = (v16570 + v16590)
  t380 = (v16592 + v16570)
  t381 = (v16558 - v16566)
  t382 = (v16610 - v16606)
  t383 = (v16566 + v16546)
  t384 = (v16596 - v16606)
  t385 = (v16598 - v16606)
  t386 = (v16626 + v16606)
  t387 = (v16634 * v16270)
  t388 = (v16642 - v16658)
  t389 = (v16670 - v16658)
  t390 = (v16650 + v16658)
  t391 = (v16662 * v16497)
  t392 = (v16672 - v16688)
  t393 = (v16680 + v16688)
  t394 = (v16700 + v16708)
  t395 = zext<?>(v17134)
  t396 = zext<?>(v17194)
  t397 = zext<?>(v17204)
  t398 = (v17354 * v17362)
  t399 = (v17368 - v17344)
  t400 = (v17370 - v17364)
  t401 = (v17388 + v17386)
  t402 = (v17398 + v17364)
  t403 = (v17414 + v17406)
  t404 = (v17390 * v17192)
  t405 = (v17416 + v17424)
  t406 = (v17513 * v17362)
  t407 = (v17503 - v17521)
  t408 = (v17533 + v17525)
  t409 = (v17535 * v17192)
  t410 = (v17525 - v17543)
  t411 = (v17555 + v17547)
  t412 = (v17577 + v17521)
  t413 = (v17585 + v17543)
  t414 = (v17593 + v17565)
  t415 = (v17609 + v17601)
  t416 = (v17611 + v14927)
  t417 = extract<63:56>(v2059)
  t418 = extract<55:48>(v2059)
  t419 = extract<47:40>(v2059)
  t420 = extract<39:32>(v2059)
  t421 = extract<31:24>(v2059)
  t422 = extract<23:16>(v2059)
  t423 = extract<15:8>(v2059)
  t424 = extract<63:56>(v2050)
  t425 = extract<55:48>(v2050)
  t426 = extract<47:40>(v2050)
  t427 = extract<39:32>(v2050)
  t428 = extract<31:24>(v2050)
  t429 = extract<23:16>(v2050)
  t430 = extract<15:8>(v2050)
  t431 = extract<63:56>(v2056)
  t432 = extract<55:48>(v2056)
  t433 = extract<47:40>(v2056)
  t434 = extract<39:32>(v2056)
  t435 = extract<31:24>(v2056)
  t436 = extract<23:16>(v2056)
  t437 = extract<15:8>(v2056)
  t438 = extract<63:56>(v2048)
  t439 = extract<55:48>(v2048)
  t440 = extract<47:40>(v2048)
  t441 = extract<39:32>(v2048)
  t442 = extract<31:24>(v2048)
  t443 = extract<23:16>(v2048)
  t444 = extract<15:8>(v2048)
  t445 = extract<63:56>(v2049)
  t446 = extract<55:48>(v2049)
  t447 = extract<47:40>(v2049)
  t448 = extract<39:32>(v2049)
  t449 = extract<31:24>(v2049)
  t450 = extract<23:16>(v2049)
  t451 = extract<15:8>(v2049)
  t452 = extract<63:56>(v2055)
  t453 = extract<55:48>(v2055)
  t454 = extract<47:40>(v2055)
  t455 = extract<39:32>(v2055)
  t456 = extract<31:24>(v2055)
  t457 = extract<23:16>(v2055)
  t458 = extract<15:8>(v2055)
  t459 = extract<63:56>(v2054)
  t460 = extract<55:48>(v2054)
  t461 = extract<47:40>(v2054)
  t462 = extract<39:32>(v2054)
  t463 = extract<31:24>(v2054)
  t464 = extract<23:16>(v2054)
  t465 = extract<15:8>(v2054)
  t466 = extract<63:56>(v2051)
  t467 = extract<55:48>(v2051)
  t468 = extract<47:40>(v2051)
  t469 = extract<39:32>(v2051)
  t470 = extract<31:24>(v2051)
  t471 = extract<23:16>(v2051)
  t472 = extract<15:8>(v2051)
  t473 = extract<63:56>(v2247)
  t474 = extract<55:48>(v2247)
  t475 = extract<47:40>(v2247)
  t476 = extract<39:32>(v2247)
  t477 = extract<31:24>(v2247)
  t478 = extract<23:16>(v2247)
  t479 = extract<15:8>(v2247)
  t480 = extract<63:56>(v2058)
  t481 = extract<55:48>(v2058)
  t482 = extract<47:40>(v2058)
  t483 = extract<39:32>(v2058)
  t484 = extract<31:24>(v2058)
  t485 = extract<23:16>(v2058)
  t486 = extract<15:8>(v2058)
  t487 = extract<63:56>(v2053)
  t488 = extract<55:48>(v2053)
  t489 = extract<47:40>(v2053)
  t490 = extract<39:32>(v2053)
  t491 = extract<31:24>(v2053)
  t492 = extract<23:16>(v2053)
  t493 = extract<15:8>(v2053)
  t494 = extract<63:56>(v2057)
  t495 = extract<55:48>(v2057)
  t496 = extract<47:40>(v2057)
  t497 = extract<39:32>(v2057)
  t498 = extract<31:24>(v2057)
  t499 = extract<23:16>(v2057)
  t500 = extract<15:8>(v2057)
  t501 = extract<63:56>(v3274)
  t502 = extract<55:48>(v3274)
  t503 = extract<47:40>(v3274)
  t504 = extract<39:32>(v3274)
  t505 = extract<31:24>(v3274)
  t506 = extract<23:16>(v3274)
  t507 = extract<15:8>(v3274)
  t508 = (v3289 - v3280)
  t509 = extract<31:0>(v3309)
  t510 = (v3324 + zext<?>(v3318))
  t511 = extract<63:56>(v3352)
  t512 = extract<55:48>(v3352)
  t513 = extract<47:40>(v3352)
  t514 = extract<39:32>(v3352)
  t515 = extract<31:24>(v3352)
  t516 = extract<23:16>(v3352)
  t517 = extract<15:8>(v3352)
  t518 = ((extract<31:0>(v3309) + 0xffffffff) + 0x1)
  t519 = extract<63:56>(v3504)
  t520 = extract<55:48>(v3504)
  t521 = extract<47:40>(v3504)
  t522 = extract<39:32>(v3504)
  t523 = extract<31:24>(v3504)
  t524 = extract<23:16>(v3504)
  t525 = extract<15:8>(v3504)
  t526 = extract<63:56>(v3549)
  t527 = extract<55:48>(v3549)
  t528 = extract<47:40>(v3549)
  t529 = extract<39:32>(v3549)
  t530 = extract<31:24>(v3549)
  t531 = extract<23:16>(v3549)
  t532 = extract<15:8>(v3549)
  t533 = extract<63:56>(v3780)
  t534 = extract<55:48>(v3780)
  t535 = extract<47:40>(v3780)
  t536 = extract<39:32>(v3780)
  t537 = extract<31:24>(v3780)
  t538 = extract<23:16>(v3780)
  t539 = extract<15:8>(v3780)
  t540 = extract<63:56>(v3806)
  t541 = extract<55:48>(v3806)
  t542 = extract<47:40>(v3806)
  t543 = extract<39:32>(v3806)
  t544 = extract<31:24>(v3806)
  t545 = extract<23:16>(v3806)
  t546 = extract<15:8>(v3806)
  t547 = extract<63:56>(v3821)
  t548 = extract<55:48>(v3821)
  t549 = extract<47:40>(v3821)
  t550 = extract<39:32>(v3821)
  t551 = extract<31:24>(v3821)
  t552 = extract<23:16>(v3821)
  t553 = extract<15:8>(v3821)
  t554 = extract<63:56>(v3834)
  t555 = extract<55:48>(v3834)
  t556 = extract<47:40>(v3834)
  t557 = extract<39:32>(v3834)
  t558 = extract<31:24>(v3834)
  t559 = extract<23:16>(v3834)
  t560 = extract<15:8>(v3834)
  t561 = extract<63:56>(v3847)
  t562 = extract<55:48>(v3847)
  t563 = extract<47:40>(v3847)
  t564 = extract<39:32>(v3847)
  t565 = extract<31:24>(v3847)
  t566 = extract<23:16>(v3847)
  t567 = extract<15:8>(v3847)
  t568 = extract<63:56>(v3873)
  t569 = extract<55:48>(v3873)
  t570 = extract<47:40>(v3873)
  t571 = extract<39:32>(v3873)
  t572 = extract<31:24>(v3873)
  t573 = extract<23:16>(v3873)
  t574 = extract<15:8>(v3873)
  t575 = extract<63:56>(v3886)
  t576 = extract<55:48>(v3886)
  t577 = extract<47:40>(v3886)
  t578 = extract<39:32>(v3886)
  t579 = extract<31:24>(v3886)
  t580 = extract<23:16>(v3886)
  t581 = extract<15:8>(v3886)
  t582 = extract<63:56>(v3912)
  t583 = extract<55:48>(v3912)
  t584 = extract<47:40>(v3912)
  t585 = extract<39:32>(v3912)
  t586 = extract<31:24>(v3912)
  t587 = extract<23:16>(v3912)
  t588 = extract<15:8>(v3912)
  t589 = (v3968 - v3975)
  t590 = (extract<31:0>(v4066) & extract<31:0>(v3723))
  t591 = extract<63:56>(v4076)
  t592 = extract<55:48>(v4076)
  t593 = extract<47:40>(v4076)
  t594 = extract<39:32>(v4076)
  t595 = extract<31:24>(v4068)
  t596 = extract<23:16>(v4068)
  t597 = extract<15:8>(v4068)
  t598 = (v4786 - v4738)
  t599 = (extract<31:0>(v4772) + zext<?>(v4795))
  t600 = ((v4801 + 0xffffffff) + 0x1)
  t601 = extract<63:56>(v4967)
  t602 = extract<55:48>(v4967)
  t603 = extract<47:40>(v4967)
  t604 = extract<39:32>(v4967)
  t605 = extract<31:24>(v4967)
  t606 = extract<23:16>(v4967)
  t607 = extract<15:8>(v4967)
  t608 = extract<31:0>(v4985)
  t609 = extract<31:0>(v5068)
  t610 = (v5128 - v5135)
  t611 = extract<31:0>(v5159)
  t612 = (extract<31:0>(v5955) + zext<?>(v5971))
  t613 = extract<63:56>(v6451)
  t614 = extract<55:48>(v6451)
  t615 = extract<47:40>(v6451)
  t616 = extract<39:32>(v6451)
  t617 = extract<31:24>(v6451)
  t618 = extract<23:16>(v6451)
  t619 = extract<15:8>(v6451)
  t620 = (0x1 & v6579)
  t621 = (v6582 & v6590)
  t622 = (v6603 & v6590)
  t623 = (v6590 & v6579)
  t624 = extract<63:56>(v6783)
  t625 = extract<55:48>(v6783)
  t626 = extract<47:40>(v6783)
  t627 = extract<39:32>(v6783)
  t628 = extract<31:24>(v6783)
  t629 = extract<23:16>(v6783)
  t630 = extract<15:8>(v6783)
  t631 = extract<63:56>(v6937)
  t632 = extract<55:48>(v6937)
  t633 = extract<47:40>(v6937)
  t634 = extract<39:32>(v6937)
  t635 = extract<31:24>(v6937)
  t636 = extract<23:16>(v6937)
  t637 = extract<15:8>(v6937)
  t638 = extract<63:56>(v7029)
  t639 = extract<55:48>(v7029)
  t640 = extract<47:40>(v7029)
  t641 = extract<39:32>(v7029)
  t642 = extract<31:24>(v7029)
  t643 = extract<23:16>(v7029)
  t644 = extract<15:8>(v7029)
  t645 = (((v5778 == 0) ? 0x1 : 0x0) | 0x1)
  t646 = zext<?>(v7890)
  t647 = extract<63:56>(v7924)
  t648 = extract<55:48>(v7924)
  t649 = extract<47:40>(v7924)
  t650 = extract<39:32>(v7924)
  t651 = extract<31:24>(v7924)
  t652 = extract<23:16>(v7924)
  t653 = extract<15:8>(v7924)
  t654 = ((0x1 | ((v5157 == 0) ? 0x1 : 0x0)) | ((v5778 == 0) ? 0x1 : 0x0))
  t655 = zext<?>(v7992)
  t656 = zext<?>(v7996)
  t657 = (v7993 & v7997)
  t658 = extract<63:56>(v8001)
  t659 = extract<55:48>(v8001)
  t660 = extract<47:40>(v8001)
  t661 = extract<39:32>(v8001)
  t662 = extract<31:24>(v8000)
  t663 = extract<23:16>(v8000)
  t664 = extract<15:8>(v8000)
  t665 = (v7890 | ((v5157 == 0) ? 0x1 : 0x0))
  t666 = zext<?>(v8052)
  t667 = (0xf5 & v8000)
  t668 = (v8058 & v8053)
  t669 = extract<63:56>(v8097)
  t670 = extract<55:48>(v8097)
  t671 = extract<47:40>(v8097)
  t672 = extract<39:32>(v8097)
  t673 = extract<31:24>(v8097)
  t674 = extract<23:16>(v8097)
  t675 = extract<15:8>(v8097)
  t676 = extract<31:0>(v3873)
  t677 = extract<63:56>(v8979)
  t678 = extract<55:48>(v8979)
  t679 = extract<47:40>(v8979)
  t680 = extract<39:32>(v8979)
  t681 = concat(v9023, v9024, v9025, v9026, v9027, v9028, v9029, v9030, v8988, v8989, v8990, v8991, v8992, v8993, v8994, v8995)
  t682 = concat(v8106, v8107, v8108, v8109, v8110, v8111, v8112, v8113, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t683 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v7929, v7930, v7931, v7932, v7933, v7934, v7935, v7936)
  t684 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v2305, v2306, v2307, v2308, v2309, v2310, v2311, v2312)
  t685 = concat(v2294, v2295, v2296, v2297, v2298, v2299, v2300, v2301, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t686 = concat(v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t687 = extract<63:56>(v9335)
  t688 = extract<55:48>(v9335)
  t689 = extract<47:40>(v9335)
  t690 = extract<39:32>(v9335)
  t691 = extract<31:24>(v9335)
  t692 = extract<23:16>(v9335)
  t693 = extract<15:8>(v9335)
  t694 = extract<63:56>(v10466)
  t695 = extract<55:48>(v10466)
  t696 = extract<47:40>(v10466)
  t697 = extract<39:32>(v10466)
  t698 = extract<31:24>(v10466)
  t699 = extract<23:16>(v10466)
  t700 = extract<15:8>(v10466)
  t701 = extract<63:56>(v10672)
  t702 = extract<55:48>(v10672)
  t703 = extract<47:40>(v10672)
  t704 = extract<39:32>(v10672)
  t705 = extract<31:24>(v10672)
  t706 = extract<23:16>(v10672)
  t707 = extract<15:8>(v10672)
  t708 = extract<63:56>(v11965)
  t709 = extract<55:48>(v11965)
  t710 = extract<47:40>(v11965)
  t711 = extract<39:32>(v11965)
  t712 = extract<31:24>(v11965)
  t713 = extract<23:16>(v11965)
  t714 = extract<15:8>(v11965)
  t715 = (extract<31:0>(v11971) + zext<?>(v12040))
  t716 = ((v12046 + 0xffffffff) + 0x1)
  t717 = (v12063 >> 0x1e)
  t718 = (v12093 & 0x1)
  t719 = extract<31:0>(v12118)
  t720 = (((extract<7:0>(v12118) ^ (((v12444 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v12118) ^ extract<7:0>(v12101)) & extract<7:0>(v12118)) ^ extract<7:0>(v12101))))) & extract<7:0>(v12118)) ^ (((v12444 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v12118) ^ extract<7:0>(v12101)) & extract<7:0>(v12118)) ^ extract<7:0>(v12101)))))
  t721 = zext<?>(v12478)
  t722 = extract<63:56>(v12480)
  t723 = extract<55:48>(v12480)
  t724 = extract<47:40>(v12480)
  t725 = extract<39:32>(v12480)
  t726 = extract<31:24>(v12479)
  t727 = extract<23:16>(v12479)
  t728 = extract<15:8>(v12479)
  t729 = extract<63:56>(v13065)
  t730 = extract<55:48>(v13065)
  t731 = extract<47:40>(v13065)
  t732 = extract<39:32>(v13065)
  t733 = extract<31:24>(v13065)
  t734 = extract<23:16>(v13065)
  t735 = extract<15:8>(v13065)
  t736 = (v12478 & 0x1)
  t737 = zext<?>(v14231)
  t738 = extract<63:56>(v14233)
  t739 = extract<55:48>(v14233)
  t740 = extract<47:40>(v14233)
  t741 = extract<39:32>(v14233)
  t742 = extract<31:24>(v14232)
  t743 = extract<23:16>(v14232)
  t744 = extract<15:8>(v14232)
  t745 = ((v14262 == 0) ? 0x1 : 0x0)
  t746 = extract<63:56>(v14321)
  t747 = extract<55:48>(v14321)
  t748 = extract<47:40>(v14321)
  t749 = extract<39:32>(v14321)
  t750 = extract<31:24>(v14321)
  t751 = extract<23:16>(v14321)
  t752 = extract<15:8>(v14321)
  t753 = (extract<31:0>(v14264) & 0x1)
  t754 = extract<63:56>(v14376)
  t755 = extract<55:48>(v14376)
  t756 = extract<47:40>(v14376)
  t757 = extract<39:32>(v14376)
  t758 = extract<31:24>(v14375)
  t759 = extract<23:16>(v14375)
  t760 = extract<15:8>(v14375)
  t761 = extract<63:56>(v14398)
  t762 = extract<55:48>(v14398)
  t763 = extract<47:40>(v14398)
  t764 = extract<39:32>(v14398)
  t765 = extract<31:24>(v14398)
  t766 = extract<23:16>(v14398)
  t767 = extract<15:8>(v14398)
  t768 = extract<63:56>(v14927)
  t769 = extract<55:48>(v14927)
  t770 = extract<47:40>(v14927)
  t771 = extract<39:32>(v14927)
  t772 = extract<31:24>(v14927)
  t773 = extract<23:16>(v14927)
  t774 = extract<15:8>(v14927)
  t775 = (~(v12478) & (((v14262 == 0) ? 0x1 : 0x0) & 0xf2))
  t776 = zext<?>(v15017)
  t777 = extract<63:56>(v15450)
  t778 = extract<55:48>(v15450)
  t779 = extract<47:40>(v15450)
  t780 = extract<39:32>(v15450)
  t781 = extract<31:24>(v15450)
  t782 = extract<23:16>(v15450)
  t783 = extract<15:8>(v15450)
  t784 = extract<63:56>(v15032)
  t785 = extract<55:48>(v15032)
  t786 = extract<47:40>(v15032)
  t787 = extract<39:32>(v15032)
  t788 = extract<31:24>(v15032)
  t789 = extract<23:16>(v15032)
  t790 = extract<15:8>(v15032)
  t791 = extract<63:56>(v15412)
  t792 = extract<55:48>(v15412)
  t793 = extract<47:40>(v15412)
  t794 = extract<39:32>(v15412)
  t795 = extract<31:24>(v15412)
  t796 = extract<23:16>(v15412)
  t797 = extract<15:8>(v15412)
  t798 = extract<63:56>(v15500)
  t799 = extract<55:48>(v15500)
  t800 = extract<47:40>(v15500)
  t801 = extract<39:32>(v15500)
  t802 = extract<31:24>(v15500)
  t803 = extract<23:16>(v15500)
  t804 = extract<15:8>(v15500)
  t805 = extract<63:56>(v15545)
  t806 = extract<55:48>(v15545)
  t807 = extract<47:40>(v15545)
  t808 = extract<39:32>(v15545)
  t809 = extract<31:24>(v15545)
  t810 = extract<23:16>(v15545)
  t811 = extract<15:8>(v15545)
  t812 = extract<63:56>(v15952)
  t813 = extract<55:48>(v15952)
  t814 = extract<47:40>(v15952)
  t815 = extract<39:32>(v15952)
  t816 = extract<31:24>(v15952)
  t817 = extract<23:16>(v15952)
  t818 = extract<15:8>(v15952)
  t819 = extract<63:56>(v16336)
  t820 = extract<55:48>(v16336)
  t821 = extract<47:40>(v16336)
  t822 = extract<39:32>(v16336)
  t823 = extract<31:24>(v16336)
  t824 = extract<23:16>(v16336)
  t825 = extract<15:8>(v16336)
  t826 = extract<63:56>(v16523)
  t827 = extract<55:48>(v16523)
  t828 = extract<47:40>(v16523)
  t829 = extract<39:32>(v16523)
  t830 = extract<31:24>(v16523)
  t831 = extract<23:16>(v16523)
  t832 = extract<15:8>(v16523)
  t833 = extract<63:56>(v16712)
  t834 = extract<55:48>(v16712)
  t835 = extract<47:40>(v16712)
  t836 = extract<39:32>(v16712)
  t837 = extract<31:24>(v16712)
  t838 = extract<23:16>(v16712)
  t839 = extract<15:8>(v16712)
  t840 = (v12479 & 0x1)
  t841 = (0x1 | v14375)
  t842 = (v17134 | v17194)
  t843 = extract<63:56>(v17428)
  t844 = extract<55:48>(v17428)
  t845 = extract<47:40>(v17428)
  t846 = extract<39:32>(v17428)
  t847 = extract<31:24>(v17428)
  t848 = extract<23:16>(v17428)
  t849 = extract<15:8>(v17428)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180150297: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1811d9baf: mov rbp, rsp
    rbp = v2770;

    // 0x1811d9bb9: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x1811d9bc1: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1811d9bc9: mov r14, r12
    r14 = v2673;

    // 0x1811d9bfc: mov rdi, rdx
    rdi = v2838;

    // 0x1811d9c09: mov rax, rcx
    rax = v2844;

    // 0x1811d9c20: mov r8, rdi
    r8 = v2840;

    // 0x1811d9c2a: add r9, rdx
    r9 = v2889;

    // 0x1811d9c5c: mov rax, rcx
    rax = v2844;

    // 0x1811d9c76: add rdi, rdx
    rdi = v2979;

    // 0x1811d9c8a: mov rax, rcx
    rax = v2844;

    // 0x1811d9ca4: add rdi, rdx
    rdi = v3039;

    // 0x1811d9cb8: mov rax, rcx
    rax = v2844;

    // 0x1811d9cd2: add r11, rdx
    r11 = v3099;

    // 0x1811d9ce2: mov rax, rcx
    rax = v2844;

    // 0x1811d9cfc: add rbx, rdx
    rbx = v3148;

    // 0x1811d9d2b: add r9, rax
    r9 = v3217;

    // 0x1811d9d2e: mov rax, r10
    rax = v2792;

    // 0x1811d9d4c: mov rdx, qword ptr [r14 + 0xc8]
    rdx = v2051;

    // 0x1811d9d5d: mov rax, rdx
    rax = v3274;

    // 0x1811d9d60: and rax, r8
    rax = t1;

    // 0x1811d9d63: lea rcx, [rdx + 8]
    rcx = t2;

    // 0x1811d9d67: and rcx, r8
    rcx = t3;

    // 0x1811d9d6a: mov rsi, rdx
    rsi = v3274;

    // 0x1811d9d74: shr rsi, 0x27
    rsi = t4;

    // 0x1811d9d7b: mov r10d, esi
    r10 = t5;

    // 0x1811d9d7e: adc r10d, 0
    r10 = t6;

    // 0x1811d9d82: shl r10, 0x27
    r10 = t7;

    // 0x1811d9d86: or r10, rcx
    r10 = t8;

    // 0x1811d9d90: sub rcx, r10
    rcx = t9;

    // 0x1811d9d9e: mov rcx, r15
    rcx = v3371;

    // 0x1811d9da8: mov rcx, r15
    rcx = v3371;

    // 0x1811d9db1: sub rdx, r15
    rdx = v3274;

    // 0x1811d9db4: mov rdi, r15
    rdi = v3371;

    // 0x1811d9dc3: adc esi, -1
    rsi = t10;

    // 0x1811d9dc6: sub esi, edi
    rsi = t10;

    // 0x1811d9dc8: and rdx, r8
    rdx = t11;

    // 0x1811d9dce: adc esi, 0
    rsi = t10;

    // 0x1811d9dd1: shl rsi, 0x27
    rsi = t12;

    // 0x1811d9dd5: or rsi, rdx
    rsi = t13;

    // 0x1811d9de2: mov rdx, rsi
    rdx = v3493;

    // 0x1811d9de5: mov rdi, rsi
    rdi = v3493;

    // 0x1811d9de8: xor rdx, rax
    rdx = t14;

    // 0x1811d9deb: imul rdx, rax
    rdx = t15;

    // 0x1811d9def: mov rcx, rdx
    rcx = v3513;

    // 0x1811d9df2: shr rcx, 0x3c
    rcx = t16;

    // 0x1811d9df6: mov r8, rdx
    r8 = v3513;

    // 0x1811d9df9: shr r8, 0x20
    r8 = t17;

    // 0x1811d9dfd: shr r8, cl
    r8 = t18;

    // 0x1811d9e00: xor r8, rdx
    r8 = t19;

    // 0x1811d9e03: imul r8, rax
    r8 = t20;

    // 0x1811d9e11: mov rdx, rsi
    rdx = v3493;

    // 0x1811d9e14: xor rdx, rax
    rdx = t21;

    // 0x1811d9e17: imul rdx, rax
    rdx = t22;

    // 0x1811d9e1b: mov rcx, rdx
    rcx = v3564;

    // 0x1811d9e1e: shr rcx, 0x3c
    rcx = t23;

    // 0x1811d9e22: mov rsi, rdx
    rsi = v3564;

    // 0x1811d9e25: shr rsi, 0x20
    rsi = t24;

    // 0x1811d9e29: shr rsi, cl
    rsi = t25;

    // 0x1811d9e2c: xor rsi, rdx
    rsi = t26;

    // 0x1811d9e2f: imul rsi, rax
    rsi = t27;

    // 0x1811d9e33: xor rsi, r8
    rsi = t28;

    // 0x1811d9e40: xor rax, rsi
    rax = t29;

    // 0x1811d9e4d: mov rsi, rdi
    rsi = v3504;

    // 0x1811d9e57: xor rsi, rdx
    rsi = t30;

    // 0x1811d9e5a: imul rsi, rdx
    rsi = t31;

    // 0x1811d9e5e: mov rcx, rsi
    rcx = v3642;

    // 0x1811d9e61: shr rcx, 0x3c
    rcx = t32;

    // 0x1811d9e65: mov r14, rsi
    r14 = v3642;

    // 0x1811d9e68: shr r14, 0x20
    r14 = t33;

    // 0x1811d9e6c: shr r14, cl
    r14 = t34;

    // 0x1811d9e6f: xor r14, rsi
    r14 = t35;

    // 0x1811d9e72: imul r14, rdx
    r14 = t36;

    // 0x1811d9e76: xor r14, r8
    r14 = t37;

    // 0x1811d9e8a: xor rcx, r14
    rcx = t38;

    // 0x1811d9e8f: or rcx, rax
    rcx = t39;

    // 0x1811d9e92: sete sil
    rsi = t40;

    // 0x1811d9ea0: mov rdx, rdi
    rdx = v3504;

    // 0x1811d9ea3: xor rdx, rax
    rdx = t41;

    // 0x1811d9ea6: imul rdx, rax
    rdx = t42;

    // 0x1811d9eaa: mov rcx, rdx
    rcx = v3736;

    // 0x1811d9ead: shr rcx, 0x3c
    rcx = t43;

    // 0x1811d9eb1: mov rax, rdx
    rax = v3736;

    // 0x1811d9eb4: shr rax, 0x20
    rax = t44;

    // 0x1811d9eb8: shr rax, cl
    rax = t45;

    // 0x1811d9ebb: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2796;

    // 0x1811d9ec2: mov r14, qword ptr [rcx]
    r14 = v2710;

    // 0x1811d9ecc: mov r14, qword ptr [rcx + 8]
    r14 = v2059;

    // 0x1811d9ed7: mov r14, qword ptr [rcx + 0x50]
    r14 = v2234;

    // 0x1811d9ee2: mov rdi, qword ptr [rcx + 0x78]
    rdi = v2048;

    // 0x1811d9eea: mov r14, qword ptr [rcx + 0x80]
    r14 = v2049;

    // 0x1811d9ef1: mov r13, qword ptr [rcx + 0xa0]
    r13 = v2055;

    // 0x1811d9eff: mov r13, qword ptr [rcx + 0xb8]
    r13 = v2054;

    // 0x1811d9f0d: mov r13, qword ptr [rcx + 0xf0]
    r13 = v2247;

    // 0x1811d9f29: mov r13, qword ptr [rcx + 0x120]
    r13 = v2058;

    // 0x1811d9f37: mov r13, qword ptr [rcx + 0x138]
    r13 = v2053;

    // 0x1811d9f45: mov rdi, qword ptr [rcx + 0x170]
    rdi = v2411;

    // 0x1811d9f50: mov r13, qword ptr [rcx + 0x178]
    r13 = v2057;

    // 0x1811d9f76: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2897;

    // 0x1811d9f7a: mov r13, qword ptr [rbp - 0x18]
    r13 = v2927;

    // 0x1811d9f82: xor rax, rdx
    rax = t46;

    // 0x1811d9f8f: imul rax, rcx
    rax = t47;

    // 0x1811d9f93: xor rax, r8
    rax = t48;

    // 0x1811d9fad: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2987;

    // 0x1811d9fc6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3047;

    // 0x1811da019: sete al
    rax = t49;

    // 0x1811da01c: and eax, esi
    rax = t50;

    // 0x1811da01e: mov rcx, rax
    rcx = v4069;

    // 0x1811da021: mov r11, qword ptr [rbp - 0x38]
    r11 = v2792;

    // 0x1811da025: sub r10, r11
    r10 = t51;

    // 0x1811da028: sub r10, r12
    r10 = t52;

    // 0x1811da035: add rax, r10
    rax = t53;

    // 0x1811da038: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3352;

    // 0x1811da03c: imul rsi, rcx
    rsi = t54;

    // 0x1811da040: mov rbx, rcx
    rbx = v4076;

    // 0x1811da047: add rax, rsi
    rax = t55;

    // 0x1811da04a: mov r10, qword ptr [rbp - 0x68]
    r10 = v2840;

    // 0x1811da055: add r12, rax
    r12 = v4139;

    // 0x1811da070: mov r8, qword ptr [rbp - 0x60]
    r8 = v2794;

    // 0x1811da077: mov rcx, r9
    rcx = v4157;

    // 0x1811da08e: mov r12, r9
    r12 = v4157;

    // 0x1811da0a2: or rcx, rsi
    rcx = v4183;

    // 0x1811da0ac: mov rsi, rax
    rsi = v4231;

    // 0x1811da0b2: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3235;

    // 0x1811da0c9: imul rsi, rbx
    rsi = t56;

    // 0x1811da0cd: add rcx, rsi
    rcx = t57;

    // 0x1811da0d7: add rdx, rcx
    rdx = v4287;

    // 0x1811da0eb: mov rdi, r9
    rdi = v4157;

    // 0x1811da0ee: sub rax, r9
    rax = v4231;

    // 0x1811da0f8: mov rcx, r9
    rcx = v4157;

    // 0x1811da101: sub r15, r9
    r15 = v3371;

    // 0x1811da10c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3420;

    // 0x1811da121: or rcx, r15
    rcx = v4395;

    // 0x1811da12e: mov r9, rcx
    r9 = v4425;

    // 0x1811da131: mov rbx, rcx
    rbx = v4425;

    // 0x1811da134: xor r9, r8
    r9 = v4432;

    // 0x1811da13b: mov rcx, r9
    rcx = v4445;

    // 0x1811da142: mov rsi, r9
    rsi = v4445;

    // 0x1811da156: mov r11, rbx
    r11 = v4436;

    // 0x1811da159: mov r15, rbx
    r15 = v4436;

    // 0x1811da15c: xor r11, r10
    r11 = v4474;

    // 0x1811da163: mov rcx, r11
    rcx = v4487;

    // 0x1811da16a: mov rbx, r11
    rbx = v4487;

    // 0x1811da1b2: mov r8, r15
    r8 = v4478;

    // 0x1811da1b9: xor r8, rsi
    r8 = v4595;

    // 0x1811da1c0: mov rcx, r8
    rcx = v4617;

    // 0x1811da1c7: mov r9, r8
    r9 = v4617;

    // 0x1811da21c: mov rcx, r14
    rcx = v3819;

    // 0x1811da21f: and rcx, r13
    rcx = t58;

    // 0x1811da222: mov rdx, r8
    rdx = v4701;

    // 0x1811da22b: mov rsi, r14
    rsi = v3819;

    // 0x1811da22e: sub rsi, r8
    rsi = v4762;

    // 0x1811da231: shr r14, 0x27
    r14 = t59;

    // 0x1811da239: and rsi, r13
    rsi = t60;

    // 0x1811da23f: adc r14d, 0
    r14 = t61;

    // 0x1811da247: adc r14d, -1
    r14 = t62;

    // 0x1811da24b: sub r14d, r8d
    r14 = t62;

    // 0x1811da24e: shl r14, 0x27
    r14 = t63;

    // 0x1811da252: or r14, rsi
    r14 = t64;

    // 0x1811da25f: mov r8, r14
    r8 = v4842;

    // 0x1811da262: xor r8, rsi
    r8 = t65;

    // 0x1811da265: imul r8, rsi
    r8 = t66;

    // 0x1811da269: mov rcx, r8
    rcx = v4860;

    // 0x1811da26c: shr rcx, 0x3c
    rcx = t67;

    // 0x1811da270: mov rdx, r8
    rdx = v4860;

    // 0x1811da273: shr rdx, 0x20
    rdx = t68;

    // 0x1811da277: shr rdx, cl
    rdx = t69;

    // 0x1811da27a: xor rdx, r8
    rdx = t70;

    // 0x1811da287: mov r9, r14
    r9 = v4842;

    // 0x1811da28a: xor r9, r8
    r9 = t71;

    // 0x1811da28d: imul r9, r8
    r9 = t72;

    // 0x1811da291: mov rcx, r9
    rcx = v4907;

    // 0x1811da294: shr rcx, 0x3c
    rcx = t73;

    // 0x1811da298: mov r10, r9
    r10 = v4907;

    // 0x1811da29b: shr r10, 0x20
    r10 = t74;

    // 0x1811da29f: shr r10, cl
    r10 = t75;

    // 0x1811da2a2: imul rdx, rsi
    rdx = t76;

    // 0x1811da2a6: xor r10, r9
    r10 = t77;

    // 0x1811da2a9: imul r10, r8
    r10 = t78;

    // 0x1811da2ad: xor rdx, r10
    rdx = t79;

    // 0x1811da2bc: xor rax, rdx
    rax = t80;

    // 0x1811da2c6: sete cl
    rcx = t81;

    // 0x1811da2d9: mov r8, r14
    r8 = v4842;

    // 0x1811da2dc: xor r8, rdx
    r8 = t82;

    // 0x1811da2df: imul r8, rdx
    r8 = t83;

    // 0x1811da2e3: mov rcx, r8
    rcx = v5005;

    // 0x1811da2e6: shr rcx, 0x3c
    rcx = t84;

    // 0x1811da2ea: mov r9, r8
    r9 = v5005;

    // 0x1811da2ed: shr r9, 0x20
    r9 = t85;

    // 0x1811da2f1: shr r9, cl
    r9 = t86;

    // 0x1811da2f4: xor r9, r8
    r9 = t87;

    // 0x1811da2f7: imul r9, rdx
    r9 = t88;

    // 0x1811da2fb: xor r9, r10
    r9 = t89;

    // 0x1811da30a: xor r8, r9
    r8 = t90;

    // 0x1811da30d: sete cl
    rcx = t91;

    // 0x1811da320: mov r9, r14
    r9 = v4842;

    // 0x1811da323: xor r9, rdx
    r9 = t92;

    // 0x1811da326: imul r9, rdx
    r9 = t93;

    // 0x1811da32a: mov rcx, r9
    rcx = v5088;

    // 0x1811da32d: shr rcx, 0x3c
    rcx = t94;

    // 0x1811da331: mov r11, r9
    r11 = v5088;

    // 0x1811da334: shr r11, 0x20
    r11 = t95;

    // 0x1811da338: shr r11, cl
    r11 = t96;

    // 0x1811da33b: xor r11, r9
    r11 = t97;

    // 0x1811da33e: imul r11, rdx
    r11 = t98;

    // 0x1811da342: xor r11, r10
    r11 = t99;

    // 0x1811da356: sete sil
    rsi = t100;

    // 0x1811da360: setne dl
    rdx = t101;

    // 0x1811da371: mov r9, r15
    r9 = v4478;

    // 0x1811da374: xor r9, rdx
    r9 = v5181;

    // 0x1811da37b: mov rcx, r9
    rcx = v5192;

    // 0x1811da382: mov r11, r9
    r11 = v5192;

    // 0x1811da3bc: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3925;

    // 0x1811da3c3: mov rdx, rcx
    rdx = v5285;

    // 0x1811da3cd: mov rax, rcx
    rax = v5285;

    // 0x1811da3d3: sub rcx, rdi
    rcx = v5285;

    // 0x1811da3ee: or rdx, rcx
    rdx = v5343;

    // 0x1811da3fb: mov r11, rdx
    r11 = v5373;

    // 0x1811da3fe: xor r11, r9
    r11 = v5380;

    // 0x1811da405: mov rcx, r11
    rcx = v5391;

    // 0x1811da40c: mov rax, r11
    rax = v5391;

    // 0x1811da420: mov r12, rdx
    r12 = v5373;

    // 0x1811da423: xor r12, rbx
    r12 = v5420;

    // 0x1811da42a: mov rcx, r12
    rcx = v5431;

    // 0x1811da431: mov r13, r12
    r13 = v5431;

    // 0x1811da44c: mov rsi, rax
    rsi = v5467;

    // 0x1811da479: mov rbx, rdx
    rbx = v5373;

    // 0x1811da47c: xor rbx, r11
    rbx = v5530;

    // 0x1811da483: mov rcx, rbx
    rcx = v5541;

    // 0x1811da48a: mov r12, rbx
    r12 = v5541;

    // 0x1811da4cf: mov r12, rdx
    r12 = v5373;

    // 0x1811da4d2: xor r12, rbx
    r12 = v5638;

    // 0x1811da4d9: mov rcx, r12
    rcx = v5649;

    // 0x1811da4e0: mov r13, r12
    r13 = v5649;

    // 0x1811da523: mov r9, rcx
    r9 = v5746;

    // 0x1811da52c: or r8, qword ptr [rbp - 0xc8]
    r8 = t102;

    // 0x1811da533: setne al
    rax = t103;

    // 0x1811da53d: mov r8, qword ptr [rbp - 0x10]
    r8 = v4305;

    // 0x1811da541: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3235;

    // 0x1811da548: add rcx, rdi
    rcx = v5797;

    // 0x1811da558: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4582;

    // 0x1811da55c: or rcx, qword ptr [rbp - 0x20]
    rcx = v4076;

    // 0x1811da560: or rcx, qword ptr [rbp - 0x80]
    rcx = v5825;

    // 0x1811da564: or rcx, r15
    rcx = v5832;

    // 0x1811da567: or rcx, qword ptr [rbp - 0x78]
    rcx = t104;

    // 0x1811da56b: or rcx, rax
    rcx = t105;

    // 0x1811da56e: or rcx, r9
    rcx = t106;

    // 0x1811da571: mov rax, qword ptr [rbp - 0xc0]
    rax = v4325;

    // 0x1811da578: imul rax, rcx
    rax = t107;

    // 0x1811da57c: add rsi, rax
    rsi = t108;

    // 0x1811da583: mov rax, qword ptr [rbp - 0x68]
    rax = v2840;

    // 0x1811da58b: add r8, rsi
    r8 = v5881;

    // 0x1811da59c: mov r13, qword ptr [rbp - 0x70]
    r13 = v3899;

    // 0x1811da5a8: mov rsi, r8
    rsi = v5918;

    // 0x1811da5b8: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3806;

    // 0x1811da5bc: lea r9, [r8 + rbx]
    r9 = v5944;

    // 0x1811da5c0: and r9, rdi
    r9 = t109;

    // 0x1811da5c3: shr rbx, 0x27
    rbx = t110;

    // 0x1811da5ce: adc r8d, ebx
    r8 = t111;

    // 0x1811da5d1: shl r8, 0x27
    r8 = t112;

    // 0x1811da5d5: or r8, r9
    r8 = t113;

    // 0x1811da5df: sub rdi, r8
    rdi = t114;

    // 0x1811da5e2: imul rdi, rcx
    rdi = t115;

    // 0x1811da5f0: mov rbx, r13
    rbx = v5916;

    // 0x1811da5f3: xor rbx, r9
    rbx = v6014;

    // 0x1811da5fa: mov rcx, rbx
    rcx = v6025;

    // 0x1811da601: mov rsi, rbx
    rsi = v6025;

    // 0x1811da612: sub r8, rcx
    r8 = t116;

    // 0x1811da615: add rdi, r8
    rdi = t117;

    // 0x1811da629: mov r9, r13
    r9 = v5916;

    // 0x1811da62c: xor r9, r8
    r9 = v6083;

    // 0x1811da633: mov rcx, r9
    rcx = v6094;

    // 0x1811da63a: mov rbx, r9
    rbx = v6094;

    // 0x1811da658: mov r12, r13
    r12 = v5916;

    // 0x1811da65b: xor r12, r15
    r12 = v6141;

    // 0x1811da662: mov rcx, r12
    rcx = v6152;

    // 0x1811da669: mov r9, r12
    r9 = v6152;

    // 0x1811da694: mov r15, r13
    r15 = v5916;

    // 0x1811da697: xor r15, rbx
    r15 = v6209;

    // 0x1811da69e: mov rcx, r15
    rcx = v6220;

    // 0x1811da6a5: mov r12, r15
    r12 = v6220;

    // 0x1811da6f2: xor r13, rbx
    r13 = v6316;

    // 0x1811da6f9: mov rcx, r13
    rcx = v6325;

    // 0x1811da700: mov r12, r13
    r12 = v6325;

    // 0x1811da737: xor r14, r8
    r14 = t118;

    // 0x1811da73a: imul r14, r8
    r14 = t119;

    // 0x1811da73e: mov rcx, r14
    rcx = v6411;

    // 0x1811da741: shr rcx, 0x3c
    rcx = t120;

    // 0x1811da745: mov rsi, r14
    rsi = v6411;

    // 0x1811da748: shr rsi, 0x20
    rsi = t121;

    // 0x1811da74c: shr rsi, cl
    rsi = t122;

    // 0x1811da74f: xor rsi, r14
    rsi = t123;

    // 0x1811da752: imul rsi, r8
    rsi = t124;

    // 0x1811da756: xor rsi, r10
    rsi = t125;

    // 0x1811da759: mov r10, qword ptr [rbp - 0x60]
    r10 = v2794;

    // 0x1811da766: mov r13, rax
    r13 = v5889;

    // 0x1811da773: sub r8, rbx
    r8 = v6482;

    // 0x1811da782: mov r9, rsi
    r9 = v6451;

    // 0x1811da78c: sub r9, rbx
    r9 = v6506;

    // 0x1811da78f: sub r9, r8
    r9 = v6519;

    // 0x1811da79c: add r15, r9
    r15 = t126;

    // 0x1811da7ae: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4569;

    // 0x1811da7ba: mov r9, qword ptr [rbp - 0x18]
    r9 = v5746;

    // 0x1811da7be: mov r11d, dword ptr [rbp - 0xb0]
    r11 = t127;

    // 0x1811da7c5: and r9d, r11d
    r9 = t128;

    // 0x1811da7c8: mov r14d, dword ptr [rbp - 0x98]
    r14 = t129;

    // 0x1811da7cf: and r9d, r14d
    r9 = t130;

    // 0x1811da7d2: mov rax, r9
    rax = v6594;

    // 0x1811da7d5: and ecx, r11d
    rcx = t131;

    // 0x1811da7d8: mov r9d, r11d
    r9 = t127;

    // 0x1811da7db: and ecx, r14d
    rcx = t132;

    // 0x1811da7de: mov r11, rcx
    r11 = v6614;

    // 0x1811da7e1: and r14d, r9d
    r14 = t133;

    // 0x1811da7ee: xor rdx, r9
    rdx = v6631;

    // 0x1811da7f5: mov rcx, rdx
    rcx = v6640;

    // 0x1811da7fc: mov r12, rdx
    r12 = v6640;

    // 0x1811da814: mov rdi, r12
    rdi = v6680;

    // 0x1811da81e: mov ecx, dword ptr [rbp - 0xa8]
    rcx = t134;

    // 0x1811da835: add r15, r8
    r15 = v6502;

    // 0x1811da838: mov r9, rax
    r9 = v6601;

    // 0x1811da851: mov r14, rsi
    r14 = v6451;

    // 0x1811da85c: mov rsi, r11
    rsi = v6787;

    // 0x1811da86d: mov r8, qword ptr [rbp - 0x30]
    r8 = v4478;

    // 0x1811da871: xor r8, rdx
    r8 = v6807;

    // 0x1811da878: mov rcx, r8
    rcx = v6818;

    // 0x1811da87f: mov r10, r8
    r10 = v6818;

    // 0x1811da897: sub rdi, rbx
    rdi = v6687;

    // 0x1811da89a: sub rdi, r15
    rdi = v6865;

    // 0x1811da89d: mov r12, r15
    r12 = v6732;

    // 0x1811da8b5: add r11, r14
    r11 = t135;

    // 0x1811da8b8: add r11, rdi
    r11 = t136;

    // 0x1811da8bf: add r10, r14
    r10 = t137;

    // 0x1811da8ce: add rdi, r10
    rdi = t138;

    // 0x1811da8d1: sub rdi, r11
    rdi = v6952;

    // 0x1811da8de: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3504;

    // 0x1811da8e5: xor r8, rax
    r8 = t139;

    // 0x1811da8e8: imul r8, rax
    r8 = t140;

    // 0x1811da8ec: mov rcx, r8
    rcx = v6979;

    // 0x1811da8ef: shr rcx, 0x3c
    rcx = t141;

    // 0x1811da8f3: mov rdx, r8
    rdx = v6979;

    // 0x1811da8f6: shr rdx, 0x20
    rdx = t142;

    // 0x1811da8fa: shr rdx, cl
    rdx = t143;

    // 0x1811da907: add r15, rdi
    r15 = t144;

    // 0x1811da90a: xor rdx, r8
    rdx = t145;

    // 0x1811da90d: imul rdx, rax
    rdx = t146;

    // 0x1811da911: xor rdx, qword ptr [rbp - 0xd0]
    rdx = t147;

    // 0x1811da923: mov rax, qword ptr [rbp - 0x90]
    rax = v3767;

    // 0x1811da92a: add rax, rbx
    rax = v7051;

    // 0x1811da931: add rbx, r12
    rbx = v6881;

    // 0x1811da934: mov rax, rdx
    rax = v7029;

    // 0x1811da937: sub rax, rbx
    rax = v7080;

    // 0x1811da93a: sub rax, r11
    rax = v7082;

    // 0x1811da93d: sub rax, r15
    rax = v7090;

    // 0x1811da94a: mov r12, qword ptr [rbp - 0x58]
    r12 = v4323;

    // 0x1811da94e: mov r9, r12
    r9 = v7108;

    // 0x1811da951: xor r9, r8
    r9 = v7106;

    // 0x1811da958: mov rcx, r9
    rcx = v7119;

    // 0x1811da95f: mov rdi, r9
    rdi = v7119;

    // 0x1811da973: add r10, rax
    r10 = t148;

    // 0x1811da987: mov r9, r12
    r9 = v7108;

    // 0x1811da98a: xor r9, r8
    r9 = v7169;

    // 0x1811da991: mov rcx, r9
    rcx = v7180;

    // 0x1811da998: mov rax, r9
    rax = v7180;

    // 0x1811da9b6: mov r9, r12
    r9 = v7108;

    // 0x1811da9b9: xor r9, r8
    r9 = v7227;

    // 0x1811da9c0: mov rcx, r9
    rcx = v7238;

    // 0x1811da9c7: mov r14, r9
    r14 = v7238;

    // 0x1811da9f5: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4076;

    // 0x1811da9f9: mov rsi, r13
    rsi = v6480;

    // 0x1811daa13: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5895;

    // 0x1811daa2d: mov r9, r12
    r9 = v7108;

    // 0x1811daa30: xor r9, r8
    r9 = v7355;

    // 0x1811daa37: mov rcx, r9
    rcx = v7366;

    // 0x1811daa3e: mov r14, r9
    r14 = v7366;

    // 0x1811daa4f: mov r13, qword ptr [rbp - 0x130]
    r13 = v6285;

    // 0x1811daa90: xor r12, rdi
    r12 = v7458;

    // 0x1811daa97: mov rcx, r12
    rcx = v7467;

    // 0x1811daa9e: mov rsi, r12
    rsi = v7467;

    // 0x1811daab6: mov rax, rsi
    rax = v7507;

    // 0x1811daab9: sub rax, rbx
    rax = v7525;

    // 0x1811daabc: sub rax, r11
    rax = v7527;

    // 0x1811daabf: sub rax, r15
    rax = v7535;

    // 0x1811daac2: sub rax, r10
    rax = v7543;

    // 0x1811daad2: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6732;

    // 0x1811daad6: add rbx, qword ptr [rbp - 0x30]
    rbx = v7053;

    // 0x1811daada: add rbx, r11
    rbx = v7571;

    // 0x1811daadd: add rbx, r15
    rbx = v7579;

    // 0x1811daae0: add rbx, r10
    rbx = v7587;

    // 0x1811daafb: add rbx, rcx
    rbx = v7620;

    // 0x1811dab02: mov rax, qword ptr [rbp - 0xe0]
    rax = v3780;

    // 0x1811dab09: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4021;

    // 0x1811dab10: sub rax, rcx
    rax = v7647;

    // 0x1811dab13: or r8, qword ptr [rbp - 0x20]
    r8 = v7307;

    // 0x1811dab17: mov rdx, r8
    rdx = v7659;

    // 0x1811dab1a: mov r15, qword ptr [rbp - 0x50]
    r15 = v6462;

    // 0x1811dab1e: or rdx, r15
    rdx = v7668;

    // 0x1811dab21: mov r11, qword ptr [rbp - 0x98]
    r11 = v6710;

    // 0x1811dab28: or rdx, r11
    rdx = v7677;

    // 0x1811dab2b: or rdx, qword ptr [rbp - 0x18]
    rdx = v6742;

    // 0x1811dab2f: mov r14, qword ptr [rbp - 0x48]
    r14 = v6787;

    // 0x1811dab33: or rdx, r14
    rdx = v7693;

    // 0x1811dab3a: mov r12, rdx
    r12 = v7695;

    // 0x1811dab3d: add rax, rcx
    rax = v7649;

    // 0x1811dab40: mov r13, qword ptr [rbp - 0x88]
    r13 = v2796;

    // 0x1811dab4f: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4723;

    // 0x1811dab56: mov r9, qword ptr [rbp - 0x140]
    r9 = v5720;

    // 0x1811dab5d: mov rcx, r9
    rcx = v7749;

    // 0x1811dab60: or rcx, r8
    rcx = v7659;

    // 0x1811dab6a: mov rax, qword ptr [rbp - 0x150]
    rax = v5515;

    // 0x1811dab71: or rcx, rax
    rcx = v7771;

    // 0x1811dab76: mov rsi, qword ptr [rbp - 0x148]
    rsi = v5623;

    // 0x1811dab7d: or rcx, rsi
    rcx = v7787;

    // 0x1811dab86: mov rdi, qword ptr [rbp - 0x138]
    rdi = v5272;

    // 0x1811dab93: mov rdx, r9
    rdx = v7749;

    // 0x1811dab9d: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5168;

    // 0x1811daba1: or al, sil
    rax = t149;

    // 0x1811daba4: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5780;

    // 0x1811dabab: or al, dl
    rax = t150;

    // 0x1811dabad: or dil, sil
    rdi = t149;

    // 0x1811dabb0: or dil, dl
    rdi = t150;

    // 0x1811dabb3: or dl, bl
    rdx = t151;

    // 0x1811dabb5: or rcx, rsi
    rcx = v7844;

    // 0x1811dabb8: movzx r10d, dl
    r10 = t152;

    // 0x1811dabbc: or rcx, r10
    rcx = t153;

    // 0x1811dabbf: or rcx, r14
    rcx = v7894;

    // 0x1811dabcc: imul rdx, rcx
    rdx = t154;

    // 0x1811dabda: add rcx, rdx
    rcx = t155;

    // 0x1811dabdd: imul rcx, qword ptr [rbp - 0x168]
    rcx = t156;

    // 0x1811dabec: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3834;

    // 0x1811dabf3: mov rdx, qword ptr [rbp - 0x158]
    rdx = v4701;

    // 0x1811dabfa: sub rcx, rdx
    rcx = v7939;

    // 0x1811dac08: add rcx, rdx
    rcx = v7941;

    // 0x1811dac12: or r10b, sil
    r10 = t157;

    // 0x1811dac15: movzx ecx, dil
    rcx = t158;

    // 0x1811dac19: movzx eax, al
    rax = t159;

    // 0x1811dac1c: and ecx, eax
    rcx = t160;

    // 0x1811dac1e: mov rdx, rcx
    rdx = v8001;

    // 0x1811dac2f: mov rax, qword ptr [rbp - 0x60]
    rax = v2794;

    // 0x1811dac3e: movzx ecx, r10b
    rcx = t161;

    // 0x1811dac45: and eax, edx
    rax = t162;

    // 0x1811dac47: and eax, ecx
    rax = t163;

    // 0x1811dac49: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3274;

    // 0x1811dac50: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4323;

    // 0x1811dac54: sub rcx, rdx
    rcx = v8074;

    // 0x1811dac57: or rax, r8
    rax = v8067;

    // 0x1811dac5a: imul rax, rcx
    rax = t164;

    // 0x1811dac5e: add rax, rdx
    rax = v8093;

    // 0x1811dac68: mov rax, qword ptr [rbp - 0xe8]
    rax = v3847;

    // 0x1811dac6f: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3989;

    // 0x1811dac76: sub rax, rcx
    rax = v8116;

    // 0x1811dac7d: add rax, rcx
    rax = v8118;

    // 0x1811dac91: mov rax, qword ptr [rbp - 0xf0]
    rax = v3860;

    // 0x1811dac9c: mov rsi, qword ptr [rbp - 0x178]
    rsi = v4051;

    // 0x1811daca3: sub rax, rsi
    rax = v8153;

    // 0x1811daca6: mov rdx, r11
    rdx = v7677;

    // 0x1811daca9: mov rbx, r15
    rbx = v7668;

    // 0x1811dacac: or rdx, r15
    rdx = v7668;

    // 0x1811dacba: sub rcx, rsi
    rcx = v8155;

    // 0x1811dacc1: sub rcx, rdx
    rcx = v8195;

    // 0x1811dacc4: sub rax, rdx
    rax = v8161;

    // 0x1811dacc7: mov r14, qword ptr [rbp - 0x18]
    r14 = v6742;

    // 0x1811daccf: add r12, rcx
    r12 = v8223;

    // 0x1811dacd2: sub rax, rcx
    rax = v8213;

    // 0x1811dacdf: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3899;

    // 0x1811dad03: mov ecx, dword ptr [rbp - 0x110]
    rcx = t165;

    // 0x1811dad09: sub rdi, rcx
    rdi = t166;

    // 0x1811dad10: add rdi, rcx
    rdi = v8264;

    // 0x1811dad1d: add rcx, qword ptr [rbp - 0xc0]
    rcx = t167;

    // 0x1811dad2e: add r10, qword ptr [rbp - 0xa8]
    r10 = t168;

    // 0x1811dad35: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3767;

    // 0x1811dad3c: sub rdx, qword ptr [rbp - 0x10]
    rdx = v8306;

    // 0x1811dad55: sub rdx, r8
    rdx = v8308;

    // 0x1811dad5f: add rcx, rdx
    rcx = t169;

    // 0x1811dad66: mov r8, qword ptr [rbp - 0xb8]
    r8 = v6680;

    // 0x1811dad70: mov rdx, r8
    rdx = v8374;

    // 0x1811dad73: sub r8, rcx
    r8 = v8374;

    // 0x1811dad76: add r10, r8
    r10 = t170;

    // 0x1811dad7d: add r10, rcx
    r10 = v8368;

    // 0x1811dad8a: add rcx, qword ptr [rbp - 0xb0]
    rcx = t171;

    // 0x1811dad91: sub rdx, r10
    rdx = v8382;

    // 0x1811dad94: add rcx, rdx
    rcx = t172;

    // 0x1811dad97: mov r8, rcx
    r8 = v8430;

    // 0x1811dadac: mov rdx, rbx
    rdx = v8171;

    // 0x1811dadc5: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5918;

    // 0x1811dadc9: sub rcx, rdi
    rcx = t173;

    // 0x1811dadcc: mov rbx, r11
    rbx = v7677;

    // 0x1811dade1: add r11, rdx
    r11 = v8502;

    // 0x1811dadec: sub rsi, rdi
    rsi = t173;

    // 0x1811dadef: sub rsi, rcx
    rsi = v8527;

    // 0x1811dadfd: sub r9, rdi
    r9 = t173;

    // 0x1811dae00: sub r9, rcx
    r9 = v8558;

    // 0x1811dae03: sub r9, rsi
    r9 = v8566;

    // 0x1811dae06: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6787;

    // 0x1811dae19: sub rdx, r11
    rdx = v8471;

    // 0x1811dae26: add r15, rdx
    r15 = v8611;

    // 0x1811dae2d: sub rdx, r15
    rdx = v8603;

    // 0x1811dae3e: add rbx, rdx
    rbx = v8644;

    // 0x1811dae45: mov rdx, rcx
    rdx = v8582;

    // 0x1811dae48: mov r11, qword ptr [rbp - 0xa0]
    r11 = v7659;

    // 0x1811dae4f: or rdx, r11
    rdx = v8660;

    // 0x1811dae56: add rax, r12
    rax = v8227;

    // 0x1811dae59: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2796;

    // 0x1811dae71: mov r14, qword ptr [rbp - 0x110]
    r14 = v3873;

    // 0x1811dae78: imul rax, r14
    rax = t174;

    // 0x1811dae7c: mov rcx, qword ptr [rbp - 0x188]
    rcx = v4036;

    // 0x1811dae83: sub r14, rcx
    r14 = v8696;

    // 0x1811dae86: mov r8, qword ptr [rbp - 0xf8]
    r8 = v8173;

    // 0x1811dae8d: mov r12, r8
    r12 = v8712;

    // 0x1811dae94: sub rax, rcx
    rax = v8698;

    // 0x1811dae97: add rcx, r12
    rcx = v8716;

    // 0x1811dae9a: sub rax, r12
    rax = v8720;

    // 0x1811dae9d: sub r14, r12
    r14 = v8704;

    // 0x1811daea0: mov r12, qword ptr [rbp - 0x18]
    r12 = v6742;

    // 0x1811daea8: add rcx, rax
    rcx = v8754;

    // 0x1811daeab: sub r14, rax
    r14 = v8744;

    // 0x1811daeb2: add r14, rcx
    r14 = v8758;

    // 0x1811daec6: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3886;

    // 0x1811daecd: imul rax, rcx
    rax = t175;

    // 0x1811daed1: mov r14, qword ptr [rbp - 0x58]
    r14 = v4323;

    // 0x1811daed5: sub rcx, r14
    rcx = v8799;

    // 0x1811daed8: sub rax, r14
    rax = v8801;

    // 0x1811daedb: mov rsi, r8
    rsi = v8712;

    // 0x1811daee2: sub rax, rsi
    rax = v8815;

    // 0x1811daee9: mov r12, qword ptr [rbp - 0x80]
    r12 = v8001;

    // 0x1811daeed: or r12, r11
    r12 = v8841;

    // 0x1811daef8: add r12, r14
    r12 = v8805;

    // 0x1811daefb: mov r8, r12
    r8 = v8854;

    // 0x1811daefe: add r14, rsi
    r14 = v8825;

    // 0x1811daf01: sub rcx, rsi
    rcx = v8807;

    // 0x1811daf04: add r14, rax
    r14 = v8837;

    // 0x1811daf07: sub rcx, rax
    rcx = v8872;

    // 0x1811daf0e: add rcx, r14
    rcx = v8880;

    // 0x1811daf11: mov r12, qword ptr [rbp - 0x88]
    r12 = v2796;

    // 0x1811daf20: sub r13, rdi
    r13 = t173;

    // 0x1811daf23: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8487;

    // 0x1811daf27: lea rax, [rdi + rcx]
    rax = v8278;

    // 0x1811daf2b: sub r13, rcx
    r13 = v8921;

    // 0x1811daf2e: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v8543;

    // 0x1811daf35: add rax, rcx
    rax = v8931;

    // 0x1811daf38: sub r13, rcx
    r13 = v8933;

    // 0x1811daf3b: add rax, r9
    rax = v8943;

    // 0x1811daf3e: sub r13, r9
    r13 = v8951;

    // 0x1811daf45: add r13, rax
    r13 = v8959;

    // 0x1811daf50: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3912;

    // 0x1811daf57: mov rcx, qword ptr [rbp - 0x198]
    rcx = v4006;

    // 0x1811daf5e: sub rax, rcx
    rax = v8998;

    // 0x1811daf69: add rax, rcx
    rax = v9000;

    // 0x1811daf7c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7340;

    // 0x1811daf80: add rdx, qword ptr [rbp - 0x78]
    rdx = v8326;

    // 0x1811daf84: mov rax, qword ptr [rbp - 0xd8]
    rax = v7029;

    // 0x1811daf8b: sub rax, r10
    rax = v9054;

    // 0x1811daf8e: mov rdi, qword ptr [rbp - 0x90]
    rdi = v8341;

    // 0x1811daf95: add rax, rdi
    rax = t176;

    // 0x1811daf98: mov r8, qword ptr [rbp - 0xf0]
    r8 = v8588;

    // 0x1811daf9f: sub rax, r8
    rax = v9066;

    // 0x1811dafa2: mov rcx, rax
    rcx = v9076;

    // 0x1811dafaf: add rax, rcx
    rax = t177;

    // 0x1811dafb7: add rdx, r10
    rdx = v8404;

    // 0x1811dafba: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7507;

    // 0x1811dafbe: sub rcx, r10
    rcx = v9108;

    // 0x1811dafc4: add rdx, r8
    rdx = v9074;

    // 0x1811dafc7: sub rcx, r8
    rcx = v9118;

    // 0x1811dafca: add rdx, rax
    rdx = v9096;

    // 0x1811dafcd: sub rcx, rax
    rcx = v9134;

    // 0x1811dafe5: add rax, rdx
    rax = v9142;

    // 0x1811db010: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3793;

    // 0x1811db026: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8625;

    // 0x1811db02a: sub rdx, rbx
    rdx = v9243;

    // 0x1811db037: add rax, rdx
    rax = v9253;

    // 0x1811db03e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8454;

    // 0x1811db042: add rdx, rcx
    rdx = v9214;

    // 0x1811db045: add rdx, qword ptr [rbp - 0x70]
    rdx = v9269;

    // 0x1811db049: add rdx, r15
    rdx = v9277;

    // 0x1811db04c: add rdx, rbx
    rdx = v9285;

    // 0x1811db04f: add rdx, rax
    rdx = v9293;

    // 0x1811db06a: pop rbp
    rbp = v2057;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v9193;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v9224;

    // 0x180390c4e: mov rsp, r12
    rsp = v8908;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t178;
    zmm0 = t179;
    zmm0 = t180;
    zmm0 = t181;
    zmm0 = t182;
    zmm0 = t183;

    // 0x180390c85: mov r12, rsp
    r12 = v10143;

    // 0x180e9d3ad: mov rbp, rsp
    rbp = v10235;

    // 0x180e9d3bf: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v10196;

    // 0x180e9d400: mov r13, rax
    r13 = v10303;

    // 0x180e9d406: mov rcx, r13
    rcx = v10307;

    // 0x180e9d419: imul rsi, r15
    rsi = v10327;

    // 0x180e9d476: add rcx, qword ptr [r12 + 0xf0]
    rcx = v10425;

    // 0x180e9d47e: mov rsi, qword ptr [r12]
    rsi = v10175;

    // 0x180e9d495: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x180e9d4dd: mov rsi, qword ptr [r12 + 0x170]
    rsi = t184;

    // 0x180e9d528: mov r8, qword ptr [r12 + 0xa0]
    r8 = v7924;

    // 0x180e9d57e: add r8, rsi
    r8 = t185;

    // 0x180e9d588: imul rdi, r15
    rdi = v10647;

    // 0x180e9d5a0: mov r9, r8
    r9 = v10712;

    // 0x180e9d5a7: mov rsi, r13
    rsi = v10307;

    // 0x180e9d5c3: imul r8, r9
    r8 = v10747;

    // 0x180e9d601: imul r8, r15
    r8 = v10811;

    // 0x180e9d616: mov rdx, rax
    rdx = v10303;

    // 0x180e9d629: imul rsi, r15
    rsi = v10866;

    // 0x180e9d63a: mov r8, qword ptr [rcx + rsi]
    r8 = v10833;

    // 0x180e9d64b: mov r9, r11
    r9 = v10259;

    // 0x180e9d652: mov rdx, r13
    rdx = v10307;

    // 0x180e9d669: imul rsi, r15
    rsi = v10935;

    // 0x180e9d67a: imul rax, r15
    rax = v10974;

    // 0x180e9d67e: mov r11, qword ptr [rax + r8]
    r11 = v10833;

    // 0x180e9d6b4: mov r10, r8
    r10 = v10888;

    // 0x180e9d6c7: mov r9, r11
    r9 = v10986;

    // 0x180e9d6f8: mov rax, qword ptr [r8 + rcx]
    rax = v10833;

    // 0x180e9d707: or r11, r9
    r11 = v11101;

    // 0x180e9d714: mov r9, r11
    r9 = v11170;

    // 0x180e9d717: mov rbx, r11
    rbx = v11170;

    // 0x180e9d71a: xor r9, r14
    r9 = v11177;

    // 0x180e9d721: mov rcx, r9
    rcx = v11190;

    // 0x180e9d728: mov r8, r9
    r8 = v11190;

    // 0x180e9d73c: mov rax, r11
    rax = v11170;

    // 0x180e9d73f: xor rax, r10
    rax = v11219;

    // 0x180e9d746: mov rcx, rax
    rcx = v11230;

    // 0x180e9d74d: mov r11, rax
    r11 = v11230;

    // 0x180e9d768: mov rax, r11
    rax = v11273;

    // 0x180e9d782: mov r10, rbx
    r10 = v11181;

    // 0x180e9d785: mov r14, rbx
    r14 = v11181;

    // 0x180e9d78f: xor r10, r8
    r10 = v11299;

    // 0x180e9d796: mov rcx, r10
    rcx = v11323;

    // 0x180e9d79d: mov r11, r10
    r11 = v11323;

    // 0x180e9d7c4: or rcx, r9
    rcx = v11292;

    // 0x180e9d7db: mov r9, r14
    r9 = v11303;

    // 0x180e9d7de: xor r9, r8
    r9 = v11417;

    // 0x180e9d7e5: mov rcx, r9
    rcx = v11428;

    // 0x180e9d7ec: mov r10, r9
    r10 = v11428;

    // 0x180e9d822: imul rdi, rax
    rdi = v11039;

    // 0x180e9d829: mov rcx, r13
    rcx = v10307;

    // 0x180e9d83c: mov r13, qword ptr [rbp - 0x70]
    r13 = v10257;

    // 0x180e9d864: mov rax, rcx
    rax = v11539;

    // 0x180e9d867: imul rax, r15
    rax = v11594;

    // 0x180e9d86b: mov rdx, qword ptr [rax + rsi]
    rdx = v10833;

    // 0x180e9d86f: imul r14, r15
    r14 = v11586;

    // 0x180e9d880: mov rax, rdx
    rax = v11600;

    // 0x180e9d883: mov rdi, qword ptr [rbp - 0x40]
    rdi = v11142;

    // 0x180e9d887: and rax, rdi
    rax = v11633;

    // 0x180e9d891: mov r8, rsi
    r8 = v11652;

    // 0x180e9d897: imul rcx, qword ptr [rbp - 0x60]
    rcx = v11617;

    // 0x180e9d89c: mov r9, rdx
    r9 = v11600;

    // 0x180e9d8af: mov rax, rdi
    rax = v11635;

    // 0x180e9d8b6: mov r11, rax
    r11 = v11688;

    // 0x180e9d8bd: mov rax, rdx
    rax = v11600;

    // 0x180e9d8c4: mov rbx, rdi
    rbx = v11635;

    // 0x180e9d8e7: or rax, rsi
    rax = v11767;

    // 0x180e9d8f4: mov rsi, qword ptr [rbp - 0x30]
    rsi = v10259;

    // 0x180e9d90f: sub r11, rax
    r11 = v11817;

    // 0x180e9d912: imul r11, r15
    r11 = v11836;

    // 0x180e9d916: add r11, rax
    r11 = v11844;

    // 0x180e9d919: mov rdi, r13
    rdi = v11549;

    // 0x180e9d958: mov r15, qword ptr [rbp - 0x10]
    r15 = v11010;

    // 0x180e9d96c: mov rax, qword ptr [rbp - 0x50]
    rax = v11499;

    // 0x180e9d970: imul rax, r15
    rax = v11938;

    // 0x180e9d982: imul rdi, qword ptr [rbp - 0xc0]
    rdi = t186;

    // 0x180e9d98a: mov rdx, rdi
    rdx = v11965;

    // 0x180e9d98d: shr rdx, 0x21
    rdx = t187;

    // 0x180e9d991: mov rax, qword ptr [rbp - 0xc8]
    rax = v10544;

    // 0x180e9d998: mov rsi, rax
    rsi = v11978;

    // 0x180e9d99f: mov r8, rax
    r8 = v11978;

    // 0x180e9d9b2: mov r10, rdi
    r10 = v11965;

    // 0x180e9d9bc: sub r10, rax
    r10 = v12008;

    // 0x180e9d9bf: mov rbx, rax
    rbx = v11978;

    // 0x180e9d9c2: and r10, r9
    r10 = t188;

    // 0x180e9d9c8: adc edx, 0
    rdx = t189;

    // 0x180e9d9cf: adc edx, -1
    rdx = t190;

    // 0x180e9d9d6: sub edx, esi
    rdx = t190;

    // 0x180e9d9d8: mov ecx, edx
    rcx = t190;

    // 0x180e9d9da: shr ecx, 0x1e
    rcx = t191;

    // 0x180e9d9dd: and ecx, 1
    rcx = t192;

    // 0x180e9d9e4: mov r8, rdi
    r8 = v11965;

    // 0x180e9d9e7: shr r8, 0x3f
    r8 = t193;

    // 0x180e9d9eb: xor ebx, r8d
    rbx = t194;

    // 0x180e9d9ee: mov r14d, r8d
    r14 = t195;

    // 0x180e9d9f1: xor r14b, cl
    r14 = t196;

    // 0x180e9d9f4: and r14b, bl
    r14 = t197;

    // 0x180e9d9f7: xor r14b, cl
    r14 = t198;

    // 0x180e9d9fa: shl rdx, 0x21
    rdx = t199;

    // 0x180e9d9fe: or rdx, r10
    rdx = t200;

    // 0x180e9da12: mov rsi, rdx
    rsi = v12164;

    // 0x180e9da15: xor rsi, r12
    rsi = t201;

    // 0x180e9da18: imul rsi, r12
    rsi = t202;

    // 0x180e9da1c: mov rcx, rsi
    rcx = v12193;

    // 0x180e9da1f: shr rcx, 0x3c
    rcx = t203;

    // 0x180e9da23: mov rdi, rsi
    rdi = v12193;

    // 0x180e9da26: shr rdi, 0x20
    rdi = t204;

    // 0x180e9da2a: shr rdi, cl
    rdi = t205;

    // 0x180e9da37: mov rax, rdx
    rax = v12164;

    // 0x180e9da3a: xor rax, r10
    rax = t206;

    // 0x180e9da3d: imul rax, r10
    rax = t207;

    // 0x180e9da41: mov rcx, rax
    rcx = v12233;

    // 0x180e9da44: shr rcx, 0x3c
    rcx = t208;

    // 0x180e9da48: mov r11, rax
    r11 = v12233;

    // 0x180e9da4b: shr r11, 0x20
    r11 = t209;

    // 0x180e9da4f: shr r11, cl
    r11 = t210;

    // 0x180e9da52: xor rdi, rsi
    rdi = t211;

    // 0x180e9da55: imul rdi, r12
    rdi = t212;

    // 0x180e9da59: xor r11, rax
    r11 = t213;

    // 0x180e9da5c: imul r11, r10
    r11 = t214;

    // 0x180e9da60: xor r11, rdi
    r11 = t215;

    // 0x180e9da6d: xor rax, r11
    rax = t216;

    // 0x180e9da7a: mov r10, rdx
    r10 = v12164;

    // 0x180e9da7d: xor r10, rsi
    r10 = t217;

    // 0x180e9da80: imul r10, rsi
    r10 = t218;

    // 0x180e9da84: mov rcx, r10
    rcx = v12311;

    // 0x180e9da87: shr rcx, 0x3c
    rcx = t219;

    // 0x180e9da8b: mov r11, r10
    r11 = v12311;

    // 0x180e9da8e: shr r11, 0x20
    r11 = t220;

    // 0x180e9da92: shr r11, cl
    r11 = t221;

    // 0x180e9da95: xor r11, r10
    r11 = t222;

    // 0x180e9da98: imul r11, rsi
    r11 = t223;

    // 0x180e9da9c: xor r11, rdi
    r11 = t224;

    // 0x180e9daa9: xor rsi, r11
    rsi = t225;

    // 0x180e9daac: or rsi, rax
    rsi = t226;

    // 0x180e9dab9: xor rdx, rax
    rdx = t227;

    // 0x180e9dabc: imul rdx, rax
    rdx = t228;

    // 0x180e9dac0: mov rcx, rdx
    rcx = v12383;

    // 0x180e9dac3: shr rcx, 0x3c
    rcx = t229;

    // 0x180e9dac7: mov r10, rdx
    r10 = v12383;

    // 0x180e9daca: shr r10, 0x20
    r10 = t230;

    // 0x180e9dace: shr r10, cl
    r10 = t231;

    // 0x180e9dad1: xor r10, rdx
    r10 = t232;

    // 0x180e9dad4: imul r10, rax
    r10 = t233;

    // 0x180e9dad8: xor r10, rdi
    r10 = t234;

    // 0x180e9dae5: xor rax, r10
    rax = t235;

    // 0x180e9dae8: or rax, rsi
    rax = t236;

    // 0x180e9daeb: not r14b
    r14 = t237;

    // 0x180e9daee: setne al
    rax = t238;

    // 0x180e9daf1: and al, r14b
    rax = t239;

    // 0x180e9daf4: xor r8b, al
    r8 = t240;

    // 0x180e9daf7: and r8b, bl
    r8 = t241;

    // 0x180e9dafa: xor r8b, al
    r8 = t242;

    // 0x180e9dafd: movzx eax, r8b
    rax = t243;

    // 0x180e9db05: imul r13, rax
    r13 = t244;

    // 0x180e9db09: add r13, r15
    r13 = t245;

    // 0x180e9db0c: mov r9, qword ptr [rbp - 0x28]
    r9 = v10307;

    // 0x180e9db10: mov rdx, qword ptr [rbp - 0x48]
    rdx = v11908;

    // 0x180e9db17: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11948;

    // 0x180e9db2b: mov r15, qword ptr [rbp - 0x70]
    r15 = v10257;

    // 0x180e9db40: sub r13, rsi
    r13 = t246;

    // 0x180e9db4a: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v10301;

    // 0x180e9db51: imul r13, rbx
    r13 = v12551;

    // 0x180e9db55: mov rax, r9
    rax = v12529;

    // 0x180e9db58: sub rax, r13
    rax = t247;

    // 0x180e9db5b: mov r10, qword ptr [rbp - 0x60]
    r10 = v10712;

    // 0x180e9db5f: imul rax, r10
    rax = v12586;

    // 0x180e9db63: add r13, rdx
    r13 = t248;

    // 0x180e9db66: mov r14, qword ptr [rax + r13]
    r14 = v11848;

    // 0x180e9db74: mov rsi, qword ptr [rbp - 0x40]
    rsi = v11142;

    // 0x180e9db7e: mov rax, rsi
    rax = v12612;

    // 0x180e9db92: mov rsi, r8
    rsi = v12641;

    // 0x180e9db98: mov rdi, r8
    rdi = v12645;

    // 0x180e9db9b: mov r12, r8
    r12 = v12645;

    // 0x180e9dba7: mov rcx, rax
    rcx = v12672;

    // 0x180e9dbad: imul r9, rbx
    r9 = v12529;

    // 0x180e9dbb5: mov r13, rbx
    r13 = v12578;

    // 0x180e9dbb8: mov rdi, r14
    rdi = v12608;

    // 0x180e9dbce: mov r8, r14
    r8 = v12608;

    // 0x180e9dbd5: mov r9, qword ptr [rbp - 0x20]
    r9 = v11719;

    // 0x180e9dbf6: mov r12, qword ptr [rbp - 0x78]
    r12 = v11688;

    // 0x180e9dc41: mov rdx, qword ptr [rbp - 0x30]
    rdx = v10259;

    // 0x180e9dc66: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11010;

    // 0x180e9dc7a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v11499;

    // 0x180e9dc7e: imul rdx, rsi
    rdx = v12963;

    // 0x180e9dc82: imul rax, qword ptr [rbp - 0x80]
    rax = t249;

    // 0x180e9dc87: add rax, rsi
    rax = t250;

    // 0x180e9dc8a: sub rax, rdx
    rax = t251;

    // 0x180e9dc8d: mov rbx, r13
    rbx = v12705;

    // 0x180e9dc90: imul rax, r13
    rax = v12989;

    // 0x180e9dc94: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10307;

    // 0x180e9dc9e: sub rsi, rax
    rsi = t252;

    // 0x180e9dca1: add rsi, rcx
    rsi = t253;

    // 0x180e9dcaa: add rdi, rax
    rdi = t254;

    // 0x180e9dcad: imul rsi, r10
    rsi = v13029;

    // 0x180e9dcb1: add rdi, rsi
    rdi = t255;

    // 0x180e9dcc5: mov r13, qword ptr [rbp - 0x40]
    r13 = v11142;

    // 0x180e9dcc9: mov rdx, r13
    rdx = v13086;

    // 0x180e9dcd6: mov rsi, rax
    rsi = v13105;

    // 0x180e9dce2: mov rdi, qword ptr [rbp - 0x20]
    rdi = v11719;

    // 0x180e9dcf9: mov rcx, qword ptr [rbp - 0x78]
    rcx = v11688;

    // 0x180e9dd0f: mov rdi, rcx
    rdi = v13205;

    // 0x180e9dd2f: mov rcx, r12
    rcx = v13244;

    // 0x180e9dd42: mov r8, r14
    r8 = v12608;

    // 0x180e9dd4d: mov rax, r14
    rax = v12608;

    // 0x180e9dd7d: mov r10, rdi
    r10 = v13212;

    // 0x180e9dd8e: mov rdi, r13
    rdi = v13086;

    // 0x180e9dd98: mov rcx, rdi
    rcx = v13402;

    // 0x180e9dd9f: mov rsi, rdi
    rsi = v13402;

    // 0x180e9ddbd: mov rdi, r13
    rdi = v13086;

    // 0x180e9ddc7: mov rcx, rdi
    rcx = v13461;

    // 0x180e9ddce: mov rdx, rdi
    rdx = v13461;

    // 0x180e9ddf9: mov r8, r13
    r8 = v13086;

    // 0x180e9de03: mov rcx, r8
    rcx = v13529;

    // 0x180e9de0a: mov rsi, r8
    rsi = v13529;

    // 0x180e9de28: mov r8, r13
    r8 = v13086;

    // 0x180e9de32: mov rcx, r8
    rcx = v13587;

    // 0x180e9de39: mov r9, r8
    r9 = v13587;

    // 0x180e9de67: imul r12, rbx
    r12 = v13431;

    // 0x180e9de6b: mov r14, rbx
    r14 = v12997;

    // 0x180e9de84: mov r8, r13
    r8 = v13086;

    // 0x180e9de8e: mov rcx, r8
    rcx = v13693;

    // 0x180e9de95: mov r9, r8
    r9 = v13693;

    // 0x180e9dec0: mov r8, rcx
    r8 = v13754;

    // 0x180e9ded1: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v11181;

    // 0x180e9ded8: xor rsi, rdx
    rsi = v13774;

    // 0x180e9dedf: mov rcx, rsi
    rcx = v13785;

    // 0x180e9dee6: mov rdi, rsi
    rdi = v13785;

    // 0x180e9df06: mov rcx, rdi
    rcx = v13825;

    // 0x180e9df09: sub rcx, rax
    rcx = v13847;

    // 0x180e9df19: imul rdx, qword ptr [rbp - 0x50]
    rdx = v13859;

    // 0x180e9df1e: mov r10, rdx
    r10 = v13867;

    // 0x180e9df2b: mov r8, qword ptr [rbp - 0xa8]
    r8 = v11965;

    // 0x180e9df32: mov rdi, r8
    rdi = v13875;

    // 0x180e9df35: xor rdi, rdx
    rdi = t256;

    // 0x180e9df38: imul rdi, rdx
    rdi = t257;

    // 0x180e9df3c: mov rcx, rdi
    rcx = v13886;

    // 0x180e9df3f: shr rcx, 0x3c
    rcx = t258;

    // 0x180e9df43: mov rsi, rdi
    rsi = v13886;

    // 0x180e9df46: shr rsi, 0x20
    rsi = t259;

    // 0x180e9df4a: shr rsi, cl
    rsi = t260;

    // 0x180e9df4d: add r10, rax
    r10 = v13871;

    // 0x180e9df50: xor rsi, rdi
    rsi = t261;

    // 0x180e9df53: imul rsi, rdx
    rsi = t262;

    // 0x180e9df61: mov rdi, r8
    rdi = v13875;

    // 0x180e9df64: mov r9, r8
    r9 = v13875;

    // 0x180e9df67: xor rdi, rdx
    rdi = t263;

    // 0x180e9df6a: imul rdi, rdx
    rdi = t264;

    // 0x180e9df6e: mov rcx, rdi
    rcx = v13947;

    // 0x180e9df71: shr rcx, 0x3c
    rcx = t265;

    // 0x180e9df75: mov rax, rdi
    rax = v13947;

    // 0x180e9df78: shr rax, 0x20
    rax = t266;

    // 0x180e9df7c: shr rax, cl
    rax = t267;

    // 0x180e9df7f: xor rax, rdi
    rax = t268;

    // 0x180e9df82: imul rax, rdx
    rax = t269;

    // 0x180e9df86: xor rsi, rax
    rsi = t270;

    // 0x180e9df93: xor rdx, rsi
    rdx = t271;

    // 0x180e9dfa0: xor r8, rdi
    r8 = t272;

    // 0x180e9dfa3: imul r8, rdi
    r8 = t273;

    // 0x180e9dfa7: mov rcx, r8
    rcx = v14012;

    // 0x180e9dfaa: shr rcx, 0x3c
    rcx = t274;

    // 0x180e9dfae: mov rsi, r8
    rsi = v14012;

    // 0x180e9dfb1: shr rsi, 0x20
    rsi = t275;

    // 0x180e9dfb5: shr rsi, cl
    rsi = t276;

    // 0x180e9dfb8: xor rsi, r8
    rsi = t277;

    // 0x180e9dfbb: imul rsi, rdi
    rsi = t278;

    // 0x180e9dfbf: xor rsi, rax
    rsi = t279;

    // 0x180e9dfcc: mov r8, r9
    r8 = v13938;

    // 0x180e9dfcf: mov r11, r9
    r11 = v13938;

    // 0x180e9dfd2: xor r8, rdi
    r8 = t280;

    // 0x180e9dfd5: imul r8, rdi
    r8 = t281;

    // 0x180e9dfd9: mov rcx, r8
    rcx = v14072;

    // 0x180e9dfdc: shr rcx, 0x3c
    rcx = t282;

    // 0x180e9dfe0: mov r9, r8
    r9 = v14072;

    // 0x180e9dfe3: shr r9, 0x20
    r9 = t283;

    // 0x180e9dfe7: shr r9, cl
    r9 = t284;

    // 0x180e9dff4: xor rcx, rsi
    rcx = t285;

    // 0x180e9dff7: or rcx, rdx
    rcx = t286;

    // 0x180e9dffa: xor r9, r8
    r9 = t287;

    // 0x180e9dffd: imul r9, rdi
    r9 = t288;

    // 0x180e9e001: xor r9, rax
    r9 = t289;

    // 0x180e9e00e: xor rdx, r9
    rdx = t290;

    // 0x180e9e011: mov rsi, qword ptr [rbp - 0x30]
    rsi = v10259;

    // 0x180e9e01f: mov rsi, r14
    rsi = v13656;

    // 0x180e9e038: imul r15, rdi
    r15 = v14183;

    // 0x180e9e03c: mov rdi, qword ptr [rbp - 0x80]
    rdi = v12480;

    // 0x180e9e040: and dil, sil
    rdi = t291;

    // 0x180e9e043: mov r8, r14
    r8 = v13656;

    // 0x180e9e04a: mov rbx, r10
    rbx = v13915;

    // 0x180e9e061: movzx esi, dil
    rsi = t292;

    // 0x180e9e069: imul r14, rsi
    r14 = t293;

    // 0x180e9e06f: or rdx, rcx
    rdx = t294;

    // 0x180e9e072: sete sil
    rsi = t295;

    // 0x180e9e07a: mov rdx, r11
    rdx = v14063;

    // 0x180e9e087: xor rdx, r10
    rdx = t296;

    // 0x180e9e08a: imul rdx, r10
    rdx = t297;

    // 0x180e9e08e: mov rcx, rdx
    rcx = v14281;

    // 0x180e9e091: shr rcx, 0x3c
    rcx = t298;

    // 0x180e9e095: mov rdi, rdx
    rdi = v14281;

    // 0x180e9e098: shr rdi, 0x20
    rdi = t299;

    // 0x180e9e09c: shr rdi, cl
    rdi = t300;

    // 0x180e9e09f: xor rdi, rdx
    rdi = t301;

    // 0x180e9e0a2: imul rdi, r10
    rdi = t302;

    // 0x180e9e0a6: xor rdi, rax
    rdi = t303;

    // 0x180e9e0b0: mov rax, rdi
    rax = v14321;

    // 0x180e9e0b3: sub rax, rbx
    rax = t304;

    // 0x180e9e0b6: sub rax, r15
    rax = t305;

    // 0x180e9e0b9: sub rax, r14
    rax = t306;

    // 0x180e9e0c6: add r10, rax
    r10 = t307;

    // 0x180e9e0c9: and esi, r8d
    rsi = t308;

    // 0x180e9e0d0: imul r10, rsi
    r10 = t309;

    // 0x180e9e0d4: lea rax, [r14 + r10]
    rax = t310;

    // 0x180e9e0df: add rax, r9
    rax = t311;

    // 0x180e9e0ec: sub r11, rax
    r11 = t312;

    // 0x180e9e0f9: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v10479;

    // 0x180e9e100: mov rsi, rbx
    rsi = v14431;

    // 0x180e9e103: xor rsi, r13
    rsi = v14429;

    // 0x180e9e10a: mov rcx, rsi
    rcx = v14442;

    // 0x180e9e111: mov rdi, rsi
    rdi = v14442;

    // 0x180e9e125: mov rdx, rbx
    rdx = v14431;

    // 0x180e9e128: xor rdx, r8
    rdx = v14471;

    // 0x180e9e12f: mov rcx, rdx
    rcx = v14482;

    // 0x180e9e136: mov rax, rdx
    rax = v14482;

    // 0x180e9e14e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v10259;

    // 0x180e9e15f: imul r11, rcx
    r11 = v14421;

    // 0x180e9e181: mov rdx, rbx
    rdx = v14431;

    // 0x180e9e184: xor rdx, rax
    rdx = v14580;

    // 0x180e9e18b: mov rcx, rdx
    rcx = v14591;

    // 0x180e9e192: mov rsi, rdx
    rsi = v14591;

    // 0x180e9e19c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v12559;

    // 0x180e9e1a0: mov r8, qword ptr [rbp - 0x68]
    r8 = v12690;

    // 0x180e9e1a4: mov r13, qword ptr [rbp - 0x98]
    r13 = v12895;

    // 0x180e9e1db: mov rdx, rbx
    rdx = v14431;

    // 0x180e9e1de: xor rdx, rax
    rdx = v14671;

    // 0x180e9e1e5: mov rcx, rdx
    rcx = v14682;

    // 0x180e9e1ec: mov rsi, rdx
    rsi = v14682;

    // 0x180e9e200: mov r13, qword ptr [rbp - 0x90]
    r13 = v13065;

    // 0x180e9e237: xor rbx, rax
    rbx = v14760;

    // 0x180e9e23e: mov rcx, rbx
    rcx = v14769;

    // 0x180e9e245: mov rsi, rbx
    rsi = v14769;

    // 0x180e9e263: sub rsi, r14
    rsi = t313;

    // 0x180e9e266: sub rsi, r10
    rsi = t314;

    // 0x180e9e269: sub rsi, r11
    rsi = t315;

    // 0x180e9e276: add rax, rsi
    rax = t316;

    // 0x180e9e280: add r9, qword ptr [rbp - 0xe8]
    r9 = t317;

    // 0x180e9e287: add r9, r11
    r9 = t318;

    // 0x180e9e294: add rdx, r9
    rdx = t319;

    // 0x180e9e2a9: add rdx, rax
    rdx = v14892;

    // 0x180e9e2b0: or rcx, qword ptr [rbp - 0xe0]
    rcx = v14542;

    // 0x180e9e2b7: mov rdi, rcx
    rdi = v14946;

    // 0x180e9e2c8: imul rax, qword ptr [rbp - 0xc0]
    rax = t320;

    // 0x180e9e2d0: mov dl, byte ptr [rbp - 4]
    rdx = t321;

    // 0x180e9e2d8: mov sil, byte ptr [rbp - 2]
    rsi = t322;

    // 0x180e9e2dc: or sil, dl
    rsi = t322;

    // 0x180e9e2df: and sil, bl
    rsi = t323;

    // 0x180e9e2e2: mov rcx, qword ptr [rbp - 0x80]
    rcx = v12480;

    // 0x180e9e2e6: not cl
    rcx = t324;

    // 0x180e9e2e8: or cl, dl
    rcx = t324;

    // 0x180e9e2ea: and cl, sil
    rcx = t325;

    // 0x180e9e2ed: movzx ecx, cl
    rcx = t326;

    // 0x180e9e2f0: or rcx, rdi
    rcx = t327;

    // 0x180e9e2f3: imul rax, rcx
    rax = t328;

    // 0x180e9e2f7: add rax, qword ptr [rbp - 0xa8]
    rax = t329;

    // 0x180e9e2fe: mov rdx, qword ptr [rbp - 0x48]
    rdx = v12608;

    // 0x180e9e31b: mov r11, rdi
    r11 = v15061;

    // 0x180e9e33a: mov r15, qword ptr [rbp - 0x130]
    r15 = v10672;

    // 0x180e9e341: lea rcx, [r15 + rsi]
    rcx = t330;

    // 0x180e9e34a: mov r12, qword ptr [rbp - 0x138]
    r12 = v10657;

    // 0x180e9e351: mov r9, r12
    r9 = v15089;

    // 0x180e9e354: sub r9, rcx
    r9 = v15091;

    // 0x180e9e357: mov r8, qword ptr [rbp - 0x40]
    r8 = v11142;

    // 0x180e9e361: mov r13, qword ptr [rbp - 0x50]
    r13 = v11499;

    // 0x180e9e365: imul r8, r13
    r8 = v15111;

    // 0x180e9e36c: add r15, rsi
    r15 = t331;

    // 0x180e9e36f: sub r15, rcx
    r15 = v15133;

    // 0x180e9e372: imul r15, qword ptr [rbp - 0xa0]
    r15 = v15141;

    // 0x180e9e387: mov rbx, qword ptr [rbp - 0x58]
    rbx = v13287;

    // 0x180e9e394: mov r14, qword ptr [rbp - 0x10]
    r14 = v13267;

    // 0x180e9e3d8: mov r9, r12
    r9 = v15089;

    // 0x180e9e3db: add r9, qword ptr [rbp - 0x140]
    r9 = v15270;

    // 0x180e9e3e5: sub r9, rcx
    r9 = v15280;

    // 0x180e9e3e8: add rcx, rdx
    rcx = v15075;

    // 0x180e9e3ee: sub rdi, r15
    rdi = t332;

    // 0x180e9e3f1: sub r10, r15
    r10 = t333;

    // 0x180e9e3f4: sub r9, r15
    r9 = t334;

    // 0x180e9e3f7: add rcx, r15
    rcx = t335;

    // 0x180e9e3fa: mov r11, qword ptr [rbp - 0x20]
    r11 = v14233;

    // 0x180e9e3fe: imul rdi, r11
    rdi = t336;

    // 0x180e9e402: sub r10, rdi
    r10 = t337;

    // 0x180e9e405: sub r9, rdi
    r9 = t338;

    // 0x180e9e408: add rcx, rdi
    rcx = t339;

    // 0x180e9e40b: mov r8, qword ptr [rbp - 0x38]
    r8 = v14376;

    // 0x180e9e40f: imul r10, r8
    r10 = t340;

    // 0x180e9e413: sub r9, r10
    r9 = t341;

    // 0x180e9e416: add rcx, r10
    rcx = t342;

    // 0x180e9e423: add rsi, rcx
    rsi = t343;

    // 0x180e9e426: mov r10, qword ptr [rbp - 0x18]
    r10 = v14946;

    // 0x180e9e42a: imul r9, r10
    r9 = v15380;

    // 0x180e9e42e: add rsi, r9
    rsi = t344;

    // 0x180e9e431: mov rdi, qword ptr [rbp - 0x128]
    rdi = v11047;

    // 0x180e9e438: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v10479;

    // 0x180e9e444: mov rcx, qword ptr [rbp - 0x118]
    rcx = v11477;

    // 0x180e9e44b: or rcx, qword ptr [rbp - 0x120]
    rcx = v11397;

    // 0x180e9e452: mov rcx, qword ptr [rbp - 0x88]
    rcx = v10152;

    // 0x180e9e459: mov r9, qword ptr [rbp - 0x68]
    r9 = v14927;

    // 0x180e9e46b: mov rsi, rcx
    rsi = v15448;

    // 0x180e9e471: mov rax, qword ptr [rbp - 0x28]
    rax = v13754;

    // 0x180e9e477: mov rcx, r10
    rcx = v15406;

    // 0x180e9e47a: or rcx, r8
    rcx = t345;

    // 0x180e9e481: mov r15, qword ptr [rbp - 0xa0]
    r15 = v14163;

    // 0x180e9e488: or rcx, r15
    rcx = t346;

    // 0x180e9e48b: or rcx, r11
    rcx = t347;

    // 0x180e9e48e: or rcx, rdx
    rcx = v15527;

    // 0x180e9e491: imul rcx, rbx
    rcx = t348;

    // 0x180e9e495: add rcx, rdi
    rcx = t349;

    // 0x180e9e4a9: mov rcx, qword ptr [rbp - 0x70]
    rcx = v10257;

    // 0x180e9e4c9: mov rcx, qword ptr [rbp - 0x150]
    rcx = v10492;

    // 0x180e9e4de: add rcx, r11
    rcx = v15586;

    // 0x180e9e4e4: mov rsi, rax
    rsi = v15489;

    // 0x180e9e4eb: sub r10, rsi
    r10 = v15574;

    // 0x180e9e4f1: add r9, r10
    r9 = v15618;

    // 0x180e9e4f4: imul r9, r13
    r9 = v15626;

    // 0x180e9e4f8: sub rcx, rsi
    rcx = v15596;

    // 0x180e9e4fe: mov rax, qword ptr [rbp - 0x48]
    rax = v12608;

    // 0x180e9e524: mov r14, rbx
    r14 = v15677;

    // 0x180e9e52a: mov r11, rcx
    r11 = v15646;

    // 0x180e9e531: mov r13, r15
    r13 = v15518;

    // 0x180e9e53b: mov r12, r8
    r12 = v15703;

    // 0x180e9e54b: mov rax, qword ptr [rbp - 0x58]
    rax = v13287;

    // 0x180e9e55c: mov r12, qword ptr [rbp - 0x10]
    r12 = v13267;

    // 0x180e9e59d: add rsi, rdi
    rsi = v15568;

    // 0x180e9e5a0: sub rbx, r11
    rbx = v15808;

    // 0x180e9e5a6: sub r14, r11
    r14 = v15816;

    // 0x180e9e5af: sub rcx, r11
    rcx = v15646;

    // 0x180e9e5b2: add rsi, r11
    rsi = v15864;

    // 0x180e9e5b5: imul rbx, qword ptr [rbp - 0x20]
    rbx = t350;

    // 0x180e9e5ba: sub r14, rbx
    r14 = t351;

    // 0x180e9e5bd: sub rcx, rbx
    rcx = t352;

    // 0x180e9e5c0: add rsi, rbx
    rsi = t353;

    // 0x180e9e5c3: imul r14, qword ptr [rbp - 0x38]
    r14 = t354;

    // 0x180e9e5c8: sub rcx, r14
    rcx = t355;

    // 0x180e9e5cb: add rsi, r14
    rsi = t356;

    // 0x180e9e5d8: add rdi, rsi
    rdi = t357;

    // 0x180e9e5db: mov rax, qword ptr [rbp - 0x18]
    rax = v14946;

    // 0x180e9e5df: imul rcx, rax
    rcx = v15920;

    // 0x180e9e5e3: add rdi, rcx
    rdi = t358;

    // 0x180e9e5e6: mov rsi, qword ptr [rbp - 0x100]
    rsi = v12815;

    // 0x180e9e5f8: mov r14, qword ptr [rbp - 0x30]
    r14 = v10259;

    // 0x180e9e608: mov rcx, qword ptr [rbp - 0x88]
    rcx = v10152;

    // 0x180e9e632: mov rsi, qword ptr [rbp - 0x48]
    rsi = v12608;

    // 0x180e9e64a: mov r11, r9
    r11 = v16049;

    // 0x180e9e656: mov r12, qword ptr [rbp - 0x160]
    r12 = v10505;

    // 0x180e9e65d: add r12, r10
    r12 = v16024;

    // 0x180e9e660: mov rsi, qword ptr [rbp - 0x50]
    rsi = v11499;

    // 0x180e9e664: or rsi, qword ptr [rbp - 0x28]
    rsi = v16091;

    // 0x180e9e668: mov rbx, rsi
    rbx = v16093;

    // 0x180e9e66e: imul rbx, r12
    rbx = v16083;

    // 0x180e9e67b: mov r8, qword ptr [rbp - 0x58]
    r8 = v13287;

    // 0x180e9e686: mov r14, r11
    r14 = v16067;

    // 0x180e9e6a1: mov r8, qword ptr [rbp - 0x10]
    r8 = v13267;

    // 0x180e9e6b7: mov r14, r11
    r14 = v16209;

    // 0x180e9e6e3: add rcx, r10
    rcx = v16236;

    // 0x180e9e6e6: add r15, r10
    r15 = v16242;

    // 0x180e9e6e9: mov r8, qword ptr [rbp - 0x20]
    r8 = v14233;

    // 0x180e9e6ed: imul rcx, r8
    rcx = t359;

    // 0x180e9e6f1: add rbx, rcx
    rbx = t360;

    // 0x180e9e6f4: sub r15, rcx
    r15 = t361;

    // 0x180e9e6f7: add rdi, rbx
    rdi = t362;

    // 0x180e9e6fa: mov rcx, r12
    rcx = v16083;

    // 0x180e9e6fd: sub rcx, rbx
    rcx = t363;

    // 0x180e9e700: mov rbx, qword ptr [rbp - 0x38]
    rbx = v14376;

    // 0x180e9e704: imul r15, rbx
    r15 = t364;

    // 0x180e9e708: add rdi, r15
    rdi = t365;

    // 0x180e9e70b: sub rcx, r15
    rcx = t366;

    // 0x180e9e70e: imul rcx, rax
    rcx = v16324;

    // 0x180e9e712: add rcx, rdi
    rcx = t367;

    // 0x180e9e715: mov r14, qword ptr [rbp - 0x88]
    r14 = v10152;

    // 0x180e9e72d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v16190;

    // 0x180e9e75e: mov rdi, qword ptr [rbp - 0x168]
    rdi = v10518;

    // 0x180e9e765: mov r10, qword ptr [rbp - 0x158]
    r10 = v10986;

    // 0x180e9e76f: or rdx, r13
    rdx = v15701;

    // 0x180e9e772: imul rdx, rdi
    rdx = v16414;

    // 0x180e9e779: sub rcx, r10
    rcx = v16400;

    // 0x180e9e77c: imul rcx, r8
    rcx = t368;

    // 0x180e9e780: sub r9, r10
    r9 = v16406;

    // 0x180e9e783: add r10, rcx
    r10 = v16449;

    // 0x180e9e786: sub r9, rcx
    r9 = t369;

    // 0x180e9e789: add rcx, rdx
    rcx = t370;

    // 0x180e9e78c: sub rdi, rcx
    rdi = t371;

    // 0x180e9e78f: imul r9, rbx
    r9 = t372;

    // 0x180e9e793: mov r15, rbx
    r15 = v16310;

    // 0x180e9e796: add r10, r9
    r10 = t373;

    // 0x180e9e799: mov rcx, rdi
    rcx = v16485;

    // 0x180e9e79c: sub rcx, r9
    rcx = t374;

    // 0x180e9e79f: imul rcx, rax
    rcx = v16509;

    // 0x180e9e7a3: mov rbx, rax
    rbx = v15946;

    // 0x180e9e7a6: add rcx, r10
    rcx = t375;

    // 0x180e9e7ba: mov rdx, qword ptr [rbp - 0x78]
    rdx = v13212;

    // 0x180e9e7d0: mov r10, qword ptr [rbp - 0x170]
    r10 = v10531;

    // 0x180e9e7d7: add r10, r9
    r10 = t376;

    // 0x180e9e7da: imul rsi, r10
    rsi = v16558;

    // 0x180e9e7de: sub r9, rsi
    r9 = t377;

    // 0x180e9e7e1: mov r11, qword ptr [rbp - 0x148]
    r11 = v11817;

    // 0x180e9e7e8: add r11, r9
    r11 = t378;

    // 0x180e9e7f5: mov rax, qword ptr [rbp - 0x48]
    rax = v12608;

    // 0x180e9e7fd: lea rdi, [r9 + rax]
    rdi = t379;

    // 0x180e9e801: add rdx, r9
    rdx = t380;

    // 0x180e9e804: imul r11, r13
    r11 = v16580;

    // 0x180e9e808: sub r10, rsi
    r10 = t381;

    // 0x180e9e80b: sub r10, r11
    r10 = t382;

    // 0x180e9e80e: add rsi, rcx
    rsi = t383;

    // 0x180e9e811: sub rdi, r11
    rdi = t384;

    // 0x180e9e814: sub rdx, r11
    rdx = t385;

    // 0x180e9e817: add rsi, r11
    rsi = t386;

    // 0x180e9e81a: imul rdi, r8
    rdi = t387;

    // 0x180e9e81e: sub rdx, rdi
    rdx = t388;

    // 0x180e9e821: mov rcx, r10
    rcx = v16618;

    // 0x180e9e824: sub rcx, rdi
    rcx = t389;

    // 0x180e9e827: add rsi, rdi
    rsi = t390;

    // 0x180e9e82a: imul rdx, r15
    rdx = t391;

    // 0x180e9e82e: sub rcx, rdx
    rcx = t392;

    // 0x180e9e831: add rsi, rdx
    rsi = t393;

    // 0x180e9e834: imul rcx, rbx
    rcx = v16692;

    // 0x180e9e838: add rsi, rcx
    rsi = t394;

    // 0x180e9e842: mov rcx, r13
    rcx = v15701;

    // 0x180e9e845: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v10544;

    // 0x180e9e85e: add rdx, rdi
    rdx = v16733;

    // 0x180e9e87d: add rsi, rdi
    rsi = v16761;

    // 0x180e9e884: add rdx, rsi
    rdx = v16773;

    // 0x180e9e887: sub rdi, rsi
    rdi = v16761;

    // 0x180e9e88f: add rdi, rdx
    rdi = v16777;

    // 0x180e9e892: mov rcx, qword ptr [rbp - 0x188]
    rcx = v10357;

    // 0x180e9e899: mov r9, rcx
    r9 = v16805;

    // 0x180e9e8b2: mov rdx, qword ptr [rbp - 0x178]
    rdx = v10570;

    // 0x180e9e8bc: mov rbx, qword ptr [rbp - 0x180]
    rbx = v10557;

    // 0x180e9e8e0: mov r11, qword ptr [rbp - 0xd0]
    r11 = v11181;

    // 0x180e9e8e7: mov rdx, r11
    rdx = v16869;

    // 0x180e9e8ea: xor rdx, rax
    rdx = v16867;

    // 0x180e9e8f1: mov rcx, rdx
    rcx = v16880;

    // 0x180e9e8f8: mov r10, rdx
    r10 = v16880;

    // 0x180e9e913: mov rdx, r11
    rdx = v16869;

    // 0x180e9e916: xor rdx, rax
    rdx = v16920;

    // 0x180e9e91d: mov rcx, rdx
    rcx = v16931;

    // 0x180e9e920: mov r11, rdx
    r11 = v16931;

    // 0x180e9e970: mov rdx, qword ptr [rbp - 0x28]
    rdx = v13754;

    // 0x180e9e974: mov rcx, rdx
    rcx = v17018;

    // 0x180e9e97b: mov r10, rdx
    r10 = v17018;

    // 0x180e9e97e: mov r8, rdx
    r8 = v17018;

    // 0x180e9e985: sub r9, r10
    r9 = v16809;

    // 0x180e9e988: mov rdx, r14
    rdx = v16821;

    // 0x180e9e98b: sbb rdx, rcx
    rdx = v17042;

    // 0x180e9e9ae: mov r15, qword ptr [rbp - 0x50]
    r15 = v11499;

    // 0x180e9e9b2: imul r9, r15
    r9 = v17080;

    // 0x180e9e9b6: imul r11, r15
    r11 = v17070;

    // 0x180e9e9ba: sub rsi, r10
    rsi = v16851;

    // 0x180e9e9bd: sbb rbx, rcx
    rbx = v16859;

    // 0x180e9e9c6: mov r12, qword ptr [rbp - 0x80]
    r12 = v12480;

    // 0x180e9e9ca: mov rax, qword ptr [rbp - 0xb0]
    rax = v10301;

    // 0x180e9e9d1: and r12d, eax
    r12 = t395;

    // 0x180e9e9d4: mov r14, qword ptr [rbp - 0x60]
    r14 = v10712;

    // 0x180e9e9f8: mov r14, qword ptr [rbp - 0x38]
    r14 = v14376;

    // 0x180e9e9fc: or edx, r14d
    rdx = t396;

    // 0x180e9e9ff: mov rax, r12
    rax = v17135;

    // 0x180e9ea02: or eax, edx
    rax = t397;

    // 0x180e9ea08: mov rdx, rax
    rdx = v17205;

    // 0x180e9ea0b: mov rax, rsi
    rax = v17114;

    // 0x180e9ea11: add rdx, rbx
    rdx = v17212;

    // 0x180e9ea14: add r10, qword ptr [rbp - 0x190]
    r10 = v10377;

    // 0x180e9ea22: mov r12, qword ptr [rbp - 0x88]
    r12 = v10152;

    // 0x180e9ea37: add r10, rax
    r10 = v17220;

    // 0x180e9ea5e: imul rax, r15
    rax = v17318;

    // 0x180e9ea6f: imul rcx, r13
    rcx = v17332;

    // 0x180e9ea83: mov r9, qword ptr [rbp - 0x20]
    r9 = v14233;

    // 0x180e9ea87: imul rax, r9
    rax = t398;

    // 0x180e9ea8b: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v14321;

    // 0x180e9ea92: sub rdx, rcx
    rdx = t399;

    // 0x180e9ea95: sub rdx, rax
    rdx = t400;

    // 0x180e9ea98: mov rsi, rdx
    rsi = v17378;

    // 0x180e9eaa5: add rdx, rsi
    rdx = t401;

    // 0x180e9eaaf: add rcx, rax
    rcx = t402;

    // 0x180e9eabc: add rax, rcx
    rax = t403;

    // 0x180e9eabf: imul rdx, r14
    rdx = t404;

    // 0x180e9eac3: add rax, rdx
    rax = t405;

    // 0x180e9eadc: add rcx, qword ptr [rbp - 0x1a0]
    rcx = v10453;

    // 0x180e9eafb: add rax, rdx
    rax = v17467;

    // 0x180e9eafe: imul rax, r15
    rax = v17469;

    // 0x180e9eb12: imul rsi, r13
    rsi = v17491;

    // 0x180e9eb26: imul rdi, r9
    rdi = t406;

    // 0x180e9eb2a: sub rdx, rdi
    rdx = t407;

    // 0x180e9eb37: add r9, rdx
    r9 = t408;

    // 0x180e9eb3a: imul r9, r14
    r9 = t409;

    // 0x180e9eb3e: sub rdx, r9
    rdx = t410;

    // 0x180e9eb4b: add r10, rdx
    r10 = t411;

    // 0x180e9eb4e: imul r10, qword ptr [rbp - 0x18]
    r10 = v17557;

    // 0x180e9eb59: add rax, rdi
    rax = t412;

    // 0x180e9eb5c: add rax, r9
    rax = t413;

    // 0x180e9eb5f: add rax, r10
    rax = t414;

    // 0x180e9eb6c: add rcx, rax
    rcx = t415;

    // 0x180e9eb6f: add rcx, qword ptr [rbp - 0x68]
    rcx = t416;

    // 0x180e9eb7a: pop rbp
    rbp = v9335;

    // 0x1803bc1e1: mov rsp, r12
    rsp = v17249;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = 0x0;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v15032;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v2049;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v15412;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v15545;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8097;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = 0x0;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v15952;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v16336;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v16523;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v16712;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v16797;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803bc1f1: ret
    rsp = 0x7fff001ff160;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t417;
    *(uint8_t*)0x7fff001fee4e = t418;
    *(uint8_t*)0x7fff001fee4d = t419;
    *(uint8_t*)0x7fff001fee4c = t420;
    *(uint8_t*)0x7fff001fee4b = t421;
    *(uint8_t*)0x7fff001fee4a = t422;
    *(uint8_t*)0x7fff001fee49 = t423;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t424;
    *(uint8_t*)0x7fff001fee7e = t425;
    *(uint8_t*)0x7fff001fee7d = t426;
    *(uint8_t*)0x7fff001fee7c = t427;
    *(uint8_t*)0x7fff001fee7b = t428;
    *(uint8_t*)0x7fff001fee7a = t429;
    *(uint8_t*)0x7fff001fee79 = t430;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t431;
    *(uint8_t*)0x7fff001fee26 = t432;
    *(uint8_t*)0x7fff001fee25 = t433;
    *(uint8_t*)0x7fff001fee24 = t434;
    *(uint8_t*)0x7fff001fee23 = t435;
    *(uint8_t*)0x7fff001fee22 = t436;
    *(uint8_t*)0x7fff001fee21 = t437;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t438;
    *(uint8_t*)0x7fff001feebe = t439;
    *(uint8_t*)0x7fff001feebd = t440;
    *(uint8_t*)0x7fff001feebc = t441;
    *(uint8_t*)0x7fff001feebb = t442;
    *(uint8_t*)0x7fff001feeba = t443;
    *(uint8_t*)0x7fff001feeb9 = t444;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t445;
    *(uint8_t*)0x7fff001feec6 = t446;
    *(uint8_t*)0x7fff001feec5 = t447;
    *(uint8_t*)0x7fff001feec4 = t448;
    *(uint8_t*)0x7fff001feec3 = t449;
    *(uint8_t*)0x7fff001feec2 = t450;
    *(uint8_t*)0x7fff001feec1 = t451;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t452;
    *(uint8_t*)0x7fff001feee6 = t453;
    *(uint8_t*)0x7fff001feee5 = t454;
    *(uint8_t*)0x7fff001feee4 = t455;
    *(uint8_t*)0x7fff001feee3 = t456;
    *(uint8_t*)0x7fff001feee2 = t457;
    *(uint8_t*)0x7fff001feee1 = t458;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t459;
    *(uint8_t*)0x7fff001feefe = t460;
    *(uint8_t*)0x7fff001feefd = t461;
    *(uint8_t*)0x7fff001feefc = t462;
    *(uint8_t*)0x7fff001feefb = t463;
    *(uint8_t*)0x7fff001feefa = t464;
    *(uint8_t*)0x7fff001feef9 = t465;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t466;
    *(uint8_t*)0x7fff001fef0e = t467;
    *(uint8_t*)0x7fff001fef0d = t468;
    *(uint8_t*)0x7fff001fef0c = t469;
    *(uint8_t*)0x7fff001fef0b = t470;
    *(uint8_t*)0x7fff001fef0a = t471;
    *(uint8_t*)0x7fff001fef09 = t472;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t473;
    *(uint8_t*)0x7fff001fef36 = t474;
    *(uint8_t*)0x7fff001fef35 = t475;
    *(uint8_t*)0x7fff001fef34 = t476;
    *(uint8_t*)0x7fff001fef33 = t477;
    *(uint8_t*)0x7fff001fef32 = t478;
    *(uint8_t*)0x7fff001fef31 = t479;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t480;
    *(uint8_t*)0x7fff001fef66 = t481;
    *(uint8_t*)0x7fff001fef65 = t482;
    *(uint8_t*)0x7fff001fef64 = t483;
    *(uint8_t*)0x7fff001fef63 = t484;
    *(uint8_t*)0x7fff001fef62 = t485;
    *(uint8_t*)0x7fff001fef61 = t486;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t487;
    *(uint8_t*)0x7fff001fef7e = t488;
    *(uint8_t*)0x7fff001fef7d = t489;
    *(uint8_t*)0x7fff001fef7c = t490;
    *(uint8_t*)0x7fff001fef7b = t491;
    *(uint8_t*)0x7fff001fef7a = t492;
    *(uint8_t*)0x7fff001fef79 = t493;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t494;
    *(uint8_t*)0x7fff001fefbe = t495;
    *(uint8_t*)0x7fff001fefbd = t496;
    *(uint8_t*)0x7fff001fefbc = t497;
    *(uint8_t*)0x7fff001fefbb = t498;
    *(uint8_t*)0x7fff001fefba = t499;
    *(uint8_t*)0x7fff001fefb9 = t500;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039bb4a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801502a8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801502b9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1811d9bae: push rbp
    *(uint8_t*)0x7fff001fee37 = t494;
    *(uint8_t*)0x7fff001fee36 = t495;
    *(uint8_t*)0x7fff001fee35 = t496;
    *(uint8_t*)0x7fff001fee34 = t497;
    *(uint8_t*)0x7fff001fee33 = t498;
    *(uint8_t*)0x7fff001fee32 = t499;
    *(uint8_t*)0x7fff001fee31 = t500;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1811d9be3: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x76f34b4314cc1a41;

    // 0x1811d9bf6: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x76f34b4314cc1a42;

    // 0x1811d9c23: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v2840;

    // 0x1811d9c2d: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2897;

    // 0x1811d9c4b: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2927;

    // 0x1811d9c79: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2987;

    // 0x1811d9ca7: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3047;

    // 0x1811d9d09: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x1811d9d24: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x1811d9d34: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3235;

    // 0x1811d9d45: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2796;

    // 0x1811d9d6d: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t501;
    *(uint8_t*)0x7fff001fed3e = t502;
    *(uint8_t*)0x7fff001fed3d = t503;
    *(uint8_t*)0x7fff001fed3c = t504;
    *(uint8_t*)0x7fff001fed3b = t505;
    *(uint8_t*)0x7fff001fed3a = t506;
    *(uint8_t*)0x7fff001fed39 = t507;
    *(uint64_t*)0x7fff001fed38 = v3274;

    // 0x1811d9d78: cmp rcx, rax
    *(bytes<0>*)<sym> = t508;

    // 0x1811d9d7b: mov r10d, esi
    *(bytes<0>*)<sym> = t509;

    // 0x1811d9d7e: adc r10d, 0
    *(bytes<0>*)<sym> = t510;

    // 0x1811d9d93: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t511;
    *(uint8_t*)0x7fff001fedde = t512;
    *(uint8_t*)0x7fff001feddd = t513;
    *(uint8_t*)0x7fff001feddc = t514;
    *(uint8_t*)0x7fff001feddb = t515;
    *(uint8_t*)0x7fff001fedda = t516;
    *(uint8_t*)0x7fff001fedd9 = t517;
    *(uint64_t*)0x7fff001fedd8 = v3352;

    // 0x1811d9da4: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3375;

    // 0x1811d9dbb: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3420;

    // 0x1811d9dbf: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1811d9dc3: adc esi, -1
    *(bytes<0>*)<sym> = t518;

    // 0x1811d9dcb: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d9e50: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t519;
    *(uint8_t*)0x7fff001fed5e = t520;
    *(uint8_t*)0x7fff001fed5d = t521;
    *(uint8_t*)0x7fff001fed5c = t522;
    *(uint8_t*)0x7fff001fed5b = t523;
    *(uint8_t*)0x7fff001fed5a = t524;
    *(uint8_t*)0x7fff001fed59 = t525;
    *(uint64_t*)0x7fff001fed58 = v3504;

    // 0x1811d9e79: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t526;
    *(uint8_t*)0x7fff001fed66 = t527;
    *(uint8_t*)0x7fff001fed65 = t528;
    *(uint8_t*)0x7fff001fed64 = t529;
    *(uint8_t*)0x7fff001fed63 = t530;
    *(uint8_t*)0x7fff001fed62 = t531;
    *(uint8_t*)0x7fff001fed61 = t532;
    *(uint64_t*)0x7fff001fed60 = v3549;

    // 0x1811d9ec5: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v3767;

    // 0x1811d9ed0: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t533;
    *(uint8_t*)0x7fff001fed56 = t534;
    *(uint8_t*)0x7fff001fed55 = t535;
    *(uint8_t*)0x7fff001fed54 = t536;
    *(uint8_t*)0x7fff001fed53 = t537;
    *(uint8_t*)0x7fff001fed52 = t538;
    *(uint8_t*)0x7fff001fed51 = t539;
    *(uint64_t*)0x7fff001fed50 = v3780;

    // 0x1811d9edb: mov qword ptr [rbp - 0x1a8], r14
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint8_t*)0x7fff001fec8b = 0x7f;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xb6;
    *(uint64_t*)0x7fff001fec88 = v3793;

    // 0x1811d9ee6: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t540;
    *(uint8_t*)0x7fff001fede6 = t541;
    *(uint8_t*)0x7fff001fede5 = t542;
    *(uint8_t*)0x7fff001fede4 = t543;
    *(uint8_t*)0x7fff001fede3 = t544;
    *(uint8_t*)0x7fff001fede2 = t545;
    *(uint8_t*)0x7fff001fede1 = t546;
    *(uint64_t*)0x7fff001fede0 = v3806;

    // 0x1811d9ef8: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = t547;
    *(uint8_t*)0x7fff001fecce = t548;
    *(uint8_t*)0x7fff001feccd = t549;
    *(uint8_t*)0x7fff001feccc = t550;
    *(uint8_t*)0x7fff001feccb = t551;
    *(uint8_t*)0x7fff001fecca = t552;
    *(uint8_t*)0x7fff001fecc9 = t553;
    *(uint64_t*)0x7fff001fecc8 = v3821;

    // 0x1811d9f06: mov qword ptr [rbp - 0x170], r13
    *(uint8_t*)0x7fff001fecc7 = t554;
    *(uint8_t*)0x7fff001fecc6 = t555;
    *(uint8_t*)0x7fff001fecc5 = t556;
    *(uint8_t*)0x7fff001fecc4 = t557;
    *(uint8_t*)0x7fff001fecc3 = t558;
    *(uint8_t*)0x7fff001fecc2 = t559;
    *(uint8_t*)0x7fff001fecc1 = t560;
    *(uint64_t*)0x7fff001fecc0 = v3834;

    // 0x1811d9f14: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t561;
    *(uint8_t*)0x7fff001fed4e = t562;
    *(uint8_t*)0x7fff001fed4d = t563;
    *(uint8_t*)0x7fff001fed4c = t564;
    *(uint8_t*)0x7fff001fed4b = t565;
    *(uint8_t*)0x7fff001fed4a = t566;
    *(uint8_t*)0x7fff001fed49 = t567;
    *(uint64_t*)0x7fff001fed48 = v3847;

    // 0x1811d9f22: mov qword ptr [rbp - 0xf0], r13
    *(uint64_t*)0x7fff001fed40 = v3860;

    // 0x1811d9f30: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = t568;
    *(uint8_t*)0x7fff001fed26 = t569;
    *(uint8_t*)0x7fff001fed25 = t570;
    *(uint8_t*)0x7fff001fed24 = t571;
    *(uint8_t*)0x7fff001fed23 = t572;
    *(uint8_t*)0x7fff001fed22 = t573;
    *(uint8_t*)0x7fff001fed21 = t574;
    *(uint64_t*)0x7fff001fed20 = v3873;

    // 0x1811d9f3e: mov qword ptr [rbp - 0x190], r13
    *(uint8_t*)0x7fff001feca7 = t575;
    *(uint8_t*)0x7fff001feca6 = t576;
    *(uint8_t*)0x7fff001feca5 = t577;
    *(uint8_t*)0x7fff001feca4 = t578;
    *(uint8_t*)0x7fff001feca3 = t579;
    *(uint8_t*)0x7fff001feca2 = t580;
    *(uint8_t*)0x7fff001feca1 = t581;
    *(uint64_t*)0x7fff001feca0 = v3886;

    // 0x1811d9f4c: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3899;

    // 0x1811d9f57: mov qword ptr [rbp - 0x1a0], r13
    *(uint8_t*)0x7fff001fec97 = t582;
    *(uint8_t*)0x7fff001fec96 = t583;
    *(uint8_t*)0x7fff001fec95 = t584;
    *(uint8_t*)0x7fff001fec94 = t585;
    *(uint8_t*)0x7fff001fec93 = t586;
    *(uint8_t*)0x7fff001fec92 = t587;
    *(uint8_t*)0x7fff001fec91 = t588;
    *(uint64_t*)0x7fff001fec90 = v3912;

    // 0x1811d9f65: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3925;

    // 0x1811d9f7e: mov qword ptr [rcx + rdi], r13
    *(uint64_t*)0x7fff001ff110 = v3942;

    // 0x1811d9fa0: cmp rax, rcx
    *(bytes<0>*)<sym> = t589;

    // 0x1811d9fb5: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3989;

    // 0x1811d9fce: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4006;

    // 0x1811d9fe3: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4021;

    // 0x1811d9ff8: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4036;

    // 0x1811da00d: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4051;

    // 0x1811da01c: and eax, esi
    *(bytes<0>*)<sym> = t590;

    // 0x1811da043: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t591;
    *(uint8_t*)0x7fff001fee16 = t592;
    *(uint8_t*)0x7fff001fee15 = t593;
    *(uint8_t*)0x7fff001fee14 = t594;
    *(uint8_t*)0x7fff001fee13 = t595;
    *(uint8_t*)0x7fff001fee12 = t596;
    *(uint8_t*)0x7fff001fee11 = t597;
    *(uint64_t*)0x7fff001fee10 = v4076;

    // 0x1811da095: cmp rsi, rcx
    *(bytes<0>*)<sym> = v4183;

    // 0x1811da0e7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4305;

    // 0x1811da0f1: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v4325;

    // 0x1811da104: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1811da116: cmp r15, qword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = v4395;

    // 0x1811da195: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811da19c: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v4569;

    // 0x1811da1a4: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4582;

    // 0x1811da1b5: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v4478;

    // 0x1811da1db: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v4534;

    // 0x1811da1f1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811da202: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4701;

    // 0x1811da20d: mov dword ptr [rbp - 0xb8], r10d
    *(uint32_t*)0x7fff001fed78 = 0x1;

    // 0x1811da218: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4723;

    // 0x1811da23c: cmp rsi, rcx
    *(bytes<0>*)<sym> = t598;

    // 0x1811da23f: adc r14d, 0
    *(bytes<0>*)<sym> = t599;

    // 0x1811da243: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1811da247: adc r14d, -1
    *(bytes<0>*)<sym> = t600;

    // 0x1811da2bf: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t601;
    *(uint8_t*)0x7fff001fed6e = t602;
    *(uint8_t*)0x7fff001fed6d = t603;
    *(uint8_t*)0x7fff001fed6c = t604;
    *(uint8_t*)0x7fff001fed6b = t605;
    *(uint8_t*)0x7fff001fed6a = t606;
    *(uint8_t*)0x7fff001fed69 = t607;
    *(uint64_t*)0x7fff001fed68 = v4967;

    // 0x1811da2c9: mov dword ptr [rbp - 0xb0], ecx
    *(uint32_t*)0x7fff001fed80 = t608;

    // 0x1811da310: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = t609;

    // 0x1811da353: cmp r11, rcx
    *(bytes<0>*)<sym> = t610;

    // 0x1811da35a: mov dword ptr [rbp - 0x98], esi
    *(uint32_t*)0x7fff001fed98 = t611;

    // 0x1811da363: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v5168;

    // 0x1811da3a5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811da3ab: mov dword ptr [rbp - 0x108], eax
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x1;
    *(uint32_t*)0x7fff001fed28 = 0x1;

    // 0x1811da3b5: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5272;

    // 0x1811da3d6: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4323;

    // 0x1811da3da: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5313;

    // 0x1811da3e4: cmp rcx, rax
    *(bytes<0>*)<sym> = v5343;

    // 0x1811da45e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811da464: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5515;

    // 0x1811da49e: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x7c;
    *(uint8_t*)0x7fff001fed0e = 0x19;
    *(uint8_t*)0x7fff001fed0d = 0xcf;
    *(uint8_t*)0x7fff001fed0c = 0xd0;
    *(uint8_t*)0x7fff001fed0b = 0xc2;
    *(uint8_t*)0x7fff001fed0a = 0x3;
    *(uint8_t*)0x7fff001fed09 = 0x53;
    *(uint64_t*)0x7fff001fed08 = v5489;

    // 0x1811da4b4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811da4ba: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5623;

    // 0x1811da503: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811da509: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5720;

    // 0x1811da518: mov dword ptr [rbp - 0x104], eax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint32_t*)0x7fff001fed2c = 0x1;

    // 0x1811da526: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5746;

    // 0x1811da536: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5780;

    // 0x1811da58e: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5895;

    // 0x1811da5a4: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v5918;

    // 0x1811da5cb: cmp r9, rsi
    *(bytes<0>*)<sym> = v5948;

    // 0x1811da5ce: adc r8d, ebx
    *(bytes<0>*)<sym> = t612;

    // 0x1811da6d7: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6285;

    // 0x1811da720: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6bdee26e064ffacf;

    // 0x1811da762: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6462;

    // 0x1811da785: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t613;
    *(uint8_t*)0x7fff001fed76 = t614;
    *(uint8_t*)0x7fff001fed75 = t615;
    *(uint8_t*)0x7fff001fed74 = t616;
    *(uint8_t*)0x7fff001fed73 = t617;
    *(uint8_t*)0x7fff001fed72 = t618;
    *(uint8_t*)0x7fff001fed71 = t619;
    *(uint64_t*)0x7fff001fed70 = v6451;

    // 0x1811da7be: mov r11d, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t608;

    // 0x1811da7c5: and r9d, r11d
    *(bytes<0>*)<sym> = t620;

    // 0x1811da7c8: mov r14d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t611;

    // 0x1811da7cf: and r9d, r14d
    *(bytes<0>*)<sym> = t621;

    // 0x1811da7d5: and ecx, r11d
    *(bytes<0>*)<sym> = t620;

    // 0x1811da7db: and ecx, r14d
    *(bytes<0>*)<sym> = t622;

    // 0x1811da7e1: and r14d, r9d
    *(bytes<0>*)<sym> = t623;

    // 0x1811da817: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x4f;
    *(uint8_t*)0x7fff001fed7e = 0x92;
    *(uint8_t*)0x7fff001fed7d = 0x38;
    *(uint8_t*)0x7fff001fed7c = 0xc0;
    *(uint8_t*)0x7fff001fed7b = 0x27;
    *(uint8_t*)0x7fff001fed7a = 0x15;
    *(uint8_t*)0x7fff001fed79 = 0x22;
    *(uint64_t*)0x7fff001fed78 = v6680;

    // 0x1811da81e: mov ecx, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t609;

    // 0x1811da82a: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6710;

    // 0x1811da83e: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v6742;

    // 0x1811da85f: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v6787;

    // 0x1811da8a0: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v6732;

    // 0x1811da8ae: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t624;
    *(uint8_t*)0x7fff001fed8e = t625;
    *(uint8_t*)0x7fff001fed8d = t626;
    *(uint8_t*)0x7fff001fed8c = t627;
    *(uint8_t*)0x7fff001fed8b = t628;
    *(uint8_t*)0x7fff001fed8a = t629;
    *(uint8_t*)0x7fff001fed89 = t630;
    *(uint64_t*)0x7fff001fed88 = v6783;

    // 0x1811da8c7: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t631;
    *(uint8_t*)0x7fff001fed86 = t632;
    *(uint8_t*)0x7fff001fed85 = t633;
    *(uint8_t*)0x7fff001fed84 = t634;
    *(uint8_t*)0x7fff001fed83 = t635;
    *(uint8_t*)0x7fff001fed82 = t636;
    *(uint8_t*)0x7fff001fed81 = t637;
    *(uint64_t*)0x7fff001fed80 = v6937;

    // 0x1811da918: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t638;
    *(uint8_t*)0x7fff001fed5e = t639;
    *(uint8_t*)0x7fff001fed5d = t640;
    *(uint8_t*)0x7fff001fed5c = t641;
    *(uint8_t*)0x7fff001fed5b = t642;
    *(uint8_t*)0x7fff001fed5a = t643;
    *(uint8_t*)0x7fff001fed59 = t644;
    *(uint64_t*)0x7fff001fed58 = v7029;

    // 0x1811da92d: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7053;

    // 0x1811da9fe: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7307;

    // 0x1811daa1b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7340;

    // 0x1811daa56: mov qword ptr [r13 + rcx], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7340;

    // 0x1811daa72: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x76e266999fbb5ed2;

    // 0x1811daab2: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v7507;

    // 0x1811daae3: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7451;

    // 0x1811daafe: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v7628;

    // 0x1811dab47: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fee40 = v7628;

    // 0x1811dab4b: mov qword ptr [r13 + 8], rax
    *(uint64_t*)0x7fff001fee48 = v7708;

    // 0x1811dab63: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7659;

    // 0x1811dabb8: movzx r10d, dl
    *(bytes<0>*)<sym> = t645;
    *(bytes<0>*)<sym> = t646;

    // 0x1811dabe5: mov qword ptr [r13 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t647;
    *(uint8_t*)0x7fff001feee6 = t648;
    *(uint8_t*)0x7fff001feee5 = t649;
    *(uint8_t*)0x7fff001feee4 = t650;
    *(uint8_t*)0x7fff001feee3 = t651;
    *(uint8_t*)0x7fff001feee2 = t652;
    *(uint8_t*)0x7fff001feee1 = t653;
    *(uint64_t*)0x7fff001feee0 = v7924;

    // 0x1811dac01: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7706;

    // 0x1811dac0b: mov qword ptr [r13 + 0xb8], rcx
    *(uint64_t*)0x7fff001feef8 = v7966;

    // 0x1811dac15: movzx ecx, dil
    *(bytes<0>*)<sym> = t654;
    *(bytes<0>*)<sym> = t655;

    // 0x1811dac19: movzx eax, al
    *(bytes<0>*)<sym> = t654;
    *(bytes<0>*)<sym> = t656;

    // 0x1811dac1c: and ecx, eax
    *(bytes<0>*)<sym> = t657;

    // 0x1811dac21: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t658;
    *(uint8_t*)0x7fff001fedb6 = t659;
    *(uint8_t*)0x7fff001fedb5 = t660;
    *(uint8_t*)0x7fff001fedb4 = t661;
    *(uint8_t*)0x7fff001fedb3 = t662;
    *(uint8_t*)0x7fff001fedb2 = t663;
    *(uint8_t*)0x7fff001fedb1 = t664;
    *(uint64_t*)0x7fff001fedb0 = v8001;

    // 0x1811dac36: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8025;

    // 0x1811dac3e: movzx ecx, r10b
    *(bytes<0>*)<sym> = t665;
    *(bytes<0>*)<sym> = t666;

    // 0x1811dac45: and eax, edx
    *(bytes<0>*)<sym> = t667;

    // 0x1811dac47: and eax, ecx
    *(bytes<0>*)<sym> = t668;

    // 0x1811dac61: mov qword ptr [r13 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t669;
    *(uint8_t*)0x7fff001fef0e = t670;
    *(uint8_t*)0x7fff001fef0d = t671;
    *(uint8_t*)0x7fff001fef0c = t672;
    *(uint8_t*)0x7fff001fef0b = t673;
    *(uint8_t*)0x7fff001fef0a = t674;
    *(uint8_t*)0x7fff001fef09 = t675;
    *(uint64_t*)0x7fff001fef08 = v8097;

    // 0x1811dac80: mov qword ptr [r13 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v8132;

    // 0x1811dacaf: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8173;

    // 0x1811dad03: mov ecx, dword ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = t676;

    // 0x1811dad51: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8326;

    // 0x1811dad58: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x86;
    *(uint8_t*)0x7fff001feda6 = 0xd1;
    *(uint8_t*)0x7fff001feda5 = 0xca;
    *(uint8_t*)0x7fff001feda4 = 0xef;
    *(uint8_t*)0x7fff001feda3 = 0xa3;
    *(uint8_t*)0x7fff001feda2 = 0x9c;
    *(uint8_t*)0x7fff001feda1 = 0x6e;
    *(uint64_t*)0x7fff001feda0 = v8341;

    // 0x1811dadb3: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8454;

    // 0x1811dadd3: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v8487;

    // 0x1811dade8: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v8512;

    // 0x1811dadf6: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8543;

    // 0x1811dae12: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8588;

    // 0x1811dae30: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v8625;

    // 0x1811dae60: mov qword ptr [rsi + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v8673;

    // 0x1811daeb5: mov qword ptr [rsi + 0x120], r14
    *(uint64_t*)0x7fff001fef60 = v8778;

    // 0x1811daf18: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v8900;

    // 0x1811daf48: mov qword ptr [r12 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t677;
    *(uint8_t*)0x7fff001fefb6 = t678;
    *(uint8_t*)0x7fff001fefb5 = t679;
    *(uint8_t*)0x7fff001fefb4 = t680;
    *(uint8_t*)0x7fff001fefb3 = t572;
    *(uint8_t*)0x7fff001fefb2 = t573;
    *(uint8_t*)0x7fff001fefb1 = t574;
    *(uint64_t*)0x7fff001fefb0 = v8979;

    // 0x1811daf6c: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v9014;

    // 0x1811daf74: mov qword ptr [r12 + 0x190], r8
    *(uint64_t*)0x7fff001fefd0 = v8862;

    // 0x1811dafe8: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9172;

    // 0x1811daffe: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9193;

    // 0x1811db01e: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v9224;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v9339;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint128_t*)0x7fff001ff128 = 0x0;
    *(uint128_t*)0x7fff001ff118 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t681;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff117 = v9023;
    *(uint8_t*)0x7fff001ff116 = v9024;
    *(uint8_t*)0x7fff001ff115 = v9025;
    *(uint8_t*)0x7fff001ff114 = v9026;
    *(uint8_t*)0x7fff001ff113 = v9027;
    *(uint8_t*)0x7fff001ff112 = v9028;
    *(uint8_t*)0x7fff001ff111 = v9029;
    *(uint8_t*)0x7fff001ff10f = v8988;
    *(uint8_t*)0x7fff001ff10e = v8989;
    *(uint8_t*)0x7fff001ff10d = v8990;
    *(uint8_t*)0x7fff001ff10c = v8991;
    *(uint8_t*)0x7fff001ff10b = v8992;
    *(uint8_t*)0x7fff001ff10a = v8993;
    *(uint8_t*)0x7fff001ff109 = v8994;
    *(uint128_t*)0x7fff001ff108 = v9425;
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint8_t*)0x7fff001ff100 = 0x0;
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x0;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint8_t*)0x7fff001ff0f0 = 0x0;
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint128_t*)0x7fff001ff0e8 = 0x0;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint8_t*)0x7fff001ff0e0 = 0x0;
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint128_t*)0x7fff001ff0d8 = 0x0;
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint8_t*)0x7fff001ff0c0 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t682;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v8106;
    *(uint8_t*)0x7fff001ff066 = v8107;
    *(uint8_t*)0x7fff001ff065 = v8108;
    *(uint8_t*)0x7fff001ff064 = v8109;
    *(uint8_t*)0x7fff001ff063 = v8110;
    *(uint8_t*)0x7fff001ff062 = v8111;
    *(uint8_t*)0x7fff001ff061 = v8112;
    *(uint8_t*)0x7fff001ff060 = v8113;
    *(uint8_t*)0x7fff001ff05f = v2401;
    *(uint8_t*)0x7fff001ff05e = v2402;
    *(uint8_t*)0x7fff001ff05d = v2403;
    *(uint8_t*)0x7fff001ff05c = v2404;
    *(uint8_t*)0x7fff001ff05b = v2405;
    *(uint8_t*)0x7fff001ff05a = v2406;
    *(uint8_t*)0x7fff001ff059 = v2407;
    *(uint128_t*)0x7fff001ff058 = v9756;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t683;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff047 = v2365;
    *(uint8_t*)0x7fff001ff046 = v2366;
    *(uint8_t*)0x7fff001ff045 = v2367;
    *(uint8_t*)0x7fff001ff044 = v2368;
    *(uint8_t*)0x7fff001ff043 = v2369;
    *(uint8_t*)0x7fff001ff042 = v2370;
    *(uint8_t*)0x7fff001ff041 = v2371;
    *(uint8_t*)0x7fff001ff040 = v2372;
    *(uint8_t*)0x7fff001ff03f = v7929;
    *(uint8_t*)0x7fff001ff03e = v7930;
    *(uint8_t*)0x7fff001ff03d = v7931;
    *(uint8_t*)0x7fff001ff03c = v7932;
    *(uint8_t*)0x7fff001ff03b = v7933;
    *(uint8_t*)0x7fff001ff03a = v7934;
    *(uint8_t*)0x7fff001ff039 = v7935;
    *(uint128_t*)0x7fff001ff038 = v9817;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t684;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v2316;
    *(uint8_t*)0x7fff001ff026 = v2317;
    *(uint8_t*)0x7fff001ff025 = v2318;
    *(uint8_t*)0x7fff001ff024 = v2319;
    *(uint8_t*)0x7fff001ff023 = v2320;
    *(uint8_t*)0x7fff001ff022 = v2321;
    *(uint8_t*)0x7fff001ff021 = v2322;
    *(uint8_t*)0x7fff001ff020 = v2323;
    *(uint8_t*)0x7fff001ff01f = v2305;
    *(uint8_t*)0x7fff001ff01e = v2306;
    *(uint8_t*)0x7fff001ff01d = v2307;
    *(uint8_t*)0x7fff001ff01c = v2308;
    *(uint8_t*)0x7fff001ff01b = v2309;
    *(uint8_t*)0x7fff001ff01a = v2310;
    *(uint8_t*)0x7fff001ff019 = v2311;
    *(uint128_t*)0x7fff001ff018 = v9878;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t685;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2294;
    *(uint8_t*)0x7fff001ff016 = v2295;
    *(uint8_t*)0x7fff001ff015 = v2296;
    *(uint8_t*)0x7fff001ff014 = v2297;
    *(uint8_t*)0x7fff001ff013 = v2298;
    *(uint8_t*)0x7fff001ff012 = v2299;
    *(uint8_t*)0x7fff001ff011 = v2300;
    *(uint8_t*)0x7fff001ff00f = v2275;
    *(uint8_t*)0x7fff001ff00e = v2276;
    *(uint8_t*)0x7fff001ff00d = v2277;
    *(uint8_t*)0x7fff001ff00c = v2278;
    *(uint8_t*)0x7fff001ff00b = v2279;
    *(uint8_t*)0x7fff001ff00a = v2280;
    *(uint8_t*)0x7fff001ff009 = v2281;
    *(uint128_t*)0x7fff001ff008 = v9909;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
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
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x7f;
    *(uint8_t*)0x7fff001fefea = 0xff;
    *(uint8_t*)0x7fff001fefe9 = 0xb6;
    *(uint128_t*)0x7fff001fefe8 = 0x17fffb669;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t686;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2165;
    *(uint8_t*)0x7fff001fefd6 = v2166;
    *(uint8_t*)0x7fff001fefd5 = v2167;
    *(uint8_t*)0x7fff001fefd4 = v2168;
    *(uint8_t*)0x7fff001fefd3 = v2169;
    *(uint8_t*)0x7fff001fefd2 = v2170;
    *(uint8_t*)0x7fff001fefd1 = v2171;
    *(uint8_t*)0x7fff001fefcf = v2146;
    *(uint8_t*)0x7fff001fefce = v2147;
    *(uint8_t*)0x7fff001fefcd = v2148;
    *(uint8_t*)0x7fff001fefcc = v2149;
    *(uint8_t*)0x7fff001fefcb = v2150;
    *(uint8_t*)0x7fff001fefca = v2151;
    *(uint8_t*)0x7fff001fefc9 = v2152;
    *(uint128_t*)0x7fff001fefc8 = v10030;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x2;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x5db2efadbac404fc;

    // 0x18096aae9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fef98 = v10175;

    // 0x18096aafa: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff13f = 0x81;
    *(uint8_t*)0x7fff001ff13e = 0x28;
    *(uint8_t*)0x7fff001ff13d = 0xd2;
    *(uint8_t*)0x7fff001ff13c = 0xeb;
    *(uint8_t*)0x7fff001ff13b = 0x54;
    *(uint8_t*)0x7fff001ff13a = 0x77;
    *(uint8_t*)0x7fff001ff139 = 0x4b;
    *(uint64_t*)0x7fff001ff138 = v10196;

    // 0x180e9d3ac: push rbp
    *(uint8_t*)0x7fff001fef87 = t687;
    *(uint8_t*)0x7fff001fef86 = t688;
    *(uint8_t*)0x7fff001fef85 = t689;
    *(uint8_t*)0x7fff001fef84 = t690;
    *(uint8_t*)0x7fff001fef83 = t691;
    *(uint8_t*)0x7fff001fef82 = t692;
    *(uint8_t*)0x7fff001fef81 = t693;
    *(uint64_t*)0x7fff001fef80 = v9335;

    // 0x180e9d3de: cmp r11, rax
    *(bytes<0>*)<sym> = 0x5eaa86795024af07;

    // 0x180e9d3e1: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fef7c = 0x0;

    // 0x180e9d3f2: cmp r11, rax
    *(bytes<0>*)<sym> = 0x5eaa86795024af08;

    // 0x180e9d430: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fedff = 0xe6;
    *(uint8_t*)0x7fff001fedfe = 0x8;
    *(uint8_t*)0x7fff001fedfd = 0xe1;
    *(uint8_t*)0x7fff001fedfc = 0x44;
    *(uint8_t*)0x7fff001fedfb = 0x13;
    *(uint8_t*)0x7fff001fedfa = 0x42;
    *(uint8_t*)0x7fff001fedf9 = 0x1f;
    *(uint64_t*)0x7fff001fedf8 = v10357;

    // 0x180e9d444: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x83;
    *(uint8_t*)0x7fff001fedf6 = 0x5a;
    *(uint8_t*)0x7fff001fedf5 = 0x8f;
    *(uint8_t*)0x7fff001fedf4 = 0xba;
    *(uint8_t*)0x7fff001fedf3 = 0x67;
    *(uint8_t*)0x7fff001fedf2 = 0x6c;
    *(uint8_t*)0x7fff001fedf1 = 0x24;
    *(uint64_t*)0x7fff001fedf0 = v10377;

    // 0x180e9d454: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10398;

    // 0x180e9d482: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001feeaf = 0x7d;
    *(uint8_t*)0x7fff001feeae = 0x38;
    *(uint8_t*)0x7fff001feead = 0x18;
    *(uint8_t*)0x7fff001feeac = 0x41;
    *(uint8_t*)0x7fff001feeab = 0x66;
    *(uint8_t*)0x7fff001feeaa = 0xd9;
    *(uint8_t*)0x7fff001feea9 = 0xb3;
    *(uint64_t*)0x7fff001feea8 = v10440;

    // 0x180e9d48e: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x7f;
    *(uint8_t*)0x7fff001fede2 = 0xff;
    *(uint8_t*)0x7fff001fede1 = 0xb6;
    *(uint64_t*)0x7fff001fede0 = v10453;

    // 0x180e9d49a: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001feec7 = t694;
    *(uint8_t*)0x7fff001feec6 = t695;
    *(uint8_t*)0x7fff001feec5 = t696;
    *(uint8_t*)0x7fff001feec4 = t697;
    *(uint8_t*)0x7fff001feec3 = t698;
    *(uint8_t*)0x7fff001feec2 = t699;
    *(uint8_t*)0x7fff001feec1 = t700;
    *(uint64_t*)0x7fff001feec0 = v10466;

    // 0x180e9d4a9: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v10479;

    // 0x180e9d4b8: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v10492;

    // 0x180e9d4c7: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10505;

    // 0x180e9d4d6: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10518;

    // 0x180e9d4e5: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fee17 = v9437;
    *(uint8_t*)0x7fff001fee16 = v9438;
    *(uint8_t*)0x7fff001fee15 = v9439;
    *(uint8_t*)0x7fff001fee14 = v9440;
    *(uint8_t*)0x7fff001fee13 = v9441;
    *(uint8_t*)0x7fff001fee12 = v9442;
    *(uint8_t*)0x7fff001fee11 = v9443;
    *(uint64_t*)0x7fff001fee10 = v10531;

    // 0x180e9d4f4: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v10544;

    // 0x180e9d503: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10557;

    // 0x180e9d512: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10570;

    // 0x180e9d521: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v10583;

    // 0x180e9d53a: movdqu xmmword ptr [rsi + rdx], xmm0
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint128_t*)0x7fff001fedc0 = 0x835a8fba676c24ea;

    // 0x180e9d577: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fee4f = 0x10;
    *(uint8_t*)0x7fff001fee4e = 0x9d;
    *(uint8_t*)0x7fff001fee4d = 0x91;
    *(uint8_t*)0x7fff001fee4c = 0x74;
    *(uint8_t*)0x7fff001fee4b = 0x83;
    *(uint8_t*)0x7fff001fee4a = 0xa9;
    *(uint8_t*)0x7fff001fee49 = 0x10;
    *(uint64_t*)0x7fff001fee48 = v10657;

    // 0x180e9d581: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fee57 = t701;
    *(uint8_t*)0x7fff001fee56 = t702;
    *(uint8_t*)0x7fff001fee55 = t703;
    *(uint8_t*)0x7fff001fee54 = t704;
    *(uint8_t*)0x7fff001fee53 = t705;
    *(uint8_t*)0x7fff001fee52 = t706;
    *(uint8_t*)0x7fff001fee51 = t707;
    *(uint64_t*)0x7fff001fee50 = v10672;

    // 0x180e9d599: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x11419f6e93719faa;

    // 0x180e9d5a3: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v10712;

    // 0x180e9d612: mov qword ptr [rsi + rdx], rdi
    *(uint64_t*)0x7fff001fedc0 = v10833;

    // 0x180e9d64e: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fef57 = 0x81;
    *(uint8_t*)0x7fff001fef56 = 0x28;
    *(uint8_t*)0x7fff001fef55 = 0xd2;
    *(uint8_t*)0x7fff001fef54 = 0xeb;
    *(uint8_t*)0x7fff001fef53 = 0x54;
    *(uint8_t*)0x7fff001fef52 = 0x77;
    *(uint8_t*)0x7fff001fef51 = 0x4b;
    *(uint64_t*)0x7fff001fef50 = v10259;

    // 0x180e9d655: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fef58 = v10307;

    // 0x180e9d66d: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x7f;
    *(uint8_t*)0x7fff001fef14 = 0xff;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x1f;
    *(uint8_t*)0x7fff001fef11 = 0xf0;
    *(uint64_t*)0x7fff001fef10 = v10257;

    // 0x180e9d682: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fee2f = 0x44;
    *(uint8_t*)0x7fff001fee2e = 0x92;
    *(uint8_t*)0x7fff001fee2d = 0x11;
    *(uint8_t*)0x7fff001fee2c = 0x2f;
    *(uint8_t*)0x7fff001fee2b = 0xc1;
    *(uint8_t*)0x7fff001fee2a = 0x26;
    *(uint8_t*)0x7fff001fee29 = 0x86;
    *(uint64_t*)0x7fff001fee28 = v10986;

    // 0x180e9d6a0: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fef70 = v11010;

    // 0x180e9d6cd: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fee5f = 0x44;
    *(uint8_t*)0x7fff001fee5e = 0x92;
    *(uint8_t*)0x7fff001fee5d = 0x11;
    *(uint8_t*)0x7fff001fee5c = 0x2f;
    *(uint8_t*)0x7fff001fee5b = 0xc1;
    *(uint8_t*)0x7fff001fee5a = 0x26;
    *(uint8_t*)0x7fff001fee59 = 0x86;
    *(uint64_t*)0x7fff001fee58 = v11047;

    // 0x180e9d6df: cmp r9, r8
    *(bytes<0>*)<sym> = 0xffffffafc12686df;

    // 0x180e9d6e6: cmp r8, 1
    *(bytes<0>*)<sym> = 0x503ed97920;

    // 0x180e9d6fc: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fef40 = v11142;

    // 0x180e9d788: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v11181;

    // 0x180e9d7b1: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fef48 = v11288;

    // 0x180e9d7c7: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v11397;

    // 0x180e9d80d: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v11477;

    // 0x180e9d81e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11499;

    // 0x180e9d873: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v10301;

    // 0x180e9d8b9: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fef08 = v11688;

    // 0x180e9d8cb: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fef60 = v11719;

    // 0x180e9d8d5: cmp r8, r9
    *(bytes<0>*)<sym> = 0x2fc12686df;

    // 0x180e9d8de: cmp r8, rsi
    *(bytes<0>*)<sym> = v11679;

    // 0x180e9d908: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fee3f = 0xdb;
    *(uint8_t*)0x7fff001fee3e = 0x59;
    *(uint8_t*)0x7fff001fee3d = 0xda;
    *(uint8_t*)0x7fff001fee3c = 0x23;
    *(uint8_t*)0x7fff001fee3b = 0xbb;
    *(uint8_t*)0x7fff001fee3a = 0x26;
    *(uint8_t*)0x7fff001fee39 = 0x7c;
    *(uint64_t*)0x7fff001fee38 = v11817;

    // 0x180e9d926: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fef28 = v11860;

    // 0x180e9d954: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fef38 = v11908;

    // 0x180e9d974: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fef68 = v11948;

    // 0x180e9d9b5: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001feedf = t708;
    *(uint8_t*)0x7fff001feede = t709;
    *(uint8_t*)0x7fff001feedd = t710;
    *(uint8_t*)0x7fff001feedc = t711;
    *(uint8_t*)0x7fff001feedb = t712;
    *(uint8_t*)0x7fff001feeda = t713;
    *(uint8_t*)0x7fff001feed9 = t714;
    *(uint64_t*)0x7fff001feed8 = v11965;

    // 0x180e9d9c5: cmp r10, r8
    *(bytes<0>*)<sym> = v12031;

    // 0x180e9d9c8: adc edx, 0
    *(bytes<0>*)<sym> = t715;

    // 0x180e9d9cb: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180e9d9cf: adc edx, -1
    *(bytes<0>*)<sym> = t716;

    // 0x180e9d9d2: mov qword ptr [rcx + r14], r11
    *(uint64_t*)0x7fff001fedc0 = v11848;

    // 0x180e9d9da: shr ecx, 0x1e
    *(bytes<0>*)<sym> = t717;

    // 0x180e9d9dd: and ecx, 1
    *(bytes<0>*)<sym> = t718;

    // 0x180e9d9eb: xor ebx, r8d
    *(bytes<0>*)<sym> = t719;

    // 0x180e9d9ee: mov r14d, r8d
    *(bytes<0>*)<sym> = t719;

    // 0x180e9da01: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x7f;
    *(uint8_t*)0x7fff001feefc = 0xff;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x1f;
    *(uint8_t*)0x7fff001feef9 = 0xef;
    *(uint64_t*)0x7fff001feef8 = v10152;

    // 0x180e9dafd: movzx eax, r8b
    *(bytes<0>*)<sym> = t720;
    *(bytes<0>*)<sym> = t721;

    // 0x180e9db01: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fef07 = t722;
    *(uint8_t*)0x7fff001fef06 = t723;
    *(uint8_t*)0x7fff001fef05 = t724;
    *(uint8_t*)0x7fff001fef04 = t725;
    *(uint8_t*)0x7fff001fef03 = t726;
    *(uint8_t*)0x7fff001fef02 = t727;
    *(uint8_t*)0x7fff001fef01 = t728;
    *(uint64_t*)0x7fff001fef00 = v12480;

    // 0x180e9db46: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fef68 = v12559;

    // 0x180e9dbb1: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fef18 = v12690;

    // 0x180e9dbe5: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x41;
    *(uint8_t*)0x7fff001fee7b = 0x26;
    *(uint8_t*)0x7fff001fee7a = 0xa0;
    *(uint8_t*)0x7fff001fee79 = 0x5d;
    *(uint64_t*)0x7fff001fee78 = v12752;

    // 0x180e9dbef: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x227df2fbc8;

    // 0x180e9dbfd: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xffffffafc12686df;

    // 0x180e9dc0d: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x1;
    *(uint8_t*)0x7fff001fee82 = 0xac;
    *(uint8_t*)0x7fff001fee81 = 0x9f;
    *(uint64_t*)0x7fff001fee80 = v12815;

    // 0x180e9dc17: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x4126a05de3;

    // 0x180e9dc23: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x63bfa67de3;

    // 0x180e9dc30: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001feeef = 0xd2;
    *(uint8_t*)0x7fff001feeee = 0x49;
    *(uint8_t*)0x7fff001feeed = 0xc2;
    *(uint8_t*)0x7fff001feeec = 0x1;
    *(uint8_t*)0x7fff001feeeb = 0x22;
    *(uint8_t*)0x7fff001feeea = 0x20;
    *(uint8_t*)0x7fff001feee9 = 0x5c;
    *(uint64_t*)0x7fff001feee8 = v12895;

    // 0x180e9dcb4: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feef7 = t729;
    *(uint8_t*)0x7fff001feef6 = t730;
    *(uint8_t*)0x7fff001feef5 = t731;
    *(uint8_t*)0x7fff001feef4 = t732;
    *(uint8_t*)0x7fff001feef3 = t733;
    *(uint8_t*)0x7fff001feef2 = t734;
    *(uint8_t*)0x7fff001feef1 = t735;
    *(uint64_t*)0x7fff001feef0 = v13065;

    // 0x180e9dcee: cmp rax, rsi
    *(bytes<0>*)<sym> = 0xffffffe57fb7fffc;

    // 0x180e9dcf6: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x2fc12686df;

    // 0x180e9dd12: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fef3f = 0xdb;
    *(uint8_t*)0x7fff001fef3e = 0x59;
    *(uint8_t*)0x7fff001fef3d = 0xda;
    *(uint8_t*)0x7fff001fef3c = 0x23;
    *(uint8_t*)0x7fff001fef3b = 0xbb;
    *(uint8_t*)0x7fff001fef3a = 0x26;
    *(uint8_t*)0x7fff001fef39 = 0x7c;
    *(uint64_t*)0x7fff001fef38 = v12608;

    // 0x180e9dd49: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fef70 = v13267;

    // 0x180e9dd54: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0xdb;
    *(uint8_t*)0x7fff001fef2a = 0x59;
    *(uint8_t*)0x7fff001fef29 = 0xda;
    *(uint64_t*)0x7fff001fef28 = v13287;

    // 0x180e9dd60: cmp rcx, r9
    *(bytes<0>*)<sym> = 0xffffffffbb267c03;

    // 0x180e9dd6c: cmp rcx, r12
    *(bytes<0>*)<sym> = 0x644cb006;

    // 0x180e9dd80: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fef0f = 0x79;
    *(uint8_t*)0x7fff001fef0e = 0x36;
    *(uint8_t*)0x7fff001fef0d = 0x5c;
    *(uint8_t*)0x7fff001fef0c = 0x22;
    *(uint8_t*)0x7fff001fef0b = 0x85;
    *(uint8_t*)0x7fff001fef0a = 0x83;
    *(uint8_t*)0x7fff001fef09 = 0xd7;
    *(uint64_t*)0x7fff001fef08 = v13212;

    // 0x180e9deb3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9e0eaf6207fc4d15;

    // 0x180e9dec3: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v13754;

    // 0x180e9defb: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fee77 = 0x7a;
    *(uint8_t*)0x7fff001fee76 = 0x58;
    *(uint8_t*)0x7fff001fee75 = 0x89;
    *(uint8_t*)0x7fff001fee74 = 0xed;
    *(uint8_t*)0x7fff001fee73 = 0x68;
    *(uint8_t*)0x7fff001fee72 = 0xa3;
    *(uint8_t*)0x7fff001fee71 = 0xe3;
    *(uint64_t*)0x7fff001fee70 = v13825;

    // 0x180e9e01a: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fef7d = 0xf2;

    // 0x180e9e024: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v14163;

    // 0x180e9e04d: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fee97 = 0xf4;
    *(uint8_t*)0x7fff001fee96 = 0x47;
    *(uint8_t*)0x7fff001fee95 = 0x86;
    *(uint8_t*)0x7fff001fee94 = 0x34;
    *(uint8_t*)0x7fff001fee93 = 0xd6;
    *(uint8_t*)0x7fff001fee92 = 0xfa;
    *(uint8_t*)0x7fff001fee91 = 0x8e;
    *(uint64_t*)0x7fff001fee90 = v13915;

    // 0x180e9e061: movzx esi, dil
    *(bytes<0>*)<sym> = t736;
    *(bytes<0>*)<sym> = t737;

    // 0x180e9e065: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fef67 = t738;
    *(uint8_t*)0x7fff001fef66 = t739;
    *(uint8_t*)0x7fff001fef65 = t740;
    *(uint8_t*)0x7fff001fef64 = t741;
    *(uint8_t*)0x7fff001fef63 = t742;
    *(uint8_t*)0x7fff001fef62 = t743;
    *(uint8_t*)0x7fff001fef61 = t744;
    *(uint64_t*)0x7fff001fef60 = v14233;

    // 0x180e9e076: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fef7e = t745;
    *(uint8_t*)0x7fff001fef7e = t745;

    // 0x180e9e0a9: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fee8f = t746;
    *(uint8_t*)0x7fff001fee8e = t747;
    *(uint8_t*)0x7fff001fee8d = t748;
    *(uint8_t*)0x7fff001fee8c = t749;
    *(uint8_t*)0x7fff001fee8b = t750;
    *(uint8_t*)0x7fff001fee8a = t751;
    *(uint8_t*)0x7fff001fee89 = t752;
    *(uint64_t*)0x7fff001fee88 = v14321;

    // 0x180e9e0c9: and esi, r8d
    *(bytes<0>*)<sym> = t753;

    // 0x180e9e0cc: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fef4f = t754;
    *(uint8_t*)0x7fff001fef4e = t755;
    *(uint8_t*)0x7fff001fef4d = t756;
    *(uint8_t*)0x7fff001fef4c = t757;
    *(uint8_t*)0x7fff001fef4b = t758;
    *(uint8_t*)0x7fff001fef4a = t759;
    *(uint8_t*)0x7fff001fef49 = t760;
    *(uint64_t*)0x7fff001fef48 = v14376;

    // 0x180e9e0d8: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fee9f = t761;
    *(uint8_t*)0x7fff001fee9e = t762;
    *(uint8_t*)0x7fff001fee9d = t763;
    *(uint8_t*)0x7fff001fee9c = t764;
    *(uint8_t*)0x7fff001fee9b = t765;
    *(uint8_t*)0x7fff001fee9a = t766;
    *(uint8_t*)0x7fff001fee99 = t767;
    *(uint64_t*)0x7fff001fee98 = v14398;

    // 0x180e9e158: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v14542;

    // 0x180e9e170: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x5841f9e5f4984473;

    // 0x180e9e173: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fef7f = 0x0;

    // 0x180e9e1ab: mov qword ptr [r8 + rcx], r13
    *(uint64_t*)0x7fff001fedc0 = v14624;

    // 0x180e9e1c3: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa58f3c44f7f269b7;

    // 0x180e9e207: mov qword ptr [rcx + r13], r12
    *(uint8_t*)0x7fff001fedc7 = 0x2f;
    *(uint8_t*)0x7fff001fedc6 = 0x34;
    *(uint8_t*)0x7fff001fedc5 = 0x19;
    *(uint8_t*)0x7fff001fedc4 = 0xc;
    *(uint8_t*)0x7fff001fedc3 = 0xc9;
    *(uint8_t*)0x7fff001fedc2 = 0xc8;
    *(uint8_t*)0x7fff001fedc1 = 0x24;
    *(uint64_t*)0x7fff001fedc0 = v13658;

    // 0x180e9e21f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x3bc990be0c02e0d3;

    // 0x180e9e2ac: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fef1f = t768;
    *(uint8_t*)0x7fff001fef1e = t769;
    *(uint8_t*)0x7fff001fef1d = t770;
    *(uint8_t*)0x7fff001fef1c = t771;
    *(uint8_t*)0x7fff001fef1b = t772;
    *(uint8_t*)0x7fff001fef1a = t773;
    *(uint8_t*)0x7fff001fef19 = t774;
    *(uint64_t*)0x7fff001fef18 = v14927;

    // 0x180e9e2ba: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v14946;

    // 0x180e9e2ed: movzx ecx, cl
    *(bytes<0>*)<sym> = t775;
    *(bytes<0>*)<sym> = t776;

    // 0x180e9e391: cmp r11, r14
    *(bytes<0>*)<sym> = 0xffffffffbb267c03;

    // 0x180e9e39f: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x11604b806;

    // 0x180e9e45d: mov qword ptr [rcx], r9
    *(uint8_t*)0x7fff001fef9f = t777;
    *(uint8_t*)0x7fff001fef9e = t778;
    *(uint8_t*)0x7fff001fef9d = t779;
    *(uint8_t*)0x7fff001fef9c = t780;
    *(uint8_t*)0x7fff001fef9b = t781;
    *(uint8_t*)0x7fff001fef9a = t782;
    *(uint8_t*)0x7fff001fef99 = t783;
    *(uint64_t*)0x7fff001fef98 = v15450;

    // 0x180e9e460: mov qword ptr [rcx + 0x78], rax
    *(uint8_t*)0x7fff001ff017 = t784;
    *(uint8_t*)0x7fff001ff016 = t785;
    *(uint8_t*)0x7fff001ff015 = t786;
    *(uint8_t*)0x7fff001ff014 = t787;
    *(uint8_t*)0x7fff001ff013 = t788;
    *(uint8_t*)0x7fff001ff012 = t789;
    *(uint8_t*)0x7fff001ff011 = t790;
    *(uint64_t*)0x7fff001ff010 = v15032;

    // 0x180e9e464: mov qword ptr [rcx + 0xa0], rsi
    *(uint8_t*)0x7fff001ff03f = t791;
    *(uint8_t*)0x7fff001ff03e = t792;
    *(uint8_t*)0x7fff001ff03d = t793;
    *(uint8_t*)0x7fff001ff03c = t794;
    *(uint8_t*)0x7fff001ff03b = t795;
    *(uint8_t*)0x7fff001ff03a = t796;
    *(uint8_t*)0x7fff001ff039 = t797;
    *(uint64_t*)0x7fff001ff038 = v15412;

    // 0x180e9e47d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fef47 = t798;
    *(uint8_t*)0x7fff001fef46 = t799;
    *(uint8_t*)0x7fff001fef45 = t800;
    *(uint8_t*)0x7fff001fef44 = t801;
    *(uint8_t*)0x7fff001fef43 = t802;
    *(uint8_t*)0x7fff001fef42 = t803;
    *(uint8_t*)0x7fff001fef41 = t804;
    *(uint64_t*)0x7fff001fef40 = v15500;

    // 0x180e9e498: mov qword ptr [rsi + 0xb8], rcx
    *(uint8_t*)0x7fff001ff057 = t805;
    *(uint8_t*)0x7fff001ff056 = t806;
    *(uint8_t*)0x7fff001ff055 = t807;
    *(uint8_t*)0x7fff001ff054 = t808;
    *(uint8_t*)0x7fff001ff053 = t809;
    *(uint8_t*)0x7fff001ff052 = t810;
    *(uint8_t*)0x7fff001ff051 = t811;
    *(uint64_t*)0x7fff001ff050 = v15545;

    // 0x180e9e559: cmp r14, r12
    *(bytes<0>*)<sym> = 0xffffffffbb267c03;

    // 0x180e9e567: cmp r14, rbx
    *(bytes<0>*)<sym> = 0x7408f006;

    // 0x180e9e60f: mov qword ptr [rcx + 0xf8], rdi
    *(uint8_t*)0x7fff001ff097 = t812;
    *(uint8_t*)0x7fff001ff096 = t813;
    *(uint8_t*)0x7fff001ff095 = t814;
    *(uint8_t*)0x7fff001ff094 = t815;
    *(uint8_t*)0x7fff001ff093 = t816;
    *(uint8_t*)0x7fff001ff092 = t817;
    *(uint8_t*)0x7fff001ff091 = t818;
    *(uint64_t*)0x7fff001ff090 = v15952;

    // 0x180e9e690: cmp r9, r11
    *(bytes<0>*)<sym> = 0xb9f35000;

    // 0x180e9e69a: cmp r14d, 0x39e1b6cf
    *(bytes<0>*)<sym> = 0xeec99f00;

    // 0x180e9e6ac: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x5b;
    *(uint8_t*)0x7fff001fef72 = 0x53;
    *(uint8_t*)0x7fff001fef71 = 0x1a;
    *(uint64_t*)0x7fff001fef70 = v16190;

    // 0x180e9e71c: mov qword ptr [r14 + 0x120], rcx
    *(uint8_t*)0x7fff001ff0bf = t819;
    *(uint8_t*)0x7fff001ff0be = t820;
    *(uint8_t*)0x7fff001ff0bd = t821;
    *(uint8_t*)0x7fff001ff0bc = t822;
    *(uint8_t*)0x7fff001ff0bb = t823;
    *(uint8_t*)0x7fff001ff0ba = t824;
    *(uint8_t*)0x7fff001ff0b9 = t825;
    *(uint64_t*)0x7fff001ff0b8 = v16336;

    // 0x180e9e7a9: mov qword ptr [r14 + 0x138], rcx
    *(uint8_t*)0x7fff001ff0d7 = t826;
    *(uint8_t*)0x7fff001ff0d6 = t827;
    *(uint8_t*)0x7fff001ff0d5 = t828;
    *(uint8_t*)0x7fff001ff0d4 = t829;
    *(uint8_t*)0x7fff001ff0d3 = t830;
    *(uint8_t*)0x7fff001ff0d2 = t831;
    *(uint8_t*)0x7fff001ff0d1 = t832;
    *(uint64_t*)0x7fff001ff0d0 = v16523;

    // 0x180e9e83b: mov qword ptr [r14 + 0x170], rsi
    *(uint8_t*)0x7fff001ff10f = t833;
    *(uint8_t*)0x7fff001ff10e = t834;
    *(uint8_t*)0x7fff001ff10d = t835;
    *(uint8_t*)0x7fff001ff10c = t836;
    *(uint8_t*)0x7fff001ff10b = t837;
    *(uint8_t*)0x7fff001ff10a = t838;
    *(uint8_t*)0x7fff001ff109 = t839;
    *(uint64_t*)0x7fff001ff108 = v16712;

    // 0x180e9e9d1: and r12d, eax
    *(bytes<0>*)<sym> = t840;

    // 0x180e9e9fc: or edx, r14d
    *(bytes<0>*)<sym> = t841;

    // 0x180e9ea02: or eax, edx
    *(bytes<0>*)<sym> = t842;

    // 0x180e9ea29: mov qword ptr [r12 + 0x178], rdi
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint64_t*)0x7fff001ff110 = v16797;

    // 0x180e9ea3d: mov qword ptr [r12 + 0x188], rcx
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint64_t*)0x7fff001ff120 = v17286;

    // 0x180e9ea45: mov qword ptr [r12 + 0x180], r10
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint64_t*)0x7fff001ff118 = v17278;

    // 0x180e9eac6: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001ff137 = t843;
    *(uint8_t*)0x7fff001ff136 = t844;
    *(uint8_t*)0x7fff001ff135 = t845;
    *(uint8_t*)0x7fff001ff134 = t846;
    *(uint8_t*)0x7fff001ff133 = t847;
    *(uint8_t*)0x7fff001ff132 = t848;
    *(uint8_t*)0x7fff001ff131 = t849;
    *(uint64_t*)0x7fff001ff130 = v17428;

    // 0x1803bc1e4: call 0x180390039
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x80;
    *(uint8_t*)0x7fff001fef92 = 0x3b;
    *(uint8_t*)0x7fff001fef91 = 0xc1;
    *(uint64_t*)0x7fff001fef90 = 0x1803bc1e9;
```
