# Devirtualized pseudocode — chain bdll_1803e9498

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e9498` |
| seed | `0xfbc3575205c73225` |
| insns_emulated | `4000` |
| expected_insns | `2360` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc529e6f2868ded4e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2169 |
| raw mem_writes | 5341 |
| stmts after lifting | 4492 |
| constant-only writes before fold | 2544 |
| constant-only writes after fold  | 2544 |
| byte-stores coalesced | 221 |
| stmts killed by DCE | 1789 |
| CSE duplicate RHS avoided | 97 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.20 |

## Final register state (meta.final_regs)

```
   rax = 0xb41c880b0f0613ec
   rcx = 0x7fff001fefd0
   rdx = 0x532fa96dbad87c5c
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xc529e6f2868ded50
```

## CSE common sub-expressions

```
    t1 = (v3203 * v3048)
    t2 = (v3211 * v2996)
    t3 = zext<?>(v3217)
    t4 = zext<?>(v3220)
    t5 = zext<?>(v3228)
    t6 = zext<?>(v3237)
    t7 = zext<?>(v3242)
    t8 = (v3262 >> 0x18)
    t9 = (v3271 >> 0x18)
   t10 = zext<?>(v3280)
   t11 = (v3100 ^ v3074)
   t12 = zext<?>(v3338)
   t13 = zext<?>(v3341)
   t14 = zext<?>(v3349)
   t15 = zext<?>(v3357)
   t16 = (v3367 >> 0x19)
   t17 = (v3376 >> 0x19)
   t18 = zext<?>(v3385)
   t19 = zext<?>(v3388)
   t20 = concat(0x0, (((~(v3416) & ~(v3420)) == 1) ? 0x1 : 0x0))
   t21 = concat(0x0, (((~(v3433) & ~(v3437)) == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v3452)
   t23 = zext<?>(v3463)
   t24 = zext<?>(v3472)
   t25 = (v3481 << 0x19)
   t26 = (v3358 | v3494)
   t27 = (v3205 >> 0x31)
   t28 = (v3213 >> 0x31)
   t29 = zext<?>(v3526)
   t30 = zext<?>(v3536)
   t31 = zext<?>(v3544)
   t32 = (v3517 >> 0x32)
   t33 = (v3508 >> 0x32)
   t34 = concat(0x0, (((~(v3575) & ~(v3579)) == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v3583)
   t36 = concat(0x0, ((v3604 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3608)
   t38 = zext<?>(v3616)
   t39 = concat(0x0, (((~(v3633) & ~(v3637)) == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v3641)
   t41 = zext<?>(v3650)
   t42 = concat(0x0, ((v3671 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v3675)
   t44 = zext<?>(v3683)
   t45 = zext<?>(v3691)
   t46 = zext<?>(v3700)
   t47 = zext<?>(v3709)
   t48 = zext<?>(v3718)
   t49 = (v3719 << 0x32)
   t50 = (v3747 & v3745)
   t51 = (v3749 | v3738)
   t52 = (v5093 ^ v5089)
   t53 = (v5095 * v5089)
   t54 = (v5106 >> 0x3c)
   t55 = (v5115 >> 0x20)
   t56 = (v5117 >> (zext<64>(extract<7:0>(v5108)) & 0x3f))
   t57 = (v5124 ^ v5102)
   t58 = (v5140 ^ v5138)
   t59 = (v5142 * v5138)
   t60 = (v5153 >> 0x3c)
   t61 = (v5162 >> 0x20)
   t62 = (v5164 >> (zext<64>(extract<7:0>(v5155)) & 0x3f))
   t63 = (v5131 * v5089)
   t64 = (v5171 ^ v5149)
   t65 = (v5182 * v5138)
   t66 = (v5189 ^ v5178)
   t67 = (v5202 ^ v5200)
   t68 = (v5204 * v5200)
   t69 = (v5215 >> 0x3c)
   t70 = (v5224 >> 0x20)
   t71 = (v5226 >> (zext<64>(extract<7:0>(v5217)) & 0x3f))
   t72 = (v5240 ^ v5193)
   t73 = (v5233 ^ v5211)
   t74 = (v5249 * v5200)
   t75 = (v5256 ^ v5178)
   t76 = (v5267 ^ v5260)
   t77 = (v5269 | v5242)
   t78 = (v5285 ^ v5283)
   t79 = (v5287 * v5283)
   t80 = (v5298 >> 0x3c)
   t81 = (v5307 >> 0x20)
   t82 = (v5309 >> (zext<64>(extract<7:0>(v5300)) & 0x3f))
   t83 = (v5316 ^ v5294)
   t84 = (v5323 * v5283)
   t85 = (v5330 ^ v5178)
   t86 = (v5341 ^ v5334)
   t87 = (v5343 | v5276)
   t88 = concat(0x0, ((v5532 == 1) ? 0x1 : 0x0))
   t89 = (v5538 ^ v5536)
   t90 = (v5540 * v5536)
   t91 = (v5551 >> 0x3c)
   t92 = (v5560 >> 0x20)
   t93 = (v5562 >> (zext<64>(extract<7:0>(v5553)) & 0x3f))
   t94 = (v5569 ^ v5547)
   t95 = (v5576 * v5536)
   t96 = (v5583 ^ v5178)
   t97 = (v5609 & v5605)
   t98 = (v5633 >> 0x16)
   t99 = (v5635 & v5605)
  t100 = (v5800 + v5587)
  t101 = (v5886 >> 0x2c)
  t102 = concat(extract<63:8>(v5888), 0x0)
  t103 = zext<?>(v6694)
  t104 = concat(0x0, (((~(v6722) & ~(v6726)) == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v6732)
  t106 = (v7158 << 0x19)
  t107 = (v7175 | v7168)
  t108 = zext<?>(v7201)
  t109 = concat(0x0, ((v7228 == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v7232)
  t111 = concat(0x0, (((~(v7249) & ~(v7253)) == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v7257)
  t113 = zext<?>(v7312)
  t114 = (v7177 & v7329)
  t115 = (v7321 << 0x32)
  t116 = (v7331 | v7338)
  t117 = (v7354 ^ v7352)
  t118 = (v7356 * v7352)
  t119 = (v7367 >> 0x3c)
  t120 = (v7376 >> 0x20)
  t121 = (v7378 >> (zext<64>(extract<7:0>(v7369)) & 0x3f))
  t122 = (v7385 ^ v7363)
  t123 = (v7401 ^ v7399)
  t124 = (v7403 * v7399)
  t125 = (v7414 >> 0x3c)
  t126 = (v7423 >> 0x20)
  t127 = (v7425 >> (zext<64>(extract<7:0>(v7416)) & 0x3f))
  t128 = (v7392 * v7352)
  t129 = (v7432 ^ v7410)
  t130 = (v7443 * v7399)
  t131 = (v7450 ^ v7439)
  t132 = (v7468 + v7476)
  t133 = (v7493 ^ v7491)
  t134 = (v7495 * v7491)
  t135 = (v7506 >> 0x3c)
  t136 = (v7515 >> 0x20)
  t137 = (v7517 >> (zext<64>(extract<7:0>(v7508)) & 0x3f))
  t138 = (v7524 ^ v7502)
  t139 = (v7542 * v7491)
  t140 = (v7549 ^ v7439)
  t141 = concat(0x0, ((v7568 == 1) ? 0x1 : 0x0))
  t142 = (v7574 ^ v7572)
  t143 = (v7576 * v7572)
  t144 = (v7587 >> 0x3c)
  t145 = (v7596 >> 0x20)
  t146 = (v7598 >> (zext<64>(extract<7:0>(v7589)) & 0x3f))
  t147 = (v7605 ^ v7583)
  t148 = (v7612 * v7572)
  t149 = (v7619 ^ v7439)
  t150 = concat(0x4, ((v7645 == 1) ? 0x1 : 0x0))
  t151 = (v7651 ^ v7649)
  t152 = (v7653 * v7649)
  t153 = (v7664 >> 0x3c)
  t154 = (v7673 >> 0x20)
  t155 = (v7675 >> (zext<64>(extract<7:0>(v7666)) & 0x3f))
  t156 = (v7682 ^ v7660)
  t157 = (v7689 * v7649)
  t158 = (v7696 ^ v7439)
  t159 = concat(0x0, ((v7722 == 1) ? 0x1 : 0x0))
  t160 = (v7983 + v7964)
  t161 = (v8004 ^ v8002)
  t162 = (v8006 * v8002)
  t163 = (v8017 >> 0x3c)
  t164 = (v8026 >> 0x20)
  t165 = (v8028 >> (zext<64>(extract<7:0>(v8019)) & 0x3f))
  t166 = zext<?>(v8064)
  t167 = zext<?>(v8072)
  t168 = (v8079 ^ v8077)
  t169 = (v8081 * v8077)
  t170 = (v8092 >> 0x3c)
  t171 = (v8088 >> 0x20)
  t172 = (v8103 >> (zext<64>(extract<7:0>(v8096)) & 0x3f))
  t173 = zext<?>(v8117)
  t174 = zext<?>(v8125)
  t175 = zext<?>(v8130)
  t176 = concat(extract<63:8>(v8138), (extract<7:0>(v8130) ^ 0xc4))
  t177 = concat(extract<63:8>(v8138), ((extract<7:0>(v8130) ^ 0xc4) + 0x26))
  t178 = zext<?>(v8157)
  t179 = concat(0x0, ((extract<7:0>(v8130) ^ 0xc4) + 0x26))
  t180 = concat(extract<63:8>(v8158), 0x0)
  t181 = zext<?>(v8177)
  t182 = concat(extract<63:8>(v8178), (((extract<7:0>(v8130) ^ 0xc4) + 0x26) & 0x7))
  t183 = concat(extract<63:8>(v8167), (((extract<7:0>(v8130) ^ 0xc4) + 0x26) & 0x7))
  t184 = concat(extract<63:8>(v8138), (((extract<7:0>(v8130) ^ 0xc4) + 0x26) >> 0x3))
  t185 = zext<?>(v8201)
  t186 = concat(extract<63:8>(v8202), ((((extract<7:0>(v8130) ^ 0xc4) + 0x26) >> 0x3) & 0x7))
  t187 = zext<?>(v8213)
  t188 = concat(extract<63:8>(v8178), 0x0)
  t189 = concat(extract<63:8>(v8167), (((~(v8242) & ~(v8246)) == 1) ? 0x1 : 0x0))
  t190 = concat(extract<63:8>(v8214), (((extract<7:0>(v8130) ^ 0xc4) + 0x26) >> 0x3))
  t191 = zext<?>(v8258)
  t192 = concat(extract<63:8>(v8214), 0x0)
  t193 = concat(extract<63:8>(v8214), -((((~(v8242) & ~(v8246)) == 1) ? 0x1 : 0x0)))
  t194 = zext<?>(v8277)
  t195 = concat(extract<63:8>(v8214), (-((((~(v8242) & ~(v8246)) == 1) ? 0x1 : 0x0)) << 0x3))
  t196 = concat(extract<63:8>(v8259), ((((extract<7:0>(v8130) ^ 0xc4) + 0x26) >> 0x3) & 0x7))
  t197 = concat(extract<63:8>(v8278), (-((((~(v8242) & ~(v8246)) == 1) ? 0x1 : 0x0)) & 0x7))
  t198 = concat(extract<63:8>(v8202), 0x1)
  t199 = concat(extract<63:8>(v8202), 0x0)
  t200 = concat(extract<63:8>(v8158), (((~(v8344) & ~(v8348)) == 1) ? 0x1 : 0x0))
  t201 = concat(extract<63:8>(v8138), ((((extract<7:0>(v8130) ^ 0xc4) + 0x26) >> 0x3) + (((~(v8242) & ~(v8246)) == 1) ? 0x1 : 0x0)))
  t202 = concat(extract<63:8>(v8138), -(((((extract<7:0>(v8130) ^ 0xc4) + 0x26) >> 0x3) + (((~(v8242) & ~(v8246)) == 1) ? 0x1 : 0x0))))
  t203 = concat(extract<63:8>(v8138), ((v8373 == 1) ? 0x1 : 0x0))
  t204 = concat(extract<63:8>(v8138), (((v8373 == 1) ? 0x1 : 0x0) & (((~(v8242) & ~(v8246)) == 1) ? 0x1 : 0x0)))
  t205 = concat(extract<63:8>(v8138), ((((v8373 == 1) ? 0x1 : 0x0) & (((~(v8242) & ~(v8246)) == 1) ? 0x1 : 0x0)) | (((~(v8344) & ~(v8348)) == 1) ? 0x1 : 0x0)))
  t206 = concat(extract<63:8>(v8202), -(((((v8373 == 1) ? 0x1 : 0x0) & (((~(v8242) & ~(v8246)) == 1) ? 0x1 : 0x0)) | (((~(v8344) & ~(v8348)) == 1) ? 0x1 : 0x0))))
  t207 = concat(extract<63:8>(v8202), (-(((((v8373 == 1) ? 0x1 : 0x0) & (((~(v8242) & ~(v8246)) == 1) ? 0x1 : 0x0)) | (((~(v8344) & ~(v8348)) == 1) ? 0x1 : 0x0))) << 0x6))
  t208 = concat(extract<63:8>(v8214), ((-((((~(v8242) & ~(v8246)) == 1) ? 0x1 : 0x0)) << 0x3) & 0x3f))
  t209 = concat(extract<63:8>(v8214), (((-((((~(v8242) & ~(v8246)) == 1) ? 0x1 : 0x0)) << 0x3) & 0x3f) | (-(((((v8373 == 1) ? 0x1 : 0x0) & (((~(v8242) & ~(v8246)) == 1) ? 0x1 : 0x0)) | (((~(v8344) & ~(v8348)) == 1) ? 0x1 : 0x0))) << 0x6)))
  t210 = concat(extract<63:8>(v8131), (extract<7:0>(v8130) ^ 0xd5))
  t211 = concat(extract<63:8>(v8131), ((extract<7:0>(v8130) ^ 0xd5) + 0x18))
  t212 = zext<?>(v8437)
  t213 = zext<?>(v8447)
  t214 = (v9036 - v9038)
  t215 = (v9038 + v7932)
  t216 = (v9079 + v9071)
  t217 = (v9266 - v9259)
  t218 = (v9268 + v9276)
  t219 = (v9259 + v9286)
  t220 = (v9294 - v9290)
  t221 = (v9304 + v9296)
  t222 = (v9324 - v9259)
  t223 = (v9340 - v9292)
  t224 = (v9332 - v9292)
  t225 = (v9370 + v9276)
  t226 = (v9402 + v9394)
  t227 = (v9437 - v9435)
  t228 = (v9451 * v9435)
  t229 = (v9457 - v9435)
  t230 = (v9572 * v9574)
  t231 = (v9623 - v9625)
  t232 = concat(extract<63:8>(v10097), 0x0)
  t233 = (v10254 + v10246)
  t234 = (v10718 + v10769)
  t235 = (v10779 - v10771)
  t236 = (v10789 + v10781)
  t237 = zext<?>(v10865)
  t238 = (v10918 + v11034)
  t239 = (v10920 ^ v10826)
  t240 = (v10922 + v11034)
  t241 = (v10769 - v11450)
  t242 = (v11678 + v11671)
  t243 = (v11694 + v11686)
  t244 = (v12006 ^ v12002)
  t245 = (v12008 * v12002)
  t246 = (v12019 >> 0x3c)
  t247 = (v12028 >> 0x20)
  t248 = (v12030 >> (zext<64>(extract<7:0>(v12021)) & 0x3f))
  t249 = (v12037 ^ v12015)
  t250 = (v12054 * v12002)
  t251 = (v12067 ^ v12065)
  t252 = (v12071 * v12065)
  t253 = (v12082 >> 0x3c)
  t254 = (v12091 >> 0x20)
  t255 = (v12093 >> (zext<64>(extract<7:0>(v12084)) & 0x3f))
  t256 = (v12100 ^ v12078)
  t257 = (v12107 * v12065)
  t258 = (v12061 ^ v12114)
  t259 = concat(extract<63:8>(v12004), ((v12156 == 1) ? 0x1 : 0x0))
  t260 = (v12166 ^ v12164)
  t261 = (v12168 * v12164)
  t262 = (v12179 >> 0x3c)
  t263 = (v12188 >> 0x20)
  t264 = (v12190 >> (zext<64>(extract<7:0>(v12181)) & 0x3f))
  t265 = (v12197 ^ v12175)
  t266 = (v12204 * v12164)
  t267 = (v12211 ^ v12114)
  t268 = concat(0x0, ((v12237 == 1) ? 0x1 : 0x0))
  t269 = zext<?>(v12241)
  t270 = (v12253 ^ v12251)
  t271 = (v12255 * v12251)
  t272 = (v12266 >> 0x3c)
  t273 = (v12275 >> 0x20)
  t274 = (v12277 >> (zext<64>(extract<7:0>(v12268)) & 0x3f))
  t275 = (v12284 ^ v12262)
  t276 = (v12291 * v12251)
  t277 = concat(extract<63:8>(v12242), (((v12237 == 1) ? 0x1 : 0x0) & ((v12156 == 1) ? 0x1 : 0x0)))
  t278 = (v12298 ^ v12114)
  t279 = concat(0x0, ((v12331 == 1) ? 0x1 : 0x0))
  t280 = zext<?>(v12335)
  t281 = (v12347 ^ v12345)
  t282 = (v12349 * v12345)
  t283 = (v12360 >> 0x3c)
  t284 = (v12369 >> 0x20)
  t285 = (v12371 >> (zext<64>(extract<7:0>(v12362)) & 0x3f))
  t286 = (v12378 ^ v12356)
  t287 = (v12385 * v12345)
  t288 = (v12392 ^ v12114)
  t289 = (v12411 + v12403)
  t290 = zext<?>(v12422)
  t291 = zext<?>(v12425)
  t292 = (v12413 * v12426)
  t293 = (v12584 - v12448)
  t294 = (v12905 - v12448)
  t295 = (v12976 + v12928)
  t296 = (v13432 - v12448)
  t297 = (v13466 + v13458)
  t298 = (v13906 - v12448)
  t299 = (v13955 + v13947)
  t300 = (v12448 + v10651)
  t301 = (v14018 - v14020)
  t302 = (v14070 | v11301)
  t303 = (v14072 | v11418)
  t304 = (v14079 | v11214)
  t305 = (v14022 * v14100)
  t306 = (v14107 + v14020)
  t307 = (v14121 + v14010)
  t308 = (v14123 + 0x604d)
  t309 = (v14175 + v14177)
  t310 = (v14179 - v14187)
  t311 = (v14216 - v14187)
  t312 = (v14226 * v14168)
  t313 = (v14177 + v14238)
  t314 = (v14240 - v14187)
  t315 = (v14256 - v14234)
  t316 = (v14276 + v14234)
  t317 = (v14328 ^ v14336)
  t318 = (v14347 - v14338)
  t319 = (v14362 + v14354)
  t320 = (v14384 - v14376)
  t321 = (v14386 * v14168)
  t322 = (v14398 - v14376)
  t323 = (v14376 + v14394)
  t324 = (v14400 - v14394)
  t325 = (v14456 * v14189)
  t326 = (v14463 + v14274)
  t327 = (v14486 - v14187)
  t328 = (v14488 * v14100)
  t329 = (v14496 + v14274)
  t330 = (v14521 * v14100)
  t331 = (v14529 + v14274)
  t332 = (v14238 - v14336)
  t333 = zext<?>(v14712)
  t334 = concat(extract<63:8>(v14713), (((v12331 == 1) ? 0x1 : 0x0) & ((v12156 == 1) ? 0x1 : 0x0)))
  t335 = zext<?>(v14723)
  t336 = zext<?>(v14726)
  t337 = zext<?>(v14729)
  t338 = (v14839 | v11418)
  t339 = (v14855 | v14846)
  t340 = (v15105 * v15098)
  t341 = (v15107 + v10677)
  t342 = (v15128 * v15098)
  t343 = (v14121 + v15130)
  t344 = (v15154 + v15146)
  t345 = (v15176 + v15168)
  t346 = (v15214 + v15206)
  t347 = (v15216 + v14125)
  t348 = (v15274 * v15396)
  t349 = (v15402 >> 0x20)
  t350 = (v15411 >> 0x3c)
  t351 = (v15404 >> (zext<64>(extract<7:0>(v15413)) & 0x3f))
  t352 = (v15420 ^ v15398)
  t353 = (v15427 * v15396)
  t354 = (v15434 ^ v15392)
  t355 = (v15445 * v15438)
  t356 = (v15451 ^ v15392)
  t357 = (v15453 ^ v15447)
  t358 = (v15467 * v15438)
  t359 = (v15473 - v15469)
  t360 = extract<63:56>(v2059)
  t361 = extract<55:48>(v2059)
  t362 = extract<47:40>(v2059)
  t363 = extract<39:32>(v2059)
  t364 = extract<31:24>(v2059)
  t365 = extract<23:16>(v2059)
  t366 = extract<15:8>(v2059)
  t367 = extract<63:56>(v2050)
  t368 = extract<55:48>(v2050)
  t369 = extract<47:40>(v2050)
  t370 = extract<39:32>(v2050)
  t371 = extract<31:24>(v2050)
  t372 = extract<23:16>(v2050)
  t373 = extract<15:8>(v2050)
  t374 = extract<63:56>(v2056)
  t375 = extract<55:48>(v2056)
  t376 = extract<47:40>(v2056)
  t377 = extract<39:32>(v2056)
  t378 = extract<31:24>(v2056)
  t379 = extract<23:16>(v2056)
  t380 = extract<15:8>(v2056)
  t381 = extract<63:56>(v2048)
  t382 = extract<55:48>(v2048)
  t383 = extract<47:40>(v2048)
  t384 = extract<39:32>(v2048)
  t385 = extract<31:24>(v2048)
  t386 = extract<23:16>(v2048)
  t387 = extract<15:8>(v2048)
  t388 = extract<63:56>(v2049)
  t389 = extract<55:48>(v2049)
  t390 = extract<47:40>(v2049)
  t391 = extract<39:32>(v2049)
  t392 = extract<31:24>(v2049)
  t393 = extract<23:16>(v2049)
  t394 = extract<15:8>(v2049)
  t395 = extract<63:56>(v2055)
  t396 = extract<55:48>(v2055)
  t397 = extract<47:40>(v2055)
  t398 = extract<39:32>(v2055)
  t399 = extract<31:24>(v2055)
  t400 = extract<23:16>(v2055)
  t401 = extract<15:8>(v2055)
  t402 = extract<63:56>(v2054)
  t403 = extract<55:48>(v2054)
  t404 = extract<47:40>(v2054)
  t405 = extract<39:32>(v2054)
  t406 = extract<31:24>(v2054)
  t407 = extract<23:16>(v2054)
  t408 = extract<15:8>(v2054)
  t409 = extract<63:56>(v2051)
  t410 = extract<55:48>(v2051)
  t411 = extract<47:40>(v2051)
  t412 = extract<39:32>(v2051)
  t413 = extract<31:24>(v2051)
  t414 = extract<23:16>(v2051)
  t415 = extract<15:8>(v2051)
  t416 = extract<63:56>(v2247)
  t417 = extract<55:48>(v2247)
  t418 = extract<47:40>(v2247)
  t419 = extract<39:32>(v2247)
  t420 = extract<31:24>(v2247)
  t421 = extract<23:16>(v2247)
  t422 = extract<15:8>(v2247)
  t423 = extract<63:56>(v2058)
  t424 = extract<55:48>(v2058)
  t425 = extract<47:40>(v2058)
  t426 = extract<39:32>(v2058)
  t427 = extract<31:24>(v2058)
  t428 = extract<23:16>(v2058)
  t429 = extract<15:8>(v2058)
  t430 = extract<63:56>(v2053)
  t431 = extract<55:48>(v2053)
  t432 = extract<47:40>(v2053)
  t433 = extract<39:32>(v2053)
  t434 = extract<31:24>(v2053)
  t435 = extract<23:16>(v2053)
  t436 = extract<15:8>(v2053)
  t437 = extract<63:56>(v2057)
  t438 = extract<55:48>(v2057)
  t439 = extract<47:40>(v2057)
  t440 = extract<39:32>(v2057)
  t441 = extract<31:24>(v2057)
  t442 = extract<23:16>(v2057)
  t443 = extract<15:8>(v2057)
  t444 = extract<63:56>(v2970)
  t445 = extract<55:48>(v2970)
  t446 = extract<47:40>(v2970)
  t447 = extract<39:32>(v2970)
  t448 = extract<31:24>(v2970)
  t449 = extract<23:16>(v2970)
  t450 = extract<15:8>(v2970)
  t451 = extract<63:56>(v2983)
  t452 = extract<55:48>(v2983)
  t453 = extract<47:40>(v2983)
  t454 = extract<39:32>(v2983)
  t455 = extract<31:24>(v2983)
  t456 = extract<23:16>(v2983)
  t457 = extract<15:8>(v2983)
  t458 = extract<63:56>(v2996)
  t459 = extract<55:48>(v2996)
  t460 = extract<47:40>(v2996)
  t461 = extract<39:32>(v2996)
  t462 = extract<31:24>(v2996)
  t463 = extract<23:16>(v2996)
  t464 = extract<15:8>(v2996)
  t465 = extract<63:56>(v3022)
  t466 = extract<55:48>(v3022)
  t467 = extract<47:40>(v3022)
  t468 = extract<39:32>(v3022)
  t469 = extract<31:24>(v3022)
  t470 = extract<23:16>(v3022)
  t471 = extract<15:8>(v3022)
  t472 = extract<63:56>(v3048)
  t473 = extract<55:48>(v3048)
  t474 = extract<47:40>(v3048)
  t475 = extract<39:32>(v3048)
  t476 = extract<31:24>(v3048)
  t477 = extract<23:16>(v3048)
  t478 = extract<15:8>(v3048)
  t479 = extract<63:56>(v3074)
  t480 = extract<55:48>(v3074)
  t481 = extract<47:40>(v3074)
  t482 = extract<39:32>(v3074)
  t483 = extract<31:24>(v3074)
  t484 = extract<23:16>(v3074)
  t485 = extract<15:8>(v3074)
  t486 = extract<63:56>(v3087)
  t487 = extract<55:48>(v3087)
  t488 = extract<47:40>(v3087)
  t489 = extract<39:32>(v3087)
  t490 = extract<31:24>(v3087)
  t491 = extract<23:16>(v3087)
  t492 = extract<15:8>(v3087)
  t493 = extract<31:0>(v3205)
  t494 = (v3217 & extract<31:0>(v3213))
  t495 = (v3220 + v3220)
  t496 = extract<31:0>((v3205 + v3213))
  t497 = (v3237 - v3228)
  t498 = extract<63:56>(v3243)
  t499 = extract<55:48>(v3243)
  t500 = extract<47:40>(v3243)
  t501 = extract<39:32>(v3243)
  t502 = extract<31:24>(v3242)
  t503 = extract<23:16>(v3242)
  t504 = extract<15:8>(v3242)
  t505 = (extract<31:0>(v3264) & extract<31:0>(v3273))
  t506 = extract<63:56>(v3288)
  t507 = extract<55:48>(v3288)
  t508 = extract<47:40>(v3288)
  t509 = extract<39:32>(v3288)
  t510 = extract<31:24>(v3288)
  t511 = extract<23:16>(v3288)
  t512 = extract<15:8>(v3288)
  t513 = extract<31:0>(v3213)
  t514 = (v3338 & 0x1ffffff)
  t515 = (v3237 & 0x1ffffff)
  t516 = (v3242 & 0x1ffffff)
  t517 = extract<31:0>((v3369 + v3378))
  t518 = (extract<31:0>(v3378) & 0x1ffffff)
  t519 = (v3341 - v3349)
  t520 = (v3357 - v3349)
  t521 = extract<63:56>(v3205)
  t522 = extract<55:48>(v3205)
  t523 = extract<47:40>(v3205)
  t524 = extract<39:32>(v3205)
  t525 = extract<31:24>(v3205)
  t526 = extract<23:16>(v3205)
  t527 = extract<15:8>(v3205)
  t528 = (v3385 + extract<31:0>(v3422))
  t529 = (v3452 - v3280)
  t530 = (v3463 - extract<31:0>(v3439))
  t531 = extract<63:56>(v3473)
  t532 = extract<55:48>(v3473)
  t533 = extract<47:40>(v3473)
  t534 = extract<39:32>(v3473)
  t535 = extract<31:24>(v3472)
  t536 = extract<23:16>(v3472)
  t537 = extract<15:8>(v3472)
  t538 = (extract<31:0>(v3510) & extract<31:0>(v3519))
  t539 = (v3452 & 0x1ffffff)
  t540 = (v3472 & 0x1ffffff)
  t541 = (v3388 - v3536)
  t542 = (extract<31:0>(v3369) + extract<31:0>(v3422))
  t543 = (v3583 & 0x1ffffff)
  t544 = (extract<31:0>(v3606) & extract<31:0>(v3422))
  t545 = (v3608 | extract<31:0>(v3581))
  t546 = (v3544 - v3536)
  t547 = (v3280 + extract<31:0>(v3439))
  t548 = -(v3641)
  t549 = (v3650 & 0x1ffffff)
  t550 = (extract<31:0>(v3673) & extract<31:0>(v3439))
  t551 = (v3675 | extract<31:0>(v3639))
  t552 = (v3683 + v3526)
  t553 = (extract<31:0>(v3559) + extract<31:0>(v3552))
  t554 = (v3700 + v3616)
  t555 = (v3709 - v3691)
  t556 = extract<63:56>(v3719)
  t557 = extract<55:48>(v3719)
  t558 = extract<47:40>(v3719)
  t559 = extract<39:32>(v3719)
  t560 = extract<31:24>(v3718)
  t561 = extract<23:16>(v3718)
  t562 = extract<15:8>(v3718)
  t563 = extract<63:56>(v3756)
  t564 = extract<55:48>(v3756)
  t565 = extract<47:40>(v3756)
  t566 = extract<39:32>(v3756)
  t567 = extract<31:24>(v3756)
  t568 = extract<23:16>(v3756)
  t569 = extract<15:8>(v3756)
  t570 = extract<63:56>(v5587)
  t571 = extract<55:48>(v5587)
  t572 = extract<47:40>(v5587)
  t573 = extract<39:32>(v5587)
  t574 = extract<31:24>(v5587)
  t575 = extract<23:16>(v5587)
  t576 = extract<15:8>(v5587)
  t577 = extract<63:56>(v5642)
  t578 = extract<55:48>(v5642)
  t579 = extract<47:40>(v5642)
  t580 = extract<39:32>(v5642)
  t581 = extract<31:24>(v5642)
  t582 = extract<23:16>(v5642)
  t583 = extract<15:8>(v5642)
  t584 = extract<63:56>(v5611)
  t585 = extract<55:48>(v5611)
  t586 = extract<47:40>(v5611)
  t587 = extract<39:32>(v5611)
  t588 = extract<31:24>(v5611)
  t589 = extract<23:16>(v5611)
  t590 = extract<15:8>(v5611)
  t591 = extract<63:56>(v5888)
  t592 = extract<55:48>(v5888)
  t593 = extract<47:40>(v5888)
  t594 = extract<39:32>(v5888)
  t595 = extract<31:24>(v5888)
  t596 = extract<23:16>(v5888)
  t597 = extract<15:8>(v5888)
  t598 = extract<63:56>(v6695)
  t599 = extract<55:48>(v6695)
  t600 = extract<47:40>(v6695)
  t601 = extract<39:32>(v6695)
  t602 = extract<31:24>(v6694)
  t603 = extract<23:16>(v6694)
  t604 = extract<15:8>(v6694)
  t605 = -(v6694)
  t606 = (v3472 + extract<31:0>(v6728))
  t607 = extract<63:56>(v6733)
  t608 = extract<55:48>(v6733)
  t609 = extract<47:40>(v6733)
  t610 = extract<39:32>(v6733)
  t611 = extract<31:24>(v6732)
  t612 = extract<23:16>(v6732)
  t613 = extract<15:8>(v6732)
  t614 = (v6732 & 0x1ffffff)
  t615 = (extract<31:0>(v7230) & extract<31:0>(v6728))
  t616 = -(v7201)
  t617 = (extract<31:0>(v7255) | v7232)
  t618 = (v7257 + v3718)
  t619 = (v7553 - v7560)
  t620 = (v7630 - v7637)
  t621 = (v7700 - v7714)
  t622 = extract<63:56>(v8049)
  t623 = extract<55:48>(v8049)
  t624 = extract<47:40>(v8049)
  t625 = extract<39:32>(v8049)
  t626 = extract<31:24>(v8049)
  t627 = extract<23:16>(v8049)
  t628 = extract<15:8>(v8049)
  t629 = (extract<31:0>(v8013) ^ extract<31:0>(v8035))
  t630 = (0xe9ca466f * v8064)
  t631 = (extract<31:0>(v8094) ^ extract<31:0>(v8110))
  t632 = (0x562eaead * v8117)
  t633 = (v8125 ^ v8072)
  t634 = extract<31:0>(v8147)
  t635 = extract<31:0>(v8194)
  t636 = -((((extract<7:0>(v8130) ^ 0xc4) + 0x26) & 0x7))
  t637 = extract<31:0>(v8250)
  t638 = extract<31:0>(v8269)
  t639 = ((-((((~(v8242) & ~(v8246)) == 1) ? 0x1 : 0x0)) & 0x7) - ((((extract<7:0>(v8130) ^ 0xc4) + 0x26) >> 0x3) & 0x7))
  t640 = (-(((((extract<7:0>(v8130) ^ 0xc4) + 0x26) >> 0x3) + (((~(v8242) & ~(v8246)) == 1) ? 0x1 : 0x0))) & 0x7)
  t641 = extract<31:0>(v8427)
  t642 = extract<31:0>(v8413)
  t643 = extract<63:56>(v9095)
  t644 = extract<55:48>(v9095)
  t645 = extract<47:40>(v9095)
  t646 = extract<39:32>(v9095)
  t647 = extract<31:24>(v9095)
  t648 = extract<23:16>(v9095)
  t649 = extract<15:8>(v9095)
  t650 = extract<63:56>(v9416)
  t651 = extract<55:48>(v9416)
  t652 = extract<47:40>(v9416)
  t653 = extract<39:32>(v9416)
  t654 = extract<31:24>(v9416)
  t655 = extract<23:16>(v9416)
  t656 = extract<15:8>(v9416)
  t657 = extract<63:56>(v9515)
  t658 = extract<55:48>(v9515)
  t659 = extract<47:40>(v9515)
  t660 = extract<39:32>(v9515)
  t661 = extract<31:24>(v9515)
  t662 = extract<23:16>(v9515)
  t663 = extract<15:8>(v9515)
  t664 = extract<63:56>(v9584)
  t665 = extract<55:48>(v9584)
  t666 = extract<47:40>(v9584)
  t667 = extract<39:32>(v9584)
  t668 = extract<31:24>(v9584)
  t669 = extract<23:16>(v9584)
  t670 = extract<15:8>(v9584)
  t671 = extract<63:56>(v9639)
  t672 = extract<55:48>(v9639)
  t673 = extract<47:40>(v9639)
  t674 = extract<39:32>(v9639)
  t675 = extract<31:24>(v9639)
  t676 = extract<23:16>(v9639)
  t677 = extract<15:8>(v9639)
  t678 = extract<63:56>(v10023)
  t679 = extract<55:48>(v10023)
  t680 = extract<47:40>(v10023)
  t681 = extract<39:32>(v10023)
  t682 = extract<31:24>(v10023)
  t683 = extract<23:16>(v10023)
  t684 = extract<15:8>(v10023)
  t685 = extract<63:56>(v10036)
  t686 = extract<55:48>(v10036)
  t687 = extract<47:40>(v10036)
  t688 = extract<39:32>(v10036)
  t689 = extract<31:24>(v10036)
  t690 = extract<23:16>(v10036)
  t691 = extract<15:8>(v10036)
  t692 = extract<63:56>(v10049)
  t693 = extract<55:48>(v10049)
  t694 = extract<47:40>(v10049)
  t695 = extract<39:32>(v10049)
  t696 = extract<31:24>(v10049)
  t697 = extract<23:16>(v10049)
  t698 = extract<15:8>(v10049)
  t699 = extract<63:56>(v10073)
  t700 = extract<55:48>(v10073)
  t701 = extract<47:40>(v10073)
  t702 = extract<39:32>(v10073)
  t703 = extract<31:24>(v10073)
  t704 = extract<23:16>(v10073)
  t705 = extract<15:8>(v10073)
  t706 = extract<63:56>(v10097)
  t707 = extract<55:48>(v10097)
  t708 = extract<47:40>(v10097)
  t709 = extract<39:32>(v10097)
  t710 = extract<31:24>(v10097)
  t711 = extract<23:16>(v10097)
  t712 = extract<15:8>(v10097)
  t713 = extract<63:56>(v10611)
  t714 = extract<55:48>(v10611)
  t715 = extract<47:40>(v10611)
  t716 = extract<39:32>(v10611)
  t717 = extract<31:24>(v10611)
  t718 = extract<23:16>(v10611)
  t719 = extract<15:8>(v10611)
  t720 = extract<63:56>(v10664)
  t721 = extract<55:48>(v10664)
  t722 = extract<47:40>(v10664)
  t723 = extract<39:32>(v10664)
  t724 = extract<31:24>(v10664)
  t725 = extract<23:16>(v10664)
  t726 = extract<15:8>(v10664)
  t727 = extract<63:56>(v10690)
  t728 = extract<55:48>(v10690)
  t729 = extract<47:40>(v10690)
  t730 = extract<39:32>(v10690)
  t731 = extract<31:24>(v10690)
  t732 = extract<23:16>(v10690)
  t733 = extract<15:8>(v10690)
  t734 = extract<63:56>(v10799)
  t735 = extract<55:48>(v10799)
  t736 = extract<47:40>(v10799)
  t737 = extract<39:32>(v10799)
  t738 = extract<31:24>(v10799)
  t739 = extract<23:16>(v10799)
  t740 = extract<15:8>(v10799)
  t741 = extract<63:56>(v10826)
  t742 = extract<55:48>(v10826)
  t743 = extract<47:40>(v10826)
  t744 = extract<39:32>(v10826)
  t745 = extract<31:24>(v10826)
  t746 = extract<23:16>(v10826)
  t747 = extract<15:8>(v10826)
  t748 = extract<63:56>(v10839)
  t749 = extract<55:48>(v10839)
  t750 = extract<47:40>(v10839)
  t751 = extract<39:32>(v10839)
  t752 = extract<31:24>(v10839)
  t753 = extract<23:16>(v10839)
  t754 = extract<15:8>(v10839)
  t755 = extract<31:0>(v2057)
  t756 = extract<63:56>(v10866)
  t757 = extract<55:48>(v10866)
  t758 = extract<47:40>(v10866)
  t759 = extract<39:32>(v10866)
  t760 = extract<63:56>(v11053)
  t761 = extract<55:48>(v11053)
  t762 = extract<47:40>(v11053)
  t763 = extract<39:32>(v11053)
  t764 = extract<31:24>(v11053)
  t765 = extract<23:16>(v11053)
  t766 = extract<15:8>(v11053)
  t767 = extract<63:56>(v11072)
  t768 = extract<55:48>(v11072)
  t769 = extract<47:40>(v11072)
  t770 = extract<39:32>(v11072)
  t771 = extract<31:24>(v11072)
  t772 = extract<23:16>(v11072)
  t773 = extract<15:8>(v11072)
  t774 = extract<63:56>(v11090)
  t775 = extract<55:48>(v11090)
  t776 = extract<47:40>(v11090)
  t777 = extract<39:32>(v11090)
  t778 = extract<31:24>(v11090)
  t779 = extract<23:16>(v11090)
  t780 = extract<15:8>(v11090)
  t781 = (v12141 - v12148)
  t782 = ((v12156 == 1) ? 0x1 : 0x0)
  t783 = (v12215 - v12222)
  t784 = extract<31:0>(v12239)
  t785 = ((v12237 == 1) ? 0x1 : 0x0)
  t786 = (v12309 - v12316)
  t787 = extract<31:0>(v12333)
  t788 = (((v12237 == 1) ? 0x1 : 0x0) & ((v12156 == 1) ? 0x1 : 0x0))
  t789 = zext<?>(v12421)
  t790 = (v12422 & v12335)
  t791 = extract<63:56>(v12426)
  t792 = extract<55:48>(v12426)
  t793 = extract<47:40>(v12426)
  t794 = extract<39:32>(v12426)
  t795 = extract<31:24>(v12425)
  t796 = extract<23:16>(v12425)
  t797 = extract<15:8>(v12425)
  t798 = extract<63:56>(v12586)
  t799 = extract<55:48>(v12586)
  t800 = extract<47:40>(v12586)
  t801 = extract<39:32>(v12586)
  t802 = extract<31:24>(v12586)
  t803 = extract<23:16>(v12586)
  t804 = extract<15:8>(v12586)
  t805 = extract<63:56>(v14125)
  t806 = extract<55:48>(v14125)
  t807 = extract<47:40>(v14125)
  t808 = extract<39:32>(v14125)
  t809 = extract<31:24>(v14125)
  t810 = extract<23:16>(v14125)
  t811 = extract<15:8>(v14125)
  t812 = extract<63:56>(v14119)
  t813 = extract<55:48>(v14119)
  t814 = extract<47:40>(v14119)
  t815 = extract<39:32>(v14119)
  t816 = extract<31:24>(v14119)
  t817 = extract<23:16>(v14119)
  t818 = extract<15:8>(v14119)
  t819 = extract<63:56>(v14189)
  t820 = extract<55:48>(v14189)
  t821 = extract<47:40>(v14189)
  t822 = extract<39:32>(v14189)
  t823 = extract<31:24>(v14189)
  t824 = extract<23:16>(v14189)
  t825 = extract<15:8>(v14189)
  t826 = extract<63:56>(v14296)
  t827 = extract<55:48>(v14296)
  t828 = extract<47:40>(v14296)
  t829 = extract<39:32>(v14296)
  t830 = extract<31:24>(v14296)
  t831 = extract<23:16>(v14296)
  t832 = extract<15:8>(v14296)
  t833 = extract<63:56>(v14428)
  t834 = extract<55:48>(v14428)
  t835 = extract<47:40>(v14428)
  t836 = extract<39:32>(v14428)
  t837 = extract<31:24>(v14428)
  t838 = extract<23:16>(v14428)
  t839 = extract<15:8>(v14428)
  t840 = extract<63:56>(v14467)
  t841 = extract<55:48>(v14467)
  t842 = extract<47:40>(v14467)
  t843 = extract<39:32>(v14467)
  t844 = extract<31:24>(v14467)
  t845 = extract<23:16>(v14467)
  t846 = extract<15:8>(v14467)
  t847 = extract<63:56>(v14500)
  t848 = extract<55:48>(v14500)
  t849 = extract<47:40>(v14500)
  t850 = extract<39:32>(v14500)
  t851 = extract<31:24>(v14500)
  t852 = extract<23:16>(v14500)
  t853 = extract<15:8>(v14500)
  t854 = extract<63:56>(v14533)
  t855 = extract<55:48>(v14533)
  t856 = extract<47:40>(v14533)
  t857 = extract<39:32>(v14533)
  t858 = extract<31:24>(v14533)
  t859 = extract<23:16>(v14533)
  t860 = extract<15:8>(v14533)
  t861 = extract<63:56>(v14564)
  t862 = extract<55:48>(v14564)
  t863 = extract<47:40>(v14564)
  t864 = extract<39:32>(v14564)
  t865 = extract<31:24>(v14564)
  t866 = extract<23:16>(v14564)
  t867 = extract<15:8>(v14564)
  t868 = (((v12331 == 1) ? 0x1 : 0x0) & ((v12156 == 1) ? 0x1 : 0x0))
  t869 = zext<?>(v14722)
  t870 = (v14726 & v14723)
  t871 = extract<63:56>(v15284)
  t872 = extract<55:48>(v15284)
  t873 = extract<47:40>(v15284)
  t874 = extract<39:32>(v15284)
  t875 = extract<31:24>(v15284)
  t876 = extract<23:16>(v15284)
  t877 = extract<15:8>(v15284)
  t878 = extract<63:56>(v15300)
  t879 = extract<55:48>(v15300)
  t880 = extract<47:40>(v15300)
  t881 = extract<39:32>(v15300)
  t882 = extract<31:24>(v15300)
  t883 = extract<23:16>(v15300)
  t884 = extract<15:8>(v15300)
  t885 = extract<63:56>(v15258)
  t886 = extract<55:48>(v15258)
  t887 = extract<47:40>(v15258)
  t888 = extract<39:32>(v15258)
  t889 = extract<31:24>(v15258)
  t890 = extract<23:16>(v15258)
  t891 = extract<15:8>(v15258)
  t892 = extract<63:56>(v15292)
  t893 = extract<55:48>(v15292)
  t894 = extract<47:40>(v15292)
  t895 = extract<39:32>(v15292)
  t896 = extract<31:24>(v15292)
  t897 = extract<23:16>(v15292)
  t898 = extract<15:8>(v15292)
  t899 = extract<7:0>(v15469)
  t900 = (0x2 * extract<7:0>(v15469))
  t901 = (0x3 * extract<7:0>(v15469))
  t902 = (0x4 * extract<7:0>(v15469))
  t903 = (0x5 * extract<7:0>(v15469))
  t904 = (0x6 * extract<7:0>(v15469))
  t905 = (0x7 * extract<7:0>(v15469))
  t906 = (0x8 * extract<7:0>(v15469))
  t907 = (0x9 * extract<7:0>(v15469))
  t908 = (0xa * extract<7:0>(v15469))
  t909 = (0xb * extract<7:0>(v15469))
  t910 = (0xc * extract<7:0>(v15469))
  t911 = (0xd * extract<7:0>(v15469))
  t912 = (0xe * extract<7:0>(v15469))
  t913 = (0xf * extract<7:0>(v15469))
  t914 = (0x10 * extract<7:0>(v15469))
  t915 = (0x11 * extract<7:0>(v15469))
  t916 = (0x12 * extract<7:0>(v15469))
  t917 = (0x13 * extract<7:0>(v15469))
  t918 = (0x14 * extract<7:0>(v15469))
  t919 = (0x15 * extract<7:0>(v15469))
  t920 = (0x16 * extract<7:0>(v15469))
  t921 = (0x17 * extract<7:0>(v15469))
  t922 = (0x18 * extract<7:0>(v15469))
  t923 = (0x19 * extract<7:0>(v15469))
  t924 = (0x1a * extract<7:0>(v15469))
  t925 = (0x1b * extract<7:0>(v15469))
  t926 = (0x1c * extract<7:0>(v15469))
  t927 = (0x1d * extract<7:0>(v15469))
  t928 = (0x1e * extract<7:0>(v15469))
  t929 = (0x1f * extract<7:0>(v15469))
  t930 = (0x20 * extract<7:0>(v15469))
  t931 = (0x21 * extract<7:0>(v15469))
  t932 = (0x22 * extract<7:0>(v15469))
  t933 = (0x23 * extract<7:0>(v15469))
  t934 = (0x24 * extract<7:0>(v15469))
  t935 = (0x25 * extract<7:0>(v15469))
  t936 = (0x26 * extract<7:0>(v15469))
  t937 = (0x27 * extract<7:0>(v15469))
  t938 = (0x28 * extract<7:0>(v15469))
  t939 = (0x29 * extract<7:0>(v15469))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801d7990: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1804f9e67: mov rbp, rsp
    rbp = v2770;

    // 0x1804f9e71: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1804f9e7c: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1804f9e88: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1804f9e97: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1804f9f01: mov rax, rdx
    rax = v2936;

    // 0x1804f9f04: mov r8, rdx
    r8 = v2936;

    // 0x1804f9f0a: sub rax, rdi
    rax = v2942;

    // 0x1804f9f0d: add rdi, rcx
    rdi = v2889;

    // 0x1804f9f14: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1804f9f1d: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1804f9f29: mov r11, qword ptr [r12 + 0x80]
    r11 = v2049;

    // 0x1804f9f47: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1804f9f53: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x1804f9f62: mov r9, qword ptr [r12 + 0xc8]
    r9 = v2051;

    // 0x1804f9f80: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1804f9f8f: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x1804f9f9b: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x1804f9ff0: mov rdi, rsi
    rdi = v3191;

    // 0x1804fa001: imul r10, r9
    r10 = t1;

    // 0x1804fa013: imul r9, r11
    r9 = t2;

    // 0x1804fa017: mov r11d, r10d
    r11 = t3;

    // 0x1804fa01a: and r11d, r9d
    r11 = t4;

    // 0x1804fa01d: add r11d, r11d
    r11 = t5;

    // 0x1804fa020: lea esi, [r10 + r9]
    rsi = t6;

    // 0x1804fa024: mov eax, esi
    rax = t6;

    // 0x1804fa026: sub esi, r11d
    rsi = t7;

    // 0x1804fa02d: mov r11, r10
    r11 = v3205;

    // 0x1804fa030: shr r11, 0x18
    r11 = t8;

    // 0x1804fa034: mov r14, r9
    r14 = v3213;

    // 0x1804fa037: shr r14, 0x18
    r14 = t9;

    // 0x1804fa03b: and r11d, r14d
    r11 = t10;

    // 0x1804fa03e: xor rdx, rcx
    rdx = t11;

    // 0x1804fa05a: mov r14d, r9d
    r14 = t12;

    // 0x1804fa05d: and r14d, ecx
    r14 = t13;

    // 0x1804fa060: and eax, ecx
    rax = t14;

    // 0x1804fa062: and esi, ecx
    rsi = t15;

    // 0x1804fa069: mov r15, r10
    r15 = v3205;

    // 0x1804fa06c: shr r15, 0x19
    r15 = t16;

    // 0x1804fa070: mov r13, r9
    r13 = v3213;

    // 0x1804fa073: shr r13, 0x19
    r13 = t17;

    // 0x1804fa077: lea ecx, [r15 + r13]
    rcx = t18;

    // 0x1804fa07b: and r13d, edx
    r13 = t19;

    // 0x1804fa08b: seta r12b
    r12 = t20;

    // 0x1804fa094: seta r14b
    r14 = t21;

    // 0x1804fa09c: add ecx, r12d
    rcx = t22;

    // 0x1804fa09f: mov ebx, ecx
    rbx = t22;

    // 0x1804fa0a1: sub ecx, r11d
    rcx = t23;

    // 0x1804fa0a4: sub ecx, r14d
    rcx = t24;

    // 0x1804fa0a7: mov rax, rcx
    rax = v3473;

    // 0x1804fa0ae: shl rax, 0x19
    rax = t25;

    // 0x1804fa0b2: or rsi, rax
    rsi = t26;

    // 0x1804fa0b5: mov rdi, r10
    rdi = v3205;

    // 0x1804fa0b8: shr r10, 0x31
    r10 = t27;

    // 0x1804fa0bc: mov r8, r9
    r8 = v3213;

    // 0x1804fa0bf: shr r9, 0x31
    r9 = t28;

    // 0x1804fa0c3: and r10d, r9d
    r10 = t29;

    // 0x1804fa0cb: and ebx, eax
    rbx = t30;

    // 0x1804fa0cd: and ecx, eax
    rcx = t31;

    // 0x1804fa0cf: shr r8, 0x32
    r8 = t32;

    // 0x1804fa0d3: shr rdi, 0x32
    rdi = t33;

    // 0x1804fa0dc: seta al
    rax = t34;

    // 0x1804fa0df: add r15d, r12d
    r15 = t35;

    // 0x1804fa0ec: sete r9b
    r9 = t36;

    // 0x1804fa0f0: and r9d, r12d
    r9 = t37;

    // 0x1804fa0f3: or r9d, eax
    r9 = t38;

    // 0x1804fa0fa: seta al
    rax = t39;

    // 0x1804fa0fd: add r11d, r14d
    r11 = t40;

    // 0x1804fa100: neg r11d
    r11 = t41;

    // 0x1804fa10c: sete cl
    rcx = t42;

    // 0x1804fa10f: and ecx, r14d
    rcx = t43;

    // 0x1804fa112: or ecx, eax
    rcx = t44;

    // 0x1804fa114: add ecx, r10d
    rcx = t45;

    // 0x1804fa117: add edi, r8d
    rdi = t46;

    // 0x1804fa11a: add edi, r9d
    rdi = t47;

    // 0x1804fa11d: sub edi, ecx
    rdi = t48;

    // 0x1804fa126: shl rdi, 0x32
    rdi = t49;

    // 0x1804fa134: mov rdx, rsi
    rdx = v3501;

    // 0x1804fa137: and rdx, rcx
    rdx = t50;

    // 0x1804fa13a: or rdx, rdi
    rdx = t51;

    // 0x1804fa144: mov rax, qword ptr [rbp - 0x48]
    rax = v3321;

    // 0x1804fa15d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2831;

    // 0x1804fa175: mov r12, qword ptr [rbp - 0x40]
    r12 = v2934;

    // 0x1804fa18f: mov r13, qword ptr [rbp - 0x18]
    r13 = v2842;

    // 0x1804fa1ad: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3102;

    // 0x1804fa1b4: mov r8, r10
    r8 = v3867;

    // 0x1804fa1b7: xor r8, rax
    r8 = v3865;

    // 0x1804fa1be: mov rcx, r8
    rcx = v3878;

    // 0x1804fa1c5: mov rdx, r8
    rdx = v3878;

    // 0x1804fa1d9: mov r9, r10
    r9 = v3867;

    // 0x1804fa1dc: mov r11, r10
    r11 = v3867;

    // 0x1804fa1df: xor r9, rsi
    r9 = v3907;

    // 0x1804fa1e6: mov rcx, r9
    rcx = v3920;

    // 0x1804fa1ed: mov r10, r9
    r10 = v3920;

    // 0x1804fa21f: mov r10, r11
    r10 = v3911;

    // 0x1804fa222: mov rsi, r11
    rsi = v3911;

    // 0x1804fa225: xor rsi, rax
    rsi = v3987;

    // 0x1804fa22c: mov rcx, rsi
    rcx = v4000;

    // 0x1804fa233: mov r9, rsi
    r9 = v4000;

    // 0x1804fa254: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2818;

    // 0x1804fa266: mov r11, rax
    r11 = v4064;

    // 0x1804fa282: mov r8, r10
    r8 = v3989;

    // 0x1804fa285: mov r15, r10
    r15 = v3989;

    // 0x1804fa288: xor r8, rsi
    r8 = v4100;

    // 0x1804fa28f: mov rcx, r8
    rcx = v4113;

    // 0x1804fa296: mov r9, r8
    r9 = v4113;

    // 0x1804fa2c8: or r8, r11
    r8 = v4071;

    // 0x1804fa2cb: imul r8, rdi
    r8 = v3857;

    // 0x1804fa2f9: mov r9, r14
    r9 = v4056;

    // 0x1804fa2fc: xor r9, rax
    r9 = v4238;

    // 0x1804fa303: mov rcx, r9
    rcx = v4249;

    // 0x1804fa30a: mov rdi, r9
    rdi = v4249;

    // 0x1804fa329: mov r9, r14
    r9 = v4056;

    // 0x1804fa32c: xor r9, rax
    r9 = v4297;

    // 0x1804fa333: mov rcx, r9
    rcx = v4308;

    // 0x1804fa33a: mov r10, r9
    r10 = v4308;

    // 0x1804fa365: mov r11, r14
    r11 = v4056;

    // 0x1804fa368: xor r11, r10
    r11 = v4364;

    // 0x1804fa36f: mov rcx, r11
    rcx = v4375;

    // 0x1804fa376: mov r9, r11
    r9 = v4375;

    // 0x1804fa394: mov r11, r14
    r11 = v4056;

    // 0x1804fa397: xor r11, r10
    r11 = v4422;

    // 0x1804fa39e: mov rcx, r11
    rcx = v4433;

    // 0x1804fa3a5: mov rbx, r11
    rbx = v4433;

    // 0x1804fa3f1: mov r9, r13
    r9 = v4523;

    // 0x1804fa3f4: xor r9, rsi
    r9 = v4527;

    // 0x1804fa3fb: mov rcx, r9
    rcx = v4538;

    // 0x1804fa402: mov r8, r9
    r8 = v4538;

    // 0x1804fa416: mov r11, r13
    r11 = v4523;

    // 0x1804fa419: xor r11, r10
    r11 = v4567;

    // 0x1804fa420: mov rcx, r11
    rcx = v4578;

    // 0x1804fa427: mov rax, r11
    rax = v4578;

    // 0x1804fa462: mov r11, rsi
    r11 = v4636;

    // 0x1804fa499: mov r8, r13
    r8 = v4523;

    // 0x1804fa49c: xor r8, rdi
    r8 = v4722;

    // 0x1804fa4a3: mov rcx, r8
    rcx = v4733;

    // 0x1804fa4aa: mov r9, r8
    r9 = v4733;

    // 0x1804fa4be: mov r12, r14
    r12 = v4056;

    // 0x1804fa4ef: mov r9, r13
    r9 = v4523;

    // 0x1804fa4f2: xor r9, r8
    r9 = v4828;

    // 0x1804fa4f9: mov rcx, r9
    rcx = v4839;

    // 0x1804fa500: mov r10, r9
    r10 = v4839;

    // 0x1804fa539: mov r9, rcx
    r9 = v4920;

    // 0x1804fa546: mov r8, r13
    r8 = v4523;

    // 0x1804fa549: xor r8, rdi
    r8 = v4929;

    // 0x1804fa550: mov rcx, r8
    rcx = v4940;

    // 0x1804fa557: mov r10, r8
    r10 = v4940;

    // 0x1804fa564: mov rbx, r9
    rbx = v4969;

    // 0x1804fa589: mov rsi, r15
    rsi = v4104;

    // 0x1804fa58c: xor rsi, rax
    rsi = v5018;

    // 0x1804fa593: mov rcx, rsi
    rcx = v5029;

    // 0x1804fa59a: mov rdi, rsi
    rdi = v5029;

    // 0x1804fa5ae: mov r9, rdi
    r9 = v5069;

    // 0x1804fa5c2: mov r15, qword ptr [rbp - 0x70]
    r15 = v2970;

    // 0x1804fa5c6: mov rsi, r15
    rsi = v5091;

    // 0x1804fa5c9: xor rsi, rdx
    rsi = t52;

    // 0x1804fa5cc: imul rsi, rdx
    rsi = t53;

    // 0x1804fa5d0: mov rcx, rsi
    rcx = v5102;

    // 0x1804fa5d3: shr rcx, 0x3c
    rcx = t54;

    // 0x1804fa5d7: mov rax, rsi
    rax = v5102;

    // 0x1804fa5da: shr rax, 0x20
    rax = t55;

    // 0x1804fa5de: shr rax, cl
    rax = t56;

    // 0x1804fa5e1: xor rax, rsi
    rax = t57;

    // 0x1804fa5ee: mov r8, r15
    r8 = v5091;

    // 0x1804fa5f1: xor r8, rdi
    r8 = t58;

    // 0x1804fa5f4: imul r8, rdi
    r8 = t59;

    // 0x1804fa5f8: mov rcx, r8
    rcx = v5149;

    // 0x1804fa5fb: shr rcx, 0x3c
    rcx = t60;

    // 0x1804fa5ff: mov rsi, r8
    rsi = v5149;

    // 0x1804fa602: shr rsi, 0x20
    rsi = t61;

    // 0x1804fa606: shr rsi, cl
    rsi = t62;

    // 0x1804fa609: imul rax, rdx
    rax = t63;

    // 0x1804fa60d: xor rsi, r8
    rsi = t64;

    // 0x1804fa610: imul rsi, rdi
    rsi = t65;

    // 0x1804fa614: xor rsi, rax
    rsi = t66;

    // 0x1804fa621: mov rdi, r15
    rdi = v5091;

    // 0x1804fa624: xor rdi, rdx
    rdi = t67;

    // 0x1804fa627: imul rdi, rdx
    rdi = t68;

    // 0x1804fa62b: mov rcx, rdi
    rcx = v5211;

    // 0x1804fa62e: shr rcx, 0x3c
    rcx = t69;

    // 0x1804fa632: mov r8, rdi
    r8 = v5211;

    // 0x1804fa635: shr r8, 0x20
    r8 = t70;

    // 0x1804fa639: shr r8, cl
    r8 = t71;

    // 0x1804fa646: xor rcx, rsi
    rcx = t72;

    // 0x1804fa649: xor r8, rdi
    r8 = t73;

    // 0x1804fa64c: imul r8, rdx
    r8 = t74;

    // 0x1804fa650: xor r8, rax
    r8 = t75;

    // 0x1804fa65d: xor rdx, r8
    rdx = t76;

    // 0x1804fa660: or rdx, rcx
    rdx = t77;

    // 0x1804fa66d: mov rdi, r15
    rdi = v5091;

    // 0x1804fa670: xor rdi, rsi
    rdi = t78;

    // 0x1804fa673: imul rdi, rsi
    rdi = t79;

    // 0x1804fa677: mov rcx, rdi
    rcx = v5294;

    // 0x1804fa67a: shr rcx, 0x3c
    rcx = t80;

    // 0x1804fa67e: mov r8, rdi
    r8 = v5294;

    // 0x1804fa681: shr r8, 0x20
    r8 = t81;

    // 0x1804fa685: shr r8, cl
    r8 = t82;

    // 0x1804fa688: xor r8, rdi
    r8 = t83;

    // 0x1804fa68b: imul r8, rsi
    r8 = t84;

    // 0x1804fa68f: xor r8, rax
    r8 = t85;

    // 0x1804fa69c: xor rcx, r8
    rcx = t86;

    // 0x1804fa6be: add rsi, r8
    rsi = v5358;

    // 0x1804fa6cf: mov r14, qword ptr [rbp - 0x30]
    r14 = v4174;

    // 0x1804fa6da: sub r8, rsi
    r8 = v5354;

    // 0x1804fa6ea: add rsi, r8
    rsi = v5421;

    // 0x1804fa6f8: mov r14, qword ptr [rbp - 0x40]
    r14 = v2934;

    // 0x1804fa702: sub r8, rsi
    r8 = v5411;

    // 0x1804fa713: add rdi, r8
    rdi = v5482;

    // 0x1804fa72b: or rcx, rdx
    rcx = t87;

    // 0x1804fa72e: sete r9b
    r9 = t88;

    // 0x1804fa73c: mov rsi, r15
    rsi = v5091;

    // 0x1804fa73f: xor rsi, rdx
    rsi = t89;

    // 0x1804fa742: imul rsi, rdx
    rsi = t90;

    // 0x1804fa746: mov rcx, rsi
    rcx = v5547;

    // 0x1804fa749: shr rcx, 0x3c
    rcx = t91;

    // 0x1804fa74d: mov rbx, rsi
    rbx = v5547;

    // 0x1804fa750: shr rbx, 0x20
    rbx = t92;

    // 0x1804fa754: shr rbx, cl
    rbx = t93;

    // 0x1804fa757: xor rbx, rsi
    rbx = t94;

    // 0x1804fa75a: imul rbx, rdx
    rbx = t95;

    // 0x1804fa75e: xor rbx, rax
    rbx = t96;

    // 0x1804fa76d: mov rax, qword ptr [rbp - 0x50]
    rax = v3022;

    // 0x1804fa771: mov r10, rax
    r10 = v5607;

    // 0x1804fa774: and r10, rsi
    r10 = t97;

    // 0x1804fa777: mov r15, r13
    r15 = v4523;

    // 0x1804fa77d: mov r11, r15
    r11 = v5620;

    // 0x1804fa784: mov rdx, rax
    rdx = v5607;

    // 0x1804fa787: shr rdx, 0x16
    rdx = t98;

    // 0x1804fa78b: and rdx, rsi
    rdx = t99;

    // 0x1804fa793: mov rax, r15
    rax = v5620;

    // 0x1804fa79a: mov r12, rdx
    r12 = v5642;

    // 0x1804fa7a4: mov rsi, rax
    rsi = v5653;

    // 0x1804fa7ab: mov rdx, r13
    rdx = v4523;

    // 0x1804fa7bc: mov rdi, rdx
    rdi = v5699;

    // 0x1804fa7c7: mov r8, rdi
    r8 = v5708;

    // 0x1804fa7ce: add r8, r11
    r8 = v5629;

    // 0x1804fa7d1: mov rcx, r8
    rcx = v5732;

    // 0x1804fa7d4: add r8, rsi
    r8 = v5672;

    // 0x1804fa7e2: mov r14, qword ptr [rbp - 0x38]
    r14 = v5463;

    // 0x1804fa7e6: sub r14, qword ptr [rbp - 0x60]
    r14 = v5779;

    // 0x1804fa7f8: add rsi, rbx
    rsi = t100;

    // 0x1804fa7fb: add rsi, r14
    rsi = v5802;

    // 0x1804fa816: mov r14, r8
    r14 = v5742;

    // 0x1804fa82c: mov r9, r13
    r9 = v4523;

    // 0x1804fa83b: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3022;

    // 0x1804fa83f: shr rbx, 0x2c
    rbx = t101;

    // 0x1804fa85c: add r15, r9
    r15 = v5875;

    // 0x1804fa85f: add r15, rdx
    r15 = v5862;

    // 0x1804fa862: add r15, rdi
    r15 = v5879;

    // 0x1804fa865: add r15, rax
    r15 = v5910;

    // 0x1804fa876: mov rdx, rax
    rdx = v5984;

    // 0x1804fa88b: mov rdi, rax
    rdi = v6022;

    // 0x1804fa8a1: seta bl
    rbx = t102;

    // 0x1804fa8df: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2831;

    // 0x1804fa8ed: mov r8, r15
    r8 = v5974;

    // 0x1804fa8f4: or r8, r14
    r8 = v5844;

    // 0x1804fa909: mov rax, qword ptr [rbp - 0x68]
    rax = v5742;

    // 0x1804fa91b: mov rax, r14
    rax = v5844;

    // 0x1804fa92a: mov rdi, rax
    rdi = v6325;

    // 0x1804fa94b: mov rdx, rdi
    rdx = v6332;

    // 0x1804fa95d: mov rax, r8
    rax = v6269;

    // 0x1804fa964: mov rdi, rax
    rdi = v6413;

    // 0x1804fa96e: mov r15, r8
    r15 = v6269;

    // 0x1804fa9a6: or r9, rcx
    r9 = v6527;

    // 0x1804fa9a9: mov rbx, r9
    rbx = v6534;

    // 0x1804fa9b4: mov r12, rbx
    r12 = v6545;

    // 0x1804fa9b7: mov rax, qword ptr [rbp - 0x18]
    rax = v5611;

    // 0x1804fa9c6: mov rcx, r9
    rcx = v6567;

    // 0x1804fa9cd: mov rdx, rcx
    rdx = v6576;

    // 0x1804fa9d4: mov rsi, rbx
    rsi = v6545;

    // 0x1804fa9d7: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5642;

    // 0x1804fa9e2: mov r10, rsi
    r10 = v6593;

    // 0x1804fa9e9: add r10, r12
    r10 = v6556;

    // 0x1804fa9ec: mov r11, r10
    r11 = v6606;

    // 0x1804fa9ef: add r10, rdx
    r10 = v6582;

    // 0x1804faa18: mov rdx, r10
    rdx = v6616;

    // 0x1804faa1e: mov rax, qword ptr [rbp - 0x28]
    rax = v3243;

    // 0x1804faa22: sub eax, r10d
    rax = t7;

    // 0x1804faa2b: and eax, r13d
    rax = t103;

    // 0x1804faa38: seta r13b
    r13 = t104;

    // 0x1804faa3c: mov rax, qword ptr [rbp - 0x20]
    rax = v3473;

    // 0x1804faa40: add eax, r13d
    rax = t105;

    // 0x1804faa70: mov rax, rdx
    rax = v6662;

    // 0x1804faa8d: mov r9, qword ptr [rbp - 0x48]
    r9 = v5974;

    // 0x1804faaa0: mov rcx, r8
    rcx = v6269;

    // 0x1804faad0: mov rdi, qword ptr [rbp - 0x100]
    rdi = v6413;

    // 0x1804fab2d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5611;

    // 0x1804fab45: mov r8, qword ptr [rbp - 0x20]
    r8 = v6733;

    // 0x1804fab49: mov ecx, r8d
    rcx = t105;

    // 0x1804fab4c: sub ecx, eax
    rcx = t105;

    // 0x1804fab4e: mov esi, ecx
    rsi = t105;

    // 0x1804fab50: shl rcx, 0x19
    rcx = t106;

    // 0x1804fab54: mov r10, qword ptr [rbp - 0x28]
    r10 = v6695;

    // 0x1804fab58: or r10, rcx
    r10 = t107;

    // 0x1804fab64: and esi, ecx
    rsi = t108;

    // 0x1804fab72: sete dil
    rdi = t109;

    // 0x1804fab76: and edi, r13d
    rdi = t110;

    // 0x1804fab7d: seta cl
    rcx = t111;

    // 0x1804fab80: or ecx, edi
    rcx = t112;

    // 0x1804fab96: add ecx, dword ptr [rbp - 0x148]
    rcx = t113;

    // 0x1804fab9c: sub ecx, edi
    rcx = t113;

    // 0x1804faba8: and r10, rax
    r10 = t114;

    // 0x1804fabab: shl rcx, 0x32
    rcx = t115;

    // 0x1804fabaf: or r10, rcx
    r10 = t116;

    // 0x1804fabbc: mov rsi, r10
    rsi = v7345;

    // 0x1804fabbf: xor rsi, rdx
    rsi = t117;

    // 0x1804fabc2: imul rsi, rdx
    rsi = t118;

    // 0x1804fabc6: mov rcx, rsi
    rcx = v7363;

    // 0x1804fabc9: shr rcx, 0x3c
    rcx = t119;

    // 0x1804fabcd: mov rax, rsi
    rax = v7363;

    // 0x1804fabd0: shr rax, 0x20
    rax = t120;

    // 0x1804fabd4: shr rax, cl
    rax = t121;

    // 0x1804fabd7: xor rax, rsi
    rax = t122;

    // 0x1804fabe4: mov rdi, r10
    rdi = v7345;

    // 0x1804fabe7: xor rdi, rsi
    rdi = t123;

    // 0x1804fabea: imul rdi, rsi
    rdi = t124;

    // 0x1804fabee: mov rcx, rdi
    rcx = v7410;

    // 0x1804fabf1: shr rcx, 0x3c
    rcx = t125;

    // 0x1804fabf5: mov r8, rdi
    r8 = v7410;

    // 0x1804fabf8: shr r8, 0x20
    r8 = t126;

    // 0x1804fabfc: shr r8, cl
    r8 = t127;

    // 0x1804fabff: imul rax, rdx
    rax = t128;

    // 0x1804fac03: xor r8, rdi
    r8 = t129;

    // 0x1804fac06: imul r8, rsi
    r8 = t130;

    // 0x1804fac0a: mov r11, qword ptr [rbp - 0x108]
    r11 = v5818;

    // 0x1804fac11: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5781;

    // 0x1804fac15: sub rcx, r11
    rcx = v7456;

    // 0x1804fac22: add rdx, rcx
    rdx = v7466;

    // 0x1804fac25: xor r8, rax
    r8 = t131;

    // 0x1804fac28: add rdx, r8
    rdx = t132;

    // 0x1804fac35: mov r8, r10
    r8 = v7345;

    // 0x1804fac38: xor r8, rdi
    r8 = t133;

    // 0x1804fac3b: imul r8, rdi
    r8 = t134;

    // 0x1804fac3f: mov rcx, r8
    rcx = v7502;

    // 0x1804fac42: shr rcx, 0x3c
    rcx = t135;

    // 0x1804fac46: mov r9, r8
    r9 = v7502;

    // 0x1804fac49: shr r9, 0x20
    r9 = t136;

    // 0x1804fac4d: shr r9, cl
    r9 = t137;

    // 0x1804fac50: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3061;

    // 0x1804fac5d: xor r9, r8
    r9 = t138;

    // 0x1804fac60: imul r9, rdi
    r9 = t139;

    // 0x1804fac64: xor r9, rax
    r9 = t140;

    // 0x1804fac74: sete bl
    rbx = t141;

    // 0x1804fac81: mov r8, r10
    r8 = v7345;

    // 0x1804fac84: xor r8, rdi
    r8 = t142;

    // 0x1804fac87: imul r8, rdi
    r8 = t143;

    // 0x1804fac8b: mov rcx, r8
    rcx = v7583;

    // 0x1804fac8e: shr rcx, 0x3c
    rcx = t144;

    // 0x1804fac92: mov r9, r8
    r9 = v7583;

    // 0x1804fac95: shr r9, 0x20
    r9 = t145;

    // 0x1804fac99: shr r9, cl
    r9 = t146;

    // 0x1804fac9c: xor r9, r8
    r9 = t147;

    // 0x1804fac9f: imul r9, rdi
    r9 = t148;

    // 0x1804faca6: xor r9, rax
    r9 = t149;

    // 0x1804facb6: sete sil
    rsi = t150;

    // 0x1804facc4: mov r8, r10
    r8 = v7345;

    // 0x1804facc7: xor r8, rdi
    r8 = t151;

    // 0x1804facca: imul r8, rdi
    r8 = t152;

    // 0x1804facce: mov rcx, r8
    rcx = v7660;

    // 0x1804facd1: shr rcx, 0x3c
    rcx = t153;

    // 0x1804facd5: mov r9, r8
    r9 = v7660;

    // 0x1804facd8: shr r9, 0x20
    r9 = t154;

    // 0x1804facdc: shr r9, cl
    r9 = t155;

    // 0x1804facdf: xor r9, r8
    r9 = t156;

    // 0x1804face2: imul r9, rdi
    r9 = t157;

    // 0x1804face6: xor r9, rax
    r9 = t158;

    // 0x1804facfe: sete cl
    rcx = t159;

    // 0x1804fad07: mov rsi, rcx
    rsi = v7730;

    // 0x1804fad0e: mov rax, qword ptr [rbp - 0x138]
    rax = v4648;

    // 0x1804fad15: add rax, qword ptr [rbp - 0x88]
    rax = v2792;

    // 0x1804fad1c: add rax, qword ptr [rbp - 0x130]
    rax = v7752;

    // 0x1804fad23: add rax, qword ptr [rbp - 0x128]
    rax = v7760;

    // 0x1804fad2a: add rax, qword ptr [rbp - 0x60]
    rax = v7768;

    // 0x1804fad2e: add rax, r11
    rax = v7776;

    // 0x1804fad42: add rcx, rdx
    rcx = v7794;

    // 0x1804fad53: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2831;

    // 0x1804fad67: mov rsi, rdx
    rsi = v7838;

    // 0x1804fadb2: mov rax, rcx
    rax = v7827;

    // 0x1804fadcb: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2970;

    // 0x1804fadcf: add rdi, rcx
    rdi = t160;

    // 0x1804fade4: mov rax, r10
    rax = v7345;

    // 0x1804fade7: xor rax, rdx
    rax = t161;

    // 0x1804fadea: imul rax, rdx
    rax = t162;

    // 0x1804fadee: mov rcx, rax
    rcx = v8013;

    // 0x1804fadf1: shr rcx, 0x3c
    rcx = t163;

    // 0x1804fadf5: mov rsi, rax
    rsi = v8013;

    // 0x1804fadf8: shr rsi, 0x20
    rsi = t164;

    // 0x1804fadfc: shr rsi, cl
    rsi = t165;

    // 0x1804fadff: or r8, qword ptr [rbp - 0x58]
    r8 = v7995;

    // 0x1804fae03: imul r8, rdi
    r8 = v7985;

    // 0x1804fae0b: xor eax, esi
    rax = t166;

    // 0x1804fae0d: imul edx, eax
    rdx = t167;

    // 0x1804fae1a: mov rsi, r10
    rsi = v7345;

    // 0x1804fae1d: xor rsi, rax
    rsi = t168;

    // 0x1804fae20: imul rsi, rax
    rsi = t169;

    // 0x1804fae24: mov rcx, rsi
    rcx = v8088;

    // 0x1804fae27: mov rdi, rsi
    rdi = v8088;

    // 0x1804fae2a: shr rcx, 0x3c
    rcx = t170;

    // 0x1804fae2e: shr rsi, 0x20
    rsi = t171;

    // 0x1804fae32: shr rsi, cl
    rsi = t172;

    // 0x1804fae35: xor edi, esi
    rdi = t173;

    // 0x1804fae37: imul eax, edi
    rax = t174;

    // 0x1804fae3a: xor eax, edx
    rax = t175;

    // 0x1804fae3c: mov ecx, eax
    rcx = t175;

    // 0x1804fae3e: xor cl, 0xc4
    rcx = t176;

    // 0x1804fae41: add cl, 0x26
    rcx = t177;

    // 0x1804fae44: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5984;

    // 0x1804fae4b: lea esi, [rcx + rdx]
    rsi = t178;

    // 0x1804fae4e: or dl, cl
    rdx = t179;

    // 0x1804fae50: mov r9d, esi
    r9 = t178;

    // 0x1804fae53: sub sil, dl
    rsi = t180;

    // 0x1804fae56: mov r14d, ecx
    r14 = t181;

    // 0x1804fae59: and r14b, 7
    r14 = t182;

    // 0x1804fae5d: and r9b, 7
    r9 = t183;

    // 0x1804fae61: shr cl, 3
    rcx = t184;

    // 0x1804fae64: mov r10d, ecx
    r10 = t185;

    // 0x1804fae67: and r10b, 7
    r10 = t186;

    // 0x1804fae6b: mov rdi, qword ptr [rbp - 0x120]
    rdi = v6022;

    // 0x1804fae72: lea edx, [rcx + rdi]
    rdx = t187;

    // 0x1804fae75: or cl, dil
    rcx = t184;

    // 0x1804fae7b: seta r14b
    r14 = t188;

    // 0x1804fae7f: and sil, 7
    rsi = t180;

    // 0x1804fae86: seta r9b
    r9 = t189;

    // 0x1804fae8a: add dl, r14b
    rdx = t190;

    // 0x1804fae8d: mov r15d, edx
    r15 = t191;

    // 0x1804fae90: sub dl, cl
    rdx = t192;

    // 0x1804fae92: sub dl, r9b
    rdx = t193;

    // 0x1804fae95: mov r12d, edx
    r12 = t194;

    // 0x1804fae98: shl dl, 3
    rdx = t195;

    // 0x1804fae9b: or dl, sil
    rdx = t195;

    // 0x1804fae9e: and r15b, 7
    r15 = t196;

    // 0x1804faea2: and r12b, 7
    r12 = t197;

    // 0x1804faea9: seta sil
    rsi = t180;

    // 0x1804faeb0: sete r10b
    r10 = t198;

    // 0x1804faeb4: and r10b, r14b
    r10 = t199;

    // 0x1804faeb7: or r10b, sil
    r10 = t199;

    // 0x1804faebd: seta sil
    rsi = t200;

    // 0x1804faec1: add cl, r9b
    rcx = t201;

    // 0x1804faec4: neg cl
    rcx = t202;

    // 0x1804faec9: sete cl
    rcx = t203;

    // 0x1804faecc: and cl, r9b
    rcx = t204;

    // 0x1804faecf: or cl, sil
    rcx = t205;

    // 0x1804faed2: sub r10b, cl
    r10 = t206;

    // 0x1804faed5: shl r10b, 6
    r10 = t207;

    // 0x1804faed9: and dl, 0x3f
    rdx = t208;

    // 0x1804faedc: or dl, r10b
    rdx = t209;

    // 0x1804faedf: xor al, 0xd5
    rax = t210;

    // 0x1804faee1: add al, 0x18
    rax = t211;

    // 0x1804faee3: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v6242;

    // 0x1804faeea: mov ecx, eax
    rcx = t212;

    // 0x1804faeef: mov ecx, edx
    rcx = t213;

    // 0x1804faef4: mov rax, qword ptr [rbp - 0x68]
    rax = v5742;

    // 0x1804faf06: mov r8, rsi
    r8 = v8450;

    // 0x1804faf23: mov r12, rsi
    r12 = v8450;

    // 0x1804faf68: or r15, r12
    r15 = v8636;

    // 0x1804faf6b: mov r9, r15
    r9 = v8643;

    // 0x1804faf7d: mov r13, r9
    r13 = v8654;

    // 0x1804faf80: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5611;

    // 0x1804faf8c: mov rax, rcx
    rax = v8683;

    // 0x1804faf93: add rax, r13
    rax = v8679;

    // 0x1804faf96: mov r12, qword ptr [rbp - 0xa8]
    r12 = v5642;

    // 0x1804fafa5: mov rdx, r12
    rdx = v8710;

    // 0x1804fafac: add rdx, rax
    rdx = v8696;

    // 0x1804fafe8: mov r9, rsi
    r9 = v8450;

    // 0x1804fb008: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6332;

    // 0x1804fb05a: mov rax, qword ptr [rbp - 0x50]
    rax = v3022;

    // 0x1804fb065: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7964;

    // 0x1804fb069: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8049;

    // 0x1804fb06d: sub rcx, rsi
    rcx = t214;

    // 0x1804fb070: add rcx, rdx
    rcx = v9040;

    // 0x1804fb077: add rcx, rax
    rcx = v9048;

    // 0x1804fb07a: add rsi, qword ptr [rbp - 0x60]
    rsi = t215;

    // 0x1804fb088: add rax, rsi
    rax = t216;

    // 0x1804fb08b: mov r15, qword ptr [rbp - 0x28]
    r15 = v7730;

    // 0x1804fb093: add rax, rcx
    rax = v9081;

    // 0x1804fb0a4: mov rax, qword ptr [rbp - 0x140]
    rax = v4523;

    // 0x1804fb0ab: mov rsi, rax
    rsi = v9116;

    // 0x1804fb0ae: xor rsi, rdx
    rsi = v9114;

    // 0x1804fb0b5: mov rcx, rsi
    rcx = v9127;

    // 0x1804fb0bc: mov rdi, rsi
    rdi = v9127;

    // 0x1804fb0d7: xor rax, rsi
    rax = v9167;

    // 0x1804fb0de: mov rcx, rax
    rcx = v9176;

    // 0x1804fb0e5: mov rdx, rax
    rdx = v9176;

    // 0x1804fb0f9: mov rax, qword ptr [rbp - 0x150]
    rax = v4903;

    // 0x1804fb100: or rax, qword ptr [rbp - 0x160]
    rax = v4813;

    // 0x1804fb107: mov rsi, qword ptr [rbp - 0x188]
    rsi = v4064;

    // 0x1804fb10e: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5393;

    // 0x1804fb112: or rsi, rbx
    rsi = v9232;

    // 0x1804fb115: or rsi, qword ptr [rbp - 0x168]
    rsi = v9236;

    // 0x1804fb11c: or rsi, rax
    rsi = v9243;

    // 0x1804fb12c: mov rax, qword ptr [rbp - 0x1a0]
    rax = v2983;

    // 0x1804fb133: sub rax, r8
    rax = t217;

    // 0x1804fb140: add rax, rcx
    rax = t218;

    // 0x1804fb143: imul rsi, rax
    rsi = v9278;

    // 0x1804fb147: lea rdi, [r8 + rsi]
    rdi = t219;

    // 0x1804fb14b: mov r11, rsi
    r11 = v9286;

    // 0x1804fb14e: mov r9, qword ptr [rbp - 0x38]
    r9 = v7857;

    // 0x1804fb152: sub r9, rdi
    r9 = t220;

    // 0x1804fb15f: add rsi, r9
    rsi = t221;

    // 0x1804fb162: mov r14, qword ptr [rbp - 0xc8]
    r14 = v5492;

    // 0x1804fb16d: mov r10, qword ptr [rbp - 0x78]
    r10 = v3288;

    // 0x1804fb171: mov r9, r10
    r9 = v9320;

    // 0x1804fb174: sub r9, rsi
    r9 = v9322;

    // 0x1804fb177: sub r9, r8
    r9 = t222;

    // 0x1804fb17a: sub rax, rsi
    rax = v9278;

    // 0x1804fb17d: sub rax, r11
    rax = t223;

    // 0x1804fb180: sub r9, r11
    r9 = t224;

    // 0x1804fb183: mov r11, qword ptr [rbp - 0x58]
    r11 = v5761;

    // 0x1804fb18b: sub r9, rax
    r9 = v9356;

    // 0x1804fb18e: add r9, rcx
    r9 = t225;

    // 0x1804fb191: add rsi, rdi
    rsi = v9290;

    // 0x1804fb194: add rsi, rax
    rsi = v9386;

    // 0x1804fb1a1: add rax, rsi
    rax = t226;

    // 0x1804fb1a8: add rax, r9
    rax = v9404;

    // 0x1804fb1af: mov rsi, qword ptr [rbp - 0x198]
    rsi = v2996;

    // 0x1804fb1b6: mov r8, qword ptr [rbp - 0x190]
    r8 = v3756;

    // 0x1804fb1bd: sub r8, rsi
    r8 = t227;

    // 0x1804fb1ce: imul rdi, rsi
    rdi = t228;

    // 0x1804fb1d2: mov rax, qword ptr [rbp - 0x80]
    rax = v3087;

    // 0x1804fb1d6: sub rax, rsi
    rax = t229;

    // 0x1804fb1d9: add rsi, r8
    rsi = v9435;

    // 0x1804fb1dc: sub rdi, r8
    rdi = v9453;

    // 0x1804fb1df: sub rax, r8
    rax = v9459;

    // 0x1804fb1e6: add rsi, rdi
    rsi = v9467;

    // 0x1804fb1e9: sub rax, rdi
    rax = v9483;

    // 0x1804fb1f0: add rax, rsi
    rax = v9495;

    // 0x1804fb1f7: mov r8, r11
    r8 = v9364;

    // 0x1804fb1fa: mov rcx, r11
    rcx = v9364;

    // 0x1804fb1fd: or r8, r14
    r8 = v9314;

    // 0x1804fb200: or r8, r15
    r8 = v9089;

    // 0x1804fb20d: mov rax, qword ptr [rbp - 0x1b8]
    rax = v3009;

    // 0x1804fb21c: add rsi, rax
    rsi = v9554;

    // 0x1804fb229: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v3048;

    // 0x1804fb230: imul rax, rdi
    rax = t230;

    // 0x1804fb238: add rax, rdi
    rax = v9574;

    // 0x1804fb249: mov rax, qword ptr [rbp - 0xf0]
    rax = v3061;

    // 0x1804fb258: add rdi, rax
    rdi = v9605;

    // 0x1804fb25b: mov rax, r10
    rax = v9320;

    // 0x1804fb25e: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v3074;

    // 0x1804fb265: sub rax, r8
    rax = t231;

    // 0x1804fb26c: add rax, r8
    rax = v9625;

    // 0x1804fb280: mov rax, qword ptr [rbp - 0xd0]
    rax = v2818;

    // 0x1804fb287: sub r8, rax
    r8 = v9660;

    // 0x1804fb2b1: mov rax, qword ptr [rbp - 0xe8]
    rax = v3102;

    // 0x1804fb2b8: sub rax, r10
    rax = v9699;

    // 0x1804fb2bf: add r10, rax
    r10 = v9709;

    // 0x1804fb2c2: add rax, r9
    rax = v9687;

    // 0x1804fb2c5: sub r8, rax
    r8 = v9693;

    // 0x1804fb2c8: mov r9, qword ptr [rbp - 0x20]
    r9 = v7901;

    // 0x1804fb2cc: sub r9, r10
    r9 = v9737;

    // 0x1804fb2d3: sub r8, r9
    r8 = v9729;

    // 0x1804fb2d6: mov rax, qword ptr [rbp - 0xc0]
    rax = v6242;

    // 0x1804fb2dd: sub rax, r10
    rax = v9759;

    // 0x1804fb2e0: sub rax, r9
    rax = v9761;

    // 0x1804fb2e3: add r9, r10
    r9 = v9713;

    // 0x1804fb2ea: sub rax, r8
    rax = v9769;

    // 0x1804fb2ed: add r9, r8
    r9 = v9785;

    // 0x1804fb2f4: add r9, rax
    r9 = v9805;

    // 0x1804fb31f: mov rax, qword ptr [rbp - 0xd8]
    rax = v4636;

    // 0x1804fb338: mov r9, r8
    r9 = v9857;

    // 0x1804fb34e: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2805;

    // 0x1804fb35c: mov r15, rcx
    r15 = v9882;

    // 0x1804fb363: mov r13, r10
    r13 = v9839;

    // 0x1804fb38a: mov r13, rcx
    r13 = v9882;

    // 0x1804fb38d: mov r11, rcx
    r11 = v9882;

    // 0x1804fb39e: mov r12, qword ptr [rbp - 0x1c0]
    r12 = v2673;

    // 0x1804fb3a5: mov r11, qword ptr [rbp - 0x40]
    r11 = v7806;

    // 0x1804fb3ad: mov rax, qword ptr [rbp - 0x10]
    rax = v9095;

    // 0x1804fb3b6: mov rax, qword ptr [rbp - 0x50]
    rax = v9416;

    // 0x1804fb3bf: mov rax, qword ptr [rbp - 0x80]
    rax = v9515;

    // 0x1804fb3d3: mov rax, qword ptr [rbp - 0x18]
    rax = v9584;

    // 0x1804fb3e7: mov rax, qword ptr [rbp - 0x78]
    rax = v9639;

    // 0x1804fb3f3: seta al
    rax = t232;

    // 0x1804fb3f6: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9809;

    // 0x1804fb43a: add rax, rcx
    rax = v10175;

    // 0x1804fb43d: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4969;

    // 0x1804fb448: sub r9, rax
    r9 = v9863;

    // 0x1804fb458: add r8, qword ptr [rbp - 0x158]
    r8 = v5587;

    // 0x1804fb45f: mov r9, qword ptr [rbp - 0x30]
    r9 = v5393;

    // 0x1804fb467: sub r8, rax
    r8 = v10224;

    // 0x1804fb46a: sub r8, rcx
    r8 = v10238;

    // 0x1804fb477: add rsi, r8
    rsi = t233;

    // 0x1804fb47a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2792;

    // 0x1804fb481: add rdx, rdi
    rdx = v10264;

    // 0x1804fb484: add rdx, rax
    rdx = v10266;

    // 0x1804fb487: add rdx, rcx
    rdx = v10274;

    // 0x1804fb497: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5761;

    // 0x1804fb49f: add rax, rsi
    rax = v10292;

    // 0x1804fb4aa: mov rcx, qword ptr [rbp - 0x178]
    rcx = v5000;

    // 0x1804fb4c4: mov rdx, rcx
    rdx = v10335;

    // 0x1804fb4d8: add rcx, rax
    rcx = v10357;

    // 0x1804fb4ff: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4636;

    // 0x1804fb506: mov rax, rdi
    rax = v10417;

    // 0x1804fb521: add rcx, rdi
    rcx = v10427;

    // 0x1804fb528: sub rdi, rcx
    rdi = v10423;

    // 0x1804fb535: add rdx, rdi
    rdx = v10449;

    // 0x1804fb53c: sub rdi, rdx
    rdi = v10441;

    // 0x1804fb549: add rsi, rdi
    rsi = v10471;

    // 0x1804fb562: sub rdi, rsi
    rdi = v10463;

    // 0x1804fb565: add r8, rdi
    r8 = v10485;

    // 0x1804fb56c: sub rdi, r8
    rdi = v10491;

    // 0x1804fb56f: mov r9, r8
    r9 = v10507;

    // 0x1804fb572: mov r8, rdi
    r8 = v10511;

    // 0x1804fb57f: add rdi, r8
    rdi = v10523;

    // 0x1804fb587: add rax, r13
    rax = v9974;

    // 0x1804fb58a: add rax, rcx
    rax = v10537;

    // 0x1804fb58d: add rax, rdx
    rax = v10545;

    // 0x1804fb590: add rax, rsi
    rax = v10553;

    // 0x1804fb593: add rax, r9
    rax = v10561;

    // 0x1804fb596: add rax, rdi
    rax = v10569;

    // 0x1804fb5b0: pop rbp
    rbp = v2057;

    // 0x180b1668f: mov rbp, rsp
    rbp = v10616;

    // 0x180b16699: mov rdi, r12
    rdi = v10008;

    // 0x180b166a3: mov rax, qword ptr [r12]
    rax = v10010;

    // 0x180b166ae: mov rax, qword ptr [r12 + 0x38]
    rax = v10023;

    // 0x180b166ba: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180b166c6: mov rax, qword ptr [r12 + 0x80]
    rax = v10049;

    // 0x180b166d5: mov rdx, qword ptr [r12 + 0x198]
    rdx = v10306;

    // 0x180b16716: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2247;

    // 0x180b1671e: add rax, r14
    rax = t234;

    // 0x180b16728: sub rdx, rax
    rdx = t235;

    // 0x180b16735: add rcx, rdx
    rcx = t236;

    // 0x180b16738: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x180b16748: add rcx, rax
    rcx = v10771;

    // 0x180b1674b: mov r12, qword ptr [r12 + 0xc0]
    r12 = v2398;

    // 0x180b16753: mov r10, qword ptr [rdi + 0x120]
    r10 = v10097;

    // 0x180b16761: mov rax, qword ptr [rdi + 0x138]
    rax = v2053;

    // 0x180b1676f: mov rax, qword ptr [rdi + 0x170]
    rax = v10112;

    // 0x180b1677a: mov eax, dword ptr [rdi + 0x178]
    rax = t237;

    // 0x180b167b1: mov rsi, qword ptr [rdi + 0x78]
    rsi = v10036;

    // 0x180b167b5: mov r11, qword ptr [rdi + 8]
    r11 = v2059;

    // 0x180b167b9: mov r13, qword ptr [rdi + 0xc8]
    r13 = v10073;

    // 0x180b167c0: mov rbx, qword ptr [rdi + 0xf8]
    rbx = v9615;

    // 0x180b167de: mov rdi, rax
    rdi = v10928;

    // 0x180b167e1: xor rdi, rdx
    rdi = v10930;

    // 0x180b167e8: mov rcx, rdi
    rcx = v10941;

    // 0x180b167ef: mov r8, rdi
    r8 = v10941;

    // 0x180b1680a: mov r9, rax
    r9 = v10928;

    // 0x180b1680d: xor r9, rdi
    r9 = v10981;

    // 0x180b16814: mov rcx, r9
    rcx = v10992;

    // 0x180b1681b: mov r15, r9
    r15 = v10992;

    // 0x180b16840: add rsi, rcx
    rsi = t238;

    // 0x180b1684a: xor r11, r10
    r11 = t239;

    // 0x180b16854: add r13, rcx
    r13 = t240;

    // 0x180b16872: mov r13, qword ptr [rbp - 0x38]
    r13 = v10703;

    // 0x180b1689e: mov rdi, rcx
    rdi = v11160;

    // 0x180b168ca: mov r10, rax
    r10 = v10928;

    // 0x180b168cd: xor r10, r8
    r10 = v11227;

    // 0x180b168d4: mov rcx, r10
    rcx = v11238;

    // 0x180b168db: mov r11, r10
    r11 = v11238;

    // 0x180b1691c: mov r9, rax
    r9 = v10928;

    // 0x180b1691f: mov r11, rax
    r11 = v10928;

    // 0x180b16929: xor r9, r8
    r9 = v11330;

    // 0x180b16930: mov rcx, r9
    rcx = v11354;

    // 0x180b16937: mov r10, r9
    r10 = v11354;

    // 0x180b16972: mov r9, rcx
    r9 = v11435;

    // 0x180b1697c: mov rbx, rsi
    rbx = v11179;

    // 0x180b16982: mov rcx, rax
    rcx = v11452;

    // 0x180b16985: mov r10, rax
    r10 = v11452;

    // 0x180b16988: sub rcx, rdi
    rcx = v11460;

    // 0x180b1698b: add rdi, rsi
    rdi = v11179;

    // 0x180b1698e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v10756;

    // 0x180b16a1c: mov rcx, r10
    rcx = v11462;

    // 0x180b16a1f: sub rcx, rdi
    rcx = v11636;

    // 0x180b16a22: add rdi, rbx
    rdi = v11450;

    // 0x180b16a3a: sub r14, rbx
    r14 = t241;

    // 0x180b16a3d: add r14, rcx
    r14 = t242;

    // 0x180b16a4a: add rcx, r14
    rcx = t243;

    // 0x180b16a51: mov rax, r10
    rax = v11462;

    // 0x180b16a54: mov rsi, r10
    rsi = v11462;

    // 0x180b16a57: sub rsi, rcx
    rsi = v11710;

    // 0x180b16a5a: add rcx, rbx
    rcx = v11450;

    // 0x180b16a5d: mov r14, rdx
    r14 = v11480;

    // 0x180b16a64: mov rcx, qword ptr [rsi + rcx]
    rcx = v11624;

    // 0x180b16a76: mov r10, r9
    r10 = v11446;

    // 0x180b16a79: mov rdi, rax
    rdi = v11708;

    // 0x180b16a7c: mov rdx, rax
    rdx = v11708;

    // 0x180b16a7f: sub rdi, rcx
    rdi = v11761;

    // 0x180b16a86: lea rax, [rcx + rbx]
    rax = v11450;

    // 0x180b16a8a: add rax, rdi
    rax = v11777;

    // 0x180b16ab9: sub r8, rcx
    r8 = v11837;

    // 0x180b16abc: sub r8, rdi
    r8 = v11845;

    // 0x180b16aed: mov r12, r10
    r12 = v11759;

    // 0x180b16af7: add rbx, rax
    rbx = v11450;

    // 0x180b16afe: sub rdx, rax
    rdx = v11763;

    // 0x180b16b01: mov rbx, rdx
    rbx = v11934;

    // 0x180b16b0e: mov r8, r11
    r8 = v11334;

    // 0x180b16b11: xor r8, rdi
    r8 = v11944;

    // 0x180b16b18: mov rcx, r8
    rcx = v11955;

    // 0x180b16b1f: mov rax, r8
    rax = v11955;

    // 0x180b16b3d: mov r11, qword ptr [rbp - 0x28]
    r11 = v10799;

    // 0x180b16b41: mov r10, r11
    r10 = v12004;

    // 0x180b16b44: xor r10, r8
    r10 = t244;

    // 0x180b16b47: imul r10, r8
    r10 = t245;

    // 0x180b16b4b: mov rcx, r10
    rcx = v12015;

    // 0x180b16b4e: shr rcx, 0x3c
    rcx = t246;

    // 0x180b16b52: mov rdi, r10
    rdi = v12015;

    // 0x180b16b55: shr rdi, 0x20
    rdi = t247;

    // 0x180b16b59: shr rdi, cl
    rdi = t248;

    // 0x180b16b69: xor rdi, r10
    rdi = t249;

    // 0x180b16b6c: imul rdi, r8
    rdi = t250;

    // 0x180b16b7a: mov r10, r11
    r10 = v12004;

    // 0x180b16b7d: mov r15, r11
    r15 = v12004;

    // 0x180b16b80: xor r10, r8
    r10 = t251;

    // 0x180b16b83: imul r10, r8
    r10 = t252;

    // 0x180b16b87: mov rcx, r10
    rcx = v12078;

    // 0x180b16b8a: shr rcx, 0x3c
    rcx = t253;

    // 0x180b16b8e: mov rax, r10
    rax = v12078;

    // 0x180b16b91: shr rax, 0x20
    rax = t254;

    // 0x180b16b95: shr rax, cl
    rax = t255;

    // 0x180b16b98: xor rax, r10
    rax = t256;

    // 0x180b16b9b: imul rax, r8
    rax = t257;

    // 0x180b16bb2: xor rdi, rax
    rdi = t258;

    // 0x180b16bc2: sete r11b
    r11 = t259;

    // 0x180b16bd4: mov r8, r15
    r8 = v12069;

    // 0x180b16bd7: xor r8, rdi
    r8 = t260;

    // 0x180b16bda: imul r8, rdi
    r8 = t261;

    // 0x180b16bde: mov rcx, r8
    rcx = v12175;

    // 0x180b16be1: shr rcx, 0x3c
    rcx = t262;

    // 0x180b16be5: mov r10, r8
    r10 = v12175;

    // 0x180b16be8: shr r10, 0x20
    r10 = t263;

    // 0x180b16bec: shr r10, cl
    r10 = t264;

    // 0x180b16bef: xor r10, r8
    r10 = t265;

    // 0x180b16bf2: imul r10, rdi
    r10 = t266;

    // 0x180b16bf6: xor r10, rax
    r10 = t267;

    // 0x180b16c08: sete dil
    rdi = t268;

    // 0x180b16c0c: mov ebx, edi
    rbx = t269;

    // 0x180b16c1b: mov r8, r15
    r8 = v12069;

    // 0x180b16c1e: xor r8, rdi
    r8 = t270;

    // 0x180b16c21: imul r8, rdi
    r8 = t271;

    // 0x180b16c25: mov rcx, r8
    rcx = v12262;

    // 0x180b16c28: shr rcx, 0x3c
    rcx = t272;

    // 0x180b16c2c: mov r10, r8
    r10 = v12262;

    // 0x180b16c2f: shr r10, 0x20
    r10 = t273;

    // 0x180b16c33: shr r10, cl
    r10 = t274;

    // 0x180b16c36: xor r10, r8
    r10 = t275;

    // 0x180b16c39: imul r10, rdi
    r10 = t276;

    // 0x180b16c3d: and bl, r11b
    rbx = t277;

    // 0x180b16c40: xor r10, rax
    r10 = t278;

    // 0x180b16c52: sete dil
    rdi = t279;

    // 0x180b16c56: mov r11d, edi
    r11 = t280;

    // 0x180b16c66: mov r8, r15
    r8 = v12069;

    // 0x180b16c69: xor r8, rdi
    r8 = t281;

    // 0x180b16c6c: imul r8, rdi
    r8 = t282;

    // 0x180b16c70: mov rcx, r8
    rcx = v12356;

    // 0x180b16c73: shr rcx, 0x3c
    rcx = t283;

    // 0x180b16c77: mov r10, r8
    r10 = v12356;

    // 0x180b16c7a: shr r10, 0x20
    r10 = t284;

    // 0x180b16c7e: shr r10, cl
    r10 = t285;

    // 0x180b16c81: xor r10, r8
    r10 = t286;

    // 0x180b16c84: imul r10, rdi
    r10 = t287;

    // 0x180b16c88: xor r10, rax
    r10 = t288;

    // 0x180b16c8b: sub r10, rdx
    r10 = v12396;

    // 0x180b16c98: add rdi, r10
    rdi = t289;

    // 0x180b16c9b: movzx eax, bl
    rax = t290;

    // 0x180b16c9e: and eax, r11d
    rax = t291;

    // 0x180b16ca8: imul rdi, rax
    rdi = t292;

    // 0x180b16cac: add rdi, rdx
    rdi = v12444;

    // 0x180b16cb9: mov r8, qword ptr [rbp - 0x70]
    r8 = v10852;

    // 0x180b16cbd: mov r10, r8
    r10 = v12458;

    // 0x180b16cc0: xor r10, rdx
    r10 = v12456;

    // 0x180b16cc7: mov rcx, r10
    rcx = v12469;

    // 0x180b16cce: mov rax, r10
    rax = v12469;

    // 0x180b16ce2: mov rbx, r8
    rbx = v12458;

    // 0x180b16ce5: mov r15, r8
    r15 = v12458;

    // 0x180b16ce8: xor rbx, r11
    rbx = v12498;

    // 0x180b16cef: mov rcx, rbx
    rcx = v12511;

    // 0x180b16cf6: mov r8, rbx
    r8 = v12511;

    // 0x180b16d11: mov rdx, r14
    rdx = v11728;

    // 0x180b16d24: sub r9, rdi
    r9 = t293;

    // 0x180b16d55: mov r10, r15
    r10 = v12502;

    // 0x180b16d58: mov r12, r15
    r12 = v12502;

    // 0x180b16d5b: xor r10, rax
    r10 = v12646;

    // 0x180b16d62: mov rcx, r10
    rcx = v12659;

    // 0x180b16d69: mov r11, r10
    r11 = v12659;

    // 0x180b16da0: mov r10, r12
    r10 = v12650;

    // 0x180b16da3: xor r10, rax
    r10 = v12726;

    // 0x180b16daa: mov rcx, r10
    rcx = v12737;

    // 0x180b16db1: mov r11, r10
    r11 = v12737;

    // 0x180b16df1: mov r11, r12
    r11 = v12650;

    // 0x180b16df4: xor r11, r10
    r11 = v12832;

    // 0x180b16dfb: mov rcx, r11
    rcx = v12843;

    // 0x180b16e02: mov rdx, r11
    rdx = v12843;

    // 0x180b16e0c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11779;

    // 0x180b16e10: mov r15, qword ptr [rsi + rcx]
    r15 = v11624;

    // 0x180b16e25: mov r8, rdx
    r8 = v12887;

    // 0x180b16e28: sub r8, rdi
    r8 = t294;

    // 0x180b16e2b: mov rdx, r9
    rdx = v12605;

    // 0x180b16e32: sub r8, r9
    r8 = v12907;

    // 0x180b16e3f: mov r11, r15
    r11 = v12874;

    // 0x180b16e42: xor r11, r10
    r11 = v12936;

    // 0x180b16e49: mov rcx, r11
    rcx = v12947;

    // 0x180b16e50: mov r9, r11
    r9 = v12947;

    // 0x180b16e64: add r14, r8
    r14 = t295;

    // 0x180b16e78: mov r11, r15
    r11 = v12874;

    // 0x180b16e7b: xor r11, r10
    r11 = v12997;

    // 0x180b16e82: mov rcx, r11
    rcx = v13008;

    // 0x180b16e89: mov r8, r11
    r8 = v13008;

    // 0x180b16eaa: mov r12, qword ptr [rbp - 0x40]
    r12 = v11815;

    // 0x180b16ebc: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12586;

    // 0x180b16ec0: sub rcx, rsi
    rcx = v13096;

    // 0x180b16ece: mov r13, rcx
    r13 = v13119;

    // 0x180b16ef9: mov r9, r15
    r9 = v12874;

    // 0x180b16efc: xor r9, rax
    r9 = v13171;

    // 0x180b16f03: mov rcx, r9
    rcx = v13182;

    // 0x180b16f0a: mov r10, r9
    r10 = v13182;

    // 0x180b16f30: mov r11, rcx
    r11 = v13246;

    // 0x180b16f44: mov r9, r15
    r9 = v12874;

    // 0x180b16f47: xor r9, rax
    r9 = v13261;

    // 0x180b16f4e: mov rcx, r9
    rcx = v13272;

    // 0x180b16f55: mov r10, r9
    r10 = v13272;

    // 0x180b16f92: mov r10, r15
    r10 = v12874;

    // 0x180b16f95: xor r10, rax
    r10 = v13363;

    // 0x180b16f9c: mov rcx, r10
    rcx = v13374;

    // 0x180b16fa3: mov rdx, r10
    rdx = v13374;

    // 0x180b16fbe: mov rax, rdx
    rax = v13414;

    // 0x180b16fc1: sub rax, rdi
    rax = t296;

    // 0x180b16fc4: sub rax, qword ptr [rbp - 0x18]
    rax = v13434;

    // 0x180b16fc8: sub rax, r14
    rax = v13442;

    // 0x180b16fcb: sub rax, r13
    rax = v13450;

    // 0x180b16fd8: add r8, rax
    r8 = t297;

    // 0x180b16fe5: mov r11, r15
    r11 = v12874;

    // 0x180b16fe8: xor r11, r10
    r11 = v13476;

    // 0x180b16fef: mov rcx, r11
    rcx = v13487;

    // 0x180b16ff6: mov r13, r11
    r13 = v13487;

    // 0x180b1700a: mov r9, r15
    r9 = v12874;

    // 0x180b1700d: xor r15, rdx
    r15 = v13516;

    // 0x180b17014: mov rcx, r15
    rcx = v13527;

    // 0x180b1701b: mov rax, r15
    rax = v13527;

    // 0x180b1706c: mov r11, r9
    r11 = v13518;

    // 0x180b1706f: xor r11, rdx
    r11 = v13639;

    // 0x180b17076: mov rcx, r11
    rcx = v13650;

    // 0x180b1707d: mov rbx, r11
    rbx = v13650;

    // 0x180b170b0: mov r11, r9
    r11 = v13518;

    // 0x180b170b3: mov rbx, r9
    rbx = v13518;

    // 0x180b170bd: xor r11, r13
    r11 = v13723;

    // 0x180b170c4: mov rcx, r11
    rcx = v13747;

    // 0x180b170cb: mov r15, r11
    r15 = v13747;

    // 0x180b170d5: mov rcx, qword ptr [rbp - 0x90]
    rcx = v11734;

    // 0x180b170dc: mov r9, qword ptr [rbp - 0x30]
    r9 = v11915;

    // 0x180b170e0: mov r10, qword ptr [rbp - 0xe8]
    r10 = v12122;

    // 0x180b17120: mov r11, rbx
    r11 = v13727;

    // 0x180b17123: xor r11, rdx
    r11 = v13855;

    // 0x180b1712a: mov rcx, r11
    rcx = v13866;

    // 0x180b17131: mov r15, r11
    r15 = v13866;

    // 0x180b17145: sub r15, rdi
    r15 = t298;

    // 0x180b17148: sub r15, qword ptr [rbp - 0x18]
    r15 = v13913;

    // 0x180b1714c: sub r15, r14
    r15 = v13921;

    // 0x180b1714f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v13119;

    // 0x180b17153: sub r15, rcx
    r15 = v13929;

    // 0x180b17156: sub r15, r8
    r15 = v13939;

    // 0x180b17163: add rax, r15
    rax = t299;

    // 0x180b17166: add rdi, qword ptr [rbp - 0xb0]
    rdi = t300;

    // 0x180b1716d: add rdi, qword ptr [rbp - 0xc0]
    rdi = v13965;

    // 0x180b17174: add rdi, rcx
    rdi = v13973;

    // 0x180b17177: add rdi, r8
    rdi = v13981;

    // 0x180b17185: add rdi, rax
    rdi = v13989;

    // 0x180b17188: mov rsi, qword ptr [rbp - 0x158]
    rsi = v10664;

    // 0x180b1718f: mov r8, qword ptr [rbp - 0x140]
    r8 = v10866;

    // 0x180b17196: sub rsi, r8
    rsi = t301;

    // 0x180b17199: mov rax, qword ptr [rbp - 0x68]
    rax = v13106;

    // 0x180b1719d: or rax, qword ptr [rbp - 0x80]
    rax = v12566;

    // 0x180b171a1: mov rcx, rax
    rcx = v14032;

    // 0x180b171a8: mov rax, r12
    rax = v13580;

    // 0x180b171ab: or rax, qword ptr [rbp - 0x20]
    rax = v13050;

    // 0x180b171af: mov rdx, qword ptr [rbp - 0x88]
    rdx = v12426;

    // 0x180b171b6: or rdx, rcx
    rdx = v14061;

    // 0x180b171b9: mov rcx, rdx
    rcx = v14063;

    // 0x180b171bc: or rcx, qword ptr [rbp - 0xa0]
    rcx = t302;

    // 0x180b171c3: or rcx, qword ptr [rbp - 0x98]
    rcx = t303;

    // 0x180b171ca: or rcx, qword ptr [rbp - 0xa8]
    rcx = t304;

    // 0x180b171d1: or rcx, r13
    rcx = v14086;

    // 0x180b171d4: or rcx, rax
    rcx = v14093;

    // 0x180b171d7: imul rsi, rcx
    rsi = t305;

    // 0x180b171db: add rsi, r8
    rsi = t306;

    // 0x180b171de: mov r11, rsi
    r11 = v14111;

    // 0x180b171eb: lea rsi, [r10 + rdi]
    rsi = t307;

    // 0x180b171ef: add rsi, 0x604d
    rsi = t308;

    // 0x180b171fa: mov r12, qword ptr [rbp - 0xf8]
    r12 = v10008;

    // 0x180b1720a: or rdx, rax
    rdx = v14063;

    // 0x180b1720d: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10799;

    // 0x180b17211: mov r8, qword ptr [rbp - 0x118]
    r8 = v11034;

    // 0x180b17218: add rdi, r8
    rdi = t309;

    // 0x180b1721b: mov rbx, qword ptr [rbp - 0x110]
    rbx = v11132;

    // 0x180b17222: sub rdi, rbx
    rdi = t310;

    // 0x180b17229: mov r14, qword ptr [rbp - 0x100]
    r14 = v11759;

    // 0x180b17230: mov rax, r14
    rax = v14208;

    // 0x180b17237: mov rdi, qword ptr [rbp - 0x120]
    rdi = v11053;

    // 0x180b1723e: sub rdi, rbx
    rdi = t311;

    // 0x180b17241: sub rdi, rax
    rdi = v14218;

    // 0x180b17244: imul rdi, rdx
    rdi = t312;

    // 0x180b17248: mov r15, qword ptr [rbp - 0x128]
    r15 = v11072;

    // 0x180b1724f: add r8, r15
    r8 = t313;

    // 0x180b17252: sub r8, rbx
    r8 = t314;

    // 0x180b17255: sub r8, rax
    r8 = v14248;

    // 0x180b17258: sub r8, rdi
    r8 = t315;

    // 0x180b1725b: mov r9, r8
    r9 = v14264;

    // 0x180b1725e: mov r8, qword ptr [rbp - 0x130]
    r8 = v11160;

    // 0x180b17265: add rax, r8
    rax = v14274;

    // 0x180b17268: add rax, rdi
    rax = t316;

    // 0x180b1726f: add rax, r9
    rax = v14284;

    // 0x180b17281: mov r11, qword ptr [rbp - 0x38]
    r11 = v10703;

    // 0x180b17295: mov r9, qword ptr [rbp - 0x148]
    r9 = v10826;

    // 0x180b1729c: xor rdi, r9
    rdi = t317;

    // 0x180b172ac: sub rax, rdi
    rax = t318;

    // 0x180b172b9: add r11, rax
    r11 = t319;

    // 0x180b172c0: add r11, rdi
    r11 = v14338;

    // 0x180b172c3: mov rax, qword ptr [rbp - 0x180]
    rax = v10690;

    // 0x180b172ca: sub rax, r11
    rax = t320;

    // 0x180b172cd: imul rax, rdx
    rax = t321;

    // 0x180b172d1: mov rdi, qword ptr [rbp - 0x178]
    rdi = v10839;

    // 0x180b172d8: sub rdi, r11
    rdi = t322;

    // 0x180b172db: add r11, rax
    r11 = t323;

    // 0x180b172de: sub rdi, rax
    rdi = t324;

    // 0x180b172e5: add rdi, r11
    rdi = v14408;

    // 0x180b172f0: mov rax, r14
    rax = v14208;

    // 0x180b172f3: or rax, r13
    rax = v13999;

    // 0x180b172f6: or rax, rdx
    rax = v14168;

    // 0x180b172f9: imul rax, qword ptr [rbp - 0x28]
    rax = t325;

    // 0x180b172fe: add rax, r8
    rax = t326;

    // 0x180b17309: mov rax, qword ptr [rbp - 0x150]
    rax = v11090;

    // 0x180b17310: sub rax, rbx
    rax = t327;

    // 0x180b17313: imul rax, rcx
    rax = t328;

    // 0x180b17317: add rax, r8
    rax = t329;

    // 0x180b17322: mov rax, qword ptr [rbp - 0x160]
    rax = v11109;

    // 0x180b1732c: imul rax, rcx
    rax = t330;

    // 0x180b17330: add rax, r8
    rax = t331;

    // 0x180b1733b: sub r15, r9
    r15 = t332;

    // 0x180b17342: add r15, r9
    r15 = v14336;

    // 0x180b1734d: mov rax, qword ptr [rbp - 0x108]
    rax = v10928;

    // 0x180b17354: mov r8, qword ptr [rbp - 0x90]
    r8 = v11734;

    // 0x180b1735b: sub r8, rax
    r8 = v14585;

    // 0x180b17362: add r8, rax
    r8 = v14583;

    // 0x180b17365: mov rdi, qword ptr [rbp - 0x70]
    rdi = v10852;

    // 0x180b17369: sub rdi, r8
    rdi = v14607;

    // 0x180b17370: mov r15, qword ptr [rbp - 0xb8]
    r15 = v13518;

    // 0x180b17377: mov rax, r15
    rax = v14621;

    // 0x180b1737a: sub rax, r8
    rax = v14623;

    // 0x180b1737d: add r8, rdi
    r8 = v14617;

    // 0x180b17380: sub rax, rdi
    rax = v14625;

    // 0x180b17387: add rax, r8
    rax = v14633;

    // 0x180b17392: mov r11, qword ptr [rbp - 0x188]
    r11 = v10892;

    // 0x180b173aa: mov rdi, qword ptr [rbp - 0x190]
    rdi = v10879;

    // 0x180b173c4: mov eax, dword ptr [rbp - 0x58]
    rax = t333;

    // 0x180b173c7: and al, byte ptr [rbp - 5]
    rax = t334;

    // 0x180b173ca: movzx eax, al
    rax = t335;

    // 0x180b173cd: mov r9d, dword ptr [rbp - 0x5c]
    r9 = t336;

    // 0x180b173d1: and r9d, eax
    r9 = t337;

    // 0x180b173d4: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v13246;

    // 0x180b173de: mov r8, qword ptr [rbp - 0x40]
    r8 = v11815;

    // 0x180b173fb: mov rax, qword ptr [rbp - 0x38]
    rax = v10703;

    // 0x180b17409: mov r8, qword ptr [rbp - 0xd0]
    r8 = v13626;

    // 0x180b1741a: or eax, r9d
    rax = t337;

    // 0x180b1741d: or eax, esi
    rax = t337;

    // 0x180b1741f: or rax, qword ptr [rbp - 0x98]
    rax = t338;

    // 0x180b17426: mov r11, qword ptr [rbp - 0xa8]
    r11 = v11214;

    // 0x180b17434: or r11, rax
    r11 = t339;

    // 0x180b17437: or r11, rbx
    r11 = v14862;

    // 0x180b1743a: or r11, r8
    r11 = v14869;

    // 0x180b17441: mov rax, r11
    rax = v14876;

    // 0x180b17447: add rdx, rdi
    rdx = v14883;

    // 0x180b1744a: add rax, qword ptr [rbp - 0x168]
    rax = v11515;

    // 0x180b17468: mov rax, qword ptr [rbp - 0x198]
    rax = v10905;

    // 0x180b1746f: sub rax, r15
    rax = v14940;

    // 0x180b17476: add rax, r15
    rax = v14621;

    // 0x180b17481: mov rax, qword ptr [rbp - 0x68]
    rax = v13106;

    // 0x180b1748b: mov rcx, rax
    rcx = v14982;

    // 0x180b174a2: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v12887;

    // 0x180b174af: imul rcx, rax
    rcx = v15013;

    // 0x180b174b6: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v13414;

    // 0x180b174e1: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v13580;

    // 0x180b174ec: add rdx, rax
    rdx = v15065;

    // 0x180b174f7: or r14, qword ptr [rbp - 0x88]
    r14 = v12426;

    // 0x180b17508: imul rax, r14
    rax = t340;

    // 0x180b1750c: add rax, qword ptr [rbp - 0x1a0]
    rax = t341;

    // 0x180b17513: mov rdi, qword ptr [rbp - 0x18]
    rdi = v14032;

    // 0x180b17517: or rdi, qword ptr [rbp - 0x20]
    rdi = v13050;

    // 0x180b17525: imul rcx, r14
    rcx = t342;

    // 0x180b17529: add r10, rcx
    r10 = t343;

    // 0x180b17530: sub rcx, r10
    rcx = v15130;

    // 0x180b1753d: add rdx, rcx
    rdx = t344;

    // 0x180b17544: sub rcx, rdx
    rcx = v15146;

    // 0x180b17551: add rdi, rcx
    rdi = t345;

    // 0x180b17558: add r10, rax
    r10 = v15111;

    // 0x180b1755b: add r10, rdx
    r10 = v15190;

    // 0x180b1755e: add r10, rdi
    r10 = v15198;

    // 0x180b1756b: add rax, r10
    rax = t346;

    // 0x180b1756e: add rax, qword ptr [rbp - 0x10]
    rax = t347;

    // 0x180b17579: pop rbp
    rbp = v10611;

    // 0x1803c40d8: mov rsp, r12
    rsp = v14144;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v14119;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14296;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v14428;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v9564;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v14467;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v14500;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v14533;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v14564;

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
    rax = v14653;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v14954;

    // 0x180014911: mov rdi, rdx
    rdi = v15274;

    // 0x180014914: mov rsi, rcx
    rsi = v15272;

    // 0x180014921: imul rdx, rax
    rdx = t348;

    // 0x180014925: mov r14, rdx
    r14 = v15398;

    // 0x180014928: shr r14, 0x20
    r14 = t349;

    // 0x18001492c: mov rcx, rdx
    rcx = v15398;

    // 0x18001492f: shr rcx, 0x3c
    rcx = t350;

    // 0x180014933: shr r14, cl
    r14 = t351;

    // 0x180014936: xor r14, rdx
    r14 = t352;

    // 0x180014939: imul r14, rax
    r14 = t353;

    // 0x18001493d: xor r14, rdi
    r14 = t354;

    // 0x18001494a: imul rax, r14
    rax = t355;

    // 0x180014958: xor rdx, rdi
    rdx = t356;

    // 0x18001495b: xor rdx, rax
    rdx = t357;

    // 0x180014968: imul rax, r14
    rax = t358;

    // 0x180014973: sub r8, rax
    r8 = t359;

    // 0x180014976: lea rbx, [rsp + 0x20]
    rbx = 0x7fff001fefd0;

    // 0x18001497b: mov rcx, rbx
    rcx = v15483;

    // 0x18001497e: call r8
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t360;
    *(uint8_t*)0x7fff001fee4e = t361;
    *(uint8_t*)0x7fff001fee4d = t362;
    *(uint8_t*)0x7fff001fee4c = t363;
    *(uint8_t*)0x7fff001fee4b = t364;
    *(uint8_t*)0x7fff001fee4a = t365;
    *(uint8_t*)0x7fff001fee49 = t366;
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
    *(uint8_t*)0x7fff001fee7f = t367;
    *(uint8_t*)0x7fff001fee7e = t368;
    *(uint8_t*)0x7fff001fee7d = t369;
    *(uint8_t*)0x7fff001fee7c = t370;
    *(uint8_t*)0x7fff001fee7b = t371;
    *(uint8_t*)0x7fff001fee7a = t372;
    *(uint8_t*)0x7fff001fee79 = t373;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t374;
    *(uint8_t*)0x7fff001fee26 = t375;
    *(uint8_t*)0x7fff001fee25 = t376;
    *(uint8_t*)0x7fff001fee24 = t377;
    *(uint8_t*)0x7fff001fee23 = t378;
    *(uint8_t*)0x7fff001fee22 = t379;
    *(uint8_t*)0x7fff001fee21 = t380;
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
    *(uint8_t*)0x7fff001feebf = t381;
    *(uint8_t*)0x7fff001feebe = t382;
    *(uint8_t*)0x7fff001feebd = t383;
    *(uint8_t*)0x7fff001feebc = t384;
    *(uint8_t*)0x7fff001feebb = t385;
    *(uint8_t*)0x7fff001feeba = t386;
    *(uint8_t*)0x7fff001feeb9 = t387;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t388;
    *(uint8_t*)0x7fff001feec6 = t389;
    *(uint8_t*)0x7fff001feec5 = t390;
    *(uint8_t*)0x7fff001feec4 = t391;
    *(uint8_t*)0x7fff001feec3 = t392;
    *(uint8_t*)0x7fff001feec2 = t393;
    *(uint8_t*)0x7fff001feec1 = t394;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t395;
    *(uint8_t*)0x7fff001feee6 = t396;
    *(uint8_t*)0x7fff001feee5 = t397;
    *(uint8_t*)0x7fff001feee4 = t398;
    *(uint8_t*)0x7fff001feee3 = t399;
    *(uint8_t*)0x7fff001feee2 = t400;
    *(uint8_t*)0x7fff001feee1 = t401;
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
    *(uint8_t*)0x7fff001feeff = t402;
    *(uint8_t*)0x7fff001feefe = t403;
    *(uint8_t*)0x7fff001feefd = t404;
    *(uint8_t*)0x7fff001feefc = t405;
    *(uint8_t*)0x7fff001feefb = t406;
    *(uint8_t*)0x7fff001feefa = t407;
    *(uint8_t*)0x7fff001feef9 = t408;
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
    *(uint8_t*)0x7fff001fef0f = t409;
    *(uint8_t*)0x7fff001fef0e = t410;
    *(uint8_t*)0x7fff001fef0d = t411;
    *(uint8_t*)0x7fff001fef0c = t412;
    *(uint8_t*)0x7fff001fef0b = t413;
    *(uint8_t*)0x7fff001fef0a = t414;
    *(uint8_t*)0x7fff001fef09 = t415;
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
    *(uint8_t*)0x7fff001fef37 = t416;
    *(uint8_t*)0x7fff001fef36 = t417;
    *(uint8_t*)0x7fff001fef35 = t418;
    *(uint8_t*)0x7fff001fef34 = t419;
    *(uint8_t*)0x7fff001fef33 = t420;
    *(uint8_t*)0x7fff001fef32 = t421;
    *(uint8_t*)0x7fff001fef31 = t422;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t423;
    *(uint8_t*)0x7fff001fef66 = t424;
    *(uint8_t*)0x7fff001fef65 = t425;
    *(uint8_t*)0x7fff001fef64 = t426;
    *(uint8_t*)0x7fff001fef63 = t427;
    *(uint8_t*)0x7fff001fef62 = t428;
    *(uint8_t*)0x7fff001fef61 = t429;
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
    *(uint8_t*)0x7fff001fef7f = t430;
    *(uint8_t*)0x7fff001fef7e = t431;
    *(uint8_t*)0x7fff001fef7d = t432;
    *(uint8_t*)0x7fff001fef7c = t433;
    *(uint8_t*)0x7fff001fef7b = t434;
    *(uint8_t*)0x7fff001fef7a = t435;
    *(uint8_t*)0x7fff001fef79 = t436;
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
    *(uint8_t*)0x7fff001fefbf = t437;
    *(uint8_t*)0x7fff001fefbe = t438;
    *(uint8_t*)0x7fff001fefbd = t439;
    *(uint8_t*)0x7fff001fefbc = t440;
    *(uint8_t*)0x7fff001fefbb = t441;
    *(uint8_t*)0x7fff001fefba = t442;
    *(uint8_t*)0x7fff001fefb9 = t443;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e94af: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801d79a1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801d79b2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1804f9e66: push rbp
    *(uint8_t*)0x7fff001fee37 = t437;
    *(uint8_t*)0x7fff001fee36 = t438;
    *(uint8_t*)0x7fff001fee35 = t439;
    *(uint8_t*)0x7fff001fee34 = t440;
    *(uint8_t*)0x7fff001fee33 = t441;
    *(uint8_t*)0x7fff001fee32 = t442;
    *(uint8_t*)0x7fff001fee31 = t443;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1804f9e75: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x1804f9e81: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v2805;

    // 0x1804f9e90: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v2818;

    // 0x1804f9eaf: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2842;

    // 0x1804f9ec3: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v2870;

    // 0x1804f9edf: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xd17499a3c2426e89;

    // 0x1804f9ef3: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xd17499a3c2426e8a;

    // 0x1804f9f19: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t444;
    *(uint8_t*)0x7fff001fedc6 = t445;
    *(uint8_t*)0x7fff001fedc5 = t446;
    *(uint8_t*)0x7fff001fedc4 = t447;
    *(uint8_t*)0x7fff001fedc3 = t448;
    *(uint8_t*)0x7fff001fedc2 = t449;
    *(uint8_t*)0x7fff001fedc1 = t450;
    *(uint64_t*)0x7fff001fedc0 = v2970;

    // 0x1804f9f22: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t451;
    *(uint8_t*)0x7fff001fec96 = t452;
    *(uint8_t*)0x7fff001fec95 = t453;
    *(uint8_t*)0x7fff001fec94 = t454;
    *(uint8_t*)0x7fff001fec93 = t455;
    *(uint8_t*)0x7fff001fec92 = t456;
    *(uint8_t*)0x7fff001fec91 = t457;
    *(uint64_t*)0x7fff001fec90 = v2983;

    // 0x1804f9f31: mov qword ptr [rbp - 0x198], r11
    *(uint8_t*)0x7fff001fec9f = t458;
    *(uint8_t*)0x7fff001fec9e = t459;
    *(uint8_t*)0x7fff001fec9d = t460;
    *(uint8_t*)0x7fff001fec9c = t461;
    *(uint8_t*)0x7fff001fec9b = t462;
    *(uint8_t*)0x7fff001fec9a = t463;
    *(uint8_t*)0x7fff001fec99 = t464;
    *(uint64_t*)0x7fff001fec98 = v2996;

    // 0x1804f9f40: mov qword ptr [rbp - 0x1b8], rcx
    *(uint64_t*)0x7fff001fec78 = v3009;

    // 0x1804f9f4f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t465;
    *(uint8_t*)0x7fff001fede6 = t466;
    *(uint8_t*)0x7fff001fede5 = t467;
    *(uint8_t*)0x7fff001fede4 = t468;
    *(uint8_t*)0x7fff001fede3 = t469;
    *(uint8_t*)0x7fff001fede2 = t470;
    *(uint8_t*)0x7fff001fede1 = t471;
    *(uint64_t*)0x7fff001fede0 = v3022;

    // 0x1804f9f5b: mov qword ptr [rbp - 0x170], r10
    *(uint64_t*)0x7fff001fecc0 = v3035;

    // 0x1804f9f6a: mov qword ptr [rbp - 0x1b0], r9
    *(uint8_t*)0x7fff001fec87 = t472;
    *(uint8_t*)0x7fff001fec86 = t473;
    *(uint8_t*)0x7fff001fec85 = t474;
    *(uint8_t*)0x7fff001fec84 = t475;
    *(uint8_t*)0x7fff001fec83 = t476;
    *(uint8_t*)0x7fff001fec82 = t477;
    *(uint8_t*)0x7fff001fec81 = t478;
    *(uint64_t*)0x7fff001fec80 = v3048;

    // 0x1804f9f79: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3061;

    // 0x1804f9f88: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t479;
    *(uint8_t*)0x7fff001fec8e = t480;
    *(uint8_t*)0x7fff001fec8d = t481;
    *(uint8_t*)0x7fff001fec8c = t482;
    *(uint8_t*)0x7fff001fec8b = t483;
    *(uint8_t*)0x7fff001fec8a = t484;
    *(uint8_t*)0x7fff001fec89 = t485;
    *(uint64_t*)0x7fff001fec88 = v3074;

    // 0x1804f9f97: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t486;
    *(uint8_t*)0x7fff001fedb6 = t487;
    *(uint8_t*)0x7fff001fedb5 = t488;
    *(uint8_t*)0x7fff001fedb4 = t489;
    *(uint8_t*)0x7fff001fedb3 = t490;
    *(uint8_t*)0x7fff001fedb2 = t491;
    *(uint8_t*)0x7fff001fedb1 = t492;
    *(uint64_t*)0x7fff001fedb0 = v3087;

    // 0x1804f9fa4: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v3102;

    // 0x1804f9fb8: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2831;

    // 0x1804f9fc2: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3115;

    // 0x1804fa017: mov r11d, r10d
    *(bytes<0>*)<sym> = t493;

    // 0x1804fa01a: and r11d, r9d
    *(bytes<0>*)<sym> = t494;

    // 0x1804fa01d: add r11d, r11d
    *(bytes<0>*)<sym> = t495;

    // 0x1804fa020: lea esi, [r10 + r9]
    *(bytes<0>*)<sym> = t496;

    // 0x1804fa026: sub esi, r11d
    *(bytes<0>*)<sym> = t497;

    // 0x1804fa029: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t498;
    *(uint8_t*)0x7fff001fee0e = t499;
    *(uint8_t*)0x7fff001fee0d = t500;
    *(uint8_t*)0x7fff001fee0c = t501;
    *(uint8_t*)0x7fff001fee0b = t502;
    *(uint8_t*)0x7fff001fee0a = t503;
    *(uint8_t*)0x7fff001fee09 = t504;
    *(uint64_t*)0x7fff001fee08 = v3243;

    // 0x1804fa03b: and r11d, r14d
    *(bytes<0>*)<sym> = t505;

    // 0x1804fa041: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t506;
    *(uint8_t*)0x7fff001fedbe = t507;
    *(uint8_t*)0x7fff001fedbd = t508;
    *(uint8_t*)0x7fff001fedbc = t509;
    *(uint8_t*)0x7fff001fedbb = t510;
    *(uint8_t*)0x7fff001fedba = t511;
    *(uint8_t*)0x7fff001fedb9 = t512;
    *(uint64_t*)0x7fff001fedb8 = v3288;

    // 0x1804fa045: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v2934;

    // 0x1804fa051: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3321;

    // 0x1804fa05a: mov r14d, r9d
    *(bytes<0>*)<sym> = t513;

    // 0x1804fa05d: and r14d, ecx
    *(bytes<0>*)<sym> = t514;

    // 0x1804fa060: and eax, ecx
    *(bytes<0>*)<sym> = t515;

    // 0x1804fa062: and esi, ecx
    *(bytes<0>*)<sym> = t516;

    // 0x1804fa077: lea ecx, [r15 + r13]
    *(bytes<0>*)<sym> = t517;

    // 0x1804fa07b: and r13d, edx
    *(bytes<0>*)<sym> = t518;

    // 0x1804fa07e: mov qword ptr [rbp - 0x1c0], r12
    *(uint64_t*)0x7fff001fec70 = v2673;

    // 0x1804fa088: cmp r14d, eax
    *(bytes<0>*)<sym> = t519;

    // 0x1804fa092: cmp esi, eax
    *(bytes<0>*)<sym> = t520;

    // 0x1804fa098: mov qword ptr [rbx + r8], r10
    *(uint8_t*)0x7fff001fec67 = t521;
    *(uint8_t*)0x7fff001fec66 = t522;
    *(uint8_t*)0x7fff001fec65 = t523;
    *(uint8_t*)0x7fff001fec64 = t524;
    *(uint8_t*)0x7fff001fec63 = t525;
    *(uint8_t*)0x7fff001fec62 = t526;
    *(uint8_t*)0x7fff001fec61 = t527;
    *(uint64_t*)0x7fff001fec60 = v3205;

    // 0x1804fa09c: add ecx, r12d
    *(bytes<0>*)<sym> = t528;

    // 0x1804fa0a1: sub ecx, r11d
    *(bytes<0>*)<sym> = t529;

    // 0x1804fa0a4: sub ecx, r14d
    *(bytes<0>*)<sym> = t530;

    // 0x1804fa0aa: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t531;
    *(uint8_t*)0x7fff001fee16 = t532;
    *(uint8_t*)0x7fff001fee15 = t533;
    *(uint8_t*)0x7fff001fee14 = t534;
    *(uint8_t*)0x7fff001fee13 = t535;
    *(uint8_t*)0x7fff001fee12 = t536;
    *(uint8_t*)0x7fff001fee11 = t537;
    *(uint64_t*)0x7fff001fee10 = v3473;

    // 0x1804fa0c3: and r10d, r9d
    *(bytes<0>*)<sym> = t538;

    // 0x1804fa0cb: and ebx, eax
    *(bytes<0>*)<sym> = t539;

    // 0x1804fa0cd: and ecx, eax
    *(bytes<0>*)<sym> = t540;

    // 0x1804fa0d9: cmp r13d, ebx
    *(bytes<0>*)<sym> = t541;

    // 0x1804fa0df: add r15d, r12d
    *(bytes<0>*)<sym> = t542;

    // 0x1804fa0e5: test r15d, 0x1ffffff
    *(bytes<0>*)<sym> = t543;

    // 0x1804fa0f0: and r9d, r12d
    *(bytes<0>*)<sym> = t544;

    // 0x1804fa0f3: or r9d, eax
    *(bytes<0>*)<sym> = t545;

    // 0x1804fa0f8: cmp ecx, ebx
    *(bytes<0>*)<sym> = t546;

    // 0x1804fa0fd: add r11d, r14d
    *(bytes<0>*)<sym> = t547;

    // 0x1804fa100: neg r11d
    *(bytes<0>*)<sym> = t548;

    // 0x1804fa105: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = t549;

    // 0x1804fa10f: and ecx, r14d
    *(bytes<0>*)<sym> = t550;

    // 0x1804fa112: or ecx, eax
    *(bytes<0>*)<sym> = t551;

    // 0x1804fa114: add ecx, r10d
    *(bytes<0>*)<sym> = t552;

    // 0x1804fa117: add edi, r8d
    *(bytes<0>*)<sym> = t553;

    // 0x1804fa11a: add edi, r9d
    *(bytes<0>*)<sym> = t554;

    // 0x1804fa11d: sub edi, ecx
    *(bytes<0>*)<sym> = t555;

    // 0x1804fa11f: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t556;
    *(uint8_t*)0x7fff001fecee = t557;
    *(uint8_t*)0x7fff001feced = t558;
    *(uint8_t*)0x7fff001fecec = t559;
    *(uint8_t*)0x7fff001feceb = t560;
    *(uint8_t*)0x7fff001fecea = t561;
    *(uint8_t*)0x7fff001fece9 = t562;
    *(uint64_t*)0x7fff001fece8 = v3719;

    // 0x1804fa148: mov qword ptr [rax + rsi], rdx
    *(uint8_t*)0x7fff001fec67 = t563;
    *(uint8_t*)0x7fff001fec66 = t564;
    *(uint8_t*)0x7fff001fec65 = t565;
    *(uint8_t*)0x7fff001fec64 = t566;
    *(uint8_t*)0x7fff001fec63 = t567;
    *(uint8_t*)0x7fff001fec62 = t568;
    *(uint8_t*)0x7fff001fec61 = t569;
    *(uint64_t*)0x7fff001fec60 = v3756;

    // 0x1804fa14c: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t563;
    *(uint8_t*)0x7fff001feca6 = t564;
    *(uint8_t*)0x7fff001feca5 = t565;
    *(uint8_t*)0x7fff001feca4 = t566;
    *(uint8_t*)0x7fff001feca3 = t567;
    *(uint8_t*)0x7fff001feca2 = t568;
    *(uint8_t*)0x7fff001feca1 = t569;
    *(uint64_t*)0x7fff001feca0 = v3756;

    // 0x1804fa17d: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x7fff001fec67 = t563;
    *(uint8_t*)0x7fff001fec66 = t564;
    *(uint8_t*)0x7fff001fec65 = t565;
    *(uint8_t*)0x7fff001fec64 = t566;
    *(uint8_t*)0x7fff001fec63 = t567;
    *(uint8_t*)0x7fff001fec62 = t568;
    *(uint8_t*)0x7fff001fec61 = t569;
    *(uint64_t*)0x7fff001fec60 = v3756;

    // 0x1804fa269: mov qword ptr [rbp - 0x188], rax
    *(uint64_t*)0x7fff001feca8 = v4064;

    // 0x1804fa2b4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7d0a0ddfac678b00;

    // 0x1804fa2c4: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4174;

    // 0x1804fa45b: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v4648;

    // 0x1804fa465: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v4636;

    // 0x1804fa47d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804fa484: mov qword ptr [rbp - 0x168], rdi
    *(uint64_t*)0x7fff001fecc8 = v4707;

    // 0x1804fa4d3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804fa4da: mov qword ptr [rbp - 0x160], r8
    *(uint64_t*)0x7fff001fecd0 = v4813;

    // 0x1804fa521: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804fa528: mov qword ptr [rbp - 0x150], r8
    *(uint64_t*)0x7fff001fece0 = v4903;

    // 0x1804fa567: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v4969;

    // 0x1804fa578: mov qword ptr [rbp - 0x178], r10
    *(uint64_t*)0x7fff001fecb8 = v5000;

    // 0x1804fa5b1: mov qword ptr [rbp - 0x180], rdi
    *(uint64_t*)0x7fff001fecb0 = v5069;

    // 0x1804fa6c8: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fed00 = v5376;

    // 0x1804fa6d6: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v5393;

    // 0x1804fa6f1: mov qword ptr [rbp - 0x128], rsi
    *(uint64_t*)0x7fff001fed08 = v5437;

    // 0x1804fa705: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v5463;

    // 0x1804fa719: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v5492;

    // 0x1804fa724: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v5505;

    // 0x1804fa761: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = t570;
    *(uint8_t*)0x7fff001fecde = t571;
    *(uint8_t*)0x7fff001fecdd = t572;
    *(uint8_t*)0x7fff001fecdc = t573;
    *(uint8_t*)0x7fff001fecdb = t574;
    *(uint8_t*)0x7fff001fecda = t575;
    *(uint8_t*)0x7fff001fecd9 = t576;
    *(uint64_t*)0x7fff001fecd8 = v5587;

    // 0x1804fa79d: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t577;
    *(uint8_t*)0x7fff001fed8e = t578;
    *(uint8_t*)0x7fff001fed8d = t579;
    *(uint8_t*)0x7fff001fed8c = t580;
    *(uint8_t*)0x7fff001fed8b = t581;
    *(uint8_t*)0x7fff001fed8a = t582;
    *(uint8_t*)0x7fff001fed89 = t583;
    *(uint64_t*)0x7fff001fed88 = v5642;

    // 0x1804fa7ae: mov qword ptr [rbp - 0x140], r13
    *(uint64_t*)0x7fff001fecf0 = v4523;

    // 0x1804fa7c3: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t584;
    *(uint8_t*)0x7fff001fee1e = t585;
    *(uint8_t*)0x7fff001fee1d = t586;
    *(uint8_t*)0x7fff001fee1c = t587;
    *(uint8_t*)0x7fff001fee1b = t588;
    *(uint8_t*)0x7fff001fee1a = t589;
    *(uint8_t*)0x7fff001fee19 = t590;
    *(uint64_t*)0x7fff001fee18 = v5611;

    // 0x1804fa7d7: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v5742;

    // 0x1804fa7de: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v5761;

    // 0x1804fa7ea: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v5781;

    // 0x1804fa802: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v5818;

    // 0x1804fa843: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t591;
    *(uint8_t*)0x7fff001fed7e = t592;
    *(uint8_t*)0x7fff001fed7d = t593;
    *(uint8_t*)0x7fff001fed7c = t594;
    *(uint8_t*)0x7fff001fed7b = t595;
    *(uint8_t*)0x7fff001fed7a = t596;
    *(uint8_t*)0x7fff001fed79 = t597;
    *(uint64_t*)0x7fff001fed78 = v5888;

    // 0x1804fa855: cmp r11, rcx
    *(bytes<0>*)<sym> = v5629;

    // 0x1804fa868: cmp r14, rcx
    *(bytes<0>*)<sym> = v5844;

    // 0x1804fa879: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v5984;

    // 0x1804fa88e: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v6022;

    // 0x1804fa89a: cmp al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804fa89f: cmp cl, al
    *(bytes<0>*)<sym> = 0xf9;

    // 0x1804fa8b6: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804fa8c5: cmp dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804fa8ce: cmp r8b, dil
    *(bytes<0>*)<sym> = 0xf9;

    // 0x1804fa8e9: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v5974;

    // 0x1804fa8f7: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v6242;

    // 0x1804fa93a: mov qword ptr [rbp - 0x118], r14
    *(uint64_t*)0x7fff001fed18 = v6350;

    // 0x1804fa94e: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v6332;

    // 0x1804fa957: mov dword ptr [rbp - 0x9c], edi
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1804fa967: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v6413;

    // 0x1804fa97a: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804fa97f: mov dword ptr [rbp - 0x94], ebx
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x1804fa987: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804fa98d: mov dword ptr [rbp - 0x98], eax
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1804fa9f9: mov dword ptr [rbp - 0x8c], edi
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x1804faa2b: and eax, r13d
    *(bytes<0>*)<sym> = t516;

    // 0x1804faa2e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t598;
    *(uint8_t*)0x7fff001fee0e = t599;
    *(uint8_t*)0x7fff001fee0d = t600;
    *(uint8_t*)0x7fff001fee0c = t601;
    *(uint8_t*)0x7fff001fee0b = t602;
    *(uint8_t*)0x7fff001fee0a = t603;
    *(uint8_t*)0x7fff001fee09 = t604;
    *(uint64_t*)0x7fff001fee08 = v6695;

    // 0x1804faa35: cmp r10d, eax
    *(bytes<0>*)<sym> = t605;

    // 0x1804faa40: add eax, r13d
    *(bytes<0>*)<sym> = t606;

    // 0x1804faa43: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t607;
    *(uint8_t*)0x7fff001fee16 = t608;
    *(uint8_t*)0x7fff001fee15 = t609;
    *(uint8_t*)0x7fff001fee14 = t610;
    *(uint8_t*)0x7fff001fee13 = t611;
    *(uint8_t*)0x7fff001fee12 = t612;
    *(uint8_t*)0x7fff001fee11 = t613;
    *(uint64_t*)0x7fff001fee10 = v6733;

    // 0x1804faa49: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804faa4f: mov dword ptr [rbp - 0x90], eax
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1804faa79: cmp r12, r11
    *(bytes<0>*)<sym> = v6556;

    // 0x1804faa80: cmp rdx, r11
    *(bytes<0>*)<sym> = v6662;

    // 0x1804faa9a: mov dword ptr [rbp - 0xa0], ecx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1804faaab: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v6903;

    // 0x1804faabf: cmp dword ptr [rbp - 0x9c], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804faadd: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804faaef: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804fab05: test r15d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804fab64: and esi, ecx
    *(bytes<0>*)<sym> = t614;

    // 0x1804fab6b: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t614;

    // 0x1804fab76: and edi, r13d
    *(bytes<0>*)<sym> = t615;

    // 0x1804fab7b: cmp eax, esi
    *(bytes<0>*)<sym> = t616;

    // 0x1804fab80: or ecx, edi
    *(bytes<0>*)<sym> = t617;

    // 0x1804fab86: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804fab96: add ecx, dword ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = t618;

    // 0x1804fac71: cmp r9, rcx
    *(bytes<0>*)<sym> = t619;

    // 0x1804facb3: cmp r9, rcx
    *(bytes<0>*)<sym> = t620;

    // 0x1804facf6: cmp r9, rax
    *(bytes<0>*)<sym> = t621;

    // 0x1804fad0a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7730;

    // 0x1804fad45: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7806;

    // 0x1804fad7e: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v7857;

    // 0x1804fad96: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7901;

    // 0x1804fadae: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd3 = 0xbe;
    *(uint8_t*)0x7fff001fedd2 = 0xab;
    *(uint8_t*)0x7fff001fedd1 = 0xe8;
    *(uint64_t*)0x7fff001fedd0 = v7932;

    // 0x1804fadc7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7964;

    // 0x1804fae07: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t622;
    *(uint8_t*)0x7fff001fedc6 = t623;
    *(uint8_t*)0x7fff001fedc5 = t624;
    *(uint8_t*)0x7fff001fedc4 = t625;
    *(uint8_t*)0x7fff001fedc3 = t626;
    *(uint8_t*)0x7fff001fedc2 = t627;
    *(uint8_t*)0x7fff001fedc1 = t628;
    *(uint64_t*)0x7fff001fedc0 = v8049;

    // 0x1804fae0b: xor eax, esi
    *(bytes<0>*)<sym> = t629;

    // 0x1804fae0d: imul edx, eax
    *(bytes<0>*)<sym> = t630;

    // 0x1804fae35: xor edi, esi
    *(bytes<0>*)<sym> = t631;

    // 0x1804fae37: imul eax, edi
    *(bytes<0>*)<sym> = t632;

    // 0x1804fae3a: xor eax, edx
    *(bytes<0>*)<sym> = t633;

    // 0x1804fae4b: lea esi, [rcx + rdx]
    *(bytes<0>*)<sym> = t634;

    // 0x1804fae56: mov r14d, ecx
    *(bytes<0>*)<sym> = t634;

    // 0x1804fae64: mov r10d, ecx
    *(bytes<0>*)<sym> = t635;

    // 0x1804fae72: lea edx, [rcx + rdi]
    *(bytes<0>*)<sym> = t635;

    // 0x1804fae78: cmp r14b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804fae83: cmp sil, r9b
    *(bytes<0>*)<sym> = t636;

    // 0x1804fae8d: mov r15d, edx
    *(bytes<0>*)<sym> = t637;

    // 0x1804fae95: mov r12d, edx
    *(bytes<0>*)<sym> = t638;

    // 0x1804faea6: cmp r10b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804faeba: cmp r12b, r15b
    *(bytes<0>*)<sym> = t639;

    // 0x1804faec6: test cl, 7
    *(bytes<0>*)<sym> = t640;

    // 0x1804faeea: mov ecx, eax
    *(bytes<0>*)<sym> = t641;

    // 0x1804faeef: mov ecx, edx
    *(bytes<0>*)<sym> = t642;

    // 0x1804faf3f: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804faf48: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804faf58: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1804fafdb: cmp r13, rax
    *(bytes<0>*)<sym> = v8679;

    // 0x1804fafe2: cmp rdx, rax
    *(bytes<0>*)<sym> = v8740;

    // 0x1804fb002: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804fb014: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804fb026: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804fb034: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804fb096: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t643;
    *(uint8_t*)0x7fff001fee26 = t644;
    *(uint8_t*)0x7fff001fee25 = t645;
    *(uint8_t*)0x7fff001fee24 = t646;
    *(uint8_t*)0x7fff001fee23 = t647;
    *(uint8_t*)0x7fff001fee22 = t648;
    *(uint8_t*)0x7fff001fee21 = t649;
    *(uint64_t*)0x7fff001fee20 = v9095;

    // 0x1804fb1ab: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t650;
    *(uint8_t*)0x7fff001fede6 = t651;
    *(uint8_t*)0x7fff001fede5 = t652;
    *(uint8_t*)0x7fff001fede4 = t653;
    *(uint8_t*)0x7fff001fede3 = t654;
    *(uint8_t*)0x7fff001fede2 = t655;
    *(uint8_t*)0x7fff001fede1 = t656;
    *(uint64_t*)0x7fff001fede0 = v9416;

    // 0x1804fb1f3: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t657;
    *(uint8_t*)0x7fff001fedb6 = t658;
    *(uint8_t*)0x7fff001fedb5 = t659;
    *(uint8_t*)0x7fff001fedb4 = t660;
    *(uint8_t*)0x7fff001fedb3 = t661;
    *(uint8_t*)0x7fff001fedb2 = t662;
    *(uint8_t*)0x7fff001fedb1 = t663;
    *(uint64_t*)0x7fff001fedb0 = v9515;

    // 0x1804fb23b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t664;
    *(uint8_t*)0x7fff001fee1e = t665;
    *(uint8_t*)0x7fff001fee1d = t666;
    *(uint8_t*)0x7fff001fee1c = t667;
    *(uint8_t*)0x7fff001fee1b = t668;
    *(uint8_t*)0x7fff001fee1a = t669;
    *(uint8_t*)0x7fff001fee19 = t670;
    *(uint64_t*)0x7fff001fee18 = v9584;

    // 0x1804fb26f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t671;
    *(uint8_t*)0x7fff001fedbe = t672;
    *(uint8_t*)0x7fff001fedbd = t673;
    *(uint8_t*)0x7fff001fedbc = t674;
    *(uint8_t*)0x7fff001fedbb = t675;
    *(uint8_t*)0x7fff001fedba = t676;
    *(uint8_t*)0x7fff001fedb9 = t677;
    *(uint64_t*)0x7fff001fedb8 = v9639;

    // 0x1804fb2f7: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v9809;

    // 0x1804fb373: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x4997;

    // 0x1804fb39b: cmp eax, r12d
    *(bytes<0>*)<sym> = 0xfffffffd;

    // 0x1804fb3a9: mov qword ptr [r12], r11
    *(uint64_t*)0x7fff001fee40 = v10010;

    // 0x1804fb3b1: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t678;
    *(uint8_t*)0x7fff001fee7e = t679;
    *(uint8_t*)0x7fff001fee7d = t680;
    *(uint8_t*)0x7fff001fee7c = t681;
    *(uint8_t*)0x7fff001fee7b = t682;
    *(uint8_t*)0x7fff001fee7a = t683;
    *(uint8_t*)0x7fff001fee79 = t684;
    *(uint64_t*)0x7fff001fee78 = v10023;

    // 0x1804fb3ba: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t685;
    *(uint8_t*)0x7fff001feebe = t686;
    *(uint8_t*)0x7fff001feebd = t687;
    *(uint8_t*)0x7fff001feebc = t688;
    *(uint8_t*)0x7fff001feebb = t689;
    *(uint8_t*)0x7fff001feeba = t690;
    *(uint8_t*)0x7fff001feeb9 = t691;
    *(uint64_t*)0x7fff001feeb8 = v10036;

    // 0x1804fb3c3: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t692;
    *(uint8_t*)0x7fff001feec6 = t693;
    *(uint8_t*)0x7fff001feec5 = t694;
    *(uint8_t*)0x7fff001feec4 = t695;
    *(uint8_t*)0x7fff001feec3 = t696;
    *(uint8_t*)0x7fff001feec2 = t697;
    *(uint8_t*)0x7fff001feec1 = t698;
    *(uint64_t*)0x7fff001feec0 = v10049;

    // 0x1804fb3cb: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v9564;

    // 0x1804fb3d7: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t699;
    *(uint8_t*)0x7fff001fef0e = t700;
    *(uint8_t*)0x7fff001fef0d = t701;
    *(uint8_t*)0x7fff001fef0c = t702;
    *(uint8_t*)0x7fff001fef0b = t703;
    *(uint8_t*)0x7fff001fef0a = t704;
    *(uint8_t*)0x7fff001fef09 = t705;
    *(uint64_t*)0x7fff001fef08 = v10073;

    // 0x1804fb3df: mov qword ptr [r12 + 0xf8], rdi
    *(uint64_t*)0x7fff001fef38 = v9615;

    // 0x1804fb3eb: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t706;
    *(uint8_t*)0x7fff001fef66 = t707;
    *(uint8_t*)0x7fff001fef65 = t708;
    *(uint8_t*)0x7fff001fef64 = t709;
    *(uint8_t*)0x7fff001fef63 = t710;
    *(uint8_t*)0x7fff001fef62 = t711;
    *(uint8_t*)0x7fff001fef61 = t712;
    *(uint64_t*)0x7fff001fef60 = v10097;

    // 0x1804fb3fa: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v10112;

    // 0x1804fb402: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x3;

    // 0x1804fb4a2: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10306;

    // 0x1804fb4db: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10369;

    // 0x1804fb4f7: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v10398;

    // 0x180b1668e: push rbp
    *(uint8_t*)0x7fff001fee37 = t713;
    *(uint8_t*)0x7fff001fee36 = t714;
    *(uint8_t*)0x7fff001fee35 = t715;
    *(uint8_t*)0x7fff001fee34 = t716;
    *(uint8_t*)0x7fff001fee33 = t717;
    *(uint8_t*)0x7fff001fee32 = t718;
    *(uint8_t*)0x7fff001fee31 = t719;
    *(uint64_t*)0x7fff001fee30 = v10611;

    // 0x180b1669c: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v10008;

    // 0x180b166a7: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x7b;
    *(uint8_t*)0x7fff001fed86 = 0x3;
    *(uint8_t*)0x7fff001fed85 = 0xa2;
    *(uint8_t*)0x7fff001fed84 = 0xbd;
    *(uint8_t*)0x7fff001fed83 = 0x3;
    *(uint8_t*)0x7fff001fed82 = 0xab;
    *(uint8_t*)0x7fff001fed81 = 0xea;
    *(uint64_t*)0x7fff001fed80 = v10651;

    // 0x180b166b3: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t720;
    *(uint8_t*)0x7fff001fecde = t721;
    *(uint8_t*)0x7fff001fecdd = t722;
    *(uint8_t*)0x7fff001fecdc = t723;
    *(uint8_t*)0x7fff001fecdb = t724;
    *(uint8_t*)0x7fff001fecda = t725;
    *(uint8_t*)0x7fff001fecd9 = t726;
    *(uint64_t*)0x7fff001fecd8 = v10664;

    // 0x180b166bf: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x7f;
    *(uint8_t*)0x7fff001fec92 = 0xff;
    *(uint8_t*)0x7fff001fec91 = 0xb6;
    *(uint64_t*)0x7fff001fec90 = v10677;

    // 0x180b166ce: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t727;
    *(uint8_t*)0x7fff001fecb6 = t728;
    *(uint8_t*)0x7fff001fecb5 = t729;
    *(uint8_t*)0x7fff001fecb4 = t730;
    *(uint8_t*)0x7fff001fecb3 = t731;
    *(uint8_t*)0x7fff001fecb2 = t732;
    *(uint8_t*)0x7fff001fecb1 = t733;
    *(uint64_t*)0x7fff001fecb0 = v10690;

    // 0x180b166dd: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x5f;
    *(uint8_t*)0x7fff001fedfe = 0xbf;
    *(uint8_t*)0x7fff001fedfd = 0x9f;
    *(uint8_t*)0x7fff001fedfc = 0xa1;
    *(uint8_t*)0x7fff001fedfb = 0x78;
    *(uint8_t*)0x7fff001fedfa = 0xeb;
    *(uint8_t*)0x7fff001fedf9 = 0x7d;
    *(uint64_t*)0x7fff001fedf8 = v10703;

    // 0x180b166f8: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xd79a08e9c07f12b1;

    // 0x180b166fb: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x180b1670b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xd79a08e9c07f12b2;

    // 0x180b16712: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10756;

    // 0x180b16740: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t734;
    *(uint8_t*)0x7fff001fee0e = t735;
    *(uint8_t*)0x7fff001fee0d = t736;
    *(uint8_t*)0x7fff001fee0c = t737;
    *(uint8_t*)0x7fff001fee0b = t738;
    *(uint8_t*)0x7fff001fee0a = t739;
    *(uint8_t*)0x7fff001fee09 = t740;
    *(uint64_t*)0x7fff001fee08 = v10799;

    // 0x180b1675a: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t741;
    *(uint8_t*)0x7fff001fecee = t742;
    *(uint8_t*)0x7fff001feced = t743;
    *(uint8_t*)0x7fff001fecec = t744;
    *(uint8_t*)0x7fff001feceb = t745;
    *(uint8_t*)0x7fff001fecea = t746;
    *(uint8_t*)0x7fff001fece9 = t747;
    *(uint64_t*)0x7fff001fece8 = v10826;

    // 0x180b16768: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t748;
    *(uint8_t*)0x7fff001fecbe = t749;
    *(uint8_t*)0x7fff001fecbd = t750;
    *(uint8_t*)0x7fff001fecbc = t751;
    *(uint8_t*)0x7fff001fecbb = t752;
    *(uint8_t*)0x7fff001fecba = t753;
    *(uint8_t*)0x7fff001fecb9 = t754;
    *(uint64_t*)0x7fff001fecb8 = v10839;

    // 0x180b16776: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10852;

    // 0x180b1677a: mov eax, dword ptr [rdi + 0x178]
    *(bytes<0>*)<sym> = t755;

    // 0x180b16780: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t756;
    *(uint8_t*)0x7fff001fecf6 = t757;
    *(uint8_t*)0x7fff001fecf5 = t758;
    *(uint8_t*)0x7fff001fecf4 = t759;
    *(uint8_t*)0x7fff001fecf3 = t441;
    *(uint8_t*)0x7fff001fecf2 = t442;
    *(uint8_t*)0x7fff001fecf1 = t443;
    *(uint64_t*)0x7fff001fecf0 = v10866;

    // 0x180b1678e: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v10879;

    // 0x180b1679c: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v10892;

    // 0x180b167aa: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v10905;

    // 0x180b16839: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x70;
    *(uint8_t*)0x7fff001fed1e = 0x26;
    *(uint8_t*)0x7fff001fed1d = 0x61;
    *(uint8_t*)0x7fff001fed1c = 0xbd;
    *(uint8_t*)0x7fff001fed1b = 0xeb;
    *(uint8_t*)0x7fff001fed1a = 0xeb;
    *(uint8_t*)0x7fff001fed19 = 0x14;
    *(uint64_t*)0x7fff001fed18 = v11034;

    // 0x180b16843: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t760;
    *(uint8_t*)0x7fff001fed16 = t761;
    *(uint8_t*)0x7fff001fed15 = t762;
    *(uint8_t*)0x7fff001fed14 = t763;
    *(uint8_t*)0x7fff001fed13 = t764;
    *(uint8_t*)0x7fff001fed12 = t765;
    *(uint8_t*)0x7fff001fed11 = t766;
    *(uint64_t*)0x7fff001fed10 = v11053;

    // 0x180b1684d: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t767;
    *(uint8_t*)0x7fff001fed0e = t768;
    *(uint8_t*)0x7fff001fed0d = t769;
    *(uint8_t*)0x7fff001fed0c = t770;
    *(uint8_t*)0x7fff001fed0b = t771;
    *(uint8_t*)0x7fff001fed0a = t772;
    *(uint8_t*)0x7fff001fed09 = t773;
    *(uint64_t*)0x7fff001fed08 = v11072;

    // 0x180b16857: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = t774;
    *(uint8_t*)0x7fff001fece6 = t775;
    *(uint8_t*)0x7fff001fece5 = t776;
    *(uint8_t*)0x7fff001fece4 = t777;
    *(uint8_t*)0x7fff001fece3 = t778;
    *(uint8_t*)0x7fff001fece2 = t779;
    *(uint8_t*)0x7fff001fece1 = t780;
    *(uint64_t*)0x7fff001fece0 = v11090;

    // 0x180b16861: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x70;
    *(uint8_t*)0x7fff001fecd6 = 0x26;
    *(uint8_t*)0x7fff001fecd5 = 0xc1;
    *(uint8_t*)0x7fff001fecd4 = 0xbd;
    *(uint8_t*)0x7fff001fecd3 = 0xeb;
    *(uint8_t*)0x7fff001fecd2 = 0xeb;
    *(uint8_t*)0x7fff001fecd1 = 0x18;
    *(uint64_t*)0x7fff001fecd0 = v11109;

    // 0x180b16879: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x70;
    *(uint8_t*)0x7fff001fed26 = 0x26;
    *(uint8_t*)0x7fff001fed25 = 0xe1;
    *(uint8_t*)0x7fff001fed24 = 0xbc;
    *(uint8_t*)0x7fff001fed23 = 0xec;
    *(uint8_t*)0x7fff001fed22 = 0xb;
    *(uint8_t*)0x7fff001fed21 = 0x5;
    *(uint64_t*)0x7fff001fed20 = v11132;

    // 0x180b16890: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf0;
    *(uint64_t*)0x7fff001fed00 = v11160;

    // 0x180b168b9: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11214;

    // 0x180b16903: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11301;

    // 0x180b16922: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10928;

    // 0x180b16957: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x35c09b03d3490751;

    // 0x180b1695d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11418;

    // 0x180b169a3: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x3a;
    *(uint8_t*)0x7fff001fecfe = 0x56;
    *(uint8_t*)0x7fff001fecfd = 0xb9;
    *(uint8_t*)0x7fff001fecfc = 0x97;
    *(uint8_t*)0x7fff001fecfb = 0x67;
    *(uint8_t*)0x7fff001fecfa = 0xeb;
    *(uint8_t*)0x7fff001fecf9 = 0x60;
    *(uint64_t*)0x7fff001fecf8 = v11488;

    // 0x180b169b9: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v11515;

    // 0x180b169c4: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v11534;

    // 0x180b169d9: movdqu xmmword ptr [rcx + rdi], xmm0
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint128_t*)0x7fff001fec70 = 0x0;

    // 0x180b16a29: mov qword ptr [rcx + rdi], r8
    *(uint64_t*)0x7fff001fec70 = v11624;

    // 0x180b16a68: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v11734;

    // 0x180b16a8d: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v11779;

    // 0x180b16a9e: cmp r13, r8
    *(bytes<0>*)<sym> = 0xa724af5eb2db15dc;

    // 0x180b16aa5: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11815;

    // 0x180b16af0: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11759;

    // 0x180b16afa: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint64_t*)0x7fff001fee00 = v11915;

    // 0x180b16ba7: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v12122;

    // 0x180b16bbf: cmp rdi, rcx
    *(bytes<0>*)<sym> = t781;

    // 0x180b16bc6: mov byte ptr [rbp - 5], r11b
    *(uint8_t*)0x7fff001fee2b = t782;
    *(uint8_t*)0x7fff001fee2b = t782;

    // 0x180b16c05: cmp r10, rcx
    *(bytes<0>*)<sym> = t783;

    // 0x180b16c0c: mov ebx, edi
    *(bytes<0>*)<sym> = t784;

    // 0x180b16c0e: mov dword ptr [rbp - 0x5c], edi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = t785;
    *(uint32_t*)0x7fff001fedd4 = t784;

    // 0x180b16c4f: cmp r10, rcx
    *(bytes<0>*)<sym> = t786;

    // 0x180b16c56: mov r11d, edi
    *(bytes<0>*)<sym> = t787;

    // 0x180b16c59: mov dword ptr [rbp - 0x58], edi
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = t787;

    // 0x180b16c9b: movzx eax, bl
    *(bytes<0>*)<sym> = t788;
    *(bytes<0>*)<sym> = t789;

    // 0x180b16c9e: and eax, r11d
    *(bytes<0>*)<sym> = t790;

    // 0x180b16ca1: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t791;
    *(uint8_t*)0x7fff001fedae = t792;
    *(uint8_t*)0x7fff001fedad = t793;
    *(uint8_t*)0x7fff001fedac = t794;
    *(uint8_t*)0x7fff001fedab = t795;
    *(uint8_t*)0x7fff001fedaa = t796;
    *(uint8_t*)0x7fff001feda9 = t797;
    *(uint64_t*)0x7fff001feda8 = v12426;

    // 0x180b16d16: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12566;

    // 0x180b16d27: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t798;
    *(uint8_t*)0x7fff001fee26 = t799;
    *(uint8_t*)0x7fff001fee25 = t800;
    *(uint8_t*)0x7fff001fee24 = t801;
    *(uint8_t*)0x7fff001fee23 = t802;
    *(uint8_t*)0x7fff001fee22 = t803;
    *(uint8_t*)0x7fff001fee21 = t804;
    *(uint64_t*)0x7fff001fee20 = v12586;

    // 0x180b16d3e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xdb8487b0482dda6a;

    // 0x180b16d44: mov dword ptr [rbp - 0x54], ebx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x180b16d47: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x180b16d87: cmp r11, rax
    *(bytes<0>*)<sym> = 0x3b7a5210a292d58e;

    // 0x180b16d8a: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180b16d92: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180b16dd8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3ce4c8c9d81f8c30;

    // 0x180b16de0: mov dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x180b16de3: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180b16e1e: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xff;
    *(uint8_t*)0x7fff001fed46 = 0xef;
    *(uint8_t*)0x7fff001fed45 = 0xbc;
    *(uint8_t*)0x7fff001fed44 = 0xfa;
    *(uint8_t*)0x7fff001fed43 = 0xd6;
    *(uint8_t*)0x7fff001fed42 = 0x36;
    *(uint8_t*)0x7fff001fed41 = 0xe3;
    *(uint64_t*)0x7fff001fed40 = v12887;

    // 0x180b16e2e: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v12605;

    // 0x180b16e9f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13050;

    // 0x180b16eb5: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v13083;

    // 0x180b16ec6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v13106;

    // 0x180b16ed1: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v13119;

    // 0x180b16ee4: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2e980e34449a81b2;

    // 0x180b16eec: mov dword ptr [rbp - 0x4c], ecx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x180b16f2a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x35d9d120d2548c68;

    // 0x180b16f33: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v13246;

    // 0x180b16f7d: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe2af2f7067ed11ac;

    // 0x180b16f85: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x180b16fb7: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x2e;
    *(uint8_t*)0x7fff001fed56 = 0x2a;
    *(uint8_t*)0x7fff001fed55 = 0xbe;
    *(uint8_t*)0x7fff001fed54 = 0x5c;
    *(uint8_t*)0x7fff001fed53 = 0x3b;
    *(uint8_t*)0x7fff001fed52 = 0xe1;
    *(uint8_t*)0x7fff001fed51 = 0xa5;
    *(uint64_t*)0x7fff001fed50 = v13414;

    // 0x180b1703e: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v13580;

    // 0x180b17054: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b1705b: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v13626;

    // 0x180b1709d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b170a3: mov dword ptr [rbp - 0x44], edx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint32_t*)0x7fff001fedec = 0x1;

    // 0x180b170b6: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v13518;

    // 0x180b170e7: mov qword ptr [r10 + r9], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v13776;

    // 0x180b1710b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b17113: mov dword ptr [rbp - 0x30], edx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x180b171a4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v14032;

    // 0x180b171f6: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t805;
    *(uint8_t*)0x7fff001fee26 = t806;
    *(uint8_t*)0x7fff001fee25 = t807;
    *(uint8_t*)0x7fff001fee24 = t808;
    *(uint8_t*)0x7fff001fee23 = t809;
    *(uint8_t*)0x7fff001fee22 = t810;
    *(uint8_t*)0x7fff001fee21 = t811;
    *(uint64_t*)0x7fff001fee20 = v14125;

    // 0x180b17201: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t805;
    *(uint8_t*)0x7fff001fee46 = t806;
    *(uint8_t*)0x7fff001fee45 = t807;
    *(uint8_t*)0x7fff001fee44 = t808;
    *(uint8_t*)0x7fff001fee43 = t809;
    *(uint8_t*)0x7fff001fee42 = t810;
    *(uint8_t*)0x7fff001fee41 = t811;
    *(uint64_t*)0x7fff001fee40 = v14125;

    // 0x180b17205: mov qword ptr [r12 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t812;
    *(uint8_t*)0x7fff001fee7e = t813;
    *(uint8_t*)0x7fff001fee7d = t814;
    *(uint8_t*)0x7fff001fee7c = t815;
    *(uint8_t*)0x7fff001fee7b = t816;
    *(uint8_t*)0x7fff001fee7a = t817;
    *(uint8_t*)0x7fff001fee79 = t818;
    *(uint64_t*)0x7fff001fee78 = v14119;

    // 0x180b17225: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t819;
    *(uint8_t*)0x7fff001fee0e = t820;
    *(uint8_t*)0x7fff001fee0d = t821;
    *(uint8_t*)0x7fff001fee0c = t822;
    *(uint8_t*)0x7fff001fee0b = t823;
    *(uint8_t*)0x7fff001fee0a = t824;
    *(uint8_t*)0x7fff001fee09 = t825;
    *(uint64_t*)0x7fff001fee08 = v14189;

    // 0x180b17272: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t826;
    *(uint8_t*)0x7fff001feebe = t827;
    *(uint8_t*)0x7fff001feebd = t828;
    *(uint8_t*)0x7fff001feebc = t829;
    *(uint8_t*)0x7fff001feebb = t830;
    *(uint8_t*)0x7fff001feeba = t831;
    *(uint8_t*)0x7fff001feeb9 = t832;
    *(uint64_t*)0x7fff001feeb8 = v14296;

    // 0x180b172e8: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t833;
    *(uint8_t*)0x7fff001feec6 = t834;
    *(uint8_t*)0x7fff001feec5 = t835;
    *(uint8_t*)0x7fff001feec4 = t836;
    *(uint8_t*)0x7fff001feec3 = t837;
    *(uint8_t*)0x7fff001feec2 = t838;
    *(uint8_t*)0x7fff001feec1 = t839;
    *(uint64_t*)0x7fff001feec0 = v14428;

    // 0x180b17301: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t840;
    *(uint8_t*)0x7fff001feefe = t841;
    *(uint8_t*)0x7fff001feefd = t842;
    *(uint8_t*)0x7fff001feefc = t843;
    *(uint8_t*)0x7fff001feefb = t844;
    *(uint8_t*)0x7fff001feefa = t845;
    *(uint8_t*)0x7fff001feef9 = t846;
    *(uint64_t*)0x7fff001feef8 = v14467;

    // 0x180b1731a: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t847;
    *(uint8_t*)0x7fff001fef0e = t848;
    *(uint8_t*)0x7fff001fef0d = t849;
    *(uint8_t*)0x7fff001fef0c = t850;
    *(uint8_t*)0x7fff001fef0b = t851;
    *(uint8_t*)0x7fff001fef0a = t852;
    *(uint8_t*)0x7fff001fef09 = t853;
    *(uint64_t*)0x7fff001fef08 = v14500;

    // 0x180b17333: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t854;
    *(uint8_t*)0x7fff001fef3e = t855;
    *(uint8_t*)0x7fff001fef3d = t856;
    *(uint8_t*)0x7fff001fef3c = t857;
    *(uint8_t*)0x7fff001fef3b = t858;
    *(uint8_t*)0x7fff001fef3a = t859;
    *(uint8_t*)0x7fff001fef39 = t860;
    *(uint64_t*)0x7fff001fef38 = v14533;

    // 0x180b17345: mov qword ptr [r12 + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t861;
    *(uint8_t*)0x7fff001fef66 = t862;
    *(uint8_t*)0x7fff001fef65 = t863;
    *(uint8_t*)0x7fff001fef64 = t864;
    *(uint8_t*)0x7fff001fef63 = t865;
    *(uint8_t*)0x7fff001fef62 = t866;
    *(uint8_t*)0x7fff001fef61 = t867;
    *(uint64_t*)0x7fff001fef60 = v14564;

    // 0x180b1738a: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v14653;

    // 0x180b173c4: mov eax, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t787;

    // 0x180b173ca: movzx eax, al
    *(bytes<0>*)<sym> = t868;
    *(bytes<0>*)<sym> = t869;

    // 0x180b173cd: mov r9d, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = t784;

    // 0x180b173d1: and r9d, eax
    *(bytes<0>*)<sym> = t870;

    // 0x180b17458: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v14902;

    // 0x180b17460: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v14910;

    // 0x180b17479: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v14954;

    // 0x180b174ef: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v15079;

    // 0x1803c40db: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x40;
    *(uint64_t*)0x7fff001fee38 = 0x1803c40e0;

    // 0x1803c40e8: call 0x180014908
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x40;
    *(uint64_t*)0x7fff001feff8 = 0x1803c40ed;

    // 0x180014908: push r14
    *(uint8_t*)0x7fff001feff7 = t871;
    *(uint8_t*)0x7fff001feff6 = t872;
    *(uint8_t*)0x7fff001feff5 = t873;
    *(uint8_t*)0x7fff001feff4 = t874;
    *(uint8_t*)0x7fff001feff3 = t875;
    *(uint8_t*)0x7fff001feff2 = t876;
    *(uint8_t*)0x7fff001feff1 = t877;
    *(uint64_t*)0x7fff001feff0 = v15284;

    // 0x18001490a: push rsi
    *(uint8_t*)0x7fff001fefef = t878;
    *(uint8_t*)0x7fff001fefee = t879;
    *(uint8_t*)0x7fff001fefed = t880;
    *(uint8_t*)0x7fff001fefec = t881;
    *(uint8_t*)0x7fff001fefeb = t882;
    *(uint8_t*)0x7fff001fefea = t883;
    *(uint8_t*)0x7fff001fefe9 = t884;
    *(uint64_t*)0x7fff001fefe8 = v15300;

    // 0x18001490b: push rdi
    *(uint8_t*)0x7fff001fefe7 = t885;
    *(uint8_t*)0x7fff001fefe6 = t886;
    *(uint8_t*)0x7fff001fefe5 = t887;
    *(uint8_t*)0x7fff001fefe4 = t888;
    *(uint8_t*)0x7fff001fefe3 = t889;
    *(uint8_t*)0x7fff001fefe2 = t890;
    *(uint8_t*)0x7fff001fefe1 = t891;
    *(uint64_t*)0x7fff001fefe0 = v15258;

    // 0x18001490c: push rbx
    *(uint8_t*)0x7fff001fefdf = t892;
    *(uint8_t*)0x7fff001fefde = t893;
    *(uint8_t*)0x7fff001fefdd = t894;
    *(uint8_t*)0x7fff001fefdc = t895;
    *(uint8_t*)0x7fff001fefdb = t896;
    *(uint8_t*)0x7fff001fefda = t897;
    *(uint8_t*)0x7fff001fefd9 = t898;
    *(uint64_t*)0x7fff001fefd8 = v15292;

    // 0x18001497e: call r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x49;
    *(uint64_t*)0x7fff001fefa8 = 0x180014981;

    // 0xc529e6f2868de134: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t899;
    *(uint8_t*)0xb41c880b0f0613ec = t899;

    // 0xc529e6f2868de136: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t900;
    *(uint8_t*)0xb41c880b0f0613ec = t900;

    // 0xc529e6f2868de138: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t901;
    *(uint8_t*)0xb41c880b0f0613ec = t901;

    // 0xc529e6f2868de13a: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t902;
    *(uint8_t*)0xb41c880b0f0613ec = t902;

    // 0xc529e6f2868de13c: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t903;
    *(uint8_t*)0xb41c880b0f0613ec = t903;

    // 0xc529e6f2868de13e: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t904;
    *(uint8_t*)0xb41c880b0f0613ec = t904;

    // 0xc529e6f2868de140: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t905;
    *(uint8_t*)0xb41c880b0f0613ec = t905;

    // 0xc529e6f2868de142: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t906;
    *(uint8_t*)0xb41c880b0f0613ec = t906;

    // 0xc529e6f2868de144: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t907;
    *(uint8_t*)0xb41c880b0f0613ec = t907;

    // 0xc529e6f2868de146: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t908;
    *(uint8_t*)0xb41c880b0f0613ec = t908;

    // 0xc529e6f2868de148: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t909;
    *(uint8_t*)0xb41c880b0f0613ec = t909;

    // 0xc529e6f2868de14a: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t910;
    *(uint8_t*)0xb41c880b0f0613ec = t910;

    // 0xc529e6f2868de14c: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t911;
    *(uint8_t*)0xb41c880b0f0613ec = t911;

    // 0xc529e6f2868de14e: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t912;
    *(uint8_t*)0xb41c880b0f0613ec = t912;

    // 0xc529e6f2868de150: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t913;
    *(uint8_t*)0xb41c880b0f0613ec = t913;

    // 0xc529e6f2868de152: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t914;
    *(uint8_t*)0xb41c880b0f0613ec = t914;

    // 0xc529e6f2868de154: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t915;
    *(uint8_t*)0xb41c880b0f0613ec = t915;

    // 0xc529e6f2868de156: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t916;
    *(uint8_t*)0xb41c880b0f0613ec = t916;

    // 0xc529e6f2868de158: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t917;
    *(uint8_t*)0xb41c880b0f0613ec = t917;

    // 0xc529e6f2868de15a: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t918;
    *(uint8_t*)0xb41c880b0f0613ec = t918;

    // 0xc529e6f2868de15c: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t919;
    *(uint8_t*)0xb41c880b0f0613ec = t919;

    // 0xc529e6f2868de15e: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t920;
    *(uint8_t*)0xb41c880b0f0613ec = t920;

    // 0xc529e6f2868de160: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t921;
    *(uint8_t*)0xb41c880b0f0613ec = t921;

    // 0xc529e6f2868de162: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t922;
    *(uint8_t*)0xb41c880b0f0613ec = t922;

    // 0xc529e6f2868de164: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t923;
    *(uint8_t*)0xb41c880b0f0613ec = t923;

    // 0xc529e6f2868de166: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t924;
    *(uint8_t*)0xb41c880b0f0613ec = t924;

    // 0xc529e6f2868de168: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t925;
    *(uint8_t*)0xb41c880b0f0613ec = t925;

    // 0xc529e6f2868de16a: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t926;
    *(uint8_t*)0xb41c880b0f0613ec = t926;

    // 0xc529e6f2868de16c: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t927;
    *(uint8_t*)0xb41c880b0f0613ec = t927;

    // 0xc529e6f2868de16e: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t928;
    *(uint8_t*)0xb41c880b0f0613ec = t928;

    // 0xc529e6f2868de170: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t929;
    *(uint8_t*)0xb41c880b0f0613ec = t929;

    // 0xc529e6f2868de172: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t930;
    *(uint8_t*)0xb41c880b0f0613ec = t930;

    // 0xc529e6f2868de174: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t931;
    *(uint8_t*)0xb41c880b0f0613ec = t931;

    // 0xc529e6f2868de176: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t932;
    *(uint8_t*)0xb41c880b0f0613ec = t932;

    // 0xc529e6f2868de178: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t933;
    *(uint8_t*)0xb41c880b0f0613ec = t933;

    // 0xc529e6f2868de17a: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t934;
    *(uint8_t*)0xb41c880b0f0613ec = t934;

    // 0xc529e6f2868de17c: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t935;
    *(uint8_t*)0xb41c880b0f0613ec = t935;

    // 0xc529e6f2868de17e: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t936;
    *(uint8_t*)0xb41c880b0f0613ec = t936;

    // 0xc529e6f2868de180: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t937;
    *(uint8_t*)0xb41c880b0f0613ec = t937;

    // 0xc529e6f2868de182: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t938;
    *(uint8_t*)0xb41c880b0f0613ec = t938;

    // 0xc529e6f2868de184: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t939;
    *(uint8_t*)0xb41c880b0f0613ec = t939;
```
