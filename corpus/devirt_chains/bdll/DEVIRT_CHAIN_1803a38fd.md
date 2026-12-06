# Devirtualized pseudocode — chain bdll_1803a38fd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a38fd` |
| seed | `0x11485e72c45cf79` |
| insns_emulated | `1113` |
| expected_insns | `963` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1004 |
| raw mem_writes | 1253 |
| stmts after lifting | 2257 |
| constant-only writes before fold | 975 |
| constant-only writes after fold  | 975 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 521 |
| CSE duplicate RHS avoided | 32 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x0
   r13 = 0xbd881e6c10bc282c
   rsp = 0x7fff001fef00
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v2980 ^ v2978)
    t2 = (v2982 * v2978)
    t3 = (v2993 >> 0x3c)
    t4 = (v3002 >> 0x20)
    t5 = (v3004 >> (zext<64>(extract<7:0>(v2995)) & 0x3f))
    t6 = (v3011 ^ v2989)
    t7 = (v3026 * v2978)
    t8 = (v3039 ^ v3037)
    t9 = (v3041 * v3037)
   t10 = (v3052 >> 0x3c)
   t11 = (v3061 >> 0x20)
   t12 = (v3063 >> (zext<64>(extract<7:0>(v3054)) & 0x3f))
   t13 = (v3070 ^ v3048)
   t14 = (v3077 * v3037)
   t15 = (v3084 ^ v3033)
   t16 = (v3095 + v3088)
   t17 = (v3107 ^ v3105)
   t18 = (v3109 * v3105)
   t19 = (v3120 >> 0x3c)
   t20 = (v3129 >> 0x20)
   t21 = (v3131 >> (zext<64>(extract<7:0>(v3122)) & 0x3f))
   t22 = (v3138 ^ v3116)
   t23 = (v3145 * v3105)
   t24 = (v3152 ^ v3033)
   t25 = (v3165 ^ v3163)
   t26 = (v3167 * v3163)
   t27 = (v3178 >> 0x3c)
   t28 = (v3187 >> 0x20)
   t29 = (v3189 >> (zext<64>(extract<7:0>(v3180)) & 0x3f))
   t30 = (v3203 ^ v3156)
   t31 = (v3196 ^ v3174)
   t32 = (v3212 * v3163)
   t33 = (v3219 ^ v3033)
   t34 = (v3230 ^ v3223)
   t35 = (v3232 | v3205)
   t36 = concat(0x0, ((v3251 == 1) ? 0x1 : 0x0))
   t37 = (v2794 ^ v3255)
   t38 = (v3257 * v3255)
   t39 = (v3268 >> 0x3c)
   t40 = (v3277 >> 0x20)
   t41 = (v3279 >> (zext<64>(extract<7:0>(v3270)) & 0x3f))
   t42 = (v3286 ^ v3264)
   t43 = (v3293 * v3255)
   t44 = (v3300 ^ v3033)
   t45 = concat(0x0, ((v3319 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3325)
   t47 = (v3326 * v3097)
   t48 = (v3354 ^ v3352)
   t49 = (v3356 * v3352)
   t50 = (v3367 >> 0x3c)
   t51 = (v3376 >> 0x20)
   t52 = (v3378 >> (zext<64>(extract<7:0>(v3369)) & 0x3f))
   t53 = (v3394 ^ v3392)
   t54 = (v3396 * v3392)
   t55 = (v3407 >> 0x3c)
   t56 = (v3416 >> 0x20)
   t57 = (v3418 >> (zext<64>(extract<7:0>(v3409)) & 0x3f))
   t58 = (v3385 ^ v3363)
   t59 = (v3432 * v3352)
   t60 = (v3425 ^ v3403)
   t61 = (v3443 * v3392)
   t62 = (v3450 ^ v3439)
   t63 = (v3472 ^ v3454)
   t64 = (v3481 + v3474)
   t65 = (v3491 + v3337)
   t66 = zext<?>(v3558)
   t67 = zext<?>(v3561)
   t68 = zext<?>(v3569)
   t69 = zext<?>(v3578)
   t70 = (v3586 >> 0x16)
   t71 = zext<?>(v3595)
   t72 = zext<?>(v3598)
   t73 = concat(0x0, (((~(v3615) & ~(v3619)) == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v3623)
   t75 = zext<?>(v3626)
   t76 = (v3627 << 0x16)
   t77 = (v3579 | v3637)
   t78 = zext<?>(v3651)
   t79 = (v3483 >> 0x2c)
   t80 = zext<?>(v3666)
   t81 = concat(0x0, (((~(v3684) & ~(v3688)) == 1) ? 0x1 : 0x0))
   t82 = concat(0x0, ((v3704 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v3708)
   t84 = zext<?>(v3716)
   t85 = zext<?>(v3724)
   t86 = (v3725 << 0x2c)
   t87 = (v3644 & v3740)
   t88 = (v3742 | v3733)
   t89 = (v3767 * v3749)
   t90 = (v4103 - v4033)
   t91 = (v4105 + v4096)
   t92 = (v4121 + v4113)
   t93 = (v4137 ^ v4133)
   t94 = (v4139 * v4133)
   t95 = (v4150 >> 0x3c)
   t96 = (v4159 >> 0x20)
   t97 = (v4161 >> (zext<64>(extract<7:0>(v4152)) & 0x3f))
   t98 = (v4168 ^ v4146)
   t99 = (v4184 ^ v4182)
  t100 = (v4186 * v4182)
  t101 = (v4197 >> 0x3c)
  t102 = (v4206 >> 0x20)
  t103 = (v4208 >> (zext<64>(extract<7:0>(v4199)) & 0x3f))
  t104 = (v4175 * v4133)
  t105 = (v4215 ^ v4193)
  t106 = (v4226 * v4182)
  t107 = (v4222 ^ v4233)
  t108 = (v4246 ^ v4244)
  t109 = (v4248 * v4244)
  t110 = (v4259 >> 0x3c)
  t111 = (v4268 >> 0x20)
  t112 = (v4270 >> (zext<64>(extract<7:0>(v4261)) & 0x3f))
  t113 = (v4284 ^ v4237)
  t114 = (v4277 ^ v4255)
  t115 = (v4306 * v4244)
  t116 = (v4313 ^ v4233)
  t117 = (v4324 ^ v4317)
  t118 = (v4407 - v4409)
  t119 = (v4411 + 0x341dd)
  t120 = (v4293 | v4333)
  t121 = concat(extract<63:8>(v4333), ((v4436 == 1) ? 0x1 : 0x0))
  t122 = (v4442 ^ v4440)
  t123 = (v4444 * v4440)
  t124 = (v4455 >> 0x3c)
  t125 = (v4464 >> 0x20)
  t126 = (v4466 >> (zext<64>(extract<7:0>(v4457)) & 0x3f))
  t127 = (v4473 ^ v4451)
  t128 = (v4480 * v4440)
  t129 = concat(extract<63:8>(v4333), (((v4436 == 1) ? 0x1 : 0x0) & 0x1))
  t130 = (v4487 ^ v4233)
  t131 = (v4507 ^ v4500)
  t132 = concat(0x0, ((v4521 == 1) ? 0x1 : 0x0))
  t133 = (v4538 ^ v4536)
  t134 = (v4540 * v4536)
  t135 = (v4551 >> 0x3c)
  t136 = (v4560 >> 0x20)
  t137 = (v4562 >> (zext<64>(extract<7:0>(v4553)) & 0x3f))
  t138 = zext<?>(v4577)
  t139 = zext<?>(v4580)
  t140 = (v4569 ^ v4547)
  t141 = (v4599 * v4536)
  t142 = (v4606 ^ v4233)
  t143 = (v4610 - v4409)
  t144 = (v4636 - v4427)
  t145 = (v4648 ^ v4646)
  t146 = (v4650 * v4646)
  t147 = (v4661 >> 0x3c)
  t148 = (v4670 >> 0x20)
  t149 = (v4672 >> (zext<64>(extract<7:0>(v4663)) & 0x3f))
  t150 = (v4686 + v4638)
  t151 = (v4679 ^ v4657)
  t152 = (v4696 * v4646)
  t153 = (v4709 ^ v4707)
  t154 = (v4713 * v4707)
  t155 = (v4724 >> 0x3c)
  t156 = (v4733 >> 0x20)
  t157 = (v4735 >> (zext<64>(extract<7:0>(v4726)) & 0x3f))
  t158 = (v4742 ^ v4720)
  t159 = (v4749 * v4707)
  t160 = (v4688 * v4581)
  t161 = (v4703 ^ v4756)
  t162 = (v4782 ^ v4775)
  t163 = concat(0x0, ((v4796 == 0) ? 0x1 : 0x0))
  t164 = (v4813 ^ v4811)
  t165 = (v4815 * v4811)
  t166 = (v4826 >> 0x3c)
  t167 = (v4835 >> 0x20)
  t168 = (v4837 >> (zext<64>(extract<7:0>(v4828)) & 0x3f))
  t169 = (v4844 ^ v4822)
  t170 = (v4866 * v4811)
  t171 = (v4873 ^ v4756)
  t172 = (v4884 ^ v4877)
  t173 = concat(0x0, ((v4898 == 0) ? 0x1 : 0x0))
  t174 = (v4893 | v4791)
  t175 = concat(extract<63:8>(v4135), ((v4918 == 1) ? 0x1 : 0x0))
  t176 = concat(extract<63:8>(v4135), (((v4918 == 1) ? 0x1 : 0x0) & 0x1))
  t177 = (v4942 ^ v4929)
  t178 = (v4944 * v4929)
  t179 = (v4955 >> 0x3c)
  t180 = (v4964 >> 0x20)
  t181 = (v4966 >> (zext<64>(extract<7:0>(v4957)) & 0x3f))
  t182 = (v4973 ^ v4951)
  t183 = (v4980 * v4929)
  t184 = (v4987 ^ v4756)
  t185 = concat(0x0, ((v5013 == 0) ? 0x1 : 0x0))
  t186 = concat(0x0, ((v5013 == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v5039)
  t188 = zext<?>(v5042)
  t189 = (v5065 ^ v5063)
  t190 = (v5067 * v5063)
  t191 = (v5078 >> 0x3c)
  t192 = (v5087 >> 0x20)
  t193 = (v5089 >> (zext<64>(extract<7:0>(v5080)) & 0x3f))
  t194 = (v5096 ^ v5074)
  t195 = (v5103 * v5063)
  t196 = (v5110 ^ v4756)
  t197 = (v4427 + v4409)
  t198 = (v5132 + v4760)
  t199 = (v5142 - v5134)
  t200 = (v5194 + v5144)
  t201 = (v5196 * v5050)
  t202 = (v5221 - v5152)
  t203 = (v5223 - v5204)
  t204 = (v5594 - v5208)
  t205 = (v5601 - v5204)
  t206 = (v5609 - v5432)
  t207 = (v5629 ^ v5625)
  t208 = (v5631 * v5625)
  t209 = (v5642 >> 0x3c)
  t210 = (v5651 >> 0x20)
  t211 = (v5653 >> (zext<64>(extract<7:0>(v5644)) & 0x3f))
  t212 = (v5667 + v5617)
  t213 = (v5660 ^ v5638)
  t214 = (v5677 * v5625)
  t215 = (v5690 ^ v5688)
  t216 = (v5692 * v5688)
  t217 = (v5703 >> 0x3c)
  t218 = (v5712 >> 0x20)
  t219 = (v5714 >> (zext<64>(extract<7:0>(v5705)) & 0x3f))
  t220 = (v5721 ^ v5699)
  t221 = (v5728 * v5688)
  t222 = (v5684 ^ v5735)
  t223 = (v5748 ^ v5746)
  t224 = (v5750 * v5746)
  t225 = (v5761 >> 0x3c)
  t226 = (v5770 >> 0x20)
  t227 = (v5772 >> (zext<64>(extract<7:0>(v5763)) & 0x3f))
  t228 = (v5786 ^ v5739)
  t229 = (v5779 ^ v5757)
  t230 = (v5795 * v5746)
  t231 = (v5802 ^ v5735)
  t232 = (v5813 ^ v5806)
  t233 = (v5815 | v5788)
  t234 = (v5831 ^ v5829)
  t235 = (v5833 * v5829)
  t236 = (v5844 >> 0x3c)
  t237 = (v5853 >> 0x20)
  t238 = (v5855 >> (zext<64>(extract<7:0>(v5846)) & 0x3f))
  t239 = (v5862 ^ v5840)
  t240 = (v5869 * v5829)
  t241 = (v5876 ^ v5735)
  t242 = (v5887 ^ v5880)
  t243 = (v5889 | v5822)
  t244 = concat(0x0, ((v5925 == 1) ? 0x1 : 0x0))
  t245 = (v5933 ^ v5931)
  t246 = (v5935 * v5931)
  t247 = (v5946 >> 0x3c)
  t248 = (v5955 >> 0x20)
  t249 = (v5957 >> (zext<64>(extract<7:0>(v5948)) & 0x3f))
  t250 = zext<?>(v5971)
  t251 = (v5964 ^ v5942)
  t252 = (v5979 * v5931)
  t253 = (v5986 ^ v5735)
  t254 = (v5997 - v5152)
  t255 = (v5999 - v5204)
  t256 = (v6007 - v5432)
  t257 = (v6015 - v5909)
  t258 = (v6031 + v6023)
  t259 = (v4427 + v3493)
  t260 = (v6041 + v4760)
  t261 = (v6049 + v5204)
  t262 = (v6057 + v5432)
  t263 = (v6065 + v5909)
  t264 = (v6081 + v6073)
  t265 = (v6033 * v5972)
  t266 = (v6083 + v6093)
  t267 = concat(extract<63:8>(v5735), 0x0)
  t268 = concat(extract<63:8>(v6093), 0x0)
  t269 = (v6176 * v6123)
  t270 = (v6206 - v6213)
  t271 = (v6223 + v6215)
  t272 = (v6239 - v6213)
  t273 = (v6241 - v6235)
  t274 = (v6235 + v6213)
  t275 = (v6276 | v6183)
  t276 = (v6260 * v6278)
  t277 = (v6285 + v6268)
  t278 = -(v6310)
  t279 = (v6320 + v6310)
  t280 = (v6460 - v6324)
  t281 = (v6475 + v6467)
  t282 = (v6477 * v6278)
  t283 = (v6485 + v6324)
  t284 = (v6497 ^ v3454)
  t285 = (v6506 + v6499)
  t286 = (v6544 * v6527)
  t287 = zext<?>(v6568)
  t288 = zext<?>(v6577)
  t289 = (v6598 >> 0x16)
  t290 = concat(0x0, (((~(v6616) & ~(v6620)) == 1) ? 0x1 : 0x0))
  t291 = zext<?>(v6624)
  t292 = zext<?>(v6633)
  t293 = zext<?>(v6642)
  t294 = (v6634 << 0x16)
  t295 = (v6578 | v6650)
  t296 = (v6508 >> 0x2c)
  t297 = zext<?>(v6671)
  t298 = concat(0x0, (((~(v6689) & ~(v6693)) == 1) ? 0x1 : 0x0))
  t299 = concat(0x0, ((v6709 == 1) ? 0x1 : 0x0))
  t300 = zext<?>(v6713)
  t301 = zext<?>(v6721)
  t302 = zext<?>(v6729)
  t303 = (v6657 & v6738)
  t304 = (v6730 << 0x2c)
  t305 = (v6740 | v6747)
  t306 = (v6761 * v6754)
  t307 = (v6527 - v6551)
  t308 = (v6775 - v6777)
  t309 = (v6779 + v6763)
  t310 = (v6795 + v6551)
  t311 = (v6787 * v6811)
  t312 = (v6767 - v6813)
  t313 = (v6803 + v6813)
  t314 = (v6833 + v6825)
  t315 = (v6845 | v6847)
  t316 = (v6858 | v6849)
  t317 = (v6817 * v6860)
  t318 = (v6835 + v6867)
  t319 = (v6879 | v4286)
  t320 = (v6881 | v4326)
  t321 = concat(extract<63:8>(v6871), ((v6893 == 0) ? 0x1 : 0x0))
  t322 = concat(0x0, ((v6893 == 0) ? 0x1 : 0x0))
  t323 = zext<?>(v6979)
  t324 = (v6989 | v6860)
  t325 = (v6996 * v6241)
  t326 = (v7003 + v4711)
  t327 = (v7026 * v3749)
  t328 = (v7032 | v5021)
  t329 = (v7034 | v4900)
  t330 = (v7041 | v6849)
  t331 = (v7048 | v6856)
  t332 = (v7055 * v3784)
  t333 = (v7062 + v7028)
  t334 = (v7125 | v7127)
  t335 = (v7129 * v7115)
  t336 = (v7136 + v7089)
  t337 = (v7148 - v7140)
  t338 = (v7150 * v6811)
  t339 = (v7158 + v7140)
  t340 = (v7172 - v7164)
  t341 = (v7182 + v7164)
  t342 = (v7174 * v6843)
  t343 = (v7184 + v7194)
  t344 = (v7217 - v7219)
  t345 = (v7233 - v7229)
  t346 = (v7243 + v7235)
  t347 = (v7245 * v7123)
  t348 = (v7219 + v7259)
  t349 = (v7269 - v7261)
  t350 = (v7271 - v7229)
  t351 = (v7281 - v7253)
  t352 = (v7297 + v7289)
  t353 = (v5990 - v7279)
  t354 = (v7299 * v7162)
  t355 = (v7307 - v7229)
  t356 = (v7319 - v7253)
  t357 = (v7327 - v7315)
  t358 = (v7343 + v7335)
  t359 = (v7353 + v7259)
  t360 = (v7355 + v7229)
  t361 = (v7363 + v7253)
  t362 = (v7371 + v7315)
  t363 = (v7387 + v7379)
  t364 = (v7345 * v7192)
  t365 = (v7389 + v7397)
  t366 = (v7436 * v7257)
  t367 = (v7430 - v7444)
  t368 = (v7456 + v7448)
  t369 = (v7458 * v7162)
  t370 = (v7448 - v7466)
  t371 = (v7478 + v7470)
  t372 = (v7470 - v7488)
  t373 = (v7502 + v7500)
  t374 = (v7500 - v7512)
  t375 = (v7524 + v7516)
  t376 = (v7526 * v7192)
  t377 = (v7538 + v7444)
  t378 = (v7546 + v7466)
  t379 = (v7554 + v7488)
  t380 = (v7562 + v7512)
  t381 = (v7570 + v7534)
  t382 = (v7586 + v7578)
  t383 = (v7588 + v6097)
  t384 = (v7820 * v7818)
  t385 = (v7826 >> 0x20)
  t386 = (v7835 >> 0x3c)
  t387 = (v7828 >> (zext<64>(extract<7:0>(v7837)) & 0x3f))
  t388 = (v7844 ^ v7822)
  t389 = (v7855 * v7818)
  t390 = (v7862 ^ v7812)
  t391 = (v7899 * v7866)
  t392 = -(v7901)
  t393 = (v7917 * v7866)
  t394 = -(v7919)
  t395 = (v7816 * v7866)
  t396 = -(v7952)
  t397 = (v7964 * v7866)
  t398 = (v7970 ^ v7812)
  t399 = (v7972 ^ v7966)
  t400 = (v7851 * v7866)
  t401 = (v7990 - v7986)
  t402 = (v8067 * v8065)
  t403 = (v8073 >> 0x20)
  t404 = (v8082 >> 0x3c)
  t405 = (v8075 >> (zext<64>(extract<7:0>(v8084)) & 0x3f))
  t406 = (v8091 ^ v8069)
  t407 = (v8098 * v8065)
  t408 = (v8105 ^ v8011)
  t409 = (v8116 * v8109)
  t410 = (v8122 ^ v8118)
  t411 = (v8131 * v8109)
  t412 = (v8137 ^ v8133)
  t413 = (v8146 * v8109)
  t414 = (v8152 ^ v8148)
  t415 = extract<63:56>(v2059)
  t416 = extract<55:48>(v2059)
  t417 = extract<47:40>(v2059)
  t418 = extract<39:32>(v2059)
  t419 = extract<31:24>(v2059)
  t420 = extract<23:16>(v2059)
  t421 = extract<15:8>(v2059)
  t422 = extract<63:56>(v2050)
  t423 = extract<55:48>(v2050)
  t424 = extract<47:40>(v2050)
  t425 = extract<39:32>(v2050)
  t426 = extract<31:24>(v2050)
  t427 = extract<23:16>(v2050)
  t428 = extract<15:8>(v2050)
  t429 = extract<63:56>(v2056)
  t430 = extract<55:48>(v2056)
  t431 = extract<47:40>(v2056)
  t432 = extract<39:32>(v2056)
  t433 = extract<31:24>(v2056)
  t434 = extract<23:16>(v2056)
  t435 = extract<15:8>(v2056)
  t436 = extract<63:56>(v2048)
  t437 = extract<55:48>(v2048)
  t438 = extract<47:40>(v2048)
  t439 = extract<39:32>(v2048)
  t440 = extract<31:24>(v2048)
  t441 = extract<23:16>(v2048)
  t442 = extract<15:8>(v2048)
  t443 = extract<63:56>(v2049)
  t444 = extract<55:48>(v2049)
  t445 = extract<47:40>(v2049)
  t446 = extract<39:32>(v2049)
  t447 = extract<31:24>(v2049)
  t448 = extract<23:16>(v2049)
  t449 = extract<15:8>(v2049)
  t450 = extract<63:56>(v2055)
  t451 = extract<55:48>(v2055)
  t452 = extract<47:40>(v2055)
  t453 = extract<39:32>(v2055)
  t454 = extract<31:24>(v2055)
  t455 = extract<23:16>(v2055)
  t456 = extract<15:8>(v2055)
  t457 = extract<63:56>(v2054)
  t458 = extract<55:48>(v2054)
  t459 = extract<47:40>(v2054)
  t460 = extract<39:32>(v2054)
  t461 = extract<31:24>(v2054)
  t462 = extract<23:16>(v2054)
  t463 = extract<15:8>(v2054)
  t464 = extract<63:56>(v2051)
  t465 = extract<55:48>(v2051)
  t466 = extract<47:40>(v2051)
  t467 = extract<39:32>(v2051)
  t468 = extract<31:24>(v2051)
  t469 = extract<23:16>(v2051)
  t470 = extract<15:8>(v2051)
  t471 = extract<63:56>(v2247)
  t472 = extract<55:48>(v2247)
  t473 = extract<47:40>(v2247)
  t474 = extract<39:32>(v2247)
  t475 = extract<31:24>(v2247)
  t476 = extract<23:16>(v2247)
  t477 = extract<15:8>(v2247)
  t478 = extract<63:56>(v2058)
  t479 = extract<55:48>(v2058)
  t480 = extract<47:40>(v2058)
  t481 = extract<39:32>(v2058)
  t482 = extract<31:24>(v2058)
  t483 = extract<23:16>(v2058)
  t484 = extract<15:8>(v2058)
  t485 = extract<63:56>(v2053)
  t486 = extract<55:48>(v2053)
  t487 = extract<47:40>(v2053)
  t488 = extract<39:32>(v2053)
  t489 = extract<31:24>(v2053)
  t490 = extract<23:16>(v2053)
  t491 = extract<15:8>(v2053)
  t492 = extract<63:56>(v2057)
  t493 = extract<55:48>(v2057)
  t494 = extract<47:40>(v2057)
  t495 = extract<39:32>(v2057)
  t496 = extract<31:24>(v2057)
  t497 = extract<23:16>(v2057)
  t498 = extract<15:8>(v2057)
  t499 = (v3304 - v3311)
  t500 = (extract<31:0>(v3323) & extract<31:0>(v3253))
  t501 = extract<63:56>(v3333)
  t502 = extract<55:48>(v3333)
  t503 = extract<47:40>(v3333)
  t504 = extract<39:32>(v3333)
  t505 = extract<31:24>(v3333)
  t506 = extract<23:16>(v3333)
  t507 = extract<15:8>(v3333)
  t508 = extract<63:56>(v3454)
  t509 = extract<55:48>(v3454)
  t510 = extract<47:40>(v3454)
  t511 = extract<39:32>(v3454)
  t512 = extract<31:24>(v3454)
  t513 = extract<23:16>(v3454)
  t514 = extract<15:8>(v3454)
  t515 = extract<63:56>(v3493)
  t516 = extract<55:48>(v3493)
  t517 = extract<47:40>(v3493)
  t518 = extract<39:32>(v3493)
  t519 = extract<31:24>(v3493)
  t520 = extract<23:16>(v3493)
  t521 = extract<15:8>(v3493)
  t522 = extract<31:0>(v3483)
  t523 = (v3558 & 0x3fffff)
  t524 = (0x1ff000 + extract<31:0>(v3483))
  t525 = (v3569 & 0x3fffff)
  t526 = extract<31:0>(v3588)
  t527 = (v3595 & 0x3fffff)
  t528 = (v3561 - v3578)
  t529 = extract<31:0>((v3621 + v3523))
  t530 = (extract<31:0>(v3588) + v3623)
  t531 = (v3626 & 0x3fffff)
  t532 = (extract<31:0>(v3659) + 0x7)
  t533 = (v3598 - v3651)
  t534 = (v3623 & 0x3fffff)
  t535 = (extract<31:0>(v3706) & extract<31:0>(v3621))
  t536 = (v3708 | extract<31:0>(v3690))
  t537 = (v3716 + v3666)
  t538 = extract<63:56>(v3749)
  t539 = extract<55:48>(v3749)
  t540 = extract<47:40>(v3749)
  t541 = extract<39:32>(v3749)
  t542 = extract<31:24>(v3749)
  t543 = extract<23:16>(v3749)
  t544 = extract<15:8>(v3749)
  t545 = extract<63:56>(v3784)
  t546 = extract<55:48>(v3784)
  t547 = extract<47:40>(v3784)
  t548 = extract<39:32>(v3784)
  t549 = extract<31:24>(v3784)
  t550 = extract<23:16>(v3784)
  t551 = extract<15:8>(v3784)
  t552 = extract<63:56>(v3803)
  t553 = extract<55:48>(v3803)
  t554 = extract<47:40>(v3803)
  t555 = extract<39:32>(v3803)
  t556 = extract<31:24>(v3803)
  t557 = extract<23:16>(v3803)
  t558 = extract<15:8>(v3803)
  t559 = extract<63:56>(v3818)
  t560 = extract<55:48>(v3818)
  t561 = extract<47:40>(v3818)
  t562 = extract<39:32>(v3818)
  t563 = extract<31:24>(v3818)
  t564 = extract<23:16>(v3818)
  t565 = extract<15:8>(v3818)
  t566 = extract<63:56>(v3831)
  t567 = extract<55:48>(v3831)
  t568 = extract<47:40>(v3831)
  t569 = extract<39:32>(v3831)
  t570 = extract<31:24>(v3831)
  t571 = extract<23:16>(v3831)
  t572 = extract<15:8>(v3831)
  t573 = extract<63:56>(v4286)
  t574 = extract<55:48>(v4286)
  t575 = extract<47:40>(v4286)
  t576 = extract<39:32>(v4286)
  t577 = extract<31:24>(v4286)
  t578 = extract<23:16>(v4286)
  t579 = extract<15:8>(v4286)
  t580 = extract<63:56>(v4326)
  t581 = extract<55:48>(v4326)
  t582 = extract<47:40>(v4326)
  t583 = extract<39:32>(v4326)
  t584 = extract<31:24>(v4326)
  t585 = extract<23:16>(v4326)
  t586 = extract<15:8>(v4326)
  t587 = extract<63:56>(v4346)
  t588 = extract<55:48>(v4346)
  t589 = extract<47:40>(v4346)
  t590 = extract<39:32>(v4346)
  t591 = extract<31:24>(v4346)
  t592 = extract<23:16>(v4346)
  t593 = extract<15:8>(v4346)
  t594 = extract<63:56>(v4516)
  t595 = extract<55:48>(v4516)
  t596 = extract<47:40>(v4516)
  t597 = extract<39:32>(v4516)
  t598 = extract<31:24>(v4516)
  t599 = extract<23:16>(v4516)
  t600 = extract<15:8>(v4516)
  t601 = (((v4436 == 1) ? 0x1 : 0x0) & 0x1)
  t602 = zext<?>(v4576)
  t603 = (extract<31:0>(v4534) & v4577)
  t604 = extract<63:56>(v4581)
  t605 = extract<55:48>(v4581)
  t606 = extract<47:40>(v4581)
  t607 = extract<39:32>(v4581)
  t608 = extract<31:24>(v4580)
  t609 = extract<23:16>(v4580)
  t610 = extract<15:8>(v4580)
  t611 = extract<63:56>(v4617)
  t612 = extract<55:48>(v4617)
  t613 = extract<47:40>(v4617)
  t614 = extract<39:32>(v4617)
  t615 = extract<31:24>(v4617)
  t616 = extract<23:16>(v4617)
  t617 = extract<15:8>(v4617)
  t618 = extract<63:56>(v4760)
  t619 = extract<55:48>(v4760)
  t620 = extract<47:40>(v4760)
  t621 = extract<39:32>(v4760)
  t622 = extract<31:24>(v4760)
  t623 = extract<23:16>(v4760)
  t624 = extract<15:8>(v4760)
  t625 = extract<63:56>(v4711)
  t626 = extract<55:48>(v4711)
  t627 = extract<47:40>(v4711)
  t628 = extract<39:32>(v4711)
  t629 = extract<31:24>(v4711)
  t630 = extract<23:16>(v4711)
  t631 = extract<15:8>(v4711)
  t632 = (v4991 - v4998)
  t633 = (((v4918 == 1) ? 0x1 : 0x0) & 0x1)
  t634 = zext<?>(v5038)
  t635 = (extract<31:0>(v5036) & v5039)
  t636 = extract<63:56>(v5043)
  t637 = extract<55:48>(v5043)
  t638 = extract<47:40>(v5043)
  t639 = extract<39:32>(v5043)
  t640 = extract<31:24>(v5042)
  t641 = extract<23:16>(v5042)
  t642 = extract<15:8>(v5042)
  t643 = extract<63:56>(v5114)
  t644 = extract<55:48>(v5114)
  t645 = extract<47:40>(v5114)
  t646 = extract<39:32>(v5114)
  t647 = extract<31:24>(v5114)
  t648 = extract<23:16>(v5114)
  t649 = extract<15:8>(v5114)
  t650 = extract<63:56>(v5152)
  t651 = extract<55:48>(v5152)
  t652 = extract<47:40>(v5152)
  t653 = extract<39:32>(v5152)
  t654 = extract<31:24>(v5152)
  t655 = extract<23:16>(v5152)
  t656 = extract<15:8>(v5152)
  t657 = (extract<31:0>(v5929) & 0x1)
  t658 = extract<63:56>(v6097)
  t659 = extract<55:48>(v6097)
  t660 = extract<47:40>(v6097)
  t661 = extract<39:32>(v6097)
  t662 = extract<31:24>(v6097)
  t663 = extract<23:16>(v6097)
  t664 = extract<15:8>(v6097)
  t665 = extract<63:56>(v6091)
  t666 = extract<55:48>(v6091)
  t667 = extract<47:40>(v6091)
  t668 = extract<39:32>(v6091)
  t669 = extract<31:24>(v5971)
  t670 = extract<23:16>(v5971)
  t671 = extract<15:8>(v5971)
  t672 = extract<63:56>(v6241)
  t673 = extract<55:48>(v6241)
  t674 = extract<47:40>(v6241)
  t675 = extract<39:32>(v6241)
  t676 = extract<31:24>(v6241)
  t677 = extract<23:16>(v6241)
  t678 = extract<15:8>(v6241)
  t679 = extract<63:56>(v6289)
  t680 = extract<55:48>(v6289)
  t681 = extract<47:40>(v6289)
  t682 = extract<39:32>(v6289)
  t683 = extract<31:24>(v6289)
  t684 = extract<23:16>(v6289)
  t685 = extract<15:8>(v6289)
  t686 = extract<63:56>(v6379)
  t687 = extract<55:48>(v6379)
  t688 = extract<47:40>(v6379)
  t689 = extract<39:32>(v6379)
  t690 = extract<31:24>(v6379)
  t691 = extract<23:16>(v6379)
  t692 = extract<15:8>(v6379)
  t693 = (0x1ff000 + extract<31:0>(v6508))
  t694 = (v6568 & 0x3fffff)
  t695 = (0x1ff000 - v6577)
  t696 = (extract<31:0>(v6600) + extract<31:0>(v6622))
  t697 = (0x1fffc00 + v6624)
  t698 = (0x3fffff & v6633)
  t699 = (extract<31:0>(v6664) + 0x7)
  t700 = (0x3ffc00 - v6642)
  t701 = (v6624 & 0x3fffff)
  t702 = (extract<31:0>(v6711) & extract<31:0>(v6622))
  t703 = (v6713 | extract<31:0>(v6695))
  t704 = (v6721 + v6671)
  t705 = extract<63:56>(v6897)
  t706 = extract<55:48>(v6897)
  t707 = extract<47:40>(v6897)
  t708 = extract<39:32>(v6897)
  t709 = extract<31:24>(v6897)
  t710 = extract<23:16>(v6897)
  t711 = extract<15:8>(v6897)
  t712 = extract<63:56>(v6910)
  t713 = extract<55:48>(v6910)
  t714 = extract<47:40>(v6910)
  t715 = extract<39:32>(v6910)
  t716 = extract<31:24>(v6910)
  t717 = extract<23:16>(v6910)
  t718 = extract<15:8>(v6910)
  t719 = extract<63:56>(v6923)
  t720 = extract<55:48>(v6923)
  t721 = extract<47:40>(v6923)
  t722 = extract<39:32>(v6923)
  t723 = extract<31:24>(v6923)
  t724 = extract<23:16>(v6923)
  t725 = extract<15:8>(v6923)
  t726 = extract<63:56>(v6489)
  t727 = extract<55:48>(v6489)
  t728 = extract<47:40>(v6489)
  t729 = extract<39:32>(v6489)
  t730 = extract<31:24>(v6489)
  t731 = extract<23:16>(v6489)
  t732 = extract<15:8>(v6489)
  t733 = extract<63:56>(v6871)
  t734 = extract<55:48>(v6871)
  t735 = extract<47:40>(v6871)
  t736 = extract<39:32>(v6871)
  t737 = extract<31:24>(v6871)
  t738 = extract<23:16>(v6871)
  t739 = extract<15:8>(v6871)
  t740 = ((v6893 == 0) ? 0x1 : 0x0)
  t741 = zext<?>(v6978)
  t742 = extract<63:56>(v7007)
  t743 = extract<55:48>(v7007)
  t744 = extract<47:40>(v7007)
  t745 = extract<39:32>(v7007)
  t746 = extract<31:24>(v7007)
  t747 = extract<23:16>(v7007)
  t748 = extract<15:8>(v7007)
  t749 = extract<63:56>(v7066)
  t750 = extract<55:48>(v7066)
  t751 = extract<47:40>(v7066)
  t752 = extract<39:32>(v7066)
  t753 = extract<31:24>(v7066)
  t754 = extract<23:16>(v7066)
  t755 = extract<15:8>(v7066)
  t756 = extract<63:56>(v7198)
  t757 = extract<55:48>(v7198)
  t758 = extract<47:40>(v7198)
  t759 = extract<39:32>(v7198)
  t760 = extract<31:24>(v7198)
  t761 = extract<23:16>(v7198)
  t762 = extract<15:8>(v7198)
  t763 = extract<63:56>(v7401)
  t764 = extract<55:48>(v7401)
  t765 = extract<47:40>(v7401)
  t766 = extract<39:32>(v7401)
  t767 = extract<31:24>(v7401)
  t768 = extract<23:16>(v7401)
  t769 = extract<15:8>(v7401)
  t770 = extract<63:56>(v7652)
  t771 = extract<55:48>(v7652)
  t772 = extract<47:40>(v7652)
  t773 = extract<39:32>(v7652)
  t774 = extract<31:24>(v7652)
  t775 = extract<23:16>(v7652)
  t776 = extract<15:8>(v7652)
  t777 = extract<63:56>(v7656)
  t778 = extract<55:48>(v7656)
  t779 = extract<47:40>(v7656)
  t780 = extract<39:32>(v7656)
  t781 = extract<31:24>(v7656)
  t782 = extract<23:16>(v7656)
  t783 = extract<15:8>(v7656)
  t784 = extract<63:56>(v7676)
  t785 = extract<55:48>(v7676)
  t786 = extract<47:40>(v7676)
  t787 = extract<39:32>(v7676)
  t788 = extract<31:24>(v7676)
  t789 = extract<23:16>(v7676)
  t790 = extract<15:8>(v7676)
  t791 = extract<63:56>(v7672)
  t792 = extract<55:48>(v7672)
  t793 = extract<47:40>(v7672)
  t794 = extract<39:32>(v7672)
  t795 = extract<31:24>(v7672)
  t796 = extract<23:16>(v7672)
  t797 = extract<15:8>(v7672)
  t798 = extract<63:56>(v7630)
  t799 = extract<55:48>(v7630)
  t800 = extract<47:40>(v7630)
  t801 = extract<39:32>(v7630)
  t802 = extract<31:24>(v7630)
  t803 = extract<23:16>(v7630)
  t804 = extract<15:8>(v7630)
  t805 = extract<63:56>(v7686)
  t806 = extract<55:48>(v7686)
  t807 = extract<47:40>(v7686)
  t808 = extract<39:32>(v7686)
  t809 = extract<31:24>(v7686)
  t810 = extract<23:16>(v7686)
  t811 = extract<15:8>(v7686)
  t812 = extract<63:56>(v7664)
  t813 = extract<55:48>(v7664)
  t814 = extract<47:40>(v7664)
  t815 = extract<39:32>(v7664)
  t816 = extract<31:24>(v7664)
  t817 = extract<23:16>(v7664)
  t818 = extract<15:8>(v7664)
  t819 = extract<63:56>(v7814)
  t820 = extract<55:48>(v7814)
  t821 = extract<47:40>(v7814)
  t822 = extract<39:32>(v7814)
  t823 = extract<31:24>(v7814)
  t824 = extract<23:16>(v7814)
  t825 = extract<15:8>(v7814)
  t826 = extract<63:56>(v7935)
  t827 = extract<55:48>(v7935)
  t828 = extract<47:40>(v7935)
  t829 = extract<39:32>(v7935)
  t830 = extract<31:24>(v7935)
  t831 = extract<23:16>(v7935)
  t832 = extract<15:8>(v7935)
  t833 = extract<63:56>(v7986)
  t834 = extract<55:48>(v7986)
  t835 = extract<47:40>(v7986)
  t836 = extract<39:32>(v7986)
  t837 = extract<31:24>(v7986)
  t838 = extract<23:16>(v7986)
  t839 = extract<15:8>(v7986)
  t840 = extract<63:56>(v7979)
  t841 = extract<55:48>(v7979)
  t842 = extract<47:40>(v7979)
  t843 = extract<39:32>(v7979)
  t844 = extract<31:24>(v7979)
  t845 = extract<23:16>(v7979)
  t846 = extract<15:8>(v7979)
  t847 = extract<63:56>(v7812)
  t848 = extract<55:48>(v7812)
  t849 = extract<47:40>(v7812)
  t850 = extract<39:32>(v7812)
  t851 = extract<31:24>(v7812)
  t852 = extract<23:16>(v7812)
  t853 = extract<15:8>(v7812)
  t854 = (v8139 & v8124)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e50eed: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1804ffdd3: mov rbp, rsp
    rbp = v2770;

    // 0x1804ffddd: mov rbx, r12
    rbx = v2673;

    // 0x1804ffde0: mov r9, qword ptr [r12 + 0x38]
    r9 = v2050;

    // 0x1804ffde5: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1804ffded: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1804ffe74: or rdi, rdx
    rdi = v2879;

    // 0x1804ffe7b: imul r10, rdi
    r10 = v2840;

    // 0x1804ffe8c: mov r14, r9
    r14 = v2794;

    // 0x1804ffe8f: xor r14, r11
    r14 = t1;

    // 0x1804ffe92: imul r14, r11
    r14 = t2;

    // 0x1804ffe96: mov rcx, r14
    rcx = v2989;

    // 0x1804ffe99: shr rcx, 0x3c
    rcx = t3;

    // 0x1804ffe9d: mov rsi, r14
    rsi = v2989;

    // 0x1804ffea0: shr rsi, 0x20
    rsi = t4;

    // 0x1804ffea4: shr rsi, cl
    rsi = t5;

    // 0x1804ffeaa: xor rsi, r14
    rsi = t6;

    // 0x1804ffead: imul rsi, r11
    rsi = t7;

    // 0x1804ffebb: mov r11, r9
    r11 = v2794;

    // 0x1804ffebe: xor r11, r10
    r11 = t8;

    // 0x1804ffec1: imul r11, r10
    r11 = t9;

    // 0x1804ffec5: mov rcx, r11
    rcx = v3048;

    // 0x1804ffec8: shr rcx, 0x3c
    rcx = t10;

    // 0x1804ffecc: mov r14, r11
    r14 = v3048;

    // 0x1804ffecf: shr r14, 0x20
    r14 = t11;

    // 0x1804ffed3: shr r14, cl
    r14 = t12;

    // 0x1804ffed6: xor r14, r11
    r14 = t13;

    // 0x1804ffed9: imul r14, r10
    r14 = t14;

    // 0x1804ffedd: xor r14, rsi
    r14 = t15;

    // 0x1804ffeea: add r10, r14
    r10 = t16;

    // 0x1804ffef7: mov r15, r9
    r15 = v2794;

    // 0x1804ffefa: xor r15, r14
    r15 = t17;

    // 0x1804ffefd: imul r15, r14
    r15 = t18;

    // 0x1804fff01: mov rcx, r15
    rcx = v3116;

    // 0x1804fff04: shr rcx, 0x3c
    rcx = t19;

    // 0x1804fff08: mov r11, r15
    r11 = v3116;

    // 0x1804fff0b: shr r11, 0x20
    r11 = t20;

    // 0x1804fff0f: shr r11, cl
    r11 = t21;

    // 0x1804fff12: xor r11, r15
    r11 = t22;

    // 0x1804fff15: imul r11, r14
    r11 = t23;

    // 0x1804fff19: xor r11, rsi
    r11 = t24;

    // 0x1804fff26: mov r15, r9
    r15 = v2794;

    // 0x1804fff29: xor r15, r14
    r15 = t25;

    // 0x1804fff2c: imul r15, r14
    r15 = t26;

    // 0x1804fff30: mov rcx, r15
    rcx = v3174;

    // 0x1804fff33: shr rcx, 0x3c
    rcx = t27;

    // 0x1804fff37: mov r12, r15
    r12 = v3174;

    // 0x1804fff3a: shr r12, 0x20
    r12 = t28;

    // 0x1804fff3e: shr r12, cl
    r12 = t29;

    // 0x1804fff4b: xor rcx, r11
    rcx = t30;

    // 0x1804fff4e: xor r12, r15
    r12 = t31;

    // 0x1804fff51: imul r12, r14
    r12 = t32;

    // 0x1804fff55: xor r12, rsi
    r12 = t33;

    // 0x1804fff62: xor r14, r12
    r14 = t34;

    // 0x1804fff68: or r14, rcx
    r14 = t35;

    // 0x1804fff6b: sete r11b
    r11 = t36;

    // 0x1804fff79: xor r9, r14
    r9 = t37;

    // 0x1804fff7c: imul r9, r14
    r9 = t38;

    // 0x1804fff80: mov rcx, r9
    rcx = v3264;

    // 0x1804fff83: shr rcx, 0x3c
    rcx = t39;

    // 0x1804fff87: mov r15, r9
    r15 = v3264;

    // 0x1804fff8a: shr r15, 0x20
    r15 = t40;

    // 0x1804fff8e: shr r15, cl
    r15 = t41;

    // 0x1804fff91: xor r15, r9
    r15 = t42;

    // 0x1804fff94: imul r15, r14
    r15 = t43;

    // 0x1804fff98: xor r15, rsi
    r15 = t44;

    // 0x1804fffad: sete cl
    rcx = t45;

    // 0x1804fffb0: and ecx, r11d
    rcx = t46;

    // 0x1804fffb3: imul rcx, r10
    rcx = t47;

    // 0x1804fffb7: mov rdi, rcx
    rdi = v3333;

    // 0x1804fffbe: mov r15, qword ptr [rbx + 0x78]
    r15 = v2048;

    // 0x1804fffcc: mov r10, r15
    r10 = v3350;

    // 0x1804fffcf: xor r10, rsi
    r10 = t48;

    // 0x1804fffd2: imul r10, rsi
    r10 = t49;

    // 0x1804fffd6: mov rcx, r10
    rcx = v3363;

    // 0x1804fffd9: shr rcx, 0x3c
    rcx = t50;

    // 0x1804fffdd: mov r9, r10
    r9 = v3363;

    // 0x1804fffe0: shr r9, 0x20
    r9 = t51;

    // 0x1804fffe4: shr r9, cl
    r9 = t52;

    // 0x1804ffff1: mov r14, r15
    r14 = v3350;

    // 0x1804ffff4: xor r14, r11
    r14 = t53;

    // 0x1804ffff7: imul r14, r11
    r14 = t54;

    // 0x1804ffffb: mov rcx, r14
    rcx = v3403;

    // 0x1804ffffe: shr rcx, 0x3c
    rcx = t55;

    // 0x180500002: mov rdx, r14
    rdx = v3403;

    // 0x180500005: shr rdx, 0x20
    rdx = t56;

    // 0x180500009: shr rdx, cl
    rdx = t57;

    // 0x18050000c: xor r9, r10
    r9 = t58;

    // 0x18050000f: imul r9, rsi
    r9 = t59;

    // 0x180500013: xor rdx, r14
    rdx = t60;

    // 0x180500016: imul rdx, r11
    rdx = t61;

    // 0x18050001a: xor rdx, r9
    rdx = t62;

    // 0x18050002e: xor rsi, rdx
    rsi = t63;

    // 0x18050003b: add rcx, rsi
    rcx = t64;

    // 0x18050003e: mov rsi, qword ptr [rbx]
    rsi = v2710;

    // 0x180500041: add rsi, rdi
    rsi = t65;

    // 0x180500048: mov rdi, rax
    rdi = v2796;

    // 0x18050004b: mov rdx, rax
    rdx = v2796;

    // 0x180500052: mov r14, rdx
    r14 = v3516;

    // 0x18050005c: mov rdx, rax
    rdx = v2796;

    // 0x180500070: mov r9d, ecx
    r9 = t66;

    // 0x180500073: and r9d, r12d
    r9 = t67;

    // 0x180500076: add eax, ecx
    rax = t68;

    // 0x180500078: and eax, r12d
    rax = t69;

    // 0x18050007b: mov r10, rcx
    r10 = v3483;

    // 0x18050007e: shr r10, 0x16
    r10 = t70;

    // 0x180500082: mov r11d, r10d
    r11 = t71;

    // 0x180500085: and r11d, r12d
    r11 = t72;

    // 0x18050008d: seta sil
    rsi = t73;

    // 0x180500091: lea r9d, [rsi + r14]
    r9 = t74;

    // 0x180500095: add r10d, r9d
    r10 = t75;

    // 0x180500098: mov r14d, r10d
    r14 = t75;

    // 0x18050009b: shl r10, 0x16
    r10 = t76;

    // 0x18050009f: or rax, r10
    rax = t77;

    // 0x1805000a2: and r14d, r12d
    r14 = t78;

    // 0x1805000a5: shr rcx, 0x2c
    rcx = t79;

    // 0x1805000a9: add ecx, edx
    rcx = t80;

    // 0x1805000b1: seta r10b
    r10 = t81;

    // 0x1805000bf: sete r11b
    r11 = t82;

    // 0x1805000c3: and r11d, esi
    r11 = t83;

    // 0x1805000c6: or r11d, r10d
    r11 = t84;

    // 0x1805000c9: add r11d, ecx
    r11 = t85;

    // 0x1805000cc: shl r11, 0x2c
    r11 = t86;

    // 0x1805000da: and rax, rcx
    rax = t87;

    // 0x1805000dd: or rax, r11
    rax = t88;

    // 0x1805000f1: imul rcx, rax
    rcx = t89;

    // 0x1805000fc: add rcx, qword ptr [rbx + 0x170]
    rcx = v3769;

    // 0x18050010a: mov r9, qword ptr [rbx + 8]
    r9 = v2059;

    // 0x180500115: mov rax, qword ptr [rbx + 0x50]
    rax = v2234;

    // 0x180500119: mov rcx, qword ptr [rbx + 0x80]
    rcx = v2049;

    // 0x180500124: mov r10, qword ptr [rbx + 0x120]
    r10 = v2058;

    // 0x18050014a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2811;

    // 0x18050014e: mov rsi, rdx
    rsi = v3866;

    // 0x180500161: mov r11, qword ptr [rbp - 0x40]
    r11 = v2948;

    // 0x180500165: imul r8, r11
    r8 = v3880;

    // 0x1805001cc: imul rsi, r11
    rsi = v3953;

    // 0x1805001e8: mov rcx, rsi
    rcx = v4033;

    // 0x180500205: imul rdx, r11
    rdx = v4066;

    // 0x18050021c: mov rdx, r10
    rdx = v3831;

    // 0x18050021f: sub rdx, rsi
    rdx = t90;

    // 0x180500222: add rdx, rcx
    rdx = t91;

    // 0x18050022f: add rax, rdx
    rax = t92;

    // 0x180500232: mov rdi, rax
    rdi = v4123;

    // 0x18050023f: mov r8, r15
    r8 = v3350;

    // 0x180500242: mov rdx, r15
    rdx = v3350;

    // 0x180500245: xor rdx, r10
    rdx = t93;

    // 0x180500248: imul rdx, r10
    rdx = t94;

    // 0x18050024c: mov rcx, rdx
    rcx = v4146;

    // 0x18050024f: shr rcx, 0x3c
    rcx = t95;

    // 0x180500253: mov rsi, rdx
    rsi = v4146;

    // 0x180500256: shr rsi, 0x20
    rsi = t96;

    // 0x18050025a: shr rsi, cl
    rsi = t97;

    // 0x18050025d: xor rsi, rdx
    rsi = t98;

    // 0x18050026a: mov r14, r15
    r14 = v3350;

    // 0x18050026d: xor r14, r11
    r14 = t99;

    // 0x180500270: imul r14, r11
    r14 = t100;

    // 0x180500274: mov rcx, r14
    rcx = v4193;

    // 0x180500277: shr rcx, 0x3c
    rcx = t101;

    // 0x18050027b: mov rdx, r14
    rdx = v4193;

    // 0x18050027e: shr rdx, 0x20
    rdx = t102;

    // 0x180500282: shr rdx, cl
    rdx = t103;

    // 0x180500285: imul rsi, r10
    rsi = t104;

    // 0x180500289: xor rdx, r14
    rdx = t105;

    // 0x18050028c: imul rdx, r11
    rdx = t106;

    // 0x180500290: xor rsi, rdx
    rsi = t107;

    // 0x18050029d: mov r11, r15
    r11 = v3350;

    // 0x1805002a0: xor r11, r10
    r11 = t108;

    // 0x1805002a3: imul r11, r10
    r11 = t109;

    // 0x1805002a7: mov rcx, r11
    rcx = v4255;

    // 0x1805002aa: shr rcx, 0x3c
    rcx = t110;

    // 0x1805002ae: mov r14, r11
    r14 = v4255;

    // 0x1805002b1: shr r14, 0x20
    r14 = t111;

    // 0x1805002b5: shr r14, cl
    r14 = t112;

    // 0x1805002c2: xor rax, rsi
    rax = t113;

    // 0x1805002c5: mov rcx, rax
    rcx = v4286;

    // 0x1805002cf: xor r14, r11
    r14 = t114;

    // 0x1805002d2: imul r14, r10
    r14 = t115;

    // 0x1805002d6: xor r14, rdx
    r14 = t116;

    // 0x1805002e3: xor rax, r14
    rax = t117;

    // 0x1805002e6: mov r10, rax
    r10 = v4326;

    // 0x1805002f0: imul rdi, qword ptr [rbp - 0x10]
    rdi = v4131;

    // 0x18050031b: mov r13, qword ptr [rbp - 0x68]
    r13 = v3333;

    // 0x18050031f: sub r12, r13
    r12 = t118;

    // 0x180500322: add r12, 0x341dd
    r12 = t119;

    // 0x180500329: imul r12, rax
    r12 = v4419;

    // 0x18050032d: or rcx, r10
    rcx = t120;

    // 0x180500330: sete r10b
    r10 = t121;

    // 0x18050033e: mov r14, r15
    r14 = v3350;

    // 0x180500341: xor r14, r11
    r14 = t122;

    // 0x180500344: imul r14, r11
    r14 = t123;

    // 0x180500348: mov rcx, r14
    rcx = v4451;

    // 0x18050034b: shr rcx, 0x3c
    rcx = t124;

    // 0x18050034f: mov r15, r14
    r15 = v4451;

    // 0x180500352: shr r15, 0x20
    r15 = t125;

    // 0x180500356: shr r15, cl
    r15 = t126;

    // 0x180500359: xor r15, r14
    r15 = t127;

    // 0x18050035c: imul r15, r11
    r15 = t128;

    // 0x180500360: and r10b, bl
    r10 = t129;

    // 0x180500365: xor r15, rdx
    r15 = t130;

    // 0x180500374: xor rcx, r15
    rcx = t131;

    // 0x18050037e: sete al
    rax = t132;

    // 0x18050038b: mov r14, r8
    r14 = v4135;

    // 0x18050038e: xor r14, r11
    r14 = t133;

    // 0x180500391: imul r14, r11
    r14 = t134;

    // 0x180500395: mov rcx, r14
    rcx = v4547;

    // 0x180500398: shr rcx, 0x3c
    rcx = t135;

    // 0x18050039c: mov rbx, r14
    rbx = v4547;

    // 0x18050039f: shr rbx, 0x20
    rbx = t136;

    // 0x1805003a3: shr rbx, cl
    rbx = t137;

    // 0x1805003a6: movzx ecx, r10b
    rcx = t138;

    // 0x1805003aa: and eax, ecx
    rax = t139;

    // 0x1805003b0: xor rbx, r14
    rbx = t140;

    // 0x1805003b3: imul rbx, r11
    rbx = t141;

    // 0x1805003b7: xor rbx, rdx
    rbx = t142;

    // 0x1805003ba: sub rbx, r13
    rbx = t143;

    // 0x1805003c4: mov rdx, rbx
    rdx = v4617;

    // 0x1805003c7: sub rdx, r12
    rdx = t144;

    // 0x1805003d4: mov r14, r8
    r14 = v4135;

    // 0x1805003d7: xor r14, r11
    r14 = t145;

    // 0x1805003da: imul r14, r11
    r14 = t146;

    // 0x1805003de: mov rcx, r14
    rcx = v4657;

    // 0x1805003e1: shr rcx, 0x3c
    rcx = t147;

    // 0x1805003e5: mov r10, r14
    r10 = v4657;

    // 0x1805003e8: shr r10, 0x20
    r10 = t148;

    // 0x1805003ec: shr r10, cl
    r10 = t149;

    // 0x1805003f9: add rsi, rdx
    rsi = t150;

    // 0x1805003fc: xor r10, r14
    r10 = t151;

    // 0x1805003ff: imul r10, r11
    r10 = t152;

    // 0x18050040d: mov r14, r8
    r14 = v4135;

    // 0x180500410: mov rbx, r8
    rbx = v4135;

    // 0x180500413: xor r14, r11
    r14 = t153;

    // 0x180500416: imul r14, r11
    r14 = t154;

    // 0x18050041a: mov rcx, r14
    rcx = v4720;

    // 0x18050041d: shr rcx, 0x3c
    rcx = t155;

    // 0x180500421: mov rdx, r14
    rdx = v4720;

    // 0x180500424: shr rdx, 0x20
    rdx = t156;

    // 0x180500428: shr rdx, cl
    rdx = t157;

    // 0x18050042b: xor rdx, r14
    rdx = t158;

    // 0x18050042e: imul rdx, r11
    rdx = t159;

    // 0x180500432: imul rsi, rax
    rsi = t160;

    // 0x18050043d: xor r10, rdx
    r10 = t161;

    // 0x18050044c: xor r11, r10
    r11 = t162;

    // 0x18050044f: setne al
    rax = t163;

    // 0x180500463: mov r14, r8
    r14 = v4135;

    // 0x180500466: xor r14, r10
    r14 = t164;

    // 0x180500469: imul r14, r10
    r14 = t165;

    // 0x18050046d: mov rcx, r14
    rcx = v4822;

    // 0x180500470: shr rcx, 0x3c
    rcx = t166;

    // 0x180500474: mov r15, r14
    r15 = v4822;

    // 0x180500477: shr r15, 0x20
    r15 = t167;

    // 0x18050047b: shr r15, cl
    r15 = t168;

    // 0x180500488: mov rax, qword ptr [rbp - 0x30]
    rax = v3971;

    // 0x180500490: xor r15, r14
    r15 = t169;

    // 0x180500493: imul r15, r10
    r15 = t170;

    // 0x180500497: xor r15, rdx
    r15 = t171;

    // 0x1805004a6: xor rcx, r15
    rcx = t172;

    // 0x1805004a9: setne al
    rax = t173;

    // 0x1805004b3: or rcx, r11
    rcx = t174;

    // 0x1805004b6: sete r8b
    r8 = t175;

    // 0x1805004ba: and r8b, dil
    r8 = t176;

    // 0x1805004cb: mov r10, rbx
    r10 = v4711;

    // 0x1805004ce: xor r10, r9
    r10 = t177;

    // 0x1805004d1: imul r10, r9
    r10 = t178;

    // 0x1805004d5: mov rcx, r10
    rcx = v4951;

    // 0x1805004d8: shr rcx, 0x3c
    rcx = t179;

    // 0x1805004dc: mov r11, r10
    r11 = v4951;

    // 0x1805004df: shr r11, 0x20
    r11 = t180;

    // 0x1805004e3: shr r11, cl
    r11 = t181;

    // 0x1805004e6: xor r11, r10
    r11 = t182;

    // 0x1805004e9: imul r11, r9
    r11 = t183;

    // 0x1805004ed: xor r11, rdx
    r11 = t184;

    // 0x180500506: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4346;

    // 0x18050050e: setne al
    rax = t185;

    // 0x18050051a: sete cl
    rcx = t186;

    // 0x18050051d: movzx eax, r8b
    rax = t187;

    // 0x180500521: and ecx, eax
    rcx = t188;

    // 0x180500523: mov r11, rcx
    r11 = v5043;

    // 0x180500537: mov r8, rbx
    r8 = v4711;

    // 0x18050053a: xor r8, rax
    r8 = t189;

    // 0x18050053d: imul r8, rax
    r8 = t190;

    // 0x180500541: mov rcx, r8
    rcx = v5074;

    // 0x180500544: shr rcx, 0x3c
    rcx = t191;

    // 0x180500548: mov rdi, r8
    rdi = v5074;

    // 0x18050054b: shr rdi, 0x20
    rdi = t192;

    // 0x18050054f: shr rdi, cl
    rdi = t193;

    // 0x180500552: xor rdi, r8
    rdi = t194;

    // 0x180500555: imul rdi, rax
    rdi = t195;

    // 0x180500559: xor rdi, rdx
    rdi = t196;

    // 0x180500560: lea rcx, [r12 + r13]
    rcx = t197;

    // 0x180500564: add rcx, rsi
    rcx = t198;

    // 0x180500567: mov rax, rdi
    rax = v5114;

    // 0x18050056a: sub rax, rcx
    rax = t199;

    // 0x18050056d: mov rsi, rcx
    rsi = v5134;

    // 0x18050057a: mov r9, r10
    r9 = v5019;

    // 0x18050057d: xor r9, r8
    r9 = v5154;

    // 0x180500584: mov rcx, r9
    rcx = v5165;

    // 0x18050058b: mov rdx, r9
    rdx = v5165;

    // 0x18050059f: add rbx, rax
    rbx = t200;

    // 0x1805005a2: imul rbx, r11
    rbx = t201;

    // 0x1805005a6: mov rdi, rsi
    rdi = v5152;

    // 0x1805005ba: sub r15, rsi
    r15 = t202;

    // 0x1805005bd: sub r15, rbx
    r15 = t203;

    // 0x1805005d1: mov r9, r10
    r9 = v5019;

    // 0x1805005d4: xor r9, r8
    r9 = v5250;

    // 0x1805005db: mov rcx, r9
    rcx = v5261;

    // 0x1805005e2: mov rax, r9
    rax = v5261;

    // 0x180500603: mov rsi, rcx
    rsi = v5310;

    // 0x180500617: mov r8, r10
    r8 = v5019;

    // 0x18050061a: xor r8, rdx
    r8 = v5330;

    // 0x180500621: mov rcx, r8
    rcx = v5341;

    // 0x180500628: mov r9, r8
    r9 = v5341;

    // 0x180500650: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2798;

    // 0x180500654: mov r14, qword ptr [rbp - 0x10]
    r14 = v2879;

    // 0x180500662: imul r15, rcx
    r15 = v5231;

    // 0x180500666: mov rcx, rsi
    rcx = v5317;

    // 0x180500669: or rcx, rdx
    rcx = v5390;

    // 0x180500679: mov r9, r10
    r9 = v5019;

    // 0x18050067c: xor r9, r8
    r9 = v5447;

    // 0x180500683: mov rcx, r9
    rcx = v5458;

    // 0x18050068a: mov r11, r9
    r11 = v5458;

    // 0x1805006b3: mov rsi, rcx
    rsi = v5528;

    // 0x1805006c0: mov r11, r10
    r11 = v5019;

    // 0x1805006c3: xor r11, r8
    r11 = v5532;

    // 0x1805006ca: mov rcx, r11
    rcx = v5543;

    // 0x1805006d1: mov r14, r11
    r14 = v5543;

    // 0x1805006e0: mov r13, rsi
    r13 = v5574;

    // 0x1805006ed: sub r14, rdi
    r14 = t204;

    // 0x1805006f0: sub r14, rbx
    r14 = t205;

    // 0x1805006f3: sub r14, r15
    r14 = t206;

    // 0x180500700: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3803;

    // 0x180500707: mov r11, rdi
    r11 = v5627;

    // 0x18050070a: xor r11, rax
    r11 = t207;

    // 0x18050070d: imul r11, rax
    r11 = t208;

    // 0x180500711: mov rcx, r11
    rcx = v5638;

    // 0x180500714: shr rcx, 0x3c
    rcx = t209;

    // 0x180500718: mov r8, r11
    r8 = v5638;

    // 0x18050071b: shr r8, 0x20
    r8 = t210;

    // 0x18050071f: shr r8, cl
    r8 = t211;

    // 0x18050072c: add rsi, r14
    rsi = t212;

    // 0x18050072f: xor r8, r11
    r8 = t213;

    // 0x180500732: imul r8, rax
    r8 = t214;

    // 0x180500740: mov r14, rdi
    r14 = v5627;

    // 0x180500743: xor r14, r11
    r14 = t215;

    // 0x180500746: imul r14, r11
    r14 = t216;

    // 0x18050074a: mov rcx, r14
    rcx = v5699;

    // 0x18050074d: shr rcx, 0x3c
    rcx = t217;

    // 0x180500751: mov rdx, r14
    rdx = v5699;

    // 0x180500754: shr rdx, 0x20
    rdx = t218;

    // 0x180500758: shr rdx, cl
    rdx = t219;

    // 0x18050075b: xor rdx, r14
    rdx = t220;

    // 0x18050075e: imul rdx, r11
    rdx = t221;

    // 0x180500762: xor r8, rdx
    r8 = t222;

    // 0x18050076f: mov rax, rdi
    rax = v5627;

    // 0x180500772: xor rax, r11
    rax = t223;

    // 0x180500775: imul rax, r11
    rax = t224;

    // 0x180500779: mov rcx, rax
    rcx = v5757;

    // 0x18050077c: shr rcx, 0x3c
    rcx = t225;

    // 0x180500780: mov r14, rax
    r14 = v5757;

    // 0x180500783: shr r14, 0x20
    r14 = t226;

    // 0x180500787: shr r14, cl
    r14 = t227;

    // 0x180500794: xor rcx, r8
    rcx = t228;

    // 0x180500797: xor r14, rax
    r14 = t229;

    // 0x18050079a: imul r14, r11
    r14 = t230;

    // 0x18050079e: xor r14, rdx
    r14 = t231;

    // 0x1805007ab: xor r8, r14
    r8 = t232;

    // 0x1805007ae: or r8, rcx
    r8 = t233;

    // 0x1805007bb: mov r11, rdi
    r11 = v5627;

    // 0x1805007be: xor r11, rax
    r11 = t234;

    // 0x1805007c1: imul r11, rax
    r11 = t235;

    // 0x1805007c5: mov rcx, r11
    rcx = v5840;

    // 0x1805007c8: shr rcx, 0x3c
    rcx = t236;

    // 0x1805007cc: mov r14, r11
    r14 = v5840;

    // 0x1805007cf: shr r14, 0x20
    r14 = t237;

    // 0x1805007d3: shr r14, cl
    r14 = t238;

    // 0x1805007d6: xor r14, r11
    r14 = t239;

    // 0x1805007d9: imul r14, rax
    r14 = t240;

    // 0x1805007dd: xor r14, rdx
    r14 = t241;

    // 0x1805007ea: xor rax, r14
    rax = t242;

    // 0x1805007ed: mov r14, r13
    r14 = v5581;

    // 0x1805007f7: imul rsi, r13
    rsi = v5669;

    // 0x1805007fd: or rax, r8
    rax = t243;

    // 0x180500800: sete cl
    rcx = t244;

    // 0x180500803: mov r11, rcx
    r11 = v5927;

    // 0x180500810: mov r8, rdi
    r8 = v5627;

    // 0x180500813: xor r8, rax
    r8 = t245;

    // 0x180500816: imul r8, rax
    r8 = t246;

    // 0x18050081a: mov rcx, r8
    rcx = v5942;

    // 0x18050081d: shr rcx, 0x3c
    rcx = t247;

    // 0x180500821: mov r13, r8
    r13 = v5942;

    // 0x180500824: shr r13, 0x20
    r13 = t248;

    // 0x180500828: shr r13, cl
    r13 = t249;

    // 0x18050082b: and r11d, dword ptr [rbp - 0x10]
    r11 = t250;

    // 0x18050082f: xor r13, r8
    r13 = t251;

    // 0x180500832: imul r13, rax
    r13 = t252;

    // 0x180500836: xor r13, rdx
    r13 = t253;

    // 0x180500839: mov rax, r13
    rax = v5990;

    // 0x18050083c: sub rax, qword ptr [rbp - 0x90]
    rax = t254;

    // 0x180500843: sub rax, rbx
    rax = t255;

    // 0x180500846: sub rax, r15
    rax = t256;

    // 0x180500849: sub rax, rsi
    rax = t257;

    // 0x180500856: add rcx, rax
    rcx = t258;

    // 0x180500859: add r12, qword ptr [rbp - 0x78]
    r12 = t259;

    // 0x18050085d: add r12, qword ptr [rbp - 0xb8]
    r12 = t260;

    // 0x180500864: add r12, rbx
    r12 = t261;

    // 0x180500867: add r12, r15
    r12 = t262;

    // 0x18050086a: add r12, rsi
    r12 = t263;

    // 0x180500877: add rax, r12
    rax = t264;

    // 0x18050087a: mov rsi, r11
    rsi = v5972;

    // 0x18050087d: imul rcx, r11
    rcx = t265;

    // 0x180500881: add rax, rcx
    rax = t266;

    // 0x180500888: or r9, qword ptr [rbp - 0xa8]
    r9 = v5390;

    // 0x18050088f: sub rdi, r10
    rdi = v5627;

    // 0x18050089d: mov dl, byte ptr [rbp - 0x48]
    rdx = t267;

    // 0x1805008a2: or r9, qword ptr [rbp - 0xb0]
    r9 = v5310;

    // 0x1805008a9: setne cl
    rcx = t268;

    // 0x1805008ac: or cl, dl
    rcx = t268;

    // 0x1805008ae: and cl, al
    rcx = t268;

    // 0x1805008b3: or eax, esi
    rax = t250;

    // 0x1805008b5: mov r9, rsi
    r9 = v6091;

    // 0x1805008bf: imul rax, rdi
    rax = t269;

    // 0x1805008c3: mov rbx, rax
    rbx = v6196;

    // 0x1805008d0: mov r8, qword ptr [rbp - 0x50]
    r8 = v2798;

    // 0x1805008d7: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4711;

    // 0x1805008db: sub rax, rdx
    rax = t270;

    // 0x1805008e8: add rcx, rax
    rcx = t271;

    // 0x1805008eb: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5419;

    // 0x1805008ef: imul rcx, rdi
    rcx = v6225;

    // 0x1805008f3: mov rax, qword ptr [rbp - 0x58]
    rax = v3831;

    // 0x1805008f7: sub rax, rdx
    rax = t272;

    // 0x1805008fe: sub rax, rcx
    rax = t273;

    // 0x180500901: add rcx, rdx
    rcx = t274;

    // 0x180500904: mov rsi, r14
    rsi = v5896;

    // 0x180500907: or rsi, r9
    rsi = t275;

    // 0x18050090a: imul rax, rsi
    rax = t276;

    // 0x18050090e: add rax, rcx
    rax = t277;

    // 0x180500915: mov rax, r10
    rax = v5019;

    // 0x180500918: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3818;

    // 0x18050091c: sub rax, rcx
    rax = t278;

    // 0x18050091f: imul rax, rdi
    rax = v6312;

    // 0x180500923: add rax, rcx
    rax = t279;

    // 0x180500930: mov rdi, r10
    rdi = v5019;

    // 0x180500933: xor rdi, rdx
    rdi = v6332;

    // 0x18050093a: mov rcx, rdi
    rcx = v6343;

    // 0x180500941: mov r9, rdi
    r9 = v6343;

    // 0x18050094e: add rbx, r10
    rbx = v6200;

    // 0x18050095f: xor r10, rdi
    r10 = v6398;

    // 0x180500966: mov rcx, r10
    rcx = v6407;

    // 0x18050096d: mov r15, r10
    r15 = v6407;

    // 0x180500992: sub rcx, rax
    rcx = t280;

    // 0x18050099f: add r14, rcx
    r14 = t281;

    // 0x1805009a2: imul r14, rsi
    r14 = t282;

    // 0x1805009a6: add r14, rax
    r14 = t283;

    // 0x1805009b3: xor rax, qword ptr [rbp - 0x108]
    rax = t284;

    // 0x1805009c4: add rcx, rax
    rcx = t285;

    // 0x1805009e1: or r11, qword ptr [rbp - 0x80]
    r11 = v2935;

    // 0x1805009e5: mov r10, qword ptr [rbp - 0x20]
    r10 = v4581;

    // 0x1805009e9: or r10, r11
    r10 = v6542;

    // 0x1805009ec: imul r10, rsi
    r10 = t286;

    // 0x1805009f0: mov rax, qword ptr [rbp - 0x70]
    rax = v3512;

    // 0x180500a00: add eax, ecx
    rax = t287;

    // 0x180500a02: and eax, r12d
    rax = t288;

    // 0x180500a05: mov r8, qword ptr [rbp - 0x100]
    r8 = v3516;

    // 0x180500a17: mov r12, rcx
    r12 = v6508;

    // 0x180500a1a: shr r12, 0x16
    r12 = t289;

    // 0x180500a23: seta dl
    rdx = t290;

    // 0x180500a26: add r12d, edx
    r12 = t291;

    // 0x180500a29: add r8d, r12d
    r8 = t292;

    // 0x180500a2c: and ebx, r8d
    rbx = t293;

    // 0x180500a2f: shl r8, 0x16
    r8 = t294;

    // 0x180500a33: or rax, r8
    rax = t295;

    // 0x180500a36: shr rcx, 0x2c
    rcx = t296;

    // 0x180500a3a: add ecx, dword ptr [rbp - 0x110]
    rcx = t297;

    // 0x180500a46: seta r15b
    r15 = t298;

    // 0x180500a53: sete bl
    rbx = t299;

    // 0x180500a56: and ebx, edx
    rbx = t300;

    // 0x180500a58: or ebx, r15d
    rbx = t301;

    // 0x180500a5b: add ebx, ecx
    rbx = t302;

    // 0x180500a67: and rax, rcx
    rax = t303;

    // 0x180500a6a: shl rbx, 0x2c
    rbx = t304;

    // 0x180500a6e: or rax, rbx
    rax = t305;

    // 0x180500a7b: imul rcx, rax
    rcx = t306;

    // 0x180500a7f: sub rsi, r10
    rsi = t307;

    // 0x180500a82: mov rax, rsi
    rax = v6767;

    // 0x180500a85: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3512;

    // 0x180500a89: sub rax, rdx
    rax = t308;

    // 0x180500a8c: add rax, rcx
    rax = t309;

    // 0x180500a92: add rdi, r10
    rdi = t310;

    // 0x180500a95: mov r9, qword ptr [rbp - 0xc0]
    r9 = v5043;

    // 0x180500a9c: imul rax, r9
    rax = t311;

    // 0x180500aa0: sub rsi, rax
    rsi = t312;

    // 0x180500aa3: add rdi, rax
    rdi = t313;

    // 0x180500ab0: add rcx, rdi
    rcx = t314;

    // 0x180500ab3: mov r10, qword ptr [rbp - 0x98]
    r10 = v6091;

    // 0x180500aba: mov rdi, r10
    rdi = v6843;

    // 0x180500abd: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5419;

    // 0x180500ac1: or rdi, rbx
    rdi = t315;

    // 0x180500ac4: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5581;

    // 0x180500acb: mov rax, r15
    rax = v6856;

    // 0x180500ace: or rax, rdi
    rax = t316;

    // 0x180500ad1: imul rsi, rax
    rsi = t317;

    // 0x180500ad5: add rcx, rsi
    rcx = t318;

    // 0x180500ad8: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4516;

    // 0x180500adf: or rdx, qword ptr [rbp - 0xe8]
    rdx = t319;

    // 0x180500ae6: or rdx, qword ptr [rbp - 0xf0]
    rdx = t320;

    // 0x180500aed: mov r12, qword ptr [rbp - 0x118]
    r12 = v2792;

    // 0x180500af4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6097;

    // 0x180500afc: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6379;

    // 0x180500b05: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6289;

    // 0x180500b1e: setne cl
    rcx = t321;

    // 0x180500b21: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2935;

    // 0x180500b25: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4798;

    // 0x180500b2c: or rsi, rdx
    rsi = v6962;

    // 0x180500b2f: or dl, cl
    rdx = t322;

    // 0x180500b31: movzx ecx, dl
    rcx = t323;

    // 0x180500b37: or r11, r9
    r11 = v6811;

    // 0x180500b3a: or r11, rax
    r11 = t324;

    // 0x180500b3d: imul r11, qword ptr [rbp - 0x58]
    r11 = t325;

    // 0x180500b42: add r11, qword ptr [rbp - 0x60]
    r11 = t326;

    // 0x180500b58: imul rax, qword ptr [rbp - 0x120]
    rax = t327;

    // 0x180500b60: mov rcx, rsi
    rcx = v6964;

    // 0x180500b63: or rcx, qword ptr [rbp - 0x28]
    rcx = t328;

    // 0x180500b67: or rcx, qword ptr [rbp - 0xd0]
    rcx = t329;

    // 0x180500b6e: or rcx, rdi
    rcx = t330;

    // 0x180500b71: or rcx, r15
    rcx = t331;

    // 0x180500b74: imul rcx, qword ptr [rbp - 0x130]
    rcx = t332;

    // 0x180500b7c: add rcx, rax
    rcx = t333;

    // 0x180500b91: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2798;

    // 0x180500bb5: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4581;

    // 0x180500bb9: mov rcx, rsi
    rcx = v7123;

    // 0x180500bbc: mov r8, qword ptr [rbp - 0x40]
    r8 = v4389;

    // 0x180500bc0: or rcx, r8
    rcx = t334;

    // 0x180500bc3: imul rcx, rdx
    rcx = t335;

    // 0x180500bc7: add rcx, rax
    rcx = t336;

    // 0x180500bd4: sub rax, rcx
    rax = t337;

    // 0x180500bd7: imul rax, r9
    rax = t338;

    // 0x180500bdb: mov r11, r9
    r11 = v6811;

    // 0x180500bde: add rax, rcx
    rax = t339;

    // 0x180500beb: sub rcx, rax
    rcx = t340;

    // 0x180500bf8: add rdx, rax
    rdx = t341;

    // 0x180500bfb: mov r14, r10
    r14 = v6843;

    // 0x180500bfe: imul rcx, r10
    rcx = t342;

    // 0x180500c02: add rdx, rcx
    rdx = t343;

    // 0x180500c14: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3333;

    // 0x180500c18: sub rax, rdx
    rax = t344;

    // 0x180500c1b: imul rax, r8
    rax = v7221;

    // 0x180500c1f: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4617;

    // 0x180500c26: sub rdi, rax
    rdi = t345;

    // 0x180500c33: add rcx, rdi
    rcx = t346;

    // 0x180500c36: imul rcx, rsi
    rcx = t347;

    // 0x180500c3a: mov r10, rsi
    r10 = v7123;

    // 0x180500c3d: mov r9, qword ptr [rbp - 0x128]
    r9 = v3816;

    // 0x180500c44: add rdx, r9
    rdx = t348;

    // 0x180500c47: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5114;

    // 0x180500c4b: sub rdi, rdx
    rdi = t349;

    // 0x180500c4e: mov rsi, rdx
    rsi = v7261;

    // 0x180500c51: sub rdi, rax
    rdi = t350;

    // 0x180500c54: sub rdi, rcx
    rdi = t351;

    // 0x180500c61: add rdx, rdi
    rdx = t352;

    // 0x180500c64: sub r13, rsi
    r13 = t353;

    // 0x180500c67: imul rdx, r11
    rdx = t354;

    // 0x180500c6b: sub r13, rax
    r13 = t355;

    // 0x180500c6e: sub r13, rcx
    r13 = t356;

    // 0x180500c71: sub r13, rdx
    r13 = t357;

    // 0x180500c7e: add rsi, r13
    rsi = t358;

    // 0x180500c81: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3493;

    // 0x180500c85: add rdi, r9
    rdi = t359;

    // 0x180500c88: add rdi, rax
    rdi = t360;

    // 0x180500c8b: add rdi, rcx
    rdi = t361;

    // 0x180500c8e: add rdi, rdx
    rdi = t362;

    // 0x180500c9b: add rax, rdi
    rax = t363;

    // 0x180500c9e: imul rsi, r14
    rsi = t364;

    // 0x180500ca2: add rax, rsi
    rax = t365;

    // 0x180500cb7: mov rdi, r8
    rdi = v7127;

    // 0x180500cba: imul rax, r8
    rax = v7420;

    // 0x180500cc8: imul rdi, rcx
    rdi = v7428;

    // 0x180500cd9: imul rcx, r10
    rcx = t366;

    // 0x180500cdd: sub rdi, rcx
    rdi = t367;

    // 0x180500cea: add rdx, rdi
    rdx = t368;

    // 0x180500ced: imul rdx, r11
    rdx = t369;

    // 0x180500cf1: sub rdi, rdx
    rdi = t370;

    // 0x180500cfe: add rsi, rdi
    rsi = t371;

    // 0x180500d01: imul rsi, rbx
    rsi = v7480;

    // 0x180500d05: sub rdi, rsi
    rdi = t372;

    // 0x180500d08: mov r10, rdi
    r10 = v7492;

    // 0x180500d15: add rdi, r10
    rdi = t373;

    // 0x180500d18: imul rdi, r15
    rdi = v7504;

    // 0x180500d1c: sub r10, rdi
    r10 = t374;

    // 0x180500d29: add r8, r10
    r8 = t375;

    // 0x180500d2c: imul r8, r14
    r8 = t376;

    // 0x180500d33: add rax, rcx
    rax = t377;

    // 0x180500d36: add rax, rdx
    rax = t378;

    // 0x180500d39: add rax, rsi
    rax = t379;

    // 0x180500d3c: add rax, rdi
    rax = t380;

    // 0x180500d3f: add rax, r8
    rax = t381;

    // 0x180500d4c: add rcx, rax
    rcx = t382;

    // 0x180500d4f: add rcx, qword ptr [rbp - 0x10]
    rcx = t383;

    // 0x180500d5a: pop rbp
    rbp = v2057;

    // 0x1803b9f41: mov rsp, r12
    rsp = v6895;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6910;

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
    rcx = v6923;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6489;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7007;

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
    rax = v7066;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1801a2687: mov rbx, rdx
    rbx = v7646;

    // 0x1801a268a: mov rax, rcx
    rax = v7644;

    // 0x1801a26a1: mov r8, rbx
    r8 = v7812;

    // 0x1801a26a4: imul r8, rdx
    r8 = t384;

    // 0x1801a26a8: mov r13, r8
    r13 = v7822;

    // 0x1801a26ab: shr r13, 0x20
    r13 = t385;

    // 0x1801a26af: mov rcx, r8
    rcx = v7822;

    // 0x1801a26b2: shr rcx, 0x3c
    rcx = t386;

    // 0x1801a26b6: shr r13, cl
    r13 = t387;

    // 0x1801a26c3: movabs r15, 0xea7f9dba1b587db
    r15 = 0xea7f9dba1b587db;

    // 0x1801a26cd: xor r13, r8
    r13 = t388;

    // 0x1801a26d0: imul r13, rdx
    r13 = t389;

    // 0x1801a26d4: xor r13, rbx
    r13 = t390;

    // 0x1801a26e6: lea r14, [rsp + 0x90]
    r14 = 0x7fff001fefb0;

    // 0x1801a26fb: imul rax, r13
    rax = t391;

    // 0x1801a2706: neg rax
    rax = t392;

    // 0x1801a2717: imul rax, r13
    rax = t393;

    // 0x1801a2722: neg rax
    rax = t394;

    // 0x1801a2725: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x1801a2729: imul r9, r13
    r9 = t395;

    // 0x1801a2739: mov rdx, r9
    rdx = v7935;

    // 0x1801a273c: neg rdx
    rdx = t396;

    // 0x1801a274d: imul rax, r13
    rax = t397;

    // 0x1801a275b: xor rsi, rbx
    rsi = t398;

    // 0x1801a275e: xor rsi, rax
    rsi = t399;

    // 0x1801a2761: imul r10, r13
    r10 = t400;

    // 0x1801a2774: sub rax, r10
    rax = t401;

    // 0x1801a2777: mov r8, rsi
    r8 = v7979;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef00;

    // 0x18000fb79: mov r11, rdx
    r11 = v7962;

    // 0x18000fb7c: mov r9, rcx
    r9 = v7915;

    // 0x18000fb89: mov rdx, r8
    rdx = v8011;

    // 0x18000fb8c: imul rdx, rax
    rdx = t402;

    // 0x18000fb90: mov r10, rdx
    r10 = v8069;

    // 0x18000fb93: shr r10, 0x20
    r10 = t403;

    // 0x18000fb97: mov rcx, rdx
    rcx = v8069;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t404;

    // 0x18000fb9e: shr r10, cl
    r10 = t405;

    // 0x18000fba1: xor r10, rdx
    r10 = t406;

    // 0x18000fba4: imul r10, rax
    r10 = t407;

    // 0x18000fba8: xor r10, r8
    r10 = t408;

    // 0x18000fbb5: imul rax, r10
    rax = t409;

    // 0x18000fbc3: xor rcx, rax
    rcx = t410;

    // 0x18000fbd0: imul rax, r10
    rax = t411;

    // 0x18000fbde: xor r8, rax
    r8 = t412;

    // 0x18000fbeb: imul rax, r10
    rax = t413;

    // 0x18000fbf9: xor rsi, rax
    rsi = t414;

    // 0x18000fbfc: mov r10, rcx
    r10 = v8124;

    // 0x18000fc04: mov rax, r10
    rax = v8161;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t415;
    *(uint8_t*)0x7fff001fee4e = t416;
    *(uint8_t*)0x7fff001fee4d = t417;
    *(uint8_t*)0x7fff001fee4c = t418;
    *(uint8_t*)0x7fff001fee4b = t419;
    *(uint8_t*)0x7fff001fee4a = t420;
    *(uint8_t*)0x7fff001fee49 = t421;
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
    *(uint8_t*)0x7fff001fee7f = t422;
    *(uint8_t*)0x7fff001fee7e = t423;
    *(uint8_t*)0x7fff001fee7d = t424;
    *(uint8_t*)0x7fff001fee7c = t425;
    *(uint8_t*)0x7fff001fee7b = t426;
    *(uint8_t*)0x7fff001fee7a = t427;
    *(uint8_t*)0x7fff001fee79 = t428;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t429;
    *(uint8_t*)0x7fff001fee26 = t430;
    *(uint8_t*)0x7fff001fee25 = t431;
    *(uint8_t*)0x7fff001fee24 = t432;
    *(uint8_t*)0x7fff001fee23 = t433;
    *(uint8_t*)0x7fff001fee22 = t434;
    *(uint8_t*)0x7fff001fee21 = t435;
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
    *(uint8_t*)0x7fff001feebf = t436;
    *(uint8_t*)0x7fff001feebe = t437;
    *(uint8_t*)0x7fff001feebd = t438;
    *(uint8_t*)0x7fff001feebc = t439;
    *(uint8_t*)0x7fff001feebb = t440;
    *(uint8_t*)0x7fff001feeba = t441;
    *(uint8_t*)0x7fff001feeb9 = t442;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t443;
    *(uint8_t*)0x7fff001feec6 = t444;
    *(uint8_t*)0x7fff001feec5 = t445;
    *(uint8_t*)0x7fff001feec4 = t446;
    *(uint8_t*)0x7fff001feec3 = t447;
    *(uint8_t*)0x7fff001feec2 = t448;
    *(uint8_t*)0x7fff001feec1 = t449;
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
    *(uint8_t*)0x7fff001feee7 = t450;
    *(uint8_t*)0x7fff001feee6 = t451;
    *(uint8_t*)0x7fff001feee5 = t452;
    *(uint8_t*)0x7fff001feee4 = t453;
    *(uint8_t*)0x7fff001feee3 = t454;
    *(uint8_t*)0x7fff001feee2 = t455;
    *(uint8_t*)0x7fff001feee1 = t456;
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
    *(uint8_t*)0x7fff001feeff = t457;
    *(uint8_t*)0x7fff001feefe = t458;
    *(uint8_t*)0x7fff001feefd = t459;
    *(uint8_t*)0x7fff001feefc = t460;
    *(uint8_t*)0x7fff001feefb = t461;
    *(uint8_t*)0x7fff001feefa = t462;
    *(uint8_t*)0x7fff001feef9 = t463;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t464;
    *(uint8_t*)0x7fff001fef0e = t465;
    *(uint8_t*)0x7fff001fef0d = t466;
    *(uint8_t*)0x7fff001fef0c = t467;
    *(uint8_t*)0x7fff001fef0b = t468;
    *(uint8_t*)0x7fff001fef0a = t469;
    *(uint8_t*)0x7fff001fef09 = t470;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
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
    *(uint8_t*)0x7fff001fef37 = t471;
    *(uint8_t*)0x7fff001fef36 = t472;
    *(uint8_t*)0x7fff001fef35 = t473;
    *(uint8_t*)0x7fff001fef34 = t474;
    *(uint8_t*)0x7fff001fef33 = t475;
    *(uint8_t*)0x7fff001fef32 = t476;
    *(uint8_t*)0x7fff001fef31 = t477;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t478;
    *(uint8_t*)0x7fff001fef66 = t479;
    *(uint8_t*)0x7fff001fef65 = t480;
    *(uint8_t*)0x7fff001fef64 = t481;
    *(uint8_t*)0x7fff001fef63 = t482;
    *(uint8_t*)0x7fff001fef62 = t483;
    *(uint8_t*)0x7fff001fef61 = t484;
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
    *(uint8_t*)0x7fff001fef7f = t485;
    *(uint8_t*)0x7fff001fef7e = t486;
    *(uint8_t*)0x7fff001fef7d = t487;
    *(uint8_t*)0x7fff001fef7c = t488;
    *(uint8_t*)0x7fff001fef7b = t489;
    *(uint8_t*)0x7fff001fef7a = t490;
    *(uint8_t*)0x7fff001fef79 = t491;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t492;
    *(uint8_t*)0x7fff001fefbe = t493;
    *(uint8_t*)0x7fff001fefbd = t494;
    *(uint8_t*)0x7fff001fefbc = t495;
    *(uint8_t*)0x7fff001fefbb = t496;
    *(uint8_t*)0x7fff001fefba = t497;
    *(uint8_t*)0x7fff001fefb9 = t498;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a3914: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e50efe: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e50f0f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1804ffdd2: push rbp
    *(uint8_t*)0x7fff001fee37 = t492;
    *(uint8_t*)0x7fff001fee36 = t493;
    *(uint8_t*)0x7fff001fee35 = t494;
    *(uint8_t*)0x7fff001fee34 = t495;
    *(uint8_t*)0x7fff001fee33 = t496;
    *(uint8_t*)0x7fff001fee32 = t497;
    *(uint8_t*)0x7fff001fee31 = t498;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1804ffe0c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2811;

    // 0x1804ffe2a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x914bb5a5416342b;

    // 0x1804ffe3d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x914bb5a5416342c;

    // 0x1804ffe43: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2879;

    // 0x1804ffe53: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2ae14bbdfbadf97e;

    // 0x1804ffe5a: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x1804ffe69: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2ae14bbdfbadf97d;

    // 0x1804ffe70: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2935;

    // 0x1804ffe77: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2948;

    // 0x1804fffa5: cmp r15, rcx
    *(bytes<0>*)<sym> = t499;

    // 0x1804fffb0: and ecx, r11d
    *(bytes<0>*)<sym> = t500;

    // 0x1804fffba: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t501;
    *(uint8_t*)0x7fff001fedce = t502;
    *(uint8_t*)0x7fff001fedcd = t503;
    *(uint8_t*)0x7fff001fedcc = t504;
    *(uint8_t*)0x7fff001fedcb = t505;
    *(uint8_t*)0x7fff001fedca = t506;
    *(uint8_t*)0x7fff001fedc9 = t507;
    *(uint64_t*)0x7fff001fedc8 = v3333;

    // 0x18050001d: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t508;
    *(uint8_t*)0x7fff001fed2e = t509;
    *(uint8_t*)0x7fff001fed2d = t510;
    *(uint8_t*)0x7fff001fed2c = t511;
    *(uint8_t*)0x7fff001fed2b = t512;
    *(uint8_t*)0x7fff001fed2a = t513;
    *(uint8_t*)0x7fff001fed29 = t514;
    *(uint64_t*)0x7fff001fed28 = v3454;

    // 0x180500044: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t515;
    *(uint8_t*)0x7fff001fedbe = t516;
    *(uint8_t*)0x7fff001fedbd = t517;
    *(uint8_t*)0x7fff001fedbc = t518;
    *(uint8_t*)0x7fff001fedbb = t519;
    *(uint8_t*)0x7fff001fedba = t520;
    *(uint8_t*)0x7fff001fedb9 = t521;
    *(uint64_t*)0x7fff001fedb8 = v3493;

    // 0x180500055: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x1;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xfc;
    *(uint64_t*)0x7fff001fed30 = v3516;

    // 0x180500063: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3538;

    // 0x180500070: mov r9d, ecx
    *(bytes<0>*)<sym> = t522;

    // 0x180500073: and r9d, r12d
    *(bytes<0>*)<sym> = t523;

    // 0x180500076: add eax, ecx
    *(bytes<0>*)<sym> = t524;

    // 0x180500078: and eax, r12d
    *(bytes<0>*)<sym> = t525;

    // 0x180500082: mov r11d, r10d
    *(bytes<0>*)<sym> = t526;

    // 0x180500085: and r11d, r12d
    *(bytes<0>*)<sym> = t527;

    // 0x18050008a: cmp r9d, eax
    *(bytes<0>*)<sym> = t528;

    // 0x180500091: lea r9d, [rsi + r14]
    *(bytes<0>*)<sym> = t529;

    // 0x180500095: add r10d, r9d
    *(bytes<0>*)<sym> = t530;

    // 0x1805000a2: and r14d, r12d
    *(bytes<0>*)<sym> = t531;

    // 0x1805000a9: add ecx, edx
    *(bytes<0>*)<sym> = t532;

    // 0x1805000ae: cmp r11d, r14d
    *(bytes<0>*)<sym> = t533;

    // 0x1805000b8: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = t534;

    // 0x1805000c3: and r11d, esi
    *(bytes<0>*)<sym> = t535;

    // 0x1805000c6: or r11d, r10d
    *(bytes<0>*)<sym> = t536;

    // 0x1805000c9: add r11d, ecx
    *(bytes<0>*)<sym> = t537;

    // 0x1805000e0: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t538;
    *(uint8_t*)0x7fff001fed16 = t539;
    *(uint8_t*)0x7fff001fed15 = t540;
    *(uint8_t*)0x7fff001fed14 = t541;
    *(uint8_t*)0x7fff001fed13 = t542;
    *(uint8_t*)0x7fff001fed12 = t543;
    *(uint8_t*)0x7fff001fed11 = t544;
    *(uint64_t*)0x7fff001fed10 = v3749;

    // 0x1805000f5: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x180500103: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t545;
    *(uint8_t*)0x7fff001fed06 = t546;
    *(uint8_t*)0x7fff001fed05 = t547;
    *(uint8_t*)0x7fff001fed04 = t548;
    *(uint8_t*)0x7fff001fed03 = t549;
    *(uint8_t*)0x7fff001fed02 = t550;
    *(uint8_t*)0x7fff001fed01 = t551;
    *(uint64_t*)0x7fff001fed00 = v3784;

    // 0x18050010e: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t552;
    *(uint8_t*)0x7fff001fed6e = t553;
    *(uint8_t*)0x7fff001fed6d = t554;
    *(uint8_t*)0x7fff001fed6c = t555;
    *(uint8_t*)0x7fff001fed6b = t556;
    *(uint8_t*)0x7fff001fed6a = t557;
    *(uint8_t*)0x7fff001fed69 = t558;
    *(uint64_t*)0x7fff001fed68 = v3803;

    // 0x180500120: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t559;
    *(uint8_t*)0x7fff001fedfe = t560;
    *(uint8_t*)0x7fff001fedfd = t561;
    *(uint8_t*)0x7fff001fedfc = t562;
    *(uint8_t*)0x7fff001fedfb = t563;
    *(uint8_t*)0x7fff001fedfa = t564;
    *(uint8_t*)0x7fff001fedf9 = t565;
    *(uint64_t*)0x7fff001fedf8 = v3818;

    // 0x180500135: mov qword ptr [rcx + r8], r10
    *(uint8_t*)0x7fff001fedaf = t566;
    *(uint8_t*)0x7fff001fedae = t567;
    *(uint8_t*)0x7fff001fedad = t568;
    *(uint8_t*)0x7fff001fedac = t569;
    *(uint8_t*)0x7fff001fedab = t570;
    *(uint8_t*)0x7fff001fedaa = t571;
    *(uint8_t*)0x7fff001feda9 = t572;
    *(uint64_t*)0x7fff001feda8 = v3831;

    // 0x180500139: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t566;
    *(uint8_t*)0x7fff001fedde = t567;
    *(uint8_t*)0x7fff001feddd = t568;
    *(uint8_t*)0x7fff001feddc = t569;
    *(uint8_t*)0x7fff001feddb = t570;
    *(uint8_t*)0x7fff001fedda = t571;
    *(uint8_t*)0x7fff001fedd9 = t572;
    *(uint64_t*)0x7fff001fedd8 = v3831;

    // 0x180500169: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v3512;

    // 0x18050017d: mov qword ptr [rsi + rcx], r9
    *(uint8_t*)0x7fff001fedaf = t552;
    *(uint8_t*)0x7fff001fedae = t553;
    *(uint8_t*)0x7fff001fedad = t554;
    *(uint8_t*)0x7fff001fedac = t555;
    *(uint8_t*)0x7fff001fedab = t556;
    *(uint8_t*)0x7fff001fedaa = t557;
    *(uint8_t*)0x7fff001feda9 = t558;
    *(uint64_t*)0x7fff001feda8 = v3803;

    // 0x1805001ae: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3971;

    // 0x1805001d0: mov qword ptr [rsi + r8], rdx
    *(uint64_t*)0x7fff001feda8 = v4001;

    // 0x1805001eb: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v3816;

    // 0x1805002c8: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t573;
    *(uint8_t*)0x7fff001fed4e = t574;
    *(uint8_t*)0x7fff001fed4d = t575;
    *(uint8_t*)0x7fff001fed4c = t576;
    *(uint8_t*)0x7fff001fed4b = t577;
    *(uint8_t*)0x7fff001fed4a = t578;
    *(uint8_t*)0x7fff001fed49 = t579;
    *(uint64_t*)0x7fff001fed48 = v4286;

    // 0x1805002e9: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t580;
    *(uint8_t*)0x7fff001fed46 = t581;
    *(uint8_t*)0x7fff001fed45 = t582;
    *(uint8_t*)0x7fff001fed44 = t583;
    *(uint8_t*)0x7fff001fed43 = t584;
    *(uint8_t*)0x7fff001fed42 = t585;
    *(uint8_t*)0x7fff001fed41 = t586;
    *(uint64_t*)0x7fff001fed40 = v4326;

    // 0x1805002f5: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t587;
    *(uint8_t*)0x7fff001fee0e = t588;
    *(uint8_t*)0x7fff001fee0d = t589;
    *(uint8_t*)0x7fff001fee0c = t590;
    *(uint8_t*)0x7fff001fee0b = t591;
    *(uint8_t*)0x7fff001fee0a = t592;
    *(uint8_t*)0x7fff001fee09 = t593;
    *(uint64_t*)0x7fff001fee08 = v4346;

    // 0x1805002f9: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0xd3;
    *(uint8_t*)0x7fff001fede6 = 0x51;
    *(uint8_t*)0x7fff001fede5 = 0x90;
    *(uint8_t*)0x7fff001fede4 = 0x83;
    *(uint8_t*)0x7fff001fede3 = 0xdd;
    *(uint8_t*)0x7fff001fede2 = 0xe2;
    *(uint8_t*)0x7fff001fede1 = 0xdf;
    *(uint64_t*)0x7fff001fede0 = v2798;

    // 0x180500302: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xb0;

    // 0x18050030d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4389;

    // 0x180500377: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t594;
    *(uint8_t*)0x7fff001fed56 = t595;
    *(uint8_t*)0x7fff001fed55 = t596;
    *(uint8_t*)0x7fff001fed54 = t597;
    *(uint8_t*)0x7fff001fed53 = t598;
    *(uint8_t*)0x7fff001fed52 = t599;
    *(uint8_t*)0x7fff001fed51 = t600;
    *(uint64_t*)0x7fff001fed50 = v4516;

    // 0x1805003a6: movzx ecx, r10b
    *(bytes<0>*)<sym> = t601;
    *(bytes<0>*)<sym> = t602;

    // 0x1805003aa: and eax, ecx
    *(bytes<0>*)<sym> = t603;

    // 0x1805003ac: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t604;
    *(uint8_t*)0x7fff001fee16 = t605;
    *(uint8_t*)0x7fff001fee15 = t606;
    *(uint8_t*)0x7fff001fee14 = t607;
    *(uint8_t*)0x7fff001fee13 = t608;
    *(uint8_t*)0x7fff001fee12 = t609;
    *(uint8_t*)0x7fff001fee11 = t610;
    *(uint64_t*)0x7fff001fee10 = v4581;

    // 0x1805003bd: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t611;
    *(uint8_t*)0x7fff001fed3e = t612;
    *(uint8_t*)0x7fff001fed3d = t613;
    *(uint8_t*)0x7fff001fed3c = t614;
    *(uint8_t*)0x7fff001fed3b = t615;
    *(uint8_t*)0x7fff001fed3a = t616;
    *(uint8_t*)0x7fff001fed39 = t617;
    *(uint64_t*)0x7fff001fed38 = v4617;

    // 0x180500436: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t618;
    *(uint8_t*)0x7fff001fed7e = t619;
    *(uint8_t*)0x7fff001fed7d = t620;
    *(uint8_t*)0x7fff001fed7c = t621;
    *(uint8_t*)0x7fff001fed7b = t622;
    *(uint8_t*)0x7fff001fed7a = t623;
    *(uint8_t*)0x7fff001fed79 = t624;
    *(uint64_t*)0x7fff001fed78 = v4760;

    // 0x180500452: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4798;

    // 0x18050048c: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x7fff001fedaf = 0xf1;
    *(uint8_t*)0x7fff001fedae = 0x55;
    *(uint8_t*)0x7fff001fedad = 0xc5;
    *(uint8_t*)0x7fff001fedac = 0x72;
    *(uint8_t*)0x7fff001fedab = 0x1;
    *(uint8_t*)0x7fff001fedaa = 0x97;
    *(uint8_t*)0x7fff001feda9 = 0xd3;
    *(uint64_t*)0x7fff001feda8 = v4853;

    // 0x1805004ac: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4900;

    // 0x1805004c7: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t625;
    *(uint8_t*)0x7fff001fedd6 = t626;
    *(uint8_t*)0x7fff001fedd5 = t627;
    *(uint8_t*)0x7fff001fedd4 = t628;
    *(uint8_t*)0x7fff001fedd3 = t629;
    *(uint8_t*)0x7fff001fedd2 = t630;
    *(uint8_t*)0x7fff001fedd1 = t631;
    *(uint64_t*)0x7fff001fedd0 = v4711;

    // 0x1805004fc: cmp r11, rcx
    *(bytes<0>*)<sym> = t632;

    // 0x180500511: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5021;

    // 0x18050051d: movzx eax, r8b
    *(bytes<0>*)<sym> = t633;
    *(bytes<0>*)<sym> = t634;

    // 0x180500521: and ecx, eax
    *(bytes<0>*)<sym> = t635;

    // 0x180500526: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t636;
    *(uint8_t*)0x7fff001fed76 = t637;
    *(uint8_t*)0x7fff001fed75 = t638;
    *(uint8_t*)0x7fff001fed74 = t639;
    *(uint8_t*)0x7fff001fed73 = t640;
    *(uint8_t*)0x7fff001fed72 = t641;
    *(uint8_t*)0x7fff001fed71 = t642;
    *(uint64_t*)0x7fff001fed70 = v5043;

    // 0x18050055c: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t643;
    *(uint8_t*)0x7fff001fee06 = t644;
    *(uint8_t*)0x7fff001fee05 = t645;
    *(uint8_t*)0x7fff001fee04 = t646;
    *(uint8_t*)0x7fff001fee03 = t647;
    *(uint8_t*)0x7fff001fee02 = t648;
    *(uint8_t*)0x7fff001fee01 = t649;
    *(uint64_t*)0x7fff001fee00 = v5114;

    // 0x1805005a9: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t650;
    *(uint8_t*)0x7fff001feda6 = t651;
    *(uint8_t*)0x7fff001feda5 = t652;
    *(uint8_t*)0x7fff001feda4 = t653;
    *(uint8_t*)0x7fff001feda3 = t654;
    *(uint8_t*)0x7fff001feda2 = t655;
    *(uint8_t*)0x7fff001feda1 = t656;
    *(uint64_t*)0x7fff001feda0 = v5152;

    // 0x180500606: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5310;

    // 0x180500649: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5390;

    // 0x18050065e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5419;

    // 0x1805007f0: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5581;

    // 0x18050082b: and r11d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t657;

    // 0x180500884: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t658;
    *(uint8_t*)0x7fff001fee26 = t659;
    *(uint8_t*)0x7fff001fee25 = t660;
    *(uint8_t*)0x7fff001fee24 = t661;
    *(uint8_t*)0x7fff001fee23 = t662;
    *(uint8_t*)0x7fff001fee22 = t663;
    *(uint8_t*)0x7fff001fee21 = t664;
    *(uint64_t*)0x7fff001fee20 = v6097;

    // 0x1805008b8: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t665;
    *(uint8_t*)0x7fff001fed9e = t666;
    *(uint8_t*)0x7fff001fed9d = t667;
    *(uint8_t*)0x7fff001fed9c = t668;
    *(uint8_t*)0x7fff001fed9b = t669;
    *(uint8_t*)0x7fff001fed9a = t670;
    *(uint8_t*)0x7fff001fed99 = t671;
    *(uint64_t*)0x7fff001fed98 = v6091;

    // 0x1805008fa: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t672;
    *(uint8_t*)0x7fff001fedde = t673;
    *(uint8_t*)0x7fff001feddd = t674;
    *(uint8_t*)0x7fff001feddc = t675;
    *(uint8_t*)0x7fff001feddb = t676;
    *(uint8_t*)0x7fff001fedda = t677;
    *(uint8_t*)0x7fff001fedd9 = t678;
    *(uint64_t*)0x7fff001fedd8 = v6241;

    // 0x180500911: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t679;
    *(uint8_t*)0x7fff001fedee = t680;
    *(uint8_t*)0x7fff001feded = t681;
    *(uint8_t*)0x7fff001fedec = t682;
    *(uint8_t*)0x7fff001fedeb = t683;
    *(uint8_t*)0x7fff001fedea = t684;
    *(uint8_t*)0x7fff001fede9 = t685;
    *(uint64_t*)0x7fff001fede8 = v6289;

    // 0x180500951: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t686;
    *(uint8_t*)0x7fff001fedfe = t687;
    *(uint8_t*)0x7fff001fedfd = t688;
    *(uint8_t*)0x7fff001fedfc = t689;
    *(uint8_t*)0x7fff001fedfb = t690;
    *(uint8_t*)0x7fff001fedfa = t691;
    *(uint8_t*)0x7fff001fedf9 = t692;
    *(uint64_t*)0x7fff001fedf8 = v6379;

    // 0x180500a00: add eax, ecx
    *(bytes<0>*)<sym> = t693;

    // 0x180500a02: and eax, r12d
    *(bytes<0>*)<sym> = t694;

    // 0x180500a20: cmp r15d, eax
    *(bytes<0>*)<sym> = t695;

    // 0x180500a26: add r12d, edx
    *(bytes<0>*)<sym> = t696;

    // 0x180500a29: add r8d, r12d
    *(bytes<0>*)<sym> = t697;

    // 0x180500a2c: and ebx, r8d
    *(bytes<0>*)<sym> = t698;

    // 0x180500a3a: add ecx, dword ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = t699;

    // 0x180500a43: cmp r9d, ebx
    *(bytes<0>*)<sym> = t700;

    // 0x180500a4c: test r12d, 0x3fffff
    *(bytes<0>*)<sym> = t701;

    // 0x180500a56: and ebx, edx
    *(bytes<0>*)<sym> = t702;

    // 0x180500a58: or ebx, r15d
    *(bytes<0>*)<sym> = t703;

    // 0x180500a5b: add ebx, ecx
    *(bytes<0>*)<sym> = t704;

    // 0x180500af8: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t705;
    *(uint8_t*)0x7fff001fee46 = t706;
    *(uint8_t*)0x7fff001fee45 = t707;
    *(uint8_t*)0x7fff001fee44 = t708;
    *(uint8_t*)0x7fff001fee43 = t709;
    *(uint8_t*)0x7fff001fee42 = t710;
    *(uint8_t*)0x7fff001fee41 = t711;
    *(uint64_t*)0x7fff001fee40 = v6897;

    // 0x180500b00: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t712;
    *(uint8_t*)0x7fff001fee4e = t713;
    *(uint8_t*)0x7fff001fee4d = t714;
    *(uint8_t*)0x7fff001fee4c = t715;
    *(uint8_t*)0x7fff001fee4b = t716;
    *(uint8_t*)0x7fff001fee4a = t717;
    *(uint8_t*)0x7fff001fee49 = t718;
    *(uint64_t*)0x7fff001fee48 = v6910;

    // 0x180500b09: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t719;
    *(uint8_t*)0x7fff001feebe = t720;
    *(uint8_t*)0x7fff001feebd = t721;
    *(uint8_t*)0x7fff001feebc = t722;
    *(uint8_t*)0x7fff001feebb = t723;
    *(uint8_t*)0x7fff001feeba = t724;
    *(uint8_t*)0x7fff001feeb9 = t725;
    *(uint64_t*)0x7fff001feeb8 = v6923;

    // 0x180500b0e: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t726;
    *(uint8_t*)0x7fff001feec6 = t727;
    *(uint8_t*)0x7fff001feec5 = t728;
    *(uint8_t*)0x7fff001feec4 = t729;
    *(uint8_t*)0x7fff001feec3 = t730;
    *(uint8_t*)0x7fff001feec2 = t731;
    *(uint8_t*)0x7fff001feec1 = t732;
    *(uint64_t*)0x7fff001feec0 = v6489;

    // 0x180500b16: mov qword ptr [r12 + 0xc0], rcx
    *(uint8_t*)0x7fff001fef07 = t733;
    *(uint8_t*)0x7fff001fef06 = t734;
    *(uint8_t*)0x7fff001fef05 = t735;
    *(uint8_t*)0x7fff001fef04 = t736;
    *(uint8_t*)0x7fff001fef03 = t737;
    *(uint8_t*)0x7fff001fef02 = t738;
    *(uint8_t*)0x7fff001fef01 = t739;
    *(uint64_t*)0x7fff001fef00 = v6871;

    // 0x180500b31: movzx ecx, dl
    *(bytes<0>*)<sym> = t740;
    *(bytes<0>*)<sym> = t741;

    // 0x180500b46: mov qword ptr [r12 + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t742;
    *(uint8_t*)0x7fff001fef66 = t743;
    *(uint8_t*)0x7fff001fef65 = t744;
    *(uint8_t*)0x7fff001fef64 = t745;
    *(uint8_t*)0x7fff001fef63 = t746;
    *(uint8_t*)0x7fff001fef62 = t747;
    *(uint8_t*)0x7fff001fef61 = t748;
    *(uint64_t*)0x7fff001fef60 = v7007;

    // 0x180500b7f: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t749;
    *(uint8_t*)0x7fff001fefb6 = t750;
    *(uint8_t*)0x7fff001fefb5 = t751;
    *(uint8_t*)0x7fff001fefb4 = t752;
    *(uint8_t*)0x7fff001fefb3 = t753;
    *(uint8_t*)0x7fff001fefb2 = t754;
    *(uint8_t*)0x7fff001fefb1 = t755;
    *(uint64_t*)0x7fff001fefb0 = v7066;

    // 0x180500c05: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t756;
    *(uint8_t*)0x7fff001fefde = t757;
    *(uint8_t*)0x7fff001fefdd = t758;
    *(uint8_t*)0x7fff001fefdc = t759;
    *(uint8_t*)0x7fff001fefdb = t760;
    *(uint8_t*)0x7fff001fefda = t761;
    *(uint8_t*)0x7fff001fefd9 = t762;
    *(uint64_t*)0x7fff001fefd8 = v7198;

    // 0x180500ca5: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t763;
    *(uint8_t*)0x7fff001fefe6 = t764;
    *(uint8_t*)0x7fff001fefe5 = t765;
    *(uint8_t*)0x7fff001fefe4 = t766;
    *(uint8_t*)0x7fff001fefe3 = t767;
    *(uint8_t*)0x7fff001fefe2 = t768;
    *(uint8_t*)0x7fff001fefe1 = t769;
    *(uint64_t*)0x7fff001fefe0 = v7401;

    // 0x1803b9f44: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x9f;
    *(uint64_t*)0x7fff001fee38 = 0x1803b9f49;

    // 0x1803b9f51: call 0x1801a2674
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x9f;
    *(uint64_t*)0x7fff001feff8 = 0x1803b9f56;

    // 0x1801a2674: push r15
    *(uint8_t*)0x7fff001feff7 = t770;
    *(uint8_t*)0x7fff001feff6 = t771;
    *(uint8_t*)0x7fff001feff5 = t772;
    *(uint8_t*)0x7fff001feff4 = t773;
    *(uint8_t*)0x7fff001feff3 = t774;
    *(uint8_t*)0x7fff001feff2 = t775;
    *(uint8_t*)0x7fff001feff1 = t776;
    *(uint64_t*)0x7fff001feff0 = v7652;

    // 0x1801a2676: push r14
    *(uint8_t*)0x7fff001fefef = t777;
    *(uint8_t*)0x7fff001fefee = t778;
    *(uint8_t*)0x7fff001fefed = t779;
    *(uint8_t*)0x7fff001fefec = t780;
    *(uint8_t*)0x7fff001fefeb = t781;
    *(uint8_t*)0x7fff001fefea = t782;
    *(uint8_t*)0x7fff001fefe9 = t783;
    *(uint64_t*)0x7fff001fefe8 = v7656;

    // 0x1801a2678: push r13
    *(uint8_t*)0x7fff001fefe7 = t784;
    *(uint8_t*)0x7fff001fefe6 = t785;
    *(uint8_t*)0x7fff001fefe5 = t786;
    *(uint8_t*)0x7fff001fefe4 = t787;
    *(uint8_t*)0x7fff001fefe3 = t788;
    *(uint8_t*)0x7fff001fefe2 = t789;
    *(uint8_t*)0x7fff001fefe1 = t790;
    *(uint64_t*)0x7fff001fefe0 = v7676;

    // 0x1801a267a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7666;

    // 0x1801a267c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t791;
    *(uint8_t*)0x7fff001fefd6 = t792;
    *(uint8_t*)0x7fff001fefd5 = t793;
    *(uint8_t*)0x7fff001fefd4 = t794;
    *(uint8_t*)0x7fff001fefd3 = t795;
    *(uint8_t*)0x7fff001fefd2 = t796;
    *(uint8_t*)0x7fff001fefd1 = t797;
    *(uint64_t*)0x7fff001fefd0 = v7672;

    // 0x1801a267d: push rdi
    *(uint8_t*)0x7fff001fefcf = t798;
    *(uint8_t*)0x7fff001fefce = t799;
    *(uint8_t*)0x7fff001fefcd = t800;
    *(uint8_t*)0x7fff001fefcc = t801;
    *(uint8_t*)0x7fff001fefcb = t802;
    *(uint8_t*)0x7fff001fefca = t803;
    *(uint8_t*)0x7fff001fefc9 = t804;
    *(uint64_t*)0x7fff001fefc8 = v7630;

    // 0x1801a267e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t805;
    *(uint8_t*)0x7fff001fefc6 = t806;
    *(uint8_t*)0x7fff001fefc5 = t807;
    *(uint8_t*)0x7fff001fefc4 = t808;
    *(uint8_t*)0x7fff001fefc3 = t809;
    *(uint8_t*)0x7fff001fefc2 = t810;
    *(uint8_t*)0x7fff001fefc1 = t811;
    *(uint64_t*)0x7fff001fefc0 = v7686;

    // 0x1801a267f: push rbx
    *(uint8_t*)0x7fff001fefbf = t812;
    *(uint8_t*)0x7fff001fefbe = t813;
    *(uint8_t*)0x7fff001fefbd = t814;
    *(uint8_t*)0x7fff001fefbc = t815;
    *(uint8_t*)0x7fff001fefbb = t816;
    *(uint8_t*)0x7fff001fefba = t817;
    *(uint8_t*)0x7fff001fefb9 = t818;
    *(uint64_t*)0x7fff001fefb8 = v7664;

    // 0x1801a26df: mov qword ptr [rcx], 0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x0;

    // 0x1801a26ee: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fefb7 = t819;
    *(uint8_t*)0x7fff001fefb6 = t820;
    *(uint8_t*)0x7fff001fefb5 = t821;
    *(uint8_t*)0x7fff001fefb4 = t822;
    *(uint8_t*)0x7fff001fefb3 = t823;
    *(uint8_t*)0x7fff001fefb2 = t824;
    *(uint8_t*)0x7fff001fefb1 = t825;
    *(uint64_t*)0x7fff001fefb0 = v7814;

    // 0x1801a2734: mov qword ptr [rsp + 0x38], r9
    *(uint8_t*)0x7fff001fef5f = t826;
    *(uint8_t*)0x7fff001fef5e = t827;
    *(uint8_t*)0x7fff001fef5d = t828;
    *(uint8_t*)0x7fff001fef5c = t829;
    *(uint8_t*)0x7fff001fef5b = t830;
    *(uint8_t*)0x7fff001fef5a = t831;
    *(uint8_t*)0x7fff001fef59 = t832;
    *(uint64_t*)0x7fff001fef58 = v7935;

    // 0x1801a276c: mov qword ptr [rsp + 0x80], r10
    *(uint8_t*)0x7fff001fefa7 = t833;
    *(uint8_t*)0x7fff001fefa6 = t834;
    *(uint8_t*)0x7fff001fefa5 = t835;
    *(uint8_t*)0x7fff001fefa4 = t836;
    *(uint8_t*)0x7fff001fefa3 = t837;
    *(uint8_t*)0x7fff001fefa2 = t838;
    *(uint8_t*)0x7fff001fefa1 = t839;
    *(uint64_t*)0x7fff001fefa0 = v7986;

    // 0x1801a277a: call rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x80;
    *(uint8_t*)0x7fff001fef1a = 0x1a;
    *(uint8_t*)0x7fff001fef19 = 0x27;
    *(uint64_t*)0x7fff001fef18 = 0x1801a277c;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fef17 = t840;
    *(uint8_t*)0x7fff001fef16 = t841;
    *(uint8_t*)0x7fff001fef15 = t842;
    *(uint8_t*)0x7fff001fef14 = t843;
    *(uint8_t*)0x7fff001fef13 = t844;
    *(uint8_t*)0x7fff001fef12 = t845;
    *(uint8_t*)0x7fff001fef11 = t846;
    *(uint64_t*)0x7fff001fef10 = v7979;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef0f = t798;
    *(uint8_t*)0x7fff001fef0e = t799;
    *(uint8_t*)0x7fff001fef0d = t800;
    *(uint8_t*)0x7fff001fef0c = t801;
    *(uint8_t*)0x7fff001fef0b = t802;
    *(uint8_t*)0x7fff001fef0a = t803;
    *(uint8_t*)0x7fff001fef09 = t804;
    *(uint64_t*)0x7fff001fef08 = v7630;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef07 = t847;
    *(uint8_t*)0x7fff001fef06 = t848;
    *(uint8_t*)0x7fff001fef05 = t849;
    *(uint8_t*)0x7fff001fef04 = t850;
    *(uint8_t*)0x7fff001fef03 = t851;
    *(uint8_t*)0x7fff001fef02 = t852;
    *(uint8_t*)0x7fff001fef01 = t853;
    *(uint64_t*)0x7fff001fef00 = v7812;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t854;
```
