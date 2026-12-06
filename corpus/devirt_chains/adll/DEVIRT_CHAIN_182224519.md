# Devirtualized pseudocode — chain adll_182224519

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x182224519` |
| seed | `0x8d88b9991e25f384` |
| insns_emulated | `4098` |
| expected_insns | `1641` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa892414863a8ae9b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1583 |
| raw mem_writes | 6401 |
| stmts after lifting | 3422 |
| constant-only writes before fold | 1862 |
| constant-only writes after fold  | 1862 |
| byte-stores coalesced | 165 |
| stmts killed by DCE | 1049 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0xb0cb94ce00058000
   rcx = 0xb0cb94ce00058000
   rdx = 0x41734ef146201f7e
   r12 = 0x422a1f3478515ef4
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0xa892414863a8ae9d
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2863)
    t2 = zext<?>(v2866)
    t3 = zext<?>(v2874)
    t4 = (v2883 & v2794)
    t5 = (v2875 + (v2885 * 0x2))
    t6 = (v2894 >> 0x22)
    t7 = zext<?>(v2903)
    t8 = (v2794 >> 0x21)
    t9 = zext<?>(v2918)
   t10 = zext<?>(v2921)
   t11 = zext<?>(v2929)
   t12 = zext<?>(v2932)
   t13 = zext<?>(v2940)
   t14 = concat(0x0, (((~(v2957) & ~(v2961)) == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v2965)
   t16 = (v2974 << 0x22)
   t17 = (v2976 | v2892)
   t18 = (v2990 & v2983)
   t19 = (v2983 + v2792)
   t20 = (v3010 & v3012)
   t21 = (v2792 + v2983)
   t22 = (v3021 + 0x2e)
   t23 = (v3023 & v3012)
   t24 = zext<?>(v3045)
   t25 = zext<?>(v3053)
   t26 = concat(0x0, (((~(v3071) & ~(v3075)) == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v3091)
   t28 = (v3092 << 0x23)
   t29 = (v3100 | v3031)
   t30 = (v3137 - v3107)
   t31 = zext<?>(v3590)
   t32 = (v3591 << 0x23)
   t33 = (v3593 | v3087)
   t34 = (v3616 - v3600)
   t35 = (v3632 + v3624)
   t36 = (v3426 + v3675)
   t37 = (v3719 - v3600)
   t38 = (v3822 + v2983)
   t39 = (v3835 + 0x10)
   t40 = (v3837 & v3845)
   t41 = zext<?>(v3866)
   t42 = (v3867 << 0x23)
   t43 = (v3888 | v3847)
   t44 = (v3913 - v3895)
   t45 = (v3929 + v3921)
   t46 = (v3943 - v3895)
   t47 = (v4066 + 0x20)
   t48 = (v4068 & v4078)
   t49 = zext<?>(v4099)
   t50 = (v4100 << 0x23)
   t51 = (v4129 | v4080)
   t52 = (v4175 - v4136)
   t53 = (v4208 - v4136)
   t54 = (v4376 + v4076)
   t55 = (v4378 + 0x36)
   t56 = (v4386 & v4394)
   t57 = zext<?>(v4411)
   t58 = (v4412 << 0x23)
   t59 = (v4420 | v4396)
   t60 = (v4434 - v4427)
   t61 = (v6635 ^ v6631)
   t62 = (v6637 * v6631)
   t63 = (v6648 >> 0x3c)
   t64 = (v6657 >> 0x20)
   t65 = (v6659 >> (zext<64>(extract<7:0>(v6650)) & 0x3f))
   t66 = (v6666 ^ v6644)
   t67 = (v6683 * v6631)
   t68 = (v6696 ^ v6694)
   t69 = (v6698 * v6694)
   t70 = (v6709 >> 0x3c)
   t71 = (v6718 >> 0x20)
   t72 = (v6720 >> (zext<64>(extract<7:0>(v6711)) & 0x3f))
   t73 = (v6727 ^ v6705)
   t74 = (v6734 * v6694)
   t75 = (v6690 ^ v6741)
   t76 = (v6752 ^ v6745)
   t77 = (v6763 ^ v6761)
   t78 = (v6765 * v6761)
   t79 = (v6776 >> 0x3c)
   t80 = (v6785 >> 0x20)
   t81 = (v6787 >> (zext<64>(extract<7:0>(v6778)) & 0x3f))
   t82 = (v6794 ^ v6772)
   t83 = (v6801 * v6761)
   t84 = (v6808 ^ v6741)
   t85 = (v6821 ^ v6819)
   t86 = (v6823 * v6819)
   t87 = (v6834 >> 0x3c)
   t88 = (v6843 >> 0x20)
   t89 = (v6845 >> (zext<64>(extract<7:0>(v6836)) & 0x3f))
   t90 = (v6859 ^ v6812)
   t91 = (v6861 | v6754)
   t92 = (v6852 ^ v6830)
   t93 = (v6875 * v6819)
   t94 = (v6882 ^ v6741)
   t95 = (v6893 ^ v6886)
   t96 = (v6895 | v6868)
   t97 = concat(0x0, ((v6931 == 0) ? 0x1 : 0x0))
   t98 = (v6937 >> 0x29)
   t99 = zext<?>(v6957)
  t100 = zext<?>(v6960)
  t101 = (v6982 & v6980)
  t102 = -(v7002)
  t103 = (v7006 & v6980)
  t104 = zext<?>(v7031)
  t105 = (v7040 - v7004)
  t106 = (v7042 & v6980)
  t107 = zext<?>(v7065)
  t108 = zext<?>(v7074)
  t109 = zext<?>(v7082)
  t110 = (v7090 >> 0x3f)
  t111 = zext<?>(v7099)
  t112 = concat(extract<63:8>(v7100), (extract<7:0>(v7092) & extract<7:0>(v7082)))
  t113 = concat(extract<63:8>(v7100), ((extract<7:0>(v7092) & extract<7:0>(v7082)) ^ extract<7:0>(v7082)))
  t114 = concat(extract<63:8>(v7100), (((extract<7:0>(v7092) & extract<7:0>(v7082)) ^ extract<7:0>(v7082)) ^ 0x1))
  t115 = concat(extract<63:8>(v7100), ((((extract<7:0>(v7092) & extract<7:0>(v7082)) ^ extract<7:0>(v7082)) ^ 0x1) & ((v6931 == 0) ? 0x1 : 0x0)))
  t116 = zext<?>(v7253)
  t117 = concat(extract<63:8>(v7254), (extract<7:0>(v7102) & ((((extract<7:0>(v7092) & extract<7:0>(v7082)) ^ extract<7:0>(v7082)) ^ 0x1) & ((v6931 == 0) ? 0x1 : 0x0))))
  t118 = concat(extract<63:8>(v7254), ((extract<7:0>(v7102) & ((((extract<7:0>(v7092) & extract<7:0>(v7082)) ^ extract<7:0>(v7082)) ^ 0x1) & ((v6931 == 0) ? 0x1 : 0x0))) ^ ((((extract<7:0>(v7092) & extract<7:0>(v7082)) ^ extract<7:0>(v7082)) ^ 0x1) & ((v6931 == 0) ? 0x1 : 0x0))))
  t119 = zext<?>(v7271)
  t120 = concat(extract<63:8>(v7004), 0x1)
  t121 = concat(extract<63:8>(v7102), 0x1)
  t122 = zext<?>(v7468)
  t123 = concat(extract<63:8>(v7469), 0x1)
  t124 = (v8004 & v8000)
  t125 = (v8006 + v8006)
  t126 = (v8002 + v8000)
  t127 = (v8021 - v8013)
  t128 = (v8044 - v8035)
  t129 = (v8046 + v8054)
  t130 = (v8023 & v8062)
  t131 = (v8071 >> 0x29)
  t132 = (v8002 >> 0x28)
  t133 = zext<?>(v8087)
  t134 = (v8025 & v8062)
  t135 = concat(0x0, (((~(v8111) & ~(v8115)) == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v8119)
  t137 = zext<?>(v8135)
  t138 = zext<?>(v8144)
  t139 = zext<?>(v8153)
  t140 = (v8154 << 0x29)
  t141 = (v8179 + v8162)
  t142 = (v8195 * v8042)
  t143 = (v8259 + v8054)
  t144 = concat(extract<63:8>(v8612), ~(v7270))
  t145 = concat(extract<63:8>(v8612), (~(v7270) | 0x1))
  t146 = zext<?>(v8624)
  t147 = zext<?>(v8627)
  t148 = zext<?>(v8658)
  t149 = (v8691 * v8537)
  t150 = extract<127:64>((zext<?>(v8691) * 0x8456e6fc5bcabf6c))
  t151 = (v8713 + v4259)
  t152 = ((v8718 + v4278) + zext<?>(v8727))
  t153 = (v8774 * v8776)
  t154 = (v8776 - v8767)
  t155 = (v8782 + v8790)
  t156 = (v8826 - v8767)
  t157 = (v8834 + v8790)
  t158 = (v8939 * v8941)
  t159 = zext<?>(v8959)
  t160 = zext<?>(v8962)
  t161 = (0x7 + v8941)
  t162 = (v8974 & v8062)
  t163 = (v8970 - v8963)
  t164 = (v8983 & v8062)
  t165 = concat(0x0, (((~(v9031) & ~(v9035)) == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v9041)
  t167 = concat(0x0, (((~(v9059) & ~(v9063)) == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v9067)
  t169 = (v9068 << 0x29)
  t170 = (v9087 | v9009)
  t171 = (v9103 - v9094)
  t172 = (v9118 + v9110)
  t173 = zext<?>(v9130)
  t174 = (v8963 - v8972)
  t175 = (v9158 & v8062)
  t176 = (0x4 + v9150)
  t177 = (v9167 & v8062)
  t178 = concat(0x0, ((v9189 == 0) ? 0x1 : 0x0))
  t179 = zext<?>(v9201)
  t180 = zext<?>(v9204)
  t181 = zext<?>(v9213)
  t182 = zext<?>(v9222)
  t183 = zext<?>(v9230)
  t184 = zext<?>(v9240)
  t185 = concat(extract<63:8>(v9241), (extract<7:0>(v9238) & extract<7:0>(v9230)))
  t186 = concat(extract<63:8>(v9241), ((extract<7:0>(v9238) & extract<7:0>(v9230)) ^ extract<7:0>(v9230)))
  t187 = (v9259 ^ v9257)
  t188 = (v9261 * v9257)
  t189 = (v9272 >> 0x3c)
  t190 = (v9281 >> 0x20)
  t191 = (v9283 >> (zext<64>(extract<7:0>(v9274)) & 0x3f))
  t192 = (v9299 ^ v9297)
  t193 = (v9301 * v9297)
  t194 = (v9312 >> 0x3c)
  t195 = (v9321 >> 0x20)
  t196 = (v9323 >> (zext<64>(extract<7:0>(v9314)) & 0x3f))
  t197 = (v9290 ^ v9268)
  t198 = (v9337 * v9257)
  t199 = (v9330 ^ v9308)
  t200 = (v9348 * v9297)
  t201 = (v9355 ^ v9344)
  t202 = (v9366 ^ v9359)
  t203 = (v9377 ^ v9375)
  t204 = (v9379 * v9375)
  t205 = (v9390 >> 0x3c)
  t206 = (v9399 >> 0x20)
  t207 = (v9401 >> (zext<64>(extract<7:0>(v9392)) & 0x3f))
  t208 = (v9408 ^ v9386)
  t209 = (v9415 * v9375)
  t210 = (v9422 ^ v9344)
  t211 = (v9433 ^ v9426)
  t212 = (v9444 ^ v9442)
  t213 = (v9446 * v9442)
  t214 = (v9457 >> 0x3c)
  t215 = (v9466 >> 0x20)
  t216 = (v9468 >> (zext<64>(extract<7:0>(v9459)) & 0x3f))
  t217 = (v9435 | v9368)
  t218 = (v9475 ^ v9453)
  t219 = (v9489 * v9442)
  t220 = (v9496 ^ v9344)
  t221 = (v9507 ^ v9500)
  t222 = (v9509 | v9482)
  t223 = concat(extract<63:8>(v9241), ~(((extract<7:0>(v9238) & extract<7:0>(v9230)) ^ extract<7:0>(v9230))))
  t224 = concat(extract<63:8>(v9516), ((v9521 == 0) ? 0x1 : 0x0))
  t225 = concat(extract<63:8>(v9516), (((v9521 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9238) & extract<7:0>(v9230)) ^ extract<7:0>(v9230)))))
  t226 = zext<?>(v9536)
  t227 = concat(extract<63:8>(v9537), (extract<7:0>(v9534) & (((v9521 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9238) & extract<7:0>(v9230)) ^ extract<7:0>(v9230))))))
  t228 = concat(extract<63:8>(v9537), ((extract<7:0>(v9534) & (((v9521 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9238) & extract<7:0>(v9230)) ^ extract<7:0>(v9230))))) ^ (((v9521 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9238) & extract<7:0>(v9230)) ^ extract<7:0>(v9230))))))
  t229 = zext<?>(v9554)
  t230 = (0x3 + v9150)
  t231 = (v9557 * v9555)
  t232 = (v9150 - v9559)
  t233 = (v9571 + v9563)
  t234 = (v9581 + v9563)
  t235 = (v9573 & v9591)
  t236 = (v9583 & v9591)
  t237 = (v9120 * v9555)
  t238 = (v9611 + v9094)
  t239 = (v9613 + v9607)
  t240 = zext<?>(v9631)
  t241 = zext<?>(v9634)
  t242 = zext<?>(v9647)
  t243 = zext<?>(v9664)
  t244 = zext<?>(v9673)
  t245 = concat(extract<63:8>(v9682), (v9553 & extract<7:0>(v9684)))
  t246 = concat(extract<63:8>(v9682), ((v9553 & extract<7:0>(v9684)) ^ extract<7:0>(v9684)))
  t247 = (v9607 + v9094)
  t248 = zext<?>(v9708)
  t249 = zext<?>(v9717)
  t250 = zext<?>(v9725)
  t251 = zext<?>(v9733)
  t252 = concat(extract<63:8>(v9734), (((v9553 & extract<7:0>(v9684)) ^ extract<7:0>(v9684)) & extract<7:0>(v9725)))
  t253 = (v9747 ^ v9745)
  t254 = (v9749 * v9745)
  t255 = (v9760 >> 0x3c)
  t256 = (v9769 >> 0x20)
  t257 = (v9771 >> (zext<64>(extract<7:0>(v9762)) & 0x3f))
  t258 = concat(extract<63:8>(v9734), ((((v9553 & extract<7:0>(v9684)) ^ extract<7:0>(v9684)) & extract<7:0>(v9725)) ^ extract<7:0>(v9725)))
  t259 = (v9778 ^ v9756)
  t260 = (v9792 * v9745)
  t261 = (v9805 ^ v9803)
  t262 = (v9807 * v9803)
  t263 = (v9818 >> 0x3c)
  t264 = (v9827 >> 0x20)
  t265 = (v9829 >> (zext<64>(extract<7:0>(v9820)) & 0x3f))
  t266 = (v9836 ^ v9814)
  t267 = (v9843 * v9803)
  t268 = (v9799 ^ v9850)
  t269 = (v9861 ^ v9854)
  t270 = (v9872 ^ v9870)
  t271 = (v9874 * v9870)
  t272 = (v9885 >> 0x3c)
  t273 = (v9894 >> 0x20)
  t274 = (v9896 >> (zext<64>(extract<7:0>(v9887)) & 0x3f))
  t275 = (v9903 ^ v9881)
  t276 = (v9910 * v9870)
  t277 = (v9917 ^ v9850)
  t278 = (v9928 ^ v9921)
  t279 = (v9700 ^ v9937)
  t280 = (v9939 * v9937)
  t281 = (v9950 >> 0x3c)
  t282 = (v9959 >> 0x20)
  t283 = (v9961 >> (zext<64>(extract<7:0>(v9952)) & 0x3f))
  t284 = (v9930 | v9863)
  t285 = (v9968 ^ v9946)
  t286 = (v9982 * v9937)
  t287 = (v9989 ^ v9850)
  t288 = (v10000 ^ v9993)
  t289 = concat(extract<63:8>(v9734), (((((v9553 & extract<7:0>(v9684)) ^ extract<7:0>(v9684)) & extract<7:0>(v9725)) ^ extract<7:0>(v9725)) ^ 0x1))
  t290 = (v10002 | v9975)
  t291 = concat(0x0, ((v10021 == 0) ? 0x1 : 0x0))
  t292 = concat(0x0, (((v10021 == 0) ? 0x1 : 0x0) & (((((v9553 & extract<7:0>(v9684)) ^ extract<7:0>(v9684)) & extract<7:0>(v9725)) ^ extract<7:0>(v9725)) ^ 0x1)))
  t293 = concat(extract<63:8>(v9682), (((v9553 & extract<7:0>(v9684)) ^ extract<7:0>(v9684)) & (((v10021 == 0) ? 0x1 : 0x0) & (((((v9553 & extract<7:0>(v9684)) ^ extract<7:0>(v9684)) & extract<7:0>(v9725)) ^ extract<7:0>(v9725)) ^ 0x1))))
  t294 = concat(extract<63:8>(v9682), ((((v9553 & extract<7:0>(v9684)) ^ extract<7:0>(v9684)) & (((v10021 == 0) ? 0x1 : 0x0) & (((((v9553 & extract<7:0>(v9684)) ^ extract<7:0>(v9684)) & extract<7:0>(v9725)) ^ extract<7:0>(v9725)) ^ 0x1))) ^ (((v10021 == 0) ? 0x1 : 0x0) & (((((v9553 & extract<7:0>(v9684)) ^ extract<7:0>(v9684)) & extract<7:0>(v9725)) ^ extract<7:0>(v9725)) ^ 0x1))))
  t295 = zext<?>(v10144)
  t296 = (v9621 * v10145)
  t297 = (v10191 - v10147)
  t298 = (v10147 + v3644)
  t299 = (v10215 + v10207)
  t300 = (v10217 + v10205)
  t301 = (v10244 - v10246)
  t302 = (v10248 * v9555)
  t303 = (v10256 + v10246)
  t304 = (v10260 + 0x2)
  t305 = (v10276 >> 0x28)
  t306 = zext<?>(v10287)
  t307 = zext<?>(v10290)
  t308 = zext<?>(v10295)
  t309 = (v10268 * v10145)
  t310 = zext<?>(v10308)
  t311 = zext<?>(v10317)
  t312 = (v10304 + 0xfffffffffffffffe)
  t313 = zext<?>(v10332)
  t314 = zext<?>(v10335)
  t315 = (v10343 & v10322)
  t316 = (v10322 >> 0x27)
  t317 = zext<?>(v10359)
  t318 = zext<?>(v10367)
  t319 = zext<?>(v10376)
  t320 = zext<?>(v10384)
  t321 = zext<?>(v10387)
  t322 = zext<?>(v10395)
  t323 = (v10400 - v10402)
  t324 = zext<?>(v10426)
  t325 = (v10427 + (v10345 * 0x2))
  t326 = concat(0x0, (((~(v10446) & ~(v10450)) == 1) ? 0x1 : 0x0))
  t327 = zext<?>(v10454)
  t328 = (v10463 << 0x28)
  t329 = (v10465 + v10435)
  t330 = (v10474 + 0x2)
  t331 = (v10472 & v10490)
  t332 = (v10482 & v10490)
  t333 = zext<?>(v10506)
  t334 = zext<?>(v10522)
  t335 = (v10523 << 0x29)
  t336 = (v10499 - v10418)
  t337 = (v10538 + v10531)
  t338 = (v10554 * v10398)
  t339 = (v10556 - v10418)
  t340 = -(v10418)
  t341 = (v10775 * v10777)
  t342 = (v10777 - v10767)
  t343 = (v10783 + v10791)
  t344 = (v10779 - v10767)
  t345 = (v10815 + v10791)
  t346 = zext<?>(v11466)
  t347 = (v11651 * v11649)
  t348 = (v11657 >> 0x20)
  t349 = (v11666 >> 0x3c)
  t350 = (v11659 >> (zext<64>(extract<7:0>(v11668)) & 0x3f))
  t351 = (v11675 ^ v11653)
  t352 = (v11684 * v11649)
  t353 = (v11691 ^ v11639)
  t354 = (v11647 * v11695)
  t355 = (v11741 ^ v11682)
  t356 = (v11752 | v11745)
  t357 = (v11761 * v11695)
  t358 = (v11767 ^ v11763)
  t359 = (v11645 * v11695)
  t360 = (v11776 ^ v11643)
  t361 = zext<?>(v11809)
  t362 = (((~(v11848) & ~(v11852)) == 1) ? v11754 : v11838)
  t363 = (v11856 + v11780)
  t364 = zext<?>(v11860)
  t365 = (v11858 << (zext<64>(extract<7:0>(v11780)) & 0x3f))
  t366 = (v11870 * v11695)
  t367 = (v11639 ^ v11876)
  t368 = (v11878 ^ v11872)
  t369 = (v11892 * v11695)
  t370 = (v11898 - v11894)
  t371 = extract<63:56>(v2056)
  t372 = extract<55:48>(v2056)
  t373 = extract<47:40>(v2056)
  t374 = extract<39:32>(v2056)
  t375 = extract<31:24>(v2056)
  t376 = extract<23:16>(v2056)
  t377 = extract<15:8>(v2056)
  t378 = extract<63:56>(v2055)
  t379 = extract<55:48>(v2055)
  t380 = extract<47:40>(v2055)
  t381 = extract<39:32>(v2055)
  t382 = extract<31:24>(v2055)
  t383 = extract<23:16>(v2055)
  t384 = extract<15:8>(v2055)
  t385 = extract<63:56>(v2049)
  t386 = extract<55:48>(v2049)
  t387 = extract<47:40>(v2049)
  t388 = extract<39:32>(v2049)
  t389 = extract<31:24>(v2049)
  t390 = extract<23:16>(v2049)
  t391 = extract<15:8>(v2049)
  t392 = extract<63:56>(v2053)
  t393 = extract<55:48>(v2053)
  t394 = extract<47:40>(v2053)
  t395 = extract<39:32>(v2053)
  t396 = extract<31:24>(v2053)
  t397 = extract<23:16>(v2053)
  t398 = extract<15:8>(v2053)
  t399 = extract<63:56>(v2054)
  t400 = extract<55:48>(v2054)
  t401 = extract<47:40>(v2054)
  t402 = extract<39:32>(v2054)
  t403 = extract<31:24>(v2054)
  t404 = extract<23:16>(v2054)
  t405 = extract<15:8>(v2054)
  t406 = extract<63:56>(v2050)
  t407 = extract<55:48>(v2050)
  t408 = extract<47:40>(v2050)
  t409 = extract<39:32>(v2050)
  t410 = extract<31:24>(v2050)
  t411 = extract<23:16>(v2050)
  t412 = extract<15:8>(v2050)
  t413 = extract<63:56>(v2059)
  t414 = extract<55:48>(v2059)
  t415 = extract<47:40>(v2059)
  t416 = extract<39:32>(v2059)
  t417 = extract<31:24>(v2059)
  t418 = extract<23:16>(v2059)
  t419 = extract<15:8>(v2059)
  t420 = extract<63:56>(v2058)
  t421 = extract<55:48>(v2058)
  t422 = extract<47:40>(v2058)
  t423 = extract<39:32>(v2058)
  t424 = extract<31:24>(v2058)
  t425 = extract<23:16>(v2058)
  t426 = extract<15:8>(v2058)
  t427 = extract<63:56>(v2057)
  t428 = extract<55:48>(v2057)
  t429 = extract<47:40>(v2057)
  t430 = extract<39:32>(v2057)
  t431 = extract<31:24>(v2057)
  t432 = extract<23:16>(v2057)
  t433 = extract<15:8>(v2057)
  t434 = extract<63:56>(v2048)
  t435 = extract<55:48>(v2048)
  t436 = extract<47:40>(v2048)
  t437 = extract<39:32>(v2048)
  t438 = extract<31:24>(v2048)
  t439 = extract<23:16>(v2048)
  t440 = extract<15:8>(v2048)
  t441 = extract<63:56>(v2051)
  t442 = extract<55:48>(v2051)
  t443 = extract<47:40>(v2051)
  t444 = extract<39:32>(v2051)
  t445 = extract<31:24>(v2051)
  t446 = extract<23:16>(v2051)
  t447 = extract<15:8>(v2051)
  t448 = extract<31:0>(v2794)
  t449 = (v2863 & 0x1ffff)
  t450 = (v2866 + v2866)
  t451 = (extract<31:0>(v2896) & 0x1ffff)
  t452 = extract<31:0>(v2911)
  t453 = (v2918 & 0x1)
  t454 = extract<31:0>((v2922 + (v2904 * 0x2)))
  t455 = (extract<31:0>(v2911) & 0x7ffc0000)
  t456 = (v2932 | v2929)
  t457 = (v2875 - v2892)
  t458 = (extract<31:0>(v2963) + v2940)
  t459 = (v2965 >> 0x1)
  t460 = (v3045 + 0xc00)
  t461 = (v2992 - v3014)
  t462 = (v3031 - v3014)
  t463 = ((v3053 + extract<31:0>(v3077)) + zext<?>(v3081))
  t464 = extract<63:56>(v3166)
  t465 = extract<55:48>(v3166)
  t466 = extract<47:40>(v3166)
  t467 = extract<39:32>(v3166)
  t468 = extract<31:24>(v3166)
  t469 = extract<23:16>(v3166)
  t470 = extract<15:8>(v3166)
  t471 = extract<63:56>(v3205)
  t472 = extract<55:48>(v3205)
  t473 = extract<47:40>(v3205)
  t474 = extract<39:32>(v3205)
  t475 = extract<31:24>(v3205)
  t476 = extract<23:16>(v3205)
  t477 = extract<15:8>(v3205)
  t478 = extract<63:56>(v3244)
  t479 = extract<55:48>(v3244)
  t480 = extract<47:40>(v3244)
  t481 = extract<39:32>(v3244)
  t482 = extract<31:24>(v3244)
  t483 = extract<23:16>(v3244)
  t484 = extract<15:8>(v3244)
  t485 = extract<63:56>(v3257)
  t486 = extract<55:48>(v3257)
  t487 = extract<47:40>(v3257)
  t488 = extract<39:32>(v3257)
  t489 = extract<31:24>(v3257)
  t490 = extract<23:16>(v3257)
  t491 = extract<15:8>(v3257)
  t492 = extract<63:56>(v3322)
  t493 = extract<55:48>(v3322)
  t494 = extract<47:40>(v3322)
  t495 = extract<39:32>(v3322)
  t496 = extract<31:24>(v3322)
  t497 = extract<23:16>(v3322)
  t498 = extract<15:8>(v3322)
  t499 = extract<63:56>(v3337)
  t500 = extract<55:48>(v3337)
  t501 = extract<47:40>(v3337)
  t502 = extract<39:32>(v3337)
  t503 = extract<31:24>(v3337)
  t504 = extract<23:16>(v3337)
  t505 = extract<15:8>(v3337)
  t506 = extract<63:56>(v3350)
  t507 = extract<55:48>(v3350)
  t508 = extract<47:40>(v3350)
  t509 = extract<39:32>(v3350)
  t510 = extract<31:24>(v3350)
  t511 = extract<23:16>(v3350)
  t512 = extract<15:8>(v3350)
  t513 = extract<31:0>((v3054 + v3077))
  t514 = extract<63:56>(v3694)
  t515 = extract<55:48>(v3694)
  t516 = extract<47:40>(v3694)
  t517 = extract<39:32>(v3694)
  t518 = extract<31:24>(v3694)
  t519 = extract<23:16>(v3694)
  t520 = extract<15:8>(v3694)
  t521 = extract<63:56>(v2983)
  t522 = extract<55:48>(v2983)
  t523 = extract<47:40>(v2983)
  t524 = extract<39:32>(v2983)
  t525 = extract<31:24>(v2983)
  t526 = extract<23:16>(v2983)
  t527 = extract<15:8>(v2983)
  t528 = (v3847 - v3087)
  t529 = ((v3053 + extract<31:0>(v3077)) + zext<?>(v3856))
  t530 = extract<63:56>(v3953)
  t531 = extract<55:48>(v3953)
  t532 = extract<47:40>(v3953)
  t533 = extract<39:32>(v3953)
  t534 = extract<31:24>(v3953)
  t535 = extract<23:16>(v3953)
  t536 = extract<15:8>(v3953)
  t537 = (v4080 - v3862)
  t538 = ((v3053 + extract<31:0>(v3875)) + zext<?>(v4089))
  t539 = (v4396 - v4095)
  t540 = ((v3053 + concat(v3882, v3883, v3884, v3885)) + zext<?>(v4405))
  t541 = extract<63:56>(v6939)
  t542 = extract<55:48>(v6939)
  t543 = extract<47:40>(v6939)
  t544 = extract<39:32>(v6939)
  t545 = extract<31:24>(v6939)
  t546 = extract<23:16>(v6939)
  t547 = extract<15:8>(v6939)
  t548 = extract<31:0>(v6939)
  t549 = -(v6957)
  t550 = extract<63:56>(v6961)
  t551 = extract<55:48>(v6961)
  t552 = extract<47:40>(v6961)
  t553 = extract<39:32>(v6961)
  t554 = extract<31:24>(v6960)
  t555 = extract<23:16>(v6960)
  t556 = extract<15:8>(v6960)
  t557 = extract<63:56>(v6984)
  t558 = extract<55:48>(v6984)
  t559 = extract<47:40>(v6984)
  t560 = extract<39:32>(v6984)
  t561 = extract<31:24>(v6984)
  t562 = extract<23:16>(v6984)
  t563 = extract<15:8>(v6984)
  t564 = (v7014 - 0x1)
  t565 = ((v6960 + 0xffffffff) + zext<?>(v7023))
  t566 = (v7050 - v7014)
  t567 = (v7031 + zext<?>(v7059))
  t568 = (v7065 >> 0x16)
  t569 = (v7074 & 0x1)
  t570 = extract<31:0>(v7092)
  t571 = extract<63:56>(v7092)
  t572 = extract<55:48>(v7092)
  t573 = extract<47:40>(v7092)
  t574 = extract<39:32>(v7092)
  t575 = extract<31:24>(v7092)
  t576 = extract<23:16>(v7092)
  t577 = extract<15:8>(v7092)
  t578 = extract<31:0>(v7102)
  t579 = ((extract<7:0>(v7102) & ((((extract<7:0>(v7092) & extract<7:0>(v7082)) ^ extract<7:0>(v7082)) ^ 0x1) & ((v6931 == 0) ? 0x1 : 0x0))) ^ ((((extract<7:0>(v7092) & extract<7:0>(v7082)) ^ extract<7:0>(v7082)) ^ 0x1) & ((v6931 == 0) ? 0x1 : 0x0)))
  t580 = zext<?>(v7270)
  t581 = extract<31:24>(v7271)
  t582 = extract<23:16>(v7271)
  t583 = extract<15:8>(v7271)
  t584 = extract<31:0>(v7404)
  t585 = (extract<31:0>(v8080) & 0x65b2e8)
  t586 = (v8095 - v8064)
  t587 = (extract<31:0>(v8117) | v8087)
  t588 = (v8064 - v8000)
  t589 = (extract<31:0>(v8073) + zext<?>(v8129))
  t590 = (v8135 - v8119)
  t591 = (v8144 + 0x72d974)
  t592 = (~(v7270) | 0x1)
  t593 = zext<?>(v8623)
  t594 = (v8624 & 0xb9)
  t595 = (v8627 & 0x1)
  t596 = extract<63:56>(v8691)
  t597 = extract<55:48>(v8691)
  t598 = extract<47:40>(v8691)
  t599 = extract<39:32>(v8691)
  t600 = extract<31:24>(v8658)
  t601 = extract<23:16>(v8658)
  t602 = extract<15:8>(v8658)
  t603 = extract<63:56>(v8725)
  t604 = extract<55:48>(v8725)
  t605 = extract<47:40>(v8725)
  t606 = extract<39:32>(v8725)
  t607 = extract<31:24>(v8725)
  t608 = extract<23:16>(v8725)
  t609 = extract<15:8>(v8725)
  t610 = extract<63:56>(v8744)
  t611 = extract<55:48>(v8744)
  t612 = extract<47:40>(v8744)
  t613 = extract<39:32>(v8744)
  t614 = extract<31:24>(v8744)
  t615 = extract<23:16>(v8744)
  t616 = extract<15:8>(v8744)
  t617 = extract<31:0>(v8941)
  t618 = (v8959 & 0x7)
  t619 = extract<63:56>(v8983)
  t620 = extract<55:48>(v8983)
  t621 = extract<47:40>(v8983)
  t622 = extract<39:32>(v8983)
  t623 = extract<31:24>(v8983)
  t624 = extract<23:16>(v8983)
  t625 = extract<15:8>(v8983)
  t626 = extract<63:56>(v9002)
  t627 = extract<55:48>(v9002)
  t628 = extract<47:40>(v9002)
  t629 = extract<39:32>(v9002)
  t630 = extract<31:24>(v9002)
  t631 = extract<23:16>(v9002)
  t632 = extract<15:8>(v9002)
  t633 = (v6984 - v8976)
  t634 = (extract<31:0>(v9039) + extract<31:0>(v9037))
  t635 = (v9009 - v8976)
  t636 = (v9041 - extract<31:0>(v9065))
  t637 = extract<63:56>(v9068)
  t638 = extract<55:48>(v9068)
  t639 = extract<47:40>(v9068)
  t640 = extract<39:32>(v9068)
  t641 = extract<31:24>(v9067)
  t642 = extract<23:16>(v9067)
  t643 = extract<15:8>(v9067)
  t644 = (v6960 - extract<31:0>(v9037))
  t645 = extract<63:56>(v9131)
  t646 = extract<55:48>(v9131)
  t647 = extract<47:40>(v9131)
  t648 = extract<39:32>(v9131)
  t649 = extract<31:24>(v9130)
  t650 = extract<23:16>(v9130)
  t651 = extract<15:8>(v9130)
  t652 = (v9160 - 0x7)
  t653 = (v9169 - 0xb)
  t654 = extract<31:0>(v9065)
  t655 = ((v9201 + v9130) + zext<?>(v9195))
  t656 = (v9204 - extract<31:0>(v9191))
  t657 = (v9213 >> 0x16)
  t658 = (v9222 & 0x1)
  t659 = extract<31:0>(v9238)
  t660 = extract<31:0>(v9534)
  t661 = ((extract<7:0>(v9534) & (((v9521 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9238) & extract<7:0>(v9230)) ^ extract<7:0>(v9230))))) ^ (((v9521 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9238) & extract<7:0>(v9230)) ^ extract<7:0>(v9230)))))
  t662 = zext<?>(v9553)
  t663 = extract<31:0>((v9065 + v9629))
  t664 = (v9631 * v9554)
  t665 = (v9593 - v9600)
  t666 = ((v9130 + extract<31:0>(v9065)) + zext<?>(v9641))
  t667 = (v9600 - 0x1)
  t668 = ((v9647 + 0xffffffff) + zext<?>(v9658))
  t669 = (v9664 - v9634)
  t670 = (v9673 + 0x3fffff)
  t671 = (v9708 >> 0x16)
  t672 = (v9717 & 0x1)
  t673 = extract<31:0>(v9693)
  t674 = extract<63:56>(v10070)
  t675 = extract<55:48>(v10070)
  t676 = extract<47:40>(v10070)
  t677 = extract<39:32>(v10070)
  t678 = extract<31:24>(v10070)
  t679 = extract<23:16>(v10070)
  t680 = extract<15:8>(v10070)
  t681 = extract<63:56>(v10083)
  t682 = extract<55:48>(v10083)
  t683 = extract<47:40>(v10083)
  t684 = extract<39:32>(v10083)
  t685 = extract<31:24>(v10083)
  t686 = extract<23:16>(v10083)
  t687 = extract<15:8>(v10083)
  t688 = extract<63:56>(v8951)
  t689 = extract<55:48>(v8951)
  t690 = extract<47:40>(v8951)
  t691 = extract<39:32>(v8951)
  t692 = extract<31:24>(v8951)
  t693 = extract<23:16>(v8951)
  t694 = extract<15:8>(v8951)
  t695 = ((((v9553 & extract<7:0>(v9684)) ^ extract<7:0>(v9684)) & (((v10021 == 0) ? 0x1 : 0x0) & (((((v9553 & extract<7:0>(v9684)) ^ extract<7:0>(v9684)) & extract<7:0>(v9725)) ^ extract<7:0>(v9725)) ^ 0x1))) ^ (((v10021 == 0) ? 0x1 : 0x0) & (((((v9553 & extract<7:0>(v9684)) ^ extract<7:0>(v9684)) & extract<7:0>(v9725)) ^ extract<7:0>(v9725)) ^ 0x1)))
  t696 = zext<?>(v10143)
  t697 = extract<63:56>(v10225)
  t698 = extract<55:48>(v10225)
  t699 = extract<47:40>(v10225)
  t700 = extract<39:32>(v10225)
  t701 = extract<31:24>(v10225)
  t702 = extract<23:16>(v10225)
  t703 = extract<15:8>(v10225)
  t704 = extract<31:0>((v10278 + (v10285 * 0x2)))
  t705 = (v9554 * v10287)
  t706 = (v10287 - v10290)
  t707 = (v10295 + 0xff800001)
  t708 = (v10308 * v10144)
  t709 = extract<31:0>(v10322)
  t710 = (v10332 & 0xfffff)
  t711 = (extract<31:0>(v10352) & 0x1)
  t712 = (v10317 + 0x7fffff)
  t713 = (0xfffff & v10367)
  t714 = extract<31:0>((v10360 + (v10377 * 0x2)))
  t715 = (v10367 & 0xf00000)
  t716 = extract<31:0>((v10385 + (v10388 * 0x2)))
  t717 = (v10335 + v10335)
  t718 = (v10427 - v10435)
  t719 = (extract<31:0>(v10452) + v10395)
  t720 = (v10454 >> 0x1)
  t721 = (v10499 - v10492)
  t722 = (v10506 + zext<?>(v10516))
  t723 = extract<63:56>(v10737)
  t724 = extract<55:48>(v10737)
  t725 = extract<47:40>(v10737)
  t726 = extract<39:32>(v10737)
  t727 = extract<31:24>(v10737)
  t728 = extract<23:16>(v10737)
  t729 = extract<15:8>(v10737)
  t730 = concat(v10073, v10074, v10075, v10076, v10077, v10078, v10079, v10080, v10086, v10087, v10088, v10089, v10090, v10091, v10092, v10093)
  t731 = extract<63:56>(v11460)
  t732 = extract<55:48>(v11460)
  t733 = extract<47:40>(v11460)
  t734 = extract<39:32>(v11460)
  t735 = extract<31:24>(v11460)
  t736 = extract<23:16>(v11460)
  t737 = extract<15:8>(v11460)
  t738 = extract<63:56>(v11469)
  t739 = extract<55:48>(v11469)
  t740 = extract<47:40>(v11469)
  t741 = extract<39:32>(v11469)
  t742 = extract<31:24>(v11469)
  t743 = extract<23:16>(v11469)
  t744 = extract<15:8>(v11469)
  t745 = extract<63:56>(v11464)
  t746 = extract<55:48>(v11464)
  t747 = extract<47:40>(v11464)
  t748 = extract<39:32>(v11464)
  t749 = extract<31:24>(v11464)
  t750 = extract<23:16>(v11464)
  t751 = extract<15:8>(v11464)
  t752 = extract<63:56>(v11499)
  t753 = extract<55:48>(v11499)
  t754 = extract<47:40>(v11499)
  t755 = extract<39:32>(v11499)
  t756 = extract<31:24>(v11499)
  t757 = extract<23:16>(v11499)
  t758 = extract<15:8>(v11499)
  t759 = extract<63:56>(v11489)
  t760 = extract<55:48>(v11489)
  t761 = extract<47:40>(v11489)
  t762 = extract<39:32>(v11489)
  t763 = extract<31:24>(v11489)
  t764 = extract<23:16>(v11489)
  t765 = extract<15:8>(v11489)
  t766 = extract<63:56>(v11503)
  t767 = extract<55:48>(v11503)
  t768 = extract<47:40>(v11503)
  t769 = extract<39:32>(v11503)
  t770 = extract<31:24>(v11503)
  t771 = extract<23:16>(v11503)
  t772 = extract<15:8>(v11503)
  t773 = extract<63:56>(v11454)
  t774 = extract<55:48>(v11454)
  t775 = extract<47:40>(v11454)
  t776 = extract<39:32>(v11454)
  t777 = extract<31:24>(v11454)
  t778 = extract<23:16>(v11454)
  t779 = extract<15:8>(v11454)
  t780 = (v11754 - v11769)
  t781 = extract<31:0>(v11780)
  t782 = -(v11821)
  t783 = extract<7:0>(v11863)
  t784 = (0x2 * extract<7:0>(v11863))
  t785 = (0x3 * extract<7:0>(v11863))
  t786 = (0x4 * extract<7:0>(v11863))
  t787 = (0x5 * extract<7:0>(v11863))
  t788 = (0x6 * extract<7:0>(v11863))
  t789 = (0x7 * extract<7:0>(v11863))
  t790 = (0x8 * extract<7:0>(v11863))
  t791 = (0x9 * extract<7:0>(v11863))
  t792 = (0xa * extract<7:0>(v11863))
  t793 = (0xb * extract<7:0>(v11863))
  t794 = (0xc * extract<7:0>(v11863))
  t795 = (0xd * extract<7:0>(v11863))
  t796 = (0xe * extract<7:0>(v11863))
  t797 = (0xf * extract<7:0>(v11863))
  t798 = (0x10 * extract<7:0>(v11863))
  t799 = (0x11 * extract<7:0>(v11863))
  t800 = (0x12 * extract<7:0>(v11863))
  t801 = (0x13 * extract<7:0>(v11863))
  t802 = (0x14 * extract<7:0>(v11863))
  t803 = (0x15 * extract<7:0>(v11863))
  t804 = (0x16 * extract<7:0>(v11863))
  t805 = (0x17 * extract<7:0>(v11863))
  t806 = (0x18 * extract<7:0>(v11863))
  t807 = (0x19 * extract<7:0>(v11863))
  t808 = (0x1a * extract<7:0>(v11863))
  t809 = (0x1b * extract<7:0>(v11863))
  t810 = (0x1c * extract<7:0>(v11863))
  t811 = (0x1d * extract<7:0>(v11863))
  t812 = (0x1e * extract<7:0>(v11863))
  t813 = (0x1f * extract<7:0>(v11863))
  t814 = (0x20 * extract<7:0>(v11863))
  t815 = (0x21 * extract<7:0>(v11863))
  t816 = (0x22 * extract<7:0>(v11863))
  t817 = (0x23 * extract<7:0>(v11863))
  t818 = (0x24 * extract<7:0>(v11863))
  t819 = (0x25 * extract<7:0>(v11863))
  t820 = (0x26 * extract<7:0>(v11863))
  t821 = (0x27 * extract<7:0>(v11863))
  t822 = (0x28 * extract<7:0>(v11863))
  t823 = (0x29 * extract<7:0>(v11863))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x182283976: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x182278cb4: mov rbp, rsp
    rbp = v2770;

    // 0x182278cc3: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2053;

    // 0x182278cc8: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x182278d0f: mov esi, ecx
    rsi = t1;

    // 0x182278d11: and esi, edx
    rsi = t2;

    // 0x182278d13: add esi, esi
    rsi = t3;

    // 0x182278d1f: and rax, rcx
    rax = t4;

    // 0x182278d22: lea rax, [rsi + rax*2]
    rax = t5;

    // 0x182278d26: mov rdi, rcx
    rdi = v2794;

    // 0x182278d29: shr rdi, 0x22
    rdi = t6;

    // 0x182278d2d: and edi, edx
    rdi = t7;

    // 0x182278d2f: shr rcx, 0x21
    rcx = t8;

    // 0x182278d33: mov edx, ecx
    rdx = t9;

    // 0x182278d35: and edx, 1
    rdx = t10;

    // 0x182278d38: lea edx, [rdx + rdi*2]
    rdx = t11;

    // 0x182278d3b: and ecx, 0x7ffc0000
    rcx = t12;

    // 0x182278d41: or ecx, edx
    rcx = t13;

    // 0x182278d48: seta dil
    rdi = t14;

    // 0x182278d4c: add edi, ecx
    rdi = t15;

    // 0x182278d4e: mov r14, rdi
    r14 = v2966;

    // 0x182278d51: shl r14, 0x22
    r14 = t16;

    // 0x182278d55: or r14, rax
    r14 = t17;

    // 0x182278d62: and rax, r14
    rax = t18;

    // 0x182278d69: lea r9, [r14 + r8]
    r9 = t19;

    // 0x182278d77: and r9, rdx
    r9 = t20;

    // 0x182278d7a: lea rsi, [r8 + r14]
    rsi = t21;

    // 0x182278d7e: add rsi, 0x2e
    rsi = t22;

    // 0x182278d82: and rsi, rdx
    rsi = t23;

    // 0x182278d89: shr edi, 1
    rdi = t24;

    // 0x182278d8b: add edi, r8d
    rdi = t25;

    // 0x182278d94: seta r8b
    r8 = t26;

    // 0x182278d9b: mov r11, r9
    r11 = v3014;

    // 0x182278d9e: mov r9d, edi
    r9 = t25;

    // 0x182278da1: adc r9d, r8d
    r9 = t27;

    // 0x182278da4: shl r9, 0x23
    r9 = t28;

    // 0x182278da8: or r9, rsi
    r9 = t29;

    // 0x182278db8: mov rcx, r12
    rcx = v2673;

    // 0x182278dcf: mov rax, rdx
    rax = v3135;

    // 0x182278dd2: mov r15, rdx
    r15 = v3135;

    // 0x182278dd5: sub rax, r9
    rax = t30;

    // 0x182278ddc: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x182278de6: mov rdx, qword ptr [rcx + 8]
    rdx = v2056;

    // 0x182278e01: mov rdx, qword ptr [rcx + 0x30]
    rdx = v2049;

    // 0x182278e22: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2054;

    // 0x182278e2d: mov rdx, qword ptr [rcx + 0x68]
    rdx = v2050;

    // 0x182278e5e: mov rdx, qword ptr [rcx + 0xd8]
    rdx = v2059;

    // 0x182278e6c: mov rsi, qword ptr [rcx + 0x148]
    rsi = v2484;

    // 0x182278e73: mov rdx, qword ptr [rcx + 0x160]
    rdx = v2048;

    // 0x182278e81: mov rdx, qword ptr [rcx + 0x168]
    rdx = v2051;

    // 0x182278eab: mov rdx, qword ptr [rcx + 0x188]
    rdx = v2598;

    // 0x182278eb9: mov rdx, qword ptr [rcx + 0x190]
    rdx = v2652;

    // 0x182278ece: mov r10, qword ptr [rcx + 0x130]
    r10 = v2057;

    // 0x182278ee6: mov r9, r15
    r9 = v3139;

    // 0x182278ee9: mov rdx, rsi
    rdx = v3335;

    // 0x182278eef: mov r12, r9
    r12 = v3452;

    // 0x182278f0a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2829;

    // 0x182278f15: imul rcx, r12
    rcx = v3483;

    // 0x182278f4b: imul rcx, r12
    rcx = v3547;

    // 0x182278f68: lea r12d, [rdi + r8]
    r12 = t31;

    // 0x182278f6c: shl r12, 0x23
    r12 = t32;

    // 0x182278f70: or r12, r11
    r12 = t33;

    // 0x182278f83: sub rax, r12
    rax = t34;

    // 0x182278f90: add rdx, rax
    rdx = t35;

    // 0x182278fbf: add r10, rcx
    r10 = t36;

    // 0x182278fd2: mov rcx, r15
    rcx = v3139;

    // 0x182278fd5: sub rcx, r12
    rcx = t37;

    // 0x182278fd8: sub rcx, rdx
    rcx = v3721;

    // 0x182278fe4: mov r10, qword ptr [rbp - 0x80]
    r10 = v3283;

    // 0x182278fe8: sub r9, r10
    r9 = v3741;

    // 0x182278ff0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3270;

    // 0x182278ff4: sbb rax, rsi
    rax = v3753;

    // 0x182278ff7: add rdx, r12
    rdx = v3600;

    // 0x182279002: add r9, r10
    r9 = v3743;

    // 0x18227901b: mov r10, qword ptr [rbp - 0x30]
    r10 = v2792;

    // 0x182279023: lea rax, [r10 + r14]
    rax = t38;

    // 0x182279027: add rax, 0x10
    rax = t39;

    // 0x182279035: and rax, rcx
    rax = t40;

    // 0x18227903b: mov r15, r11
    r15 = v3087;

    // 0x18227903e: mov ecx, edi
    rcx = t25;

    // 0x182279040: adc ecx, r8d
    rcx = t41;

    // 0x182279043: mov r11, r8
    r11 = v3077;

    // 0x18227904a: shl rcx, 0x23
    rcx = t42;

    // 0x18227904e: or rcx, rax
    rcx = t43;

    // 0x18227905e: mov r12, qword ptr [rbp - 0x38]
    r12 = v3450;

    // 0x182279065: sub rax, rcx
    rax = t44;

    // 0x182279072: add rdx, rax
    rdx = t45;

    // 0x182279080: sub rax, rcx
    rax = t46;

    // 0x182279083: add rcx, rdx
    rcx = v3895;

    // 0x18227908a: sub rax, rdx
    rax = v3945;

    // 0x182279092: mov r9, qword ptr [rbp - 0x10]
    r9 = v2829;

    // 0x1822790a6: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3192;

    // 0x1822790aa: sub rcx, rsi
    rcx = v3988;

    // 0x1822790b9: mov r8, qword ptr [rbp - 0x40]
    r8 = v3179;

    // 0x1822790bd: sbb rdx, r8
    rdx = v4011;

    // 0x1822790c8: mov r13, rbx
    r13 = v2859;

    // 0x1822790cb: add rcx, rsi
    rcx = v4001;

    // 0x1822790df: lea rcx, [r10 + r14]
    rcx = t38;

    // 0x1822790e3: add rcx, 0x20
    rcx = t47;

    // 0x1822790e7: mov r8, r10
    r8 = v3822;

    // 0x1822790f4: and rcx, rdx
    rcx = t48;

    // 0x1822790fa: mov r14, r15
    r14 = v3862;

    // 0x1822790fd: mov esi, edi
    rsi = t25;

    // 0x1822790ff: adc esi, r11d
    rsi = t49;

    // 0x182279102: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3953;

    // 0x18227910b: shl rsi, 0x23
    rsi = t50;

    // 0x18227910f: or rsi, rcx
    rsi = t51;

    // 0x18227911c: mov r11, qword ptr [rbp - 0x70]
    r11 = v2796;

    // 0x182279141: sub rax, rsi
    rax = t52;

    // 0x18227914f: mov rbx, r15
    rbx = v4206;

    // 0x182279152: sub rbx, rsi
    rbx = t53;

    // 0x182279155: sub rbx, rax
    rbx = v4210;

    // 0x182279192: mov r10, qword ptr [rbp - 0x48]
    r10 = v3309;

    // 0x182279196: sub rcx, r10
    rcx = v4259;

    // 0x182279199: mov rdx, r9
    rdx = v4278;

    // 0x18227919c: mov r9, qword ptr [rbp - 0x20]
    r9 = v3296;

    // 0x1822791a0: sbb rdx, r9
    rdx = v4307;

    // 0x1822791ab: add rcx, r10
    rcx = v4297;

    // 0x1822791b1: add rax, rsi
    rax = v4136;

    // 0x1822791c7: mov rax, qword ptr [rbp - 0x28]
    rax = v2983;

    // 0x1822791cb: add rax, r8
    rax = t54;

    // 0x1822791ce: add rax, 0x36
    rax = t55;

    // 0x1822791dc: and rax, rcx
    rax = t56;

    // 0x1822791e2: adc edi, dword ptr [rbp - 0x78]
    rdi = t57;

    // 0x1822791e5: shl rdi, 0x23
    rdi = t58;

    // 0x1822791e9: or rdi, rax
    rdi = t59;

    // 0x1822791ec: mov rax, r15
    rax = v4206;

    // 0x1822791ef: sub rax, rdi
    rax = t60;

    // 0x1822791fa: mov r14, r11
    r14 = v4145;

    // 0x18227921d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3452;

    // 0x182279238: add rax, rcx
    rax = v4516;

    // 0x182279281: mov rdx, r12
    rdx = v3911;

    // 0x1822792ab: mov rsi, rax
    rsi = v4640;

    // 0x1822792c1: mov r12, qword ptr [rbp - 0x10]
    r12 = v2829;

    // 0x1822792cd: mov r13, r15
    r13 = v4206;

    // 0x1822792da: mov r10, r14
    r10 = v4676;

    // 0x1822792dd: xor r10, rdi
    r10 = v4680;

    // 0x1822792e4: mov rcx, r10
    rcx = v4691;

    // 0x1822792eb: mov rsi, r10
    rsi = v4691;

    // 0x182279302: mov r11, r14
    r11 = v4676;

    // 0x182279305: xor r11, r10
    r11 = v4727;

    // 0x18227930c: mov rcx, r11
    rcx = v4738;

    // 0x182279313: mov rbx, r11
    rbx = v4738;

    // 0x182279350: mov r10, r14
    r10 = v4676;

    // 0x182279353: xor r10, rdi
    r10 = v4817;

    // 0x18227935a: mov rcx, r10
    rcx = v4828;

    // 0x182279361: mov r11, r10
    r11 = v4828;

    // 0x18227939f: mov r10, r14
    r10 = v4676;

    // 0x1822793a2: xor r10, rdi
    r10 = v4914;

    // 0x1822793a9: mov rcx, r10
    rcx = v4925;

    // 0x1822793b0: mov r11, r10
    r11 = v4925;

    // 0x1822793dd: mov rcx, rdi
    rcx = v4998;

    // 0x1822793fe: imul r9, r10
    r9 = v4662;

    // 0x182279413: mov rdx, r14
    rdx = v4676;

    // 0x182279423: add r8, r14
    r8 = v5076;

    // 0x182279429: mov rcx, r14
    rcx = v4676;

    // 0x18227944d: mov r9, r11
    r9 = v5145;

    // 0x182279454: mov rdi, r11
    rdi = v5145;

    // 0x18227945a: mov r8, r10
    r8 = v5065;

    // 0x182279460: mov r10, r14
    r10 = v4676;

    // 0x182279463: sub r10, r11
    r10 = v5191;

    // 0x182279466: mov r15, r10
    r15 = v5193;

    // 0x18227946c: mov rbx, r8
    rbx = v5182;

    // 0x182279489: add r10, rdi
    r10 = v5254;

    // 0x18227949e: mov r10, r14
    r10 = v4676;

    // 0x1822794a7: sub r11, r14
    r11 = v5145;

    // 0x1822794b1: mov r14, r11
    r14 = v5320;

    // 0x1822794ed: or r8, r15
    r8 = v5203;

    // 0x1822794fa: mov r14, r8
    r14 = v5449;

    // 0x1822794fd: xor r14, rdi
    r14 = v5456;

    // 0x182279504: mov rcx, r14
    rcx = v5467;

    // 0x18227950b: mov r15, r14
    r15 = v5467;

    // 0x182279522: mov r13, r8
    r13 = v5449;

    // 0x182279525: xor r13, r14
    r13 = v5503;

    // 0x18227952c: mov rcx, r13
    rcx = v5514;

    // 0x182279533: mov r12, r13
    r12 = v5514;

    // 0x182279555: mov r14, r8
    r14 = v5449;

    // 0x182279558: xor r14, rdi
    r14 = v5565;

    // 0x18227955f: mov rcx, r14
    rcx = v5576;

    // 0x182279566: mov r13, r14
    r13 = v5576;

    // 0x1822795a1: xor r8, r14
    r8 = v5648;

    // 0x1822795a8: mov rcx, r8
    rcx = v5657;

    // 0x1822795af: mov r12, r8
    r12 = v5657;

    // 0x1822795e7: or rcx, qword ptr [rbp - 0x20]
    rcx = v5745;

    // 0x1822795eb: imul rcx, rax
    rcx = v5147;

    // 0x1822795f2: mov rbx, rcx
    rbx = v5769;

    // 0x1822795ff: mov r11, qword ptr [rbp - 0x30]
    r11 = v2792;

    // 0x182279603: mov rdx, r11
    rdx = v5781;

    // 0x18227960d: mov rcx, rdx
    rcx = v5792;

    // 0x182279614: mov rdi, rdx
    rdi = v5792;

    // 0x182279621: mov r9, rdi
    r9 = v5821;

    // 0x18227962e: mov r8, r11
    r8 = v5781;

    // 0x182279638: mov rcx, r8
    rcx = v5841;

    // 0x18227963f: mov rdx, r8
    rdx = v5841;

    // 0x18227965e: mov rdi, r11
    rdi = v5781;

    // 0x182279668: mov rcx, rdi
    rcx = v5896;

    // 0x18227966f: mov r8, rdi
    r8 = v5896;

    // 0x18227969a: mov r8, r11
    r8 = v5781;

    // 0x1822796a4: mov rcx, r8
    rcx = v5963;

    // 0x1822796ab: mov r10, r8
    r10 = v5963;

    // 0x182279701: mov r8, r11
    r8 = v5781;

    // 0x18227970b: mov rcx, r8
    rcx = v6089;

    // 0x182279712: mov r10, r8
    r10 = v6089;

    // 0x182279738: mov r9, rdx
    r9 = v6153;

    // 0x182279745: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3389;

    // 0x18227974c: mov rdi, r8
    rdi = v6159;

    // 0x18227974f: xor rdi, rdx
    rdi = v6157;

    // 0x182279756: mov rcx, rdi
    rcx = v6170;

    // 0x18227975d: mov r10, rdi
    r10 = v6170;

    // 0x18227977f: mov rdi, r8
    rdi = v6159;

    // 0x182279782: mov rbx, r8
    rbx = v6159;

    // 0x182279785: xor rdi, rdx
    rdi = v6228;

    // 0x18227978c: mov rcx, rdi
    rcx = v6241;

    // 0x182279793: mov r8, rdi
    r8 = v6241;

    // 0x1822797a8: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2796;

    // 0x1822797ac: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4042;

    // 0x1822797c3: sub rdx, rax
    rdx = v6307;

    // 0x1822797f3: mov r8, rbx
    r8 = v6232;

    // 0x1822797f6: xor r8, rdi
    r8 = v6356;

    // 0x1822797fd: mov rcx, r8
    rcx = v6367;

    // 0x182279804: mov r14, r8
    r14 = v6367;

    // 0x18227983e: mov r8, rbx
    r8 = v6232;

    // 0x182279841: xor r8, rdi
    r8 = v6442;

    // 0x182279848: mov rcx, r8
    rcx = v6453;

    // 0x18227984f: mov r14, r8
    r14 = v6453;

    // 0x182279892: mov r14, rbx
    r14 = v6232;

    // 0x182279895: xor r14, rdi
    r14 = v6544;

    // 0x18227989c: mov rcx, r14
    rcx = v6555;

    // 0x1822798a3: mov r9, r14
    r9 = v6555;

    // 0x1822798aa: shr r9, cl
    r9 = v6570;

    // 0x1822798be: add rdx, rax
    rdx = v6281;

    // 0x1822798c1: mov r10, r9
    r10 = v6595;

    // 0x1822798c4: sub r10, rdx
    r10 = v6621;

    // 0x1822798d1: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3322;

    // 0x1822798d8: mov r15, r9
    r15 = v6633;

    // 0x1822798db: xor r15, r14
    r15 = t61;

    // 0x1822798de: imul r15, r14
    r15 = t62;

    // 0x1822798e2: mov rcx, r15
    rcx = v6644;

    // 0x1822798e5: shr rcx, 0x3c
    rcx = t63;

    // 0x1822798e9: mov rdi, r15
    rdi = v6644;

    // 0x1822798ec: shr rdi, 0x20
    rdi = t64;

    // 0x1822798f0: shr rdi, cl
    rdi = t65;

    // 0x182279900: xor rdi, r15
    rdi = t66;

    // 0x182279903: imul rdi, r14
    rdi = t67;

    // 0x182279911: mov r15, r9
    r15 = v6633;

    // 0x182279914: xor r15, r14
    r15 = t68;

    // 0x182279917: imul r15, r14
    r15 = t69;

    // 0x18227991b: mov rcx, r15
    rcx = v6705;

    // 0x18227991e: shr rcx, 0x3c
    rcx = t70;

    // 0x182279922: mov r10, r15
    r10 = v6705;

    // 0x182279925: shr r10, 0x20
    r10 = t71;

    // 0x182279929: shr r10, cl
    r10 = t72;

    // 0x18227992c: xor r10, r15
    r10 = t73;

    // 0x18227992f: imul r10, r14
    r10 = t74;

    // 0x182279933: xor rdi, r10
    rdi = t75;

    // 0x182279940: xor r15, rdi
    r15 = t76;

    // 0x18227994d: mov r12, r9
    r12 = v6633;

    // 0x182279950: xor r12, r14
    r12 = t77;

    // 0x182279953: imul r12, r14
    r12 = t78;

    // 0x182279957: mov rcx, r12
    rcx = v6772;

    // 0x18227995a: shr rcx, 0x3c
    rcx = t79;

    // 0x18227995e: mov rdi, r12
    rdi = v6772;

    // 0x182279961: shr rdi, 0x20
    rdi = t80;

    // 0x182279965: shr rdi, cl
    rdi = t81;

    // 0x182279968: xor rdi, r12
    rdi = t82;

    // 0x18227996b: imul rdi, r14
    rdi = t83;

    // 0x18227996f: xor rdi, r10
    rdi = t84;

    // 0x18227997c: mov r12, r9
    r12 = v6633;

    // 0x18227997f: xor r12, r14
    r12 = t85;

    // 0x182279982: imul r12, r14
    r12 = t86;

    // 0x182279986: mov rcx, r12
    rcx = v6830;

    // 0x182279989: shr rcx, 0x3c
    rcx = t87;

    // 0x18227998d: mov r13, r12
    r13 = v6830;

    // 0x182279990: shr r13, 0x20
    r13 = t88;

    // 0x182279994: shr r13, cl
    r13 = t89;

    // 0x1822799a1: xor rcx, rdi
    rcx = t90;

    // 0x1822799a4: or rcx, r15
    rcx = t91;

    // 0x1822799a7: xor r13, r12
    r13 = t92;

    // 0x1822799aa: imul r13, r14
    r13 = t93;

    // 0x1822799ae: xor r13, r10
    r13 = t94;

    // 0x1822799bb: xor rdi, r13
    rdi = t95;

    // 0x1822799d0: or rdi, rcx
    rdi = t96;

    // 0x1822799d3: setne r8b
    r8 = t97;

    // 0x1822799d7: mov rdi, r9
    rdi = v6633;

    // 0x1822799da: mov rcx, r9
    rcx = v6633;

    // 0x1822799dd: shr rcx, 0x29
    rcx = t98;

    // 0x1822799e5: mov r9d, ecx
    r9 = t99;

    // 0x1822799e8: neg r9d
    r9 = t100;

    // 0x1822799f9: mov rcx, rdi
    rcx = v6935;

    // 0x1822799fc: and rcx, rsi
    rcx = t101;

    // 0x182279a06: mov rcx, rdi
    rcx = v6935;

    // 0x182279a09: mov rbx, rdi
    rbx = v6935;

    // 0x182279a0c: neg rcx
    rcx = t102;

    // 0x182279a0f: and rcx, rsi
    rcx = t103;

    // 0x182279a16: mov edi, r9d
    rdi = t100;

    // 0x182279a19: adc edi, -1
    rdi = t104;

    // 0x182279a22: sub r10, rbx
    r10 = t105;

    // 0x182279a25: and r10, rsi
    r10 = t106;

    // 0x182279a2b: adc edi, 0
    rdi = t107;

    // 0x182279a2e: shr edi, 0x16
    rdi = t108;

    // 0x182279a31: and edi, 1
    rdi = t109;

    // 0x182279a34: mov rcx, rbx
    rcx = v7004;

    // 0x182279a37: shr rcx, 0x3f
    rcx = t110;

    // 0x182279a3b: mov r10d, ecx
    r10 = t111;

    // 0x182279a3e: mov rsi, rcx
    rsi = v7092;

    // 0x182279a48: and r10b, dil
    r10 = t112;

    // 0x182279a4b: xor r10b, dil
    r10 = t113;

    // 0x182279a58: mov r14, r11
    r14 = v5781;

    // 0x182279a62: mov rcx, r14
    rcx = v7140;

    // 0x182279a69: mov r13, r14
    r13 = v7140;

    // 0x182279a73: add rax, rdx
    rax = v6613;

    // 0x182279a87: mov rdi, r11
    rdi = v5781;

    // 0x182279a91: mov rcx, rdi
    rcx = v7199;

    // 0x182279a98: mov r14, rdi
    r14 = v7199;

    // 0x182279aa9: xor r10b, 1
    r10 = t114;

    // 0x182279aad: and r10b, r8b
    r10 = t115;

    // 0x182279ab0: mov ecx, esi
    rcx = t116;

    // 0x182279ab2: and cl, r10b
    rcx = t117;

    // 0x182279ab5: xor cl, r10b
    rcx = t118;

    // 0x182279ab8: movzx ecx, cl
    rcx = t119;

    // 0x182279ad2: sub r10, rax
    r10 = v7299;

    // 0x182279ae9: setne bl
    rbx = t120;

    // 0x182279af9: mov rdi, r11
    rdi = v5781;

    // 0x182279b03: mov rcx, rdi
    rcx = v7347;

    // 0x182279b0a: mov r14, rdi
    r14 = v7347;

    // 0x182279b11: shr r14, cl
    r14 = v7362;

    // 0x182279b2b: setne sil
    rsi = t121;

    // 0x182279b3d: mov rdi, r11
    rdi = v5781;

    // 0x182279b47: mov rcx, rdi
    rcx = v7421;

    // 0x182279b4e: mov r14, rdi
    r14 = v7421;

    // 0x182279b62: mov r13d, esi
    r13 = t122;

    // 0x182279b65: or r13b, bl
    r13 = t123;

    // 0x182279b75: setne bl
    rbx = t120;

    // 0x182279b85: sub r12, rax
    r12 = v7494;

    // 0x182279b88: sub r12, r10
    r12 = v7496;

    // 0x182279b95: mov r14, qword ptr [rbp - 0x80]
    r14 = v4676;

    // 0x182279b99: xor r14, rdi
    r14 = v7512;

    // 0x182279ba0: mov rcx, r14
    rcx = v7523;

    // 0x182279ba7: mov rdx, r14
    rdx = v7523;

    // 0x182279bc3: or r13b, bl
    r13 = t123;

    // 0x182279bca: mov r15, qword ptr [rbp - 0x10]
    r15 = v2829;

    // 0x182279bd1: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5745;

    // 0x182279bdb: mov rcx, rsi
    rcx = v7608;

    // 0x182279bde: mov r8, rsi
    r8 = v7608;

    // 0x182279be8: or rcx, rdi
    rcx = v7592;

    // 0x182279beb: mov r9, rdi
    r9 = v7592;

    // 0x182279bfd: mov rcx, rdx
    rcx = v7563;

    // 0x182279c00: sub rcx, rax
    rcx = v7660;

    // 0x182279c03: sub rcx, r10
    rcx = v7662;

    // 0x182279c06: sub rcx, r12
    rcx = v7670;

    // 0x182279c16: add rax, qword ptr [rbp - 0x100]
    rax = v3153;

    // 0x182279c1d: add rax, r10
    rax = v7696;

    // 0x182279c20: add rax, r12
    rax = v7704;

    // 0x182279c30: mov rax, qword ptr [rbp - 0x20]
    rax = v5031;

    // 0x182279c3b: mov rdi, rax
    rdi = v7732;

    // 0x182279c42: add rcx, rsi
    rcx = v7722;

    // 0x182279c49: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3450;

    // 0x182279c50: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4147;

    // 0x182279c78: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2796;

    // 0x182279c94: mov r15, qword ptr [rbp - 0xd0]
    r15 = v6904;

    // 0x182279c9b: or rsi, r15
    rsi = v7850;

    // 0x182279ca5: mov r10, rsi
    r10 = v7859;

    // 0x182279ca8: imul r10, rcx
    r10 = v7797;

    // 0x182279cc6: mov r11, qword ptr [rbp - 0x18]
    r11 = v7281;

    // 0x182279cce: sub rcx, rsi
    rcx = v7901;

    // 0x182279cd1: add r10, rsi
    r10 = v7909;

    // 0x182279cd4: mov rax, rdi
    rax = v7743;

    // 0x182279cd7: or rax, r9
    rax = v7632;

    // 0x182279cde: or r8, rax
    r8 = v7941;

    // 0x182279ce9: add r10, rcx
    r10 = v7931;

    // 0x182279cfd: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3166;

    // 0x182279d04: mov rax, rdi
    rax = v8002;

    // 0x182279d07: and rax, r10
    rax = t124;

    // 0x182279d0a: add rax, rax
    rax = t125;

    // 0x182279d0d: lea rcx, [rdi + r10]
    rcx = t126;

    // 0x182279d11: mov r12, rcx
    r12 = v8021;

    // 0x182279d14: sub rcx, rax
    rcx = t127;

    // 0x182279d24: mov r9, qword ptr [rbp - 0x98]
    r9 = v3205;

    // 0x182279d2b: mov rsi, r9
    rsi = v8042;

    // 0x182279d2e: sub rsi, rbx
    rsi = t128;

    // 0x182279d3b: lea rdx, [rsi + r13]
    rdx = t129;

    // 0x182279d4e: and r12, r8
    r12 = t130;

    // 0x182279d51: mov r14, rdi
    r14 = v8002;

    // 0x182279d54: shr r14, 0x29
    r14 = t131;

    // 0x182279d58: shr rdi, 0x28
    rdi = t132;

    // 0x182279d5c: and edi, 0x65b2e8
    rdi = t133;

    // 0x182279d62: and rcx, r8
    rcx = t134;

    // 0x182279d6a: seta al
    rax = t135;

    // 0x182279d6d: or eax, edi
    rax = t136;

    // 0x182279d72: adc r14d, 0
    r14 = t137;

    // 0x182279d76: sub r14d, eax
    r14 = t138;

    // 0x182279d79: add r14d, 0x72d974
    r14 = t139;

    // 0x182279d80: shl r14, 0x29
    r14 = t140;

    // 0x182279d84: mov r10, r13
    r10 = v8054;

    // 0x182279d8a: add rcx, r10
    rcx = v8095;

    // 0x182279d8d: add rcx, r14
    rcx = t141;

    // 0x182279d9a: imul r14, r9
    r14 = t142;

    // 0x182279d9e: sub rcx, rdx
    rcx = v8187;

    // 0x182279da1: mov r12, qword ptr [rbp - 0xd8]
    r12 = v6289;

    // 0x182279dac: sub r10, rdx
    r10 = v8171;

    // 0x182279daf: sub r10, rcx
    r10 = v8215;

    // 0x182279db2: add rcx, rdx
    rcx = v8058;

    // 0x182279db5: add r14, r10
    r14 = v8197;

    // 0x182279dbc: sub rsi, rcx
    rsi = v8046;

    // 0x182279dbf: sub rsi, r14
    rsi = v8251;

    // 0x182279dc2: add rsi, r13
    rsi = t143;

    // 0x182279dc5: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5320;

    // 0x182279ddd: mov rax, rsi
    rax = v8267;

    // 0x182279de4: mov rdi, qword ptr [rbp - 0x140]
    rdi = v5341;

    // 0x182279dee: mov r11, rdx
    r11 = v8287;

    // 0x182279df1: mov r13, qword ptr [rbp - 0x138]
    r13 = v5391;

    // 0x182279e02: sub r10, r14
    r10 = v8223;

    // 0x182279e05: add r11, r10
    r11 = v8310;

    // 0x182279e08: sub r11, rax
    r11 = v8339;

    // 0x182279e0b: add r11, rdx
    r11 = v8347;

    // 0x182279e0e: add r10, rdi
    r10 = v8300;

    // 0x182279e11: mov rdx, r13
    rdx = v8312;

    // 0x182279e18: sub r10, rax
    r10 = v8363;

    // 0x182279e1b: add r10, rdx
    r10 = v8373;

    // 0x182279e1e: add rcx, rbx
    rcx = v8035;

    // 0x182279e21: add rcx, r14
    rcx = v8396;

    // 0x182279e24: sub rsi, rax
    rsi = v8267;

    // 0x182279e27: add rcx, rax
    rcx = v8404;

    // 0x182279e2a: mov rax, r11
    rax = v8355;

    // 0x182279e32: sub r10, rax
    r10 = v8388;

    // 0x182279e35: sub rsi, rax
    rsi = v8412;

    // 0x182279e38: add rcx, rax
    rcx = v8420;

    // 0x182279e43: sub rsi, r10
    rsi = v8442;

    // 0x182279e46: add rcx, r10
    rcx = v8450;

    // 0x182279e56: mov r9, qword ptr [rbp - 0x20]
    r9 = v7732;

    // 0x182279e5e: add rax, rsi
    rax = v8490;

    // 0x182279e68: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3231;

    // 0x182279e80: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3218;

    // 0x182279e9a: mov rax, qword ptr [rbp - 0x148]
    rax = v4998;

    // 0x182279ead: mov r10, qword ptr [rbp - 0x10]
    r10 = v2829;

    // 0x182279ed3: mov esi, dword ptr [rbp - 0xb4]
    rsi = t119;

    // 0x182279ed9: not sil
    rsi = t144;

    // 0x182279edc: or sil, byte ptr [rbp - 0x68]
    rsi = t145;

    // 0x182279ee0: movzx esi, sil
    rsi = t146;

    // 0x182279ee4: and esi, edx
    rsi = t147;

    // 0x182279ef2: and esi, 1
    rsi = t148;

    // 0x182279ef8: or rsi, rdx
    rsi = v8659;

    // 0x182279efb: or rsi, rax
    rsi = v8668;

    // 0x182279efe: mov rax, qword ptr [rbp - 0x48]
    rax = v5745;

    // 0x182279f05: or rax, rsi
    rax = v8675;

    // 0x182279f10: mul rcx
    rax = t149;
    rdx = t150;

    // 0x182279f13: or rdx, rdi
    rdx = v8714;

    // 0x182279f16: add rax, qword ptr [rbp - 0x170]
    rax = t151;

    // 0x182279f21: adc rdx, qword ptr [rbp - 0x178]
    rdx = t152;

    // 0x182279f36: mov r10, qword ptr [rbp - 0x70]
    r10 = v2796;

    // 0x182279f47: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3257;

    // 0x182279f4e: imul rdx, rcx
    rdx = t153;

    // 0x182279f52: sub rcx, rax
    rcx = t154;

    // 0x182279f5f: add rcx, rsi
    rcx = t155;

    // 0x182279f62: mov r11, r12
    r11 = v8209;

    // 0x182279f65: or r11, qword ptr [rbp - 0x40]
    r11 = v6199;

    // 0x182279f6d: mov rdi, r11
    rdi = v8802;

    // 0x182279f74: sub rdx, rdi
    rdx = v8778;

    // 0x182279f77: sub rdx, rax
    rdx = t156;

    // 0x182279f7a: add rdx, rsi
    rdx = t157;

    // 0x182279f7d: sub rcx, rdi
    rcx = v8792;

    // 0x182279f80: add rdi, rax
    rdi = v8767;

    // 0x182279f87: sub rcx, rdx
    rcx = v8850;

    // 0x182279f8a: add rdi, rdx
    rdi = v8858;

    // 0x182279f9a: mov rax, qword ptr [rbp - 0x30]
    rax = v7959;

    // 0x182279f9e: or rax, qword ptr [rbp - 0x18]
    rax = v7281;

    // 0x182279faa: add rdx, rcx
    rdx = v8888;

    // 0x182279fbe: mov rax, qword ptr [rbp - 0xe8]
    rax = v3322;

    // 0x182279fc5: imul r13, rax
    r13 = t158;

    // 0x182279fcd: add r13, rax
    r13 = v8941;

    // 0x182279fd0: mov esi, eax
    rsi = t159;

    // 0x182279fd2: and esi, 7
    rsi = t160;

    // 0x182279fd5: lea rcx, [rax + 7]
    rcx = t161;

    // 0x182279fd9: mov rdx, rax
    rdx = v8941;

    // 0x182279fdc: mov rax, rcx
    rax = v8970;

    // 0x182279fdf: and rax, r8
    rax = t162;

    // 0x182279fe2: sub rcx, rsi
    rcx = t163;

    // 0x182279fec: and rcx, r8
    rcx = t164;

    // 0x182279fef: mov rdi, rcx
    rdi = v9002;

    // 0x18227a002: seta cl
    rcx = t165;

    // 0x18227a005: mov r14, qword ptr [rbp - 0x58]
    r14 = v6939;

    // 0x18227a009: add r14d, ecx
    r14 = t166;

    // 0x18227a012: seta r12b
    r12 = t167;

    // 0x18227a016: sub r14d, r12d
    r14 = t168;

    // 0x18227a01d: shl r14, 0x29
    r14 = t169;

    // 0x18227a021: or r14, rdi
    r14 = t170;

    // 0x18227a031: sub rax, r14
    rax = t171;

    // 0x18227a03e: add r9, rax
    r9 = t172;

    // 0x18227a041: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6961;

    // 0x18227a045: sub edi, ecx
    rdi = t173;

    // 0x18227a04b: sub rsi, rdx
    rsi = t174;

    // 0x18227a04e: mov rax, rsi
    rax = v9150;

    // 0x18227a051: and rax, r8
    rax = t175;

    // 0x18227a054: lea rcx, [rsi + 4]
    rcx = t176;

    // 0x18227a058: and rcx, r8
    rcx = t177;

    // 0x18227a061: setne dl
    rdx = t178;

    // 0x18227a068: mov eax, r12d
    rax = t179;

    // 0x18227a06b: adc eax, edi
    rax = t180;

    // 0x18227a06d: sub eax, edx
    rax = t181;

    // 0x18227a06f: shr eax, 0x16
    rax = t182;

    // 0x18227a072: and eax, 1
    rax = t183;

    // 0x18227a075: mov r15, qword ptr [rbp - 0x120]
    r15 = v7092;

    // 0x18227a07c: mov edi, r15d
    rdi = t184;

    // 0x18227a07f: and dil, al
    rdi = t185;

    // 0x18227a082: xor dil, al
    rdi = t186;

    // 0x18227a08f: mov r10, r14
    r10 = v9094;

    // 0x18227a092: xor r10, r8
    r10 = t187;

    // 0x18227a095: imul r10, r8
    r10 = t188;

    // 0x18227a099: mov rcx, r10
    rcx = v9268;

    // 0x18227a09c: shr rcx, 0x3c
    rcx = t189;

    // 0x18227a0a0: mov rax, r10
    rax = v9268;

    // 0x18227a0a3: shr rax, 0x20
    rax = t190;

    // 0x18227a0a7: shr rax, cl
    rax = t191;

    // 0x18227a0b4: mov rbx, r14
    rbx = v9094;

    // 0x18227a0b7: xor rbx, rdx
    rbx = t192;

    // 0x18227a0ba: imul rbx, rdx
    rbx = t193;

    // 0x18227a0be: mov rcx, rbx
    rcx = v9308;

    // 0x18227a0c1: shr rcx, 0x3c
    rcx = t194;

    // 0x18227a0c5: mov r11, rbx
    r11 = v9308;

    // 0x18227a0c8: shr r11, 0x20
    r11 = t195;

    // 0x18227a0cc: shr r11, cl
    r11 = t196;

    // 0x18227a0cf: xor rax, r10
    rax = t197;

    // 0x18227a0d2: imul rax, r8
    rax = t198;

    // 0x18227a0d6: xor r11, rbx
    r11 = t199;

    // 0x18227a0d9: imul r11, rdx
    r11 = t200;

    // 0x18227a0dd: xor r11, rax
    r11 = t201;

    // 0x18227a0ea: xor rdx, r11
    rdx = t202;

    // 0x18227a0f7: mov r10, r14
    r10 = v9094;

    // 0x18227a0fa: xor r10, r8
    r10 = t203;

    // 0x18227a0fd: imul r10, r8
    r10 = t204;

    // 0x18227a101: mov rcx, r10
    rcx = v9386;

    // 0x18227a104: shr rcx, 0x3c
    rcx = t205;

    // 0x18227a108: mov r11, r10
    r11 = v9386;

    // 0x18227a10b: shr r11, 0x20
    r11 = t206;

    // 0x18227a10f: shr r11, cl
    r11 = t207;

    // 0x18227a112: xor r11, r10
    r11 = t208;

    // 0x18227a115: imul r11, r8
    r11 = t209;

    // 0x18227a119: xor r11, rax
    r11 = t210;

    // 0x18227a126: xor r10, r11
    r10 = t211;

    // 0x18227a133: mov r11, r14
    r11 = v9094;

    // 0x18227a136: xor r11, r8
    r11 = t212;

    // 0x18227a139: imul r11, r8
    r11 = t213;

    // 0x18227a13d: mov rcx, r11
    rcx = v9453;

    // 0x18227a140: shr rcx, 0x3c
    rcx = t214;

    // 0x18227a144: mov rbx, r11
    rbx = v9453;

    // 0x18227a147: shr rbx, 0x20
    rbx = t215;

    // 0x18227a14b: shr rbx, cl
    rbx = t216;

    // 0x18227a14e: or r10, rdx
    r10 = t217;

    // 0x18227a151: xor rbx, r11
    rbx = t218;

    // 0x18227a154: imul rbx, r8
    rbx = t219;

    // 0x18227a158: xor rbx, rax
    rbx = t220;

    // 0x18227a165: xor rax, rbx
    rax = t221;

    // 0x18227a168: or rax, r10
    rax = t222;

    // 0x18227a16b: not dil
    rdi = t223;

    // 0x18227a16e: setne al
    rax = t224;

    // 0x18227a171: and al, dil
    rax = t225;

    // 0x18227a174: mov r11, r15
    r11 = v9238;

    // 0x18227a177: mov ecx, r11d
    rcx = t226;

    // 0x18227a17a: and cl, al
    rcx = t227;

    // 0x18227a17c: xor cl, al
    rcx = t228;

    // 0x18227a17e: movzx r15d, cl
    r15 = t229;

    // 0x18227a182: lea rax, [rsi + 3]
    rax = t230;

    // 0x18227a186: imul rax, r15
    rax = t231;

    // 0x18227a18a: sub rsi, rax
    rsi = t232;

    // 0x18227a197: add rax, rsi
    rax = t233;

    // 0x18227a1a4: add rcx, rsi
    rcx = t234;

    // 0x18227a1b1: and rax, rdx
    rax = t235;

    // 0x18227a1b4: and rcx, rdx
    rcx = t236;

    // 0x18227a1b7: imul r9, r15
    r9 = t237;

    // 0x18227a1bb: mov rdi, qword ptr [rbp - 0x198]
    rdi = v3675;

    // 0x18227a1c2: add rdi, r14
    rdi = t238;

    // 0x18227a1c5: add rdi, r9
    rdi = t239;

    // 0x18227a1c8: mov r10, qword ptr [rbp - 0x60]
    r10 = v9131;

    // 0x18227a1cc: lea edx, [r12 + r10]
    rdx = t240;

    // 0x18227a1d0: imul edx, r15d
    rdx = t241;

    // 0x18227a1d7: adc r10d, r12d
    r10 = t242;

    // 0x18227a1de: adc r10d, -1
    r10 = t243;

    // 0x18227a1e2: sub r10d, edx
    r10 = t244;

    // 0x18227a1e5: mov r8d, r15d
    r8 = t229;

    // 0x18227a1e8: mov rax, r11
    rax = v9534;

    // 0x18227a1eb: and r8b, al
    r8 = t245;

    // 0x18227a1ee: xor r8b, al
    r8 = t246;

    // 0x18227a1f1: add r9, r14
    r9 = t247;

    // 0x18227a1f4: add r10d, 0x3fffff
    r10 = t248;

    // 0x18227a1fb: shr r10d, 0x16
    r10 = t249;

    // 0x18227a1ff: and r10d, 1
    r10 = t250;

    // 0x18227a203: mov esi, r8d
    rsi = t251;

    // 0x18227a206: and sil, r10b
    rsi = t252;

    // 0x18227a209: mov r11, r10
    r11 = v9726;

    // 0x18227a216: mov rdx, r9
    rdx = v9700;

    // 0x18227a219: xor rdx, rax
    rdx = t253;

    // 0x18227a21c: imul rdx, rax
    rdx = t254;

    // 0x18227a220: mov rcx, rdx
    rcx = v9756;

    // 0x18227a223: shr rcx, 0x3c
    rcx = t255;

    // 0x18227a227: mov r10, rdx
    r10 = v9756;

    // 0x18227a22a: shr r10, 0x20
    r10 = t256;

    // 0x18227a22e: shr r10, cl
    r10 = t257;

    // 0x18227a231: xor sil, r11b
    rsi = t258;

    // 0x18227a234: xor r10, rdx
    r10 = t259;

    // 0x18227a237: imul r10, rax
    r10 = t260;

    // 0x18227a245: mov r11, r9
    r11 = v9700;

    // 0x18227a248: xor r11, rdx
    r11 = t261;

    // 0x18227a24b: imul r11, rdx
    r11 = t262;

    // 0x18227a24f: mov rcx, r11
    rcx = v9814;

    // 0x18227a252: shr rcx, 0x3c
    rcx = t263;

    // 0x18227a256: mov rax, r11
    rax = v9814;

    // 0x18227a259: shr rax, 0x20
    rax = t264;

    // 0x18227a25d: shr rax, cl
    rax = t265;

    // 0x18227a260: xor rax, r11
    rax = t266;

    // 0x18227a263: imul rax, rdx
    rax = t267;

    // 0x18227a267: xor r10, rax
    r10 = t268;

    // 0x18227a274: xor rdx, r10
    rdx = t269;

    // 0x18227a281: mov r11, r9
    r11 = v9700;

    // 0x18227a284: xor r11, r10
    r11 = t270;

    // 0x18227a287: imul r11, r10
    r11 = t271;

    // 0x18227a28b: mov rcx, r11
    rcx = v9881;

    // 0x18227a28e: shr rcx, 0x3c
    rcx = t272;

    // 0x18227a292: mov rbx, r11
    rbx = v9881;

    // 0x18227a295: shr rbx, 0x20
    rbx = t273;

    // 0x18227a299: shr rbx, cl
    rbx = t274;

    // 0x18227a29c: xor rbx, r11
    rbx = t275;

    // 0x18227a29f: imul rbx, r10
    rbx = t276;

    // 0x18227a2a3: xor rbx, rax
    rbx = t277;

    // 0x18227a2b0: xor r10, rbx
    r10 = t278;

    // 0x18227a2bd: xor r9, r11
    r9 = t279;

    // 0x18227a2c0: imul r9, r11
    r9 = t280;

    // 0x18227a2c4: mov rcx, r9
    rcx = v9946;

    // 0x18227a2c7: shr rcx, 0x3c
    rcx = t281;

    // 0x18227a2cb: mov rbx, r9
    rbx = v9946;

    // 0x18227a2ce: shr rbx, 0x20
    rbx = t282;

    // 0x18227a2d2: shr rbx, cl
    rbx = t283;

    // 0x18227a2d5: or r10, rdx
    r10 = t284;

    // 0x18227a2d8: xor rbx, r9
    rbx = t285;

    // 0x18227a2db: imul rbx, r11
    rbx = t286;

    // 0x18227a2df: xor rbx, rax
    rbx = t287;

    // 0x18227a2ec: xor rax, rbx
    rax = t288;

    // 0x18227a2ef: xor sil, 1
    rsi = t289;

    // 0x18227a2f3: or rax, r10
    rax = t290;

    // 0x18227a2fd: mov rcx, qword ptr [rbp - 0x160]
    rcx = v6019;

    // 0x18227a308: mov r12, qword ptr [rbp - 0x1a8]
    r12 = v3123;

    // 0x18227a30f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7756;

    // 0x18227a317: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7981;

    // 0x18227a323: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8494;

    // 0x18227a32f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8744;

    // 0x18227a338: mov rdx, qword ptr [rbp - 0x68]
    rdx = v8725;

    // 0x18227a341: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8920;

    // 0x18227a355: setne cl
    rcx = t291;

    // 0x18227a358: and cl, sil
    rcx = t292;

    // 0x18227a35b: and r8b, cl
    r8 = t293;

    // 0x18227a35e: xor r8b, cl
    r8 = t294;

    // 0x18227a361: movzx ecx, r8b
    rcx = t295;

    // 0x18227a365: imul rdi, rcx
    rdi = t296;

    // 0x18227a369: mov r13, qword ptr [rbp - 0x18]
    r13 = v7281;

    // 0x18227a36d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7941;

    // 0x18227a371: or rdx, r13
    rdx = v10151;

    // 0x18227a378: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7859;

    // 0x18227a37f: or rsi, rdx
    rsi = v10173;

    // 0x18227a382: mov r14, qword ptr [rbp - 0xe0]
    r14 = v7608;

    // 0x18227a389: or rsi, r14
    rsi = v10175;

    // 0x18227a38c: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v3694;

    // 0x18227a393: sub rdx, rdi
    rdx = t297;

    // 0x18227a396: imul rdx, rsi
    rdx = v10193;

    // 0x18227a39a: mov rsi, rdx
    rsi = v10201;

    // 0x18227a39d: add rdi, qword ptr [rbp - 0xf8]
    rdi = t298;

    // 0x18227a3ae: add rdx, rdi
    rdx = t299;

    // 0x18227a3b1: add rdx, rsi
    rdx = t300;

    // 0x18227a3c1: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8983;

    // 0x18227a3c8: sub rdx, rsi
    rdx = t301;

    // 0x18227a3cb: imul rdx, r15
    rdx = t302;

    // 0x18227a3cf: add rdx, rsi
    rdx = t303;

    // 0x18227a3d2: add rdx, 2
    rdx = t304;

    // 0x18227a3d6: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v9002;

    // 0x18227a3dd: shr rsi, 0x28
    rsi = t305;

    // 0x18227a3e1: mov rdi, qword ptr [rbp - 0x58]
    rdi = v9068;

    // 0x18227a3e5: lea esi, [rsi + rdi*2]
    rsi = t306;

    // 0x18227a3e8: imul r15d, esi
    r15 = t307;

    // 0x18227a3ec: sub esi, r15d
    rsi = t308;

    // 0x18227a3ef: imul rdx, rcx
    rdx = t309;

    // 0x18227a3f3: add esi, 0xff800001
    rsi = t310;

    // 0x18227a3f9: imul esi, ecx
    rsi = t311;

    // 0x18227a3fc: add rdx, -2
    rdx = t312;

    // 0x18227a405: mov r8d, edx
    r8 = t313;

    // 0x18227a408: and r8d, ecx
    r8 = t314;

    // 0x18227a415: and rdi, rdx
    rdi = t315;

    // 0x18227a418: shr rdx, 0x27
    rdx = t316;

    // 0x18227a41c: and edx, 1
    rdx = t317;

    // 0x18227a41f: add esi, 0x7fffff
    rsi = t318;

    // 0x18227a425: and ecx, esi
    rcx = t319;

    // 0x18227a427: lea ecx, [rdx + rcx*2]
    rcx = t320;

    // 0x18227a42a: and esi, 0xf00000
    rsi = t321;

    // 0x18227a430: lea edx, [rcx + rsi*2]
    rdx = t322;

    // 0x18227a433: mov rbx, qword ptr [rbp - 0x1d0]
    rbx = v3337;

    // 0x18227a43a: mov rcx, rbx
    rcx = v10398;

    // 0x18227a43d: mov r10, qword ptr [rbp - 0x1d8]
    r10 = v3244;

    // 0x18227a444: sub rcx, r10
    rcx = t323;

    // 0x18227a447: mov rsi, rcx
    rsi = v10404;

    // 0x18227a44f: add r10, rsi
    r10 = v10402;

    // 0x18227a452: add r8d, r8d
    r8 = t324;

    // 0x18227a455: lea r9, [r8 + rdi*2]
    r9 = t325;

    // 0x18227a45e: seta dil
    rdi = t326;

    // 0x18227a462: add edi, edx
    rdi = t327;

    // 0x18227a464: mov rdx, rdi
    rdx = v10455;

    // 0x18227a467: shl rdx, 0x28
    rdx = t328;

    // 0x18227a46b: lea r8, [rdx + r9]
    r8 = t329;

    // 0x18227a46f: add rdx, r9
    rdx = t329;

    // 0x18227a472: add rdx, 2
    rdx = t330;

    // 0x18227a480: and r8, r9
    r8 = t331;

    // 0x18227a483: and rdx, r9
    rdx = t332;

    // 0x18227a486: shr edi, 1
    rdi = t333;

    // 0x18227a48b: adc edi, 0
    rdi = t334;

    // 0x18227a48e: shl rdi, 0x29
    rdi = t335;

    // 0x18227a492: sub rdx, r10
    rdx = t336;

    // 0x18227a495: add rdx, rdi
    rdx = t337;

    // 0x18227a4a2: imul rdi, rbx
    rdi = t338;

    // 0x18227a4a6: mov r11, qword ptr [rbp - 0xd8]
    r11 = v6289;

    // 0x18227a4b1: add rsi, rdx
    rsi = v10562;

    // 0x18227a4b4: sub rcx, rsi
    rcx = v10404;

    // 0x18227a4b7: sub rdi, r10
    rdi = t339;

    // 0x18227a4ba: sub rdi, rdx
    rdi = v10582;

    // 0x18227a4bd: mov r9, qword ptr [rbp - 0xd0]
    r9 = v6904;

    // 0x18227a4c8: sub rcx, rdi
    rcx = v10574;

    // 0x18227a4cf: mov rbx, r13
    rbx = v10151;

    // 0x18227a4d2: sub rax, r10
    rax = t340;

    // 0x18227a4d5: sub rax, rdx
    rax = v10618;

    // 0x18227a4d8: sub rax, rdi
    rax = v10626;

    // 0x18227a4db: sub rax, rcx
    rax = v10634;

    // 0x18227a4e3: mov r8, qword ptr [rbp - 0x80]
    r8 = v4676;

    // 0x18227a4e7: sub r8, r10
    r8 = t340;

    // 0x18227a4ea: lea rsi, [r10 + rdx]
    rsi = v10418;

    // 0x18227a4ee: sub r8, rdx
    r8 = v10656;

    // 0x18227a4f1: add rsi, rdi
    rsi = v10664;

    // 0x18227a4f4: sub r8, rdi
    r8 = v10666;

    // 0x18227a4f7: add rsi, rcx
    rsi = v10674;

    // 0x18227a4fa: sub r8, rcx
    r8 = v10682;

    // 0x18227a4fd: add rsi, rax
    rsi = v10690;

    // 0x18227a500: sub r8, rax
    r8 = v10698;

    // 0x18227a503: mov rax, r14
    rax = v10182;

    // 0x18227a506: mov r13, qword ptr [rbp - 0x20]
    r13 = v7732;

    // 0x18227a50a: or rax, r13
    rax = v10724;

    // 0x18227a511: add r8, rsi
    r8 = v10706;

    // 0x18227a52a: mov r10, qword ptr [rbp - 0x1e0]
    r10 = v3402;

    // 0x18227a53e: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v3350;

    // 0x18227a545: imul rcx, rdx
    rcx = t341;

    // 0x18227a549: sub rdx, rax
    rdx = t342;

    // 0x18227a556: add rdx, rsi
    rdx = t343;

    // 0x18227a559: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8802;

    // 0x18227a561: sub rcx, rax
    rcx = t344;

    // 0x18227a564: sub rcx, rdi
    rcx = v10807;

    // 0x18227a567: add rcx, rsi
    rcx = t345;

    // 0x18227a56e: mov r8, r9
    r8 = v10598;

    // 0x18227a571: sub rdx, rdi
    rdx = v10793;

    // 0x18227a574: sub rdx, rcx
    rdx = v10837;

    // 0x18227a57c: add rdi, rax
    rdi = v10767;

    // 0x18227a57f: add rdi, rcx
    rdi = v10857;

    // 0x18227a58f: add rax, rdx
    rax = v10875;

    // 0x18227a592: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v3376;

    // 0x18227a599: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v3988;

    // 0x18227a5a0: sub rdx, rsi
    rdx = v10891;

    // 0x18227a5a3: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v3363;

    // 0x18227a5aa: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v4011;

    // 0x18227a5b1: sbb rcx, rdi
    rcx = v10903;

    // 0x18227a5bc: mov r9, qword ptr [rbp - 0x48]
    r9 = v8691;

    // 0x18227a5c0: mov rax, r9
    rax = v10926;

    // 0x18227a5ca: or rdx, rcx
    rdx = v10935;

    // 0x18227a5cd: add rax, rsi
    rax = v10893;

    // 0x18227a5e3: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3389;

    // 0x18227a5ea: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v4541;

    // 0x18227a601: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3644;

    // 0x18227a60b: mov rcx, rax
    rcx = v10998;

    // 0x18227a60e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6199;

    // 0x18227a616: sub rdx, rcx
    rdx = v11008;

    // 0x18227a619: mov rsi, rdx
    rsi = v11024;

    // 0x18227a629: mov r9, qword ptr [rbp - 0x38]
    r9 = v10155;

    // 0x18227a62d: or r9, r8
    r9 = v10835;

    // 0x18227a630: or r9, r14
    r9 = v10182;

    // 0x18227a633: mov rsi, r11
    rsi = v10560;

    // 0x18227a63a: sub rax, rcx
    rax = v10998;

    // 0x18227a63d: sub rax, rdx
    rax = v11066;

    // 0x18227a644: add rcx, qword ptr [rbp - 0x1b8]
    rcx = v4562;

    // 0x18227a64b: add rcx, rdx
    rcx = v11086;

    // 0x18227a64e: add rcx, r9
    rcx = v11094;

    // 0x18227a659: mov rcx, qword ptr [rbp - 0x190]
    rcx = v6034;

    // 0x18227a660: mov rdx, qword ptr [rbp - 0x188]
    rdx = v6595;

    // 0x18227a67b: add rax, rcx
    rax = v11121;

    // 0x18227a68f: mov rdx, qword ptr [rbp - 0x150]
    rdx = v7563;

    // 0x18227a699: sub rdx, rcx
    rdx = v11171;

    // 0x18227a69c: mov r11, rdx
    r11 = v11179;

    // 0x18227a6b3: add rax, rcx
    rax = v11199;

    // 0x18227a6c7: add rcx, rdx
    rcx = v11217;

    // 0x18227a6f8: add rcx, rdx
    rcx = v11260;

    // 0x18227a6ff: sub rdx, rcx
    rdx = v11256;

    // 0x18227a70c: add rsi, rdx
    rsi = v11282;

    // 0x18227a713: sub rdx, rsi
    rdx = v11274;

    // 0x18227a720: add rdi, rdx
    rdi = v11304;

    // 0x18227a727: sub rdx, rdi
    rdx = v11296;

    // 0x18227a734: add r8, rdx
    r8 = v11326;

    // 0x18227a73f: sub rdx, r8
    rdx = v11318;

    // 0x18227a74c: add r9, rdx
    r9 = v11348;

    // 0x18227a753: add rax, r10
    rax = v10765;

    // 0x18227a756: add rax, rcx
    rax = v11362;

    // 0x18227a759: add rax, rsi
    rax = v11370;

    // 0x18227a75c: add rax, rdi
    rax = v11378;

    // 0x18227a75f: add rax, r8
    rax = v11386;

    // 0x18227a762: add rax, r9
    rax = v11394;

    // 0x18227a77d: pop rbp
    rbp = v2057;

    // 0x1822229f9: mov rsp, r12
    rsp = v10029;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v2056;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = v10044;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v10057;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = t346;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v10096;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v8951;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v10225;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v10737;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v10883;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v11102;

    // 0x180006352: mov rdi, rdx
    rdi = v11462;

    // 0x180006355: mov rdx, rcx
    rdx = v11509;

    // 0x180006358: mov r15, qword ptr [rsp + 0x90]
    r15 = v4562;

    // 0x18000637e: movabs r11, 0x94d049bb133111eb
    r11 = 0x94d049bb133111eb;

    // 0x180006388: mov r10, rcx
    r10 = v11509;

    // 0x18000638b: imul r10, r11
    r10 = t347;

    // 0x18000638f: mov rbp, r10
    rbp = v11653;

    // 0x180006392: shr rbp, 0x20
    rbp = t348;

    // 0x180006396: mov rcx, r10
    rcx = v11653;

    // 0x180006399: shr rcx, 0x3c
    rcx = t349;

    // 0x18000639d: shr rbp, cl
    rbp = t350;

    // 0x1800063aa: xor rbp, r10
    rbp = t351;

    // 0x1800063ad: imul rbp, r11
    rbp = t352;

    // 0x1800063b1: xor rbp, rdx
    rbp = t353;

    // 0x1800063b8: or rdi, r8
    rdi = v11473;

    // 0x1800063bb: mov r13, qword ptr [r15 + 0x10]
    r13 = 0x0;

    // 0x1800063bf: mov rbx, qword ptr [r15 + 0x18]
    rbx = 0x0;

    // 0x1800063c3: mov r8, rbx
    r8 = v11718;

    // 0x1800063c6: sub r8, r13
    r8 = v11720;

    // 0x1800063c9: lea rsi, [rdi + r13]
    rsi = v11709;

    // 0x1800063d6: imul r12, rbp
    r12 = t354;

    // 0x1800063da: xor r12, rcx
    r12 = t355;

    // 0x1800063dd: mov r8, rsi
    r8 = v11730;

    // 0x1800063e0: or r8, r12
    r8 = t356;

    // 0x1800063ed: imul rcx, rbp
    rcx = t357;

    // 0x1800063fb: xor r15, rcx
    r15 = t358;

    // 0x1800063fe: imul r14, rbp
    r14 = t359;

    // 0x180006402: xor r14, rax
    r14 = t360;

    // 0x18000640f: mov rax, rbx
    rax = v11718;

    // 0x180006412: mov ecx, r14d
    rcx = t361;

    // 0x180006418: mov rcx, r15
    rcx = v11769;

    // 0x18000641b: sub rcx, rax
    rcx = v11819;

    // 0x180006423: add rax, rbx
    rax = v11718;

    // 0x180006429: cmova rax, r8
    rax = t362;

    // 0x18000642d: mov r15, rax
    r15 = v11854;

    // 0x180006430: lea rax, [r15 + r14]
    rax = t363;

    // 0x180006434: mov ecx, r14d
    rcx = t364;

    // 0x180006437: shl rax, cl
    rax = t365;

    // 0x180006444: imul rcx, rbp
    rcx = t366;

    // 0x180006452: xor rdx, r8
    rdx = t367;

    // 0x180006455: xor rdx, rcx
    rdx = t368;

    // 0x180006462: imul rcx, rbp
    rcx = t369;

    // 0x18000646d: sub r8, rcx
    r8 = t370;

    // 0x180006470: mov rcx, rax
    rcx = v11863;

    // 0x180006473: call r8
    rsp = 0x7fff001fef88;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t371;
    *(uint8_t*)0x7fff001fee4e = t372;
    *(uint8_t*)0x7fff001fee4d = t373;
    *(uint8_t*)0x7fff001fee4c = t374;
    *(uint8_t*)0x7fff001fee4b = t375;
    *(uint8_t*)0x7fff001fee4a = t376;
    *(uint8_t*)0x7fff001fee49 = t377;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t378;
    *(uint8_t*)0x7fff001fee6e = t379;
    *(uint8_t*)0x7fff001fee6d = t380;
    *(uint8_t*)0x7fff001fee6c = t381;
    *(uint8_t*)0x7fff001fee6b = t382;
    *(uint8_t*)0x7fff001fee6a = t383;
    *(uint8_t*)0x7fff001fee69 = t384;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t385;
    *(uint8_t*)0x7fff001fee76 = t386;
    *(uint8_t*)0x7fff001fee75 = t387;
    *(uint8_t*)0x7fff001fee74 = t388;
    *(uint8_t*)0x7fff001fee73 = t389;
    *(uint8_t*)0x7fff001fee72 = t390;
    *(uint8_t*)0x7fff001fee71 = t391;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t392;
    *(uint8_t*)0x7fff001fee7e = t393;
    *(uint8_t*)0x7fff001fee7d = t394;
    *(uint8_t*)0x7fff001fee7c = t395;
    *(uint8_t*)0x7fff001fee7b = t396;
    *(uint8_t*)0x7fff001fee7a = t397;
    *(uint8_t*)0x7fff001fee79 = t398;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t399;
    *(uint8_t*)0x7fff001fee96 = t400;
    *(uint8_t*)0x7fff001fee95 = t401;
    *(uint8_t*)0x7fff001fee94 = t402;
    *(uint8_t*)0x7fff001fee93 = t403;
    *(uint8_t*)0x7fff001fee92 = t404;
    *(uint8_t*)0x7fff001fee91 = t405;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t406;
    *(uint8_t*)0x7fff001feeae = t407;
    *(uint8_t*)0x7fff001feead = t408;
    *(uint8_t*)0x7fff001feeac = t409;
    *(uint8_t*)0x7fff001feeab = t410;
    *(uint8_t*)0x7fff001feeaa = t411;
    *(uint8_t*)0x7fff001feea9 = t412;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t413;
    *(uint8_t*)0x7fff001fef1e = t414;
    *(uint8_t*)0x7fff001fef1d = t415;
    *(uint8_t*)0x7fff001fef1c = t416;
    *(uint8_t*)0x7fff001fef1b = t417;
    *(uint8_t*)0x7fff001fef1a = t418;
    *(uint8_t*)0x7fff001fef19 = t419;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t420;
    *(uint8_t*)0x7fff001fef5e = t421;
    *(uint8_t*)0x7fff001fef5d = t422;
    *(uint8_t*)0x7fff001fef5c = t423;
    *(uint8_t*)0x7fff001fef5b = t424;
    *(uint8_t*)0x7fff001fef5a = t425;
    *(uint8_t*)0x7fff001fef59 = t426;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t427;
    *(uint8_t*)0x7fff001fef76 = t428;
    *(uint8_t*)0x7fff001fef75 = t429;
    *(uint8_t*)0x7fff001fef74 = t430;
    *(uint8_t*)0x7fff001fef73 = t431;
    *(uint8_t*)0x7fff001fef72 = t432;
    *(uint8_t*)0x7fff001fef71 = t433;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t434;
    *(uint8_t*)0x7fff001fefa6 = t435;
    *(uint8_t*)0x7fff001fefa5 = t436;
    *(uint8_t*)0x7fff001fefa4 = t437;
    *(uint8_t*)0x7fff001fefa3 = t438;
    *(uint8_t*)0x7fff001fefa2 = t439;
    *(uint8_t*)0x7fff001fefa1 = t440;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t441;
    *(uint8_t*)0x7fff001fefae = t442;
    *(uint8_t*)0x7fff001fefad = t443;
    *(uint8_t*)0x7fff001fefac = t444;
    *(uint8_t*)0x7fff001fefab = t445;
    *(uint8_t*)0x7fff001fefaa = t446;
    *(uint8_t*)0x7fff001fefa9 = t447;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t371;
    *(uint8_t*)0x7fff001fee26 = t372;
    *(uint8_t*)0x7fff001fee25 = t373;
    *(uint8_t*)0x7fff001fee24 = t374;
    *(uint8_t*)0x7fff001fee23 = t375;
    *(uint8_t*)0x7fff001fee22 = t376;
    *(uint8_t*)0x7fff001fee21 = t377;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x182224530: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x182283987: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x182283998: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x182278cb3: push rbp
    *(uint8_t*)0x7fff001fee37 = t427;
    *(uint8_t*)0x7fff001fee36 = t428;
    *(uint8_t*)0x7fff001fee35 = t429;
    *(uint8_t*)0x7fff001fee34 = t430;
    *(uint8_t*)0x7fff001fee33 = t431;
    *(uint8_t*)0x7fff001fee32 = t432;
    *(uint8_t*)0x7fff001fee31 = t433;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x182278cda: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdb2a0b5ab4eb331b;

    // 0x182278ced: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7361f039a773b524;

    // 0x182278cf4: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2829;

    // 0x182278d04: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdb2a0b5ab4eb331c;

    // 0x182278d0f: mov esi, ecx
    *(bytes<0>*)<sym> = t448;

    // 0x182278d11: and esi, edx
    *(bytes<0>*)<sym> = t449;

    // 0x182278d13: add esi, esi
    *(bytes<0>*)<sym> = t450;

    // 0x182278d2d: and edi, edx
    *(bytes<0>*)<sym> = t451;

    // 0x182278d33: mov edx, ecx
    *(bytes<0>*)<sym> = t452;

    // 0x182278d35: and edx, 1
    *(bytes<0>*)<sym> = t453;

    // 0x182278d38: lea edx, [rdx + rdi*2]
    *(bytes<0>*)<sym> = t454;

    // 0x182278d3b: and ecx, 0x7ffc0000
    *(bytes<0>*)<sym> = t455;

    // 0x182278d41: or ecx, edx
    *(bytes<0>*)<sym> = t456;

    // 0x182278d45: cmp rsi, rax
    *(bytes<0>*)<sym> = t457;

    // 0x182278d4c: add edi, ecx
    *(bytes<0>*)<sym> = t458;

    // 0x182278d65: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x182278d89: shr edi, 1
    *(bytes<0>*)<sym> = t459;

    // 0x182278d8b: add edi, r8d
    *(bytes<0>*)<sym> = t460;

    // 0x182278d91: cmp rax, r9
    *(bytes<0>*)<sym> = t461;

    // 0x182278d98: cmp rsi, r9
    *(bytes<0>*)<sym> = t462;

    // 0x182278da1: adc r9d, r8d
    *(bytes<0>*)<sym> = t463;

    // 0x182278ddf: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x86;
    *(uint8_t*)0x7fff001fed36 = 0xa;
    *(uint8_t*)0x7fff001fed35 = 0x55;
    *(uint8_t*)0x7fff001fed34 = 0x8e;
    *(uint8_t*)0x7fff001fed33 = 0xd5;
    *(uint8_t*)0x7fff001fed32 = 0xe7;
    *(uint8_t*)0x7fff001fed31 = 0xde;
    *(uint64_t*)0x7fff001fed30 = v3153;

    // 0x182278dea: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t464;
    *(uint8_t*)0x7fff001fecb6 = t465;
    *(uint8_t*)0x7fff001fecb5 = t466;
    *(uint8_t*)0x7fff001fecb4 = t467;
    *(uint8_t*)0x7fff001fecb3 = t468;
    *(uint8_t*)0x7fff001fecb2 = t469;
    *(uint8_t*)0x7fff001fecb1 = t470;
    *(uint64_t*)0x7fff001fecb0 = v3166;

    // 0x182278df5: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3179;

    // 0x182278dfd: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3192;

    // 0x182278e05: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t471;
    *(uint8_t*)0x7fff001fed9e = t472;
    *(uint8_t*)0x7fff001fed9d = t473;
    *(uint8_t*)0x7fff001fed9c = t474;
    *(uint8_t*)0x7fff001fed9b = t475;
    *(uint8_t*)0x7fff001fed9a = t476;
    *(uint8_t*)0x7fff001fed99 = t477;
    *(uint64_t*)0x7fff001fed98 = v3205;

    // 0x182278e10: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3218;

    // 0x182278e1b: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3231;

    // 0x182278e26: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = t478;
    *(uint8_t*)0x7fff001fec5e = t479;
    *(uint8_t*)0x7fff001fec5d = t480;
    *(uint8_t*)0x7fff001fec5c = t481;
    *(uint8_t*)0x7fff001fec5b = t482;
    *(uint8_t*)0x7fff001fec5a = t483;
    *(uint8_t*)0x7fff001fec59 = t484;
    *(uint64_t*)0x7fff001fec58 = v3244;

    // 0x182278e31: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t485;
    *(uint8_t*)0x7fff001fed86 = t486;
    *(uint8_t*)0x7fff001fed85 = t487;
    *(uint8_t*)0x7fff001fed84 = t488;
    *(uint8_t*)0x7fff001fed83 = t489;
    *(uint8_t*)0x7fff001fed82 = t490;
    *(uint8_t*)0x7fff001fed81 = t491;
    *(uint64_t*)0x7fff001fed80 = v3257;

    // 0x182278e3c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3270;

    // 0x182278e44: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3283;

    // 0x182278e4f: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3296;

    // 0x182278e5a: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3309;

    // 0x182278e65: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t492;
    *(uint8_t*)0x7fff001fed4e = t493;
    *(uint8_t*)0x7fff001fed4d = t494;
    *(uint8_t*)0x7fff001fed4c = t495;
    *(uint8_t*)0x7fff001fed4b = t496;
    *(uint8_t*)0x7fff001fed4a = t497;
    *(uint8_t*)0x7fff001fed49 = t498;
    *(uint64_t*)0x7fff001fed48 = v3322;

    // 0x182278e7a: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = t499;
    *(uint8_t*)0x7fff001fec66 = t500;
    *(uint8_t*)0x7fff001fec65 = t501;
    *(uint8_t*)0x7fff001fec64 = t502;
    *(uint8_t*)0x7fff001fec63 = t503;
    *(uint8_t*)0x7fff001fec62 = t504;
    *(uint8_t*)0x7fff001fec61 = t505;
    *(uint64_t*)0x7fff001fec60 = v3337;

    // 0x182278e88: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = t506;
    *(uint8_t*)0x7fff001fec4e = t507;
    *(uint8_t*)0x7fff001fec4d = t508;
    *(uint8_t*)0x7fff001fec4c = t509;
    *(uint8_t*)0x7fff001fec4b = t510;
    *(uint8_t*)0x7fff001fec4a = t511;
    *(uint8_t*)0x7fff001fec49 = t512;
    *(uint64_t*)0x7fff001fec48 = v3350;

    // 0x182278e96: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3363;

    // 0x182278ea4: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3376;

    // 0x182278eb2: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3389;

    // 0x182278ec0: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x1;
    *(uint8_t*)0x7fff001fec53 = 0x7f;
    *(uint8_t*)0x7fff001fec52 = 0xff;
    *(uint8_t*)0x7fff001fec51 = 0xbd;
    *(uint64_t*)0x7fff001fec50 = v3402;

    // 0x182278ec7: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x7f;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x1f;
    *(uint8_t*)0x7fff001fec89 = 0xee;
    *(uint64_t*)0x7fff001fec88 = v3123;

    // 0x182278ed5: mov qword ptr [rax + r9], r12
    *(uint8_t*)0x600000000435 = 0x0;
    *(uint8_t*)0x600000000434 = 0x5c;
    *(uint8_t*)0x600000000433 = 0x0;
    *(uint8_t*)0x600000000432 = 0x73;
    *(uint8_t*)0x600000000431 = 0x0;
    *(uint8_t*)0x600000000430 = 0x65;
    *(uint64_t*)0x60000000042e = v3127;

    // 0x182278ef2: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3452;

    // 0x182278f4f: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3450;

    // 0x182278f68: lea r12d, [rdi + r8]
    *(bytes<0>*)<sym> = t513;

    // 0x182278fa0: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x34;
    *(uint8_t*)0x7fff001fedc6 = 0x97;
    *(uint8_t*)0x7fff001fedc5 = 0xb7;
    *(uint8_t*)0x7fff001fedc4 = 0x64;
    *(uint8_t*)0x7fff001fedc3 = 0xf0;
    *(uint8_t*)0x7fff001fedc2 = 0xdf;
    *(uint8_t*)0x7fff001fedc1 = 0x57;
    *(uint64_t*)0x7fff001fedc0 = v2796;

    // 0x182278fa4: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x38;
    *(uint8_t*)0x7fff001fed3e = 0xb1;
    *(uint8_t*)0x7fff001fed3d = 0x44;
    *(uint8_t*)0x7fff001fed3c = 0x8;
    *(uint8_t*)0x7fff001fed3b = 0x58;
    *(uint8_t*)0x7fff001fed3a = 0x7;
    *(uint8_t*)0x7fff001fed39 = 0x18;
    *(uint64_t*)0x7fff001fed38 = v3644;

    // 0x182278fb8: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x3;
    *(uint8_t*)0x7fff001fec9e = 0x59;
    *(uint8_t*)0x7fff001fec9d = 0x3b;
    *(uint8_t*)0x7fff001fec9c = 0x2d;
    *(uint8_t*)0x7fff001fec9b = 0x9c;
    *(uint8_t*)0x7fff001fec9a = 0xe9;
    *(uint8_t*)0x7fff001fec99 = 0x40;
    *(uint64_t*)0x7fff001fec98 = v3675;

    // 0x182278fc2: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = t514;
    *(uint8_t*)0x7fff001fec96 = t515;
    *(uint8_t*)0x7fff001fec95 = t516;
    *(uint8_t*)0x7fff001fec94 = t517;
    *(uint8_t*)0x7fff001fec93 = t518;
    *(uint8_t*)0x7fff001fec92 = t519;
    *(uint8_t*)0x7fff001fec91 = t520;
    *(uint64_t*)0x7fff001fec90 = v3694;

    // 0x182279016: movdqu xmmword ptr [rcx + rdx], xmm2
    *(uint8_t*)0x60000000040f = 0x0;
    *(uint8_t*)0x60000000040e = 0x0;
    *(uint8_t*)0x60000000040d = 0x0;
    *(uint8_t*)0x60000000040c = 0x0;
    *(uint8_t*)0x60000000040b = 0x0;
    *(uint8_t*)0x60000000040a = 0x0;
    *(uint8_t*)0x600000000409 = 0x0;
    *(uint8_t*)0x600000000408 = 0x0;
    *(uint8_t*)0x600000000407 = 0x0;
    *(uint8_t*)0x600000000406 = 0x0;
    *(uint8_t*)0x600000000405 = 0x0;
    *(uint8_t*)0x600000000404 = 0x0;
    *(uint8_t*)0x600000000403 = 0x0;
    *(uint8_t*)0x600000000402 = 0x0;
    *(uint8_t*)0x600000000401 = 0x0;
    *(uint128_t*)0x600000000400 = 0x0;

    // 0x18227901f: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t521;
    *(uint8_t*)0x7fff001fee0e = t522;
    *(uint8_t*)0x7fff001fee0d = t523;
    *(uint8_t*)0x7fff001fee0c = t524;
    *(uint8_t*)0x7fff001fee0b = t525;
    *(uint8_t*)0x7fff001fee0a = t526;
    *(uint8_t*)0x7fff001fee09 = t527;
    *(uint64_t*)0x7fff001fee08 = v2983;

    // 0x182279038: cmp rax, r11
    *(bytes<0>*)<sym> = t528;

    // 0x182279040: adc ecx, r8d
    *(bytes<0>*)<sym> = t529;

    // 0x182279046: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v3077;

    // 0x182279086: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t530;
    *(uint8_t*)0x7fff001fee1e = t531;
    *(uint8_t*)0x7fff001fee1d = t532;
    *(uint8_t*)0x7fff001fee1c = t533;
    *(uint8_t*)0x7fff001fee1b = t534;
    *(uint8_t*)0x7fff001fee1a = t535;
    *(uint8_t*)0x7fff001fee19 = t536;
    *(uint64_t*)0x7fff001fee18 = v3953;

    // 0x18227909f: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3988;

    // 0x1822790b2: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4011;

    // 0x1822790f7: cmp rcx, r15
    *(bytes<0>*)<sym> = t537;

    // 0x1822790ff: adc esi, r11d
    *(bytes<0>*)<sym> = t538;

    // 0x182279106: movdqu xmmword ptr [rax + rdx], xmm1
    *(uint8_t*)0x60000000041f = 0x0;
    *(uint8_t*)0x60000000041e = 0x0;
    *(uint8_t*)0x60000000041d = 0x0;
    *(uint8_t*)0x60000000041c = 0x0;
    *(uint8_t*)0x60000000041b = 0x0;
    *(uint8_t*)0x60000000041a = 0x0;
    *(uint8_t*)0x600000000419 = 0x0;
    *(uint8_t*)0x600000000418 = 0x0;
    *(uint8_t*)0x600000000417 = 0x0;
    *(uint8_t*)0x600000000416 = 0x0;
    *(uint8_t*)0x600000000415 = 0x0;
    *(uint8_t*)0x600000000414 = 0x0;
    *(uint8_t*)0x600000000413 = 0x0;
    *(uint8_t*)0x600000000412 = 0x0;
    *(uint8_t*)0x600000000411 = 0x0;
    *(uint128_t*)0x600000000410 = 0x0;

    // 0x182279123: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4147;

    // 0x18227913a: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4175;

    // 0x182279169: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x23;
    *(uint8_t*)0x7fff001fecce = 0x72;
    *(uint8_t*)0x7fff001feccd = 0xee;
    *(uint8_t*)0x7fff001feccc = 0xa0;
    *(uint8_t*)0x7fff001feccb = 0xbb;
    *(uint8_t*)0x7fff001fecca = 0x96;
    *(uint8_t*)0x7fff001fecc9 = 0x61;
    *(uint64_t*)0x7fff001fecc8 = v4232;

    // 0x182279180: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x7b;
    *(uint8_t*)0x7fff001fecc6 = 0xa9;
    *(uint8_t*)0x7fff001fecc5 = 0x19;
    *(uint8_t*)0x7fff001fecc4 = 0x3;
    *(uint8_t*)0x7fff001fecc3 = 0xa4;
    *(uint8_t*)0x7fff001fecc2 = 0x35;
    *(uint8_t*)0x7fff001fecc1 = 0x40;
    *(uint64_t*)0x7fff001fecc0 = v4259;

    // 0x18227918b: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = 0xff;
    *(uint8_t*)0x7fff001fecbe = 0xff;
    *(uint8_t*)0x7fff001fecbd = 0xff;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0xff;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xff;
    *(uint64_t*)0x7fff001fecb8 = v4278;

    // 0x1822791c2: movdqu xmmword ptr [rbx + rax], xmm1
    *(uint8_t*)0x60000000042f = 0x0;
    *(uint8_t*)0x60000000042d = 0x0;
    *(uint8_t*)0x60000000042c = 0x0;
    *(uint8_t*)0x60000000042b = 0x0;
    *(uint8_t*)0x60000000042a = 0x0;
    *(uint8_t*)0x600000000429 = 0x0;
    *(uint8_t*)0x600000000428 = 0x0;
    *(uint8_t*)0x600000000427 = 0x0;
    *(uint8_t*)0x600000000426 = 0x0;
    *(uint8_t*)0x600000000425 = 0x0;
    *(uint8_t*)0x600000000424 = 0x0;
    *(uint8_t*)0x600000000423 = 0x0;
    *(uint8_t*)0x600000000422 = 0x0;
    *(uint8_t*)0x600000000421 = 0x0;
    *(uint128_t*)0x600000000420 = 0x0;

    // 0x1822791df: cmp rax, r14
    *(bytes<0>*)<sym> = t539;

    // 0x1822791e2: adc edi, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t540;

    // 0x1822791f2: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v4042;

    // 0x18227920c: mov word ptr [rax + rdi], cx
    *(uint8_t*)0x600000000437 = 0x0;
    *(uint8_t*)0x600000000436 = 0x0;
    *(uint16_t*)0x600000000436 = 0x0;

    // 0x18227924b: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x73;
    *(uint8_t*)0x7fff001fec86 = 0x31;
    *(uint8_t*)0x7fff001fec85 = 0xd6;
    *(uint8_t*)0x7fff001fec84 = 0xbd;
    *(uint8_t*)0x7fff001fec83 = 0xa6;
    *(uint8_t*)0x7fff001fec82 = 0x86;
    *(uint8_t*)0x7fff001fec81 = 0x14;
    *(uint64_t*)0x7fff001fec80 = v4541;

    // 0x18227925f: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x7f;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x1f;
    *(uint8_t*)0x7fff001fec79 = 0xf0;
    *(uint64_t*)0x7fff001fec78 = v4562;

    // 0x182279270: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v4562;

    // 0x182279337: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x182279340: mov dword ptr [rbp - 0xc4], edi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint32_t*)0x7fff001fed6c = 0x1;

    // 0x182279375: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4767;

    // 0x182279385: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18227938f: mov dword ptr [rbp - 0xc8], edi
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x1;
    *(uint32_t*)0x7fff001fed68 = 0x1;

    // 0x1822793d6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822793e0: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4998;

    // 0x1822793fa: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v5031;

    // 0x18227942c: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4676;

    // 0x182279434: cmp r8, rdx
    *(bytes<0>*)<sym> = v5086;

    // 0x18227946f: cmp r15, rdi
    *(bytes<0>*)<sym> = v5203;

    // 0x182279479: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18227948f: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822794aa: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5320;

    // 0x1822794b7: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5341;

    // 0x1822794be: cmp r14, r10
    *(bytes<0>*)<sym> = v5341;

    // 0x1822794c5: cmp r10, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1822794d0: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5391;

    // 0x1822795e3: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5745;

    // 0x1822796d1: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v6019;

    // 0x1822796db: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = 0x8d;
    *(uint8_t*)0x7fff001feca6 = 0x6e;
    *(uint8_t*)0x7fff001feca5 = 0x38;
    *(uint8_t*)0x7fff001feca4 = 0x9a;
    *(uint8_t*)0x7fff001feca3 = 0x3f;
    *(uint8_t*)0x7fff001feca2 = 0x9e;
    *(uint8_t*)0x7fff001feca1 = 0x18;
    *(uint64_t*)0x7fff001feca0 = v6034;

    // 0x182279732: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfc62cbeca7f2c1d;

    // 0x18227976a: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6199;

    // 0x1822797b2: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6289;

    // 0x1822797d9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x3b9ae63e8f8365c7;

    // 0x1822797e3: mov dword ptr [rbp - 0xc0], edi
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x182279824: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x740859651e27f0f3;

    // 0x18227982e: mov dword ptr [rbp - 0xbc], edi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x18227987b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x86d4c912992120f1;

    // 0x182279882: mov dword ptr [rbp - 0xb8], esi
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1822798b7: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = 0x8e;
    *(uint8_t*)0x7fff001fecae = 0x60;
    *(uint8_t*)0x7fff001fecad = 0x88;
    *(uint8_t*)0x7fff001fecac = 0xfd;
    *(uint8_t*)0x7fff001fecab = 0x6c;
    *(uint8_t*)0x7fff001fecaa = 0x5;
    *(uint8_t*)0x7fff001feca9 = 0x8d;
    *(uint64_t*)0x7fff001feca8 = v6595;

    // 0x1822799c5: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6904;

    // 0x1822799e1: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t541;
    *(uint8_t*)0x7fff001fedde = t542;
    *(uint8_t*)0x7fff001feddd = t543;
    *(uint8_t*)0x7fff001feddc = t544;
    *(uint8_t*)0x7fff001feddb = t545;
    *(uint8_t*)0x7fff001fedda = t546;
    *(uint8_t*)0x7fff001fedd9 = t547;
    *(uint64_t*)0x7fff001fedd8 = v6939;

    // 0x1822799e5: mov r9d, ecx
    *(bytes<0>*)<sym> = t548;

    // 0x1822799e8: neg r9d
    *(bytes<0>*)<sym> = t549;

    // 0x1822799eb: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t550;
    *(uint8_t*)0x7fff001fedd6 = t551;
    *(uint8_t*)0x7fff001fedd5 = t552;
    *(uint8_t*)0x7fff001fedd4 = t553;
    *(uint8_t*)0x7fff001fedd3 = t554;
    *(uint8_t*)0x7fff001fedd2 = t555;
    *(uint8_t*)0x7fff001fedd1 = t556;
    *(uint64_t*)0x7fff001fedd0 = v6961;

    // 0x1822799ff: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t557;
    *(uint8_t*)0x7fff001fed0e = t558;
    *(uint8_t*)0x7fff001fed0d = t559;
    *(uint8_t*)0x7fff001fed0c = t560;
    *(uint8_t*)0x7fff001fed0b = t561;
    *(uint8_t*)0x7fff001fed0a = t562;
    *(uint8_t*)0x7fff001fed09 = t563;
    *(uint64_t*)0x7fff001fed08 = v6984;

    // 0x182279a12: cmp rcx, 1
    *(bytes<0>*)<sym> = t564;

    // 0x182279a19: adc edi, -1
    *(bytes<0>*)<sym> = t565;

    // 0x182279a28: cmp r10, rcx
    *(bytes<0>*)<sym> = t566;

    // 0x182279a2b: adc edi, 0
    *(bytes<0>*)<sym> = t567;

    // 0x182279a2e: shr edi, 0x16
    *(bytes<0>*)<sym> = t568;

    // 0x182279a31: and edi, 1
    *(bytes<0>*)<sym> = t569;

    // 0x182279a3b: mov r10d, ecx
    *(bytes<0>*)<sym> = t570;

    // 0x182279a41: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t571;
    *(uint8_t*)0x7fff001fed16 = t572;
    *(uint8_t*)0x7fff001fed15 = t573;
    *(uint8_t*)0x7fff001fed14 = t574;
    *(uint8_t*)0x7fff001fed13 = t575;
    *(uint8_t*)0x7fff001fed12 = t576;
    *(uint8_t*)0x7fff001fed11 = t577;
    *(uint64_t*)0x7fff001fed10 = v7092;

    // 0x182279ab0: mov ecx, esi
    *(bytes<0>*)<sym> = t578;

    // 0x182279ab8: movzx ecx, cl
    *(bytes<0>*)<sym> = t579;
    *(bytes<0>*)<sym> = t580;

    // 0x182279abb: mov dword ptr [rbp - 0xb4], ecx
    *(uint8_t*)0x7fff001fed7f = t581;
    *(uint8_t*)0x7fff001fed7e = t582;
    *(uint8_t*)0x7fff001fed7d = t583;
    *(uint8_t*)0x7fff001fed7c = v7270;
    *(uint32_t*)0x7fff001fed7c = v7271;

    // 0x182279ac4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7281;

    // 0x182279ae6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x93fca6c0b0076d37;

    // 0x182279aec: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x182279b28: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6750d08ff7f79d23;

    // 0x182279b2f: mov byte ptr [rbp - 3], sil
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x182279b62: mov r13d, esi
    *(bytes<0>*)<sym> = t584;

    // 0x182279b72: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdd57c40e3ac854d7;

    // 0x182279b78: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x182279bbc: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0xad;
    *(uint8_t*)0x7fff001fece6 = 0x64;
    *(uint8_t*)0x7fff001fece5 = 0x5f;
    *(uint8_t*)0x7fff001fece4 = 0x60;
    *(uint8_t*)0x7fff001fece3 = 0xa1;
    *(uint8_t*)0x7fff001fece2 = 0xd5;
    *(uint8_t*)0x7fff001fece1 = 0xe4;
    *(uint64_t*)0x7fff001fece0 = v7563;

    // 0x182279be1: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7608;

    // 0x182279bee: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7592;

    // 0x182279bf2: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v7625;

    // 0x182279c3e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7732;

    // 0x182279c45: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xb7;
    *(uint8_t*)0x7fff001fee0e = 0xd6;
    *(uint8_t*)0x7fff001fee0d = 0x93;
    *(uint8_t*)0x7fff001fee0c = 0x39;
    *(uint8_t*)0x7fff001fee0b = 0x65;
    *(uint8_t*)0x7fff001fee0a = 0xdf;
    *(uint8_t*)0x7fff001fee09 = 0xe9;
    *(uint64_t*)0x7fff001fee08 = v7756;

    // 0x182279c8a: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7837;

    // 0x182279c9e: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7859;

    // 0x182279cda: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7941;

    // 0x182279ce1: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v7959;

    // 0x182279cec: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v7981;

    // 0x182279d5c: and edi, 0x65b2e8
    *(bytes<0>*)<sym> = t585;

    // 0x182279d67: cmp rcx, r12
    *(bytes<0>*)<sym> = t586;

    // 0x182279d6d: or eax, edi
    *(bytes<0>*)<sym> = t587;

    // 0x182279d6f: cmp r12, r10
    *(bytes<0>*)<sym> = t588;

    // 0x182279d72: adc r14d, 0
    *(bytes<0>*)<sym> = t589;

    // 0x182279d76: sub r14d, eax
    *(bytes<0>*)<sym> = t590;

    // 0x182279d79: add r14d, 0x72d974
    *(bytes<0>*)<sym> = t591;

    // 0x182279deb: cmp rdx, rdi
    *(bytes<0>*)<sym> = v8287;

    // 0x182279e61: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8494;

    // 0x182279ee0: movzx esi, sil
    *(bytes<0>*)<sym> = t592;
    *(bytes<0>*)<sym> = t593;

    // 0x182279ee4: and esi, edx
    *(bytes<0>*)<sym> = t594;

    // 0x182279ef2: and esi, 1
    *(bytes<0>*)<sym> = t595;

    // 0x182279f08: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t596;
    *(uint8_t*)0x7fff001fedee = t597;
    *(uint8_t*)0x7fff001feded = t598;
    *(uint8_t*)0x7fff001fedec = t599;
    *(uint8_t*)0x7fff001fedeb = t600;
    *(uint8_t*)0x7fff001fedea = t601;
    *(uint8_t*)0x7fff001fede9 = t602;
    *(uint64_t*)0x7fff001fede8 = v8691;

    // 0x182279f1d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t603;
    *(uint8_t*)0x7fff001fedce = t604;
    *(uint8_t*)0x7fff001fedcd = t605;
    *(uint8_t*)0x7fff001fedcc = t606;
    *(uint8_t*)0x7fff001fedcb = t607;
    *(uint8_t*)0x7fff001fedca = t608;
    *(uint8_t*)0x7fff001fedc9 = t609;
    *(uint64_t*)0x7fff001fedc8 = v8725;

    // 0x182279f28: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t610;
    *(uint8_t*)0x7fff001fede6 = t611;
    *(uint8_t*)0x7fff001fede5 = t612;
    *(uint8_t*)0x7fff001fede4 = t613;
    *(uint8_t*)0x7fff001fede3 = t614;
    *(uint8_t*)0x7fff001fede2 = t615;
    *(uint8_t*)0x7fff001fede1 = t616;
    *(uint64_t*)0x7fff001fede0 = v8744;

    // 0x182279f69: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8802;

    // 0x182279fa2: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8898;

    // 0x182279fad: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8920;

    // 0x182279fd0: mov esi, eax
    *(bytes<0>*)<sym> = t617;

    // 0x182279fd2: and esi, 7
    *(bytes<0>*)<sym> = t618;

    // 0x182279fe5: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t619;
    *(uint8_t*)0x7fff001fed8e = t620;
    *(uint8_t*)0x7fff001fed8d = t621;
    *(uint8_t*)0x7fff001fed8c = t622;
    *(uint8_t*)0x7fff001fed8b = t623;
    *(uint8_t*)0x7fff001fed8a = t624;
    *(uint8_t*)0x7fff001fed89 = t625;
    *(uint64_t*)0x7fff001fed88 = v8983;

    // 0x182279ff2: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t626;
    *(uint8_t*)0x7fff001fed86 = t627;
    *(uint8_t*)0x7fff001fed85 = t628;
    *(uint8_t*)0x7fff001fed84 = t629;
    *(uint8_t*)0x7fff001fed83 = t630;
    *(uint8_t*)0x7fff001fed82 = t631;
    *(uint8_t*)0x7fff001fed81 = t632;
    *(uint64_t*)0x7fff001fed80 = v9002;

    // 0x182279ffb: cmp qword ptr [rbp - 0x128], rax
    *(bytes<0>*)<sym> = t633;

    // 0x18227a009: add r14d, ecx
    *(bytes<0>*)<sym> = t634;

    // 0x18227a00f: cmp rdi, rax
    *(bytes<0>*)<sym> = t635;

    // 0x18227a016: sub r14d, r12d
    *(bytes<0>*)<sym> = t636;

    // 0x18227a019: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t637;
    *(uint8_t*)0x7fff001fedde = t638;
    *(uint8_t*)0x7fff001feddd = t639;
    *(uint8_t*)0x7fff001feddc = t640;
    *(uint8_t*)0x7fff001feddb = t641;
    *(uint8_t*)0x7fff001fedda = t642;
    *(uint8_t*)0x7fff001fedd9 = t643;
    *(uint64_t*)0x7fff001fedd8 = v9068;

    // 0x18227a045: sub edi, ecx
    *(bytes<0>*)<sym> = t644;

    // 0x18227a047: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t645;
    *(uint8_t*)0x7fff001fedd6 = t646;
    *(uint8_t*)0x7fff001fedd5 = t647;
    *(uint8_t*)0x7fff001fedd4 = t648;
    *(uint8_t*)0x7fff001fedd3 = t649;
    *(uint8_t*)0x7fff001fedd2 = t650;
    *(uint8_t*)0x7fff001fedd1 = t651;
    *(uint64_t*)0x7fff001fedd0 = v9131;

    // 0x18227a05d: cmp rax, 7
    *(bytes<0>*)<sym> = t652;

    // 0x18227a064: cmp rcx, 0xb
    *(bytes<0>*)<sym> = t653;

    // 0x18227a068: mov eax, r12d
    *(bytes<0>*)<sym> = t654;

    // 0x18227a06b: adc eax, edi
    *(bytes<0>*)<sym> = t655;

    // 0x18227a06d: sub eax, edx
    *(bytes<0>*)<sym> = t656;

    // 0x18227a06f: shr eax, 0x16
    *(bytes<0>*)<sym> = t657;

    // 0x18227a072: and eax, 1
    *(bytes<0>*)<sym> = t658;

    // 0x18227a07c: mov edi, r15d
    *(bytes<0>*)<sym> = t659;

    // 0x18227a177: mov ecx, r11d
    *(bytes<0>*)<sym> = t660;

    // 0x18227a17e: movzx r15d, cl
    *(bytes<0>*)<sym> = t661;
    *(bytes<0>*)<sym> = t662;

    // 0x18227a1cc: lea edx, [r12 + r10]
    *(bytes<0>*)<sym> = t663;

    // 0x18227a1d0: imul edx, r15d
    *(bytes<0>*)<sym> = t664;

    // 0x18227a1d4: cmp rax, rcx
    *(bytes<0>*)<sym> = t665;

    // 0x18227a1d7: adc r10d, r12d
    *(bytes<0>*)<sym> = t666;

    // 0x18227a1da: cmp rcx, 1
    *(bytes<0>*)<sym> = t667;

    // 0x18227a1de: adc r10d, -1
    *(bytes<0>*)<sym> = t668;

    // 0x18227a1e2: sub r10d, edx
    *(bytes<0>*)<sym> = t669;

    // 0x18227a1f4: add r10d, 0x3fffff
    *(bytes<0>*)<sym> = t670;

    // 0x18227a1fb: shr r10d, 0x16
    *(bytes<0>*)<sym> = t671;

    // 0x18227a1ff: and r10d, 1
    *(bytes<0>*)<sym> = t672;

    // 0x18227a203: mov esi, r8d
    *(bytes<0>*)<sym> = t673;

    // 0x18227a313: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = 0xb7;
    *(uint8_t*)0x7fff001fee46 = 0xd6;
    *(uint8_t*)0x7fff001fee45 = 0x93;
    *(uint8_t*)0x7fff001fee44 = 0x39;
    *(uint8_t*)0x7fff001fee43 = 0x65;
    *(uint8_t*)0x7fff001fee42 = 0xdf;
    *(uint8_t*)0x7fff001fee41 = 0xe9;
    *(uint64_t*)0x7fff001fee40 = v10031;

    // 0x18227a31e: mov qword ptr [r12 + 0x10], rdx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = v10044;

    // 0x18227a32a: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v10057;

    // 0x18227a333: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t674;
    *(uint8_t*)0x7fff001fee8e = t675;
    *(uint8_t*)0x7fff001fee8d = t676;
    *(uint8_t*)0x7fff001fee8c = t677;
    *(uint8_t*)0x7fff001fee8b = t678;
    *(uint8_t*)0x7fff001fee8a = t679;
    *(uint8_t*)0x7fff001fee89 = t680;
    *(uint64_t*)0x7fff001fee88 = v10070;

    // 0x18227a33c: mov qword ptr [r12 + 0x40], rdx
    *(uint8_t*)0x7fff001fee87 = t681;
    *(uint8_t*)0x7fff001fee86 = t682;
    *(uint8_t*)0x7fff001fee85 = t683;
    *(uint8_t*)0x7fff001fee84 = t684;
    *(uint8_t*)0x7fff001fee83 = t685;
    *(uint8_t*)0x7fff001fee82 = t686;
    *(uint8_t*)0x7fff001fee81 = t687;
    *(uint64_t*)0x7fff001fee80 = v10083;

    // 0x18227a348: mov qword ptr [r12 + 0x68], rdx
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v10096;

    // 0x18227a34d: mov qword ptr [r12 + 0xd8], r13
    *(uint8_t*)0x7fff001fef1f = t688;
    *(uint8_t*)0x7fff001fef1e = t689;
    *(uint8_t*)0x7fff001fef1d = t690;
    *(uint8_t*)0x7fff001fef1c = t691;
    *(uint8_t*)0x7fff001fef1b = t692;
    *(uint8_t*)0x7fff001fef1a = t693;
    *(uint8_t*)0x7fff001fef19 = t694;
    *(uint64_t*)0x7fff001fef18 = v8951;

    // 0x18227a361: movzx ecx, r8b
    *(bytes<0>*)<sym> = t695;
    *(bytes<0>*)<sym> = t696;

    // 0x18227a374: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10155;

    // 0x18227a3b4: mov qword ptr [r12 + 0x130], rdx
    *(uint8_t*)0x7fff001fef77 = t697;
    *(uint8_t*)0x7fff001fef76 = t698;
    *(uint8_t*)0x7fff001fef75 = t699;
    *(uint8_t*)0x7fff001fef74 = t700;
    *(uint8_t*)0x7fff001fef73 = t701;
    *(uint8_t*)0x7fff001fef72 = t702;
    *(uint8_t*)0x7fff001fef71 = t703;
    *(uint64_t*)0x7fff001fef70 = v10225;

    // 0x18227a3e5: lea esi, [rsi + rdi*2]
    *(bytes<0>*)<sym> = t704;

    // 0x18227a3e8: imul r15d, esi
    *(bytes<0>*)<sym> = t705;

    // 0x18227a3ec: sub esi, r15d
    *(bytes<0>*)<sym> = t706;

    // 0x18227a3f3: add esi, 0xff800001
    *(bytes<0>*)<sym> = t707;

    // 0x18227a3f9: imul esi, ecx
    *(bytes<0>*)<sym> = t708;

    // 0x18227a405: mov r8d, edx
    *(bytes<0>*)<sym> = t709;

    // 0x18227a408: and r8d, ecx
    *(bytes<0>*)<sym> = t710;

    // 0x18227a41c: and edx, 1
    *(bytes<0>*)<sym> = t711;

    // 0x18227a41f: add esi, 0x7fffff
    *(bytes<0>*)<sym> = t712;

    // 0x18227a425: and ecx, esi
    *(bytes<0>*)<sym> = t713;

    // 0x18227a427: lea ecx, [rdx + rcx*2]
    *(bytes<0>*)<sym> = t714;

    // 0x18227a42a: and esi, 0xf00000
    *(bytes<0>*)<sym> = t715;

    // 0x18227a430: lea edx, [rcx + rsi*2]
    *(bytes<0>*)<sym> = t716;

    // 0x18227a452: add r8d, r8d
    *(bytes<0>*)<sym> = t717;

    // 0x18227a45b: cmp r8, r9
    *(bytes<0>*)<sym> = t718;

    // 0x18227a462: add edi, edx
    *(bytes<0>*)<sym> = t719;

    // 0x18227a486: shr edi, 1
    *(bytes<0>*)<sym> = t720;

    // 0x18227a488: cmp rdx, r8
    *(bytes<0>*)<sym> = t721;

    // 0x18227a48b: adc edi, 0
    *(bytes<0>*)<sym> = t722;

    // 0x18227a514: mov qword ptr [r12 + 0x160], r8
    *(uint8_t*)0x7fff001fefa7 = t723;
    *(uint8_t*)0x7fff001fefa6 = t724;
    *(uint8_t*)0x7fff001fefa5 = t725;
    *(uint8_t*)0x7fff001fefa4 = t726;
    *(uint8_t*)0x7fff001fefa3 = t727;
    *(uint8_t*)0x7fff001fefa2 = t728;
    *(uint8_t*)0x7fff001fefa1 = t729;
    *(uint64_t*)0x7fff001fefa0 = v10737;

    // 0x18227a5b4: mov qword ptr [r12 + 0x168], rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0xf;
    *(uint8_t*)0x7fff001fefa9 = 0xfa;
    *(uint64_t*)0x7fff001fefa8 = v10883;

    // 0x18227a5d3: mov qword ptr [r12 + 0x178], rdx
    *(uint64_t*)0x7fff001fefb8 = v10954;

    // 0x18227a5db: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v10946;

    // 0x18227a651: mov qword ptr [r12 + 0x188], rcx
    *(uint64_t*)0x7fff001fefc8 = v11102;

    // 0x18227a6ca: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11229;

    // 0x1822229fc: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x2a;
    *(uint64_t*)0x7fff001fee38 = 0x182222a01;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    *(bytes<0>*)<sym> = t730;

    // 0x182222a09: call 0x180006342
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x2a;
    *(uint64_t*)0x7fff001feff8 = 0x182222a0e;

    // 0x180006342: push r15
    *(uint8_t*)0x7fff001feff7 = t731;
    *(uint8_t*)0x7fff001feff6 = t732;
    *(uint8_t*)0x7fff001feff5 = t733;
    *(uint8_t*)0x7fff001feff4 = t734;
    *(uint8_t*)0x7fff001feff3 = t735;
    *(uint8_t*)0x7fff001feff2 = t736;
    *(uint8_t*)0x7fff001feff1 = t737;
    *(uint64_t*)0x7fff001feff0 = v11460;

    // 0x180006344: push r14
    *(uint8_t*)0x7fff001fefef = t738;
    *(uint8_t*)0x7fff001fefee = t739;
    *(uint8_t*)0x7fff001fefed = t740;
    *(uint8_t*)0x7fff001fefec = t741;
    *(uint8_t*)0x7fff001fefeb = t742;
    *(uint8_t*)0x7fff001fefea = t743;
    *(uint8_t*)0x7fff001fefe9 = t744;
    *(uint64_t*)0x7fff001fefe8 = v11469;

    // 0x180006346: push r13
    *(uint8_t*)0x7fff001fefe7 = t745;
    *(uint8_t*)0x7fff001fefe6 = t746;
    *(uint8_t*)0x7fff001fefe5 = t747;
    *(uint8_t*)0x7fff001fefe4 = t748;
    *(uint8_t*)0x7fff001fefe3 = t749;
    *(uint8_t*)0x7fff001fefe2 = t750;
    *(uint8_t*)0x7fff001fefe1 = t751;
    *(uint64_t*)0x7fff001fefe0 = v11464;

    // 0x180006348: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v11456;

    // 0x18000634a: push rsi
    *(uint8_t*)0x7fff001fefd7 = t752;
    *(uint8_t*)0x7fff001fefd6 = t753;
    *(uint8_t*)0x7fff001fefd5 = t754;
    *(uint8_t*)0x7fff001fefd4 = t755;
    *(uint8_t*)0x7fff001fefd3 = t756;
    *(uint8_t*)0x7fff001fefd2 = t757;
    *(uint8_t*)0x7fff001fefd1 = t758;
    *(uint64_t*)0x7fff001fefd0 = v11499;

    // 0x18000634b: push rdi
    *(uint8_t*)0x7fff001fefcf = t759;
    *(uint8_t*)0x7fff001fefce = t760;
    *(uint8_t*)0x7fff001fefcd = t761;
    *(uint8_t*)0x7fff001fefcc = t762;
    *(uint8_t*)0x7fff001fefcb = t763;
    *(uint8_t*)0x7fff001fefca = t764;
    *(uint8_t*)0x7fff001fefc9 = t765;
    *(uint64_t*)0x7fff001fefc8 = v11489;

    // 0x18000634c: push rbp
    *(uint8_t*)0x7fff001fefc7 = t766;
    *(uint8_t*)0x7fff001fefc6 = t767;
    *(uint8_t*)0x7fff001fefc5 = t768;
    *(uint8_t*)0x7fff001fefc4 = t769;
    *(uint8_t*)0x7fff001fefc3 = t770;
    *(uint8_t*)0x7fff001fefc2 = t771;
    *(uint8_t*)0x7fff001fefc1 = t772;
    *(uint64_t*)0x7fff001fefc0 = v11503;

    // 0x18000634d: push rbx
    *(uint8_t*)0x7fff001fefbf = t773;
    *(uint8_t*)0x7fff001fefbe = t774;
    *(uint8_t*)0x7fff001fefbd = t775;
    *(uint8_t*)0x7fff001fefbc = t776;
    *(uint8_t*)0x7fff001fefbb = t777;
    *(uint8_t*)0x7fff001fefba = t778;
    *(uint8_t*)0x7fff001fefb9 = t779;
    *(uint64_t*)0x7fff001fefb8 = v11454;

    // 0x1800063cd: cmp rdi, r8
    *(bytes<0>*)<sym> = v11709;

    // 0x180006405: cmp r8, r15
    *(bytes<0>*)<sym> = t780;

    // 0x180006408: mov qword ptr [rsp + 0x20], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x1;
    *(uint8_t*)0x7fff001fefb3 = 0x80;
    *(uint8_t*)0x7fff001fefb2 = 0xf;
    *(uint8_t*)0x7fff001fefb1 = 0xfa;
    *(uint64_t*)0x7fff001fefb0 = v11511;

    // 0x180006412: mov ecx, r14d
    *(bytes<0>*)<sym> = t781;

    // 0x18000641e: cmp rbx, rcx
    *(bytes<0>*)<sym> = t782;

    // 0x180006426: cmp r8, rax
    *(bytes<0>*)<sym> = v11754;

    // 0x180006434: mov ecx, r14d
    *(bytes<0>*)<sym> = t781;

    // 0x180006473: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x64;
    *(uint64_t*)0x7fff001fef88 = 0x180006476;

    // 0xa892414863a89c79: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t783;
    *(uint8_t*)0xb0cb94ce00058000 = t783;

    // 0xa892414863a89c7b: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t784;
    *(uint8_t*)0xb0cb94ce00058000 = t784;

    // 0xa892414863a89c7d: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t785;
    *(uint8_t*)0xb0cb94ce00058000 = t785;

    // 0xa892414863a89c7f: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t786;
    *(uint8_t*)0xb0cb94ce00058000 = t786;

    // 0xa892414863a89c81: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t787;
    *(uint8_t*)0xb0cb94ce00058000 = t787;

    // 0xa892414863a89c83: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t788;
    *(uint8_t*)0xb0cb94ce00058000 = t788;

    // 0xa892414863a89c85: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t789;
    *(uint8_t*)0xb0cb94ce00058000 = t789;

    // 0xa892414863a89c87: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t790;
    *(uint8_t*)0xb0cb94ce00058000 = t790;

    // 0xa892414863a89c89: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t791;
    *(uint8_t*)0xb0cb94ce00058000 = t791;

    // 0xa892414863a89c8b: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t792;
    *(uint8_t*)0xb0cb94ce00058000 = t792;

    // 0xa892414863a89c8d: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t793;
    *(uint8_t*)0xb0cb94ce00058000 = t793;

    // 0xa892414863a89c8f: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t794;
    *(uint8_t*)0xb0cb94ce00058000 = t794;

    // 0xa892414863a89c91: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t795;
    *(uint8_t*)0xb0cb94ce00058000 = t795;

    // 0xa892414863a89c93: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t796;
    *(uint8_t*)0xb0cb94ce00058000 = t796;

    // 0xa892414863a89c95: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t797;
    *(uint8_t*)0xb0cb94ce00058000 = t797;

    // 0xa892414863a89c97: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t798;
    *(uint8_t*)0xb0cb94ce00058000 = t798;

    // 0xa892414863a89c99: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t799;
    *(uint8_t*)0xb0cb94ce00058000 = t799;

    // 0xa892414863a89c9b: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t800;
    *(uint8_t*)0xb0cb94ce00058000 = t800;

    // 0xa892414863a89c9d: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t801;
    *(uint8_t*)0xb0cb94ce00058000 = t801;

    // 0xa892414863a89c9f: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t802;
    *(uint8_t*)0xb0cb94ce00058000 = t802;

    // 0xa892414863a89ca1: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t803;
    *(uint8_t*)0xb0cb94ce00058000 = t803;

    // 0xa892414863a89ca3: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t804;
    *(uint8_t*)0xb0cb94ce00058000 = t804;

    // 0xa892414863a89ca5: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t805;
    *(uint8_t*)0xb0cb94ce00058000 = t805;

    // 0xa892414863a89ca7: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t806;
    *(uint8_t*)0xb0cb94ce00058000 = t806;

    // 0xa892414863a89ca9: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t807;
    *(uint8_t*)0xb0cb94ce00058000 = t807;

    // 0xa892414863a89cab: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t808;
    *(uint8_t*)0xb0cb94ce00058000 = t808;

    // 0xa892414863a89cad: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t809;
    *(uint8_t*)0xb0cb94ce00058000 = t809;

    // 0xa892414863a89caf: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t810;
    *(uint8_t*)0xb0cb94ce00058000 = t810;

    // 0xa892414863a89cb1: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t811;
    *(uint8_t*)0xb0cb94ce00058000 = t811;

    // 0xa892414863a89cb3: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t812;
    *(uint8_t*)0xb0cb94ce00058000 = t812;

    // 0xa892414863a89cb5: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t813;
    *(uint8_t*)0xb0cb94ce00058000 = t813;

    // 0xa892414863a89cb7: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t814;
    *(uint8_t*)0xb0cb94ce00058000 = t814;

    // 0xa892414863a89cb9: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t815;
    *(uint8_t*)0xb0cb94ce00058000 = t815;

    // 0xa892414863a89cbb: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t816;
    *(uint8_t*)0xb0cb94ce00058000 = t816;

    // 0xa892414863a89cbd: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t817;
    *(uint8_t*)0xb0cb94ce00058000 = t817;

    // 0xa892414863a89cbf: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t818;
    *(uint8_t*)0xb0cb94ce00058000 = t818;

    // 0xa892414863a89cc1: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t819;
    *(uint8_t*)0xb0cb94ce00058000 = t819;

    // 0xa892414863a89cc3: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t820;
    *(uint8_t*)0xb0cb94ce00058000 = t820;

    // 0xa892414863a89cc5: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t821;
    *(uint8_t*)0xb0cb94ce00058000 = t821;

    // 0xa892414863a89cc7: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t822;
    *(uint8_t*)0xb0cb94ce00058000 = t822;

    // 0xa892414863a89cc9: add byte ptr [rax], al
    *(uint8_t*)0xb0cb94ce00058000 = t823;
    *(uint8_t*)0xb0cb94ce00058000 = t823;
```
