# Devirtualized pseudocode — chain driver_14038f0e8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038f0e8` |
| seed | `0xae8f207ac12074d4` |
| insns_emulated | `3804` |
| expected_insns | `1300` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x976f0228bdd3b29a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1238 |
| raw mem_writes | 6368 |
| stmts after lifting | 2870 |
| constant-only writes before fold | 1396 |
| constant-only writes after fold  | 1396 |
| byte-stores coalesced | 152 |
| stmts killed by DCE | 725 |
| CSE duplicate RHS avoided | 77 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.74 |

## Final register state (meta.final_regs)

```
   rax = 0x782ad7e27bc80a0
   rcx = 0xd3f2978bb6d6cc8b
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x976f0228bdd3b29c
```

## CSE common sub-expressions

```
    t1 = (v4713 ^ v4711)
    t2 = (v4715 * v4711)
    t3 = (v4726 >> 0x3c)
    t4 = (v4735 >> 0x20)
    t5 = (v4737 >> (zext<64>(extract<7:0>(v4728)) & 0x3f))
    t6 = (v4744 ^ v4722)
    t7 = (v4760 ^ v4758)
    t8 = (v4762 * v4758)
    t9 = (v4773 >> 0x3c)
   t10 = (v4782 >> 0x20)
   t11 = (v4784 >> (zext<64>(extract<7:0>(v4775)) & 0x3f))
   t12 = (v4751 * v4711)
   t13 = (v4791 ^ v4769)
   t14 = (v4802 * v4758)
   t15 = (v4798 ^ v4809)
   t16 = (v4868 ^ v4861)
   t17 = concat(0x0, ((v4882 == 0) ? 0x1 : 0x0))
   t18 = (v4899 ^ v4897)
   t19 = (v4901 * v4897)
   t20 = (v4912 >> 0x3c)
   t21 = (v4921 >> 0x20)
   t22 = (v4923 >> (zext<64>(extract<7:0>(v4914)) & 0x3f))
   t23 = (v4930 ^ v4908)
   t24 = (v4937 * v4897)
   t25 = (v4944 ^ v4809)
   t26 = (v4955 ^ v4948)
   t27 = concat(0x0, ((v4969 == 0) ? 0x1 : 0x0))
   t28 = (v4986 ^ v4984)
   t29 = (v4999 * v4984)
   t30 = (v5010 >> 0x3c)
   t31 = (v5019 >> 0x20)
   t32 = (v5021 >> (zext<64>(extract<7:0>(v5012)) & 0x3f))
   t33 = (v5028 ^ v5006)
   t34 = (v5035 * v4984)
   t35 = (v5042 ^ v4809)
   t36 = (v5053 ^ v5046)
   t37 = concat(0x0, ((v5067 == 0) ? 0x1 : 0x0))
   t38 = (v4964 | v4877)
   t39 = (v5082 | v5062)
   t40 = concat(0x0, ((v5094 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v5100)
   t42 = (v5123 ^ v5121)
   t43 = (v5125 * v5121)
   t44 = (v5136 >> 0x3c)
   t45 = (v5145 >> 0x20)
   t46 = (v5147 >> (zext<64>(extract<7:0>(v5138)) & 0x3f))
   t47 = (v5154 ^ v5132)
   t48 = (v5161 * v5121)
   t49 = (v5168 ^ v4809)
   t50 = (v5198 - v5190)
   t51 = (v5208 + v5200)
   t52 = (v5210 * v5108)
   t53 = (v5228 ^ v5224)
   t54 = (v5230 * v5224)
   t55 = (v5241 >> 0x3c)
   t56 = (v5250 >> 0x20)
   t57 = (v5252 >> (zext<64>(extract<7:0>(v5243)) & 0x3f))
   t58 = (v5222 + v5190)
   t59 = (v5259 ^ v5237)
   t60 = (v5274 * v5224)
   t61 = (v5287 ^ v5285)
   t62 = (v5289 * v5285)
   t63 = (v5300 >> 0x3c)
   t64 = (v5309 >> 0x20)
   t65 = (v5311 >> (zext<64>(extract<7:0>(v5302)) & 0x3f))
   t66 = (v5318 ^ v5296)
   t67 = (v5325 * v5285)
   t68 = (v5332 ^ v5281)
   t69 = (v5343 ^ v5336)
   t70 = (v5354 ^ v5352)
   t71 = (v5356 * v5352)
   t72 = (v5367 >> 0x3c)
   t73 = (v5376 >> 0x20)
   t74 = (v5378 >> (zext<64>(extract<7:0>(v5369)) & 0x3f))
   t75 = (v5385 ^ v5363)
   t76 = (v5392 * v5352)
   t77 = (v5399 ^ v5281)
   t78 = (v5412 ^ v5410)
   t79 = (v5416 * v5410)
   t80 = (v5427 >> 0x3c)
   t81 = (v5436 >> 0x20)
   t82 = (v5438 >> (zext<64>(extract<7:0>(v5429)) & 0x3f))
   t83 = (v5452 ^ v5403)
   t84 = (v5454 | v5345)
   t85 = (v5445 ^ v5423)
   t86 = (v5468 * v5410)
   t87 = (v5475 ^ v5281)
   t88 = (v5486 ^ v5479)
   t89 = (v5517 - v5266)
   t90 = (v5488 | v5461)
   t91 = concat(0x0, ((v5558 == 1) ? 0x1 : 0x0))
   t92 = (v5566 ^ v5564)
   t93 = (v5568 * v5564)
   t94 = (v5579 >> 0x3c)
   t95 = (v5588 >> 0x20)
   t96 = (v5590 >> (zext<64>(extract<7:0>(v5581)) & 0x3f))
   t97 = (v5597 ^ v5575)
   t98 = (v5624 * v5564)
   t99 = (v5631 ^ v5281)
  t100 = (v5653 - v5266)
  t101 = (v5701 ^ v5697)
  t102 = (v5703 * v5697)
  t103 = (v5714 >> 0x3c)
  t104 = (v5723 >> 0x20)
  t105 = (v5725 >> (zext<64>(extract<7:0>(v5716)) & 0x3f))
  t106 = (v5739 + v5676)
  t107 = (v5732 ^ v5710)
  t108 = (v5749 * v5697)
  t109 = (v5762 ^ v5760)
  t110 = (v5764 * v5760)
  t111 = (v5775 >> 0x3c)
  t112 = (v5784 >> 0x20)
  t113 = (v5786 >> (zext<64>(extract<7:0>(v5777)) & 0x3f))
  t114 = (v5793 ^ v5771)
  t115 = (v5800 * v5760)
  t116 = (v5836 - v5828)
  t117 = (v5756 ^ v5807)
  t118 = concat(0x0, ((v5885 == 1) ? 0x1 : 0x0))
  t119 = (v5902 ^ v5900)
  t120 = (v5906 * v5900)
  t121 = (v5917 >> 0x3c)
  t122 = (v5926 >> 0x20)
  t123 = (v5928 >> (zext<64>(extract<7:0>(v5919)) & 0x3f))
  t124 = (v5935 ^ v5913)
  t125 = (v5959 * v5900)
  t126 = (v5966 ^ v5807)
  t127 = concat(0x6574cda574a4ce, ((v5985 == 1) ? 0x1 : 0x0))
  t128 = (v5995 ^ v5993)
  t129 = (v5999 * v5993)
  t130 = (v6010 >> 0x3c)
  t131 = (v6019 >> 0x20)
  t132 = (v6021 >> (zext<64>(extract<7:0>(v6012)) & 0x3f))
  t133 = (v6028 ^ v6006)
  t134 = (v6069 * v5993)
  t135 = zext<?>(v6080)
  t136 = concat(extract<63:8>(v6081), (((v5885 == 1) ? 0x1 : 0x0) & ((v5985 == 1) ? 0x1 : 0x0)))
  t137 = concat(extract<63:8>(v6081), 0x0)
  t138 = (v6076 ^ v5807)
  t139 = concat(0x0, ((v6119 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v6123)
  t141 = (v6135 ^ v6133)
  t142 = (v6137 * v6133)
  t143 = (v6148 >> 0x3c)
  t144 = (v6157 >> 0x20)
  t145 = (v6159 >> (zext<64>(extract<7:0>(v6150)) & 0x3f))
  t146 = (v6166 ^ v6144)
  t147 = (v6173 * v6133)
  t148 = (v6180 ^ v5807)
  t149 = (v6184 - v5266)
  t150 = (v6223 + v6215)
  t151 = (v5828 + v2792)
  t152 = (v6249 + v6241)
  t153 = (v6302 - v6304)
  t154 = zext<?>(v6324)
  t155 = zext<?>(v6327)
  t156 = zext<?>(v6335)
  t157 = zext<?>(v6344)
  t158 = zext<?>(v6349)
  t159 = zext<?>(v6357)
  t160 = zext<?>(v6366)
  t161 = zext<?>(v6369)
  t162 = zext<?>(v6378)
  t163 = (v6386 >> 0x1d)
  t164 = (v6395 >> 0x1c)
  t165 = zext<?>(v6404)
  t166 = concat(0x0, ((v6421 == 1) ? 0x1 : 0x0))
  t167 = concat(0x0, (((~(v6438) & ~(v6442)) == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v6446)
  t169 = zext<?>(v6457)
  t170 = zext<?>(v6462)
  t171 = zext<?>(v6470)
  t172 = zext<?>(v6479)
  t173 = zext<?>(v6488)
  t174 = (v6480 << 0x1d)
  t175 = (v6379 | v6496)
  t176 = (v6510 >> 0x3a)
  t177 = (v6322 >> 0x39)
  t178 = concat(extract<63:8>(v6519), (extract<7:0>(v6519) & 0x1f))
  t179 = concat(0x1a4708, ((v6535 == 1) ? 0x1 : 0x0))
  t180 = concat(extract<63:8>(v6447), ((v6548 == 1) ? 0x1 : 0x0))
  t181 = concat(0x0, (((v6421 == 1) ? 0x1 : 0x0) & ((v6548 == 1) ? 0x1 : 0x0)))
  t182 = concat(0x0, ((((v6421 == 1) ? 0x1 : 0x0) & ((v6548 == 1) ? 0x1 : 0x0)) | ((v6535 == 1) ? 0x1 : 0x0)))
  t183 = zext<?>(v6566)
  t184 = zext<?>(v6574)
  t185 = concat(extract<63:8>(v6575), ((v6588 == 1) ? 0x1 : 0x0))
  t186 = concat(0x0, ((((~(v6438) & ~(v6442)) == 1) ? 0x1 : 0x0) & ((v6588 == 1) ? 0x1 : 0x0)))
  t187 = concat(extract<63:8>(v6575), (((~(v6601) & ~(v6605)) == 1) ? 0x1 : 0x0))
  t188 = concat(extract<63:8>(v6575), ((((~(v6601) & ~(v6605)) == 1) ? 0x1 : 0x0) | ((((~(v6438) & ~(v6442)) == 1) ? 0x1 : 0x0) & ((v6588 == 1) ? 0x1 : 0x0))))
  t189 = concat(extract<63:8>(v6575), (((((~(v6601) & ~(v6605)) == 1) ? 0x1 : 0x0) | ((((~(v6438) & ~(v6442)) == 1) ? 0x1 : 0x0) & ((v6588 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6519) & 0x1f)))
  t190 = concat(0x0, (((((v6421 == 1) ? 0x1 : 0x0) & ((v6548 == 1) ? 0x1 : 0x0)) | ((v6535 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6512)))
  t191 = (v6632 & v6503)
  t192 = concat(0x0, ((((((v6421 == 1) ? 0x1 : 0x0) & ((v6548 == 1) ? 0x1 : 0x0)) | ((v6535 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6512)) - (((((~(v6601) & ~(v6605)) == 1) ? 0x1 : 0x0) | ((((~(v6438) & ~(v6442)) == 1) ? 0x1 : 0x0) & ((v6588 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6519) & 0x1f))))
  t193 = concat(0x0, (((((((v6421 == 1) ? 0x1 : 0x0) & ((v6548 == 1) ? 0x1 : 0x0)) | ((v6535 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6512)) - (((((~(v6601) & ~(v6605)) == 1) ? 0x1 : 0x0) | ((((~(v6438) & ~(v6442)) == 1) ? 0x1 : 0x0) & ((v6588 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6519) & 0x1f))) + 0x2f))
  t194 = zext<?>(v6658)
  t195 = (v6659 << 0x3a)
  t196 = (v6634 | v6661)
  t197 = (v6316 + v6304)
  t198 = (v6668 - v6675)
  t199 = (v6316 + v6696)
  t200 = (v6306 - v6700)
  t201 = zext<?>(v6720)
  t202 = zext<?>(v6723)
  t203 = zext<?>(v6731)
  t204 = (v6739 << 0x7)
  t205 = (v6741 & 0xfffffffff8000000)
  t206 = (v6748 | v6732)
  t207 = (v6762 & v6755)
  t208 = (v6755 + v6771)
  t209 = (v6755 & v6771)
  t210 = (v6773 - v6775)
  t211 = (v6792 & v6784)
  t212 = (v6794 + v6794)
  t213 = (v6809 + v6784)
  t214 = (v6811 - v6801)
  t215 = (v6829 >> 0x28)
  t216 = zext<?>(v6838)
  t217 = (v6846 >> 0x21)
  t218 = zext<?>(v6855)
  t219 = zext<?>(v6863)
  t220 = zext<?>(v6871)
  t221 = (v6879 * v5101)
  t222 = (v6887 & v6885)
  t223 = (v6782 & v6885)
  t224 = (v6819 & v6885)
  t225 = (v6771 >> 0x28)
  t226 = zext<?>(v6925)
  t227 = zext<?>(v6944)
  t228 = zext<?>(v6970)
  t229 = (v6784 & v6885)
  t230 = (v6996 >> 0x27)
  t231 = zext<?>(v7013)
  t232 = zext<?>(v7022)
  t233 = zext<?>(v7042)
  t234 = zext<?>(v7045)
  t235 = zext<?>(v7065)
  t236 = (v6821 & v6885)
  t237 = zext<?>(v7089)
  t238 = zext<?>(v7098)
  t239 = (v7099 << 0x28)
  t240 = (v6696 + v6881)
  t241 = (v7074 - v7114)
  t242 = (v7116 - v7124)
  t243 = (v7126 + v7107)
  t244 = (v6708 - v6881)
  t245 = (v7114 + v7124)
  t246 = (v7231 - v7124)
  t247 = (v7238 - v6696)
  t248 = (v7246 - v6881)
  t249 = zext<?>(v7332)
  t250 = concat(extract<63:8>(v7333), (((v6119 == 1) ? 0x1 : 0x0) & ((v5985 == 1) ? 0x1 : 0x0)))
  t251 = concat(extract<63:8>(v7333), 0x0)
  t252 = (v7460 & v7456)
  t253 = (v7462 + v7462)
  t254 = (v7456 + v7458)
  t255 = (v7477 - v7469)
  t256 = (v7485 & v7495)
  t257 = (v7487 & v7495)
  t258 = (v7511 - v7513)
  t259 = (v7541 | v5101)
  t260 = (v7550 | v4246)
  t261 = (v7515 * v7557)
  t262 = (v7568 >> 0x22)
  t263 = (v7458 >> 0x21)
  t264 = zext<?>(v7584)
  t265 = concat(0x0, (((~(v7601) & ~(v7605)) == 1) ? 0x1 : 0x0))
  t266 = zext<?>(v7626)
  t267 = zext<?>(v7681)
  t268 = zext<?>(v7701)
  t269 = zext<?>(v7710)
  t270 = (v7711 << 0x22)
  t271 = (v7504 - v7513)
  t272 = (v7726 + v7719)
  t273 = (v7734 - v7564)
  t274 = (v7756 + v7513)
  t275 = (v7951 | v5101)
  t276 = (v7953 * v7966)
  t277 = (v7964 - v7968)
  t278 = (v7911 + v7994)
  t279 = (v7996 + v7978)
  t280 = (v7962 + v7978)
  t281 = (v7986 + v7978)
  t282 = (v7968 + v7905)
  t283 = (v8084 + v8076)
  t284 = (v8117 | v4884)
  t285 = (v8126 | v8119)
  t286 = (v8184 * v8166)
  t287 = (v8190 + v8186)
  t288 = (v8192 * v7513)
  t289 = (v8304 << 0x28)
  t290 = (v8306 + v6978)
  t291 = (v8402 - v8313)
  t292 = (v8412 + v8313)
  t293 = (v8446 - v8444)
  t294 = (v8448 - v8437)
  t295 = (v8466 + v8464)
  t296 = (v8476 * v8468)
  t297 = (v8497 + v8483)
  t298 = (v8569 * v8571)
  t299 = (v8585 * v8583)
  t300 = (v8587 + v8573)
  t301 = (v8579 * v8567)
  t302 = (v8603 * v8571)
  t303 = (v8571 * v8583)
  t304 = (v8605 + v8599)
  t305 = (v8609 + v8599)
  t306 = (v8613 * v8359)
  t307 = (v8591 + v8631)
  t308 = (v8621 - v8631)
  t309 = (v8377 * v8685)
  t310 = (v8716 * v8166)
  t311 = (v8722 + v8718)
  t312 = (v8724 * v3151)
  t313 = (v8749 - v8751)
  t314 = (v8761 + v8751)
  t315 = (v8784 * v8788)
  t316 = (v8794 * v8790)
  t317 = (v8800 * v8790)
  t318 = (v8796 + v8788)
  t319 = (v8818 - v8788)
  t320 = (v8833 + v8825)
  t321 = (v8835 + v8802)
  t322 = (v8992 - v8747)
  t323 = (v8747 + v9016)
  t324 = (v9024 - v9031)
  t325 = (v9047 + v9039)
  t326 = (v9016 + v9059)
  t327 = (v8994 - v9063)
  t328 = (v9079 * v8786)
  t329 = (v9091 - v9031)
  t330 = (v9098 - v9059)
  t331 = (v9106 - v9083)
  t332 = (v9146 + v9114)
  t333 = (v9139 - v9031)
  t334 = (v9160 - v9059)
  t335 = (v9168 - v9083)
  t336 = (v9059 + v9031)
  t337 = (v9208 - v9184)
  t338 = (v9200 + v9184)
  t339 = (v9275 - v9273)
  t340 = (v9285 + v9277)
  t341 = (v9287 * v8786)
  t342 = (v9299 - v9273)
  t343 = (v9301 - v9295)
  t344 = (v9319 + v9317)
  t345 = (v9329 + v9295)
  t346 = (v9345 + v9337)
  t347 = (v9404 * v8786)
  t348 = (v9394 - v9412)
  t349 = (v9424 + v9416)
  t350 = (v9446 + v9438)
  t351 = (v9468 + v9460)
  t352 = (v9490 + v9412)
  t353 = (v9530 + v9522)
  t354 = (v9532 + v6283)
  t355 = (v9704 * v9702)
  t356 = (v9710 >> 0x20)
  t357 = (v9719 >> 0x3c)
  t358 = (v9712 >> (zext<64>(extract<7:0>(v9721)) & 0x3f))
  t359 = (v9728 ^ v9706)
  t360 = (v9735 * v9702)
  t361 = (v9742 ^ v9700)
  t362 = (v9753 * v9746)
  t363 = (v9759 ^ v9700)
  t364 = (v9761 ^ v9755)
  t365 = (v9775 * v9746)
  t366 = (v9781 ^ v9777)
  t367 = (v9790 * v9746)
  t368 = (v9796 - v9792)
  t369 = extract<63:56>(v2048)
  t370 = extract<55:48>(v2048)
  t371 = extract<47:40>(v2048)
  t372 = extract<39:32>(v2048)
  t373 = extract<31:24>(v2048)
  t374 = extract<23:16>(v2048)
  t375 = extract<15:8>(v2048)
  t376 = extract<63:56>(v2050)
  t377 = extract<55:48>(v2050)
  t378 = extract<47:40>(v2050)
  t379 = extract<39:32>(v2050)
  t380 = extract<31:24>(v2050)
  t381 = extract<23:16>(v2050)
  t382 = extract<15:8>(v2050)
  t383 = extract<63:56>(v2054)
  t384 = extract<55:48>(v2054)
  t385 = extract<47:40>(v2054)
  t386 = extract<39:32>(v2054)
  t387 = extract<31:24>(v2054)
  t388 = extract<23:16>(v2054)
  t389 = extract<15:8>(v2054)
  t390 = extract<63:56>(v2058)
  t391 = extract<55:48>(v2058)
  t392 = extract<47:40>(v2058)
  t393 = extract<39:32>(v2058)
  t394 = extract<31:24>(v2058)
  t395 = extract<23:16>(v2058)
  t396 = extract<15:8>(v2058)
  t397 = extract<63:56>(v2056)
  t398 = extract<55:48>(v2056)
  t399 = extract<47:40>(v2056)
  t400 = extract<39:32>(v2056)
  t401 = extract<31:24>(v2056)
  t402 = extract<23:16>(v2056)
  t403 = extract<15:8>(v2056)
  t404 = extract<63:56>(v2051)
  t405 = extract<55:48>(v2051)
  t406 = extract<47:40>(v2051)
  t407 = extract<39:32>(v2051)
  t408 = extract<31:24>(v2051)
  t409 = extract<23:16>(v2051)
  t410 = extract<15:8>(v2051)
  t411 = extract<63:56>(v2053)
  t412 = extract<55:48>(v2053)
  t413 = extract<47:40>(v2053)
  t414 = extract<39:32>(v2053)
  t415 = extract<31:24>(v2053)
  t416 = extract<23:16>(v2053)
  t417 = extract<15:8>(v2053)
  t418 = extract<63:56>(v2055)
  t419 = extract<55:48>(v2055)
  t420 = extract<47:40>(v2055)
  t421 = extract<39:32>(v2055)
  t422 = extract<31:24>(v2055)
  t423 = extract<23:16>(v2055)
  t424 = extract<15:8>(v2055)
  t425 = extract<63:56>(v2057)
  t426 = extract<55:48>(v2057)
  t427 = extract<47:40>(v2057)
  t428 = extract<39:32>(v2057)
  t429 = extract<31:24>(v2057)
  t430 = extract<23:16>(v2057)
  t431 = extract<15:8>(v2057)
  t432 = extract<63:56>(v2403)
  t433 = extract<55:48>(v2403)
  t434 = extract<47:40>(v2403)
  t435 = extract<39:32>(v2403)
  t436 = extract<31:24>(v2403)
  t437 = extract<23:16>(v2403)
  t438 = extract<15:8>(v2403)
  t439 = extract<63:56>(v2059)
  t440 = extract<55:48>(v2059)
  t441 = extract<47:40>(v2059)
  t442 = extract<39:32>(v2059)
  t443 = extract<31:24>(v2059)
  t444 = extract<23:16>(v2059)
  t445 = extract<15:8>(v2059)
  t446 = extract<63:56>(v2049)
  t447 = extract<55:48>(v2049)
  t448 = extract<47:40>(v2049)
  t449 = extract<39:32>(v2049)
  t450 = extract<31:24>(v2049)
  t451 = extract<23:16>(v2049)
  t452 = extract<15:8>(v2049)
  t453 = extract<63:56>(v2912)
  t454 = extract<55:48>(v2912)
  t455 = extract<47:40>(v2912)
  t456 = extract<39:32>(v2912)
  t457 = extract<31:24>(v2912)
  t458 = extract<23:16>(v2912)
  t459 = extract<15:8>(v2912)
  t460 = extract<63:56>(v3019)
  t461 = extract<55:48>(v3019)
  t462 = extract<47:40>(v3019)
  t463 = extract<39:32>(v3019)
  t464 = extract<31:24>(v3019)
  t465 = extract<23:16>(v3019)
  t466 = extract<15:8>(v3019)
  t467 = extract<63:56>(v3045)
  t468 = extract<55:48>(v3045)
  t469 = extract<47:40>(v3045)
  t470 = extract<39:32>(v3045)
  t471 = extract<31:24>(v3045)
  t472 = extract<23:16>(v3045)
  t473 = extract<15:8>(v3045)
  t474 = extract<63:56>(v3099)
  t475 = extract<55:48>(v3099)
  t476 = extract<47:40>(v3099)
  t477 = extract<39:32>(v3099)
  t478 = extract<31:24>(v3099)
  t479 = extract<23:16>(v3099)
  t480 = extract<15:8>(v3099)
  t481 = extract<63:56>(v3125)
  t482 = extract<55:48>(v3125)
  t483 = extract<47:40>(v3125)
  t484 = extract<39:32>(v3125)
  t485 = extract<31:24>(v3125)
  t486 = extract<23:16>(v3125)
  t487 = extract<15:8>(v3125)
  t488 = extract<63:56>(v3138)
  t489 = extract<55:48>(v3138)
  t490 = extract<47:40>(v3138)
  t491 = extract<39:32>(v3138)
  t492 = extract<31:24>(v3138)
  t493 = extract<23:16>(v3138)
  t494 = extract<15:8>(v3138)
  t495 = extract<63:56>(v3151)
  t496 = extract<55:48>(v3151)
  t497 = extract<47:40>(v3151)
  t498 = extract<39:32>(v3151)
  t499 = extract<31:24>(v3151)
  t500 = extract<23:16>(v3151)
  t501 = extract<15:8>(v3151)
  t502 = extract<63:56>(v3164)
  t503 = extract<55:48>(v3164)
  t504 = extract<47:40>(v3164)
  t505 = extract<39:32>(v3164)
  t506 = extract<31:24>(v3164)
  t507 = extract<23:16>(v3164)
  t508 = extract<15:8>(v3164)
  t509 = extract<63:56>(v3177)
  t510 = extract<55:48>(v3177)
  t511 = extract<47:40>(v3177)
  t512 = extract<39:32>(v3177)
  t513 = extract<31:24>(v3177)
  t514 = extract<23:16>(v3177)
  t515 = extract<15:8>(v3177)
  t516 = extract<63:56>(v3216)
  t517 = extract<55:48>(v3216)
  t518 = extract<47:40>(v3216)
  t519 = extract<39:32>(v3216)
  t520 = extract<31:24>(v3216)
  t521 = extract<23:16>(v3216)
  t522 = extract<15:8>(v3216)
  t523 = extract<63:56>(v3084)
  t524 = extract<55:48>(v3084)
  t525 = extract<47:40>(v3084)
  t526 = extract<39:32>(v3084)
  t527 = extract<31:24>(v3084)
  t528 = extract<23:16>(v3084)
  t529 = extract<15:8>(v3084)
  t530 = extract<63:56>(v4065)
  t531 = extract<55:48>(v4065)
  t532 = extract<47:40>(v4065)
  t533 = extract<39:32>(v4065)
  t534 = extract<31:24>(v4065)
  t535 = extract<23:16>(v4065)
  t536 = extract<15:8>(v4065)
  t537 = extract<63:56>(v3490)
  t538 = extract<55:48>(v3490)
  t539 = extract<47:40>(v3490)
  t540 = extract<39:32>(v3490)
  t541 = extract<31:24>(v3490)
  t542 = extract<23:16>(v3490)
  t543 = extract<15:8>(v3490)
  t544 = (extract<31:0>(v5098) & 0x1)
  t545 = extract<63:56>(v5101)
  t546 = extract<55:48>(v5101)
  t547 = extract<47:40>(v5101)
  t548 = extract<39:32>(v5101)
  t549 = extract<31:24>(v5100)
  t550 = extract<23:16>(v5100)
  t551 = extract<15:8>(v5100)
  t552 = extract<63:56>(v5172)
  t553 = extract<55:48>(v5172)
  t554 = extract<47:40>(v5172)
  t555 = extract<39:32>(v5172)
  t556 = extract<31:24>(v5172)
  t557 = extract<23:16>(v5172)
  t558 = extract<15:8>(v5172)
  t559 = extract<63:56>(v5635)
  t560 = extract<55:48>(v5635)
  t561 = extract<47:40>(v5635)
  t562 = extract<39:32>(v5635)
  t563 = extract<31:24>(v5635)
  t564 = extract<23:16>(v5635)
  t565 = extract<15:8>(v5635)
  t566 = extract<63:56>(v5266)
  t567 = extract<55:48>(v5266)
  t568 = extract<47:40>(v5266)
  t569 = extract<39:32>(v5266)
  t570 = extract<31:24>(v5266)
  t571 = extract<23:16>(v5266)
  t572 = extract<15:8>(v5266)
  t573 = (v5863 - v5870)
  t574 = extract<63:56>(v5944)
  t575 = extract<55:48>(v5944)
  t576 = extract<47:40>(v5944)
  t577 = extract<39:32>(v5944)
  t578 = extract<31:24>(v5944)
  t579 = extract<23:16>(v5944)
  t580 = extract<15:8>(v5944)
  t581 = (v5970 - v5977)
  t582 = ((v5985 == 1) ? 0x1 : 0x0)
  t583 = extract<63:56>(v6037)
  t584 = extract<55:48>(v6037)
  t585 = extract<47:40>(v6037)
  t586 = extract<39:32>(v6037)
  t587 = extract<31:24>(v6037)
  t588 = extract<23:16>(v6037)
  t589 = extract<15:8>(v6037)
  t590 = extract<31:0>(v5887)
  t591 = (v6097 - v6104)
  t592 = extract<31:0>(v6121)
  t593 = ((v6119 == 1) ? 0x1 : 0x0)
  t594 = extract<63:56>(v6283)
  t595 = extract<55:48>(v6283)
  t596 = extract<47:40>(v6283)
  t597 = extract<39:32>(v6283)
  t598 = extract<31:24>(v6283)
  t599 = extract<23:16>(v6283)
  t600 = extract<15:8>(v6283)
  t601 = extract<31:0>(v6322)
  t602 = (v6324 & 0x4b6be90)
  t603 = (v6327 + v6327)
  t604 = extract<31:0>((v6322 + v6320))
  t605 = (v6344 & 0x1fffffff)
  t606 = -(v6335)
  t607 = extract<31:0>((v6322 + v6358))
  t608 = (v6366 + 0x4b6be90)
  t609 = (v6369 & 0x1fffffff)
  t610 = (extract<31:0>(v6397) & 0x148e10da)
  t611 = (v6349 - 0x4b6be90)
  t612 = (v6378 - v6349)
  t613 = (extract<31:0>(v6388) + extract<31:0>(v6427))
  t614 = extract<31:0>((v6447 + v6455))
  t615 = (v6457 & 0x1fffffff)
  t616 = (v6457 - v6404)
  t617 = (v6470 - extract<31:0>(v6444))
  t618 = (0x1fffffff & v6479)
  t619 = (v6462 - 0x1a47086d)
  t620 = (v6446 & 0x1fffffff)
  t621 = (v6404 | extract<31:0>(v6444))
  t622 = -(v6566)
  t623 = (v6574 & 0x1fffffff)
  t624 = (v6488 - v6462)
  t625 = (((((((v6421 == 1) ? 0x1 : 0x0) & ((v6548 == 1) ? 0x1 : 0x0)) | ((v6535 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6512)) - (((((~(v6601) & ~(v6605)) == 1) ? 0x1 : 0x0) | ((((~(v6438) & ~(v6442)) == 1) ? 0x1 : 0x0) & ((v6588 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6519) & 0x1f))) + 0x2f)
  t626 = zext<?>(v6657)
  t627 = extract<63:56>(v6675)
  t628 = extract<55:48>(v6675)
  t629 = extract<47:40>(v6675)
  t630 = extract<39:32>(v6675)
  t631 = extract<31:24>(v6675)
  t632 = extract<23:16>(v6675)
  t633 = extract<15:8>(v6675)
  t634 = extract<31:0>(v6718)
  t635 = (v6720 & 0xfffff)
  t636 = (v6723 << 0x7)
  t637 = (extract<31:0>(v6831) & 0xfffff)
  t638 = (extract<31:0>(v6848) & 0x7f)
  t639 = (v6838 << 0x7)
  t640 = (v6863 | v6855)
  t641 = (v6764 - v6732)
  t642 = (v6871 + zext<?>(v6919))
  t643 = (v6896 - v6889)
  t644 = ((v6925 + extract<31:0>(v6910)) + zext<?>(v6936))
  t645 = (v6925 & extract<31:0>(v6910))
  t646 = extract<63:56>(v6978)
  t647 = extract<55:48>(v6978)
  t648 = extract<47:40>(v6978)
  t649 = extract<39:32>(v6978)
  t650 = extract<31:24>(v6978)
  t651 = extract<23:16>(v6978)
  t652 = extract<15:8>(v6978)
  t653 = (v6896 - v6978)
  t654 = (v6944 - zext<?>(v7007))
  t655 = (v7013 - v6970)
  t656 = extract<63:56>(v7023)
  t657 = extract<55:48>(v7023)
  t658 = extract<47:40>(v7023)
  t659 = extract<39:32>(v7023)
  t660 = extract<31:24>(v7022)
  t661 = extract<23:16>(v7022)
  t662 = extract<15:8>(v7022)
  t663 = extract<31:0>((v6998 + (v7023 * 0x2)))
  t664 = (v7042 & 0x293ec5)
  t665 = (v6903 - v7053)
  t666 = (v7022 + zext<?>(v7057))
  t667 = (v6903 - v7074)
  t668 = (v7065 - (v7045 + zext<?>(v7083)))
  t669 = (v7089 + 0x149f62)
  t670 = (extract<31:0>(v7577) & 0x1bd91162)
  t671 = (v7504 - v7497)
  t672 = (extract<31:0>(v7607) | v7584)
  t673 = (v7497 - v7634)
  t674 = extract<63:56>(v7644)
  t675 = extract<55:48>(v7644)
  t676 = extract<47:40>(v7644)
  t677 = extract<39:32>(v7644)
  t678 = extract<31:24>(v7644)
  t679 = extract<23:16>(v7644)
  t680 = extract<15:8>(v7644)
  t681 = extract<63:56>(v7324)
  t682 = extract<55:48>(v7324)
  t683 = extract<47:40>(v7324)
  t684 = extract<39:32>(v7324)
  t685 = extract<31:24>(v7324)
  t686 = extract<23:16>(v7324)
  t687 = extract<15:8>(v7324)
  t688 = (extract<31:0>(v7570) + zext<?>(v7638))
  t689 = (v7681 - v7626)
  t690 = (v7701 + 0x2dec88b1)
  t691 = extract<63:56>(v7764)
  t692 = extract<55:48>(v7764)
  t693 = extract<47:40>(v7764)
  t694 = extract<39:32>(v7764)
  t695 = extract<31:24>(v7764)
  t696 = extract<23:16>(v7764)
  t697 = extract<15:8>(v7764)
  t698 = extract<63:56>(v8098)
  t699 = extract<55:48>(v8098)
  t700 = extract<47:40>(v8098)
  t701 = extract<39:32>(v8098)
  t702 = extract<31:24>(v8098)
  t703 = extract<23:16>(v8098)
  t704 = extract<15:8>(v8098)
  t705 = extract<63:56>(v8166)
  t706 = extract<55:48>(v8166)
  t707 = extract<47:40>(v8166)
  t708 = extract<39:32>(v8166)
  t709 = extract<31:24>(v8166)
  t710 = extract<23:16>(v8166)
  t711 = extract<15:8>(v8166)
  t712 = extract<63:56>(v8200)
  t713 = extract<55:48>(v8200)
  t714 = extract<47:40>(v8200)
  t715 = extract<39:32>(v8200)
  t716 = extract<31:24>(v8200)
  t717 = extract<23:16>(v8200)
  t718 = extract<15:8>(v8200)
  t719 = extract<63:56>(v8416)
  t720 = extract<55:48>(v8416)
  t721 = extract<47:40>(v8416)
  t722 = extract<39:32>(v8416)
  t723 = extract<31:24>(v8416)
  t724 = extract<23:16>(v8416)
  t725 = extract<15:8>(v8416)
  t726 = extract<63:56>(v8505)
  t727 = extract<55:48>(v8505)
  t728 = extract<47:40>(v8505)
  t729 = extract<39:32>(v8505)
  t730 = extract<31:24>(v8505)
  t731 = extract<23:16>(v8505)
  t732 = extract<15:8>(v8505)
  t733 = extract<63:56>(v8664)
  t734 = extract<55:48>(v8664)
  t735 = extract<47:40>(v8664)
  t736 = extract<39:32>(v8664)
  t737 = extract<31:24>(v8664)
  t738 = extract<23:16>(v8664)
  t739 = extract<15:8>(v8664)
  t740 = extract<63:56>(v8697)
  t741 = extract<55:48>(v8697)
  t742 = extract<47:40>(v8697)
  t743 = extract<39:32>(v8697)
  t744 = extract<31:24>(v8697)
  t745 = extract<23:16>(v8697)
  t746 = extract<15:8>(v8697)
  t747 = extract<63:56>(v8732)
  t748 = extract<55:48>(v8732)
  t749 = extract<47:40>(v8732)
  t750 = extract<39:32>(v8732)
  t751 = extract<31:24>(v8732)
  t752 = extract<23:16>(v8732)
  t753 = extract<15:8>(v8732)
  t754 = extract<63:56>(v8765)
  t755 = extract<55:48>(v8765)
  t756 = extract<47:40>(v8765)
  t757 = extract<39:32>(v8765)
  t758 = extract<31:24>(v8765)
  t759 = extract<23:16>(v8765)
  t760 = extract<15:8>(v8765)
  t761 = extract<63:56>(v8886)
  t762 = extract<55:48>(v8886)
  t763 = extract<47:40>(v8886)
  t764 = extract<39:32>(v8886)
  t765 = extract<31:24>(v8886)
  t766 = extract<23:16>(v8886)
  t767 = extract<15:8>(v8886)
  t768 = extract<63:56>(v9254)
  t769 = extract<55:48>(v9254)
  t770 = extract<47:40>(v9254)
  t771 = extract<39:32>(v9254)
  t772 = extract<31:24>(v9254)
  t773 = extract<23:16>(v9254)
  t774 = extract<15:8>(v9254)
  t775 = extract<63:56>(v9361)
  t776 = extract<55:48>(v9361)
  t777 = extract<47:40>(v9361)
  t778 = extract<39:32>(v9361)
  t779 = extract<31:24>(v9361)
  t780 = extract<23:16>(v9361)
  t781 = extract<15:8>(v9361)
  t782 = extract<63:56>(v9596)
  t783 = extract<55:48>(v9596)
  t784 = extract<47:40>(v9596)
  t785 = extract<39:32>(v9596)
  t786 = extract<31:24>(v9596)
  t787 = extract<23:16>(v9596)
  t788 = extract<15:8>(v9596)
  t789 = extract<63:56>(v9628)
  t790 = extract<55:48>(v9628)
  t791 = extract<47:40>(v9628)
  t792 = extract<39:32>(v9628)
  t793 = extract<31:24>(v9628)
  t794 = extract<23:16>(v9628)
  t795 = extract<15:8>(v9628)
  t796 = extract<63:56>(v9626)
  t797 = extract<55:48>(v9626)
  t798 = extract<47:40>(v9626)
  t799 = extract<39:32>(v9626)
  t800 = extract<31:24>(v9626)
  t801 = extract<23:16>(v9626)
  t802 = extract<15:8>(v9626)
  t803 = extract<7:0>(v9792)
  t804 = (0x2 * extract<7:0>(v9792))
  t805 = (0x3 * extract<7:0>(v9792))
  t806 = (0x4 * extract<7:0>(v9792))
  t807 = (0x5 * extract<7:0>(v9792))
  t808 = (0x6 * extract<7:0>(v9792))
  t809 = (0x7 * extract<7:0>(v9792))
  t810 = (0x8 * extract<7:0>(v9792))
  t811 = (0x9 * extract<7:0>(v9792))
  t812 = (0xa * extract<7:0>(v9792))
  t813 = (0xb * extract<7:0>(v9792))
  t814 = (0xc * extract<7:0>(v9792))
  t815 = (0xd * extract<7:0>(v9792))
  t816 = (0xe * extract<7:0>(v9792))
  t817 = (0xf * extract<7:0>(v9792))
  t818 = (0x10 * extract<7:0>(v9792))
  t819 = (0x11 * extract<7:0>(v9792))
  t820 = (0x12 * extract<7:0>(v9792))
  t821 = (0x13 * extract<7:0>(v9792))
  t822 = (0x14 * extract<7:0>(v9792))
  t823 = (0x15 * extract<7:0>(v9792))
  t824 = (0x16 * extract<7:0>(v9792))
  t825 = (0x17 * extract<7:0>(v9792))
  t826 = (0x18 * extract<7:0>(v9792))
  t827 = (0x19 * extract<7:0>(v9792))
  t828 = (0x1a * extract<7:0>(v9792))
  t829 = (0x1b * extract<7:0>(v9792))
  t830 = (0x1c * extract<7:0>(v9792))
  t831 = (0x1d * extract<7:0>(v9792))
  t832 = (0x1e * extract<7:0>(v9792))
  t833 = (0x1f * extract<7:0>(v9792))
  t834 = (0x20 * extract<7:0>(v9792))
  t835 = (0x21 * extract<7:0>(v9792))
  t836 = (0x22 * extract<7:0>(v9792))
  t837 = (0x23 * extract<7:0>(v9792))
  t838 = (0x24 * extract<7:0>(v9792))
  t839 = (0x25 * extract<7:0>(v9792))
  t840 = (0x26 * extract<7:0>(v9792))
  t841 = (0x27 * extract<7:0>(v9792))
  t842 = (0x28 * extract<7:0>(v9792))
  t843 = (0x29 * extract<7:0>(v9792))
  t844 = (0x2a * extract<7:0>(v9792))
  t845 = (0x2b * extract<7:0>(v9792))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f293b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e01a37: mov rbp, rsp
    rbp = v2770;

    // 0x141e01a41: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141e01a4c: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141e01a54: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141e01a70: mov rcx, r10
    rcx = v2818;

    // 0x141e01a76: mov rdi, rcx
    rdi = v2822;

    // 0x141e01a9d: mov rdi, r8
    rdi = v2867;

    // 0x141e01abb: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x141e01adf: or r9, rdi
    r9 = v2942;

    // 0x141e01ae2: imul rdx, r9
    rdx = v2842;

    // 0x141e01b0b: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141e01b23: mov r13, qword ptr [r12 + 0x50]
    r13 = v2054;

    // 0x141e01b47: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141e01b4f: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141e01b5e: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141e01b6d: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141e01b7c: mov r14, qword ptr [r12 + 0xf8]
    r14 = v2053;

    // 0x141e01b8b: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x141e01b9a: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141e01ba9: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141e01bb8: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141e01be5: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141e01c0f: mov rdx, rcx
    rdx = v2822;

    // 0x141e01c22: imul r8, r9
    r8 = v3263;

    // 0x141e01c47: mov rdx, rcx
    rdx = v2822;

    // 0x141e01c5a: imul r8, r9
    r8 = v3325;

    // 0x141e01c7f: mov rdx, rcx
    rdx = v2822;

    // 0x141e01c92: imul r8, r9
    r8 = v3387;

    // 0x141e01cb7: mov rdx, rcx
    rdx = v2822;

    // 0x141e01cca: imul r8, r9
    r8 = v3449;

    // 0x141e01ce2: mov r12, rsi
    r12 = v3084;

    // 0x141e01cf2: mov rax, rcx
    rax = v2822;

    // 0x141e01d05: imul rdx, r9
    rdx = v3513;

    // 0x141e01d1c: mov rax, rcx
    rax = v2822;

    // 0x141e01d2f: imul rdx, r9
    rdx = v3562;

    // 0x141e01d4a: mov rax, rcx
    rax = v2822;

    // 0x141e01d5d: imul rdx, r9
    rdx = v3622;

    // 0x141e01de4: imul rcx, r9
    rcx = v3785;

    // 0x141e01dec: imul rsi, r9
    rsi = v3777;

    // 0x141e01e0e: mov r14, r11
    r14 = v2805;

    // 0x141e01e39: mov rdx, rcx
    rdx = v3881;

    // 0x141e01e3c: mov rdi, rcx
    rdi = v3881;

    // 0x141e01e3f: xor rdx, rax
    rdx = v3883;

    // 0x141e01e46: mov rcx, rdx
    rcx = v3896;

    // 0x141e01e4d: mov r11, rdx
    r11 = v3896;

    // 0x141e01e64: mov r8, rdi
    r8 = v3887;

    // 0x141e01e67: xor r8, rdx
    r8 = v3932;

    // 0x141e01e6e: mov rcx, r8
    rcx = v3943;

    // 0x141e01e75: mov r9, r8
    r9 = v3943;

    // 0x141e01eb0: mov r8, rdi
    r8 = v3887;

    // 0x141e01eb3: xor r8, rax
    r8 = v4023;

    // 0x141e01eba: mov rcx, r8
    rcx = v4034;

    // 0x141e01ec1: mov r9, r8
    r9 = v4034;

    // 0x141e01ec8: shr r9, cl
    r9 = v4049;

    // 0x141e01ed5: mov r10, qword ptr [rbp - 0x88]
    r10 = v3177;

    // 0x141e01f05: or rcx, rdx
    rcx = v4003;

    // 0x141e01f15: mov r8, rdi
    r8 = v3887;

    // 0x141e01f18: mov r15, rdi
    r15 = v3887;

    // 0x141e01f22: xor r8, rdx
    r8 = v4141;

    // 0x141e01f29: mov rcx, r8
    rcx = v4165;

    // 0x141e01f30: mov r9, r8
    r9 = v4165;

    // 0x141e01f67: imul rsi, rcx
    rsi = v3873;

    // 0x141e01f6b: mov rdi, rcx
    rdi = v4246;

    // 0x141e01fba: imul rax, r9
    rax = v4330;

    // 0x141e01fde: mov r10, qword ptr [rbp - 0x10]
    r10 = v2899;

    // 0x141e01ff9: sub rcx, rdx
    rcx = v4400;

    // 0x141e0200f: add rsi, rdx
    rsi = v4434;

    // 0x141e02012: mov r14, qword ptr [rbp - 0x20]
    r14 = v2867;

    // 0x141e0201a: add rsi, r8
    rsi = v4442;

    // 0x141e0202e: mov r13, rbx
    r13 = v2807;

    // 0x141e02051: imul rax, r9
    rax = v4505;

    // 0x141e02089: sub rcx, rdx
    rcx = v4565;

    // 0x141e020a0: add rax, rdx
    rax = v4591;

    // 0x141e020b4: add rcx, r8
    rcx = v4609;

    // 0x141e020c8: mov rdx, r15
    rdx = v4145;

    // 0x141e020cb: xor rdx, rax
    rdx = v4640;

    // 0x141e020d2: mov rcx, rdx
    rcx = v4651;

    // 0x141e020d9: mov r8, rdx
    r8 = v4651;

    // 0x141e020ed: mov rbx, r8
    rbx = v4691;

    // 0x141e02101: mov rax, r12
    rax = v3490;

    // 0x141e02104: xor rax, rdx
    rax = t1;

    // 0x141e02107: imul rax, rdx
    rax = t2;

    // 0x141e0210b: mov rcx, rax
    rcx = v4722;

    // 0x141e0210e: shr rcx, 0x3c
    rcx = t3;

    // 0x141e02112: mov r10, rax
    r10 = v4722;

    // 0x141e02115: shr r10, 0x20
    r10 = t4;

    // 0x141e02119: shr r10, cl
    r10 = t5;

    // 0x141e0211c: xor r10, rax
    r10 = t6;

    // 0x141e02129: mov r11, r12
    r11 = v3490;

    // 0x141e0212c: xor r11, r8
    r11 = t7;

    // 0x141e0212f: imul r11, r8
    r11 = t8;

    // 0x141e02133: mov rcx, r11
    rcx = v4769;

    // 0x141e02136: shr rcx, 0x3c
    rcx = t9;

    // 0x141e0213a: mov rax, r11
    rax = v4769;

    // 0x141e0213d: shr rax, 0x20
    rax = t10;

    // 0x141e02141: shr rax, cl
    rax = t11;

    // 0x141e02144: imul r10, rdx
    r10 = t12;

    // 0x141e02148: xor rax, r11
    rax = t13;

    // 0x141e0214b: imul rax, r8
    rax = t14;

    // 0x141e0215c: imul rdx, rdi
    rdx = v4815;

    // 0x141e02177: imul r11, rcx
    r11 = v4849;

    // 0x141e0217b: xor r10, rax
    r10 = t15;

    // 0x141e0218a: xor r8, r10
    r8 = t16;

    // 0x141e0218d: setne cl
    rcx = t17;

    // 0x141e021a1: mov rbx, r12
    rbx = v3490;

    // 0x141e021a4: xor rbx, r10
    rbx = t18;

    // 0x141e021a7: imul rbx, r10
    rbx = t19;

    // 0x141e021ab: mov rcx, rbx
    rcx = v4908;

    // 0x141e021ae: shr rcx, 0x3c
    rcx = t20;

    // 0x141e021b2: mov r14, rbx
    r14 = v4908;

    // 0x141e021b5: shr r14, 0x20
    r14 = t21;

    // 0x141e021b9: shr r14, cl
    r14 = t22;

    // 0x141e021bc: xor r14, rbx
    r14 = t23;

    // 0x141e021bf: imul r14, r10
    r14 = t24;

    // 0x141e021c3: xor r14, rax
    r14 = t25;

    // 0x141e021d2: xor r10, r14
    r10 = t26;

    // 0x141e021d5: setne cl
    rcx = t27;

    // 0x141e021e9: mov r14, r12
    r14 = v3490;

    // 0x141e021f0: xor r14, rbx
    r14 = t28;

    // 0x141e021f3: imul r14, rbx
    r14 = t29;

    // 0x141e021f7: mov rcx, r14
    rcx = v5006;

    // 0x141e021fa: shr rcx, 0x3c
    rcx = t30;

    // 0x141e021fe: mov r15, r14
    r15 = v5006;

    // 0x141e02201: shr r15, 0x20
    r15 = t31;

    // 0x141e02205: shr r15, cl
    r15 = t32;

    // 0x141e02208: xor r15, r14
    r15 = t33;

    // 0x141e0220b: imul r15, rbx
    r15 = t34;

    // 0x141e0220f: xor r15, rax
    r15 = t35;

    // 0x141e0221e: xor rcx, r15
    rcx = t36;

    // 0x141e02221: setne sil
    rsi = t37;

    // 0x141e0222c: or r10, r8
    r10 = t38;

    // 0x141e0222f: or r10, rcx
    r10 = t39;

    // 0x141e02237: sete cl
    rcx = t40;

    // 0x141e0223a: and ecx, r9d
    rcx = t41;

    // 0x141e0223d: mov rsi, rcx
    rsi = v5101;

    // 0x141e0224e: mov r9, r12
    r9 = v3490;

    // 0x141e02251: xor r9, r8
    r9 = t42;

    // 0x141e02254: imul r9, r8
    r9 = t43;

    // 0x141e02258: mov rcx, r9
    rcx = v5132;

    // 0x141e0225b: shr rcx, 0x3c
    rcx = t44;

    // 0x141e0225f: mov rdi, r9
    rdi = v5132;

    // 0x141e02262: shr rdi, 0x20
    rdi = t45;

    // 0x141e02266: shr rdi, cl
    rdi = t46;

    // 0x141e02269: xor rdi, r9
    rdi = t47;

    // 0x141e0226c: imul rdi, r8
    rdi = t48;

    // 0x141e02270: xor rdi, rax
    rdi = t49;

    // 0x141e0227d: mov rax, rdi
    rax = v5172;

    // 0x141e02280: sub rax, r11
    rax = t50;

    // 0x141e0228d: add rcx, rax
    rcx = t51;

    // 0x141e02290: imul rcx, rsi
    rcx = t52;

    // 0x141e02294: mov r9, rcx
    r9 = v5218;

    // 0x141e022a1: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2912;

    // 0x141e022a5: mov rdx, rsi
    rdx = v5226;

    // 0x141e022a8: xor rdx, rax
    rdx = t53;

    // 0x141e022ab: imul rdx, rax
    rdx = t54;

    // 0x141e022af: mov rcx, rdx
    rcx = v5237;

    // 0x141e022b2: shr rcx, 0x3c
    rcx = t55;

    // 0x141e022b6: mov r15, rdx
    r15 = v5237;

    // 0x141e022b9: shr r15, 0x20
    r15 = t56;

    // 0x141e022bd: shr r15, cl
    r15 = t57;

    // 0x141e022c0: add r9, r11
    r9 = t58;

    // 0x141e022c3: xor r15, rdx
    r15 = t59;

    // 0x141e022c6: imul r15, rax
    r15 = t60;

    // 0x141e022d4: mov rdx, rsi
    rdx = v5226;

    // 0x141e022d7: xor rdx, rax
    rdx = t61;

    // 0x141e022da: imul rdx, rax
    rdx = t62;

    // 0x141e022de: mov rcx, rdx
    rcx = v5296;

    // 0x141e022e1: shr rcx, 0x3c
    rcx = t63;

    // 0x141e022e5: mov r8, rdx
    r8 = v5296;

    // 0x141e022e8: shr r8, 0x20
    r8 = t64;

    // 0x141e022ec: shr r8, cl
    r8 = t65;

    // 0x141e022ef: xor r8, rdx
    r8 = t66;

    // 0x141e022f2: imul r8, rax
    r8 = t67;

    // 0x141e022f6: xor r8, r15
    r8 = t68;

    // 0x141e02303: xor rax, r8
    rax = t69;

    // 0x141e02310: mov r10, rsi
    r10 = v5226;

    // 0x141e02313: xor r10, r8
    r10 = t70;

    // 0x141e02316: imul r10, r8
    r10 = t71;

    // 0x141e0231a: mov rcx, r10
    rcx = v5363;

    // 0x141e0231d: shr rcx, 0x3c
    rcx = t72;

    // 0x141e02321: mov rdx, r10
    rdx = v5363;

    // 0x141e02324: shr rdx, 0x20
    rdx = t73;

    // 0x141e02328: shr rdx, cl
    rdx = t74;

    // 0x141e0232b: xor rdx, r10
    rdx = t75;

    // 0x141e0232e: imul rdx, r8
    rdx = t76;

    // 0x141e02332: xor rdx, r15
    rdx = t77;

    // 0x141e0233f: mov r10, rsi
    r10 = v5226;

    // 0x141e02342: mov rdi, rsi
    rdi = v5226;

    // 0x141e02345: xor r10, r8
    r10 = t78;

    // 0x141e02348: imul r10, r8
    r10 = t79;

    // 0x141e0234c: mov rcx, r10
    rcx = v5423;

    // 0x141e0234f: shr rcx, 0x3c
    rcx = t80;

    // 0x141e02353: mov r11, r10
    r11 = v5423;

    // 0x141e02356: shr r11, 0x20
    r11 = t81;

    // 0x141e0235a: shr r11, cl
    r11 = t82;

    // 0x141e02367: xor rcx, rdx
    rcx = t83;

    // 0x141e0236a: or rcx, rax
    rcx = t84;

    // 0x141e0236d: xor r11, r10
    r11 = t85;

    // 0x141e02370: imul r11, r8
    r11 = t86;

    // 0x141e02374: xor r11, r15
    r11 = t87;

    // 0x141e02381: xor rax, r11
    rax = t88;

    // 0x141e02384: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2899;

    // 0x141e0239b: sub r8, r9
    r8 = t89;

    // 0x141e023a9: mov r10, r8
    r10 = v5540;

    // 0x141e023ae: or rax, rcx
    rax = t90;

    // 0x141e023b1: sete dl
    rdx = t91;

    // 0x141e023b4: mov r8, rdx
    r8 = v5560;

    // 0x141e023c1: mov rdx, rdi
    rdx = v5414;

    // 0x141e023c4: xor rdx, rax
    rdx = t92;

    // 0x141e023c7: imul rdx, rax
    rdx = t93;

    // 0x141e023cb: mov rcx, rdx
    rcx = v5575;

    // 0x141e023ce: shr rcx, 0x3c
    rcx = t94;

    // 0x141e023d2: mov rdi, rdx
    rdi = v5575;

    // 0x141e023d5: shr rdi, 0x20
    rdi = t95;

    // 0x141e023d9: shr rdi, cl
    rdi = t96;

    // 0x141e023df: mov rsi, r8
    rsi = v5604;

    // 0x141e023e6: xor rdi, rdx
    rdi = t97;

    // 0x141e023e9: imul rdi, rax
    rdi = t98;

    // 0x141e023ed: xor rdi, r15
    rdi = t99;

    // 0x141e023f7: mov rax, rdi
    rax = v5635;

    // 0x141e023fa: sub rax, r9
    rax = t100;

    // 0x141e023fd: mov rdi, r9
    rdi = v5266;

    // 0x141e02407: sub rax, r10
    rax = v5655;

    // 0x141e0240a: mov r14, r10
    r14 = v5544;

    // 0x141e0241b: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3177;

    // 0x141e02422: mov r10, rbx
    r10 = v5699;

    // 0x141e02425: xor r10, rdx
    r10 = t101;

    // 0x141e02428: imul r10, rdx
    r10 = t102;

    // 0x141e0242c: mov rcx, r10
    rcx = v5710;

    // 0x141e0242f: shr rcx, 0x3c
    rcx = t103;

    // 0x141e02433: mov r8, r10
    r8 = v5710;

    // 0x141e02436: shr r8, 0x20
    r8 = t104;

    // 0x141e0243a: shr r8, cl
    r8 = t105;

    // 0x141e02447: add r9, rax
    r9 = t106;

    // 0x141e0244a: xor r8, r10
    r8 = t107;

    // 0x141e0244d: imul r8, rdx
    r8 = t108;

    // 0x141e0245b: mov r10, rbx
    r10 = v5699;

    // 0x141e0245e: xor r10, rdx
    r10 = t109;

    // 0x141e02461: imul r10, rdx
    r10 = t110;

    // 0x141e02465: mov rcx, r10
    rcx = v5771;

    // 0x141e02468: shr rcx, 0x3c
    rcx = t111;

    // 0x141e0246c: mov rax, r10
    rax = v5771;

    // 0x141e0246f: shr rax, 0x20
    rax = t112;

    // 0x141e02473: shr rax, cl
    rax = t113;

    // 0x141e02476: xor rax, r10
    rax = t114;

    // 0x141e02479: imul rax, rdx
    rax = t115;

    // 0x141e02484: mov r11, qword ptr [rbp - 0x20]
    r11 = v2867;

    // 0x141e0248f: add r13, rdi
    r13 = v5663;

    // 0x141e0249c: sub rdi, r13
    rdi = t116;

    // 0x141e024ad: xor r8, rax
    r8 = t117;

    // 0x141e024c0: sete r12b
    r12 = t118;

    // 0x141e024d2: mov r10, rbx
    r10 = v5699;

    // 0x141e024d5: mov rsi, rbx
    rsi = v5699;

    // 0x141e024d8: xor r10, r8
    r10 = t119;

    // 0x141e024db: imul r10, r8
    r10 = t120;

    // 0x141e024df: mov rcx, r10
    rcx = v5913;

    // 0x141e024e2: shr rcx, 0x3c
    rcx = t121;

    // 0x141e024e6: mov rbx, r10
    rbx = v5913;

    // 0x141e024e9: shr rbx, 0x20
    rbx = t122;

    // 0x141e024ed: shr rbx, cl
    rbx = t123;

    // 0x141e024fa: mov r14, qword ptr [rbp - 0xf0]
    r14 = v3151;

    // 0x141e02501: mov r15, qword ptr [rbp - 0x28]
    r15 = v3582;

    // 0x141e02509: xor rbx, r10
    rbx = t124;

    // 0x141e0250c: imul rbx, r8
    rbx = t125;

    // 0x141e02510: xor rbx, rax
    rbx = t126;

    // 0x141e02520: sete dl
    rdx = t127;

    // 0x141e02530: mov r10, rsi
    r10 = v5904;

    // 0x141e02533: mov r15, rsi
    r15 = v5904;

    // 0x141e02536: xor r10, r8
    r10 = t128;

    // 0x141e02539: imul r10, r8
    r10 = t129;

    // 0x141e0253d: mov rcx, r10
    rcx = v6006;

    // 0x141e02540: shr rcx, 0x3c
    rcx = t130;

    // 0x141e02544: mov r14, r10
    r14 = v6006;

    // 0x141e02547: shr r14, 0x20
    r14 = t131;

    // 0x141e0254b: shr r14, cl
    r14 = t132;

    // 0x141e02558: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3164;

    // 0x141e0255f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3642;

    // 0x141e02567: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3701;

    // 0x141e0256e: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3731;

    // 0x141e02572: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3793;

    // 0x141e0257a: xor r14, r10
    r14 = t133;

    // 0x141e0257d: imul r14, r8
    r14 = t134;

    // 0x141e02581: mov esi, r12d
    rsi = t135;

    // 0x141e02584: and sil, dl
    rsi = t136;

    // 0x141e02587: and sil, r11b
    rsi = t137;

    // 0x141e0258a: xor r14, rax
    r14 = t138;

    // 0x141e0259c: sete dl
    rdx = t139;

    // 0x141e0259f: mov ebx, edx
    rbx = t140;

    // 0x141e025b1: mov r10, r15
    r10 = v5997;

    // 0x141e025b4: xor r10, r8
    r10 = t141;

    // 0x141e025b7: imul r10, r8
    r10 = t142;

    // 0x141e025bb: mov rcx, r10
    rcx = v6144;

    // 0x141e025be: shr rcx, 0x3c
    rcx = t143;

    // 0x141e025c2: mov r14, r10
    r14 = v6144;

    // 0x141e025c5: shr r14, 0x20
    r14 = t144;

    // 0x141e025c9: shr r14, cl
    r14 = t145;

    // 0x141e025cc: xor r14, r10
    r14 = t146;

    // 0x141e025cf: imul r14, r8
    r14 = t147;

    // 0x141e025d3: xor r14, rax
    r14 = t148;

    // 0x141e025d6: sub r14, qword ptr [rbp - 0x110]
    r14 = t149;

    // 0x141e025dd: sub r14, qword ptr [rbp - 0x50]
    r14 = v6191;

    // 0x141e025e1: sub r14, r9
    r14 = v6199;

    // 0x141e025e4: sub r14, rdi
    r14 = v6207;

    // 0x141e025f1: add rax, r14
    rax = t150;

    // 0x141e025f4: add r13, qword ptr [rbp - 0x108]
    r13 = t151;

    // 0x141e025fb: add r13, rdi
    r13 = v6233;

    // 0x141e02608: add rcx, r13
    rcx = t152;

    // 0x141e02619: add rcx, rax
    rcx = v6251;

    // 0x141e02620: mov r13, qword ptr [rbp - 0x18]
    r13 = v2912;

    // 0x141e02624: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3125;

    // 0x141e0262b: sub r13, rbx
    r13 = t153;

    // 0x141e0262e: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4246;

    // 0x141e02635: imul r8, r13
    r8 = v6306;

    // 0x141e0263f: mov r12, qword ptr [rbp - 0x70]
    r12 = v3490;

    // 0x141e02643: mov eax, r12d
    rax = t154;

    // 0x141e02646: and eax, r9d
    rax = t155;

    // 0x141e02649: add eax, eax
    rax = t156;

    // 0x141e0264b: lea r11d, [r12 + r9]
    r11 = t157;

    // 0x141e02654: and r11d, edi
    r11 = t158;

    // 0x141e02657: neg eax
    rax = t159;

    // 0x141e02659: lea ecx, [r12 + rax]
    rcx = t160;

    // 0x141e0265d: add ecx, 0x4b6be90
    rcx = t161;

    // 0x141e02663: and ecx, edi
    rcx = t162;

    // 0x141e02665: mov r10, r12
    r10 = v6322;

    // 0x141e02668: shr r10, 0x1d
    r10 = t163;

    // 0x141e0266c: mov rsi, r12
    rsi = v6322;

    // 0x141e0266f: shr rsi, 0x1c
    rsi = t164;

    // 0x141e02673: and esi, 0x148e10da
    rsi = t165;

    // 0x141e0267e: setb dl
    rdx = t166;

    // 0x141e02687: seta r9b
    r9 = t167;

    // 0x141e0268b: add r10d, edx
    r10 = t168;

    // 0x141e02694: lea r14d, [r10 + r15]
    r14 = t169;

    // 0x141e02698: mov r11d, r14d
    r11 = t169;

    // 0x141e0269b: and r11d, edi
    r11 = t170;

    // 0x141e0269e: sub r14d, esi
    r14 = t171;

    // 0x141e026a1: sub r14d, r9d
    r14 = t172;

    // 0x141e026a4: and edi, r14d
    rdi = t173;

    // 0x141e026a7: shl r14, 0x1d
    r14 = t174;

    // 0x141e026ab: or rcx, r14
    rcx = t175;

    // 0x141e026ae: mov rax, r12
    rax = v6322;

    // 0x141e026b1: shr rax, 0x3a
    rax = t176;

    // 0x141e026b5: shr r12, 0x39
    r12 = t177;

    // 0x141e026b9: and r12b, 0x1f
    r12 = t178;

    // 0x141e026c0: setb r15b
    r15 = t179;

    // 0x141e026cb: sete r10b
    r10 = t180;

    // 0x141e026cf: and dl, r10b
    rdx = t181;

    // 0x141e026d2: or dl, r15b
    rdx = t182;

    // 0x141e026d5: or esi, r9d
    rsi = t183;

    // 0x141e026d8: neg esi
    rsi = t184;

    // 0x141e026e0: sete sil
    rsi = t185;

    // 0x141e026e4: and r9b, sil
    r9 = t186;

    // 0x141e026ea: seta sil
    rsi = t187;

    // 0x141e026ee: or sil, r9b
    rsi = t188;

    // 0x141e026f1: add sil, r12b
    rsi = t189;

    // 0x141e026f4: add dl, al
    rdx = t190;

    // 0x141e02700: and r11, rcx
    r11 = t191;

    // 0x141e02703: sub dl, sil
    rdx = t192;

    // 0x141e02706: add dl, 0x2f
    rdx = t193;

    // 0x141e02709: movzx eax, dl
    rax = t194;

    // 0x141e0270c: shl rax, 0x3a
    rax = t195;

    // 0x141e02710: or r11, rax
    r11 = t196;

    // 0x141e02713: lea rax, [r8 + rbx]
    rax = t197;

    // 0x141e0271b: sub r11, rax
    r11 = t198;

    // 0x141e0271e: imul r11, qword ptr [rbp - 0x48]
    r11 = v6688;

    // 0x141e02723: add r8, r11
    r8 = t199;

    // 0x141e02726: sub r13, r8
    r13 = t200;

    // 0x141e0272e: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3099;

    // 0x141e02735: mov edx, ecx
    rdx = t201;

    // 0x141e02737: and edx, esi
    rdx = t202;

    // 0x141e02739: shl edx, 7
    rdx = t203;

    // 0x141e0273c: mov rax, rcx
    rax = v6718;

    // 0x141e0273f: shl rax, 7
    rax = t204;

    // 0x141e02743: and rax, 0xfffffffff8000000
    rax = t205;

    // 0x141e02749: or rax, rdx
    rax = t206;

    // 0x141e02756: and rdi, rax
    rdi = t207;

    // 0x141e02759: mov r15, qword ptr [rbp - 0x18]
    r15 = v2912;

    // 0x141e0275d: lea r9, [rax + r15]
    r9 = t208;

    // 0x141e02761: and rax, r15
    rax = t209;

    // 0x141e02764: mov rbx, r9
    rbx = v6773;

    // 0x141e02767: sub r9, rax
    r9 = t210;

    // 0x141e02774: and r10, r9
    r10 = t211;

    // 0x141e02777: add r10, r10
    r10 = t212;

    // 0x141e02784: add r8, r9
    r8 = t213;

    // 0x141e02787: mov rax, r8
    rax = v6811;

    // 0x141e0278a: sub r8, r10
    r8 = t214;

    // 0x141e0278d: mov r14, rcx
    r14 = v6718;

    // 0x141e02790: shr r14, 0x28
    r14 = t215;

    // 0x141e02794: and r14d, esi
    r14 = t216;

    // 0x141e02797: mov rsi, rcx
    rsi = v6718;

    // 0x141e0279a: shr rsi, 0x21
    rsi = t217;

    // 0x141e0279e: and esi, 0x7f
    rsi = t218;

    // 0x141e027a1: shl r14d, 7
    r14 = t219;

    // 0x141e027a5: or r14d, esi
    r14 = t220;

    // 0x141e027a8: mov rsi, r13
    rsi = v6708;

    // 0x141e027ab: imul rsi, qword ptr [rbp - 0x40]
    rsi = t221;

    // 0x141e027ba: mov r10, r15
    r10 = v6771;

    // 0x141e027bd: and r10, r12
    r10 = t222;

    // 0x141e027c0: and rbx, r12
    rbx = t223;

    // 0x141e027c3: and rax, r12
    rax = t224;

    // 0x141e027c6: shr r15, 0x28
    r15 = t225;

    // 0x141e027cd: adc r14d, 0
    r14 = t226;

    // 0x141e027d4: mov r10d, r14d
    r10 = t226;

    // 0x141e027d7: adc r10d, r15d
    r10 = t227;

    // 0x141e027e4: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3701;

    // 0x141e027eb: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3812;

    // 0x141e027f3: and r14d, r15d
    r14 = t228;

    // 0x141e027f6: and r9, r12
    r9 = t229;

    // 0x141e027fd: mov rdx, r9
    rdx = v6978;

    // 0x141e02800: shr rdx, 0x27
    rdx = t230;

    // 0x141e02807: sbb r10d, 0
    r10 = t231;

    // 0x141e0280b: sub r10d, r14d
    r10 = t232;

    // 0x141e02812: lea edx, [rdx + r10*2]
    rdx = t233;

    // 0x141e02816: and edx, 0x293ec5
    rdx = t234;

    // 0x141e02829: mov edi, r10d
    rdi = t232;

    // 0x141e0282c: adc edi, 0
    rdi = t235;

    // 0x141e0282f: and r8, r12
    r8 = t236;

    // 0x141e02835: sbb edi, edx
    rdi = t237;

    // 0x141e02837: add edi, 0x149f62
    rdi = t238;

    // 0x141e0283d: shl rdi, 0x28
    rdi = t239;

    // 0x141e02841: lea rax, [r11 + rsi]
    rax = t240;

    // 0x141e02845: sub r8, rax
    r8 = t241;

    // 0x141e02848: mov r10, qword ptr [rbp - 0x50]
    r10 = v6675;

    // 0x141e0284c: sub r8, r10
    r8 = t242;

    // 0x141e0284f: add r8, rdi
    r8 = t243;

    // 0x141e02852: mov r15, qword ptr [rbp - 0x80]
    r15 = v5527;

    // 0x141e0285a: sub r13, rsi
    r13 = t244;

    // 0x141e0285d: sub r13, r8
    r13 = v7148;

    // 0x141e0286a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4477;

    // 0x141e02889: add rax, r10
    rax = t245;

    // 0x141e0288e: mov r9, rcx
    r9 = v7166;

    // 0x141e0289f: sub rdx, r10
    rdx = t246;

    // 0x141e028a2: sub rdx, r11
    rdx = t247;

    // 0x141e028a5: sub rdx, rsi
    rdx = t248;

    // 0x141e028a8: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5604;

    // 0x141e028b0: sub rdx, r13
    rdx = v7254;

    // 0x141e028b3: sub rdx, r8
    rdx = v7268;

    // 0x141e028b6: add r8, rax
    r8 = v7204;

    // 0x141e028b9: add r8, r13
    r8 = v7284;

    // 0x141e028bc: mov rax, qword ptr [rbp - 0x28]
    rax = v6261;

    // 0x141e028c0: or rax, qword ptr [rbp - 0xb8]
    rax = v5846;

    // 0x141e028cf: add r8, rdx
    r8 = v7292;

    // 0x141e028d2: mov eax, dword ptr [rbp - 0xac]
    rax = t249;

    // 0x141e028d8: and al, byte ptr [rbp - 1]
    rax = t250;

    // 0x141e028db: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2867;

    // 0x141e028df: and al, cl
    rax = t251;

    // 0x141e028e4: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5887;

    // 0x141e028f1: mov rcx, qword ptr [rbp - 0x160]
    rcx = v2993;

    // 0x141e028f8: mov rax, rcx
    rax = v7378;

    // 0x141e028ff: mov r10, rdx
    r10 = v7371;

    // 0x141e02921: mov r9, rax
    r9 = v7407;

    // 0x141e02924: mov rax, qword ptr [rbp - 0x168]
    rax = v3006;

    // 0x141e02933: add rbx, rdx
    rbx = v7408;

    // 0x141e02936: add rbx, rdi
    rbx = v7401;

    // 0x141e02939: add r9, rcx
    r9 = v7378;

    // 0x141e02949: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3490;

    // 0x141e0294d: mov rax, rcx
    rax = v7458;

    // 0x141e02950: and rax, rdx
    rax = t252;

    // 0x141e02953: add rax, rax
    rax = t253;

    // 0x141e02956: add rdx, rcx
    rdx = t254;

    // 0x141e02959: mov r14, rdx
    r14 = v7477;

    // 0x141e0295c: sub rdx, rax
    rdx = t255;

    // 0x141e02969: and r14, rax
    r14 = t256;

    // 0x141e0296c: and rdx, rax
    rdx = t257;

    // 0x141e0296f: mov r12, qword ptr [rbp - 0x100]
    r12 = v3019;

    // 0x141e02976: mov r10, qword ptr [rbp - 0x170]
    r10 = v3045;

    // 0x141e0297d: sub r12, r10
    r12 = t258;

    // 0x141e02980: or rsi, r15
    rsi = v7142;

    // 0x141e02987: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4829;

    // 0x141e0298b: or rdi, qword ptr [rbp - 0x40]
    rdi = t259;

    // 0x141e0298f: or rdi, rsi
    rdi = v7543;

    // 0x141e02992: or rdi, qword ptr [rbp - 0xa0]
    rdi = t260;

    // 0x141e02999: imul r12, rdi
    r12 = t261;

    // 0x141e0299d: mov rax, rcx
    rax = v7458;

    // 0x141e029a0: shr rax, 0x22
    rax = t262;

    // 0x141e029a4: shr rcx, 0x21
    rcx = t263;

    // 0x141e029a8: and ecx, 0x1bd91162
    rcx = t264;

    // 0x141e029b3: seta sil
    rsi = t265;

    // 0x141e029c1: mov r13, qword ptr [rbp - 0x138]
    r13 = v4456;

    // 0x141e029c8: mov r15, qword ptr [rbp - 0x120]
    r15 = v4621;

    // 0x141e029d3: or esi, ecx
    rsi = t266;

    // 0x141e029e2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6283;

    // 0x141e029e6: mov r13, qword ptr [rbp - 0x118]
    r13 = v2673;

    // 0x141e029f9: adc eax, 0
    rax = t267;

    // 0x141e02a00: sub eax, esi
    rax = t268;

    // 0x141e02a02: add eax, 0x2dec88b1
    rax = t269;

    // 0x141e02a07: shl rax, 0x22
    rax = t270;

    // 0x141e02a0b: sub rdx, r10
    rdx = t271;

    // 0x141e02a0e: add rdx, rax
    rdx = t272;

    // 0x141e02a11: sub rdx, r12
    rdx = t273;

    // 0x141e02a14: mov r15, qword ptr [rbp - 0x18]
    r15 = v7302;

    // 0x141e02a1c: add rdx, r12
    rdx = v7564;

    // 0x141e02a1f: add rdx, r10
    rdx = t274;

    // 0x141e02a30: mov r8, qword ptr [rbp - 0x130]
    r8 = v3887;

    // 0x141e02a37: mov rdx, r8
    rdx = v7785;

    // 0x141e02a3a: xor rdx, rax
    rdx = v7783;

    // 0x141e02a41: mov rcx, rdx
    rcx = v7796;

    // 0x141e02a48: mov rsi, rdx
    rsi = v7796;

    // 0x141e02a63: mov rdx, r8
    rdx = v7785;

    // 0x141e02a66: xor rdx, rax
    rdx = v7836;

    // 0x141e02a6d: mov rcx, rdx
    rcx = v7847;

    // 0x141e02a70: mov r8, rdx
    r8 = v7847;

    // 0x141e02ab1: mov r8, qword ptr [rbp - 0x98]
    r8 = v4010;

    // 0x141e02ab8: or r8, qword ptr [rbp - 0x150]
    r8 = v4112;

    // 0x141e02abf: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4229;

    // 0x141e02ac6: or rcx, qword ptr [rbp - 0x48]
    rcx = v4829;

    // 0x141e02aca: or r8, rcx
    r8 = v7926;

    // 0x141e02ad4: mov rcx, r8
    rcx = v7933;

    // 0x141e02ad7: or rcx, qword ptr [rbp - 0x40]
    rcx = t275;

    // 0x141e02adb: mov r11, qword ptr [rbp - 0x180]
    r11 = v3032;

    // 0x141e02af4: imul rcx, r9
    rcx = t276;

    // 0x141e02b06: sub rsi, rcx
    rsi = t277;

    // 0x141e02b0c: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3216;

    // 0x141e02b13: add rdx, r9
    rdx = t278;

    // 0x141e02b16: add rdx, rsi
    rdx = t279;

    // 0x141e02b19: add r8, rsi
    r8 = t280;

    // 0x141e02b1c: add rbx, rsi
    rbx = t281;

    // 0x141e02b1f: add rcx, rax
    rcx = t282;

    // 0x141e02b27: sub r8, rdx
    r8 = v8012;

    // 0x141e02b2a: sub rbx, rdx
    rbx = v8020;

    // 0x141e02b2d: add rcx, rdx
    rcx = v8028;

    // 0x141e02b35: sub rbx, r8
    rbx = v8048;

    // 0x141e02b38: add rcx, r8
    rcx = v8056;

    // 0x141e02b45: add rax, rcx
    rax = t283;

    // 0x141e02b4c: add rax, rbx
    rax = v8086;

    // 0x141e02b53: mov rax, qword ptr [rbp - 0x128]
    rax = v5069;

    // 0x141e02b5a: or rax, qword ptr [rbp - 0x140]
    rax = t284;

    // 0x141e02b61: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4971;

    // 0x141e02b68: or rcx, rax
    rcx = t285;

    // 0x141e02b6b: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5846;

    // 0x141e02b7b: or rcx, rbx
    rcx = v8128;

    // 0x141e02b7e: mov r12, qword ptr [rbp - 0x28]
    r12 = v6261;

    // 0x141e02b82: or rcx, r12
    rcx = v8148;

    // 0x141e02b85: mov r11, qword ptr [rbp - 0x20]
    r11 = v7523;

    // 0x141e02b89: or rcx, r11
    rcx = v8157;

    // 0x141e02b9d: imul rax, rcx
    rax = t286;

    // 0x141e02bab: add rcx, rax
    rcx = t287;

    // 0x141e02bae: imul rcx, r10
    rcx = t288;

    // 0x141e02bb6: mov r10, qword ptr [rbp - 0x198]
    r10 = v3058;

    // 0x141e02bbd: mov rcx, r10
    rcx = v8215;

    // 0x141e02bc0: mov r14, qword ptr [rbp - 0x38]
    r14 = v7371;

    // 0x141e02bd2: mov rax, rcx
    rax = v8221;

    // 0x141e02be6: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3071;

    // 0x141e02bf5: add rsi, rdx
    rsi = v8230;

    // 0x141e02bf8: add rsi, r8
    rsi = v8236;

    // 0x141e02bfb: add rax, r10
    rax = v8215;

    // 0x141e02c09: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7023;

    // 0x141e02c0d: shl rdx, 0x28
    rdx = t289;

    // 0x141e02c11: add rdx, qword ptr [rbp - 0x60]
    rdx = t290;

    // 0x141e02c15: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4477;

    // 0x141e02c23: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v2942;

    // 0x141e02c2a: or r14, rax
    r14 = v8336;

    // 0x141e02c2d: or r14, r9
    r14 = v8338;

    // 0x141e02c30: or rax, rbx
    rax = v8146;

    // 0x141e02c33: mov r8, qword ptr [rbp - 0x40]
    r8 = v5101;

    // 0x141e02c37: or rax, r8
    rax = v8359;

    // 0x141e02c3a: mov r9, r11
    r9 = v8164;

    // 0x141e02c3d: or rax, r11
    rax = v8361;

    // 0x141e02c40: or rax, r12
    rax = v8370;

    // 0x141e02c43: mov rcx, r12
    rcx = v8155;

    // 0x141e02c46: mov r12, qword ptr [rbp - 0x10]
    r12 = v5604;

    // 0x141e02c4a: or rcx, r12
    rcx = v8386;

    // 0x141e02c4d: or r14, rcx
    r14 = v8345;

    // 0x141e02c50: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3490;

    // 0x141e02c54: sub rcx, rdx
    rcx = t291;

    // 0x141e02c57: imul rcx, r14
    rcx = v8404;

    // 0x141e02c5b: add rcx, rdx
    rcx = t292;

    // 0x141e02c72: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2805;

    // 0x141e02c79: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3099;

    // 0x141e02c80: sub rdx, rsi
    rdx = t293;

    // 0x141e02c83: sub rdx, rcx
    rdx = t294;

    // 0x141e02c86: mov r10, rdx
    r10 = v8456;

    // 0x141e02c93: add rdx, r10
    rdx = t295;

    // 0x141e02c96: or rdi, r15
    rdi = v7557;

    // 0x141e02c99: imul rdi, rdx
    rdi = t296;

    // 0x141e02cad: add rdx, rdi
    rdx = t297;

    // 0x141e02cb7: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3672;

    // 0x141e02cc1: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3112;

    // 0x141e02cc8: add rcx, r10
    rcx = v8526;

    // 0x141e02ccb: imul rcx, r14
    rcx = v8536;

    // 0x141e02ceb: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3125;

    // 0x141e02cf2: imul rdx, r11
    rdx = t298;

    // 0x141e02cf6: mov rbx, qword ptr [rbp - 0x98]
    rbx = v7933;

    // 0x141e02cfd: imul rbx, r11
    rbx = v8571;

    // 0x141e02d0b: mov rdi, rbx
    rdi = v8579;

    // 0x141e02d0e: imul rdi, rsi
    rdi = t299;

    // 0x141e02d12: add rdi, rdx
    rdi = t300;

    // 0x141e02d15: imul rbx, rcx
    rbx = t301;

    // 0x141e02d23: imul rcx, r11
    rcx = t302;

    // 0x141e02d27: imul r11, rsi
    r11 = t303;

    // 0x141e02d2b: add rcx, rbx
    rcx = t304;

    // 0x141e02d2e: add r11, rbx
    r11 = t305;

    // 0x141e02d31: mov rsi, r8
    rsi = v8359;

    // 0x141e02d34: imul rcx, r8
    rcx = t306;

    // 0x141e02d38: add rdi, rcx
    rdi = t307;

    // 0x141e02d3b: sub r11, rcx
    r11 = t308;

    // 0x141e02d3e: or r9, r15
    r9 = v7750;

    // 0x141e02d41: mov r8, r15
    r8 = v7750;

    // 0x141e02d48: add r11, rdi
    r11 = v8635;

    // 0x141e02d52: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v3138;

    // 0x141e02d59: sub rdx, r10
    rdx = v8683;

    // 0x141e02d5c: imul rax, rdx
    rax = t309;

    // 0x141e02d60: add rax, r10
    rax = v8693;

    // 0x141e02d74: imul rax, qword ptr [rbp - 0x90]
    rax = t310;

    // 0x141e02d86: add rcx, rax
    rcx = t311;

    // 0x141e02d89: imul rcx, qword ptr [rbp - 0xf0]
    rcx = t312;

    // 0x141e02d98: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3164;

    // 0x141e02d9f: mov rax, r10
    rax = v8747;

    // 0x141e02da2: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3019;

    // 0x141e02da9: sub rax, rcx
    rax = t313;

    // 0x141e02dac: imul rax, r14
    rax = v8753;

    // 0x141e02db0: add rax, rcx
    rax = t314;

    // 0x141e02dba: mov rcx, rsi
    rcx = v8629;

    // 0x141e02dbd: mov r15, rsi
    r15 = v8629;

    // 0x141e02dc0: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3177;

    // 0x141e02dc7: imul rcx, rsi
    rcx = t315;

    // 0x141e02dd5: imul rax, rcx
    rax = t316;

    // 0x141e02de3: imul rdx, rcx
    rdx = t317;

    // 0x141e02de7: add rax, rsi
    rax = t318;

    // 0x141e02df4: mov r11, qword ptr [rbp - 0x78]
    r11 = v4477;

    // 0x141e02dfb: sub rcx, rsi
    rcx = t319;

    // 0x141e02e08: add rsi, rcx
    rsi = t320;

    // 0x141e02e0b: add rsi, rdx
    rsi = t321;

    // 0x141e02e0e: mov rbx, qword ptr [rbp - 0x80]
    rbx = v5527;

    // 0x141e02e16: add rax, rsi
    rax = v8806;

    // 0x141e02e19: sub rdx, rsi
    rdx = v8802;

    // 0x141e02e1c: mov rcx, r8
    rcx = v8658;

    // 0x141e02e1f: or rcx, r12
    rcx = v8386;

    // 0x141e02e26: add rdx, rax
    rdx = v8857;

    // 0x141e02e30: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v3190;

    // 0x141e02e37: mov rax, r8
    rax = v8905;

    // 0x141e02e3a: mov r9, qword ptr [rbp - 0x38]
    r9 = v7371;

    // 0x141e02e5d: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v3203;

    // 0x141e02e6c: add rsi, rdx
    rsi = v8924;

    // 0x141e02e6f: add rsi, rcx
    rsi = v8917;

    // 0x141e02e72: add rax, r8
    rax = v8905;

    // 0x141e02e86: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3216;

    // 0x141e02e8d: sub r8, r10
    r8 = t322;

    // 0x141e02e9a: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4246;

    // 0x141e02ea1: imul rax, rcx
    rax = v9002;

    // 0x141e02eaf: imul rdx, rcx
    rdx = v9010;

    // 0x141e02eb3: imul rcx, r8
    rcx = v8994;

    // 0x141e02ec1: mov r12, r11
    r12 = v8816;

    // 0x141e02ec7: add r10, rcx
    r10 = t323;

    // 0x141e02eca: sub rdi, r10
    rdi = t324;

    // 0x141e02ed7: add rsi, rdi
    rsi = t325;

    // 0x141e02eda: mov r11, qword ptr [rbp - 0x48]
    r11 = v4829;

    // 0x141e02ede: imul rsi, r11
    rsi = v9049;

    // 0x141e02ee2: add rcx, rsi
    rcx = t326;

    // 0x141e02ee5: sub r8, rcx
    r8 = t327;

    // 0x141e02ee8: mov rdi, r8
    rdi = v9071;

    // 0x141e02eeb: mov r9, r8
    r9 = v9071;

    // 0x141e02eee: imul rdi, r15
    rdi = t328;

    // 0x141e02efc: mov rcx, r12
    rcx = v9022;

    // 0x141e02f02: sub r8, r10
    r8 = t329;

    // 0x141e02f05: sub r8, rsi
    r8 = t330;

    // 0x141e02f08: sub r8, rdi
    r8 = t331;

    // 0x141e02f11: mov r12, qword ptr [rbp - 0x68]
    r12 = v7185;

    // 0x141e02f22: add rcx, r8
    rcx = t332;

    // 0x141e02f29: sub r12, r10
    r12 = t333;

    // 0x141e02f2c: sub r12, rsi
    r12 = t334;

    // 0x141e02f2f: sub r12, rdi
    r12 = t335;

    // 0x141e02f32: add rdi, rcx
    rdi = v9083;

    // 0x141e02f35: sub r12, rcx
    r12 = v9176;

    // 0x141e02f38: add rsi, r10
    rsi = t336;

    // 0x141e02f3b: mov rcx, r9
    rcx = v9081;

    // 0x141e02f3e: sub rcx, rdi
    rcx = t337;

    // 0x141e02f41: add rsi, rdi
    rsi = t338;

    // 0x141e02f44: mov r8, qword ptr [rbp - 0x10]
    r8 = v5604;

    // 0x141e02f4c: sub r12, rcx
    r12 = v9192;

    // 0x141e02f4f: add rsi, rcx
    rsi = v9218;

    // 0x141e02f52: mov r10, qword ptr [rbp - 0x18]
    r10 = v7302;

    // 0x141e02f5a: add rsi, r12
    rsi = v9240;

    // 0x141e02f64: mov rdi, qword ptr [rbp - 0x188]
    rdi = v4691;

    // 0x141e02f6b: mov rsi, qword ptr [rbp - 0x178]
    rsi = v5172;

    // 0x141e02f72: sub rsi, rdi
    rsi = t339;

    // 0x141e02f7f: add rcx, rsi
    rcx = t340;

    // 0x141e02f82: imul rcx, r15
    rcx = t341;

    // 0x141e02f86: mov rsi, qword ptr [rbp - 0x158]
    rsi = v5635;

    // 0x141e02f8d: sub rsi, rdi
    rsi = t342;

    // 0x141e02f90: sub rsi, rcx
    rsi = t343;

    // 0x141e02f93: mov r9, rsi
    r9 = v9309;

    // 0x141e02fa0: add rsi, r9
    rsi = t344;

    // 0x141e02faa: add rdi, rcx
    rdi = t345;

    // 0x141e02fb7: add rcx, rdi
    rcx = t346;

    // 0x141e02fbe: mov r9, r8
    r9 = v9226;

    // 0x141e02fc1: add rcx, rsi
    rcx = v9347;

    // 0x141e02fd8: imul rcx, r11
    rcx = v9382;

    // 0x141e02fec: imul rsi, r15
    rsi = t347;

    // 0x141e02ff0: sub rdx, rsi
    rdx = t348;

    // 0x141e02ffd: add rdi, rdx
    rdi = t349;

    // 0x141e03004: sub rdx, rdi
    rdx = v9416;

    // 0x141e03011: add r8, rdx
    r8 = t350;

    // 0x141e03018: sub rdx, r8
    rdx = v9438;

    // 0x141e03025: add r9, rdx
    r9 = t351;

    // 0x141e03036: add rax, rsi
    rax = t352;

    // 0x141e03039: add rax, rdi
    rax = v9498;

    // 0x141e0303c: add rax, r8
    rax = v9506;

    // 0x141e0303f: add rax, r9
    rax = v9514;

    // 0x141e0304c: add rcx, rax
    rcx = t353;

    // 0x141e0304f: add rcx, qword ptr [rbp - 0x30]
    rcx = t354;

    // 0x141e03053: mov r12, r13
    r12 = v7646;

    // 0x141e0305d: pop rbp
    rbp = v2057;

    // 0x1403e169a: mov rsp, r12
    rsp = v9548;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7324;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7764;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8098;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8200;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8416;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8505;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8548;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8664;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8697;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8732;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8765;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8886;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9254;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0bc0: mov rsi, rdx
    rsi = v9632;

    // 0x1401b0bc3: mov rdi, rcx
    rdi = v9576;

    // 0x1401b0bd0: mov rdx, rcx
    rdx = v9576;

    // 0x1401b0bd3: imul rdx, rax
    rdx = t355;

    // 0x1401b0bd7: mov rbx, rdx
    rbx = v9706;

    // 0x1401b0bda: shr rbx, 0x20
    rbx = t356;

    // 0x1401b0bde: mov rcx, rdx
    rcx = v9706;

    // 0x1401b0be1: shr rcx, 0x3c
    rcx = t357;

    // 0x1401b0be5: shr rbx, cl
    rbx = t358;

    // 0x1401b0be8: xor rbx, rdx
    rbx = t359;

    // 0x1401b0beb: imul rbx, rax
    rbx = t360;

    // 0x1401b0bef: xor rbx, rdi
    rbx = t361;

    // 0x1401b0bfc: imul rax, rbx
    rax = t362;

    // 0x1401b0c0a: xor rcx, rdi
    rcx = t363;

    // 0x1401b0c0d: xor rcx, rax
    rcx = t364;

    // 0x1401b0c1a: imul rax, rbx
    rax = t365;

    // 0x1401b0c28: xor r8, rax
    r8 = t366;

    // 0x1401b0c35: imul rax, rbx
    rax = t367;

    // 0x1401b0c40: sub r9, rax
    r9 = t368;

    // 0x1401b0c43: xor edx, edx
    rdx = 0x0;

    // 0x1401b0c45: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t369;
    *(uint8_t*)0x7fff001fee4e = t370;
    *(uint8_t*)0x7fff001fee4d = t371;
    *(uint8_t*)0x7fff001fee4c = t372;
    *(uint8_t*)0x7fff001fee4b = t373;
    *(uint8_t*)0x7fff001fee4a = t374;
    *(uint8_t*)0x7fff001fee49 = t375;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t376;
    *(uint8_t*)0x7fff001fee76 = t377;
    *(uint8_t*)0x7fff001fee75 = t378;
    *(uint8_t*)0x7fff001fee74 = t379;
    *(uint8_t*)0x7fff001fee73 = t380;
    *(uint8_t*)0x7fff001fee72 = t381;
    *(uint8_t*)0x7fff001fee71 = t382;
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
    *(uint8_t*)0x7fff001fee97 = t383;
    *(uint8_t*)0x7fff001fee96 = t384;
    *(uint8_t*)0x7fff001fee95 = t385;
    *(uint8_t*)0x7fff001fee94 = t386;
    *(uint8_t*)0x7fff001fee93 = t387;
    *(uint8_t*)0x7fff001fee92 = t388;
    *(uint8_t*)0x7fff001fee91 = t389;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t390;
    *(uint8_t*)0x7fff001feece = t391;
    *(uint8_t*)0x7fff001feecd = t392;
    *(uint8_t*)0x7fff001feecc = t393;
    *(uint8_t*)0x7fff001feecb = t394;
    *(uint8_t*)0x7fff001feeca = t395;
    *(uint8_t*)0x7fff001feec9 = t396;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t397;
    *(uint8_t*)0x7fff001fee26 = t398;
    *(uint8_t*)0x7fff001fee25 = t399;
    *(uint8_t*)0x7fff001fee24 = t400;
    *(uint8_t*)0x7fff001fee23 = t401;
    *(uint8_t*)0x7fff001fee22 = t402;
    *(uint8_t*)0x7fff001fee21 = t403;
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
    *(uint8_t*)0x7fff001fef2f = t404;
    *(uint8_t*)0x7fff001fef2e = t405;
    *(uint8_t*)0x7fff001fef2d = t406;
    *(uint8_t*)0x7fff001fef2c = t407;
    *(uint8_t*)0x7fff001fef2b = t408;
    *(uint8_t*)0x7fff001fef2a = t409;
    *(uint8_t*)0x7fff001fef29 = t410;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t411;
    *(uint8_t*)0x7fff001fef3e = t412;
    *(uint8_t*)0x7fff001fef3d = t413;
    *(uint8_t*)0x7fff001fef3c = t414;
    *(uint8_t*)0x7fff001fef3b = t415;
    *(uint8_t*)0x7fff001fef3a = t416;
    *(uint8_t*)0x7fff001fef39 = t417;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t418;
    *(uint8_t*)0x7fff001fef46 = t419;
    *(uint8_t*)0x7fff001fef45 = t420;
    *(uint8_t*)0x7fff001fef44 = t421;
    *(uint8_t*)0x7fff001fef43 = t422;
    *(uint8_t*)0x7fff001fef42 = t423;
    *(uint8_t*)0x7fff001fef41 = t424;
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
    *(uint8_t*)0x7fff001fef67 = t425;
    *(uint8_t*)0x7fff001fef66 = t426;
    *(uint8_t*)0x7fff001fef65 = t427;
    *(uint8_t*)0x7fff001fef64 = t428;
    *(uint8_t*)0x7fff001fef63 = t429;
    *(uint8_t*)0x7fff001fef62 = t430;
    *(uint8_t*)0x7fff001fef61 = t431;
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
    *(uint8_t*)0x7fff001fef97 = t432;
    *(uint8_t*)0x7fff001fef96 = t433;
    *(uint8_t*)0x7fff001fef95 = t434;
    *(uint8_t*)0x7fff001fef94 = t435;
    *(uint8_t*)0x7fff001fef93 = t436;
    *(uint8_t*)0x7fff001fef92 = t437;
    *(uint8_t*)0x7fff001fef91 = t438;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t439;
    *(uint8_t*)0x7fff001fef9e = t440;
    *(uint8_t*)0x7fff001fef9d = t441;
    *(uint8_t*)0x7fff001fef9c = t442;
    *(uint8_t*)0x7fff001fef9b = t443;
    *(uint8_t*)0x7fff001fef9a = t444;
    *(uint8_t*)0x7fff001fef99 = t445;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t446;
    *(uint8_t*)0x7fff001fefb6 = t447;
    *(uint8_t*)0x7fff001fefb5 = t448;
    *(uint8_t*)0x7fff001fefb4 = t449;
    *(uint8_t*)0x7fff001fefb3 = t450;
    *(uint8_t*)0x7fff001fefb2 = t451;
    *(uint8_t*)0x7fff001fefb1 = t452;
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

    // 0x14038f0ff: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f294c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f295d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141e01a36: push rbp
    *(uint8_t*)0x7fff001fee37 = t425;
    *(uint8_t*)0x7fff001fee36 = t426;
    *(uint8_t*)0x7fff001fee35 = t427;
    *(uint8_t*)0x7fff001fee34 = t428;
    *(uint8_t*)0x7fff001fee33 = t429;
    *(uint8_t*)0x7fff001fee32 = t430;
    *(uint8_t*)0x7fff001fee31 = t431;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e01a45: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xb5;
    *(uint8_t*)0x7fff001fed2e = 0x20;
    *(uint8_t*)0x7fff001fed2d = 0x45;
    *(uint8_t*)0x7fff001fed2c = 0x23;
    *(uint8_t*)0x7fff001fed2b = 0xdb;
    *(uint8_t*)0x7fff001fed2a = 0x61;
    *(uint8_t*)0x7fff001fed29 = 0x85;
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x141e01a96: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xebd7690f56ea2d66;

    // 0x141e01aa0: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2867;

    // 0x141e01ab0: cmp rbx, r8
    *(bytes<0>*)<sym> = 0xf9ca40dfe1f8b40c;

    // 0x141e01ab7: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2899;

    // 0x141e01ac0: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t453;
    *(uint8_t*)0x7fff001fee1e = t454;
    *(uint8_t*)0x7fff001fee1d = t455;
    *(uint8_t*)0x7fff001fee1c = t456;
    *(uint8_t*)0x7fff001fee1b = t457;
    *(uint8_t*)0x7fff001fee1a = t458;
    *(uint8_t*)0x7fff001fee19 = t459;
    *(uint64_t*)0x7fff001fee18 = v2912;

    // 0x141e01ad1: cmp rbx, r8
    *(bytes<0>*)<sym> = 0xf9ca40dfe1f8b40b;

    // 0x141e01ad8: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v2942;

    // 0x141e01aec: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x141e01af8: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v2993;

    // 0x141e01b04: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3006;

    // 0x141e01b10: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t460;
    *(uint8_t*)0x7fff001fed36 = t461;
    *(uint8_t*)0x7fff001fed35 = t462;
    *(uint8_t*)0x7fff001fed34 = t463;
    *(uint8_t*)0x7fff001fed33 = t464;
    *(uint8_t*)0x7fff001fed32 = t465;
    *(uint8_t*)0x7fff001fed31 = t466;
    *(uint64_t*)0x7fff001fed30 = v3019;

    // 0x141e01b1c: mov qword ptr [rbp - 0x180], r15
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x60;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x4;
    *(uint64_t*)0x7fff001fecb0 = v3032;

    // 0x141e01b28: mov qword ptr [rbp - 0x170], r13
    *(uint8_t*)0x7fff001fecc7 = t467;
    *(uint8_t*)0x7fff001fecc6 = t468;
    *(uint8_t*)0x7fff001fecc5 = t469;
    *(uint8_t*)0x7fff001fecc4 = t470;
    *(uint8_t*)0x7fff001fecc3 = t471;
    *(uint8_t*)0x7fff001fecc2 = t472;
    *(uint8_t*)0x7fff001fecc1 = t473;
    *(uint64_t*)0x7fff001fecc0 = v3045;

    // 0x141e01b34: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3058;

    // 0x141e01b40: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3071;

    // 0x141e01b57: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3086;

    // 0x141e01b66: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t474;
    *(uint8_t*)0x7fff001fed6e = t475;
    *(uint8_t*)0x7fff001fed6d = t476;
    *(uint8_t*)0x7fff001fed6c = t477;
    *(uint8_t*)0x7fff001fed6b = t478;
    *(uint8_t*)0x7fff001fed6a = t479;
    *(uint8_t*)0x7fff001fed69 = t480;
    *(uint64_t*)0x7fff001fed68 = v3099;

    // 0x141e01b75: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3112;

    // 0x141e01b84: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t481;
    *(uint8_t*)0x7fff001fed76 = t482;
    *(uint8_t*)0x7fff001fed75 = t483;
    *(uint8_t*)0x7fff001fed74 = t484;
    *(uint8_t*)0x7fff001fed73 = t485;
    *(uint8_t*)0x7fff001fed72 = t486;
    *(uint8_t*)0x7fff001fed71 = t487;
    *(uint64_t*)0x7fff001fed70 = v3125;

    // 0x141e01b93: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = t488;
    *(uint8_t*)0x7fff001fec86 = t489;
    *(uint8_t*)0x7fff001fec85 = t490;
    *(uint8_t*)0x7fff001fec84 = t491;
    *(uint8_t*)0x7fff001fec83 = t492;
    *(uint8_t*)0x7fff001fec82 = t493;
    *(uint8_t*)0x7fff001fec81 = t494;
    *(uint64_t*)0x7fff001fec80 = v3138;

    // 0x141e01ba2: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t495;
    *(uint8_t*)0x7fff001fed46 = t496;
    *(uint8_t*)0x7fff001fed45 = t497;
    *(uint8_t*)0x7fff001fed44 = t498;
    *(uint8_t*)0x7fff001fed43 = t499;
    *(uint8_t*)0x7fff001fed42 = t500;
    *(uint8_t*)0x7fff001fed41 = t501;
    *(uint64_t*)0x7fff001fed40 = v3151;

    // 0x141e01bb1: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t502;
    *(uint8_t*)0x7fff001fed3e = t503;
    *(uint8_t*)0x7fff001fed3d = t504;
    *(uint8_t*)0x7fff001fed3c = t505;
    *(uint8_t*)0x7fff001fed3b = t506;
    *(uint8_t*)0x7fff001fed3a = t507;
    *(uint8_t*)0x7fff001fed39 = t508;
    *(uint64_t*)0x7fff001fed38 = v3164;

    // 0x141e01bc0: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t509;
    *(uint8_t*)0x7fff001fedae = t510;
    *(uint8_t*)0x7fff001fedad = t511;
    *(uint8_t*)0x7fff001fedac = t512;
    *(uint8_t*)0x7fff001fedab = t513;
    *(uint8_t*)0x7fff001fedaa = t514;
    *(uint8_t*)0x7fff001feda9 = t515;
    *(uint64_t*)0x7fff001feda8 = v3177;

    // 0x141e01bcf: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3190;

    // 0x141e01bde: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3203;

    // 0x141e01bed: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t516;
    *(uint8_t*)0x7fff001fed5e = t517;
    *(uint8_t*)0x7fff001fed5d = t518;
    *(uint8_t*)0x7fff001fed5c = t519;
    *(uint8_t*)0x7fff001fed5b = t520;
    *(uint8_t*)0x7fff001fed5a = t521;
    *(uint8_t*)0x7fff001fed59 = t522;
    *(uint64_t*)0x7fff001fed58 = v3216;

    // 0x141e01bfe: mov qword ptr [rdx + rax], r8
    *(uint8_t*)0x7fff001fec67 = t488;
    *(uint8_t*)0x7fff001fec66 = t489;
    *(uint8_t*)0x7fff001fec65 = t490;
    *(uint8_t*)0x7fff001fec64 = t491;
    *(uint8_t*)0x7fff001fec63 = t492;
    *(uint8_t*)0x7fff001fec62 = t493;
    *(uint8_t*)0x7fff001fec61 = t494;
    *(uint64_t*)0x7fff001fec60 = v3138;

    // 0x141e01c36: mov qword ptr [rdx + rax], r13
    *(uint8_t*)0x7fff001fec67 = t467;
    *(uint8_t*)0x7fff001fec66 = t468;
    *(uint8_t*)0x7fff001fec65 = t469;
    *(uint8_t*)0x7fff001fec64 = t470;
    *(uint8_t*)0x7fff001fec63 = t471;
    *(uint8_t*)0x7fff001fec62 = t472;
    *(uint8_t*)0x7fff001fec61 = t473;
    *(uint64_t*)0x7fff001fec60 = v3045;

    // 0x141e01c6e: mov qword ptr [rdx + rax], r14
    *(uint8_t*)0x7fff001fec67 = t481;
    *(uint8_t*)0x7fff001fec66 = t482;
    *(uint8_t*)0x7fff001fec65 = t483;
    *(uint8_t*)0x7fff001fec64 = t484;
    *(uint8_t*)0x7fff001fec63 = t485;
    *(uint8_t*)0x7fff001fec62 = t486;
    *(uint8_t*)0x7fff001fec61 = t487;
    *(uint64_t*)0x7fff001fec60 = v3125;

    // 0x141e01ca6: mov qword ptr [rdx + rax], r15
    *(uint64_t*)0x7fff001fec60 = v3032;

    // 0x141e01cde: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fec67 = t523;
    *(uint8_t*)0x7fff001fec66 = t524;
    *(uint8_t*)0x7fff001fec65 = t525;
    *(uint8_t*)0x7fff001fec64 = t526;
    *(uint8_t*)0x7fff001fec63 = t527;
    *(uint8_t*)0x7fff001fec62 = t528;
    *(uint8_t*)0x7fff001fec61 = t529;
    *(uint64_t*)0x7fff001fec60 = v3084;

    // 0x141e01d39: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3582;

    // 0x141e01d67: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3642;

    // 0x141e01d85: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x10;
    *(uint8_t*)0x7fff001feca6 = 0x64;
    *(uint8_t*)0x7fff001feca5 = 0xf4;
    *(uint8_t*)0x7fff001feca4 = 0x83;
    *(uint8_t*)0x7fff001feca3 = 0xd0;
    *(uint8_t*)0x7fff001feca2 = 0xce;
    *(uint8_t*)0x7fff001feca1 = 0x15;
    *(uint64_t*)0x7fff001feca0 = v3672;

    // 0x141e01d9c: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xef;
    *(uint8_t*)0x7fff001fed8e = 0x9b;
    *(uint8_t*)0x7fff001fed8d = 0x8b;
    *(uint8_t*)0x7fff001fed8c = 0x7b;
    *(uint8_t*)0x7fff001fed8b = 0x2f;
    *(uint8_t*)0x7fff001fed8a = 0x51;
    *(uint8_t*)0x7fff001fed89 = 0xda;
    *(uint64_t*)0x7fff001fed88 = v3701;

    // 0x141e01dbd: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3731;

    // 0x141e01de8: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3793;

    // 0x141e01df3: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3812;

    // 0x141e01e11: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x141e01e9f: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4010;

    // 0x141e01edc: mov qword ptr [rcx + r15], r10
    *(uint8_t*)0x7fff001fec67 = t530;
    *(uint8_t*)0x7fff001fec66 = t531;
    *(uint8_t*)0x7fff001fec65 = t532;
    *(uint8_t*)0x7fff001fec64 = t533;
    *(uint8_t*)0x7fff001fec63 = t534;
    *(uint8_t*)0x7fff001fec62 = t535;
    *(uint8_t*)0x7fff001fec61 = t536;
    *(uint64_t*)0x7fff001fec60 = v4065;

    // 0x141e01efc: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4112;

    // 0x141e01f1b: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3887;

    // 0x141e01f50: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e01f56: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4229;

    // 0x141e01f6e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4246;

    // 0x141e01f7f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x20d18d7e9f8ef1d3;

    // 0x141e01f82: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141e01f93: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x20d18d7e9f8ef1d4;

    // 0x141e0201d: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x7a;
    *(uint8_t*)0x7fff001fecfe = 0xc0;
    *(uint8_t*)0x7fff001fecfd = 0xd9;
    *(uint8_t*)0x7fff001fecfc = 0x7b;
    *(uint8_t*)0x7fff001fecfb = 0x2e;
    *(uint8_t*)0x7fff001fecfa = 0xe7;
    *(uint8_t*)0x7fff001fecf9 = 0x84;
    *(uint64_t*)0x7fff001fecf8 = v4456;

    // 0x141e020b7: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x1b;
    *(uint8_t*)0x7fff001fed11 = 0xb;
    *(uint64_t*)0x7fff001fed10 = v4621;

    // 0x141e020f0: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0xd2;
    *(uint8_t*)0x7fff001fecae = 0x8e;
    *(uint8_t*)0x7fff001fecad = 0xfe;
    *(uint8_t*)0x7fff001fecac = 0x6b;
    *(uint8_t*)0x7fff001fecab = 0xda;
    *(uint8_t*)0x7fff001fecaa = 0xa2;
    *(uint8_t*)0x7fff001feca9 = 0x34;
    *(uint64_t*)0x7fff001feca8 = v4691;

    // 0x141e02166: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4829;

    // 0x141e02190: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4884;

    // 0x141e021d8: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4971;

    // 0x141e021ec: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t537;
    *(uint8_t*)0x7fff001fedc6 = t538;
    *(uint8_t*)0x7fff001fedc5 = t539;
    *(uint8_t*)0x7fff001fedc4 = t540;
    *(uint8_t*)0x7fff001fedc3 = t541;
    *(uint8_t*)0x7fff001fedc2 = t542;
    *(uint8_t*)0x7fff001fedc1 = t543;
    *(uint64_t*)0x7fff001fedc0 = v3490;

    // 0x141e02225: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5069;

    // 0x141e0223a: and ecx, r9d
    *(bytes<0>*)<sym> = t544;

    // 0x141e02240: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t545;
    *(uint8_t*)0x7fff001fedf6 = t546;
    *(uint8_t*)0x7fff001fedf5 = t547;
    *(uint8_t*)0x7fff001fedf4 = t548;
    *(uint8_t*)0x7fff001fedf3 = t549;
    *(uint8_t*)0x7fff001fedf2 = t550;
    *(uint8_t*)0x7fff001fedf1 = t551;
    *(uint64_t*)0x7fff001fedf0 = v5101;

    // 0x141e02273: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t552;
    *(uint8_t*)0x7fff001fecbe = t553;
    *(uint8_t*)0x7fff001fecbd = t554;
    *(uint8_t*)0x7fff001fecbc = t555;
    *(uint8_t*)0x7fff001fecbb = t556;
    *(uint8_t*)0x7fff001fecba = t557;
    *(uint8_t*)0x7fff001fecb9 = t558;
    *(uint64_t*)0x7fff001fecb8 = v5172;

    // 0x141e0238a: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0xc9;
    *(uint8_t*)0x7fff001fedbe = 0x69;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x9c;
    *(uint8_t*)0x7fff001fedbb = 0x7c;
    *(uint8_t*)0x7fff001fedba = 0xcf;
    *(uint8_t*)0x7fff001fedb9 = 0xf6;
    *(uint64_t*)0x7fff001fedb8 = v4477;

    // 0x141e023a1: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5527;

    // 0x141e023e2: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5604;

    // 0x141e023f0: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t559;
    *(uint8_t*)0x7fff001fecde = t560;
    *(uint8_t*)0x7fff001fecdd = t561;
    *(uint8_t*)0x7fff001fecdc = t562;
    *(uint8_t*)0x7fff001fecdb = t563;
    *(uint8_t*)0x7fff001fecda = t564;
    *(uint8_t*)0x7fff001fecd9 = t565;
    *(uint64_t*)0x7fff001fecd8 = v5635;

    // 0x141e02400: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t566;
    *(uint8_t*)0x7fff001fed26 = t567;
    *(uint8_t*)0x7fff001fed25 = t568;
    *(uint8_t*)0x7fff001fed24 = t569;
    *(uint8_t*)0x7fff001fed23 = t570;
    *(uint8_t*)0x7fff001fed22 = t571;
    *(uint8_t*)0x7fff001fed21 = t572;
    *(uint64_t*)0x7fff001fed20 = v5266;

    // 0x141e0240d: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v5544;

    // 0x141e024a2: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5846;

    // 0x141e024bd: cmp r8, rcx
    *(bytes<0>*)<sym> = t573;

    // 0x141e024c4: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v5887;

    // 0x141e02505: mov qword ptr [rcx + r15], r14
    *(uint8_t*)0x7fff001fec67 = t574;
    *(uint8_t*)0x7fff001fec66 = t575;
    *(uint8_t*)0x7fff001fec65 = t576;
    *(uint8_t*)0x7fff001fec64 = t577;
    *(uint8_t*)0x7fff001fec63 = t578;
    *(uint8_t*)0x7fff001fec62 = t579;
    *(uint8_t*)0x7fff001fec61 = t580;
    *(uint64_t*)0x7fff001fec60 = v5944;

    // 0x141e0251d: cmp rbx, rcx
    *(bytes<0>*)<sym> = t581;

    // 0x141e02523: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = t582;
    *(uint8_t*)0x7fff001fee2f = t582;

    // 0x141e02563: mov qword ptr [rcx + rsi], rbx
    *(uint8_t*)0x7fff001fec67 = t583;
    *(uint8_t*)0x7fff001fec66 = t584;
    *(uint8_t*)0x7fff001fec65 = t585;
    *(uint8_t*)0x7fff001fec64 = t586;
    *(uint8_t*)0x7fff001fec63 = t587;
    *(uint8_t*)0x7fff001fec62 = t588;
    *(uint8_t*)0x7fff001fec61 = t589;
    *(uint64_t*)0x7fff001fec60 = v6037;

    // 0x141e02576: mov qword ptr [rbx + rcx], rsi
    *(uint64_t*)0x7fff001fec60 = v6054;

    // 0x141e02581: mov esi, r12d
    *(bytes<0>*)<sym> = t590;

    // 0x141e02599: cmp r14, rcx
    *(bytes<0>*)<sym> = t591;

    // 0x141e0259f: mov ebx, edx
    *(bytes<0>*)<sym> = t592;

    // 0x141e025a1: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = t593;
    *(uint32_t*)0x7fff001fed84 = t592;

    // 0x141e02611: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6261;

    // 0x141e0261c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t594;
    *(uint8_t*)0x7fff001fee06 = t595;
    *(uint8_t*)0x7fff001fee05 = t596;
    *(uint8_t*)0x7fff001fee04 = t597;
    *(uint8_t*)0x7fff001fee03 = t598;
    *(uint8_t*)0x7fff001fee02 = t599;
    *(uint8_t*)0x7fff001fee01 = t600;
    *(uint64_t*)0x7fff001fee00 = v6283;

    // 0x141e02643: mov eax, r12d
    *(bytes<0>*)<sym> = t601;

    // 0x141e02646: and eax, r9d
    *(bytes<0>*)<sym> = t602;

    // 0x141e02649: add eax, eax
    *(bytes<0>*)<sym> = t603;

    // 0x141e0264b: lea r11d, [r12 + r9]
    *(bytes<0>*)<sym> = t604;

    // 0x141e02654: and r11d, edi
    *(bytes<0>*)<sym> = t605;

    // 0x141e02657: neg eax
    *(bytes<0>*)<sym> = t606;

    // 0x141e02659: lea ecx, [r12 + rax]
    *(bytes<0>*)<sym> = t607;

    // 0x141e0265d: add ecx, 0x4b6be90
    *(bytes<0>*)<sym> = t608;

    // 0x141e02663: and ecx, edi
    *(bytes<0>*)<sym> = t609;

    // 0x141e02673: and esi, 0x148e10da
    *(bytes<0>*)<sym> = t610;

    // 0x141e0267b: cmp r11d, r9d
    *(bytes<0>*)<sym> = t611;

    // 0x141e02684: cmp ecx, r11d
    *(bytes<0>*)<sym> = t612;

    // 0x141e0268b: add r10d, edx
    *(bytes<0>*)<sym> = t613;

    // 0x141e02694: lea r14d, [r10 + r15]
    *(bytes<0>*)<sym> = t614;

    // 0x141e0269b: and r11d, edi
    *(bytes<0>*)<sym> = t615;

    // 0x141e0269e: sub r14d, esi
    *(bytes<0>*)<sym> = t616;

    // 0x141e026a1: sub r14d, r9d
    *(bytes<0>*)<sym> = t617;

    // 0x141e026a4: and edi, r14d
    *(bytes<0>*)<sym> = t618;

    // 0x141e026bd: cmp r11d, r15d
    *(bytes<0>*)<sym> = t619;

    // 0x141e026c4: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = t620;

    // 0x141e026d5: or esi, r9d
    *(bytes<0>*)<sym> = t621;

    // 0x141e026d8: neg esi
    *(bytes<0>*)<sym> = t622;

    // 0x141e026da: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t623;

    // 0x141e026e7: cmp edi, r11d
    *(bytes<0>*)<sym> = t624;

    // 0x141e02709: movzx eax, dl
    *(bytes<0>*)<sym> = t625;
    *(bytes<0>*)<sym> = t626;

    // 0x141e02717: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t627;
    *(uint8_t*)0x7fff001fede6 = t628;
    *(uint8_t*)0x7fff001fede5 = t629;
    *(uint8_t*)0x7fff001fede4 = t630;
    *(uint8_t*)0x7fff001fede3 = t631;
    *(uint8_t*)0x7fff001fede2 = t632;
    *(uint8_t*)0x7fff001fede1 = t633;
    *(uint64_t*)0x7fff001fede0 = v6675;

    // 0x141e02735: mov edx, ecx
    *(bytes<0>*)<sym> = t634;

    // 0x141e02737: and edx, esi
    *(bytes<0>*)<sym> = t635;

    // 0x141e02739: shl edx, 7
    *(bytes<0>*)<sym> = t636;

    // 0x141e02794: and r14d, esi
    *(bytes<0>*)<sym> = t637;

    // 0x141e0279e: and esi, 0x7f
    *(bytes<0>*)<sym> = t638;

    // 0x141e027a1: shl r14d, 7
    *(bytes<0>*)<sym> = t639;

    // 0x141e027a5: or r14d, esi
    *(bytes<0>*)<sym> = t640;

    // 0x141e027ca: cmp rdi, rdx
    *(bytes<0>*)<sym> = t641;

    // 0x141e027cd: adc r14d, 0
    *(bytes<0>*)<sym> = t642;

    // 0x141e027d1: cmp rbx, r10
    *(bytes<0>*)<sym> = t643;

    // 0x141e027d7: adc r10d, r15d
    *(bytes<0>*)<sym> = t644;

    // 0x141e027ef: mov qword ptr [rdx + rdi], rcx
    *(uint8_t*)0x7fff001fec67 = 0xef;
    *(uint8_t*)0x7fff001fec66 = 0x9b;
    *(uint8_t*)0x7fff001fec65 = 0x8b;
    *(uint8_t*)0x7fff001fec64 = 0x7b;
    *(uint8_t*)0x7fff001fec63 = 0x2f;
    *(uint8_t*)0x7fff001fec62 = 0x51;
    *(uint8_t*)0x7fff001fec61 = 0xda;
    *(uint64_t*)0x7fff001fec60 = v6955;

    // 0x141e027f3: and r14d, r15d
    *(bytes<0>*)<sym> = t645;

    // 0x141e027f9: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t646;
    *(uint8_t*)0x7fff001fedd6 = t647;
    *(uint8_t*)0x7fff001fedd5 = t648;
    *(uint8_t*)0x7fff001fedd4 = t649;
    *(uint8_t*)0x7fff001fedd3 = t650;
    *(uint8_t*)0x7fff001fedd2 = t651;
    *(uint8_t*)0x7fff001fedd1 = t652;
    *(uint64_t*)0x7fff001fedd0 = v6978;

    // 0x141e02804: cmp rbx, r9
    *(bytes<0>*)<sym> = t653;

    // 0x141e02807: sbb r10d, 0
    *(bytes<0>*)<sym> = t654;

    // 0x141e0280b: sub r10d, r14d
    *(bytes<0>*)<sym> = t655;

    // 0x141e0280e: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t656;
    *(uint8_t*)0x7fff001fedde = t657;
    *(uint8_t*)0x7fff001feddd = t658;
    *(uint8_t*)0x7fff001feddc = t659;
    *(uint8_t*)0x7fff001feddb = t660;
    *(uint8_t*)0x7fff001fedda = t661;
    *(uint8_t*)0x7fff001fedd9 = t662;
    *(uint64_t*)0x7fff001fedd8 = v7023;

    // 0x141e02812: lea edx, [rdx + r10*2]
    *(bytes<0>*)<sym> = t663;

    // 0x141e02816: and edx, 0x293ec5
    *(bytes<0>*)<sym> = t664;

    // 0x141e02826: cmp rax, rdi
    *(bytes<0>*)<sym> = t665;

    // 0x141e0282c: adc edi, 0
    *(bytes<0>*)<sym> = t666;

    // 0x141e02832: cmp rax, r8
    *(bytes<0>*)<sym> = t667;

    // 0x141e02835: sbb edi, edx
    *(bytes<0>*)<sym> = t668;

    // 0x141e02837: add edi, 0x149f62
    *(bytes<0>*)<sym> = t669;

    // 0x141e02885: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x33;
    *(uint8_t*)0x7fff001fedce = 0xd3;
    *(uint8_t*)0x7fff001fedcd = 0xa9;
    *(uint8_t*)0x7fff001fedcc = 0x8e;
    *(uint8_t*)0x7fff001fedcb = 0x89;
    *(uint8_t*)0x7fff001fedca = 0x8d;
    *(uint8_t*)0x7fff001fedc9 = 0x66;
    *(uint64_t*)0x7fff001fedc8 = v7185;

    // 0x141e028c7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7302;

    // 0x141e028d2: mov eax, dword ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = t592;

    // 0x141e02902: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7371;

    // 0x141e02983: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7523;

    // 0x141e029a8: and ecx, 0x1bd91162
    *(bytes<0>*)<sym> = t670;

    // 0x141e029b0: cmp rdx, r14
    *(bytes<0>*)<sym> = t671;

    // 0x141e029cf: mov qword ptr [r11 + r13], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xb;
    *(uint64_t*)0x7fff001ff008 = v7613;

    // 0x141e029d3: or esi, ecx
    *(bytes<0>*)<sym> = t672;

    // 0x141e029df: cmp r14, rcx
    *(bytes<0>*)<sym> = t673;

    // 0x141e029ed: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = t674;
    *(uint8_t*)0x7fff001fee46 = t675;
    *(uint8_t*)0x7fff001fee45 = t676;
    *(uint8_t*)0x7fff001fee44 = t677;
    *(uint8_t*)0x7fff001fee43 = t678;
    *(uint8_t*)0x7fff001fee42 = t679;
    *(uint8_t*)0x7fff001fee41 = t680;
    *(uint64_t*)0x7fff001fee40 = v7644;

    // 0x141e029f1: mov qword ptr [r13 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t681;
    *(uint8_t*)0x7fff001fee4e = t682;
    *(uint8_t*)0x7fff001fee4d = t683;
    *(uint8_t*)0x7fff001fee4c = t684;
    *(uint8_t*)0x7fff001fee4b = t685;
    *(uint8_t*)0x7fff001fee4a = t686;
    *(uint8_t*)0x7fff001fee49 = t687;
    *(uint64_t*)0x7fff001fee48 = v7324;

    // 0x141e029f5: mov qword ptr [r13 + 0x18], rbx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v7448;

    // 0x141e029f9: adc eax, 0
    *(bytes<0>*)<sym> = t688;

    // 0x141e029fc: mov qword ptr [r13 + 0x10], r9
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7440;

    // 0x141e02a00: sub eax, esi
    *(bytes<0>*)<sym> = t689;

    // 0x141e02a02: add eax, 0x2dec88b1
    *(bytes<0>*)<sym> = t690;

    // 0x141e02a22: mov qword ptr [r13 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t691;
    *(uint8_t*)0x7fff001fee76 = t692;
    *(uint8_t*)0x7fff001fee75 = t693;
    *(uint8_t*)0x7fff001fee74 = t694;
    *(uint8_t*)0x7fff001fee73 = t695;
    *(uint8_t*)0x7fff001fee72 = t696;
    *(uint8_t*)0x7fff001fee71 = t697;
    *(uint64_t*)0x7fff001fee70 = v7764;

    // 0x141e02acd: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7933;

    // 0x141e02b4f: mov qword ptr [r13 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t698;
    *(uint8_t*)0x7fff001fee8e = t699;
    *(uint8_t*)0x7fff001fee8d = t700;
    *(uint8_t*)0x7fff001fee8c = t701;
    *(uint8_t*)0x7fff001fee8b = t702;
    *(uint8_t*)0x7fff001fee8a = t703;
    *(uint8_t*)0x7fff001fee89 = t704;
    *(uint64_t*)0x7fff001fee88 = v8098;

    // 0x141e02b8c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t705;
    *(uint8_t*)0x7fff001feda6 = t706;
    *(uint8_t*)0x7fff001feda5 = t707;
    *(uint8_t*)0x7fff001feda4 = t708;
    *(uint8_t*)0x7fff001feda3 = t709;
    *(uint8_t*)0x7fff001feda2 = t710;
    *(uint8_t*)0x7fff001feda1 = t711;
    *(uint64_t*)0x7fff001feda0 = v8166;

    // 0x141e02bb2: mov qword ptr [r13 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t712;
    *(uint8_t*)0x7fff001fee96 = t713;
    *(uint8_t*)0x7fff001fee95 = t714;
    *(uint8_t*)0x7fff001fee94 = t715;
    *(uint8_t*)0x7fff001fee93 = t716;
    *(uint8_t*)0x7fff001fee92 = t717;
    *(uint8_t*)0x7fff001fee91 = t718;
    *(uint64_t*)0x7fff001fee90 = v8200;

    // 0x141e02c01: mov qword ptr [r13 + 0x60], rsi
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v8274;

    // 0x141e02c05: mov qword ptr [r13 + 0x58], rax
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v8266;

    // 0x141e02c5e: mov qword ptr [r13 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t719;
    *(uint8_t*)0x7fff001feece = t720;
    *(uint8_t*)0x7fff001feecd = t721;
    *(uint8_t*)0x7fff001feecc = t722;
    *(uint8_t*)0x7fff001feecb = t723;
    *(uint8_t*)0x7fff001feeca = t724;
    *(uint8_t*)0x7fff001feec9 = t725;
    *(uint64_t*)0x7fff001feec8 = v8416;

    // 0x141e02cb0: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t726;
    *(uint8_t*)0x7fff001fef2e = t727;
    *(uint8_t*)0x7fff001fef2d = t728;
    *(uint8_t*)0x7fff001fef2c = t729;
    *(uint8_t*)0x7fff001fef2b = t730;
    *(uint8_t*)0x7fff001fef2a = t731;
    *(uint8_t*)0x7fff001fef29 = t732;
    *(uint64_t*)0x7fff001fef28 = v8505;

    // 0x141e02cd6: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8548;

    // 0x141e02d4b: mov qword ptr [r13 + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t733;
    *(uint8_t*)0x7fff001fef3e = t734;
    *(uint8_t*)0x7fff001fef3d = t735;
    *(uint8_t*)0x7fff001fef3c = t736;
    *(uint8_t*)0x7fff001fef3b = t737;
    *(uint8_t*)0x7fff001fef3a = t738;
    *(uint8_t*)0x7fff001fef39 = t739;
    *(uint64_t*)0x7fff001fef38 = v8664;

    // 0x141e02d63: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t740;
    *(uint8_t*)0x7fff001fef46 = t741;
    *(uint8_t*)0x7fff001fef45 = t742;
    *(uint8_t*)0x7fff001fef44 = t743;
    *(uint8_t*)0x7fff001fef43 = t744;
    *(uint8_t*)0x7fff001fef42 = t745;
    *(uint8_t*)0x7fff001fef41 = t746;
    *(uint64_t*)0x7fff001fef40 = v8697;

    // 0x141e02d91: mov qword ptr [r13 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t747;
    *(uint8_t*)0x7fff001fef66 = t748;
    *(uint8_t*)0x7fff001fef65 = t749;
    *(uint8_t*)0x7fff001fef64 = t750;
    *(uint8_t*)0x7fff001fef63 = t751;
    *(uint8_t*)0x7fff001fef62 = t752;
    *(uint8_t*)0x7fff001fef61 = t753;
    *(uint64_t*)0x7fff001fef60 = v8732;

    // 0x141e02db3: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t754;
    *(uint8_t*)0x7fff001fef96 = t755;
    *(uint8_t*)0x7fff001fef95 = t756;
    *(uint8_t*)0x7fff001fef94 = t757;
    *(uint8_t*)0x7fff001fef93 = t758;
    *(uint8_t*)0x7fff001fef92 = t759;
    *(uint8_t*)0x7fff001fef91 = t760;
    *(uint64_t*)0x7fff001fef90 = v8765;

    // 0x141e02e29: mov qword ptr [r13 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t761;
    *(uint8_t*)0x7fff001fef9e = t762;
    *(uint8_t*)0x7fff001fef9d = t763;
    *(uint8_t*)0x7fff001fef9c = t764;
    *(uint8_t*)0x7fff001fef9b = t765;
    *(uint8_t*)0x7fff001fef9a = t766;
    *(uint8_t*)0x7fff001fef99 = t767;
    *(uint64_t*)0x7fff001fef98 = v8886;

    // 0x141e02e78: mov qword ptr [r13 + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8962;

    // 0x141e02e7f: mov qword ptr [r13 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8954;

    // 0x141e02f5d: mov qword ptr [r13 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t768;
    *(uint8_t*)0x7fff001fefb6 = t769;
    *(uint8_t*)0x7fff001fefb5 = t770;
    *(uint8_t*)0x7fff001fefb4 = t771;
    *(uint8_t*)0x7fff001fefb3 = t772;
    *(uint8_t*)0x7fff001fefb2 = t773;
    *(uint8_t*)0x7fff001fefb1 = t774;
    *(uint64_t*)0x7fff001fefb0 = v9254;

    // 0x141e02fc4: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t775;
    *(uint8_t*)0x7fff001fefde = t776;
    *(uint8_t*)0x7fff001fefdd = t777;
    *(uint8_t*)0x7fff001fefdc = t778;
    *(uint8_t*)0x7fff001fefdb = t779;
    *(uint8_t*)0x7fff001fefda = t780;
    *(uint8_t*)0x7fff001fefd9 = t781;
    *(uint64_t*)0x7fff001fefd8 = v9361;

    // 0x1403e169d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x16;
    *(uint64_t*)0x7fff001fee38 = 0x1403e16a2;

    // 0x1403e16aa: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x16;
    *(uint64_t*)0x7fff001feff8 = 0x1403e16ae;

    // 0x1401b0bb9: push rsi
    *(uint8_t*)0x7fff001feff7 = t782;
    *(uint8_t*)0x7fff001feff6 = t783;
    *(uint8_t*)0x7fff001feff5 = t784;
    *(uint8_t*)0x7fff001feff4 = t785;
    *(uint8_t*)0x7fff001feff3 = t786;
    *(uint8_t*)0x7fff001feff2 = t787;
    *(uint8_t*)0x7fff001feff1 = t788;
    *(uint64_t*)0x7fff001feff0 = v9596;

    // 0x1401b0bba: push rdi
    *(uint8_t*)0x7fff001fefef = t789;
    *(uint8_t*)0x7fff001fefee = t790;
    *(uint8_t*)0x7fff001fefed = t791;
    *(uint8_t*)0x7fff001fefec = t792;
    *(uint8_t*)0x7fff001fefeb = t793;
    *(uint8_t*)0x7fff001fefea = t794;
    *(uint8_t*)0x7fff001fefe9 = t795;
    *(uint64_t*)0x7fff001fefe8 = v9628;

    // 0x1401b0bbb: push rbx
    *(uint8_t*)0x7fff001fefe7 = t796;
    *(uint8_t*)0x7fff001fefe6 = t797;
    *(uint8_t*)0x7fff001fefe5 = t798;
    *(uint8_t*)0x7fff001fefe4 = t799;
    *(uint8_t*)0x7fff001fefe3 = t800;
    *(uint8_t*)0x7fff001fefe2 = t801;
    *(uint8_t*)0x7fff001fefe1 = t802;
    *(uint64_t*)0x7fff001fefe0 = v9626;

    // 0x1401b0c45: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0xc;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b0c48;

    // 0x976f0228bdd39fc6: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t803;
    *(uint8_t*)0x782ad7e27bc80a0 = t803;

    // 0x976f0228bdd39fc8: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t804;
    *(uint8_t*)0x782ad7e27bc80a0 = t804;

    // 0x976f0228bdd39fca: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t805;
    *(uint8_t*)0x782ad7e27bc80a0 = t805;

    // 0x976f0228bdd39fcc: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t806;
    *(uint8_t*)0x782ad7e27bc80a0 = t806;

    // 0x976f0228bdd39fce: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t807;
    *(uint8_t*)0x782ad7e27bc80a0 = t807;

    // 0x976f0228bdd39fd0: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t808;
    *(uint8_t*)0x782ad7e27bc80a0 = t808;

    // 0x976f0228bdd39fd2: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t809;
    *(uint8_t*)0x782ad7e27bc80a0 = t809;

    // 0x976f0228bdd39fd4: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t810;
    *(uint8_t*)0x782ad7e27bc80a0 = t810;

    // 0x976f0228bdd39fd6: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t811;
    *(uint8_t*)0x782ad7e27bc80a0 = t811;

    // 0x976f0228bdd39fd8: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t812;
    *(uint8_t*)0x782ad7e27bc80a0 = t812;

    // 0x976f0228bdd39fda: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t813;
    *(uint8_t*)0x782ad7e27bc80a0 = t813;

    // 0x976f0228bdd39fdc: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t814;
    *(uint8_t*)0x782ad7e27bc80a0 = t814;

    // 0x976f0228bdd39fde: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t815;
    *(uint8_t*)0x782ad7e27bc80a0 = t815;

    // 0x976f0228bdd39fe0: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t816;
    *(uint8_t*)0x782ad7e27bc80a0 = t816;

    // 0x976f0228bdd39fe2: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t817;
    *(uint8_t*)0x782ad7e27bc80a0 = t817;

    // 0x976f0228bdd39fe4: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t818;
    *(uint8_t*)0x782ad7e27bc80a0 = t818;

    // 0x976f0228bdd39fe6: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t819;
    *(uint8_t*)0x782ad7e27bc80a0 = t819;

    // 0x976f0228bdd39fe8: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t820;
    *(uint8_t*)0x782ad7e27bc80a0 = t820;

    // 0x976f0228bdd39fea: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t821;
    *(uint8_t*)0x782ad7e27bc80a0 = t821;

    // 0x976f0228bdd39fec: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t822;
    *(uint8_t*)0x782ad7e27bc80a0 = t822;

    // 0x976f0228bdd39fee: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t823;
    *(uint8_t*)0x782ad7e27bc80a0 = t823;

    // 0x976f0228bdd39ff0: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t824;
    *(uint8_t*)0x782ad7e27bc80a0 = t824;

    // 0x976f0228bdd39ff2: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t825;
    *(uint8_t*)0x782ad7e27bc80a0 = t825;

    // 0x976f0228bdd39ff4: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t826;
    *(uint8_t*)0x782ad7e27bc80a0 = t826;

    // 0x976f0228bdd39ff6: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t827;
    *(uint8_t*)0x782ad7e27bc80a0 = t827;

    // 0x976f0228bdd39ff8: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t828;
    *(uint8_t*)0x782ad7e27bc80a0 = t828;

    // 0x976f0228bdd39ffa: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t829;
    *(uint8_t*)0x782ad7e27bc80a0 = t829;

    // 0x976f0228bdd39ffc: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t830;
    *(uint8_t*)0x782ad7e27bc80a0 = t830;

    // 0x976f0228bdd39ffe: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t831;
    *(uint8_t*)0x782ad7e27bc80a0 = t831;

    // 0x976f0228bdd3a000: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t832;
    *(uint8_t*)0x782ad7e27bc80a0 = t832;

    // 0x976f0228bdd3a002: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t833;
    *(uint8_t*)0x782ad7e27bc80a0 = t833;

    // 0x976f0228bdd3a004: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t834;
    *(uint8_t*)0x782ad7e27bc80a0 = t834;

    // 0x976f0228bdd3a006: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t835;
    *(uint8_t*)0x782ad7e27bc80a0 = t835;

    // 0x976f0228bdd3a008: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t836;
    *(uint8_t*)0x782ad7e27bc80a0 = t836;

    // 0x976f0228bdd3a00a: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t837;
    *(uint8_t*)0x782ad7e27bc80a0 = t837;

    // 0x976f0228bdd3a00c: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t838;
    *(uint8_t*)0x782ad7e27bc80a0 = t838;

    // 0x976f0228bdd3a00e: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t839;
    *(uint8_t*)0x782ad7e27bc80a0 = t839;

    // 0x976f0228bdd3a010: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t840;
    *(uint8_t*)0x782ad7e27bc80a0 = t840;

    // 0x976f0228bdd3a012: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t841;
    *(uint8_t*)0x782ad7e27bc80a0 = t841;

    // 0x976f0228bdd3a014: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t842;
    *(uint8_t*)0x782ad7e27bc80a0 = t842;

    // 0x976f0228bdd3a016: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t843;
    *(uint8_t*)0x782ad7e27bc80a0 = t843;

    // 0x976f0228bdd3a018: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t844;
    *(uint8_t*)0x782ad7e27bc80a0 = t844;

    // 0x976f0228bdd3a01a: add byte ptr [rax], al
    *(uint8_t*)0x782ad7e27bc80a0 = t845;
    *(uint8_t*)0x782ad7e27bc80a0 = t845;
```
