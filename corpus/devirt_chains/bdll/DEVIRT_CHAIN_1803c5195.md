# Devirtualized pseudocode — chain bdll_1803c5195

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c5195` |
| seed | `0xda29df6e6e2c0be0` |
| insns_emulated | `1371` |
| expected_insns | `1310` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803bdd55` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1183 |
| raw mem_writes | 1690 |
| stmts after lifting | 2873 |
| constant-only writes before fold | 1232 |
| constant-only writes after fold  | 1232 |
| byte-stores coalesced | 183 |
| stmts killed by DCE | 866 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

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
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = (v3026 ^ v3024)
    t3 = (v3028 * v3024)
    t4 = (v3039 >> 0x3c)
    t5 = (v3048 >> 0x20)
    t6 = (v3050 >> (zext<64>(extract<7:0>(v3041)) & 0x3f))
    t7 = (v2794 ^ v3064)
    t8 = (v3068 * v3064)
    t9 = (v3079 >> 0x3c)
   t10 = (v3088 >> 0x20)
   t11 = (v3090 >> (zext<64>(extract<7:0>(v3081)) & 0x3f))
   t12 = (v3057 ^ v3035)
   t13 = (v3104 * v3024)
   t14 = (v3097 ^ v3075)
   t15 = (v3115 * v3064)
   t16 = (v3111 ^ v3122)
   t17 = (v3133 + v3126)
   t18 = (v3145 ^ v3143)
   t19 = (v3147 * v3143)
   t20 = (v3158 >> 0x3c)
   t21 = (v3167 >> 0x20)
   t22 = (v3169 >> (zext<64>(extract<7:0>(v3160)) & 0x3f))
   t23 = (v3176 ^ v3154)
   t24 = (v3183 * v3143)
   t25 = (v3190 ^ v3122)
   t26 = (v3201 ^ v3194)
   t27 = (v3212 ^ v3210)
   t28 = (v3214 * v3210)
   t29 = (v3225 >> 0x3c)
   t30 = (v3234 >> 0x20)
   t31 = (v3236 >> (zext<64>(extract<7:0>(v3227)) & 0x3f))
   t32 = (v3243 ^ v3221)
   t33 = (v3250 * v3210)
   t34 = (v3257 ^ v3122)
   t35 = (v3268 ^ v3261)
   t36 = (v3270 | v3203)
   t37 = concat(0x0, ((v3289 == 1) ? 0x1 : 0x0))
   t38 = (v3295 ^ v3293)
   t39 = (v3297 * v3293)
   t40 = (v3308 >> 0x3c)
   t41 = (v3317 >> 0x20)
   t42 = (v3319 >> (zext<64>(extract<7:0>(v3310)) & 0x3f))
   t43 = (v3326 ^ v3304)
   t44 = (v3333 * v3293)
   t45 = (v3340 ^ v3122)
   t46 = concat(0x0, ((v3359 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3367)
   t48 = (v3368 * v3135)
   t49 = (v3616 - v3379)
   t50 = (v3809 - v3379)
   t51 = (v3846 - v3626)
   t52 = (v3869 ^ v3867)
   t53 = (v3871 * v3867)
   t54 = (v3882 >> 0x3c)
   t55 = (v3891 >> 0x20)
   t56 = (v3893 >> (zext<64>(extract<7:0>(v3884)) & 0x3f))
   t57 = (v3907 + v3859)
   t58 = (v3900 ^ v3878)
   t59 = (v3917 * v3867)
   t60 = (v3930 ^ v3928)
   t61 = (v3932 * v3928)
   t62 = (v3943 >> 0x3c)
   t63 = (v3952 >> 0x20)
   t64 = (v3954 >> (zext<64>(extract<7:0>(v3945)) & 0x3f))
   t65 = (v3961 ^ v3939)
   t66 = (v3968 * v3928)
   t67 = (v3975 ^ v3924)
   t68 = (v3986 ^ v3979)
   t69 = (v3997 ^ v3995)
   t70 = (v3999 * v3995)
   t71 = (v4010 >> 0x3c)
   t72 = (v4019 >> 0x20)
   t73 = (v4021 >> (zext<64>(extract<7:0>(v4012)) & 0x3f))
   t74 = (v4028 ^ v4006)
   t75 = (v4035 * v3995)
   t76 = (v4042 ^ v3924)
   t77 = (v4053 ^ v4046)
   t78 = (v3626 + v3379)
   t79 = (v4104 - v4096)
   t80 = (v4055 | v3988)
   t81 = concat(extract<63:8>(v3988), ((v4147 == 1) ? 0x1 : 0x0))
   t82 = (v4153 ^ v4151)
   t83 = (v4168 * v4151)
   t84 = (v4179 >> 0x3c)
   t85 = (v4188 >> 0x20)
   t86 = (v4190 >> (zext<64>(extract<7:0>(v4181)) & 0x3f))
   t87 = (v4197 ^ v4175)
   t88 = (v4288 * v4151)
   t89 = concat(extract<63:8>(v3988), 0x0)
   t90 = (v4295 ^ v3924)
   t91 = concat(0x0, ((v4321 == 1) ? 0x1 : 0x0))
   t92 = (v4351 ^ v4349)
   t93 = (v4353 * v4349)
   t94 = (v4364 >> 0x3c)
   t95 = (v4373 >> 0x20)
   t96 = (v4375 >> (zext<64>(extract<7:0>(v4366)) & 0x3f))
   t97 = (v4382 ^ v4360)
   t98 = (v4389 * v4349)
   t99 = (v4396 ^ v3924)
  t100 = (v4407 - v4096)
  t101 = (v4438 + v4430)
  t102 = (v4450 ^ v4448)
  t103 = (v4452 * v4448)
  t104 = (v4463 >> 0x3c)
  t105 = (v4472 >> 0x20)
  t106 = (v4474 >> (zext<64>(extract<7:0>(v4465)) & 0x3f))
  t107 = (v4513 - v4505)
  t108 = (v4481 ^ v4459)
  t109 = (v4523 * v4448)
  t110 = (v4536 ^ v4534)
  t111 = (v4538 * v4534)
  t112 = (v4549 >> 0x3c)
  t113 = (v4558 >> 0x20)
  t114 = (v4560 >> (zext<64>(extract<7:0>(v4551)) & 0x3f))
  t115 = (v4567 ^ v4545)
  t116 = (v4574 * v4534)
  t117 = (v4530 ^ v4581)
  t118 = (v4592 ^ v4585)
  t119 = (v4603 ^ v4601)
  t120 = (v4605 * v4601)
  t121 = (v4616 >> 0x3c)
  t122 = (v4625 >> 0x20)
  t123 = (v4627 >> (zext<64>(extract<7:0>(v4618)) & 0x3f))
  t124 = (v4634 ^ v4612)
  t125 = (v4641 * v4601)
  t126 = (v4648 ^ v4581)
  t127 = (v4659 ^ v4652)
  t128 = concat(extract<63:8>(v4652), 0x0)
  t129 = (v4661 | v4594)
  t130 = concat(extract<63:8>(v4696), ((v4701 == 1) ? 0x1 : 0x0))
  t131 = (v4707 ^ v4705)
  t132 = (v4709 * v4705)
  t133 = (v4720 >> 0x3c)
  t134 = (v4729 >> 0x20)
  t135 = (v4731 >> (zext<64>(extract<7:0>(v4722)) & 0x3f))
  t136 = (v4738 ^ v4716)
  t137 = (v4762 * v4705)
  t138 = concat(extract<63:8>(v4696), 0x0)
  t139 = (v4769 ^ v4581)
  t140 = concat(0x0, ((v4802 == 1) ? 0x1 : 0x0))
  t141 = (v4256 ^ v4806)
  t142 = (v4808 * v4806)
  t143 = (v4819 >> 0x3c)
  t144 = (v4828 >> 0x20)
  t145 = (v4830 >> (zext<64>(extract<7:0>(v4821)) & 0x3f))
  t146 = (v4837 ^ v4815)
  t147 = (v4853 * v4806)
  t148 = (v4860 ^ v4581)
  t149 = (v4864 - v4096)
  t150 = (v4903 + v4895)
  t151 = (v4915 + v4913)
  t152 = (v4919 + v4917)
  t153 = (v4945 + v4957)
  t154 = (v5017 - v5019)
  t155 = (v5066 >> 0x2)
  t156 = (v5045 + v5019)
  t157 = (v5094 - v5068)
  t158 = (v5104 + v5068)
  t159 = (v5136 - v5129)
  t160 = (v5146 + v5138)
  t161 = (v5158 + v5166)
  t162 = (v5191 | v5189)
  t163 = (v4228 + v5189)
  t164 = (v5202 - v5193)
  t165 = (v5200 & v5220)
  t166 = (v5210 & v5220)
  t167 = concat(0x0, (((~(v5245) & ~(v5249)) == 1) ? 0x1 : 0x0))
  t168 = (v5212 & v5220)
  t169 = zext<?>(v5268)
  t170 = (v5269 << 0x23)
  t171 = (v5277 | v5253)
  t172 = (v5291 - v5284)
  t173 = (v5301 + v5284)
  t174 = -(v5019)
  t175 = (v5334 + v5019)
  t176 = (v5395 - v3379)
  t177 = (v5411 - v5407)
  t178 = (v5421 + v5413)
  t179 = (v4400 + v4215)
  t180 = (v5444 - v5361)
  t181 = (v5456 - v5452)
  t182 = (v5472 + v5464)
  t183 = (v4917 + v5523)
  t184 = (v5525 + v5407)
  t185 = (v5541 + v5533)
  t186 = (v5682 + v4967)
  t187 = zext<?>(v5798)
  t188 = zext<?>(v5919)
  t189 = zext<?>(v5950)
  t190 = zext<?>(v6041)
  t191 = zext<?>(v6132)
  t192 = zext<?>(v6163)
  t193 = zext<?>(v6194)
  t194 = zext<?>(v6255)
  t195 = zext<?>(v6286)
  t196 = zext<?>(v6407)
  t197 = zext<?>(v6498)
  t198 = (v6551 + v6549)
  t199 = (v6572 + v6549)
  t200 = (v6553 + 0x17fffb669)
  t201 = (v6601 + v6593)
  t202 = (v6643 ^ v6641)
  t203 = concat(extract<63:8>(v5714), (((~(v6656) & ~(v6660)) == 1) ? 0x1 : 0x0))
  t204 = concat(0x0, ((v6686 == 1) ? 0x1 : 0x0))
  t205 = concat(0x0, (((v6686 == 1) ? 0x1 : 0x0) | (((~(v6656) & ~(v6660)) == 1) ? 0x1 : 0x0)))
  t206 = zext<?>(v6715)
  t207 = (v6728 - v6645)
  t208 = (v6740 + v6732)
  t209 = (v6742 * v6716)
  t210 = (v6730 + v6639)
  t211 = (v6754 + v6750)
  t212 = (v6781 ^ v6641)
  t213 = (v6790 + v6783)
  t214 = (v6811 ^ v6641)
  t215 = (v6720 - v6813)
  t216 = (v6828 + v6820)
  t217 = (v6830 * v6716)
  t218 = (v6813 + v6639)
  t219 = (v6842 + v6838)
  t220 = (v6871 ^ v6869)
  t221 = (v6873 * v6869)
  t222 = (v6884 >> 0x3c)
  t223 = (v6893 >> 0x20)
  t224 = (v6895 >> (zext<64>(extract<7:0>(v6886)) & 0x3f))
  t225 = (v6637 ^ v6909)
  t226 = (v6913 * v6909)
  t227 = (v6924 >> 0x3c)
  t228 = (v6933 >> 0x20)
  t229 = (v6935 >> (zext<64>(extract<7:0>(v6926)) & 0x3f))
  t230 = (v6902 ^ v6880)
  t231 = (v6949 * v6869)
  t232 = (v6942 ^ v6920)
  t233 = (v6960 * v6909)
  t234 = (v6956 ^ v6967)
  t235 = (v6978 + v6971)
  t236 = (v6990 ^ v6988)
  t237 = (v6992 * v6988)
  t238 = (v7003 >> 0x3c)
  t239 = (v7012 >> 0x20)
  t240 = (v7014 >> (zext<64>(extract<7:0>(v7005)) & 0x3f))
  t241 = (v7021 ^ v6999)
  t242 = (v7028 * v6988)
  t243 = (v7035 ^ v6967)
  t244 = (v7046 ^ v7039)
  t245 = (v7057 ^ v7055)
  t246 = (v7059 * v7055)
  t247 = (v7070 >> 0x3c)
  t248 = (v7079 >> 0x20)
  t249 = (v7081 >> (zext<64>(extract<7:0>(v7072)) & 0x3f))
  t250 = (v7088 ^ v7066)
  t251 = (v7095 * v7055)
  t252 = (v7102 ^ v6967)
  t253 = (v7113 ^ v7106)
  t254 = (v7115 | v7048)
  t255 = concat(0x0, ((v7134 == 1) ? 0x1 : 0x0))
  t256 = (v7140 ^ v7138)
  t257 = (v7142 * v7138)
  t258 = (v7153 >> 0x3c)
  t259 = (v7162 >> 0x20)
  t260 = (v7164 >> (zext<64>(extract<7:0>(v7155)) & 0x3f))
  t261 = (v7171 ^ v7149)
  t262 = (v7178 * v7138)
  t263 = (v7185 ^ v6967)
  t264 = concat(0x0, ((v7204 == 1) ? 0x1 : 0x0))
  t265 = zext<?>(v7212)
  t266 = (v7213 * v6980)
  t267 = concat(0x0, (((~(v7237) & ~(v7241)) == 1) ? 0x1 : 0x0))
  t268 = (v7247 ^ v7245)
  t269 = (v7249 * v7245)
  t270 = (v7260 >> 0x3c)
  t271 = (v7269 >> 0x20)
  t272 = (v7271 >> (zext<64>(extract<7:0>(v7262)) & 0x3f))
  t273 = (v7278 ^ v7256)
  t274 = (v7294 ^ v7292)
  t275 = (v7296 * v7292)
  t276 = (v7307 >> 0x3c)
  t277 = (v7316 >> 0x20)
  t278 = (v7318 >> (zext<64>(extract<7:0>(v7309)) & 0x3f))
  t279 = (v7285 * v7245)
  t280 = (v7325 ^ v7303)
  t281 = (v7336 * v7292)
  t282 = (v7332 ^ v7343)
  t283 = (v7356 ^ v7354)
  t284 = (v7358 * v7354)
  t285 = (v7369 >> 0x3c)
  t286 = (v7378 >> 0x20)
  t287 = (v7380 >> (zext<64>(extract<7:0>(v7371)) & 0x3f))
  t288 = (v7394 ^ v7347)
  t289 = (v7387 ^ v7365)
  t290 = (v7403 * v7354)
  t291 = (v7410 ^ v7343)
  t292 = (v7421 ^ v7414)
  t293 = zext<?>(v7430)
  t294 = zext<?>(v7444)
  t295 = (v7463 - v7224)
  t296 = (v7465 * v7445)
  t297 = (v7423 | v7396)
  t298 = concat(extract<63:8>(v7477), ((v7482 == 1) ? 0x1 : 0x0))
  t299 = (v7488 ^ v7486)
  t300 = (v7501 * v7486)
  t301 = (v7512 >> 0x3c)
  t302 = (v7521 >> 0x20)
  t303 = (v7523 >> (zext<64>(extract<7:0>(v7514)) & 0x3f))
  t304 = (v7530 ^ v7508)
  t305 = (v7537 * v7486)
  t306 = concat(0x0, ((((~(v7237) & ~(v7241)) == 1) ? 0x1 : 0x0) & ((v7482 == 1) ? 0x1 : 0x0)))
  t307 = (v7544 ^ v7343)
  t308 = concat(0x0, ((v7577 == 1) ? 0x1 : 0x0))
  t309 = zext<?>(v7584)
  t310 = (v7589 ^ v7587)
  t311 = (v7591 * v7587)
  t312 = (v7602 >> 0x3c)
  t313 = (v7611 >> 0x20)
  t314 = (v7613 >> (zext<64>(extract<7:0>(v7604)) & 0x3f))
  t315 = zext<?>(v7627)
  t316 = (v7620 ^ v7598)
  t317 = (v7648 * v7587)
  t318 = (v7655 ^ v7343)
  t319 = (v7659 - v7224)
  t320 = (v7696 - v7473)
  t321 = (v7719 ^ v7717)
  t322 = (v7721 * v7717)
  t323 = (v7732 >> 0x3c)
  t324 = (v7741 >> 0x20)
  t325 = (v7743 >> (zext<64>(extract<7:0>(v7734)) & 0x3f))
  t326 = (v7757 + v7709)
  t327 = (v7750 ^ v7728)
  t328 = (v7767 * v7717)
  t329 = (v7780 ^ v7778)
  t330 = (v7782 * v7778)
  t331 = (v7793 >> 0x3c)
  t332 = (v7802 >> 0x20)
  t333 = (v7804 >> (zext<64>(extract<7:0>(v7795)) & 0x3f))
  t334 = (v7811 ^ v7789)
  t335 = (v7818 * v7778)
  t336 = (v7825 ^ v7774)
  t337 = (v7836 ^ v7829)
  t338 = (v7847 ^ v7845)
  t339 = (v7849 * v7845)
  t340 = (v7860 >> 0x3c)
  t341 = (v7869 >> 0x20)
  t342 = (v7871 >> (zext<64>(extract<7:0>(v7862)) & 0x3f))
  t343 = (v7878 ^ v7856)
  t344 = (v7885 * v7845)
  t345 = (v7892 ^ v7774)
  t346 = (v7903 ^ v7896)
  t347 = (v7759 * v7635)
  t348 = zext<?>(v7927)
  t349 = concat(extract<63:8>(v7635), (((~(v6672) & ~(v6676)) == 1) ? 0x1 : 0x0))
  t350 = concat(extract<63:8>(v7928), (extract<7:0>(v6641) & (((~(v6672) & ~(v6676)) == 1) ? 0x1 : 0x0)))
  t351 = (v7473 + v7224)
  t352 = (v7939 + v7912)
  t353 = (v7955 - v7947)
  t354 = zext<?>(v7966)
  t355 = (v7957 * v7967)
  t356 = (v7905 | v7838)
  t357 = concat(extract<63:8>(v7838), ((v8000 == 1) ? 0x1 : 0x0))
  t358 = (v8006 ^ v8004)
  t359 = (v8021 * v8004)
  t360 = (v8032 >> 0x3c)
  t361 = (v8041 >> 0x20)
  t362 = (v8043 >> (zext<64>(extract<7:0>(v8034)) & 0x3f))
  t363 = (v8050 ^ v8028)
  t364 = (v8141 * v8004)
  t365 = concat(extract<63:8>(v7838), (((v8000 == 1) ? 0x1 : 0x0) & (((~(v6672) & ~(v6676)) == 1) ? 0x1 : 0x0)))
  t366 = (v8148 ^ v7774)
  t367 = concat(0x0, ((v8174 == 1) ? 0x1 : 0x0))
  t368 = zext<?>(v8181)
  t369 = zext<?>(v8184)
  t370 = (v8207 ^ v8205)
  t371 = (v8209 * v8205)
  t372 = (v8220 >> 0x3c)
  t373 = (v8229 >> 0x20)
  t374 = (v8231 >> (zext<64>(extract<7:0>(v8222)) & 0x3f))
  t375 = (v8238 ^ v8216)
  t376 = (v8245 * v8205)
  t377 = (v8252 ^ v7774)
  t378 = (v8263 - v7947)
  t379 = (v8276 - v8284)
  t380 = (v8294 + v8286)
  t381 = (v8306 ^ v8304)
  t382 = (v8308 * v8304)
  t383 = (v8319 >> 0x3c)
  t384 = (v8328 >> 0x20)
  t385 = (v8330 >> (zext<64>(extract<7:0>(v8321)) & 0x3f))
  t386 = (v8296 * v8192)
  t387 = (v8284 + v8344)
  t388 = (v8348 + v7947)
  t389 = (v8369 - v8361)
  t390 = (v8337 ^ v8315)
  t391 = (v8379 * v8304)
  t392 = (v8392 ^ v8390)
  t393 = (v8394 * v8390)
  t394 = (v8405 >> 0x3c)
  t395 = (v8414 >> 0x20)
  t396 = (v8416 >> (zext<64>(extract<7:0>(v8407)) & 0x3f))
  t397 = (v8423 ^ v8401)
  t398 = (v8430 * v8390)
  t399 = (v8386 ^ v8437)
  t400 = (v8448 ^ v8441)
  t401 = (v8459 ^ v8457)
  t402 = (v8461 * v8457)
  t403 = (v8472 >> 0x3c)
  t404 = (v8481 >> 0x20)
  t405 = (v8483 >> (zext<64>(extract<7:0>(v8474)) & 0x3f))
  t406 = (v8490 ^ v8468)
  t407 = (v8497 * v8457)
  t408 = (v8504 ^ v8437)
  t409 = (v8515 ^ v8508)
  t410 = concat(extract<63:8>(v8508), (((~(v6656) & ~(v6660)) == 1) ? 0x1 : 0x0))
  t411 = concat(extract<63:8>(v8524), (extract<7:0>(v8524) & (((~(v6656) & ~(v6660)) == 1) ? 0x1 : 0x0)))
  t412 = zext<?>(v8536)
  t413 = (v8371 * v8537)
  t414 = (v8517 | v8450)
  t415 = concat(extract<63:8>(v8554), ((v8559 == 1) ? 0x1 : 0x0))
  t416 = (v8565 ^ v8563)
  t417 = (v8567 * v8563)
  t418 = (v8578 >> 0x3c)
  t419 = (v8587 >> 0x20)
  t420 = (v8589 >> (zext<64>(extract<7:0>(v8580)) & 0x3f))
  t421 = (v8596 ^ v8574)
  t422 = (v8620 * v8563)
  t423 = concat(extract<63:8>(v8554), (((v8559 == 1) ? 0x1 : 0x0) & (((~(v6656) & ~(v6660)) == 1) ? 0x1 : 0x0)))
  t424 = (v8627 ^ v8437)
  t425 = concat(0x0, ((v8660 == 1) ? 0x1 : 0x0))
  t426 = (v8109 ^ v8664)
  t427 = (v8666 * v8664)
  t428 = (v8677 >> 0x3c)
  t429 = (v8686 >> 0x20)
  t430 = (v8688 >> (zext<64>(extract<7:0>(v8679)) & 0x3f))
  t431 = zext<?>(v8703)
  t432 = zext<?>(v8706)
  t433 = (v8695 ^ v8673)
  t434 = (v8714 * v8664)
  t435 = (v8721 ^ v8437)
  t436 = (v8725 - v7947)
  t437 = (v8732 - v7980)
  t438 = (v8740 - v8344)
  t439 = (v8748 - v8550)
  t440 = (v8764 + v8756)
  t441 = (v8776 + v8774)
  t442 = (v8780 + v8778)
  t443 = (v8782 + v7912)
  t444 = (v8790 + v8348)
  t445 = (v8798 + v8550)
  t446 = (v8766 * v8707)
  t447 = (v8806 + v8818)
  t448 = (v8820 + v8814)
  t449 = zext<?>(v8838)
  t450 = concat(extract<63:8>(v8839), ~(extract<7:0>(v8836)))
  t451 = zext<?>(v8844)
  t452 = zext<?>(v8847)
  t453 = (v8848 | v6694)
  t454 = (v8707 | v8537)
  t455 = (v8882 - v8884)
  t456 = (v8855 | v8894)
  t457 = (v8896 | v8862)
  t458 = (v8886 * v8903)
  t459 = zext<?>(v8914)
  t460 = concat(extract<63:8>(v8915), (extract<7:0>(v8836) ^ 0x11))
  t461 = concat(extract<63:8>(v8915), ((extract<7:0>(v8836) ^ 0x11) + 0x6e))
  t462 = (v8932 >> (zext<64>(((extract<7:0>(v8836) ^ 0x11) + 0x6e)) & 0x3f))
  t463 = (v8910 + v8884)
  t464 = (v8960 - v8934)
  t465 = (v8962 * v8903)
  t466 = (v8970 + v8934)
  t467 = (v8993 ^ v8836)
  t468 = (v9002 - v8995)
  t469 = (v9012 + v9004)
  t470 = (v9022 + v8995)
  t471 = (v9014 * v8903)
  t472 = (v9024 + v9032)
  t473 = (v9057 | v9055)
  t474 = (v8081 + v9055)
  t475 = (v9068 - v9059)
  t476 = (v9066 & v9086)
  t477 = (v9076 & v9086)
  t478 = concat(0x0, (((~(v9111) & ~(v9115)) == 1) ? 0x1 : 0x0))
  t479 = (v9078 & v9086)
  t480 = zext<?>(v9134)
  t481 = (v9135 << 0x23)
  t482 = (v9143 | v9119)
  t483 = (v9157 - v9150)
  t484 = (v9159 * v8903)
  t485 = (v9167 + v9150)
  t486 = (v9190 - v8884)
  t487 = (v9192 * v8903)
  t488 = (v9200 + v8884)
  t489 = (v9225 ^ v8836)
  t490 = (v9234 ^ v8836)
  t491 = (v9236 - v9227)
  t492 = (v9251 + v9243)
  t493 = (v9261 - v7224)
  t494 = (v9263 * v9271)
  t495 = (v9277 - v9273)
  t496 = (v9287 + v9279)
  t497 = (v9289 * v9297)
  t498 = (v9297 | v9271)
  t499 = (v8256 + v8068)
  t500 = (v9253 * v9303)
  t501 = (v9310 - v9227)
  t502 = (v9322 - v9318)
  t503 = (v9338 + v9330)
  t504 = (v9318 + v9227)
  t505 = (v9356 + v9348)
  t506 = (v9340 * v8894)
  t507 = (v9358 + v9366)
  t508 = (v8778 + v9389)
  t509 = (v9391 + v9273)
  t510 = (v9407 + v9399)
  t511 = (v9409 + v9299)
  t512 = (v9436 * v9303)
  t513 = (v9303 * v9442)
  t514 = (v9448 + v9444)
  t515 = (v9450 * v7967)
  t516 = (v9444 - v9458)
  t517 = (v9470 + v9462)
  t518 = (v9472 + 0x63f35)
  t519 = (v9480 * v8894)
  t520 = (v9462 - v9488)
  t521 = (v9500 + v9492)
  t522 = (v9502 * v8862)
  t523 = (v9438 + v9389)
  t524 = (v9514 + v9458)
  t525 = (v9522 + v9488)
  t526 = (v9530 + v9510)
  t527 = (v9546 + v9538)
  t528 = (v9548 + v8828)
  t529 = extract<63:56>(v2059)
  t530 = extract<55:48>(v2059)
  t531 = extract<47:40>(v2059)
  t532 = extract<39:32>(v2059)
  t533 = extract<31:24>(v2059)
  t534 = extract<23:16>(v2059)
  t535 = extract<15:8>(v2059)
  t536 = extract<63:56>(v2050)
  t537 = extract<55:48>(v2050)
  t538 = extract<47:40>(v2050)
  t539 = extract<39:32>(v2050)
  t540 = extract<31:24>(v2050)
  t541 = extract<23:16>(v2050)
  t542 = extract<15:8>(v2050)
  t543 = extract<63:56>(v2056)
  t544 = extract<55:48>(v2056)
  t545 = extract<47:40>(v2056)
  t546 = extract<39:32>(v2056)
  t547 = extract<31:24>(v2056)
  t548 = extract<23:16>(v2056)
  t549 = extract<15:8>(v2056)
  t550 = extract<63:56>(v2048)
  t551 = extract<55:48>(v2048)
  t552 = extract<47:40>(v2048)
  t553 = extract<39:32>(v2048)
  t554 = extract<31:24>(v2048)
  t555 = extract<23:16>(v2048)
  t556 = extract<15:8>(v2048)
  t557 = extract<63:56>(v2049)
  t558 = extract<55:48>(v2049)
  t559 = extract<47:40>(v2049)
  t560 = extract<39:32>(v2049)
  t561 = extract<31:24>(v2049)
  t562 = extract<23:16>(v2049)
  t563 = extract<15:8>(v2049)
  t564 = extract<63:56>(v2055)
  t565 = extract<55:48>(v2055)
  t566 = extract<47:40>(v2055)
  t567 = extract<39:32>(v2055)
  t568 = extract<31:24>(v2055)
  t569 = extract<23:16>(v2055)
  t570 = extract<15:8>(v2055)
  t571 = extract<63:56>(v2054)
  t572 = extract<55:48>(v2054)
  t573 = extract<47:40>(v2054)
  t574 = extract<39:32>(v2054)
  t575 = extract<31:24>(v2054)
  t576 = extract<23:16>(v2054)
  t577 = extract<15:8>(v2054)
  t578 = extract<63:56>(v2051)
  t579 = extract<55:48>(v2051)
  t580 = extract<47:40>(v2051)
  t581 = extract<39:32>(v2051)
  t582 = extract<31:24>(v2051)
  t583 = extract<23:16>(v2051)
  t584 = extract<15:8>(v2051)
  t585 = extract<63:56>(v2247)
  t586 = extract<55:48>(v2247)
  t587 = extract<47:40>(v2247)
  t588 = extract<39:32>(v2247)
  t589 = extract<31:24>(v2247)
  t590 = extract<23:16>(v2247)
  t591 = extract<15:8>(v2247)
  t592 = extract<63:56>(v2058)
  t593 = extract<55:48>(v2058)
  t594 = extract<47:40>(v2058)
  t595 = extract<39:32>(v2058)
  t596 = extract<31:24>(v2058)
  t597 = extract<23:16>(v2058)
  t598 = extract<15:8>(v2058)
  t599 = extract<63:56>(v2053)
  t600 = extract<55:48>(v2053)
  t601 = extract<47:40>(v2053)
  t602 = extract<39:32>(v2053)
  t603 = extract<31:24>(v2053)
  t604 = extract<23:16>(v2053)
  t605 = extract<15:8>(v2053)
  t606 = extract<63:56>(v2057)
  t607 = extract<55:48>(v2057)
  t608 = extract<47:40>(v2057)
  t609 = extract<39:32>(v2057)
  t610 = extract<31:24>(v2057)
  t611 = extract<23:16>(v2057)
  t612 = extract<15:8>(v2057)
  t613 = (v3344 - v3351)
  t614 = (extract<31:0>(v3365) & extract<31:0>(v3291))
  t615 = extract<63:56>(v3379)
  t616 = extract<55:48>(v3379)
  t617 = extract<47:40>(v3379)
  t618 = extract<39:32>(v3379)
  t619 = extract<31:24>(v3379)
  t620 = extract<23:16>(v3379)
  t621 = extract<15:8>(v3379)
  t622 = extract<63:56>(v3827)
  t623 = extract<55:48>(v3827)
  t624 = extract<47:40>(v3827)
  t625 = extract<39:32>(v3827)
  t626 = extract<31:24>(v3827)
  t627 = extract<23:16>(v3827)
  t628 = extract<15:8>(v3827)
  t629 = extract<63:56>(v3626)
  t630 = extract<55:48>(v3626)
  t631 = extract<47:40>(v3626)
  t632 = extract<39:32>(v3626)
  t633 = extract<31:24>(v3626)
  t634 = extract<23:16>(v3626)
  t635 = extract<15:8>(v3626)
  t636 = extract<63:56>(v3066)
  t637 = extract<55:48>(v3066)
  t638 = extract<47:40>(v3066)
  t639 = extract<39:32>(v3066)
  t640 = extract<31:24>(v3066)
  t641 = extract<23:16>(v3066)
  t642 = extract<15:8>(v3066)
  t643 = extract<63:56>(v4243)
  t644 = extract<55:48>(v4243)
  t645 = extract<47:40>(v4243)
  t646 = extract<39:32>(v4243)
  t647 = extract<31:24>(v4243)
  t648 = extract<23:16>(v4243)
  t649 = extract<15:8>(v4243)
  t650 = extract<63:56>(v4258)
  t651 = extract<55:48>(v4258)
  t652 = extract<47:40>(v4258)
  t653 = extract<39:32>(v4258)
  t654 = extract<31:24>(v4258)
  t655 = extract<23:16>(v4258)
  t656 = extract<15:8>(v4258)
  t657 = (v4306 - v4313)
  t658 = extract<63:56>(v4096)
  t659 = extract<55:48>(v4096)
  t660 = extract<47:40>(v4096)
  t661 = extract<39:32>(v4096)
  t662 = extract<31:24>(v4096)
  t663 = extract<23:16>(v4096)
  t664 = extract<15:8>(v4096)
  t665 = extract<63:56>(v4749)
  t666 = extract<55:48>(v4749)
  t667 = extract<47:40>(v4749)
  t668 = extract<39:32>(v4749)
  t669 = extract<31:24>(v4749)
  t670 = extract<23:16>(v4749)
  t671 = extract<15:8>(v4749)
  t672 = (v4780 - v4787)
  t673 = extract<63:56>(v4967)
  t674 = extract<55:48>(v4967)
  t675 = extract<47:40>(v4967)
  t676 = extract<39:32>(v4967)
  t677 = extract<31:24>(v4967)
  t678 = extract<23:16>(v4967)
  t679 = extract<15:8>(v4967)
  t680 = extract<63:56>(v5075)
  t681 = extract<55:48>(v5075)
  t682 = extract<47:40>(v5075)
  t683 = extract<39:32>(v5075)
  t684 = extract<31:24>(v5075)
  t685 = extract<23:16>(v5075)
  t686 = extract<15:8>(v5075)
  t687 = extract<63:56>(v5108)
  t688 = extract<55:48>(v5108)
  t689 = extract<47:40>(v5108)
  t690 = extract<39:32>(v5108)
  t691 = extract<31:24>(v5108)
  t692 = extract<23:16>(v5108)
  t693 = extract<15:8>(v5108)
  t694 = extract<63:56>(v5170)
  t695 = extract<55:48>(v5170)
  t696 = extract<47:40>(v5170)
  t697 = extract<39:32>(v5170)
  t698 = extract<31:24>(v5170)
  t699 = extract<23:16>(v5170)
  t700 = extract<15:8>(v5170)
  t701 = (v5222 - v5229)
  t702 = (v5229 - v5253)
  t703 = (extract<31:0>(v5251) - zext<?>(v5262))
  t704 = extract<63:56>(v5305)
  t705 = extract<55:48>(v5305)
  t706 = extract<47:40>(v5305)
  t707 = extract<39:32>(v5305)
  t708 = extract<31:24>(v5305)
  t709 = extract<23:16>(v5305)
  t710 = extract<15:8>(v5305)
  t711 = extract<63:56>(v5338)
  t712 = extract<55:48>(v5338)
  t713 = extract<47:40>(v5338)
  t714 = extract<39:32>(v5338)
  t715 = extract<31:24>(v5338)
  t716 = extract<23:16>(v5338)
  t717 = extract<15:8>(v5338)
  t718 = extract<63:56>(v5551)
  t719 = extract<55:48>(v5551)
  t720 = extract<47:40>(v5551)
  t721 = extract<39:32>(v5551)
  t722 = extract<31:24>(v5551)
  t723 = extract<23:16>(v5551)
  t724 = extract<15:8>(v5551)
  t725 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v5347, v5348, v5349, v5350, v5351, v5352, v5353, v5354)
  t726 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t727 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t728 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t729 = concat(v5314, v5315, v5316, v5317, v5318, v5319, v5320, v5321, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t730 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t731 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t732 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v5179, v5180, v5181, v5182, v5183, v5184, v5185, v5186)
  t733 = concat(v5117, v5118, v5119, v5120, v5121, v5122, v5123, v5124, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t734 = concat(v5084, v5085, v5086, v5087, v5088, v5089, v5090, v5091, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t735 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v5007, v5008, v5009, v5010, v5011, v5012, v5013, v5014)
  t736 = extract<63:56>(v6553)
  t737 = extract<55:48>(v6553)
  t738 = extract<47:40>(v6553)
  t739 = extract<39:32>(v6553)
  t740 = extract<31:24>(v6553)
  t741 = extract<23:16>(v6553)
  t742 = extract<15:8>(v6553)
  t743 = extract<63:56>(v6574)
  t744 = extract<55:48>(v6574)
  t745 = extract<47:40>(v6574)
  t746 = extract<39:32>(v6574)
  t747 = extract<31:24>(v6574)
  t748 = extract<23:16>(v6574)
  t749 = extract<15:8>(v6574)
  t750 = extract<63:56>(v5708)
  t751 = extract<55:48>(v5708)
  t752 = extract<47:40>(v5708)
  t753 = extract<39:32>(v5708)
  t754 = extract<31:24>(v5708)
  t755 = extract<23:16>(v5708)
  t756 = extract<15:8>(v5708)
  t757 = (v6641 - v6652)
  t758 = (((~(v6656) & ~(v6660)) == 1) ? 0x1 : 0x0)
  t759 = (v6641 - v6668)
  t760 = (v6641 - v6682)
  t761 = (((v6686 == 1) ? 0x1 : 0x0) | (((~(v6656) & ~(v6660)) == 1) ? 0x1 : 0x0))
  t762 = zext<?>(v6714)
  t763 = extract<63:56>(v6762)
  t764 = extract<55:48>(v6762)
  t765 = extract<47:40>(v6762)
  t766 = extract<39:32>(v6762)
  t767 = extract<31:24>(v6762)
  t768 = extract<23:16>(v6762)
  t769 = extract<15:8>(v6762)
  t770 = extract<63:56>(v6792)
  t771 = extract<55:48>(v6792)
  t772 = extract<47:40>(v6792)
  t773 = extract<39:32>(v6792)
  t774 = extract<31:24>(v6792)
  t775 = extract<23:16>(v6792)
  t776 = extract<15:8>(v6792)
  t777 = extract<63:56>(v6850)
  t778 = extract<55:48>(v6850)
  t779 = extract<47:40>(v6850)
  t780 = extract<39:32>(v6850)
  t781 = extract<31:24>(v6850)
  t782 = extract<23:16>(v6850)
  t783 = extract<15:8>(v6850)
  t784 = (v7189 - v7196)
  t785 = (extract<31:0>(v7210) & extract<31:0>(v7136))
  t786 = (v6641 - v7226)
  t787 = extract<31:0>(v6641)
  t788 = extract<63:56>(v6641)
  t789 = extract<55:48>(v6641)
  t790 = extract<47:40>(v6641)
  t791 = extract<39:32>(v6641)
  t792 = extract<31:24>(v6641)
  t793 = extract<23:16>(v6641)
  t794 = extract<15:8>(v6641)
  t795 = (v7430 & extract<31:0>(v7243))
  t796 = extract<63:56>(v7445)
  t797 = extract<55:48>(v7445)
  t798 = extract<47:40>(v7445)
  t799 = extract<39:32>(v7445)
  t800 = extract<31:24>(v7444)
  t801 = extract<23:16>(v7444)
  t802 = extract<15:8>(v7444)
  t803 = extract<63:56>(v7206)
  t804 = extract<55:48>(v7206)
  t805 = extract<47:40>(v7206)
  t806 = extract<39:32>(v7206)
  t807 = extract<31:24>(v7206)
  t808 = extract<23:16>(v7206)
  t809 = extract<15:8>(v7206)
  t810 = (v7555 - v7562)
  t811 = ((((~(v7237) & ~(v7241)) == 1) ? 0x1 : 0x0) & ((v7482 == 1) ? 0x1 : 0x0))
  t812 = zext<?>(v7583)
  t813 = (extract<31:0>(v7581) & v7584)
  t814 = extract<63:56>(v7628)
  t815 = extract<55:48>(v7628)
  t816 = extract<47:40>(v7628)
  t817 = extract<39:32>(v7628)
  t818 = extract<31:24>(v7627)
  t819 = extract<23:16>(v7627)
  t820 = extract<15:8>(v7627)
  t821 = extract<63:56>(v7224)
  t822 = extract<55:48>(v7224)
  t823 = extract<47:40>(v7224)
  t824 = extract<39:32>(v7224)
  t825 = extract<31:24>(v7224)
  t826 = extract<23:16>(v7224)
  t827 = extract<15:8>(v7224)
  t828 = extract<63:56>(v7677)
  t829 = extract<55:48>(v7677)
  t830 = extract<47:40>(v7677)
  t831 = extract<39:32>(v7677)
  t832 = extract<31:24>(v7677)
  t833 = extract<23:16>(v7677)
  t834 = extract<15:8>(v7677)
  t835 = extract<63:56>(v7473)
  t836 = extract<55:48>(v7473)
  t837 = extract<47:40>(v7473)
  t838 = extract<39:32>(v7473)
  t839 = extract<31:24>(v7473)
  t840 = extract<23:16>(v7473)
  t841 = extract<15:8>(v7473)
  t842 = extract<63:56>(v7912)
  t843 = extract<55:48>(v7912)
  t844 = extract<47:40>(v7912)
  t845 = extract<39:32>(v7912)
  t846 = extract<31:24>(v7912)
  t847 = extract<23:16>(v7912)
  t848 = extract<15:8>(v7912)
  t849 = (extract<7:0>(v6641) & (((~(v6672) & ~(v6676)) == 1) ? 0x1 : 0x0))
  t850 = zext<?>(v7965)
  t851 = extract<63:56>(v7967)
  t852 = extract<55:48>(v7967)
  t853 = extract<47:40>(v7967)
  t854 = extract<39:32>(v7967)
  t855 = extract<31:24>(v7966)
  t856 = extract<23:16>(v7966)
  t857 = extract<15:8>(v7966)
  t858 = extract<63:56>(v7980)
  t859 = extract<55:48>(v7980)
  t860 = extract<47:40>(v7980)
  t861 = extract<39:32>(v7980)
  t862 = extract<31:24>(v7980)
  t863 = extract<23:16>(v7980)
  t864 = extract<15:8>(v7980)
  t865 = extract<63:56>(v6911)
  t866 = extract<55:48>(v6911)
  t867 = extract<47:40>(v6911)
  t868 = extract<39:32>(v6911)
  t869 = extract<31:24>(v6911)
  t870 = extract<23:16>(v6911)
  t871 = extract<15:8>(v6911)
  t872 = extract<63:56>(v8068)
  t873 = extract<55:48>(v8068)
  t874 = extract<47:40>(v8068)
  t875 = extract<39:32>(v8068)
  t876 = extract<31:24>(v8068)
  t877 = extract<23:16>(v8068)
  t878 = extract<15:8>(v8068)
  t879 = extract<63:56>(v8096)
  t880 = extract<55:48>(v8096)
  t881 = extract<47:40>(v8096)
  t882 = extract<39:32>(v8096)
  t883 = extract<31:24>(v8096)
  t884 = extract<23:16>(v8096)
  t885 = extract<15:8>(v8096)
  t886 = extract<63:56>(v8111)
  t887 = extract<55:48>(v8111)
  t888 = extract<47:40>(v8111)
  t889 = extract<39:32>(v8111)
  t890 = extract<31:24>(v8111)
  t891 = extract<23:16>(v8111)
  t892 = extract<15:8>(v8111)
  t893 = extract<63:56>(v8128)
  t894 = extract<55:48>(v8128)
  t895 = extract<47:40>(v8128)
  t896 = extract<39:32>(v8128)
  t897 = extract<31:24>(v8128)
  t898 = extract<23:16>(v8128)
  t899 = extract<15:8>(v8128)
  t900 = (v8159 - v8166)
  t901 = (((v8000 == 1) ? 0x1 : 0x0) & (((~(v6672) & ~(v6676)) == 1) ? 0x1 : 0x0))
  t902 = zext<?>(v8180)
  t903 = (extract<31:0>(v8178) & v8181)
  t904 = extract<63:56>(v8185)
  t905 = extract<55:48>(v8185)
  t906 = extract<47:40>(v8185)
  t907 = extract<39:32>(v8185)
  t908 = extract<31:24>(v8184)
  t909 = extract<23:16>(v8184)
  t910 = extract<15:8>(v8184)
  t911 = extract<63:56>(v7947)
  t912 = extract<55:48>(v7947)
  t913 = extract<47:40>(v7947)
  t914 = extract<39:32>(v7947)
  t915 = extract<31:24>(v7947)
  t916 = extract<23:16>(v7947)
  t917 = extract<15:8>(v7947)
  t918 = extract<63:56>(v8348)
  t919 = extract<55:48>(v8348)
  t920 = extract<47:40>(v8348)
  t921 = extract<39:32>(v8348)
  t922 = extract<31:24>(v8348)
  t923 = extract<23:16>(v8348)
  t924 = extract<15:8>(v8348)
  t925 = (extract<7:0>(v8524) & (((~(v6656) & ~(v6660)) == 1) ? 0x1 : 0x0))
  t926 = zext<?>(v8535)
  t927 = extract<63:56>(v8537)
  t928 = extract<55:48>(v8537)
  t929 = extract<47:40>(v8537)
  t930 = extract<39:32>(v8537)
  t931 = extract<31:24>(v8536)
  t932 = extract<23:16>(v8536)
  t933 = extract<15:8>(v8536)
  t934 = extract<63:56>(v8607)
  t935 = extract<55:48>(v8607)
  t936 = extract<47:40>(v8607)
  t937 = extract<39:32>(v8607)
  t938 = extract<31:24>(v8607)
  t939 = extract<23:16>(v8607)
  t940 = extract<15:8>(v8607)
  t941 = (v8638 - v8645)
  t942 = (((v8559 == 1) ? 0x1 : 0x0) & (((~(v6656) & ~(v6660)) == 1) ? 0x1 : 0x0))
  t943 = zext<?>(v8702)
  t944 = (extract<31:0>(v8662) & v8703)
  t945 = extract<31:0>(v8836)
  t946 = ~(extract<7:0>(v8836))
  t947 = zext<?>(v8843)
  t948 = (v8844 & 0x1)
  t949 = extract<63:56>(v8828)
  t950 = extract<55:48>(v8828)
  t951 = extract<47:40>(v8828)
  t952 = extract<39:32>(v8828)
  t953 = extract<31:24>(v8828)
  t954 = extract<23:16>(v8828)
  t955 = extract<15:8>(v8828)
  t956 = extract<63:56>(v8941)
  t957 = extract<55:48>(v8941)
  t958 = extract<47:40>(v8941)
  t959 = extract<39:32>(v8941)
  t960 = extract<31:24>(v8941)
  t961 = extract<23:16>(v8941)
  t962 = extract<15:8>(v8941)
  t963 = extract<63:56>(v8974)
  t964 = extract<55:48>(v8974)
  t965 = extract<47:40>(v8974)
  t966 = extract<39:32>(v8974)
  t967 = extract<31:24>(v8974)
  t968 = extract<23:16>(v8974)
  t969 = extract<15:8>(v8974)
  t970 = extract<63:56>(v9036)
  t971 = extract<55:48>(v9036)
  t972 = extract<47:40>(v9036)
  t973 = extract<39:32>(v9036)
  t974 = extract<31:24>(v9036)
  t975 = extract<23:16>(v9036)
  t976 = extract<15:8>(v9036)
  t977 = (v9088 - v9095)
  t978 = (v9095 - v9119)
  t979 = (extract<31:0>(v9117) - zext<?>(v9128))
  t980 = extract<63:56>(v9171)
  t981 = extract<55:48>(v9171)
  t982 = extract<47:40>(v9171)
  t983 = extract<39:32>(v9171)
  t984 = extract<31:24>(v9171)
  t985 = extract<23:16>(v9171)
  t986 = extract<15:8>(v9171)
  t987 = extract<63:56>(v9204)
  t988 = extract<55:48>(v9204)
  t989 = extract<47:40>(v9204)
  t990 = extract<39:32>(v9204)
  t991 = extract<31:24>(v9204)
  t992 = extract<23:16>(v9204)
  t993 = extract<15:8>(v9204)
  t994 = extract<63:56>(v9370)
  t995 = extract<55:48>(v9370)
  t996 = extract<47:40>(v9370)
  t997 = extract<39:32>(v9370)
  t998 = extract<31:24>(v9370)
  t999 = extract<23:16>(v9370)
  t1000 = extract<15:8>(v9370)
  t1001 = extract<63:56>(v9417)
  t1002 = extract<55:48>(v9417)
  t1003 = extract<47:40>(v9417)
  t1004 = extract<39:32>(v9417)
  t1005 = extract<31:24>(v9417)
  t1006 = extract<23:16>(v9417)
  t1007 = extract<15:8>(v9417)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18017abec: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1813bcb31: mov rbp, rsp
    rbp = v2770;

    // 0x1813bcb3b: mov r13, r12
    r13 = v2673;

    // 0x1813bcb3e: mov r9, qword ptr [r12 + 0x78]
    r9 = v2048;

    // 0x1813bcb43: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1813bcb4b: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1813bcb6d: seta bl
    rbx = t1;

    // 0x1813bcbaf: mov rsi, rdx
    rsi = v2875;

    // 0x1813bcbb2: mov r10, rdi
    r10 = v2802;

    // 0x1813bcbc5: imul rdi, rcx
    rdi = v2897;

    // 0x1813bcc0e: imul rsi, rcx
    rsi = v2985;

    // 0x1813bcc29: mov rdi, r9
    rdi = v2794;

    // 0x1813bcc2c: xor rdi, rdx
    rdi = t2;

    // 0x1813bcc2f: imul rdi, rdx
    rdi = t3;

    // 0x1813bcc33: mov rcx, rdi
    rcx = v3035;

    // 0x1813bcc36: shr rcx, 0x3c
    rcx = t4;

    // 0x1813bcc3a: mov rsi, rdi
    rsi = v3035;

    // 0x1813bcc3d: shr rsi, 0x20
    rsi = t5;

    // 0x1813bcc41: shr rsi, cl
    rsi = t6;

    // 0x1813bcc4e: mov r11, r9
    r11 = v2794;

    // 0x1813bcc51: xor r9, r8
    r9 = t7;

    // 0x1813bcc54: imul r9, r8
    r9 = t8;

    // 0x1813bcc58: mov rcx, r9
    rcx = v3075;

    // 0x1813bcc5b: shr rcx, 0x3c
    rcx = t9;

    // 0x1813bcc5f: mov rax, r9
    rax = v3075;

    // 0x1813bcc62: shr rax, 0x20
    rax = t10;

    // 0x1813bcc66: shr rax, cl
    rax = t11;

    // 0x1813bcc69: xor rsi, rdi
    rsi = t12;

    // 0x1813bcc6c: imul rsi, rdx
    rsi = t13;

    // 0x1813bcc70: xor rax, r9
    rax = t14;

    // 0x1813bcc73: imul rax, r8
    rax = t15;

    // 0x1813bcc77: xor rsi, rax
    rsi = t16;

    // 0x1813bcc84: add rdx, rsi
    rdx = t17;

    // 0x1813bcc91: mov rdi, r11
    rdi = v3066;

    // 0x1813bcc94: xor rdi, rsi
    rdi = t18;

    // 0x1813bcc97: imul rdi, rsi
    rdi = t19;

    // 0x1813bcc9b: mov rcx, rdi
    rcx = v3154;

    // 0x1813bcc9e: shr rcx, 0x3c
    rcx = t20;

    // 0x1813bcca2: mov r8, rdi
    r8 = v3154;

    // 0x1813bcca5: shr r8, 0x20
    r8 = t21;

    // 0x1813bcca9: shr r8, cl
    r8 = t22;

    // 0x1813bccac: xor r8, rdi
    r8 = t23;

    // 0x1813bccaf: imul r8, rsi
    r8 = t24;

    // 0x1813bccb3: xor r8, rax
    r8 = t25;

    // 0x1813bccc0: xor rdi, r8
    rdi = t26;

    // 0x1813bcccd: mov r8, r11
    r8 = v3066;

    // 0x1813bccd0: xor r8, rsi
    r8 = t27;

    // 0x1813bccd3: imul r8, rsi
    r8 = t28;

    // 0x1813bccd7: mov rcx, r8
    rcx = v3221;

    // 0x1813bccda: shr rcx, 0x3c
    rcx = t29;

    // 0x1813bccde: mov r9, r8
    r9 = v3221;

    // 0x1813bcce1: shr r9, 0x20
    r9 = t30;

    // 0x1813bcce5: shr r9, cl
    r9 = t31;

    // 0x1813bcce8: xor r9, r8
    r9 = t32;

    // 0x1813bcceb: imul r9, rsi
    r9 = t33;

    // 0x1813bccef: xor r9, rax
    r9 = t34;

    // 0x1813bccfc: xor rcx, r9
    rcx = t35;

    // 0x1813bcd01: or rcx, rdi
    rcx = t36;

    // 0x1813bcd04: sete sil
    rsi = t37;

    // 0x1813bcd12: mov r8, r11
    r8 = v3066;

    // 0x1813bcd15: xor r8, rdi
    r8 = t38;

    // 0x1813bcd18: imul r8, rdi
    r8 = t39;

    // 0x1813bcd1c: mov rcx, r8
    rcx = v3304;

    // 0x1813bcd1f: shr rcx, 0x3c
    rcx = t40;

    // 0x1813bcd23: mov r9, r8
    r9 = v3304;

    // 0x1813bcd26: shr r9, 0x20
    r9 = t41;

    // 0x1813bcd2a: shr r9, cl
    r9 = t42;

    // 0x1813bcd2d: xor r9, r8
    r9 = t43;

    // 0x1813bcd30: imul r9, rdi
    r9 = t44;

    // 0x1813bcd34: xor r9, rax
    r9 = t45;

    // 0x1813bcd44: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x1813bcd51: sete al
    rax = t46;

    // 0x1813bcd54: and eax, esi
    rax = t47;

    // 0x1813bcd56: imul rax, rdx
    rax = t48;

    // 0x1813bcd5a: mov r10, rax
    r10 = v3375;

    // 0x1813bcd79: mov rdx, r14
    rdx = v3361;

    // 0x1813bcd7c: xor rdx, rdi
    rdx = v3400;

    // 0x1813bcd83: mov rcx, rdx
    rcx = v3411;

    // 0x1813bcd8a: mov rsi, rdx
    rsi = v3411;

    // 0x1813bcd91: shr rsi, cl
    rsi = v3426;

    // 0x1813bcda1: mov r9, r14
    r9 = v3361;

    // 0x1813bcda4: xor r9, r8
    r9 = v3447;

    // 0x1813bcdab: mov rcx, r9
    rcx = v3458;

    // 0x1813bcdb2: mov rdx, r9
    rdx = v3458;

    // 0x1813bcdd4: mov r8, r14
    r8 = v3361;

    // 0x1813bcdd7: xor r8, rdi
    r8 = v3509;

    // 0x1813bcdde: mov rcx, r8
    rcx = v3520;

    // 0x1813bcde5: mov r9, r8
    r9 = v3520;

    // 0x1813bce2d: sub r12, r10
    r12 = t49;

    // 0x1813bce30: imul r12, rdi
    r12 = v3618;

    // 0x1813bce45: mov r8, r14
    r8 = v3361;

    // 0x1813bce4f: xor r8, rdi
    r8 = v3639;

    // 0x1813bce56: mov rcx, r8
    rcx = v3661;

    // 0x1813bce5d: mov r9, r8
    r9 = v3661;

    // 0x1813bce87: mov r8, rsi
    r8 = v3732;

    // 0x1813bce97: mov rdi, r14
    rdi = v3361;

    // 0x1813bce9a: xor rdi, rsi
    rdi = v3738;

    // 0x1813bcea1: mov rcx, rdi
    rcx = v3749;

    // 0x1813bcea8: mov r9, rdi
    r9 = v3749;

    // 0x1813bceb5: mov rbx, r8
    rbx = v3778;

    // 0x1813bcecd: sub r9, r10
    r9 = t50;

    // 0x1813bced7: mov rax, r9
    rax = v3827;

    // 0x1813bcede: sub rax, r12
    rax = t51;

    // 0x1813bceeb: mov rdi, r11
    rdi = v3066;

    // 0x1813bceee: xor rdi, rsi
    rdi = t52;

    // 0x1813bcef1: imul rdi, rsi
    rdi = t53;

    // 0x1813bcef5: mov rcx, rdi
    rcx = v3878;

    // 0x1813bcef8: shr rcx, 0x3c
    rcx = t54;

    // 0x1813bcefc: mov rdx, rdi
    rdx = v3878;

    // 0x1813bceff: shr rdx, 0x20
    rdx = t55;

    // 0x1813bcf03: shr rdx, cl
    rdx = t56;

    // 0x1813bcf10: add r9, rax
    r9 = t57;

    // 0x1813bcf13: xor rdx, rdi
    rdx = t58;

    // 0x1813bcf16: imul rdx, rsi
    rdx = t59;

    // 0x1813bcf24: mov rsi, r11
    rsi = v3066;

    // 0x1813bcf27: xor rsi, rax
    rsi = t60;

    // 0x1813bcf2a: imul rsi, rax
    rsi = t61;

    // 0x1813bcf2e: mov rcx, rsi
    rcx = v3939;

    // 0x1813bcf31: shr rcx, 0x3c
    rcx = t62;

    // 0x1813bcf35: mov rdi, rsi
    rdi = v3939;

    // 0x1813bcf38: shr rdi, 0x20
    rdi = t63;

    // 0x1813bcf3c: shr rdi, cl
    rdi = t64;

    // 0x1813bcf3f: xor rdi, rsi
    rdi = t65;

    // 0x1813bcf42: imul rdi, rax
    rdi = t66;

    // 0x1813bcf46: xor rdi, rdx
    rdi = t67;

    // 0x1813bcf53: xor rax, rdi
    rax = t68;

    // 0x1813bcf60: mov rdi, r11
    rdi = v3066;

    // 0x1813bcf63: xor rdi, rsi
    rdi = t69;

    // 0x1813bcf66: imul rdi, rsi
    rdi = t70;

    // 0x1813bcf6a: mov rcx, rdi
    rcx = v4006;

    // 0x1813bcf6d: shr rcx, 0x3c
    rcx = t71;

    // 0x1813bcf71: mov r8, rdi
    r8 = v4006;

    // 0x1813bcf74: shr r8, 0x20
    r8 = t72;

    // 0x1813bcf78: shr r8, cl
    r8 = t73;

    // 0x1813bcf7b: xor r8, rdi
    r8 = t74;

    // 0x1813bcf7e: imul r8, rsi
    r8 = t75;

    // 0x1813bcf82: xor r8, rdx
    r8 = t76;

    // 0x1813bcf8f: xor rcx, r8
    rcx = t77;

    // 0x1813bcfa3: add r12, r10
    r12 = t78;

    // 0x1813bcfa6: add r12, r9
    r12 = v4088;

    // 0x1813bcfb3: sub r8, r12
    r8 = t79;

    // 0x1813bcfc9: or rcx, rax
    rcx = t80;

    // 0x1813bcfcc: sete al
    rax = t81;

    // 0x1813bcfd9: mov r9, r11
    r9 = v3066;

    // 0x1813bcfdc: mov r14, r11
    r14 = v3066;

    // 0x1813bcfe3: xor r9, rdi
    r9 = t82;

    // 0x1813bcfe6: imul r9, rdi
    r9 = t83;

    // 0x1813bcfea: mov rcx, r9
    rcx = v4175;

    // 0x1813bcfed: shr rcx, 0x3c
    rcx = t84;

    // 0x1813bcff1: mov r11, r9
    r11 = v4175;

    // 0x1813bcff4: shr r11, 0x20
    r11 = t85;

    // 0x1813bcff8: shr r11, cl
    r11 = t86;

    // 0x1813bcfff: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x1813bd007: mov r15, qword ptr [r13 + 0x38]
    r15 = v2050;

    // 0x1813bd00b: mov rcx, qword ptr [r13 + 0x50]
    rcx = v2234;

    // 0x1813bd013: mov rcx, qword ptr [r13 + 0x80]
    rcx = v2049;

    // 0x1813bd01e: mov r10, qword ptr [r13 + 0xb8]
    r10 = v2054;

    // 0x1813bd025: mov rcx, qword ptr [r13 + 0xc8]
    rcx = v2051;

    // 0x1813bd03a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2917;

    // 0x1813bd03e: mov r8, qword ptr [rbp - 0x18]
    r8 = v2947;

    // 0x1813bd046: xor r11, r9
    r11 = t87;

    // 0x1813bd049: imul r11, rdi
    r11 = t88;

    // 0x1813bd04d: and al, bl
    rax = t89;

    // 0x1813bd04f: xor r11, rdx
    r11 = t90;

    // 0x1813bd064: sete cl
    rcx = t91;

    // 0x1813bd06c: mov rsi, rcx
    rsi = v4329;

    // 0x1813bd07d: mov rdi, r14
    rdi = v4155;

    // 0x1813bd080: xor rdi, rax
    rdi = t92;

    // 0x1813bd083: imul rdi, rax
    rdi = t93;

    // 0x1813bd087: mov rcx, rdi
    rcx = v4360;

    // 0x1813bd08a: shr rcx, 0x3c
    rcx = t94;

    // 0x1813bd08e: mov r9, rdi
    r9 = v4360;

    // 0x1813bd091: shr r9, 0x20
    r9 = t95;

    // 0x1813bd095: shr r9, cl
    r9 = t96;

    // 0x1813bd098: xor r9, rdi
    r9 = t97;

    // 0x1813bd09b: imul r9, rax
    r9 = t98;

    // 0x1813bd09f: xor r9, rdx
    r9 = t99;

    // 0x1813bd0a2: mov rax, r9
    rax = v4400;

    // 0x1813bd0a9: sub rax, r12
    rax = t100;

    // 0x1813bd0ac: mov r8, qword ptr [rbp - 0x28]
    r8 = v4127;

    // 0x1813bd0b0: sub rax, r8
    rax = v4420;

    // 0x1813bd0bd: add r14, rax
    r14 = t101;

    // 0x1813bd0ca: mov r11, r10
    r11 = v4256;

    // 0x1813bd0cd: xor r11, rax
    r11 = t102;

    // 0x1813bd0d0: imul r11, rax
    r11 = t103;

    // 0x1813bd0d4: mov rcx, r11
    rcx = v4459;

    // 0x1813bd0d7: shr rcx, 0x3c
    rcx = t104;

    // 0x1813bd0db: mov rdx, r11
    rdx = v4459;

    // 0x1813bd0de: shr rdx, 0x20
    rdx = t105;

    // 0x1813bd0e2: shr rdx, cl
    rdx = t106;

    // 0x1813bd0f1: add rcx, r12
    rcx = v4096;

    // 0x1813bd0fe: sub rbx, rcx
    rbx = t107;

    // 0x1813bd101: xor rdx, r11
    rdx = t108;

    // 0x1813bd104: imul rdx, rax
    rdx = t109;

    // 0x1813bd112: mov rax, r10
    rax = v4256;

    // 0x1813bd115: xor rax, r11
    rax = t110;

    // 0x1813bd118: imul rax, r11
    rax = t111;

    // 0x1813bd11c: mov rcx, rax
    rcx = v4545;

    // 0x1813bd11f: shr rcx, 0x3c
    rcx = t112;

    // 0x1813bd123: mov rsi, rax
    rsi = v4545;

    // 0x1813bd126: shr rsi, 0x20
    rsi = t113;

    // 0x1813bd12a: shr rsi, cl
    rsi = t114;

    // 0x1813bd12d: xor rsi, rax
    rsi = t115;

    // 0x1813bd130: imul rsi, r11
    rsi = t116;

    // 0x1813bd134: xor rdx, rsi
    rdx = t117;

    // 0x1813bd141: xor r11, rdx
    r11 = t118;

    // 0x1813bd14e: mov r8, r10
    r8 = v4256;

    // 0x1813bd151: xor r8, rax
    r8 = t119;

    // 0x1813bd154: imul r8, rax
    r8 = t120;

    // 0x1813bd158: mov rcx, r8
    rcx = v4612;

    // 0x1813bd15b: shr rcx, 0x3c
    rcx = t121;

    // 0x1813bd15f: mov rdx, r8
    rdx = v4612;

    // 0x1813bd162: shr rdx, 0x20
    rdx = t122;

    // 0x1813bd166: shr rdx, cl
    rdx = t123;

    // 0x1813bd169: xor rdx, r8
    rdx = t124;

    // 0x1813bd16c: imul rdx, rax
    rdx = t125;

    // 0x1813bd170: xor rdx, rsi
    rdx = t126;

    // 0x1813bd17d: xor rax, rdx
    rax = t127;

    // 0x1813bd180: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2798;

    // 0x1813bd184: mov dl, byte ptr [rbp - 1]
    rdx = t128;

    // 0x1813bd194: or rax, r11
    rax = t129;

    // 0x1813bd197: sete al
    rax = t130;

    // 0x1813bd1a4: mov r11, r10
    r11 = v4256;

    // 0x1813bd1a7: xor r11, rdi
    r11 = t131;

    // 0x1813bd1aa: imul r11, rdi
    r11 = t132;

    // 0x1813bd1ae: mov rcx, r11
    rcx = v4716;

    // 0x1813bd1b1: shr rcx, 0x3c
    rcx = t133;

    // 0x1813bd1b5: mov r8, r11
    r8 = v4716;

    // 0x1813bd1b8: shr r8, 0x20
    r8 = t134;

    // 0x1813bd1bc: shr r8, cl
    r8 = t135;

    // 0x1813bd1c9: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3005;

    // 0x1813bd1d0: mov r12, qword ptr [rbp - 0x30]
    r12 = v3066;

    // 0x1813bd1d8: xor r8, r11
    r8 = t136;

    // 0x1813bd1db: imul r8, rdi
    r8 = t137;

    // 0x1813bd1df: and al, dl
    rax = t138;

    // 0x1813bd1e1: xor r8, rsi
    r8 = t139;

    // 0x1813bd1f4: sete r11b
    r11 = t140;

    // 0x1813bd202: xor r10, rdx
    r10 = t141;

    // 0x1813bd205: imul r10, rdx
    r10 = t142;

    // 0x1813bd209: mov rcx, r10
    rcx = v4815;

    // 0x1813bd20c: shr rcx, 0x3c
    rcx = t143;

    // 0x1813bd210: mov r8, r10
    r8 = v4815;

    // 0x1813bd213: shr r8, 0x20
    r8 = t144;

    // 0x1813bd217: shr r8, cl
    r8 = t145;

    // 0x1813bd220: xor r8, r10
    r8 = t146;

    // 0x1813bd223: imul r8, rdx
    r8 = t147;

    // 0x1813bd227: xor r8, rsi
    r8 = t148;

    // 0x1813bd22a: sub r8, qword ptr [rbp - 0x50]
    r8 = t149;

    // 0x1813bd22e: sub r8, qword ptr [rbp - 0x28]
    r8 = v4871;

    // 0x1813bd232: sub r8, r14
    r8 = v4879;

    // 0x1813bd235: sub r8, rbx
    r8 = v4887;

    // 0x1813bd242: add rcx, r8
    rcx = t150;

    // 0x1813bd245: mov rax, qword ptr [rbp - 0x48]
    rax = v4215;

    // 0x1813bd249: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3379;

    // 0x1813bd24d: lea rsi, [rdx + rax]
    rsi = t151;

    // 0x1813bd251: mov r12, qword ptr [rbp - 0x60]
    r12 = v3626;

    // 0x1813bd255: add r12, rsi
    r12 = t152;

    // 0x1813bd258: add r12, qword ptr [rbp - 0x68]
    r12 = v4921;

    // 0x1813bd25c: add r12, qword ptr [rbp - 0x18]
    r12 = v4929;

    // 0x1813bd260: add r12, rbx
    r12 = v4937;

    // 0x1813bd271: add r12, rax
    r12 = t153;

    // 0x1813bd274: add r12, rcx
    r12 = v4959;

    // 0x1813bd277: mov r14, qword ptr [rbp - 0x38]
    r14 = v2798;

    // 0x1813bd286: or rdx, qword ptr [rbp - 0xb8]
    rdx = v2851;

    // 0x1813bd28d: or r11, qword ptr [rbp - 0x10]
    r11 = v4679;

    // 0x1813bd291: mov rax, qword ptr [rbp - 0x58]
    rax = v2792;

    // 0x1813bd298: mov rdi, r15
    rdi = v4228;

    // 0x1813bd29b: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4243;

    // 0x1813bd29f: sub rdi, rbx
    rdi = t154;

    // 0x1813bd2a2: mov r13, qword ptr [rbp - 0x20]
    r13 = v4329;

    // 0x1813bd2a6: or rdx, r13
    rdx = v4990;

    // 0x1813bd2a9: or rdx, r11
    rdx = v5031;

    // 0x1813bd2ac: imul rdi, rdx
    rdi = v5021;

    // 0x1813bd2b9: mov r8, r15
    r8 = v4228;

    // 0x1813bd2bc: shr r8, cl
    r8 = t155;

    // 0x1813bd2bf: add rdi, rbx
    rdi = t156;

    // 0x1813bd2c6: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3066;

    // 0x1813bd2ca: sub rcx, r8
    rcx = t157;

    // 0x1813bd2cd: imul rcx, rdx
    rcx = v5096;

    // 0x1813bd2d1: add rcx, r8
    rcx = t158;

    // 0x1813bd2e5: mov rdi, rbx
    rdi = v5019;

    // 0x1813bd2e8: sub rdi, rcx
    rdi = t159;

    // 0x1813bd2f5: add r8, rdi
    r8 = t160;

    // 0x1813bd305: imul r8, rdx
    r8 = v5148;

    // 0x1813bd309: add rdi, r8
    rdi = t161;

    // 0x1813bd31d: mov rdi, r15
    rdi = v4228;

    // 0x1813bd320: or rdi, rcx
    rdi = t162;

    // 0x1813bd323: mov r8, r15
    r8 = v4228;

    // 0x1813bd326: add r15, rcx
    r15 = t163;

    // 0x1813bd329: mov rcx, r15
    rcx = v5202;

    // 0x1813bd32c: sub r15, rdi
    r15 = t164;

    // 0x1813bd339: and r8, rdi
    r8 = t165;

    // 0x1813bd33c: and rcx, rdi
    rcx = t166;

    // 0x1813bd345: seta r10b
    r10 = t167;

    // 0x1813bd349: and r15, rdi
    r15 = t168;

    // 0x1813bd34f: sbb r10d, 0
    r10 = t169;

    // 0x1813bd353: shl r10, 0x23
    r10 = t170;

    // 0x1813bd357: or r10, r15
    r10 = t171;

    // 0x1813bd35a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4258;

    // 0x1813bd35e: sub rcx, r10
    rcx = t172;

    // 0x1813bd361: imul rcx, rdx
    rcx = v5293;

    // 0x1813bd365: add rcx, r10
    rcx = t173;

    // 0x1813bd36f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3361;

    // 0x1813bd376: sub rcx, rbx
    rcx = t174;

    // 0x1813bd379: imul rcx, rdx
    rcx = v5326;

    // 0x1813bd37d: add rcx, rbx
    rcx = t175;

    // 0x1813bd387: mov r15, rax
    r15 = v5004;

    // 0x1813bd3bb: sub r8, qword ptr [rbp - 0x40]
    r8 = t176;

    // 0x1813bd3bf: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3598;

    // 0x1813bd3c6: imul r8, rbx
    r8 = v5397;

    // 0x1813bd3ca: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3827;

    // 0x1813bd3d1: sub rdi, r8
    rdi = t177;

    // 0x1813bd3de: add r10, rdi
    r10 = t178;

    // 0x1813bd3e1: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3778;

    // 0x1813bd3ec: or rdi, rbx
    rdi = v5405;

    // 0x1813bd3ef: add r9, qword ptr [rbp - 0x48]
    r9 = t179;

    // 0x1813bd3f3: imul rdx, rdi
    rdx = v5387;

    // 0x1813bd3f7: sub r9, rcx
    r9 = t180;

    // 0x1813bd3fa: sub r9, rdx
    r9 = t181;

    // 0x1813bd407: add rbx, r9
    rbx = t182;

    // 0x1813bd41e: add rcx, rbx
    rcx = v5492;

    // 0x1813bd428: mov r9, qword ptr [rbp - 0x80]
    r9 = v4230;

    // 0x1813bd42c: add rsi, r9
    rsi = t183;

    // 0x1813bd42f: add rsi, r8
    rsi = t184;

    // 0x1813bd43c: add rcx, rsi
    rcx = t185;

    // 0x1813bd43f: add rcx, r10
    rcx = v5543;

    // 0x1813bd453: imul rcx, rdi
    rcx = v5570;

    // 0x1813bd461: imul rdi, rdx
    rdi = v5576;

    // 0x1813bd47a: sub rdi, rdx
    rdi = v5578;

    // 0x1813bd494: sub rdi, rax
    rdi = v5596;

    // 0x1813bd4ab: add rcx, rdx
    rcx = v5648;

    // 0x1813bd4ae: add rcx, rax
    rcx = v5656;

    // 0x1813bd4b1: add rcx, rsi
    rcx = v5664;

    // 0x1813bd4c1: add rax, r12
    rax = t186;

    // 0x1813bd4c4: mov r12, r15
    r12 = v5357;

    // 0x1813bd4ce: pop rbp
    rbp = v2057;

    // 0x180390588: mov rax, qword ptr [r12 + 0x198]
    rax = v5504;

    // 0x180390590: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5551;

    // 0x18039059f: mov rsp, r12
    rsp = v5698;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t187;
    zmm0 = t188;
    zmm0 = t189;
    zmm0 = t190;
    zmm0 = t191;
    zmm0 = t192;
    zmm0 = t193;
    zmm0 = t194;
    zmm0 = t195;
    zmm0 = t196;
    zmm0 = t197;

    // 0x1803905d6: mov r12, rsp
    r12 = v6521;

    // 0x1801fb9b4: mov rax, qword ptr [r12]
    rax = v4967;

    // 0x1801fb9c2: add rcx, rax
    rcx = t198;

    // 0x1801fb9d3: add rdx, rax
    rdx = t199;

    // 0x1801fb9de: add rcx, qword ptr [r12 + 0x50]
    rcx = t200;

    // 0x1801fb9ed: add rax, rcx
    rax = t201;

    // 0x1813bcb31: mov rbp, rsp
    rbp = v6613;

    // 0x1813bcb3b: mov r13, r12
    r13 = v6530;

    // 0x1813bcb3e: mov r9, qword ptr [r12 + 0x78]
    r9 = v5108;

    // 0x1813bcb4b: mov r15, qword ptr [r12 + 0x198]
    r15 = v6574;

    // 0x1813bcb5d: xor rdi, r15
    rdi = t202;

    // 0x1813bcb6d: seta bl
    rbx = t203;

    // 0x1813bcb96: setb cl
    rcx = t204;

    // 0x1813bcba0: or cl, bl
    rcx = t205;

    // 0x1813bcba2: movzx ecx, cl
    rcx = t206;

    // 0x1813bcbaf: mov rsi, rdx
    rsi = v6720;

    // 0x1813bcbb2: mov r10, rdi
    r10 = v6645;

    // 0x1813bcbb5: sub rsi, rdi
    rsi = t207;

    // 0x1813bcbc2: add rdi, rsi
    rdi = t208;

    // 0x1813bcbc5: imul rdi, rcx
    rdi = t209;

    // 0x1813bcbc9: add r10, rax
    r10 = t210;

    // 0x1813bcbcc: add r10, rdi
    r10 = t211;

    // 0x1813bcbdd: xor rsi, r15
    rsi = t212;

    // 0x1813bcbea: add rdi, rsi
    rdi = t213;

    // 0x1813bcbfb: xor rdi, r15
    rdi = t214;

    // 0x1813bcbfe: sub rdx, rdi
    rdx = t215;

    // 0x1813bcc0b: add rsi, rdx
    rsi = t216;

    // 0x1813bcc0e: imul rsi, rcx
    rsi = t217;

    // 0x1813bcc12: add rdi, rax
    rdi = t218;

    // 0x1813bcc15: add rdi, rsi
    rdi = t219;

    // 0x1813bcc29: mov rdi, r9
    rdi = v6637;

    // 0x1813bcc2c: xor rdi, rdx
    rdi = t220;

    // 0x1813bcc2f: imul rdi, rdx
    rdi = t221;

    // 0x1813bcc33: mov rcx, rdi
    rcx = v6880;

    // 0x1813bcc36: shr rcx, 0x3c
    rcx = t222;

    // 0x1813bcc3a: mov rsi, rdi
    rsi = v6880;

    // 0x1813bcc3d: shr rsi, 0x20
    rsi = t223;

    // 0x1813bcc41: shr rsi, cl
    rsi = t224;

    // 0x1813bcc4e: mov r11, r9
    r11 = v6637;

    // 0x1813bcc51: xor r9, r8
    r9 = t225;

    // 0x1813bcc54: imul r9, r8
    r9 = t226;

    // 0x1813bcc58: mov rcx, r9
    rcx = v6920;

    // 0x1813bcc5b: shr rcx, 0x3c
    rcx = t227;

    // 0x1813bcc5f: mov rax, r9
    rax = v6920;

    // 0x1813bcc62: shr rax, 0x20
    rax = t228;

    // 0x1813bcc66: shr rax, cl
    rax = t229;

    // 0x1813bcc69: xor rsi, rdi
    rsi = t230;

    // 0x1813bcc6c: imul rsi, rdx
    rsi = t231;

    // 0x1813bcc70: xor rax, r9
    rax = t232;

    // 0x1813bcc73: imul rax, r8
    rax = t233;

    // 0x1813bcc77: xor rsi, rax
    rsi = t234;

    // 0x1813bcc84: add rdx, rsi
    rdx = t235;

    // 0x1813bcc91: mov rdi, r11
    rdi = v6911;

    // 0x1813bcc94: xor rdi, rsi
    rdi = t236;

    // 0x1813bcc97: imul rdi, rsi
    rdi = t237;

    // 0x1813bcc9b: mov rcx, rdi
    rcx = v6999;

    // 0x1813bcc9e: shr rcx, 0x3c
    rcx = t238;

    // 0x1813bcca2: mov r8, rdi
    r8 = v6999;

    // 0x1813bcca5: shr r8, 0x20
    r8 = t239;

    // 0x1813bcca9: shr r8, cl
    r8 = t240;

    // 0x1813bccac: xor r8, rdi
    r8 = t241;

    // 0x1813bccaf: imul r8, rsi
    r8 = t242;

    // 0x1813bccb3: xor r8, rax
    r8 = t243;

    // 0x1813bccc0: xor rdi, r8
    rdi = t244;

    // 0x1813bcccd: mov r8, r11
    r8 = v6911;

    // 0x1813bccd0: xor r8, rsi
    r8 = t245;

    // 0x1813bccd3: imul r8, rsi
    r8 = t246;

    // 0x1813bccd7: mov rcx, r8
    rcx = v7066;

    // 0x1813bccda: shr rcx, 0x3c
    rcx = t247;

    // 0x1813bccde: mov r9, r8
    r9 = v7066;

    // 0x1813bcce1: shr r9, 0x20
    r9 = t248;

    // 0x1813bcce5: shr r9, cl
    r9 = t249;

    // 0x1813bcce8: xor r9, r8
    r9 = t250;

    // 0x1813bcceb: imul r9, rsi
    r9 = t251;

    // 0x1813bccef: xor r9, rax
    r9 = t252;

    // 0x1813bccfc: xor rcx, r9
    rcx = t253;

    // 0x1813bcd01: or rcx, rdi
    rcx = t254;

    // 0x1813bcd04: sete sil
    rsi = t255;

    // 0x1813bcd12: mov r8, r11
    r8 = v6911;

    // 0x1813bcd15: xor r8, rdi
    r8 = t256;

    // 0x1813bcd18: imul r8, rdi
    r8 = t257;

    // 0x1813bcd1c: mov rcx, r8
    rcx = v7149;

    // 0x1813bcd1f: shr rcx, 0x3c
    rcx = t258;

    // 0x1813bcd23: mov r9, r8
    r9 = v7149;

    // 0x1813bcd26: shr r9, 0x20
    r9 = t259;

    // 0x1813bcd2a: shr r9, cl
    r9 = t260;

    // 0x1813bcd2d: xor r9, r8
    r9 = t261;

    // 0x1813bcd30: imul r9, rdi
    r9 = t262;

    // 0x1813bcd34: xor r9, rax
    r9 = t263;

    // 0x1813bcd44: mov r14, qword ptr [r12 + 0x170]
    r14 = v5338;

    // 0x1813bcd51: sete al
    rax = t264;

    // 0x1813bcd54: and eax, esi
    rax = t265;

    // 0x1813bcd56: imul rax, rdx
    rax = t266;

    // 0x1813bcd5a: mov r10, rax
    r10 = v7220;

    // 0x1813bcd6c: seta al
    rax = t267;

    // 0x1813bcd79: mov rdx, r14
    rdx = v7206;

    // 0x1813bcd7c: xor rdx, rdi
    rdx = t268;

    // 0x1813bcd7f: imul rdx, rdi
    rdx = t269;

    // 0x1813bcd83: mov rcx, rdx
    rcx = v7256;

    // 0x1813bcd86: shr rcx, 0x3c
    rcx = t270;

    // 0x1813bcd8a: mov rsi, rdx
    rsi = v7256;

    // 0x1813bcd8d: shr rsi, 0x20
    rsi = t271;

    // 0x1813bcd91: shr rsi, cl
    rsi = t272;

    // 0x1813bcd94: xor rsi, rdx
    rsi = t273;

    // 0x1813bcda1: mov r9, r14
    r9 = v7206;

    // 0x1813bcda4: xor r9, r8
    r9 = t274;

    // 0x1813bcda7: imul r9, r8
    r9 = t275;

    // 0x1813bcdab: mov rcx, r9
    rcx = v7303;

    // 0x1813bcdae: shr rcx, 0x3c
    rcx = t276;

    // 0x1813bcdb2: mov rdx, r9
    rdx = v7303;

    // 0x1813bcdb5: shr rdx, 0x20
    rdx = t277;

    // 0x1813bcdb9: shr rdx, cl
    rdx = t278;

    // 0x1813bcdbc: imul rsi, rdi
    rsi = t279;

    // 0x1813bcdc0: xor rdx, r9
    rdx = t280;

    // 0x1813bcdc3: imul rdx, r8
    rdx = t281;

    // 0x1813bcdc7: xor rsi, rdx
    rsi = t282;

    // 0x1813bcdd4: mov r8, r14
    r8 = v7206;

    // 0x1813bcdd7: xor r8, rdi
    r8 = t283;

    // 0x1813bcdda: imul r8, rdi
    r8 = t284;

    // 0x1813bcdde: mov rcx, r8
    rcx = v7365;

    // 0x1813bcde1: shr rcx, 0x3c
    rcx = t285;

    // 0x1813bcde5: mov r9, r8
    r9 = v7365;

    // 0x1813bcde8: shr r9, 0x20
    r9 = t286;

    // 0x1813bcdec: shr r9, cl
    r9 = t287;

    // 0x1813bcdf9: xor rcx, rsi
    rcx = t288;

    // 0x1813bcdfc: xor r9, r8
    r9 = t289;

    // 0x1813bcdff: imul r9, rdi
    r9 = t290;

    // 0x1813bce03: xor r9, rdx
    r9 = t291;

    // 0x1813bce10: xor rsi, r9
    rsi = t292;

    // 0x1813bce13: mov edi, r15d
    rdi = t293;

    // 0x1813bce1a: and edi, eax
    rdi = t294;

    // 0x1813bce2d: sub r12, r10
    r12 = t295;

    // 0x1813bce30: imul r12, rdi
    r12 = t296;

    // 0x1813bce34: or rsi, rcx
    rsi = t297;

    // 0x1813bce37: sete sil
    rsi = t298;

    // 0x1813bce45: mov r8, r14
    r8 = v7206;

    // 0x1813bce4f: xor r8, rdi
    r8 = t299;

    // 0x1813bce52: imul r8, rdi
    r8 = t300;

    // 0x1813bce56: mov rcx, r8
    rcx = v7508;

    // 0x1813bce59: shr rcx, 0x3c
    rcx = t301;

    // 0x1813bce5d: mov r9, r8
    r9 = v7508;

    // 0x1813bce60: shr r9, 0x20
    r9 = t302;

    // 0x1813bce64: shr r9, cl
    r9 = t303;

    // 0x1813bce67: xor r9, r8
    r9 = t304;

    // 0x1813bce6a: imul r9, rdi
    r9 = t305;

    // 0x1813bce6e: and al, sil
    rax = t306;

    // 0x1813bce71: xor r9, rdx
    r9 = t307;

    // 0x1813bce83: sete sil
    rsi = t308;

    // 0x1813bce87: mov r8, rsi
    r8 = v7579;

    // 0x1813bce8a: movzx eax, al
    rax = t309;

    // 0x1813bce97: mov rdi, r14
    rdi = v7206;

    // 0x1813bce9a: xor rdi, rsi
    rdi = t310;

    // 0x1813bce9d: imul rdi, rsi
    rdi = t311;

    // 0x1813bcea1: mov rcx, rdi
    rcx = v7598;

    // 0x1813bcea4: shr rcx, 0x3c
    rcx = t312;

    // 0x1813bcea8: mov r9, rdi
    r9 = v7598;

    // 0x1813bceab: shr r9, 0x20
    r9 = t313;

    // 0x1813bceaf: shr r9, cl
    r9 = t314;

    // 0x1813bceb2: and r8d, eax
    r8 = t315;

    // 0x1813bceb5: mov rbx, r8
    rbx = v7628;

    // 0x1813bcebf: xor r9, rdi
    r9 = t316;

    // 0x1813bcec2: imul r9, rsi
    r9 = t317;

    // 0x1813bcec6: xor r9, rdx
    r9 = t318;

    // 0x1813bcecd: sub r9, r10
    r9 = t319;

    // 0x1813bced7: mov rax, r9
    rax = v7677;

    // 0x1813bcede: sub rax, r12
    rax = t320;

    // 0x1813bceeb: mov rdi, r11
    rdi = v6911;

    // 0x1813bceee: xor rdi, rsi
    rdi = t321;

    // 0x1813bcef1: imul rdi, rsi
    rdi = t322;

    // 0x1813bcef5: mov rcx, rdi
    rcx = v7728;

    // 0x1813bcef8: shr rcx, 0x3c
    rcx = t323;

    // 0x1813bcefc: mov rdx, rdi
    rdx = v7728;

    // 0x1813bceff: shr rdx, 0x20
    rdx = t324;

    // 0x1813bcf03: shr rdx, cl
    rdx = t325;

    // 0x1813bcf10: add r9, rax
    r9 = t326;

    // 0x1813bcf13: xor rdx, rdi
    rdx = t327;

    // 0x1813bcf16: imul rdx, rsi
    rdx = t328;

    // 0x1813bcf24: mov rsi, r11
    rsi = v6911;

    // 0x1813bcf27: xor rsi, rax
    rsi = t329;

    // 0x1813bcf2a: imul rsi, rax
    rsi = t330;

    // 0x1813bcf2e: mov rcx, rsi
    rcx = v7789;

    // 0x1813bcf31: shr rcx, 0x3c
    rcx = t331;

    // 0x1813bcf35: mov rdi, rsi
    rdi = v7789;

    // 0x1813bcf38: shr rdi, 0x20
    rdi = t332;

    // 0x1813bcf3c: shr rdi, cl
    rdi = t333;

    // 0x1813bcf3f: xor rdi, rsi
    rdi = t334;

    // 0x1813bcf42: imul rdi, rax
    rdi = t335;

    // 0x1813bcf46: xor rdi, rdx
    rdi = t336;

    // 0x1813bcf53: xor rax, rdi
    rax = t337;

    // 0x1813bcf60: mov rdi, r11
    rdi = v6911;

    // 0x1813bcf63: xor rdi, rsi
    rdi = t338;

    // 0x1813bcf66: imul rdi, rsi
    rdi = t339;

    // 0x1813bcf6a: mov rcx, rdi
    rcx = v7856;

    // 0x1813bcf6d: shr rcx, 0x3c
    rcx = t340;

    // 0x1813bcf71: mov r8, rdi
    r8 = v7856;

    // 0x1813bcf74: shr r8, 0x20
    r8 = t341;

    // 0x1813bcf78: shr r8, cl
    r8 = t342;

    // 0x1813bcf7b: xor r8, rdi
    r8 = t343;

    // 0x1813bcf7e: imul r8, rsi
    r8 = t344;

    // 0x1813bcf82: xor r8, rdx
    r8 = t345;

    // 0x1813bcf8f: xor rcx, r8
    rcx = t346;

    // 0x1813bcf92: imul r9, rbx
    r9 = t347;

    // 0x1813bcf9a: mov esi, r15d
    rsi = t348;

    // 0x1813bcf9d: mov bl, byte ptr [rbp - 0x10]
    rbx = t349;

    // 0x1813bcfa0: and sil, bl
    rsi = t350;

    // 0x1813bcfa3: add r12, r10
    r12 = t351;

    // 0x1813bcfa6: add r12, r9
    r12 = t352;

    // 0x1813bcfb3: sub r8, r12
    r8 = t353;

    // 0x1813bcfb6: movzx esi, sil
    rsi = t354;

    // 0x1813bcfc1: imul r8, rsi
    r8 = t355;

    // 0x1813bcfc9: or rcx, rax
    rcx = t356;

    // 0x1813bcfcc: sete al
    rax = t357;

    // 0x1813bcfd9: mov r9, r11
    r9 = v6911;

    // 0x1813bcfdc: mov r14, r11
    r14 = v6911;

    // 0x1813bcfe3: xor r9, rdi
    r9 = t358;

    // 0x1813bcfe6: imul r9, rdi
    r9 = t359;

    // 0x1813bcfea: mov rcx, r9
    rcx = v8028;

    // 0x1813bcfed: shr rcx, 0x3c
    rcx = t360;

    // 0x1813bcff1: mov r11, r9
    r11 = v8028;

    // 0x1813bcff4: shr r11, 0x20
    r11 = t361;

    // 0x1813bcff8: shr r11, cl
    r11 = t362;

    // 0x1813bcfff: mov rcx, qword ptr [r13]
    rcx = v6553;

    // 0x1813bd007: mov r15, qword ptr [r13 + 0x38]
    r15 = v5075;

    // 0x1813bd013: mov rcx, qword ptr [r13 + 0x80]
    rcx = v5170;

    // 0x1813bd01e: mov r10, qword ptr [r13 + 0xb8]
    r10 = v2054;

    // 0x1813bd025: mov rcx, qword ptr [r13 + 0xc8]
    rcx = v5305;

    // 0x1813bd03a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6762;

    // 0x1813bd03e: mov r8, qword ptr [rbp - 0x18]
    r8 = v6792;

    // 0x1813bd046: xor r11, r9
    r11 = t363;

    // 0x1813bd049: imul r11, rdi
    r11 = t364;

    // 0x1813bd04d: and al, bl
    rax = t365;

    // 0x1813bd04f: xor r11, rdx
    r11 = t366;

    // 0x1813bd064: sete cl
    rcx = t367;

    // 0x1813bd067: movzx eax, al
    rax = t368;

    // 0x1813bd06a: and ecx, eax
    rcx = t369;

    // 0x1813bd06c: mov rsi, rcx
    rsi = v8185;

    // 0x1813bd07d: mov rdi, r14
    rdi = v8008;

    // 0x1813bd080: xor rdi, rax
    rdi = t370;

    // 0x1813bd083: imul rdi, rax
    rdi = t371;

    // 0x1813bd087: mov rcx, rdi
    rcx = v8216;

    // 0x1813bd08a: shr rcx, 0x3c
    rcx = t372;

    // 0x1813bd08e: mov r9, rdi
    r9 = v8216;

    // 0x1813bd091: shr r9, 0x20
    r9 = t373;

    // 0x1813bd095: shr r9, cl
    r9 = t374;

    // 0x1813bd098: xor r9, rdi
    r9 = t375;

    // 0x1813bd09b: imul r9, rax
    r9 = t376;

    // 0x1813bd09f: xor r9, rdx
    r9 = t377;

    // 0x1813bd0a2: mov rax, r9
    rax = v8256;

    // 0x1813bd0a9: sub rax, r12
    rax = t378;

    // 0x1813bd0ac: mov r8, qword ptr [rbp - 0x28]
    r8 = v7980;

    // 0x1813bd0b0: sub rax, r8
    rax = t379;

    // 0x1813bd0bd: add r14, rax
    r14 = t380;

    // 0x1813bd0ca: mov r11, r10
    r11 = v8109;

    // 0x1813bd0cd: xor r11, rax
    r11 = t381;

    // 0x1813bd0d0: imul r11, rax
    r11 = t382;

    // 0x1813bd0d4: mov rcx, r11
    rcx = v8315;

    // 0x1813bd0d7: shr rcx, 0x3c
    rcx = t383;

    // 0x1813bd0db: mov rdx, r11
    rdx = v8315;

    // 0x1813bd0de: shr rdx, 0x20
    rdx = t384;

    // 0x1813bd0e2: shr rdx, cl
    rdx = t385;

    // 0x1813bd0e5: imul r14, rsi
    r14 = t386;

    // 0x1813bd0e9: lea rcx, [r8 + r14]
    rcx = t387;

    // 0x1813bd0f1: add rcx, r12
    rcx = t388;

    // 0x1813bd0fe: sub rbx, rcx
    rbx = t389;

    // 0x1813bd101: xor rdx, r11
    rdx = t390;

    // 0x1813bd104: imul rdx, rax
    rdx = t391;

    // 0x1813bd112: mov rax, r10
    rax = v8109;

    // 0x1813bd115: xor rax, r11
    rax = t392;

    // 0x1813bd118: imul rax, r11
    rax = t393;

    // 0x1813bd11c: mov rcx, rax
    rcx = v8401;

    // 0x1813bd11f: shr rcx, 0x3c
    rcx = t394;

    // 0x1813bd123: mov rsi, rax
    rsi = v8401;

    // 0x1813bd126: shr rsi, 0x20
    rsi = t395;

    // 0x1813bd12a: shr rsi, cl
    rsi = t396;

    // 0x1813bd12d: xor rsi, rax
    rsi = t397;

    // 0x1813bd130: imul rsi, r11
    rsi = t398;

    // 0x1813bd134: xor rdx, rsi
    rdx = t399;

    // 0x1813bd141: xor r11, rdx
    r11 = t400;

    // 0x1813bd14e: mov r8, r10
    r8 = v8109;

    // 0x1813bd151: xor r8, rax
    r8 = t401;

    // 0x1813bd154: imul r8, rax
    r8 = t402;

    // 0x1813bd158: mov rcx, r8
    rcx = v8468;

    // 0x1813bd15b: shr rcx, 0x3c
    rcx = t403;

    // 0x1813bd15f: mov rdx, r8
    rdx = v8468;

    // 0x1813bd162: shr rdx, 0x20
    rdx = t404;

    // 0x1813bd166: shr rdx, cl
    rdx = t405;

    // 0x1813bd169: xor rdx, r8
    rdx = t406;

    // 0x1813bd16c: imul rdx, rax
    rdx = t407;

    // 0x1813bd170: xor rdx, rsi
    rdx = t408;

    // 0x1813bd17d: xor rax, rdx
    rax = t409;

    // 0x1813bd180: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6641;

    // 0x1813bd184: mov dl, byte ptr [rbp - 1]
    rdx = t410;

    // 0x1813bd187: and cl, dl
    rcx = t411;

    // 0x1813bd189: movzx ecx, cl
    rcx = t412;

    // 0x1813bd190: imul rbx, rcx
    rbx = t413;

    // 0x1813bd194: or rax, r11
    rax = t414;

    // 0x1813bd197: sete al
    rax = t415;

    // 0x1813bd1a4: mov r11, r10
    r11 = v8109;

    // 0x1813bd1a7: xor r11, rdi
    r11 = t416;

    // 0x1813bd1aa: imul r11, rdi
    r11 = t417;

    // 0x1813bd1ae: mov rcx, r11
    rcx = v8574;

    // 0x1813bd1b1: shr rcx, 0x3c
    rcx = t418;

    // 0x1813bd1b5: mov r8, r11
    r8 = v8574;

    // 0x1813bd1b8: shr r8, 0x20
    r8 = t419;

    // 0x1813bd1bc: shr r8, cl
    r8 = t420;

    // 0x1813bd1c9: mov r13, qword ptr [rbp - 0xb0]
    r13 = v6850;

    // 0x1813bd1d0: mov r12, qword ptr [rbp - 0x30]
    r12 = v6911;

    // 0x1813bd1d8: xor r8, r11
    r8 = t421;

    // 0x1813bd1db: imul r8, rdi
    r8 = t422;

    // 0x1813bd1df: and al, dl
    rax = t423;

    // 0x1813bd1e1: xor r8, rsi
    r8 = t424;

    // 0x1813bd1f4: sete r11b
    r11 = t425;

    // 0x1813bd202: xor r10, rdx
    r10 = t426;

    // 0x1813bd205: imul r10, rdx
    r10 = t427;

    // 0x1813bd209: mov rcx, r10
    rcx = v8673;

    // 0x1813bd20c: shr rcx, 0x3c
    rcx = t428;

    // 0x1813bd210: mov r8, r10
    r8 = v8673;

    // 0x1813bd213: shr r8, 0x20
    r8 = t429;

    // 0x1813bd217: shr r8, cl
    r8 = t430;

    // 0x1813bd21a: movzx ecx, al
    rcx = t431;

    // 0x1813bd21d: and r11d, ecx
    r11 = t432;

    // 0x1813bd220: xor r8, r10
    r8 = t433;

    // 0x1813bd223: imul r8, rdx
    r8 = t434;

    // 0x1813bd227: xor r8, rsi
    r8 = t435;

    // 0x1813bd22a: sub r8, qword ptr [rbp - 0x50]
    r8 = t436;

    // 0x1813bd22e: sub r8, qword ptr [rbp - 0x28]
    r8 = t437;

    // 0x1813bd232: sub r8, r14
    r8 = t438;

    // 0x1813bd235: sub r8, rbx
    r8 = t439;

    // 0x1813bd242: add rcx, r8
    rcx = t440;

    // 0x1813bd245: mov rax, qword ptr [rbp - 0x48]
    rax = v8068;

    // 0x1813bd249: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7224;

    // 0x1813bd24d: lea rsi, [rdx + rax]
    rsi = t441;

    // 0x1813bd251: mov r12, qword ptr [rbp - 0x60]
    r12 = v7473;

    // 0x1813bd255: add r12, rsi
    r12 = t442;

    // 0x1813bd258: add r12, qword ptr [rbp - 0x68]
    r12 = t443;

    // 0x1813bd25c: add r12, qword ptr [rbp - 0x18]
    r12 = t444;

    // 0x1813bd260: add r12, rbx
    r12 = t445;

    // 0x1813bd263: imul rcx, r11
    rcx = t446;

    // 0x1813bd271: add r12, rax
    r12 = t447;

    // 0x1813bd274: add r12, rcx
    r12 = t448;

    // 0x1813bd277: mov r14, qword ptr [rbp - 0x38]
    r14 = v6641;

    // 0x1813bd27b: mov ecx, r14d
    rcx = t449;

    // 0x1813bd27e: not cl
    rcx = t450;

    // 0x1813bd280: movzx edx, cl
    rdx = t451;

    // 0x1813bd283: and edx, 1
    rdx = t452;

    // 0x1813bd286: or rdx, qword ptr [rbp - 0xb8]
    rdx = t453;

    // 0x1813bd28d: or r11, qword ptr [rbp - 0x10]
    r11 = t454;

    // 0x1813bd291: mov rax, qword ptr [rbp - 0x58]
    rax = v6635;

    // 0x1813bd298: mov rdi, r15
    rdi = v8081;

    // 0x1813bd29b: mov rbx, qword ptr [rbp - 0x70]
    rbx = v8096;

    // 0x1813bd29f: sub rdi, rbx
    rdi = t455;

    // 0x1813bd2a2: mov r13, qword ptr [rbp - 0x20]
    r13 = v8185;

    // 0x1813bd2a6: or rdx, r13
    rdx = t456;

    // 0x1813bd2a9: or rdx, r11
    rdx = t457;

    // 0x1813bd2ac: imul rdi, rdx
    rdi = t458;

    // 0x1813bd2b0: mov ecx, r14d
    rcx = t459;

    // 0x1813bd2b3: xor cl, 0x11
    rcx = t460;

    // 0x1813bd2b6: add cl, 0x6e
    rcx = t461;

    // 0x1813bd2b9: mov r8, r15
    r8 = v8081;

    // 0x1813bd2bc: shr r8, cl
    r8 = t462;

    // 0x1813bd2bf: add rdi, rbx
    rdi = t463;

    // 0x1813bd2c6: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6911;

    // 0x1813bd2ca: sub rcx, r8
    rcx = t464;

    // 0x1813bd2cd: imul rcx, rdx
    rcx = t465;

    // 0x1813bd2d1: add rcx, r8
    rcx = t466;

    // 0x1813bd2e2: xor rcx, r14
    rcx = t467;

    // 0x1813bd2e5: mov rdi, rbx
    rdi = v8884;

    // 0x1813bd2e8: sub rdi, rcx
    rdi = t468;

    // 0x1813bd2f5: add r8, rdi
    r8 = t469;

    // 0x1813bd302: add rdi, rcx
    rdi = t470;

    // 0x1813bd305: imul r8, rdx
    r8 = t471;

    // 0x1813bd309: add rdi, r8
    rdi = t472;

    // 0x1813bd31d: mov rdi, r15
    rdi = v8081;

    // 0x1813bd320: or rdi, rcx
    rdi = t473;

    // 0x1813bd323: mov r8, r15
    r8 = v8081;

    // 0x1813bd326: add r15, rcx
    r15 = t474;

    // 0x1813bd329: mov rcx, r15
    rcx = v9068;

    // 0x1813bd32c: sub r15, rdi
    r15 = t475;

    // 0x1813bd339: and r8, rdi
    r8 = t476;

    // 0x1813bd33c: and rcx, rdi
    rcx = t477;

    // 0x1813bd345: seta r10b
    r10 = t478;

    // 0x1813bd349: and r15, rdi
    r15 = t479;

    // 0x1813bd34f: sbb r10d, 0
    r10 = t480;

    // 0x1813bd353: shl r10, 0x23
    r10 = t481;

    // 0x1813bd357: or r10, r15
    r10 = t482;

    // 0x1813bd35a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8111;

    // 0x1813bd35e: sub rcx, r10
    rcx = t483;

    // 0x1813bd361: imul rcx, rdx
    rcx = t484;

    // 0x1813bd365: add rcx, r10
    rcx = t485;

    // 0x1813bd36f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7206;

    // 0x1813bd376: sub rcx, rbx
    rcx = t486;

    // 0x1813bd379: imul rcx, rdx
    rcx = t487;

    // 0x1813bd37d: add rcx, rbx
    rcx = t488;

    // 0x1813bd387: mov r15, rax
    r15 = v8869;

    // 0x1813bd394: xor rcx, r14
    rcx = t489;

    // 0x1813bd3a1: xor rdi, r14
    rdi = t490;

    // 0x1813bd3a4: sub rdi, rcx
    rdi = t491;

    // 0x1813bd3b1: add rdx, rdi
    rdx = t492;

    // 0x1813bd3bb: sub r8, qword ptr [rbp - 0x40]
    r8 = t493;

    // 0x1813bd3bf: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v7445;

    // 0x1813bd3c6: imul r8, rbx
    r8 = t494;

    // 0x1813bd3ca: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v7677;

    // 0x1813bd3d1: sub rdi, r8
    rdi = t495;

    // 0x1813bd3de: add r10, rdi
    r10 = t496;

    // 0x1813bd3e1: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7628;

    // 0x1813bd3e8: imul r10, rdi
    r10 = t497;

    // 0x1813bd3ec: or rdi, rbx
    rdi = t498;

    // 0x1813bd3ef: add r9, qword ptr [rbp - 0x48]
    r9 = t499;

    // 0x1813bd3f3: imul rdx, rdi
    rdx = t500;

    // 0x1813bd3f7: sub r9, rcx
    r9 = t501;

    // 0x1813bd3fa: sub r9, rdx
    r9 = t502;

    // 0x1813bd407: add rbx, r9
    rbx = t503;

    // 0x1813bd40a: add rdx, rcx
    rdx = t504;

    // 0x1813bd417: add rcx, rdx
    rcx = t505;

    // 0x1813bd41a: imul rbx, r13
    rbx = t506;

    // 0x1813bd41e: add rcx, rbx
    rcx = t507;

    // 0x1813bd428: mov r9, qword ptr [rbp - 0x80]
    r9 = v8083;

    // 0x1813bd42c: add rsi, r9
    rsi = t508;

    // 0x1813bd42f: add rsi, r8
    rsi = t509;

    // 0x1813bd43c: add rcx, rsi
    rcx = t510;

    // 0x1813bd43f: add rcx, r10
    rcx = t511;

    // 0x1813bd453: imul rcx, rdi
    rcx = t512;

    // 0x1813bd461: imul rdi, rdx
    rdi = t513;

    // 0x1813bd46f: add rdx, rdi
    rdx = t514;

    // 0x1813bd472: imul rdx, qword ptr [rbp - 0x90]
    rdx = t515;

    // 0x1813bd47a: sub rdi, rdx
    rdi = t516;

    // 0x1813bd487: add rax, rdi
    rax = t517;

    // 0x1813bd48a: add rax, 0x63f35
    rax = t518;

    // 0x1813bd490: imul rax, r13
    rax = t519;

    // 0x1813bd494: sub rdi, rax
    rdi = t520;

    // 0x1813bd4a1: add rsi, rdi
    rsi = t521;

    // 0x1813bd4a4: imul rsi, r11
    rsi = t522;

    // 0x1813bd4a8: add rcx, r9
    rcx = t523;

    // 0x1813bd4ab: add rcx, rdx
    rcx = t524;

    // 0x1813bd4ae: add rcx, rax
    rcx = t525;

    // 0x1813bd4b1: add rcx, rsi
    rcx = t526;

    // 0x1813bd4be: add rax, rcx
    rax = t527;

    // 0x1813bd4c1: add rax, r12
    rax = t528;

    // 0x1813bd4c4: mov r12, r15
    r12 = v9223;

    // 0x1813bd4ce: pop rbp
    rbp = v5708;

    // 0x1803bdd45: mov rsp, r12
    rsp = v9564;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8941;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8974;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9036;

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
    r9 = v9171;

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
    rax = v9204;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803bdd55: ret
    rsp = 0x7fff001ff040;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t529;
    *(uint8_t*)0x7fff001fee4e = t530;
    *(uint8_t*)0x7fff001fee4d = t531;
    *(uint8_t*)0x7fff001fee4c = t532;
    *(uint8_t*)0x7fff001fee4b = t533;
    *(uint8_t*)0x7fff001fee4a = t534;
    *(uint8_t*)0x7fff001fee49 = t535;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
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
    *(uint8_t*)0x7fff001fee7f = t536;
    *(uint8_t*)0x7fff001fee7e = t537;
    *(uint8_t*)0x7fff001fee7d = t538;
    *(uint8_t*)0x7fff001fee7c = t539;
    *(uint8_t*)0x7fff001fee7b = t540;
    *(uint8_t*)0x7fff001fee7a = t541;
    *(uint8_t*)0x7fff001fee79 = t542;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t543;
    *(uint8_t*)0x7fff001fee26 = t544;
    *(uint8_t*)0x7fff001fee25 = t545;
    *(uint8_t*)0x7fff001fee24 = t546;
    *(uint8_t*)0x7fff001fee23 = t547;
    *(uint8_t*)0x7fff001fee22 = t548;
    *(uint8_t*)0x7fff001fee21 = t549;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t550;
    *(uint8_t*)0x7fff001feebe = t551;
    *(uint8_t*)0x7fff001feebd = t552;
    *(uint8_t*)0x7fff001feebc = t553;
    *(uint8_t*)0x7fff001feebb = t554;
    *(uint8_t*)0x7fff001feeba = t555;
    *(uint8_t*)0x7fff001feeb9 = t556;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t557;
    *(uint8_t*)0x7fff001feec6 = t558;
    *(uint8_t*)0x7fff001feec5 = t559;
    *(uint8_t*)0x7fff001feec4 = t560;
    *(uint8_t*)0x7fff001feec3 = t561;
    *(uint8_t*)0x7fff001feec2 = t562;
    *(uint8_t*)0x7fff001feec1 = t563;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t564;
    *(uint8_t*)0x7fff001feee6 = t565;
    *(uint8_t*)0x7fff001feee5 = t566;
    *(uint8_t*)0x7fff001feee4 = t567;
    *(uint8_t*)0x7fff001feee3 = t568;
    *(uint8_t*)0x7fff001feee2 = t569;
    *(uint8_t*)0x7fff001feee1 = t570;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t571;
    *(uint8_t*)0x7fff001feefe = t572;
    *(uint8_t*)0x7fff001feefd = t573;
    *(uint8_t*)0x7fff001feefc = t574;
    *(uint8_t*)0x7fff001feefb = t575;
    *(uint8_t*)0x7fff001feefa = t576;
    *(uint8_t*)0x7fff001feef9 = t577;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t578;
    *(uint8_t*)0x7fff001fef0e = t579;
    *(uint8_t*)0x7fff001fef0d = t580;
    *(uint8_t*)0x7fff001fef0c = t581;
    *(uint8_t*)0x7fff001fef0b = t582;
    *(uint8_t*)0x7fff001fef0a = t583;
    *(uint8_t*)0x7fff001fef09 = t584;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t585;
    *(uint8_t*)0x7fff001fef36 = t586;
    *(uint8_t*)0x7fff001fef35 = t587;
    *(uint8_t*)0x7fff001fef34 = t588;
    *(uint8_t*)0x7fff001fef33 = t589;
    *(uint8_t*)0x7fff001fef32 = t590;
    *(uint8_t*)0x7fff001fef31 = t591;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t592;
    *(uint8_t*)0x7fff001fef66 = t593;
    *(uint8_t*)0x7fff001fef65 = t594;
    *(uint8_t*)0x7fff001fef64 = t595;
    *(uint8_t*)0x7fff001fef63 = t596;
    *(uint8_t*)0x7fff001fef62 = t597;
    *(uint8_t*)0x7fff001fef61 = t598;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t599;
    *(uint8_t*)0x7fff001fef7e = t600;
    *(uint8_t*)0x7fff001fef7d = t601;
    *(uint8_t*)0x7fff001fef7c = t602;
    *(uint8_t*)0x7fff001fef7b = t603;
    *(uint8_t*)0x7fff001fef7a = t604;
    *(uint8_t*)0x7fff001fef79 = t605;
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
    *(uint8_t*)0x7fff001fefbf = t606;
    *(uint8_t*)0x7fff001fefbe = t607;
    *(uint8_t*)0x7fff001fefbd = t608;
    *(uint8_t*)0x7fff001fefbc = t609;
    *(uint8_t*)0x7fff001fefbb = t610;
    *(uint8_t*)0x7fff001fefba = t611;
    *(uint8_t*)0x7fff001fefb9 = t612;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803c51ac: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18017abfd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18017ac0e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1813bcb30: push rbp
    *(uint8_t*)0x7fff001fee37 = t606;
    *(uint8_t*)0x7fff001fee36 = t607;
    *(uint8_t*)0x7fff001fee35 = t608;
    *(uint8_t*)0x7fff001fee34 = t609;
    *(uint8_t*)0x7fff001fee33 = t610;
    *(uint8_t*)0x7fff001fee32 = t611;
    *(uint8_t*)0x7fff001fee31 = t612;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1813bcb6a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xcfb71b612c9425a2;

    // 0x1813bcb7d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf7873d0c9c57c92e;

    // 0x1813bcb8e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf7873d0c9c57c92d;

    // 0x1813bcb99: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2851;

    // 0x1813bcbcf: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2917;

    // 0x1813bcbed: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2947;

    // 0x1813bcc18: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0xbf;
    *(uint8_t*)0x7fff001fed86 = 0x73;
    *(uint8_t*)0x7fff001fed85 = 0xee;
    *(uint8_t*)0x7fff001fed84 = 0x5e;
    *(uint8_t*)0x7fff001fed83 = 0xe2;
    *(uint8_t*)0x7fff001fed82 = 0x47;
    *(uint8_t*)0x7fff001fed81 = 0xf;
    *(uint64_t*)0x7fff001fed80 = v3005;

    // 0x1813bcd41: cmp r9, rax
    *(bytes<0>*)<sym> = t613;

    // 0x1813bcd54: and eax, esi
    *(bytes<0>*)<sym> = t614;

    // 0x1813bcd69: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1045dfecba358262;

    // 0x1813bce16: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v2798;

    // 0x1813bce1c: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3598;

    // 0x1813bce48: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3361;

    // 0x1813bce80: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7eed036969baa95c;

    // 0x1813bceb8: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v3778;

    // 0x1813bcec9: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t615;
    *(uint8_t*)0x7fff001fedf6 = t616;
    *(uint8_t*)0x7fff001fedf5 = t617;
    *(uint8_t*)0x7fff001fedf4 = t618;
    *(uint8_t*)0x7fff001fedf3 = t619;
    *(uint8_t*)0x7fff001fedf2 = t620;
    *(uint8_t*)0x7fff001fedf1 = t621;
    *(uint64_t*)0x7fff001fedf0 = v3379;

    // 0x1813bced0: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t622;
    *(uint8_t*)0x7fff001fed96 = t623;
    *(uint8_t*)0x7fff001fed95 = t624;
    *(uint8_t*)0x7fff001fed94 = t625;
    *(uint8_t*)0x7fff001fed93 = t626;
    *(uint8_t*)0x7fff001fed92 = t627;
    *(uint8_t*)0x7fff001fed91 = t628;
    *(uint64_t*)0x7fff001fed90 = v3827;

    // 0x1813bceda: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = t629;
    *(uint8_t*)0x7fff001fedd6 = t630;
    *(uint8_t*)0x7fff001fedd5 = t631;
    *(uint8_t*)0x7fff001fedd4 = t632;
    *(uint8_t*)0x7fff001fedd3 = t633;
    *(uint8_t*)0x7fff001fedd2 = t634;
    *(uint8_t*)0x7fff001fedd1 = t635;
    *(uint64_t*)0x7fff001fedd0 = v3626;

    // 0x1813bcf96: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v4062;

    // 0x1813bcfba: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4114;

    // 0x1813bcfc5: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4127;

    // 0x1813bcfdf: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t636;
    *(uint8_t*)0x7fff001fee06 = t637;
    *(uint8_t*)0x7fff001fee05 = t638;
    *(uint8_t*)0x7fff001fee04 = t639;
    *(uint8_t*)0x7fff001fee03 = t640;
    *(uint8_t*)0x7fff001fee02 = t641;
    *(uint8_t*)0x7fff001fee01 = t642;
    *(uint64_t*)0x7fff001fee00 = v3066;

    // 0x1813bcffb: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x1813bd003: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4215;

    // 0x1813bd00f: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4230;

    // 0x1813bd01a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t643;
    *(uint8_t*)0x7fff001fedc6 = t644;
    *(uint8_t*)0x7fff001fedc5 = t645;
    *(uint8_t*)0x7fff001fedc4 = t646;
    *(uint8_t*)0x7fff001fedc3 = t647;
    *(uint8_t*)0x7fff001fedc2 = t648;
    *(uint8_t*)0x7fff001fedc1 = t649;
    *(uint64_t*)0x7fff001fedc0 = v4243;

    // 0x1813bd02c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t650;
    *(uint8_t*)0x7fff001fedbe = t651;
    *(uint8_t*)0x7fff001fedbd = t652;
    *(uint8_t*)0x7fff001fedbc = t653;
    *(uint8_t*)0x7fff001fedbb = t654;
    *(uint8_t*)0x7fff001fedba = t655;
    *(uint8_t*)0x7fff001fedb9 = t656;
    *(uint64_t*)0x7fff001fedb8 = v4258;

    // 0x1813bd042: mov qword ptr [rcx + rsi], r8
    *(uint64_t*)0x7fff001fed70 = v4275;

    // 0x1813bd05c: cmp r11, rcx
    *(bytes<0>*)<sym> = t657;

    // 0x1813bd06f: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4329;

    // 0x1813bd0a5: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t658;
    *(uint8_t*)0x7fff001fede6 = t659;
    *(uint8_t*)0x7fff001fede5 = t660;
    *(uint8_t*)0x7fff001fede4 = t661;
    *(uint8_t*)0x7fff001fede3 = t662;
    *(uint8_t*)0x7fff001fede2 = t663;
    *(uint8_t*)0x7fff001fede1 = t664;
    *(uint64_t*)0x7fff001fede0 = v4096;

    // 0x1813bd0ed: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4492;

    // 0x1813bd18c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4679;

    // 0x1813bd1d4: mov qword ptr [rcx + r13], r12
    *(uint8_t*)0x7fff001fed77 = t665;
    *(uint8_t*)0x7fff001fed76 = t666;
    *(uint8_t*)0x7fff001fed75 = t667;
    *(uint8_t*)0x7fff001fed74 = t668;
    *(uint8_t*)0x7fff001fed73 = t669;
    *(uint8_t*)0x7fff001fed72 = t670;
    *(uint8_t*)0x7fff001fed71 = t671;
    *(uint64_t*)0x7fff001fed70 = v4749;

    // 0x1813bd1f1: cmp r8, rcx
    *(bytes<0>*)<sym> = t672;

    // 0x1813bd295: mov qword ptr [rax], r12
    *(uint8_t*)0x7fff001fee47 = t673;
    *(uint8_t*)0x7fff001fee46 = t674;
    *(uint8_t*)0x7fff001fee45 = t675;
    *(uint8_t*)0x7fff001fee44 = t676;
    *(uint8_t*)0x7fff001fee43 = t677;
    *(uint8_t*)0x7fff001fee42 = t678;
    *(uint8_t*)0x7fff001fee41 = t679;
    *(uint64_t*)0x7fff001fee40 = v4967;

    // 0x1813bd2c2: mov qword ptr [rax + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t680;
    *(uint8_t*)0x7fff001fee7e = t681;
    *(uint8_t*)0x7fff001fee7d = t682;
    *(uint8_t*)0x7fff001fee7c = t683;
    *(uint8_t*)0x7fff001fee7b = t684;
    *(uint8_t*)0x7fff001fee7a = t685;
    *(uint8_t*)0x7fff001fee79 = t686;
    *(uint64_t*)0x7fff001fee78 = v5075;

    // 0x1813bd2d4: mov qword ptr [rax + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t687;
    *(uint8_t*)0x7fff001feebe = t688;
    *(uint8_t*)0x7fff001feebd = t689;
    *(uint8_t*)0x7fff001feebc = t690;
    *(uint8_t*)0x7fff001feebb = t691;
    *(uint8_t*)0x7fff001feeba = t692;
    *(uint8_t*)0x7fff001feeb9 = t693;
    *(uint64_t*)0x7fff001feeb8 = v5108;

    // 0x1813bd30c: mov qword ptr [rax + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t694;
    *(uint8_t*)0x7fff001feec6 = t695;
    *(uint8_t*)0x7fff001feec5 = t696;
    *(uint8_t*)0x7fff001feec4 = t697;
    *(uint8_t*)0x7fff001feec3 = t698;
    *(uint8_t*)0x7fff001feec2 = t699;
    *(uint8_t*)0x7fff001feec1 = t700;
    *(uint64_t*)0x7fff001feec0 = v5170;

    // 0x1813bd342: cmp r8, rcx
    *(bytes<0>*)<sym> = t701;

    // 0x1813bd34c: cmp rcx, r15
    *(bytes<0>*)<sym> = t702;

    // 0x1813bd34f: sbb r10d, 0
    *(bytes<0>*)<sym> = t703;

    // 0x1813bd368: mov qword ptr [rax + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t704;
    *(uint8_t*)0x7fff001fef0e = t705;
    *(uint8_t*)0x7fff001fef0d = t706;
    *(uint8_t*)0x7fff001fef0c = t707;
    *(uint8_t*)0x7fff001fef0b = t708;
    *(uint8_t*)0x7fff001fef0a = t709;
    *(uint8_t*)0x7fff001fef09 = t710;
    *(uint64_t*)0x7fff001fef08 = v5305;

    // 0x1813bd380: mov qword ptr [rax + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t711;
    *(uint8_t*)0x7fff001fefb6 = t712;
    *(uint8_t*)0x7fff001fefb5 = t713;
    *(uint8_t*)0x7fff001fefb4 = t714;
    *(uint8_t*)0x7fff001fefb3 = t715;
    *(uint8_t*)0x7fff001fefb2 = t716;
    *(uint8_t*)0x7fff001fefb1 = t717;
    *(uint64_t*)0x7fff001fefb0 = v5338;

    // 0x1813bd421: mov qword ptr [rax + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v5504;

    // 0x1813bd442: mov qword ptr [rax + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t718;
    *(uint8_t*)0x7fff001fefe6 = t719;
    *(uint8_t*)0x7fff001fefe5 = t720;
    *(uint8_t*)0x7fff001fefe4 = t721;
    *(uint8_t*)0x7fff001fefe3 = t722;
    *(uint8_t*)0x7fff001fefe2 = t723;
    *(uint8_t*)0x7fff001fefe1 = t724;
    *(uint64_t*)0x7fff001fefe0 = v5551;

    // 0x1803905a6: test rax, rax
    *(bytes<0>*)<sym> = v5712;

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
    *(bytes<0>*)<sym> = t725;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2633;
    *(uint8_t*)0x7fff001feff6 = v2634;
    *(uint8_t*)0x7fff001feff5 = v2635;
    *(uint8_t*)0x7fff001feff4 = v2636;
    *(uint8_t*)0x7fff001feff3 = v2637;
    *(uint8_t*)0x7fff001feff2 = v2638;
    *(uint8_t*)0x7fff001feff1 = v2639;
    *(uint8_t*)0x7fff001feff0 = v2640;
    *(uint8_t*)0x7fff001fefef = v5347;
    *(uint8_t*)0x7fff001fefee = v5348;
    *(uint8_t*)0x7fff001fefed = v5349;
    *(uint8_t*)0x7fff001fefec = v5350;
    *(uint8_t*)0x7fff001fefeb = v5351;
    *(uint8_t*)0x7fff001fefea = v5352;
    *(uint8_t*)0x7fff001fefe9 = v5353;
    *(uint128_t*)0x7fff001fefe8 = v5798;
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
    *(bytes<0>*)<sym> = t726;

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
    *(uint128_t*)0x7fff001fefa8 = v5919;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t727;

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
    *(uint128_t*)0x7fff001fef98 = v5950;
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
    *(bytes<0>*)<sym> = t728;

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
    *(uint128_t*)0x7fff001fef68 = v6041;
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
    *(bytes<0>*)<sym> = t729;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v5314;
    *(uint8_t*)0x7fff001fef46 = v5315;
    *(uint8_t*)0x7fff001fef45 = v5316;
    *(uint8_t*)0x7fff001fef44 = v5317;
    *(uint8_t*)0x7fff001fef43 = v5318;
    *(uint8_t*)0x7fff001fef42 = v5319;
    *(uint8_t*)0x7fff001fef41 = v5320;
    *(uint8_t*)0x7fff001fef3f = v2401;
    *(uint8_t*)0x7fff001fef3e = v2402;
    *(uint8_t*)0x7fff001fef3d = v2403;
    *(uint8_t*)0x7fff001fef3c = v2404;
    *(uint8_t*)0x7fff001fef3b = v2405;
    *(uint8_t*)0x7fff001fef3a = v2406;
    *(uint8_t*)0x7fff001fef39 = v2407;
    *(uint128_t*)0x7fff001fef38 = v6132;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t730;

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
    *(uint128_t*)0x7fff001fef28 = v6163;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t731;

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
    *(uint128_t*)0x7fff001fef18 = v6194;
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
    *(bytes<0>*)<sym> = t732;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2316;
    *(uint8_t*)0x7fff001fef06 = v2317;
    *(uint8_t*)0x7fff001fef05 = v2318;
    *(uint8_t*)0x7fff001fef04 = v2319;
    *(uint8_t*)0x7fff001fef03 = v2320;
    *(uint8_t*)0x7fff001fef02 = v2321;
    *(uint8_t*)0x7fff001fef01 = v2322;
    *(uint8_t*)0x7fff001feeff = v5179;
    *(uint8_t*)0x7fff001feefe = v5180;
    *(uint8_t*)0x7fff001feefd = v5181;
    *(uint8_t*)0x7fff001feefc = v5182;
    *(uint8_t*)0x7fff001feefb = v5183;
    *(uint8_t*)0x7fff001feefa = v5184;
    *(uint8_t*)0x7fff001feef9 = v5185;
    *(uint128_t*)0x7fff001feef8 = v6255;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t733;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v5117;
    *(uint8_t*)0x7fff001feef6 = v5118;
    *(uint8_t*)0x7fff001feef5 = v5119;
    *(uint8_t*)0x7fff001feef4 = v5120;
    *(uint8_t*)0x7fff001feef3 = v5121;
    *(uint8_t*)0x7fff001feef2 = v5122;
    *(uint8_t*)0x7fff001feef1 = v5123;
    *(uint8_t*)0x7fff001feeef = v2275;
    *(uint8_t*)0x7fff001feeee = v2276;
    *(uint8_t*)0x7fff001feeed = v2277;
    *(uint8_t*)0x7fff001feeec = v2278;
    *(uint8_t*)0x7fff001feeeb = v2279;
    *(uint8_t*)0x7fff001feeea = v2280;
    *(uint8_t*)0x7fff001feee9 = v2281;
    *(uint128_t*)0x7fff001feee8 = v6286;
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
    *(bytes<0>*)<sym> = t734;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v5084;
    *(uint8_t*)0x7fff001feeb6 = v5085;
    *(uint8_t*)0x7fff001feeb5 = v5086;
    *(uint8_t*)0x7fff001feeb4 = v5087;
    *(uint8_t*)0x7fff001feeb3 = v5088;
    *(uint8_t*)0x7fff001feeb2 = v5089;
    *(uint8_t*)0x7fff001feeb1 = v5090;
    *(uint8_t*)0x7fff001feeaf = v2146;
    *(uint8_t*)0x7fff001feeae = v2147;
    *(uint8_t*)0x7fff001feead = v2148;
    *(uint8_t*)0x7fff001feeac = v2149;
    *(uint8_t*)0x7fff001feeab = v2150;
    *(uint8_t*)0x7fff001feeaa = v2151;
    *(uint8_t*)0x7fff001feea9 = v2152;
    *(uint128_t*)0x7fff001feea8 = v6407;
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
    *(bytes<0>*)<sym> = t735;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v2075;
    *(uint8_t*)0x7fff001fee86 = v2076;
    *(uint8_t*)0x7fff001fee85 = v2077;
    *(uint8_t*)0x7fff001fee84 = v2078;
    *(uint8_t*)0x7fff001fee83 = v2079;
    *(uint8_t*)0x7fff001fee82 = v2080;
    *(uint8_t*)0x7fff001fee81 = v2081;
    *(uint8_t*)0x7fff001fee7f = v5007;
    *(uint8_t*)0x7fff001fee7e = v5008;
    *(uint8_t*)0x7fff001fee7d = v5009;
    *(uint8_t*)0x7fff001fee7c = v5010;
    *(uint8_t*)0x7fff001fee7b = v5011;
    *(uint8_t*)0x7fff001fee7a = v5012;
    *(uint8_t*)0x7fff001fee79 = v5013;
    *(uint128_t*)0x7fff001fee78 = v6498;

    // 0x1801fb9c5: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee7f = t736;
    *(uint8_t*)0x7fff001fee7e = t737;
    *(uint8_t*)0x7fff001fee7d = t738;
    *(uint8_t*)0x7fff001fee7c = t739;
    *(uint8_t*)0x7fff001fee7b = t740;
    *(uint8_t*)0x7fff001fee7a = t741;
    *(uint8_t*)0x7fff001fee79 = t742;
    *(uint64_t*)0x7fff001fee78 = v6553;

    // 0x1801fb9d6: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff017 = t743;
    *(uint8_t*)0x7fff001ff016 = t744;
    *(uint8_t*)0x7fff001ff015 = t745;
    *(uint8_t*)0x7fff001ff014 = t746;
    *(uint8_t*)0x7fff001ff013 = t747;
    *(uint8_t*)0x7fff001ff012 = t748;
    *(uint8_t*)0x7fff001ff011 = t749;
    *(uint64_t*)0x7fff001ff010 = v6574;

    // 0x1813bcb30: push rbp
    *(uint8_t*)0x7fff001fee67 = t750;
    *(uint8_t*)0x7fff001fee66 = t751;
    *(uint8_t*)0x7fff001fee65 = t752;
    *(uint8_t*)0x7fff001fee64 = t753;
    *(uint8_t*)0x7fff001fee63 = t754;
    *(uint8_t*)0x7fff001fee62 = t755;
    *(uint8_t*)0x7fff001fee61 = t756;
    *(uint64_t*)0x7fff001fee60 = v5708;

    // 0x1813bcb6a: cmp r15, rcx
    *(bytes<0>*)<sym> = t757;

    // 0x1813bcb70: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee5f = t758;
    *(uint8_t*)0x7fff001fee5f = t758;

    // 0x1813bcb7d: cmp r15, rcx
    *(bytes<0>*)<sym> = t759;

    // 0x1813bcb8e: cmp r15, rcx
    *(bytes<0>*)<sym> = t760;

    // 0x1813bcb99: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6694;

    // 0x1813bcba2: movzx ecx, cl
    *(bytes<0>*)<sym> = t761;
    *(bytes<0>*)<sym> = t762;

    // 0x1813bcbcf: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee47 = t763;
    *(uint8_t*)0x7fff001fee46 = t764;
    *(uint8_t*)0x7fff001fee45 = t765;
    *(uint8_t*)0x7fff001fee44 = t766;
    *(uint8_t*)0x7fff001fee43 = t767;
    *(uint8_t*)0x7fff001fee42 = t768;
    *(uint8_t*)0x7fff001fee41 = t769;
    *(uint64_t*)0x7fff001fee40 = v6762;

    // 0x1813bcbed: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee4f = t770;
    *(uint8_t*)0x7fff001fee4e = t771;
    *(uint8_t*)0x7fff001fee4d = t772;
    *(uint8_t*)0x7fff001fee4c = t773;
    *(uint8_t*)0x7fff001fee4b = t774;
    *(uint8_t*)0x7fff001fee4a = t775;
    *(uint8_t*)0x7fff001fee49 = t776;
    *(uint64_t*)0x7fff001fee48 = v6792;

    // 0x1813bcc18: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fedb7 = t777;
    *(uint8_t*)0x7fff001fedb6 = t778;
    *(uint8_t*)0x7fff001fedb5 = t779;
    *(uint8_t*)0x7fff001fedb4 = t780;
    *(uint8_t*)0x7fff001fedb3 = t781;
    *(uint8_t*)0x7fff001fedb2 = t782;
    *(uint8_t*)0x7fff001fedb1 = t783;
    *(uint64_t*)0x7fff001fedb0 = v6850;

    // 0x1813bcd41: cmp r9, rax
    *(bytes<0>*)<sym> = t784;

    // 0x1813bcd54: and eax, esi
    *(bytes<0>*)<sym> = t785;

    // 0x1813bcd69: cmp r15, rcx
    *(bytes<0>*)<sym> = t786;

    // 0x1813bce13: mov edi, r15d
    *(bytes<0>*)<sym> = t787;

    // 0x1813bce16: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fee2f = t788;
    *(uint8_t*)0x7fff001fee2e = t789;
    *(uint8_t*)0x7fff001fee2d = t790;
    *(uint8_t*)0x7fff001fee2c = t791;
    *(uint8_t*)0x7fff001fee2b = t792;
    *(uint8_t*)0x7fff001fee2a = t793;
    *(uint8_t*)0x7fff001fee29 = t794;
    *(uint64_t*)0x7fff001fee28 = v6641;

    // 0x1813bce1a: and edi, eax
    *(bytes<0>*)<sym> = t795;

    // 0x1813bce1c: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fedbf = t796;
    *(uint8_t*)0x7fff001fedbe = t797;
    *(uint8_t*)0x7fff001fedbd = t798;
    *(uint8_t*)0x7fff001fedbc = t799;
    *(uint8_t*)0x7fff001fedbb = t800;
    *(uint8_t*)0x7fff001fedba = t801;
    *(uint8_t*)0x7fff001fedb9 = t802;
    *(uint64_t*)0x7fff001fedb8 = v7445;

    // 0x1813bce48: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fedcf = t803;
    *(uint8_t*)0x7fff001fedce = t804;
    *(uint8_t*)0x7fff001fedcd = t805;
    *(uint8_t*)0x7fff001fedcc = t806;
    *(uint8_t*)0x7fff001fedcb = t807;
    *(uint8_t*)0x7fff001fedca = t808;
    *(uint8_t*)0x7fff001fedc9 = t809;
    *(uint64_t*)0x7fff001fedc8 = v7206;

    // 0x1813bce80: cmp r9, rcx
    *(bytes<0>*)<sym> = t810;

    // 0x1813bce8a: movzx eax, al
    *(bytes<0>*)<sym> = t811;
    *(bytes<0>*)<sym> = t812;

    // 0x1813bceb2: and r8d, eax
    *(bytes<0>*)<sym> = t813;

    // 0x1813bceb8: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001feddf = t814;
    *(uint8_t*)0x7fff001fedde = t815;
    *(uint8_t*)0x7fff001feddd = t816;
    *(uint8_t*)0x7fff001feddc = t817;
    *(uint8_t*)0x7fff001feddb = t818;
    *(uint8_t*)0x7fff001fedda = t819;
    *(uint8_t*)0x7fff001fedd9 = t820;
    *(uint64_t*)0x7fff001fedd8 = v7628;

    // 0x1813bcec9: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fee27 = t821;
    *(uint8_t*)0x7fff001fee26 = t822;
    *(uint8_t*)0x7fff001fee25 = t823;
    *(uint8_t*)0x7fff001fee24 = t824;
    *(uint8_t*)0x7fff001fee23 = t825;
    *(uint8_t*)0x7fff001fee22 = t826;
    *(uint8_t*)0x7fff001fee21 = t827;
    *(uint64_t*)0x7fff001fee20 = v7224;

    // 0x1813bced0: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fedc7 = t828;
    *(uint8_t*)0x7fff001fedc6 = t829;
    *(uint8_t*)0x7fff001fedc5 = t830;
    *(uint8_t*)0x7fff001fedc4 = t831;
    *(uint8_t*)0x7fff001fedc3 = t832;
    *(uint8_t*)0x7fff001fedc2 = t833;
    *(uint8_t*)0x7fff001fedc1 = t834;
    *(uint64_t*)0x7fff001fedc0 = v7677;

    // 0x1813bceda: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fee07 = t835;
    *(uint8_t*)0x7fff001fee06 = t836;
    *(uint8_t*)0x7fff001fee05 = t837;
    *(uint8_t*)0x7fff001fee04 = t838;
    *(uint8_t*)0x7fff001fee03 = t839;
    *(uint8_t*)0x7fff001fee02 = t840;
    *(uint8_t*)0x7fff001fee01 = t841;
    *(uint64_t*)0x7fff001fee00 = v7473;

    // 0x1813bcf96: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedff = t842;
    *(uint8_t*)0x7fff001fedfe = t843;
    *(uint8_t*)0x7fff001fedfd = t844;
    *(uint8_t*)0x7fff001fedfc = t845;
    *(uint8_t*)0x7fff001fedfb = t846;
    *(uint8_t*)0x7fff001fedfa = t847;
    *(uint8_t*)0x7fff001fedf9 = t848;
    *(uint64_t*)0x7fff001fedf8 = v7912;

    // 0x1813bcf9a: mov esi, r15d
    *(bytes<0>*)<sym> = t787;

    // 0x1813bcfb6: movzx esi, sil
    *(bytes<0>*)<sym> = t849;
    *(bytes<0>*)<sym> = t850;

    // 0x1813bcfba: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001fedd7 = t851;
    *(uint8_t*)0x7fff001fedd6 = t852;
    *(uint8_t*)0x7fff001fedd5 = t853;
    *(uint8_t*)0x7fff001fedd4 = t854;
    *(uint8_t*)0x7fff001fedd3 = t855;
    *(uint8_t*)0x7fff001fedd2 = t856;
    *(uint8_t*)0x7fff001fedd1 = t857;
    *(uint64_t*)0x7fff001fedd0 = v7967;

    // 0x1813bcfc5: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee3f = t858;
    *(uint8_t*)0x7fff001fee3e = t859;
    *(uint8_t*)0x7fff001fee3d = t860;
    *(uint8_t*)0x7fff001fee3c = t861;
    *(uint8_t*)0x7fff001fee3b = t862;
    *(uint8_t*)0x7fff001fee3a = t863;
    *(uint8_t*)0x7fff001fee39 = t864;
    *(uint64_t*)0x7fff001fee38 = v7980;

    // 0x1813bcfdf: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee37 = t865;
    *(uint8_t*)0x7fff001fee36 = t866;
    *(uint8_t*)0x7fff001fee35 = t867;
    *(uint8_t*)0x7fff001fee34 = t868;
    *(uint8_t*)0x7fff001fee33 = t869;
    *(uint8_t*)0x7fff001fee32 = t870;
    *(uint8_t*)0x7fff001fee31 = t871;
    *(uint64_t*)0x7fff001fee30 = v6911;

    // 0x1813bcffb: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v6635;

    // 0x1813bd003: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fee1f = t872;
    *(uint8_t*)0x7fff001fee1e = t873;
    *(uint8_t*)0x7fff001fee1d = t874;
    *(uint8_t*)0x7fff001fee1c = t875;
    *(uint8_t*)0x7fff001fee1b = t876;
    *(uint8_t*)0x7fff001fee1a = t877;
    *(uint8_t*)0x7fff001fee19 = t878;
    *(uint64_t*)0x7fff001fee18 = v8068;

    // 0x1813bd00f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x7f;
    *(uint8_t*)0x7fff001fede2 = 0xff;
    *(uint8_t*)0x7fff001fede1 = 0xb6;
    *(uint64_t*)0x7fff001fede0 = v8083;

    // 0x1813bd01a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedf7 = t879;
    *(uint8_t*)0x7fff001fedf6 = t880;
    *(uint8_t*)0x7fff001fedf5 = t881;
    *(uint8_t*)0x7fff001fedf4 = t882;
    *(uint8_t*)0x7fff001fedf3 = t883;
    *(uint8_t*)0x7fff001fedf2 = t884;
    *(uint8_t*)0x7fff001fedf1 = t885;
    *(uint64_t*)0x7fff001fedf0 = v8096;

    // 0x1813bd02c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedef = t886;
    *(uint8_t*)0x7fff001fedee = t887;
    *(uint8_t*)0x7fff001feded = t888;
    *(uint8_t*)0x7fff001fedec = t889;
    *(uint8_t*)0x7fff001fedeb = t890;
    *(uint8_t*)0x7fff001fedea = t891;
    *(uint8_t*)0x7fff001fede9 = t892;
    *(uint64_t*)0x7fff001fede8 = v8111;

    // 0x1813bd042: mov qword ptr [rcx + rsi], r8
    *(uint8_t*)0x7fff001feda7 = t893;
    *(uint8_t*)0x7fff001feda6 = t894;
    *(uint8_t*)0x7fff001feda5 = t895;
    *(uint8_t*)0x7fff001feda4 = t896;
    *(uint8_t*)0x7fff001feda3 = t897;
    *(uint8_t*)0x7fff001feda2 = t898;
    *(uint8_t*)0x7fff001feda1 = t899;
    *(uint64_t*)0x7fff001feda0 = v8128;

    // 0x1813bd05c: cmp r11, rcx
    *(bytes<0>*)<sym> = t900;

    // 0x1813bd067: movzx eax, al
    *(bytes<0>*)<sym> = t901;
    *(bytes<0>*)<sym> = t902;

    // 0x1813bd06a: and ecx, eax
    *(bytes<0>*)<sym> = t903;

    // 0x1813bd06f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee47 = t904;
    *(uint8_t*)0x7fff001fee46 = t905;
    *(uint8_t*)0x7fff001fee45 = t906;
    *(uint8_t*)0x7fff001fee44 = t907;
    *(uint8_t*)0x7fff001fee43 = t908;
    *(uint8_t*)0x7fff001fee42 = t909;
    *(uint8_t*)0x7fff001fee41 = t910;
    *(uint64_t*)0x7fff001fee40 = v8185;

    // 0x1813bd0a5: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fee17 = t911;
    *(uint8_t*)0x7fff001fee16 = t912;
    *(uint8_t*)0x7fff001fee15 = t913;
    *(uint8_t*)0x7fff001fee14 = t914;
    *(uint8_t*)0x7fff001fee13 = t915;
    *(uint8_t*)0x7fff001fee12 = t916;
    *(uint8_t*)0x7fff001fee11 = t917;
    *(uint64_t*)0x7fff001fee10 = v7947;

    // 0x1813bd0ed: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee4f = t918;
    *(uint8_t*)0x7fff001fee4e = t919;
    *(uint8_t*)0x7fff001fee4d = t920;
    *(uint8_t*)0x7fff001fee4c = t921;
    *(uint8_t*)0x7fff001fee4b = t922;
    *(uint8_t*)0x7fff001fee4a = t923;
    *(uint8_t*)0x7fff001fee49 = t924;
    *(uint64_t*)0x7fff001fee48 = v8348;

    // 0x1813bd189: movzx ecx, cl
    *(bytes<0>*)<sym> = t925;
    *(bytes<0>*)<sym> = t926;

    // 0x1813bd18c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee57 = t927;
    *(uint8_t*)0x7fff001fee56 = t928;
    *(uint8_t*)0x7fff001fee55 = t929;
    *(uint8_t*)0x7fff001fee54 = t930;
    *(uint8_t*)0x7fff001fee53 = t931;
    *(uint8_t*)0x7fff001fee52 = t932;
    *(uint8_t*)0x7fff001fee51 = t933;
    *(uint64_t*)0x7fff001fee50 = v8537;

    // 0x1813bd1d4: mov qword ptr [rcx + r13], r12
    *(uint8_t*)0x7fff001feda7 = t934;
    *(uint8_t*)0x7fff001feda6 = t935;
    *(uint8_t*)0x7fff001feda5 = t936;
    *(uint8_t*)0x7fff001feda4 = t937;
    *(uint8_t*)0x7fff001feda3 = t938;
    *(uint8_t*)0x7fff001feda2 = t939;
    *(uint8_t*)0x7fff001feda1 = t940;
    *(uint64_t*)0x7fff001feda0 = v8607;

    // 0x1813bd1f1: cmp r8, rcx
    *(bytes<0>*)<sym> = t941;

    // 0x1813bd21a: movzx ecx, al
    *(bytes<0>*)<sym> = t942;
    *(bytes<0>*)<sym> = t943;

    // 0x1813bd21d: and r11d, ecx
    *(bytes<0>*)<sym> = t944;

    // 0x1813bd27b: mov ecx, r14d
    *(bytes<0>*)<sym> = t945;

    // 0x1813bd280: movzx edx, cl
    *(bytes<0>*)<sym> = t946;
    *(bytes<0>*)<sym> = t947;

    // 0x1813bd283: and edx, 1
    *(bytes<0>*)<sym> = t948;

    // 0x1813bd295: mov qword ptr [rax], r12
    *(uint8_t*)0x7fff001fee7f = t949;
    *(uint8_t*)0x7fff001fee7e = t950;
    *(uint8_t*)0x7fff001fee7d = t951;
    *(uint8_t*)0x7fff001fee7c = t952;
    *(uint8_t*)0x7fff001fee7b = t953;
    *(uint8_t*)0x7fff001fee7a = t954;
    *(uint8_t*)0x7fff001fee79 = t955;
    *(uint64_t*)0x7fff001fee78 = v8828;

    // 0x1813bd2b0: mov ecx, r14d
    *(bytes<0>*)<sym> = t945;

    // 0x1813bd2c2: mov qword ptr [rax + 0x38], rdi
    *(uint8_t*)0x7fff001feeb7 = t956;
    *(uint8_t*)0x7fff001feeb6 = t957;
    *(uint8_t*)0x7fff001feeb5 = t958;
    *(uint8_t*)0x7fff001feeb4 = t959;
    *(uint8_t*)0x7fff001feeb3 = t960;
    *(uint8_t*)0x7fff001feeb2 = t961;
    *(uint8_t*)0x7fff001feeb1 = t962;
    *(uint64_t*)0x7fff001feeb0 = v8941;

    // 0x1813bd2d4: mov qword ptr [rax + 0x78], rcx
    *(uint8_t*)0x7fff001feef7 = t963;
    *(uint8_t*)0x7fff001feef6 = t964;
    *(uint8_t*)0x7fff001feef5 = t965;
    *(uint8_t*)0x7fff001feef4 = t966;
    *(uint8_t*)0x7fff001feef3 = t967;
    *(uint8_t*)0x7fff001feef2 = t968;
    *(uint8_t*)0x7fff001feef1 = t969;
    *(uint64_t*)0x7fff001feef0 = v8974;

    // 0x1813bd30c: mov qword ptr [rax + 0x80], rdi
    *(uint8_t*)0x7fff001feeff = t970;
    *(uint8_t*)0x7fff001feefe = t971;
    *(uint8_t*)0x7fff001feefd = t972;
    *(uint8_t*)0x7fff001feefc = t973;
    *(uint8_t*)0x7fff001feefb = t974;
    *(uint8_t*)0x7fff001feefa = t975;
    *(uint8_t*)0x7fff001feef9 = t976;
    *(uint64_t*)0x7fff001feef8 = v9036;

    // 0x1813bd342: cmp r8, rcx
    *(bytes<0>*)<sym> = t977;

    // 0x1813bd34c: cmp rcx, r15
    *(bytes<0>*)<sym> = t978;

    // 0x1813bd34f: sbb r10d, 0
    *(bytes<0>*)<sym> = t979;

    // 0x1813bd368: mov qword ptr [rax + 0xc8], rcx
    *(uint8_t*)0x7fff001fef47 = t980;
    *(uint8_t*)0x7fff001fef46 = t981;
    *(uint8_t*)0x7fff001fef45 = t982;
    *(uint8_t*)0x7fff001fef44 = t983;
    *(uint8_t*)0x7fff001fef43 = t984;
    *(uint8_t*)0x7fff001fef42 = t985;
    *(uint8_t*)0x7fff001fef41 = t986;
    *(uint64_t*)0x7fff001fef40 = v9171;

    // 0x1813bd380: mov qword ptr [rax + 0x170], rcx
    *(uint8_t*)0x7fff001fefef = t987;
    *(uint8_t*)0x7fff001fefee = t988;
    *(uint8_t*)0x7fff001fefed = t989;
    *(uint8_t*)0x7fff001fefec = t990;
    *(uint8_t*)0x7fff001fefeb = t991;
    *(uint8_t*)0x7fff001fefea = t992;
    *(uint8_t*)0x7fff001fefe9 = t993;
    *(uint64_t*)0x7fff001fefe8 = v9204;

    // 0x1813bd421: mov qword ptr [rax + 0x198], rcx
    *(uint8_t*)0x7fff001ff017 = t994;
    *(uint8_t*)0x7fff001ff016 = t995;
    *(uint8_t*)0x7fff001ff015 = t996;
    *(uint8_t*)0x7fff001ff014 = t997;
    *(uint8_t*)0x7fff001ff013 = t998;
    *(uint8_t*)0x7fff001ff012 = t999;
    *(uint8_t*)0x7fff001ff011 = t1000;
    *(uint64_t*)0x7fff001ff010 = v9370;

    // 0x1813bd442: mov qword ptr [rax + 0x1a0], rcx
    *(uint8_t*)0x7fff001ff01f = t1001;
    *(uint8_t*)0x7fff001ff01e = t1002;
    *(uint8_t*)0x7fff001ff01d = t1003;
    *(uint8_t*)0x7fff001ff01c = t1004;
    *(uint8_t*)0x7fff001ff01b = t1005;
    *(uint8_t*)0x7fff001ff01a = t1006;
    *(uint8_t*)0x7fff001ff019 = t1007;
    *(uint64_t*)0x7fff001ff018 = v9417;

    // 0x1803bdd48: call 0x180390039
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x80;
    *(uint8_t*)0x7fff001fee72 = 0x3b;
    *(uint8_t*)0x7fff001fee71 = 0xdd;
    *(uint64_t*)0x7fff001fee70 = 0x1803bdd4d;
```
