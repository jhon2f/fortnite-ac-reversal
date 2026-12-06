# Devirtualized pseudocode — chain bdll_1803a9681

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a9681` |
| seed | `0x43e0cf40c784b9f8` |
| insns_emulated | `1605` |
| expected_insns | `1544` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803d9899` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1351 |
| raw mem_writes | 2042 |
| stmts after lifting | 3393 |
| constant-only writes before fold | 1615 |
| constant-only writes after fold  | 1615 |
| byte-stores coalesced | 221 |
| stmts killed by DCE | 1261 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x7fff001feff8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff008
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2878 ^ v2876)
    t2 = (v2880 * v2876)
    t3 = (v2891 >> 0x3c)
    t4 = (v2900 >> 0x20)
    t5 = (v2902 >> (zext<64>(extract<7:0>(v2893)) & 0x3f))
    t6 = (v2918 ^ v2916)
    t7 = (v2922 * v2916)
    t8 = (v2933 >> 0x3c)
    t9 = (v2942 >> 0x20)
   t10 = (v2944 >> (zext<64>(extract<7:0>(v2935)) & 0x3f))
   t11 = (v2909 ^ v2887)
   t12 = (v2958 * v2876)
   t13 = (v2951 ^ v2929)
   t14 = (v2969 * v2916)
   t15 = (v2965 ^ v2976)
   t16 = (v2987 + v2980)
   t17 = (v2999 ^ v2997)
   t18 = (v3001 * v2997)
   t19 = (v3012 >> 0x3c)
   t20 = (v3021 >> 0x20)
   t21 = (v3023 >> (zext<64>(extract<7:0>(v3014)) & 0x3f))
   t22 = (v3030 ^ v3008)
   t23 = (v3037 * v2997)
   t24 = (v3044 ^ v2976)
   t25 = (v3055 ^ v3048)
   t26 = (v3066 ^ v3064)
   t27 = (v3081 * v3064)
   t28 = (v3092 >> 0x3c)
   t29 = (v3101 >> 0x20)
   t30 = (v3103 >> (zext<64>(extract<7:0>(v3094)) & 0x3f))
   t31 = (v3110 ^ v3088)
   t32 = (v3119 * v3064)
   t33 = (v3153 ^ v2976)
   t34 = (v3164 ^ v3157)
   t35 = (v3166 | v3057)
   t36 = concat(0x0, ((v3185 == 1) ? 0x1 : 0x0))
   t37 = (v3191 ^ v3189)
   t38 = (v3193 * v3189)
   t39 = (v3204 >> 0x3c)
   t40 = (v3213 >> 0x20)
   t41 = (v3215 >> (zext<64>(extract<7:0>(v3206)) & 0x3f))
   t42 = (v3222 ^ v3200)
   t43 = (v3229 * v3189)
   t44 = (v3236 ^ v2976)
   t45 = concat(0x0, ((v3262 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3281)
   t47 = (v3282 * v2989)
   t48 = (v3308 + v3291)
   t49 = zext<?>(v3411)
   t50 = zext<?>(v3414)
   t51 = (v3422 >> 0x1e)
   t52 = concat(0x0, ((v3440 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v3448)
   t54 = (v3457 << 0x1e)
   t55 = (v3415 | v3459)
   t56 = (v3277 >> 0x3c)
   t57 = concat(extract<63:8>(v3459), ((v3485 == 1) ? 0x1 : 0x0))
   t58 = concat(0x0, (((v3440 == 1) ? 0x1 : 0x0) & ((v3485 == 1) ? 0x1 : 0x0)))
   t59 = concat(0x0, ((((v3440 == 1) ? 0x1 : 0x0) & ((v3485 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3473)))
   t60 = (v3504 & v3466)
   t61 = zext<?>(v3514)
   t62 = (v3515 << 0x3c)
   t63 = (v3506 - v3310)
   t64 = (v3524 + v3517)
   t65 = (v3821 - v3291)
   t66 = (v3823 + 0x49301)
   t67 = (v3998 - v4005)
   t68 = (v4015 + v4007)
   t69 = (v4037 - v4029)
   t70 = (v4049 ^ v4047)
   t71 = (v4051 * v4047)
   t72 = (v4062 >> 0x3c)
   t73 = (v4071 >> 0x20)
   t74 = (v4073 >> (zext<64>(extract<7:0>(v4064)) & 0x3f))
   t75 = (v4089 ^ v4087)
   t76 = (v4091 * v4087)
   t77 = (v4102 >> 0x3c)
   t78 = (v4111 >> 0x20)
   t79 = (v4113 >> (zext<64>(extract<7:0>(v4104)) & 0x3f))
   t80 = (v4080 ^ v4058)
   t81 = (v4127 * v4047)
   t82 = (v4120 ^ v4098)
   t83 = (v4138 * v4087)
   t84 = (v4145 ^ v4134)
   t85 = (v4156 ^ v4149)
   t86 = (v4167 ^ v4165)
   t87 = (v4169 * v4165)
   t88 = (v4180 >> 0x3c)
   t89 = (v4189 >> 0x20)
   t90 = (v4191 >> (zext<64>(extract<7:0>(v4182)) & 0x3f))
   t91 = (v4198 ^ v4176)
   t92 = (v4205 * v4165)
   t93 = (v4212 ^ v4134)
   t94 = (v4223 ^ v4216)
   t95 = (v4225 | v4158)
   t96 = concat(0x0, ((v4254 == 1) ? 0x1 : 0x0))
   t97 = (v4267 ^ v4265)
   t98 = (v4269 * v4265)
   t99 = (v4280 >> 0x3c)
  t100 = (v4289 >> 0x20)
  t101 = (v4291 >> (zext<64>(extract<7:0>(v4282)) & 0x3f))
  t102 = (v4298 ^ v4276)
  t103 = (v4305 * v4265)
  t104 = (v4312 ^ v4134)
  t105 = concat(0x0, ((v4338 == 1) ? 0x1 : 0x0))
  t106 = (v3289 ^ v4351)
  t107 = (v4353 * v4351)
  t108 = (v4364 >> 0x3c)
  t109 = (v4373 >> 0x20)
  t110 = (v4375 >> (zext<64>(extract<7:0>(v4366)) & 0x3f))
  t111 = (v4382 ^ v4360)
  t112 = (v4389 * v4351)
  t113 = (v4396 ^ v4134)
  t114 = (v4400 - v3291)
  t115 = (v4441 + v4433)
  t116 = (v4469 + v4461)
  t117 = (v4491 - v3291)
  t118 = (v4513 + v4505)
  t119 = (v4536 - v4534)
  t120 = (v4688 + v4686)
  t121 = (v4706 + v4698)
  t122 = (v4786 + v4483)
  t123 = zext<?>(v4849)
  t124 = zext<?>(v4964)
  t125 = zext<?>(v5117)
  t126 = zext<?>(v5156)
  t127 = zext<?>(v5233)
  t128 = zext<?>(v5272)
  t129 = zext<?>(v5311)
  t130 = zext<?>(v5426)
  t131 = zext<?>(v5541)
  t132 = zext<?>(v5580)
  t133 = zext<?>(v5733)
  t134 = (v5869 + v5867)
  t135 = (v5890 + v5867)
  t136 = (v5871 + 0x17fffb669)
  t137 = (v5919 + v5911)
  t138 = concat(0x0, (((~(v5970) & ~(v5974)) == 1) ? 0x1 : 0x0))
  t139 = (v5978 ^ v5957)
  t140 = (v5980 + 0x7fff001ff000)
  t141 = (v6006 + v5998)
  t142 = (v6018 ^ v5957)
  t143 = (v6027 + v6020)
  t144 = (v6039 ^ v6037)
  t145 = (v6041 * v6037)
  t146 = (v6052 >> 0x3c)
  t147 = (v6061 >> 0x20)
  t148 = (v6063 >> (zext<64>(extract<7:0>(v6054)) & 0x3f))
  t149 = (v6079 ^ v6077)
  t150 = (v6083 * v6077)
  t151 = (v6094 >> 0x3c)
  t152 = (v6103 >> 0x20)
  t153 = (v6105 >> (zext<64>(extract<7:0>(v6096)) & 0x3f))
  t154 = (v6070 ^ v6048)
  t155 = (v6119 * v6037)
  t156 = (v6112 ^ v6090)
  t157 = (v6130 * v6077)
  t158 = (v6126 ^ v6137)
  t159 = (v6148 + v6141)
  t160 = (v6160 ^ v6158)
  t161 = (v6162 * v6158)
  t162 = (v6173 >> 0x3c)
  t163 = (v6182 >> 0x20)
  t164 = (v6184 >> (zext<64>(extract<7:0>(v6175)) & 0x3f))
  t165 = (v6191 ^ v6169)
  t166 = (v6198 * v6158)
  t167 = (v6205 ^ v6137)
  t168 = (v6216 ^ v6209)
  t169 = (v6227 ^ v6225)
  t170 = (v6242 * v6225)
  t171 = (v6253 >> 0x3c)
  t172 = (v6262 >> 0x20)
  t173 = (v6264 >> (zext<64>(extract<7:0>(v6255)) & 0x3f))
  t174 = (v6271 ^ v6249)
  t175 = (v6287 - v6278)
  t176 = (v6302 * v5976)
  t177 = (v6280 * v6225)
  t178 = (v6314 ^ v6137)
  t179 = (v6325 ^ v6318)
  t180 = (v6327 | v6218)
  t181 = concat(0x0, ((v6346 == 1) ? 0x1 : 0x0))
  t182 = (v6352 ^ v6350)
  t183 = (v6354 * v6350)
  t184 = (v6365 >> 0x3c)
  t185 = (v6374 >> 0x20)
  t186 = (v6376 >> (zext<64>(extract<7:0>(v6367)) & 0x3f))
  t187 = (v6383 ^ v6361)
  t188 = (v6390 * v6350)
  t189 = (v6397 ^ v6137)
  t190 = concat(0x0, ((v6423 == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v6442)
  t192 = (v6443 * v6150)
  t193 = (v6484 ^ v6486)
  t194 = (v6497 + v6488)
  t195 = (v6513 + v6505)
  t196 = (v6515 * v5976)
  t197 = (v6469 + v6452)
  t198 = zext<?>(v6572)
  t199 = zext<?>(v6575)
  t200 = (v6583 >> 0x1e)
  t201 = concat(0x0, ((v6601 == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v6609)
  t203 = (v6618 << 0x1e)
  t204 = (v6576 | v6620)
  t205 = (v6438 >> 0x3c)
  t206 = concat(extract<63:8>(v6620), ((v6646 == 1) ? 0x1 : 0x0))
  t207 = concat(0x0, (((v6601 == 1) ? 0x1 : 0x0) & ((v6646 == 1) ? 0x1 : 0x0)))
  t208 = concat(0x0, ((((v6601 == 1) ? 0x1 : 0x0) & ((v6646 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6634)))
  t209 = (v6665 & v6627)
  t210 = zext<?>(v6675)
  t211 = (v6676 << 0x3c)
  t212 = (v6667 - v6471)
  t213 = (v6685 + v6678)
  t214 = (v6701 ^ v6486)
  t215 = (v6712 + v6705)
  t216 = (v6693 * v6523)
  t217 = concat(0x0, (((~(v6737) & ~(v6741)) == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v6960)
  t219 = zext<?>(v6963)
  t220 = zext<?>(v6972)
  t221 = (v6986 - v6452)
  t222 = (v6988 + 0x49301)
  t223 = (v6996 * v6973)
  t224 = (v6452 + v7004)
  t225 = (v7163 - v7170)
  t226 = (v7180 + v7172)
  t227 = (v7202 - v7194)
  t228 = (v7214 ^ v7212)
  t229 = (v7216 * v7212)
  t230 = (v7227 >> 0x3c)
  t231 = (v7236 >> 0x20)
  t232 = (v7238 >> (zext<64>(extract<7:0>(v7229)) & 0x3f))
  t233 = (v7254 ^ v7252)
  t234 = (v7256 * v7252)
  t235 = (v7267 >> 0x3c)
  t236 = (v7276 >> 0x20)
  t237 = (v7278 >> (zext<64>(extract<7:0>(v7269)) & 0x3f))
  t238 = (v7245 ^ v7223)
  t239 = (v7292 * v7212)
  t240 = (v7285 ^ v7263)
  t241 = (v7303 * v7252)
  t242 = (v7310 ^ v7299)
  t243 = (v7321 ^ v7314)
  t244 = (v7332 ^ v7330)
  t245 = (v7334 * v7330)
  t246 = (v7345 >> 0x3c)
  t247 = (v7354 >> 0x20)
  t248 = (v7356 >> (zext<64>(extract<7:0>(v7347)) & 0x3f))
  t249 = (v7363 ^ v7341)
  t250 = (v7370 * v7330)
  t251 = (v7377 ^ v7299)
  t252 = (v7388 ^ v7381)
  t253 = zext<?>(v7399)
  t254 = concat(extract<63:8>(v7400), ((((~(v5970) & ~(v5974)) == 1) ? 0x1 : 0x0) & v5995))
  t255 = zext<?>(v7410)
  t256 = (v7204 * v7411)
  t257 = (v7390 | v7323)
  t258 = concat(extract<63:8>(v7400), ((v7422 == 1) ? 0x1 : 0x0))
  t259 = concat(extract<63:8>(v7400), (((v7422 == 1) ? 0x1 : 0x0) & (((~(v5970) & ~(v5974)) == 1) ? 0x1 : 0x0)))
  t260 = (v7435 ^ v7433)
  t261 = (v7437 * v7433)
  t262 = (v7448 >> 0x3c)
  t263 = (v7457 >> 0x20)
  t264 = (v7459 >> (zext<64>(extract<7:0>(v7450)) & 0x3f))
  t265 = (v7466 ^ v7444)
  t266 = (v7473 * v7433)
  t267 = (v7480 ^ v7299)
  t268 = concat(0x0, ((v7506 == 1) ? 0x1 : 0x0))
  t269 = zext<?>(v7511)
  t270 = zext<?>(v7514)
  t271 = (v6450 ^ v7522)
  t272 = (v7524 * v7522)
  t273 = (v7535 >> 0x3c)
  t274 = (v7544 >> 0x20)
  t275 = (v7546 >> (zext<64>(extract<7:0>(v7537)) & 0x3f))
  t276 = (v7553 ^ v7531)
  t277 = (v7560 * v7522)
  t278 = (v7567 ^ v7299)
  t279 = (v7571 - v6452)
  t280 = (v7594 - v7578)
  t281 = (v7596 - v7413)
  t282 = (v7612 + v7604)
  t283 = (v7578 + v7622)
  t284 = (v7624 + v7413)
  t285 = (v7640 + v7632)
  t286 = (v7614 * v7515)
  t287 = (v7642 + v7650)
  t288 = (v7662 - v6452)
  t289 = (v7664 * v7411)
  t290 = (v7586 - v7672)
  t291 = (v7684 + v7676)
  t292 = (v7686 * v7515)
  t293 = (v7515 | v7411)
  t294 = (v7707 - v7705)
  t295 = (v7709 * v7698)
  t296 = (v7717 + v7705)
  t297 = (v7786 ^ v7788)
  t298 = (v7797 ^ v7788)
  t299 = (v7799 - v7790)
  t300 = (v7814 + v7806)
  t301 = (v7824 + v7790)
  t302 = (v7816 * v7698)
  t303 = (v7826 + v7834)
  t304 = (v7859 + v7857)
  t305 = (v7861 + v7672)
  t306 = (v7877 + v7869)
  t307 = (v7879 + v7694)
  t308 = (v7913 * v7906)
  t309 = (v7906 * v7919)
  t310 = (v7925 + v7921)
  t311 = (v7927 * v7698)
  t312 = (v7915 + v7857)
  t313 = (v7939 + v7935)
  t314 = (v7955 + v7947)
  t315 = (v7957 + v7654)
  t316 = (v7973 + v7987)
  t317 = zext<?>(v8013)
  t318 = zext<?>(v8074)
  t319 = zext<?>(v8525)
  t320 = zext<?>(v8766)
  t321 = (v7993 + v7987)
  t322 = (v8789 & 0xfffffffffffffff0)
  t323 = (v8800 - 0x8)
  t324 = (v8819 + v8817)
  t325 = (v8840 + v8817)
  t326 = (v8821 + 0x17fffb669)
  t327 = (v8869 + v8861)
  t328 = (v8807 - 0x8)
  t329 = (v8881 - 0x50)
  t330 = concat(0x0, (((~(v8920) & ~(v8924)) == 1) ? 0x1 : 0x0))
  t331 = (v8928 ^ v8907)
  t332 = (v8930 + 0x7fff001ff000)
  t333 = (v8956 + v8948)
  t334 = (v8968 ^ v8907)
  t335 = (v8977 + v8970)
  t336 = (v8989 ^ v8987)
  t337 = (v8991 * v8987)
  t338 = (v9002 >> 0x3c)
  t339 = (v9011 >> 0x20)
  t340 = (v9013 >> (zext<64>(extract<7:0>(v9004)) & 0x3f))
  t341 = (v9029 ^ v9027)
  t342 = (v9033 * v9027)
  t343 = (v9044 >> 0x3c)
  t344 = (v9053 >> 0x20)
  t345 = (v9055 >> (zext<64>(extract<7:0>(v9046)) & 0x3f))
  t346 = (v9020 ^ v8998)
  t347 = (v9069 * v8987)
  t348 = (v9062 ^ v9040)
  t349 = (v9080 * v9027)
  t350 = (v9076 ^ v9087)
  t351 = (v9098 + v9091)
  t352 = (v9110 ^ v9108)
  t353 = (v9112 * v9108)
  t354 = (v9123 >> 0x3c)
  t355 = (v9132 >> 0x20)
  t356 = (v9134 >> (zext<64>(extract<7:0>(v9125)) & 0x3f))
  t357 = (v9141 ^ v9119)
  t358 = (v9148 * v9108)
  t359 = (v9155 ^ v9087)
  t360 = (v9166 ^ v9159)
  t361 = (v9177 ^ v9175)
  t362 = (v9192 * v9175)
  t363 = (v9203 >> 0x3c)
  t364 = (v9212 >> 0x20)
  t365 = (v9214 >> (zext<64>(extract<7:0>(v9205)) & 0x3f))
  t366 = (0xffffffffffffffb0 + v8893)
  t367 = (v9221 ^ v9199)
  t368 = (v9237 - v9228)
  t369 = (v9252 * v8926)
  t370 = (v9230 * v9175)
  t371 = (v9264 ^ v9087)
  t372 = (v9275 ^ v9268)
  t373 = (v9277 | v9168)
  t374 = concat(0x0, ((v9296 == 1) ? 0x1 : 0x0))
  t375 = (v9302 ^ v9300)
  t376 = (v9304 * v9300)
  t377 = (v9315 >> 0x3c)
  t378 = (v9324 >> 0x20)
  t379 = (v9326 >> (zext<64>(extract<7:0>(v9317)) & 0x3f))
  t380 = (v9333 ^ v9311)
  t381 = (v9340 * v9300)
  t382 = (v9347 ^ v9087)
  t383 = concat(0x0, ((v9373 == 1) ? 0x1 : 0x0))
  t384 = zext<?>(v9392)
  t385 = (v9393 * v9100)
  t386 = (v9434 ^ v9436)
  t387 = (v9445 - v9421)
  t388 = (v9447 + v9438)
  t389 = (v9463 + v9455)
  t390 = (v9465 * v8926)
  t391 = (v9419 + v9402)
  t392 = zext<?>(v9522)
  t393 = zext<?>(v9525)
  t394 = (v9533 >> 0x1e)
  t395 = concat(0x0, ((v9551 == 1) ? 0x1 : 0x0))
  t396 = zext<?>(v9559)
  t397 = (v9568 << 0x1e)
  t398 = (v9526 | v9570)
  t399 = (v9388 >> 0x3c)
  t400 = concat(extract<63:8>(v9570), ((v9596 == 1) ? 0x1 : 0x0))
  t401 = concat(0x0, (((v9551 == 1) ? 0x1 : 0x0) & ((v9596 == 1) ? 0x1 : 0x0)))
  t402 = concat(0x0, ((((v9551 == 1) ? 0x1 : 0x0) & ((v9596 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9584)))
  t403 = (v9615 & v9577)
  t404 = zext<?>(v9625)
  t405 = (v9626 << 0x3c)
  t406 = (v9617 - v9421)
  t407 = (v9635 + v9628)
  t408 = (v9651 ^ v9436)
  t409 = (v9662 + v9655)
  t410 = (v9643 * v9473)
  t411 = zext<?>(v9693)
  t412 = concat(0x0, (((~(v9687) & ~(v9691)) == 1) ? 0x1 : 0x0))
  t413 = zext<?>(v9911)
  t414 = zext<?>(v9914)
  t415 = zext<?>(v9923)
  t416 = (v9937 - v9402)
  t417 = (v9939 + 0x49301)
  t418 = (v9947 * v9924)
  t419 = (v9402 + v9955)
  t420 = (v10114 - v10121)
  t421 = (v10131 + v10123)
  t422 = (v10153 - v10145)
  t423 = (v10165 ^ v10163)
  t424 = (v10167 * v10163)
  t425 = (v10178 >> 0x3c)
  t426 = (v10187 >> 0x20)
  t427 = (v10189 >> (zext<64>(extract<7:0>(v10180)) & 0x3f))
  t428 = (v10205 ^ v10203)
  t429 = (v10207 * v10203)
  t430 = (v10218 >> 0x3c)
  t431 = (v10227 >> 0x20)
  t432 = (v10229 >> (zext<64>(extract<7:0>(v10220)) & 0x3f))
  t433 = (v10196 ^ v10174)
  t434 = (v10243 * v10163)
  t435 = (v10236 ^ v10214)
  t436 = (v10254 * v10203)
  t437 = (v10261 ^ v10250)
  t438 = (v10272 ^ v10265)
  t439 = (v10283 ^ v10281)
  t440 = (v10285 * v10281)
  t441 = (v10296 >> 0x3c)
  t442 = (v10305 >> 0x20)
  t443 = (v10307 >> (zext<64>(extract<7:0>(v10298)) & 0x3f))
  t444 = (v10314 ^ v10292)
  t445 = (v10321 * v10281)
  t446 = (v10328 ^ v10250)
  t447 = (v10339 ^ v10332)
  t448 = zext<?>(v10350)
  t449 = concat(extract<63:8>(v10351), ((((~(v8920) & ~(v8924)) == 1) ? 0x1 : 0x0) & v8945))
  t450 = zext<?>(v10361)
  t451 = (v10155 * v10362)
  t452 = (v10341 | v10274)
  t453 = concat(extract<63:8>(v10351), ((v10373 == 1) ? 0x1 : 0x0))
  t454 = concat(extract<63:8>(v10351), (((v10373 == 1) ? 0x1 : 0x0) & (((~(v8920) & ~(v8924)) == 1) ? 0x1 : 0x0)))
  t455 = (v10386 ^ v10384)
  t456 = (v10388 * v10384)
  t457 = (v10399 >> 0x3c)
  t458 = (v10408 >> 0x20)
  t459 = (v10410 >> (zext<64>(extract<7:0>(v10401)) & 0x3f))
  t460 = (v10417 ^ v10395)
  t461 = (v10424 * v10384)
  t462 = (v10431 ^ v10250)
  t463 = concat(0x0, ((v10457 == 1) ? 0x1 : 0x0))
  t464 = zext<?>(v10462)
  t465 = zext<?>(v10465)
  t466 = (v9400 ^ v10473)
  t467 = (v10475 * v10473)
  t468 = (v10486 >> 0x3c)
  t469 = (v10495 >> 0x20)
  t470 = (v10497 >> (zext<64>(extract<7:0>(v10488)) & 0x3f))
  t471 = (v10504 ^ v10482)
  t472 = (v10511 * v10473)
  t473 = (v10518 ^ v10250)
  t474 = (v10522 - v9402)
  t475 = (v10545 - v10529)
  t476 = (v10547 - v10364)
  t477 = (v10563 + v10555)
  t478 = (v10529 + v10573)
  t479 = (v10575 + v10364)
  t480 = (v10591 + v10583)
  t481 = (v10565 * v10466)
  t482 = (v10593 + v10601)
  t483 = (v10613 - v9402)
  t484 = (v10615 * v10362)
  t485 = (v10537 - v10623)
  t486 = (v10635 + v10627)
  t487 = (v10637 * v10466)
  t488 = (v10466 | v10362)
  t489 = (v10658 - v10656)
  t490 = (v10660 * v10649)
  t491 = (v10668 + v10656)
  t492 = (v10706 * v10649)
  t493 = (v10737 ^ v10739)
  t494 = (v10748 ^ v10739)
  t495 = (v10750 - v10741)
  t496 = (v10765 + v10757)
  t497 = (v10775 + v10741)
  t498 = (v10767 * v10649)
  t499 = (v10777 + v10785)
  t500 = (v10810 + v10808)
  t501 = (v10812 + v10623)
  t502 = (v10828 + v10820)
  t503 = (v10830 + v10645)
  t504 = (v10864 * v10857)
  t505 = (v10857 * v10870)
  t506 = (v10876 + v10872)
  t507 = (v10878 * v10649)
  t508 = (v10866 + v10808)
  t509 = (v10890 + v10886)
  t510 = (v10906 + v10898)
  t511 = (v10908 + v10605)
  t512 = (v8895 + 0x50)
  t513 = (v10926 + 0x8)
  t514 = (v10938 - 0x8)
  t515 = (v10940 + 0x8)
  t516 = (0x1c0 + v11015)
  t517 = (v11016 + 0x8)
  t518 = extract<63:56>(v2059)
  t519 = extract<55:48>(v2059)
  t520 = extract<47:40>(v2059)
  t521 = extract<39:32>(v2059)
  t522 = extract<31:24>(v2059)
  t523 = extract<23:16>(v2059)
  t524 = extract<15:8>(v2059)
  t525 = extract<63:56>(v2050)
  t526 = extract<55:48>(v2050)
  t527 = extract<47:40>(v2050)
  t528 = extract<39:32>(v2050)
  t529 = extract<31:24>(v2050)
  t530 = extract<23:16>(v2050)
  t531 = extract<15:8>(v2050)
  t532 = extract<63:56>(v2056)
  t533 = extract<55:48>(v2056)
  t534 = extract<47:40>(v2056)
  t535 = extract<39:32>(v2056)
  t536 = extract<31:24>(v2056)
  t537 = extract<23:16>(v2056)
  t538 = extract<15:8>(v2056)
  t539 = extract<63:56>(v2048)
  t540 = extract<55:48>(v2048)
  t541 = extract<47:40>(v2048)
  t542 = extract<39:32>(v2048)
  t543 = extract<31:24>(v2048)
  t544 = extract<23:16>(v2048)
  t545 = extract<15:8>(v2048)
  t546 = extract<63:56>(v2049)
  t547 = extract<55:48>(v2049)
  t548 = extract<47:40>(v2049)
  t549 = extract<39:32>(v2049)
  t550 = extract<31:24>(v2049)
  t551 = extract<23:16>(v2049)
  t552 = extract<15:8>(v2049)
  t553 = extract<63:56>(v2055)
  t554 = extract<55:48>(v2055)
  t555 = extract<47:40>(v2055)
  t556 = extract<39:32>(v2055)
  t557 = extract<31:24>(v2055)
  t558 = extract<23:16>(v2055)
  t559 = extract<15:8>(v2055)
  t560 = extract<63:56>(v2054)
  t561 = extract<55:48>(v2054)
  t562 = extract<47:40>(v2054)
  t563 = extract<39:32>(v2054)
  t564 = extract<31:24>(v2054)
  t565 = extract<23:16>(v2054)
  t566 = extract<15:8>(v2054)
  t567 = extract<63:56>(v2051)
  t568 = extract<55:48>(v2051)
  t569 = extract<47:40>(v2051)
  t570 = extract<39:32>(v2051)
  t571 = extract<31:24>(v2051)
  t572 = extract<23:16>(v2051)
  t573 = extract<15:8>(v2051)
  t574 = extract<63:56>(v2247)
  t575 = extract<55:48>(v2247)
  t576 = extract<47:40>(v2247)
  t577 = extract<39:32>(v2247)
  t578 = extract<31:24>(v2247)
  t579 = extract<23:16>(v2247)
  t580 = extract<15:8>(v2247)
  t581 = extract<63:56>(v2058)
  t582 = extract<55:48>(v2058)
  t583 = extract<47:40>(v2058)
  t584 = extract<39:32>(v2058)
  t585 = extract<31:24>(v2058)
  t586 = extract<23:16>(v2058)
  t587 = extract<15:8>(v2058)
  t588 = extract<63:56>(v2053)
  t589 = extract<55:48>(v2053)
  t590 = extract<47:40>(v2053)
  t591 = extract<39:32>(v2053)
  t592 = extract<31:24>(v2053)
  t593 = extract<23:16>(v2053)
  t594 = extract<15:8>(v2053)
  t595 = extract<63:56>(v2057)
  t596 = extract<55:48>(v2057)
  t597 = extract<47:40>(v2057)
  t598 = extract<39:32>(v2057)
  t599 = extract<31:24>(v2057)
  t600 = extract<23:16>(v2057)
  t601 = extract<15:8>(v2057)
  t602 = extract<63:56>(v2920)
  t603 = extract<55:48>(v2920)
  t604 = extract<47:40>(v2920)
  t605 = extract<39:32>(v2920)
  t606 = extract<31:24>(v2920)
  t607 = extract<23:16>(v2920)
  t608 = extract<15:8>(v2920)
  t609 = (v3240 - v3247)
  t610 = (extract<31:0>(v3279) & extract<31:0>(v3187))
  t611 = extract<63:56>(v3390)
  t612 = extract<55:48>(v3390)
  t613 = extract<47:40>(v3390)
  t614 = extract<39:32>(v3390)
  t615 = extract<31:24>(v3390)
  t616 = extract<23:16>(v3390)
  t617 = extract<15:8>(v3390)
  t618 = extract<31:0>((v3277 + v3409))
  t619 = (v3411 & 0x3fffffff)
  t620 = (v3414 - 0x2664)
  t621 = (extract<31:0>(v3424) + extract<31:0>(v3446))
  t622 = (v3448 & 0x3fffffff)
  t623 = ((((v3440 == 1) ? 0x1 : 0x0) & ((v3485 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3473))
  t624 = zext<?>(v3513)
  t625 = (v4316 - v4323)
  t626 = extract<63:56>(v4483)
  t627 = extract<55:48>(v4483)
  t628 = extract<47:40>(v4483)
  t629 = extract<39:32>(v4483)
  t630 = extract<31:24>(v4483)
  t631 = extract<23:16>(v4483)
  t632 = extract<15:8>(v4483)
  t633 = extract<63:56>(v4550)
  t634 = extract<55:48>(v4550)
  t635 = extract<47:40>(v4550)
  t636 = extract<39:32>(v4550)
  t637 = extract<31:24>(v4550)
  t638 = extract<23:16>(v4550)
  t639 = extract<15:8>(v4550)
  t640 = extract<63:56>(v4716)
  t641 = extract<55:48>(v4716)
  t642 = extract<47:40>(v4716)
  t643 = extract<39:32>(v4716)
  t644 = extract<31:24>(v4716)
  t645 = extract<23:16>(v4716)
  t646 = extract<15:8>(v4716)
  t647 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v4559, v4560, v4561, v4562, v4563, v4564, v4565, v4566)
  t648 = concat(v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t649 = concat(v2294, v2295, v2296, v2297, v2298, v2299, v2300, v2301, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t650 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v4570, v4571, v4572, v4573, v4574, v4575, v4576, v4577)
  t651 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t652 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t653 = concat(v2415, v2416, v2417, v2418, v2419, v2420, v2421, v2422, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t654 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t655 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t656 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t657 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v4605, v4606, v4607, v4608, v4609, v4610, v4611, v4612)
  t658 = extract<63:56>(v5871)
  t659 = extract<55:48>(v5871)
  t660 = extract<47:40>(v5871)
  t661 = extract<39:32>(v5871)
  t662 = extract<31:24>(v5871)
  t663 = extract<23:16>(v5871)
  t664 = extract<15:8>(v5871)
  t665 = extract<63:56>(v5892)
  t666 = extract<55:48>(v5892)
  t667 = extract<47:40>(v5892)
  t668 = extract<39:32>(v5892)
  t669 = extract<31:24>(v5892)
  t670 = extract<23:16>(v5892)
  t671 = extract<15:8>(v5892)
  t672 = extract<63:56>(v4812)
  t673 = extract<55:48>(v4812)
  t674 = extract<47:40>(v4812)
  t675 = extract<39:32>(v4812)
  t676 = extract<31:24>(v4812)
  t677 = extract<23:16>(v4812)
  t678 = extract<15:8>(v4812)
  t679 = (v5957 - v5959)
  t680 = extract<63:56>(v5957)
  t681 = extract<55:48>(v5957)
  t682 = extract<47:40>(v5957)
  t683 = extract<39:32>(v5957)
  t684 = extract<31:24>(v5957)
  t685 = extract<23:16>(v5957)
  t686 = extract<15:8>(v5957)
  t687 = extract<63:56>(v6081)
  t688 = extract<55:48>(v6081)
  t689 = extract<47:40>(v6081)
  t690 = extract<39:32>(v6081)
  t691 = extract<31:24>(v6081)
  t692 = extract<23:16>(v6081)
  t693 = extract<15:8>(v6081)
  t694 = extract<63:56>(v6016)
  t695 = extract<55:48>(v6016)
  t696 = extract<47:40>(v6016)
  t697 = extract<39:32>(v6016)
  t698 = extract<31:24>(v6016)
  t699 = extract<23:16>(v6016)
  t700 = extract<15:8>(v6016)
  t701 = (v6401 - v6408)
  t702 = (extract<31:0>(v6440) & extract<31:0>(v6348))
  t703 = extract<63:56>(v6029)
  t704 = extract<55:48>(v6029)
  t705 = extract<47:40>(v6029)
  t706 = extract<39:32>(v6029)
  t707 = extract<31:24>(v6029)
  t708 = extract<23:16>(v6029)
  t709 = extract<15:8>(v6029)
  t710 = extract<63:56>(v6289)
  t711 = extract<55:48>(v6289)
  t712 = extract<47:40>(v6289)
  t713 = extract<39:32>(v6289)
  t714 = extract<31:24>(v6289)
  t715 = extract<23:16>(v6289)
  t716 = extract<15:8>(v6289)
  t717 = extract<63:56>(v6551)
  t718 = extract<55:48>(v6551)
  t719 = extract<47:40>(v6551)
  t720 = extract<39:32>(v6551)
  t721 = extract<31:24>(v6551)
  t722 = extract<23:16>(v6551)
  t723 = extract<15:8>(v6551)
  t724 = extract<31:0>((v6438 + v6570))
  t725 = (v6572 & 0x3fffffff)
  t726 = (v6575 - 0x2664)
  t727 = (extract<31:0>(v6585) + extract<31:0>(v6607))
  t728 = (v6609 & 0x3fffffff)
  t729 = ((((v6601 == 1) ? 0x1 : 0x0) & ((v6646 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6634))
  t730 = zext<?>(v6674)
  t731 = (v6486 - v6726)
  t732 = extract<63:56>(v6714)
  t733 = extract<55:48>(v6714)
  t734 = extract<47:40>(v6714)
  t735 = extract<39:32>(v6714)
  t736 = extract<31:24>(v6714)
  t737 = extract<23:16>(v6714)
  t738 = extract<15:8>(v6714)
  t739 = extract<31:0>(v6703)
  t740 = (v6960 & extract<31:0>(v6756))
  t741 = extract<7:0>(v6963)
  t742 = zext<?>(v6971)
  t743 = extract<63:56>(v6973)
  t744 = extract<55:48>(v6973)
  t745 = extract<47:40>(v6973)
  t746 = extract<39:32>(v6973)
  t747 = extract<31:24>(v6972)
  t748 = extract<23:16>(v6972)
  t749 = extract<15:8>(v6972)
  t750 = extract<31:0>(v7397)
  t751 = ((((~(v5970) & ~(v5974)) == 1) ? 0x1 : 0x0) & v5995)
  t752 = zext<?>(v7409)
  t753 = (v7484 - v7491)
  t754 = (((v7422 == 1) ? 0x1 : 0x0) & (((~(v5970) & ~(v5974)) == 1) ? 0x1 : 0x0))
  t755 = zext<?>(v7510)
  t756 = (extract<31:0>(v7508) & v7511)
  t757 = extract<63:56>(v7654)
  t758 = extract<55:48>(v7654)
  t759 = extract<47:40>(v7654)
  t760 = extract<39:32>(v7654)
  t761 = extract<31:24>(v7654)
  t762 = extract<23:16>(v7654)
  t763 = extract<15:8>(v7654)
  t764 = extract<63:56>(v7721)
  t765 = extract<55:48>(v7721)
  t766 = extract<47:40>(v7721)
  t767 = extract<39:32>(v7721)
  t768 = extract<31:24>(v7721)
  t769 = extract<23:16>(v7721)
  t770 = extract<15:8>(v7721)
  t771 = extract<63:56>(v7838)
  t772 = extract<55:48>(v7838)
  t773 = extract<47:40>(v7838)
  t774 = extract<39:32>(v7838)
  t775 = extract<31:24>(v7838)
  t776 = extract<23:16>(v7838)
  t777 = extract<15:8>(v7838)
  t778 = extract<63:56>(v7887)
  t779 = extract<55:48>(v7887)
  t780 = extract<47:40>(v7887)
  t781 = extract<39:32>(v7887)
  t782 = extract<31:24>(v7887)
  t783 = extract<23:16>(v7887)
  t784 = extract<15:8>(v7887)
  t785 = concat(v7847, v7848, v7849, v7850, v7851, v7852, v7853, v7854, v5821, v5822, v5823, v5824, v5825, v5826, v5827, v5828)
  t786 = concat(v5737, v5738, v5739, v5740, v5741, v5742, v5743, v5744, v7776, v7777, v7778, v7779, v7780, v7781, v7782, v7783)
  t787 = concat(v5160, v5161, v5162, v5163, v5164, v5165, v5166, v5167, v7741, v7742, v7743, v7744, v7745, v7746, v7747, v7748)
  t788 = concat(v4853, v4854, v4855, v4856, v4857, v4858, v4859, v4860, v7730, v7731, v7732, v7733, v7734, v7735, v7736, v7737)
  t789 = extract<63:56>(v8821)
  t790 = extract<55:48>(v8821)
  t791 = extract<47:40>(v8821)
  t792 = extract<39:32>(v8821)
  t793 = extract<31:24>(v8821)
  t794 = extract<23:16>(v8821)
  t795 = extract<15:8>(v8821)
  t796 = extract<63:56>(v8842)
  t797 = extract<55:48>(v8842)
  t798 = extract<47:40>(v8842)
  t799 = extract<39:32>(v8842)
  t800 = extract<31:24>(v8842)
  t801 = extract<23:16>(v8842)
  t802 = extract<15:8>(v8842)
  t803 = extract<63:56>(v7983)
  t804 = extract<55:48>(v7983)
  t805 = extract<47:40>(v7983)
  t806 = extract<39:32>(v7983)
  t807 = extract<31:24>(v7983)
  t808 = extract<23:16>(v7983)
  t809 = extract<15:8>(v7983)
  t810 = (v8907 - v8909)
  t811 = extract<63:56>(v8907)
  t812 = extract<55:48>(v8907)
  t813 = extract<47:40>(v8907)
  t814 = extract<39:32>(v8907)
  t815 = extract<31:24>(v8907)
  t816 = extract<23:16>(v8907)
  t817 = extract<15:8>(v8907)
  t818 = extract<63:56>(v9031)
  t819 = extract<55:48>(v9031)
  t820 = extract<47:40>(v9031)
  t821 = extract<39:32>(v9031)
  t822 = extract<31:24>(v9031)
  t823 = extract<23:16>(v9031)
  t824 = extract<15:8>(v9031)
  t825 = extract<63:56>(v8966)
  t826 = extract<55:48>(v8966)
  t827 = extract<47:40>(v8966)
  t828 = extract<39:32>(v8966)
  t829 = extract<31:24>(v8966)
  t830 = extract<23:16>(v8966)
  t831 = extract<15:8>(v8966)
  t832 = (v9351 - v9358)
  t833 = (extract<31:0>(v9390) & extract<31:0>(v9298))
  t834 = extract<63:56>(v8979)
  t835 = extract<55:48>(v8979)
  t836 = extract<47:40>(v8979)
  t837 = extract<39:32>(v8979)
  t838 = extract<31:24>(v8979)
  t839 = extract<23:16>(v8979)
  t840 = extract<15:8>(v8979)
  t841 = extract<63:56>(v9239)
  t842 = extract<55:48>(v9239)
  t843 = extract<47:40>(v9239)
  t844 = extract<39:32>(v9239)
  t845 = extract<31:24>(v9239)
  t846 = extract<23:16>(v9239)
  t847 = extract<15:8>(v9239)
  t848 = extract<63:56>(v9501)
  t849 = extract<55:48>(v9501)
  t850 = extract<47:40>(v9501)
  t851 = extract<39:32>(v9501)
  t852 = extract<31:24>(v9501)
  t853 = extract<23:16>(v9501)
  t854 = extract<15:8>(v9501)
  t855 = extract<31:0>((v9388 + v9520))
  t856 = (v9522 & 0x3fffffff)
  t857 = (v9525 - 0x2664)
  t858 = (extract<31:0>(v9535) + extract<31:0>(v9557))
  t859 = (v9559 & 0x3fffffff)
  t860 = ((((v9551 == 1) ? 0x1 : 0x0) & ((v9596 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9584))
  t861 = zext<?>(v9624)
  t862 = (v9436 - v9676)
  t863 = extract<31:0>(v9239)
  t864 = extract<63:56>(v9694)
  t865 = extract<55:48>(v9694)
  t866 = extract<47:40>(v9694)
  t867 = extract<39:32>(v9694)
  t868 = extract<63:56>(v9664)
  t869 = extract<55:48>(v9664)
  t870 = extract<47:40>(v9664)
  t871 = extract<39:32>(v9664)
  t872 = extract<31:24>(v9664)
  t873 = extract<23:16>(v9664)
  t874 = extract<15:8>(v9664)
  t875 = extract<31:0>(v9653)
  t876 = (v9911 & extract<31:0>(v9707))
  t877 = extract<7:0>(v9914)
  t878 = zext<?>(v9922)
  t879 = extract<63:56>(v9924)
  t880 = extract<55:48>(v9924)
  t881 = extract<47:40>(v9924)
  t882 = extract<39:32>(v9924)
  t883 = extract<31:24>(v9923)
  t884 = extract<23:16>(v9923)
  t885 = extract<15:8>(v9923)
  t886 = extract<31:0>(v10348)
  t887 = ((((~(v8920) & ~(v8924)) == 1) ? 0x1 : 0x0) & v8945)
  t888 = zext<?>(v10360)
  t889 = (v10435 - v10442)
  t890 = (((v10373 == 1) ? 0x1 : 0x0) & (((~(v8920) & ~(v8924)) == 1) ? 0x1 : 0x0))
  t891 = zext<?>(v10461)
  t892 = (extract<31:0>(v10459) & v10462)
  t893 = extract<63:56>(v10605)
  t894 = extract<55:48>(v10605)
  t895 = extract<47:40>(v10605)
  t896 = extract<39:32>(v10605)
  t897 = extract<31:24>(v10605)
  t898 = extract<23:16>(v10605)
  t899 = extract<15:8>(v10605)
  t900 = extract<63:56>(v10672)
  t901 = extract<55:48>(v10672)
  t902 = extract<47:40>(v10672)
  t903 = extract<39:32>(v10672)
  t904 = extract<31:24>(v10672)
  t905 = extract<23:16>(v10672)
  t906 = extract<15:8>(v10672)
  t907 = extract<63:56>(v10718)
  t908 = extract<55:48>(v10718)
  t909 = extract<47:40>(v10718)
  t910 = extract<39:32>(v10718)
  t911 = extract<31:24>(v10718)
  t912 = extract<23:16>(v10718)
  t913 = extract<15:8>(v10718)
  t914 = extract<63:56>(v10789)
  t915 = extract<55:48>(v10789)
  t916 = extract<47:40>(v10789)
  t917 = extract<39:32>(v10789)
  t918 = extract<31:24>(v10789)
  t919 = extract<23:16>(v10789)
  t920 = extract<15:8>(v10789)
  t921 = extract<63:56>(v10838)
  t922 = extract<55:48>(v10838)
  t923 = extract<47:40>(v10838)
  t924 = extract<39:32>(v10838)
  t925 = extract<31:24>(v10838)
  t926 = extract<23:16>(v10838)
  t927 = extract<15:8>(v10838)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801fb80c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ff790b: mov rbp, rsp
    rbp = v2770;

    // 0x180ff7912: mov r13, r12
    r13 = v2673;

    // 0x180ff7915: mov r8, qword ptr [r12 + 0x80]
    r8 = v2049;

    // 0x180ff791d: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x180ff795d: mov r14, rcx
    r14 = v2847;

    // 0x180ff7984: mov rdi, r8
    rdi = v2794;

    // 0x180ff7987: xor rdi, rdx
    rdi = t1;

    // 0x180ff798a: imul rdi, rdx
    rdi = t2;

    // 0x180ff798e: mov rcx, rdi
    rcx = v2887;

    // 0x180ff7991: shr rcx, 0x3c
    rcx = t3;

    // 0x180ff7995: mov rax, rdi
    rax = v2887;

    // 0x180ff7998: shr rax, 0x20
    rax = t4;

    // 0x180ff799c: shr rax, cl
    rax = t5;

    // 0x180ff79a9: mov r10, r8
    r10 = v2794;

    // 0x180ff79ac: mov r11, r8
    r11 = v2794;

    // 0x180ff79af: xor r10, r9
    r10 = t6;

    // 0x180ff79b2: imul r10, r9
    r10 = t7;

    // 0x180ff79b6: mov rcx, r10
    rcx = v2929;

    // 0x180ff79b9: shr rcx, 0x3c
    rcx = t8;

    // 0x180ff79bd: mov r8, r10
    r8 = v2929;

    // 0x180ff79c0: shr r8, 0x20
    r8 = t9;

    // 0x180ff79c4: shr r8, cl
    r8 = t10;

    // 0x180ff79c7: xor rax, rdi
    rax = t11;

    // 0x180ff79ca: imul rax, rdx
    rax = t12;

    // 0x180ff79ce: xor r8, r10
    r8 = t13;

    // 0x180ff79d1: imul r8, r9
    r8 = t14;

    // 0x180ff79d5: xor rax, r8
    rax = t15;

    // 0x180ff79e2: add rdi, rax
    rdi = t16;

    // 0x180ff79ef: mov rdx, r11
    rdx = v2920;

    // 0x180ff79f2: xor rdx, rax
    rdx = t17;

    // 0x180ff79f5: imul rdx, rax
    rdx = t18;

    // 0x180ff79f9: mov rcx, rdx
    rcx = v3008;

    // 0x180ff79fc: shr rcx, 0x3c
    rcx = t19;

    // 0x180ff7a00: mov r9, rdx
    r9 = v3008;

    // 0x180ff7a03: shr r9, 0x20
    r9 = t20;

    // 0x180ff7a07: shr r9, cl
    r9 = t21;

    // 0x180ff7a0a: xor r9, rdx
    r9 = t22;

    // 0x180ff7a0d: imul r9, rax
    r9 = t23;

    // 0x180ff7a11: xor r9, r8
    r9 = t24;

    // 0x180ff7a1e: xor r10, r9
    r10 = t25;

    // 0x180ff7a2b: mov rdx, r11
    rdx = v2920;

    // 0x180ff7a2e: mov r15, r11
    r15 = v2920;

    // 0x180ff7a35: xor rdx, r9
    rdx = t26;

    // 0x180ff7a38: imul rdx, r9
    rdx = t27;

    // 0x180ff7a3c: mov rcx, rdx
    rcx = v3088;

    // 0x180ff7a3f: shr rcx, 0x3c
    rcx = t28;

    // 0x180ff7a43: mov r11, rdx
    r11 = v3088;

    // 0x180ff7a46: shr r11, 0x20
    r11 = t29;

    // 0x180ff7a4a: shr r11, cl
    r11 = t30;

    // 0x180ff7a51: xor r11, rdx
    r11 = t31;

    // 0x180ff7a54: mov rdx, r14
    rdx = v2855;

    // 0x180ff7a57: mov rax, r14
    rax = v2855;

    // 0x180ff7a65: imul r11, r9
    r11 = t32;

    // 0x180ff7a69: xor r11, r8
    r11 = t33;

    // 0x180ff7a76: xor rcx, r11
    rcx = t34;

    // 0x180ff7a7c: or rcx, r10
    rcx = t35;

    // 0x180ff7a7f: sete r9b
    r9 = t36;

    // 0x180ff7a8d: mov r11, r15
    r11 = v3068;

    // 0x180ff7a90: xor r11, r10
    r11 = t37;

    // 0x180ff7a93: imul r11, r10
    r11 = t38;

    // 0x180ff7a97: mov rcx, r11
    rcx = v3200;

    // 0x180ff7a9a: shr rcx, 0x3c
    rcx = t39;

    // 0x180ff7a9e: mov r14, r11
    r14 = v3200;

    // 0x180ff7aa1: shr r14, 0x20
    r14 = t40;

    // 0x180ff7aa5: shr r14, cl
    r14 = t41;

    // 0x180ff7aa8: xor r14, r11
    r14 = t42;

    // 0x180ff7aab: imul r14, r10
    r14 = t43;

    // 0x180ff7aaf: xor r14, r8
    r14 = t44;

    // 0x180ff7ac2: mov r8, qword ptr [r13 + 0x50]
    r8 = v2234;

    // 0x180ff7aca: mov rcx, qword ptr [r13 + 0x78]
    rcx = v2048;

    // 0x180ff7ace: sete r12b
    r12 = t45;

    // 0x180ff7ad2: and r12d, r9d
    r12 = t46;

    // 0x180ff7ad5: mov r15, qword ptr [r13 + 0xc8]
    r15 = v2051;

    // 0x180ff7adc: imul r12, rdi
    r12 = t47;

    // 0x180ff7ae0: mov rdi, qword ptr [r13 + 0x170]
    rdi = v2411;

    // 0x180ff7aeb: mov r9, qword ptr [r13]
    r9 = v2710;

    // 0x180ff7b01: mov r14, qword ptr [rbp - 8]
    r14 = v2796;

    // 0x180ff7b08: mov rdi, r8
    rdi = v3264;

    // 0x180ff7b1e: mov r10, rbx
    r10 = v2815;

    // 0x180ff7b2d: add r9, r12
    r9 = t48;

    // 0x180ff7b3a: lea esi, [rcx + r8]
    rsi = t49;

    // 0x180ff7b3e: and esi, 0x3fffffff
    rsi = t50;

    // 0x180ff7b44: mov r9, rcx
    r9 = v3277;

    // 0x180ff7b47: shr r9, 0x1e
    r9 = t51;

    // 0x180ff7b50: setb dil
    rdi = t52;

    // 0x180ff7b54: add r9d, edi
    r9 = t53;

    // 0x180ff7b57: mov r8, r9
    r8 = v3449;

    // 0x180ff7b5a: shl r8, 0x1e
    r8 = t54;

    // 0x180ff7b5e: or rsi, r8
    rsi = t55;

    // 0x180ff7b61: shr rcx, 0x3c
    rcx = t56;

    // 0x180ff7b6c: sete r8b
    r8 = t57;

    // 0x180ff7b70: and dil, r8b
    rdi = t58;

    // 0x180ff7b73: add dil, cl
    rdi = t59;

    // 0x180ff7b80: and rcx, rsi
    rcx = t60;

    // 0x180ff7b83: movzx esi, dil
    rsi = t61;

    // 0x180ff7b87: shl rsi, 0x3c
    rsi = t62;

    // 0x180ff7b8b: sub rcx, r11
    rcx = t63;

    // 0x180ff7b8e: add rcx, rsi
    rcx = t64;

    // 0x180ff7b9b: mov rbx, r14
    rbx = v3325;

    // 0x180ff7bd8: mov rax, qword ptr [rbp - 0x10]
    rax = v3295;

    // 0x180ff7bdc: mov r10, rax
    r10 = v3599;

    // 0x180ff7bdf: xor r10, r9
    r10 = v3597;

    // 0x180ff7be6: mov rcx, r10
    rcx = v3610;

    // 0x180ff7bed: mov rdi, r10
    rdi = v3610;

    // 0x180ff7c0c: mov rsi, rax
    rsi = v3599;

    // 0x180ff7c0f: mov r9, rax
    r9 = v3599;

    // 0x180ff7c12: xor rsi, rdx
    rsi = v3661;

    // 0x180ff7c19: mov rcx, rsi
    rcx = v3674;

    // 0x180ff7c20: mov rax, rsi
    rax = v3674;

    // 0x180ff7c4b: mov rdi, r9
    rdi = v3665;

    // 0x180ff7c4e: mov r10, r9
    r10 = v3665;

    // 0x180ff7c51: xor rdi, rsi
    rdi = v3730;

    // 0x180ff7c58: mov rcx, rdi
    rcx = v3743;

    // 0x180ff7c5f: mov r9, rdi
    r9 = v3743;

    // 0x180ff7c97: sub r9, r12
    r9 = t65;

    // 0x180ff7c9a: add r9, 0x49301
    r9 = t66;

    // 0x180ff7cb5: mov rdi, r10
    rdi = v3734;

    // 0x180ff7cb8: mov r11, r10
    r11 = v3734;

    // 0x180ff7cbb: xor rdi, rsi
    rdi = v3852;

    // 0x180ff7cc2: mov rcx, rdi
    rcx = v3865;

    // 0x180ff7cc9: mov r14, rdi
    r14 = v3865;

    // 0x180ff7d02: mov rdi, r11
    rdi = v3856;

    // 0x180ff7d05: xor rdi, rsi
    rdi = v3940;

    // 0x180ff7d0c: mov rcx, rdi
    rcx = v3951;

    // 0x180ff7d13: mov r8, rdi
    r8 = v3951;

    // 0x180ff7d2a: lea rax, [r12 + r9]
    rax = v3291;

    // 0x180ff7d2e: sub r8, rax
    r8 = t67;

    // 0x180ff7d3b: add rdx, r8
    rdx = t68;

    // 0x180ff7d42: add rax, rdx
    rax = v4005;

    // 0x180ff7d4f: sub rdi, rax
    rdi = t69;

    // 0x180ff7d5c: mov r8, r15
    r8 = v3289;

    // 0x180ff7d5f: xor r8, rsi
    r8 = t70;

    // 0x180ff7d62: imul r8, rsi
    r8 = t71;

    // 0x180ff7d66: mov rcx, r8
    rcx = v4058;

    // 0x180ff7d69: shr rcx, 0x3c
    rcx = t72;

    // 0x180ff7d6d: mov rax, r8
    rax = v4058;

    // 0x180ff7d70: shr rax, 0x20
    rax = t73;

    // 0x180ff7d74: shr rax, cl
    rax = t74;

    // 0x180ff7d81: mov rbx, r15
    rbx = v3289;

    // 0x180ff7d84: xor rbx, r14
    rbx = t75;

    // 0x180ff7d87: imul rbx, r14
    rbx = t76;

    // 0x180ff7d8b: mov rcx, rbx
    rcx = v4098;

    // 0x180ff7d8e: shr rcx, 0x3c
    rcx = t77;

    // 0x180ff7d92: mov r11, rbx
    r11 = v4098;

    // 0x180ff7d95: shr r11, 0x20
    r11 = t78;

    // 0x180ff7d99: shr r11, cl
    r11 = t79;

    // 0x180ff7d9c: xor rax, r8
    rax = t80;

    // 0x180ff7d9f: imul rax, rsi
    rax = t81;

    // 0x180ff7da3: xor r11, rbx
    r11 = t82;

    // 0x180ff7da6: imul r11, r14
    r11 = t83;

    // 0x180ff7daa: xor r11, rax
    r11 = t84;

    // 0x180ff7db7: xor rsi, r11
    rsi = t85;

    // 0x180ff7dc4: mov r11, r15
    r11 = v3289;

    // 0x180ff7dc7: xor r11, r8
    r11 = t86;

    // 0x180ff7dca: imul r11, r8
    r11 = t87;

    // 0x180ff7dce: mov rcx, r11
    rcx = v4176;

    // 0x180ff7dd1: shr rcx, 0x3c
    rcx = t88;

    // 0x180ff7dd5: mov rbx, r11
    rbx = v4176;

    // 0x180ff7dd8: shr rbx, 0x20
    rbx = t89;

    // 0x180ff7ddc: shr rbx, cl
    rbx = t90;

    // 0x180ff7ddf: xor rbx, r11
    rbx = t91;

    // 0x180ff7de2: imul rbx, r8
    rbx = t92;

    // 0x180ff7de6: xor rbx, rax
    rbx = t93;

    // 0x180ff7df3: xor rcx, rbx
    rcx = t94;

    // 0x180ff7df6: mov r11, qword ptr [rbp - 0x18]
    r11 = v2815;

    // 0x180ff7e08: or rcx, rsi
    rcx = t95;

    // 0x180ff7e0b: sete bl
    rbx = t96;

    // 0x180ff7e1b: mov r11, r15
    r11 = v3289;

    // 0x180ff7e1e: xor r11, rsi
    r11 = t97;

    // 0x180ff7e21: imul r11, rsi
    r11 = t98;

    // 0x180ff7e25: mov rcx, r11
    rcx = v4276;

    // 0x180ff7e28: shr rcx, 0x3c
    rcx = t99;

    // 0x180ff7e2c: mov r14, r11
    r14 = v4276;

    // 0x180ff7e2f: shr r14, 0x20
    r14 = t100;

    // 0x180ff7e33: shr r14, cl
    r14 = t101;

    // 0x180ff7e36: xor r14, r11
    r14 = t102;

    // 0x180ff7e39: imul r14, rsi
    r14 = t103;

    // 0x180ff7e3d: xor r14, rax
    r14 = t104;

    // 0x180ff7e4f: sete sil
    rsi = t105;

    // 0x180ff7e62: xor r15, r11
    r15 = t106;

    // 0x180ff7e65: imul r15, r11
    r15 = t107;

    // 0x180ff7e69: mov rcx, r15
    rcx = v4360;

    // 0x180ff7e6c: shr rcx, 0x3c
    rcx = t108;

    // 0x180ff7e70: mov r14, r15
    r14 = v4360;

    // 0x180ff7e73: shr r14, 0x20
    r14 = t109;

    // 0x180ff7e77: shr r14, cl
    r14 = t110;

    // 0x180ff7e7a: xor r14, r15
    r14 = t111;

    // 0x180ff7e7d: imul r14, r11
    r14 = t112;

    // 0x180ff7e81: xor r14, rax
    r14 = t113;

    // 0x180ff7e84: add rdx, r9
    rdx = v3839;

    // 0x180ff7e87: sub r14, r12
    r14 = t114;

    // 0x180ff7e8a: mov rax, r14
    rax = v4415;

    // 0x180ff7e8d: sub rax, rdx
    rax = v4423;

    // 0x180ff7e90: sub rax, rdi
    rax = v4425;

    // 0x180ff7e9d: add rcx, rax
    rcx = t115;

    // 0x180ff7ea0: mov r11, qword ptr [rbp - 0x28]
    r11 = v3390;

    // 0x180ff7ea4: add rdx, r11
    rdx = v4451;

    // 0x180ff7ea7: add rdx, rdi
    rdx = v4453;

    // 0x180ff7eb4: add rax, rdx
    rax = t116;

    // 0x180ff7ebb: add rax, rcx
    rax = v4471;

    // 0x180ff7ec3: sub rcx, r12
    rcx = t117;

    // 0x180ff7eca: sub r14, rcx
    r14 = v4415;

    // 0x180ff7ed7: add rdx, r14
    rdx = t118;

    // 0x180ff7ede: or rsi, r8
    rsi = v4243;

    // 0x180ff7ee1: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2920;

    // 0x180ff7ee5: mov r8, qword ptr [rbp - 0x38]
    r8 = v2855;

    // 0x180ff7ee9: sub r8, rdi
    r8 = t119;

    // 0x180ff7ef0: add r8, rdi
    r8 = v4534;

    // 0x180ff7efe: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3295;

    // 0x180ff7f02: mov r8, qword ptr [rbp - 0x30]
    r8 = v3582;

    // 0x180ff7f06: sub r8, rdi
    r8 = v4582;

    // 0x180ff7f0d: add r8, rdi
    r8 = v4580;

    // 0x180ff7f21: mov r9, qword ptr [rbp - 8]
    r9 = v2796;

    // 0x180ff7f56: add r8, r9
    r8 = v4655;

    // 0x180ff7f60: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3264;

    // 0x180ff7f64: mov r8, r11
    r8 = v4451;

    // 0x180ff7f67: add r8, rdi
    r8 = t120;

    // 0x180ff7f6a: add r8, rcx
    r8 = v4690;

    // 0x180ff7f77: add rcx, r8
    rcx = t121;

    // 0x180ff7f7a: add rcx, rdx
    rcx = v4708;

    // 0x180ff7f84: or r10, qword ptr [rbp - 0x20]
    r10 = v3808;

    // 0x180ff7fae: add rdx, r10
    rdx = v4754;

    // 0x180ff7fb5: add rcx, rdi
    rcx = v4686;

    // 0x180ff7fb8: add rcx, rdx
    rcx = v4768;

    // 0x180ff7fc8: add rdx, rax
    rdx = t122;

    // 0x180ff7fcb: mov r12, r13
    r12 = v2792;

    // 0x180ff7fd2: pop rbp
    rbp = v2057;

    // 0x180390588: mov rax, qword ptr [r12 + 0x198]
    rax = v4667;

    // 0x180390590: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v4716;

    // 0x18039059f: mov rsp, r12
    rsp = v4802;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t123;
    zmm0 = t124;
    zmm0 = t125;
    zmm0 = t126;
    zmm0 = t127;
    zmm0 = t128;
    zmm0 = t129;
    zmm0 = t130;
    zmm0 = t131;
    zmm0 = t132;
    zmm0 = t133;

    // 0x1803905d6: mov r12, rsp
    r12 = v4834;

    // 0x1801a91a5: mov rax, qword ptr [r12]
    rax = v4483;

    // 0x1801a91b3: add rcx, rax
    rcx = t134;

    // 0x1801a91c4: add rdx, rax
    rdx = t135;

    // 0x1801a91cf: add rcx, qword ptr [r12 + 0x50]
    rcx = t136;

    // 0x1801a91de: add rax, rcx
    rax = t137;

    // 0x180ff790b: mov rbp, rsp
    rbp = v5931;

    // 0x180ff7912: mov r13, r12
    r13 = v5848;

    // 0x180ff7915: mov r8, qword ptr [r12 + 0x80]
    r8 = v4550;

    // 0x180ff791d: mov rdx, qword ptr [r12 + 0x198]
    rdx = v5892;

    // 0x180ff7934: seta bl
    rbx = t138;

    // 0x180ff7941: xor rax, rdx
    rax = t139;

    // 0x180ff7948: add rax, qword ptr [r12 + 0xc0]
    rax = t140;

    // 0x180ff795a: add rcx, rax
    rcx = t141;

    // 0x180ff795d: mov r14, rcx
    r14 = v6008;

    // 0x180ff796a: xor rax, rdx
    rax = t142;

    // 0x180ff7977: add rsi, rax
    rsi = t143;

    // 0x180ff7984: mov rdi, r8
    rdi = v5955;

    // 0x180ff7987: xor rdi, rdx
    rdi = t144;

    // 0x180ff798a: imul rdi, rdx
    rdi = t145;

    // 0x180ff798e: mov rcx, rdi
    rcx = v6048;

    // 0x180ff7991: shr rcx, 0x3c
    rcx = t146;

    // 0x180ff7995: mov rax, rdi
    rax = v6048;

    // 0x180ff7998: shr rax, 0x20
    rax = t147;

    // 0x180ff799c: shr rax, cl
    rax = t148;

    // 0x180ff79a9: mov r10, r8
    r10 = v5955;

    // 0x180ff79ac: mov r11, r8
    r11 = v5955;

    // 0x180ff79af: xor r10, r9
    r10 = t149;

    // 0x180ff79b2: imul r10, r9
    r10 = t150;

    // 0x180ff79b6: mov rcx, r10
    rcx = v6090;

    // 0x180ff79b9: shr rcx, 0x3c
    rcx = t151;

    // 0x180ff79bd: mov r8, r10
    r8 = v6090;

    // 0x180ff79c0: shr r8, 0x20
    r8 = t152;

    // 0x180ff79c4: shr r8, cl
    r8 = t153;

    // 0x180ff79c7: xor rax, rdi
    rax = t154;

    // 0x180ff79ca: imul rax, rdx
    rax = t155;

    // 0x180ff79ce: xor r8, r10
    r8 = t156;

    // 0x180ff79d1: imul r8, r9
    r8 = t157;

    // 0x180ff79d5: xor rax, r8
    rax = t158;

    // 0x180ff79e2: add rdi, rax
    rdi = t159;

    // 0x180ff79ef: mov rdx, r11
    rdx = v6081;

    // 0x180ff79f2: xor rdx, rax
    rdx = t160;

    // 0x180ff79f5: imul rdx, rax
    rdx = t161;

    // 0x180ff79f9: mov rcx, rdx
    rcx = v6169;

    // 0x180ff79fc: shr rcx, 0x3c
    rcx = t162;

    // 0x180ff7a00: mov r9, rdx
    r9 = v6169;

    // 0x180ff7a03: shr r9, 0x20
    r9 = t163;

    // 0x180ff7a07: shr r9, cl
    r9 = t164;

    // 0x180ff7a0a: xor r9, rdx
    r9 = t165;

    // 0x180ff7a0d: imul r9, rax
    r9 = t166;

    // 0x180ff7a11: xor r9, r8
    r9 = t167;

    // 0x180ff7a1e: xor r10, r9
    r10 = t168;

    // 0x180ff7a2b: mov rdx, r11
    rdx = v6081;

    // 0x180ff7a2e: mov r15, r11
    r15 = v6081;

    // 0x180ff7a35: xor rdx, r9
    rdx = t169;

    // 0x180ff7a38: imul rdx, r9
    rdx = t170;

    // 0x180ff7a3c: mov rcx, rdx
    rcx = v6249;

    // 0x180ff7a3f: shr rcx, 0x3c
    rcx = t171;

    // 0x180ff7a43: mov r11, rdx
    r11 = v6249;

    // 0x180ff7a46: shr r11, 0x20
    r11 = t172;

    // 0x180ff7a4a: shr r11, cl
    r11 = t173;

    // 0x180ff7a51: xor r11, rdx
    r11 = t174;

    // 0x180ff7a54: mov rdx, r14
    rdx = v6016;

    // 0x180ff7a57: mov rax, r14
    rax = v6016;

    // 0x180ff7a5e: sub rdx, rcx
    rdx = t175;

    // 0x180ff7a61: imul rdx, rbx
    rdx = t176;

    // 0x180ff7a65: imul r11, r9
    r11 = t177;

    // 0x180ff7a69: xor r11, r8
    r11 = t178;

    // 0x180ff7a76: xor rcx, r11
    rcx = t179;

    // 0x180ff7a7c: or rcx, r10
    rcx = t180;

    // 0x180ff7a7f: sete r9b
    r9 = t181;

    // 0x180ff7a8d: mov r11, r15
    r11 = v6229;

    // 0x180ff7a90: xor r11, r10
    r11 = t182;

    // 0x180ff7a93: imul r11, r10
    r11 = t183;

    // 0x180ff7a97: mov rcx, r11
    rcx = v6361;

    // 0x180ff7a9a: shr rcx, 0x3c
    rcx = t184;

    // 0x180ff7a9e: mov r14, r11
    r14 = v6361;

    // 0x180ff7aa1: shr r14, 0x20
    r14 = t185;

    // 0x180ff7aa5: shr r14, cl
    r14 = t186;

    // 0x180ff7aa8: xor r14, r11
    r14 = t187;

    // 0x180ff7aab: imul r14, r10
    r14 = t188;

    // 0x180ff7aaf: xor r14, r8
    r14 = t189;

    // 0x180ff7aca: mov rcx, qword ptr [r13 + 0x78]
    rcx = v2048;

    // 0x180ff7ace: sete r12b
    r12 = t190;

    // 0x180ff7ad2: and r12d, r9d
    r12 = t191;

    // 0x180ff7ad5: mov r15, qword ptr [r13 + 0xc8]
    r15 = v2051;

    // 0x180ff7adc: imul r12, rdi
    r12 = t192;

    // 0x180ff7aeb: mov r9, qword ptr [r13]
    r9 = v5871;

    // 0x180ff7b01: mov r14, qword ptr [rbp - 8]
    r14 = v5957;

    // 0x180ff7b05: xor rsi, r14
    rsi = t193;

    // 0x180ff7b08: mov rdi, r8
    rdi = v6425;

    // 0x180ff7b0e: add rdi, rsi
    rdi = t194;

    // 0x180ff7b1b: add rsi, rdi
    rsi = t195;

    // 0x180ff7b1e: mov r10, rbx
    r10 = v5976;

    // 0x180ff7b25: imul rsi, rbx
    rsi = t196;

    // 0x180ff7b2d: add r9, r12
    r9 = t197;

    // 0x180ff7b3a: lea esi, [rcx + r8]
    rsi = t198;

    // 0x180ff7b3e: and esi, 0x3fffffff
    rsi = t199;

    // 0x180ff7b44: mov r9, rcx
    r9 = v6438;

    // 0x180ff7b47: shr r9, 0x1e
    r9 = t200;

    // 0x180ff7b50: setb dil
    rdi = t201;

    // 0x180ff7b54: add r9d, edi
    r9 = t202;

    // 0x180ff7b57: mov r8, r9
    r8 = v6610;

    // 0x180ff7b5a: shl r8, 0x1e
    r8 = t203;

    // 0x180ff7b5e: or rsi, r8
    rsi = t204;

    // 0x180ff7b61: shr rcx, 0x3c
    rcx = t205;

    // 0x180ff7b6c: sete r8b
    r8 = t206;

    // 0x180ff7b70: and dil, r8b
    rdi = t207;

    // 0x180ff7b73: add dil, cl
    rdi = t208;

    // 0x180ff7b80: and rcx, rsi
    rcx = t209;

    // 0x180ff7b83: movzx esi, dil
    rsi = t210;

    // 0x180ff7b87: shl rsi, 0x3c
    rsi = t211;

    // 0x180ff7b8b: sub rcx, r11
    rcx = t212;

    // 0x180ff7b8e: add rcx, rsi
    rcx = t213;

    // 0x180ff7b9b: mov rbx, r14
    rbx = v6486;

    // 0x180ff7b9e: xor rdi, r14
    rdi = t214;

    // 0x180ff7bab: add rsi, rdi
    rsi = t215;

    // 0x180ff7bae: imul rcx, r10
    rcx = t216;

    // 0x180ff7bca: seta r8b
    r8 = t217;

    // 0x180ff7bd8: mov rax, qword ptr [rbp - 0x10]
    rax = v6456;

    // 0x180ff7bdc: mov r10, rax
    r10 = v6760;

    // 0x180ff7bdf: xor r10, r9
    r10 = v6758;

    // 0x180ff7be6: mov rcx, r10
    rcx = v6771;

    // 0x180ff7bed: mov rdi, r10
    rdi = v6771;

    // 0x180ff7c0c: mov rsi, rax
    rsi = v6760;

    // 0x180ff7c0f: mov r9, rax
    r9 = v6760;

    // 0x180ff7c12: xor rsi, rdx
    rsi = v6822;

    // 0x180ff7c19: mov rcx, rsi
    rcx = v6835;

    // 0x180ff7c20: mov rax, rsi
    rax = v6835;

    // 0x180ff7c4b: mov rdi, r9
    rdi = v6826;

    // 0x180ff7c4e: mov r10, r9
    r10 = v6826;

    // 0x180ff7c51: xor rdi, rsi
    rdi = v6891;

    // 0x180ff7c58: mov rcx, rdi
    rcx = v6904;

    // 0x180ff7c5f: mov r9, rdi
    r9 = v6904;

    // 0x180ff7c80: mov esi, ebx
    rsi = t218;

    // 0x180ff7c82: and esi, r8d
    rsi = t219;

    // 0x180ff7c85: movzx esi, sil
    rsi = t220;

    // 0x180ff7c97: sub r9, r12
    r9 = t221;

    // 0x180ff7c9a: add r9, 0x49301
    r9 = t222;

    // 0x180ff7ca1: imul r9, rsi
    r9 = t223;

    // 0x180ff7cb5: mov rdi, r10
    rdi = v6895;

    // 0x180ff7cb8: mov r11, r10
    r11 = v6895;

    // 0x180ff7cbb: xor rdi, rsi
    rdi = v7017;

    // 0x180ff7cc2: mov rcx, rdi
    rcx = v7030;

    // 0x180ff7cc9: mov r14, rdi
    r14 = v7030;

    // 0x180ff7d02: mov rdi, r11
    rdi = v7021;

    // 0x180ff7d05: xor rdi, rsi
    rdi = v7105;

    // 0x180ff7d0c: mov rcx, rdi
    rcx = v7116;

    // 0x180ff7d13: mov r8, rdi
    r8 = v7116;

    // 0x180ff7d2a: lea rax, [r12 + r9]
    rax = t224;

    // 0x180ff7d2e: sub r8, rax
    r8 = t225;

    // 0x180ff7d3b: add rdx, r8
    rdx = t226;

    // 0x180ff7d42: add rax, rdx
    rax = v7170;

    // 0x180ff7d4f: sub rdi, rax
    rdi = t227;

    // 0x180ff7d5c: mov r8, r15
    r8 = v6450;

    // 0x180ff7d5f: xor r8, rsi
    r8 = t228;

    // 0x180ff7d62: imul r8, rsi
    r8 = t229;

    // 0x180ff7d66: mov rcx, r8
    rcx = v7223;

    // 0x180ff7d69: shr rcx, 0x3c
    rcx = t230;

    // 0x180ff7d6d: mov rax, r8
    rax = v7223;

    // 0x180ff7d70: shr rax, 0x20
    rax = t231;

    // 0x180ff7d74: shr rax, cl
    rax = t232;

    // 0x180ff7d81: mov rbx, r15
    rbx = v6450;

    // 0x180ff7d84: xor rbx, r14
    rbx = t233;

    // 0x180ff7d87: imul rbx, r14
    rbx = t234;

    // 0x180ff7d8b: mov rcx, rbx
    rcx = v7263;

    // 0x180ff7d8e: shr rcx, 0x3c
    rcx = t235;

    // 0x180ff7d92: mov r11, rbx
    r11 = v7263;

    // 0x180ff7d95: shr r11, 0x20
    r11 = t236;

    // 0x180ff7d99: shr r11, cl
    r11 = t237;

    // 0x180ff7d9c: xor rax, r8
    rax = t238;

    // 0x180ff7d9f: imul rax, rsi
    rax = t239;

    // 0x180ff7da3: xor r11, rbx
    r11 = t240;

    // 0x180ff7da6: imul r11, r14
    r11 = t241;

    // 0x180ff7daa: xor r11, rax
    r11 = t242;

    // 0x180ff7db7: xor rsi, r11
    rsi = t243;

    // 0x180ff7dc4: mov r11, r15
    r11 = v6450;

    // 0x180ff7dc7: xor r11, r8
    r11 = t244;

    // 0x180ff7dca: imul r11, r8
    r11 = t245;

    // 0x180ff7dce: mov rcx, r11
    rcx = v7341;

    // 0x180ff7dd1: shr rcx, 0x3c
    rcx = t246;

    // 0x180ff7dd5: mov rbx, r11
    rbx = v7341;

    // 0x180ff7dd8: shr rbx, 0x20
    rbx = t247;

    // 0x180ff7ddc: shr rbx, cl
    rbx = t248;

    // 0x180ff7ddf: xor rbx, r11
    rbx = t249;

    // 0x180ff7de2: imul rbx, r8
    rbx = t250;

    // 0x180ff7de6: xor rbx, rax
    rbx = t251;

    // 0x180ff7df3: xor rcx, rbx
    rcx = t252;

    // 0x180ff7df6: mov r11, qword ptr [rbp - 0x18]
    r11 = v5976;

    // 0x180ff7dfa: mov ebx, r11d
    rbx = t253;

    // 0x180ff7dfd: and bl, byte ptr [rbp - 8]
    rbx = t254;

    // 0x180ff7e00: movzx r8d, bl
    r8 = t255;

    // 0x180ff7e04: imul rdi, r8
    rdi = t256;

    // 0x180ff7e08: or rcx, rsi
    rcx = t257;

    // 0x180ff7e0b: sete bl
    rbx = t258;

    // 0x180ff7e0e: and bl, r11b
    rbx = t259;

    // 0x180ff7e1b: mov r11, r15
    r11 = v6450;

    // 0x180ff7e1e: xor r11, rsi
    r11 = t260;

    // 0x180ff7e21: imul r11, rsi
    r11 = t261;

    // 0x180ff7e25: mov rcx, r11
    rcx = v7444;

    // 0x180ff7e28: shr rcx, 0x3c
    rcx = t262;

    // 0x180ff7e2c: mov r14, r11
    r14 = v7444;

    // 0x180ff7e2f: shr r14, 0x20
    r14 = t263;

    // 0x180ff7e33: shr r14, cl
    r14 = t264;

    // 0x180ff7e36: xor r14, r11
    r14 = t265;

    // 0x180ff7e39: imul r14, rsi
    r14 = t266;

    // 0x180ff7e3d: xor r14, rax
    r14 = t267;

    // 0x180ff7e4f: sete sil
    rsi = t268;

    // 0x180ff7e53: movzx ecx, bl
    rcx = t269;

    // 0x180ff7e56: and esi, ecx
    rsi = t270;

    // 0x180ff7e62: xor r15, r11
    r15 = t271;

    // 0x180ff7e65: imul r15, r11
    r15 = t272;

    // 0x180ff7e69: mov rcx, r15
    rcx = v7531;

    // 0x180ff7e6c: shr rcx, 0x3c
    rcx = t273;

    // 0x180ff7e70: mov r14, r15
    r14 = v7531;

    // 0x180ff7e73: shr r14, 0x20
    r14 = t274;

    // 0x180ff7e77: shr r14, cl
    r14 = t275;

    // 0x180ff7e7a: xor r14, r15
    r14 = t276;

    // 0x180ff7e7d: imul r14, r11
    r14 = t277;

    // 0x180ff7e81: xor r14, rax
    r14 = t278;

    // 0x180ff7e84: add rdx, r9
    rdx = v7004;

    // 0x180ff7e87: sub r14, r12
    r14 = t279;

    // 0x180ff7e8a: mov rax, r14
    rax = v7586;

    // 0x180ff7e8d: sub rax, rdx
    rax = t280;

    // 0x180ff7e90: sub rax, rdi
    rax = t281;

    // 0x180ff7e9d: add rcx, rax
    rcx = t282;

    // 0x180ff7ea0: mov r11, qword ptr [rbp - 0x28]
    r11 = v6551;

    // 0x180ff7ea4: add rdx, r11
    rdx = t283;

    // 0x180ff7ea7: add rdx, rdi
    rdx = t284;

    // 0x180ff7eb4: add rax, rdx
    rax = t285;

    // 0x180ff7eb7: imul rcx, rsi
    rcx = t286;

    // 0x180ff7ebb: add rax, rcx
    rax = t287;

    // 0x180ff7ec3: sub rcx, r12
    rcx = t288;

    // 0x180ff7ec6: imul rcx, r8
    rcx = t289;

    // 0x180ff7eca: sub r14, rcx
    r14 = t290;

    // 0x180ff7ed7: add rdx, r14
    rdx = t291;

    // 0x180ff7eda: imul rdx, rsi
    rdx = t292;

    // 0x180ff7ede: or rsi, r8
    rsi = t293;

    // 0x180ff7ee1: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6081;

    // 0x180ff7ee5: mov r8, qword ptr [rbp - 0x38]
    r8 = v6016;

    // 0x180ff7ee9: sub r8, rdi
    r8 = t294;

    // 0x180ff7eec: imul r8, rsi
    r8 = t295;

    // 0x180ff7ef0: add r8, rdi
    r8 = t296;

    // 0x180ff7efe: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6456;

    // 0x180ff7f02: mov r8, qword ptr [rbp - 0x30]
    r8 = v6743;

    // 0x180ff7f06: sub r8, rdi
    r8 = v7753;

    // 0x180ff7f0d: add r8, rdi
    r8 = v7751;

    // 0x180ff7f21: mov r9, qword ptr [rbp - 8]
    r9 = v5957;

    // 0x180ff7f25: xor rdi, r9
    rdi = t297;

    // 0x180ff7f32: xor r8, r9
    r8 = t298;

    // 0x180ff7f35: sub r8, rdi
    r8 = t299;

    // 0x180ff7f42: add r9, r8
    r9 = t300;

    // 0x180ff7f4f: add r8, rdi
    r8 = t301;

    // 0x180ff7f52: imul r9, rsi
    r9 = t302;

    // 0x180ff7f56: add r8, r9
    r8 = t303;

    // 0x180ff7f60: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6425;

    // 0x180ff7f64: mov r8, r11
    r8 = v7622;

    // 0x180ff7f67: add r8, rdi
    r8 = t304;

    // 0x180ff7f6a: add r8, rcx
    r8 = t305;

    // 0x180ff7f77: add rcx, r8
    rcx = t306;

    // 0x180ff7f7a: add rcx, rdx
    rcx = t307;

    // 0x180ff7f84: or r10, qword ptr [rbp - 0x20]
    r10 = v6973;

    // 0x180ff7f92: imul rcx, r10
    rcx = t308;

    // 0x180ff7fa0: imul r10, rdx
    r10 = t309;

    // 0x180ff7fae: add rdx, r10
    rdx = t310;

    // 0x180ff7fb1: imul rdx, rsi
    rdx = t311;

    // 0x180ff7fb5: add rcx, rdi
    rcx = t312;

    // 0x180ff7fb8: add rcx, rdx
    rcx = t313;

    // 0x180ff7fc5: add rdx, rcx
    rdx = t314;

    // 0x180ff7fc8: add rdx, rax
    rdx = t315;

    // 0x180ff7fcb: mov r12, r13
    r12 = v5953;

    // 0x180ff7fd2: pop rbp
    rbp = v4812;

    // 0x180390588: mov rax, qword ptr [r12 + 0x198]
    rax = v7838;

    // 0x180390590: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v7887;

    // 0x18039059f: mov rsp, r12
    rsp = v7973;

    // 0x1803905a2: lea rdx, [r12 + rax]
    rdx = t316;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t317;
    zmm0 = t318;
    zmm0 = t132;
    zmm0 = t131;
    zmm0 = t130;
    zmm0 = t129;
    zmm0 = t128;
    zmm0 = t127;
    zmm0 = t319;
    zmm0 = t125;
    zmm0 = t124;
    zmm0 = t320;

    // 0x1803905ba: add rsp, rax
    rsp = t321;

    // 0x1803905d6: mov r12, rsp
    r12 = v8789;

    // 0x1803905d9: and rsp, 0xfffffffffffffff0
    rsp = t322;

    // 0x1803905dd: sub rsp, 8
    rsp = t323;

    // 0x1816cde59: mov rax, qword ptr [r12]
    rax = v7654;

    // 0x1816cde67: add rcx, rax
    rcx = t324;

    // 0x1816cde78: add rdx, rax
    rdx = t325;

    // 0x1816cde83: add rcx, qword ptr [r12 + 0x50]
    rcx = t326;

    // 0x1816cde92: add rax, rcx
    rax = t327;

    // 0x180ff790a: push rbp
    rsp = t328;

    // 0x180ff790b: mov rbp, rsp
    rbp = v8881;

    // 0x180ff790e: sub rsp, 0x50
    rsp = t329;

    // 0x180ff7912: mov r13, r12
    r13 = v8798;

    // 0x180ff7915: mov r8, qword ptr [r12 + 0x80]
    r8 = v7721;

    // 0x180ff791d: mov rdx, qword ptr [r12 + 0x198]
    rdx = v8842;

    // 0x180ff7934: seta bl
    rbx = t330;

    // 0x180ff7941: xor rax, rdx
    rax = t331;

    // 0x180ff7948: add rax, qword ptr [r12 + 0xc0]
    rax = t332;

    // 0x180ff795a: add rcx, rax
    rcx = t333;

    // 0x180ff795d: mov r14, rcx
    r14 = v8958;

    // 0x180ff796a: xor rax, rdx
    rax = t334;

    // 0x180ff7977: add rsi, rax
    rsi = t335;

    // 0x180ff7984: mov rdi, r8
    rdi = v8905;

    // 0x180ff7987: xor rdi, rdx
    rdi = t336;

    // 0x180ff798a: imul rdi, rdx
    rdi = t337;

    // 0x180ff798e: mov rcx, rdi
    rcx = v8998;

    // 0x180ff7991: shr rcx, 0x3c
    rcx = t338;

    // 0x180ff7995: mov rax, rdi
    rax = v8998;

    // 0x180ff7998: shr rax, 0x20
    rax = t339;

    // 0x180ff799c: shr rax, cl
    rax = t340;

    // 0x180ff79a9: mov r10, r8
    r10 = v8905;

    // 0x180ff79ac: mov r11, r8
    r11 = v8905;

    // 0x180ff79af: xor r10, r9
    r10 = t341;

    // 0x180ff79b2: imul r10, r9
    r10 = t342;

    // 0x180ff79b6: mov rcx, r10
    rcx = v9040;

    // 0x180ff79b9: shr rcx, 0x3c
    rcx = t343;

    // 0x180ff79bd: mov r8, r10
    r8 = v9040;

    // 0x180ff79c0: shr r8, 0x20
    r8 = t344;

    // 0x180ff79c4: shr r8, cl
    r8 = t345;

    // 0x180ff79c7: xor rax, rdi
    rax = t346;

    // 0x180ff79ca: imul rax, rdx
    rax = t347;

    // 0x180ff79ce: xor r8, r10
    r8 = t348;

    // 0x180ff79d1: imul r8, r9
    r8 = t349;

    // 0x180ff79d5: xor rax, r8
    rax = t350;

    // 0x180ff79e2: add rdi, rax
    rdi = t351;

    // 0x180ff79ef: mov rdx, r11
    rdx = v9031;

    // 0x180ff79f2: xor rdx, rax
    rdx = t352;

    // 0x180ff79f5: imul rdx, rax
    rdx = t353;

    // 0x180ff79f9: mov rcx, rdx
    rcx = v9119;

    // 0x180ff79fc: shr rcx, 0x3c
    rcx = t354;

    // 0x180ff7a00: mov r9, rdx
    r9 = v9119;

    // 0x180ff7a03: shr r9, 0x20
    r9 = t355;

    // 0x180ff7a07: shr r9, cl
    r9 = t356;

    // 0x180ff7a0a: xor r9, rdx
    r9 = t357;

    // 0x180ff7a0d: imul r9, rax
    r9 = t358;

    // 0x180ff7a11: xor r9, r8
    r9 = t359;

    // 0x180ff7a1e: xor r10, r9
    r10 = t360;

    // 0x180ff7a2b: mov rdx, r11
    rdx = v9031;

    // 0x180ff7a2e: mov r15, r11
    r15 = v9031;

    // 0x180ff7a35: xor rdx, r9
    rdx = t361;

    // 0x180ff7a38: imul rdx, r9
    rdx = t362;

    // 0x180ff7a3c: mov rcx, rdx
    rcx = v9199;

    // 0x180ff7a3f: shr rcx, 0x3c
    rcx = t363;

    // 0x180ff7a43: mov r11, rdx
    r11 = v9199;

    // 0x180ff7a46: shr r11, 0x20
    r11 = t364;

    // 0x180ff7a4a: shr r11, cl
    r11 = t365;

    // 0x180ff7a4d: lea rcx, [rbp - 0x50]
    rcx = t366;

    // 0x180ff7a51: xor r11, rdx
    r11 = t367;

    // 0x180ff7a54: mov rdx, r14
    rdx = v8966;

    // 0x180ff7a57: mov rax, r14
    rax = v8966;

    // 0x180ff7a5e: sub rdx, rcx
    rdx = t368;

    // 0x180ff7a61: imul rdx, rbx
    rdx = t369;

    // 0x180ff7a65: imul r11, r9
    r11 = t370;

    // 0x180ff7a69: xor r11, r8
    r11 = t371;

    // 0x180ff7a76: xor rcx, r11
    rcx = t372;

    // 0x180ff7a7c: or rcx, r10
    rcx = t373;

    // 0x180ff7a7f: sete r9b
    r9 = t374;

    // 0x180ff7a8d: mov r11, r15
    r11 = v9179;

    // 0x180ff7a90: xor r11, r10
    r11 = t375;

    // 0x180ff7a93: imul r11, r10
    r11 = t376;

    // 0x180ff7a97: mov rcx, r11
    rcx = v9311;

    // 0x180ff7a9a: shr rcx, 0x3c
    rcx = t377;

    // 0x180ff7a9e: mov r14, r11
    r14 = v9311;

    // 0x180ff7aa1: shr r14, 0x20
    r14 = t378;

    // 0x180ff7aa5: shr r14, cl
    r14 = t379;

    // 0x180ff7aa8: xor r14, r11
    r14 = t380;

    // 0x180ff7aab: imul r14, r10
    r14 = t381;

    // 0x180ff7aaf: xor r14, r8
    r14 = t382;

    // 0x180ff7aca: mov rcx, qword ptr [r13 + 0x78]
    rcx = v2048;

    // 0x180ff7ace: sete r12b
    r12 = t383;

    // 0x180ff7ad2: and r12d, r9d
    r12 = t384;

    // 0x180ff7ad5: mov r15, qword ptr [r13 + 0xc8]
    r15 = v2051;

    // 0x180ff7adc: imul r12, rdi
    r12 = t385;

    // 0x180ff7aeb: mov r9, qword ptr [r13]
    r9 = v8821;

    // 0x180ff7aef: lea r11, [rbp - 0x50]
    r11 = t366;

    // 0x180ff7b01: mov r14, qword ptr [rbp - 8]
    r14 = v8907;

    // 0x180ff7b05: xor rsi, r14
    rsi = t386;

    // 0x180ff7b08: mov rdi, r8
    rdi = v9375;

    // 0x180ff7b0b: sub rdi, r11
    rdi = t387;

    // 0x180ff7b0e: add rdi, rsi
    rdi = t388;

    // 0x180ff7b1b: add rsi, rdi
    rsi = t389;

    // 0x180ff7b1e: mov r10, rbx
    r10 = v8926;

    // 0x180ff7b25: imul rsi, rbx
    rsi = t390;

    // 0x180ff7b2d: add r9, r12
    r9 = t391;

    // 0x180ff7b3a: lea esi, [rcx + r8]
    rsi = t392;

    // 0x180ff7b3e: and esi, 0x3fffffff
    rsi = t393;

    // 0x180ff7b44: mov r9, rcx
    r9 = v9388;

    // 0x180ff7b47: shr r9, 0x1e
    r9 = t394;

    // 0x180ff7b50: setb dil
    rdi = t395;

    // 0x180ff7b54: add r9d, edi
    r9 = t396;

    // 0x180ff7b57: mov r8, r9
    r8 = v9560;

    // 0x180ff7b5a: shl r8, 0x1e
    r8 = t397;

    // 0x180ff7b5e: or rsi, r8
    rsi = t398;

    // 0x180ff7b61: shr rcx, 0x3c
    rcx = t399;

    // 0x180ff7b6c: sete r8b
    r8 = t400;

    // 0x180ff7b70: and dil, r8b
    rdi = t401;

    // 0x180ff7b73: add dil, cl
    rdi = t402;

    // 0x180ff7b80: and rcx, rsi
    rcx = t403;

    // 0x180ff7b83: movzx esi, dil
    rsi = t404;

    // 0x180ff7b87: shl rsi, 0x3c
    rsi = t405;

    // 0x180ff7b8b: sub rcx, r11
    rcx = t406;

    // 0x180ff7b8e: add rcx, rsi
    rcx = t407;

    // 0x180ff7b9b: mov rbx, r14
    rbx = v9436;

    // 0x180ff7b9e: xor rdi, r14
    rdi = t408;

    // 0x180ff7bab: add rsi, rdi
    rsi = t409;

    // 0x180ff7bae: imul rcx, r10
    rcx = t410;

    // 0x180ff7bc2: mov eax, dword ptr [rcx + r11]
    rax = t411;

    // 0x180ff7bca: seta r8b
    r8 = t412;

    // 0x180ff7bd8: mov rax, qword ptr [rbp - 0x10]
    rax = v9406;

    // 0x180ff7bdc: mov r10, rax
    r10 = v9711;

    // 0x180ff7bdf: xor r10, r9
    r10 = v9709;

    // 0x180ff7be6: mov rcx, r10
    rcx = v9722;

    // 0x180ff7bed: mov rdi, r10
    rdi = v9722;

    // 0x180ff7c0c: mov rsi, rax
    rsi = v9711;

    // 0x180ff7c0f: mov r9, rax
    r9 = v9711;

    // 0x180ff7c12: xor rsi, rdx
    rsi = v9773;

    // 0x180ff7c19: mov rcx, rsi
    rcx = v9786;

    // 0x180ff7c20: mov rax, rsi
    rax = v9786;

    // 0x180ff7c4b: mov rdi, r9
    rdi = v9777;

    // 0x180ff7c4e: mov r10, r9
    r10 = v9777;

    // 0x180ff7c51: xor rdi, rsi
    rdi = v9842;

    // 0x180ff7c58: mov rcx, rdi
    rcx = v9855;

    // 0x180ff7c5f: mov r9, rdi
    r9 = v9855;

    // 0x180ff7c80: mov esi, ebx
    rsi = t413;

    // 0x180ff7c82: and esi, r8d
    rsi = t414;

    // 0x180ff7c85: movzx esi, sil
    rsi = t415;

    // 0x180ff7c97: sub r9, r12
    r9 = t416;

    // 0x180ff7c9a: add r9, 0x49301
    r9 = t417;

    // 0x180ff7ca1: imul r9, rsi
    r9 = t418;

    // 0x180ff7cb5: mov rdi, r10
    rdi = v9846;

    // 0x180ff7cb8: mov r11, r10
    r11 = v9846;

    // 0x180ff7cbb: xor rdi, rsi
    rdi = v9968;

    // 0x180ff7cc2: mov rcx, rdi
    rcx = v9981;

    // 0x180ff7cc9: mov r14, rdi
    r14 = v9981;

    // 0x180ff7d02: mov rdi, r11
    rdi = v9972;

    // 0x180ff7d05: xor rdi, rsi
    rdi = v10056;

    // 0x180ff7d0c: mov rcx, rdi
    rcx = v10067;

    // 0x180ff7d13: mov r8, rdi
    r8 = v10067;

    // 0x180ff7d2a: lea rax, [r12 + r9]
    rax = t419;

    // 0x180ff7d2e: sub r8, rax
    r8 = t420;

    // 0x180ff7d3b: add rdx, r8
    rdx = t421;

    // 0x180ff7d42: add rax, rdx
    rax = v10121;

    // 0x180ff7d4f: sub rdi, rax
    rdi = t422;

    // 0x180ff7d5c: mov r8, r15
    r8 = v9400;

    // 0x180ff7d5f: xor r8, rsi
    r8 = t423;

    // 0x180ff7d62: imul r8, rsi
    r8 = t424;

    // 0x180ff7d66: mov rcx, r8
    rcx = v10174;

    // 0x180ff7d69: shr rcx, 0x3c
    rcx = t425;

    // 0x180ff7d6d: mov rax, r8
    rax = v10174;

    // 0x180ff7d70: shr rax, 0x20
    rax = t426;

    // 0x180ff7d74: shr rax, cl
    rax = t427;

    // 0x180ff7d81: mov rbx, r15
    rbx = v9400;

    // 0x180ff7d84: xor rbx, r14
    rbx = t428;

    // 0x180ff7d87: imul rbx, r14
    rbx = t429;

    // 0x180ff7d8b: mov rcx, rbx
    rcx = v10214;

    // 0x180ff7d8e: shr rcx, 0x3c
    rcx = t430;

    // 0x180ff7d92: mov r11, rbx
    r11 = v10214;

    // 0x180ff7d95: shr r11, 0x20
    r11 = t431;

    // 0x180ff7d99: shr r11, cl
    r11 = t432;

    // 0x180ff7d9c: xor rax, r8
    rax = t433;

    // 0x180ff7d9f: imul rax, rsi
    rax = t434;

    // 0x180ff7da3: xor r11, rbx
    r11 = t435;

    // 0x180ff7da6: imul r11, r14
    r11 = t436;

    // 0x180ff7daa: xor r11, rax
    r11 = t437;

    // 0x180ff7db7: xor rsi, r11
    rsi = t438;

    // 0x180ff7dc4: mov r11, r15
    r11 = v9400;

    // 0x180ff7dc7: xor r11, r8
    r11 = t439;

    // 0x180ff7dca: imul r11, r8
    r11 = t440;

    // 0x180ff7dce: mov rcx, r11
    rcx = v10292;

    // 0x180ff7dd1: shr rcx, 0x3c
    rcx = t441;

    // 0x180ff7dd5: mov rbx, r11
    rbx = v10292;

    // 0x180ff7dd8: shr rbx, 0x20
    rbx = t442;

    // 0x180ff7ddc: shr rbx, cl
    rbx = t443;

    // 0x180ff7ddf: xor rbx, r11
    rbx = t444;

    // 0x180ff7de2: imul rbx, r8
    rbx = t445;

    // 0x180ff7de6: xor rbx, rax
    rbx = t446;

    // 0x180ff7df3: xor rcx, rbx
    rcx = t447;

    // 0x180ff7df6: mov r11, qword ptr [rbp - 0x18]
    r11 = v8926;

    // 0x180ff7dfa: mov ebx, r11d
    rbx = t448;

    // 0x180ff7dfd: and bl, byte ptr [rbp - 8]
    rbx = t449;

    // 0x180ff7e00: movzx r8d, bl
    r8 = t450;

    // 0x180ff7e04: imul rdi, r8
    rdi = t451;

    // 0x180ff7e08: or rcx, rsi
    rcx = t452;

    // 0x180ff7e0b: sete bl
    rbx = t453;

    // 0x180ff7e0e: and bl, r11b
    rbx = t454;

    // 0x180ff7e1b: mov r11, r15
    r11 = v9400;

    // 0x180ff7e1e: xor r11, rsi
    r11 = t455;

    // 0x180ff7e21: imul r11, rsi
    r11 = t456;

    // 0x180ff7e25: mov rcx, r11
    rcx = v10395;

    // 0x180ff7e28: shr rcx, 0x3c
    rcx = t457;

    // 0x180ff7e2c: mov r14, r11
    r14 = v10395;

    // 0x180ff7e2f: shr r14, 0x20
    r14 = t458;

    // 0x180ff7e33: shr r14, cl
    r14 = t459;

    // 0x180ff7e36: xor r14, r11
    r14 = t460;

    // 0x180ff7e39: imul r14, rsi
    r14 = t461;

    // 0x180ff7e3d: xor r14, rax
    r14 = t462;

    // 0x180ff7e4f: sete sil
    rsi = t463;

    // 0x180ff7e53: movzx ecx, bl
    rcx = t464;

    // 0x180ff7e56: and esi, ecx
    rsi = t465;

    // 0x180ff7e62: xor r15, r11
    r15 = t466;

    // 0x180ff7e65: imul r15, r11
    r15 = t467;

    // 0x180ff7e69: mov rcx, r15
    rcx = v10482;

    // 0x180ff7e6c: shr rcx, 0x3c
    rcx = t468;

    // 0x180ff7e70: mov r14, r15
    r14 = v10482;

    // 0x180ff7e73: shr r14, 0x20
    r14 = t469;

    // 0x180ff7e77: shr r14, cl
    r14 = t470;

    // 0x180ff7e7a: xor r14, r15
    r14 = t471;

    // 0x180ff7e7d: imul r14, r11
    r14 = t472;

    // 0x180ff7e81: xor r14, rax
    r14 = t473;

    // 0x180ff7e84: add rdx, r9
    rdx = v9955;

    // 0x180ff7e87: sub r14, r12
    r14 = t474;

    // 0x180ff7e8a: mov rax, r14
    rax = v10537;

    // 0x180ff7e8d: sub rax, rdx
    rax = t475;

    // 0x180ff7e90: sub rax, rdi
    rax = t476;

    // 0x180ff7e9d: add rcx, rax
    rcx = t477;

    // 0x180ff7ea0: mov r11, qword ptr [rbp - 0x28]
    r11 = v9501;

    // 0x180ff7ea4: add rdx, r11
    rdx = t478;

    // 0x180ff7ea7: add rdx, rdi
    rdx = t479;

    // 0x180ff7eb4: add rax, rdx
    rax = t480;

    // 0x180ff7eb7: imul rcx, rsi
    rcx = t481;

    // 0x180ff7ebb: add rax, rcx
    rax = t482;

    // 0x180ff7ec3: sub rcx, r12
    rcx = t483;

    // 0x180ff7ec6: imul rcx, r8
    rcx = t484;

    // 0x180ff7eca: sub r14, rcx
    r14 = t485;

    // 0x180ff7ed7: add rdx, r14
    rdx = t486;

    // 0x180ff7eda: imul rdx, rsi
    rdx = t487;

    // 0x180ff7ede: or rsi, r8
    rsi = t488;

    // 0x180ff7ee1: mov rdi, qword ptr [rbp - 0x48]
    rdi = v9031;

    // 0x180ff7ee5: mov r8, qword ptr [rbp - 0x38]
    r8 = v8966;

    // 0x180ff7ee9: sub r8, rdi
    r8 = t489;

    // 0x180ff7eec: imul r8, rsi
    r8 = t490;

    // 0x180ff7ef0: add r8, rdi
    r8 = t491;

    // 0x180ff7efe: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9406;

    // 0x180ff7f02: mov r8, qword ptr [rbp - 0x30]
    r8 = v9694;

    // 0x180ff7f06: sub r8, rdi
    r8 = v10704;

    // 0x180ff7f09: imul r8, rsi
    r8 = t492;

    // 0x180ff7f0d: add r8, rdi
    r8 = v10714;

    // 0x180ff7f21: mov r9, qword ptr [rbp - 8]
    r9 = v8907;

    // 0x180ff7f25: xor rdi, r9
    rdi = t493;

    // 0x180ff7f32: xor r8, r9
    r8 = t494;

    // 0x180ff7f35: sub r8, rdi
    r8 = t495;

    // 0x180ff7f42: add r9, r8
    r9 = t496;

    // 0x180ff7f4f: add r8, rdi
    r8 = t497;

    // 0x180ff7f52: imul r9, rsi
    r9 = t498;

    // 0x180ff7f56: add r8, r9
    r8 = t499;

    // 0x180ff7f60: mov rdi, qword ptr [rbp - 0x40]
    rdi = v9375;

    // 0x180ff7f64: mov r8, r11
    r8 = v10573;

    // 0x180ff7f67: add r8, rdi
    r8 = t500;

    // 0x180ff7f6a: add r8, rcx
    r8 = t501;

    // 0x180ff7f77: add rcx, r8
    rcx = t502;

    // 0x180ff7f7a: add rcx, rdx
    rcx = t503;

    // 0x180ff7f84: or r10, qword ptr [rbp - 0x20]
    r10 = v9924;

    // 0x180ff7f92: imul rcx, r10
    rcx = t504;

    // 0x180ff7fa0: imul r10, rdx
    r10 = t505;

    // 0x180ff7fae: add rdx, r10
    rdx = t506;

    // 0x180ff7fb1: imul rdx, rsi
    rdx = t507;

    // 0x180ff7fb5: add rcx, rdi
    rcx = t508;

    // 0x180ff7fb8: add rcx, rdx
    rcx = t509;

    // 0x180ff7fc5: add rdx, rcx
    rdx = t510;

    // 0x180ff7fc8: add rdx, rax
    rdx = t511;

    // 0x180ff7fcb: mov r12, r13
    r12 = v8903;

    // 0x180ff7fce: add rsp, 0x50
    rsp = t512;

    // 0x180ff7fd2: pop rbp
    rbp = v7983;
    rsp = t513;

    // 0x1803d9889: mov rsp, r12
    rsp = v10924;

    // 0x1803d988c: call 0x180390039
    rsp = t514;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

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
    rcx = v2048;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10672;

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
    r9 = v2051;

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
    rax = v10718;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180390124: ret
    rsp = t515;

    // 0x1803d9891: lea rsp, [rsp + 0x1c0]
    rsp = t516;

    // 0x1803d9899: ret
    rsp = t517;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t518;
    *(uint8_t*)0x7fff001fee4e = t519;
    *(uint8_t*)0x7fff001fee4d = t520;
    *(uint8_t*)0x7fff001fee4c = t521;
    *(uint8_t*)0x7fff001fee4b = t522;
    *(uint8_t*)0x7fff001fee4a = t523;
    *(uint8_t*)0x7fff001fee49 = t524;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t525;
    *(uint8_t*)0x7fff001fee7e = t526;
    *(uint8_t*)0x7fff001fee7d = t527;
    *(uint8_t*)0x7fff001fee7c = t528;
    *(uint8_t*)0x7fff001fee7b = t529;
    *(uint8_t*)0x7fff001fee7a = t530;
    *(uint8_t*)0x7fff001fee79 = t531;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t532;
    *(uint8_t*)0x7fff001fee26 = t533;
    *(uint8_t*)0x7fff001fee25 = t534;
    *(uint8_t*)0x7fff001fee24 = t535;
    *(uint8_t*)0x7fff001fee23 = t536;
    *(uint8_t*)0x7fff001fee22 = t537;
    *(uint8_t*)0x7fff001fee21 = t538;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t539;
    *(uint8_t*)0x7fff001feebe = t540;
    *(uint8_t*)0x7fff001feebd = t541;
    *(uint8_t*)0x7fff001feebc = t542;
    *(uint8_t*)0x7fff001feebb = t543;
    *(uint8_t*)0x7fff001feeba = t544;
    *(uint8_t*)0x7fff001feeb9 = t545;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t546;
    *(uint8_t*)0x7fff001feec6 = t547;
    *(uint8_t*)0x7fff001feec5 = t548;
    *(uint8_t*)0x7fff001feec4 = t549;
    *(uint8_t*)0x7fff001feec3 = t550;
    *(uint8_t*)0x7fff001feec2 = t551;
    *(uint8_t*)0x7fff001feec1 = t552;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t553;
    *(uint8_t*)0x7fff001feee6 = t554;
    *(uint8_t*)0x7fff001feee5 = t555;
    *(uint8_t*)0x7fff001feee4 = t556;
    *(uint8_t*)0x7fff001feee3 = t557;
    *(uint8_t*)0x7fff001feee2 = t558;
    *(uint8_t*)0x7fff001feee1 = t559;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t560;
    *(uint8_t*)0x7fff001feefe = t561;
    *(uint8_t*)0x7fff001feefd = t562;
    *(uint8_t*)0x7fff001feefc = t563;
    *(uint8_t*)0x7fff001feefb = t564;
    *(uint8_t*)0x7fff001feefa = t565;
    *(uint8_t*)0x7fff001feef9 = t566;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t567;
    *(uint8_t*)0x7fff001fef0e = t568;
    *(uint8_t*)0x7fff001fef0d = t569;
    *(uint8_t*)0x7fff001fef0c = t570;
    *(uint8_t*)0x7fff001fef0b = t571;
    *(uint8_t*)0x7fff001fef0a = t572;
    *(uint8_t*)0x7fff001fef09 = t573;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t574;
    *(uint8_t*)0x7fff001fef36 = t575;
    *(uint8_t*)0x7fff001fef35 = t576;
    *(uint8_t*)0x7fff001fef34 = t577;
    *(uint8_t*)0x7fff001fef33 = t578;
    *(uint8_t*)0x7fff001fef32 = t579;
    *(uint8_t*)0x7fff001fef31 = t580;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t581;
    *(uint8_t*)0x7fff001fef66 = t582;
    *(uint8_t*)0x7fff001fef65 = t583;
    *(uint8_t*)0x7fff001fef64 = t584;
    *(uint8_t*)0x7fff001fef63 = t585;
    *(uint8_t*)0x7fff001fef62 = t586;
    *(uint8_t*)0x7fff001fef61 = t587;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t588;
    *(uint8_t*)0x7fff001fef7e = t589;
    *(uint8_t*)0x7fff001fef7d = t590;
    *(uint8_t*)0x7fff001fef7c = t591;
    *(uint8_t*)0x7fff001fef7b = t592;
    *(uint8_t*)0x7fff001fef7a = t593;
    *(uint8_t*)0x7fff001fef79 = t594;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t595;
    *(uint8_t*)0x7fff001fefbe = t596;
    *(uint8_t*)0x7fff001fefbd = t597;
    *(uint8_t*)0x7fff001fefbc = t598;
    *(uint8_t*)0x7fff001fefbb = t599;
    *(uint8_t*)0x7fff001fefba = t600;
    *(uint8_t*)0x7fff001fefb9 = t601;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803a9698: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801fb81d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801fb82e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ff790a: push rbp
    *(uint8_t*)0x7fff001fee37 = t595;
    *(uint8_t*)0x7fff001fee36 = t596;
    *(uint8_t*)0x7fff001fee35 = t597;
    *(uint8_t*)0x7fff001fee34 = t598;
    *(uint8_t*)0x7fff001fee33 = t599;
    *(uint8_t*)0x7fff001fee32 = t600;
    *(uint8_t*)0x7fff001fee31 = t601;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ff7931: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x8bfd3e50f4fe958a;

    // 0x180ff7944: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2796;

    // 0x180ff7a31: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t602;
    *(uint8_t*)0x7fff001fedee = t603;
    *(uint8_t*)0x7fff001feded = t604;
    *(uint8_t*)0x7fff001fedec = t605;
    *(uint8_t*)0x7fff001fedeb = t606;
    *(uint8_t*)0x7fff001fedea = t607;
    *(uint8_t*)0x7fff001fede9 = t608;
    *(uint64_t*)0x7fff001fede8 = v2920;

    // 0x180ff7a5a: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v2855;

    // 0x180ff7abf: cmp r14, rcx
    *(bytes<0>*)<sym> = t609;

    // 0x180ff7ac6: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3264;

    // 0x180ff7ad2: and r12d, r9d
    *(bytes<0>*)<sym> = t610;

    // 0x180ff7ae7: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3295;

    // 0x180ff7af3: mov qword ptr [rdx + r11], rsi
    *(uint64_t*)0x7fff001fede0 = v2868;

    // 0x180ff7b21: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2815;

    // 0x180ff7b29: mov qword ptr [rsi + r11], rax
    *(uint64_t*)0x7fff001fede0 = v3128;

    // 0x180ff7b30: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t611;
    *(uint8_t*)0x7fff001fee0e = t612;
    *(uint8_t*)0x7fff001fee0d = t613;
    *(uint8_t*)0x7fff001fee0c = t614;
    *(uint8_t*)0x7fff001fee0b = t615;
    *(uint8_t*)0x7fff001fee0a = t616;
    *(uint8_t*)0x7fff001fee09 = t617;
    *(uint64_t*)0x7fff001fee08 = v3390;

    // 0x180ff7b3a: lea esi, [rcx + r8]
    *(bytes<0>*)<sym> = t618;

    // 0x180ff7b3e: and esi, 0x3fffffff
    *(bytes<0>*)<sym> = t619;

    // 0x180ff7b4d: cmp esi, r8d
    *(bytes<0>*)<sym> = t620;

    // 0x180ff7b54: add r9d, edi
    *(bytes<0>*)<sym> = t621;

    // 0x180ff7b65: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t622;

    // 0x180ff7b83: movzx esi, dil
    *(bytes<0>*)<sym> = t623;
    *(bytes<0>*)<sym> = t624;

    // 0x180ff7bbf: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xf6d7ebc1b042b780;

    // 0x180ff7bc6: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3582;

    // 0x180ff7bf7: mov qword ptr [rdx + r11], rsi
    *(uint64_t*)0x7fff001fede0 = v3553;

    // 0x180ff7c89: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3808;

    // 0x180ff7ced: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf860ea8a1935fe78;

    // 0x180ff7e4c: cmp r14, rcx
    *(bytes<0>*)<sym> = t625;

    // 0x180ff7ef3: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = t626;
    *(uint8_t*)0x7fff001fee46 = t627;
    *(uint8_t*)0x7fff001fee45 = t628;
    *(uint8_t*)0x7fff001fee44 = t629;
    *(uint8_t*)0x7fff001fee43 = t630;
    *(uint8_t*)0x7fff001fee42 = t631;
    *(uint8_t*)0x7fff001fee41 = t632;
    *(uint64_t*)0x7fff001fee40 = v4483;

    // 0x180ff7ef7: mov qword ptr [r13 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t633;
    *(uint8_t*)0x7fff001feec6 = t634;
    *(uint8_t*)0x7fff001feec5 = t635;
    *(uint8_t*)0x7fff001feec4 = t636;
    *(uint8_t*)0x7fff001feec3 = t637;
    *(uint8_t*)0x7fff001feec2 = t638;
    *(uint8_t*)0x7fff001feec1 = t639;
    *(uint64_t*)0x7fff001feec0 = v4550;

    // 0x180ff7f10: mov qword ptr [r13 + 0x170], r8
    *(uint64_t*)0x7fff001fefb0 = v4596;

    // 0x180ff7f59: mov qword ptr [r13 + 0x198], r8
    *(uint64_t*)0x7fff001fefd8 = v4667;

    // 0x180ff7f7d: mov qword ptr [r13 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t640;
    *(uint8_t*)0x7fff001fefe6 = t641;
    *(uint8_t*)0x7fff001fefe5 = t642;
    *(uint8_t*)0x7fff001fefe4 = t643;
    *(uint8_t*)0x7fff001fefe3 = t644;
    *(uint8_t*)0x7fff001fefe2 = t645;
    *(uint8_t*)0x7fff001fefe1 = t646;
    *(uint64_t*)0x7fff001fefe0 = v4716;

    // 0x1803905a6: test rax, rax
    *(bytes<0>*)<sym> = v4816;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t647;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee27 = v2075;
    *(uint8_t*)0x7fff001fee26 = v2076;
    *(uint8_t*)0x7fff001fee25 = v2077;
    *(uint8_t*)0x7fff001fee24 = v2078;
    *(uint8_t*)0x7fff001fee23 = v2079;
    *(uint8_t*)0x7fff001fee22 = v2080;
    *(uint8_t*)0x7fff001fee21 = v2081;
    *(uint8_t*)0x7fff001fee1f = v4559;
    *(uint8_t*)0x7fff001fee1e = v4560;
    *(uint8_t*)0x7fff001fee1d = v4561;
    *(uint8_t*)0x7fff001fee1c = v4562;
    *(uint8_t*)0x7fff001fee1b = v4563;
    *(uint8_t*)0x7fff001fee1a = v4564;
    *(uint8_t*)0x7fff001fee19 = v4565;
    *(uint128_t*)0x7fff001fee18 = v4849;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe70;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee28 = 0x2;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee38 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t648;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee57 = v2165;
    *(uint8_t*)0x7fff001fee56 = v2166;
    *(uint8_t*)0x7fff001fee55 = v2167;
    *(uint8_t*)0x7fff001fee54 = v2168;
    *(uint8_t*)0x7fff001fee53 = v2169;
    *(uint8_t*)0x7fff001fee52 = v2170;
    *(uint8_t*)0x7fff001fee51 = v2171;
    *(uint8_t*)0x7fff001fee4f = v2146;
    *(uint8_t*)0x7fff001fee4e = v2147;
    *(uint8_t*)0x7fff001fee4d = v2148;
    *(uint8_t*)0x7fff001fee4c = v2149;
    *(uint8_t*)0x7fff001fee4b = v2150;
    *(uint8_t*)0x7fff001fee4a = v2151;
    *(uint8_t*)0x7fff001fee49 = v2152;
    *(uint128_t*)0x7fff001fee48 = v4964;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee68 = 0x17fffb669;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t649;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee97 = v2294;
    *(uint8_t*)0x7fff001fee96 = v2295;
    *(uint8_t*)0x7fff001fee95 = v2296;
    *(uint8_t*)0x7fff001fee94 = v2297;
    *(uint8_t*)0x7fff001fee93 = v2298;
    *(uint8_t*)0x7fff001fee92 = v2299;
    *(uint8_t*)0x7fff001fee91 = v2300;
    *(uint8_t*)0x7fff001fee8f = v2275;
    *(uint8_t*)0x7fff001fee8e = v2276;
    *(uint8_t*)0x7fff001fee8d = v2277;
    *(uint8_t*)0x7fff001fee8c = v2278;
    *(uint8_t*)0x7fff001fee8b = v2279;
    *(uint8_t*)0x7fff001fee8a = v2280;
    *(uint8_t*)0x7fff001fee89 = v2281;
    *(uint128_t*)0x7fff001fee88 = v5117;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t650;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feea7 = v2316;
    *(uint8_t*)0x7fff001feea6 = v2317;
    *(uint8_t*)0x7fff001feea5 = v2318;
    *(uint8_t*)0x7fff001feea4 = v2319;
    *(uint8_t*)0x7fff001feea3 = v2320;
    *(uint8_t*)0x7fff001feea2 = v2321;
    *(uint8_t*)0x7fff001feea1 = v2322;
    *(uint8_t*)0x7fff001fee9f = v4570;
    *(uint8_t*)0x7fff001fee9e = v4571;
    *(uint8_t*)0x7fff001fee9d = v4572;
    *(uint8_t*)0x7fff001fee9c = v4573;
    *(uint8_t*)0x7fff001fee9b = v4574;
    *(uint8_t*)0x7fff001fee9a = v4575;
    *(uint8_t*)0x7fff001fee99 = v4576;
    *(uint128_t*)0x7fff001fee98 = v5156;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t651;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feec7 = v2365;
    *(uint8_t*)0x7fff001feec6 = v2366;
    *(uint8_t*)0x7fff001feec5 = v2367;
    *(uint8_t*)0x7fff001feec4 = v2368;
    *(uint8_t*)0x7fff001feec3 = v2369;
    *(uint8_t*)0x7fff001feec2 = v2370;
    *(uint8_t*)0x7fff001feec1 = v2371;
    *(uint8_t*)0x7fff001feebf = v2346;
    *(uint8_t*)0x7fff001feebe = v2347;
    *(uint8_t*)0x7fff001feebd = v2348;
    *(uint8_t*)0x7fff001feebc = v2349;
    *(uint8_t*)0x7fff001feebb = v2350;
    *(uint8_t*)0x7fff001feeba = v2351;
    *(uint8_t*)0x7fff001feeb9 = v2352;
    *(uint128_t*)0x7fff001feeb8 = v5233;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t652;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feed7 = v2376;
    *(uint8_t*)0x7fff001feed6 = v2377;
    *(uint8_t*)0x7fff001feed5 = v2378;
    *(uint8_t*)0x7fff001feed4 = v2379;
    *(uint8_t*)0x7fff001feed3 = v2380;
    *(uint8_t*)0x7fff001feed2 = v2381;
    *(uint8_t*)0x7fff001feed1 = v2382;
    *(uint8_t*)0x7fff001feecf = v2357;
    *(uint8_t*)0x7fff001feece = v2358;
    *(uint8_t*)0x7fff001feecd = v2359;
    *(uint8_t*)0x7fff001feecc = v2360;
    *(uint8_t*)0x7fff001feecb = v2361;
    *(uint8_t*)0x7fff001feeca = v2362;
    *(uint8_t*)0x7fff001feec9 = v2363;
    *(uint128_t*)0x7fff001feec8 = v5272;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t653;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feee7 = v2415;
    *(uint8_t*)0x7fff001feee6 = v2416;
    *(uint8_t*)0x7fff001feee5 = v2417;
    *(uint8_t*)0x7fff001feee4 = v2418;
    *(uint8_t*)0x7fff001feee3 = v2419;
    *(uint8_t*)0x7fff001feee2 = v2420;
    *(uint8_t*)0x7fff001feee1 = v2421;
    *(uint8_t*)0x7fff001feedf = v2401;
    *(uint8_t*)0x7fff001feede = v2402;
    *(uint8_t*)0x7fff001feedd = v2403;
    *(uint8_t*)0x7fff001feedc = v2404;
    *(uint8_t*)0x7fff001feedb = v2405;
    *(uint8_t*)0x7fff001feeda = v2406;
    *(uint8_t*)0x7fff001feed9 = v2407;
    *(uint128_t*)0x7fff001feed8 = v5311;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t654;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef17 = v2475;
    *(uint8_t*)0x7fff001fef16 = v2476;
    *(uint8_t*)0x7fff001fef15 = v2477;
    *(uint8_t*)0x7fff001fef14 = v2478;
    *(uint8_t*)0x7fff001fef13 = v2479;
    *(uint8_t*)0x7fff001fef12 = v2480;
    *(uint8_t*)0x7fff001fef11 = v2481;
    *(uint8_t*)0x7fff001fef0f = v2464;
    *(uint8_t*)0x7fff001fef0e = v2465;
    *(uint8_t*)0x7fff001fef0d = v2466;
    *(uint8_t*)0x7fff001fef0c = v2467;
    *(uint8_t*)0x7fff001fef0b = v2468;
    *(uint8_t*)0x7fff001fef0a = v2469;
    *(uint8_t*)0x7fff001fef09 = v2470;
    *(uint128_t*)0x7fff001fef08 = v5426;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef28 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t655;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef47 = v2543;
    *(uint8_t*)0x7fff001fef46 = v2544;
    *(uint8_t*)0x7fff001fef45 = v2545;
    *(uint8_t*)0x7fff001fef44 = v2546;
    *(uint8_t*)0x7fff001fef43 = v2547;
    *(uint8_t*)0x7fff001fef42 = v2548;
    *(uint8_t*)0x7fff001fef41 = v2549;
    *(uint8_t*)0x7fff001fef3f = v2524;
    *(uint8_t*)0x7fff001fef3e = v2525;
    *(uint8_t*)0x7fff001fef3d = v2526;
    *(uint8_t*)0x7fff001fef3c = v2527;
    *(uint8_t*)0x7fff001fef3b = v2528;
    *(uint8_t*)0x7fff001fef3a = v2529;
    *(uint8_t*)0x7fff001fef39 = v2530;
    *(uint128_t*)0x7fff001fef38 = v5541;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t656;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef57 = v2554;
    *(uint8_t*)0x7fff001fef56 = v2555;
    *(uint8_t*)0x7fff001fef55 = v2556;
    *(uint8_t*)0x7fff001fef54 = v2557;
    *(uint8_t*)0x7fff001fef53 = v2558;
    *(uint8_t*)0x7fff001fef52 = v2559;
    *(uint8_t*)0x7fff001fef51 = v2560;
    *(uint8_t*)0x7fff001fef4f = v2535;
    *(uint8_t*)0x7fff001fef4e = v2536;
    *(uint8_t*)0x7fff001fef4d = v2537;
    *(uint8_t*)0x7fff001fef4c = v2538;
    *(uint8_t*)0x7fff001fef4b = v2539;
    *(uint8_t*)0x7fff001fef4a = v2540;
    *(uint8_t*)0x7fff001fef49 = v2541;
    *(uint128_t*)0x7fff001fef48 = v5580;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef58 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t657;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef97 = v2633;
    *(uint8_t*)0x7fff001fef96 = v2634;
    *(uint8_t*)0x7fff001fef95 = v2635;
    *(uint8_t*)0x7fff001fef94 = v2636;
    *(uint8_t*)0x7fff001fef93 = v2637;
    *(uint8_t*)0x7fff001fef92 = v2638;
    *(uint8_t*)0x7fff001fef91 = v2639;
    *(uint8_t*)0x7fff001fef8f = v4605;
    *(uint8_t*)0x7fff001fef8e = v4606;
    *(uint8_t*)0x7fff001fef8d = v4607;
    *(uint8_t*)0x7fff001fef8c = v4608;
    *(uint8_t*)0x7fff001fef8b = v4609;
    *(uint8_t*)0x7fff001fef8a = v4610;
    *(uint8_t*)0x7fff001fef89 = v4611;
    *(uint128_t*)0x7fff001fef88 = v5733;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef98 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fefa8 = 0xffffffffffffffd80000000000000000;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801a91b6: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee1f = t658;
    *(uint8_t*)0x7fff001fee1e = t659;
    *(uint8_t*)0x7fff001fee1d = t660;
    *(uint8_t*)0x7fff001fee1c = t661;
    *(uint8_t*)0x7fff001fee1b = t662;
    *(uint8_t*)0x7fff001fee1a = t663;
    *(uint8_t*)0x7fff001fee19 = t664;
    *(uint64_t*)0x7fff001fee18 = v5871;

    // 0x1801a91c7: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefb7 = t665;
    *(uint8_t*)0x7fff001fefb6 = t666;
    *(uint8_t*)0x7fff001fefb5 = t667;
    *(uint8_t*)0x7fff001fefb4 = t668;
    *(uint8_t*)0x7fff001fefb3 = t669;
    *(uint8_t*)0x7fff001fefb2 = t670;
    *(uint8_t*)0x7fff001fefb1 = t671;
    *(uint64_t*)0x7fff001fefb0 = v5892;

    // 0x180ff790a: push rbp
    *(uint8_t*)0x7fff001fee07 = t672;
    *(uint8_t*)0x7fff001fee06 = t673;
    *(uint8_t*)0x7fff001fee05 = t674;
    *(uint8_t*)0x7fff001fee04 = t675;
    *(uint8_t*)0x7fff001fee03 = t676;
    *(uint8_t*)0x7fff001fee02 = t677;
    *(uint8_t*)0x7fff001fee01 = t678;
    *(uint64_t*)0x7fff001fee00 = v4812;

    // 0x180ff7931: cmp rdx, rax
    *(bytes<0>*)<sym> = t679;

    // 0x180ff7944: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fedff = t680;
    *(uint8_t*)0x7fff001fedfe = t681;
    *(uint8_t*)0x7fff001fedfd = t682;
    *(uint8_t*)0x7fff001fedfc = t683;
    *(uint8_t*)0x7fff001fedfb = t684;
    *(uint8_t*)0x7fff001fedfa = t685;
    *(uint8_t*)0x7fff001fedf9 = t686;
    *(uint64_t*)0x7fff001fedf8 = v5957;

    // 0x180ff7a31: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedbf = t687;
    *(uint8_t*)0x7fff001fedbe = t688;
    *(uint8_t*)0x7fff001fedbd = t689;
    *(uint8_t*)0x7fff001fedbc = t690;
    *(uint8_t*)0x7fff001fedbb = t691;
    *(uint8_t*)0x7fff001fedba = t692;
    *(uint8_t*)0x7fff001fedb9 = t693;
    *(uint64_t*)0x7fff001fedb8 = v6081;

    // 0x180ff7a5a: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedcf = t694;
    *(uint8_t*)0x7fff001fedce = t695;
    *(uint8_t*)0x7fff001fedcd = t696;
    *(uint8_t*)0x7fff001fedcc = t697;
    *(uint8_t*)0x7fff001fedcb = t698;
    *(uint8_t*)0x7fff001fedca = t699;
    *(uint8_t*)0x7fff001fedc9 = t700;
    *(uint64_t*)0x7fff001fedc8 = v6016;

    // 0x180ff7abf: cmp r14, rcx
    *(bytes<0>*)<sym> = t701;

    // 0x180ff7ac6: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x7f;
    *(uint8_t*)0x7fff001fedc2 = 0xff;
    *(uint8_t*)0x7fff001fedc1 = 0xb6;
    *(uint64_t*)0x7fff001fedc0 = v6425;

    // 0x180ff7ad2: and r12d, r9d
    *(bytes<0>*)<sym> = t702;

    // 0x180ff7ae7: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fedf0 = v6456;

    // 0x180ff7af3: mov qword ptr [rdx + r11], rsi
    *(uint8_t*)0x7fff001fefff = t703;
    *(uint8_t*)0x7fff001feffe = t704;
    *(uint8_t*)0x7fff001feffd = t705;
    *(uint8_t*)0x7fff001feffc = t706;
    *(uint8_t*)0x7fff001feffb = t707;
    *(uint8_t*)0x7fff001feffa = t708;
    *(uint8_t*)0x7fff001feff9 = t709;
    *(uint64_t*)0x7fff001feff8 = v6029;

    // 0x180ff7b21: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fede8 = v5976;

    // 0x180ff7b29: mov qword ptr [rsi + r11], rax
    *(uint8_t*)0x180340f77 = t710;
    *(uint8_t*)0x180340f76 = t711;
    *(uint8_t*)0x180340f75 = t712;
    *(uint8_t*)0x180340f74 = t713;
    *(uint8_t*)0x180340f73 = t714;
    *(uint8_t*)0x180340f72 = t715;
    *(uint8_t*)0x180340f71 = t716;
    *(uint64_t*)0x180340f70 = v6289;

    // 0x180ff7b30: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001feddf = t717;
    *(uint8_t*)0x7fff001fedde = t718;
    *(uint8_t*)0x7fff001feddd = t719;
    *(uint8_t*)0x7fff001feddc = t720;
    *(uint8_t*)0x7fff001feddb = t721;
    *(uint8_t*)0x7fff001fedda = t722;
    *(uint8_t*)0x7fff001fedd9 = t723;
    *(uint64_t*)0x7fff001fedd8 = v6551;

    // 0x180ff7b3a: lea esi, [rcx + r8]
    *(bytes<0>*)<sym> = t724;

    // 0x180ff7b3e: and esi, 0x3fffffff
    *(bytes<0>*)<sym> = t725;

    // 0x180ff7b4d: cmp esi, r8d
    *(bytes<0>*)<sym> = t726;

    // 0x180ff7b54: add r9d, edi
    *(bytes<0>*)<sym> = t727;

    // 0x180ff7b65: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t728;

    // 0x180ff7b83: movzx esi, dil
    *(bytes<0>*)<sym> = t729;
    *(bytes<0>*)<sym> = t730;

    // 0x180ff7bbf: cmp r14, rdi
    *(bytes<0>*)<sym> = t731;

    // 0x180ff7bc6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6743;

    // 0x180ff7bf7: mov qword ptr [rdx + r11], rsi
    *(uint8_t*)0x7fff001fefff = t732;
    *(uint8_t*)0x7fff001feffe = t733;
    *(uint8_t*)0x7fff001feffd = t734;
    *(uint8_t*)0x7fff001feffc = t735;
    *(uint8_t*)0x7fff001feffb = t736;
    *(uint8_t*)0x7fff001feffa = t737;
    *(uint8_t*)0x7fff001feff9 = t738;
    *(uint64_t*)0x7fff001feff8 = v6714;

    // 0x180ff7c80: mov esi, ebx
    *(bytes<0>*)<sym> = t739;

    // 0x180ff7c82: and esi, r8d
    *(bytes<0>*)<sym> = t740;

    // 0x180ff7c85: movzx esi, sil
    *(bytes<0>*)<sym> = t741;
    *(bytes<0>*)<sym> = t742;

    // 0x180ff7c89: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fede7 = t743;
    *(uint8_t*)0x7fff001fede6 = t744;
    *(uint8_t*)0x7fff001fede5 = t745;
    *(uint8_t*)0x7fff001fede4 = t746;
    *(uint8_t*)0x7fff001fede3 = t747;
    *(uint8_t*)0x7fff001fede2 = t748;
    *(uint8_t*)0x7fff001fede1 = t749;
    *(uint64_t*)0x7fff001fede0 = v6973;

    // 0x180ff7ced: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf860ea8a1935fe78;

    // 0x180ff7dfa: mov ebx, r11d
    *(bytes<0>*)<sym> = t750;

    // 0x180ff7e00: movzx r8d, bl
    *(bytes<0>*)<sym> = t751;
    *(bytes<0>*)<sym> = t752;

    // 0x180ff7e4c: cmp r14, rcx
    *(bytes<0>*)<sym> = t753;

    // 0x180ff7e53: movzx ecx, bl
    *(bytes<0>*)<sym> = t754;
    *(bytes<0>*)<sym> = t755;

    // 0x180ff7e56: and esi, ecx
    *(bytes<0>*)<sym> = t756;

    // 0x180ff7ef3: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee1f = t757;
    *(uint8_t*)0x7fff001fee1e = t758;
    *(uint8_t*)0x7fff001fee1d = t759;
    *(uint8_t*)0x7fff001fee1c = t760;
    *(uint8_t*)0x7fff001fee1b = t761;
    *(uint8_t*)0x7fff001fee1a = t762;
    *(uint8_t*)0x7fff001fee19 = t763;
    *(uint64_t*)0x7fff001fee18 = v7654;

    // 0x180ff7ef7: mov qword ptr [r13 + 0x80], r8
    *(uint8_t*)0x7fff001fee9f = t764;
    *(uint8_t*)0x7fff001fee9e = t765;
    *(uint8_t*)0x7fff001fee9d = t766;
    *(uint8_t*)0x7fff001fee9c = t767;
    *(uint8_t*)0x7fff001fee9b = t768;
    *(uint8_t*)0x7fff001fee9a = t769;
    *(uint8_t*)0x7fff001fee99 = t770;
    *(uint64_t*)0x7fff001fee98 = v7721;

    // 0x180ff7f10: mov qword ptr [r13 + 0x170], r8
    *(uint64_t*)0x7fff001fef88 = v7767;

    // 0x180ff7f59: mov qword ptr [r13 + 0x198], r8
    *(uint8_t*)0x7fff001fefb7 = t771;
    *(uint8_t*)0x7fff001fefb6 = t772;
    *(uint8_t*)0x7fff001fefb5 = t773;
    *(uint8_t*)0x7fff001fefb4 = t774;
    *(uint8_t*)0x7fff001fefb3 = t775;
    *(uint8_t*)0x7fff001fefb2 = t776;
    *(uint8_t*)0x7fff001fefb1 = t777;
    *(uint64_t*)0x7fff001fefb0 = v7838;

    // 0x180ff7f7d: mov qword ptr [r13 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefbf = t778;
    *(uint8_t*)0x7fff001fefbe = t779;
    *(uint8_t*)0x7fff001fefbd = t780;
    *(uint8_t*)0x7fff001fefbc = t781;
    *(uint8_t*)0x7fff001fefbb = t782;
    *(uint8_t*)0x7fff001fefba = t783;
    *(uint8_t*)0x7fff001fefb9 = t784;
    *(uint64_t*)0x7fff001fefb8 = v7887;

    // 0x1803905a6: test rax, rax
    *(bytes<0>*)<sym> = v7987;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t785;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefdf = v7847;
    *(uint8_t*)0x7fff001fefde = v7848;
    *(uint8_t*)0x7fff001fefdd = v7849;
    *(uint8_t*)0x7fff001fefdc = v7850;
    *(uint8_t*)0x7fff001fefdb = v7851;
    *(uint8_t*)0x7fff001fefda = v7852;
    *(uint8_t*)0x7fff001fefd9 = v7853;
    *(uint8_t*)0x7fff001fefd7 = v5821;
    *(uint8_t*)0x7fff001fefd6 = v5822;
    *(uint8_t*)0x7fff001fefd5 = v5823;
    *(uint8_t*)0x7fff001fefd4 = v5824;
    *(uint8_t*)0x7fff001fefd3 = v5825;
    *(uint8_t*)0x7fff001fefd2 = v5826;
    *(uint8_t*)0x7fff001fefd1 = v5827;
    *(uint128_t*)0x7fff001fefd0 = v8013;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t786;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefbf = v5737;
    *(uint8_t*)0x7fff001fefbe = v5738;
    *(uint8_t*)0x7fff001fefbd = v5739;
    *(uint8_t*)0x7fff001fefbc = v5740;
    *(uint8_t*)0x7fff001fefbb = v5741;
    *(uint8_t*)0x7fff001fefba = v5742;
    *(uint8_t*)0x7fff001fefb9 = v5743;
    *(uint8_t*)0x7fff001fefb7 = v7776;
    *(uint8_t*)0x7fff001fefb6 = v7777;
    *(uint8_t*)0x7fff001fefb5 = v7778;
    *(uint8_t*)0x7fff001fefb4 = v7779;
    *(uint8_t*)0x7fff001fefb3 = v7780;
    *(uint8_t*)0x7fff001fefb2 = v7781;
    *(uint8_t*)0x7fff001fefb1 = v7782;
    *(uint128_t*)0x7fff001fefb0 = v8074;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = v2554;
    *(uint8_t*)0x7fff001fef7e = v2555;
    *(uint8_t*)0x7fff001fef7d = v2556;
    *(uint8_t*)0x7fff001fef7c = v2557;
    *(uint8_t*)0x7fff001fef7b = v2558;
    *(uint8_t*)0x7fff001fef7a = v2559;
    *(uint8_t*)0x7fff001fef79 = v2560;
    *(uint8_t*)0x7fff001fef77 = v2535;
    *(uint8_t*)0x7fff001fef76 = v2536;
    *(uint8_t*)0x7fff001fef75 = v2537;
    *(uint8_t*)0x7fff001fef74 = v2538;
    *(uint8_t*)0x7fff001fef73 = v2539;
    *(uint8_t*)0x7fff001fef72 = v2540;
    *(uint8_t*)0x7fff001fef71 = v2541;
    *(uint128_t*)0x7fff001fef70 = v5580;
    *(uint8_t*)0x7fff001fef6f = v2543;
    *(uint8_t*)0x7fff001fef6e = v2544;
    *(uint8_t*)0x7fff001fef6d = v2545;
    *(uint8_t*)0x7fff001fef6c = v2546;
    *(uint8_t*)0x7fff001fef6b = v2547;
    *(uint8_t*)0x7fff001fef6a = v2548;
    *(uint8_t*)0x7fff001fef69 = v2549;
    *(uint8_t*)0x7fff001fef67 = v2524;
    *(uint8_t*)0x7fff001fef66 = v2525;
    *(uint8_t*)0x7fff001fef65 = v2526;
    *(uint8_t*)0x7fff001fef64 = v2527;
    *(uint8_t*)0x7fff001fef63 = v2528;
    *(uint8_t*)0x7fff001fef62 = v2529;
    *(uint8_t*)0x7fff001fef61 = v2530;
    *(uint128_t*)0x7fff001fef60 = v5541;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;
    *(uint8_t*)0x7fff001fef3f = v2475;
    *(uint8_t*)0x7fff001fef3e = v2476;
    *(uint8_t*)0x7fff001fef3d = v2477;
    *(uint8_t*)0x7fff001fef3c = v2478;
    *(uint8_t*)0x7fff001fef3b = v2479;
    *(uint8_t*)0x7fff001fef3a = v2480;
    *(uint8_t*)0x7fff001fef39 = v2481;
    *(uint8_t*)0x7fff001fef37 = v2464;
    *(uint8_t*)0x7fff001fef36 = v2465;
    *(uint8_t*)0x7fff001fef35 = v2466;
    *(uint8_t*)0x7fff001fef34 = v2467;
    *(uint8_t*)0x7fff001fef33 = v2468;
    *(uint8_t*)0x7fff001fef32 = v2469;
    *(uint8_t*)0x7fff001fef31 = v2470;
    *(uint128_t*)0x7fff001fef30 = v5426;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = v2415;
    *(uint8_t*)0x7fff001fef0e = v2416;
    *(uint8_t*)0x7fff001fef0d = v2417;
    *(uint8_t*)0x7fff001fef0c = v2418;
    *(uint8_t*)0x7fff001fef0b = v2419;
    *(uint8_t*)0x7fff001fef0a = v2420;
    *(uint8_t*)0x7fff001fef09 = v2421;
    *(uint8_t*)0x7fff001fef07 = v2401;
    *(uint8_t*)0x7fff001fef06 = v2402;
    *(uint8_t*)0x7fff001fef05 = v2403;
    *(uint8_t*)0x7fff001fef04 = v2404;
    *(uint8_t*)0x7fff001fef03 = v2405;
    *(uint8_t*)0x7fff001fef02 = v2406;
    *(uint8_t*)0x7fff001fef01 = v2407;
    *(uint128_t*)0x7fff001fef00 = v5311;
    *(uint8_t*)0x7fff001feeff = v2376;
    *(uint8_t*)0x7fff001feefe = v2377;
    *(uint8_t*)0x7fff001feefd = v2378;
    *(uint8_t*)0x7fff001feefc = v2379;
    *(uint8_t*)0x7fff001feefb = v2380;
    *(uint8_t*)0x7fff001feefa = v2381;
    *(uint8_t*)0x7fff001feef9 = v2382;
    *(uint8_t*)0x7fff001feef7 = v2357;
    *(uint8_t*)0x7fff001feef6 = v2358;
    *(uint8_t*)0x7fff001feef5 = v2359;
    *(uint8_t*)0x7fff001feef4 = v2360;
    *(uint8_t*)0x7fff001feef3 = v2361;
    *(uint8_t*)0x7fff001feef2 = v2362;
    *(uint8_t*)0x7fff001feef1 = v2363;
    *(uint128_t*)0x7fff001feef0 = v5272;
    *(uint8_t*)0x7fff001feeef = v2365;
    *(uint8_t*)0x7fff001feeee = v2366;
    *(uint8_t*)0x7fff001feeed = v2367;
    *(uint8_t*)0x7fff001feeec = v2368;
    *(uint8_t*)0x7fff001feeeb = v2369;
    *(uint8_t*)0x7fff001feeea = v2370;
    *(uint8_t*)0x7fff001feee9 = v2371;
    *(uint8_t*)0x7fff001feee7 = v2346;
    *(uint8_t*)0x7fff001feee6 = v2347;
    *(uint8_t*)0x7fff001feee5 = v2348;
    *(uint8_t*)0x7fff001feee4 = v2349;
    *(uint8_t*)0x7fff001feee3 = v2350;
    *(uint8_t*)0x7fff001feee2 = v2351;
    *(uint8_t*)0x7fff001feee1 = v2352;
    *(uint128_t*)0x7fff001feee0 = v5233;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t787;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feecf = v5160;
    *(uint8_t*)0x7fff001feece = v5161;
    *(uint8_t*)0x7fff001feecd = v5162;
    *(uint8_t*)0x7fff001feecc = v5163;
    *(uint8_t*)0x7fff001feecb = v5164;
    *(uint8_t*)0x7fff001feeca = v5165;
    *(uint8_t*)0x7fff001feec9 = v5166;
    *(uint8_t*)0x7fff001feec7 = v7741;
    *(uint8_t*)0x7fff001feec6 = v7742;
    *(uint8_t*)0x7fff001feec5 = v7743;
    *(uint8_t*)0x7fff001feec4 = v7744;
    *(uint8_t*)0x7fff001feec3 = v7745;
    *(uint8_t*)0x7fff001feec2 = v7746;
    *(uint8_t*)0x7fff001feec1 = v7747;
    *(uint128_t*)0x7fff001feec0 = v8525;
    *(uint8_t*)0x7fff001feebf = v2294;
    *(uint8_t*)0x7fff001feebe = v2295;
    *(uint8_t*)0x7fff001feebd = v2296;
    *(uint8_t*)0x7fff001feebc = v2297;
    *(uint8_t*)0x7fff001feebb = v2298;
    *(uint8_t*)0x7fff001feeba = v2299;
    *(uint8_t*)0x7fff001feeb9 = v2300;
    *(uint8_t*)0x7fff001feeb7 = v2275;
    *(uint8_t*)0x7fff001feeb6 = v2276;
    *(uint8_t*)0x7fff001feeb5 = v2277;
    *(uint8_t*)0x7fff001feeb4 = v2278;
    *(uint8_t*)0x7fff001feeb3 = v2279;
    *(uint8_t*)0x7fff001feeb2 = v2280;
    *(uint8_t*)0x7fff001feeb1 = v2281;
    *(uint128_t*)0x7fff001feeb0 = v5117;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint128_t*)0x7fff001fee90 = 0x17fffb669;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = v2165;
    *(uint8_t*)0x7fff001fee7e = v2166;
    *(uint8_t*)0x7fff001fee7d = v2167;
    *(uint8_t*)0x7fff001fee7c = v2168;
    *(uint8_t*)0x7fff001fee7b = v2169;
    *(uint8_t*)0x7fff001fee7a = v2170;
    *(uint8_t*)0x7fff001fee79 = v2171;
    *(uint8_t*)0x7fff001fee77 = v2146;
    *(uint8_t*)0x7fff001fee76 = v2147;
    *(uint8_t*)0x7fff001fee75 = v2148;
    *(uint8_t*)0x7fff001fee74 = v2149;
    *(uint8_t*)0x7fff001fee73 = v2150;
    *(uint8_t*)0x7fff001fee72 = v2151;
    *(uint8_t*)0x7fff001fee71 = v2152;
    *(uint128_t*)0x7fff001fee70 = v4964;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x2;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t788;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee4f = v4853;
    *(uint8_t*)0x7fff001fee4e = v4854;
    *(uint8_t*)0x7fff001fee4d = v4855;
    *(uint8_t*)0x7fff001fee4c = v4856;
    *(uint8_t*)0x7fff001fee4b = v4857;
    *(uint8_t*)0x7fff001fee4a = v4858;
    *(uint8_t*)0x7fff001fee49 = v4859;
    *(uint8_t*)0x7fff001fee47 = v7730;
    *(uint8_t*)0x7fff001fee46 = v7731;
    *(uint8_t*)0x7fff001fee45 = v7732;
    *(uint8_t*)0x7fff001fee44 = v7733;
    *(uint8_t*)0x7fff001fee43 = v7734;
    *(uint8_t*)0x7fff001fee42 = v7735;
    *(uint8_t*)0x7fff001fee41 = v7736;
    *(uint128_t*)0x7fff001fee40 = v8766;

    // 0x1816cde6a: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t789;
    *(uint8_t*)0x7fff001fee46 = t790;
    *(uint8_t*)0x7fff001fee45 = t791;
    *(uint8_t*)0x7fff001fee44 = t792;
    *(uint8_t*)0x7fff001fee43 = t793;
    *(uint8_t*)0x7fff001fee42 = t794;
    *(uint8_t*)0x7fff001fee41 = t795;
    *(uint64_t*)0x7fff001fee40 = v8821;

    // 0x1816cde7b: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t796;
    *(uint8_t*)0x7fff001fefde = t797;
    *(uint8_t*)0x7fff001fefdd = t798;
    *(uint8_t*)0x7fff001fefdc = t799;
    *(uint8_t*)0x7fff001fefdb = t800;
    *(uint8_t*)0x7fff001fefda = t801;
    *(uint8_t*)0x7fff001fefd9 = t802;
    *(uint64_t*)0x7fff001fefd8 = v8842;

    // 0x180ff790a: push rbp
    *(uint8_t*)0x7fff001fee37 = t803;
    *(uint8_t*)0x7fff001fee36 = t804;
    *(uint8_t*)0x7fff001fee35 = t805;
    *(uint8_t*)0x7fff001fee34 = t806;
    *(uint8_t*)0x7fff001fee33 = t807;
    *(uint8_t*)0x7fff001fee32 = t808;
    *(uint8_t*)0x7fff001fee31 = t809;
    *(uint64_t*)0x7fff001fee30 = v7983;

    // 0x180ff7931: cmp rdx, rax
    *(bytes<0>*)<sym> = t810;

    // 0x180ff7944: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t811;
    *(uint8_t*)0x7fff001fee2e = t812;
    *(uint8_t*)0x7fff001fee2d = t813;
    *(uint8_t*)0x7fff001fee2c = t814;
    *(uint8_t*)0x7fff001fee2b = t815;
    *(uint8_t*)0x7fff001fee2a = t816;
    *(uint8_t*)0x7fff001fee29 = t817;
    *(uint64_t*)0x7fff001fee28 = v8907;

    // 0x180ff7a31: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t818;
    *(uint8_t*)0x7fff001fedee = t819;
    *(uint8_t*)0x7fff001feded = t820;
    *(uint8_t*)0x7fff001fedec = t821;
    *(uint8_t*)0x7fff001fedeb = t822;
    *(uint8_t*)0x7fff001fedea = t823;
    *(uint8_t*)0x7fff001fede9 = t824;
    *(uint64_t*)0x7fff001fede8 = v9031;

    // 0x180ff7a5a: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t825;
    *(uint8_t*)0x7fff001fedfe = t826;
    *(uint8_t*)0x7fff001fedfd = t827;
    *(uint8_t*)0x7fff001fedfc = t828;
    *(uint8_t*)0x7fff001fedfb = t829;
    *(uint8_t*)0x7fff001fedfa = t830;
    *(uint8_t*)0x7fff001fedf9 = t831;
    *(uint64_t*)0x7fff001fedf8 = v8966;

    // 0x180ff7abf: cmp r14, rcx
    *(bytes<0>*)<sym> = t832;

    // 0x180ff7ac6: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x7f;
    *(uint8_t*)0x7fff001fedf2 = 0xff;
    *(uint8_t*)0x7fff001fedf1 = 0xb6;
    *(uint64_t*)0x7fff001fedf0 = v9375;

    // 0x180ff7ad2: and r12d, r9d
    *(bytes<0>*)<sym> = t833;

    // 0x180ff7ae7: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9406;

    // 0x180ff7af3: mov qword ptr [rdx + r11], rsi
    *(uint8_t*)0x7fff001fede7 = t834;
    *(uint8_t*)0x7fff001fede6 = t835;
    *(uint8_t*)0x7fff001fede5 = t836;
    *(uint8_t*)0x7fff001fede4 = t837;
    *(uint8_t*)0x7fff001fede3 = t838;
    *(uint8_t*)0x7fff001fede2 = t839;
    *(uint8_t*)0x7fff001fede1 = t840;
    *(uint64_t*)0x7fff001fede0 = v8979;

    // 0x180ff7b21: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8926;

    // 0x180ff7b29: mov qword ptr [rsi + r11], rax
    *(uint8_t*)0x7fff001fede7 = t841;
    *(uint8_t*)0x7fff001fede6 = t842;
    *(uint8_t*)0x7fff001fede5 = t843;
    *(uint8_t*)0x7fff001fede4 = t844;
    *(uint8_t*)0x7fff001fede3 = t845;
    *(uint8_t*)0x7fff001fede2 = t846;
    *(uint8_t*)0x7fff001fede1 = t847;
    *(uint64_t*)0x7fff001fede0 = v9239;

    // 0x180ff7b30: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t848;
    *(uint8_t*)0x7fff001fee0e = t849;
    *(uint8_t*)0x7fff001fee0d = t850;
    *(uint8_t*)0x7fff001fee0c = t851;
    *(uint8_t*)0x7fff001fee0b = t852;
    *(uint8_t*)0x7fff001fee0a = t853;
    *(uint8_t*)0x7fff001fee09 = t854;
    *(uint64_t*)0x7fff001fee08 = v9501;

    // 0x180ff7b3a: lea esi, [rcx + r8]
    *(bytes<0>*)<sym> = t855;

    // 0x180ff7b3e: and esi, 0x3fffffff
    *(bytes<0>*)<sym> = t856;

    // 0x180ff7b4d: cmp esi, r8d
    *(bytes<0>*)<sym> = t857;

    // 0x180ff7b54: add r9d, edi
    *(bytes<0>*)<sym> = t858;

    // 0x180ff7b65: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t859;

    // 0x180ff7b83: movzx esi, dil
    *(bytes<0>*)<sym> = t860;
    *(bytes<0>*)<sym> = t861;

    // 0x180ff7bbf: cmp r14, rdi
    *(bytes<0>*)<sym> = t862;

    // 0x180ff7bc2: mov eax, dword ptr [rcx + r11]
    *(bytes<0>*)<sym> = t863;

    // 0x180ff7bc6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t864;
    *(uint8_t*)0x7fff001fee06 = t865;
    *(uint8_t*)0x7fff001fee05 = t866;
    *(uint8_t*)0x7fff001fee04 = t867;
    *(uint8_t*)0x7fff001fee03 = t845;
    *(uint8_t*)0x7fff001fee02 = t846;
    *(uint8_t*)0x7fff001fee01 = t847;
    *(uint64_t*)0x7fff001fee00 = v9694;

    // 0x180ff7bf7: mov qword ptr [rdx + r11], rsi
    *(uint8_t*)0x7fff001fede7 = t868;
    *(uint8_t*)0x7fff001fede6 = t869;
    *(uint8_t*)0x7fff001fede5 = t870;
    *(uint8_t*)0x7fff001fede4 = t871;
    *(uint8_t*)0x7fff001fede3 = t872;
    *(uint8_t*)0x7fff001fede2 = t873;
    *(uint8_t*)0x7fff001fede1 = t874;
    *(uint64_t*)0x7fff001fede0 = v9664;

    // 0x180ff7c80: mov esi, ebx
    *(bytes<0>*)<sym> = t875;

    // 0x180ff7c82: and esi, r8d
    *(bytes<0>*)<sym> = t876;

    // 0x180ff7c85: movzx esi, sil
    *(bytes<0>*)<sym> = t877;
    *(bytes<0>*)<sym> = t878;

    // 0x180ff7c89: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t879;
    *(uint8_t*)0x7fff001fee16 = t880;
    *(uint8_t*)0x7fff001fee15 = t881;
    *(uint8_t*)0x7fff001fee14 = t882;
    *(uint8_t*)0x7fff001fee13 = t883;
    *(uint8_t*)0x7fff001fee12 = t884;
    *(uint8_t*)0x7fff001fee11 = t885;
    *(uint64_t*)0x7fff001fee10 = v9924;

    // 0x180ff7ced: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf860ea8a1935fe78;

    // 0x180ff7dfa: mov ebx, r11d
    *(bytes<0>*)<sym> = t886;

    // 0x180ff7e00: movzx r8d, bl
    *(bytes<0>*)<sym> = t887;
    *(bytes<0>*)<sym> = t888;

    // 0x180ff7e4c: cmp r14, rcx
    *(bytes<0>*)<sym> = t889;

    // 0x180ff7e53: movzx ecx, bl
    *(bytes<0>*)<sym> = t890;
    *(bytes<0>*)<sym> = t891;

    // 0x180ff7e56: and esi, ecx
    *(bytes<0>*)<sym> = t892;

    // 0x180ff7ef3: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = t893;
    *(uint8_t*)0x7fff001fee46 = t894;
    *(uint8_t*)0x7fff001fee45 = t895;
    *(uint8_t*)0x7fff001fee44 = t896;
    *(uint8_t*)0x7fff001fee43 = t897;
    *(uint8_t*)0x7fff001fee42 = t898;
    *(uint8_t*)0x7fff001fee41 = t899;
    *(uint64_t*)0x7fff001fee40 = v10605;

    // 0x180ff7ef7: mov qword ptr [r13 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t900;
    *(uint8_t*)0x7fff001feec6 = t901;
    *(uint8_t*)0x7fff001feec5 = t902;
    *(uint8_t*)0x7fff001feec4 = t903;
    *(uint8_t*)0x7fff001feec3 = t904;
    *(uint8_t*)0x7fff001feec2 = t905;
    *(uint8_t*)0x7fff001feec1 = t906;
    *(uint64_t*)0x7fff001feec0 = v10672;

    // 0x180ff7f10: mov qword ptr [r13 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t907;
    *(uint8_t*)0x7fff001fefb6 = t908;
    *(uint8_t*)0x7fff001fefb5 = t909;
    *(uint8_t*)0x7fff001fefb4 = t910;
    *(uint8_t*)0x7fff001fefb3 = t911;
    *(uint8_t*)0x7fff001fefb2 = t912;
    *(uint8_t*)0x7fff001fefb1 = t913;
    *(uint64_t*)0x7fff001fefb0 = v10718;

    // 0x180ff7f59: mov qword ptr [r13 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t914;
    *(uint8_t*)0x7fff001fefde = t915;
    *(uint8_t*)0x7fff001fefdd = t916;
    *(uint8_t*)0x7fff001fefdc = t917;
    *(uint8_t*)0x7fff001fefdb = t918;
    *(uint8_t*)0x7fff001fefda = t919;
    *(uint8_t*)0x7fff001fefd9 = t920;
    *(uint64_t*)0x7fff001fefd8 = v10789;

    // 0x180ff7f7d: mov qword ptr [r13 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t921;
    *(uint8_t*)0x7fff001fefe6 = t922;
    *(uint8_t*)0x7fff001fefe5 = t923;
    *(uint8_t*)0x7fff001fefe4 = t924;
    *(uint8_t*)0x7fff001fefe3 = t925;
    *(uint8_t*)0x7fff001fefe2 = t926;
    *(uint8_t*)0x7fff001fefe1 = t927;
    *(uint64_t*)0x7fff001fefe0 = v10838;

    // 0x1803d988c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x98;
    *(uint64_t*)0x7fff001fee38 = 0x1803d9891;
```
