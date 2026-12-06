# Devirtualized pseudocode — chain bdll_1803a84ca

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a84ca` |
| seed | `0x651585a5b563011c` |
| insns_emulated | `4025` |
| expected_insns | `5679` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf8d9d311a5808834` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1613 |
| raw mem_writes | 6195 |
| stmts after lifting | 3426 |
| constant-only writes before fold | 1588 |
| constant-only writes after fold  | 1588 |
| byte-stores coalesced | 173 |
| stmts killed by DCE | 1046 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf8d9d311a5808836
```

## CSE common sub-expressions

```
    t1 = (0x10 + v2877)
    t2 = (v2877 >> 0x2a)
    t3 = (v2879 & v2888)
    t4 = zext<?>(v2905)
    t5 = (v2906 << 0x2a)
    t6 = (v2890 - v2923)
    t7 = (v2925 + v2916)
    t8 = (v2971 * v2952)
    t9 = (v2973 + v2914)
   t10 = (v2987 ^ v2985)
   t11 = (v2989 * v2985)
   t12 = (v3000 >> 0x3c)
   t13 = (v3009 >> 0x20)
   t14 = (v3011 >> (zext<64>(extract<7:0>(v3002)) & 0x3f))
   t15 = (v3027 ^ v3025)
   t16 = (v3029 * v3025)
   t17 = (v3040 >> 0x3c)
   t18 = (v3049 >> 0x20)
   t19 = (v3051 >> (zext<64>(extract<7:0>(v3042)) & 0x3f))
   t20 = (v3018 ^ v2996)
   t21 = (v3065 * v2985)
   t22 = (v3058 ^ v3036)
   t23 = (v3076 * v3025)
   t24 = (v3083 ^ v3072)
   t25 = concat(0x0, ((v3116 == 0) ? 0x1 : 0x0))
   t26 = concat(0x0, ((v3116 == 1) ? 0x1 : 0x0))
   t27 = (v3142 ^ v3140)
   t28 = (v3144 * v3140)
   t29 = (v3155 >> 0x3c)
   t30 = (v3164 >> 0x20)
   t31 = (v3166 >> (zext<64>(extract<7:0>(v3157)) & 0x3f))
   t32 = (v3173 ^ v3151)
   t33 = (v3180 * v3140)
   t34 = (v3187 ^ v3072)
   t35 = concat(0x0, ((v3220 == 0) ? 0x1 : 0x0))
   t36 = concat(0x0, ((v3220 == 1) ? 0x1 : 0x0))
   t37 = (v3252 ^ v3250)
   t38 = (v3254 * v3250)
   t39 = (v3265 >> 0x3c)
   t40 = (v3274 >> 0x20)
   t41 = (v3276 >> (zext<64>(extract<7:0>(v3267)) & 0x3f))
   t42 = (v3283 ^ v3261)
   t43 = (v3290 * v3250)
   t44 = zext<?>(v3301)
   t45 = concat(extract<63:8>(v3302), (((v3220 == 1) ? 0x1 : 0x0) & ((v3116 == 1) ? 0x1 : 0x0)))
   t46 = (v3297 ^ v3072)
   t47 = concat(0x0, ((v3333 == 0) ? 0x1 : 0x0))
   t48 = concat(0x0, ((v3333 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3360)
   t50 = zext<?>(v3363)
   t51 = (v2933 * v3364)
   t52 = (v3382 + v3386)
   t53 = (v3388 - v3401)
   t54 = (v3518 - v2914)
   t55 = (v3520 & v3496)
   t56 = (v3546 - v3401)
   t57 = (v3548 - v3411)
   t58 = (v3564 - v3505)
   t59 = (v3576 >> 0x28)
   t60 = zext<?>(v3602)
   t61 = zext<?>(v3619)
   t62 = zext<?>(v3628)
   t63 = (v3629 << 0x28)
   t64 = (v3637 | v3539)
   t65 = (v3653 ^ v3651)
   t66 = (v3655 * v3651)
   t67 = (v3666 >> 0x3c)
   t68 = (v3675 >> 0x20)
   t69 = (v3677 >> (zext<64>(extract<7:0>(v3668)) & 0x3f))
   t70 = (v3684 ^ v3662)
   t71 = (v3691 * v3651)
   t72 = (v3704 ^ v3702)
   t73 = (v3706 * v3702)
   t74 = (v3717 >> 0x3c)
   t75 = (v3726 >> 0x20)
   t76 = (v3728 >> (zext<64>(extract<7:0>(v3719)) & 0x3f))
   t77 = (v3735 ^ v3713)
   t78 = (v3742 * v3702)
   t79 = (v3749 ^ v3698)
   t80 = (v3760 ^ v3753)
   t81 = (v3771 ^ v3769)
   t82 = (v3773 * v3769)
   t83 = (v3784 >> 0x3c)
   t84 = (v3793 >> 0x20)
   t85 = (v3795 >> (zext<64>(extract<7:0>(v3786)) & 0x3f))
   t86 = (v3802 ^ v3780)
   t87 = (v3809 * v3769)
   t88 = (v3816 ^ v3698)
   t89 = (v3827 ^ v3820)
   t90 = (v3829 | v3762)
   t91 = concat(0x0, ((v3848 == 1) ? 0x1 : 0x0))
   t92 = (v3854 ^ v3852)
   t93 = (v3856 * v3852)
   t94 = (v3867 >> 0x3c)
   t95 = (v3876 >> 0x20)
   t96 = (v3878 >> (zext<64>(extract<7:0>(v3869)) & 0x3f))
   t97 = (v3885 ^ v3863)
   t98 = (v3892 * v3852)
   t99 = (v3899 ^ v3698)
  t100 = concat(0x0, ((v3918 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v3924)
  t102 = (v3566 * v3925)
  t103 = (v3943 + v3556)
  t104 = (v3411 + v3955)
  t105 = (v4139 - v3382)
  t106 = (v4181 ^ v4179)
  t107 = (v4183 * v4179)
  t108 = (v4194 >> 0x3c)
  t109 = (v4203 >> 0x20)
  t110 = (v4205 >> (zext<64>(extract<7:0>(v4196)) & 0x3f))
  t111 = (v4212 ^ v4190)
  t112 = (v4228 ^ v4226)
  t113 = (v4230 * v4226)
  t114 = (v4241 >> 0x3c)
  t115 = (v4250 >> 0x20)
  t116 = (v4252 >> (zext<64>(extract<7:0>(v4243)) & 0x3f))
  t117 = (v4219 * v4179)
  t118 = (v4259 ^ v4237)
  t119 = (v4270 * v4226)
  t120 = (v4277 ^ v4266)
  t121 = (v4288 ^ v4281)
  t122 = (v4308 * v4290)
  t123 = (v4316 + v4312)
  t124 = (v4310 * v4068)
  t125 = (v4330 & v4332)
  t126 = (v4343 & v4332)
  t127 = (v4352 & v4332)
  t128 = (v4341 + v4318)
  t129 = (v4361 & v4332)
  t130 = (v4326 >> 0x2a)
  t131 = zext<?>(v4400)
  t132 = (v4318 >> 0x2a)
  t133 = zext<?>(v4424)
  t134 = (v4425 << 0x2a)
  t135 = (v4433 | v4369)
  t136 = (v2977 ^ v4808)
  t137 = (v4810 * v4808)
  t138 = (v4821 >> 0x3c)
  t139 = (v4830 >> 0x20)
  t140 = (v4832 >> (zext<64>(extract<7:0>(v4823)) & 0x3f))
  t141 = (v4839 ^ v4817)
  t142 = (v4864 * v4808)
  t143 = (v4871 ^ v3072)
  t144 = (v4941 - v4933)
  t145 = (v4951 + v4943)
  t146 = zext<?>(v5083)
  t147 = (v4953 * v5084)
  t148 = (v5104 + v4933)
  t149 = (v5455 - v5447)
  t150 = (v3644 ^ v5465)
  t151 = (v5467 * v5465)
  t152 = (v5478 >> 0x3c)
  t153 = (v5487 >> 0x20)
  t154 = (v5489 >> (zext<64>(extract<7:0>(v5480)) & 0x3f))
  t155 = (v5503 + v5457)
  t156 = (v5496 ^ v5474)
  t157 = (v5513 * v5465)
  t158 = (v5520 ^ v3698)
  t159 = (v5581 - v5579)
  t160 = (v5608 - v5447)
  t161 = (v5674 + v5626)
  t162 = (v6035 - v5447)
  t163 = (v6069 + v6061)
  t164 = (v5579 + v4003)
  t165 = (v6103 + v6095)
  t166 = (v6167 * v6169)
  t167 = (v6187 - v6189)
  t168 = (v6203 * v6189)
  t169 = (v6249 - v6251)
  t170 = concat(extract<63:8>(v6232), 0x1)
  t171 = zext<?>(v6331)
  t172 = concat(extract<63:8>(v6332), (((v3220 == 0) ? 0x1 : 0x0) | ((v3116 == 0) ? 0x1 : 0x0)))
  t173 = (v6343 | v6334)
  t174 = (v6350 | v6357)
  t175 = concat(0x0, (((v3333 == 0) ? 0x1 : 0x0) | (((v3220 == 0) ? 0x1 : 0x0) | ((v3116 == 0) ? 0x1 : 0x0))))
  t176 = zext<?>(v6399)
  t177 = (v6450 * v6452)
  t178 = (v6469 * v6452)
  t179 = (v6482 * v6480)
  t180 = (v6484 + v6454)
  t181 = (v6496 * v6452)
  t182 = (v6476 * v6448)
  t183 = (v6502 + v6510)
  t184 = (v6480 * v6452)
  t185 = (v6522 + v6510)
  t186 = (v6618 * v6611)
  t187 = (v6624 + v6620)
  t188 = (v6626 * v6251)
  t189 = (v6653 * v6649)
  t190 = (v6649 + v6655)
  t191 = (v6659 + 0x1)
  t192 = (v6676 * v6674)
  t193 = (v6684 * v4290)
  t194 = (v6680 - v6697)
  t195 = (v6709 + v6701)
  t196 = (v6711 + v6691)
  t197 = (v6719 * v6458)
  t198 = (v6727 + v6697)
  t199 = (v6678 + v6733)
  t200 = -(v6733)
  t201 = (v6807 - v6452)
  t202 = (v6817 + v6452)
  t203 = zext<?>(v6878)
  t204 = zext<?>(v6881)
  t205 = zext<?>(v6891)
  t206 = zext<?>(v6899)
  t207 = zext<?>(v6930)
  t208 = (v6947 * v6940)
  t209 = (v6953 * v6955)
  t210 = extract<127:64>((zext<?>(v6953) * 0x7c7ae9cdc75a167e))
  t211 = (v6958 + v6949)
  t212 = (v6962 + v6972)
  t213 = ((v6982 + v6964) + zext<?>(v6976))
  t214 = (v7089 * v6731)
  t215 = (v7077 - v7097)
  t216 = (v7109 + v7101)
  t217 = (v7111 + v5429)
  t218 = (v7141 + v7133)
  t219 = (v7101 + v5524)
  t220 = (v7179 + v7171)
  t221 = (v7193 + v7085)
  t222 = (v7219 - v7211)
  t223 = (v7097 + v7085)
  t224 = (v7298 * v6731)
  t225 = (v7286 + v7308)
  t226 = (v7292 - v7308)
  t227 = (v7328 + v7320)
  t228 = (v7393 + v4875)
  t229 = (v7401 * v6731)
  t230 = (v7375 + v7417)
  t231 = (v7409 - v7417)
  t232 = (v7437 + v7429)
  t233 = (v7574 * v7306)
  t234 = (v7564 - v7582)
  t235 = (v7586 + v7594)
  t236 = (v7610 + v7602)
  t237 = (v7594 + v7624)
  t238 = (v7652 + v7644)
  t239 = (v7674 + v7582)
  t240 = (v7714 + v6117)
  t241 = (v7730 + v7722)
  t242 = concat(0x0, (((~(v7826) & ~(v7830)) == 1) ? 0x1 : 0x0))
  t243 = (v7794 * v7832)
  t244 = zext<?>(v8002)
  t245 = concat(extract<63:8>(v8003), ((((~(v7826) & ~(v7830)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7802)))
  t246 = concat(0x0, (((~(v8169) & ~(v8173)) == 1) ? 0x1 : 0x0))
  t247 = (v8179 ^ v8177)
  t248 = (v8181 * v8177)
  t249 = (v8192 >> 0x3c)
  t250 = (v8201 >> 0x20)
  t251 = (v8203 >> (zext<64>(extract<7:0>(v8194)) & 0x3f))
  t252 = (v8210 ^ v8188)
  t253 = (v8226 ^ v8224)
  t254 = (v8228 * v8224)
  t255 = (v8239 >> 0x3c)
  t256 = (v8248 >> 0x20)
  t257 = (v8250 >> (zext<64>(extract<7:0>(v8241)) & 0x3f))
  t258 = (v8217 * v8177)
  t259 = (v8257 ^ v8235)
  t260 = (v8268 * v8224)
  t261 = (v8275 ^ v8264)
  t262 = (v8288 ^ v8286)
  t263 = (v8301 * v8286)
  t264 = (v8312 >> 0x3c)
  t265 = (v8321 >> 0x20)
  t266 = (v8323 >> (zext<64>(extract<7:0>(v8314)) & 0x3f))
  t267 = (v8337 ^ v8279)
  t268 = (v8330 ^ v8308)
  t269 = (v8346 * v8286)
  t270 = (v8353 ^ v8264)
  t271 = (v8364 ^ v8357)
  t272 = (v8366 | v8339)
  t273 = (v8382 ^ v8380)
  t274 = (v8384 * v8380)
  t275 = (v8395 >> 0x3c)
  t276 = (v8404 >> 0x20)
  t277 = (v8406 >> (zext<64>(extract<7:0>(v8397)) & 0x3f))
  t278 = (v8413 ^ v8391)
  t279 = (v8420 * v8380)
  t280 = (v8427 ^ v8264)
  t281 = (v8438 ^ v8431)
  t282 = zext<?>(v8447)
  t283 = zext<?>(v8450)
  t284 = (v8440 | v8373)
  t285 = concat(0x0, ((v8474 == 1) ? 0x1 : 0x0))
  t286 = zext<?>(v8480)
  t287 = concat(0x0, (((~(v8512) & ~(v8516)) == 1) ? 0x1 : 0x0))
  t288 = zext<?>(v8635)
  t289 = concat(extract<63:8>(v8636), (extract<7:0>(v8518) & (((~(v8512) & ~(v8516)) == 1) ? 0x1 : 0x0)))
  t290 = concat(extract<63:8>(v8518), 0x0)
  t291 = zext<?>(v8879)
  t292 = zext<?>(v8914)
  t293 = (v8928 | v8488)
  t294 = (v8930 | v8895)
  t295 = zext<?>(v8963)
  t296 = (v8977 | v8964)
  t297 = (v8997 * v8979)
  t298 = (v9003 + v8999)
  t299 = (v9252 ^ v7802)
  t300 = (v9254 + v2398)
  t301 = (v9298 * v9311)
  t302 = (v9013 * v6761)
  t303 = (v9343 + v9313)
  t304 = (v9527 * v8964)
  t305 = (v9514 - v9539)
  t306 = (v9555 + v9547)
  t307 = (v9573 ^ v9569)
  t308 = (v9575 * v9569)
  t309 = (v9586 >> 0x3c)
  t310 = (v9595 >> 0x20)
  t311 = (v9597 >> (zext<64>(extract<7:0>(v9588)) & 0x3f))
  t312 = (v9604 ^ v9582)
  t313 = (v9619 * v9569)
  t314 = (v9626 ^ v8264)
  t315 = (v9648 - v9611)
  t316 = (v9650 * v8915)
  t317 = (v9662 - v9611)
  t318 = (v9664 - v9658)
  t319 = (v9680 + v9672)
  t320 = (v9682 * v8481)
  t321 = (v9658 + v9746)
  t322 = (v9750 + v9611)
  t323 = (v9760 - v9611)
  t324 = (v9762 - v9658)
  t325 = (v9770 - v9746)
  t326 = (v9786 - v9752)
  t327 = (v9788 * v8880)
  t328 = (v9778 - v9796)
  t329 = (v9808 + v9800)
  t330 = (v9752 + v9818)
  t331 = (v9831 + v9796)
  t332 = (v9847 + v9839)
  t333 = (v9987 * v8979)
  t334 = zext<?>(v10039)
  t335 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
  t336 = (v10092 * v9298)
  t337 = (v9347 * v10098)
  t338 = (v10104 + v10106)
  t339 = (v10108 - v10100)
  t340 = (v10100 + v10094)
  t341 = (v10116 * v10132)
  t342 = (v10134 + v10124)
  t343 = (v10157 + v10106)
  t344 = (v10167 ^ v10169)
  t345 = (v10159 + v10178)
  t346 = (v10178 - v10171)
  t347 = (v10196 + v10188)
  t348 = (v10198 * v10098)
  t349 = (v10020 - v10171)
  t350 = (v10210 - v10206)
  t351 = (v10226 + v10218)
  t352 = (v10206 + v10171)
  t353 = (v10244 + v10236)
  t354 = (v10228 * v10132)
  t355 = zext<?>(v10258)
  t356 = concat(extract<63:8>(v10259), (extract<7:0>(v10169) ^ 0x24))
  t357 = concat(extract<63:8>(v10259), ((extract<7:0>(v10169) ^ 0x24) + 0x9e))
  t358 = (v10278 >> (zext<64>(((extract<7:0>(v10169) ^ 0x24) + 0x9e)) & 0x3f))
  t359 = (v10246 + v10254)
  t360 = (v10276 - v10280)
  t361 = (v10306 * v10314)
  t362 = (v10316 + v10280)
  t363 = (v10341 * v9298)
  t364 = (v10180 * v10098)
  t365 = (v10094 + v10352)
  t366 = (v10348 - v10352)
  t367 = (v10364 * v10132)
  t368 = (v10372 + v10356)
  t369 = (v10022 - v10395)
  t370 = (v10397 * v10314)
  t371 = (v10405 + v10395)
  t372 = (v10476 * v10474)
  t373 = extract<127:64>((zext<?>(v10476) * 0x8151e081fcc8f0b7))
  t374 = (v10495 * v10466)
  t375 = (v10487 + v10497)
  t376 = (v10501 - zext<?>(v10511))
  t377 = (v10517 * v10538)
  t378 = (v10509 * v10538)
  t379 = (v10556 + zext<?>(v10550))
  t380 = -(v10544)
  t381 = -((v10540 + zext<?>(v10568)))
  t382 = (v10582 + v10466)
  t383 = (v10592 + zext<?>(v10586))
  t384 = zext<?>(v10604)
  t385 = zext<?>(v10607)
  t386 = zext<?>(v10615)
  t387 = (v10594 * v10616)
  t388 = (v10584 * v10616)
  t389 = (v10548 + v10627)
  t390 = ((v10558 + v10623) + zext<?>(v10633))
  t391 = concat(extract<63:8>(v10656), 0x0)
  t392 = (v10676 * v10466)
  t393 = (v10684 * v10682)
  t394 = extract<127:64>((zext<?>(v10684) * 0x8385163238a5e983))
  t395 = (v10695 + v10678)
  t396 = (v10686 + v10566)
  t397 = ((v10703 + v10574) + zext<?>(v10713))
  t398 = (v10711 - v10627)
  t399 = (v10719 - (v10623 + zext<?>(v10729)))
  t400 = (v10639 + zext<?>(v10753))
  t401 = (v10791 + v10040)
  t402 = (v10801 * v10803)
  t403 = (v10793 + v10805)
  t404 = (v10817 * v10803)
  t405 = (v10823 + v10819)
  t406 = (v10809 * v10833)
  t407 = (v10825 + v10835)
  t408 = (v10858 + v9630)
  t409 = (v10860 * v10803)
  t410 = (v10868 + v10872)
  t411 = (v10882 - v10874)
  t412 = (v10884 * v10833)
  t413 = (v10896 + v10874)
  t414 = (v10898 + v10892)
  t415 = (v10945 + v10925)
  t416 = (v10957 + v10947)
  t417 = (v11008 * v8964)
  t418 = -(v11016)
  t419 = (v11028 + v11020)
  t420 = (v11050 + v11042)
  t421 = (v11052 * v8915)
  t422 = (v11042 - v11060)
  t423 = (v11072 + v11064)
  t424 = (v11074 * v10803)
  t425 = (v11064 - v11082)
  t426 = (v11094 + v11086)
  t427 = (v11096 * v8880)
  t428 = (v11086 - v11104)
  t429 = (v11116 + v11108)
  t430 = (v11130 + v11016)
  t431 = (v11146 + v11060)
  t432 = (v11154 + v11082)
  t433 = (v11162 + v11104)
  t434 = (v11186 + v11178)
  t435 = (v11188 + v9861)
  t436 = zext<?>(v11288)
  t437 = (v11407 * v11405)
  t438 = (v11413 >> 0x20)
  t439 = (v11422 >> 0x3c)
  t440 = zext<?>(v11433)
  t441 = (v11431 >> (zext<64>(extract<7:0>(v11424)) & 0x3f))
  t442 = (v11436 ^ v11409)
  t443 = (v11443 * v11405)
  t444 = (v11450 ^ v11403)
  t445 = (v11401 << 0x9)
  t446 = (v11461 | v11236)
  t447 = zext<?>(v11577)
  t448 = (v11415 >> (zext<64>(extract<7:0>(v11424)) & 0x3f))
  t449 = (v11409 ^ v11580)
  t450 = (v11587 * v11405)
  t451 = (v11594 ^ v11403)
  t452 = (v11605 * v11454)
  t453 = -(v11607)
  t454 = (v11623 * v11454)
  t455 = -(v11625)
  t456 = (v11641 * v11454)
  t457 = -(v11643)
  t458 = (v11659 * v11454)
  t459 = -(v11661)
  t460 = (v11677 * v11598)
  t461 = (v11683 ^ v11403)
  t462 = (v11685 ^ v11679)
  t463 = (v11699 * v11454)
  t464 = (v11705 - v11701)
  t465 = extract<63:56>(v2059)
  t466 = extract<55:48>(v2059)
  t467 = extract<47:40>(v2059)
  t468 = extract<39:32>(v2059)
  t469 = extract<31:24>(v2059)
  t470 = extract<23:16>(v2059)
  t471 = extract<15:8>(v2059)
  t472 = extract<63:56>(v2050)
  t473 = extract<55:48>(v2050)
  t474 = extract<47:40>(v2050)
  t475 = extract<39:32>(v2050)
  t476 = extract<31:24>(v2050)
  t477 = extract<23:16>(v2050)
  t478 = extract<15:8>(v2050)
  t479 = extract<63:56>(v2056)
  t480 = extract<55:48>(v2056)
  t481 = extract<47:40>(v2056)
  t482 = extract<39:32>(v2056)
  t483 = extract<31:24>(v2056)
  t484 = extract<23:16>(v2056)
  t485 = extract<15:8>(v2056)
  t486 = extract<63:56>(v2048)
  t487 = extract<55:48>(v2048)
  t488 = extract<47:40>(v2048)
  t489 = extract<39:32>(v2048)
  t490 = extract<31:24>(v2048)
  t491 = extract<23:16>(v2048)
  t492 = extract<15:8>(v2048)
  t493 = extract<63:56>(v2049)
  t494 = extract<55:48>(v2049)
  t495 = extract<47:40>(v2049)
  t496 = extract<39:32>(v2049)
  t497 = extract<31:24>(v2049)
  t498 = extract<23:16>(v2049)
  t499 = extract<15:8>(v2049)
  t500 = extract<63:56>(v2055)
  t501 = extract<55:48>(v2055)
  t502 = extract<47:40>(v2055)
  t503 = extract<39:32>(v2055)
  t504 = extract<31:24>(v2055)
  t505 = extract<23:16>(v2055)
  t506 = extract<15:8>(v2055)
  t507 = extract<63:56>(v2054)
  t508 = extract<55:48>(v2054)
  t509 = extract<47:40>(v2054)
  t510 = extract<39:32>(v2054)
  t511 = extract<31:24>(v2054)
  t512 = extract<23:16>(v2054)
  t513 = extract<15:8>(v2054)
  t514 = extract<63:56>(v2051)
  t515 = extract<55:48>(v2051)
  t516 = extract<47:40>(v2051)
  t517 = extract<39:32>(v2051)
  t518 = extract<31:24>(v2051)
  t519 = extract<23:16>(v2051)
  t520 = extract<15:8>(v2051)
  t521 = extract<63:56>(v2247)
  t522 = extract<55:48>(v2247)
  t523 = extract<47:40>(v2247)
  t524 = extract<39:32>(v2247)
  t525 = extract<31:24>(v2247)
  t526 = extract<23:16>(v2247)
  t527 = extract<15:8>(v2247)
  t528 = extract<63:56>(v2058)
  t529 = extract<55:48>(v2058)
  t530 = extract<47:40>(v2058)
  t531 = extract<39:32>(v2058)
  t532 = extract<31:24>(v2058)
  t533 = extract<23:16>(v2058)
  t534 = extract<15:8>(v2058)
  t535 = extract<63:56>(v2053)
  t536 = extract<55:48>(v2053)
  t537 = extract<47:40>(v2053)
  t538 = extract<39:32>(v2053)
  t539 = extract<31:24>(v2053)
  t540 = extract<23:16>(v2053)
  t541 = extract<15:8>(v2053)
  t542 = extract<63:56>(v2057)
  t543 = extract<55:48>(v2057)
  t544 = extract<47:40>(v2057)
  t545 = extract<39:32>(v2057)
  t546 = extract<31:24>(v2057)
  t547 = extract<23:16>(v2057)
  t548 = extract<15:8>(v2057)
  t549 = (v2890 - 0x10)
  t550 = (extract<31:0>(v2881) + zext<?>(v2899))
  t551 = (v3087 - v3094)
  t552 = extract<31:0>(v3131)
  t553 = (v3191 - v3198)
  t554 = extract<31:0>(v3237)
  t555 = (v3311 - v3318)
  t556 = ((v3333 == 1) ? 0x1 : 0x0)
  t557 = extract<31:0>(v3350)
  t558 = (((v3220 == 1) ? 0x1 : 0x0) & ((v3116 == 1) ? 0x1 : 0x0))
  t559 = zext<?>(v3359)
  t560 = (v3360 & extract<31:0>(v3350))
  t561 = extract<63:56>(v3364)
  t562 = extract<55:48>(v3364)
  t563 = extract<47:40>(v3364)
  t564 = extract<39:32>(v3364)
  t565 = extract<31:24>(v3363)
  t566 = extract<23:16>(v3363)
  t567 = extract<15:8>(v3363)
  t568 = extract<63:56>(v3388)
  t569 = extract<55:48>(v3388)
  t570 = extract<47:40>(v3388)
  t571 = extract<39:32>(v3388)
  t572 = extract<31:24>(v3388)
  t573 = extract<23:16>(v3388)
  t574 = extract<15:8>(v3388)
  t575 = extract<63:56>(v3505)
  t576 = extract<55:48>(v3505)
  t577 = extract<47:40>(v3505)
  t578 = extract<39:32>(v3505)
  t579 = extract<31:24>(v3505)
  t580 = extract<23:16>(v3505)
  t581 = extract<15:8>(v3505)
  t582 = (v3539 - v3498)
  t583 = (extract<31:0>(v3578) + zext<?>(v3596))
  t584 = (v3602 + 0xffffffff)
  t585 = (v3619 - 0x60)
  t586 = (v3903 - v3910)
  t587 = (extract<31:0>(v3922) & extract<31:0>(v3850))
  t588 = extract<63:56>(v3925)
  t589 = extract<55:48>(v3925)
  t590 = extract<47:40>(v3925)
  t591 = extract<39:32>(v3925)
  t592 = extract<31:24>(v3924)
  t593 = extract<23:16>(v3924)
  t594 = extract<15:8>(v3924)
  t595 = extract<63:56>(v4029)
  t596 = extract<55:48>(v4029)
  t597 = extract<47:40>(v4029)
  t598 = extract<39:32>(v4029)
  t599 = extract<31:24>(v4029)
  t600 = extract<23:16>(v4029)
  t601 = extract<15:8>(v4029)
  t602 = extract<63:56>(v4042)
  t603 = extract<55:48>(v4042)
  t604 = extract<47:40>(v4042)
  t605 = extract<39:32>(v4042)
  t606 = extract<31:24>(v4042)
  t607 = extract<23:16>(v4042)
  t608 = extract<15:8>(v4042)
  t609 = extract<63:56>(v4055)
  t610 = extract<55:48>(v4055)
  t611 = extract<47:40>(v4055)
  t612 = extract<39:32>(v4055)
  t613 = extract<31:24>(v4055)
  t614 = extract<23:16>(v4055)
  t615 = extract<15:8>(v4055)
  t616 = extract<63:56>(v4068)
  t617 = extract<55:48>(v4068)
  t618 = extract<47:40>(v4068)
  t619 = extract<39:32>(v4068)
  t620 = extract<31:24>(v4068)
  t621 = extract<23:16>(v4068)
  t622 = extract<15:8>(v4068)
  t623 = extract<63:56>(v4081)
  t624 = extract<55:48>(v4081)
  t625 = extract<47:40>(v4081)
  t626 = extract<39:32>(v4081)
  t627 = extract<31:24>(v4081)
  t628 = extract<23:16>(v4081)
  t629 = extract<15:8>(v4081)
  t630 = extract<63:56>(v4290)
  t631 = extract<55:48>(v4290)
  t632 = extract<47:40>(v4290)
  t633 = extract<39:32>(v4290)
  t634 = extract<31:24>(v4290)
  t635 = extract<23:16>(v4290)
  t636 = extract<15:8>(v4290)
  t637 = (v4345 - v4334)
  t638 = (extract<31:0>(v4385) + zext<?>(v4394))
  t639 = (v4369 - v4354)
  t640 = ((extract<31:0>(v4409) + v4400) + zext<?>(v4418))
  t641 = extract<63:56>(v4875)
  t642 = extract<55:48>(v4875)
  t643 = extract<47:40>(v4875)
  t644 = extract<39:32>(v4875)
  t645 = extract<31:24>(v4875)
  t646 = extract<23:16>(v4875)
  t647 = extract<15:8>(v4875)
  t648 = (v3363 & 0x1)
  t649 = extract<63:56>(v5084)
  t650 = extract<55:48>(v5084)
  t651 = extract<47:40>(v5084)
  t652 = extract<39:32>(v5084)
  t653 = extract<31:24>(v5083)
  t654 = extract<23:16>(v5083)
  t655 = extract<15:8>(v5083)
  t656 = extract<63:56>(v4440)
  t657 = extract<55:48>(v4440)
  t658 = extract<47:40>(v4440)
  t659 = extract<39:32>(v4440)
  t660 = extract<31:24>(v4440)
  t661 = extract<23:16>(v4440)
  t662 = extract<15:8>(v4440)
  t663 = extract<63:56>(v5524)
  t664 = extract<55:48>(v5524)
  t665 = extract<47:40>(v5524)
  t666 = extract<39:32>(v5524)
  t667 = extract<31:24>(v5524)
  t668 = extract<23:16>(v5524)
  t669 = extract<15:8>(v5524)
  t670 = extract<63:56>(v6117)
  t671 = extract<55:48>(v6117)
  t672 = extract<47:40>(v6117)
  t673 = extract<39:32>(v6117)
  t674 = extract<31:24>(v6117)
  t675 = extract<23:16>(v6117)
  t676 = extract<15:8>(v6117)
  t677 = extract<63:56>(v6125)
  t678 = extract<55:48>(v6125)
  t679 = extract<47:40>(v6125)
  t680 = extract<39:32>(v6125)
  t681 = extract<31:24>(v6125)
  t682 = extract<23:16>(v6125)
  t683 = extract<15:8>(v6125)
  t684 = extract<63:56>(v6179)
  t685 = extract<55:48>(v6179)
  t686 = extract<47:40>(v6179)
  t687 = extract<39:32>(v6179)
  t688 = extract<31:24>(v6179)
  t689 = extract<23:16>(v6179)
  t690 = extract<15:8>(v6179)
  t691 = extract<63:56>(v6232)
  t692 = extract<55:48>(v6232)
  t693 = extract<47:40>(v6232)
  t694 = extract<39:32>(v6232)
  t695 = extract<31:24>(v6232)
  t696 = extract<23:16>(v6232)
  t697 = extract<15:8>(v6232)
  t698 = extract<31:0>(v6329)
  t699 = extract<63:56>(v6359)
  t700 = extract<55:48>(v6359)
  t701 = extract<47:40>(v6359)
  t702 = extract<39:32>(v6359)
  t703 = extract<31:24>(v6359)
  t704 = extract<23:16>(v6359)
  t705 = extract<15:8>(v6359)
  t706 = (((v3333 == 0) ? 0x1 : 0x0) | (((v3220 == 0) ? 0x1 : 0x0) | ((v3116 == 0) ? 0x1 : 0x0)))
  t707 = zext<?>(v6398)
  t708 = extract<63:56>(v6560)
  t709 = extract<55:48>(v6560)
  t710 = extract<47:40>(v6560)
  t711 = extract<39:32>(v6560)
  t712 = extract<31:24>(v6560)
  t713 = extract<23:16>(v6560)
  t714 = extract<15:8>(v6560)
  t715 = extract<63:56>(v6634)
  t716 = extract<55:48>(v6634)
  t717 = extract<47:40>(v6634)
  t718 = extract<39:32>(v6634)
  t719 = extract<31:24>(v6634)
  t720 = extract<23:16>(v6634)
  t721 = extract<15:8>(v6634)
  t722 = extract<63:56>(v6761)
  t723 = extract<55:48>(v6761)
  t724 = extract<47:40>(v6761)
  t725 = extract<39:32>(v6761)
  t726 = extract<31:24>(v6761)
  t727 = extract<23:16>(v6761)
  t728 = extract<15:8>(v6761)
  t729 = extract<63:56>(v6821)
  t730 = extract<55:48>(v6821)
  t731 = extract<47:40>(v6821)
  t732 = extract<39:32>(v6821)
  t733 = extract<31:24>(v6821)
  t734 = extract<23:16>(v6821)
  t735 = extract<15:8>(v6821)
  t736 = (v6878 & 0x1)
  t737 = (extract<31:0>(v6889) & extract<31:0>(v3350))
  t738 = (v6891 & v6881)
  t739 = (v6899 | 0x1)
  t740 = extract<63:56>(v7265)
  t741 = extract<55:48>(v7265)
  t742 = extract<47:40>(v7265)
  t743 = extract<39:32>(v7265)
  t744 = extract<31:24>(v7265)
  t745 = extract<23:16>(v7265)
  t746 = extract<15:8>(v7265)
  t747 = extract<63:56>(v7342)
  t748 = extract<55:48>(v7342)
  t749 = extract<47:40>(v7342)
  t750 = extract<39:32>(v7342)
  t751 = extract<31:24>(v7342)
  t752 = extract<23:16>(v7342)
  t753 = extract<15:8>(v7342)
  t754 = extract<63:56>(v7451)
  t755 = extract<55:48>(v7451)
  t756 = extract<47:40>(v7451)
  t757 = extract<39:32>(v7451)
  t758 = extract<31:24>(v7451)
  t759 = extract<23:16>(v7451)
  t760 = extract<15:8>(v7451)
  t761 = extract<63:56>(v7748)
  t762 = extract<55:48>(v7748)
  t763 = extract<47:40>(v7748)
  t764 = extract<39:32>(v7748)
  t765 = extract<31:24>(v7748)
  t766 = extract<23:16>(v7748)
  t767 = extract<15:8>(v7748)
  t768 = (v7802 - v7815)
  t769 = extract<63:56>(v7834)
  t770 = extract<55:48>(v7834)
  t771 = extract<47:40>(v7834)
  t772 = extract<39:32>(v7834)
  t773 = extract<31:24>(v7834)
  t774 = extract<23:16>(v7834)
  t775 = extract<15:8>(v7834)
  t776 = extract<31:0>(v7832)
  t777 = (v7802 - v8158)
  t778 = extract<63:56>(v7922)
  t779 = extract<55:48>(v7922)
  t780 = extract<47:40>(v7922)
  t781 = extract<39:32>(v7922)
  t782 = extract<31:24>(v7922)
  t783 = extract<23:16>(v7922)
  t784 = extract<15:8>(v7922)
  t785 = extract<31:0>(v7802)
  t786 = (v8447 & extract<31:0>(v8175))
  t787 = extract<63:56>(v8451)
  t788 = extract<55:48>(v8451)
  t789 = extract<47:40>(v8451)
  t790 = extract<39:32>(v8451)
  t791 = extract<31:24>(v8450)
  t792 = extract<23:16>(v8450)
  t793 = extract<15:8>(v8450)
  t794 = (extract<31:0>(v8478) & extract<31:0>(v8175))
  t795 = extract<63:56>(v8481)
  t796 = extract<55:48>(v8481)
  t797 = extract<47:40>(v8481)
  t798 = extract<39:32>(v8481)
  t799 = extract<31:24>(v8480)
  t800 = extract<23:16>(v8480)
  t801 = extract<15:8>(v8480)
  t802 = (v7802 - v8501)
  t803 = extract<63:56>(v7802)
  t804 = extract<55:48>(v7802)
  t805 = extract<47:40>(v7802)
  t806 = extract<39:32>(v7802)
  t807 = extract<31:24>(v7802)
  t808 = extract<23:16>(v7802)
  t809 = extract<15:8>(v7802)
  t810 = extract<31:0>(v8518)
  t811 = (((~(v8512) & ~(v8516)) == 1) ? 0x1 : 0x0)
  t812 = extract<31:0>(v8531)
  t813 = (extract<7:0>(v8518) & (((~(v8512) & ~(v8516)) == 1) ? 0x1 : 0x0))
  t814 = zext<?>(v8878)
  t815 = extract<63:56>(v8880)
  t816 = extract<55:48>(v8880)
  t817 = extract<47:40>(v8880)
  t818 = extract<39:32>(v8880)
  t819 = extract<31:24>(v8879)
  t820 = extract<23:16>(v8879)
  t821 = extract<15:8>(v8879)
  t822 = extract<63:56>(v8895)
  t823 = extract<55:48>(v8895)
  t824 = extract<47:40>(v8895)
  t825 = extract<39:32>(v8895)
  t826 = extract<7:0>(v8450)
  t827 = zext<?>(v8913)
  t828 = extract<63:56>(v8915)
  t829 = extract<55:48>(v8915)
  t830 = extract<47:40>(v8915)
  t831 = extract<39:32>(v8915)
  t832 = extract<31:24>(v8914)
  t833 = extract<23:16>(v8914)
  t834 = extract<15:8>(v8914)
  t835 = extract<63:56>(v8944)
  t836 = extract<55:48>(v8944)
  t837 = extract<47:40>(v8944)
  t838 = extract<39:32>(v8944)
  t839 = extract<31:24>(v8944)
  t840 = extract<23:16>(v8944)
  t841 = extract<15:8>(v8944)
  t842 = ((((~(v7826) & ~(v7830)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7802))
  t843 = zext<?>(v8962)
  t844 = extract<63:56>(v8964)
  t845 = extract<55:48>(v8964)
  t846 = extract<47:40>(v8964)
  t847 = extract<39:32>(v8964)
  t848 = extract<31:24>(v8963)
  t849 = extract<23:16>(v8963)
  t850 = extract<15:8>(v8963)
  t851 = extract<63:56>(v8979)
  t852 = extract<55:48>(v8979)
  t853 = extract<47:40>(v8979)
  t854 = extract<39:32>(v8979)
  t855 = extract<31:24>(v8979)
  t856 = extract<23:16>(v8979)
  t857 = extract<15:8>(v8979)
  t858 = extract<63:56>(v9263)
  t859 = extract<55:48>(v9263)
  t860 = extract<47:40>(v9263)
  t861 = extract<39:32>(v9263)
  t862 = extract<31:24>(v9263)
  t863 = extract<23:16>(v9263)
  t864 = extract<15:8>(v9263)
  t865 = extract<63:56>(v9298)
  t866 = extract<55:48>(v9298)
  t867 = extract<47:40>(v9298)
  t868 = extract<39:32>(v9298)
  t869 = extract<31:24>(v9298)
  t870 = extract<23:16>(v9298)
  t871 = extract<15:8>(v9298)
  t872 = extract<63:56>(v9313)
  t873 = extract<55:48>(v9313)
  t874 = extract<47:40>(v9313)
  t875 = extract<39:32>(v9313)
  t876 = extract<31:24>(v9313)
  t877 = extract<23:16>(v9313)
  t878 = extract<15:8>(v9313)
  t879 = extract<63:56>(v9328)
  t880 = extract<55:48>(v9328)
  t881 = extract<47:40>(v9328)
  t882 = extract<39:32>(v9328)
  t883 = extract<31:24>(v9328)
  t884 = extract<23:16>(v9328)
  t885 = extract<15:8>(v9328)
  t886 = extract<63:56>(v9630)
  t887 = extract<55:48>(v9630)
  t888 = extract<47:40>(v9630)
  t889 = extract<39:32>(v9630)
  t890 = extract<31:24>(v9630)
  t891 = extract<23:16>(v9630)
  t892 = extract<15:8>(v9630)
  t893 = extract<63:56>(v9818)
  t894 = extract<55:48>(v9818)
  t895 = extract<47:40>(v9818)
  t896 = extract<39:32>(v9818)
  t897 = extract<31:24>(v9818)
  t898 = extract<23:16>(v9818)
  t899 = extract<15:8>(v9818)
  t900 = extract<63:56>(v9861)
  t901 = extract<55:48>(v9861)
  t902 = extract<47:40>(v9861)
  t903 = extract<39:32>(v9861)
  t904 = extract<31:24>(v9861)
  t905 = extract<23:16>(v9861)
  t906 = extract<15:8>(v9861)
  t907 = extract<31:0>(v7265)
  t908 = extract<63:56>(v10040)
  t909 = extract<55:48>(v10040)
  t910 = extract<47:40>(v10040)
  t911 = extract<39:32>(v10040)
  t912 = extract<63:56>(v9869)
  t913 = extract<55:48>(v9869)
  t914 = extract<47:40>(v9869)
  t915 = extract<39:32>(v9869)
  t916 = extract<31:24>(v9869)
  t917 = extract<23:16>(v9869)
  t918 = extract<15:8>(v9869)
  t919 = extract<63:56>(v9999)
  t920 = extract<55:48>(v9999)
  t921 = extract<47:40>(v9999)
  t922 = extract<39:32>(v9999)
  t923 = extract<31:24>(v9999)
  t924 = extract<23:16>(v9999)
  t925 = extract<15:8>(v9999)
  t926 = extract<63:56>(v10138)
  t927 = extract<55:48>(v10138)
  t928 = extract<47:40>(v10138)
  t929 = extract<39:32>(v10138)
  t930 = extract<31:24>(v10138)
  t931 = extract<23:16>(v10138)
  t932 = extract<15:8>(v10138)
  t933 = extract<31:0>(v10169)
  t934 = extract<63:56>(v10287)
  t935 = extract<55:48>(v10287)
  t936 = extract<47:40>(v10287)
  t937 = extract<39:32>(v10287)
  t938 = extract<31:24>(v10287)
  t939 = extract<23:16>(v10287)
  t940 = extract<15:8>(v10287)
  t941 = extract<63:56>(v10320)
  t942 = extract<55:48>(v10320)
  t943 = extract<47:40>(v10320)
  t944 = extract<39:32>(v10320)
  t945 = extract<31:24>(v10320)
  t946 = extract<23:16>(v10320)
  t947 = extract<15:8>(v10320)
  t948 = extract<63:56>(v10376)
  t949 = extract<55:48>(v10376)
  t950 = extract<47:40>(v10376)
  t951 = extract<39:32>(v10376)
  t952 = extract<31:24>(v10376)
  t953 = extract<23:16>(v10376)
  t954 = extract<15:8>(v10376)
  t955 = extract<63:56>(v10409)
  t956 = extract<55:48>(v10409)
  t957 = extract<47:40>(v10409)
  t958 = extract<39:32>(v10409)
  t959 = extract<31:24>(v10409)
  t960 = extract<23:16>(v10409)
  t961 = extract<15:8>(v10409)
  t962 = extract<63:56>(v10525)
  t963 = extract<55:48>(v10525)
  t964 = extract<47:40>(v10525)
  t965 = extract<39:32>(v10525)
  t966 = extract<31:24>(v10525)
  t967 = extract<23:16>(v10525)
  t968 = extract<15:8>(v10525)
  t969 = (extract<31:0>(v10602) & v10604)
  t970 = (v10607 | v8480)
  t971 = extract<63:56>(v10759)
  t972 = extract<55:48>(v10759)
  t973 = extract<47:40>(v10759)
  t974 = extract<39:32>(v10759)
  t975 = extract<31:24>(v10759)
  t976 = extract<23:16>(v10759)
  t977 = extract<15:8>(v10759)
  t978 = extract<63:56>(v10751)
  t979 = extract<55:48>(v10751)
  t980 = extract<47:40>(v10751)
  t981 = extract<39:32>(v10751)
  t982 = extract<31:24>(v10751)
  t983 = extract<23:16>(v10751)
  t984 = extract<15:8>(v10751)
  t985 = extract<63:56>(v10839)
  t986 = extract<55:48>(v10839)
  t987 = extract<47:40>(v10839)
  t988 = extract<39:32>(v10839)
  t989 = extract<31:24>(v10839)
  t990 = extract<23:16>(v10839)
  t991 = extract<15:8>(v10839)
  t992 = extract<63:56>(v10906)
  t993 = extract<55:48>(v10906)
  t994 = extract<47:40>(v10906)
  t995 = extract<39:32>(v10906)
  t996 = extract<31:24>(v10906)
  t997 = extract<23:16>(v10906)
  t998 = extract<15:8>(v10906)
  t999 = extract<63:56>(v10973)
  t1000 = extract<55:48>(v10973)
  t1001 = extract<47:40>(v10973)
  t1002 = extract<39:32>(v10973)
  t1003 = extract<31:24>(v10973)
  t1004 = extract<23:16>(v10973)
  t1005 = extract<15:8>(v10973)
  t1006 = concat(v10770, v10771, v10772, v10773, v10774, v10775, v10776, v10777, v10781, v10782, v10783, v10784, v10785, v10786, v10787, v10788)
  t1007 = extract<63:56>(v11252)
  t1008 = extract<55:48>(v11252)
  t1009 = extract<47:40>(v11252)
  t1010 = extract<39:32>(v11252)
  t1011 = extract<31:24>(v11252)
  t1012 = extract<23:16>(v11252)
  t1013 = extract<15:8>(v11252)
  t1014 = extract<63:56>(v11256)
  t1015 = extract<55:48>(v11256)
  t1016 = extract<47:40>(v11256)
  t1017 = extract<39:32>(v11256)
  t1018 = extract<31:24>(v11256)
  t1019 = extract<23:16>(v11256)
  t1020 = extract<15:8>(v11256)
  t1021 = extract<63:56>(v11276)
  t1022 = extract<55:48>(v11276)
  t1023 = extract<47:40>(v11276)
  t1024 = extract<39:32>(v11276)
  t1025 = extract<31:24>(v11276)
  t1026 = extract<23:16>(v11276)
  t1027 = extract<15:8>(v11276)
  t1028 = extract<63:56>(v11266)
  t1029 = extract<55:48>(v11266)
  t1030 = extract<47:40>(v11266)
  t1031 = extract<39:32>(v11266)
  t1032 = extract<31:24>(v11266)
  t1033 = extract<23:16>(v11266)
  t1034 = extract<15:8>(v11266)
  t1035 = extract<63:56>(v11272)
  t1036 = extract<55:48>(v11272)
  t1037 = extract<47:40>(v11272)
  t1038 = extract<39:32>(v11272)
  t1039 = extract<31:24>(v11272)
  t1040 = extract<23:16>(v11272)
  t1041 = extract<15:8>(v11272)
  t1042 = extract<63:56>(v11230)
  t1043 = extract<55:48>(v11230)
  t1044 = extract<47:40>(v11230)
  t1045 = extract<39:32>(v11230)
  t1046 = extract<31:24>(v11230)
  t1047 = extract<23:16>(v11230)
  t1048 = extract<15:8>(v11230)
  t1049 = extract<63:56>(v11264)
  t1050 = extract<55:48>(v11264)
  t1051 = extract<47:40>(v11264)
  t1052 = extract<39:32>(v11264)
  t1053 = extract<31:24>(v11264)
  t1054 = extract<23:16>(v11264)
  t1055 = extract<15:8>(v11264)
  t1056 = extract<31:0>(v11424)
  t1057 = (v11487 - 0xf)
  t1058 = (v11487 - 0x20)
  t1059 = extract<7:0>(v11701)
  t1060 = (0x2 * extract<7:0>(v11701))
  t1061 = (0x3 * extract<7:0>(v11701))
  t1062 = (0x4 * extract<7:0>(v11701))
  t1063 = (0x5 * extract<7:0>(v11701))
  t1064 = (0x6 * extract<7:0>(v11701))
  t1065 = (0x7 * extract<7:0>(v11701))
  t1066 = (0x8 * extract<7:0>(v11701))
  t1067 = (0x9 * extract<7:0>(v11701))
  t1068 = (0xa * extract<7:0>(v11701))
  t1069 = (0xb * extract<7:0>(v11701))
  t1070 = (0xc * extract<7:0>(v11701))
  t1071 = (0xd * extract<7:0>(v11701))
  t1072 = (0xe * extract<7:0>(v11701))
  t1073 = (0xf * extract<7:0>(v11701))
  t1074 = (0x10 * extract<7:0>(v11701))
  t1075 = (0x11 * extract<7:0>(v11701))
  t1076 = (0x12 * extract<7:0>(v11701))
  t1077 = (0x13 * extract<7:0>(v11701))
  t1078 = (0x14 * extract<7:0>(v11701))
  t1079 = (0x15 * extract<7:0>(v11701))
  t1080 = (0x16 * extract<7:0>(v11701))
  t1081 = (0x17 * extract<7:0>(v11701))
  t1082 = (0x18 * extract<7:0>(v11701))
  t1083 = (0x19 * extract<7:0>(v11701))
  t1084 = (0x1a * extract<7:0>(v11701))
  t1085 = (0x1b * extract<7:0>(v11701))
  t1086 = (0x1c * extract<7:0>(v11701))
  t1087 = (0x1d * extract<7:0>(v11701))
  t1088 = (0x1e * extract<7:0>(v11701))
  t1089 = (0x1f * extract<7:0>(v11701))
  t1090 = (0x20 * extract<7:0>(v11701))
  t1091 = (0x21 * extract<7:0>(v11701))
  t1092 = (0x22 * extract<7:0>(v11701))
  t1093 = (0x23 * extract<7:0>(v11701))
  t1094 = (0x24 * extract<7:0>(v11701))
  t1095 = (0x25 * extract<7:0>(v11701))
  t1096 = (0x26 * extract<7:0>(v11701))
  t1097 = (0x27 * extract<7:0>(v11701))
  t1098 = (0x28 * extract<7:0>(v11701))
  t1099 = (0x29 * extract<7:0>(v11701))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ac9d58: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181208834: mov rbp, rsp
    rbp = v2791;

    // 0x18120883e: mov r9, qword ptr [r12 + 0x1a8]
    r9 = v2752;

    // 0x18120886e: mov r13, rcx
    r13 = v2862;

    // 0x181208875: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x18120887a: lea rbx, [rcx + 0x10]
    rbx = t1;

    // 0x18120887e: shr rcx, 0x2a
    rcx = t2;

    // 0x18120888c: and rbx, rax
    rbx = t3;

    // 0x181208893: adc ecx, 0
    rcx = t4;

    // 0x18120889e: shl rcx, 0x2a
    rcx = t5;

    // 0x1812088a9: sub rbx, rax
    rbx = t6;

    // 0x1812088ac: add rbx, rcx
    rbx = t7;

    // 0x1812088cd: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x1812088d5: imul rsi, rax
    rsi = t8;

    // 0x1812088d9: add rsi, r11
    rsi = t9;

    // 0x1812088e6: mov r8, rsi
    r8 = v2977;

    // 0x1812088e9: xor r8, rdx
    r8 = t10;

    // 0x1812088ec: imul r8, rdx
    r8 = t11;

    // 0x1812088f0: mov rcx, r8
    rcx = v2996;

    // 0x1812088f3: shr rcx, 0x3c
    rcx = t12;

    // 0x1812088f7: mov rdi, r8
    rdi = v2996;

    // 0x1812088fa: shr rdi, 0x20
    rdi = t13;

    // 0x1812088fe: shr rdi, cl
    rdi = t14;

    // 0x18120890b: mov r14, rsi
    r14 = v2977;

    // 0x18120890e: xor r14, r10
    r14 = t15;

    // 0x181208911: imul r14, r10
    r14 = t16;

    // 0x181208915: mov rcx, r14
    rcx = v3036;

    // 0x181208918: shr rcx, 0x3c
    rcx = t17;

    // 0x18120891c: mov r15, r14
    r15 = v3036;

    // 0x18120891f: shr r15, 0x20
    r15 = t18;

    // 0x181208923: shr r15, cl
    r15 = t19;

    // 0x181208926: xor rdi, r8
    rdi = t20;

    // 0x181208929: imul rdi, rdx
    rdi = t21;

    // 0x18120892d: xor r15, r14
    r15 = t22;

    // 0x181208930: imul r15, r10
    r15 = t23;

    // 0x181208934: xor r15, rdi
    r15 = t24;

    // 0x181208948: setne dl
    rdx = t25;

    // 0x181208952: sete al
    rax = t26;

    // 0x181208962: mov r8, rsi
    r8 = v2977;

    // 0x181208965: xor r8, rdx
    r8 = t27;

    // 0x181208968: imul r8, rdx
    r8 = t28;

    // 0x18120896c: mov rcx, r8
    rcx = v3151;

    // 0x18120896f: shr rcx, 0x3c
    rcx = t29;

    // 0x181208973: mov r10, r8
    r10 = v3151;

    // 0x181208976: shr r10, 0x20
    r10 = t30;

    // 0x18120897a: shr r10, cl
    r10 = t31;

    // 0x18120897d: xor r10, r8
    r10 = t32;

    // 0x181208980: imul r10, rdx
    r10 = t33;

    // 0x181208984: xor r10, rdi
    r10 = t34;

    // 0x181208999: setne r8b
    r8 = t35;

    // 0x1812089a1: sete dl
    rdx = t36;

    // 0x1812089a4: mov r14, rdx
    r14 = v3235;

    // 0x1812089b8: mov r8, rsi
    r8 = v2977;

    // 0x1812089bb: xor r8, rdx
    r8 = t37;

    // 0x1812089be: imul r8, rdx
    r8 = t38;

    // 0x1812089c2: mov rcx, r8
    rcx = v3261;

    // 0x1812089c5: shr rcx, 0x3c
    rcx = t39;

    // 0x1812089c9: mov r10, r8
    r10 = v3261;

    // 0x1812089cc: shr r10, 0x20
    r10 = t40;

    // 0x1812089d0: shr r10, cl
    r10 = t41;

    // 0x1812089d3: xor r10, r8
    r10 = t42;

    // 0x1812089d6: imul r10, rdx
    r10 = t43;

    // 0x1812089da: mov ecx, r14d
    rcx = t44;

    // 0x1812089dd: and cl, al
    rcx = t45;

    // 0x1812089df: xor r10, rdi
    r10 = t46;

    // 0x1812089f1: setne al
    rax = t47;

    // 0x181208a00: sete al
    rax = t48;

    // 0x181208a06: movzx ecx, cl
    rcx = t49;

    // 0x181208a09: and ecx, eax
    rcx = t50;

    // 0x181208a0f: imul rbx, rcx
    rbx = t51;

    // 0x181208a1a: lea rax, [rbx + r14]
    rax = t52;

    // 0x181208a29: sub rax, r15
    rax = t53;

    // 0x181208a2c: imul rax, r13
    rax = v3403;

    // 0x181208a63: mov rdx, r11
    rdx = v2914;

    // 0x181208a76: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2247;

    // 0x181208a85: mov rcx, r10
    rcx = v3505;

    // 0x181208a88: sub rcx, r11
    rcx = t54;

    // 0x181208a8f: and rcx, r8
    rcx = t55;

    // 0x181208a92: mov r8, r10
    r8 = v3505;

    // 0x181208a95: sub r8, r15
    r8 = t56;

    // 0x181208a98: sub r8, rax
    r8 = t57;

    // 0x181208a9b: mov r15, r14
    r15 = v3386;

    // 0x181208a9e: sub r15, r10
    r15 = t58;

    // 0x181208aa1: mov r9, r12
    r9 = v2673;

    // 0x181208aa4: mov r12, r10
    r12 = v3505;

    // 0x181208aa7: shr r12, 0x28
    r12 = t59;

    // 0x181208aab: mov r10, r11
    r10 = v2914;

    // 0x181208ab5: adc r12d, 0
    r12 = t60;

    // 0x181208abd: adc r12d, -1
    r12 = t61;

    // 0x181208ac1: sub r12d, r10d
    r12 = t62;

    // 0x181208ac4: shl r12, 0x28
    r12 = t63;

    // 0x181208ac8: or r12, rcx
    r12 = t64;

    // 0x181208ad5: mov r13, r12
    r13 = v3644;

    // 0x181208ad8: xor r13, r10
    r13 = t65;

    // 0x181208adb: imul r13, r10
    r13 = t66;

    // 0x181208adf: mov rcx, r13
    rcx = v3662;

    // 0x181208ae2: shr rcx, 0x3c
    rcx = t67;

    // 0x181208ae6: mov rdx, r13
    rdx = v3662;

    // 0x181208ae9: shr rdx, 0x20
    rdx = t68;

    // 0x181208aed: shr rdx, cl
    rdx = t69;

    // 0x181208af0: xor rdx, r13
    rdx = t70;

    // 0x181208af3: imul rdx, r10
    rdx = t71;

    // 0x181208b01: mov r11, r12
    r11 = v3644;

    // 0x181208b04: xor r11, r10
    r11 = t72;

    // 0x181208b07: imul r11, r10
    r11 = t73;

    // 0x181208b0b: mov rcx, r11
    rcx = v3713;

    // 0x181208b0e: shr rcx, 0x3c
    rcx = t74;

    // 0x181208b12: mov r13, r11
    r13 = v3713;

    // 0x181208b15: shr r13, 0x20
    r13 = t75;

    // 0x181208b19: shr r13, cl
    r13 = t76;

    // 0x181208b1c: xor r13, r11
    r13 = t77;

    // 0x181208b1f: imul r13, r10
    r13 = t78;

    // 0x181208b23: xor r13, rdx
    r13 = t79;

    // 0x181208b30: xor r11, r13
    r11 = t80;

    // 0x181208b3d: mov r14, r12
    r14 = v3644;

    // 0x181208b40: xor r14, r10
    r14 = t81;

    // 0x181208b43: imul r14, r10
    r14 = t82;

    // 0x181208b47: mov rcx, r14
    rcx = v3780;

    // 0x181208b4a: shr rcx, 0x3c
    rcx = t83;

    // 0x181208b4e: mov r13, r14
    r13 = v3780;

    // 0x181208b51: shr r13, 0x20
    r13 = t84;

    // 0x181208b55: shr r13, cl
    r13 = t85;

    // 0x181208b58: xor r13, r14
    r13 = t86;

    // 0x181208b5b: imul r13, r10
    r13 = t87;

    // 0x181208b5f: xor r13, rdx
    r13 = t88;

    // 0x181208b6c: xor rcx, r13
    rcx = t89;

    // 0x181208b72: or rcx, r11
    rcx = t90;

    // 0x181208b75: sete r10b
    r10 = t91;

    // 0x181208b83: mov r14, r12
    r14 = v3644;

    // 0x181208b86: xor r14, r11
    r14 = t92;

    // 0x181208b89: imul r14, r11
    r14 = t93;

    // 0x181208b8d: mov rcx, r14
    rcx = v3863;

    // 0x181208b90: shr rcx, 0x3c
    rcx = t94;

    // 0x181208b94: mov r13, r14
    r13 = v3863;

    // 0x181208b97: shr r13, 0x20
    r13 = t95;

    // 0x181208b9b: shr r13, cl
    r13 = t96;

    // 0x181208b9e: xor r13, r14
    r13 = t97;

    // 0x181208ba1: imul r13, r11
    r13 = t98;

    // 0x181208ba5: xor r13, rdx
    r13 = t99;

    // 0x181208bba: sete cl
    rcx = t100;

    // 0x181208bbd: and ecx, r10d
    rcx = t101;

    // 0x181208bc4: imul r15, rcx
    r15 = t102;

    // 0x181208bc8: add r15, r8
    r15 = t103;

    // 0x181208bd2: add rax, r10
    rax = t104;

    // 0x181208bd5: mov r8, qword ptr [rbp - 0x18]
    r8 = v3473;

    // 0x181208bee: add rcx, qword ptr [r9 + 0x170]
    rcx = v3971;

    // 0x181208bfc: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x181208c03: mov rcx, qword ptr [r9 + 0x50]
    rcx = v2234;

    // 0x181208c0e: mov rcx, qword ptr [r9 + 0x78]
    rcx = v2048;

    // 0x181208c19: mov rcx, qword ptr [r9 + 0xb8]
    rcx = v2054;

    // 0x181208c27: mov rcx, qword ptr [r9 + 0xc8]
    rcx = v2051;

    // 0x181208c35: mov r14, qword ptr [r9 + 0x120]
    r14 = v2058;

    // 0x181208c43: mov rcx, qword ptr [r9 + 0x178]
    rcx = v2057;

    // 0x181208c7f: mov rcx, r10
    rcx = v3955;

    // 0x181208c8c: sub rcx, rbx
    rcx = t105;

    // 0x181208c8f: mov rax, qword ptr [rbp - 0x80]
    rax = v2832;

    // 0x181208c93: or rax, r8
    rax = v3965;

    // 0x181208ca8: mov rax, rsi
    rax = v2977;

    // 0x181208cab: xor rax, r8
    rax = t106;

    // 0x181208cae: imul rax, r8
    rax = t107;

    // 0x181208cb2: mov rcx, rax
    rcx = v4190;

    // 0x181208cb5: shr rcx, 0x3c
    rcx = t108;

    // 0x181208cb9: mov r9, rax
    r9 = v4190;

    // 0x181208cbc: shr r9, 0x20
    r9 = t109;

    // 0x181208cc0: shr r9, cl
    r9 = t110;

    // 0x181208cc3: xor r9, rax
    r9 = t111;

    // 0x181208cd0: mov r10, rsi
    r10 = v2977;

    // 0x181208cd3: xor r10, rax
    r10 = t112;

    // 0x181208cd6: imul r10, rax
    r10 = t113;

    // 0x181208cda: mov rcx, r10
    rcx = v4237;

    // 0x181208cdd: shr rcx, 0x3c
    rcx = t114;

    // 0x181208ce1: mov r11, r10
    r11 = v4237;

    // 0x181208ce4: shr r11, 0x20
    r11 = t115;

    // 0x181208ce8: shr r11, cl
    r11 = t116;

    // 0x181208ceb: imul r9, r8
    r9 = t117;

    // 0x181208cef: xor r11, r10
    r11 = t118;

    // 0x181208cf2: imul r11, rax
    r11 = t119;

    // 0x181208cf6: xor r11, r9
    r11 = t120;

    // 0x181208d03: xor rax, r11
    rax = t121;

    // 0x181208d0d: mov r8, qword ptr [rbp - 0x10]
    r8 = v2952;

    // 0x181208d11: mov rcx, r8
    rcx = v4308;

    // 0x181208d14: imul r8, rax
    r8 = t122;

    // 0x181208d22: add r9, r8
    r9 = t123;

    // 0x181208d25: imul rcx, r14
    rcx = t124;

    // 0x181208d29: mov rax, rcx
    rax = v4326;

    // 0x181208d36: and rax, rbx
    rax = t125;

    // 0x181208d39: lea r8, [rcx + r13]
    r8 = v4326;

    // 0x181208d3d: mov r10, r8
    r10 = v4341;

    // 0x181208d40: and r10, rbx
    r10 = t126;

    // 0x181208d43: mov r11, r9
    r11 = v4318;

    // 0x181208d46: and r11, rbx
    r11 = t127;

    // 0x181208d49: add r8, r9
    r8 = t128;

    // 0x181208d4c: and r8, rbx
    r8 = t129;

    // 0x181208d4f: mov rbx, r13
    rbx = v4133;

    // 0x181208d56: shr rcx, 0x2a
    rcx = t130;

    // 0x181208d5d: adc ecx, ebx
    rcx = t131;

    // 0x181208d5f: shr r9, 0x2a
    r9 = t132;

    // 0x181208d66: adc r9d, ecx
    r9 = t133;

    // 0x181208d69: shl r9, 0x2a
    r9 = t134;

    // 0x181208d6d: or r9, r8
    r9 = t135;

    // 0x181208d7a: mov r14, qword ptr [rbp - 0x68]
    r14 = v2914;

    // 0x181208d7e: mov r10, r14
    r10 = v4449;

    // 0x181208d88: mov rcx, r10
    rcx = v4460;

    // 0x181208d8f: mov rax, r10
    rax = v4460;

    // 0x181208da3: mov rbx, r14
    rbx = v4449;

    // 0x181208da6: mov r15, r14
    r15 = v4449;

    // 0x181208db0: mov rcx, rbx
    rcx = v4502;

    // 0x181208db7: mov r14, rbx
    r14 = v4502;

    // 0x181208dd9: mov r11, r15
    r11 = v4493;

    // 0x181208de3: mov rcx, r11
    rcx = v4564;

    // 0x181208dea: mov r8, r11
    r8 = v4564;

    // 0x181208df1: shr r8, cl
    r8 = v4579;

    // 0x181208e08: mov r11, r15
    r11 = v4493;

    // 0x181208e12: mov rcx, r11
    rcx = v4622;

    // 0x181208e19: mov rbx, r11
    rbx = v4622;

    // 0x181208e70: mov r11, r15
    r11 = v4493;

    // 0x181208e7a: mov rcx, r11
    rcx = v4742;

    // 0x181208e81: mov r14, r11
    r14 = v4742;

    // 0x181208eb3: xor rsi, rax
    rsi = t136;

    // 0x181208eb6: imul rsi, rax
    rsi = t137;

    // 0x181208eba: mov rcx, rsi
    rcx = v4817;

    // 0x181208ebd: shr rcx, 0x3c
    rcx = t138;

    // 0x181208ec1: mov r11, rsi
    r11 = v4817;

    // 0x181208ec4: shr r11, 0x20
    r11 = t139;

    // 0x181208ec8: shr r11, cl
    r11 = t140;

    // 0x181208ed2: xor r11, rsi
    r11 = t141;

    // 0x181208ed5: imul r11, rax
    r11 = t142;

    // 0x181208ed9: xor r11, rdi
    r11 = t143;

    // 0x181208ee7: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2813;

    // 0x181208eeb: mov r15, qword ptr [rbp - 0x70]
    r15 = v2862;

    // 0x181208f03: sub rax, r8
    rax = v4919;

    // 0x181208f06: imul rax, rcx
    rax = v4921;

    // 0x181208f0a: add rax, r8
    rax = v4929;

    // 0x181208f0d: mov rcx, r11
    rcx = v4875;

    // 0x181208f10: sub rcx, rax
    rcx = t144;

    // 0x181208f1d: add r10, rcx
    r10 = t145;

    // 0x181208f2a: mov rsi, r13
    rsi = v4133;

    // 0x181208f2d: xor rsi, r8
    rsi = v4961;

    // 0x181208f34: mov rcx, rsi
    rcx = v4972;

    // 0x181208f3b: mov rdi, rsi
    rdi = v4972;

    // 0x181208f52: mov rbx, r13
    rbx = v4133;

    // 0x181208f55: xor rbx, r11
    rbx = v5008;

    // 0x181208f5c: mov rcx, rbx
    rcx = v5019;

    // 0x181208f63: mov rsi, rbx
    rsi = v5019;

    // 0x181208f78: mov r8, r15
    r8 = v4899;

    // 0x181208f84: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3364;

    // 0x181208f88: and ecx, r8d
    rcx = t146;

    // 0x181208f8f: mov rbx, r15
    rbx = v4899;

    // 0x181208f92: imul r10, rcx
    r10 = t147;

    // 0x181208fc2: mov r8, r13
    r8 = v4133;

    // 0x181208fc5: xor r8, rdi
    r8 = v5153;

    // 0x181208fcc: mov rcx, r8
    rcx = v5164;

    // 0x181208fd3: mov r11, r8
    r11 = v5164;

    // 0x181208fdd: mov rcx, qword ptr [rbp - 8]
    rcx = v3388;

    // 0x181208fe1: mov r14, qword ptr [rbp - 0x30]
    r14 = v4164;

    // 0x18120901c: mov r8, r13
    r8 = v4133;

    // 0x18120901f: xor r8, rdi
    r8 = v5264;

    // 0x181209026: mov rcx, r8
    rcx = v5275;

    // 0x18120902d: mov r9, r8
    r9 = v5275;

    // 0x181209074: mov r9, r13
    r9 = v4133;

    // 0x181209077: xor r9, r8
    r9 = v5378;

    // 0x18120907e: mov rcx, r9
    rcx = v5389;

    // 0x181209085: mov r11, r9
    r11 = v5389;

    // 0x18120909d: add r10, rax
    r10 = t148;

    // 0x1812090a0: mov rax, r11
    rax = v5429;

    // 0x1812090a3: sub rax, r10
    rax = t149;

    // 0x1812090b0: xor r12, rsi
    r12 = t150;

    // 0x1812090b3: imul r12, rsi
    r12 = t151;

    // 0x1812090b7: mov rcx, r12
    rcx = v5474;

    // 0x1812090ba: shr rcx, 0x3c
    rcx = t152;

    // 0x1812090be: mov r8, r12
    r8 = v5474;

    // 0x1812090c1: shr r8, 0x20
    r8 = t153;

    // 0x1812090c5: shr r8, cl
    r8 = t154;

    // 0x1812090d2: add r9, rax
    r9 = t155;

    // 0x1812090d5: xor r8, r12
    r8 = t156;

    // 0x1812090d8: imul r8, rsi
    r8 = t157;

    // 0x1812090dc: xor r8, rdx
    r8 = t158;

    // 0x1812090df: mov rcx, r8
    rcx = v5524;

    // 0x1812090f7: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3473;

    // 0x181209100: lea rsi, [r10 + r9]
    rsi = v5447;

    // 0x18120910e: sub r8, rsi
    r8 = t159;

    // 0x18120911c: mov rax, rcx
    rax = v5531;

    // 0x18120911f: sub rax, r10
    rax = t160;

    // 0x181209122: sub rax, r9
    rax = v5610;

    // 0x181209125: sub rax, r8
    rax = v5618;

    // 0x181209132: mov r14, r13
    r14 = v4133;

    // 0x181209135: xor r14, rdx
    r14 = v5634;

    // 0x18120913c: mov rcx, r14
    rcx = v5645;

    // 0x181209143: mov r11, r14
    r11 = v5645;

    // 0x181209157: add rdi, rax
    rdi = t161;

    // 0x18120916b: mov r14, r13
    r14 = v4133;

    // 0x18120916e: mov r12, r13
    r12 = v4133;

    // 0x181209171: xor r14, rdx
    r14 = v5695;

    // 0x181209178: mov rcx, r14
    rcx = v5708;

    // 0x18120917f: mov rax, r14
    rax = v5708;

    // 0x181209190: mov r13, qword ptr [rbp - 0x28]
    r13 = v3925;

    // 0x181209197: mov r15, rbx
    r15 = v5568;

    // 0x18120919e: mov rbx, r13
    rbx = v5750;

    // 0x1812091c0: mov r11, r12
    r11 = v5699;

    // 0x1812091c3: mov r14, r12
    r14 = v5699;

    // 0x1812091c6: xor r14, r13
    r14 = v5791;

    // 0x1812091cd: mov rcx, r14
    rcx = v5804;

    // 0x1812091d4: mov r12, r14
    r12 = v5804;

    // 0x181209209: mov r14, r11
    r14 = v5793;

    // 0x181209213: xor r14, r15
    r14 = v5877;

    // 0x18120921a: mov rcx, r14
    rcx = v5899;

    // 0x181209221: mov r12, r14
    r12 = v5899;

    // 0x181209256: xor r11, r14
    r11 = v5972;

    // 0x18120925d: mov rcx, r11
    rcx = v5981;

    // 0x181209264: mov r13, r11
    r13 = v5981;

    // 0x18120927b: mov rax, r13
    rax = v6028;

    // 0x18120927e: sub rax, r10
    rax = t162;

    // 0x181209281: sub rax, r9
    rax = v6037;

    // 0x181209284: sub rax, r8
    rax = v6045;

    // 0x181209287: sub rax, rdi
    rax = v6053;

    // 0x181209294: add rcx, rax
    rcx = t163;

    // 0x181209297: add rsi, qword ptr [rbp - 0x40]
    rsi = t164;

    // 0x18120929b: add rsi, r8
    rsi = v6079;

    // 0x18120929e: add rsi, rdi
    rsi = v6087;

    // 0x1812092ab: add rax, rsi
    rax = t165;

    // 0x1812092b2: add rax, rcx
    rax = v6105;

    // 0x1812092b5: mov r10, rax
    r10 = v6117;

    // 0x1812092c0: mov rdx, rbx
    rdx = v5763;

    // 0x1812092c3: mov rcx, qword ptr [rbp - 8]
    rcx = v5591;

    // 0x1812092c7: or rdx, rcx
    rdx = v6151;

    // 0x1812092ca: or rdx, r15
    rdx = v6010;

    // 0x1812092d7: mov rax, qword ptr [rbp - 0xc0]
    rax = v4029;

    // 0x1812092de: imul rsi, rax
    rsi = t166;

    // 0x1812092e6: add rsi, rax
    rsi = v6169;

    // 0x1812092f3: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4042;

    // 0x1812092fa: sub rax, rdi
    rax = t167;

    // 0x18120930b: imul r8, rdi
    r8 = t168;

    // 0x18120930f: lea rcx, [rax + rdi]
    rcx = v6189;

    // 0x181209313: sub r8, rax
    r8 = v6205;

    // 0x181209316: mov rax, rbx
    rax = v5763;

    // 0x181209319: or rax, r15
    rax = v6010;

    // 0x181209320: add r8, rcx
    r8 = v6209;

    // 0x181209323: mov r11, qword ptr [rbp - 0xa0]
    r11 = v5235;

    // 0x181209331: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4055;

    // 0x181209338: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2914;

    // 0x18120933c: sub r14, rbx
    r14 = t169;

    // 0x18120933f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2813;

    // 0x18120934b: mov r9, qword ptr [rbp - 0x80]
    r9 = v2832;

    // 0x18120934f: mov rdi, r9
    rdi = v6274;

    // 0x181209352: or rdi, rcx
    rdi = v6267;

    // 0x18120935c: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3574;

    // 0x181209374: setne r8b
    r8 = t170;

    // 0x181209378: mov r11, qword ptr [rbp - 0x48]
    r11 = v3222;

    // 0x18120937c: mov r10d, r11d
    r10 = t171;

    // 0x18120937f: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3118;

    // 0x181209386: or r10b, sil
    r10 = t172;

    // 0x181209389: or r11, r9
    r11 = v6329;

    // 0x18120938c: or r11, rsi
    r11 = t173;

    // 0x18120938f: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3335;

    // 0x181209396: or r11, rsi
    r11 = t174;

    // 0x18120939d: or r8b, r9b
    r8 = t170;

    // 0x1812093a0: or sil, r9b
    rsi = t47;

    // 0x1812093a3: or sil, r10b
    rsi = t175;

    // 0x1812093a6: movzx esi, sil
    rsi = t176;

    // 0x1812093b3: or rsi, rdx
    rsi = v6160;

    // 0x1812093ba: add rsi, rbx
    rsi = v6251;

    // 0x1812093d3: mov r10, qword ptr [rbp - 0x110]
    r10 = v3505;

    // 0x1812093da: imul rsi, r10
    rsi = t177;

    // 0x1812093de: mov r11, qword ptr [rbp - 0x38]
    r11 = v5084;

    // 0x1812093e2: or rdi, r11
    rdi = v6458;

    // 0x1812093e5: mov r14, qword ptr [rbp - 0x10]
    r14 = v5546;

    // 0x1812093e9: or rdi, r14
    rdi = v6460;

    // 0x1812093ec: imul rdi, r10
    rdi = t178;

    // 0x1812093fa: mov r9, rdi
    r9 = v6476;

    // 0x1812093fd: imul r9, r8
    r9 = t179;

    // 0x181209401: add r9, rsi
    r9 = t180;

    // 0x181209408: imul rsi, r10
    rsi = t181;

    // 0x18120940c: add rsi, qword ptr [rbp - 0x90]
    rsi = v6498;

    // 0x181209413: imul rdi, rdx
    rdi = t182;

    // 0x181209417: add rsi, rdi
    rsi = t183;

    // 0x18120941a: imul r8, r10
    r8 = t184;

    // 0x18120941e: add r8, rdi
    r8 = t185;

    // 0x181209421: mov rdx, qword ptr [rbp - 8]
    rdx = v5591;

    // 0x181209429: add r9, rsi
    r9 = v6488;

    // 0x18120942c: sub r8, rsi
    r8 = v6526;

    // 0x181209433: add r8, r9
    r8 = v6540;

    // 0x18120943e: mov r8, qword ptr [rbp - 0x140]
    r8 = v3443;

    // 0x181209445: or r8, rcx
    r8 = v6579;

    // 0x181209448: or r8, rax
    r8 = v6581;

    // 0x18120944b: or rax, rdx
    rax = v6534;

    // 0x18120944e: or rax, r14
    rax = v6467;

    // 0x181209451: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6359;

    // 0x181209455: or rdx, rax
    rdx = v6609;

    // 0x181209462: imul rcx, rdx
    rcx = t186;

    // 0x181209470: add rdx, rcx
    rdx = t187;

    // 0x181209473: imul rdx, rbx
    rdx = t188;

    // 0x181209489: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4068;

    // 0x181209490: mov rdx, rdi
    rdx = v6651;

    // 0x181209493: imul rdx, rcx
    rdx = t189;

    // 0x181209497: add rcx, rdx
    rcx = t190;

    // 0x18120949a: inc rcx
    rcx = t191;

    // 0x1812094a7: mov rsi, rdi
    rsi = v6651;

    // 0x1812094aa: mov r9, rdi
    r9 = v6651;

    // 0x1812094ad: imul rsi, rdx
    rsi = t192;

    // 0x1812094b4: imul rdx, qword ptr [rbp - 0xf0]
    rdx = t193;

    // 0x1812094bc: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4901;

    // 0x1812094c3: imul rcx, r14
    rcx = v6667;

    // 0x1812094c7: sub rsi, rcx
    rsi = t194;

    // 0x1812094d4: add rdi, rsi
    rdi = t195;

    // 0x1812094d7: add rdi, rdx
    rdi = t196;

    // 0x1812094da: imul rdi, r11
    rdi = t197;

    // 0x1812094de: mov rbx, r11
    rbx = v6458;

    // 0x1812094e1: add rdi, rcx
    rdi = t198;

    // 0x1812094e4: add r9, rdi
    r9 = t199;

    // 0x1812094e7: neg rdi
    rdi = t200;

    // 0x1812094ee: add rdi, r9
    rdi = v6741;

    // 0x1812094f9: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3984;

    // 0x181209500: imul rcx, r8
    rcx = v6780;

    // 0x181209519: mov rax, qword ptr [rbp - 0xf8]
    rax = v4081;

    // 0x181209520: sub rax, r10
    rax = t201;

    // 0x181209523: imul rax, r8
    rax = v6809;

    // 0x181209527: add rax, r10
    rax = t202;

    // 0x18120953e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2862;

    // 0x18120954b: mov eax, dword ptr [rbp - 0x60]
    rax = t203;

    // 0x18120954e: and eax, ecx
    rax = t204;

    // 0x181209550: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3235;

    // 0x181209557: and ecx, dword ptr [rbp - 0x5c]
    rcx = t205;

    // 0x18120955a: and ecx, eax
    rcx = t206;

    // 0x18120955c: or ecx, esi
    rcx = t206;

    // 0x181209566: or ecx, eax
    rcx = t207;

    // 0x181209568: mov r10, qword ptr [rbp - 0x28]
    r10 = v5763;

    // 0x18120956c: or ecx, r10d
    rcx = t207;

    // 0x181209579: imul rsi, rcx
    rsi = t208;

    // 0x18120957d: mov rax, rcx
    rax = v6940;

    // 0x18120958a: mul rcx
    rax = t209;
    rdx = t210;

    // 0x18120958d: mov rcx, rax
    rcx = v6957;

    // 0x181209590: add rdx, rsi
    rdx = t211;

    // 0x18120959d: add rcx, rax
    rcx = t212;

    // 0x1812095aa: adc rsi, rdx
    rsi = t213;

    // 0x1812095ad: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4107;

    // 0x1812095b8: mov rax, rcx
    rax = v6974;

    // 0x1812095be: mov rdi, qword ptr [rbp - 0x130]
    rdi = v4094;

    // 0x1812095c9: add rdx, rdi
    rdx = v7007;

    // 0x1812095cc: add rdx, rsi
    rdx = v6994;

    // 0x1812095e9: mov r11, qword ptr [rbp - 0x138]
    r11 = v4120;

    // 0x1812095f3: imul rcx, r14
    rcx = v7053;

    // 0x1812095f7: mov rax, qword ptr [rbp - 0x40]
    rax = v4003;

    // 0x1812095fe: mov r8, rax
    r8 = v7067;

    // 0x181209615: imul rcx, rbx
    rcx = t214;

    // 0x181209619: sub r8, rcx
    r8 = t215;

    // 0x181209626: add rsi, r8
    rsi = t216;

    // 0x181209629: add rsi, qword ptr [rbp - 0x30]
    rsi = t217;

    // 0x181209632: mov r9, r8
    r9 = v7101;

    // 0x181209635: sub r9, rsi
    r9 = v7131;

    // 0x181209642: add rdi, r9
    rdi = t218;

    // 0x181209645: add r8, qword ptr [rbp - 0xb0]
    r8 = t219;

    // 0x181209651: sub r8, rsi
    r8 = v7151;

    // 0x181209654: sub r8, rdi
    r8 = v7163;

    // 0x181209661: add r9, r8
    r9 = t220;

    // 0x181209668: lea r8, [rcx + rsi]
    r8 = v7097;

    // 0x18120966c: add r8, rdx
    r8 = t221;

    // 0x18120966f: add r8, rdi
    r8 = v7195;

    // 0x181209672: add r8, r9
    r8 = v7203;

    // 0x18120967f: sub r10, r8
    r10 = t222;

    // 0x181209682: add rcx, rdx
    rcx = t223;

    // 0x181209685: add rcx, rsi
    rcx = v7229;

    // 0x181209688: add rcx, rdi
    rcx = v7237;

    // 0x18120968b: add rcx, r9
    rcx = v7245;

    // 0x181209692: add rcx, r10
    rcx = v7253;

    // 0x1812096a7: imul rcx, r14
    rcx = v7284;

    // 0x1812096b5: imul rdx, r14
    rdx = v7290;

    // 0x1812096c6: mov r8, rbx
    r8 = v6731;

    // 0x1812096c9: imul rsi, rbx
    rsi = t224;

    // 0x1812096cd: add rcx, rsi
    rcx = t225;

    // 0x1812096d0: sub rdx, rsi
    rdx = t226;

    // 0x1812096dd: add rsi, rdx
    rsi = t227;

    // 0x1812096e4: add rsi, rcx
    rsi = v7312;

    // 0x1812096fc: imul rcx, r14
    rcx = v7363;

    // 0x181209713: add rcx, qword ptr [rbp - 0xe8]
    rcx = t228;

    // 0x18120971d: imul rcx, rbx
    rcx = t229;

    // 0x181209721: add r11, rcx
    r11 = t230;

    // 0x181209724: sub rax, rcx
    rax = t231;

    // 0x181209731: add rcx, rax
    rcx = t232;

    // 0x181209738: add rcx, r11
    rcx = v7421;

    // 0x181209760: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4846;

    // 0x181209768: mov rbx, qword ptr [rbp - 0x148]
    rbx = v4016;

    // 0x18120976f: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4003;

    // 0x181209783: add rcx, rax
    rcx = v7511;

    // 0x1812097b4: add rcx, rdx
    rcx = v7550;

    // 0x1812097b7: imul rcx, r14
    rcx = v7552;

    // 0x1812097cb: imul rsi, r8
    rsi = t233;

    // 0x1812097cf: sub rdx, rsi
    rdx = t234;

    // 0x1812097dc: lea r8, [rdx + rdi]
    r8 = t235;

    // 0x1812097e5: sub rdx, r8
    rdx = v7586;

    // 0x1812097f2: add r9, rdx
    r9 = t236;

    // 0x1812097fa: sub rdx, r9
    rdx = v7602;

    // 0x1812097fd: add rdi, rdx
    rdi = t237;

    // 0x181209805: sub rdx, rdi
    rdx = v7624;

    // 0x181209812: add r10, rdx
    r10 = t238;

    // 0x181209819: add rax, rbx
    rax = v7497;

    // 0x18120981f: add rax, rsi
    rax = t239;

    // 0x181209822: add rax, r8
    rax = v7682;

    // 0x181209825: add rax, r9
    rax = v7690;

    // 0x181209828: add rax, rdi
    rax = v7698;

    // 0x18120982b: add rax, r10
    rax = v7706;

    // 0x18120982e: add rax, qword ptr [rbp - 0x18]
    rax = t240;

    // 0x18120983c: add rcx, rax
    rcx = t241;

    // 0x181209846: pop rbp
    rbp = v2057;

    // 0x1814e59a1: mov rbp, rsp
    rbp = v7753;

    // 0x1814e59ab: mov rax, qword ptr [r12 + 0xc8]
    rax = v6429;

    // 0x1814e59b7: mov rsi, r12
    rsi = v6292;

    // 0x1814e59ba: mov r12, qword ptr [r12 + 0x170]
    r12 = v6788;

    // 0x1814e59cc: mov r14, qword ptr [rsi + 0x1a8]
    r14 = v7451;

    // 0x1814e59e6: seta dil
    rdi = t242;

    // 0x1814e59ea: imul rdx, rdi
    rdx = t243;

    // 0x1814e59fc: mov rax, r12
    rax = v7790;

    // 0x1814e59ff: xor rax, rdx
    rax = v7849;

    // 0x1814e5a06: mov rcx, rax
    rcx = v7860;

    // 0x1814e5a0d: mov r13, rax
    r13 = v7860;

    // 0x1814e5a21: mov r9, r12
    r9 = v7790;

    // 0x1814e5a24: xor r9, r8
    r9 = v7889;

    // 0x1814e5a2b: mov rcx, r9
    rcx = v7900;

    // 0x1814e5a32: mov r10, r9
    r10 = v7900;

    // 0x1814e5a39: mov r15, qword ptr [rsi + 0x78]
    r15 = v6179;

    // 0x1814e5a68: mov r9, r12
    r9 = v7790;

    // 0x1814e5a6b: xor r9, r8
    r9 = v7969;

    // 0x1814e5a72: mov rcx, r9
    rcx = v7980;

    // 0x1814e5a79: mov r10, r9
    r10 = v7980;

    // 0x1814e5a80: mov edx, edi
    rdx = t244;

    // 0x1814e5a85: and dl, r14b
    rdx = t245;

    // 0x1814e5ab2: mov r9, r12
    r9 = v7790;

    // 0x1814e5ab5: xor r9, r8
    r9 = v8059;

    // 0x1814e5abc: mov rcx, r9
    rcx = v8070;

    // 0x1814e5ac3: mov r10, r9
    r10 = v8070;

    // 0x1814e5b07: seta bl
    rbx = t246;

    // 0x1814e5b14: mov r8, r15
    r8 = v7922;

    // 0x1814e5b17: xor r8, rax
    r8 = t247;

    // 0x1814e5b1a: imul r8, rax
    r8 = t248;

    // 0x1814e5b1e: mov rcx, r8
    rcx = v8188;

    // 0x1814e5b21: shr rcx, 0x3c
    rcx = t249;

    // 0x1814e5b25: mov rdi, r8
    rdi = v8188;

    // 0x1814e5b28: shr rdi, 0x20
    rdi = t250;

    // 0x1814e5b2c: shr rdi, cl
    rdi = t251;

    // 0x1814e5b2f: xor rdi, r8
    rdi = t252;

    // 0x1814e5b3c: mov r10, r15
    r10 = v7922;

    // 0x1814e5b3f: xor r10, r9
    r10 = t253;

    // 0x1814e5b42: imul r10, r9
    r10 = t254;

    // 0x1814e5b46: mov rcx, r10
    rcx = v8235;

    // 0x1814e5b49: shr rcx, 0x3c
    rcx = t255;

    // 0x1814e5b4d: mov r8, r10
    r8 = v8235;

    // 0x1814e5b50: shr r8, 0x20
    r8 = t256;

    // 0x1814e5b54: shr r8, cl
    r8 = t257;

    // 0x1814e5b57: imul rdi, rax
    rdi = t258;

    // 0x1814e5b5b: xor r8, r10
    r8 = t259;

    // 0x1814e5b5e: imul r8, r9
    r8 = t260;

    // 0x1814e5b62: xor r8, rdi
    r8 = t261;

    // 0x1814e5b6f: mov r9, r15
    r9 = v7922;

    // 0x1814e5b79: xor r9, rax
    r9 = t262;

    // 0x1814e5b7c: imul r9, rax
    r9 = t263;

    // 0x1814e5b80: mov rcx, r9
    rcx = v8308;

    // 0x1814e5b83: shr rcx, 0x3c
    rcx = t264;

    // 0x1814e5b87: mov r10, r9
    r10 = v8308;

    // 0x1814e5b8a: shr r10, 0x20
    r10 = t265;

    // 0x1814e5b8e: shr r10, cl
    r10 = t266;

    // 0x1814e5b9b: xor rcx, r8
    rcx = t267;

    // 0x1814e5b9e: xor r10, r9
    r10 = t268;

    // 0x1814e5ba1: imul r10, rax
    r10 = t269;

    // 0x1814e5ba5: xor r10, rdi
    r10 = t270;

    // 0x1814e5bb2: xor rax, r10
    rax = t271;

    // 0x1814e5bb5: or rax, rcx
    rax = t272;

    // 0x1814e5bc2: mov r9, r15
    r9 = v7922;

    // 0x1814e5bc5: xor r9, r8
    r9 = t273;

    // 0x1814e5bc8: imul r9, r8
    r9 = t274;

    // 0x1814e5bcc: mov rcx, r9
    rcx = v8391;

    // 0x1814e5bcf: shr rcx, 0x3c
    rcx = t275;

    // 0x1814e5bd3: mov r10, r9
    r10 = v8391;

    // 0x1814e5bd6: shr r10, 0x20
    r10 = t276;

    // 0x1814e5bda: shr r10, cl
    r10 = t277;

    // 0x1814e5bdd: xor r10, r9
    r10 = t278;

    // 0x1814e5be0: imul r10, r8
    r10 = t279;

    // 0x1814e5be4: xor r10, rdi
    r10 = t280;

    // 0x1814e5bf1: xor rcx, r10
    rcx = t281;

    // 0x1814e5bf4: mov r11d, r14d
    r11 = t282;

    // 0x1814e5bf7: and r11d, ebx
    r11 = t283;

    // 0x1814e5c01: or rcx, rax
    rcx = t284;

    // 0x1814e5c09: sete al
    rax = t285;

    // 0x1814e5c0c: and eax, ebx
    rax = t286;

    // 0x1814e5c0e: mov r15, rax
    r15 = v8481;

    // 0x1814e5c24: mov rdx, r14
    rdx = v7802;

    // 0x1814e5c2b: seta sil
    rsi = t287;

    // 0x1814e5c39: mov r9, r12
    r9 = v7790;

    // 0x1814e5c3c: xor r9, rax
    r9 = v8533;

    // 0x1814e5c43: mov rcx, r9
    rcx = v8544;

    // 0x1814e5c4a: mov r8, r9
    r8 = v8544;

    // 0x1814e5c65: mov r9, r12
    r9 = v7790;

    // 0x1814e5c68: xor r9, rax
    r9 = v8584;

    // 0x1814e5c6f: mov rcx, r9
    rcx = v8595;

    // 0x1814e5c76: mov r10, r9
    r10 = v8595;

    // 0x1814e5c87: mov ebx, edx
    rbx = t288;

    // 0x1814e5c89: and bl, sil
    rbx = t289;

    // 0x1814e5c9f: sete dl
    rdx = t290;

    // 0x1814e5caf: mov r8, r12
    r8 = v7790;

    // 0x1814e5cb2: xor r8, rax
    r8 = v8675;

    // 0x1814e5cb9: mov rcx, r8
    rcx = v8686;

    // 0x1814e5cc0: mov r9, r8
    r9 = v8686;

    // 0x1814e5ce6: mov r14, rcx
    r14 = v8750;

    // 0x1814e5cfa: mov r8, r12
    r8 = v7790;

    // 0x1814e5cfd: xor r8, rax
    r8 = v8765;

    // 0x1814e5d04: mov rcx, r8
    rcx = v8776;

    // 0x1814e5d0b: mov r9, r8
    r9 = v8776;

    // 0x1814e5d1c: and dl, r14b
    rdx = t290;

    // 0x1814e5d1f: and dl, sil
    rdx = t290;

    // 0x1814e5d46: movzx ecx, bl
    rcx = t291;

    // 0x1814e5d4d: mov rdx, rax
    rdx = v8860;

    // 0x1814e5d50: or rdx, rcx
    rdx = v8880;

    // 0x1814e5d5a: movzx eax, r11b
    rax = t292;

    // 0x1814e5d62: mov rcx, rax
    rcx = v8915;

    // 0x1814e5d65: or rcx, r15
    rcx = t293;

    // 0x1814e5d68: or rcx, rdx
    rcx = t294;

    // 0x1814e5d6b: or rcx, qword ptr [rbp - 0x30]
    rcx = v8937;

    // 0x1814e5d76: movzx eax, byte ptr [rbp - 0x10]
    rax = t295;

    // 0x1814e5d7e: mov rdx, rcx
    rdx = v8944;

    // 0x1814e5d81: or rdx, rax
    rdx = t296;

    // 0x1814e5d92: imul rax, rdx
    rax = t297;

    // 0x1814e5da0: add rcx, rax
    rcx = t298;

    // 0x1814e5da3: mov rsi, rcx
    rsi = v9005;

    // 0x1814e5db0: mov r8, r12
    r8 = v7790;

    // 0x1814e5db3: xor r8, rax
    r8 = v9015;

    // 0x1814e5dba: mov rcx, r8
    rcx = v9026;

    // 0x1814e5dc1: mov r9, r8
    r9 = v9026;

    // 0x1814e5dd5: mov r14, r12
    r14 = v7790;

    // 0x1814e5dd8: xor r14, rbx
    r14 = v9055;

    // 0x1814e5ddf: mov rcx, r14
    rcx = v9066;

    // 0x1814e5de6: mov rdx, r14
    rdx = v9066;

    // 0x1814e5e18: mov r9, r12
    r9 = v7790;

    // 0x1814e5e1b: xor r9, rax
    r9 = v9134;

    // 0x1814e5e22: mov rcx, r9
    rcx = v9145;

    // 0x1814e5e29: mov r14, r9
    r14 = v9145;

    // 0x1814e5e54: mov r9, r12
    r9 = v7790;

    // 0x1814e5e57: xor r9, rax
    r9 = v9201;

    // 0x1814e5e5e: mov rcx, r9
    rcx = v9212;

    // 0x1814e5e65: mov r14, r9
    r14 = v9212;

    // 0x1814e5e80: xor rcx, qword ptr [rbp - 0x20]
    rcx = t299;

    // 0x1814e5e84: mov rax, qword ptr [rbp - 0x58]
    rax = v7788;

    // 0x1814e5e88: add rcx, qword ptr [rax + 0xc0]
    rcx = t300;

    // 0x1814e5ea6: mov r11, qword ptr [rax + 0xf0]
    r11 = v6560;

    // 0x1814e5ebb: imul r11, r9
    r11 = t301;

    // 0x1814e5ec6: imul rsi, qword ptr [rax + 0x120]
    rsi = t302;

    // 0x1814e5ed5: mov r14, qword ptr [rax + 0xb8]
    r14 = v6232;

    // 0x1814e5edc: mov r9, rax
    r9 = v9261;

    // 0x1814e5edf: add r14, r11
    r14 = t303;

    // 0x1814e5ef4: mov r15, r12
    r15 = v7790;

    // 0x1814e5ef7: xor r15, rbx
    r15 = v9371;

    // 0x1814e5efe: mov rcx, r15
    rcx = v9382;

    // 0x1814e5f05: mov r11, r15
    r11 = v9382;

    // 0x1814e5f30: mov rsi, rcx
    rsi = v9443;

    // 0x1814e5f44: mov rdx, r12
    rdx = v7790;

    // 0x1814e5f47: xor rdx, rax
    rdx = v9463;

    // 0x1814e5f4e: mov rcx, rdx
    rcx = v9474;

    // 0x1814e5f55: mov r11, rdx
    r11 = v9474;

    // 0x1814e5f77: sub rax, r8
    rax = v9525;

    // 0x1814e5f7a: imul rax, qword ptr [rbp - 0x10]
    rax = t304;

    // 0x1814e5f7f: add rax, r8
    rax = v9535;

    // 0x1814e5f82: sub r11, rax
    r11 = t305;

    // 0x1814e5f8f: add rdx, r11
    rdx = t306;

    // 0x1814e5fa1: mov r15, qword ptr [rbp - 0xb0]
    r15 = v7922;

    // 0x1814e5fa8: mov r8, r15
    r8 = v9571;

    // 0x1814e5fab: xor r8, rsi
    r8 = t307;

    // 0x1814e5fae: imul r8, rsi
    r8 = t308;

    // 0x1814e5fb2: mov rcx, r8
    rcx = v9582;

    // 0x1814e5fb5: shr rcx, 0x3c
    rcx = t309;

    // 0x1814e5fb9: mov r11, r8
    r11 = v9582;

    // 0x1814e5fbc: shr r11, 0x20
    r11 = t310;

    // 0x1814e5fc0: shr r11, cl
    r11 = t311;

    // 0x1814e5fc3: add rdx, rax
    rdx = v9539;

    // 0x1814e5fc6: xor r11, r8
    r11 = t312;

    // 0x1814e5fc9: imul r11, rsi
    r11 = t313;

    // 0x1814e5fcd: xor r11, rdi
    r11 = t314;

    // 0x1814e5fe1: sub rsi, rdx
    rsi = t315;

    // 0x1814e5fe4: imul rsi, qword ptr [rbp - 0x70]
    rsi = t316;

    // 0x1814e5fe9: mov rax, r11
    rax = v9630;

    // 0x1814e5fec: sub rax, rdx
    rax = t317;

    // 0x1814e5fef: sub rax, rsi
    rax = t318;

    // 0x1814e5ffc: add r8, rax
    r8 = t319;

    // 0x1814e6009: xor r12, rax
    r12 = v9690;

    // 0x1814e6010: mov rcx, r12
    rcx = v9699;

    // 0x1814e6017: mov rbx, r12
    rbx = v9699;

    // 0x1814e602b: imul r8, qword ptr [rbp - 0x28]
    r8 = t320;

    // 0x1814e6030: lea rax, [rsi + r8]
    rax = t321;

    // 0x1814e6034: add rax, rdx
    rax = t322;

    // 0x1814e6037: mov rcx, rbx
    rcx = v9739;

    // 0x1814e603a: sub rcx, rdx
    rcx = t323;

    // 0x1814e603d: sub rcx, rsi
    rcx = t324;

    // 0x1814e6040: sub rcx, r8
    rcx = t325;

    // 0x1814e604d: sub rdx, rax
    rdx = t326;

    // 0x1814e6050: imul rdx, qword ptr [rbp - 0x78]
    rdx = t327;

    // 0x1814e6055: sub rcx, rdx
    rcx = t328;

    // 0x1814e6062: add rsi, rcx
    rsi = t329;

    // 0x1814e6065: mov rcx, qword ptr [r9]
    rcx = v6125;

    // 0x1814e606f: add rax, rcx
    rax = t330;

    // 0x1814e6072: add rax, rdx
    rax = t331;

    // 0x1814e607f: add rcx, rax
    rcx = t332;

    // 0x1814e6087: add rcx, rsi
    rcx = v9849;

    // 0x1814e608a: mov r8, rcx
    r8 = v9861;

    // 0x1814e6094: mov r11, qword ptr [rbp - 0x68]
    r11 = v7775;

    // 0x1814e60a0: mov rdx, rax
    rdx = v9884;

    // 0x1814e60d5: or rcx, rsi
    rcx = v9971;

    // 0x1814e60d8: mov rdx, qword ptr [r9 + 0x38]
    rdx = v2050;

    // 0x1814e60dc: sub rdx, rcx
    rdx = v9985;

    // 0x1814e60df: imul rdx, qword ptr [rbp - 0x50]
    rdx = t333;

    // 0x1814e60e4: add rdx, rcx
    rdx = v9995;

    // 0x1814e60e7: mov rax, qword ptr [r9 + 0x50]
    rax = v2234;

    // 0x1814e60f2: mov rcx, qword ptr [r9 + 0x80]
    rcx = v2049;

    // 0x1814e60f9: mov rdi, qword ptr [r9 + 0xf8]
    rdi = v6634;

    // 0x1814e6100: mov rsi, qword ptr [r9 + 0x188]
    rsi = v7019;

    // 0x1814e6107: mov rax, qword ptr [r9 + 0x180]
    rax = v7000;

    // 0x1814e6112: mov eax, dword ptr [r9 + 0x198]
    rax = t334;

    // 0x1814e611d: mov r10, qword ptr [rbp - 0x18]
    r10 = v7834;

    // 0x1814e6121: mov rax, qword ptr [r10 + r11]
    rax = t335;

    // 0x1814e6130: mov r10, r9
    r10 = v9345;

    // 0x1814e613d: imul r8, qword ptr [rbp - 0x40]
    r8 = t336;

    // 0x1814e6142: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8964;

    // 0x1814e6146: imul r14, rdx
    r14 = t337;

    // 0x1814e614a: mov r11, r15
    r11 = v9571;

    // 0x1814e614d: mov rax, qword ptr [rbp - 0x88]
    rax = v9313;

    // 0x1814e6154: add r11, rax
    r11 = t338;

    // 0x1814e6157: sub r11, r14
    r11 = t339;

    // 0x1814e615a: add r14, r8
    r14 = t340;

    // 0x1814e615d: mov r9, qword ptr [rbp - 0xa8]
    r9 = v8944;

    // 0x1814e6164: imul r11, r9
    r11 = t341;

    // 0x1814e6168: add r11, r14
    r11 = t342;

    // 0x1814e6179: add r11, rax
    r11 = t343;

    // 0x1814e6186: mov rax, qword ptr [rbp - 0x20]
    rax = v7802;

    // 0x1814e618a: xor r14, rax
    r14 = t344;

    // 0x1814e618d: mov r15, qword ptr [rbp - 0x98]
    r15 = v9263;

    // 0x1814e6194: add r11, r15
    r11 = t345;

    // 0x1814e6197: sub r15, r14
    r15 = t346;

    // 0x1814e61a4: add r12, r15
    r12 = t347;

    // 0x1814e61a7: imul r12, rdx
    r12 = t348;

    // 0x1814e61ab: sub rcx, r14
    rcx = t349;

    // 0x1814e61ae: sub rcx, r12
    rcx = t350;

    // 0x1814e61bb: add r15, rcx
    r15 = t351;

    // 0x1814e61be: add r12, r14
    r12 = t352;

    // 0x1814e61cb: add r14, r12
    r14 = t353;

    // 0x1814e61ce: imul r15, r9
    r15 = t354;

    // 0x1814e61d2: mov ecx, eax
    rcx = t355;

    // 0x1814e61d4: xor cl, 0x24
    rcx = t356;

    // 0x1814e61d7: add cl, 0x9e
    rcx = t357;

    // 0x1814e61da: mov r13, qword ptr [rbp - 0x68]
    r13 = v7775;

    // 0x1814e61de: mov r12, r13
    r12 = v10276;

    // 0x1814e61e1: shr r12, cl
    r12 = t358;

    // 0x1814e61e4: add r14, r15
    r14 = t359;

    // 0x1814e61ee: sub r13, r12
    r13 = t360;

    // 0x1814e61f1: mov rax, qword ptr [rbp - 0x50]
    rax = v8979;

    // 0x1814e61f5: imul r13, rax
    r13 = t361;

    // 0x1814e61f9: add r13, r12
    r13 = t362;

    // 0x1814e6210: imul rcx, qword ptr [rbp - 0x40]
    rcx = t363;

    // 0x1814e6215: imul r11, rdx
    r11 = t364;

    // 0x1814e6219: add r8, r11
    r8 = t365;

    // 0x1814e621c: sub rcx, r11
    rcx = t366;

    // 0x1814e621f: imul rcx, r9
    rcx = t367;

    // 0x1814e6223: add rcx, r8
    rcx = t368;

    // 0x1814e622d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10055;

    // 0x1814e6231: sub rdi, rcx
    rdi = t369;

    // 0x1814e6234: imul rdi, rax
    rdi = t370;

    // 0x1814e6238: add rdi, rcx
    rdi = t371;

    // 0x1814e6242: mov rdi, r10
    rdi = v10090;

    // 0x1814e6248: mov r8, qword ptr [rbp - 0x80]
    r8 = v10026;

    // 0x1814e624c: mov r10, r8
    r10 = v10437;

    // 0x1814e6252: sbb r9, rsi
    r9 = v10430;

    // 0x1814e6262: add rcx, qword ptr [rbp - 0x48]
    rcx = v10040;

    // 0x1814e6270: mov rax, rcx
    rax = v10466;

    // 0x1814e6273: mul r14
    rax = t372;
    rdx = t373;

    // 0x1814e627a: add r14, rdx
    r14 = v10479;

    // 0x1814e6287: imul rdx, rcx
    rdx = t374;

    // 0x1814e628b: add r14, rdx
    r14 = t375;

    // 0x1814e628e: sub rax, r8
    rax = v10478;

    // 0x1814e6291: sbb r14, rsi
    r14 = t376;

    // 0x1814e6294: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v9328;

    // 0x1814e62a2: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8451;

    // 0x1814e62a9: imul r14, rdx
    r14 = t377;

    // 0x1814e62ad: imul rax, rdx
    rax = t378;

    // 0x1814e62b1: add r8, rax
    r8 = v10544;

    // 0x1814e62b4: mov r11, r14
    r11 = v10540;

    // 0x1814e62b7: adc r11, rsi
    r11 = t379;

    // 0x1814e62ba: sub r10, rax
    r10 = t380;

    // 0x1814e62bd: sbb r9, r14
    r9 = t381;

    // 0x1814e62c0: mov r15, r10
    r15 = v10566;

    // 0x1814e62c3: add r15, rcx
    r15 = t382;

    // 0x1814e62c6: mov r14, r9
    r14 = v10574;

    // 0x1814e62c9: adc r14, rsi
    r14 = t383;

    // 0x1814e62cc: mov rax, qword ptr [rbp - 0x20]
    rax = v7802;

    // 0x1814e62d0: mov edx, dword ptr [rbp - 0x34]
    rdx = t384;

    // 0x1814e62d3: and eax, edx
    rax = t385;

    // 0x1814e62d5: or eax, dword ptr [rbp - 0x28]
    rax = t386;

    // 0x1814e62d8: imul r14, rax
    r14 = t387;

    // 0x1814e62dc: imul r15, rax
    r15 = t388;

    // 0x1814e62e0: add r8, r15
    r8 = t389;

    // 0x1814e62e3: adc r11, r14
    r11 = t390;

    // 0x1814e62ed: mov eax, edx
    rax = t384;

    // 0x1814e62ef: and al, dil
    rax = t391;

    // 0x1814e62f5: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v8750;

    // 0x1814e6308: imul r12, rcx
    r12 = t392;

    // 0x1814e6316: mov rax, rcx
    rax = v10466;

    // 0x1814e6319: mul r13
    rax = t393;
    rdx = t394;

    // 0x1814e6320: add rsi, rdx
    rsi = v10687;

    // 0x1814e6323: add rsi, r12
    rsi = t395;

    // 0x1814e6326: add rax, r10
    rax = t396;

    // 0x1814e6329: adc rsi, r9
    rsi = t397;

    // 0x1814e632c: sub rax, r15
    rax = t398;

    // 0x1814e632f: sbb rsi, r14
    rsi = t399;

    // 0x1814e633a: add rax, r8
    rax = v10631;

    // 0x1814e633d: adc rsi, r11
    rsi = t400;

    // 0x1814e6340: mov r12, qword ptr [rbp - 0x58]
    r12 = v7788;

    // 0x1814e635e: add rax, qword ptr [rbp - 0x48]
    rax = t401;

    // 0x1814e636c: mov r9, qword ptr [rbp - 0x28]
    r9 = v8481;

    // 0x1814e6370: imul rcx, r9
    rcx = t402;

    // 0x1814e6374: add rax, rcx
    rax = t403;

    // 0x1814e6381: imul rcx, r9
    rcx = t404;

    // 0x1814e638f: add rdx, rcx
    rdx = t405;

    // 0x1814e6392: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v8895;

    // 0x1814e6399: imul rax, rsi
    rax = t406;

    // 0x1814e639d: add rdx, rax
    rdx = t407;

    // 0x1814e63b2: add rax, qword ptr [rbp - 0xc0]
    rax = t408;

    // 0x1814e63b9: imul rax, r9
    rax = t409;

    // 0x1814e63bd: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v9818;

    // 0x1814e63c4: add rax, rdi
    rax = t410;

    // 0x1814e63d1: sub rcx, rax
    rcx = t411;

    // 0x1814e63d4: imul rcx, rsi
    rcx = t412;

    // 0x1814e63e2: add rdx, rax
    rdx = t413;

    // 0x1814e63e5: add rdx, rcx
    rdx = t414;

    // 0x1814e63f0: mov rcx, qword ptr [rbp - 0x90]
    rcx = v10007;

    // 0x1814e6407: mov rdx, rdi
    rdx = v10872;

    // 0x1814e640a: add rdx, rcx
    rdx = t415;

    // 0x1814e640d: mov rbx, rcx
    rbx = v10925;

    // 0x1814e641a: add rcx, rdx
    rcx = t416;

    // 0x1814e641d: mov r11, qword ptr [rbp - 0x60]
    r11 = v8860;

    // 0x1814e6425: add rcx, rax
    rcx = v10959;

    // 0x1814e643a: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v9443;

    // 0x1814e645d: add rcx, rdx
    rcx = v11006;

    // 0x1814e6460: imul rcx, qword ptr [rbp - 0x10]
    rcx = t417;

    // 0x1814e6465: sub rdx, rcx
    rdx = t418;

    // 0x1814e6472: add rsi, rdx
    rsi = t419;

    // 0x1814e647a: sub rdx, rsi
    rdx = v11020;

    // 0x1814e6487: add rdi, rdx
    rdi = t420;

    // 0x1814e648a: imul rdi, qword ptr [rbp - 0x70]
    rdi = t421;

    // 0x1814e648f: sub rdx, rdi
    rdx = t422;

    // 0x1814e649c: add r8, rdx
    r8 = t423;

    // 0x1814e649f: imul r8, r9
    r8 = t424;

    // 0x1814e64a3: sub rdx, r8
    rdx = t425;

    // 0x1814e64b0: add r9, rdx
    r9 = t426;

    // 0x1814e64b3: imul r9, qword ptr [rbp - 0x78]
    r9 = t427;

    // 0x1814e64b8: sub rdx, r9
    rdx = t428;

    // 0x1814e64c5: add r10, rdx
    r10 = t429;

    // 0x1814e64cc: add rax, rbx
    rax = v10955;

    // 0x1814e64cf: add rax, rcx
    rax = t430;

    // 0x1814e64d2: add rax, rsi
    rax = v11138;

    // 0x1814e64d5: add rax, rdi
    rax = t431;

    // 0x1814e64d8: add rax, r8
    rax = t432;

    // 0x1814e64db: add rax, r9
    rax = t433;

    // 0x1814e64de: add rax, r10
    rax = v11170;

    // 0x1814e64eb: add rcx, rax
    rcx = t434;

    // 0x1814e64ee: add rcx, qword ptr [rbp - 0xb8]
    rcx = t435;

    // 0x1814e64fc: pop rbp
    rbp = v7748;

    // 0x1803a84b5: mov rsp, r12
    rsp = v10767;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9999;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10138;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10287;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6232;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10320;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10376;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10409;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10525;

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
    rax = v6788;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6821;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t436;

    // 0x180185f47: mov rsi, r9
    rsi = v11258;

    // 0x180185f4a: mov rdi, rcx
    rdi = v11244;

    // 0x180185f57: mov r15, rcx
    r15 = v11244;

    // 0x180185f5a: imul r15, r14
    r15 = t437;

    // 0x180185f5e: mov r13, r15
    r13 = v11409;

    // 0x180185f61: shr r13, 0x20
    r13 = t438;

    // 0x180185f65: mov rbx, r15
    rbx = v11409;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t439;

    // 0x180185f6c: mov r12, r13
    r12 = v11415;

    // 0x180185f6f: mov ecx, ebx
    rcx = t440;

    // 0x180185f71: shr r12, cl
    r12 = t441;

    // 0x180185f74: xor r12, r15
    r12 = t442;

    // 0x180185f77: imul r12, r14
    r12 = t443;

    // 0x180185f7b: xor r12, rdi
    r12 = t444;

    // 0x180185f7e: shl rsi, 9
    rsi = t445;

    // 0x180185f82: or rsi, r8
    rsi = t446;

    // 0x180185f87: mov rax, rdx
    rax = v11246;

    // 0x180185f8a: mov rcx, rsi
    rcx = v11468;

    // 0x180185f8f: mov r8, rax
    r8 = v11476;

    // 0x1802925d0: mov rax, rcx
    rax = v11478;

    // 0x1802925d3: mov r9, rcx
    r9 = v11478;

    // 0x1802925d6: lea r10, [rip - 0x2925dd]
    r10 = 0x180000000;

    // 0x1802925ea: imul r11, rdx
    r11 = 0x0;

    // 0x180292680: punpcklqdq xmm0, xmm0
    zmm0 = 0x0;

    // 0x180185f97: mov ecx, ebx
    rcx = t447;

    // 0x180185f99: shr r13, cl
    r13 = t448;

    // 0x180185f9c: xor r15, r13
    r15 = t449;

    // 0x180185f9f: imul r15, r14
    r15 = t450;

    // 0x180185fa3: xor r15, rdi
    r15 = t451;

    // 0x180185fb0: imul rax, r12
    rax = t452;

    // 0x180185fbb: neg rax
    rax = t453;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t454;

    // 0x180185fd7: neg rax
    rax = t455;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t456;

    // 0x180185ff3: neg rax
    rax = t457;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t458;

    // 0x18018600f: neg rax
    rax = t459;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t460;

    // 0x18018602e: xor r8, rdi
    r8 = t461;

    // 0x180186031: xor r8, rax
    r8 = t462;

    // 0x18018603e: imul rax, r12
    rax = t463;

    // 0x180186049: sub r9, rax
    r9 = t464;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t465;
    *(uint8_t*)0x7fff001fee4e = t466;
    *(uint8_t*)0x7fff001fee4d = t467;
    *(uint8_t*)0x7fff001fee4c = t468;
    *(uint8_t*)0x7fff001fee4b = t469;
    *(uint8_t*)0x7fff001fee4a = t470;
    *(uint8_t*)0x7fff001fee49 = t471;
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
    *(uint8_t*)0x7fff001fee7f = t472;
    *(uint8_t*)0x7fff001fee7e = t473;
    *(uint8_t*)0x7fff001fee7d = t474;
    *(uint8_t*)0x7fff001fee7c = t475;
    *(uint8_t*)0x7fff001fee7b = t476;
    *(uint8_t*)0x7fff001fee7a = t477;
    *(uint8_t*)0x7fff001fee79 = t478;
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
    *(uint8_t*)0x7fff001fee27 = t479;
    *(uint8_t*)0x7fff001fee26 = t480;
    *(uint8_t*)0x7fff001fee25 = t481;
    *(uint8_t*)0x7fff001fee24 = t482;
    *(uint8_t*)0x7fff001fee23 = t483;
    *(uint8_t*)0x7fff001fee22 = t484;
    *(uint8_t*)0x7fff001fee21 = t485;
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
    *(uint8_t*)0x7fff001feebf = t486;
    *(uint8_t*)0x7fff001feebe = t487;
    *(uint8_t*)0x7fff001feebd = t488;
    *(uint8_t*)0x7fff001feebc = t489;
    *(uint8_t*)0x7fff001feebb = t490;
    *(uint8_t*)0x7fff001feeba = t491;
    *(uint8_t*)0x7fff001feeb9 = t492;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t493;
    *(uint8_t*)0x7fff001feec6 = t494;
    *(uint8_t*)0x7fff001feec5 = t495;
    *(uint8_t*)0x7fff001feec4 = t496;
    *(uint8_t*)0x7fff001feec3 = t497;
    *(uint8_t*)0x7fff001feec2 = t498;
    *(uint8_t*)0x7fff001feec1 = t499;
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
    *(uint8_t*)0x7fff001feee7 = t500;
    *(uint8_t*)0x7fff001feee6 = t501;
    *(uint8_t*)0x7fff001feee5 = t502;
    *(uint8_t*)0x7fff001feee4 = t503;
    *(uint8_t*)0x7fff001feee3 = t504;
    *(uint8_t*)0x7fff001feee2 = t505;
    *(uint8_t*)0x7fff001feee1 = t506;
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
    *(uint8_t*)0x7fff001feeff = t507;
    *(uint8_t*)0x7fff001feefe = t508;
    *(uint8_t*)0x7fff001feefd = t509;
    *(uint8_t*)0x7fff001feefc = t510;
    *(uint8_t*)0x7fff001feefb = t511;
    *(uint8_t*)0x7fff001feefa = t512;
    *(uint8_t*)0x7fff001feef9 = t513;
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
    *(uint8_t*)0x7fff001fef0f = t514;
    *(uint8_t*)0x7fff001fef0e = t515;
    *(uint8_t*)0x7fff001fef0d = t516;
    *(uint8_t*)0x7fff001fef0c = t517;
    *(uint8_t*)0x7fff001fef0b = t518;
    *(uint8_t*)0x7fff001fef0a = t519;
    *(uint8_t*)0x7fff001fef09 = t520;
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
    *(uint8_t*)0x7fff001fef37 = t521;
    *(uint8_t*)0x7fff001fef36 = t522;
    *(uint8_t*)0x7fff001fef35 = t523;
    *(uint8_t*)0x7fff001fef34 = t524;
    *(uint8_t*)0x7fff001fef33 = t525;
    *(uint8_t*)0x7fff001fef32 = t526;
    *(uint8_t*)0x7fff001fef31 = t527;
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
    *(uint8_t*)0x7fff001fef67 = t528;
    *(uint8_t*)0x7fff001fef66 = t529;
    *(uint8_t*)0x7fff001fef65 = t530;
    *(uint8_t*)0x7fff001fef64 = t531;
    *(uint8_t*)0x7fff001fef63 = t532;
    *(uint8_t*)0x7fff001fef62 = t533;
    *(uint8_t*)0x7fff001fef61 = t534;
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
    *(uint8_t*)0x7fff001fef7f = t535;
    *(uint8_t*)0x7fff001fef7e = t536;
    *(uint8_t*)0x7fff001fef7d = t537;
    *(uint8_t*)0x7fff001fef7c = t538;
    *(uint8_t*)0x7fff001fef7b = t539;
    *(uint8_t*)0x7fff001fef7a = t540;
    *(uint8_t*)0x7fff001fef79 = t541;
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
    *(uint8_t*)0x7fff001fefbf = t542;
    *(uint8_t*)0x7fff001fefbe = t543;
    *(uint8_t*)0x7fff001fefbd = t544;
    *(uint8_t*)0x7fff001fefbc = t545;
    *(uint8_t*)0x7fff001fefbb = t546;
    *(uint8_t*)0x7fff001fefba = t547;
    *(uint8_t*)0x7fff001fefb9 = t548;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a84e1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ac9d69: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ac9d74: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0xd402773873e25ab3b05baab04d391087;

    // 0x180ac9d8a: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x181208833: push rbp
    *(uint8_t*)0x7fff001fee37 = t542;
    *(uint8_t*)0x7fff001fee36 = t543;
    *(uint8_t*)0x7fff001fee35 = t544;
    *(uint8_t*)0x7fff001fee34 = t545;
    *(uint8_t*)0x7fff001fee33 = t546;
    *(uint8_t*)0x7fff001fee32 = t547;
    *(uint8_t*)0x7fff001fee31 = t548;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181208852: cmp r9, rax
    *(bytes<0>*)<sym> = 0x354047e591bc57d;

    // 0x181208858: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v2832;

    // 0x181208868: cmp r9, rax
    *(bytes<0>*)<sym> = 0x354047e591bc57e;

    // 0x181208871: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v2862;

    // 0x18120888f: cmp rbx, 0x10
    *(bytes<0>*)<sym> = t549;

    // 0x181208893: adc ecx, 0
    *(bytes<0>*)<sym> = t550;

    // 0x1812088c9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2952;

    // 0x181208945: cmp r15, rcx
    *(bytes<0>*)<sym> = t551;

    // 0x18120894b: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3118;

    // 0x181208955: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = t552;

    // 0x181208996: cmp r10, rcx
    *(bytes<0>*)<sym> = t553;

    // 0x18120899d: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3222;

    // 0x1812089a7: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3235;

    // 0x1812089da: mov ecx, r14d
    *(bytes<0>*)<sym> = t554;

    // 0x1812089ee: cmp r10, rdx
    *(bytes<0>*)<sym> = t555;

    // 0x1812089f4: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3335;

    // 0x181208a03: mov dword ptr [rbp - 0x5c], eax
    *(uint8_t*)0x7fff001fedd4 = t556;
    *(uint32_t*)0x7fff001fedd4 = t557;

    // 0x181208a06: movzx ecx, cl
    *(bytes<0>*)<sym> = t558;
    *(bytes<0>*)<sym> = t559;

    // 0x181208a09: and ecx, eax
    *(bytes<0>*)<sym> = t560;

    // 0x181208a0b: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t561;
    *(uint8_t*)0x7fff001fedfe = t562;
    *(uint8_t*)0x7fff001fedfd = t563;
    *(uint8_t*)0x7fff001fedfc = t564;
    *(uint8_t*)0x7fff001fedfb = t565;
    *(uint8_t*)0x7fff001fedfa = t566;
    *(uint8_t*)0x7fff001fedf9 = t567;
    *(uint64_t*)0x7fff001fedf8 = v3364;

    // 0x181208a1e: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t568;
    *(uint8_t*)0x7fff001fee2e = t569;
    *(uint8_t*)0x7fff001fee2d = t570;
    *(uint8_t*)0x7fff001fee2c = t571;
    *(uint8_t*)0x7fff001fee2b = t572;
    *(uint8_t*)0x7fff001fee2a = t573;
    *(uint8_t*)0x7fff001fee29 = t574;
    *(uint64_t*)0x7fff001fee28 = v3388;

    // 0x181208a3c: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2813;

    // 0x181208a40: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa568bf766cd7cb61;

    // 0x181208a46: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3443;

    // 0x181208a59: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa568bf766cd7cb62;

    // 0x181208a5f: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3473;

    // 0x181208a7e: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t575;
    *(uint8_t*)0x7fff001fed26 = t576;
    *(uint8_t*)0x7fff001fed25 = t577;
    *(uint8_t*)0x7fff001fed24 = t578;
    *(uint8_t*)0x7fff001fed23 = t579;
    *(uint8_t*)0x7fff001fed22 = t580;
    *(uint8_t*)0x7fff001fed21 = t581;
    *(uint64_t*)0x7fff001fed20 = v3505;

    // 0x181208a8b: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v2914;

    // 0x181208ab2: cmp rcx, rdx
    *(bytes<0>*)<sym> = t582;

    // 0x181208ab5: adc r12d, 0
    *(bytes<0>*)<sym> = t583;

    // 0x181208ab9: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xfffffffbff;

    // 0x181208abd: adc r12d, -1
    *(bytes<0>*)<sym> = t584;

    // 0x181208ac1: sub r12d, r10d
    *(bytes<0>*)<sym> = t585;

    // 0x181208bb2: cmp r13, rcx
    *(bytes<0>*)<sym> = t586;

    // 0x181208bbd: and ecx, r10d
    *(bytes<0>*)<sym> = t587;

    // 0x181208bc0: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t588;
    *(uint8_t*)0x7fff001fee0e = t589;
    *(uint8_t*)0x7fff001fee0d = t590;
    *(uint8_t*)0x7fff001fee0c = t591;
    *(uint8_t*)0x7fff001fee0b = t592;
    *(uint8_t*)0x7fff001fee0a = t593;
    *(uint8_t*)0x7fff001fee09 = t594;
    *(uint64_t*)0x7fff001fee08 = v3925;

    // 0x181208be7: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v3574;

    // 0x181208bf5: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x39;
    *(uint8_t*)0x7fff001fed36 = 0x6e;
    *(uint8_t*)0x7fff001fed35 = 0x24;
    *(uint8_t*)0x7fff001fed34 = 0x7d;
    *(uint8_t*)0x7fff001fed33 = 0x44;
    *(uint8_t*)0x7fff001fed32 = 0xcf;
    *(uint8_t*)0x7fff001fed31 = 0xe1;
    *(uint64_t*)0x7fff001fed30 = v3984;

    // 0x181208bff: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4003;

    // 0x181208c07: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x7f;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xb6;
    *(uint64_t*)0x7fff001fece8 = v4016;

    // 0x181208c12: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t595;
    *(uint8_t*)0x7fff001fed76 = t596;
    *(uint8_t*)0x7fff001fed75 = t597;
    *(uint8_t*)0x7fff001fed74 = t598;
    *(uint8_t*)0x7fff001fed73 = t599;
    *(uint8_t*)0x7fff001fed72 = t600;
    *(uint8_t*)0x7fff001fed71 = t601;
    *(uint64_t*)0x7fff001fed70 = v4029;

    // 0x181208c20: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t602;
    *(uint8_t*)0x7fff001fed6e = t603;
    *(uint8_t*)0x7fff001fed6d = t604;
    *(uint8_t*)0x7fff001fed6c = t605;
    *(uint8_t*)0x7fff001fed6b = t606;
    *(uint8_t*)0x7fff001fed6a = t607;
    *(uint8_t*)0x7fff001fed69 = t608;
    *(uint64_t*)0x7fff001fed68 = v4042;

    // 0x181208c2e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t609;
    *(uint8_t*)0x7fff001fed66 = t610;
    *(uint8_t*)0x7fff001fed65 = t611;
    *(uint8_t*)0x7fff001fed64 = t612;
    *(uint8_t*)0x7fff001fed63 = t613;
    *(uint8_t*)0x7fff001fed62 = t614;
    *(uint8_t*)0x7fff001fed61 = t615;
    *(uint64_t*)0x7fff001fed60 = v4055;

    // 0x181208c3c: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t616;
    *(uint8_t*)0x7fff001fed56 = t617;
    *(uint8_t*)0x7fff001fed55 = t618;
    *(uint8_t*)0x7fff001fed54 = t619;
    *(uint8_t*)0x7fff001fed53 = t620;
    *(uint8_t*)0x7fff001fed52 = t621;
    *(uint8_t*)0x7fff001fed51 = t622;
    *(uint64_t*)0x7fff001fed50 = v4068;

    // 0x181208c4a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t623;
    *(uint8_t*)0x7fff001fed3e = t624;
    *(uint8_t*)0x7fff001fed3d = t625;
    *(uint8_t*)0x7fff001fed3c = t626;
    *(uint8_t*)0x7fff001fed3b = t627;
    *(uint8_t*)0x7fff001fed3a = t628;
    *(uint8_t*)0x7fff001fed39 = t629;
    *(uint64_t*)0x7fff001fed38 = v4081;

    // 0x181208c58: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4094;

    // 0x181208c66: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4107;

    // 0x181208c74: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x4d;
    *(uint8_t*)0x7fff001fecfa = 0x39;
    *(uint8_t*)0x7fff001fecf9 = 0x10;
    *(uint64_t*)0x7fff001fecf8 = v4120;

    // 0x181208c9a: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4164;

    // 0x181208d06: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t630;
    *(uint8_t*)0x7fff001fed46 = t631;
    *(uint8_t*)0x7fff001fed45 = t632;
    *(uint8_t*)0x7fff001fed44 = t633;
    *(uint8_t*)0x7fff001fed43 = t634;
    *(uint8_t*)0x7fff001fed42 = t635;
    *(uint8_t*)0x7fff001fed41 = t636;
    *(uint64_t*)0x7fff001fed40 = v4290;

    // 0x181208d5a: cmp r10, rax
    *(bytes<0>*)<sym> = t637;

    // 0x181208d5d: adc ecx, ebx
    *(bytes<0>*)<sym> = t638;

    // 0x181208d63: cmp r8, r11
    *(bytes<0>*)<sym> = t639;

    // 0x181208d66: adc r9d, ecx
    *(bytes<0>*)<sym> = t640;

    // 0x181208e4a: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x41;
    *(uint8_t*)0x7fff001fed2e = 0xfd;
    *(uint8_t*)0x7fff001fed2d = 0x77;
    *(uint8_t*)0x7fff001fed2c = 0x4f;
    *(uint8_t*)0x7fff001fed2b = 0x68;
    *(uint8_t*)0x7fff001fed2a = 0x84;
    *(uint8_t*)0x7fff001fed29 = 0xe2;
    *(uint64_t*)0x7fff001fed28 = v4687;

    // 0x181208ea2: cmp r14, rax
    *(bytes<0>*)<sym> = 0x35b575d521ab2fc0;

    // 0x181208ece: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v4846;

    // 0x181208edc: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t641;
    *(uint8_t*)0x7fff001fed4e = t642;
    *(uint8_t*)0x7fff001fed4d = t643;
    *(uint8_t*)0x7fff001fed4c = t644;
    *(uint8_t*)0x7fff001fed4b = t645;
    *(uint8_t*)0x7fff001fed4a = t646;
    *(uint8_t*)0x7fff001fed49 = t647;
    *(uint64_t*)0x7fff001fed48 = v4875;

    // 0x181208ef2: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4901;

    // 0x181208f81: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x181208f88: and ecx, r8d
    *(bytes<0>*)<sym> = t648;

    // 0x181208f8b: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t649;
    *(uint8_t*)0x7fff001fedfe = t650;
    *(uint8_t*)0x7fff001fedfd = t651;
    *(uint8_t*)0x7fff001fedfc = t652;
    *(uint8_t*)0x7fff001fedfb = t653;
    *(uint8_t*)0x7fff001fedfa = t654;
    *(uint8_t*)0x7fff001fedf9 = t655;
    *(uint64_t*)0x7fff001fedf8 = v5084;

    // 0x181208fa8: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v5124;

    // 0x181208fb5: mov dword ptr [rbp - 0x54], ecx
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x181208fe5: mov qword ptr [r14 + rcx], r9
    *(uint8_t*)0x7fff001fedaf = t656;
    *(uint8_t*)0x7fff001fedae = t657;
    *(uint8_t*)0x7fff001fedad = t658;
    *(uint8_t*)0x7fff001fedac = t659;
    *(uint8_t*)0x7fff001fedab = t660;
    *(uint8_t*)0x7fff001fedaa = t661;
    *(uint8_t*)0x7fff001feda9 = t662;
    *(uint64_t*)0x7fff001feda8 = v4440;

    // 0x181209002: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v5235;

    // 0x18120900f: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x18120905b: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v5349;

    // 0x181209067: mov dword ptr [rbp - 0x4c], ecx
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x181209099: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v5429;

    // 0x1812090e2: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t663;
    *(uint8_t*)0x7fff001fed86 = t664;
    *(uint8_t*)0x7fff001fed85 = t665;
    *(uint8_t*)0x7fff001fed84 = t666;
    *(uint8_t*)0x7fff001fed83 = t667;
    *(uint8_t*)0x7fff001fed82 = t668;
    *(uint8_t*)0x7fff001fed81 = t669;
    *(uint64_t*)0x7fff001fed80 = v5524;

    // 0x1812090ef: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5546;

    // 0x181209114: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5591;

    // 0x1812091b0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x806d82674ec2be29;

    // 0x1812091f8: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x55627a319d86e185;

    // 0x18120920c: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v5793;

    // 0x181209242: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x10d89eb3c206ecdb;

    // 0x1812092b8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t670;
    *(uint8_t*)0x7fff001fee1e = t671;
    *(uint8_t*)0x7fff001fee1d = t672;
    *(uint8_t*)0x7fff001fee1c = t673;
    *(uint8_t*)0x7fff001fee1b = t674;
    *(uint8_t*)0x7fff001fee1a = t675;
    *(uint8_t*)0x7fff001fee19 = t676;
    *(uint64_t*)0x7fff001fee18 = v6117;

    // 0x1812092bc: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v5763;

    // 0x181209363: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t677;
    *(uint8_t*)0x7fff001fee46 = t678;
    *(uint8_t*)0x7fff001fee45 = t679;
    *(uint8_t*)0x7fff001fee44 = t680;
    *(uint8_t*)0x7fff001fee43 = t681;
    *(uint8_t*)0x7fff001fee42 = t682;
    *(uint8_t*)0x7fff001fee41 = t683;
    *(uint64_t*)0x7fff001fee40 = v6125;

    // 0x181209367: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t684;
    *(uint8_t*)0x7fff001feebe = t685;
    *(uint8_t*)0x7fff001feebd = t686;
    *(uint8_t*)0x7fff001feebc = t687;
    *(uint8_t*)0x7fff001feebb = t688;
    *(uint8_t*)0x7fff001feeba = t689;
    *(uint8_t*)0x7fff001feeb9 = t690;
    *(uint64_t*)0x7fff001feeb8 = v6179;

    // 0x18120936c: mov qword ptr [r12 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t691;
    *(uint8_t*)0x7fff001feefe = t692;
    *(uint8_t*)0x7fff001feefd = t693;
    *(uint8_t*)0x7fff001feefc = t694;
    *(uint8_t*)0x7fff001feefb = t695;
    *(uint8_t*)0x7fff001feefa = t696;
    *(uint8_t*)0x7fff001feef9 = t697;
    *(uint64_t*)0x7fff001feef8 = v6232;

    // 0x18120937c: mov r10d, r11d
    *(bytes<0>*)<sym> = t698;

    // 0x181209399: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t699;
    *(uint8_t*)0x7fff001fedee = t700;
    *(uint8_t*)0x7fff001feded = t701;
    *(uint8_t*)0x7fff001fedec = t702;
    *(uint8_t*)0x7fff001fedeb = t703;
    *(uint8_t*)0x7fff001fedea = t704;
    *(uint8_t*)0x7fff001fede9 = t705;
    *(uint64_t*)0x7fff001fede8 = v6359;

    // 0x1812093a6: movzx esi, sil
    *(bytes<0>*)<sym> = t706;
    *(bytes<0>*)<sym> = t707;

    // 0x1812093bd: mov qword ptr [r12 + 0xc8], rsi
    *(uint64_t*)0x7fff001fef08 = v6429;

    // 0x181209436: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t708;
    *(uint8_t*)0x7fff001fef36 = t709;
    *(uint8_t*)0x7fff001fef35 = t710;
    *(uint8_t*)0x7fff001fef34 = t711;
    *(uint8_t*)0x7fff001fef33 = t712;
    *(uint8_t*)0x7fff001fef32 = t713;
    *(uint8_t*)0x7fff001fef31 = t714;
    *(uint64_t*)0x7fff001fef30 = v6560;

    // 0x181209477: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t715;
    *(uint8_t*)0x7fff001fef3e = t716;
    *(uint8_t*)0x7fff001fef3d = t717;
    *(uint8_t*)0x7fff001fef3c = t718;
    *(uint8_t*)0x7fff001fef3b = t719;
    *(uint8_t*)0x7fff001fef3a = t720;
    *(uint8_t*)0x7fff001fef39 = t721;
    *(uint64_t*)0x7fff001fef38 = v6634;

    // 0x1812094f1: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t722;
    *(uint8_t*)0x7fff001fef66 = t723;
    *(uint8_t*)0x7fff001fef65 = t724;
    *(uint8_t*)0x7fff001fef64 = t725;
    *(uint8_t*)0x7fff001fef63 = t726;
    *(uint8_t*)0x7fff001fef62 = t727;
    *(uint8_t*)0x7fff001fef61 = t728;
    *(uint64_t*)0x7fff001fef60 = v6761;

    // 0x181209511: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6788;

    // 0x18120952a: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t729;
    *(uint8_t*)0x7fff001fefbe = t730;
    *(uint8_t*)0x7fff001fefbd = t731;
    *(uint8_t*)0x7fff001fefbc = t732;
    *(uint8_t*)0x7fff001fefbb = t733;
    *(uint8_t*)0x7fff001fefba = t734;
    *(uint8_t*)0x7fff001fefb9 = t735;
    *(uint64_t*)0x7fff001fefb8 = v6821;

    // 0x18120954b: mov eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t552;

    // 0x18120954e: and eax, ecx
    *(bytes<0>*)<sym> = t736;

    // 0x181209557: and ecx, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = t737;

    // 0x18120955a: and ecx, eax
    *(bytes<0>*)<sym> = t738;

    // 0x181209566: or ecx, eax
    *(bytes<0>*)<sym> = t739;

    // 0x1812095cf: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v7000;

    // 0x1812095d7: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v7019;

    // 0x181209695: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t740;
    *(uint8_t*)0x7fff001fefde = t741;
    *(uint8_t*)0x7fff001fefdd = t742;
    *(uint8_t*)0x7fff001fefdc = t743;
    *(uint8_t*)0x7fff001fefdb = t744;
    *(uint8_t*)0x7fff001fefda = t745;
    *(uint8_t*)0x7fff001fefd9 = t746;
    *(uint64_t*)0x7fff001fefd8 = v7265;

    // 0x1812096e7: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t747;
    *(uint8_t*)0x7fff001fefe6 = t748;
    *(uint8_t*)0x7fff001fefe5 = t749;
    *(uint8_t*)0x7fff001fefe4 = t750;
    *(uint8_t*)0x7fff001fefe3 = t751;
    *(uint8_t*)0x7fff001fefe2 = t752;
    *(uint8_t*)0x7fff001fefe1 = t753;
    *(uint64_t*)0x7fff001fefe0 = v7342;

    // 0x18120973b: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t754;
    *(uint8_t*)0x7fff001fefee = t755;
    *(uint8_t*)0x7fff001fefed = t756;
    *(uint8_t*)0x7fff001fefec = t757;
    *(uint8_t*)0x7fff001fefeb = t758;
    *(uint8_t*)0x7fff001fefea = t759;
    *(uint8_t*)0x7fff001fefe9 = t760;
    *(uint64_t*)0x7fff001fefe8 = v7451;

    // 0x181209786: mov qword ptr [r12 + 0x1b8], rcx
    *(uint64_t*)0x7fff001feff8 = v7519;

    // 0x1814e59a0: push rbp
    *(uint8_t*)0x7fff001fee37 = t761;
    *(uint8_t*)0x7fff001fee36 = t762;
    *(uint8_t*)0x7fff001fee35 = t763;
    *(uint8_t*)0x7fff001fee34 = t764;
    *(uint8_t*)0x7fff001fee33 = t765;
    *(uint8_t*)0x7fff001fee32 = t766;
    *(uint8_t*)0x7fff001fee31 = t767;
    *(uint64_t*)0x7fff001fee30 = v7748;

    // 0x1814e59b3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x60;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x4;
    *(uint64_t*)0x7fff001fedc8 = v7775;

    // 0x1814e59d3: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v7788;

    // 0x1814e59e3: cmp r14, rax
    *(bytes<0>*)<sym> = t768;

    // 0x1814e59ee: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t769;
    *(uint8_t*)0x7fff001fee1e = t770;
    *(uint8_t*)0x7fff001fee1d = t771;
    *(uint8_t*)0x7fff001fee1c = t772;
    *(uint8_t*)0x7fff001fee1b = t773;
    *(uint8_t*)0x7fff001fee1a = t774;
    *(uint8_t*)0x7fff001fee19 = t775;
    *(uint64_t*)0x7fff001fee18 = v7834;

    // 0x1814e5a80: mov edx, edi
    *(bytes<0>*)<sym> = t776;

    // 0x1814e5ae4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7920c00425ab6db9;

    // 0x1814e5af4: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8140;

    // 0x1814e5b04: cmp r14, rax
    *(bytes<0>*)<sym> = t777;

    // 0x1814e5b72: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = t778;
    *(uint8_t*)0x7fff001fed86 = t779;
    *(uint8_t*)0x7fff001fed85 = t780;
    *(uint8_t*)0x7fff001fed84 = t781;
    *(uint8_t*)0x7fff001fed83 = t782;
    *(uint8_t*)0x7fff001fed82 = t783;
    *(uint8_t*)0x7fff001fed81 = t784;
    *(uint64_t*)0x7fff001fed80 = v7922;

    // 0x1814e5bf4: mov r11d, r14d
    *(bytes<0>*)<sym> = t785;

    // 0x1814e5bf7: and r11d, ebx
    *(bytes<0>*)<sym> = t786;

    // 0x1814e5bfa: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t787;
    *(uint8_t*)0x7fff001fed5e = t788;
    *(uint8_t*)0x7fff001fed5d = t789;
    *(uint8_t*)0x7fff001fed5c = t790;
    *(uint8_t*)0x7fff001fed5b = t791;
    *(uint8_t*)0x7fff001fed5a = t792;
    *(uint8_t*)0x7fff001fed59 = t793;
    *(uint64_t*)0x7fff001fed58 = v8451;

    // 0x1814e5c0c: and eax, ebx
    *(bytes<0>*)<sym> = t794;

    // 0x1814e5c11: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t795;
    *(uint8_t*)0x7fff001fee0e = t796;
    *(uint8_t*)0x7fff001fee0d = t797;
    *(uint8_t*)0x7fff001fee0c = t798;
    *(uint8_t*)0x7fff001fee0b = t799;
    *(uint8_t*)0x7fff001fee0a = t800;
    *(uint8_t*)0x7fff001fee09 = t801;
    *(uint64_t*)0x7fff001fee08 = v8481;

    // 0x1814e5c21: cmp r14, rax
    *(bytes<0>*)<sym> = t802;

    // 0x1814e5c27: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t803;
    *(uint8_t*)0x7fff001fee16 = t804;
    *(uint8_t*)0x7fff001fee15 = t805;
    *(uint8_t*)0x7fff001fee14 = t806;
    *(uint8_t*)0x7fff001fee13 = t807;
    *(uint8_t*)0x7fff001fee12 = t808;
    *(uint8_t*)0x7fff001fee11 = t809;
    *(uint64_t*)0x7fff001fee10 = v7802;

    // 0x1814e5c87: mov ebx, edx
    *(bytes<0>*)<sym> = t810;

    // 0x1814e5c8c: mov dword ptr [rbp - 0x34], esi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = t811;
    *(uint32_t*)0x7fff001fedfc = t812;

    // 0x1814e5c9c: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc72ffce0c2b1d42a;

    // 0x1814e5ca2: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1814e5ce0: cmp r9, rax
    *(bytes<0>*)<sym> = 0x531e9b866e2f2024;

    // 0x1814e5ce9: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8750;

    // 0x1814e5d2f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x507ef34f4c252169;

    // 0x1814e5d3a: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1814e5d42: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8860;

    // 0x1814e5d46: movzx ecx, bl
    *(bytes<0>*)<sym> = t813;
    *(bytes<0>*)<sym> = t814;

    // 0x1814e5d49: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t815;
    *(uint8_t*)0x7fff001fedbe = t816;
    *(uint8_t*)0x7fff001fedbd = t817;
    *(uint8_t*)0x7fff001fedbc = t818;
    *(uint8_t*)0x7fff001fedbb = t819;
    *(uint8_t*)0x7fff001fedba = t820;
    *(uint8_t*)0x7fff001fedb9 = t821;
    *(uint64_t*)0x7fff001fedb8 = v8880;

    // 0x1814e5d53: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t822;
    *(uint8_t*)0x7fff001fed4e = t823;
    *(uint8_t*)0x7fff001fed4d = t824;
    *(uint8_t*)0x7fff001fed4c = t825;
    *(uint8_t*)0x7fff001fed4b = t819;
    *(uint8_t*)0x7fff001fed4a = t820;
    *(uint8_t*)0x7fff001fed49 = t821;
    *(uint64_t*)0x7fff001fed48 = v8895;

    // 0x1814e5d5a: movzx eax, r11b
    *(bytes<0>*)<sym> = t826;
    *(bytes<0>*)<sym> = t827;

    // 0x1814e5d5e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t828;
    *(uint8_t*)0x7fff001fedc6 = t829;
    *(uint8_t*)0x7fff001fedc5 = t830;
    *(uint8_t*)0x7fff001fedc4 = t831;
    *(uint8_t*)0x7fff001fedc3 = t832;
    *(uint8_t*)0x7fff001fedc2 = t833;
    *(uint8_t*)0x7fff001fedc1 = t834;
    *(uint64_t*)0x7fff001fedc0 = v8915;

    // 0x1814e5d6f: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t835;
    *(uint8_t*)0x7fff001fed8e = t836;
    *(uint8_t*)0x7fff001fed8d = t837;
    *(uint8_t*)0x7fff001fed8c = t838;
    *(uint8_t*)0x7fff001fed8b = t839;
    *(uint8_t*)0x7fff001fed8a = t840;
    *(uint8_t*)0x7fff001fed89 = t841;
    *(uint64_t*)0x7fff001fed88 = v8944;

    // 0x1814e5d76: movzx eax, byte ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t842;
    *(bytes<0>*)<sym> = t843;

    // 0x1814e5d7a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t844;
    *(uint8_t*)0x7fff001fee26 = t845;
    *(uint8_t*)0x7fff001fee25 = t846;
    *(uint8_t*)0x7fff001fee24 = t847;
    *(uint8_t*)0x7fff001fee23 = t848;
    *(uint8_t*)0x7fff001fee22 = t849;
    *(uint8_t*)0x7fff001fee21 = t850;
    *(uint64_t*)0x7fff001fee20 = v8964;

    // 0x1814e5d84: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t851;
    *(uint8_t*)0x7fff001fede6 = t852;
    *(uint8_t*)0x7fff001fede5 = t853;
    *(uint8_t*)0x7fff001fede4 = t854;
    *(uint8_t*)0x7fff001fede3 = t855;
    *(uint8_t*)0x7fff001fede2 = t856;
    *(uint8_t*)0x7fff001fede1 = t857;
    *(uint64_t*)0x7fff001fede0 = v8979;

    // 0x1814e5e8f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t858;
    *(uint8_t*)0x7fff001fed9e = t859;
    *(uint8_t*)0x7fff001fed9d = t860;
    *(uint8_t*)0x7fff001fed9c = t861;
    *(uint8_t*)0x7fff001fed9b = t862;
    *(uint8_t*)0x7fff001fed9a = t863;
    *(uint8_t*)0x7fff001fed99 = t864;
    *(uint64_t*)0x7fff001fed98 = v9263;

    // 0x1814e5ead: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t865;
    *(uint8_t*)0x7fff001fedf6 = t866;
    *(uint8_t*)0x7fff001fedf5 = t867;
    *(uint8_t*)0x7fff001fedf4 = t868;
    *(uint8_t*)0x7fff001fedf3 = t869;
    *(uint8_t*)0x7fff001fedf2 = t870;
    *(uint8_t*)0x7fff001fedf1 = t871;
    *(uint64_t*)0x7fff001fedf0 = v9298;

    // 0x1814e5ebf: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t872;
    *(uint8_t*)0x7fff001fedae = t873;
    *(uint8_t*)0x7fff001fedad = t874;
    *(uint8_t*)0x7fff001fedac = t875;
    *(uint8_t*)0x7fff001fedab = t876;
    *(uint8_t*)0x7fff001fedaa = t877;
    *(uint8_t*)0x7fff001feda9 = t878;
    *(uint64_t*)0x7fff001feda8 = v9313;

    // 0x1814e5ece: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t879;
    *(uint8_t*)0x7fff001fed6e = t880;
    *(uint8_t*)0x7fff001fed6d = t881;
    *(uint8_t*)0x7fff001fed6c = t882;
    *(uint8_t*)0x7fff001fed6b = t883;
    *(uint8_t*)0x7fff001fed6a = t884;
    *(uint8_t*)0x7fff001fed69 = t885;
    *(uint64_t*)0x7fff001fed68 = v9328;

    // 0x1814e5f23: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9ac13245517f29b5;

    // 0x1814e5f33: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9443;

    // 0x1814e5fd0: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t886;
    *(uint8_t*)0x7fff001fed76 = t887;
    *(uint8_t*)0x7fff001fed75 = t888;
    *(uint8_t*)0x7fff001fed74 = t889;
    *(uint8_t*)0x7fff001fed73 = t890;
    *(uint8_t*)0x7fff001fed72 = t891;
    *(uint8_t*)0x7fff001fed71 = t892;
    *(uint64_t*)0x7fff001fed70 = v9630;

    // 0x1814e6068: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t893;
    *(uint8_t*)0x7fff001fed96 = t894;
    *(uint8_t*)0x7fff001fed95 = t895;
    *(uint8_t*)0x7fff001fed94 = t896;
    *(uint8_t*)0x7fff001fed93 = t897;
    *(uint8_t*)0x7fff001fed92 = t898;
    *(uint8_t*)0x7fff001fed91 = t899;
    *(uint64_t*)0x7fff001fed90 = v9818;

    // 0x1814e608d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t900;
    *(uint8_t*)0x7fff001fed7e = t901;
    *(uint8_t*)0x7fff001fed7d = t902;
    *(uint8_t*)0x7fff001fed7c = t903;
    *(uint8_t*)0x7fff001fed7b = t904;
    *(uint8_t*)0x7fff001fed7a = t905;
    *(uint8_t*)0x7fff001fed79 = t906;
    *(uint64_t*)0x7fff001fed78 = v9861;

    // 0x1814e60ae: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1814e60be: cmp rcx, rax
    *(bytes<0>*)<sym> = v9897;

    // 0x1814e60eb: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x7f;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xb6;
    *(uint64_t*)0x7fff001feda0 = v10007;

    // 0x1814e610e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10026;

    // 0x1814e6112: mov eax, dword ptr [r9 + 0x198]
    *(bytes<0>*)<sym> = t907;

    // 0x1814e6119: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t908;
    *(uint8_t*)0x7fff001fedee = t909;
    *(uint8_t*)0x7fff001feded = t910;
    *(uint8_t*)0x7fff001fedec = t911;
    *(uint8_t*)0x7fff001fedeb = t744;
    *(uint8_t*)0x7fff001fedea = t745;
    *(uint8_t*)0x7fff001fede9 = t746;
    *(uint64_t*)0x7fff001fede8 = v10040;

    // 0x1814e6125: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = v1039;
    *(uint8_t*)0x7fff001fee1e = v1037;
    *(uint8_t*)0x7fff001fee1d = v1035;
    *(uint8_t*)0x7fff001fee1c = v1033;
    *(uint8_t*)0x7fff001fee1b = v1031;
    *(uint8_t*)0x7fff001fee1a = v1029;
    *(uint8_t*)0x7fff001fee19 = v1027;
    *(uint64_t*)0x7fff001fee18 = v10055;

    // 0x1814e6129: mov qword ptr [r9], r8
    *(uint8_t*)0x7fff001fee47 = t912;
    *(uint8_t*)0x7fff001fee46 = t913;
    *(uint8_t*)0x7fff001fee45 = t914;
    *(uint8_t*)0x7fff001fee44 = t915;
    *(uint8_t*)0x7fff001fee43 = t916;
    *(uint8_t*)0x7fff001fee42 = t917;
    *(uint8_t*)0x7fff001fee41 = t918;
    *(uint64_t*)0x7fff001fee40 = v9869;

    // 0x1814e612c: mov qword ptr [r9 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t919;
    *(uint8_t*)0x7fff001fee7e = t920;
    *(uint8_t*)0x7fff001fee7d = t921;
    *(uint8_t*)0x7fff001fee7c = t922;
    *(uint8_t*)0x7fff001fee7b = t923;
    *(uint8_t*)0x7fff001fee7a = t924;
    *(uint8_t*)0x7fff001fee79 = t925;
    *(uint64_t*)0x7fff001fee78 = v9999;

    // 0x1814e616b: mov qword ptr [r10 + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t926;
    *(uint8_t*)0x7fff001feebe = t927;
    *(uint8_t*)0x7fff001feebd = t928;
    *(uint8_t*)0x7fff001feebc = t929;
    *(uint8_t*)0x7fff001feebb = t930;
    *(uint8_t*)0x7fff001feeba = t931;
    *(uint8_t*)0x7fff001feeb9 = t932;
    *(uint64_t*)0x7fff001feeb8 = v10138;

    // 0x1814e61d2: mov ecx, eax
    *(bytes<0>*)<sym> = t933;

    // 0x1814e61e7: mov qword ptr [r10 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t934;
    *(uint8_t*)0x7fff001feec6 = t935;
    *(uint8_t*)0x7fff001feec5 = t936;
    *(uint8_t*)0x7fff001feec4 = t937;
    *(uint8_t*)0x7fff001feec3 = t938;
    *(uint8_t*)0x7fff001feec2 = t939;
    *(uint8_t*)0x7fff001feec1 = t940;
    *(uint64_t*)0x7fff001feec0 = v10287;

    // 0x1814e61fc: mov qword ptr [r10 + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = t941;
    *(uint8_t*)0x7fff001fef0e = t942;
    *(uint8_t*)0x7fff001fef0d = t943;
    *(uint8_t*)0x7fff001fef0c = t944;
    *(uint8_t*)0x7fff001fef0b = t945;
    *(uint8_t*)0x7fff001fef0a = t946;
    *(uint8_t*)0x7fff001fef09 = t947;
    *(uint64_t*)0x7fff001fef08 = v10320;

    // 0x1814e6226: mov qword ptr [r10 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t948;
    *(uint8_t*)0x7fff001fef36 = t949;
    *(uint8_t*)0x7fff001fef35 = t950;
    *(uint8_t*)0x7fff001fef34 = t951;
    *(uint8_t*)0x7fff001fef33 = t952;
    *(uint8_t*)0x7fff001fef32 = t953;
    *(uint8_t*)0x7fff001fef31 = t954;
    *(uint64_t*)0x7fff001fef30 = v10376;

    // 0x1814e623b: mov qword ptr [r10 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t955;
    *(uint8_t*)0x7fff001fef3e = t956;
    *(uint8_t*)0x7fff001fef3d = t957;
    *(uint8_t*)0x7fff001fef3c = t958;
    *(uint8_t*)0x7fff001fef3b = t959;
    *(uint8_t*)0x7fff001fef3a = t960;
    *(uint8_t*)0x7fff001fef39 = t961;
    *(uint64_t*)0x7fff001fef38 = v10409;

    // 0x1814e629b: mov qword ptr [rdi + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t962;
    *(uint8_t*)0x7fff001fef66 = t963;
    *(uint8_t*)0x7fff001fef65 = t964;
    *(uint8_t*)0x7fff001fef64 = t965;
    *(uint8_t*)0x7fff001fef63 = t966;
    *(uint8_t*)0x7fff001fef62 = t967;
    *(uint8_t*)0x7fff001fef61 = t968;
    *(uint64_t*)0x7fff001fef60 = v10525;

    // 0x1814e62d0: mov edx, dword ptr [rbp - 0x34]
    *(bytes<0>*)<sym> = t812;

    // 0x1814e62d3: and eax, edx
    *(bytes<0>*)<sym> = t969;

    // 0x1814e62d5: or eax, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t970;

    // 0x1814e6344: mov qword ptr [r12 + 0x188], rsi
    *(uint8_t*)0x7fff001fefcf = t971;
    *(uint8_t*)0x7fff001fefce = t972;
    *(uint8_t*)0x7fff001fefcd = t973;
    *(uint8_t*)0x7fff001fefcc = t974;
    *(uint8_t*)0x7fff001fefcb = t975;
    *(uint8_t*)0x7fff001fefca = t976;
    *(uint8_t*)0x7fff001fefc9 = t977;
    *(uint64_t*)0x7fff001fefc8 = v10759;

    // 0x1814e634c: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t978;
    *(uint8_t*)0x7fff001fefc6 = t979;
    *(uint8_t*)0x7fff001fefc5 = t980;
    *(uint8_t*)0x7fff001fefc4 = t981;
    *(uint8_t*)0x7fff001fefc3 = t982;
    *(uint8_t*)0x7fff001fefc2 = t983;
    *(uint8_t*)0x7fff001fefc1 = t984;
    *(uint64_t*)0x7fff001fefc0 = v10751;

    // 0x1814e63a0: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t985;
    *(uint8_t*)0x7fff001fefde = t986;
    *(uint8_t*)0x7fff001fefdd = t987;
    *(uint8_t*)0x7fff001fefdc = t988;
    *(uint8_t*)0x7fff001fefdb = t989;
    *(uint8_t*)0x7fff001fefda = t990;
    *(uint8_t*)0x7fff001fefd9 = t991;
    *(uint64_t*)0x7fff001fefd8 = v10839;

    // 0x1814e63e8: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t992;
    *(uint8_t*)0x7fff001fefe6 = t993;
    *(uint8_t*)0x7fff001fefe5 = t994;
    *(uint8_t*)0x7fff001fefe4 = t995;
    *(uint8_t*)0x7fff001fefe3 = t996;
    *(uint8_t*)0x7fff001fefe2 = t997;
    *(uint8_t*)0x7fff001fefe1 = t998;
    *(uint64_t*)0x7fff001fefe0 = v10906;

    // 0x1814e6428: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t999;
    *(uint8_t*)0x7fff001fefee = t1000;
    *(uint8_t*)0x7fff001fefed = t1001;
    *(uint8_t*)0x7fff001fefec = t1002;
    *(uint8_t*)0x7fff001fefeb = t1003;
    *(uint8_t*)0x7fff001fefea = t1004;
    *(uint8_t*)0x7fff001fefe9 = t1005;
    *(uint64_t*)0x7fff001fefe8 = v10973;

    // 0x1803a84b8: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x84;
    *(uint64_t*)0x7fff001fee38 = 0x1803a84bd;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t1006;

    // 0x1803a84c5: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x84;
    *(uint64_t*)0x7fff001feff8 = 0x1803a84ca;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t1007;
    *(uint8_t*)0x7fff001feff6 = t1008;
    *(uint8_t*)0x7fff001feff5 = t1009;
    *(uint8_t*)0x7fff001feff4 = t1010;
    *(uint8_t*)0x7fff001feff3 = t1011;
    *(uint8_t*)0x7fff001feff2 = t1012;
    *(uint8_t*)0x7fff001feff1 = t1013;
    *(uint64_t*)0x7fff001feff0 = v11252;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t1014;
    *(uint8_t*)0x7fff001fefee = t1015;
    *(uint8_t*)0x7fff001fefed = t1016;
    *(uint8_t*)0x7fff001fefec = t1017;
    *(uint8_t*)0x7fff001fefeb = t1018;
    *(uint8_t*)0x7fff001fefea = t1019;
    *(uint8_t*)0x7fff001fefe9 = t1020;
    *(uint64_t*)0x7fff001fefe8 = v11256;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t1021;
    *(uint8_t*)0x7fff001fefe6 = t1022;
    *(uint8_t*)0x7fff001fefe5 = t1023;
    *(uint8_t*)0x7fff001fefe4 = t1024;
    *(uint8_t*)0x7fff001fefe3 = t1025;
    *(uint8_t*)0x7fff001fefe2 = t1026;
    *(uint8_t*)0x7fff001fefe1 = t1027;
    *(uint64_t*)0x7fff001fefe0 = v11276;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = t1028;
    *(uint8_t*)0x7fff001fefde = t1029;
    *(uint8_t*)0x7fff001fefdd = t1030;
    *(uint8_t*)0x7fff001fefdc = t1031;
    *(uint8_t*)0x7fff001fefdb = t1032;
    *(uint8_t*)0x7fff001fefda = t1033;
    *(uint8_t*)0x7fff001fefd9 = t1034;
    *(uint64_t*)0x7fff001fefd8 = v11266;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1035;
    *(uint8_t*)0x7fff001fefd6 = t1036;
    *(uint8_t*)0x7fff001fefd5 = t1037;
    *(uint8_t*)0x7fff001fefd4 = t1038;
    *(uint8_t*)0x7fff001fefd3 = t1039;
    *(uint8_t*)0x7fff001fefd2 = t1040;
    *(uint8_t*)0x7fff001fefd1 = t1041;
    *(uint64_t*)0x7fff001fefd0 = v11272;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t1042;
    *(uint8_t*)0x7fff001fefce = t1043;
    *(uint8_t*)0x7fff001fefcd = t1044;
    *(uint8_t*)0x7fff001fefcc = t1045;
    *(uint8_t*)0x7fff001fefcb = t1046;
    *(uint8_t*)0x7fff001fefca = t1047;
    *(uint8_t*)0x7fff001fefc9 = t1048;
    *(uint64_t*)0x7fff001fefc8 = v11230;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t1049;
    *(uint8_t*)0x7fff001fefc6 = t1050;
    *(uint8_t*)0x7fff001fefc5 = t1051;
    *(uint8_t*)0x7fff001fefc4 = t1052;
    *(uint8_t*)0x7fff001fefc3 = t1053;
    *(uint8_t*)0x7fff001fefc2 = t1054;
    *(uint8_t*)0x7fff001fefc1 = t1055;
    *(uint64_t*)0x7fff001fefc0 = v11264;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t1056;

    // 0x1802925f3: cmp r8, 0xf
    *(bytes<0>*)<sym> = t1057;

    // 0x180292684: cmp r8, 0x20
    *(bytes<0>*)<sym> = t1058;

    // 0x18029268a: movdqu xmmword ptr [rcx], xmm0
    *(uint8_t*)0x600000000407 = 0x0;
    *(uint8_t*)0x600000000406 = 0x0;
    *(uint8_t*)0x600000000405 = 0x0;
    *(uint8_t*)0x600000000404 = 0x0;
    *(uint8_t*)0x600000000403 = 0x0;
    *(uint8_t*)0x600000000402 = 0x0;
    *(uint8_t*)0x600000000401 = 0x0;
    *(uint128_t*)0x600000000400 = 0x0;

    // 0x18029268e: movdqu xmmword ptr [rcx + r8 - 0x10], xmm0
    *(uint8_t*)0x600000000417 = 0x0;
    *(uint8_t*)0x600000000416 = 0x0;
    *(uint8_t*)0x600000000415 = 0x0;
    *(uint8_t*)0x600000000414 = 0x0;
    *(uint8_t*)0x600000000413 = 0x0;
    *(uint8_t*)0x600000000412 = 0x0;
    *(uint8_t*)0x600000000411 = 0x0;
    *(uint8_t*)0x600000000410 = 0x0;
    *(uint8_t*)0x60000000040f = 0x0;
    *(uint8_t*)0x60000000040e = 0x0;
    *(uint8_t*)0x60000000040d = 0x0;
    *(uint8_t*)0x60000000040c = 0x0;
    *(uint8_t*)0x60000000040b = 0x0;
    *(uint8_t*)0x60000000040a = 0x0;
    *(uint8_t*)0x600000000409 = 0x0;
    *(uint128_t*)0x600000000408 = 0x0;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t1056;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0xf8d9d311a58076c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1059;
    *(uint8_t*)0x0 = t1059;

    // 0xf8d9d311a58076c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1060;
    *(uint8_t*)0x0 = t1060;

    // 0xf8d9d311a58076ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1061;
    *(uint8_t*)0x0 = t1061;

    // 0xf8d9d311a58076cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1062;
    *(uint8_t*)0x0 = t1062;

    // 0xf8d9d311a58076ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1063;
    *(uint8_t*)0x0 = t1063;

    // 0xf8d9d311a58076d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1064;
    *(uint8_t*)0x0 = t1064;

    // 0xf8d9d311a58076d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1065;
    *(uint8_t*)0x0 = t1065;

    // 0xf8d9d311a58076d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1066;
    *(uint8_t*)0x0 = t1066;

    // 0xf8d9d311a58076d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1067;
    *(uint8_t*)0x0 = t1067;

    // 0xf8d9d311a58076d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1068;
    *(uint8_t*)0x0 = t1068;

    // 0xf8d9d311a58076da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1069;
    *(uint8_t*)0x0 = t1069;

    // 0xf8d9d311a58076dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1070;
    *(uint8_t*)0x0 = t1070;

    // 0xf8d9d311a58076de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1071;
    *(uint8_t*)0x0 = t1071;

    // 0xf8d9d311a58076e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1072;
    *(uint8_t*)0x0 = t1072;

    // 0xf8d9d311a58076e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1073;
    *(uint8_t*)0x0 = t1073;

    // 0xf8d9d311a58076e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1074;
    *(uint8_t*)0x0 = t1074;

    // 0xf8d9d311a58076e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1075;
    *(uint8_t*)0x0 = t1075;

    // 0xf8d9d311a58076e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1076;
    *(uint8_t*)0x0 = t1076;

    // 0xf8d9d311a58076ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1077;
    *(uint8_t*)0x0 = t1077;

    // 0xf8d9d311a58076ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1078;
    *(uint8_t*)0x0 = t1078;

    // 0xf8d9d311a58076ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1079;
    *(uint8_t*)0x0 = t1079;

    // 0xf8d9d311a58076f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1080;
    *(uint8_t*)0x0 = t1080;

    // 0xf8d9d311a58076f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1081;
    *(uint8_t*)0x0 = t1081;

    // 0xf8d9d311a58076f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;

    // 0xf8d9d311a58076f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1083;
    *(uint8_t*)0x0 = t1083;

    // 0xf8d9d311a58076f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1084;
    *(uint8_t*)0x0 = t1084;

    // 0xf8d9d311a58076fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1085;
    *(uint8_t*)0x0 = t1085;

    // 0xf8d9d311a58076fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1086;
    *(uint8_t*)0x0 = t1086;

    // 0xf8d9d311a58076fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1087;
    *(uint8_t*)0x0 = t1087;

    // 0xf8d9d311a5807700: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1088;
    *(uint8_t*)0x0 = t1088;

    // 0xf8d9d311a5807702: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1089;
    *(uint8_t*)0x0 = t1089;

    // 0xf8d9d311a5807704: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1090;
    *(uint8_t*)0x0 = t1090;

    // 0xf8d9d311a5807706: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1091;
    *(uint8_t*)0x0 = t1091;

    // 0xf8d9d311a5807708: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1092;
    *(uint8_t*)0x0 = t1092;

    // 0xf8d9d311a580770a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1093;
    *(uint8_t*)0x0 = t1093;

    // 0xf8d9d311a580770c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1094;
    *(uint8_t*)0x0 = t1094;

    // 0xf8d9d311a580770e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1095;
    *(uint8_t*)0x0 = t1095;

    // 0xf8d9d311a5807710: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1096;
    *(uint8_t*)0x0 = t1096;

    // 0xf8d9d311a5807712: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1097;
    *(uint8_t*)0x0 = t1097;

    // 0xf8d9d311a5807714: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1098;
    *(uint8_t*)0x0 = t1098;

    // 0xf8d9d311a5807716: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1099;
    *(uint8_t*)0x0 = t1099;
```
