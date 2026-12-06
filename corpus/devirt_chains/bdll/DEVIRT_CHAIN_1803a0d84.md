# Devirtualized pseudocode — chain bdll_1803a0d84

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a0d84` |
| seed | `0x5c383317f54038f4` |
| insns_emulated | `4115` |
| expected_insns | `3277` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xca52e529b0dc7116` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1588 |
| raw mem_writes | 6164 |
| stmts after lifting | 3162 |
| constant-only writes before fold | 1689 |
| constant-only writes after fold  | 1689 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 967 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.62 |

## Final register state (meta.final_regs)

```
   rax = 0xca52e529b0dc5ed8
   rcx = 0xc8
   rdx = 0x157028bb53c1e78c
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xca52e529b0dc7118
```

## CSE common sub-expressions

```
    t1 = (v3386 ^ v3384)
    t2 = (v3388 * v3384)
    t3 = (v3399 >> 0x3c)
    t4 = (v3408 >> 0x20)
    t5 = (v3410 >> (zext<64>(extract<7:0>(v3401)) & 0x3f))
    t6 = (v3417 ^ v3395)
    t7 = (v3424 * v3384)
    t8 = (v3439 ^ v3437)
    t9 = (v3441 * v3437)
   t10 = (v3452 >> 0x3c)
   t11 = (v3461 >> 0x20)
   t12 = (v3463 >> (zext<64>(extract<7:0>(v3454)) & 0x3f))
   t13 = (v3470 ^ v3448)
   t14 = (v3477 * v3437)
   t15 = (v3484 ^ v3435)
   t16 = (v3497 ^ v3488)
   t17 = (v3508 ^ v3506)
   t18 = (v3523 * v3506)
   t19 = (v3534 >> 0x3c)
   t20 = (v3543 >> 0x20)
   t21 = (v3545 >> (zext<64>(extract<7:0>(v3536)) & 0x3f))
   t22 = (v3552 ^ v3530)
   t23 = (v3559 * v3506)
   t24 = (v3566 ^ v3495)
   t25 = (v3592 ^ v3590)
   t26 = (v3594 * v3590)
   t27 = (v3605 >> 0x3c)
   t28 = (v3614 >> 0x20)
   t29 = (v3616 >> (zext<64>(extract<7:0>(v3607)) & 0x3f))
   t30 = (v3630 ^ v3570)
   t31 = (v3632 | v3499)
   t32 = (v3623 ^ v3601)
   t33 = (v3646 * v3590)
   t34 = (v3653 ^ v3577)
   t35 = (v3664 ^ v3657)
   t36 = (v3666 | v3639)
   t37 = concat(0x0, ((v3707 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3817)
   t39 = (v4172 | v4141)
   t40 = (v4179 | v3849)
   t41 = (v4193 * v4186)
   t42 = (v4199 + v4195)
   t43 = (v4201 * v2055)
   t44 = (v4317 + v4346)
   t45 = (v4400 & v4396)
   t46 = (0xab + v4398)
   t47 = (v4409 & v4396)
   t48 = (v4418 >> 0x25)
   t49 = zext<?>(v4446)
   t50 = zext<?>(v4449)
   t51 = (v4450 << 0x25)
   t52 = (v4458 | v4411)
   t53 = (v4472 - v4465)
   t54 = (v4398 + v4488)
   t55 = (v4490 & v4396)
   t56 = zext<?>(v4507)
   t57 = zext<?>(v4521)
   t58 = (v4522 << 0x25)
   t59 = (v4530 | v4492)
   t60 = (v4814 - v4579)
   t61 = (v4881 - v4579)
   t62 = (v4579 + v4875)
   t63 = (v4883 - v4875)
   t64 = (0xb8 + v4398)
   t65 = (v4924 & v4926)
   t66 = zext<?>(v4943)
   t67 = zext<?>(v4946)
   t68 = (v4947 << 0x25)
   t69 = (v4955 | v4928)
   t70 = (v4969 - v4962)
   t71 = (v4998 - v4962)
   t72 = (v4962 + v4981)
   t73 = (v5002 - v4981)
   t74 = zext<?>(v5047)
   t75 = zext<?>(v5052)
   t76 = (v5060 >> 0x15)
   t77 = concat(0x0, ((v5089 == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v5097)
   t79 = (v5100 << 0x15)
   t80 = (v5053 | v5102)
   t81 = (v5116 >> 0x2a)
   t82 = concat(0x0, ((v5139 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v5143)
   t84 = zext<?>(v5151)
   t85 = zext<?>(v5173)
   t86 = (v5152 << 0x2a)
   t87 = (v5109 & v5188)
   t88 = (v5190 | v5181)
   t89 = (v5204 >> 0x3f)
   t90 = concat(extract<63:8>(v5174), ((v5229 == 1) ? 0x1 : 0x0))
   t91 = concat(0x0, (((v5089 == 1) ? 0x1 : 0x0) & ((v5229 == 1) ? 0x1 : 0x0)))
   t92 = concat(0x0, ((((v5089 == 1) ? 0x1 : 0x0) & ((v5229 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v5206)))
   t93 = zext<?>(v5248)
   t94 = (v5249 << 0x3f)
   t95 = ((extract<0:0>((v5197 >> 0x3f)) == 0) ? v5197 : (v5197 & (v5197 - 0x8000000000000000)))
   t96 = (v5259 - v5000)
   t97 = (v5261 + v5251)
   t98 = (v5350 >> 0x28)
   t99 = (v4398 + v5359)
  t100 = (v5361 & v5363)
  t101 = zext<?>(v5380)
  t102 = (v5381 << 0x28)
  t103 = (v5365 - v5346)
  t104 = (v5396 + v5389)
  t105 = (v5404 - v5305)
  t106 = (v5412 - v5296)
  t107 = (v5420 + v5334)
  t108 = zext<?>(v5442)
  t109 = zext<?>(v5447)
  t110 = concat(0x0, ((v5464 == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v5474)
  t112 = (v5477 << 0x15)
  t113 = (v5448 | v5479)
  t114 = concat(0x0, ((v5505 == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v5509)
  t116 = zext<?>(v5517)
  t117 = zext<?>(v5526)
  t118 = (v5518 << 0x2a)
  t119 = (v5486 & v5541)
  t120 = (v5543 | v5534)
  t121 = concat(extract<63:8>(v5527), ((v5562 == 1) ? 0x1 : 0x0))
  t122 = concat(0x0, (((v5464 == 1) ? 0x1 : 0x0) & ((v5562 == 1) ? 0x1 : 0x0)))
  t123 = concat(0x0, ((((v5464 == 1) ? 0x1 : 0x0) & ((v5562 == 1) ? 0x1 : 0x0)) ^ v5221))
  t124 = zext<?>(v5581)
  t125 = (v5582 << 0x3f)
  t126 = ((extract<0:0>((v5550 >> 0x3f)) == 0) ? v5550 : (v5550 & (v5550 - 0x8000000000000000)))
  t127 = (v5592 - v5594)
  t128 = (v5596 + v5584)
  t129 = (v5336 - v5436)
  t130 = (v5616 + v5612)
  t131 = (v5624 - v5346)
  t132 = (v5648 + v5436)
  t133 = (v5656 + v5664)
  t134 = zext<?>(v5927)
  t135 = zext<?>(v5932)
  t136 = concat(0x0, ((v5949 == 1) ? 0x1 : 0x0))
  t137 = zext<?>(v5957)
  t138 = (v5960 << 0x15)
  t139 = (v5933 | v5962)
  t140 = concat(0x0, ((v5988 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v5992)
  t142 = zext<?>(v6002)
  t143 = zext<?>(v6011)
  t144 = (v6003 << 0x2a)
  t145 = (v5969 & v6026)
  t146 = (v6028 | v6019)
  t147 = concat(extract<63:8>(v6012), ((v6047 == 1) ? 0x1 : 0x0))
  t148 = ((extract<0:0>((v6035 >> 0x3f)) == 0) ? v6035 : (v6035 & (v6035 - 0x8000000000000000)))
  t149 = (v6052 + v5903)
  t150 = concat(0x0, (((v5949 == 1) ? 0x1 : 0x0) & ((v6047 == 1) ? 0x1 : 0x0)))
  t151 = concat(0x0, ((((v5949 == 1) ? 0x1 : 0x0) & ((v6047 == 1) ? 0x1 : 0x0)) ^ v5221))
  t152 = zext<?>(v6077)
  t153 = (v6078 << 0x3f)
  t154 = (v6054 + v6080)
  t155 = (v6087 - v5921)
  t156 = (v6117 + v6103)
  t157 = zext<?>(v6235)
  t158 = zext<?>(v6240)
  t159 = concat(0x0, ((v6257 == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v6267)
  t161 = (v6276 << 0x15)
  t162 = (v6241 | v6278)
  t163 = concat(0x0, ((v6304 == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v6308)
  t165 = zext<?>(v6316)
  t166 = zext<?>(v6325)
  t167 = (v6317 << 0x2a)
  t168 = (v6285 & v6340)
  t169 = (v6342 | v6333)
  t170 = concat(extract<63:8>(v6326), ((v6361 == 1) ? 0x1 : 0x0))
  t171 = concat(0x0, (((v6257 == 1) ? 0x1 : 0x0) & ((v6361 == 1) ? 0x1 : 0x0)))
  t172 = concat(0x0, ((((v6257 == 1) ? 0x1 : 0x0) & ((v6361 == 1) ? 0x1 : 0x0)) ^ v5221))
  t173 = zext<?>(v6380)
  t174 = (v6381 << 0x3f)
  t175 = ((extract<0:0>((v6349 >> 0x3f)) == 0) ? v6349 : (v6349 & (v6349 - 0x8000000000000000)))
  t176 = (v6391 | v6383)
  t177 = (v6411 - v6413)
  t178 = (v6423 + v6169)
  t179 = (v6427 - v6179)
  t180 = (v6435 - v6229)
  t181 = (v6469 + v6479)
  t182 = (0xac + v6603)
  t183 = (v6605 & v6607)
  t184 = zext<?>(v6626)
  t185 = (v6627 << 0x25)
  t186 = (v6609 + v6644)
  t187 = (v6652 + v6635)
  t188 = (v6660 - v6443)
  t189 = (v6693 - v6680)
  t190 = (v6709 + v6701)
  t191 = zext<?>(v6725)
  t192 = zext<?>(v6730)
  t193 = concat(0x0, ((v6747 == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v6757)
  t195 = (v6760 << 0x15)
  t196 = (v6731 | v6762)
  t197 = concat(0x0, ((v6788 == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v6792)
  t199 = zext<?>(v6802)
  t200 = zext<?>(v6811)
  t201 = (v6803 << 0x2a)
  t202 = (v6769 & v6826)
  t203 = (v6828 | v6819)
  t204 = concat(extract<63:8>(v6812), ((v6847 == 1) ? 0x1 : 0x0))
  t205 = concat(0x0, (((v6747 == 1) ? 0x1 : 0x0) & ((v6847 == 1) ? 0x1 : 0x0)))
  t206 = concat(0x0, ((((v6747 == 1) ? 0x1 : 0x0) & ((v6847 == 1) ? 0x1 : 0x0)) ^ v5221))
  t207 = zext<?>(v6866)
  t208 = (v6867 << 0x3f)
  t209 = ((extract<0:0>((v6835 >> 0x3f)) == 0) ? v6835 : (v6835 & (v6835 - 0x8000000000000000)))
  t210 = (v6877 - v6879)
  t211 = (v6881 + v6869)
  t212 = (v6901 - v6719)
  t213 = (v6909 + v6897)
  t214 = (v6917 - v6680)
  t215 = (v6933 + v6680)
  t216 = (v6941 + v6719)
  t217 = (v6949 + v6959)
  t218 = zext<?>(v7130)
  t219 = zext<?>(v7135)
  t220 = concat(0x0, ((v7152 == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v7160)
  t222 = (v7163 << 0x15)
  t223 = (v7136 | v7165)
  t224 = concat(0x0, ((v7191 == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v7195)
  t226 = zext<?>(v7205)
  t227 = zext<?>(v7214)
  t228 = (v7206 << 0x2a)
  t229 = (v7172 & v7229)
  t230 = (v7231 | v7222)
  t231 = concat(extract<63:8>(v7215), ((v7250 == 1) ? 0x1 : 0x0))
  t232 = concat(0x0, (((v7152 == 1) ? 0x1 : 0x0) & ((v7250 == 1) ? 0x1 : 0x0)))
  t233 = concat(0x0, ((((v7152 == 1) ? 0x1 : 0x0) & ((v7250 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7261)))
  t234 = zext<?>(v7271)
  t235 = (v7272 << 0x3f)
  t236 = ((extract<0:0>((v7238 >> 0x3f)) == 0) ? v7238 : (v7238 & (v7238 - 0x8000000000000000)))
  t237 = (v7282 - v7112)
  t238 = (v7284 + v7274)
  t239 = (v7331 + v7118)
  t240 = zext<?>(v7436)
  t241 = zext<?>(v7441)
  t242 = concat(0x0, ((v7460 == 1) ? 0x1 : 0x0))
  t243 = zext<?>(v7470)
  t244 = (v7473 << 0x15)
  t245 = (v7442 | v7475)
  t246 = concat(0x0, ((v7501 == 1) ? 0x1 : 0x0))
  t247 = zext<?>(v7505)
  t248 = zext<?>(v7513)
  t249 = zext<?>(v7522)
  t250 = (v7514 << 0x2a)
  t251 = (v7482 & v7537)
  t252 = (v7539 | v7530)
  t253 = concat(extract<63:8>(v7523), ((v7558 == 1) ? 0x1 : 0x0))
  t254 = concat(0x0, (((v7460 == 1) ? 0x1 : 0x0) & ((v7558 == 1) ? 0x1 : 0x0)))
  t255 = concat(0x0, ((((v7460 == 1) ? 0x1 : 0x0) & ((v7558 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7261)))
  t256 = zext<?>(v7577)
  t257 = (v7578 << 0x3f)
  t258 = ((extract<0:0>((v7546 >> 0x3f)) == 0) ? v7546 : (v7546 & (v7546 - 0x8000000000000000)))
  t259 = (v7588 - v7590)
  t260 = (v7592 + v7580)
  t261 = (v7608 + v7418)
  t262 = zext<?>(v7796)
  t263 = zext<?>(v7799)
  t264 = concat(0x0, ((v7816 == 1) ? 0x1 : 0x0))
  t265 = zext<?>(v7824)
  t266 = (v7827 << 0x15)
  t267 = (v7800 | v7829)
  t268 = concat(0x0, ((v7855 == 1) ? 0x1 : 0x0))
  t269 = zext<?>(v7859)
  t270 = zext<?>(v7867)
  t271 = zext<?>(v7876)
  t272 = (v7868 << 0x2a)
  t273 = (v7836 & v7537)
  t274 = (v7891 | v7884)
  t275 = concat(extract<63:8>(v7877), ((v7910 == 1) ? 0x1 : 0x0))
  t276 = concat(0x0, (((v7816 == 1) ? 0x1 : 0x0) & ((v7910 == 1) ? 0x1 : 0x0)))
  t277 = concat(0x0, ((((v7816 == 1) ? 0x1 : 0x0) & ((v7910 == 1) ? 0x1 : 0x0)) ^ v5221))
  t278 = zext<?>(v7929)
  t279 = (v7930 << 0x3f)
  t280 = ((extract<0:0>((v7898 >> 0x3f)) == 0) ? v7898 : (v7898 & (v7898 - 0x8000000000000000)))
  t281 = (v7940 - v7942)
  t282 = (v7944 + v7932)
  t283 = (v7960 + v7737)
  t284 = (v7964 - v7747)
  t285 = (v7980 - v7788)
  t286 = (v8004 + v8014)
  t287 = (v8057 - v8028)
  t288 = (v8059 - v8053)
  t289 = (v8077 + v8075)
  t290 = (v8097 + v8105)
  t291 = zext<?>(v8121)
  t292 = zext<?>(v8126)
  t293 = concat(0x0, ((v8143 == 1) ? 0x1 : 0x0))
  t294 = zext<?>(v8153)
  t295 = (v8162 << 0x15)
  t296 = (v8127 | v8164)
  t297 = concat(0x0, ((v8190 == 1) ? 0x1 : 0x0))
  t298 = zext<?>(v8194)
  t299 = zext<?>(v8202)
  t300 = zext<?>(v8211)
  t301 = (v8203 << 0x2a)
  t302 = (v8171 & v8226)
  t303 = (v8228 | v8219)
  t304 = concat(extract<63:8>(v8219), ((v8247 == 1) ? 0x1 : 0x0))
  t305 = concat(0x0, (((v8143 == 1) ? 0x1 : 0x0) & ((v8247 == 1) ? 0x1 : 0x0)))
  t306 = concat(0x0, ((((v8143 == 1) ? 0x1 : 0x0) & ((v8247 == 1) ? 0x1 : 0x0)) ^ v5221))
  t307 = ((extract<0:0>((v8235 >> 0x3f)) == 0) ? v8235 : (v8235 & (v8235 - 0x8000000000000000)))
  t308 = (v8266 - v8268)
  t309 = zext<?>(v8279)
  t310 = (v8280 << 0x3f)
  t311 = (v8270 + v8282)
  t312 = (v8339 + v7118)
  t313 = (v8811 ^ v8809)
  t314 = (v8813 * v8809)
  t315 = (v8824 >> 0x3c)
  t316 = (v8833 >> 0x20)
  t317 = (v8835 >> (zext<64>(extract<7:0>(v8826)) & 0x3f))
  t318 = (v8842 ^ v8820)
  t319 = (v8861 * v8809)
  t320 = (v8868 ^ v3495)
  t321 = (v8879 - v8853)
  t322 = (v8932 - v8915)
  t323 = (v8948 + v8940)
  t324 = (v8950 * v8958)
  t325 = (v8915 + v8960)
  t326 = (v8966 - v8964)
  t327 = (v8968 - v8853)
  t328 = (v9056 - v8960)
  t329 = (v9064 - v9044)
  t330 = (v9120 + v9072)
  t331 = (v9156 - v8960)
  t332 = (v9164 - v9044)
  t333 = (v9178 - v9174)
  t334 = (v9194 + v9186)
  t335 = (v9204 + v8964)
  t336 = (v9212 + v9044)
  t337 = (v9220 + v9174)
  t338 = (v9236 + v9228)
  t339 = (v9280 - v9273)
  t340 = (v9290 + v9282)
  t341 = (v9328 | v9326)
  t342 = (v9330 | v9337)
  t343 = (v9339 | v9319)
  t344 = (v9292 * v9346)
  t345 = (v9302 + v9364)
  t346 = (v9387 | v8958)
  t347 = (v9389 | v9319)
  t348 = (v9415 * v9407)
  t349 = (v9425 - v9419)
  t350 = (v9407 - v9419)
  t351 = (v9433 + v9457)
  t352 = (v9449 - v9457)
  t353 = (v9417 * v4377)
  t354 = (v10391 - v10393)
  t355 = (v10395 + v10383)
  t356 = (v10411 - v10393)
  t357 = (v10393 + v4327)
  t358 = (v10413 - v10429)
  t359 = (v10421 + v10429)
  t360 = (v10493 & 0xffffffffffffff00)
  t361 = (v10502 | v10495)
  t362 = (v10511 - v10504)
  t363 = (v10513 * v9346)
  t364 = (v10521 + v10504)
  t365 = (v10856 * v10908)
  t366 = (v10872 - v10910)
  t367 = (v10829 + v10910)
  t368 = (v10928 + v10924)
  t369 = concat(extract<63:8>(v11116), 0x0)
  t370 = (v11134 - v10910)
  t371 = concat(extract<63:8>(v11116), 0xf9)
  t372 = (v11142 + v11166)
  t373 = (v11173 - v10924)
  t374 = (v11189 - v10924)
  t375 = (v10930 + v11201)
  t376 = (v11191 - v11201)
  t377 = zext<?>(v11351)
  t378 = zext<?>(v11359)
  t379 = (v11484 - v11476)
  t380 = (v11494 + v11486)
  t381 = (v11496 * v10908)
  t382 = (v11504 + v11476)
  t383 = (v11516 - v11508)
  t384 = (v11508 + v4226)
  t385 = (v11540 + v11532)
  t386 = (v11542 + v11528)
  t387 = (v11623 * v10908)
  t388 = (v11613 - v11631)
  t389 = (v11583 + v11635)
  t390 = (v11635 - v11651)
  t391 = (v11663 + v11655)
  t392 = (v11655 - v11673)
  t393 = (v11685 + v11677)
  t394 = (v11715 + v11631)
  t395 = (v11723 + v11651)
  t396 = (v11731 + v11673)
  t397 = (v11755 + v11747)
  t398 = (v11757 + v9252)
  t399 = extract<63:56>(v2059)
  t400 = extract<55:48>(v2059)
  t401 = extract<47:40>(v2059)
  t402 = extract<39:32>(v2059)
  t403 = extract<31:24>(v2059)
  t404 = extract<23:16>(v2059)
  t405 = extract<15:8>(v2059)
  t406 = extract<63:56>(v2050)
  t407 = extract<55:48>(v2050)
  t408 = extract<47:40>(v2050)
  t409 = extract<39:32>(v2050)
  t410 = extract<31:24>(v2050)
  t411 = extract<23:16>(v2050)
  t412 = extract<15:8>(v2050)
  t413 = extract<63:56>(v2056)
  t414 = extract<55:48>(v2056)
  t415 = extract<47:40>(v2056)
  t416 = extract<39:32>(v2056)
  t417 = extract<31:24>(v2056)
  t418 = extract<23:16>(v2056)
  t419 = extract<15:8>(v2056)
  t420 = extract<63:56>(v2048)
  t421 = extract<55:48>(v2048)
  t422 = extract<47:40>(v2048)
  t423 = extract<39:32>(v2048)
  t424 = extract<31:24>(v2048)
  t425 = extract<23:16>(v2048)
  t426 = extract<15:8>(v2048)
  t427 = extract<63:56>(v2049)
  t428 = extract<55:48>(v2049)
  t429 = extract<47:40>(v2049)
  t430 = extract<39:32>(v2049)
  t431 = extract<31:24>(v2049)
  t432 = extract<23:16>(v2049)
  t433 = extract<15:8>(v2049)
  t434 = extract<63:56>(v2055)
  t435 = extract<55:48>(v2055)
  t436 = extract<47:40>(v2055)
  t437 = extract<39:32>(v2055)
  t438 = extract<31:24>(v2055)
  t439 = extract<23:16>(v2055)
  t440 = extract<15:8>(v2055)
  t441 = extract<63:56>(v2054)
  t442 = extract<55:48>(v2054)
  t443 = extract<47:40>(v2054)
  t444 = extract<39:32>(v2054)
  t445 = extract<31:24>(v2054)
  t446 = extract<23:16>(v2054)
  t447 = extract<15:8>(v2054)
  t448 = extract<63:56>(v2051)
  t449 = extract<55:48>(v2051)
  t450 = extract<47:40>(v2051)
  t451 = extract<39:32>(v2051)
  t452 = extract<31:24>(v2051)
  t453 = extract<23:16>(v2051)
  t454 = extract<15:8>(v2051)
  t455 = extract<63:56>(v2247)
  t456 = extract<55:48>(v2247)
  t457 = extract<47:40>(v2247)
  t458 = extract<39:32>(v2247)
  t459 = extract<31:24>(v2247)
  t460 = extract<23:16>(v2247)
  t461 = extract<15:8>(v2247)
  t462 = extract<63:56>(v2058)
  t463 = extract<55:48>(v2058)
  t464 = extract<47:40>(v2058)
  t465 = extract<39:32>(v2058)
  t466 = extract<31:24>(v2058)
  t467 = extract<23:16>(v2058)
  t468 = extract<15:8>(v2058)
  t469 = extract<63:56>(v2053)
  t470 = extract<55:48>(v2053)
  t471 = extract<47:40>(v2053)
  t472 = extract<39:32>(v2053)
  t473 = extract<31:24>(v2053)
  t474 = extract<23:16>(v2053)
  t475 = extract<15:8>(v2053)
  t476 = extract<63:56>(v2057)
  t477 = extract<55:48>(v2057)
  t478 = extract<47:40>(v2057)
  t479 = extract<39:32>(v2057)
  t480 = extract<31:24>(v2057)
  t481 = extract<23:16>(v2057)
  t482 = extract<15:8>(v2057)
  t483 = extract<63:56>(v3382)
  t484 = extract<55:48>(v3382)
  t485 = extract<47:40>(v3382)
  t486 = extract<39:32>(v3382)
  t487 = extract<31:24>(v3382)
  t488 = extract<23:16>(v3382)
  t489 = extract<15:8>(v3382)
  t490 = extract<63:56>(v3495)
  t491 = extract<55:48>(v3495)
  t492 = extract<47:40>(v3495)
  t493 = extract<39:32>(v3495)
  t494 = extract<31:24>(v3495)
  t495 = extract<23:16>(v3495)
  t496 = extract<15:8>(v3495)
  t497 = (extract<31:0>(v3709) & 0x1)
  t498 = extract<63:56>(v3818)
  t499 = extract<55:48>(v3818)
  t500 = extract<47:40>(v3818)
  t501 = extract<39:32>(v3818)
  t502 = extract<31:24>(v3817)
  t503 = extract<23:16>(v3817)
  t504 = extract<15:8>(v3817)
  t505 = extract<63:56>(v4141)
  t506 = extract<55:48>(v4141)
  t507 = extract<47:40>(v4141)
  t508 = extract<39:32>(v4141)
  t509 = extract<63:56>(v4211)
  t510 = extract<55:48>(v4211)
  t511 = extract<47:40>(v4211)
  t512 = extract<39:32>(v4211)
  t513 = extract<31:24>(v4211)
  t514 = extract<23:16>(v4211)
  t515 = extract<15:8>(v4211)
  t516 = extract<63:56>(v4239)
  t517 = extract<55:48>(v4239)
  t518 = extract<47:40>(v4239)
  t519 = extract<39:32>(v4239)
  t520 = extract<31:24>(v4239)
  t521 = extract<23:16>(v4239)
  t522 = extract<15:8>(v4239)
  t523 = extract<63:56>(v4252)
  t524 = extract<55:48>(v4252)
  t525 = extract<47:40>(v4252)
  t526 = extract<39:32>(v4252)
  t527 = extract<31:24>(v4252)
  t528 = extract<23:16>(v4252)
  t529 = extract<15:8>(v4252)
  t530 = extract<63:56>(v4265)
  t531 = extract<55:48>(v4265)
  t532 = extract<47:40>(v4265)
  t533 = extract<39:32>(v4265)
  t534 = extract<31:24>(v4265)
  t535 = extract<23:16>(v4265)
  t536 = extract<15:8>(v4265)
  t537 = extract<63:56>(v4278)
  t538 = extract<55:48>(v4278)
  t539 = extract<47:40>(v4278)
  t540 = extract<39:32>(v4278)
  t541 = extract<31:24>(v4278)
  t542 = extract<23:16>(v4278)
  t543 = extract<15:8>(v4278)
  t544 = extract<63:56>(v4377)
  t545 = extract<55:48>(v4377)
  t546 = extract<47:40>(v4377)
  t547 = extract<39:32>(v4377)
  t548 = extract<31:24>(v4377)
  t549 = extract<23:16>(v4377)
  t550 = extract<15:8>(v4377)
  t551 = (v4411 - v4402)
  t552 = extract<63:56>(v4402)
  t553 = extract<55:48>(v4402)
  t554 = extract<47:40>(v4402)
  t555 = extract<39:32>(v4402)
  t556 = extract<31:24>(v4402)
  t557 = extract<23:16>(v4402)
  t558 = extract<15:8>(v4402)
  t559 = extract<31:0>(v4420)
  t560 = (v4446 + zext<?>(v4429))
  t561 = (v4492 - v4488)
  t562 = extract<63:56>(v4420)
  t563 = extract<55:48>(v4420)
  t564 = extract<47:40>(v4420)
  t565 = extract<39:32>(v4420)
  t566 = extract<31:24>(v4420)
  t567 = extract<23:16>(v4420)
  t568 = extract<15:8>(v4420)
  t569 = (v4507 + zext<?>(v4501))
  t570 = (v4928 - v4402)
  t571 = (v4943 + zext<?>(v4937))
  t572 = extract<31:0>((v4398 + v5045))
  t573 = (v5047 & 0x1fffff)
  t574 = extract<63:56>(v5062)
  t575 = extract<55:48>(v5062)
  t576 = extract<47:40>(v5062)
  t577 = extract<39:32>(v5062)
  t578 = extract<31:24>(v5062)
  t579 = extract<23:16>(v5062)
  t580 = extract<15:8>(v5062)
  t581 = (v5052 - 0xac)
  t582 = extract<31:0>((v5095 + v5062))
  t583 = (v5097 & 0x1fffff)
  t584 = (extract<31:0>(v5141) & extract<31:0>(v5095))
  t585 = (v5143 + extract<31:0>(v5125))
  t586 = extract<63:56>(v5125)
  t587 = extract<55:48>(v5125)
  t588 = extract<47:40>(v5125)
  t589 = extract<39:32>(v5125)
  t590 = extract<31:24>(v5125)
  t591 = extract<23:16>(v5125)
  t592 = extract<15:8>(v5125)
  t593 = (v5097 | v5151)
  t594 = extract<63:56>(v5206)
  t595 = extract<55:48>(v5206)
  t596 = extract<47:40>(v5206)
  t597 = extract<39:32>(v5206)
  t598 = extract<31:24>(v5206)
  t599 = extract<23:16>(v5206)
  t600 = extract<15:8>(v5206)
  t601 = (v5173 & 0x1fffff)
  t602 = ((((v5089 == 1) ? 0x1 : 0x0) & ((v5229 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v5206))
  t603 = zext<?>(v5247)
  t604 = (v5365 - v5359)
  t605 = (extract<31:0>(v5352) + zext<?>(v5374))
  t606 = extract<31:0>((v4398 + v5440))
  t607 = (v5442 & 0x1fffff)
  t608 = (v5447 - 0xd0)
  t609 = extract<31:0>((v5470 + v5472))
  t610 = (v5474 & 0x1fffff)
  t611 = (extract<31:0>(v5507) & extract<31:0>(v5470))
  t612 = (v5509 + extract<31:0>(v5160))
  t613 = (v5474 | v5517)
  t614 = (v5526 & 0x1fffff)
  t615 = ((((v5464 == 1) ? 0x1 : 0x0) & ((v5562 == 1) ? 0x1 : 0x0)) ^ v5221)
  t616 = zext<?>(v5580)
  t617 = extract<31:0>((0x60 + v5925))
  t618 = (v5927 & 0x1fffff)
  t619 = (v5932 - 0x60)
  t620 = extract<31:0>((v5955 + v5472))
  t621 = (v5957 & 0x1fffff)
  t622 = (extract<31:0>(v5990) & extract<31:0>(v5955))
  t623 = (v5992 + extract<31:0>(v6000))
  t624 = (v5957 | v6002)
  t625 = (v6011 & 0x1fffff)
  t626 = ((((v5949 == 1) ? 0x1 : 0x0) & ((v6047 == 1) ? 0x1 : 0x0)) ^ v5221)
  t627 = zext<?>(v6076)
  t628 = extract<63:56>(v6125)
  t629 = extract<55:48>(v6125)
  t630 = extract<47:40>(v6125)
  t631 = extract<39:32>(v6125)
  t632 = extract<31:24>(v6125)
  t633 = extract<23:16>(v6125)
  t634 = extract<15:8>(v6125)
  t635 = extract<31:0>((v5925 + v6233))
  t636 = (v6235 & 0x1fffff)
  t637 = (v6240 - 0xc8)
  t638 = (extract<31:0>(v6265) + extract<31:0>(v6263))
  t639 = (v6267 & 0x1fffff)
  t640 = (extract<31:0>(v6306) & extract<31:0>(v6263))
  t641 = (v6308 + extract<31:0>(v6000))
  t642 = (v6267 | v6316)
  t643 = (v6325 & 0x1fffff)
  t644 = ((((v6257 == 1) ? 0x1 : 0x0) & ((v6361 == 1) ? 0x1 : 0x0)) ^ v5221)
  t645 = zext<?>(v6379)
  t646 = extract<63:56>(v6393)
  t647 = extract<55:48>(v6393)
  t648 = extract<47:40>(v6393)
  t649 = extract<39:32>(v6393)
  t650 = extract<31:24>(v6393)
  t651 = extract<23:16>(v6393)
  t652 = extract<15:8>(v6393)
  t653 = (v6609 - v4402)
  t654 = (extract<31:0>(v6624) + zext<?>(v6618))
  t655 = extract<31:0>((v6603 + v6723))
  t656 = (v6725 & 0x1fffff)
  t657 = (v6730 - 0xe4)
  t658 = extract<31:0>((v6753 + v6755))
  t659 = (v6757 & 0x1fffff)
  t660 = (extract<31:0>(v6790) & extract<31:0>(v6753))
  t661 = (v6792 + extract<31:0>(v6800))
  t662 = (v6757 | v6802)
  t663 = (v6811 & 0x1fffff)
  t664 = ((((v6747 == 1) ? 0x1 : 0x0) & ((v6847 == 1) ? 0x1 : 0x0)) ^ v5221)
  t665 = zext<?>(v6865)
  t666 = extract<31:0>((v7128 + v7126))
  t667 = (v7130 & 0x1fffff)
  t668 = (v7135 - 0x270)
  t669 = extract<31:0>((v7158 + v6755))
  t670 = (v7160 & 0x1fffff)
  t671 = (extract<31:0>(v7193) & extract<31:0>(v7158))
  t672 = (v7195 + extract<31:0>(v7203))
  t673 = (v7160 | v7205)
  t674 = (v7214 & 0x1fffff)
  t675 = ((((v7152 == 1) ? 0x1 : 0x0) & ((v7250 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7261))
  t676 = zext<?>(v7270)
  t677 = extract<31:0>((v7128 + v7434))
  t678 = (v7436 & 0x1fffff)
  t679 = (v7441 - 0x258)
  t680 = extract<31:0>((v7466 + v7468))
  t681 = (v7470 & 0x1fffff)
  t682 = (extract<31:0>(v7503) & extract<31:0>(v7466))
  t683 = (v7505 + extract<31:0>(v7203))
  t684 = (v7470 | v7513)
  t685 = (v7522 & 0x1fffff)
  t686 = ((((v7460 == 1) ? 0x1 : 0x0) & ((v7558 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7261))
  t687 = zext<?>(v7576)
  t688 = extract<31:0>((v7794 + v7792))
  t689 = (v7796 & 0x1fffff)
  t690 = (v7799 - 0x280)
  t691 = extract<31:0>((v7822 + v7468))
  t692 = (v7824 & 0x1fffff)
  t693 = (extract<31:0>(v7857) & extract<31:0>(v7822))
  t694 = (v7859 + extract<31:0>(v5125))
  t695 = (v7824 | v7867)
  t696 = (v7876 & 0x1fffff)
  t697 = ((((v7816 == 1) ? 0x1 : 0x0) & ((v7910 == 1) ? 0x1 : 0x0)) ^ v5221)
  t698 = zext<?>(v7928)
  t699 = extract<31:0>((v7794 + v8119))
  t700 = (v8121 & 0x1fffff)
  t701 = (v8126 - 0x298)
  t702 = (extract<31:0>(v8151) + extract<31:0>(v8149))
  t703 = (v8153 & 0x1fffff)
  t704 = (extract<31:0>(v8192) & extract<31:0>(v8149))
  t705 = (v8194 + extract<31:0>(v5125))
  t706 = (v8153 | v8202)
  t707 = (v8211 & 0x1fffff)
  t708 = ((((v8143 == 1) ? 0x1 : 0x0) & ((v8247 == 1) ? 0x1 : 0x0)) ^ v5221)
  t709 = zext<?>(v8278)
  t710 = extract<63:56>(v8111)
  t711 = extract<55:48>(v8111)
  t712 = extract<47:40>(v8111)
  t713 = extract<39:32>(v8111)
  t714 = extract<31:24>(v8111)
  t715 = extract<23:16>(v8111)
  t716 = extract<15:8>(v8111)
  t717 = extract<63:56>(v8872)
  t718 = extract<55:48>(v8872)
  t719 = extract<47:40>(v8872)
  t720 = extract<39:32>(v8872)
  t721 = extract<31:24>(v8872)
  t722 = extract<23:16>(v8872)
  t723 = extract<15:8>(v8872)
  t724 = extract<63:56>(v9252)
  t725 = extract<55:48>(v9252)
  t726 = extract<47:40>(v9252)
  t727 = extract<39:32>(v9252)
  t728 = extract<31:24>(v9252)
  t729 = extract<23:16>(v9252)
  t730 = extract<15:8>(v9252)
  t731 = extract<63:56>(v9346)
  t732 = extract<55:48>(v9346)
  t733 = extract<47:40>(v9346)
  t734 = extract<39:32>(v9346)
  t735 = extract<31:24>(v9346)
  t736 = extract<23:16>(v9346)
  t737 = extract<15:8>(v9346)
  t738 = extract<63:56>(v9368)
  t739 = extract<55:48>(v9368)
  t740 = extract<47:40>(v9368)
  t741 = extract<39:32>(v9368)
  t742 = extract<31:24>(v9368)
  t743 = extract<23:16>(v9368)
  t744 = extract<15:8>(v9368)
  t745 = extract<63:56>(v9481)
  t746 = extract<55:48>(v9481)
  t747 = extract<47:40>(v9481)
  t748 = extract<39:32>(v9481)
  t749 = extract<31:24>(v9481)
  t750 = extract<23:16>(v9481)
  t751 = extract<15:8>(v9481)
  t752 = extract<63:56>(v9529)
  t753 = extract<55:48>(v9529)
  t754 = extract<47:40>(v9529)
  t755 = extract<39:32>(v9529)
  t756 = extract<31:24>(v9529)
  t757 = extract<23:16>(v9529)
  t758 = extract<15:8>(v9529)
  t759 = extract<63:56>(v10453)
  t760 = extract<55:48>(v10453)
  t761 = extract<47:40>(v10453)
  t762 = extract<39:32>(v10453)
  t763 = extract<31:24>(v10453)
  t764 = extract<23:16>(v10453)
  t765 = extract<15:8>(v10453)
  t766 = extract<63:56>(v10525)
  t767 = extract<55:48>(v10525)
  t768 = extract<47:40>(v10525)
  t769 = extract<39:32>(v10525)
  t770 = extract<31:24>(v10525)
  t771 = extract<23:16>(v10525)
  t772 = extract<15:8>(v10525)
  t773 = extract<63:56>(v11051)
  t774 = extract<55:48>(v11051)
  t775 = extract<47:40>(v11051)
  t776 = extract<39:32>(v11051)
  t777 = extract<31:24>(v11051)
  t778 = extract<23:16>(v11051)
  t779 = extract<15:8>(v11051)
  t780 = extract<63:56>(v11064)
  t781 = extract<55:48>(v11064)
  t782 = extract<47:40>(v11064)
  t783 = extract<39:32>(v11064)
  t784 = extract<31:24>(v11064)
  t785 = extract<23:16>(v11064)
  t786 = extract<15:8>(v11064)
  t787 = extract<63:56>(v11077)
  t788 = extract<55:48>(v11077)
  t789 = extract<47:40>(v11077)
  t790 = extract<39:32>(v11077)
  t791 = extract<31:24>(v11077)
  t792 = extract<23:16>(v11077)
  t793 = extract<15:8>(v11077)
  t794 = extract<63:56>(v11090)
  t795 = extract<55:48>(v11090)
  t796 = extract<47:40>(v11090)
  t797 = extract<39:32>(v11090)
  t798 = extract<31:24>(v11090)
  t799 = extract<23:16>(v11090)
  t800 = extract<15:8>(v11090)
  t801 = extract<63:56>(v11103)
  t802 = extract<55:48>(v11103)
  t803 = extract<47:40>(v11103)
  t804 = extract<39:32>(v11103)
  t805 = extract<31:24>(v11103)
  t806 = extract<23:16>(v11103)
  t807 = extract<15:8>(v11103)
  t808 = extract<63:56>(v11116)
  t809 = extract<55:48>(v11116)
  t810 = extract<47:40>(v11116)
  t811 = extract<39:32>(v11116)
  t812 = extract<31:24>(v11116)
  t813 = extract<23:16>(v11116)
  t814 = extract<15:8>(v11116)
  t815 = extract<63:56>(v11227)
  t816 = extract<55:48>(v11227)
  t817 = extract<47:40>(v11227)
  t818 = extract<39:32>(v11227)
  t819 = extract<31:24>(v11227)
  t820 = extract<23:16>(v11227)
  t821 = extract<15:8>(v11227)
  t822 = (0x1 | v3817)
  t823 = (0x1 | v11351)
  t824 = extract<63:56>(v11550)
  t825 = extract<55:48>(v11550)
  t826 = extract<47:40>(v11550)
  t827 = extract<39:32>(v11550)
  t828 = extract<31:24>(v11550)
  t829 = extract<23:16>(v11550)
  t830 = extract<15:8>(v11550)
  t831 = extract<7:0>(v11853)
  t832 = (0x2 * extract<7:0>(v11853))
  t833 = (0x3 * extract<7:0>(v11853))
  t834 = (0x4 * extract<7:0>(v11853))
  t835 = (0x5 * extract<7:0>(v11853))
  t836 = (0x6 * extract<7:0>(v11853))
  t837 = (0x7 * extract<7:0>(v11853))
  t838 = (0x8 * extract<7:0>(v11853))
  t839 = (0x9 * extract<7:0>(v11853))
  t840 = (0xa * extract<7:0>(v11853))
  t841 = (0xb * extract<7:0>(v11853))
  t842 = (0xc * extract<7:0>(v11853))
  t843 = (0xd * extract<7:0>(v11853))
  t844 = (0xe * extract<7:0>(v11853))
  t845 = (0xf * extract<7:0>(v11853))
  t846 = (0x10 * extract<7:0>(v11853))
  t847 = (0x11 * extract<7:0>(v11853))
  t848 = (0x12 * extract<7:0>(v11853))
  t849 = (0x13 * extract<7:0>(v11853))
  t850 = (0x14 * extract<7:0>(v11853))
  t851 = (0x15 * extract<7:0>(v11853))
  t852 = (0x16 * extract<7:0>(v11853))
  t853 = (0x17 * extract<7:0>(v11853))
  t854 = (0x18 * extract<7:0>(v11853))
  t855 = (0x19 * extract<7:0>(v11853))
  t856 = (0x1a * extract<7:0>(v11853))
  t857 = (0x1b * extract<7:0>(v11853))
  t858 = (0x1c * extract<7:0>(v11853))
  t859 = (0x1d * extract<7:0>(v11853))
  t860 = (0x1e * extract<7:0>(v11853))
  t861 = (0x1f * extract<7:0>(v11853))
  t862 = (0x20 * extract<7:0>(v11853))
  t863 = (0x21 * extract<7:0>(v11853))
  t864 = (0x22 * extract<7:0>(v11853))
  t865 = (0x23 * extract<7:0>(v11853))
  t866 = (0x24 * extract<7:0>(v11853))
  t867 = (0x25 * extract<7:0>(v11853))
  t868 = (0x26 * extract<7:0>(v11853))
  t869 = (0x27 * extract<7:0>(v11853))
  t870 = (0x28 * extract<7:0>(v11853))
  t871 = (0x29 * extract<7:0>(v11853))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180151d46: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18156828b: mov rbp, rsp
    rbp = v2770;

    // 0x181568295: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x1815682a1: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x1815682ad: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x1815682b9: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1815682c1: mov rdi, r12
    rdi = v2673;

    // 0x18156831a: imul rdx, r8
    rdx = v2913;

    // 0x18156831e: mov r13, r8
    r13 = v2891;

    // 0x181568379: mov r8, rax
    r8 = v3036;

    // 0x18156837c: mov r11, rax
    r11 = v3036;

    // 0x18156837f: xor r8, rdx
    r8 = v3038;

    // 0x181568386: mov rcx, r8
    rcx = v3051;

    // 0x18156838d: mov rax, r8
    rax = v3051;

    // 0x1815683a4: mov r9, r11
    r9 = v3042;

    // 0x1815683a7: xor r9, r8
    r9 = v3087;

    // 0x1815683ae: mov rcx, r9
    rcx = v3098;

    // 0x1815683b5: mov r10, r9
    r10 = v3098;

    // 0x1815683f8: mov r8, r11
    r8 = v3042;

    // 0x1815683fb: xor r8, rdx
    r8 = v3177;

    // 0x181568402: mov rcx, r8
    rcx = v3199;

    // 0x181568409: mov r9, r8
    r9 = v3199;

    // 0x181568436: mov r10, rdx
    r10 = v3274;

    // 0x18156844a: mov r8, r11
    r8 = v3042;

    // 0x18156844d: xor r8, rdx
    r8 = v3289;

    // 0x181568454: mov rcx, r8
    rcx = v3300;

    // 0x18156845b: mov r9, r8
    r9 = v3300;

    // 0x18156848d: mov rax, qword ptr [rdi + 8]
    rax = v2059;

    // 0x18156849b: mov r9, rax
    r9 = v3382;

    // 0x18156849e: xor r9, r8
    r9 = t1;

    // 0x1815684a1: imul r9, r8
    r9 = t2;

    // 0x1815684a5: mov rcx, r9
    rcx = v3395;

    // 0x1815684a8: shr rcx, 0x3c
    rcx = t3;

    // 0x1815684ac: mov r11, r9
    r11 = v3395;

    // 0x1815684af: shr r11, 0x20
    r11 = t4;

    // 0x1815684b3: shr r11, cl
    r11 = t5;

    // 0x1815684b6: xor r11, r9
    r11 = t6;

    // 0x1815684b9: imul r11, r8
    r11 = t7;

    // 0x1815684bd: mov rbx, r11
    rbx = v3431;

    // 0x1815684ca: mov r9, rax
    r9 = v3382;

    // 0x1815684cd: xor r9, r8
    r9 = t8;

    // 0x1815684d0: imul r9, r8
    r9 = t9;

    // 0x1815684d4: mov rcx, r9
    rcx = v3448;

    // 0x1815684d7: shr rcx, 0x3c
    rcx = t10;

    // 0x1815684db: mov r11, r9
    r11 = v3448;

    // 0x1815684de: shr r11, 0x20
    r11 = t11;

    // 0x1815684e2: shr r11, cl
    r11 = t12;

    // 0x1815684e5: xor r11, r9
    r11 = t13;

    // 0x1815684e8: imul r11, r8
    r11 = t14;

    // 0x1815684ec: xor r11, rbx
    r11 = t15;

    // 0x1815684ef: mov r14, rbx
    r14 = v3435;

    // 0x1815684fc: xor r8, r11
    r8 = t16;

    // 0x181568509: mov rbx, rax
    rbx = v3382;

    // 0x18156850c: mov rdi, rax
    rdi = v3382;

    // 0x181568513: xor rbx, r11
    rbx = t17;

    // 0x181568516: imul rbx, r11
    rbx = t18;

    // 0x18156851a: mov rcx, rbx
    rcx = v3530;

    // 0x18156851d: shr rcx, 0x3c
    rcx = t19;

    // 0x181568521: mov r9, rbx
    r9 = v3530;

    // 0x181568524: shr r9, 0x20
    r9 = t20;

    // 0x181568528: shr r9, cl
    r9 = t21;

    // 0x18156852b: xor r9, rbx
    r9 = t22;

    // 0x18156852e: imul r9, r11
    r9 = t23;

    // 0x181568532: xor r9, r14
    r9 = t24;

    // 0x181568535: mov rax, r14
    rax = v3495;

    // 0x181568549: mov rbx, rdi
    rbx = v3510;

    // 0x18156854c: xor rbx, r11
    rbx = t25;

    // 0x18156854f: imul rbx, r11
    rbx = t26;

    // 0x181568553: mov rcx, rbx
    rcx = v3601;

    // 0x181568556: shr rcx, 0x3c
    rcx = t27;

    // 0x18156855a: mov r14, rbx
    r14 = v3601;

    // 0x18156855d: shr r14, 0x20
    r14 = t28;

    // 0x181568561: shr r14, cl
    r14 = t29;

    // 0x18156856e: xor rcx, r9
    rcx = t30;

    // 0x181568571: or rcx, r8
    rcx = t31;

    // 0x181568574: xor r14, rbx
    r14 = t32;

    // 0x181568577: imul r14, r11
    r14 = t33;

    // 0x18156857b: xor r14, rax
    r14 = t34;

    // 0x181568588: xor r8, r14
    r8 = t35;

    // 0x181568590: mov r10, rax
    r10 = v3675;

    // 0x181568599: or r8, rcx
    r8 = t36;

    // 0x18156859c: sete al
    rax = t37;

    // 0x1815685a9: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2818;

    // 0x1815685ad: mov r8, rsi
    r8 = v3713;

    // 0x1815685b0: xor r8, rdx
    r8 = v3711;

    // 0x1815685b7: mov rcx, r8
    rcx = v3724;

    // 0x1815685be: mov r9, r8
    r9 = v3724;

    // 0x1815685cf: mov r11, r9
    r11 = v3760;

    // 0x1815685dc: mov r8, rsi
    r8 = v3713;

    // 0x1815685df: xor r8, rdx
    r8 = v3766;

    // 0x1815685e6: mov rcx, r8
    rcx = v3777;

    // 0x1815685ed: mov r9, r8
    r9 = v3777;

    // 0x1815685fe: and eax, r13d
    rax = t38;

    // 0x181568601: mov r13, rax
    r13 = v3818;

    // 0x18156860e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2831;

    // 0x181568623: mov r14, r11
    r14 = v3764;

    // 0x18156864d: mov r9, rsi
    r9 = v3713;

    // 0x181568650: xor r9, r8
    r9 = v3915;

    // 0x181568657: mov rcx, r9
    rcx = v3926;

    // 0x18156865e: mov r11, r9
    r11 = v3926;

    // 0x181568665: shr r11, cl
    r11 = v3941;

    // 0x18156869e: xor rsi, r8
    rsi = v4017;

    // 0x1815686a5: mov rcx, rsi
    rcx = v4026;

    // 0x1815686ac: mov r11, rsi
    r11 = v4026;

    // 0x1815686f0: or r12, rcx
    r12 = v4125;

    // 0x1815686f3: mov rcx, rax
    rcx = v4101;

    // 0x1815686f6: or rcx, r13
    rcx = v3825;

    // 0x18156870b: or r12, rax
    r12 = v4159;

    // 0x18156870e: or r12, rcx
    r12 = t39;

    // 0x181568711: or r12, r10
    r12 = t40;

    // 0x18156871e: imul rcx, r12
    rcx = t41;

    // 0x18156872c: add rax, rcx
    rax = t42;

    // 0x18156872f: mov rcx, qword ptr [rbp - 0x140]
    rcx = v2673;

    // 0x181568736: imul rax, qword ptr [rcx + 0xa0]
    rax = t43;

    // 0x181568745: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x18156874f: mov rax, qword ptr [rcx + 0x38]
    rax = v2050;

    // 0x18156875a: mov rax, qword ptr [rcx + 0x78]
    rax = v2048;

    // 0x181568765: mov rax, qword ptr [rcx + 0xc8]
    rax = v2051;

    // 0x181568773: mov rax, qword ptr [rcx + 0xf0]
    rax = v2247;

    // 0x18156879d: mov rdx, qword ptr [rcx + 0x80]
    rdx = v2049;

    // 0x1815687ae: mov rax, qword ptr [rbp - 8]
    rax = v2938;

    // 0x1815687cc: mov rcx, qword ptr [rbp - 0x148]
    rcx = v2998;

    // 0x1815687de: mov r13, qword ptr [rbp - 0x48]
    r13 = v2891;

    // 0x1815687e2: imul rax, r13
    rax = v4350;

    // 0x1815687eb: add rdx, rcx
    rdx = t44;

    // 0x1815687ff: mov r10, qword ptr [rbp - 0x28]
    r10 = v3382;

    // 0x181568803: mov r12, r10
    r12 = v4398;

    // 0x181568806: and r12, rsi
    r12 = t45;

    // 0x181568809: lea rax, [r10 + 0xab]
    rax = t46;

    // 0x181568810: and rax, rsi
    rax = t47;

    // 0x181568813: mov r14, r10
    r14 = v4398;

    // 0x181568816: shr r14, 0x25
    r14 = t48;

    // 0x181568824: mov ecx, r14d
    rcx = t49;

    // 0x181568827: adc ecx, 0
    rcx = t50;

    // 0x18156882a: shl rcx, 0x25
    rcx = t51;

    // 0x18156882e: or rcx, rax
    rcx = t52;

    // 0x181568831: mov rax, r8
    rax = v4348;

    // 0x181568834: sub rax, rcx
    rax = t53;

    // 0x181568837: imul rax, r13
    rax = v4474;

    // 0x181568844: lea rdx, [r10 + rax]
    rdx = t54;

    // 0x181568848: and rdx, rsi
    rdx = t55;

    // 0x18156884e: mov eax, r14d
    rax = t56;

    // 0x181568855: adc eax, 0
    rax = t57;

    // 0x181568858: shl rax, 0x25
    rax = t58;

    // 0x181568866: mov r9, rcx
    r9 = v4486;

    // 0x181568869: mov r11, rcx
    r11 = v4486;

    // 0x18156886c: xor r9, r8
    r9 = v4537;

    // 0x181568873: mov rcx, r9
    rcx = v4550;

    // 0x18156887a: mov rsi, r9
    rsi = v4550;

    // 0x181568884: or rax, rdx
    rax = t59;

    // 0x181568898: mov r8, r11
    r8 = v4541;

    // 0x18156889b: mov rbx, r11
    rbx = v4541;

    // 0x18156889e: xor r8, rdx
    r8 = v4597;

    // 0x1815688a5: mov rcx, r8
    rcx = v4610;

    // 0x1815688ac: mov r9, r8
    r9 = v4610;

    // 0x1815688c0: mov r11, r9
    r11 = v4646;

    // 0x1815688da: mov r9, rbx
    r9 = v4601;

    // 0x1815688dd: mov r15, rbx
    r15 = v4601;

    // 0x1815688e7: xor r9, r8
    r9 = v4668;

    // 0x1815688ee: mov rcx, r9
    rcx = v4692;

    // 0x1815688f5: mov rsi, r9
    rsi = v4692;

    // 0x1815688fc: shr rsi, cl
    rsi = v4707;

    // 0x181568909: mov rbx, r11
    rbx = v4657;

    // 0x18156891d: mov r9, r15
    r9 = v4672;

    // 0x181568920: xor r9, r8
    r9 = v4752;

    // 0x181568927: mov rcx, r9
    rcx = v4763;

    // 0x18156892e: mov r11, r9
    r11 = v4763;

    // 0x181568950: mov rsi, r8
    rsi = v4812;

    // 0x181568953: mov rdi, r8
    rdi = v4812;

    // 0x181568956: sub rsi, rax
    rsi = t60;

    // 0x181568972: or rcx, rdx
    rcx = v4661;

    // 0x18156897b: imul rsi, r9
    rsi = v4818;

    // 0x181568986: mov rcx, r8
    rcx = v4879;

    // 0x181568989: sub rcx, rax
    rcx = t61;

    // 0x18156898c: add rax, rsi
    rax = t62;

    // 0x18156898f: sub rcx, rsi
    rcx = t63;

    // 0x181568992: imul rcx, r13
    rcx = v4899;

    // 0x1815689a1: lea rax, [r10 + 0xb8]
    rax = t64;

    // 0x1815689b2: and rax, rcx
    rax = t65;

    // 0x1815689b8: mov ecx, r14d
    rcx = t66;

    // 0x1815689bb: adc ecx, 0
    rcx = t67;

    // 0x1815689be: shl rcx, 0x25
    rcx = t68;

    // 0x1815689c2: or rcx, rax
    rcx = t69;

    // 0x1815689c5: mov rax, rdi
    rax = v4816;

    // 0x1815689c8: mov rbx, rdi
    rbx = v4816;

    // 0x1815689cb: sub rax, rcx
    rax = t70;

    // 0x1815689ce: imul rax, r9
    rax = v4973;

    // 0x1815689d2: mov r14, r9
    r14 = v4868;

    // 0x1815689d9: mov rdx, r8
    rdx = v4879;

    // 0x1815689dc: mov r9, r8
    r9 = v4879;

    // 0x1815689df: sub rdx, rcx
    rdx = t71;

    // 0x1815689e2: add rcx, rax
    rcx = t72;

    // 0x1815689e5: sub rdx, rax
    rdx = t73;

    // 0x1815689e8: imul rdx, r13
    rdx = v5018;

    // 0x1815689ec: mov r12, r13
    r12 = v4352;

    // 0x1815689fc: lea eax, [r10 + rdx]
    rax = t74;

    // 0x181568a05: and eax, ecx
    rax = t75;

    // 0x181568a07: mov rsi, r10
    rsi = v4398;

    // 0x181568a0a: shr rsi, 0x15
    rsi = t76;

    // 0x181568a16: setb cl
    rcx = t77;

    // 0x181568a19: lea edx, [rcx + rsi]
    rdx = t78;

    // 0x181568a1c: mov rsi, rdx
    rsi = v5098;

    // 0x181568a1f: shl rsi, 0x15
    rsi = t79;

    // 0x181568a23: or rax, rsi
    rax = t80;

    // 0x181568a26: mov rsi, r10
    rsi = v4398;

    // 0x181568a29: shr rsi, 0x2a
    rsi = t81;

    // 0x181568a2d: mov r8, rsi
    r8 = v5118;

    // 0x181568a38: sete sil
    rsi = t82;

    // 0x181568a3c: and esi, ecx
    rsi = t83;

    // 0x181568a3e: add esi, r8d
    rsi = t84;

    // 0x181568a41: mov r13, r8
    r13 = v5125;

    // 0x181568a48: or edx, esi
    rdx = t85;

    // 0x181568a4a: shl rsi, 0x2a
    rsi = t86;

    // 0x181568a58: and rax, rdi
    rax = t87;

    // 0x181568a5b: or rax, rsi
    rax = t88;

    // 0x181568a5e: mov rsi, r10
    rsi = v4398;

    // 0x181568a61: shr rsi, 0x3f
    rsi = t89;

    // 0x181568a6f: sete dl
    rdx = t90;

    // 0x181568a72: and cl, dl
    rcx = t91;

    // 0x181568a74: xor cl, sil
    rcx = t92;

    // 0x181568a77: movzx ecx, cl
    rcx = t93;

    // 0x181568a7a: shl rcx, 0x3f
    rcx = t94;

    // 0x181568a7e: btr rax, 0x3f
    rax = t95;

    // 0x181568a83: sub rax, r9
    rax = t96;

    // 0x181568a86: add rax, rcx
    rax = t97;

    // 0x181568a89: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3034;

    // 0x181568a8d: imul rax, rdi
    rax = v5269;

    // 0x181568a91: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2818;

    // 0x181568aa3: mov r11, qword ptr [rbp - 0x70]
    r11 = v2831;

    // 0x181568aaa: mov r9, rbx
    r9 = v4971;

    // 0x181568aad: mov r8, qword ptr [rbp - 0x40]
    r8 = v2805;

    // 0x181568ac8: mov rbx, r14
    rbx = v4985;

    // 0x181568acb: imul rbx, r9
    rbx = v5336;

    // 0x181568acf: mov rsi, r10
    rsi = v4398;

    // 0x181568ad2: shr rsi, 0x28
    rsi = t98;

    // 0x181568adc: lea r15, [r10 + r14]
    r15 = t99;

    // 0x181568aea: and r15, rcx
    r15 = t100;

    // 0x181568af0: adc esi, 0
    rsi = t101;

    // 0x181568af3: shl rsi, 0x28
    rsi = t102;

    // 0x181568af7: sub r15, rbx
    r15 = t103;

    // 0x181568afa: add r15, rsi
    r15 = t104;

    // 0x181568afd: sub r15, r8
    r15 = t105;

    // 0x181568b00: sub r15, rax
    r15 = t106;

    // 0x181568b03: add r15, rdx
    r15 = t107;

    // 0x181568b06: imul r15, r12
    r15 = v5428;

    // 0x181568b0f: lea edx, [r10 + rsi]
    rdx = t108;

    // 0x181568b19: and edx, r10d
    rdx = t109;

    // 0x181568b21: setb r14b
    r14 = t110;

    // 0x181568b25: mov r10, qword ptr [rbp - 0x38]
    r10 = v5062;

    // 0x181568b29: lea esi, [r14 + r10]
    rsi = t111;

    // 0x181568b2d: mov r12, rsi
    r12 = v5475;

    // 0x181568b30: shl r12, 0x15
    r12 = t112;

    // 0x181568b34: or rdx, r12
    rdx = t113;

    // 0x181568b40: sete r12b
    r12 = t114;

    // 0x181568b44: and r12d, r14d
    r12 = t115;

    // 0x181568b47: add r12d, r13d
    r12 = t116;

    // 0x181568b4a: or esi, r12d
    rsi = t117;

    // 0x181568b4d: shl r12, 0x2a
    r12 = t118;

    // 0x181568b5b: and rdx, r13
    rdx = t119;

    // 0x181568b5e: or rdx, r12
    rdx = t120;

    // 0x181568b67: sete sil
    rsi = t121;

    // 0x181568b6b: and r14b, sil
    r14 = t122;

    // 0x181568b6e: xor r14b, byte ptr [rbp - 8]
    r14 = t123;

    // 0x181568b72: movzx esi, r14b
    rsi = t124;

    // 0x181568b76: shl rsi, 0x3f
    rsi = t125;

    // 0x181568b7a: btr rdx, 0x3f
    rdx = t126;

    // 0x181568b83: sub rdx, r14
    rdx = t127;

    // 0x181568b86: add rdx, rsi
    rdx = t128;

    // 0x181568b89: imul rdx, qword ptr [rbp - 0x10]
    rdx = v5604;

    // 0x181568b8e: sub r9, r15
    r9 = t129;

    // 0x181568b91: add r9, rdx
    r9 = t130;

    // 0x181568b94: sub r9, rbx
    r9 = t131;

    // 0x181568b9d: add rax, r15
    rax = t132;

    // 0x181568ba0: imul r9, rdi
    r9 = v5632;

    // 0x181568ba4: add rax, r9
    rax = t133;

    // 0x181568bb1: mov r15, qword ptr [rbp - 0x78]
    r15 = v2818;

    // 0x181568bb5: add rsi, r15
    rsi = v5676;

    // 0x181568bd2: add rdx, r15
    rdx = v5705;

    // 0x181568bd5: mov rbx, rdx
    rbx = v5707;

    // 0x181568be8: mov r14, rsi
    r14 = v5680;

    // 0x181568c08: mov r12, r14
    r12 = v5736;

    // 0x181568c81: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2891;

    // 0x181568c85: imul rcx, rdi
    rcx = v5911;

    // 0x181568c89: mov r9, qword ptr [rbp - 0x28]
    r9 = v3382;

    // 0x181568c8d: lea edx, [r9 + 0x60]
    rdx = t134;

    // 0x181568c96: and edx, esi
    rdx = t135;

    // 0x181568c9e: setb r14b
    r14 = t136;

    // 0x181568ca2: lea esi, [r14 + r10]
    rsi = t137;

    // 0x181568ca6: mov r11, rsi
    r11 = v5958;

    // 0x181568ca9: shl r11, 0x15
    r11 = t138;

    // 0x181568cad: or rdx, r11
    rdx = t139;

    // 0x181568cb9: sete r11b
    r11 = t140;

    // 0x181568cbd: and r11d, r14d
    r11 = t141;

    // 0x181568cc0: mov r8, qword ptr [rbp - 0x30]
    r8 = v5125;

    // 0x181568cc4: add r11d, r8d
    r11 = t142;

    // 0x181568cc7: or esi, r11d
    rsi = t143;

    // 0x181568cca: shl r11, 0x2a
    r11 = t144;

    // 0x181568cd8: and rdx, r10
    rdx = t145;

    // 0x181568cdb: or rdx, r11
    rdx = t146;

    // 0x181568ce4: sete sil
    rsi = t147;

    // 0x181568ce8: btr rdx, 0x3f
    rdx = t148;

    // 0x181568ced: add rdx, rbx
    rdx = t149;

    // 0x181568cf0: and r14b, sil
    r14 = t150;

    // 0x181568cf3: xor r14b, byte ptr [rbp - 8]
    r14 = t151;

    // 0x181568cf7: movzx esi, r14b
    rsi = t152;

    // 0x181568cfb: shl rsi, 0x3f
    rsi = t153;

    // 0x181568cff: add rdx, rsi
    rdx = t154;

    // 0x181568d02: sub rdx, rcx
    rdx = t155;

    // 0x181568d05: imul rdx, qword ptr [rbp - 0x50]
    rdx = v6095;

    // 0x181568d1a: add rcx, rdx
    rcx = t156;

    // 0x181568d35: mov r10, qword ptr [rbp - 0x70]
    r10 = v2831;

    // 0x181568d3c: mov rax, qword ptr [rbp - 0x20]
    rax = v5307;

    // 0x181568d50: mov r12, qword ptr [rbp - 0x18]
    r12 = v4868;

    // 0x181568d54: imul r12, rsi
    r12 = v6169;

    // 0x181568d7f: imul rdx, rdi
    rdx = v6221;

    // 0x181568d89: lea r14d, [r9 + r11]
    r14 = t157;

    // 0x181568d92: and r14d, eax
    r14 = t158;

    // 0x181568d9a: setb al
    rax = t159;

    // 0x181568d9d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5062;

    // 0x181568da1: add ecx, eax
    rcx = t160;

    // 0x181568da3: mov r11, rcx
    r11 = v6268;

    // 0x181568da6: shl r11, 0x15
    r11 = t161;

    // 0x181568daa: or r14, r11
    r14 = t162;

    // 0x181568db6: sete r11b
    r11 = t163;

    // 0x181568dba: and r11d, eax
    r11 = t164;

    // 0x181568dbd: add r11d, r8d
    r11 = t165;

    // 0x181568dc0: or ecx, r11d
    rcx = t166;

    // 0x181568dc3: shl r11, 0x2a
    r11 = t167;

    // 0x181568dd1: and r14, rdi
    r14 = t168;

    // 0x181568dd4: or r14, r11
    r14 = t169;

    // 0x181568ddd: sete cl
    rcx = t170;

    // 0x181568de0: and al, cl
    rax = t171;

    // 0x181568de2: xor al, byte ptr [rbp - 8]
    rax = t172;

    // 0x181568de5: movzx eax, al
    rax = t173;

    // 0x181568de8: shl rax, 0x3f
    rax = t174;

    // 0x181568dec: btr r14, 0x3f
    r14 = t175;

    // 0x181568df1: or r14, rax
    r14 = t176;

    // 0x181568df8: mov rax, r14
    rax = v6393;

    // 0x181568dff: sub rax, r14
    rax = t177;

    // 0x181568e02: imul rax, qword ptr [rbp - 0x10]
    rax = v6415;

    // 0x181568e07: add rax, rsi
    rax = t178;

    // 0x181568e0a: sub rax, r12
    rax = t179;

    // 0x181568e0d: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2805;

    // 0x181568e17: sub rax, rdx
    rax = t180;

    // 0x181568e1d: mov r8, qword ptr [rbp - 0x50]
    r8 = v3034;

    // 0x181568e21: imul rax, r8
    rax = v6461;

    // 0x181568e25: add r15, rax
    r15 = t181;

    // 0x181568e32: mov r14, r10
    r14 = v6148;

    // 0x181568e58: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2891;

    // 0x181568e5c: imul rcx, rsi
    rcx = v6512;

    // 0x181568e73: imul rdx, r8
    rdx = v6553;

    // 0x181568e95: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3382;

    // 0x181568e99: lea rbx, [rdx + 0xac]
    rbx = t182;

    // 0x181568eaa: and rbx, rax
    rbx = t183;

    // 0x181568eb4: mov rax, qword ptr [rbp - 0x60]
    rax = v4420;

    // 0x181568eb8: adc eax, 0
    rax = t184;

    // 0x181568ebb: shl rax, 0x25
    rax = t185;

    // 0x181568ecc: add rbx, r15
    rbx = t186;

    // 0x181568ecf: add rbx, rax
    rbx = t187;

    // 0x181568ed2: sub rbx, rdi
    rbx = t188;

    // 0x181568ed5: mov r8, rdi
    r8 = v6443;

    // 0x181568ed8: mov r12, qword ptr [rbp - 0x18]
    r12 = v4868;

    // 0x181568edc: imul rbx, r12
    rbx = v6668;

    // 0x181568ef0: sub rax, rbx
    rax = t189;

    // 0x181568efd: add rdi, rax
    rdi = t190;

    // 0x181568f00: imul rdi, rsi
    rdi = v6711;

    // 0x181568f09: lea eax, [rdx + rsi]
    rax = t191;

    // 0x181568f11: and eax, ecx
    rax = t192;

    // 0x181568f17: setb cl
    rcx = t193;

    // 0x181568f1a: mov r10, qword ptr [rbp - 0x38]
    r10 = v5062;

    // 0x181568f1e: lea edx, [rcx + r10]
    rdx = t194;

    // 0x181568f22: mov rsi, rdx
    rsi = v6758;

    // 0x181568f25: shl rsi, 0x15
    rsi = t195;

    // 0x181568f29: or rax, rsi
    rax = t196;

    // 0x181568f34: sete sil
    rsi = t197;

    // 0x181568f38: and esi, ecx
    rsi = t198;

    // 0x181568f3a: mov r11, qword ptr [rbp - 0x30]
    r11 = v5125;

    // 0x181568f3e: add esi, r11d
    rsi = t199;

    // 0x181568f41: or edx, esi
    rdx = t200;

    // 0x181568f43: shl rsi, 0x2a
    rsi = t201;

    // 0x181568f51: and rax, r13
    rax = t202;

    // 0x181568f54: or rax, rsi
    rax = t203;

    // 0x181568f5d: sete dl
    rdx = t204;

    // 0x181568f60: and cl, dl
    rcx = t205;

    // 0x181568f62: xor cl, byte ptr [rbp - 8]
    rcx = t206;

    // 0x181568f65: movzx ecx, cl
    rcx = t207;

    // 0x181568f68: shl rcx, 0x3f
    rcx = t208;

    // 0x181568f6c: btr rax, 0x3f
    rax = t209;

    // 0x181568f75: sub rax, rsi
    rax = t210;

    // 0x181568f78: add rax, rcx
    rax = t211;

    // 0x181568f7b: imul rax, qword ptr [rbp - 0x10]
    rax = v6889;

    // 0x181568f84: sub r15, rdi
    r15 = t212;

    // 0x181568f87: add r15, rax
    r15 = t213;

    // 0x181568f8a: sub r15, rbx
    r15 = t214;

    // 0x181568f90: add r9, rbx
    r9 = t215;

    // 0x181568f93: add r9, rdi
    r9 = t216;

    // 0x181568f96: mov r13, qword ptr [rbp - 0x50]
    r13 = v3034;

    // 0x181568f9a: imul r15, r13
    r15 = v6925;

    // 0x181568f9e: add r9, r15
    r9 = t217;

    // 0x181568fd0: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2891;

    // 0x181569006: mov r9, rsi
    r9 = v6879;

    // 0x181569009: mov r15, rsi
    r15 = v6879;

    // 0x18156901b: mov r8, qword ptr [rbp - 0x28]
    r8 = v3382;

    // 0x18156901f: lea eax, [r8 + rdx]
    rax = t218;

    // 0x181569028: and eax, ecx
    rax = t219;

    // 0x18156902e: setb cl
    rcx = t220;

    // 0x181569031: lea edx, [rcx + r10]
    rdx = t221;

    // 0x181569035: mov rsi, rdx
    rsi = v7161;

    // 0x181569038: shl rsi, 0x15
    rsi = t222;

    // 0x18156903c: or rax, rsi
    rax = t223;

    // 0x181569047: sete sil
    rsi = t224;

    // 0x18156904b: and esi, ecx
    rsi = t225;

    // 0x18156904d: mov r10, r11
    r10 = v6800;

    // 0x181569050: add esi, r10d
    rsi = t226;

    // 0x181569053: or edx, esi
    rdx = t227;

    // 0x181569055: shl rsi, 0x2a
    rsi = t228;

    // 0x181569063: and rax, rdi
    rax = t229;

    // 0x181569066: or rax, rsi
    rax = t230;

    // 0x18156906f: sete dl
    rdx = t231;

    // 0x181569072: and cl, dl
    rcx = t232;

    // 0x181569074: mov rdi, qword ptr [rbp - 8]
    rdi = v5206;

    // 0x181569078: xor cl, dil
    rcx = t233;

    // 0x18156907b: movzx ecx, cl
    rcx = t234;

    // 0x18156907e: shl rcx, 0x3f
    rcx = t235;

    // 0x181569082: btr rax, 0x3f
    rax = t236;

    // 0x181569087: sub rax, r9
    rax = t237;

    // 0x18156908a: add rax, rcx
    rax = t238;

    // 0x1815690a4: mov r11, qword ptr [rbp - 0x130]
    r11 = v2792;

    // 0x1815690b1: mov r12, qword ptr [rbp - 0x10]
    r12 = v3675;

    // 0x1815690b5: imul rax, r12
    rax = v7292;

    // 0x1815690bd: add rax, r15
    rax = t239;

    // 0x1815690c0: imul rax, r13
    rax = v7346;

    // 0x1815690dc: mov r13, r14
    r13 = v6493;

    // 0x1815690df: mov r14, qword ptr [rbp - 0x40]
    r14 = v2805;

    // 0x1815690e3: mov rcx, r14
    rcx = v7382;

    // 0x1815690f9: imul r9, rbx
    r9 = v7404;

    // 0x1815690fd: mov rax, r15
    rax = v7118;

    // 0x18156910b: lea ebx, [r8 + rdx]
    rbx = t240;

    // 0x181569114: and ebx, ecx
    rbx = t241;

    // 0x181569120: setb cl
    rcx = t242;

    // 0x181569123: mov r8, qword ptr [rbp - 0x38]
    r8 = v5062;

    // 0x181569127: lea edx, [rcx + r8]
    rdx = t243;

    // 0x18156912b: mov rsi, rdx
    rsi = v7471;

    // 0x18156912e: shl rsi, 0x15
    rsi = t244;

    // 0x181569132: or rbx, rsi
    rbx = t245;

    // 0x18156913d: sete sil
    rsi = t246;

    // 0x181569141: and esi, ecx
    rsi = t247;

    // 0x181569143: add esi, r10d
    rsi = t248;

    // 0x181569146: or edx, esi
    rdx = t249;

    // 0x181569148: shl rsi, 0x2a
    rsi = t250;

    // 0x181569156: and rbx, r10
    rbx = t251;

    // 0x181569159: or rbx, rsi
    rbx = t252;

    // 0x181569162: sete dl
    rdx = t253;

    // 0x181569165: and cl, dl
    rcx = t254;

    // 0x181569167: xor cl, dil
    rcx = t255;

    // 0x18156916a: movzx ecx, cl
    rcx = t256;

    // 0x18156916d: shl rcx, 0x3f
    rcx = t257;

    // 0x181569171: btr rbx, 0x3f
    rbx = t258;

    // 0x18156917a: sub rbx, rdx
    rbx = t259;

    // 0x18156917d: add rbx, rcx
    rbx = t260;

    // 0x181569180: imul rbx, r12
    rbx = v7600;

    // 0x181569184: add rbx, rax
    rbx = t261;

    // 0x181569191: mov r12, r13
    r12 = v7380;

    // 0x181569197: mov rcx, r11
    rcx = v7311;

    // 0x1815691a0: mov r13, qword ptr [rbp - 0x160]
    r13 = v6185;

    // 0x1815691ba: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3034;

    // 0x1815691be: imul rax, rdx
    rax = v7661;

    // 0x1815691d2: imul rbx, rdx
    rbx = v7612;

    // 0x1815691e7: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5307;

    // 0x1815691fb: mov r9, qword ptr [rbp - 0x18]
    r9 = v4868;

    // 0x1815691ff: imul r9, rax
    r9 = v7737;

    // 0x181569223: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2891;

    // 0x181569227: imul r11, rdi
    r11 = v7778;

    // 0x181569230: mov r14, qword ptr [rbp - 0x28]
    r14 = v3382;

    // 0x181569234: lea ecx, [r14 + rsi]
    rcx = t262;

    // 0x181569238: and ecx, r15d
    rcx = t263;

    // 0x18156923f: setb dl
    rdx = t264;

    // 0x181569242: lea esi, [rdx + r8]
    rsi = t265;

    // 0x181569246: mov r15, rsi
    r15 = v7825;

    // 0x181569249: shl r15, 0x15
    r15 = t266;

    // 0x18156924d: or rcx, r15
    rcx = t267;

    // 0x181569259: sete r15b
    r15 = t268;

    // 0x18156925d: and r15d, edx
    r15 = t269;

    // 0x181569260: add r15d, dword ptr [rbp - 0x30]
    r15 = t270;

    // 0x181569264: or esi, r15d
    rsi = t271;

    // 0x181569267: shl r15, 0x2a
    r15 = t272;

    // 0x18156926b: and rcx, r10
    rcx = t273;

    // 0x18156926e: or rcx, r15
    rcx = t274;

    // 0x181569277: sete sil
    rsi = t275;

    // 0x18156927b: and dl, sil
    rdx = t276;

    // 0x18156927e: xor dl, byte ptr [rbp - 8]
    rdx = t277;

    // 0x181569281: movzx edx, dl
    rdx = t278;

    // 0x181569284: shl rdx, 0x3f
    rdx = t279;

    // 0x181569288: btr rcx, 0x3f
    rcx = t280;

    // 0x181569291: sub rcx, rsi
    rcx = t281;

    // 0x181569294: add rcx, rdx
    rcx = t282;

    // 0x181569297: imul rcx, qword ptr [rbp - 0x10]
    rcx = v7952;

    // 0x18156929c: add rcx, rax
    rcx = t283;

    // 0x1815692a3: sub rcx, r9
    rcx = t284;

    // 0x1815692a9: sub rcx, r11
    rcx = t285;

    // 0x1815692af: mov r10, qword ptr [rbp - 0x50]
    r10 = v3034;

    // 0x1815692b3: imul rcx, r10
    rcx = v7996;

    // 0x1815692b7: add rbx, rcx
    rbx = t286;

    // 0x1815692d7: imul rcx, rdi
    rcx = v8045;

    // 0x1815692db: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4278;

    // 0x1815692e2: sub rdx, rax
    rdx = t287;

    // 0x1815692e5: sub rdx, rcx
    rdx = t288;

    // 0x1815692e8: mov rsi, rdx
    rsi = v8067;

    // 0x1815692f5: add rdx, rsi
    rdx = t289;

    // 0x181569308: imul rdx, r10
    rdx = v8079;

    // 0x18156930c: mov r12, r10
    r12 = v8012;

    // 0x18156930f: add r11, rdx
    r11 = t290;

    // 0x181569317: lea r15d, [r14 + rcx]
    r15 = t291;

    // 0x181569320: and r15d, eax
    r15 = t292;

    // 0x181569328: setb al
    rax = t293;

    // 0x18156932b: mov rdx, r8
    rdx = v7468;

    // 0x18156932e: add edx, eax
    rdx = t294;

    // 0x181569330: mov rcx, rdx
    rcx = v8154;

    // 0x181569333: shl rcx, 0x15
    rcx = t295;

    // 0x181569337: or r15, rcx
    r15 = t296;

    // 0x181569342: sete cl
    rcx = t297;

    // 0x181569345: and ecx, eax
    rcx = t298;

    // 0x181569347: add ecx, dword ptr [rbp - 0x30]
    rcx = t299;

    // 0x18156934a: or edx, ecx
    rdx = t300;

    // 0x18156934c: shl rcx, 0x2a
    rcx = t301;

    // 0x18156935a: and r15, rsi
    r15 = t302;

    // 0x18156935d: or r15, rcx
    r15 = t303;

    // 0x181569366: sete cl
    rcx = t304;

    // 0x181569369: and al, cl
    rax = t305;

    // 0x18156936b: xor al, byte ptr [rbp - 8]
    rax = t306;

    // 0x18156936e: btr r15, 0x3f
    r15 = t307;

    // 0x181569377: sub r15, rcx
    r15 = t308;

    // 0x18156937a: movzx eax, al
    rax = t309;

    // 0x18156937d: shl rax, 0x3f
    rax = t310;

    // 0x181569381: add r15, rax
    r15 = t311;

    // 0x18156938e: mov r10, qword ptr [rbp - 0x128]
    r10 = v4911;

    // 0x181569395: mov rsi, r10
    rsi = v8299;

    // 0x181569398: xor rsi, rax
    rsi = v8297;

    // 0x18156939f: mov rcx, rsi
    rcx = v8310;

    // 0x1815693a6: mov rdx, rsi
    rdx = v8310;

    // 0x1815693b0: imul r15, qword ptr [rbp - 0x10]
    r15 = v8289;

    // 0x1815693b5: add r15, qword ptr [rbp - 0x60]
    r15 = t312;

    // 0x1815693ca: mov rsi, r10
    rsi = v8299;

    // 0x1815693cd: xor rsi, rax
    rsi = v8362;

    // 0x1815693d4: mov rcx, rsi
    rcx = v8373;

    // 0x1815693db: mov r13, rsi
    r13 = v8373;

    // 0x1815693ef: mov r8, r10
    r8 = v8299;

    // 0x1815693f2: xor r8, rdi
    r8 = v8402;

    // 0x1815693f9: mov rcx, r8
    rcx = v8413;

    // 0x181569400: mov r9, r8
    r9 = v8413;

    // 0x181569432: mov rsi, r10
    rsi = v8299;

    // 0x181569435: xor rsi, rax
    rsi = v8480;

    // 0x18156943c: mov rcx, rsi
    rcx = v8491;

    // 0x181569443: mov r8, rsi
    r8 = v8491;

    // 0x181569464: imul r15, r12
    r15 = v8343;

    // 0x181569491: xor r10, rdi
    r10 = v8595;

    // 0x181569498: mov rcx, r10
    rcx = v8604;

    // 0x18156949f: mov r9, r10
    r9 = v8604;

    // 0x1815694ee: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4601;

    // 0x1815694f5: xor rdi, rdx
    rdi = v8698;

    // 0x1815694fc: mov rcx, rdi
    rcx = v8709;

    // 0x181569503: mov r9, rdi
    r9 = v8709;

    // 0x18156952d: mov rax, r9
    rax = v8767;

    // 0x181569530: sub rax, rsi
    rax = v8789;

    // 0x18156954a: mov rdi, r14
    rdi = v7794;

    // 0x18156954d: xor rdi, rax
    rdi = t313;

    // 0x181569550: imul rdi, rax
    rdi = t314;

    // 0x181569554: mov rcx, rdi
    rcx = v8820;

    // 0x181569557: shr rcx, 0x3c
    rcx = t315;

    // 0x18156955b: mov r8, rdi
    r8 = v8820;

    // 0x18156955e: shr r8, 0x20
    r8 = t316;

    // 0x181569562: shr r8, cl
    r8 = t317;

    // 0x181569565: imul rdx, qword ptr [rbp - 0x18]
    rdx = v8801;

    // 0x18156956a: add rdx, rsi
    rdx = v8849;

    // 0x18156956d: xor r8, rdi
    r8 = t318;

    // 0x181569570: imul r8, rax
    r8 = t319;

    // 0x181569574: xor r8, qword ptr [rbp - 0xb0]
    r8 = t320;

    // 0x18156957b: mov rcx, r8
    rcx = v8872;

    // 0x181569585: mov rax, qword ptr [rbp - 0x48]
    rax = v2891;

    // 0x181569589: mov r13, qword ptr [rbp - 0x70]
    r13 = v2831;

    // 0x1815695a0: imul r8, rax
    r8 = v8905;

    // 0x1815695a4: mov r14, rax
    r14 = v8913;

    // 0x1815695ab: sub rcx, rdx
    rcx = t321;

    // 0x1815695ae: sub rcx, r8
    rcx = t322;

    // 0x1815695bb: add rax, rcx
    rax = t323;

    // 0x1815695be: mov r15, qword ptr [rbp - 0x138]
    r15 = v3818;

    // 0x1815695c5: imul rax, r15
    rax = t324;

    // 0x1815695c9: lea rsi, [r8 + rax]
    rsi = t325;

    // 0x1815695d7: sub rdi, rsi
    rdi = t326;

    // 0x1815695da: sub rdi, rdx
    rdi = t327;

    // 0x1815695e7: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3042;

    // 0x1815695ee: xor r11, r10
    r11 = v8984;

    // 0x1815695f5: mov rcx, r11
    rcx = v8995;

    // 0x1815695fc: mov r9, r11
    r9 = v8995;

    // 0x181569614: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4159;

    // 0x18156961b: imul rdi, r12
    rdi = v8976;

    // 0x181569625: sub r9, rax
    r9 = t328;

    // 0x181569628: sub r9, rdi
    r9 = t329;

    // 0x181569635: mov r11, qword ptr [rbp - 0x78]
    r11 = v2818;

    // 0x181569639: xor r11, r10
    r11 = v9080;

    // 0x181569640: mov rcx, r11
    rcx = v9091;

    // 0x181569647: mov rbx, r11
    rbx = v9091;

    // 0x18156965b: add rcx, r9
    rcx = t330;

    // 0x181569672: sub rbx, rax
    rbx = t331;

    // 0x181569675: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3849;

    // 0x18156967c: imul rcx, r8
    rcx = v9122;

    // 0x181569680: sub rbx, rdi
    rbx = t332;

    // 0x181569683: sub rbx, rcx
    rbx = t333;

    // 0x181569690: add rax, rbx
    rax = t334;

    // 0x18156969a: add rdx, rsi
    rdx = t335;

    // 0x18156969d: add rdx, rdi
    rdx = t336;

    // 0x1815696a0: add rdx, rcx
    rdx = t337;

    // 0x1815696ad: add rcx, rdx
    rcx = t338;

    // 0x1815696b0: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4101;

    // 0x1815696bb: add rcx, rax
    rcx = v9238;

    // 0x1815696cf: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4239;

    // 0x1815696d6: sub rdx, rax
    rdx = t339;

    // 0x1815696e3: add rcx, rdx
    rcx = t340;

    // 0x1815696f3: mov rax, r14
    rax = v8919;

    // 0x1815696f9: or rax, qword ptr [rbp - 8]
    rax = v9312;

    // 0x1815696fd: mov rdx, r8
    rdx = v9172;

    // 0x181569700: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4141;

    // 0x181569707: or r8, rdx
    r8 = t341;

    // 0x18156970a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4868;

    // 0x18156970e: or r8, rdi
    r8 = t342;

    // 0x181569711: or r8, rax
    r8 = t343;

    // 0x18156971b: imul rcx, r8
    rcx = t344;

    // 0x18156971f: add r9, rcx
    r9 = t345;

    // 0x181569729: mov r8, rdi
    r8 = v9337;

    // 0x18156972c: or r8, r15
    r8 = t346;

    // 0x18156972f: or r8, rax
    r8 = t347;

    // 0x181569732: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4252;

    // 0x181569739: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5032;

    // 0x18156973d: sub rdi, rcx
    rdi = v9403;

    // 0x181569740: mov rax, r8
    rax = v9396;

    // 0x181569743: mov r9, r8
    r9 = v9396;

    // 0x181569746: imul rax, rdi
    rax = t348;

    // 0x18156974a: mov r8, qword ptr [rbp - 0x80]
    r8 = v6393;

    // 0x18156974e: sub r8, rcx
    r8 = v9423;

    // 0x181569751: add rcx, rax
    rcx = v9419;

    // 0x181569754: sub r8, rax
    r8 = t349;

    // 0x181569757: sub rdi, rax
    rdi = t350;

    // 0x18156975a: imul r8, rdx
    r8 = v9441;

    // 0x18156975e: add rcx, r8
    rcx = t351;

    // 0x181569761: sub rdi, r8
    rdi = t352;

    // 0x181569768: add rdi, rcx
    rdi = v9461;

    // 0x181569777: mov r8, qword ptr [rbp - 0x60]
    r8 = v8683;

    // 0x18156977b: mov rcx, r8
    rcx = v9502;

    // 0x181569781: mov r12, r8
    r12 = v9502;

    // 0x18156978b: imul r9, qword ptr [rbp - 0x150]
    r9 = t353;

    // 0x18156979e: mov r14, r9
    r14 = v9544;

    // 0x1815697b0: add r14, rax
    r14 = v9557;

    // 0x1815697ba: mov r13, r11
    r13 = v9580;

    // 0x1815697c1: add r13, r14
    r13 = v9572;

    // 0x1815697f5: mov rbx, rax
    rbx = v9667;

    // 0x1815697fc: mov rax, r13
    rax = v9593;

    // 0x181569803: mov rdx, r13
    rdx = v9593;

    // 0x1815698c0: mov r11, r10
    r11 = v9610;

    // 0x181569909: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9667;

    // 0x1815699b1: btr rdx, 0x3f
    rdx = v10184;

    // 0x1815699b6: add rdx, rcx
    rdx = v10381;

    // 0x1815699b9: mov rcx, qword ptr [rbp - 0x148]
    rcx = v2998;

    // 0x1815699c0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9529;

    // 0x1815699c4: sub rcx, rsi
    rcx = t354;

    // 0x1815699c7: add rcx, rdx
    rcx = t355;

    // 0x1815699ca: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4377;

    // 0x1815699d1: sub rdx, rsi
    rdx = t356;

    // 0x1815699d4: add rsi, qword ptr [rbp - 0x170]
    rsi = t357;

    // 0x1815699db: imul rcx, qword ptr [rbp - 0xd0]
    rcx = v10403;

    // 0x1815699e3: sub rdx, rcx
    rdx = t358;

    // 0x1815699e6: add rsi, rcx
    rsi = t359;

    // 0x1815699f1: add rsi, rdx
    rsi = v10441;

    // 0x1815699f8: mov r12, qword ptr [rbp - 0x70]
    r12 = v2831;

    // 0x181569a05: mov r14, qword ptr [rbp - 0xf0]
    r14 = v4265;

    // 0x181569a0c: mov rdx, r14
    rdx = v10491;

    // 0x181569a0f: and rdx, 0xffffffffffffff00
    rdx = t360;

    // 0x181569a19: or rcx, rdx
    rcx = t361;

    // 0x181569a1c: mov rdx, r14
    rdx = v10491;

    // 0x181569a1f: sub rdx, rcx
    rdx = t362;

    // 0x181569a22: imul rdx, qword ptr [rbp - 0xe0]
    rdx = t363;

    // 0x181569a2a: add rdx, rcx
    rdx = t364;

    // 0x181569a3e: mov r10, qword ptr [rbp - 0x128]
    r10 = v4911;

    // 0x181569a48: add rdx, rdx
    rdx = v10548;

    // 0x181569a55: add rcx, r10
    rcx = v10563;

    // 0x181569a58: mov rsi, rcx
    rsi = v10565;

    // 0x181569a5b: sub rcx, rdx
    rcx = v10565;

    // 0x181569a5e: mov rdi, r10
    rdi = v10546;

    // 0x181569a71: mov rdx, r10
    rdx = v10546;

    // 0x181569acf: mov rdx, rcx
    rdx = v10713;

    // 0x181569af9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4868;

    // 0x181569afd: or rsi, qword ptr [rbp - 8]
    rsi = v10784;

    // 0x181569b01: mov r11, qword ptr [rbp - 0x78]
    r11 = v2818;

    // 0x181569b08: imul rsi, r11
    rsi = v10795;

    // 0x181569b19: sub rdi, rcx
    rdi = v10815;

    // 0x181569b1c: imul rdi, qword ptr [rbp - 0x40]
    rdi = v10817;

    // 0x181569b21: add rcx, rdi
    rcx = v10825;

    // 0x181569b47: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v9628;

    // 0x181569b50: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v9593;

    // 0x181569b5f: mov rbx, qword ptr [rbp - 0x138]
    rbx = v3818;

    // 0x181569b66: imul rdx, rbx
    rdx = t365;

    // 0x181569b6a: sub r11, rdx
    r11 = t366;

    // 0x181569b6d: mov rsi, r11
    rsi = v10914;

    // 0x181569b70: imul rsi, qword ptr [rbp - 0xc8]
    rsi = v10922;

    // 0x181569b78: lea r8, [rcx + rdx]
    r8 = t367;

    // 0x181569b7c: add r8, rsi
    r8 = t368;

    // 0x181569b85: mov r14, qword ptr [rbp - 0xa8]
    r14 = v9793;

    // 0x181569bc5: mov r13, r12
    r13 = v10472;

    // 0x181569bcc: mov r12, qword ptr [rbp - 0x140]
    r12 = v2673;

    // 0x181569bd3: mov r9, qword ptr [rbp - 0x28]
    r9 = v9252;

    // 0x181569bdb: mov r9, qword ptr [rbp - 0xc0]
    r9 = v9368;

    // 0x181569be7: mov r9, qword ptr [rbp - 0xe8]
    r9 = v9481;

    // 0x181569bf3: mov r9, qword ptr [rbp - 0x10]
    r9 = v10453;

    // 0x181569bff: mov r9, qword ptr [rbp - 0x178]
    r9 = v4211;

    // 0x181569c0e: mov r9, qword ptr [rbp - 0xf0]
    r9 = v10525;

    // 0x181569c1d: seta r9b
    r9 = t369;

    // 0x181569c21: btr rdi, 0x3f
    rdi = v11025;

    // 0x181569c29: sub rdi, rdx
    rdi = t370;

    // 0x181569c2c: xor r9b, al
    r9 = t371;

    // 0x181569c2f: xor r9b, byte ptr [rbp - 0x20]
    r9 = t371;

    // 0x181569c3b: add rdi, rax
    rdi = t372;

    // 0x181569c3e: sub rdi, rsi
    rdi = t373;

    // 0x181569c41: mov rax, r11
    rax = v10914;

    // 0x181569c44: sub rax, rsi
    rax = t374;

    // 0x181569c47: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3849;

    // 0x181569c4e: imul rdi, r14
    rdi = v11181;

    // 0x181569c52: add r8, rdi
    r8 = t375;

    // 0x181569c55: sub rax, rdi
    rax = t376;

    // 0x181569c58: mov r15, qword ptr [rbp - 0xd8]
    r15 = v4101;

    // 0x181569c63: add rax, r8
    rax = v11205;

    // 0x181569c70: mov r10, qword ptr [rbp - 0x180]
    r10 = v4304;

    // 0x181569c77: sub r10, rcx
    r10 = v11239;

    // 0x181569c7f: mov r9, qword ptr [rbp - 0x188]
    r9 = v4291;

    // 0x181569c86: sbb r9, rsi
    r9 = v11251;

    // 0x181569c91: mov rax, qword ptr [rbp - 0x48]
    rax = v2891;

    // 0x181569c95: mov r8, qword ptr [rbp - 0x50]
    r8 = v3034;

    // 0x181569cc6: mov rax, qword ptr [rbp - 0x190]
    rax = v3274;

    // 0x181569cd5: or edi, ebx
    rdi = t377;

    // 0x181569cd7: or eax, edi
    rax = t378;

    // 0x181569cd9: mov rdi, rax
    rdi = v11360;

    // 0x181569ce3: add r9, rdx
    r9 = v11370;

    // 0x181569ce6: add rax, rcx
    rax = v11237;

    // 0x181569cfc: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8551;

    // 0x181569d03: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8767;

    // 0x181569d1a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4868;

    // 0x181569d1e: imul rax, rdi
    rax = v11438;

    // 0x181569d32: mov r11, qword ptr [rbp - 0x40]
    r11 = v8913;

    // 0x181569d36: imul rcx, r11
    rcx = v11462;

    // 0x181569d3d: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8872;

    // 0x181569d44: sub rdx, rcx
    rdx = t379;

    // 0x181569d51: add rax, rdx
    rax = t380;

    // 0x181569d54: imul rax, rbx
    rax = t381;

    // 0x181569d58: add rax, rcx
    rax = t382;

    // 0x181569d65: sub rcx, rax
    rcx = t383;

    // 0x181569d68: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4159;

    // 0x181569d6f: imul rcx, r10
    rcx = v11518;

    // 0x181569d73: add rax, qword ptr [rbp - 0x158]
    rax = t384;

    // 0x181569d84: add rdx, rax
    rdx = t385;

    // 0x181569d87: add rdx, rcx
    rdx = t386;

    // 0x181569d9c: mov rcx, qword ptr [rbp - 8]
    rcx = v8738;

    // 0x181569dbc: lea rdx, [rsi + rcx]
    rdx = v11583;

    // 0x181569dc0: imul rdx, rdi
    rdx = v11585;

    // 0x181569dd4: imul rdi, r11
    rdi = v11601;

    // 0x181569de8: imul r8, rbx
    r8 = t387;

    // 0x181569dec: sub rsi, r8
    rsi = t388;

    // 0x181569def: add rcx, rsi
    rcx = t389;

    // 0x181569df2: imul rcx, r10
    rcx = v11643;

    // 0x181569df6: sub rsi, rcx
    rsi = t390;

    // 0x181569e03: add r9, rsi
    r9 = t391;

    // 0x181569e06: imul r9, r14
    r9 = v11665;

    // 0x181569e0a: sub rsi, r9
    rsi = t392;

    // 0x181569e17: add r10, rsi
    r10 = t393;

    // 0x181569e1e: add rax, qword ptr [rbp - 0x130]
    rax = v2792;

    // 0x181569e2b: add rax, r8
    rax = t394;

    // 0x181569e2e: add rax, rcx
    rax = t395;

    // 0x181569e31: add rax, r9
    rax = t396;

    // 0x181569e34: add rax, r10
    rax = v11739;

    // 0x181569e41: add rcx, rax
    rcx = t397;

    // 0x181569e44: add rcx, qword ptr [rbp - 0x28]
    rcx = t398;

    // 0x181569e4f: pop rbp
    rbp = v2057;

    // 0x1803cf366: mov rsp, r12
    rsp = v11049;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11064;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11077;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11090;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11103;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11116;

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
    rax = v11227;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803cf376: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t399;
    *(uint8_t*)0x7fff001fee4e = t400;
    *(uint8_t*)0x7fff001fee4d = t401;
    *(uint8_t*)0x7fff001fee4c = t402;
    *(uint8_t*)0x7fff001fee4b = t403;
    *(uint8_t*)0x7fff001fee4a = t404;
    *(uint8_t*)0x7fff001fee49 = t405;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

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
    *(uint8_t*)0x7fff001fee7f = t406;
    *(uint8_t*)0x7fff001fee7e = t407;
    *(uint8_t*)0x7fff001fee7d = t408;
    *(uint8_t*)0x7fff001fee7c = t409;
    *(uint8_t*)0x7fff001fee7b = t410;
    *(uint8_t*)0x7fff001fee7a = t411;
    *(uint8_t*)0x7fff001fee79 = t412;
    *(uint64_t*)0x7fff001fee78 = v2050;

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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t413;
    *(uint8_t*)0x7fff001fee26 = t414;
    *(uint8_t*)0x7fff001fee25 = t415;
    *(uint8_t*)0x7fff001fee24 = t416;
    *(uint8_t*)0x7fff001fee23 = t417;
    *(uint8_t*)0x7fff001fee22 = t418;
    *(uint8_t*)0x7fff001fee21 = t419;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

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
    *(uint8_t*)0x7fff001feebf = t420;
    *(uint8_t*)0x7fff001feebe = t421;
    *(uint8_t*)0x7fff001feebd = t422;
    *(uint8_t*)0x7fff001feebc = t423;
    *(uint8_t*)0x7fff001feebb = t424;
    *(uint8_t*)0x7fff001feeba = t425;
    *(uint8_t*)0x7fff001feeb9 = t426;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t427;
    *(uint8_t*)0x7fff001feec6 = t428;
    *(uint8_t*)0x7fff001feec5 = t429;
    *(uint8_t*)0x7fff001feec4 = t430;
    *(uint8_t*)0x7fff001feec3 = t431;
    *(uint8_t*)0x7fff001feec2 = t432;
    *(uint8_t*)0x7fff001feec1 = t433;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t434;
    *(uint8_t*)0x7fff001feee6 = t435;
    *(uint8_t*)0x7fff001feee5 = t436;
    *(uint8_t*)0x7fff001feee4 = t437;
    *(uint8_t*)0x7fff001feee3 = t438;
    *(uint8_t*)0x7fff001feee2 = t439;
    *(uint8_t*)0x7fff001feee1 = t440;
    *(uint64_t*)0x7fff001feee0 = v2055;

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
    *(uint8_t*)0x7fff001feeff = t441;
    *(uint8_t*)0x7fff001feefe = t442;
    *(uint8_t*)0x7fff001feefd = t443;
    *(uint8_t*)0x7fff001feefc = t444;
    *(uint8_t*)0x7fff001feefb = t445;
    *(uint8_t*)0x7fff001feefa = t446;
    *(uint8_t*)0x7fff001feef9 = t447;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t448;
    *(uint8_t*)0x7fff001fef0e = t449;
    *(uint8_t*)0x7fff001fef0d = t450;
    *(uint8_t*)0x7fff001fef0c = t451;
    *(uint8_t*)0x7fff001fef0b = t452;
    *(uint8_t*)0x7fff001fef0a = t453;
    *(uint8_t*)0x7fff001fef09 = t454;
    *(uint64_t*)0x7fff001fef08 = v2051;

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
    *(uint8_t*)0x7fff001fef37 = t455;
    *(uint8_t*)0x7fff001fef36 = t456;
    *(uint8_t*)0x7fff001fef35 = t457;
    *(uint8_t*)0x7fff001fef34 = t458;
    *(uint8_t*)0x7fff001fef33 = t459;
    *(uint8_t*)0x7fff001fef32 = t460;
    *(uint8_t*)0x7fff001fef31 = t461;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t462;
    *(uint8_t*)0x7fff001fef66 = t463;
    *(uint8_t*)0x7fff001fef65 = t464;
    *(uint8_t*)0x7fff001fef64 = t465;
    *(uint8_t*)0x7fff001fef63 = t466;
    *(uint8_t*)0x7fff001fef62 = t467;
    *(uint8_t*)0x7fff001fef61 = t468;
    *(uint64_t*)0x7fff001fef60 = v2058;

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
    *(uint8_t*)0x7fff001fef7f = t469;
    *(uint8_t*)0x7fff001fef7e = t470;
    *(uint8_t*)0x7fff001fef7d = t471;
    *(uint8_t*)0x7fff001fef7c = t472;
    *(uint8_t*)0x7fff001fef7b = t473;
    *(uint8_t*)0x7fff001fef7a = t474;
    *(uint8_t*)0x7fff001fef79 = t475;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t476;
    *(uint8_t*)0x7fff001fefbe = t477;
    *(uint8_t*)0x7fff001fefbd = t478;
    *(uint8_t*)0x7fff001fefbc = t479;
    *(uint8_t*)0x7fff001fefbb = t480;
    *(uint8_t*)0x7fff001fefba = t481;
    *(uint8_t*)0x7fff001fefb9 = t482;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803a0d9b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180151d57: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180151d68: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18156828a: push rbp
    *(uint8_t*)0x7fff001fee37 = t476;
    *(uint8_t*)0x7fff001fee36 = t477;
    *(uint8_t*)0x7fff001fee35 = t478;
    *(uint8_t*)0x7fff001fee34 = t479;
    *(uint8_t*)0x7fff001fee33 = t480;
    *(uint8_t*)0x7fff001fee32 = t481;
    *(uint8_t*)0x7fff001fee31 = t482;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18156829a: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint64_t*)0x7fff001fed00 = v2792;

    // 0x1815682a9: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x1815682b5: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x1815682c4: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x1815682e5: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x5232738c08fc6821;

    // 0x1815682f9: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x5232738c08fc6822;

    // 0x181568321: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2891;

    // 0x181568328: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2938;

    // 0x181568336: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0xf9;
    *(uint8_t*)0x7fff001fedc6 = 0x6b;
    *(uint8_t*)0x7fff001fedc5 = 0x45;
    *(uint8_t*)0x7fff001fedc4 = 0x84;
    *(uint8_t*)0x7fff001fedc3 = 0xea;
    *(uint8_t*)0x7fff001fedc2 = 0x5e;
    *(uint8_t*)0x7fff001fedc1 = 0x94;
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x181568340: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2977;

    // 0x181568351: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x56;
    *(uint8_t*)0x7fff001fecee = 0x4c;
    *(uint8_t*)0x7fff001feced = 0xad;
    *(uint8_t*)0x7fff001fecec = 0x3a;
    *(uint8_t*)0x7fff001feceb = 0x3b;
    *(uint8_t*)0x7fff001fecea = 0x9d;
    *(uint8_t*)0x7fff001fece9 = 0x33;
    *(uint64_t*)0x7fff001fece8 = v2998;

    // 0x181568365: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x2664384a86d1b21a;

    // 0x1815683d9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815683e1: mov dword ptr [rbp - 0x104], edx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint32_t*)0x7fff001fed2c = 0x1;

    // 0x1815683f1: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v3042;

    // 0x18156841d: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3127;

    // 0x181568430: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181568439: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3274;

    // 0x181568480: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181568487: mov dword ptr [rbp - 0x100], esi
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = 0x1;
    *(uint32_t*)0x7fff001fed30 = 0x1;

    // 0x18156850f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t483;
    *(uint8_t*)0x7fff001fee0e = t484;
    *(uint8_t*)0x7fff001fee0d = t485;
    *(uint8_t*)0x7fff001fee0c = t486;
    *(uint8_t*)0x7fff001fee0b = t487;
    *(uint8_t*)0x7fff001fee0a = t488;
    *(uint8_t*)0x7fff001fee09 = t489;
    *(uint64_t*)0x7fff001fee08 = v3382;

    // 0x181568538: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t490;
    *(uint8_t*)0x7fff001fed86 = t491;
    *(uint8_t*)0x7fff001fed85 = t492;
    *(uint8_t*)0x7fff001fed84 = t493;
    *(uint8_t*)0x7fff001fed83 = t494;
    *(uint8_t*)0x7fff001fed82 = t495;
    *(uint8_t*)0x7fff001fed81 = t496;
    *(uint64_t*)0x7fff001fed80 = v3495;

    // 0x181568593: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3675;

    // 0x1815685fe: and eax, r13d
    *(bytes<0>*)<sym> = t497;

    // 0x181568604: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t498;
    *(uint8_t*)0x7fff001fecfe = t499;
    *(uint8_t*)0x7fff001fecfd = t500;
    *(uint8_t*)0x7fff001fecfc = t501;
    *(uint8_t*)0x7fff001fecfb = t502;
    *(uint8_t*)0x7fff001fecfa = t503;
    *(uint8_t*)0x7fff001fecf9 = t504;
    *(uint64_t*)0x7fff001fecf8 = v3818;

    // 0x181568618: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3849;

    // 0x18156861f: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3034;

    // 0x181568635: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xde61862c8614f687;

    // 0x18156863d: mov dword ptr [rbp - 0xfc], eax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x181568675: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v3878;

    // 0x181568688: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa4a8a3babbd6cf7e;

    // 0x18156868e: mov dword ptr [rbp - 0xf8], eax
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x1815686ca: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x66835ccdb286e8e;

    // 0x1815686d5: mov dword ptr [rbp - 0xf4], ecx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x1815686df: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4101;

    // 0x1815686f9: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t505;
    *(uint8_t*)0x7fff001fed56 = t506;
    *(uint8_t*)0x7fff001fed55 = t507;
    *(uint8_t*)0x7fff001fed54 = t508;
    *(uint8_t*)0x7fff001fed53 = t502;
    *(uint8_t*)0x7fff001fed52 = t503;
    *(uint8_t*)0x7fff001fed51 = t504;
    *(uint64_t*)0x7fff001fed50 = v4141;

    // 0x181568704: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4159;

    // 0x18156873e: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t509;
    *(uint8_t*)0x7fff001fecbe = t510;
    *(uint8_t*)0x7fff001fecbd = t511;
    *(uint8_t*)0x7fff001fecbc = t512;
    *(uint8_t*)0x7fff001fecbb = t513;
    *(uint8_t*)0x7fff001fecba = t514;
    *(uint8_t*)0x7fff001fecb9 = t515;
    *(uint64_t*)0x7fff001fecb8 = v4211;

    // 0x181568748: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x2;
    *(uint8_t*)0x7fff001fecde = 0xc8;
    *(uint8_t*)0x7fff001fecdd = 0x70;
    *(uint8_t*)0x7fff001fecdc = 0x1f;
    *(uint8_t*)0x7fff001fecdb = 0x76;
    *(uint8_t*)0x7fff001fecda = 0x14;
    *(uint8_t*)0x7fff001fecd9 = 0x16;
    *(uint64_t*)0x7fff001fecd8 = v4226;

    // 0x181568753: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t516;
    *(uint8_t*)0x7fff001fed96 = t517;
    *(uint8_t*)0x7fff001fed95 = t518;
    *(uint8_t*)0x7fff001fed94 = t519;
    *(uint8_t*)0x7fff001fed93 = t520;
    *(uint8_t*)0x7fff001fed92 = t521;
    *(uint8_t*)0x7fff001fed91 = t522;
    *(uint64_t*)0x7fff001fed90 = v4239;

    // 0x18156875e: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t523;
    *(uint8_t*)0x7fff001fed4e = t524;
    *(uint8_t*)0x7fff001fed4d = t525;
    *(uint8_t*)0x7fff001fed4c = t526;
    *(uint8_t*)0x7fff001fed4b = t527;
    *(uint8_t*)0x7fff001fed4a = t528;
    *(uint8_t*)0x7fff001fed49 = t529;
    *(uint64_t*)0x7fff001fed48 = v4252;

    // 0x18156876c: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t530;
    *(uint8_t*)0x7fff001fed46 = t531;
    *(uint8_t*)0x7fff001fed45 = t532;
    *(uint8_t*)0x7fff001fed44 = t533;
    *(uint8_t*)0x7fff001fed43 = t534;
    *(uint8_t*)0x7fff001fed42 = t535;
    *(uint8_t*)0x7fff001fed41 = t536;
    *(uint64_t*)0x7fff001fed40 = v4265;

    // 0x18156877a: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t537;
    *(uint8_t*)0x7fff001fedae = t538;
    *(uint8_t*)0x7fff001fedad = t539;
    *(uint8_t*)0x7fff001fedac = t540;
    *(uint8_t*)0x7fff001fedab = t541;
    *(uint8_t*)0x7fff001fedaa = t542;
    *(uint8_t*)0x7fff001feda9 = t543;
    *(uint64_t*)0x7fff001feda8 = v4278;

    // 0x181568788: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4291;

    // 0x181568796: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4304;

    // 0x1815687c5: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0xa9;
    *(uint8_t*)0x7fff001fecc6 = 0xb3;
    *(uint8_t*)0x7fff001fecc5 = 0x52;
    *(uint8_t*)0x7fff001fecc4 = 0xc5;
    *(uint8_t*)0x7fff001fecc3 = 0xc4;
    *(uint8_t*)0x7fff001fecc2 = 0x62;
    *(uint8_t*)0x7fff001fecc1 = 0xcc;
    *(uint64_t*)0x7fff001fecc0 = v4327;

    // 0x1815687e6: movdqu xmmword ptr [rax + rsi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x1815687ee: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t544;
    *(uint8_t*)0x7fff001fece6 = t545;
    *(uint8_t*)0x7fff001fece5 = t546;
    *(uint8_t*)0x7fff001fece4 = t547;
    *(uint8_t*)0x7fff001fece3 = t548;
    *(uint8_t*)0x7fff001fece2 = t549;
    *(uint8_t*)0x7fff001fece1 = t550;
    *(uint64_t*)0x7fff001fece0 = v4377;

    // 0x18156881a: cmp rax, r12
    *(bytes<0>*)<sym> = t551;

    // 0x18156881d: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = t552;
    *(uint8_t*)0x7fff001fecce = t553;
    *(uint8_t*)0x7fff001feccd = t554;
    *(uint8_t*)0x7fff001feccc = t555;
    *(uint8_t*)0x7fff001feccb = t556;
    *(uint8_t*)0x7fff001fecca = t557;
    *(uint8_t*)0x7fff001fecc9 = t558;
    *(uint64_t*)0x7fff001fecc8 = v4402;

    // 0x181568824: mov ecx, r14d
    *(bytes<0>*)<sym> = t559;

    // 0x181568827: adc ecx, 0
    *(bytes<0>*)<sym> = t560;

    // 0x18156884b: cmp rdx, rax
    *(bytes<0>*)<sym> = t561;

    // 0x18156884e: mov eax, r14d
    *(bytes<0>*)<sym> = t559;

    // 0x181568851: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t562;
    *(uint8_t*)0x7fff001fedd6 = t563;
    *(uint8_t*)0x7fff001fedd5 = t564;
    *(uint8_t*)0x7fff001fedd4 = t565;
    *(uint8_t*)0x7fff001fedd3 = t566;
    *(uint8_t*)0x7fff001fedd2 = t567;
    *(uint8_t*)0x7fff001fedd1 = t568;
    *(uint64_t*)0x7fff001fedd0 = v4420;

    // 0x181568855: adc eax, 0
    *(bytes<0>*)<sym> = t569;

    // 0x1815688e0: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v4601;

    // 0x18156890c: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x17;
    *(uint8_t*)0x7fff001feda6 = 0x18;
    *(uint8_t*)0x7fff001feda5 = 0x3e;
    *(uint8_t*)0x7fff001feda4 = 0x85;
    *(uint64_t*)0x7fff001feda0 = v4657;

    // 0x181568969: cmp r11, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18156899a: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4911;

    // 0x1815689b5: cmp rax, r12
    *(bytes<0>*)<sym> = t570;

    // 0x1815689b8: mov ecx, r14d
    *(bytes<0>*)<sym> = t559;

    // 0x1815689bb: adc ecx, 0
    *(bytes<0>*)<sym> = t571;

    // 0x1815689d5: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4868;

    // 0x1815689f3: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5032;

    // 0x1815689fc: lea eax, [r10 + rdx]
    *(bytes<0>*)<sym> = t572;

    // 0x181568a05: and eax, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x181568a0e: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t574;
    *(uint8_t*)0x7fff001fedfe = t575;
    *(uint8_t*)0x7fff001fedfd = t576;
    *(uint8_t*)0x7fff001fedfc = t577;
    *(uint8_t*)0x7fff001fedfb = t578;
    *(uint8_t*)0x7fff001fedfa = t579;
    *(uint8_t*)0x7fff001fedf9 = t580;
    *(uint64_t*)0x7fff001fedf8 = v5062;

    // 0x181568a14: cmp eax, edx
    *(bytes<0>*)<sym> = t581;

    // 0x181568a19: lea edx, [rcx + rsi]
    *(bytes<0>*)<sym> = t582;

    // 0x181568a32: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t583;

    // 0x181568a3c: and esi, ecx
    *(bytes<0>*)<sym> = t584;

    // 0x181568a3e: add esi, r8d
    *(bytes<0>*)<sym> = t585;

    // 0x181568a44: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t586;
    *(uint8_t*)0x7fff001fee06 = t587;
    *(uint8_t*)0x7fff001fee05 = t588;
    *(uint8_t*)0x7fff001fee04 = t589;
    *(uint8_t*)0x7fff001fee03 = t590;
    *(uint8_t*)0x7fff001fee02 = t591;
    *(uint8_t*)0x7fff001fee01 = t592;
    *(uint64_t*)0x7fff001fee00 = v5125;

    // 0x181568a48: or edx, esi
    *(bytes<0>*)<sym> = t593;

    // 0x181568a65: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t594;
    *(uint8_t*)0x7fff001fee2e = t595;
    *(uint8_t*)0x7fff001fee2d = t596;
    *(uint8_t*)0x7fff001fee2c = t597;
    *(uint8_t*)0x7fff001fee2b = t598;
    *(uint8_t*)0x7fff001fee2a = t599;
    *(uint8_t*)0x7fff001fee29 = t600;
    *(uint64_t*)0x7fff001fee28 = v5206;

    // 0x181568a69: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t601;

    // 0x181568a77: movzx ecx, cl
    *(bytes<0>*)<sym> = t602;
    *(bytes<0>*)<sym> = t603;

    // 0x181568a95: mov dword ptr [rax + r9], ecx
    *(uint8_t*)0xaf = 0x0;
    *(uint8_t*)0xae = 0x0;
    *(uint8_t*)0xad = 0x0;
    *(uint8_t*)0xac = 0x0;
    *(uint32_t*)0xac = 0x0;

    // 0x181568ab4: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0xff;
    *(uint8_t*)0x7fff001fee16 = 0xff;
    *(uint8_t*)0x7fff001fee15 = 0xff;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint64_t*)0x7fff001fee10 = v5307;

    // 0x181568aed: cmp r15, r14
    *(bytes<0>*)<sym> = t604;

    // 0x181568af0: adc esi, 0
    *(bytes<0>*)<sym> = t605;

    // 0x181568b0f: lea edx, [r10 + rsi]
    *(bytes<0>*)<sym> = t606;

    // 0x181568b19: and edx, r10d
    *(bytes<0>*)<sym> = t607;

    // 0x181568b1f: cmp edx, esi
    *(bytes<0>*)<sym> = t608;

    // 0x181568b29: lea esi, [r14 + r10]
    *(bytes<0>*)<sym> = t609;

    // 0x181568b3a: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t610;

    // 0x181568b44: and r12d, r14d
    *(bytes<0>*)<sym> = t611;

    // 0x181568b47: add r12d, r13d
    *(bytes<0>*)<sym> = t612;

    // 0x181568b4a: or esi, r12d
    *(bytes<0>*)<sym> = t613;

    // 0x181568b61: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t614;

    // 0x181568b72: movzx esi, r14b
    *(bytes<0>*)<sym> = t615;
    *(bytes<0>*)<sym> = t616;

    // 0x181568c01: cmp r14, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x181568c25: cmp rbx, r14
    *(bytes<0>*)<sym> = 0xffffffbb53c1e78c;

    // 0x181568c2e: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x2205830108;

    // 0x181568c8d: lea edx, [r9 + 0x60]
    *(bytes<0>*)<sym> = t617;

    // 0x181568c96: and edx, esi
    *(bytes<0>*)<sym> = t618;

    // 0x181568c9b: cmp edx, 0x60
    *(bytes<0>*)<sym> = t619;

    // 0x181568ca2: lea esi, [r14 + r10]
    *(bytes<0>*)<sym> = t620;

    // 0x181568cb3: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t621;

    // 0x181568cbd: and r11d, r14d
    *(bytes<0>*)<sym> = t622;

    // 0x181568cc4: add r11d, r8d
    *(bytes<0>*)<sym> = t623;

    // 0x181568cc7: or esi, r11d
    *(bytes<0>*)<sym> = t624;

    // 0x181568cde: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t625;

    // 0x181568cf7: movzx esi, r14b
    *(bytes<0>*)<sym> = t626;
    *(bytes<0>*)<sym> = t627;

    // 0x181568d27: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0xd7 = t628;
    *(uint8_t*)0xd6 = t629;
    *(uint8_t*)0xd5 = t630;
    *(uint8_t*)0xd4 = t631;
    *(uint8_t*)0xd3 = t632;
    *(uint8_t*)0xd2 = t633;
    *(uint8_t*)0xd1 = t634;
    *(uint64_t*)0xd0 = v6125;

    // 0x181568d65: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0xb7;
    *(uint8_t*)0x7fff001fecd6 = 0x30;
    *(uint8_t*)0x7fff001fecd5 = 0x42;
    *(uint8_t*)0x7fff001fecd4 = 0xe4;
    *(uint8_t*)0x7fff001fecd3 = 0x67;
    *(uint8_t*)0x7fff001fecd2 = 0x67;
    *(uint8_t*)0x7fff001fecd1 = 0x7b;
    *(uint64_t*)0x7fff001fecd0 = v6185;

    // 0x181568d89: lea r14d, [r9 + r11]
    *(bytes<0>*)<sym> = t635;

    // 0x181568d92: and r14d, eax
    *(bytes<0>*)<sym> = t636;

    // 0x181568d97: cmp r14d, r11d
    *(bytes<0>*)<sym> = t637;

    // 0x181568da1: add ecx, eax
    *(bytes<0>*)<sym> = t638;

    // 0x181568db0: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t639;

    // 0x181568dba: and r11d, eax
    *(bytes<0>*)<sym> = t640;

    // 0x181568dbd: add r11d, r8d
    *(bytes<0>*)<sym> = t641;

    // 0x181568dc0: or ecx, r11d
    *(bytes<0>*)<sym> = t642;

    // 0x181568dd7: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t643;

    // 0x181568de5: movzx eax, al
    *(bytes<0>*)<sym> = t644;
    *(bytes<0>*)<sym> = t645;

    // 0x181568df4: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t646;
    *(uint8_t*)0x7fff001fedb6 = t647;
    *(uint8_t*)0x7fff001fedb5 = t648;
    *(uint8_t*)0x7fff001fedb4 = t649;
    *(uint8_t*)0x7fff001fedb3 = t650;
    *(uint8_t*)0x7fff001fedb2 = t651;
    *(uint8_t*)0x7fff001fedb1 = t652;
    *(uint64_t*)0x7fff001fedb0 = v6393;

    // 0x181568e84: mov qword ptr [rax + r15], rcx
    *(uint8_t*)0xcf = 0x0;
    *(uint8_t*)0xce = 0x0;
    *(uint8_t*)0xcd = 0x0;
    *(uint8_t*)0xcc = 0x0;
    *(uint8_t*)0xcb = 0x0;
    *(uint8_t*)0xca = 0x0;
    *(uint8_t*)0xc9 = 0x0;
    *(uint64_t*)0xc8 = v6573;

    // 0x181568ead: cmp rbx, qword ptr [rbp - 0x168]
    *(bytes<0>*)<sym> = t653;

    // 0x181568eb8: adc eax, 0
    *(bytes<0>*)<sym> = t654;

    // 0x181568f09: lea eax, [rdx + rsi]
    *(bytes<0>*)<sym> = t655;

    // 0x181568f11: and eax, ecx
    *(bytes<0>*)<sym> = t656;

    // 0x181568f15: cmp eax, esi
    *(bytes<0>*)<sym> = t657;

    // 0x181568f1e: lea edx, [rcx + r10]
    *(bytes<0>*)<sym> = t658;

    // 0x181568f2e: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t659;

    // 0x181568f38: and esi, ecx
    *(bytes<0>*)<sym> = t660;

    // 0x181568f3e: add esi, r11d
    *(bytes<0>*)<sym> = t661;

    // 0x181568f41: or edx, esi
    *(bytes<0>*)<sym> = t662;

    // 0x181568f57: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t663;

    // 0x181568f65: movzx ecx, cl
    *(bytes<0>*)<sym> = t664;
    *(bytes<0>*)<sym> = t665;

    // 0x181569002: mov dword ptr [rcx + r9], eax
    *(uint8_t*)0xe7 = 0x10;
    *(uint8_t*)0xe6 = 0x0;
    *(uint8_t*)0xe5 = 0x11;
    *(uint8_t*)0xe4 = 0x0;
    *(uint32_t*)0xe4 = 0x10001100;

    // 0x18156901f: lea eax, [r8 + rdx]
    *(bytes<0>*)<sym> = t666;

    // 0x181569028: and eax, ecx
    *(bytes<0>*)<sym> = t667;

    // 0x18156902c: cmp eax, edx
    *(bytes<0>*)<sym> = t668;

    // 0x181569031: lea edx, [rcx + r10]
    *(bytes<0>*)<sym> = t669;

    // 0x181569041: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t670;

    // 0x18156904b: and esi, ecx
    *(bytes<0>*)<sym> = t671;

    // 0x181569050: add esi, r10d
    *(bytes<0>*)<sym> = t672;

    // 0x181569053: or edx, esi
    *(bytes<0>*)<sym> = t673;

    // 0x181569069: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t674;

    // 0x18156907b: movzx ecx, cl
    *(bytes<0>*)<sym> = t675;
    *(bytes<0>*)<sym> = t676;

    // 0x1815690b9: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v7118;

    // 0x1815690cb: mov qword ptr [rax + rsi], rdx
    *(uint8_t*)0x277 = 0x0;
    *(uint8_t*)0x276 = 0x0;
    *(uint8_t*)0x275 = 0x0;
    *(uint8_t*)0x274 = 0x1;
    *(uint8_t*)0x273 = 0x80;
    *(uint8_t*)0x272 = 0x21;
    *(uint8_t*)0x271 = 0xb0;
    *(uint64_t*)0x270 = v7321;

    // 0x18156910b: lea ebx, [r8 + rdx]
    *(bytes<0>*)<sym> = t677;

    // 0x181569114: and ebx, ecx
    *(bytes<0>*)<sym> = t678;

    // 0x18156911e: cmp ebx, edx
    *(bytes<0>*)<sym> = t679;

    // 0x181569127: lea edx, [rcx + r8]
    *(bytes<0>*)<sym> = t680;

    // 0x181569137: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t681;

    // 0x181569141: and esi, ecx
    *(bytes<0>*)<sym> = t682;

    // 0x181569143: add esi, r10d
    *(bytes<0>*)<sym> = t683;

    // 0x181569146: or edx, esi
    *(bytes<0>*)<sym> = t684;

    // 0x18156915c: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t685;

    // 0x18156916a: movzx ecx, cl
    *(bytes<0>*)<sym> = t686;
    *(bytes<0>*)<sym> = t687;

    // 0x1815691d6: mov qword ptr [rbx + r9], rcx
    *(uint8_t*)0x25f = 0x0;
    *(uint8_t*)0x25e = 0x0;
    *(uint8_t*)0x25d = 0x0;
    *(uint8_t*)0x25c = 0x1;
    *(uint8_t*)0x25b = 0x80;
    *(uint8_t*)0x25a = 0x21;
    *(uint8_t*)0x259 = 0xb0;
    *(uint64_t*)0x258 = v7693;

    // 0x181569234: lea ecx, [r14 + rsi]
    *(bytes<0>*)<sym> = t688;

    // 0x181569238: and ecx, r15d
    *(bytes<0>*)<sym> = t689;

    // 0x18156923d: cmp ecx, esi
    *(bytes<0>*)<sym> = t690;

    // 0x181569242: lea esi, [rdx + r8]
    *(bytes<0>*)<sym> = t691;

    // 0x181569253: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t692;

    // 0x18156925d: and r15d, edx
    *(bytes<0>*)<sym> = t693;

    // 0x181569260: add r15d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t694;

    // 0x181569264: or esi, r15d
    *(bytes<0>*)<sym> = t695;

    // 0x181569271: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t696;

    // 0x181569281: movzx edx, dl
    *(bytes<0>*)<sym> = t697;
    *(bytes<0>*)<sym> = t698;

    // 0x181569317: lea r15d, [r14 + rcx]
    *(bytes<0>*)<sym> = t699;

    // 0x181569320: and r15d, eax
    *(bytes<0>*)<sym> = t700;

    // 0x181569325: cmp r15d, ecx
    *(bytes<0>*)<sym> = t701;

    // 0x18156932e: add edx, eax
    *(bytes<0>*)<sym> = t702;

    // 0x18156933c: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t703;

    // 0x181569345: and ecx, eax
    *(bytes<0>*)<sym> = t704;

    // 0x181569347: add ecx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t705;

    // 0x18156934a: or edx, ecx
    *(bytes<0>*)<sym> = t706;

    // 0x181569360: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t707;

    // 0x18156937a: movzx eax, al
    *(bytes<0>*)<sym> = t708;
    *(bytes<0>*)<sym> = t709;

    // 0x18156946b: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x33;
    *(uint8_t*)0x7fff001fedae = 0x3e;
    *(uint8_t*)0x7fff001fedad = 0xe1;
    *(uint8_t*)0x7fff001fedac = 0x50;
    *(uint8_t*)0x7fff001fedab = 0x14;
    *(uint8_t*)0x7fff001fedaa = 0x28;
    *(uint8_t*)0x7fff001feda9 = 0x4a;
    *(uint64_t*)0x7fff001feda8 = v8551;

    // 0x1815694b3: mov qword ptr [rcx + rbx], r11
    *(uint8_t*)0x287 = t710;
    *(uint8_t*)0x286 = t711;
    *(uint8_t*)0x285 = t712;
    *(uint8_t*)0x284 = t713;
    *(uint8_t*)0x283 = t714;
    *(uint8_t*)0x282 = t715;
    *(uint8_t*)0x281 = t716;
    *(uint64_t*)0x280 = v8111;

    // 0x1815694ce: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x92b25a2945056f65;

    // 0x1815694dc: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8683;

    // 0x181569510: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8738;

    // 0x181569522: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x40;
    *(uint8_t*)0x7fff001fed9e = 0xba;
    *(uint8_t*)0x7fff001fed9d = 0xca;
    *(uint8_t*)0x7fff001fed9c = 0x73;
    *(uint8_t*)0x7fff001fed9b = 0x81;
    *(uint8_t*)0x7fff001fed9a = 0x73;
    *(uint8_t*)0x7fff001fed99 = 0x41;
    *(uint64_t*)0x7fff001fed98 = v8767;

    // 0x18156957e: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t717;
    *(uint8_t*)0x7fff001fed86 = t718;
    *(uint8_t*)0x7fff001fed85 = t719;
    *(uint8_t*)0x7fff001fed84 = t720;
    *(uint8_t*)0x7fff001fed83 = t721;
    *(uint8_t*)0x7fff001fed82 = t722;
    *(uint8_t*)0x7fff001fed81 = t723;
    *(uint64_t*)0x7fff001fed80 = v8872;

    // 0x1815695a7: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8913;

    // 0x1815696be: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t724;
    *(uint8_t*)0x7fff001fee0e = t725;
    *(uint8_t*)0x7fff001fee0d = t726;
    *(uint8_t*)0x7fff001fee0c = t727;
    *(uint8_t*)0x7fff001fee0b = t728;
    *(uint8_t*)0x7fff001fee0a = t729;
    *(uint8_t*)0x7fff001fee09 = t730;
    *(uint64_t*)0x7fff001fee08 = v9252;

    // 0x181569714: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t731;
    *(uint8_t*)0x7fff001fed56 = t732;
    *(uint8_t*)0x7fff001fed55 = t733;
    *(uint8_t*)0x7fff001fed54 = t734;
    *(uint8_t*)0x7fff001fed53 = t735;
    *(uint8_t*)0x7fff001fed52 = t736;
    *(uint8_t*)0x7fff001fed51 = t737;
    *(uint64_t*)0x7fff001fed50 = v9346;

    // 0x181569722: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t738;
    *(uint8_t*)0x7fff001fed76 = t739;
    *(uint8_t*)0x7fff001fed75 = t740;
    *(uint8_t*)0x7fff001fed74 = t741;
    *(uint8_t*)0x7fff001fed73 = t742;
    *(uint8_t*)0x7fff001fed72 = t743;
    *(uint8_t*)0x7fff001fed71 = t744;
    *(uint64_t*)0x7fff001fed70 = v9368;

    // 0x18156976b: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t745;
    *(uint8_t*)0x7fff001fed4e = t746;
    *(uint8_t*)0x7fff001fed4d = t747;
    *(uint8_t*)0x7fff001fed4c = t748;
    *(uint8_t*)0x7fff001fed4b = t749;
    *(uint8_t*)0x7fff001fed4a = t750;
    *(uint8_t*)0x7fff001fed49 = t751;
    *(uint64_t*)0x7fff001fed48 = v9481;

    // 0x181569793: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t752;
    *(uint8_t*)0x7fff001fee26 = t753;
    *(uint8_t*)0x7fff001fee25 = t754;
    *(uint8_t*)0x7fff001fee24 = t755;
    *(uint8_t*)0x7fff001fee23 = t756;
    *(uint8_t*)0x7fff001fee22 = t757;
    *(uint8_t*)0x7fff001fee21 = t758;
    *(uint64_t*)0x7fff001fee20 = v9529;

    // 0x1815697ac: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9557;

    // 0x1815697e0: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9628;

    // 0x1815697f8: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1;
    *(uint8_t*)0x7fff001fee01 = 0xe7;
    *(uint64_t*)0x7fff001fee00 = v9667;

    // 0x181569814: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9593;

    // 0x181569820: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181569826: mov dword ptr [rbp - 0x20], r15d
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x181569833: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18156983d: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x181569846: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9793;

    // 0x18156985a: mov dword ptr [rbp - 0x38], esi
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x5;
    *(uint8_t*)0x7fff001fedf9 = 0xda;
    *(uint32_t*)0x7fff001fedf8 = 0x5da9e;

    // 0x18156986c: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9846;

    // 0x181569877: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18156987f: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815698ca: cmp qword ptr [rbp - 0x68], r14
    *(bytes<0>*)<sym> = v9557;

    // 0x1815698d2: cmp r10, r14
    *(bytes<0>*)<sym> = v9610;

    // 0x1815698ee: cmp dword ptr [rbp - 0x38], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181569903: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181569952: mov dword ptr [rbp - 0x68], ebx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x5;
    *(uint8_t*)0x7fff001fedc9 = 0x5c;
    *(uint32_t*)0x7fff001fedc8 = 0x55c0a;

    // 0x181569958: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181569976: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18156998e: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18156999b: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815699f4: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t759;
    *(uint8_t*)0x7fff001fee26 = t760;
    *(uint8_t*)0x7fff001fee25 = t761;
    *(uint8_t*)0x7fff001fee24 = t762;
    *(uint8_t*)0x7fff001fee23 = t763;
    *(uint8_t*)0x7fff001fee22 = t764;
    *(uint8_t*)0x7fff001fee21 = t765;
    *(uint64_t*)0x7fff001fee20 = v10453;

    // 0x181569a2d: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t766;
    *(uint8_t*)0x7fff001fed46 = t767;
    *(uint8_t*)0x7fff001fed45 = t768;
    *(uint8_t*)0x7fff001fed44 = t769;
    *(uint8_t*)0x7fff001fed43 = t770;
    *(uint8_t*)0x7fff001fed42 = t771;
    *(uint8_t*)0x7fff001fed41 = t772;
    *(uint64_t*)0x7fff001fed40 = v10525;

    // 0x181569a83: cmp rsi, rdi
    *(bytes<0>*)<sym> = v10594;

    // 0x181569a8c: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181569ae9: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xf20780b0b;

    // 0x181569b82: cmp edi, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x1a774c;

    // 0x181569ba0: cmp r10d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = 0x372e8;

    // 0x181569bc8: cmp dword ptr [rbp - 0x68], r15d
    *(bytes<0>*)<sym> = 0xfff2c751;

    // 0x181569bd7: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t773;
    *(uint8_t*)0x7fff001fee46 = t774;
    *(uint8_t*)0x7fff001fee45 = t775;
    *(uint8_t*)0x7fff001fee44 = t776;
    *(uint8_t*)0x7fff001fee43 = t777;
    *(uint8_t*)0x7fff001fee42 = t778;
    *(uint8_t*)0x7fff001fee41 = t779;
    *(uint64_t*)0x7fff001fee40 = v11051;

    // 0x181569be2: mov qword ptr [r12 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t780;
    *(uint8_t*)0x7fff001fee7e = t781;
    *(uint8_t*)0x7fff001fee7d = t782;
    *(uint8_t*)0x7fff001fee7c = t783;
    *(uint8_t*)0x7fff001fee7b = t784;
    *(uint8_t*)0x7fff001fee7a = t785;
    *(uint8_t*)0x7fff001fee79 = t786;
    *(uint64_t*)0x7fff001fee78 = v11064;

    // 0x181569bee: mov qword ptr [r12 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t787;
    *(uint8_t*)0x7fff001feebe = t788;
    *(uint8_t*)0x7fff001feebd = t789;
    *(uint8_t*)0x7fff001feebc = t790;
    *(uint8_t*)0x7fff001feebb = t791;
    *(uint8_t*)0x7fff001feeba = t792;
    *(uint8_t*)0x7fff001feeb9 = t793;
    *(uint64_t*)0x7fff001feeb8 = v11077;

    // 0x181569bf7: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t794;
    *(uint8_t*)0x7fff001feec6 = t795;
    *(uint8_t*)0x7fff001feec5 = t796;
    *(uint8_t*)0x7fff001feec4 = t797;
    *(uint8_t*)0x7fff001feec3 = t798;
    *(uint8_t*)0x7fff001feec2 = t799;
    *(uint8_t*)0x7fff001feec1 = t800;
    *(uint64_t*)0x7fff001feec0 = v11090;

    // 0x181569c06: mov qword ptr [r12 + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t801;
    *(uint8_t*)0x7fff001feee6 = t802;
    *(uint8_t*)0x7fff001feee5 = t803;
    *(uint8_t*)0x7fff001feee4 = t804;
    *(uint8_t*)0x7fff001feee3 = t805;
    *(uint8_t*)0x7fff001feee2 = t806;
    *(uint8_t*)0x7fff001feee1 = t807;
    *(uint64_t*)0x7fff001feee0 = v11103;

    // 0x181569c15: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t808;
    *(uint8_t*)0x7fff001fef0e = t809;
    *(uint8_t*)0x7fff001fef0d = t810;
    *(uint8_t*)0x7fff001fef0c = t811;
    *(uint8_t*)0x7fff001fef0b = t812;
    *(uint8_t*)0x7fff001fef0a = t813;
    *(uint8_t*)0x7fff001fef09 = t814;
    *(uint64_t*)0x7fff001fef08 = v11116;

    // 0x181569c89: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t815;
    *(uint8_t*)0x7fff001fefb6 = t816;
    *(uint8_t*)0x7fff001fefb5 = t817;
    *(uint8_t*)0x7fff001fefb4 = t818;
    *(uint8_t*)0x7fff001fefb3 = t819;
    *(uint8_t*)0x7fff001fefb2 = t820;
    *(uint8_t*)0x7fff001fefb1 = t821;
    *(uint64_t*)0x7fff001fefb0 = v11227;

    // 0x181569cd5: or edi, ebx
    *(bytes<0>*)<sym> = t822;

    // 0x181569cd7: or eax, edi
    *(bytes<0>*)<sym> = t823;

    // 0x181569cec: mov qword ptr [r12 + 0x188], r9
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v11394;

    // 0x181569cf4: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v11386;

    // 0x181569d8a: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t824;
    *(uint8_t*)0x7fff001fefde = t825;
    *(uint8_t*)0x7fff001fefdd = t826;
    *(uint8_t*)0x7fff001fefdc = t827;
    *(uint8_t*)0x7fff001fefdb = t828;
    *(uint8_t*)0x7fff001fefda = t829;
    *(uint8_t*)0x7fff001fefd9 = t830;
    *(uint64_t*)0x7fff001fefd8 = v11550;

    // 0x1803cf369: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xf3;
    *(uint64_t*)0x7fff001fee38 = 0x1803cf36e;

    // 0x1803cf376: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xf3;
    *(uint64_t*)0x7fff001feff8 = 0x1803cf378;

    // 0xca52e529b0dc5ed8: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t831;
    *(uint8_t*)0xca52e529b0dc5ed8 = t831;

    // 0xca52e529b0dc5eda: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t832;
    *(uint8_t*)0xca52e529b0dc5ed8 = t832;

    // 0xca52e529b0dc5edc: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t833;
    *(uint8_t*)0xca52e529b0dc5ed8 = t833;

    // 0xca52e529b0dc5ede: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t834;
    *(uint8_t*)0xca52e529b0dc5ed8 = t834;

    // 0xca52e529b0dc5ee0: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t835;
    *(uint8_t*)0xca52e529b0dc5ed8 = t835;

    // 0xca52e529b0dc5ee2: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t836;
    *(uint8_t*)0xca52e529b0dc5ed8 = t836;

    // 0xca52e529b0dc5ee4: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t837;
    *(uint8_t*)0xca52e529b0dc5ed8 = t837;

    // 0xca52e529b0dc5ee6: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t838;
    *(uint8_t*)0xca52e529b0dc5ed8 = t838;

    // 0xca52e529b0dc5ee8: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t839;
    *(uint8_t*)0xca52e529b0dc5ed8 = t839;

    // 0xca52e529b0dc5eea: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t840;
    *(uint8_t*)0xca52e529b0dc5ed8 = t840;

    // 0xca52e529b0dc5eec: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t841;
    *(uint8_t*)0xca52e529b0dc5ed8 = t841;

    // 0xca52e529b0dc5eee: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t842;
    *(uint8_t*)0xca52e529b0dc5ed8 = t842;

    // 0xca52e529b0dc5ef0: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t843;
    *(uint8_t*)0xca52e529b0dc5ed8 = t843;

    // 0xca52e529b0dc5ef2: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t844;
    *(uint8_t*)0xca52e529b0dc5ed8 = t844;

    // 0xca52e529b0dc5ef4: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t845;
    *(uint8_t*)0xca52e529b0dc5ed8 = t845;

    // 0xca52e529b0dc5ef6: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t846;
    *(uint8_t*)0xca52e529b0dc5ed8 = t846;

    // 0xca52e529b0dc5ef8: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t847;
    *(uint8_t*)0xca52e529b0dc5ed8 = t847;

    // 0xca52e529b0dc5efa: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t848;
    *(uint8_t*)0xca52e529b0dc5ed8 = t848;

    // 0xca52e529b0dc5efc: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t849;
    *(uint8_t*)0xca52e529b0dc5ed8 = t849;

    // 0xca52e529b0dc5efe: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t850;
    *(uint8_t*)0xca52e529b0dc5ed8 = t850;

    // 0xca52e529b0dc5f00: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t851;
    *(uint8_t*)0xca52e529b0dc5ed8 = t851;

    // 0xca52e529b0dc5f02: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t852;
    *(uint8_t*)0xca52e529b0dc5ed8 = t852;

    // 0xca52e529b0dc5f04: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t853;
    *(uint8_t*)0xca52e529b0dc5ed8 = t853;

    // 0xca52e529b0dc5f06: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t854;
    *(uint8_t*)0xca52e529b0dc5ed8 = t854;

    // 0xca52e529b0dc5f08: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t855;
    *(uint8_t*)0xca52e529b0dc5ed8 = t855;

    // 0xca52e529b0dc5f0a: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t856;
    *(uint8_t*)0xca52e529b0dc5ed8 = t856;

    // 0xca52e529b0dc5f0c: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t857;
    *(uint8_t*)0xca52e529b0dc5ed8 = t857;

    // 0xca52e529b0dc5f0e: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t858;
    *(uint8_t*)0xca52e529b0dc5ed8 = t858;

    // 0xca52e529b0dc5f10: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t859;
    *(uint8_t*)0xca52e529b0dc5ed8 = t859;

    // 0xca52e529b0dc5f12: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t860;
    *(uint8_t*)0xca52e529b0dc5ed8 = t860;

    // 0xca52e529b0dc5f14: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t861;
    *(uint8_t*)0xca52e529b0dc5ed8 = t861;

    // 0xca52e529b0dc5f16: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t862;
    *(uint8_t*)0xca52e529b0dc5ed8 = t862;

    // 0xca52e529b0dc5f18: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t863;
    *(uint8_t*)0xca52e529b0dc5ed8 = t863;

    // 0xca52e529b0dc5f1a: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t864;
    *(uint8_t*)0xca52e529b0dc5ed8 = t864;

    // 0xca52e529b0dc5f1c: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t865;
    *(uint8_t*)0xca52e529b0dc5ed8 = t865;

    // 0xca52e529b0dc5f1e: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t866;
    *(uint8_t*)0xca52e529b0dc5ed8 = t866;

    // 0xca52e529b0dc5f20: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t867;
    *(uint8_t*)0xca52e529b0dc5ed8 = t867;

    // 0xca52e529b0dc5f22: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t868;
    *(uint8_t*)0xca52e529b0dc5ed8 = t868;

    // 0xca52e529b0dc5f24: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t869;
    *(uint8_t*)0xca52e529b0dc5ed8 = t869;

    // 0xca52e529b0dc5f26: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t870;
    *(uint8_t*)0xca52e529b0dc5ed8 = t870;

    // 0xca52e529b0dc5f28: add byte ptr [rax], al
    *(uint8_t*)0xca52e529b0dc5ed8 = t871;
    *(uint8_t*)0xca52e529b0dc5ed8 = t871;
```
