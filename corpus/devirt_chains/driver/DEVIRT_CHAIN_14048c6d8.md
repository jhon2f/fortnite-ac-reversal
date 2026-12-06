# Devirtualized pseudocode — chain driver_14048c6d8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048c6d8` |
| seed | `0xa837946280db5f57` |
| insns_emulated | `4000` |
| expected_insns | `3998` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1421cb697` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3706 |
| raw mem_writes | 2290 |
| stmts after lifting | 5993 |
| constant-only writes before fold | 3790 |
| constant-only writes after fold  | 3790 |
| byte-stores coalesced | 229 |
| stmts killed by DCE | 3101 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x1
   rdx = 0x9f3520509c1046ee
   r12 = 0x239962647439c7f6
   r13 = 0x3ea7baaa2fa73877
   rsp = 0x7fff001fec88
   rip = 0x1421cb69a
```

## CSE common sub-expressions

```
    t1 = (v3249 * v3236)
    t2 = zext<?>(v3257)
    t3 = zext<?>(v3260)
    t4 = zext<?>(v3270)
    t5 = zext<?>(v3281)
    t6 = zext<?>(v3284)
    t7 = zext<?>(v3292)
    t8 = (v3295 >> 0x20)
    t9 = zext<?>(v3304)
   t10 = zext<?>(v3307)
   t11 = zext<?>(v3315)
   t12 = zext<?>(v3323)
   t13 = zext<?>(v3331)
   t14 = (v3334 << 0x20)
   t15 = (v3293 | v3336)
   t16 = (v3374 >> 0x21)
   t17 = zext<?>(v3383)
   t18 = zext<?>(v3391)
   t19 = (v3400 & v3343)
   t20 = (v3343 + v3361)
   t21 = (v3409 & v3411)
   t22 = concat(0x0, (((~(v3422) & ~(v3426)) == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v3454)
   t24 = (v3455 << 0x21)
   t25 = (v3457 | v3413)
   t26 = (v3471 - v3464)
   t27 = -(v3511)
   t28 = (v3513 & v3411)
   t29 = -(v3498)
   t30 = (v3498 >> 0x21)
   t31 = (v3530 & v3411)
   t32 = zext<?>(v3594)
   t33 = zext<?>(v3603)
   t34 = (v3604 << 0x21)
   t35 = (v3612 | v3563)
   t36 = (v3628 ^ v3626)
   t37 = (v3630 * v3626)
   t38 = (v3641 >> 0x3c)
   t39 = (v3650 >> 0x20)
   t40 = (v3652 >> (zext<64>(extract<7:0>(v3643)) & 0x3f))
   t41 = (v3659 ^ v3637)
   t42 = (v3666 * v3626)
   t43 = (v3679 ^ v3677)
   t44 = (v3681 * v3677)
   t45 = (v3692 >> 0x3c)
   t46 = (v3701 >> 0x20)
   t47 = (v3703 >> (zext<64>(extract<7:0>(v3694)) & 0x3f))
   t48 = (v3710 ^ v3688)
   t49 = (v3717 * v3677)
   t50 = (v3724 ^ v3673)
   t51 = (v3737 ^ v3728)
   t52 = (v3748 ^ v3746)
   t53 = (v3761 * v3746)
   t54 = (v3772 >> 0x3c)
   t55 = (v3781 >> 0x20)
   t56 = (v3783 >> (zext<64>(extract<7:0>(v3774)) & 0x3f))
   t57 = (v3790 ^ v3768)
   t58 = (v3797 * v3746)
   t59 = (v3804 ^ v3735)
   t60 = (v3826 ^ v3808)
   t61 = (v3828 | v3739)
   t62 = concat(0x0, ((v3847 == 1) ? 0x1 : 0x0))
   t63 = (v3619 ^ v3851)
   t64 = (v3853 * v3851)
   t65 = (v3864 >> 0x3c)
   t66 = (v3873 >> 0x20)
   t67 = (v3875 >> (zext<64>(extract<7:0>(v3866)) & 0x3f))
   t68 = (v3882 ^ v3860)
   t69 = (v3889 * v3851)
   t70 = (v3896 ^ v3735)
   t71 = concat(0x0, ((v3915 == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v3921)
   t73 = (v3950 + v3464)
   t74 = (v3473 * v3922)
   t75 = (v3958 + v3966)
   t76 = (v4553 + v4555)
   t77 = (v4557 + 0x2)
   t78 = (v4565 & v4573)
   t79 = zext<?>(v4590)
   t80 = (v4591 << 0x21)
   t81 = (v4599 | v4575)
   t82 = (v4613 - v4606)
   t83 = (v4615 * v3922)
   t84 = (v4623 + v4606)
   t85 = (v4627 + v4645)
   t86 = (v6680 ^ v6676)
   t87 = (v6682 * v6676)
   t88 = (v6693 >> 0x3c)
   t89 = (v6702 >> 0x20)
   t90 = (v6704 >> (zext<64>(extract<7:0>(v6695)) & 0x3f))
   t91 = (v6711 ^ v6689)
   t92 = (v6727 ^ v6725)
   t93 = (v6729 * v6725)
   t94 = (v6740 >> 0x3c)
   t95 = (v6749 >> 0x20)
   t96 = (v6751 >> (zext<64>(extract<7:0>(v6742)) & 0x3f))
   t97 = (v6718 * v6676)
   t98 = (v6758 ^ v6736)
   t99 = (v6769 * v6725)
  t100 = (v6776 ^ v6765)
  t101 = (v6789 ^ v6787)
  t102 = (v6791 * v6787)
  t103 = (v6802 >> 0x3c)
  t104 = (v6811 >> 0x20)
  t105 = (v6813 >> (zext<64>(extract<7:0>(v6804)) & 0x3f))
  t106 = (v6827 ^ v6780)
  t107 = (v6820 ^ v6798)
  t108 = (v6836 * v6787)
  t109 = (v6843 ^ v6765)
  t110 = (v6854 ^ v6847)
  t111 = (v6856 | v6829)
  t112 = concat(extract<63:8>(v6905), ((v6910 == 1) ? 0x1 : 0x0))
  t113 = (v6916 ^ v6914)
  t114 = (v6918 * v6914)
  t115 = (v6929 >> 0x3c)
  t116 = (v6938 >> 0x20)
  t117 = (v6940 >> (zext<64>(extract<7:0>(v6931)) & 0x3f))
  t118 = (v6947 ^ v6925)
  t119 = (v6954 * v6914)
  t120 = concat(extract<63:8>(v6905), 0x0)
  t121 = (v6961 ^ v6765)
  t122 = concat(0x0, ((v6989 == 1) ? 0x1 : 0x0))
  t123 = (v6678 ^ v7015)
  t124 = (v7017 * v7015)
  t125 = (v7028 >> 0x3c)
  t126 = (v7037 >> 0x20)
  t127 = (v7039 >> (zext<64>(extract<7:0>(v7030)) & 0x3f))
  t128 = (v7046 ^ v7024)
  t129 = (v7053 * v7015)
  t130 = (v7060 ^ v6765)
  t131 = (v7064 - v6863)
  t132 = (v7079 - v6000)
  t133 = (v7107 ^ v7105)
  t134 = (v7109 * v7105)
  t135 = (v7120 >> 0x3c)
  t136 = (v7129 >> 0x20)
  t137 = (v7131 >> (zext<64>(extract<7:0>(v7122)) & 0x3f))
  t138 = (v7145 + v7097)
  t139 = (v7138 ^ v7116)
  t140 = (v7164 * v7105)
  t141 = (v7171 ^ v3735)
  t142 = (v7175 - v6863)
  t143 = (v7196 - v6000)
  t144 = (v7230 + v7222)
  t145 = (v7401 * v7397)
  t146 = (v7415 * v7409)
  t147 = (v7417 + v7403)
  t148 = (v7429 * v7409)
  t149 = (v7435 * v7413)
  t150 = (v7431 + v7437)
  t151 = (v7457 * v7459)
  t152 = (v7459 + v7441)
  t153 = (v7461 + v7441)
  t154 = (v7479 - v7503)
  t155 = (v7487 - v7503)
  t156 = (v7495 - v7503)
  t157 = (v7503 + v7421)
  t158 = (v8107 - v8103)
  t159 = (v8082 + v8109)
  t160 = (v8101 - v8103)
  t161 = (v8145 * v8099)
  t162 = (v8169 - v8103)
  t163 = (v7955 - v8295)
  t164 = (v7963 + v8307)
  t165 = (v8309 + v8299)
  t166 = (v8464 + v8445)
  t167 = (v8466 & v8455)
  t168 = zext<?>(v8504)
  t169 = (v8505 << 0x21)
  t170 = (v8513 | v8474)
  t171 = (v8527 * v8520)
  t172 = -(v8295)
  t173 = (v8541 + v8529)
  t174 = (v7071 - v8672)
  t175 = (v8748 + v8740)
  t176 = (v7188 - v8672)
  t177 = (v8796 + v8788)
  t178 = (v15197 * v15199)
  t179 = -(v15215)
  t180 = (v15199 - v15219)
  t181 = -(v15219)
  t182 = zext<?>(v15376)
  t183 = zext<?>(v15379)
  t184 = zext<?>(v15389)
  t185 = zext<?>(v15392)
  t186 = zext<?>(v15400)
  t187 = zext<?>(v15409)
  t188 = zext<?>(v15418)
  t189 = zext<?>(v15426)
  t190 = zext<?>(v15435)
  t191 = zext<?>(v15438)
  t192 = zext<?>(v15447)
  t193 = (v15455 >> 0x1b)
  t194 = zext<?>(v15464)
  t195 = zext<?>(v15467)
  t196 = (v15475 >> 0x1a)
  t197 = zext<?>(v15484)
  t198 = concat(0x0, (((~(v15501) & ~(v15505)) == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v15517)
  t200 = zext<?>(v15528)
  t201 = zext<?>(v15537)
  t202 = (v15538 << 0x1b)
  t203 = (v15548 | v15448)
  t204 = zext<?>(v15562)
  t205 = (v15570 >> 0x36)
  t206 = (v15374 >> 0x35)
  t207 = zext<?>(v15586)
  t208 = zext<?>(v15594)
  t209 = zext<?>(v15602)
  t210 = zext<?>(v15610)
  t211 = concat(0x0, ((v15631 == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v15635)
  t213 = concat(0x0, (((~(v15652) & ~(v15656)) == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v15660)
  t215 = zext<?>(v15668)
  t216 = concat(extract<63:16>(v15572), (extract<15:0>(v15572) + zext<?>(v15679)))
  t217 = zext<?>(v15693)
  t218 = zext<?>(v15702)
  t219 = (v15703 << 0x36)
  t220 = (v15555 & v15718)
  t221 = (v15720 | v15711)
  t222 = (v15736 * v15738)
  t223 = (v15740 - v15727)
  t224 = (v15752 + v15727)
  t225 = (v15727 * v15734)
  t226 = (v15758 - v15752)
  t227 = (v15776 * v15778)
  t228 = (v15780 - v15756)
  t229 = (v15808 * v15778)
  t230 = (v15810 - v15756)
  t231 = (v15864 - v15756)
  t232 = (v15941 * v15945)
  t233 = (v15951 + v15947)
  t234 = (v16015 - v15945)
  t235 = (v15996 - v16031)
  t236 = (v15953 + v16035)
  t237 = (v16055 - v15945)
  t238 = (v16073 - v16031)
  t239 = (v16063 + v15988)
  t240 = (v16089 + v16031)
  t241 = (v16466 * v16468)
  t242 = -(v16482)
  t243 = (v16490 - v16482)
  t244 = (v17074 * v17078)
  t245 = (v17084 + v17080)
  t246 = (v17076 * v17094)
  t247 = (v17096 + v15978)
  t248 = (v17100 - v17078)
  t249 = (v17122 - v17118)
  t250 = (v17086 + v17124)
  t251 = (v15978 + v17094)
  t252 = (v17140 - v17078)
  t253 = (v17162 - v17118)
  t254 = (v15988 + v17078)
  t255 = (v17182 + v17118)
  t256 = (v17078 - v17216)
  t257 = (v17231 + v17223)
  t258 = (v17354 + v17360)
  t259 = (v17528 - v17524)
  t260 = (v22011 * v22034)
  t261 = (v22040 >> 0x3e)
  t262 = (v22060 >> 0x1f)
  t263 = zext<?>(v22069)
  t264 = zext<?>(v22087)
  t265 = concat(0x0, (((~(v22104) & ~(v22108)) == 1) ? 0x1 : 0x0))
  t266 = zext<?>(v22112)
  t267 = zext<?>(v22123)
  t268 = concat(extract<63:8>(v22124), (((~(v22133) & ~(v22137)) == 1) ? 0x1 : 0x0))
  t269 = concat(0x0, ((v22146 == 1) ? 0x1 : 0x0))
  t270 = concat(0x0, ((((~(v22104) & ~(v22108)) == 1) ? 0x1 : 0x0) & ((v22146 == 1) ? 0x1 : 0x0)))
  t271 = concat(0x0, (((((~(v22104) & ~(v22108)) == 1) ? 0x1 : 0x0) & ((v22146 == 1) ? 0x1 : 0x0)) | (((~(v22133) & ~(v22137)) == 1) ? 0x1 : 0x0)))
  t272 = concat(0x0, ((((((~(v22104) & ~(v22108)) == 1) ? 0x1 : 0x0) & ((v22146 == 1) ? 0x1 : 0x0)) | (((~(v22133) & ~(v22137)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v22042)))
  t273 = concat(0x0, ((v22184 == 0) ? 0x1 : 0x0))
  t274 = zext<?>(v22188)
  t275 = concat(extract<63:8>(v22124), ((v22196 == 0) ? 0x1 : 0x0))
  t276 = concat(extract<63:8>(v22113), ((v22196 == 1) ? 0x1 : 0x0))
  t277 = (v22211 + v22034)
  t278 = (v22213 + v22204)
  t279 = (v22121 << 0x1f)
  t280 = (v22088 | v22229)
  t281 = (v22243 & v22236)
  t282 = concat(0x0, (((v22184 == 0) ? 0x1 : 0x0) & ((v22196 == 1) ? 0x1 : 0x0)))
  t283 = concat(0x0, ((((v22184 == 0) ? 0x1 : 0x0) & ((v22196 == 1) ? 0x1 : 0x0)) | ((v22196 == 0) ? 0x1 : 0x0)))
  t284 = concat(0x0, (((((v22184 == 0) ? 0x1 : 0x0) & ((v22196 == 1) ? 0x1 : 0x0)) | ((v22196 == 0) ? 0x1 : 0x0)) + ((((((~(v22104) & ~(v22108)) == 1) ? 0x1 : 0x0) & ((v22146 == 1) ? 0x1 : 0x0)) | (((~(v22133) & ~(v22137)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v22042))))
  t285 = zext<?>(v22275)
  t286 = (v22276 << 0x3e)
  t287 = (v22245 | v22278)
  t288 = concat(0x0, ((((((v22184 == 0) ? 0x1 : 0x0) & ((v22196 == 1) ? 0x1 : 0x0)) | ((v22196 == 0) ? 0x1 : 0x0)) + ((((((~(v22104) & ~(v22108)) == 1) ? 0x1 : 0x0) & ((v22146 == 1) ? 0x1 : 0x0)) | (((~(v22133) & ~(v22137)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v22042))) - 0x1))
  t289 = concat(0x0, (((((((v22184 == 0) ? 0x1 : 0x0) & ((v22196 == 1) ? 0x1 : 0x0)) | ((v22196 == 0) ? 0x1 : 0x0)) + ((((((~(v22104) & ~(v22108)) == 1) ? 0x1 : 0x0) & ((v22146 == 1) ? 0x1 : 0x0)) | (((~(v22133) & ~(v22137)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v22042))) - 0x1) & 0x2))
  t290 = concat(0x0, ((((((((v22184 == 0) ? 0x1 : 0x0) & ((v22196 == 1) ? 0x1 : 0x0)) | ((v22196 == 0) ? 0x1 : 0x0)) + ((((((~(v22104) & ~(v22108)) == 1) ? 0x1 : 0x0) & ((v22146 == 1) ? 0x1 : 0x0)) | (((~(v22133) & ~(v22137)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v22042))) - 0x1) & 0x2) >> 0x1))
  t291 = (v22221 >> 0x3f)
  t292 = zext<?>(v22320)
  t293 = concat(extract<63:8>(v22321), (extract<7:0>(v22313) & ((((((((v22184 == 0) ? 0x1 : 0x0) & ((v22196 == 1) ? 0x1 : 0x0)) | ((v22196 == 0) ? 0x1 : 0x0)) + ((((((~(v22104) & ~(v22108)) == 1) ? 0x1 : 0x0) & ((v22146 == 1) ? 0x1 : 0x0)) | (((~(v22133) & ~(v22137)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v22042))) - 0x1) & 0x2) >> 0x1)))
  t294 = (v22332 ^ v22330)
  t295 = (v22334 * v22330)
  t296 = (v22345 >> 0x3c)
  t297 = (v22354 >> 0x20)
  t298 = (v22356 >> (zext<64>(extract<7:0>(v22347)) & 0x3f))
  t299 = concat(extract<63:8>(v22321), ((extract<7:0>(v22313) & ((((((((v22184 == 0) ? 0x1 : 0x0) & ((v22196 == 1) ? 0x1 : 0x0)) | ((v22196 == 0) ? 0x1 : 0x0)) + ((((((~(v22104) & ~(v22108)) == 1) ? 0x1 : 0x0) & ((v22146 == 1) ? 0x1 : 0x0)) | (((~(v22133) & ~(v22137)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v22042))) - 0x1) & 0x2) >> 0x1)) ^ ((((((((v22184 == 0) ? 0x1 : 0x0) & ((v22196 == 1) ? 0x1 : 0x0)) | ((v22196 == 0) ? 0x1 : 0x0)) + ((((((~(v22104) & ~(v22108)) == 1) ? 0x1 : 0x0) & ((v22146 == 1) ? 0x1 : 0x0)) | (((~(v22133) & ~(v22137)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v22042))) - 0x1) & 0x2) >> 0x1)))
  t300 = (v22363 ^ v22341)
  t301 = (v22377 * v22330)
  t302 = (v22390 ^ v22388)
  t303 = (v22392 * v22388)
  t304 = (v22403 >> 0x3c)
  t305 = (v22412 >> 0x20)
  t306 = (v22414 >> (zext<64>(extract<7:0>(v22405)) & 0x3f))
  t307 = (v22421 ^ v22399)
  t308 = (v22428 * v22388)
  t309 = (v22384 ^ v22435)
  t310 = (v22446 ^ v22439)
  t311 = (v22457 ^ v22455)
  t312 = (v22459 * v22455)
  t313 = (v22470 >> 0x3c)
  t314 = (v22479 >> 0x20)
  t315 = (v22481 >> (zext<64>(extract<7:0>(v22472)) & 0x3f))
  t316 = (v22488 ^ v22466)
  t317 = (v22495 * v22455)
  t318 = (v22502 ^ v22435)
  t319 = (v22513 ^ v22506)
  t320 = (v22285 ^ v22522)
  t321 = (v22524 * v22522)
  t322 = (v22535 >> 0x3c)
  t323 = (v22544 >> 0x20)
  t324 = (v22546 >> (zext<64>(extract<7:0>(v22537)) & 0x3f))
  t325 = (v22515 | v22448)
  t326 = (v22553 ^ v22531)
  t327 = (v22567 * v22522)
  t328 = (v22574 ^ v22435)
  t329 = (v22585 ^ v22578)
  t330 = (v22587 | v22560)
  t331 = concat(extract<63:8>(v22435), ((v22599 == 0) ? 0x1 : 0x0))
  t332 = concat(extract<63:8>(v22321), ~(((extract<7:0>(v22313) & ((((((((v22184 == 0) ? 0x1 : 0x0) & ((v22196 == 1) ? 0x1 : 0x0)) | ((v22196 == 0) ? 0x1 : 0x0)) + ((((((~(v22104) & ~(v22108)) == 1) ? 0x1 : 0x0) & ((v22146 == 1) ? 0x1 : 0x0)) | (((~(v22133) & ~(v22137)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v22042))) - 0x1) & 0x2) >> 0x1)) ^ ((((((((v22184 == 0) ? 0x1 : 0x0) & ((v22196 == 1) ? 0x1 : 0x0)) | ((v22196 == 0) ? 0x1 : 0x0)) + ((((((~(v22104) & ~(v22108)) == 1) ? 0x1 : 0x0) & ((v22146 == 1) ? 0x1 : 0x0)) | (((~(v22133) & ~(v22137)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v22042))) - 0x1) & 0x2) >> 0x1))))
  t333 = concat(extract<63:8>(v22435), (((v22599 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v22313) & ((((((((v22184 == 0) ? 0x1 : 0x0) & ((v22196 == 1) ? 0x1 : 0x0)) | ((v22196 == 0) ? 0x1 : 0x0)) + ((((((~(v22104) & ~(v22108)) == 1) ? 0x1 : 0x0) & ((v22146 == 1) ? 0x1 : 0x0)) | (((~(v22133) & ~(v22137)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v22042))) - 0x1) & 0x2) >> 0x1)) ^ ((((((((v22184 == 0) ? 0x1 : 0x0) & ((v22196 == 1) ? 0x1 : 0x0)) | ((v22196 == 0) ? 0x1 : 0x0)) + ((((((~(v22104) & ~(v22108)) == 1) ? 0x1 : 0x0) & ((v22146 == 1) ? 0x1 : 0x0)) | (((~(v22133) & ~(v22137)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v22042))) - 0x1) & 0x2) >> 0x1)))))
  t334 = concat(extract<63:8>(v22313), (extract<7:0>(v22313) & (((v22599 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v22313) & ((((((((v22184 == 0) ? 0x1 : 0x0) & ((v22196 == 1) ? 0x1 : 0x0)) | ((v22196 == 0) ? 0x1 : 0x0)) + ((((((~(v22104) & ~(v22108)) == 1) ? 0x1 : 0x0) & ((v22146 == 1) ? 0x1 : 0x0)) | (((~(v22133) & ~(v22137)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v22042))) - 0x1) & 0x2) >> 0x1)) ^ ((((((((v22184 == 0) ? 0x1 : 0x0) & ((v22196 == 1) ? 0x1 : 0x0)) | ((v22196 == 0) ? 0x1 : 0x0)) + ((((((~(v22104) & ~(v22108)) == 1) ? 0x1 : 0x0) & ((v22146 == 1) ? 0x1 : 0x0)) | (((~(v22133) & ~(v22137)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v22042))) - 0x1) & 0x2) >> 0x1))))))
  t335 = zext<?>(v22840)
  t336 = (v22856 * v22854)
  t337 = (v22912 * v22841)
  t338 = (v22924 + v22920)
  t339 = (v22920 - v22934)
  t340 = (v23177 + v23167)
  t341 = extract<63:56>(v2048)
  t342 = extract<55:48>(v2048)
  t343 = extract<47:40>(v2048)
  t344 = extract<39:32>(v2048)
  t345 = extract<31:24>(v2048)
  t346 = extract<23:16>(v2048)
  t347 = extract<15:8>(v2048)
  t348 = extract<63:56>(v2050)
  t349 = extract<55:48>(v2050)
  t350 = extract<47:40>(v2050)
  t351 = extract<39:32>(v2050)
  t352 = extract<31:24>(v2050)
  t353 = extract<23:16>(v2050)
  t354 = extract<15:8>(v2050)
  t355 = extract<63:56>(v2054)
  t356 = extract<55:48>(v2054)
  t357 = extract<47:40>(v2054)
  t358 = extract<39:32>(v2054)
  t359 = extract<31:24>(v2054)
  t360 = extract<23:16>(v2054)
  t361 = extract<15:8>(v2054)
  t362 = extract<63:56>(v2058)
  t363 = extract<55:48>(v2058)
  t364 = extract<47:40>(v2058)
  t365 = extract<39:32>(v2058)
  t366 = extract<31:24>(v2058)
  t367 = extract<23:16>(v2058)
  t368 = extract<15:8>(v2058)
  t369 = extract<63:56>(v2056)
  t370 = extract<55:48>(v2056)
  t371 = extract<47:40>(v2056)
  t372 = extract<39:32>(v2056)
  t373 = extract<31:24>(v2056)
  t374 = extract<23:16>(v2056)
  t375 = extract<15:8>(v2056)
  t376 = extract<63:56>(v2051)
  t377 = extract<55:48>(v2051)
  t378 = extract<47:40>(v2051)
  t379 = extract<39:32>(v2051)
  t380 = extract<31:24>(v2051)
  t381 = extract<23:16>(v2051)
  t382 = extract<15:8>(v2051)
  t383 = extract<63:56>(v2053)
  t384 = extract<55:48>(v2053)
  t385 = extract<47:40>(v2053)
  t386 = extract<39:32>(v2053)
  t387 = extract<31:24>(v2053)
  t388 = extract<23:16>(v2053)
  t389 = extract<15:8>(v2053)
  t390 = extract<63:56>(v2055)
  t391 = extract<55:48>(v2055)
  t392 = extract<47:40>(v2055)
  t393 = extract<39:32>(v2055)
  t394 = extract<31:24>(v2055)
  t395 = extract<23:16>(v2055)
  t396 = extract<15:8>(v2055)
  t397 = extract<63:56>(v2057)
  t398 = extract<55:48>(v2057)
  t399 = extract<47:40>(v2057)
  t400 = extract<39:32>(v2057)
  t401 = extract<31:24>(v2057)
  t402 = extract<23:16>(v2057)
  t403 = extract<15:8>(v2057)
  t404 = extract<63:56>(v2403)
  t405 = extract<55:48>(v2403)
  t406 = extract<47:40>(v2403)
  t407 = extract<39:32>(v2403)
  t408 = extract<31:24>(v2403)
  t409 = extract<23:16>(v2403)
  t410 = extract<15:8>(v2403)
  t411 = extract<63:56>(v2059)
  t412 = extract<55:48>(v2059)
  t413 = extract<47:40>(v2059)
  t414 = extract<39:32>(v2059)
  t415 = extract<31:24>(v2059)
  t416 = extract<23:16>(v2059)
  t417 = extract<15:8>(v2059)
  t418 = extract<63:56>(v2049)
  t419 = extract<55:48>(v2049)
  t420 = extract<47:40>(v2049)
  t421 = extract<39:32>(v2049)
  t422 = extract<31:24>(v2049)
  t423 = extract<23:16>(v2049)
  t424 = extract<15:8>(v2049)
  t425 = extract<63:56>(v3236)
  t426 = extract<55:48>(v3236)
  t427 = extract<47:40>(v3236)
  t428 = extract<39:32>(v3236)
  t429 = extract<31:24>(v3236)
  t430 = extract<23:16>(v3236)
  t431 = extract<15:8>(v3236)
  t432 = extract<31:0>(v3251)
  t433 = (v3257 & 0xffff)
  t434 = (v3260 + v3260)
  t435 = (v3281 & 0xffff0000)
  t436 = extract<31:0>((v3271 + (v3285 * 0x2)))
  t437 = extract<31:0>(v3297)
  t438 = (extract<31:0>(v3297) & 0xffff0000)
  t439 = (v3304 & 0xffff)
  t440 = extract<31:0>((v3324 + (v3308 * 0x2)))
  t441 = extract<63:56>(v3343)
  t442 = extract<55:48>(v3343)
  t443 = extract<47:40>(v3343)
  t444 = extract<39:32>(v3343)
  t445 = extract<31:24>(v3343)
  t446 = extract<23:16>(v3343)
  t447 = extract<15:8>(v3343)
  t448 = extract<63:56>(v3361)
  t449 = extract<55:48>(v3361)
  t450 = extract<47:40>(v3361)
  t451 = extract<39:32>(v3361)
  t452 = extract<31:24>(v3361)
  t453 = extract<23:16>(v3361)
  t454 = extract<15:8>(v3361)
  t455 = (v3331 >> 0x1)
  t456 = (v3383 + extract<31:0>(v3376))
  t457 = (v3402 - v3413)
  t458 = extract<63:56>(v3413)
  t459 = extract<55:48>(v3413)
  t460 = extract<47:40>(v3413)
  t461 = extract<39:32>(v3413)
  t462 = extract<31:24>(v3413)
  t463 = extract<23:16>(v3413)
  t464 = extract<15:8>(v3413)
  t465 = extract<31:0>((v3392 + v3441))
  t466 = extract<63:56>(v3251)
  t467 = extract<55:48>(v3251)
  t468 = extract<47:40>(v3251)
  t469 = extract<39:32>(v3251)
  t470 = extract<31:24>(v3251)
  t471 = extract<23:16>(v3251)
  t472 = extract<15:8>(v3251)
  t473 = extract<63:56>(v3545)
  t474 = extract<55:48>(v3545)
  t475 = extract<47:40>(v3545)
  t476 = extract<39:32>(v3545)
  t477 = extract<31:24>(v3545)
  t478 = extract<23:16>(v3545)
  t479 = extract<15:8>(v3545)
  t480 = (v3521 - 0x1)
  t481 = (0xffffffff + zext<?>(v3588))
  t482 = (v3594 - extract<31:0>(v3545))
  t483 = extract<63:56>(v3619)
  t484 = extract<55:48>(v3619)
  t485 = extract<47:40>(v3619)
  t486 = extract<39:32>(v3619)
  t487 = extract<31:24>(v3619)
  t488 = extract<23:16>(v3619)
  t489 = extract<15:8>(v3619)
  t490 = extract<63:56>(v3735)
  t491 = extract<55:48>(v3735)
  t492 = extract<47:40>(v3735)
  t493 = extract<39:32>(v3735)
  t494 = extract<31:24>(v3735)
  t495 = extract<23:16>(v3735)
  t496 = extract<15:8>(v3735)
  t497 = (v3900 - v3907)
  t498 = (extract<31:0>(v3919) & extract<31:0>(v3849))
  t499 = extract<63:56>(v3922)
  t500 = extract<55:48>(v3922)
  t501 = extract<47:40>(v3922)
  t502 = extract<39:32>(v3922)
  t503 = extract<31:24>(v3921)
  t504 = extract<23:16>(v3921)
  t505 = extract<15:8>(v3921)
  t506 = extract<63:56>(v4019)
  t507 = extract<55:48>(v4019)
  t508 = extract<47:40>(v4019)
  t509 = extract<39:32>(v4019)
  t510 = extract<31:24>(v4019)
  t511 = extract<23:16>(v4019)
  t512 = extract<15:8>(v4019)
  t513 = extract<63:56>(v4045)
  t514 = extract<55:48>(v4045)
  t515 = extract<47:40>(v4045)
  t516 = extract<39:32>(v4045)
  t517 = extract<31:24>(v4045)
  t518 = extract<23:16>(v4045)
  t519 = extract<15:8>(v4045)
  t520 = (v4575 - v3413)
  t521 = ((v3391 + concat(v3448, v3449, v3450, v3451)) + zext<?>(v4584))
  t522 = (v6974 - v6981)
  t523 = extract<63:56>(v7389)
  t524 = extract<55:48>(v7389)
  t525 = extract<47:40>(v7389)
  t526 = extract<39:32>(v7389)
  t527 = extract<31:24>(v7389)
  t528 = extract<23:16>(v7389)
  t529 = extract<15:8>(v7389)
  t530 = extract<63:56>(v7611)
  t531 = extract<55:48>(v7611)
  t532 = extract<47:40>(v7611)
  t533 = extract<39:32>(v7611)
  t534 = extract<31:24>(v7611)
  t535 = extract<23:16>(v7611)
  t536 = extract<15:8>(v7611)
  t537 = extract<63:56>(v8255)
  t538 = extract<55:48>(v8255)
  t539 = extract<47:40>(v8255)
  t540 = extract<39:32>(v8255)
  t541 = extract<31:24>(v8255)
  t542 = extract<23:16>(v8255)
  t543 = extract<15:8>(v8255)
  t544 = (v8474 - v8457)
  t545 = (extract<31:0>(v3545) + zext<?>(v8498))
  t546 = extract<63:56>(v8607)
  t547 = extract<55:48>(v8607)
  t548 = extract<47:40>(v8607)
  t549 = extract<39:32>(v8607)
  t550 = extract<31:24>(v8607)
  t551 = extract<23:16>(v8607)
  t552 = extract<15:8>(v8607)
  t553 = extract<63:56>(v9049)
  t554 = extract<55:48>(v9049)
  t555 = extract<47:40>(v9049)
  t556 = extract<39:32>(v9049)
  t557 = extract<31:24>(v9049)
  t558 = extract<23:16>(v9049)
  t559 = extract<15:8>(v9049)
  t560 = extract<63:56>(v9089)
  t561 = extract<55:48>(v9089)
  t562 = extract<47:40>(v9089)
  t563 = extract<39:32>(v9089)
  t564 = extract<31:24>(v9089)
  t565 = extract<23:16>(v9089)
  t566 = extract<15:8>(v9089)
  t567 = extract<63:56>(v9102)
  t568 = extract<55:48>(v9102)
  t569 = extract<47:40>(v9102)
  t570 = extract<39:32>(v9102)
  t571 = extract<31:24>(v9102)
  t572 = extract<23:16>(v9102)
  t573 = extract<15:8>(v9102)
  t574 = extract<63:56>(v9237)
  t575 = extract<55:48>(v9237)
  t576 = extract<47:40>(v9237)
  t577 = extract<39:32>(v9237)
  t578 = extract<31:24>(v9237)
  t579 = extract<23:16>(v9237)
  t580 = extract<15:8>(v9237)
  t581 = extract<63:56>(v9250)
  t582 = extract<55:48>(v9250)
  t583 = extract<47:40>(v9250)
  t584 = extract<39:32>(v9250)
  t585 = extract<31:24>(v9250)
  t586 = extract<23:16>(v9250)
  t587 = extract<15:8>(v9250)
  t588 = extract<63:56>(v9276)
  t589 = extract<55:48>(v9276)
  t590 = extract<47:40>(v9276)
  t591 = extract<39:32>(v9276)
  t592 = extract<31:24>(v9276)
  t593 = extract<23:16>(v9276)
  t594 = extract<15:8>(v9276)
  t595 = extract<63:56>(v9302)
  t596 = extract<55:48>(v9302)
  t597 = extract<47:40>(v9302)
  t598 = extract<39:32>(v9302)
  t599 = extract<31:24>(v9302)
  t600 = extract<23:16>(v9302)
  t601 = extract<15:8>(v9302)
  t602 = extract<63:56>(v9315)
  t603 = extract<55:48>(v9315)
  t604 = extract<47:40>(v9315)
  t605 = extract<39:32>(v9315)
  t606 = extract<31:24>(v9315)
  t607 = extract<23:16>(v9315)
  t608 = extract<15:8>(v9315)
  t609 = extract<63:56>(v9328)
  t610 = extract<55:48>(v9328)
  t611 = extract<47:40>(v9328)
  t612 = extract<39:32>(v9328)
  t613 = extract<31:24>(v9328)
  t614 = extract<23:16>(v9328)
  t615 = extract<15:8>(v9328)
  t616 = extract<63:56>(v15353)
  t617 = extract<55:48>(v15353)
  t618 = extract<47:40>(v15353)
  t619 = extract<39:32>(v15353)
  t620 = extract<31:24>(v15353)
  t621 = extract<23:16>(v15353)
  t622 = extract<15:8>(v15353)
  t623 = extract<31:0>(v15374)
  t624 = (v15376 & 0x7ffffff)
  t625 = (v15389 & 0xcebcaf)
  t626 = (v15392 + v15392)
  t627 = (0xcebcaf + extract<31:0>(v15374))
  t628 = (v15409 & 0x7ffffff)
  t629 = -(v15400)
  t630 = extract<31:0>((v15374 + v15427))
  t631 = (v15435 + 0xcebcaf)
  t632 = (v15438 & 0x7ffffff)
  t633 = extract<31:0>(v15457)
  t634 = (v15464 & 0x7ffffff)
  t635 = (extract<31:0>(v15477) & 0x2747564)
  t636 = (v15447 - v15418)
  t637 = (v15418 - v15379)
  t638 = ((extract<31:0>(v15457) + 0x53a3ab2) + zext<?>(v15511))
  t639 = (v15517 - v15484)
  t640 = (v15528 - extract<31:0>(v15507))
  t641 = (v15537 & 0x7ffffff)
  t642 = (extract<31:0>(v15579) & 0xcd)
  t643 = (v15517 & 0x7ffffff)
  t644 = (v15484 | extract<31:0>(v15507))
  t645 = -(v15602)
  t646 = (v15610 & 0x7ffffff)
  t647 = (extract<31:0>(v15633) & extract<31:0>(v15507))
  t648 = (v15562 - v15594)
  t649 = (extract<31:0>(v15658) | v15635)
  t650 = (v15660 + v15586)
  t651 = (v15594 - v15467)
  t652 = (extract<31:0>(v15685) - v15668)
  t653 = (v15693 + 0x266)
  t654 = extract<63:56>(v15922)
  t655 = extract<55:48>(v15922)
  t656 = extract<47:40>(v15922)
  t657 = extract<39:32>(v15922)
  t658 = extract<31:24>(v15922)
  t659 = extract<23:16>(v15922)
  t660 = extract<15:8>(v15922)
  t661 = extract<63:56>(v16146)
  t662 = extract<55:48>(v16146)
  t663 = extract<47:40>(v16146)
  t664 = extract<39:32>(v16146)
  t665 = extract<31:24>(v16146)
  t666 = extract<23:16>(v16146)
  t667 = extract<15:8>(v16146)
  t668 = extract<63:56>(v16544)
  t669 = extract<55:48>(v16544)
  t670 = extract<47:40>(v16544)
  t671 = extract<39:32>(v16544)
  t672 = extract<31:24>(v16544)
  t673 = extract<23:16>(v16544)
  t674 = extract<15:8>(v16544)
  t675 = extract<63:56>(v17419)
  t676 = extract<55:48>(v17419)
  t677 = extract<47:40>(v17419)
  t678 = extract<39:32>(v17419)
  t679 = extract<31:24>(v17419)
  t680 = extract<23:16>(v17419)
  t681 = extract<15:8>(v17419)
  t682 = extract<63:56>(v17432)
  t683 = extract<55:48>(v17432)
  t684 = extract<47:40>(v17432)
  t685 = extract<39:32>(v17432)
  t686 = extract<31:24>(v17432)
  t687 = extract<23:16>(v17432)
  t688 = extract<15:8>(v17432)
  t689 = extract<63:56>(v17445)
  t690 = extract<55:48>(v17445)
  t691 = extract<47:40>(v17445)
  t692 = extract<39:32>(v17445)
  t693 = extract<31:24>(v17445)
  t694 = extract<23:16>(v17445)
  t695 = extract<15:8>(v17445)
  t696 = extract<63:56>(v17458)
  t697 = extract<55:48>(v17458)
  t698 = extract<47:40>(v17458)
  t699 = extract<39:32>(v17458)
  t700 = extract<31:24>(v17458)
  t701 = extract<23:16>(v17458)
  t702 = extract<15:8>(v17458)
  t703 = extract<63:56>(v17206)
  t704 = extract<55:48>(v17206)
  t705 = extract<47:40>(v17206)
  t706 = extract<39:32>(v17206)
  t707 = extract<31:24>(v17206)
  t708 = extract<23:16>(v17206)
  t709 = extract<15:8>(v17206)
  t710 = extract<63:56>(v17368)
  t711 = extract<55:48>(v17368)
  t712 = extract<47:40>(v17368)
  t713 = extract<39:32>(v17368)
  t714 = extract<31:24>(v17368)
  t715 = extract<23:16>(v17368)
  t716 = extract<15:8>(v17368)
  t717 = extract<63:56>(v17582)
  t718 = extract<55:48>(v17582)
  t719 = extract<47:40>(v17582)
  t720 = extract<39:32>(v17582)
  t721 = extract<31:24>(v17582)
  t722 = extract<23:16>(v17582)
  t723 = extract<15:8>(v17582)
  t724 = extract<63:56>(v17953)
  t725 = extract<55:48>(v17953)
  t726 = extract<47:40>(v17953)
  t727 = extract<39:32>(v17953)
  t728 = extract<31:24>(v17953)
  t729 = extract<23:16>(v17953)
  t730 = extract<15:8>(v17953)
  t731 = extract<63:56>(v18206)
  t732 = extract<55:48>(v18206)
  t733 = extract<47:40>(v18206)
  t734 = extract<39:32>(v18206)
  t735 = extract<31:24>(v18206)
  t736 = extract<23:16>(v18206)
  t737 = extract<15:8>(v18206)
  t738 = extract<63:56>(v18219)
  t739 = extract<55:48>(v18219)
  t740 = extract<47:40>(v18219)
  t741 = extract<39:32>(v18219)
  t742 = extract<31:24>(v18219)
  t743 = extract<23:16>(v18219)
  t744 = extract<15:8>(v18219)
  t745 = extract<63:56>(v18232)
  t746 = extract<55:48>(v18232)
  t747 = extract<47:40>(v18232)
  t748 = extract<39:32>(v18232)
  t749 = extract<31:24>(v18232)
  t750 = extract<23:16>(v18232)
  t751 = extract<15:8>(v18232)
  t752 = extract<63:56>(v18245)
  t753 = extract<55:48>(v18245)
  t754 = extract<47:40>(v18245)
  t755 = extract<39:32>(v18245)
  t756 = extract<31:24>(v18245)
  t757 = extract<23:16>(v18245)
  t758 = extract<15:8>(v18245)
  t759 = extract<63:56>(v18258)
  t760 = extract<55:48>(v18258)
  t761 = extract<47:40>(v18258)
  t762 = extract<39:32>(v18258)
  t763 = extract<31:24>(v18258)
  t764 = extract<23:16>(v18258)
  t765 = extract<15:8>(v18258)
  t766 = extract<63:56>(v18284)
  t767 = extract<55:48>(v18284)
  t768 = extract<47:40>(v18284)
  t769 = extract<39:32>(v18284)
  t770 = extract<31:24>(v18284)
  t771 = extract<23:16>(v18284)
  t772 = extract<15:8>(v18284)
  t773 = extract<63:56>(v18310)
  t774 = extract<55:48>(v18310)
  t775 = extract<47:40>(v18310)
  t776 = extract<39:32>(v18310)
  t777 = extract<31:24>(v18310)
  t778 = extract<23:16>(v18310)
  t779 = extract<15:8>(v18310)
  t780 = extract<63:56>(v18323)
  t781 = extract<55:48>(v18323)
  t782 = extract<47:40>(v18323)
  t783 = extract<39:32>(v18323)
  t784 = extract<31:24>(v18323)
  t785 = extract<23:16>(v18323)
  t786 = extract<15:8>(v18323)
  t787 = extract<63:56>(v18336)
  t788 = extract<55:48>(v18336)
  t789 = extract<47:40>(v18336)
  t790 = extract<39:32>(v18336)
  t791 = extract<31:24>(v18336)
  t792 = extract<23:16>(v18336)
  t793 = extract<15:8>(v18336)
  t794 = extract<63:56>(v18349)
  t795 = extract<55:48>(v18349)
  t796 = extract<47:40>(v18349)
  t797 = extract<39:32>(v18349)
  t798 = extract<31:24>(v18349)
  t799 = extract<23:16>(v18349)
  t800 = extract<15:8>(v18349)
  t801 = extract<63:56>(v18362)
  t802 = extract<55:48>(v18362)
  t803 = extract<47:40>(v18362)
  t804 = extract<39:32>(v18362)
  t805 = extract<31:24>(v18362)
  t806 = extract<23:16>(v18362)
  t807 = extract<15:8>(v18362)
  t808 = extract<31:0>(v22036)
  t809 = (v22069 & 0x7fffffff)
  t810 = -(v22087)
  t811 = (extract<31:0>(v22062) + extract<31:0>(v22110))
  t812 = (0x7fffffff & v22112)
  t813 = -(v22123)
  t814 = (v22112 & 0x7fffffff)
  t815 = extract<31:0>((v22186 + v22121))
  t816 = (v22188 & 0x7fffffff)
  t817 = ((((((~(v22104) & ~(v22108)) == 1) ? 0x1 : 0x0) & ((v22146 == 1) ? 0x1 : 0x0)) | (((~(v22133) & ~(v22137)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v22042))
  t818 = zext<?>(v22274)
  t819 = extract<31:0>(v22313)
  t820 = zext<?>(v22839)
  t821 = extract<63:56>(v22841)
  t822 = extract<55:48>(v22841)
  t823 = extract<47:40>(v22841)
  t824 = extract<39:32>(v22841)
  t825 = extract<31:24>(v22840)
  t826 = extract<23:16>(v22840)
  t827 = extract<15:8>(v22840)
  t828 = extract<63:56>(v22858)
  t829 = extract<55:48>(v22858)
  t830 = extract<47:40>(v22858)
  t831 = extract<39:32>(v22858)
  t832 = extract<31:24>(v22858)
  t833 = extract<23:16>(v22858)
  t834 = extract<15:8>(v22858)
  t835 = extract<63:56>(v22934)
  t836 = extract<55:48>(v22934)
  t837 = extract<47:40>(v22934)
  t838 = extract<39:32>(v22934)
  t839 = extract<31:24>(v22934)
  t840 = extract<23:16>(v22934)
  t841 = extract<15:8>(v22934)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140179135: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f8c4f5: mov rbp, rsp
    rbp = v2770;

    // 0x140f8c4ff: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x140f8c50b: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140f8c513: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140f8c52e: mov r15, rcx
    r15 = v2805;

    // 0x140f8c542: mov rdx, rsi
    rdx = v2829;

    // 0x140f8c545: mov r8, rsi
    r8 = v2829;

    // 0x140f8c548: xor rdx, rax
    rdx = v2844;

    // 0x140f8c54f: mov rcx, rdx
    rcx = v2857;

    // 0x140f8c556: mov rsi, rdx
    rsi = v2857;

    // 0x140f8c56e: mov rdi, rsi
    rdi = v2895;

    // 0x140f8c57b: mov rdx, r8
    rdx = v2848;

    // 0x140f8c57e: xor rdx, rax
    rdx = v2901;

    // 0x140f8c585: mov rcx, rdx
    rcx = v2912;

    // 0x140f8c58c: mov rsi, rdx
    rsi = v2912;

    // 0x140f8c5a0: mov r10, rdi
    r10 = v2899;

    // 0x140f8c5ba: mov rdi, r8
    rdi = v2848;

    // 0x140f8c5c1: mov rsi, r8
    rsi = v2848;

    // 0x140f8c5c4: xor rsi, rdx
    rsi = v2970;

    // 0x140f8c5cb: mov rcx, rsi
    rcx = v2994;

    // 0x140f8c5d2: mov r8, rsi
    r8 = v2994;

    // 0x140f8c5dc: mov rcx, r11
    rcx = v2886;

    // 0x140f8c5e2: mov r11, rcx
    r11 = v3025;

    // 0x140f8c613: or rcx, rax
    rcx = v2963;

    // 0x140f8c623: mov rsi, rdi
    rsi = v2972;

    // 0x140f8c626: xor rsi, rax
    rsi = v3110;

    // 0x140f8c62d: mov rcx, rsi
    rcx = v3121;

    // 0x140f8c634: mov r8, rsi
    r8 = v3121;

    // 0x140f8c667: imul r10, rax
    r10 = v3178;

    // 0x140f8c681: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140f8c69a: imul rax, rcx
    rax = t1;

    // 0x140f8c6a3: mov ecx, eax
    rcx = t2;

    // 0x140f8c6a5: and ecx, edx
    rcx = t3;

    // 0x140f8c6ac: add ecx, ecx
    rcx = t4;

    // 0x140f8c6b3: mov esi, eax
    rsi = t5;

    // 0x140f8c6b5: and esi, edx
    rsi = t6;

    // 0x140f8c6b7: lea r9d, [rcx + rsi*2]
    r9 = t7;

    // 0x140f8c6bb: mov rcx, rax
    rcx = v3251;

    // 0x140f8c6be: shr rcx, 0x20
    rcx = t8;

    // 0x140f8c6c2: mov esi, ecx
    rsi = t9;

    // 0x140f8c6c4: and ecx, edx
    rcx = t10;

    // 0x140f8c6c6: and esi, edi
    rsi = t11;

    // 0x140f8c6c8: shld esi, eax, 1
    rsi = t12;

    // 0x140f8c6cc: lea r8d, [rsi + rcx*2]
    r8 = t13;

    // 0x140f8c6d0: mov rcx, r8
    rcx = v3332;

    // 0x140f8c6d3: shl rcx, 0x20
    rcx = t14;

    // 0x140f8c6d7: or r9, rcx
    r9 = t15;

    // 0x140f8c6de: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x140f8c6e7: mov rcx, rdx
    rcx = v3361;

    // 0x140f8c6ea: shr rcx, 0x21
    rcx = t16;

    // 0x140f8c6ee: shr r8d, 1
    r8 = t17;

    // 0x140f8c6f1: add r8d, ecx
    r8 = t18;

    // 0x140f8c6fe: and rcx, r9
    rcx = t19;

    // 0x140f8c701: lea rdi, [r9 + rdx]
    rdi = t20;

    // 0x140f8c70f: and rdi, r11
    rdi = t21;

    // 0x140f8c71e: seta cl
    rcx = t22;

    // 0x140f8c725: lea esi, [r8 + rcx]
    rsi = t23;

    // 0x140f8c729: shl rsi, 0x21
    rsi = t24;

    // 0x140f8c72d: or rsi, rdi
    rsi = t25;

    // 0x140f8c737: sub r13, rsi
    r13 = t26;

    // 0x140f8c74f: mov r15, rax
    r15 = v3251;

    // 0x140f8c759: mov rcx, rax
    rcx = v3251;

    // 0x140f8c75c: neg rcx
    rcx = t27;

    // 0x140f8c75f: and rcx, r11
    rcx = t28;

    // 0x140f8c762: mov rax, rdx
    rax = v3483;

    // 0x140f8c765: sub rax, r15
    rax = t29;

    // 0x140f8c76c: shr r15, 0x21
    r15 = t30;

    // 0x140f8c777: and rax, r11
    rax = t31;

    // 0x140f8c784: adc edx, -1
    rdx = t32;

    // 0x140f8c787: sub edx, r15d
    rdx = t33;

    // 0x140f8c78a: shl rdx, 0x21
    rdx = t34;

    // 0x140f8c78e: or rdx, rax
    rdx = t35;

    // 0x140f8c79b: mov r15, rdx
    r15 = v3619;

    // 0x140f8c79e: xor r15, r9
    r15 = t36;

    // 0x140f8c7a1: imul r15, r9
    r15 = t37;

    // 0x140f8c7a5: mov rcx, r15
    rcx = v3637;

    // 0x140f8c7a8: shr rcx, 0x3c
    rcx = t38;

    // 0x140f8c7ac: mov rax, r15
    rax = v3637;

    // 0x140f8c7af: shr rax, 0x20
    rax = t39;

    // 0x140f8c7b3: shr rax, cl
    rax = t40;

    // 0x140f8c7b6: xor rax, r15
    rax = t41;

    // 0x140f8c7b9: imul rax, r9
    rax = t42;

    // 0x140f8c7c7: mov r11, rdx
    r11 = v3619;

    // 0x140f8c7ca: xor r11, r9
    r11 = t43;

    // 0x140f8c7cd: imul r11, r9
    r11 = t44;

    // 0x140f8c7d1: mov rcx, r11
    rcx = v3688;

    // 0x140f8c7d4: shr rcx, 0x3c
    rcx = t45;

    // 0x140f8c7d8: mov r15, r11
    r15 = v3688;

    // 0x140f8c7db: shr r15, 0x20
    r15 = t46;

    // 0x140f8c7df: shr r15, cl
    r15 = t47;

    // 0x140f8c7e2: xor r15, r11
    r15 = t48;

    // 0x140f8c7e5: imul r15, r9
    r15 = t49;

    // 0x140f8c7e9: xor r15, rax
    r15 = t50;

    // 0x140f8c7ec: mov rdi, rax
    rdi = v3673;

    // 0x140f8c7f9: xor r11, r15
    r11 = t51;

    // 0x140f8c806: mov rax, rdx
    rax = v3619;

    // 0x140f8c810: xor rax, r9
    rax = t52;

    // 0x140f8c813: imul rax, r9
    rax = t53;

    // 0x140f8c817: mov rcx, rax
    rcx = v3768;

    // 0x140f8c81a: shr rcx, 0x3c
    rcx = t54;

    // 0x140f8c81e: mov r15, rax
    r15 = v3768;

    // 0x140f8c821: shr r15, 0x20
    r15 = t55;

    // 0x140f8c825: shr r15, cl
    r15 = t56;

    // 0x140f8c828: xor r15, rax
    r15 = t57;

    // 0x140f8c82b: imul r15, r9
    r15 = t58;

    // 0x140f8c82f: xor r15, rdi
    r15 = t59;

    // 0x140f8c843: xor rax, r15
    rax = t60;

    // 0x140f8c849: or rax, r11
    rax = t61;

    // 0x140f8c84c: sete r9b
    r9 = t62;

    // 0x140f8c85a: xor rdx, rax
    rdx = t63;

    // 0x140f8c85d: imul rdx, rax
    rdx = t64;

    // 0x140f8c861: mov rcx, rdx
    rcx = v3860;

    // 0x140f8c864: shr rcx, 0x3c
    rcx = t65;

    // 0x140f8c868: mov r15, rdx
    r15 = v3860;

    // 0x140f8c86b: shr r15, 0x20
    r15 = t66;

    // 0x140f8c86f: shr r15, cl
    r15 = t67;

    // 0x140f8c872: xor r15, rdx
    r15 = t68;

    // 0x140f8c875: imul r15, rax
    r15 = t69;

    // 0x140f8c879: xor r15, rdi
    r15 = t70;

    // 0x140f8c88e: sete al
    rax = t71;

    // 0x140f8c891: and eax, r9d
    rax = t72;

    // 0x140f8c898: mov rcx, qword ptr [rbp - 8]
    rcx = v2792;

    // 0x140f8c8a2: add r14, rsi
    r14 = t73;

    // 0x140f8c8a5: imul r13, rax
    r13 = t74;

    // 0x140f8c8a9: add r14, r13
    r14 = t75;

    // 0x140f8c8b2: mov r13, qword ptr [rbp - 0x20]
    r13 = v3223;

    // 0x140f8c8ba: add rbx, r14
    rbx = v3986;

    // 0x140f8c8c1: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140f8c8cd: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140f8c8dc: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140f8c904: mov r12, qword ptr [rbp - 0x70]
    r12 = v2807;

    // 0x140f8c94f: mov r9, r14
    r9 = v4060;

    // 0x140f8c952: xor r9, rsi
    r9 = v4179;

    // 0x140f8c959: mov rcx, r9
    rcx = v4190;

    // 0x140f8c960: mov rdx, r9
    rdx = v4190;

    // 0x140f8c974: mov r11, r14
    r11 = v4060;

    // 0x140f8c977: xor r11, r10
    r11 = v4219;

    // 0x140f8c97e: mov rcx, r11
    rcx = v4230;

    // 0x140f8c985: mov r15, r11
    r15 = v4230;

    // 0x140f8c9ad: mov r11, rcx
    r11 = v4290;

    // 0x140f8c9c1: mov r9, r14
    r9 = v4060;

    // 0x140f8c9c4: xor r9, rsi
    r9 = v4310;

    // 0x140f8c9cb: mov rcx, r9
    rcx = v4321;

    // 0x140f8c9d2: mov r10, r9
    r10 = v4321;

    // 0x140f8c9f3: mov r15, rcx
    r15 = v4370;

    // 0x140f8ca07: mov r9, r14
    r9 = v4060;

    // 0x140f8ca0a: xor r9, rsi
    r9 = v4390;

    // 0x140f8ca11: mov rcx, r9
    rcx = v4401;

    // 0x140f8ca18: mov r10, r9
    r10 = v4401;

    // 0x140f8ca4b: mov rdx, r15
    rdx = v4377;

    // 0x140f8ca66: mov rsi, rcx
    rsi = v4518;

    // 0x140f8ca6d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3025;

    // 0x140f8ca75: imul rcx, rsi
    rcx = v4547;

    // 0x140f8ca79: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3361;

    // 0x140f8ca7d: mov r9, qword ptr [rbp - 0x50]
    r9 = v3343;

    // 0x140f8ca81: add rdx, r9
    rdx = t76;

    // 0x140f8ca84: add rdx, 2
    rdx = t77;

    // 0x140f8ca92: and rdx, r9
    rdx = t78;

    // 0x140f8ca99: adc r8d, dword ptr [rbp - 0x48]
    r8 = t79;

    // 0x140f8ca9d: shl r8, 0x21
    r8 = t80;

    // 0x140f8caa1: or r8, rdx
    r8 = t81;

    // 0x140f8caab: sub r9, r8
    r9 = t82;

    // 0x140f8caae: imul r9, qword ptr [rbp - 0x40]
    r9 = t83;

    // 0x140f8cab3: add r9, r8
    r9 = t84;

    // 0x140f8cab6: mov rdx, qword ptr [rbp - 8]
    rdx = v2792;

    // 0x140f8cac0: add r9, rbx
    r9 = t85;

    // 0x140f8cacd: add rax, r9
    rax = v4669;

    // 0x140f8cb19: mov r15, r14
    r15 = v4060;

    // 0x140f8cbbe: mov rax, r12
    rax = v5029;

    // 0x140f8cbc1: xor rax, rdi
    rax = v5036;

    // 0x140f8cbc8: mov rcx, rax
    rcx = v5047;

    // 0x140f8cbcf: mov r8, rax
    r8 = v5047;

    // 0x140f8cbd6: shr r8, cl
    r8 = v5062;

    // 0x140f8cbe6: mov r10, r12
    r10 = v5029;

    // 0x140f8cbe9: xor r10, r9
    r10 = v5083;

    // 0x140f8cbf0: mov rcx, r10
    rcx = v5094;

    // 0x140f8cbf7: mov rax, r10
    rax = v5094;

    // 0x140f8cc2e: mov r9, r12
    r9 = v5029;

    // 0x140f8cc31: xor r9, r8
    r9 = v5170;

    // 0x140f8cc38: mov rcx, r9
    rcx = v5181;

    // 0x140f8cc3f: mov r10, r9
    r10 = v5181;

    // 0x140f8cc76: mov r11, r12
    r11 = v5029;

    // 0x140f8cc79: xor r11, r10
    r11 = v5257;

    // 0x140f8cc80: mov rcx, r11
    rcx = v5268;

    // 0x140f8cc87: mov r15, r11
    r15 = v5268;

    // 0x140f8ccbe: or r8, rdi
    r8 = v5154;

    // 0x140f8ccc5: or rsi, rcx
    rsi = v4538;

    // 0x140f8ccc8: mov r11, rcx
    r11 = v5343;

    // 0x140f8ccd2: or rsi, r9
    rsi = v5361;

    // 0x140f8ccd5: mov r15, r9
    r15 = v5359;

    // 0x140f8ccdf: imul rsi, qword ptr [rbp - 0x10]
    rsi = v4712;

    // 0x140f8ccee: mov rcx, qword ptr [rbp - 8]
    rcx = v2792;

    // 0x140f8cd03: add rdx, r13
    rdx = v5441;

    // 0x140f8cd25: xor r12, rsi
    r12 = v5476;

    // 0x140f8cd2c: mov rcx, r12
    rcx = v5485;

    // 0x140f8cd33: mov rdx, r12
    rdx = v5485;

    // 0x140f8cd40: mov r10, rdx
    r10 = v5514;

    // 0x140f8cd4d: mov r8, rbx
    r8 = v4691;

    // 0x140f8cd50: xor r8, rdi
    r8 = v5523;

    // 0x140f8cd57: mov rcx, r8
    rcx = v5534;

    // 0x140f8cd5e: mov rdx, r8
    rdx = v5534;

    // 0x140f8cd80: mov rdi, rbx
    rdi = v4691;

    // 0x140f8cd83: xor rdi, rsi
    rdi = v5585;

    // 0x140f8cd8a: mov rcx, rdi
    rcx = v5596;

    // 0x140f8cd91: mov rax, rdi
    rax = v5596;

    // 0x140f8cdaf: mov rdi, rbx
    rdi = v4691;

    // 0x140f8cdb2: xor rdi, rsi
    rdi = v5643;

    // 0x140f8cdb9: mov rcx, rdi
    rcx = v5654;

    // 0x140f8cdc0: mov r8, rdi
    r8 = v5654;

    // 0x140f8cdfb: mov rdi, rbx
    rdi = v4691;

    // 0x140f8cdfe: xor rdi, rdx
    rdi = v5726;

    // 0x140f8ce05: mov rcx, rdi
    rcx = v5737;

    // 0x140f8ce0c: mov r8, rdi
    r8 = v5737;

    // 0x140f8ce2d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2673;

    // 0x140f8ce31: mov rcx, qword ptr [rcx]
    rcx = v2710;

    // 0x140f8ce4c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4518;

    // 0x140f8ce53: or rdx, r11
    rdx = v5837;

    // 0x140f8ce56: or rdx, r15
    rdx = v5839;

    // 0x140f8ce5d: imul rdx, r9
    rdx = v5818;

    // 0x140f8ce6f: mov rsi, rax
    rsi = v5879;

    // 0x140f8ce80: mov r8, qword ptr [rbp - 0x38]
    r8 = v2848;

    // 0x140f8ce84: xor r8, rax
    r8 = v5899;

    // 0x140f8ce8b: mov rcx, r8
    rcx = v5910;

    // 0x140f8ce92: mov r11, r8
    r11 = v5910;

    // 0x140f8ceb1: mov rcx, r11
    rcx = v5957;

    // 0x140f8cec4: imul rdi, rsi
    rdi = v5988;

    // 0x140f8cecb: mov r13, qword ptr [rbp - 0x20]
    r13 = v3223;

    // 0x140f8cee3: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4060;

    // 0x140f8cef5: mov rax, rsi
    rax = v6044;

    // 0x140f8cf94: mov r8, r14
    r8 = v6301;

    // 0x140f8cf97: xor r8, rdx
    r8 = v6308;

    // 0x140f8cf9e: mov rcx, r8
    rcx = v6319;

    // 0x140f8cfa5: mov rsi, r8
    rsi = v6319;

    // 0x140f8cfc0: mov r10, r14
    r10 = v6301;

    // 0x140f8cfc3: xor r10, r8
    r10 = v6359;

    // 0x140f8cfca: mov rcx, r10
    rcx = v6370;

    // 0x140f8cfd1: mov rdx, r10
    rdx = v6370;

    // 0x140f8cfef: mov r10, r14
    r10 = v6301;

    // 0x140f8cff2: xor r10, r8
    r10 = v6417;

    // 0x140f8cff9: mov rcx, r10
    rcx = v6428;

    // 0x140f8d000: mov r11, r10
    r11 = v6428;

    // 0x140f8d02e: or rsi, rcx
    rsi = v6459;

    // 0x140f8d03e: mov r11, r14
    r11 = v6301;

    // 0x140f8d045: mov r8, r14
    r8 = v6301;

    // 0x140f8d048: xor r8, rsi
    r8 = v6502;

    // 0x140f8d04f: mov rcx, r8
    rcx = v6526;

    // 0x140f8d056: mov r10, r8
    r10 = v6526;

    // 0x140f8d06a: mov r14, r13
    r14 = v6008;

    // 0x140f8d08a: mov r10, rax
    r10 = v6598;

    // 0x140f8d09b: mov r8, r11
    r8 = v6504;

    // 0x140f8d09e: xor r8, rsi
    r8 = v6618;

    // 0x140f8d0a5: mov rcx, r8
    rcx = v6629;

    // 0x140f8d0ac: mov r12, r8
    r12 = v6629;

    // 0x140f8d0ca: mov r13, qword ptr [rbp - 0x28]
    r13 = v3361;

    // 0x140f8d0ce: mov rsi, r13
    rsi = v6678;

    // 0x140f8d0d1: xor rsi, rdx
    rsi = t86;

    // 0x140f8d0d4: imul rsi, rdx
    rsi = t87;

    // 0x140f8d0d8: mov rcx, rsi
    rcx = v6689;

    // 0x140f8d0db: shr rcx, 0x3c
    rcx = t88;

    // 0x140f8d0df: mov rbx, rsi
    rbx = v6689;

    // 0x140f8d0e2: shr rbx, 0x20
    rbx = t89;

    // 0x140f8d0e6: shr rbx, cl
    rbx = t90;

    // 0x140f8d0e9: xor rbx, rsi
    rbx = t91;

    // 0x140f8d0f6: mov r11, r13
    r11 = v6678;

    // 0x140f8d0f9: xor r11, r8
    r11 = t92;

    // 0x140f8d0fc: imul r11, r8
    r11 = t93;

    // 0x140f8d100: mov rcx, r11
    rcx = v6736;

    // 0x140f8d103: shr rcx, 0x3c
    rcx = t94;

    // 0x140f8d107: mov rsi, r11
    rsi = v6736;

    // 0x140f8d10a: shr rsi, 0x20
    rsi = t95;

    // 0x140f8d10e: shr rsi, cl
    rsi = t96;

    // 0x140f8d111: imul rbx, rdx
    rbx = t97;

    // 0x140f8d115: xor rsi, r11
    rsi = t98;

    // 0x140f8d118: imul rsi, r8
    rsi = t99;

    // 0x140f8d11c: xor rsi, rbx
    rsi = t100;

    // 0x140f8d129: mov r8, r13
    r8 = v6678;

    // 0x140f8d12c: xor r8, rdx
    r8 = t101;

    // 0x140f8d12f: imul r8, rdx
    r8 = t102;

    // 0x140f8d133: mov rcx, r8
    rcx = v6798;

    // 0x140f8d136: shr rcx, 0x3c
    rcx = t103;

    // 0x140f8d13a: mov r11, r8
    r11 = v6798;

    // 0x140f8d13d: shr r11, 0x20
    r11 = t104;

    // 0x140f8d141: shr r11, cl
    r11 = t105;

    // 0x140f8d14e: xor rcx, rsi
    rcx = t106;

    // 0x140f8d151: xor r11, r8
    r11 = t107;

    // 0x140f8d154: imul r11, rdx
    r11 = t108;

    // 0x140f8d158: xor r11, rbx
    r11 = t109;

    // 0x140f8d165: xor rdx, r11
    rdx = t110;

    // 0x140f8d168: mov rax, qword ptr [rbp - 0x48]
    rax = v5567;

    // 0x140f8d16f: mov rsi, r12
    rsi = v6865;

    // 0x140f8d175: sub rsi, r9
    rsi = v6875;

    // 0x140f8d189: or rdx, rcx
    rdx = t111;

    // 0x140f8d18c: sete dl
    rdx = t112;

    // 0x140f8d199: mov r11, r13
    r11 = v6678;

    // 0x140f8d19c: xor r11, r8
    r11 = t113;

    // 0x140f8d19f: imul r11, r8
    r11 = t114;

    // 0x140f8d1a3: mov rcx, r11
    rcx = v6925;

    // 0x140f8d1a6: shr rcx, 0x3c
    rcx = t115;

    // 0x140f8d1aa: mov r15, r11
    r15 = v6925;

    // 0x140f8d1ad: shr r15, 0x20
    r15 = t116;

    // 0x140f8d1b1: shr r15, cl
    r15 = t117;

    // 0x140f8d1b4: xor r15, r11
    r15 = t118;

    // 0x140f8d1b7: imul r15, r8
    r15 = t119;

    // 0x140f8d1bb: mov r8, r14
    r8 = v6573;

    // 0x140f8d1be: and dl, r8b
    rdx = t120;

    // 0x140f8d1c1: xor r15, rbx
    r15 = t121;

    // 0x140f8d1d7: sete r10b
    r10 = t122;

    // 0x140f8d1ef: xor r13, rdx
    r13 = t123;

    // 0x140f8d1f2: imul r13, rdx
    r13 = t124;

    // 0x140f8d1f6: mov rcx, r13
    rcx = v7024;

    // 0x140f8d1f9: shr rcx, 0x3c
    rcx = t125;

    // 0x140f8d1fd: mov r10, r13
    r10 = v7024;

    // 0x140f8d200: shr r10, 0x20
    r10 = t126;

    // 0x140f8d204: shr r10, cl
    r10 = t127;

    // 0x140f8d207: xor r10, r13
    r10 = t128;

    // 0x140f8d20a: imul r10, rdx
    r10 = t129;

    // 0x140f8d20e: xor r10, rbx
    r10 = t130;

    // 0x140f8d211: sub r10, rax
    r10 = t131;

    // 0x140f8d214: mov rdx, r10
    rdx = v7071;

    // 0x140f8d217: sub rdx, rdi
    rdx = t132;

    // 0x140f8d21a: sub rdx, r9
    rdx = v7081;

    // 0x140f8d21d: sub rdx, rsi
    rdx = v7089;

    // 0x140f8d22a: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3619;

    // 0x140f8d231: xor r14, r11
    r14 = t133;

    // 0x140f8d234: imul r14, r11
    r14 = t134;

    // 0x140f8d238: mov rcx, r14
    rcx = v7116;

    // 0x140f8d23b: shr rcx, 0x3c
    rcx = t135;

    // 0x140f8d23f: mov rbx, r14
    rbx = v7116;

    // 0x140f8d242: shr rbx, 0x20
    rbx = t136;

    // 0x140f8d246: shr rbx, cl
    rbx = t137;

    // 0x140f8d253: add rcx, rdx
    rcx = t138;

    // 0x140f8d256: mov r15, qword ptr [rbp - 0x40]
    r15 = v3922;

    // 0x140f8d25d: xor rbx, r14
    rbx = t139;

    // 0x140f8d260: imul rbx, r11
    rbx = t140;

    // 0x140f8d264: xor rbx, qword ptr [rbp - 0xd0]
    rbx = t141;

    // 0x140f8d26b: mov r13, qword ptr [rbp - 8]
    r13 = v6997;

    // 0x140f8d273: sub rbx, rax
    rbx = t142;

    // 0x140f8d276: mov rdx, rbx
    rdx = v7188;

    // 0x140f8d279: sub rdx, rdi
    rdx = t143;

    // 0x140f8d27c: sub rdx, r9
    rdx = v7198;

    // 0x140f8d27f: sub rdx, rsi
    rdx = v7206;

    // 0x140f8d282: sub rdx, rcx
    rdx = v7214;

    // 0x140f8d28f: add r11, rdx
    r11 = t144;

    // 0x140f8d296: add rdi, r9
    rdi = v7240;

    // 0x140f8d299: add rdi, rsi
    rdi = v7248;

    // 0x140f8d29c: add rdi, rcx
    rdi = v7256;

    // 0x140f8d2b4: add rcx, r11
    rcx = v7274;

    // 0x140f8d2bb: mov r8, qword ptr [rbp - 0x38]
    r8 = v6027;

    // 0x140f8d2bf: mov rdx, r8
    rdx = v7316;

    // 0x140f8d2c2: or rdx, r13
    rdx = v7182;

    // 0x140f8d2c5: or rdx, qword ptr [rbp - 0x88]
    rdx = v4518;

    // 0x140f8d2cc: mov r9, qword ptr [rbp - 0x18]
    r9 = v5879;

    // 0x140f8d2d0: or rdx, r9
    rdx = v7327;

    // 0x140f8d2d3: or rdx, r15
    rdx = v7336;

    // 0x140f8d2d6: or rdx, qword ptr [rbp - 0xa0]
    rdx = v7343;

    // 0x140f8d2dd: or rdx, qword ptr [rbp - 0xa8]
    rdx = v7350;

    // 0x140f8d2e4: mov rax, qword ptr [rbp - 0x28]
    rax = v3361;

    // 0x140f8d2e8: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5463;

    // 0x140f8d2ef: sub rax, rcx
    rax = v7364;

    // 0x140f8d2f2: mov r13, qword ptr [rbp - 0x30]
    r13 = v6598;

    // 0x140f8d2f6: or rdx, r13
    rdx = v7357;

    // 0x140f8d2f9: imul rdx, rax
    rdx = v7368;

    // 0x140f8d2fd: add rdx, rcx
    rdx = v7385;

    // 0x140f8d30a: mov rax, qword ptr [rbp - 0x90]
    rax = v4045;

    // 0x140f8d311: mov rsi, rax
    rsi = v7399;

    // 0x140f8d314: imul rsi, rcx
    rsi = t145;

    // 0x140f8d318: mov r11, qword ptr [rbp - 0x10]
    r11 = v5846;

    // 0x140f8d31c: imul r11, rax
    r11 = v7399;

    // 0x140f8d320: mov r14, rax
    r14 = v7399;

    // 0x140f8d32d: imul rax, r11
    rax = t146;

    // 0x140f8d331: add rax, rsi
    rax = t147;

    // 0x140f8d33e: imul rdi, r11
    rdi = t148;

    // 0x140f8d34c: imul rsi, r14
    rsi = t149;

    // 0x140f8d350: add rdi, rsi
    rdi = t150;

    // 0x140f8d353: mov r14, qword ptr [rbp - 0x80]
    r14 = v4060;

    // 0x140f8d357: mov rsi, r14
    rsi = v7449;

    // 0x140f8d368: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4019;

    // 0x140f8d36f: imul r11, rcx
    r11 = t151;

    // 0x140f8d373: add rcx, rdi
    rcx = t152;

    // 0x140f8d384: add r15, rdi
    r15 = v7441;

    // 0x140f8d387: add rsi, rdi
    rsi = v7441;

    // 0x140f8d38a: add r11, rdi
    r11 = t153;

    // 0x140f8d38d: imul rcx, r9
    rcx = v7465;

    // 0x140f8d391: sub r15, rcx
    r15 = t154;

    // 0x140f8d394: sub rsi, rcx
    rsi = t155;

    // 0x140f8d397: sub r11, rcx
    r11 = t156;

    // 0x140f8d39a: add rcx, rax
    rcx = t157;

    // 0x140f8d3a1: sub rsi, r15
    rsi = v7515;

    // 0x140f8d3a4: sub r11, r15
    r11 = v7523;

    // 0x140f8d3a7: add rcx, r15
    rcx = v7531;

    // 0x140f8d3ae: sub r11, rsi
    r11 = v7551;

    // 0x140f8d3b1: add rcx, rsi
    rcx = v7559;

    // 0x140f8d3b4: mov rax, qword ptr [rbp - 0x40]
    rax = v7157;

    // 0x140f8d3b8: or rax, qword ptr [rbp - 8]
    rax = v6997;

    // 0x140f8d3c4: add rcx, r11
    rcx = v7579;

    // 0x140f8d43b: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2805;

    // 0x140f8d446: add rax, rsi
    rax = v7771;

    // 0x140f8d449: imul rax, qword ptr [rbp - 0x10]
    rax = v7783;

    // 0x140f8d463: mov r15, r14
    r15 = v7809;

    // 0x140f8d46b: add r11, rsi
    r11 = v7795;

    // 0x140f8d46e: sub r11, r15
    r11 = v7817;

    // 0x140f8d476: sub r14, r15
    r14 = v7809;

    // 0x140f8d479: sub r14, r11
    r14 = v7837;

    // 0x140f8d47c: add rsi, qword ptr [rbp - 0x100]
    rsi = v3483;

    // 0x140f8d486: sub rsi, r15
    rsi = v7853;

    // 0x140f8d489: add rax, r15
    rax = v7813;

    // 0x140f8d491: sub rsi, r14
    rsi = v7869;

    // 0x140f8d494: sub rsi, r11
    rsi = v7889;

    // 0x140f8d497: add rax, r11
    rax = v7833;

    // 0x140f8d49a: add rax, r14
    rax = v7885;

    // 0x140f8d4a2: add rax, rsi
    rax = v7921;

    // 0x140f8d4a5: mov r13, qword ptr [rbp - 0xe0]
    r13 = v4450;

    // 0x140f8d4bd: mov r8, qword ptr [rbp - 0x70]
    r8 = v2807;

    // 0x140f8d4c4: mov rsi, r11
    rsi = v7946;

    // 0x140f8d4d4: mov r14, rdi
    r14 = v7963;

    // 0x140f8d4e4: mov r13, qword ptr [rbp - 0x58]
    r13 = v2673;

    // 0x140f8d4e8: mov r9, qword ptr [rbp - 0x20]
    r9 = v7297;

    // 0x140f8d50d: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5244;

    // 0x140f8d535: mov r8, qword ptr [rbp - 0x18]
    r8 = v5879;

    // 0x140f8d53c: mov r15, qword ptr [rbp - 0x90]
    r15 = v4045;

    // 0x140f8d543: lea rcx, [r14 + r15]
    rcx = v8099;

    // 0x140f8d547: imul r9, rcx
    r9 = v8101;

    // 0x140f8d54b: mov rax, rsi
    rax = v7955;

    // 0x140f8d54e: sub rax, r9
    rax = t158;

    // 0x140f8d551: add rdx, rax
    rdx = t159;

    // 0x140f8d559: sub rcx, r9
    rcx = t160;

    // 0x140f8d55c: sub rcx, rdx
    rcx = v8129;

    // 0x140f8d569: imul rax, r15
    rax = t161;

    // 0x140f8d57a: add rax, r14
    rax = v8147;

    // 0x140f8d57d: sub rax, rdx
    rax = v8161;

    // 0x140f8d580: sub rax, r9
    rax = t162;

    // 0x140f8d583: add r9, r13
    r9 = v8103;

    // 0x140f8d586: add r9, rdx
    r9 = v8185;

    // 0x140f8d589: mov rdx, rcx
    rdx = v8137;

    // 0x140f8d591: sub rax, rdx
    rax = v8177;

    // 0x140f8d594: sub rcx, rdx
    rcx = v8137;

    // 0x140f8d597: add r9, rdx
    r9 = v8193;

    // 0x140f8d59f: sub rcx, rax
    rcx = v8215;

    // 0x140f8d5a2: add r9, rax
    r9 = v8223;

    // 0x140f8d5aa: add r9, rcx
    r9 = v8243;

    // 0x140f8d5ad: mov rax, qword ptr [rbp - 0x58]
    rax = v2673;

    // 0x140f8d5b8: mov rax, qword ptr [rbp - 0x120]
    rax = v3236;

    // 0x140f8d5bf: add rax, r14
    rax = v8276;

    // 0x140f8d5c2: mov r9, qword ptr [rbp - 0x10]
    r9 = v5846;

    // 0x140f8d5c9: imul r9, rax
    r9 = v8278;

    // 0x140f8d5cd: sub rsi, r9
    rsi = t163;

    // 0x140f8d5d0: mov r8, qword ptr [rbp - 0x108]
    r8 = v3251;

    // 0x140f8d5d7: add rdi, r8
    rdi = t164;

    // 0x140f8d5da: add rdi, rsi
    rdi = t165;

    // 0x140f8d5e7: mov rax, qword ptr [rbp - 0x60]
    rax = v6301;

    // 0x140f8d5eb: mov rsi, rax
    rsi = v8327;

    // 0x140f8d5ee: xor rsi, r15
    rsi = v8325;

    // 0x140f8d5f5: mov rcx, rsi
    rcx = v8338;

    // 0x140f8d5fc: mov rdx, rsi
    rdx = v8338;

    // 0x140f8d603: shr rdx, cl
    rdx = v8353;

    // 0x140f8d613: xor rax, rsi
    rax = v8374;

    // 0x140f8d61a: mov rcx, rax
    rcx = v8383;

    // 0x140f8d621: mov r11, rax
    r11 = v8383;

    // 0x140f8d653: mov rdx, rcx
    rdx = v8445;

    // 0x140f8d663: mov rsi, r8
    rsi = v8307;

    // 0x140f8d666: add rsi, rcx
    rsi = t166;

    // 0x140f8d669: and rsi, rax
    rsi = t167;

    // 0x140f8d66c: mov rax, rdi
    rax = v8317;

    // 0x140f8d66f: mov r8, qword ptr [rbp - 0x38]
    r8 = v6027;

    // 0x140f8d67e: adc ecx, dword ptr [rbp - 0x118]
    rcx = t168;

    // 0x140f8d684: shl rcx, 0x21
    rcx = t169;

    // 0x140f8d688: or rcx, rsi
    rcx = t170;

    // 0x140f8d695: imul rdx, rcx
    rdx = t171;

    // 0x140f8d699: sub r14, rax
    r14 = v7967;

    // 0x140f8d69c: sub r14, r9
    r14 = t172;

    // 0x140f8d69f: add r14, rdx
    r14 = t173;

    // 0x140f8d6a2: mov r11, qword ptr [rbp - 0x30]
    r11 = v6598;

    // 0x140f8d6aa: sub rdi, rax
    rdi = v8317;

    // 0x140f8d6ad: sub rdi, r14
    rdi = v8563;

    // 0x140f8d6b5: add r9, r13
    r9 = v8295;

    // 0x140f8d6b8: add r9, rax
    r9 = v8583;

    // 0x140f8d6bb: add r9, r14
    r9 = v8591;

    // 0x140f8d6be: add r9, rdi
    r9 = v8599;

    // 0x140f8d6c1: mov r14, qword ptr [rbp - 0x58]
    r14 = v2673;

    // 0x140f8d6da: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5846;

    // 0x140f8d6de: mov rdx, rdi
    rdx = v8638;

    // 0x140f8d6e1: imul rdx, rcx
    rdx = v8630;

    // 0x140f8d6e5: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5957;

    // 0x140f8d6fc: mov r15, qword ptr [rbp - 0x18]
    r15 = v5879;

    // 0x140f8d700: imul rax, r15
    rax = v8658;

    // 0x140f8d711: sub r12, rcx
    r12 = v8692;

    // 0x140f8d725: mov r9, r11
    r9 = v8557;

    // 0x140f8d728: sub r10, rax
    r10 = t174;

    // 0x140f8d72b: sub r10, rcx
    r10 = v8724;

    // 0x140f8d72e: sub r10, r12
    r10 = v8732;

    // 0x140f8d73b: add rdx, r10
    rdx = t175;

    // 0x140f8d73e: mov r11, qword ptr [rbp - 8]
    r11 = v6997;

    // 0x140f8d746: sub rbx, rax
    rbx = t176;

    // 0x140f8d749: sub rbx, rcx
    rbx = v8764;

    // 0x140f8d74c: sub rbx, r12
    rbx = v8772;

    // 0x140f8d74f: sub rbx, rdx
    rbx = v8780;

    // 0x140f8d75c: add rsi, rbx
    rsi = t177;

    // 0x140f8d763: add rax, rcx
    rax = v8806;

    // 0x140f8d766: add rax, r12
    rax = v8814;

    // 0x140f8d769: add rax, rdx
    rax = v8822;

    // 0x140f8d783: mov rdx, rdi
    rdx = v8638;

    // 0x140f8d786: imul rax, rdi
    rax = v8848;

    // 0x140f8d78a: mov r10, qword ptr [rbp - 0x40]
    r10 = v7157;

    // 0x140f8d792: add rcx, rsi
    rcx = v8840;

    // 0x140f8d795: mov r12, r14
    r12 = v8615;

    // 0x140f8d7a9: imul rdx, rsi
    rdx = v8883;

    // 0x140f8d7c2: imul rcx, r15
    rcx = v8899;

    // 0x140f8d7d0: sub rax, rsi
    rax = v8905;

    // 0x140f8d7d3: mov r8, r9
    r8 = v8722;

    // 0x140f8d7da: sub rax, r8
    rax = v8925;

    // 0x140f8d7dd: mov r9, r8
    r9 = v8935;

    // 0x140f8d7f1: sub rax, r8
    rax = v8939;

    // 0x140f8d7fe: add rcx, rsi
    rcx = v8983;

    // 0x140f8d801: add rcx, r9
    rcx = v8991;

    // 0x140f8d804: add rcx, r8
    rcx = v8999;

    // 0x140f8d807: add rcx, rax
    rcx = v9007;

    // 0x140f8d822: pop rbp
    rbp = v2057;

    // 0x141c3d991: mov rbp, rsp
    rbp = v9054;

    // 0x141c3d99b: mov rax, qword ptr [r12]
    rax = v7991;

    // 0x141c3d9a6: mov rax, qword ptr [r12 + 8]
    rax = v7389;

    // 0x141c3d9b2: mov rax, qword ptr [r12 + 0x30]
    rax = v7611;

    // 0x141c3d9be: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141c3d9c6: mov r13, qword ptr [r12 + 0x198]
    r13 = v8862;

    // 0x141c3da09: mov rcx, rdx
    rcx = v9163;

    // 0x141c3da0c: mov r8, rdx
    r8 = v9163;

    // 0x141c3da32: add rax, rdx
    rax = v9210;

    // 0x141c3da3c: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141c3da48: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141c3da57: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141c3da63: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141c3da72: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v7925;

    // 0x141c3da81: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141c3da90: mov rcx, qword ptr [r12 + 0x120]
    rcx = v8255;

    // 0x141c3da9f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v8607;

    // 0x141c3dac9: mov rdx, r8
    rdx = v9173;

    // 0x141c3dacc: mov r15, r8
    r15 = v9173;

    // 0x141c3dae7: mov r14, rdi
    r14 = v9159;

    // 0x141c3daed: add rax, rsi
    rax = v9393;

    // 0x141c3db08: or rax, rcx
    rax = v9343;

    // 0x141c3db15: mov rdx, rax
    rdx = v9429;

    // 0x141c3db18: xor rdx, rdi
    rdx = v9436;

    // 0x141c3db1f: mov rcx, rdx
    rcx = v9447;

    // 0x141c3db26: mov rsi, rdx
    rsi = v9447;

    // 0x141c3db3d: mov r9, rax
    r9 = v9429;

    // 0x141c3db40: xor r9, r8
    r9 = v9483;

    // 0x141c3db47: mov rcx, r9
    rcx = v9494;

    // 0x141c3db4e: mov rdx, r9
    rdx = v9494;

    // 0x141c3db70: mov r8, rax
    r8 = v9429;

    // 0x141c3db73: xor r8, rdi
    r8 = v9545;

    // 0x141c3db7a: mov rcx, r8
    rcx = v9556;

    // 0x141c3db81: mov r9, r8
    r9 = v9556;

    // 0x141c3dbc6: mov r11, rdi
    r11 = v9632;

    // 0x141c3dbdc: or r8, rcx
    r8 = v9587;

    // 0x141c3dbf3: xor rax, r8
    rax = v9690;

    // 0x141c3dbfa: mov rcx, rax
    rcx = v9699;

    // 0x141c3dc01: mov r9, rax
    r9 = v9699;

    // 0x141c3dc37: imul rax, rcx
    rax = v9777;

    // 0x141c3dc3b: mov r12, rcx
    r12 = v9770;

    // 0x141c3dc4b: mov r11, r10
    r11 = v9115;

    // 0x141c3dc5d: add rsi, rdi
    rsi = v9833;

    // 0x141c3dc78: mov rdi, rdx
    rdi = v9866;

    // 0x141c3dc7b: xor rdi, rsi
    rdi = v9868;

    // 0x141c3dc82: mov rcx, rdi
    rcx = v9879;

    // 0x141c3dc89: mov rax, rdi
    rax = v9879;

    // 0x141c3dc90: shr rax, cl
    rax = v9894;

    // 0x141c3dca4: mov r8, rdx
    r8 = v9866;

    // 0x141c3dca7: xor r8, rdi
    r8 = v9919;

    // 0x141c3dcae: mov rcx, r8
    rcx = v9930;

    // 0x141c3dcb5: mov rsi, r8
    rsi = v9930;

    // 0x141c3dcd3: mov r8, rdx
    r8 = v9866;

    // 0x141c3dcd6: xor r8, rdi
    r8 = v9977;

    // 0x141c3dcdd: mov rcx, r8
    rcx = v9988;

    // 0x141c3dce4: mov r9, r8
    r9 = v9988;

    // 0x141c3dd1f: mov rax, r13
    rax = v9117;

    // 0x141c3dd31: or r15, rcx
    r15 = v10019;

    // 0x141c3dd41: xor rdx, r9
    rdx = v10090;

    // 0x141c3dd48: mov rcx, rdx
    rcx = v10099;

    // 0x141c3dd4f: mov r10, rdx
    r10 = v10099;

    // 0x141c3dd7d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9632;

    // 0x141c3dd85: imul rcx, r9
    rcx = v10182;

    // 0x141c3dd9a: add rdi, r8
    rdi = v10212;

    // 0x141c3ddb5: mov r10, rdi
    r10 = v10234;

    // 0x141c3ddb8: xor r10, r9
    r10 = v10236;

    // 0x141c3ddbf: mov rcx, r10
    rcx = v10247;

    // 0x141c3ddc6: mov r8, r10
    r8 = v10247;

    // 0x141c3dde1: mov r10, rdi
    r10 = v10234;

    // 0x141c3dde4: xor r10, r9
    r10 = v10287;

    // 0x141c3ddeb: mov rcx, r10
    rcx = v10298;

    // 0x141c3ddf2: mov r11, r10
    r11 = v10298;

    // 0x141c3de1d: mov r11, rdi
    r11 = v10234;

    // 0x141c3de20: xor r11, r10
    r11 = v10354;

    // 0x141c3de27: mov rcx, r11
    rcx = v10365;

    // 0x141c3de2e: mov rbx, r11
    rbx = v10365;

    // 0x141c3de70: or r10, r9
    r10 = v10347;

    // 0x141c3de81: xor rdi, r9
    rdi = v10467;

    // 0x141c3de88: mov rcx, rdi
    rcx = v10476;

    // 0x141c3de8f: mov r12, rdi
    r12 = v10476;

    // 0x141c3dec1: mov rsi, qword ptr [rbp - 0x18]
    rsi = v9770;

    // 0x141c3decb: imul rsi, rdi
    rsi = v10566;

    // 0x141c3decf: mov r12, qword ptr [rbp - 0x40]
    r12 = v9173;

    // 0x141c3dee5: add r11, rbx
    r11 = v10598;

    // 0x141c3df02: or r13, r15
    r13 = v10081;

    // 0x141c3df08: or rcx, r10
    rcx = v10458;

    // 0x141c3df27: mov r9, r10
    r9 = v10655;

    // 0x141c3df2a: xor r9, rdi
    r9 = v10659;

    // 0x141c3df31: mov rcx, r9
    rcx = v10670;

    // 0x141c3df38: mov r11, r9
    r11 = v10670;

    // 0x141c3df53: mov r9, r10
    r9 = v10655;

    // 0x141c3df56: xor r9, rdi
    r9 = v10710;

    // 0x141c3df5d: mov rcx, r9
    rcx = v10721;

    // 0x141c3df64: mov r14, r9
    r14 = v10721;

    // 0x141c3df8f: mov r9, r10
    r9 = v10655;

    // 0x141c3df92: xor r9, rdi
    r9 = v10777;

    // 0x141c3df99: mov rcx, r9
    rcx = v10788;

    // 0x141c3dfa0: mov r14, r9
    r14 = v10788;

    // 0x141c3dfc1: mov r14, rcx
    r14 = v10837;

    // 0x141c3dfce: xor r10, rdi
    r10 = v10846;

    // 0x141c3dfd5: mov rcx, r10
    rcx = v10855;

    // 0x141c3dfdc: mov r9, r10
    r9 = v10855;

    // 0x141c3dfe6: or r14, rbx
    r14 = v10770;

    // 0x141c3e013: or rcx, r14
    rcx = v10884;

    // 0x141c3e029: mov r13, qword ptr [rbp - 0x30]
    r13 = v9632;

    // 0x141c3e031: imul rax, rbx
    rax = v10995;

    // 0x141c3e047: add rsi, r8
    rsi = v11025;

    // 0x141c3e062: mov r9, qword ptr [rbp - 0x28]
    r9 = v10062;

    // 0x141c3e069: mov rax, r13
    rax = v10993;

    // 0x141c3e086: mov rax, rcx
    rax = v11047;

    // 0x141c3e089: mov r11, rcx
    r11 = v11047;

    // 0x141c3e08c: xor r11, r8
    r11 = v11080;

    // 0x141c3e093: mov rcx, r11
    rcx = v11093;

    // 0x141c3e09a: mov rdx, r11
    rdx = v11093;

    // 0x141c3e0ae: mov r14, rax
    r14 = v11082;

    // 0x141c3e0b1: mov r12, rax
    r12 = v11082;

    // 0x141c3e0b4: xor r14, rdi
    r14 = v11122;

    // 0x141c3e0bb: mov rcx, r14
    rcx = v11135;

    // 0x141c3e0c2: mov rax, r14
    rax = v11135;

    // 0x141c3e0f8: mov r8, r12
    r8 = v11126;

    // 0x141c3e0fb: xor r8, rdx
    r8 = v11202;

    // 0x141c3e102: mov rcx, r8
    rcx = v11224;

    // 0x141c3e109: mov r11, r8
    r11 = v11224;

    // 0x141c3e12c: or rcx, rdi
    rcx = v11195;

    // 0x141c3e143: mov r8, r12
    r8 = v11126;

    // 0x141c3e146: xor r8, rdi
    r8 = v11307;

    // 0x141c3e14d: mov rcx, r8
    rcx = v11318;

    // 0x141c3e154: mov r11, r8
    r11 = v11318;

    // 0x141c3e19d: mov rdx, r13
    rdx = v10993;

    // 0x141c3e1b3: mov r14, rcx
    r14 = v11422;

    // 0x141c3e1b6: mov r9, rcx
    r9 = v11422;

    // 0x141c3e1b9: xor r14, rdi
    r14 = v11424;

    // 0x141c3e1c0: mov rcx, r14
    rcx = v11437;

    // 0x141c3e1c7: mov r8, r14
    r8 = v11437;

    // 0x141c3e1ef: mov r14, r9
    r14 = v11428;

    // 0x141c3e1f2: xor r14, rdi
    r14 = v11487;

    // 0x141c3e1f9: mov rcx, r14
    rcx = v11498;

    // 0x141c3e200: mov rdx, r14
    rdx = v11498;

    // 0x141c3e21e: mov r14, r9
    r14 = v11428;

    // 0x141c3e228: xor r14, rdi
    r14 = v11545;

    // 0x141c3e22f: mov rcx, r14
    rcx = v11567;

    // 0x141c3e236: mov r12, r14
    r12 = v11567;

    // 0x141c3e26e: imul r15, rbx
    r15 = v11072;

    // 0x141c3e274: or rdi, rcx
    rdi = v11598;

    // 0x141c3e284: mov r14, r9
    r14 = v11428;

    // 0x141c3e287: xor r14, rdi
    r14 = v11670;

    // 0x141c3e28e: mov rcx, r14
    rcx = v11681;

    // 0x141c3e295: mov r12, r14
    r12 = v11681;

    // 0x141c3e2c4: imul r11, rcx
    r11 = v11468;

    // 0x141c3e2ea: add rsi, rcx
    rsi = v11806;

    // 0x141c3e305: mov r8, qword ptr [rbp - 0x28]
    r8 = v10062;

    // 0x141c3e30c: mov r9, r13
    r9 = v10993;

    // 0x141c3e30f: mov rdx, r13
    rdx = v10993;

    // 0x141c3e31f: mov r11, rsi
    r11 = v11828;

    // 0x141c3e322: xor r11, rdi
    r11 = v11853;

    // 0x141c3e329: mov rcx, r11
    rcx = v11864;

    // 0x141c3e330: mov r10, r11
    r10 = v11864;

    // 0x141c3e358: mov rdi, rsi
    rdi = v11828;

    // 0x141c3e35b: xor rdi, rdx
    rdi = v11914;

    // 0x141c3e362: mov rcx, rdi
    rcx = v11925;

    // 0x141c3e369: mov r11, rdi
    r11 = v11925;

    // 0x141c3e394: mov r11, rsi
    r11 = v11828;

    // 0x141c3e397: xor r11, rdx
    r11 = v11981;

    // 0x141c3e39e: mov rcx, r11
    rcx = v11992;

    // 0x141c3e3a5: mov r14, r11
    r14 = v11992;

    // 0x141c3e3c8: or rcx, rdi
    rcx = v11974;

    // 0x141c3e3df: mov r11, rsi
    r11 = v11828;

    // 0x141c3e3e2: xor r11, rdi
    r11 = v12075;

    // 0x141c3e3e9: mov rcx, r11
    rcx = v12086;

    // 0x141c3e3f0: mov r14, r11
    r14 = v12086;

    // 0x141c3e425: imul rbx, rax
    rbx = v11895;

    // 0x141c3e429: mov r13, rbx
    r13 = v12176;

    // 0x141c3e439: mov rax, r9
    rax = v11841;

    // 0x141c3e47f: mov rdi, rsi
    rdi = v11828;

    // 0x141c3e482: mov r14, rsi
    r14 = v11828;

    // 0x141c3e485: xor r14, r9
    r14 = v12307;

    // 0x141c3e48c: mov rcx, r14
    rcx = v12320;

    // 0x141c3e493: mov rsi, r14
    rsi = v12320;

    // 0x141c3e4a7: mov rdx, rdi
    rdx = v12309;

    // 0x141c3e4aa: xor rdx, r8
    rdx = v12349;

    // 0x141c3e4b1: mov rcx, rdx
    rcx = v12360;

    // 0x141c3e4b8: mov rax, rdx
    rax = v12360;

    // 0x141c3e4ea: mov rdx, rdi
    rdx = v12309;

    // 0x141c3e4ed: mov r8, rdi
    r8 = v12309;

    // 0x141c3e4f7: xor rdx, rax
    rdx = v12427;

    // 0x141c3e4fe: mov rcx, rdx
    rcx = v12451;

    // 0x141c3e505: mov rdi, rdx
    rdi = v12451;

    // 0x141c3e526: mov r9, rax
    r9 = v12500;

    // 0x141c3e533: mov rdx, r8
    rdx = v12431;

    // 0x141c3e536: xor rdx, rax
    rdx = v12509;

    // 0x141c3e53d: mov rcx, rdx
    rcx = v12520;

    // 0x141c3e544: mov rdi, rdx
    rdi = v12520;

    // 0x141c3e5a3: imul r11, rax
    r11 = v12203;

    // 0x141c3e5c4: mov r14, qword ptr [rbp - 0x10]
    r14 = v9391;

    // 0x141c3e5cc: add r15, rcx
    r15 = v12733;

    // 0x141c3e620: mov r8, r13
    r8 = v12757;

    // 0x141c3e623: xor r8, rdi
    r8 = v12814;

    // 0x141c3e62a: mov rcx, r8
    rcx = v12825;

    // 0x141c3e631: mov rsi, r8
    rsi = v12825;

    // 0x141c3e64f: mov r8, r13
    r8 = v12757;

    // 0x141c3e652: xor r8, rdi
    r8 = v12872;

    // 0x141c3e659: mov rcx, r8
    rcx = v12883;

    // 0x141c3e660: mov r9, r8
    r9 = v12883;

    // 0x141c3e68b: mov r10, r13
    r10 = v12757;

    // 0x141c3e68e: xor r10, r8
    r10 = v12939;

    // 0x141c3e695: mov rcx, r10
    rcx = v12950;

    // 0x141c3e69c: mov r9, r10
    r9 = v12950;

    // 0x141c3e6ba: mov r10, r13
    r10 = v12757;

    // 0x141c3e6bd: xor r10, r8
    r10 = v12997;

    // 0x141c3e6c4: mov rcx, r10
    rcx = v13008;

    // 0x141c3e6cb: mov rbx, r10
    rbx = v13008;

    // 0x141c3e6e2: or rcx, rdi
    rcx = v12932;

    // 0x141c3e703: or rsi, rcx
    rsi = v13046;

    // 0x141c3e71a: mov rsi, rcx
    rsi = v13116;

    // 0x141c3e71d: mov r8, r15
    r8 = v12770;

    // 0x141c3e72e: imul rcx, rsi
    rcx = v13127;

    // 0x141c3e732: mov r9, rsi
    r9 = v13123;

    // 0x141c3e739: mov rax, qword ptr [rbp - 0x68]
    rax = v9263;

    // 0x141c3e74d: add r11, rdx
    r11 = v13182;

    // 0x141c3e75e: mov r15, qword ptr [rbp - 0x28]
    r15 = v10062;

    // 0x141c3e765: mov rcx, r8
    rcx = v13125;

    // 0x141c3e785: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9632;

    // 0x141c3e79e: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v12309;

    // 0x141c3e7b9: imul r12, r9
    r12 = v13236;

    // 0x141c3e7f7: mov rbx, r9
    rbx = v13400;

    // 0x141c3e7fa: xor rbx, r8
    rbx = v13407;

    // 0x141c3e801: mov rcx, rbx
    rcx = v13418;

    // 0x141c3e808: mov r10, rbx
    r10 = v13418;

    // 0x141c3e823: mov rdi, r9
    rdi = v13400;

    // 0x141c3e826: xor rdi, r8
    rdi = v13458;

    // 0x141c3e82d: mov rcx, rdi
    rcx = v13469;

    // 0x141c3e834: mov rbx, rdi
    rbx = v13469;

    // 0x141c3e86f: mov rdx, r9
    rdx = v13400;

    // 0x141c3e872: xor rdx, rdi
    rdx = v13555;

    // 0x141c3e879: mov rcx, rdx
    rcx = v13566;

    // 0x141c3e880: mov r10, rdx
    r10 = v13566;

    // 0x141c3e88a: or r8, qword ptr [rbp - 0x88]
    r8 = v12669;

    // 0x141c3e8bb: mov rdi, r9
    rdi = v13400;

    // 0x141c3e8be: xor rdi, rax
    rdi = v13649;

    // 0x141c3e8c5: mov rcx, rdi
    rcx = v13660;

    // 0x141c3e8cc: mov r10, rdi
    r10 = v13660;

    // 0x141c3e8f6: or rax, rdx
    rax = v13647;

    // 0x141c3e8f9: or rax, r8
    rax = v13595;

    // 0x141c3e8fc: imul rax, rsi
    rax = v13265;

    // 0x141c3e91a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9115;

    // 0x141c3e921: mov rdi, qword ptr [rbp - 0x68]
    rdi = v9263;

    // 0x141c3e947: mov rax, qword ptr [rbp - 0x10]
    rax = v9391;

    // 0x141c3e94f: add r11, rsi
    r11 = v13843;

    // 0x141c3e952: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9632;

    // 0x141c3e95d: mov r14, qword ptr [rbp - 0x48]
    r14 = v13123;

    // 0x141c3e961: imul rdx, r14
    rdx = v13867;

    // 0x141c3e96f: add r8, rcx
    r8 = v13897;

    // 0x141c3e993: mov r8, rax
    r8 = v13939;

    // 0x141c3e9a0: mov r12, qword ptr [rbp - 0x60]
    r12 = v11126;

    // 0x141c3e9a4: mov rdi, r12
    rdi = v13951;

    // 0x141c3e9a7: xor rdi, rsi
    rdi = v13949;

    // 0x141c3e9ae: mov rcx, rdi
    rcx = v13962;

    // 0x141c3e9b5: mov rax, rdi
    rax = v13962;

    // 0x141c3e9da: mov rsi, r12
    rsi = v13951;

    // 0x141c3e9dd: xor rsi, rdx
    rsi = v14021;

    // 0x141c3e9e4: mov rcx, rsi
    rcx = v14032;

    // 0x141c3e9eb: mov rdi, rsi
    rdi = v14032;

    // 0x141c3ea16: mov rsi, r12
    rsi = v13951;

    // 0x141c3ea19: xor rsi, rdx
    rsi = v14088;

    // 0x141c3ea20: mov rcx, rsi
    rcx = v14099;

    // 0x141c3ea27: mov rdi, rsi
    rdi = v14099;

    // 0x141c3ea5b: imul rdi, r14
    rdi = v14159;

    // 0x141c3ea79: mov r8, r12
    r8 = v13951;

    // 0x141c3ea7c: xor r8, rdx
    r8 = v14192;

    // 0x141c3ea83: mov rcx, r8
    rcx = v14203;

    // 0x141c3ea8a: mov r10, r8
    r10 = v14203;

    // 0x141c3ea91: shr r10, cl
    r10 = v14218;

    // 0x141c3eaca: mov rsi, r12
    rsi = v13951;

    // 0x141c3eacd: xor rsi, r10
    rsi = v14292;

    // 0x141c3ead4: mov rcx, rsi
    rcx = v14303;

    // 0x141c3eadb: mov r8, rsi
    r8 = v14303;

    // 0x141c3eb00: mov r10, r14
    r10 = v13883;

    // 0x141c3eb03: imul r10, rax
    r10 = v14361;

    // 0x141c3eb27: mov r15, qword ptr [rbp - 0x10]
    r15 = v9391;

    // 0x141c3eb32: sub r10, rsi
    r10 = v14365;

    // 0x141c3eb42: mov r8, rax
    r8 = v14436;

    // 0x141c3eb49: mov rcx, qword ptr [rbp - 0x70]
    rcx = v13716;

    // 0x141c3eb4d: or rcx, qword ptr [rbp - 0x78]
    rcx = v13629;

    // 0x141c3eb5b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v13194;

    // 0x141c3eb80: mov rdx, qword ptr [rbp - 0x18]
    rdx = v13540;

    // 0x141c3eb94: xor r9, rdx
    r9 = v14513;

    // 0x141c3eb9b: mov rcx, r9
    rcx = v14522;

    // 0x141c3eba2: mov r11, r9
    r11 = v14522;

    // 0x141c3ebbe: sub rcx, r8
    rcx = v14580;

    // 0x141c3ebd8: mov r11, r13
    r11 = v12757;

    // 0x141c3ebdb: xor r11, rbx
    r11 = v14600;

    // 0x141c3ebe2: mov rcx, r11
    rcx = v14611;

    // 0x141c3ebe9: mov r9, r11
    r9 = v14611;

    // 0x141c3ec00: mov r15, r13
    r15 = v12757;

    // 0x141c3ec03: xor r15, r11
    r15 = v14647;

    // 0x141c3ec0a: mov rcx, r15
    rcx = v14658;

    // 0x141c3ec11: mov r12, r15
    r12 = v14658;

    // 0x141c3ec33: mov rbx, r13
    rbx = v12757;

    // 0x141c3ec36: xor rbx, r11
    rbx = v14709;

    // 0x141c3ec3d: mov rcx, rbx
    rcx = v14720;

    // 0x141c3ec44: mov r15, rbx
    r15 = v14720;

    // 0x141c3ec75: mov r15, r11
    r15 = v14785;

    // 0x141c3ec86: xor r13, r11
    r13 = v14805;

    // 0x141c3ec8d: mov rcx, r13
    rcx = v14814;

    // 0x141c3ec94: mov rbx, r13
    rbx = v14814;

    // 0x141c3eca8: mov r12, qword ptr [rbp - 0x18]
    r12 = v14495;

    // 0x141c3ecd0: mov rcx, qword ptr [rbp - 0x58]
    rcx = v12651;

    // 0x141c3ecd4: mov r9, qword ptr [rbp - 0x10]
    r9 = v9391;

    // 0x141c3ecdd: mov r15, rcx
    r15 = v14919;

    // 0x141c3ece0: mov r11, qword ptr [rbp - 0x50]
    r11 = v11742;

    // 0x141c3ecf1: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v11428;

    // 0x141c3ecf8: xor rbx, r9
    rbx = v14937;

    // 0x141c3ecff: mov rcx, rbx
    rcx = v14948;

    // 0x141c3ed06: mov r13, rbx
    r13 = v14948;

    // 0x141c3ed25: sub rax, r8
    rax = v14436;

    // 0x141c3ed28: sub rax, rdx
    rax = v15006;

    // 0x141c3ed2f: mov rbx, r15
    rbx = v14926;

    // 0x141c3ed39: sub r10, r8
    r10 = v15039;

    // 0x141c3ed3c: sub r10, rdx
    r10 = v15047;

    // 0x141c3ed3f: sub r10, rax
    r10 = v15055;

    // 0x141c3ed56: add rdi, rsi
    rdi = v15081;

    // 0x141c3ed59: add rdi, r8
    rdi = v15089;

    // 0x141c3ed5c: add rdi, rdx
    rdi = v15097;

    // 0x141c3ed5f: add rdi, rax
    rdi = v15105;

    // 0x141c3ed6f: mov rdx, rax
    rdx = v15123;

    // 0x141c3ed7a: mov rax, qword ptr [rbp - 0x28]
    rax = v10062;

    // 0x141c3ed86: mov rax, r14
    rax = v14463;

    // 0x141c3ed8c: add rdx, r9
    rdx = v15131;

    // 0x141c3eda4: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v9089;

    // 0x141c3edab: imul rdx, rdi
    rdx = t178;

    // 0x141c3edaf: sub rdx, rax
    rdx = v15201;

    // 0x141c3edb2: mov r8, qword ptr [rbp - 0x48]
    r8 = v13123;

    // 0x141c3edb6: imul rdx, r8
    rdx = v15205;

    // 0x141c3edba: lea rsi, [rdx + rax]
    rsi = v15215;

    // 0x141c3edc2: sub rax, rdx
    rax = t179;

    // 0x141c3edc5: mov r13, qword ptr [rbp - 0x20]
    r13 = v14274;

    // 0x141c3edcd: sub rdi, rsi
    rdi = t180;

    // 0x141c3edd0: mov rcx, qword ptr [rbp - 0x30]
    rcx = v14467;

    // 0x141c3edd4: sub rcx, rsi
    rcx = t181;

    // 0x141c3edd7: lea rdx, [rsi + rax]
    rdx = v15219;

    // 0x141c3eddb: sub rdi, rax
    rdi = v15239;

    // 0x141c3edde: sub rcx, rax
    rcx = v15249;

    // 0x141c3ede1: mov rax, rdi
    rax = v15259;

    // 0x141c3ede4: mov r15, qword ptr [rbp - 0x60]
    r15 = v14408;

    // 0x141c3edec: add rdx, rax
    rdx = v15257;

    // 0x141c3edef: sub rcx, rax
    rcx = v15267;

    // 0x141c3edf2: sub rdi, rax
    rdi = v15259;

    // 0x141c3edf9: add rdx, rcx
    rdx = v15283;

    // 0x141c3edfc: mov rax, rdi
    rax = v15299;

    // 0x141c3edff: sub rax, rcx
    rax = v15319;

    // 0x141c3ee02: mov rcx, rbx
    rcx = v15026;

    // 0x141c3ee05: or rcx, r11
    rcx = v14930;

    // 0x141c3ee10: add rax, rdx
    rax = v15311;

    // 0x141c3ee20: mov r11, qword ptr [rbp - 0xb0]
    r11 = v9250;

    // 0x141c3ee27: mov eax, r11d
    rax = t182;

    // 0x141c3ee2a: and eax, r10d
    rax = t183;

    // 0x141c3ee32: mov ecx, r11d
    rcx = t184;

    // 0x141c3ee35: and ecx, ebx
    rcx = t185;

    // 0x141c3ee37: add ecx, ecx
    rcx = t186;

    // 0x141c3ee39: add ebx, r11d
    rbx = t187;

    // 0x141c3ee3c: and ebx, r10d
    rbx = t188;

    // 0x141c3ee3f: neg ecx
    rcx = t189;

    // 0x141c3ee41: lea edi, [r11 + rcx]
    rdi = t190;

    // 0x141c3ee45: add edi, 0xcebcaf
    rdi = t191;

    // 0x141c3ee4b: and edi, r10d
    rdi = t192;

    // 0x141c3ee4e: mov rdx, r11
    rdx = v15374;

    // 0x141c3ee51: shr rdx, 0x1b
    rdx = t193;

    // 0x141c3ee55: mov esi, edx
    rsi = t194;

    // 0x141c3ee57: and esi, r10d
    rsi = t195;

    // 0x141c3ee5a: mov rcx, r11
    rcx = v15374;

    // 0x141c3ee5d: shr rcx, 0x1a
    rcx = t196;

    // 0x141c3ee61: and ecx, 0x2747564
    rcx = t197;

    // 0x141c3ee6c: seta r9b
    r9 = t198;

    // 0x141c3ee72: adc edx, 0x53a3ab2
    rdx = t199;

    // 0x141c3ee78: mov eax, edx
    rax = t199;

    // 0x141c3ee7a: sub eax, ecx
    rax = t200;

    // 0x141c3ee7c: sub eax, r9d
    rax = t201;

    // 0x141c3ee7f: mov ebx, eax
    rbx = t201;

    // 0x141c3ee81: shl rax, 0x1b
    rax = t202;

    // 0x141c3ee85: or rax, rdi
    rax = t203;

    // 0x141c3ee88: and ebx, r10d
    rbx = t204;

    // 0x141c3ee8b: mov rdi, r11
    rdi = v15374;

    // 0x141c3ee8e: shr rdi, 0x36
    rdi = t205;

    // 0x141c3ee92: shr r11, 0x35
    r11 = t206;

    // 0x141c3ee96: and r11d, 0xcd
    r11 = t207;

    // 0x141c3ee9d: and edx, r10d
    rdx = t208;

    // 0x141c3eea0: or ecx, r9d
    rcx = t209;

    // 0x141c3eea3: neg ecx
    rcx = t210;

    // 0x141c3eeae: sete r10b
    r10 = t211;

    // 0x141c3eeb2: and r10d, r9d
    r10 = t212;

    // 0x141c3eeb9: seta cl
    rcx = t213;

    // 0x141c3eebc: or ecx, r10d
    rcx = t214;

    // 0x141c3eebf: add ecx, r11d
    rcx = t215;

    // 0x141c3eec4: adc di, 0
    rdi = t216;

    // 0x141c3eec8: sub edi, ecx
    rdi = t217;

    // 0x141c3eeca: add edi, 0x266
    rdi = t218;

    // 0x141c3eed0: shl rdi, 0x36
    rdi = t219;

    // 0x141c3eede: and rax, rcx
    rax = t220;

    // 0x141c3eee1: or rax, rdi
    rax = t221;

    // 0x141c3eef2: mov r11, qword ptr [rbp - 0xc8]
    r11 = v9102;

    // 0x141c3eef9: imul rsi, r11
    rsi = t222;

    // 0x141c3eefd: sub rsi, rax
    rsi = t223;

    // 0x141c3ef00: imul rsi, r8
    rsi = v15744;

    // 0x141c3ef04: lea rdx, [rsi + rax]
    rdx = t224;

    // 0x141c3ef08: imul rax, rcx
    rax = t225;

    // 0x141c3ef0c: sub rax, rsi
    rax = t226;

    // 0x141c3ef0f: mov r12, r13
    r12 = v15233;

    // 0x141c3ef20: mov r9, qword ptr [rbp - 0xf8]
    r9 = v9315;

    // 0x141c3ef27: imul rcx, r9
    rcx = t227;

    // 0x141c3ef2b: sub rcx, rdx
    rcx = t228;

    // 0x141c3ef2e: sub rcx, rax
    rcx = v15784;

    // 0x141c3ef31: mov rsi, rcx
    rsi = v15792;

    // 0x141c3ef38: mov r13, r15
    r13 = v15277;

    // 0x141c3ef45: imul rdi, r9
    rdi = t229;

    // 0x141c3ef49: sub rdi, rdx
    rdi = t230;

    // 0x141c3ef4c: sub rdi, rax
    rdi = v15814;

    // 0x141c3ef4f: sub rdi, rsi
    rdi = v15822;

    // 0x141c3ef52: mov rbx, qword ptr [rbp - 0x18]
    rbx = v14495;

    // 0x141c3ef5a: lea r9, [rdx + rax]
    r9 = v15756;

    // 0x141c3ef62: add r9, r10
    r9 = v15844;

    // 0x141c3ef65: sub rcx, r10
    rcx = v15792;

    // 0x141c3ef68: mov r10, r11
    r10 = v15738;

    // 0x141c3ef6b: sub r10, rdx
    r10 = t231;

    // 0x141c3ef6e: sub r10, rax
    r10 = v15866;

    // 0x141c3ef71: sub r10, rsi
    r10 = v15874;

    // 0x141c3ef74: sub r10, rdi
    r10 = v15882;

    // 0x141c3ef7c: add r9, rcx
    r9 = v15848;

    // 0x141c3ef7f: sub r10, rcx
    r10 = v15890;

    // 0x141c3ef87: add r10, r9
    r10 = v15902;

    // 0x141c3ef9f: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v9237;

    // 0x141c3efa6: imul rax, rdx
    rax = t232;

    // 0x141c3efb4: add rdi, rax
    rdi = t233;

    // 0x141c3efc5: mov rcx, qword ptr [rbp - 0x140]
    rcx = v9193;

    // 0x141c3eff7: sub rsi, rdx
    rsi = t234;

    // 0x141c3effa: imul rsi, r8
    rsi = v16023;

    // 0x141c3effe: sub rax, rsi
    rax = t235;

    // 0x141c3f001: add rdi, rax
    rdi = t236;

    // 0x141c3f00b: mov rax, rdx
    rax = v15945;

    // 0x141c3f00e: sub rcx, rdx
    rcx = t237;

    // 0x141c3f011: sub rcx, rdi
    rcx = v16065;

    // 0x141c3f014: sub rcx, rsi
    rcx = t238;

    // 0x141c3f017: add rax, r15
    rax = t239;

    // 0x141c3f01a: add rax, rsi
    rax = t240;

    // 0x141c3f01d: add rax, rdi
    rax = v16097;

    // 0x141c3f020: mov rdx, qword ptr [rbp - 0x10]
    rdx = v15331;

    // 0x141c3f024: mov r12, r13
    r12 = v15806;

    // 0x141c3f027: or rdx, r13
    rdx = v15806;

    // 0x141c3f02a: or rdx, rbx
    rdx = v15838;

    // 0x141c3f035: add rax, rcx
    rax = v16105;

    // 0x141c3f04b: mov r11, r14
    r11 = v14463;

    // 0x141c3f083: mov rdx, qword ptr [rbp - 0x110]
    rdx = v13909;

    // 0x141c3f08a: mov r8, qword ptr [rbp - 0x108]
    r8 = v13991;

    // 0x141c3f0b7: or r14, r13
    r14 = v16302;

    // 0x141c3f105: or r14, rdi
    r14 = v16450;

    // 0x141c3f116: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v9276;

    // 0x141c3f11d: imul rcx, rsi
    rcx = t241;

    // 0x141c3f121: sub rcx, r14
    rcx = v16470;

    // 0x141c3f124: imul rcx, qword ptr [rbp - 0x48]
    rcx = v16474;

    // 0x141c3f12d: sub rsi, r14
    rsi = v16468;

    // 0x141c3f130: lea rdx, [rcx + r14]
    rdx = v16482;

    // 0x141c3f134: sub rax, rcx
    rax = t242;

    // 0x141c3f137: sub rsi, rcx
    rsi = t243;

    // 0x141c3f13a: mov rcx, rsi
    rcx = v16508;

    // 0x141c3f13d: mov r8, qword ptr [rbp - 0x20]
    r8 = v14274;

    // 0x141c3f145: add rdx, rax
    rdx = v16498;

    // 0x141c3f148: sub rcx, rax
    rcx = v16516;

    // 0x141c3f150: add rcx, rdx
    rcx = v16524;

    // 0x141c3f168: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v9289;

    // 0x141c3f16f: sub rax, rdi
    rax = v16565;

    // 0x141c3f181: mov rax, qword ptr [rbp - 0x148]
    rax = v9748;

    // 0x141c3f188: or rax, qword ptr [rbp - 0x150]
    rax = v9670;

    // 0x141c3f192: mov rax, qword ptr [rbp - 0x130]
    rax = v11367;

    // 0x141c3f199: or rax, qword ptr [rbp - 0x138]
    rax = v11287;

    // 0x141c3f1a3: mov rsi, qword ptr [rbp - 0x118]
    rsi = v12142;

    // 0x141c3f1aa: or rsi, qword ptr [rbp - 0x120]
    rsi = v12055;

    // 0x141c3f1dd: sub rsi, rcx
    rsi = v16675;

    // 0x141c3f1e0: mov r8, rsi
    r8 = v16679;

    // 0x141c3f1e7: mov rax, qword ptr [rbp - 0xf0]
    rax = v12309;

    // 0x141c3f29c: mov r10, qword ptr [rbp - 0xb8]
    r10 = v9289;

    // 0x141c3f2a7: add rcx, r8
    rcx = v16689;

    // 0x141c3f2ad: mov rdi, rcx
    rdi = v16976;

    // 0x141c3f2b0: sub rdi, r10
    rdi = v16984;

    // 0x141c3f2b3: add rdi, rdx
    rdi = v16960;

    // 0x141c3f2b6: mov r11, qword ptr [rbp - 0x18]
    r11 = v14495;

    // 0x141c3f2be: add r8, rdi
    r8 = v17004;

    // 0x141c3f2c1: add rax, r8
    rax = v17008;

    // 0x141c3f2c4: sub rsi, r8
    rsi = v16679;

    // 0x141c3f2c7: sub rcx, rdi
    rcx = v16976;

    // 0x141c3f2cf: add rax, rsi
    rax = v17040;

    // 0x141c3f2d2: sub rcx, rsi
    rcx = v17032;

    // 0x141c3f2d5: mov r12, qword ptr [rbp - 0x50]
    r12 = v14930;

    // 0x141c3f2dd: add rcx, rax
    rcx = v17044;

    // 0x141c3f2ee: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v9315;

    // 0x141c3f2f5: imul rdx, rdi
    rdx = t244;

    // 0x141c3f303: add rsi, rdx
    rsi = t245;

    // 0x141c3f306: mov rdx, qword ptr [rbp - 0x158]
    rdx = v9302;

    // 0x141c3f30d: imul rax, rdx
    rax = t246;

    // 0x141c3f311: add rax, r9
    rax = t247;

    // 0x141c3f314: sub rax, rdi
    rax = t248;

    // 0x141c3f317: mov r10, qword ptr [rbp - 0x48]
    r10 = v13123;

    // 0x141c3f31b: imul rax, r10
    rax = v17108;

    // 0x141c3f31f: mov r8, qword ptr [rbp - 0xb0]
    r8 = v15996;

    // 0x141c3f326: sub r8, rax
    r8 = t249;

    // 0x141c3f329: add rsi, r8
    rsi = t250;

    // 0x141c3f32c: add r9, rdx
    r9 = t251;

    // 0x141c3f32f: mov r14, qword ptr [rbp - 0x20]
    r14 = v14274;

    // 0x141c3f337: sub r9, rdi
    r9 = t252;

    // 0x141c3f33a: sub r9, rsi
    r9 = v17154;

    // 0x141c3f33d: sub r9, rax
    r9 = t253;

    // 0x141c3f345: add r15, rdi
    r15 = t254;

    // 0x141c3f348: add r15, rax
    r15 = t255;

    // 0x141c3f34b: add r15, rsi
    r15 = v17190;

    // 0x141c3f34e: add r15, r9
    r15 = v17198;

    // 0x141c3f35f: sub rdi, rax
    rdi = t256;

    // 0x141c3f36c: add rdx, rdi
    rdx = t257;

    // 0x141c3f3ba: mov r9, r11
    r9 = v17002;

    // 0x141c3f3c5: imul rdi, rdx
    rdi = v17233;

    // 0x141c3f3d6: add rdi, rdx
    rdi = t258;

    // 0x141c3f3d9: mov r8, qword ptr [rbp - 0x160]
    r8 = v9328;

    // 0x141c3f3e0: mov rbx, qword ptr [rbp - 0x30]
    rbx = v14467;

    // 0x141c3f3e4: sub r8, rbx
    r8 = v17376;

    // 0x141c3f3e9: mov rsi, qword ptr [rbp - 0x88]
    rsi = v14252;

    // 0x141c3f3f7: mov r12, qword ptr [rbp - 0x168]
    r12 = v8870;

    // 0x141c3f3fe: mov r13, qword ptr [rbp - 0xa0]
    r13 = v15176;

    // 0x141c3f409: mov r11, qword ptr [rbp - 0xc0]
    r11 = v15353;

    // 0x141c3f415: mov r11, qword ptr [rbp - 0xc8]
    r11 = v15922;

    // 0x141c3f421: mov r11, qword ptr [rbp - 0xd0]
    r11 = v16146;

    // 0x141c3f42d: mov r11, qword ptr [rbp - 0xd8]
    r11 = v16544;

    // 0x141c3f45a: mov r11, qword ptr [rbp - 0x60]
    r11 = v14408;

    // 0x141c3f461: mov rsi, r8
    rsi = v17380;

    // 0x141c3f464: imul rax, r8
    rax = v17380;

    // 0x141c3f468: sub rdx, rbx
    rdx = v17360;

    // 0x141c3f46b: lea rcx, [rax + rbx]
    rcx = v17524;

    // 0x141c3f46f: sub rdx, rax
    rdx = t259;

    // 0x141c3f475: mov rax, rsi
    rax = v17546;

    // 0x141c3f478: mov r8, r9
    r8 = v17331;

    // 0x141c3f47f: add rcx, rdx
    rcx = v17536;

    // 0x141c3f482: sub rax, rdx
    rax = v17554;

    // 0x141c3f48a: add rax, rcx
    rax = v17562;

    // 0x141c3f4b4: mov rax, rcx
    rax = v17615;

    // 0x141c3f4b7: sub rax, rdx
    rax = v17617;

    // 0x141c3f4be: add rax, rdx
    rax = v17611;

    // 0x141c3f4c1: mov rsi, qword ptr [rbp - 0x80]
    rsi = v14562;

    // 0x141c3f4c5: sub rsi, rax
    rsi = v17639;

    // 0x141c3f4d9: sub rcx, rax
    rcx = v17615;

    // 0x141c3f4dc: sub rcx, rdx
    rcx = v17663;

    // 0x141c3f4df: mov rbx, qword ptr [rbp - 0x58]
    rbx = v14926;

    // 0x141c3f4e7: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v14988;

    // 0x141c3f4ee: sub rsi, rax
    rsi = v17685;

    // 0x141c3f4f1: sub rsi, rdx
    rsi = v17687;

    // 0x141c3f4f4: sub rsi, rcx
    rsi = v17695;

    // 0x141c3f4f7: mov r9, rsi
    r9 = v17703;

    // 0x141c3f507: add rax, qword ptr [rbp - 0x100]
    rax = v9076;

    // 0x141c3f50e: add rax, rdx
    rax = v17723;

    // 0x141c3f511: add rax, rcx
    rax = v17731;

    // 0x141c3f521: mov r15, qword ptr [rbp - 0x50]
    r15 = v14930;

    // 0x141c3f529: add rcx, rsi
    rcx = v17749;

    // 0x141c3f534: mov rsi, r10
    rsi = v17116;

    // 0x141c3f537: or rsi, r14
    rsi = v17782;

    // 0x141c3f54c: imul r9, rsi
    r9 = v17795;

    // 0x141c3f55a: imul rsi, rax
    rsi = v17807;

    // 0x141c3f570: sub rsi, rcx
    rsi = v17809;

    // 0x141c3f584: sub rsi, rdx
    rsi = v17821;

    // 0x141c3f58e: sub rsi, rax
    rsi = v17843;

    // 0x141c3f591: mov r8, rsi
    r8 = v17863;

    // 0x141c3f5a9: add r9, rcx
    r9 = v17887;

    // 0x141c3f5ac: add r9, rdx
    r9 = v17895;

    // 0x141c3f5af: add r9, rax
    r9 = v17903;

    // 0x141c3f5b2: add r9, rsi
    r9 = v17911;

    // 0x141c3f5cc: pop rbp
    rbp = v9049;

    // 0x1421ca541: mov rbp, rsp
    rbp = v17958;

    // 0x1421ca544: sub rsp, 0x1a8
    rsp = 0x7fff001fec88;

    // 0x1421ca54b: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1421ca553: mov r14, qword ptr [r12 + 0x198]
    r14 = v17763;

    // 0x1421ca59c: mov rcx, rdx
    rcx = v18041;

    // 0x1421ca59f: mov rdi, rdx
    rdi = v18041;

    // 0x1421ca5b2: imul rdx, rsi
    rdx = v18063;

    // 0x1421ca5c9: mov rsi, rdi
    rsi = v18051;

    // 0x1421ca5cc: mov r10, rdi
    r10 = v18051;

    // 0x1421ca60f: mov rsi, qword ptr [r12]
    rsi = v17406;

    // 0x1421ca622: mov rsi, qword ptr [r12 + 8]
    rsi = v17419;

    // 0x1421ca62e: mov rsi, qword ptr [r12 + 0x30]
    rsi = v17432;

    // 0x1421ca63a: mov rsi, qword ptr [r12 + 0x48]
    rsi = v17445;

    // 0x1421ca646: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1421ca64f: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1421ca65b: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1421ca66a: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v17458;

    // 0x1421ca679: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v17066;

    // 0x1421ca688: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v17206;

    // 0x1421ca697: mov rsi, qword ptr [r12 + 0x120]
    rsi = v17368;

    // 0x1421ca6a6: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1421ca6b5: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1421ca6c4: mov rsi, qword ptr [r12 + 0x170]
    rsi = v17582;

    // 0x1421ca6ef: mov rdi, rax
    rdi = v18395;

    // 0x1421ca6f9: add rcx, rdx
    rcx = v18414;

    // 0x1421ca71b: mov rcx, r10
    rcx = v18102;

    // 0x1421ca71e: mov r13, r10
    r13 = v18102;

    // 0x1421ca73c: mov r10, r9
    r10 = v17980;

    // 0x1421ca73f: add rax, rdx
    rax = v18491;

    // 0x1421ca756: or rax, rsi
    rax = v18432;

    // 0x1421ca763: mov rdi, rax
    rdi = v18522;

    // 0x1421ca766: xor rdi, rsi
    rdi = v18529;

    // 0x1421ca76d: mov rcx, rdi
    rcx = v18540;

    // 0x1421ca774: mov rdx, rdi
    rdx = v18540;

    // 0x1421ca78b: mov r9, rax
    r9 = v18522;

    // 0x1421ca78e: xor r9, r8
    r9 = v18576;

    // 0x1421ca795: mov rcx, r9
    rcx = v18587;

    // 0x1421ca79c: mov rdi, r9
    rdi = v18587;

    // 0x1421ca7be: mov r8, rax
    r8 = v18522;

    // 0x1421ca7c1: xor r8, rsi
    r8 = v18638;

    // 0x1421ca7c8: mov rcx, r8
    rcx = v18649;

    // 0x1421ca7cf: mov r9, r8
    r9 = v18649;

    // 0x1421ca815: mov r9, r10
    r9 = v18499;

    // 0x1421ca82a: or r8, rcx
    r8 = v18680;

    // 0x1421ca83a: xor rax, r8
    rax = v18772;

    // 0x1421ca841: mov rcx, rax
    rcx = v18781;

    // 0x1421ca848: mov r10, rax
    r10 = v18781;

    // 0x1421ca87b: imul rax, rcx
    rax = v18849;

    // 0x1421ca87f: mov r12, rcx
    r12 = v18842;

    // 0x1421ca88f: mov r13, r9
    r13 = v18736;

    // 0x1421ca89e: add rsi, rdi
    rsi = v18916;

    // 0x1421ca8b9: mov rdi, rax
    rdi = v18938;

    // 0x1421ca8bc: xor rdi, rdx
    rdi = v18940;

    // 0x1421ca8c3: mov rcx, rdi
    rcx = v18951;

    // 0x1421ca8ca: mov rsi, rdi
    rsi = v18951;

    // 0x1421ca8e5: mov r8, rax
    r8 = v18938;

    // 0x1421ca8e8: xor r8, rdi
    r8 = v18991;

    // 0x1421ca8ef: mov rcx, r8
    rcx = v19002;

    // 0x1421ca8f6: mov rdx, r8
    rdx = v19002;

    // 0x1421ca914: mov r8, rax
    r8 = v18938;

    // 0x1421ca917: xor r8, rdi
    r8 = v19049;

    // 0x1421ca91e: mov rcx, r8
    rcx = v19060;

    // 0x1421ca925: mov rbx, r8
    rbx = v19060;

    // 0x1421ca96f: or r10, rcx
    r10 = v19091;

    // 0x1421ca97f: xor rax, r8
    rax = v19160;

    // 0x1421ca986: mov rcx, rax
    rcx = v19169;

    // 0x1421ca98d: mov r15, rax
    r15 = v19169;

    // 0x1421ca9c2: imul rcx, rdx
    rcx = v19250;

    // 0x1421ca9d8: add rsi, rdi
    rsi = v19280;

    // 0x1421ca9f3: mov r8, rax
    r8 = v19302;

    // 0x1421ca9f6: xor r8, rdi
    r8 = v19304;

    // 0x1421ca9fd: mov rcx, r8
    rcx = v19315;

    // 0x1421caa04: mov rsi, r8
    rsi = v19315;

    // 0x1421caa1f: mov r8, rax
    r8 = v19302;

    // 0x1421caa22: xor r8, rdi
    r8 = v19355;

    // 0x1421caa29: mov rcx, r8
    rcx = v19366;

    // 0x1421caa30: mov rbx, r8
    rbx = v19366;

    // 0x1421caa5b: mov rbx, rax
    rbx = v19302;

    // 0x1421caa5e: xor rbx, rdi
    rbx = v19422;

    // 0x1421caa65: mov rcx, rbx
    rcx = v19433;

    // 0x1421caa6c: mov r15, rbx
    r15 = v19433;

    // 0x1421caa97: mov r11, qword ptr [rbp - 0x40]
    r11 = v17982;

    // 0x1421caaad: or r12, r8
    r12 = v19415;

    // 0x1421caabd: xor rax, r8
    rax = v19526;

    // 0x1421caac4: mov rcx, rax
    rcx = v19535;

    // 0x1421caacb: mov rdx, rax
    rdx = v19535;

    // 0x1421caafc: mov rax, qword ptr [rbp - 0x28]
    rax = v18842;

    // 0x1421cab02: mov rdx, qword ptr [rbp - 0x20]
    rdx = v18738;

    // 0x1421cab09: imul rax, rdx
    rax = v19627;

    // 0x1421cab1b: mov r15, qword ptr [rbp - 0x18]
    r15 = v18395;

    // 0x1421cab23: add r13, rdi
    r13 = v19663;

    // 0x1421cab40: or r14, r10
    r14 = v19151;

    // 0x1421cab46: or rcx, r12
    rcx = v19517;

    // 0x1421cab66: mov r8, r13
    r8 = v19722;

    // 0x1421cab69: xor r8, rdi
    r8 = v19726;

    // 0x1421cab70: mov rcx, r8
    rcx = v19737;

    // 0x1421cab77: mov rsi, r8
    rsi = v19737;

    // 0x1421cab92: mov r8, r13
    r8 = v19722;

    // 0x1421cab95: xor r8, rdi
    r8 = v19777;

    // 0x1421cab9c: mov rcx, r8
    rcx = v19788;

    // 0x1421caba3: mov r9, r8
    r9 = v19788;

    // 0x1421cabdc: mov rbx, r13
    rbx = v19722;

    // 0x1421cabdf: xor rbx, r9
    rbx = v19867;

    // 0x1421cabe6: mov rcx, rbx
    rcx = v19878;

    // 0x1421cabed: mov r8, rbx
    r8 = v19878;

    // 0x1421cac0b: xor r13, r9
    r13 = v19925;

    // 0x1421cac12: mov rcx, r13
    rcx = v19934;

    // 0x1421cac19: mov rbx, r13
    rbx = v19934;

    // 0x1421cac55: or rdi, rcx
    rdi = v19965;

    // 0x1421cac5a: or rdi, rsi
    rdi = v20003;

    // 0x1421cac6b: mov r10, qword ptr [rbp - 0x20]
    r10 = v18738;

    // 0x1421cac73: imul rcx, r11
    rcx = v20062;

    // 0x1421cac77: mov r13, qword ptr [rbp - 0x30]
    r13 = v18102;

    // 0x1421cac8c: add rax, rdx
    rax = v20094;

    // 0x1421caca7: mov rdi, rax
    rdi = v20116;

    // 0x1421cacaa: xor rdi, rsi
    rdi = v20118;

    // 0x1421cacb1: mov rcx, rdi
    rcx = v20129;

    // 0x1421cacb8: mov rdx, rdi
    rdx = v20129;

    // 0x1421cacd3: mov r8, rax
    r8 = v20116;

    // 0x1421cacd6: xor r8, rdi
    r8 = v20169;

    // 0x1421cacdd: mov rcx, r8
    rcx = v20180;

    // 0x1421cace4: mov rsi, r8
    rsi = v20180;

    // 0x1421cad02: mov r8, rax
    r8 = v20116;

    // 0x1421cad05: xor r8, rdi
    r8 = v20227;

    // 0x1421cad0c: mov rcx, r8
    rcx = v20238;

    // 0x1421cad13: mov r9, r8
    r9 = v20238;

    // 0x1421cad5e: or r8, rcx
    r8 = v20269;

    // 0x1421cad6e: xor rax, r8
    rax = v20338;

    // 0x1421cad75: mov rcx, rax
    rcx = v20347;

    // 0x1421cad7c: mov r9, rax
    r9 = v20347;

    // 0x1421cadb1: imul rax, rcx
    rax = v20429;

    // 0x1421cadbb: mov r15, qword ptr [rbp - 0x10]
    r15 = v18736;

    // 0x1421cadc5: mov r12, qword ptr [rbp - 0x18]
    r12 = v18395;

    // 0x1421cadcd: add rdi, rsi
    rdi = v20461;

    // 0x1421cade9: mov rsi, r8
    rsi = v20485;

    // 0x1421cadec: xor rsi, rax
    rsi = v20487;

    // 0x1421cadf3: mov rcx, rsi
    rcx = v20498;

    // 0x1421cadfa: mov rdx, rsi
    rdx = v20498;

    // 0x1421cae15: mov r9, r8
    r9 = v20485;

    // 0x1421cae18: xor r9, rsi
    r9 = v20538;

    // 0x1421cae1f: mov rcx, r9
    rcx = v20549;

    // 0x1421cae26: mov rax, r9
    rax = v20549;

    // 0x1421cae44: mov r9, r8
    r9 = v20485;

    // 0x1421cae47: xor r9, rsi
    r9 = v20596;

    // 0x1421cae4e: mov rcx, r9
    rcx = v20607;

    // 0x1421cae55: mov rbx, r9
    rbx = v20607;

    // 0x1421cae8d: mov r10, qword ptr [rbp - 0x40]
    r10 = v17982;

    // 0x1421caea3: or r9, rcx
    r9 = v20638;

    // 0x1421caeb3: xor r8, r9
    r8 = v20709;

    // 0x1421caeba: mov rcx, r8
    rcx = v20718;

    // 0x1421caec1: mov rdi, r8
    rdi = v20718;

    // 0x1421caef2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v18738;

    // 0x1421caef9: imul r11, rcx
    r11 = v20807;

    // 0x1421caf0d: mov r13, r12
    r13 = v20469;

    // 0x1421caf10: add rsi, rax
    rsi = v20843;

    // 0x1421caf20: mov r10, qword ptr [rbp - 0xd8]
    r10 = v18271;

    // 0x1421caf40: mov rdx, qword ptr [rbp - 0x90]
    rdx = v20003;

    // 0x1421caf47: or rdx, qword ptr [rbp - 0x98]
    rdx = v19965;

    // 0x1421caf78: mov rdi, r8
    rdi = v20914;

    // 0x1421caf7b: xor rdi, rdx
    rdi = v20934;

    // 0x1421caf82: mov rcx, rdi
    rcx = v20945;

    // 0x1421caf89: mov rsi, rdi
    rsi = v20945;

    // 0x1421cafa0: mov rbx, r8
    rbx = v20914;

    // 0x1421cafa3: xor rbx, rdi
    rbx = v20981;

    // 0x1421cafaa: mov rcx, rbx
    rcx = v20992;

    // 0x1421cafb1: mov r11, rbx
    r11 = v20992;

    // 0x1421cafd3: mov rdi, r8
    rdi = v20914;

    // 0x1421cafd6: xor rdi, rdx
    rdi = v21043;

    // 0x1421cafdd: mov rcx, rdi
    rcx = v21054;

    // 0x1421cafe4: mov rbx, rdi
    rbx = v21054;

    // 0x1421cb012: or rdx, rcx
    rdx = v21085;

    // 0x1421cb01f: xor r8, rdi
    r8 = v21126;

    // 0x1421cb026: mov rcx, r8
    rcx = v21135;

    // 0x1421cb02d: mov r11, r8
    r11 = v21135;

    // 0x1421cb04e: or rcx, rdx
    rcx = v21119;

    // 0x1421cb066: imul rcx, rdx
    rcx = v21223;

    // 0x1421cb06a: mov r11, rdx
    r11 = v21216;

    // 0x1421cb074: mov rdx, rdi
    rdx = v21231;

    // 0x1421cb086: mov r8, r13
    r8 = v20855;

    // 0x1421cb08d: add r15, rax
    r15 = v21267;

    // 0x1421cb0a1: mov r13, qword ptr [rbp - 0x40]
    r13 = v17982;

    // 0x1421cb0bf: imul r14, r11
    r14 = v21321;

    // 0x1421cb0c6: mov r9, r14
    r9 = v21348;

    // 0x1421cb0d0: mov r14, r10
    r14 = v20874;

    // 0x1421cb0d6: add rcx, rax
    rcx = v21376;

    // 0x1421cb0ea: mov rsi, qword ptr [rbp - 0x20]
    rsi = v18738;

    // 0x1421cb0ee: mov rax, rsi
    rax = v21412;

    // 0x1421cb101: mov r15, qword ptr [rbp - 0x10]
    r15 = v18736;

    // 0x1421cb105: sub r15, rdi
    r15 = 0x378;

    // 0x1421cb108: mov rbx, rdi
    rbx = v21231;

    // 0x1421cb11b: imul rdx, r11
    rdx = v21426;

    // 0x1421cb132: mov r11, rsi
    r11 = v21485;

    // 0x1421cb13f: mov r10, qword ptr [rbp - 0xc0]
    r10 = v18297;

    // 0x1421cb146: mov r9, r10
    r9 = v21497;

    // 0x1421cb149: xor r9, rdx
    r9 = v21495;

    // 0x1421cb150: mov rcx, r9
    rcx = v21508;

    // 0x1421cb157: mov rsi, r9
    rsi = v21508;

    // 0x1421cb17f: mov r11, r10
    r11 = v21497;

    // 0x1421cb182: xor r11, r9
    r11 = v21558;

    // 0x1421cb189: mov rcx, r11
    rcx = v21569;

    // 0x1421cb190: mov r12, r11
    r12 = v21569;

    // 0x1421cb19d: imul r12, r9
    r12 = 0x239962647439c7f6;

    // 0x1421cb1a1: imul rax, qword ptr [rbp - 0x50]
    rax = v21468;

    // 0x1421cb1d6: mov r11, r10
    r11 = v21497;

    // 0x1421cb1d9: xor r11, rsi
    r11 = v21668;

    // 0x1421cb1e0: mov rcx, r11
    rcx = v21679;

    // 0x1421cb1e7: mov rbx, r11
    rbx = v21679;

    // 0x1421cb216: or rcx, r9
    rcx = v21648;

    // 0x1421cb227: mov r11, r10
    r11 = v21497;

    // 0x1421cb22a: xor r11, r9
    r11 = v21771;

    // 0x1421cb231: mov rcx, r11
    rcx = v21782;

    // 0x1421cb238: mov rbx, r11
    rbx = v21782;

    // 0x1421cb276: imul r8, rcx
    r8 = v21539;

    // 0x1421cb28d: mov rdi, rax
    rdi = v21911;

    // 0x1421cb2ca: mov rdx, qword ptr [rbp - 0x38]
    rdx = v18193;

    // 0x1421cb2d2: add rcx, rsi
    rcx = v21967;

    // 0x1421cb301: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v18336;

    // 0x1421cb308: imul rcx, rdx
    rcx = t260;

    // 0x1421cb30c: mov rax, rcx
    rax = v22036;

    // 0x1421cb30f: shr rax, 0x3e
    rax = t261;

    // 0x1421cb31d: mov r9, rcx
    r9 = v22036;

    // 0x1421cb320: shr r9, 0x1f
    r9 = t262;

    // 0x1421cb324: add ecx, esi
    rcx = t263;

    // 0x1421cb32d: and ecx, ebx
    rcx = t264;

    // 0x1421cb333: seta dil
    rdi = t265;

    // 0x1421cb337: add r9d, edi
    r9 = t266;

    // 0x1421cb33a: lea esi, [r9 + r8]
    rsi = t266;

    // 0x1421cb33e: and ebx, esi
    rbx = t267;

    // 0x1421cb343: seta bl
    rbx = t268;

    // 0x1421cb34d: sete r8b
    r8 = t269;

    // 0x1421cb351: and dil, r8b
    rdi = t270;

    // 0x1421cb354: or dil, bl
    rdi = t271;

    // 0x1421cb357: add dil, al
    rdi = t272;

    // 0x1421cb35f: setne r8b
    r8 = t273;

    // 0x1421cb363: lea eax, [r8 + rsi]
    rax = t274;

    // 0x1421cb36c: setne bl
    rbx = t275;

    // 0x1421cb36f: sete r9b
    r9 = t276;

    // 0x1421cb38a: add rax, rdx
    rax = t277;

    // 0x1421cb38d: add rax, r11
    rax = t278;

    // 0x1421cb390: shl rsi, 0x1f
    rsi = t279;

    // 0x1421cb394: or rcx, rsi
    rcx = t280;

    // 0x1421cb3a1: and rsi, rcx
    rsi = t281;

    // 0x1421cb3a4: and r8b, r9b
    r8 = t282;

    // 0x1421cb3a7: or r8b, bl
    r8 = t283;

    // 0x1421cb3aa: add r8b, dil
    r8 = t284;

    // 0x1421cb3ad: movzx ecx, dil
    rcx = t285;

    // 0x1421cb3b1: shl rcx, 0x3e
    rcx = t286;

    // 0x1421cb3b5: or rsi, rcx
    rsi = t287;

    // 0x1421cb3b8: dec r8b
    r8 = t288;

    // 0x1421cb3bb: and r8b, 2
    r8 = t289;

    // 0x1421cb3bf: shr r8b, 1
    r8 = t290;

    // 0x1421cb3c2: shr rax, 0x3f
    rax = t291;

    // 0x1421cb3c6: mov ebx, eax
    rbx = t292;

    // 0x1421cb3c8: and bl, r8b
    rbx = t293;

    // 0x1421cb3d5: mov r11, rsi
    r11 = v22285;

    // 0x1421cb3d8: xor r11, rdi
    r11 = t294;

    // 0x1421cb3db: imul r11, rdi
    r11 = t295;

    // 0x1421cb3df: mov rcx, r11
    rcx = v22341;

    // 0x1421cb3e2: shr rcx, 0x3c
    rcx = t296;

    // 0x1421cb3e6: mov r9, r11
    r9 = v22341;

    // 0x1421cb3e9: shr r9, 0x20
    r9 = t297;

    // 0x1421cb3ed: shr r9, cl
    r9 = t298;

    // 0x1421cb3f0: xor bl, r8b
    rbx = t299;

    // 0x1421cb3f3: xor r9, r11
    r9 = t300;

    // 0x1421cb3f6: imul r9, rdi
    r9 = t301;

    // 0x1421cb404: mov r11, rsi
    r11 = v22285;

    // 0x1421cb407: xor r11, r8
    r11 = t302;

    // 0x1421cb40a: imul r11, r8
    r11 = t303;

    // 0x1421cb40e: mov rcx, r11
    rcx = v22399;

    // 0x1421cb411: shr rcx, 0x3c
    rcx = t304;

    // 0x1421cb415: mov rdi, r11
    rdi = v22399;

    // 0x1421cb418: shr rdi, 0x20
    rdi = t305;

    // 0x1421cb41c: shr rdi, cl
    rdi = t306;

    // 0x1421cb41f: xor rdi, r11
    rdi = t307;

    // 0x1421cb422: imul rdi, r8
    rdi = t308;

    // 0x1421cb426: xor r9, rdi
    r9 = t309;

    // 0x1421cb433: xor r8, r9
    r8 = t310;

    // 0x1421cb440: mov r11, rsi
    r11 = v22285;

    // 0x1421cb443: xor r11, r9
    r11 = t311;

    // 0x1421cb446: imul r11, r9
    r11 = t312;

    // 0x1421cb44a: mov rcx, r11
    rcx = v22466;

    // 0x1421cb44d: shr rcx, 0x3c
    rcx = t313;

    // 0x1421cb451: mov r14, r11
    r14 = v22466;

    // 0x1421cb454: shr r14, 0x20
    r14 = t314;

    // 0x1421cb458: shr r14, cl
    r14 = t315;

    // 0x1421cb45b: xor r14, r11
    r14 = t316;

    // 0x1421cb45e: imul r14, r9
    r14 = t317;

    // 0x1421cb462: xor r14, rdi
    r14 = t318;

    // 0x1421cb46f: xor r9, r14
    r9 = t319;

    // 0x1421cb47c: xor rsi, r11
    rsi = t320;

    // 0x1421cb47f: imul rsi, r11
    rsi = t321;

    // 0x1421cb483: mov rcx, rsi
    rcx = v22531;

    // 0x1421cb486: shr rcx, 0x3c
    rcx = t322;

    // 0x1421cb48a: mov r14, rsi
    r14 = v22531;

    // 0x1421cb48d: shr r14, 0x20
    r14 = t323;

    // 0x1421cb491: shr r14, cl
    r14 = t324;

    // 0x1421cb494: or r9, r8
    r9 = t325;

    // 0x1421cb497: xor r14, rsi
    r14 = t326;

    // 0x1421cb49a: imul r14, r11
    r14 = t327;

    // 0x1421cb49e: xor r14, rdi
    r14 = t328;

    // 0x1421cb4ab: xor rcx, r14
    rcx = t329;

    // 0x1421cb4ae: or rcx, r9
    rcx = t330;

    // 0x1421cb4b1: setne dil
    rdi = t331;

    // 0x1421cb4bf: mov r10, qword ptr [rbp - 0x60]
    r10 = v18432;

    // 0x1421cb4c3: mov r9, r10
    r9 = v22605;

    // 0x1421cb4c6: xor r9, r8
    r9 = v22603;

    // 0x1421cb4cd: mov rcx, r9
    rcx = v22616;

    // 0x1421cb4d4: mov rsi, r9
    rsi = v22616;

    // 0x1421cb4e1: imul rsi, r8
    rsi = 0xc393bbbb8e409147;

    // 0x1421cb4ef: mov r9, r10
    r9 = v22605;

    // 0x1421cb4f2: xor r9, r8
    r9 = v22656;

    // 0x1421cb4f9: mov rcx, r9
    rcx = v22667;

    // 0x1421cb500: mov r11, r9
    r11 = v22667;

    // 0x1421cb521: mov r14, rcx
    r14 = v22716;

    // 0x1421cb535: mov r9, r10
    r9 = v22605;

    // 0x1421cb538: xor r9, r8
    r9 = v22736;

    // 0x1421cb53f: mov rcx, r9
    rcx = v22747;

    // 0x1421cb546: mov r11, r9
    r11 = v22747;

    // 0x1421cb567: mov r11, rcx
    r11 = v22796;

    // 0x1421cb571: not bl
    rbx = t332;

    // 0x1421cb573: and dil, bl
    rdi = t333;

    // 0x1421cb576: and al, dil
    rax = t334;

    // 0x1421cb57c: movzx ecx, al
    rcx = t335;

    // 0x1421cb58d: mov rdx, rcx
    rdx = v22841;

    // 0x1421cb590: imul rdx, rax
    rdx = t336;

    // 0x1421cb5a4: mov rax, qword ptr [rbp - 0x50]
    rax = v18026;

    // 0x1421cb5c3: imul r8, rcx
    r8 = t337;

    // 0x1421cb5d1: add rdx, r8
    rdx = t338;

    // 0x1421cb5d4: imul rdx, r9
    rdx = v22926;

    // 0x1421cb5dc: mov rcx, r14
    rcx = v22723;

    // 0x1421cb5ef: mov r11, r10
    r11 = v22605;

    // 0x1421cb5f2: xor r11, r9
    r11 = v22960;

    // 0x1421cb5f9: mov rcx, r11
    rcx = v22971;

    // 0x1421cb600: mov r14, r11
    r14 = v22971;

    // 0x1421cb617: xor r14, rsi
    r14 = 0x17ad24080c105866;

    // 0x1421cb633: mov rbx, rcx
    rbx = v23054;

    // 0x1421cb636: movabs r11, 0x5ab8b6d625456ee3
    r11 = 0x5ab8b6d625456ee3;

    // 0x1421cb640: mov rdi, r10
    rdi = v22605;

    // 0x1421cb643: xor rdi, r11
    rdi = v23058;

    // 0x1421cb646: imul rdi, r11
    rdi = 0x117d4c669465dd49;

    // 0x1421cb64a: mov rcx, rdi
    rcx = v23069;

    // 0x1421cb651: mov r10, rdi
    r10 = v23069;

    // 0x1421cb65f: and ebx, ecx
    rbx = 0x0;

    // 0x1421cb66c: xor r10, rsi
    r10 = 0x51a771dbc1ce7869;

    // 0x1421cb676: mov rcx, qword ptr [rbp - 0x28]
    rcx = v21229;

    // 0x1421cb67a: and ecx, eax
    rcx = 0x1;

    // 0x1421cb680: sub r8, rdx
    r8 = t339;

    // 0x1421cb690: add r9, r8
    r9 = t340;

    // 0x1421cb693: imul r9, rbx
    r9 = 0x0;

    // 0x1421cb697: sub r8, r9
    r8 = v23167;

    // 0x14048c6e0: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xc6;
    *(uint64_t*)0x7fff001fee38 = 0x14048c6e5;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t341;
    *(uint8_t*)0x7fff001fee4e = t342;
    *(uint8_t*)0x7fff001fee4d = t343;
    *(uint8_t*)0x7fff001fee4c = t344;
    *(uint8_t*)0x7fff001fee4b = t345;
    *(uint8_t*)0x7fff001fee4a = t346;
    *(uint8_t*)0x7fff001fee49 = t347;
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
    *(uint8_t*)0x7fff001fee77 = t348;
    *(uint8_t*)0x7fff001fee76 = t349;
    *(uint8_t*)0x7fff001fee75 = t350;
    *(uint8_t*)0x7fff001fee74 = t351;
    *(uint8_t*)0x7fff001fee73 = t352;
    *(uint8_t*)0x7fff001fee72 = t353;
    *(uint8_t*)0x7fff001fee71 = t354;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t355;
    *(uint8_t*)0x7fff001fee96 = t356;
    *(uint8_t*)0x7fff001fee95 = t357;
    *(uint8_t*)0x7fff001fee94 = t358;
    *(uint8_t*)0x7fff001fee93 = t359;
    *(uint8_t*)0x7fff001fee92 = t360;
    *(uint8_t*)0x7fff001fee91 = t361;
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
    *(uint8_t*)0x7fff001feecf = t362;
    *(uint8_t*)0x7fff001feece = t363;
    *(uint8_t*)0x7fff001feecd = t364;
    *(uint8_t*)0x7fff001feecc = t365;
    *(uint8_t*)0x7fff001feecb = t366;
    *(uint8_t*)0x7fff001feeca = t367;
    *(uint8_t*)0x7fff001feec9 = t368;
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
    *(uint8_t*)0x7fff001fee27 = t369;
    *(uint8_t*)0x7fff001fee26 = t370;
    *(uint8_t*)0x7fff001fee25 = t371;
    *(uint8_t*)0x7fff001fee24 = t372;
    *(uint8_t*)0x7fff001fee23 = t373;
    *(uint8_t*)0x7fff001fee22 = t374;
    *(uint8_t*)0x7fff001fee21 = t375;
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
    *(uint8_t*)0x7fff001fef2f = t376;
    *(uint8_t*)0x7fff001fef2e = t377;
    *(uint8_t*)0x7fff001fef2d = t378;
    *(uint8_t*)0x7fff001fef2c = t379;
    *(uint8_t*)0x7fff001fef2b = t380;
    *(uint8_t*)0x7fff001fef2a = t381;
    *(uint8_t*)0x7fff001fef29 = t382;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t383;
    *(uint8_t*)0x7fff001fef3e = t384;
    *(uint8_t*)0x7fff001fef3d = t385;
    *(uint8_t*)0x7fff001fef3c = t386;
    *(uint8_t*)0x7fff001fef3b = t387;
    *(uint8_t*)0x7fff001fef3a = t388;
    *(uint8_t*)0x7fff001fef39 = t389;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t390;
    *(uint8_t*)0x7fff001fef46 = t391;
    *(uint8_t*)0x7fff001fef45 = t392;
    *(uint8_t*)0x7fff001fef44 = t393;
    *(uint8_t*)0x7fff001fef43 = t394;
    *(uint8_t*)0x7fff001fef42 = t395;
    *(uint8_t*)0x7fff001fef41 = t396;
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
    *(uint8_t*)0x7fff001fef67 = t397;
    *(uint8_t*)0x7fff001fef66 = t398;
    *(uint8_t*)0x7fff001fef65 = t399;
    *(uint8_t*)0x7fff001fef64 = t400;
    *(uint8_t*)0x7fff001fef63 = t401;
    *(uint8_t*)0x7fff001fef62 = t402;
    *(uint8_t*)0x7fff001fef61 = t403;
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
    *(uint8_t*)0x7fff001fef97 = t404;
    *(uint8_t*)0x7fff001fef96 = t405;
    *(uint8_t*)0x7fff001fef95 = t406;
    *(uint8_t*)0x7fff001fef94 = t407;
    *(uint8_t*)0x7fff001fef93 = t408;
    *(uint8_t*)0x7fff001fef92 = t409;
    *(uint8_t*)0x7fff001fef91 = t410;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t411;
    *(uint8_t*)0x7fff001fef9e = t412;
    *(uint8_t*)0x7fff001fef9d = t413;
    *(uint8_t*)0x7fff001fef9c = t414;
    *(uint8_t*)0x7fff001fef9b = t415;
    *(uint8_t*)0x7fff001fef9a = t416;
    *(uint8_t*)0x7fff001fef99 = t417;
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
    *(uint8_t*)0x7fff001fefb7 = t418;
    *(uint8_t*)0x7fff001fefb6 = t419;
    *(uint8_t*)0x7fff001fefb5 = t420;
    *(uint8_t*)0x7fff001fefb4 = t421;
    *(uint8_t*)0x7fff001fefb3 = t422;
    *(uint8_t*)0x7fff001fefb2 = t423;
    *(uint8_t*)0x7fff001fefb1 = t424;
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

    // 0x14048c6ef: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140179146: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140179157: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f8c4f4: push rbp
    *(uint8_t*)0x7fff001fee37 = t397;
    *(uint8_t*)0x7fff001fee36 = t398;
    *(uint8_t*)0x7fff001fee35 = t399;
    *(uint8_t*)0x7fff001fee34 = t400;
    *(uint8_t*)0x7fff001fee33 = t401;
    *(uint8_t*)0x7fff001fee32 = t402;
    *(uint8_t*)0x7fff001fee31 = t403;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f8c507: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v2792;

    // 0x140f8c528: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x140f8c531: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v2805;

    // 0x140f8c5bd: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2848;

    // 0x140f8c5e5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3025;

    // 0x140f8c600: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2959;

    // 0x140f8c652: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8c663: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3184;

    // 0x140f8c677: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb0cc5110119c976a;

    // 0x140f8c67d: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3223;

    // 0x140f8c689: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t425;
    *(uint8_t*)0x7fff001fed16 = t426;
    *(uint8_t*)0x7fff001fed15 = t427;
    *(uint8_t*)0x7fff001fed14 = t428;
    *(uint8_t*)0x7fff001fed13 = t429;
    *(uint8_t*)0x7fff001fed12 = t430;
    *(uint8_t*)0x7fff001fed11 = t431;
    *(uint64_t*)0x7fff001fed10 = v3236;

    // 0x140f8c6a3: mov ecx, eax
    *(bytes<0>*)<sym> = t432;

    // 0x140f8c6a5: and ecx, edx
    *(bytes<0>*)<sym> = t433;

    // 0x140f8c6ac: add ecx, ecx
    *(bytes<0>*)<sym> = t434;

    // 0x140f8c6b3: mov esi, eax
    *(bytes<0>*)<sym> = t432;

    // 0x140f8c6b5: and esi, edx
    *(bytes<0>*)<sym> = t435;

    // 0x140f8c6b7: lea r9d, [rcx + rsi*2]
    *(bytes<0>*)<sym> = t436;

    // 0x140f8c6c2: mov esi, ecx
    *(bytes<0>*)<sym> = t437;

    // 0x140f8c6c4: and ecx, edx
    *(bytes<0>*)<sym> = t438;

    // 0x140f8c6c6: and esi, edi
    *(bytes<0>*)<sym> = t439;

    // 0x140f8c6cc: lea r8d, [rsi + rcx*2]
    *(bytes<0>*)<sym> = t440;

    // 0x140f8c6da: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t441;
    *(uint8_t*)0x7fff001fede6 = t442;
    *(uint8_t*)0x7fff001fede5 = t443;
    *(uint8_t*)0x7fff001fede4 = t444;
    *(uint8_t*)0x7fff001fede3 = t445;
    *(uint8_t*)0x7fff001fede2 = t446;
    *(uint8_t*)0x7fff001fede1 = t447;
    *(uint64_t*)0x7fff001fede0 = v3343;

    // 0x140f8c6e3: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t448;
    *(uint8_t*)0x7fff001fee0e = t449;
    *(uint8_t*)0x7fff001fee0d = t450;
    *(uint8_t*)0x7fff001fee0c = t451;
    *(uint8_t*)0x7fff001fee0b = t452;
    *(uint8_t*)0x7fff001fee0a = t453;
    *(uint8_t*)0x7fff001fee09 = t454;
    *(uint64_t*)0x7fff001fee08 = v3361;

    // 0x140f8c6ee: shr r8d, 1
    *(bytes<0>*)<sym> = t455;

    // 0x140f8c6f1: add r8d, ecx
    *(bytes<0>*)<sym> = t456;

    // 0x140f8c712: cmp rcx, rdi
    *(bytes<0>*)<sym> = t457;

    // 0x140f8c715: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t458;
    *(uint8_t*)0x7fff001fedce = t459;
    *(uint8_t*)0x7fff001fedcd = t460;
    *(uint8_t*)0x7fff001fedcc = t461;
    *(uint8_t*)0x7fff001fedcb = t462;
    *(uint8_t*)0x7fff001fedca = t463;
    *(uint8_t*)0x7fff001fedc9 = t464;
    *(uint64_t*)0x7fff001fedc8 = v3413;

    // 0x140f8c721: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3441;

    // 0x140f8c725: lea esi, [r8 + rcx]
    *(bytes<0>*)<sym> = t465;

    // 0x140f8c748: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v3483;

    // 0x140f8c752: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t466;
    *(uint8_t*)0x7fff001fed2e = t467;
    *(uint8_t*)0x7fff001fed2d = t468;
    *(uint8_t*)0x7fff001fed2c = t469;
    *(uint8_t*)0x7fff001fed2b = t470;
    *(uint8_t*)0x7fff001fed2a = t471;
    *(uint8_t*)0x7fff001fed29 = t472;
    *(uint64_t*)0x7fff001fed28 = v3251;

    // 0x140f8c770: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = t473;
    *(uint8_t*)0x7fff001fed1e = t474;
    *(uint8_t*)0x7fff001fed1d = t475;
    *(uint8_t*)0x7fff001fed1c = t476;
    *(uint8_t*)0x7fff001fed1b = t477;
    *(uint8_t*)0x7fff001fed1a = t478;
    *(uint8_t*)0x7fff001fed19 = t479;
    *(uint64_t*)0x7fff001fed18 = v3545;

    // 0x140f8c77a: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8c780: cmp rcx, 1
    *(bytes<0>*)<sym> = t480;

    // 0x140f8c784: adc edx, -1
    *(bytes<0>*)<sym> = t481;

    // 0x140f8c787: sub edx, r15d
    *(bytes<0>*)<sym> = t482;

    // 0x140f8c809: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t483;
    *(uint8_t*)0x7fff001fed6e = t484;
    *(uint8_t*)0x7fff001fed6d = t485;
    *(uint8_t*)0x7fff001fed6c = t486;
    *(uint8_t*)0x7fff001fed6b = t487;
    *(uint8_t*)0x7fff001fed6a = t488;
    *(uint8_t*)0x7fff001fed69 = t489;
    *(uint64_t*)0x7fff001fed68 = v3619;

    // 0x140f8c832: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t490;
    *(uint8_t*)0x7fff001fed66 = t491;
    *(uint8_t*)0x7fff001fed65 = t492;
    *(uint8_t*)0x7fff001fed64 = t493;
    *(uint8_t*)0x7fff001fed63 = t494;
    *(uint8_t*)0x7fff001fed62 = t495;
    *(uint8_t*)0x7fff001fed61 = t496;
    *(uint64_t*)0x7fff001fed60 = v3735;

    // 0x140f8c886: cmp r15, rax
    *(bytes<0>*)<sym> = t497;

    // 0x140f8c891: and eax, r9d
    *(bytes<0>*)<sym> = t498;

    // 0x140f8c894: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t499;
    *(uint8_t*)0x7fff001fedf6 = t500;
    *(uint8_t*)0x7fff001fedf5 = t501;
    *(uint8_t*)0x7fff001fedf4 = t502;
    *(uint8_t*)0x7fff001fedf3 = t503;
    *(uint8_t*)0x7fff001fedf2 = t504;
    *(uint8_t*)0x7fff001fedf1 = t505;
    *(uint64_t*)0x7fff001fedf0 = v3922;

    // 0x140f8c8bd: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x140f8c8c6: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t506;
    *(uint8_t*)0x7fff001fed5e = t507;
    *(uint8_t*)0x7fff001fed5d = t508;
    *(uint8_t*)0x7fff001fed5c = t509;
    *(uint8_t*)0x7fff001fed5b = t510;
    *(uint8_t*)0x7fff001fed5a = t511;
    *(uint8_t*)0x7fff001fed59 = t512;
    *(uint64_t*)0x7fff001fed58 = v4019;

    // 0x140f8c8d5: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v4032;

    // 0x140f8c8e4: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t513;
    *(uint8_t*)0x7fff001feda6 = t514;
    *(uint8_t*)0x7fff001feda5 = t515;
    *(uint8_t*)0x7fff001feda4 = t516;
    *(uint8_t*)0x7fff001feda3 = t517;
    *(uint8_t*)0x7fff001feda2 = t518;
    *(uint8_t*)0x7fff001feda1 = t519;
    *(uint64_t*)0x7fff001feda0 = v4045;

    // 0x140f8c92f: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x4;

    // 0x140f8c939: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8c93f: cmp esi, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140f8c9b0: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v4290;

    // 0x140f8c9f6: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v4370;

    // 0x140f8ca39: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v4450;

    // 0x140f8ca5f: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4518;

    // 0x140f8ca95: cmp rdx, qword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t520;

    // 0x140f8ca99: adc r8d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t521;

    // 0x140f8cafb: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4712;

    // 0x140f8cb1c: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v4060;

    // 0x140f8cb28: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8cb2f: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8cb68: test dil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8cb79: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8cb83: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8cc21: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x140f8cc65: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v5244;

    // 0x140f8cca8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8ccaf: mov dword ptr [rbp - 0x74], r10d
    *(uint32_t*)0x7fff001fedbc = 0x1;

    // 0x140f8cccb: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v5343;

    // 0x140f8ccd8: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v5359;

    // 0x140f8cd14: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v5463;

    // 0x140f8ce37: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5797;

    // 0x140f8ce48: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v5567;

    // 0x140f8ce59: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5846;

    // 0x140f8ce72: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5879;

    // 0x140f8ceaa: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v5957;

    // 0x140f8cedb: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6027;

    // 0x140f8cf08: cmp cl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8cf0e: test byte ptr [rbp - 0x60], 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8cf41: test r8b, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8cf53: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8cf59: test r10b, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8d041: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v6301;

    // 0x140f8d07a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8d08d: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6598;

    // 0x140f8d1ce: cmp r15, rcx
    *(bytes<0>*)<sym> = t522;

    // 0x140f8d1e1: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6997;

    // 0x140f8d2ac: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v7157;

    // 0x140f8d2b7: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7297;

    // 0x140f8d3bc: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7589;

    // 0x140f8d3e2: cmp ax, si
    *(bytes<0>*)<sym> = 0xc001;

    // 0x140f8d3f9: cmp r14w, r9w
    *(bytes<0>*)<sym> = 0xc001;

    // 0x140f8d4ec: mov qword ptr [r13], r9
    *(uint64_t*)0x7fff001fee40 = v7991;

    // 0x140f8d4f0: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t523;
    *(uint8_t*)0x7fff001fee4e = t524;
    *(uint8_t*)0x7fff001fee4d = t525;
    *(uint8_t*)0x7fff001fee4c = t526;
    *(uint8_t*)0x7fff001fee4b = t527;
    *(uint8_t*)0x7fff001fee4a = t528;
    *(uint8_t*)0x7fff001fee49 = t529;
    *(uint64_t*)0x7fff001fee48 = v7389;

    // 0x140f8d4f4: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t530;
    *(uint8_t*)0x7fff001fee76 = t531;
    *(uint8_t*)0x7fff001fee75 = t532;
    *(uint8_t*)0x7fff001fee74 = t533;
    *(uint8_t*)0x7fff001fee73 = t534;
    *(uint8_t*)0x7fff001fee72 = t535;
    *(uint8_t*)0x7fff001fee71 = t536;
    *(uint64_t*)0x7fff001fee70 = v7611;

    // 0x140f8d4f8: mov qword ptr [r13 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v7925;

    // 0x140f8d5b1: mov qword ptr [rax + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t537;
    *(uint8_t*)0x7fff001fef66 = t538;
    *(uint8_t*)0x7fff001fef65 = t539;
    *(uint8_t*)0x7fff001fef64 = t540;
    *(uint8_t*)0x7fff001fef63 = t541;
    *(uint8_t*)0x7fff001fef62 = t542;
    *(uint8_t*)0x7fff001fef61 = t543;
    *(uint64_t*)0x7fff001fef60 = v8255;

    // 0x140f8d67b: cmp rsi, rdx
    *(bytes<0>*)<sym> = t544;

    // 0x140f8d67e: adc ecx, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t545;

    // 0x140f8d6c5: mov qword ptr [r14 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t546;
    *(uint8_t*)0x7fff001fefb6 = t547;
    *(uint8_t*)0x7fff001fefb5 = t548;
    *(uint8_t*)0x7fff001fefb4 = t549;
    *(uint8_t*)0x7fff001fefb3 = t550;
    *(uint8_t*)0x7fff001fefb2 = t551;
    *(uint8_t*)0x7fff001fefb1 = t552;
    *(uint64_t*)0x7fff001fefb0 = v8607;

    // 0x140f8d798: mov qword ptr [r14 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8862;

    // 0x141c3d990: push rbp
    *(uint8_t*)0x7fff001fee37 = t553;
    *(uint8_t*)0x7fff001fee36 = t554;
    *(uint8_t*)0x7fff001fee35 = t555;
    *(uint8_t*)0x7fff001fee34 = t556;
    *(uint8_t*)0x7fff001fee33 = t557;
    *(uint8_t*)0x7fff001fee32 = t558;
    *(uint8_t*)0x7fff001fee31 = t559;
    *(uint64_t*)0x7fff001fee30 = v9049;

    // 0x141c3d99f: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x82;
    *(uint8_t*)0x7fff001fed36 = 0x6b;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x35;
    *(uint8_t*)0x7fff001fed33 = 0xd9;
    *(uint8_t*)0x7fff001fed32 = 0x4e;
    *(uint8_t*)0x7fff001fed31 = 0xcc;
    *(uint64_t*)0x7fff001fed30 = v9076;

    // 0x141c3d9ab: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t560;
    *(uint8_t*)0x7fff001fed76 = t561;
    *(uint8_t*)0x7fff001fed75 = t562;
    *(uint8_t*)0x7fff001fed74 = t563;
    *(uint8_t*)0x7fff001fed73 = t564;
    *(uint8_t*)0x7fff001fed72 = t565;
    *(uint8_t*)0x7fff001fed71 = t566;
    *(uint64_t*)0x7fff001fed70 = v9089;

    // 0x141c3d9b7: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t567;
    *(uint8_t*)0x7fff001fed6e = t568;
    *(uint8_t*)0x7fff001fed6d = t569;
    *(uint8_t*)0x7fff001fed6c = t570;
    *(uint8_t*)0x7fff001fed6b = t571;
    *(uint8_t*)0x7fff001fed6a = t572;
    *(uint8_t*)0x7fff001fed69 = t573;
    *(uint64_t*)0x7fff001fed68 = v9102;

    // 0x141c3d9e5: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf85e0ff6a4ad6dd9;

    // 0x141c3d9f8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf85e0ff6a4ad6dda;

    // 0x141c3da24: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v9193;

    // 0x141c3da35: mov qword ptr [rbp - 0x168], r12
    *(uint64_t*)0x7fff001fecc8 = v8870;

    // 0x141c3da41: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t574;
    *(uint8_t*)0x7fff001fed66 = t575;
    *(uint8_t*)0x7fff001fed65 = t576;
    *(uint8_t*)0x7fff001fed64 = t577;
    *(uint8_t*)0x7fff001fed63 = t578;
    *(uint8_t*)0x7fff001fed62 = t579;
    *(uint8_t*)0x7fff001fed61 = t580;
    *(uint64_t*)0x7fff001fed60 = v9237;

    // 0x141c3da50: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t581;
    *(uint8_t*)0x7fff001fed86 = t582;
    *(uint8_t*)0x7fff001fed85 = t583;
    *(uint8_t*)0x7fff001fed84 = t584;
    *(uint8_t*)0x7fff001fed83 = t585;
    *(uint8_t*)0x7fff001fed82 = t586;
    *(uint8_t*)0x7fff001fed81 = t587;
    *(uint64_t*)0x7fff001fed80 = v9250;

    // 0x141c3da5f: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v9263;

    // 0x141c3da6b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t588;
    *(uint8_t*)0x7fff001fed5e = t589;
    *(uint8_t*)0x7fff001fed5d = t590;
    *(uint8_t*)0x7fff001fed5c = t591;
    *(uint8_t*)0x7fff001fed5b = t592;
    *(uint8_t*)0x7fff001fed5a = t593;
    *(uint8_t*)0x7fff001fed59 = t594;
    *(uint64_t*)0x7fff001fed58 = v9276;

    // 0x141c3da7a: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v9289;

    // 0x141c3da89: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t595;
    *(uint8_t*)0x7fff001fecde = t596;
    *(uint8_t*)0x7fff001fecdd = t597;
    *(uint8_t*)0x7fff001fecdc = t598;
    *(uint8_t*)0x7fff001fecdb = t599;
    *(uint8_t*)0x7fff001fecda = t600;
    *(uint8_t*)0x7fff001fecd9 = t601;
    *(uint64_t*)0x7fff001fecd8 = v9302;

    // 0x141c3da98: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t602;
    *(uint8_t*)0x7fff001fed3e = t603;
    *(uint8_t*)0x7fff001fed3d = t604;
    *(uint8_t*)0x7fff001fed3c = t605;
    *(uint8_t*)0x7fff001fed3b = t606;
    *(uint8_t*)0x7fff001fed3a = t607;
    *(uint8_t*)0x7fff001fed39 = t608;
    *(uint64_t*)0x7fff001fed38 = v9315;

    // 0x141c3daa7: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t609;
    *(uint8_t*)0x7fff001fecd6 = t610;
    *(uint8_t*)0x7fff001fecd5 = t611;
    *(uint8_t*)0x7fff001fecd4 = t612;
    *(uint8_t*)0x7fff001fecd3 = t613;
    *(uint8_t*)0x7fff001fecd2 = t614;
    *(uint8_t*)0x7fff001fecd1 = t615;
    *(uint64_t*)0x7fff001fecd0 = v9328;

    // 0x141c3dacf: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v9173;

    // 0x141c3dbc9: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v9632;

    // 0x141c3dbdf: mov qword ptr [rbp - 0x150], r8
    *(uint64_t*)0x7fff001fece0 = v9670;

    // 0x141c3dc22: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v9748;

    // 0x141c3dc3e: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v9770;

    // 0x141c3dc4e: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v9115;

    // 0x141c3dc59: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v9391;

    // 0x141c3de59: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v10062;

    // 0x141c3dfe9: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v10884;

    // 0x141c3e00e: mov dword ptr [rbp - 0x34], edx
    *(uint32_t*)0x7fff001fedfc = 0x1;

    // 0x141c3e01e: mov dword ptr [rbp - 0xe4], eax
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x141c3e0f4: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v11126;

    // 0x141c3e12f: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v11287;

    // 0x141c3e175: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v11367;

    // 0x141c3e189: mov dword ptr [rbp - 0x90], r10d
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x141c3e221: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v11428;

    // 0x141c3e254: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v11483;

    // 0x141c3e2b3: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3e2c0: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v11742;

    // 0x141c3e3cb: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v12055;

    // 0x141c3e414: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v12142;

    // 0x141c3e460: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x4;

    // 0x141c3e469: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3e46e: cmp edi, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x141c3e4f0: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v12309;

    // 0x141c3e551: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0xfb;
    *(uint8_t*)0x7fff001fed0e = 0xb9;
    *(uint8_t*)0x7fff001fed0d = 0x2d;
    *(uint8_t*)0x7fff001fed0c = 0xf9;
    *(uint8_t*)0x7fff001fed0b = 0xb1;
    *(uint8_t*)0x7fff001fed0a = 0x6f;
    *(uint8_t*)0x7fff001fed09 = 0x7e;
    *(uint64_t*)0x7fff001fed08 = v12549;

    // 0x141c3e568: mov dword ptr [rbp - 0xdc], eax
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x141c3e582: mov dword ptr [rbp - 0xe0], edx
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x141c3e595: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v12651;

    // 0x141c3e59c: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v12669;

    // 0x141c3e606: cmp qword ptr [rbp - 0x98], 0
    *(bytes<0>*)<sym> = v10884;

    // 0x141c3e735: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v13123;

    // 0x141c3e750: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v13194;

    // 0x141c3e7c9: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3e7d0: cmp bx, 1
    *(bytes<0>*)<sym> = 0xffff;

    // 0x141c3e857: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3e85d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v13540;

    // 0x141c3e8aa: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v13629;

    // 0x141c3e8ef: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v13716;

    // 0x141c3e972: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0xaa;
    *(uint8_t*)0x7fff001fed26 = 0x91;
    *(uint8_t*)0x7fff001fed25 = 0x5f;
    *(uint8_t*)0x7fff001fed24 = 0xe6;
    *(uint8_t*)0x7fff001fed23 = 0x1b;
    *(uint8_t*)0x7fff001fed22 = 0xbc;
    *(uint8_t*)0x7fff001fed21 = 0x3b;
    *(uint64_t*)0x7fff001fed20 = v13909;

    // 0x141c3e9c2: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x14;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v13991;

    // 0x141c3ea64: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v14172;

    // 0x141c3eaab: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v14252;

    // 0x141c3eabc: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v14274;

    // 0x141c3eaef: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v14343;

    // 0x141c3eb2e: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v14408;

    // 0x141c3eb71: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v14467;

    // 0x141c3eb86: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v14495;

    // 0x141c3ebb6: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v14562;

    // 0x141c3ec78: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v14785;

    // 0x141c3ecc4: mov dword ptr [rbp - 0x78], r9d
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x141c3ed1e: mov qword ptr [rbp - 0xa8], r13
    *(uint64_t*)0x7fff001fed88 = v14988;

    // 0x141c3ed32: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v14926;

    // 0x141c3ed76: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v14930;

    // 0x141c3ed8f: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v15176;

    // 0x141c3ee08: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v15331;

    // 0x141c3ee13: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t616;
    *(uint8_t*)0x7fff001fed76 = t617;
    *(uint8_t*)0x7fff001fed75 = t618;
    *(uint8_t*)0x7fff001fed74 = t619;
    *(uint8_t*)0x7fff001fed73 = t620;
    *(uint8_t*)0x7fff001fed72 = t621;
    *(uint8_t*)0x7fff001fed71 = t622;
    *(uint64_t*)0x7fff001fed70 = v15353;

    // 0x141c3ee27: mov eax, r11d
    *(bytes<0>*)<sym> = t623;

    // 0x141c3ee2a: and eax, r10d
    *(bytes<0>*)<sym> = t624;

    // 0x141c3ee32: mov ecx, r11d
    *(bytes<0>*)<sym> = t623;

    // 0x141c3ee35: and ecx, ebx
    *(bytes<0>*)<sym> = t625;

    // 0x141c3ee37: add ecx, ecx
    *(bytes<0>*)<sym> = t626;

    // 0x141c3ee39: add ebx, r11d
    *(bytes<0>*)<sym> = t627;

    // 0x141c3ee3c: and ebx, r10d
    *(bytes<0>*)<sym> = t628;

    // 0x141c3ee3f: neg ecx
    *(bytes<0>*)<sym> = t629;

    // 0x141c3ee41: lea edi, [r11 + rcx]
    *(bytes<0>*)<sym> = t630;

    // 0x141c3ee45: add edi, 0xcebcaf
    *(bytes<0>*)<sym> = t631;

    // 0x141c3ee4b: and edi, r10d
    *(bytes<0>*)<sym> = t632;

    // 0x141c3ee55: mov esi, edx
    *(bytes<0>*)<sym> = t633;

    // 0x141c3ee57: and esi, r10d
    *(bytes<0>*)<sym> = t634;

    // 0x141c3ee61: and ecx, 0x2747564
    *(bytes<0>*)<sym> = t635;

    // 0x141c3ee6a: cmp edi, ebx
    *(bytes<0>*)<sym> = t636;

    // 0x141c3ee70: cmp ebx, eax
    *(bytes<0>*)<sym> = t637;

    // 0x141c3ee72: adc edx, 0x53a3ab2
    *(bytes<0>*)<sym> = t638;

    // 0x141c3ee7a: sub eax, ecx
    *(bytes<0>*)<sym> = t639;

    // 0x141c3ee7c: sub eax, r9d
    *(bytes<0>*)<sym> = t640;

    // 0x141c3ee88: and ebx, r10d
    *(bytes<0>*)<sym> = t641;

    // 0x141c3ee96: and r11d, 0xcd
    *(bytes<0>*)<sym> = t642;

    // 0x141c3ee9d: and edx, r10d
    *(bytes<0>*)<sym> = t643;

    // 0x141c3eea0: or ecx, r9d
    *(bytes<0>*)<sym> = t644;

    // 0x141c3eea3: neg ecx
    *(bytes<0>*)<sym> = t645;

    // 0x141c3eea8: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t646;

    // 0x141c3eeb2: and r10d, r9d
    *(bytes<0>*)<sym> = t647;

    // 0x141c3eeb7: cmp ebx, edx
    *(bytes<0>*)<sym> = t648;

    // 0x141c3eebc: or ecx, r10d
    *(bytes<0>*)<sym> = t649;

    // 0x141c3eebf: add ecx, r11d
    *(bytes<0>*)<sym> = t650;

    // 0x141c3eec2: cmp edx, esi
    *(bytes<0>*)<sym> = t651;

    // 0x141c3eec8: sub edi, ecx
    *(bytes<0>*)<sym> = t652;

    // 0x141c3eeca: add edi, 0x266
    *(bytes<0>*)<sym> = t653;

    // 0x141c3ef8a: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t654;
    *(uint8_t*)0x7fff001fed6e = t655;
    *(uint8_t*)0x7fff001fed6d = t656;
    *(uint8_t*)0x7fff001fed6c = t657;
    *(uint8_t*)0x7fff001fed6b = t658;
    *(uint8_t*)0x7fff001fed6a = t659;
    *(uint8_t*)0x7fff001fed69 = t660;
    *(uint64_t*)0x7fff001fed68 = v15922;

    // 0x141c3efed: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v15996;

    // 0x141c3f02d: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v16124;

    // 0x141c3f038: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t661;
    *(uint8_t*)0x7fff001fed66 = t662;
    *(uint8_t*)0x7fff001fed65 = t663;
    *(uint8_t*)0x7fff001fed64 = t664;
    *(uint8_t*)0x7fff001fed63 = t665;
    *(uint8_t*)0x7fff001fed62 = t666;
    *(uint8_t*)0x7fff001fed61 = t667;
    *(uint64_t*)0x7fff001fed60 = v16146;

    // 0x141c3f065: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3f073: cmp eax, edx
    *(bytes<0>*)<sym> = 0xf8000001;

    // 0x141c3f091: mov qword ptr [rax + rdx], r8
    *(uint64_t*)0x7fff001fecc0 = v16245;

    // 0x141c3f0bd: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3f0c5: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3f0dc: test esi, 0x7e00001
    *(bytes<0>*)<sym> = 0x7e00001;

    // 0x141c3f0ea: cmp edx, eax
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x141c3f153: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t668;
    *(uint8_t*)0x7fff001fed5e = t669;
    *(uint8_t*)0x7fff001fed5d = t670;
    *(uint8_t*)0x7fff001fed5c = t671;
    *(uint8_t*)0x7fff001fed5b = t672;
    *(uint8_t*)0x7fff001fed5a = t673;
    *(uint8_t*)0x7fff001fed59 = t674;
    *(uint64_t*)0x7fff001fed58 = v16544;

    // 0x141c3f207: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3f229: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3f236: test ax, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3f265: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3f270: test r13d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3f37d: cmp qword ptr [rbp - 0x70], 0
    *(bytes<0>*)<sym> = v14785;

    // 0x141c3f38f: cmp qword ptr [rbp - 0x128], 0
    *(bytes<0>*)<sym> = v12549;

    // 0x141c3f405: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = 0x74;
    *(uint8_t*)0x7fff001fee46 = 0x2b;
    *(uint8_t*)0x7fff001fee45 = 0x3f;
    *(uint8_t*)0x7fff001fee44 = 0x10;
    *(uint8_t*)0x7fff001fee43 = 0xdb;
    *(uint8_t*)0x7fff001fee42 = 0x97;
    *(uint8_t*)0x7fff001fee41 = 0x7b;
    *(uint64_t*)0x7fff001fee40 = v17406;

    // 0x141c3f410: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t675;
    *(uint8_t*)0x7fff001fee4e = t676;
    *(uint8_t*)0x7fff001fee4d = t677;
    *(uint8_t*)0x7fff001fee4c = t678;
    *(uint8_t*)0x7fff001fee4b = t679;
    *(uint8_t*)0x7fff001fee4a = t680;
    *(uint8_t*)0x7fff001fee49 = t681;
    *(uint64_t*)0x7fff001fee48 = v17419;

    // 0x141c3f41c: mov qword ptr [r12 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t682;
    *(uint8_t*)0x7fff001fee76 = t683;
    *(uint8_t*)0x7fff001fee75 = t684;
    *(uint8_t*)0x7fff001fee74 = t685;
    *(uint8_t*)0x7fff001fee73 = t686;
    *(uint8_t*)0x7fff001fee72 = t687;
    *(uint8_t*)0x7fff001fee71 = t688;
    *(uint64_t*)0x7fff001fee70 = v17432;

    // 0x141c3f428: mov qword ptr [r12 + 0x48], r11
    *(uint8_t*)0x7fff001fee8f = t689;
    *(uint8_t*)0x7fff001fee8e = t690;
    *(uint8_t*)0x7fff001fee8d = t691;
    *(uint8_t*)0x7fff001fee8c = t692;
    *(uint8_t*)0x7fff001fee8b = t693;
    *(uint8_t*)0x7fff001fee8a = t694;
    *(uint8_t*)0x7fff001fee89 = t695;
    *(uint64_t*)0x7fff001fee88 = v17445;

    // 0x141c3f434: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t696;
    *(uint8_t*)0x7fff001fef2e = t697;
    *(uint8_t*)0x7fff001fef2d = t698;
    *(uint8_t*)0x7fff001fef2c = t699;
    *(uint8_t*)0x7fff001fef2b = t700;
    *(uint8_t*)0x7fff001fef2a = t701;
    *(uint8_t*)0x7fff001fef29 = t702;
    *(uint64_t*)0x7fff001fef28 = v17458;

    // 0x141c3f43c: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v17066;

    // 0x141c3f444: mov qword ptr [r12 + 0xf8], r15
    *(uint8_t*)0x7fff001fef3f = t703;
    *(uint8_t*)0x7fff001fef3e = t704;
    *(uint8_t*)0x7fff001fef3d = t705;
    *(uint8_t*)0x7fff001fef3c = t706;
    *(uint8_t*)0x7fff001fef3b = t707;
    *(uint8_t*)0x7fff001fef3a = t708;
    *(uint8_t*)0x7fff001fef39 = t709;
    *(uint64_t*)0x7fff001fef38 = v17206;

    // 0x141c3f44c: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t710;
    *(uint8_t*)0x7fff001fef66 = t711;
    *(uint8_t*)0x7fff001fef65 = t712;
    *(uint8_t*)0x7fff001fef64 = t713;
    *(uint8_t*)0x7fff001fef63 = t714;
    *(uint8_t*)0x7fff001fef62 = t715;
    *(uint8_t*)0x7fff001fef61 = t716;
    *(uint64_t*)0x7fff001fef60 = v17368;

    // 0x141c3f48d: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t717;
    *(uint8_t*)0x7fff001fefb6 = t718;
    *(uint8_t*)0x7fff001fefb5 = t719;
    *(uint8_t*)0x7fff001fefb4 = t720;
    *(uint8_t*)0x7fff001fefb3 = t721;
    *(uint8_t*)0x7fff001fefb2 = t722;
    *(uint8_t*)0x7fff001fefb1 = t723;
    *(uint64_t*)0x7fff001fefb0 = v17582;

    // 0x141c3f52c: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x3e;
    *(uint8_t*)0x7fff001fefde = 0xa7;
    *(uint8_t*)0x7fff001fefdd = 0xba;
    *(uint8_t*)0x7fff001fefdc = 0xaa;
    *(uint8_t*)0x7fff001fefdb = 0x2f;
    *(uint8_t*)0x7fff001fefda = 0xa7;
    *(uint8_t*)0x7fff001fefd9 = 0x38;
    *(uint64_t*)0x7fff001fefd8 = v17763;

    // 0x1421ca540: push rbp
    *(uint8_t*)0x7fff001fee37 = t724;
    *(uint8_t*)0x7fff001fee36 = t725;
    *(uint8_t*)0x7fff001fee35 = t726;
    *(uint8_t*)0x7fff001fee34 = t727;
    *(uint8_t*)0x7fff001fee33 = t728;
    *(uint8_t*)0x7fff001fee32 = t729;
    *(uint8_t*)0x7fff001fee31 = t730;
    *(uint64_t*)0x7fff001fee30 = v17953;

    // 0x1421ca572: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1796cabdf76c9c71;

    // 0x1421ca578: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1421ca587: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1796cabdf76c9c72;

    // 0x1421ca58e: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v18026;

    // 0x1421ca5eb: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xe9ed73060fd33e99;

    // 0x1421ca5f2: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v18139;

    // 0x1421ca605: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xe9ed73060fd33e9a;

    // 0x1421ca608: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x1f;
    *(uint8_t*)0x7fff001fec99 = 0xee;
    *(uint64_t*)0x7fff001fec98 = v17404;

    // 0x1421ca613: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x74;
    *(uint8_t*)0x7fff001fed4e = 0x2b;
    *(uint8_t*)0x7fff001fed4d = 0x3f;
    *(uint8_t*)0x7fff001fed4c = 0x10;
    *(uint8_t*)0x7fff001fed4b = 0xdb;
    *(uint8_t*)0x7fff001fed4a = 0x97;
    *(uint8_t*)0x7fff001fed49 = 0x7b;
    *(uint64_t*)0x7fff001fed48 = v18180;

    // 0x1421ca61e: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v18193;

    // 0x1421ca627: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t731;
    *(uint8_t*)0x7fff001fed8e = t732;
    *(uint8_t*)0x7fff001fed8d = t733;
    *(uint8_t*)0x7fff001fed8c = t734;
    *(uint8_t*)0x7fff001fed8b = t735;
    *(uint8_t*)0x7fff001fed8a = t736;
    *(uint8_t*)0x7fff001fed89 = t737;
    *(uint64_t*)0x7fff001fed88 = v18206;

    // 0x1421ca633: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t738;
    *(uint8_t*)0x7fff001fed86 = t739;
    *(uint8_t*)0x7fff001fed85 = t740;
    *(uint8_t*)0x7fff001fed84 = t741;
    *(uint8_t*)0x7fff001fed83 = t742;
    *(uint8_t*)0x7fff001fed82 = t743;
    *(uint8_t*)0x7fff001fed81 = t744;
    *(uint64_t*)0x7fff001fed80 = v18219;

    // 0x1421ca63f: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t745;
    *(uint8_t*)0x7fff001fed7e = t746;
    *(uint8_t*)0x7fff001fed7d = t747;
    *(uint8_t*)0x7fff001fed7c = t748;
    *(uint8_t*)0x7fff001fed7b = t749;
    *(uint8_t*)0x7fff001fed7a = t750;
    *(uint8_t*)0x7fff001fed79 = t751;
    *(uint64_t*)0x7fff001fed78 = v18232;

    // 0x1421ca64b: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t752;
    *(uint8_t*)0x7fff001fedce = t753;
    *(uint8_t*)0x7fff001fedcd = t754;
    *(uint8_t*)0x7fff001fedcc = t755;
    *(uint8_t*)0x7fff001fedcb = t756;
    *(uint8_t*)0x7fff001fedca = t757;
    *(uint8_t*)0x7fff001fedc9 = t758;
    *(uint64_t*)0x7fff001fedc8 = v18245;

    // 0x1421ca657: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t759;
    *(uint8_t*)0x7fff001fedc6 = t760;
    *(uint8_t*)0x7fff001fedc5 = t761;
    *(uint8_t*)0x7fff001fedc4 = t762;
    *(uint8_t*)0x7fff001fedc3 = t763;
    *(uint8_t*)0x7fff001fedc2 = t764;
    *(uint8_t*)0x7fff001fedc1 = t765;
    *(uint64_t*)0x7fff001fedc0 = v18258;

    // 0x1421ca663: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v18271;

    // 0x1421ca672: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t766;
    *(uint8_t*)0x7fff001fecbe = t767;
    *(uint8_t*)0x7fff001fecbd = t768;
    *(uint8_t*)0x7fff001fecbc = t769;
    *(uint8_t*)0x7fff001fecbb = t770;
    *(uint8_t*)0x7fff001fecba = t771;
    *(uint8_t*)0x7fff001fecb9 = t772;
    *(uint64_t*)0x7fff001fecb8 = v18284;

    // 0x1421ca681: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v18297;

    // 0x1421ca690: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t773;
    *(uint8_t*)0x7fff001fed56 = t774;
    *(uint8_t*)0x7fff001fed55 = t775;
    *(uint8_t*)0x7fff001fed54 = t776;
    *(uint8_t*)0x7fff001fed53 = t777;
    *(uint8_t*)0x7fff001fed52 = t778;
    *(uint8_t*)0x7fff001fed51 = t779;
    *(uint64_t*)0x7fff001fed50 = v18310;

    // 0x1421ca69f: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t780;
    *(uint8_t*)0x7fff001fecb6 = t781;
    *(uint8_t*)0x7fff001fecb5 = t782;
    *(uint8_t*)0x7fff001fecb4 = t783;
    *(uint8_t*)0x7fff001fecb3 = t784;
    *(uint8_t*)0x7fff001fecb2 = t785;
    *(uint8_t*)0x7fff001fecb1 = t786;
    *(uint64_t*)0x7fff001fecb0 = v18323;

    // 0x1421ca6ae: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t787;
    *(uint8_t*)0x7fff001fed66 = t788;
    *(uint8_t*)0x7fff001fed65 = t789;
    *(uint8_t*)0x7fff001fed64 = t790;
    *(uint8_t*)0x7fff001fed63 = t791;
    *(uint8_t*)0x7fff001fed62 = t792;
    *(uint8_t*)0x7fff001fed61 = t793;
    *(uint64_t*)0x7fff001fed60 = v18336;

    // 0x1421ca6bd: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t794;
    *(uint8_t*)0x7fff001fecae = t795;
    *(uint8_t*)0x7fff001fecad = t796;
    *(uint8_t*)0x7fff001fecac = t797;
    *(uint8_t*)0x7fff001fecab = t798;
    *(uint8_t*)0x7fff001fecaa = t799;
    *(uint8_t*)0x7fff001feca9 = t800;
    *(uint64_t*)0x7fff001feca8 = v18349;

    // 0x1421ca6cc: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t801;
    *(uint8_t*)0x7fff001feca6 = t802;
    *(uint8_t*)0x7fff001feca5 = t803;
    *(uint8_t*)0x7fff001feca4 = t804;
    *(uint8_t*)0x7fff001feca3 = t805;
    *(uint8_t*)0x7fff001feca2 = t806;
    *(uint8_t*)0x7fff001feca1 = t807;
    *(uint64_t*)0x7fff001feca0 = v18362;

    // 0x1421ca6e0: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1421ca6f2: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v18395;

    // 0x1421ca70a: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v18432;

    // 0x1421ca721: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0xff;
    *(uint8_t*)0x7fff001fee06 = 0xff;
    *(uint8_t*)0x7fff001fee05 = 0xff;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0xff;
    *(uint8_t*)0x7fff001fee02 = 0xff;
    *(uint8_t*)0x7fff001fee01 = 0xfc;
    *(uint64_t*)0x7fff001fee00 = v18102;

    // 0x1421ca80a: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x3e;
    *(uint8_t*)0x7fff001fedf6 = 0xa7;
    *(uint8_t*)0x7fff001fedf5 = 0xba;
    *(uint8_t*)0x7fff001fedf4 = 0xaa;
    *(uint8_t*)0x7fff001fedf3 = 0x2f;
    *(uint8_t*)0x7fff001fedf2 = 0xa7;
    *(uint8_t*)0x7fff001fedf1 = 0x38;
    *(uint64_t*)0x7fff001fedf0 = v17982;

    // 0x1421ca866: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421ca877: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v18738;

    // 0x1421ca882: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v18842;

    // 0x1421ca892: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v18736;

    // 0x1421caaf9: mov dword ptr [rbp - 0x48], edx
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x1421cabcc: mov dword ptr [rbp - 0xa0], ecx
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x1421cac30: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v19965;

    // 0x1421cac4e: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v20003;

    // 0x1421cad9d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421caee2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421cb090: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0xa8;
    *(uint8_t*)0x7fff001fedae = 0xf6;
    *(uint8_t*)0x7fff001fedad = 0x39;
    *(uint8_t*)0x7fff001fedac = 0x2d;
    *(uint8_t*)0x7fff001fedab = 0x2c;
    *(uint8_t*)0x7fff001fedaa = 0xad;
    *(uint8_t*)0x7fff001feda9 = 0xf2;
    *(uint64_t*)0x7fff001feda8 = v21281;

    // 0x1421cb0bb: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v21229;

    // 0x1421cb0d9: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xea;
    *(uint8_t*)0x7fff001fedee = 0x88;
    *(uint8_t*)0x7fff001feded = 0x90;
    *(uint8_t*)0x7fff001fedec = 0x41;
    *(uint8_t*)0x7fff001fedeb = 0x8d;
    *(uint8_t*)0x7fff001fedea = 0xa1;
    *(uint8_t*)0x7fff001fede9 = 0x8;
    *(uint64_t*)0x7fff001fede8 = v21384;

    // 0x1421cb1a9: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xec;
    *(uint64_t*)0x7fff001feda0 = v21613;

    // 0x1421cb1c5: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v21655;

    // 0x1421cb20d: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v21742;

    // 0x1421cb258: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421cb25e: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v21846;

    // 0x1421cb26f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v21863;

    // 0x1421cb2d5: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x14;
    *(uint8_t*)0x7fff001fece9 = 0xff;
    *(uint64_t*)0x7fff001fece8 = v21981;

    // 0x1421cb2fa: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v22019;

    // 0x1421cb324: add ecx, esi
    *(bytes<0>*)<sym> = t808;

    // 0x1421cb32d: and ecx, ebx
    *(bytes<0>*)<sym> = t809;

    // 0x1421cb331: cmp esi, ecx
    *(bytes<0>*)<sym> = t810;

    // 0x1421cb337: add r9d, edi
    *(bytes<0>*)<sym> = t811;

    // 0x1421cb33e: and ebx, esi
    *(bytes<0>*)<sym> = t812;

    // 0x1421cb340: cmp r8d, ebx
    *(bytes<0>*)<sym> = t813;

    // 0x1421cb346: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t814;

    // 0x1421cb35d: test ecx, ecx
    *(bytes<0>*)<sym> = v22087;

    // 0x1421cb363: lea eax, [r8 + rsi]
    *(bytes<0>*)<sym> = t815;

    // 0x1421cb367: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = t816;

    // 0x1421cb3ad: movzx ecx, dil
    *(bytes<0>*)<sym> = t817;
    *(bytes<0>*)<sym> = t818;

    // 0x1421cb3c6: mov ebx, eax
    *(bytes<0>*)<sym> = t819;

    // 0x1421cb524: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xbb;
    *(uint8_t*)0x7fff001fed9e = 0xd0;
    *(uint8_t*)0x7fff001fed9d = 0x13;
    *(uint8_t*)0x7fff001fed9c = 0xa8;
    *(uint8_t*)0x7fff001fed9b = 0xd6;
    *(uint8_t*)0x7fff001fed9a = 0x9;
    *(uint8_t*)0x7fff001fed99 = 0x2e;
    *(uint64_t*)0x7fff001fed98 = v22716;

    // 0x1421cb56a: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x4c;
    *(uint8_t*)0x7fff001fecce = 0x37;
    *(uint8_t*)0x7fff001feccd = 0xd6;
    *(uint8_t*)0x7fff001feccc = 0x59;
    *(uint8_t*)0x7fff001feccb = 0x83;
    *(uint8_t*)0x7fff001fecca = 0x3d;
    *(uint8_t*)0x7fff001fecc9 = 0xb5;
    *(uint64_t*)0x7fff001fecc8 = v22796;

    // 0x1421cb57c: movzx ecx, al
    *(bytes<0>*)<sym> = t820;

    // 0x1421cb57f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t821;
    *(uint8_t*)0x7fff001fedde = t822;
    *(uint8_t*)0x7fff001feddd = t823;
    *(uint8_t*)0x7fff001feddc = t824;
    *(uint8_t*)0x7fff001feddb = t825;
    *(uint8_t*)0x7fff001fedda = t826;
    *(uint8_t*)0x7fff001fedd9 = t827;
    *(uint64_t*)0x7fff001fedd8 = v22841;

    // 0x1421cb594: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t828;
    *(uint8_t*)0x7fff001fedb6 = t829;
    *(uint8_t*)0x7fff001fedb5 = t830;
    *(uint8_t*)0x7fff001fedb4 = t831;
    *(uint8_t*)0x7fff001fedb3 = t832;
    *(uint8_t*)0x7fff001fedb2 = t833;
    *(uint8_t*)0x7fff001fedb1 = t834;
    *(uint64_t*)0x7fff001fedb0 = v22858;

    // 0x1421cb59e: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x76;

    // 0x1421cb5ab: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v22890;

    // 0x1421cb5d8: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t835;
    *(uint8_t*)0x7fff001fedbe = t836;
    *(uint8_t*)0x7fff001fedbd = t837;
    *(uint8_t*)0x7fff001fedbc = t838;
    *(uint8_t*)0x7fff001fedbb = t839;
    *(uint8_t*)0x7fff001fedba = t840;
    *(uint8_t*)0x7fff001fedb9 = t841;
    *(uint64_t*)0x7fff001fedb8 = v22934;

    // 0x1421cb629: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x18;
    *(uint8_t*)0x7fff001fecde = 0xe9;
    *(uint8_t*)0x7fff001fecdd = 0xd4;
    *(uint8_t*)0x7fff001fecdc = 0xd0;
    *(uint8_t*)0x7fff001fecdb = 0x1c;
    *(uint8_t*)0x7fff001fecda = 0x6f;
    *(uint8_t*)0x7fff001fecd9 = 0x2e;
    *(uint64_t*)0x7fff001fecd8 = v23036;

    // 0x1421cb661: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v23100;

    // 0x1421cb66f: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x51;
    *(uint8_t*)0x7fff001fed96 = 0xa7;
    *(uint8_t*)0x7fff001fed95 = 0x71;
    *(uint8_t*)0x7fff001fed94 = 0xdb;
    *(uint8_t*)0x7fff001fed93 = 0xc1;
    *(uint8_t*)0x7fff001fed92 = 0xce;
    *(uint8_t*)0x7fff001fed91 = 0x78;
    *(uint64_t*)0x7fff001fed90 = v23129;

    // 0x1421cb67c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v23149;
```
