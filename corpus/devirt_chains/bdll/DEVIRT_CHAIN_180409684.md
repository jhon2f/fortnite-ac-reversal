# Devirtualized pseudocode — chain bdll_180409684

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180409684` |
| seed | `0x457b4aec60e21d9e` |
| insns_emulated | `1275` |
| expected_insns | `1214` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803f0a5b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1107 |
| raw mem_writes | 1583 |
| stmts after lifting | 2690 |
| constant-only writes before fold | 1181 |
| constant-only writes after fold  | 1181 |
| byte-stores coalesced | 169 |
| stmts killed by DCE | 845 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff040
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2966 ^ v2964)
    t2 = (v2968 * v2964)
    t3 = (v2979 >> 0x3c)
    t4 = (v2988 >> 0x20)
    t5 = (v2990 >> (zext<64>(extract<7:0>(v2981)) & 0x3f))
    t6 = (v3006 ^ v3004)
    t7 = (v3008 * v3004)
    t8 = (v3019 >> 0x3c)
    t9 = (v3028 >> 0x20)
   t10 = (v3030 >> (zext<64>(extract<7:0>(v3021)) & 0x3f))
   t11 = (v2997 ^ v2975)
   t12 = (v3044 * v2964)
   t13 = (v3037 ^ v3015)
   t14 = (v3055 * v3004)
   t15 = (v3062 ^ v3051)
   t16 = (v3073 + v3066)
   t17 = (v3085 ^ v3083)
   t18 = (v3087 * v3083)
   t19 = (v3098 >> 0x3c)
   t20 = (v3107 >> 0x20)
   t21 = (v3109 >> (zext<64>(extract<7:0>(v3100)) & 0x3f))
   t22 = (v3116 ^ v3094)
   t23 = (v3123 * v3083)
   t24 = (v3130 ^ v3051)
   t25 = (v3141 ^ v3134)
   t26 = (v3152 ^ v3150)
   t27 = (v3165 * v3150)
   t28 = (v3176 >> 0x3c)
   t29 = (v3185 >> 0x20)
   t30 = (v3187 >> (zext<64>(extract<7:0>(v3178)) & 0x3f))
   t31 = (v3194 ^ v3172)
   t32 = (v3201 * v3150)
   t33 = (v3208 ^ v3051)
   t34 = (v3219 ^ v3212)
   t35 = (v3221 | v3143)
   t36 = concat(0x0, ((v3240 == 1) ? 0x1 : 0x0))
   t37 = (v3246 ^ v3244)
   t38 = (v3248 * v3244)
   t39 = (v3259 >> 0x3c)
   t40 = (v3268 >> 0x20)
   t41 = (v3270 >> (zext<64>(extract<7:0>(v3261)) & 0x3f))
   t42 = (v3277 ^ v3255)
   t43 = (v3284 * v3244)
   t44 = (v3293 ^ v3051)
   t45 = concat(0x0, ((v3319 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3323)
   t47 = (v3324 * v3075)
   t48 = (v3337 ^ v3335)
   t49 = (v3339 * v3335)
   t50 = (v3350 >> 0x3c)
   t51 = (v3359 >> 0x20)
   t52 = (v3361 >> (zext<64>(extract<7:0>(v3352)) & 0x3f))
   t53 = (v3370 ^ v3346)
   t54 = (v3291 ^ v3384)
   t55 = (v3386 * v3384)
   t56 = (v3397 >> 0x3c)
   t57 = (v3406 >> 0x20)
   t58 = (v3408 >> (zext<64>(extract<7:0>(v3399)) & 0x3f))
   t59 = (v3377 * v3335)
   t60 = (v3415 ^ v3393)
   t61 = (v3426 * v3384)
   t62 = (v3422 ^ v3437)
   t63 = (v3433 ^ v3448)
   t64 = (v3450 * v3448)
   t65 = (v3461 >> 0x3c)
   t66 = (v3470 >> 0x20)
   t67 = (v3472 >> (zext<64>(extract<7:0>(v3463)) & 0x3f))
   t68 = (v3486 ^ v3441)
   t69 = (v3479 ^ v3457)
   t70 = (v3495 * v3448)
   t71 = (v3502 ^ v3437)
   t72 = (v3513 ^ v3506)
   t73 = (v3542 - v3331)
   t74 = (v3515 | v3488)
   t75 = concat(extract<63:8>(v3368), ((v3561 == 1) ? 0x1 : 0x0))
   t76 = (v3565 ^ v3578)
   t77 = (v3580 * v3578)
   t78 = (v3591 >> 0x3c)
   t79 = (v3600 >> 0x20)
   t80 = (v3602 >> (zext<64>(extract<7:0>(v3593)) & 0x3f))
   t81 = (v3609 ^ v3587)
   t82 = (v3616 * v3578)
   t83 = concat(0x0, (0x1 & ((v3561 == 1) ? 0x1 : 0x0)))
   t84 = (v3623 ^ v3437)
   t85 = concat(0x0, ((v3656 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v3663)
   t87 = (v3666 ^ v3668)
   t88 = (v3670 * v3668)
   t89 = (v3681 >> 0x3c)
   t90 = (v3690 >> 0x20)
   t91 = (v3692 >> (zext<64>(extract<7:0>(v3683)) & 0x3f))
   t92 = zext<?>(v3706)
   t93 = (v3699 ^ v3677)
   t94 = (v3725 * v3668)
   t95 = (v3732 ^ v3437)
   t96 = (v3552 + v3331)
   t97 = (v3762 - v3754)
   t98 = (v3772 + v3764)
   t99 = (v3774 * v3707)
  t100 = (v3782 + v3754)
  t101 = (v4002 - v3798)
  t102 = (v4190 - v3798)
  t103 = (v4210 - v4025)
  t104 = (v4226 + v4218)
  t105 = concat(extract<63:8>(v4218), 0x1)
  t106 = (v4535 + v4197)
  t107 = (v4545 - v4537)
  t108 = (v4749 - v3798)
  t109 = (v4751 - v4025)
  t110 = (v4767 - v4568)
  t111 = (v4783 + v4775)
  t112 = (v4537 + v4303)
  t113 = (v4793 + v4568)
  t114 = (v4809 + v4801)
  t115 = (v4844 + v3736)
  t116 = (v4854 | v4856)
  t117 = (v4846 * v4856)
  t118 = (v4895 - v4897)
  t119 = (v4918 - v4876)
  t120 = (v4939 | v4858)
  t121 = (v4899 * v4955)
  t122 = (v4962 + v4897)
  t123 = -(v4897)
  t124 = (v4996 * v4955)
  t125 = (v5004 + v4897)
  t126 = (v4897 - v4989)
  t127 = (v5024 + v5016)
  t128 = (v5026 * v4955)
  t129 = (v5036 + v5044)
  t130 = zext<?>(v5067)
  t131 = (v5070 - v5068)
  t132 = (v5072 * v4955)
  t133 = (v5080 + v5068)
  t134 = (v5112 - v5105)
  t135 = (v5122 + v5114)
  t136 = (v5124 * v4955)
  t137 = (v5138 + v5132)
  t138 = (v4742 - v4876)
  t139 = (v5245 - v4928)
  t140 = (v5261 + v5253)
  t141 = (v5279 + v4876)
  t142 = (v5287 + v4928)
  t143 = (v5303 + v5295)
  t144 = (v5339 * v5341)
  t145 = (v5349 * v5341)
  t146 = (v5361 + v5357)
  t147 = (v5357 - v5371)
  t148 = (v5385 + v5383)
  t149 = (v5343 + v5275)
  t150 = (v5399 + v5371)
  t151 = (v5407 + v5395)
  t152 = (v5423 + v5415)
  t153 = (v5425 + v4823)
  t154 = zext<?>(v5541)
  t155 = zext<?>(v5662)
  t156 = zext<?>(v5693)
  t157 = zext<?>(v5784)
  t158 = zext<?>(v5875)
  t159 = zext<?>(v5906)
  t160 = zext<?>(v5937)
  t161 = zext<?>(v5998)
  t162 = zext<?>(v6029)
  t163 = zext<?>(v6150)
  t164 = zext<?>(v6241)
  t165 = (v6294 + v6292)
  t166 = (v6315 + v6292)
  t167 = (v6296 + 0x17fffb669)
  t168 = (v6344 + v6336)
  t169 = (v6384 ^ v6382)
  t170 = concat(0x0, (((~(v6404) & ~(v6408)) == 1) ? 0x1 : 0x0))
  t171 = (v6422 - v6386)
  t172 = (v6432 + v6424)
  t173 = (v6434 * v6410)
  t174 = (v6386 + v6380)
  t175 = (v6446 + v6442)
  t176 = (v6462 ^ v6382)
  t177 = (v6471 + v6464)
  t178 = (v6492 ^ v6382)
  t179 = (v6414 - v6494)
  t180 = (v6509 + v6501)
  t181 = (v6511 * v6410)
  t182 = (v6494 + v6380)
  t183 = (v6523 + v6519)
  t184 = (v6552 ^ v6550)
  t185 = (v6554 * v6550)
  t186 = (v6565 >> 0x3c)
  t187 = (v6574 >> 0x20)
  t188 = (v6576 >> (zext<64>(extract<7:0>(v6567)) & 0x3f))
  t189 = (v6592 ^ v6590)
  t190 = (v6594 * v6590)
  t191 = (v6605 >> 0x3c)
  t192 = (v6614 >> 0x20)
  t193 = (v6616 >> (zext<64>(extract<7:0>(v6607)) & 0x3f))
  t194 = (v6583 ^ v6561)
  t195 = (v6630 * v6550)
  t196 = (v6623 ^ v6601)
  t197 = (v6641 * v6590)
  t198 = (v6648 ^ v6637)
  t199 = (v6659 + v6652)
  t200 = (v6671 ^ v6669)
  t201 = (v6673 * v6669)
  t202 = (v6684 >> 0x3c)
  t203 = (v6693 >> 0x20)
  t204 = (v6695 >> (zext<64>(extract<7:0>(v6686)) & 0x3f))
  t205 = (v6702 ^ v6680)
  t206 = (v6709 * v6669)
  t207 = (v6716 ^ v6637)
  t208 = (v6727 ^ v6720)
  t209 = (v6738 ^ v6736)
  t210 = (v6751 * v6736)
  t211 = (v6762 >> 0x3c)
  t212 = (v6771 >> 0x20)
  t213 = (v6773 >> (zext<64>(extract<7:0>(v6764)) & 0x3f))
  t214 = (v6780 ^ v6758)
  t215 = (v6787 * v6736)
  t216 = (v6794 ^ v6637)
  t217 = (v6805 ^ v6798)
  t218 = (v6807 | v6729)
  t219 = concat(0x0, ((v6826 == 1) ? 0x1 : 0x0))
  t220 = (v6832 ^ v6830)
  t221 = (v6834 * v6830)
  t222 = (v6845 >> 0x3c)
  t223 = (v6854 >> 0x20)
  t224 = (v6856 >> (zext<64>(extract<7:0>(v6847)) & 0x3f))
  t225 = (v6863 ^ v6841)
  t226 = (v6870 * v6830)
  t227 = (v6879 ^ v6637)
  t228 = concat(0x0, ((v6905 == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v6909)
  t230 = (v6910 * v6661)
  t231 = (v6923 ^ v6921)
  t232 = (v6925 * v6921)
  t233 = (v6936 >> 0x3c)
  t234 = (v6945 >> 0x20)
  t235 = (v6947 >> (zext<64>(extract<7:0>(v6938)) & 0x3f))
  t236 = (v6956 ^ v6932)
  t237 = (v6877 ^ v6970)
  t238 = (v6972 * v6970)
  t239 = (v6983 >> 0x3c)
  t240 = (v6992 >> 0x20)
  t241 = (v6994 >> (zext<64>(extract<7:0>(v6985)) & 0x3f))
  t242 = (v6963 * v6921)
  t243 = (v7001 ^ v6979)
  t244 = (v7012 * v6970)
  t245 = (v7008 ^ v7023)
  t246 = (v7019 ^ v7034)
  t247 = (v7036 * v7034)
  t248 = (v7047 >> 0x3c)
  t249 = (v7056 >> 0x20)
  t250 = (v7058 >> (zext<64>(extract<7:0>(v7049)) & 0x3f))
  t251 = (v7072 ^ v7027)
  t252 = (v7065 ^ v7043)
  t253 = (v7081 * v7034)
  t254 = (v7088 ^ v7023)
  t255 = (v7099 ^ v7092)
  t256 = zext<?>(v7108)
  t257 = zext<?>(v7111)
  t258 = (v7130 - v6917)
  t259 = (v7132 * v7112)
  t260 = (v7101 | v7074)
  t261 = concat(extract<63:8>(v6954), ((v7149 == 1) ? 0x1 : 0x0))
  t262 = (v7153 ^ v7166)
  t263 = (v7168 * v7166)
  t264 = (v7179 >> 0x3c)
  t265 = (v7188 >> 0x20)
  t266 = (v7190 >> (zext<64>(extract<7:0>(v7181)) & 0x3f))
  t267 = (v7197 ^ v7175)
  t268 = (v7204 * v7166)
  t269 = concat(0x0, ((((~(v6404) & ~(v6408)) == 1) ? 0x1 : 0x0) & ((v7149 == 1) ? 0x1 : 0x0)))
  t270 = (v7211 ^ v7023)
  t271 = concat(0x0, ((v7244 == 1) ? 0x1 : 0x0))
  t272 = zext<?>(v7251)
  t273 = (v7254 ^ v7256)
  t274 = (v7258 * v7256)
  t275 = (v7269 >> 0x3c)
  t276 = (v7278 >> 0x20)
  t277 = (v7280 >> (zext<64>(extract<7:0>(v7271)) & 0x3f))
  t278 = zext<?>(v7294)
  t279 = (v7287 ^ v7265)
  t280 = (v7313 * v7256)
  t281 = (v7320 ^ v7023)
  t282 = (v7140 + v6917)
  t283 = (v7350 - v7342)
  t284 = (v7360 + v7352)
  t285 = (v7362 * v7295)
  t286 = concat(0x92f6bb3e2f3ba2, (((~(v7378) & ~(v7382)) == 1) ? 0x1 : 0x0))
  t287 = (v7370 + v7342)
  t288 = (v7398 ^ v7396)
  t289 = (v7400 * v7396)
  t290 = (v7411 >> 0x3c)
  t291 = (v7420 >> 0x20)
  t292 = (v7422 >> (zext<64>(extract<7:0>(v7413)) & 0x3f))
  t293 = (v7438 ^ v7436)
  t294 = (v7440 * v7436)
  t295 = (v7451 >> 0x3c)
  t296 = (v7460 >> 0x20)
  t297 = (v7462 >> (zext<64>(extract<7:0>(v7453)) & 0x3f))
  t298 = (v7429 ^ v7407)
  t299 = (v7476 * v7396)
  t300 = (v7469 ^ v7447)
  t301 = (v7487 * v7436)
  t302 = (v7483 ^ v7494)
  t303 = (v7505 ^ v7498)
  t304 = (v7516 ^ v7514)
  t305 = (v7518 * v7514)
  t306 = (v7529 >> 0x3c)
  t307 = (v7538 >> 0x20)
  t308 = (v7540 >> (zext<64>(extract<7:0>(v7531)) & 0x3f))
  t309 = (v7547 ^ v7525)
  t310 = (v7554 * v7514)
  t311 = (v7561 ^ v7494)
  t312 = (v7572 ^ v7565)
  t313 = zext<?>(v7581)
  t314 = concat(extract<63:8>(v7582), (extract<7:0>(v6382) & (((~(v7378) & ~(v7382)) == 1) ? 0x1 : 0x0)))
  t315 = (v7591 - v7386)
  t316 = zext<?>(v7602)
  t317 = (v7593 * v7603)
  t318 = (v7574 | v7507)
  t319 = concat(extract<63:8>(v7582), ((v7625 == 1) ? 0x1 : 0x0))
  t320 = (v7631 ^ v7629)
  t321 = (v7633 * v7629)
  t322 = (v7644 >> 0x3c)
  t323 = (v7653 >> 0x20)
  t324 = (v7655 >> (zext<64>(extract<7:0>(v7646)) & 0x3f))
  t325 = (v7662 ^ v7640)
  t326 = (v7669 * v7629)
  t327 = concat(extract<63:8>(v7582), (((v7625 == 1) ? 0x1 : 0x0) & (((~(v7378) & ~(v7382)) == 1) ? 0x1 : 0x0)))
  t328 = (v7676 ^ v7494)
  t329 = concat(0x0, ((v7702 == 1) ? 0x1 : 0x0))
  t330 = zext<?>(v7709)
  t331 = zext<?>(v7712)
  t332 = (v7735 ^ v7733)
  t333 = (v7737 * v7733)
  t334 = (v7748 >> 0x3c)
  t335 = (v7757 >> 0x20)
  t336 = (v7759 >> (zext<64>(extract<7:0>(v7750)) & 0x3f))
  t337 = (v7766 ^ v7744)
  t338 = (v7773 * v7733)
  t339 = (v7780 ^ v7494)
  t340 = (v7784 - v7386)
  t341 = (v7804 - v7616)
  t342 = (v7820 + v7812)
  t343 = (v7822 * v7720)
  t344 = concat(extract<63:8>(v7812), (((~(v7849) & ~(v7853)) == 1) ? 0x1 : 0x0))
  t345 = (v7859 ^ v7857)
  t346 = (v7861 * v7857)
  t347 = (v7872 >> 0x3c)
  t348 = (v7881 >> 0x20)
  t349 = (v7883 >> (zext<64>(extract<7:0>(v7874)) & 0x3f))
  t350 = (v7890 ^ v7868)
  t351 = (v7964 * v7857)
  t352 = (v7977 ^ v7975)
  t353 = (v7979 * v7975)
  t354 = (v7990 >> 0x3c)
  t355 = (v7999 >> 0x20)
  t356 = (v8001 >> (zext<64>(extract<7:0>(v7992)) & 0x3f))
  t357 = (v8008 ^ v7986)
  t358 = (v8015 * v7975)
  t359 = (v7971 ^ v8022)
  t360 = (v8033 ^ v8026)
  t361 = (v8044 ^ v8042)
  t362 = (v8046 * v8042)
  t363 = (v8057 >> 0x3c)
  t364 = (v8077 >> 0x20)
  t365 = (v8079 >> (zext<64>(extract<7:0>(v8059)) & 0x3f))
  t366 = (v8086 ^ v8053)
  t367 = (v8093 * v8042)
  t368 = (v8100 ^ v8022)
  t369 = (v8111 ^ v8104)
  t370 = zext<?>(v8120)
  t371 = concat(extract<63:8>(v8121), (extract<7:0>(v6382) & (((~(v7849) & ~(v7853)) == 1) ? 0x1 : 0x0)))
  t372 = (v7616 + v7830)
  t373 = (v8130 + v7791)
  t374 = (v8140 - v8132)
  t375 = zext<?>(v8151)
  t376 = (v8142 * v8152)
  t377 = (v8113 | v8035)
  t378 = concat(extract<63:8>(v8121), ((v8174 == 1) ? 0x1 : 0x0))
  t379 = (v8180 ^ v8178)
  t380 = (v8182 * v8178)
  t381 = (v8193 >> 0x3c)
  t382 = (v8202 >> 0x20)
  t383 = (v8204 >> (zext<64>(extract<7:0>(v8195)) & 0x3f))
  t384 = (v8211 ^ v8189)
  t385 = (v8235 * v8178)
  t386 = concat(extract<63:8>(v8121), (((v8174 == 1) ? 0x1 : 0x0) & (((~(v7849) & ~(v7853)) == 1) ? 0x1 : 0x0)))
  t387 = (v8242 ^ v8022)
  t388 = concat(0x0, ((v8275 == 1) ? 0x1 : 0x0))
  t389 = zext<?>(v8280)
  t390 = zext<?>(v8283)
  t391 = (v8293 ^ v8291)
  t392 = (v8295 * v8291)
  t393 = (v8306 >> 0x3c)
  t394 = (v8315 >> 0x20)
  t395 = (v8317 >> (zext<64>(extract<7:0>(v8308)) & 0x3f))
  t396 = (v8324 ^ v8302)
  t397 = (v8331 * v8291)
  t398 = (v8338 ^ v8022)
  t399 = (v8349 - v7386)
  t400 = (v8351 - v7616)
  t401 = (v8359 - v7830)
  t402 = (v8367 - v8165)
  t403 = (v8383 + v8375)
  t404 = (v8132 + v7897)
  t405 = (v8393 + v8165)
  t406 = (v8409 + v8401)
  t407 = (v8385 * v8284)
  t408 = (v8411 + v8419)
  t409 = (v8444 + v7324)
  t410 = (v8454 | v8456)
  t411 = (v8446 * v8456)
  t412 = (v8495 - v8497)
  t413 = (v8507 | v8509)
  t414 = (v8518 - v8476)
  t415 = (v8520 * v8509)
  t416 = (v8509 | v7603)
  t417 = (v8532 | v8284)
  t418 = (v8539 | v8458)
  t419 = (v8546 | v8553)
  t420 = (v8499 * v8555)
  t421 = (v8562 + v8497)
  t422 = (v8585 ^ v8587)
  t423 = (v7394 - v8497)
  t424 = (v8596 * v8555)
  t425 = (v8604 + v8497)
  t426 = (v8497 - v8589)
  t427 = (v8624 + v8616)
  t428 = (v8634 + v8589)
  t429 = (v8626 * v8555)
  t430 = (v8636 + v8644)
  t431 = zext<?>(v8667)
  t432 = (v8670 - v8668)
  t433 = (v8672 * v8555)
  t434 = (v8680 + v8668)
  t435 = (v8703 ^ v8587)
  t436 = (v8712 - v8705)
  t437 = (v8722 + v8714)
  t438 = (v8724 * v8555)
  t439 = (v8736 + v8705)
  t440 = (v8738 + v8732)
  t441 = (v8776 ^ v8587)
  t442 = (v8785 ^ v8587)
  t443 = (v8787 - v8778)
  t444 = (v8802 + v8794)
  t445 = (v8812 + v8778)
  t446 = (v8804 * v8511)
  t447 = (v8814 + v8822)
  t448 = (v8342 - v8476)
  t449 = (v8845 - v8528)
  t450 = (v8861 + v8853)
  t451 = (v8863 * v8284)
  t452 = (v8877 + v8875)
  t453 = (v8879 + v8476)
  t454 = (v8887 + v8528)
  t455 = (v8903 + v8895)
  t456 = (v8905 + v8871)
  t457 = (v8553 | v7603)
  t458 = (v8939 * v8941)
  t459 = (v8949 * v8941)
  t460 = (v8961 + v8957)
  t461 = (v8963 * v8932)
  t462 = (v8957 - v8971)
  t463 = (v8985 + v8983)
  t464 = (v8987 * v8511)
  t465 = (v8943 + v8875)
  t466 = (v8999 + v8971)
  t467 = (v9007 + v8995)
  t468 = (v9023 + v9015)
  t469 = (v9025 + v8423)
  t470 = extract<63:56>(v2059)
  t471 = extract<55:48>(v2059)
  t472 = extract<47:40>(v2059)
  t473 = extract<39:32>(v2059)
  t474 = extract<31:24>(v2059)
  t475 = extract<23:16>(v2059)
  t476 = extract<15:8>(v2059)
  t477 = extract<63:56>(v2050)
  t478 = extract<55:48>(v2050)
  t479 = extract<47:40>(v2050)
  t480 = extract<39:32>(v2050)
  t481 = extract<31:24>(v2050)
  t482 = extract<23:16>(v2050)
  t483 = extract<15:8>(v2050)
  t484 = extract<63:56>(v2056)
  t485 = extract<55:48>(v2056)
  t486 = extract<47:40>(v2056)
  t487 = extract<39:32>(v2056)
  t488 = extract<31:24>(v2056)
  t489 = extract<23:16>(v2056)
  t490 = extract<15:8>(v2056)
  t491 = extract<63:56>(v2048)
  t492 = extract<55:48>(v2048)
  t493 = extract<47:40>(v2048)
  t494 = extract<39:32>(v2048)
  t495 = extract<31:24>(v2048)
  t496 = extract<23:16>(v2048)
  t497 = extract<15:8>(v2048)
  t498 = extract<63:56>(v2049)
  t499 = extract<55:48>(v2049)
  t500 = extract<47:40>(v2049)
  t501 = extract<39:32>(v2049)
  t502 = extract<31:24>(v2049)
  t503 = extract<23:16>(v2049)
  t504 = extract<15:8>(v2049)
  t505 = extract<63:56>(v2055)
  t506 = extract<55:48>(v2055)
  t507 = extract<47:40>(v2055)
  t508 = extract<39:32>(v2055)
  t509 = extract<31:24>(v2055)
  t510 = extract<23:16>(v2055)
  t511 = extract<15:8>(v2055)
  t512 = extract<63:56>(v2054)
  t513 = extract<55:48>(v2054)
  t514 = extract<47:40>(v2054)
  t515 = extract<39:32>(v2054)
  t516 = extract<31:24>(v2054)
  t517 = extract<23:16>(v2054)
  t518 = extract<15:8>(v2054)
  t519 = extract<63:56>(v2051)
  t520 = extract<55:48>(v2051)
  t521 = extract<47:40>(v2051)
  t522 = extract<39:32>(v2051)
  t523 = extract<31:24>(v2051)
  t524 = extract<23:16>(v2051)
  t525 = extract<15:8>(v2051)
  t526 = extract<63:56>(v2247)
  t527 = extract<55:48>(v2247)
  t528 = extract<47:40>(v2247)
  t529 = extract<39:32>(v2247)
  t530 = extract<31:24>(v2247)
  t531 = extract<23:16>(v2247)
  t532 = extract<15:8>(v2247)
  t533 = extract<63:56>(v2058)
  t534 = extract<55:48>(v2058)
  t535 = extract<47:40>(v2058)
  t536 = extract<39:32>(v2058)
  t537 = extract<31:24>(v2058)
  t538 = extract<23:16>(v2058)
  t539 = extract<15:8>(v2058)
  t540 = extract<63:56>(v2053)
  t541 = extract<55:48>(v2053)
  t542 = extract<47:40>(v2053)
  t543 = extract<39:32>(v2053)
  t544 = extract<31:24>(v2053)
  t545 = extract<23:16>(v2053)
  t546 = extract<15:8>(v2053)
  t547 = extract<63:56>(v2057)
  t548 = extract<55:48>(v2057)
  t549 = extract<47:40>(v2057)
  t550 = extract<39:32>(v2057)
  t551 = extract<31:24>(v2057)
  t552 = extract<23:16>(v2057)
  t553 = extract<15:8>(v2057)
  t554 = extract<63:56>(v2792)
  t555 = extract<55:48>(v2792)
  t556 = extract<47:40>(v2792)
  t557 = extract<39:32>(v2792)
  t558 = extract<31:24>(v2792)
  t559 = extract<23:16>(v2792)
  t560 = extract<15:8>(v2792)
  t561 = (v3297 - v3304)
  t562 = (extract<31:0>(v3321) & extract<31:0>(v3242))
  t563 = extract<63:56>(v3435)
  t564 = extract<55:48>(v3435)
  t565 = extract<47:40>(v3435)
  t566 = extract<39:32>(v3435)
  t567 = extract<31:24>(v3435)
  t568 = extract<23:16>(v3435)
  t569 = extract<15:8>(v3435)
  t570 = (v3634 - v3641)
  t571 = (0x1 & ((v3561 == 1) ? 0x1 : 0x0))
  t572 = zext<?>(v3662)
  t573 = (extract<31:0>(v3660) & v3663)
  t574 = extract<63:56>(v3707)
  t575 = extract<55:48>(v3707)
  t576 = extract<47:40>(v3707)
  t577 = extract<39:32>(v3707)
  t578 = extract<31:24>(v3706)
  t579 = extract<23:16>(v3706)
  t580 = extract<15:8>(v3706)
  t581 = extract<63:56>(v3736)
  t582 = extract<55:48>(v3736)
  t583 = extract<47:40>(v3736)
  t584 = extract<39:32>(v3736)
  t585 = extract<31:24>(v3736)
  t586 = extract<23:16>(v3736)
  t587 = extract<15:8>(v3736)
  t588 = extract<63:56>(v3798)
  t589 = extract<55:48>(v3798)
  t590 = extract<47:40>(v3798)
  t591 = extract<39:32>(v3798)
  t592 = extract<31:24>(v3798)
  t593 = extract<23:16>(v3798)
  t594 = extract<15:8>(v3798)
  t595 = extract<63:56>(v4329)
  t596 = extract<55:48>(v4329)
  t597 = extract<47:40>(v4329)
  t598 = extract<39:32>(v4329)
  t599 = extract<31:24>(v4329)
  t600 = extract<23:16>(v4329)
  t601 = extract<15:8>(v4329)
  t602 = extract<63:56>(v4342)
  t603 = extract<55:48>(v4342)
  t604 = extract<47:40>(v4342)
  t605 = extract<39:32>(v4342)
  t606 = extract<31:24>(v4342)
  t607 = extract<23:16>(v4342)
  t608 = extract<15:8>(v4342)
  t609 = extract<63:56>(v4623)
  t610 = extract<55:48>(v4623)
  t611 = extract<47:40>(v4623)
  t612 = extract<39:32>(v4623)
  t613 = extract<31:24>(v4623)
  t614 = extract<23:16>(v4623)
  t615 = extract<15:8>(v4623)
  t616 = extract<63:56>(v4823)
  t617 = extract<55:48>(v4823)
  t618 = extract<47:40>(v4823)
  t619 = extract<39:32>(v4823)
  t620 = extract<31:24>(v4823)
  t621 = extract<23:16>(v4823)
  t622 = extract<15:8>(v4823)
  t623 = extract<63:56>(v4858)
  t624 = extract<55:48>(v4858)
  t625 = extract<47:40>(v4858)
  t626 = extract<39:32>(v4858)
  t627 = extract<31:24>(v4858)
  t628 = extract<23:16>(v4858)
  t629 = extract<15:8>(v4858)
  t630 = extract<63:56>(v4831)
  t631 = extract<55:48>(v4831)
  t632 = extract<47:40>(v4831)
  t633 = extract<39:32>(v4831)
  t634 = extract<31:24>(v4831)
  t635 = extract<23:16>(v4831)
  t636 = extract<15:8>(v4831)
  t637 = extract<63:56>(v4966)
  t638 = extract<55:48>(v4966)
  t639 = extract<47:40>(v4966)
  t640 = extract<39:32>(v4966)
  t641 = extract<31:24>(v4966)
  t642 = extract<23:16>(v4966)
  t643 = extract<15:8>(v4966)
  t644 = extract<63:56>(v5048)
  t645 = extract<55:48>(v5048)
  t646 = extract<47:40>(v5048)
  t647 = extract<39:32>(v5048)
  t648 = extract<31:24>(v5048)
  t649 = extract<23:16>(v5048)
  t650 = extract<15:8>(v5048)
  t651 = extract<31:0>(v4893)
  t652 = extract<63:56>(v5084)
  t653 = extract<55:48>(v5084)
  t654 = extract<47:40>(v5084)
  t655 = extract<39:32>(v5084)
  t656 = extract<31:24>(v5084)
  t657 = extract<23:16>(v5084)
  t658 = extract<15:8>(v5084)
  t659 = extract<63:56>(v5146)
  t660 = extract<55:48>(v5146)
  t661 = extract<47:40>(v5146)
  t662 = extract<39:32>(v5146)
  t663 = extract<31:24>(v5146)
  t664 = extract<23:16>(v5146)
  t665 = extract<15:8>(v5146)
  t666 = extract<63:56>(v5008)
  t667 = extract<55:48>(v5008)
  t668 = extract<47:40>(v5008)
  t669 = extract<39:32>(v5008)
  t670 = extract<31:24>(v5008)
  t671 = extract<23:16>(v5008)
  t672 = extract<15:8>(v5008)
  t673 = extract<63:56>(v5313)
  t674 = extract<55:48>(v5313)
  t675 = extract<47:40>(v5313)
  t676 = extract<39:32>(v5313)
  t677 = extract<31:24>(v5313)
  t678 = extract<23:16>(v5313)
  t679 = extract<15:8>(v5313)
  t680 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v5166, v5167, v5168, v5169, v5170, v5171, v5172, v5173)
  t681 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t682 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t683 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t684 = concat(v5155, v5156, v5157, v5158, v5159, v5160, v5161, v5162, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t685 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t686 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t687 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v5093, v5094, v5095, v5096, v5097, v5098, v5099, v5100)
  t688 = concat(v5057, v5058, v5059, v5060, v5061, v5062, v5063, v5064, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t689 = concat(v4975, v4976, v4977, v4978, v4979, v4980, v4981, v4982, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t690 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v4883, v4884, v4885, v4886, v4887, v4888, v4889, v4890)
  t691 = extract<63:56>(v6296)
  t692 = extract<55:48>(v6296)
  t693 = extract<47:40>(v6296)
  t694 = extract<39:32>(v6296)
  t695 = extract<31:24>(v6296)
  t696 = extract<23:16>(v6296)
  t697 = extract<15:8>(v6296)
  t698 = extract<63:56>(v6317)
  t699 = extract<55:48>(v6317)
  t700 = extract<47:40>(v6317)
  t701 = extract<39:32>(v6317)
  t702 = extract<31:24>(v6317)
  t703 = extract<23:16>(v6317)
  t704 = extract<15:8>(v6317)
  t705 = extract<63:56>(v5451)
  t706 = extract<55:48>(v5451)
  t707 = extract<47:40>(v5451)
  t708 = extract<39:32>(v5451)
  t709 = extract<31:24>(v5451)
  t710 = extract<23:16>(v5451)
  t711 = extract<15:8>(v5451)
  t712 = (v6382 - v6393)
  t713 = extract<63:56>(v6473)
  t714 = extract<55:48>(v6473)
  t715 = extract<47:40>(v6473)
  t716 = extract<39:32>(v6473)
  t717 = extract<31:24>(v6473)
  t718 = extract<23:16>(v6473)
  t719 = extract<15:8>(v6473)
  t720 = extract<63:56>(v6531)
  t721 = extract<55:48>(v6531)
  t722 = extract<47:40>(v6531)
  t723 = extract<39:32>(v6531)
  t724 = extract<31:24>(v6531)
  t725 = extract<23:16>(v6531)
  t726 = extract<15:8>(v6531)
  t727 = extract<63:56>(v6378)
  t728 = extract<55:48>(v6378)
  t729 = extract<47:40>(v6378)
  t730 = extract<39:32>(v6378)
  t731 = extract<31:24>(v6378)
  t732 = extract<23:16>(v6378)
  t733 = extract<15:8>(v6378)
  t734 = (v6883 - v6890)
  t735 = (extract<31:0>(v6907) & extract<31:0>(v6828))
  t736 = extract<31:0>(v6382)
  t737 = (v7108 & extract<31:0>(v6410))
  t738 = extract<63:56>(v7112)
  t739 = extract<55:48>(v7112)
  t740 = extract<47:40>(v7112)
  t741 = extract<39:32>(v7112)
  t742 = extract<31:24>(v7111)
  t743 = extract<23:16>(v7111)
  t744 = extract<15:8>(v7111)
  t745 = extract<63:56>(v7021)
  t746 = extract<55:48>(v7021)
  t747 = extract<47:40>(v7021)
  t748 = extract<39:32>(v7021)
  t749 = extract<31:24>(v7021)
  t750 = extract<23:16>(v7021)
  t751 = extract<15:8>(v7021)
  t752 = (v7222 - v7229)
  t753 = ((((~(v6404) & ~(v6408)) == 1) ? 0x1 : 0x0) & ((v7149 == 1) ? 0x1 : 0x0))
  t754 = zext<?>(v7250)
  t755 = (extract<31:0>(v7248) & v7251)
  t756 = extract<63:56>(v7295)
  t757 = extract<55:48>(v7295)
  t758 = extract<47:40>(v7295)
  t759 = extract<39:32>(v7295)
  t760 = extract<31:24>(v7294)
  t761 = extract<23:16>(v7294)
  t762 = extract<15:8>(v7294)
  t763 = extract<63:56>(v7324)
  t764 = extract<55:48>(v7324)
  t765 = extract<47:40>(v7324)
  t766 = extract<39:32>(v7324)
  t767 = extract<31:24>(v7324)
  t768 = extract<23:16>(v7324)
  t769 = extract<15:8>(v7324)
  t770 = (v6382 - v7374)
  t771 = (extract<7:0>(v6382) & (((~(v7378) & ~(v7382)) == 1) ? 0x1 : 0x0))
  t772 = zext<?>(v7601)
  t773 = extract<63:56>(v7603)
  t774 = extract<55:48>(v7603)
  t775 = extract<47:40>(v7603)
  t776 = extract<39:32>(v7603)
  t777 = extract<31:24>(v7602)
  t778 = extract<23:16>(v7602)
  t779 = extract<15:8>(v7602)
  t780 = (v7687 - v7694)
  t781 = (((v7625 == 1) ? 0x1 : 0x0) & (((~(v7378) & ~(v7382)) == 1) ? 0x1 : 0x0))
  t782 = zext<?>(v7708)
  t783 = (extract<31:0>(v7706) & v7709)
  t784 = extract<63:56>(v7713)
  t785 = extract<55:48>(v7713)
  t786 = extract<47:40>(v7713)
  t787 = extract<39:32>(v7713)
  t788 = extract<31:24>(v7712)
  t789 = extract<23:16>(v7712)
  t790 = extract<15:8>(v7712)
  t791 = extract<63:56>(v7386)
  t792 = extract<55:48>(v7386)
  t793 = extract<47:40>(v7386)
  t794 = extract<39:32>(v7386)
  t795 = extract<31:24>(v7386)
  t796 = extract<23:16>(v7386)
  t797 = extract<15:8>(v7386)
  t798 = extract<63:56>(v6382)
  t799 = extract<55:48>(v6382)
  t800 = extract<47:40>(v6382)
  t801 = extract<39:32>(v6382)
  t802 = extract<31:24>(v6382)
  t803 = extract<23:16>(v6382)
  t804 = extract<15:8>(v6382)
  t805 = (v6382 - v7834)
  t806 = extract<63:56>(v7897)
  t807 = extract<55:48>(v7897)
  t808 = extract<47:40>(v7897)
  t809 = extract<39:32>(v7897)
  t810 = extract<31:24>(v7897)
  t811 = extract<23:16>(v7897)
  t812 = extract<15:8>(v7897)
  t813 = extract<63:56>(v7923)
  t814 = extract<55:48>(v7923)
  t815 = extract<47:40>(v7923)
  t816 = extract<39:32>(v7923)
  t817 = extract<31:24>(v7923)
  t818 = extract<23:16>(v7923)
  t819 = extract<15:8>(v7923)
  t820 = extract<63:56>(v7936)
  t821 = extract<55:48>(v7936)
  t822 = extract<47:40>(v7936)
  t823 = extract<39:32>(v7936)
  t824 = extract<31:24>(v7936)
  t825 = extract<23:16>(v7936)
  t826 = extract<15:8>(v7936)
  t827 = extract<63:56>(v7951)
  t828 = extract<55:48>(v7951)
  t829 = extract<47:40>(v7951)
  t830 = extract<39:32>(v7951)
  t831 = extract<31:24>(v7951)
  t832 = extract<23:16>(v7951)
  t833 = extract<15:8>(v7951)
  t834 = (extract<7:0>(v6382) & (((~(v7849) & ~(v7853)) == 1) ? 0x1 : 0x0))
  t835 = zext<?>(v8150)
  t836 = extract<63:56>(v8152)
  t837 = extract<55:48>(v8152)
  t838 = extract<47:40>(v8152)
  t839 = extract<39:32>(v8152)
  t840 = extract<31:24>(v8151)
  t841 = extract<23:16>(v8151)
  t842 = extract<15:8>(v8151)
  t843 = extract<63:56>(v8220)
  t844 = extract<55:48>(v8220)
  t845 = extract<47:40>(v8220)
  t846 = extract<39:32>(v8220)
  t847 = extract<31:24>(v8220)
  t848 = extract<23:16>(v8220)
  t849 = extract<15:8>(v8220)
  t850 = (v8253 - v8260)
  t851 = (((v8174 == 1) ? 0x1 : 0x0) & (((~(v7849) & ~(v7853)) == 1) ? 0x1 : 0x0))
  t852 = zext<?>(v8279)
  t853 = (extract<31:0>(v8277) & v8280)
  t854 = extract<63:56>(v8423)
  t855 = extract<55:48>(v8423)
  t856 = extract<47:40>(v8423)
  t857 = extract<39:32>(v8423)
  t858 = extract<31:24>(v8423)
  t859 = extract<23:16>(v8423)
  t860 = extract<15:8>(v8423)
  t861 = extract<63:56>(v8458)
  t862 = extract<55:48>(v8458)
  t863 = extract<47:40>(v8458)
  t864 = extract<39:32>(v8458)
  t865 = extract<31:24>(v8458)
  t866 = extract<23:16>(v8458)
  t867 = extract<15:8>(v8458)
  t868 = extract<63:56>(v8431)
  t869 = extract<55:48>(v8431)
  t870 = extract<47:40>(v8431)
  t871 = extract<39:32>(v8431)
  t872 = extract<31:24>(v8431)
  t873 = extract<23:16>(v8431)
  t874 = extract<15:8>(v8431)
  t875 = extract<63:56>(v8566)
  t876 = extract<55:48>(v8566)
  t877 = extract<47:40>(v8566)
  t878 = extract<39:32>(v8566)
  t879 = extract<31:24>(v8566)
  t880 = extract<23:16>(v8566)
  t881 = extract<15:8>(v8566)
  t882 = extract<63:56>(v8648)
  t883 = extract<55:48>(v8648)
  t884 = extract<47:40>(v8648)
  t885 = extract<39:32>(v8648)
  t886 = extract<31:24>(v8648)
  t887 = extract<23:16>(v8648)
  t888 = extract<15:8>(v8648)
  t889 = extract<31:0>(v8493)
  t890 = extract<63:56>(v8684)
  t891 = extract<55:48>(v8684)
  t892 = extract<47:40>(v8684)
  t893 = extract<39:32>(v8684)
  t894 = extract<31:24>(v8684)
  t895 = extract<23:16>(v8684)
  t896 = extract<15:8>(v8684)
  t897 = extract<63:56>(v8746)
  t898 = extract<55:48>(v8746)
  t899 = extract<47:40>(v8746)
  t900 = extract<39:32>(v8746)
  t901 = extract<31:24>(v8746)
  t902 = extract<23:16>(v8746)
  t903 = extract<15:8>(v8746)
  t904 = extract<63:56>(v8608)
  t905 = extract<55:48>(v8608)
  t906 = extract<47:40>(v8608)
  t907 = extract<39:32>(v8608)
  t908 = extract<31:24>(v8608)
  t909 = extract<23:16>(v8608)
  t910 = extract<15:8>(v8608)
  t911 = extract<63:56>(v8826)
  t912 = extract<55:48>(v8826)
  t913 = extract<47:40>(v8826)
  t914 = extract<39:32>(v8826)
  t915 = extract<31:24>(v8826)
  t916 = extract<23:16>(v8826)
  t917 = extract<15:8>(v8826)
  t918 = extract<63:56>(v8913)
  t919 = extract<55:48>(v8913)
  t920 = extract<47:40>(v8913)
  t921 = extract<39:32>(v8913)
  t922 = extract<31:24>(v8913)
  t923 = extract<23:16>(v8913)
  t924 = extract<15:8>(v8913)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e7f029: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18172621b: mov rbp, rsp
    rbp = v2770;

    // 0x181726225: mov rbx, qword ptr [r12 + 0x80]
    rbx = v2049;

    // 0x18172622d: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x181726235: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x181726266: mov rsi, rdx
    rsi = v2828;

    // 0x181726279: imul rdi, rax
    rdi = v2848;

    // 0x1817262be: imul rsi, rax
    rsi = v2925;

    // 0x1817262d6: mov rdi, rbx
    rdi = v2792;

    // 0x1817262d9: xor rdi, rsi
    rdi = t1;

    // 0x1817262dc: imul rdi, rsi
    rdi = t2;

    // 0x1817262e0: mov rcx, rdi
    rcx = v2975;

    // 0x1817262e3: shr rcx, 0x3c
    rcx = t3;

    // 0x1817262e7: mov rdx, rdi
    rdx = v2975;

    // 0x1817262ea: shr rdx, 0x20
    rdx = t4;

    // 0x1817262ee: shr rdx, cl
    rdx = t5;

    // 0x1817262fb: mov r9, rbx
    r9 = v2792;

    // 0x1817262fe: xor r9, r8
    r9 = t6;

    // 0x181726301: imul r9, r8
    r9 = t7;

    // 0x181726305: mov rcx, r9
    rcx = v3015;

    // 0x181726308: shr rcx, 0x3c
    rcx = t8;

    // 0x18172630c: mov r11, r9
    r11 = v3015;

    // 0x18172630f: shr r11, 0x20
    r11 = t9;

    // 0x181726313: shr r11, cl
    r11 = t10;

    // 0x181726316: xor rdx, rdi
    rdx = t11;

    // 0x181726319: imul rdx, rsi
    rdx = t12;

    // 0x18172631d: xor r11, r9
    r11 = t13;

    // 0x181726320: imul r11, r8
    r11 = t14;

    // 0x181726324: xor r11, rdx
    r11 = t15;

    // 0x181726331: add rsi, r11
    rsi = t16;

    // 0x18172633e: mov r8, rbx
    r8 = v2792;

    // 0x181726341: xor r8, rdi
    r8 = t17;

    // 0x181726344: imul r8, rdi
    r8 = t18;

    // 0x181726348: mov rcx, r8
    rcx = v3094;

    // 0x18172634b: shr rcx, 0x3c
    rcx = t19;

    // 0x18172634f: mov r9, r8
    r9 = v3094;

    // 0x181726352: shr r9, 0x20
    r9 = t20;

    // 0x181726356: shr r9, cl
    r9 = t21;

    // 0x181726359: xor r9, r8
    r9 = t22;

    // 0x18172635c: imul r9, rdi
    r9 = t23;

    // 0x181726360: xor r9, rdx
    r9 = t24;

    // 0x18172636d: xor r8, r9
    r8 = t25;

    // 0x18172637a: mov r9, rbx
    r9 = v2792;

    // 0x181726381: xor r9, rdi
    r9 = t26;

    // 0x181726384: imul r9, rdi
    r9 = t27;

    // 0x181726388: mov rcx, r9
    rcx = v3172;

    // 0x18172638b: shr rcx, 0x3c
    rcx = t28;

    // 0x18172638f: mov r11, r9
    r11 = v3172;

    // 0x181726392: shr r11, 0x20
    r11 = t29;

    // 0x181726396: shr r11, cl
    r11 = t30;

    // 0x181726399: xor r11, r9
    r11 = t31;

    // 0x18172639c: imul r11, rdi
    r11 = t32;

    // 0x1817263a0: xor r11, rdx
    r11 = t33;

    // 0x1817263ad: xor rcx, r11
    rcx = t34;

    // 0x1817263b2: or rcx, r8
    rcx = t35;

    // 0x1817263b5: sete dil
    rdi = t36;

    // 0x1817263c3: mov r9, rbx
    r9 = v2792;

    // 0x1817263c6: xor r9, r8
    r9 = t37;

    // 0x1817263c9: imul r9, r8
    r9 = t38;

    // 0x1817263cd: mov rcx, r9
    rcx = v3255;

    // 0x1817263d0: shr rcx, 0x3c
    rcx = t39;

    // 0x1817263d4: mov r11, r9
    r11 = v3255;

    // 0x1817263d7: shr r11, 0x20
    r11 = t40;

    // 0x1817263db: shr r11, cl
    r11 = t41;

    // 0x1817263de: xor r11, r9
    r11 = t42;

    // 0x1817263e1: mov r9, qword ptr [r12 + 0x38]
    r9 = v2050;

    // 0x1817263e6: imul r11, r8
    r11 = t43;

    // 0x1817263ea: xor r11, rdx
    r11 = t44;

    // 0x1817263fc: sete dl
    rdx = t45;

    // 0x1817263ff: and edx, edi
    rdx = t46;

    // 0x181726401: imul rdx, rsi
    rdx = t47;

    // 0x18172640f: mov rsi, r9
    rsi = v3291;

    // 0x181726412: xor rsi, r8
    rsi = t48;

    // 0x181726415: imul rsi, r8
    rsi = t49;

    // 0x181726419: mov rcx, rsi
    rcx = v3346;

    // 0x18172641c: shr rcx, 0x3c
    rcx = t50;

    // 0x181726420: mov rdi, rsi
    rdi = v3346;

    // 0x181726423: shr rdi, 0x20
    rdi = t51;

    // 0x181726427: mov rbx, r9
    rbx = v3291;

    // 0x18172642a: shr rdi, cl
    rdi = t52;

    // 0x18172642d: xor rdi, rsi
    rdi = t53;

    // 0x18172643a: xor r9, r11
    r9 = t54;

    // 0x18172643d: imul r9, r11
    r9 = t55;

    // 0x181726441: mov rcx, r9
    rcx = v3393;

    // 0x181726444: shr rcx, 0x3c
    rcx = t56;

    // 0x181726448: mov rsi, r9
    rsi = v3393;

    // 0x18172644b: shr rsi, 0x20
    rsi = t57;

    // 0x18172644f: shr rsi, cl
    rsi = t58;

    // 0x181726452: imul rdi, r8
    rdi = t59;

    // 0x181726456: xor rsi, r9
    rsi = t60;

    // 0x181726459: mov r8, rbx
    r8 = v3368;

    // 0x18172645c: mov r15, rbx
    r15 = v3368;

    // 0x18172645f: imul rsi, r11
    rsi = t61;

    // 0x181726463: xor rdi, rsi
    rdi = t62;

    // 0x181726470: xor r8, r9
    r8 = t63;

    // 0x181726473: imul r8, r9
    r8 = t64;

    // 0x181726477: mov rcx, r8
    rcx = v3457;

    // 0x18172647a: shr rcx, 0x3c
    rcx = t65;

    // 0x18172647e: mov r11, r8
    r11 = v3457;

    // 0x181726481: shr r11, 0x20
    r11 = t66;

    // 0x181726485: shr r11, cl
    r11 = t67;

    // 0x181726492: xor rcx, rdi
    rcx = t68;

    // 0x181726495: xor r11, r8
    r11 = t69;

    // 0x181726498: imul r11, r9
    r11 = t70;

    // 0x18172649c: xor r11, rsi
    r11 = t71;

    // 0x1817264a9: xor r8, r11
    r8 = t72;

    // 0x1817264c0: sub rdi, rdx
    rdi = t73;

    // 0x1817264c3: imul rdi, r9
    rdi = v3544;

    // 0x1817264c7: or r8, rcx
    r8 = t74;

    // 0x1817264ca: sete bl
    rbx = t75;

    // 0x1817264cd: mov r8, r15
    r8 = v3435;

    // 0x1817264de: xor r8, r9
    r8 = t76;

    // 0x1817264e1: imul r8, r9
    r8 = t77;

    // 0x1817264e5: mov rcx, r8
    rcx = v3587;

    // 0x1817264e8: shr rcx, 0x3c
    rcx = t78;

    // 0x1817264ec: mov r11, r8
    r11 = v3587;

    // 0x1817264ef: shr r11, 0x20
    r11 = t79;

    // 0x1817264f3: shr r11, cl
    r11 = t80;

    // 0x1817264f6: xor r11, r8
    r11 = t81;

    // 0x1817264f9: imul r11, r9
    r11 = t82;

    // 0x1817264fd: and al, bl
    rax = t83;

    // 0x1817264ff: xor r11, rsi
    r11 = t84;

    // 0x181726512: sete r8b
    r8 = t85;

    // 0x181726516: mov r11, r8
    r11 = v3658;

    // 0x181726519: movzx eax, al
    rax = t86;

    // 0x18172651c: mov r8, r15
    r8 = v3435;

    // 0x181726529: xor r8, r9
    r8 = t87;

    // 0x18172652c: imul r8, r9
    r8 = t88;

    // 0x181726530: mov rcx, r8
    rcx = v3677;

    // 0x181726533: shr rcx, 0x3c
    rcx = t89;

    // 0x181726537: mov rbx, r8
    rbx = v3677;

    // 0x18172653a: shr rbx, 0x20
    rbx = t90;

    // 0x18172653e: shr rbx, cl
    rbx = t91;

    // 0x181726541: and r11d, eax
    r11 = t92;

    // 0x181726548: xor rbx, r8
    rbx = t93;

    // 0x18172654b: imul rbx, r9
    rbx = t94;

    // 0x18172654f: xor rbx, rsi
    rbx = t95;

    // 0x181726556: add rdi, rdx
    rdi = t96;

    // 0x181726559: mov rax, rbx
    rax = v3736;

    // 0x18172655c: sub rax, rdi
    rax = t97;

    // 0x181726569: add r10, rax
    r10 = t98;

    // 0x18172656c: imul r10, r11
    r10 = t99;

    // 0x181726580: add r10, rdi
    r10 = t100;

    // 0x181726583: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x181726595: mov r9, r15
    r9 = v3806;

    // 0x181726598: xor r9, rdi
    r9 = v3808;

    // 0x18172659f: mov rcx, r9
    rcx = v3819;

    // 0x1817265a6: mov rsi, r9
    rsi = v3819;

    // 0x1817265ba: mov rbx, r15
    rbx = v3806;

    // 0x1817265bd: xor rbx, r11
    rbx = v3848;

    // 0x1817265c4: mov rcx, rbx
    rcx = v3859;

    // 0x1817265cb: mov rdx, rbx
    rdx = v3859;

    // 0x1817265fd: mov r9, r15
    r9 = v3806;

    // 0x181726600: xor r9, rsi
    r9 = v3926;

    // 0x181726607: mov rcx, r9
    rcx = v3937;

    // 0x18172660e: mov r11, r9
    r11 = v3937;

    // 0x18172663e: sub r9, r10
    r9 = t101;

    // 0x181726648: imul r9, rsi
    r9 = v4004;

    // 0x18172665c: mov rdi, r15
    rdi = v3806;

    // 0x18172665f: xor rdi, rsi
    rdi = v4038;

    // 0x181726666: mov rcx, rdi
    rcx = v4049;

    // 0x18172666d: mov r11, rdi
    r11 = v4049;

    // 0x18172669d: mov r8, rcx
    r8 = v4119;

    // 0x1817266ae: mov rsi, r15
    rsi = v3806;

    // 0x1817266b1: xor rsi, rax
    rsi = v4139;

    // 0x1817266b8: mov rcx, rsi
    rcx = v4150;

    // 0x1817266bf: mov r11, rsi
    r11 = v4150;

    // 0x1817266d3: mov rsi, r10
    rsi = v3798;

    // 0x1817266da: sub r11, r10
    r11 = t102;

    // 0x1817266dd: sub r11, r9
    r11 = t103;

    // 0x1817266ea: add rdi, r11
    rdi = t104;

    // 0x181726702: seta r11b
    r11 = t105;

    // 0x181726710: mov rbx, r15
    rbx = v3806;

    // 0x181726713: xor rbx, rax
    rbx = v4263;

    // 0x18172671a: mov rcx, rbx
    rcx = v4274;

    // 0x181726721: mov rdx, rbx
    rdx = v4274;

    // 0x18172672b: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x181726733: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18172673c: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x181726745: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18172675b: mov r8, qword ptr [rbp - 8]
    r8 = v2887;

    // 0x181726774: mov rbx, r15
    rbx = v3806;

    // 0x181726777: xor rbx, r10
    rbx = v4381;

    // 0x18172677e: mov rcx, rbx
    rcx = v4392;

    // 0x181726785: mov rax, rbx
    rax = v4392;

    // 0x1817267b0: mov rbx, r15
    rbx = v3806;

    // 0x1817267b3: xor rbx, rdx
    rbx = v4448;

    // 0x1817267ba: mov rcx, rbx
    rcx = v4459;

    // 0x1817267c5: mov r12, rbx
    r12 = v4459;

    // 0x1817267ec: lea rdx, [r9 + rdi]
    rdx = v4025;

    // 0x1817267f0: add rdx, rsi
    rdx = t106;

    // 0x1817267fd: sub r13, rdx
    r13 = t107;

    // 0x181726807: imul r13, rsi
    r13 = v4547;

    // 0x18172681b: mov r8, r15
    r8 = v3806;

    // 0x18172681e: xor r8, r10
    r8 = v4581;

    // 0x181726825: mov rcx, r8
    rcx = v4592;

    // 0x18172682c: mov r14, r8
    r14 = v4592;

    // 0x181726840: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2792;

    // 0x181726844: mov r12, qword ptr [rbp - 0x10]
    r12 = v2945;

    // 0x18172687d: mov rbx, r15
    rbx = v3806;

    // 0x181726880: xor rbx, r8
    rbx = v4691;

    // 0x181726887: mov rcx, rbx
    rcx = v4702;

    // 0x18172688e: mov rsi, rbx
    rsi = v4702;

    // 0x1817268a2: mov rax, rsi
    rax = v4742;

    // 0x1817268a5: sub rax, qword ptr [rbp - 0x38]
    rax = t108;

    // 0x1817268a9: sub rax, r9
    rax = t109;

    // 0x1817268ac: sub rax, rdi
    rax = v4759;

    // 0x1817268af: sub rax, r13
    rax = t110;

    // 0x1817268bc: add rdi, rax
    rdi = t111;

    // 0x1817268bf: add rdx, qword ptr [rbp - 0x20]
    rdx = t112;

    // 0x1817268c3: add rdx, r13
    rdx = t113;

    // 0x1817268d0: add rax, rdx
    rax = t114;

    // 0x1817268d7: add rax, rdi
    rax = v4811;

    // 0x1817268da: mov rdi, rax
    rdi = v4823;

    // 0x1817268eb: add rdx, qword ptr [rbp - 0x78]
    rdx = t115;

    // 0x1817268ef: mov r14, qword ptr [rbp - 0x18]
    r14 = v3524;

    // 0x1817268f3: mov rax, qword ptr [rbp - 0x70]
    rax = v3707;

    // 0x1817268f7: or r14, rax
    r14 = t116;

    // 0x1817268fe: imul rdx, rax
    rdx = t117;

    // 0x181726902: mov rcx, qword ptr [rbp - 8]
    rcx = v2673;

    // 0x181726909: mov rax, qword ptr [rbp - 0x80]
    rax = v3435;

    // 0x18172690d: mov r8, rax
    r8 = v4893;

    // 0x181726910: mov r9, qword ptr [rbp - 0x50]
    r9 = v4329;

    // 0x181726914: sub r8, r9
    r8 = t118;

    // 0x181726917: mov r10, r11
    r10 = v4684;

    // 0x18172691a: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4555;

    // 0x18172691e: or r10, rbx
    r10 = v4909;

    // 0x181726926: sub rdi, rdx
    rdi = t119;

    // 0x181726929: imul rdi, rbx
    rdi = v4920;

    // 0x181726931: or rbx, r11
    rbx = v4932;

    // 0x181726934: or rbx, r14
    rbx = t120;

    // 0x181726937: mov r13, qword ptr [rbp - 0x60]
    r13 = v4119;

    // 0x18172693b: or rbx, r13
    rbx = v4946;

    // 0x18172693e: imul r8, rbx
    r8 = t121;

    // 0x181726942: add r8, r9
    r8 = t122;

    // 0x181726953: mov r12, qword ptr [rbp - 0x48]
    r12 = v2796;

    // 0x18172695a: sub r15, r9
    r15 = t123;

    // 0x18172695d: imul r15, rbx
    r15 = t124;

    // 0x181726961: add r15, r9
    r15 = t125;

    // 0x181726964: sub r9, r8
    r9 = t126;

    // 0x181726971: add r14, r9
    r14 = t127;

    // 0x181726981: imul r14, rbx
    r14 = t128;

    // 0x181726985: add r9, r14
    r9 = t129;

    // 0x18172698c: mov r8d, eax
    r8 = t130;

    // 0x18172698f: mov r9, qword ptr [rbp - 0x30]
    r9 = v2792;

    // 0x181726993: sub r9, r8
    r9 = t131;

    // 0x181726996: imul r9, rbx
    r9 = t132;

    // 0x18172699a: add r9, r8
    r9 = t133;

    // 0x1817269b1: mov rax, qword ptr [rbp - 0x58]
    rax = v4342;

    // 0x1817269b5: sub rax, r8
    rax = t134;

    // 0x1817269c2: add r9, rax
    r9 = t135;

    // 0x1817269c5: imul r9, rbx
    r9 = t136;

    // 0x1817269d6: add rbx, r9
    rbx = t137;

    // 0x181726a1e: imul rbx, r10
    rbx = v5204;

    // 0x181726a2c: sub rsi, rdx
    rsi = t138;

    // 0x181726a2f: sub rsi, rdi
    rsi = t139;

    // 0x181726a3c: add r8, rsi
    r8 = t140;

    // 0x181726a43: mov r9, qword ptr [rbp - 0x68]
    r9 = v4316;

    // 0x181726a47: mov rax, qword ptr [rbp - 0x20]
    rax = v4303;

    // 0x181726a4e: add rax, rdx
    rax = t141;

    // 0x181726a51: add rax, rdi
    rax = t142;

    // 0x181726a5e: add rdx, rax
    rdx = t143;

    // 0x181726a61: add rdx, r8
    rdx = v5305;

    // 0x181726a6b: or r13, qword ptr [rbp - 0x28]
    r13 = v4012;

    // 0x181726a79: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4858;

    // 0x181726a7d: imul rdx, rsi
    rdx = t144;

    // 0x181726a92: imul rdi, rsi
    rdi = t145;

    // 0x181726aa0: add rsi, rdi
    rsi = t146;

    // 0x181726aa3: imul rsi, r13
    rsi = v5363;

    // 0x181726aa7: sub rdi, rsi
    rdi = t147;

    // 0x181726aaa: mov r8, rdi
    r8 = v5375;

    // 0x181726ab7: add rdi, r8
    rdi = t148;

    // 0x181726aba: imul rdi, r10
    rdi = v5387;

    // 0x181726abe: add rdx, r9
    rdx = t149;

    // 0x181726ac1: add rdx, rsi
    rdx = t150;

    // 0x181726ac4: add rdx, rdi
    rdx = t151;

    // 0x181726ad1: add rax, rdx
    rax = t152;

    // 0x181726ad4: add rax, qword ptr [rbp - 0x10]
    rax = t153;

    // 0x181726ad8: mov r12, rcx
    r12 = v4880;

    // 0x181726ae2: pop rbp
    rbp = v2057;

    // 0x180390588: mov rax, qword ptr [r12 + 0x198]
    rax = v5226;

    // 0x180390590: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5313;

    // 0x18039059f: mov rsp, r12
    rsp = v5441;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t154;
    zmm0 = t155;
    zmm0 = t156;
    zmm0 = t157;
    zmm0 = t158;
    zmm0 = t159;
    zmm0 = t160;
    zmm0 = t161;
    zmm0 = t162;
    zmm0 = t163;
    zmm0 = t164;

    // 0x1803905d6: mov r12, rsp
    r12 = v6264;

    // 0x181724a1d: mov rax, qword ptr [r12]
    rax = v4831;

    // 0x181724a2b: add rcx, rax
    rcx = t165;

    // 0x181724a3c: add rdx, rax
    rdx = t166;

    // 0x181724a47: add rcx, qword ptr [r12 + 0x50]
    rcx = t167;

    // 0x181724a56: add rax, rcx
    rax = t168;

    // 0x18172621b: mov rbp, rsp
    rbp = v6356;

    // 0x181726225: mov rbx, qword ptr [r12 + 0x80]
    rbx = v5084;

    // 0x181726235: mov r14, qword ptr [r12 + 0x198]
    r14 = v6317;

    // 0x181726247: xor r13, r14
    r13 = t169;

    // 0x181726259: seta al
    rax = t170;

    // 0x181726266: mov rsi, rdx
    rsi = v6414;

    // 0x181726269: sub rsi, r13
    rsi = t171;

    // 0x181726276: add rdi, rsi
    rdi = t172;

    // 0x181726279: imul rdi, rax
    rdi = t173;

    // 0x18172627d: add r13, rcx
    r13 = t174;

    // 0x181726280: add r13, rdi
    r13 = t175;

    // 0x18172628d: xor rsi, r14
    rsi = t176;

    // 0x18172629a: add rdi, rsi
    rdi = t177;

    // 0x1817262ab: xor rdi, r14
    rdi = t178;

    // 0x1817262ae: sub rdx, rdi
    rdx = t179;

    // 0x1817262bb: add rsi, rdx
    rsi = t180;

    // 0x1817262be: imul rsi, rax
    rsi = t181;

    // 0x1817262c2: add rdi, rcx
    rdi = t182;

    // 0x1817262c5: add rdi, rsi
    rdi = t183;

    // 0x1817262d6: mov rdi, rbx
    rdi = v6378;

    // 0x1817262d9: xor rdi, rsi
    rdi = t184;

    // 0x1817262dc: imul rdi, rsi
    rdi = t185;

    // 0x1817262e0: mov rcx, rdi
    rcx = v6561;

    // 0x1817262e3: shr rcx, 0x3c
    rcx = t186;

    // 0x1817262e7: mov rdx, rdi
    rdx = v6561;

    // 0x1817262ea: shr rdx, 0x20
    rdx = t187;

    // 0x1817262ee: shr rdx, cl
    rdx = t188;

    // 0x1817262fb: mov r9, rbx
    r9 = v6378;

    // 0x1817262fe: xor r9, r8
    r9 = t189;

    // 0x181726301: imul r9, r8
    r9 = t190;

    // 0x181726305: mov rcx, r9
    rcx = v6601;

    // 0x181726308: shr rcx, 0x3c
    rcx = t191;

    // 0x18172630c: mov r11, r9
    r11 = v6601;

    // 0x18172630f: shr r11, 0x20
    r11 = t192;

    // 0x181726313: shr r11, cl
    r11 = t193;

    // 0x181726316: xor rdx, rdi
    rdx = t194;

    // 0x181726319: imul rdx, rsi
    rdx = t195;

    // 0x18172631d: xor r11, r9
    r11 = t196;

    // 0x181726320: imul r11, r8
    r11 = t197;

    // 0x181726324: xor r11, rdx
    r11 = t198;

    // 0x181726331: add rsi, r11
    rsi = t199;

    // 0x18172633e: mov r8, rbx
    r8 = v6378;

    // 0x181726341: xor r8, rdi
    r8 = t200;

    // 0x181726344: imul r8, rdi
    r8 = t201;

    // 0x181726348: mov rcx, r8
    rcx = v6680;

    // 0x18172634b: shr rcx, 0x3c
    rcx = t202;

    // 0x18172634f: mov r9, r8
    r9 = v6680;

    // 0x181726352: shr r9, 0x20
    r9 = t203;

    // 0x181726356: shr r9, cl
    r9 = t204;

    // 0x181726359: xor r9, r8
    r9 = t205;

    // 0x18172635c: imul r9, rdi
    r9 = t206;

    // 0x181726360: xor r9, rdx
    r9 = t207;

    // 0x18172636d: xor r8, r9
    r8 = t208;

    // 0x18172637a: mov r9, rbx
    r9 = v6378;

    // 0x181726381: xor r9, rdi
    r9 = t209;

    // 0x181726384: imul r9, rdi
    r9 = t210;

    // 0x181726388: mov rcx, r9
    rcx = v6758;

    // 0x18172638b: shr rcx, 0x3c
    rcx = t211;

    // 0x18172638f: mov r11, r9
    r11 = v6758;

    // 0x181726392: shr r11, 0x20
    r11 = t212;

    // 0x181726396: shr r11, cl
    r11 = t213;

    // 0x181726399: xor r11, r9
    r11 = t214;

    // 0x18172639c: imul r11, rdi
    r11 = t215;

    // 0x1817263a0: xor r11, rdx
    r11 = t216;

    // 0x1817263ad: xor rcx, r11
    rcx = t217;

    // 0x1817263b2: or rcx, r8
    rcx = t218;

    // 0x1817263b5: sete dil
    rdi = t219;

    // 0x1817263c3: mov r9, rbx
    r9 = v6378;

    // 0x1817263c6: xor r9, r8
    r9 = t220;

    // 0x1817263c9: imul r9, r8
    r9 = t221;

    // 0x1817263cd: mov rcx, r9
    rcx = v6841;

    // 0x1817263d0: shr rcx, 0x3c
    rcx = t222;

    // 0x1817263d4: mov r11, r9
    r11 = v6841;

    // 0x1817263d7: shr r11, 0x20
    r11 = t223;

    // 0x1817263db: shr r11, cl
    r11 = t224;

    // 0x1817263de: xor r11, r9
    r11 = t225;

    // 0x1817263e1: mov r9, qword ptr [r12 + 0x38]
    r9 = v4966;

    // 0x1817263e6: imul r11, r8
    r11 = t226;

    // 0x1817263ea: xor r11, rdx
    r11 = t227;

    // 0x1817263fc: sete dl
    rdx = t228;

    // 0x1817263ff: and edx, edi
    rdx = t229;

    // 0x181726401: imul rdx, rsi
    rdx = t230;

    // 0x18172640f: mov rsi, r9
    rsi = v6877;

    // 0x181726412: xor rsi, r8
    rsi = t231;

    // 0x181726415: imul rsi, r8
    rsi = t232;

    // 0x181726419: mov rcx, rsi
    rcx = v6932;

    // 0x18172641c: shr rcx, 0x3c
    rcx = t233;

    // 0x181726420: mov rdi, rsi
    rdi = v6932;

    // 0x181726423: shr rdi, 0x20
    rdi = t234;

    // 0x181726427: mov rbx, r9
    rbx = v6877;

    // 0x18172642a: shr rdi, cl
    rdi = t235;

    // 0x18172642d: xor rdi, rsi
    rdi = t236;

    // 0x18172643a: xor r9, r11
    r9 = t237;

    // 0x18172643d: imul r9, r11
    r9 = t238;

    // 0x181726441: mov rcx, r9
    rcx = v6979;

    // 0x181726444: shr rcx, 0x3c
    rcx = t239;

    // 0x181726448: mov rsi, r9
    rsi = v6979;

    // 0x18172644b: shr rsi, 0x20
    rsi = t240;

    // 0x18172644f: shr rsi, cl
    rsi = t241;

    // 0x181726452: imul rdi, r8
    rdi = t242;

    // 0x181726456: xor rsi, r9
    rsi = t243;

    // 0x181726459: mov r8, rbx
    r8 = v6954;

    // 0x18172645c: mov r15, rbx
    r15 = v6954;

    // 0x18172645f: imul rsi, r11
    rsi = t244;

    // 0x181726463: xor rdi, rsi
    rdi = t245;

    // 0x181726470: xor r8, r9
    r8 = t246;

    // 0x181726473: imul r8, r9
    r8 = t247;

    // 0x181726477: mov rcx, r8
    rcx = v7043;

    // 0x18172647a: shr rcx, 0x3c
    rcx = t248;

    // 0x18172647e: mov r11, r8
    r11 = v7043;

    // 0x181726481: shr r11, 0x20
    r11 = t249;

    // 0x181726485: shr r11, cl
    r11 = t250;

    // 0x181726492: xor rcx, rdi
    rcx = t251;

    // 0x181726495: xor r11, r8
    r11 = t252;

    // 0x181726498: imul r11, r9
    r11 = t253;

    // 0x18172649c: xor r11, rsi
    r11 = t254;

    // 0x1817264a9: xor r8, r11
    r8 = t255;

    // 0x1817264ac: mov r9d, r14d
    r9 = t256;

    // 0x1817264af: and r9d, eax
    r9 = t257;

    // 0x1817264c0: sub rdi, rdx
    rdi = t258;

    // 0x1817264c3: imul rdi, r9
    rdi = t259;

    // 0x1817264c7: or r8, rcx
    r8 = t260;

    // 0x1817264ca: sete bl
    rbx = t261;

    // 0x1817264cd: mov r8, r15
    r8 = v7021;

    // 0x1817264de: xor r8, r9
    r8 = t262;

    // 0x1817264e1: imul r8, r9
    r8 = t263;

    // 0x1817264e5: mov rcx, r8
    rcx = v7175;

    // 0x1817264e8: shr rcx, 0x3c
    rcx = t264;

    // 0x1817264ec: mov r11, r8
    r11 = v7175;

    // 0x1817264ef: shr r11, 0x20
    r11 = t265;

    // 0x1817264f3: shr r11, cl
    r11 = t266;

    // 0x1817264f6: xor r11, r8
    r11 = t267;

    // 0x1817264f9: imul r11, r9
    r11 = t268;

    // 0x1817264fd: and al, bl
    rax = t269;

    // 0x1817264ff: xor r11, rsi
    r11 = t270;

    // 0x181726512: sete r8b
    r8 = t271;

    // 0x181726516: mov r11, r8
    r11 = v7246;

    // 0x181726519: movzx eax, al
    rax = t272;

    // 0x18172651c: mov r8, r15
    r8 = v7021;

    // 0x181726529: xor r8, r9
    r8 = t273;

    // 0x18172652c: imul r8, r9
    r8 = t274;

    // 0x181726530: mov rcx, r8
    rcx = v7265;

    // 0x181726533: shr rcx, 0x3c
    rcx = t275;

    // 0x181726537: mov rbx, r8
    rbx = v7265;

    // 0x18172653a: shr rbx, 0x20
    rbx = t276;

    // 0x18172653e: shr rbx, cl
    rbx = t277;

    // 0x181726541: and r11d, eax
    r11 = t278;

    // 0x181726548: xor rbx, r8
    rbx = t279;

    // 0x18172654b: imul rbx, r9
    rbx = t280;

    // 0x18172654f: xor rbx, rsi
    rbx = t281;

    // 0x181726556: add rdi, rdx
    rdi = t282;

    // 0x181726559: mov rax, rbx
    rax = v7324;

    // 0x18172655c: sub rax, rdi
    rax = t283;

    // 0x181726569: add r10, rax
    r10 = t284;

    // 0x18172656c: imul r10, r11
    r10 = t285;

    // 0x18172657d: seta al
    rax = t286;

    // 0x181726580: add r10, rdi
    r10 = t287;

    // 0x181726583: mov r15, qword ptr [r12 + 0x170]
    r15 = v5008;

    // 0x181726595: mov r9, r15
    r9 = v7394;

    // 0x181726598: xor r9, rdi
    r9 = t288;

    // 0x18172659b: imul r9, rdi
    r9 = t289;

    // 0x18172659f: mov rcx, r9
    rcx = v7407;

    // 0x1817265a2: shr rcx, 0x3c
    rcx = t290;

    // 0x1817265a6: mov rsi, r9
    rsi = v7407;

    // 0x1817265a9: shr rsi, 0x20
    rsi = t291;

    // 0x1817265ad: shr rsi, cl
    rsi = t292;

    // 0x1817265ba: mov rbx, r15
    rbx = v7394;

    // 0x1817265bd: xor rbx, r11
    rbx = t293;

    // 0x1817265c0: imul rbx, r11
    rbx = t294;

    // 0x1817265c4: mov rcx, rbx
    rcx = v7447;

    // 0x1817265c7: shr rcx, 0x3c
    rcx = t295;

    // 0x1817265cb: mov rdx, rbx
    rdx = v7447;

    // 0x1817265ce: shr rdx, 0x20
    rdx = t296;

    // 0x1817265d2: shr rdx, cl
    rdx = t297;

    // 0x1817265d5: xor rsi, r9
    rsi = t298;

    // 0x1817265d8: imul rsi, rdi
    rsi = t299;

    // 0x1817265dc: xor rdx, rbx
    rdx = t300;

    // 0x1817265df: imul rdx, r11
    rdx = t301;

    // 0x1817265e3: xor rsi, rdx
    rsi = t302;

    // 0x1817265f0: xor rdi, rsi
    rdi = t303;

    // 0x1817265fd: mov r9, r15
    r9 = v7394;

    // 0x181726600: xor r9, rsi
    r9 = t304;

    // 0x181726603: imul r9, rsi
    r9 = t305;

    // 0x181726607: mov rcx, r9
    rcx = v7525;

    // 0x18172660a: shr rcx, 0x3c
    rcx = t306;

    // 0x18172660e: mov r11, r9
    r11 = v7525;

    // 0x181726611: shr r11, 0x20
    r11 = t307;

    // 0x181726615: shr r11, cl
    r11 = t308;

    // 0x181726618: xor r11, r9
    r11 = t309;

    // 0x18172661b: imul r11, rsi
    r11 = t310;

    // 0x18172661f: xor r11, rdx
    r11 = t311;

    // 0x18172662c: xor rcx, r11
    rcx = t312;

    // 0x18172662f: mov ebx, r14d
    rbx = t313;

    // 0x181726632: and bl, al
    rbx = t314;

    // 0x18172663e: sub r9, r10
    r9 = t315;

    // 0x181726641: movzx esi, bl
    rsi = t316;

    // 0x181726648: imul r9, rsi
    r9 = t317;

    // 0x18172664c: or rcx, rdi
    rcx = t318;

    // 0x18172664f: sete bl
    rbx = t319;

    // 0x18172665c: mov rdi, r15
    rdi = v7394;

    // 0x18172665f: xor rdi, rsi
    rdi = t320;

    // 0x181726662: imul rdi, rsi
    rdi = t321;

    // 0x181726666: mov rcx, rdi
    rcx = v7640;

    // 0x181726669: shr rcx, 0x3c
    rcx = t322;

    // 0x18172666d: mov r11, rdi
    r11 = v7640;

    // 0x181726670: shr r11, 0x20
    r11 = t323;

    // 0x181726674: shr r11, cl
    r11 = t324;

    // 0x181726677: xor r11, rdi
    r11 = t325;

    // 0x18172667a: imul r11, rsi
    r11 = t326;

    // 0x18172667e: and bl, al
    rbx = t327;

    // 0x181726680: xor r11, rdx
    r11 = t328;

    // 0x181726695: sete cl
    rcx = t329;

    // 0x181726698: movzx eax, bl
    rax = t330;

    // 0x18172669b: and ecx, eax
    rcx = t331;

    // 0x18172669d: mov r8, rcx
    r8 = v7713;

    // 0x1817266ae: mov rsi, r15
    rsi = v7394;

    // 0x1817266b1: xor rsi, rax
    rsi = t332;

    // 0x1817266b4: imul rsi, rax
    rsi = t333;

    // 0x1817266b8: mov rcx, rsi
    rcx = v7744;

    // 0x1817266bb: shr rcx, 0x3c
    rcx = t334;

    // 0x1817266bf: mov r11, rsi
    r11 = v7744;

    // 0x1817266c2: shr r11, 0x20
    r11 = t335;

    // 0x1817266c6: shr r11, cl
    r11 = t336;

    // 0x1817266c9: xor r11, rsi
    r11 = t337;

    // 0x1817266cc: imul r11, rax
    r11 = t338;

    // 0x1817266d0: xor r11, rdx
    r11 = t339;

    // 0x1817266d3: mov rsi, r10
    rsi = v7386;

    // 0x1817266da: sub r11, r10
    r11 = t340;

    // 0x1817266dd: sub r11, r9
    r11 = t341;

    // 0x1817266ea: add rdi, r11
    rdi = t342;

    // 0x1817266ed: imul rdi, r8
    rdi = t343;

    // 0x181726702: seta r11b
    r11 = t344;

    // 0x181726710: mov rbx, r15
    rbx = v7394;

    // 0x181726713: xor rbx, rax
    rbx = t345;

    // 0x181726716: imul rbx, rax
    rbx = t346;

    // 0x18172671a: mov rcx, rbx
    rcx = v7868;

    // 0x18172671d: shr rcx, 0x3c
    rcx = t347;

    // 0x181726721: mov rdx, rbx
    rdx = v7868;

    // 0x181726724: shr rdx, 0x20
    rdx = t348;

    // 0x181726728: shr rdx, cl
    rdx = t349;

    // 0x18172672b: mov rcx, qword ptr [r12]
    rcx = v6296;

    // 0x18172673c: mov rcx, qword ptr [r12 + 0x78]
    rcx = v5048;

    // 0x181726745: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v5146;

    // 0x18172675b: mov r8, qword ptr [rbp - 8]
    r8 = v6473;

    // 0x181726763: xor rdx, rbx
    rdx = t350;

    // 0x181726766: imul rdx, rax
    rdx = t351;

    // 0x181726774: mov rbx, r15
    rbx = v7394;

    // 0x181726777: xor rbx, r10
    rbx = t352;

    // 0x18172677a: imul rbx, r10
    rbx = t353;

    // 0x18172677e: mov rcx, rbx
    rcx = v7986;

    // 0x181726781: shr rcx, 0x3c
    rcx = t354;

    // 0x181726785: mov rax, rbx
    rax = v7986;

    // 0x181726788: shr rax, 0x20
    rax = t355;

    // 0x18172678c: shr rax, cl
    rax = t356;

    // 0x18172678f: xor rax, rbx
    rax = t357;

    // 0x181726792: imul rax, r10
    rax = t358;

    // 0x181726796: xor rdx, rax
    rdx = t359;

    // 0x1817267a3: xor r10, rdx
    r10 = t360;

    // 0x1817267b0: mov rbx, r15
    rbx = v7394;

    // 0x1817267b3: xor rbx, rdx
    rbx = t361;

    // 0x1817267b6: imul rbx, rdx
    rbx = t362;

    // 0x1817267ba: mov rcx, rbx
    rcx = v8053;

    // 0x1817267bd: shr rcx, 0x3c
    rcx = t363;

    // 0x1817267c5: mov r12, rbx
    r12 = v8053;

    // 0x1817267c8: shr r12, 0x20
    r12 = t364;

    // 0x1817267cc: shr r12, cl
    r12 = t365;

    // 0x1817267cf: xor r12, rbx
    r12 = t366;

    // 0x1817267d2: imul r12, rdx
    r12 = t367;

    // 0x1817267d6: xor r12, rax
    r12 = t368;

    // 0x1817267e3: xor rcx, r12
    rcx = t369;

    // 0x1817267e6: mov ebx, r14d
    rbx = t370;

    // 0x1817267e9: and bl, r11b
    rbx = t371;

    // 0x1817267ec: lea rdx, [r9 + rdi]
    rdx = t372;

    // 0x1817267f0: add rdx, rsi
    rdx = t373;

    // 0x1817267fd: sub r13, rdx
    r13 = t374;

    // 0x181726800: movzx esi, bl
    rsi = t375;

    // 0x181726807: imul r13, rsi
    r13 = t376;

    // 0x18172680b: or rcx, r10
    rcx = t377;

    // 0x18172680e: sete bl
    rbx = t378;

    // 0x18172681b: mov r8, r15
    r8 = v7394;

    // 0x18172681e: xor r8, r10
    r8 = t379;

    // 0x181726821: imul r8, r10
    r8 = t380;

    // 0x181726825: mov rcx, r8
    rcx = v8189;

    // 0x181726828: shr rcx, 0x3c
    rcx = t381;

    // 0x18172682c: mov r14, r8
    r14 = v8189;

    // 0x18172682f: shr r14, 0x20
    r14 = t382;

    // 0x181726833: shr r14, cl
    r14 = t383;

    // 0x181726840: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6378;

    // 0x181726844: mov r12, qword ptr [rbp - 0x10]
    r12 = v6531;

    // 0x18172684c: xor r14, r8
    r14 = t384;

    // 0x18172684f: imul r14, r10
    r14 = t385;

    // 0x181726853: and bl, r11b
    rbx = t386;

    // 0x181726856: xor r14, rax
    r14 = t387;

    // 0x181726869: sete r11b
    r11 = t388;

    // 0x18172686d: movzx ecx, bl
    rcx = t389;

    // 0x181726870: and r11d, ecx
    r11 = t390;

    // 0x18172687d: mov rbx, r15
    rbx = v7394;

    // 0x181726880: xor rbx, r8
    rbx = t391;

    // 0x181726883: imul rbx, r8
    rbx = t392;

    // 0x181726887: mov rcx, rbx
    rcx = v8302;

    // 0x18172688a: shr rcx, 0x3c
    rcx = t393;

    // 0x18172688e: mov rsi, rbx
    rsi = v8302;

    // 0x181726891: shr rsi, 0x20
    rsi = t394;

    // 0x181726895: shr rsi, cl
    rsi = t395;

    // 0x181726898: xor rsi, rbx
    rsi = t396;

    // 0x18172689b: imul rsi, r8
    rsi = t397;

    // 0x18172689f: xor rsi, rax
    rsi = t398;

    // 0x1817268a2: mov rax, rsi
    rax = v8342;

    // 0x1817268a5: sub rax, qword ptr [rbp - 0x38]
    rax = t399;

    // 0x1817268a9: sub rax, r9
    rax = t400;

    // 0x1817268ac: sub rax, rdi
    rax = t401;

    // 0x1817268af: sub rax, r13
    rax = t402;

    // 0x1817268bc: add rdi, rax
    rdi = t403;

    // 0x1817268bf: add rdx, qword ptr [rbp - 0x20]
    rdx = t404;

    // 0x1817268c3: add rdx, r13
    rdx = t405;

    // 0x1817268d0: add rax, rdx
    rax = t406;

    // 0x1817268d3: imul rdi, r11
    rdi = t407;

    // 0x1817268d7: add rax, rdi
    rax = t408;

    // 0x1817268da: mov rdi, rax
    rdi = v8423;

    // 0x1817268eb: add rdx, qword ptr [rbp - 0x78]
    rdx = t409;

    // 0x1817268ef: mov r14, qword ptr [rbp - 0x18]
    r14 = v7112;

    // 0x1817268f3: mov rax, qword ptr [rbp - 0x70]
    rax = v7295;

    // 0x1817268f7: or r14, rax
    r14 = t410;

    // 0x1817268fe: imul rdx, rax
    rdx = t411;

    // 0x181726902: mov rcx, qword ptr [rbp - 8]
    rcx = v6273;

    // 0x181726909: mov rax, qword ptr [rbp - 0x80]
    rax = v7021;

    // 0x18172690d: mov r8, rax
    r8 = v8493;

    // 0x181726910: mov r9, qword ptr [rbp - 0x50]
    r9 = v7923;

    // 0x181726914: sub r8, r9
    r8 = t412;

    // 0x181726917: mov r10, r11
    r10 = v8284;

    // 0x18172691a: mov rbx, qword ptr [rbp - 0x40]
    rbx = v8152;

    // 0x18172691e: or r10, rbx
    r10 = t413;

    // 0x181726926: sub rdi, rdx
    rdi = t414;

    // 0x181726929: imul rdi, rbx
    rdi = t415;

    // 0x18172692d: or rbx, qword ptr [rbp - 0x28]
    rbx = t416;

    // 0x181726931: or rbx, r11
    rbx = t417;

    // 0x181726934: or rbx, r14
    rbx = t418;

    // 0x181726937: mov r13, qword ptr [rbp - 0x60]
    r13 = v7713;

    // 0x18172693b: or rbx, r13
    rbx = t419;

    // 0x18172693e: imul r8, rbx
    r8 = t420;

    // 0x181726942: add r8, r9
    r8 = t421;

    // 0x181726953: mov r12, qword ptr [rbp - 0x48]
    r12 = v6382;

    // 0x181726957: xor r8, r12
    r8 = t422;

    // 0x18172695a: sub r15, r9
    r15 = t423;

    // 0x18172695d: imul r15, rbx
    r15 = t424;

    // 0x181726961: add r15, r9
    r15 = t425;

    // 0x181726964: sub r9, r8
    r9 = t426;

    // 0x181726971: add r14, r9
    r14 = t427;

    // 0x18172697e: add r9, r8
    r9 = t428;

    // 0x181726981: imul r14, rbx
    r14 = t429;

    // 0x181726985: add r9, r14
    r9 = t430;

    // 0x18172698c: mov r8d, eax
    r8 = t431;

    // 0x18172698f: mov r9, qword ptr [rbp - 0x30]
    r9 = v6378;

    // 0x181726993: sub r9, r8
    r9 = t432;

    // 0x181726996: imul r9, rbx
    r9 = t433;

    // 0x18172699a: add r9, r8
    r9 = t434;

    // 0x1817269ae: xor r8, r12
    r8 = t435;

    // 0x1817269b1: mov rax, qword ptr [rbp - 0x58]
    rax = v7936;

    // 0x1817269b5: sub rax, r8
    rax = t436;

    // 0x1817269c2: add r9, rax
    r9 = t437;

    // 0x1817269c5: imul r9, rbx
    r9 = t438;

    // 0x1817269d3: add rbx, r8
    rbx = t439;

    // 0x1817269d6: add rbx, r9
    rbx = t440;

    // 0x1817269f1: xor r8, r12
    r8 = t441;

    // 0x1817269fe: xor r9, r12
    r9 = t442;

    // 0x181726a01: sub r9, r8
    r9 = t443;

    // 0x181726a0e: add rbx, r9
    rbx = t444;

    // 0x181726a1b: add r9, r8
    r9 = t445;

    // 0x181726a1e: imul rbx, r10
    rbx = t446;

    // 0x181726a22: add r9, rbx
    r9 = t447;

    // 0x181726a2c: sub rsi, rdx
    rsi = t448;

    // 0x181726a2f: sub rsi, rdi
    rsi = t449;

    // 0x181726a3c: add r8, rsi
    r8 = t450;

    // 0x181726a3f: imul r8, r11
    r8 = t451;

    // 0x181726a43: mov r9, qword ptr [rbp - 0x68]
    r9 = v7910;

    // 0x181726a47: mov rax, qword ptr [rbp - 0x20]
    rax = v7897;

    // 0x181726a4b: add rax, r9
    rax = t452;

    // 0x181726a4e: add rax, rdx
    rax = t453;

    // 0x181726a51: add rax, rdi
    rax = t454;

    // 0x181726a5e: add rdx, rax
    rdx = t455;

    // 0x181726a61: add rdx, r8
    rdx = t456;

    // 0x181726a6b: or r13, qword ptr [rbp - 0x28]
    r13 = t457;

    // 0x181726a79: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8458;

    // 0x181726a7d: imul rdx, rsi
    rdx = t458;

    // 0x181726a92: imul rdi, rsi
    rdi = t459;

    // 0x181726aa0: add rsi, rdi
    rsi = t460;

    // 0x181726aa3: imul rsi, r13
    rsi = t461;

    // 0x181726aa7: sub rdi, rsi
    rdi = t462;

    // 0x181726aaa: mov r8, rdi
    r8 = v8975;

    // 0x181726ab7: add rdi, r8
    rdi = t463;

    // 0x181726aba: imul rdi, r10
    rdi = t464;

    // 0x181726abe: add rdx, r9
    rdx = t465;

    // 0x181726ac1: add rdx, rsi
    rdx = t466;

    // 0x181726ac4: add rdx, rdi
    rdx = t467;

    // 0x181726ad1: add rax, rdx
    rax = t468;

    // 0x181726ad4: add rax, qword ptr [rbp - 0x10]
    rax = t469;

    // 0x181726ad8: mov r12, rcx
    r12 = v8480;

    // 0x181726ae2: pop rbp
    rbp = v5451;

    // 0x1803f0a4b: mov rsp, r12
    rsp = v9041;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8566;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8648;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8684;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8746;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v8608;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803f0a5b: ret
    rsp = 0x7fff001ff040;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t470;
    *(uint8_t*)0x7fff001fee4e = t471;
    *(uint8_t*)0x7fff001fee4d = t472;
    *(uint8_t*)0x7fff001fee4c = t473;
    *(uint8_t*)0x7fff001fee4b = t474;
    *(uint8_t*)0x7fff001fee4a = t475;
    *(uint8_t*)0x7fff001fee49 = t476;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t477;
    *(uint8_t*)0x7fff001fee7e = t478;
    *(uint8_t*)0x7fff001fee7d = t479;
    *(uint8_t*)0x7fff001fee7c = t480;
    *(uint8_t*)0x7fff001fee7b = t481;
    *(uint8_t*)0x7fff001fee7a = t482;
    *(uint8_t*)0x7fff001fee79 = t483;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t484;
    *(uint8_t*)0x7fff001fee26 = t485;
    *(uint8_t*)0x7fff001fee25 = t486;
    *(uint8_t*)0x7fff001fee24 = t487;
    *(uint8_t*)0x7fff001fee23 = t488;
    *(uint8_t*)0x7fff001fee22 = t489;
    *(uint8_t*)0x7fff001fee21 = t490;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t491;
    *(uint8_t*)0x7fff001feebe = t492;
    *(uint8_t*)0x7fff001feebd = t493;
    *(uint8_t*)0x7fff001feebc = t494;
    *(uint8_t*)0x7fff001feebb = t495;
    *(uint8_t*)0x7fff001feeba = t496;
    *(uint8_t*)0x7fff001feeb9 = t497;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t498;
    *(uint8_t*)0x7fff001feec6 = t499;
    *(uint8_t*)0x7fff001feec5 = t500;
    *(uint8_t*)0x7fff001feec4 = t501;
    *(uint8_t*)0x7fff001feec3 = t502;
    *(uint8_t*)0x7fff001feec2 = t503;
    *(uint8_t*)0x7fff001feec1 = t504;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t505;
    *(uint8_t*)0x7fff001feee6 = t506;
    *(uint8_t*)0x7fff001feee5 = t507;
    *(uint8_t*)0x7fff001feee4 = t508;
    *(uint8_t*)0x7fff001feee3 = t509;
    *(uint8_t*)0x7fff001feee2 = t510;
    *(uint8_t*)0x7fff001feee1 = t511;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t512;
    *(uint8_t*)0x7fff001feefe = t513;
    *(uint8_t*)0x7fff001feefd = t514;
    *(uint8_t*)0x7fff001feefc = t515;
    *(uint8_t*)0x7fff001feefb = t516;
    *(uint8_t*)0x7fff001feefa = t517;
    *(uint8_t*)0x7fff001feef9 = t518;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t519;
    *(uint8_t*)0x7fff001fef0e = t520;
    *(uint8_t*)0x7fff001fef0d = t521;
    *(uint8_t*)0x7fff001fef0c = t522;
    *(uint8_t*)0x7fff001fef0b = t523;
    *(uint8_t*)0x7fff001fef0a = t524;
    *(uint8_t*)0x7fff001fef09 = t525;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t526;
    *(uint8_t*)0x7fff001fef36 = t527;
    *(uint8_t*)0x7fff001fef35 = t528;
    *(uint8_t*)0x7fff001fef34 = t529;
    *(uint8_t*)0x7fff001fef33 = t530;
    *(uint8_t*)0x7fff001fef32 = t531;
    *(uint8_t*)0x7fff001fef31 = t532;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t533;
    *(uint8_t*)0x7fff001fef66 = t534;
    *(uint8_t*)0x7fff001fef65 = t535;
    *(uint8_t*)0x7fff001fef64 = t536;
    *(uint8_t*)0x7fff001fef63 = t537;
    *(uint8_t*)0x7fff001fef62 = t538;
    *(uint8_t*)0x7fff001fef61 = t539;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t540;
    *(uint8_t*)0x7fff001fef7e = t541;
    *(uint8_t*)0x7fff001fef7d = t542;
    *(uint8_t*)0x7fff001fef7c = t543;
    *(uint8_t*)0x7fff001fef7b = t544;
    *(uint8_t*)0x7fff001fef7a = t545;
    *(uint8_t*)0x7fff001fef79 = t546;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t547;
    *(uint8_t*)0x7fff001fefbe = t548;
    *(uint8_t*)0x7fff001fefbd = t549;
    *(uint8_t*)0x7fff001fefbc = t550;
    *(uint8_t*)0x7fff001fefbb = t551;
    *(uint8_t*)0x7fff001fefba = t552;
    *(uint8_t*)0x7fff001fefb9 = t553;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x18040969b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e7f03a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e7f04b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18172621a: push rbp
    *(uint8_t*)0x7fff001fee37 = t547;
    *(uint8_t*)0x7fff001fee36 = t548;
    *(uint8_t*)0x7fff001fee35 = t549;
    *(uint8_t*)0x7fff001fee34 = t550;
    *(uint8_t*)0x7fff001fee33 = t551;
    *(uint8_t*)0x7fff001fee32 = t552;
    *(uint8_t*)0x7fff001fee31 = t553;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181726256: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x67ad5782e469b93e;

    // 0x18172629d: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2887;

    // 0x1817262c8: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2945;

    // 0x18172637d: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t554;
    *(uint8_t*)0x7fff001fee06 = t555;
    *(uint8_t*)0x7fff001fee05 = t556;
    *(uint8_t*)0x7fff001fee04 = t557;
    *(uint8_t*)0x7fff001fee03 = t558;
    *(uint8_t*)0x7fff001fee02 = t559;
    *(uint8_t*)0x7fff001fee01 = t560;
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x1817263f9: cmp r11, rcx
    *(bytes<0>*)<sym> = t561;

    // 0x1817263ff: and edx, edi
    *(bytes<0>*)<sym> = t562;

    // 0x1817264b2: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3524;

    // 0x1817264d0: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t563;
    *(uint8_t*)0x7fff001fedb6 = t564;
    *(uint8_t*)0x7fff001fedb5 = t565;
    *(uint8_t*)0x7fff001fedb4 = t566;
    *(uint8_t*)0x7fff001fedb3 = t567;
    *(uint8_t*)0x7fff001fedb2 = t568;
    *(uint8_t*)0x7fff001fedb1 = t569;
    *(uint64_t*)0x7fff001fedb0 = v3435;

    // 0x18172650f: cmp r11, rcx
    *(bytes<0>*)<sym> = t570;

    // 0x181726519: movzx eax, al
    *(bytes<0>*)<sym> = t571;
    *(bytes<0>*)<sym> = t572;

    // 0x181726541: and r11d, eax
    *(bytes<0>*)<sym> = t573;

    // 0x181726544: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t574;
    *(uint8_t*)0x7fff001fedc6 = t575;
    *(uint8_t*)0x7fff001fedc5 = t576;
    *(uint8_t*)0x7fff001fedc4 = t577;
    *(uint8_t*)0x7fff001fedc3 = t578;
    *(uint8_t*)0x7fff001fedc2 = t579;
    *(uint8_t*)0x7fff001fedc1 = t580;
    *(uint64_t*)0x7fff001fedc0 = v3707;

    // 0x181726552: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t581;
    *(uint8_t*)0x7fff001fedbe = t582;
    *(uint8_t*)0x7fff001fedbd = t583;
    *(uint8_t*)0x7fff001fedbc = t584;
    *(uint8_t*)0x7fff001fedbb = t585;
    *(uint8_t*)0x7fff001fedba = t586;
    *(uint8_t*)0x7fff001fedb9 = t587;
    *(uint64_t*)0x7fff001fedb8 = v3736;

    // 0x18172657a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x366b1c156690ca48;

    // 0x181726644: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4012;

    // 0x18172668d: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4821fb60a156f2c2;

    // 0x1817266a0: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4119;

    // 0x1817266d6: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t588;
    *(uint8_t*)0x7fff001fedfe = t589;
    *(uint8_t*)0x7fff001fedfd = t590;
    *(uint8_t*)0x7fff001fedfc = t591;
    *(uint8_t*)0x7fff001fedfb = t592;
    *(uint8_t*)0x7fff001fedfa = t593;
    *(uint8_t*)0x7fff001fedf9 = t594;
    *(uint64_t*)0x7fff001fedf8 = v3798;

    // 0x1817266fb: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v2796;

    // 0x1817266ff: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3588712fbb598bec;

    // 0x18172672f: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4303;

    // 0x181726738: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x7f;
    *(uint8_t*)0x7fff001fedca = 0xff;
    *(uint8_t*)0x7fff001fedc9 = 0xb6;
    *(uint64_t*)0x7fff001fedc8 = v4316;

    // 0x181726741: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t595;
    *(uint8_t*)0x7fff001fede6 = t596;
    *(uint8_t*)0x7fff001fede5 = t597;
    *(uint8_t*)0x7fff001fede4 = t598;
    *(uint8_t*)0x7fff001fede3 = t599;
    *(uint8_t*)0x7fff001fede2 = t600;
    *(uint8_t*)0x7fff001fede1 = t601;
    *(uint64_t*)0x7fff001fede0 = v4329;

    // 0x18172674d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t602;
    *(uint8_t*)0x7fff001fedde = t603;
    *(uint8_t*)0x7fff001feddd = t604;
    *(uint8_t*)0x7fff001feddc = t605;
    *(uint8_t*)0x7fff001feddb = t606;
    *(uint8_t*)0x7fff001fedda = t607;
    *(uint8_t*)0x7fff001fedd9 = t608;
    *(uint64_t*)0x7fff001fedd8 = v4342;

    // 0x18172675f: mov qword ptr [rcx + r13], r8
    *(uint64_t*)0x7fff001feda8 = v4357;

    // 0x1817267c1: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v2673;

    // 0x181726803: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4555;

    // 0x181726848: mov qword ptr [rcx + r12], rsi
    *(uint8_t*)0x7fff001fedaf = t609;
    *(uint8_t*)0x7fff001fedae = t610;
    *(uint8_t*)0x7fff001fedad = t611;
    *(uint8_t*)0x7fff001fedac = t612;
    *(uint8_t*)0x7fff001fedab = t613;
    *(uint8_t*)0x7fff001fedaa = t614;
    *(uint8_t*)0x7fff001feda9 = t615;
    *(uint64_t*)0x7fff001feda8 = v4623;

    // 0x181726866: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xad653260b66c368e;

    // 0x1817268dd: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t616;
    *(uint8_t*)0x7fff001fee26 = t617;
    *(uint8_t*)0x7fff001fee25 = t618;
    *(uint8_t*)0x7fff001fee24 = t619;
    *(uint8_t*)0x7fff001fee23 = t620;
    *(uint8_t*)0x7fff001fee22 = t621;
    *(uint8_t*)0x7fff001fee21 = t622;
    *(uint64_t*)0x7fff001fee20 = v4823;

    // 0x1817268fa: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t623;
    *(uint8_t*)0x7fff001fee1e = t624;
    *(uint8_t*)0x7fff001fee1d = t625;
    *(uint8_t*)0x7fff001fee1c = t626;
    *(uint8_t*)0x7fff001fee1b = t627;
    *(uint8_t*)0x7fff001fee1a = t628;
    *(uint8_t*)0x7fff001fee19 = t629;
    *(uint64_t*)0x7fff001fee18 = v4858;

    // 0x181726906: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = t630;
    *(uint8_t*)0x7fff001fee46 = t631;
    *(uint8_t*)0x7fff001fee45 = t632;
    *(uint8_t*)0x7fff001fee44 = t633;
    *(uint8_t*)0x7fff001fee43 = t634;
    *(uint8_t*)0x7fff001fee42 = t635;
    *(uint8_t*)0x7fff001fee41 = t636;
    *(uint64_t*)0x7fff001fee40 = v4831;

    // 0x181726945: mov qword ptr [rcx + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t637;
    *(uint8_t*)0x7fff001fee7e = t638;
    *(uint8_t*)0x7fff001fee7d = t639;
    *(uint8_t*)0x7fff001fee7c = t640;
    *(uint8_t*)0x7fff001fee7b = t641;
    *(uint8_t*)0x7fff001fee7a = t642;
    *(uint8_t*)0x7fff001fee79 = t643;
    *(uint64_t*)0x7fff001fee78 = v4966;

    // 0x181726988: mov qword ptr [rcx + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t644;
    *(uint8_t*)0x7fff001feebe = t645;
    *(uint8_t*)0x7fff001feebd = t646;
    *(uint8_t*)0x7fff001feebc = t647;
    *(uint8_t*)0x7fff001feebb = t648;
    *(uint8_t*)0x7fff001feeba = t649;
    *(uint8_t*)0x7fff001feeb9 = t650;
    *(uint64_t*)0x7fff001feeb8 = v5048;

    // 0x18172698c: mov r8d, eax
    *(bytes<0>*)<sym> = t651;

    // 0x18172699d: mov qword ptr [rcx + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t652;
    *(uint8_t*)0x7fff001feec6 = t653;
    *(uint8_t*)0x7fff001feec5 = t654;
    *(uint8_t*)0x7fff001feec4 = t655;
    *(uint8_t*)0x7fff001feec3 = t656;
    *(uint8_t*)0x7fff001feec2 = t657;
    *(uint8_t*)0x7fff001feec1 = t658;
    *(uint64_t*)0x7fff001feec0 = v5084;

    // 0x1817269d9: mov qword ptr [rcx + 0xc8], rbx
    *(uint8_t*)0x7fff001fef0f = t659;
    *(uint8_t*)0x7fff001fef0e = t660;
    *(uint8_t*)0x7fff001fef0d = t661;
    *(uint8_t*)0x7fff001fef0c = t662;
    *(uint8_t*)0x7fff001fef0b = t663;
    *(uint8_t*)0x7fff001fef0a = t664;
    *(uint8_t*)0x7fff001fef09 = t665;
    *(uint64_t*)0x7fff001fef08 = v5146;

    // 0x1817269e0: mov qword ptr [rcx + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t666;
    *(uint8_t*)0x7fff001fefb6 = t667;
    *(uint8_t*)0x7fff001fefb5 = t668;
    *(uint8_t*)0x7fff001fefb4 = t669;
    *(uint8_t*)0x7fff001fefb3 = t670;
    *(uint8_t*)0x7fff001fefb2 = t671;
    *(uint8_t*)0x7fff001fefb1 = t672;
    *(uint64_t*)0x7fff001fefb0 = v5008;

    // 0x181726a25: mov qword ptr [rcx + 0x198], r9
    *(uint64_t*)0x7fff001fefd8 = v5226;

    // 0x181726a64: mov qword ptr [rcx + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t673;
    *(uint8_t*)0x7fff001fefe6 = t674;
    *(uint8_t*)0x7fff001fefe5 = t675;
    *(uint8_t*)0x7fff001fefe4 = t676;
    *(uint8_t*)0x7fff001fefe3 = t677;
    *(uint8_t*)0x7fff001fefe2 = t678;
    *(uint8_t*)0x7fff001fefe1 = t679;
    *(uint64_t*)0x7fff001fefe0 = v5313;

    // 0x1803905a6: test rax, rax
    *(bytes<0>*)<sym> = v5455;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x380000000000000000;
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

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t680;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2633;
    *(uint8_t*)0x7fff001feff6 = v2634;
    *(uint8_t*)0x7fff001feff5 = v2635;
    *(uint8_t*)0x7fff001feff4 = v2636;
    *(uint8_t*)0x7fff001feff3 = v2637;
    *(uint8_t*)0x7fff001feff2 = v2638;
    *(uint8_t*)0x7fff001feff1 = v2639;
    *(uint8_t*)0x7fff001feff0 = v2640;
    *(uint8_t*)0x7fff001fefef = v5166;
    *(uint8_t*)0x7fff001fefee = v5167;
    *(uint8_t*)0x7fff001fefed = v5168;
    *(uint8_t*)0x7fff001fefec = v5169;
    *(uint8_t*)0x7fff001fefeb = v5170;
    *(uint8_t*)0x7fff001fefea = v5171;
    *(uint8_t*)0x7fff001fefe9 = v5172;
    *(uint128_t*)0x7fff001fefe8 = v5541;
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

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t681;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2554;
    *(uint8_t*)0x7fff001fefb6 = v2555;
    *(uint8_t*)0x7fff001fefb5 = v2556;
    *(uint8_t*)0x7fff001fefb4 = v2557;
    *(uint8_t*)0x7fff001fefb3 = v2558;
    *(uint8_t*)0x7fff001fefb2 = v2559;
    *(uint8_t*)0x7fff001fefb1 = v2560;
    *(uint8_t*)0x7fff001fefaf = v2535;
    *(uint8_t*)0x7fff001fefae = v2536;
    *(uint8_t*)0x7fff001fefad = v2537;
    *(uint8_t*)0x7fff001fefac = v2538;
    *(uint8_t*)0x7fff001fefab = v2539;
    *(uint8_t*)0x7fff001fefaa = v2540;
    *(uint8_t*)0x7fff001fefa9 = v2541;
    *(uint128_t*)0x7fff001fefa8 = v5662;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t682;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2543;
    *(uint8_t*)0x7fff001fefa6 = v2544;
    *(uint8_t*)0x7fff001fefa5 = v2545;
    *(uint8_t*)0x7fff001fefa4 = v2546;
    *(uint8_t*)0x7fff001fefa3 = v2547;
    *(uint8_t*)0x7fff001fefa2 = v2548;
    *(uint8_t*)0x7fff001fefa1 = v2549;
    *(uint8_t*)0x7fff001fef9f = v2524;
    *(uint8_t*)0x7fff001fef9e = v2525;
    *(uint8_t*)0x7fff001fef9d = v2526;
    *(uint8_t*)0x7fff001fef9c = v2527;
    *(uint8_t*)0x7fff001fef9b = v2528;
    *(uint8_t*)0x7fff001fef9a = v2529;
    *(uint8_t*)0x7fff001fef99 = v2530;
    *(uint128_t*)0x7fff001fef98 = v5693;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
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

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t683;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2475;
    *(uint8_t*)0x7fff001fef76 = v2476;
    *(uint8_t*)0x7fff001fef75 = v2477;
    *(uint8_t*)0x7fff001fef74 = v2478;
    *(uint8_t*)0x7fff001fef73 = v2479;
    *(uint8_t*)0x7fff001fef72 = v2480;
    *(uint8_t*)0x7fff001fef71 = v2481;
    *(uint8_t*)0x7fff001fef70 = v2482;
    *(uint8_t*)0x7fff001fef6f = v2464;
    *(uint8_t*)0x7fff001fef6e = v2465;
    *(uint8_t*)0x7fff001fef6d = v2466;
    *(uint8_t*)0x7fff001fef6c = v2467;
    *(uint8_t*)0x7fff001fef6b = v2468;
    *(uint8_t*)0x7fff001fef6a = v2469;
    *(uint8_t*)0x7fff001fef69 = v2470;
    *(uint128_t*)0x7fff001fef68 = v5784;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t684;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v5155;
    *(uint8_t*)0x7fff001fef46 = v5156;
    *(uint8_t*)0x7fff001fef45 = v5157;
    *(uint8_t*)0x7fff001fef44 = v5158;
    *(uint8_t*)0x7fff001fef43 = v5159;
    *(uint8_t*)0x7fff001fef42 = v5160;
    *(uint8_t*)0x7fff001fef41 = v5161;
    *(uint8_t*)0x7fff001fef3f = v2401;
    *(uint8_t*)0x7fff001fef3e = v2402;
    *(uint8_t*)0x7fff001fef3d = v2403;
    *(uint8_t*)0x7fff001fef3c = v2404;
    *(uint8_t*)0x7fff001fef3b = v2405;
    *(uint8_t*)0x7fff001fef3a = v2406;
    *(uint8_t*)0x7fff001fef39 = v2407;
    *(uint128_t*)0x7fff001fef38 = v5875;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t685;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v2376;
    *(uint8_t*)0x7fff001fef36 = v2377;
    *(uint8_t*)0x7fff001fef35 = v2378;
    *(uint8_t*)0x7fff001fef34 = v2379;
    *(uint8_t*)0x7fff001fef33 = v2380;
    *(uint8_t*)0x7fff001fef32 = v2381;
    *(uint8_t*)0x7fff001fef31 = v2382;
    *(uint8_t*)0x7fff001fef2f = v2357;
    *(uint8_t*)0x7fff001fef2e = v2358;
    *(uint8_t*)0x7fff001fef2d = v2359;
    *(uint8_t*)0x7fff001fef2c = v2360;
    *(uint8_t*)0x7fff001fef2b = v2361;
    *(uint8_t*)0x7fff001fef2a = v2362;
    *(uint8_t*)0x7fff001fef29 = v2363;
    *(uint128_t*)0x7fff001fef28 = v5906;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t686;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v2365;
    *(uint8_t*)0x7fff001fef26 = v2366;
    *(uint8_t*)0x7fff001fef25 = v2367;
    *(uint8_t*)0x7fff001fef24 = v2368;
    *(uint8_t*)0x7fff001fef23 = v2369;
    *(uint8_t*)0x7fff001fef22 = v2370;
    *(uint8_t*)0x7fff001fef21 = v2371;
    *(uint8_t*)0x7fff001fef1f = v2346;
    *(uint8_t*)0x7fff001fef1e = v2347;
    *(uint8_t*)0x7fff001fef1d = v2348;
    *(uint8_t*)0x7fff001fef1c = v2349;
    *(uint8_t*)0x7fff001fef1b = v2350;
    *(uint8_t*)0x7fff001fef1a = v2351;
    *(uint8_t*)0x7fff001fef19 = v2352;
    *(uint128_t*)0x7fff001fef18 = v5937;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t687;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2316;
    *(uint8_t*)0x7fff001fef06 = v2317;
    *(uint8_t*)0x7fff001fef05 = v2318;
    *(uint8_t*)0x7fff001fef04 = v2319;
    *(uint8_t*)0x7fff001fef03 = v2320;
    *(uint8_t*)0x7fff001fef02 = v2321;
    *(uint8_t*)0x7fff001fef01 = v2322;
    *(uint8_t*)0x7fff001feeff = v5093;
    *(uint8_t*)0x7fff001feefe = v5094;
    *(uint8_t*)0x7fff001feefd = v5095;
    *(uint8_t*)0x7fff001feefc = v5096;
    *(uint8_t*)0x7fff001feefb = v5097;
    *(uint8_t*)0x7fff001feefa = v5098;
    *(uint8_t*)0x7fff001feef9 = v5099;
    *(uint128_t*)0x7fff001feef8 = v5998;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t688;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v5057;
    *(uint8_t*)0x7fff001feef6 = v5058;
    *(uint8_t*)0x7fff001feef5 = v5059;
    *(uint8_t*)0x7fff001feef4 = v5060;
    *(uint8_t*)0x7fff001feef3 = v5061;
    *(uint8_t*)0x7fff001feef2 = v5062;
    *(uint8_t*)0x7fff001feef1 = v5063;
    *(uint8_t*)0x7fff001feeef = v2275;
    *(uint8_t*)0x7fff001feeee = v2276;
    *(uint8_t*)0x7fff001feeed = v2277;
    *(uint8_t*)0x7fff001feeec = v2278;
    *(uint8_t*)0x7fff001feeeb = v2279;
    *(uint8_t*)0x7fff001feeea = v2280;
    *(uint8_t*)0x7fff001feee9 = v2281;
    *(uint128_t*)0x7fff001feee8 = v6029;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;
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
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x7f;
    *(uint8_t*)0x7fff001feeca = 0xff;
    *(uint8_t*)0x7fff001feec9 = 0xb6;
    *(uint128_t*)0x7fff001feec8 = 0x17fffb669;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t689;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v4975;
    *(uint8_t*)0x7fff001feeb6 = v4976;
    *(uint8_t*)0x7fff001feeb5 = v4977;
    *(uint8_t*)0x7fff001feeb4 = v4978;
    *(uint8_t*)0x7fff001feeb3 = v4979;
    *(uint8_t*)0x7fff001feeb2 = v4980;
    *(uint8_t*)0x7fff001feeb1 = v4981;
    *(uint8_t*)0x7fff001feeaf = v2146;
    *(uint8_t*)0x7fff001feeae = v2147;
    *(uint8_t*)0x7fff001feead = v2148;
    *(uint8_t*)0x7fff001feeac = v2149;
    *(uint8_t*)0x7fff001feeab = v2150;
    *(uint8_t*)0x7fff001feeaa = v2151;
    *(uint8_t*)0x7fff001feea9 = v2152;
    *(uint128_t*)0x7fff001feea8 = v6150;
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
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x2;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t690;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v2075;
    *(uint8_t*)0x7fff001fee86 = v2076;
    *(uint8_t*)0x7fff001fee85 = v2077;
    *(uint8_t*)0x7fff001fee84 = v2078;
    *(uint8_t*)0x7fff001fee83 = v2079;
    *(uint8_t*)0x7fff001fee82 = v2080;
    *(uint8_t*)0x7fff001fee81 = v2081;
    *(uint8_t*)0x7fff001fee7f = v4883;
    *(uint8_t*)0x7fff001fee7e = v4884;
    *(uint8_t*)0x7fff001fee7d = v4885;
    *(uint8_t*)0x7fff001fee7c = v4886;
    *(uint8_t*)0x7fff001fee7b = v4887;
    *(uint8_t*)0x7fff001fee7a = v4888;
    *(uint8_t*)0x7fff001fee79 = v4889;
    *(uint128_t*)0x7fff001fee78 = v6241;

    // 0x181724a2e: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee7f = t691;
    *(uint8_t*)0x7fff001fee7e = t692;
    *(uint8_t*)0x7fff001fee7d = t693;
    *(uint8_t*)0x7fff001fee7c = t694;
    *(uint8_t*)0x7fff001fee7b = t695;
    *(uint8_t*)0x7fff001fee7a = t696;
    *(uint8_t*)0x7fff001fee79 = t697;
    *(uint64_t*)0x7fff001fee78 = v6296;

    // 0x181724a3f: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff017 = t698;
    *(uint8_t*)0x7fff001ff016 = t699;
    *(uint8_t*)0x7fff001ff015 = t700;
    *(uint8_t*)0x7fff001ff014 = t701;
    *(uint8_t*)0x7fff001ff013 = t702;
    *(uint8_t*)0x7fff001ff012 = t703;
    *(uint8_t*)0x7fff001ff011 = t704;
    *(uint64_t*)0x7fff001ff010 = v6317;

    // 0x18172621a: push rbp
    *(uint8_t*)0x7fff001fee67 = t705;
    *(uint8_t*)0x7fff001fee66 = t706;
    *(uint8_t*)0x7fff001fee65 = t707;
    *(uint8_t*)0x7fff001fee64 = t708;
    *(uint8_t*)0x7fff001fee63 = t709;
    *(uint8_t*)0x7fff001fee62 = t710;
    *(uint8_t*)0x7fff001fee61 = t711;
    *(uint64_t*)0x7fff001fee60 = v5451;

    // 0x181726256: cmp r14, rdx
    *(bytes<0>*)<sym> = t712;

    // 0x18172629d: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee5f = t713;
    *(uint8_t*)0x7fff001fee5e = t714;
    *(uint8_t*)0x7fff001fee5d = t715;
    *(uint8_t*)0x7fff001fee5c = t716;
    *(uint8_t*)0x7fff001fee5b = t717;
    *(uint8_t*)0x7fff001fee5a = t718;
    *(uint8_t*)0x7fff001fee59 = t719;
    *(uint64_t*)0x7fff001fee58 = v6473;

    // 0x1817262c8: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee57 = t720;
    *(uint8_t*)0x7fff001fee56 = t721;
    *(uint8_t*)0x7fff001fee55 = t722;
    *(uint8_t*)0x7fff001fee54 = t723;
    *(uint8_t*)0x7fff001fee53 = t724;
    *(uint8_t*)0x7fff001fee52 = t725;
    *(uint8_t*)0x7fff001fee51 = t726;
    *(uint64_t*)0x7fff001fee50 = v6531;

    // 0x18172637d: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee37 = t727;
    *(uint8_t*)0x7fff001fee36 = t728;
    *(uint8_t*)0x7fff001fee35 = t729;
    *(uint8_t*)0x7fff001fee34 = t730;
    *(uint8_t*)0x7fff001fee33 = t731;
    *(uint8_t*)0x7fff001fee32 = t732;
    *(uint8_t*)0x7fff001fee31 = t733;
    *(uint64_t*)0x7fff001fee30 = v6378;

    // 0x1817263f9: cmp r11, rcx
    *(bytes<0>*)<sym> = t734;

    // 0x1817263ff: and edx, edi
    *(bytes<0>*)<sym> = t735;

    // 0x1817264ac: mov r9d, r14d
    *(bytes<0>*)<sym> = t736;

    // 0x1817264af: and r9d, eax
    *(bytes<0>*)<sym> = t737;

    // 0x1817264b2: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee4f = t738;
    *(uint8_t*)0x7fff001fee4e = t739;
    *(uint8_t*)0x7fff001fee4d = t740;
    *(uint8_t*)0x7fff001fee4c = t741;
    *(uint8_t*)0x7fff001fee4b = t742;
    *(uint8_t*)0x7fff001fee4a = t743;
    *(uint8_t*)0x7fff001fee49 = t744;
    *(uint64_t*)0x7fff001fee48 = v7112;

    // 0x1817264d0: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fede7 = t745;
    *(uint8_t*)0x7fff001fede6 = t746;
    *(uint8_t*)0x7fff001fede5 = t747;
    *(uint8_t*)0x7fff001fede4 = t748;
    *(uint8_t*)0x7fff001fede3 = t749;
    *(uint8_t*)0x7fff001fede2 = t750;
    *(uint8_t*)0x7fff001fede1 = t751;
    *(uint64_t*)0x7fff001fede0 = v7021;

    // 0x18172650f: cmp r11, rcx
    *(bytes<0>*)<sym> = t752;

    // 0x181726519: movzx eax, al
    *(bytes<0>*)<sym> = t753;
    *(bytes<0>*)<sym> = t754;

    // 0x181726541: and r11d, eax
    *(bytes<0>*)<sym> = t755;

    // 0x181726544: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedf7 = t756;
    *(uint8_t*)0x7fff001fedf6 = t757;
    *(uint8_t*)0x7fff001fedf5 = t758;
    *(uint8_t*)0x7fff001fedf4 = t759;
    *(uint8_t*)0x7fff001fedf3 = t760;
    *(uint8_t*)0x7fff001fedf2 = t761;
    *(uint8_t*)0x7fff001fedf1 = t762;
    *(uint64_t*)0x7fff001fedf0 = v7295;

    // 0x181726552: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedef = t763;
    *(uint8_t*)0x7fff001fedee = t764;
    *(uint8_t*)0x7fff001feded = t765;
    *(uint8_t*)0x7fff001fedec = t766;
    *(uint8_t*)0x7fff001fedeb = t767;
    *(uint8_t*)0x7fff001fedea = t768;
    *(uint8_t*)0x7fff001fede9 = t769;
    *(uint64_t*)0x7fff001fede8 = v7324;

    // 0x18172657a: cmp r14, rax
    *(bytes<0>*)<sym> = t770;

    // 0x18172662f: mov ebx, r14d
    *(bytes<0>*)<sym> = t736;

    // 0x181726641: movzx esi, bl
    *(bytes<0>*)<sym> = t771;
    *(bytes<0>*)<sym> = t772;

    // 0x181726644: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee3f = t773;
    *(uint8_t*)0x7fff001fee3e = t774;
    *(uint8_t*)0x7fff001fee3d = t775;
    *(uint8_t*)0x7fff001fee3c = t776;
    *(uint8_t*)0x7fff001fee3b = t777;
    *(uint8_t*)0x7fff001fee3a = t778;
    *(uint8_t*)0x7fff001fee39 = t779;
    *(uint64_t*)0x7fff001fee38 = v7603;

    // 0x18172668d: cmp r11, rax
    *(bytes<0>*)<sym> = t780;

    // 0x181726698: movzx eax, bl
    *(bytes<0>*)<sym> = t781;
    *(bytes<0>*)<sym> = t782;

    // 0x18172669b: and ecx, eax
    *(bytes<0>*)<sym> = t783;

    // 0x1817266a0: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fee07 = t784;
    *(uint8_t*)0x7fff001fee06 = t785;
    *(uint8_t*)0x7fff001fee05 = t786;
    *(uint8_t*)0x7fff001fee04 = t787;
    *(uint8_t*)0x7fff001fee03 = t788;
    *(uint8_t*)0x7fff001fee02 = t789;
    *(uint8_t*)0x7fff001fee01 = t790;
    *(uint64_t*)0x7fff001fee00 = v7713;

    // 0x1817266d6: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fee2f = t791;
    *(uint8_t*)0x7fff001fee2e = t792;
    *(uint8_t*)0x7fff001fee2d = t793;
    *(uint8_t*)0x7fff001fee2c = t794;
    *(uint8_t*)0x7fff001fee2b = t795;
    *(uint8_t*)0x7fff001fee2a = t796;
    *(uint8_t*)0x7fff001fee29 = t797;
    *(uint64_t*)0x7fff001fee28 = v7386;

    // 0x1817266fb: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fee1f = t798;
    *(uint8_t*)0x7fff001fee1e = t799;
    *(uint8_t*)0x7fff001fee1d = t800;
    *(uint8_t*)0x7fff001fee1c = t801;
    *(uint8_t*)0x7fff001fee1b = t802;
    *(uint8_t*)0x7fff001fee1a = t803;
    *(uint8_t*)0x7fff001fee19 = t804;
    *(uint64_t*)0x7fff001fee18 = v6382;

    // 0x1817266ff: cmp r14, rax
    *(bytes<0>*)<sym> = t805;

    // 0x18172672f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee47 = t806;
    *(uint8_t*)0x7fff001fee46 = t807;
    *(uint8_t*)0x7fff001fee45 = t808;
    *(uint8_t*)0x7fff001fee44 = t809;
    *(uint8_t*)0x7fff001fee43 = t810;
    *(uint8_t*)0x7fff001fee42 = t811;
    *(uint8_t*)0x7fff001fee41 = t812;
    *(uint64_t*)0x7fff001fee40 = v7897;

    // 0x181726738: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x7f;
    *(uint8_t*)0x7fff001fedfa = 0xff;
    *(uint8_t*)0x7fff001fedf9 = 0xb6;
    *(uint64_t*)0x7fff001fedf8 = v7910;

    // 0x181726741: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fee17 = t813;
    *(uint8_t*)0x7fff001fee16 = t814;
    *(uint8_t*)0x7fff001fee15 = t815;
    *(uint8_t*)0x7fff001fee14 = t816;
    *(uint8_t*)0x7fff001fee13 = t817;
    *(uint8_t*)0x7fff001fee12 = t818;
    *(uint8_t*)0x7fff001fee11 = t819;
    *(uint64_t*)0x7fff001fee10 = v7923;

    // 0x18172674d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fee0f = t820;
    *(uint8_t*)0x7fff001fee0e = t821;
    *(uint8_t*)0x7fff001fee0d = t822;
    *(uint8_t*)0x7fff001fee0c = t823;
    *(uint8_t*)0x7fff001fee0b = t824;
    *(uint8_t*)0x7fff001fee0a = t825;
    *(uint8_t*)0x7fff001fee09 = t826;
    *(uint64_t*)0x7fff001fee08 = v7936;

    // 0x18172675f: mov qword ptr [rcx + r13], r8
    *(uint8_t*)0x7fff001feddf = t827;
    *(uint8_t*)0x7fff001fedde = t828;
    *(uint8_t*)0x7fff001feddd = t829;
    *(uint8_t*)0x7fff001feddc = t830;
    *(uint8_t*)0x7fff001feddb = t831;
    *(uint8_t*)0x7fff001fedda = t832;
    *(uint8_t*)0x7fff001fedd9 = t833;
    *(uint64_t*)0x7fff001fedd8 = v7951;

    // 0x1817267c1: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xee;
    *(uint64_t*)0x7fff001fee58 = v6273;

    // 0x1817267e6: mov ebx, r14d
    *(bytes<0>*)<sym> = t736;

    // 0x181726800: movzx esi, bl
    *(bytes<0>*)<sym> = t834;
    *(bytes<0>*)<sym> = t835;

    // 0x181726803: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fee27 = t836;
    *(uint8_t*)0x7fff001fee26 = t837;
    *(uint8_t*)0x7fff001fee25 = t838;
    *(uint8_t*)0x7fff001fee24 = t839;
    *(uint8_t*)0x7fff001fee23 = t840;
    *(uint8_t*)0x7fff001fee22 = t841;
    *(uint8_t*)0x7fff001fee21 = t842;
    *(uint64_t*)0x7fff001fee20 = v8152;

    // 0x181726848: mov qword ptr [rcx + r12], rsi
    *(uint8_t*)0x7fff001feddf = t843;
    *(uint8_t*)0x7fff001fedde = t844;
    *(uint8_t*)0x7fff001feddd = t845;
    *(uint8_t*)0x7fff001feddc = t846;
    *(uint8_t*)0x7fff001feddb = t847;
    *(uint8_t*)0x7fff001fedda = t848;
    *(uint8_t*)0x7fff001fedd9 = t849;
    *(uint64_t*)0x7fff001fedd8 = v8220;

    // 0x181726866: cmp r14, rcx
    *(bytes<0>*)<sym> = t850;

    // 0x18172686d: movzx ecx, bl
    *(bytes<0>*)<sym> = t851;
    *(bytes<0>*)<sym> = t852;

    // 0x181726870: and r11d, ecx
    *(bytes<0>*)<sym> = t853;

    // 0x1817268dd: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee57 = t854;
    *(uint8_t*)0x7fff001fee56 = t855;
    *(uint8_t*)0x7fff001fee55 = t856;
    *(uint8_t*)0x7fff001fee54 = t857;
    *(uint8_t*)0x7fff001fee53 = t858;
    *(uint8_t*)0x7fff001fee52 = t859;
    *(uint8_t*)0x7fff001fee51 = t860;
    *(uint64_t*)0x7fff001fee50 = v8423;

    // 0x1817268fa: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee4f = t861;
    *(uint8_t*)0x7fff001fee4e = t862;
    *(uint8_t*)0x7fff001fee4d = t863;
    *(uint8_t*)0x7fff001fee4c = t864;
    *(uint8_t*)0x7fff001fee4b = t865;
    *(uint8_t*)0x7fff001fee4a = t866;
    *(uint8_t*)0x7fff001fee49 = t867;
    *(uint64_t*)0x7fff001fee48 = v8458;

    // 0x181726906: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee7f = t868;
    *(uint8_t*)0x7fff001fee7e = t869;
    *(uint8_t*)0x7fff001fee7d = t870;
    *(uint8_t*)0x7fff001fee7c = t871;
    *(uint8_t*)0x7fff001fee7b = t872;
    *(uint8_t*)0x7fff001fee7a = t873;
    *(uint8_t*)0x7fff001fee79 = t874;
    *(uint64_t*)0x7fff001fee78 = v8431;

    // 0x181726945: mov qword ptr [rcx + 0x38], r8
    *(uint8_t*)0x7fff001feeb7 = t875;
    *(uint8_t*)0x7fff001feeb6 = t876;
    *(uint8_t*)0x7fff001feeb5 = t877;
    *(uint8_t*)0x7fff001feeb4 = t878;
    *(uint8_t*)0x7fff001feeb3 = t879;
    *(uint8_t*)0x7fff001feeb2 = t880;
    *(uint8_t*)0x7fff001feeb1 = t881;
    *(uint64_t*)0x7fff001feeb0 = v8566;

    // 0x181726988: mov qword ptr [rcx + 0x78], r9
    *(uint8_t*)0x7fff001feef7 = t882;
    *(uint8_t*)0x7fff001feef6 = t883;
    *(uint8_t*)0x7fff001feef5 = t884;
    *(uint8_t*)0x7fff001feef4 = t885;
    *(uint8_t*)0x7fff001feef3 = t886;
    *(uint8_t*)0x7fff001feef2 = t887;
    *(uint8_t*)0x7fff001feef1 = t888;
    *(uint64_t*)0x7fff001feef0 = v8648;

    // 0x18172698c: mov r8d, eax
    *(bytes<0>*)<sym> = t889;

    // 0x18172699d: mov qword ptr [rcx + 0x80], r9
    *(uint8_t*)0x7fff001feeff = t890;
    *(uint8_t*)0x7fff001feefe = t891;
    *(uint8_t*)0x7fff001feefd = t892;
    *(uint8_t*)0x7fff001feefc = t893;
    *(uint8_t*)0x7fff001feefb = t894;
    *(uint8_t*)0x7fff001feefa = t895;
    *(uint8_t*)0x7fff001feef9 = t896;
    *(uint64_t*)0x7fff001feef8 = v8684;

    // 0x1817269d9: mov qword ptr [rcx + 0xc8], rbx
    *(uint8_t*)0x7fff001fef47 = t897;
    *(uint8_t*)0x7fff001fef46 = t898;
    *(uint8_t*)0x7fff001fef45 = t899;
    *(uint8_t*)0x7fff001fef44 = t900;
    *(uint8_t*)0x7fff001fef43 = t901;
    *(uint8_t*)0x7fff001fef42 = t902;
    *(uint8_t*)0x7fff001fef41 = t903;
    *(uint64_t*)0x7fff001fef40 = v8746;

    // 0x1817269e0: mov qword ptr [rcx + 0x170], r15
    *(uint8_t*)0x7fff001fefef = t904;
    *(uint8_t*)0x7fff001fefee = t905;
    *(uint8_t*)0x7fff001fefed = t906;
    *(uint8_t*)0x7fff001fefec = t907;
    *(uint8_t*)0x7fff001fefeb = t908;
    *(uint8_t*)0x7fff001fefea = t909;
    *(uint8_t*)0x7fff001fefe9 = t910;
    *(uint64_t*)0x7fff001fefe8 = v8608;

    // 0x181726a25: mov qword ptr [rcx + 0x198], r9
    *(uint8_t*)0x7fff001ff017 = t911;
    *(uint8_t*)0x7fff001ff016 = t912;
    *(uint8_t*)0x7fff001ff015 = t913;
    *(uint8_t*)0x7fff001ff014 = t914;
    *(uint8_t*)0x7fff001ff013 = t915;
    *(uint8_t*)0x7fff001ff012 = t916;
    *(uint8_t*)0x7fff001ff011 = t917;
    *(uint64_t*)0x7fff001ff010 = v8826;

    // 0x181726a64: mov qword ptr [rcx + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff01f = t918;
    *(uint8_t*)0x7fff001ff01e = t919;
    *(uint8_t*)0x7fff001ff01d = t920;
    *(uint8_t*)0x7fff001ff01c = t921;
    *(uint8_t*)0x7fff001ff01b = t922;
    *(uint8_t*)0x7fff001ff01a = t923;
    *(uint8_t*)0x7fff001ff019 = t924;
    *(uint64_t*)0x7fff001ff018 = v8913;

    // 0x1803f0a4e: call 0x180390039
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x80;
    *(uint8_t*)0x7fff001fee72 = 0x3f;
    *(uint8_t*)0x7fff001fee71 = 0xa;
    *(uint64_t*)0x7fff001fee70 = 0x1803f0a53;
```
