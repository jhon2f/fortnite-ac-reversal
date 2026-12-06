# Devirtualized pseudocode — chain driver_140494d85

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140494d85` |
| seed | `0x20a93986456f795b` |
| insns_emulated | `4000` |
| expected_insns | `7880` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141b8cd61` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3654 |
| raw mem_writes | 2499 |
| stmts after lifting | 6153 |
| constant-only writes before fold | 3721 |
| constant-only writes after fold  | 3721 |
| byte-stores coalesced | 248 |
| stmts killed by DCE | 2938 |
| CSE duplicate RHS avoided | 37 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0xe3b7b8f575a6da11
   rcx = 0x2
   rdx = 0xfce1be6b350ba9e6
   r12 = 0x0
   r13 = 0xd10dcb7e25820110
   rsp = 0x7fff001feca8
   rip = 0x141b8cd64
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2858)
    t2 = zext<?>(v2861)
    t3 = zext<?>(v2878)
    t4 = zext<?>(v2881)
    t5 = (v2889 >> 0x1a)
    t6 = zext<?>(v2911)
    t7 = zext<?>(v2914)
    t8 = zext<?>(v2939)
    t9 = zext<?>(v2942)
   t10 = zext<?>(v2953)
   t11 = (v2943 << 0x1a)
   t12 = (v2882 | v2961)
   t13 = (v2975 >> 0x34)
   t14 = zext<?>(v3003)
   t15 = concat(extract<63:16>(v3004), (extract<15:0>(v2977) + zext<?>(v2997)))
   t16 = zext<?>(v3015)
   t17 = (v3016 << 0x34)
   t18 = (v2968 & v3025)
   t19 = (v3027 | v3018)
   t20 = (v3047 ^ v3043)
   t21 = (v3049 * v3043)
   t22 = (v3060 >> 0x3c)
   t23 = (v3069 >> 0x20)
   t24 = (v3071 >> (zext<64>(extract<7:0>(v3062)) & 0x3f))
   t25 = (v3078 ^ v3056)
   t26 = (v3094 ^ v3092)
   t27 = (v3096 * v3092)
   t28 = (v3107 >> 0x3c)
   t29 = (v3116 >> 0x20)
   t30 = (v3118 >> (zext<64>(extract<7:0>(v3109)) & 0x3f))
   t31 = (v3085 * v3043)
   t32 = (v3125 ^ v3103)
   t33 = (v3136 * v3092)
   t34 = (v3132 ^ v3143)
   t35 = (v3156 ^ v3154)
   t36 = (v3158 * v3154)
   t37 = (v3169 >> 0x3c)
   t38 = (v3178 >> 0x20)
   t39 = (v3180 >> (zext<64>(extract<7:0>(v3171)) & 0x3f))
   t40 = (v3194 ^ v3147)
   t41 = (v3187 ^ v3165)
   t42 = (v3203 * v3154)
   t43 = (v3210 ^ v3143)
   t44 = (v3234 ^ v3214)
   t45 = (v3256 - v3243)
   t46 = (v3266 - v3041)
   t47 = (v3236 | v3196)
   t48 = concat(0x0, ((v3288 == 1) ? 0x1 : 0x0))
   t49 = (v3305 ^ v3303)
   t50 = (v3320 * v3303)
   t51 = (v3331 >> 0x3c)
   t52 = (v3340 >> 0x20)
   t53 = (v3342 >> (zext<64>(extract<7:0>(v3333)) & 0x3f))
   t54 = (v3349 ^ v3327)
   t55 = (v3356 * v3303)
   t56 = (v3363 ^ v3221)
   t57 = (v3374 ^ v3367)
   t58 = concat(0x0, ((v3381 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v3398)
   t60 = (v3268 * v3399)
   t61 = (v3406 + v3258)
   t62 = (v3470 * v3410)
   t63 = (v3478 + v3454)
   t64 = (v3520 + v2057)
   t65 = zext<?>(v3550)
   t66 = zext<?>(v3553)
   t67 = zext<?>(v3571)
   t68 = (v3572 << 0x1a)
   t69 = (v3554 | v3582)
   t70 = zext<?>(v3596)
   t71 = zext<?>(v3614)
   t72 = concat(extract<63:16>(v3615), (extract<15:0>(v3612) + zext<?>(v3606)))
   t73 = zext<?>(v3626)
   t74 = (v3627 << 0x34)
   t75 = (v3589 & v3636)
   t76 = (v3638 | v3629)
   t77 = concat(extract<63:8>(v3597), 0x0)
   t78 = (v3827 - v3645)
   t79 = (v3645 - v3452)
   t80 = zext<?>(v3845)
   t81 = concat(extract<63:8>(v3846), 0x0)
   t82 = zext<?>(v3872)
   t83 = concat(extract<63:8>(v3873), 0x0)
   t84 = zext<?>(v3948)
   t85 = concat(extract<63:8>(v3949), 0x0)
   t86 = (v3829 * v4274)
   t87 = (v4281 + v3837)
   t88 = zext<?>(v4301)
   t89 = zext<?>(v4306)
   t90 = zext<?>(v4314)
   t91 = zext<?>(v4317)
   t92 = (v4325 >> 0x1a)
   t93 = zext<?>(v4356)
   t94 = zext<?>(v4359)
   t95 = zext<?>(v4377)
   t96 = zext<?>(v4380)
   t97 = (v4381 << 0x1a)
   t98 = (v4318 | v4391)
   t99 = zext<?>(v4405)
  t100 = (v4299 >> 0x34)
  t101 = zext<?>(v4439)
  t102 = concat(extract<63:16>(v4440), (extract<15:0>(v4413) + zext<?>(v4433)))
  t103 = zext<?>(v4451)
  t104 = (v4452 << 0x34)
  t105 = (v4398 & v4461)
  t106 = (v4463 | v4454)
  t107 = (v4479 - v4470)
  t108 = (v4481 * v4274)
  t109 = (v4470 - v4493)
  t110 = (v4489 + v4495)
  t111 = zext<?>(v4517)
  t112 = zext<?>(v4520)
  t113 = concat(0x0, ((v4537 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v4547)
  t115 = (v4550 << 0x1a)
  t116 = (v4521 | v4552)
  t117 = concat(0x0, ((v4578 == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v4582)
  t119 = zext<?>(v4592)
  t120 = (v4593 << 0x34)
  t121 = (v4559 & v4461)
  t122 = (v4608 | v4601)
  t123 = (v4663 - v4615)
  t124 = (v4615 - v4493)
  t125 = (v4665 * v5118)
  t126 = (v5125 + v4673)
  t127 = zext<?>(v5145)
  t128 = zext<?>(v5150)
  t129 = concat(0x0, ((v5167 == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v5177)
  t131 = (v5186 << 0x1a)
  t132 = (v5151 | v5188)
  t133 = concat(0x0, ((v5214 == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v5218)
  t135 = zext<?>(v5226)
  t136 = (v5227 << 0x34)
  t137 = (v5195 & v5242)
  t138 = (v5244 | v5235)
  t139 = (v5260 - v5251)
  t140 = (v5262 * v5118)
  t141 = (v5251 - v5274)
  t142 = (v5270 + v5276)
  t143 = zext<?>(v5296)
  t144 = zext<?>(v5301)
  t145 = zext<?>(v5317)
  t146 = zext<?>(v5320)
  t147 = (v5321 << 0x1a)
  t148 = (v5302 | v5331)
  t149 = zext<?>(v5345)
  t150 = zext<?>(v5361)
  t151 = concat(extract<63:16>(v5362), (extract<15:0>(v4590) + zext<?>(v5355)))
  t152 = zext<?>(v5373)
  t153 = (v5374 << 0x34)
  t154 = (v5338 & v5242)
  t155 = (v5383 | v5376)
  t156 = concat(extract<63:8>(v5346), 0x0)
  t157 = (v5403 - v5390)
  t158 = (v5390 - v5397)
  t159 = zext<?>(v5421)
  t160 = concat(extract<63:8>(v5422), 0x0)
  t161 = (v5405 * v5989)
  t162 = (v5996 + v5413)
  t163 = zext<?>(v6018)
  t164 = zext<?>(v6023)
  t165 = concat(0x0, ((v6040 == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v6050)
  t167 = (v6059 << 0x1a)
  t168 = (v6024 | v6061)
  t169 = concat(0x0, ((v6087 == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v6091)
  t171 = zext<?>(v6114)
  t172 = (v6115 << 0x34)
  t173 = (v6068 & v6130)
  t174 = (v6132 | v6123)
  t175 = (v6465 - v6302)
  t176 = (v6302 - v6588)
  t177 = (v6598 + v6590)
  t178 = (v6467 * v6608)
  t179 = (v6600 + v6637)
  t180 = zext<?>(v6669)
  t181 = zext<?>(v6672)
  t182 = concat(0x0, ((v6689 == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v6699)
  t184 = (v6708 << 0x1a)
  t185 = (v6673 | v6712)
  t186 = concat(0x0, ((v6738 == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v6742)
  t188 = zext<?>(v6750)
  t189 = (v6751 << 0x34)
  t190 = (v6719 & v6130)
  t191 = (v6766 | v6759)
  t192 = (v6965 - v6813)
  t193 = (v6813 - v6975)
  t194 = (v7614 | v7412)
  t195 = (v7621 | v7598)
  t196 = (v6967 * v7628)
  t197 = (v7635 + v6977)
  t198 = (v7695 * v7628)
  t199 = (v7738 + v7746)
  t200 = (v7779 * v7628)
  t201 = (v7797 + v7805)
  t202 = (v8341 * v7628)
  t203 = (v8361 + v8369)
  t204 = (v8402 * v7628)
  t205 = (v8424 + v8410)
  t206 = (v8557 | v8539)
  t207 = (v8564 * v8459)
  t208 = (v8585 + v8571)
  t209 = (v8678 - v8680)
  t210 = (v9386 * v8682)
  t211 = (v9393 + v8127)
  t212 = (v12531 ^ v12529)
  t213 = (v12533 * v12529)
  t214 = (v12544 >> 0x3c)
  t215 = (v12553 >> 0x20)
  t216 = (v12555 >> (zext<64>(extract<7:0>(v12546)) & 0x3f))
  t217 = (v12562 ^ v12540)
  t218 = (v12569 * v12529)
  t219 = (v12576 ^ v3143)
  t220 = (v12646 + v12638)
  t221 = (v12620 + v12996)
  t222 = (v13043 + v13035)
  t223 = (v13166 * v3810)
  t224 = (v13174 ^ v13145)
  t225 = (v13196 * v13178)
  t226 = (v13213 * v13178)
  t227 = (v13215 + v13239)
  t228 = (v13241 + v13254)
  t229 = (v13239 * v13262)
  t230 = (v13264 + v13270)
  t231 = (v13278 + v13254)
  t232 = (v13270 + v13840)
  t233 = (v13836 + v13848)
  t234 = (v13501 + v13848)
  t235 = (v13215 + v13840)
  t236 = (v14103 + v14083)
  t237 = (v14119 + v13840)
  t238 = (v13840 + v13278)
  t239 = (v14285 + v14277)
  t240 = (v14363 * v14349)
  t241 = (v14375 * v14349)
  t242 = (v14389 + v14381)
  t243 = zext<?>(v14405)
  t244 = zext<?>(v14410)
  t245 = concat(0x0, ((v14427 == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v14439)
  t247 = (v14448 << 0x1a)
  t248 = (v14433 | v14450)
  t249 = concat(0x0, ((v14476 == 1) ? 0x1 : 0x0))
  t250 = zext<?>(v14480)
  t251 = zext<?>(v14488)
  t252 = (v14489 << 0x34)
  t253 = (v14457 & v14504)
  t254 = (v14506 | v14497)
  t255 = (v14349 * v14369)
  t256 = (v14381 + v14513)
  t257 = (v14661 | v3283)
  t258 = concat(extract<63:8>(v14663), ((v14668 == 0) ? 0x1 : 0x0))
  t259 = concat(0x0, (0x1 | ((v14668 == 0) ? 0x1 : 0x0)))
  t260 = zext<?>(v14749)
  t261 = (v14799 * v14801)
  t262 = (v14835 * v14801)
  t263 = (v14841 + v9871)
  t264 = (v14857 * v14815)
  t265 = (v14980 + v14988)
  t266 = (v15021 + v14988)
  t267 = (v15489 - v15491)
  t268 = (v15515 + v15491)
  t269 = (v15548 * v15550)
  t270 = -(v15540)
  t271 = (v15606 + v15552)
  t272 = zext<?>(v15710)
  t273 = (v15550 + v15739)
  t274 = zext<?>(v15792)
  t275 = concat(0x0, (((~(v15829) & ~(v15833)) == 1) ? 0x1 : 0x0))
  t276 = zext<?>(v15839)
  t277 = zext<?>(v15848)
  t278 = zext<?>(v15857)
  t279 = (v15849 << 0x1a)
  t280 = (v15793 | v15865)
  t281 = zext<?>(v15886)
  t282 = concat(0x0, (((~(v15904) & ~(v15908)) == 1) ? 0x1 : 0x0))
  t283 = concat(0x0, ((v16043 == 1) ? 0x1 : 0x0))
  t284 = zext<?>(v16047)
  t285 = zext<?>(v16055)
  t286 = zext<?>(v16063)
  t287 = (v15872 & v16072)
  t288 = (v16064 << 0x34)
  t289 = (v16074 + v16081)
  t290 = (v16088 + v15739)
  t291 = (v15546 * v16104)
  t292 = (v16727 * v16729)
  t293 = (v16717 + v16731)
  t294 = (v16743 * v16729)
  t295 = (v16729 * v16725)
  t296 = (v16749 + v3810)
  t297 = (v16775 + v16767)
  t298 = (v16797 + v16789)
  t299 = (v16830 & 0xffffffffffffff00)
  t300 = (v16832 - v16828)
  t301 = (v16876 + v16839)
  t302 = (v17089 + v17081)
  t303 = (v17065 + v12996)
  t304 = (v17129 + v17121)
  t305 = (v18024 * v18011)
  t306 = (v18032 ^ v18030)
  t307 = (v18036 * v18030)
  t308 = (v18047 >> 0x3c)
  t309 = (v18056 >> 0x20)
  t310 = (v18058 >> (zext<64>(extract<7:0>(v18049)) & 0x3f))
  t311 = (v18065 ^ v18043)
  t312 = (v18072 * v18030)
  t313 = (v18087 ^ v18085)
  t314 = (v18091 * v18085)
  t315 = (v18102 >> 0x3c)
  t316 = (v18111 >> 0x20)
  t317 = (v18113 >> (zext<64>(extract<7:0>(v18104)) & 0x3f))
  t318 = (v18120 ^ v18098)
  t319 = (v18127 * v18085)
  t320 = (v18134 ^ v18083)
  t321 = (v18145 ^ v18138)
  t322 = (v18167 ^ v18165)
  t323 = (v18180 * v18165)
  t324 = (v18191 >> 0x3c)
  t325 = (v18200 >> 0x20)
  t326 = (v18202 >> (zext<64>(extract<7:0>(v18193)) & 0x3f))
  t327 = (v18209 ^ v18187)
  t328 = (v18216 * v18165)
  t329 = (v18223 ^ v18083)
  t330 = (v18247 ^ v18245)
  t331 = (v18249 * v18245)
  t332 = (v18260 >> 0x3c)
  t333 = (v18269 >> 0x20)
  t334 = (v18271 >> (zext<64>(extract<7:0>(v18262)) & 0x3f))
  t335 = (v18285 ^ v18227)
  t336 = (v18278 ^ v18256)
  t337 = (v18305 * v18245)
  t338 = (v18312 ^ v18083)
  t339 = (v18323 ^ v18316)
  t340 = (v18364 + v16236)
  t341 = (v18354 * v18401)
  t342 = (v18418 >> 0x25)
  t343 = (v18459 & v18467)
  t344 = zext<?>(v18484)
  t345 = zext<?>(v18503)
  t346 = (v18521 + v18401)
  t347 = (v18523 + v18514)
  t348 = (v18485 << 0x25)
  t349 = (v18539 | v18469)
  t350 = zext<?>(v18553)
  t351 = zext<?>(v18561)
  t352 = zext<?>(v18569)
  t353 = (v18531 >> 0x3f)
  t354 = zext<?>(v18584)
  t355 = concat(extract<63:8>(v18585), (extract<7:0>(v18577) & extract<7:0>(v18569)))
  t356 = (v18596 ^ v18594)
  t357 = (v18598 * v18594)
  t358 = (v18609 >> 0x3c)
  t359 = (v18618 >> 0x20)
  t360 = (v18620 >> (zext<64>(extract<7:0>(v18611)) & 0x3f))
  t361 = concat(extract<63:8>(v18585), ((extract<7:0>(v18577) & extract<7:0>(v18569)) ^ extract<7:0>(v18569)))
  t362 = (v18627 ^ v18605)
  t363 = (v18641 * v18594)
  t364 = (v18654 ^ v18652)
  t365 = (v18656 * v18652)
  t366 = (v18667 >> 0x3c)
  t367 = (v18676 >> 0x20)
  t368 = (v18678 >> (zext<64>(extract<7:0>(v18669)) & 0x3f))
  t369 = (v18685 ^ v18663)
  t370 = (v18692 * v18652)
  t371 = (v18648 ^ v18699)
  t372 = (v18710 ^ v18703)
  t373 = (v18721 ^ v18719)
  t374 = (v18723 * v18719)
  t375 = (v18734 >> 0x3c)
  t376 = (v18754 >> 0x20)
  t377 = (v18756 >> (zext<64>(extract<7:0>(v18736)) & 0x3f))
  t378 = (v18763 ^ v18730)
  t379 = (v18770 * v18719)
  t380 = (v18777 ^ v18699)
  t381 = (v18788 ^ v18781)
  t382 = (v18546 ^ v18797)
  t383 = (v18799 * v18797)
  t384 = (v18810 >> 0x3c)
  t385 = (v18819 >> 0x20)
  t386 = (v18821 >> (zext<64>(extract<7:0>(v18812)) & 0x3f))
  t387 = (v18790 | v18712)
  t388 = (v18828 ^ v18806)
  t389 = (v18842 * v18797)
  t390 = (v18849 ^ v18699)
  t391 = (v18860 ^ v18853)
  t392 = (v18862 | v18835)
  t393 = concat(extract<63:8>(v18806), ((v18874 == 0) ? 0x1 : 0x0))
  t394 = concat(extract<63:8>(v18585), ~(((extract<7:0>(v18577) & extract<7:0>(v18569)) ^ extract<7:0>(v18569))))
  t395 = concat(extract<63:8>(v18806), (((v18874 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v18577) & extract<7:0>(v18569)) ^ extract<7:0>(v18569)))))
  t396 = concat(extract<63:8>(v18577), (extract<7:0>(v18577) & (((v18874 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v18577) & extract<7:0>(v18569)) ^ extract<7:0>(v18569))))))
  t397 = concat(extract<63:8>(v18577), ((extract<7:0>(v18577) & (((v18874 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v18577) & extract<7:0>(v18569)) ^ extract<7:0>(v18569))))) ^ (((v18874 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v18577) & extract<7:0>(v18569)) ^ extract<7:0>(v18569))))))
  t398 = zext<?>(v19104)
  t399 = zext<?>(v19120)
  t400 = concat(extract<63:8>(v19121), 0x0)
  t401 = (v18287 | v18325)
  t402 = (v19293 | v18147)
  t403 = concat(0x0, ((v19312 == 0) ? 0x1 : 0x0))
  t404 = zext<?>(v19316)
  t405 = zext<?>(v19326)
  t406 = zext<?>(v19335)
  t407 = concat(extract<63:8>(v19105), ~(v19103))
  t408 = zext<?>(v19341)
  t409 = zext<?>(v19351)
  t410 = (v19370 | v19128)
  t411 = (v19384 * v19377)
  t412 = (v19390 + v19386)
  t413 = (v19409 * v19402)
  t414 = (v19415 + v19411)
  t415 = (v19400 * v16472)
  t416 = (v19417 * v16807)
  t417 = (v19663 & v19665)
  t418 = (v19685 >> 0x25)
  t419 = (0x12 + v19537)
  t420 = (v19694 & v19665)
  t421 = zext<?>(v19713)
  t422 = zext<?>(v19718)
  t423 = (v19719 << 0x25)
  t424 = (v19727 | v19698)
  t425 = (v19752 - v19734)
  t426 = (0x10 + v19696)
  t427 = (v19858 & v19665)
  t428 = zext<?>(v19875)
  t429 = zext<?>(v19889)
  t430 = (v19890 << 0x25)
  t431 = (v19898 | v19860)
  t432 = (v19912 - v19905)
  t433 = (v19845 + v20008)
  t434 = (v20010 & v19665)
  t435 = zext<?>(v20027)
  t436 = zext<?>(v20030)
  t437 = (v20031 << 0x25)
  t438 = (v20039 | v20012)
  t439 = (v20053 - v20046)
  t440 = (v20721 + v20719)
  t441 = (v20723 & v20731)
  t442 = zext<?>(v20750)
  t443 = (v20751 << 0x25)
  t444 = (v20759 | v20733)
  t445 = (v20773 - v20766)
  t446 = (v21302 + 0x1170)
  t447 = (v21304 & v21312)
  t448 = zext<?>(v21331)
  t449 = (v21332 << 0x25)
  t450 = (v21340 | v21314)
  t451 = (v21354 - v21347)
  t452 = (v21889 - v21891)
  t453 = (v21901 + v21893)
  t454 = (0x1130 + v22207)
  t455 = (v22209 & v22211)
  t456 = zext<?>(v22269)
  t457 = (v22270 << 0x25)
  t458 = (v22213 + v22285)
  t459 = (v22293 + v22278)
  t460 = (v22301 - v22255)
  t461 = (v22327 - v22351)
  t462 = (v22343 + v22351)
  t463 = (v22964 * v19470)
  t464 = (v22980 + v22966)
  t465 = (v22980 - v22990)
  t466 = (v23148 + v23141)
  t467 = (v22990 + v22970)
  t468 = (v23176 + v23168)
  t469 = (v23217 ^ v23213)
  t470 = (v23219 * v23213)
  t471 = (v23230 >> 0x3c)
  t472 = (v23239 >> 0x20)
  t473 = (v23241 >> (zext<64>(extract<7:0>(v23232)) & 0x3f))
  t474 = zext<?>(v23255)
  t475 = (v23248 ^ v23226)
  t476 = (v23269 * v23213)
  t477 = (v23282 ^ v23280)
  t478 = (v23284 * v23280)
  t479 = (v23295 >> 0x3c)
  t480 = (v23304 >> 0x20)
  t481 = (v23306 >> (zext<64>(extract<7:0>(v23297)) & 0x3f))
  t482 = (v23313 ^ v23291)
  t483 = (v23320 * v23280)
  t484 = (v23327 ^ v23276)
  t485 = (v23338 + v23331)
  t486 = extract<63:56>(v2048)
  t487 = extract<55:48>(v2048)
  t488 = extract<47:40>(v2048)
  t489 = extract<39:32>(v2048)
  t490 = extract<31:24>(v2048)
  t491 = extract<23:16>(v2048)
  t492 = extract<15:8>(v2048)
  t493 = extract<63:56>(v2050)
  t494 = extract<55:48>(v2050)
  t495 = extract<47:40>(v2050)
  t496 = extract<39:32>(v2050)
  t497 = extract<31:24>(v2050)
  t498 = extract<23:16>(v2050)
  t499 = extract<15:8>(v2050)
  t500 = extract<63:56>(v2054)
  t501 = extract<55:48>(v2054)
  t502 = extract<47:40>(v2054)
  t503 = extract<39:32>(v2054)
  t504 = extract<31:24>(v2054)
  t505 = extract<23:16>(v2054)
  t506 = extract<15:8>(v2054)
  t507 = extract<63:56>(v2058)
  t508 = extract<55:48>(v2058)
  t509 = extract<47:40>(v2058)
  t510 = extract<39:32>(v2058)
  t511 = extract<31:24>(v2058)
  t512 = extract<23:16>(v2058)
  t513 = extract<15:8>(v2058)
  t514 = extract<63:56>(v2056)
  t515 = extract<55:48>(v2056)
  t516 = extract<47:40>(v2056)
  t517 = extract<39:32>(v2056)
  t518 = extract<31:24>(v2056)
  t519 = extract<23:16>(v2056)
  t520 = extract<15:8>(v2056)
  t521 = extract<63:56>(v2051)
  t522 = extract<55:48>(v2051)
  t523 = extract<47:40>(v2051)
  t524 = extract<39:32>(v2051)
  t525 = extract<31:24>(v2051)
  t526 = extract<23:16>(v2051)
  t527 = extract<15:8>(v2051)
  t528 = extract<63:56>(v2053)
  t529 = extract<55:48>(v2053)
  t530 = extract<47:40>(v2053)
  t531 = extract<39:32>(v2053)
  t532 = extract<31:24>(v2053)
  t533 = extract<23:16>(v2053)
  t534 = extract<15:8>(v2053)
  t535 = extract<63:56>(v2055)
  t536 = extract<55:48>(v2055)
  t537 = extract<47:40>(v2055)
  t538 = extract<39:32>(v2055)
  t539 = extract<31:24>(v2055)
  t540 = extract<23:16>(v2055)
  t541 = extract<15:8>(v2055)
  t542 = extract<63:56>(v2057)
  t543 = extract<55:48>(v2057)
  t544 = extract<47:40>(v2057)
  t545 = extract<39:32>(v2057)
  t546 = extract<31:24>(v2057)
  t547 = extract<23:16>(v2057)
  t548 = extract<15:8>(v2057)
  t549 = extract<63:56>(v2403)
  t550 = extract<55:48>(v2403)
  t551 = extract<47:40>(v2403)
  t552 = extract<39:32>(v2403)
  t553 = extract<31:24>(v2403)
  t554 = extract<23:16>(v2403)
  t555 = extract<15:8>(v2403)
  t556 = extract<63:56>(v2059)
  t557 = extract<55:48>(v2059)
  t558 = extract<47:40>(v2059)
  t559 = extract<39:32>(v2059)
  t560 = extract<31:24>(v2059)
  t561 = extract<23:16>(v2059)
  t562 = extract<15:8>(v2059)
  t563 = extract<63:56>(v2049)
  t564 = extract<55:48>(v2049)
  t565 = extract<47:40>(v2049)
  t566 = extract<39:32>(v2049)
  t567 = extract<31:24>(v2049)
  t568 = extract<23:16>(v2049)
  t569 = extract<15:8>(v2049)
  t570 = extract<31:0>(v2792)
  t571 = (v2858 & 0x3ffffff)
  t572 = extract<31:24>(v2861)
  t573 = extract<23:16>(v2861)
  t574 = extract<15:8>(v2861)
  t575 = extract<31:0>((0x10 + v2792))
  t576 = (v2878 & 0x3ffffff)
  t577 = extract<63:56>(v2893)
  t578 = extract<55:48>(v2893)
  t579 = extract<47:40>(v2893)
  t580 = extract<39:32>(v2893)
  t581 = extract<31:24>(v2893)
  t582 = extract<23:16>(v2893)
  t583 = extract<15:8>(v2893)
  t584 = extract<31:0>(v2893)
  t585 = (v2911 & 0x3ffffff)
  t586 = extract<31:24>(v2914)
  t587 = extract<23:16>(v2914)
  t588 = extract<15:8>(v2914)
  t589 = (v2881 - v2861)
  t590 = (v2939 + zext<?>(v2933))
  t591 = (v2942 & 0x3ffffff)
  t592 = extract<63:56>(v2977)
  t593 = extract<55:48>(v2977)
  t594 = extract<47:40>(v2977)
  t595 = extract<39:32>(v2977)
  t596 = extract<31:24>(v2977)
  t597 = extract<23:16>(v2977)
  t598 = extract<15:8>(v2977)
  t599 = (v2953 - v2914)
  t600 = extract<31:0>(v2977)
  t601 = (extract<15:0>(v2977) + zext<?>(v2997))
  t602 = zext<?>(v3014)
  t603 = extract<63:56>(v3143)
  t604 = extract<55:48>(v3143)
  t605 = extract<47:40>(v3143)
  t606 = extract<39:32>(v3143)
  t607 = extract<31:24>(v3143)
  t608 = extract<23:16>(v3143)
  t609 = extract<15:8>(v3143)
  t610 = extract<63:56>(v3041)
  t611 = extract<55:48>(v3041)
  t612 = extract<47:40>(v3041)
  t613 = extract<39:32>(v3041)
  t614 = extract<31:24>(v3041)
  t615 = extract<23:16>(v3041)
  t616 = extract<15:8>(v3041)
  t617 = extract<63:56>(v3283)
  t618 = extract<55:48>(v3283)
  t619 = extract<47:40>(v3283)
  t620 = extract<39:32>(v3283)
  t621 = extract<31:24>(v3283)
  t622 = extract<23:16>(v3283)
  t623 = extract<15:8>(v3283)
  t624 = extract<63:56>(v3045)
  t625 = extract<55:48>(v3045)
  t626 = extract<47:40>(v3045)
  t627 = extract<39:32>(v3045)
  t628 = extract<31:24>(v3045)
  t629 = extract<23:16>(v3045)
  t630 = extract<15:8>(v3045)
  t631 = extract<63:56>(v3376)
  t632 = extract<55:48>(v3376)
  t633 = extract<47:40>(v3376)
  t634 = extract<39:32>(v3376)
  t635 = extract<31:24>(v3376)
  t636 = extract<23:16>(v3376)
  t637 = extract<15:8>(v3376)
  t638 = (extract<31:0>(v3396) & extract<31:0>(v3301))
  t639 = extract<63:56>(v3410)
  t640 = extract<55:48>(v3410)
  t641 = extract<47:40>(v3410)
  t642 = extract<39:32>(v3410)
  t643 = extract<31:24>(v3398)
  t644 = extract<23:16>(v3398)
  t645 = extract<15:8>(v3398)
  t646 = extract<63:56>(v3527)
  t647 = extract<55:48>(v3527)
  t648 = extract<47:40>(v3527)
  t649 = extract<39:32>(v3527)
  t650 = extract<31:24>(v3527)
  t651 = extract<23:16>(v3527)
  t652 = extract<15:8>(v3527)
  t653 = extract<31:0>((0x11 + v3307))
  t654 = (v3550 & 0x3ffffff)
  t655 = (v3553 - v2861)
  t656 = (extract<31:0>(v3569) + zext<?>(v3563))
  t657 = (v3571 & 0x3ffffff)
  t658 = (v3596 - v2914)
  t659 = extract<31:0>(v3612)
  t660 = (extract<15:0>(v3612) + zext<?>(v3606))
  t661 = zext<?>(v3625)
  t662 = extract<63:56>(v3665)
  t663 = extract<55:48>(v3665)
  t664 = extract<47:40>(v3665)
  t665 = extract<39:32>(v3665)
  t666 = extract<31:24>(v3665)
  t667 = extract<23:16>(v3665)
  t668 = extract<15:8>(v3665)
  t669 = extract<63:56>(v3678)
  t670 = extract<55:48>(v3678)
  t671 = extract<47:40>(v3678)
  t672 = extract<39:32>(v3678)
  t673 = extract<31:24>(v3678)
  t674 = extract<23:16>(v3678)
  t675 = extract<15:8>(v3678)
  t676 = extract<63:56>(v3717)
  t677 = extract<55:48>(v3717)
  t678 = extract<47:40>(v3717)
  t679 = extract<39:32>(v3717)
  t680 = extract<31:24>(v3717)
  t681 = extract<23:16>(v3717)
  t682 = extract<15:8>(v3717)
  t683 = extract<63:56>(v3743)
  t684 = extract<55:48>(v3743)
  t685 = extract<47:40>(v3743)
  t686 = extract<39:32>(v3743)
  t687 = extract<31:24>(v3743)
  t688 = extract<23:16>(v3743)
  t689 = extract<15:8>(v3743)
  t690 = extract<63:56>(v3756)
  t691 = extract<55:48>(v3756)
  t692 = extract<47:40>(v3756)
  t693 = extract<39:32>(v3756)
  t694 = extract<31:24>(v3756)
  t695 = extract<23:16>(v3756)
  t696 = extract<15:8>(v3756)
  t697 = extract<63:56>(v3797)
  t698 = extract<55:48>(v3797)
  t699 = extract<47:40>(v3797)
  t700 = extract<39:32>(v3797)
  t701 = extract<31:24>(v3797)
  t702 = extract<23:16>(v3797)
  t703 = extract<15:8>(v3797)
  t704 = extract<63:56>(v3810)
  t705 = extract<55:48>(v3810)
  t706 = extract<47:40>(v3810)
  t707 = extract<39:32>(v3810)
  t708 = extract<31:24>(v3810)
  t709 = extract<23:16>(v3810)
  t710 = extract<15:8>(v3810)
  t711 = extract<31:0>(v3823)
  t712 = extract<31:0>(v3940)
  t713 = extract<31:0>(v4299)
  t714 = (v4301 & 0x3ffffff)
  t715 = extract<31:0>((0x11 + v4299))
  t716 = (v4314 & 0x3ffffff)
  t717 = extract<63:56>(v4299)
  t718 = extract<55:48>(v4299)
  t719 = extract<47:40>(v4299)
  t720 = extract<39:32>(v4299)
  t721 = extract<31:24>(v4299)
  t722 = extract<23:16>(v4299)
  t723 = extract<15:8>(v4299)
  t724 = extract<63:56>(v4338)
  t725 = extract<55:48>(v4338)
  t726 = extract<47:40>(v4338)
  t727 = extract<39:32>(v4338)
  t728 = extract<31:24>(v4338)
  t729 = extract<23:16>(v4338)
  t730 = extract<15:8>(v4338)
  t731 = extract<31:0>(v4338)
  t732 = (v4356 & 0x3ffffff)
  t733 = (v4317 - v4306)
  t734 = (v4377 + zext<?>(v4371))
  t735 = (v4380 & 0x3ffffff)
  t736 = extract<63:56>(v4413)
  t737 = extract<55:48>(v4413)
  t738 = extract<47:40>(v4413)
  t739 = extract<39:32>(v4413)
  t740 = extract<31:24>(v4413)
  t741 = extract<23:16>(v4413)
  t742 = extract<15:8>(v4413)
  t743 = (v4405 - v4359)
  t744 = extract<31:0>(v4413)
  t745 = (extract<15:0>(v4413) + zext<?>(v4433))
  t746 = zext<?>(v4450)
  t747 = extract<31:0>((0x12 + v4515))
  t748 = (v4517 & 0x3ffffff)
  t749 = (v4520 - 0x12)
  t750 = extract<31:0>((v4543 + v4545))
  t751 = (v4547 & 0x3ffffff)
  t752 = (extract<31:0>(v4580) & extract<31:0>(v4543))
  t753 = (v4582 + extract<31:0>(v4590))
  t754 = extract<31:0>((0x12 + v5143))
  t755 = (v5145 & 0x3ffffff)
  t756 = (v5150 - 0x12)
  t757 = (extract<31:0>(v5175) + extract<31:0>(v5173))
  t758 = (v5177 & 0x3ffffff)
  t759 = (extract<31:0>(v5216) & extract<31:0>(v5173))
  t760 = (v5218 + extract<31:0>(v4413))
  t761 = extract<31:0>((0x1024 + v4515))
  t762 = (v5296 & 0x3ffffff)
  t763 = (v5301 - v2861)
  t764 = extract<31:0>(v4545)
  t765 = (v5317 + zext<?>(v5311))
  t766 = (v5320 & 0x3ffffff)
  t767 = (v5345 - v2914)
  t768 = extract<31:0>(v4590)
  t769 = (extract<15:0>(v4590) + zext<?>(v5355))
  t770 = zext<?>(v5372)
  t771 = extract<31:0>(v5401)
  t772 = extract<63:56>(v5971)
  t773 = extract<55:48>(v5971)
  t774 = extract<47:40>(v5971)
  t775 = extract<39:32>(v5971)
  t776 = extract<31:0>((v6016 + v6014))
  t777 = (v6018 & 0x3ffffff)
  t778 = (v6023 - 0x1028)
  t779 = (extract<31:0>(v6048) + extract<31:0>(v6046))
  t780 = (v6050 & 0x3ffffff)
  t781 = (extract<31:0>(v6089) & extract<31:0>(v6046))
  t782 = (v6091 + extract<31:0>(v4590))
  t783 = extract<63:56>(v6608)
  t784 = extract<55:48>(v6608)
  t785 = extract<47:40>(v6608)
  t786 = extract<39:32>(v6608)
  t787 = extract<31:0>((v6667 + v6665))
  t788 = (v6669 & 0x3ffffff)
  t789 = (v6672 - 0x1014)
  t790 = (extract<31:0>(v6697) + extract<31:0>(v6695))
  t791 = (v6699 & 0x3ffffff)
  t792 = (extract<31:0>(v6740) & extract<31:0>(v6695))
  t793 = (v6742 + extract<31:0>(v4413))
  t794 = extract<63:56>(v7639)
  t795 = extract<55:48>(v7639)
  t796 = extract<47:40>(v7639)
  t797 = extract<39:32>(v7639)
  t798 = extract<31:24>(v7639)
  t799 = extract<23:16>(v7639)
  t800 = extract<15:8>(v7639)
  t801 = extract<63:56>(v7809)
  t802 = extract<55:48>(v7809)
  t803 = extract<47:40>(v7809)
  t804 = extract<39:32>(v7809)
  t805 = extract<31:24>(v7809)
  t806 = extract<23:16>(v7809)
  t807 = extract<15:8>(v7809)
  t808 = extract<63:56>(v12580)
  t809 = extract<55:48>(v12580)
  t810 = extract<47:40>(v12580)
  t811 = extract<39:32>(v12580)
  t812 = extract<31:24>(v12580)
  t813 = extract<23:16>(v12580)
  t814 = extract<15:8>(v12580)
  t815 = extract<63:56>(v13178)
  t816 = extract<55:48>(v13178)
  t817 = extract<47:40>(v13178)
  t818 = extract<39:32>(v13178)
  t819 = extract<31:24>(v13178)
  t820 = extract<23:16>(v13178)
  t821 = extract<15:8>(v13178)
  t822 = extract<63:56>(v13198)
  t823 = extract<55:48>(v13198)
  t824 = extract<47:40>(v13198)
  t825 = extract<39:32>(v13198)
  t826 = extract<31:24>(v13198)
  t827 = extract<23:16>(v13198)
  t828 = extract<15:8>(v13198)
  t829 = extract<63:56>(v13241)
  t830 = extract<55:48>(v13241)
  t831 = extract<47:40>(v13241)
  t832 = extract<39:32>(v13241)
  t833 = extract<31:24>(v13241)
  t834 = extract<23:16>(v13241)
  t835 = extract<15:8>(v13241)
  t836 = extract<63:56>(v13278)
  t837 = extract<55:48>(v13278)
  t838 = extract<47:40>(v13278)
  t839 = extract<39:32>(v13278)
  t840 = extract<31:24>(v13278)
  t841 = extract<23:16>(v13278)
  t842 = extract<15:8>(v13278)
  t843 = extract<63:56>(v14301)
  t844 = extract<55:48>(v14301)
  t845 = extract<47:40>(v14301)
  t846 = extract<39:32>(v14301)
  t847 = extract<31:24>(v14301)
  t848 = extract<23:16>(v14301)
  t849 = extract<15:8>(v14301)
  t850 = extract<31:0>((0x14 + v14403))
  t851 = (v14405 & 0x3ffffff)
  t852 = (v14410 - 0x14)
  t853 = (extract<31:0>(v14437) + extract<31:0>(v14435))
  t854 = (v14439 & 0x3ffffff)
  t855 = (extract<31:0>(v14478) & extract<31:0>(v14435))
  t856 = (v14480 + extract<31:0>(v2977))
  t857 = extract<63:56>(v14513)
  t858 = extract<55:48>(v14513)
  t859 = extract<47:40>(v14513)
  t860 = extract<39:32>(v14513)
  t861 = extract<31:24>(v14513)
  t862 = extract<23:16>(v14513)
  t863 = extract<15:8>(v14513)
  t864 = extract<63:56>(v14642)
  t865 = extract<55:48>(v14642)
  t866 = extract<47:40>(v14642)
  t867 = extract<39:32>(v14642)
  t868 = extract<31:24>(v14642)
  t869 = extract<23:16>(v14642)
  t870 = extract<15:8>(v14642)
  t871 = (0x1 | ((v14668 == 0) ? 0x1 : 0x0))
  t872 = zext<?>(v14748)
  t873 = extract<63:56>(v15519)
  t874 = extract<55:48>(v15519)
  t875 = extract<47:40>(v15519)
  t876 = extract<39:32>(v15519)
  t877 = extract<31:24>(v15519)
  t878 = extract<23:16>(v15519)
  t879 = extract<15:8>(v15519)
  t880 = (extract<31:0>(v15708) + 0xdcfef6b6)
  t881 = extract<63:56>(v15739)
  t882 = extract<55:48>(v15739)
  t883 = extract<47:40>(v15739)
  t884 = extract<39:32>(v15739)
  t885 = extract<31:24>(v15739)
  t886 = extract<23:16>(v15739)
  t887 = extract<15:8>(v15739)
  t888 = (v15710 & 0x3ffffff)
  t889 = (0xfef6b6 - v15792)
  t890 = (extract<31:0>(v15837) + extract<31:0>(v15835))
  t891 = (0x4674e9b7 + v15839)
  t892 = (0x3ffffff & v15848)
  t893 = (0x51 + extract<31:0>(v2977))
  t894 = (0x274e9b7 - v15857)
  t895 = extract<63:56>(v15940)
  t896 = extract<55:48>(v15940)
  t897 = extract<47:40>(v15940)
  t898 = extract<39:32>(v15940)
  t899 = extract<31:24>(v15940)
  t900 = extract<23:16>(v15940)
  t901 = extract<15:8>(v15940)
  t902 = extract<63:56>(v15953)
  t903 = extract<55:48>(v15953)
  t904 = extract<47:40>(v15953)
  t905 = extract<39:32>(v15953)
  t906 = extract<31:24>(v15953)
  t907 = extract<23:16>(v15953)
  t908 = extract<15:8>(v15953)
  t909 = extract<63:56>(v14945)
  t910 = extract<55:48>(v14945)
  t911 = extract<47:40>(v14945)
  t912 = extract<39:32>(v14945)
  t913 = extract<31:24>(v14945)
  t914 = extract<23:16>(v14945)
  t915 = extract<15:8>(v14945)
  t916 = extract<63:56>(v16014)
  t917 = extract<55:48>(v16014)
  t918 = extract<47:40>(v16014)
  t919 = extract<39:32>(v16014)
  t920 = extract<31:24>(v16014)
  t921 = extract<23:16>(v16014)
  t922 = extract<15:8>(v16014)
  t923 = (v15839 & 0x3ffffff)
  t924 = (extract<31:0>(v16045) & extract<31:0>(v15835))
  t925 = (v16047 | extract<31:0>(v16029))
  t926 = (v16055 + v15886)
  t927 = extract<63:56>(v16236)
  t928 = extract<55:48>(v16236)
  t929 = extract<47:40>(v16236)
  t930 = extract<39:32>(v16236)
  t931 = extract<31:24>(v16236)
  t932 = extract<23:16>(v16236)
  t933 = extract<15:8>(v16236)
  t934 = extract<63:56>(v16807)
  t935 = extract<55:48>(v16807)
  t936 = extract<47:40>(v16807)
  t937 = extract<39:32>(v16807)
  t938 = extract<31:24>(v16807)
  t939 = extract<23:16>(v16807)
  t940 = extract<15:8>(v16807)
  t941 = extract<63:56>(v16934)
  t942 = extract<55:48>(v16934)
  t943 = extract<47:40>(v16934)
  t944 = extract<39:32>(v16934)
  t945 = extract<31:24>(v16934)
  t946 = extract<23:16>(v16934)
  t947 = extract<15:8>(v16934)
  t948 = extract<63:56>(v17428)
  t949 = extract<55:48>(v17428)
  t950 = extract<47:40>(v17428)
  t951 = extract<39:32>(v17428)
  t952 = extract<31:24>(v17428)
  t953 = extract<23:16>(v17428)
  t954 = extract<15:8>(v17428)
  t955 = extract<63:56>(v18011)
  t956 = extract<55:48>(v18011)
  t957 = extract<47:40>(v18011)
  t958 = extract<39:32>(v18011)
  t959 = extract<31:24>(v18011)
  t960 = extract<23:16>(v18011)
  t961 = extract<15:8>(v18011)
  t962 = extract<63:56>(v18147)
  t963 = extract<55:48>(v18147)
  t964 = extract<47:40>(v18147)
  t965 = extract<39:32>(v18147)
  t966 = extract<31:24>(v18147)
  t967 = extract<23:16>(v18147)
  t968 = extract<15:8>(v18147)
  t969 = extract<63:56>(v18089)
  t970 = extract<55:48>(v18089)
  t971 = extract<47:40>(v18089)
  t972 = extract<39:32>(v18089)
  t973 = extract<31:24>(v18089)
  t974 = extract<23:16>(v18089)
  t975 = extract<15:8>(v18089)
  t976 = extract<63:56>(v18083)
  t977 = extract<55:48>(v18083)
  t978 = extract<47:40>(v18083)
  t979 = extract<39:32>(v18083)
  t980 = extract<31:24>(v18083)
  t981 = extract<23:16>(v18083)
  t982 = extract<15:8>(v18083)
  t983 = extract<63:56>(v18287)
  t984 = extract<55:48>(v18287)
  t985 = extract<47:40>(v18287)
  t986 = extract<39:32>(v18287)
  t987 = extract<31:24>(v18287)
  t988 = extract<23:16>(v18287)
  t989 = extract<15:8>(v18287)
  t990 = extract<63:56>(v18325)
  t991 = extract<55:48>(v18325)
  t992 = extract<47:40>(v18325)
  t993 = extract<39:32>(v18325)
  t994 = extract<31:24>(v18325)
  t995 = extract<23:16>(v18325)
  t996 = extract<15:8>(v18325)
  t997 = extract<63:56>(v18382)
  t998 = extract<55:48>(v18382)
  t999 = extract<47:40>(v18382)
  t1000 = extract<39:32>(v18382)
  t1001 = extract<31:24>(v18382)
  t1002 = extract<23:16>(v18382)
  t1003 = extract<15:8>(v18382)
  t1004 = extract<63:56>(v18401)
  t1005 = extract<55:48>(v18401)
  t1006 = extract<47:40>(v18401)
  t1007 = extract<39:32>(v18401)
  t1008 = extract<31:24>(v18401)
  t1009 = extract<23:16>(v18401)
  t1010 = extract<15:8>(v18401)
  t1011 = (extract<31:0>(v18420) + zext<?>(v18478))
  t1012 = (v18469 - 0x1)
  t1013 = (v18484 - (0xffffffff + zext<?>(v18495)))
  t1014 = (v18503 - 0x1)
  t1015 = (v18553 >> 0x1a)
  t1016 = (v18561 & 0x1)
  t1017 = extract<31:0>(v18577)
  t1018 = ((extract<7:0>(v18577) & (((v18874 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v18577) & extract<7:0>(v18569)) ^ extract<7:0>(v18569))))) ^ (((v18874 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v18577) & extract<7:0>(v18569)) ^ extract<7:0>(v18569)))))
  t1019 = zext<?>(v19103)
  t1020 = (v19104 & 0x1)
  t1021 = extract<63:56>(v19121)
  t1022 = extract<55:48>(v19121)
  t1023 = extract<47:40>(v19121)
  t1024 = extract<39:32>(v19121)
  t1025 = extract<31:24>(v19120)
  t1026 = extract<23:16>(v19120)
  t1027 = extract<15:8>(v19120)
  t1028 = extract<31:0>(v19314)
  t1029 = (0x8a & v19316)
  t1030 = extract<7:0>(v19326)
  t1031 = zext<?>(v19334)
  t1032 = ~(v19103)
  t1033 = zext<?>(v19340)
  t1034 = (v19341 & v19335)
  t1035 = extract<63:56>(v19427)
  t1036 = extract<55:48>(v19427)
  t1037 = extract<47:40>(v19427)
  t1038 = extract<39:32>(v19427)
  t1039 = extract<31:24>(v19427)
  t1040 = extract<23:16>(v19427)
  t1041 = extract<15:8>(v19427)
  t1042 = extract<63:56>(v19442)
  t1043 = extract<55:48>(v19442)
  t1044 = extract<47:40>(v19442)
  t1045 = extract<39:32>(v19442)
  t1046 = extract<31:24>(v19442)
  t1047 = extract<23:16>(v19442)
  t1048 = extract<15:8>(v19442)
  t1049 = extract<63:56>(v19470)
  t1050 = extract<55:48>(v19470)
  t1051 = extract<47:40>(v19470)
  t1052 = extract<39:32>(v19470)
  t1053 = extract<31:24>(v19470)
  t1054 = extract<23:16>(v19470)
  t1055 = extract<15:8>(v19470)
  t1056 = extract<63:56>(v19485)
  t1057 = extract<55:48>(v19485)
  t1058 = extract<47:40>(v19485)
  t1059 = extract<39:32>(v19485)
  t1060 = extract<31:24>(v19485)
  t1061 = extract<23:16>(v19485)
  t1062 = extract<15:8>(v19485)
  t1063 = extract<63:56>(v19539)
  t1064 = extract<55:48>(v19539)
  t1065 = extract<47:40>(v19539)
  t1066 = extract<39:32>(v19539)
  t1067 = extract<31:24>(v19539)
  t1068 = extract<23:16>(v19539)
  t1069 = extract<15:8>(v19539)
  t1070 = extract<63:56>(v19667)
  t1071 = extract<55:48>(v19667)
  t1072 = extract<47:40>(v19667)
  t1073 = extract<39:32>(v19667)
  t1074 = extract<31:24>(v19667)
  t1075 = extract<23:16>(v19667)
  t1076 = extract<15:8>(v19667)
  t1077 = (v19698 - 0x12)
  t1078 = extract<31:0>(v19687)
  t1079 = (v19713 + zext<?>(v19707))
  t1080 = extract<63:56>(v19696)
  t1081 = extract<55:48>(v19696)
  t1082 = extract<47:40>(v19696)
  t1083 = extract<39:32>(v19696)
  t1084 = extract<31:24>(v19696)
  t1085 = extract<23:16>(v19696)
  t1086 = extract<15:8>(v19696)
  t1087 = (v19860 - 0x10)
  t1088 = extract<31:0>(v19716)
  t1089 = extract<63:56>(v19716)
  t1090 = extract<55:48>(v19716)
  t1091 = extract<47:40>(v19716)
  t1092 = extract<39:32>(v19716)
  t1093 = extract<31:24>(v19716)
  t1094 = extract<23:16>(v19716)
  t1095 = extract<15:8>(v19716)
  t1096 = (v19875 + zext<?>(v19869))
  t1097 = (v20012 - v20008)
  t1098 = (v20027 + zext<?>(v20021))
  t1099 = (v20733 - v20719)
  t1100 = (extract<31:0>(v20748) + zext<?>(v20742))
  t1101 = (v21314 - v19667)
  t1102 = (extract<31:0>(v21329) + zext<?>(v21323))
  t1103 = (v22213 - v19667)
  t1104 = (extract<31:0>(v22267) + zext<?>(v22261))
  t1105 = extract<63:56>(v23186)
  t1106 = extract<55:48>(v23186)
  t1107 = extract<47:40>(v23186)
  t1108 = extract<39:32>(v23186)
  t1109 = extract<31:24>(v23186)
  t1110 = extract<23:16>(v23186)
  t1111 = extract<15:8>(v23186)
  t1112 = (extract<31:0>(v19485) * 0xc45d59)
  t1113 = extract<31:24>(v23255)
  t1114 = extract<23:16>(v23255)
  t1115 = extract<15:8>(v23255)
  t1116 = extract<7:0>(v23255)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14282b1ec: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ab7692: mov rbp, rsp
    rbp = v2770;

    // 0x141ab769c: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141ab76a4: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x141ab76e3: mov eax, ecx
    rax = t1;

    // 0x141ab76e5: and eax, r13d
    rax = t2;

    // 0x141ab76e8: mov esi, eax
    rsi = t2;

    // 0x141ab76ed: lea edi, [rcx + 0x10]
    rdi = t3;

    // 0x141ab76f0: and edi, r13d
    rdi = t4;

    // 0x141ab76f3: mov rax, rcx
    rax = v2792;

    // 0x141ab76f6: mov rdx, rcx
    rdx = v2792;

    // 0x141ab76f9: shr rax, 0x1a
    rax = t5;

    // 0x141ab7704: mov ecx, eax
    rcx = t6;

    // 0x141ab7706: and ecx, r13d
    rcx = t7;

    // 0x141ab7709: mov ebx, ecx
    rbx = t7;

    // 0x141ab7710: mov ecx, eax
    rcx = t8;

    // 0x141ab7712: adc ecx, 0
    rcx = t9;

    // 0x141ab7715: mov esi, ecx
    rsi = t9;

    // 0x141ab7717: and esi, r13d
    rsi = t10;

    // 0x141ab771a: shl rcx, 0x1a
    rcx = t11;

    // 0x141ab771e: or rdi, rcx
    rdi = t12;

    // 0x141ab7721: mov rax, rdx
    rax = v2891;

    // 0x141ab7724: shr rax, 0x34
    rax = t13;

    // 0x141ab7731: mov ecx, eax
    rcx = t14;

    // 0x141ab7733: adc cx, 0
    rcx = t15;

    // 0x141ab7737: movzx ecx, cx
    rcx = t16;

    // 0x141ab773a: shl rcx, 0x34
    rcx = t17;

    // 0x141ab7748: and rdi, rax
    rdi = t18;

    // 0x141ab774b: or rdi, rcx
    rdi = t19;

    // 0x141ab774e: mov rax, rdi
    rax = v3034;

    // 0x141ab775b: mov r10, rdx
    r10 = v2891;

    // 0x141ab775e: mov r8, rdx
    r8 = v2891;

    // 0x141ab7761: xor r8, rdi
    r8 = t20;

    // 0x141ab7764: imul r8, rdi
    r8 = t21;

    // 0x141ab7768: mov rcx, r8
    rcx = v3056;

    // 0x141ab776b: shr rcx, 0x3c
    rcx = t22;

    // 0x141ab776f: mov rsi, r8
    rsi = v3056;

    // 0x141ab7772: shr rsi, 0x20
    rsi = t23;

    // 0x141ab7776: shr rsi, cl
    rsi = t24;

    // 0x141ab7779: xor rsi, r8
    rsi = t25;

    // 0x141ab7786: mov r9, rdx
    r9 = v2891;

    // 0x141ab7789: xor r9, r8
    r9 = t26;

    // 0x141ab778c: imul r9, r8
    r9 = t27;

    // 0x141ab7790: mov rcx, r9
    rcx = v3103;

    // 0x141ab7793: shr rcx, 0x3c
    rcx = t28;

    // 0x141ab7797: mov r11, r9
    r11 = v3103;

    // 0x141ab779a: shr r11, 0x20
    r11 = t29;

    // 0x141ab779e: shr r11, cl
    r11 = t30;

    // 0x141ab77a1: imul rsi, rdi
    rsi = t31;

    // 0x141ab77a5: xor r11, r9
    r11 = t32;

    // 0x141ab77a8: imul r11, r8
    r11 = t33;

    // 0x141ab77ac: xor rsi, r11
    rsi = t34;

    // 0x141ab77b9: mov r8, rdx
    r8 = v2891;

    // 0x141ab77bc: xor r8, rdi
    r8 = t35;

    // 0x141ab77bf: imul r8, rdi
    r8 = t36;

    // 0x141ab77c3: mov rcx, r8
    rcx = v3165;

    // 0x141ab77c6: shr rcx, 0x3c
    rcx = t37;

    // 0x141ab77ca: mov r9, r8
    r9 = v3165;

    // 0x141ab77cd: shr r9, 0x20
    r9 = t38;

    // 0x141ab77d1: shr r9, cl
    r9 = t39;

    // 0x141ab77de: xor rcx, rsi
    rcx = t40;

    // 0x141ab77e1: xor r9, r8
    r9 = t41;

    // 0x141ab77e4: imul r9, rdi
    r9 = t42;

    // 0x141ab77e8: xor r9, r11
    r9 = t43;

    // 0x141ab77eb: mov r15, r11
    r15 = v3143;

    // 0x141ab77fc: xor r8, r9
    r8 = t44;

    // 0x141ab780d: mov rdi, rax
    rdi = v3041;

    // 0x141ab7810: sub rdi, rdx
    rdi = t45;

    // 0x141ab7817: sub rsi, rax
    rsi = t46;

    // 0x141ab781c: or r8, rcx
    r8 = t47;

    // 0x141ab7826: sete bl
    rbx = t48;

    // 0x141ab7833: mov r9, r10
    r9 = v3045;

    // 0x141ab7836: mov r11, r10
    r11 = v3045;

    // 0x141ab783d: xor r9, r8
    r9 = t49;

    // 0x141ab7840: imul r9, r8
    r9 = t50;

    // 0x141ab7844: mov rcx, r9
    rcx = v3327;

    // 0x141ab7847: shr rcx, 0x3c
    rcx = t51;

    // 0x141ab784b: mov r10, r9
    r10 = v3327;

    // 0x141ab784e: shr r10, 0x20
    r10 = t52;

    // 0x141ab7852: shr r10, cl
    r10 = t53;

    // 0x141ab7855: xor r10, r9
    r10 = t54;

    // 0x141ab7858: imul r10, r8
    r10 = t55;

    // 0x141ab785c: xor r10, r15
    r10 = t56;

    // 0x141ab7869: xor rax, r10
    rax = t57;

    // 0x141ab7878: sete al
    rax = t58;

    // 0x141ab787b: and eax, ebx
    rax = t59;

    // 0x141ab787d: imul rsi, rax
    rsi = t60;

    // 0x141ab7881: mov r8, rax
    r8 = v3399;

    // 0x141ab7884: add rsi, rdi
    rsi = t61;

    // 0x141ab78ac: mov r15, rdx
    r15 = v3243;

    // 0x141ab78c7: imul rcx, r8
    rcx = t62;

    // 0x141ab78cb: mov rdx, r8
    rdx = v3410;

    // 0x141ab78d2: add rcx, rdi
    rcx = t63;

    // 0x141ab78eb: add rax, qword ptr [r12 + 0x120]
    rax = t64;

    // 0x141ab78fe: lea r10d, [r11 + 0x11]
    r10 = t65;

    // 0x141ab7902: and r10d, r13d
    r10 = t66;

    // 0x141ab7909: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2893;

    // 0x141ab7910: adc edi, 0
    rdi = t67;

    // 0x141ab7913: mov ebx, edi
    rbx = t67;

    // 0x141ab7915: shl rdi, 0x1a
    rdi = t68;

    // 0x141ab7919: or r10, rdi
    r10 = t69;

    // 0x141ab791c: and ebx, r13d
    rbx = t70;

    // 0x141ab7922: mov rax, qword ptr [rbp - 0x108]
    rax = v2977;

    // 0x141ab7929: mov edi, eax
    rdi = t71;

    // 0x141ab792b: adc di, 0
    rdi = t72;

    // 0x141ab792f: movzx edi, di
    rdi = t73;

    // 0x141ab7932: shl rdi, 0x34
    rdi = t74;

    // 0x141ab7940: and r10, rax
    r10 = t75;

    // 0x141ab7943: or r10, rdi
    r10 = t76;

    // 0x141ab7946: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141ab7951: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141ab795a: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141ab7966: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141ab7972: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141ab7981: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141ab7990: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141ab799f: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141ab79ae: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141ab79db: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x141ab79e3: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141ab79f2: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141ab7a01: mov bl, byte ptr [rsi + r15]
    rbx = t77;

    // 0x141ab7a09: mov r8, r9
    r8 = v3468;

    // 0x141ab7a0c: sub r8, r10
    r8 = t78;

    // 0x141ab7a0f: sub r10, r15
    r10 = t79;

    // 0x141ab7a12: mov r9d, ebx
    r9 = t80;

    // 0x141ab7a15: and r9b, 0x1f
    r9 = t81;

    // 0x141ab7a23: mov r14d, ebx
    r14 = t82;

    // 0x141ab7a26: sub r14b, cl
    r14 = t83;

    // 0x141ab7a2d: shr bl, 5
    rbx = t77;

    // 0x141ab7a33: and r14b, 0x1f
    r14 = t83;

    // 0x141ab7a3a: adc bl, 0
    rbx = t77;

    // 0x141ab7a41: adc bl, 0xff
    rbx = t77;

    // 0x141ab7a44: sub bl, cl
    rbx = t77;

    // 0x141ab7a46: mov ecx, ebx
    rcx = t84;

    // 0x141ab7a48: shl cl, 5
    rcx = t85;

    // 0x141ab7a4b: or cl, r14b
    rcx = t85;

    // 0x141ab7a5b: mov r15, rax
    r15 = v3965;

    // 0x141ab7a5e: xor r15, r14
    r15 = v3967;

    // 0x141ab7a65: mov rcx, r15
    rcx = v3978;

    // 0x141ab7a6c: mov r11, r15
    r11 = v3978;

    // 0x141ab7a8a: mov r12, rax
    r12 = v3965;

    // 0x141ab7a8d: xor r12, r15
    r12 = v4014;

    // 0x141ab7a94: mov rcx, r12
    rcx = v4036;

    // 0x141ab7a9b: mov r13, r12
    r13 = v4036;

    // 0x141ab7ad1: mov r12, rax
    r12 = v3965;

    // 0x141ab7ad4: xor r12, r15
    r12 = v4106;

    // 0x141ab7adb: mov rcx, r12
    rcx = v4117;

    // 0x141ab7ae2: mov r13, r12
    r13 = v4117;

    // 0x141ab7af3: or r14, rdx
    r14 = v3482;

    // 0x141ab7b17: mov r9, rax
    r9 = v3965;

    // 0x141ab7b1a: xor r9, r12
    r9 = v4190;

    // 0x141ab7b21: mov rcx, r9
    rcx = v4201;

    // 0x141ab7b28: mov r13, r9
    r13 = v4201;

    // 0x141ab7b4e: or rcx, r15
    rcx = v4188;

    // 0x141ab7b51: or rcx, r14
    rcx = v4157;

    // 0x141ab7b54: imul r8, rcx
    r8 = t86;

    // 0x141ab7b58: add r8, r10
    r8 = t87;

    // 0x141ab7b5b: mov r14, qword ptr [rbp - 8]
    r14 = v2854;

    // 0x141ab7b63: mov rsi, rdi
    rsi = v3795;

    // 0x141ab7b66: mov r9d, esi
    r9 = t88;

    // 0x141ab7b6e: and r9d, edi
    r9 = t89;

    // 0x141ab7b71: lea r10d, [rsi + 0x11]
    r10 = t90;

    // 0x141ab7b75: and r10d, edi
    r10 = t91;

    // 0x141ab7b78: mov r11, rsi
    r11 = v4299;

    // 0x141ab7b7f: shr r11, 0x1a
    r11 = t92;

    // 0x141ab7b87: mov r15d, r11d
    r15 = t93;

    // 0x141ab7b8a: and r15d, edi
    r15 = t94;

    // 0x141ab7b95: mov r9d, r11d
    r9 = t95;

    // 0x141ab7b98: adc r9d, 0
    r9 = t96;

    // 0x141ab7b9c: mov r12d, r9d
    r12 = t96;

    // 0x141ab7b9f: shl r9, 0x1a
    r9 = t97;

    // 0x141ab7ba3: or r10, r9
    r10 = t98;

    // 0x141ab7ba6: and r12d, edx
    r12 = t99;

    // 0x141ab7ba9: shr rsi, 0x34
    rsi = t100;

    // 0x141ab7bb4: mov r9d, esi
    r9 = t101;

    // 0x141ab7bb7: adc r9w, 0
    r9 = t102;

    // 0x141ab7bbc: movzx r9d, r9w
    r9 = t103;

    // 0x141ab7bc0: shl r9, 0x34
    r9 = t104;

    // 0x141ab7bce: and r10, rdx
    r10 = t105;

    // 0x141ab7bd1: or r10, r9
    r10 = t106;

    // 0x141ab7bd8: mov r15, rsi
    r15 = v4477;

    // 0x141ab7bdb: sub r15, r10
    r15 = t107;

    // 0x141ab7bde: imul r15, rcx
    r15 = t108;

    // 0x141ab7be9: sub r10, r13
    r10 = t109;

    // 0x141ab7bec: add r15, r10
    r15 = t110;

    // 0x141ab7bf3: mov r11, qword ptr [rbp - 0x50]
    r11 = v3045;

    // 0x141ab7bf7: lea r10d, [r11 + 0x12]
    r10 = t111;

    // 0x141ab7bfb: and r10d, edi
    r10 = t112;

    // 0x141ab7c04: setb cl
    rcx = t113;

    // 0x141ab7c07: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2893;

    // 0x141ab7c0e: lea r9d, [rcx + rdi]
    r9 = t114;

    // 0x141ab7c12: mov r12, r9
    r12 = v4548;

    // 0x141ab7c15: shl r12, 0x1a
    r12 = t115;

    // 0x141ab7c19: or r10, r12
    r10 = t116;

    // 0x141ab7c26: sete r12b
    r12 = t117;

    // 0x141ab7c2a: and r12d, ecx
    r12 = t118;

    // 0x141ab7c2d: mov r14, qword ptr [rbp - 0x108]
    r14 = v2977;

    // 0x141ab7c34: add r12d, r14d
    r12 = t119;

    // 0x141ab7c37: shl r12, 0x34
    r12 = t120;

    // 0x141ab7c3b: and r10, rdx
    r10 = t121;

    // 0x141ab7c3e: or r10, r12
    r10 = t122;

    // 0x141ab7c5c: mov r8, rsi
    r8 = v4477;

    // 0x141ab7c5f: sub r8, r10
    r8 = t123;

    // 0x141ab7c62: sub r10, r13
    r10 = t124;

    // 0x141ab7cb2: mov rax, rdx
    rax = v4806;

    // 0x141ab7cb5: xor rax, r15
    rax = v4813;

    // 0x141ab7cbc: mov rcx, rax
    rcx = v4824;

    // 0x141ab7cc3: mov r12, rax
    r12 = v4824;

    // 0x141ab7cda: mov r13, rdx
    r13 = v4806;

    // 0x141ab7cdd: xor r13, rax
    r13 = v4860;

    // 0x141ab7ce4: mov rcx, r13
    rcx = v4871;

    // 0x141ab7ceb: mov r9, r13
    r9 = v4871;

    // 0x141ab7d21: mov r12, rdx
    r12 = v4806;

    // 0x141ab7d2b: xor r12, rax
    r12 = v4941;

    // 0x141ab7d32: mov rcx, r12
    rcx = v4963;

    // 0x141ab7d39: mov r13, r12
    r13 = v4963;

    // 0x141ab7d4a: or r15, qword ptr [rbp - 0x30]
    r15 = v3410;

    // 0x141ab7d6f: xor rdx, rsi
    rdx = v5036;

    // 0x141ab7d76: mov rcx, rdx
    rcx = v5045;

    // 0x141ab7d7d: mov r13, rdx
    r13 = v5045;

    // 0x141ab7da3: or rcx, r12
    rcx = v5034;

    // 0x141ab7da6: or rcx, r15
    rcx = v5003;

    // 0x141ab7da9: imul r8, rcx
    r8 = t125;

    // 0x141ab7dad: add r8, r10
    r8 = t126;

    // 0x141ab7db0: mov r15, qword ptr [rbp - 8]
    r15 = v2854;

    // 0x141ab7db8: mov rax, qword ptr [rbp - 0x38]
    rax = v4299;

    // 0x141ab7dbc: lea r9d, [rax + 0x12]
    r9 = t127;

    // 0x141ab7dc5: and r9d, eax
    r9 = t128;

    // 0x141ab7dce: setb al
    rax = t129;

    // 0x141ab7dd1: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4338;

    // 0x141ab7dd5: add edx, eax
    rdx = t130;

    // 0x141ab7dd7: mov r10, rdx
    r10 = v5178;

    // 0x141ab7dda: shl r10, 0x1a
    r10 = t131;

    // 0x141ab7dde: or r9, r10
    r9 = t132;

    // 0x141ab7dea: sete r10b
    r10 = t133;

    // 0x141ab7dee: and r10d, eax
    r10 = t134;

    // 0x141ab7df1: add r10d, dword ptr [rbp - 0x28]
    r10 = t135;

    // 0x141ab7df5: shl r10, 0x34
    r10 = t136;

    // 0x141ab7e03: and r9, rdx
    r9 = t137;

    // 0x141ab7e06: or r9, r10
    r9 = t138;

    // 0x141ab7e0d: mov r10, rsi
    r10 = v5258;

    // 0x141ab7e10: sub r10, r9
    r10 = t139;

    // 0x141ab7e13: imul r10, rcx
    r10 = t140;

    // 0x141ab7e1e: sub r9, r12
    r9 = t141;

    // 0x141ab7e21: add r10, r9
    r10 = t142;

    // 0x141ab7e28: lea r15d, [r11 + 0x1024]
    r15 = t143;

    // 0x141ab7e35: and r15d, r9d
    r15 = t144;

    // 0x141ab7e3c: mov eax, edi
    rax = t145;

    // 0x141ab7e3e: adc eax, 0
    rax = t146;

    // 0x141ab7e41: mov ecx, eax
    rcx = t146;

    // 0x141ab7e43: shl rax, 0x1a
    rax = t147;

    // 0x141ab7e47: or r15, rax
    r15 = t148;

    // 0x141ab7e4a: and ecx, r9d
    rcx = t149;

    // 0x141ab7e50: mov eax, r14d
    rax = t150;

    // 0x141ab7e53: adc ax, 0
    rax = t151;

    // 0x141ab7e57: movzx eax, ax
    rax = t152;

    // 0x141ab7e5a: shl rax, 0x34
    rax = t153;

    // 0x141ab7e5e: and r15, rdx
    r15 = t154;

    // 0x141ab7e61: or r15, rax
    r15 = t155;

    // 0x141ab7e64: mov rax, r12
    rax = v5274;

    // 0x141ab7e6b: mov cl, byte ptr [r10 + rax]
    rcx = t156;

    // 0x141ab7e6f: mov r9, rsi
    r9 = v5258;

    // 0x141ab7e72: sub r9, r15
    r9 = t157;

    // 0x141ab7e75: sub r15, rax
    r15 = t158;

    // 0x141ab7e78: mov r8d, ecx
    r8 = t159;

    // 0x141ab7e7b: neg r8b
    r8 = t160;

    // 0x141ab7e7e: and r8b, 0x1f
    r8 = t160;

    // 0x141ab7e93: shr cl, 5
    rcx = t156;

    // 0x141ab7ee2: mov rax, qword ptr [rbp - 0x48]
    rax = v4636;

    // 0x141ab7ef4: mov rax, qword ptr [rbp - 0x40]
    rax = v4768;

    // 0x141ab7f17: mov rsi, rdx
    rsi = v5655;

    // 0x141ab7f1a: xor rsi, r13
    rsi = v5662;

    // 0x141ab7f21: mov rcx, rsi
    rcx = v5673;

    // 0x141ab7f28: mov rdi, rsi
    rdi = v5673;

    // 0x141ab7f3f: mov rsi, rdx
    rsi = v5655;

    // 0x141ab7f42: xor rsi, r10
    rsi = v5709;

    // 0x141ab7f49: mov rcx, rsi
    rcx = v5720;

    // 0x141ab7f50: mov rax, rsi
    rax = v5720;

    // 0x141ab7f72: mov r13, rdx
    r13 = v5655;

    // 0x141ab7f79: xor r13, rsi
    r13 = v5771;

    // 0x141ab7f80: mov rcx, r13
    rcx = v5793;

    // 0x141ab7f87: mov r10, r13
    r10 = v5793;

    // 0x141ab7fbf: xor rdx, rsi
    rdx = v5858;

    // 0x141ab7fc6: mov rcx, rdx
    rcx = v5867;

    // 0x141ab7fcd: mov r13, rdx
    r13 = v5867;

    // 0x141ab7ffd: or rdi, r8
    rdi = v5824;

    // 0x141ab800b: or r11, qword ptr [rbp - 0x30]
    r11 = v3410;

    // 0x141ab8016: or r11, rcx
    r11 = v5971;

    // 0x141ab8019: imul r9, r11
    r9 = t161;

    // 0x141ab801d: add r9, r15
    r9 = t162;

    // 0x141ab8020: mov rbx, qword ptr [rbp - 8]
    rbx = v2854;

    // 0x141ab802d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3045;

    // 0x141ab8031: lea esi, [rcx + rax]
    rsi = t163;

    // 0x141ab8039: and esi, ecx
    rsi = t164;

    // 0x141ab803f: setb cl
    rcx = t165;

    // 0x141ab8042: mov rax, qword ptr [rbp - 0x88]
    rax = v2893;

    // 0x141ab8049: add eax, ecx
    rax = t166;

    // 0x141ab804b: mov rdi, rax
    rdi = v6051;

    // 0x141ab804e: shl rdi, 0x1a
    rdi = t167;

    // 0x141ab8052: or rsi, rdi
    rsi = t168;

    // 0x141ab805d: sete r8b
    r8 = t169;

    // 0x141ab8061: and r8d, ecx
    r8 = t170;

    // 0x141ab8077: add r8d, r14d
    r8 = t171;

    // 0x141ab807a: shl r8, 0x34
    r8 = t172;

    // 0x141ab8088: and rsi, r13
    rsi = t173;

    // 0x141ab80e5: mov r10, rcx
    r10 = v6258;

    // 0x141ab80e8: mov r14, rcx
    r14 = v6258;

    // 0x141ab80f2: mov rcx, r10
    rcx = v6273;

    // 0x141ab80f9: mov rdx, r10
    rdx = v6273;

    // 0x141ab8103: or rsi, r8
    rsi = t174;

    // 0x141ab8117: mov r8, r14
    r8 = v6264;

    // 0x141ab8121: mov rcx, r8
    rcx = v6331;

    // 0x141ab8128: mov r15, r8
    r15 = v6331;

    // 0x141ab8153: mov r8, r14
    r8 = v6264;

    // 0x141ab8164: mov rcx, r8
    rcx = v6409;

    // 0x141ab816b: mov r15, r8
    r15 = v6409;

    // 0x141ab8190: sub r8, rsi
    r8 = t175;

    // 0x141ab81b7: mov r10, r14
    r10 = v6264;

    // 0x141ab81c1: mov rcx, r10
    rcx = v6520;

    // 0x141ab81c8: mov r15, r10
    r15 = v6520;

    // 0x141ab81f6: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3527;

    // 0x141ab81fd: sub rsi, rcx
    rsi = t176;

    // 0x141ab820a: add rax, rsi
    rax = t177;

    // 0x141ab820d: or r11, r15
    r11 = v5989;

    // 0x141ab821e: imul r8, r11
    r8 = t178;

    // 0x141ab8222: add rax, r8
    rax = t179;

    // 0x141ab8229: add rax, rcx
    rax = v6588;

    // 0x141ab823f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4299;

    // 0x141ab8243: lea esi, [rcx + rax]
    rsi = t180;

    // 0x141ab8246: and esi, r9d
    rsi = t181;

    // 0x141ab824d: setb cl
    rcx = t182;

    // 0x141ab8250: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4338;

    // 0x141ab8254: add edx, ecx
    rdx = t183;

    // 0x141ab8256: mov rax, rdx
    rax = v6700;

    // 0x141ab8259: mov rdi, rdx
    rdi = v6700;

    // 0x141ab825c: shl rax, 0x1a
    rax = t184;

    // 0x141ab8260: or rsi, rax
    rsi = t185;

    // 0x141ab826b: sete dl
    rdx = t186;

    // 0x141ab826e: and edx, ecx
    rdx = t187;

    // 0x141ab8270: add edx, dword ptr [rbp - 0x28]
    rdx = t188;

    // 0x141ab8273: shl rdx, 0x34
    rdx = t189;

    // 0x141ab8277: and rsi, r13
    rsi = t190;

    // 0x141ab8284: mov r8, r14
    r8 = v6663;

    // 0x141ab8287: xor r8, rax
    r8 = v6773;

    // 0x141ab828e: mov rcx, r8
    rcx = v6784;

    // 0x141ab8295: mov rdi, r8
    rdi = v6784;

    // 0x141ab829f: or rsi, rdx
    rsi = t191;

    // 0x141ab82b3: mov r8, r14
    r8 = v6663;

    // 0x141ab82b6: xor r8, rax
    r8 = v6831;

    // 0x141ab82bd: mov rcx, r8
    rcx = v6842;

    // 0x141ab82c4: mov rdx, r8
    rdx = v6842;

    // 0x141ab82ef: mov rdi, r14
    rdi = v6663;

    // 0x141ab82f2: xor rdi, rax
    rdi = v6898;

    // 0x141ab82f9: mov rcx, rdi
    rcx = v6909;

    // 0x141ab8300: mov r10, rdi
    r10 = v6909;

    // 0x141ab8307: shr r10, cl
    r10 = v6924;

    // 0x141ab8325: sub r13, rsi
    r13 = t192;

    // 0x141ab832f: sub rsi, rbx
    rsi = t193;

    // 0x141ab834c: mov r8, r14
    r8 = v6663;

    // 0x141ab834f: xor r8, rax
    r8 = v7012;

    // 0x141ab8356: mov rcx, r8
    rcx = v7023;

    // 0x141ab835d: mov r10, r8
    r10 = v7023;

    // 0x141ab83a6: or r9, r14
    r9 = v6663;

    // 0x141ab83c5: or r9, rax
    r9 = v7152;

    // 0x141ab83c8: mov rax, qword ptr [rbp - 0xa8]
    rax = v5530;

    // 0x141ab83e0: or r9, rax
    r9 = v7177;

    // 0x141ab83e3: mov rax, qword ptr [rbp - 0xf0]
    rax = v5561;

    // 0x141ab83fb: or r9, rax
    r9 = v7202;

    // 0x141ab83fe: mov rax, qword ptr [rbp - 0x48]
    rax = v4636;

    // 0x141ab8413: or r9, rax
    r9 = v7227;

    // 0x141ab8416: mov rax, qword ptr [rbp - 0x40]
    rax = v4768;

    // 0x141ab842b: or r9, rax
    r9 = v7252;

    // 0x141ab8445: mov rax, r9
    rax = v7277;

    // 0x141ab8448: xor rax, rdi
    rax = v7284;

    // 0x141ab844f: mov rcx, rax
    rcx = v7295;

    // 0x141ab8456: mov rdx, rax
    rdx = v7295;

    // 0x141ab845d: shr rdx, cl
    rdx = v7310;

    // 0x141ab846d: mov r10, r9
    r10 = v7277;

    // 0x141ab8470: xor r10, r8
    r10 = v7331;

    // 0x141ab8477: mov rcx, r10
    rcx = v7342;

    // 0x141ab847e: mov rax, r10
    rax = v7342;

    // 0x141ab84a9: mov r10, rdi
    r10 = v7410;

    // 0x141ab84bd: mov rdi, r9
    rdi = v7277;

    // 0x141ab84c0: xor rdi, rdx
    rdi = v7425;

    // 0x141ab84c7: mov rcx, rdi
    rcx = v7436;

    // 0x141ab84ce: mov r8, rdi
    r8 = v7436;

    // 0x141ab84f4: mov r11, rdx
    r11 = v7500;

    // 0x141ab8508: mov rdi, r9
    rdi = v7277;

    // 0x141ab850b: xor rdi, rdx
    rdi = v7515;

    // 0x141ab8512: mov rcx, rdi
    rcx = v7526;

    // 0x141ab8519: mov r8, rdi
    r8 = v7526;

    // 0x141ab854c: mov r11, r15
    r11 = v6581;

    // 0x141ab854f: or r11, qword ptr [rbp - 0x30]
    r11 = v3410;

    // 0x141ab8553: or r11, rbx
    r11 = v7607;

    // 0x141ab8556: or r11, r10
    r11 = t194;

    // 0x141ab8559: or r11, rax
    r11 = t195;

    // 0x141ab855c: imul r13, r11
    r13 = t196;

    // 0x141ab8560: add r13, rsi
    r13 = t197;

    // 0x141ab8571: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2794;

    // 0x141ab857c: mov r15, r10
    r15 = v7669;

    // 0x141ab857f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3691;

    // 0x141ab8586: mov rcx, r15
    rcx = v7675;

    // 0x141ab8599: mov rcx, rdi
    rcx = v7673;

    // 0x141ab85a9: mov rbx, rcx
    rbx = v7707;

    // 0x141ab85c0: imul rdx, r11
    rdx = t198;

    // 0x141ab85c4: add r8, rdx
    r8 = t199;

    // 0x141ab85d4: mov rcx, r15
    rcx = v7675;

    // 0x141ab85f7: imul rdx, r11
    rdx = t200;

    // 0x141ab85fb: add rcx, rdx
    rcx = t201;

    // 0x141ab8602: mov rax, rdi
    rax = v7673;

    // 0x141ab8633: mov rsi, r14
    rsi = v6663;

    // 0x141ab8636: xor rsi, rdx
    rsi = v7876;

    // 0x141ab863d: mov rcx, rsi
    rcx = v7887;

    // 0x141ab8644: mov rdi, rsi
    rdi = v7887;

    // 0x141ab865b: mov rbx, r14
    rbx = v6663;

    // 0x141ab865e: xor rbx, r10
    rbx = v7923;

    // 0x141ab8665: mov rcx, rbx
    rcx = v7934;

    // 0x141ab866c: mov rsi, rbx
    rsi = v7934;

    // 0x141ab868e: mov rax, r14
    rax = v6663;

    // 0x141ab8695: xor rax, rdx
    rax = v7985;

    // 0x141ab869c: mov rcx, rax
    rcx = v8007;

    // 0x141ab86a3: mov r10, rax
    r10 = v8007;

    // 0x141ab86d1: mov rax, qword ptr [rbp - 8]
    rax = v2854;

    // 0x141ab86d5: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7639;

    // 0x141ab86ec: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7809;

    // 0x141ab870f: mov rax, rbx
    rax = v8065;

    // 0x141ab8722: xor r14, rax
    r14 = v8164;

    // 0x141ab8729: mov rcx, r14
    rcx = v8173;

    // 0x141ab8730: mov r10, r14
    r10 = v8173;

    // 0x141ab8766: mov r14, qword ptr [rbp - 0x60]
    r14 = v2794;

    // 0x141ab8771: sub rsi, rax
    rsi = v8260;

    // 0x141ab8786: add rdx, rax
    rdx = v8245;

    // 0x141ab8789: lea rax, [rdx + r8]
    rax = v8127;

    // 0x141ab8798: add rdx, rax
    rdx = v8298;

    // 0x141ab87a8: mov rsi, r15
    rsi = v7675;

    // 0x141ab87bb: mov r13, qword ptr [rbp - 0x1b8]
    r13 = v7707;

    // 0x141ab87d2: imul rdi, r11
    rdi = t202;

    // 0x141ab87d6: add rsi, rdi
    rsi = t203;

    // 0x141ab87e6: mov rdi, r15
    rdi = v7675;

    // 0x141ab87f9: imul r10, r11
    r10 = t204;

    // 0x141ab880d: add rdi, r10
    rdi = t205;

    // 0x141ab8830: mov r8, qword ptr [rbp - 8]
    r8 = v2854;

    // 0x141ab885d: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v7072;

    // 0x141ab8871: mov r10, qword ptr [rbp - 0x150]
    r10 = v5971;

    // 0x141ab8878: or r10, qword ptr [rbp - 0x118]
    r10 = v8546;

    // 0x141ab887f: mov rbx, qword ptr [rbp - 0x158]
    rbx = v5931;

    // 0x141ab8886: or r10, rbx
    r10 = v8548;

    // 0x141ab8889: or r10, rcx
    r10 = t206;

    // 0x141ab888c: imul r10, r11
    r10 = t207;

    // 0x141ab88a0: add r11, r10
    r11 = t208;

    // 0x141ab88e6: add rcx, r10
    rcx = v8651;

    // 0x141ab88ed: mov r12, qword ptr [rbp - 0x50]
    r12 = v3045;

    // 0x141ab88f5: sub r12, rax
    r12 = t209;

    // 0x141ab88f8: mov rax, qword ptr [rbp - 0xc0]
    rax = v7500;

    // 0x141ab8905: mov r14, qword ptr [rbp - 0x120]
    r14 = v7585;

    // 0x141ab890f: mov r13, qword ptr [rbp - 0x100]
    r13 = v5958;

    // 0x141ab8923: mov r10, r9
    r10 = v7277;

    // 0x141ab8926: xor r10, rax
    r10 = v8717;

    // 0x141ab892d: mov rcx, r10
    rcx = v8728;

    // 0x141ab8934: mov rbx, r10
    rbx = v8728;

    // 0x141ab8952: mov r14, r9
    r14 = v7277;

    // 0x141ab8955: xor r14, rax
    r14 = v8775;

    // 0x141ab895c: mov rcx, r14
    rcx = v8786;

    // 0x141ab8963: mov r10, r14
    r10 = v8786;

    // 0x141ab898e: mov r14, r9
    r14 = v7277;

    // 0x141ab8991: xor r14, rbx
    r14 = v8842;

    // 0x141ab8998: mov rcx, r14
    rcx = v8853;

    // 0x141ab899f: mov r15, r14
    r15 = v8853;

    // 0x141ab89ca: xor r9, r14
    r9 = v8909;

    // 0x141ab89d1: mov rcx, r9
    rcx = v8918;

    // 0x141ab89d8: mov r15, r9
    r15 = v8918;

    // 0x141ab89fc: mov r15, qword ptr [rbp - 8]
    r15 = v2854;

    // 0x141ab8a0e: mov rax, qword ptr [rbp - 0x10]
    rax = v8076;

    // 0x141ab8a1e: mov rax, qword ptr [rbp - 0xb0]
    rax = v8091;

    // 0x141ab8a30: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8108;

    // 0x141ab8a38: mov rax, qword ptr [rdx + r14]
    rax = v9013;

    // 0x141ab8a53: mov r9, qword ptr [rbp - 0x78]
    r9 = v5655;

    // 0x141ab8a64: mov rsi, r9
    rsi = v9083;

    // 0x141ab8a6e: mov rcx, rsi
    rcx = v9101;

    // 0x141ab8a75: mov rax, rsi
    rax = v9101;

    // 0x141ab8a98: mov rdi, r9
    rdi = v9083;

    // 0x141ab8aa2: mov rcx, rdi
    rcx = v9164;

    // 0x141ab8aa9: mov rsi, rdi
    rsi = v9164;

    // 0x141ab8ac7: mov r8, r9
    r8 = v9083;

    // 0x141ab8ad1: mov rcx, r8
    rcx = v9222;

    // 0x141ab8ad8: mov rdx, r8
    rdx = v9222;

    // 0x141ab8b03: mov r8, r9
    r8 = v9083;

    // 0x141ab8b0d: mov rcx, r8
    rcx = v9289;

    // 0x141ab8b14: mov rdi, r8
    rdi = v9289;

    // 0x141ab8b52: or eax, dword ptr [rbp - 0x30]
    rax = t59;

    // 0x141ab8b55: imul rax, r12
    rax = t210;

    // 0x141ab8b59: add rax, qword ptr [rbp - 0xc8]
    rax = t211;

    // 0x141ab8b6a: mov r9, qword ptr [rbp - 0x198]
    r9 = v3730;

    // 0x141ab8b71: mov rdi, r9
    rdi = v9407;

    // 0x141ab8b74: xor rdi, rsi
    rdi = v9405;

    // 0x141ab8b7b: mov rcx, rdi
    rcx = v9418;

    // 0x141ab8b82: mov rdx, rdi
    rdx = v9418;

    // 0x141ab8b99: mov r8, r9
    r8 = v9407;

    // 0x141ab8b9c: mov r10, r9
    r10 = v9407;

    // 0x141ab8b9f: xor r8, rdi
    r8 = v9454;

    // 0x141ab8ba6: mov rcx, r8
    rcx = v9467;

    // 0x141ab8bad: mov r9, r8
    r9 = v9467;

    // 0x141ab8bcc: mov rdi, r10
    rdi = v9458;

    // 0x141ab8bcf: mov rbx, r10
    rbx = v9458;

    // 0x141ab8bd2: xor rdi, rsi
    rdi = v9511;

    // 0x141ab8bd9: mov rcx, rdi
    rcx = v9524;

    // 0x141ab8be0: mov r10, rdi
    r10 = v9524;

    // 0x141ab8c0b: mov rdi, rbx
    rdi = v9515;

    // 0x141ab8c0e: xor rdi, rsi
    rdi = v9580;

    // 0x141ab8c15: mov rcx, rdi
    rcx = v9591;

    // 0x141ab8c1c: mov r10, rdi
    r10 = v9591;

    // 0x141ab8c3d: mov r12, r15
    r12 = v8981;

    // 0x141ab8c6e: mov r10, rbx
    r10 = v9515;

    // 0x141ab8c71: xor r10, r8
    r10 = v9697;

    // 0x141ab8c78: mov rcx, r10
    rcx = v9708;

    // 0x141ab8c7f: mov rbx, r10
    rbx = v9708;

    // 0x141ab8c89: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8659;

    // 0x141ab8ca8: mov rcx, qword ptr [rax + r14]
    rcx = v9737;

    // 0x141ab8cbe: mov rax, qword ptr [rbp - 0x60]
    rax = v2794;

    // 0x141ab8cd3: sub rdx, rsi
    rdx = v9826;

    // 0x141ab8cda: add rdx, rsi
    rdx = v9802;

    // 0x141ab8cdd: mov r9, rdx
    r9 = v9840;

    // 0x141ab8ce0: mov r13, rdx
    r13 = v9840;

    // 0x141ab8cea: mov rsi, rcx
    rsi = v9778;

    // 0x141ab8cf8: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3782;

    // 0x141ab8d09: mov rdi, rsi
    rdi = v9871;

    // 0x141ab8d0c: mov r15, rsi
    r15 = v9871;

    // 0x141ab8d24: mov r8, rax
    r8 = v9886;

    // 0x141ab8d5a: mov rdi, r15
    rdi = v9915;

    // 0x141ab8d61: mov r11, rax
    r11 = v9886;

    // 0x141ab8dc4: mov r8, rdx
    r8 = v10189;

    // 0x141ab8dce: mov rcx, r8
    rcx = v10207;

    // 0x141ab8dd5: mov rax, r8
    rax = v10207;

    // 0x141ab8ddc: shr rax, cl
    rax = v10222;

    // 0x141ab8de9: mov r11, rdx
    r11 = v10189;

    // 0x141ab8df3: mov rcx, r11
    rcx = v10247;

    // 0x141ab8dfa: mov rdi, r11
    rdi = v10247;

    // 0x141ab8e1c: mov rsi, rax
    rsi = v10298;

    // 0x141ab8e1f: sub rsi, r13
    rsi = v10316;

    // 0x141ab8e2c: mov r10, rdx
    r10 = v10189;

    // 0x141ab8e36: mov rcx, r10
    rcx = v10337;

    // 0x141ab8e3d: mov r11, r10
    r11 = v10337;

    // 0x141ab8e44: shr r11, cl
    r11 = v10352;

    // 0x141ab8e54: mov rbx, rax
    rbx = v10368;

    // 0x141ab8e7e: mov r10, rdx
    r10 = v10189;

    // 0x141ab8e88: mov rcx, r10
    rcx = v10426;

    // 0x141ab8e8f: mov r11, r10
    r11 = v10426;

    // 0x141ab8ec9: mov rcx, rdx
    rcx = v10503;

    // 0x141ab8ed0: mov r10, rdx
    r10 = v10503;

    // 0x141ab8eff: mov r15, qword ptr [rbp - 0x128]
    r15 = v7112;

    // 0x141ab8f19: mov r14, qword ptr [rbp - 0xd8]
    r14 = v7139;

    // 0x141ab8f39: mov r10, rax
    r10 = v10626;

    // 0x141ab8f3c: xor r10, rdx
    r10 = v10633;

    // 0x141ab8f43: mov rcx, r10
    rcx = v10644;

    // 0x141ab8f4a: mov r8, r10
    r8 = v10644;

    // 0x141ab8f72: mov r10, rax
    r10 = v10626;

    // 0x141ab8f75: xor r10, rsi
    r10 = v10700;

    // 0x141ab8f7c: mov rcx, r10
    rcx = v10711;

    // 0x141ab8f83: mov rdx, r10
    rdx = v10711;

    // 0x141ab8fa1: mov r10, rax
    r10 = v10626;

    // 0x141ab8fa4: xor r10, rsi
    r10 = v10758;

    // 0x141ab8fab: mov rcx, r10
    rcx = v10769;

    // 0x141ab8fb2: mov r11, r10
    r11 = v10769;

    // 0x141ab8fe0: mov r11, qword ptr [rbp - 8]
    r11 = v2854;

    // 0x141ab8ff1: mov r12, rbx
    r12 = v10376;

    // 0x141ab8ff8: or rsi, rcx
    rsi = v10800;

    // 0x141ab9008: mov r8, rax
    r8 = v10626;

    // 0x141ab900b: xor r8, rsi
    r8 = v10878;

    // 0x141ab9012: mov rcx, r8
    rcx = v10889;

    // 0x141ab9019: mov r10, r8
    r10 = v10889;

    // 0x141ab9043: mov rdi, rsi
    rdi = v10960;

    // 0x141ab9050: mov r8, rax
    r8 = v10626;

    // 0x141ab9053: xor r8, rsi
    r8 = v10964;

    // 0x141ab905a: mov rcx, r8
    rcx = v10975;

    // 0x141ab9061: mov r10, r8
    r10 = v10975;

    // 0x141ab9085: mov rcx, r9
    rcx = v9863;

    // 0x141ab9088: sub rcx, r12
    rcx = v11053;

    // 0x141ab909f: add rdx, rcx
    rdx = v11076;

    // 0x141ab90a2: mov r13, rdx
    r13 = v11084;

    // 0x141ab90a5: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5530;

    // 0x141ab90b0: add rsi, qword ptr [rbp - 0x58]
    rsi = v6663;

    // 0x141ab90c1: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5561;

    // 0x141ab90cc: or rsi, rcx
    rsi = v11122;

    // 0x141ab90dc: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4636;

    // 0x141ab90e4: or rsi, rcx
    rsi = v11147;

    // 0x141ab90f4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4768;

    // 0x141ab90fc: or rsi, rcx
    rsi = v11172;

    // 0x141ab910c: mov rcx, r15
    rcx = v10578;

    // 0x141ab9113: or rsi, rcx
    rsi = v11197;

    // 0x141ab9123: mov rcx, r14
    rcx = v10606;

    // 0x141ab912a: or rsi, rcx
    rsi = v11222;

    // 0x141ab9144: mov r10, rsi
    r10 = v11238;

    // 0x141ab9147: xor r10, r8
    r10 = v11245;

    // 0x141ab914e: mov rcx, r10
    rcx = v11256;

    // 0x141ab9155: mov rdx, r10
    rdx = v11256;

    // 0x141ab9169: mov rbx, rsi
    rbx = v11238;

    // 0x141ab916c: xor rbx, r11
    rbx = v11285;

    // 0x141ab9173: mov rcx, rbx
    rcx = v11296;

    // 0x141ab917a: mov r14, rbx
    r14 = v11296;

    // 0x141ab91ac: mov r11, rsi
    r11 = v11238;

    // 0x141ab91af: xor r11, r10
    r11 = v11363;

    // 0x141ab91b6: mov rcx, r11
    rcx = v11374;

    // 0x141ab91bd: mov rbx, r11
    rbx = v11374;

    // 0x141ab91de: mov r14, r13
    r14 = v11092;

    // 0x141ab91fc: mov r10, rsi
    r10 = v11238;

    // 0x141ab91ff: xor r10, r8
    r10 = v11456;

    // 0x141ab9206: mov rcx, r10
    rcx = v11467;

    // 0x141ab920d: mov r11, r10
    r11 = v11467;

    // 0x141ab921e: mov r15, qword ptr [rbp - 8]
    r15 = v2854;

    // 0x141ab9245: mov r11, rsi
    r11 = v11238;

    // 0x141ab9248: xor r11, r10
    r11 = v11542;

    // 0x141ab924f: mov rcx, r11
    rcx = v11553;

    // 0x141ab9256: mov r8, r11
    r8 = v11553;

    // 0x141ab927d: mov r11, rsi
    r11 = v11238;

    // 0x141ab9280: xor r11, r10
    r11 = v11620;

    // 0x141ab9287: mov rcx, r11
    rcx = v11631;

    // 0x141ab928e: mov rdx, r11
    rdx = v11631;

    // 0x141ab92b6: mov r10, rsi
    r10 = v11238;

    // 0x141ab92b9: xor r10, r8
    r10 = v11681;

    // 0x141ab92c0: mov rcx, r10
    rcx = v11692;

    // 0x141ab92c7: mov r11, r10
    r11 = v11692;

    // 0x141ab92e3: sub r9, rcx
    r9 = v9863;

    // 0x141ab92e6: add r13, r9
    r13 = v11662;

    // 0x141ab9313: mov r11, rsi
    r11 = v11238;

    // 0x141ab9316: xor r11, r10
    r11 = v11801;

    // 0x141ab931d: mov rcx, r11
    rcx = v11812;

    // 0x141ab9324: mov r12, r11
    r12 = v11812;

    // 0x141ab9363: mov r11, rsi
    r11 = v11238;

    // 0x141ab9366: xor r11, r10
    r11 = v11897;

    // 0x141ab936d: mov rcx, r11
    rcx = v11908;

    // 0x141ab9374: mov r12, r11
    r12 = v11908;

    // 0x141ab937b: shr r12, cl
    r12 = v11923;

    // 0x141ab9388: mov rbx, r15
    rbx = v11507;

    // 0x141ab93b9: xor rsi, r11
    rsi = v12003;

    // 0x141ab93c0: mov rcx, rsi
    rcx = v12012;

    // 0x141ab93c7: mov r10, rsi
    r10 = v12012;

    // 0x141ab93d7: mov r15, rdi
    r15 = v12043;

    // 0x141ab93eb: add r10, r9
    r10 = v12074;

    // 0x141ab93ee: sub r10, r13
    r10 = v12089;

    // 0x141ab93fb: mov r12, rax
    r12 = v12081;

    // 0x141ab9405: mov rcx, r12
    rcx = v12116;

    // 0x141ab940c: mov r11, r12
    r11 = v12116;

    // 0x141ab9434: mov r12, rax
    r12 = v12081;

    // 0x141ab943e: mov rcx, r12
    rcx = v12177;

    // 0x141ab9445: mov r8, r12
    r8 = v12177;

    // 0x141ab944c: shr r8, cl
    r8 = v12192;

    // 0x141ab9470: mov rdi, rax
    rdi = v12081;

    // 0x141ab947a: mov rcx, rdi
    rcx = v12244;

    // 0x141ab9481: mov r12, rdi
    r12 = v12244;

    // 0x141ab94b7: mov r11, rax
    r11 = v12081;

    // 0x141ab94c1: mov rcx, r11
    rcx = v12324;

    // 0x141ab94c8: mov r12, r11
    r12 = v12324;

    // 0x141ab94f1: mov rsi, rdx
    rsi = v12395;

    // 0x141ab9505: mov rcx, rax
    rcx = v12408;

    // 0x141ab950c: mov rdx, rax
    rdx = v12408;

    // 0x141ab9531: add r9, rdx
    r9 = v12468;

    // 0x141ab9534: sub r9, r13
    r9 = v12486;

    // 0x141ab9537: sub r9, r14
    r9 = v12494;

    // 0x141ab9547: mov r15, qword ptr [rbp - 0x30]
    r15 = v3410;

    // 0x141ab9558: mov r8, qword ptr [rbp - 0x50]
    r8 = v3045;

    // 0x141ab955c: xor r8, rax
    r8 = t212;

    // 0x141ab955f: imul r8, rax
    r8 = t213;

    // 0x141ab9563: mov rcx, r8
    rcx = v12540;

    // 0x141ab9566: shr rcx, 0x3c
    rcx = t214;

    // 0x141ab956a: mov rdx, r8
    rdx = v12540;

    // 0x141ab956d: shr rdx, 0x20
    rdx = t215;

    // 0x141ab9571: shr rdx, cl
    rdx = t216;

    // 0x141ab9574: xor rdx, r8
    rdx = t217;

    // 0x141ab9577: imul rdx, rax
    rdx = t218;

    // 0x141ab957b: xor rdx, qword ptr [rbp - 0x70]
    rdx = t219;

    // 0x141ab9586: mov r8, rdx
    r8 = v12580;

    // 0x141ab9589: sub r8, qword ptr [rbp - 0x38]
    r8 = v12598;

    // 0x141ab958d: sub r8, qword ptr [rbp - 0x118]
    r8 = v12600;

    // 0x141ab9598: sub r8, r13
    r8 = v12608;

    // 0x141ab959b: mov rcx, r8
    rcx = v12620;

    // 0x141ab959e: sub rcx, r14
    rcx = v12628;

    // 0x141ab95a1: sub rcx, rdi
    rcx = v12630;

    // 0x141ab95ae: add rdx, rcx
    rdx = t220;

    // 0x141ab95bb: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v9013;

    // 0x141ab95c2: mov r12, rsi
    r12 = v12658;

    // 0x141ab95c5: xor r12, rbx
    r12 = v12656;

    // 0x141ab95cc: mov rcx, r12
    rcx = v12669;

    // 0x141ab95d3: mov r11, r12
    r11 = v12669;

    // 0x141ab95e7: mov r10, rsi
    r10 = v12658;

    // 0x141ab95ea: xor r10, r9
    r10 = v12698;

    // 0x141ab95f1: mov rcx, r10
    rcx = v12709;

    // 0x141ab95f8: mov rax, r10
    rax = v12709;

    // 0x141ab962a: mov r11, rsi
    r11 = v12658;

    // 0x141ab962d: xor r11, r10
    r11 = v12776;

    // 0x141ab9634: mov rcx, r11
    rcx = v12787;

    // 0x141ab963b: mov rbx, r11
    rbx = v12787;

    // 0x141ab9669: xor rsi, r9
    rsi = v12850;

    // 0x141ab9670: mov rcx, rsi
    rcx = v12859;

    // 0x141ab9677: mov r10, rsi
    r10 = v12859;

    // 0x141ab96ba: mov rsi, rax
    rsi = v12955;

    // 0x141ab96c1: mov r10, qword ptr [rbp - 0x60]
    r10 = v2794;

    // 0x141ab96d1: mov rax, qword ptr [rbp - 0xa0]
    rax = v10298;

    // 0x141ab96e2: add r8, rax
    r8 = t221;

    // 0x141ab96e5: sub r8, r14
    r8 = v13011;

    // 0x141ab96e8: sub r8, rdi
    r8 = v13019;

    // 0x141ab96eb: sub r8, rdx
    r8 = v13027;

    // 0x141ab96f8: add rax, r8
    rax = t222;

    // 0x141ab96fb: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9840;

    // 0x141ab96ff: add rcx, qword ptr [rbp - 0x1b0]
    rcx = v3652;

    // 0x141ab9706: add rcx, qword ptr [rbp - 0xb0]
    rcx = v13055;

    // 0x141ab970d: add rcx, qword ptr [rbp - 0xb8]
    rcx = v13063;

    // 0x141ab9714: add rcx, r13
    rcx = v13071;

    // 0x141ab9717: add rcx, r14
    rcx = v13079;

    // 0x141ab971a: add rcx, rdi
    rcx = v13087;

    // 0x141ab971d: add rcx, rdx
    rcx = v13095;

    // 0x141ab9724: add rcx, rax
    rcx = v13103;

    // 0x141ab9752: mov r9, r10
    r9 = v12975;

    // 0x141ab9762: imul rdx, qword ptr [rbp - 0x188]
    rdx = t223;

    // 0x141ab976a: xor rdx, rcx
    rdx = t224;

    // 0x141ab977e: imul rax, rdx
    rax = t225;

    // 0x141ab9793: imul r14, rdx
    r14 = t226;

    // 0x141ab9797: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9808;

    // 0x141ab979b: or rcx, qword ptr [rbp - 0x28]
    rcx = v9784;

    // 0x141ab97a6: mov rax, qword ptr [rbp - 0x80]
    rax = v3665;

    // 0x141ab97aa: lea rdx, [r14 + rax]
    rdx = t227;

    // 0x141ab97bf: lea r12, [rdx + r11]
    r12 = t228;

    // 0x141ab97d1: imul rax, rcx
    rax = t229;

    // 0x141ab97d5: mov r15, r14
    r15 = v13215;

    // 0x141ab97d8: sub r15, r12
    r15 = v13268;

    // 0x141ab97db: add rax, r15
    rax = t230;

    // 0x141ab97e2: lea rcx, [rax + r11]
    rcx = t231;

    // 0x141ab97f8: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v6101;

    // 0x141ab9865: mov rbx, qword ptr [rbp - 0x140]
    rbx = v6264;

    // 0x141ab986c: mov rdi, rbx
    rdi = v13461;

    // 0x141ab9876: mov rcx, rdi
    rcx = v13472;

    // 0x141ab987d: mov rdx, rdi
    rdx = v13472;

    // 0x141ab9887: add r9, r8
    r9 = v13445;

    // 0x141ab989b: mov rcx, rbx
    rcx = v13518;

    // 0x141ab98a2: mov r10, rbx
    r10 = v13518;

    // 0x141ab98f1: mov rax, rsi
    rax = v13323;

    // 0x141ab997e: mov r13, qword ptr [rbp - 0xe0]
    r13 = v13389;

    // 0x141ab9993: sub r11, qword ptr [rbp - 0x70]
    r11 = v13254;

    // 0x141ab9997: add r15, r11
    r15 = t232;

    // 0x141ab999a: add r13, r15
    r13 = t233;

    // 0x141ab99a2: add r9, r15
    r9 = t234;

    // 0x141ab99a5: sub r9, r13
    r9 = v13868;

    // 0x141ab99ad: add r14, r11
    r14 = t235;

    // 0x141ab99b0: sub r14, r12
    r14 = v13888;

    // 0x141ab99b3: add r14, qword ptr [rbp - 0x100]
    r14 = v13896;

    // 0x141ab99ba: sub r14, r13
    r14 = v13904;

    // 0x141ab99bd: sub r14, r9
    r14 = v13912;

    // 0x141ab9a21: sub r15, r13
    r15 = v13848;

    // 0x141ab9a24: sub r15, r9
    r15 = v14087;

    // 0x141ab9a27: sub r15, r14
    r15 = v14095;

    // 0x141ab9a2a: add r15, rcx
    r15 = t236;

    // 0x141ab9a2d: mov rax, qword ptr [rbp - 0xb0]
    rax = v13241;

    // 0x141ab9a34: add rax, r11
    rax = t237;

    // 0x141ab9a37: add r11, qword ptr [rbp - 0x80]
    r11 = t238;

    // 0x141ab9a3b: sub rax, r12
    rax = v14121;

    // 0x141ab9a3e: add r12, qword ptr [rbp - 0xb8]
    r12 = v13198;

    // 0x141ab9a45: add r12, qword ptr [rbp - 0x70]
    r12 = v14145;

    // 0x141ab9a49: sub rax, r13
    rax = v14137;

    // 0x141ab9a4c: sub r11, r13
    r11 = v14129;

    // 0x141ab9a4f: add r12, r13
    r12 = v14153;

    // 0x141ab9a52: sub rax, r9
    rax = v14161;

    // 0x141ab9a55: sub r11, r9
    r11 = v14169;

    // 0x141ab9a58: add r12, r9
    r12 = v14177;

    // 0x141ab9a5b: sub rax, r14
    rax = v14185;

    // 0x141ab9a5e: sub r11, r14
    r11 = v14193;

    // 0x141ab9a61: add r12, r14
    r12 = v14201;

    // 0x141ab9a64: mov rsi, qword ptr [rbp - 0x18]
    rsi = v12439;

    // 0x141ab9a6c: sub rax, r15
    rax = v14209;

    // 0x141ab9a6f: sub r11, r15
    r11 = v14217;

    // 0x141ab9a72: add r12, r15
    r12 = v14225;

    // 0x141ab9a75: mov r15, qword ptr [rbp - 0x30]
    r15 = v12522;

    // 0x141ab9a7d: sub r11, rax
    r11 = v14247;

    // 0x141ab9a80: add r12, rax
    r12 = v14255;

    // 0x141ab9a8d: add rax, r12
    rax = t239;

    // 0x141ab9a90: mov r14, qword ptr [rbp - 8]
    r14 = v12955;

    // 0x141ab9a98: add rax, r11
    rax = v14287;

    // 0x141ab9aa2: mov rax, qword ptr [rbp - 0x20]
    rax = v10845;

    // 0x141ab9aa6: or rax, qword ptr [rbp - 0x10]
    rax = v11006;

    // 0x141ab9aae: mov r10, qword ptr [rbp - 0xc0]
    r10 = v13221;

    // 0x141ab9ab5: or r10, rax
    r10 = v14322;

    // 0x141ab9ab8: mov rbx, qword ptr [rbp - 0x160]
    rbx = v3678;

    // 0x141ab9acd: mov r12, r10
    r12 = v14351;

    // 0x141ab9ad8: imul rdx, rbx
    rdx = t240;

    // 0x141ab9aee: imul rax, rbx
    rax = t241;

    // 0x141ab9af2: add rax, r10
    rax = v14377;

    // 0x141ab9af5: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3437;

    // 0x141ab9afc: add r11, rax
    r11 = t242;

    // 0x141ab9b04: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3045;

    // 0x141ab9b08: lea r8d, [rcx + 0x14]
    r8 = t243;

    // 0x141ab9b11: and r8d, ecx
    r8 = t244;

    // 0x141ab9b1a: mov rcx, r8
    rcx = v14411;

    // 0x141ab9b1d: setb dil
    rdi = t245;

    // 0x141ab9b21: mov r8, qword ptr [rbp - 0x88]
    r8 = v2893;

    // 0x141ab9b28: add r8d, edi
    r8 = t246;

    // 0x141ab9b2b: mov r9, r8
    r9 = v14440;

    // 0x141ab9b2e: shl r9, 0x1a
    r9 = t247;

    // 0x141ab9b32: or rcx, r9
    rcx = t248;

    // 0x141ab9b3f: sete r9b
    r9 = t249;

    // 0x141ab9b43: and r9d, edi
    r9 = t250;

    // 0x141ab9b46: add r9d, dword ptr [rbp - 0x108]
    r9 = t251;

    // 0x141ab9b4d: shl r9, 0x34
    r9 = t252;

    // 0x141ab9b5b: and rcx, rdi
    rcx = t253;

    // 0x141ab9b5e: or rcx, r9
    rcx = t254;

    // 0x141ab9b68: imul rbx, r13
    rbx = t255;

    // 0x141ab9b6c: sub r10, r11
    r10 = v14359;

    // 0x141ab9b6f: add r10, rbx
    r10 = v14531;

    // 0x141ab9b72: add r12, rdx
    r12 = v14365;

    // 0x141ab9b75: add rax, rcx
    rax = t256;

    // 0x141ab9b78: sub rax, r11
    rax = v14559;

    // 0x141ab9b7b: add r12, r11
    r12 = v14551;

    // 0x141ab9b7e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12043;

    // 0x141ab9b86: sub r10, rax
    r10 = v14543;

    // 0x141ab9b89: add r12, rax
    r12 = v14575;

    // 0x141ab9b8c: mov rdx, r14
    rdx = v14295;

    // 0x141ab9b8f: mov rdi, r14
    rdi = v14295;

    // 0x141ab9b92: or rdx, r15
    rdx = v14263;

    // 0x141ab9b95: mov rax, rdx
    rax = v14609;

    // 0x141ab9b98: mov r13, rdx
    r13 = v14609;

    // 0x141ab9b9b: or rax, rsi
    rax = v14233;

    // 0x141ab9ba6: add r12, r10
    r12 = v14597;

    // 0x141ab9bb0: mov rax, qword ptr [rbp - 0x1c0]
    rax = v3376;

    // 0x141ab9bb7: or rax, qword ptr [rbp - 0x1c8]
    rax = t257;

    // 0x141ab9bbe: setne al
    rax = t258;

    // 0x141ab9bc1: mov rdx, qword ptr [rbp - 0x178]
    rdx = v2824;

    // 0x141ab9bcf: or dl, al
    rdx = t259;

    // 0x141ab9bd1: mov r14, rcx
    r14 = v14583;

    // 0x141ab9bd4: mov r15, qword ptr [rbp - 0x40]
    r15 = v11584;

    // 0x141ab9bd8: or rcx, r15
    rcx = v14699;

    // 0x141ab9be2: mov rax, rsi
    rax = v14233;

    // 0x141ab9be5: mov r12, qword ptr [rbp - 0x10]
    r12 = v11006;

    // 0x141ab9be9: or rax, r12
    rax = v14721;

    // 0x141ab9bec: or rax, rcx
    rax = v14701;

    // 0x141ab9bef: mov r11, qword ptr [rbp - 0x20]
    r11 = v10845;

    // 0x141ab9bf8: movzx edx, dl
    rdx = t260;

    // 0x141ab9c09: mov rdi, qword ptr [rbp - 0x170]
    rdi = v3420;

    // 0x141ab9c18: add rcx, rdi
    rcx = v14768;

    // 0x141ab9c30: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3045;

    // 0x141ab9c34: imul rsi, rcx
    rsi = t261;

    // 0x141ab9c38: mov r10, qword ptr [rbp - 0x28]
    r10 = v9784;

    // 0x141ab9c3c: mov rdi, r10
    rdi = v14807;

    // 0x141ab9c4d: mov r9, rdi
    r9 = v14811;

    // 0x141ab9c54: add r9, rsi
    r9 = v14803;

    // 0x141ab9c5f: imul rbx, rcx
    rbx = t262;

    // 0x141ab9c63: add rbx, rdi
    rbx = v14837;

    // 0x141ab9c66: add rbx, qword ptr [rbp - 0x130]
    rbx = t263;

    // 0x141ab9c6d: mov rsi, rcx
    rsi = v14801;

    // 0x141ab9c70: imul rsi, r8
    rsi = t264;

    // 0x141ab9c74: add rsi, rdi
    rsi = v14859;

    // 0x141ab9c77: mov rdi, r11
    rdi = v14737;

    // 0x141ab9c7a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9808;

    // 0x141ab9c7e: or rdi, rcx
    rdi = v14873;

    // 0x141ab9c85: sub rsi, rdi
    rsi = v14863;

    // 0x141ab9c8c: add r9, rdi
    r9 = v14823;

    // 0x141ab9c8f: sub rbx, rdi
    rbx = v14849;

    // 0x141ab9c92: add r9, rsi
    r9 = v14898;

    // 0x141ab9c95: sub rbx, rsi
    rbx = v14906;

    // 0x141ab9ca3: add rbx, r9
    rbx = v14914;

    // 0x141ab9cc1: mov r9, r10
    r9 = v14807;

    // 0x141ab9cc8: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3717;

    // 0x141ab9ccf: sub rdx, rsi
    rdx = v14978;

    // 0x141ab9cdc: add rdx, rax
    rdx = t265;

    // 0x141ab9cdf: mov rdi, qword ptr [rbp - 0x80]
    rdi = v14322;

    // 0x141ab9ce3: or rdi, rcx
    rdi = v14873;

    // 0x141ab9cea: mov r8, qword ptr [rbp - 0x188]
    r8 = v3810;

    // 0x141ab9cf1: sub r8, rdi
    r8 = v15011;

    // 0x141ab9cf4: sub r8, rsi
    r8 = v15013;

    // 0x141ab9cf7: add r8, rax
    r8 = t266;

    // 0x141ab9cfe: mov r13, r15
    r13 = v14699;

    // 0x141ab9d01: mov rax, qword ptr [rbp - 0x70]
    rax = v14620;

    // 0x141ab9d05: or rax, r14
    rax = v14697;

    // 0x141ab9d08: sub rdx, r8
    rdx = v14990;

    // 0x141ab9d0b: sub rdx, rdi
    rdx = v15052;

    // 0x141ab9d12: add rdi, rsi
    rdi = v14974;

    // 0x141ab9d15: add rdi, r8
    rdi = v15037;

    // 0x141ab9d22: add rax, rdi
    rax = v15088;

    // 0x141ab9d25: add rax, rdx
    rax = v15090;

    // 0x141ab9d3d: mov r15, qword ptr [rbp - 0x58]
    r15 = v6663;

    // 0x141ab9d45: mov r10, r15
    r10 = v15121;

    // 0x141ab9d56: mov rax, r10
    rax = v15129;

    // 0x141ab9d5d: add rax, r8
    rax = v15123;

    // 0x141ab9d76: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3730;

    // 0x141ab9d85: add rdi, r10
    rdi = v15149;

    // 0x141ab9d88: mov r11, rdi
    r11 = v15169;

    // 0x141ab9d8f: sub r10, r11
    r10 = v15149;

    // 0x141ab9d92: add r9, r10
    r9 = v15183;

    // 0x141ab9d95: add r8, r9
    r8 = v15191;

    // 0x141ab9d98: add r9, qword ptr [rbp - 0x100]
    r9 = v9039;

    // 0x141ab9dad: add r14, r10
    r14 = v15183;

    // 0x141ab9db4: add rsi, r10
    rsi = v15183;

    // 0x141ab9db7: add rax, r11
    rax = v15179;

    // 0x141ab9dba: mov r15, qword ptr [rbp - 0x20]
    r15 = v10845;

    // 0x141ab9dbe: mov r10, r15
    r10 = v15249;

    // 0x141ab9dc5: sub r14, r10
    r14 = v15221;

    // 0x141ab9dd0: add rax, r12
    rax = v15269;

    // 0x141ab9dd3: sub r8, r12
    r8 = v15199;

    // 0x141ab9dd6: sub r9, r10
    r9 = v15207;

    // 0x141ab9dd9: sub rsi, r10
    rsi = v15233;

    // 0x141ab9ddc: add r10, r11
    r10 = v15179;

    // 0x141ab9ddf: sub rdi, r10
    rdi = v15169;

    // 0x141ab9de2: sub r9, r14
    r9 = v15287;

    // 0x141ab9de5: sub rsi, r14
    rsi = v15295;

    // 0x141ab9de8: sub rdi, r14
    rdi = v15311;

    // 0x141ab9def: add rax, r9
    rax = v15343;

    // 0x141ab9df2: sub rsi, r9
    rsi = v15327;

    // 0x141ab9df5: sub r8, r9
    r8 = v15279;

    // 0x141ab9df8: sub rdi, r9
    rdi = v15335;

    // 0x141ab9e00: add rax, rsi
    rax = v15379;

    // 0x141ab9e03: sub r8, rsi
    r8 = v15363;

    // 0x141ab9e06: sub rdi, rsi
    rdi = v15371;

    // 0x141ab9e09: mov rsi, r8
    rsi = v15391;

    // 0x141ab9e0c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v12439;

    // 0x141ab9e14: add rax, rsi
    rax = v15411;

    // 0x141ab9e17: sub rdi, rsi
    rdi = v15399;

    // 0x141ab9e1a: sub r8, rsi
    r8 = v15391;

    // 0x141ab9e22: add rax, rdi
    rax = v15439;

    // 0x141ab9e25: sub r8, rdi
    r8 = v15431;

    // 0x141ab9e2d: add r8, rax
    r8 = v15443;

    // 0x141ab9e30: mov rax, qword ptr [rbp - 0x120]
    rax = v11988;

    // 0x141ab9e3e: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v11875;

    // 0x141ab9e48: mov rax, qword ptr [rbp - 0x1d0]
    rax = v3743;

    // 0x141ab9e4f: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v14513;

    // 0x141ab9e56: sub rax, rdx
    rax = t267;

    // 0x141ab9e59: or rsi, rcx
    rsi = v15482;

    // 0x141ab9e5c: or rsi, qword ptr [rbp - 0xf8]
    rsi = v15501;

    // 0x141ab9e63: imul rsi, rax
    rsi = v15493;

    // 0x141ab9e67: add rsi, rdx
    rsi = t268;

    // 0x141ab9e71: mov r14, r15
    r14 = v15249;

    // 0x141ab9e74: mov r13, qword ptr [rbp - 0x1a8]
    r13 = v3756;

    // 0x141ab9e8d: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3041;

    // 0x141ab9e94: imul rax, rdi
    rax = t269;

    // 0x141ab9eb0: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6663;

    // 0x141ab9eb4: mov r12, rdx
    r12 = v15564;

    // 0x141ab9eb7: xor r12, r11
    r12 = v15562;

    // 0x141ab9ebe: mov rcx, r12
    rcx = v15575;

    // 0x141ab9ec5: mov r10, r12
    r10 = v15575;

    // 0x141ab9ecf: mov r15, rsi
    r15 = v15558;

    // 0x141ab9ed2: sub r15, r13
    r15 = t270;

    // 0x141ab9ed5: add r15, rax
    r15 = t271;

    // 0x141ab9ee9: xor rdx, rax
    rdx = v15633;

    // 0x141ab9ef0: mov rcx, rdx
    rcx = v15642;

    // 0x141ab9ef7: mov r11, rdx
    r11 = v15642;

    // 0x141ab9f25: mov rax, qword ptr [rbp - 0x50]
    rax = v3045;

    // 0x141ab9f29: add eax, edx
    rax = t272;

    // 0x141ab9f2b: mov rcx, r14
    rcx = v15542;

    // 0x141ab9f37: sub rsi, r15
    rsi = v15558;

    // 0x141ab9f3a: mov r10, rsi
    r10 = v15729;

    // 0x141ab9f3d: sub r10, r13
    r10 = t270;

    // 0x141ab9f44: add rdi, r10
    rdi = t273;

    // 0x141ab9f5f: and eax, r12d
    rax = t274;

    // 0x141ab9f62: mov r11, rdx
    r11 = v15700;

    // 0x141ab9f7b: seta r12b
    r12 = t275;

    // 0x141ab9f7f: mov r14, qword ptr [rbp - 0x88]
    r14 = v2893;

    // 0x141ab9f86: add r14d, r12d
    r14 = t276;

    // 0x141ab9f89: add r11d, r14d
    r11 = t277;

    // 0x141ab9f8c: and r13d, r11d
    r13 = t278;

    // 0x141ab9f8f: shl r11, 0x1a
    r11 = t279;

    // 0x141ab9f93: or rax, r11
    rax = t280;

    // 0x141ab9f9a: add edx, dword ptr [rbp - 0x108]
    rdx = t281;

    // 0x141ab9fb0: mov rdi, qword ptr [rbp - 0x38]
    rdi = v13115;

    // 0x141ab9fc0: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v2673;

    // 0x141ab9fca: mov r13, qword ptr [rbp - 0xe8]
    r13 = v14301;

    // 0x141ab9fd5: mov r10, qword ptr [rbp - 0x160]
    r10 = v14642;

    // 0x141ab9fe0: mov r10, qword ptr [rbp - 0x170]
    r10 = v14778;

    // 0x141ab9ff2: mov r10, qword ptr [rbp - 0x168]
    r10 = v15098;

    // 0x141aba007: mov r8, qword ptr [rbp - 0xa8]
    r8 = v15519;

    // 0x141aba015: mov r10, rdi
    r10 = v15927;

    // 0x141aba018: seta r11b
    r11 = t282;

    // 0x141aba025: sete dil
    rdi = t283;

    // 0x141aba029: and edi, r12d
    rdi = t284;

    // 0x141aba02c: or edi, r11d
    rdi = t285;

    // 0x141aba02f: add edi, edx
    rdi = t286;

    // 0x141aba03b: and rax, rdx
    rax = t287;

    // 0x141aba03e: shl rdi, 0x34
    rdi = t288;

    // 0x141aba042: add rax, rdi
    rax = t289;

    // 0x141aba045: add rax, qword ptr [rbp - 0x58]
    rax = t290;

    // 0x141aba049: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v3756;

    // 0x141aba050: imul r9, rdx
    r9 = t291;

    // 0x141aba054: add rcx, rdx
    rcx = v16104;

    // 0x141aba057: add rcx, r15
    rcx = v16110;

    // 0x141aba05a: mov rdx, qword ptr [rbp - 0x180]
    rdx = v15766;

    // 0x141aba061: sub rax, rdx
    rax = v16096;

    // 0x141aba064: sub rsi, rdx
    rsi = v15729;

    // 0x141aba067: add rcx, rdx
    rcx = v16118;

    // 0x141aba06a: mov r13, qword ptr [rbp - 0x48]
    r13 = v12043;

    // 0x141aba072: sub rsi, rax
    rsi = v16136;

    // 0x141aba075: add rcx, rax
    rcx = v16144;

    // 0x141aba078: add r9, rsi
    r9 = v16106;

    // 0x141aba07b: mov rax, r9
    rax = v16174;

    // 0x141aba083: sub rsi, rax
    rsi = v16158;

    // 0x141aba086: sub r9, rax
    r9 = v16174;

    // 0x141aba089: add rcx, rax
    rcx = v16166;

    // 0x141aba091: sub r9, rsi
    r9 = v16196;

    // 0x141aba094: add rcx, rsi
    rcx = v16204;

    // 0x141aba09c: add rcx, r9
    rcx = v16224;

    // 0x141aba0b0: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2794;

    // 0x141aba0b7: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v3769;

    // 0x141aba0f6: mov r8, qword ptr [rbp - 0x110]
    r8 = v3704;

    // 0x141aba115: mov r14, qword ptr [rbp - 0x28]
    r14 = v9784;

    // 0x141aba121: sub rdi, rsi
    rdi = v16339;

    // 0x141aba124: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3782;

    // 0x141aba12b: lea r9, [rdi + rcx]
    r9 = v16343;

    // 0x141aba13d: mov r12, qword ptr [rbp - 0x78]
    r12 = v9808;

    // 0x141aba153: sub r8, r15
    r8 = v16369;

    // 0x141aba172: add r14, r11
    r14 = v16389;

    // 0x141aba180: or r12, qword ptr [rbp - 0x10]
    r12 = v11006;

    // 0x141aba184: or r12, qword ptr [rbp - 0x40]
    r12 = v11584;

    // 0x141aba188: or r12, r13
    r12 = v16152;

    // 0x141aba18b: mov r14, qword ptr [rbp - 0x18]
    r14 = v12439;

    // 0x141aba18f: or r12, r14
    r12 = v16435;

    // 0x141aba192: or r12, qword ptr [rbp - 0x20]
    r12 = v10845;

    // 0x141aba196: or r12, qword ptr [rbp - 0xf8]
    r12 = v14618;

    // 0x141aba1ae: add r13, rdx
    r13 = v16460;

    // 0x141aba1c6: add rax, rdi
    rax = v16343;

    // 0x141aba1c9: sub rax, rbx
    rax = v16497;

    // 0x141aba1df: sub r9, rbx
    r9 = v16353;

    // 0x141aba1e2: sub r9, rdx
    r9 = v16521;

    // 0x141aba1e8: mov rdi, qword ptr [rbp - 0x178]
    rdi = v14701;

    // 0x141aba1f3: sub rax, rdx
    rax = v16505;

    // 0x141aba1f6: sub rax, rdi
    rax = v16551;

    // 0x141aba20e: add rsi, rcx
    rsi = v16577;

    // 0x141aba211: add rsi, rbx
    rsi = v16581;

    // 0x141aba214: add rsi, rdx
    rsi = v16589;

    // 0x141aba217: sub r9, rdi
    r9 = v16537;

    // 0x141aba21a: add rsi, rdi
    rsi = v16597;

    // 0x141aba21d: mov rcx, rax
    rcx = v16567;

    // 0x141aba224: sub r9, rcx
    r9 = v16605;

    // 0x141aba227: sub rax, rcx
    rax = v16567;

    // 0x141aba22a: add rsi, rcx
    rsi = v16613;

    // 0x141aba232: sub rax, r9
    rax = v16635;

    // 0x141aba235: add rsi, r9
    rsi = v16643;

    // 0x141aba24a: add rcx, rax
    rcx = v16673;

    // 0x141aba25e: mov r9, qword ptr [rbp - 0x60]
    r9 = v2794;

    // 0x141aba280: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v13178;

    // 0x141aba287: imul rdx, rsi
    rdx = t292;

    // 0x141aba28b: add rcx, rdx
    rcx = t293;

    // 0x141aba298: imul rdx, rsi
    rdx = t294;

    // 0x141aba29c: imul rsi, rax
    rsi = t295;

    // 0x141aba2a0: add rsi, qword ptr [rbp - 0x188]
    rsi = t296;

    // 0x141aba2a7: mov r14, qword ptr [rbp - 0x28]
    r14 = v9784;

    // 0x141aba2af: sub rsi, rcx
    rsi = v16753;

    // 0x141aba2bc: add rax, rsi
    rax = t297;

    // 0x141aba2c3: add rcx, rdx
    rcx = v16745;

    // 0x141aba2d0: add rdx, rcx
    rdx = t298;

    // 0x141aba2d3: add rdx, rax
    rdx = v16799;

    // 0x141aba2d6: mov r12, r10
    r12 = v16027;

    // 0x141aba2e0: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v3797;

    // 0x141aba2e7: mov rax, rcx
    rax = v16828;

    // 0x141aba2ea: and rax, 0xffffffffffffff00
    rax = t299;

    // 0x141aba2f0: sub rax, rcx
    rax = t300;

    // 0x141aba2f3: mov rdx, rcx
    rdx = v16828;

    // 0x141aba2f6: mov rsi, qword ptr [rbp - 0x158]
    rsi = v8998;

    // 0x141aba2fd: add rsi, rax
    rsi = v16839;

    // 0x141aba300: mov rcx, r9
    rcx = v16706;

    // 0x141aba30c: add rcx, rax
    rcx = t301;

    // 0x141aba30f: mov r10, qword ptr [rbp - 0x40]
    r10 = v11584;

    // 0x141aba317: sub rcx, rsi
    rcx = v16878;

    // 0x141aba31a: mov r13, qword ptr [rbp - 0x48]
    r13 = v12043;

    // 0x141aba322: add rcx, rsi
    rcx = v16888;

    // 0x141aba325: add rdx, rcx
    rdx = v16847;

    // 0x141aba330: add rcx, rdx
    rcx = v16914;

    // 0x141aba33b: add r8, r15
    r8 = v16365;

    // 0x141aba33e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v10298;

    // 0x141aba345: sub rcx, r8
    rcx = v16961;

    // 0x141aba36b: mov rdx, r8
    rdx = v16953;

    // 0x141aba371: mov rsi, rdx
    rsi = v16997;

    // 0x141aba374: sub rsi, rax
    rsi = v17005;

    // 0x141aba377: add rcx, rsi
    rcx = v16987;

    // 0x141aba394: sub rdx, rdi
    rdx = v16997;

    // 0x141aba397: add rsi, rdx
    rsi = v17029;

    // 0x141aba39a: mov rbx, qword ptr [rbp - 0x128]
    rbx = v12580;

    // 0x141aba3a1: sub rbx, r8
    rbx = v17055;

    // 0x141aba3a4: sub rbx, rdi
    rbx = v17057;

    // 0x141aba3a7: mov r9, qword ptr [rbp - 0x18]
    r9 = v12439;

    // 0x141aba3af: mov rdx, rbx
    rdx = v17065;

    // 0x141aba3b2: sub rdx, rsi
    rdx = v17079;

    // 0x141aba3bf: add rdi, rdx
    rdi = t302;

    // 0x141aba3c2: add rbx, qword ptr [rbp - 0xd0]
    rbx = t303;

    // 0x141aba3c9: mov r15, qword ptr [rbp - 0x30]
    r15 = v12522;

    // 0x141aba3d1: sub rbx, rsi
    rbx = v17099;

    // 0x141aba3d4: sub rbx, rdi
    rbx = v17113;

    // 0x141aba3e1: add rdx, rbx
    rdx = t304;

    // 0x141aba3e4: add r8, qword ptr [rbp - 0x1b0]
    r8 = v3652;

    // 0x141aba3eb: add r8, rax
    r8 = v17139;

    // 0x141aba3ee: add r8, rcx
    r8 = v17147;

    // 0x141aba3f1: add r8, rsi
    r8 = v17155;

    // 0x141aba3f4: add r8, rdi
    r8 = v17163;

    // 0x141aba404: mov rbx, qword ptr [rbp - 8]
    rbx = v12955;

    // 0x141aba40c: add rax, rdx
    rax = v17181;

    // 0x141aba425: mov r14, qword ptr [rbp - 0x88]
    r14 = v16399;

    // 0x141aba42c: sub r11, r14
    r11 = v16385;

    // 0x141aba439: lea rcx, [r11 + rsi]
    rcx = v17230;

    // 0x141aba442: sub r11, rcx
    r11 = v17222;

    // 0x141aba44f: add rdx, r11
    rdx = v17246;

    // 0x141aba456: sub r11, rdx
    r11 = v17238;

    // 0x141aba463: add rdi, r11
    rdi = v17268;

    // 0x141aba46a: sub r11, rdi
    r11 = v17260;

    // 0x141aba46d: lea r8, [r11 + rsi]
    r8 = v17230;

    // 0x141aba475: sub r11, r8
    r11 = v17282;

    // 0x141aba482: add r9, r11
    r9 = v17304;

    // 0x141aba489: sub r11, r9
    r11 = v17296;

    // 0x141aba48c: add r11, rsi
    r11 = v17230;

    // 0x141aba493: add rax, qword ptr [rbp - 0x110]
    rax = v3704;

    // 0x141aba49a: add rax, r14
    rax = v17338;

    // 0x141aba49d: add rax, rcx
    rax = v17346;

    // 0x141aba4a0: add rax, rdx
    rax = v17354;

    // 0x141aba4a3: add rax, rdi
    rax = v17362;

    // 0x141aba4a6: add rax, r8
    rax = v17370;

    // 0x141aba4a9: add rax, r9
    rax = v17378;

    // 0x141aba4ac: add rax, r11
    rax = v17386;

    // 0x141aba4c7: pop rbp
    rbp = v2057;

    // 0x141b8bac4: mov rbp, rsp
    rbp = v17433;

    // 0x141b8bac7: sub rsp, 0x188
    rsp = 0x7fff001feca8;

    // 0x141b8bace: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x141b8bad6: mov rax, qword ptr [r12 + 0xf0]
    rax = v15463;

    // 0x141b8bae2: mov r14, qword ptr [r12 + 0x198]
    r14 = v17195;

    // 0x141b8bb19: mov rdi, rcx
    rdi = v17498;

    // 0x141b8bb1c: mov r9, rcx
    r9 = v17498;

    // 0x141b8bb1f: xor rdi, rsi
    rdi = v17500;

    // 0x141b8bb26: mov rcx, rdi
    rcx = v17513;

    // 0x141b8bb2d: mov rdx, rdi
    rdx = v17513;

    // 0x141b8bb44: mov r8, r9
    r8 = v17504;

    // 0x141b8bb47: mov r10, r9
    r10 = v17504;

    // 0x141b8bb4a: xor r8, rdi
    r8 = v17549;

    // 0x141b8bb51: mov rcx, r8
    rcx = v17562;

    // 0x141b8bb58: mov r9, r8
    r9 = v17562;

    // 0x141b8bb70: mov r11, r9
    r11 = v17602;

    // 0x141b8bb8a: mov rsi, r10
    rsi = v17553;

    // 0x141b8bb94: xor rsi, rdx
    rsi = v17624;

    // 0x141b8bb9b: mov rcx, rsi
    rcx = v17646;

    // 0x141b8bba2: mov r9, rsi
    r9 = v17646;

    // 0x141b8bbb0: shr r9, cl
    r9 = v17661;

    // 0x141b8bbe7: or rcx, rdi
    rcx = v17617;

    // 0x141b8bbf7: mov r9, r10
    r9 = v17553;

    // 0x141b8bbfa: xor r9, rdi
    r9 = v17760;

    // 0x141b8bc01: mov rcx, r9
    rcx = v17771;

    // 0x141b8bc08: mov r10, r9
    r10 = v17771;

    // 0x141b8bc0f: shr r10, cl
    r10 = v17786;

    // 0x141b8bc3b: imul rcx, rax
    rcx = v17850;

    // 0x141b8bc85: imul rsi, r8
    rsi = v17934;

    // 0x141b8bca6: mov rsi, qword ptr [r12 + 0x30]
    rsi = v15953;

    // 0x141b8bcbc: imul rcx, rsi
    rcx = t305;

    // 0x141b8bcca: mov rdi, rcx
    rdi = v18026;

    // 0x141b8bccd: mov r9, rcx
    r9 = v18026;

    // 0x141b8bcd0: xor rdi, rsi
    rdi = t306;

    // 0x141b8bcd3: imul rdi, rsi
    rdi = t307;

    // 0x141b8bcd7: mov rcx, rdi
    rcx = v18043;

    // 0x141b8bcda: shr rcx, 0x3c
    rcx = t308;

    // 0x141b8bcde: mov r10, rdi
    r10 = v18043;

    // 0x141b8bce1: shr r10, 0x20
    r10 = t309;

    // 0x141b8bce5: shr r10, cl
    r10 = t310;

    // 0x141b8bce8: xor r10, rdi
    r10 = t311;

    // 0x141b8bceb: imul r10, rsi
    r10 = t312;

    // 0x141b8bcef: mov rbx, r10
    rbx = v18079;

    // 0x141b8bcfc: mov rdi, r9
    rdi = v18034;

    // 0x141b8bcff: mov r10, r9
    r10 = v18034;

    // 0x141b8bd02: xor rdi, rsi
    rdi = t313;

    // 0x141b8bd05: imul rdi, rsi
    rdi = t314;

    // 0x141b8bd09: mov rcx, rdi
    rcx = v18098;

    // 0x141b8bd0c: shr rcx, 0x3c
    rcx = t315;

    // 0x141b8bd10: mov r9, rdi
    r9 = v18098;

    // 0x141b8bd13: shr r9, 0x20
    r9 = t316;

    // 0x141b8bd17: shr r9, cl
    r9 = t317;

    // 0x141b8bd1a: xor r9, rdi
    r9 = t318;

    // 0x141b8bd1d: imul r9, rsi
    r9 = t319;

    // 0x141b8bd21: xor r9, rbx
    r9 = t320;

    // 0x141b8bd2e: xor rcx, r9
    rcx = t321;

    // 0x141b8bd42: mov r9, r10
    r9 = v18089;

    // 0x141b8bd4c: xor r9, rdi
    r9 = t322;

    // 0x141b8bd4f: imul r9, rdi
    r9 = t323;

    // 0x141b8bd53: mov rcx, r9
    rcx = v18187;

    // 0x141b8bd56: shr rcx, 0x3c
    rcx = t324;

    // 0x141b8bd5a: mov rsi, r9
    rsi = v18187;

    // 0x141b8bd5d: shr rsi, 0x20
    rsi = t325;

    // 0x141b8bd61: shr rsi, cl
    rsi = t326;

    // 0x141b8bd64: xor rsi, r9
    rsi = t327;

    // 0x141b8bd67: imul rsi, rdi
    rsi = t328;

    // 0x141b8bd6b: xor rsi, rbx
    rsi = t329;

    // 0x141b8bd7f: mov r9, r10
    r9 = v18089;

    // 0x141b8bd82: xor r9, rdi
    r9 = t330;

    // 0x141b8bd85: imul r9, rdi
    r9 = t331;

    // 0x141b8bd89: mov rcx, r9
    rcx = v18256;

    // 0x141b8bd8c: shr rcx, 0x3c
    rcx = t332;

    // 0x141b8bd90: mov r10, r9
    r10 = v18256;

    // 0x141b8bd93: shr r10, 0x20
    r10 = t333;

    // 0x141b8bd97: shr r10, cl
    r10 = t334;

    // 0x141b8bda4: xor r13, rsi
    r13 = t335;

    // 0x141b8bdae: xor r10, r9
    r10 = t336;

    // 0x141b8bdb1: imul r10, rdi
    r10 = t337;

    // 0x141b8bdb5: xor r10, rbx
    r10 = t338;

    // 0x141b8bdc2: xor rcx, r10
    rcx = t339;

    // 0x141b8bdf7: add rax, qword ptr [r12 + 0x100]
    rax = t340;

    // 0x141b8be06: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2054;

    // 0x141b8be0b: imul rcx, rbx
    rcx = t341;

    // 0x141b8be16: mov rdi, rcx
    rdi = v18403;

    // 0x141b8be19: shr rdi, 0x25
    rdi = t342;

    // 0x141b8be27: mov rax, qword ptr [rbp - 0x40]
    rax = v17457;

    // 0x141b8be3f: add rcx, rsi
    rcx = v18403;

    // 0x141b8be4c: and rcx, rdx
    rcx = t343;

    // 0x141b8be52: adc edi, 0
    rdi = t344;

    // 0x141b8be59: mov r9d, edi
    r9 = t344;

    // 0x141b8be5c: sbb r9d, -1
    r9 = t345;

    // 0x141b8be77: add rsi, rbx
    rsi = t346;

    // 0x141b8be7a: add rsi, r10
    rsi = t347;

    // 0x141b8be7d: shl rdi, 0x25
    rdi = t348;

    // 0x141b8be81: or rdi, rcx
    rdi = t349;

    // 0x141b8be84: dec r9d
    r9 = t350;

    // 0x141b8be87: shr r9d, 0x1a
    r9 = t351;

    // 0x141b8be8b: and r9d, 1
    r9 = t352;

    // 0x141b8be8f: shr rsi, 0x3f
    rsi = t353;

    // 0x141b8be93: mov ebx, esi
    rbx = t354;

    // 0x141b8be95: and bl, r9b
    rbx = t355;

    // 0x141b8bea2: mov r15, rdi
    r15 = v18546;

    // 0x141b8bea5: xor r15, r10
    r15 = t356;

    // 0x141b8bea8: imul r15, r10
    r15 = t357;

    // 0x141b8beac: mov rcx, r15
    rcx = v18605;

    // 0x141b8beaf: shr rcx, 0x3c
    rcx = t358;

    // 0x141b8beb3: mov r14, r15
    r14 = v18605;

    // 0x141b8beb6: shr r14, 0x20
    r14 = t359;

    // 0x141b8beba: shr r14, cl
    r14 = t360;

    // 0x141b8bebd: xor bl, r9b
    rbx = t361;

    // 0x141b8bec0: xor r14, r15
    r14 = t362;

    // 0x141b8bec3: imul r14, r10
    r14 = t363;

    // 0x141b8bed1: mov r15, rdi
    r15 = v18546;

    // 0x141b8bed4: xor r15, r10
    r15 = t364;

    // 0x141b8bed7: imul r15, r10
    r15 = t365;

    // 0x141b8bedb: mov rcx, r15
    rcx = v18663;

    // 0x141b8bede: shr rcx, 0x3c
    rcx = t366;

    // 0x141b8bee2: mov r9, r15
    r9 = v18663;

    // 0x141b8bee5: shr r9, 0x20
    r9 = t367;

    // 0x141b8bee9: shr r9, cl
    r9 = t368;

    // 0x141b8beec: xor r9, r15
    r9 = t369;

    // 0x141b8beef: imul r9, r10
    r9 = t370;

    // 0x141b8bef3: xor r14, r9
    r14 = t371;

    // 0x141b8bf00: xor r10, r14
    r10 = t372;

    // 0x141b8bf0d: mov r15, rdi
    r15 = v18546;

    // 0x141b8bf10: xor r15, r14
    r15 = t373;

    // 0x141b8bf13: imul r15, r14
    r15 = t374;

    // 0x141b8bf17: mov rcx, r15
    rcx = v18730;

    // 0x141b8bf1a: shr rcx, 0x3c
    rcx = t375;

    // 0x141b8bf25: mov r12, r15
    r12 = v18730;

    // 0x141b8bf28: shr r12, 0x20
    r12 = t376;

    // 0x141b8bf2c: shr r12, cl
    r12 = t377;

    // 0x141b8bf2f: xor r12, r15
    r12 = t378;

    // 0x141b8bf32: imul r12, r14
    r12 = t379;

    // 0x141b8bf36: xor r12, r9
    r12 = t380;

    // 0x141b8bf43: xor r14, r12
    r14 = t381;

    // 0x141b8bf50: xor rdi, r15
    rdi = t382;

    // 0x141b8bf53: imul rdi, r15
    rdi = t383;

    // 0x141b8bf57: mov rcx, rdi
    rcx = v18806;

    // 0x141b8bf5a: shr rcx, 0x3c
    rcx = t384;

    // 0x141b8bf5e: mov r12, rdi
    r12 = v18806;

    // 0x141b8bf61: shr r12, 0x20
    r12 = t385;

    // 0x141b8bf65: shr r12, cl
    r12 = t386;

    // 0x141b8bf68: or r14, r10
    r14 = t387;

    // 0x141b8bf6b: xor r12, rdi
    r12 = t388;

    // 0x141b8bf6e: imul r12, r15
    r12 = t389;

    // 0x141b8bf72: xor r12, r9
    r12 = t390;

    // 0x141b8bf7f: xor rcx, r12
    rcx = t391;

    // 0x141b8bf82: or rcx, r14
    rcx = t392;

    // 0x141b8bf85: setne dil
    rdi = t393;

    // 0x141b8bf93: mov r12, rax
    r12 = v18429;

    // 0x141b8bf96: mov r10, rax
    r10 = v18429;

    // 0x141b8bf99: xor r10, r9
    r10 = v18878;

    // 0x141b8bfa0: mov rcx, r10
    rcx = v18891;

    // 0x141b8bfa7: mov rax, r10
    rax = v18891;

    // 0x141b8bfbb: mov r15, r12
    r15 = v18880;

    // 0x141b8bfbe: mov rdx, r12
    rdx = v18880;

    // 0x141b8bfc1: xor r15, r14
    r15 = v18920;

    // 0x141b8bfc8: mov rcx, r15
    rcx = v18933;

    // 0x141b8bfcf: mov r12, r15
    r12 = v18933;

    // 0x141b8c001: mov r14, rdx
    r14 = v18924;

    // 0x141b8c004: mov r10, rdx
    r10 = v18924;

    // 0x141b8c007: xor r14, r12
    r14 = v19000;

    // 0x141b8c00e: mov rcx, r14
    rcx = v19013;

    // 0x141b8c015: mov r15, r14
    r15 = v19013;

    // 0x141b8c03d: not bl
    rbx = t394;

    // 0x141b8c03f: and dil, bl
    rdi = t395;

    // 0x141b8c042: and sil, dil
    rsi = t396;

    // 0x141b8c045: xor sil, dil
    rsi = t397;

    // 0x141b8c048: movzx esi, sil
    rsi = t398;

    // 0x141b8c04c: mov edi, esi
    rdi = t398;

    // 0x141b8c052: and edi, r8d
    rdi = t399;

    // 0x141b8c055: mov r15, rdi
    r15 = v19121;

    // 0x141b8c05c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v17470;

    // 0x141b8c062: mov r12, qword ptr [rbp - 0x58]
    r12 = v17998;

    // 0x141b8c06c: sete dil
    rdi = t400;

    // 0x141b8c07a: xor r10, r9
    r10 = v19163;

    // 0x141b8c081: mov rcx, r10
    rcx = v19172;

    // 0x141b8c088: mov r14, r10
    r14 = v19172;

    // 0x141b8c099: and dil, r12b
    rdi = t400;

    // 0x141b8c0cf: mov r10, rax
    r10 = v19242;

    // 0x141b8c0d2: or r10, rdi
    r10 = v19264;

    // 0x141b8c0d8: or r13, qword ptr [rbp - 0x88]
    r13 = t401;

    // 0x141b8c0e1: or r13, qword ptr [rbp - 0x90]
    r13 = t402;

    // 0x141b8c0e8: setne bl
    rbx = t403;

    // 0x141b8c0eb: or ebx, r11d
    rbx = t404;

    // 0x141b8c0f1: and ecx, ebx
    rcx = t405;

    // 0x141b8c0f3: movzx ecx, cl
    rcx = t406;

    // 0x141b8c0f6: not sil
    rsi = t407;

    // 0x141b8c0f9: movzx esi, sil
    rsi = t408;

    // 0x141b8c0fd: or esi, r11d
    rsi = t408;

    // 0x141b8c100: and esi, ecx
    rsi = t409;

    // 0x141b8c109: or rcx, r10
    rcx = v19336;

    // 0x141b8c10c: or rcx, r15
    rcx = t410;

    // 0x141b8c119: imul rdi, rcx
    rdi = t411;

    // 0x141b8c127: add rcx, rdi
    rcx = t412;

    // 0x141b8c12a: mov rdi, rcx
    rdi = v19392;

    // 0x141b8c12d: or rsi, r10
    rsi = v19352;

    // 0x141b8c13a: imul rcx, rsi
    rcx = t413;

    // 0x141b8c148: add rsi, rcx
    rsi = t414;

    // 0x141b8c14b: mov r13, qword ptr [rbp - 0xf8]
    r13 = v16815;

    // 0x141b8c152: imul rdi, qword ptr [r13 + 0x108]
    rdi = t415;

    // 0x141b8c161: imul rsi, qword ptr [r13 + 0x150]
    rsi = t416;

    // 0x141b8c170: mov rcx, qword ptr [r13]
    rcx = v15914;

    // 0x141b8c17b: mov rax, qword ptr [r13 + 8]
    rax = v15940;

    // 0x141b8c186: mov rsi, qword ptr [r13 + 0x48]
    rsi = v15966;

    // 0x141b8c18a: mov rcx, qword ptr [r13 + 0x88]
    rcx = v14945;

    // 0x141b8c198: mov rax, qword ptr [r13 + 0xa8]
    rax = v2315;

    // 0x141b8c1a6: mov r9, qword ptr [r13 + 0xe8]
    r9 = v15990;

    // 0x141b8c1b4: mov rcx, qword ptr [r13 + 0x128]
    rcx = v16685;

    // 0x141b8c1c2: mov rdi, qword ptr [r13 + 0x158]
    rdi = v2059;

    // 0x141b8c1c9: mov rcx, qword ptr [r13 + 0x170]
    rcx = v16934;

    // 0x141b8c1e1: mov rax, qword ptr [rbp - 0x60]
    rax = v17962;

    // 0x141b8c1e5: mov rax, qword ptr [rcx + rax]
    rax = v14620;

    // 0x141b8c1fa: mov r10, rdx
    r10 = v19141;

    // 0x141b8c20d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v17684;

    // 0x141b8c218: imul rdx, qword ptr [rbp - 0x38]
    rdx = v19592;

    // 0x141b8c22a: imul rcx, r8
    rcx = v19612;

    // 0x141b8c23b: mov rax, qword ptr [rcx + rax]
    rax = v14620;

    // 0x141b8c246: mov rax, rdi
    rax = v19537;

    // 0x141b8c253: and rax, r14
    rax = t417;

    // 0x141b8c25a: mov rdx, rdi
    rdx = v19537;

    // 0x141b8c25d: shr rdx, 0x25
    rdx = t418;

    // 0x141b8c261: lea rax, [rdi + 0x12]
    rax = t419;

    // 0x141b8c265: mov r8, rdi
    r8 = v19537;

    // 0x141b8c268: and rax, r14
    rax = t420;

    // 0x141b8c26f: mov ecx, edx
    rcx = t421;

    // 0x141b8c271: mov rbx, rdx
    rbx = v19687;

    // 0x141b8c274: adc ecx, 0
    rcx = t422;

    // 0x141b8c277: shl rcx, 0x25
    rcx = t423;

    // 0x141b8c27b: or rcx, rax
    rcx = t424;

    // 0x141b8c288: mov rdx, rdi
    rdx = v19750;

    // 0x141b8c28b: sub rdx, rcx
    rdx = t425;

    // 0x141b8c295: mov r13, rax
    r13 = v19762;

    // 0x141b8c2a8: mov r12, r10
    r12 = v19571;

    // 0x141b8c2ab: mov r10, rdi
    r10 = v19750;

    // 0x141b8c2ae: mov r15, rdi
    r15 = v19750;

    // 0x141b8c2b1: mov rdi, rsi
    rdi = v19483;

    // 0x141b8c2b7: mov rdx, r10
    rdx = v19789;

    // 0x141b8c2ba: mov r11, r10
    r11 = v19789;

    // 0x141b8c2d4: add rcx, rsi
    rcx = v19823;

    // 0x141b8c2e4: mov r10, r8
    r10 = v19696;

    // 0x141b8c2eb: lea rax, [r8 + 0x10]
    rax = t426;

    // 0x141b8c2ef: and rax, r14
    rax = t427;

    // 0x141b8c2f6: mov ecx, ebx
    rcx = t428;

    // 0x141b8c2fc: adc ecx, 0
    rcx = t429;

    // 0x141b8c2ff: shl rcx, 0x25
    rcx = t430;

    // 0x141b8c303: or rcx, rax
    rcx = t431;

    // 0x141b8c306: mov rax, r15
    rax = v19785;

    // 0x141b8c309: sub rax, rcx
    rax = t432;

    // 0x141b8c321: mov rdx, r11
    rdx = v19799;

    // 0x141b8c33f: mov r8, rdi
    r8 = v19787;

    // 0x141b8c346: add rcx, rsi
    rcx = v19972;

    // 0x141b8c35c: lea rcx, [r10 + rax]
    rcx = t433;

    // 0x141b8c360: and rcx, r14
    rcx = t434;

    // 0x141b8c366: mov eax, ebx
    rax = t435;

    // 0x141b8c368: adc eax, 0
    rax = t436;

    // 0x141b8c36b: shl rax, 0x25
    rax = t437;

    // 0x141b8c36f: or rax, rcx
    rax = t438;

    // 0x141b8c372: mov rcx, r15
    rcx = v19785;

    // 0x141b8c375: sub rcx, rax
    rcx = t439;

    // 0x141b8c378: mov rdx, r13
    rdx = v19768;

    // 0x141b8c393: mov rax, r11
    rax = v19799;

    // 0x141b8c3ad: add r13, rcx
    r13 = v20115;

    // 0x141b8c3c2: mov rsi, rax
    rsi = v20133;

    // 0x141b8c41c: mov rsi, r8
    rsi = v20247;

    // 0x141b8c481: mov r11, qword ptr [rbp - 0xc8]
    r11 = v20139;

    // 0x141b8c4cd: mov r15, qword ptr [rbp - 0x30]
    r15 = v17470;

    // 0x141b8c54e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v19696;

    // 0x141b8c552: add rcx, rax
    rcx = t440;

    // 0x141b8c55f: and rcx, rdx
    rcx = t441;

    // 0x141b8c565: mov rax, qword ptr [rbp - 0x48]
    rax = v19716;

    // 0x141b8c569: adc eax, 0
    rax = t442;

    // 0x141b8c56c: shl rax, 0x25
    rax = t443;

    // 0x141b8c570: or rax, rcx
    rax = t444;

    // 0x141b8c577: sub rcx, rax
    rcx = t445;

    // 0x141b8c57a: mov rdx, qword ptr [rbp - 8]
    rdx = v19768;

    // 0x141b8c593: mov rax, qword ptr [rbp - 0x10]
    rax = v19799;

    // 0x141b8c5af: add r14, rcx
    r14 = v20824;

    // 0x141b8c5b2: mov r12, qword ptr [rbp - 0xc8]
    r12 = v20139;

    // 0x141b8c601: mov rdi, qword ptr [rbp - 0x78]
    rdi = v20247;

    // 0x141b8c6dd: mov rax, qword ptr [rbp - 0x20]
    rax = v19696;

    // 0x141b8c6e1: add rax, 0x1170
    rax = t446;

    // 0x141b8c6f1: and rax, rcx
    rax = t447;

    // 0x141b8c6f8: mov rcx, qword ptr [rbp - 0x48]
    rcx = v19716;

    // 0x141b8c6fc: adc ecx, 0
    rcx = t448;

    // 0x141b8c6ff: shl rcx, 0x25
    rcx = t449;

    // 0x141b8c703: or rcx, rax
    rcx = t450;

    // 0x141b8c70a: sub rax, rcx
    rax = t451;

    // 0x141b8c70d: mov rsi, qword ptr [rbp - 8]
    rsi = v19768;

    // 0x141b8c726: mov rcx, qword ptr [rbp - 0x10]
    rcx = v19799;

    // 0x141b8c742: add r10, rdx
    r10 = v21405;

    // 0x141b8c789: mov r8, qword ptr [rbp - 0x78]
    r8 = v20247;

    // 0x141b8c793: mov r11, r8
    r11 = v21525;

    // 0x141b8c881: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v18382;

    // 0x141b8c888: sub rax, rdx
    rax = t452;

    // 0x141b8c895: add rcx, rax
    rcx = t453;

    // 0x141b8c898: mov r13, qword ptr [rbp - 8]
    r13 = v19768;

    // 0x141b8c8a0: add rcx, rdx
    rcx = v21891;

    // 0x141b8c8bb: mov r12, qword ptr [rbp - 0x30]
    r12 = v17470;

    // 0x141b8c8c2: mov r8, qword ptr [rbp - 0x10]
    r8 = v19799;

    // 0x141b8c8c6: mov rdx, r8
    rdx = v21940;

    // 0x141b8c8dd: mov r10, qword ptr [rbp - 0x28]
    r10 = v19787;

    // 0x141b8c8e4: add rax, rsi
    rax = v21968;

    // 0x141b8c8f0: mov r9, rdx
    r9 = v21984;

    // 0x141b8c979: mov rax, qword ptr [rbp - 0x20]
    rax = v19696;

    // 0x141b8c97d: lea rcx, [rax + 0x1130]
    rcx = t454;

    // 0x141b8c98e: and rcx, rax
    rcx = t455;

    // 0x141b8c99e: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v19498;

    // 0x141b8c9c0: mov r15, qword ptr [rbp - 0x38]
    r15 = v17832;

    // 0x141b8c9c4: imul rsi, r15
    rsi = v22251;

    // 0x141b8c9cc: mov r9, qword ptr [rbp - 0x48]
    r9 = v19716;

    // 0x141b8c9d0: adc r9d, 0
    r9 = t456;

    // 0x141b8c9d4: shl r9, 0x25
    r9 = t457;

    // 0x141b8c9db: add rcx, rdx
    rcx = t458;

    // 0x141b8c9de: add rcx, r9
    rcx = t459;

    // 0x141b8c9e8: sub rcx, rsi
    rcx = t460;

    // 0x141b8c9f4: imul rcx, qword ptr [rbp - 0x50]
    rcx = v22319;

    // 0x141b8c9f9: sub rdx, rcx
    rdx = t461;

    // 0x141b8c9fc: add rax, rcx
    rax = t462;

    // 0x141b8ca04: add rax, rdx
    rax = v22363;

    // 0x141b8ca22: mov rcx, r8
    rcx = v21940;

    // 0x141b8ca39: mov rbx, r10
    rbx = v21966;

    // 0x141b8ca3f: add rax, rdx
    rax = v22422;

    // 0x141b8ca4c: mov r8, r11
    r8 = v22385;

    // 0x141b8ca4f: xor r8, rsi
    r8 = v22438;

    // 0x141b8ca56: mov rcx, r8
    rcx = v22449;

    // 0x141b8ca5d: mov rdi, r8
    rdi = v22449;

    // 0x141b8ca71: mov r10, r11
    r10 = v22385;

    // 0x141b8ca74: xor r10, r9
    r10 = v22478;

    // 0x141b8ca7b: mov rcx, r10
    rcx = v22489;

    // 0x141b8ca82: mov rdx, r10
    rdx = v22489;

    // 0x141b8cab8: mov r8, r11
    r8 = v22385;

    // 0x141b8cabb: xor r8, rdi
    r8 = v22556;

    // 0x141b8cac2: mov rcx, r8
    rcx = v22578;

    // 0x141b8cac9: mov r9, r8
    r9 = v22578;

    // 0x141b8caf4: xor r11, r8
    r11 = v22634;

    // 0x141b8cafb: mov rcx, r11
    rcx = v22643;

    // 0x141b8cb02: mov r10, r11
    r10 = v22643;

    // 0x141b8cb0c: or rdi, rsi
    rdi = v22549;

    // 0x141b8cb26: or rcx, rdi
    rcx = v22672;

    // 0x141b8cb6e: imul rax, r15
    rax = v22738;

    // 0x141b8cb76: mov rsi, rbx
    rsi = v22420;

    // 0x141b8cb7c: mov r13, qword ptr [rbp - 0xc0]
    r13 = v19498;

    // 0x141b8cb96: mov r9, r12
    r9 = v21931;

    // 0x141b8cb9c: mov r11, qword ptr [rbp - 0x50]
    r11 = v17892;

    // 0x141b8cba0: imul rcx, r11
    rcx = v22791;

    // 0x141b8cbbd: mov r14, qword ptr [rbp - 0x58]
    r14 = v17998;

    // 0x141b8cbc5: add rdi, rdx
    rdi = v22858;

    // 0x141b8cbc8: mov r12, qword ptr [rbp - 0x40]
    r12 = v17457;

    // 0x141b8cbcc: mov rsi, r12
    rsi = v22880;

    // 0x141b8cbdd: mov rax, rsi
    rax = v22884;

    // 0x141b8cbe3: mov rcx, rax
    rcx = v22895;

    // 0x141b8cc2a: imul r13, qword ptr [rbp - 0xe0]
    r13 = t463;

    // 0x141b8cc46: lea r10, [r9 + r13]
    r10 = t464;

    // 0x141b8cc4a: imul r10, r11
    r10 = v22988;

    // 0x141b8cc4e: add rax, rcx
    rax = v22900;

    // 0x141b8cc67: lea rcx, [rax + r11]
    rcx = v23027;

    // 0x141b8cc6b: mov rbx, rcx
    rbx = v23029;

    // 0x141b8cc6e: sub rcx, rsi
    rcx = v23029;

    // 0x141b8cc74: mov r15, rax
    r15 = v22994;

    // 0x141b8cc88: and rbx, rdx
    rbx = 0x25f8b1865;

    // 0x141b8ccaf: or r15, rcx
    r15 = 0x15d8b71a5f8b1865;

    // 0x141b8ccb2: sub r9, r10
    r9 = t465;

    // 0x141b8ccb5: add r9, r15
    r9 = t466;

    // 0x141b8ccb8: imul r9, r14
    r9 = 0x0;

    // 0x141b8ccbc: add r10, r8
    r10 = t467;

    // 0x141b8ccc9: add rax, r10
    rax = t468;

    // 0x141b8cccc: add rax, r9
    rax = v23178;

    // 0x141b8ccdd: mov r8, qword ptr [rbp - 0x10]
    r8 = v19799;

    // 0x141b8ccf0: mov r11, qword ptr [rbp - 0x20]
    r11 = v19696;

    // 0x141b8ccf4: mov rdi, r11
    rdi = v23215;

    // 0x141b8ccf7: xor rdi, rax
    rdi = t469;

    // 0x141b8ccfa: imul rdi, rax
    rdi = t470;

    // 0x141b8ccfe: mov rcx, rdi
    rcx = v23226;

    // 0x141b8cd01: shr rcx, 0x3c
    rcx = t471;

    // 0x141b8cd05: mov rdx, rdi
    rdx = v23226;

    // 0x141b8cd08: shr rdx, 0x20
    rdx = t472;

    // 0x141b8cd0c: shr rdx, cl
    rdx = t473;

    // 0x141b8cd0f: imul ecx, dword ptr [rbp - 0xa0], 0xc45d59
    rcx = t474;

    // 0x141b8cd19: mov rsi, qword ptr [rbp - 0x28]
    rsi = v19787;

    // 0x141b8cd21: xor rdx, rdi
    rdx = t475;

    // 0x141b8cd24: imul rdx, rax
    rdx = t476;

    // 0x141b8cd32: mov rdi, r11
    rdi = v23215;

    // 0x141b8cd35: xor rdi, rax
    rdi = t477;

    // 0x141b8cd38: imul rdi, rax
    rdi = t478;

    // 0x141b8cd3c: mov rcx, rdi
    rcx = v23291;

    // 0x141b8cd3f: shr rcx, 0x3c
    rcx = t479;

    // 0x141b8cd43: mov r8, rdi
    r8 = v23291;

    // 0x141b8cd46: shr r8, 0x20
    r8 = t480;

    // 0x141b8cd4a: shr r8, cl
    r8 = t481;

    // 0x141b8cd4d: xor r8, rdi
    r8 = t482;

    // 0x141b8cd50: imul r8, rax
    r8 = t483;

    // 0x141b8cd54: xor r8, rdx
    r8 = t484;

    // 0x141b8cd61: add rax, r8
    rax = t485;

    // 0x140494d8d: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x4d;
    *(uint64_t*)0x7fff001fee38 = 0x140494d92;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t486;
    *(uint8_t*)0x7fff001fee4e = t487;
    *(uint8_t*)0x7fff001fee4d = t488;
    *(uint8_t*)0x7fff001fee4c = t489;
    *(uint8_t*)0x7fff001fee4b = t490;
    *(uint8_t*)0x7fff001fee4a = t491;
    *(uint8_t*)0x7fff001fee49 = t492;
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
    *(uint8_t*)0x7fff001fee77 = t493;
    *(uint8_t*)0x7fff001fee76 = t494;
    *(uint8_t*)0x7fff001fee75 = t495;
    *(uint8_t*)0x7fff001fee74 = t496;
    *(uint8_t*)0x7fff001fee73 = t497;
    *(uint8_t*)0x7fff001fee72 = t498;
    *(uint8_t*)0x7fff001fee71 = t499;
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
    *(uint8_t*)0x7fff001fee97 = t500;
    *(uint8_t*)0x7fff001fee96 = t501;
    *(uint8_t*)0x7fff001fee95 = t502;
    *(uint8_t*)0x7fff001fee94 = t503;
    *(uint8_t*)0x7fff001fee93 = t504;
    *(uint8_t*)0x7fff001fee92 = t505;
    *(uint8_t*)0x7fff001fee91 = t506;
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
    *(uint8_t*)0x7fff001feecf = t507;
    *(uint8_t*)0x7fff001feece = t508;
    *(uint8_t*)0x7fff001feecd = t509;
    *(uint8_t*)0x7fff001feecc = t510;
    *(uint8_t*)0x7fff001feecb = t511;
    *(uint8_t*)0x7fff001feeca = t512;
    *(uint8_t*)0x7fff001feec9 = t513;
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
    *(uint8_t*)0x7fff001fee27 = t514;
    *(uint8_t*)0x7fff001fee26 = t515;
    *(uint8_t*)0x7fff001fee25 = t516;
    *(uint8_t*)0x7fff001fee24 = t517;
    *(uint8_t*)0x7fff001fee23 = t518;
    *(uint8_t*)0x7fff001fee22 = t519;
    *(uint8_t*)0x7fff001fee21 = t520;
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
    *(uint8_t*)0x7fff001fef2f = t521;
    *(uint8_t*)0x7fff001fef2e = t522;
    *(uint8_t*)0x7fff001fef2d = t523;
    *(uint8_t*)0x7fff001fef2c = t524;
    *(uint8_t*)0x7fff001fef2b = t525;
    *(uint8_t*)0x7fff001fef2a = t526;
    *(uint8_t*)0x7fff001fef29 = t527;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t528;
    *(uint8_t*)0x7fff001fef3e = t529;
    *(uint8_t*)0x7fff001fef3d = t530;
    *(uint8_t*)0x7fff001fef3c = t531;
    *(uint8_t*)0x7fff001fef3b = t532;
    *(uint8_t*)0x7fff001fef3a = t533;
    *(uint8_t*)0x7fff001fef39 = t534;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t535;
    *(uint8_t*)0x7fff001fef46 = t536;
    *(uint8_t*)0x7fff001fef45 = t537;
    *(uint8_t*)0x7fff001fef44 = t538;
    *(uint8_t*)0x7fff001fef43 = t539;
    *(uint8_t*)0x7fff001fef42 = t540;
    *(uint8_t*)0x7fff001fef41 = t541;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t542;
    *(uint8_t*)0x7fff001fef66 = t543;
    *(uint8_t*)0x7fff001fef65 = t544;
    *(uint8_t*)0x7fff001fef64 = t545;
    *(uint8_t*)0x7fff001fef63 = t546;
    *(uint8_t*)0x7fff001fef62 = t547;
    *(uint8_t*)0x7fff001fef61 = t548;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t549;
    *(uint8_t*)0x7fff001fef96 = t550;
    *(uint8_t*)0x7fff001fef95 = t551;
    *(uint8_t*)0x7fff001fef94 = t552;
    *(uint8_t*)0x7fff001fef93 = t553;
    *(uint8_t*)0x7fff001fef92 = t554;
    *(uint8_t*)0x7fff001fef91 = t555;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t556;
    *(uint8_t*)0x7fff001fef9e = t557;
    *(uint8_t*)0x7fff001fef9d = t558;
    *(uint8_t*)0x7fff001fef9c = t559;
    *(uint8_t*)0x7fff001fef9b = t560;
    *(uint8_t*)0x7fff001fef9a = t561;
    *(uint8_t*)0x7fff001fef99 = t562;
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
    *(uint8_t*)0x7fff001fefb7 = t563;
    *(uint8_t*)0x7fff001fefb6 = t564;
    *(uint8_t*)0x7fff001fefb5 = t565;
    *(uint8_t*)0x7fff001fefb4 = t566;
    *(uint8_t*)0x7fff001fefb3 = t567;
    *(uint8_t*)0x7fff001fefb2 = t568;
    *(uint8_t*)0x7fff001fefb1 = t569;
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

    // 0x140494d9c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14282b1fd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14282b20e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ab7691: push rbp
    *(uint8_t*)0x7fff001fee37 = t542;
    *(uint8_t*)0x7fff001fee36 = t543;
    *(uint8_t*)0x7fff001fee35 = t544;
    *(uint8_t*)0x7fff001fee34 = t545;
    *(uint8_t*)0x7fff001fee33 = t546;
    *(uint8_t*)0x7fff001fee32 = t547;
    *(uint8_t*)0x7fff001fee31 = t548;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ab76ac: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x141ab76bc: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xef895fc1e84adcc9;

    // 0x141ab76c2: mov qword ptr [rbp - 0x178], rdx
    *(uint64_t*)0x7fff001fecb8 = v2824;

    // 0x141ab76d6: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xef895fc1e84adcca;

    // 0x141ab76e3: mov eax, ecx
    *(bytes<0>*)<sym> = t570;

    // 0x141ab76e5: and eax, r13d
    *(bytes<0>*)<sym> = t571;

    // 0x141ab76ea: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = t572;
    *(uint8_t*)0x7fff001fee1a = t573;
    *(uint8_t*)0x7fff001fee19 = t574;
    *(uint32_t*)0x7fff001fee18 = v2861;

    // 0x141ab76ed: lea edi, [rcx + 0x10]
    *(bytes<0>*)<sym> = t575;

    // 0x141ab76f0: and edi, r13d
    *(bytes<0>*)<sym> = t576;

    // 0x141ab76fd: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t577;
    *(uint8_t*)0x7fff001fedae = t578;
    *(uint8_t*)0x7fff001fedad = t579;
    *(uint8_t*)0x7fff001fedac = t580;
    *(uint8_t*)0x7fff001fedab = t581;
    *(uint8_t*)0x7fff001fedaa = t582;
    *(uint8_t*)0x7fff001feda9 = t583;
    *(uint64_t*)0x7fff001feda8 = v2893;

    // 0x141ab7704: mov ecx, eax
    *(bytes<0>*)<sym> = t584;

    // 0x141ab7706: and ecx, r13d
    *(bytes<0>*)<sym> = t585;

    // 0x141ab770b: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = t586;
    *(uint8_t*)0x7fff001fedda = t587;
    *(uint8_t*)0x7fff001fedd9 = t588;
    *(uint32_t*)0x7fff001fedd8 = v2914;

    // 0x141ab770e: cmp edi, esi
    *(bytes<0>*)<sym> = t589;

    // 0x141ab7710: mov ecx, eax
    *(bytes<0>*)<sym> = t584;

    // 0x141ab7712: adc ecx, 0
    *(bytes<0>*)<sym> = t590;

    // 0x141ab7717: and esi, r13d
    *(bytes<0>*)<sym> = t591;

    // 0x141ab7728: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t592;
    *(uint8_t*)0x7fff001fed2e = t593;
    *(uint8_t*)0x7fff001fed2d = t594;
    *(uint8_t*)0x7fff001fed2c = t595;
    *(uint8_t*)0x7fff001fed2b = t596;
    *(uint8_t*)0x7fff001fed2a = t597;
    *(uint8_t*)0x7fff001fed29 = t598;
    *(uint64_t*)0x7fff001fed28 = v2977;

    // 0x141ab772f: cmp esi, ebx
    *(bytes<0>*)<sym> = t599;

    // 0x141ab7731: mov ecx, eax
    *(bytes<0>*)<sym> = t600;

    // 0x141ab7737: movzx ecx, cx
    *(bytes<0>*)<sym> = t601;
    *(bytes<0>*)<sym> = t602;

    // 0x141ab77ee: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t603;
    *(uint8_t*)0x7fff001fedc6 = t604;
    *(uint8_t*)0x7fff001fedc5 = t605;
    *(uint8_t*)0x7fff001fedc4 = t606;
    *(uint8_t*)0x7fff001fedc3 = t607;
    *(uint8_t*)0x7fff001fedc2 = t608;
    *(uint8_t*)0x7fff001fedc1 = t609;
    *(uint64_t*)0x7fff001fedc0 = v3143;

    // 0x141ab7806: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t610;
    *(uint8_t*)0x7fff001fecb6 = t611;
    *(uint8_t*)0x7fff001fecb5 = t612;
    *(uint8_t*)0x7fff001fecb4 = t613;
    *(uint8_t*)0x7fff001fecb3 = t614;
    *(uint8_t*)0x7fff001fecb2 = t615;
    *(uint8_t*)0x7fff001fecb1 = t616;
    *(uint64_t*)0x7fff001fecb0 = v3041;

    // 0x141ab781f: mov qword ptr [rbp - 0x1c8], r8
    *(uint8_t*)0x7fff001fec6f = t617;
    *(uint8_t*)0x7fff001fec6e = t618;
    *(uint8_t*)0x7fff001fec6d = t619;
    *(uint8_t*)0x7fff001fec6c = t620;
    *(uint8_t*)0x7fff001fec6b = t621;
    *(uint8_t*)0x7fff001fec6a = t622;
    *(uint8_t*)0x7fff001fec69 = t623;
    *(uint64_t*)0x7fff001fec68 = v3283;

    // 0x141ab7839: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t624;
    *(uint8_t*)0x7fff001fede6 = t625;
    *(uint8_t*)0x7fff001fede5 = t626;
    *(uint8_t*)0x7fff001fede4 = t627;
    *(uint8_t*)0x7fff001fede3 = t628;
    *(uint8_t*)0x7fff001fede2 = t629;
    *(uint8_t*)0x7fff001fede1 = t630;
    *(uint64_t*)0x7fff001fede0 = v3045;

    // 0x141ab786c: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t631;
    *(uint8_t*)0x7fff001fec76 = t632;
    *(uint8_t*)0x7fff001fec75 = t633;
    *(uint8_t*)0x7fff001fec74 = t634;
    *(uint8_t*)0x7fff001fec73 = t635;
    *(uint8_t*)0x7fff001fec72 = t636;
    *(uint8_t*)0x7fff001fec71 = t637;
    *(uint64_t*)0x7fff001fec70 = v3376;

    // 0x141ab787b: and eax, ebx
    *(bytes<0>*)<sym> = t638;

    // 0x141ab788c: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v3420;

    // 0x141ab78a5: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v3437;

    // 0x141ab78ce: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t639;
    *(uint8_t*)0x7fff001fee06 = t640;
    *(uint8_t*)0x7fff001fee05 = t641;
    *(uint8_t*)0x7fff001fee04 = t642;
    *(uint8_t*)0x7fff001fee03 = t643;
    *(uint8_t*)0x7fff001fee02 = t644;
    *(uint8_t*)0x7fff001fee01 = t645;
    *(uint64_t*)0x7fff001fee00 = v3410;

    // 0x141ab78d5: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v2854;

    // 0x141ab78f3: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t646;
    *(uint8_t*)0x7fff001fed96 = t647;
    *(uint8_t*)0x7fff001fed95 = t648;
    *(uint8_t*)0x7fff001fed94 = t649;
    *(uint8_t*)0x7fff001fed93 = t650;
    *(uint8_t*)0x7fff001fed92 = t651;
    *(uint8_t*)0x7fff001fed91 = t652;
    *(uint64_t*)0x7fff001fed90 = v3527;

    // 0x141ab78fe: lea r10d, [r11 + 0x11]
    *(bytes<0>*)<sym> = t653;

    // 0x141ab7902: and r10d, r13d
    *(bytes<0>*)<sym> = t654;

    // 0x141ab7905: cmp r10d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t655;

    // 0x141ab7910: adc edi, 0
    *(bytes<0>*)<sym> = t656;

    // 0x141ab791c: and ebx, r13d
    *(bytes<0>*)<sym> = t657;

    // 0x141ab791f: cmp ebx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t658;

    // 0x141ab7929: mov edi, eax
    *(bytes<0>*)<sym> = t659;

    // 0x141ab792f: movzx edi, di
    *(bytes<0>*)<sym> = t660;
    *(bytes<0>*)<sym> = t661;

    // 0x141ab794a: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x30;
    *(uint8_t*)0x7fff001fec86 = 0x5a;
    *(uint8_t*)0x7fff001fec85 = 0xf1;
    *(uint8_t*)0x7fff001fec84 = 0xd2;
    *(uint8_t*)0x7fff001fec83 = 0xf2;
    *(uint8_t*)0x7fff001fec82 = 0x4c;
    *(uint8_t*)0x7fff001fec81 = 0x3b;
    *(uint64_t*)0x7fff001fec80 = v3652;

    // 0x141ab7956: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t662;
    *(uint8_t*)0x7fff001fedb6 = t663;
    *(uint8_t*)0x7fff001fedb5 = t664;
    *(uint8_t*)0x7fff001fedb4 = t665;
    *(uint8_t*)0x7fff001fedb3 = t666;
    *(uint8_t*)0x7fff001fedb2 = t667;
    *(uint8_t*)0x7fff001fedb1 = t668;
    *(uint64_t*)0x7fff001fedb0 = v3665;

    // 0x141ab795f: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t669;
    *(uint8_t*)0x7fff001fecd6 = t670;
    *(uint8_t*)0x7fff001fecd5 = t671;
    *(uint8_t*)0x7fff001fecd4 = t672;
    *(uint8_t*)0x7fff001fecd3 = t673;
    *(uint8_t*)0x7fff001fecd2 = t674;
    *(uint8_t*)0x7fff001fecd1 = t675;
    *(uint64_t*)0x7fff001fecd0 = v3678;

    // 0x141ab796e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3691;

    // 0x141ab797a: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v3704;

    // 0x141ab7989: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t676;
    *(uint8_t*)0x7fff001fecce = t677;
    *(uint8_t*)0x7fff001feccd = t678;
    *(uint8_t*)0x7fff001feccc = t679;
    *(uint8_t*)0x7fff001feccb = t680;
    *(uint8_t*)0x7fff001fecca = t681;
    *(uint8_t*)0x7fff001fecc9 = t682;
    *(uint64_t*)0x7fff001fecc8 = v3717;

    // 0x141ab7998: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3730;

    // 0x141ab79a7: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = t683;
    *(uint8_t*)0x7fff001fec66 = t684;
    *(uint8_t*)0x7fff001fec65 = t685;
    *(uint8_t*)0x7fff001fec64 = t686;
    *(uint8_t*)0x7fff001fec63 = t687;
    *(uint8_t*)0x7fff001fec62 = t688;
    *(uint8_t*)0x7fff001fec61 = t689;
    *(uint64_t*)0x7fff001fec60 = v3743;

    // 0x141ab79b6: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t690;
    *(uint8_t*)0x7fff001fec8e = t691;
    *(uint8_t*)0x7fff001fec8d = t692;
    *(uint8_t*)0x7fff001fec8c = t693;
    *(uint8_t*)0x7fff001fec8b = t694;
    *(uint8_t*)0x7fff001fec8a = t695;
    *(uint8_t*)0x7fff001fec89 = t696;
    *(uint64_t*)0x7fff001fec88 = v3756;

    // 0x141ab79c5: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3769;

    // 0x141ab79d4: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3782;

    // 0x141ab79eb: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = t697;
    *(uint8_t*)0x7fff001fec4e = t698;
    *(uint8_t*)0x7fff001fec4d = t699;
    *(uint8_t*)0x7fff001fec4c = t700;
    *(uint8_t*)0x7fff001fec4b = t701;
    *(uint8_t*)0x7fff001fec4a = t702;
    *(uint8_t*)0x7fff001fec49 = t703;
    *(uint64_t*)0x7fff001fec48 = v3797;

    // 0x141ab79fa: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t704;
    *(uint8_t*)0x7fff001fecae = t705;
    *(uint8_t*)0x7fff001fecad = t706;
    *(uint8_t*)0x7fff001fecac = t707;
    *(uint8_t*)0x7fff001fecab = t708;
    *(uint8_t*)0x7fff001fecaa = t709;
    *(uint8_t*)0x7fff001feca9 = t710;
    *(uint64_t*)0x7fff001feca8 = v3810;

    // 0x141ab7a12: mov r9d, ebx
    *(bytes<0>*)<sym> = t711;

    // 0x141ab7a23: mov r14d, ebx
    *(bytes<0>*)<sym> = t711;

    // 0x141ab7a37: cmp r14b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ab7a3d: cmp r11b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141ab7a46: mov ecx, ebx
    *(bytes<0>*)<sym> = t712;

    // 0x141ab7a83: mov qword ptr [rbp - 0x1d8], r12
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x7f;
    *(uint8_t*)0x7fff001fec5c = 0xff;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x1f;
    *(uint8_t*)0x7fff001fec59 = 0xee;
    *(uint64_t*)0x7fff001fec58 = v2673;

    // 0x141ab7ac0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ab7b06: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ab7b48: cmp r13, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ab7b66: mov r9d, esi
    *(bytes<0>*)<sym> = t713;

    // 0x141ab7b6e: and r9d, edi
    *(bytes<0>*)<sym> = t714;

    // 0x141ab7b71: lea r10d, [rsi + 0x11]
    *(bytes<0>*)<sym> = t715;

    // 0x141ab7b75: and r10d, edi
    *(bytes<0>*)<sym> = t716;

    // 0x141ab7b7b: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t717;
    *(uint8_t*)0x7fff001fedfe = t718;
    *(uint8_t*)0x7fff001fedfd = t719;
    *(uint8_t*)0x7fff001fedfc = t720;
    *(uint8_t*)0x7fff001fedfb = t721;
    *(uint8_t*)0x7fff001fedfa = t722;
    *(uint8_t*)0x7fff001fedf9 = t723;
    *(uint64_t*)0x7fff001fedf8 = v4299;

    // 0x141ab7b83: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t724;
    *(uint8_t*)0x7fff001fee26 = t725;
    *(uint8_t*)0x7fff001fee25 = t726;
    *(uint8_t*)0x7fff001fee24 = t727;
    *(uint8_t*)0x7fff001fee23 = t728;
    *(uint8_t*)0x7fff001fee22 = t729;
    *(uint8_t*)0x7fff001fee21 = t730;
    *(uint64_t*)0x7fff001fee20 = v4338;

    // 0x141ab7b87: mov r15d, r11d
    *(bytes<0>*)<sym> = t731;

    // 0x141ab7b8a: and r15d, edi
    *(bytes<0>*)<sym> = t732;

    // 0x141ab7b92: cmp r10d, r9d
    *(bytes<0>*)<sym> = t733;

    // 0x141ab7b95: mov r9d, r11d
    *(bytes<0>*)<sym> = t731;

    // 0x141ab7b98: adc r9d, 0
    *(bytes<0>*)<sym> = t734;

    // 0x141ab7ba6: and r12d, edx
    *(bytes<0>*)<sym> = t735;

    // 0x141ab7bad: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t736;
    *(uint8_t*)0x7fff001fee0e = t737;
    *(uint8_t*)0x7fff001fee0d = t738;
    *(uint8_t*)0x7fff001fee0c = t739;
    *(uint8_t*)0x7fff001fee0b = t740;
    *(uint8_t*)0x7fff001fee0a = t741;
    *(uint8_t*)0x7fff001fee09 = t742;
    *(uint64_t*)0x7fff001fee08 = v4413;

    // 0x141ab7bb1: cmp r12d, r15d
    *(bytes<0>*)<sym> = t743;

    // 0x141ab7bb4: mov r9d, esi
    *(bytes<0>*)<sym> = t744;

    // 0x141ab7bbc: movzx r9d, r9w
    *(bytes<0>*)<sym> = t745;
    *(bytes<0>*)<sym> = t746;

    // 0x141ab7bf7: lea r10d, [r11 + 0x12]
    *(bytes<0>*)<sym> = t747;

    // 0x141ab7bfb: and r10d, edi
    *(bytes<0>*)<sym> = t748;

    // 0x141ab7c00: cmp r10d, 0x12
    *(bytes<0>*)<sym> = t749;

    // 0x141ab7c0e: lea r9d, [rcx + rdi]
    *(bytes<0>*)<sym> = t750;

    // 0x141ab7c1f: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t751;

    // 0x141ab7c2a: and r12d, ecx
    *(bytes<0>*)<sym> = t752;

    // 0x141ab7c34: add r12d, r14d
    *(bytes<0>*)<sym> = t753;

    // 0x141ab7c53: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4636;

    // 0x141ab7c7e: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ab7c84: cmp r12b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141ab7c91: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4768;

    // 0x141ab7d10: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ab7d24: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v4806;

    // 0x141ab7d5e: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ab7d9d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ab7dbc: lea r9d, [rax + 0x12]
    *(bytes<0>*)<sym> = t754;

    // 0x141ab7dc5: and r9d, eax
    *(bytes<0>*)<sym> = t755;

    // 0x141ab7dca: cmp r9d, 0x12
    *(bytes<0>*)<sym> = t756;

    // 0x141ab7dd5: add edx, eax
    *(bytes<0>*)<sym> = t757;

    // 0x141ab7de4: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = t758;

    // 0x141ab7dee: and r10d, eax
    *(bytes<0>*)<sym> = t759;

    // 0x141ab7df1: add r10d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t760;

    // 0x141ab7e28: lea r15d, [r11 + 0x1024]
    *(bytes<0>*)<sym> = t761;

    // 0x141ab7e35: and r15d, r9d
    *(bytes<0>*)<sym> = t762;

    // 0x141ab7e38: cmp r15d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t763;

    // 0x141ab7e3c: mov eax, edi
    *(bytes<0>*)<sym> = t764;

    // 0x141ab7e3e: adc eax, 0
    *(bytes<0>*)<sym> = t765;

    // 0x141ab7e4a: and ecx, r9d
    *(bytes<0>*)<sym> = t766;

    // 0x141ab7e4d: cmp ecx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t767;

    // 0x141ab7e50: mov eax, r14d
    *(bytes<0>*)<sym> = t768;

    // 0x141ab7e57: movzx eax, ax
    *(bytes<0>*)<sym> = t769;
    *(bytes<0>*)<sym> = t770;

    // 0x141ab7e78: mov r8d, ecx
    *(bytes<0>*)<sym> = t771;

    // 0x141ab7e9a: cmp r10b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ab7ea1: cmp r8b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141ab7eb9: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v5530;

    // 0x141ab7ecd: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v5561;

    // 0x141ab7f75: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v5655;

    // 0x141ab7fed: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ab7ff3: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v5931;

    // 0x141ab8004: mov qword ptr [rbp - 0x100], r11
    *(uint64_t*)0x7fff001fed30 = v5958;

    // 0x141ab800f: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = t772;
    *(uint8_t*)0x7fff001fece6 = t773;
    *(uint8_t*)0x7fff001fece5 = t774;
    *(uint8_t*)0x7fff001fece4 = t775;
    *(uint8_t*)0x7fff001fece3 = t643;
    *(uint8_t*)0x7fff001fece2 = t644;
    *(uint8_t*)0x7fff001fece1 = t645;
    *(uint64_t*)0x7fff001fece0 = v5971;

    // 0x141ab8031: lea esi, [rcx + rax]
    *(bytes<0>*)<sym> = t776;

    // 0x141ab8039: and esi, ecx
    *(bytes<0>*)<sym> = t777;

    // 0x141ab803d: cmp esi, eax
    *(bytes<0>*)<sym> = t778;

    // 0x141ab8049: add eax, ecx
    *(bytes<0>*)<sym> = t779;

    // 0x141ab8058: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t780;

    // 0x141ab8061: and r8d, ecx
    *(bytes<0>*)<sym> = t781;

    // 0x141ab8070: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v6101;

    // 0x141ab8077: add r8d, r14d
    *(bytes<0>*)<sym> = t782;

    // 0x141ab80a8: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v6166;

    // 0x141ab80b9: mov dword ptr [rbp - 0xe0], ecx
    *(uint32_t*)0x7fff001fed50 = 0x54f;

    // 0x141ab8156: mov qword ptr [rbp - 0x140], r14
    *(uint64_t*)0x7fff001fecf0 = v6264;

    // 0x141ab819e: mov dword ptr [rbp - 0x18c], ecx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x5;
    *(uint8_t*)0x7fff001feca4 = 0x4f;
    *(uint32_t*)0x7fff001feca4 = 0x54f;

    // 0x141ab81e6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x31d9d11383af919a;

    // 0x141ab8210: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t783;
    *(uint8_t*)0x7fff001fed06 = t784;
    *(uint8_t*)0x7fff001fed05 = t785;
    *(uint8_t*)0x7fff001fed04 = t786;
    *(uint8_t*)0x7fff001fed03 = t643;
    *(uint8_t*)0x7fff001fed02 = t644;
    *(uint8_t*)0x7fff001fed01 = t645;
    *(uint64_t*)0x7fff001fed00 = v6608;

    // 0x141ab8217: mov qword ptr [rbp - 0x118], r15
    *(uint64_t*)0x7fff001fed18 = v6581;

    // 0x141ab8243: lea esi, [rcx + rax]
    *(bytes<0>*)<sym> = t787;

    // 0x141ab8246: and esi, r9d
    *(bytes<0>*)<sym> = t788;

    // 0x141ab824b: cmp esi, eax
    *(bytes<0>*)<sym> = t789;

    // 0x141ab8254: add edx, ecx
    *(bytes<0>*)<sym> = t790;

    // 0x141ab8265: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = t791;

    // 0x141ab826e: and edx, ecx
    *(bytes<0>*)<sym> = t792;

    // 0x141ab8270: add edx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t793;

    // 0x141ab8337: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v6992;

    // 0x141ab837e: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v7072;

    // 0x141ab838f: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v7094;

    // 0x141ab839b: mov qword ptr [rbp - 0x128], r9
    *(uint64_t*)0x7fff001fed08 = v7112;

    // 0x141ab83ad: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v7139;

    // 0x141ab84a2: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xacb7c3ecbda67e11;

    // 0x141ab84ac: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v7410;

    // 0x141ab84ee: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x6c27807a7d3a5062;

    // 0x141ab84f7: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v7500;

    // 0x141ab8537: cmp r8, rax
    *(bytes<0>*)<sym> = 0x8332a4d4490497f0;

    // 0x141ab8542: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v7585;

    // 0x141ab8563: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t794;
    *(uint8_t*)0x7fff001fee26 = t795;
    *(uint8_t*)0x7fff001fee25 = t796;
    *(uint8_t*)0x7fff001fee24 = t797;
    *(uint8_t*)0x7fff001fee23 = t798;
    *(uint8_t*)0x7fff001fee22 = t799;
    *(uint8_t*)0x7fff001fee21 = t800;
    *(uint64_t*)0x7fff001fee20 = v7639;

    // 0x141ab85ac: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x2;
    *(uint64_t*)0x7fff001fec78 = v7707;

    // 0x141ab85fe: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t801;
    *(uint8_t*)0x7fff001fee0e = t802;
    *(uint8_t*)0x7fff001fee0d = t803;
    *(uint8_t*)0x7fff001fee0c = t804;
    *(uint8_t*)0x7fff001fee0b = t805;
    *(uint8_t*)0x7fff001fee0a = t806;
    *(uint8_t*)0x7fff001fee09 = t807;
    *(uint64_t*)0x7fff001fee08 = v7809;

    // 0x141ab8608: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7830;

    // 0x141ab8691: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v6663;

    // 0x141ab86dd: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8076;

    // 0x141ab86e5: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v8091;

    // 0x141ab86f4: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8108;

    // 0x141ab8706: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v8127;

    // 0x141ab88e9: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8659;

    // 0x141ab8a17: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v8998;

    // 0x141ab8a29: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v9013;

    // 0x141ab8a34: mov qword ptr [rcx + r14], rax
    *(uint64_t*)0x7fff001feda0 = v9013;

    // 0x141ab8a3c: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v9039;

    // 0x141ab8a43: mov qword ptr [rsi + r14], rax
    *(uint64_t*)0x7fff001feda0 = v9039;

    // 0x141ab8a7f: mov word ptr [rdi + r14], r8w
    *(uint16_t*)0x7fff001feda0 = 0x21b2;

    // 0x141ab8c47: mov qword ptr [rbp - 0x150], r9
    *(uint64_t*)0x7fff001fece0 = v9653;

    // 0x141ab8c8d: mov qword ptr [r11 + r14], rcx
    *(uint64_t*)0x7fff001feda0 = v9737;

    // 0x141ab8ca5: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xaa72859fa103c13b;

    // 0x141ab8cb6: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v9784;

    // 0x141ab8cc5: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v9808;

    // 0x141ab8ce3: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v9840;

    // 0x141ab8d0f: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fed00 = v9871;

    // 0x141ab8d2d: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ab8d35: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ab8d6e: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ab8d86: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ab8d8f: test ebx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ab8e15: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v10298;

    // 0x141ab8e6d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x490b416da7f610db;

    // 0x141ab8eaf: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa8b6fc7de652a930;

    // 0x141ab8ef0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbc29399bd7f161b6;

    // 0x141ab8ef9: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x141ab8f5a: mov dword ptr [rbp - 0xc8], r11d
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x141ab8fed: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v10845;

    // 0x141ab903c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ab9070: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v11006;

    // 0x141ab907e: mov qword ptr [rbp - 0x138], r10
    *(uint64_t*)0x7fff001fecf8 = v11035;

    // 0x141ab908b: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v10865;

    // 0x141ab91e5: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v11432;

    // 0x141ab9234: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9e99cc8b3b422295;

    // 0x141ab9265: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v11584;

    // 0x141ab92dc: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v11732;

    // 0x141ab9302: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v11788;

    // 0x141ab934b: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v11875;

    // 0x141ab939d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe5d3e0021988aa09;

    // 0x141ab93a4: mov qword ptr [rbp - 0x120], r10
    *(uint64_t*)0x7fff001fed10 = v11988;

    // 0x141ab93da: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v12043;

    // 0x141ab94eb: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2dfe4a9e6abebd50;

    // 0x141ab951c: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v12439;

    // 0x141ab952a: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v12468;

    // 0x141ab957f: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t808;
    *(uint8_t*)0x7fff001fed0e = t809;
    *(uint8_t*)0x7fff001fed0d = t810;
    *(uint8_t*)0x7fff001fed0c = t811;
    *(uint8_t*)0x7fff001fed0b = t812;
    *(uint8_t*)0x7fff001fed0a = t813;
    *(uint8_t*)0x7fff001fed09 = t814;
    *(uint64_t*)0x7fff001fed08 = v12580;

    // 0x141ab9698: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v12522;

    // 0x141ab96bd: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v12955;

    // 0x141ab96db: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v12996;

    // 0x141ab9727: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v13115;

    // 0x141ab976d: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t815;
    *(uint8_t*)0x7fff001fed6e = t816;
    *(uint8_t*)0x7fff001fed6d = t817;
    *(uint8_t*)0x7fff001fed6c = t818;
    *(uint8_t*)0x7fff001fed6b = t819;
    *(uint8_t*)0x7fff001fed6a = t820;
    *(uint8_t*)0x7fff001fed69 = t821;
    *(uint64_t*)0x7fff001fed68 = v13178;

    // 0x141ab9782: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t822;
    *(uint8_t*)0x7fff001fed7e = t823;
    *(uint8_t*)0x7fff001fed7d = t824;
    *(uint8_t*)0x7fff001fed7c = t825;
    *(uint8_t*)0x7fff001fed7b = t826;
    *(uint8_t*)0x7fff001fed7a = t827;
    *(uint8_t*)0x7fff001fed79 = t828;
    *(uint64_t*)0x7fff001fed78 = v13198;

    // 0x141ab979f: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v13221;

    // 0x141ab97ae: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t829;
    *(uint8_t*)0x7fff001fed86 = t830;
    *(uint8_t*)0x7fff001fed85 = t831;
    *(uint8_t*)0x7fff001fed84 = t832;
    *(uint8_t*)0x7fff001fed83 = t833;
    *(uint8_t*)0x7fff001fed82 = t834;
    *(uint8_t*)0x7fff001fed81 = t835;
    *(uint64_t*)0x7fff001fed80 = v13241;

    // 0x141ab97de: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t836;
    *(uint8_t*)0x7fff001fedb6 = t837;
    *(uint8_t*)0x7fff001fedb5 = t838;
    *(uint8_t*)0x7fff001fedb4 = t839;
    *(uint8_t*)0x7fff001fedb3 = t840;
    *(uint8_t*)0x7fff001fedb2 = t841;
    *(uint8_t*)0x7fff001fedb1 = t842;
    *(uint64_t*)0x7fff001fedb0 = v13278;

    // 0x141ab97eb: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v13299;

    // 0x141ab9807: cmp esi, eax
    *(bytes<0>*)<sym> = 0xffffff69;

    // 0x141ab980c: cmp eax, dword ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ab981b: cmp eax, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ab9830: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v13389;

    // 0x141ab98fd: mov dword ptr [rbp - 0xe8], r8d
    *(uint32_t*)0x7fff001fed48 = 0x1fb6dc24;

    // 0x141ab991f: mov qword ptr [rbp - 0x148], r13
    *(uint64_t*)0x7fff001fece8 = v13587;

    // 0x141ab992f: mov dword ptr [rbp - 0x94], esi
    *(uint32_t*)0x7fff001fed9c = 0x3b6dc24;

    // 0x141ab9947: mov dword ptr [rbp - 0x140], eax
    *(uint32_t*)0x7fff001fecf0 = 0x1236;

    // 0x141ab99df: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ab99e5: cmp eax, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ab99fc: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0xffcb0000;

    // 0x141ab9a07: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x10d0000;

    // 0x141ab9a9b: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t843;
    *(uint8_t*)0x7fff001fed4e = t844;
    *(uint8_t*)0x7fff001fed4d = t845;
    *(uint8_t*)0x7fff001fed4c = t846;
    *(uint8_t*)0x7fff001fed4b = t847;
    *(uint8_t*)0x7fff001fed4a = t848;
    *(uint8_t*)0x7fff001fed49 = t849;
    *(uint64_t*)0x7fff001fed48 = v14301;

    // 0x141ab9aaa: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v14322;

    // 0x141ab9b08: lea r8d, [rcx + 0x14]
    *(bytes<0>*)<sym> = t850;

    // 0x141ab9b11: and r8d, ecx
    *(bytes<0>*)<sym> = t851;

    // 0x141ab9b16: cmp r8d, 0x14
    *(bytes<0>*)<sym> = t852;

    // 0x141ab9b28: add r8d, edi
    *(bytes<0>*)<sym> = t853;

    // 0x141ab9b38: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t854;

    // 0x141ab9b43: and r9d, edi
    *(bytes<0>*)<sym> = t855;

    // 0x141ab9b46: add r9d, dword ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = t856;

    // 0x141ab9b61: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t857;
    *(uint8_t*)0x7fff001fed56 = t858;
    *(uint8_t*)0x7fff001fed55 = t859;
    *(uint8_t*)0x7fff001fed54 = t860;
    *(uint8_t*)0x7fff001fed53 = t861;
    *(uint8_t*)0x7fff001fed52 = t862;
    *(uint8_t*)0x7fff001fed51 = t863;
    *(uint64_t*)0x7fff001fed50 = v14513;

    // 0x141ab9b9e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v14620;

    // 0x141ab9ba9: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = t864;
    *(uint8_t*)0x7fff001fecd6 = t865;
    *(uint8_t*)0x7fff001fecd5 = t866;
    *(uint8_t*)0x7fff001fecd4 = t867;
    *(uint8_t*)0x7fff001fecd3 = t868;
    *(uint8_t*)0x7fff001fecd2 = t869;
    *(uint8_t*)0x7fff001fecd1 = t870;
    *(uint64_t*)0x7fff001fecd0 = v14642;

    // 0x141ab9bdb: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v14701;

    // 0x141ab9bf8: movzx edx, dl
    *(bytes<0>*)<sym> = t871;
    *(bytes<0>*)<sym> = t872;

    // 0x141ab9c1b: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v14778;

    // 0x141ab9c98: mov qword ptr [rbp - 0xf8], r13
    *(uint64_t*)0x7fff001fed38 = v14618;

    // 0x141ab9d28: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v15098;

    // 0x141ab9e6a: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t873;
    *(uint8_t*)0x7fff001fed8e = t874;
    *(uint8_t*)0x7fff001fed8d = t875;
    *(uint8_t*)0x7fff001fed8c = t876;
    *(uint8_t*)0x7fff001fed8b = t877;
    *(uint8_t*)0x7fff001fed8a = t878;
    *(uint8_t*)0x7fff001fed89 = t879;
    *(uint64_t*)0x7fff001fed88 = v15519;

    // 0x141ab9f29: add eax, edx
    *(bytes<0>*)<sym> = t880;

    // 0x141ab9f40: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t881;
    *(uint8_t*)0x7fff001fedde = t882;
    *(uint8_t*)0x7fff001feddd = t883;
    *(uint8_t*)0x7fff001feddc = t884;
    *(uint8_t*)0x7fff001feddb = t885;
    *(uint8_t*)0x7fff001fedda = t886;
    *(uint8_t*)0x7fff001fedd9 = t887;
    *(uint64_t*)0x7fff001fedd8 = v15739;

    // 0x141ab9f4c: mov qword ptr [rbp - 0x180], rdi
    *(uint64_t*)0x7fff001fecb0 = v15766;

    // 0x141ab9f5f: and eax, r12d
    *(bytes<0>*)<sym> = t888;

    // 0x141ab9f78: cmp r14d, eax
    *(bytes<0>*)<sym> = t889;

    // 0x141ab9f86: add r14d, r12d
    *(bytes<0>*)<sym> = t890;

    // 0x141ab9f89: add r11d, r14d
    *(bytes<0>*)<sym> = t891;

    // 0x141ab9f8c: and r13d, r11d
    *(bytes<0>*)<sym> = t892;

    // 0x141ab9f9a: add edx, dword ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = t893;

    // 0x141ab9fa3: cmp edi, r13d
    *(bytes<0>*)<sym> = t894;

    // 0x141ab9fbc: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v15914;

    // 0x141ab9fc7: mov qword ptr [rdi], r13
    *(uint8_t*)0x7fff001fee47 = 0x17;
    *(uint8_t*)0x7fff001fee46 = 0x8d;
    *(uint8_t*)0x7fff001fee45 = 0xf1;
    *(uint8_t*)0x7fff001fee44 = 0xc3;
    *(uint8_t*)0x7fff001fee43 = 0x90;
    *(uint8_t*)0x7fff001fee42 = 0x8c;
    *(uint8_t*)0x7fff001fee41 = 0xf8;
    *(uint64_t*)0x7fff001fee40 = v15914;

    // 0x141ab9fd1: mov qword ptr [rdi + 8], r13
    *(uint8_t*)0x7fff001fee4f = t895;
    *(uint8_t*)0x7fff001fee4e = t896;
    *(uint8_t*)0x7fff001fee4d = t897;
    *(uint8_t*)0x7fff001fee4c = t898;
    *(uint8_t*)0x7fff001fee4b = t899;
    *(uint8_t*)0x7fff001fee4a = t900;
    *(uint8_t*)0x7fff001fee49 = t901;
    *(uint64_t*)0x7fff001fee48 = v15940;

    // 0x141ab9fdc: mov qword ptr [rdi + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t902;
    *(uint8_t*)0x7fff001fee76 = t903;
    *(uint8_t*)0x7fff001fee75 = t904;
    *(uint8_t*)0x7fff001fee74 = t905;
    *(uint8_t*)0x7fff001fee73 = t906;
    *(uint8_t*)0x7fff001fee72 = t907;
    *(uint8_t*)0x7fff001fee71 = t908;
    *(uint64_t*)0x7fff001fee70 = v15953;

    // 0x141ab9fe7: mov qword ptr [rdi + 0x48], r10
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v15966;

    // 0x141ab9feb: mov qword ptr [rdi + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t909;
    *(uint8_t*)0x7fff001feece = t910;
    *(uint8_t*)0x7fff001feecd = t911;
    *(uint8_t*)0x7fff001feecc = t912;
    *(uint8_t*)0x7fff001feecb = t913;
    *(uint8_t*)0x7fff001feeca = t914;
    *(uint8_t*)0x7fff001feec9 = t915;
    *(uint64_t*)0x7fff001feec8 = v14945;

    // 0x141ab9ff9: mov qword ptr [rdi + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = 0x6e;
    *(uint8_t*)0x7fff001fef2e = 0x2d;
    *(uint8_t*)0x7fff001fef2d = 0xda;
    *(uint8_t*)0x7fff001fef2c = 0x51;
    *(uint8_t*)0x7fff001fef2b = 0xf8;
    *(uint8_t*)0x7fff001fef2a = 0xc1;
    *(uint8_t*)0x7fff001fef29 = 0xa6;
    *(uint64_t*)0x7fff001fef28 = v15990;

    // 0x141aba000: mov qword ptr [rdi + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v15463;

    // 0x141aba00e: mov qword ptr [rdi + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t916;
    *(uint8_t*)0x7fff001fef3e = t917;
    *(uint8_t*)0x7fff001fef3d = t918;
    *(uint8_t*)0x7fff001fef3c = t919;
    *(uint8_t*)0x7fff001fef3b = t920;
    *(uint8_t*)0x7fff001fef3a = t921;
    *(uint8_t*)0x7fff001fef39 = t922;
    *(uint64_t*)0x7fff001fef38 = v16014;

    // 0x141aba01e: test r14d, 0x3ffffff
    *(bytes<0>*)<sym> = t923;

    // 0x141aba029: and edi, r12d
    *(bytes<0>*)<sym> = t924;

    // 0x141aba02c: or edi, r11d
    *(bytes<0>*)<sym> = t925;

    // 0x141aba02f: add edi, edx
    *(bytes<0>*)<sym> = t926;

    // 0x141aba09f: mov qword ptr [r10 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t927;
    *(uint8_t*)0x7fff001fef46 = t928;
    *(uint8_t*)0x7fff001fef45 = t929;
    *(uint8_t*)0x7fff001fef44 = t930;
    *(uint8_t*)0x7fff001fef43 = t931;
    *(uint8_t*)0x7fff001fef42 = t932;
    *(uint8_t*)0x7fff001fef41 = t933;
    *(uint64_t*)0x7fff001fef40 = v16236;

    // 0x141aba179: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v16399;

    // 0x141aba1b1: mov qword ptr [r10 + 0x108], r13
    *(uint8_t*)0x7fff001fef4f = 0xd1;
    *(uint8_t*)0x7fff001fef4e = 0xd;
    *(uint8_t*)0x7fff001fef4d = 0xcb;
    *(uint8_t*)0x7fff001fef4c = 0x7e;
    *(uint8_t*)0x7fff001fef4b = 0x25;
    *(uint8_t*)0x7fff001fef4a = 0x82;
    *(uint8_t*)0x7fff001fef49 = 0x1;
    *(uint64_t*)0x7fff001fef48 = v16472;

    // 0x141aba24d: mov qword ptr [r10 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x78;
    *(uint8_t*)0x7fff001fef6e = 0x7d;
    *(uint8_t*)0x7fff001fef6d = 0x4e;
    *(uint8_t*)0x7fff001fef6c = 0x96;
    *(uint8_t*)0x7fff001fef6b = 0x96;
    *(uint8_t*)0x7fff001fef6a = 0x7;
    *(uint8_t*)0x7fff001fef69 = 0x8f;
    *(uint64_t*)0x7fff001fef68 = v16685;

    // 0x141aba2d9: mov qword ptr [r10 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t934;
    *(uint8_t*)0x7fff001fef96 = t935;
    *(uint8_t*)0x7fff001fef95 = t936;
    *(uint8_t*)0x7fff001fef94 = t937;
    *(uint8_t*)0x7fff001fef93 = t938;
    *(uint8_t*)0x7fff001fef92 = t939;
    *(uint8_t*)0x7fff001fef91 = t940;
    *(uint64_t*)0x7fff001fef90 = v16807;

    // 0x141aba333: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t941;
    *(uint8_t*)0x7fff001fefb6 = t942;
    *(uint8_t*)0x7fff001fefb5 = t943;
    *(uint8_t*)0x7fff001fefb4 = t944;
    *(uint8_t*)0x7fff001fefb3 = t945;
    *(uint8_t*)0x7fff001fefb2 = t946;
    *(uint8_t*)0x7fff001fefb1 = t947;
    *(uint64_t*)0x7fff001fefb0 = v16934;

    // 0x141aba40f: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xc8;
    *(uint8_t*)0x7fff001fefde = 0xa7;
    *(uint8_t*)0x7fff001fefdd = 0x5e;
    *(uint8_t*)0x7fff001fefdc = 0xd6;
    *(uint8_t*)0x7fff001fefdb = 0xe0;
    *(uint8_t*)0x7fff001fefda = 0xcf;
    *(uint8_t*)0x7fff001fefd9 = 0xbc;
    *(uint64_t*)0x7fff001fefd8 = v17195;

    // 0x141b8bac3: push rbp
    *(uint8_t*)0x7fff001fee37 = t948;
    *(uint8_t*)0x7fff001fee36 = t949;
    *(uint8_t*)0x7fff001fee35 = t950;
    *(uint8_t*)0x7fff001fee34 = t951;
    *(uint8_t*)0x7fff001fee33 = t952;
    *(uint8_t*)0x7fff001fee32 = t953;
    *(uint8_t*)0x7fff001fee31 = t954;
    *(uint64_t*)0x7fff001fee30 = v17428;

    // 0x141b8bade: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v17457;

    // 0x141b8bb05: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v17483;

    // 0x141b8bb8d: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v17553;

    // 0x141b8bbb9: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v17684;

    // 0x141b8bbc4: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x2c;
    *(uint8_t*)0x7fff001fed06 = 0xb1;
    *(uint8_t*)0x7fff001fed05 = 0x17;
    *(uint8_t*)0x7fff001fed04 = 0x38;
    *(uint8_t*)0x7fff001fed03 = 0xec;
    *(uint8_t*)0x7fff001fed02 = 0x9e;
    *(uint8_t*)0x7fff001fed01 = 0x8b;
    *(uint64_t*)0x7fff001fed00 = v17613;

    // 0x141b8bc26: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b8bc33: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v17832;

    // 0x141b8bc4c: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x3680bb9004021cfb;

    // 0x141b8bc60: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x3680bb9004021cfc;

    // 0x141b8bc6b: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v17455;

    // 0x141b8bc75: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v17907;

    // 0x141b8bc8c: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x10;
    *(uint8_t*)0x7fff001fedd6 = 0x11;
    *(uint8_t*)0x7fff001fedd5 = 0x80;
    *(uint8_t*)0x7fff001fedd4 = 0x3e;
    *(uint8_t*)0x7fff001fedd3 = 0x99;
    *(uint8_t*)0x7fff001fedd2 = 0x93;
    *(uint8_t*)0x7fff001fedd1 = 0xc6;
    *(uint64_t*)0x7fff001fedd0 = v17962;

    // 0x141b8bc9c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe60563b3f5b68ac2;

    // 0x141b8bca2: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v17998;

    // 0x141b8bcab: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t955;
    *(uint8_t*)0x7fff001fecf6 = t956;
    *(uint8_t*)0x7fff001fecf5 = t957;
    *(uint8_t*)0x7fff001fecf4 = t958;
    *(uint8_t*)0x7fff001fecf3 = t959;
    *(uint8_t*)0x7fff001fecf2 = t960;
    *(uint8_t*)0x7fff001fecf1 = t961;
    *(uint64_t*)0x7fff001fecf0 = v18011;

    // 0x141b8bd31: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t962;
    *(uint8_t*)0x7fff001feda6 = t963;
    *(uint8_t*)0x7fff001feda5 = t964;
    *(uint8_t*)0x7fff001feda4 = t965;
    *(uint8_t*)0x7fff001feda3 = t966;
    *(uint8_t*)0x7fff001feda2 = t967;
    *(uint8_t*)0x7fff001feda1 = t968;
    *(uint64_t*)0x7fff001feda0 = v18147;

    // 0x141b8bd45: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t969;
    *(uint8_t*)0x7fff001fed9e = t970;
    *(uint8_t*)0x7fff001fed9d = t971;
    *(uint8_t*)0x7fff001fed9c = t972;
    *(uint8_t*)0x7fff001fed9b = t973;
    *(uint8_t*)0x7fff001fed9a = t974;
    *(uint8_t*)0x7fff001fed99 = t975;
    *(uint64_t*)0x7fff001fed98 = v18089;

    // 0x141b8bd6e: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t976;
    *(uint8_t*)0x7fff001fed16 = t977;
    *(uint8_t*)0x7fff001fed15 = t978;
    *(uint8_t*)0x7fff001fed14 = t979;
    *(uint8_t*)0x7fff001fed13 = t980;
    *(uint8_t*)0x7fff001fed12 = t981;
    *(uint8_t*)0x7fff001fed11 = t982;
    *(uint64_t*)0x7fff001fed10 = v18083;

    // 0x141b8bda7: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = t983;
    *(uint8_t*)0x7fff001fed2e = t984;
    *(uint8_t*)0x7fff001fed2d = t985;
    *(uint8_t*)0x7fff001fed2c = t986;
    *(uint8_t*)0x7fff001fed2b = t987;
    *(uint8_t*)0x7fff001fed2a = t988;
    *(uint8_t*)0x7fff001fed29 = t989;
    *(uint64_t*)0x7fff001fed28 = v18287;

    // 0x141b8bdc5: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t990;
    *(uint8_t*)0x7fff001fedae = t991;
    *(uint8_t*)0x7fff001fedad = t992;
    *(uint8_t*)0x7fff001fedac = t993;
    *(uint8_t*)0x7fff001fedab = t994;
    *(uint8_t*)0x7fff001fedaa = t995;
    *(uint8_t*)0x7fff001feda9 = t996;
    *(uint64_t*)0x7fff001feda8 = v18325;

    // 0x141b8bdf3: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0xc8;
    *(uint8_t*)0x7fff001fee06 = 0xa7;
    *(uint8_t*)0x7fff001fee05 = 0x5e;
    *(uint8_t*)0x7fff001fee04 = 0xd6;
    *(uint8_t*)0x7fff001fee03 = 0xe0;
    *(uint8_t*)0x7fff001fee02 = 0xcf;
    *(uint8_t*)0x7fff001fee01 = 0xbc;
    *(uint64_t*)0x7fff001fee00 = v17470;

    // 0x141b8bdff: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t997;
    *(uint8_t*)0x7fff001fed7e = t998;
    *(uint8_t*)0x7fff001fed7d = t999;
    *(uint8_t*)0x7fff001fed7c = t1000;
    *(uint8_t*)0x7fff001fed7b = t1001;
    *(uint8_t*)0x7fff001fed7a = t1002;
    *(uint8_t*)0x7fff001fed79 = t1003;
    *(uint64_t*)0x7fff001fed78 = v18382;

    // 0x141b8be0f: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = t1004;
    *(uint8_t*)0x7fff001fecde = t1005;
    *(uint8_t*)0x7fff001fecdd = t1006;
    *(uint8_t*)0x7fff001fecdc = t1007;
    *(uint8_t*)0x7fff001fecdb = t1008;
    *(uint8_t*)0x7fff001fecda = t1009;
    *(uint8_t*)0x7fff001fecd9 = t1010;
    *(uint64_t*)0x7fff001fecd8 = v18401;

    // 0x141b8be2f: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v18431;

    // 0x141b8be38: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v18446;

    // 0x141b8be4f: cmp rcx, rsi
    *(bytes<0>*)<sym> = v18469;

    // 0x141b8be52: adc edi, 0
    *(bytes<0>*)<sym> = t1011;

    // 0x141b8be55: cmp rcx, 1
    *(bytes<0>*)<sym> = t1012;

    // 0x141b8be5c: sbb r9d, -1
    *(bytes<0>*)<sym> = t1013;

    // 0x141b8be84: dec r9d
    *(bytes<0>*)<sym> = t1014;

    // 0x141b8be87: shr r9d, 0x1a
    *(bytes<0>*)<sym> = t1015;

    // 0x141b8be8b: and r9d, 1
    *(bytes<0>*)<sym> = t1016;

    // 0x141b8be93: mov ebx, esi
    *(bytes<0>*)<sym> = t1017;

    // 0x141b8bf1e: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v16815;

    // 0x141b8c029: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x98;
    *(uint8_t*)0x7fff001fed26 = 0xb;
    *(uint8_t*)0x7fff001fed25 = 0xbc;
    *(uint8_t*)0x7fff001fed24 = 0x56;
    *(uint8_t*)0x7fff001fed23 = 0x59;
    *(uint8_t*)0x7fff001fed22 = 0x40;
    *(uint8_t*)0x7fff001fed21 = 0xac;
    *(uint64_t*)0x7fff001fed20 = v18969;

    // 0x141b8c048: movzx esi, sil
    *(bytes<0>*)<sym> = t1018;
    *(bytes<0>*)<sym> = t1019;

    // 0x141b8c04e: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v17892;

    // 0x141b8c052: and edi, r8d
    *(bytes<0>*)<sym> = t1020;

    // 0x141b8c058: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t1021;
    *(uint8_t*)0x7fff001fedce = t1022;
    *(uint8_t*)0x7fff001fedcd = t1023;
    *(uint8_t*)0x7fff001fedcc = t1024;
    *(uint8_t*)0x7fff001fedcb = t1025;
    *(uint8_t*)0x7fff001fedca = t1026;
    *(uint8_t*)0x7fff001fedc9 = t1027;
    *(uint64_t*)0x7fff001fedc8 = v19121;

    // 0x141b8c0a9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7e1c7371ed93dddc;

    // 0x141b8c0ba: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v19242;

    // 0x141b8c0c8: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v19264;

    // 0x141b8c0eb: or ebx, r11d
    *(bytes<0>*)<sym> = t1028;

    // 0x141b8c0f1: and ecx, ebx
    *(bytes<0>*)<sym> = t1029;

    // 0x141b8c0f3: movzx ecx, cl
    *(bytes<0>*)<sym> = t1030;
    *(bytes<0>*)<sym> = t1031;

    // 0x141b8c0f9: movzx esi, sil
    *(bytes<0>*)<sym> = t1032;
    *(bytes<0>*)<sym> = t1033;

    // 0x141b8c100: and esi, ecx
    *(bytes<0>*)<sym> = t1034;

    // 0x141b8c102: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v19279;

    // 0x141b8c15a: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t1035;
    *(uint8_t*)0x7fff001fecce = t1036;
    *(uint8_t*)0x7fff001feccd = t1037;
    *(uint8_t*)0x7fff001feccc = t1038;
    *(uint8_t*)0x7fff001feccb = t1039;
    *(uint8_t*)0x7fff001fecca = t1040;
    *(uint8_t*)0x7fff001fecc9 = t1041;
    *(uint64_t*)0x7fff001fecc8 = v19427;

    // 0x141b8c169: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t1042;
    *(uint8_t*)0x7fff001fecc6 = t1043;
    *(uint8_t*)0x7fff001fecc5 = t1044;
    *(uint8_t*)0x7fff001fecc4 = t1045;
    *(uint8_t*)0x7fff001fecc3 = t1046;
    *(uint8_t*)0x7fff001fecc2 = t1047;
    *(uint8_t*)0x7fff001fecc1 = t1048;
    *(uint64_t*)0x7fff001fecc0 = v19442;

    // 0x141b8c174: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x17;
    *(uint8_t*)0x7fff001fed36 = 0x8d;
    *(uint8_t*)0x7fff001fed35 = 0xf1;
    *(uint8_t*)0x7fff001fed34 = 0xc3;
    *(uint8_t*)0x7fff001fed33 = 0x90;
    *(uint8_t*)0x7fff001fed32 = 0x8c;
    *(uint8_t*)0x7fff001fed31 = 0xf8;
    *(uint64_t*)0x7fff001fed30 = v19457;

    // 0x141b8c17f: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t1049;
    *(uint8_t*)0x7fff001fed56 = t1050;
    *(uint8_t*)0x7fff001fed55 = t1051;
    *(uint8_t*)0x7fff001fed54 = t1052;
    *(uint8_t*)0x7fff001fed53 = t1053;
    *(uint8_t*)0x7fff001fed52 = t1054;
    *(uint8_t*)0x7fff001fed51 = t1055;
    *(uint64_t*)0x7fff001fed50 = v19470;

    // 0x141b8c191: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t1056;
    *(uint8_t*)0x7fff001fed96 = t1057;
    *(uint8_t*)0x7fff001fed95 = t1058;
    *(uint8_t*)0x7fff001fed94 = t1059;
    *(uint8_t*)0x7fff001fed93 = t1060;
    *(uint8_t*)0x7fff001fed92 = t1061;
    *(uint8_t*)0x7fff001fed91 = t1062;
    *(uint64_t*)0x7fff001fed90 = v19485;

    // 0x141b8c19f: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v19498;

    // 0x141b8c1ad: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x6e;
    *(uint8_t*)0x7fff001fed1e = 0x2d;
    *(uint8_t*)0x7fff001fed1d = 0xda;
    *(uint8_t*)0x7fff001fed1c = 0x51;
    *(uint8_t*)0x7fff001fed1b = 0xf8;
    *(uint8_t*)0x7fff001fed1a = 0xc1;
    *(uint8_t*)0x7fff001fed19 = 0xa6;
    *(uint64_t*)0x7fff001fed18 = v19511;

    // 0x141b8c1bb: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x78;
    *(uint8_t*)0x7fff001fece6 = 0x7d;
    *(uint8_t*)0x7fff001fece5 = 0x4e;
    *(uint8_t*)0x7fff001fece4 = 0x96;
    *(uint8_t*)0x7fff001fece3 = 0x96;
    *(uint8_t*)0x7fff001fece2 = 0x7;
    *(uint8_t*)0x7fff001fece1 = 0x8f;
    *(uint64_t*)0x7fff001fece0 = v19524;

    // 0x141b8c1d0: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t1063;
    *(uint8_t*)0x7fff001fecd6 = t1064;
    *(uint8_t*)0x7fff001fecd5 = t1065;
    *(uint8_t*)0x7fff001fecd4 = t1066;
    *(uint8_t*)0x7fff001fecd3 = t1067;
    *(uint8_t*)0x7fff001fecd2 = t1068;
    *(uint8_t*)0x7fff001fecd1 = t1069;
    *(uint64_t*)0x7fff001fecd0 = v19539;

    // 0x141b8c1e9: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v19556;

    // 0x141b8c23f: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v19650;

    // 0x141b8c256: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t1070;
    *(uint8_t*)0x7fff001fedb6 = t1071;
    *(uint8_t*)0x7fff001fedb5 = t1072;
    *(uint8_t*)0x7fff001fedb4 = t1073;
    *(uint8_t*)0x7fff001fedb3 = t1074;
    *(uint8_t*)0x7fff001fedb2 = t1075;
    *(uint8_t*)0x7fff001fedb1 = t1076;
    *(uint64_t*)0x7fff001fedb0 = v19667;

    // 0x141b8c26b: cmp rax, 0x12
    *(bytes<0>*)<sym> = t1077;

    // 0x141b8c26f: mov ecx, edx
    *(bytes<0>*)<sym> = t1078;

    // 0x141b8c274: adc ecx, 0
    *(bytes<0>*)<sym> = t1079;

    // 0x141b8c2e1: mov byte ptr [rdx + rcx], al
    *(uint8_t*)0x6000000003e2 = 0x0;

    // 0x141b8c2e7: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t1080;
    *(uint8_t*)0x7fff001fee16 = t1081;
    *(uint8_t*)0x7fff001fee15 = t1082;
    *(uint8_t*)0x7fff001fee14 = t1083;
    *(uint8_t*)0x7fff001fee13 = t1084;
    *(uint8_t*)0x7fff001fee12 = t1085;
    *(uint8_t*)0x7fff001fee11 = t1086;
    *(uint64_t*)0x7fff001fee10 = v19696;

    // 0x141b8c2f2: cmp rax, 0x10
    *(bytes<0>*)<sym> = t1087;

    // 0x141b8c2f6: mov ecx, ebx
    *(bytes<0>*)<sym> = t1088;

    // 0x141b8c2f8: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t1089;
    *(uint8_t*)0x7fff001fedee = t1090;
    *(uint8_t*)0x7fff001feded = t1091;
    *(uint8_t*)0x7fff001fedec = t1092;
    *(uint8_t*)0x7fff001fedeb = t1093;
    *(uint8_t*)0x7fff001fedea = t1094;
    *(uint8_t*)0x7fff001fede9 = t1095;
    *(uint64_t*)0x7fff001fede8 = v19716;

    // 0x141b8c2fc: adc ecx, 0
    *(bytes<0>*)<sym> = t1096;

    // 0x141b8c324: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x1f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xe9;
    *(uint64_t*)0x7fff001fee20 = v19799;

    // 0x141b8c342: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x60;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x4;
    *(uint64_t*)0x7fff001fee08 = v19787;

    // 0x141b8c353: mov word ptr [rdx + rcx], ax
    *(uint8_t*)0x6000000003e1 = 0x0;
    *(uint8_t*)0x6000000003e0 = 0x0;
    *(uint16_t*)0x6000000003e0 = 0x0;

    // 0x141b8c363: cmp rcx, rax
    *(bytes<0>*)<sym> = t1097;

    // 0x141b8c366: mov eax, ebx
    *(bytes<0>*)<sym> = t1088;

    // 0x141b8c368: adc eax, 0
    *(bytes<0>*)<sym> = t1098;

    // 0x141b8c37b: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v19768;

    // 0x141b8c3ee: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0xc6;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb0;
    *(uint64_t*)0x7fff001fed68 = v20139;

    // 0x141b8c3fc: mov dword ptr [rbp - 0xb0], edx
    *(uint32_t*)0x7fff001fed80 = 0x14;

    // 0x141b8c41f: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v20247;

    // 0x141b8c426: mov dword ptr [rbp - 0x18], edx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0xf;
    *(uint32_t*)0x7fff001fee18 = 0xffb;

    // 0x141b8c42c: cmp bx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b8c441: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x14;

    // 0x141b8c456: cmp r11w, cx
    *(bytes<0>*)<sym> = 0xfff8;

    // 0x141b8c493: cmp word ptr [rbp - 0x18], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b8c49c: test r14d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b8c4b5: cmp r10d, edi
    *(bytes<0>*)<sym> = 0xfffffffb;

    // 0x141b8c4bc: test r12d, 0xfff
    *(bytes<0>*)<sym> = 0xffb;

    // 0x141b8c4eb: cmp si, r10w
    *(bytes<0>*)<sym> = 0xc80;

    // 0x141b8c545: mov dword ptr [rcx + r13], eax
    *(uint8_t*)0x6000000003e7 = 0x74;
    *(uint8_t*)0x6000000003e6 = 0xee;
    *(uint8_t*)0x6000000003e5 = 0x62;
    *(uint8_t*)0x6000000003e4 = 0x98;
    *(uint32_t*)0x6000000003e4 = 0x74ee6298;

    // 0x141b8c562: cmp rcx, rax
    *(bytes<0>*)<sym> = t1099;

    // 0x141b8c569: adc eax, 0
    *(bytes<0>*)<sym> = t1100;

    // 0x141b8c5fa: cmp di, cx
    *(bytes<0>*)<sym> = 0xffec;

    // 0x141b8c614: cmp dx, cx
    *(bytes<0>*)<sym> = 0xe2c;

    // 0x141b8c630: cmp ax, dx
    *(bytes<0>*)<sym> = 0xfff8;

    // 0x141b8c65b: cmp r11w, r9w
    *(bytes<0>*)<sym> = 0xf005;

    // 0x141b8c662: test ebx, 0xfff
    *(bytes<0>*)<sym> = 0xffb;

    // 0x141b8c686: cmp r15w, dx
    *(bytes<0>*)<sym> = 0xc80;

    // 0x141b8c695: cmp dx, r9w
    *(bytes<0>*)<sym> = 0xf1c4;

    // 0x141b8c6d9: mov dword ptr [rcx + r14], eax
    *(uint8_t*)0x6000000003eb = 0x74;
    *(uint8_t*)0x6000000003ea = 0xee;
    *(uint8_t*)0x6000000003e9 = 0x62;
    *(uint8_t*)0x6000000003e8 = 0x98;
    *(uint32_t*)0x6000000003e8 = 0x74ee6298;

    // 0x141b8c6f4: cmp rax, qword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t1101;

    // 0x141b8c6fc: adc ecx, 0
    *(bytes<0>*)<sym> = t1102;

    // 0x141b8c77c: cmp word ptr [rbp - 0xb0], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b8c79c: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x14;

    // 0x141b8c7b3: cmp di, si
    *(bytes<0>*)<sym> = 0xfff8;

    // 0x141b8c7e7: cmp word ptr [rbp - 0x18], r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b8c7f0: test r9d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b8c803: test r12d, 0xfff
    *(bytes<0>*)<sym> = 0xffb;

    // 0x141b8c810: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0xfffffffb;

    // 0x141b8c82c: cmp r15w, r11w
    *(bytes<0>*)<sym> = 0xc80;

    // 0x141b8c879: mov dword ptr [rcx + r10], eax
    *(uint8_t*)0x6000000003ef = 0x74;
    *(uint8_t*)0x6000000003ee = 0xee;
    *(uint8_t*)0x6000000003ed = 0x62;
    *(uint8_t*)0x6000000003ec = 0x98;
    *(uint32_t*)0x6000000003ec = 0x74ee6298;

    // 0x141b8c8f3: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v21984;

    // 0x141b8c913: mov dword ptr [rbp - 0x14], esi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x141b8c91c: mov dword ptr [rbp - 0x78], esi
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x141b8c92a: mov dword ptr [rbp - 0xb8], esi
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x141b8c940: cmp sil, dil
    *(bytes<0>*)<sym> = 0xef;

    // 0x141b8c94e: cmp bl, dl
    *(bytes<0>*)<sym> = 0x2;

    // 0x141b8c954: cmp bl, 0x17
    *(bytes<0>*)<sym> = 0xf1;

    // 0x141b8c975: mov byte ptr [rcx + rax], dil
    *(uint8_t*)0x6000000003f0 = 0xe6;

    // 0x141b8c9c8: cmp rcx, qword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t1103;

    // 0x141b8c9d0: adc r9d, 0
    *(bytes<0>*)<sym> = t1104;

    // 0x141b8cab4: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v22385;

    // 0x141b8cb33: setne byte ptr [rcx + rax]
    *(uint8_t*)0x6000000003f1 = 0x0;

    // 0x141b8cc94: cmp rbx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b8cc9e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b8ccd9: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x6000000003ff = t1105;
    *(uint8_t*)0x6000000003fe = t1106;
    *(uint8_t*)0x6000000003fd = t1107;
    *(uint8_t*)0x6000000003fc = t1108;
    *(uint8_t*)0x6000000003fb = t1109;
    *(uint8_t*)0x6000000003fa = t1110;
    *(uint8_t*)0x6000000003f9 = t1111;
    *(uint64_t*)0x6000000003f8 = v23186;

    // 0x141b8cd0f: imul ecx, dword ptr [rbp - 0xa0], 0xc45d59
    *(bytes<0>*)<sym> = t1112;

    // 0x141b8cd1d: mov dword ptr [r8 + rsi], ecx
    *(uint8_t*)0x600000000403 = t1113;
    *(uint8_t*)0x600000000402 = t1114;
    *(uint8_t*)0x600000000401 = t1115;
    *(uint8_t*)0x600000000400 = t1116;
    *(uint32_t*)0x600000000400 = v23255;
```
