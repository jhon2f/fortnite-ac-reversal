# Devirtualized pseudocode — chain bdll_1803b0d4d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b0d4d` |
| seed | `0xd3cbbaa86d516785` |
| insns_emulated | `3991` |
| expected_insns | `1483` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x53a4eff2cd5b20ea` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1410 |
| raw mem_writes | 6459 |
| stmts after lifting | 3145 |
| constant-only writes before fold | 1623 |
| constant-only writes after fold  | 1623 |
| byte-stores coalesced | 163 |
| stmts killed by DCE | 920 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x53a4eff2cd5b20ec
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2796)
    t2 = zext<?>(v2799)
    t3 = zext<?>(v2816)
    t4 = zext<?>(v2819)
    t5 = (v2827 >> 0x1e)
    t6 = zext<?>(v2847)
    t7 = zext<?>(v2850)
    t8 = zext<?>(v2875)
    t9 = zext<?>(v2878)
   t10 = zext<?>(v2889)
   t11 = (v2879 << 0x1e)
   t12 = (v2820 | v2897)
   t13 = (v2911 >> 0x3c)
   t14 = concat(extract<63:8>(v2924), (extract<7:0>(v2924) + zext<?>(v2944)))
   t15 = zext<?>(v2959)
   t16 = (v2960 << 0x3c)
   t17 = (v2904 & v2969)
   t18 = (v2971 | v2962)
   t19 = (v3018 - v2978)
   t20 = (v3075 - v2978)
   t21 = (v3077 - v3052)
   t22 = (v3052 + v2978)
   t23 = (v3300 ^ v3168)
   t24 = (v3302 + v3356)
   t25 = zext<?>(v3723)
   t26 = zext<?>(v3728)
   t27 = concat(0x0, ((v3745 == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v3755)
   t29 = (v3764 << 0x1e)
   t30 = (v3729 | v3766)
   t31 = concat(extract<63:8>(v3756), ((v3785 == 1) ? 0x1 : 0x0))
   t32 = concat(0x0, (((v3745 == 1) ? 0x1 : 0x0) & ((v3785 == 1) ? 0x1 : 0x0)))
   t33 = concat(0x0, ((((v3745 == 1) ? 0x1 : 0x0) & ((v3785 == 1) ? 0x1 : 0x0)) + v2939))
   t34 = zext<?>(v3805)
   t35 = (v3806 << 0x3c)
   t36 = (v3773 & v3815)
   t37 = (v3817 | v3808)
   t38 = (v3831 + v3824)
   t39 = (v3839 - v3690)
   t40 = (v3847 + v3705)
   t41 = (v4283 - v2978)
   t42 = (v3824 - v2978)
   t43 = (v4511 + v4533)
   t44 = (v4523 - v4533)
   t45 = (v4515 - v4533)
   t46 = zext<?>(v5280)
   t47 = zext<?>(v5285)
   t48 = zext<?>(v5303)
   t49 = (v5304 << 0x1e)
   t50 = (v5286 | v5314)
   t51 = zext<?>(v5328)
   t52 = concat(extract<63:8>(v5344), (extract<7:0>(v5344) + zext<?>(v5338)))
   t53 = zext<?>(v5355)
   t54 = (v5356 << 0x3c)
   t55 = (v5321 & v5365)
   t56 = (v5367 | v5358)
   t57 = (v4281 - v5374)
   t58 = (v5410 - v5393)
   t59 = (v5412 + v5403)
   t60 = (v5430 - v5393)
   t61 = (v5420 - v5440)
   t62 = (v5454 + v5444)
   t63 = (v5475 - v5393)
   t64 = (v5477 + v5466)
   t65 = (v5485 - v5452)
   t66 = (v5513 + v5505)
   t67 = (v5452 + v5393)
   t68 = (v5648 ^ v5646)
   t69 = (v5650 * v5646)
   t70 = (v5661 >> 0x3c)
   t71 = (v5687 >> 0x20)
   t72 = zext<?>(v5698)
   t73 = (v5691 >> (zext<64>(extract<7:0>(v5663)) & 0x3f))
   t74 = (v5724 ^ v5722)
   t75 = (v5726 * v5722)
   t76 = (v5737 >> 0x3c)
   t77 = (v5746 >> 0x20)
   t78 = zext<?>(v5757)
   t79 = (v5750 >> (zext<64>(extract<7:0>(v5739)) & 0x3f))
   t80 = (v5701 ^ v5657)
   t81 = (v5767 * v5646)
   t82 = (v5760 ^ v5733)
   t83 = (v5778 * v5722)
   t84 = (v5774 ^ v5785)
   t85 = (v5798 ^ v5796)
   t86 = (v5800 * v5796)
   t87 = (v5811 >> 0x3c)
   t88 = (v5820 >> 0x20)
   t89 = zext<?>(v5831)
   t90 = (v5824 >> (zext<64>(extract<7:0>(v5813)) & 0x3f))
   t91 = (v5841 ^ v5789)
   t92 = (v5834 ^ v5807)
   t93 = (v5850 * v5796)
   t94 = (v5857 ^ v5785)
   t95 = (v5868 ^ v5861)
   t96 = (v5870 | v5843)
   t97 = concat(extract<63:8>(v5733), ((v5966 == 1) ? 0x1 : 0x0))
   t98 = (v5974 ^ v5970)
   t99 = (v5976 * v5970)
  t100 = (v5987 >> 0x3c)
  t101 = (v5996 >> 0x20)
  t102 = zext<?>(v6007)
  t103 = (v6000 >> (zext<64>(extract<7:0>(v5989)) & 0x3f))
  t104 = (v6010 ^ v5983)
  t105 = (v6017 * v5970)
  t106 = concat(extract<63:8>(v5733), (((v5966 == 1) ? 0x1 : 0x0) & 0x1))
  t107 = (v6024 ^ v5785)
  t108 = concat(0x0, ((v6057 == 1) ? 0x1 : 0x0))
  t109 = (v6065 ^ v6063)
  t110 = (v6067 * v6063)
  t111 = (v6078 >> 0x3c)
  t112 = (v6087 >> 0x20)
  t113 = zext<?>(v6100)
  t114 = (v6093 >> (zext<64>(extract<7:0>(v6080)) & 0x3f))
  t115 = (v6103 ^ v6089)
  t116 = (v6110 * v6063)
  t117 = (v6117 ^ v5785)
  t118 = zext<?>(v6205)
  t119 = zext<?>(v6208)
  t120 = (v6303 + v6128)
  t121 = (v6305 + v6295)
  t122 = (v6313 * v6209)
  t123 = (v6295 - v6321)
  t124 = (v6355 + v6347)
  t125 = concat(extract<63:8>(v6128), 0x0)
  t126 = zext<?>(v6573)
  t127 = concat(extract<63:8>(v6574), 0x0)
  t128 = (v6347 + v6709)
  t129 = (v6750 + v6742)
  t130 = (v6870 + v6799)
  t131 = (v7293 + v6347)
  t132 = (v7332 + v7324)
  t133 = (v7350 + v6321)
  t134 = (v7382 + v7374)
  t135 = (v7439 * v7441)
  t136 = (v7443 + v7451)
  t137 = (v7441 - v7473)
  t138 = (v7481 + v7447)
  t139 = (v7508 ^ v7516)
  t140 = (v7518 + v7451)
  t141 = (v7535 | v7537)
  t142 = (v7539 * v7489)
  t143 = (v7525 - v7557)
  t144 = (v7489 - v7557)
  t145 = (v7557 + v7473)
  t146 = (v7624 + v7616)
  t147 = (v7679 ^ v7516)
  t148 = -(v7687)
  t149 = (v7718 - v7710)
  t150 = (v7734 - v7710)
  t151 = (v7736 - v7728)
  t152 = (v7752 - v7710)
  t153 = (v7754 - v7728)
  t154 = (v7728 + v7710)
  t155 = (v7778 * v7533)
  t156 = (v7762 - v7782)
  t157 = (v7744 - v7782)
  t158 = (v7770 + v7782)
  t159 = (v7855 + v7857)
  t160 = (v7877 + v7885)
  t161 = (v7933 - v7897)
  t162 = (v7949 - v7903)
  t163 = (v7959 * v7780)
  t164 = (v7941 - v7963)
  t165 = (v7977 + v7969)
  t166 = (v7961 - v7963)
  t167 = (v7903 + v7995)
  t168 = (v7997 + v7963)
  t169 = (v7857 + v8078)
  t170 = (v8080 + v3356)
  t171 = (v8096 * v8078)
  t172 = (v8098 + v7877)
  t173 = (v8110 * v8078)
  t174 = (v8112 + v7877)
  t175 = (v8102 - v8133)
  t176 = (v8088 - v8133)
  t177 = (v8116 - v8133)
  t178 = (v8133 + v7995)
  t179 = (v8137 * v7967)
  t180 = (v8145 - v8169)
  t181 = (v8153 - v8169)
  t182 = (v8161 + v8169)
  t183 = zext<?>(v8231)
  t184 = zext<?>(v8238)
  t185 = zext<?>(v8241)
  t186 = zext<?>(v8267)
  t187 = zext<?>(v8272)
  t188 = (v8283 & v8281)
  t189 = zext<?>(v8305)
  t190 = zext<?>(v8310)
  t191 = zext<?>(v8318)
  t192 = zext<?>(v8321)
  t193 = zext<?>(v8329)
  t194 = zext<?>(v8337)
  t195 = zext<?>(v8345)
  t196 = (v8362 >> 0x1e)
  t197 = zext<?>(v8373)
  t198 = zext<?>(v8376)
  t199 = (v8391 >> 0x1e)
  t200 = zext<?>(v8400)
  t201 = zext<?>(v8403)
  t202 = concat(0x0, (((~(v8427) & ~(v8431)) == 1) ? 0x1 : 0x0))
  t203 = concat(0x0, (((~(v8444) & ~(v8448)) == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v8452)
  t205 = zext<?>(v8461)
  t206 = (v8470 >> 0x1d)
  t207 = zext<?>(v8481)
  t208 = zext<?>(v8489)
  t209 = zext<?>(v8492)
  t210 = zext<?>(v8500)
  t211 = zext<?>(v8512)
  t212 = zext<?>(v8520)
  t213 = zext<?>(v8531)
  t214 = concat(0x0, (((~(v8548) & ~(v8552)) == 1) ? 0x1 : 0x0))
  t215 = zext<?>(v8556)
  t216 = zext<?>(v8565)
  t217 = zext<?>(v8574)
  t218 = (v8566 << 0x1e)
  t219 = (v8346 | v8582)
  t220 = (v8472 >> 0x3c)
  t221 = (v8623 >> 0x3c)
  t222 = concat(extract<63:8>(v8338), (((~(v8634) & ~(v8638)) == 1) ? 0x1 : 0x0))
  t223 = concat(extract<63:8>(v8453), ((v8647 == 1) ? 0x1 : 0x0))
  t224 = concat(0x0, ((((~(v8427) & ~(v8431)) == 1) ? 0x1 : 0x0) & ((v8647 == 1) ? 0x1 : 0x0)))
  t225 = concat(0x0, (((((~(v8427) & ~(v8431)) == 1) ? 0x1 : 0x0) & ((v8647 == 1) ? 0x1 : 0x0)) | (((~(v8634) & ~(v8638)) == 1) ? 0x1 : 0x0)))
  t226 = concat(0x0, ((v8695 == 1) ? 0x1 : 0x0))
  t227 = concat(extract<63:8>(v8625), (extract<7:0>(v8625) + 0x2))
  t228 = concat(extract<63:8>(v8625), ((extract<7:0>(v8625) + 0x2) + (((((~(v8427) & ~(v8431)) == 1) ? 0x1 : 0x0) & ((v8647 == 1) ? 0x1 : 0x0)) | (((~(v8634) & ~(v8638)) == 1) ? 0x1 : 0x0))))
  t229 = zext<?>(v8715)
  t230 = zext<?>(v8723)
  t231 = concat(extract<63:8>(v8716), (extract<7:0>(v8715) | extract<7:0>((v8707 + v8707))))
  t232 = (v8733 >> 0x3b)
  t233 = concat(extract<63:8>(v8716), ((extract<7:0>(v8715) | extract<7:0>((v8707 + v8707))) & extract<7:0>(v8735)))
  t234 = concat(0x0, ((((~(v8444) & ~(v8448)) == 1) ? 0x1 : 0x0) & ((v8695 == 1) ? 0x1 : 0x0)))
  t235 = concat(0x0, (((((~(v8444) & ~(v8448)) == 1) ? 0x1 : 0x0) & ((v8695 == 1) ? 0x1 : 0x0)) | (((~(v8667) & ~(v8671)) == 1) ? 0x1 : 0x0)))
  t236 = concat(extract<63:8>(v8812), (((~(v8765) & ~(v8769)) == 1) ? 0x1 : 0x0))
  t237 = concat(extract<63:8>(v8557), ((v8843 == 1) ? 0x1 : 0x0))
  t238 = concat(0x0, ((((~(v8548) & ~(v8552)) == 1) ? 0x1 : 0x0) & ((v8843 == 1) ? 0x1 : 0x0)))
  t239 = concat(0x0, (((((~(v8548) & ~(v8552)) == 1) ? 0x1 : 0x0) & ((v8843 == 1) ? 0x1 : 0x0)) | (((~(v8765) & ~(v8769)) == 1) ? 0x1 : 0x0)))
  t240 = concat(0x0, ((((((~(v8548) & ~(v8552)) == 1) ? 0x1 : 0x0) & ((v8843 == 1) ? 0x1 : 0x0)) | (((~(v8765) & ~(v8769)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v8715) | extract<7:0>((v8707 + v8707))) & extract<7:0>(v8735))))
  t241 = concat(extract<63:8>(v8625), (((extract<7:0>(v8625) + 0x2) + (((((~(v8427) & ~(v8431)) == 1) ? 0x1 : 0x0) & ((v8647 == 1) ? 0x1 : 0x0)) | (((~(v8634) & ~(v8638)) == 1) ? 0x1 : 0x0))) + v8611))
  t242 = concat(extract<63:8>(v8625), ((((extract<7:0>(v8625) + 0x2) + (((((~(v8427) & ~(v8431)) == 1) ? 0x1 : 0x0) & ((v8647 == 1) ? 0x1 : 0x0)) | (((~(v8634) & ~(v8638)) == 1) ? 0x1 : 0x0))) + v8611) + (((((~(v8444) & ~(v8448)) == 1) ? 0x1 : 0x0) & ((v8695 == 1) ? 0x1 : 0x0)) | (((~(v8667) & ~(v8671)) == 1) ? 0x1 : 0x0))))
  t243 = concat(extract<63:8>(v8625), (((((extract<7:0>(v8625) + 0x2) + (((((~(v8427) & ~(v8431)) == 1) ? 0x1 : 0x0) & ((v8647 == 1) ? 0x1 : 0x0)) | (((~(v8634) & ~(v8638)) == 1) ? 0x1 : 0x0))) + v8611) + (((((~(v8444) & ~(v8448)) == 1) ? 0x1 : 0x0) & ((v8695 == 1) ? 0x1 : 0x0)) | (((~(v8667) & ~(v8671)) == 1) ? 0x1 : 0x0))) - ((((((~(v8548) & ~(v8552)) == 1) ? 0x1 : 0x0) & ((v8843 == 1) ? 0x1 : 0x0)) | (((~(v8765) & ~(v8769)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v8715) | extract<7:0>((v8707 + v8707))) & extract<7:0>(v8735)))))
  t244 = zext<?>(v8894)
  t245 = (v8895 << 0x3c)
  t246 = (v8904 & v8589)
  t247 = (v8906 | v8897)
  t248 = (v8920 & v8913)
  t249 = (v8922 * v8285)
  t250 = (v8913 >> 0x24)
  t251 = zext<?>(v8946)
  t252 = zext<?>(v8949)
  t253 = (v8954 >> 0x24)
  t254 = zext<?>(v8965)
  t255 = zext<?>(v8970)
  t256 = (v8971 << 0x24)
  t257 = (v8979 + v8933)
  t258 = -(v8986)
  t259 = (v9022 - v9014)
  t260 = (v9032 * v9024)
  t261 = (v9038 - v9014)
  t262 = (v9014 + v9034)
  t263 = (v9040 - v9034)
  t264 = (v9024 - v9034)
  t265 = zext<?>(v9128)
  t266 = zext<?>(v9137)
  t267 = (v9146 * v9138)
  t268 = (v9156 | v9163)
  t269 = (v9126 - v8986)
  t270 = (v9181 * v9188)
  t271 = (v9148 - v8986)
  t272 = (v8986 + v9196)
  t273 = (v9200 - v9196)
  t274 = (v9188 - v9196)
  t275 = (v9339 - v8956)
  t276 = (v9341 + v7915)
  t277 = (v9359 + v9357)
  t278 = (v9373 * v8956)
  t279 = (v9655 * v9657)
  t280 = (v9663 * v9657)
  t281 = (v9671 - v9707)
  t282 = (v9723 - v9703)
  t283 = (v9739 - v9703)
  t284 = (v9731 * v9550)
  t285 = (v9715 - v9765)
  t286 = (v9747 - v9765)
  t287 = (v9757 + v9765)
  t288 = zext<?>(v9985)
  t289 = (v9896 * v9993)
  t290 = (v9993 * v9888)
  t291 = extract<127:64>((zext<?>(v9993) * 0xd80a7496dd3bc866))
  t292 = (v10005 + v10000)
  t293 = (v10004 + v5042)
  t294 = (v10009 + zext<?>(v10019))
  t295 = (v10095 | v10102)
  t296 = (v10111 * v10104)
  t297 = (v10117 + v10113)
  t298 = (v10142 + v6121)
  t299 = (v10144 * v9550)
  t300 = (v10156 - v10152)
  t301 = (v10166 + v10158)
  t302 = (v10152 + v10180)
  t303 = (v10198 - v10190)
  t304 = (v10208 + v10190)
  t305 = (v10288 * v9550)
  t306 = (v10278 - v10296)
  t307 = (v10308 + v10300)
  t308 = (v10332 + v10330)
  t309 = (v10354 + v10346)
  t310 = (v10376 + v10368)
  t311 = (v10400 + v10296)
  t312 = (v10448 + v10440)
  t313 = (v10450 + v7409)
  t314 = zext<?>(v10550)
  t315 = (v10643 * v10641)
  t316 = (v10649 >> 0x20)
  t317 = (v10658 >> 0x3c)
  t318 = (v10651 >> (zext<64>(extract<7:0>(v10660)) & 0x3f))
  t319 = (v10667 ^ v10645)
  t320 = (v10676 * v10641)
  t321 = (v10683 ^ v10639)
  t322 = (v10694 * v10687)
  t323 = -(v10696)
  t324 = (v10712 * v10687)
  t325 = -(v10714)
  t326 = (v10730 * v10687)
  t327 = -(v10732)
  t328 = (v10748 * v10687)
  t329 = (v10754 ^ v10639)
  t330 = (v10756 ^ v10750)
  t331 = (v10770 * v10687)
  t332 = (v10776 - v10772)
  t333 = extract<63:56>(v2059)
  t334 = extract<55:48>(v2059)
  t335 = extract<47:40>(v2059)
  t336 = extract<39:32>(v2059)
  t337 = extract<31:24>(v2059)
  t338 = extract<23:16>(v2059)
  t339 = extract<15:8>(v2059)
  t340 = extract<63:56>(v2050)
  t341 = extract<55:48>(v2050)
  t342 = extract<47:40>(v2050)
  t343 = extract<39:32>(v2050)
  t344 = extract<31:24>(v2050)
  t345 = extract<23:16>(v2050)
  t346 = extract<15:8>(v2050)
  t347 = extract<63:56>(v2056)
  t348 = extract<55:48>(v2056)
  t349 = extract<47:40>(v2056)
  t350 = extract<39:32>(v2056)
  t351 = extract<31:24>(v2056)
  t352 = extract<23:16>(v2056)
  t353 = extract<15:8>(v2056)
  t354 = extract<63:56>(v2048)
  t355 = extract<55:48>(v2048)
  t356 = extract<47:40>(v2048)
  t357 = extract<39:32>(v2048)
  t358 = extract<31:24>(v2048)
  t359 = extract<23:16>(v2048)
  t360 = extract<15:8>(v2048)
  t361 = extract<63:56>(v2049)
  t362 = extract<55:48>(v2049)
  t363 = extract<47:40>(v2049)
  t364 = extract<39:32>(v2049)
  t365 = extract<31:24>(v2049)
  t366 = extract<23:16>(v2049)
  t367 = extract<15:8>(v2049)
  t368 = extract<63:56>(v2055)
  t369 = extract<55:48>(v2055)
  t370 = extract<47:40>(v2055)
  t371 = extract<39:32>(v2055)
  t372 = extract<31:24>(v2055)
  t373 = extract<23:16>(v2055)
  t374 = extract<15:8>(v2055)
  t375 = extract<63:56>(v2054)
  t376 = extract<55:48>(v2054)
  t377 = extract<47:40>(v2054)
  t378 = extract<39:32>(v2054)
  t379 = extract<31:24>(v2054)
  t380 = extract<23:16>(v2054)
  t381 = extract<15:8>(v2054)
  t382 = extract<63:56>(v2051)
  t383 = extract<55:48>(v2051)
  t384 = extract<47:40>(v2051)
  t385 = extract<39:32>(v2051)
  t386 = extract<31:24>(v2051)
  t387 = extract<23:16>(v2051)
  t388 = extract<15:8>(v2051)
  t389 = extract<63:56>(v2247)
  t390 = extract<55:48>(v2247)
  t391 = extract<47:40>(v2247)
  t392 = extract<39:32>(v2247)
  t393 = extract<31:24>(v2247)
  t394 = extract<23:16>(v2247)
  t395 = extract<15:8>(v2247)
  t396 = extract<63:56>(v2058)
  t397 = extract<55:48>(v2058)
  t398 = extract<47:40>(v2058)
  t399 = extract<39:32>(v2058)
  t400 = extract<31:24>(v2058)
  t401 = extract<23:16>(v2058)
  t402 = extract<15:8>(v2058)
  t403 = extract<63:56>(v2053)
  t404 = extract<55:48>(v2053)
  t405 = extract<47:40>(v2053)
  t406 = extract<39:32>(v2053)
  t407 = extract<31:24>(v2053)
  t408 = extract<23:16>(v2053)
  t409 = extract<15:8>(v2053)
  t410 = extract<63:56>(v2057)
  t411 = extract<55:48>(v2057)
  t412 = extract<47:40>(v2057)
  t413 = extract<39:32>(v2057)
  t414 = extract<31:24>(v2057)
  t415 = extract<23:16>(v2057)
  t416 = extract<15:8>(v2057)
  t417 = extract<31:0>(v2792)
  t418 = (v2796 & 0x3fffffff)
  t419 = extract<31:24>(v2799)
  t420 = extract<23:16>(v2799)
  t421 = extract<15:8>(v2799)
  t422 = extract<31:0>((0x2340 + v2792))
  t423 = (v2816 & 0x3fffffff)
  t424 = extract<63:56>(v2829)
  t425 = extract<55:48>(v2829)
  t426 = extract<47:40>(v2829)
  t427 = extract<39:32>(v2829)
  t428 = extract<31:24>(v2829)
  t429 = extract<23:16>(v2829)
  t430 = extract<15:8>(v2829)
  t431 = extract<31:0>(v2829)
  t432 = (v2847 & 0x3fffffff)
  t433 = extract<31:24>(v2850)
  t434 = extract<23:16>(v2850)
  t435 = extract<15:8>(v2850)
  t436 = (v2819 - v2799)
  t437 = (v2875 + zext<?>(v2869))
  t438 = (v2878 & 0x3fffffff)
  t439 = extract<63:56>(v2792)
  t440 = extract<55:48>(v2792)
  t441 = extract<47:40>(v2792)
  t442 = extract<39:32>(v2792)
  t443 = extract<31:24>(v2792)
  t444 = extract<23:16>(v2792)
  t445 = extract<15:8>(v2792)
  t446 = extract<63:56>(v2924)
  t447 = extract<55:48>(v2924)
  t448 = extract<47:40>(v2924)
  t449 = extract<39:32>(v2924)
  t450 = extract<31:24>(v2924)
  t451 = extract<23:16>(v2924)
  t452 = extract<15:8>(v2924)
  t453 = (v2889 - v2850)
  t454 = (extract<7:0>(v2924) + zext<?>(v2944))
  t455 = zext<?>(v2958)
  t456 = extract<63:56>(v3018)
  t457 = extract<55:48>(v3018)
  t458 = extract<47:40>(v3018)
  t459 = extract<39:32>(v3018)
  t460 = extract<31:24>(v3018)
  t461 = extract<23:16>(v3018)
  t462 = extract<15:8>(v3018)
  t463 = extract<63:56>(v3077)
  t464 = extract<55:48>(v3077)
  t465 = extract<47:40>(v3077)
  t466 = extract<39:32>(v3077)
  t467 = extract<31:24>(v3077)
  t468 = extract<23:16>(v3077)
  t469 = extract<15:8>(v3077)
  t470 = extract<63:56>(v3129)
  t471 = extract<55:48>(v3129)
  t472 = extract<47:40>(v3129)
  t473 = extract<39:32>(v3129)
  t474 = extract<31:24>(v3129)
  t475 = extract<23:16>(v3129)
  t476 = extract<15:8>(v3129)
  t477 = extract<63:56>(v3155)
  t478 = extract<55:48>(v3155)
  t479 = extract<47:40>(v3155)
  t480 = extract<39:32>(v3155)
  t481 = extract<31:24>(v3155)
  t482 = extract<23:16>(v3155)
  t483 = extract<15:8>(v3155)
  t484 = extract<63:56>(v3168)
  t485 = extract<55:48>(v3168)
  t486 = extract<47:40>(v3168)
  t487 = extract<39:32>(v3168)
  t488 = extract<31:24>(v3168)
  t489 = extract<23:16>(v3168)
  t490 = extract<15:8>(v3168)
  t491 = extract<63:56>(v3181)
  t492 = extract<55:48>(v3181)
  t493 = extract<47:40>(v3181)
  t494 = extract<39:32>(v3181)
  t495 = extract<31:24>(v3181)
  t496 = extract<23:16>(v3181)
  t497 = extract<15:8>(v3181)
  t498 = extract<63:56>(v3196)
  t499 = extract<55:48>(v3196)
  t500 = extract<47:40>(v3196)
  t501 = extract<39:32>(v3196)
  t502 = extract<31:24>(v3196)
  t503 = extract<23:16>(v3196)
  t504 = extract<15:8>(v3196)
  t505 = extract<63:56>(v3209)
  t506 = extract<55:48>(v3209)
  t507 = extract<47:40>(v3209)
  t508 = extract<39:32>(v3209)
  t509 = extract<31:24>(v3209)
  t510 = extract<23:16>(v3209)
  t511 = extract<15:8>(v3209)
  t512 = extract<63:56>(v3235)
  t513 = extract<55:48>(v3235)
  t514 = extract<47:40>(v3235)
  t515 = extract<39:32>(v3235)
  t516 = extract<31:24>(v3235)
  t517 = extract<23:16>(v3235)
  t518 = extract<15:8>(v3235)
  t519 = extract<63:56>(v3336)
  t520 = extract<55:48>(v3336)
  t521 = extract<47:40>(v3336)
  t522 = extract<39:32>(v3336)
  t523 = extract<31:24>(v3336)
  t524 = extract<23:16>(v3336)
  t525 = extract<15:8>(v3336)
  t526 = extract<63:56>(v3375)
  t527 = extract<55:48>(v3375)
  t528 = extract<47:40>(v3375)
  t529 = extract<39:32>(v3375)
  t530 = extract<31:24>(v3375)
  t531 = extract<23:16>(v3375)
  t532 = extract<15:8>(v3375)
  t533 = extract<31:0>((v2792 + v3721))
  t534 = (v3723 & 0x3fffffff)
  t535 = (v3728 - 0x2258)
  t536 = (extract<31:0>(v3753) + extract<31:0>(v3751))
  t537 = (v3755 & 0x3fffffff)
  t538 = ((((v3745 == 1) ? 0x1 : 0x0) & ((v3785 == 1) ? 0x1 : 0x0)) + v2939)
  t539 = zext<?>(v3804)
  t540 = extract<63:56>(v4567)
  t541 = extract<55:48>(v4567)
  t542 = extract<47:40>(v4567)
  t543 = extract<39:32>(v4567)
  t544 = extract<31:24>(v4567)
  t545 = extract<23:16>(v4567)
  t546 = extract<15:8>(v4567)
  t547 = extract<31:0>((0x1a28 + v5278))
  t548 = (v5280 & 0x3fffffff)
  t549 = (v5285 - v2799)
  t550 = (extract<31:0>(v5301) + zext<?>(v5295))
  t551 = (v5303 & 0x3fffffff)
  t552 = (v5328 - v2850)
  t553 = (extract<7:0>(v5344) + zext<?>(v5338))
  t554 = zext<?>(v5354)
  t555 = extract<63:56>(v5531)
  t556 = extract<55:48>(v5531)
  t557 = extract<47:40>(v5531)
  t558 = extract<39:32>(v5531)
  t559 = extract<31:24>(v5531)
  t560 = extract<23:16>(v5531)
  t561 = extract<15:8>(v5531)
  t562 = extract<31:0>(v5663)
  t563 = extract<31:0>(v5739)
  t564 = extract<31:0>(v5813)
  t565 = extract<31:0>(v5989)
  t566 = (v6035 - v6042)
  t567 = extract<31:0>(v6080)
  t568 = extract<63:56>(v6121)
  t569 = extract<55:48>(v6121)
  t570 = extract<47:40>(v6121)
  t571 = extract<39:32>(v6121)
  t572 = extract<31:24>(v6121)
  t573 = extract<23:16>(v6121)
  t574 = extract<15:8>(v6121)
  t575 = (((v5966 == 1) ? 0x1 : 0x0) & 0x1)
  t576 = zext<?>(v6204)
  t577 = (extract<31:0>(v6061) & v6205)
  t578 = extract<63:56>(v6209)
  t579 = extract<55:48>(v6209)
  t580 = extract<47:40>(v6209)
  t581 = extract<39:32>(v6209)
  t582 = extract<31:24>(v6208)
  t583 = extract<23:16>(v6208)
  t584 = extract<15:8>(v6208)
  t585 = extract<63:56>(v6321)
  t586 = extract<55:48>(v6321)
  t587 = extract<47:40>(v6321)
  t588 = extract<39:32>(v6321)
  t589 = extract<31:24>(v6321)
  t590 = extract<23:16>(v6321)
  t591 = extract<15:8>(v6321)
  t592 = extract<31:0>(v6401)
  t593 = extract<63:56>(v7409)
  t594 = extract<55:48>(v7409)
  t595 = extract<47:40>(v7409)
  t596 = extract<39:32>(v7409)
  t597 = extract<31:24>(v7409)
  t598 = extract<23:16>(v7409)
  t599 = extract<15:8>(v7409)
  t600 = extract<63:56>(v7539)
  t601 = extract<55:48>(v7539)
  t602 = extract<47:40>(v7539)
  t603 = extract<39:32>(v7539)
  t604 = extract<31:24>(v7539)
  t605 = extract<23:16>(v7539)
  t606 = extract<15:8>(v7539)
  t607 = extract<63:56>(v7649)
  t608 = extract<55:48>(v7649)
  t609 = extract<47:40>(v7649)
  t610 = extract<39:32>(v7649)
  t611 = extract<31:24>(v7649)
  t612 = extract<23:16>(v7649)
  t613 = extract<15:8>(v7649)
  t614 = extract<63:56>(v7836)
  t615 = extract<55:48>(v7836)
  t616 = extract<47:40>(v7836)
  t617 = extract<39:32>(v7836)
  t618 = extract<31:24>(v7836)
  t619 = extract<23:16>(v7836)
  t620 = extract<15:8>(v7836)
  t621 = extract<63:56>(v8059)
  t622 = extract<55:48>(v8059)
  t623 = extract<47:40>(v8059)
  t624 = extract<39:32>(v8059)
  t625 = extract<31:24>(v8059)
  t626 = extract<23:16>(v8059)
  t627 = extract<15:8>(v8059)
  t628 = extract<31:0>((v8229 + v7885))
  t629 = extract<31:0>((v8232 + v8236))
  t630 = (v8231 & extract<31:0>(v8236))
  t631 = extract<31:0>((v8242 * 0x2))
  t632 = (v8238 - v8267)
  t633 = extract<63:56>(v8285)
  t634 = extract<55:48>(v8285)
  t635 = extract<47:40>(v8285)
  t636 = extract<39:32>(v8285)
  t637 = extract<31:24>(v8285)
  t638 = extract<23:16>(v8285)
  t639 = extract<15:8>(v8285)
  t640 = extract<31:0>(v8303)
  t641 = (v8305 & 0x3fffffff)
  t642 = extract<31:0>(v7885)
  t643 = (v8318 & 0x3fffffff)
  t644 = (v8231 & 0x3fffffff)
  t645 = (v8238 & 0x3fffffff)
  t646 = (v8272 & 0x3fffffff)
  t647 = extract<31:0>(v8366)
  t648 = (v8373 & 0x3fffffff)
  t649 = extract<31:24>(v8376)
  t650 = extract<23:16>(v8376)
  t651 = extract<15:8>(v8376)
  t652 = extract<31:0>(v8393)
  t653 = (v8400 & 0x3fffffff)
  t654 = extract<31:24>(v8403)
  t655 = extract<23:16>(v8403)
  t656 = extract<15:8>(v8403)
  t657 = (v8321 - v8329)
  t658 = (v8310 - v8337)
  t659 = (0x9fd62da4 + extract<31:0>(v8433))
  t660 = (extract<31:0>(v8393) + v8452)
  t661 = (v8329 >> 0x1d)
  t662 = extract<31:0>((v8482 + (v8462 * 0x2)))
  t663 = (v8489 & extract<31:0>(v8474))
  t664 = extract<31:0>((v8462 + v8450))
  t665 = extract<31:24>((v8462 + v8450))
  t666 = extract<23:16>((v8462 + v8450))
  t667 = extract<15:8>((v8462 + v8450))
  t668 = (v8461 & 0x3fffffff)
  t669 = (extract<31:0>(v8366) + v8500)
  t670 = (v8520 & 0x3fffffff)
  t671 = (v8345 - v8337)
  t672 = (v8492 + extract<31:0>(v8554))
  t673 = (v8520 - v8556)
  t674 = (0x3fffffff & v8565)
  t675 = extract<63:56>(v8596)
  t676 = extract<55:48>(v8596)
  t677 = extract<47:40>(v8596)
  t678 = extract<39:32>(v8596)
  t679 = extract<31:24>(v8596)
  t680 = extract<23:16>(v8596)
  t681 = extract<15:8>(v8596)
  t682 = (v8403 - v8512)
  t683 = (v8452 & 0x3fffffff)
  t684 = (v8376 - v8531)
  t685 = (v8500 & 0x3fffffff)
  t686 = (v8512 >> 0x1d)
  t687 = extract<31:0>((v8707 + v8707))
  t688 = (v8574 - v8531)
  t689 = extract<63:56>(v8773)
  t690 = extract<55:48>(v8773)
  t691 = extract<47:40>(v8773)
  t692 = extract<39:32>(v8773)
  t693 = extract<31:24>(v8773)
  t694 = extract<23:16>(v8773)
  t695 = extract<15:8>(v8773)
  t696 = extract<63:56>(v8786)
  t697 = extract<55:48>(v8786)
  t698 = extract<47:40>(v8786)
  t699 = extract<39:32>(v8786)
  t700 = extract<31:24>(v8786)
  t701 = extract<23:16>(v8786)
  t702 = extract<15:8>(v8786)
  t703 = extract<63:56>(v8799)
  t704 = extract<55:48>(v8799)
  t705 = extract<47:40>(v8799)
  t706 = extract<39:32>(v8799)
  t707 = extract<31:24>(v8799)
  t708 = extract<23:16>(v8799)
  t709 = extract<15:8>(v8799)
  t710 = extract<63:56>(v8812)
  t711 = extract<55:48>(v8812)
  t712 = extract<47:40>(v8812)
  t713 = extract<39:32>(v8812)
  t714 = extract<31:24>(v8812)
  t715 = extract<23:16>(v8812)
  t716 = extract<15:8>(v8812)
  t717 = extract<63:56>(v8221)
  t718 = extract<55:48>(v8221)
  t719 = extract<47:40>(v8221)
  t720 = extract<39:32>(v8221)
  t721 = extract<31:24>(v8221)
  t722 = extract<23:16>(v8221)
  t723 = extract<15:8>(v8221)
  t724 = (v8556 & 0x3fffffff)
  t725 = (((((extract<7:0>(v8625) + 0x2) + (((((~(v8427) & ~(v8431)) == 1) ? 0x1 : 0x0) & ((v8647 == 1) ? 0x1 : 0x0)) | (((~(v8634) & ~(v8638)) == 1) ? 0x1 : 0x0))) + v8611) + (((((~(v8444) & ~(v8448)) == 1) ? 0x1 : 0x0) & ((v8695 == 1) ? 0x1 : 0x0)) | (((~(v8667) & ~(v8671)) == 1) ? 0x1 : 0x0))) - ((((((~(v8548) & ~(v8552)) == 1) ? 0x1 : 0x0) & ((v8843 == 1) ? 0x1 : 0x0)) | (((~(v8765) & ~(v8769)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v8715) | extract<7:0>((v8707 + v8707))) & extract<7:0>(v8735))))
  t726 = zext<?>(v8893)
  t727 = extract<31:0>(v8944)
  t728 = (v8946 * extract<31:0>(v8942))
  t729 = (extract<31:0>(v8958) * extract<31:0>(v8589))
  t730 = (v8965 + v8949)
  t731 = extract<63:56>(v9098)
  t732 = extract<55:48>(v9098)
  t733 = extract<47:40>(v9098)
  t734 = extract<39:32>(v9098)
  t735 = extract<31:24>(v9098)
  t736 = extract<23:16>(v9098)
  t737 = extract<15:8>(v9098)
  t738 = (0x36d6b106 + extract<31:0>(v9126))
  t739 = (v9128 + 0x66aee0f5)
  t740 = extract<63:56>(v9260)
  t741 = extract<55:48>(v9260)
  t742 = extract<47:40>(v9260)
  t743 = extract<39:32>(v9260)
  t744 = extract<31:24>(v9260)
  t745 = extract<23:16>(v9260)
  t746 = extract<15:8>(v9260)
  t747 = extract<63:56>(v9419)
  t748 = extract<55:48>(v9419)
  t749 = extract<47:40>(v9419)
  t750 = extract<39:32>(v9419)
  t751 = extract<31:24>(v9419)
  t752 = extract<23:16>(v9419)
  t753 = extract<15:8>(v9419)
  t754 = extract<63:56>(v9845)
  t755 = extract<55:48>(v9845)
  t756 = extract<47:40>(v9845)
  t757 = extract<39:32>(v9845)
  t758 = extract<31:24>(v9845)
  t759 = extract<23:16>(v9845)
  t760 = extract<15:8>(v9845)
  t761 = (v6208 | 0x1)
  t762 = extract<63:56>(v10025)
  t763 = extract<55:48>(v10025)
  t764 = extract<47:40>(v10025)
  t765 = extract<39:32>(v10025)
  t766 = extract<31:24>(v10025)
  t767 = extract<23:16>(v10025)
  t768 = extract<15:8>(v10025)
  t769 = extract<63:56>(v10017)
  t770 = extract<55:48>(v10017)
  t771 = extract<47:40>(v10017)
  t772 = extract<39:32>(v10017)
  t773 = extract<31:24>(v10017)
  t774 = extract<23:16>(v10017)
  t775 = extract<15:8>(v10017)
  t776 = extract<63:56>(v10222)
  t777 = extract<55:48>(v10222)
  t778 = extract<47:40>(v10222)
  t779 = extract<39:32>(v10222)
  t780 = extract<31:24>(v10222)
  t781 = extract<23:16>(v10222)
  t782 = extract<15:8>(v10222)
  t783 = concat(v10034, v10035, v10036, v10037, v10038, v10039, v10040, v10041, v10045, v10046, v10047, v10048, v10049, v10050, v10051, v10052)
  t784 = extract<63:56>(v10514)
  t785 = extract<55:48>(v10514)
  t786 = extract<47:40>(v10514)
  t787 = extract<39:32>(v10514)
  t788 = extract<31:24>(v10514)
  t789 = extract<23:16>(v10514)
  t790 = extract<15:8>(v10514)
  t791 = extract<63:56>(v10518)
  t792 = extract<55:48>(v10518)
  t793 = extract<47:40>(v10518)
  t794 = extract<39:32>(v10518)
  t795 = extract<31:24>(v10518)
  t796 = extract<23:16>(v10518)
  t797 = extract<15:8>(v10518)
  t798 = extract<63:56>(v10534)
  t799 = extract<55:48>(v10534)
  t800 = extract<47:40>(v10534)
  t801 = extract<39:32>(v10534)
  t802 = extract<31:24>(v10534)
  t803 = extract<23:16>(v10534)
  t804 = extract<15:8>(v10534)
  t805 = extract<63:56>(v10492)
  t806 = extract<55:48>(v10492)
  t807 = extract<47:40>(v10492)
  t808 = extract<39:32>(v10492)
  t809 = extract<31:24>(v10492)
  t810 = extract<23:16>(v10492)
  t811 = extract<15:8>(v10492)
  t812 = extract<63:56>(v10526)
  t813 = extract<55:48>(v10526)
  t814 = extract<47:40>(v10526)
  t815 = extract<39:32>(v10526)
  t816 = extract<31:24>(v10526)
  t817 = extract<23:16>(v10526)
  t818 = extract<15:8>(v10526)
  t819 = extract<7:0>(v10772)
  t820 = (0x2 * extract<7:0>(v10772))
  t821 = (0x3 * extract<7:0>(v10772))
  t822 = (0x4 * extract<7:0>(v10772))
  t823 = (0x5 * extract<7:0>(v10772))
  t824 = (0x6 * extract<7:0>(v10772))
  t825 = (0x7 * extract<7:0>(v10772))
  t826 = (0x8 * extract<7:0>(v10772))
  t827 = (0x9 * extract<7:0>(v10772))
  t828 = (0xa * extract<7:0>(v10772))
  t829 = (0xb * extract<7:0>(v10772))
  t830 = (0xc * extract<7:0>(v10772))
  t831 = (0xd * extract<7:0>(v10772))
  t832 = (0xe * extract<7:0>(v10772))
  t833 = (0xf * extract<7:0>(v10772))
  t834 = (0x10 * extract<7:0>(v10772))
  t835 = (0x11 * extract<7:0>(v10772))
  t836 = (0x12 * extract<7:0>(v10772))
  t837 = (0x13 * extract<7:0>(v10772))
  t838 = (0x14 * extract<7:0>(v10772))
  t839 = (0x15 * extract<7:0>(v10772))
  t840 = (0x16 * extract<7:0>(v10772))
  t841 = (0x17 * extract<7:0>(v10772))
  t842 = (0x18 * extract<7:0>(v10772))
  t843 = (0x19 * extract<7:0>(v10772))
  t844 = (0x1a * extract<7:0>(v10772))
  t845 = (0x1b * extract<7:0>(v10772))
  t846 = (0x1c * extract<7:0>(v10772))
  t847 = (0x1d * extract<7:0>(v10772))
  t848 = (0x1e * extract<7:0>(v10772))
  t849 = (0x1f * extract<7:0>(v10772))
  t850 = (0x20 * extract<7:0>(v10772))
  t851 = (0x21 * extract<7:0>(v10772))
  t852 = (0x22 * extract<7:0>(v10772))
  t853 = (0x23 * extract<7:0>(v10772))
  t854 = (0x24 * extract<7:0>(v10772))
  t855 = (0x25 * extract<7:0>(v10772))
  t856 = (0x26 * extract<7:0>(v10772))
  t857 = (0x27 * extract<7:0>(v10772))
  t858 = (0x28 * extract<7:0>(v10772))
  t859 = (0x29 * extract<7:0>(v10772))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18105b9f5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180995132: mov rbp, rsp
    rbp = v2770;

    // 0x18099513c: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x180995146: mov ecx, r15d
    rcx = t1;

    // 0x180995149: and ecx, esi
    rcx = t2;

    // 0x18099514b: mov ebx, ecx
    rbx = t2;

    // 0x180995150: lea r13d, [r15 + 0x2340]
    r13 = t3;

    // 0x180995157: and r13d, esi
    r13 = t4;

    // 0x18099515a: mov rcx, r15
    rcx = v2792;

    // 0x18099515d: shr rcx, 0x1e
    rcx = t5;

    // 0x180995165: mov eax, ecx
    rax = t6;

    // 0x180995167: and eax, esi
    rax = t7;

    // 0x180995169: mov edi, eax
    rdi = t7;

    // 0x180995171: mov eax, ecx
    rax = t8;

    // 0x180995173: adc eax, 0
    rax = t9;

    // 0x180995176: mov ecx, eax
    rcx = t9;

    // 0x180995178: and ecx, esi
    rcx = t10;

    // 0x18099517a: shl rax, 0x1e
    rax = t11;

    // 0x18099517e: or r13, rax
    r13 = t12;

    // 0x180995181: mov rax, r15
    rax = v2792;

    // 0x18099518b: shr rax, 0x3c
    rax = t13;

    // 0x180995195: adc al, 0
    rax = t14;

    // 0x180995197: movzx eax, al
    rax = t15;

    // 0x18099519a: shl rax, 0x3c
    rax = t16;

    // 0x1809951a8: and r13, rcx
    r13 = t17;

    // 0x1809951ab: or r13, rax
    r13 = t18;

    // 0x1809951ae: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1809951d6: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1809951ec: sub rcx, r13
    rcx = t19;

    // 0x1809951ef: imul rcx, rdx
    rcx = v3044;

    // 0x18099520e: sub rax, r13
    rax = t20;

    // 0x180995215: sub rax, rcx
    rax = t21;

    // 0x180995218: add rcx, r13
    rcx = t22;

    // 0x18099521f: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x18099522a: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x180995233: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x18099523f: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x18099524b: mov r11, qword ptr [r12 + 0xa0]
    r11 = v2055;

    // 0x18099525a: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x180995269: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x180995271: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180995280: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x18099529e: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x1809952ad: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1809952e9: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x1809952f1: mov r10, qword ptr [r12 + 0x80]
    r10 = v2049;

    // 0x1809952fd: mov rax, r9
    rax = v3194;

    // 0x180995314: xor rdx, r11
    rdx = t23;

    // 0x18099531e: mov rcx, rax
    rcx = v3308;

    // 0x18099532b: add r10, rcx
    r10 = t24;

    // 0x180995350: mov r10, rbx
    r10 = v3304;

    // 0x180995353: mov r11, rbx
    r11 = v3304;

    // 0x180995373: or rcx, r10
    rcx = v3416;

    // 0x180995376: mov rdi, r11
    rdi = v3425;

    // 0x180995398: or r10, rcx
    r10 = v3518;

    // 0x1809953af: mov rdx, rcx
    rdx = v3554;

    // 0x1809953bf: mov r11, qword ptr [rbp - 0x50]
    r11 = v3031;

    // 0x1809953c3: imul rdx, r11
    rdx = v3583;

    // 0x1809953d4: mov rbx, rdi
    rbx = v3599;

    // 0x1809953e4: mov r9, r14
    r9 = v3073;

    // 0x1809953f2: add rsi, rcx
    rsi = v3644;

    // 0x180995416: mov rcx, rbx
    rcx = v3707;

    // 0x180995419: imul rcx, r11
    rcx = v3715;

    // 0x180995422: lea r11d, [r15 + rdi]
    r11 = t25;

    // 0x18099542b: and r11d, esi
    r11 = t26;

    // 0x180995434: setb r14b
    r14 = t27;

    // 0x180995438: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2829;

    // 0x18099543c: add edi, r14d
    rdi = t28;

    // 0x18099543f: mov r15, rdi
    r15 = v3756;

    // 0x180995442: shl r15, 0x1e
    r15 = t29;

    // 0x180995446: or r11, r15
    r11 = t30;

    // 0x18099544f: sete dil
    rdi = t31;

    // 0x180995453: and r14b, dil
    r14 = t32;

    // 0x180995456: add r14b, byte ptr [rbp - 0x28]
    r14 = t33;

    // 0x18099545a: movzx edi, r14b
    rdi = t34;

    // 0x18099545e: shl rdi, 0x3c
    rdi = t35;

    // 0x18099546c: and r11, r14
    r11 = t36;

    // 0x18099546f: or r11, rdi
    r11 = t37;

    // 0x180995475: add rax, r11
    rax = t38;

    // 0x180995478: sub rax, r10
    rax = t39;

    // 0x18099547b: add rax, rdx
    rax = t40;

    // 0x1809954aa: mov rsi, rdi
    rsi = v3909;

    // 0x1809954be: sub rbx, rax
    rbx = v3924;

    // 0x1809954c1: add r10, rax
    r10 = v3940;

    // 0x1809954ce: mov r9, qword ptr [rbp - 0x130]
    r9 = v3304;

    // 0x1809954d5: mov r15, r9
    r15 = v3966;

    // 0x1809954d8: xor r15, rdi
    r15 = v3964;

    // 0x1809954df: mov rdx, r15
    rdx = v3977;

    // 0x1809954ed: mov r14, r15
    r14 = v3977;

    // 0x1809954fe: add r10, rbx
    r10 = v3956;

    // 0x180995512: mov rbx, r9
    rbx = v3966;

    // 0x180995515: xor rbx, rdi
    rbx = v4050;

    // 0x18099551c: mov rdx, rbx
    rdx = v4061;

    // 0x180995523: mov r15, rbx
    r15 = v4061;

    // 0x180995551: mov r15, r9
    r15 = v3966;

    // 0x180995554: xor r15, rdi
    r15 = v4121;

    // 0x18099555b: mov rdx, r15
    rdx = v4132;

    // 0x180995569: mov r12, r15
    r12 = v4132;

    // 0x18099559a: mov r15, r9
    r15 = v3966;

    // 0x18099559d: xor r15, rbx
    r15 = v4210;

    // 0x1809955a4: mov rdx, r15
    rdx = v4221;

    // 0x1809955ab: mov r12, r15
    r12 = v4221;

    // 0x1809955d6: mov r15, r14
    r15 = v4281;

    // 0x1809955d9: sub r15, r13
    r15 = t41;

    // 0x1809955e3: mov rdi, r9
    rdi = v3966;

    // 0x1809955e6: mov rdx, r9
    rdx = v3966;

    // 0x18099560b: mov rbx, rdi
    rbx = v4302;

    // 0x180995637: mov rcx, rdi
    rcx = v4302;

    // 0x180995662: mov r9, rax
    r9 = v4495;

    // 0x180995665: sub r11, r13
    r11 = t42;

    // 0x180995668: lea r8, [r15 + r13]
    r8 = v2978;

    // 0x18099566c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3077;

    // 0x180995670: sub rcx, r15
    rcx = v4513;

    // 0x180995673: sub r11, r15
    r11 = v4503;

    // 0x180995676: mov rax, rcx
    rax = v4515;

    // 0x180995679: imul rax, qword ptr [rbp - 0x50]
    rax = v4531;

    // 0x18099567e: add r8, rax
    r8 = t43;

    // 0x180995681: sub r11, rax
    r11 = t44;

    // 0x180995684: sub rcx, rax
    rcx = t45;

    // 0x180995687: mov r15, qword ptr [rbp - 0xf8]
    r15 = v3073;

    // 0x180995692: add r8, r11
    r8 = v4537;

    // 0x18099569c: sub rcx, r11
    rcx = v4553;

    // 0x18099569f: mov rax, qword ptr [rbp - 0x80]
    rax = v3909;

    // 0x1809956b8: mov r11, rax
    r11 = v4615;

    // 0x1809956c4: or r11, rbx
    r11 = v4630;

    // 0x1809956d5: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3669;

    // 0x180995705: or r11, rax
    r11 = v4711;

    // 0x18099571d: mov rcx, r10
    rcx = v4698;

    // 0x180995737: or rbx, rcx
    rbx = v4738;

    // 0x18099573c: mov rcx, r10
    rcx = v4698;

    // 0x180995752: or rbx, rax
    rbx = v4849;

    // 0x18099575f: mov r10, qword ptr [rbp - 0x48]
    r10 = v2985;

    // 0x180995766: mov rdi, r14
    rdi = v4281;

    // 0x180995769: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3194;

    // 0x180995784: mov r12, rdi
    r12 = v4878;

    // 0x180995787: mov r13, r9
    r13 = v4501;

    // 0x18099578e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3599;

    // 0x180995795: sub rax, rcx
    rax = v4908;

    // 0x18099579b: mov r9, rdx
    r9 = v4876;

    // 0x18099579e: add r8, rcx
    r8 = v4924;

    // 0x1809957a1: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3031;

    // 0x1809957a5: imul rax, rsi
    rax = v4916;

    // 0x1809957b7: mov rax, rbx
    rax = v4856;

    // 0x1809957c1: add rax, r11
    rax = v4718;

    // 0x1809957d5: mov r8, r10
    r8 = v4865;

    // 0x180995825: mov rdx, rdi
    rdx = v4906;

    // 0x18099582b: sub rax, rcx
    rax = v5107;

    // 0x180995831: add r10, rcx
    r10 = v5123;

    // 0x180995834: imul rax, rsi
    rax = v5115;

    // 0x18099584c: mov rax, qword ptr [rbp - 0x78]
    rax = v3318;

    // 0x180995864: sub rdx, r12
    rdx = v5197;

    // 0x180995867: imul rdx, rsi
    rdx = v5205;

    // 0x18099587c: mov rdi, r9
    rdi = v4932;

    // 0x180995889: add r12, rcx
    r12 = v5240;

    // 0x180995893: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2792;

    // 0x18099589a: lea eax, [r10 + 0x1a28]
    rax = t46;

    // 0x1809958a7: and eax, r9d
    rax = t47;

    // 0x1809958ad: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2829;

    // 0x1809958b1: adc edx, 0
    rdx = t48;

    // 0x1809958b4: mov ecx, edx
    rcx = t48;

    // 0x1809958b6: shl rdx, 0x1e
    rdx = t49;

    // 0x1809958ba: or rax, rdx
    rax = t50;

    // 0x1809958bd: and ecx, r9d
    rcx = t51;

    // 0x1809958c3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2924;

    // 0x1809958c7: adc cl, 0
    rcx = t52;

    // 0x1809958ca: movzx ecx, cl
    rcx = t53;

    // 0x1809958cd: shl rcx, 0x3c
    rcx = t54;

    // 0x1809958db: and rax, rdx
    rax = t55;

    // 0x1809958de: or rax, rcx
    rax = t56;

    // 0x1809958e1: sub r14, rax
    r14 = t57;

    // 0x1809958e8: add r14, rax
    r14 = v5374;

    // 0x1809958f8: mov rcx, rdi
    rcx = v5238;

    // 0x1809958fb: sub rcx, r14
    rcx = t58;

    // 0x1809958fe: add rcx, rax
    rcx = t59;

    // 0x180995908: mov rax, rdi
    rax = v5428;

    // 0x18099590b: sub rax, r14
    rax = t60;

    // 0x18099590e: imul rax, rsi
    rax = v5432;

    // 0x180995912: sub rcx, rax
    rcx = t61;

    // 0x180995915: mov r11, rax
    r11 = v5440;

    // 0x180995922: add rax, rcx
    rax = t62;

    // 0x180995932: mov r9, r8
    r9 = v5013;

    // 0x180995935: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3142;

    // 0x18099593c: sub rdx, r14
    rdx = t63;

    // 0x18099593f: add rdx, rcx
    rdx = t64;

    // 0x180995946: sub rdx, r11
    rdx = t65;

    // 0x180995949: sub rdx, rax
    rdx = v5497;

    // 0x180995956: add r8, rdx
    r8 = t66;

    // 0x180995959: add r11, r14
    r11 = t67;

    // 0x18099595c: add r11, rax
    r11 = v5523;

    // 0x18099596c: mov rcx, rdi
    rcx = v5428;

    // 0x180995990: mov r8, qword ptr [rbp - 0x40]
    r8 = v4675;

    // 0x1809959bb: mov r15, r10
    r15 = v5278;

    // 0x1809959be: xor r15, rbx
    r15 = t68;

    // 0x1809959c1: imul r15, rbx
    r15 = t69;

    // 0x1809959c5: mov rdx, r15
    rdx = v5657;

    // 0x1809959c8: shr rdx, 0x3c
    rdx = t70;

    // 0x1809959d3: mov r11, r15
    r11 = v5657;

    // 0x1809959d8: shr r11, cl
    r11 = t71;

    // 0x1809959db: mov ecx, edx
    rcx = t72;

    // 0x1809959dd: shr r11, cl
    r11 = t73;

    // 0x1809959f4: mov r12, r10
    r12 = v5278;

    // 0x1809959f7: xor r12, r14
    r12 = t74;

    // 0x1809959fa: imul r12, r14
    r12 = t75;

    // 0x1809959fe: mov rdx, r12
    rdx = v5733;

    // 0x180995a01: shr rdx, 0x3c
    rdx = t76;

    // 0x180995a05: mov rdi, r12
    rdi = v5733;

    // 0x180995a0a: shr rdi, cl
    rdi = t77;

    // 0x180995a0d: mov ecx, edx
    rcx = t78;

    // 0x180995a0f: shr rdi, cl
    rdi = t79;

    // 0x180995a12: xor r11, r15
    r11 = t80;

    // 0x180995a15: imul r11, rbx
    r11 = t81;

    // 0x180995a19: xor rdi, r12
    rdi = t82;

    // 0x180995a1c: imul rdi, r14
    rdi = t83;

    // 0x180995a20: xor r11, rdi
    r11 = t84;

    // 0x180995a2d: mov r14, r10
    r14 = v5278;

    // 0x180995a30: xor r14, rbx
    r14 = t85;

    // 0x180995a33: imul r14, rbx
    r14 = t86;

    // 0x180995a37: mov rdx, r14
    rdx = v5807;

    // 0x180995a3a: shr rdx, 0x3c
    rdx = t87;

    // 0x180995a3e: mov r15, r14
    r15 = v5807;

    // 0x180995a43: shr r15, cl
    r15 = t88;

    // 0x180995a46: mov ecx, edx
    rcx = t89;

    // 0x180995a48: shr r15, cl
    r15 = t90;

    // 0x180995a55: xor rcx, r11
    rcx = t91;

    // 0x180995a58: xor r15, r14
    r15 = t92;

    // 0x180995a5b: imul r15, rbx
    r15 = t93;

    // 0x180995a5f: xor r15, rdi
    r15 = t94;

    // 0x180995a6c: xor rdx, r15
    rdx = t95;

    // 0x180995a80: mov r11, r13
    r11 = v4900;

    // 0x180995a8a: mov rsi, r9
    rsi = v5473;

    // 0x180995a8d: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3031;

    // 0x180995ab9: add r8, r9
    r8 = v5936;

    // 0x180995abc: imul r8, r15
    r8 = v5938;

    // 0x180995ac4: or rdx, rcx
    rdx = t96;

    // 0x180995ac7: sete r12b
    r12 = t97;

    // 0x180995ad5: mov r8, r10
    r8 = v5278;

    // 0x180995ad8: mov r15, r10
    r15 = v5278;

    // 0x180995adb: xor r15, r14
    r15 = t98;

    // 0x180995ade: imul r15, r14
    r15 = t99;

    // 0x180995ae2: mov rdx, r15
    rdx = v5983;

    // 0x180995ae5: shr rdx, 0x3c
    rdx = t100;

    // 0x180995ae9: mov r13, r15
    r13 = v5983;

    // 0x180995aee: shr r13, cl
    r13 = t101;

    // 0x180995af1: mov ecx, edx
    rcx = t102;

    // 0x180995af3: shr r13, cl
    r13 = t103;

    // 0x180995af6: xor r13, r15
    r13 = t104;

    // 0x180995af9: imul r13, r14
    r13 = t105;

    // 0x180995afd: and r12b, bl
    r12 = t106;

    // 0x180995b00: xor r13, rdi
    r13 = t107;

    // 0x180995b12: sete dl
    rdx = t108;

    // 0x180995b15: mov r10, rdx
    r10 = v6059;

    // 0x180995b22: mov rcx, r8
    rcx = v5972;

    // 0x180995b25: xor rcx, r14
    rcx = t109;

    // 0x180995b28: imul rcx, r14
    rcx = t110;

    // 0x180995b2c: mov rdx, rcx
    rdx = v6074;

    // 0x180995b2f: shr rdx, 0x3c
    rdx = t111;

    // 0x180995b33: mov r8, rcx
    r8 = v6074;

    // 0x180995b36: mov rbx, rcx
    rbx = v6074;

    // 0x180995b3b: shr r8, cl
    r8 = t112;

    // 0x180995b3e: mov ecx, edx
    rcx = t113;

    // 0x180995b40: shr r8, cl
    r8 = t114;

    // 0x180995b43: xor r8, rbx
    r8 = t115;

    // 0x180995b46: imul r8, r14
    r8 = t116;

    // 0x180995b4a: xor r8, rdi
    r8 = t117;

    // 0x180995b4d: mov rbx, r8
    rbx = v6121;

    // 0x180995b61: mov r8, qword ptr [rbp - 0x120]
    r8 = v3248;

    // 0x180995b68: mov r14, r8
    r14 = v6143;

    // 0x180995b6b: xor r14, rdi
    r14 = v6141;

    // 0x180995b72: mov rax, r14
    rax = v6154;

    // 0x180995b81: mov r13, r14
    r13 = v6154;

    // 0x180995b8e: movzx eax, r12b
    rax = t118;

    // 0x180995b92: and r10d, eax
    r10 = t119;

    // 0x180995baa: mov r14, r8
    r14 = v6143;

    // 0x180995bad: mov r12, r8
    r12 = v6143;

    // 0x180995bb0: xor r14, rdi
    r14 = v6238;

    // 0x180995bb7: mov rax, r14
    rax = v6251;

    // 0x180995bbe: mov r15, r14
    r15 = v6251;

    // 0x180995be0: add rcx, rbx
    rcx = t120;

    // 0x180995be3: add rcx, r9
    rcx = t121;

    // 0x180995be6: imul rcx, r10
    rcx = t122;

    // 0x180995bf3: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3073;

    // 0x180995bfd: sub r9, rcx
    r9 = t123;

    // 0x180995c0a: add rcx, r9
    rcx = t124;

    // 0x180995c18: mov r10, rcx
    r10 = v6378;

    // 0x180995c2b: sete bl
    rbx = t125;

    // 0x180995c3b: mov rax, r12
    rax = v6242;

    // 0x180995c3e: xor rax, r14
    rax = v6407;

    // 0x180995c45: mov rdi, rax
    rdi = v6418;

    // 0x180995c4c: mov r15, rax
    r15 = v6418;

    // 0x180995c59: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4567;

    // 0x180995c60: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4596;

    // 0x180995c64: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4992;

    // 0x180995c8b: mov r15, rcx
    r15 = v6503;

    // 0x180995c9f: mov rdi, r12
    rdi = v6242;

    // 0x180995ca2: xor rdi, rax
    rdi = v6518;

    // 0x180995ca9: mov rsi, rdi
    rsi = v6529;

    // 0x180995cb0: mov r14, rdi
    r14 = v6529;

    // 0x180995cc4: mov eax, ebx
    rax = t126;

    // 0x180995cc6: and al, r15b
    rax = t127;

    // 0x180995cc9: and al, r8b
    rax = t127;

    // 0x180995d07: mov r14, r12
    r14 = v6242;

    // 0x180995d0a: xor r14, rdi
    r14 = v6631;

    // 0x180995d11: mov rsi, r14
    rsi = v6642;

    // 0x180995d18: mov r8, r14
    r8 = v6642;

    // 0x180995d2f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4948;

    // 0x180995d48: lea rcx, [r9 + r8]
    rcx = t128;

    // 0x180995d4c: mov rdx, r10
    rdx = v6382;

    // 0x180995d56: sub rcx, r10
    rcx = v6727;

    // 0x180995d63: add r10, rcx
    r10 = t129;

    // 0x180995d7e: mov rdi, r9
    rdi = v6347;

    // 0x180995d81: sub rdi, rax
    rdi = v6797;

    // 0x180995d8e: mov r15, r12
    r15 = v6242;

    // 0x180995d91: xor r15, r14
    r15 = v6807;

    // 0x180995d98: mov rsi, r15
    rsi = v6818;

    // 0x180995d9f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2985;

    // 0x180995dab: mov r13, r15
    r13 = v6818;

    // 0x180995dc2: add r8, rdi
    r8 = t130;

    // 0x180995dd6: mov r14, r12
    r14 = v6242;

    // 0x180995dd9: xor r14, rdi
    r14 = v6891;

    // 0x180995de0: mov rsi, r14
    rsi = v6902;

    // 0x180995de7: mov r15, r14
    r15 = v6902;

    // 0x180995e15: mov rsi, r12
    rsi = v6242;

    // 0x180995e18: xor rsi, rdi
    rsi = v6962;

    // 0x180995e1f: mov rax, rsi
    rax = v6973;

    // 0x180995e26: mov r15, rsi
    r15 = v6973;

    // 0x180995e54: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3909;

    // 0x180995e76: mov rdi, r12
    rdi = v6242;

    // 0x180995e79: xor rdi, rax
    rdi = v7083;

    // 0x180995e80: mov rsi, rdi
    rsi = v7094;

    // 0x180995e87: mov r15, rdi
    r15 = v7094;

    // 0x180995e9e: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5143;

    // 0x180995ea9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5213;

    // 0x180995ead: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5259;

    // 0x180995ed2: mov rax, qword ptr [rbp - 0x98]
    rax = v5531;

    // 0x180995ed9: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5586;

    // 0x180995ef6: mov rdx, rcx
    rdx = v7231;

    // 0x180995f03: xor r12, rax
    r12 = v7240;

    // 0x180995f0a: mov rsi, r12
    rsi = v7249;

    // 0x180995f11: mov r14, r12
    r14 = v7249;

    // 0x180995f28: add r14, r9
    r14 = t131;

    // 0x180995f2b: sub r14, qword ptr [rbp - 0x170]
    r14 = v7300;

    // 0x180995f32: sub r14, r10
    r14 = v7308;

    // 0x180995f35: sub r14, r8
    r14 = v7316;

    // 0x180995f42: add rax, r14
    rax = t132;

    // 0x180995f45: add r11, qword ptr [rbp - 0x160]
    r11 = v3116;

    // 0x180995f50: add r11, qword ptr [rbp - 0x180]
    r11 = t133;

    // 0x180995f57: add r11, qword ptr [rbp - 0x178]
    r11 = v7358;

    // 0x180995f5e: add r11, r8
    r11 = v7366;

    // 0x180995f6b: add rcx, r11
    rcx = t134;

    // 0x180995f6e: mov r11, rdx
    r11 = v7238;

    // 0x180995f7c: add rcx, rax
    rcx = v7384;

    // 0x180995f8d: mov r12, qword ptr [rbp - 0x48]
    r12 = v2985;

    // 0x180995f9e: mov r8, qword ptr [rbp - 0x68]
    r8 = v3129;

    // 0x180995fa2: imul rcx, r8
    rcx = t135;

    // 0x180995fb0: mov rsi, rdx
    rsi = v7447;

    // 0x180995fb6: add rcx, rsi
    rcx = t136;

    // 0x180995fb9: mov r14, qword ptr [rbp - 0x118]
    r14 = v4900;

    // 0x180995fc4: add rax, rcx
    rax = v7432;

    // 0x180995fc7: sub r8, rax
    r8 = t137;

    // 0x180995fca: add r8, rdx
    r8 = t138;

    // 0x180995fe7: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3168;

    // 0x180995fee: xor rdx, r9
    rdx = t139;

    // 0x180995ff1: add rdx, rsi
    rdx = t140;

    // 0x180995ff4: mov r13, qword ptr [rbp - 0x58]
    r13 = v6209;

    // 0x180995ff8: mov rsi, r13
    rsi = v7533;

    // 0x180995ffb: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5902;

    // 0x180995fff: or rsi, rdi
    rsi = t141;

    // 0x180996009: imul rsi, r8
    rsi = t142;

    // 0x18099600d: sub rdx, rsi
    rdx = t143;

    // 0x180996010: sub rdx, rcx
    rdx = v7561;

    // 0x180996013: sub r8, rsi
    r8 = t144;

    // 0x180996016: add rsi, rax
    rsi = t145;

    // 0x180996019: mov rax, qword ptr [rbp - 0x20]
    rax = v6762;

    // 0x18099601d: or rax, qword ptr [rbp - 0x28]
    rax = v6365;

    // 0x180996025: mov r10, rax
    r10 = v7595;

    // 0x180996028: sub r8, rdx
    r8 = v7577;

    // 0x18099602b: add rsi, rdx
    rsi = v7585;

    // 0x180996038: add rcx, rsi
    rcx = t146;

    // 0x18099603b: mov rax, r11
    rax = v7392;

    // 0x18099603e: or rax, qword ptr [rbp - 0x70]
    rax = v7057;

    // 0x180996046: mov rbx, rax
    rbx = v7636;

    // 0x180996049: add rcx, r8
    rcx = v7626;

    // 0x18099606d: xor rcx, r9
    rcx = t147;

    // 0x180996070: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4698;

    // 0x180996074: sub rsi, rcx
    rsi = t148;

    // 0x180996077: mov r9, r14
    r9 = v7467;

    // 0x18099607e: add rsi, rcx
    rsi = v7687;

    // 0x180996081: mov r15, qword ptr [rbp - 0x158]
    r15 = v3336;

    // 0x180996088: sub r15, rsi
    r15 = t149;

    // 0x18099608b: imul r15, rdi
    r15 = v7720;

    // 0x18099608f: mov r11, rdi
    r11 = v7537;

    // 0x180996092: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3155;

    // 0x180996099: sub rdx, rsi
    rdx = t150;

    // 0x18099609c: sub rdx, r15
    rdx = t151;

    // 0x18099609f: mov rax, qword ptr [rbp - 0x18]
    rax = v7212;

    // 0x1809960a3: sub rax, rsi
    rax = t152;

    // 0x1809960a6: sub rax, r15
    rax = t153;

    // 0x1809960a9: add r15, rsi
    r15 = t154;

    // 0x1809960ac: mov rcx, rdx
    rcx = v7744;

    // 0x1809960af: mov r8, r13
    r8 = v7533;

    // 0x1809960b2: imul rcx, r13
    rcx = t155;

    // 0x1809960b6: sub rax, rcx
    rax = t156;

    // 0x1809960b9: sub rdx, rcx
    rdx = t157;

    // 0x1809960bc: add r15, rcx
    r15 = t158;

    // 0x1809960c3: mov r14, r10
    r14 = v7606;

    // 0x1809960c6: sub rdx, rax
    rdx = v7794;

    // 0x1809960c9: add r15, rax
    r15 = v7802;

    // 0x1809960d0: add r15, rdx
    r15 = v7824;

    // 0x1809960da: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3375;

    // 0x1809960eb: add rsi, r15
    rsi = t159;

    // 0x1809960ee: mov rax, r9
    rax = v7704;

    // 0x1809960f1: mov r10, r9
    r10 = v7704;

    // 0x1809960f8: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5166;

    // 0x180996106: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3209;

    // 0x18099610d: lea rcx, [r9 + rdi]
    rcx = t160;

    // 0x180996111: sub rcx, rax
    rcx = v7887;

    // 0x180996114: imul rcx, r11
    rcx = v7889;

    // 0x180996118: mov r13, r11
    r13 = v7732;

    // 0x18099611b: lea r11, [rax + rcx]
    r11 = v7897;

    // 0x18099611f: add rax, qword ptr [rbp - 0x78]
    rax = v3318;

    // 0x180996137: sub rdx, rcx
    rdx = t161;

    // 0x18099613a: mov rcx, rsi
    rcx = v7859;

    // 0x18099613d: sub rcx, r11
    rcx = t162;

    // 0x180996140: mov rax, rcx
    rax = v7951;

    // 0x180996143: mov rsi, rcx
    rsi = v7951;

    // 0x180996146: imul rax, r8
    rax = t163;

    // 0x18099614a: mov r12, r8
    r12 = v7780;

    // 0x18099614d: sub rdx, rax
    rdx = t164;

    // 0x18099615a: add rcx, rdx
    rcx = t165;

    // 0x18099615d: sub rsi, rax
    rsi = t166;

    // 0x180996160: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5240;

    // 0x180996167: add r11, r8
    r11 = t167;

    // 0x18099616a: add r11, rax
    r11 = t168;

    // 0x180996178: sub rsi, rcx
    rsi = v7987;

    // 0x18099617b: add r11, rcx
    r11 = v8005;

    // 0x180996186: add r11, rsi
    r11 = v8036;

    // 0x180996190: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3181;

    // 0x180996197: add r15, rsi
    r15 = t169;

    // 0x18099619a: add r15, qword ptr [rbp - 0xf0]
    r15 = t170;

    // 0x1809961ab: imul rax, rsi
    rax = t171;

    // 0x1809961af: add rax, r9
    rax = t172;

    // 0x1809961bc: imul rcx, rsi
    rcx = t173;

    // 0x1809961c0: add rcx, r9
    rcx = t174;

    // 0x1809961c3: mov rsi, r10
    rsi = v7869;

    // 0x1809961c6: or rsi, r13
    rsi = v7901;

    // 0x1809961c9: imul rsi, r15
    rsi = v8088;

    // 0x1809961cd: sub rax, rsi
    rax = t175;

    // 0x1809961d0: sub r15, rsi
    r15 = t176;

    // 0x1809961d3: sub rcx, rsi
    rcx = t177;

    // 0x1809961d6: add rsi, r8
    rsi = t178;

    // 0x1809961d9: imul rax, r12
    rax = t179;

    // 0x1809961dd: sub r15, rax
    r15 = t180;

    // 0x1809961e0: sub rcx, rax
    rcx = t181;

    // 0x1809961e3: add rsi, rax
    rsi = t182;

    // 0x1809961ea: sub rcx, r15
    rcx = v8181;

    // 0x1809961ed: add rsi, r15
    rsi = v8189;

    // 0x1809961f4: add rsi, rcx
    rsi = v8209;

    // 0x1809961f7: mov r9, qword ptr [rbp - 0x18]
    r9 = v7212;

    // 0x1809961fb: lea eax, [r9 + rdi]
    rax = t183;

    // 0x1809961ff: mov ecx, eax
    rcx = t183;

    // 0x180996201: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3018;

    // 0x180996208: lea r15d, [rax + rdx]
    r15 = t184;

    // 0x18099620c: and eax, edx
    rax = t185;

    // 0x18099620e: mov r8, rdx
    r8 = v8236;

    // 0x18099621e: lea eax, [rdx + rax*2]
    rax = t186;

    // 0x180996221: mov r10d, r15d
    r10 = t184;

    // 0x180996224: sub r15d, eax
    r15 = t187;

    // 0x180996231: mov rax, qword ptr [rbp - 0x150]
    rax = v3235;

    // 0x180996238: and rax, rdx
    rax = t188;

    // 0x180996242: mov rdx, r8
    rdx = v8249;

    // 0x180996245: mov ebx, edx
    rbx = t189;

    // 0x18099624c: and ebx, eax
    rbx = t190;

    // 0x18099624e: mov r8d, edi
    r8 = t191;

    // 0x180996251: and r8d, eax
    r8 = t192;

    // 0x180996254: and ecx, eax
    rcx = t193;

    // 0x180996256: and r10d, eax
    r10 = t194;

    // 0x180996259: and r15d, eax
    r15 = t195;

    // 0x180996266: mov rax, rdx
    rax = v8303;

    // 0x180996269: mov r14, rdx
    r14 = v8303;

    // 0x18099626c: shr rax, 0x1e
    rax = t196;

    // 0x180996270: mov edx, eax
    rdx = t197;

    // 0x180996272: and edx, r11d
    rdx = t198;

    // 0x180996278: mov rdx, rdi
    rdx = v7885;

    // 0x18099627b: shr rdx, 0x1e
    rdx = t199;

    // 0x18099627f: mov edi, edx
    rdi = t200;

    // 0x180996281: and edi, r11d
    rdi = t201;

    // 0x18099628f: seta dil
    rdi = t202;

    // 0x180996299: seta r13b
    r13 = t203;

    // 0x18099629d: add r9d, edi
    r9 = t204;

    // 0x1809962a0: add edx, r9d
    rdx = t205;

    // 0x1809962a3: mov r8, r14
    r8 = v8364;

    // 0x1809962a6: mov r12, r14
    r12 = v8364;

    // 0x1809962a9: shr r8, 0x1d
    r8 = t206;

    // 0x1809962ad: shr ecx, 0x1d
    rcx = t207;

    // 0x1809962b0: lea ebx, [rcx + rdx*2]
    rbx = t208;

    // 0x1809962b3: and ebx, r8d
    rbx = t209;

    // 0x1809962b6: lea r8d, [rdx + r13]
    r8 = t210;

    // 0x1809962be: mov ecx, edx
    rcx = t205;

    // 0x1809962c0: and ecx, r11d
    rcx = t211;

    // 0x1809962c3: add eax, r8d
    rax = t212;

    // 0x1809962c6: mov r14d, eax
    r14 = t212;

    // 0x1809962c9: and r14d, r11d
    r14 = t213;

    // 0x1809962d1: seta dl
    rdx = t214;

    // 0x1809962d4: add ebx, edx
    rbx = t215;

    // 0x1809962d6: sub eax, ebx
    rax = t216;

    // 0x1809962d8: and r11d, eax
    r11 = t217;

    // 0x1809962db: shl rax, 0x1e
    rax = t218;

    // 0x1809962df: or r15, rax
    r15 = t219;

    // 0x1809962e2: shr r12, 0x3c
    r12 = t220;

    // 0x1809962ed: mov r8, qword ptr [rbp - 0x18]
    r8 = v7212;

    // 0x1809962f5: mov rax, qword ptr [rbp - 0x100]
    rax = v3209;

    // 0x1809962fc: shr rax, 0x3c
    rax = t221;

    // 0x180996306: seta r10b
    r10 = t222;

    // 0x180996311: sete r9b
    r9 = t223;

    // 0x180996315: and dil, r9b
    rdi = t224;

    // 0x180996318: or dil, r10b
    rdi = t225;

    // 0x180996323: mov r10, qword ptr [rbp - 0x138]
    r10 = v3534;

    // 0x18099632a: mov r9, qword ptr [rbp - 0x188]
    r9 = v5571;

    // 0x180996343: sete r10b
    r10 = t226;

    // 0x180996347: add al, r8b
    rax = t227;

    // 0x18099634a: add al, dil
    rax = t228;

    // 0x18099634d: shr ecx, 0x1d
    rcx = t229;

    // 0x180996350: lea edi, [rax + rax]
    rdi = t230;

    // 0x180996353: or cl, dil
    rcx = t231;

    // 0x180996356: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3018;

    // 0x18099635d: shr rdi, 0x3b
    rdi = t232;

    // 0x180996361: and cl, dil
    rcx = t233;

    // 0x180996364: and r13b, r10b
    r13 = t234;

    // 0x180996367: or r13b, byte ptr [rbp - 0x38]
    r13 = t235;

    // 0x18099636e: mov r12, qword ptr [rbp - 0x198]
    r12 = v2673;

    // 0x180996375: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7409;

    // 0x18099637d: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7649;

    // 0x180996389: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v7836;

    // 0x180996395: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v8059;

    // 0x1809963a4: seta dil
    rdi = t236;

    // 0x1809963b6: sete bl
    rbx = t237;

    // 0x1809963b9: and dl, bl
    rdx = t238;

    // 0x1809963bb: or dl, dil
    rdx = t239;

    // 0x1809963be: add dl, cl
    rdx = t240;

    // 0x1809963c0: add al, byte ptr [rbp - 0xb8]
    rax = t241;

    // 0x1809963c6: add al, r13b
    rax = t242;

    // 0x1809963c9: sub al, dl
    rax = t243;

    // 0x1809963cb: movzx eax, al
    rax = t244;

    // 0x1809963ce: shl rax, 0x3c
    rax = t245;

    // 0x1809963dc: and rcx, r15
    rcx = t246;

    // 0x1809963df: or rcx, rax
    rcx = t247;

    // 0x1809963ec: and rax, rcx
    rax = t248;

    // 0x1809963ef: imul rax, qword ptr [rbp - 0xd8]
    rax = t249;

    // 0x1809963f7: mov rsi, rax
    rsi = v8929;

    // 0x1809963fa: shr rcx, 0x24
    rcx = t250;

    // 0x1809963fe: mov rax, rcx
    rax = v8935;

    // 0x180996401: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3235;

    // 0x180996408: mov ecx, edx
    rcx = t251;

    // 0x18099640a: imul ecx, eax
    rcx = t252;

    // 0x18099640d: mov rax, rdx
    rax = v8944;

    // 0x180996410: mov rdi, rdx
    rdi = v8944;

    // 0x180996413: shr rax, 0x24
    rax = t253;

    // 0x180996417: imul eax, r15d
    rax = t254;

    // 0x18099641b: add eax, ecx
    rax = t255;

    // 0x18099641d: shl rax, 0x24
    rax = t256;

    // 0x180996421: add rax, rsi
    rax = t257;

    // 0x180996433: sub rcx, rax
    rcx = t258;

    // 0x180996436: mov rbx, qword ptr [rbp - 0x118]
    rbx = v4900;

    // 0x180996441: add rcx, rax
    rcx = v8986;

    // 0x180996444: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v3196;

    // 0x18099644b: sub rdx, rcx
    rdx = t259;

    // 0x18099644e: mov r8, qword ptr [rbp - 0xa0]
    r8 = v7539;

    // 0x180996455: imul r8, rdx
    r8 = t260;

    // 0x180996459: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3181;

    // 0x180996460: sub rsi, rcx
    rsi = t261;

    // 0x180996463: add rcx, r8
    rcx = t262;

    // 0x180996466: sub rsi, r8
    rsi = t263;

    // 0x180996469: sub rdx, r8
    rdx = t264;

    // 0x18099646c: mov r10, qword ptr [rbp - 0x90]
    r10 = v7814;

    // 0x180996477: add rcx, rsi
    rcx = v9048;

    // 0x18099647a: sub rdx, rsi
    rdx = v9064;

    // 0x180996482: add rdx, rcx
    rdx = v9078;

    // 0x18099648d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2985;

    // 0x180996497: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3209;

    // 0x18099649e: add ecx, esi
    rcx = t265;

    // 0x1809964a0: add ecx, 0x66aee0f5
    rcx = t266;

    // 0x1809964b0: imul rdx, rcx
    rdx = t267;

    // 0x1809964b4: mov r8, qword ptr [rbp - 0x28]
    r8 = v6365;

    // 0x1809964b8: mov r13, qword ptr [rbp - 0x60]
    r13 = v5902;

    // 0x1809964bc: or r8, r13
    r8 = v9154;

    // 0x1809964bf: mov r9, qword ptr [rbp - 0x58]
    r9 = v6209;

    // 0x1809964c3: or r8, r9
    r8 = t268;

    // 0x1809964c6: mov rcx, r8
    rcx = v9165;

    // 0x1809964c9: or rcx, qword ptr [rbp - 0x20]
    rcx = v9172;

    // 0x1809964cd: or rcx, rbx
    rcx = v9174;

    // 0x1809964d0: sub rsi, rax
    rsi = t269;

    // 0x1809964d3: imul rcx, rsi
    rcx = t270;

    // 0x1809964d7: sub rdx, rax
    rdx = t271;

    // 0x1809964da: add rax, rcx
    rax = t272;

    // 0x1809964dd: sub rdx, rcx
    rdx = t273;

    // 0x1809964e0: sub rsi, rcx
    rsi = t274;

    // 0x1809964e3: mov r14, qword ptr [rbp - 0x70]
    r14 = v7057;

    // 0x1809964eb: add rax, rdx
    rax = v9208;

    // 0x1809964ee: sub rsi, rdx
    rsi = v9224;

    // 0x1809964f1: mov r15, qword ptr [rbp - 0xa8]
    r15 = v7238;

    // 0x1809964fc: add rsi, rax
    rsi = v9238;

    // 0x180996510: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v3222;

    // 0x180996517: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7212;

    // 0x180996524: or rax, r15
    rax = v9302;

    // 0x180996527: imul rax, rcx
    rax = v9292;

    // 0x180996536: mov rax, qword ptr [rbp - 0x88]
    rax = v3194;

    // 0x18099653d: sub rax, rdi
    rax = t275;

    // 0x180996540: add rax, qword ptr [rbp - 0x78]
    rax = t276;

    // 0x180996544: mov rcx, rax
    rcx = v9349;

    // 0x180996551: add rax, rcx
    rax = t277;

    // 0x180996562: imul rcx, rdi
    rcx = t278;

    // 0x180996566: sub rcx, rax
    rcx = v9375;

    // 0x18099656d: add rcx, rax
    rcx = v9369;

    // 0x180996570: add rdi, rcx
    rdi = v8956;

    // 0x18099657a: add rcx, rdi
    rcx = v9399;

    // 0x18099658f: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3304;

    // 0x18099659a: mov rcx, qword ptr [rbp - 0x190]
    rcx = v4718;

    // 0x1809965a8: add rax, rcx
    rax = v9446;

    // 0x1809965ae: imul rdi, r13
    rdi = v9468;

    // 0x1809965bc: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3248;

    // 0x1809965ea: mov r11, r9
    r11 = v9163;

    // 0x1809965f1: sub rdx, rcx
    rdx = v9518;

    // 0x1809965f4: sub rsi, rcx
    rsi = v9534;

    // 0x1809965f7: add rdi, rcx
    rdi = v9552;

    // 0x1809965fa: mov rax, rdx
    rax = v9556;

    // 0x180996601: sub rsi, rax
    rsi = v9564;

    // 0x180996604: sub rdx, rax
    rdx = v9556;

    // 0x180996607: mov rcx, rdi
    rcx = v9572;

    // 0x18099660a: add rcx, rax
    rcx = v9582;

    // 0x180996611: sub rdx, rsi
    rdx = v9594;

    // 0x180996614: add rcx, rsi
    rcx = v9612;

    // 0x18099661b: add rcx, rdx
    rcx = v9632;

    // 0x180996630: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3018;

    // 0x180996637: imul rax, rcx
    rax = t279;

    // 0x180996645: imul rdx, rcx
    rdx = t280;

    // 0x180996649: mov r9, qword ptr [rbp - 0x40]
    r9 = v4675;

    // 0x18099664d: sub rcx, r9
    rcx = v9657;

    // 0x180996650: mov rsi, rbx
    rsi = v9008;

    // 0x180996657: add r9, rsi
    r9 = v9681;

    // 0x18099665a: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3336;

    // 0x180996661: sub rdi, r9
    rdi = v9693;

    // 0x180996664: imul rdi, r13
    rdi = v9695;

    // 0x180996668: add rsi, rdi
    rsi = v9703;

    // 0x18099666b: sub rcx, rsi
    rcx = t281;

    // 0x18099666e: sub rax, r9
    rax = v9659;

    // 0x180996671: sub rax, rdi
    rax = t282;

    // 0x180996674: sub rdx, r9
    rdx = v9665;

    // 0x180996677: sub rdx, rdi
    rdx = t283;

    // 0x18099667a: mov rsi, rdi
    rsi = v9703;

    // 0x18099667d: add rsi, r9
    rsi = v9755;

    // 0x180996680: imul rax, r11
    rax = t284;

    // 0x180996684: sub rcx, rax
    rcx = t285;

    // 0x180996687: sub rdx, rax
    rdx = t286;

    // 0x18099668a: add rsi, rax
    rsi = t287;

    // 0x180996691: sub rdx, r10
    rdx = v9777;

    // 0x180996694: sub rcx, r10
    rcx = v9769;

    // 0x180996697: add rsi, r10
    rsi = v9785;

    // 0x18099669e: sub rcx, rdx
    rcx = v9805;

    // 0x1809966a1: add rsi, rdx
    rsi = v9813;

    // 0x1809966a8: add rsi, rcx
    rsi = v9833;

    // 0x1809966b3: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v3274;

    // 0x1809966cb: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v3261;

    // 0x1809966e5: mov rax, qword ptr [rbp - 0x50]
    rax = v3031;

    // 0x1809966e9: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3073;

    // 0x1809966f6: mov r9, qword ptr [rbp - 0x48]
    r9 = v2985;

    // 0x1809966fd: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3909;

    // 0x180996718: mov rax, qword ptr [rbp - 0xc0]
    rax = v6503;

    // 0x180996724: or eax, r11d
    rax = t119;

    // 0x180996727: or eax, edx
    rax = t288;

    // 0x180996729: or rax, rbx
    rax = v9986;

    // 0x18099672c: imul rsi, rax
    rsi = t289;

    // 0x180996730: mul rcx
    rax = t290;
    rdx = t291;

    // 0x180996733: add rdx, rsi
    rdx = t292;

    // 0x180996736: add rax, qword ptr [rbp - 0x148]
    rax = t293;

    // 0x18099673d: adc rdx, qword ptr [rbp - 0x140]
    rdx = t294;

    // 0x180996754: or r8, qword ptr [rbp - 0x68]
    r8 = v9165;

    // 0x180996780: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6762;

    // 0x180996784: or r8, rbx
    r8 = v10055;

    // 0x18099678a: or r8, rax
    r8 = t295;

    // 0x180996797: imul rax, r8
    rax = t296;

    // 0x1809967a5: add rcx, rax
    rcx = t297;

    // 0x1809967c2: add rax, qword ptr [rbp - 0xd0]
    rax = t298;

    // 0x1809967c9: imul rax, r11
    rax = t299;

    // 0x1809967cd: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6709;

    // 0x1809967d4: sub rdx, rax
    rdx = t300;

    // 0x1809967e1: add rcx, rdx
    rcx = t301;

    // 0x1809967e8: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3116;

    // 0x1809967ef: add rax, rsi
    rax = t302;

    // 0x1809967f2: add rax, rcx
    rax = v10182;

    // 0x1809967ff: sub rcx, rax
    rcx = t303;

    // 0x18099680c: add rdx, rax
    rdx = t304;

    // 0x180996813: add rdx, rcx
    rdx = v10210;

    // 0x18099683d: mov rsi, rdi
    rsi = v10080;

    // 0x180996840: add rax, rdi
    rax = v10262;

    // 0x180996843: imul rax, r13
    rax = v10266;

    // 0x180996857: imul rcx, r11
    rcx = t305;

    // 0x18099685b: sub rsi, rcx
    rsi = t306;

    // 0x180996868: add rdx, rsi
    rdx = t307;

    // 0x180996870: sub rsi, rdx
    rsi = v10300;

    // 0x180996873: mov r9, rsi
    r9 = v10322;

    // 0x180996880: add rsi, r9
    rsi = t308;

    // 0x180996887: sub r9, rsi
    r9 = v10330;

    // 0x180996894: add rdi, r9
    rdi = t309;

    // 0x18099689b: sub r9, rdi
    r9 = v10346;

    // 0x1809968a8: add r8, r9
    r8 = t310;

    // 0x1809968af: mov r9, r10
    r9 = v10076;

    // 0x1809968b2: add r9, qword ptr [rbp - 0x168]
    r9 = v3142;

    // 0x1809968bc: add r9, rcx
    r9 = t311;

    // 0x1809968bf: add r9, rdx
    r9 = v10408;

    // 0x1809968c2: add r9, rsi
    r9 = v10416;

    // 0x1809968c5: add r9, rdi
    r9 = v10424;

    // 0x1809968c8: add r9, r8
    r9 = v10432;

    // 0x1809968d5: add rax, r9
    rax = t312;

    // 0x1809968d8: add rax, qword ptr [rbp - 0x10]
    rax = t313;

    // 0x1809968e3: pop rbp
    rbp = v2057;

    // 0x1803f07c1: mov rsp, r12
    rsp = v8771;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8786;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8799;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8812;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8221;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9098;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9260;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9320;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9419;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9636;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9845;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t314;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v10127;

    // 0x180198963: mov rdi, rcx
    rdi = v10506;

    // 0x180198970: mov r8, rcx
    r8 = v10506;

    // 0x180198973: imul r8, rax
    r8 = t315;

    // 0x180198977: mov r14, r8
    r14 = v10645;

    // 0x18019897a: shr r14, 0x20
    r14 = t316;

    // 0x18019897e: mov rcx, r8
    rcx = v10645;

    // 0x180198981: shr rcx, 0x3c
    rcx = t317;

    // 0x180198985: shr r14, cl
    r14 = t318;

    // 0x180198988: mov rsi, rdx
    rsi = v10508;

    // 0x18019898b: xor r14, r8
    r14 = t319;

    // 0x18019898e: imul r14, rax
    r14 = t320;

    // 0x180198992: xor r14, rdi
    r14 = t321;

    // 0x18019899f: imul rax, r14
    rax = t322;

    // 0x1801989aa: neg rax
    rax = t323;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t324;

    // 0x1801989c6: neg rax
    rax = t325;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t326;

    // 0x1801989e2: neg rax
    rax = t327;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t328;

    // 0x180198a01: xor r8, rdi
    r8 = t329;

    // 0x180198a04: xor r8, rax
    r8 = t330;

    // 0x180198a11: imul rax, r14
    rax = t331;

    // 0x180198a1c: sub r9, rax
    r9 = t332;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t333;
    *(uint8_t*)0x7fff001fee4e = t334;
    *(uint8_t*)0x7fff001fee4d = t335;
    *(uint8_t*)0x7fff001fee4c = t336;
    *(uint8_t*)0x7fff001fee4b = t337;
    *(uint8_t*)0x7fff001fee4a = t338;
    *(uint8_t*)0x7fff001fee49 = t339;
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
    *(uint8_t*)0x7fff001fee7f = t340;
    *(uint8_t*)0x7fff001fee7e = t341;
    *(uint8_t*)0x7fff001fee7d = t342;
    *(uint8_t*)0x7fff001fee7c = t343;
    *(uint8_t*)0x7fff001fee7b = t344;
    *(uint8_t*)0x7fff001fee7a = t345;
    *(uint8_t*)0x7fff001fee79 = t346;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t347;
    *(uint8_t*)0x7fff001fee26 = t348;
    *(uint8_t*)0x7fff001fee25 = t349;
    *(uint8_t*)0x7fff001fee24 = t350;
    *(uint8_t*)0x7fff001fee23 = t351;
    *(uint8_t*)0x7fff001fee22 = t352;
    *(uint8_t*)0x7fff001fee21 = t353;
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
    *(uint8_t*)0x7fff001feebf = t354;
    *(uint8_t*)0x7fff001feebe = t355;
    *(uint8_t*)0x7fff001feebd = t356;
    *(uint8_t*)0x7fff001feebc = t357;
    *(uint8_t*)0x7fff001feebb = t358;
    *(uint8_t*)0x7fff001feeba = t359;
    *(uint8_t*)0x7fff001feeb9 = t360;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t361;
    *(uint8_t*)0x7fff001feec6 = t362;
    *(uint8_t*)0x7fff001feec5 = t363;
    *(uint8_t*)0x7fff001feec4 = t364;
    *(uint8_t*)0x7fff001feec3 = t365;
    *(uint8_t*)0x7fff001feec2 = t366;
    *(uint8_t*)0x7fff001feec1 = t367;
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
    *(uint8_t*)0x7fff001feee7 = t368;
    *(uint8_t*)0x7fff001feee6 = t369;
    *(uint8_t*)0x7fff001feee5 = t370;
    *(uint8_t*)0x7fff001feee4 = t371;
    *(uint8_t*)0x7fff001feee3 = t372;
    *(uint8_t*)0x7fff001feee2 = t373;
    *(uint8_t*)0x7fff001feee1 = t374;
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
    *(uint8_t*)0x7fff001feeff = t375;
    *(uint8_t*)0x7fff001feefe = t376;
    *(uint8_t*)0x7fff001feefd = t377;
    *(uint8_t*)0x7fff001feefc = t378;
    *(uint8_t*)0x7fff001feefb = t379;
    *(uint8_t*)0x7fff001feefa = t380;
    *(uint8_t*)0x7fff001feef9 = t381;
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
    *(uint8_t*)0x7fff001fef0f = t382;
    *(uint8_t*)0x7fff001fef0e = t383;
    *(uint8_t*)0x7fff001fef0d = t384;
    *(uint8_t*)0x7fff001fef0c = t385;
    *(uint8_t*)0x7fff001fef0b = t386;
    *(uint8_t*)0x7fff001fef0a = t387;
    *(uint8_t*)0x7fff001fef09 = t388;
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
    *(uint8_t*)0x7fff001fef37 = t389;
    *(uint8_t*)0x7fff001fef36 = t390;
    *(uint8_t*)0x7fff001fef35 = t391;
    *(uint8_t*)0x7fff001fef34 = t392;
    *(uint8_t*)0x7fff001fef33 = t393;
    *(uint8_t*)0x7fff001fef32 = t394;
    *(uint8_t*)0x7fff001fef31 = t395;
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
    *(uint8_t*)0x7fff001fef67 = t396;
    *(uint8_t*)0x7fff001fef66 = t397;
    *(uint8_t*)0x7fff001fef65 = t398;
    *(uint8_t*)0x7fff001fef64 = t399;
    *(uint8_t*)0x7fff001fef63 = t400;
    *(uint8_t*)0x7fff001fef62 = t401;
    *(uint8_t*)0x7fff001fef61 = t402;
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
    *(uint8_t*)0x7fff001fef7f = t403;
    *(uint8_t*)0x7fff001fef7e = t404;
    *(uint8_t*)0x7fff001fef7d = t405;
    *(uint8_t*)0x7fff001fef7c = t406;
    *(uint8_t*)0x7fff001fef7b = t407;
    *(uint8_t*)0x7fff001fef7a = t408;
    *(uint8_t*)0x7fff001fef79 = t409;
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
    *(uint8_t*)0x7fff001fefbf = t410;
    *(uint8_t*)0x7fff001fefbe = t411;
    *(uint8_t*)0x7fff001fefbd = t412;
    *(uint8_t*)0x7fff001fefbc = t413;
    *(uint8_t*)0x7fff001fefbb = t414;
    *(uint8_t*)0x7fff001fefba = t415;
    *(uint8_t*)0x7fff001fefb9 = t416;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b0d64: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18105ba06: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18105ba17: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180995131: push rbp
    *(uint8_t*)0x7fff001fee37 = t410;
    *(uint8_t*)0x7fff001fee36 = t411;
    *(uint8_t*)0x7fff001fee35 = t412;
    *(uint8_t*)0x7fff001fee34 = t413;
    *(uint8_t*)0x7fff001fee33 = t414;
    *(uint8_t*)0x7fff001fee32 = t415;
    *(uint8_t*)0x7fff001fee31 = t416;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180995146: mov ecx, r15d
    *(bytes<0>*)<sym> = t417;

    // 0x180995149: and ecx, esi
    *(bytes<0>*)<sym> = t418;

    // 0x18099514d: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = t419;
    *(uint8_t*)0x7fff001fedd2 = t420;
    *(uint8_t*)0x7fff001fedd1 = t421;
    *(uint32_t*)0x7fff001fedd0 = v2799;

    // 0x180995150: lea r13d, [r15 + 0x2340]
    *(bytes<0>*)<sym> = t422;

    // 0x180995157: and r13d, esi
    *(bytes<0>*)<sym> = t423;

    // 0x180995161: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t424;
    *(uint8_t*)0x7fff001fee26 = t425;
    *(uint8_t*)0x7fff001fee25 = t426;
    *(uint8_t*)0x7fff001fee24 = t427;
    *(uint8_t*)0x7fff001fee23 = t428;
    *(uint8_t*)0x7fff001fee22 = t429;
    *(uint8_t*)0x7fff001fee21 = t430;
    *(uint64_t*)0x7fff001fee20 = v2829;

    // 0x180995165: mov eax, ecx
    *(bytes<0>*)<sym> = t431;

    // 0x180995167: and eax, esi
    *(bytes<0>*)<sym> = t432;

    // 0x18099516b: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = t433;
    *(uint8_t*)0x7fff001fedda = t434;
    *(uint8_t*)0x7fff001fedd9 = t435;
    *(uint32_t*)0x7fff001fedd8 = v2850;

    // 0x18099516e: cmp r13d, ebx
    *(bytes<0>*)<sym> = t436;

    // 0x180995171: mov eax, ecx
    *(bytes<0>*)<sym> = t431;

    // 0x180995173: adc eax, 0
    *(bytes<0>*)<sym> = t437;

    // 0x180995178: and ecx, esi
    *(bytes<0>*)<sym> = t438;

    // 0x180995184: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t439;
    *(uint8_t*)0x7fff001fed66 = t440;
    *(uint8_t*)0x7fff001fed65 = t441;
    *(uint8_t*)0x7fff001fed64 = t442;
    *(uint8_t*)0x7fff001fed63 = t443;
    *(uint8_t*)0x7fff001fed62 = t444;
    *(uint8_t*)0x7fff001fed61 = t445;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x18099518f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t446;
    *(uint8_t*)0x7fff001fee0e = t447;
    *(uint8_t*)0x7fff001fee0d = t448;
    *(uint8_t*)0x7fff001fee0c = t449;
    *(uint8_t*)0x7fff001fee0b = t450;
    *(uint8_t*)0x7fff001fee0a = t451;
    *(uint8_t*)0x7fff001fee09 = t452;
    *(uint64_t*)0x7fff001fee08 = v2924;

    // 0x180995193: cmp ecx, edi
    *(bytes<0>*)<sym> = t453;

    // 0x180995197: movzx eax, al
    *(bytes<0>*)<sym> = t454;
    *(bytes<0>*)<sym> = t455;

    // 0x1809951c0: cmp r8, rax
    *(bytes<0>*)<sym> = 0x114f30ddb65b5557;

    // 0x1809951d3: cmp r8, rax
    *(bytes<0>*)<sym> = 0x114f30ddb65b5558;

    // 0x1809951de: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t456;
    *(uint8_t*)0x7fff001fed2e = t457;
    *(uint8_t*)0x7fff001fed2d = t458;
    *(uint8_t*)0x7fff001fed2c = t459;
    *(uint8_t*)0x7fff001fed2b = t460;
    *(uint8_t*)0x7fff001fed2a = t461;
    *(uint8_t*)0x7fff001fed29 = t462;
    *(uint64_t*)0x7fff001fed28 = v3018;

    // 0x1809951e8: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3031;

    // 0x180995200: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc49d9c14615d7a2c;

    // 0x180995211: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t463;
    *(uint8_t*)0x7fff001fee16 = t464;
    *(uint8_t*)0x7fff001fee15 = t465;
    *(uint8_t*)0x7fff001fee14 = t466;
    *(uint8_t*)0x7fff001fee13 = t467;
    *(uint8_t*)0x7fff001fee12 = t468;
    *(uint8_t*)0x7fff001fee11 = t469;
    *(uint64_t*)0x7fff001fee10 = v3077;

    // 0x180995223: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x2b;
    *(uint8_t*)0x7fff001fecd6 = 0x84;
    *(uint8_t*)0x7fff001fecd5 = 0x10;
    *(uint8_t*)0x7fff001fecd4 = 0xed;
    *(uint8_t*)0x7fff001fecd3 = 0x4f;
    *(uint8_t*)0x7fff001fecd2 = 0xc4;
    *(uint8_t*)0x7fff001fecd1 = 0x8f;
    *(uint64_t*)0x7fff001fecd0 = v3116;

    // 0x18099522f: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t470;
    *(uint8_t*)0x7fff001fedce = t471;
    *(uint8_t*)0x7fff001fedcd = t472;
    *(uint8_t*)0x7fff001fedcc = t473;
    *(uint8_t*)0x7fff001fedcb = t474;
    *(uint8_t*)0x7fff001fedca = t475;
    *(uint8_t*)0x7fff001fedc9 = t476;
    *(uint64_t*)0x7fff001fedc8 = v3129;

    // 0x180995238: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x7f;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xb6;
    *(uint64_t*)0x7fff001fecc8 = v3142;

    // 0x180995244: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t477;
    *(uint8_t*)0x7fff001fed56 = t478;
    *(uint8_t*)0x7fff001fed55 = t479;
    *(uint8_t*)0x7fff001fed54 = t480;
    *(uint8_t*)0x7fff001fed53 = t481;
    *(uint8_t*)0x7fff001fed52 = t482;
    *(uint8_t*)0x7fff001fed51 = t483;
    *(uint64_t*)0x7fff001fed50 = v3155;

    // 0x180995253: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t484;
    *(uint8_t*)0x7fff001fed5e = t485;
    *(uint8_t*)0x7fff001fed5d = t486;
    *(uint8_t*)0x7fff001fed5c = t487;
    *(uint8_t*)0x7fff001fed5b = t488;
    *(uint8_t*)0x7fff001fed5a = t489;
    *(uint8_t*)0x7fff001fed59 = t490;
    *(uint64_t*)0x7fff001fed58 = v3168;

    // 0x180995262: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t491;
    *(uint8_t*)0x7fff001fed0e = t492;
    *(uint8_t*)0x7fff001fed0d = t493;
    *(uint8_t*)0x7fff001fed0c = t494;
    *(uint8_t*)0x7fff001fed0b = t495;
    *(uint8_t*)0x7fff001fed0a = t496;
    *(uint8_t*)0x7fff001fed09 = t497;
    *(uint64_t*)0x7fff001fed08 = v3181;

    // 0x180995279: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t498;
    *(uint8_t*)0x7fff001fec8e = t499;
    *(uint8_t*)0x7fff001fec8d = t500;
    *(uint8_t*)0x7fff001fec8c = t501;
    *(uint8_t*)0x7fff001fec8b = t502;
    *(uint8_t*)0x7fff001fec8a = t503;
    *(uint8_t*)0x7fff001fec89 = t504;
    *(uint64_t*)0x7fff001fec88 = v3196;

    // 0x180995288: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t505;
    *(uint8_t*)0x7fff001fed36 = t506;
    *(uint8_t*)0x7fff001fed35 = t507;
    *(uint8_t*)0x7fff001fed34 = t508;
    *(uint8_t*)0x7fff001fed33 = t509;
    *(uint8_t*)0x7fff001fed32 = t510;
    *(uint8_t*)0x7fff001fed31 = t511;
    *(uint64_t*)0x7fff001fed30 = v3209;

    // 0x180995297: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x60;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x4;
    *(uint64_t*)0x7fff001fec80 = v3222;

    // 0x1809952a6: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t512;
    *(uint8_t*)0x7fff001fece6 = t513;
    *(uint8_t*)0x7fff001fece5 = t514;
    *(uint8_t*)0x7fff001fece4 = t515;
    *(uint8_t*)0x7fff001fece3 = t516;
    *(uint8_t*)0x7fff001fece2 = t517;
    *(uint8_t*)0x7fff001fece1 = t518;
    *(uint64_t*)0x7fff001fece0 = v3235;

    // 0x1809952b5: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3248;

    // 0x1809952c4: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3261;

    // 0x1809952d3: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3274;

    // 0x1809952e2: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3287;

    // 0x180995310: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v3318;

    // 0x180995317: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t519;
    *(uint8_t*)0x7fff001fecde = t520;
    *(uint8_t*)0x7fff001fecdd = t521;
    *(uint8_t*)0x7fff001fecdc = t522;
    *(uint8_t*)0x7fff001fecdb = t523;
    *(uint8_t*)0x7fff001fecda = t524;
    *(uint8_t*)0x7fff001fecd9 = t525;
    *(uint64_t*)0x7fff001fecd8 = v3336;

    // 0x180995324: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xd4;
    *(uint8_t*)0x7fff001fed46 = 0xe1;
    *(uint8_t*)0x7fff001fed45 = 0xdd;
    *(uint8_t*)0x7fff001fed44 = 0x6b;
    *(uint64_t*)0x7fff001fed40 = v3356;

    // 0x18099532e: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t526;
    *(uint8_t*)0x7fff001fed4e = t527;
    *(uint8_t*)0x7fff001fed4d = t528;
    *(uint8_t*)0x7fff001fed4c = t529;
    *(uint8_t*)0x7fff001fed4b = t530;
    *(uint8_t*)0x7fff001fed4a = t531;
    *(uint8_t*)0x7fff001fed49 = t532;
    *(uint64_t*)0x7fff001fed48 = v3375;

    // 0x180995356: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3304;

    // 0x180995366: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x28;

    // 0x18099537d: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18099539b: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3534;

    // 0x1809953b2: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v3194;

    // 0x1809953d7: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3599;

    // 0x1809953e7: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3073;

    // 0x1809953f5: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3669;

    // 0x180995422: lea r11d, [r15 + rdi]
    *(bytes<0>*)<sym> = t533;

    // 0x18099542b: and r11d, esi
    *(bytes<0>*)<sym> = t534;

    // 0x180995431: cmp r11d, edi
    *(bytes<0>*)<sym> = t535;

    // 0x18099543c: add edi, r14d
    *(bytes<0>*)<sym> = t536;

    // 0x180995449: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t537;

    // 0x18099545a: movzx edi, r14b
    *(bytes<0>*)<sym> = t538;
    *(bytes<0>*)<sym> = t539;

    // 0x18099548c: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x86c72877c890d0a9;

    // 0x18099548f: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18099549f: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x86c72877c890d0aa;

    // 0x1809954a2: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x6d;
    *(uint8_t*)0x7fff001fedee = 0x7d;
    *(uint8_t*)0x7fff001feded = 0x6a;
    *(uint8_t*)0x7fff001fedec = 0x56;
    *(uint8_t*)0x7fff001fedeb = 0x44;
    *(uint8_t*)0x7fff001fedea = 0xbe;
    *(uint8_t*)0x7fff001fede9 = 0xb1;
    *(uint64_t*)0x7fff001fede8 = v2985;

    // 0x1809954ad: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3909;

    // 0x180995562: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x1f;
    *(uint8_t*)0x7fff001fec99 = 0xee;
    *(uint64_t*)0x7fff001fec98 = v2673;

    // 0x180995606: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18099561b: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180995695: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t540;
    *(uint8_t*)0x7fff001fed6e = t541;
    *(uint8_t*)0x7fff001fed6d = t542;
    *(uint8_t*)0x7fff001fed6c = t543;
    *(uint8_t*)0x7fff001fed6b = t544;
    *(uint8_t*)0x7fff001fed6a = t545;
    *(uint8_t*)0x7fff001fed69 = t546;
    *(uint64_t*)0x7fff001fed68 = v4567;

    // 0x1809956a7: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4596;

    // 0x1809956b5: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x1;

    // 0x1809956c9: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809956dc: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4675;

    // 0x180995720: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4698;

    // 0x18099572c: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x180995743: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809957ac: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0xc9;
    *(uint8_t*)0x7fff001fee06 = 0xf4;
    *(uint8_t*)0x7fff001fee05 = 0xe8;
    *(uint8_t*)0x7fff001fee04 = 0xd4;
    *(uint64_t*)0x7fff001fee00 = v4948;

    // 0x1809957b0: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4718;

    // 0x1809957c4: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v4992;

    // 0x1809957db: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x41;
    *(uint8_t*)0x7fff001fec96 = 0xef;
    *(uint8_t*)0x7fff001fec95 = 0xe4;
    *(uint8_t*)0x7fff001fec94 = 0xbf;
    *(uint8_t*)0x7fff001fec93 = 0xe0;
    *(uint8_t*)0x7fff001fec92 = 0xf1;
    *(uint8_t*)0x7fff001fec91 = 0x87;
    *(uint64_t*)0x7fff001fec90 = v5015;

    // 0x1809957f1: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x27;
    *(uint8_t*)0x7fff001fecee = 0xf5;
    *(uint8_t*)0x7fff001feced = 0x8b;
    *(uint8_t*)0x7fff001fecec = 0x69;
    *(uint8_t*)0x7fff001feceb = 0x22;
    *(uint8_t*)0x7fff001fecea = 0xc4;
    *(uint8_t*)0x7fff001fece9 = 0x37;
    *(uint64_t*)0x7fff001fece8 = v5042;

    // 0x1809957fc: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5061;

    // 0x18099583b: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v5143;

    // 0x180995853: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x47;
    *(uint8_t*)0x7fff001fed86 = 0xea;
    *(uint8_t*)0x7fff001fed85 = 0x7c;
    *(uint8_t*)0x7fff001fed84 = 0xe6;
    *(uint64_t*)0x7fff001fed80 = v5166;

    // 0x18099586b: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5213;

    // 0x180995882: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v5240;

    // 0x18099588c: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v5259;

    // 0x18099589a: lea eax, [r10 + 0x1a28]
    *(bytes<0>*)<sym> = t547;

    // 0x1809958a7: and eax, r9d
    *(bytes<0>*)<sym> = t548;

    // 0x1809958aa: cmp eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t549;

    // 0x1809958b1: adc edx, 0
    *(bytes<0>*)<sym> = t550;

    // 0x1809958bd: and ecx, r9d
    *(bytes<0>*)<sym> = t551;

    // 0x1809958c0: cmp ecx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t552;

    // 0x1809958ca: movzx ecx, cl
    *(bytes<0>*)<sym> = t553;
    *(bytes<0>*)<sym> = t554;

    // 0x18099595f: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t555;
    *(uint8_t*)0x7fff001fed9e = t556;
    *(uint8_t*)0x7fff001fed9d = t557;
    *(uint8_t*)0x7fff001fed9c = t558;
    *(uint8_t*)0x7fff001fed9b = t559;
    *(uint8_t*)0x7fff001fed9a = t560;
    *(uint8_t*)0x7fff001fed99 = t561;
    *(uint64_t*)0x7fff001fed98 = v5531;

    // 0x18099597d: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v5571;

    // 0x180995989: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v5586;

    // 0x1809959a4: cmp edi, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809959db: mov ecx, edx
    *(bytes<0>*)<sym> = t562;

    // 0x1809959e3: mov dword ptr [rbp - 0x10c], r8d
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint32_t*)0x7fff001fed24 = 0x1;

    // 0x180995a0d: mov ecx, edx
    *(bytes<0>*)<sym> = t563;

    // 0x180995a46: mov ecx, edx
    *(bytes<0>*)<sym> = t564;

    // 0x180995a79: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4900;

    // 0x180995a94: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5902;

    // 0x180995ac0: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5946;

    // 0x180995af1: mov ecx, edx
    *(bytes<0>*)<sym> = t565;

    // 0x180995b0f: cmp r13, rcx
    *(bytes<0>*)<sym> = t566;

    // 0x180995b3e: mov ecx, edx
    *(bytes<0>*)<sym> = t567;

    // 0x180995b50: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t568;
    *(uint8_t*)0x7fff001fed66 = t569;
    *(uint8_t*)0x7fff001fed65 = t570;
    *(uint8_t*)0x7fff001fed64 = t571;
    *(uint8_t*)0x7fff001fed63 = t572;
    *(uint8_t*)0x7fff001fed62 = t573;
    *(uint8_t*)0x7fff001fed61 = t574;
    *(uint64_t*)0x7fff001fed60 = v6121;

    // 0x180995b8e: movzx eax, r12b
    *(bytes<0>*)<sym> = t575;
    *(bytes<0>*)<sym> = t576;

    // 0x180995b92: and r10d, eax
    *(bytes<0>*)<sym> = t577;

    // 0x180995b95: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t578;
    *(uint8_t*)0x7fff001fedde = t579;
    *(uint8_t*)0x7fff001feddd = t580;
    *(uint8_t*)0x7fff001feddc = t581;
    *(uint8_t*)0x7fff001feddb = t582;
    *(uint8_t*)0x7fff001fedda = t583;
    *(uint8_t*)0x7fff001fedd9 = t584;
    *(uint64_t*)0x7fff001fedd8 = v6209;

    // 0x180995bea: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t585;
    *(uint8_t*)0x7fff001fecb6 = t586;
    *(uint8_t*)0x7fff001fecb5 = t587;
    *(uint8_t*)0x7fff001fecb4 = t588;
    *(uint8_t*)0x7fff001fecb3 = t589;
    *(uint8_t*)0x7fff001fecb2 = t590;
    *(uint8_t*)0x7fff001fecb1 = t591;
    *(uint64_t*)0x7fff001fecb0 = v6321;

    // 0x180995c10: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6365;

    // 0x180995c28: cmp r15, rax
    *(bytes<0>*)<sym> = 0x89ea2ef6818c2697;

    // 0x180995c2e: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180995c6b: mov qword ptr [rdi + rcx], rsi
    *(uint64_t*)0x7fff001fec50 = v6455;

    // 0x180995c85: cmp r15, rax
    *(bytes<0>*)<sym> = 0x846e4400eeafb26;

    // 0x180995c8e: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6503;

    // 0x180995cc4: mov eax, ebx
    *(bytes<0>*)<sym> = t592;

    // 0x180995cdb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfaefc459929910e7;

    // 0x180995cf7: mov dword ptr [rbp - 0x110], esi
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint8_t*)0x7fff001fed20 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x180995d41: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x3d;
    *(uint8_t*)0x7fff001fed6e = 0x71;
    *(uint8_t*)0x7fff001fed6d = 0xab;
    *(uint8_t*)0x7fff001fed6c = 0x3e;
    *(uint8_t*)0x7fff001fed6b = 0xa3;
    *(uint8_t*)0x7fff001fed6a = 0xc5;
    *(uint8_t*)0x7fff001fed69 = 0x3c;
    *(uint64_t*)0x7fff001fed68 = v6709;

    // 0x180995d4f: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v6382;

    // 0x180995d6b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6762;

    // 0x180995d77: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v6784;

    // 0x180995e5d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7057;

    // 0x180995eb4: movups xmmword ptr [rcx + rsi], xmm0
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint8_t*)0x7fff001fec57 = 0x27;
    *(uint8_t*)0x7fff001fec56 = 0xf5;
    *(uint8_t*)0x7fff001fec55 = 0x8b;
    *(uint8_t*)0x7fff001fec54 = 0x69;
    *(uint8_t*)0x7fff001fec53 = 0x22;
    *(uint8_t*)0x7fff001fec52 = 0xc4;
    *(uint8_t*)0x7fff001fec51 = 0x37;
    *(uint128_t*)0x7fff001fec50 = 0x27f58b6922c4379a;

    // 0x180995ecf: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2796ec6cd5c88460;

    // 0x180995ee4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x27;
    *(uint8_t*)0x7fff001fee1e = 0xf5;
    *(uint8_t*)0x7fff001fee1d = 0x8b;
    *(uint8_t*)0x7fff001fee1c = 0x69;
    *(uint8_t*)0x7fff001fee1b = 0x22;
    *(uint8_t*)0x7fff001fee1a = 0xc4;
    *(uint8_t*)0x7fff001fee19 = 0x37;
    *(uint64_t*)0x7fff001fee18 = v7212;

    // 0x180995f71: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7238;

    // 0x180995f7f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t593;
    *(uint8_t*)0x7fff001fee26 = t594;
    *(uint8_t*)0x7fff001fee25 = t595;
    *(uint8_t*)0x7fff001fee24 = t596;
    *(uint8_t*)0x7fff001fee23 = t597;
    *(uint8_t*)0x7fff001fee22 = t598;
    *(uint8_t*)0x7fff001fee21 = t599;
    *(uint64_t*)0x7fff001fee20 = v7409;

    // 0x180996002: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t600;
    *(uint8_t*)0x7fff001fed96 = t601;
    *(uint8_t*)0x7fff001fed95 = t602;
    *(uint8_t*)0x7fff001fed94 = t603;
    *(uint8_t*)0x7fff001fed93 = t604;
    *(uint8_t*)0x7fff001fed92 = t605;
    *(uint8_t*)0x7fff001fed91 = t606;
    *(uint64_t*)0x7fff001fed90 = v7539;

    // 0x18099604c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t607;
    *(uint8_t*)0x7fff001fed9e = t608;
    *(uint8_t*)0x7fff001fed9d = t609;
    *(uint8_t*)0x7fff001fed9c = t610;
    *(uint8_t*)0x7fff001fed9b = t611;
    *(uint8_t*)0x7fff001fed9a = t612;
    *(uint8_t*)0x7fff001fed99 = t613;
    *(uint64_t*)0x7fff001fed98 = v7649;

    // 0x1809960d3: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t614;
    *(uint8_t*)0x7fff001fed56 = t615;
    *(uint8_t*)0x7fff001fed55 = t616;
    *(uint8_t*)0x7fff001fed54 = t617;
    *(uint8_t*)0x7fff001fed53 = t618;
    *(uint8_t*)0x7fff001fed52 = t619;
    *(uint8_t*)0x7fff001fed51 = t620;
    *(uint64_t*)0x7fff001fed50 = v7836;

    // 0x180996130: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x60;
    *(uint8_t*)0x7fff001fedbe = 0x9a;
    *(uint8_t*)0x7fff001fedbd = 0x5e;
    *(uint8_t*)0x7fff001fedbc = 0x10;
    *(uint8_t*)0x7fff001fedbb = 0xdb;
    *(uint8_t*)0x7fff001fedba = 0x4d;
    *(uint8_t*)0x7fff001fedb9 = 0x83;
    *(uint64_t*)0x7fff001fedb8 = v7915;

    // 0x18099616d: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7814;

    // 0x18099617e: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7647;

    // 0x180996189: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t621;
    *(uint8_t*)0x7fff001fed4e = t622;
    *(uint8_t*)0x7fff001fed4d = t623;
    *(uint8_t*)0x7fff001fed4c = t624;
    *(uint8_t*)0x7fff001fed4b = t625;
    *(uint8_t*)0x7fff001fed4a = t626;
    *(uint8_t*)0x7fff001fed49 = t627;
    *(uint64_t*)0x7fff001fed48 = v8059;

    // 0x1809961fb: lea eax, [r9 + rdi]
    *(bytes<0>*)<sym> = t628;

    // 0x180996208: lea r15d, [rax + rdx]
    *(bytes<0>*)<sym> = t629;

    // 0x18099620c: and eax, edx
    *(bytes<0>*)<sym> = t630;

    // 0x180996215: mov dword ptr [rbp - 0xf0], edx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x92;

    // 0x18099621e: lea eax, [rdx + rax*2]
    *(bytes<0>*)<sym> = t631;

    // 0x180996224: sub r15d, eax
    *(bytes<0>*)<sym> = t632;

    // 0x18099623b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t633;
    *(uint8_t*)0x7fff001fed5e = t634;
    *(uint8_t*)0x7fff001fed5d = t635;
    *(uint8_t*)0x7fff001fed5c = t636;
    *(uint8_t*)0x7fff001fed5b = t637;
    *(uint8_t*)0x7fff001fed5a = t638;
    *(uint8_t*)0x7fff001fed59 = t639;
    *(uint64_t*)0x7fff001fed58 = v8285;

    // 0x180996245: mov ebx, edx
    *(bytes<0>*)<sym> = t640;

    // 0x18099624c: and ebx, eax
    *(bytes<0>*)<sym> = t641;

    // 0x18099624e: mov r8d, edi
    *(bytes<0>*)<sym> = t642;

    // 0x180996251: and r8d, eax
    *(bytes<0>*)<sym> = t643;

    // 0x180996254: and ecx, eax
    *(bytes<0>*)<sym> = t644;

    // 0x180996256: and r10d, eax
    *(bytes<0>*)<sym> = t645;

    // 0x180996259: and r15d, eax
    *(bytes<0>*)<sym> = t646;

    // 0x180996270: mov edx, eax
    *(bytes<0>*)<sym> = t647;

    // 0x180996272: and edx, r11d
    *(bytes<0>*)<sym> = t648;

    // 0x180996275: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = t649;
    *(uint8_t*)0x7fff001fedfa = t650;
    *(uint8_t*)0x7fff001fedf9 = t651;
    *(uint32_t*)0x7fff001fedf8 = v8376;

    // 0x18099627f: mov edi, edx
    *(bytes<0>*)<sym> = t652;

    // 0x180996281: and edi, r11d
    *(bytes<0>*)<sym> = t653;

    // 0x180996284: mov dword ptr [rbp - 0xb0], edi
    *(uint8_t*)0x7fff001fed83 = t654;
    *(uint8_t*)0x7fff001fed82 = t655;
    *(uint8_t*)0x7fff001fed81 = t656;
    *(uint32_t*)0x7fff001fed80 = v8403;

    // 0x18099628c: cmp r8d, ecx
    *(bytes<0>*)<sym> = t657;

    // 0x180996296: cmp ebx, r10d
    *(bytes<0>*)<sym> = t658;

    // 0x18099629d: add r9d, edi
    *(bytes<0>*)<sym> = t659;

    // 0x1809962a0: add edx, r9d
    *(bytes<0>*)<sym> = t660;

    // 0x1809962ad: shr ecx, 0x1d
    *(bytes<0>*)<sym> = t661;

    // 0x1809962b0: lea ebx, [rcx + rdx*2]
    *(bytes<0>*)<sym> = t662;

    // 0x1809962b3: and ebx, r8d
    *(bytes<0>*)<sym> = t663;

    // 0x1809962b6: lea r8d, [rdx + r13]
    *(bytes<0>*)<sym> = t664;

    // 0x1809962ba: mov dword ptr [rbp - 0x30], r8d
    *(uint8_t*)0x7fff001fee03 = t665;
    *(uint8_t*)0x7fff001fee02 = t666;
    *(uint8_t*)0x7fff001fee01 = t667;
    *(uint32_t*)0x7fff001fee00 = v8500;

    // 0x1809962c0: and ecx, r11d
    *(bytes<0>*)<sym> = t668;

    // 0x1809962c3: add eax, r8d
    *(bytes<0>*)<sym> = t669;

    // 0x1809962c9: and r14d, r11d
    *(bytes<0>*)<sym> = t670;

    // 0x1809962ce: cmp r15d, r10d
    *(bytes<0>*)<sym> = t671;

    // 0x1809962d4: add ebx, edx
    *(bytes<0>*)<sym> = t672;

    // 0x1809962d6: sub eax, ebx
    *(bytes<0>*)<sym> = t673;

    // 0x1809962d8: and r11d, eax
    *(bytes<0>*)<sym> = t674;

    // 0x1809962e6: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = t675;
    *(uint8_t*)0x7fff001fed7e = t676;
    *(uint8_t*)0x7fff001fed7d = t677;
    *(uint8_t*)0x7fff001fed7c = t678;
    *(uint8_t*)0x7fff001fed7b = t679;
    *(uint8_t*)0x7fff001fed7a = t680;
    *(uint8_t*)0x7fff001fed79 = t681;
    *(uint64_t*)0x7fff001fed78 = v8596;

    // 0x180996300: cmp dword ptr [rbp - 0xb0], ecx
    *(bytes<0>*)<sym> = t682;

    // 0x18099630a: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t683;

    // 0x18099631b: cmp dword ptr [rbp - 0x38], r14d
    *(bytes<0>*)<sym> = t684;

    // 0x180996338: mov dword ptr [r9 + r10], r12d
    *(uint8_t*)0x2b = 0x0;
    *(uint8_t*)0x2a = 0x0;
    *(uint8_t*)0x29 = 0x0;
    *(uint8_t*)0x28 = 0x1;
    *(uint32_t*)0x28 = 0x1;

    // 0x18099633c: test dword ptr [rbp - 0x30], 0x3fffffff
    *(bytes<0>*)<sym> = t685;

    // 0x18099634d: shr ecx, 0x1d
    *(bytes<0>*)<sym> = t686;

    // 0x180996350: lea edi, [rax + rax]
    *(bytes<0>*)<sym> = t687;

    // 0x18099636b: cmp r11d, r14d
    *(bytes<0>*)<sym> = t688;

    // 0x180996379: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t689;
    *(uint8_t*)0x7fff001fee46 = t690;
    *(uint8_t*)0x7fff001fee45 = t691;
    *(uint8_t*)0x7fff001fee44 = t692;
    *(uint8_t*)0x7fff001fee43 = t693;
    *(uint8_t*)0x7fff001fee42 = t694;
    *(uint8_t*)0x7fff001fee41 = t695;
    *(uint64_t*)0x7fff001fee40 = v8773;

    // 0x180996384: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t696;
    *(uint8_t*)0x7fff001fee7e = t697;
    *(uint8_t*)0x7fff001fee7d = t698;
    *(uint8_t*)0x7fff001fee7c = t699;
    *(uint8_t*)0x7fff001fee7b = t700;
    *(uint8_t*)0x7fff001fee7a = t701;
    *(uint8_t*)0x7fff001fee79 = t702;
    *(uint64_t*)0x7fff001fee78 = v8786;

    // 0x180996390: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t703;
    *(uint8_t*)0x7fff001feebe = t704;
    *(uint8_t*)0x7fff001feebd = t705;
    *(uint8_t*)0x7fff001feebc = t706;
    *(uint8_t*)0x7fff001feebb = t707;
    *(uint8_t*)0x7fff001feeba = t708;
    *(uint8_t*)0x7fff001feeb9 = t709;
    *(uint64_t*)0x7fff001feeb8 = v8799;

    // 0x18099639c: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t710;
    *(uint8_t*)0x7fff001feec6 = t711;
    *(uint8_t*)0x7fff001feec5 = t712;
    *(uint8_t*)0x7fff001feec4 = t713;
    *(uint8_t*)0x7fff001feec3 = t714;
    *(uint8_t*)0x7fff001feec2 = t715;
    *(uint8_t*)0x7fff001feec1 = t716;
    *(uint64_t*)0x7fff001feec0 = v8812;

    // 0x1809963a8: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t717;
    *(uint8_t*)0x7fff001feefe = t718;
    *(uint8_t*)0x7fff001feefd = t719;
    *(uint8_t*)0x7fff001feefc = t720;
    *(uint8_t*)0x7fff001feefb = t721;
    *(uint8_t*)0x7fff001feefa = t722;
    *(uint8_t*)0x7fff001feef9 = t723;
    *(uint64_t*)0x7fff001feef8 = v8221;

    // 0x1809963b0: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = t724;

    // 0x1809963cb: movzx eax, al
    *(bytes<0>*)<sym> = t725;
    *(bytes<0>*)<sym> = t726;

    // 0x180996408: mov ecx, edx
    *(bytes<0>*)<sym> = t727;

    // 0x18099640a: imul ecx, eax
    *(bytes<0>*)<sym> = t728;

    // 0x180996417: imul eax, r15d
    *(bytes<0>*)<sym> = t729;

    // 0x18099641b: add eax, ecx
    *(bytes<0>*)<sym> = t730;

    // 0x180996485: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t731;
    *(uint8_t*)0x7fff001fef0e = t732;
    *(uint8_t*)0x7fff001fef0d = t733;
    *(uint8_t*)0x7fff001fef0c = t734;
    *(uint8_t*)0x7fff001fef0b = t735;
    *(uint8_t*)0x7fff001fef0a = t736;
    *(uint8_t*)0x7fff001fef09 = t737;
    *(uint64_t*)0x7fff001fef08 = v9098;

    // 0x18099649e: add ecx, esi
    *(bytes<0>*)<sym> = t738;

    // 0x1809964a0: add ecx, 0x66aee0f5
    *(bytes<0>*)<sym> = t739;

    // 0x1809964ff: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t740;
    *(uint8_t*)0x7fff001fef36 = t741;
    *(uint8_t*)0x7fff001fef35 = t742;
    *(uint8_t*)0x7fff001fef34 = t743;
    *(uint8_t*)0x7fff001fef33 = t744;
    *(uint8_t*)0x7fff001fef32 = t745;
    *(uint8_t*)0x7fff001fef31 = t746;
    *(uint64_t*)0x7fff001fef30 = v9260;

    // 0x18099652e: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9320;

    // 0x18099657d: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t747;
    *(uint8_t*)0x7fff001fef7e = t748;
    *(uint8_t*)0x7fff001fef7d = t749;
    *(uint8_t*)0x7fff001fef7c = t750;
    *(uint8_t*)0x7fff001fef7b = t751;
    *(uint8_t*)0x7fff001fef7a = t752;
    *(uint8_t*)0x7fff001fef79 = t753;
    *(uint64_t*)0x7fff001fef78 = v9419;

    // 0x18099661e: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9636;

    // 0x1809966ab: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t754;
    *(uint8_t*)0x7fff001fefbe = t755;
    *(uint8_t*)0x7fff001fefbd = t756;
    *(uint8_t*)0x7fff001fefbc = t757;
    *(uint8_t*)0x7fff001fefbb = t758;
    *(uint8_t*)0x7fff001fefba = t759;
    *(uint8_t*)0x7fff001fefb9 = t760;
    *(uint64_t*)0x7fff001fefb8 = v9845;

    // 0x180996727: or eax, edx
    *(bytes<0>*)<sym> = t761;

    // 0x180996744: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t762;
    *(uint8_t*)0x7fff001fefce = t763;
    *(uint8_t*)0x7fff001fefcd = t764;
    *(uint8_t*)0x7fff001fefcc = t765;
    *(uint8_t*)0x7fff001fefcb = t766;
    *(uint8_t*)0x7fff001fefca = t767;
    *(uint8_t*)0x7fff001fefc9 = t768;
    *(uint64_t*)0x7fff001fefc8 = v10025;

    // 0x18099674c: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t769;
    *(uint8_t*)0x7fff001fefc6 = t770;
    *(uint8_t*)0x7fff001fefc5 = t771;
    *(uint8_t*)0x7fff001fefc4 = t772;
    *(uint8_t*)0x7fff001fefc3 = t773;
    *(uint8_t*)0x7fff001fefc2 = t774;
    *(uint8_t*)0x7fff001fefc1 = t775;
    *(uint64_t*)0x7fff001fefc0 = v10017;

    // 0x1809967b0: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v10127;

    // 0x180996816: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t776;
    *(uint8_t*)0x7fff001fefde = t777;
    *(uint8_t*)0x7fff001fefdd = t778;
    *(uint8_t*)0x7fff001fefdc = t779;
    *(uint8_t*)0x7fff001fefdb = t780;
    *(uint8_t*)0x7fff001fefda = t781;
    *(uint8_t*)0x7fff001fefd9 = t782;
    *(uint64_t*)0x7fff001fefd8 = v10222;

    // 0x18099682b: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10243;

    // 0x1803f07c4: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x7;
    *(uint64_t*)0x7fff001fee38 = 0x1803f07c9;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t783;

    // 0x1803f07d1: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x7;
    *(uint64_t*)0x7fff001feff8 = 0x1803f07d6;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t784;
    *(uint8_t*)0x7fff001feff6 = t785;
    *(uint8_t*)0x7fff001feff5 = t786;
    *(uint8_t*)0x7fff001feff4 = t787;
    *(uint8_t*)0x7fff001feff3 = t788;
    *(uint8_t*)0x7fff001feff2 = t789;
    *(uint8_t*)0x7fff001feff1 = t790;
    *(uint64_t*)0x7fff001feff0 = v10514;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t791;
    *(uint8_t*)0x7fff001fefee = t792;
    *(uint8_t*)0x7fff001fefed = t793;
    *(uint8_t*)0x7fff001fefec = t794;
    *(uint8_t*)0x7fff001fefeb = t795;
    *(uint8_t*)0x7fff001fefea = t796;
    *(uint8_t*)0x7fff001fefe9 = t797;
    *(uint64_t*)0x7fff001fefe8 = v10518;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t798;
    *(uint8_t*)0x7fff001fefe6 = t799;
    *(uint8_t*)0x7fff001fefe5 = t800;
    *(uint8_t*)0x7fff001fefe4 = t801;
    *(uint8_t*)0x7fff001fefe3 = t802;
    *(uint8_t*)0x7fff001fefe2 = t803;
    *(uint8_t*)0x7fff001fefe1 = t804;
    *(uint64_t*)0x7fff001fefe0 = v10534;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t805;
    *(uint8_t*)0x7fff001fefde = t806;
    *(uint8_t*)0x7fff001fefdd = t807;
    *(uint8_t*)0x7fff001fefdc = t808;
    *(uint8_t*)0x7fff001fefdb = t809;
    *(uint8_t*)0x7fff001fefda = t810;
    *(uint8_t*)0x7fff001fefd9 = t811;
    *(uint64_t*)0x7fff001fefd8 = v10492;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t812;
    *(uint8_t*)0x7fff001fefd6 = t813;
    *(uint8_t*)0x7fff001fefd5 = t814;
    *(uint8_t*)0x7fff001fefd4 = t815;
    *(uint8_t*)0x7fff001fefd3 = t816;
    *(uint8_t*)0x7fff001fefd2 = t817;
    *(uint8_t*)0x7fff001fefd1 = t818;
    *(uint64_t*)0x7fff001fefd0 = v10526;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x53a4eff2cd5b0e26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x53a4eff2cd5b0e28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x53a4eff2cd5b0e2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x53a4eff2cd5b0e2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x53a4eff2cd5b0e2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x53a4eff2cd5b0e30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x53a4eff2cd5b0e32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x53a4eff2cd5b0e34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x53a4eff2cd5b0e36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x53a4eff2cd5b0e38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x53a4eff2cd5b0e3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x53a4eff2cd5b0e3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x53a4eff2cd5b0e3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x53a4eff2cd5b0e40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x53a4eff2cd5b0e42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x53a4eff2cd5b0e44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x53a4eff2cd5b0e46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x53a4eff2cd5b0e48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x53a4eff2cd5b0e4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x53a4eff2cd5b0e4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x53a4eff2cd5b0e4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x53a4eff2cd5b0e50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x53a4eff2cd5b0e52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x53a4eff2cd5b0e54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x53a4eff2cd5b0e56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x53a4eff2cd5b0e58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x53a4eff2cd5b0e5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x53a4eff2cd5b0e5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x53a4eff2cd5b0e5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0x53a4eff2cd5b0e60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0x53a4eff2cd5b0e62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x53a4eff2cd5b0e64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x53a4eff2cd5b0e66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x53a4eff2cd5b0e68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x53a4eff2cd5b0e6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x53a4eff2cd5b0e6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x53a4eff2cd5b0e6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x53a4eff2cd5b0e70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x53a4eff2cd5b0e72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x53a4eff2cd5b0e74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x53a4eff2cd5b0e76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;
```
