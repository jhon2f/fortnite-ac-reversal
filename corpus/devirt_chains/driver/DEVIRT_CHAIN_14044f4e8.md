# Devirtualized pseudocode — chain driver_14044f4e8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044f4e8` |
| seed | `0x5dab711df4c25c35` |
| insns_emulated | `3999` |
| expected_insns | `1347` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa838a025b5ff8f4d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1297 |
| raw mem_writes | 6302 |
| stmts after lifting | 2503 |
| constant-only writes before fold | 1115 |
| constant-only writes after fold  | 1115 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 579 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.35 |

## Final register state (meta.final_regs)

```
   rax = 0xa838a025b5ff7b11
   rcx = 0x14020da54
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xa838a025b5ff8f4f
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2859)
    t2 = (v2864 ^ v2862)
    t3 = (v2868 * v2862)
    t4 = (v2879 >> 0x3c)
    t5 = (v2888 >> 0x20)
    t6 = (v2890 >> (zext<64>(extract<7:0>(v2881)) & 0x3f))
    t7 = (v2897 ^ v2875)
    t8 = (v2913 ^ v2911)
    t9 = (v2915 * v2911)
   t10 = (v2926 >> 0x3c)
   t11 = (v2935 >> 0x20)
   t12 = (v2937 >> (zext<64>(extract<7:0>(v2928)) & 0x3f))
   t13 = (v2904 * v2862)
   t14 = (v2944 ^ v2922)
   t15 = (v2955 * v2911)
   t16 = (v2951 ^ v2962)
   t17 = (v2973 ^ v2966)
   t18 = concat(0x0, ((v2987 == 0) ? 0x1 : 0x0))
   t19 = (v3004 ^ v3002)
   t20 = (v3017 * v3002)
   t21 = (v3028 >> 0x3c)
   t22 = (v3037 >> 0x20)
   t23 = (v3039 >> (zext<64>(extract<7:0>(v3030)) & 0x3f))
   t24 = (v3046 ^ v3024)
   t25 = (v3053 * v3002)
   t26 = (v3060 ^ v2962)
   t27 = (v3082 ^ v3064)
   t28 = concat(0x0, ((v3096 == 0) ? 0x1 : 0x0))
   t29 = (v3091 | v2982)
   t30 = concat(0x0, ((v3123 == 1) ? 0x1 : 0x0))
   t31 = (v3129 ^ v3127)
   t32 = (v3131 * v3127)
   t33 = (v3142 >> 0x3c)
   t34 = (v3151 >> 0x20)
   t35 = (v3153 >> (zext<64>(extract<7:0>(v3144)) & 0x3f))
   t36 = (v3160 ^ v3138)
   t37 = (v3167 * v3127)
   t38 = (v3174 ^ v2962)
   t39 = concat(0x0, ((v3200 == 0) ? 0x1 : 0x0))
   t40 = concat(0x0, ((v3200 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v3219)
   t42 = (v2857 * v3220)
   t43 = (v3321 ^ v3319)
   t44 = (v3323 * v3319)
   t45 = (v3334 >> 0x3c)
   t46 = (v3343 >> 0x20)
   t47 = (v3345 >> (zext<64>(extract<7:0>(v3336)) & 0x3f))
   t48 = (v3352 ^ v3330)
   t49 = (v3359 * v3319)
   t50 = (v3372 ^ v3370)
   t51 = (v3374 * v3370)
   t52 = (v3385 >> 0x3c)
   t53 = (v3394 >> 0x20)
   t54 = (v3396 >> (zext<64>(extract<7:0>(v3387)) & 0x3f))
   t55 = (v3403 ^ v3381)
   t56 = (v3410 * v3370)
   t57 = (v3417 ^ v3366)
   t58 = (v3428 ^ v3421)
   t59 = (v3439 ^ v3437)
   t60 = (v3452 * v3437)
   t61 = (v3463 >> 0x3c)
   t62 = (v3472 >> 0x20)
   t63 = (v3474 >> (zext<64>(extract<7:0>(v3465)) & 0x3f))
   t64 = (v3481 ^ v3459)
   t65 = (v3488 * v3437)
   t66 = (v3495 ^ v3366)
   t67 = (v3506 ^ v3499)
   t68 = (v3517 - v3242)
   t69 = (v3508 | v3430)
   t70 = concat(0x0, ((v3578 == 1) ? 0x1 : 0x0))
   t71 = (v3317 ^ v3589)
   t72 = (v3591 * v3589)
   t73 = (v3602 >> 0x3c)
   t74 = (v3611 >> 0x20)
   t75 = (v3613 >> (zext<64>(extract<7:0>(v3604)) & 0x3f))
   t76 = (v3620 ^ v3598)
   t77 = (v3627 * v3589)
   t78 = (v3634 ^ v3366)
   t79 = concat(0x0, ((v3660 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v3697)
   t81 = zext<?>(v3702)
   t82 = zext<?>(v3705)
   t83 = zext<?>(v3716)
   t84 = zext<?>(v3743)
   t85 = zext<?>(v3751)
   t86 = zext<?>(v3787)
   t87 = zext<?>(v3801)
   t88 = zext<?>(v3810)
   t89 = zext<?>(v3819)
   t90 = concat(extract<63:8>(v3827), (extract<7:0>(v3705) & extract<7:0>(v3819)))
   t91 = concat(extract<63:8>(v3827), ((extract<7:0>(v3705) & extract<7:0>(v3819)) ^ extract<7:0>(v3819)))
   t92 = (v3845 ^ v3843)
   t93 = (v3847 * v3843)
   t94 = (v3858 >> 0x3c)
   t95 = (v3867 >> 0x20)
   t96 = (v3869 >> (zext<64>(extract<7:0>(v3860)) & 0x3f))
   t97 = (v3876 ^ v3854)
   t98 = (v3892 ^ v3890)
   t99 = (v3894 * v3890)
  t100 = (v3905 >> 0x3c)
  t101 = (v3914 >> 0x20)
  t102 = (v3916 >> (zext<64>(extract<7:0>(v3907)) & 0x3f))
  t103 = (v3883 * v3843)
  t104 = (v3923 ^ v3901)
  t105 = (v3934 * v3890)
  t106 = (v3941 ^ v3930)
  t107 = (v3954 ^ v3952)
  t108 = (v3956 * v3952)
  t109 = (v3967 >> 0x3c)
  t110 = (v3976 >> 0x20)
  t111 = (v3978 >> (zext<64>(extract<7:0>(v3969)) & 0x3f))
  t112 = (v3992 ^ v3945)
  t113 = (v3985 ^ v3963)
  t114 = (v4001 * v3952)
  t115 = (v4008 ^ v3930)
  t116 = (v4019 ^ v4012)
  t117 = (v4021 | v3994)
  t118 = (v3698 ^ v4035)
  t119 = (v4037 * v4035)
  t120 = (v4048 >> 0x3c)
  t121 = (v4057 >> 0x20)
  t122 = (v4059 >> (zext<64>(extract<7:0>(v4050)) & 0x3f))
  t123 = (v4066 ^ v4044)
  t124 = (v4073 * v4035)
  t125 = (v4080 ^ v3930)
  t126 = (v4091 ^ v4084)
  t127 = zext<?>(v4100)
  t128 = zext<?>(v4103)
  t129 = (v4093 | v4028)
  t130 = (v4118 + v2829)
  t131 = concat(extract<63:8>(v3827), ~(((extract<7:0>(v3705) & extract<7:0>(v3819)) ^ extract<7:0>(v3819))))
  t132 = concat(0x0, ((v4116 == 0) ? 0x1 : 0x0))
  t133 = concat(0x0, (((v4116 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3705) & extract<7:0>(v3819)) ^ extract<7:0>(v3819)))))
  t134 = concat(extract<63:8>(v3706), (extract<7:0>(v3705) & (((v4116 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3705) & extract<7:0>(v3819)) ^ extract<7:0>(v3819))))))
  t135 = concat(extract<63:8>(v3706), ((extract<7:0>(v3705) & (((v4116 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3705) & extract<7:0>(v3819)) ^ extract<7:0>(v3819))))) ^ (((v4116 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3705) & extract<7:0>(v3819)) ^ extract<7:0>(v3819))))))
  t136 = concat(extract<63:8>(v3706), (((extract<7:0>(v3705) & (((v4116 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3705) & extract<7:0>(v3819)) ^ extract<7:0>(v3819))))) ^ (((v4116 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3705) & extract<7:0>(v3819)) ^ extract<7:0>(v3819))))) ^ 0x1))
  t137 = zext<?>(v4313)
  t138 = (v4314 | v4104)
  t139 = (v3558 * v4316)
  t140 = (v4323 + v3539)
  t141 = (v4369 - v4340)
  t142 = (v4361 + v4371)
  t143 = (v4379 * v4387)
  t144 = (v4393 - v4340)
  t145 = (v4395 - v4389)
  t146 = (v4403 + v4411)
  t147 = (v4471 - v4340)
  t148 = (v4473 + v4464)
  t149 = (v4481 - v4389)
  t150 = (v4489 - v4423)
  t151 = (v4505 + v4497)
  t152 = (v4389 + v4340)
  t153 = (v4515 + v4423)
  t154 = (v4523 + v4531)
  t155 = (v4564 + v3317)
  t156 = (v4579 - v4571)
  t157 = (v2829 + v4581)
  t158 = (v4589 * v4327)
  t159 = (v4187 - v4571)
  t160 = (v4603 + v4610)
  t161 = (v4618 - v4597)
  t162 = (v4634 + v4626)
  t163 = (v4581 + v4644)
  t164 = (v4656 + v4610)
  t165 = (v4636 * v4387)
  t166 = (v4646 - v4597)
  t167 = (v4675 - v4671)
  t168 = (v4663 - v4597)
  t169 = (v4695 - v4671)
  t170 = (v4703 - v4691)
  t171 = (v4719 + v4711)
  t172 = (v4597 + v4571)
  t173 = (v4729 + v4671)
  t174 = (v4737 + v4691)
  t175 = (v4745 + v4753)
  t176 = (v5474 * v5532)
  t177 = (v5534 + v5440)
  t178 = (v5894 - v5534)
  t179 = (v5920 ^ v5916)
  t180 = (v5922 * v5916)
  t181 = (v5933 >> 0x3c)
  t182 = (v5942 >> 0x20)
  t183 = (v5944 >> (zext<64>(extract<7:0>(v5935)) & 0x3f))
  t184 = (v5912 + v5902)
  t185 = (v5951 ^ v5929)
  t186 = (v5966 * v5916)
  t187 = (v5973 ^ v2962)
  t188 = (v5984 + v5977)
  t189 = (v5986 * v5532)
  t190 = (v6020 - v5994)
  t191 = (v6030 + v5994)
  t192 = zext<?>(v6072)
  t193 = zext<?>(v6077)
  t194 = zext<?>(v6080)
  t195 = zext<?>(v6089)
  t196 = zext<?>(v6097)
  t197 = zext<?>(v6100)
  t198 = (v6110 ^ v6108)
  t199 = (v6112 * v6108)
  t200 = (v6123 >> 0x3c)
  t201 = (v6132 >> 0x20)
  t202 = (v6134 >> (zext<64>(extract<7:0>(v6125)) & 0x3f))
  t203 = concat(extract<63:8>(v6148), (extract<7:0>(v6100) & extract<7:0>(v6089)))
  t204 = concat(extract<63:8>(v6148), ((extract<7:0>(v6100) & extract<7:0>(v6089)) ^ extract<7:0>(v6089)))
  t205 = (v6141 ^ v6119)
  t206 = (v6164 * v6108)
  t207 = (v6177 ^ v6175)
  t208 = (v6179 * v6175)
  t209 = (v6190 >> 0x3c)
  t210 = (v6199 >> 0x20)
  t211 = (v6201 >> (zext<64>(extract<7:0>(v6192)) & 0x3f))
  t212 = (v6208 ^ v6186)
  t213 = (v6215 * v6175)
  t214 = (v6171 ^ v6222)
  t215 = (v6235 ^ v6233)
  t216 = (v6237 * v6233)
  t217 = (v6248 >> 0x3c)
  t218 = (v6257 >> 0x20)
  t219 = (v6259 >> (zext<64>(extract<7:0>(v6250)) & 0x3f))
  t220 = (v6273 ^ v6226)
  t221 = (v6266 ^ v6244)
  t222 = (v6282 * v6233)
  t223 = (v6289 ^ v6222)
  t224 = (v5918 ^ v6300)
  t225 = (v6302 * v6300)
  t226 = (v6313 >> 0x3c)
  t227 = (v6322 >> 0x20)
  t228 = (v6324 >> (zext<64>(extract<7:0>(v6315)) & 0x3f))
  t229 = (v6338 ^ v6293)
  t230 = (v6340 | v6275)
  t231 = (v6331 ^ v6309)
  t232 = (v6354 * v6300)
  t233 = (v6361 ^ v6222)
  t234 = (v6372 ^ v6365)
  t235 = concat(extract<63:8>(v6148), (((extract<7:0>(v6100) & extract<7:0>(v6089)) ^ extract<7:0>(v6089)) ^ 0x1))
  t236 = (v6374 | v6347)
  t237 = concat(extract<63:8>(v6347), ((v6393 == 0) ? 0x1 : 0x0))
  t238 = concat(extract<63:8>(v6347), (((v6393 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v6100) & extract<7:0>(v6089)) ^ extract<7:0>(v6089)) ^ 0x1)))
  t239 = concat(extract<63:8>(v6101), (extract<7:0>(v6100) & (((v6393 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v6100) & extract<7:0>(v6089)) ^ extract<7:0>(v6089)) ^ 0x1))))
  t240 = concat(extract<63:8>(v6101), ((extract<7:0>(v6100) & (((v6393 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v6100) & extract<7:0>(v6089)) ^ extract<7:0>(v6089)) ^ 0x1))) ^ (((v6393 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v6100) & extract<7:0>(v6089)) ^ extract<7:0>(v6089)) ^ 0x1))))
  t241 = zext<?>(v6419)
  t242 = zext<?>(v6422)
  t243 = (v6432 ^ v6430)
  t244 = (v6436 * v6430)
  t245 = (v6447 >> 0x3c)
  t246 = (v6456 >> 0x20)
  t247 = (v6458 >> (zext<64>(extract<7:0>(v6449)) & 0x3f))
  t248 = (v6465 ^ v6443)
  t249 = (v6481 ^ v6479)
  t250 = (v6483 * v6479)
  t251 = (v6494 >> 0x3c)
  t252 = (v6503 >> 0x20)
  t253 = (v6505 >> (zext<64>(extract<7:0>(v6496)) & 0x3f))
  t254 = (v6472 * v6430)
  t255 = (v6512 ^ v6490)
  t256 = (v6523 * v6479)
  t257 = (v6534 ^ v6530)
  t258 = (v6536 - v6042)
  t259 = (v6562 + v6554)
  t260 = (v6576 ^ v6574)
  t261 = (v6578 * v6574)
  t262 = (v6589 >> 0x3c)
  t263 = (v6598 >> 0x20)
  t264 = (v6600 >> (zext<64>(extract<7:0>(v6591)) & 0x3f))
  t265 = (v6607 ^ v6585)
  t266 = (v6614 * v6574)
  t267 = (v6621 ^ v6530)
  t268 = (v6632 ^ v6625)
  t269 = concat(0x0, ((v6646 == 0) ? 0x1 : 0x0))
  t270 = (v6663 ^ v6661)
  t271 = (v6676 * v6661)
  t272 = (v6687 >> 0x3c)
  t273 = (v6696 >> 0x20)
  t274 = (v6698 >> (zext<64>(extract<7:0>(v6689)) & 0x3f))
  t275 = (v6705 ^ v6683)
  t276 = (v6712 * v6661)
  t277 = (v6719 ^ v6530)
  t278 = (v6730 ^ v6723)
  t279 = concat(0x0, ((v6744 == 0) ? 0x1 : 0x0))
  t280 = (v6739 | v6641)
  t281 = concat(extract<63:8>(v6641), ((v6764 == 1) ? 0x1 : 0x0))
  t282 = (v6770 ^ v6768)
  t283 = (v6772 * v6768)
  t284 = (v6783 >> 0x3c)
  t285 = (v6792 >> 0x20)
  t286 = (v6794 >> (zext<64>(extract<7:0>(v6785)) & 0x3f))
  t287 = (v6801 ^ v6779)
  t288 = (v6823 * v6768)
  t289 = (v6830 ^ v6530)
  t290 = concat(0x0, (0x1 & ((v6764 == 1) ? 0x1 : 0x0)))
  t291 = concat(0x0, ((v6867 == 0) ? 0x1 : 0x0))
  t292 = concat(0x0, ((v6867 == 1) ? 0x1 : 0x0))
  t293 = zext<?>(v6887)
  t294 = zext<?>(v6890)
  t295 = (v6572 * v6898)
  t296 = (v7266 - v6042)
  t297 = (v7270 - v7172)
  t298 = (v7292 ^ v7288)
  t299 = (v7294 * v7288)
  t300 = (v7305 >> 0x3c)
  t301 = (v7314 >> 0x20)
  t302 = (v7316 >> (zext<64>(extract<7:0>(v7307)) & 0x3f))
  t303 = (v7330 + v7278)
  t304 = (v7323 ^ v7301)
  t305 = (v7340 * v7288)
  t306 = (v7353 ^ v7351)
  t307 = (v7355 * v7351)
  t308 = (v7366 >> 0x3c)
  t309 = (v7375 >> 0x20)
  t310 = (v7377 >> (zext<64>(extract<7:0>(v7368)) & 0x3f))
  t311 = (v7384 ^ v7362)
  t312 = (v7391 * v7351)
  t313 = (v7398 ^ v7347)
  t314 = (v7409 ^ v7402)
  t315 = (v7420 ^ v7418)
  t316 = (v7422 * v7418)
  t317 = (v7433 >> 0x3c)
  t318 = (v7442 >> 0x20)
  t319 = (v7444 >> (zext<64>(extract<7:0>(v7435)) & 0x3f))
  t320 = (v7451 ^ v7429)
  t321 = (v7458 * v7418)
  t322 = (v7465 ^ v7347)
  t323 = (v7478 ^ v7476)
  t324 = (v7480 * v7476)
  t325 = (v7491 >> 0x3c)
  t326 = (v7500 >> 0x20)
  t327 = (v7502 >> (zext<64>(extract<7:0>(v7493)) & 0x3f))
  t328 = (v7516 ^ v7469)
  t329 = (v7518 | v7411)
  t330 = (v7509 ^ v7487)
  t331 = (v7532 * v7476)
  t332 = (v7539 ^ v7347)
  t333 = (v7550 ^ v7543)
  t334 = (v7587 + v7268)
  t335 = (v7597 - v7589)
  t336 = (v7552 | v7525)
  t337 = concat(0x0, ((v7636 == 1) ? 0x1 : 0x0))
  t338 = zext<?>(v7640)
  t339 = (v7290 ^ v7648)
  t340 = (v7650 * v7648)
  t341 = (v7661 >> 0x3c)
  t342 = (v7670 >> 0x20)
  t343 = zext<?>(v7679)
  t344 = (v7672 >> (zext<64>(extract<7:0>(v7663)) & 0x3f))
  t345 = (v7682 ^ v7657)
  t346 = (v7689 * v7648)
  t347 = (v7696 ^ v7347)
  t348 = (v7707 - v7268)
  t349 = (v7709 - v7286)
  t350 = (v7725 - v7620)
  t351 = (v7741 + v7733)
  t352 = (v7589 + v4122)
  t353 = (v7751 + v7620)
  t354 = (v7767 + v7759)
  t355 = (v7743 * v7641)
  t356 = (v7769 + v7777)
  t357 = (v7800 | v2989)
  t358 = (v7839 | v7802)
  t359 = (v7867 | v7641)
  t360 = (v7869 | v7858)
  t361 = (v7858 | v7841)
  t362 = (v7883 | v7892)
  t363 = (v7894 * v7850)
  t364 = (v7933 - v7912)
  t365 = (v7949 + v7941)
  t366 = (v7850 - v7912)
  t367 = (v7959 + v7971)
  t368 = (v7969 - v7971)
  t369 = (v7983 * v7641)
  t370 = (v7991 + v7975)
  t371 = (v7876 | v7890)
  t372 = (v8012 - v8014)
  t373 = (v8005 | v7892)
  t374 = (v8016 * v8024)
  t375 = (v8033 + v8014)
  t376 = (v8069 & v8081)
  t377 = (v8058 >> 0x25)
  t378 = zext<?>(v8113)
  t379 = zext<?>(v8129)
  t380 = zext<?>(v8153)
  t381 = (v8154 << 0x25)
  t382 = (v8176 - v8169)
  t383 = (v8178 * v8024)
  t384 = (v8186 + v8169)
  t385 = zext<?>(v8200)
  t386 = concat(extract<63:8>(v8201), (((v3660 == 1) ? 0x1 : 0x0) & v3586))
  t387 = zext<?>(v8222)
  t388 = (v8274 * v8225)
  t389 = (v8276 + v8427)
  t390 = (v8598 ^ v8594)
  t391 = (v8600 * v8594)
  t392 = (v8611 >> 0x3c)
  t393 = (v8620 >> 0x20)
  t394 = (v8622 >> (zext<64>(extract<7:0>(v8613)) & 0x3f))
  t395 = (v8587 * v8429)
  t396 = (v8596 ^ v8640)
  t397 = (v8642 * v8640)
  t398 = (v8653 >> 0x3c)
  t399 = (v8662 >> 0x20)
  t400 = (v8664 >> (zext<64>(extract<7:0>(v8655)) & 0x3f))
  t401 = zext<?>(v8678)
  t402 = zext<?>(v8686)
  t403 = zext<?>(v8691)
  t404 = zext<?>(v8699)
  t405 = zext<?>(v8704)
  t406 = -(v8636)
  t407 = (v8712 + v8427)
  t408 = (v8720 * v3220)
  t409 = zext<?>(v8737)
  t410 = zext<?>(v8740)
  t411 = (v8749 * v8741)
  t412 = (v8636 + v8722)
  t413 = (v8751 - v8755)
  t414 = (v8757 + v8427)
  t415 = (v8427 - v8773)
  t416 = (v8785 + v8777)
  t417 = (v8787 - v8636)
  t418 = (v8777 + v8712)
  t419 = (v8803 - v8722)
  t420 = (v8807 - v8722)
  t421 = (v8805 - v8755)
  t422 = (v8773 + v8755)
  t423 = zext<?>(v8847)
  t424 = zext<?>(v8855)
  t425 = zext<?>(v8858)
  t426 = (v8867 * v8859)
  t427 = (v8869 + v8831)
  t428 = (v8873 * v8031)
  t429 = (v8831 + v8859)
  t430 = (v8885 - v8881)
  t431 = (v8815 - v8881)
  t432 = (v8823 - v8881)
  t433 = (v8839 + v8881)
  t434 = (v8939 - v8957)
  t435 = (v8947 + v8957)
  t436 = (v8977 + v8969)
  t437 = (v8961 * v7641)
  t438 = (v8979 + v8987)
  t439 = (v9012 | v6869)
  t440 = (v9023 | v7641)
  t441 = (v9037 | v6648)
  t442 = (v9046 | v9014)
  t443 = (v9062 * v9060)
  t444 = (v9068 + v9064)
  t445 = (v9070 * v4215)
  t446 = (v9095 * v8741)
  t447 = zext<?>(v9114)
  t448 = zext<?>(v9134)
  t449 = zext<?>(v9142)
  t450 = (v9143 * v9126)
  t451 = (v9097 - v8735)
  t452 = (v8735 + v9164)
  t453 = (v9176 * v8859)
  t454 = (v9178 - v9168)
  t455 = (v9182 * v8031)
  t456 = (v8859 - v9168)
  t457 = -(v9168)
  t458 = (v9168 + v9190)
  t459 = (v9194 - v9190)
  t460 = (v9210 - v9190)
  t461 = (v9190 + v9164)
  t462 = (v9254 + v9280)
  t463 = (v9270 + v9280)
  t464 = -(v9292)
  t465 = (v9300 * v7641)
  t466 = (v9308 + v9284)
  t467 = (v9352 + v6536)
  t468 = (v9360 * v8031)
  t469 = (v9346 - v9378)
  t470 = (v9370 + v9382)
  t471 = (v9382 + v7700)
  t472 = (v9418 + v9410)
  t473 = (v9434 + v9378)
  t474 = (v9458 + v9450)
  t475 = (v9420 * v7641)
  t476 = (v9460 + v9468)
  t477 = (v9491 * v9493)
  t478 = (v9499 * v9493)
  t479 = (v9505 + v9501)
  t480 = (v9501 - v9515)
  t481 = (v9527 + v9519)
  t482 = (v9529 * v8031)
  t483 = (v9519 - v9537)
  t484 = (v9549 + v9541)
  t485 = (v9571 + v9563)
  t486 = (v9563 - v9581)
  t487 = (v9593 + v9585)
  t488 = (v9595 * v7641)
  t489 = (v9495 + v2792)
  t490 = (v9607 + v9515)
  t491 = (v9615 + v9537)
  t492 = (v9631 + v9581)
  t493 = (v9639 + v9603)
  t494 = (v9655 + v9647)
  t495 = (v9657 + v7781)
  t496 = extract<63:56>(v2048)
  t497 = extract<55:48>(v2048)
  t498 = extract<47:40>(v2048)
  t499 = extract<39:32>(v2048)
  t500 = extract<31:24>(v2048)
  t501 = extract<23:16>(v2048)
  t502 = extract<15:8>(v2048)
  t503 = extract<63:56>(v2050)
  t504 = extract<55:48>(v2050)
  t505 = extract<47:40>(v2050)
  t506 = extract<39:32>(v2050)
  t507 = extract<31:24>(v2050)
  t508 = extract<23:16>(v2050)
  t509 = extract<15:8>(v2050)
  t510 = extract<63:56>(v2054)
  t511 = extract<55:48>(v2054)
  t512 = extract<47:40>(v2054)
  t513 = extract<39:32>(v2054)
  t514 = extract<31:24>(v2054)
  t515 = extract<23:16>(v2054)
  t516 = extract<15:8>(v2054)
  t517 = extract<63:56>(v2058)
  t518 = extract<55:48>(v2058)
  t519 = extract<47:40>(v2058)
  t520 = extract<39:32>(v2058)
  t521 = extract<31:24>(v2058)
  t522 = extract<23:16>(v2058)
  t523 = extract<15:8>(v2058)
  t524 = extract<63:56>(v2056)
  t525 = extract<55:48>(v2056)
  t526 = extract<47:40>(v2056)
  t527 = extract<39:32>(v2056)
  t528 = extract<31:24>(v2056)
  t529 = extract<23:16>(v2056)
  t530 = extract<15:8>(v2056)
  t531 = extract<63:56>(v2051)
  t532 = extract<55:48>(v2051)
  t533 = extract<47:40>(v2051)
  t534 = extract<39:32>(v2051)
  t535 = extract<31:24>(v2051)
  t536 = extract<23:16>(v2051)
  t537 = extract<15:8>(v2051)
  t538 = extract<63:56>(v2053)
  t539 = extract<55:48>(v2053)
  t540 = extract<47:40>(v2053)
  t541 = extract<39:32>(v2053)
  t542 = extract<31:24>(v2053)
  t543 = extract<23:16>(v2053)
  t544 = extract<15:8>(v2053)
  t545 = extract<63:56>(v2055)
  t546 = extract<55:48>(v2055)
  t547 = extract<47:40>(v2055)
  t548 = extract<39:32>(v2055)
  t549 = extract<31:24>(v2055)
  t550 = extract<23:16>(v2055)
  t551 = extract<15:8>(v2055)
  t552 = extract<63:56>(v2057)
  t553 = extract<55:48>(v2057)
  t554 = extract<47:40>(v2057)
  t555 = extract<39:32>(v2057)
  t556 = extract<31:24>(v2057)
  t557 = extract<23:16>(v2057)
  t558 = extract<15:8>(v2057)
  t559 = extract<63:56>(v2403)
  t560 = extract<55:48>(v2403)
  t561 = extract<47:40>(v2403)
  t562 = extract<39:32>(v2403)
  t563 = extract<31:24>(v2403)
  t564 = extract<23:16>(v2403)
  t565 = extract<15:8>(v2403)
  t566 = extract<63:56>(v2059)
  t567 = extract<55:48>(v2059)
  t568 = extract<47:40>(v2059)
  t569 = extract<39:32>(v2059)
  t570 = extract<31:24>(v2059)
  t571 = extract<23:16>(v2059)
  t572 = extract<15:8>(v2059)
  t573 = extract<63:56>(v2049)
  t574 = extract<55:48>(v2049)
  t575 = extract<47:40>(v2049)
  t576 = extract<39:32>(v2049)
  t577 = extract<31:24>(v2049)
  t578 = extract<23:16>(v2049)
  t579 = extract<15:8>(v2049)
  t580 = extract<63:56>(v2805)
  t581 = extract<55:48>(v2805)
  t582 = extract<47:40>(v2805)
  t583 = extract<39:32>(v2805)
  t584 = extract<31:24>(v2805)
  t585 = extract<23:16>(v2805)
  t586 = extract<15:8>(v2805)
  t587 = extract<31:0>(v2805)
  t588 = extract<63:56>(v2866)
  t589 = extract<55:48>(v2866)
  t590 = extract<47:40>(v2866)
  t591 = extract<39:32>(v2866)
  t592 = extract<63:56>(v2962)
  t593 = extract<55:48>(v2962)
  t594 = extract<47:40>(v2962)
  t595 = extract<39:32>(v2962)
  t596 = extract<31:24>(v2962)
  t597 = extract<23:16>(v2962)
  t598 = extract<15:8>(v2962)
  t599 = (v3178 - v3185)
  t600 = (extract<31:0>(v3217) & extract<31:0>(v3125))
  t601 = extract<63:56>(v3220)
  t602 = extract<55:48>(v3220)
  t603 = extract<47:40>(v3220)
  t604 = extract<39:32>(v3220)
  t605 = extract<31:24>(v3219)
  t606 = extract<23:16>(v3219)
  t607 = extract<15:8>(v3219)
  t608 = extract<63:56>(v3238)
  t609 = extract<55:48>(v3238)
  t610 = extract<47:40>(v3238)
  t611 = extract<39:32>(v3238)
  t612 = extract<31:24>(v3238)
  t613 = extract<23:16>(v3238)
  t614 = extract<15:8>(v3238)
  t615 = extract<63:56>(v3317)
  t616 = extract<55:48>(v3317)
  t617 = extract<47:40>(v3317)
  t618 = extract<39:32>(v3317)
  t619 = extract<31:24>(v3317)
  t620 = extract<23:16>(v3317)
  t621 = extract<15:8>(v3317)
  t622 = ((v3578 == 1) ? 0x1 : 0x0)
  t623 = extract<31:0>(v3580)
  t624 = (v3638 - v3645)
  t625 = ((v3660 == 1) ? 0x1 : 0x0)
  t626 = extract<31:0>(v3662)
  t627 = (0xd3bbc00b * extract<31:0>(v2805))
  t628 = extract<31:0>((v3673 + v3698))
  t629 = (v3702 + 0x65d4ecd5)
  t630 = (v3705 << 0x1f)
  t631 = (v3705 >> 0x1f)
  t632 = (v3743 | v3716)
  t633 = (v3751 * 0xf8ed6c3d)
  t634 = (0xbb446846 + v3787)
  t635 = (v3801 + 0x7741fd15)
  t636 = (v3810 >> 0x1f)
  t637 = (v4100 & extract<31:0>(v3662))
  t638 = extract<63:56>(v4135)
  t639 = extract<55:48>(v4135)
  t640 = extract<47:40>(v4135)
  t641 = extract<39:32>(v4135)
  t642 = extract<31:24>(v4135)
  t643 = extract<23:16>(v4135)
  t644 = extract<15:8>(v4135)
  t645 = extract<63:56>(v4148)
  t646 = extract<55:48>(v4148)
  t647 = extract<47:40>(v4148)
  t648 = extract<39:32>(v4148)
  t649 = extract<31:24>(v4148)
  t650 = extract<23:16>(v4148)
  t651 = extract<15:8>(v4148)
  t652 = extract<63:56>(v4174)
  t653 = extract<55:48>(v4174)
  t654 = extract<47:40>(v4174)
  t655 = extract<39:32>(v4174)
  t656 = extract<31:24>(v4174)
  t657 = extract<23:16>(v4174)
  t658 = extract<15:8>(v4174)
  t659 = extract<63:56>(v4189)
  t660 = extract<55:48>(v4189)
  t661 = extract<47:40>(v4189)
  t662 = extract<39:32>(v4189)
  t663 = extract<31:24>(v4189)
  t664 = extract<23:16>(v4189)
  t665 = extract<15:8>(v4189)
  t666 = extract<63:56>(v4215)
  t667 = extract<55:48>(v4215)
  t668 = extract<47:40>(v4215)
  t669 = extract<39:32>(v4215)
  t670 = extract<31:24>(v4215)
  t671 = extract<23:16>(v4215)
  t672 = extract<15:8>(v4215)
  t673 = extract<63:56>(v4228)
  t674 = extract<55:48>(v4228)
  t675 = extract<47:40>(v4228)
  t676 = extract<39:32>(v4228)
  t677 = extract<31:24>(v4228)
  t678 = extract<23:16>(v4228)
  t679 = extract<15:8>(v4228)
  t680 = extract<63:56>(v4241)
  t681 = extract<55:48>(v4241)
  t682 = extract<47:40>(v4241)
  t683 = extract<39:32>(v4241)
  t684 = extract<31:24>(v4241)
  t685 = extract<23:16>(v4241)
  t686 = extract<15:8>(v4241)
  t687 = extract<63:56>(v4254)
  t688 = extract<55:48>(v4254)
  t689 = extract<47:40>(v4254)
  t690 = extract<39:32>(v4254)
  t691 = extract<31:24>(v4254)
  t692 = extract<23:16>(v4254)
  t693 = extract<15:8>(v4254)
  t694 = (((extract<7:0>(v3705) & (((v4116 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3705) & extract<7:0>(v3819)) ^ extract<7:0>(v3819))))) ^ (((v4116 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3705) & extract<7:0>(v3819)) ^ extract<7:0>(v3819))))) ^ 0x1)
  t695 = zext<?>(v4312)
  t696 = extract<63:56>(v4316)
  t697 = extract<55:48>(v4316)
  t698 = extract<47:40>(v4316)
  t699 = extract<39:32>(v4316)
  t700 = extract<31:24>(v4316)
  t701 = extract<23:16>(v4316)
  t702 = extract<15:8>(v4316)
  t703 = extract<63:56>(v4757)
  t704 = extract<55:48>(v4757)
  t705 = extract<47:40>(v4757)
  t706 = extract<39:32>(v4757)
  t707 = extract<31:24>(v4757)
  t708 = extract<23:16>(v4757)
  t709 = extract<15:8>(v4757)
  t710 = (0xeed4e901 * extract<31:0>(v6070))
  t711 = extract<31:0>((v6046 + v6073))
  t712 = (v6077 + 0xa3261190)
  t713 = (v6080 >> 0x1f)
  t714 = extract<31:0>(v6070)
  t715 = (v6097 >> 0x1f)
  t716 = ((extract<7:0>(v6100) & (((v6393 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v6100) & extract<7:0>(v6089)) ^ extract<7:0>(v6089)) ^ 0x1))) ^ (((v6393 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v6100) & extract<7:0>(v6089)) ^ extract<7:0>(v6089)) ^ 0x1)))
  t717 = zext<?>(v6418)
  t718 = (v6419 & extract<31:0>(v4215))
  t719 = extract<63:56>(v6536)
  t720 = extract<55:48>(v6536)
  t721 = extract<47:40>(v6536)
  t722 = extract<39:32>(v6536)
  t723 = extract<31:24>(v6536)
  t724 = extract<23:16>(v6536)
  t725 = extract<15:8>(v6536)
  t726 = extract<63:56>(v6434)
  t727 = extract<55:48>(v6434)
  t728 = extract<47:40>(v6434)
  t729 = extract<39:32>(v6434)
  t730 = extract<31:24>(v6422)
  t731 = extract<23:16>(v6422)
  t732 = extract<15:8>(v6422)
  t733 = extract<63:56>(v5958)
  t734 = extract<55:48>(v5958)
  t735 = extract<47:40>(v5958)
  t736 = extract<39:32>(v5958)
  t737 = extract<31:24>(v5958)
  t738 = extract<23:16>(v5958)
  t739 = extract<15:8>(v5958)
  t740 = (v6834 - v6852)
  t741 = (0x1 & ((v6764 == 1) ? 0x1 : 0x0))
  t742 = zext<?>(v6886)
  t743 = (extract<31:0>(v6884) & v6887)
  t744 = extract<63:56>(v6891)
  t745 = extract<55:48>(v6891)
  t746 = extract<47:40>(v6891)
  t747 = extract<39:32>(v6891)
  t748 = extract<31:24>(v6890)
  t749 = extract<23:16>(v6890)
  t750 = extract<15:8>(v6890)
  t751 = (extract<31:0>(v7638) & 0x1)
  t752 = extract<31:0>(v7663)
  t753 = extract<63:56>(v7781)
  t754 = extract<55:48>(v7781)
  t755 = extract<47:40>(v7781)
  t756 = extract<39:32>(v7781)
  t757 = extract<31:24>(v7781)
  t758 = extract<23:16>(v7781)
  t759 = extract<15:8>(v7781)
  t760 = extract<63:56>(v7894)
  t761 = extract<55:48>(v7894)
  t762 = extract<47:40>(v7894)
  t763 = extract<39:32>(v7894)
  t764 = extract<31:24>(v7894)
  t765 = extract<23:16>(v7894)
  t766 = extract<15:8>(v7894)
  t767 = extract<63:56>(v8037)
  t768 = extract<55:48>(v8037)
  t769 = extract<47:40>(v8037)
  t770 = extract<39:32>(v8037)
  t771 = extract<31:24>(v8037)
  t772 = extract<23:16>(v8037)
  t773 = extract<15:8>(v8037)
  t774 = extract<31:0>(v8097)
  t775 = (extract<31:0>(v8097) + zext<?>(v8123))
  t776 = (v8129 - (v8113 + zext<?>(v8147)))
  t777 = (((v3660 == 1) ? 0x1 : 0x0) & v3586)
  t778 = zext<?>(v8221)
  t779 = extract<63:56>(v8530)
  t780 = extract<55:48>(v8530)
  t781 = extract<47:40>(v8530)
  t782 = extract<39:32>(v8530)
  t783 = extract<31:24>(v8530)
  t784 = extract<23:16>(v8530)
  t785 = extract<15:8>(v8530)
  t786 = extract<63:56>(v8003)
  t787 = extract<55:48>(v8003)
  t788 = extract<47:40>(v8003)
  t789 = extract<39:32>(v8003)
  t790 = extract<31:24>(v8003)
  t791 = extract<23:16>(v8003)
  t792 = extract<15:8>(v8003)
  t793 = extract<63:56>(v8554)
  t794 = extract<55:48>(v8554)
  t795 = extract<47:40>(v8554)
  t796 = extract<39:32>(v8554)
  t797 = extract<31:24>(v8554)
  t798 = extract<23:16>(v8554)
  t799 = extract<15:8>(v8554)
  t800 = extract<63:56>(v8198)
  t801 = extract<55:48>(v8198)
  t802 = extract<47:40>(v8198)
  t803 = extract<39:32>(v8198)
  t804 = extract<31:24>(v8198)
  t805 = extract<23:16>(v8198)
  t806 = extract<15:8>(v8198)
  t807 = (extract<31:0>(v8607) ^ extract<31:0>(v8629))
  t808 = (0x89c4b6cf * v8678)
  t809 = (extract<31:0>(v8649) ^ extract<31:0>(v8671))
  t810 = (0xada911c7 * v8691)
  t811 = (v8699 ^ v8686)
  t812 = extract<31:0>((v8735 + v8728))
  t813 = (v8737 + 0x8cf0350f)
  t814 = (v8704 ^ 0x3bb0a0e1)
  t815 = extract<31:0>((v8735 + v8848))
  t816 = (v8855 + 0xa1af1783)
  t817 = extract<63:56>(v8991)
  t818 = extract<55:48>(v8991)
  t819 = extract<47:40>(v8991)
  t820 = extract<39:32>(v8991)
  t821 = extract<31:24>(v8991)
  t822 = extract<23:16>(v8991)
  t823 = extract<15:8>(v8991)
  t824 = extract<63:56>(v9078)
  t825 = extract<55:48>(v9078)
  t826 = extract<47:40>(v9078)
  t827 = extract<39:32>(v9078)
  t828 = extract<31:24>(v9078)
  t829 = extract<23:16>(v9078)
  t830 = extract<15:8>(v9078)
  t831 = (0x76 & extract<31:0>(v7894))
  t832 = (v9114 & 0x1)
  t833 = (v9134 | v7640)
  t834 = extract<63:56>(v9312)
  t835 = extract<55:48>(v9312)
  t836 = extract<47:40>(v9312)
  t837 = extract<39:32>(v9312)
  t838 = extract<31:24>(v9312)
  t839 = extract<23:16>(v9312)
  t840 = extract<15:8>(v9312)
  t841 = extract<63:56>(v9202)
  t842 = extract<55:48>(v9202)
  t843 = extract<47:40>(v9202)
  t844 = extract<39:32>(v9202)
  t845 = extract<31:24>(v9202)
  t846 = extract<23:16>(v9202)
  t847 = extract<15:8>(v9202)
  t848 = extract<63:56>(v9472)
  t849 = extract<55:48>(v9472)
  t850 = extract<47:40>(v9472)
  t851 = extract<39:32>(v9472)
  t852 = extract<31:24>(v9472)
  t853 = extract<23:16>(v9472)
  t854 = extract<15:8>(v9472)
  t855 = extract<7:0>(v9731)
  t856 = (0x2 * extract<7:0>(v9731))
  t857 = (0x3 * extract<7:0>(v9731))
  t858 = (0x4 * extract<7:0>(v9731))
  t859 = (0x5 * extract<7:0>(v9731))
  t860 = (0x6 * extract<7:0>(v9731))
  t861 = (0x7 * extract<7:0>(v9731))
  t862 = (0x8 * extract<7:0>(v9731))
  t863 = (0x9 * extract<7:0>(v9731))
  t864 = (0xa * extract<7:0>(v9731))
  t865 = (0xb * extract<7:0>(v9731))
  t866 = (0xc * extract<7:0>(v9731))
  t867 = (0xd * extract<7:0>(v9731))
  t868 = (0xe * extract<7:0>(v9731))
  t869 = (0xf * extract<7:0>(v9731))
  t870 = (0x10 * extract<7:0>(v9731))
  t871 = (0x11 * extract<7:0>(v9731))
  t872 = (0x12 * extract<7:0>(v9731))
  t873 = (0x13 * extract<7:0>(v9731))
  t874 = (0x14 * extract<7:0>(v9731))
  t875 = (0x15 * extract<7:0>(v9731))
  t876 = (0x16 * extract<7:0>(v9731))
  t877 = (0x17 * extract<7:0>(v9731))
  t878 = (0x18 * extract<7:0>(v9731))
  t879 = (0x19 * extract<7:0>(v9731))
  t880 = (0x1a * extract<7:0>(v9731))
  t881 = (0x1b * extract<7:0>(v9731))
  t882 = (0x1c * extract<7:0>(v9731))
  t883 = (0x1d * extract<7:0>(v9731))
  t884 = (0x1e * extract<7:0>(v9731))
  t885 = (0x1f * extract<7:0>(v9731))
  t886 = (0x20 * extract<7:0>(v9731))
  t887 = (0x21 * extract<7:0>(v9731))
  t888 = (0x22 * extract<7:0>(v9731))
  t889 = (0x23 * extract<7:0>(v9731))
  t890 = (0x24 * extract<7:0>(v9731))
  t891 = (0x25 * extract<7:0>(v9731))
  t892 = (0x26 * extract<7:0>(v9731))
  t893 = (0x27 * extract<7:0>(v9731))
  t894 = (0x28 * extract<7:0>(v9731))
  t895 = (0x29 * extract<7:0>(v9731))
  t896 = (0x2a * extract<7:0>(v9731))
  t897 = (0x2b * extract<7:0>(v9731))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140092eab: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141aa330c: mov rbp, rsp
    rbp = v2770;

    // 0x141aa3316: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141aa3322: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141aa332e: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141aa335d: mov rbx, rax
    rbx = v2849;

    // 0x141aa3360: mov eax, edx
    rax = t1;

    // 0x141aa336c: mov rsi, rax
    rsi = v2860;

    // 0x141aa336f: mov r8, rax
    r8 = v2860;

    // 0x141aa3372: xor rsi, rdx
    rsi = t2;

    // 0x141aa3375: imul rsi, rdx
    rsi = t3;

    // 0x141aa3379: mov rcx, rsi
    rcx = v2875;

    // 0x141aa337c: shr rcx, 0x3c
    rcx = t4;

    // 0x141aa3380: mov rax, rsi
    rax = v2875;

    // 0x141aa3383: shr rax, 0x20
    rax = t5;

    // 0x141aa3387: shr rax, cl
    rax = t6;

    // 0x141aa338a: xor rax, rsi
    rax = t7;

    // 0x141aa3397: mov rdi, r8
    rdi = v2866;

    // 0x141aa339a: xor rdi, rsi
    rdi = t8;

    // 0x141aa339d: imul rdi, rsi
    rdi = t9;

    // 0x141aa33a1: mov rcx, rdi
    rcx = v2922;

    // 0x141aa33a4: shr rcx, 0x3c
    rcx = t10;

    // 0x141aa33a8: mov r11, rdi
    r11 = v2922;

    // 0x141aa33ab: shr r11, 0x20
    r11 = t11;

    // 0x141aa33af: shr r11, cl
    r11 = t12;

    // 0x141aa33b2: imul rax, rdx
    rax = t13;

    // 0x141aa33b6: xor r11, rdi
    r11 = t14;

    // 0x141aa33b9: imul r11, rsi
    r11 = t15;

    // 0x141aa33bd: xor rax, r11
    rax = t16;

    // 0x141aa33cc: xor rdx, rax
    rdx = t17;

    // 0x141aa33cf: setne cl
    rcx = t18;

    // 0x141aa33e3: mov rsi, r8
    rsi = v2866;

    // 0x141aa33ea: xor rsi, rax
    rsi = t19;

    // 0x141aa33ed: imul rsi, rax
    rsi = t20;

    // 0x141aa33f1: mov rcx, rsi
    rcx = v3024;

    // 0x141aa33f4: shr rcx, 0x3c
    rcx = t21;

    // 0x141aa33f8: mov rdi, rsi
    rdi = v3024;

    // 0x141aa33fb: shr rdi, 0x20
    rdi = t22;

    // 0x141aa33ff: shr rdi, cl
    rdi = t23;

    // 0x141aa3402: xor rdi, rsi
    rdi = t24;

    // 0x141aa3405: imul rdi, rax
    rdi = t25;

    // 0x141aa3409: xor rdi, r11
    rdi = t26;

    // 0x141aa341c: xor rcx, rdi
    rcx = t27;

    // 0x141aa341f: setne al
    rax = t28;

    // 0x141aa342b: or rcx, rdx
    rcx = t29;

    // 0x141aa342e: sete al
    rax = t30;

    // 0x141aa343b: mov rsi, r8
    rsi = v2866;

    // 0x141aa343e: xor rsi, rdx
    rsi = t31;

    // 0x141aa3441: imul rsi, rdx
    rsi = t32;

    // 0x141aa3445: mov rcx, rsi
    rcx = v3138;

    // 0x141aa3448: shr rcx, 0x3c
    rcx = t33;

    // 0x141aa344c: mov rdi, rsi
    rdi = v3138;

    // 0x141aa344f: shr rdi, 0x20
    rdi = t34;

    // 0x141aa3453: shr rdi, cl
    rdi = t35;

    // 0x141aa3456: xor rdi, rsi
    rdi = t36;

    // 0x141aa3459: imul rdi, rdx
    rdi = t37;

    // 0x141aa345d: xor rdi, r11
    rdi = t38;

    // 0x141aa346f: setne dl
    rdx = t39;

    // 0x141aa347e: sete cl
    rcx = t40;

    // 0x141aa3481: and ecx, eax
    rcx = t41;

    // 0x141aa3487: imul rbx, rcx
    rbx = t42;

    // 0x141aa348b: mov r15, rbx
    r15 = v3238;

    // 0x141aa34bd: mov rbx, rcx
    rbx = v3302;

    // 0x141aa34c4: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x141aa34d6: mov rsi, r9
    rsi = v3317;

    // 0x141aa34d9: xor rsi, rdx
    rsi = t43;

    // 0x141aa34dc: imul rsi, rdx
    rsi = t44;

    // 0x141aa34e0: mov rcx, rsi
    rcx = v3330;

    // 0x141aa34e3: shr rcx, 0x3c
    rcx = t45;

    // 0x141aa34e7: mov rax, rsi
    rax = v3330;

    // 0x141aa34ea: shr rax, 0x20
    rax = t46;

    // 0x141aa34ee: shr rax, cl
    rax = t47;

    // 0x141aa34f1: xor rax, rsi
    rax = t48;

    // 0x141aa34f4: imul rax, rdx
    rax = t49;

    // 0x141aa3502: mov rsi, r9
    rsi = v3317;

    // 0x141aa3505: xor rsi, rdx
    rsi = t50;

    // 0x141aa3508: imul rsi, rdx
    rsi = t51;

    // 0x141aa350c: mov rcx, rsi
    rcx = v3381;

    // 0x141aa350f: shr rcx, 0x3c
    rcx = t52;

    // 0x141aa3513: mov rdi, rsi
    rdi = v3381;

    // 0x141aa3516: shr rdi, 0x20
    rdi = t53;

    // 0x141aa351a: shr rdi, cl
    rdi = t54;

    // 0x141aa351d: xor rdi, rsi
    rdi = t55;

    // 0x141aa3520: imul rdi, rdx
    rdi = t56;

    // 0x141aa3524: xor rdi, rax
    rdi = t57;

    // 0x141aa3531: xor rdx, rdi
    rdx = t58;

    // 0x141aa353e: mov rdi, r9
    rdi = v3317;

    // 0x141aa3545: xor rdi, rsi
    rdi = t59;

    // 0x141aa3548: imul rdi, rsi
    rdi = t60;

    // 0x141aa354c: mov rcx, rdi
    rcx = v3459;

    // 0x141aa354f: shr rcx, 0x3c
    rcx = t61;

    // 0x141aa3553: mov r8, rdi
    r8 = v3459;

    // 0x141aa3556: shr r8, 0x20
    r8 = t62;

    // 0x141aa355a: shr r8, cl
    r8 = t63;

    // 0x141aa355d: xor r8, rdi
    r8 = t64;

    // 0x141aa3560: imul r8, rsi
    r8 = t65;

    // 0x141aa3564: xor r8, rax
    r8 = t66;

    // 0x141aa3571: xor rcx, r8
    rcx = t67;

    // 0x141aa357e: sub r11, r15
    r11 = t68;

    // 0x141aa3581: imul r11, rbx
    r11 = v3525;

    // 0x141aa3592: mov r15, r14
    r15 = v2829;

    // 0x141aa35a7: or rcx, rdx
    rcx = t69;

    // 0x141aa35aa: sete sil
    rsi = t70;

    // 0x141aa35bb: xor r9, rdx
    r9 = t71;

    // 0x141aa35be: imul r9, rdx
    r9 = t72;

    // 0x141aa35c2: mov rcx, r9
    rcx = v3598;

    // 0x141aa35c5: shr rcx, 0x3c
    rcx = t73;

    // 0x141aa35c9: mov r8, r9
    r8 = v3598;

    // 0x141aa35cc: shr r8, 0x20
    r8 = t74;

    // 0x141aa35d0: shr r8, cl
    r8 = t75;

    // 0x141aa35d3: xor r8, r9
    r8 = t76;

    // 0x141aa35d6: imul r8, rdx
    r8 = t77;

    // 0x141aa35da: xor r8, rax
    r8 = t78;

    // 0x141aa35ec: sete cl
    rcx = t79;

    // 0x141aa3609: imul esi, dword ptr [rbp - 0x70]
    rsi = t80;

    // 0x141aa360d: lea edi, [rax + rsi]
    rdi = t81;

    // 0x141aa3610: add edi, 0x65d4ecd5
    rdi = t82;

    // 0x141aa3616: mov eax, edi
    rax = t82;

    // 0x141aa3618: shl eax, 0x1f
    rax = t83;

    // 0x141aa3624: mov edx, edi
    rdx = t82;

    // 0x141aa3626: shr edx, cl
    rdx = t84;

    // 0x141aa3628: or edx, eax
    rdx = t85;

    // 0x141aa363b: imul edx, eax
    rdx = t86;

    // 0x141aa3646: add eax, edx
    rax = t87;

    // 0x141aa3648: add eax, 0x7741fd15
    rax = t88;

    // 0x141aa364d: shr eax, 0x1f
    rax = t89;

    // 0x141aa3650: mov ebx, edi
    rbx = t82;

    // 0x141aa3652: and bl, al
    rbx = t90;

    // 0x141aa3654: xor bl, al
    rbx = t91;

    // 0x141aa3660: mov rax, rsi
    rax = v3698;

    // 0x141aa3663: xor rax, r10
    rax = t92;

    // 0x141aa3666: imul rax, r10
    rax = t93;

    // 0x141aa366a: mov rcx, rax
    rcx = v3854;

    // 0x141aa366d: shr rcx, 0x3c
    rcx = t94;

    // 0x141aa3671: mov rdx, rax
    rdx = v3854;

    // 0x141aa3674: shr rdx, 0x20
    rdx = t95;

    // 0x141aa3678: shr rdx, cl
    rdx = t96;

    // 0x141aa367b: xor rdx, rax
    rdx = t97;

    // 0x141aa3688: mov r8, rsi
    r8 = v3698;

    // 0x141aa368b: xor r8, r9
    r8 = t98;

    // 0x141aa368e: imul r8, r9
    r8 = t99;

    // 0x141aa3692: mov rcx, r8
    rcx = v3901;

    // 0x141aa3695: shr rcx, 0x3c
    rcx = t100;

    // 0x141aa3699: mov rax, r8
    rax = v3901;

    // 0x141aa369c: shr rax, 0x20
    rax = t101;

    // 0x141aa36a0: shr rax, cl
    rax = t102;

    // 0x141aa36a3: imul rdx, r10
    rdx = t103;

    // 0x141aa36a7: xor rax, r8
    rax = t104;

    // 0x141aa36aa: imul rax, r9
    rax = t105;

    // 0x141aa36ae: xor rax, rdx
    rax = t106;

    // 0x141aa36bb: mov r10, rsi
    r10 = v3698;

    // 0x141aa36be: xor r10, r8
    r10 = t107;

    // 0x141aa36c1: imul r10, r8
    r10 = t108;

    // 0x141aa36c5: mov rcx, r10
    rcx = v3963;

    // 0x141aa36c8: shr rcx, 0x3c
    rcx = t109;

    // 0x141aa36cc: mov r9, r10
    r9 = v3963;

    // 0x141aa36cf: shr r9, 0x20
    r9 = t110;

    // 0x141aa36d3: shr r9, cl
    r9 = t111;

    // 0x141aa36e0: xor rcx, rax
    rcx = t112;

    // 0x141aa36e3: xor r9, r10
    r9 = t113;

    // 0x141aa36e6: imul r9, r8
    r9 = t114;

    // 0x141aa36ea: xor r9, rdx
    r9 = t115;

    // 0x141aa36f7: xor r10, r9
    r10 = t116;

    // 0x141aa36fa: or r10, rcx
    r10 = t117;

    // 0x141aa3707: xor rsi, rax
    rsi = t118;

    // 0x141aa370a: imul rsi, rax
    rsi = t119;

    // 0x141aa370e: mov rcx, rsi
    rcx = v4044;

    // 0x141aa3711: shr rcx, 0x3c
    rcx = t120;

    // 0x141aa3715: mov r8, rsi
    r8 = v4044;

    // 0x141aa3718: shr r8, 0x20
    r8 = t121;

    // 0x141aa371c: shr r8, cl
    r8 = t122;

    // 0x141aa371f: xor r8, rsi
    r8 = t123;

    // 0x141aa3722: imul r8, rax
    r8 = t124;

    // 0x141aa3726: xor r8, rdx
    r8 = t125;

    // 0x141aa3733: xor rcx, r8
    rcx = t126;

    // 0x141aa3736: mov eax, dword ptr [rbp - 0x30]
    rax = t127;

    // 0x141aa3739: and eax, dword ptr [rbp - 0x2c]
    rax = t128;

    // 0x141aa373c: or rcx, r10
    rcx = t129;

    // 0x141aa373f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3238;

    // 0x141aa3743: lea rdx, [rcx + r14]
    rdx = t130;

    // 0x141aa3747: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141aa3752: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141aa375e: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141aa3770: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141aa377f: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141aa3787: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141aa3796: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141aa37a2: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x141aa37b1: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x141aa37c0: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x141aa37cf: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141aa37e9: not bl
    rbx = t131;

    // 0x141aa37eb: setne dl
    rdx = t132;

    // 0x141aa37ee: and dl, bl
    rdx = t133;

    // 0x141aa37f0: and dil, dl
    rdi = t134;

    // 0x141aa37f3: xor dil, dl
    rdi = t135;

    // 0x141aa37f6: xor dil, 1
    rdi = t136;

    // 0x141aa37fa: movzx edx, dil
    rdx = t137;

    // 0x141aa37fe: or rdx, rax
    rdx = t138;

    // 0x141aa3801: imul r15, rdx
    r15 = t139;

    // 0x141aa3805: mov r10, rdx
    r10 = v4316;

    // 0x141aa380f: add r15, r13
    r15 = t140;

    // 0x141aa381c: mov r13, qword ptr [rbp - 0x28]
    r13 = v2818;

    // 0x141aa3830: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2792;

    // 0x141aa3834: sub rdx, r15
    rdx = t141;

    // 0x141aa3837: add rax, rdx
    rax = t142;

    // 0x141aa383a: mov r8, qword ptr [rbp - 0x48]
    r8 = v3220;

    // 0x141aa383e: imul rax, r8
    rax = t143;

    // 0x141aa3849: sub rdx, r15
    rdx = t144;

    // 0x141aa384c: sub rdx, rax
    rdx = t145;

    // 0x141aa3859: add rdx, rsi
    rdx = t146;

    // 0x141aa385c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3302;

    // 0x141aa3860: imul rdx, rbx
    rdx = v4413;

    // 0x141aa3888: mov r9, rdi
    r9 = v4458;

    // 0x141aa3898: mov rdi, rcx
    rdi = v4187;

    // 0x141aa389b: sub rdi, r15
    rdi = t147;

    // 0x141aa389e: add rdi, rsi
    rdi = t148;

    // 0x141aa38a1: sub rdi, rax
    rdi = t149;

    // 0x141aa38a4: sub rdi, rdx
    rdi = t150;

    // 0x141aa38b1: add rsi, rdi
    rsi = t151;

    // 0x141aa38b4: add rax, r15
    rax = t152;

    // 0x141aa38b7: add rax, rdx
    rax = t153;

    // 0x141aa38ba: imul rsi, r9
    rsi = v4507;

    // 0x141aa38be: mov r11, r9
    r11 = v4460;

    // 0x141aa38c5: add rax, rsi
    rax = t154;

    // 0x141aa38e0: mov r15, r13
    r15 = v4350;

    // 0x141aa38e6: add rax, qword ptr [rbp - 0x68]
    rax = t155;

    // 0x141aa38f4: sub rdx, rax
    rdx = t156;

    // 0x141aa38f7: add r14, rdx
    r14 = t157;

    // 0x141aa38fa: imul r14, r10
    r14 = t158;

    // 0x141aa390b: sub rcx, rax
    rcx = t159;

    // 0x141aa390e: add rdi, rcx
    rdi = t160;

    // 0x141aa3911: sub rdi, r14
    rdi = t161;

    // 0x141aa391e: add rsi, rdi
    rsi = t162;

    // 0x141aa3928: add rdx, rdi
    rdx = t163;

    // 0x141aa3938: add rdi, rcx
    rdi = t164;

    // 0x141aa393b: imul rsi, r8
    rsi = t165;

    // 0x141aa393f: sub rdx, r14
    rdx = t166;

    // 0x141aa3942: sub rdx, rsi
    rdx = t167;

    // 0x141aa3945: imul rdx, rbx
    rdx = v4683;

    // 0x141aa3949: sub rdi, r14
    rdi = t168;

    // 0x141aa394c: sub rdi, rsi
    rdi = t169;

    // 0x141aa394f: sub rdi, rdx
    rdi = t170;

    // 0x141aa395c: add rcx, rdi
    rcx = t171;

    // 0x141aa395f: add r14, rax
    r14 = t172;

    // 0x141aa3962: add r14, rsi
    r14 = t173;

    // 0x141aa3965: add r14, rdx
    r14 = t174;

    // 0x141aa3968: imul rcx, r11
    rcx = v4721;

    // 0x141aa396c: add r14, rcx
    r14 = t175;

    // 0x141aa397a: mov rcx, r9
    rcx = v4558;

    // 0x141aa3995: mov rdx, rsi
    rdx = v4805;

    // 0x141aa39a3: add rdx, rdi
    rdx = v4818;

    // 0x141aa39b4: mov rdi, rcx
    rdi = v4832;

    // 0x141aa39bb: add rdi, rdx
    rdi = v4822;

    // 0x141aa39c1: mov r8, rsi
    r8 = v4805;

    // 0x141aa39cc: add rsi, rax
    rsi = v4853;

    // 0x141aa39d8: mov r10, r8
    r10 = v4882;

    // 0x141aa39e1: mov rax, r10
    rax = v4894;

    // 0x141aa39e4: sbb rax, rdx
    rax = v4909;

    // 0x141aa39ea: mov rax, rcx
    rax = v4832;

    // 0x141aa39f5: add rcx, rsi
    rcx = v4874;

    // 0x141aa3a01: mov rcx, rax
    rcx = v4953;

    // 0x141aa3a04: sbb rcx, r10
    rcx = v4968;

    // 0x141aa3a10: mov rcx, rsi
    rcx = v4980;

    // 0x141aa3a17: or rsi, rax
    rsi = v4988;

    // 0x141aa3a24: add rax, rsi
    rax = v5011;

    // 0x141aa3a31: add rdx, rsi
    rdx = v5021;

    // 0x141aa3a48: mov rsi, rax
    rsi = v5013;

    // 0x141aa3a4e: mov r8, rdx
    r8 = v5023;

    // 0x141aa3a8c: mov rdx, rax
    rdx = v5106;

    // 0x141aa3b66: mov rax, qword ptr [rbp - 0x80]
    rax = v4202;

    // 0x141aa3b7e: mov rcx, rax
    rcx = v5502;

    // 0x141aa3b81: mov rdi, rdx
    rdi = v5503;

    // 0x141aa3b92: mov rax, rsi
    rax = v5486;

    // 0x141aa3b98: mov r9, rax
    r9 = v5517;

    // 0x141aa3b9e: mov r11, qword ptr [rbp - 0x48]
    r11 = v3220;

    // 0x141aa3ba2: imul r8, r11
    r8 = t176;

    // 0x141aa3ba6: add r9, rcx
    r9 = v5507;

    // 0x141aa3bd8: mov rsi, r9
    rsi = v5538;

    // 0x141aa3be4: mov rcx, r9
    rcx = v5538;

    // 0x141aa3c18: mov rax, r9
    rax = v5538;

    // 0x141aa3c70: lea rax, [r8 + r13]
    rax = t177;

    // 0x141aa3c74: sub r14, r8
    r14 = t178;

    // 0x141aa3c77: imul r14, qword ptr [rbp - 0x40]
    r14 = v5904;

    // 0x141aa3c86: mov r9, qword ptr [rbp - 0x38]
    r9 = v2866;

    // 0x141aa3c8a: mov rsi, r9
    rsi = v5918;

    // 0x141aa3c8d: xor rsi, rdx
    rsi = t179;

    // 0x141aa3c90: imul rsi, rdx
    rsi = t180;

    // 0x141aa3c94: mov rcx, rsi
    rcx = v5929;

    // 0x141aa3c97: shr rcx, 0x3c
    rcx = t181;

    // 0x141aa3c9b: mov rdi, rsi
    rdi = v5929;

    // 0x141aa3c9e: shr rdi, 0x20
    rdi = t182;

    // 0x141aa3ca2: shr rdi, cl
    rdi = t183;

    // 0x141aa3ca5: add r14, rax
    r14 = t184;

    // 0x141aa3ca8: xor rdi, rsi
    rdi = t185;

    // 0x141aa3cab: imul rdi, rdx
    rdi = t186;

    // 0x141aa3caf: xor rdi, qword ptr [rbp - 0x18]
    rdi = t187;

    // 0x141aa3cbd: add rax, rdi
    rax = t188;

    // 0x141aa3cc0: imul rax, r11
    rax = t189;

    // 0x141aa3cc4: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2818;

    // 0x141aa3cdb: sub rsi, rax
    rsi = t190;

    // 0x141aa3cde: imul rsi, rcx
    rsi = v6022;

    // 0x141aa3ce2: add rsi, rax
    rsi = t191;

    // 0x141aa3ce5: mov r11, rsi
    r11 = v6034;

    // 0x141aa3cfd: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2805;

    // 0x141aa3d01: imul ecx, edx
    rcx = t192;

    // 0x141aa3d04: lea esi, [rax + rcx]
    rsi = t193;

    // 0x141aa3d07: add esi, 0xa3261190
    rsi = t194;

    // 0x141aa3d0d: shr esi, 0x1f
    rsi = t195;

    // 0x141aa3d10: mov eax, edx
    rax = t196;

    // 0x141aa3d12: shr eax, 0x1f
    rax = t197;

    // 0x141aa3d1f: mov r10, r9
    r10 = v5918;

    // 0x141aa3d22: xor r10, r8
    r10 = t198;

    // 0x141aa3d25: imul r10, r8
    r10 = t199;

    // 0x141aa3d29: mov rcx, r10
    rcx = v6119;

    // 0x141aa3d2c: shr rcx, 0x3c
    rcx = t200;

    // 0x141aa3d30: mov rdi, r10
    rdi = v6119;

    // 0x141aa3d33: shr rdi, 0x20
    rdi = t201;

    // 0x141aa3d37: shr rdi, cl
    rdi = t202;

    // 0x141aa3d3a: mov edx, eax
    rdx = t197;

    // 0x141aa3d3c: and dl, sil
    rdx = t203;

    // 0x141aa3d3f: xor dl, sil
    rdx = t204;

    // 0x141aa3d42: xor rdi, r10
    rdi = t205;

    // 0x141aa3d45: imul rdi, r8
    rdi = t206;

    // 0x141aa3d53: mov r10, r9
    r10 = v5918;

    // 0x141aa3d56: xor r10, r8
    r10 = t207;

    // 0x141aa3d59: imul r10, r8
    r10 = t208;

    // 0x141aa3d5d: mov rcx, r10
    rcx = v6186;

    // 0x141aa3d60: shr rcx, 0x3c
    rcx = t209;

    // 0x141aa3d64: mov rsi, r10
    rsi = v6186;

    // 0x141aa3d67: shr rsi, 0x20
    rsi = t210;

    // 0x141aa3d6b: shr rsi, cl
    rsi = t211;

    // 0x141aa3d6e: xor rsi, r10
    rsi = t212;

    // 0x141aa3d71: imul rsi, r8
    rsi = t213;

    // 0x141aa3d75: xor rdi, rsi
    rdi = t214;

    // 0x141aa3d82: mov r15, r9
    r15 = v5918;

    // 0x141aa3d85: xor r15, r10
    r15 = t215;

    // 0x141aa3d88: imul r15, r10
    r15 = t216;

    // 0x141aa3d8c: mov rcx, r15
    rcx = v6244;

    // 0x141aa3d8f: shr rcx, 0x3c
    rcx = t217;

    // 0x141aa3d93: mov r8, r15
    r8 = v6244;

    // 0x141aa3d96: shr r8, 0x20
    r8 = t218;

    // 0x141aa3d9a: shr r8, cl
    r8 = t219;

    // 0x141aa3da7: xor r13, rdi
    r13 = t220;

    // 0x141aa3daa: xor r8, r15
    r8 = t221;

    // 0x141aa3dad: imul r8, r10
    r8 = t222;

    // 0x141aa3db1: xor r8, rsi
    r8 = t223;

    // 0x141aa3dbe: xor r9, rdi
    r9 = t224;

    // 0x141aa3dc1: imul r9, rdi
    r9 = t225;

    // 0x141aa3dc5: mov rcx, r9
    rcx = v6309;

    // 0x141aa3dc8: shr rcx, 0x3c
    rcx = t226;

    // 0x141aa3dcc: mov r10, r9
    r10 = v6309;

    // 0x141aa3dcf: shr r10, 0x20
    r10 = t227;

    // 0x141aa3dd3: shr r10, cl
    r10 = t228;

    // 0x141aa3de0: xor rcx, r8
    rcx = t229;

    // 0x141aa3de3: or rcx, r13
    rcx = t230;

    // 0x141aa3de6: xor r10, r9
    r10 = t231;

    // 0x141aa3de9: imul r10, rdi
    r10 = t232;

    // 0x141aa3ded: xor r10, rsi
    r10 = t233;

    // 0x141aa3dfa: xor rsi, r10
    rsi = t234;

    // 0x141aa3dfd: xor dl, 1
    rdx = t235;

    // 0x141aa3e00: or rsi, rcx
    rsi = t236;

    // 0x141aa3e03: setne cl
    rcx = t237;

    // 0x141aa3e06: and cl, dl
    rcx = t238;

    // 0x141aa3e08: and al, cl
    rax = t239;

    // 0x141aa3e0a: xor al, cl
    rax = t240;

    // 0x141aa3e0c: movzx ecx, al
    rcx = t241;

    // 0x141aa3e0f: and ecx, dword ptr [rbp - 0x90]
    rcx = t242;

    // 0x141aa3e1f: mov rax, rcx
    rax = v6423;

    // 0x141aa3e22: mov r9, rcx
    r9 = v6423;

    // 0x141aa3e25: xor rax, rsi
    rax = t243;

    // 0x141aa3e28: imul rax, rsi
    rax = t244;

    // 0x141aa3e2c: mov rcx, rax
    rcx = v6443;

    // 0x141aa3e2f: shr rcx, 0x3c
    rcx = t245;

    // 0x141aa3e33: mov rdx, rax
    rdx = v6443;

    // 0x141aa3e36: shr rdx, 0x20
    rdx = t246;

    // 0x141aa3e3a: shr rdx, cl
    rdx = t247;

    // 0x141aa3e3d: xor rdx, rax
    rdx = t248;

    // 0x141aa3e4a: mov r8, r9
    r8 = v6434;

    // 0x141aa3e4d: xor r8, rdi
    r8 = t249;

    // 0x141aa3e50: imul r8, rdi
    r8 = t250;

    // 0x141aa3e54: mov rcx, r8
    rcx = v6490;

    // 0x141aa3e57: shr rcx, 0x3c
    rcx = t251;

    // 0x141aa3e5b: mov rax, r8
    rax = v6490;

    // 0x141aa3e5e: shr rax, 0x20
    rax = t252;

    // 0x141aa3e62: shr rax, cl
    rax = t253;

    // 0x141aa3e65: imul rdx, rsi
    rdx = t254;

    // 0x141aa3e69: xor rax, r8
    rax = t255;

    // 0x141aa3e6c: imul rax, rdi
    rax = t256;

    // 0x141aa3e70: mov rcx, rdx
    rcx = v6519;

    // 0x141aa3e73: xor rcx, rax
    rcx = t257;

    // 0x141aa3e7d: sub rcx, r11
    rcx = t258;

    // 0x141aa3e8a: add rdx, rcx
    rdx = t259;

    // 0x141aa3e8d: mov r13, rdx
    r13 = v6564;

    // 0x141aa3e9a: mov r8, r9
    r8 = v6434;

    // 0x141aa3e9d: xor r8, rdi
    r8 = t260;

    // 0x141aa3ea0: imul r8, rdi
    r8 = t261;

    // 0x141aa3ea4: mov rcx, r8
    rcx = v6585;

    // 0x141aa3ea7: shr rcx, 0x3c
    rcx = t262;

    // 0x141aa3eab: mov r10, r8
    r10 = v6585;

    // 0x141aa3eae: shr r10, 0x20
    r10 = t263;

    // 0x141aa3eb2: shr r10, cl
    r10 = t264;

    // 0x141aa3eb5: xor r10, r8
    r10 = t265;

    // 0x141aa3eb8: imul r10, rdi
    r10 = t266;

    // 0x141aa3ebc: xor r10, rax
    r10 = t267;

    // 0x141aa3ecb: xor rdi, r10
    rdi = t268;

    // 0x141aa3ece: setne cl
    rcx = t269;

    // 0x141aa3ee2: mov r10, r9
    r10 = v6434;

    // 0x141aa3eec: xor r10, r8
    r10 = t270;

    // 0x141aa3eef: imul r10, r8
    r10 = t271;

    // 0x141aa3ef3: mov rcx, r10
    rcx = v6683;

    // 0x141aa3ef6: shr rcx, 0x3c
    rcx = t272;

    // 0x141aa3efa: mov r15, r10
    r15 = v6683;

    // 0x141aa3efd: shr r15, 0x20
    r15 = t273;

    // 0x141aa3f01: shr r15, cl
    r15 = t274;

    // 0x141aa3f04: xor r15, r10
    r15 = t275;

    // 0x141aa3f07: imul r15, r8
    r15 = t276;

    // 0x141aa3f0b: xor r15, rax
    r15 = t277;

    // 0x141aa3f1a: xor rcx, r15
    rcx = t278;

    // 0x141aa3f1d: setne dl
    rdx = t279;

    // 0x141aa3f27: or rcx, rdi
    rcx = t280;

    // 0x141aa3f2a: sete dil
    rdi = t281;

    // 0x141aa3f38: mov r10, r9
    r10 = v6434;

    // 0x141aa3f3b: xor r10, r8
    r10 = t282;

    // 0x141aa3f3e: imul r10, r8
    r10 = t283;

    // 0x141aa3f42: mov rcx, r10
    rcx = v6779;

    // 0x141aa3f45: shr rcx, 0x3c
    rcx = t284;

    // 0x141aa3f49: mov r15, r10
    r15 = v6779;

    // 0x141aa3f4c: shr r15, 0x20
    r15 = t285;

    // 0x141aa3f50: shr r15, cl
    r15 = t286;

    // 0x141aa3f5d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4757;

    // 0x141aa3f65: xor r15, r10
    r15 = t287;

    // 0x141aa3f68: imul r15, r8
    r15 = t288;

    // 0x141aa3f6c: xor r15, rax
    r15 = t289;

    // 0x141aa3f6f: mov r9, qword ptr [rbp - 0x10]
    r9 = v3302;

    // 0x141aa3f76: and al, dil
    rax = t290;

    // 0x141aa3f88: setne dl
    rdx = t291;

    // 0x141aa3f94: sete cl
    rcx = t292;

    // 0x141aa3f97: movzx eax, al
    rax = t293;

    // 0x141aa3f9a: and ecx, eax
    rcx = t294;

    // 0x141aa3f9c: mov rsi, rcx
    rsi = v6891;

    // 0x141aa3fb0: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4161;

    // 0x141aa3fb4: mov r8, rdx
    r8 = v6913;

    // 0x141aa3fbe: mov rcx, r8
    rcx = v6924;

    // 0x141aa3fc5: mov rax, r8
    rax = v6924;

    // 0x141aa3fdc: mov r14, rdx
    r14 = v6913;

    // 0x141aa3fe6: mov rcx, r14
    rcx = v6971;

    // 0x141aa3fed: mov r8, r14
    r8 = v6971;

    // 0x141aa400f: mov r10, rdx
    r10 = v6913;

    // 0x141aa4019: mov rcx, r10
    rcx = v7033;

    // 0x141aa4020: mov r14, r10
    r14 = v7033;

    // 0x141aa405b: mov r10, rdx
    r10 = v6913;

    // 0x141aa4065: mov rcx, r10
    rcx = v7116;

    // 0x141aa406c: mov r14, r10
    r14 = v7116;

    // 0x141aa408d: imul r13, rsi
    r13 = t295;

    // 0x141aa40ac: mov rcx, rdx
    rcx = v7201;

    // 0x141aa40b3: mov r8, rdx
    r8 = v7201;

    // 0x141aa40ce: mov rdi, r8
    rdi = v7248;

    // 0x141aa40d1: mov r9, r11
    r9 = v6042;

    // 0x141aa40d4: sub rdi, r11
    rdi = t296;

    // 0x141aa40d7: sub rdi, r13
    rdi = t297;

    // 0x141aa40da: mov r11, r13
    r11 = v7172;

    // 0x141aa40e7: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4174;

    // 0x141aa40ee: mov r15, rdx
    r15 = v7290;

    // 0x141aa40f1: xor r15, r8
    r15 = t298;

    // 0x141aa40f4: imul r15, r8
    r15 = t299;

    // 0x141aa40f8: mov rcx, r15
    rcx = v7301;

    // 0x141aa40fb: shr rcx, 0x3c
    rcx = t300;

    // 0x141aa40ff: mov r10, r15
    r10 = v7301;

    // 0x141aa4102: shr r10, 0x20
    r10 = t301;

    // 0x141aa4106: shr r10, cl
    r10 = t302;

    // 0x141aa4113: add rbx, rdi
    rbx = t303;

    // 0x141aa4116: xor r10, r15
    r10 = t304;

    // 0x141aa4119: imul r10, r8
    r10 = t305;

    // 0x141aa4127: mov r8, rdx
    r8 = v7290;

    // 0x141aa412a: xor r8, rdi
    r8 = t306;

    // 0x141aa412d: imul r8, rdi
    r8 = t307;

    // 0x141aa4131: mov rcx, r8
    rcx = v7362;

    // 0x141aa4134: shr rcx, 0x3c
    rcx = t308;

    // 0x141aa4138: mov r15, r8
    r15 = v7362;

    // 0x141aa413b: shr r15, 0x20
    r15 = t309;

    // 0x141aa413f: shr r15, cl
    r15 = t310;

    // 0x141aa4142: xor r15, r8
    r15 = t311;

    // 0x141aa4145: imul r15, rdi
    r15 = t312;

    // 0x141aa4149: xor r15, r10
    r15 = t313;

    // 0x141aa4156: xor rdi, r15
    rdi = t314;

    // 0x141aa4163: mov r13, rdx
    r13 = v7290;

    // 0x141aa4166: xor r13, r15
    r13 = t315;

    // 0x141aa4169: imul r13, r15
    r13 = t316;

    // 0x141aa416d: mov rcx, r13
    rcx = v7429;

    // 0x141aa4170: shr rcx, 0x3c
    rcx = t317;

    // 0x141aa4174: mov r8, r13
    r8 = v7429;

    // 0x141aa4177: shr r8, 0x20
    r8 = t318;

    // 0x141aa417b: shr r8, cl
    r8 = t319;

    // 0x141aa417e: xor r8, r13
    r8 = t320;

    // 0x141aa4181: imul r8, r15
    r8 = t321;

    // 0x141aa4185: xor r8, r10
    r8 = t322;

    // 0x141aa4192: mov rax, rdx
    rax = v7290;

    // 0x141aa4195: xor rax, r15
    rax = t323;

    // 0x141aa4198: imul rax, r15
    rax = t324;

    // 0x141aa419c: mov rcx, rax
    rcx = v7487;

    // 0x141aa419f: shr rcx, 0x3c
    rcx = t325;

    // 0x141aa41a3: mov r13, rax
    r13 = v7487;

    // 0x141aa41a6: shr r13, 0x20
    r13 = t326;

    // 0x141aa41aa: shr r13, cl
    r13 = t327;

    // 0x141aa41b7: xor rcx, r8
    rcx = t328;

    // 0x141aa41ba: or rcx, rdi
    rcx = t329;

    // 0x141aa41bd: xor r13, rax
    r13 = t330;

    // 0x141aa41c0: imul r13, r15
    r13 = t331;

    // 0x141aa41c4: xor r13, r10
    r13 = t332;

    // 0x141aa41d1: xor rax, r13
    rax = t333;

    // 0x141aa41df: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4460;

    // 0x141aa41e6: mov r14, qword ptr [rbp - 0x28]
    r14 = v2818;

    // 0x141aa41ed: lea r8, [r11 + rbx]
    r8 = v7286;

    // 0x141aa41f1: add r8, r9
    r8 = t334;

    // 0x141aa41fe: sub rdi, r8
    rdi = t335;

    // 0x141aa4209: imul rdi, r15
    rdi = v7599;

    // 0x141aa4210: or rax, rcx
    rax = t336;

    // 0x141aa4213: sete r15b
    r15 = t337;

    // 0x141aa4217: and r15d, esi
    r15 = t338;

    // 0x141aa4224: xor rdx, rsi
    rdx = t339;

    // 0x141aa4227: imul rdx, rsi
    rdx = t340;

    // 0x141aa422b: mov rax, rdx
    rax = v7657;

    // 0x141aa422e: shr rax, 0x3c
    rax = t341;

    // 0x141aa4232: mov r13, rdx
    r13 = v7657;

    // 0x141aa4235: shr r13, 0x20
    r13 = t342;

    // 0x141aa4239: mov ecx, eax
    rcx = t343;

    // 0x141aa423b: shr r13, cl
    r13 = t344;

    // 0x141aa423e: xor r13, rdx
    r13 = t345;

    // 0x141aa4241: imul r13, rsi
    r13 = t346;

    // 0x141aa4245: xor r13, r10
    r13 = t347;

    // 0x141aa4248: mov rax, r13
    rax = v7700;

    // 0x141aa424b: sub rax, r9
    rax = t348;

    // 0x141aa424e: sub rax, r11
    rax = t349;

    // 0x141aa4251: sub rax, rbx
    rax = v7717;

    // 0x141aa4254: sub rax, rdi
    rax = t350;

    // 0x141aa4261: add rcx, rax
    rcx = t351;

    // 0x141aa4264: add r8, qword ptr [rbp - 0x98]
    r8 = t352;

    // 0x141aa426b: add r8, rdi
    r8 = t353;

    // 0x141aa4278: add rax, r8
    rax = t354;

    // 0x141aa427b: imul rcx, r15
    rcx = t355;

    // 0x141aa427f: add rax, rcx
    rax = t356;

    // 0x141aa4286: mov rax, qword ptr [rbp - 0x118]
    rax = v3098;

    // 0x141aa428d: or rax, qword ptr [rbp - 0x120]
    rax = t357;

    // 0x141aa4294: mov rsi, r14
    rsi = v7578;

    // 0x141aa429f: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4267;

    // 0x141aa42a6: mov r10, r9
    r10 = v7828;

    // 0x141aa42ac: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3202;

    // 0x141aa42b3: or rcx, rax
    rcx = t358;

    // 0x141aa42b6: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4135;

    // 0x141aa42bd: sub r8, r10
    r8 = v7848;

    // 0x141aa42c0: or r12, qword ptr [rbp - 0x18]
    r12 = v6002;

    // 0x141aa42c4: mov r14, qword ptr [rbp - 0x38]
    r14 = v7607;

    // 0x141aa42c8: mov rax, r14
    rax = v7865;

    // 0x141aa42cb: or rax, r15
    rax = t359;

    // 0x141aa42ce: or rax, r12
    rax = t360;

    // 0x141aa42d1: or r12, rcx
    r12 = t361;

    // 0x141aa42d4: mov rdi, rcx
    rdi = v7841;

    // 0x141aa42d7: mov r11, qword ptr [rbp - 0xb0]
    r11 = v6891;

    // 0x141aa42de: or r12, r11
    r12 = t362;

    // 0x141aa42e5: imul r12, r8
    r12 = t363;

    // 0x141aa42fa: sub rdx, r10
    rdx = v7925;

    // 0x141aa42fd: sub rdx, r12
    rdx = t364;

    // 0x141aa430a: add rsi, rdx
    rsi = t365;

    // 0x141aa430d: lea rdx, [r12 + r10]
    rdx = v7912;

    // 0x141aa4311: sub r8, r12
    r8 = t366;

    // 0x141aa4314: mov rcx, r8
    rcx = v7961;

    // 0x141aa4317: imul rsi, r14
    rsi = v7951;

    // 0x141aa431b: add rdx, rsi
    rdx = t367;

    // 0x141aa431e: sub rcx, rsi
    rcx = t368;

    // 0x141aa4321: imul rcx, r15
    rcx = t369;

    // 0x141aa4325: add rcx, rdx
    rcx = t370;

    // 0x141aa4328: mov rbx, rcx
    rbx = v7995;

    // 0x141aa432b: or rax, rdi
    rax = t371;

    // 0x141aa432e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4148;

    // 0x141aa4332: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4228;

    // 0x141aa4339: sub rcx, rdx
    rcx = t372;

    // 0x141aa433c: or rax, r11
    rax = t373;

    // 0x141aa433f: mov r14, r11
    r14 = v7892;

    // 0x141aa4342: imul rcx, rax
    rcx = t374;

    // 0x141aa4346: add rcx, rdx
    rcx = t375;

    // 0x141aa434d: mov rcx, r9
    rcx = v7828;

    // 0x141aa4350: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4241;

    // 0x141aa4357: or rcx, r8
    rcx = v8058;

    // 0x141aa435a: lea rdx, [r9 + r8]
    rdx = v8058;

    // 0x141aa435e: mov rsi, rdx
    rsi = v8067;

    // 0x141aa4364: mov rcx, r9
    rcx = v7828;

    // 0x141aa4374: and rsi, r10
    rsi = t376;

    // 0x141aa4377: shr r8, 0x25
    r8 = t377;

    // 0x141aa4382: or edi, r8d
    rdi = t378;

    // 0x141aa4388: adc r9d, r8d
    r9 = t379;

    // 0x141aa4391: sbb r9d, edi
    r9 = t380;

    // 0x141aa4394: shl r9, 0x25
    r9 = t381;

    // 0x141aa4398: or r9, rdx
    r9 = v8162;

    // 0x141aa439b: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4189;

    // 0x141aa43a2: sub rcx, r9
    rcx = t382;

    // 0x141aa43a5: imul rcx, rax
    rcx = t383;

    // 0x141aa43a9: add rcx, r9
    rcx = t384;

    // 0x141aa43ac: mov r12, rcx
    r12 = v8190;

    // 0x141aa43af: mov ecx, dword ptr [rbp - 0x2c]
    rcx = t385;

    // 0x141aa43b2: and cl, byte ptr [rbp - 0x30]
    rcx = t386;

    // 0x141aa43b5: mov r9, qword ptr [rbp - 0x80]
    r9 = v4202;

    // 0x141aa43b9: mov rax, r9
    rax = v8210;

    // 0x141aa43c2: movzx edx, cl
    rdx = t387;

    // 0x141aa43c5: or rdx, rax
    rdx = v8223;

    // 0x141aa43d2: mov r8, qword ptr [rbp - 0x88]
    r8 = v4558;

    // 0x141aa43d9: mov rdi, r8
    rdi = v8234;

    // 0x141aa43dc: xor rdi, rax
    rdi = v8232;

    // 0x141aa43e3: mov rcx, rdi
    rcx = v8245;

    // 0x141aa43ea: mov rsi, rdi
    rsi = v8245;

    // 0x141aa43fe: imul r10, rdx
    r10 = t388;

    // 0x141aa4413: mov rdi, r8
    rdi = v8234;

    // 0x141aa4416: xor rdi, rdx
    rdi = v8291;

    // 0x141aa441d: mov rcx, rdi
    rcx = v8302;

    // 0x141aa4424: mov rax, rdi
    rax = v8302;

    // 0x141aa4442: mov rdi, r8
    rdi = v8234;

    // 0x141aa4445: mov r11, r8
    r11 = v8234;

    // 0x141aa4448: xor rdi, rdx
    rdi = v8349;

    // 0x141aa444f: mov rcx, rdi
    rcx = v8362;

    // 0x141aa4456: mov r8, rdi
    r8 = v8362;

    // 0x141aa448e: add r10, rsi
    r10 = t389;

    // 0x141aa44a4: mov r8, r11
    r8 = v8353;

    // 0x141aa44a7: xor r8, rdx
    r8 = v8453;

    // 0x141aa44ae: mov rcx, r8
    rcx = v8464;

    // 0x141aa44b5: mov r11, r8
    r11 = v8464;

    // 0x141aa44d8: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2673;

    // 0x141aa44dc: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7781;

    // 0x141aa44e7: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8037;

    // 0x141aa44fb: or rax, qword ptr [rbp - 0x108]
    rax = v4316;

    // 0x141aa450c: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v6434;

    // 0x141aa4513: mov r8, rbx
    r8 = v8596;

    // 0x141aa4516: xor r8, rdi
    r8 = t390;

    // 0x141aa4519: imul r8, rdi
    r8 = t391;

    // 0x141aa451d: mov rcx, r8
    rcx = v8607;

    // 0x141aa4520: shr rcx, 0x3c
    rcx = t392;

    // 0x141aa4524: mov rdx, r8
    rdx = v8607;

    // 0x141aa4527: shr rdx, 0x20
    rdx = t393;

    // 0x141aa452b: shr rdx, cl
    rdx = t394;

    // 0x141aa452e: imul rax, r10
    rax = t395;

    // 0x141aa453c: xor rbx, r10
    rbx = t396;

    // 0x141aa453f: imul rbx, r10
    rbx = t397;

    // 0x141aa4543: mov rcx, rbx
    rcx = v8649;

    // 0x141aa4546: shr rcx, 0x3c
    rcx = t398;

    // 0x141aa454a: mov r11, rbx
    r11 = v8649;

    // 0x141aa454d: shr r11, 0x20
    r11 = t399;

    // 0x141aa4551: shr r11, cl
    r11 = t400;

    // 0x141aa4554: xor r8d, edx
    r8 = t401;

    // 0x141aa4557: imul edi, r8d
    rdi = t402;

    // 0x141aa455b: xor ebx, r11d
    rbx = t403;

    // 0x141aa455e: imul r10d, ebx
    r10 = t404;

    // 0x141aa4562: xor r10d, edi
    r10 = t405;

    // 0x141aa4565: sub r9, rax
    r9 = t406;

    // 0x141aa4568: lea rcx, [r9 + rsi]
    rcx = t407;

    // 0x141aa456c: imul rcx, qword ptr [rbp - 0x48]
    rcx = t408;

    // 0x141aa4571: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2818;

    // 0x141aa457b: mov r8, qword ptr [rbp - 0x70]
    r8 = v2805;

    // 0x141aa457f: lea ebx, [r8 + rdx]
    rbx = t409;

    // 0x141aa4583: add ebx, 0x8cf0350f
    rbx = t410;

    // 0x141aa4593: imul rdx, rbx
    rdx = t411;

    // 0x141aa4597: lea rdi, [rax + rcx]
    rdi = t412;

    // 0x141aa459b: sub rdx, rdi
    rdx = t413;

    // 0x141aa459e: add rdx, rsi
    rdx = t414;

    // 0x141aa45a1: imul rdx, qword ptr [rbp - 0x18]
    rdx = v8765;

    // 0x141aa45a6: sub rsi, rdx
    rsi = t415;

    // 0x141aa45a9: mov r11, qword ptr [rbp - 0x68]
    r11 = v5876;

    // 0x141aa45ad: add r11, rsi
    r11 = t416;

    // 0x141aa45b0: sub r11, rax
    r11 = t417;

    // 0x141aa45b3: mov rax, r11
    rax = v8795;

    // 0x141aa45b6: mov r11, rsi
    r11 = v8777;

    // 0x141aa45b9: add rsi, r9
    rsi = t418;

    // 0x141aa45bc: sub rax, rcx
    rax = t419;

    // 0x141aa45bf: sub rsi, rcx
    rsi = t420;

    // 0x141aa45c2: sub r11, rdi
    r11 = t421;

    // 0x141aa45c5: add rdx, rdi
    rdx = t422;

    // 0x141aa45c8: xor r10d, 0x3bb0a0e1
    r10 = t423;

    // 0x141aa45cf: lea r9d, [r8 + r10]
    r9 = t424;

    // 0x141aa45d3: add r9d, 0xa1af1783
    r9 = t425;

    // 0x141aa45e4: imul rcx, r9
    rcx = t426;

    // 0x141aa45e8: add rcx, r11
    rcx = t427;

    // 0x141aa45eb: imul rcx, r14
    rcx = t428;

    // 0x141aa45ef: add r11, r9
    r11 = t429;

    // 0x141aa45f2: sub r11, rcx
    r11 = t430;

    // 0x141aa45f5: sub rax, rcx
    rax = t431;

    // 0x141aa45f8: sub rsi, rcx
    rsi = t432;

    // 0x141aa45fb: add rdx, rcx
    rdx = t433;

    // 0x141aa45fe: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v7230;

    // 0x141aa4609: sub rax, r11
    rax = v8901;

    // 0x141aa460c: sub rsi, r11
    rsi = v8909;

    // 0x141aa460f: add rdx, r11
    rdx = v8917;

    // 0x141aa4612: mov r12, qword ptr [rbp - 0x38]
    r12 = v7607;

    // 0x141aa4616: imul rax, r12
    rax = v8931;

    // 0x141aa461a: sub rsi, rax
    rsi = t434;

    // 0x141aa461d: add rdx, rax
    rdx = t435;

    // 0x141aa462a: add rcx, rdx
    rcx = t436;

    // 0x141aa462d: imul rsi, r15
    rsi = t437;

    // 0x141aa4631: add rcx, rsi
    rcx = t438;

    // 0x141aa4634: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2673;

    // 0x141aa463f: mov rax, qword ptr [rbp - 0xc0]
    rax = v6746;

    // 0x141aa4646: or rax, qword ptr [rbp - 0x58]
    rax = t439;

    // 0x141aa464a: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3272;

    // 0x141aa4651: or rcx, r12
    rcx = v8955;

    // 0x141aa4654: or rcx, r15
    rcx = t440;

    // 0x141aa4657: or rcx, rdi
    rcx = v9030;

    // 0x141aa465a: mov r11, rdi
    r11 = v8925;

    // 0x141aa465d: or rcx, qword ptr [rbp - 0xc8]
    rcx = t441;

    // 0x141aa4664: or rcx, rax
    rcx = t442;

    // 0x141aa4667: mov rdx, rcx
    rdx = v9053;

    // 0x141aa4674: imul rcx, rdx
    rcx = t443;

    // 0x141aa4682: add rdx, rcx
    rdx = t444;

    // 0x141aa4685: imul rdx, qword ptr [rbp - 0x90]
    rdx = t445;

    // 0x141aa4694: mov rax, rsi
    rax = v8999;

    // 0x141aa46a1: imul rdx, rbx
    rdx = t446;

    // 0x141aa46a5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2818;

    // 0x141aa46b1: and ecx, dword ptr [rbp - 0x40]
    rcx = t447;

    // 0x141aa46b4: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4254;

    // 0x141aa46bb: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4558;

    // 0x141aa46c2: sub rsi, rdi
    rsi = v9122;

    // 0x141aa46c5: and ecx, 1
    rcx = t448;

    // 0x141aa46c8: or ecx, r15d
    rcx = t449;

    // 0x141aa46cb: imul rcx, rsi
    rcx = t450;

    // 0x141aa46cf: sub rdx, r8
    rdx = t451;

    // 0x141aa46d2: mov r10, qword ptr [rbp - 0x18]
    r10 = v6002;

    // 0x141aa46d6: imul rdx, r10
    rdx = v9154;

    // 0x141aa46da: add r8, rdx
    r8 = t452;

    // 0x141aa46e7: imul rsi, r9
    rsi = t453;

    // 0x141aa46eb: sub rsi, r8
    rsi = t454;

    // 0x141aa46ee: imul rsi, r14
    rsi = t455;

    // 0x141aa46f2: sub r9, r8
    r9 = t456;

    // 0x141aa46f5: add rcx, rdi
    rcx = v9150;

    // 0x141aa46f8: sub rdi, r8
    rdi = t457;

    // 0x141aa46fb: add r8, rsi
    r8 = t458;

    // 0x141aa46fe: sub r9, rsi
    r9 = t459;

    // 0x141aa4701: sub rdi, rsi
    rdi = t460;

    // 0x141aa4704: add rsi, rdx
    rsi = t461;

    // 0x141aa470b: add r8, r9
    r8 = v9218;

    // 0x141aa470e: sub rdi, r9
    rdi = v9234;

    // 0x141aa4711: add rsi, r9
    rsi = v9242;

    // 0x141aa4714: mov r9, r12
    r9 = v8955;

    // 0x141aa4717: imul rdi, r12
    rdi = v9262;

    // 0x141aa471b: add r8, rdi
    r8 = t462;

    // 0x141aa471e: add rsi, rdi
    rsi = t463;

    // 0x141aa4721: neg rsi
    rsi = t464;

    // 0x141aa4724: imul rsi, r15
    rsi = t465;

    // 0x141aa4728: add rsi, r8
    rsi = t466;

    // 0x141aa472b: mov r12, rax
    r12 = v9093;

    // 0x141aa4746: imul rcx, r10
    rcx = v9344;

    // 0x141aa4757: add rax, qword ptr [rbp - 0xd0]
    rax = t467;

    // 0x141aa476c: imul rax, r14
    rax = t468;

    // 0x141aa4770: sub rcx, rax
    rcx = t469;

    // 0x141aa4773: add rdx, rcx
    rdx = t470;

    // 0x141aa4776: add rcx, r13
    rcx = t471;

    // 0x141aa477d: sub rcx, rdx
    rcx = v9398;

    // 0x141aa478a: add rsi, rcx
    rsi = t472;

    // 0x141aa4797: imul rcx, r10
    rcx = v9428;

    // 0x141aa47a2: add rcx, rax
    rcx = t473;

    // 0x141aa47a5: add rcx, rdx
    rcx = v9442;

    // 0x141aa47b2: add rax, rcx
    rax = t474;

    // 0x141aa47b5: imul rsi, r15
    rsi = t475;

    // 0x141aa47b9: add rax, rsi
    rax = t476;

    // 0x141aa47ce: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3220;

    // 0x141aa47d2: imul rax, rcx
    rax = t477;

    // 0x141aa47e0: imul rdx, rcx
    rdx = t478;

    // 0x141aa47ee: add rcx, rdx
    rcx = t479;

    // 0x141aa47f1: imul rcx, r10
    rcx = v9507;

    // 0x141aa47f5: sub rdx, rcx
    rdx = t480;

    // 0x141aa4802: add rsi, rdx
    rsi = t481;

    // 0x141aa4805: imul rsi, r14
    rsi = t482;

    // 0x141aa4809: sub rdx, rsi
    rdx = t483;

    // 0x141aa4816: add rdi, rdx
    rdi = t484;

    // 0x141aa481d: sub rdx, rdi
    rdx = v9541;

    // 0x141aa482a: add r8, rdx
    r8 = t485;

    // 0x141aa482d: imul r8, r9
    r8 = v9573;

    // 0x141aa4831: sub rdx, r8
    rdx = t486;

    // 0x141aa483e: add r9, rdx
    r9 = t487;

    // 0x141aa4841: imul r9, r15
    r9 = t488;

    // 0x141aa4845: add rax, qword ptr [rbp - 0x50]
    rax = t489;

    // 0x141aa4849: add rax, rcx
    rax = t490;

    // 0x141aa484c: add rax, rsi
    rax = t491;

    // 0x141aa484f: add rax, rdi
    rax = v9623;

    // 0x141aa4852: add rax, r8
    rax = t492;

    // 0x141aa4855: add rax, r9
    rax = t493;

    // 0x141aa4862: add rcx, rax
    rcx = t494;

    // 0x141aa4865: add rcx, qword ptr [rbp - 0x10]
    rcx = t495;

    // 0x141aa4870: pop rbp
    rbp = v2057;

    // 0x140432a96: mov rsp, r12
    rsp = v9320;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8003;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8554;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v8198;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8991;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9078;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9312;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9202;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140432aa6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t496;
    *(uint8_t*)0x7fff001fee4e = t497;
    *(uint8_t*)0x7fff001fee4d = t498;
    *(uint8_t*)0x7fff001fee4c = t499;
    *(uint8_t*)0x7fff001fee4b = t500;
    *(uint8_t*)0x7fff001fee4a = t501;
    *(uint8_t*)0x7fff001fee49 = t502;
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
    *(uint8_t*)0x7fff001fee77 = t503;
    *(uint8_t*)0x7fff001fee76 = t504;
    *(uint8_t*)0x7fff001fee75 = t505;
    *(uint8_t*)0x7fff001fee74 = t506;
    *(uint8_t*)0x7fff001fee73 = t507;
    *(uint8_t*)0x7fff001fee72 = t508;
    *(uint8_t*)0x7fff001fee71 = t509;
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
    *(uint8_t*)0x7fff001fee97 = t510;
    *(uint8_t*)0x7fff001fee96 = t511;
    *(uint8_t*)0x7fff001fee95 = t512;
    *(uint8_t*)0x7fff001fee94 = t513;
    *(uint8_t*)0x7fff001fee93 = t514;
    *(uint8_t*)0x7fff001fee92 = t515;
    *(uint8_t*)0x7fff001fee91 = t516;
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
    *(uint8_t*)0x7fff001feecf = t517;
    *(uint8_t*)0x7fff001feece = t518;
    *(uint8_t*)0x7fff001feecd = t519;
    *(uint8_t*)0x7fff001feecc = t520;
    *(uint8_t*)0x7fff001feecb = t521;
    *(uint8_t*)0x7fff001feeca = t522;
    *(uint8_t*)0x7fff001feec9 = t523;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t524;
    *(uint8_t*)0x7fff001fee26 = t525;
    *(uint8_t*)0x7fff001fee25 = t526;
    *(uint8_t*)0x7fff001fee24 = t527;
    *(uint8_t*)0x7fff001fee23 = t528;
    *(uint8_t*)0x7fff001fee22 = t529;
    *(uint8_t*)0x7fff001fee21 = t530;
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
    *(uint8_t*)0x7fff001fef2f = t531;
    *(uint8_t*)0x7fff001fef2e = t532;
    *(uint8_t*)0x7fff001fef2d = t533;
    *(uint8_t*)0x7fff001fef2c = t534;
    *(uint8_t*)0x7fff001fef2b = t535;
    *(uint8_t*)0x7fff001fef2a = t536;
    *(uint8_t*)0x7fff001fef29 = t537;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t538;
    *(uint8_t*)0x7fff001fef3e = t539;
    *(uint8_t*)0x7fff001fef3d = t540;
    *(uint8_t*)0x7fff001fef3c = t541;
    *(uint8_t*)0x7fff001fef3b = t542;
    *(uint8_t*)0x7fff001fef3a = t543;
    *(uint8_t*)0x7fff001fef39 = t544;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t545;
    *(uint8_t*)0x7fff001fef46 = t546;
    *(uint8_t*)0x7fff001fef45 = t547;
    *(uint8_t*)0x7fff001fef44 = t548;
    *(uint8_t*)0x7fff001fef43 = t549;
    *(uint8_t*)0x7fff001fef42 = t550;
    *(uint8_t*)0x7fff001fef41 = t551;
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
    *(uint8_t*)0x7fff001fef67 = t552;
    *(uint8_t*)0x7fff001fef66 = t553;
    *(uint8_t*)0x7fff001fef65 = t554;
    *(uint8_t*)0x7fff001fef64 = t555;
    *(uint8_t*)0x7fff001fef63 = t556;
    *(uint8_t*)0x7fff001fef62 = t557;
    *(uint8_t*)0x7fff001fef61 = t558;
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
    *(uint8_t*)0x7fff001fef97 = t559;
    *(uint8_t*)0x7fff001fef96 = t560;
    *(uint8_t*)0x7fff001fef95 = t561;
    *(uint8_t*)0x7fff001fef94 = t562;
    *(uint8_t*)0x7fff001fef93 = t563;
    *(uint8_t*)0x7fff001fef92 = t564;
    *(uint8_t*)0x7fff001fef91 = t565;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t566;
    *(uint8_t*)0x7fff001fef9e = t567;
    *(uint8_t*)0x7fff001fef9d = t568;
    *(uint8_t*)0x7fff001fef9c = t569;
    *(uint8_t*)0x7fff001fef9b = t570;
    *(uint8_t*)0x7fff001fef9a = t571;
    *(uint8_t*)0x7fff001fef99 = t572;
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
    *(uint8_t*)0x7fff001fefb7 = t573;
    *(uint8_t*)0x7fff001fefb6 = t574;
    *(uint8_t*)0x7fff001fefb5 = t575;
    *(uint8_t*)0x7fff001fefb4 = t576;
    *(uint8_t*)0x7fff001fefb3 = t577;
    *(uint8_t*)0x7fff001fefb2 = t578;
    *(uint8_t*)0x7fff001fefb1 = t579;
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

    // 0x14044f4ff: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140092ebc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140092ecd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141aa330b: push rbp
    *(uint8_t*)0x7fff001fee37 = t552;
    *(uint8_t*)0x7fff001fee36 = t553;
    *(uint8_t*)0x7fff001fee35 = t554;
    *(uint8_t*)0x7fff001fee34 = t555;
    *(uint8_t*)0x7fff001fee33 = t556;
    *(uint8_t*)0x7fff001fee32 = t557;
    *(uint8_t*)0x7fff001fee31 = t558;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141aa331e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x3d;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x141aa332a: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t580;
    *(uint8_t*)0x7fff001fedc6 = t581;
    *(uint8_t*)0x7fff001fedc5 = t582;
    *(uint8_t*)0x7fff001fedc4 = t583;
    *(uint8_t*)0x7fff001fedc3 = t584;
    *(uint8_t*)0x7fff001fedc2 = t585;
    *(uint8_t*)0x7fff001fedc1 = t586;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x141aa3360: mov eax, edx
    *(bytes<0>*)<sym> = t587;

    // 0x141aa33d2: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2989;

    // 0x141aa33e6: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t588;
    *(uint8_t*)0x7fff001fedfe = t589;
    *(uint8_t*)0x7fff001fedfd = t590;
    *(uint8_t*)0x7fff001fedfc = t591;
    *(uint8_t*)0x7fff001fedfb = t584;
    *(uint8_t*)0x7fff001fedfa = t585;
    *(uint8_t*)0x7fff001fedf9 = t586;
    *(uint64_t*)0x7fff001fedf8 = v2866;

    // 0x141aa340c: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t592;
    *(uint8_t*)0x7fff001fee1e = t593;
    *(uint8_t*)0x7fff001fee1d = t594;
    *(uint8_t*)0x7fff001fee1c = t595;
    *(uint8_t*)0x7fff001fee1b = t596;
    *(uint8_t*)0x7fff001fee1a = t597;
    *(uint8_t*)0x7fff001fee19 = t598;
    *(uint64_t*)0x7fff001fee18 = v2962;

    // 0x141aa3422: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3098;

    // 0x141aa346c: cmp rdi, rcx
    *(bytes<0>*)<sym> = t599;

    // 0x141aa3472: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3202;

    // 0x141aa3481: and ecx, eax
    *(bytes<0>*)<sym> = t600;

    // 0x141aa3483: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t601;
    *(uint8_t*)0x7fff001fedee = t602;
    *(uint8_t*)0x7fff001feded = t603;
    *(uint8_t*)0x7fff001fedec = t604;
    *(uint8_t*)0x7fff001fedeb = t605;
    *(uint8_t*)0x7fff001fedea = t606;
    *(uint8_t*)0x7fff001fede9 = t607;
    *(uint64_t*)0x7fff001fede8 = v3220;

    // 0x141aa348e: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t608;
    *(uint8_t*)0x7fff001fee16 = t609;
    *(uint8_t*)0x7fff001fee15 = t610;
    *(uint8_t*)0x7fff001fee14 = t611;
    *(uint8_t*)0x7fff001fee13 = t612;
    *(uint8_t*)0x7fff001fee12 = t613;
    *(uint8_t*)0x7fff001fee11 = t614;
    *(uint64_t*)0x7fff001fee10 = v3238;

    // 0x141aa349e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x69a7d1b9c6f75563;

    // 0x141aa34a4: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3272;

    // 0x141aa34b7: cmp r10, rax
    *(bytes<0>*)<sym> = 0x69a7d1b9c6f75564;

    // 0x141aa34c0: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3302;

    // 0x141aa3541: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t615;
    *(uint8_t*)0x7fff001fedce = t616;
    *(uint8_t*)0x7fff001fedcd = t617;
    *(uint8_t*)0x7fff001fedcc = t618;
    *(uint8_t*)0x7fff001fedcb = t619;
    *(uint8_t*)0x7fff001fedca = t620;
    *(uint8_t*)0x7fff001fedc9 = t621;
    *(uint64_t*)0x7fff001fedc8 = v3317;

    // 0x141aa35ae: mov dword ptr [rbp - 0x30], esi
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fee00 = t622;
    *(uint32_t*)0x7fff001fee00 = t623;

    // 0x141aa35e9: cmp r8, rax
    *(bytes<0>*)<sym> = t624;

    // 0x141aa35ef: mov dword ptr [rbp - 0x2c], ecx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = t625;
    *(uint32_t*)0x7fff001fee04 = t626;

    // 0x141aa3609: imul esi, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t627;

    // 0x141aa360d: lea edi, [rax + rsi]
    *(bytes<0>*)<sym> = t628;

    // 0x141aa3610: add edi, 0x65d4ecd5
    *(bytes<0>*)<sym> = t629;

    // 0x141aa3618: shl eax, 0x1f
    *(bytes<0>*)<sym> = t630;

    // 0x141aa3626: shr edx, cl
    *(bytes<0>*)<sym> = t631;

    // 0x141aa3628: or edx, eax
    *(bytes<0>*)<sym> = t632;

    // 0x141aa362a: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0xb8;
    *(uint8_t*)0x7fff001fee0e = 0x8e;
    *(uint8_t*)0x7fff001fee0d = 0x41;
    *(uint8_t*)0x7fff001fee0c = 0xbb;
    *(uint8_t*)0x7fff001fee0b = 0xe2;
    *(uint8_t*)0x7fff001fee0a = 0x9d;
    *(uint8_t*)0x7fff001fee09 = 0x45;
    *(uint64_t*)0x7fff001fee08 = v2818;

    // 0x141aa363b: imul edx, eax
    *(bytes<0>*)<sym> = t633;

    // 0x141aa3646: add eax, edx
    *(bytes<0>*)<sym> = t634;

    // 0x141aa3648: add eax, 0x7741fd15
    *(bytes<0>*)<sym> = t635;

    // 0x141aa364d: shr eax, 0x1f
    *(bytes<0>*)<sym> = t636;

    // 0x141aa3736: mov eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t623;

    // 0x141aa3739: and eax, dword ptr [rbp - 0x2c]
    *(bytes<0>*)<sym> = t637;

    // 0x141aa374b: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xd0;
    *(uint8_t*)0x7fff001fed9e = 0xaf;
    *(uint8_t*)0x7fff001fed9d = 0x83;
    *(uint8_t*)0x7fff001fed9c = 0xd;
    *(uint8_t*)0x7fff001fed9b = 0x2a;
    *(uint8_t*)0x7fff001fed9a = 0x58;
    *(uint8_t*)0x7fff001fed99 = 0x7a;
    *(uint64_t*)0x7fff001fed98 = v4122;

    // 0x141aa3757: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t638;
    *(uint8_t*)0x7fff001fed4e = t639;
    *(uint8_t*)0x7fff001fed4d = t640;
    *(uint8_t*)0x7fff001fed4c = t641;
    *(uint8_t*)0x7fff001fed4b = t642;
    *(uint8_t*)0x7fff001fed4a = t643;
    *(uint8_t*)0x7fff001fed49 = t644;
    *(uint64_t*)0x7fff001fed48 = v4135;

    // 0x141aa3763: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t645;
    *(uint8_t*)0x7fff001fee16 = t646;
    *(uint8_t*)0x7fff001fee15 = t647;
    *(uint8_t*)0x7fff001fee14 = t648;
    *(uint8_t*)0x7fff001fee13 = t649;
    *(uint8_t*)0x7fff001fee12 = t650;
    *(uint8_t*)0x7fff001fee11 = t651;
    *(uint64_t*)0x7fff001fee10 = v4148;

    // 0x141aa376c: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4161;

    // 0x141aa3778: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t652;
    *(uint8_t*)0x7fff001fed5e = t653;
    *(uint8_t*)0x7fff001fed5d = t654;
    *(uint8_t*)0x7fff001fed5c = t655;
    *(uint8_t*)0x7fff001fed5b = t656;
    *(uint8_t*)0x7fff001fed5a = t657;
    *(uint8_t*)0x7fff001fed59 = t658;
    *(uint64_t*)0x7fff001fed58 = v4174;

    // 0x141aa378f: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t659;
    *(uint8_t*)0x7fff001fed36 = t660;
    *(uint8_t*)0x7fff001fed35 = t661;
    *(uint8_t*)0x7fff001fed34 = t662;
    *(uint8_t*)0x7fff001fed33 = t663;
    *(uint8_t*)0x7fff001fed32 = t664;
    *(uint8_t*)0x7fff001fed31 = t665;
    *(uint64_t*)0x7fff001fed30 = v4189;

    // 0x141aa379e: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4202;

    // 0x141aa37aa: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t666;
    *(uint8_t*)0x7fff001feda6 = t667;
    *(uint8_t*)0x7fff001feda5 = t668;
    *(uint8_t*)0x7fff001feda4 = t669;
    *(uint8_t*)0x7fff001feda3 = t670;
    *(uint8_t*)0x7fff001feda2 = t671;
    *(uint8_t*)0x7fff001feda1 = t672;
    *(uint64_t*)0x7fff001feda0 = v4215;

    // 0x141aa37b9: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t673;
    *(uint8_t*)0x7fff001fed46 = t674;
    *(uint8_t*)0x7fff001fed45 = t675;
    *(uint8_t*)0x7fff001fed44 = t676;
    *(uint8_t*)0x7fff001fed43 = t677;
    *(uint8_t*)0x7fff001fed42 = t678;
    *(uint8_t*)0x7fff001fed41 = t679;
    *(uint64_t*)0x7fff001fed40 = v4228;

    // 0x141aa37c8: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t680;
    *(uint8_t*)0x7fff001fed3e = t681;
    *(uint8_t*)0x7fff001fed3d = t682;
    *(uint8_t*)0x7fff001fed3c = t683;
    *(uint8_t*)0x7fff001fed3b = t684;
    *(uint8_t*)0x7fff001fed3a = t685;
    *(uint8_t*)0x7fff001fed39 = t686;
    *(uint64_t*)0x7fff001fed38 = v4241;

    // 0x141aa37d7: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t687;
    *(uint8_t*)0x7fff001fed0e = t688;
    *(uint8_t*)0x7fff001fed0d = t689;
    *(uint8_t*)0x7fff001fed0c = t690;
    *(uint8_t*)0x7fff001fed0b = t691;
    *(uint8_t*)0x7fff001fed0a = t692;
    *(uint8_t*)0x7fff001fed09 = t693;
    *(uint64_t*)0x7fff001fed08 = v4254;

    // 0x141aa37e2: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4267;

    // 0x141aa37fa: movzx edx, dil
    *(bytes<0>*)<sym> = t694;
    *(bytes<0>*)<sym> = t695;

    // 0x141aa3808: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t696;
    *(uint8_t*)0x7fff001fed2e = t697;
    *(uint8_t*)0x7fff001fed2d = t698;
    *(uint8_t*)0x7fff001fed2c = t699;
    *(uint8_t*)0x7fff001fed2b = t700;
    *(uint8_t*)0x7fff001fed2a = t701;
    *(uint8_t*)0x7fff001fed29 = t702;
    *(uint64_t*)0x7fff001fed28 = v4316;

    // 0x141aa386e: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xc47f35bae6ac6d5;

    // 0x141aa3871: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141aa3881: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xc47f35bae6ac6d6;

    // 0x141aa38c1: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4460;

    // 0x141aa396f: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t703;
    *(uint8_t*)0x7fff001fedde = t704;
    *(uint8_t*)0x7fff001feddd = t705;
    *(uint8_t*)0x7fff001feddc = t706;
    *(uint8_t*)0x7fff001feddb = t707;
    *(uint8_t*)0x7fff001fedda = t708;
    *(uint8_t*)0x7fff001fedd9 = t709;
    *(uint64_t*)0x7fff001fedd8 = v4757;

    // 0x141aa3973: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4558;

    // 0x141aa39de: cmp rsi, rax
    *(bytes<0>*)<sym> = v4874;

    // 0x141aa39fe: cmp rcx, rsi
    *(bytes<0>*)<sym> = v4937;

    // 0x141aa3a5e: cmp r8d, 0x26dde7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141aa3a95: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0xffffffeebb5c8000;

    // 0x141aa3a9f: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x9b779c000;

    // 0x141aa3aeb: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x1d2800000;

    // 0x141aa3b20: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xffffffee2d7e4740;

    // 0x141aa3b27: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xfffffff99d8dbe1a;

    // 0x141aa3bf4: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141aa3bfb: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x15ff7b11;

    // 0x141aa3c2f: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141aa3c45: cmp esi, edx
    *(bytes<0>*)<sym> = 0x1c5012d;

    // 0x141aa3c4c: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x141aa3c69: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0xa8;
    *(uint8_t*)0x7fff001fedce = 0x38;
    *(uint8_t*)0x7fff001fedcd = 0xa0;
    *(uint8_t*)0x7fff001fedcc = 0x25;
    *(uint8_t*)0x7fff001fedcb = 0xb5;
    *(uint8_t*)0x7fff001fedca = 0xff;
    *(uint8_t*)0x7fff001fedc9 = 0x7b;
    *(uint64_t*)0x7fff001fedc8 = v5876;

    // 0x141aa3ccd: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6002;

    // 0x141aa3d01: imul ecx, edx
    *(bytes<0>*)<sym> = t710;

    // 0x141aa3d04: lea esi, [rax + rcx]
    *(bytes<0>*)<sym> = t711;

    // 0x141aa3d07: add esi, 0xa3261190
    *(bytes<0>*)<sym> = t712;

    // 0x141aa3d0d: shr esi, 0x1f
    *(bytes<0>*)<sym> = t713;

    // 0x141aa3d10: mov eax, edx
    *(bytes<0>*)<sym> = t714;

    // 0x141aa3d12: shr eax, 0x1f
    *(bytes<0>*)<sym> = t715;

    // 0x141aa3e0c: movzx ecx, al
    *(bytes<0>*)<sym> = t716;
    *(bytes<0>*)<sym> = t717;

    // 0x141aa3e0f: and ecx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t718;

    // 0x141aa3e76: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t719;
    *(uint8_t*)0x7fff001fed66 = t720;
    *(uint8_t*)0x7fff001fed65 = t721;
    *(uint8_t*)0x7fff001fed64 = t722;
    *(uint8_t*)0x7fff001fed63 = t723;
    *(uint8_t*)0x7fff001fed62 = t724;
    *(uint8_t*)0x7fff001fed61 = t725;
    *(uint64_t*)0x7fff001fed60 = v6536;

    // 0x141aa3ed1: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6648;

    // 0x141aa3ee5: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t726;
    *(uint8_t*)0x7fff001fed8e = t727;
    *(uint8_t*)0x7fff001fed8d = t728;
    *(uint8_t*)0x7fff001fed8c = t729;
    *(uint8_t*)0x7fff001fed8b = t730;
    *(uint8_t*)0x7fff001fed8a = t731;
    *(uint8_t*)0x7fff001fed89 = t732;
    *(uint64_t*)0x7fff001fed88 = v6434;

    // 0x141aa3f20: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6746;

    // 0x141aa3f61: mov qword ptr [rcx + rdx], r14
    *(uint8_t*)0x7fff001ff00f = t733;
    *(uint8_t*)0x7fff001ff00e = t734;
    *(uint8_t*)0x7fff001ff00d = t735;
    *(uint8_t*)0x7fff001ff00c = t736;
    *(uint8_t*)0x7fff001ff00b = t737;
    *(uint8_t*)0x7fff001ff00a = t738;
    *(uint8_t*)0x7fff001ff009 = t739;
    *(uint64_t*)0x7fff001ff008 = v5958;

    // 0x141aa3f85: cmp r15, rcx
    *(bytes<0>*)<sym> = t740;

    // 0x141aa3f8b: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6869;

    // 0x141aa3f97: movzx eax, al
    *(bytes<0>*)<sym> = t741;
    *(bytes<0>*)<sym> = t742;

    // 0x141aa3f9a: and ecx, eax
    *(bytes<0>*)<sym> = t743;

    // 0x141aa3f9f: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t744;
    *(uint8_t*)0x7fff001fed86 = t745;
    *(uint8_t*)0x7fff001fed85 = t746;
    *(uint8_t*)0x7fff001fed84 = t747;
    *(uint8_t*)0x7fff001fed83 = t748;
    *(uint8_t*)0x7fff001fed82 = t749;
    *(uint8_t*)0x7fff001fed81 = t750;
    *(uint64_t*)0x7fff001fed80 = v6891;

    // 0x141aa40ca: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0xf8;
    *(uint8_t*)0x7fff001fedd6 = 0xff;
    *(uint8_t*)0x7fff001fedd5 = 0xb;
    *(uint8_t*)0x7fff001fedd4 = 0xd;
    *(uint8_t*)0x7fff001fedd3 = 0x89;
    *(uint8_t*)0x7fff001fedd2 = 0xbe;
    *(uint8_t*)0x7fff001fedd1 = 0x45;
    *(uint64_t*)0x7fff001fedd0 = v7248;

    // 0x141aa41d8: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7230;

    // 0x141aa4205: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7607;

    // 0x141aa4217: and r15d, esi
    *(bytes<0>*)<sym> = t751;

    // 0x141aa4239: mov ecx, eax
    *(bytes<0>*)<sym> = t752;

    // 0x141aa4282: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t753;
    *(uint8_t*)0x7fff001fee26 = t754;
    *(uint8_t*)0x7fff001fee25 = t755;
    *(uint8_t*)0x7fff001fee24 = t756;
    *(uint8_t*)0x7fff001fee23 = t757;
    *(uint8_t*)0x7fff001fee22 = t758;
    *(uint8_t*)0x7fff001fee21 = t759;
    *(uint64_t*)0x7fff001fee20 = v7781;

    // 0x141aa42e1: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t760;
    *(uint8_t*)0x7fff001fedf6 = t761;
    *(uint8_t*)0x7fff001fedf5 = t762;
    *(uint8_t*)0x7fff001fedf4 = t763;
    *(uint8_t*)0x7fff001fedf3 = t764;
    *(uint8_t*)0x7fff001fedf2 = t765;
    *(uint8_t*)0x7fff001fedf1 = t766;
    *(uint64_t*)0x7fff001fedf0 = v7894;

    // 0x141aa4349: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t767;
    *(uint8_t*)0x7fff001fee16 = t768;
    *(uint8_t*)0x7fff001fee15 = t769;
    *(uint8_t*)0x7fff001fee14 = t770;
    *(uint8_t*)0x7fff001fee13 = t771;
    *(uint8_t*)0x7fff001fee12 = t772;
    *(uint8_t*)0x7fff001fee11 = t773;
    *(uint64_t*)0x7fff001fee10 = v8037;

    // 0x141aa4382: or edi, r8d
    *(bytes<0>*)<sym> = t774;

    // 0x141aa4385: cmp rsi, rcx
    *(bytes<0>*)<sym> = v8090;

    // 0x141aa4388: adc r9d, r8d
    *(bytes<0>*)<sym> = t775;

    // 0x141aa438e: cmp rsi, rdx
    *(bytes<0>*)<sym> = v8090;

    // 0x141aa4391: sbb r9d, edi
    *(bytes<0>*)<sym> = t776;

    // 0x141aa43af: mov ecx, dword ptr [rbp - 0x2c]
    *(bytes<0>*)<sym> = t626;

    // 0x141aa43c2: movzx edx, cl
    *(bytes<0>*)<sym> = t777;
    *(bytes<0>*)<sym> = t778;

    // 0x141aa44d5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5c800720ee0fd098;

    // 0x141aa44e0: mov qword ptr [rdx], rcx
    *(uint8_t*)0x7fff001fee47 = t779;
    *(uint8_t*)0x7fff001fee46 = t780;
    *(uint8_t*)0x7fff001fee45 = t781;
    *(uint8_t*)0x7fff001fee44 = t782;
    *(uint8_t*)0x7fff001fee43 = t783;
    *(uint8_t*)0x7fff001fee42 = t784;
    *(uint8_t*)0x7fff001fee41 = t785;
    *(uint64_t*)0x7fff001fee40 = v8530;

    // 0x141aa44e3: mov qword ptr [rdx + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t786;
    *(uint8_t*)0x7fff001fee4e = t787;
    *(uint8_t*)0x7fff001fee4d = t788;
    *(uint8_t*)0x7fff001fee4c = t789;
    *(uint8_t*)0x7fff001fee4b = t790;
    *(uint8_t*)0x7fff001fee4a = t791;
    *(uint8_t*)0x7fff001fee49 = t792;
    *(uint64_t*)0x7fff001fee48 = v8003;

    // 0x141aa44eb: mov qword ptr [rdx + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t793;
    *(uint8_t*)0x7fff001fee76 = t794;
    *(uint8_t*)0x7fff001fee75 = t795;
    *(uint8_t*)0x7fff001fee74 = t796;
    *(uint8_t*)0x7fff001fee73 = t797;
    *(uint8_t*)0x7fff001fee72 = t798;
    *(uint8_t*)0x7fff001fee71 = t799;
    *(uint64_t*)0x7fff001fee70 = v8554;

    // 0x141aa44ef: mov qword ptr [rdx + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t800;
    *(uint8_t*)0x7fff001fef2e = t801;
    *(uint8_t*)0x7fff001fef2d = t802;
    *(uint8_t*)0x7fff001fef2c = t803;
    *(uint8_t*)0x7fff001fef2b = t804;
    *(uint8_t*)0x7fff001fef2a = t805;
    *(uint8_t*)0x7fff001fef29 = t806;
    *(uint64_t*)0x7fff001fef28 = v8198;

    // 0x141aa4554: xor r8d, edx
    *(bytes<0>*)<sym> = t807;

    // 0x141aa4557: imul edi, r8d
    *(bytes<0>*)<sym> = t808;

    // 0x141aa455b: xor ebx, r11d
    *(bytes<0>*)<sym> = t809;

    // 0x141aa455e: imul r10d, ebx
    *(bytes<0>*)<sym> = t810;

    // 0x141aa4562: xor r10d, edi
    *(bytes<0>*)<sym> = t811;

    // 0x141aa457f: lea ebx, [r8 + rdx]
    *(bytes<0>*)<sym> = t812;

    // 0x141aa4583: add ebx, 0x8cf0350f
    *(bytes<0>*)<sym> = t813;

    // 0x141aa45c8: xor r10d, 0x3bb0a0e1
    *(bytes<0>*)<sym> = t814;

    // 0x141aa45cf: lea r9d, [r8 + r10]
    *(bytes<0>*)<sym> = t815;

    // 0x141aa45d3: add r9d, 0xa1af1783
    *(bytes<0>*)<sym> = t816;

    // 0x141aa4638: mov qword ptr [rsi + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t817;
    *(uint8_t*)0x7fff001fef36 = t818;
    *(uint8_t*)0x7fff001fef35 = t819;
    *(uint8_t*)0x7fff001fef34 = t820;
    *(uint8_t*)0x7fff001fef33 = t821;
    *(uint8_t*)0x7fff001fef32 = t822;
    *(uint8_t*)0x7fff001fef31 = t823;
    *(uint64_t*)0x7fff001fef30 = v8991;

    // 0x141aa468d: mov qword ptr [rsi + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t824;
    *(uint8_t*)0x7fff001fef3e = t825;
    *(uint8_t*)0x7fff001fef3d = t826;
    *(uint8_t*)0x7fff001fef3c = t827;
    *(uint8_t*)0x7fff001fef3b = t828;
    *(uint8_t*)0x7fff001fef3a = t829;
    *(uint8_t*)0x7fff001fef39 = t830;
    *(uint64_t*)0x7fff001fef38 = v9078;

    // 0x141aa46b1: and ecx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t831;

    // 0x141aa46c5: and ecx, 1
    *(bytes<0>*)<sym> = t832;

    // 0x141aa46c8: or ecx, r15d
    *(bytes<0>*)<sym> = t833;

    // 0x141aa472e: mov qword ptr [rax + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t834;
    *(uint8_t*)0x7fff001fef46 = t835;
    *(uint8_t*)0x7fff001fef45 = t836;
    *(uint8_t*)0x7fff001fef44 = t837;
    *(uint8_t*)0x7fff001fef43 = t838;
    *(uint8_t*)0x7fff001fef42 = t839;
    *(uint8_t*)0x7fff001fef41 = t840;
    *(uint64_t*)0x7fff001fef40 = v9312;

    // 0x141aa4735: mov qword ptr [rax + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t841;
    *(uint8_t*)0x7fff001fefb6 = t842;
    *(uint8_t*)0x7fff001fefb5 = t843;
    *(uint8_t*)0x7fff001fefb4 = t844;
    *(uint8_t*)0x7fff001fefb3 = t845;
    *(uint8_t*)0x7fff001fefb2 = t846;
    *(uint8_t*)0x7fff001fefb1 = t847;
    *(uint64_t*)0x7fff001fefb0 = v9202;

    // 0x141aa47bc: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t848;
    *(uint8_t*)0x7fff001fefde = t849;
    *(uint8_t*)0x7fff001fefdd = t850;
    *(uint8_t*)0x7fff001fefdc = t851;
    *(uint8_t*)0x7fff001fefdb = t852;
    *(uint8_t*)0x7fff001fefda = t853;
    *(uint8_t*)0x7fff001fefd9 = t854;
    *(uint64_t*)0x7fff001fefd8 = v9472;

    // 0x140432a99: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x2a;
    *(uint64_t*)0x7fff001fee38 = 0x140432a9e;

    // 0x140432aa6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x2a;
    *(uint64_t*)0x7fff001feff8 = 0x140432aaa;

    // 0xa838a025b5ff7b11: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t855;
    *(uint8_t*)0xa838a025b5ff7b11 = t855;

    // 0xa838a025b5ff7b13: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t856;
    *(uint8_t*)0xa838a025b5ff7b11 = t856;

    // 0xa838a025b5ff7b15: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t857;
    *(uint8_t*)0xa838a025b5ff7b11 = t857;

    // 0xa838a025b5ff7b17: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t858;
    *(uint8_t*)0xa838a025b5ff7b11 = t858;

    // 0xa838a025b5ff7b19: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t859;
    *(uint8_t*)0xa838a025b5ff7b11 = t859;

    // 0xa838a025b5ff7b1b: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t860;
    *(uint8_t*)0xa838a025b5ff7b11 = t860;

    // 0xa838a025b5ff7b1d: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t861;
    *(uint8_t*)0xa838a025b5ff7b11 = t861;

    // 0xa838a025b5ff7b1f: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t862;
    *(uint8_t*)0xa838a025b5ff7b11 = t862;

    // 0xa838a025b5ff7b21: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t863;
    *(uint8_t*)0xa838a025b5ff7b11 = t863;

    // 0xa838a025b5ff7b23: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t864;
    *(uint8_t*)0xa838a025b5ff7b11 = t864;

    // 0xa838a025b5ff7b25: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t865;
    *(uint8_t*)0xa838a025b5ff7b11 = t865;

    // 0xa838a025b5ff7b27: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t866;
    *(uint8_t*)0xa838a025b5ff7b11 = t866;

    // 0xa838a025b5ff7b29: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t867;
    *(uint8_t*)0xa838a025b5ff7b11 = t867;

    // 0xa838a025b5ff7b2b: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t868;
    *(uint8_t*)0xa838a025b5ff7b11 = t868;

    // 0xa838a025b5ff7b2d: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t869;
    *(uint8_t*)0xa838a025b5ff7b11 = t869;

    // 0xa838a025b5ff7b2f: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t870;
    *(uint8_t*)0xa838a025b5ff7b11 = t870;

    // 0xa838a025b5ff7b31: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t871;
    *(uint8_t*)0xa838a025b5ff7b11 = t871;

    // 0xa838a025b5ff7b33: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t872;
    *(uint8_t*)0xa838a025b5ff7b11 = t872;

    // 0xa838a025b5ff7b35: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t873;
    *(uint8_t*)0xa838a025b5ff7b11 = t873;

    // 0xa838a025b5ff7b37: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t874;
    *(uint8_t*)0xa838a025b5ff7b11 = t874;

    // 0xa838a025b5ff7b39: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t875;
    *(uint8_t*)0xa838a025b5ff7b11 = t875;

    // 0xa838a025b5ff7b3b: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t876;
    *(uint8_t*)0xa838a025b5ff7b11 = t876;

    // 0xa838a025b5ff7b3d: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t877;
    *(uint8_t*)0xa838a025b5ff7b11 = t877;

    // 0xa838a025b5ff7b3f: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t878;
    *(uint8_t*)0xa838a025b5ff7b11 = t878;

    // 0xa838a025b5ff7b41: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t879;
    *(uint8_t*)0xa838a025b5ff7b11 = t879;

    // 0xa838a025b5ff7b43: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t880;
    *(uint8_t*)0xa838a025b5ff7b11 = t880;

    // 0xa838a025b5ff7b45: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t881;
    *(uint8_t*)0xa838a025b5ff7b11 = t881;

    // 0xa838a025b5ff7b47: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t882;
    *(uint8_t*)0xa838a025b5ff7b11 = t882;

    // 0xa838a025b5ff7b49: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t883;
    *(uint8_t*)0xa838a025b5ff7b11 = t883;

    // 0xa838a025b5ff7b4b: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t884;
    *(uint8_t*)0xa838a025b5ff7b11 = t884;

    // 0xa838a025b5ff7b4d: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t885;
    *(uint8_t*)0xa838a025b5ff7b11 = t885;

    // 0xa838a025b5ff7b4f: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t886;
    *(uint8_t*)0xa838a025b5ff7b11 = t886;

    // 0xa838a025b5ff7b51: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t887;
    *(uint8_t*)0xa838a025b5ff7b11 = t887;

    // 0xa838a025b5ff7b53: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t888;
    *(uint8_t*)0xa838a025b5ff7b11 = t888;

    // 0xa838a025b5ff7b55: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t889;
    *(uint8_t*)0xa838a025b5ff7b11 = t889;

    // 0xa838a025b5ff7b57: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t890;
    *(uint8_t*)0xa838a025b5ff7b11 = t890;

    // 0xa838a025b5ff7b59: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t891;
    *(uint8_t*)0xa838a025b5ff7b11 = t891;

    // 0xa838a025b5ff7b5b: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t892;
    *(uint8_t*)0xa838a025b5ff7b11 = t892;

    // 0xa838a025b5ff7b5d: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t893;
    *(uint8_t*)0xa838a025b5ff7b11 = t893;

    // 0xa838a025b5ff7b5f: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t894;
    *(uint8_t*)0xa838a025b5ff7b11 = t894;

    // 0xa838a025b5ff7b61: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t895;
    *(uint8_t*)0xa838a025b5ff7b11 = t895;

    // 0xa838a025b5ff7b63: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t896;
    *(uint8_t*)0xa838a025b5ff7b11 = t896;

    // 0xa838a025b5ff7b65: add byte ptr [rax], al
    *(uint8_t*)0xa838a025b5ff7b11 = t897;
    *(uint8_t*)0xa838a025b5ff7b11 = t897;
```
