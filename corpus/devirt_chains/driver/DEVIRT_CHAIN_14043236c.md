# Devirtualized pseudocode — chain driver_14043236c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043236c` |
| seed | `0xab65fd53255fb922` |
| insns_emulated | `4000` |
| expected_insns | `1708` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xaefb413ac8970660` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1614 |
| raw mem_writes | 6045 |
| stmts after lifting | 3339 |
| constant-only writes before fold | 1617 |
| constant-only writes after fold  | 1617 |
| byte-stores coalesced | 151 |
| stmts killed by DCE | 960 |
| CSE duplicate RHS avoided | 84 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.17 |

## Final register state (meta.final_regs)

```
   rax = 0xaefb413ac896f530
   rcx = 0x8d657c276f905b15
   rdx = 0x995ec93be2f725e9
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xaefb413ac8970662
```

## CSE common sub-expressions

```
    t1 = (v3197 * v3049)
    t2 = (v3223 & v3221)
    t3 = (v3232 & v3221)
    t4 = (v3250 >> 0x27)
    t5 = zext<?>(v3281)
    t6 = (v3307 + 0x24)
    t7 = (v3309 & v3221)
    t8 = zext<?>(v3332)
    t9 = (v3333 << 0x27)
   t10 = (v3341 | v3317)
   t11 = (v3355 - v3348)
   t12 = (v3371 * v3208)
   t13 = zext<?>(v3384)
   t14 = zext<?>(v3387)
   t15 = zext<?>(v3404)
   t16 = zext<?>(v3407)
   t17 = zext<?>(v3415)
   t18 = zext<?>(v3418)
   t19 = zext<?>(v3429)
   t20 = (v3446 >> 0x1c)
   t21 = zext<?>(v3455)
   t22 = zext<?>(v3458)
   t23 = zext<?>(v3498)
   t24 = zext<?>(v3501)
   t25 = zext<?>(v3519)
   t26 = (v3520 << 0x1c)
   t27 = (v3430 | v3530)
   t28 = zext<?>(v3544)
   t29 = (v3559 >> 0x38)
   t30 = concat(0x0, (extract<7:0>(v3563) + zext<?>(v3572)))
   t31 = concat(extract<63:8>(v3545), 0x0)
   t32 = concat(extract<63:8>(v3502), 0x1)
   t33 = zext<?>(v3628)
   t34 = (v3629 << 0x38)
   t35 = (v3537 & v3638)
   t36 = (v3640 - v3348)
   t37 = (v3647 + v3631)
   t38 = (v3365 + v3348)
   t39 = (v3655 - v3365)
   t40 = concat(extract<63:8>(v3663), 0x0)
   t41 = zext<?>(v3792)
   t42 = (v3814 & v3803)
   t43 = concat(0x0, (((~(v3832) & ~(v3836)) == 1) ? 0x1 : 0x0))
   t44 = (v3840 + 0x24)
   t45 = (v3842 & v3803)
   t46 = zext<?>(v3865)
   t47 = (v3866 << 0x27)
   t48 = (v3874 | v3850)
   t49 = (v3888 - v3881)
   t50 = zext<?>(v3915)
   t51 = zext<?>(v3920)
   t52 = zext<?>(v3928)
   t53 = zext<?>(v3931)
   t54 = zext<?>(v3940)
   t55 = concat(0x0, (((~(v3979) & ~(v3983)) == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v3987)
   t57 = zext<?>(v3996)
   t58 = zext<?>(v3999)
   t59 = zext<?>(v4015)
   t60 = (v4016 << 0x1c)
   t61 = (v3941 | v4026)
   t62 = zext<?>(v4040)
   t63 = concat(0x0, (extract<7:0>(v3563) + zext<?>(v4059)))
   t64 = concat(extract<63:8>(v4041), (((~(v4075) & ~(v4079)) == 1) ? 0x1 : 0x0))
   t65 = concat(extract<63:8>(v3563), ((v4088 == 1) ? 0x1 : 0x0))
   t66 = concat(0x0, ((((~(v3979) & ~(v3983)) == 1) ? 0x1 : 0x0) & ((v4088 == 1) ? 0x1 : 0x0)))
   t67 = concat(0x0, (((((~(v3979) & ~(v3983)) == 1) ? 0x1 : 0x0) & ((v4088 == 1) ? 0x1 : 0x0)) | (((~(v4075) & ~(v4079)) == 1) ? 0x1 : 0x0)))
   t68 = concat(0x0, ((((((~(v3979) & ~(v3983)) == 1) ? 0x1 : 0x0) & ((v4088 == 1) ? 0x1 : 0x0)) | (((~(v4075) & ~(v4079)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3563) + zext<?>(v4059))))
   t69 = zext<?>(v4115)
   t70 = (v4116 << 0x38)
   t71 = (v4033 & v4125)
   t72 = (v4127 - v3881)
   t73 = (v4134 + v4118)
   t74 = zext<?>(v4169)
   t75 = concat(extract<63:8>(v4170), 0x0)
   t76 = zext<?>(v4187)
   t77 = concat(extract<63:8>(v4188), 0x0)
   t78 = (v4142 - v3898)
   t79 = zext<?>(v4212)
   t80 = concat(extract<63:8>(v4213), 0x0)
   t81 = concat(extract<63:8>(v4190), 0x0)
   t82 = zext<?>(v4229)
   t83 = concat(extract<63:8>(v4230), 0x0)
   t84 = zext<?>(v4248)
   t85 = concat(extract<63:8>(v4249), 0x0)
   t86 = zext<?>(v4342)
   t87 = concat(extract<63:8>(v4343), 0x0)
   t88 = concat(extract<63:8>(v4360), 0x0)
   t89 = (v3898 + v3881)
   t90 = (v4520 ^ v4516)
   t91 = (v4522 * v4516)
   t92 = (v4533 >> 0x3c)
   t93 = (v4542 >> 0x20)
   t94 = (v4544 >> (zext<64>(extract<7:0>(v4535)) & 0x3f))
   t95 = (v4551 ^ v4529)
   t96 = (v4569 ^ v4567)
   t97 = (v4571 * v4567)
   t98 = (v4582 >> 0x3c)
   t99 = (v4591 >> 0x20)
  t100 = (v4593 >> (zext<64>(extract<7:0>(v4584)) & 0x3f))
  t101 = (v4565 * v4516)
  t102 = (v4600 ^ v4578)
  t103 = (v4611 * v4567)
  t104 = (v4618 ^ v4607)
  t105 = (v4631 ^ v4629)
  t106 = (v4633 * v4629)
  t107 = (v4644 >> 0x3c)
  t108 = (v4653 >> 0x20)
  t109 = (v4655 >> (zext<64>(extract<7:0>(v4646)) & 0x3f))
  t110 = (v4669 ^ v4622)
  t111 = (v4662 ^ v4640)
  t112 = (v4691 * v4629)
  t113 = (v4698 ^ v4607)
  t114 = (v4720 ^ v4702)
  t115 = (v4722 | v4678)
  t116 = concat(0x0, ((v4772 == 1) ? 0x1 : 0x0))
  t117 = (v4778 ^ v4776)
  t118 = (v4780 * v4776)
  t119 = (v4791 >> 0x3c)
  t120 = (v4800 >> 0x20)
  t121 = (v4802 >> (zext<64>(extract<7:0>(v4793)) & 0x3f))
  t122 = (v4809 ^ v4787)
  t123 = (v4820 * v4776)
  t124 = (v4827 ^ v4607)
  t125 = (v4838 ^ v4831)
  t126 = concat(0x0, ((v4845 == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v4862)
  t128 = (v4508 * v4863)
  t129 = (v4888 - v4870)
  t130 = (v4870 + v4475)
  t131 = (v5029 * v4874)
  t132 = (v5041 - v5037)
  t133 = (v5037 + v4475)
  t134 = (v5101 * v4874)
  t135 = (v5113 - v5109)
  t136 = (v5109 + v4475)
  t137 = (v5173 * v4874)
  t138 = (v5185 - v5181)
  t139 = (v5181 + v4475)
  t140 = (v5245 * v4874)
  t141 = (v5257 - v5253)
  t142 = (v5253 + v4475)
  t143 = (v5317 * v4874)
  t144 = (v5340 - v5325)
  t145 = (v5325 + v4475)
  t146 = (v5411 * v4874)
  t147 = (v5423 - v5419)
  t148 = (v5419 + v4475)
  t149 = (v5507 ^ v5503)
  t150 = (v5509 * v5503)
  t151 = (v5520 >> 0x3c)
  t152 = (v5529 >> 0x20)
  t153 = (v5531 >> (zext<64>(extract<7:0>(v5522)) & 0x3f))
  t154 = (v5538 ^ v5516)
  t155 = (v5555 * v5503)
  t156 = (v5568 ^ v5566)
  t157 = (v5570 * v5566)
  t158 = (v5581 >> 0x3c)
  t159 = (v5590 >> 0x20)
  t160 = (v5592 >> (zext<64>(extract<7:0>(v5583)) & 0x3f))
  t161 = (v5599 ^ v5577)
  t162 = (v5606 * v5566)
  t163 = (v5613 ^ v5562)
  t164 = (v5636 ^ v5629)
  t165 = concat(0x0, ((v5643 == 1) ? 0x1 : 0x0))
  t166 = (v5664 ^ v5662)
  t167 = (v5668 * v5662)
  t168 = (v5679 >> 0x3c)
  t169 = (v5688 >> 0x20)
  t170 = (v5690 >> (zext<64>(extract<7:0>(v5681)) & 0x3f))
  t171 = (v5697 ^ v5675)
  t172 = (v5704 * v5662)
  t173 = (v5711 ^ v5562)
  t174 = (v5735 ^ v5715)
  t175 = concat(0x0, ((v5749 == 1) ? 0x1 : 0x0))
  t176 = (v5768 ^ v5766)
  t177 = (v5770 * v5766)
  t178 = (v5781 >> 0x3c)
  t179 = (v5790 >> 0x20)
  t180 = (v5792 >> (zext<64>(extract<7:0>(v5783)) & 0x3f))
  t181 = (v5799 ^ v5777)
  t182 = (v5806 * v5766)
  t183 = zext<?>(v5817)
  t184 = concat(extract<63:8>(v5818), (((v5749 == 1) ? 0x1 : 0x0) & ((v5643 == 1) ? 0x1 : 0x0)))
  t185 = (v5813 ^ v5722)
  t186 = (v5834 ^ v5827)
  t187 = concat(0x0, ((v5841 == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v5855)
  t189 = zext<?>(v5858)
  t190 = (v5859 * v5547)
  t191 = (v5877 + v5621)
  t192 = (v5836 | v5744)
  t193 = (v6260 | v5638)
  t194 = concat(0x0, ((v6299 == 0) ? 0x1 : 0x0))
  t195 = (v5931 * v6331)
  t196 = (v6323 + v6338)
  t197 = (v6377 * v6599)
  t198 = (v6605 - v6601)
  t199 = (v6619 + v6601)
  t200 = (v6621 + v6615)
  t201 = (v6774 - v6601)
  t202 = (v6782 - v6615)
  t203 = (v6798 + v6790)
  t204 = (v6406 * v6765)
  t205 = (v6800 + v6808)
  t206 = (v6939 * v6599)
  t207 = (v6962 - v6947)
  t208 = (v6978 + v6970)
  t209 = (v7009 * v6765)
  t210 = (v6935 + v6947)
  t211 = (v7021 - v6947)
  t212 = (v7029 + v7047)
  t213 = (v7037 - v7047)
  t214 = (v7078 + v7070)
  t215 = (v7080 + v7017)
  t216 = (v7098 - v7100)
  t217 = (v7112 + v7102)
  t218 = (v7127 + v7119)
  t219 = (v7139 + v7102)
  t220 = (v7148 - v7156)
  t221 = (v7170 + v7162)
  t222 = (v7156 + v7100)
  t223 = (v7606 ^ v7604)
  t224 = (v7608 * v7604)
  t225 = (v7619 >> 0x3c)
  t226 = (v7628 >> 0x20)
  t227 = (v7630 >> (zext<64>(extract<7:0>(v7621)) & 0x3f))
  t228 = (v7637 ^ v7615)
  t229 = (v7644 * v7604)
  t230 = (v7651 ^ v4607)
  t231 = (v7687 + v7679)
  t232 = (v7701 ^ v7697)
  t233 = (v7703 * v7697)
  t234 = (v7714 >> 0x3c)
  t235 = (v7723 >> 0x20)
  t236 = (v7725 >> (zext<64>(extract<7:0>(v7716)) & 0x3f))
  t237 = (v7689 * v6951)
  t238 = (v7732 ^ v7710)
  t239 = (v7751 * v7697)
  t240 = (v7764 ^ v7762)
  t241 = (v7768 * v7762)
  t242 = (v7779 >> 0x3c)
  t243 = (v7788 >> 0x20)
  t244 = (v7790 >> (zext<64>(extract<7:0>(v7781)) & 0x3f))
  t245 = (v7797 ^ v7775)
  t246 = (v7804 * v7762)
  t247 = (v7826 - v7743)
  t248 = (v7811 ^ v7758)
  t249 = concat(0x0, ((v7868 == 1) ? 0x1 : 0x0))
  t250 = (v7880 ^ v7876)
  t251 = (v7882 * v7876)
  t252 = (v7893 >> 0x3c)
  t253 = (v7902 >> 0x20)
  t254 = (v7904 >> (zext<64>(extract<7:0>(v7895)) & 0x3f))
  t255 = (v7911 ^ v7889)
  t256 = (v7918 * v7876)
  t257 = (v7925 ^ v7758)
  t258 = concat(0x0, ((v7944 == 1) ? 0x1 : 0x0))
  t259 = (v7954 ^ v7952)
  t260 = (v7956 * v7952)
  t261 = (v7967 >> 0x3c)
  t262 = (v7976 >> 0x20)
  t263 = (v7978 >> (zext<64>(extract<7:0>(v7969)) & 0x3f))
  t264 = (v7985 ^ v7963)
  t265 = (v7992 * v7952)
  t266 = (v7999 ^ v7758)
  t267 = concat(extract<63:8>(v6951), ((v8018 == 1) ? 0x1 : 0x0))
  t268 = (v8028 ^ v8026)
  t269 = (v8030 * v8026)
  t270 = (v8041 >> 0x3c)
  t271 = (v8050 >> 0x20)
  t272 = (v8052 >> (zext<64>(extract<7:0>(v8043)) & 0x3f))
  t273 = (v8059 ^ v8037)
  t274 = (v8066 * v8026)
  t275 = (v8073 ^ v7758)
  t276 = (v8095 - v7743)
  t277 = (v8097 - v7849)
  t278 = (v8113 + v8105)
  t279 = concat(0x0, (((v7944 == 1) ? 0x1 : 0x0) & ((v7868 == 1) ? 0x1 : 0x0)))
  t280 = concat(0x0, ((((v7944 == 1) ? 0x1 : 0x0) & ((v7868 == 1) ? 0x1 : 0x0)) & ((v8018 == 1) ? 0x1 : 0x0)))
  t281 = zext<?>(v8242)
  t282 = zext<?>(v8245)
  t283 = (v8115 * v8246)
  t284 = (v7743 + v8268)
  t285 = (v7849 + v8264)
  t286 = (v8270 + v8272)
  t287 = (v8272 + v7743)
  t288 = -(v8293)
  t289 = concat(extract<63:8>(v6951), 0x0)
  t290 = (v8514 ^ v8512)
  t291 = (v8516 * v8512)
  t292 = (v8527 >> 0x3c)
  t293 = (v8536 >> 0x20)
  t294 = (v8538 >> (zext<64>(extract<7:0>(v8529)) & 0x3f))
  t295 = (v8545 ^ v8523)
  t296 = (v8552 * v8512)
  t297 = (v8559 ^ v5562)
  t298 = (v8581 - v7743)
  t299 = (v8583 - v7849)
  t300 = (v8591 - v8264)
  t301 = (v8689 + v8607)
  t302 = (v8719 + v8711)
  t303 = (v8754 * v8752)
  t304 = (v8756 + v8760)
  t305 = (v8787 - v8774)
  t306 = (v8797 + v8789)
  t307 = (v8799 * v4874)
  t308 = (v8760 - v8831)
  t309 = -(v8831)
  t310 = (v8868 - v8752)
  t311 = (v8901 + v8870)
  t312 = (v8921 * v8752)
  t313 = (v8923 + v8847)
  t314 = (v8927 - v8917)
  t315 = (v8935 * v8246)
  t316 = (v8860 - v8917)
  t317 = (v8947 - v8943)
  t318 = (v8963 + v8955)
  t319 = zext<?>(v8990)
  t320 = zext<?>(v8995)
  t321 = zext<?>(v9003)
  t322 = zext<?>(v9006)
  t323 = zext<?>(v9014)
  t324 = zext<?>(v9023)
  t325 = zext<?>(v9026)
  t326 = zext<?>(v9034)
  t327 = zext<?>(v9043)
  t328 = zext<?>(v9046)
  t329 = zext<?>(v9055)
  t330 = (v9063 >> 0x1c)
  t331 = zext<?>(v9072)
  t332 = zext<?>(v9075)
  t333 = (v9085 >> 0x1b)
  t334 = zext<?>(v9094)
  t335 = concat(0x0, (((~(v9111) & ~(v9115)) == 1) ? 0x1 : 0x0))
  t336 = zext<?>(v9127)
  t337 = zext<?>(v9138)
  t338 = zext<?>(v9147)
  t339 = (v9148 << 0x1c)
  t340 = (v9056 | v9158)
  t341 = zext<?>(v9172)
  t342 = (v9180 >> 0x38)
  t343 = (v9189 >> 0x37)
  t344 = concat(extract<63:8>(v9191), (extract<7:0>(v9191) & 0xd5))
  t345 = zext<?>(v9205)
  t346 = zext<?>(v9213)
  t347 = zext<?>(v9222)
  t348 = concat(extract<63:8>(v9223), ((v9236 == 1) ? 0x1 : 0x0))
  t349 = concat(0x0, ((((~(v9111) & ~(v9115)) == 1) ? 0x1 : 0x0) & ((v9236 == 1) ? 0x1 : 0x0)))
  t350 = concat(extract<63:8>(v9223), (((~(v9249) & ~(v9253)) == 1) ? 0x1 : 0x0))
  t351 = concat(extract<63:8>(v9223), ((((~(v9249) & ~(v9253)) == 1) ? 0x1 : 0x0) | ((((~(v9111) & ~(v9115)) == 1) ? 0x1 : 0x0) & ((v9236 == 1) ? 0x1 : 0x0))))
  t352 = concat(extract<63:8>(v9223), (((((~(v9249) & ~(v9253)) == 1) ? 0x1 : 0x0) | ((((~(v9111) & ~(v9115)) == 1) ? 0x1 : 0x0) & ((v9236 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v9191) & 0xd5)))
  t353 = concat(extract<63:8>(v9182), (extract<7:0>(v9182) + zext<?>(v9291)))
  t354 = (v9165 & v9305)
  t355 = concat(extract<63:8>(v9182), ((extract<7:0>(v9182) + zext<?>(v9291)) - (((((~(v9249) & ~(v9253)) == 1) ? 0x1 : 0x0) | ((((~(v9111) & ~(v9115)) == 1) ? 0x1 : 0x0) & ((v9236 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v9191) & 0xd5))))
  t356 = concat(extract<63:8>(v9182), (((extract<7:0>(v9182) + zext<?>(v9291)) - (((((~(v9249) & ~(v9253)) == 1) ? 0x1 : 0x0) | ((((~(v9111) & ~(v9115)) == 1) ? 0x1 : 0x0) & ((v9236 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v9191) & 0xd5))) + 0xea))
  t357 = zext<?>(v9331)
  t358 = (v9332 << 0x38)
  t359 = (v9307 + v9334)
  t360 = (v9349 * v9351)
  t361 = (v9353 + v9357)
  t362 = (v9357 - v9351)
  t363 = (v9367 + v9341)
  t364 = (v8807 + v8774)
  t365 = (v9375 - v8917)
  t366 = (v9359 - v8917)
  t367 = (v9383 + v8917)
  t368 = (v9391 - v8943)
  t369 = (v9399 - v8943)
  t370 = (v9407 + v8943)
  t371 = (v9487 + v9479)
  t372 = (v9524 & v9522)
  t373 = (v9526 + v9526)
  t374 = (v8988 + v9522)
  t375 = (v9541 - v9533)
  t376 = (v9543 & v9553)
  t377 = (v9562 >> 0x29)
  t378 = (v8988 >> 0x28)
  t379 = zext<?>(v9578)
  t380 = (v9545 & v9553)
  t381 = concat(0x0, (((~(v9602) & ~(v9606)) == 1) ? 0x1 : 0x0))
  t382 = zext<?>(v9610)
  t383 = zext<?>(v9626)
  t384 = zext<?>(v9635)
  t385 = zext<?>(v9644)
  t386 = (v9645 << 0x29)
  t387 = (v9653 | v9586)
  t388 = (v9740 - v9660)
  t389 = (v9750 * v9733)
  t390 = (v9660 + v9752)
  t391 = (v9844 - v9756)
  t392 = (v9867 - v9752)
  t393 = (v9922 - v2805)
  t394 = (v9924 - v8813)
  t395 = (v9940 + v9932)
  t396 = (v9959 * v9942)
  t397 = (v10002 + v9966)
  t398 = (v9993 - v10018)
  t399 = (v10032 * v10018)
  t400 = (v10165 * v4874)
  t401 = -(v10173)
  t402 = (v10193 - v10251)
  t403 = (v10201 - v10251)
  t404 = (v10227 - v10251)
  t405 = (v10243 + v10251)
  t406 = (v10255 * v8246)
  t407 = (v10263 - v10297)
  t408 = -(v10297)
  t409 = (v10281 - v10297)
  t410 = (v10289 + v10297)
  t411 = (v10395 - v10393)
  t412 = zext<?>(v10474)
  t413 = concat(extract<63:8>(v10475), (((v5841 == 1) ? 0x1 : 0x0) & ((v5643 == 1) ? 0x1 : 0x0)))
  t414 = zext<?>(v10485)
  t415 = zext<?>(v10490)
  t416 = concat(extract<63:8>(v10486), ((v8018 == 1) ? 0x1 : 0x0))
  t417 = concat(extract<63:8>(v10486), (((v8018 == 1) ? 0x1 : 0x0) & ((v7944 == 1) ? 0x1 : 0x0)))
  t418 = concat(extract<63:8>(v10486), ((((v8018 == 1) ? 0x1 : 0x0) & ((v7944 == 1) ? 0x1 : 0x0)) & ((v7868 == 1) ? 0x1 : 0x0)))
  t419 = zext<?>(v10514)
  t420 = concat(extract<63:8>(v10486), 0x0)
  t421 = zext<?>(v10533)
  t422 = zext<?>(v10587)
  t423 = zext<?>(v10590)
  t424 = (v10632 | v4671)
  t425 = (v10634 | v4722)
  t426 = concat(0x0, ((v10653 == 0) ? 0x1 : 0x0))
  t427 = (v10742 | v10591)
  t428 = (v10749 | v10740)
  t429 = (v10770 * v10441)
  t430 = extract<127:64>((zext<?>(v10770) * 0x9c4ce756fb69eb0e))
  t431 = (v10786 + v4945)
  t432 = ((v10788 + v4964) + zext<?>(v10798))
  t433 = (v11004 - v11006)
  t434 = (v11008 * v11016)
  t435 = (v11006 + v11018)
  t436 = (v11161 - v11022)
  t437 = (v11210 + v11203)
  t438 = (v11235 - v11022)
  t439 = (v11237 + v11228)
  t440 = (v11022 + v11255)
  t441 = (v11018 + v11255)
  t442 = (v11245 - v11255)
  t443 = -(v11261)
  t444 = (v11285 * v11277)
  t445 = (v11269 - v11287)
  t446 = (v11299 + v11291)
  t447 = (v11259 + v11287)
  t448 = (v11277 - v11287)
  t449 = (v11376 * v11016)
  t450 = (v11388 - v11384)
  t451 = (v11398 + v11390)
  t452 = (v11400 * v11408)
  t453 = (v11410 + v11384)
  t454 = (v11422 - v11414)
  t455 = (v11438 - v11414)
  t456 = (v11458 + v11456)
  t457 = (v11414 + v11374)
  t458 = (v11484 + v11476)
  t459 = (v11519 + v7655)
  t460 = (v11562 * v11016)
  t461 = -(v11570)
  t462 = (v11582 + v11574)
  t463 = (v11574 - v11592)
  t464 = (v11604 + v11596)
  t465 = (v11606 * v11408)
  t466 = (v11596 - v11614)
  t467 = (v11640 + v11630)
  t468 = (v11662 + v11654)
  t469 = (v11676 + v11570)
  t470 = (v11684 + v11592)
  t471 = (v11692 + v11614)
  t472 = (v11724 + v8733)
  t473 = (v11740 + v11732)
  t474 = zext<?>(v11830)
  t475 = (v11917 * v11915)
  t476 = (v11923 >> 0x20)
  t477 = (v11932 >> 0x3c)
  t478 = (v11925 >> (zext<64>(extract<7:0>(v11934)) & 0x3f))
  t479 = (v11941 ^ v11919)
  t480 = (v11948 * v11915)
  t481 = (v11955 ^ v11782)
  t482 = (v11979 * v11959)
  t483 = (v11985 ^ v11782)
  t484 = (v11987 ^ v11981)
  t485 = (v11959 * v11913)
  t486 = (v12005 - v12001)
  t487 = extract<63:56>(v2048)
  t488 = extract<55:48>(v2048)
  t489 = extract<47:40>(v2048)
  t490 = extract<39:32>(v2048)
  t491 = extract<31:24>(v2048)
  t492 = extract<23:16>(v2048)
  t493 = extract<15:8>(v2048)
  t494 = extract<63:56>(v2050)
  t495 = extract<55:48>(v2050)
  t496 = extract<47:40>(v2050)
  t497 = extract<39:32>(v2050)
  t498 = extract<31:24>(v2050)
  t499 = extract<23:16>(v2050)
  t500 = extract<15:8>(v2050)
  t501 = extract<63:56>(v2054)
  t502 = extract<55:48>(v2054)
  t503 = extract<47:40>(v2054)
  t504 = extract<39:32>(v2054)
  t505 = extract<31:24>(v2054)
  t506 = extract<23:16>(v2054)
  t507 = extract<15:8>(v2054)
  t508 = extract<63:56>(v2058)
  t509 = extract<55:48>(v2058)
  t510 = extract<47:40>(v2058)
  t511 = extract<39:32>(v2058)
  t512 = extract<31:24>(v2058)
  t513 = extract<23:16>(v2058)
  t514 = extract<15:8>(v2058)
  t515 = extract<63:56>(v2056)
  t516 = extract<55:48>(v2056)
  t517 = extract<47:40>(v2056)
  t518 = extract<39:32>(v2056)
  t519 = extract<31:24>(v2056)
  t520 = extract<23:16>(v2056)
  t521 = extract<15:8>(v2056)
  t522 = extract<63:56>(v2051)
  t523 = extract<55:48>(v2051)
  t524 = extract<47:40>(v2051)
  t525 = extract<39:32>(v2051)
  t526 = extract<31:24>(v2051)
  t527 = extract<23:16>(v2051)
  t528 = extract<15:8>(v2051)
  t529 = extract<63:56>(v2053)
  t530 = extract<55:48>(v2053)
  t531 = extract<47:40>(v2053)
  t532 = extract<39:32>(v2053)
  t533 = extract<31:24>(v2053)
  t534 = extract<23:16>(v2053)
  t535 = extract<15:8>(v2053)
  t536 = extract<63:56>(v2055)
  t537 = extract<55:48>(v2055)
  t538 = extract<47:40>(v2055)
  t539 = extract<39:32>(v2055)
  t540 = extract<31:24>(v2055)
  t541 = extract<23:16>(v2055)
  t542 = extract<15:8>(v2055)
  t543 = extract<63:56>(v2057)
  t544 = extract<55:48>(v2057)
  t545 = extract<47:40>(v2057)
  t546 = extract<39:32>(v2057)
  t547 = extract<31:24>(v2057)
  t548 = extract<23:16>(v2057)
  t549 = extract<15:8>(v2057)
  t550 = extract<63:56>(v2403)
  t551 = extract<55:48>(v2403)
  t552 = extract<47:40>(v2403)
  t553 = extract<39:32>(v2403)
  t554 = extract<31:24>(v2403)
  t555 = extract<23:16>(v2403)
  t556 = extract<15:8>(v2403)
  t557 = extract<63:56>(v2059)
  t558 = extract<55:48>(v2059)
  t559 = extract<47:40>(v2059)
  t560 = extract<39:32>(v2059)
  t561 = extract<31:24>(v2059)
  t562 = extract<23:16>(v2059)
  t563 = extract<15:8>(v2059)
  t564 = extract<63:56>(v2049)
  t565 = extract<55:48>(v2049)
  t566 = extract<47:40>(v2049)
  t567 = extract<39:32>(v2049)
  t568 = extract<31:24>(v2049)
  t569 = extract<23:16>(v2049)
  t570 = extract<15:8>(v2049)
  t571 = extract<63:56>(v3063)
  t572 = extract<55:48>(v3063)
  t573 = extract<47:40>(v3063)
  t574 = extract<39:32>(v3063)
  t575 = extract<31:24>(v3063)
  t576 = extract<23:16>(v3063)
  t577 = extract<15:8>(v3063)
  t578 = extract<63:56>(v3076)
  t579 = extract<55:48>(v3076)
  t580 = extract<47:40>(v3076)
  t581 = extract<39:32>(v3076)
  t582 = extract<31:24>(v3076)
  t583 = extract<23:16>(v3076)
  t584 = extract<15:8>(v3076)
  t585 = extract<63:56>(v3089)
  t586 = extract<55:48>(v3089)
  t587 = extract<47:40>(v3089)
  t588 = extract<39:32>(v3089)
  t589 = extract<31:24>(v3089)
  t590 = extract<23:16>(v3089)
  t591 = extract<15:8>(v3089)
  t592 = extract<63:56>(v3115)
  t593 = extract<55:48>(v3115)
  t594 = extract<47:40>(v3115)
  t595 = extract<39:32>(v3115)
  t596 = extract<31:24>(v3115)
  t597 = extract<23:16>(v3115)
  t598 = extract<15:8>(v3115)
  t599 = extract<63:56>(v3141)
  t600 = extract<55:48>(v3141)
  t601 = extract<47:40>(v3141)
  t602 = extract<39:32>(v3141)
  t603 = extract<31:24>(v3141)
  t604 = extract<23:16>(v3141)
  t605 = extract<15:8>(v3141)
  t606 = extract<63:56>(v3180)
  t607 = extract<55:48>(v3180)
  t608 = extract<47:40>(v3180)
  t609 = extract<39:32>(v3180)
  t610 = extract<31:24>(v3180)
  t611 = extract<23:16>(v3180)
  t612 = extract<15:8>(v3180)
  t613 = extract<63:56>(v3049)
  t614 = extract<55:48>(v3049)
  t615 = extract<47:40>(v3049)
  t616 = extract<39:32>(v3049)
  t617 = extract<31:24>(v3049)
  t618 = extract<23:16>(v3049)
  t619 = extract<15:8>(v3049)
  t620 = extract<63:56>(v3204)
  t621 = extract<55:48>(v3204)
  t622 = extract<47:40>(v3204)
  t623 = extract<39:32>(v3204)
  t624 = extract<31:24>(v3204)
  t625 = extract<23:16>(v3204)
  t626 = extract<15:8>(v3204)
  t627 = extract<63:56>(v3263)
  t628 = extract<55:48>(v3263)
  t629 = extract<47:40>(v3263)
  t630 = extract<39:32>(v3263)
  t631 = extract<31:24>(v3263)
  t632 = extract<23:16>(v3263)
  t633 = extract<15:8>(v3263)
  t634 = extract<31:0>(v3263)
  t635 = (v3317 - 0x24)
  t636 = (v3281 + zext<?>(v3326))
  t637 = extract<31:0>(v3378)
  t638 = (v3384 & 0xfffffff)
  t639 = extract<31:24>(v3387)
  t640 = extract<23:16>(v3387)
  t641 = extract<15:8>(v3387)
  t642 = (v3404 & 0xfffffff)
  t643 = (v3415 + 0x30)
  t644 = (v3418 & 0xfffffff)
  t645 = extract<31:0>(v3448)
  t646 = (v3455 & 0xfffffff)
  t647 = extract<31:24>(v3458)
  t648 = extract<23:16>(v3458)
  t649 = extract<15:8>(v3458)
  t650 = (v3498 & 0xfffffff)
  t651 = (v3429 - v3407)
  t652 = (extract<31:0>(v3448) + zext<?>(v3511))
  t653 = (v3519 & 0xfffffff)
  t654 = (v3544 - v3501)
  t655 = (extract<7:0>(v3563) + zext<?>(v3572))
  t656 = zext<?>(v3627)
  t657 = -(v3816)
  t658 = (v3850 - 0x24)
  t659 = ((extract<31:0>(v3838) + v3792) + zext<?>(v3859))
  t660 = extract<63:56>(v3561)
  t661 = extract<55:48>(v3561)
  t662 = extract<47:40>(v3561)
  t663 = extract<39:32>(v3561)
  t664 = extract<31:24>(v3561)
  t665 = extract<23:16>(v3561)
  t666 = extract<15:8>(v3561)
  t667 = extract<31:0>(v3561)
  t668 = (v3915 & 0xfffffff)
  t669 = (v3928 + 0x30)
  t670 = (v3931 & 0xfffffff)
  t671 = (v3387 - v3920)
  t672 = extract<31:0>(v3985)
  t673 = extract<31:0>((v3988 + v3448))
  t674 = (v3996 & 0xfffffff)
  t675 = (v3940 - v3920)
  t676 = ((extract<31:0>(v3448) + v3987) + zext<?>(v4009))
  t677 = (v4015 & 0xfffffff)
  t678 = (v4040 - v3999)
  t679 = (v3458 - v3999)
  t680 = (v3987 & 0xfffffff)
  t681 = ((((((~(v3979) & ~(v3983)) == 1) ? 0x1 : 0x0) & ((v4088 == 1) ? 0x1 : 0x0)) | (((~(v4075) & ~(v4079)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3563) + zext<?>(v4059)))
  t682 = zext<?>(v4114)
  t683 = extract<31:0>(v3679)
  t684 = extract<63:56>(v4671)
  t685 = extract<55:48>(v4671)
  t686 = extract<47:40>(v4671)
  t687 = extract<39:32>(v4671)
  t688 = extract<31:24>(v4671)
  t689 = extract<23:16>(v4671)
  t690 = extract<15:8>(v4671)
  t691 = extract<63:56>(v4607)
  t692 = extract<55:48>(v4607)
  t693 = extract<47:40>(v4607)
  t694 = extract<39:32>(v4607)
  t695 = extract<31:24>(v4607)
  t696 = extract<23:16>(v4607)
  t697 = extract<15:8>(v4607)
  t698 = extract<63:56>(v4722)
  t699 = extract<55:48>(v4722)
  t700 = extract<47:40>(v4722)
  t701 = extract<39:32>(v4722)
  t702 = extract<31:24>(v4722)
  t703 = extract<23:16>(v4722)
  t704 = extract<15:8>(v4722)
  t705 = extract<63:56>(v4840)
  t706 = extract<55:48>(v4840)
  t707 = extract<47:40>(v4840)
  t708 = extract<39:32>(v4840)
  t709 = extract<31:24>(v4840)
  t710 = extract<23:16>(v4840)
  t711 = extract<15:8>(v4840)
  t712 = (extract<31:0>(v4860) & extract<31:0>(v4774))
  t713 = extract<63:56>(v4874)
  t714 = extract<55:48>(v4874)
  t715 = extract<47:40>(v4874)
  t716 = extract<39:32>(v4874)
  t717 = extract<31:24>(v4862)
  t718 = extract<23:16>(v4862)
  t719 = extract<15:8>(v4862)
  t720 = extract<63:56>(v5638)
  t721 = extract<55:48>(v5638)
  t722 = extract<47:40>(v5638)
  t723 = extract<39:32>(v5638)
  t724 = extract<31:24>(v5638)
  t725 = extract<23:16>(v5638)
  t726 = extract<15:8>(v5638)
  t727 = ((v5643 == 1) ? 0x1 : 0x0)
  t728 = extract<63:56>(v5562)
  t729 = extract<55:48>(v5562)
  t730 = extract<47:40>(v5562)
  t731 = extract<39:32>(v5562)
  t732 = extract<31:24>(v5562)
  t733 = extract<23:16>(v5562)
  t734 = extract<15:8>(v5562)
  t735 = extract<31:0>(v5753)
  t736 = ((v5841 == 1) ? 0x1 : 0x0)
  t737 = extract<31:0>(v5845)
  t738 = (((v5749 == 1) ? 0x1 : 0x0) & ((v5643 == 1) ? 0x1 : 0x0))
  t739 = zext<?>(v5854)
  t740 = (v5855 & extract<31:0>(v5845))
  t741 = extract<63:56>(v5859)
  t742 = extract<55:48>(v5859)
  t743 = extract<47:40>(v5859)
  t744 = extract<39:32>(v5859)
  t745 = extract<31:24>(v5858)
  t746 = extract<23:16>(v5858)
  t747 = extract<15:8>(v5858)
  t748 = extract<63:56>(v6629)
  t749 = extract<55:48>(v6629)
  t750 = extract<47:40>(v6629)
  t751 = extract<39:32>(v6629)
  t752 = extract<31:24>(v6629)
  t753 = extract<23:16>(v6629)
  t754 = extract<15:8>(v6629)
  t755 = extract<63:56>(v7051)
  t756 = extract<55:48>(v7051)
  t757 = extract<47:40>(v7051)
  t758 = extract<39:32>(v7051)
  t759 = extract<31:24>(v7051)
  t760 = extract<23:16>(v7051)
  t761 = extract<15:8>(v7051)
  t762 = extract<63:56>(v7192)
  t763 = extract<55:48>(v7192)
  t764 = extract<47:40>(v7192)
  t765 = extract<39:32>(v7192)
  t766 = extract<31:24>(v7192)
  t767 = extract<23:16>(v7192)
  t768 = extract<15:8>(v7192)
  t769 = extract<63:56>(v7655)
  t770 = extract<55:48>(v7655)
  t771 = extract<47:40>(v7655)
  t772 = extract<39:32>(v7655)
  t773 = extract<31:24>(v7655)
  t774 = extract<23:16>(v7655)
  t775 = extract<15:8>(v7655)
  t776 = (v7853 - v7860)
  t777 = ((v7868 == 1) ? 0x1 : 0x0)
  t778 = (v7929 - v7936)
  t779 = ((v7944 == 1) ? 0x1 : 0x0)
  t780 = (v8003 - v8010)
  t781 = ((v8018 == 1) ? 0x1 : 0x0)
  t782 = extract<63:56>(v8077)
  t783 = extract<55:48>(v8077)
  t784 = extract<47:40>(v8077)
  t785 = extract<39:32>(v8077)
  t786 = extract<31:24>(v8077)
  t787 = extract<23:16>(v8077)
  t788 = extract<15:8>(v8077)
  t789 = ((((v7944 == 1) ? 0x1 : 0x0) & ((v7868 == 1) ? 0x1 : 0x0)) & ((v8018 == 1) ? 0x1 : 0x0))
  t790 = zext<?>(v8241)
  t791 = (v8242 & 0x1)
  t792 = extract<63:56>(v8246)
  t793 = extract<55:48>(v8246)
  t794 = extract<47:40>(v8246)
  t795 = extract<39:32>(v8246)
  t796 = extract<31:24>(v8245)
  t797 = extract<23:16>(v8245)
  t798 = extract<15:8>(v8245)
  t799 = extract<63:56>(v8563)
  t800 = extract<55:48>(v8563)
  t801 = extract<47:40>(v8563)
  t802 = extract<39:32>(v8563)
  t803 = extract<31:24>(v8563)
  t804 = extract<23:16>(v8563)
  t805 = extract<15:8>(v8563)
  t806 = extract<63:56>(v8733)
  t807 = extract<55:48>(v8733)
  t808 = extract<47:40>(v8733)
  t809 = extract<39:32>(v8733)
  t810 = extract<31:24>(v8733)
  t811 = extract<23:16>(v8733)
  t812 = extract<15:8>(v8733)
  t813 = extract<63:56>(v8774)
  t814 = extract<55:48>(v8774)
  t815 = extract<47:40>(v8774)
  t816 = extract<39:32>(v8774)
  t817 = extract<31:24>(v8774)
  t818 = extract<23:16>(v8774)
  t819 = extract<15:8>(v8774)
  t820 = extract<63:56>(v8839)
  t821 = extract<55:48>(v8839)
  t822 = extract<47:40>(v8839)
  t823 = extract<39:32>(v8839)
  t824 = extract<31:24>(v8839)
  t825 = extract<23:16>(v8839)
  t826 = extract<15:8>(v8839)
  t827 = extract<31:0>(v8988)
  t828 = (v8990 & 0xfffffff)
  t829 = (v9003 & 0x4e09f49)
  t830 = (v9006 + v9006)
  t831 = extract<31:0>((0xce09f49 + v8988))
  t832 = (v9023 & 0xfffffff)
  t833 = -(v9014)
  t834 = extract<31:0>((v8988 + v9035))
  t835 = (v9043 + 0xce09f49)
  t836 = (v9046 & 0xfffffff)
  t837 = extract<31:0>(v9065)
  t838 = (v9072 & 0xfffffff)
  t839 = (extract<31:0>(v9087) & 0xc02120d)
  t840 = (v9055 - v9026)
  t841 = (v9026 - v8995)
  t842 = ((extract<31:0>(v9065) + 0xe010906) + zext<?>(v9121))
  t843 = (v9127 - v9094)
  t844 = (v9138 - extract<31:0>(v9117))
  t845 = (v9147 & 0xfffffff)
  t846 = (v9127 & 0xfffffff)
  t847 = (v9094 + extract<31:0>(v9117))
  t848 = -(v9213)
  t849 = (v9222 & 0xfffffff)
  t850 = (v9172 - v9205)
  t851 = (v9205 - v9075)
  t852 = (((extract<7:0>(v9182) + zext<?>(v9291)) - (((((~(v9249) & ~(v9253)) == 1) ? 0x1 : 0x0) | ((((~(v9111) & ~(v9115)) == 1) ? 0x1 : 0x0) & ((v9236 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v9191) & 0xd5))) + 0xea)
  t853 = zext<?>(v9330)
  t854 = extract<63:56>(v9503)
  t855 = extract<55:48>(v9503)
  t856 = extract<47:40>(v9503)
  t857 = extract<39:32>(v9503)
  t858 = extract<31:24>(v9503)
  t859 = extract<23:16>(v9503)
  t860 = extract<15:8>(v9503)
  t861 = (extract<31:0>(v9571) & 0x294d1a)
  t862 = (v9586 - v9555)
  t863 = (extract<31:0>(v9608) | v9578)
  t864 = (v9555 - v9522)
  t865 = (extract<31:0>(v9564) + zext<?>(v9620))
  t866 = (v9626 - v9610)
  t867 = (v9635 + 0x14a68d)
  t868 = extract<63:56>(v9715)
  t869 = extract<55:48>(v9715)
  t870 = extract<47:40>(v9715)
  t871 = extract<39:32>(v9715)
  t872 = extract<63:56>(v9903)
  t873 = extract<55:48>(v9903)
  t874 = extract<47:40>(v9903)
  t875 = extract<39:32>(v9903)
  t876 = extract<31:24>(v9903)
  t877 = extract<23:16>(v9903)
  t878 = extract<15:8>(v9903)
  t879 = extract<63:56>(v10459)
  t880 = extract<55:48>(v10459)
  t881 = extract<47:40>(v10459)
  t882 = extract<39:32>(v10459)
  t883 = extract<31:24>(v10459)
  t884 = extract<23:16>(v10459)
  t885 = extract<15:8>(v10459)
  t886 = (((v5841 == 1) ? 0x1 : 0x0) & ((v5643 == 1) ? 0x1 : 0x0))
  t887 = zext<?>(v10484)
  t888 = (extract<31:0>(v10488) & v10485)
  t889 = extract<31:0>(v10507)
  t890 = extract<31:0>(v10526)
  t891 = ((((v8018 == 1) ? 0x1 : 0x0) & ((v7944 == 1) ? 0x1 : 0x0)) & ((v7868 == 1) ? 0x1 : 0x0))
  t892 = zext<?>(v10586)
  t893 = (v10587 & 0x1)
  t894 = extract<63:56>(v10657)
  t895 = extract<55:48>(v10657)
  t896 = extract<47:40>(v10657)
  t897 = extract<39:32>(v10657)
  t898 = extract<31:24>(v10657)
  t899 = extract<23:16>(v10657)
  t900 = extract<15:8>(v10657)
  t901 = extract<63:56>(v10670)
  t902 = extract<55:48>(v10670)
  t903 = extract<47:40>(v10670)
  t904 = extract<39:32>(v10670)
  t905 = extract<31:24>(v10670)
  t906 = extract<23:16>(v10670)
  t907 = extract<15:8>(v10670)
  t908 = extract<63:56>(v10683)
  t909 = extract<55:48>(v10683)
  t910 = extract<47:40>(v10683)
  t911 = extract<39:32>(v10683)
  t912 = extract<31:24>(v10683)
  t913 = extract<23:16>(v10683)
  t914 = extract<15:8>(v10683)
  t915 = extract<63:56>(v10010)
  t916 = extract<55:48>(v10010)
  t917 = extract<47:40>(v10010)
  t918 = extract<39:32>(v10010)
  t919 = extract<31:24>(v10010)
  t920 = extract<23:16>(v10010)
  t921 = extract<15:8>(v10010)
  t922 = extract<63:56>(v10082)
  t923 = extract<55:48>(v10082)
  t924 = extract<47:40>(v10082)
  t925 = extract<39:32>(v10082)
  t926 = extract<31:24>(v10082)
  t927 = extract<23:16>(v10082)
  t928 = extract<15:8>(v10082)
  t929 = extract<63:56>(v10385)
  t930 = extract<55:48>(v10385)
  t931 = extract<47:40>(v10385)
  t932 = extract<39:32>(v10385)
  t933 = extract<31:24>(v10385)
  t934 = extract<23:16>(v10385)
  t935 = extract<15:8>(v10385)
  t936 = extract<63:56>(v10409)
  t937 = extract<55:48>(v10409)
  t938 = extract<47:40>(v10409)
  t939 = extract<39:32>(v10409)
  t940 = extract<31:24>(v10409)
  t941 = extract<23:16>(v10409)
  t942 = extract<15:8>(v10409)
  t943 = extract<63:56>(v10804)
  t944 = extract<55:48>(v10804)
  t945 = extract<47:40>(v10804)
  t946 = extract<39:32>(v10804)
  t947 = extract<31:24>(v10804)
  t948 = extract<23:16>(v10804)
  t949 = extract<15:8>(v10804)
  t950 = extract<63:56>(v10796)
  t951 = extract<55:48>(v10796)
  t952 = extract<47:40>(v10796)
  t953 = extract<39:32>(v10796)
  t954 = extract<31:24>(v10796)
  t955 = extract<23:16>(v10796)
  t956 = extract<15:8>(v10796)
  t957 = extract<63:56>(v11353)
  t958 = extract<55:48>(v11353)
  t959 = extract<47:40>(v11353)
  t960 = extract<39:32>(v11353)
  t961 = extract<31:24>(v11353)
  t962 = extract<23:16>(v11353)
  t963 = extract<15:8>(v11353)
  t964 = extract<63:56>(v11498)
  t965 = extract<55:48>(v11498)
  t966 = extract<47:40>(v11498)
  t967 = extract<39:32>(v11498)
  t968 = extract<31:24>(v11498)
  t969 = extract<23:16>(v11498)
  t970 = extract<15:8>(v11498)
  t971 = extract<63:56>(v11527)
  t972 = extract<55:48>(v11527)
  t973 = extract<47:40>(v11527)
  t974 = extract<39:32>(v11527)
  t975 = extract<31:24>(v11527)
  t976 = extract<23:16>(v11527)
  t977 = extract<15:8>(v11527)
  t978 = concat(v10813, v10814, v10815, v10816, v10817, v10818, v10819, v10820, v11185, v11186, v11187, v11188, v11189, v11190, v11191, v11192)
  t979 = extract<63:56>(v11788)
  t980 = extract<55:48>(v11788)
  t981 = extract<47:40>(v11788)
  t982 = extract<39:32>(v11788)
  t983 = extract<31:24>(v11788)
  t984 = extract<23:16>(v11788)
  t985 = extract<15:8>(v11788)
  t986 = extract<63:56>(v11796)
  t987 = extract<55:48>(v11796)
  t988 = extract<47:40>(v11796)
  t989 = extract<39:32>(v11796)
  t990 = extract<31:24>(v11796)
  t991 = extract<23:16>(v11796)
  t992 = extract<15:8>(v11796)
  t993 = extract<63:56>(v11828)
  t994 = extract<55:48>(v11828)
  t995 = extract<47:40>(v11828)
  t996 = extract<39:32>(v11828)
  t997 = extract<31:24>(v11828)
  t998 = extract<23:16>(v11828)
  t999 = extract<15:8>(v11828)
  t1000 = extract<63:56>(v11826)
  t1001 = extract<55:48>(v11826)
  t1002 = extract<47:40>(v11826)
  t1003 = extract<39:32>(v11826)
  t1004 = extract<31:24>(v11826)
  t1005 = extract<23:16>(v11826)
  t1006 = extract<15:8>(v11826)
  t1007 = extract<63:56>(v11833)
  t1008 = extract<55:48>(v11833)
  t1009 = extract<47:40>(v11833)
  t1010 = extract<39:32>(v11833)
  t1011 = extract<31:24>(v11833)
  t1012 = extract<23:16>(v11833)
  t1013 = extract<15:8>(v11833)
  t1014 = extract<7:0>(v12007)
  t1015 = (0x2 * extract<7:0>(v12007))
  t1016 = (0x3 * extract<7:0>(v12007))
  t1017 = (0x4 * extract<7:0>(v12007))
  t1018 = (0x5 * extract<7:0>(v12007))
  t1019 = (0x6 * extract<7:0>(v12007))
  t1020 = (0x7 * extract<7:0>(v12007))
  t1021 = (0x8 * extract<7:0>(v12007))
  t1022 = (0x9 * extract<7:0>(v12007))
  t1023 = (0xa * extract<7:0>(v12007))
  t1024 = (0xb * extract<7:0>(v12007))
  t1025 = (0xc * extract<7:0>(v12007))
  t1026 = (0xd * extract<7:0>(v12007))
  t1027 = (0xe * extract<7:0>(v12007))
  t1028 = (0xf * extract<7:0>(v12007))
  t1029 = (0x10 * extract<7:0>(v12007))
  t1030 = (0x11 * extract<7:0>(v12007))
  t1031 = (0x12 * extract<7:0>(v12007))
  t1032 = (0x13 * extract<7:0>(v12007))
  t1033 = (0x14 * extract<7:0>(v12007))
  t1034 = (0x15 * extract<7:0>(v12007))
  t1035 = (0x16 * extract<7:0>(v12007))
  t1036 = (0x17 * extract<7:0>(v12007))
  t1037 = (0x18 * extract<7:0>(v12007))
  t1038 = (0x19 * extract<7:0>(v12007))
  t1039 = (0x1a * extract<7:0>(v12007))
  t1040 = (0x1b * extract<7:0>(v12007))
  t1041 = (0x1c * extract<7:0>(v12007))
  t1042 = (0x1d * extract<7:0>(v12007))
  t1043 = (0x1e * extract<7:0>(v12007))
  t1044 = (0x1f * extract<7:0>(v12007))
  t1045 = (0x20 * extract<7:0>(v12007))
  t1046 = (0x21 * extract<7:0>(v12007))
  t1047 = (0x22 * extract<7:0>(v12007))
  t1048 = (0x23 * extract<7:0>(v12007))
  t1049 = (0x24 * extract<7:0>(v12007))
  t1050 = (0x25 * extract<7:0>(v12007))
  t1051 = (0x26 * extract<7:0>(v12007))
  t1052 = (0x27 * extract<7:0>(v12007))
  t1053 = (0x28 * extract<7:0>(v12007))
  t1054 = (0x29 * extract<7:0>(v12007))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a2d580: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1411ba388: mov rbp, rsp
    rbp = v2770;

    // 0x1411ba392: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1411ba39d: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1411ba3a5: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1411ba3ee: mov rcx, r12
    rcx = v2673;

    // 0x1411ba3f1: mov r12, rsi
    r12 = v2867;

    // 0x1411ba3f4: mov r11, rsi
    r11 = v2867;

    // 0x1411ba3fe: mov rsi, r12
    rsi = v2875;

    // 0x1411ba411: imul rdx, rdi
    rdx = v2906;

    // 0x1411ba415: mov rbx, rdi
    rbx = v2865;

    // 0x1411ba433: mov r10, rdi
    r10 = v2959;

    // 0x1411ba475: mov rsi, qword ptr [rcx + 8]
    rsi = v2048;

    // 0x1411ba480: mov rax, qword ptr [rcx + 0x30]
    rax = v2050;

    // 0x1411ba48b: mov rax, qword ptr [rcx + 0x50]
    rax = v2054;

    // 0x1411ba496: mov rax, qword ptr [rcx + 0x88]
    rax = v2058;

    // 0x1411ba4a4: mov rax, qword ptr [rcx + 0xc0]
    rax = v2390;

    // 0x1411ba4b2: mov rax, qword ptr [rcx + 0xe8]
    rax = v2051;

    // 0x1411ba4c0: mov rax, qword ptr [rcx + 0xf0]
    rax = v2406;

    // 0x1411ba4ce: mov rax, qword ptr [rcx + 0x150]
    rax = v2403;

    // 0x1411ba4f8: mov rax, qword ptr [rcx + 0x170]
    rax = v2049;

    // 0x1411ba517: imul rax, rsi
    rax = t1;

    // 0x1411ba51b: mov rdx, rsi
    rdx = v3049;

    // 0x1411ba52c: mov rsi, rax
    rsi = v3204;

    // 0x1411ba52f: and rsi, rdi
    rsi = t2;

    // 0x1411ba532: lea r9, [rcx + rax]
    r9 = v3204;

    // 0x1411ba536: and r9, rdi
    r9 = t3;

    // 0x1411ba539: mov r10, rcx
    r10 = v3193;

    // 0x1411ba540: mov r8, rax
    r8 = v3204;

    // 0x1411ba547: shr r8, 0x27
    r8 = t4;

    // 0x1411ba54f: add r10d, r8d
    r10 = t5;

    // 0x1411ba55c: lea rsi, [rcx + rax]
    rsi = v3204;

    // 0x1411ba560: add rsi, 0x24
    rsi = t6;

    // 0x1411ba564: and rsi, rdi
    rsi = t7;

    // 0x1411ba56b: adc r8d, r10d
    r8 = t8;

    // 0x1411ba56e: shl r8, 0x27
    r8 = t9;

    // 0x1411ba572: or r8, rsi
    r8 = t10;

    // 0x1411ba575: mov r10, r11
    r10 = v2873;

    // 0x1411ba578: sub r10, r8
    r10 = t11;

    // 0x1411ba57b: imul r10, rbx
    r10 = v3357;

    // 0x1411ba58c: imul rax, rdx
    rax = t12;

    // 0x1411ba596: mov edx, eax
    rdx = t13;

    // 0x1411ba598: and edx, r9d
    rdx = t14;

    // 0x1411ba59b: mov r15d, edx
    r15 = t14;

    // 0x1411ba5a1: lea esi, [rcx + rax]
    rsi = t15;

    // 0x1411ba5a4: and esi, r9d
    rsi = t16;

    // 0x1411ba5a7: lea r11d, [rcx + rax]
    r11 = t17;

    // 0x1411ba5ab: add r11d, 0x30
    r11 = t18;

    // 0x1411ba5af: mov rdx, rax
    rdx = v3378;

    // 0x1411ba5b2: and r11d, r9d
    r11 = t19;

    // 0x1411ba5b5: mov r13, rcx
    r13 = v3193;

    // 0x1411ba5bc: mov r14, rax
    r14 = v3378;

    // 0x1411ba5bf: shr r14, 0x1c
    r14 = t20;

    // 0x1411ba5c3: mov edi, r14d
    rdi = t21;

    // 0x1411ba5c6: and edi, r9d
    rdi = t22;

    // 0x1411ba5d7: lea r15d, [r14 + r13]
    r15 = t23;

    // 0x1411ba5db: and r15d, r9d
    r15 = t24;

    // 0x1411ba5e4: adc esi, r14d
    rsi = t25;

    // 0x1411ba5e7: mov eax, esi
    rax = t25;

    // 0x1411ba5e9: shl rsi, 0x1c
    rsi = t26;

    // 0x1411ba5ed: or r11, rsi
    r11 = t27;

    // 0x1411ba5f0: and eax, r9d
    rax = t28;

    // 0x1411ba5f7: mov rsi, rdx
    rsi = v3427;

    // 0x1411ba5fa: mov r9, rdx
    r9 = v3427;

    // 0x1411ba5fd: shr rsi, 0x38
    rsi = t29;

    // 0x1411ba604: adc cl, sil
    rcx = t30;

    // 0x1411ba60a: seta al
    rax = t31;

    // 0x1411ba614: sete r15b
    r15 = t32;

    // 0x1411ba61d: add bl, cl
    rbx = t30;

    // 0x1411ba61f: movzx eax, bl
    rax = t33;

    // 0x1411ba622: shl rax, 0x38
    rax = t34;

    // 0x1411ba630: and r11, rcx
    r11 = t35;

    // 0x1411ba633: sub r11, r8
    r11 = t36;

    // 0x1411ba636: add r11, rax
    r11 = t37;

    // 0x1411ba639: lea rax, [r10 + r8]
    rax = t38;

    // 0x1411ba63d: sub r11, r10
    r11 = t39;

    // 0x1411ba640: mov r15, qword ptr [rbp - 0x28]
    r15 = v2959;

    // 0x1411ba648: mov al, byte ptr [r11 + rax]
    rax = t40;

    // 0x1411ba656: mov r13, qword ptr [rbp - 0x20]
    r13 = v2807;

    // 0x1411ba66d: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2865;

    // 0x1411ba671: imul rcx, rbx
    rcx = v3702;

    // 0x1411ba6a0: add r8, r11
    r8 = v3759;

    // 0x1411ba6b1: mov r8, r11
    r8 = v3781;

    // 0x1411ba6b8: add r8d, dword ptr [rbp - 0x48]
    r8 = t41;

    // 0x1411ba6bc: mov rdi, r11
    rdi = v3781;

    // 0x1411ba6cc: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3204;

    // 0x1411ba6d0: lea r10, [r11 + rdx]
    r10 = v3812;

    // 0x1411ba6d4: and r10, r12
    r10 = t42;

    // 0x1411ba6dc: seta cl
    rcx = t43;

    // 0x1411ba6df: lea rdi, [r11 + rdx]
    rdi = v3812;

    // 0x1411ba6e3: add rdi, 0x24
    rdi = t44;

    // 0x1411ba6e7: and rdi, r12
    rdi = t45;

    // 0x1411ba6ee: adc ecx, r8d
    rcx = t46;

    // 0x1411ba6f1: shl rcx, 0x27
    rcx = t47;

    // 0x1411ba6f5: or rcx, rdi
    rcx = t48;

    // 0x1411ba6ff: sub rdx, rcx
    rdx = t49;

    // 0x1411ba702: imul rdx, rbx
    rdx = v3890;

    // 0x1411ba70a: mov r12, r11
    r12 = v3781;

    // 0x1411ba70d: lea ebx, [r11 + r9]
    rbx = t50;

    // 0x1411ba717: and ebx, r8d
    rbx = t51;

    // 0x1411ba71a: lea edi, [r11 + r9]
    rdi = t52;

    // 0x1411ba71e: add edi, 0x30
    rdi = t53;

    // 0x1411ba721: and edi, r8d
    rdi = t54;

    // 0x1411ba72a: mov r10, r12
    r10 = v3913;

    // 0x1411ba73b: seta r8b
    r8 = t55;

    // 0x1411ba73f: add r10d, r8d
    r10 = t56;

    // 0x1411ba742: lea r9d, [r10 + r14]
    r9 = t57;

    // 0x1411ba746: and r9d, r11d
    r9 = t58;

    // 0x1411ba74b: adc r14d, r10d
    r14 = t59;

    // 0x1411ba74e: mov ebx, r14d
    rbx = t59;

    // 0x1411ba751: shl r14, 0x1c
    r14 = t60;

    // 0x1411ba755: or rdi, r14
    rdi = t61;

    // 0x1411ba758: and ebx, r11d
    rbx = t62;

    // 0x1411ba75b: mov r11, r12
    r11 = v3913;

    // 0x1411ba765: adc r11b, sil
    r11 = t63;

    // 0x1411ba76c: seta bl
    rbx = t64;

    // 0x1411ba776: sete sil
    rsi = t65;

    // 0x1411ba77a: and r8b, sil
    r8 = t66;

    // 0x1411ba77d: or r8b, bl
    r8 = t67;

    // 0x1411ba780: add r8b, r11b
    r8 = t68;

    // 0x1411ba783: movzx esi, r8b
    rsi = t69;

    // 0x1411ba787: shl rsi, 0x38
    rsi = t70;

    // 0x1411ba795: and rdi, r8
    rdi = t71;

    // 0x1411ba798: sub rdi, rcx
    rdi = t72;

    // 0x1411ba79b: add rdi, rsi
    rdi = t73;

    // 0x1411ba7a8: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3128;

    // 0x1411ba7ba: mov esi, eax
    rsi = t74;

    // 0x1411ba7bc: and sil, r14b
    rsi = t75;

    // 0x1411ba7bf: add sil, sil
    rsi = t75;

    // 0x1411ba7c2: lea ebx, [rax + r14]
    rbx = t76;

    // 0x1411ba7c6: mov r10d, ebx
    r10 = t76;

    // 0x1411ba7c9: sub bl, sil
    rbx = t77;

    // 0x1411ba7cc: sub rdi, rdx
    rdi = t78;

    // 0x1411ba7d3: mov r11d, eax
    r11 = t79;

    // 0x1411ba7d6: and r11b, 0x1f
    r11 = t80;

    // 0x1411ba7da: and r10b, 0x1f
    r10 = t81;

    // 0x1411ba7de: mov r8d, eax
    r8 = t82;

    // 0x1411ba7e1: shr r8b, 5
    r8 = t83;

    // 0x1411ba7ec: mov r9d, eax
    r9 = t84;

    // 0x1411ba7ef: shr r9b, 4
    r9 = t85;

    // 0x1411ba800: and bl, 0x1f
    rbx = t77;

    // 0x1411ba825: lea r10d, [rax + r14]
    r10 = t86;

    // 0x1411ba829: and al, r14b
    rax = t40;

    // 0x1411ba82c: add al, al
    rax = t40;

    // 0x1411ba82e: mov ebx, r10d
    rbx = t86;

    // 0x1411ba831: sub r10b, al
    r10 = t87;

    // 0x1411ba845: and bl, 0x1f
    rbx = t88;

    // 0x1411ba854: and r10b, 0x1f
    r10 = t87;

    // 0x1411ba85e: lea r8, [rdx + rcx]
    r8 = t89;

    // 0x1411ba87c: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2805;

    // 0x1411ba8a1: mov r14, qword ptr [rbp - 0x18]
    r14 = v3204;

    // 0x1411ba8a5: mov r10, r14
    r10 = v4518;

    // 0x1411ba8a8: xor r10, r9
    r10 = t90;

    // 0x1411ba8ab: imul r10, r9
    r10 = t91;

    // 0x1411ba8af: mov rcx, r10
    rcx = v4529;

    // 0x1411ba8b2: shr rcx, 0x3c
    rcx = t92;

    // 0x1411ba8b6: mov r11, r10
    r11 = v4529;

    // 0x1411ba8b9: shr r11, 0x20
    r11 = t93;

    // 0x1411ba8bd: shr r11, cl
    r11 = t94;

    // 0x1411ba8c0: xor r11, r10
    r11 = t95;

    // 0x1411ba8c3: mov r15, r11
    r15 = v4558;

    // 0x1411ba8d0: mov rbx, r14
    rbx = v4518;

    // 0x1411ba8d3: xor rbx, r11
    rbx = t96;

    // 0x1411ba8d6: imul rbx, r11
    rbx = t97;

    // 0x1411ba8da: mov rcx, rbx
    rcx = v4578;

    // 0x1411ba8dd: shr rcx, 0x3c
    rcx = t98;

    // 0x1411ba8e1: mov r10, rbx
    r10 = v4578;

    // 0x1411ba8e4: shr r10, 0x20
    r10 = t99;

    // 0x1411ba8e8: shr r10, cl
    r10 = t100;

    // 0x1411ba8eb: imul r15, r9
    r15 = t101;

    // 0x1411ba8ef: xor r10, rbx
    r10 = t102;

    // 0x1411ba8f2: imul r10, r11
    r10 = t103;

    // 0x1411ba8f6: xor r10, r15
    r10 = t104;

    // 0x1411ba903: mov r11, r14
    r11 = v4518;

    // 0x1411ba906: xor r11, r9
    r11 = t105;

    // 0x1411ba909: imul r11, r9
    r11 = t106;

    // 0x1411ba90d: mov rcx, r11
    rcx = v4640;

    // 0x1411ba910: shr rcx, 0x3c
    rcx = t107;

    // 0x1411ba914: mov rbx, r11
    rbx = v4640;

    // 0x1411ba917: shr rbx, 0x20
    rbx = t108;

    // 0x1411ba91b: shr rbx, cl
    rbx = t109;

    // 0x1411ba928: xor rcx, r10
    rcx = t110;

    // 0x1411ba92b: mov r10, rcx
    r10 = v4671;

    // 0x1411ba935: xor rbx, r11
    rbx = t111;

    // 0x1411ba938: imul rbx, r9
    rbx = t112;

    // 0x1411ba93c: xor rbx, r15
    rbx = t113;

    // 0x1411ba950: xor rcx, rbx
    rcx = t114;

    // 0x1411ba965: or rcx, r10
    rcx = t115;

    // 0x1411ba968: sete sil
    rsi = t116;

    // 0x1411ba976: mov r10, r14
    r10 = v4518;

    // 0x1411ba979: xor r10, r9
    r10 = t117;

    // 0x1411ba97c: imul r10, r9
    r10 = t118;

    // 0x1411ba980: mov rcx, r10
    rcx = v4787;

    // 0x1411ba983: shr rcx, 0x3c
    rcx = t119;

    // 0x1411ba987: mov r11, r10
    r11 = v4787;

    // 0x1411ba98a: shr r11, 0x20
    r11 = t120;

    // 0x1411ba98e: shr r11, cl
    r11 = t121;

    // 0x1411ba995: xor r11, r10
    r11 = t122;

    // 0x1411ba998: imul r11, r9
    r11 = t123;

    // 0x1411ba99c: xor r11, r15
    r11 = t124;

    // 0x1411ba9a9: xor rax, r11
    rax = t125;

    // 0x1411ba9b8: sete al
    rax = t126;

    // 0x1411ba9bb: and eax, esi
    rax = t127;

    // 0x1411ba9bd: imul rdx, rax
    rdx = t128;

    // 0x1411ba9c1: mov rsi, rax
    rsi = v4863;

    // 0x1411ba9cb: mov rcx, r10
    rcx = v4876;

    // 0x1411ba9d1: mov rax, rcx
    rax = v4880;

    // 0x1411ba9d4: mov rbx, rcx
    rbx = v4880;

    // 0x1411ba9d7: sub rax, rdx
    rax = t129;

    // 0x1411ba9da: add rdx, r12
    rdx = t130;

    // 0x1411ba9dd: mov r11, qword ptr [rbp - 0x68]
    r11 = v2865;

    // 0x1411ba9e1: imul rax, r11
    rax = v4892;

    // 0x1411ba9ef: mov r15, r13
    r15 = v3683;

    // 0x1411baa3d: mov r13, qword ptr [rbp - 0x10]
    r13 = v4479;

    // 0x1411baa51: imul rcx, rsi
    rcx = t131;

    // 0x1411baa55: mov rax, rbx
    rax = v4890;

    // 0x1411baa58: sub rax, rcx
    rax = t132;

    // 0x1411baa5b: add rcx, r12
    rcx = t133;

    // 0x1411baa5e: imul rax, r11
    rax = v5043;

    // 0x1411baa84: imul rcx, rsi
    rcx = t134;

    // 0x1411baa88: mov rax, rbx
    rax = v4890;

    // 0x1411baa8b: sub rax, rcx
    rax = t135;

    // 0x1411baa8e: add rcx, r12
    rcx = t136;

    // 0x1411baa91: imul rax, r11
    rax = v5115;

    // 0x1411baab7: imul rcx, rsi
    rcx = t137;

    // 0x1411baabb: mov rax, rbx
    rax = v4890;

    // 0x1411baabe: sub rax, rcx
    rax = t138;

    // 0x1411baac1: add rcx, r12
    rcx = t139;

    // 0x1411baac4: imul rax, r11
    rax = v5187;

    // 0x1411baaea: imul rcx, rsi
    rcx = t140;

    // 0x1411baaee: mov rax, rbx
    rax = v4890;

    // 0x1411baaf1: sub rax, rcx
    rax = t141;

    // 0x1411baaf4: add rcx, r12
    rcx = t142;

    // 0x1411baaf7: imul rax, r11
    rax = v5259;

    // 0x1411bab1d: imul rcx, rsi
    rcx = t143;

    // 0x1411bab25: mov rax, rbx
    rax = v4890;

    // 0x1411bab2c: sub rax, rcx
    rax = t144;

    // 0x1411bab2f: add rcx, r12
    rcx = t145;

    // 0x1411bab32: imul rax, r11
    rax = v5353;

    // 0x1411bab58: imul rcx, rsi
    rcx = t146;

    // 0x1411bab5c: mov rax, rbx
    rax = v4890;

    // 0x1411bab5f: sub rax, rcx
    rax = t147;

    // 0x1411bab62: add rcx, r12
    rcx = t148;

    // 0x1411bab65: imul rax, r11
    rax = v5425;

    // 0x1411baba5: mov r8, qword ptr [rbp - 0x30]
    r8 = v3561;

    // 0x1411baba9: mov rdi, r8
    rdi = v5505;

    // 0x1411babac: xor rdi, rsi
    rdi = t149;

    // 0x1411babaf: imul rdi, rsi
    rdi = t150;

    // 0x1411babb3: mov rcx, rdi
    rcx = v5516;

    // 0x1411babb6: shr rcx, 0x3c
    rcx = t151;

    // 0x1411babba: mov r9, rdi
    r9 = v5516;

    // 0x1411babbd: shr r9, 0x20
    r9 = t152;

    // 0x1411babc1: shr r9, cl
    r9 = t153;

    // 0x1411babd1: xor r9, rdi
    r9 = t154;

    // 0x1411babd4: imul r9, rsi
    r9 = t155;

    // 0x1411babe2: mov rsi, r8
    rsi = v5505;

    // 0x1411babe5: xor rsi, rdx
    rsi = t156;

    // 0x1411babe8: imul rsi, rdx
    rsi = t157;

    // 0x1411babec: mov rcx, rsi
    rcx = v5577;

    // 0x1411babef: shr rcx, 0x3c
    rcx = t158;

    // 0x1411babf3: mov rdi, rsi
    rdi = v5577;

    // 0x1411babf6: shr rdi, 0x20
    rdi = t159;

    // 0x1411babfa: shr rdi, cl
    rdi = t160;

    // 0x1411babfd: xor rdi, rsi
    rdi = t161;

    // 0x1411bac00: imul rdi, rdx
    rdi = t162;

    // 0x1411bac04: mov r13, r12
    r13 = v4475;

    // 0x1411bac07: mov rdx, r12
    rdx = v4475;

    // 0x1411bac0d: xor rdi, r9
    rdi = t163;

    // 0x1411bac1a: xor rcx, rdi
    rcx = t164;

    // 0x1411bac24: sete bl
    rbx = t165;

    // 0x1411bac34: mov rdi, r8
    rdi = v5505;

    // 0x1411bac37: mov r10, r8
    r10 = v5505;

    // 0x1411bac3a: xor rdi, rsi
    rdi = t166;

    // 0x1411bac3d: imul rdi, rsi
    rdi = t167;

    // 0x1411bac41: mov rcx, rdi
    rcx = v5675;

    // 0x1411bac44: shr rcx, 0x3c
    rcx = t168;

    // 0x1411bac48: mov r8, rdi
    r8 = v5675;

    // 0x1411bac4b: shr r8, 0x20
    r8 = t169;

    // 0x1411bac4f: shr r8, cl
    r8 = t170;

    // 0x1411bac52: xor r8, rdi
    r8 = t171;

    // 0x1411bac55: imul r8, rsi
    r8 = t172;

    // 0x1411bac59: xor r8, r9
    r8 = t173;

    // 0x1411bac5c: mov r11, r9
    r11 = v5562;

    // 0x1411bac72: xor r14, r8
    r14 = t174;

    // 0x1411bac75: sete cl
    rcx = t175;

    // 0x1411bac78: mov r9, rcx
    r9 = v5751;

    // 0x1411bac8c: mov rdi, r10
    rdi = v5666;

    // 0x1411bac8f: xor rdi, rsi
    rdi = t176;

    // 0x1411bac92: imul rdi, rsi
    rdi = t177;

    // 0x1411bac96: mov rcx, rdi
    rcx = v5777;

    // 0x1411bac99: shr rcx, 0x3c
    rcx = t178;

    // 0x1411bac9d: mov r8, rdi
    r8 = v5777;

    // 0x1411baca0: shr r8, 0x20
    r8 = t179;

    // 0x1411baca4: shr r8, cl
    r8 = t180;

    // 0x1411baca7: xor r8, rdi
    r8 = t181;

    // 0x1411bacaa: imul r8, rsi
    r8 = t182;

    // 0x1411bacae: mov ecx, r9d
    rcx = t183;

    // 0x1411bacb1: and cl, bl
    rcx = t184;

    // 0x1411bacb3: xor r8, r11
    r8 = t185;

    // 0x1411bacc0: xor r9, r8
    r9 = t186;

    // 0x1411bacc8: sete sil
    rsi = t187;

    // 0x1411bacd2: movzx ecx, cl
    rcx = t188;

    // 0x1411bacd5: and ecx, esi
    rcx = t189;

    // 0x1411bacdb: imul rcx, rax
    rcx = t190;

    // 0x1411bacdf: add rcx, rdx
    rcx = t191;

    // 0x1411bacef: mov rax, r13
    rax = v5617;

    // 0x1411bacf2: mov r15, qword ptr [rbp - 0x50]
    r15 = v2805;

    // 0x1411bad0d: mov r13, qword ptr [rbp - 0x28]
    r13 = v2959;

    // 0x1411bad1c: mov r8, qword ptr [rcx + rax]
    r8 = v5467;

    // 0x1411bad2a: mov rdi, r8
    rdi = v5947;

    // 0x1411bad34: mov rcx, rdi
    rcx = v5960;

    // 0x1411bad3b: mov rax, rdi
    rax = v5960;

    // 0x1411bad52: mov rdi, r8
    rdi = v5947;

    // 0x1411bad5c: mov rcx, rdi
    rcx = v6007;

    // 0x1411bad63: mov rdx, rdi
    rdx = v6007;

    // 0x1411bada1: mov rsi, r8
    rsi = v5947;

    // 0x1411badb2: mov rcx, rsi
    rcx = v6108;

    // 0x1411badb9: mov rdi, rsi
    rdi = v6108;

    // 0x1411badf1: mov rcx, r8
    rcx = v6180;

    // 0x1411badf8: mov rdi, r8
    rdi = v6180;

    // 0x1411bae27: or r9, r14
    r9 = t192;

    // 0x1411bae39: or r9, qword ptr [rbp - 0xa0]
    r9 = t193;

    // 0x1411bae40: setne r14b
    r14 = t194;

    // 0x1411bae5e: or r14, rax
    r14 = v6301;

    // 0x1411bae61: imul r11, r14
    r11 = t195;

    // 0x1411bae65: add rcx, r11
    rcx = t196;

    // 0x1411bae7a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2807;

    // 0x1411bae9f: mov rax, qword ptr [rbp - 0x38]
    rax = v5902;

    // 0x1411baebd: mov r11, rsi
    r11 = v6354;

    // 0x1411baec7: mov rcx, r11
    rcx = v6425;

    // 0x1411baece: mov rax, r11
    rax = v6425;

    // 0x1411baee5: mov r13, rsi
    r13 = v6354;

    // 0x1411baeef: mov rcx, r13
    rcx = v6472;

    // 0x1411baef6: mov rbx, r13
    rbx = v6472;

    // 0x1411baf18: mov r11, rsi
    r11 = v6354;

    // 0x1411baf22: mov rcx, r11
    rcx = v6534;

    // 0x1411baf29: mov r13, r11
    r13 = v6534;

    // 0x1411baf57: mov r15, qword ptr [rbp - 0x48]
    r15 = v4874;

    // 0x1411baf5b: imul r9, r15
    r9 = t197;

    // 0x1411baf5f: mov r12, qword ptr [rbp - 0x78]
    r12 = v4890;

    // 0x1411baf63: sub r12, r9
    r12 = t198;

    // 0x1411baf66: imul r12, qword ptr [rbp - 0x68]
    r12 = v6607;

    // 0x1411baf72: add r10, r9
    r10 = t199;

    // 0x1411baf75: add r10, r12
    r10 = t200;

    // 0x1411baf91: mov r11, rsi
    r11 = v6354;

    // 0x1411bafa2: mov rcx, r11
    rcx = v6686;

    // 0x1411bafa9: mov r13, r11
    r13 = v6686;

    // 0x1411bafd8: or rax, r14
    rax = v6331;

    // 0x1411bafdb: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4479;

    // 0x1411bafe2: sub rdx, r9
    rdx = t201;

    // 0x1411bafe5: sub rdx, r12
    rdx = t202;

    // 0x1411baff2: add rcx, rdx
    rcx = t203;

    // 0x1411baff5: imul rdi, rax
    rdi = t204;

    // 0x1411baff9: add rcx, rdi
    rcx = t205;

    // 0x1411baffc: mov r13, rcx
    r13 = v6812;

    // 0x1411bafff: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2807;

    // 0x1411bb021: mov r11, rdx
    r11 = v6822;

    // 0x1411bb024: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3102;

    // 0x1411bb02e: mov rdx, rsi
    rdx = v6841;

    // 0x1411bb04e: mov r14, qword ptr [rbp - 0x28]
    r14 = v2959;

    // 0x1411bb056: add rdx, rsi
    rdx = v6902;

    // 0x1411bb067: mov r8, qword ptr [rbp - 0x60]
    r8 = v3019;

    // 0x1411bb06e: imul r8, r15
    r8 = t206;

    // 0x1411bb072: mov r10, r15
    r10 = v6599;

    // 0x1411bb085: sub rcx, r8
    rcx = t207;

    // 0x1411bb092: add rdx, rcx
    rdx = t208;

    // 0x1411bb0a2: mov r15, qword ptr [rbp - 0x38]
    r15 = v5902;

    // 0x1411bb0b6: imul rsi, rax
    rsi = t209;

    // 0x1411bb0bd: add r9, r8
    r9 = t210;

    // 0x1411bb0c0: sub rcx, r8
    rcx = t211;

    // 0x1411bb0c3: mov r8, qword ptr [rbp - 0x68]
    r8 = v2865;

    // 0x1411bb0c7: imul rdx, r8
    rdx = v6980;

    // 0x1411bb0cb: add r9, rdx
    r9 = t212;

    // 0x1411bb0d5: sub rcx, rdx
    rcx = t213;

    // 0x1411bb0e2: add rax, rcx
    rax = t214;

    // 0x1411bb0e5: add rax, rsi
    rax = t215;

    // 0x1411bb0e8: mov r15, rax
    r15 = v7088;

    // 0x1411bb0eb: mov rax, rdi
    rax = v6870;

    // 0x1411bb0ee: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3076;

    // 0x1411bb0f5: sub rax, rsi
    rax = t216;

    // 0x1411bb105: add rcx, rax
    rcx = t217;

    // 0x1411bb112: add rdx, rcx
    rdx = t218;

    // 0x1411bb122: mov rbx, r11
    rbx = v6868;

    // 0x1411bb125: add rcx, rax
    rcx = t219;

    // 0x1411bb128: imul rdx, r8
    rdx = v7129;

    // 0x1411bb12c: mov r11, r8
    r11 = v7045;

    // 0x1411bb12f: sub rcx, rdx
    rcx = t220;

    // 0x1411bb13c: add rax, rcx
    rax = t221;

    // 0x1411bb13f: add rdx, rsi
    rdx = t222;

    // 0x1411bb146: add rax, rdx
    rax = v7180;

    // 0x1411bb15a: mov r12, qword ptr [rbp - 0x70]
    r12 = v3913;

    // 0x1411bb15e: mov rax, r12
    rax = v7213;

    // 0x1411bb161: xor rax, rdx
    rax = v7211;

    // 0x1411bb168: mov rcx, rax
    rcx = v7224;

    // 0x1411bb16f: mov rsi, rax
    rsi = v7224;

    // 0x1411bb176: shr rsi, cl
    rsi = v7239;

    // 0x1411bb186: mov r8, r12
    r8 = v7213;

    // 0x1411bb189: xor r8, rdi
    r8 = v7260;

    // 0x1411bb190: mov rcx, r8
    rcx = v7271;

    // 0x1411bb197: mov rax, r8
    rax = v7271;

    // 0x1411bb1b9: mov r8, r12
    r8 = v7213;

    // 0x1411bb1bc: xor r8, rdi
    r8 = v7322;

    // 0x1411bb1c3: mov rcx, r8
    rcx = v7333;

    // 0x1411bb1ca: mov r9, r8
    r9 = v7333;

    // 0x1411bb202: mov r8, r12
    r8 = v7213;

    // 0x1411bb205: xor r8, rsi
    r8 = v7399;

    // 0x1411bb20c: mov rcx, r8
    rcx = v7410;

    // 0x1411bb213: mov r9, r8
    r9 = v7410;

    // 0x1411bb25d: mov r9, r12
    r9 = v7213;

    // 0x1411bb260: xor r9, rdi
    r9 = v7512;

    // 0x1411bb267: mov rcx, r9
    rcx = v7523;

    // 0x1411bb26e: mov r8, r9
    r8 = v7523;

    // 0x1411bb299: mov rdi, rax
    rdi = v7584;

    // 0x1411bb2aa: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3204;

    // 0x1411bb2ae: xor rsi, rax
    rsi = t223;

    // 0x1411bb2b1: imul rsi, rax
    rsi = t224;

    // 0x1411bb2b5: mov rcx, rsi
    rcx = v7615;

    // 0x1411bb2b8: shr rcx, 0x3c
    rcx = t225;

    // 0x1411bb2bc: mov r8, rsi
    r8 = v7615;

    // 0x1411bb2bf: shr r8, 0x20
    r8 = t226;

    // 0x1411bb2c3: shr r8, cl
    r8 = t227;

    // 0x1411bb2c6: xor r8, rsi
    r8 = t228;

    // 0x1411bb2c9: imul r8, rax
    r8 = t229;

    // 0x1411bb2cd: xor r8, qword ptr [rbp - 0xa8]
    r8 = t230;

    // 0x1411bb2df: mov rcx, r8
    rcx = v7655;

    // 0x1411bb2e2: sub rcx, rdx
    rcx = v7677;

    // 0x1411bb2ef: add rax, rcx
    rax = t231;

    // 0x1411bb2fc: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3089;

    // 0x1411bb303: mov r8, r15
    r8 = v7699;

    // 0x1411bb306: xor r8, rdi
    r8 = t232;

    // 0x1411bb309: imul r8, rdi
    r8 = t233;

    // 0x1411bb30d: mov rcx, r8
    rcx = v7710;

    // 0x1411bb310: shr rcx, 0x3c
    rcx = t234;

    // 0x1411bb314: mov rsi, r8
    rsi = v7710;

    // 0x1411bb317: shr rsi, 0x20
    rsi = t235;

    // 0x1411bb31b: shr rsi, cl
    rsi = t236;

    // 0x1411bb31e: imul rax, r10
    rax = t237;

    // 0x1411bb322: add rax, rdx
    rax = v7739;

    // 0x1411bb325: xor rsi, r8
    rsi = t238;

    // 0x1411bb328: imul rsi, rdi
    rsi = t239;

    // 0x1411bb336: mov rdi, r15
    rdi = v7699;

    // 0x1411bb339: mov r9, r15
    r9 = v7699;

    // 0x1411bb33c: xor rdi, rdx
    rdi = t240;

    // 0x1411bb33f: imul rdi, rdx
    rdi = t241;

    // 0x1411bb343: mov rcx, rdi
    rcx = v7775;

    // 0x1411bb346: shr rcx, 0x3c
    rcx = t242;

    // 0x1411bb34a: mov r8, rdi
    r8 = v7775;

    // 0x1411bb34d: shr r8, 0x20
    r8 = t243;

    // 0x1411bb351: shr r8, cl
    r8 = t244;

    // 0x1411bb354: xor r8, rdi
    r8 = t245;

    // 0x1411bb357: imul r8, rdx
    r8 = t246;

    // 0x1411bb35e: mov r13, r11
    r13 = v7160;

    // 0x1411bb36d: sub r15, rax
    r15 = t247;

    // 0x1411bb377: imul r15, rcx
    r15 = v7828;

    // 0x1411bb37b: xor r8, rsi
    r8 = t248;

    // 0x1411bb38b: sete r12b
    r12 = t249;

    // 0x1411bb39d: mov rdx, r9
    rdx = v7766;

    // 0x1411bb3a0: mov r8, r9
    r8 = v7766;

    // 0x1411bb3a3: xor r8, rdi
    r8 = t250;

    // 0x1411bb3a6: imul r8, rdi
    r8 = t251;

    // 0x1411bb3aa: mov rcx, r8
    rcx = v7889;

    // 0x1411bb3ad: shr rcx, 0x3c
    rcx = t252;

    // 0x1411bb3b1: mov r9, r8
    r9 = v7889;

    // 0x1411bb3b4: shr r9, 0x20
    r9 = t253;

    // 0x1411bb3b8: shr r9, cl
    r9 = t254;

    // 0x1411bb3bb: xor r9, r8
    r9 = t255;

    // 0x1411bb3be: imul r9, rdi
    r9 = t256;

    // 0x1411bb3c2: xor r9, rsi
    r9 = t257;

    // 0x1411bb3d2: sete r14b
    r14 = t258;

    // 0x1411bb3e4: mov r8, rdx
    r8 = v7878;

    // 0x1411bb3e7: xor r8, rdi
    r8 = t259;

    // 0x1411bb3ea: imul r8, rdi
    r8 = t260;

    // 0x1411bb3ee: mov rcx, r8
    rcx = v7963;

    // 0x1411bb3f1: shr rcx, 0x3c
    rcx = t261;

    // 0x1411bb3f5: mov r9, r8
    r9 = v7963;

    // 0x1411bb3f8: shr r9, 0x20
    r9 = t262;

    // 0x1411bb3fc: shr r9, cl
    r9 = t263;

    // 0x1411bb3ff: xor r9, r8
    r9 = t264;

    // 0x1411bb402: imul r9, rdi
    r9 = t265;

    // 0x1411bb406: xor r9, rsi
    r9 = t266;

    // 0x1411bb416: sete r10b
    r10 = t267;

    // 0x1411bb428: mov r8, rdx
    r8 = v7878;

    // 0x1411bb42b: xor r8, rdi
    r8 = t268;

    // 0x1411bb42e: imul r8, rdi
    r8 = t269;

    // 0x1411bb432: mov rcx, r8
    rcx = v8037;

    // 0x1411bb435: shr rcx, 0x3c
    rcx = t270;

    // 0x1411bb439: mov r9, r8
    r9 = v8037;

    // 0x1411bb43c: shr r9, 0x20
    r9 = t271;

    // 0x1411bb440: shr r9, cl
    r9 = t272;

    // 0x1411bb443: xor r9, r8
    r9 = t273;

    // 0x1411bb446: imul r9, rdi
    r9 = t274;

    // 0x1411bb44a: xor r9, rsi
    r9 = t275;

    // 0x1411bb454: mov rcx, r9
    rcx = v8077;

    // 0x1411bb457: sub rcx, rax
    rcx = t276;

    // 0x1411bb45a: sub rcx, r15
    rcx = t277;

    // 0x1411bb467: add r8, rcx
    r8 = t278;

    // 0x1411bb474: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6354;

    // 0x1411bb47b: mov rdi, rdx
    rdi = v8125;

    // 0x1411bb485: mov rcx, rdi
    rcx = v8136;

    // 0x1411bb48c: mov r9, rdi
    r9 = v8136;

    // 0x1411bb4a3: mov rbx, rdx
    rbx = v8125;

    // 0x1411bb4ad: mov rcx, rbx
    rcx = v8183;

    // 0x1411bb4b4: mov r11, rbx
    r11 = v8183;

    // 0x1411bb4c9: and r14b, r12b
    r14 = t279;

    // 0x1411bb4cc: and r14b, r10b
    r14 = t280;

    // 0x1411bb4cf: movzx ecx, r14b
    rcx = t281;

    // 0x1411bb4d3: and ecx, r13d
    rcx = t282;

    // 0x1411bb4da: imul r8, rcx
    r8 = t283;

    // 0x1411bb4de: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2792;

    // 0x1411bb4e5: lea rdi, [rax + rcx]
    rdi = t284;

    // 0x1411bb4e9: lea rsi, [r15 + r8]
    rsi = t285;

    // 0x1411bb4ed: add rdi, rsi
    rdi = t286;

    // 0x1411bb4f0: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2959;

    // 0x1411bb4f4: mov r12, qword ptr [rbp - 0x20]
    r12 = v2807;

    // 0x1411bb4fb: add rsi, rax
    rsi = t287;

    // 0x1411bb4fe: neg rsi
    rsi = t288;

    // 0x1411bb50c: add rdi, rsi
    rdi = v8274;

    // 0x1411bb51f: sete r10b
    r10 = t289;

    // 0x1411bb531: mov rbx, rdx
    rbx = v8125;

    // 0x1411bb53b: mov rcx, rbx
    rcx = v8368;

    // 0x1411bb542: mov r14, rbx
    r14 = v8368;

    // 0x1411bb57c: mov rcx, rdx
    rcx = v8440;

    // 0x1411bb583: mov rbx, rdx
    rbx = v8440;

    // 0x1411bb5bd: mov r11, qword ptr [rbp - 0x30]
    r11 = v3561;

    // 0x1411bb5c1: xor r11, r10
    r11 = t290;

    // 0x1411bb5c4: imul r11, r10
    r11 = t291;

    // 0x1411bb5c8: mov rcx, r11
    rcx = v8523;

    // 0x1411bb5cb: shr rcx, 0x3c
    rcx = t292;

    // 0x1411bb5cf: mov rbx, r11
    rbx = v8523;

    // 0x1411bb5d2: shr rbx, 0x20
    rbx = t293;

    // 0x1411bb5d6: shr rbx, cl
    rbx = t294;

    // 0x1411bb5d9: xor rbx, r11
    rbx = t295;

    // 0x1411bb5dc: imul rbx, r10
    rbx = t296;

    // 0x1411bb5e0: xor rbx, qword ptr [rbp - 0x98]
    rbx = t297;

    // 0x1411bb5ee: mov rcx, rbx
    rcx = v8563;

    // 0x1411bb5f1: sub rcx, rax
    rcx = t298;

    // 0x1411bb5f4: sub rcx, r15
    rcx = t299;

    // 0x1411bb5f7: sub rcx, r8
    rcx = t300;

    // 0x1411bb5fa: sub rcx, rsi
    rcx = v8599;

    // 0x1411bb604: mov rax, qword ptr [rbp - 0x40]
    rax = v5859;

    // 0x1411bb608: or edx, eax
    rdx = t189;

    // 0x1411bb60a: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6269;

    // 0x1411bb614: mov r8, qword ptr [rbp - 0x28]
    r8 = v2959;

    // 0x1411bb61d: mov rsi, rax
    rsi = v8651;

    // 0x1411bb635: add rax, rcx
    rax = t301;

    // 0x1411bb63c: add rdi, rax
    rdi = v8326;

    // 0x1411bb63f: sub rcx, rax
    rcx = v8607;

    // 0x1411bb64c: add rax, rcx
    rax = t302;

    // 0x1411bb653: add rax, rdi
    rax = v8703;

    // 0x1411bb65a: mov r9, qword ptr [rbp - 0x80]
    r9 = v3049;

    // 0x1411bb668: imul rcx, r9
    rcx = t303;

    // 0x1411bb676: add rcx, r8
    rcx = t304;

    // 0x1411bb67e: lea rdx, [r9 + rcx]
    rdx = v8752;

    // 0x1411bb689: mov rax, qword ptr [rbp - 0x58]
    rax = v5447;

    // 0x1411bb68d: sub rax, rdx
    rax = t305;

    // 0x1411bb69a: add rdi, rax
    rdi = t306;

    // 0x1411bb69d: imul rdi, qword ptr [rbp - 0x48]
    rdi = t307;

    // 0x1411bb6b6: add rcx, rdi
    rcx = v8807;

    // 0x1411bb6b9: sub r8, rcx
    r8 = t308;

    // 0x1411bb6bc: mov r10, r8
    r10 = v8839;

    // 0x1411bb6c6: neg rcx
    rcx = t309;

    // 0x1411bb6c9: mov rax, rcx
    rax = v8860;

    // 0x1411bb6cc: sub rax, r9
    rax = t310;

    // 0x1411bb6cf: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2805;

    // 0x1411bb6ea: add r14, rax
    r14 = t311;

    // 0x1411bb6ed: imul r14, qword ptr [rbp - 0x60]
    r14 = v8909;

    // 0x1411bb6fc: imul r8, r9
    r8 = t312;

    // 0x1411bb700: add r8, r10
    r8 = t313;

    // 0x1411bb703: sub r8, r14
    r8 = t314;

    // 0x1411bb706: imul r8, qword ptr [rbp - 0x10]
    r8 = t315;

    // 0x1411bb70b: sub rcx, r14
    rcx = t316;

    // 0x1411bb70e: sub rcx, r8
    rcx = t317;

    // 0x1411bb71b: add rax, rcx
    rax = t318;

    // 0x1411bb727: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3089;

    // 0x1411bb72e: mov ebx, r11d
    rbx = t319;

    // 0x1411bb736: and ebx, edx
    rbx = t320;

    // 0x1411bb738: mov eax, r11d
    rax = t321;

    // 0x1411bb73b: and eax, 0x4e09f49
    rax = t322;

    // 0x1411bb740: add eax, eax
    rax = t323;

    // 0x1411bb742: lea ecx, [r11 + 0xce09f49]
    rcx = t324;

    // 0x1411bb749: and ecx, edx
    rcx = t325;

    // 0x1411bb74b: neg eax
    rax = t326;

    // 0x1411bb74d: lea r10d, [r11 + rax]
    r10 = t327;

    // 0x1411bb751: add r10d, 0xce09f49
    r10 = t328;

    // 0x1411bb758: and r10d, edx
    r10 = t329;

    // 0x1411bb75b: mov r15, r11
    r15 = v8988;

    // 0x1411bb75e: shr r15, 0x1c
    r15 = t330;

    // 0x1411bb762: mov r9d, r15d
    r9 = t331;

    // 0x1411bb765: and r9d, edx
    r9 = t332;

    // 0x1411bb76e: mov rax, r11
    rax = v8988;

    // 0x1411bb771: shr rax, 0x1b
    rax = t333;

    // 0x1411bb775: and eax, 0xc02120d
    rax = t334;

    // 0x1411bb77f: seta sil
    rsi = t335;

    // 0x1411bb785: adc r15d, 0xe010906
    r15 = t336;

    // 0x1411bb78c: mov ecx, r15d
    rcx = t336;

    // 0x1411bb78f: sub ecx, eax
    rcx = t337;

    // 0x1411bb791: sub ecx, esi
    rcx = t338;

    // 0x1411bb793: mov ebx, ecx
    rbx = t338;

    // 0x1411bb795: shl rcx, 0x1c
    rcx = t339;

    // 0x1411bb799: or r10, rcx
    r10 = t340;

    // 0x1411bb79c: and ebx, r12d
    rbx = t341;

    // 0x1411bb79f: mov rcx, r11
    rcx = v8988;

    // 0x1411bb7a2: shr rcx, 0x38
    rcx = t342;

    // 0x1411bb7a6: mov rdx, r11
    rdx = v8988;

    // 0x1411bb7a9: shr rdx, 0x37
    rdx = t343;

    // 0x1411bb7ad: and dl, 0xd5
    rdx = t344;

    // 0x1411bb7b0: and r15d, r12d
    r15 = t345;

    // 0x1411bb7b3: add eax, esi
    rax = t346;

    // 0x1411bb7b5: neg eax
    rax = t347;

    // 0x1411bb7bc: sete al
    rax = t348;

    // 0x1411bb7bf: and sil, al
    rsi = t349;

    // 0x1411bb7c5: seta al
    rax = t350;

    // 0x1411bb7c8: mov rbx, qword ptr [rbp - 0x130]
    rbx = v6629;

    // 0x1411bb7cf: mov r13, qword ptr [rbp - 0x128]
    r13 = v6916;

    // 0x1411bb7d6: mov r12, qword ptr [rbp - 0x120]
    r12 = v7466;

    // 0x1411bb7e1: or al, sil
    rax = t351;

    // 0x1411bb7e4: add al, dl
    rax = t352;

    // 0x1411bb7e9: adc cl, 0
    rcx = t353;

    // 0x1411bb7f6: and r10, rdx
    r10 = t354;

    // 0x1411bb7f9: sub cl, al
    rcx = t355;

    // 0x1411bb7fb: add cl, 0xea
    rcx = t356;

    // 0x1411bb7fe: movzx eax, cl
    rax = t357;

    // 0x1411bb801: shl rax, 0x38
    rax = t358;

    // 0x1411bb805: add r10, rax
    r10 = t359;

    // 0x1411bb812: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3049;

    // 0x1411bb816: imul rax, rcx
    rax = t360;

    // 0x1411bb81a: mov r9, qword ptr [rbp - 0x108]
    r9 = v8839;

    // 0x1411bb821: add rax, r9
    rax = t361;

    // 0x1411bb824: sub r9, rcx
    r9 = t362;

    // 0x1411bb827: add r9, r10
    r9 = t363;

    // 0x1411bb82a: add rdi, qword ptr [rbp - 0x110]
    rdi = t364;

    // 0x1411bb831: sub r9, r14
    r9 = t365;

    // 0x1411bb834: sub rax, r14
    rax = t366;

    // 0x1411bb837: add rdi, r14
    rdi = t367;

    // 0x1411bb83a: sub r9, r8
    r9 = t368;

    // 0x1411bb83d: sub rax, r8
    rax = t369;

    // 0x1411bb840: add rdi, r8
    rdi = t370;

    // 0x1411bb843: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8973;

    // 0x1411bb847: sub r9, rcx
    r9 = v9415;

    // 0x1411bb84a: sub rax, rcx
    rax = v9423;

    // 0x1411bb84d: add rdi, rcx
    rdi = v9431;

    // 0x1411bb850: mov r15, qword ptr [rbp - 0x30]
    r15 = v8671;

    // 0x1411bb858: sub rax, r9
    rax = v9449;

    // 0x1411bb85b: add rdi, r9
    rdi = v9457;

    // 0x1411bb868: add rcx, rdi
    rcx = t371;

    // 0x1411bb86b: mov r12, qword ptr [rbp - 0x40]
    r12 = v8651;

    // 0x1411bb873: add rcx, rax
    rcx = v9489;

    // 0x1411bb884: mov rax, r11
    rax = v8988;

    // 0x1411bb887: and rax, rdx
    rax = t372;

    // 0x1411bb88a: add rax, rax
    rax = t373;

    // 0x1411bb88d: lea rcx, [r11 + rdx]
    rcx = t374;

    // 0x1411bb891: mov rsi, rcx
    rsi = v9541;

    // 0x1411bb894: sub rcx, rax
    rcx = t375;

    // 0x1411bb8a1: and rsi, rdi
    rsi = t376;

    // 0x1411bb8a4: mov rax, r11
    rax = v8988;

    // 0x1411bb8a7: shr rax, 0x29
    rax = t377;

    // 0x1411bb8ab: shr r11, 0x28
    r11 = t378;

    // 0x1411bb8af: and r11d, 0x294d1a
    r11 = t379;

    // 0x1411bb8b6: and rcx, rdi
    rcx = t380;

    // 0x1411bb8be: seta dil
    rdi = t381;

    // 0x1411bb8c2: or edi, r11d
    rdi = t382;

    // 0x1411bb8c8: adc eax, 0
    rax = t383;

    // 0x1411bb8cb: sub eax, edi
    rax = t384;

    // 0x1411bb8cd: add eax, 0x14a68d
    rax = t385;

    // 0x1411bb8d2: shl rax, 0x29
    rax = t386;

    // 0x1411bb8d6: or rax, rcx
    rax = t387;

    // 0x1411bb8d9: mov r11, qword ptr [rbp - 0x20]
    r11 = v2807;

    // 0x1411bb8ea: or rdi, qword ptr [rbp - 0x1a8]
    rdi = v2835;

    // 0x1411bb8f1: mov r13, qword ptr [rbp - 0x158]
    r13 = v5947;

    // 0x1411bb908: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8246;

    // 0x1411bb90c: or rcx, qword ptr [rbp - 0x18]
    rcx = v9713;

    // 0x1411bb914: or rdi, rcx
    rdi = v9715;

    // 0x1411bb917: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3063;

    // 0x1411bb91e: sub r14, rax
    r14 = t388;

    // 0x1411bb921: mov rcx, r14
    rcx = v9742;

    // 0x1411bb924: imul rcx, rdi
    rcx = t389;

    // 0x1411bb928: add rax, rcx
    rax = t390;

    // 0x1411bb963: sub r8, rax
    r8 = t391;

    // 0x1411bb966: add r8, rsi
    r8 = v9851;

    // 0x1411bb969: mov r10, r14
    r10 = v9742;

    // 0x1411bb96c: sub r10, rcx
    r10 = t392;

    // 0x1411bb96f: mov r9, r15
    r9 = v9465;

    // 0x1411bb976: add rax, r8
    rax = v9756;

    // 0x1411bb979: sub r10, r8
    r10 = v9869;

    // 0x1411bb980: add r10, rax
    r10 = v9883;

    // 0x1411bb98a: mov rax, qword ptr [rbp - 0xd8]
    rax = v3076;

    // 0x1411bb991: sub rax, qword ptr [rbp - 0x50]
    rax = t393;

    // 0x1411bb995: sub rax, qword ptr [rbp - 0x118]
    rax = t394;

    // 0x1411bb9a6: add rcx, rax
    rcx = t395;

    // 0x1411bb9a9: mov rax, r12
    rax = v9497;

    // 0x1411bb9ac: or rax, r15
    rax = v9465;

    // 0x1411bb9af: or rdi, rax
    rdi = v9733;

    // 0x1411bb9b2: imul rdi, rcx
    rdi = t396;

    // 0x1411bb9b6: mov r8, r11
    r8 = v9667;

    // 0x1411bb9c2: mov rsi, r13
    rsi = v9691;

    // 0x1411bb9c5: mov rbx, r13
    rbx = v9691;

    // 0x1411bb9dc: add r15, rdi
    r15 = t397;

    // 0x1411bb9df: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v3115;

    // 0x1411bb9e6: sub rsi, rcx
    rsi = t398;

    // 0x1411bb9f7: imul r11, rcx
    r11 = t399;

    // 0x1411bb9fb: lea rdi, [rsi + rcx]
    rdi = v10018;

    // 0x1411bb9ff: sub r11, rsi
    r11 = v10034;

    // 0x1411bba0b: mov r9, qword ptr [rbp - 0x170]
    r9 = v4154;

    // 0x1411bba1b: mov r13, r12
    r13 = v9497;

    // 0x1411bba1e: add r11, rdi
    r11 = v10038;

    // 0x1411bba5f: mov r12, qword ptr [rbp - 0x178]
    r12 = v4327;

    // 0x1411bba7b: add r9, rdi
    r9 = v10098;

    // 0x1411bba83: sub rdi, r9
    rdi = v10098;

    // 0x1411bba86: add r10, rdi
    r10 = v10110;

    // 0x1411bba89: imul r10, qword ptr [rbp - 0x48]
    r10 = t400;

    // 0x1411bba8e: sub rdi, r10
    rdi = t401;

    // 0x1411bba9b: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3128;

    // 0x1411bbaa6: add rdx, rdi
    rdx = v10177;

    // 0x1411bbaa9: add rcx, rdi
    rcx = v10177;

    // 0x1411bbaac: mov r14, qword ptr [rbp - 0x150]
    r14 = v6841;

    // 0x1411bbab3: add r14, rdi
    r14 = v10177;

    // 0x1411bbab6: add rsi, rdi
    rsi = v10177;

    // 0x1411bbab9: add rdi, r12
    rdi = v10177;

    // 0x1411bbabc: add r9, r8
    r9 = v10092;

    // 0x1411bbabf: add r9, r10
    r9 = v10173;

    // 0x1411bbac2: imul rsi, qword ptr [rbp - 0x60]
    rsi = v10219;

    // 0x1411bbac7: sub rdx, rsi
    rdx = t402;

    // 0x1411bbaca: sub rcx, rsi
    rcx = t403;

    // 0x1411bbacd: mov r8, r14
    r8 = v10211;

    // 0x1411bbad3: sub rdi, rsi
    rdi = t404;

    // 0x1411bbad6: add r9, rsi
    r9 = t405;

    // 0x1411bbad9: imul rdx, qword ptr [rbp - 0x10]
    rdx = t406;

    // 0x1411bbade: sub rcx, rdx
    rcx = t407;

    // 0x1411bbae1: sub r8, rdx
    r8 = t408;

    // 0x1411bbae4: sub rdi, rdx
    rdi = t409;

    // 0x1411bbae7: add r9, rdx
    r9 = t410;

    // 0x1411bbaef: sub r8, rcx
    r8 = v10309;

    // 0x1411bbaf2: sub rdi, rcx
    rdi = v10317;

    // 0x1411bbaf5: add r9, rcx
    r9 = v10325;

    // 0x1411bbafd: sub rdi, r8
    rdi = v10345;

    // 0x1411bbb00: add r9, r8
    r9 = v10353;

    // 0x1411bbb07: add r9, rdi
    r9 = v10373;

    // 0x1411bbb0a: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v3141;

    // 0x1411bbb11: mov r14, rbx
    r14 = v9991;

    // 0x1411bbb14: sub r14, rcx
    r14 = t411;

    // 0x1411bbb1b: add r14, rcx
    r14 = v10393;

    // 0x1411bbb1e: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v3167;

    // 0x1411bbb36: mov r10, qword ptr [rbp - 0x1c8]
    r10 = v3154;

    // 0x1411bbb50: mov rax, qword ptr [rbp - 0xa0]
    rax = v7051;

    // 0x1411bbb57: mov rdx, qword ptr [rbp - 0x148]
    rdx = v7192;

    // 0x1411bbb5e: mov rsi, qword ptr [rbp - 0x138]
    rsi = v7481;

    // 0x1411bbb69: mov eax, dword ptr [rbp - 0xcc]
    rax = t412;

    // 0x1411bbb6f: and al, byte ptr [rbp - 7]
    rax = t413;

    // 0x1411bbb72: movzx eax, al
    rax = t414;

    // 0x1411bbb75: mov r13, qword ptr [rbp - 0x160]
    r13 = v5751;

    // 0x1411bbb7c: and r13d, eax
    r13 = t415;

    // 0x1411bbb7f: mov al, byte ptr [rbp - 3]
    rax = t416;

    // 0x1411bbb82: and al, byte ptr [rbp - 4]
    rax = t417;

    // 0x1411bbb85: and al, byte ptr [rbp - 5]
    rax = t418;

    // 0x1411bbb88: mov ebx, eax
    rbx = t419;

    // 0x1411bbb8a: mov al, byte ptr [rbp - 1]
    rax = t420;

    // 0x1411bbb8d: and al, byte ptr [rbp - 0x88]
    rax = t420;

    // 0x1411bbb93: and al, byte ptr [rbp - 2]
    rax = t420;

    // 0x1411bbb96: mov edx, eax
    rdx = t421;

    // 0x1411bbb98: mov rax, qword ptr [rbp - 0x20]
    rax = v2807;

    // 0x1411bbba2: or edx, r13d
    rdx = t415;

    // 0x1411bbba5: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2959;

    // 0x1411bbbb0: mov r8, qword ptr [rbp - 0x68]
    r8 = v2865;

    // 0x1411bbbb7: movzx edi, bl
    rdi = t422;

    // 0x1411bbbba: and edi, r8d
    rdi = t423;

    // 0x1411bbbda: mov rbx, qword ptr [rbp - 0x180]
    rbx = v4840;

    // 0x1411bbbe1: or rbx, qword ptr [rbp - 0x198]
    rbx = t424;

    // 0x1411bbbeb: or rbx, qword ptr [rbp - 0x1a0]
    rbx = t425;

    // 0x1411bbbf2: mov r12, qword ptr [rbp - 0x1d0]
    r12 = v2869;

    // 0x1411bbbf9: mov rbx, qword ptr [rbp - 0x70]
    rbx = v8733;

    // 0x1411bbc01: mov rbx, qword ptr [rbp - 0x58]
    rbx = v9503;

    // 0x1411bbc0a: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v9903;

    // 0x1411bbc33: setne r8b
    r8 = t426;

    // 0x1411bbc37: or rax, rsi
    rax = v10579;

    // 0x1411bbc3a: or rax, rdi
    rax = t427;

    // 0x1411bbc3d: or rax, r8
    rax = t428;

    // 0x1411bbc40: or rax, rdx
    rax = v10756;

    // 0x1411bbc43: or rax, r13
    rax = v10763;

    // 0x1411bbc4a: mul rcx
    rax = t429;
    rdx = t430;

    // 0x1411bbc4d: mov r14, rax
    r14 = v10781;

    // 0x1411bbc50: add rdx, r10
    rdx = v10782;

    // 0x1411bbc53: add r14, qword ptr [rbp - 0x188]
    r14 = t431;

    // 0x1411bbc5a: adc rdx, qword ptr [rbp - 0x190]
    rdx = t432;

    // 0x1411bbc6e: mov rax, qword ptr [rbp - 0xb8]
    rax = v3128;

    // 0x1411bbc75: mov r15, rax
    r15 = v10825;

    // 0x1411bbc7b: mov r11, rax
    r11 = v10825;

    // 0x1411bbc7e: mov r8, rax
    r8 = v10825;

    // 0x1411bbc8f: mov rcx, rdx
    rcx = v10854;

    // 0x1411bbc9d: mov r10, rsi
    r10 = v10867;

    // 0x1411bbcab: add r10, rax
    r10 = v10880;

    // 0x1411bbcae: mov r9, r10
    r9 = v10884;

    // 0x1411bbcb1: add r10, rcx
    r10 = v10860;

    // 0x1411bbcc1: add rbx, rbx
    rbx = v10904;

    // 0x1411bbcce: add rcx, r10
    rcx = v10919;

    // 0x1411bbcd1: mov rdi, rcx
    rdi = v10921;

    // 0x1411bbcd4: sub rcx, rbx
    rcx = v10921;

    // 0x1411bbd0d: mov r8, qword ptr [rbp - 0x1d8]
    r8 = v3180;

    // 0x1411bbd14: sub rdx, r8
    rdx = t433;

    // 0x1411bbd17: mov r13, qword ptr [rbp - 0x48]
    r13 = v4874;

    // 0x1411bbd1b: imul rdx, r13
    rdx = t434;

    // 0x1411bbd1f: add r8, rdx
    r8 = t435;

    // 0x1411bbd32: mov rbx, r10
    rbx = v10894;

    // 0x1411bbd45: mov r10, r11
    r10 = v11039;

    // 0x1411bbda0: sub rcx, r8
    rcx = t436;

    // 0x1411bbda3: add rcx, r10
    rcx = t437;

    // 0x1411bbdb4: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2805;

    // 0x1411bbdb8: sub rsi, r8
    rsi = t438;

    // 0x1411bbdbb: add rsi, rax
    rsi = t439;

    // 0x1411bbdbe: mov r9, qword ptr [rbp - 0x60]
    r9 = v7836;

    // 0x1411bbdc2: imul rcx, r9
    rcx = v11218;

    // 0x1411bbdc6: lea rax, [r8 + rcx]
    rax = t440;

    // 0x1411bbdca: add rdx, rcx
    rdx = t441;

    // 0x1411bbdcd: sub rsi, rcx
    rsi = t442;

    // 0x1411bbdd0: neg rdx
    rdx = t443;

    // 0x1411bbdd3: mov rdi, qword ptr [rbp - 0x80]
    rdi = v9715;

    // 0x1411bbdd7: imul rdi, rdx
    rdi = t444;

    // 0x1411bbddb: sub rsi, rdi
    rsi = t445;

    // 0x1411bbde8: add rcx, rsi
    rcx = t446;

    // 0x1411bbdeb: add rax, rdi
    rax = t447;

    // 0x1411bbdee: sub rdx, rdi
    rdx = t448;

    // 0x1411bbdf1: mov r14, qword ptr [rbp - 0x30]
    r14 = v8671;

    // 0x1411bbdf9: add rax, rcx
    rax = v11309;

    // 0x1411bbdfc: sub rdx, rcx
    rdx = v11317;

    // 0x1411bbdff: mov rbx, qword ptr [rbp - 0x40]
    rbx = v8651;

    // 0x1411bbe07: add rdx, rax
    rdx = v11331;

    // 0x1411bbe1c: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2792;

    // 0x1411bbe26: imul rax, r13
    rax = t449;

    // 0x1411bbe2a: mov rdx, qword ptr [rbp - 0x140]
    rdx = v8077;

    // 0x1411bbe31: sub rdx, rax
    rdx = t450;

    // 0x1411bbe3e: add rcx, rdx
    rcx = t451;

    // 0x1411bbe41: mov r10, qword ptr [rbp - 0x10]
    r10 = v8246;

    // 0x1411bbe45: imul rcx, r10
    rcx = t452;

    // 0x1411bbe49: add rcx, rax
    rcx = t453;

    // 0x1411bbe56: sub rax, rcx
    rax = t454;

    // 0x1411bbe59: mov r8, qword ptr [rbp - 0x18]
    r8 = v8309;

    // 0x1411bbe61: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8563;

    // 0x1411bbe68: sub rdx, rcx
    rdx = t455;

    // 0x1411bbe6b: sub rdx, rax
    rdx = v11440;

    // 0x1411bbe6e: mov r11, rdx
    r11 = v11448;

    // 0x1411bbe7b: add rdx, r11
    rdx = t456;

    // 0x1411bbe7e: add rcx, rsi
    rcx = t457;

    // 0x1411bbe81: add rcx, rax
    rcx = v11468;

    // 0x1411bbe8e: add rax, rcx
    rax = t458;

    // 0x1411bbe95: add rax, rdx
    rax = v11486;

    // 0x1411bbead: add rax, qword ptr [rbp - 0xa8]
    rax = t459;

    // 0x1411bbec6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7584;

    // 0x1411bbee6: add rcx, rdx
    rcx = v11560;

    // 0x1411bbee9: imul rcx, r13
    rcx = t460;

    // 0x1411bbeed: sub rdx, rcx
    rdx = t461;

    // 0x1411bbefa: add rsi, rdx
    rsi = t462;

    // 0x1411bbefd: imul rsi, r9
    rsi = v11584;

    // 0x1411bbf01: sub rdx, rsi
    rdx = t463;

    // 0x1411bbf0e: add rdi, rdx
    rdi = t464;

    // 0x1411bbf11: imul rdi, r10
    rdi = t465;

    // 0x1411bbf15: sub rdx, rdi
    rdx = t466;

    // 0x1411bbf1c: sub rdx, r8
    rdx = v11618;

    // 0x1411bbf1f: mov r10, r8
    r10 = v11626;

    // 0x1411bbf2c: add r8, rdx
    r8 = t467;

    // 0x1411bbf33: sub rdx, r8
    rdx = v11630;

    // 0x1411bbf40: add r9, rdx
    r9 = t468;

    // 0x1411bbf47: add rax, qword ptr [rbp - 0xb0]
    rax = v3102;

    // 0x1411bbf4e: add rax, rcx
    rax = t469;

    // 0x1411bbf51: add rax, rsi
    rax = t470;

    // 0x1411bbf54: add rax, rdi
    rax = t471;

    // 0x1411bbf57: add rax, r10
    rax = v11700;

    // 0x1411bbf5a: add rax, r8
    rax = v11708;

    // 0x1411bbf5d: add rax, r9
    rax = v11716;

    // 0x1411bbf60: add rax, qword ptr [rbp - 0x70]
    rax = t472;

    // 0x1411bbf6e: add rcx, rax
    rcx = t473;

    // 0x1411bbf78: pop rbp
    rbp = v2057;

    // 0x140443d8c: mov rsp, r12
    rsp = v10655;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10670;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10683;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10010;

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
    r9 = v10082;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10385;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10409;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t474;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11353;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fb85: mov rsi, rcx
    rsi = v11776;

    // 0x14000fb92: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14000fb9c: mov r10, r8
    r10 = v11782;

    // 0x14000fb9f: imul r10, r9
    r10 = t475;

    // 0x14000fba3: mov rbx, r10
    rbx = v11919;

    // 0x14000fba6: shr rbx, 0x20
    rbx = t476;

    // 0x14000fbaa: mov rcx, r10
    rcx = v11919;

    // 0x14000fbad: shr rcx, 0x3c
    rcx = t477;

    // 0x14000fbb1: shr rbx, cl
    rbx = t478;

    // 0x14000fbb4: xor rbx, r10
    rbx = t479;

    // 0x14000fbb7: imul rbx, r9
    rbx = t480;

    // 0x14000fbbb: xor rbx, r8
    rbx = t481;

    // 0x14000fbc1: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14000fbd4: imul rcx, rbx
    rcx = t482;

    // 0x14000fbe2: xor rdi, r8
    rdi = t483;

    // 0x14000fbe5: xor rdi, rcx
    rdi = t484;

    // 0x14000fbe8: imul rbx, rax
    rbx = t485;

    // 0x14000fbf3: sub rax, rbx
    rax = t486;

    // 0x14000fbf6: mov rcx, rdi
    rcx = v11994;

    // 0x14000fbf9: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t487;
    *(uint8_t*)0x7fff001fee4e = t488;
    *(uint8_t*)0x7fff001fee4d = t489;
    *(uint8_t*)0x7fff001fee4c = t490;
    *(uint8_t*)0x7fff001fee4b = t491;
    *(uint8_t*)0x7fff001fee4a = t492;
    *(uint8_t*)0x7fff001fee49 = t493;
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
    *(uint8_t*)0x7fff001fee77 = t494;
    *(uint8_t*)0x7fff001fee76 = t495;
    *(uint8_t*)0x7fff001fee75 = t496;
    *(uint8_t*)0x7fff001fee74 = t497;
    *(uint8_t*)0x7fff001fee73 = t498;
    *(uint8_t*)0x7fff001fee72 = t499;
    *(uint8_t*)0x7fff001fee71 = t500;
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
    *(uint8_t*)0x7fff001fee97 = t501;
    *(uint8_t*)0x7fff001fee96 = t502;
    *(uint8_t*)0x7fff001fee95 = t503;
    *(uint8_t*)0x7fff001fee94 = t504;
    *(uint8_t*)0x7fff001fee93 = t505;
    *(uint8_t*)0x7fff001fee92 = t506;
    *(uint8_t*)0x7fff001fee91 = t507;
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
    *(uint8_t*)0x7fff001feecf = t508;
    *(uint8_t*)0x7fff001feece = t509;
    *(uint8_t*)0x7fff001feecd = t510;
    *(uint8_t*)0x7fff001feecc = t511;
    *(uint8_t*)0x7fff001feecb = t512;
    *(uint8_t*)0x7fff001feeca = t513;
    *(uint8_t*)0x7fff001feec9 = t514;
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
    *(uint8_t*)0x7fff001fee27 = t515;
    *(uint8_t*)0x7fff001fee26 = t516;
    *(uint8_t*)0x7fff001fee25 = t517;
    *(uint8_t*)0x7fff001fee24 = t518;
    *(uint8_t*)0x7fff001fee23 = t519;
    *(uint8_t*)0x7fff001fee22 = t520;
    *(uint8_t*)0x7fff001fee21 = t521;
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
    *(uint8_t*)0x7fff001fef2f = t522;
    *(uint8_t*)0x7fff001fef2e = t523;
    *(uint8_t*)0x7fff001fef2d = t524;
    *(uint8_t*)0x7fff001fef2c = t525;
    *(uint8_t*)0x7fff001fef2b = t526;
    *(uint8_t*)0x7fff001fef2a = t527;
    *(uint8_t*)0x7fff001fef29 = t528;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t529;
    *(uint8_t*)0x7fff001fef3e = t530;
    *(uint8_t*)0x7fff001fef3d = t531;
    *(uint8_t*)0x7fff001fef3c = t532;
    *(uint8_t*)0x7fff001fef3b = t533;
    *(uint8_t*)0x7fff001fef3a = t534;
    *(uint8_t*)0x7fff001fef39 = t535;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t536;
    *(uint8_t*)0x7fff001fef46 = t537;
    *(uint8_t*)0x7fff001fef45 = t538;
    *(uint8_t*)0x7fff001fef44 = t539;
    *(uint8_t*)0x7fff001fef43 = t540;
    *(uint8_t*)0x7fff001fef42 = t541;
    *(uint8_t*)0x7fff001fef41 = t542;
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
    *(uint8_t*)0x7fff001fef67 = t543;
    *(uint8_t*)0x7fff001fef66 = t544;
    *(uint8_t*)0x7fff001fef65 = t545;
    *(uint8_t*)0x7fff001fef64 = t546;
    *(uint8_t*)0x7fff001fef63 = t547;
    *(uint8_t*)0x7fff001fef62 = t548;
    *(uint8_t*)0x7fff001fef61 = t549;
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
    *(uint8_t*)0x7fff001fef97 = t550;
    *(uint8_t*)0x7fff001fef96 = t551;
    *(uint8_t*)0x7fff001fef95 = t552;
    *(uint8_t*)0x7fff001fef94 = t553;
    *(uint8_t*)0x7fff001fef93 = t554;
    *(uint8_t*)0x7fff001fef92 = t555;
    *(uint8_t*)0x7fff001fef91 = t556;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t557;
    *(uint8_t*)0x7fff001fef9e = t558;
    *(uint8_t*)0x7fff001fef9d = t559;
    *(uint8_t*)0x7fff001fef9c = t560;
    *(uint8_t*)0x7fff001fef9b = t561;
    *(uint8_t*)0x7fff001fef9a = t562;
    *(uint8_t*)0x7fff001fef99 = t563;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t564;
    *(uint8_t*)0x7fff001fefb6 = t565;
    *(uint8_t*)0x7fff001fefb5 = t566;
    *(uint8_t*)0x7fff001fefb4 = t567;
    *(uint8_t*)0x7fff001fefb3 = t568;
    *(uint8_t*)0x7fff001fefb2 = t569;
    *(uint8_t*)0x7fff001fefb1 = t570;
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

    // 0x140432383: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a2d591: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a2d5a2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1411ba387: push rbp
    *(uint8_t*)0x7fff001fee37 = t543;
    *(uint8_t*)0x7fff001fee36 = t544;
    *(uint8_t*)0x7fff001fee35 = t545;
    *(uint8_t*)0x7fff001fee34 = t546;
    *(uint8_t*)0x7fff001fee33 = t547;
    *(uint8_t*)0x7fff001fee32 = t548;
    *(uint8_t*)0x7fff001fee31 = t549;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1411ba396: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x16;
    *(uint8_t*)0x7fff001fed4d = 0xb1;
    *(uint8_t*)0x7fff001fed4c = 0x8b;
    *(uint8_t*)0x7fff001fed4b = 0xa1;
    *(uint8_t*)0x7fff001fed4a = 0xcd;
    *(uint8_t*)0x7fff001fed49 = 0x10;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x1411ba3c6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x393ca4cc96f3a1f5;

    // 0x1411ba3cd: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v2835;

    // 0x1411ba3e0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x393ca4cc96f3a1f6;

    // 0x1411ba3fa: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x1411ba418: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2865;

    // 0x1411ba428: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0xa4;
    *(uint8_t*)0x7fff001fee16 = 0x99;
    *(uint8_t*)0x7fff001fee15 = 0x72;
    *(uint8_t*)0x7fff001fee14 = 0x95;
    *(uint8_t*)0x7fff001fee13 = 0xc9;
    *(uint8_t*)0x7fff001fee12 = 0x4d;
    *(uint8_t*)0x7fff001fee11 = 0xc2;
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x1411ba42c: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xbed72d4c10439ce6;

    // 0x1411ba436: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v2959;

    // 0x1411ba46a: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v3019;

    // 0x1411ba46e: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x7f;
    *(uint8_t*)0x7fff001fec64 = 0xff;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x1f;
    *(uint8_t*)0x7fff001fec61 = 0xee;
    *(uint64_t*)0x7fff001fec60 = v2869;

    // 0x1411ba484: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t571;
    *(uint8_t*)0x7fff001fed76 = t572;
    *(uint8_t*)0x7fff001fed75 = t573;
    *(uint8_t*)0x7fff001fed74 = t574;
    *(uint8_t*)0x7fff001fed73 = t575;
    *(uint8_t*)0x7fff001fed72 = t576;
    *(uint8_t*)0x7fff001fed71 = t577;
    *(uint64_t*)0x7fff001fed70 = v3063;

    // 0x1411ba48f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t578;
    *(uint8_t*)0x7fff001fed5e = t579;
    *(uint8_t*)0x7fff001fed5d = t580;
    *(uint8_t*)0x7fff001fed5c = t581;
    *(uint8_t*)0x7fff001fed5b = t582;
    *(uint8_t*)0x7fff001fed5a = t583;
    *(uint8_t*)0x7fff001fed59 = t584;
    *(uint64_t*)0x7fff001fed58 = v3076;

    // 0x1411ba49d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t585;
    *(uint8_t*)0x7fff001fed56 = t586;
    *(uint8_t*)0x7fff001fed55 = t587;
    *(uint8_t*)0x7fff001fed54 = t588;
    *(uint8_t*)0x7fff001fed53 = t589;
    *(uint8_t*)0x7fff001fed52 = t590;
    *(uint8_t*)0x7fff001fed51 = t591;
    *(uint64_t*)0x7fff001fed50 = v3089;

    // 0x1411ba4ab: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3102;

    // 0x1411ba4b9: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t592;
    *(uint8_t*)0x7fff001fec86 = t593;
    *(uint8_t*)0x7fff001fec85 = t594;
    *(uint8_t*)0x7fff001fec84 = t595;
    *(uint8_t*)0x7fff001fec83 = t596;
    *(uint8_t*)0x7fff001fec82 = t597;
    *(uint8_t*)0x7fff001fec81 = t598;
    *(uint64_t*)0x7fff001fec80 = v3115;

    // 0x1411ba4c7: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3128;

    // 0x1411ba4d5: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t599;
    *(uint8_t*)0x7fff001fec7e = t600;
    *(uint8_t*)0x7fff001fec7d = t601;
    *(uint8_t*)0x7fff001fec7c = t602;
    *(uint8_t*)0x7fff001fec7b = t603;
    *(uint8_t*)0x7fff001fec7a = t604;
    *(uint8_t*)0x7fff001fec79 = t605;
    *(uint64_t*)0x7fff001fec78 = v3141;

    // 0x1411ba4e3: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3154;

    // 0x1411ba4f1: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3167;

    // 0x1411ba4ff: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t606;
    *(uint8_t*)0x7fff001fec5e = t607;
    *(uint8_t*)0x7fff001fec5d = t608;
    *(uint8_t*)0x7fff001fec5c = t609;
    *(uint8_t*)0x7fff001fec5b = t610;
    *(uint8_t*)0x7fff001fec5a = t611;
    *(uint8_t*)0x7fff001fec59 = t612;
    *(uint64_t*)0x7fff001fec58 = v3180;

    // 0x1411ba51e: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t613;
    *(uint8_t*)0x7fff001fedb6 = t614;
    *(uint8_t*)0x7fff001fedb5 = t615;
    *(uint8_t*)0x7fff001fedb4 = t616;
    *(uint8_t*)0x7fff001fedb3 = t617;
    *(uint8_t*)0x7fff001fedb2 = t618;
    *(uint8_t*)0x7fff001fedb1 = t619;
    *(uint64_t*)0x7fff001fedb0 = v3049;

    // 0x1411ba543: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t620;
    *(uint8_t*)0x7fff001fee1e = t621;
    *(uint8_t*)0x7fff001fee1d = t622;
    *(uint8_t*)0x7fff001fee1c = t623;
    *(uint8_t*)0x7fff001fee1b = t624;
    *(uint8_t*)0x7fff001fee1a = t625;
    *(uint8_t*)0x7fff001fee19 = t626;
    *(uint64_t*)0x7fff001fee18 = v3204;

    // 0x1411ba54b: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t627;
    *(uint8_t*)0x7fff001fedee = t628;
    *(uint8_t*)0x7fff001feded = t629;
    *(uint8_t*)0x7fff001fedec = t630;
    *(uint8_t*)0x7fff001fedeb = t631;
    *(uint8_t*)0x7fff001fedea = t632;
    *(uint8_t*)0x7fff001fede9 = t633;
    *(uint64_t*)0x7fff001fede8 = v3263;

    // 0x1411ba54f: add r10d, r8d
    *(bytes<0>*)<sym> = t634;

    // 0x1411ba555: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ba567: cmp rsi, 0x24
    *(bytes<0>*)<sym> = t635;

    // 0x1411ba56b: adc r8d, r10d
    *(bytes<0>*)<sym> = t636;

    // 0x1411ba596: mov edx, eax
    *(bytes<0>*)<sym> = t637;

    // 0x1411ba598: and edx, r9d
    *(bytes<0>*)<sym> = t638;

    // 0x1411ba59e: mov dword ptr [rbp - 0x10], edx
    *(uint8_t*)0x7fff001fee23 = t639;
    *(uint8_t*)0x7fff001fee22 = t640;
    *(uint8_t*)0x7fff001fee21 = t641;
    *(uint32_t*)0x7fff001fee20 = v3387;

    // 0x1411ba5a1: lea esi, [rcx + rax]
    *(bytes<0>*)<sym> = t637;

    // 0x1411ba5a4: and esi, r9d
    *(bytes<0>*)<sym> = t642;

    // 0x1411ba5a7: lea r11d, [rcx + rax]
    *(bytes<0>*)<sym> = t637;

    // 0x1411ba5ab: add r11d, 0x30
    *(bytes<0>*)<sym> = t643;

    // 0x1411ba5b2: and r11d, r9d
    *(bytes<0>*)<sym> = t644;

    // 0x1411ba5c3: mov edi, r14d
    *(bytes<0>*)<sym> = t645;

    // 0x1411ba5c6: and edi, r9d
    *(bytes<0>*)<sym> = t646;

    // 0x1411ba5c9: mov dword ptr [rbp - 0x40], edi
    *(uint8_t*)0x7fff001fedf3 = t647;
    *(uint8_t*)0x7fff001fedf2 = t648;
    *(uint8_t*)0x7fff001fedf1 = t649;
    *(uint32_t*)0x7fff001fedf0 = v3458;

    // 0x1411ba5ce: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ba5d7: lea r15d, [r14 + r13]
    *(bytes<0>*)<sym> = t645;

    // 0x1411ba5db: and r15d, r9d
    *(bytes<0>*)<sym> = t650;

    // 0x1411ba5de: cmp r11d, esi
    *(bytes<0>*)<sym> = t651;

    // 0x1411ba5e4: adc esi, r14d
    *(bytes<0>*)<sym> = t652;

    // 0x1411ba5f0: and eax, r9d
    *(bytes<0>*)<sym> = t653;

    // 0x1411ba601: cmp eax, r15d
    *(bytes<0>*)<sym> = t654;

    // 0x1411ba607: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ba60d: test r13d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ba61f: movzx eax, bl
    *(bytes<0>*)<sym> = t655;
    *(bytes<0>*)<sym> = t656;

    // 0x1411ba6b8: add r8d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t634;

    // 0x1411ba6d9: cmp rdi, r10
    *(bytes<0>*)<sym> = t657;

    // 0x1411ba6ea: cmp rdi, 0x24
    *(bytes<0>*)<sym> = t658;

    // 0x1411ba6ee: adc ecx, r8d
    *(bytes<0>*)<sym> = t659;

    // 0x1411ba706: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t660;
    *(uint8_t*)0x7fff001fee06 = t661;
    *(uint8_t*)0x7fff001fee05 = t662;
    *(uint8_t*)0x7fff001fee04 = t663;
    *(uint8_t*)0x7fff001fee03 = t664;
    *(uint8_t*)0x7fff001fee02 = t665;
    *(uint8_t*)0x7fff001fee01 = t666;
    *(uint64_t*)0x7fff001fee00 = v3561;

    // 0x1411ba70d: lea ebx, [r11 + r9]
    *(bytes<0>*)<sym> = t667;

    // 0x1411ba717: and ebx, r8d
    *(bytes<0>*)<sym> = t668;

    // 0x1411ba71a: lea edi, [r11 + r9]
    *(bytes<0>*)<sym> = t667;

    // 0x1411ba71e: add edi, 0x30
    *(bytes<0>*)<sym> = t669;

    // 0x1411ba721: and edi, r8d
    *(bytes<0>*)<sym> = t670;

    // 0x1411ba72d: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v3913;

    // 0x1411ba738: cmp dword ptr [rbp - 0x10], ebx
    *(bytes<0>*)<sym> = t671;

    // 0x1411ba73f: add r10d, r8d
    *(bytes<0>*)<sym> = t672;

    // 0x1411ba742: lea r9d, [r10 + r14]
    *(bytes<0>*)<sym> = t673;

    // 0x1411ba746: and r9d, r11d
    *(bytes<0>*)<sym> = t674;

    // 0x1411ba749: cmp edi, ebx
    *(bytes<0>*)<sym> = t675;

    // 0x1411ba74b: adc r14d, r10d
    *(bytes<0>*)<sym> = t676;

    // 0x1411ba758: and ebx, r11d
    *(bytes<0>*)<sym> = t677;

    // 0x1411ba762: cmp ebx, r9d
    *(bytes<0>*)<sym> = t678;

    // 0x1411ba768: cmp dword ptr [rbp - 0x40], r9d
    *(bytes<0>*)<sym> = t679;

    // 0x1411ba76f: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = t680;

    // 0x1411ba783: movzx esi, r8b
    *(bytes<0>*)<sym> = t681;
    *(bytes<0>*)<sym> = t682;

    // 0x1411ba7b3: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4154;

    // 0x1411ba7ba: mov esi, eax
    *(bytes<0>*)<sym> = t683;

    // 0x1411ba7c2: lea ebx, [rax + r14]
    *(bytes<0>*)<sym> = t683;

    // 0x1411ba7d3: mov r11d, eax
    *(bytes<0>*)<sym> = t683;

    // 0x1411ba7de: mov r8d, eax
    *(bytes<0>*)<sym> = t683;

    // 0x1411ba7ec: mov r9d, eax
    *(bytes<0>*)<sym> = t683;

    // 0x1411ba7fa: cmp r10b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ba803: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ba81e: mov qword ptr [rbp - 0x178], r14
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4327;

    // 0x1411ba825: lea r10d, [rax + r14]
    *(bytes<0>*)<sym> = t683;

    // 0x1411ba84e: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ba858: cmp bl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ba883: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4479;

    // 0x1411ba92e: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t684;
    *(uint8_t*)0x7fff001fec9e = t685;
    *(uint8_t*)0x7fff001fec9d = t686;
    *(uint8_t*)0x7fff001fec9c = t687;
    *(uint8_t*)0x7fff001fec9b = t688;
    *(uint8_t*)0x7fff001fec9a = t689;
    *(uint8_t*)0x7fff001fec99 = t690;
    *(uint64_t*)0x7fff001fec98 = v4671;

    // 0x1411ba93f: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t691;
    *(uint8_t*)0x7fff001fed8e = t692;
    *(uint8_t*)0x7fff001fed8d = t693;
    *(uint8_t*)0x7fff001fed8c = t694;
    *(uint8_t*)0x7fff001fed8b = t695;
    *(uint8_t*)0x7fff001fed8a = t696;
    *(uint8_t*)0x7fff001fed89 = t697;
    *(uint64_t*)0x7fff001fed88 = v4607;

    // 0x1411ba953: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t698;
    *(uint8_t*)0x7fff001fec96 = t699;
    *(uint8_t*)0x7fff001fec95 = t700;
    *(uint8_t*)0x7fff001fec94 = t701;
    *(uint8_t*)0x7fff001fec93 = t702;
    *(uint8_t*)0x7fff001fec92 = t703;
    *(uint8_t*)0x7fff001fec91 = t704;
    *(uint64_t*)0x7fff001fec90 = v4722;

    // 0x1411ba9ac: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t705;
    *(uint8_t*)0x7fff001fecb6 = t706;
    *(uint8_t*)0x7fff001fecb5 = t707;
    *(uint8_t*)0x7fff001fecb4 = t708;
    *(uint8_t*)0x7fff001fecb3 = t709;
    *(uint8_t*)0x7fff001fecb2 = t710;
    *(uint8_t*)0x7fff001fecb1 = t711;
    *(uint64_t*)0x7fff001fecb0 = v4840;

    // 0x1411ba9bb: and eax, esi
    *(bytes<0>*)<sym> = t712;

    // 0x1411ba9f5: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x27;
    *(uint8_t*)0x7fff001fecce = 0x9;
    *(uint8_t*)0x7fff001feccd = 0x8e;
    *(uint8_t*)0x7fff001feccc = 0x52;
    *(uint8_t*)0x7fff001feccb = 0x1c;
    *(uint8_t*)0x7fff001fecca = 0x1b;
    *(uint8_t*)0x7fff001fecc9 = 0x2d;
    *(uint64_t*)0x7fff001fecc8 = v4918;

    // 0x1411baa0b: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x63;
    *(uint8_t*)0x7fff001fecae = 0xb3;
    *(uint8_t*)0x7fff001fecad = 0x18;
    *(uint8_t*)0x7fff001fecac = 0xa9;
    *(uint8_t*)0x7fff001fecab = 0x4;
    *(uint8_t*)0x7fff001fecaa = 0x96;
    *(uint8_t*)0x7fff001feca9 = 0x14;
    *(uint64_t*)0x7fff001feca8 = v4945;

    // 0x1411baa16: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0xff;
    *(uint8_t*)0x7fff001feca6 = 0xff;
    *(uint8_t*)0x7fff001feca5 = 0xff;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0xff;
    *(uint8_t*)0x7fff001feca2 = 0xff;
    *(uint8_t*)0x7fff001feca1 = 0xff;
    *(uint64_t*)0x7fff001feca0 = v4964;

    // 0x1411bab21: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t713;
    *(uint8_t*)0x7fff001fedee = t714;
    *(uint8_t*)0x7fff001feded = t715;
    *(uint8_t*)0x7fff001fedec = t716;
    *(uint8_t*)0x7fff001fedeb = t717;
    *(uint8_t*)0x7fff001fedea = t718;
    *(uint8_t*)0x7fff001fede9 = t719;
    *(uint64_t*)0x7fff001fede8 = v4874;

    // 0x1411bab28: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v4890;

    // 0x1411bab36: movdqu xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x7fff001fed3f = 0xff;
    *(uint8_t*)0x7fff001fed3e = 0xff;
    *(uint8_t*)0x7fff001fed3d = 0xff;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0xff;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint8_t*)0x7fff001fed38 = 0xff;
    *(uint128_t*)0x7fff001fed30 = 0xffffffffffffffff63b318a9049614f2;

    // 0x1411bab76: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v5447;

    // 0x1411bab87: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fed30 = v5467;

    // 0x1411bac1d: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t720;
    *(uint8_t*)0x7fff001fed96 = t721;
    *(uint8_t*)0x7fff001fed95 = t722;
    *(uint8_t*)0x7fff001fed94 = t723;
    *(uint8_t*)0x7fff001fed93 = t724;
    *(uint8_t*)0x7fff001fed92 = t725;
    *(uint8_t*)0x7fff001fed91 = t726;
    *(uint64_t*)0x7fff001fed90 = v5638;

    // 0x1411bac27: mov byte ptr [rbp - 7], bl
    *(uint8_t*)0x7fff001fee29 = t727;
    *(uint8_t*)0x7fff001fee29 = t727;

    // 0x1411bac5f: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t728;
    *(uint8_t*)0x7fff001fed9e = t729;
    *(uint8_t*)0x7fff001fed9d = t730;
    *(uint8_t*)0x7fff001fed9c = t731;
    *(uint8_t*)0x7fff001fed9b = t732;
    *(uint8_t*)0x7fff001fed9a = t733;
    *(uint8_t*)0x7fff001fed99 = t734;
    *(uint64_t*)0x7fff001fed98 = v5562;

    // 0x1411bac7b: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5751;

    // 0x1411bacae: mov ecx, r9d
    *(bytes<0>*)<sym> = t735;

    // 0x1411baccc: mov dword ptr [rbp - 0xcc], esi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = t736;
    *(uint32_t*)0x7fff001fed64 = t737;

    // 0x1411bacd2: movzx ecx, cl
    *(bytes<0>*)<sym> = t738;
    *(bytes<0>*)<sym> = t739;

    // 0x1411bacd5: and ecx, esi
    *(bytes<0>*)<sym> = t740;

    // 0x1411bacd7: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t741;
    *(uint8_t*)0x7fff001fedf6 = t742;
    *(uint8_t*)0x7fff001fedf5 = t743;
    *(uint8_t*)0x7fff001fedf4 = t744;
    *(uint8_t*)0x7fff001fedf3 = t745;
    *(uint8_t*)0x7fff001fedf2 = t746;
    *(uint8_t*)0x7fff001fedf1 = t747;
    *(uint64_t*)0x7fff001fedf0 = v5859;

    // 0x1411bacf9: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5902;

    // 0x1411bad87: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x83fce5b80a65e2d2;

    // 0x1411bad91: mov dword ptr [rbp - 0xc8], esi
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1411bada4: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x1b;
    *(uint8_t*)0x7fff001fecde = 0xa6;
    *(uint8_t*)0x7fff001fecdd = 0xe9;
    *(uint8_t*)0x7fff001fecdc = 0xfa;
    *(uint8_t*)0x7fff001fecdb = 0xf4;
    *(uint8_t*)0x7fff001fecda = 0x8e;
    *(uint8_t*)0x7fff001fecd9 = 0x14;
    *(uint64_t*)0x7fff001fecd8 = v5947;

    // 0x1411badd7: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x2afe157bf505238f;

    // 0x1411baddd: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1411bae1b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x300d4663d9104988;

    // 0x1411bae21: mov dword ptr [rbp - 0xc4], edx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x1411bae2f: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v6269;

    // 0x1411baf78: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t748;
    *(uint8_t*)0x7fff001fed06 = t749;
    *(uint8_t*)0x7fff001fed05 = t750;
    *(uint8_t*)0x7fff001fed04 = t751;
    *(uint8_t*)0x7fff001fed03 = t752;
    *(uint8_t*)0x7fff001fed02 = t753;
    *(uint8_t*)0x7fff001fed01 = t754;
    *(uint64_t*)0x7fff001fed00 = v6629;

    // 0x1411baf94: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x14;
    *(uint64_t*)0x7fff001feda8 = v6354;

    // 0x1411bafc7: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe6a5e490337c38aa;

    // 0x1411bafd4: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6747;

    // 0x1411bb00d: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6841;

    // 0x1411bb059: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0xdb;
    *(uint8_t*)0x7fff001fed0e = 0xdd;
    *(uint8_t*)0x7fff001fed0d = 0x4b;
    *(uint8_t*)0x7fff001fed0c = 0x9c;
    *(uint8_t*)0x7fff001fed0b = 0x38;
    *(uint8_t*)0x7fff001fed0a = 0xcb;
    *(uint8_t*)0x7fff001fed09 = 0x88;
    *(uint64_t*)0x7fff001fed08 = v6916;

    // 0x1411bb0ce: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t755;
    *(uint8_t*)0x7fff001fed96 = t756;
    *(uint8_t*)0x7fff001fed95 = t757;
    *(uint8_t*)0x7fff001fed94 = t758;
    *(uint8_t*)0x7fff001fed93 = t759;
    *(uint8_t*)0x7fff001fed92 = t760;
    *(uint8_t*)0x7fff001fed91 = t761;
    *(uint64_t*)0x7fff001fed90 = v7051;

    // 0x1411bb149: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t762;
    *(uint8_t*)0x7fff001fecee = t763;
    *(uint8_t*)0x7fff001feced = t764;
    *(uint8_t*)0x7fff001fecec = t765;
    *(uint8_t*)0x7fff001feceb = t766;
    *(uint8_t*)0x7fff001fecea = t767;
    *(uint8_t*)0x7fff001fece9 = t768;
    *(uint64_t*)0x7fff001fece8 = v7192;

    // 0x1411bb238: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7466;

    // 0x1411bb243: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v7481;

    // 0x1411bb28c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x2eaf5a0ffa35cfff;

    // 0x1411bb29c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7584;

    // 0x1411bb2d4: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t769;
    *(uint8_t*)0x7fff001fed8e = t770;
    *(uint8_t*)0x7fff001fed8d = t771;
    *(uint8_t*)0x7fff001fed8c = t772;
    *(uint8_t*)0x7fff001fed8b = t773;
    *(uint8_t*)0x7fff001fed8a = t774;
    *(uint8_t*)0x7fff001fed89 = t775;
    *(uint64_t*)0x7fff001fed88 = v7655;

    // 0x1411bb373: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7836;

    // 0x1411bb388: cmp r8, rcx
    *(bytes<0>*)<sym> = t776;

    // 0x1411bb38f: mov byte ptr [rbp - 5], r12b
    *(uint8_t*)0x7fff001fee2b = t777;
    *(uint8_t*)0x7fff001fee2b = t777;

    // 0x1411bb3cf: cmp r9, rcx
    *(bytes<0>*)<sym> = t778;

    // 0x1411bb3d6: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = t779;
    *(uint8_t*)0x7fff001fee2c = t779;

    // 0x1411bb413: cmp r9, rcx
    *(bytes<0>*)<sym> = t780;

    // 0x1411bb41a: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee2d = t781;
    *(uint8_t*)0x7fff001fee2d = t781;

    // 0x1411bb44d: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t782;
    *(uint8_t*)0x7fff001fecf6 = t783;
    *(uint8_t*)0x7fff001fecf5 = t784;
    *(uint8_t*)0x7fff001fecf4 = t785;
    *(uint8_t*)0x7fff001fecf3 = t786;
    *(uint8_t*)0x7fff001fecf2 = t787;
    *(uint8_t*)0x7fff001fecf1 = t788;
    *(uint64_t*)0x7fff001fecf0 = v8077;

    // 0x1411bb4cf: movzx ecx, r14b
    *(bytes<0>*)<sym> = t789;
    *(bytes<0>*)<sym> = t790;

    // 0x1411bb4d3: and ecx, r13d
    *(bytes<0>*)<sym> = t791;

    // 0x1411bb4d6: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t792;
    *(uint8_t*)0x7fff001fee26 = t793;
    *(uint8_t*)0x7fff001fee25 = t794;
    *(uint8_t*)0x7fff001fee24 = t795;
    *(uint8_t*)0x7fff001fee23 = t796;
    *(uint8_t*)0x7fff001fee22 = t797;
    *(uint8_t*)0x7fff001fee21 = t798;
    *(uint64_t*)0x7fff001fee20 = v8246;

    // 0x1411bb504: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8309;

    // 0x1411bb51c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5fc5578416953a10;

    // 0x1411bb523: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1411bb560: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xeba2996ba63f7d2a;

    // 0x1411bb567: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1411bb5a7: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa205d77f77da805c;

    // 0x1411bb5e7: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t799;
    *(uint8_t*)0x7fff001fed9e = t800;
    *(uint8_t*)0x7fff001fed9d = t801;
    *(uint8_t*)0x7fff001fed9c = t802;
    *(uint8_t*)0x7fff001fed9b = t803;
    *(uint8_t*)0x7fff001fed9a = t804;
    *(uint8_t*)0x7fff001fed99 = t805;
    *(uint64_t*)0x7fff001fed98 = v8563;

    // 0x1411bb620: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8651;

    // 0x1411bb627: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8671;

    // 0x1411bb656: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t806;
    *(uint8_t*)0x7fff001fedc6 = t807;
    *(uint8_t*)0x7fff001fedc5 = t808;
    *(uint8_t*)0x7fff001fedc4 = t809;
    *(uint8_t*)0x7fff001fedc3 = t810;
    *(uint8_t*)0x7fff001fedc2 = t811;
    *(uint8_t*)0x7fff001fedc1 = t812;
    *(uint64_t*)0x7fff001fedc0 = v8733;

    // 0x1411bb682: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t813;
    *(uint8_t*)0x7fff001fed26 = t814;
    *(uint8_t*)0x7fff001fed25 = t815;
    *(uint8_t*)0x7fff001fed24 = t816;
    *(uint8_t*)0x7fff001fed23 = t817;
    *(uint8_t*)0x7fff001fed22 = t818;
    *(uint8_t*)0x7fff001fed21 = t819;
    *(uint64_t*)0x7fff001fed20 = v8774;

    // 0x1411bb6af: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xc3;
    *(uint8_t*)0x7fff001fed1e = 0x2b;
    *(uint8_t*)0x7fff001fed1d = 0x17;
    *(uint8_t*)0x7fff001fed1c = 0x6e;
    *(uint8_t*)0x7fff001fed1b = 0xaa;
    *(uint8_t*)0x7fff001fed1a = 0xed;
    *(uint8_t*)0x7fff001fed19 = 0x55;
    *(uint64_t*)0x7fff001fed18 = v8813;

    // 0x1411bb6bf: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t820;
    *(uint8_t*)0x7fff001fed2e = t821;
    *(uint8_t*)0x7fff001fed2d = t822;
    *(uint8_t*)0x7fff001fed2c = t823;
    *(uint8_t*)0x7fff001fed2b = t824;
    *(uint8_t*)0x7fff001fed2a = t825;
    *(uint8_t*)0x7fff001fed29 = t826;
    *(uint64_t*)0x7fff001fed28 = v8839;

    // 0x1411bb6d6: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0xc3;
    *(uint8_t*)0x7fff001feda6 = 0x2b;
    *(uint8_t*)0x7fff001feda5 = 0x97;
    *(uint8_t*)0x7fff001feda4 = 0x6d;
    *(uint8_t*)0x7fff001feda3 = 0xab;
    *(uint8_t*)0x7fff001feda2 = 0xd;
    *(uint8_t*)0x7fff001feda1 = 0x45;
    *(uint64_t*)0x7fff001feda0 = v8880;

    // 0x1411bb723: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v8973;

    // 0x1411bb72e: mov ebx, r11d
    *(bytes<0>*)<sym> = t827;

    // 0x1411bb736: and ebx, edx
    *(bytes<0>*)<sym> = t828;

    // 0x1411bb738: mov eax, r11d
    *(bytes<0>*)<sym> = t827;

    // 0x1411bb73b: and eax, 0x4e09f49
    *(bytes<0>*)<sym> = t829;

    // 0x1411bb740: add eax, eax
    *(bytes<0>*)<sym> = t830;

    // 0x1411bb742: lea ecx, [r11 + 0xce09f49]
    *(bytes<0>*)<sym> = t831;

    // 0x1411bb749: and ecx, edx
    *(bytes<0>*)<sym> = t832;

    // 0x1411bb74b: neg eax
    *(bytes<0>*)<sym> = t833;

    // 0x1411bb74d: lea r10d, [r11 + rax]
    *(bytes<0>*)<sym> = t834;

    // 0x1411bb751: add r10d, 0xce09f49
    *(bytes<0>*)<sym> = t835;

    // 0x1411bb758: and r10d, edx
    *(bytes<0>*)<sym> = t836;

    // 0x1411bb762: mov r9d, r15d
    *(bytes<0>*)<sym> = t837;

    // 0x1411bb765: and r9d, edx
    *(bytes<0>*)<sym> = t838;

    // 0x1411bb775: and eax, 0xc02120d
    *(bytes<0>*)<sym> = t839;

    // 0x1411bb77c: cmp r10d, ecx
    *(bytes<0>*)<sym> = t840;

    // 0x1411bb783: cmp ecx, ebx
    *(bytes<0>*)<sym> = t841;

    // 0x1411bb785: adc r15d, 0xe010906
    *(bytes<0>*)<sym> = t842;

    // 0x1411bb78f: sub ecx, eax
    *(bytes<0>*)<sym> = t843;

    // 0x1411bb791: sub ecx, esi
    *(bytes<0>*)<sym> = t844;

    // 0x1411bb79c: and ebx, r12d
    *(bytes<0>*)<sym> = t845;

    // 0x1411bb7b0: and r15d, r12d
    *(bytes<0>*)<sym> = t846;

    // 0x1411bb7b3: add eax, esi
    *(bytes<0>*)<sym> = t847;

    // 0x1411bb7b5: neg eax
    *(bytes<0>*)<sym> = t848;

    // 0x1411bb7b7: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t849;

    // 0x1411bb7c2: cmp ebx, r15d
    *(bytes<0>*)<sym> = t850;

    // 0x1411bb7dd: mov qword ptr [r12 + rbx], r13
    *(uint8_t*)0x7fff001fed37 = 0xdb;
    *(uint8_t*)0x7fff001fed36 = 0xdd;
    *(uint8_t*)0x7fff001fed35 = 0x4b;
    *(uint8_t*)0x7fff001fed34 = 0x9c;
    *(uint8_t*)0x7fff001fed33 = 0x38;
    *(uint8_t*)0x7fff001fed32 = 0xcb;
    *(uint8_t*)0x7fff001fed31 = 0x88;
    *(uint64_t*)0x7fff001fed30 = v9259;

    // 0x1411bb7e6: cmp r15d, r9d
    *(bytes<0>*)<sym> = t851;

    // 0x1411bb7fe: movzx eax, cl
    *(bytes<0>*)<sym> = t852;
    *(bytes<0>*)<sym> = t853;

    // 0x1411bb876: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t854;
    *(uint8_t*)0x7fff001fedde = t855;
    *(uint8_t*)0x7fff001feddd = t856;
    *(uint8_t*)0x7fff001feddc = t857;
    *(uint8_t*)0x7fff001feddb = t858;
    *(uint8_t*)0x7fff001fedda = t859;
    *(uint8_t*)0x7fff001fedd9 = t860;
    *(uint64_t*)0x7fff001fedd8 = v9503;

    // 0x1411bb8af: and r11d, 0x294d1a
    *(bytes<0>*)<sym> = t861;

    // 0x1411bb8bb: cmp rcx, rsi
    *(bytes<0>*)<sym> = t862;

    // 0x1411bb8c2: or edi, r11d
    *(bytes<0>*)<sym> = t863;

    // 0x1411bb8c5: cmp rsi, rdx
    *(bytes<0>*)<sym> = t864;

    // 0x1411bb8c8: adc eax, 0
    *(bytes<0>*)<sym> = t865;

    // 0x1411bb8cb: sub eax, edi
    *(bytes<0>*)<sym> = t866;

    // 0x1411bb8cd: add eax, 0x14a68d
    *(bytes<0>*)<sym> = t867;

    // 0x1411bb910: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t868;
    *(uint8_t*)0x7fff001fedb6 = t869;
    *(uint8_t*)0x7fff001fedb5 = t870;
    *(uint8_t*)0x7fff001fedb4 = t871;
    *(uint8_t*)0x7fff001fedb3 = t796;
    *(uint8_t*)0x7fff001fedb2 = t797;
    *(uint8_t*)0x7fff001fedb1 = t798;
    *(uint64_t*)0x7fff001fedb0 = v9715;

    // 0x1411bb935: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1411bb947: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x1;

    // 0x1411bb983: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t872;
    *(uint8_t*)0x7fff001fed76 = t873;
    *(uint8_t*)0x7fff001fed75 = t874;
    *(uint8_t*)0x7fff001fed74 = t875;
    *(uint8_t*)0x7fff001fed73 = t876;
    *(uint8_t*)0x7fff001fed72 = t877;
    *(uint8_t*)0x7fff001fed71 = t878;
    *(uint64_t*)0x7fff001fed70 = v9903;

    // 0x1411bbb65: mov qword ptr [rsi + rax], rdx
    *(uint8_t*)0x7fff001ff00f = t879;
    *(uint8_t*)0x7fff001ff00e = t880;
    *(uint8_t*)0x7fff001ff00d = t881;
    *(uint8_t*)0x7fff001ff00c = t882;
    *(uint8_t*)0x7fff001ff00b = t883;
    *(uint8_t*)0x7fff001ff00a = t884;
    *(uint8_t*)0x7fff001ff009 = t885;
    *(uint64_t*)0x7fff001ff008 = v10459;

    // 0x1411bbb69: mov eax, dword ptr [rbp - 0xcc]
    *(bytes<0>*)<sym> = t737;

    // 0x1411bbb72: movzx eax, al
    *(bytes<0>*)<sym> = t886;
    *(bytes<0>*)<sym> = t887;

    // 0x1411bbb7c: and r13d, eax
    *(bytes<0>*)<sym> = t888;

    // 0x1411bbb88: mov ebx, eax
    *(bytes<0>*)<sym> = t889;

    // 0x1411bbb96: mov edx, eax
    *(bytes<0>*)<sym> = t890;

    // 0x1411bbbb7: movzx edi, bl
    *(bytes<0>*)<sym> = t891;
    *(bytes<0>*)<sym> = t892;

    // 0x1411bbbba: and edi, r8d
    *(bytes<0>*)<sym> = t893;

    // 0x1411bbbfd: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t894;
    *(uint8_t*)0x7fff001fee46 = t895;
    *(uint8_t*)0x7fff001fee45 = t896;
    *(uint8_t*)0x7fff001fee44 = t897;
    *(uint8_t*)0x7fff001fee43 = t898;
    *(uint8_t*)0x7fff001fee42 = t899;
    *(uint8_t*)0x7fff001fee41 = t900;
    *(uint64_t*)0x7fff001fee40 = v10657;

    // 0x1411bbc05: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t901;
    *(uint8_t*)0x7fff001fee4e = t902;
    *(uint8_t*)0x7fff001fee4d = t903;
    *(uint8_t*)0x7fff001fee4c = t904;
    *(uint8_t*)0x7fff001fee4b = t905;
    *(uint8_t*)0x7fff001fee4a = t906;
    *(uint8_t*)0x7fff001fee49 = t907;
    *(uint64_t*)0x7fff001fee48 = v10670;

    // 0x1411bbc11: mov qword ptr [r12 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t908;
    *(uint8_t*)0x7fff001fee76 = t909;
    *(uint8_t*)0x7fff001fee75 = t910;
    *(uint8_t*)0x7fff001fee74 = t911;
    *(uint8_t*)0x7fff001fee73 = t912;
    *(uint8_t*)0x7fff001fee72 = t913;
    *(uint8_t*)0x7fff001fee71 = t914;
    *(uint64_t*)0x7fff001fee70 = v10683;

    // 0x1411bbc16: mov qword ptr [r12 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t915;
    *(uint8_t*)0x7fff001fee96 = t916;
    *(uint8_t*)0x7fff001fee95 = t917;
    *(uint8_t*)0x7fff001fee94 = t918;
    *(uint8_t*)0x7fff001fee93 = t919;
    *(uint8_t*)0x7fff001fee92 = t920;
    *(uint8_t*)0x7fff001fee91 = t921;
    *(uint64_t*)0x7fff001fee90 = v10010;

    // 0x1411bbc1b: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t922;
    *(uint8_t*)0x7fff001fef2e = t923;
    *(uint8_t*)0x7fff001fef2d = t924;
    *(uint8_t*)0x7fff001fef2c = t925;
    *(uint8_t*)0x7fff001fef2b = t926;
    *(uint8_t*)0x7fff001fef2a = t927;
    *(uint8_t*)0x7fff001fef29 = t928;
    *(uint64_t*)0x7fff001fef28 = v10082;

    // 0x1411bbc23: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t929;
    *(uint8_t*)0x7fff001fef36 = t930;
    *(uint8_t*)0x7fff001fef35 = t931;
    *(uint8_t*)0x7fff001fef34 = t932;
    *(uint8_t*)0x7fff001fef33 = t933;
    *(uint8_t*)0x7fff001fef32 = t934;
    *(uint8_t*)0x7fff001fef31 = t935;
    *(uint64_t*)0x7fff001fef30 = v10385;

    // 0x1411bbc2b: mov qword ptr [r12 + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = t936;
    *(uint8_t*)0x7fff001fef96 = t937;
    *(uint8_t*)0x7fff001fef95 = t938;
    *(uint8_t*)0x7fff001fef94 = t939;
    *(uint8_t*)0x7fff001fef93 = t940;
    *(uint8_t*)0x7fff001fef92 = t941;
    *(uint8_t*)0x7fff001fef91 = t942;
    *(uint64_t*)0x7fff001fef90 = v10409;

    // 0x1411bbc61: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t943;
    *(uint8_t*)0x7fff001fefae = t944;
    *(uint8_t*)0x7fff001fefad = t945;
    *(uint8_t*)0x7fff001fefac = t946;
    *(uint8_t*)0x7fff001fefab = t947;
    *(uint8_t*)0x7fff001fefaa = t948;
    *(uint8_t*)0x7fff001fefa9 = t949;
    *(uint64_t*)0x7fff001fefa8 = v10804;

    // 0x1411bbd4f: cmp rax, r9
    *(bytes<0>*)<sym> = v10880;

    // 0x1411bbd56: cmp r11, r9
    *(bytes<0>*)<sym> = v11039;

    // 0x1411bbd74: cmp rdi, rbx
    *(bytes<0>*)<sym> = v11057;

    // 0x1411bbd87: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411bbd8d: mov qword ptr [r12 + 0x160], r14
    *(uint8_t*)0x7fff001fefa7 = t950;
    *(uint8_t*)0x7fff001fefa6 = t951;
    *(uint8_t*)0x7fff001fefa5 = t952;
    *(uint8_t*)0x7fff001fefa4 = t953;
    *(uint8_t*)0x7fff001fefa3 = t954;
    *(uint8_t*)0x7fff001fefa2 = t955;
    *(uint8_t*)0x7fff001fefa1 = t956;
    *(uint64_t*)0x7fff001fefa0 = v10796;

    // 0x1411bbe0a: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t957;
    *(uint8_t*)0x7fff001fefb6 = t958;
    *(uint8_t*)0x7fff001fefb5 = t959;
    *(uint8_t*)0x7fff001fefb4 = t960;
    *(uint8_t*)0x7fff001fefb3 = t961;
    *(uint8_t*)0x7fff001fefb2 = t962;
    *(uint8_t*)0x7fff001fefb1 = t963;
    *(uint64_t*)0x7fff001fefb0 = v11353;

    // 0x1411bbe98: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t964;
    *(uint8_t*)0x7fff001fefde = t965;
    *(uint8_t*)0x7fff001fefdd = t966;
    *(uint8_t*)0x7fff001fefdc = t967;
    *(uint8_t*)0x7fff001fefdb = t968;
    *(uint8_t*)0x7fff001fefda = t969;
    *(uint8_t*)0x7fff001fefd9 = t970;
    *(uint64_t*)0x7fff001fefd8 = v11498;

    // 0x1411bbeb4: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t971;
    *(uint8_t*)0x7fff001fefe6 = t972;
    *(uint8_t*)0x7fff001fefe5 = t973;
    *(uint8_t*)0x7fff001fefe4 = t974;
    *(uint8_t*)0x7fff001fefe3 = t975;
    *(uint8_t*)0x7fff001fefe2 = t976;
    *(uint8_t*)0x7fff001fefe1 = t977;
    *(uint64_t*)0x7fff001fefe0 = v11527;

    // 0x140443d8f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x3d;
    *(uint64_t*)0x7fff001fee38 = 0x140443d94;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t978;

    // 0x140443d9c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x3d;
    *(uint64_t*)0x7fff001feff8 = 0x140443da0;

    // 0x14000fb7c: push r14
    *(uint8_t*)0x7fff001feff7 = t979;
    *(uint8_t*)0x7fff001feff6 = t980;
    *(uint8_t*)0x7fff001feff5 = t981;
    *(uint8_t*)0x7fff001feff4 = t982;
    *(uint8_t*)0x7fff001feff3 = t983;
    *(uint8_t*)0x7fff001feff2 = t984;
    *(uint8_t*)0x7fff001feff1 = t985;
    *(uint64_t*)0x7fff001feff0 = v11788;

    // 0x14000fb7e: push rsi
    *(uint8_t*)0x7fff001fefef = t986;
    *(uint8_t*)0x7fff001fefee = t987;
    *(uint8_t*)0x7fff001fefed = t988;
    *(uint8_t*)0x7fff001fefec = t989;
    *(uint8_t*)0x7fff001fefeb = t990;
    *(uint8_t*)0x7fff001fefea = t991;
    *(uint8_t*)0x7fff001fefe9 = t992;
    *(uint64_t*)0x7fff001fefe8 = v11796;

    // 0x14000fb7f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t993;
    *(uint8_t*)0x7fff001fefe6 = t994;
    *(uint8_t*)0x7fff001fefe5 = t995;
    *(uint8_t*)0x7fff001fefe4 = t996;
    *(uint8_t*)0x7fff001fefe3 = t997;
    *(uint8_t*)0x7fff001fefe2 = t998;
    *(uint8_t*)0x7fff001fefe1 = t999;
    *(uint64_t*)0x7fff001fefe0 = v11828;

    // 0x14000fb80: push rbx
    *(uint8_t*)0x7fff001fefdf = t1000;
    *(uint8_t*)0x7fff001fefde = t1001;
    *(uint8_t*)0x7fff001fefdd = t1002;
    *(uint8_t*)0x7fff001fefdc = t1003;
    *(uint8_t*)0x7fff001fefdb = t1004;
    *(uint8_t*)0x7fff001fefda = t1005;
    *(uint8_t*)0x7fff001fefd9 = t1006;
    *(uint64_t*)0x7fff001fefd8 = v11826;

    // 0x14000fbbe: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001ff087 = t1007;
    *(uint8_t*)0x7fff001ff086 = t1008;
    *(uint8_t*)0x7fff001ff085 = t1009;
    *(uint8_t*)0x7fff001ff084 = t1010;
    *(uint8_t*)0x7fff001ff083 = t1011;
    *(uint8_t*)0x7fff001ff082 = t1012;
    *(uint8_t*)0x7fff001ff081 = t1013;
    *(uint64_t*)0x7fff001ff080 = v11833;

    // 0x14000fbf9: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xfb;
    *(uint64_t*)0x7fff001fefa8 = 0x14000fbfb;

    // 0xaefb413ac896f530: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1014;
    *(uint8_t*)0xaefb413ac896f530 = t1014;

    // 0xaefb413ac896f532: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1015;
    *(uint8_t*)0xaefb413ac896f530 = t1015;

    // 0xaefb413ac896f534: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1016;
    *(uint8_t*)0xaefb413ac896f530 = t1016;

    // 0xaefb413ac896f536: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1017;
    *(uint8_t*)0xaefb413ac896f530 = t1017;

    // 0xaefb413ac896f538: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1018;
    *(uint8_t*)0xaefb413ac896f530 = t1018;

    // 0xaefb413ac896f53a: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1019;
    *(uint8_t*)0xaefb413ac896f530 = t1019;

    // 0xaefb413ac896f53c: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1020;
    *(uint8_t*)0xaefb413ac896f530 = t1020;

    // 0xaefb413ac896f53e: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1021;
    *(uint8_t*)0xaefb413ac896f530 = t1021;

    // 0xaefb413ac896f540: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1022;
    *(uint8_t*)0xaefb413ac896f530 = t1022;

    // 0xaefb413ac896f542: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1023;
    *(uint8_t*)0xaefb413ac896f530 = t1023;

    // 0xaefb413ac896f544: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1024;
    *(uint8_t*)0xaefb413ac896f530 = t1024;

    // 0xaefb413ac896f546: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1025;
    *(uint8_t*)0xaefb413ac896f530 = t1025;

    // 0xaefb413ac896f548: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1026;
    *(uint8_t*)0xaefb413ac896f530 = t1026;

    // 0xaefb413ac896f54a: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1027;
    *(uint8_t*)0xaefb413ac896f530 = t1027;

    // 0xaefb413ac896f54c: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1028;
    *(uint8_t*)0xaefb413ac896f530 = t1028;

    // 0xaefb413ac896f54e: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1029;
    *(uint8_t*)0xaefb413ac896f530 = t1029;

    // 0xaefb413ac896f550: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1030;
    *(uint8_t*)0xaefb413ac896f530 = t1030;

    // 0xaefb413ac896f552: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1031;
    *(uint8_t*)0xaefb413ac896f530 = t1031;

    // 0xaefb413ac896f554: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1032;
    *(uint8_t*)0xaefb413ac896f530 = t1032;

    // 0xaefb413ac896f556: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1033;
    *(uint8_t*)0xaefb413ac896f530 = t1033;

    // 0xaefb413ac896f558: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1034;
    *(uint8_t*)0xaefb413ac896f530 = t1034;

    // 0xaefb413ac896f55a: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1035;
    *(uint8_t*)0xaefb413ac896f530 = t1035;

    // 0xaefb413ac896f55c: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1036;
    *(uint8_t*)0xaefb413ac896f530 = t1036;

    // 0xaefb413ac896f55e: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1037;
    *(uint8_t*)0xaefb413ac896f530 = t1037;

    // 0xaefb413ac896f560: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1038;
    *(uint8_t*)0xaefb413ac896f530 = t1038;

    // 0xaefb413ac896f562: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1039;
    *(uint8_t*)0xaefb413ac896f530 = t1039;

    // 0xaefb413ac896f564: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1040;
    *(uint8_t*)0xaefb413ac896f530 = t1040;

    // 0xaefb413ac896f566: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1041;
    *(uint8_t*)0xaefb413ac896f530 = t1041;

    // 0xaefb413ac896f568: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1042;
    *(uint8_t*)0xaefb413ac896f530 = t1042;

    // 0xaefb413ac896f56a: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1043;
    *(uint8_t*)0xaefb413ac896f530 = t1043;

    // 0xaefb413ac896f56c: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1044;
    *(uint8_t*)0xaefb413ac896f530 = t1044;

    // 0xaefb413ac896f56e: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1045;
    *(uint8_t*)0xaefb413ac896f530 = t1045;

    // 0xaefb413ac896f570: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1046;
    *(uint8_t*)0xaefb413ac896f530 = t1046;

    // 0xaefb413ac896f572: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1047;
    *(uint8_t*)0xaefb413ac896f530 = t1047;

    // 0xaefb413ac896f574: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1048;
    *(uint8_t*)0xaefb413ac896f530 = t1048;

    // 0xaefb413ac896f576: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1049;
    *(uint8_t*)0xaefb413ac896f530 = t1049;

    // 0xaefb413ac896f578: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1050;
    *(uint8_t*)0xaefb413ac896f530 = t1050;

    // 0xaefb413ac896f57a: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1051;
    *(uint8_t*)0xaefb413ac896f530 = t1051;

    // 0xaefb413ac896f57c: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1052;
    *(uint8_t*)0xaefb413ac896f530 = t1052;

    // 0xaefb413ac896f57e: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1053;
    *(uint8_t*)0xaefb413ac896f530 = t1053;

    // 0xaefb413ac896f580: add byte ptr [rax], al
    *(uint8_t*)0xaefb413ac896f530 = t1054;
    *(uint8_t*)0xaefb413ac896f530 = t1054;
```
