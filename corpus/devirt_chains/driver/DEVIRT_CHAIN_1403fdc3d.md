# Devirtualized pseudocode — chain driver_1403fdc3d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fdc3d` |
| seed | `0xb6eb5794253247c1` |
| insns_emulated | `4000` |
| expected_insns | `1433` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8c0626d6462bf90a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1342 |
| raw mem_writes | 6405 |
| stmts after lifting | 7747 |
| constant-only writes before fold | 6402 |
| constant-only writes after fold  | 6402 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 5754 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x8c0626d6462be578
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x8c0626d6462bf90c
```

## CSE common sub-expressions

```
    t1 = (v2949 ^ v2947)
    t2 = (v2951 * v2947)
    t3 = (v2962 >> 0x3c)
    t4 = (v2971 >> 0x20)
    t5 = (v2973 >> (zext<64>(extract<7:0>(v2964)) & 0x3f))
    t6 = (v2980 ^ v2958)
    t7 = (v3008 * v2947)
    t8 = (v3021 ^ v3019)
    t9 = (v3023 * v3019)
   t10 = (v3034 >> 0x3c)
   t11 = (v3043 >> 0x20)
   t12 = (v3045 >> (zext<64>(extract<7:0>(v3036)) & 0x3f))
   t13 = (v3052 ^ v3030)
   t14 = (v3059 * v3019)
   t15 = (v3015 ^ v3066)
   t16 = (v3077 ^ v3070)
   t17 = (v3088 ^ v3086)
   t18 = (v3090 * v3086)
   t19 = (v3101 >> 0x3c)
   t20 = (v3110 >> 0x20)
   t21 = (v3112 >> (zext<64>(extract<7:0>(v3103)) & 0x3f))
   t22 = (v3119 ^ v3097)
   t23 = (v3126 * v3086)
   t24 = (v3133 ^ v3066)
   t25 = (v3146 ^ v3144)
   t26 = (v3148 * v3144)
   t27 = (v3159 >> 0x3c)
   t28 = (v3181 >> 0x20)
   t29 = (v3183 >> (zext<64>(extract<7:0>(v3161)) & 0x3f))
   t30 = (v3197 ^ v3137)
   t31 = (v3199 | v3079)
   t32 = (v3190 ^ v3155)
   t33 = (v3213 * v3144)
   t34 = (v3220 ^ v3066)
   t35 = (v3231 ^ v3224)
   t36 = (v3276 + v2403)
   t37 = (v3233 | v3206)
   t38 = concat(0xe6d72d58ea2a22, ((v3308 == 0) ? 0x1 : 0x0))
   t39 = (v3314 >> 0x30)
   t40 = (v3349 >> 0x18)
   t41 = zext<?>(v3358)
   t42 = zext<?>(v3361)
   t43 = zext<?>(v3372)
   t44 = zext<?>(v3382)
   t45 = zext<?>(v3402)
   t46 = concat(0x0, ((v3422 == 0) ? 0x1 : 0x0))
   t47 = zext<?>(v3426)
   t48 = zext<?>(v3437)
   t49 = zext<?>(v3446)
   t50 = zext<?>(v3462)
   t51 = zext<?>(v3471)
   t52 = zext<?>(v3480)
   t53 = concat(0x0, ((v3507 == 0) ? 0x1 : 0x0))
   t54 = concat(0x0, ((v3507 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v3513)
   t56 = zext<?>(v3521)
   t57 = zext<?>(v3529)
   t58 = zext<?>(v3538)
   t59 = concat(extract<63:16>(v3539), (extract<15:0>(v3538) + zext<?>(v3545)))
   t60 = zext<?>(v3560)
   t61 = zext<?>(v3563)
   t62 = (v3312 >> 0x3f)
   t63 = zext<?>(v3578)
   t64 = concat(extract<63:8>(v3579), (extract<7:0>(v3571) & extract<7:0>(v3563)))
   t65 = concat(extract<63:8>(v3579), ((extract<7:0>(v3571) & extract<7:0>(v3563)) ^ extract<7:0>(v3563)))
   t66 = concat(extract<63:8>(v3579), (((extract<7:0>(v3571) & extract<7:0>(v3563)) ^ extract<7:0>(v3563)) ^ 0x1))
   t67 = concat(extract<63:8>(v3579), ((((extract<7:0>(v3571) & extract<7:0>(v3563)) ^ extract<7:0>(v3563)) ^ 0x1) & ((v3308 == 0) ? 0x1 : 0x0)))
   t68 = concat(extract<63:8>(v3571), (extract<7:0>(v3571) & ((((extract<7:0>(v3571) & extract<7:0>(v3563)) ^ extract<7:0>(v3563)) ^ 0x1) & ((v3308 == 0) ? 0x1 : 0x0))))
   t69 = concat(extract<63:8>(v3571), ((extract<7:0>(v3571) & ((((extract<7:0>(v3571) & extract<7:0>(v3563)) ^ extract<7:0>(v3563)) ^ 0x1) & ((v3308 == 0) ? 0x1 : 0x0))) ^ ((((extract<7:0>(v3571) & extract<7:0>(v3563)) ^ extract<7:0>(v3563)) ^ 0x1) & ((v3308 == 0) ? 0x1 : 0x0))))
   t70 = zext<?>(v3644)
   t71 = (v3647 * v3645)
   t72 = (v3607 + v3649)
   t73 = (v3873 * v3653)
   t74 = (v3881 + v3885)
   t75 = (v3956 * v3653)
   t76 = (v3974 + v3982)
   t77 = (v4038 * v3653)
   t78 = (v4068 + v4076)
   t79 = (v4107 * v3653)
   t80 = (v4125 + v4133)
   t81 = (v4311 * v3653)
   t82 = (v4341 + v4349)
   t83 = (v4868 * v3697)
   t84 = (v4887 & v4885)
   t85 = (0x2 + v4870)
   t86 = (v4896 & v4885)
   t87 = (v4870 >> 0x26)
   t88 = zext<?>(v4931)
   t89 = zext<?>(v4934)
   t90 = (v4935 << 0x26)
   t91 = (v4943 | v4898)
   t92 = concat(extract<63:8>(v4889), 0x1)
   t93 = (v4828 - v4950)
   t94 = (v4984 ^ v4980)
   t95 = (v4986 * v4980)
   t96 = (v4997 >> 0x3c)
   t97 = (v5006 >> 0x20)
   t98 = (v5008 >> (zext<64>(extract<7:0>(v4999)) & 0x3f))
   t99 = (v5024 ^ v5022)
  t100 = (v5028 * v5022)
  t101 = (v5039 >> 0x3c)
  t102 = (v5048 >> 0x20)
  t103 = (v5050 >> (zext<64>(extract<7:0>(v5041)) & 0x3f))
  t104 = (v5015 ^ v4993)
  t105 = (v5064 * v4980)
  t106 = (v5057 ^ v5035)
  t107 = (v5075 * v5022)
  t108 = (v5088 ^ v5086)
  t109 = (v5090 * v5086)
  t110 = (v5101 >> 0x3c)
  t111 = (v5110 >> 0x20)
  t112 = (v5112 >> (zext<64>(extract<7:0>(v5103)) & 0x3f))
  t113 = (v5119 ^ v5097)
  t114 = (v5126 * v5086)
  t115 = (v5133 ^ v5071)
  t116 = (v5146 ^ v5144)
  t117 = (v5148 * v5144)
  t118 = (v5159 >> 0x3c)
  t119 = (v5168 >> 0x20)
  t120 = (v5170 >> (zext<64>(extract<7:0>(v5161)) & 0x3f))
  t121 = (v5184 ^ v5137)
  t122 = (v5177 ^ v5155)
  t123 = (v5193 * v5144)
  t124 = (v5200 ^ v5071)
  t125 = (v5211 ^ v5204)
  t126 = (v5082 ^ v5071)
  t127 = (v5238 + v5220)
  t128 = (v5213 | v5186)
  t129 = concat(0x0, ((v5260 == 1) ? 0x1 : 0x0))
  t130 = (v5266 ^ v5264)
  t131 = (v5268 * v5264)
  t132 = (v5279 >> 0x3c)
  t133 = (v5288 >> 0x20)
  t134 = (v5290 >> (zext<64>(extract<7:0>(v5281)) & 0x3f))
  t135 = (v5297 ^ v5275)
  t136 = (v5304 * v5264)
  t137 = (v5311 ^ v5071)
  t138 = concat(0x0, ((v5330 == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v5336)
  t140 = (v5361 ^ v5357)
  t141 = (v5363 * v5357)
  t142 = (v5374 >> 0x3c)
  t143 = (v5383 >> 0x20)
  t144 = (v5385 >> (zext<64>(extract<7:0>(v5376)) & 0x3f))
  t145 = (v5401 ^ v5399)
  t146 = (v5405 * v5399)
  t147 = (v5416 >> 0x3c)
  t148 = (v5425 >> 0x20)
  t149 = (v5427 >> (zext<64>(extract<7:0>(v5418)) & 0x3f))
  t150 = (v5392 ^ v5370)
  t151 = (v5441 * v5357)
  t152 = (v5434 ^ v5412)
  t153 = (v5452 * v5399)
  t154 = (v5448 ^ v5459)
  t155 = (v5470 ^ v5463)
  t156 = (v5481 ^ v5479)
  t157 = (v5483 * v5479)
  t158 = (v5494 >> 0x3c)
  t159 = (v5503 >> 0x20)
  t160 = (v5505 >> (zext<64>(extract<7:0>(v5496)) & 0x3f))
  t161 = (v5512 ^ v5490)
  t162 = (v5519 * v5479)
  t163 = (v5526 ^ v5459)
  t164 = (v5537 ^ v5530)
  t165 = (v5548 ^ v5546)
  t166 = (v5550 * v5546)
  t167 = (v5561 >> 0x3c)
  t168 = (v5570 >> 0x20)
  t169 = (v5572 >> (zext<64>(extract<7:0>(v5563)) & 0x3f))
  t170 = (v5539 | v5472)
  t171 = (v5579 ^ v5557)
  t172 = (v5593 * v5546)
  t173 = (v5600 ^ v5459)
  t174 = (v5611 ^ v5604)
  t175 = (v5240 * v5344)
  t176 = (v5646 - v5620)
  t177 = (v5613 | v5586)
  t178 = concat(0x0, ((v5672 == 1) ? 0x1 : 0x0))
  t179 = (v5678 ^ v5676)
  t180 = (v5680 * v5676)
  t181 = (v5691 >> 0x3c)
  t182 = (v5700 >> 0x20)
  t183 = (v5702 >> (zext<64>(extract<7:0>(v5693)) & 0x3f))
  t184 = (v5709 ^ v5687)
  t185 = (v5716 * v5676)
  t186 = (v5723 ^ v5459)
  t187 = (v5753 - v5745)
  t188 = (v5763 + v5755)
  t189 = (v6174 - v6166)
  t190 = (v6184 + v6176)
  t191 = (v6408 - v6198)
  t192 = (v6596 - v6603)
  t193 = (v6613 + v6605)
  t194 = concat(extract<63:8>(v6623), 0x0)
  t195 = -(v6603)
  t196 = (v6652 + v6644)
  t197 = (v6198 + v3684)
  t198 = (v6678 + v6703)
  t199 = (v6732 * v4950)
  t200 = (v6734 - v7081)
  t201 = (v7116 + v7135)
  t202 = (v7150 & v7126)
  t203 = (v7177 & v7126)
  t204 = concat(0x0, (((~(v7232) & ~(v7236)) == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v7250)
  t206 = zext<?>(v7253)
  t207 = (v7196 - v7477)
  t208 = (v7487 + v7479)
  t209 = (v7505 << 0x26)
  t210 = (v7489 + v7507)
  t211 = (v7542 - v7544)
  t212 = (v7546 - v7116)
  t213 = -(v7544)
  t214 = (v7564 & v7437)
  t215 = (v7554 & v7437)
  t216 = (v7611 & v7437)
  t217 = concat(0x0, (((~(v7629) & ~(v7633)) == 1) ? 0x1 : 0x0))
  t218 = (v7637 & v7437)
  t219 = zext<?>(v7677)
  t220 = zext<?>(v7686)
  t221 = zext<?>(v7703)
  t222 = zext<?>(v7744)
  t223 = zext<?>(v7761)
  t224 = zext<?>(v7770)
  t225 = zext<?>(v7781)
  t226 = zext<?>(v7789)
  t227 = zext<?>(v7804)
  t228 = zext<?>(v7812)
  t229 = concat(extract<63:8>(v7813), (extract<7:0>(v7812) ^ 0x1))
  t230 = concat(0x0, (0x1 ^ extract<7:0>(v7789)))
  t231 = concat(0x0, ((0x1 ^ extract<7:0>(v7789)) & (extract<7:0>(v7812) ^ 0x1)))
  t232 = concat(0x0, (((0x1 ^ extract<7:0>(v7789)) & (extract<7:0>(v7812) ^ 0x1)) ^ extract<7:0>(v7789)))
  t233 = (v7771 << 0x26)
  t234 = (v7850 | v7645)
  t235 = (v7866 ^ v7864)
  t236 = (v7868 * v7864)
  t237 = (v7879 >> 0x3c)
  t238 = (v7888 >> 0x20)
  t239 = (v7890 >> (zext<64>(extract<7:0>(v7881)) & 0x3f))
  t240 = (v7906 ^ v7904)
  t241 = (v7908 * v7904)
  t242 = (v7919 >> 0x3c)
  t243 = (v7928 >> 0x20)
  t244 = (v7930 >> (zext<64>(extract<7:0>(v7921)) & 0x3f))
  t245 = (v7897 ^ v7875)
  t246 = (v7944 * v7864)
  t247 = (v7937 ^ v7915)
  t248 = (v7955 * v7904)
  t249 = (v7962 ^ v7951)
  t250 = (v7973 ^ v7966)
  t251 = (v7984 ^ v7982)
  t252 = (v7986 * v7982)
  t253 = (v7997 >> 0x3c)
  t254 = (v8006 >> 0x20)
  t255 = (v8008 >> (zext<64>(extract<7:0>(v7999)) & 0x3f))
  t256 = (v8015 ^ v7993)
  t257 = (v8022 * v7982)
  t258 = (v8029 ^ v7951)
  t259 = (v8040 ^ v8033)
  t260 = (v8042 | v7975)
  t261 = (v7857 ^ v8056)
  t262 = (v8058 * v8056)
  t263 = (v8069 >> 0x3c)
  t264 = (v8078 >> 0x20)
  t265 = (v8080 >> (zext<64>(extract<7:0>(v8071)) & 0x3f))
  t266 = (v8087 ^ v8065)
  t267 = (v8094 * v8056)
  t268 = (v8101 ^ v7951)
  t269 = (v8112 ^ v8105)
  t270 = (v8114 | v8049)
  t271 = concat(0x0, ~((((0x1 ^ extract<7:0>(v7789)) & (extract<7:0>(v7812) ^ 0x1)) ^ extract<7:0>(v7789))))
  t272 = concat(extract<63:8>(v8121), ((v8126 == 0) ? 0x1 : 0x0))
  t273 = concat(extract<63:8>(v8121), (((v8126 == 0) ? 0x1 : 0x0) & ~((((0x1 ^ extract<7:0>(v7789)) & (extract<7:0>(v7812) ^ 0x1)) ^ extract<7:0>(v7789)))))
  t274 = concat(0x0, (0x1 ^ (((v8126 == 0) ? 0x1 : 0x0) & ~((((0x1 ^ extract<7:0>(v7789)) & (extract<7:0>(v7812) ^ 0x1)) ^ extract<7:0>(v7789))))))
  t275 = concat(0x0, ((0x1 ^ (((v8126 == 0) ? 0x1 : 0x0) & ~((((0x1 ^ extract<7:0>(v7789)) & (extract<7:0>(v7812) ^ 0x1)) ^ extract<7:0>(v7789))))) & (extract<7:0>(v7812) ^ 0x1)))
  t276 = concat(0x0, (((0x1 ^ (((v8126 == 0) ? 0x1 : 0x0) & ~((((0x1 ^ extract<7:0>(v7789)) & (extract<7:0>(v7812) ^ 0x1)) ^ extract<7:0>(v7789))))) & (extract<7:0>(v7812) ^ 0x1)) ^ (((v8126 == 0) ? 0x1 : 0x0) & ~((((0x1 ^ extract<7:0>(v7789)) & (extract<7:0>(v7812) ^ 0x1)) ^ extract<7:0>(v7789))))))
  t277 = zext<?>(v8161)
  t278 = (v7514 * v8162)
  t279 = (v8175 + v6871)
  t280 = (v8187 * v8179)
  t281 = (v8189 - v8193)
  t282 = (v8203 + v8195)
  t283 = (v8213 * v8179)
  t284 = (v8215 - v8193)
  t285 = (v8239 + v8231)
  t286 = (v8272 - v8193)
  t287 = (v8287 * v8289)
  t288 = (v8289 - v8193)
  t289 = (v8291 - v8193)
  t290 = (v8454 * v8456)
  t291 = (v8456 - v8462)
  t292 = (v8458 - v8462)
  t293 = (v8494 - v8490)
  t294 = (v8516 + v8462)
  t295 = (v8574 - v8576)
  t296 = (v8593 + v8576)
  t297 = -(v8618)
  t298 = zext<?>(v8682)
  t299 = zext<?>(v8690)
  t300 = zext<?>(v8695)
  t301 = zext<?>(v8704)
  t302 = zext<?>(v8709)
  t303 = zext<?>(v8717)
  t304 = zext<?>(v8725)
  t305 = (v8742 >> 0x18)
  t306 = zext<?>(v8751)
  t307 = zext<?>(v8754)
  t308 = zext<?>(v8762)
  t309 = zext<?>(v8765)
  t310 = concat(0x0, (((~(v8782) & ~(v8786)) == 1) ? 0x1 : 0x0))
  t311 = concat(0x0, (((~(v8799) & ~(v8803)) == 1) ? 0x1 : 0x0))
  t312 = zext<?>(v8807)
  t313 = zext<?>(v8818)
  t314 = zext<?>(v8826)
  t315 = zext<?>(v8835)
  t316 = zext<?>(v8844)
  t317 = (v8836 << 0x18)
  t318 = (v8726 | v8852)
  t319 = (v8680 >> 0x30)
  t320 = zext<?>(v8882)
  t321 = concat(0x0, (((~(v8899) & ~(v8903)) == 1) ? 0x1 : 0x0))
  t322 = zext<?>(v8907)
  t323 = concat(0x0, ((v8928 == 1) ? 0x1 : 0x0))
  t324 = zext<?>(v8932)
  t325 = zext<?>(v8940)
  t326 = concat(0x0, (((~(v8957) & ~(v8961)) == 1) ? 0x1 : 0x0))
  t327 = zext<?>(v8965)
  t328 = zext<?>(v8974)
  t329 = concat(0x0, ((v8995 == 1) ? 0x1 : 0x0))
  t330 = zext<?>(v8999)
  t331 = zext<?>(v9007)
  t332 = zext<?>(v9015)
  t333 = zext<?>(v9024)
  t334 = zext<?>(v9029)
  t335 = zext<?>(v9038)
  t336 = zext<?>(v9047)
  t337 = (v9056 & v8859)
  t338 = (v9048 << 0x30)
  t339 = (v9058 | v9065)
  t340 = (v9079 - v9072)
  t341 = (v9089 + v9072)
  t342 = (v9280 + v9274)
  t343 = zext<?>(v9362)
  t344 = zext<?>(v9365)
  t345 = zext<?>(v9376)
  t346 = zext<?>(v9381)
  t347 = zext<?>(v9403)
  t348 = zext<?>(v9438)
  t349 = zext<?>(v9441)
  t350 = zext<?>(v9449)
  t351 = zext<?>(v9458)
  t352 = concat(0x0, (((~(v9472) & ~(v9476)) == 1) ? 0x1 : 0x0))
  t353 = zext<?>(v9480)
  t354 = zext<?>(v9489)
  t355 = zext<?>(v9498)
  t356 = zext<?>(v9507)
  t357 = zext<?>(v9515)
  t358 = zext<?>(v9523)
  t359 = (v9553 >> 0x1e)
  t360 = concat(extract<63:8>(v9555), (extract<7:0>(v9555) - 0x3))
  t361 = concat(extract<63:16>(v9374), (zext<?>(v8160) * zext<16>((extract<7:0>(v9555) - 0x3))))
  t362 = concat(extract<63:8>(v9570), (extract<7:0>((zext<?>(v8160) * zext<16>((extract<7:0>(v9555) - 0x3)))) + 0x3))
  t363 = concat(extract<63:8>(v9692), (((~(v9584) & ~(v9588)) == 1) ? 0x1 : 0x0))
  t364 = concat(0x0, ((v9712 == 1) ? 0x1 : 0x0))
  t365 = concat(0x0, ((((~(v9472) & ~(v9476)) == 1) ? 0x1 : 0x0) & ((v9712 == 1) ? 0x1 : 0x0)))
  t366 = concat(0x0, (((((~(v9472) & ~(v9476)) == 1) ? 0x1 : 0x0) & ((v9712 == 1) ? 0x1 : 0x0)) | (((~(v9584) & ~(v9588)) == 1) ? 0x1 : 0x0)))
  t367 = concat(0x0, ((((((~(v9472) & ~(v9476)) == 1) ? 0x1 : 0x0) & ((v9712 == 1) ? 0x1 : 0x0)) | (((~(v9584) & ~(v9588)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((zext<?>(v8160) * zext<16>((extract<7:0>(v9555) - 0x3)))) + 0x3)))
  t368 = zext<?>(v9739)
  t369 = zext<?>(v9742)
  t370 = zext<?>(v9750)
  t371 = zext<?>(v9758)
  t372 = (v9766 * v9759)
  t373 = (v9772 * v9759)
  t374 = (v9768 - v9778)
  t375 = (v9774 - v9794)
  t376 = -(v9778)
  t377 = (v9836 + v4826)
  t378 = (v9874 * v9778)
  t379 = (v9935 - v9937)
  t380 = (v9961 - v9953)
  t381 = (v9971 + v9963)
  t382 = (v9993 - v9985)
  t383 = (v10003 + v9995)
  t384 = (v10025 - v10017)
  t385 = (v10017 + v3684)
  t386 = (v10043 + v10035)
  t387 = (v10076 * v10078)
  t388 = (v10084 * v10078)
  t389 = (v10090 + v10086)
  t390 = (v10092 + 0x6d4)
  t391 = (v10120 + v10112)
  t392 = (v10142 + v10134)
  t393 = (v10164 + v10156)
  t394 = (v10186 + v10178)
  t395 = (v10208 + v10200)
  t396 = (v10080 + v3749)
  t397 = (v10278 + v10270)
  t398 = (v10280 + v9592)
  t399 = extract<63:56>(v2048)
  t400 = extract<55:48>(v2048)
  t401 = extract<47:40>(v2048)
  t402 = extract<39:32>(v2048)
  t403 = extract<31:24>(v2048)
  t404 = extract<23:16>(v2048)
  t405 = extract<15:8>(v2048)
  t406 = extract<63:56>(v2050)
  t407 = extract<55:48>(v2050)
  t408 = extract<47:40>(v2050)
  t409 = extract<39:32>(v2050)
  t410 = extract<31:24>(v2050)
  t411 = extract<23:16>(v2050)
  t412 = extract<15:8>(v2050)
  t413 = extract<63:56>(v2054)
  t414 = extract<55:48>(v2054)
  t415 = extract<47:40>(v2054)
  t416 = extract<39:32>(v2054)
  t417 = extract<31:24>(v2054)
  t418 = extract<23:16>(v2054)
  t419 = extract<15:8>(v2054)
  t420 = extract<63:56>(v2058)
  t421 = extract<55:48>(v2058)
  t422 = extract<47:40>(v2058)
  t423 = extract<39:32>(v2058)
  t424 = extract<31:24>(v2058)
  t425 = extract<23:16>(v2058)
  t426 = extract<15:8>(v2058)
  t427 = extract<63:56>(v2056)
  t428 = extract<55:48>(v2056)
  t429 = extract<47:40>(v2056)
  t430 = extract<39:32>(v2056)
  t431 = extract<31:24>(v2056)
  t432 = extract<23:16>(v2056)
  t433 = extract<15:8>(v2056)
  t434 = extract<63:56>(v2051)
  t435 = extract<55:48>(v2051)
  t436 = extract<47:40>(v2051)
  t437 = extract<39:32>(v2051)
  t438 = extract<31:24>(v2051)
  t439 = extract<23:16>(v2051)
  t440 = extract<15:8>(v2051)
  t441 = extract<63:56>(v2053)
  t442 = extract<55:48>(v2053)
  t443 = extract<47:40>(v2053)
  t444 = extract<39:32>(v2053)
  t445 = extract<31:24>(v2053)
  t446 = extract<23:16>(v2053)
  t447 = extract<15:8>(v2053)
  t448 = extract<63:56>(v2055)
  t449 = extract<55:48>(v2055)
  t450 = extract<47:40>(v2055)
  t451 = extract<39:32>(v2055)
  t452 = extract<31:24>(v2055)
  t453 = extract<23:16>(v2055)
  t454 = extract<15:8>(v2055)
  t455 = extract<63:56>(v2057)
  t456 = extract<55:48>(v2057)
  t457 = extract<47:40>(v2057)
  t458 = extract<39:32>(v2057)
  t459 = extract<31:24>(v2057)
  t460 = extract<23:16>(v2057)
  t461 = extract<15:8>(v2057)
  t462 = extract<63:56>(v2403)
  t463 = extract<55:48>(v2403)
  t464 = extract<47:40>(v2403)
  t465 = extract<39:32>(v2403)
  t466 = extract<31:24>(v2403)
  t467 = extract<23:16>(v2403)
  t468 = extract<15:8>(v2403)
  t469 = extract<63:56>(v2059)
  t470 = extract<55:48>(v2059)
  t471 = extract<47:40>(v2059)
  t472 = extract<39:32>(v2059)
  t473 = extract<31:24>(v2059)
  t474 = extract<23:16>(v2059)
  t475 = extract<15:8>(v2059)
  t476 = extract<63:56>(v2049)
  t477 = extract<55:48>(v2049)
  t478 = extract<47:40>(v2049)
  t479 = extract<39:32>(v2049)
  t480 = extract<31:24>(v2049)
  t481 = extract<23:16>(v2049)
  t482 = extract<15:8>(v2049)
  t483 = extract<63:56>(v3284)
  t484 = extract<55:48>(v3284)
  t485 = extract<47:40>(v3284)
  t486 = extract<39:32>(v3284)
  t487 = extract<31:24>(v3284)
  t488 = extract<23:16>(v3284)
  t489 = extract<15:8>(v3284)
  t490 = extract<31:0>(v3312)
  t491 = -(v3358)
  t492 = (v3361 & 0xffffff)
  t493 = (0x3 - extract<31:0>(v3312))
  t494 = extract<63:56>(v2792)
  t495 = extract<55:48>(v2792)
  t496 = extract<47:40>(v2792)
  t497 = extract<39:32>(v2792)
  t498 = extract<31:24>(v2792)
  t499 = extract<23:16>(v2792)
  t500 = extract<15:8>(v2792)
  t501 = (v3382 & 0xffffff)
  t502 = (extract<31:0>(v3351) + extract<31:0>(v3424))
  t503 = -(v3426)
  t504 = (v3437 & 0xffffff)
  t505 = (v3402 - v3372)
  t506 = (v3426 - zext<?>(v3456))
  t507 = -(v3462)
  t508 = (v3471 & 0xffffff)
  t509 = (extract<31:0>(v3511) & extract<31:0>(v3424))
  t510 = (v3513 | extract<31:0>(v3509))
  t511 = (v3521 + extract<31:0>(v3316))
  t512 = (v3529 * 0x12692789)
  t513 = (v3480 - v3446)
  t514 = (extract<15:0>(v3538) + zext<?>(v3545))
  t515 = zext<?>(v3559)
  t516 = (v3560 >> 0xf)
  t517 = extract<31:0>(v3571)
  t518 = ((extract<7:0>(v3571) & ((((extract<7:0>(v3571) & extract<7:0>(v3563)) ^ extract<7:0>(v3563)) ^ 0x1) & ((v3308 == 0) ? 0x1 : 0x0))) ^ ((((extract<7:0>(v3571) & extract<7:0>(v3563)) ^ extract<7:0>(v3563)) ^ 0x1) & ((v3308 == 0) ? 0x1 : 0x0)))
  t519 = zext<?>(v3643)
  t520 = extract<63:56>(v3697)
  t521 = extract<55:48>(v3697)
  t522 = extract<47:40>(v3697)
  t523 = extract<39:32>(v3697)
  t524 = extract<31:24>(v3697)
  t525 = extract<23:16>(v3697)
  t526 = extract<15:8>(v3697)
  t527 = extract<63:56>(v3710)
  t528 = extract<55:48>(v3710)
  t529 = extract<47:40>(v3710)
  t530 = extract<39:32>(v3710)
  t531 = extract<31:24>(v3710)
  t532 = extract<23:16>(v3710)
  t533 = extract<15:8>(v3710)
  t534 = extract<63:56>(v3736)
  t535 = extract<55:48>(v3736)
  t536 = extract<47:40>(v3736)
  t537 = extract<39:32>(v3736)
  t538 = extract<31:24>(v3736)
  t539 = extract<23:16>(v3736)
  t540 = extract<15:8>(v3736)
  t541 = extract<63:56>(v3751)
  t542 = extract<55:48>(v3751)
  t543 = extract<47:40>(v3751)
  t544 = extract<39:32>(v3751)
  t545 = extract<31:24>(v3751)
  t546 = extract<23:16>(v3751)
  t547 = extract<15:8>(v3751)
  t548 = extract<63:56>(v3777)
  t549 = extract<55:48>(v3777)
  t550 = extract<47:40>(v3777)
  t551 = extract<39:32>(v3777)
  t552 = extract<31:24>(v3777)
  t553 = extract<23:16>(v3777)
  t554 = extract<15:8>(v3777)
  t555 = extract<63:56>(v3790)
  t556 = extract<55:48>(v3790)
  t557 = extract<47:40>(v3790)
  t558 = extract<39:32>(v3790)
  t559 = extract<31:24>(v3790)
  t560 = extract<23:16>(v3790)
  t561 = extract<15:8>(v3790)
  t562 = extract<63:56>(v3803)
  t563 = extract<55:48>(v3803)
  t564 = extract<47:40>(v3803)
  t565 = extract<39:32>(v3803)
  t566 = extract<31:24>(v3803)
  t567 = extract<23:16>(v3803)
  t568 = extract<15:8>(v3803)
  t569 = extract<63:56>(v3653)
  t570 = extract<55:48>(v3653)
  t571 = extract<47:40>(v3653)
  t572 = extract<39:32>(v3653)
  t573 = extract<31:24>(v3644)
  t574 = extract<23:16>(v3644)
  t575 = extract<15:8>(v3644)
  t576 = extract<63:56>(v4870)
  t577 = extract<55:48>(v4870)
  t578 = extract<47:40>(v4870)
  t579 = extract<39:32>(v4870)
  t580 = extract<31:24>(v4870)
  t581 = extract<23:16>(v4870)
  t582 = extract<15:8>(v4870)
  t583 = extract<63:56>(v4905)
  t584 = extract<55:48>(v4905)
  t585 = extract<47:40>(v4905)
  t586 = extract<39:32>(v4905)
  t587 = extract<31:24>(v4905)
  t588 = extract<23:16>(v4905)
  t589 = extract<15:8>(v4905)
  t590 = (v4898 - v4889)
  t591 = extract<31:0>(v4905)
  t592 = (v4931 + zext<?>(v4925))
  t593 = extract<63:56>(v5220)
  t594 = extract<55:48>(v5220)
  t595 = extract<47:40>(v5220)
  t596 = extract<39:32>(v5220)
  t597 = extract<31:24>(v5220)
  t598 = extract<23:16>(v5220)
  t599 = extract<15:8>(v5220)
  t600 = (v5315 - v5322)
  t601 = (extract<31:0>(v5334) & extract<31:0>(v5262))
  t602 = extract<63:56>(v5337)
  t603 = extract<55:48>(v5337)
  t604 = extract<47:40>(v5337)
  t605 = extract<39:32>(v5337)
  t606 = extract<31:24>(v5336)
  t607 = extract<23:16>(v5336)
  t608 = extract<15:8>(v5336)
  t609 = extract<63:56>(v5727)
  t610 = extract<55:48>(v5727)
  t611 = extract<47:40>(v5727)
  t612 = extract<39:32>(v5727)
  t613 = extract<31:24>(v5727)
  t614 = extract<23:16>(v5727)
  t615 = extract<15:8>(v5727)
  t616 = extract<63:56>(v6713)
  t617 = extract<55:48>(v6713)
  t618 = extract<47:40>(v6713)
  t619 = extract<39:32>(v6713)
  t620 = extract<31:24>(v6713)
  t621 = extract<23:16>(v6713)
  t622 = extract<15:8>(v6713)
  t623 = extract<63:56>(v7095)
  t624 = extract<55:48>(v7095)
  t625 = extract<47:40>(v7095)
  t626 = extract<39:32>(v7095)
  t627 = extract<31:24>(v7095)
  t628 = extract<23:16>(v7095)
  t629 = extract<15:8>(v7095)
  t630 = extract<63:56>(v7177)
  t631 = extract<55:48>(v7177)
  t632 = extract<47:40>(v7177)
  t633 = extract<39:32>(v7177)
  t634 = extract<31:24>(v7177)
  t635 = extract<23:16>(v7177)
  t636 = extract<15:8>(v7177)
  t637 = (v7128 - v7152)
  t638 = extract<31:0>((v7205 + v7248))
  t639 = (extract<31:0>(v7238) + v7250)
  t640 = (v7597 - v7613)
  t641 = (v7572 - 0x1)
  t642 = (extract<31:0>(v7675) - (0xffffffff + zext<?>(v7669)))
  t643 = (v7677 + 0x39a1602)
  t644 = (v7686 - 0xffffffff)
  t645 = (v7597 - v7590)
  t646 = (0x35a15fd + zext<?>(v7738))
  t647 = ((v7744 + extract<31:0>(v7635)) + zext<?>(v7755))
  t648 = (v7761 - v7703)
  t649 = (v7770 >> 0x19)
  t650 = (v7781 & 0x1)
  t651 = (v7253 >> 0x19)
  t652 = (v7804 & 0x1)
  t653 = (((0x1 ^ (((v8126 == 0) ? 0x1 : 0x0) & ~((((0x1 ^ extract<7:0>(v7789)) & (extract<7:0>(v7812) ^ 0x1)) ^ extract<7:0>(v7789))))) & (extract<7:0>(v7812) ^ 0x1)) ^ (((v8126 == 0) ? 0x1 : 0x0) & ~((((0x1 ^ extract<7:0>(v7789)) & (extract<7:0>(v7812) ^ 0x1)) ^ extract<7:0>(v7789)))))
  t654 = zext<?>(v8160)
  t655 = extract<63:56>(v8162)
  t656 = extract<55:48>(v8162)
  t657 = extract<47:40>(v8162)
  t658 = extract<39:32>(v8162)
  t659 = extract<31:24>(v8161)
  t660 = extract<23:16>(v8161)
  t661 = extract<15:8>(v8161)
  t662 = extract<63:56>(v8524)
  t663 = extract<55:48>(v8524)
  t664 = extract<47:40>(v8524)
  t665 = extract<39:32>(v8524)
  t666 = extract<31:24>(v8524)
  t667 = extract<23:16>(v8524)
  t668 = extract<15:8>(v8524)
  t669 = extract<63:56>(v8597)
  t670 = extract<55:48>(v8597)
  t671 = extract<47:40>(v8597)
  t672 = extract<39:32>(v8597)
  t673 = extract<31:24>(v8597)
  t674 = extract<23:16>(v8597)
  t675 = extract<15:8>(v8597)
  t676 = extract<63:56>(v8657)
  t677 = extract<55:48>(v8657)
  t678 = extract<47:40>(v8657)
  t679 = extract<39:32>(v8657)
  t680 = extract<31:24>(v8657)
  t681 = extract<23:16>(v8657)
  t682 = extract<15:8>(v8657)
  t683 = (0xd72ea786 | extract<31:0>(v8680))
  t684 = extract<31:0>((v8268 + v8680))
  t685 = (v8690 - v8682)
  t686 = extract<31:0>(v8680)
  t687 = (v8704 & 0xffffff)
  t688 = (v8690 & 0xffffff)
  t689 = (v8695 & 0xffffff)
  t690 = extract<31:0>(v8744)
  t691 = (v8751 & 0xffffff)
  t692 = extract<31:0>((v8735 + v8744))
  t693 = (extract<31:0>(v8744) | 0x6b6f5ad7)
  t694 = (v8709 - v8717)
  t695 = (v8725 - v8717)
  t696 = (v8762 + extract<31:0>(v8788))
  t697 = (v8807 & 0xffffff)
  t698 = (v8807 - v8765)
  t699 = (v8826 - extract<31:0>(v8805))
  t700 = (0xffffff & v8835)
  t701 = (0xcd6b | extract<31:0>(v8873))
  t702 = (v8754 - v8818)
  t703 = (0x6b6f5ad7 + extract<31:0>(v8788))
  t704 = (v8907 & 0xffffff)
  t705 = (extract<31:0>(v8930) & extract<31:0>(v8788))
  t706 = (v8932 | extract<31:0>(v8905))
  t707 = (v8844 - v8818)
  t708 = (v8765 + extract<31:0>(v8805))
  t709 = -(v8965)
  t710 = (v8974 & 0xffffff)
  t711 = (extract<31:0>(v8997) & extract<31:0>(v8805))
  t712 = (v8999 | extract<31:0>(v8963))
  t713 = (v9007 + v8882)
  t714 = (v9015 * 0x12692789)
  t715 = (0xcd6b + extract<31:0>(v8873))
  t716 = (v9029 + v8940)
  t717 = (v9038 + v9024)
  t718 = extract<63:56>(v9093)
  t719 = extract<55:48>(v9093)
  t720 = extract<47:40>(v9093)
  t721 = extract<39:32>(v9093)
  t722 = extract<31:24>(v9093)
  t723 = extract<23:16>(v9093)
  t724 = extract<15:8>(v9093)
  t725 = extract<63:56>(v9288)
  t726 = extract<55:48>(v9288)
  t727 = extract<47:40>(v9288)
  t728 = extract<39:32>(v9288)
  t729 = extract<31:24>(v9288)
  t730 = extract<23:16>(v9288)
  t731 = extract<15:8>(v9288)
  t732 = extract<31:0>(v9360)
  t733 = (v9362 - 0xf292f2a1)
  t734 = (v9365 * v8161)
  t735 = (v9376 + 0x6452646)
  t736 = (v9381 & 0x7fff)
  t737 = (v9438 >> 0xf)
  t738 = (v9441 - 0x1e525)
  t739 = (v9449 * v8161)
  t740 = (0x33a5 - extract<15:0>(v9403))
  t741 = (v9458 + 0x1e525)
  t742 = (v9480 + extract<31:0>(v9478))
  t743 = (0x2764 + v9489)
  t744 = (0x7fff & v9498)
  t745 = (v9498 << 0xf)
  t746 = (v9515 | v9403)
  t747 = (0x2764 - extract<15:0>(v9507))
  t748 = extract<63:56>(v9592)
  t749 = extract<55:48>(v9592)
  t750 = extract<47:40>(v9592)
  t751 = extract<39:32>(v9592)
  t752 = extract<31:24>(v9592)
  t753 = extract<23:16>(v9592)
  t754 = extract<15:8>(v9592)
  t755 = extract<63:56>(v8437)
  t756 = extract<55:48>(v8437)
  t757 = extract<47:40>(v8437)
  t758 = extract<39:32>(v8437)
  t759 = extract<31:24>(v8437)
  t760 = extract<23:16>(v8437)
  t761 = extract<15:8>(v8437)
  t762 = extract<63:56>(v9616)
  t763 = extract<55:48>(v9616)
  t764 = extract<47:40>(v9616)
  t765 = extract<39:32>(v9616)
  t766 = extract<31:24>(v9616)
  t767 = extract<23:16>(v9616)
  t768 = extract<15:8>(v9616)
  t769 = extract<63:56>(v9642)
  t770 = extract<55:48>(v9642)
  t771 = extract<47:40>(v9642)
  t772 = extract<39:32>(v9642)
  t773 = extract<31:24>(v9642)
  t774 = extract<23:16>(v9642)
  t775 = extract<15:8>(v9642)
  t776 = extract<63:56>(v9655)
  t777 = extract<55:48>(v9655)
  t778 = extract<47:40>(v9655)
  t779 = extract<39:32>(v9655)
  t780 = extract<31:24>(v9655)
  t781 = extract<23:16>(v9655)
  t782 = extract<15:8>(v9655)
  t783 = extract<63:56>(v9668)
  t784 = extract<55:48>(v9668)
  t785 = extract<47:40>(v9668)
  t786 = extract<39:32>(v9668)
  t787 = extract<31:24>(v9668)
  t788 = extract<23:16>(v9668)
  t789 = extract<15:8>(v9668)
  t790 = extract<63:56>(v9692)
  t791 = extract<55:48>(v9692)
  t792 = extract<47:40>(v9692)
  t793 = extract<39:32>(v9692)
  t794 = extract<31:24>(v9692)
  t795 = extract<23:16>(v9692)
  t796 = extract<15:8>(v9692)
  t797 = (v9489 & 0x7fff)
  t798 = ((((((~(v9472) & ~(v9476)) == 1) ? 0x1 : 0x0) & ((v9712 == 1) ? 0x1 : 0x0)) | (((~(v9584) & ~(v9588)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((zext<?>(v8160) * zext<16>((extract<7:0>(v9555) - 0x3)))) + 0x3))
  t799 = zext<?>(v9738)
  t800 = (v9739 << 0x1e)
  t801 = (v9523 & 0x3fffffff)
  t802 = (v9750 | v9742)
  t803 = extract<63:56>(v9916)
  t804 = extract<55:48>(v9916)
  t805 = extract<47:40>(v9916)
  t806 = extract<39:32>(v9916)
  t807 = extract<31:24>(v9916)
  t808 = extract<23:16>(v9916)
  t809 = extract<15:8>(v9916)
  t810 = extract<63:56>(v10057)
  t811 = extract<55:48>(v10057)
  t812 = extract<47:40>(v10057)
  t813 = extract<39:32>(v10057)
  t814 = extract<31:24>(v10057)
  t815 = extract<23:16>(v10057)
  t816 = extract<15:8>(v10057)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414fd832: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1425c9142: mov rbp, rsp
    rbp = v2770;

    // 0x1425c914c: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x1425c9154: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1425c915c: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1425c9187: mov r10, rdx
    r10 = v2829;

    // 0x1425c91a2: mov rdx, rcx
    rdx = v2794;

    // 0x1425c91bc: mov r11, rdx
    r11 = v2886;

    // 0x1425c91da: mov rdx, rcx
    rdx = v2794;

    // 0x1425c91f1: mov r14, r13
    r14 = v2792;

    // 0x1425c91f4: xor r14, r8
    r14 = t1;

    // 0x1425c91f7: imul r14, r8
    r14 = t2;

    // 0x1425c91fb: mov rcx, r14
    rcx = v2958;

    // 0x1425c91fe: shr rcx, 0x3c
    rcx = t3;

    // 0x1425c9202: mov rbx, r14
    rbx = v2958;

    // 0x1425c9205: shr rbx, 0x20
    rbx = t4;

    // 0x1425c9209: shr rbx, cl
    rbx = t5;

    // 0x1425c921d: xor rbx, r14
    rbx = t6;

    // 0x1425c9220: imul rbx, r8
    rbx = t7;

    // 0x1425c922e: mov r14, r13
    r14 = v2792;

    // 0x1425c9231: xor r14, r8
    r14 = t8;

    // 0x1425c9234: imul r14, r8
    r14 = t9;

    // 0x1425c9238: mov rcx, r14
    rcx = v3030;

    // 0x1425c923b: shr rcx, 0x3c
    rcx = t10;

    // 0x1425c923f: mov rax, r14
    rax = v3030;

    // 0x1425c9242: shr rax, 0x20
    rax = t11;

    // 0x1425c9246: shr rax, cl
    rax = t12;

    // 0x1425c9249: xor rax, r14
    rax = t13;

    // 0x1425c924c: imul rax, r8
    rax = t14;

    // 0x1425c9250: xor rbx, rax
    rbx = t15;

    // 0x1425c925d: xor r8, rbx
    r8 = t16;

    // 0x1425c926a: mov r15, r13
    r15 = v2792;

    // 0x1425c926d: xor r15, r14
    r15 = t17;

    // 0x1425c9270: imul r15, r14
    r15 = t18;

    // 0x1425c9274: mov rcx, r15
    rcx = v3097;

    // 0x1425c9277: shr rcx, 0x3c
    rcx = t19;

    // 0x1425c927b: mov rbx, r15
    rbx = v3097;

    // 0x1425c927e: shr rbx, 0x20
    rbx = t20;

    // 0x1425c9282: shr rbx, cl
    rbx = t21;

    // 0x1425c9285: xor rbx, r15
    rbx = t22;

    // 0x1425c9288: imul rbx, r14
    rbx = t23;

    // 0x1425c928c: xor rbx, rax
    rbx = t24;

    // 0x1425c9299: mov r15, r13
    r15 = v2792;

    // 0x1425c929c: xor r15, r14
    r15 = t25;

    // 0x1425c929f: imul r15, r14
    r15 = t26;

    // 0x1425c92a3: mov rcx, r15
    rcx = v3155;

    // 0x1425c92a6: shr rcx, 0x3c
    rcx = t27;

    // 0x1425c92aa: mov rsi, r12
    rsi = v2673;

    // 0x1425c92b4: mov r12, r15
    r12 = v3155;

    // 0x1425c92b7: shr r12, 0x20
    r12 = t28;

    // 0x1425c92bb: shr r12, cl
    r12 = t29;

    // 0x1425c92c8: xor rcx, rbx
    rcx = t30;

    // 0x1425c92cb: or rcx, r8
    rcx = t31;

    // 0x1425c92ce: xor r12, r15
    r12 = t32;

    // 0x1425c92d1: imul r12, r14
    r12 = t33;

    // 0x1425c92d5: xor r12, rax
    r12 = t34;

    // 0x1425c92e2: xor r8, r12
    r8 = t35;

    // 0x1425c9307: mov rax, r10
    rax = v3266;

    // 0x1425c930d: add rax, qword ptr [rsi + 0x150]
    rax = t36;

    // 0x1425c931b: or r8, rcx
    r8 = t37;

    // 0x1425c931e: setne r14b
    r14 = t38;

    // 0x1425c9322: mov rsi, r13
    rsi = v2792;

    // 0x1425c9325: mov r15, r13
    r15 = v2792;

    // 0x1425c9328: shr r15, 0x30
    r15 = t39;

    // 0x1425c9341: mov rcx, r13
    rcx = v2792;

    // 0x1425c9344: shr rcx, 0x18
    rcx = t40;

    // 0x1425c9348: mov r8d, esi
    r8 = t41;

    // 0x1425c934b: neg r8d
    r8 = t42;

    // 0x1425c9353: and r8d, edx
    r8 = t43;

    // 0x1425c935c: sub r12d, esi
    r12 = t44;

    // 0x1425c9363: and r12d, edx
    r12 = t45;

    // 0x1425c936c: setne r13b
    r13 = t46;

    // 0x1425c9370: add ecx, r13d
    rcx = t47;

    // 0x1425c9373: mov eax, ecx
    rax = t47;

    // 0x1425c9375: neg eax
    rax = t48;

    // 0x1425c9377: and eax, edx
    rax = t49;

    // 0x1425c937c: sbb ecx, 0
    rcx = t50;

    // 0x1425c937f: neg ecx
    rcx = t51;

    // 0x1425c9381: and ecx, edx
    rcx = t52;

    // 0x1425c938b: setne r8b
    r8 = t53;

    // 0x1425c938f: sete r12b
    r12 = t54;

    // 0x1425c9393: and r12d, r13d
    r12 = t55;

    // 0x1425c9396: or r12d, r8d
    r12 = t56;

    // 0x1425c9399: add r12d, r15d
    r12 = t57;

    // 0x1425c939c: imul r12d, ebx
    r12 = t58;

    // 0x1425c93a2: adc r12w, 0
    r12 = t59;

    // 0x1425c93a7: movzx eax, r12w
    rax = t60;

    // 0x1425c93ab: shr eax, 0xf
    rax = t61;

    // 0x1425c93ae: shr rsi, 0x3f
    rsi = t62;

    // 0x1425c93b2: mov r15d, esi
    r15 = t63;

    // 0x1425c93b5: and r15b, al
    r15 = t64;

    // 0x1425c93b8: xor r15b, al
    r15 = t65;

    // 0x1425c93bb: mov r12, qword ptr [rbp - 0x18]
    r12 = v2857;

    // 0x1425c93cf: xor r15b, 1
    r15 = t66;

    // 0x1425c93d3: and r15b, r14b
    r15 = t67;

    // 0x1425c93d6: and sil, r15b
    rsi = t68;

    // 0x1425c93d9: xor sil, r15b
    rsi = t69;

    // 0x1425c93dc: movzx eax, sil
    rax = t70;

    // 0x1425c93e0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2989;

    // 0x1425c93e4: imul rdx, rax
    rdx = t71;

    // 0x1425c93e8: mov rbx, rax
    rbx = v3645;

    // 0x1425c93eb: add rcx, rdx
    rcx = t72;

    // 0x1425c9408: mov rax, qword ptr [rbp - 0xa8]
    rax = v2673;

    // 0x1425c940f: mov rdi, qword ptr [rax]
    rdi = v2710;

    // 0x1425c9419: mov rdx, qword ptr [rax + 8]
    rdx = v2048;

    // 0x1425c9421: mov rdx, qword ptr [rax + 0x30]
    rdx = v2050;

    // 0x1425c9437: mov rdx, qword ptr [rax + 0x50]
    rdx = v2054;

    // 0x1425c943f: mov rdi, qword ptr [rax + 0xc0]
    rdi = v2390;

    // 0x1425c9446: mov rdx, qword ptr [rax + 0xe8]
    rdx = v2051;

    // 0x1425c9451: mov rdx, qword ptr [rax + 0xf0]
    rdx = v2406;

    // 0x1425c945c: mov rdx, qword ptr [rax + 0xf8]
    rdx = v2053;

    // 0x1425c946a: mov rdx, qword ptr [rax + 0x120]
    rdx = v2057;

    // 0x1425c9478: mov r8, qword ptr [rax + 0x170]
    r8 = v2049;

    // 0x1425c948d: mov rax, qword ptr [rbp - 0x50]
    rax = v3240;

    // 0x1425c949c: mov r13, qword ptr [rbp - 0x10]
    r13 = v2829;

    // 0x1425c94b9: mov r15, qword ptr [rbp - 0x48]
    r15 = v2907;

    // 0x1425c94c0: imul r10, rbx
    r10 = t73;

    // 0x1425c94c7: add r10, rax
    r10 = t74;

    // 0x1425c94ca: mov r11, r10
    r11 = v3893;

    // 0x1425c94d7: mov r10, r9
    r10 = v2796;

    // 0x1425c94fb: mov rcx, r15
    rcx = v3871;

    // 0x1425c951e: imul rdx, rbx
    rdx = t75;

    // 0x1425c9522: add r9, rdx
    r9 = t76;

    // 0x1425c9543: mov rcx, rdx
    rcx = v4016;

    // 0x1425c9546: mov r8, rdx
    r8 = v4016;

    // 0x1425c9559: mov rcx, rdi
    rcx = v3749;

    // 0x1425c955c: mov rdi, r14
    rdi = v3816;

    // 0x1425c9572: imul rdx, rbx
    rdx = t77;

    // 0x1425c9576: add r12, rdx
    r12 = t78;

    // 0x1425c95a6: imul rdx, rbx
    rdx = t79;

    // 0x1425c95ae: add r14, rdx
    r14 = t80;

    // 0x1425c95c9: mov r11, r13
    r11 = v3833;

    // 0x1425c9600: mov rsi, rcx
    rsi = v4247;

    // 0x1425c9607: mov rcx, rdi
    rcx = v4048;

    // 0x1425c960a: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2794;

    // 0x1425c9648: sub rcx, rax
    rcx = v4323;

    // 0x1425c9658: imul rdx, rbx
    rdx = t81;

    // 0x1425c965c: add rsi, rdx
    rsi = t82;

    // 0x1425c9662: add r13, rax
    r13 = v4361;

    // 0x1425c9669: add r13, rsi
    r13 = v4369;

    // 0x1425c9671: mov r10, qword ptr [rbp - 0x78]
    r10 = v3764;

    // 0x1425c9675: mov rsi, r10
    rsi = v4391;

    // 0x1425c967b: mov rcx, r10
    rcx = v4391;

    // 0x1425c968c: mov r8, rdx
    r8 = v4418;

    // 0x1425c969a: add r8, rbx
    r8 = v4431;

    // 0x1425c96a4: mov rdi, r9
    rdi = v4443;

    // 0x1425c96ab: add rdi, r8
    rdi = v4435;

    // 0x1425c96cb: add rax, rax
    rax = v4482;

    // 0x1425c96d8: add rdi, r15
    rdi = v4497;

    // 0x1425c96db: mov r15, rdi
    r15 = v4499;

    // 0x1425c96de: sub rdi, rax
    rdi = v4499;

    // 0x1425c9716: mov rsi, r11
    rsi = v4473;

    // 0x1425c975f: mov rax, qword ptr [rbp - 0x40]
    rax = v3916;

    // 0x1425c9763: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4156;

    // 0x1425c9789: mov r15, qword ptr [rbp - 0x38]
    r15 = v3905;

    // 0x1425c97a7: mov rax, qword ptr [rbp - 0x30]
    rax = v4171;

    // 0x1425c97ab: mov rax, qword ptr [rax + rdx]
    rax = v4713;

    // 0x1425c97b6: mov rax, qword ptr [r12 + rdx]
    rax = v4713;

    // 0x1425c97c1: mov rax, qword ptr [r14 + rdx]
    rax = v4713;

    // 0x1425c97c5: mov r12, rdx
    r12 = v4711;

    // 0x1425c97cf: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2829;

    // 0x1425c97d7: add rcx, rsi
    rcx = v4743;

    // 0x1425c97f2: imul rdx, qword ptr [rbp - 0x70]
    rdx = t83;

    // 0x1425c9805: mov rax, rdx
    rax = v4870;

    // 0x1425c9808: and rax, rsi
    rax = t84;

    // 0x1425c980b: lea rcx, [rdx + 2]
    rcx = t85;

    // 0x1425c980f: and rcx, rsi
    rcx = t86;

    // 0x1425c9812: shr rdx, 0x26
    rdx = t87;

    // 0x1425c981d: mov r13d, edx
    r13 = t88;

    // 0x1425c9820: adc r13d, 0
    r13 = t89;

    // 0x1425c9824: shl r13, 0x26
    r13 = t90;

    // 0x1425c9828: or r13, rcx
    r13 = t91;

    // 0x1425c982b: mov al, byte ptr [rbp - 0x58]
    rax = t92;

    // 0x1425c982e: or al, dil
    rax = t92;

    // 0x1425c9831: sub r12, r13
    r12 = t93;

    // 0x1425c9837: imul r12, rcx
    r12 = v4966;

    // 0x1425c9845: mov r10, qword ptr [rbp - 0x20]
    r10 = v3736;

    // 0x1425c9849: mov rsi, r10
    rsi = v4982;

    // 0x1425c984c: xor rsi, rdx
    rsi = t94;

    // 0x1425c984f: imul rsi, rdx
    rsi = t95;

    // 0x1425c9853: mov rcx, rsi
    rcx = v4993;

    // 0x1425c9856: shr rcx, 0x3c
    rcx = t96;

    // 0x1425c985a: mov r9, rsi
    r9 = v4993;

    // 0x1425c985d: shr r9, 0x20
    r9 = t97;

    // 0x1425c9861: shr r9, cl
    r9 = t98;

    // 0x1425c986e: mov r8, r10
    r8 = v4982;

    // 0x1425c9871: mov r11, r10
    r11 = v4982;

    // 0x1425c9874: xor r8, rdi
    r8 = t99;

    // 0x1425c9877: imul r8, rdi
    r8 = t100;

    // 0x1425c987b: mov rcx, r8
    rcx = v5035;

    // 0x1425c987e: shr rcx, 0x3c
    rcx = t101;

    // 0x1425c9882: mov r10, r8
    r10 = v5035;

    // 0x1425c9885: shr r10, 0x20
    r10 = t102;

    // 0x1425c9889: shr r10, cl
    r10 = t103;

    // 0x1425c988c: xor r9, rsi
    r9 = t104;

    // 0x1425c988f: imul r9, rdx
    r9 = t105;

    // 0x1425c9893: xor r10, r8
    r10 = t106;

    // 0x1425c9896: imul r10, rdi
    r10 = t107;

    // 0x1425c98a4: mov rdi, r11
    rdi = v5026;

    // 0x1425c98a7: xor rdi, rsi
    rdi = t108;

    // 0x1425c98aa: imul rdi, rsi
    rdi = t109;

    // 0x1425c98ae: mov rcx, rdi
    rcx = v5097;

    // 0x1425c98b1: shr rcx, 0x3c
    rcx = t110;

    // 0x1425c98b5: mov rdx, rdi
    rdx = v5097;

    // 0x1425c98b8: shr rdx, 0x20
    rdx = t111;

    // 0x1425c98bc: shr rdx, cl
    rdx = t112;

    // 0x1425c98bf: xor rdx, rdi
    rdx = t113;

    // 0x1425c98c2: imul rdx, rsi
    rdx = t114;

    // 0x1425c98c6: xor rdx, r9
    rdx = t115;

    // 0x1425c98d3: mov rdi, r11
    rdi = v5026;

    // 0x1425c98d6: xor rdi, rsi
    rdi = t116;

    // 0x1425c98d9: imul rdi, rsi
    rdi = t117;

    // 0x1425c98dd: mov rcx, rdi
    rcx = v5155;

    // 0x1425c98e0: shr rcx, 0x3c
    rcx = t118;

    // 0x1425c98e4: mov r8, rdi
    r8 = v5155;

    // 0x1425c98e7: shr r8, 0x20
    r8 = t119;

    // 0x1425c98eb: shr r8, cl
    r8 = t120;

    // 0x1425c98f8: xor rcx, rdx
    rcx = t121;

    // 0x1425c98fb: xor r8, rdi
    r8 = t122;

    // 0x1425c98fe: imul r8, rsi
    r8 = t123;

    // 0x1425c9902: xor r8, r9
    r8 = t124;

    // 0x1425c990f: xor rsi, r8
    rsi = t125;

    // 0x1425c9912: xor r10, r9
    r10 = t126;

    // 0x1425c9926: add rdi, r10
    rdi = t127;

    // 0x1425c992b: or rsi, rcx
    rsi = t128;

    // 0x1425c992e: sete dl
    rdx = t129;

    // 0x1425c993b: mov r8, r11
    r8 = v5026;

    // 0x1425c993e: xor r8, rsi
    r8 = t130;

    // 0x1425c9941: imul r8, rsi
    r8 = t131;

    // 0x1425c9945: mov rcx, r8
    rcx = v5275;

    // 0x1425c9948: shr rcx, 0x3c
    rcx = t132;

    // 0x1425c994c: mov r10, r8
    r10 = v5275;

    // 0x1425c994f: shr r10, 0x20
    r10 = t133;

    // 0x1425c9953: shr r10, cl
    r10 = t134;

    // 0x1425c9956: xor r10, r8
    r10 = t135;

    // 0x1425c9959: imul r10, rsi
    r10 = t136;

    // 0x1425c995d: xor r10, r9
    r10 = t137;

    // 0x1425c9972: sete cl
    rcx = t138;

    // 0x1425c9975: and ecx, edx
    rcx = t139;

    // 0x1425c9977: mov rbx, rcx
    rbx = v5337;

    // 0x1425c998b: mov r9, qword ptr [rbp - 0x68]
    r9 = v2792;

    // 0x1425c998f: mov r8, r9
    r8 = v5359;

    // 0x1425c9992: xor r8, rdx
    r8 = t140;

    // 0x1425c9995: imul r8, rdx
    r8 = t141;

    // 0x1425c9999: mov rcx, r8
    rcx = v5370;

    // 0x1425c999c: shr rcx, 0x3c
    rcx = t142;

    // 0x1425c99a0: mov rsi, r8
    rsi = v5370;

    // 0x1425c99a3: shr rsi, 0x20
    rsi = t143;

    // 0x1425c99a7: shr rsi, cl
    rsi = t144;

    // 0x1425c99b4: mov r11, r9
    r11 = v5359;

    // 0x1425c99b7: mov r14, r9
    r14 = v5359;

    // 0x1425c99ba: xor r11, r10
    r11 = t145;

    // 0x1425c99bd: imul r11, r10
    r11 = t146;

    // 0x1425c99c1: mov rcx, r11
    rcx = v5412;

    // 0x1425c99c4: shr rcx, 0x3c
    rcx = t147;

    // 0x1425c99c8: mov r9, r11
    r9 = v5412;

    // 0x1425c99cb: shr r9, 0x20
    r9 = t148;

    // 0x1425c99cf: shr r9, cl
    r9 = t149;

    // 0x1425c99d2: xor rsi, r8
    rsi = t150;

    // 0x1425c99d5: imul rsi, rdx
    rsi = t151;

    // 0x1425c99d9: xor r9, r11
    r9 = t152;

    // 0x1425c99dc: imul r9, r10
    r9 = t153;

    // 0x1425c99e0: xor rsi, r9
    rsi = t154;

    // 0x1425c99ed: xor rdx, rsi
    rdx = t155;

    // 0x1425c99fa: mov r8, r14
    r8 = v5403;

    // 0x1425c99fd: xor r8, rsi
    r8 = t156;

    // 0x1425c9a00: imul r8, rsi
    r8 = t157;

    // 0x1425c9a04: mov rcx, r8
    rcx = v5490;

    // 0x1425c9a07: shr rcx, 0x3c
    rcx = t158;

    // 0x1425c9a0b: mov r10, r8
    r10 = v5490;

    // 0x1425c9a0e: shr r10, 0x20
    r10 = t159;

    // 0x1425c9a12: shr r10, cl
    r10 = t160;

    // 0x1425c9a15: xor r10, r8
    r10 = t161;

    // 0x1425c9a18: imul r10, rsi
    r10 = t162;

    // 0x1425c9a1c: xor r10, r9
    r10 = t163;

    // 0x1425c9a29: xor rsi, r10
    rsi = t164;

    // 0x1425c9a36: mov r10, r14
    r10 = v5403;

    // 0x1425c9a39: xor r10, r8
    r10 = t165;

    // 0x1425c9a3c: imul r10, r8
    r10 = t166;

    // 0x1425c9a40: mov rcx, r10
    rcx = v5557;

    // 0x1425c9a43: shr rcx, 0x3c
    rcx = t167;

    // 0x1425c9a47: mov r11, r10
    r11 = v5557;

    // 0x1425c9a4a: shr r11, 0x20
    r11 = t168;

    // 0x1425c9a4e: shr r11, cl
    r11 = t169;

    // 0x1425c9a51: or rsi, rdx
    rsi = t170;

    // 0x1425c9a54: xor r11, r10
    r11 = t171;

    // 0x1425c9a57: imul r11, r8
    r11 = t172;

    // 0x1425c9a5b: xor r11, r9
    r11 = t173;

    // 0x1425c9a68: xor rcx, r11
    rcx = t174;

    // 0x1425c9a6b: imul rdi, rbx
    rdi = t175;

    // 0x1425c9a6f: mov rdx, r15
    rdx = v4763;

    // 0x1425c9a72: mov rax, qword ptr [rbp - 0x18]
    rax = v4247;

    // 0x1425c9a86: sub rbx, rdi
    rbx = t176;

    // 0x1425c9a90: or rcx, rsi
    rcx = t177;

    // 0x1425c9a93: sete r15b
    r15 = t178;

    // 0x1425c9aa1: mov rsi, r14
    rsi = v5403;

    // 0x1425c9aa4: xor rsi, rdx
    rsi = t179;

    // 0x1425c9aa7: imul rsi, rdx
    rsi = t180;

    // 0x1425c9aab: mov rcx, rsi
    rcx = v5687;

    // 0x1425c9aae: shr rcx, 0x3c
    rcx = t181;

    // 0x1425c9ab2: mov r8, rsi
    r8 = v5687;

    // 0x1425c9ab5: shr r8, 0x20
    r8 = t182;

    // 0x1425c9ab9: shr r8, cl
    r8 = t183;

    // 0x1425c9abc: xor r8, rsi
    r8 = t184;

    // 0x1425c9abf: imul r8, rdx
    r8 = t185;

    // 0x1425c9ac3: xor r8, r9
    r8 = t186;

    // 0x1425c9acd: add rbx, rdi
    rbx = v5620;

    // 0x1425c9ad0: mov rcx, r8
    rcx = v5727;

    // 0x1425c9ad3: sub rcx, rbx
    rcx = t187;

    // 0x1425c9ae0: add rdi, rcx
    rdi = t188;

    // 0x1425c9af2: mov rsi, r14
    rsi = v5773;

    // 0x1425c9afc: mov rcx, rsi
    rcx = v5786;

    // 0x1425c9b03: mov r8, rsi
    r8 = v5786;

    // 0x1425c9b17: mov r10, r14
    r10 = v5773;

    // 0x1425c9b21: mov rcx, r10
    rcx = v5826;

    // 0x1425c9b28: mov r11, r10
    r11 = v5826;

    // 0x1425c9b5a: mov r9, r14
    r9 = v5773;

    // 0x1425c9b64: mov rcx, r9
    rcx = v5904;

    // 0x1425c9b6b: mov r10, r9
    r10 = v5904;

    // 0x1425c9ba7: mov r9, r14
    r9 = v5773;

    // 0x1425c9bb1: mov rcx, r9
    rcx = v6002;

    // 0x1425c9bb8: mov r10, r9
    r10 = v6002;

    // 0x1425c9be0: mov r9, rdx
    r9 = v6073;

    // 0x1425c9bed: mov rsi, r14
    rsi = v5773;

    // 0x1425c9bf7: mov rcx, rsi
    rcx = v6088;

    // 0x1425c9bfe: mov r10, rsi
    r10 = v6088;

    // 0x1425c9c23: add rdi, rbx
    rdi = v5745;

    // 0x1425c9c26: mov rcx, r10
    rcx = v6148;

    // 0x1425c9c29: sub rcx, rdi
    rcx = t189;

    // 0x1425c9c36: add r11, rcx
    r11 = t190;

    // 0x1425c9c3d: add r11, rdi
    r11 = v6166;

    // 0x1425c9c4a: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3764;

    // 0x1425c9c4e: mov r8, rsi
    r8 = v6208;

    // 0x1425c9c51: xor r8, rdi
    r8 = v6206;

    // 0x1425c9c58: mov rcx, r8
    rcx = v6219;

    // 0x1425c9c5f: mov rdx, r8
    rdx = v6219;

    // 0x1425c9c66: shr rdx, cl
    rdx = v6234;

    // 0x1425c9c73: mov r10, rsi
    r10 = v6208;

    // 0x1425c9c76: mov rbx, rsi
    rbx = v6208;

    // 0x1425c9c79: xor r10, r9
    r10 = v6248;

    // 0x1425c9c80: mov rcx, r10
    rcx = v6261;

    // 0x1425c9c87: mov rsi, r10
    rsi = v6261;

    // 0x1425c9cb9: mov rdi, rbx
    rdi = v6252;

    // 0x1425c9cbc: xor rdi, rdx
    rdi = v6328;

    // 0x1425c9cc3: mov rcx, rdi
    rcx = v6339;

    // 0x1425c9cca: mov r9, rdi
    r9 = v6339;

    // 0x1425c9cd1: shr r9, cl
    r9 = v6354;

    // 0x1425c9ceb: mov rax, qword ptr [rbp - 0x38]
    rax = v3905;

    // 0x1425c9cf1: mov r15, qword ptr [rbp - 0x10]
    r15 = v2829;

    // 0x1425c9d02: sub rdi, r11
    rdi = t191;

    // 0x1425c9d20: mov r9, rbx
    r9 = v6252;

    // 0x1425c9d23: xor r9, r8
    r9 = v6444;

    // 0x1425c9d2a: mov rcx, r9
    rcx = v6455;

    // 0x1425c9d31: mov r10, r9
    r10 = v6455;

    // 0x1425c9d65: mov r10, r8
    r10 = v6525;

    // 0x1425c9d79: mov r8, rbx
    r8 = v6252;

    // 0x1425c9d7c: xor r8, rdx
    r8 = v6545;

    // 0x1425c9d83: mov rcx, r8
    rcx = v6556;

    // 0x1425c9d8a: mov r9, r8
    r9 = v6556;

    // 0x1425c9d9e: lea rcx, [r11 + rdi]
    rcx = v6198;

    // 0x1425c9da2: sub r9, rcx
    r9 = t192;

    // 0x1425c9daf: add rdx, r9
    rdx = t193;

    // 0x1425c9db2: mov r8, qword ptr [rbp - 0x60]
    r8 = v3653;

    // 0x1425c9db6: and r8b, r15b
    r8 = t194;

    // 0x1425c9dbd: neg rcx
    rcx = t195;

    // 0x1425c9dc0: sub rcx, rdx
    rcx = v6636;

    // 0x1425c9dcd: add rsi, rcx
    rsi = t196;

    // 0x1425c9dd0: add r11, qword ptr [rbp - 0xb8]
    r11 = t197;

    // 0x1425c9dd7: add r11, rdi
    r11 = v6662;

    // 0x1425c9dda: add r11, rdx
    r11 = v6670;

    // 0x1425c9df3: add r11, rcx
    r11 = t198;

    // 0x1425c9df6: add r11, rsi
    r11 = v6705;

    // 0x1425c9e0a: imul r15, r13
    r15 = t199;

    // 0x1425c9e18: mov rdx, r14
    rdx = v5773;

    // 0x1425c9e22: mov rcx, rdx
    rcx = v6749;

    // 0x1425c9e29: mov rsi, rdx
    rsi = v6749;

    // 0x1425c9e52: mov rcx, r14
    rcx = v6809;

    // 0x1425c9e59: mov rdx, r14
    rdx = v6809;

    // 0x1425c9e71: mov rax, rdx
    rax = v6845;

    // 0x1425c9e98: mov rsi, rcx
    rsi = v6891;

    // 0x1425c9ecf: mov rdi, rcx
    rdi = v6932;

    // 0x1425c9ed5: mov r8, rdi
    r8 = v6940;

    // 0x1425c9edf: mov r12, rdx
    r12 = v6922;

    // 0x1425c9ee5: mov r9, rdx
    r9 = v6922;

    // 0x1425c9eef: mov rbx, rcx
    rbx = v6932;

    // 0x1425c9ef2: mov rdi, rcx
    rdi = v6932;

    // 0x1425c9f00: mov rax, r12
    rax = v6962;

    // 0x1425c9f07: mov rcx, rax
    rcx = v7016;

    // 0x1425c9f11: mov r10, r9
    r10 = v6978;

    // 0x1425c9f18: mov rax, r10
    rax = v7035;

    // 0x1425c9f1f: mov r8, r12
    r8 = v6962;

    // 0x1425c9f26: mov r11, r8
    r11 = v7050;

    // 0x1425c9f2d: add r11, rcx
    r11 = v7020;

    // 0x1425c9f30: mov r13, r11
    r13 = v7063;

    // 0x1425c9f33: add r11, rax
    r11 = v7041;

    // 0x1425c9f36: mov rax, qword ptr [rbp - 0x20]
    rax = v3736;

    // 0x1425c9f3a: sub r15, rax
    r15 = t200;

    // 0x1425c9f42: add r15, rax
    r15 = v7081;

    // 0x1425c9f59: mov rax, r15
    rax = v7116;

    // 0x1425c9f69: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4870;

    // 0x1425c9f6d: lea r14, [r15 + rcx]
    r14 = t201;

    // 0x1425c9f78: mov rcx, r14
    rcx = v7137;

    // 0x1425c9f7b: and rcx, rsi
    rcx = t202;

    // 0x1425c9f88: add r14, r11
    r14 = v7137;

    // 0x1425c9f92: and r14, rsi
    r14 = t203;

    // 0x1425c9f95: mov rsi, r15
    rsi = v7116;

    // 0x1425c9fa9: seta r15b
    r15 = t204;

    // 0x1425c9fb0: mov rax, qword ptr [rbp - 0x30]
    rax = v4905;

    // 0x1425c9fb4: lea eax, [rsi + rax]
    rax = t205;

    // 0x1425c9fb7: adc r15d, eax
    r15 = t206;

    // 0x1425c9fba: mov rax, rdi
    rax = v6987;

    // 0x1425c9fe1: mov r13, qword ptr [rbp - 0xd0]
    r13 = v6940;

    // 0x1425c9ff1: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6932;

    // 0x1425ca008: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7159;

    // 0x1425ca02c: mov rax, r11
    rax = v7073;

    // 0x1425ca047: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6871;

    // 0x1425ca04e: sub r14, rcx
    r14 = t207;

    // 0x1425ca05b: add rsi, r14
    rsi = t208;

    // 0x1425ca05e: add r15d, ebx
    r15 = t206;

    // 0x1425ca061: mov rax, r15
    rax = v7497;

    // 0x1425ca064: shl rax, 0x26
    rax = t209;

    // 0x1425ca068: add rsi, rax
    rsi = t210;

    // 0x1425ca089: mov rdi, rdx
    rdi = v7534;

    // 0x1425ca08c: mov r10, qword ptr [rbp - 0x28]
    r10 = v4870;

    // 0x1425ca090: sub rdi, r10
    rdi = t211;

    // 0x1425ca093: mov rcx, rdi
    rcx = v7546;

    // 0x1425ca096: sub rdi, qword ptr [rbp - 0xe0]
    rdi = t212;

    // 0x1425ca09d: neg r10
    r10 = t213;

    // 0x1425ca0a0: and r10, r12
    r10 = t214;

    // 0x1425ca0a3: mov rax, rdx
    rax = v7534;

    // 0x1425ca0aa: mov r13, rdx
    r13 = v7534;

    // 0x1425ca0b0: and rcx, r12
    rcx = t215;

    // 0x1425ca0b6: mov r14, rdi
    r14 = v7556;

    // 0x1425ca0b9: and r14, r12
    r14 = t216;

    // 0x1425ca0c2: seta r9b
    r9 = t217;

    // 0x1425ca0c6: sub rdi, r11
    rdi = v7556;

    // 0x1425ca0c9: and rdi, r12
    rdi = t218;

    // 0x1425ca0d6: mov r10, qword ptr [rbp - 0x30]
    r10 = v4905;

    // 0x1425ca0da: sbb r10d, -1
    r10 = t219;

    // 0x1425ca0de: add r10d, dword ptr [rbp - 0xf0]
    r10 = t220;

    // 0x1425ca0e9: sbb r10d, -1
    r10 = t221;

    // 0x1425ca0f1: sbb r10d, -1
    r10 = t221;

    // 0x1425ca0f5: add r10d, ebx
    r10 = t221;

    // 0x1425ca0fb: adc eax, 0
    rax = t222;

    // 0x1425ca101: adc eax, r9d
    rax = t223;

    // 0x1425ca104: sub eax, r10d
    rax = t224;

    // 0x1425ca107: mov ecx, eax
    rcx = t224;

    // 0x1425ca109: shr ecx, 0x19
    rcx = t225;

    // 0x1425ca10c: and ecx, 1
    rcx = t226;

    // 0x1425ca113: shr r15d, 0x19
    r15 = t227;

    // 0x1425ca117: and r15d, 1
    r15 = t228;

    // 0x1425ca11b: xor r15b, dl
    r15 = t229;

    // 0x1425ca120: xor bl, cl
    rbx = t230;

    // 0x1425ca122: and bl, r15b
    rbx = t231;

    // 0x1425ca125: xor bl, cl
    rbx = t232;

    // 0x1425ca127: shl rax, 0x26
    rax = t233;

    // 0x1425ca12b: or rax, rdi
    rax = t234;

    // 0x1425ca138: mov r9, rax
    r9 = v7857;

    // 0x1425ca13b: xor r9, r8
    r9 = t235;

    // 0x1425ca13e: imul r9, r8
    r9 = t236;

    // 0x1425ca142: mov rcx, r9
    rcx = v7875;

    // 0x1425ca145: shr rcx, 0x3c
    rcx = t237;

    // 0x1425ca149: mov rdi, r9
    rdi = v7875;

    // 0x1425ca14c: shr rdi, 0x20
    rdi = t238;

    // 0x1425ca150: shr rdi, cl
    rdi = t239;

    // 0x1425ca15d: mov r11, rax
    r11 = v7857;

    // 0x1425ca160: xor r11, r10
    r11 = t240;

    // 0x1425ca163: imul r11, r10
    r11 = t241;

    // 0x1425ca167: mov rcx, r11
    rcx = v7915;

    // 0x1425ca16a: shr rcx, 0x3c
    rcx = t242;

    // 0x1425ca16e: mov r14, r11
    r14 = v7915;

    // 0x1425ca171: shr r14, 0x20
    r14 = t243;

    // 0x1425ca175: shr r14, cl
    r14 = t244;

    // 0x1425ca178: xor rdi, r9
    rdi = t245;

    // 0x1425ca17b: imul rdi, r8
    rdi = t246;

    // 0x1425ca17f: xor r14, r11
    r14 = t247;

    // 0x1425ca182: imul r14, r10
    r14 = t248;

    // 0x1425ca186: xor r14, rdi
    r14 = t249;

    // 0x1425ca193: xor r8, r14
    r8 = t250;

    // 0x1425ca1a0: mov r10, rax
    r10 = v7857;

    // 0x1425ca1a3: xor r10, r9
    r10 = t251;

    // 0x1425ca1a6: imul r10, r9
    r10 = t252;

    // 0x1425ca1aa: mov rcx, r10
    rcx = v7993;

    // 0x1425ca1ad: shr rcx, 0x3c
    rcx = t253;

    // 0x1425ca1b1: mov r11, r10
    r11 = v7993;

    // 0x1425ca1b4: shr r11, 0x20
    r11 = t254;

    // 0x1425ca1b8: shr r11, cl
    r11 = t255;

    // 0x1425ca1bb: xor r11, r10
    r11 = t256;

    // 0x1425ca1be: imul r11, r9
    r11 = t257;

    // 0x1425ca1c2: xor r11, rdi
    r11 = t258;

    // 0x1425ca1cf: xor r9, r11
    r9 = t259;

    // 0x1425ca1d2: or r9, r8
    r9 = t260;

    // 0x1425ca1df: xor rax, r8
    rax = t261;

    // 0x1425ca1e2: imul rax, r8
    rax = t262;

    // 0x1425ca1e6: mov rcx, rax
    rcx = v8065;

    // 0x1425ca1e9: shr rcx, 0x3c
    rcx = t263;

    // 0x1425ca1ed: mov r10, rax
    r10 = v8065;

    // 0x1425ca1f0: shr r10, 0x20
    r10 = t264;

    // 0x1425ca1f4: shr r10, cl
    r10 = t265;

    // 0x1425ca1f7: xor r10, rax
    r10 = t266;

    // 0x1425ca1fa: imul r10, r8
    r10 = t267;

    // 0x1425ca1fe: xor r10, rdi
    r10 = t268;

    // 0x1425ca20b: xor rax, r10
    rax = t269;

    // 0x1425ca20e: or rax, r9
    rax = t270;

    // 0x1425ca211: not bl
    rbx = t271;

    // 0x1425ca213: setne al
    rax = t272;

    // 0x1425ca216: and al, bl
    rax = t273;

    // 0x1425ca218: xor dl, al
    rdx = t274;

    // 0x1425ca21a: and dl, r15b
    rdx = t275;

    // 0x1425ca21d: xor dl, al
    rdx = t276;

    // 0x1425ca21f: movzx eax, dl
    rax = t277;

    // 0x1425ca226: imul rsi, rax
    rsi = t278;

    // 0x1425ca22a: add rsi, qword ptr [rbp - 0x90]
    rsi = t279;

    // 0x1425ca23b: imul rax, rsi
    rax = t280;

    // 0x1425ca23f: mov r9, qword ptr [rbp - 0xf8]
    r9 = v7095;

    // 0x1425ca246: sub rax, r9
    rax = t281;

    // 0x1425ca253: add rdi, rax
    rdi = t282;

    // 0x1425ca260: imul rax, rsi
    rax = t283;

    // 0x1425ca269: sub rax, r9
    rax = t284;

    // 0x1425ca26c: sub rax, rdi
    rax = v8223;

    // 0x1425ca279: add rsi, rax
    rsi = t285;

    // 0x1425ca27c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3905;

    // 0x1425ca288: mov r10, qword ptr [rbp - 0x120]
    r10 = v4813;

    // 0x1425ca28f: mov r8, r10
    r8 = v8268;

    // 0x1425ca295: sub r8, r9
    r8 = t286;

    // 0x1425ca2a2: mov rax, qword ptr [rbp - 0x70]
    rax = v3697;

    // 0x1425ca2a6: imul r13, rax
    r13 = t287;

    // 0x1425ca2aa: sub rax, r9
    rax = t288;

    // 0x1425ca2ad: sub r13, r9
    r13 = t289;

    // 0x1425ca2b0: add r9, rdi
    r9 = v8193;

    // 0x1425ca2b3: sub r8, rdi
    r8 = v8279;

    // 0x1425ca2b6: sub rax, rdi
    rax = v8295;

    // 0x1425ca2b9: sub r13, rdi
    r13 = v8303;

    // 0x1425ca2c1: add r9, rsi
    r9 = v8311;

    // 0x1425ca2c4: sub r8, rsi
    r8 = v8319;

    // 0x1425ca2c7: sub rax, rsi
    rax = v8327;

    // 0x1425ca2ca: sub r13, rsi
    r13 = v8335;

    // 0x1425ca2cd: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6418;

    // 0x1425ca2d5: add r9, r8
    r9 = v8347;

    // 0x1425ca2d8: sub rax, r8
    rax = v8363;

    // 0x1425ca2db: sub r13, r8
    r13 = v8371;

    // 0x1425ca2de: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6525;

    // 0x1425ca2e9: add r9, rax
    r9 = v8385;

    // 0x1425ca2ec: sub r13, rax
    r13 = v8401;

    // 0x1425ca2ef: mov r8, qword ptr [rbp - 0x10]
    r8 = v6686;

    // 0x1425ca2f7: add r13, r9
    r13 = v8415;

    // 0x1425ca309: mov rax, qword ptr [rbp - 0x158]
    rax = v3710;

    // 0x1425ca310: imul r11, rax
    r11 = t290;

    // 0x1425ca314: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3790;

    // 0x1425ca31b: sub rax, rcx
    rax = t291;

    // 0x1425ca326: or r14, rdi
    r14 = v8474;

    // 0x1425ca329: mov r9, rdi
    r9 = v8409;

    // 0x1425ca32c: imul rax, r14
    rax = v8464;

    // 0x1425ca330: sub r11, rcx
    r11 = t292;

    // 0x1425ca333: sub r11, rax
    r11 = t293;

    // 0x1425ca336: mov rdi, r8
    rdi = v8431;

    // 0x1425ca33d: add r11, rax
    r11 = v8490;

    // 0x1425ca340: add r11, rcx
    r11 = t294;

    // 0x1425ca351: mov rax, qword ptr [rbp - 0x168]
    rax = v3723;

    // 0x1425ca360: add rcx, rax
    rcx = v8545;

    // 0x1425ca367: mov rax, qword ptr [rbp - 0x20]
    rax = v3736;

    // 0x1425ca36b: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4800;

    // 0x1425ca372: sub rax, rcx
    rax = t295;

    // 0x1425ca375: or r14, r8
    r14 = v8481;

    // 0x1425ca378: imul rax, r14
    rax = v8578;

    // 0x1425ca37c: add rax, rcx
    rax = t296;

    // 0x1425ca383: mov rax, qword ptr [rbp - 0x170]
    rax = v3820;

    // 0x1425ca38a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2792;

    // 0x1425ca38e: sub rax, rcx
    rax = t297;

    // 0x1425ca391: or r9, rsi
    r9 = v8379;

    // 0x1425ca398: or rdi, r9
    rdi = v8628;

    // 0x1425ca39f: add rdi, rcx
    rdi = v8618;

    // 0x1425ca3a6: mov r9, r10
    r9 = v8268;

    // 0x1425ca3ac: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3777;

    // 0x1425ca3b3: or eax, esi
    rax = t298;

    // 0x1425ca3b5: lea edi, [r10 + rsi]
    rdi = t299;

    // 0x1425ca3b9: mov r12d, edi
    r12 = t299;

    // 0x1425ca3bc: sub edi, eax
    rdi = t300;

    // 0x1425ca3be: mov ebx, esi
    rbx = t301;

    // 0x1425ca3c5: and ebx, eax
    rbx = t302;

    // 0x1425ca3c7: and r12d, eax
    r12 = t303;

    // 0x1425ca3ca: and edi, eax
    rdi = t304;

    // 0x1425ca3d5: mov r8, rsi
    r8 = v8680;

    // 0x1425ca3d8: shr r8, 0x18
    r8 = t305;

    // 0x1425ca3dc: mov r15d, r8d
    r15 = t306;

    // 0x1425ca3df: and r15d, ecx
    r15 = t307;

    // 0x1425ca3e2: lea eax, [r10 + r8]
    rax = t308;

    // 0x1425ca3e6: or r8d, r10d
    r8 = t309;

    // 0x1425ca3ef: seta r11b
    r11 = t310;

    // 0x1425ca3f8: seta bl
    rbx = t311;

    // 0x1425ca3fb: add eax, r11d
    rax = t312;

    // 0x1425ca3fe: mov r12d, eax
    r12 = t312;

    // 0x1425ca401: and r12d, ecx
    r12 = t313;

    // 0x1425ca404: sub eax, r8d
    rax = t314;

    // 0x1425ca407: sub eax, ebx
    rax = t315;

    // 0x1425ca409: and ecx, eax
    rcx = t316;

    // 0x1425ca40b: shl rax, 0x18
    rax = t317;

    // 0x1425ca40f: or rdi, rax
    rdi = t318;

    // 0x1425ca416: shr rsi, 0x30
    rsi = t319;

    // 0x1425ca41d: or edx, esi
    rdx = t320;

    // 0x1425ca424: seta al
    rax = t321;

    // 0x1425ca427: add r10d, r11d
    r10 = t322;

    // 0x1425ca434: sete r15b
    r15 = t323;

    // 0x1425ca438: and r15d, r11d
    r15 = t324;

    // 0x1425ca43b: or r15d, eax
    r15 = t325;

    // 0x1425ca443: seta al
    rax = t326;

    // 0x1425ca446: add r8d, ebx
    r8 = t327;

    // 0x1425ca449: neg r8d
    r8 = t328;

    // 0x1425ca456: sete r10b
    r10 = t329;

    // 0x1425ca45a: and r10d, ebx
    r10 = t330;

    // 0x1425ca45d: or r10d, eax
    r10 = t331;

    // 0x1425ca460: add r10d, edx
    r10 = t332;

    // 0x1425ca463: imul r10d, dword ptr [rbp - 0x84]
    r10 = t333;

    // 0x1425ca46b: add r9d, esi
    r9 = t334;

    // 0x1425ca46e: add r9d, r15d
    r9 = t335;

    // 0x1425ca471: add r9d, r10d
    r9 = t336;

    // 0x1425ca47e: and rax, rdi
    rax = t337;

    // 0x1425ca481: shl r9, 0x30
    r9 = t338;

    // 0x1425ca485: or rax, r9
    rax = t339;

    // 0x1425ca488: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3751;

    // 0x1425ca48c: sub rcx, rax
    rcx = t340;

    // 0x1425ca48f: imul rcx, r14
    rcx = v9081;

    // 0x1425ca493: add rcx, rax
    rcx = t341;

    // 0x1425ca4a4: mov rax, qword ptr [rbp - 0x78]
    rax = v3764;

    // 0x1425ca4ba: mov rdx, qword ptr [rbp - 0x148]
    rdx = v4743;

    // 0x1425ca4c4: mov rcx, rax
    rcx = v9128;

    // 0x1425ca4cc: add rdx, rcx
    rdx = v9126;

    // 0x1425ca4cf: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6932;

    // 0x1425ca4db: add rcx, rsi
    rcx = v9160;

    // 0x1425ca4de: sub rax, rcx
    rax = v9128;

    // 0x1425ca4e4: sub r8, rsi
    r8 = v9180;

    // 0x1425ca4ec: sub rax, r8
    rax = v9172;

    // 0x1425ca4f7: lea rcx, [rdx + rsi]
    rcx = v9142;

    // 0x1425ca4fb: sub rdi, rsi
    rdi = v9212;

    // 0x1425ca4fe: add rcx, r8
    rcx = v9220;

    // 0x1425ca501: sub rdi, r8
    rdi = v9222;

    // 0x1425ca504: add rcx, rax
    rcx = v9230;

    // 0x1425ca507: sub rdi, rax
    rdi = v9238;

    // 0x1425ca50f: add rdi, rcx
    rdi = v9246;

    // 0x1425ca512: imul r14, qword ptr [rbp - 0x188]
    r14 = v3284;

    // 0x1425ca51a: mov rax, qword ptr [rbp - 0x50]
    rax = v3852;

    // 0x1425ca525: add rax, r14
    rax = t342;

    // 0x1425ca52c: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6845;

    // 0x1425ca546: mov rdx, rcx
    rdx = v9325;

    // 0x1425ca559: mov rsi, qword ptr [rbp - 0x100]
    rsi = v7177;

    // 0x1425ca560: mov r12d, esi
    r12 = t343;

    // 0x1425ca563: sub r12d, ebx
    r12 = t344;

    // 0x1425ca566: mov rax, qword ptr [rbp - 0x30]
    rax = v8162;

    // 0x1425ca56a: imul r12d, eax
    r12 = t345;

    // 0x1425ca56e: add r12d, ecx
    r12 = t346;

    // 0x1425ca584: and r12d, r9d
    r12 = t347;

    // 0x1425ca598: mov r11d, esi
    r11 = t348;

    // 0x1425ca59b: shr r11d, 0xf
    r11 = t349;

    // 0x1425ca59f: sub r11d, ecx
    r11 = t350;

    // 0x1425ca5a2: imul r11d, eax
    r11 = t351;

    // 0x1425ca5ad: seta r8b
    r8 = t352;

    // 0x1425ca5b1: add r11d, ecx
    r11 = t353;

    // 0x1425ca5b4: add r11d, r8d
    r11 = t354;

    // 0x1425ca5b7: add edx, r11d
    rdx = t355;

    // 0x1425ca5ba: and r9d, edx
    r9 = t356;

    // 0x1425ca5bd: shl edx, 0xf
    rdx = t357;

    // 0x1425ca5c0: or edx, r12d
    rdx = t358;

    // 0x1425ca5cd: mov rcx, rsi
    rcx = v9360;

    // 0x1425ca5d0: shr rcx, 0x1e
    rcx = t359;

    // 0x1425ca5d4: sub cl, bl
    rcx = t360;

    // 0x1425ca5d6: mul cl
    rax = t361;

    // 0x1425ca5d8: add al, r10b
    rax = t362;

    // 0x1425ca5df: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x1425ca5e6: mov r14, qword ptr [rbp - 0x118]
    r14 = v6713;

    // 0x1425ca5f6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8524;

    // 0x1425ca5ff: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8555;

    // 0x1425ca608: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8597;

    // 0x1425ca611: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8657;

    // 0x1425ca61d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v9093;

    // 0x1425ca631: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9288;

    // 0x1425ca63d: seta cl
    rcx = t363;

    // 0x1425ca647: sete bl
    rbx = t364;

    // 0x1425ca64a: and r8b, bl
    r8 = t365;

    // 0x1425ca64d: or r8b, cl
    r8 = t366;

    // 0x1425ca650: add r8b, al
    r8 = t367;

    // 0x1425ca653: movzx eax, r8b
    rax = t368;

    // 0x1425ca657: shl eax, 0x1e
    rax = t369;

    // 0x1425ca65a: and edx, 0x3fffffff
    rdx = t370;

    // 0x1425ca660: or edx, eax
    rdx = t371;

    // 0x1425ca66c: imul rsi, rdx
    rsi = t372;

    // 0x1425ca67a: imul rcx, rdx
    rcx = t373;

    // 0x1425ca67e: mov rdi, qword ptr [rbp - 0x190]
    rdi = v3803;

    // 0x1425ca685: sub rsi, rdi
    rsi = t374;

    // 0x1425ca688: mov r8, qword ptr [rbp - 0x40]
    r8 = v5960;

    // 0x1425ca690: lea rax, [rsi + rdi]
    rax = v9778;

    // 0x1425ca694: sub rcx, rax
    rcx = t375;

    // 0x1425ca697: mov r9, qword ptr [rbp - 0x18]
    r9 = v6119;

    // 0x1425ca69f: add rax, rcx
    rax = v9794;

    // 0x1425ca6a2: add rcx, rsi
    rcx = v9790;

    // 0x1425ca6a8: mov rdx, rcx
    rdx = v9826;

    // 0x1425ca6ab: sub rdx, rdi
    rdx = t376;

    // 0x1425ca6ae: add rdx, qword ptr [rbp - 0x180]
    rdx = t377;

    // 0x1425ca6b5: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6418;

    // 0x1425ca6bd: add rax, rdx
    rax = v9810;

    // 0x1425ca6c0: sub rcx, rdx
    rcx = v9826;

    // 0x1425ca6cd: imul rdx, rdi
    rdx = t378;

    // 0x1425ca6d1: add rdx, rcx
    rdx = v9876;

    // 0x1425ca6d4: mov r10, qword ptr [rbp - 0x98]
    r10 = v6525;

    // 0x1425ca6df: add rax, rcx
    rax = v9858;

    // 0x1425ca6e2: sub rdx, rcx
    rdx = v9880;

    // 0x1425ca6e5: mov r11, qword ptr [rbp - 0x10]
    r11 = v6686;

    // 0x1425ca6ed: add rdx, rax
    rdx = v9894;

    // 0x1425ca702: mov rcx, qword ptr [rbp - 0x160]
    rcx = v5220;

    // 0x1425ca709: sub rax, rcx
    rax = t379;

    // 0x1425ca70c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5628;

    // 0x1425ca714: add rax, rcx
    rax = v9937;

    // 0x1425ca717: mov rdx, qword ptr [rbp - 0x138]
    rdx = v5727;

    // 0x1425ca71e: sub rdx, rax
    rdx = t380;

    // 0x1425ca72b: add rcx, rdx
    rcx = t381;

    // 0x1425ca732: add rcx, rax
    rcx = v9953;

    // 0x1425ca735: mov rdx, qword ptr [rbp - 0x128]
    rdx = v6148;

    // 0x1425ca73c: sub rdx, rcx
    rdx = t382;

    // 0x1425ca749: add rax, rdx
    rax = t383;

    // 0x1425ca750: add rax, rcx
    rax = v9985;

    // 0x1425ca75d: sub rcx, rax
    rcx = t384;

    // 0x1425ca760: add rax, qword ptr [rbp - 0xb8]
    rax = t385;

    // 0x1425ca771: add rdx, rax
    rdx = t386;

    // 0x1425ca778: add rdx, rcx
    rdx = v10045;

    // 0x1425ca78d: mov rcx, qword ptr [rbp - 0x140]
    rcx = v5337;

    // 0x1425ca794: imul rax, rcx
    rax = t387;

    // 0x1425ca7a2: imul rdx, rcx
    rdx = t388;

    // 0x1425ca7b0: add rcx, rdx
    rcx = t389;

    // 0x1425ca7b3: add rcx, 0x6d4
    rcx = t390;

    // 0x1425ca7be: sub rdx, rcx
    rdx = v10086;

    // 0x1425ca7cb: add rsi, rdx
    rsi = t391;

    // 0x1425ca7d2: sub rdx, rsi
    rdx = v10112;

    // 0x1425ca7df: add rdi, rdx
    rdi = t392;

    // 0x1425ca7e6: sub rdx, rdi
    rdx = v10134;

    // 0x1425ca7f3: add r8, rdx
    r8 = t393;

    // 0x1425ca7fa: sub rdx, r8
    rdx = v10156;

    // 0x1425ca807: add r9, rdx
    r9 = t394;

    // 0x1425ca80e: sub rdx, r9
    rdx = v10178;

    // 0x1425ca81b: add r10, rdx
    r10 = t395;

    // 0x1425ca822: add rax, qword ptr [rbp - 0xb0]
    rax = t396;

    // 0x1425ca829: add rax, rcx
    rax = v10222;

    // 0x1425ca82c: add rax, rsi
    rax = v10230;

    // 0x1425ca82f: add rax, rdi
    rax = v10238;

    // 0x1425ca832: add rax, r8
    rax = v10246;

    // 0x1425ca835: add rax, r9
    rax = v10254;

    // 0x1425ca838: add rax, r10
    rax = v10262;

    // 0x1425ca845: add rcx, rax
    rcx = t397;

    // 0x1425ca848: add rcx, r14
    rcx = t398;

    // 0x1425ca852: pop rbp
    rbp = v2057;

    // 0x140472a8b: mov rsp, r12
    rsp = v9590;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8437;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9616;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9629;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9642;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9655;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9668;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9266;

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
    rbx = v9692;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9916;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140472a9b: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t399;
    *(uint8_t*)0x7fff001fee4e = t400;
    *(uint8_t*)0x7fff001fee4d = t401;
    *(uint8_t*)0x7fff001fee4c = t402;
    *(uint8_t*)0x7fff001fee4b = t403;
    *(uint8_t*)0x7fff001fee4a = t404;
    *(uint8_t*)0x7fff001fee49 = t405;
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
    *(uint8_t*)0x7fff001fee77 = t406;
    *(uint8_t*)0x7fff001fee76 = t407;
    *(uint8_t*)0x7fff001fee75 = t408;
    *(uint8_t*)0x7fff001fee74 = t409;
    *(uint8_t*)0x7fff001fee73 = t410;
    *(uint8_t*)0x7fff001fee72 = t411;
    *(uint8_t*)0x7fff001fee71 = t412;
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
    *(uint8_t*)0x7fff001fee97 = t413;
    *(uint8_t*)0x7fff001fee96 = t414;
    *(uint8_t*)0x7fff001fee95 = t415;
    *(uint8_t*)0x7fff001fee94 = t416;
    *(uint8_t*)0x7fff001fee93 = t417;
    *(uint8_t*)0x7fff001fee92 = t418;
    *(uint8_t*)0x7fff001fee91 = t419;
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
    *(uint8_t*)0x7fff001feecf = t420;
    *(uint8_t*)0x7fff001feece = t421;
    *(uint8_t*)0x7fff001feecd = t422;
    *(uint8_t*)0x7fff001feecc = t423;
    *(uint8_t*)0x7fff001feecb = t424;
    *(uint8_t*)0x7fff001feeca = t425;
    *(uint8_t*)0x7fff001feec9 = t426;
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
    *(uint8_t*)0x7fff001fee27 = t427;
    *(uint8_t*)0x7fff001fee26 = t428;
    *(uint8_t*)0x7fff001fee25 = t429;
    *(uint8_t*)0x7fff001fee24 = t430;
    *(uint8_t*)0x7fff001fee23 = t431;
    *(uint8_t*)0x7fff001fee22 = t432;
    *(uint8_t*)0x7fff001fee21 = t433;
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
    *(uint8_t*)0x7fff001fef2f = t434;
    *(uint8_t*)0x7fff001fef2e = t435;
    *(uint8_t*)0x7fff001fef2d = t436;
    *(uint8_t*)0x7fff001fef2c = t437;
    *(uint8_t*)0x7fff001fef2b = t438;
    *(uint8_t*)0x7fff001fef2a = t439;
    *(uint8_t*)0x7fff001fef29 = t440;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t441;
    *(uint8_t*)0x7fff001fef3e = t442;
    *(uint8_t*)0x7fff001fef3d = t443;
    *(uint8_t*)0x7fff001fef3c = t444;
    *(uint8_t*)0x7fff001fef3b = t445;
    *(uint8_t*)0x7fff001fef3a = t446;
    *(uint8_t*)0x7fff001fef39 = t447;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t448;
    *(uint8_t*)0x7fff001fef46 = t449;
    *(uint8_t*)0x7fff001fef45 = t450;
    *(uint8_t*)0x7fff001fef44 = t451;
    *(uint8_t*)0x7fff001fef43 = t452;
    *(uint8_t*)0x7fff001fef42 = t453;
    *(uint8_t*)0x7fff001fef41 = t454;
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
    *(uint8_t*)0x7fff001fef67 = t455;
    *(uint8_t*)0x7fff001fef66 = t456;
    *(uint8_t*)0x7fff001fef65 = t457;
    *(uint8_t*)0x7fff001fef64 = t458;
    *(uint8_t*)0x7fff001fef63 = t459;
    *(uint8_t*)0x7fff001fef62 = t460;
    *(uint8_t*)0x7fff001fef61 = t461;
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
    *(uint8_t*)0x7fff001fef97 = t462;
    *(uint8_t*)0x7fff001fef96 = t463;
    *(uint8_t*)0x7fff001fef95 = t464;
    *(uint8_t*)0x7fff001fef94 = t465;
    *(uint8_t*)0x7fff001fef93 = t466;
    *(uint8_t*)0x7fff001fef92 = t467;
    *(uint8_t*)0x7fff001fef91 = t468;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t469;
    *(uint8_t*)0x7fff001fef9e = t470;
    *(uint8_t*)0x7fff001fef9d = t471;
    *(uint8_t*)0x7fff001fef9c = t472;
    *(uint8_t*)0x7fff001fef9b = t473;
    *(uint8_t*)0x7fff001fef9a = t474;
    *(uint8_t*)0x7fff001fef99 = t475;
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
    *(uint8_t*)0x7fff001fefb7 = t476;
    *(uint8_t*)0x7fff001fefb6 = t477;
    *(uint8_t*)0x7fff001fefb5 = t478;
    *(uint8_t*)0x7fff001fefb4 = t479;
    *(uint8_t*)0x7fff001fefb3 = t480;
    *(uint8_t*)0x7fff001fefb2 = t481;
    *(uint8_t*)0x7fff001fefb1 = t482;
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

    // 0x1403fdc54: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414fd843: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414fd854: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1425c9141: push rbp
    *(uint8_t*)0x7fff001fee37 = t455;
    *(uint8_t*)0x7fff001fee36 = t456;
    *(uint8_t*)0x7fff001fee35 = t457;
    *(uint8_t*)0x7fff001fee34 = t458;
    *(uint8_t*)0x7fff001fee33 = t459;
    *(uint8_t*)0x7fff001fee32 = t460;
    *(uint8_t*)0x7fff001fee31 = t461;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1425c916e: cmp r9, rax
    *(bytes<0>*)<sym> = 0x53423163c2a17e2b;

    // 0x1425c9171: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1425c9181: cmp r9, rax
    *(bytes<0>*)<sym> = 0x53423163c2a17e2c;

    // 0x1425c918a: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2829;

    // 0x1425c91a8: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2857;

    // 0x1425c91d6: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2907;

    // 0x1425c91dd: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x1425c9219: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2989;

    // 0x1425c92ad: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x1425c92e9: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3240;

    // 0x1425c9314: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t483;
    *(uint8_t*)0x7fff001fecae = t484;
    *(uint8_t*)0x7fff001fecad = t485;
    *(uint8_t*)0x7fff001fecac = t486;
    *(uint8_t*)0x7fff001fecab = t487;
    *(uint8_t*)0x7fff001fecaa = t488;
    *(uint8_t*)0x7fff001feca9 = t489;
    *(uint64_t*)0x7fff001feca8 = v3284;

    // 0x1425c933b: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001fedaf = 0x12;
    *(uint8_t*)0x7fff001fedae = 0x69;
    *(uint8_t*)0x7fff001fedad = 0x27;
    *(uint8_t*)0x7fff001fedac = 0x89;
    *(uint32_t*)0x7fff001fedac = 0x12692789;

    // 0x1425c9348: mov r8d, esi
    *(bytes<0>*)<sym> = t490;

    // 0x1425c934b: neg r8d
    *(bytes<0>*)<sym> = t491;

    // 0x1425c9353: and r8d, edx
    *(bytes<0>*)<sym> = t492;

    // 0x1425c935c: sub r12d, esi
    *(bytes<0>*)<sym> = t493;

    // 0x1425c935f: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t494;
    *(uint8_t*)0x7fff001fedce = t495;
    *(uint8_t*)0x7fff001fedcd = t496;
    *(uint8_t*)0x7fff001fedcc = t497;
    *(uint8_t*)0x7fff001fedcb = t498;
    *(uint8_t*)0x7fff001fedca = t499;
    *(uint8_t*)0x7fff001fedc9 = t500;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x1425c9363: and r12d, edx
    *(bytes<0>*)<sym> = t501;

    // 0x1425c9369: test r8d, r8d
    *(bytes<0>*)<sym> = v3372;

    // 0x1425c9370: add ecx, r13d
    *(bytes<0>*)<sym> = t502;

    // 0x1425c9375: neg eax
    *(bytes<0>*)<sym> = t503;

    // 0x1425c9377: and eax, edx
    *(bytes<0>*)<sym> = t504;

    // 0x1425c9379: cmp r12d, r8d
    *(bytes<0>*)<sym> = t505;

    // 0x1425c937c: sbb ecx, 0
    *(bytes<0>*)<sym> = t506;

    // 0x1425c937f: neg ecx
    *(bytes<0>*)<sym> = t507;

    // 0x1425c9381: and ecx, edx
    *(bytes<0>*)<sym> = t508;

    // 0x1425c9389: test eax, eax
    *(bytes<0>*)<sym> = v3446;

    // 0x1425c9393: and r12d, r13d
    *(bytes<0>*)<sym> = t509;

    // 0x1425c9396: or r12d, r8d
    *(bytes<0>*)<sym> = t510;

    // 0x1425c9399: add r12d, r15d
    *(bytes<0>*)<sym> = t511;

    // 0x1425c939c: imul r12d, ebx
    *(bytes<0>*)<sym> = t512;

    // 0x1425c93a0: cmp ecx, eax
    *(bytes<0>*)<sym> = t513;

    // 0x1425c93a7: movzx eax, r12w
    *(bytes<0>*)<sym> = t514;
    *(bytes<0>*)<sym> = t515;

    // 0x1425c93ab: shr eax, 0xf
    *(bytes<0>*)<sym> = t516;

    // 0x1425c93b2: mov r15d, esi
    *(bytes<0>*)<sym> = t517;

    // 0x1425c93dc: movzx eax, sil
    *(bytes<0>*)<sym> = t518;
    *(bytes<0>*)<sym> = t519;

    // 0x1425c9412: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x3e;
    *(uint8_t*)0x7fff001fed7e = 0xba;
    *(uint8_t*)0x7fff001fed7d = 0xd6;
    *(uint8_t*)0x7fff001fed7c = 0xda;
    *(uint8_t*)0x7fff001fed7b = 0xba;
    *(uint8_t*)0x7fff001fed7a = 0xf9;
    *(uint8_t*)0x7fff001fed79 = 0x65;
    *(uint64_t*)0x7fff001fed78 = v3684;

    // 0x1425c941d: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t520;
    *(uint8_t*)0x7fff001fedc6 = t521;
    *(uint8_t*)0x7fff001fedc5 = t522;
    *(uint8_t*)0x7fff001fedc4 = t523;
    *(uint8_t*)0x7fff001fedc3 = t524;
    *(uint8_t*)0x7fff001fedc2 = t525;
    *(uint8_t*)0x7fff001fedc1 = t526;
    *(uint64_t*)0x7fff001fedc0 = v3697;

    // 0x1425c9425: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t527;
    *(uint8_t*)0x7fff001fecde = t528;
    *(uint8_t*)0x7fff001fecdd = t529;
    *(uint8_t*)0x7fff001fecdc = t530;
    *(uint8_t*)0x7fff001fecdb = t531;
    *(uint8_t*)0x7fff001fecda = t532;
    *(uint8_t*)0x7fff001fecd9 = t533;
    *(uint64_t*)0x7fff001fecd8 = v3710;

    // 0x1425c9430: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x60;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x4;
    *(uint64_t*)0x7fff001fecc8 = v3723;

    // 0x1425c943b: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t534;
    *(uint8_t*)0x7fff001fee16 = t535;
    *(uint8_t*)0x7fff001fee15 = t536;
    *(uint8_t*)0x7fff001fee14 = t537;
    *(uint8_t*)0x7fff001fee13 = t538;
    *(uint8_t*)0x7fff001fee12 = t539;
    *(uint8_t*)0x7fff001fee11 = t540;
    *(uint64_t*)0x7fff001fee10 = v3736;

    // 0x1425c944d: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t541;
    *(uint8_t*)0x7fff001fedb6 = t542;
    *(uint8_t*)0x7fff001fedb5 = t543;
    *(uint8_t*)0x7fff001fedb4 = t544;
    *(uint8_t*)0x7fff001fedb3 = t545;
    *(uint8_t*)0x7fff001fedb2 = t546;
    *(uint8_t*)0x7fff001fedb1 = t547;
    *(uint64_t*)0x7fff001fedb0 = v3751;

    // 0x1425c9458: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3764;

    // 0x1425c9463: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t548;
    *(uint8_t*)0x7fff001fecbe = t549;
    *(uint8_t*)0x7fff001fecbd = t550;
    *(uint8_t*)0x7fff001fecbc = t551;
    *(uint8_t*)0x7fff001fecbb = t552;
    *(uint8_t*)0x7fff001fecba = t553;
    *(uint8_t*)0x7fff001fecb9 = t554;
    *(uint64_t*)0x7fff001fecb8 = v3777;

    // 0x1425c9471: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t555;
    *(uint8_t*)0x7fff001fece6 = t556;
    *(uint8_t*)0x7fff001fece5 = t557;
    *(uint8_t*)0x7fff001fece4 = t558;
    *(uint8_t*)0x7fff001fece3 = t559;
    *(uint8_t*)0x7fff001fece2 = t560;
    *(uint8_t*)0x7fff001fece1 = t561;
    *(uint64_t*)0x7fff001fece0 = v3790;

    // 0x1425c947f: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = t562;
    *(uint8_t*)0x7fff001feca6 = t563;
    *(uint8_t*)0x7fff001feca5 = t564;
    *(uint8_t*)0x7fff001feca4 = t565;
    *(uint8_t*)0x7fff001feca3 = t566;
    *(uint8_t*)0x7fff001feca2 = t567;
    *(uint8_t*)0x7fff001feca1 = t568;
    *(uint64_t*)0x7fff001feca0 = v3803;

    // 0x1425c9495: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3820;

    // 0x1425c94a4: mov qword ptr [rcx + r14], rsi
    *(uint64_t*)0x7fff001fed70 = v3674;

    // 0x1425c94b5: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3852;

    // 0x1425c94ea: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3916;

    // 0x1425c9532: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3749;

    // 0x1425c95aa: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t569;
    *(uint8_t*)0x7fff001fedd6 = t570;
    *(uint8_t*)0x7fff001fedd5 = t571;
    *(uint8_t*)0x7fff001fedd4 = t572;
    *(uint8_t*)0x7fff001fedd3 = t573;
    *(uint8_t*)0x7fff001fedd2 = t574;
    *(uint8_t*)0x7fff001fedd1 = t575;
    *(uint64_t*)0x7fff001fedd0 = v3653;

    // 0x1425c95b5: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v4156;

    // 0x1425c95bd: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4171;

    // 0x1425c95e3: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9434f7d617cf207d;

    // 0x1425c95f6: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9434f7d617cf207e;

    // 0x1425c95f9: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3905;

    // 0x1425c9603: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4247;

    // 0x1425c971f: cmp rbx, r8
    *(bytes<0>*)<sym> = v4431;

    // 0x1425c9725: cmp r11, r8
    *(bytes<0>*)<sym> = v4473;

    // 0x1425c974a: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425c9752: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425c9767: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001fed77 = 0xcd;
    *(uint8_t*)0x7fff001fed76 = 0x6b;
    *(uint8_t*)0x7fff001fed75 = 0x6f;
    *(uint8_t*)0x7fff001fed74 = 0x5a;
    *(uint8_t*)0x7fff001fed73 = 0xd7;
    *(uint8_t*)0x7fff001fed72 = 0x2e;
    *(uint8_t*)0x7fff001fed71 = 0xa7;
    *(uint64_t*)0x7fff001fed70 = v4713;

    // 0x1425c9778: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x8c;
    *(uint8_t*)0x7fff001fecee = 0x6;
    *(uint8_t*)0x7fff001feced = 0x26;
    *(uint8_t*)0x7fff001fecec = 0xd6;
    *(uint8_t*)0x7fff001feceb = 0x46;
    *(uint8_t*)0x7fff001fecea = 0x2b;
    *(uint8_t*)0x7fff001fece9 = 0xe5;
    *(uint64_t*)0x7fff001fece8 = v4743;

    // 0x1425c97af: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xcd;
    *(uint8_t*)0x7fff001fed06 = 0x6b;
    *(uint8_t*)0x7fff001fed05 = 0x6f;
    *(uint8_t*)0x7fff001fed04 = 0x5a;
    *(uint8_t*)0x7fff001fed03 = 0xd7;
    *(uint8_t*)0x7fff001fed02 = 0x2e;
    *(uint8_t*)0x7fff001fed01 = 0xa7;
    *(uint64_t*)0x7fff001fed00 = v4800;

    // 0x1425c97ba: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0xcd;
    *(uint8_t*)0x7fff001fed16 = 0x6b;
    *(uint8_t*)0x7fff001fed15 = 0x6f;
    *(uint8_t*)0x7fff001fed14 = 0x5a;
    *(uint8_t*)0x7fff001fed13 = 0xd7;
    *(uint8_t*)0x7fff001fed12 = 0x2e;
    *(uint8_t*)0x7fff001fed11 = 0xa7;
    *(uint64_t*)0x7fff001fed10 = v4813;

    // 0x1425c97c8: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0xcd;
    *(uint8_t*)0x7fff001fecb6 = 0x6b;
    *(uint8_t*)0x7fff001fecb5 = 0x6f;
    *(uint8_t*)0x7fff001fecb4 = 0x5a;
    *(uint8_t*)0x7fff001fecb3 = 0xd7;
    *(uint8_t*)0x7fff001fecb2 = 0x2e;
    *(uint8_t*)0x7fff001fecb1 = 0xa7;
    *(uint64_t*)0x7fff001fecb0 = v4826;

    // 0x1425c97e4: mov qword ptr [rax + r13], rcx
    *(uint8_t*)0x7fff001ff00f = 0x8c;
    *(uint8_t*)0x7fff001ff00e = 0x6;
    *(uint8_t*)0x7fff001ff00d = 0x26;
    *(uint8_t*)0x7fff001ff00c = 0xd6;
    *(uint8_t*)0x7fff001ff00b = 0x46;
    *(uint8_t*)0x7fff001ff00a = 0x2b;
    *(uint8_t*)0x7fff001ff009 = 0xe5;
    *(uint64_t*)0x7fff001ff008 = v4847;

    // 0x1425c97f7: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t576;
    *(uint8_t*)0x7fff001fee0e = t577;
    *(uint8_t*)0x7fff001fee0d = t578;
    *(uint8_t*)0x7fff001fee0c = t579;
    *(uint8_t*)0x7fff001fee0b = t580;
    *(uint8_t*)0x7fff001fee0a = t581;
    *(uint8_t*)0x7fff001fee09 = t582;
    *(uint64_t*)0x7fff001fee08 = v4870;

    // 0x1425c9816: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t583;
    *(uint8_t*)0x7fff001fee06 = t584;
    *(uint8_t*)0x7fff001fee05 = t585;
    *(uint8_t*)0x7fff001fee04 = t586;
    *(uint8_t*)0x7fff001fee03 = t587;
    *(uint8_t*)0x7fff001fee02 = t588;
    *(uint8_t*)0x7fff001fee01 = t589;
    *(uint64_t*)0x7fff001fee00 = v4905;

    // 0x1425c981a: cmp rcx, rax
    *(bytes<0>*)<sym> = t590;

    // 0x1425c981d: mov r13d, edx
    *(bytes<0>*)<sym> = t591;

    // 0x1425c9820: adc r13d, 0
    *(bytes<0>*)<sym> = t592;

    // 0x1425c9915: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t593;
    *(uint8_t*)0x7fff001fecd6 = t594;
    *(uint8_t*)0x7fff001fecd5 = t595;
    *(uint8_t*)0x7fff001fecd4 = t596;
    *(uint8_t*)0x7fff001fecd3 = t597;
    *(uint8_t*)0x7fff001fecd2 = t598;
    *(uint8_t*)0x7fff001fecd1 = t599;
    *(uint64_t*)0x7fff001fecd0 = v5220;

    // 0x1425c996a: cmp r10, rcx
    *(bytes<0>*)<sym> = t600;

    // 0x1425c9975: and ecx, edx
    *(bytes<0>*)<sym> = t601;

    // 0x1425c997a: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t602;
    *(uint8_t*)0x7fff001fecf6 = t603;
    *(uint8_t*)0x7fff001fecf5 = t604;
    *(uint8_t*)0x7fff001fecf4 = t605;
    *(uint8_t*)0x7fff001fecf3 = t606;
    *(uint8_t*)0x7fff001fecf2 = t607;
    *(uint8_t*)0x7fff001fecf1 = t608;
    *(uint64_t*)0x7fff001fecf0 = v5337;

    // 0x1425c9a78: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5628;

    // 0x1425c9ac6: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t609;
    *(uint8_t*)0x7fff001fecfe = t610;
    *(uint8_t*)0x7fff001fecfd = t611;
    *(uint8_t*)0x7fff001fecfc = t612;
    *(uint8_t*)0x7fff001fecfb = t613;
    *(uint8_t*)0x7fff001fecfa = t614;
    *(uint8_t*)0x7fff001fecf9 = t615;
    *(uint64_t*)0x7fff001fecf8 = v5727;

    // 0x1425c9b8f: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5960;

    // 0x1425c9bda: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xdc10b1f56328b0f6;

    // 0x1425c9c0e: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6119;

    // 0x1425c9c1c: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x9b;
    *(uint8_t*)0x7fff001fed0e = 0x55;
    *(uint8_t*)0x7fff001fed0d = 0x3d;
    *(uint8_t*)0x7fff001fed0c = 0xa1;
    *(uint8_t*)0x7fff001fed0b = 0xb8;
    *(uint8_t*)0x7fff001fed0a = 0xad;
    *(uint8_t*)0x7fff001fed09 = 0xb1;
    *(uint64_t*)0x7fff001fed08 = v6148;

    // 0x1425c9d08: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6418;

    // 0x1425c9d52: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe8071d252ac3d1a9;

    // 0x1425c9d68: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6525;

    // 0x1425c9de1: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6686;

    // 0x1425c9df9: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t616;
    *(uint8_t*)0x7fff001fed1e = t617;
    *(uint8_t*)0x7fff001fed1d = t618;
    *(uint8_t*)0x7fff001fed1c = t619;
    *(uint8_t*)0x7fff001fed1b = t620;
    *(uint8_t*)0x7fff001fed1a = t621;
    *(uint8_t*)0x7fff001fed19 = t622;
    *(uint64_t*)0x7fff001fed18 = v6713;

    // 0x1425c9e3a: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0xd6;
    *(uint8_t*)0x7fff001fed2e = 0x7f;
    *(uint8_t*)0x7fff001fed2d = 0x6a;
    *(uint8_t*)0x7fff001fed2c = 0xb5;
    *(uint8_t*)0x7fff001fed2b = 0xb5;
    *(uint8_t*)0x7fff001fed2a = 0xf4;
    *(uint8_t*)0x7fff001fed29 = 0x94;
    *(uint64_t*)0x7fff001fed28 = v6785;

    // 0x1425c9e6a: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0xa9;
    *(uint8_t*)0x7fff001fed26 = 0xe;
    *(uint8_t*)0x7fff001fed25 = 0xe4;
    *(uint8_t*)0x7fff001fed24 = 0x17;
    *(uint8_t*)0x7fff001fed23 = 0xa8;
    *(uint8_t*)0x7fff001fed22 = 0xf9;
    *(uint8_t*)0x7fff001fed21 = 0x6d;
    *(uint64_t*)0x7fff001fed20 = v6845;

    // 0x1425c9e84: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x84;
    *(uint8_t*)0x7fff001feda6 = 0x6a;
    *(uint8_t*)0x7fff001feda5 = 0x2;
    *(uint8_t*)0x7fff001feda4 = 0x5b;
    *(uint8_t*)0x7fff001feda3 = 0x2c;
    *(uint8_t*)0x7fff001feda2 = 0xca;
    *(uint8_t*)0x7fff001feda1 = 0x27;
    *(uint64_t*)0x7fff001feda0 = v6871;

    // 0x1425c9e9b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x58;
    *(uint8_t*)0x7fff001fed4e = 0x2b;
    *(uint8_t*)0x7fff001fed4d = 0x5d;
    *(uint8_t*)0x7fff001fed4c = 0x1c;
    *(uint8_t*)0x7fff001fed4b = 0x7a;
    *(uint8_t*)0x7fff001fed4a = 0x39;
    *(uint8_t*)0x7fff001fed49 = 0x43;
    *(uint64_t*)0x7fff001fed48 = v6891;

    // 0x1425c9ed8: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6940;

    // 0x1425c9ef5: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6932;

    // 0x1425c9f0a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7016;

    // 0x1425c9f45: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = t623;
    *(uint8_t*)0x7fff001fed3e = t624;
    *(uint8_t*)0x7fff001fed3d = t625;
    *(uint8_t*)0x7fff001fed3c = t626;
    *(uint8_t*)0x7fff001fed3b = t627;
    *(uint8_t*)0x7fff001fed3a = t628;
    *(uint8_t*)0x7fff001fed39 = t629;
    *(uint64_t*)0x7fff001fed38 = v7095;

    // 0x1425c9f71: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0xe6;
    *(uint8_t*)0x7fff001fed56 = 0x85;
    *(uint8_t*)0x7fff001fed55 = 0x80;
    *(uint8_t*)0x7fff001fed54 = 0xbe;
    *(uint8_t*)0x7fff001fed53 = 0xa;
    *(uint8_t*)0x7fff001fed52 = 0x69;
    *(uint8_t*)0x7fff001fed51 = 0xcf;
    *(uint64_t*)0x7fff001fed50 = v7116;

    // 0x1425c9f81: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7159;

    // 0x1425c9f8b: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = t630;
    *(uint8_t*)0x7fff001fed36 = t631;
    *(uint8_t*)0x7fff001fed35 = t632;
    *(uint8_t*)0x7fff001fed34 = t633;
    *(uint8_t*)0x7fff001fed33 = t634;
    *(uint8_t*)0x7fff001fed32 = t635;
    *(uint8_t*)0x7fff001fed31 = t636;
    *(uint64_t*)0x7fff001fed30 = v7177;

    // 0x1425c9f9c: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x3;
    *(uint8_t*)0x7fff001fed42 = 0x9a;
    *(uint8_t*)0x7fff001fed41 = 0x16;
    *(uint64_t*)0x7fff001fed40 = v7205;

    // 0x1425c9fa6: cmp rax, rcx
    *(bytes<0>*)<sym> = t637;

    // 0x1425c9fad: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425c9fb4: lea eax, [rsi + rax]
    *(bytes<0>*)<sym> = t638;

    // 0x1425c9fb7: adc r15d, eax
    *(bytes<0>*)<sym> = t639;

    // 0x1425ca00f: cmp qword ptr [rbp - 0xd8], rcx
    *(bytes<0>*)<sym> = v7016;

    // 0x1425ca03f: cmp rax, rcx
    *(bytes<0>*)<sym> = v7439;

    // 0x1425ca0bf: cmp rcx, r14
    *(bytes<0>*)<sym> = t640;

    // 0x1425ca0d2: cmp r10, 1
    *(bytes<0>*)<sym> = t641;

    // 0x1425ca0da: sbb r10d, -1
    *(bytes<0>*)<sym> = t642;

    // 0x1425ca0de: add r10d, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = t643;

    // 0x1425ca0e5: cmp r8, 1
    *(bytes<0>*)<sym> = 0x1f596309a;

    // 0x1425ca0e9: sbb r10d, -1
    *(bytes<0>*)<sym> = t644;

    // 0x1425ca0ed: cmp r11, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1425ca0f8: cmp rcx, r13
    *(bytes<0>*)<sym> = t645;

    // 0x1425ca0fb: adc eax, 0
    *(bytes<0>*)<sym> = t646;

    // 0x1425ca0fe: cmp rdi, r11
    *(bytes<0>*)<sym> = v7645;

    // 0x1425ca101: adc eax, r9d
    *(bytes<0>*)<sym> = t647;

    // 0x1425ca104: sub eax, r10d
    *(bytes<0>*)<sym> = t648;

    // 0x1425ca109: shr ecx, 0x19
    *(bytes<0>*)<sym> = t649;

    // 0x1425ca10c: and ecx, 1
    *(bytes<0>*)<sym> = t650;

    // 0x1425ca113: shr r15d, 0x19
    *(bytes<0>*)<sym> = t651;

    // 0x1425ca117: and r15d, 1
    *(bytes<0>*)<sym> = t652;

    // 0x1425ca21f: movzx eax, dl
    *(bytes<0>*)<sym> = t653;
    *(bytes<0>*)<sym> = t654;

    // 0x1425ca222: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t655;
    *(uint8_t*)0x7fff001fee06 = t656;
    *(uint8_t*)0x7fff001fee05 = t657;
    *(uint8_t*)0x7fff001fee04 = t658;
    *(uint8_t*)0x7fff001fee03 = t659;
    *(uint8_t*)0x7fff001fee02 = t660;
    *(uint8_t*)0x7fff001fee01 = t661;
    *(uint64_t*)0x7fff001fee00 = v8162;

    // 0x1425ca343: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t662;
    *(uint8_t*)0x7fff001fedfe = t663;
    *(uint8_t*)0x7fff001fedfd = t664;
    *(uint8_t*)0x7fff001fedfc = t665;
    *(uint8_t*)0x7fff001fedfb = t666;
    *(uint8_t*)0x7fff001fedfa = t667;
    *(uint8_t*)0x7fff001fedf9 = t668;
    *(uint64_t*)0x7fff001fedf8 = v8524;

    // 0x1425ca363: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v8555;

    // 0x1425ca37f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t669;
    *(uint8_t*)0x7fff001fee16 = t670;
    *(uint8_t*)0x7fff001fee15 = t671;
    *(uint8_t*)0x7fff001fee14 = t672;
    *(uint8_t*)0x7fff001fee13 = t673;
    *(uint8_t*)0x7fff001fee12 = t674;
    *(uint8_t*)0x7fff001fee11 = t675;
    *(uint64_t*)0x7fff001fee10 = v8597;

    // 0x1425ca394: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8628;

    // 0x1425ca3a2: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t676;
    *(uint8_t*)0x7fff001fedce = t677;
    *(uint8_t*)0x7fff001fedcd = t678;
    *(uint8_t*)0x7fff001fedcc = t679;
    *(uint8_t*)0x7fff001fedcb = t680;
    *(uint8_t*)0x7fff001fedca = t681;
    *(uint8_t*)0x7fff001fedc9 = t682;
    *(uint64_t*)0x7fff001fedc8 = v8657;

    // 0x1425ca3b3: or eax, esi
    *(bytes<0>*)<sym> = t683;

    // 0x1425ca3b5: lea edi, [r10 + rsi]
    *(bytes<0>*)<sym> = t684;

    // 0x1425ca3bc: sub edi, eax
    *(bytes<0>*)<sym> = t685;

    // 0x1425ca3be: mov ebx, esi
    *(bytes<0>*)<sym> = t686;

    // 0x1425ca3c5: and ebx, eax
    *(bytes<0>*)<sym> = t687;

    // 0x1425ca3c7: and r12d, eax
    *(bytes<0>*)<sym> = t688;

    // 0x1425ca3ca: and edi, eax
    *(bytes<0>*)<sym> = t689;

    // 0x1425ca3dc: mov r15d, r8d
    *(bytes<0>*)<sym> = t690;

    // 0x1425ca3df: and r15d, ecx
    *(bytes<0>*)<sym> = t691;

    // 0x1425ca3e2: lea eax, [r10 + r8]
    *(bytes<0>*)<sym> = t692;

    // 0x1425ca3e6: or r8d, r10d
    *(bytes<0>*)<sym> = t693;

    // 0x1425ca3ec: cmp ebx, r12d
    *(bytes<0>*)<sym> = t694;

    // 0x1425ca3f5: cmp edi, r12d
    *(bytes<0>*)<sym> = t695;

    // 0x1425ca3fb: add eax, r11d
    *(bytes<0>*)<sym> = t696;

    // 0x1425ca401: and r12d, ecx
    *(bytes<0>*)<sym> = t697;

    // 0x1425ca404: sub eax, r8d
    *(bytes<0>*)<sym> = t698;

    // 0x1425ca407: sub eax, ebx
    *(bytes<0>*)<sym> = t699;

    // 0x1425ca409: and ecx, eax
    *(bytes<0>*)<sym> = t700;

    // 0x1425ca41d: or edx, esi
    *(bytes<0>*)<sym> = t701;

    // 0x1425ca421: cmp r15d, r12d
    *(bytes<0>*)<sym> = t702;

    // 0x1425ca427: add r10d, r11d
    *(bytes<0>*)<sym> = t703;

    // 0x1425ca42d: test r10d, 0xffffff
    *(bytes<0>*)<sym> = t704;

    // 0x1425ca438: and r15d, r11d
    *(bytes<0>*)<sym> = t705;

    // 0x1425ca43b: or r15d, eax
    *(bytes<0>*)<sym> = t706;

    // 0x1425ca440: cmp ecx, r12d
    *(bytes<0>*)<sym> = t707;

    // 0x1425ca446: add r8d, ebx
    *(bytes<0>*)<sym> = t708;

    // 0x1425ca449: neg r8d
    *(bytes<0>*)<sym> = t709;

    // 0x1425ca44f: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t710;

    // 0x1425ca45a: and r10d, ebx
    *(bytes<0>*)<sym> = t711;

    // 0x1425ca45d: or r10d, eax
    *(bytes<0>*)<sym> = t712;

    // 0x1425ca460: add r10d, edx
    *(bytes<0>*)<sym> = t713;

    // 0x1425ca463: imul r10d, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = t714;

    // 0x1425ca46b: add r9d, esi
    *(bytes<0>*)<sym> = t715;

    // 0x1425ca46e: add r9d, r15d
    *(bytes<0>*)<sym> = t716;

    // 0x1425ca471: add r9d, r10d
    *(bytes<0>*)<sym> = t717;

    // 0x1425ca496: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t718;
    *(uint8_t*)0x7fff001fedb6 = t719;
    *(uint8_t*)0x7fff001fedb5 = t720;
    *(uint8_t*)0x7fff001fedb4 = t721;
    *(uint8_t*)0x7fff001fedb3 = t722;
    *(uint8_t*)0x7fff001fedb2 = t723;
    *(uint8_t*)0x7fff001fedb1 = t724;
    *(uint64_t*)0x7fff001fedb0 = v9093;

    // 0x1425ca528: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t725;
    *(uint8_t*)0x7fff001fede6 = t726;
    *(uint8_t*)0x7fff001fede5 = t727;
    *(uint8_t*)0x7fff001fede4 = t728;
    *(uint8_t*)0x7fff001fede3 = t729;
    *(uint8_t*)0x7fff001fede2 = t730;
    *(uint8_t*)0x7fff001fede1 = t731;
    *(uint64_t*)0x7fff001fede0 = v9288;

    // 0x1425ca560: mov r12d, esi
    *(bytes<0>*)<sym> = t732;

    // 0x1425ca563: sub r12d, ebx
    *(bytes<0>*)<sym> = t733;

    // 0x1425ca56a: imul r12d, eax
    *(bytes<0>*)<sym> = t734;

    // 0x1425ca56e: add r12d, ecx
    *(bytes<0>*)<sym> = t735;

    // 0x1425ca584: and r12d, r9d
    *(bytes<0>*)<sym> = t736;

    // 0x1425ca598: mov r11d, esi
    *(bytes<0>*)<sym> = t732;

    // 0x1425ca59b: shr r11d, 0xf
    *(bytes<0>*)<sym> = t737;

    // 0x1425ca59f: sub r11d, ecx
    *(bytes<0>*)<sym> = t738;

    // 0x1425ca5a2: imul r11d, eax
    *(bytes<0>*)<sym> = t739;

    // 0x1425ca5a9: cmp r14w, r12w
    *(bytes<0>*)<sym> = t740;

    // 0x1425ca5b1: add r11d, ecx
    *(bytes<0>*)<sym> = t741;

    // 0x1425ca5b4: add r11d, r8d
    *(bytes<0>*)<sym> = t742;

    // 0x1425ca5b7: add edx, r11d
    *(bytes<0>*)<sym> = t743;

    // 0x1425ca5ba: and r9d, edx
    *(bytes<0>*)<sym> = t744;

    // 0x1425ca5bd: shl edx, 0xf
    *(bytes<0>*)<sym> = t745;

    // 0x1425ca5c0: or edx, r12d
    *(bytes<0>*)<sym> = t746;

    // 0x1425ca5db: cmp r15w, r9w
    *(bytes<0>*)<sym> = t747;

    // 0x1425ca5ed: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t748;
    *(uint8_t*)0x7fff001fee46 = t749;
    *(uint8_t*)0x7fff001fee45 = t750;
    *(uint8_t*)0x7fff001fee44 = t751;
    *(uint8_t*)0x7fff001fee43 = t752;
    *(uint8_t*)0x7fff001fee42 = t753;
    *(uint8_t*)0x7fff001fee41 = t754;
    *(uint64_t*)0x7fff001fee40 = v9592;

    // 0x1425ca5f1: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t755;
    *(uint8_t*)0x7fff001fee4e = t756;
    *(uint8_t*)0x7fff001fee4d = t757;
    *(uint8_t*)0x7fff001fee4c = t758;
    *(uint8_t*)0x7fff001fee4b = t759;
    *(uint8_t*)0x7fff001fee4a = t760;
    *(uint8_t*)0x7fff001fee49 = t761;
    *(uint64_t*)0x7fff001fee48 = v8437;

    // 0x1425ca5fa: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t762;
    *(uint8_t*)0x7fff001fee76 = t763;
    *(uint8_t*)0x7fff001fee75 = t764;
    *(uint8_t*)0x7fff001fee74 = t765;
    *(uint8_t*)0x7fff001fee73 = t766;
    *(uint8_t*)0x7fff001fee72 = t767;
    *(uint8_t*)0x7fff001fee71 = t768;
    *(uint64_t*)0x7fff001fee70 = v9616;

    // 0x1425ca603: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9629;

    // 0x1425ca60c: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t769;
    *(uint8_t*)0x7fff001fee96 = t770;
    *(uint8_t*)0x7fff001fee95 = t771;
    *(uint8_t*)0x7fff001fee94 = t772;
    *(uint8_t*)0x7fff001fee93 = t773;
    *(uint8_t*)0x7fff001fee92 = t774;
    *(uint8_t*)0x7fff001fee91 = t775;
    *(uint64_t*)0x7fff001fee90 = v9642;

    // 0x1425ca615: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t776;
    *(uint8_t*)0x7fff001feece = t777;
    *(uint8_t*)0x7fff001feecd = t778;
    *(uint8_t*)0x7fff001feecc = t779;
    *(uint8_t*)0x7fff001feecb = t780;
    *(uint8_t*)0x7fff001feeca = t781;
    *(uint8_t*)0x7fff001feec9 = t782;
    *(uint64_t*)0x7fff001feec8 = v9655;

    // 0x1425ca621: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t783;
    *(uint8_t*)0x7fff001fef2e = t784;
    *(uint8_t*)0x7fff001fef2d = t785;
    *(uint8_t*)0x7fff001fef2c = t786;
    *(uint8_t*)0x7fff001fef2b = t787;
    *(uint8_t*)0x7fff001fef2a = t788;
    *(uint8_t*)0x7fff001fef29 = t789;
    *(uint64_t*)0x7fff001fef28 = v9668;

    // 0x1425ca629: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x8c;
    *(uint8_t*)0x7fff001fef36 = 0x6;
    *(uint8_t*)0x7fff001fef35 = 0x26;
    *(uint8_t*)0x7fff001fef34 = 0xd6;
    *(uint8_t*)0x7fff001fef33 = 0x46;
    *(uint8_t*)0x7fff001fef32 = 0x2b;
    *(uint8_t*)0x7fff001fef31 = 0xe5;
    *(uint64_t*)0x7fff001fef30 = v9266;

    // 0x1425ca635: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t790;
    *(uint8_t*)0x7fff001fef96 = t791;
    *(uint8_t*)0x7fff001fef95 = t792;
    *(uint8_t*)0x7fff001fef94 = t793;
    *(uint8_t*)0x7fff001fef93 = t794;
    *(uint8_t*)0x7fff001fef92 = t795;
    *(uint8_t*)0x7fff001fef91 = t796;
    *(uint64_t*)0x7fff001fef90 = v9692;

    // 0x1425ca640: test r11d, 0x7fff
    *(bytes<0>*)<sym> = t797;

    // 0x1425ca653: movzx eax, r8b
    *(bytes<0>*)<sym> = t798;
    *(bytes<0>*)<sym> = t799;

    // 0x1425ca657: shl eax, 0x1e
    *(bytes<0>*)<sym> = t800;

    // 0x1425ca65a: and edx, 0x3fffffff
    *(bytes<0>*)<sym> = t801;

    // 0x1425ca660: or edx, eax
    *(bytes<0>*)<sym> = t802;

    // 0x1425ca6f0: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t803;
    *(uint8_t*)0x7fff001fefb6 = t804;
    *(uint8_t*)0x7fff001fefb5 = t805;
    *(uint8_t*)0x7fff001fefb4 = t806;
    *(uint8_t*)0x7fff001fefb3 = t807;
    *(uint8_t*)0x7fff001fefb2 = t808;
    *(uint8_t*)0x7fff001fefb1 = t809;
    *(uint64_t*)0x7fff001fefb0 = v9916;

    // 0x1425ca77b: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t810;
    *(uint8_t*)0x7fff001fefde = t811;
    *(uint8_t*)0x7fff001fefdd = t812;
    *(uint8_t*)0x7fff001fefdc = t813;
    *(uint8_t*)0x7fff001fefdb = t814;
    *(uint8_t*)0x7fff001fefda = t815;
    *(uint8_t*)0x7fff001fefd9 = t816;
    *(uint64_t*)0x7fff001fefd8 = v10057;

    // 0x140472a8e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x2a;
    *(uint64_t*)0x7fff001fee38 = 0x140472a93;

    // 0x140472a9b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x2a;
    *(uint64_t*)0x7fff001feff8 = 0x140472a9f;

    // 0x8c0626d6462bf90a: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = 0xb0;
```
