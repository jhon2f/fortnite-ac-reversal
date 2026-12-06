# Devirtualized pseudocode — chain driver_14041bafd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041bafd` |
| seed | `0x9b1b5fbdd5dedce1` |
| insns_emulated | `4000` |
| expected_insns | `1367` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9841cc8348e8fbb8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1306 |
| raw mem_writes | 6546 |
| stmts after lifting | 2862 |
| constant-only writes before fold | 1373 |
| constant-only writes after fold  | 1373 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 750 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.36 |

## Final register state (meta.final_regs)

```
   rax = 0x1aa2a1766816370
   rcx = 0x4d
   rdx = 0x1aa2a1766816370
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x9841cc8348e8fbba
```

## CSE common sub-expressions

```
    t1 = (v2903 - v2844)
    t2 = (v2907 - v2861)
    t3 = (v2923 + v2915)
    t4 = (v2861 + v2844)
    t5 = zext<?>(v3050)
    t6 = (v3282 * v2818)
    t7 = (v3288 >> 0x30)
    t8 = (v3297 * v3064)
    t9 = (v3303 >> 0x30)
   t10 = (v3323 >> 0x18)
   t11 = zext<?>(v3334)
   t12 = zext<?>(v3348)
   t13 = zext<?>(v3363)
   t14 = zext<?>(v3366)
   t15 = zext<?>(v3381)
   t16 = zext<?>(v3386)
   t17 = concat(0x0, ((v3407 == 0) ? 0x1 : 0x0))
   t18 = zext<?>(v3411)
   t19 = zext<?>(v3416)
   t20 = concat(0x0, ((v3444 == 0) ? 0x1 : 0x0))
   t21 = concat(0x0, ((v3444 == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v3450)
   t23 = zext<?>(v3458)
   t24 = (v3466 >> 0x18)
   t25 = zext<?>(v3475)
   t26 = zext<?>(v3478)
   t27 = zext<?>(v3486)
   t28 = zext<?>(v3489)
   t29 = zext<?>(v3497)
   t30 = zext<?>(v3511)
   t31 = zext<?>(v3533)
   t32 = concat(0x0, (((~(v3550) & ~(v3554)) == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v3558)
   t34 = zext<?>(v3561)
   t35 = zext<?>(v3570)
   t36 = zext<?>(v3581)
   t37 = concat(0x0, (((~(v3598) & ~(v3602)) == 1) ? 0x1 : 0x0))
   t38 = concat(0x0, ((v3618 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3622)
   t40 = zext<?>(v3630)
   t41 = zext<?>(v3638)
   t42 = zext<?>(v3647)
   t43 = zext<?>(v3656)
   t44 = (v3520 >> 0x3f)
   t45 = (v3672 >> 0x3f)
   t46 = zext<?>(v3681)
   t47 = zext<?>(v3684)
   t48 = (v3571 << 0x18)
   t49 = (v3534 | v3692)
   t50 = zext<?>(v3707)
   t51 = (v3657 << 0x30)
   t52 = (v3699 & v3717)
   t53 = (v3719 | v3710)
   t54 = zext<?>(v3733)
   t55 = zext<?>(v3741)
   t56 = concat(extract<63:8>(v3742), (extract<7:0>(v3674) ^ extract<7:0>(v3733)))
   t57 = concat(extract<63:8>(v3742), ((extract<7:0>(v3674) ^ extract<7:0>(v3733)) & extract<7:0>(v3684)))
   t58 = (v3760 ^ v3758)
   t59 = (v3762 * v3758)
   t60 = (v3773 >> 0x3c)
   t61 = (v3782 >> 0x20)
   t62 = (v3784 >> (zext<64>(extract<7:0>(v3775)) & 0x3f))
   t63 = concat(extract<63:8>(v3742), (((extract<7:0>(v3674) ^ extract<7:0>(v3733)) & extract<7:0>(v3684)) ^ extract<7:0>(v3733)))
   t64 = (v3791 ^ v3769)
   t65 = (v3805 * v3758)
   t66 = (v3818 ^ v3816)
   t67 = (v3820 * v3816)
   t68 = (v3831 >> 0x3c)
   t69 = (v3840 >> 0x20)
   t70 = (v3842 >> (zext<64>(extract<7:0>(v3833)) & 0x3f))
   t71 = (v3849 ^ v3827)
   t72 = (v3856 * v3816)
   t73 = (v3812 ^ v3863)
   t74 = (v3874 ^ v3867)
   t75 = (v3885 ^ v3883)
   t76 = (v3887 * v3883)
   t77 = (v3898 >> 0x3c)
   t78 = (v3907 >> 0x20)
   t79 = (v3909 >> (zext<64>(extract<7:0>(v3900)) & 0x3f))
   t80 = (v3916 ^ v3894)
   t81 = (v3923 * v3883)
   t82 = (v3930 ^ v3863)
   t83 = (v3941 ^ v3934)
   t84 = (v3726 ^ v3950)
   t85 = (v3952 * v3950)
   t86 = (v3963 >> 0x3c)
   t87 = (v3972 >> 0x20)
   t88 = (v3974 >> (zext<64>(extract<7:0>(v3965)) & 0x3f))
   t89 = (v3943 | v3876)
   t90 = (v3981 ^ v3959)
   t91 = (v3995 * v3950)
   t92 = (v4002 ^ v3863)
   t93 = (v4013 ^ v4006)
   t94 = (v4015 | v3988)
   t95 = concat(extract<63:8>(v3742), ~((((extract<7:0>(v3674) ^ extract<7:0>(v3733)) & extract<7:0>(v3684)) ^ extract<7:0>(v3733))))
   t96 = concat(extract<63:8>(v3988), ((v4027 == 0) ? 0x1 : 0x0))
   t97 = concat(extract<63:8>(v3988), (((v4027 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3674) ^ extract<7:0>(v3733)) & extract<7:0>(v3684)) ^ extract<7:0>(v3733)))))
   t98 = concat(extract<63:8>(v3674), (extract<7:0>(v3674) ^ (((v4027 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3674) ^ extract<7:0>(v3733)) & extract<7:0>(v3684)) ^ extract<7:0>(v3733))))))
   t99 = concat(extract<63:8>(v3674), ((extract<7:0>(v3674) ^ (((v4027 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3674) ^ extract<7:0>(v3733)) & extract<7:0>(v3684)) ^ extract<7:0>(v3733))))) & extract<7:0>(v3684)))
  t100 = concat(extract<63:8>(v3674), (((extract<7:0>(v3674) ^ (((v4027 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3674) ^ extract<7:0>(v3733)) & extract<7:0>(v3684)) ^ extract<7:0>(v3733))))) & extract<7:0>(v3684)) ^ (((v4027 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3674) ^ extract<7:0>(v3733)) & extract<7:0>(v3684)) ^ extract<7:0>(v3733))))))
  t101 = zext<?>(v4062)
  t102 = (v4065 * v4063)
  t103 = (v4172 - v4067)
  t104 = (v4067 + v4155)
  t105 = (v4346 * v4071)
  t106 = (v4339 + v4354)
  t107 = (v4360 - v4354)
  t108 = zext<?>(v5133)
  t109 = concat(0x0, 0x0, 0x0, 0x0, v5149, v5150, v5151, v5152)
  t110 = zext<?>(v5226)
  t111 = zext<?>(v5229)
  t112 = (v5237 >> 0x18)
  t113 = concat(0x0, (((~(v5268) & ~(v5272)) == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v5276)
  t115 = zext<?>(v5287)
  t116 = zext<?>(v5296)
  t117 = (v5288 << 0x18)
  t118 = (v5230 | v5304)
  t119 = (v5239 >> 0x30)
  t120 = zext<?>(v5325)
  t121 = concat(0x0, (((~(v5343) & ~(v5347)) == 1) ? 0x1 : 0x0))
  t122 = concat(0x0, ((v5363 == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v5367)
  t124 = zext<?>(v5375)
  t125 = zext<?>(v5383)
  t126 = (v5311 & v5392)
  t127 = (v5384 << 0x30)
  t128 = (v5394 - v5210)
  t129 = (v5408 + v5401)
  t130 = (v5418 * v5453)
  t131 = (v5455 + v5216)
  t132 = (v5660 + v5641)
  t133 = (v5662 + v5632)
  t134 = concat(0x0, 0x0, 0x0, 0x0, v5149, v5150, v5151, v5590)
  t135 = (v5622 * v5453)
  t136 = (v5216 + v5686)
  t137 = zext<?>(v5702)
  t138 = zext<?>(v5705)
  t139 = (v5713 >> 0x17)
  t140 = concat(0x0, ((v5733 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v5741)
  t142 = (v5750 << 0x17)
  t143 = (v5706 | v5752)
  t144 = (v5766 >> 0x2e)
  t145 = concat(0x0, ((v5789 == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v5793)
  t147 = zext<?>(v5801)
  t148 = (v5810 & v5759)
  t149 = (v5802 << 0x2e)
  t150 = (v5812 | v5819)
  t151 = (v5835 ^ v5833)
  t152 = (v5837 * v5833)
  t153 = (v5848 >> 0x3c)
  t154 = (v5857 >> 0x20)
  t155 = (v5859 >> (zext<64>(extract<7:0>(v5850)) & 0x3f))
  t156 = (v5866 ^ v5844)
  t157 = (v5882 ^ v5880)
  t158 = (v5884 * v5880)
  t159 = (v5895 >> 0x3c)
  t160 = (v5904 >> 0x20)
  t161 = (v5906 >> (zext<64>(extract<7:0>(v5897)) & 0x3f))
  t162 = (v5873 * v5833)
  t163 = (v5913 ^ v5891)
  t164 = (v5924 * v5880)
  t165 = (v5920 ^ v5931)
  t166 = (v5944 ^ v5942)
  t167 = (v5957 * v5942)
  t168 = (v5968 >> 0x3c)
  t169 = (v5977 >> 0x20)
  t170 = (v5979 >> (zext<64>(extract<7:0>(v5970)) & 0x3f))
  t171 = (v5993 ^ v5935)
  t172 = (v5986 ^ v5964)
  t173 = (v6002 * v5942)
  t174 = (v6009 ^ v5931)
  t175 = (v6031 ^ v6013)
  t176 = (v6040 - v5573)
  t177 = (v6033 | v5995)
  t178 = concat(0x0, ((v6062 == 1) ? 0x1 : 0x0))
  t179 = (v6068 ^ v6066)
  t180 = (v6070 * v6066)
  t181 = (v6081 >> 0x3c)
  t182 = (v6090 >> 0x20)
  t183 = (v6092 >> (zext<64>(extract<7:0>(v6083)) & 0x3f))
  t184 = (v6099 ^ v6077)
  t185 = (v6106 * v6066)
  t186 = (v6113 ^ v5931)
  t187 = concat(0x0, ((v6132 == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v6138)
  t189 = (v6159 - v5826)
  t190 = (v6161 * v6139)
  t191 = (v6169 + v6042)
  t192 = zext<?>(v6197)
  t193 = (v6200 - v5686)
  t194 = zext<?>(v6220)
  t195 = zext<?>(v6227)
  t196 = zext<?>(v6248)
  t197 = concat(extract<63:16>(v6249), (extract<15:0>(v6248) + zext<?>(v6258)))
  t198 = zext<?>(v6272)
  t199 = zext<?>(v6280)
  t200 = zext<?>(v6288)
  t201 = zext<?>(v6296)
  t202 = zext<?>(v6306)
  t203 = concat(extract<63:8>(v6307), (extract<7:0>(v6306) + zext<?>(v6316)))
  t204 = zext<?>(v6332)
  t205 = zext<?>(v6341)
  t206 = zext<?>(v6344)
  t207 = zext<?>(v6352)
  t208 = (v6843 ^ v6839)
  t209 = (v6845 * v6839)
  t210 = (v6856 >> 0x3c)
  t211 = (v6865 >> 0x20)
  t212 = (v6867 >> (zext<64>(extract<7:0>(v6858)) & 0x3f))
  t213 = (v6883 ^ v6881)
  t214 = (v6885 * v6881)
  t215 = (v6896 >> 0x3c)
  t216 = (v6905 >> 0x20)
  t217 = (v6907 >> (zext<64>(extract<7:0>(v6898)) & 0x3f))
  t218 = (v6874 ^ v6852)
  t219 = (v6921 * v6839)
  t220 = (v6914 ^ v6892)
  t221 = (v6932 * v6881)
  t222 = (v6928 ^ v6939)
  t223 = (v6950 ^ v6943)
  t224 = (v6961 ^ v6959)
  t225 = (v6963 * v6959)
  t226 = (v6974 >> 0x3c)
  t227 = (v6983 >> 0x20)
  t228 = (v6985 >> (zext<64>(extract<7:0>(v6976)) & 0x3f))
  t229 = (v6992 ^ v6970)
  t230 = (v6999 * v6959)
  t231 = (v7006 ^ v6939)
  t232 = (v7017 ^ v7010)
  t233 = (v7019 | v6952)
  t234 = concat(extract<63:8>(v7066), ((v7071 == 1) ? 0x1 : 0x0))
  t235 = (v7088 ^ v7086)
  t236 = (v7090 * v7086)
  t237 = (v7101 >> 0x3c)
  t238 = (v7110 >> 0x20)
  t239 = (v7112 >> (zext<64>(extract<7:0>(v7103)) & 0x3f))
  t240 = (v7126 + v5686)
  t241 = (v7119 ^ v7097)
  t242 = (v7147 * v7086)
  t243 = concat(extract<63:8>(v7066), 0x0)
  t244 = (v7154 ^ v6939)
  t245 = (v7174 ^ v7167)
  t246 = concat(0x0, ((v7181 == 1) ? 0x1 : 0x0))
  t247 = (v7222 ^ v7220)
  t248 = (v7224 * v7220)
  t249 = (v7235 >> 0x3c)
  t250 = (v7244 >> 0x20)
  t251 = (v7246 >> (zext<64>(extract<7:0>(v7237)) & 0x3f))
  t252 = (v7253 ^ v7231)
  t253 = (v7260 * v7220)
  t254 = (v7267 ^ v6939)
  t255 = (v7307 + v7299)
  t256 = (v7350 ^ v7346)
  t257 = (v7352 * v7346)
  t258 = (v7363 >> 0x3c)
  t259 = (v7372 >> 0x20)
  t260 = (v7374 >> (zext<64>(extract<7:0>(v7365)) & 0x3f))
  t261 = (v7381 ^ v7359)
  t262 = (v7423 * v7346)
  t263 = (v7436 ^ v7434)
  t264 = (v7440 * v7434)
  t265 = (v7451 >> 0x3c)
  t266 = (v7460 >> 0x20)
  t267 = (v7462 >> (zext<64>(extract<7:0>(v7453)) & 0x3f))
  t268 = (v7469 ^ v7447)
  t269 = (v7476 * v7434)
  t270 = (v7430 ^ v7483)
  t271 = (v7494 ^ v7487)
  t272 = (v7518 ^ v7516)
  t273 = (v7520 * v7516)
  t274 = (v7531 >> 0x3c)
  t275 = (v7540 >> 0x20)
  t276 = (v7542 >> (zext<64>(extract<7:0>(v7533)) & 0x3f))
  t277 = (v7549 ^ v7527)
  t278 = (v7556 * v7516)
  t279 = (v7563 ^ v7483)
  t280 = (v7574 ^ v7567)
  t281 = (v7624 | v7576)
  t282 = concat(extract<63:8>(v7527), ((v7631 == 1) ? 0x1 : 0x0))
  t283 = (v7637 ^ v7635)
  t284 = (v7639 * v7635)
  t285 = (v7650 >> 0x3c)
  t286 = (v7659 >> 0x20)
  t287 = (v7661 >> (zext<64>(extract<7:0>(v7652)) & 0x3f))
  t288 = (v7668 ^ v7646)
  t289 = (v7703 * v7635)
  t290 = concat(extract<63:8>(v7527), 0x0)
  t291 = (v7710 ^ v7483)
  t292 = (v7728 ^ v7721)
  t293 = concat(0x0, ((v7742 == 1) ? 0x1 : 0x0))
  t294 = (v7781 ^ v7779)
  t295 = (v7783 * v7779)
  t296 = (v7794 >> 0x3c)
  t297 = (v7803 >> 0x20)
  t298 = (v7805 >> (zext<64>(extract<7:0>(v7796)) & 0x3f))
  t299 = (v7812 ^ v7790)
  t300 = (v7819 * v7779)
  t301 = (v7826 ^ v7483)
  t302 = (v7876 ^ v7874)
  t303 = (v7878 * v7874)
  t304 = (v7889 >> 0x3c)
  t305 = (v7898 >> 0x20)
  t306 = (v7900 >> (zext<64>(extract<7:0>(v7891)) & 0x3f))
  t307 = (v7914 + v7866)
  t308 = (v7907 ^ v7885)
  t309 = (v7944 * v7874)
  t310 = (v7951 ^ v5931)
  t311 = (v7998 + v7990)
  t312 = (v8093 - v8056)
  t313 = (v8114 - v8112)
  t314 = (v8134 - v8132)
  t315 = (v8276 - v8112)
  t316 = (v8290 + v8278)
  t317 = (v8338 - v8112)
  t318 = (v8358 + v8382)
  t319 = (v8408 + v8400)
  t320 = (v8554 | v7576)
  t321 = (v8563 - v2998)
  t322 = (v8556 | v7496)
  t323 = concat(extract<63:8>(v8565), ((v8589 == 0) ? 0x1 : 0x0))
  t324 = concat(extract<63:8>(v8565), (((v8589 == 0) ? 0x1 : 0x0) | 0x1))
  t325 = (v8644 | v7066)
  t326 = concat(0x0, ((v8651 == 0) ? 0x1 : 0x0))
  t327 = (v8716 + v8718)
  t328 = (v8741 - v2844)
  t329 = (v8776 + v8768)
  t330 = (v8788 - v8790)
  t331 = (v8814 * v5208)
  t332 = (v8816 - v8806)
  t333 = (v8842 + v7271)
  t334 = (v8903 + v8895)
  t335 = (v8940 * v8942)
  t336 = (v8942 - v8834)
  t337 = (v8944 - v8834)
  t338 = concat(0x0, (((v8651 == 0) ? 0x1 : 0x0) | 0x1))
  t339 = concat(0x0, ((((v8651 == 0) ? 0x1 : 0x0) | 0x1) & 0x1))
  t340 = concat(extract<63:8>(v9062), ~(v4061))
  t341 = concat(extract<63:8>(v9062), (~(v4061) | 0x1))
  t342 = concat(extract<63:8>(v9062), ((~(v4061) | 0x1) & ((((v8651 == 0) ? 0x1 : 0x0) | 0x1) & 0x1)))
  t343 = (v9099 * v9101)
  t344 = (v9101 - v8834)
  t345 = (v9103 - v9107)
  t346 = concat(0x0, ((~(v4061) | 0x1) & ((((v8651 == 0) ? 0x1 : 0x0) | 0x1) & 0x1)))
  t347 = zext<?>(v9280)
  t348 = zext<?>(v9284)
  t349 = zext<?>(v9287)
  t350 = (v9297 * v8565)
  t351 = (v9304 + v2998)
  t352 = (v9331 - v3037)
  t353 = (v9346 + v9338)
  t354 = (v9465 ^ v9463)
  t355 = (v9469 * v9463)
  t356 = (v9480 >> 0x3c)
  t357 = (v9489 >> 0x20)
  t358 = (v9491 >> (zext<64>(extract<7:0>(v9482)) & 0x3f))
  t359 = (v9498 ^ v9476)
  t360 = (v9505 * v9463)
  t361 = (v9467 ^ v9516)
  t362 = (v9518 * v9516)
  t363 = (v9531 >> 0x3c)
  t364 = (v9525 >> 0x20)
  t365 = (v9540 >> (zext<64>(extract<7:0>(v9533)) & 0x3f))
  t366 = (v9547 ^ v9529)
  t367 = (v9554 * v9516)
  t368 = (v9561 ^ v9512)
  t369 = (v9572 ^ v9565)
  t370 = (v9581 + v9574)
  t371 = (v9591 - v9593)
  t372 = (v9583 - v9644)
  t373 = (v9948 * v10058)
  t374 = (v10064 >> 0x20)
  t375 = (v10073 >> 0x3c)
  t376 = (v10066 >> (zext<64>(extract<7:0>(v10075)) & 0x3f))
  t377 = (v10082 ^ v10060)
  t378 = (v10089 * v10058)
  t379 = (v10096 ^ v10052)
  t380 = (v10107 * v10100)
  t381 = (v10113 ^ v10052)
  t382 = (v10115 ^ v10109)
  t383 = zext<?>(v10129)
  t384 = zext<?>(v10132)
  t385 = (v10122 >> 0x7)
  t386 = (v10147 * v10100)
  t387 = (v10153 - v10149)
  t388 = extract<63:56>(v2048)
  t389 = extract<55:48>(v2048)
  t390 = extract<47:40>(v2048)
  t391 = extract<39:32>(v2048)
  t392 = extract<31:24>(v2048)
  t393 = extract<23:16>(v2048)
  t394 = extract<15:8>(v2048)
  t395 = extract<63:56>(v2050)
  t396 = extract<55:48>(v2050)
  t397 = extract<47:40>(v2050)
  t398 = extract<39:32>(v2050)
  t399 = extract<31:24>(v2050)
  t400 = extract<23:16>(v2050)
  t401 = extract<15:8>(v2050)
  t402 = extract<63:56>(v2054)
  t403 = extract<55:48>(v2054)
  t404 = extract<47:40>(v2054)
  t405 = extract<39:32>(v2054)
  t406 = extract<31:24>(v2054)
  t407 = extract<23:16>(v2054)
  t408 = extract<15:8>(v2054)
  t409 = extract<63:56>(v2058)
  t410 = extract<55:48>(v2058)
  t411 = extract<47:40>(v2058)
  t412 = extract<39:32>(v2058)
  t413 = extract<31:24>(v2058)
  t414 = extract<23:16>(v2058)
  t415 = extract<15:8>(v2058)
  t416 = extract<63:56>(v2056)
  t417 = extract<55:48>(v2056)
  t418 = extract<47:40>(v2056)
  t419 = extract<39:32>(v2056)
  t420 = extract<31:24>(v2056)
  t421 = extract<23:16>(v2056)
  t422 = extract<15:8>(v2056)
  t423 = extract<63:56>(v2051)
  t424 = extract<55:48>(v2051)
  t425 = extract<47:40>(v2051)
  t426 = extract<39:32>(v2051)
  t427 = extract<31:24>(v2051)
  t428 = extract<23:16>(v2051)
  t429 = extract<15:8>(v2051)
  t430 = extract<63:56>(v2053)
  t431 = extract<55:48>(v2053)
  t432 = extract<47:40>(v2053)
  t433 = extract<39:32>(v2053)
  t434 = extract<31:24>(v2053)
  t435 = extract<23:16>(v2053)
  t436 = extract<15:8>(v2053)
  t437 = extract<63:56>(v2055)
  t438 = extract<55:48>(v2055)
  t439 = extract<47:40>(v2055)
  t440 = extract<39:32>(v2055)
  t441 = extract<31:24>(v2055)
  t442 = extract<23:16>(v2055)
  t443 = extract<15:8>(v2055)
  t444 = extract<63:56>(v2057)
  t445 = extract<55:48>(v2057)
  t446 = extract<47:40>(v2057)
  t447 = extract<39:32>(v2057)
  t448 = extract<31:24>(v2057)
  t449 = extract<23:16>(v2057)
  t450 = extract<15:8>(v2057)
  t451 = extract<63:56>(v2403)
  t452 = extract<55:48>(v2403)
  t453 = extract<47:40>(v2403)
  t454 = extract<39:32>(v2403)
  t455 = extract<31:24>(v2403)
  t456 = extract<23:16>(v2403)
  t457 = extract<15:8>(v2403)
  t458 = extract<63:56>(v2059)
  t459 = extract<55:48>(v2059)
  t460 = extract<47:40>(v2059)
  t461 = extract<39:32>(v2059)
  t462 = extract<31:24>(v2059)
  t463 = extract<23:16>(v2059)
  t464 = extract<15:8>(v2059)
  t465 = extract<63:56>(v2049)
  t466 = extract<55:48>(v2049)
  t467 = extract<47:40>(v2049)
  t468 = extract<39:32>(v2049)
  t469 = extract<31:24>(v2049)
  t470 = extract<23:16>(v2049)
  t471 = extract<15:8>(v2049)
  t472 = extract<63:56>(v2805)
  t473 = extract<55:48>(v2805)
  t474 = extract<47:40>(v2805)
  t475 = extract<39:32>(v2805)
  t476 = extract<31:24>(v2805)
  t477 = extract<23:16>(v2805)
  t478 = extract<15:8>(v2805)
  t479 = extract<63:56>(v2818)
  t480 = extract<55:48>(v2818)
  t481 = extract<47:40>(v2818)
  t482 = extract<39:32>(v2818)
  t483 = extract<31:24>(v2818)
  t484 = extract<23:16>(v2818)
  t485 = extract<15:8>(v2818)
  t486 = extract<63:56>(v2844)
  t487 = extract<55:48>(v2844)
  t488 = extract<47:40>(v2844)
  t489 = extract<39:32>(v2844)
  t490 = extract<31:24>(v2844)
  t491 = extract<23:16>(v2844)
  t492 = extract<15:8>(v2844)
  t493 = extract<63:56>(v2998)
  t494 = extract<55:48>(v2998)
  t495 = extract<47:40>(v2998)
  t496 = extract<39:32>(v2998)
  t497 = extract<31:24>(v2998)
  t498 = extract<23:16>(v2998)
  t499 = extract<15:8>(v2998)
  t500 = extract<63:56>(v3024)
  t501 = extract<55:48>(v3024)
  t502 = extract<47:40>(v3024)
  t503 = extract<39:32>(v3024)
  t504 = extract<31:24>(v3024)
  t505 = extract<23:16>(v3024)
  t506 = extract<15:8>(v3024)
  t507 = extract<63:56>(v3037)
  t508 = extract<55:48>(v3037)
  t509 = extract<47:40>(v3037)
  t510 = extract<39:32>(v3037)
  t511 = extract<31:24>(v3037)
  t512 = extract<23:16>(v3037)
  t513 = extract<15:8>(v3037)
  t514 = extract<31:0>(v2403)
  t515 = extract<63:56>(v3051)
  t516 = extract<55:48>(v3051)
  t517 = extract<47:40>(v3051)
  t518 = extract<39:32>(v3051)
  t519 = extract<63:56>(v3064)
  t520 = extract<55:48>(v3064)
  t521 = extract<47:40>(v3064)
  t522 = extract<39:32>(v3064)
  t523 = extract<31:24>(v3064)
  t524 = extract<23:16>(v3064)
  t525 = extract<15:8>(v3064)
  t526 = extract<63:56>(v3305)
  t527 = extract<55:48>(v3305)
  t528 = extract<47:40>(v3305)
  t529 = extract<39:32>(v3305)
  t530 = extract<31:24>(v3305)
  t531 = extract<23:16>(v3305)
  t532 = extract<15:8>(v3305)
  t533 = extract<31:0>(v3325)
  t534 = extract<63:56>(v3325)
  t535 = extract<55:48>(v3325)
  t536 = extract<47:40>(v3325)
  t537 = extract<39:32>(v3325)
  t538 = extract<31:24>(v3325)
  t539 = extract<23:16>(v3325)
  t540 = extract<15:8>(v3325)
  t541 = (v3334 & 0xffffff)
  t542 = extract<31:24>(v3348)
  t543 = extract<23:16>(v3348)
  t544 = extract<15:8>(v3348)
  t545 = extract<31:0>(v3299)
  t546 = (v3363 & 0xffffff)
  t547 = extract<31:24>(v3366)
  t548 = extract<23:16>(v3366)
  t549 = extract<15:8>(v3366)
  t550 = -(v3381)
  t551 = (v3386 & 0xffffff)
  t552 = extract<31:0>((v3325 + v3409))
  t553 = -(v3411)
  t554 = (v3416 & 0xffffff)
  t555 = (extract<31:0>(v3448) & extract<31:0>(v3409))
  t556 = (v3450 | extract<31:0>(v3446))
  t557 = extract<31:0>(v3468)
  t558 = (v3475 & 0xffffff)
  t559 = extract<31:0>(v3284)
  t560 = (v3486 & 0xffffff)
  t561 = extract<63:56>(v3284)
  t562 = extract<55:48>(v3284)
  t563 = extract<47:40>(v3284)
  t564 = extract<39:32>(v3284)
  t565 = extract<31:24>(v3284)
  t566 = extract<23:16>(v3284)
  t567 = extract<15:8>(v3284)
  t568 = (v3497 - extract<31:0>(v3384))
  t569 = extract<63:56>(v3384)
  t570 = extract<55:48>(v3384)
  t571 = extract<47:40>(v3384)
  t572 = extract<39:32>(v3384)
  t573 = extract<31:24>(v3384)
  t574 = extract<23:16>(v3384)
  t575 = extract<15:8>(v3384)
  t576 = (v3511 & 0xffffff)
  t577 = (v3489 - v3533)
  t578 = extract<31:0>(v3556)
  t579 = (v3558 - v3411)
  t580 = (extract<31:0>(v3468) + v3561)
  t581 = (v3570 & 0xffffff)
  t582 = (v3478 - v3581)
  t583 = (v3561 & 0xffffff)
  t584 = (extract<31:0>(v3620) & extract<31:0>(v3556))
  t585 = (v3622 | extract<31:0>(v3604))
  t586 = (v3630 + extract<31:0>(v3290))
  t587 = (v3458 + extract<31:0>(v3305))
  t588 = (v3638 - v3647)
  t589 = extract<31:0>(v3674)
  t590 = (v3681 ^ extract<31:0>(v3665))
  t591 = extract<15:0>(v3656)
  t592 = zext<?>(v3706)
  t593 = (v3707 >> 0xf)
  t594 = (((extract<7:0>(v3674) ^ (((v4027 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3674) ^ extract<7:0>(v3733)) & extract<7:0>(v3684)) ^ extract<7:0>(v3733))))) & extract<7:0>(v3684)) ^ (((v4027 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3674) ^ extract<7:0>(v3733)) & extract<7:0>(v3684)) ^ extract<7:0>(v3733)))))
  t595 = zext<?>(v4061)
  t596 = extract<63:56>(v4063)
  t597 = extract<55:48>(v4063)
  t598 = extract<47:40>(v4063)
  t599 = extract<39:32>(v4063)
  t600 = extract<31:24>(v4062)
  t601 = extract<23:16>(v4062)
  t602 = extract<15:8>(v4062)
  t603 = extract<63:56>(v4368)
  t604 = extract<55:48>(v4368)
  t605 = extract<47:40>(v4368)
  t606 = extract<39:32>(v4368)
  t607 = extract<31:24>(v4368)
  t608 = extract<23:16>(v4368)
  t609 = extract<15:8>(v4368)
  t610 = (0x79ad05d1 * concat(v4078, v4079, v4080, v4081))
  t611 = extract<31:24>(v5133)
  t612 = extract<23:16>(v5133)
  t613 = extract<15:8>(v5133)
  t614 = extract<31:0>((v5208 + v5224))
  t615 = (v5226 & 0xffffff)
  t616 = (v3366 - v5229)
  t617 = (extract<31:0>(v5252) + extract<31:0>(v5274))
  t618 = (extract<31:0>(v5285) + v5276)
  t619 = (0xffffff & v5287)
  t620 = (extract<31:0>(v5318) + extract<31:0>(v3305))
  t621 = (v3348 - v5296)
  t622 = (v5276 & 0xffffff)
  t623 = (extract<31:0>(v5365) & extract<31:0>(v5274))
  t624 = (v5367 | extract<31:0>(v5349))
  t625 = (v5375 + v5325)
  t626 = extract<31:0>((0xc + v5684))
  t627 = (v5702 & 0x7fffff)
  t628 = (v5705 - 0xc)
  t629 = (extract<31:0>(v5717) + extract<31:0>(v5739))
  t630 = (v5741 & 0x7fffff)
  t631 = (extract<31:0>(v5791) & extract<31:0>(v5739))
  t632 = (v5793 + extract<31:0>(v5770))
  t633 = extract<63:56>(v5931)
  t634 = extract<55:48>(v5931)
  t635 = extract<47:40>(v5931)
  t636 = extract<39:32>(v5931)
  t637 = extract<31:24>(v5931)
  t638 = extract<23:16>(v5931)
  t639 = extract<15:8>(v5931)
  t640 = (v6117 - v6124)
  t641 = (extract<31:0>(v6136) & extract<31:0>(v6064))
  t642 = extract<63:56>(v6139)
  t643 = extract<55:48>(v6139)
  t644 = extract<47:40>(v6139)
  t645 = extract<39:32>(v6139)
  t646 = extract<31:24>(v6138)
  t647 = extract<23:16>(v6138)
  t648 = extract<15:8>(v6138)
  t649 = concat(v5149, v5150, v5151, v5590)
  t650 = extract<31:0>((0x1 + v6198))
  t651 = (v6220 & 0x7fff)
  t652 = extract<63:56>(v6198)
  t653 = extract<55:48>(v6198)
  t654 = extract<47:40>(v6198)
  t655 = extract<39:32>(v6198)
  t656 = (v6197 >> 0xf)
  t657 = (extract<15:0>(v6227) - 0x1)
  t658 = (v6220 | extract<31:0>(v6264))
  t659 = (extract<31:0>(v6264) << 0xf)
  t660 = (v6280 | v6227)
  t661 = (v6272 & 0x7fff)
  t662 = (v6197 >> 0x1e)
  t663 = (extract<15:0>(v6296) - 0x1)
  t664 = (v6288 & 0x3fffffff)
  t665 = (extract<7:0>(v6306) + zext<?>(v6316))
  t666 = zext<?>(v6340)
  t667 = (v6341 << 0x1e)
  t668 = (v6332 | v6344)
  t669 = extract<63:56>(v6353)
  t670 = extract<55:48>(v6353)
  t671 = extract<47:40>(v6353)
  t672 = extract<39:32>(v6353)
  t673 = extract<31:24>(v6352)
  t674 = extract<23:16>(v6352)
  t675 = extract<15:8>(v6352)
  t676 = extract<63:56>(v7066)
  t677 = extract<55:48>(v7066)
  t678 = extract<47:40>(v7066)
  t679 = extract<39:32>(v7066)
  t680 = extract<31:24>(v7066)
  t681 = extract<23:16>(v7066)
  t682 = extract<15:8>(v7066)
  t683 = extract<63:56>(v7128)
  t684 = extract<55:48>(v7128)
  t685 = extract<47:40>(v7128)
  t686 = extract<39:32>(v7128)
  t687 = extract<31:24>(v7128)
  t688 = extract<23:16>(v7128)
  t689 = extract<15:8>(v7128)
  t690 = extract<63:56>(v7176)
  t691 = extract<55:48>(v7176)
  t692 = extract<47:40>(v7176)
  t693 = extract<39:32>(v7176)
  t694 = extract<31:24>(v7176)
  t695 = extract<23:16>(v7176)
  t696 = extract<15:8>(v7176)
  t697 = extract<63:56>(v7271)
  t698 = extract<55:48>(v7271)
  t699 = extract<47:40>(v7271)
  t700 = extract<39:32>(v7271)
  t701 = extract<31:24>(v7271)
  t702 = extract<23:16>(v7271)
  t703 = extract<15:8>(v7271)
  t704 = extract<63:56>(v7496)
  t705 = extract<55:48>(v7496)
  t706 = extract<47:40>(v7496)
  t707 = extract<39:32>(v7496)
  t708 = extract<31:24>(v7496)
  t709 = extract<23:16>(v7496)
  t710 = extract<15:8>(v7496)
  t711 = extract<63:56>(v7576)
  t712 = extract<55:48>(v7576)
  t713 = extract<47:40>(v7576)
  t714 = extract<39:32>(v7576)
  t715 = extract<31:24>(v7576)
  t716 = extract<23:16>(v7576)
  t717 = extract<15:8>(v7576)
  t718 = extract<63:56>(v7737)
  t719 = extract<55:48>(v7737)
  t720 = extract<47:40>(v7737)
  t721 = extract<39:32>(v7737)
  t722 = extract<31:24>(v7737)
  t723 = extract<23:16>(v7737)
  t724 = extract<15:8>(v7737)
  t725 = extract<63:56>(v7830)
  t726 = extract<55:48>(v7830)
  t727 = extract<47:40>(v7830)
  t728 = extract<39:32>(v7830)
  t729 = extract<31:24>(v7830)
  t730 = extract<23:16>(v7830)
  t731 = extract<15:8>(v7830)
  t732 = extract<63:56>(v8297)
  t733 = extract<55:48>(v8297)
  t734 = extract<47:40>(v8297)
  t735 = extract<39:32>(v8297)
  t736 = extract<31:24>(v8297)
  t737 = extract<23:16>(v8297)
  t738 = extract<15:8>(v8297)
  t739 = extract<63:56>(v8565)
  t740 = extract<55:48>(v8565)
  t741 = extract<47:40>(v8565)
  t742 = extract<39:32>(v8565)
  t743 = extract<31:24>(v8565)
  t744 = extract<23:16>(v8565)
  t745 = extract<15:8>(v8565)
  t746 = extract<63:56>(v8462)
  t747 = extract<55:48>(v8462)
  t748 = extract<47:40>(v8462)
  t749 = extract<39:32>(v8462)
  t750 = extract<31:24>(v8462)
  t751 = extract<23:16>(v8462)
  t752 = extract<15:8>(v8462)
  t753 = extract<63:56>(v8720)
  t754 = extract<55:48>(v8720)
  t755 = extract<47:40>(v8720)
  t756 = extract<39:32>(v8720)
  t757 = extract<31:24>(v8720)
  t758 = extract<23:16>(v8720)
  t759 = extract<15:8>(v8720)
  t760 = extract<63:56>(v8834)
  t761 = extract<55:48>(v8834)
  t762 = extract<47:40>(v8834)
  t763 = extract<39:32>(v8834)
  t764 = ((~(v4061) | 0x1) & ((((v8651 == 0) ? 0x1 : 0x0) | 0x1) & 0x1))
  t765 = zext<?>(v9279)
  t766 = (((v8589 == 0) ? 0x1 : 0x0) | 0x1)
  t767 = zext<?>(v9283)
  t768 = (v9284 & v9280)
  t769 = extract<63:56>(v9308)
  t770 = extract<55:48>(v9308)
  t771 = extract<47:40>(v9308)
  t772 = extract<39:32>(v9308)
  t773 = extract<31:24>(v9308)
  t774 = extract<23:16>(v9308)
  t775 = extract<15:8>(v9308)
  t776 = extract<63:56>(v9442)
  t777 = extract<55:48>(v9442)
  t778 = extract<47:40>(v9442)
  t779 = extract<39:32>(v9442)
  t780 = extract<31:24>(v9442)
  t781 = extract<23:16>(v9442)
  t782 = extract<15:8>(v9442)
  t783 = extract<63:56>(v9625)
  t784 = extract<55:48>(v9625)
  t785 = extract<47:40>(v9625)
  t786 = extract<39:32>(v9625)
  t787 = extract<31:24>(v9625)
  t788 = extract<23:16>(v9625)
  t789 = extract<15:8>(v9625)
  t790 = extract<63:56>(v9722)
  t791 = extract<55:48>(v9722)
  t792 = extract<47:40>(v9722)
  t793 = extract<39:32>(v9722)
  t794 = extract<63:56>(v9930)
  t795 = extract<55:48>(v9930)
  t796 = extract<47:40>(v9930)
  t797 = extract<39:32>(v9930)
  t798 = extract<31:24>(v9930)
  t799 = extract<23:16>(v9930)
  t800 = extract<15:8>(v9930)
  t801 = extract<63:56>(v9938)
  t802 = extract<55:48>(v9938)
  t803 = extract<47:40>(v9938)
  t804 = extract<39:32>(v9938)
  t805 = extract<31:24>(v9938)
  t806 = extract<23:16>(v9938)
  t807 = extract<15:8>(v9938)
  t808 = extract<63:56>(v9970)
  t809 = extract<55:48>(v9970)
  t810 = extract<47:40>(v9970)
  t811 = extract<39:32>(v9970)
  t812 = extract<31:24>(v9970)
  t813 = extract<23:16>(v9970)
  t814 = extract<15:8>(v9970)
  t815 = extract<63:56>(v9968)
  t816 = extract<55:48>(v9968)
  t817 = extract<47:40>(v9968)
  t818 = extract<39:32>(v9968)
  t819 = extract<31:24>(v9968)
  t820 = extract<23:16>(v9968)
  t821 = extract<15:8>(v9968)
  t822 = extract<31:0>(v10122)
  t823 = (v10129 & 0x7f)
  t824 = extract<7:0>(v10140)
  t825 = (0x2 * extract<7:0>(v10140))
  t826 = (0x3 * extract<7:0>(v10140))
  t827 = (0x4 * extract<7:0>(v10140))
  t828 = (0x5 * extract<7:0>(v10140))
  t829 = (0x6 * extract<7:0>(v10140))
  t830 = (0x7 * extract<7:0>(v10140))
  t831 = (0x8 * extract<7:0>(v10140))
  t832 = (0x9 * extract<7:0>(v10140))
  t833 = (0xa * extract<7:0>(v10140))
  t834 = (0xb * extract<7:0>(v10140))
  t835 = (0xc * extract<7:0>(v10140))
  t836 = (0xd * extract<7:0>(v10140))
  t837 = (0xe * extract<7:0>(v10140))
  t838 = (0xf * extract<7:0>(v10140))
  t839 = (0x10 * extract<7:0>(v10140))
  t840 = (0x11 * extract<7:0>(v10140))
  t841 = (0x12 * extract<7:0>(v10140))
  t842 = (0x13 * extract<7:0>(v10140))
  t843 = (0x14 * extract<7:0>(v10140))
  t844 = (0x15 * extract<7:0>(v10140))
  t845 = (0x16 * extract<7:0>(v10140))
  t846 = (0x17 * extract<7:0>(v10140))
  t847 = (0x18 * extract<7:0>(v10140))
  t848 = (0x19 * extract<7:0>(v10140))
  t849 = (0x1a * extract<7:0>(v10140))
  t850 = (0x1b * extract<7:0>(v10140))
  t851 = (0x1c * extract<7:0>(v10140))
  t852 = (0x1d * extract<7:0>(v10140))
  t853 = (0x1e * extract<7:0>(v10140))
  t854 = (0x1f * extract<7:0>(v10140))
  t855 = (0x20 * extract<7:0>(v10140))
  t856 = (0x21 * extract<7:0>(v10140))
  t857 = (0x22 * extract<7:0>(v10140))
  t858 = (0x23 * extract<7:0>(v10140))
  t859 = (0x24 * extract<7:0>(v10140))
  t860 = (0x25 * extract<7:0>(v10140))
  t861 = (0x26 * extract<7:0>(v10140))
  t862 = (0x27 * extract<7:0>(v10140))
  t863 = (0x28 * extract<7:0>(v10140))
  t864 = (0x29 * extract<7:0>(v10140))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141abc106: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c99e14: mov rbp, rsp
    rbp = v2770;

    // 0x141c99e1e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141c99e29: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141c99e32: mov r9, qword ptr [r12 + 0x30]
    r9 = v2050;

    // 0x141c99e47: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x141c99e56: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141c99e99: mov rcx, rdx
    rcx = v2901;

    // 0x141c99e9c: mov r10, rdx
    r10 = v2901;

    // 0x141c99e9f: sub rcx, rsi
    rcx = t1;

    // 0x141c99ea2: sub rcx, rax
    rcx = t2;

    // 0x141c99eaf: add rdx, rcx
    rdx = t3;

    // 0x141c99eb2: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141c99ebe: mov r11, rdi
    r11 = v2899;

    // 0x141c99ec5: add rax, rsi
    rax = t4;

    // 0x141c99ec8: add rax, rdx
    rax = v2952;

    // 0x141c99ed9: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141c99ee8: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141c99ef7: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141c99f06: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141c99f15: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141c99f24: mov edx, dword ptr [r12 + 0x150]
    rdx = t5;

    // 0x141c99f33: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141c99f5d: mov rax, r10
    rax = v2905;

    // 0x141c99f82: add r13, rcx
    r13 = v3136;

    // 0x141c99fea: imul r10, r9
    r10 = t6;

    // 0x141c99fee: mov rax, r10
    rax = v3284;

    // 0x141c99ff1: shr rax, 0x30
    rax = t7;

    // 0x141c99fff: imul rdx, rdi
    rdx = t8;

    // 0x141c9a003: mov r12, rdx
    r12 = v3299;

    // 0x141c9a006: shr r12, 0x30
    r12 = t9;

    // 0x141c9a00e: mov rsi, rdx
    rsi = v3299;

    // 0x141c9a011: shr rsi, 0x18
    rsi = t10;

    // 0x141c9a01b: mov ecx, esi
    rcx = t11;

    // 0x141c9a021: and ecx, r15d
    rcx = t12;

    // 0x141c9a027: mov ecx, edx
    rcx = t13;

    // 0x141c9a029: and ecx, r15d
    rcx = t14;

    // 0x141c9a02f: mov ecx, edx
    rcx = t15;

    // 0x141c9a031: mov r11, rdx
    r11 = v3299;

    // 0x141c9a034: neg ecx
    rcx = t16;

    // 0x141c9a03e: setne dil
    rdi = t17;

    // 0x141c9a042: lea edx, [rsi + rdi]
    rdx = t18;

    // 0x141c9a045: mov ecx, edx
    rcx = t18;

    // 0x141c9a047: neg ecx
    rcx = t19;

    // 0x141c9a053: setne bl
    rbx = t20;

    // 0x141c9a056: sete sil
    rsi = t21;

    // 0x141c9a05a: and esi, edi
    rsi = t22;

    // 0x141c9a05c: or esi, ebx
    rsi = t23;

    // 0x141c9a05e: mov rcx, r10
    rcx = v3284;

    // 0x141c9a061: shr rcx, 0x18
    rcx = t24;

    // 0x141c9a065: mov ebx, ecx
    rbx = t25;

    // 0x141c9a067: and ebx, r15d
    rbx = t26;

    // 0x141c9a06a: mov r8d, r10d
    r8 = t27;

    // 0x141c9a06d: and r8d, r15d
    r8 = t28;

    // 0x141c9a070: mov r9d, r10d
    r9 = t29;

    // 0x141c9a07a: sub r9d, r11d
    r9 = t30;

    // 0x141c9a07d: mov rdi, r11
    rdi = v3384;

    // 0x141c9a084: and r9d, r15d
    r9 = t31;

    // 0x141c9a08d: seta r11b
    r11 = t32;

    // 0x141c9a091: mov r8d, r11d
    r8 = t33;

    // 0x141c9a094: sub r8d, edx
    r8 = t34;

    // 0x141c9a097: add ecx, r8d
    rcx = t35;

    // 0x141c9a09a: mov edx, ecx
    rdx = t35;

    // 0x141c9a09c: and edx, r15d
    rdx = t36;

    // 0x141c9a0a4: seta r15b
    r15 = t37;

    // 0x141c9a0b1: sete bl
    rbx = t38;

    // 0x141c9a0b4: and ebx, r11d
    rbx = t39;

    // 0x141c9a0b7: or ebx, r15d
    rbx = t40;

    // 0x141c9a0ba: add ebx, eax
    rbx = t41;

    // 0x141c9a0bc: add esi, r12d
    rsi = t42;

    // 0x141c9a0bf: sub ebx, esi
    rbx = t43;

    // 0x141c9a0c1: shr rdi, 0x3f
    rdi = t44;

    // 0x141c9a0c5: mov rsi, r10
    rsi = v3284;

    // 0x141c9a0c8: shr rsi, 0x3f
    rsi = t45;

    // 0x141c9a0cc: mov r8d, esi
    r8 = t46;

    // 0x141c9a0cf: xor r8d, edi
    r8 = t47;

    // 0x141c9a0d2: shl rcx, 0x18
    rcx = t48;

    // 0x141c9a0d6: or r9, rcx
    r9 = t49;

    // 0x141c9a0d9: movzx edx, bx
    rdx = t50;

    // 0x141c9a0dc: shl rbx, 0x30
    rbx = t51;

    // 0x141c9a0ea: and r9, r10
    r9 = t52;

    // 0x141c9a0ed: or r9, rbx
    r9 = t53;

    // 0x141c9a0f0: shr edx, 0xf
    rdx = t54;

    // 0x141c9a0f3: mov ebx, esi
    rbx = t55;

    // 0x141c9a0f5: xor bl, dl
    rbx = t56;

    // 0x141c9a0f7: and bl, r8b
    rbx = t57;

    // 0x141c9a104: mov r15, r9
    r15 = v3726;

    // 0x141c9a107: xor r15, r11
    r15 = t58;

    // 0x141c9a10a: imul r15, r11
    r15 = t59;

    // 0x141c9a10e: mov rcx, r15
    rcx = v3769;

    // 0x141c9a111: shr rcx, 0x3c
    rcx = t60;

    // 0x141c9a115: mov rax, r15
    rax = v3769;

    // 0x141c9a118: shr rax, 0x20
    rax = t61;

    // 0x141c9a11c: shr rax, cl
    rax = t62;

    // 0x141c9a11f: xor bl, dl
    rbx = t63;

    // 0x141c9a121: xor rax, r15
    rax = t64;

    // 0x141c9a124: imul rax, r11
    rax = t65;

    // 0x141c9a132: mov r15, r9
    r15 = v3726;

    // 0x141c9a135: xor r15, r11
    r15 = t66;

    // 0x141c9a138: imul r15, r11
    r15 = t67;

    // 0x141c9a13c: mov rcx, r15
    rcx = v3827;

    // 0x141c9a13f: shr rcx, 0x3c
    rcx = t68;

    // 0x141c9a143: mov rdx, r15
    rdx = v3827;

    // 0x141c9a146: shr rdx, 0x20
    rdx = t69;

    // 0x141c9a14a: shr rdx, cl
    rdx = t70;

    // 0x141c9a14d: xor rdx, r15
    rdx = t71;

    // 0x141c9a150: imul rdx, r11
    rdx = t72;

    // 0x141c9a154: xor rax, rdx
    rax = t73;

    // 0x141c9a161: xor r11, rax
    r11 = t74;

    // 0x141c9a16e: mov rdi, r9
    rdi = v3726;

    // 0x141c9a171: xor rdi, rax
    rdi = t75;

    // 0x141c9a174: imul rdi, rax
    rdi = t76;

    // 0x141c9a178: mov rcx, rdi
    rcx = v3894;

    // 0x141c9a17b: shr rcx, 0x3c
    rcx = t77;

    // 0x141c9a17f: mov r15, rdi
    r15 = v3894;

    // 0x141c9a182: shr r15, 0x20
    r15 = t78;

    // 0x141c9a186: shr r15, cl
    r15 = t79;

    // 0x141c9a189: xor r15, rdi
    r15 = t80;

    // 0x141c9a18c: imul r15, rax
    r15 = t81;

    // 0x141c9a190: xor r15, rdx
    r15 = t82;

    // 0x141c9a19d: xor rax, r15
    rax = t83;

    // 0x141c9a1aa: xor r9, rdi
    r9 = t84;

    // 0x141c9a1ad: imul r9, rdi
    r9 = t85;

    // 0x141c9a1b1: mov rcx, r9
    rcx = v3959;

    // 0x141c9a1b4: shr rcx, 0x3c
    rcx = t86;

    // 0x141c9a1b8: mov r15, r9
    r15 = v3959;

    // 0x141c9a1bb: shr r15, 0x20
    r15 = t87;

    // 0x141c9a1bf: shr r15, cl
    r15 = t88;

    // 0x141c9a1c2: or rax, r11
    rax = t89;

    // 0x141c9a1c5: xor r15, r9
    r15 = t90;

    // 0x141c9a1c8: imul r15, rdi
    r15 = t91;

    // 0x141c9a1cc: xor r15, rdx
    r15 = t92;

    // 0x141c9a1d9: xor rcx, r15
    rcx = t93;

    // 0x141c9a1dc: or rcx, rax
    rcx = t94;

    // 0x141c9a1df: not bl
    rbx = t95;

    // 0x141c9a1e1: setne al
    rax = t96;

    // 0x141c9a1e4: and al, bl
    rax = t97;

    // 0x141c9a1e6: xor sil, al
    rsi = t98;

    // 0x141c9a1e9: and sil, r8b
    rsi = t99;

    // 0x141c9a1ec: xor sil, al
    rsi = t100;

    // 0x141c9a1ef: movzx eax, sil
    rax = t101;

    // 0x141c9a1f3: mov r11, qword ptr [rbp - 0x38]
    r11 = v3263;

    // 0x141c9a1f7: imul r11, rax
    r11 = t102;

    // 0x141c9a1fb: mov r15, rax
    r15 = v4063;

    // 0x141c9a20c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2857;

    // 0x141c9a237: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3193;

    // 0x141c9a25d: sub r14, r11
    r14 = t103;

    // 0x141c9a263: imul r14, rax
    r14 = v4180;

    // 0x141c9a267: mov r9, rax
    r9 = v4188;

    // 0x141c9a26e: add r11, rcx
    r11 = t104;

    // 0x141c9a271: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3011;

    // 0x141c9a286: mov rsi, rdi
    rsi = v4215;

    // 0x141c9a289: mov r8, rdi
    r8 = v4215;

    // 0x141c9a29f: or rax, rsi
    rax = v4230;

    // 0x141c9a2a4: mov rsi, r8
    rsi = v4239;

    // 0x141c9a2bf: or rax, rdx
    rax = v4332;

    // 0x141c9a2c5: imul rcx, r15
    rcx = t105;

    // 0x141c9a2d3: add rax, rcx
    rax = t106;

    // 0x141c9a2da: sub r15, rcx
    r15 = t107;

    // 0x141c9a2dd: imul r15, r9
    r15 = v4387;

    // 0x141c9a4af: imul eax, dword ptr [rbp - 0x68]
    rax = t108;

    // 0x141c9a4b3: add eax, r12d
    rax = t108;

    // 0x141c9a4b6: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4368;

    // 0x141c9a4c8: mov r11, qword ptr [rbp - 0x70]
    r11 = v2857;

    // 0x141c9a4cf: mov r8, qword ptr [rbp - 0x18]
    r8 = v3095;

    // 0x141c9a4e3: imul rdi, qword ptr [rbp - 0x20]
    rdi = v5178;

    // 0x141c9a4f9: mov rax, qword ptr [rdi + rax]
    rax = t109;

    // 0x141c9a504: mov r12, r15
    r12 = v5210;

    // 0x141c9a511: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3384;

    // 0x141c9a515: lea r9d, [rax + rdi]
    r9 = t110;

    // 0x141c9a519: and r9d, r13d
    r9 = t111;

    // 0x141c9a51c: mov rdi, rax
    rdi = v5208;

    // 0x141c9a51f: mov r8, rax
    r8 = v5208;

    // 0x141c9a529: shr rdi, 0x18
    rdi = t112;

    // 0x141c9a533: seta al
    rax = t113;

    // 0x141c9a536: add edi, eax
    rdi = t114;

    // 0x141c9a538: mov r10, qword ptr [rbp - 0x50]
    r10 = v3325;

    // 0x141c9a53c: add r10d, edi
    r10 = t115;

    // 0x141c9a53f: and r13d, r10d
    r13 = t116;

    // 0x141c9a542: shl r10, 0x18
    r10 = t117;

    // 0x141c9a546: or r9, r10
    r9 = t118;

    // 0x141c9a549: shr r8, 0x30
    r8 = t119;

    // 0x141c9a54d: add r8d, dword ptr [rbp - 0x48]
    r8 = t120;

    // 0x141c9a557: seta bl
    rbx = t121;

    // 0x141c9a563: sete r10b
    r10 = t122;

    // 0x141c9a567: and r10d, eax
    r10 = t123;

    // 0x141c9a56a: or r10d, ebx
    r10 = t124;

    // 0x141c9a56d: add r10d, r8d
    r10 = t125;

    // 0x141c9a57a: and r9, rax
    r9 = t126;

    // 0x141c9a57d: shl r10, 0x30
    r10 = t127;

    // 0x141c9a581: sub r9, r15
    r9 = t128;

    // 0x141c9a584: mov r13, r15
    r13 = v5210;

    // 0x141c9a587: add r9, r10
    r9 = t129;

    // 0x141c9a597: mov r8, qword ptr [rbp - 0x80]
    r8 = v2831;

    // 0x141c9a5a1: mov r10, qword ptr [rbp - 0x68]
    r10 = v4063;

    // 0x141c9a5a5: imul r9, r10
    r9 = t130;

    // 0x141c9a5a9: add r9, r12
    r9 = t131;

    // 0x141c9a5ac: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2899;

    // 0x141c9a5b4: sub r8, r9
    r8 = v5445;

    // 0x141c9a5df: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4117;

    // 0x141c9a5e7: mov r15, r14
    r15 = v5214;

    // 0x141c9a5ea: add r9, r14
    r9 = v5214;

    // 0x141c9a5f1: mov r14, rcx
    r14 = v5559;

    // 0x141c9a605: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2933;

    // 0x141c9a63a: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2844;

    // 0x141c9a641: add rcx, rdx
    rcx = t132;

    // 0x141c9a644: add rcx, rax
    rcx = t133;

    // 0x141c9a64b: mov rdx, r14
    rdx = v5587;

    // 0x141c9a64e: mov rdi, qword ptr [rcx + r15]
    rdi = t134;

    // 0x141c9a652: imul r13, r10
    r13 = t135;

    // 0x141c9a656: add r12, r13
    r12 = t136;

    // 0x141c9a65d: lea ecx, [rdi + 0xc]
    rcx = t137;

    // 0x141c9a660: and ecx, 0x7fffff
    rcx = t138;

    // 0x141c9a666: mov rsi, rdi
    rsi = v5684;

    // 0x141c9a669: mov r9, rdi
    r9 = v5684;

    // 0x141c9a66c: shr rsi, 0x17
    rsi = t139;

    // 0x141c9a675: setb dil
    rdi = t140;

    // 0x141c9a679: add esi, edi
    rsi = t141;

    // 0x141c9a67b: mov r8, rsi
    r8 = v5742;

    // 0x141c9a67e: shl r8, 0x17
    r8 = t142;

    // 0x141c9a682: or rcx, r8
    rcx = t143;

    // 0x141c9a685: mov r8, r9
    r8 = v5715;

    // 0x141c9a688: mov r14, r9
    r14 = v5715;

    // 0x141c9a68b: shr r8, 0x2e
    r8 = t144;

    // 0x141c9a698: sete r9b
    r9 = t145;

    // 0x141c9a69c: and r9d, edi
    r9 = t146;

    // 0x141c9a69f: add r9d, r8d
    r9 = t147;

    // 0x141c9a6ac: and r8, rcx
    r8 = t148;

    // 0x141c9a6af: shl r9, 0x2e
    r9 = t149;

    // 0x141c9a6b3: or r8, r9
    r8 = t150;

    // 0x141c9a6c0: mov rsi, r14
    rsi = v5768;

    // 0x141c9a6c3: xor rsi, r9
    rsi = t151;

    // 0x141c9a6c6: imul rsi, r9
    rsi = t152;

    // 0x141c9a6ca: mov rcx, rsi
    rcx = v5844;

    // 0x141c9a6cd: shr rcx, 0x3c
    rcx = t153;

    // 0x141c9a6d1: mov rdi, rsi
    rdi = v5844;

    // 0x141c9a6d4: shr rdi, 0x20
    rdi = t154;

    // 0x141c9a6d8: shr rdi, cl
    rdi = t155;

    // 0x141c9a6db: xor rdi, rsi
    rdi = t156;

    // 0x141c9a6e8: mov rbx, r14
    rbx = v5768;

    // 0x141c9a6eb: xor rbx, r11
    rbx = t157;

    // 0x141c9a6ee: imul rbx, r11
    rbx = t158;

    // 0x141c9a6f2: mov rcx, rbx
    rcx = v5891;

    // 0x141c9a6f5: shr rcx, 0x3c
    rcx = t159;

    // 0x141c9a6f9: mov rsi, rbx
    rsi = v5891;

    // 0x141c9a6fc: shr rsi, 0x20
    rsi = t160;

    // 0x141c9a700: shr rsi, cl
    rsi = t161;

    // 0x141c9a703: imul rdi, r9
    rdi = t162;

    // 0x141c9a707: xor rsi, rbx
    rsi = t163;

    // 0x141c9a70a: imul rsi, r11
    rsi = t164;

    // 0x141c9a70e: xor rdi, rsi
    rdi = t165;

    // 0x141c9a71b: mov r11, r14
    r11 = v5768;

    // 0x141c9a722: xor r11, r9
    r11 = t166;

    // 0x141c9a725: imul r11, r9
    r11 = t167;

    // 0x141c9a729: mov rcx, r11
    rcx = v5964;

    // 0x141c9a72c: shr rcx, 0x3c
    rcx = t168;

    // 0x141c9a730: mov rbx, r11
    rbx = v5964;

    // 0x141c9a733: shr rbx, 0x20
    rbx = t169;

    // 0x141c9a737: shr rbx, cl
    rbx = t170;

    // 0x141c9a744: xor rcx, rdi
    rcx = t171;

    // 0x141c9a747: xor rbx, r11
    rbx = t172;

    // 0x141c9a74a: imul rbx, r9
    rbx = t173;

    // 0x141c9a74e: xor rbx, rsi
    rbx = t174;

    // 0x141c9a762: xor r9, rbx
    r9 = t175;

    // 0x141c9a765: mov rdi, r8
    rdi = v5826;

    // 0x141c9a768: sub rdi, r15
    rdi = t176;

    // 0x141c9a76d: or r9, rcx
    r9 = t177;

    // 0x141c9a770: sete bl
    rbx = t178;

    // 0x141c9a77d: mov r11, r14
    r11 = v5768;

    // 0x141c9a780: xor r11, r9
    r11 = t179;

    // 0x141c9a783: imul r11, r9
    r11 = t180;

    // 0x141c9a787: mov rcx, r11
    rcx = v6077;

    // 0x141c9a78a: shr rcx, 0x3c
    rcx = t181;

    // 0x141c9a78e: mov r14, r11
    r14 = v6077;

    // 0x141c9a791: shr r14, 0x20
    r14 = t182;

    // 0x141c9a795: shr r14, cl
    r14 = t183;

    // 0x141c9a798: xor r14, r11
    r14 = t184;

    // 0x141c9a79b: imul r14, r9
    r14 = t185;

    // 0x141c9a79f: xor r14, rsi
    r14 = t186;

    // 0x141c9a7b5: sete r9b
    r9 = t187;

    // 0x141c9a7b9: and r9d, ebx
    r9 = t188;

    // 0x141c9a7c7: mov rcx, rsi
    rcx = v6157;

    // 0x141c9a7ca: sub rcx, r8
    rcx = t189;

    // 0x141c9a7cd: imul rcx, r9
    rcx = t190;

    // 0x141c9a7d1: add rcx, rdi
    rcx = t191;

    // 0x141c9a7d4: sub rcx, r12
    rcx = v6173;

    // 0x141c9a7d7: lea rdi, [r12 + r15]
    rdi = v5573;

    // 0x141c9a7db: mov r12, rdx
    r12 = v5682;

    // 0x141c9a7e2: mov r8d, dword ptr [rcx + rdi]
    r8 = t192;

    // 0x141c9a7e9: sub r15, r13
    r15 = t193;

    // 0x141c9a7ec: imul r15, qword ptr [rbp - 0x20]
    r15 = v6208;

    // 0x141c9a7f1: lea ecx, [r8 + 1]
    rcx = t194;

    // 0x141c9a7f5: mov edi, ecx
    rdi = t194;

    // 0x141c9a7fc: and edi, edx
    rdi = t195;

    // 0x141c9a7fe: mov esi, r8d
    rsi = t192;

    // 0x141c9a808: shr esi, 0xf
    rsi = t196;

    // 0x141c9a80f: adc si, 0
    rsi = t197;

    // 0x141c9a813: or ecx, esi
    rcx = t198;

    // 0x141c9a815: shl esi, 0xf
    rsi = t199;

    // 0x141c9a818: or esi, edi
    rsi = t200;

    // 0x141c9a81a: and ecx, edx
    rcx = t201;

    // 0x141c9a81c: mov edi, r8d
    rdi = t192;

    // 0x141c9a81f: shr edi, 0x1e
    rdi = t202;

    // 0x141c9a826: adc dil, 0
    rdi = t203;

    // 0x141c9a82f: and esi, ecx
    rsi = t204;

    // 0x141c9a831: movzx ecx, dil
    rcx = t205;

    // 0x141c9a835: shl ecx, 0x1e
    rcx = t206;

    // 0x141c9a838: or esi, ecx
    rsi = t207;

    // 0x141c9a83e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5641;

    // 0x141c9a853: mov r10, qword ptr [rbp - 0x70]
    r10 = v2857;

    // 0x141c9a864: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3011;

    // 0x141c9a86b: mov r11, rsi
    r11 = v6402;

    // 0x141c9a86e: xor r11, r9
    r11 = v6400;

    // 0x141c9a875: mov rcx, r11
    rcx = v6413;

    // 0x141c9a87c: mov rdi, r11
    rdi = v6413;

    // 0x141c9a8b2: mov r9, rsi
    r9 = v6402;

    // 0x141c9a8b5: xor r9, rax
    r9 = v6482;

    // 0x141c9a8bc: mov rcx, r9
    rcx = v6493;

    // 0x141c9a8c3: mov r11, r9
    r11 = v6493;

    // 0x141c9a8e1: mov r14, rsi
    r14 = v6402;

    // 0x141c9a8e4: xor r14, rbx
    r14 = v6540;

    // 0x141c9a8eb: mov rcx, r14
    rcx = v6551;

    // 0x141c9a8f2: mov r9, r14
    r9 = v6551;

    // 0x141c9a91d: mov rbx, rsi
    rbx = v6402;

    // 0x141c9a920: xor rbx, r11
    rbx = v6608;

    // 0x141c9a927: mov rcx, rbx
    rcx = v6619;

    // 0x141c9a92e: mov r14, rbx
    r14 = v6619;

    // 0x141c9a935: shr r14, cl
    r14 = v6634;

    // 0x141c9a984: mov r11, rsi
    r11 = v6402;

    // 0x141c9a987: xor r11, r9
    r11 = v6737;

    // 0x141c9a98e: mov rcx, r11
    rcx = v6748;

    // 0x141c9a995: mov r14, r11
    r14 = v6748;

    // 0x141c9a9c7: mov rdx, rax
    rdx = v6819;

    // 0x141c9a9d8: mov rax, qword ptr [rbp - 0x60]
    rax = v3384;

    // 0x141c9a9dc: mov rbx, rax
    rbx = v6841;

    // 0x141c9a9df: xor rbx, r11
    rbx = t208;

    // 0x141c9a9e2: imul rbx, r11
    rbx = t209;

    // 0x141c9a9e6: mov rcx, rbx
    rcx = v6852;

    // 0x141c9a9e9: shr rcx, 0x3c
    rcx = t210;

    // 0x141c9a9ed: mov r9, rbx
    r9 = v6852;

    // 0x141c9a9f0: shr r9, 0x20
    r9 = t211;

    // 0x141c9a9f4: shr r9, cl
    r9 = t212;

    // 0x141c9aa01: mov r12, rax
    r12 = v6841;

    // 0x141c9aa04: xor r12, r14
    r12 = t213;

    // 0x141c9aa07: imul r12, r14
    r12 = t214;

    // 0x141c9aa0b: mov rcx, r12
    rcx = v6892;

    // 0x141c9aa0e: shr rcx, 0x3c
    rcx = t215;

    // 0x141c9aa12: mov rdi, r12
    rdi = v6892;

    // 0x141c9aa15: shr rdi, 0x20
    rdi = t216;

    // 0x141c9aa19: shr rdi, cl
    rdi = t217;

    // 0x141c9aa1c: xor r9, rbx
    r9 = t218;

    // 0x141c9aa1f: imul r9, r11
    r9 = t219;

    // 0x141c9aa23: xor rdi, r12
    rdi = t220;

    // 0x141c9aa26: imul rdi, r14
    rdi = t221;

    // 0x141c9aa2a: xor r9, rdi
    r9 = t222;

    // 0x141c9aa37: xor r11, r9
    r11 = t223;

    // 0x141c9aa44: mov rbx, rax
    rbx = v6841;

    // 0x141c9aa47: xor rbx, r9
    rbx = t224;

    // 0x141c9aa4a: imul rbx, r9
    rbx = t225;

    // 0x141c9aa4e: mov rcx, rbx
    rcx = v6970;

    // 0x141c9aa51: shr rcx, 0x3c
    rcx = t226;

    // 0x141c9aa55: mov r14, rbx
    r14 = v6970;

    // 0x141c9aa58: shr r14, 0x20
    r14 = t227;

    // 0x141c9aa5c: shr r14, cl
    r14 = t228;

    // 0x141c9aa5f: xor r14, rbx
    r14 = t229;

    // 0x141c9aa62: imul r14, r9
    r14 = t230;

    // 0x141c9aa66: xor r14, rdi
    r14 = t231;

    // 0x141c9aa73: xor rbx, r14
    rbx = t232;

    // 0x141c9aa7d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2899;

    // 0x141c9aa91: sub r9, r8
    r9 = v7052;

    // 0x141c9aa98: or rbx, r11
    rbx = t233;

    // 0x141c9aaa2: sete bl
    rbx = t234;

    // 0x141c9aaaf: mov r14, rax
    r14 = v6841;

    // 0x141c9aab2: xor r14, r11
    r14 = t235;

    // 0x141c9aab5: imul r14, r11
    r14 = t236;

    // 0x141c9aab9: mov rcx, r14
    rcx = v7097;

    // 0x141c9aabc: shr rcx, 0x3c
    rcx = t237;

    // 0x141c9aac0: mov r12, r14
    r12 = v7097;

    // 0x141c9aac3: shr r12, 0x20
    r12 = t238;

    // 0x141c9aac7: shr r12, cl
    r12 = t239;

    // 0x141c9aad1: add rcx, r13
    rcx = t240;

    // 0x141c9aadb: xor r12, r14
    r12 = t241;

    // 0x141c9aade: imul r12, r11
    r12 = t242;

    // 0x141c9aae2: and bl, sil
    rbx = t243;

    // 0x141c9aae5: mov r11, rsi
    r11 = v7032;

    // 0x141c9aae8: xor r12, rdi
    r12 = t244;

    // 0x141c9aaf5: xor rcx, r12
    rcx = t245;

    // 0x141c9ab04: sete dl
    rdx = t246;

    // 0x141c9ab0c: mov rbx, rdx
    rbx = v7200;

    // 0x141c9ab1d: mov rsi, rax
    rsi = v6841;

    // 0x141c9ab20: xor rsi, rdx
    rsi = t247;

    // 0x141c9ab23: imul rsi, rdx
    rsi = t248;

    // 0x141c9ab27: mov rcx, rsi
    rcx = v7231;

    // 0x141c9ab2a: shr rcx, 0x3c
    rcx = t249;

    // 0x141c9ab2e: mov rax, rsi
    rax = v7231;

    // 0x141c9ab31: shr rax, 0x20
    rax = t250;

    // 0x141c9ab35: shr rax, cl
    rax = t251;

    // 0x141c9ab38: xor rax, rsi
    rax = t252;

    // 0x141c9ab3b: imul rax, rdx
    rax = t253;

    // 0x141c9ab3f: xor rax, rdi
    rax = t254;

    // 0x141c9ab49: add r9, r8
    r9 = v7026;

    // 0x141c9ab4c: mov rcx, rax
    rcx = v7271;

    // 0x141c9ab4f: sub rcx, r9
    rcx = v7297;

    // 0x141c9ab5c: add r10, rcx
    r10 = t255;

    // 0x141c9ab63: add r10, r9
    r10 = v7289;

    // 0x141c9ab70: sub rsi, r10
    rsi = v7329;

    // 0x141c9ab81: mov rax, qword ptr [rbp - 0x40]
    rax = v5768;

    // 0x141c9ab85: mov rbx, rax
    rbx = v7348;

    // 0x141c9ab88: xor rbx, rdi
    rbx = t256;

    // 0x141c9ab8b: imul rbx, rdi
    rbx = t257;

    // 0x141c9ab8f: mov rcx, rbx
    rcx = v7359;

    // 0x141c9ab92: shr rcx, 0x3c
    rcx = t258;

    // 0x141c9ab96: mov r9, rbx
    r9 = v7359;

    // 0x141c9ab99: shr r9, 0x20
    r9 = t259;

    // 0x141c9ab9d: shr r9, cl
    r9 = t260;

    // 0x141c9abb6: sub r13, r10
    r13 = v7405;

    // 0x141c9abb9: sub r13, rsi
    r13 = v7407;

    // 0x141c9abbc: xor r9, rbx
    r9 = t261;

    // 0x141c9abbf: imul r9, rdi
    r9 = t262;

    // 0x141c9abcd: mov r14, rax
    r14 = v7348;

    // 0x141c9abd0: mov r12, rax
    r12 = v7348;

    // 0x141c9abd3: xor r14, rbx
    r14 = t263;

    // 0x141c9abd6: imul r14, rbx
    r14 = t264;

    // 0x141c9abda: mov rcx, r14
    rcx = v7447;

    // 0x141c9abdd: shr rcx, 0x3c
    rcx = t265;

    // 0x141c9abe1: mov rdi, r14
    rdi = v7447;

    // 0x141c9abe4: shr rdi, 0x20
    rdi = t266;

    // 0x141c9abe8: shr rdi, cl
    rdi = t267;

    // 0x141c9abeb: xor rdi, r14
    rdi = t268;

    // 0x141c9abee: imul rdi, rbx
    rdi = t269;

    // 0x141c9abf2: xor r9, rdi
    r9 = t270;

    // 0x141c9abff: xor rax, r9
    rax = t271;

    // 0x141c9ac02: mov rdx, rax
    rdx = v7496;

    // 0x141c9ac16: mov rbx, r12
    rbx = v7438;

    // 0x141c9ac19: xor rbx, r9
    rbx = t272;

    // 0x141c9ac1c: imul rbx, r9
    rbx = t273;

    // 0x141c9ac20: mov rcx, rbx
    rcx = v7527;

    // 0x141c9ac23: shr rcx, 0x3c
    rcx = t274;

    // 0x141c9ac27: mov r14, rbx
    r14 = v7527;

    // 0x141c9ac2a: shr r14, 0x20
    r14 = t275;

    // 0x141c9ac2e: shr r14, cl
    r14 = t276;

    // 0x141c9ac31: xor r14, rbx
    r14 = t277;

    // 0x141c9ac34: imul r14, r9
    r14 = t278;

    // 0x141c9ac38: xor r14, rdi
    r14 = t279;

    // 0x141c9ac45: xor r9, r14
    r9 = t280;

    // 0x141c9ac4f: mov r11, qword ptr [rbp - 0x70]
    r11 = v2857;

    // 0x141c9ac56: mov r8, qword ptr [rbp - 0x38]
    r8 = v4117;

    // 0x141c9ac6b: mov rcx, rdx
    rcx = v7503;

    // 0x141c9ac6e: or rcx, r9
    rcx = t281;

    // 0x141c9ac71: sete bl
    rbx = t282;

    // 0x141c9ac7e: mov rdx, r12
    rdx = v7438;

    // 0x141c9ac81: xor rdx, r14
    rdx = t283;

    // 0x141c9ac84: imul rdx, r14
    rdx = t284;

    // 0x141c9ac88: mov rcx, rdx
    rcx = v7646;

    // 0x141c9ac8b: shr rcx, 0x3c
    rcx = t285;

    // 0x141c9ac8f: mov rax, rdx
    rax = v7646;

    // 0x141c9ac92: shr rax, 0x20
    rax = t286;

    // 0x141c9ac96: shr rax, cl
    rax = t287;

    // 0x141c9ac99: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6353;

    // 0x141c9ac9d: mov r9, qword ptr [rbp - 0x98]
    r9 = v7128;

    // 0x141c9acaf: mov r9, qword ptr [rbp - 0xa0]
    r9 = v6452;

    // 0x141c9acb6: mov r15, qword ptr [rbp - 0x10]
    r15 = v6706;

    // 0x141c9acbe: xor rax, rdx
    rax = t288;

    // 0x141c9acc1: imul rax, r14
    rax = t289;

    // 0x141c9acc5: and bl, r8b
    rbx = t290;

    // 0x141c9acc8: xor rax, rdi
    rax = t291;

    // 0x141c9acd7: xor rdx, rax
    rdx = t292;

    // 0x141c9ace1: sete cl
    rcx = t293;

    // 0x141c9ace9: mov r14, rcx
    r14 = v7759;

    // 0x141c9acfa: mov rdx, r12
    rdx = v7438;

    // 0x141c9acfd: xor rdx, rax
    rdx = t294;

    // 0x141c9ad00: imul rdx, rax
    rdx = t295;

    // 0x141c9ad04: mov rcx, rdx
    rcx = v7790;

    // 0x141c9ad07: shr rcx, 0x3c
    rcx = t296;

    // 0x141c9ad0b: mov r9, rdx
    r9 = v7790;

    // 0x141c9ad0e: shr r9, 0x20
    r9 = t297;

    // 0x141c9ad12: shr r9, cl
    r9 = t298;

    // 0x141c9ad15: xor r9, rdx
    r9 = t299;

    // 0x141c9ad18: imul r9, rax
    r9 = t300;

    // 0x141c9ad1c: xor r9, rdi
    r9 = t301;

    // 0x141c9ad26: mov rax, r9
    rax = v7830;

    // 0x141c9ad29: sub rax, r10
    rax = v7848;

    // 0x141c9ad2c: sub rax, rsi
    rax = v7850;

    // 0x141c9ad2f: sub rax, r13
    rax = v7858;

    // 0x141c9ad3c: mov rdi, r12
    rdi = v7438;

    // 0x141c9ad3f: xor rdi, rdx
    rdi = t302;

    // 0x141c9ad42: imul rdi, rdx
    rdi = t303;

    // 0x141c9ad46: mov rcx, rdi
    rcx = v7885;

    // 0x141c9ad49: shr rcx, 0x3c
    rcx = t304;

    // 0x141c9ad4d: mov rbx, rdi
    rbx = v7885;

    // 0x141c9ad50: shr rbx, 0x20
    rbx = t305;

    // 0x141c9ad54: shr rbx, cl
    rbx = t306;

    // 0x141c9ad61: add rcx, rax
    rcx = t307;

    // 0x141c9ad64: mov r9, qword ptr [rbp - 0x18]
    r9 = v6139;

    // 0x141c9ad6f: xor rbx, rdi
    rbx = t308;

    // 0x141c9ad72: imul rbx, rdx
    rbx = t309;

    // 0x141c9ad76: xor rbx, qword ptr [rbp - 0x128]
    rbx = t310;

    // 0x141c9ad81: sub rbx, r10
    rbx = v7955;

    // 0x141c9ad84: sub rbx, rsi
    rbx = v7966;

    // 0x141c9ad87: sub rbx, r13
    rbx = v7974;

    // 0x141c9ad8a: sub rbx, rcx
    rbx = v7982;

    // 0x141c9ad97: add rax, rbx
    rax = t311;

    // 0x141c9ad9a: add r10, qword ptr [rbp - 0x100]
    r10 = v2792;

    // 0x141c9ada1: add r10, rsi
    r10 = v8008;

    // 0x141c9ada4: add r10, r13
    r10 = v8016;

    // 0x141c9ada7: add r10, rcx
    r10 = v8024;

    // 0x141c9adae: add r10, rax
    r10 = v8032;

    // 0x141c9adb1: mov r14, qword ptr [rbp - 0x28]
    r14 = v2933;

    // 0x141c9adb5: mov rax, r14
    rax = v8052;

    // 0x141c9adb8: mov r15, qword ptr [rbp - 0x80]
    r15 = v2831;

    // 0x141c9addc: mov r11, qword ptr [rbp - 0x78]
    r11 = v2805;

    // 0x141c9ade0: sub r11, r15
    r11 = t312;

    // 0x141c9ade3: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7200;

    // 0x141c9ade7: or rcx, qword ptr [rbp - 0x50]
    rcx = v7034;

    // 0x141c9adeb: mov r12, qword ptr [rbp - 0x90]
    r12 = v2844;

    // 0x141c9adf2: mov r13, qword ptr [rbp - 0x168]
    r13 = v2818;

    // 0x141c9adf9: sub r13, r12
    r13 = t313;

    // 0x141c9adfc: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6819;

    // 0x141c9ae00: mov rax, rdi
    rax = v8124;

    // 0x141c9ae07: lea rbx, [rax + r12]
    rbx = v8112;

    // 0x141c9ae0b: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3284;

    // 0x141c9ae12: sub rdx, rbx
    rdx = t314;

    // 0x141c9ae19: or rcx, rdi
    rcx = v8124;

    // 0x141c9ae1c: mov r9, qword ptr [rbp - 0x30]
    r9 = v7388;

    // 0x141c9ae20: or rcx, r9
    rcx = v8155;

    // 0x141c9ae27: mov rsi, r8
    rsi = v8085;

    // 0x141c9ae2a: sub rsi, rcx
    rsi = v8168;

    // 0x141c9ae2d: sub r11, rcx
    r11 = v8095;

    // 0x141c9ae30: add rcx, r15
    rcx = v8056;

    // 0x141c9ae33: mov rdi, rsi
    rdi = v8170;

    // 0x141c9ae36: mov r15, qword ptr [rbp - 0xd8]
    r15 = v7607;

    // 0x141c9ae41: add rcx, rdi
    rcx = v8186;

    // 0x141c9ae44: sub r11, rdi
    r11 = v8178;

    // 0x141c9ae47: sub rsi, rdi
    rsi = v8170;

    // 0x141c9ae4f: add rcx, r11
    rcx = v8202;

    // 0x141c9ae52: sub rsi, r11
    rsi = v8218;

    // 0x141c9ae5a: add rsi, rcx
    rsi = v8230;

    // 0x141c9ae5d: add rbx, rdx
    rbx = v8132;

    // 0x141c9ae60: add rdx, rax
    rdx = v8128;

    // 0x141c9ae63: mov rcx, r14
    rcx = v8052;

    // 0x141c9ae66: mov rax, r14
    rax = v8052;

    // 0x141c9ae69: sub rax, r12
    rax = t315;

    // 0x141c9ae76: mov r11, qword ptr [rbp - 0x70]
    r11 = v2857;

    // 0x141c9ae7d: add rdi, rax
    rdi = t316;

    // 0x141c9ae84: sub r13, rdx
    r13 = v8116;

    // 0x141c9ae87: sub rdi, rdx
    rdi = v8297;

    // 0x141c9ae98: sub r14, rdx
    r14 = v8334;

    // 0x141c9ae9f: add rbx, r13
    rbx = v8258;

    // 0x141c9aea2: sub rdi, r13
    rdi = v8324;

    // 0x141c9aea5: sub r14, r12
    r14 = t317;

    // 0x141c9aea8: sub r14, r13
    r14 = v8366;

    // 0x141c9aeb5: add rdi, rax
    rdi = t318;

    // 0x141c9aeb8: mov r13, rdi
    r13 = v8384;

    // 0x141c9aebb: mov r12, r15
    r12 = v8196;

    // 0x141c9aec2: sub r14, r13
    r14 = v8374;

    // 0x141c9aecf: add rax, r14
    rax = t319;

    // 0x141c9aed2: add rbx, r13
    rbx = v8350;

    // 0x141c9aed5: sub rdi, r13
    rdi = v8384;

    // 0x141c9aed8: mov r9, qword ptr [rbp - 0x10]
    r9 = v7759;

    // 0x141c9aee0: add rbx, rax
    rbx = v8418;

    // 0x141c9aee3: sub rdi, rax
    rdi = v8426;

    // 0x141c9aee6: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7926;

    // 0x141c9aeee: add rdi, rbx
    rdi = v8440;

    // 0x141c9aef1: mov rax, r15
    rax = v8196;

    // 0x141c9af02: mov r15, qword ptr [rbp - 0x28]
    r15 = v2933;

    // 0x141c9af0a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2831;

    // 0x141c9af11: sub rbx, rax
    rbx = v8486;

    // 0x141c9af21: lea rbx, [rax + rdx]
    rbx = v8484;

    // 0x141c9af25: sub r8, rax
    r8 = v8085;

    // 0x141c9af2c: add rbx, r14
    rbx = v8512;

    // 0x141c9af2f: sub r8, r14
    r8 = v8514;

    // 0x141c9af36: add r8, rbx
    r8 = v8526;

    // 0x141c9af39: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7737;

    // 0x141c9af40: or rcx, qword ptr [rbp - 0x108]
    rcx = t320;

    // 0x141c9af47: mov rax, qword ptr [rbp - 0xc0]
    rax = v3024;

    // 0x141c9af4e: sub rax, qword ptr [rbp - 0xe8]
    rax = t321;

    // 0x141c9af5c: or rcx, qword ptr [rbp - 0x110]
    rcx = t322;

    // 0x141c9af63: setne al
    rax = t323;

    // 0x141c9af66: mov rcx, qword ptr [rbp - 0x130]
    rcx = v6797;

    // 0x141c9af74: or al, byte ptr [rbp - 1]
    rax = t324;

    // 0x141c9af94: mov rax, qword ptr [rbp - 0x118]
    rax = v7176;

    // 0x141c9af9b: or rax, qword ptr [rbp - 0x120]
    rax = t325;

    // 0x141c9afb8: mov rax, qword ptr [rbp - 0xe0]
    rax = v2673;

    // 0x141c9afce: setne r14b
    r14 = t326;

    // 0x141c9afd2: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8297;

    // 0x141c9afe0: add rdx, rax
    rdx = t327;

    // 0x141c9affd: sub rax, qword ptr [rbp - 0x90]
    rax = t328;

    // 0x141c9b004: sub rax, r12
    rax = v8760;

    // 0x141c9b011: add rdx, rax
    rdx = t329;

    // 0x141c9b014: mov r12, rdx
    r12 = v8778;

    // 0x141c9b017: mov rax, qword ptr [rbp - 0xa8]
    rax = v3064;

    // 0x141c9b01e: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3051;

    // 0x141c9b025: sub rax, rdx
    rax = t330;

    // 0x141c9b028: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6819;

    // 0x141c9b030: add rax, rdx
    rax = v8790;

    // 0x141c9b03d: imul rsi, qword ptr [rbp - 0x158]
    rsi = t331;

    // 0x141c9b045: sub rsi, rax
    rsi = t332;

    // 0x141c9b048: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7034;

    // 0x141c9b050: add rsi, rax
    rsi = v8806;

    // 0x141c9b05d: add r11, qword ptr [rbp - 0x148]
    r11 = t333;

    // 0x141c9b064: mov rax, qword ptr [rbp - 0x48]
    rax = v7200;

    // 0x141c9b076: sub r9, r11
    r9 = v8858;

    // 0x141c9b079: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7388;

    // 0x141c9b088: mov r8, qword ptr [rbp - 0x98]
    r8 = v7830;

    // 0x141c9b08f: sub r8, r11
    r8 = v8885;

    // 0x141c9b092: sub r8, r9
    r8 = v8887;

    // 0x141c9b09f: add rbx, r8
    rbx = t334;

    // 0x141c9b0ba: lea r8, [r15 + r13]
    r8 = v8919;

    // 0x141c9b0c2: mov rdx, r8
    rdx = v8923;

    // 0x141c9b0d3: mov r9, qword ptr [rbp - 0x58]
    r9 = v6353;

    // 0x141c9b0d7: imul r8, r9
    r8 = t335;

    // 0x141c9b0db: sub r9, rsi
    r9 = t336;

    // 0x141c9b0e2: sub r15, rdx
    r15 = v8915;

    // 0x141c9b0ef: add rdx, r15
    rdx = v8968;

    // 0x141c9b0fa: sub r8, rsi
    r8 = t337;

    // 0x141c9b0fd: sub r8, r9
    r8 = v8993;

    // 0x141c9b104: sub r15, rdx
    r15 = v8960;

    // 0x141c9b111: add r10, r15
    r10 = v9021;

    // 0x141c9b122: or r14b, al
    r14 = t338;

    // 0x141c9b125: and r14b, byte ptr [rbp - 0x78]
    r14 = t339;

    // 0x141c9b129: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4063;

    // 0x141c9b12d: not dl
    rdx = t340;

    // 0x141c9b12f: or dl, al
    rdx = t341;

    // 0x141c9b131: and dl, r14b
    rdx = t342;

    // 0x141c9b134: mov rax, rdx
    rax = v9073;

    // 0x141c9b137: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7759;

    // 0x141c9b14d: mov rdi, qword ptr [rbp - 0x150]
    rdi = v6198;

    // 0x141c9b154: imul rdx, rdi
    rdx = t343;

    // 0x141c9b158: mov r14, rsi
    r14 = v8834;

    // 0x141c9b162: sub rdi, rsi
    rdi = t344;

    // 0x141c9b165: sub rdi, r9
    rdi = v9120;

    // 0x141c9b168: sub rdi, r8
    rdi = v9128;

    // 0x141c9b16b: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v7607;

    // 0x141c9b176: sub rdx, r14
    rdx = t345;

    // 0x141c9b179: sub rdx, r9
    rdx = v9150;

    // 0x141c9b17c: sub rdx, r8
    rdx = v9158;

    // 0x141c9b17f: sub rdx, rdi
    rdx = v9166;

    // 0x141c9b191: sub r15, r10
    r15 = v9013;

    // 0x141c9b19e: add r10, r15
    r10 = v9209;

    // 0x141c9b1a9: sub r15, r10
    r15 = v9201;

    // 0x141c9b1ac: add r13, r15
    r13 = v8919;

    // 0x141c9b1b7: or rcx, rsi
    rcx = v9144;

    // 0x141c9b1ba: or sil, al
    rsi = t346;

    // 0x141c9b1bd: movzx esi, sil
    rsi = t347;

    // 0x141c9b1c1: movzx r14d, byte ptr [rbp - 0x38]
    r14 = t348;

    // 0x141c9b1c6: and r14d, esi
    r14 = t349;

    // 0x141c9b1c9: mov r10, qword ptr [rbp - 0x18]
    r10 = v7926;

    // 0x141c9b1cd: or r14d, r10d
    r14 = t349;

    // 0x141c9b1d0: imul r14, qword ptr [rbp - 0xc0]
    r14 = t350;

    // 0x141c9b1d8: add r14, qword ptr [rbp - 0xe8]
    r14 = t351;

    // 0x141c9b1df: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x141c9b1fc: sub r14, qword ptr [rbp - 0xf0]
    r14 = t352;

    // 0x141c9b20d: add rsi, r14
    rsi = t353;

    // 0x141c9b210: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5768;

    // 0x141c9b214: mov r14, rbx
    r14 = v9356;

    // 0x141c9b217: mov rax, qword ptr [rbp - 0xb8]
    rax = v3011;

    // 0x141c9b21e: sub r14, rax
    r14 = v9358;

    // 0x141c9b225: or rcx, r10
    rcx = v9295;

    // 0x141c9b22c: add rcx, rax
    rcx = v9360;

    // 0x141c9b237: mov rax, qword ptr [rbp - 0x90]
    rax = v2844;

    // 0x141c9b23e: mov r14, qword ptr [rbp - 0x28]
    r14 = v8745;

    // 0x141c9b242: lea rcx, [r14 + rax]
    rcx = v9404;

    // 0x141c9b246: mov rax, qword ptr [rbp - 0x60]
    rax = v8720;

    // 0x141c9b24a: sub rax, r14
    rax = v9410;

    // 0x141c9b24d: mov r14, qword ptr [rbp - 0x48]
    r14 = v9084;

    // 0x141c9b251: add rcx, r14
    rcx = v9408;

    // 0x141c9b254: sub rax, r14
    rax = v9412;

    // 0x141c9b25b: add rax, rcx
    rax = v9422;

    // 0x141c9b266: mov r10, r12
    r10 = v9316;

    // 0x141c9b273: mov rax, rbx
    rax = v9356;

    // 0x141c9b276: mov r14, rbx
    r14 = v9356;

    // 0x141c9b279: xor rax, r13
    rax = t354;

    // 0x141c9b27c: imul rax, r13
    rax = t355;

    // 0x141c9b280: mov rcx, rax
    rcx = v9476;

    // 0x141c9b283: shr rcx, 0x3c
    rcx = t356;

    // 0x141c9b287: mov r12, rax
    r12 = v9476;

    // 0x141c9b28a: shr r12, 0x20
    r12 = t357;

    // 0x141c9b28e: shr r12, cl
    r12 = t358;

    // 0x141c9b291: xor r12, rax
    r12 = t359;

    // 0x141c9b294: imul r12, r13
    r12 = t360;

    // 0x141c9b2a2: xor r14, rbx
    r14 = t361;

    // 0x141c9b2a5: imul r14, rbx
    r14 = t362;

    // 0x141c9b2a9: mov rax, r14
    rax = v9525;

    // 0x141c9b2ac: mov rcx, r14
    rcx = v9525;

    // 0x141c9b2af: shr rcx, 0x3c
    rcx = t363;

    // 0x141c9b2b3: shr r14, 0x20
    r14 = t364;

    // 0x141c9b2b7: shr r14, cl
    r14 = t365;

    // 0x141c9b2ba: xor r14, rax
    r14 = t366;

    // 0x141c9b2bd: imul r14, rbx
    r14 = t367;

    // 0x141c9b2c1: xor r14, r12
    r14 = t368;

    // 0x141c9b2ce: xor rax, r14
    rax = t369;

    // 0x141c9b2db: add rcx, rax
    rcx = t370;

    // 0x141c9b2de: mov rax, rcx
    rax = v9583;

    // 0x141c9b2e1: mov r14, qword ptr [rbp - 0xf0]
    r14 = v3037;

    // 0x141c9b2e8: sub rax, r14
    rax = t371;

    // 0x141c9b2eb: add r14, rsi
    r14 = v9593;

    // 0x141c9b2ee: sub rax, rsi
    rax = v9595;

    // 0x141c9b2f1: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7926;

    // 0x141c9b2f9: add rax, r14
    rax = v9603;

    // 0x141c9b303: mov rax, qword ptr [rbp - 0xa8]
    rax = v8834;

    // 0x141c9b30a: sub rcx, rax
    rcx = t372;

    // 0x141c9b30d: add rax, r9
    rax = v9644;

    // 0x141c9b310: sub rcx, r9
    rcx = v9646;

    // 0x141c9b313: add rax, r8
    rax = v9654;

    // 0x141c9b316: sub rcx, r8
    rcx = v9662;

    // 0x141c9b319: add rax, rdi
    rax = v9670;

    // 0x141c9b31c: sub rcx, rdi
    rcx = v9678;

    // 0x141c9b31f: add rax, rdx
    rax = v9686;

    // 0x141c9b322: sub rcx, rdx
    rcx = v9694;

    // 0x141c9b329: add rcx, rax
    rcx = v9702;

    // 0x141c9b333: add r11, qword ptr [rbp - 0x100]
    r11 = v2792;

    // 0x141c9b33a: add r11, qword ptr [rbp - 0xb0]
    r11 = v9741;

    // 0x141c9b34e: add rax, qword ptr [rbp - 0x88]
    rax = v9759;

    // 0x141c9b35c: mov r12, r10
    r12 = v9461;

    // 0x141c9b36e: mov r10, qword ptr [rbp - 0x78]
    r10 = v9250;

    // 0x141c9b372: sub r15, r10
    r15 = v9234;

    // 0x141c9b37f: add r15, rcx
    r15 = v9804;

    // 0x141c9b386: add rax, qword ptr [rbp - 0xf8]
    rax = v2985;

    // 0x141c9b38d: add rax, qword ptr [rbp - 0x50]
    rax = v9818;

    // 0x141c9b391: add rax, qword ptr [rbp - 0x58]
    rax = v9826;

    // 0x141c9b395: add rax, qword ptr [rbp - 0x30]
    rax = v9834;

    // 0x141c9b399: add rax, qword ptr [rbp - 0x68]
    rax = v9842;

    // 0x141c9b39d: add rax, r10
    rax = v9850;

    // 0x141c9b3a0: add rax, r15
    rax = v9858;

    // 0x141c9b3bb: pop rbp
    rbp = v2057;

    // 0x14044c0be: mov rsp, r12
    rsp = v9786;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8250;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8462;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8546;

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
    r9 = v9308;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9385;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9442;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9625;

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
    rdx = v9722;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140215df1: mov rsi, r9
    rsi = v9948;

    // 0x140215df4: mov rdi, r8
    rdi = v9924;

    // 0x140215df7: mov r8, rcx
    r8 = v9918;

    // 0x140215e04: imul r9, rax
    r9 = t373;

    // 0x140215e08: mov r14, r9
    r14 = v10060;

    // 0x140215e0b: shr r14, 0x20
    r14 = t374;

    // 0x140215e0f: mov rcx, r9
    rcx = v10060;

    // 0x140215e12: shr rcx, 0x3c
    rcx = t375;

    // 0x140215e16: shr r14, cl
    r14 = t376;

    // 0x140215e19: xor r14, r9
    r14 = t377;

    // 0x140215e1c: imul r14, rax
    r14 = t378;

    // 0x140215e20: xor r14, rsi
    r14 = t379;

    // 0x140215e2d: imul rcx, r14
    rcx = t380;

    // 0x140215e3b: xor rax, rsi
    rax = t381;

    // 0x140215e3e: xor rax, rcx
    rax = t382;

    // 0x140215e41: mov ecx, eax
    rcx = t383;

    // 0x140215e43: and ecx, 0x7f
    rcx = t384;

    // 0x140215e46: shr rax, 7
    rax = t385;

    // 0x140215e54: imul r9, r14
    r9 = t386;

    // 0x140215e5f: sub r10, r9
    r10 = t387;

    // 0x140215e70: lea r9, [rsp + 0x40]
    r9 = 0x7fff001fefd0;

    // 0x140215e75: mov rdx, rax
    rdx = v10140;

    // 0x140215e78: call r10
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t388;
    *(uint8_t*)0x7fff001fee4e = t389;
    *(uint8_t*)0x7fff001fee4d = t390;
    *(uint8_t*)0x7fff001fee4c = t391;
    *(uint8_t*)0x7fff001fee4b = t392;
    *(uint8_t*)0x7fff001fee4a = t393;
    *(uint8_t*)0x7fff001fee49 = t394;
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
    *(uint8_t*)0x7fff001fee77 = t395;
    *(uint8_t*)0x7fff001fee76 = t396;
    *(uint8_t*)0x7fff001fee75 = t397;
    *(uint8_t*)0x7fff001fee74 = t398;
    *(uint8_t*)0x7fff001fee73 = t399;
    *(uint8_t*)0x7fff001fee72 = t400;
    *(uint8_t*)0x7fff001fee71 = t401;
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
    *(uint8_t*)0x7fff001fee97 = t402;
    *(uint8_t*)0x7fff001fee96 = t403;
    *(uint8_t*)0x7fff001fee95 = t404;
    *(uint8_t*)0x7fff001fee94 = t405;
    *(uint8_t*)0x7fff001fee93 = t406;
    *(uint8_t*)0x7fff001fee92 = t407;
    *(uint8_t*)0x7fff001fee91 = t408;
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
    *(uint8_t*)0x7fff001feecf = t409;
    *(uint8_t*)0x7fff001feece = t410;
    *(uint8_t*)0x7fff001feecd = t411;
    *(uint8_t*)0x7fff001feecc = t412;
    *(uint8_t*)0x7fff001feecb = t413;
    *(uint8_t*)0x7fff001feeca = t414;
    *(uint8_t*)0x7fff001feec9 = t415;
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
    *(uint8_t*)0x7fff001fee27 = t416;
    *(uint8_t*)0x7fff001fee26 = t417;
    *(uint8_t*)0x7fff001fee25 = t418;
    *(uint8_t*)0x7fff001fee24 = t419;
    *(uint8_t*)0x7fff001fee23 = t420;
    *(uint8_t*)0x7fff001fee22 = t421;
    *(uint8_t*)0x7fff001fee21 = t422;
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
    *(uint8_t*)0x7fff001fef2f = t423;
    *(uint8_t*)0x7fff001fef2e = t424;
    *(uint8_t*)0x7fff001fef2d = t425;
    *(uint8_t*)0x7fff001fef2c = t426;
    *(uint8_t*)0x7fff001fef2b = t427;
    *(uint8_t*)0x7fff001fef2a = t428;
    *(uint8_t*)0x7fff001fef29 = t429;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t430;
    *(uint8_t*)0x7fff001fef3e = t431;
    *(uint8_t*)0x7fff001fef3d = t432;
    *(uint8_t*)0x7fff001fef3c = t433;
    *(uint8_t*)0x7fff001fef3b = t434;
    *(uint8_t*)0x7fff001fef3a = t435;
    *(uint8_t*)0x7fff001fef39 = t436;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t437;
    *(uint8_t*)0x7fff001fef46 = t438;
    *(uint8_t*)0x7fff001fef45 = t439;
    *(uint8_t*)0x7fff001fef44 = t440;
    *(uint8_t*)0x7fff001fef43 = t441;
    *(uint8_t*)0x7fff001fef42 = t442;
    *(uint8_t*)0x7fff001fef41 = t443;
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
    *(uint8_t*)0x7fff001fef67 = t444;
    *(uint8_t*)0x7fff001fef66 = t445;
    *(uint8_t*)0x7fff001fef65 = t446;
    *(uint8_t*)0x7fff001fef64 = t447;
    *(uint8_t*)0x7fff001fef63 = t448;
    *(uint8_t*)0x7fff001fef62 = t449;
    *(uint8_t*)0x7fff001fef61 = t450;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t451;
    *(uint8_t*)0x7fff001fef96 = t452;
    *(uint8_t*)0x7fff001fef95 = t453;
    *(uint8_t*)0x7fff001fef94 = t454;
    *(uint8_t*)0x7fff001fef93 = t455;
    *(uint8_t*)0x7fff001fef92 = t456;
    *(uint8_t*)0x7fff001fef91 = t457;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t458;
    *(uint8_t*)0x7fff001fef9e = t459;
    *(uint8_t*)0x7fff001fef9d = t460;
    *(uint8_t*)0x7fff001fef9c = t461;
    *(uint8_t*)0x7fff001fef9b = t462;
    *(uint8_t*)0x7fff001fef9a = t463;
    *(uint8_t*)0x7fff001fef99 = t464;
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
    *(uint8_t*)0x7fff001fefb7 = t465;
    *(uint8_t*)0x7fff001fefb6 = t466;
    *(uint8_t*)0x7fff001fefb5 = t467;
    *(uint8_t*)0x7fff001fefb4 = t468;
    *(uint8_t*)0x7fff001fefb3 = t469;
    *(uint8_t*)0x7fff001fefb2 = t470;
    *(uint8_t*)0x7fff001fefb1 = t471;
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

    // 0x14041bb14: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141abc117: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141abc128: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c99e13: push rbp
    *(uint8_t*)0x7fff001fee37 = t444;
    *(uint8_t*)0x7fff001fee36 = t445;
    *(uint8_t*)0x7fff001fee35 = t446;
    *(uint8_t*)0x7fff001fee34 = t447;
    *(uint8_t*)0x7fff001fee33 = t448;
    *(uint8_t*)0x7fff001fee32 = t449;
    *(uint8_t*)0x7fff001fee31 = t450;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c99e22: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x98;
    *(uint8_t*)0x7fff001fed36 = 0xd9;
    *(uint8_t*)0x7fff001fed35 = 0xf8;
    *(uint8_t*)0x7fff001fed34 = 0xfa;
    *(uint8_t*)0x7fff001fed33 = 0xff;
    *(uint8_t*)0x7fff001fed32 = 0x48;
    *(uint8_t*)0x7fff001fed31 = 0xf9;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x141c99e2e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t472;
    *(uint8_t*)0x7fff001fedbe = t473;
    *(uint8_t*)0x7fff001fedbd = t474;
    *(uint8_t*)0x7fff001fedbc = t475;
    *(uint8_t*)0x7fff001fedbb = t476;
    *(uint8_t*)0x7fff001fedba = t477;
    *(uint8_t*)0x7fff001fedb9 = t478;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x141c99e37: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = t479;
    *(uint8_t*)0x7fff001fecce = t480;
    *(uint8_t*)0x7fff001feccd = t481;
    *(uint8_t*)0x7fff001feccc = t482;
    *(uint8_t*)0x7fff001feccb = t483;
    *(uint8_t*)0x7fff001fecca = t484;
    *(uint8_t*)0x7fff001fecc9 = t485;
    *(uint64_t*)0x7fff001fecc8 = v2818;

    // 0x141c99e43: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2831;

    // 0x141c99e4f: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t486;
    *(uint8_t*)0x7fff001feda6 = t487;
    *(uint8_t*)0x7fff001feda5 = t488;
    *(uint8_t*)0x7fff001feda4 = t489;
    *(uint8_t*)0x7fff001feda3 = t490;
    *(uint8_t*)0x7fff001feda2 = t491;
    *(uint8_t*)0x7fff001feda1 = t492;
    *(uint64_t*)0x7fff001feda0 = v2844;

    // 0x141c99e75: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd805ae3f06df631b;

    // 0x141c99e8b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd805ae3f06df631c;

    // 0x141c99ec1: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2899;

    // 0x141c99ee1: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v2985;

    // 0x141c99ef0: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t493;
    *(uint8_t*)0x7fff001fed4e = t494;
    *(uint8_t*)0x7fff001fed4d = t495;
    *(uint8_t*)0x7fff001fed4c = t496;
    *(uint8_t*)0x7fff001fed4b = t497;
    *(uint8_t*)0x7fff001fed4a = t498;
    *(uint8_t*)0x7fff001fed49 = t499;
    *(uint64_t*)0x7fff001fed48 = v2998;

    // 0x141c99eff: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3011;

    // 0x141c99f0e: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t500;
    *(uint8_t*)0x7fff001fed76 = t501;
    *(uint8_t*)0x7fff001fed75 = t502;
    *(uint8_t*)0x7fff001fed74 = t503;
    *(uint8_t*)0x7fff001fed73 = t504;
    *(uint8_t*)0x7fff001fed72 = t505;
    *(uint8_t*)0x7fff001fed71 = t506;
    *(uint64_t*)0x7fff001fed70 = v3024;

    // 0x141c99f1d: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t507;
    *(uint8_t*)0x7fff001fed46 = t508;
    *(uint8_t*)0x7fff001fed45 = t509;
    *(uint8_t*)0x7fff001fed44 = t510;
    *(uint8_t*)0x7fff001fed43 = t511;
    *(uint8_t*)0x7fff001fed42 = t512;
    *(uint8_t*)0x7fff001fed41 = t513;
    *(uint64_t*)0x7fff001fed40 = v3037;

    // 0x141c99f24: mov edx, dword ptr [r12 + 0x150]
    *(bytes<0>*)<sym> = t514;

    // 0x141c99f2c: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t515;
    *(uint8_t*)0x7fff001fed86 = t516;
    *(uint8_t*)0x7fff001fed85 = t517;
    *(uint8_t*)0x7fff001fed84 = t518;
    *(uint8_t*)0x7fff001fed83 = t455;
    *(uint8_t*)0x7fff001fed82 = t456;
    *(uint8_t*)0x7fff001fed81 = t457;
    *(uint64_t*)0x7fff001fed80 = v3051;

    // 0x141c99f3b: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t519;
    *(uint8_t*)0x7fff001fed8e = t520;
    *(uint8_t*)0x7fff001fed8d = t521;
    *(uint8_t*)0x7fff001fed8c = t522;
    *(uint8_t*)0x7fff001fed8b = t523;
    *(uint8_t*)0x7fff001fed8a = t524;
    *(uint8_t*)0x7fff001fed89 = t525;
    *(uint64_t*)0x7fff001fed88 = v3064;

    // 0x141c99f4c: mov word ptr [rdx + rax], cx
    *(uint8_t*)0x71 = 0x0;
    *(uint8_t*)0x70 = 0x1;
    *(uint16_t*)0x70 = 0x1;

    // 0x141c99f63: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3095;

    // 0x141c99f7e: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2933;

    // 0x141c99f8f: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x56;
    *(uint8_t*)0x7fff001fedc6 = 0x70;
    *(uint8_t*)0x7fff001fedc5 = 0x90;
    *(uint8_t*)0x7fff001fedc4 = 0xc2;
    *(uint8_t*)0x7fff001fedc3 = 0xf;
    *(uint8_t*)0x7fff001fedc2 = 0xdf;
    *(uint8_t*)0x7fff001fedc1 = 0xf2;
    *(uint64_t*)0x7fff001fedc0 = v2857;

    // 0x141c99fa6: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3193;

    // 0x141c99fb7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3214;

    // 0x141c99fcf: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x141c99fdc: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3263;

    // 0x141c9a00a: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t526;
    *(uint8_t*)0x7fff001fedee = t527;
    *(uint8_t*)0x7fff001feded = t528;
    *(uint8_t*)0x7fff001fedec = t529;
    *(uint8_t*)0x7fff001fedeb = t530;
    *(uint8_t*)0x7fff001fedea = t531;
    *(uint8_t*)0x7fff001fede9 = t532;
    *(uint64_t*)0x7fff001fede8 = v3305;

    // 0x141c9a01b: mov ecx, esi
    *(bytes<0>*)<sym> = t533;

    // 0x141c9a01d: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t534;
    *(uint8_t*)0x7fff001fede6 = t535;
    *(uint8_t*)0x7fff001fede5 = t536;
    *(uint8_t*)0x7fff001fede4 = t537;
    *(uint8_t*)0x7fff001fede3 = t538;
    *(uint8_t*)0x7fff001fede2 = t539;
    *(uint8_t*)0x7fff001fede1 = t540;
    *(uint64_t*)0x7fff001fede0 = v3325;

    // 0x141c9a021: and ecx, r15d
    *(bytes<0>*)<sym> = t541;

    // 0x141c9a024: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = t542;
    *(uint8_t*)0x7fff001fee22 = t543;
    *(uint8_t*)0x7fff001fee21 = t544;
    *(uint32_t*)0x7fff001fee20 = v3348;

    // 0x141c9a027: mov ecx, edx
    *(bytes<0>*)<sym> = t545;

    // 0x141c9a029: and ecx, r15d
    *(bytes<0>*)<sym> = t546;

    // 0x141c9a02c: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = t547;
    *(uint8_t*)0x7fff001fedda = t548;
    *(uint8_t*)0x7fff001fedd9 = t549;
    *(uint32_t*)0x7fff001fedd8 = v3366;

    // 0x141c9a02f: mov ecx, edx
    *(bytes<0>*)<sym> = t545;

    // 0x141c9a034: neg ecx
    *(bytes<0>*)<sym> = t550;

    // 0x141c9a038: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t551;

    // 0x141c9a042: lea edx, [rsi + rdi]
    *(bytes<0>*)<sym> = t552;

    // 0x141c9a047: neg ecx
    *(bytes<0>*)<sym> = t553;

    // 0x141c9a04d: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t554;

    // 0x141c9a05a: and esi, edi
    *(bytes<0>*)<sym> = t555;

    // 0x141c9a05c: or esi, ebx
    *(bytes<0>*)<sym> = t556;

    // 0x141c9a065: mov ebx, ecx
    *(bytes<0>*)<sym> = t557;

    // 0x141c9a067: and ebx, r15d
    *(bytes<0>*)<sym> = t558;

    // 0x141c9a06a: mov r8d, r10d
    *(bytes<0>*)<sym> = t559;

    // 0x141c9a06d: and r8d, r15d
    *(bytes<0>*)<sym> = t560;

    // 0x141c9a070: mov r9d, r10d
    *(bytes<0>*)<sym> = t559;

    // 0x141c9a073: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t561;
    *(uint8_t*)0x7fff001fecd6 = t562;
    *(uint8_t*)0x7fff001fecd5 = t563;
    *(uint8_t*)0x7fff001fecd4 = t564;
    *(uint8_t*)0x7fff001fecd3 = t565;
    *(uint8_t*)0x7fff001fecd2 = t566;
    *(uint8_t*)0x7fff001fecd1 = t567;
    *(uint64_t*)0x7fff001fecd0 = v3284;

    // 0x141c9a07a: sub r9d, r11d
    *(bytes<0>*)<sym> = t568;

    // 0x141c9a080: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t569;
    *(uint8_t*)0x7fff001fedd6 = t570;
    *(uint8_t*)0x7fff001fedd5 = t571;
    *(uint8_t*)0x7fff001fedd4 = t572;
    *(uint8_t*)0x7fff001fedd3 = t573;
    *(uint8_t*)0x7fff001fedd2 = t574;
    *(uint8_t*)0x7fff001fedd1 = t575;
    *(uint64_t*)0x7fff001fedd0 = v3384;

    // 0x141c9a084: and r9d, r15d
    *(bytes<0>*)<sym> = t576;

    // 0x141c9a08a: cmp r8d, r9d
    *(bytes<0>*)<sym> = t577;

    // 0x141c9a091: mov r8d, r11d
    *(bytes<0>*)<sym> = t578;

    // 0x141c9a094: sub r8d, edx
    *(bytes<0>*)<sym> = t579;

    // 0x141c9a097: add ecx, r8d
    *(bytes<0>*)<sym> = t580;

    // 0x141c9a09c: and edx, r15d
    *(bytes<0>*)<sym> = t581;

    // 0x141c9a0a2: cmp ebx, edx
    *(bytes<0>*)<sym> = t582;

    // 0x141c9a0aa: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t583;

    // 0x141c9a0b4: and ebx, r11d
    *(bytes<0>*)<sym> = t584;

    // 0x141c9a0b7: or ebx, r15d
    *(bytes<0>*)<sym> = t585;

    // 0x141c9a0ba: add ebx, eax
    *(bytes<0>*)<sym> = t586;

    // 0x141c9a0bc: add esi, r12d
    *(bytes<0>*)<sym> = t587;

    // 0x141c9a0bf: sub ebx, esi
    *(bytes<0>*)<sym> = t588;

    // 0x141c9a0cc: mov r8d, esi
    *(bytes<0>*)<sym> = t589;

    // 0x141c9a0cf: xor r8d, edi
    *(bytes<0>*)<sym> = t590;

    // 0x141c9a0d9: movzx edx, bx
    *(bytes<0>*)<sym> = t591;
    *(bytes<0>*)<sym> = t592;

    // 0x141c9a0f0: shr edx, 0xf
    *(bytes<0>*)<sym> = t593;

    // 0x141c9a0f3: mov ebx, esi
    *(bytes<0>*)<sym> = t589;

    // 0x141c9a1ef: movzx eax, sil
    *(bytes<0>*)<sym> = t594;
    *(bytes<0>*)<sym> = t595;

    // 0x141c9a1fe: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t596;
    *(uint8_t*)0x7fff001fedce = t597;
    *(uint8_t*)0x7fff001fedcd = t598;
    *(uint8_t*)0x7fff001fedcc = t599;
    *(uint8_t*)0x7fff001fedcb = t600;
    *(uint8_t*)0x7fff001fedca = t601;
    *(uint8_t*)0x7fff001fedc9 = t602;
    *(uint64_t*)0x7fff001fedc8 = v4063;

    // 0x141c9a210: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xb4685db19fa64a11;

    // 0x141c9a213: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141c9a223: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xb4685db19fa64a12;

    // 0x141c9a229: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4117;

    // 0x141c9a23b: mov qword ptr [rax + r13], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x21;
    *(uint8_t*)0x7fff001ff009 = 0x5d;
    *(uint64_t*)0x7fff001ff008 = v4132;

    // 0x141c9a26a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4188;

    // 0x141c9a294: cmp eax, edx
    *(bytes<0>*)<sym> = 0x1c;

    // 0x141c9a2ab: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c9a2d6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t603;
    *(uint8_t*)0x7fff001fedf6 = t604;
    *(uint8_t*)0x7fff001fedf5 = t605;
    *(uint8_t*)0x7fff001fedf4 = t606;
    *(uint8_t*)0x7fff001fedf3 = t607;
    *(uint8_t*)0x7fff001fedf2 = t608;
    *(uint8_t*)0x7fff001fedf1 = t609;
    *(uint64_t*)0x7fff001fedf0 = v4368;

    // 0x141c9a323: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c9a32d: cmp ax, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c9a361: cmp di, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c9a36b: test ecx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c9a37a: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c9a385: test ebx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c9a414: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c9a44d: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c9a453: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c9a47f: test r10d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c9a48c: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c9a4af: imul eax, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t610;

    // 0x141c9a4ba: mov dword ptr [r15 + rdi], eax
    *(uint8_t*)0x7fff001fed63 = t611;
    *(uint8_t*)0x7fff001fed62 = t612;
    *(uint8_t*)0x7fff001fed61 = t613;
    *(uint32_t*)0x7fff001fed60 = v5133;

    // 0x141c9a515: lea r9d, [rax + rdi]
    *(bytes<0>*)<sym> = t614;

    // 0x141c9a519: and r9d, r13d
    *(bytes<0>*)<sym> = t615;

    // 0x141c9a522: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = v5149;
    *(uint8_t*)0x7fff001fecda = v5150;
    *(uint8_t*)0x7fff001fecd9 = v5151;
    *(uint64_t*)0x7fff001fecd8 = v5208;

    // 0x141c9a52f: cmp dword ptr [rbp - 0x58], r9d
    *(bytes<0>*)<sym> = t616;

    // 0x141c9a536: add edi, eax
    *(bytes<0>*)<sym> = t617;

    // 0x141c9a53c: add r10d, edi
    *(bytes<0>*)<sym> = t618;

    // 0x141c9a53f: and r13d, r10d
    *(bytes<0>*)<sym> = t619;

    // 0x141c9a54d: add r8d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t620;

    // 0x141c9a553: cmp dword ptr [rbp - 0x10], r13d
    *(bytes<0>*)<sym> = t621;

    // 0x141c9a55d: test edi, 0xffffff
    *(bytes<0>*)<sym> = t622;

    // 0x141c9a567: and r10d, eax
    *(bytes<0>*)<sym> = t623;

    // 0x141c9a56a: or r10d, ebx
    *(bytes<0>*)<sym> = t624;

    // 0x141c9a56d: add r10d, r8d
    *(bytes<0>*)<sym> = t625;

    // 0x141c9a636: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5641;

    // 0x141c9a65d: lea ecx, [rdi + 0xc]
    *(bytes<0>*)<sym> = t626;

    // 0x141c9a660: and ecx, 0x7fffff
    *(bytes<0>*)<sym> = t627;

    // 0x141c9a672: cmp ecx, 0xc
    *(bytes<0>*)<sym> = t628;

    // 0x141c9a679: add esi, edi
    *(bytes<0>*)<sym> = t629;

    // 0x141c9a692: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t630;

    // 0x141c9a69c: and r9d, edi
    *(bytes<0>*)<sym> = t631;

    // 0x141c9a69f: add r9d, r8d
    *(bytes<0>*)<sym> = t632;

    // 0x141c9a71e: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = v5149;
    *(uint8_t*)0x7fff001fedf2 = v5150;
    *(uint8_t*)0x7fff001fedf1 = v5151;
    *(uint64_t*)0x7fff001fedf0 = v5768;

    // 0x141c9a751: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t633;
    *(uint8_t*)0x7fff001fed0e = t634;
    *(uint8_t*)0x7fff001fed0d = t635;
    *(uint8_t*)0x7fff001fed0c = t636;
    *(uint8_t*)0x7fff001fed0b = t637;
    *(uint8_t*)0x7fff001fed0a = t638;
    *(uint8_t*)0x7fff001fed09 = t639;
    *(uint64_t*)0x7fff001fed08 = v5931;

    // 0x141c9a7ac: cmp r14, rcx
    *(bytes<0>*)<sym> = t640;

    // 0x141c9a7b9: and r9d, ebx
    *(bytes<0>*)<sym> = t641;

    // 0x141c9a7bc: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t642;
    *(uint8_t*)0x7fff001fee1e = t643;
    *(uint8_t*)0x7fff001fee1d = t644;
    *(uint8_t*)0x7fff001fee1c = t645;
    *(uint8_t*)0x7fff001fee1b = t646;
    *(uint8_t*)0x7fff001fee1a = t647;
    *(uint8_t*)0x7fff001fee19 = t648;
    *(uint64_t*)0x7fff001fee18 = v6139;

    // 0x141c9a7e2: mov r8d, dword ptr [rcx + rdi]
    *(bytes<0>*)<sym> = t649;

    // 0x141c9a7f1: lea ecx, [r8 + 1]
    *(bytes<0>*)<sym> = t650;

    // 0x141c9a7fc: and edi, edx
    *(bytes<0>*)<sym> = t651;

    // 0x141c9a801: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t652;
    *(uint8_t*)0x7fff001fece6 = t653;
    *(uint8_t*)0x7fff001fece5 = t654;
    *(uint8_t*)0x7fff001fece4 = t655;
    *(uint8_t*)0x7fff001fece3 = v5149;
    *(uint8_t*)0x7fff001fece2 = v5150;
    *(uint8_t*)0x7fff001fece1 = v5151;
    *(uint64_t*)0x7fff001fece0 = v6198;

    // 0x141c9a808: shr esi, 0xf
    *(bytes<0>*)<sym> = t656;

    // 0x141c9a80b: cmp di, 1
    *(bytes<0>*)<sym> = t657;

    // 0x141c9a813: or ecx, esi
    *(bytes<0>*)<sym> = t658;

    // 0x141c9a815: shl esi, 0xf
    *(bytes<0>*)<sym> = t659;

    // 0x141c9a818: or esi, edi
    *(bytes<0>*)<sym> = t660;

    // 0x141c9a81a: and ecx, edx
    *(bytes<0>*)<sym> = t661;

    // 0x141c9a81f: shr edi, 0x1e
    *(bytes<0>*)<sym> = t662;

    // 0x141c9a822: cmp cx, 1
    *(bytes<0>*)<sym> = t663;

    // 0x141c9a82f: and esi, ecx
    *(bytes<0>*)<sym> = t664;

    // 0x141c9a831: movzx ecx, dil
    *(bytes<0>*)<sym> = t665;
    *(bytes<0>*)<sym> = t666;

    // 0x141c9a835: shl ecx, 0x1e
    *(bytes<0>*)<sym> = t667;

    // 0x141c9a838: or esi, ecx
    *(bytes<0>*)<sym> = t668;

    // 0x141c9a83a: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t669;
    *(uint8_t*)0x7fff001fedde = t670;
    *(uint8_t*)0x7fff001feddd = t671;
    *(uint8_t*)0x7fff001feddc = t672;
    *(uint8_t*)0x7fff001feddb = t673;
    *(uint8_t*)0x7fff001fedda = t674;
    *(uint8_t*)0x7fff001fedd9 = t675;
    *(uint64_t*)0x7fff001fedd8 = v6353;

    // 0x141c9a89a: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v6452;

    // 0x141c9a945: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xa7;
    *(uint8_t*)0x7fff001fecfe = 0x79;
    *(uint8_t*)0x7fff001fecfd = 0x6f;
    *(uint8_t*)0x7fff001fecfc = 0xa8;
    *(uint8_t*)0x7fff001fecfb = 0x68;
    *(uint8_t*)0x7fff001fecfa = 0x62;
    *(uint8_t*)0x7fff001fecf9 = 0x2c;
    *(uint64_t*)0x7fff001fecf8 = v6650;

    // 0x141c9a963: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xb9;
    *(uint8_t*)0x7fff001fecf6 = 0x9a;
    *(uint8_t*)0x7fff001fecf5 = 0x68;
    *(uint8_t*)0x7fff001fecf4 = 0x31;
    *(uint8_t*)0x7fff001fecf3 = 0x8f;
    *(uint8_t*)0x7fff001fecf2 = 0xdc;
    *(uint8_t*)0x7fff001fecf1 = 0xc7;
    *(uint64_t*)0x7fff001fecf0 = v6688;

    // 0x141c9a96e: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6706;

    // 0x141c9a9b6: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xac;
    *(uint8_t*)0x7fff001fed06 = 0x2f;
    *(uint8_t*)0x7fff001fed05 = 0xeb;
    *(uint8_t*)0x7fff001fed04 = 0x60;
    *(uint8_t*)0x7fff001fed03 = 0x8d;
    *(uint8_t*)0x7fff001fed02 = 0x81;
    *(uint8_t*)0x7fff001fed01 = 0xa2;
    *(uint64_t*)0x7fff001fed00 = v6797;

    // 0x141c9a9ca: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6819;

    // 0x141c9aa83: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v7034;

    // 0x141c9aa9b: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t676;
    *(uint8_t*)0x7fff001fed16 = t677;
    *(uint8_t*)0x7fff001fed15 = t678;
    *(uint8_t*)0x7fff001fed14 = t679;
    *(uint8_t*)0x7fff001fed13 = t680;
    *(uint8_t*)0x7fff001fed12 = t681;
    *(uint8_t*)0x7fff001fed11 = t682;
    *(uint64_t*)0x7fff001fed10 = v7066;

    // 0x141c9aad4: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t683;
    *(uint8_t*)0x7fff001fed9e = t684;
    *(uint8_t*)0x7fff001fed9d = t685;
    *(uint8_t*)0x7fff001fed9c = t686;
    *(uint8_t*)0x7fff001fed9b = t687;
    *(uint8_t*)0x7fff001fed9a = t688;
    *(uint8_t*)0x7fff001fed99 = t689;
    *(uint64_t*)0x7fff001fed98 = v7128;

    // 0x141c9aaf8: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t690;
    *(uint8_t*)0x7fff001fed1e = t691;
    *(uint8_t*)0x7fff001fed1d = t692;
    *(uint8_t*)0x7fff001fed1c = t693;
    *(uint8_t*)0x7fff001fed1b = t694;
    *(uint8_t*)0x7fff001fed1a = t695;
    *(uint8_t*)0x7fff001fed19 = t696;
    *(uint64_t*)0x7fff001fed18 = v7176;

    // 0x141c9ab0f: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v7200;

    // 0x141c9ab42: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t697;
    *(uint8_t*)0x7fff001fecee = t698;
    *(uint8_t*)0x7fff001feced = t699;
    *(uint8_t*)0x7fff001fecec = t700;
    *(uint8_t*)0x7fff001feceb = t701;
    *(uint8_t*)0x7fff001fecea = t702;
    *(uint8_t*)0x7fff001fece9 = t703;
    *(uint64_t*)0x7fff001fece8 = v7271;

    // 0x141c9aba4: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7388;

    // 0x141c9ac05: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t704;
    *(uint8_t*)0x7fff001fed26 = t705;
    *(uint8_t*)0x7fff001fed25 = t706;
    *(uint8_t*)0x7fff001fed24 = t707;
    *(uint8_t*)0x7fff001fed23 = t708;
    *(uint8_t*)0x7fff001fed22 = t709;
    *(uint8_t*)0x7fff001fed21 = t710;
    *(uint64_t*)0x7fff001fed20 = v7496;

    // 0x141c9ac48: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t711;
    *(uint8_t*)0x7fff001fed2e = t712;
    *(uint8_t*)0x7fff001fed2d = t713;
    *(uint8_t*)0x7fff001fed2c = t714;
    *(uint8_t*)0x7fff001fed2b = t715;
    *(uint8_t*)0x7fff001fed2a = t716;
    *(uint8_t*)0x7fff001fed29 = t717;
    *(uint64_t*)0x7fff001fed28 = v7576;

    // 0x141c9ac60: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7607;

    // 0x141c9aca4: mov dword ptr [r15 + r9], ecx
    *(uint8_t*)0x7fff001fed63 = t673;
    *(uint8_t*)0x7fff001fed62 = t674;
    *(uint8_t*)0x7fff001fed61 = t675;
    *(uint32_t*)0x7fff001fed60 = v6352;

    // 0x141c9acba: mov qword ptr [r15 + rcx], r9
    *(uint8_t*)0x7fff001fed67 = 0xde;
    *(uint8_t*)0x7fff001fed66 = 0x58;
    *(uint8_t*)0x7fff001fed65 = 0xe4;
    *(uint8_t*)0x7fff001fed64 = 0x55;
    *(uint8_t*)0x7fff001fed63 = 0xe9;
    *(uint8_t*)0x7fff001fed62 = 0x77;
    *(uint8_t*)0x7fff001fed61 = 0x97;
    *(uint64_t*)0x7fff001fed60 = v7688;

    // 0x141c9acda: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t718;
    *(uint8_t*)0x7fff001fed96 = t719;
    *(uint8_t*)0x7fff001fed95 = t720;
    *(uint8_t*)0x7fff001fed94 = t721;
    *(uint8_t*)0x7fff001fed93 = t722;
    *(uint8_t*)0x7fff001fed92 = t723;
    *(uint8_t*)0x7fff001fed91 = t724;
    *(uint64_t*)0x7fff001fed90 = v7737;

    // 0x141c9acec: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7759;

    // 0x141c9ad1f: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t725;
    *(uint8_t*)0x7fff001fed9e = t726;
    *(uint8_t*)0x7fff001fed9d = t727;
    *(uint8_t*)0x7fff001fed9c = t728;
    *(uint8_t*)0x7fff001fed9b = t729;
    *(uint8_t*)0x7fff001fed9a = t730;
    *(uint8_t*)0x7fff001fed99 = t731;
    *(uint64_t*)0x7fff001fed98 = v7830;

    // 0x141c9ad6b: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7926;

    // 0x141c9ae80: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t732;
    *(uint8_t*)0x7fff001fedd6 = t733;
    *(uint8_t*)0x7fff001fedd5 = t734;
    *(uint8_t*)0x7fff001fedd4 = t735;
    *(uint8_t*)0x7fff001fedd3 = t736;
    *(uint8_t*)0x7fff001fedd2 = t737;
    *(uint8_t*)0x7fff001fedd1 = t738;
    *(uint64_t*)0x7fff001fedd0 = v8297;

    // 0x141c9af55: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t739;
    *(uint8_t*)0x7fff001fed76 = t740;
    *(uint8_t*)0x7fff001fed75 = t741;
    *(uint8_t*)0x7fff001fed74 = t742;
    *(uint8_t*)0x7fff001fed73 = t743;
    *(uint8_t*)0x7fff001fed72 = t744;
    *(uint8_t*)0x7fff001fed71 = t745;
    *(uint64_t*)0x7fff001fed70 = v8565;

    // 0x141c9afb4: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xd7;
    *(uint8_t*)0x7fff001fedb6 = 0xa0;
    *(uint8_t*)0x7fff001fedb5 = 0xfa;
    *(uint8_t*)0x7fff001fedb4 = 0x54;
    *(uint8_t*)0x7fff001fedb3 = 0xbf;
    *(uint8_t*)0x7fff001fedb2 = 0x41;
    *(uint8_t*)0x7fff001fedb1 = 0xc8;
    *(uint64_t*)0x7fff001fedb0 = v8655;

    // 0x141c9afbf: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = 0xd7;
    *(uint8_t*)0x7fff001fee46 = 0xa0;
    *(uint8_t*)0x7fff001fee45 = 0xfa;
    *(uint8_t*)0x7fff001fee44 = 0x54;
    *(uint8_t*)0x7fff001fee43 = 0xbf;
    *(uint8_t*)0x7fff001fee42 = 0x41;
    *(uint8_t*)0x7fff001fee41 = 0xc8;
    *(uint64_t*)0x7fff001fee40 = v8655;

    // 0x141c9afc2: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x60;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x4;
    *(uint64_t*)0x7fff001fee48 = v8250;

    // 0x141c9afc6: mov qword ptr [rax + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t746;
    *(uint8_t*)0x7fff001fee76 = t747;
    *(uint8_t*)0x7fff001fee75 = t748;
    *(uint8_t*)0x7fff001fee74 = t749;
    *(uint8_t*)0x7fff001fee73 = t750;
    *(uint8_t*)0x7fff001fee72 = t751;
    *(uint8_t*)0x7fff001fee71 = t752;
    *(uint64_t*)0x7fff001fee70 = v8462;

    // 0x141c9afca: mov qword ptr [rax + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8546;

    // 0x141c9afe3: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t753;
    *(uint8_t*)0x7fff001fedd6 = t754;
    *(uint8_t*)0x7fff001fedd5 = t755;
    *(uint8_t*)0x7fff001fedd4 = t756;
    *(uint8_t*)0x7fff001fedd3 = t757;
    *(uint8_t*)0x7fff001fedd2 = t758;
    *(uint8_t*)0x7fff001fedd1 = t759;
    *(uint64_t*)0x7fff001fedd0 = v8720;

    // 0x141c9aff9: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8745;

    // 0x141c9b081: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8870;

    // 0x141c9b0c5: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8923;

    // 0x141c9b0f6: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8978;

    // 0x141c9b118: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9031;

    // 0x141c9b13f: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9084;

    // 0x141c9b15b: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t760;
    *(uint8_t*)0x7fff001fed8e = t761;
    *(uint8_t*)0x7fff001fed8d = t762;
    *(uint8_t*)0x7fff001fed8c = t763;
    *(uint8_t*)0x7fff001fed8b = t455;
    *(uint8_t*)0x7fff001fed8a = t456;
    *(uint8_t*)0x7fff001fed89 = t457;
    *(uint64_t*)0x7fff001fed88 = v8834;

    // 0x141c9b18a: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9186;

    // 0x141c9b1a5: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9219;

    // 0x141c9b1b3: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9250;

    // 0x141c9b1bd: movzx esi, sil
    *(bytes<0>*)<sym> = t764;
    *(bytes<0>*)<sym> = t765;

    // 0x141c9b1c1: movzx r14d, byte ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t766;
    *(bytes<0>*)<sym> = t767;

    // 0x141c9b1c6: and r14d, esi
    *(bytes<0>*)<sym> = t768;

    // 0x141c9b1e6: mov qword ptr [r12 + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t769;
    *(uint8_t*)0x7fff001fef2e = t770;
    *(uint8_t*)0x7fff001fef2d = t771;
    *(uint8_t*)0x7fff001fef2c = t772;
    *(uint8_t*)0x7fff001fef2b = t773;
    *(uint8_t*)0x7fff001fef2a = t774;
    *(uint8_t*)0x7fff001fef29 = t775;
    *(uint64_t*)0x7fff001fef28 = v9308;

    // 0x141c9b22f: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9385;

    // 0x141c9b25e: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t776;
    *(uint8_t*)0x7fff001fef3e = t777;
    *(uint8_t*)0x7fff001fef3d = t778;
    *(uint8_t*)0x7fff001fef3c = t779;
    *(uint8_t*)0x7fff001fef3b = t780;
    *(uint8_t*)0x7fff001fef3a = t781;
    *(uint8_t*)0x7fff001fef39 = t782;
    *(uint64_t*)0x7fff001fef38 = v9442;

    // 0x141c9b2fc: mov qword ptr [r10 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t783;
    *(uint8_t*)0x7fff001fef66 = t784;
    *(uint8_t*)0x7fff001fef65 = t785;
    *(uint8_t*)0x7fff001fef64 = t786;
    *(uint8_t*)0x7fff001fef63 = t787;
    *(uint8_t*)0x7fff001fef62 = t788;
    *(uint8_t*)0x7fff001fef61 = t789;
    *(uint64_t*)0x7fff001fef60 = v9625;

    // 0x141c9b32c: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t790;
    *(uint8_t*)0x7fff001fefb6 = t791;
    *(uint8_t*)0x7fff001fefb5 = t792;
    *(uint8_t*)0x7fff001fefb4 = t793;
    *(uint8_t*)0x7fff001fefb3 = t455;
    *(uint8_t*)0x7fff001fefb2 = t456;
    *(uint8_t*)0x7fff001fefb1 = t457;
    *(uint64_t*)0x7fff001fefb0 = v9722;

    // 0x141c9b355: mov qword ptr [r10 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9767;

    // 0x14044c0c1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xc0;
    *(uint64_t*)0x7fff001fee38 = 0x14044c0c6;

    // 0x14044c0ce: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xc0;
    *(uint64_t*)0x7fff001feff8 = 0x14044c0d2;

    // 0x140215de8: push r14
    *(uint8_t*)0x7fff001feff7 = t794;
    *(uint8_t*)0x7fff001feff6 = t795;
    *(uint8_t*)0x7fff001feff5 = t796;
    *(uint8_t*)0x7fff001feff4 = t797;
    *(uint8_t*)0x7fff001feff3 = t798;
    *(uint8_t*)0x7fff001feff2 = t799;
    *(uint8_t*)0x7fff001feff1 = t800;
    *(uint64_t*)0x7fff001feff0 = v9930;

    // 0x140215dea: push rsi
    *(uint8_t*)0x7fff001fefef = t801;
    *(uint8_t*)0x7fff001fefee = t802;
    *(uint8_t*)0x7fff001fefed = t803;
    *(uint8_t*)0x7fff001fefec = t804;
    *(uint8_t*)0x7fff001fefeb = t805;
    *(uint8_t*)0x7fff001fefea = t806;
    *(uint8_t*)0x7fff001fefe9 = t807;
    *(uint64_t*)0x7fff001fefe8 = v9938;

    // 0x140215deb: push rdi
    *(uint8_t*)0x7fff001fefe7 = t808;
    *(uint8_t*)0x7fff001fefe6 = t809;
    *(uint8_t*)0x7fff001fefe5 = t810;
    *(uint8_t*)0x7fff001fefe4 = t811;
    *(uint8_t*)0x7fff001fefe3 = t812;
    *(uint8_t*)0x7fff001fefe2 = t813;
    *(uint8_t*)0x7fff001fefe1 = t814;
    *(uint64_t*)0x7fff001fefe0 = v9970;

    // 0x140215dec: push rbx
    *(uint8_t*)0x7fff001fefdf = t815;
    *(uint8_t*)0x7fff001fefde = t816;
    *(uint8_t*)0x7fff001fefdd = t817;
    *(uint8_t*)0x7fff001fefdc = t818;
    *(uint8_t*)0x7fff001fefdb = t819;
    *(uint8_t*)0x7fff001fefda = t820;
    *(uint8_t*)0x7fff001fefd9 = t821;
    *(uint64_t*)0x7fff001fefd8 = v9968;

    // 0x140215e41: mov ecx, eax
    *(bytes<0>*)<sym> = t822;

    // 0x140215e43: and ecx, 0x7f
    *(bytes<0>*)<sym> = t823;

    // 0x140215e62: mov dword ptr [rsp + 0x28], edx
    *(uint8_t*)0x7fff001fefbb = t455;
    *(uint8_t*)0x7fff001fefba = t456;
    *(uint8_t*)0x7fff001fefb9 = t457;
    *(uint32_t*)0x7fff001fefb8 = v3050;

    // 0x140215e6b: mov qword ptr [rsp + 0x20], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xef;
    *(uint64_t*)0x7fff001fefb0 = v10170;

    // 0x140215e78: call r10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x21;
    *(uint8_t*)0x7fff001fef89 = 0x5e;
    *(uint64_t*)0x7fff001fef88 = 0x140215e7b;

    // 0x9841cc8348e8e7ea: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t824;
    *(uint8_t*)0x1aa2a1766816370 = t824;

    // 0x9841cc8348e8e7ec: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t825;
    *(uint8_t*)0x1aa2a1766816370 = t825;

    // 0x9841cc8348e8e7ee: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t826;
    *(uint8_t*)0x1aa2a1766816370 = t826;

    // 0x9841cc8348e8e7f0: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t827;
    *(uint8_t*)0x1aa2a1766816370 = t827;

    // 0x9841cc8348e8e7f2: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t828;
    *(uint8_t*)0x1aa2a1766816370 = t828;

    // 0x9841cc8348e8e7f4: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t829;
    *(uint8_t*)0x1aa2a1766816370 = t829;

    // 0x9841cc8348e8e7f6: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t830;
    *(uint8_t*)0x1aa2a1766816370 = t830;

    // 0x9841cc8348e8e7f8: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t831;
    *(uint8_t*)0x1aa2a1766816370 = t831;

    // 0x9841cc8348e8e7fa: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t832;
    *(uint8_t*)0x1aa2a1766816370 = t832;

    // 0x9841cc8348e8e7fc: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t833;
    *(uint8_t*)0x1aa2a1766816370 = t833;

    // 0x9841cc8348e8e7fe: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t834;
    *(uint8_t*)0x1aa2a1766816370 = t834;

    // 0x9841cc8348e8e800: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t835;
    *(uint8_t*)0x1aa2a1766816370 = t835;

    // 0x9841cc8348e8e802: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t836;
    *(uint8_t*)0x1aa2a1766816370 = t836;

    // 0x9841cc8348e8e804: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t837;
    *(uint8_t*)0x1aa2a1766816370 = t837;

    // 0x9841cc8348e8e806: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t838;
    *(uint8_t*)0x1aa2a1766816370 = t838;

    // 0x9841cc8348e8e808: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t839;
    *(uint8_t*)0x1aa2a1766816370 = t839;

    // 0x9841cc8348e8e80a: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t840;
    *(uint8_t*)0x1aa2a1766816370 = t840;

    // 0x9841cc8348e8e80c: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t841;
    *(uint8_t*)0x1aa2a1766816370 = t841;

    // 0x9841cc8348e8e80e: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t842;
    *(uint8_t*)0x1aa2a1766816370 = t842;

    // 0x9841cc8348e8e810: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t843;
    *(uint8_t*)0x1aa2a1766816370 = t843;

    // 0x9841cc8348e8e812: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t844;
    *(uint8_t*)0x1aa2a1766816370 = t844;

    // 0x9841cc8348e8e814: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t845;
    *(uint8_t*)0x1aa2a1766816370 = t845;

    // 0x9841cc8348e8e816: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t846;
    *(uint8_t*)0x1aa2a1766816370 = t846;

    // 0x9841cc8348e8e818: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t847;
    *(uint8_t*)0x1aa2a1766816370 = t847;

    // 0x9841cc8348e8e81a: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t848;
    *(uint8_t*)0x1aa2a1766816370 = t848;

    // 0x9841cc8348e8e81c: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t849;
    *(uint8_t*)0x1aa2a1766816370 = t849;

    // 0x9841cc8348e8e81e: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t850;
    *(uint8_t*)0x1aa2a1766816370 = t850;

    // 0x9841cc8348e8e820: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t851;
    *(uint8_t*)0x1aa2a1766816370 = t851;

    // 0x9841cc8348e8e822: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t852;
    *(uint8_t*)0x1aa2a1766816370 = t852;

    // 0x9841cc8348e8e824: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t853;
    *(uint8_t*)0x1aa2a1766816370 = t853;

    // 0x9841cc8348e8e826: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t854;
    *(uint8_t*)0x1aa2a1766816370 = t854;

    // 0x9841cc8348e8e828: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t855;
    *(uint8_t*)0x1aa2a1766816370 = t855;

    // 0x9841cc8348e8e82a: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t856;
    *(uint8_t*)0x1aa2a1766816370 = t856;

    // 0x9841cc8348e8e82c: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t857;
    *(uint8_t*)0x1aa2a1766816370 = t857;

    // 0x9841cc8348e8e82e: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t858;
    *(uint8_t*)0x1aa2a1766816370 = t858;

    // 0x9841cc8348e8e830: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t859;
    *(uint8_t*)0x1aa2a1766816370 = t859;

    // 0x9841cc8348e8e832: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t860;
    *(uint8_t*)0x1aa2a1766816370 = t860;

    // 0x9841cc8348e8e834: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t861;
    *(uint8_t*)0x1aa2a1766816370 = t861;

    // 0x9841cc8348e8e836: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t862;
    *(uint8_t*)0x1aa2a1766816370 = t862;

    // 0x9841cc8348e8e838: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t863;
    *(uint8_t*)0x1aa2a1766816370 = t863;

    // 0x9841cc8348e8e83a: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t864;
    *(uint8_t*)0x1aa2a1766816370 = t864;
```
