# Devirtualized pseudocode — chain driver_1403c2b1a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c2b1a` |
| seed | `0x9b8943014d6c5196` |
| insns_emulated | `1459` |
| expected_insns | `1398` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403e9b16` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1270 |
| raw mem_writes | 1753 |
| stmts after lifting | 3023 |
| constant-only writes before fold | 1434 |
| constant-only writes after fold  | 1434 |
| byte-stores coalesced | 178 |
| stmts killed by DCE | 1004 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff060
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2053), 0x0)
    t2 = (v2831 - v2833)
    t3 = (v3188 + v3167)
    t4 = (v3223 - v3198)
    t5 = (v3239 + v3198)
    t6 = (v3478 ^ v3474)
    t7 = (v3480 * v3474)
    t8 = (v3491 >> 0x3c)
    t9 = (v3500 >> 0x20)
   t10 = (v3502 >> (zext<64>(extract<7:0>(v3493)) & 0x3f))
   t11 = (v3518 ^ v3516)
   t12 = (v3520 * v3516)
   t13 = (v3531 >> 0x3c)
   t14 = (v3540 >> 0x20)
   t15 = (v3542 >> (zext<64>(extract<7:0>(v3533)) & 0x3f))
   t16 = (v3509 ^ v3487)
   t17 = (v3556 * v3474)
   t18 = (v3549 ^ v3527)
   t19 = (v3567 * v3516)
   t20 = (v3574 ^ v3563)
   t21 = (v3585 + v3578)
   t22 = (v3597 ^ v3595)
   t23 = (v3599 * v3595)
   t24 = (v3610 >> 0x3c)
   t25 = (v3619 >> 0x20)
   t26 = (v3621 >> (zext<64>(extract<7:0>(v3612)) & 0x3f))
   t27 = (v3628 ^ v3606)
   t28 = (v3635 * v3595)
   t29 = (v3642 ^ v3563)
   t30 = (v3653 ^ v3646)
   t31 = (v3664 ^ v3662)
   t32 = (v3666 * v3662)
   t33 = (v3677 >> 0x3c)
   t34 = (v3686 >> 0x20)
   t35 = (v3688 >> (zext<64>(extract<7:0>(v3679)) & 0x3f))
   t36 = (v3695 ^ v3673)
   t37 = (v3702 * v3662)
   t38 = (v3709 ^ v3563)
   t39 = (v3720 ^ v3713)
   t40 = (v3722 | v3655)
   t41 = concat(0x0, ((v3741 == 1) ? 0x1 : 0x0))
   t42 = (v3747 ^ v3745)
   t43 = (v3749 * v3745)
   t44 = (v3760 >> 0x3c)
   t45 = (v3769 >> 0x20)
   t46 = (v3771 >> (zext<64>(extract<7:0>(v3762)) & 0x3f))
   t47 = (v3778 ^ v3756)
   t48 = (v3785 * v3745)
   t49 = (v3792 ^ v3563)
   t50 = concat(0x0, ((v3818 == 1) ? 0x1 : 0x0))
   t51 = (v3826 ^ v3822)
   t52 = (v3828 * v3822)
   t53 = (v3839 >> 0x3c)
   t54 = (v3848 >> 0x20)
   t55 = (v3850 >> (zext<64>(extract<7:0>(v3841)) & 0x3f))
   t56 = zext<?>(v3877)
   t57 = (v3857 ^ v3835)
   t58 = (v3885 * v3822)
   t59 = (v3898 ^ v3896)
   t60 = (v3900 * v3896)
   t61 = (v3911 >> 0x3c)
   t62 = (v3920 >> 0x20)
   t63 = (v3922 >> (zext<64>(extract<7:0>(v3913)) & 0x3f))
   t64 = (v3929 ^ v3907)
   t65 = (v3936 * v3896)
   t66 = (v3892 ^ v3943)
   t67 = (v3956 ^ v3954)
   t68 = (v3958 * v3954)
   t69 = (v3969 >> 0x3c)
   t70 = (v3978 >> 0x20)
   t71 = (v3980 >> (zext<64>(extract<7:0>(v3971)) & 0x3f))
   t72 = (v3994 ^ v3947)
   t73 = (v3987 ^ v3965)
   t74 = (v4003 * v3954)
   t75 = (v4010 ^ v3943)
   t76 = (v4021 ^ v4014)
   t77 = (v3587 * v3878)
   t78 = (v4058 - v4030)
   t79 = (v4023 | v3996)
   t80 = concat(extract<63:8>(v4072), ((v4077 == 1) ? 0x1 : 0x0))
   t81 = (v4083 ^ v4081)
   t82 = (v4085 * v4081)
   t83 = (v4096 >> 0x3c)
   t84 = (v4105 >> 0x20)
   t85 = (v4107 >> (zext<64>(extract<7:0>(v4098)) & 0x3f))
   t86 = (v4114 ^ v4092)
   t87 = (v4136 * v4081)
   t88 = concat(0x0, (0x1 & ((v4077 == 1) ? 0x1 : 0x0)))
   t89 = (v4143 ^ v3943)
   t90 = concat(0x0, ((v4178 == 1) ? 0x1 : 0x0))
   t91 = (v4186 ^ v4184)
   t92 = (v4188 * v4184)
   t93 = (v4199 >> 0x3c)
   t94 = (v4208 >> 0x20)
   t95 = (v4210 >> (zext<64>(extract<7:0>(v4201)) & 0x3f))
   t96 = zext<?>(v4225)
   t97 = zext<?>(v4228)
   t98 = (v4217 ^ v4195)
   t99 = (v4247 * v4184)
  t100 = (v4254 ^ v3943)
  t101 = (v4068 + v4030)
  t102 = (v4284 - v4276)
  t103 = (v4294 + v4286)
  t104 = (v4296 * v4229)
  t105 = (v4304 + v4276)
  t106 = (v4516 - v4308)
  t107 = concat(extract<63:8>(v4030), 0x0)
  t108 = (v4711 - v4308)
  t109 = (v4747 + v4726)
  t110 = (v4784 ^ v4780)
  t111 = (v4786 * v4780)
  t112 = (v4797 >> 0x3c)
  t113 = (v4806 >> 0x20)
  t114 = (v4808 >> (zext<64>(extract<7:0>(v4799)) & 0x3f))
  t115 = (v4815 ^ v4793)
  t116 = (v4839 * v4780)
  t117 = (v4852 ^ v4850)
  t118 = (v4854 * v4850)
  t119 = (v4865 >> 0x3c)
  t120 = (v4874 >> 0x20)
  t121 = (v4876 >> (zext<64>(extract<7:0>(v4867)) & 0x3f))
  t122 = (v4883 ^ v4861)
  t123 = (v4890 * v4850)
  t124 = (v4846 ^ v4897)
  t125 = (v4908 ^ v4901)
  t126 = (v4919 ^ v4917)
  t127 = (v4921 * v4917)
  t128 = (v4932 >> 0x3c)
  t129 = (v4941 >> 0x20)
  t130 = (v4943 >> (zext<64>(extract<7:0>(v4934)) & 0x3f))
  t131 = (v4950 ^ v4928)
  t132 = (v4957 * v4917)
  t133 = (v4964 ^ v4897)
  t134 = (v4975 ^ v4968)
  t135 = (v5016 - v5008)
  t136 = (v4977 | v4910)
  t137 = concat(extract<63:8>(v4910), ((v5035 == 1) ? 0x1 : 0x0))
  t138 = (v5041 ^ v5039)
  t139 = (v5043 * v5039)
  t140 = (v5054 >> 0x3c)
  t141 = (v5063 >> 0x20)
  t142 = (v5065 >> (zext<64>(extract<7:0>(v5056)) & 0x3f))
  t143 = (v5072 ^ v5050)
  t144 = (v5079 * v5039)
  t145 = (v5086 ^ v4897)
  t146 = concat(0x0, ((v5119 == 1) ? 0x1 : 0x0))
  t147 = (v5144 ^ v5142)
  t148 = (v5146 * v5142)
  t149 = (v5157 >> 0x3c)
  t150 = (v5166 >> 0x20)
  t151 = (v5168 >> (zext<64>(extract<7:0>(v5159)) & 0x3f))
  t152 = (v5175 ^ v5153)
  t153 = (v5191 * v5142)
  t154 = (v5198 ^ v4897)
  t155 = (v5008 + v5209)
  t156 = (v5259 + v5202)
  t157 = (v5202 - v4308)
  t158 = (v5317 + v5309)
  t159 = (v5335 + v5327)
  t160 = (v5381 - v5372)
  t161 = (v5391 + v5383)
  t162 = (v5411 | v4229)
  t163 = (v5451 | v5413)
  t164 = (v5393 * v5467)
  t165 = (v5403 + v5474)
  t166 = (v5519 + v5521)
  t167 = (v3878 | v5413)
  t168 = (v5549 * v5523)
  t169 = (v5541 - v5556)
  t170 = (v5523 - v5556)
  t171 = (v5556 + v3040)
  t172 = (v5658 * v5467)
  t173 = (v5680 + v5666)
  t174 = (v5767 + v5759)
  t175 = (v5818 + v4258)
  t176 = (v5820 * v4229)
  t177 = (v5251 + v5828)
  t178 = (v5851 * v5413)
  t179 = (v5859 * v5413)
  t180 = (v5871 + v5867)
  t181 = (v5895 + v5893)
  t182 = (v5853 + v3127)
  t183 = (v5933 + v5925)
  t184 = (v5935 + v5362)
  t185 = zext<?>(v6049)
  t186 = zext<?>(v6110)
  t187 = zext<?>(v6201)
  t188 = zext<?>(v6262)
  t189 = zext<?>(v6293)
  t190 = zext<?>(v6324)
  t191 = zext<?>(v6505)
  t192 = zext<?>(v6596)
  t193 = zext<?>(v6657)
  t194 = zext<?>(v6748)
  t195 = (v6801 + v6799)
  t196 = (v6822 + v6799)
  t197 = (v6803 + 0x140003dc3)
  t198 = (v6851 + v6843)
  t199 = (v6919 ^ v6917)
  t200 = concat(0x7fff001ff0, ((v6932 == 1) ? 0x1 : 0x0))
  t201 = concat(0x0, (((~(v6951) & ~(v6955)) == 1) ? 0x1 : 0x0))
  t202 = (v6971 - v6921)
  t203 = (v6981 + v6973)
  t204 = (v6983 * v6957)
  t205 = (v6921 + v6913)
  t206 = (v6997 + v6993)
  t207 = (v7078 ^ v6917)
  t208 = (v7087 - v7080)
  t209 = (v7112 + v7080)
  t210 = (v7139 ^ v6917)
  t211 = (v7148 + v7141)
  t212 = (v7158 ^ v6917)
  t213 = (v7169 - v7160)
  t214 = (v7185 + v7177)
  t215 = (v7187 * v6957)
  t216 = (v7160 + v6991)
  t217 = (v7199 + v7195)
  t218 = (v7097 + v6963)
  t219 = (v7228 * v6957)
  t220 = (v7236 ^ v6917)
  t221 = (v6911 - v6913)
  t222 = (v7266 - v7238)
  t223 = (v7268 + v7247)
  t224 = (v7276 * v7234)
  t225 = concat(0x0, (((~(v7295) & ~(v7299)) == 1) ? 0x1 : 0x0))
  t226 = (v7268 + v6963)
  t227 = (v7303 - v7278)
  t228 = (v7238 + v7245)
  t229 = (v7319 + v7278)
  t230 = (v7311 * v7301)
  t231 = (v7338 + v7346)
  t232 = (v7380 ^ v7167)
  t233 = (v7389 ^ v7167)
  t234 = (v7391 - v7207)
  t235 = (v7420 - v7382)
  t236 = (v7436 + v7428)
  t237 = (v7382 + v7207)
  t238 = (v7454 + v7446)
  t239 = (v7438 * v7282)
  t240 = (v7456 + v7464)
  t241 = (v7487 ^ v7167)
  t242 = (v6963 - v7489)
  t243 = (v7504 + v7496)
  t244 = concat(0x7fff001ff0, (((v6932 == 1) ? 0x1 : 0x0) | (((~(v7295) & ~(v7299)) == 1) ? 0x1 : 0x0)))
  t245 = zext<?>(v7522)
  t246 = (v7523 * v7506)
  t247 = (v7489 + v7245)
  t248 = (v7529 + v7525)
  t249 = (v7560 ^ v7556)
  t250 = (v7562 * v7556)
  t251 = (v7573 >> 0x3c)
  t252 = (v7582 >> 0x20)
  t253 = (v7584 >> (zext<64>(extract<7:0>(v7575)) & 0x3f))
  t254 = (v7600 ^ v7598)
  t255 = (v7602 * v7598)
  t256 = (v7613 >> 0x3c)
  t257 = (v7622 >> 0x20)
  t258 = (v7624 >> (zext<64>(extract<7:0>(v7615)) & 0x3f))
  t259 = (v7591 ^ v7569)
  t260 = (v7638 * v7556)
  t261 = (v7631 ^ v7609)
  t262 = (v7649 * v7598)
  t263 = (v7656 ^ v7645)
  t264 = (v7667 + v7660)
  t265 = (v7679 ^ v7677)
  t266 = (v7681 * v7677)
  t267 = (v7692 >> 0x3c)
  t268 = (v7701 >> 0x20)
  t269 = (v7703 >> (zext<64>(extract<7:0>(v7694)) & 0x3f))
  t270 = (v7710 ^ v7688)
  t271 = (v7717 * v7677)
  t272 = (v7724 ^ v7645)
  t273 = (v7735 ^ v7728)
  t274 = (v7746 ^ v7744)
  t275 = (v7748 * v7744)
  t276 = (v7759 >> 0x3c)
  t277 = (v7768 >> 0x20)
  t278 = (v7770 >> (zext<64>(extract<7:0>(v7761)) & 0x3f))
  t279 = (v7777 ^ v7755)
  t280 = (v7784 * v7744)
  t281 = (v7791 ^ v7645)
  t282 = (v7802 ^ v7795)
  t283 = (v7804 | v7737)
  t284 = concat(0x0, ((v7823 == 1) ? 0x1 : 0x0))
  t285 = (v7829 ^ v7827)
  t286 = (v7831 * v7827)
  t287 = (v7842 >> 0x3c)
  t288 = (v7851 >> 0x20)
  t289 = (v7853 >> (zext<64>(extract<7:0>(v7844)) & 0x3f))
  t290 = (v7860 ^ v7838)
  t291 = (v7867 * v7827)
  t292 = (v7874 ^ v7645)
  t293 = concat(0x0, ((v7900 == 1) ? 0x1 : 0x0))
  t294 = (v7908 ^ v7904)
  t295 = (v7910 * v7904)
  t296 = (v7921 >> 0x3c)
  t297 = (v7930 >> 0x20)
  t298 = (v7932 >> (zext<64>(extract<7:0>(v7923)) & 0x3f))
  t299 = zext<?>(v7959)
  t300 = (v7939 ^ v7917)
  t301 = (v7967 * v7904)
  t302 = (v7980 ^ v7978)
  t303 = (v7982 * v7978)
  t304 = (v7993 >> 0x3c)
  t305 = (v8002 >> 0x20)
  t306 = (v8004 >> (zext<64>(extract<7:0>(v7995)) & 0x3f))
  t307 = (v8011 ^ v7989)
  t308 = (v8018 * v7978)
  t309 = (v7974 ^ v8025)
  t310 = (v8038 ^ v8036)
  t311 = (v8040 * v8036)
  t312 = (v8051 >> 0x3c)
  t313 = (v8060 >> 0x20)
  t314 = (v8062 >> (zext<64>(extract<7:0>(v8053)) & 0x3f))
  t315 = (v8076 ^ v8029)
  t316 = (v8069 ^ v8047)
  t317 = (v8085 * v8036)
  t318 = (v8092 ^ v8025)
  t319 = (v8103 ^ v8096)
  t320 = (v7669 * v7960)
  t321 = zext<?>(v8118)
  t322 = zext<?>(v8123)
  t323 = (v8142 - v8112)
  t324 = (v8144 * v8124)
  t325 = (v8105 | v8078)
  t326 = concat(extract<63:8>(v8156), ((v8161 == 1) ? 0x1 : 0x0))
  t327 = (v8167 ^ v8165)
  t328 = (v8169 * v8165)
  t329 = (v8180 >> 0x3c)
  t330 = (v8189 >> 0x20)
  t331 = (v8191 >> (zext<64>(extract<7:0>(v8182)) & 0x3f))
  t332 = (v8198 ^ v8176)
  t333 = (v8220 * v8165)
  t334 = concat(0x0, ((((~(v6951) & ~(v6955)) == 1) ? 0x1 : 0x0) & ((v8161 == 1) ? 0x1 : 0x0)))
  t335 = (v8227 ^ v8025)
  t336 = concat(0x0, ((v8262 == 1) ? 0x1 : 0x0))
  t337 = (v8270 ^ v8268)
  t338 = (v8272 * v8268)
  t339 = (v8283 >> 0x3c)
  t340 = (v8292 >> 0x20)
  t341 = (v8294 >> (zext<64>(extract<7:0>(v8285)) & 0x3f))
  t342 = zext<?>(v8309)
  t343 = zext<?>(v8312)
  t344 = (v8301 ^ v8279)
  t345 = (v8331 * v8268)
  t346 = (v8338 ^ v8025)
  t347 = (v8152 + v8112)
  t348 = (v8368 - v8360)
  t349 = (v8378 + v8370)
  t350 = (v8380 * v8313)
  t351 = (v8388 + v8360)
  t352 = zext<?>(v8589)
  t353 = concat(extract<63:8>(v8590), (extract<7:0>(v8116) & (((~(v7295) & ~(v7299)) == 1) ? 0x1 : 0x0)))
  t354 = (v8601 - v8392)
  t355 = zext<?>(v8612)
  t356 = (v8603 * v8613)
  t357 = concat(extract<63:8>(v8112), 0x0)
  t358 = (v8798 - v8392)
  t359 = (v8805 - v8630)
  t360 = (v8834 + v8813)
  t361 = concat(0x0, (((~(v8859) & ~(v8863)) == 1) ? 0x1 : 0x0))
  t362 = (v8871 ^ v8867)
  t363 = (v8873 * v8867)
  t364 = (v8884 >> 0x3c)
  t365 = (v8893 >> 0x20)
  t366 = (v8895 >> (zext<64>(extract<7:0>(v8886)) & 0x3f))
  t367 = (v8902 ^ v8880)
  t368 = (v8926 * v8867)
  t369 = (v8939 ^ v8937)
  t370 = (v8941 * v8937)
  t371 = (v8952 >> 0x3c)
  t372 = (v8961 >> 0x20)
  t373 = (v8963 >> (zext<64>(extract<7:0>(v8954)) & 0x3f))
  t374 = (v8970 ^ v8948)
  t375 = (v8977 * v8937)
  t376 = (v8933 ^ v8984)
  t377 = (v8995 ^ v8988)
  t378 = (v9006 ^ v9004)
  t379 = (v9008 * v9004)
  t380 = (v9019 >> 0x3c)
  t381 = (v9028 >> 0x20)
  t382 = (v9030 >> (zext<64>(extract<7:0>(v9021)) & 0x3f))
  t383 = (v9037 ^ v9015)
  t384 = (v9044 * v9004)
  t385 = (v9051 ^ v8984)
  t386 = (v9062 ^ v9055)
  t387 = zext<?>(v9071)
  t388 = zext<?>(v9074)
  t389 = zext<?>(v9083)
  t390 = (v9097 + v8392)
  t391 = (v9107 - v9099)
  t392 = (v9109 * v9084)
  t393 = (v9064 | v8997)
  t394 = concat(extract<63:8>(v8997), ((v9126 == 1) ? 0x1 : 0x0))
  t395 = (v9132 ^ v9130)
  t396 = (v9134 * v9130)
  t397 = (v9145 >> 0x3c)
  t398 = (v9154 >> 0x20)
  t399 = (v9156 >> (zext<64>(extract<7:0>(v9147)) & 0x3f))
  t400 = (v9163 ^ v9141)
  t401 = (v9170 * v9130)
  t402 = concat(0x0, ((((~(v8859) & ~(v8863)) == 1) ? 0x1 : 0x0) & ((v9126 == 1) ? 0x1 : 0x0)))
  t403 = (v9177 ^ v8984)
  t404 = concat(0x0, ((v9210 == 1) ? 0x1 : 0x0))
  t405 = (v9235 ^ v9233)
  t406 = (v9237 * v9233)
  t407 = (v9248 >> 0x3c)
  t408 = (v9257 >> 0x20)
  t409 = (v9259 >> (zext<64>(extract<7:0>(v9250)) & 0x3f))
  t410 = zext<?>(v9274)
  t411 = zext<?>(v9277)
  t412 = (v9266 ^ v9244)
  t413 = (v9285 * v9233)
  t414 = (v9292 ^ v8984)
  t415 = (v9099 + v9303)
  t416 = (v9313 ^ v8116)
  t417 = (v9303 + v7207)
  t418 = (v9343 + v9335)
  t419 = (v9335 - v9317)
  t420 = (v9361 + v9353)
  t421 = (v9353 + v9296)
  t422 = (v9296 - v8392)
  t423 = (v9379 - v8630)
  t424 = (v9395 - v9117)
  t425 = (v9411 + v9403)
  t426 = (v9305 + v9117)
  t427 = (v9429 + v9421)
  t428 = (v9413 * v9278)
  t429 = (v9431 + v9452)
  t430 = (v9464 ^ v9315)
  t431 = (v9475 - v9466)
  t432 = (v9485 + v9477)
  t433 = (v9495 + v9466)
  t434 = (v9505 | v8313)
  t435 = (v9514 | v9516)
  t436 = (v9363 * v9516)
  t437 = (v9516 | v9529)
  t438 = (v9531 | v7960)
  t439 = (v9538 | v9439)
  t440 = (v9545 | v9507)
  t441 = (v9487 * v9561)
  t442 = (v9497 + v9568)
  t443 = (v9613 + v9615)
  t444 = (v9615 - v9625)
  t445 = (v7960 | v9507)
  t446 = (v9643 * v9617)
  t447 = (v9635 - v9650)
  t448 = (v9617 - v9650)
  t449 = (v9650 + v7120)
  t450 = (v9654 * v9611)
  t451 = (v9662 - v9678)
  t452 = (v9670 + v9678)
  t453 = (v9682 * v9518)
  t454 = (v9690 + v9698)
  t455 = (v9721 ^ v9473)
  t456 = (v9730 - v9625)
  t457 = (v9732 - v9723)
  t458 = (v9750 + v9742)
  t459 = (v9752 * v9561)
  t460 = (v9723 + v9740)
  t461 = (v9772 + v9764)
  t462 = (v9774 + v9760)
  t463 = (v9801 ^ v9473)
  t464 = (v9803 - v9810)
  t465 = (v9820 + v9812)
  t466 = (v9822 * v9518)
  t467 = (v9830 + v9810)
  t468 = (v9371 - v9525)
  t469 = (v9861 + v9853)
  t470 = (v9863 * v9278)
  t471 = (v9525 + v9317)
  t472 = (v9883 + v9875)
  t473 = (v9885 + v9871)
  t474 = (v9912 + v8342)
  t475 = (v9914 * v8313)
  t476 = (v9345 + v9922)
  t477 = (v9945 * v9507)
  t478 = (v9953 * v9507)
  t479 = (v9965 + v9961)
  t480 = (v9967 * v9611)
  t481 = (v9961 - v9975)
  t482 = (v9989 + v9987)
  t483 = (v9991 * v9518)
  t484 = (v9947 + v7207)
  t485 = (v10003 + v9975)
  t486 = (v10011 + v9999)
  t487 = (v10027 + v10019)
  t488 = (v10029 + v9456)
  t489 = extract<63:56>(v2048)
  t490 = extract<55:48>(v2048)
  t491 = extract<47:40>(v2048)
  t492 = extract<39:32>(v2048)
  t493 = extract<31:24>(v2048)
  t494 = extract<23:16>(v2048)
  t495 = extract<15:8>(v2048)
  t496 = extract<63:56>(v2050)
  t497 = extract<55:48>(v2050)
  t498 = extract<47:40>(v2050)
  t499 = extract<39:32>(v2050)
  t500 = extract<31:24>(v2050)
  t501 = extract<23:16>(v2050)
  t502 = extract<15:8>(v2050)
  t503 = extract<63:56>(v2054)
  t504 = extract<55:48>(v2054)
  t505 = extract<47:40>(v2054)
  t506 = extract<39:32>(v2054)
  t507 = extract<31:24>(v2054)
  t508 = extract<23:16>(v2054)
  t509 = extract<15:8>(v2054)
  t510 = extract<63:56>(v2058)
  t511 = extract<55:48>(v2058)
  t512 = extract<47:40>(v2058)
  t513 = extract<39:32>(v2058)
  t514 = extract<31:24>(v2058)
  t515 = extract<23:16>(v2058)
  t516 = extract<15:8>(v2058)
  t517 = extract<63:56>(v2056)
  t518 = extract<55:48>(v2056)
  t519 = extract<47:40>(v2056)
  t520 = extract<39:32>(v2056)
  t521 = extract<31:24>(v2056)
  t522 = extract<23:16>(v2056)
  t523 = extract<15:8>(v2056)
  t524 = extract<63:56>(v2051)
  t525 = extract<55:48>(v2051)
  t526 = extract<47:40>(v2051)
  t527 = extract<39:32>(v2051)
  t528 = extract<31:24>(v2051)
  t529 = extract<23:16>(v2051)
  t530 = extract<15:8>(v2051)
  t531 = extract<63:56>(v2053)
  t532 = extract<55:48>(v2053)
  t533 = extract<47:40>(v2053)
  t534 = extract<39:32>(v2053)
  t535 = extract<31:24>(v2053)
  t536 = extract<23:16>(v2053)
  t537 = extract<15:8>(v2053)
  t538 = extract<63:56>(v2055)
  t539 = extract<55:48>(v2055)
  t540 = extract<47:40>(v2055)
  t541 = extract<39:32>(v2055)
  t542 = extract<31:24>(v2055)
  t543 = extract<23:16>(v2055)
  t544 = extract<15:8>(v2055)
  t545 = extract<63:56>(v2057)
  t546 = extract<55:48>(v2057)
  t547 = extract<47:40>(v2057)
  t548 = extract<39:32>(v2057)
  t549 = extract<31:24>(v2057)
  t550 = extract<23:16>(v2057)
  t551 = extract<15:8>(v2057)
  t552 = extract<63:56>(v2403)
  t553 = extract<55:48>(v2403)
  t554 = extract<47:40>(v2403)
  t555 = extract<39:32>(v2403)
  t556 = extract<31:24>(v2403)
  t557 = extract<23:16>(v2403)
  t558 = extract<15:8>(v2403)
  t559 = extract<63:56>(v2059)
  t560 = extract<55:48>(v2059)
  t561 = extract<47:40>(v2059)
  t562 = extract<39:32>(v2059)
  t563 = extract<31:24>(v2059)
  t564 = extract<23:16>(v2059)
  t565 = extract<15:8>(v2059)
  t566 = extract<63:56>(v2049)
  t567 = extract<55:48>(v2049)
  t568 = extract<47:40>(v2049)
  t569 = extract<39:32>(v2049)
  t570 = extract<31:24>(v2049)
  t571 = extract<23:16>(v2049)
  t572 = extract<15:8>(v2049)
  t573 = extract<63:56>(v2818)
  t574 = extract<55:48>(v2818)
  t575 = extract<47:40>(v2818)
  t576 = extract<39:32>(v2818)
  t577 = extract<31:24>(v2818)
  t578 = extract<23:16>(v2818)
  t579 = extract<15:8>(v2818)
  t580 = extract<63:56>(v2959)
  t581 = extract<55:48>(v2959)
  t582 = extract<47:40>(v2959)
  t583 = extract<39:32>(v2959)
  t584 = extract<31:24>(v2959)
  t585 = extract<23:16>(v2959)
  t586 = extract<15:8>(v2959)
  t587 = extract<63:56>(v2831)
  t588 = extract<55:48>(v2831)
  t589 = extract<47:40>(v2831)
  t590 = extract<39:32>(v2831)
  t591 = extract<31:24>(v2831)
  t592 = extract<23:16>(v2831)
  t593 = extract<15:8>(v2831)
  t594 = extract<63:56>(v3167)
  t595 = extract<55:48>(v3167)
  t596 = extract<47:40>(v3167)
  t597 = extract<39:32>(v3167)
  t598 = extract<31:24>(v3167)
  t599 = extract<23:16>(v3167)
  t600 = extract<15:8>(v3167)
  t601 = extract<63:56>(v3281)
  t602 = extract<55:48>(v3281)
  t603 = extract<47:40>(v3281)
  t604 = extract<39:32>(v3281)
  t605 = extract<31:24>(v3281)
  t606 = extract<23:16>(v3281)
  t607 = extract<15:8>(v3281)
  t608 = (v3796 - v3803)
  t609 = (extract<31:0>(v3820) & extract<31:0>(v3743))
  t610 = (v4156 - v4163)
  t611 = (0x1 & ((v4077 == 1) ? 0x1 : 0x0))
  t612 = zext<?>(v4224)
  t613 = (extract<31:0>(v4182) & v4225)
  t614 = extract<63:56>(v4229)
  t615 = extract<55:48>(v4229)
  t616 = extract<47:40>(v4229)
  t617 = extract<39:32>(v4229)
  t618 = extract<31:24>(v4228)
  t619 = extract<23:16>(v4228)
  t620 = extract<15:8>(v4228)
  t621 = extract<63:56>(v4258)
  t622 = extract<55:48>(v4258)
  t623 = extract<47:40>(v4258)
  t624 = extract<39:32>(v4258)
  t625 = extract<31:24>(v4258)
  t626 = extract<23:16>(v4258)
  t627 = extract<15:8>(v4258)
  t628 = (v5097 - v5104)
  t629 = extract<63:56>(v5362)
  t630 = extract<55:48>(v5362)
  t631 = extract<47:40>(v5362)
  t632 = extract<39:32>(v5362)
  t633 = extract<31:24>(v5362)
  t634 = extract<23:16>(v5362)
  t635 = extract<15:8>(v5362)
  t636 = extract<63:56>(v5478)
  t637 = extract<55:48>(v5478)
  t638 = extract<47:40>(v5478)
  t639 = extract<39:32>(v5478)
  t640 = extract<31:24>(v5478)
  t641 = extract<23:16>(v5478)
  t642 = extract<15:8>(v5478)
  t643 = extract<63:56>(v5608)
  t644 = extract<55:48>(v5608)
  t645 = extract<47:40>(v5608)
  t646 = extract<39:32>(v5608)
  t647 = extract<31:24>(v5608)
  t648 = extract<23:16>(v5608)
  t649 = extract<15:8>(v5608)
  t650 = extract<63:56>(v5688)
  t651 = extract<55:48>(v5688)
  t652 = extract<47:40>(v5688)
  t653 = extract<39:32>(v5688)
  t654 = extract<31:24>(v5688)
  t655 = extract<23:16>(v5688)
  t656 = extract<15:8>(v5688)
  t657 = extract<63:56>(v5832)
  t658 = extract<55:48>(v5832)
  t659 = extract<47:40>(v5832)
  t660 = extract<39:32>(v5832)
  t661 = extract<31:24>(v5832)
  t662 = extract<23:16>(v5832)
  t663 = extract<15:8>(v5832)
  t664 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t665 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t666 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t667 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t668 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5697, v5698, v5699, v5700, v5701, v5702, v5703, v5704)
  t669 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t670 = concat(v5617, v5618, v5619, v5620, v5621, v5622, v5623, v5624, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t671 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t672 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t673 = concat(v5500, v5501, v5502, v5503, v5504, v5505, v5506, v5507, v5489, v5490, v5491, v5492, v5493, v5494, v5495, v5496)
  t674 = extract<63:56>(v6803)
  t675 = extract<55:48>(v6803)
  t676 = extract<47:40>(v6803)
  t677 = extract<39:32>(v6803)
  t678 = extract<31:24>(v6803)
  t679 = extract<23:16>(v6803)
  t680 = extract<15:8>(v6803)
  t681 = extract<63:56>(v6824)
  t682 = extract<55:48>(v6824)
  t683 = extract<47:40>(v6824)
  t684 = extract<39:32>(v6824)
  t685 = extract<31:24>(v6824)
  t686 = extract<23:16>(v6824)
  t687 = extract<15:8>(v6824)
  t688 = extract<63:56>(v5959)
  t689 = extract<55:48>(v5959)
  t690 = extract<47:40>(v5959)
  t691 = extract<39:32>(v5959)
  t692 = extract<31:24>(v5959)
  t693 = extract<23:16>(v5959)
  t694 = extract<15:8>(v5959)
  t695 = extract<63:56>(v6885)
  t696 = extract<55:48>(v6885)
  t697 = extract<47:40>(v6885)
  t698 = extract<39:32>(v6885)
  t699 = extract<31:24>(v6885)
  t700 = extract<23:16>(v6885)
  t701 = extract<15:8>(v6885)
  t702 = extract<63:56>(v6898)
  t703 = extract<55:48>(v6898)
  t704 = extract<47:40>(v6898)
  t705 = extract<39:32>(v6898)
  t706 = extract<31:24>(v6898)
  t707 = extract<23:16>(v6898)
  t708 = extract<15:8>(v6898)
  t709 = (v6917 - v6928)
  t710 = (v6917 - v6940)
  t711 = extract<63:56>(v7024)
  t712 = extract<55:48>(v7024)
  t713 = extract<47:40>(v7024)
  t714 = extract<39:32>(v7024)
  t715 = extract<31:24>(v7024)
  t716 = extract<23:16>(v7024)
  t717 = extract<15:8>(v7024)
  t718 = extract<63:56>(v7039)
  t719 = extract<55:48>(v7039)
  t720 = extract<47:40>(v7039)
  t721 = extract<39:32>(v7039)
  t722 = extract<31:24>(v7039)
  t723 = extract<23:16>(v7039)
  t724 = extract<15:8>(v7039)
  t725 = extract<63:56>(v6911)
  t726 = extract<55:48>(v6911)
  t727 = extract<47:40>(v6911)
  t728 = extract<39:32>(v6911)
  t729 = extract<31:24>(v6911)
  t730 = extract<23:16>(v6911)
  t731 = extract<15:8>(v6911)
  t732 = extract<63:56>(v7089)
  t733 = extract<55:48>(v7089)
  t734 = extract<47:40>(v7089)
  t735 = extract<39:32>(v7089)
  t736 = extract<31:24>(v7089)
  t737 = extract<23:16>(v7089)
  t738 = extract<15:8>(v7089)
  t739 = extract<63:56>(v7120)
  t740 = extract<55:48>(v7120)
  t741 = extract<47:40>(v7120)
  t742 = extract<39:32>(v7120)
  t743 = extract<31:24>(v7120)
  t744 = extract<23:16>(v7120)
  t745 = extract<15:8>(v7120)
  t746 = extract<63:56>(v7209)
  t747 = extract<55:48>(v7209)
  t748 = extract<47:40>(v7209)
  t749 = extract<39:32>(v7209)
  t750 = extract<31:24>(v7209)
  t751 = extract<23:16>(v7209)
  t752 = extract<15:8>(v7209)
  t753 = extract<63:56>(v7247)
  t754 = extract<55:48>(v7247)
  t755 = extract<47:40>(v7247)
  t756 = extract<39:32>(v7247)
  t757 = extract<31:24>(v7247)
  t758 = extract<23:16>(v7247)
  t759 = extract<15:8>(v7247)
  t760 = (v7167 - v7284)
  t761 = extract<63:56>(v7361)
  t762 = extract<55:48>(v7361)
  t763 = extract<47:40>(v7361)
  t764 = extract<39:32>(v7361)
  t765 = extract<31:24>(v7361)
  t766 = extract<23:16>(v7361)
  t767 = extract<15:8>(v7361)
  t768 = extract<63:56>(v7167)
  t769 = extract<55:48>(v7167)
  t770 = extract<47:40>(v7167)
  t771 = extract<39:32>(v7167)
  t772 = extract<31:24>(v7167)
  t773 = extract<23:16>(v7167)
  t774 = extract<15:8>(v7167)
  t775 = extract<63:56>(v7468)
  t776 = extract<55:48>(v7468)
  t777 = extract<47:40>(v7468)
  t778 = extract<39:32>(v7468)
  t779 = extract<31:24>(v7468)
  t780 = extract<23:16>(v7468)
  t781 = extract<15:8>(v7468)
  t782 = (((v6932 == 1) ? 0x1 : 0x0) | (((~(v7295) & ~(v7299)) == 1) ? 0x1 : 0x0))
  t783 = zext<?>(v7521)
  t784 = extract<63:56>(v7537)
  t785 = extract<55:48>(v7537)
  t786 = extract<47:40>(v7537)
  t787 = extract<39:32>(v7537)
  t788 = extract<31:24>(v7537)
  t789 = extract<23:16>(v7537)
  t790 = extract<15:8>(v7537)
  t791 = (v7878 - v7885)
  t792 = extract<63:56>(v7150)
  t793 = extract<55:48>(v7150)
  t794 = extract<47:40>(v7150)
  t795 = extract<39:32>(v7150)
  t796 = extract<31:24>(v7150)
  t797 = extract<23:16>(v7150)
  t798 = extract<15:8>(v7150)
  t799 = (extract<31:0>(v7902) & extract<31:0>(v7825))
  t800 = extract<31:0>(v8116)
  t801 = (v8118 & extract<31:0>(v8121))
  t802 = extract<63:56>(v8124)
  t803 = extract<55:48>(v8124)
  t804 = extract<47:40>(v8124)
  t805 = extract<39:32>(v8124)
  t806 = extract<31:24>(v8123)
  t807 = extract<23:16>(v8123)
  t808 = extract<15:8>(v8123)
  t809 = extract<63:56>(v7946)
  t810 = extract<55:48>(v7946)
  t811 = extract<47:40>(v7946)
  t812 = extract<39:32>(v7946)
  t813 = extract<31:24>(v7946)
  t814 = extract<23:16>(v7946)
  t815 = extract<15:8>(v7946)
  t816 = (v8240 - v8247)
  t817 = ((((~(v6951) & ~(v6955)) == 1) ? 0x1 : 0x0) & ((v8161 == 1) ? 0x1 : 0x0))
  t818 = zext<?>(v8308)
  t819 = (extract<31:0>(v8266) & v8309)
  t820 = extract<63:56>(v8313)
  t821 = extract<55:48>(v8313)
  t822 = extract<47:40>(v8313)
  t823 = extract<39:32>(v8313)
  t824 = extract<31:24>(v8312)
  t825 = extract<23:16>(v8312)
  t826 = extract<15:8>(v8312)
  t827 = extract<63:56>(v8342)
  t828 = extract<55:48>(v8342)
  t829 = extract<47:40>(v8342)
  t830 = extract<39:32>(v8342)
  t831 = extract<31:24>(v8342)
  t832 = extract<23:16>(v8342)
  t833 = extract<15:8>(v8342)
  t834 = (extract<7:0>(v8116) & (((~(v7295) & ~(v7299)) == 1) ? 0x1 : 0x0))
  t835 = zext<?>(v8611)
  t836 = extract<63:56>(v8613)
  t837 = extract<55:48>(v8613)
  t838 = extract<47:40>(v8613)
  t839 = extract<39:32>(v8613)
  t840 = extract<31:24>(v8612)
  t841 = extract<23:16>(v8612)
  t842 = extract<15:8>(v8612)
  t843 = extract<63:56>(v8630)
  t844 = extract<55:48>(v8630)
  t845 = extract<47:40>(v8630)
  t846 = extract<39:32>(v8630)
  t847 = extract<31:24>(v8630)
  t848 = extract<23:16>(v8630)
  t849 = extract<15:8>(v8630)
  t850 = (v8116 - v8848)
  t851 = extract<63:56>(v8911)
  t852 = extract<55:48>(v8911)
  t853 = extract<47:40>(v8911)
  t854 = extract<39:32>(v8911)
  t855 = extract<31:24>(v8911)
  t856 = extract<23:16>(v8911)
  t857 = extract<15:8>(v8911)
  t858 = (v9071 & extract<31:0>(v8865))
  t859 = extract<7:0>(v9074)
  t860 = zext<?>(v9082)
  t861 = extract<63:56>(v9084)
  t862 = extract<55:48>(v9084)
  t863 = extract<47:40>(v9084)
  t864 = extract<39:32>(v9084)
  t865 = extract<31:24>(v9083)
  t866 = extract<23:16>(v9083)
  t867 = extract<15:8>(v9083)
  t868 = (v9188 - v9195)
  t869 = extract<63:56>(v9216)
  t870 = extract<55:48>(v9216)
  t871 = extract<47:40>(v9216)
  t872 = extract<39:32>(v9216)
  t873 = extract<31:24>(v9216)
  t874 = extract<23:16>(v9216)
  t875 = extract<15:8>(v9216)
  t876 = ((((~(v8859) & ~(v8863)) == 1) ? 0x1 : 0x0) & ((v9126 == 1) ? 0x1 : 0x0))
  t877 = zext<?>(v9273)
  t878 = (extract<31:0>(v9231) & v9274)
  t879 = extract<63:56>(v9317)
  t880 = extract<55:48>(v9317)
  t881 = extract<47:40>(v9317)
  t882 = extract<39:32>(v9317)
  t883 = extract<31:24>(v9317)
  t884 = extract<23:16>(v9317)
  t885 = extract<15:8>(v9317)
  t886 = extract<63:56>(v9278)
  t887 = extract<55:48>(v9278)
  t888 = extract<47:40>(v9278)
  t889 = extract<39:32>(v9278)
  t890 = extract<31:24>(v9277)
  t891 = extract<23:16>(v9277)
  t892 = extract<15:8>(v9277)
  t893 = extract<63:56>(v9456)
  t894 = extract<55:48>(v9456)
  t895 = extract<47:40>(v9456)
  t896 = extract<39:32>(v9456)
  t897 = extract<31:24>(v9456)
  t898 = extract<23:16>(v9456)
  t899 = extract<15:8>(v9456)
  t900 = extract<63:56>(v9572)
  t901 = extract<55:48>(v9572)
  t902 = extract<47:40>(v9572)
  t903 = extract<39:32>(v9572)
  t904 = extract<31:24>(v9572)
  t905 = extract<23:16>(v9572)
  t906 = extract<15:8>(v9572)
  t907 = extract<63:56>(v9702)
  t908 = extract<55:48>(v9702)
  t909 = extract<47:40>(v9702)
  t910 = extract<39:32>(v9702)
  t911 = extract<31:24>(v9702)
  t912 = extract<23:16>(v9702)
  t913 = extract<15:8>(v9702)
  t914 = extract<63:56>(v9782)
  t915 = extract<55:48>(v9782)
  t916 = extract<47:40>(v9782)
  t917 = extract<39:32>(v9782)
  t918 = extract<31:24>(v9782)
  t919 = extract<23:16>(v9782)
  t920 = extract<15:8>(v9782)
  t921 = extract<63:56>(v9834)
  t922 = extract<55:48>(v9834)
  t923 = extract<47:40>(v9834)
  t924 = extract<39:32>(v9834)
  t925 = extract<31:24>(v9834)
  t926 = extract<23:16>(v9834)
  t927 = extract<15:8>(v9834)
  t928 = extract<63:56>(v9893)
  t929 = extract<55:48>(v9893)
  t930 = extract<47:40>(v9893)
  t931 = extract<39:32>(v9893)
  t932 = extract<31:24>(v9893)
  t933 = extract<23:16>(v9893)
  t934 = extract<15:8>(v9893)
  t935 = extract<63:56>(v9926)
  t936 = extract<55:48>(v9926)
  t937 = extract<47:40>(v9926)
  t938 = extract<39:32>(v9926)
  t939 = extract<31:24>(v9926)
  t940 = extract<23:16>(v9926)
  t941 = extract<15:8>(v9926)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14007763d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14008ef0e: mov rbp, rsp
    rbp = v2783;

    // 0x14008ef18: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14008ef20: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14008ef29: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x14008ef31: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x14008ef39: mov r9, r12
    r9 = v2673;

    // 0x14008ef3c: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x14008ef5e: setb r13b
    r13 = t1;

    // 0x14008ef7d: mov rbx, rax
    rbx = v2879;

    // 0x14008ef83: mov rsi, rbx
    rsi = v2883;

    // 0x14008ef96: mov r10, qword ptr [r9 + 0xc0]
    r10 = v2390;

    // 0x14008ef9d: imul r8, r12
    r8 = v2903;

    // 0x14008efae: mov rsi, qword ptr [r9 + 0xf0]
    rsi = v2406;

    // 0x14008efbc: mov rsi, qword ptr [r9 + 0x158]
    rsi = v2059;

    // 0x14008efc3: mov rcx, qword ptr [r9 + 0x170]
    rcx = v2049;

    // 0x14008efce: mov rcx, qword ptr [r9 + 0x198]
    rcx = v2729;

    // 0x14008f001: mov rdx, rcx
    rdx = v3009;

    // 0x14008f046: mov rcx, r14
    rcx = v2837;

    // 0x14008f05c: imul r9, r12
    r9 = v3107;

    // 0x14008f063: mov rax, r10
    rax = v2911;

    // 0x14008f071: imul r10, r12
    r10 = v3148;

    // 0x14008f075: mov rdx, r12
    rdx = v2877;

    // 0x14008f085: mov r12, r11
    r12 = v2833;

    // 0x14008f088: sub r15, r11
    r15 = t2;

    // 0x14008f09f: lea r14, [r11 + r15]
    r14 = t3;

    // 0x14008f0a3: imul r14, rdx
    r14 = v3196;

    // 0x14008f0a7: mov r9, rdx
    r9 = v3154;

    // 0x14008f0bf: sub r11, r14
    r11 = t4;

    // 0x14008f0cc: add rdi, r14
    rdi = t5;

    // 0x14008f0d7: add rdi, r11
    rdi = v3258;

    // 0x14008f123: imul r15, r9
    r15 = v3358;

    // 0x14008f14b: or r13b, dl
    r13 = t1;

    // 0x14008f159: add rax, rcx
    rax = v3447;

    // 0x14008f16a: mov r12, qword ptr [rbp - 0x48]
    r12 = v2818;

    // 0x14008f16e: mov r14, r12
    r14 = v3476;

    // 0x14008f171: xor r14, rbx
    r14 = t6;

    // 0x14008f174: imul r14, rbx
    r14 = t7;

    // 0x14008f178: mov rcx, r14
    rcx = v3487;

    // 0x14008f17b: shr rcx, 0x3c
    rcx = t8;

    // 0x14008f17f: mov r11, r14
    r11 = v3487;

    // 0x14008f182: shr r11, 0x20
    r11 = t9;

    // 0x14008f186: shr r11, cl
    r11 = t10;

    // 0x14008f193: mov rax, r12
    rax = v3476;

    // 0x14008f196: xor rax, r15
    rax = t11;

    // 0x14008f199: imul rax, r15
    rax = t12;

    // 0x14008f19d: mov rcx, rax
    rcx = v3527;

    // 0x14008f1a0: shr rcx, 0x3c
    rcx = t13;

    // 0x14008f1a4: mov r13, rax
    r13 = v3527;

    // 0x14008f1a7: shr r13, 0x20
    r13 = t14;

    // 0x14008f1ab: shr r13, cl
    r13 = t15;

    // 0x14008f1ae: xor r11, r14
    r11 = t16;

    // 0x14008f1b1: imul r11, rbx
    r11 = t17;

    // 0x14008f1b5: xor r13, rax
    r13 = t18;

    // 0x14008f1b8: imul r13, r15
    r13 = t19;

    // 0x14008f1bc: xor r13, r11
    r13 = t20;

    // 0x14008f1c9: add rbx, r13
    rbx = t21;

    // 0x14008f1d6: mov r14, r12
    r14 = v3476;

    // 0x14008f1d9: xor r14, rax
    r14 = t22;

    // 0x14008f1dc: imul r14, rax
    r14 = t23;

    // 0x14008f1e0: mov rcx, r14
    rcx = v3606;

    // 0x14008f1e3: shr rcx, 0x3c
    rcx = t24;

    // 0x14008f1e7: mov r15, r14
    r15 = v3606;

    // 0x14008f1ea: shr r15, 0x20
    r15 = t25;

    // 0x14008f1ee: shr r15, cl
    r15 = t26;

    // 0x14008f1f1: xor r15, r14
    r15 = t27;

    // 0x14008f1f4: imul r15, rax
    r15 = t28;

    // 0x14008f1f8: xor r15, r11
    r15 = t29;

    // 0x14008f205: xor rax, r15
    rax = t30;

    // 0x14008f212: mov r15, r12
    r15 = v3476;

    // 0x14008f215: xor r15, r14
    r15 = t31;

    // 0x14008f218: imul r15, r14
    r15 = t32;

    // 0x14008f21c: mov rcx, r15
    rcx = v3673;

    // 0x14008f21f: shr rcx, 0x3c
    rcx = t33;

    // 0x14008f223: mov r13, r15
    r13 = v3673;

    // 0x14008f226: shr r13, 0x20
    r13 = t34;

    // 0x14008f22a: shr r13, cl
    r13 = t35;

    // 0x14008f22d: xor r13, r15
    r13 = t36;

    // 0x14008f230: imul r13, r14
    r13 = t37;

    // 0x14008f234: xor r13, r11
    r13 = t38;

    // 0x14008f241: xor rcx, r13
    rcx = t39;

    // 0x14008f247: or rcx, rax
    rcx = t40;

    // 0x14008f24a: sete r14b
    r14 = t41;

    // 0x14008f258: mov r13, r12
    r13 = v3476;

    // 0x14008f25b: xor r13, rax
    r13 = t42;

    // 0x14008f25e: imul r13, rax
    r13 = t43;

    // 0x14008f262: mov rcx, r13
    rcx = v3756;

    // 0x14008f265: shr rcx, 0x3c
    rcx = t44;

    // 0x14008f269: mov r15, r13
    r15 = v3756;

    // 0x14008f26c: shr r15, 0x20
    r15 = t45;

    // 0x14008f270: shr r15, cl
    r15 = t46;

    // 0x14008f273: xor r15, r13
    r15 = t47;

    // 0x14008f276: imul r15, rax
    r15 = t48;

    // 0x14008f27a: xor r15, r11
    r15 = t49;

    // 0x14008f28d: sete r13b
    r13 = t50;

    // 0x14008f29b: mov rdi, rsi
    rdi = v2957;

    // 0x14008f29e: mov r15, rsi
    r15 = v2957;

    // 0x14008f2a1: xor r15, rax
    r15 = t51;

    // 0x14008f2a4: imul r15, rax
    r15 = t52;

    // 0x14008f2a8: mov rcx, r15
    rcx = v3835;

    // 0x14008f2ab: shr rcx, 0x3c
    rcx = t53;

    // 0x14008f2af: mov r11, r15
    r11 = v3835;

    // 0x14008f2b2: shr r11, 0x20
    r11 = t54;

    // 0x14008f2b6: shr r11, cl
    r11 = t55;

    // 0x14008f2b9: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3040;

    // 0x14008f2c1: and r13d, r14d
    r13 = t56;

    // 0x14008f2c4: xor r11, r15
    r11 = t57;

    // 0x14008f2c7: imul r11, rax
    r11 = t58;

    // 0x14008f2d5: mov r10, rdi
    r10 = v3824;

    // 0x14008f2d8: xor r10, rax
    r10 = t59;

    // 0x14008f2db: imul r10, rax
    r10 = t60;

    // 0x14008f2df: mov rcx, r10
    rcx = v3907;

    // 0x14008f2e2: shr rcx, 0x3c
    rcx = t61;

    // 0x14008f2e6: mov r8, r10
    r8 = v3907;

    // 0x14008f2e9: shr r8, 0x20
    r8 = t62;

    // 0x14008f2ed: shr r8, cl
    r8 = t63;

    // 0x14008f2f0: xor r8, r10
    r8 = t64;

    // 0x14008f2f3: imul r8, rax
    r8 = t65;

    // 0x14008f2f7: xor r11, r8
    r11 = t66;

    // 0x14008f304: mov r10, rdi
    r10 = v3824;

    // 0x14008f307: xor r10, rax
    r10 = t67;

    // 0x14008f30a: imul r10, rax
    r10 = t68;

    // 0x14008f30e: mov rcx, r10
    rcx = v3965;

    // 0x14008f311: shr rcx, 0x3c
    rcx = t69;

    // 0x14008f315: mov r14, r10
    r14 = v3965;

    // 0x14008f318: shr r14, 0x20
    r14 = t70;

    // 0x14008f31c: shr r14, cl
    r14 = t71;

    // 0x14008f329: xor rcx, r11
    rcx = t72;

    // 0x14008f32c: xor r14, r10
    r14 = t73;

    // 0x14008f32f: imul r14, rax
    r14 = t74;

    // 0x14008f333: xor r14, r8
    r14 = t75;

    // 0x14008f340: xor rax, r14
    rax = t76;

    // 0x14008f343: imul rbx, r13
    rbx = t77;

    // 0x14008f347: mov r12, qword ptr [rbp - 0x58]
    r12 = v3087;

    // 0x14008f34e: mov rdx, r9
    rdx = v3202;

    // 0x14008f362: sub r10, rbx
    r10 = t78;

    // 0x14008f365: imul r10, r11
    r10 = v4060;

    // 0x14008f369: or rax, rcx
    rax = t79;

    // 0x14008f36c: sete al
    rax = t80;

    // 0x14008f379: mov r14, rdi
    r14 = v3824;

    // 0x14008f37c: xor r14, r11
    r14 = t81;

    // 0x14008f37f: imul r14, r11
    r14 = t82;

    // 0x14008f383: mov rcx, r14
    rcx = v4092;

    // 0x14008f386: shr rcx, 0x3c
    rcx = t83;

    // 0x14008f38a: mov r15, r14
    r15 = v4092;

    // 0x14008f38d: shr r15, 0x20
    r15 = t84;

    // 0x14008f391: shr r15, cl
    r15 = t85;

    // 0x14008f39e: mov r9, qword ptr [rbp - 8]
    r9 = v3129;

    // 0x14008f3a6: xor r15, r14
    r15 = t86;

    // 0x14008f3a9: imul r15, r11
    r15 = t87;

    // 0x14008f3ad: mov r11, rdx
    r11 = v4038;

    // 0x14008f3b0: and r11b, al
    r11 = t88;

    // 0x14008f3b3: xor r15, r8
    r15 = t89;

    // 0x14008f3c5: sete cl
    rcx = t90;

    // 0x14008f3c8: mov rdx, rcx
    rdx = v4180;

    // 0x14008f3d5: mov rsi, rdi
    rsi = v3824;

    // 0x14008f3d8: xor rsi, rax
    rsi = t91;

    // 0x14008f3db: imul rsi, rax
    rsi = t92;

    // 0x14008f3df: mov rcx, rsi
    rcx = v4195;

    // 0x14008f3e2: shr rcx, 0x3c
    rcx = t93;

    // 0x14008f3e6: mov rdi, rsi
    rdi = v4195;

    // 0x14008f3e9: shr rdi, 0x20
    rdi = t94;

    // 0x14008f3ed: shr rdi, cl
    rdi = t95;

    // 0x14008f3f0: movzx ecx, r11b
    rcx = t96;

    // 0x14008f3f4: and edx, ecx
    rdx = t97;

    // 0x14008f3fa: xor rdi, rsi
    rdi = t98;

    // 0x14008f3fd: imul rdi, rax
    rdi = t99;

    // 0x14008f401: xor rdi, r8
    rdi = t100;

    // 0x14008f408: add r10, rbx
    r10 = t101;

    // 0x14008f40b: mov rax, rdi
    rax = v4258;

    // 0x14008f40e: sub rax, r10
    rax = t102;

    // 0x14008f41b: add r11, rax
    r11 = t103;

    // 0x14008f41e: imul r11, rdx
    r11 = t104;

    // 0x14008f422: add r11, r10
    r11 = t105;

    // 0x14008f42f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2972;

    // 0x14008f433: mov r8, rdx
    r8 = v4318;

    // 0x14008f43d: mov rcx, r8
    rcx = v4329;

    // 0x14008f444: mov rsi, r8
    rsi = v4329;

    // 0x14008f458: mov r10, rdx
    r10 = v4318;

    // 0x14008f45b: mov r14, rdx
    r14 = v4318;

    // 0x14008f465: mov rcx, r10
    rcx = v4371;

    // 0x14008f46c: mov rdx, r10
    rdx = v4371;

    // 0x14008f49e: mov rsi, r14
    rsi = v4362;

    // 0x14008f4a8: mov rcx, rsi
    rcx = v4449;

    // 0x14008f4af: mov r8, rsi
    r8 = v4449;

    // 0x14008f4d3: mov r8, qword ptr [rbp - 0x18]
    r8 = v3221;

    // 0x14008f4e4: sub rsi, r11
    rsi = t106;

    // 0x14008f4f2: mov r10, rsi
    r10 = v4539;

    // 0x14008f4f8: sete bl
    rbx = t107;

    // 0x14008f505: mov rsi, r14
    rsi = v4362;

    // 0x14008f50f: mov rcx, rsi
    rcx = v4565;

    // 0x14008f516: mov rdi, rsi
    rdi = v4565;

    // 0x14008f520: and bl, r8b
    rbx = t107;

    // 0x14008f53f: mov r8, rcx
    r8 = v4636;

    // 0x14008f54c: mov rsi, r14
    rsi = v4362;

    // 0x14008f556: mov rcx, rsi
    rcx = v4651;

    // 0x14008f55d: mov rdi, rsi
    rdi = v4651;

    // 0x14008f57b: sub rdi, r11
    rdi = t108;

    // 0x14008f57e: sub rdi, r10
    rdi = v4718;

    // 0x14008f581: mov r15, r10
    r15 = v4543;

    // 0x14008f592: add r14, rdi
    r14 = t109;

    // 0x14008f5b5: mov r10, qword ptr [rbp - 0x30]
    r10 = v2959;

    // 0x14008f5b9: mov rdi, r10
    rdi = v4782;

    // 0x14008f5bc: xor rdi, rax
    rdi = t110;

    // 0x14008f5bf: imul rdi, rax
    rdi = t111;

    // 0x14008f5c3: mov rcx, rdi
    rcx = v4793;

    // 0x14008f5c6: shr rcx, 0x3c
    rcx = t112;

    // 0x14008f5ca: mov rsi, rdi
    rsi = v4793;

    // 0x14008f5cd: shr rsi, 0x20
    rsi = t113;

    // 0x14008f5d1: shr rsi, cl
    rsi = t114;

    // 0x14008f5de: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3388;

    // 0x14008f5e2: mov r8, qword ptr [rbp - 0x10]
    r8 = v3281;

    // 0x14008f5ea: xor rsi, rdi
    rsi = t115;

    // 0x14008f5ed: imul rsi, rax
    rsi = t116;

    // 0x14008f5fb: mov r8, r10
    r8 = v4782;

    // 0x14008f5fe: xor r8, rdi
    r8 = t117;

    // 0x14008f601: imul r8, rdi
    r8 = t118;

    // 0x14008f605: mov rcx, r8
    rcx = v4861;

    // 0x14008f608: shr rcx, 0x3c
    rcx = t119;

    // 0x14008f60c: mov rdx, r8
    rdx = v4861;

    // 0x14008f60f: shr rdx, 0x20
    rdx = t120;

    // 0x14008f613: shr rdx, cl
    rdx = t121;

    // 0x14008f616: xor rdx, r8
    rdx = t122;

    // 0x14008f619: imul rdx, rdi
    rdx = t123;

    // 0x14008f61d: xor rsi, rdx
    rsi = t124;

    // 0x14008f62a: xor rdi, rsi
    rdi = t125;

    // 0x14008f637: mov r8, r10
    r8 = v4782;

    // 0x14008f63a: xor r8, rsi
    r8 = t126;

    // 0x14008f63d: imul r8, rsi
    r8 = t127;

    // 0x14008f641: mov rcx, r8
    rcx = v4928;

    // 0x14008f644: shr rcx, 0x3c
    rcx = t128;

    // 0x14008f648: mov r9, r8
    r9 = v4928;

    // 0x14008f64b: shr r9, 0x20
    r9 = t129;

    // 0x14008f64f: shr r9, cl
    r9 = t130;

    // 0x14008f652: xor r9, r8
    r9 = t131;

    // 0x14008f655: imul r9, rsi
    r9 = t132;

    // 0x14008f659: xor r9, rdx
    r9 = t133;

    // 0x14008f666: xor rcx, r9
    rcx = t134;

    // 0x14008f67a: add rsi, r11
    rsi = v4308;

    // 0x14008f687: sub r8, rsi
    r8 = t135;

    // 0x14008f68e: or rcx, rdi
    rcx = t136;

    // 0x14008f691: sete dil
    rdi = t137;

    // 0x14008f69f: mov rax, r10
    rax = v4782;

    // 0x14008f6a2: xor rax, r9
    rax = t138;

    // 0x14008f6a5: imul rax, r9
    rax = t139;

    // 0x14008f6a9: mov rcx, rax
    rcx = v5050;

    // 0x14008f6ac: shr rcx, 0x3c
    rcx = t140;

    // 0x14008f6b0: mov r15, rax
    r15 = v5050;

    // 0x14008f6b3: shr r15, 0x20
    r15 = t141;

    // 0x14008f6b7: shr r15, cl
    r15 = t142;

    // 0x14008f6ba: xor r15, rax
    r15 = t143;

    // 0x14008f6bd: imul r15, r9
    r15 = t144;

    // 0x14008f6c4: xor r15, rdx
    r15 = t145;

    // 0x14008f6e0: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3455;

    // 0x14008f6ec: sete dil
    rdi = t146;

    // 0x14008f6f0: mov r9, rdi
    r9 = v5138;

    // 0x14008f6fd: mov rdi, r10
    rdi = v4782;

    // 0x14008f700: xor rdi, rax
    rdi = t147;

    // 0x14008f703: imul rdi, rax
    rdi = t148;

    // 0x14008f707: mov rcx, rdi
    rcx = v5153;

    // 0x14008f70a: shr rcx, 0x3c
    rcx = t149;

    // 0x14008f70e: mov r15, rdi
    r15 = v5153;

    // 0x14008f711: shr r15, 0x20
    r15 = t150;

    // 0x14008f715: shr r15, cl
    r15 = t151;

    // 0x14008f71e: xor r15, rdi
    r15 = t152;

    // 0x14008f721: imul r15, rax
    r15 = t153;

    // 0x14008f725: xor r15, rdx
    r15 = t154;

    // 0x14008f728: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2805;

    // 0x14008f72c: add rsi, rcx
    rsi = t155;

    // 0x14008f739: mov rax, r12
    rax = v4034;

    // 0x14008f764: add rcx, r15
    rcx = t156;

    // 0x14008f767: sub r15, r11
    r15 = t157;

    // 0x14008f76a: sub r15, qword ptr [rbp - 0x60]
    r15 = v5285;

    // 0x14008f76e: sub r15, r14
    r15 = v5293;

    // 0x14008f771: sub r15, r8
    r15 = v5301;

    // 0x14008f77e: add r11, r15
    r11 = t158;

    // 0x14008f781: add rsi, r8
    rsi = v5211;

    // 0x14008f78e: add r10, rsi
    r10 = t159;

    // 0x14008f791: mov r12, r9
    r12 = v5184;

    // 0x14008f79c: add r10, r11
    r10 = v5337;

    // 0x14008f7ac: mov r14, rax
    r14 = v5221;

    // 0x14008f7af: mov r11, qword ptr [rbp - 0x48]
    r11 = v2818;

    // 0x14008f7b3: sub r11, rsi
    r11 = t160;

    // 0x14008f7c0: add rbx, r11
    rbx = t161;

    // 0x14008f7d0: mov r9, qword ptr [rbp - 0x78]
    r9 = v4040;

    // 0x14008f7d4: or r9, qword ptr [rbp - 8]
    r9 = t162;

    // 0x14008f7d8: mov r8, r12
    r8 = v5345;

    // 0x14008f7db: mov r11, qword ptr [rbp - 0x20]
    r11 = v4993;

    // 0x14008f7df: or r8, r11
    r8 = v5422;

    // 0x14008f7e6: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4526;

    // 0x14008f7ea: or r11, rsi
    r11 = v5435;

    // 0x14008f7ed: or r11, r13
    r11 = v3878;

    // 0x14008f7f0: or r11, r12
    r11 = v5444;

    // 0x14008f7f3: or r11, r9
    r11 = t163;

    // 0x14008f7f6: mov rax, qword ptr [rbp - 0x18]
    rax = v4682;

    // 0x14008f7fa: or r11, rax
    r11 = v5458;

    // 0x14008f7fd: imul rbx, r11
    rbx = t164;

    // 0x14008f801: add r15, rbx
    r15 = t165;

    // 0x14008f804: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2835;

    // 0x14008f814: or rax, rsi
    rax = v5435;

    // 0x14008f817: mov rsi, rax
    rsi = v5510;

    // 0x14008f81a: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3167;

    // 0x14008f821: mov rax, qword ptr [rbp - 0x98]
    rax = v3009;

    // 0x14008f828: add rbx, rax
    rbx = t166;

    // 0x14008f82b: mov r15, qword ptr [rbp - 0x88]
    r15 = v3165;

    // 0x14008f839: or r13, r9
    r13 = t167;

    // 0x14008f83c: imul r13, rbx
    r13 = t168;

    // 0x14008f840: sub rax, r13
    rax = t169;

    // 0x14008f843: sub rbx, r13
    rbx = t170;

    // 0x14008f846: add r13, qword ptr [rbp - 0x40]
    r13 = t171;

    // 0x14008f84e: sub rbx, rax
    rbx = v5568;

    // 0x14008f851: add r13, rax
    r13 = v5576;

    // 0x14008f858: add r13, rbx
    r13 = v5596;

    // 0x14008f870: mov rax, qword ptr [rbp - 0xa8]
    rax = v2944;

    // 0x14008f87a: mov r13, r15
    r13 = v5531;

    // 0x14008f88d: imul r15, r11
    r15 = t172;

    // 0x14008f8a1: add r11, r15
    r11 = t173;

    // 0x14008f8b9: mov rax, qword ptr [rbp - 0x28]
    rax = v5125;

    // 0x14008f8bd: sub r11, rax
    r11 = v5709;

    // 0x14008f8d1: add rbx, rax
    rbx = v5716;

    // 0x14008f8dc: sub rcx, rdx
    rcx = v5277;

    // 0x14008f8e9: add r11, rcx
    r11 = t174;

    // 0x14008f8f1: add rdx, qword ptr [rbp - 0x30]
    rdx = v5223;

    // 0x14008f902: add rcx, r11
    rcx = v5791;

    // 0x14008f917: add rax, qword ptr [rbp - 0x70]
    rax = t175;

    // 0x14008f91b: imul rax, qword ptr [rbp - 8]
    rax = t176;

    // 0x14008f920: add rdi, rax
    rdi = t177;

    // 0x14008f935: imul rax, r9
    rax = t178;

    // 0x14008f94a: imul rdx, r9
    rdx = t179;

    // 0x14008f958: add rcx, rdx
    rcx = t180;

    // 0x14008f95f: sub rdx, rcx
    rdx = v5867;

    // 0x14008f962: mov rdi, rdx
    rdi = v5885;

    // 0x14008f96f: add rdx, rdi
    rdx = t181;

    // 0x14008f976: add rax, qword ptr [rbp - 0x50]
    rax = t182;

    // 0x14008f97a: add rax, rcx
    rax = v5909;

    // 0x14008f97d: add rax, rdx
    rax = v5917;

    // 0x14008f98a: add rcx, rax
    rcx = t183;

    // 0x14008f98d: add rcx, r10
    rcx = t184;

    // 0x14008f997: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v5799;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v5832;

    // 0x14038d65a: mov rsp, r12
    rsp = v5486;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t185;
    zmm0 = t186;
    zmm0 = t187;
    zmm0 = t188;
    zmm0 = t189;
    zmm0 = t190;
    zmm0 = t191;
    zmm0 = t192;
    zmm0 = t193;
    zmm0 = t194;

    // 0x14038d691: mov r12, rsp
    r12 = v6771;

    // 0x141d24e47: mov rax, qword ptr [r12]
    rax = v5362;

    // 0x141d24e55: add rcx, rax
    rcx = t195;

    // 0x141d24e66: add rdx, rax
    rdx = t196;

    // 0x141d24e71: add rcx, qword ptr [r12 + 0xc0]
    rcx = t197;

    // 0x141d24e83: add rax, rcx
    rax = t198;

    // 0x14008ef0e: mov rbp, rsp
    rbp = v6863;

    // 0x14008ef18: mov rax, qword ptr [r12]
    rax = v6803;

    // 0x14008ef20: mov rax, qword ptr [r12 + 8]
    rax = v5478;

    // 0x14008ef29: mov r15, qword ptr [r12 + 0x88]
    r15 = v5608;

    // 0x14008ef39: mov r9, r12
    r9 = v6780;

    // 0x14008ef3c: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v6824;

    // 0x14008ef4e: xor rdi, r14
    rdi = t199;

    // 0x14008ef5e: setb r13b
    r13 = t200;

    // 0x14008ef72: seta r12b
    r12 = t201;

    // 0x14008ef7d: mov rbx, rax
    rbx = v6959;

    // 0x14008ef83: mov rsi, rbx
    rsi = v6963;

    // 0x14008ef86: sub rsi, rdi
    rsi = t202;

    // 0x14008ef93: add r8, rsi
    r8 = t203;

    // 0x14008ef9d: imul r8, r12
    r8 = t204;

    // 0x14008efa1: add rdi, r11
    rdi = t205;

    // 0x14008efa4: add rdi, r8
    rdi = t206;

    // 0x14008efae: mov rsi, qword ptr [r9 + 0xf0]
    rsi = v5688;

    // 0x14008efbc: mov rsi, qword ptr [r9 + 0x158]
    rsi = v2059;

    // 0x14008efc3: mov rcx, qword ptr [r9 + 0x170]
    rcx = v2049;

    // 0x14008eff1: xor rdi, r14
    rdi = t207;

    // 0x14008effe: sub rcx, rdi
    rcx = t208;

    // 0x14008f001: mov rdx, rcx
    rdx = v7089;

    // 0x14008f018: add rcx, rdi
    rcx = t209;

    // 0x14008f029: xor rdi, r14
    rdi = t210;

    // 0x14008f036: add r8, rdi
    r8 = t211;

    // 0x14008f043: xor rdi, r14
    rdi = t212;

    // 0x14008f046: mov rcx, r14
    rcx = v6917;

    // 0x14008f04c: sub rax, rdi
    rax = t213;

    // 0x14008f059: add r9, rax
    r9 = t214;

    // 0x14008f05c: imul r9, r12
    r9 = t215;

    // 0x14008f060: add rdi, r10
    rdi = t216;

    // 0x14008f063: mov rax, r10
    rax = v6991;

    // 0x14008f066: add rdi, r9
    rdi = t217;

    // 0x14008f06d: lea r10, [rdx + rbx]
    r10 = t218;

    // 0x14008f071: imul r10, r12
    r10 = t219;

    // 0x14008f075: mov rdx, r12
    rdx = v6957;

    // 0x14008f082: xor rdi, r14
    rdi = t220;

    // 0x14008f085: mov r12, r11
    r12 = v6913;

    // 0x14008f088: sub r15, r11
    r15 = t221;

    // 0x14008f09c: sub r11, rdi
    r11 = t222;

    // 0x14008f09f: lea r14, [r11 + r15]
    r14 = t223;

    // 0x14008f0a3: imul r14, rdx
    r14 = t224;

    // 0x14008f0a7: mov r9, rdx
    r9 = v7234;

    // 0x14008f0b9: seta dl
    rdx = t225;

    // 0x14008f0bc: add r11, rbx
    r11 = t226;

    // 0x14008f0bf: sub r11, r14
    r11 = t227;

    // 0x14008f0c2: add rdi, r12
    rdi = t228;

    // 0x14008f0cc: add rdi, r14
    rdi = t229;

    // 0x14008f0cf: imul r11, rdx
    r11 = t230;

    // 0x14008f0d7: add rdi, r11
    rdi = t231;

    // 0x14008f0e8: xor r11, rcx
    r11 = t232;

    // 0x14008f0f5: xor r14, rcx
    r14 = t233;

    // 0x14008f100: sub r14, rax
    r14 = t234;

    // 0x14008f103: sub r14, r11
    r14 = t235;

    // 0x14008f110: add r15, r14
    r15 = t236;

    // 0x14008f113: add r11, rax
    r11 = t237;

    // 0x14008f120: add rax, r11
    rax = t238;

    // 0x14008f123: imul r15, r9
    r15 = t239;

    // 0x14008f127: add rax, r15
    rax = t240;

    // 0x14008f138: xor rax, rcx
    rax = t241;

    // 0x14008f13b: sub rbx, rax
    rbx = t242;

    // 0x14008f148: add r11, rbx
    r11 = t243;

    // 0x14008f14b: or r13b, dl
    r13 = t244;

    // 0x14008f14e: movzx ecx, r13b
    rcx = t245;

    // 0x14008f152: imul rcx, r11
    rcx = t246;

    // 0x14008f156: add rax, r12
    rax = t247;

    // 0x14008f159: add rax, rcx
    rax = t248;

    // 0x14008f16a: mov r12, qword ptr [rbp - 0x48]
    r12 = v6898;

    // 0x14008f16e: mov r14, r12
    r14 = v7558;

    // 0x14008f171: xor r14, rbx
    r14 = t249;

    // 0x14008f174: imul r14, rbx
    r14 = t250;

    // 0x14008f178: mov rcx, r14
    rcx = v7569;

    // 0x14008f17b: shr rcx, 0x3c
    rcx = t251;

    // 0x14008f17f: mov r11, r14
    r11 = v7569;

    // 0x14008f182: shr r11, 0x20
    r11 = t252;

    // 0x14008f186: shr r11, cl
    r11 = t253;

    // 0x14008f193: mov rax, r12
    rax = v7558;

    // 0x14008f196: xor rax, r15
    rax = t254;

    // 0x14008f199: imul rax, r15
    rax = t255;

    // 0x14008f19d: mov rcx, rax
    rcx = v7609;

    // 0x14008f1a0: shr rcx, 0x3c
    rcx = t256;

    // 0x14008f1a4: mov r13, rax
    r13 = v7609;

    // 0x14008f1a7: shr r13, 0x20
    r13 = t257;

    // 0x14008f1ab: shr r13, cl
    r13 = t258;

    // 0x14008f1ae: xor r11, r14
    r11 = t259;

    // 0x14008f1b1: imul r11, rbx
    r11 = t260;

    // 0x14008f1b5: xor r13, rax
    r13 = t261;

    // 0x14008f1b8: imul r13, r15
    r13 = t262;

    // 0x14008f1bc: xor r13, r11
    r13 = t263;

    // 0x14008f1c9: add rbx, r13
    rbx = t264;

    // 0x14008f1d6: mov r14, r12
    r14 = v7558;

    // 0x14008f1d9: xor r14, rax
    r14 = t265;

    // 0x14008f1dc: imul r14, rax
    r14 = t266;

    // 0x14008f1e0: mov rcx, r14
    rcx = v7688;

    // 0x14008f1e3: shr rcx, 0x3c
    rcx = t267;

    // 0x14008f1e7: mov r15, r14
    r15 = v7688;

    // 0x14008f1ea: shr r15, 0x20
    r15 = t268;

    // 0x14008f1ee: shr r15, cl
    r15 = t269;

    // 0x14008f1f1: xor r15, r14
    r15 = t270;

    // 0x14008f1f4: imul r15, rax
    r15 = t271;

    // 0x14008f1f8: xor r15, r11
    r15 = t272;

    // 0x14008f205: xor rax, r15
    rax = t273;

    // 0x14008f212: mov r15, r12
    r15 = v7558;

    // 0x14008f215: xor r15, r14
    r15 = t274;

    // 0x14008f218: imul r15, r14
    r15 = t275;

    // 0x14008f21c: mov rcx, r15
    rcx = v7755;

    // 0x14008f21f: shr rcx, 0x3c
    rcx = t276;

    // 0x14008f223: mov r13, r15
    r13 = v7755;

    // 0x14008f226: shr r13, 0x20
    r13 = t277;

    // 0x14008f22a: shr r13, cl
    r13 = t278;

    // 0x14008f22d: xor r13, r15
    r13 = t279;

    // 0x14008f230: imul r13, r14
    r13 = t280;

    // 0x14008f234: xor r13, r11
    r13 = t281;

    // 0x14008f241: xor rcx, r13
    rcx = t282;

    // 0x14008f247: or rcx, rax
    rcx = t283;

    // 0x14008f24a: sete r14b
    r14 = t284;

    // 0x14008f258: mov r13, r12
    r13 = v7558;

    // 0x14008f25b: xor r13, rax
    r13 = t285;

    // 0x14008f25e: imul r13, rax
    r13 = t286;

    // 0x14008f262: mov rcx, r13
    rcx = v7838;

    // 0x14008f265: shr rcx, 0x3c
    rcx = t287;

    // 0x14008f269: mov r15, r13
    r15 = v7838;

    // 0x14008f26c: shr r15, 0x20
    r15 = t288;

    // 0x14008f270: shr r15, cl
    r15 = t289;

    // 0x14008f273: xor r15, r13
    r15 = t290;

    // 0x14008f276: imul r15, rax
    r15 = t291;

    // 0x14008f27a: xor r15, r11
    r15 = t292;

    // 0x14008f28d: sete r13b
    r13 = t293;

    // 0x14008f29b: mov rdi, rsi
    rdi = v7037;

    // 0x14008f29e: mov r15, rsi
    r15 = v7037;

    // 0x14008f2a1: xor r15, rax
    r15 = t294;

    // 0x14008f2a4: imul r15, rax
    r15 = t295;

    // 0x14008f2a8: mov rcx, r15
    rcx = v7917;

    // 0x14008f2ab: shr rcx, 0x3c
    rcx = t296;

    // 0x14008f2af: mov r11, r15
    r11 = v7917;

    // 0x14008f2b2: shr r11, 0x20
    r11 = t297;

    // 0x14008f2b6: shr r11, cl
    r11 = t298;

    // 0x14008f2b9: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7120;

    // 0x14008f2c1: and r13d, r14d
    r13 = t299;

    // 0x14008f2c4: xor r11, r15
    r11 = t300;

    // 0x14008f2c7: imul r11, rax
    r11 = t301;

    // 0x14008f2d5: mov r10, rdi
    r10 = v7906;

    // 0x14008f2d8: xor r10, rax
    r10 = t302;

    // 0x14008f2db: imul r10, rax
    r10 = t303;

    // 0x14008f2df: mov rcx, r10
    rcx = v7989;

    // 0x14008f2e2: shr rcx, 0x3c
    rcx = t304;

    // 0x14008f2e6: mov r8, r10
    r8 = v7989;

    // 0x14008f2e9: shr r8, 0x20
    r8 = t305;

    // 0x14008f2ed: shr r8, cl
    r8 = t306;

    // 0x14008f2f0: xor r8, r10
    r8 = t307;

    // 0x14008f2f3: imul r8, rax
    r8 = t308;

    // 0x14008f2f7: xor r11, r8
    r11 = t309;

    // 0x14008f304: mov r10, rdi
    r10 = v7906;

    // 0x14008f307: xor r10, rax
    r10 = t310;

    // 0x14008f30a: imul r10, rax
    r10 = t311;

    // 0x14008f30e: mov rcx, r10
    rcx = v8047;

    // 0x14008f311: shr rcx, 0x3c
    rcx = t312;

    // 0x14008f315: mov r14, r10
    r14 = v8047;

    // 0x14008f318: shr r14, 0x20
    r14 = t313;

    // 0x14008f31c: shr r14, cl
    r14 = t314;

    // 0x14008f329: xor rcx, r11
    rcx = t315;

    // 0x14008f32c: xor r14, r10
    r14 = t316;

    // 0x14008f32f: imul r14, rax
    r14 = t317;

    // 0x14008f333: xor r14, r8
    r14 = t318;

    // 0x14008f340: xor rax, r14
    rax = t319;

    // 0x14008f343: imul rbx, r13
    rbx = t320;

    // 0x14008f347: mov r12, qword ptr [rbp - 0x58]
    r12 = v7167;

    // 0x14008f34b: mov r11d, r12d
    r11 = t321;

    // 0x14008f34e: mov rdx, r9
    rdx = v7282;

    // 0x14008f351: and r11d, edx
    r11 = t322;

    // 0x14008f362: sub r10, rbx
    r10 = t323;

    // 0x14008f365: imul r10, r11
    r10 = t324;

    // 0x14008f369: or rax, rcx
    rax = t325;

    // 0x14008f36c: sete al
    rax = t326;

    // 0x14008f379: mov r14, rdi
    r14 = v7906;

    // 0x14008f37c: xor r14, r11
    r14 = t327;

    // 0x14008f37f: imul r14, r11
    r14 = t328;

    // 0x14008f383: mov rcx, r14
    rcx = v8176;

    // 0x14008f386: shr rcx, 0x3c
    rcx = t329;

    // 0x14008f38a: mov r15, r14
    r15 = v8176;

    // 0x14008f38d: shr r15, 0x20
    r15 = t330;

    // 0x14008f391: shr r15, cl
    r15 = t331;

    // 0x14008f39e: mov r9, qword ptr [rbp - 8]
    r9 = v7209;

    // 0x14008f3a6: xor r15, r14
    r15 = t332;

    // 0x14008f3a9: imul r15, r11
    r15 = t333;

    // 0x14008f3ad: mov r11, rdx
    r11 = v8121;

    // 0x14008f3b0: and r11b, al
    r11 = t334;

    // 0x14008f3b3: xor r15, r8
    r15 = t335;

    // 0x14008f3c5: sete cl
    rcx = t336;

    // 0x14008f3c8: mov rdx, rcx
    rdx = v8264;

    // 0x14008f3d5: mov rsi, rdi
    rsi = v7906;

    // 0x14008f3d8: xor rsi, rax
    rsi = t337;

    // 0x14008f3db: imul rsi, rax
    rsi = t338;

    // 0x14008f3df: mov rcx, rsi
    rcx = v8279;

    // 0x14008f3e2: shr rcx, 0x3c
    rcx = t339;

    // 0x14008f3e6: mov rdi, rsi
    rdi = v8279;

    // 0x14008f3e9: shr rdi, 0x20
    rdi = t340;

    // 0x14008f3ed: shr rdi, cl
    rdi = t341;

    // 0x14008f3f0: movzx ecx, r11b
    rcx = t342;

    // 0x14008f3f4: and edx, ecx
    rdx = t343;

    // 0x14008f3fa: xor rdi, rsi
    rdi = t344;

    // 0x14008f3fd: imul rdi, rax
    rdi = t345;

    // 0x14008f401: xor rdi, r8
    rdi = t346;

    // 0x14008f408: add r10, rbx
    r10 = t347;

    // 0x14008f40b: mov rax, rdi
    rax = v8342;

    // 0x14008f40e: sub rax, r10
    rax = t348;

    // 0x14008f41b: add r11, rax
    r11 = t349;

    // 0x14008f41e: imul r11, rdx
    r11 = t350;

    // 0x14008f422: add r11, r10
    r11 = t351;

    // 0x14008f42f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7052;

    // 0x14008f433: mov r8, rdx
    r8 = v8402;

    // 0x14008f436: xor r8, rdi
    r8 = v8400;

    // 0x14008f43d: mov rcx, r8
    rcx = v8413;

    // 0x14008f444: mov rsi, r8
    rsi = v8413;

    // 0x14008f458: mov r10, rdx
    r10 = v8402;

    // 0x14008f45b: mov r14, rdx
    r14 = v8402;

    // 0x14008f45e: xor r10, rax
    r10 = v8442;

    // 0x14008f465: mov rcx, r10
    rcx = v8455;

    // 0x14008f46c: mov rdx, r10
    rdx = v8455;

    // 0x14008f49e: mov rsi, r14
    rsi = v8446;

    // 0x14008f4a1: xor rsi, rax
    rsi = v8522;

    // 0x14008f4a8: mov rcx, rsi
    rcx = v8533;

    // 0x14008f4af: mov r8, rsi
    r8 = v8533;

    // 0x14008f4d0: mov ecx, r12d
    rcx = t352;

    // 0x14008f4d3: mov r8, qword ptr [rbp - 0x18]
    r8 = v7301;

    // 0x14008f4d7: and cl, r8b
    rcx = t353;

    // 0x14008f4e4: sub rsi, r11
    rsi = t354;

    // 0x14008f4e7: movzx ecx, cl
    rcx = t355;

    // 0x14008f4ee: imul rsi, rcx
    rsi = t356;

    // 0x14008f4f2: mov r10, rsi
    r10 = v8626;

    // 0x14008f4f8: sete bl
    rbx = t357;

    // 0x14008f505: mov rsi, r14
    rsi = v8446;

    // 0x14008f508: xor rsi, rax
    rsi = v8641;

    // 0x14008f50f: mov rcx, rsi
    rcx = v8652;

    // 0x14008f516: mov rdi, rsi
    rdi = v8652;

    // 0x14008f520: and bl, r8b
    rbx = t357;

    // 0x14008f53f: mov r8, rcx
    r8 = v8723;

    // 0x14008f54c: mov rsi, r14
    rsi = v8446;

    // 0x14008f54f: xor rsi, rax
    rsi = v8727;

    // 0x14008f556: mov rcx, rsi
    rcx = v8738;

    // 0x14008f55d: mov rdi, rsi
    rdi = v8738;

    // 0x14008f57b: sub rdi, r11
    rdi = t358;

    // 0x14008f57e: sub rdi, r10
    rdi = t359;

    // 0x14008f581: mov r15, r10
    r15 = v8630;

    // 0x14008f592: add r14, rdi
    r14 = t360;

    // 0x14008f5a8: seta bl
    rbx = t361;

    // 0x14008f5b5: mov r10, qword ptr [rbp - 0x30]
    r10 = v7039;

    // 0x14008f5b9: mov rdi, r10
    rdi = v8869;

    // 0x14008f5bc: xor rdi, rax
    rdi = t362;

    // 0x14008f5bf: imul rdi, rax
    rdi = t363;

    // 0x14008f5c3: mov rcx, rdi
    rcx = v8880;

    // 0x14008f5c6: shr rcx, 0x3c
    rcx = t364;

    // 0x14008f5ca: mov rsi, rdi
    rsi = v8880;

    // 0x14008f5cd: shr rsi, 0x20
    rsi = t365;

    // 0x14008f5d1: shr rsi, cl
    rsi = t366;

    // 0x14008f5de: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7468;

    // 0x14008f5e2: mov r8, qword ptr [rbp - 0x10]
    r8 = v7361;

    // 0x14008f5ea: xor rsi, rdi
    rsi = t367;

    // 0x14008f5ed: imul rsi, rax
    rsi = t368;

    // 0x14008f5fb: mov r8, r10
    r8 = v8869;

    // 0x14008f5fe: xor r8, rdi
    r8 = t369;

    // 0x14008f601: imul r8, rdi
    r8 = t370;

    // 0x14008f605: mov rcx, r8
    rcx = v8948;

    // 0x14008f608: shr rcx, 0x3c
    rcx = t371;

    // 0x14008f60c: mov rdx, r8
    rdx = v8948;

    // 0x14008f60f: shr rdx, 0x20
    rdx = t372;

    // 0x14008f613: shr rdx, cl
    rdx = t373;

    // 0x14008f616: xor rdx, r8
    rdx = t374;

    // 0x14008f619: imul rdx, rdi
    rdx = t375;

    // 0x14008f61d: xor rsi, rdx
    rsi = t376;

    // 0x14008f62a: xor rdi, rsi
    rdi = t377;

    // 0x14008f637: mov r8, r10
    r8 = v8869;

    // 0x14008f63a: xor r8, rsi
    r8 = t378;

    // 0x14008f63d: imul r8, rsi
    r8 = t379;

    // 0x14008f641: mov rcx, r8
    rcx = v9015;

    // 0x14008f644: shr rcx, 0x3c
    rcx = t380;

    // 0x14008f648: mov r9, r8
    r9 = v9015;

    // 0x14008f64b: shr r9, 0x20
    r9 = t381;

    // 0x14008f64f: shr r9, cl
    r9 = t382;

    // 0x14008f652: xor r9, r8
    r9 = t383;

    // 0x14008f655: imul r9, rsi
    r9 = t384;

    // 0x14008f659: xor r9, rdx
    r9 = t385;

    // 0x14008f666: xor rcx, r9
    rcx = t386;

    // 0x14008f669: mov esi, r12d
    rsi = t387;

    // 0x14008f66c: and esi, ebx
    rsi = t388;

    // 0x14008f66e: movzx eax, sil
    rax = t389;

    // 0x14008f676: lea rsi, [r15 + r14]
    rsi = v8821;

    // 0x14008f67a: add rsi, r11
    rsi = t390;

    // 0x14008f687: sub r8, rsi
    r8 = t391;

    // 0x14008f68a: imul r8, rax
    r8 = t392;

    // 0x14008f68e: or rcx, rdi
    rcx = t393;

    // 0x14008f691: sete dil
    rdi = t394;

    // 0x14008f69f: mov rax, r10
    rax = v8869;

    // 0x14008f6a2: xor rax, r9
    rax = t395;

    // 0x14008f6a5: imul rax, r9
    rax = t396;

    // 0x14008f6a9: mov rcx, rax
    rcx = v9141;

    // 0x14008f6ac: shr rcx, 0x3c
    rcx = t397;

    // 0x14008f6b0: mov r15, rax
    r15 = v9141;

    // 0x14008f6b3: shr r15, 0x20
    r15 = t398;

    // 0x14008f6b7: shr r15, cl
    r15 = t399;

    // 0x14008f6ba: xor r15, rax
    r15 = t400;

    // 0x14008f6bd: imul r15, r9
    r15 = t401;

    // 0x14008f6c1: and bl, dil
    rbx = t402;

    // 0x14008f6c4: xor r15, rdx
    r15 = t403;

    // 0x14008f6e0: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7537;

    // 0x14008f6e4: mov rax, qword ptr [rax + rcx]
    rax = v8911;

    // 0x14008f6ec: sete dil
    rdi = t404;

    // 0x14008f6f0: mov r9, rdi
    r9 = v9229;

    // 0x14008f6fd: mov rdi, r10
    rdi = v8869;

    // 0x14008f700: xor rdi, rax
    rdi = t405;

    // 0x14008f703: imul rdi, rax
    rdi = t406;

    // 0x14008f707: mov rcx, rdi
    rcx = v9244;

    // 0x14008f70a: shr rcx, 0x3c
    rcx = t407;

    // 0x14008f70e: mov r15, rdi
    r15 = v9244;

    // 0x14008f711: shr r15, 0x20
    r15 = t408;

    // 0x14008f715: shr r15, cl
    r15 = t409;

    // 0x14008f718: movzx ecx, bl
    rcx = t410;

    // 0x14008f71b: and r9d, ecx
    r9 = t411;

    // 0x14008f71e: xor r15, rdi
    r15 = t412;

    // 0x14008f721: imul r15, rax
    r15 = t413;

    // 0x14008f725: xor r15, rdx
    r15 = t414;

    // 0x14008f728: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6885;

    // 0x14008f72c: add rsi, rcx
    rsi = t415;

    // 0x14008f739: mov rax, r12
    rax = v8116;

    // 0x14008f73c: xor rdx, r12
    rdx = t416;

    // 0x14008f743: add rcx, qword ptr [rbp - 0x50]
    rcx = t417;

    // 0x14008f751: add rdi, rcx
    rdi = t418;

    // 0x14008f754: sub rcx, rdx
    rcx = t419;

    // 0x14008f761: add rdx, rcx
    rdx = t420;

    // 0x14008f764: add rcx, r15
    rcx = t421;

    // 0x14008f767: sub r15, r11
    r15 = t422;

    // 0x14008f76a: sub r15, qword ptr [rbp - 0x60]
    r15 = t423;

    // 0x14008f76e: sub r15, r14
    r15 = v9387;

    // 0x14008f771: sub r15, r8
    r15 = t424;

    // 0x14008f77e: add r11, r15
    r11 = t425;

    // 0x14008f781: add rsi, r8
    rsi = t426;

    // 0x14008f78e: add r10, rsi
    r10 = t427;

    // 0x14008f791: mov r12, r9
    r12 = v9278;

    // 0x14008f798: imul r11, r9
    r11 = t428;

    // 0x14008f79c: add r10, r11
    r10 = t429;

    // 0x14008f7a9: xor rsi, rax
    rsi = t430;

    // 0x14008f7ac: mov r14, rax
    r14 = v9315;

    // 0x14008f7af: mov r11, qword ptr [rbp - 0x48]
    r11 = v6898;

    // 0x14008f7b3: sub r11, rsi
    r11 = t431;

    // 0x14008f7c0: add rbx, r11
    rbx = t432;

    // 0x14008f7cd: add r15, rsi
    r15 = t433;

    // 0x14008f7d0: mov r9, qword ptr [rbp - 0x78]
    r9 = v8124;

    // 0x14008f7d4: or r9, qword ptr [rbp - 8]
    r9 = t434;

    // 0x14008f7d8: mov r8, r12
    r8 = v9439;

    // 0x14008f7db: mov r11, qword ptr [rbp - 0x20]
    r11 = v9084;

    // 0x14008f7df: or r8, r11
    r8 = t435;

    // 0x14008f7e2: imul rdx, r11
    rdx = t436;

    // 0x14008f7e6: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8613;

    // 0x14008f7ea: or r11, rsi
    r11 = t437;

    // 0x14008f7ed: or r11, r13
    r11 = t438;

    // 0x14008f7f0: or r11, r12
    r11 = t439;

    // 0x14008f7f3: or r11, r9
    r11 = t440;

    // 0x14008f7f6: mov rax, qword ptr [rbp - 0x18]
    rax = v8769;

    // 0x14008f7fa: or r11, rax
    r11 = v9552;

    // 0x14008f7fd: imul rbx, r11
    rbx = t441;

    // 0x14008f801: add r15, rbx
    r15 = t442;

    // 0x14008f804: mov r12, qword ptr [rbp - 0xa0]
    r12 = v6915;

    // 0x14008f814: or rax, rsi
    rax = v9529;

    // 0x14008f817: mov rsi, rax
    rsi = v9604;

    // 0x14008f81a: mov rbx, qword ptr [rbp - 0x90]
    rbx = v7247;

    // 0x14008f821: mov rax, qword ptr [rbp - 0x98]
    rax = v7089;

    // 0x14008f828: add rbx, rax
    rbx = t443;

    // 0x14008f82b: mov r15, qword ptr [rbp - 0x88]
    r15 = v7245;

    // 0x14008f832: sub rax, r15
    rax = t444;

    // 0x14008f835: add rax, qword ptr [rbp - 0x38]
    rax = v9627;

    // 0x14008f839: or r13, r9
    r13 = t445;

    // 0x14008f83c: imul r13, rbx
    r13 = t446;

    // 0x14008f840: sub rax, r13
    rax = t447;

    // 0x14008f843: sub rbx, r13
    rbx = t448;

    // 0x14008f846: add r13, qword ptr [rbp - 0x40]
    r13 = t449;

    // 0x14008f84a: imul rax, rsi
    rax = t450;

    // 0x14008f84e: sub rbx, rax
    rbx = t451;

    // 0x14008f851: add r13, rax
    r13 = t452;

    // 0x14008f854: imul rbx, r8
    rbx = t453;

    // 0x14008f858: add r13, rbx
    r13 = t454;

    // 0x14008f86d: xor rbx, r14
    rbx = t455;

    // 0x14008f870: mov rax, qword ptr [rbp - 0xa8]
    rax = v7024;

    // 0x14008f877: sub rax, r15
    rax = t456;

    // 0x14008f87a: mov r13, r15
    r13 = v9625;

    // 0x14008f87d: sub rax, rbx
    rax = t457;

    // 0x14008f88a: add r15, rax
    r15 = t458;

    // 0x14008f88d: imul r15, r11
    r15 = t459;

    // 0x14008f891: add rbx, r13
    rbx = t460;

    // 0x14008f89e: add r11, rbx
    r11 = t461;

    // 0x14008f8a1: add r11, r15
    r11 = t462;

    // 0x14008f8b6: xor r11, r14
    r11 = t463;

    // 0x14008f8b9: mov rax, qword ptr [rbp - 0x28]
    rax = v9216;

    // 0x14008f8bd: sub r11, rax
    r11 = t464;

    // 0x14008f8ca: add rbx, r11
    rbx = t465;

    // 0x14008f8cd: imul rbx, r8
    rbx = t466;

    // 0x14008f8d1: add rbx, rax
    rbx = t467;

    // 0x14008f8dc: sub rcx, rdx
    rcx = t468;

    // 0x14008f8e9: add r11, rcx
    r11 = t469;

    // 0x14008f8ec: imul r11, qword ptr [rbp - 0x10]
    r11 = t470;

    // 0x14008f8f1: add rdx, qword ptr [rbp - 0x30]
    rdx = t471;

    // 0x14008f8ff: add rcx, rdx
    rcx = t472;

    // 0x14008f902: add rcx, r11
    rcx = t473;

    // 0x14008f917: add rax, qword ptr [rbp - 0x70]
    rax = t474;

    // 0x14008f91b: imul rax, qword ptr [rbp - 8]
    rax = t475;

    // 0x14008f920: add rdi, rax
    rdi = t476;

    // 0x14008f935: imul rax, r9
    rax = t477;

    // 0x14008f94a: imul rdx, r9
    rdx = t478;

    // 0x14008f958: add rcx, rdx
    rcx = t479;

    // 0x14008f95b: imul rcx, rsi
    rcx = t480;

    // 0x14008f95f: sub rdx, rcx
    rdx = t481;

    // 0x14008f962: mov rdi, rdx
    rdi = v9979;

    // 0x14008f96f: add rdx, rdi
    rdx = t482;

    // 0x14008f972: imul rdx, r8
    rdx = t483;

    // 0x14008f976: add rax, qword ptr [rbp - 0x50]
    rax = t484;

    // 0x14008f97a: add rax, rcx
    rax = t485;

    // 0x14008f97d: add rax, rdx
    rax = t486;

    // 0x14008f98a: add rcx, rax
    rcx = t487;

    // 0x14008f98d: add rcx, r10
    rcx = t488;

    // 0x14008f997: pop rbp
    rbp = v5959;

    // 0x1403e9b06: mov rsp, r12
    rsp = v9580;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9572;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v9702;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9782;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e9b16: ret
    rsp = 0x7fff001ff060;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t489;
    *(uint8_t*)0x7fff001fee4e = t490;
    *(uint8_t*)0x7fff001fee4d = t491;
    *(uint8_t*)0x7fff001fee4c = t492;
    *(uint8_t*)0x7fff001fee4b = t493;
    *(uint8_t*)0x7fff001fee4a = t494;
    *(uint8_t*)0x7fff001fee49 = t495;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t496;
    *(uint8_t*)0x7fff001fee76 = t497;
    *(uint8_t*)0x7fff001fee75 = t498;
    *(uint8_t*)0x7fff001fee74 = t499;
    *(uint8_t*)0x7fff001fee73 = t500;
    *(uint8_t*)0x7fff001fee72 = t501;
    *(uint8_t*)0x7fff001fee71 = t502;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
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
    *(uint8_t*)0x7fff001fee97 = t503;
    *(uint8_t*)0x7fff001fee96 = t504;
    *(uint8_t*)0x7fff001fee95 = t505;
    *(uint8_t*)0x7fff001fee94 = t506;
    *(uint8_t*)0x7fff001fee93 = t507;
    *(uint8_t*)0x7fff001fee92 = t508;
    *(uint8_t*)0x7fff001fee91 = t509;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t510;
    *(uint8_t*)0x7fff001feece = t511;
    *(uint8_t*)0x7fff001feecd = t512;
    *(uint8_t*)0x7fff001feecc = t513;
    *(uint8_t*)0x7fff001feecb = t514;
    *(uint8_t*)0x7fff001feeca = t515;
    *(uint8_t*)0x7fff001feec9 = t516;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t517;
    *(uint8_t*)0x7fff001fee26 = t518;
    *(uint8_t*)0x7fff001fee25 = t519;
    *(uint8_t*)0x7fff001fee24 = t520;
    *(uint8_t*)0x7fff001fee23 = t521;
    *(uint8_t*)0x7fff001fee22 = t522;
    *(uint8_t*)0x7fff001fee21 = t523;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t524;
    *(uint8_t*)0x7fff001fef2e = t525;
    *(uint8_t*)0x7fff001fef2d = t526;
    *(uint8_t*)0x7fff001fef2c = t527;
    *(uint8_t*)0x7fff001fef2b = t528;
    *(uint8_t*)0x7fff001fef2a = t529;
    *(uint8_t*)0x7fff001fef29 = t530;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t531;
    *(uint8_t*)0x7fff001fef3e = t532;
    *(uint8_t*)0x7fff001fef3d = t533;
    *(uint8_t*)0x7fff001fef3c = t534;
    *(uint8_t*)0x7fff001fef3b = t535;
    *(uint8_t*)0x7fff001fef3a = t536;
    *(uint8_t*)0x7fff001fef39 = t537;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t538;
    *(uint8_t*)0x7fff001fef46 = t539;
    *(uint8_t*)0x7fff001fef45 = t540;
    *(uint8_t*)0x7fff001fef44 = t541;
    *(uint8_t*)0x7fff001fef43 = t542;
    *(uint8_t*)0x7fff001fef42 = t543;
    *(uint8_t*)0x7fff001fef41 = t544;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t545;
    *(uint8_t*)0x7fff001fef66 = t546;
    *(uint8_t*)0x7fff001fef65 = t547;
    *(uint8_t*)0x7fff001fef64 = t548;
    *(uint8_t*)0x7fff001fef63 = t549;
    *(uint8_t*)0x7fff001fef62 = t550;
    *(uint8_t*)0x7fff001fef61 = t551;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t552;
    *(uint8_t*)0x7fff001fef96 = t553;
    *(uint8_t*)0x7fff001fef95 = t554;
    *(uint8_t*)0x7fff001fef94 = t555;
    *(uint8_t*)0x7fff001fef93 = t556;
    *(uint8_t*)0x7fff001fef92 = t557;
    *(uint8_t*)0x7fff001fef91 = t558;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t559;
    *(uint8_t*)0x7fff001fef9e = t560;
    *(uint8_t*)0x7fff001fef9d = t561;
    *(uint8_t*)0x7fff001fef9c = t562;
    *(uint8_t*)0x7fff001fef9b = t563;
    *(uint8_t*)0x7fff001fef9a = t564;
    *(uint8_t*)0x7fff001fef99 = t565;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t566;
    *(uint8_t*)0x7fff001fefb6 = t567;
    *(uint8_t*)0x7fff001fefb5 = t568;
    *(uint8_t*)0x7fff001fefb4 = t569;
    *(uint8_t*)0x7fff001fefb3 = t570;
    *(uint8_t*)0x7fff001fefb2 = t571;
    *(uint8_t*)0x7fff001fefb1 = t572;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403c2b31: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14007764e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14007765c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140077671: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14008ef0d: push rbp
    *(uint8_t*)0x7fff001fee37 = t545;
    *(uint8_t*)0x7fff001fee36 = t546;
    *(uint8_t*)0x7fff001fee35 = t547;
    *(uint8_t*)0x7fff001fee34 = t548;
    *(uint8_t*)0x7fff001fee33 = t549;
    *(uint8_t*)0x7fff001fee32 = t550;
    *(uint8_t*)0x7fff001fee31 = t551;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14008ef1c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xc;
    *(uint8_t*)0x7fff001fedb6 = 0xdb;
    *(uint8_t*)0x7fff001fedb5 = 0x61;
    *(uint8_t*)0x7fff001fedb4 = 0x64;
    *(uint8_t*)0x7fff001fedb3 = 0x9b;
    *(uint8_t*)0x7fff001fedb2 = 0x2;
    *(uint8_t*)0x7fff001fedb1 = 0xe;
    *(uint64_t*)0x7fff001fedb0 = v2805;

    // 0x14008ef25: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t573;
    *(uint8_t*)0x7fff001fedee = t574;
    *(uint8_t*)0x7fff001feded = t575;
    *(uint8_t*)0x7fff001fedec = t576;
    *(uint8_t*)0x7fff001fedeb = t577;
    *(uint8_t*)0x7fff001fedea = t578;
    *(uint8_t*)0x7fff001fede9 = t579;
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x14008ef5b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x35da1e580d043eb;

    // 0x14008ef6f: cmp r14, rax
    *(bytes<0>*)<sym> = 0x35da1e580d043ec;

    // 0x14008efa7: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2835;

    // 0x14008efb5: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2944;

    // 0x14008efca: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t580;
    *(uint8_t*)0x7fff001fee06 = t581;
    *(uint8_t*)0x7fff001fee05 = t582;
    *(uint8_t*)0x7fff001fee04 = t583;
    *(uint8_t*)0x7fff001fee03 = t584;
    *(uint8_t*)0x7fff001fee02 = t585;
    *(uint8_t*)0x7fff001fee01 = t586;
    *(uint64_t*)0x7fff001fee00 = v2959;

    // 0x14008efd5: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2972;

    // 0x14008efe3: mov qword ptr [r8 + rdi], r15
    *(uint8_t*)0x7fff001fed87 = t587;
    *(uint8_t*)0x7fff001fed86 = t588;
    *(uint8_t*)0x7fff001fed85 = t589;
    *(uint8_t*)0x7fff001fed84 = t590;
    *(uint8_t*)0x7fff001fed83 = t591;
    *(uint8_t*)0x7fff001fed82 = t592;
    *(uint8_t*)0x7fff001fed81 = t593;
    *(uint64_t*)0x7fff001fed80 = v2831;

    // 0x14008f004: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xc7;
    *(uint8_t*)0x7fff001fed9e = 0x6d;
    *(uint8_t*)0x7fff001fed9d = 0xe;
    *(uint8_t*)0x7fff001fed9c = 0xba;
    *(uint8_t*)0x7fff001fed9b = 0xc;
    *(uint8_t*)0x7fff001fed9a = 0xe6;
    *(uint8_t*)0x7fff001fed99 = 0x2a;
    *(uint64_t*)0x7fff001fed98 = v3009;

    // 0x14008f01b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3040;

    // 0x14008f069: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v3129;

    // 0x14008f08b: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t594;
    *(uint8_t*)0x7fff001feda6 = t595;
    *(uint8_t*)0x7fff001feda5 = t596;
    *(uint8_t*)0x7fff001feda4 = t597;
    *(uint8_t*)0x7fff001feda3 = t598;
    *(uint8_t*)0x7fff001feda2 = t599;
    *(uint8_t*)0x7fff001feda1 = t600;
    *(uint64_t*)0x7fff001feda0 = v3167;

    // 0x14008f0b6: cmp rcx, r15
    *(bytes<0>*)<sym> = 0xfc384b112572e376;

    // 0x14008f0c5: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v3165;

    // 0x14008f0d3: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3221;

    // 0x14008f0da: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t601;
    *(uint8_t*)0x7fff001fee26 = t602;
    *(uint8_t*)0x7fff001fee25 = t603;
    *(uint8_t*)0x7fff001fee24 = t604;
    *(uint8_t*)0x7fff001fee23 = t605;
    *(uint8_t*)0x7fff001fee22 = t606;
    *(uint8_t*)0x7fff001fee21 = t607;
    *(uint64_t*)0x7fff001fee20 = v3281;

    // 0x14008f0f8: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3087;

    // 0x14008f0fc: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3127;

    // 0x14008f12a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3388;

    // 0x14008f15c: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3455;

    // 0x14008f28a: cmp r15, rax
    *(bytes<0>*)<sym> = t608;

    // 0x14008f2bd: mov qword ptr [r10 + rsi], r8
    *(uint64_t*)0x7fff001fed80 = v3070;

    // 0x14008f2c1: and r13d, r14d
    *(bytes<0>*)<sym> = t609;

    // 0x14008f354: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4040;

    // 0x14008f3a2: mov qword ptr [rcx + r9], rsi
    *(uint8_t*)0x7fff001fed87 = 0x38;
    *(uint8_t*)0x7fff001fed86 = 0x93;
    *(uint8_t*)0x7fff001fed85 = 0x71;
    *(uint8_t*)0x7fff001fed84 = 0x44;
    *(uint8_t*)0x7fff001fed83 = 0xf3;
    *(uint8_t*)0x7fff001fed82 = 0x39;
    *(uint8_t*)0x7fff001fed81 = 0xc5;
    *(uint64_t*)0x7fff001fed80 = v3864;

    // 0x14008f3c2: cmp r15, rax
    *(bytes<0>*)<sym> = t610;

    // 0x14008f3f0: movzx ecx, r11b
    *(bytes<0>*)<sym> = t611;
    *(bytes<0>*)<sym> = t612;

    // 0x14008f3f4: and edx, ecx
    *(bytes<0>*)<sym> = t613;

    // 0x14008f3f6: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t614;
    *(uint8_t*)0x7fff001fee2e = t615;
    *(uint8_t*)0x7fff001fee2d = t616;
    *(uint8_t*)0x7fff001fee2c = t617;
    *(uint8_t*)0x7fff001fee2b = t618;
    *(uint8_t*)0x7fff001fee2a = t619;
    *(uint8_t*)0x7fff001fee29 = t620;
    *(uint64_t*)0x7fff001fee28 = v4229;

    // 0x14008f404: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t621;
    *(uint8_t*)0x7fff001fedc6 = t622;
    *(uint8_t*)0x7fff001fedc5 = t623;
    *(uint8_t*)0x7fff001fedc4 = t624;
    *(uint8_t*)0x7fff001fedc3 = t625;
    *(uint8_t*)0x7fff001fedc2 = t626;
    *(uint8_t*)0x7fff001fedc1 = t627;
    *(uint64_t*)0x7fff001fedc0 = v4258;

    // 0x14008f4ea: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4526;

    // 0x14008f539: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa35e76a39a712b5b;

    // 0x14008f56d: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4682;

    // 0x14008f584: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v4543;

    // 0x14008f5a5: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd58785bf7bf1907a;

    // 0x14008f5e6: mov qword ptr [rcx + r8], rdx
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v4824;

    // 0x14008f672: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4993;

    // 0x14008f6d3: cmp r15, rax
    *(bytes<0>*)<sym> = t628;

    // 0x14008f6e8: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5125;

    // 0x14008f73f: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5223;

    // 0x14008f794: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5184;

    // 0x14008f80b: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t629;
    *(uint8_t*)0x7fff001fee46 = t630;
    *(uint8_t*)0x7fff001fee45 = t631;
    *(uint8_t*)0x7fff001fee44 = t632;
    *(uint8_t*)0x7fff001fee43 = t633;
    *(uint8_t*)0x7fff001fee42 = t634;
    *(uint8_t*)0x7fff001fee41 = t635;
    *(uint64_t*)0x7fff001fee40 = v5362;

    // 0x14008f80f: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t636;
    *(uint8_t*)0x7fff001fee4e = t637;
    *(uint8_t*)0x7fff001fee4d = t638;
    *(uint8_t*)0x7fff001fee4c = t639;
    *(uint8_t*)0x7fff001fee4b = t640;
    *(uint8_t*)0x7fff001fee4a = t641;
    *(uint8_t*)0x7fff001fee49 = t642;
    *(uint64_t*)0x7fff001fee48 = v5478;

    // 0x14008f85b: mov qword ptr [r12 + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t643;
    *(uint8_t*)0x7fff001feece = t644;
    *(uint8_t*)0x7fff001feecd = t645;
    *(uint8_t*)0x7fff001feecc = t646;
    *(uint8_t*)0x7fff001feecb = t647;
    *(uint8_t*)0x7fff001feeca = t648;
    *(uint8_t*)0x7fff001feec9 = t649;
    *(uint64_t*)0x7fff001feec8 = v5608;

    // 0x14008f8a4: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t650;
    *(uint8_t*)0x7fff001fef36 = t651;
    *(uint8_t*)0x7fff001fef35 = t652;
    *(uint8_t*)0x7fff001fef34 = t653;
    *(uint8_t*)0x7fff001fef33 = t654;
    *(uint8_t*)0x7fff001fef32 = t655;
    *(uint8_t*)0x7fff001fef31 = t656;
    *(uint64_t*)0x7fff001fef30 = v5688;

    // 0x14008f8d4: mov qword ptr [r12 + 0x198], rbx
    *(uint64_t*)0x7fff001fefd8 = v5740;

    // 0x14008f905: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v5799;

    // 0x14008f923: mov qword ptr [r12 + 0x1a8], rdi
    *(uint8_t*)0x7fff001fefef = t657;
    *(uint8_t*)0x7fff001fefee = t658;
    *(uint8_t*)0x7fff001fefed = t659;
    *(uint8_t*)0x7fff001fefec = t660;
    *(uint8_t*)0x7fff001fefeb = t661;
    *(uint8_t*)0x7fff001fefea = t662;
    *(uint8_t*)0x7fff001fefe9 = t663;
    *(uint64_t*)0x7fff001fefe8 = v5832;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v5963;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t664;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2644;
    *(uint8_t*)0x7fff001ff016 = v2645;
    *(uint8_t*)0x7fff001ff015 = v2646;
    *(uint8_t*)0x7fff001ff014 = v2647;
    *(uint8_t*)0x7fff001ff013 = v2648;
    *(uint8_t*)0x7fff001ff012 = v2649;
    *(uint8_t*)0x7fff001ff011 = v2650;
    *(uint8_t*)0x7fff001ff010 = v2651;
    *(uint8_t*)0x7fff001ff00f = v2625;
    *(uint8_t*)0x7fff001ff00e = v2626;
    *(uint8_t*)0x7fff001ff00d = v2627;
    *(uint8_t*)0x7fff001ff00c = v2628;
    *(uint8_t*)0x7fff001ff00b = v2629;
    *(uint8_t*)0x7fff001ff00a = v2630;
    *(uint8_t*)0x7fff001ff009 = v2631;
    *(uint128_t*)0x7fff001ff008 = v6049;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t665;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2595;
    *(uint8_t*)0x7fff001feff6 = v2596;
    *(uint8_t*)0x7fff001feff5 = v2597;
    *(uint8_t*)0x7fff001feff4 = v2598;
    *(uint8_t*)0x7fff001feff3 = v2599;
    *(uint8_t*)0x7fff001feff2 = v2600;
    *(uint8_t*)0x7fff001feff1 = v2601;
    *(uint8_t*)0x7fff001feff0 = v2602;
    *(uint8_t*)0x7fff001fefef = v2584;
    *(uint8_t*)0x7fff001fefee = v2585;
    *(uint8_t*)0x7fff001fefed = v2586;
    *(uint8_t*)0x7fff001fefec = v2587;
    *(uint8_t*)0x7fff001fefeb = v2588;
    *(uint8_t*)0x7fff001fefea = v2589;
    *(uint8_t*)0x7fff001fefe9 = v2590;
    *(uint128_t*)0x7fff001fefe8 = v6110;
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
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t666;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2535;
    *(uint8_t*)0x7fff001fefc6 = v2536;
    *(uint8_t*)0x7fff001fefc5 = v2537;
    *(uint8_t*)0x7fff001fefc4 = v2538;
    *(uint8_t*)0x7fff001fefc3 = v2539;
    *(uint8_t*)0x7fff001fefc2 = v2540;
    *(uint8_t*)0x7fff001fefc1 = v2541;
    *(uint8_t*)0x7fff001fefc0 = v2542;
    *(uint8_t*)0x7fff001fefbf = v2524;
    *(uint8_t*)0x7fff001fefbe = v2525;
    *(uint8_t*)0x7fff001fefbd = v2526;
    *(uint8_t*)0x7fff001fefbc = v2527;
    *(uint8_t*)0x7fff001fefbb = v2528;
    *(uint8_t*)0x7fff001fefba = v2529;
    *(uint8_t*)0x7fff001fefb9 = v2530;
    *(uint128_t*)0x7fff001fefb8 = v6201;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t667;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2494;
    *(uint8_t*)0x7fff001fefa6 = v2495;
    *(uint8_t*)0x7fff001fefa5 = v2496;
    *(uint8_t*)0x7fff001fefa4 = v2497;
    *(uint8_t*)0x7fff001fefa3 = v2498;
    *(uint8_t*)0x7fff001fefa2 = v2499;
    *(uint8_t*)0x7fff001fefa1 = v2500;
    *(uint8_t*)0x7fff001fef9f = v2483;
    *(uint8_t*)0x7fff001fef9e = v2484;
    *(uint8_t*)0x7fff001fef9d = v2485;
    *(uint8_t*)0x7fff001fef9c = v2486;
    *(uint8_t*)0x7fff001fef9b = v2487;
    *(uint8_t*)0x7fff001fef9a = v2488;
    *(uint8_t*)0x7fff001fef99 = v2489;
    *(uint128_t*)0x7fff001fef98 = v6262;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t668;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2472;
    *(uint8_t*)0x7fff001fef96 = v2473;
    *(uint8_t*)0x7fff001fef95 = v2474;
    *(uint8_t*)0x7fff001fef94 = v2475;
    *(uint8_t*)0x7fff001fef93 = v2476;
    *(uint8_t*)0x7fff001fef92 = v2477;
    *(uint8_t*)0x7fff001fef91 = v2478;
    *(uint8_t*)0x7fff001fef8f = v5697;
    *(uint8_t*)0x7fff001fef8e = v5698;
    *(uint8_t*)0x7fff001fef8d = v5699;
    *(uint8_t*)0x7fff001fef8c = v5700;
    *(uint8_t*)0x7fff001fef8b = v5701;
    *(uint8_t*)0x7fff001fef8a = v5702;
    *(uint8_t*)0x7fff001fef89 = v5703;
    *(uint128_t*)0x7fff001fef88 = v6293;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t669;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2450;
    *(uint8_t*)0x7fff001fef86 = v2451;
    *(uint8_t*)0x7fff001fef85 = v2452;
    *(uint8_t*)0x7fff001fef84 = v2453;
    *(uint8_t*)0x7fff001fef83 = v2454;
    *(uint8_t*)0x7fff001fef82 = v2455;
    *(uint8_t*)0x7fff001fef81 = v2456;
    *(uint8_t*)0x7fff001fef7f = v2431;
    *(uint8_t*)0x7fff001fef7e = v2432;
    *(uint8_t*)0x7fff001fef7d = v2433;
    *(uint8_t*)0x7fff001fef7c = v2434;
    *(uint8_t*)0x7fff001fef7b = v2435;
    *(uint8_t*)0x7fff001fef7a = v2436;
    *(uint8_t*)0x7fff001fef79 = v2437;
    *(uint128_t*)0x7fff001fef78 = v6324;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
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
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x3d;
    *(uint128_t*)0x7fff001fef58 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t670;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v5617;
    *(uint8_t*)0x7fff001fef26 = v5618;
    *(uint8_t*)0x7fff001fef25 = v5619;
    *(uint8_t*)0x7fff001fef24 = v5620;
    *(uint8_t*)0x7fff001fef23 = v5621;
    *(uint8_t*)0x7fff001fef22 = v5622;
    *(uint8_t*)0x7fff001fef21 = v5623;
    *(uint8_t*)0x7fff001fef1f = v2214;
    *(uint8_t*)0x7fff001fef1e = v2215;
    *(uint8_t*)0x7fff001fef1d = v2216;
    *(uint8_t*)0x7fff001fef1c = v2217;
    *(uint8_t*)0x7fff001fef1b = v2218;
    *(uint8_t*)0x7fff001fef1a = v2219;
    *(uint8_t*)0x7fff001fef19 = v2220;
    *(uint128_t*)0x7fff001fef18 = v6505;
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
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t671;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2184;
    *(uint8_t*)0x7fff001feef6 = v2185;
    *(uint8_t*)0x7fff001feef5 = v2186;
    *(uint8_t*)0x7fff001feef4 = v2187;
    *(uint8_t*)0x7fff001feef3 = v2188;
    *(uint8_t*)0x7fff001feef2 = v2189;
    *(uint8_t*)0x7fff001feef1 = v2190;
    *(uint8_t*)0x7fff001feeef = v2165;
    *(uint8_t*)0x7fff001feeee = v2166;
    *(uint8_t*)0x7fff001feeed = v2167;
    *(uint8_t*)0x7fff001feeec = v2168;
    *(uint8_t*)0x7fff001feeeb = v2169;
    *(uint8_t*)0x7fff001feeea = v2170;
    *(uint8_t*)0x7fff001feee9 = v2171;
    *(uint128_t*)0x7fff001feee8 = v6596;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x60;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x4;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t672;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2143;
    *(uint8_t*)0x7fff001feed6 = v2144;
    *(uint8_t*)0x7fff001feed5 = v2145;
    *(uint8_t*)0x7fff001feed4 = v2146;
    *(uint8_t*)0x7fff001feed3 = v2147;
    *(uint8_t*)0x7fff001feed2 = v2148;
    *(uint8_t*)0x7fff001feed1 = v2149;
    *(uint8_t*)0x7fff001feecf = v2124;
    *(uint8_t*)0x7fff001feece = v2125;
    *(uint8_t*)0x7fff001feecd = v2126;
    *(uint8_t*)0x7fff001feecc = v2127;
    *(uint8_t*)0x7fff001feecb = v2128;
    *(uint8_t*)0x7fff001feeca = v2129;
    *(uint8_t*)0x7fff001feec9 = v2130;
    *(uint128_t*)0x7fff001feec8 = v6657;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t673;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v5500;
    *(uint8_t*)0x7fff001feea6 = v5501;
    *(uint8_t*)0x7fff001feea5 = v5502;
    *(uint8_t*)0x7fff001feea4 = v5503;
    *(uint8_t*)0x7fff001feea3 = v5504;
    *(uint8_t*)0x7fff001feea2 = v5505;
    *(uint8_t*)0x7fff001feea1 = v5506;
    *(uint8_t*)0x7fff001fee9f = v5489;
    *(uint8_t*)0x7fff001fee9e = v5490;
    *(uint8_t*)0x7fff001fee9d = v5491;
    *(uint8_t*)0x7fff001fee9c = v5492;
    *(uint8_t*)0x7fff001fee9b = v5493;
    *(uint8_t*)0x7fff001fee9a = v5494;
    *(uint8_t*)0x7fff001fee99 = v5495;
    *(uint128_t*)0x7fff001fee98 = v6748;

    // 0x141d24e58: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee9f = t674;
    *(uint8_t*)0x7fff001fee9e = t675;
    *(uint8_t*)0x7fff001fee9d = t676;
    *(uint8_t*)0x7fff001fee9c = t677;
    *(uint8_t*)0x7fff001fee9b = t678;
    *(uint8_t*)0x7fff001fee9a = t679;
    *(uint8_t*)0x7fff001fee99 = t680;
    *(uint64_t*)0x7fff001fee98 = v6803;

    // 0x141d24e69: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff03f = t681;
    *(uint8_t*)0x7fff001ff03e = t682;
    *(uint8_t*)0x7fff001ff03d = t683;
    *(uint8_t*)0x7fff001ff03c = t684;
    *(uint8_t*)0x7fff001ff03b = t685;
    *(uint8_t*)0x7fff001ff03a = t686;
    *(uint8_t*)0x7fff001ff039 = t687;
    *(uint64_t*)0x7fff001ff038 = v6824;

    // 0x14008ef0d: push rbp
    *(uint8_t*)0x7fff001fee87 = t688;
    *(uint8_t*)0x7fff001fee86 = t689;
    *(uint8_t*)0x7fff001fee85 = t690;
    *(uint8_t*)0x7fff001fee84 = t691;
    *(uint8_t*)0x7fff001fee83 = t692;
    *(uint8_t*)0x7fff001fee82 = t693;
    *(uint8_t*)0x7fff001fee81 = t694;
    *(uint64_t*)0x7fff001fee80 = v5959;

    // 0x14008ef1c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fee07 = t695;
    *(uint8_t*)0x7fff001fee06 = t696;
    *(uint8_t*)0x7fff001fee05 = t697;
    *(uint8_t*)0x7fff001fee04 = t698;
    *(uint8_t*)0x7fff001fee03 = t699;
    *(uint8_t*)0x7fff001fee02 = t700;
    *(uint8_t*)0x7fff001fee01 = t701;
    *(uint64_t*)0x7fff001fee00 = v6885;

    // 0x14008ef25: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fee3f = t702;
    *(uint8_t*)0x7fff001fee3e = t703;
    *(uint8_t*)0x7fff001fee3d = t704;
    *(uint8_t*)0x7fff001fee3c = t705;
    *(uint8_t*)0x7fff001fee3b = t706;
    *(uint8_t*)0x7fff001fee3a = t707;
    *(uint8_t*)0x7fff001fee39 = t708;
    *(uint64_t*)0x7fff001fee38 = v6898;

    // 0x14008ef5b: cmp r14, rax
    *(bytes<0>*)<sym> = t709;

    // 0x14008ef6f: cmp r14, rax
    *(bytes<0>*)<sym> = t710;

    // 0x14008efa7: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v6915;

    // 0x14008efb5: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001feddf = t711;
    *(uint8_t*)0x7fff001fedde = t712;
    *(uint8_t*)0x7fff001feddd = t713;
    *(uint8_t*)0x7fff001feddc = t714;
    *(uint8_t*)0x7fff001feddb = t715;
    *(uint8_t*)0x7fff001fedda = t716;
    *(uint8_t*)0x7fff001fedd9 = t717;
    *(uint64_t*)0x7fff001fedd8 = v7024;

    // 0x14008efca: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee57 = t718;
    *(uint8_t*)0x7fff001fee56 = t719;
    *(uint8_t*)0x7fff001fee55 = t720;
    *(uint8_t*)0x7fff001fee54 = t721;
    *(uint8_t*)0x7fff001fee53 = t722;
    *(uint8_t*)0x7fff001fee52 = t723;
    *(uint8_t*)0x7fff001fee51 = t724;
    *(uint64_t*)0x7fff001fee50 = v7039;

    // 0x14008efd5: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7052;

    // 0x14008efe3: mov qword ptr [r8 + rdi], r15
    *(uint8_t*)0x7fff001fedd7 = t725;
    *(uint8_t*)0x7fff001fedd6 = t726;
    *(uint8_t*)0x7fff001fedd5 = t727;
    *(uint8_t*)0x7fff001fedd4 = t728;
    *(uint8_t*)0x7fff001fedd3 = t729;
    *(uint8_t*)0x7fff001fedd2 = t730;
    *(uint8_t*)0x7fff001fedd1 = t731;
    *(uint64_t*)0x7fff001fedd0 = v6911;

    // 0x14008f004: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fedef = t732;
    *(uint8_t*)0x7fff001fedee = t733;
    *(uint8_t*)0x7fff001feded = t734;
    *(uint8_t*)0x7fff001fedec = t735;
    *(uint8_t*)0x7fff001fedeb = t736;
    *(uint8_t*)0x7fff001fedea = t737;
    *(uint8_t*)0x7fff001fede9 = t738;
    *(uint64_t*)0x7fff001fede8 = v7089;

    // 0x14008f01b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fee47 = t739;
    *(uint8_t*)0x7fff001fee46 = t740;
    *(uint8_t*)0x7fff001fee45 = t741;
    *(uint8_t*)0x7fff001fee44 = t742;
    *(uint8_t*)0x7fff001fee43 = t743;
    *(uint8_t*)0x7fff001fee42 = t744;
    *(uint8_t*)0x7fff001fee41 = t745;
    *(uint64_t*)0x7fff001fee40 = v7120;

    // 0x14008f069: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee7f = t746;
    *(uint8_t*)0x7fff001fee7e = t747;
    *(uint8_t*)0x7fff001fee7d = t748;
    *(uint8_t*)0x7fff001fee7c = t749;
    *(uint8_t*)0x7fff001fee7b = t750;
    *(uint8_t*)0x7fff001fee7a = t751;
    *(uint8_t*)0x7fff001fee79 = t752;
    *(uint64_t*)0x7fff001fee78 = v7209;

    // 0x14008f08b: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001fedf7 = t753;
    *(uint8_t*)0x7fff001fedf6 = t754;
    *(uint8_t*)0x7fff001fedf5 = t755;
    *(uint8_t*)0x7fff001fedf4 = t756;
    *(uint8_t*)0x7fff001fedf3 = t757;
    *(uint8_t*)0x7fff001fedf2 = t758;
    *(uint8_t*)0x7fff001fedf1 = t759;
    *(uint64_t*)0x7fff001fedf0 = v7247;

    // 0x14008f0b6: cmp rcx, r15
    *(bytes<0>*)<sym> = t760;

    // 0x14008f0c5: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v7245;

    // 0x14008f0d3: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee68 = v7301;

    // 0x14008f0da: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee77 = t761;
    *(uint8_t*)0x7fff001fee76 = t762;
    *(uint8_t*)0x7fff001fee75 = t763;
    *(uint8_t*)0x7fff001fee74 = t764;
    *(uint8_t*)0x7fff001fee73 = t765;
    *(uint8_t*)0x7fff001fee72 = t766;
    *(uint8_t*)0x7fff001fee71 = t767;
    *(uint64_t*)0x7fff001fee70 = v7361;

    // 0x14008f0f8: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fee2f = t768;
    *(uint8_t*)0x7fff001fee2e = t769;
    *(uint8_t*)0x7fff001fee2d = t770;
    *(uint8_t*)0x7fff001fee2c = t771;
    *(uint8_t*)0x7fff001fee2b = t772;
    *(uint8_t*)0x7fff001fee2a = t773;
    *(uint8_t*)0x7fff001fee29 = t774;
    *(uint64_t*)0x7fff001fee28 = v7167;

    // 0x14008f0fc: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x40;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x3d;
    *(uint64_t*)0x7fff001fee30 = v7207;

    // 0x14008f12a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee67 = t775;
    *(uint8_t*)0x7fff001fee66 = t776;
    *(uint8_t*)0x7fff001fee65 = t777;
    *(uint8_t*)0x7fff001fee64 = t778;
    *(uint8_t*)0x7fff001fee63 = t779;
    *(uint8_t*)0x7fff001fee62 = t780;
    *(uint8_t*)0x7fff001fee61 = t781;
    *(uint64_t*)0x7fff001fee60 = v7468;

    // 0x14008f14e: movzx ecx, r13b
    *(bytes<0>*)<sym> = t782;
    *(bytes<0>*)<sym> = t783;

    // 0x14008f15c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee5f = t784;
    *(uint8_t*)0x7fff001fee5e = t785;
    *(uint8_t*)0x7fff001fee5d = t786;
    *(uint8_t*)0x7fff001fee5c = t787;
    *(uint8_t*)0x7fff001fee5b = t788;
    *(uint8_t*)0x7fff001fee5a = t789;
    *(uint8_t*)0x7fff001fee59 = t790;
    *(uint64_t*)0x7fff001fee58 = v7537;

    // 0x14008f28a: cmp r15, rax
    *(bytes<0>*)<sym> = t791;

    // 0x14008f2bd: mov qword ptr [r10 + rsi], r8
    *(uint8_t*)0x7fff001fedd7 = t792;
    *(uint8_t*)0x7fff001fedd6 = t793;
    *(uint8_t*)0x7fff001fedd5 = t794;
    *(uint8_t*)0x7fff001fedd4 = t795;
    *(uint8_t*)0x7fff001fedd3 = t796;
    *(uint8_t*)0x7fff001fedd2 = t797;
    *(uint8_t*)0x7fff001fedd1 = t798;
    *(uint64_t*)0x7fff001fedd0 = v7150;

    // 0x14008f2c1: and r13d, r14d
    *(bytes<0>*)<sym> = t799;

    // 0x14008f34b: mov r11d, r12d
    *(bytes<0>*)<sym> = t800;

    // 0x14008f351: and r11d, edx
    *(bytes<0>*)<sym> = t801;

    // 0x14008f354: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fee0f = t802;
    *(uint8_t*)0x7fff001fee0e = t803;
    *(uint8_t*)0x7fff001fee0d = t804;
    *(uint8_t*)0x7fff001fee0c = t805;
    *(uint8_t*)0x7fff001fee0b = t806;
    *(uint8_t*)0x7fff001fee0a = t807;
    *(uint8_t*)0x7fff001fee09 = t808;
    *(uint64_t*)0x7fff001fee08 = v8124;

    // 0x14008f3a2: mov qword ptr [rcx + r9], rsi
    *(uint8_t*)0x7fff001fedd7 = t809;
    *(uint8_t*)0x7fff001fedd6 = t810;
    *(uint8_t*)0x7fff001fedd5 = t811;
    *(uint8_t*)0x7fff001fedd4 = t812;
    *(uint8_t*)0x7fff001fedd3 = t813;
    *(uint8_t*)0x7fff001fedd2 = t814;
    *(uint8_t*)0x7fff001fedd1 = t815;
    *(uint64_t*)0x7fff001fedd0 = v7946;

    // 0x14008f3c2: cmp r15, rax
    *(bytes<0>*)<sym> = t816;

    // 0x14008f3f0: movzx ecx, r11b
    *(bytes<0>*)<sym> = t817;
    *(bytes<0>*)<sym> = t818;

    // 0x14008f3f4: and edx, ecx
    *(bytes<0>*)<sym> = t819;

    // 0x14008f3f6: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee7f = t820;
    *(uint8_t*)0x7fff001fee7e = t821;
    *(uint8_t*)0x7fff001fee7d = t822;
    *(uint8_t*)0x7fff001fee7c = t823;
    *(uint8_t*)0x7fff001fee7b = t824;
    *(uint8_t*)0x7fff001fee7a = t825;
    *(uint8_t*)0x7fff001fee79 = t826;
    *(uint64_t*)0x7fff001fee78 = v8313;

    // 0x14008f404: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fee17 = t827;
    *(uint8_t*)0x7fff001fee16 = t828;
    *(uint8_t*)0x7fff001fee15 = t829;
    *(uint8_t*)0x7fff001fee14 = t830;
    *(uint8_t*)0x7fff001fee13 = t831;
    *(uint8_t*)0x7fff001fee12 = t832;
    *(uint8_t*)0x7fff001fee11 = t833;
    *(uint64_t*)0x7fff001fee10 = v8342;

    // 0x14008f4d0: mov ecx, r12d
    *(bytes<0>*)<sym> = t800;

    // 0x14008f4e7: movzx ecx, cl
    *(bytes<0>*)<sym> = t834;
    *(bytes<0>*)<sym> = t835;

    // 0x14008f4ea: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fee1f = t836;
    *(uint8_t*)0x7fff001fee1e = t837;
    *(uint8_t*)0x7fff001fee1d = t838;
    *(uint8_t*)0x7fff001fee1c = t839;
    *(uint8_t*)0x7fff001fee1b = t840;
    *(uint8_t*)0x7fff001fee1a = t841;
    *(uint8_t*)0x7fff001fee19 = t842;
    *(uint64_t*)0x7fff001fee18 = v8613;

    // 0x14008f539: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x138e35c2c7911f51;

    // 0x14008f56d: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v8769;

    // 0x14008f584: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fee27 = t843;
    *(uint8_t*)0x7fff001fee26 = t844;
    *(uint8_t*)0x7fff001fee25 = t845;
    *(uint8_t*)0x7fff001fee24 = t846;
    *(uint8_t*)0x7fff001fee23 = t847;
    *(uint8_t*)0x7fff001fee22 = t848;
    *(uint8_t*)0x7fff001fee21 = t849;
    *(uint64_t*)0x7fff001fee20 = v8630;

    // 0x14008f5a5: cmp r12, rax
    *(bytes<0>*)<sym> = t850;

    // 0x14008f5e6: mov qword ptr [rcx + r8], rdx
    *(uint8_t*)0x7fff001fedd7 = t851;
    *(uint8_t*)0x7fff001fedd6 = t852;
    *(uint8_t*)0x7fff001fedd5 = t853;
    *(uint8_t*)0x7fff001fedd4 = t854;
    *(uint8_t*)0x7fff001fedd3 = t855;
    *(uint8_t*)0x7fff001fedd2 = t856;
    *(uint8_t*)0x7fff001fedd1 = t857;
    *(uint64_t*)0x7fff001fedd0 = v8911;

    // 0x14008f669: mov esi, r12d
    *(bytes<0>*)<sym> = t800;

    // 0x14008f66c: and esi, ebx
    *(bytes<0>*)<sym> = t858;

    // 0x14008f66e: movzx eax, sil
    *(bytes<0>*)<sym> = t859;
    *(bytes<0>*)<sym> = t860;

    // 0x14008f672: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee67 = t861;
    *(uint8_t*)0x7fff001fee66 = t862;
    *(uint8_t*)0x7fff001fee65 = t863;
    *(uint8_t*)0x7fff001fee64 = t864;
    *(uint8_t*)0x7fff001fee63 = t865;
    *(uint8_t*)0x7fff001fee62 = t866;
    *(uint8_t*)0x7fff001fee61 = t867;
    *(uint64_t*)0x7fff001fee60 = v9084;

    // 0x14008f6d3: cmp r15, rax
    *(bytes<0>*)<sym> = t868;

    // 0x14008f6e8: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee5f = t869;
    *(uint8_t*)0x7fff001fee5e = t870;
    *(uint8_t*)0x7fff001fee5d = t871;
    *(uint8_t*)0x7fff001fee5c = t872;
    *(uint8_t*)0x7fff001fee5b = t873;
    *(uint8_t*)0x7fff001fee5a = t874;
    *(uint8_t*)0x7fff001fee59 = t875;
    *(uint64_t*)0x7fff001fee58 = v9216;

    // 0x14008f718: movzx ecx, bl
    *(bytes<0>*)<sym> = t876;
    *(bytes<0>*)<sym> = t877;

    // 0x14008f71b: and r9d, ecx
    *(bytes<0>*)<sym> = t878;

    // 0x14008f73f: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee57 = t879;
    *(uint8_t*)0x7fff001fee56 = t880;
    *(uint8_t*)0x7fff001fee55 = t881;
    *(uint8_t*)0x7fff001fee54 = t882;
    *(uint8_t*)0x7fff001fee53 = t883;
    *(uint8_t*)0x7fff001fee52 = t884;
    *(uint8_t*)0x7fff001fee51 = t885;
    *(uint64_t*)0x7fff001fee50 = v9317;

    // 0x14008f794: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee77 = t886;
    *(uint8_t*)0x7fff001fee76 = t887;
    *(uint8_t*)0x7fff001fee75 = t888;
    *(uint8_t*)0x7fff001fee74 = t889;
    *(uint8_t*)0x7fff001fee73 = t890;
    *(uint8_t*)0x7fff001fee72 = t891;
    *(uint8_t*)0x7fff001fee71 = t892;
    *(uint64_t*)0x7fff001fee70 = v9278;

    // 0x14008f80b: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee9f = t893;
    *(uint8_t*)0x7fff001fee9e = t894;
    *(uint8_t*)0x7fff001fee9d = t895;
    *(uint8_t*)0x7fff001fee9c = t896;
    *(uint8_t*)0x7fff001fee9b = t897;
    *(uint8_t*)0x7fff001fee9a = t898;
    *(uint8_t*)0x7fff001fee99 = t899;
    *(uint64_t*)0x7fff001fee98 = v9456;

    // 0x14008f80f: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001feea7 = t900;
    *(uint8_t*)0x7fff001feea6 = t901;
    *(uint8_t*)0x7fff001feea5 = t902;
    *(uint8_t*)0x7fff001feea4 = t903;
    *(uint8_t*)0x7fff001feea3 = t904;
    *(uint8_t*)0x7fff001feea2 = t905;
    *(uint8_t*)0x7fff001feea1 = t906;
    *(uint64_t*)0x7fff001feea0 = v9572;

    // 0x14008f85b: mov qword ptr [r12 + 0x88], r13
    *(uint8_t*)0x7fff001fef27 = t907;
    *(uint8_t*)0x7fff001fef26 = t908;
    *(uint8_t*)0x7fff001fef25 = t909;
    *(uint8_t*)0x7fff001fef24 = t910;
    *(uint8_t*)0x7fff001fef23 = t911;
    *(uint8_t*)0x7fff001fef22 = t912;
    *(uint8_t*)0x7fff001fef21 = t913;
    *(uint64_t*)0x7fff001fef20 = v9702;

    // 0x14008f8a4: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef8f = t914;
    *(uint8_t*)0x7fff001fef8e = t915;
    *(uint8_t*)0x7fff001fef8d = t916;
    *(uint8_t*)0x7fff001fef8c = t917;
    *(uint8_t*)0x7fff001fef8b = t918;
    *(uint8_t*)0x7fff001fef8a = t919;
    *(uint8_t*)0x7fff001fef89 = t920;
    *(uint64_t*)0x7fff001fef88 = v9782;

    // 0x14008f8d4: mov qword ptr [r12 + 0x198], rbx
    *(uint8_t*)0x7fff001ff037 = t921;
    *(uint8_t*)0x7fff001ff036 = t922;
    *(uint8_t*)0x7fff001ff035 = t923;
    *(uint8_t*)0x7fff001ff034 = t924;
    *(uint8_t*)0x7fff001ff033 = t925;
    *(uint8_t*)0x7fff001ff032 = t926;
    *(uint8_t*)0x7fff001ff031 = t927;
    *(uint64_t*)0x7fff001ff030 = v9834;

    // 0x14008f905: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001ff03f = t928;
    *(uint8_t*)0x7fff001ff03e = t929;
    *(uint8_t*)0x7fff001ff03d = t930;
    *(uint8_t*)0x7fff001ff03c = t931;
    *(uint8_t*)0x7fff001ff03b = t932;
    *(uint8_t*)0x7fff001ff03a = t933;
    *(uint8_t*)0x7fff001ff039 = t934;
    *(uint64_t*)0x7fff001ff038 = v9893;

    // 0x14008f923: mov qword ptr [r12 + 0x1a8], rdi
    *(uint8_t*)0x7fff001ff047 = t935;
    *(uint8_t*)0x7fff001ff046 = t936;
    *(uint8_t*)0x7fff001ff045 = t937;
    *(uint8_t*)0x7fff001ff044 = t938;
    *(uint8_t*)0x7fff001ff043 = t939;
    *(uint8_t*)0x7fff001ff042 = t940;
    *(uint8_t*)0x7fff001ff041 = t941;
    *(uint64_t*)0x7fff001ff040 = v9926;

    // 0x1403e9b09: call 0x14038d18e
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x40;
    *(uint8_t*)0x7fff001fee92 = 0x3e;
    *(uint8_t*)0x7fff001fee91 = 0x9b;
    *(uint64_t*)0x7fff001fee90 = 0x1403e9b0e;
```
