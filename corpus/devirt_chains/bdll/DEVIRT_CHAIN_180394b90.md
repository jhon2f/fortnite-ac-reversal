# Devirtualized pseudocode — chain bdll_180394b90

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180394b90` |
| seed | `0x2d4f22ecb3675268` |
| insns_emulated | `4347` |
| expected_insns | `852` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x46ef5a15583e7cf6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1579 |
| raw mem_writes | 7386 |
| stmts after lifting | 3949 |
| constant-only writes before fold | 1769 |
| constant-only writes after fold  | 1769 |
| byte-stores coalesced | 219 |
| stmts killed by DCE | 1302 |
| CSE duplicate RHS avoided | 125 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.79 |

## Final register state (meta.final_regs)

```
   rax = 0x46ef5a15583e690e
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x46ef5a15583e7cf8
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2051), 0x0)
    t2 = concat(extract<63:8>(v2247), 0x1)
    t3 = (v2975 ^ v2055)
    t4 = (v3879 ^ v3877)
    t5 = (v3883 * v3877)
    t6 = (v3894 >> 0x3c)
    t7 = (v3903 >> 0x20)
    t8 = (v3905 >> (zext<64>(extract<7:0>(v3896)) & 0x3f))
    t9 = (v3921 ^ v3919)
   t10 = (v3925 * v3919)
   t11 = (v3936 >> 0x3c)
   t12 = (v3945 >> 0x20)
   t13 = (v3947 >> (zext<64>(extract<7:0>(v3938)) & 0x3f))
   t14 = (v3912 ^ v3890)
   t15 = (v3961 * v3877)
   t16 = (v3954 ^ v3932)
   t17 = (v3972 * v3919)
   t18 = (v3968 ^ v3979)
   t19 = (v3990 ^ v3983)
   t20 = (v4001 ^ v3999)
   t21 = (v4003 * v3999)
   t22 = (v4014 >> 0x3c)
   t23 = (v4023 >> 0x20)
   t24 = (v4025 >> (zext<64>(extract<7:0>(v4016)) & 0x3f))
   t25 = (v4032 ^ v4010)
   t26 = (v4039 * v3999)
   t27 = (v4046 ^ v3979)
   t28 = (v4057 ^ v4050)
   t29 = (v4066 | v3992)
   t30 = concat(0x0, ((v4154 == 1) ? 0x1 : 0x0))
   t31 = (v4182 ^ v4169)
   t32 = (v4184 * v4169)
   t33 = (v4195 >> 0x3c)
   t34 = (v4204 >> 0x20)
   t35 = (v4206 >> (zext<64>(extract<7:0>(v4197)) & 0x3f))
   t36 = (v4213 ^ v4191)
   t37 = (v4220 * v4169)
   t38 = concat(0x0, (0x1 & ((v4154 == 1) ? 0x1 : 0x0)))
   t39 = (v4227 ^ v3979)
   t40 = (v4245 ^ v4238)
   t41 = concat(0x0, ((v4252 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v4270)
   t43 = zext<?>(v4273)
   t44 = (v4296 ^ v4294)
   t45 = (v4298 * v4294)
   t46 = (v4309 >> 0x3c)
   t47 = (v4318 >> 0x20)
   t48 = (v4320 >> (zext<64>(extract<7:0>(v4311)) & 0x3f))
   t49 = (v4327 ^ v4305)
   t50 = (v4334 * v4294)
   t51 = (v4341 ^ v3979)
   t52 = (v4371 + v4345)
   t53 = (v4373 + v4363)
   t54 = (v4381 * v4281)
   t55 = (v4147 + v4389)
   t56 = (v4363 - v4389)
   t57 = (v4426 ^ v4424)
   t58 = (v4430 * v4424)
   t59 = (v4441 >> 0x3c)
   t60 = (v4450 >> 0x20)
   t61 = (v4452 >> (zext<64>(extract<7:0>(v4443)) & 0x3f))
   t62 = (v4468 ^ v4466)
   t63 = (v4470 * v4466)
   t64 = (v4481 >> 0x3c)
   t65 = (v4490 >> 0x20)
   t66 = (v4492 >> (zext<64>(extract<7:0>(v4483)) & 0x3f))
   t67 = (v4459 ^ v4437)
   t68 = (v4506 * v4424)
   t69 = (v4499 ^ v4477)
   t70 = (v4517 * v4466)
   t71 = (v4513 ^ v4524)
   t72 = (v4535 ^ v4528)
   t73 = (v4557 ^ v4555)
   t74 = (v4559 * v4555)
   t75 = (v4570 >> 0x3c)
   t76 = (v4579 >> 0x20)
   t77 = (v4581 >> (zext<64>(extract<7:0>(v4572)) & 0x3f))
   t78 = (v4588 ^ v4566)
   t79 = (v4595 * v4555)
   t80 = (v4602 ^ v4524)
   t81 = (v4613 ^ v4606)
   t82 = (v4637 ^ v4635)
   t83 = (v4652 * v4635)
   t84 = (v4663 >> 0x3c)
   t85 = (v4672 >> 0x20)
   t86 = (v4674 >> (zext<64>(extract<7:0>(v4665)) & 0x3f))
   t87 = (v4681 ^ v4659)
   t88 = (v4688 * v4635)
   t89 = (v4695 ^ v4524)
   t90 = (v4706 ^ v4699)
   t91 = (v4748 + v4412)
   t92 = (v4775 | v4537)
   t93 = (v4777 | v4715)
   t94 = concat(0x0, ((v4796 == 1) ? 0x1 : 0x0))
   t95 = (v4639 ^ v4800)
   t96 = (v4802 * v4800)
   t97 = (v4813 >> 0x3c)
   t98 = (v4822 >> 0x20)
   t99 = (v4824 >> (zext<64>(extract<7:0>(v4815)) & 0x3f))
  t100 = (v4831 ^ v4809)
  t101 = (v4979 * v4800)
  t102 = (v4986 ^ v4524)
  t103 = (v4412 + v4990)
  t104 = (v5018 + v5010)
  t105 = (v5053 + v5034)
  t106 = (v5115 + v5067)
  t107 = (v5579 - v4393)
  t108 = (v5605 + v5613)
  t109 = (v5428 - v5665)
  t110 = -(v5665)
  t111 = (v5776 - v5774)
  t112 = (v5822 * v5778)
  t113 = (v5835 - v5774)
  t114 = (v5837 - v5829)
  t115 = (v5778 - v5829)
  t116 = (v5829 + v5774)
  t117 = (v4888 - v5943)
  t118 = (v5953 | v4149)
  t119 = concat(extract<63:8>(v5955), ((v5960 == 0) ? 0x1 : 0x0))
  t120 = concat(extract<63:8>(v5955), (((v5960 == 0) ? 0x1 : 0x0) & 0xc0))
  t121 = zext<?>(v5979)
  t122 = (v5982 * v5945)
  t123 = (v5993 - v5943)
  t124 = (v5995 - v5989)
  t125 = (v5945 - v5989)
  t126 = (v5989 + v5943)
  t127 = (v6063 | v4615)
  t128 = (v5833 - v6072)
  t129 = concat(extract<63:8>(v6033), 0xc0)
  t130 = concat(extract<63:8>(v6033), 0xc1)
  t131 = (v6065 | v4537)
  t132 = concat(extract<63:8>(v6120), ((v6116 == 0) ? 0x1 : 0x0))
  t133 = concat(extract<63:8>(v6120), (((v6116 == 0) ? 0x1 : 0x0) | 0x1))
  t134 = concat(extract<63:8>(v6120), ((((v6116 == 0) ? 0x1 : 0x0) | 0x1) & 0xc1))
  t135 = zext<?>(v6183)
  t136 = (v6074 * v6186)
  t137 = (v6193 + v6072)
  t138 = (v5943 - v6226)
  t139 = (v6218 * v6236)
  t140 = (v6271 * v6236)
  t141 = (v6236 | v6252)
  t142 = (v6228 * v6283)
  t143 = (v5405 - v6226)
  t144 = (v6296 - v6290)
  t145 = (v6294 + v6318)
  t146 = -(v6318)
  t147 = (v6371 * v6186)
  t148 = (v6379 + v6369)
  t149 = (v6402 - v6404)
  t150 = (v6406 * v6186)
  t151 = (v6414 + v6404)
  t152 = (v6437 - v6439)
  t153 = (v6441 * v6186)
  t154 = (v6449 + v6439)
  t155 = -(v6482)
  t156 = (v6486 * v6283)
  t157 = (v6615 - v6482)
  t158 = (v6617 - v6494)
  t159 = (v6482 + v6637)
  t160 = -(v6637)
  t161 = (v6684 - v6238)
  t162 = (v6694 + v6686)
  t163 = (v5571 - v6238)
  t164 = (v6716 + v6724)
  t165 = (v6238 + v5034)
  t166 = (v6750 + v6742)
  t167 = (v6794 - v6802)
  t168 = (v6812 + v6804)
  t169 = (v6802 + v6792)
  t170 = (v6830 + v6822)
  t171 = (v6863 + v4990)
  t172 = (v6924 - v6279)
  t173 = (v6934 + v6926)
  t174 = (v6956 + v6948)
  t175 = (v6982 + v6279)
  t176 = (v7014 + v5640)
  t177 = (v6889 + v7022)
  t178 = (v7030 + 0x3afa2)
  t179 = (v7192 * v7190)
  t180 = (v7198 >> 0x20)
  t181 = (v7207 >> 0x3c)
  t182 = (v7200 >> (zext<64>(extract<7:0>(v7209)) & 0x3f))
  t183 = (v7216 ^ v7194)
  t184 = (v7223 * v7190)
  t185 = (v7230 ^ v7090)
  t186 = (v7241 * v7234)
  t187 = (v7247 ^ v7243)
  t188 = (v7256 * v7234)
  t189 = (v7262 ^ v7258)
  t190 = (v7271 * v7234)
  t191 = (v7277 ^ v7273)
  t192 = (v7286 * v7234)
  t193 = (v7292 ^ v7288)
  t194 = (v7311 * v7188)
  t195 = extract<127:64>((zext<?>(v7311) * zext<?>(v7188)))
  t196 = extract<63:0>(bvudiv(concat(v7314, v7313), zext<?>(v7279)))
  t197 = extract<63:0>(bvurem(concat(v7314, v7313), zext<?>(v7279)))
  t198 = (v7331 * v7188)
  t199 = extract<127:64>((zext<?>(v7331) * zext<?>(v7188)))
  t200 = (v7350 >> (zext<64>(extract<7:0>(v7249)) & 0x3f))
  t201 = extract<63:0>(bvudiv(concat(v7359, v7333), zext<?>(v7279)))
  t202 = extract<63:0>(bvurem(concat(v7359, v7333), zext<?>(v7279)))
  t203 = zext<?>(v7434)
  t204 = (v8185 + v7391)
  t205 = (v8202 - v8192)
  t206 = (v8214 + v8206)
  t207 = concat(extract<63:8>(v7584), 0x0)
  t208 = concat(extract<63:8>(v7584), 0x1)
  t209 = (v8311 + v8192)
  t210 = zext<?>(v8411)
  t211 = zext<?>(v8414)
  t212 = zext<?>(v8422)
  t213 = zext<?>(v8425)
  t214 = (v8433 >> 0x17)
  t215 = zext<?>(v8453)
  t216 = zext<?>(v8456)
  t217 = zext<?>(v8472)
  t218 = zext<?>(v8481)
  t219 = (v8473 << 0x17)
  t220 = (v8426 | v8489)
  t221 = (v8503 >> 0x2e)
  t222 = zext<?>(v8520)
  t223 = (v8529 & v8496)
  t224 = (v8521 << 0x2e)
  t225 = (v8531 | v8538)
  t226 = (v8204 - v8545)
  t227 = (v8573 ^ v8571)
  t228 = (v8575 * v8571)
  t229 = (v8586 >> 0x3c)
  t230 = (v8595 >> 0x20)
  t231 = (v8597 >> (zext<64>(extract<7:0>(v8588)) & 0x3f))
  t232 = (v8604 ^ v8582)
  t233 = (v8626 * v8571)
  t234 = (v8639 ^ v8637)
  t235 = (v8641 * v8637)
  t236 = (v8652 >> 0x3c)
  t237 = (v8661 >> 0x20)
  t238 = (v8663 >> (zext<64>(extract<7:0>(v8654)) & 0x3f))
  t239 = (v8670 ^ v8648)
  t240 = (v8677 * v8637)
  t241 = (v8684 ^ v8633)
  t242 = (v8695 + v8688)
  t243 = (v8707 ^ v8705)
  t244 = (v8709 * v8705)
  t245 = (v8720 >> 0x3c)
  t246 = (v8729 >> 0x20)
  t247 = (v8731 >> (zext<64>(extract<7:0>(v8722)) & 0x3f))
  t248 = (v8738 ^ v8716)
  t249 = (v8745 * v8705)
  t250 = (v8752 ^ v8633)
  t251 = (v8765 ^ v8763)
  t252 = (v8767 * v8763)
  t253 = (v8778 >> 0x3c)
  t254 = (v8787 >> 0x20)
  t255 = (v8789 >> (zext<64>(extract<7:0>(v8780)) & 0x3f))
  t256 = (v8803 ^ v8756)
  t257 = (v8796 ^ v8774)
  t258 = (v8812 * v8763)
  t259 = (v8819 ^ v8633)
  t260 = (v8830 ^ v8823)
  t261 = (v8832 | v8805)
  t262 = concat(0x0, ((v8851 == 1) ? 0x1 : 0x0))
  t263 = (v8349 ^ v8855)
  t264 = (v8857 * v8855)
  t265 = (v8868 >> 0x3c)
  t266 = (v8877 >> 0x20)
  t267 = (v8879 >> (zext<64>(extract<7:0>(v8870)) & 0x3f))
  t268 = (v8886 ^ v8864)
  t269 = (v8893 * v8855)
  t270 = (v8900 ^ v8633)
  t271 = concat(0x0, ((v8926 == 1) ? 0x1 : 0x0))
  t272 = zext<?>(v8930)
  t273 = (v8940 ^ v8938)
  t274 = (v8942 * v8938)
  t275 = (v8953 >> 0x3c)
  t276 = (v8962 >> 0x20)
  t277 = (v8964 >> (zext<64>(extract<7:0>(v8955)) & 0x3f))
  t278 = (v8931 * v8697)
  t279 = (v8971 ^ v8949)
  t280 = (v8982 * v8938)
  t281 = (v8995 ^ v8993)
  t282 = (v8997 * v8993)
  t283 = (v9008 >> 0x3c)
  t284 = (v9017 >> 0x20)
  t285 = (v9019 >> (zext<64>(extract<7:0>(v9010)) & 0x3f))
  t286 = (v9026 ^ v9004)
  t287 = (v9033 * v8993)
  t288 = (v8989 ^ v9040)
  t289 = (v9051 ^ v9044)
  t290 = (v9075 ^ v9073)
  t291 = (v9077 * v9073)
  t292 = (v9088 >> 0x3c)
  t293 = (v9097 >> 0x20)
  t294 = (v9099 >> (zext<64>(extract<7:0>(v9090)) & 0x3f))
  t295 = (v9106 ^ v9084)
  t296 = (v9113 * v9073)
  t297 = (v9120 ^ v9040)
  t298 = (v9131 ^ v9124)
  t299 = (v9184 - v8978)
  t300 = (v9198 | v9133)
  t301 = concat(0x0, ((v9205 == 1) ? 0x1 : 0x0))
  t302 = (v9211 ^ v9209)
  t303 = (v9213 * v9209)
  t304 = (v9224 >> 0x3c)
  t305 = (v9233 >> 0x20)
  t306 = (v9235 >> (zext<64>(extract<7:0>(v9226)) & 0x3f))
  t307 = (v9242 ^ v9220)
  t308 = (v9249 * v9209)
  t309 = concat(0x0, (0x1 & ((v9205 == 1) ? 0x1 : 0x0)))
  t310 = (v9256 ^ v9040)
  t311 = (v9274 ^ v9267)
  t312 = concat(0x0, ((v9281 == 1) ? 0x1 : 0x0))
  t313 = zext<?>(v9288)
  t314 = zext<?>(v9291)
  t315 = (v9314 ^ v9312)
  t316 = (v9316 * v9312)
  t317 = (v9327 >> 0x3c)
  t318 = (v9336 >> 0x20)
  t319 = (v9338 >> (zext<64>(extract<7:0>(v9329)) & 0x3f))
  t320 = (v9345 ^ v9323)
  t321 = (v9352 * v9312)
  t322 = (v9359 ^ v9040)
  t323 = (v9194 + v8978)
  t324 = (v9363 - v9370)
  t325 = (v9386 + v9378)
  t326 = (v9388 * v9299)
  t327 = (v9396 + v9370)
  t328 = (v9410 ^ v9408)
  t329 = (v9412 * v9408)
  t330 = (v9423 >> 0x3c)
  t331 = (v9432 >> 0x20)
  t332 = (v9434 >> (zext<64>(extract<7:0>(v9425)) & 0x3f))
  t333 = (v9450 ^ v9448)
  t334 = (v9452 * v9448)
  t335 = (v9463 >> 0x3c)
  t336 = (v9472 >> 0x20)
  t337 = (v9474 >> (zext<64>(extract<7:0>(v9465)) & 0x3f))
  t338 = (v9441 ^ v9419)
  t339 = (v9488 * v9408)
  t340 = (v9481 ^ v9459)
  t341 = (v9499 * v9448)
  t342 = (v9495 ^ v9506)
  t343 = (v9517 ^ v9510)
  t344 = (v9528 ^ v9526)
  t345 = (v9530 * v9526)
  t346 = (v9541 >> 0x3c)
  t347 = (v9550 >> 0x20)
  t348 = (v9552 >> (zext<64>(extract<7:0>(v9543)) & 0x3f))
  t349 = (v9559 ^ v9537)
  t350 = (v9566 * v9526)
  t351 = (v9573 ^ v9506)
  t352 = (v9584 ^ v9577)
  t353 = (v9604 - v9400)
  t354 = (v9586 | v9519)
  t355 = concat(extract<63:8>(v9577), ((v9636 == 1) ? 0x1 : 0x0))
  t356 = (v9653 ^ v9651)
  t357 = (v9666 * v9651)
  t358 = (v9677 >> 0x3c)
  t359 = (v9686 >> 0x20)
  t360 = (v9688 >> (zext<64>(extract<7:0>(v9679)) & 0x3f))
  t361 = (v9695 ^ v9673)
  t362 = (v9702 * v9651)
  t363 = concat(extract<63:8>(v9577), (((v9636 == 1) ? 0x1 : 0x0) & 0x1))
  t364 = (v9709 ^ v9506)
  t365 = (v9727 ^ v9720)
  t366 = concat(0x0, ((v9734 == 1) ? 0x1 : 0x0))
  t367 = zext<?>(v9752)
  t368 = zext<?>(v9755)
  t369 = (v9778 ^ v9776)
  t370 = (v9780 * v9776)
  t371 = (v9791 >> 0x3c)
  t372 = (v9800 >> 0x20)
  t373 = (v9802 >> (zext<64>(extract<7:0>(v9793)) & 0x3f))
  t374 = (v9809 ^ v9787)
  t375 = (v9816 * v9776)
  t376 = (v9823 ^ v9506)
  t377 = (v9827 - v9400)
  t378 = (v9834 - v9627)
  t379 = (v9850 + v9842)
  t380 = (v9852 * v9763)
  t381 = concat(extract<63:8>(v9577), 0x0)
  t382 = (v9893 ^ v9889)
  t383 = (v9895 * v9889)
  t384 = (v9906 >> 0x3c)
  t385 = (v9915 >> 0x20)
  t386 = (v9917 >> (zext<64>(extract<7:0>(v9908)) & 0x3f))
  t387 = (v9924 ^ v9902)
  t388 = (v9931 * v9889)
  t389 = (v9944 ^ v9942)
  t390 = (v9946 * v9942)
  t391 = (v9957 >> 0x3c)
  t392 = (v9966 >> 0x20)
  t393 = (v9968 >> (zext<64>(extract<7:0>(v9959)) & 0x3f))
  t394 = (v9975 ^ v9953)
  t395 = (v9982 * v9942)
  t396 = (v9938 ^ v9989)
  t397 = (v10002 ^ v10000)
  t398 = (v10004 * v10000)
  t399 = (v10015 >> 0x3c)
  t400 = (v10024 >> 0x20)
  t401 = (v10026 >> (zext<64>(extract<7:0>(v10017)) & 0x3f))
  t402 = (v10040 ^ v9993)
  t403 = (v10033 ^ v10011)
  t404 = (v10049 * v10000)
  t405 = (v10056 ^ v9989)
  t406 = (v10067 ^ v10060)
  t407 = (v9627 + v9860)
  t408 = (v10085 + v9400)
  t409 = (v10095 - v10087)
  t410 = (v10069 | v10042)
  t411 = concat(extract<63:8>(v10122), ((v10127 == 1) ? 0x1 : 0x0))
  t412 = (v10144 ^ v10131)
  t413 = (v10146 * v10131)
  t414 = (v10157 >> 0x3c)
  t415 = (v10166 >> 0x20)
  t416 = (v10168 >> (zext<64>(extract<7:0>(v10159)) & 0x3f))
  t417 = (v10175 ^ v10153)
  t418 = (v10182 * v10131)
  t419 = concat(extract<63:8>(v10122), 0x0)
  t420 = (v10189 ^ v9989)
  t421 = concat(0x0, ((v10222 == 1) ? 0x1 : 0x0))
  t422 = (v9891 ^ v10228)
  t423 = (v10230 * v10228)
  t424 = (v10241 >> 0x3c)
  t425 = (v10250 >> 0x20)
  t426 = (v10252 >> (zext<64>(extract<7:0>(v10243)) & 0x3f))
  t427 = (v10259 ^ v10237)
  t428 = (v10275 * v10228)
  t429 = (v10282 ^ v9989)
  t430 = (v10304 - v9400)
  t431 = (v10306 - v9627)
  t432 = (v10314 - v9860)
  t433 = (v10338 + v10330)
  t434 = (v10087 + v8142)
  t435 = (v10364 + v10356)
  t436 = (v9276 | v9133)
  t437 = (v10404 - v10406)
  t438 = (v10447 | v10449)
  t439 = concat(extract<63:8>(v10378), 0x74)
  t440 = concat(extract<63:8>(v10356), 0x0)
  t441 = (v10397 | v9053)
  t442 = concat(0xae8d6a58ca6637, ((v10474 == 0) ? 0x1 : 0x0))
  t443 = concat(0xae8d6a58ca6637, (((v10474 == 0) ? 0x1 : 0x0) & 0x74))
  t444 = zext<?>(v10499)
  t445 = (v10500 | v10451)
  t446 = (v10509 * v10502)
  t447 = (v10511 + v10406)
  t448 = (v10480 - v10534)
  t449 = (v10544 | v9166)
  t450 = (v10536 * v10546)
  t451 = (v10557 | v10420)
  t452 = (v10566 - v10534)
  t453 = (v10568 - v10553)
  t454 = (v10576 * v10559)
  t455 = (v10584 + v10553)
  t456 = (v10534 + v10588)
  t457 = -(v10588)
  t458 = (v10666 ^ v10674)
  t459 = (v10683 - v10676)
  t460 = (v10685 * v10502)
  t461 = (v10693 + v10676)
  t462 = (v10546 | v10429)
  t463 = (v10674 - v10723)
  t464 = (v10716 | v10449)
  t465 = (v10733 * v10725)
  t466 = (v10740 + v10723)
  t467 = (v10765 >> 0x1a)
  t468 = zext<?>(v10776)
  t469 = zext<?>(v10779)
  t470 = zext<?>(v10787)
  t471 = zext<?>(v10795)
  t472 = zext<?>(v10803)
  t473 = zext<?>(v10811)
  t474 = zext<?>(v10819)
  t475 = zext<?>(v10822)
  t476 = zext<?>(v10832)
  t477 = zext<?>(v10843)
  t478 = zext<?>(v10858)
  t479 = zext<?>(v10866)
  t480 = (v10859 * 0x455465)
  t481 = (v10878 << 0x1a)
  t482 = (v10867 * 0x455465)
  t483 = (v10880 + v10887)
  t484 = (v10867 * 0x341f75b)
  t485 = (v10914 << 0x1a)
  t486 = (v10916 + v10902)
  t487 = (v10902 & v10931)
  t488 = (v10951 & v10931)
  t489 = zext<?>(v10962)
  t490 = zext<?>(v10965)
  t491 = zext<?>(v10973)
  t492 = zext<?>(v10982)
  t493 = zext<?>(v10985)
  t494 = zext<?>(v10993)
  t495 = zext<?>(v11002)
  t496 = zext<?>(v11011)
  t497 = zext<?>(v11020)
  t498 = (v11028 >> 0x1a)
  t499 = (v10923 >> 0x19)
  t500 = zext<?>(v11044)
  t501 = concat(0x0, ((v11061 == 1) ? 0x1 : 0x0))
  t502 = concat(0x0, (((~(v11085) & ~(v11089)) == 1) ? 0x1 : 0x0))
  t503 = zext<?>(v11100)
  t504 = zext<?>(v11111)
  t505 = zext<?>(v11122)
  t506 = zext<?>(v11137)
  t507 = zext<?>(v11146)
  t508 = zext<?>(v11155)
  t509 = (v11147 << 0x1a)
  t510 = (v11021 | v11163)
  t511 = zext<?>(v11177)
  t512 = zext<?>(v11182)
  t513 = zext<?>(v11187)
  t514 = (v10874 >> 0x1a)
  t515 = zext<?>(v11203)
  t516 = (v10910 >> 0x1a)
  t517 = zext<?>(v11219)
  t518 = concat(0x0, (((~(v11239) & ~(v11243)) == 1) ? 0x1 : 0x0))
  t519 = (v11249 >> 0x1a)
  t520 = zext<?>(v11258)
  t521 = zext<?>(v11266)
  t522 = zext<?>(v11269)
  t523 = zext<?>(v11277)
  t524 = zext<?>(v11285)
  t525 = (v11293 >> 0x34)
  t526 = zext<?>(v11310)
  t527 = zext<?>(v11319)
  t528 = zext<?>(v11322)
  t529 = concat(extract<63:16>(v11323), (extract<15:0>(v11322) + zext<?>(v11334)))
  t530 = concat(extract<63:16>(v11295), (extract<15:0>(v11295) + zext<?>(v11350)))
  t531 = zext<?>(v11364)
  t532 = zext<?>(v11373)
  t533 = zext<?>(v11382)
  t534 = zext<?>(v11387)
  t535 = zext<?>(v11404)
  t536 = concat(0x0, ((v11425 == 1) ? 0x1 : 0x0))
  t537 = zext<?>(v11429)
  t538 = concat(0x0, ((v11450 == 1) ? 0x1 : 0x0))
  t539 = zext<?>(v11458)
  t540 = (v10953 >> 0x33)
  t541 = zext<?>(v11473)
  t542 = zext<?>(v11476)
  t543 = concat(0x0, (((~(v11493) & ~(v11497)) == 1) ? 0x1 : 0x0))
  t544 = zext<?>(v11501)
  t545 = zext<?>(v11504)
  t546 = zext<?>(v11512)
  t547 = concat(0x0, ((v11533 == 1) ? 0x1 : 0x0))
  t548 = zext<?>(v11537)
  t549 = zext<?>(v11545)
  t550 = zext<?>(v11553)
  t551 = zext<?>(v11562)
  t552 = zext<?>(v11571)
  t553 = (v11170 & v11580)
  t554 = zext<?>(v11589)
  t555 = (v11590 << 0x34)
  t556 = (v11582 | v11598)
  t557 = concat(extract<63:8>(v11405), 0x0)
  t558 = concat(extract<63:8>(v11513), 0x74)
  t559 = (v11623 | v9631)
  t560 = concat(extract<63:8>(v11686), ((v11630 == 0) ? 0x1 : 0x0))
  t561 = concat(extract<63:8>(v11686), (((v11630 == 0) ? 0x1 : 0x0) & 0x74))
  t562 = zext<?>(v11716)
  t563 = (v11728 - v11605)
  t564 = (v11730 * v11721)
  t565 = (v11738 + v11605)
  t566 = (v11791 + v10286)
  t567 = (v11870 * v9292)
  t568 = (v11864 - v11878)
  t569 = (v11890 + v11882)
  t570 = (v11882 - v11900)
  t571 = (v11912 + v11904)
  t572 = (v11914 * v9756)
  t573 = (v11904 - v11922)
  t574 = (v11936 + v11934)
  t575 = (v11950 + v11878)
  t576 = (v11958 + v11900)
  t577 = (v11966 + v11922)
  t578 = (v11990 + v11982)
  t579 = (v11992 + v11634)
  t580 = extract<63:56>(v2059)
  t581 = extract<55:48>(v2059)
  t582 = extract<47:40>(v2059)
  t583 = extract<39:32>(v2059)
  t584 = extract<31:24>(v2059)
  t585 = extract<23:16>(v2059)
  t586 = extract<15:8>(v2059)
  t587 = extract<63:56>(v2050)
  t588 = extract<55:48>(v2050)
  t589 = extract<47:40>(v2050)
  t590 = extract<39:32>(v2050)
  t591 = extract<31:24>(v2050)
  t592 = extract<23:16>(v2050)
  t593 = extract<15:8>(v2050)
  t594 = extract<63:56>(v2056)
  t595 = extract<55:48>(v2056)
  t596 = extract<47:40>(v2056)
  t597 = extract<39:32>(v2056)
  t598 = extract<31:24>(v2056)
  t599 = extract<23:16>(v2056)
  t600 = extract<15:8>(v2056)
  t601 = extract<63:56>(v2048)
  t602 = extract<55:48>(v2048)
  t603 = extract<47:40>(v2048)
  t604 = extract<39:32>(v2048)
  t605 = extract<31:24>(v2048)
  t606 = extract<23:16>(v2048)
  t607 = extract<15:8>(v2048)
  t608 = extract<63:56>(v2049)
  t609 = extract<55:48>(v2049)
  t610 = extract<47:40>(v2049)
  t611 = extract<39:32>(v2049)
  t612 = extract<31:24>(v2049)
  t613 = extract<23:16>(v2049)
  t614 = extract<15:8>(v2049)
  t615 = extract<63:56>(v2055)
  t616 = extract<55:48>(v2055)
  t617 = extract<47:40>(v2055)
  t618 = extract<39:32>(v2055)
  t619 = extract<31:24>(v2055)
  t620 = extract<23:16>(v2055)
  t621 = extract<15:8>(v2055)
  t622 = extract<63:56>(v2054)
  t623 = extract<55:48>(v2054)
  t624 = extract<47:40>(v2054)
  t625 = extract<39:32>(v2054)
  t626 = extract<31:24>(v2054)
  t627 = extract<23:16>(v2054)
  t628 = extract<15:8>(v2054)
  t629 = extract<63:56>(v2051)
  t630 = extract<55:48>(v2051)
  t631 = extract<47:40>(v2051)
  t632 = extract<39:32>(v2051)
  t633 = extract<31:24>(v2051)
  t634 = extract<23:16>(v2051)
  t635 = extract<15:8>(v2051)
  t636 = extract<63:56>(v2247)
  t637 = extract<55:48>(v2247)
  t638 = extract<47:40>(v2247)
  t639 = extract<39:32>(v2247)
  t640 = extract<31:24>(v2247)
  t641 = extract<23:16>(v2247)
  t642 = extract<15:8>(v2247)
  t643 = extract<63:56>(v2058)
  t644 = extract<55:48>(v2058)
  t645 = extract<47:40>(v2058)
  t646 = extract<39:32>(v2058)
  t647 = extract<31:24>(v2058)
  t648 = extract<23:16>(v2058)
  t649 = extract<15:8>(v2058)
  t650 = extract<63:56>(v2053)
  t651 = extract<55:48>(v2053)
  t652 = extract<47:40>(v2053)
  t653 = extract<39:32>(v2053)
  t654 = extract<31:24>(v2053)
  t655 = extract<23:16>(v2053)
  t656 = extract<15:8>(v2053)
  t657 = extract<63:56>(v2057)
  t658 = extract<55:48>(v2057)
  t659 = extract<47:40>(v2057)
  t660 = extract<39:32>(v2057)
  t661 = extract<31:24>(v2057)
  t662 = extract<23:16>(v2057)
  t663 = extract<15:8>(v2057)
  t664 = extract<63:56>(v3707)
  t665 = extract<55:48>(v3707)
  t666 = extract<47:40>(v3707)
  t667 = extract<39:32>(v3707)
  t668 = extract<31:24>(v3707)
  t669 = extract<23:16>(v3707)
  t670 = extract<15:8>(v3707)
  t671 = extract<63:56>(v4149)
  t672 = extract<55:48>(v4149)
  t673 = extract<47:40>(v4149)
  t674 = extract<39:32>(v4149)
  t675 = extract<31:24>(v4149)
  t676 = extract<23:16>(v4149)
  t677 = extract<15:8>(v4149)
  t678 = extract<63:56>(v3923)
  t679 = extract<55:48>(v3923)
  t680 = extract<47:40>(v3923)
  t681 = extract<39:32>(v3923)
  t682 = extract<31:24>(v3923)
  t683 = extract<23:16>(v3923)
  t684 = extract<15:8>(v3923)
  t685 = extract<63:56>(v4247)
  t686 = extract<55:48>(v4247)
  t687 = extract<47:40>(v4247)
  t688 = extract<39:32>(v4247)
  t689 = extract<31:24>(v4247)
  t690 = extract<23:16>(v4247)
  t691 = extract<15:8>(v4247)
  t692 = (0x1 & ((v4154 == 1) ? 0x1 : 0x0))
  t693 = zext<?>(v4269)
  t694 = (extract<31:0>(v4267) & v4270)
  t695 = extract<63:56>(v4274)
  t696 = extract<55:48>(v4274)
  t697 = extract<47:40>(v4274)
  t698 = extract<39:32>(v4274)
  t699 = extract<31:24>(v4273)
  t700 = extract<23:16>(v4273)
  t701 = extract<15:8>(v4273)
  t702 = extract<63:56>(v4345)
  t703 = extract<55:48>(v4345)
  t704 = extract<47:40>(v4345)
  t705 = extract<39:32>(v4345)
  t706 = extract<31:24>(v4345)
  t707 = extract<23:16>(v4345)
  t708 = extract<15:8>(v4345)
  t709 = extract<63:56>(v4393)
  t710 = extract<55:48>(v4393)
  t711 = extract<47:40>(v4393)
  t712 = extract<39:32>(v4393)
  t713 = extract<31:24>(v4393)
  t714 = extract<23:16>(v4393)
  t715 = extract<15:8>(v4393)
  t716 = extract<63:56>(v4537)
  t717 = extract<55:48>(v4537)
  t718 = extract<47:40>(v4537)
  t719 = extract<39:32>(v4537)
  t720 = extract<31:24>(v4537)
  t721 = extract<23:16>(v4537)
  t722 = extract<15:8>(v4537)
  t723 = extract<63:56>(v4615)
  t724 = extract<55:48>(v4615)
  t725 = extract<47:40>(v4615)
  t726 = extract<39:32>(v4615)
  t727 = extract<31:24>(v4615)
  t728 = extract<23:16>(v4615)
  t729 = extract<15:8>(v4615)
  t730 = extract<63:56>(v4428)
  t731 = extract<55:48>(v4428)
  t732 = extract<47:40>(v4428)
  t733 = extract<39:32>(v4428)
  t734 = extract<31:24>(v4428)
  t735 = extract<23:16>(v4428)
  t736 = extract<15:8>(v4428)
  t737 = extract<63:56>(v4708)
  t738 = extract<55:48>(v4708)
  t739 = extract<47:40>(v4708)
  t740 = extract<39:32>(v4708)
  t741 = extract<31:24>(v4708)
  t742 = extract<23:16>(v4708)
  t743 = extract<15:8>(v4708)
  t744 = extract<63:56>(v4875)
  t745 = extract<55:48>(v4875)
  t746 = extract<47:40>(v4875)
  t747 = extract<39:32>(v4875)
  t748 = extract<31:24>(v4875)
  t749 = extract<23:16>(v4875)
  t750 = extract<15:8>(v4875)
  t751 = extract<63:56>(v4890)
  t752 = extract<55:48>(v4890)
  t753 = extract<47:40>(v4890)
  t754 = extract<39:32>(v4890)
  t755 = extract<31:24>(v4890)
  t756 = extract<23:16>(v4890)
  t757 = extract<15:8>(v4890)
  t758 = extract<63:56>(v4903)
  t759 = extract<55:48>(v4903)
  t760 = extract<47:40>(v4903)
  t761 = extract<39:32>(v4903)
  t762 = extract<31:24>(v4903)
  t763 = extract<23:16>(v4903)
  t764 = extract<15:8>(v4903)
  t765 = extract<63:56>(v4918)
  t766 = extract<55:48>(v4918)
  t767 = extract<47:40>(v4918)
  t768 = extract<39:32>(v4918)
  t769 = extract<31:24>(v4918)
  t770 = extract<23:16>(v4918)
  t771 = extract<15:8>(v4918)
  t772 = extract<63:56>(v4931)
  t773 = extract<55:48>(v4931)
  t774 = extract<47:40>(v4931)
  t775 = extract<39:32>(v4931)
  t776 = extract<31:24>(v4931)
  t777 = extract<23:16>(v4931)
  t778 = extract<15:8>(v4931)
  t779 = extract<63:56>(v4990)
  t780 = extract<55:48>(v4990)
  t781 = extract<47:40>(v4990)
  t782 = extract<39:32>(v4990)
  t783 = extract<31:24>(v4990)
  t784 = extract<23:16>(v4990)
  t785 = extract<15:8>(v4990)
  t786 = extract<63:56>(v5640)
  t787 = extract<55:48>(v5640)
  t788 = extract<47:40>(v5640)
  t789 = extract<39:32>(v5640)
  t790 = extract<31:24>(v5640)
  t791 = extract<23:16>(v5640)
  t792 = extract<15:8>(v5640)
  t793 = (((v5960 == 0) ? 0x1 : 0x0) & 0xc0)
  t794 = zext<?>(v5978)
  t795 = extract<63:56>(v6120)
  t796 = extract<55:48>(v6120)
  t797 = extract<47:40>(v6120)
  t798 = extract<39:32>(v6120)
  t799 = extract<31:24>(v6120)
  t800 = extract<23:16>(v6120)
  t801 = extract<15:8>(v6120)
  t802 = extract<63:56>(v5766)
  t803 = extract<55:48>(v5766)
  t804 = extract<47:40>(v5766)
  t805 = extract<39:32>(v5766)
  t806 = extract<31:24>(v5766)
  t807 = extract<23:16>(v5766)
  t808 = extract<15:8>(v5766)
  t809 = extract<63:56>(v5895)
  t810 = extract<55:48>(v5895)
  t811 = extract<47:40>(v5895)
  t812 = extract<39:32>(v5895)
  t813 = extract<31:24>(v5895)
  t814 = extract<23:16>(v5895)
  t815 = extract<15:8>(v5895)
  t816 = extract<63:56>(v6055)
  t817 = extract<55:48>(v6055)
  t818 = extract<47:40>(v6055)
  t819 = extract<39:32>(v6055)
  t820 = extract<31:24>(v6055)
  t821 = extract<23:16>(v6055)
  t822 = extract<15:8>(v6055)
  t823 = ((((v6116 == 0) ? 0x1 : 0x0) | 0x1) & 0xc1)
  t824 = zext<?>(v6182)
  t825 = extract<63:56>(v6197)
  t826 = extract<55:48>(v6197)
  t827 = extract<47:40>(v6197)
  t828 = extract<39:32>(v6197)
  t829 = extract<31:24>(v6197)
  t830 = extract<23:16>(v6197)
  t831 = extract<15:8>(v6197)
  t832 = extract<63:56>(v6348)
  t833 = extract<55:48>(v6348)
  t834 = extract<47:40>(v6348)
  t835 = extract<39:32>(v6348)
  t836 = extract<31:24>(v6348)
  t837 = extract<23:16>(v6348)
  t838 = extract<15:8>(v6348)
  t839 = extract<63:56>(v6383)
  t840 = extract<55:48>(v6383)
  t841 = extract<47:40>(v6383)
  t842 = extract<39:32>(v6383)
  t843 = extract<31:24>(v6383)
  t844 = extract<23:16>(v6383)
  t845 = extract<15:8>(v6383)
  t846 = extract<63:56>(v6418)
  t847 = extract<55:48>(v6418)
  t848 = extract<47:40>(v6418)
  t849 = extract<39:32>(v6418)
  t850 = extract<31:24>(v6418)
  t851 = extract<23:16>(v6418)
  t852 = extract<15:8>(v6418)
  t853 = extract<63:56>(v6453)
  t854 = extract<55:48>(v6453)
  t855 = extract<47:40>(v6453)
  t856 = extract<39:32>(v6453)
  t857 = extract<31:24>(v6453)
  t858 = extract<23:16>(v6453)
  t859 = extract<15:8>(v6453)
  t860 = extract<63:56>(v6665)
  t861 = extract<55:48>(v6665)
  t862 = extract<47:40>(v6665)
  t863 = extract<39:32>(v6665)
  t864 = extract<31:24>(v6665)
  t865 = extract<23:16>(v6665)
  t866 = extract<15:8>(v6665)
  t867 = extract<63:56>(v6764)
  t868 = extract<55:48>(v6764)
  t869 = extract<47:40>(v6764)
  t870 = extract<39:32>(v6764)
  t871 = extract<31:24>(v6764)
  t872 = extract<23:16>(v6764)
  t873 = extract<15:8>(v6764)
  t874 = extract<63:56>(v6844)
  t875 = extract<55:48>(v6844)
  t876 = extract<47:40>(v6844)
  t877 = extract<39:32>(v6844)
  t878 = extract<31:24>(v6844)
  t879 = extract<23:16>(v6844)
  t880 = extract<15:8>(v6844)
  t881 = extract<63:56>(v7116)
  t882 = extract<55:48>(v7116)
  t883 = extract<47:40>(v7116)
  t884 = extract<39:32>(v7116)
  t885 = extract<31:24>(v7116)
  t886 = extract<23:16>(v7116)
  t887 = extract<15:8>(v7116)
  t888 = extract<63:56>(v7074)
  t889 = extract<55:48>(v7074)
  t890 = extract<47:40>(v7074)
  t891 = extract<39:32>(v7074)
  t892 = extract<31:24>(v7074)
  t893 = extract<23:16>(v7074)
  t894 = extract<15:8>(v7074)
  t895 = extract<63:56>(v7108)
  t896 = extract<55:48>(v7108)
  t897 = extract<47:40>(v7108)
  t898 = extract<39:32>(v7108)
  t899 = extract<31:24>(v7108)
  t900 = extract<23:16>(v7108)
  t901 = extract<15:8>(v7108)
  t902 = (v7264 & v7249)
  t903 = (v7264 - v7294)
  t904 = extract<63:56>(v7388)
  t905 = extract<55:48>(v7388)
  t906 = extract<47:40>(v7388)
  t907 = extract<39:32>(v7388)
  t908 = extract<31:24>(v7388)
  t909 = extract<23:16>(v7388)
  t910 = extract<15:8>(v7388)
  t911 = extract<63:56>(bvurem(concat(v7314, v7313), zext<?>(v7279)))
  t912 = extract<55:48>(bvurem(concat(v7314, v7313), zext<?>(v7279)))
  t913 = extract<47:40>(bvurem(concat(v7314, v7313), zext<?>(v7279)))
  t914 = extract<39:32>(bvurem(concat(v7314, v7313), zext<?>(v7279)))
  t915 = extract<31:24>(bvurem(concat(v7314, v7313), zext<?>(v7279)))
  t916 = extract<23:16>(bvurem(concat(v7314, v7313), zext<?>(v7279)))
  t917 = extract<15:8>(bvurem(concat(v7314, v7313), zext<?>(v7279)))
  t918 = extract<63:56>(zext<?>(v7434))
  t919 = extract<55:48>(zext<?>(v7434))
  t920 = extract<47:40>(zext<?>(v7434))
  t921 = extract<39:32>(zext<?>(v7434))
  t922 = extract<31:24>(zext<?>(v7434))
  t923 = extract<23:16>(zext<?>(v7434))
  t924 = extract<15:8>(v7434)
  t925 = extract<63:56>(v7446)
  t926 = extract<55:48>(v7446)
  t927 = extract<47:40>(v7446)
  t928 = extract<39:32>(v7446)
  t929 = extract<31:24>(v7446)
  t930 = extract<23:16>(v7446)
  t931 = extract<63:56>(bvurem(concat(v7359, v7333), zext<?>(v7279)))
  t932 = extract<55:48>(bvurem(concat(v7359, v7333), zext<?>(v7279)))
  t933 = extract<47:40>(bvurem(concat(v7359, v7333), zext<?>(v7279)))
  t934 = extract<39:32>(bvurem(concat(v7359, v7333), zext<?>(v7279)))
  t935 = extract<31:24>(bvurem(concat(v7359, v7333), zext<?>(v7279)))
  t936 = extract<23:16>(bvurem(concat(v7359, v7333), zext<?>(v7279)))
  t937 = extract<15:8>(bvurem(concat(v7359, v7333), zext<?>(v7279)))
  t938 = extract<63:56>(v7385)
  t939 = extract<55:48>(v7385)
  t940 = extract<47:40>(v7385)
  t941 = extract<39:32>(v7385)
  t942 = extract<31:24>(v7385)
  t943 = extract<23:16>(v7385)
  t944 = extract<15:8>(v7385)
  t945 = extract<63:56>(v7249)
  t946 = extract<55:48>(v7249)
  t947 = extract<47:40>(v7249)
  t948 = extract<39:32>(v7249)
  t949 = extract<31:24>(v7249)
  t950 = extract<23:16>(v7249)
  t951 = extract<15:8>(v7249)
  t952 = extract<63:56>(v7279)
  t953 = extract<55:48>(v7279)
  t954 = extract<47:40>(v7279)
  t955 = extract<39:32>(v7279)
  t956 = extract<31:24>(v7279)
  t957 = extract<23:16>(v7279)
  t958 = extract<15:8>(v7279)
  t959 = extract<63:56>(v7096)
  t960 = extract<55:48>(v7096)
  t961 = extract<47:40>(v7096)
  t962 = extract<39:32>(v7096)
  t963 = extract<31:24>(v7096)
  t964 = extract<23:16>(v7096)
  t965 = extract<15:8>(v7096)
  t966 = extract<63:56>(v7100)
  t967 = extract<55:48>(v7100)
  t968 = extract<47:40>(v7100)
  t969 = extract<39:32>(v7100)
  t970 = extract<31:24>(v7100)
  t971 = extract<23:16>(v7100)
  t972 = extract<15:8>(v7100)
  t973 = extract<63:56>(v7584)
  t974 = extract<55:48>(v7584)
  t975 = extract<47:40>(v7584)
  t976 = extract<39:32>(v7584)
  t977 = extract<31:24>(v7584)
  t978 = extract<23:16>(v7584)
  t979 = extract<15:8>(v7584)
  t980 = extract<63:56>(v7110)
  t981 = extract<55:48>(v7110)
  t982 = extract<47:40>(v7110)
  t983 = extract<39:32>(v7110)
  t984 = extract<31:24>(v7110)
  t985 = extract<23:16>(v7110)
  t986 = extract<15:8>(v7110)
  t987 = extract<63:56>(v7391)
  t988 = extract<55:48>(v7391)
  t989 = extract<47:40>(v7391)
  t990 = extract<39:32>(v7391)
  t991 = extract<31:24>(v7391)
  t992 = extract<23:16>(v7391)
  t993 = extract<15:8>(v7391)
  t994 = extract<63:56>(v7120)
  t995 = extract<55:48>(v7120)
  t996 = extract<47:40>(v7120)
  t997 = extract<39:32>(v7120)
  t998 = extract<31:24>(v7120)
  t999 = extract<23:16>(v7120)
  t1000 = extract<15:8>(v7120)
  t1001 = extract<63:56>(v7130)
  t1002 = extract<55:48>(v7130)
  t1003 = extract<47:40>(v7130)
  t1004 = extract<39:32>(v7130)
  t1005 = extract<31:24>(v7130)
  t1006 = extract<23:16>(v7130)
  t1007 = extract<15:8>(v7130)
  t1008 = extract<63:56>(v7380)
  t1009 = extract<55:48>(v7380)
  t1010 = extract<47:40>(v7380)
  t1011 = extract<39:32>(v7380)
  t1012 = extract<31:24>(v7380)
  t1013 = extract<23:16>(v7380)
  t1014 = extract<15:8>(v7380)
  t1015 = extract<63:56>(v8155)
  t1016 = extract<55:48>(v8155)
  t1017 = extract<47:40>(v8155)
  t1018 = extract<39:32>(v8155)
  t1019 = extract<31:24>(v8155)
  t1020 = extract<23:16>(v8155)
  t1021 = extract<15:8>(v8155)
  t1022 = extract<63:56>(v8273)
  t1023 = extract<55:48>(v8273)
  t1024 = extract<47:40>(v8273)
  t1025 = extract<39:32>(v8273)
  t1026 = extract<31:24>(v8273)
  t1027 = extract<23:16>(v8273)
  t1028 = extract<15:8>(v8273)
  t1029 = extract<63:56>(v8336)
  t1030 = extract<55:48>(v8336)
  t1031 = extract<47:40>(v8336)
  t1032 = extract<39:32>(v8336)
  t1033 = extract<31:24>(v8336)
  t1034 = extract<23:16>(v8336)
  t1035 = extract<15:8>(v8336)
  t1036 = extract<63:56>(v8364)
  t1037 = extract<55:48>(v8364)
  t1038 = extract<47:40>(v8364)
  t1039 = extract<39:32>(v8364)
  t1040 = extract<31:24>(v8364)
  t1041 = extract<23:16>(v8364)
  t1042 = extract<15:8>(v8364)
  t1043 = extract<63:56>(v8379)
  t1044 = extract<55:48>(v8379)
  t1045 = extract<47:40>(v8379)
  t1046 = extract<39:32>(v8379)
  t1047 = extract<31:24>(v8379)
  t1048 = extract<23:16>(v8379)
  t1049 = extract<15:8>(v8379)
  t1050 = extract<31:0>(v8407)
  t1051 = (v8411 & 0x7fffff)
  t1052 = extract<31:0>((0x8 + v8407))
  t1053 = (v8422 & 0x7fffff)
  t1054 = extract<63:56>(v8407)
  t1055 = extract<55:48>(v8407)
  t1056 = extract<47:40>(v8407)
  t1057 = extract<39:32>(v8407)
  t1058 = extract<31:24>(v8407)
  t1059 = extract<23:16>(v8407)
  t1060 = extract<15:8>(v8407)
  t1061 = extract<31:0>(v8446)
  t1062 = (v8453 & 0x7fffff)
  t1063 = (v8425 - v8414)
  t1064 = (extract<31:0>(v8446) + zext<?>(v8466))
  t1065 = (0x7fffff & v8472)
  t1066 = (v8481 - v8456)
  t1067 = (extract<31:0>(v8505) + zext<?>(v8514))
  t1068 = extract<63:56>(v8545)
  t1069 = extract<55:48>(v8545)
  t1070 = extract<47:40>(v8545)
  t1071 = extract<39:32>(v8545)
  t1072 = extract<31:24>(v8545)
  t1073 = extract<23:16>(v8545)
  t1074 = extract<15:8>(v8545)
  t1075 = extract<63:56>(v8611)
  t1076 = extract<55:48>(v8611)
  t1077 = extract<47:40>(v8611)
  t1078 = extract<39:32>(v8611)
  t1079 = extract<31:24>(v8611)
  t1080 = extract<23:16>(v8611)
  t1081 = extract<15:8>(v8611)
  t1082 = (v8904 - v8911)
  t1083 = (extract<31:0>(v8928) & extract<31:0>(v8853))
  t1084 = extract<63:56>(v9053)
  t1085 = extract<55:48>(v9053)
  t1086 = extract<47:40>(v9053)
  t1087 = extract<39:32>(v9053)
  t1088 = extract<31:24>(v9053)
  t1089 = extract<23:16>(v9053)
  t1090 = extract<15:8>(v9053)
  t1091 = extract<63:56>(v9133)
  t1092 = extract<55:48>(v9133)
  t1093 = extract<47:40>(v9133)
  t1094 = extract<39:32>(v9133)
  t1095 = extract<31:24>(v9133)
  t1096 = extract<23:16>(v9133)
  t1097 = extract<15:8>(v9133)
  t1098 = (0x1 & ((v9205 == 1) ? 0x1 : 0x0))
  t1099 = zext<?>(v9287)
  t1100 = (extract<31:0>(v9285) & v9288)
  t1101 = extract<63:56>(v9292)
  t1102 = extract<55:48>(v9292)
  t1103 = extract<47:40>(v9292)
  t1104 = extract<39:32>(v9292)
  t1105 = extract<31:24>(v9291)
  t1106 = extract<23:16>(v9291)
  t1107 = extract<15:8>(v9291)
  t1108 = extract<63:56>(v9631)
  t1109 = extract<55:48>(v9631)
  t1110 = extract<47:40>(v9631)
  t1111 = extract<39:32>(v9631)
  t1112 = extract<31:24>(v9631)
  t1113 = extract<23:16>(v9631)
  t1114 = extract<15:8>(v9631)
  t1115 = extract<63:56>(v9729)
  t1116 = extract<55:48>(v9729)
  t1117 = extract<47:40>(v9729)
  t1118 = extract<39:32>(v9729)
  t1119 = extract<31:24>(v9729)
  t1120 = extract<23:16>(v9729)
  t1121 = extract<15:8>(v9729)
  t1122 = (((v9636 == 1) ? 0x1 : 0x0) & 0x1)
  t1123 = zext<?>(v9751)
  t1124 = (extract<31:0>(v9749) & v9752)
  t1125 = extract<63:56>(v9756)
  t1126 = extract<55:48>(v9756)
  t1127 = extract<47:40>(v9756)
  t1128 = extract<39:32>(v9756)
  t1129 = extract<31:24>(v9755)
  t1130 = extract<23:16>(v9755)
  t1131 = extract<15:8>(v9755)
  t1132 = (v10200 - v10207)
  t1133 = extract<63:56>(v10286)
  t1134 = extract<55:48>(v10286)
  t1135 = extract<47:40>(v10286)
  t1136 = extract<39:32>(v10286)
  t1137 = extract<31:24>(v10286)
  t1138 = extract<23:16>(v10286)
  t1139 = extract<15:8>(v10286)
  t1140 = extract<63:56>(v10378)
  t1141 = extract<55:48>(v10378)
  t1142 = extract<47:40>(v10378)
  t1143 = extract<39:32>(v10378)
  t1144 = extract<31:24>(v10378)
  t1145 = extract<23:16>(v10378)
  t1146 = extract<15:8>(v10378)
  t1147 = (((v10474 == 0) ? 0x1 : 0x0) & 0x74)
  t1148 = zext<?>(v10498)
  t1149 = extract<63:56>(v10515)
  t1150 = extract<55:48>(v10515)
  t1151 = extract<47:40>(v10515)
  t1152 = extract<39:32>(v10515)
  t1153 = extract<31:24>(v10515)
  t1154 = extract<23:16>(v10515)
  t1155 = extract<15:8>(v10515)
  t1156 = extract<63:56>(v10636)
  t1157 = extract<55:48>(v10636)
  t1158 = extract<47:40>(v10636)
  t1159 = extract<39:32>(v10636)
  t1160 = extract<31:24>(v10636)
  t1161 = extract<23:16>(v10636)
  t1162 = extract<15:8>(v10636)
  t1163 = extract<63:56>(v10697)
  t1164 = extract<55:48>(v10697)
  t1165 = extract<47:40>(v10697)
  t1166 = extract<39:32>(v10697)
  t1167 = extract<31:24>(v10697)
  t1168 = extract<23:16>(v10697)
  t1169 = extract<15:8>(v10697)
  t1170 = extract<63:56>(v10744)
  t1171 = extract<55:48>(v10744)
  t1172 = extract<47:40>(v10744)
  t1173 = extract<39:32>(v10744)
  t1174 = extract<31:24>(v10744)
  t1175 = extract<23:16>(v10744)
  t1176 = extract<15:8>(v10744)
  t1177 = extract<31:0>(bvurem(concat(v7314, v7313), zext<?>(v7279)))
  t1178 = (v10776 & 0x1fff)
  t1179 = (v10779 << 0x6)
  t1180 = (extract<31:0>(bvurem(concat(v7314, v7313), zext<?>(v7279))) << 0x6)
  t1181 = (v10795 & 0x3f80000)
  t1182 = (v10803 | v10787)
  t1183 = extract<31:0>((v10812 + v10767))
  t1184 = (extract<31:0>(v10767) & v10811)
  t1185 = (v10819 - v10822)
  t1186 = (v10819 & 0x3ffffff)
  t1187 = extract<31:24>(v10843)
  t1188 = extract<23:16>(v10843)
  t1189 = extract<15:8>(v10843)
  t1190 = (v10832 & 0x3ffffff)
  t1191 = (extract<31:0>(v10763) & 0x3ffffff)
  t1192 = extract<63:56>(v10887)
  t1193 = extract<55:48>(v10887)
  t1194 = extract<47:40>(v10887)
  t1195 = extract<39:32>(v10887)
  t1196 = extract<31:24>(v10887)
  t1197 = extract<23:16>(v10887)
  t1198 = extract<15:8>(v10887)
  t1199 = extract<63:56>(v10933)
  t1200 = extract<55:48>(v10933)
  t1201 = extract<47:40>(v10933)
  t1202 = extract<39:32>(v10933)
  t1203 = extract<31:24>(v10933)
  t1204 = extract<23:16>(v10933)
  t1205 = extract<15:8>(v10933)
  t1206 = extract<31:0>(v10923)
  t1207 = (v10962 & 0x3e690e)
  t1208 = (v10965 + v10965)
  t1209 = extract<31:0>((v10923 + v10960))
  t1210 = (v10982 & 0x3ffffff)
  t1211 = -(v10973)
  t1212 = (v10993 + extract<31:0>(v10923))
  t1213 = (v11002 + 0x3e690e)
  t1214 = (v11011 & 0x3ffffff)
  t1215 = (extract<31:0>(v11037) & 0x3ad0aac)
  t1216 = (v10985 - 0x3e690e)
  t1217 = extract<31:0>(v11067)
  t1218 = (v11020 - v10985)
  t1219 = extract<31:0>(v11091)
  t1220 = (extract<31:0>(v11030) + extract<31:0>(v11067))
  t1221 = (0x3d68556 + v11100)
  t1222 = (v11111 & 0x3ffffff)
  t1223 = extract<31:24>(v11122)
  t1224 = extract<23:16>(v11122)
  t1225 = extract<15:8>(v11122)
  t1226 = (v11111 - v11044)
  t1227 = (v11137 - extract<31:0>(v11091))
  t1228 = (0x3ffffff & v11146)
  t1229 = (v10866 * 0x6bd)
  t1230 = (v10858 * 0x341f75b)
  t1231 = (v11177 + v11182)
  t1232 = (extract<31:0>(v11196) + v11187)
  t1233 = (extract<31:0>(v11212) + v11203)
  t1234 = (v10887 - v11235)
  t1235 = (extract<31:0>(v11251) << 0x6)
  t1236 = (v11266 >> 0x14)
  t1237 = (v11269 & 0x3f)
  t1238 = (v11277 | v11258)
  t1239 = (v10811 - v10787)
  t1240 = (v11285 + zext<?>(v11304))
  t1241 = extract<31:0>(v11295)
  t1242 = (v11319 & v11310)
  t1243 = (v10843 - v10858)
  t1244 = (v10843 - v10811)
  t1245 = (extract<31:0>(v11356) + v11310)
  t1246 = (v11364 - extract<31:0>(v11340))
  t1247 = (v11373 * 0x455465)
  t1248 = (v11382 + v11219)
  t1249 = (v10953 - v11235)
  t1250 = ((extract<31:0>(v11245) + v11387) + zext<?>(v11398))
  t1251 = (v11100 & 0x3ffffff)
  t1252 = (extract<31:0>(v11427) & extract<31:0>(v11067))
  t1253 = (v11122 - 0x3d68556)
  t1254 = (extract<31:0>(v11456) | v11429)
  t1255 = extract<31:0>((v11466 + (v11405 * 0x2)))
  t1256 = (v11473 & 0x8dd)
  t1257 = (v11155 - v11122)
  t1258 = (v11044 | v11501)
  t1259 = -(v11504)
  t1260 = (v11512 & 0x3ffffff)
  t1261 = (extract<31:0>(v11535) & v11501)
  t1262 = (v11537 | extract<31:0>(v11499))
  t1263 = (v11545 + v11476)
  t1264 = (v11458 + v11404)
  t1265 = (v11562 - v11553)
  t1266 = (v11571 + 0x46e)
  t1267 = extract<63:56>(v11634)
  t1268 = extract<55:48>(v11634)
  t1269 = extract<47:40>(v11634)
  t1270 = extract<39:32>(v11634)
  t1271 = extract<31:24>(v11634)
  t1272 = extract<23:16>(v11634)
  t1273 = extract<15:8>(v11634)
  t1274 = extract<63:56>(v11647)
  t1275 = extract<55:48>(v11647)
  t1276 = extract<47:40>(v11647)
  t1277 = extract<39:32>(v11647)
  t1278 = extract<31:24>(v11647)
  t1279 = extract<23:16>(v11647)
  t1280 = extract<15:8>(v11647)
  t1281 = extract<63:56>(v11660)
  t1282 = extract<55:48>(v11660)
  t1283 = extract<47:40>(v11660)
  t1284 = extract<39:32>(v11660)
  t1285 = extract<31:24>(v11660)
  t1286 = extract<23:16>(v11660)
  t1287 = extract<15:8>(v11660)
  t1288 = extract<63:56>(v11673)
  t1289 = extract<55:48>(v11673)
  t1290 = extract<47:40>(v11673)
  t1291 = extract<39:32>(v11673)
  t1292 = extract<31:24>(v11673)
  t1293 = extract<23:16>(v11673)
  t1294 = extract<15:8>(v11673)
  t1295 = extract<63:56>(v11686)
  t1296 = extract<55:48>(v11686)
  t1297 = extract<47:40>(v11686)
  t1298 = extract<39:32>(v11686)
  t1299 = extract<31:24>(v11686)
  t1300 = extract<23:16>(v11686)
  t1301 = extract<15:8>(v11686)
  t1302 = (((v11630 == 0) ? 0x1 : 0x0) & 0x74)
  t1303 = zext<?>(v11715)
  t1304 = extract<63:56>(v11742)
  t1305 = extract<55:48>(v11742)
  t1306 = extract<47:40>(v11742)
  t1307 = extract<39:32>(v11742)
  t1308 = extract<31:24>(v11742)
  t1309 = extract<23:16>(v11742)
  t1310 = extract<15:8>(v11742)
  t1311 = extract<7:0>(v12088)
  t1312 = (0x2 * extract<7:0>(v12088))
  t1313 = (0x3 * extract<7:0>(v12088))
  t1314 = (0x4 * extract<7:0>(v12088))
  t1315 = (0x5 * extract<7:0>(v12088))
  t1316 = (0x6 * extract<7:0>(v12088))
  t1317 = (0x7 * extract<7:0>(v12088))
  t1318 = (0x8 * extract<7:0>(v12088))
  t1319 = (0x9 * extract<7:0>(v12088))
  t1320 = (0xa * extract<7:0>(v12088))
  t1321 = (0xb * extract<7:0>(v12088))
  t1322 = (0xc * extract<7:0>(v12088))
  t1323 = (0xd * extract<7:0>(v12088))
  t1324 = (0xe * extract<7:0>(v12088))
  t1325 = (0xf * extract<7:0>(v12088))
  t1326 = (0x10 * extract<7:0>(v12088))
  t1327 = (0x11 * extract<7:0>(v12088))
  t1328 = (0x12 * extract<7:0>(v12088))
  t1329 = (0x13 * extract<7:0>(v12088))
  t1330 = (0x14 * extract<7:0>(v12088))
  t1331 = (0x15 * extract<7:0>(v12088))
  t1332 = (0x16 * extract<7:0>(v12088))
  t1333 = (0x17 * extract<7:0>(v12088))
  t1334 = (0x18 * extract<7:0>(v12088))
  t1335 = (0x19 * extract<7:0>(v12088))
  t1336 = (0x1a * extract<7:0>(v12088))
  t1337 = (0x1b * extract<7:0>(v12088))
  t1338 = (0x1c * extract<7:0>(v12088))
  t1339 = (0x1d * extract<7:0>(v12088))
  t1340 = (0x1e * extract<7:0>(v12088))
  t1341 = (0x1f * extract<7:0>(v12088))
  t1342 = (0x20 * extract<7:0>(v12088))
  t1343 = (0x21 * extract<7:0>(v12088))
  t1344 = (0x22 * extract<7:0>(v12088))
  t1345 = (0x23 * extract<7:0>(v12088))
  t1346 = (0x24 * extract<7:0>(v12088))
  t1347 = (0x25 * extract<7:0>(v12088))
  t1348 = (0x26 * extract<7:0>(v12088))
  t1349 = (0x27 * extract<7:0>(v12088))
  t1350 = (0x28 * extract<7:0>(v12088))
  t1351 = (0x29 * extract<7:0>(v12088))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1808ebe0c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1816d8eb6: mov rbp, rsp
    rbp = v2770;

    // 0x1816d8ec0: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x1816d8ec8: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1816d8ee7: mov rsi, rcx
    rsi = v2807;

    // 0x1816d8f07: seta r9b
    r9 = t1;

    // 0x1816d8f30: setb bl
    rbx = t2;

    // 0x1816d8f36: or bl, r9b
    rbx = t2;

    // 0x1816d8f3c: imul rdi, rsi
    rdi = v2827;

    // 0x1816d8f82: mov rbx, r8
    rbx = v2967;

    // 0x1816d8f92: mov rdi, rcx
    rdi = v2807;

    // 0x1816d8fa5: imul r8, rsi
    r8 = v2998;

    // 0x1816d8fc0: mov rdi, rcx
    rdi = v2807;

    // 0x1816d8fd3: imul r8, rsi
    r8 = v3058;

    // 0x1816d8fee: mov rdi, rcx
    rdi = v2807;

    // 0x1816d9001: imul r8, rsi
    r8 = v3118;

    // 0x1816d901c: mov rdi, rcx
    rdi = v2807;

    // 0x1816d902f: imul r8, rsi
    r8 = v3178;

    // 0x1816d904a: mov rdi, rcx
    rdi = v2807;

    // 0x1816d905d: imul r8, rsi
    r8 = v3238;

    // 0x1816d9078: mov rdi, rcx
    rdi = v2807;

    // 0x1816d908b: imul r8, rsi
    r8 = v3298;

    // 0x1816d90a6: mov rdi, rcx
    rdi = v2807;

    // 0x1816d90b9: imul r8, rsi
    r8 = v3358;

    // 0x1816d90e7: imul rdi, rsi
    rdi = v3416;

    // 0x1816d90eb: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1816d90fd: mov r9, rcx
    r9 = v3428;

    // 0x1816d9100: mov r10, rcx
    r10 = v3428;

    // 0x1816d9103: xor r9, r8
    r9 = v3430;

    // 0x1816d910a: mov rcx, r9
    rcx = v3443;

    // 0x1816d9111: mov rsi, r9
    rsi = v3443;

    // 0x1816d9136: mov rdi, r10
    rdi = v3434;

    // 0x1816d9139: mov r11, r10
    r11 = v3434;

    // 0x1816d913c: xor rdi, rdx
    rdi = v3510;

    // 0x1816d9143: mov rcx, rdi
    rcx = v3523;

    // 0x1816d914a: mov r8, rdi
    r8 = v3523;

    // 0x1816d9168: xor r10, r9
    r10 = v3570;

    // 0x1816d916f: mov rcx, r10
    rcx = v3579;

    // 0x1816d9176: mov rdi, r10
    rdi = v3579;

    // 0x1816d91a1: mov r9, r11
    r9 = v3514;

    // 0x1816d91ab: xor r9, r8
    r9 = v3636;

    // 0x1816d91b2: mov rcx, r9
    rcx = v3658;

    // 0x1816d91b9: mov r10, r9
    r10 = v3658;

    // 0x1816d91d7: xor rbx, qword ptr [r12 + 0xa0]
    rbx = t3;

    // 0x1816d9209: mov r9, r11
    r9 = v3514;

    // 0x1816d920c: xor r9, r8
    r9 = v3757;

    // 0x1816d9213: mov rcx, r9
    rcx = v3768;

    // 0x1816d921a: mov r10, r9
    r10 = v3768;

    // 0x1816d9249: mov rbx, rax
    rbx = v3836;

    // 0x1816d926f: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1816d9281: mov r9, rcx
    r9 = v3875;

    // 0x1816d9284: mov rsi, rcx
    rsi = v3875;

    // 0x1816d9287: xor r9, rdi
    r9 = t4;

    // 0x1816d928a: imul r9, rdi
    r9 = t5;

    // 0x1816d928e: mov rcx, r9
    rcx = v3890;

    // 0x1816d9291: shr rcx, 0x3c
    rcx = t6;

    // 0x1816d9295: mov r8, r9
    r8 = v3890;

    // 0x1816d9298: shr r8, 0x20
    r8 = t7;

    // 0x1816d929c: shr r8, cl
    r8 = t8;

    // 0x1816d92a9: mov r11, rsi
    r11 = v3881;

    // 0x1816d92ac: mov r15, rsi
    r15 = v3881;

    // 0x1816d92af: xor r11, r10
    r11 = t9;

    // 0x1816d92b2: imul r11, r10
    r11 = t10;

    // 0x1816d92b6: mov rcx, r11
    rcx = v3932;

    // 0x1816d92b9: shr rcx, 0x3c
    rcx = t11;

    // 0x1816d92bd: mov rsi, r11
    rsi = v3932;

    // 0x1816d92c0: shr rsi, 0x20
    rsi = t12;

    // 0x1816d92c4: shr rsi, cl
    rsi = t13;

    // 0x1816d92c7: xor r8, r9
    r8 = t14;

    // 0x1816d92ca: imul r8, rdi
    r8 = t15;

    // 0x1816d92ce: xor rsi, r11
    rsi = t16;

    // 0x1816d92d1: imul rsi, r10
    rsi = t17;

    // 0x1816d92d5: xor r8, rsi
    r8 = t18;

    // 0x1816d92e2: xor rdi, r8
    rdi = t19;

    // 0x1816d92ef: mov r9, r15
    r9 = v3923;

    // 0x1816d92f2: xor r9, r8
    r9 = t20;

    // 0x1816d92f5: imul r9, r8
    r9 = t21;

    // 0x1816d92f9: mov rcx, r9
    rcx = v4010;

    // 0x1816d92fc: shr rcx, 0x3c
    rcx = t22;

    // 0x1816d9300: mov r10, r9
    r10 = v4010;

    // 0x1816d9303: shr r10, 0x20
    r10 = t23;

    // 0x1816d9307: shr r10, cl
    r10 = t24;

    // 0x1816d930a: xor r10, r9
    r10 = t25;

    // 0x1816d930d: imul r10, r8
    r10 = t26;

    // 0x1816d9311: xor r10, rsi
    r10 = t27;

    // 0x1816d931e: xor rax, r10
    rax = t28;

    // 0x1816d9321: mov r9, rax
    r9 = v4059;

    // 0x1816d933c: mov r10, rbx
    r10 = v3840;

    // 0x1816d9350: sub r8, rbx
    r8 = v4133;

    // 0x1816d9353: imul r8, rcx
    r8 = v4135;

    // 0x1816d9357: mov r11, r8
    r11 = v4143;

    // 0x1816d935a: or r9, rdi
    r9 = t29;

    // 0x1816d9364: sete bl
    rbx = t30;

    // 0x1816d9378: mov r8, r15
    r8 = v3923;

    // 0x1816d937b: xor r8, rdi
    r8 = t31;

    // 0x1816d937e: imul r8, rdi
    r8 = t32;

    // 0x1816d9382: mov rcx, r8
    rcx = v4191;

    // 0x1816d9385: shr rcx, 0x3c
    rcx = t33;

    // 0x1816d9389: mov r9, r8
    r9 = v4191;

    // 0x1816d938c: shr r9, 0x20
    r9 = t34;

    // 0x1816d9390: shr r9, cl
    r9 = t35;

    // 0x1816d9393: xor r9, r8
    r9 = t36;

    // 0x1816d9396: imul r9, rdi
    r9 = t37;

    // 0x1816d939a: and dl, bl
    rdx = t38;

    // 0x1816d939c: xor r9, rsi
    r9 = t39;

    // 0x1816d93a9: xor rax, r9
    rax = t40;

    // 0x1816d93b8: sete dil
    rdi = t41;

    // 0x1816d93bc: movzx ecx, dl
    rcx = t42;

    // 0x1816d93bf: and edi, ecx
    rdi = t43;

    // 0x1816d93c1: mov rax, rdi
    rax = v4274;

    // 0x1816d93d5: mov rdi, r15
    rdi = v3923;

    // 0x1816d93d8: xor rdi, rdx
    rdi = t44;

    // 0x1816d93db: imul rdi, rdx
    rdi = t45;

    // 0x1816d93df: mov rcx, rdi
    rcx = v4305;

    // 0x1816d93e2: shr rcx, 0x3c
    rcx = t46;

    // 0x1816d93e6: mov r8, rdi
    r8 = v4305;

    // 0x1816d93e9: shr r8, 0x20
    r8 = t47;

    // 0x1816d93ed: shr r8, cl
    r8 = t48;

    // 0x1816d93f0: xor r8, rdi
    r8 = t49;

    // 0x1816d93f3: imul r8, rdx
    r8 = t50;

    // 0x1816d93f7: xor r8, rsi
    r8 = t51;

    // 0x1816d940e: add rcx, r8
    rcx = t52;

    // 0x1816d9411: add rcx, r10
    rcx = t53;

    // 0x1816d9414: imul rcx, rax
    rcx = t54;

    // 0x1816d9418: add r11, rcx
    r11 = t55;

    // 0x1816d941f: sub r10, rcx
    r10 = t56;

    // 0x1816d9422: mov r15, r12
    r15 = v2673;

    // 0x1816d9425: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1816d9434: mov r9, rax
    r9 = v4422;

    // 0x1816d9437: mov rbx, rax
    rbx = v4422;

    // 0x1816d943a: xor r9, r8
    r9 = t57;

    // 0x1816d943d: imul r9, r8
    r9 = t58;

    // 0x1816d9441: mov rcx, r9
    rcx = v4437;

    // 0x1816d9444: shr rcx, 0x3c
    rcx = t59;

    // 0x1816d9448: mov rdi, r9
    rdi = v4437;

    // 0x1816d944b: shr rdi, 0x20
    rdi = t60;

    // 0x1816d944f: shr rdi, cl
    rdi = t61;

    // 0x1816d945c: mov r11, rax
    r11 = v4422;

    // 0x1816d945f: xor r11, rdx
    r11 = t62;

    // 0x1816d9462: imul r11, rdx
    r11 = t63;

    // 0x1816d9466: mov rcx, r11
    rcx = v4477;

    // 0x1816d9469: shr rcx, 0x3c
    rcx = t64;

    // 0x1816d946d: mov rsi, r11
    rsi = v4477;

    // 0x1816d9470: shr rsi, 0x20
    rsi = t65;

    // 0x1816d9474: shr rsi, cl
    rsi = t66;

    // 0x1816d9477: xor rdi, r9
    rdi = t67;

    // 0x1816d947a: imul rdi, r8
    rdi = t68;

    // 0x1816d947e: xor rsi, r11
    rsi = t69;

    // 0x1816d9481: imul rsi, rdx
    rsi = t70;

    // 0x1816d9485: xor rdi, rsi
    rdi = t71;

    // 0x1816d9492: xor rax, rdi
    rax = t72;

    // 0x1816d94a6: mov r8, rbx
    r8 = v4428;

    // 0x1816d94a9: xor r8, rdi
    r8 = t73;

    // 0x1816d94ac: imul r8, rdi
    r8 = t74;

    // 0x1816d94b0: mov rcx, r8
    rcx = v4566;

    // 0x1816d94b3: shr rcx, 0x3c
    rcx = t75;

    // 0x1816d94b7: mov r9, r8
    r9 = v4566;

    // 0x1816d94ba: shr r9, 0x20
    r9 = t76;

    // 0x1816d94be: shr r9, cl
    r9 = t77;

    // 0x1816d94c1: xor r9, r8
    r9 = t78;

    // 0x1816d94c4: imul r9, rdi
    r9 = t79;

    // 0x1816d94c8: xor r9, rsi
    r9 = t80;

    // 0x1816d94d5: xor rcx, r9
    rcx = t81;

    // 0x1816d94d8: mov rdx, rcx
    rdx = v4615;

    // 0x1816d94ec: mov r8, rbx
    r8 = v4428;

    // 0x1816d94ef: mov r11, rbx
    r11 = v4428;

    // 0x1816d94f9: xor r8, rdi
    r8 = t82;

    // 0x1816d94fc: imul r8, rdi
    r8 = t83;

    // 0x1816d9500: mov rcx, r8
    rcx = v4659;

    // 0x1816d9503: shr rcx, 0x3c
    rcx = t84;

    // 0x1816d9507: mov r9, r8
    r9 = v4659;

    // 0x1816d950a: shr r9, 0x20
    r9 = t85;

    // 0x1816d950e: shr r9, cl
    r9 = t86;

    // 0x1816d9511: xor r9, r8
    r9 = t87;

    // 0x1816d9514: imul r9, rdi
    r9 = t88;

    // 0x1816d9518: xor r9, rsi
    r9 = t89;

    // 0x1816d9525: xor rcx, r9
    rcx = t90;

    // 0x1816d9528: mov rdi, rcx
    rdi = v4708;

    // 0x1816d9549: add r12, r10
    r12 = t91;

    // 0x1816d955a: mov rcx, rdx
    rcx = v4622;

    // 0x1816d955d: or rcx, rax
    rcx = t92;

    // 0x1816d9563: or rcx, rdi
    rcx = t93;

    // 0x1816d9566: sete r8b
    r8 = t94;

    // 0x1816d9574: xor r11, rax
    r11 = t95;

    // 0x1816d9577: imul r11, rax
    r11 = t96;

    // 0x1816d957b: mov rcx, r11
    rcx = v4809;

    // 0x1816d957e: shr rcx, 0x3c
    rcx = t97;

    // 0x1816d9582: mov rbx, r11
    rbx = v4809;

    // 0x1816d9585: shr rbx, 0x20
    rbx = t98;

    // 0x1816d9589: shr rbx, cl
    rbx = t99;

    // 0x1816d9593: mov rdx, qword ptr [r15]
    rdx = v2710;

    // 0x1816d959d: mov rcx, qword ptr [r15 + 0x50]
    rcx = v2234;

    // 0x1816d95a8: mov rcx, qword ptr [r15 + 0x78]
    rcx = v2048;

    // 0x1816d95b3: mov r14, qword ptr [r15 + 0x80]
    r14 = v2049;

    // 0x1816d95ba: mov rcx, qword ptr [r15 + 0xb8]
    rcx = v2054;

    // 0x1816d95c8: mov rcx, qword ptr [r15 + 0xf0]
    rcx = v2247;

    // 0x1816d95da: mov rcx, qword ptr [r15 + 0x138]
    rcx = v2053;

    // 0x1816d95e5: mov rcx, qword ptr [r15 + 0x178]
    rcx = v2057;

    // 0x1816d95fd: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2907;

    // 0x1816d9601: mov r15, qword ptr [rbp - 0x38]
    r15 = v2937;

    // 0x1816d9610: xor rbx, r11
    rbx = t100;

    // 0x1816d9613: imul rbx, rax
    rbx = t101;

    // 0x1816d9617: xor rbx, rsi
    rbx = t102;

    // 0x1816d9621: lea rax, [r10 + rbx]
    rax = t103;

    // 0x1816d9625: sub rax, r12
    rax = v5008;

    // 0x1816d9632: add rbx, rax
    rbx = t104;

    // 0x1816d9639: mov rax, qword ptr [rbp - 0x18]
    rax = v3840;

    // 0x1816d963d: add rax, rdx
    rax = v4849;

    // 0x1816d9647: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4393;

    // 0x1816d964b: lea r15, [rcx + rax]
    r15 = t105;

    // 0x1816d9653: add r15, rax
    r15 = v5055;

    // 0x1816d9656: sub r10, rax
    r10 = v4412;

    // 0x1816d9663: mov r8, r9
    r8 = v4916;

    // 0x1816d966d: mov rcx, r8
    rcx = v5086;

    // 0x1816d9674: mov rax, r8
    rax = v5086;

    // 0x1816d9688: add r13, r10
    r13 = t106;

    // 0x1816d969c: mov rsi, r9
    rsi = v4916;

    // 0x1816d96a6: mov rcx, rsi
    rcx = v5147;

    // 0x1816d96ad: mov r8, rsi
    r8 = v5147;

    // 0x1816d96d8: mov r8, r9
    r8 = v4916;

    // 0x1816d96e2: mov rcx, r8
    rcx = v5214;

    // 0x1816d96e9: mov r10, r8
    r10 = v5214;

    // 0x1816d970a: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2794;

    // 0x1816d9724: add r15, r13
    r15 = v5059;

    // 0x1816d9738: mov r8, r9
    r8 = v4916;

    // 0x1816d9749: mov rcx, r8
    rcx = v5337;

    // 0x1816d9750: mov r10, r8
    r10 = v5337;

    // 0x1816d977e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3018;

    // 0x1816d9782: mov r10, qword ptr [rcx + rdx]
    r10 = v4948;

    // 0x1816d9790: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3078;

    // 0x1816d9794: mov rcx, qword ptr [rcx + rdx]
    rcx = v4948;

    // 0x1816d97a9: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3138;

    // 0x1816d97ad: mov rdx, qword ptr [rcx + rdx]
    rdx = v4948;

    // 0x1816d97bb: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3198;

    // 0x1816d97bf: mov rcx, qword ptr [rcx + rdi]
    rcx = v4948;

    // 0x1816d97d1: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3258;

    // 0x1816d97d5: mov rcx, qword ptr [rcx + rdi]
    rcx = v4948;

    // 0x1816d97e7: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3318;

    // 0x1816d97eb: mov rcx, qword ptr [rcx + rdi]
    rcx = v4948;

    // 0x1816d97fd: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3378;

    // 0x1816d9804: mov rcx, qword ptr [rcx + rdi]
    rcx = v4948;

    // 0x1816d981b: mov r8, rdi
    r8 = v5504;

    // 0x1816d9828: mov rsi, r9
    rsi = v4916;

    // 0x1816d9832: mov rcx, rsi
    rcx = v5524;

    // 0x1816d9839: mov r11, rsi
    r11 = v5524;

    // 0x1816d984d: sub r11, qword ptr [rbp - 0x18]
    r11 = v5564;

    // 0x1816d9851: mov rcx, r11
    rcx = v5571;

    // 0x1816d9854: sub rcx, qword ptr [rbp - 0x10]
    rcx = t107;

    // 0x1816d9858: sub rcx, r12
    rcx = v5581;

    // 0x1816d985b: sub rcx, rbx
    rcx = v5589;

    // 0x1816d985e: sub rcx, r13
    rcx = v5597;

    // 0x1816d986b: add rcx, rax
    rcx = t108;

    // 0x1816d986e: mov r9, r8
    r9 = v5511;

    // 0x1816d9879: add rcx, r15
    rcx = v5298;

    // 0x1816d988a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3480;

    // 0x1816d988e: mov r15, qword ptr [rax + rsi]
    r15 = v4948;

    // 0x1816d9892: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4428;

    // 0x1816d9899: sub rdx, rdi
    rdx = t109;

    // 0x1816d989c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4961;

    // 0x1816d98a0: mov rax, rsi
    rax = v5675;

    // 0x1816d98a3: mov r12, qword ptr [rbp - 0xc0]
    r12 = v4758;

    // 0x1816d98aa: or rax, r12
    rax = v5679;

    // 0x1816d98bf: sub rbx, rdi
    rbx = t110;

    // 0x1816d98c2: sub rbx, rdx
    rbx = v5716;

    // 0x1816d98c5: mov r8, qword ptr [rbp - 0x20]
    r8 = v5281;

    // 0x1816d98cd: add rbx, rdx
    rbx = v5699;

    // 0x1816d98d0: add rdi, rbx
    rdi = v5665;

    // 0x1816d98da: add rbx, rdi
    rbx = v5746;

    // 0x1816d98dd: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4918;

    // 0x1816d98e1: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4875;

    // 0x1816d98e8: sub r9, rcx
    r9 = t111;

    // 0x1816d98f5: mov rdx, r12
    rdx = v5679;

    // 0x1816d9900: or rdx, rsi
    rdx = v5675;

    // 0x1816d9903: or rdx, qword ptr [rbp - 0x98]
    rdx = v4274;

    // 0x1816d990a: imul rdx, r9
    rdx = t112;

    // 0x1816d990e: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4890;

    // 0x1816d9915: mov rdi, r12
    rdi = v5833;

    // 0x1816d9918: sub rdi, rcx
    rdi = t113;

    // 0x1816d991b: sub rdi, rdx
    rdi = t114;

    // 0x1816d991e: sub r9, rdx
    r9 = t115;

    // 0x1816d9921: add rdx, rcx
    rdx = t116;

    // 0x1816d9928: add rdx, rdi
    rdx = v5861;

    // 0x1816d992b: sub r9, rdi
    r9 = v5853;

    // 0x1816d992e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5511;

    // 0x1816d9936: add r9, rdx
    r9 = v5873;

    // 0x1816d9939: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4114;

    // 0x1816d994f: mov r15, qword ptr [rbp - 0x138]
    r15 = v3707;

    // 0x1816d9956: sub r14, r15
    r14 = t117;

    // 0x1816d9959: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4247;

    // 0x1816d9960: or rdx, qword ptr [rbp - 0x108]
    rdx = t118;

    // 0x1816d9967: setne dl
    rdx = t119;

    // 0x1816d996a: or dl, r13b
    rdx = t119;

    // 0x1816d996d: and dl, al
    rdx = t120;

    // 0x1816d996f: movzx eax, dl
    rax = t121;

    // 0x1816d9972: or rax, qword ptr [rbp - 0x10]
    rax = v5980;

    // 0x1816d9976: imul rax, r14
    rax = t122;

    // 0x1816d997a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4903;

    // 0x1816d997e: sub rdx, r15
    rdx = t123;

    // 0x1816d9981: sub rdx, rax
    rdx = t124;

    // 0x1816d9984: sub r14, rax
    r14 = t125;

    // 0x1816d9987: add rax, r15
    rax = t126;

    // 0x1816d998a: mov rdi, r8
    rdi = v5732;

    // 0x1816d9991: add rax, rdx
    rax = v6019;

    // 0x1816d9994: sub r14, rdx
    r14 = v6011;

    // 0x1816d9997: mov rcx, rsi
    rcx = v5889;

    // 0x1816d999e: add r14, rax
    r14 = v6033;

    // 0x1816d99a1: mov r13, qword ptr [rbp - 0xe0]
    r13 = v4708;

    // 0x1816d99a8: or r13, qword ptr [rbp - 0xe8]
    r13 = t127;

    // 0x1816d99af: mov r8, qword ptr [rbp - 0x40]
    r8 = v5485;

    // 0x1816d99b3: sub r12, r8
    r12 = t128;

    // 0x1816d99b6: or rcx, rdi
    rcx = v6027;

    // 0x1816d99c1: mov al, byte ptr [rbp - 1]
    rax = t129;

    // 0x1816d99c4: or al, dil
    rax = t130;

    // 0x1816d99c7: or r13, qword ptr [rbp - 0xf0]
    r13 = t131;

    // 0x1816d99ce: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4420;

    // 0x1816d99d5: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5640;

    // 0x1816d99ec: setne dl
    rdx = t132;

    // 0x1816d99ef: or dl, dil
    rdx = t133;

    // 0x1816d99f2: and dl, al
    rdx = t134;

    // 0x1816d99f4: movzx edx, dl
    rdx = t135;

    // 0x1816d99f7: or rdx, rcx
    rdx = v6184;

    // 0x1816d99fa: imul r12, rdx
    r12 = t136;

    // 0x1816d99fe: add r12, r8
    r12 = t137;

    // 0x1816d9a16: mov r12, qword ptr [rbp - 0x80]
    r12 = v4903;

    // 0x1816d9a1a: sub r15, r12
    r15 = t138;

    // 0x1816d9a1d: mov r9, qword ptr [rbp - 0x98]
    r9 = v4274;

    // 0x1816d9a24: imul rdi, r9
    rdi = t139;

    // 0x1816d9a39: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4083;

    // 0x1816d9a40: imul rcx, rsi
    rcx = v6244;

    // 0x1816d9a55: imul rbx, r9
    rbx = t140;

    // 0x1816d9a59: or r9, rsi
    r9 = t141;

    // 0x1816d9a5c: imul r15, r9
    r15 = t142;

    // 0x1816d9a60: mov rax, r12
    rax = v6226;

    // 0x1816d9a63: sub r10, r12
    r10 = t143;

    // 0x1816d9a66: sub r10, r15
    r10 = t144;

    // 0x1816d9a69: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5681;

    // 0x1816d9a71: add r10, r15
    r10 = v6290;

    // 0x1816d9a74: add rax, r10
    rax = t145;

    // 0x1816d9a77: neg r10
    r10 = t146;

    // 0x1816d9a7a: mov r8, qword ptr [rbp - 0x48]
    r8 = v6082;

    // 0x1816d9a82: add r10, rax
    r10 = v6326;

    // 0x1816d9a8c: mov rax, qword ptr [rbp - 0xf8]
    rax = v4916;

    // 0x1816d9a93: mov r10, qword ptr [rbp - 0x60]
    r10 = v5451;

    // 0x1816d9a9a: imul rax, rdx
    rax = t147;

    // 0x1816d9a9e: add rax, r10
    rax = t148;

    // 0x1816d9aa8: mov r10, qword ptr [rbp - 0x140]
    r10 = v3923;

    // 0x1816d9aaf: mov rax, qword ptr [rbp - 0x70]
    rax = v5434;

    // 0x1816d9ab3: sub r10, rax
    r10 = t149;

    // 0x1816d9ab6: imul r10, rdx
    r10 = t150;

    // 0x1816d9aba: add r10, rax
    r10 = t151;

    // 0x1816d9ac4: mov rax, qword ptr [rbp - 0x78]
    rax = v4918;

    // 0x1816d9ac8: mov r10, qword ptr [rbp - 0x68]
    r10 = v5468;

    // 0x1816d9acc: sub rax, r10
    rax = t152;

    // 0x1816d9acf: imul rax, rdx
    rax = t153;

    // 0x1816d9ad3: add rax, r10
    rax = t154;

    // 0x1816d9aeb: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3514;

    // 0x1816d9af6: mov rax, qword ptr [rbp - 0x110]
    rax = v4931;

    // 0x1816d9afd: mov r14, qword ptr [rbp - 0x58]
    r14 = v5703;

    // 0x1816d9b01: sub r14, rax
    r14 = t155;

    // 0x1816d9b04: imul r14, r9
    r14 = t156;

    // 0x1816d9b16: mov r15, r9
    r15 = v6498;

    // 0x1816d9b1d: add r15, r10
    r15 = v6478;

    // 0x1816d9b36: add rdx, r9
    rdx = v6518;

    // 0x1816d9b39: mov r10, rcx
    r10 = v6312;

    // 0x1816d9b40: add r15, rdx
    r15 = v6542;

    // 0x1816d9b43: sub r9, rdx
    r9 = v6518;

    // 0x1816d9b46: add r12, r9
    r12 = v6554;

    // 0x1816d9b4e: add r15, r12
    r15 = v6570;

    // 0x1816d9b51: sub r9, r12
    r9 = v6554;

    // 0x1816d9b54: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5511;

    // 0x1816d9b5c: add r9, r15
    r9 = v6574;

    // 0x1816d9b66: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5411;

    // 0x1816d9b6d: sub rdx, rax
    rdx = t157;

    // 0x1816d9b70: sub rdx, r14
    rdx = t158;

    // 0x1816d9b77: add rdx, r14
    rdx = v6494;

    // 0x1816d9b7a: add rax, rdx
    rax = t159;

    // 0x1816d9b7d: neg rdx
    rdx = t160;

    // 0x1816d9b84: add rdx, rax
    rdx = v6645;

    // 0x1816d9b8e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5924;

    // 0x1816d9b92: sub rdx, rdi
    rdx = t161;

    // 0x1816d9b9f: add rax, rdx
    rax = t162;

    // 0x1816d9ba6: sub r11, rdi
    r11 = t163;

    // 0x1816d9ba9: sub r11, rax
    r11 = v6708;

    // 0x1816d9bb6: add r11, rdx
    r11 = t164;

    // 0x1816d9bb9: add rdi, qword ptr [rbp - 0x118]
    rdi = t165;

    // 0x1816d9bc0: add rdi, rax
    rdi = v6734;

    // 0x1816d9bcd: add rax, rdi
    rax = t166;

    // 0x1816d9bd4: add rax, r11
    rax = v6752;

    // 0x1816d9bef: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4849;

    // 0x1816d9bf9: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4345;

    // 0x1816d9c00: sub rax, rsi
    rax = t167;

    // 0x1816d9c0d: add rdx, rax
    rdx = t168;

    // 0x1816d9c10: add rsi, rdi
    rsi = t169;

    // 0x1816d9c1d: add rax, rsi
    rax = t170;

    // 0x1816d9c24: add rax, rdx
    rax = v6832;

    // 0x1816d9c38: add rdx, qword ptr [rbp - 0x120]
    rdx = t171;

    // 0x1816d9c44: mov r9, qword ptr [rbp - 0x130]
    r9 = v4862;

    // 0x1816d9c4b: mov rsi, rdi
    rsi = v6792;

    // 0x1816d9c5e: add rsi, rdx
    rsi = v6891;

    // 0x1816d9c72: imul rdx, qword ptr [rbp - 0xa8]
    rdx = v6918;

    // 0x1816d9c7a: mov r8, qword ptr [rbp - 0x28]
    r8 = v6254;

    // 0x1816d9c7e: sub r8, rbx
    r8 = t172;

    // 0x1816d9c8b: add rsi, r8
    rsi = t173;

    // 0x1816d9c92: sub r8, rsi
    r8 = v6926;

    // 0x1816d9c9f: add rdi, r8
    rdi = t174;

    // 0x1816d9ca7: sub r8, rdi
    r8 = v6948;

    // 0x1816d9cb1: add rdx, rbx
    rdx = t175;

    // 0x1816d9cb4: add rdx, rsi
    rdx = v6990;

    // 0x1816d9cb7: add rdx, rdi
    rdx = v6998;

    // 0x1816d9cba: add rdx, r8
    rdx = v7006;

    // 0x1816d9cbd: add rdx, qword ptr [rbp - 0x18]
    rdx = t176;

    // 0x1816d9cc1: add rax, rdx
    rax = t177;

    // 0x1816d9cc4: add rax, 0x3afa2
    rax = t178;

    // 0x1816d9cca: mov r12, r13
    r12 = v6118;

    // 0x1816d9cd4: pop rbp
    rbp = v2057;

    // 0x1803c3d10: mov rsp, r12
    rsp = v7046;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5766;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5895;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6055;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6197;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6348;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6383;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6418;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6453;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6596;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6665;

    // 0x18000fc45: mov r8, rcx
    r8 = v7088;

    // 0x18000fc52: mov r10, rdx
    r10 = v7090;

    // 0x18000fc55: imul r10, r9
    r10 = t179;

    // 0x18000fc59: mov rax, r10
    rax = v7194;

    // 0x18000fc5c: shr rax, 0x20
    rax = t180;

    // 0x18000fc60: mov rcx, r10
    rcx = v7194;

    // 0x18000fc63: shr rcx, 0x3c
    rcx = t181;

    // 0x18000fc67: shr rax, cl
    rax = t182;

    // 0x18000fc6a: xor rax, r10
    rax = t183;

    // 0x18000fc6d: imul rax, r9
    rax = t184;

    // 0x18000fc71: xor rax, rdx
    rax = t185;

    // 0x18000fc7e: imul rdx, rax
    rdx = t186;

    // 0x18000fc8c: xor rcx, rdx
    rcx = t187;

    // 0x18000fc99: imul rdx, rax
    rdx = t188;

    // 0x18000fca7: xor r10, rdx
    r10 = t189;

    // 0x18000fcb4: imul rdx, rax
    rdx = t190;

    // 0x18000fcc2: xor r11, rdx
    r11 = t191;

    // 0x18000fccf: imul rdx, rax
    rdx = t192;

    // 0x18000fcdd: xor rsi, rdx
    rsi = t193;

    // 0x18000fce0: mov r9, rcx
    r9 = v7249;

    // 0x18000fce8: mov rax, r9
    rax = v7301;

    // 0x18000fceb: mul r8
    rax = t194;
    rdx = t195;

    // 0x18000fcee: div r11
    rax = t196;
    rdx = t197;

    // 0x18000fcf3: mov r9, rdx
    r9 = v7319;

    // 0x18000fcfa: mov rax, r8
    rax = v7188;

    // 0x18000fcfd: mul r8
    rax = t198;
    rdx = t199;

    // 0x18000fd04: add rdx, rdi
    rdx = v7334;

    // 0x18000fd07: mov rbx, r10
    rbx = v7264;

    // 0x18000fd0a: shr rbx, cl
    rbx = t200;

    // 0x18000fd0d: add rdx, rdi
    rdx = v7342;

    // 0x18000fd10: div r11
    rax = t201;
    rdx = t202;

    // 0x18000fd13: mov r8, rdx
    r8 = v7368;

    // 0x18000fd19: mov r10, rbx
    r10 = v7352;

    // 0x18000fd1e: mov rax, r9
    rax = v7328;

    // 0x18000fd21: pop rbx
    rbx = v7108;

    // 0x18000fd22: pop rdi
    rdi = v7074;

    // 0x18000fd23: pop rsi
    rsi = v7116;

    // 0x18039013d: pop rax
    rax = t203;

    // 0x180390143: pop rax
    rax = v7383;

    // 0x18039025e: pop rbx
    rbx = v7385;

    // 0x18039025f: pop rax
    rax = v7460;

    // 0x1803901b4: pop rax
    rax = v7587;

    // 0x18155a159: mov rax, qword ptr [r12]
    rax = v8014;

    // 0x180dec3ce: mov rbp, rsp
    rbp = v8120;

    // 0x180dec3d8: mov rax, qword ptr [r12]
    rax = v8047;

    // 0x180dec3e3: mov rax, qword ptr [r12 + 8]
    rax = v7388;

    // 0x180dec3ec: mov rax, qword ptr [r12 + 0x50]
    rax = v7571;

    // 0x180dec3f8: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v8081;

    // 0x180dec40d: add rax, qword ptr [r12 + 0x120]
    rax = t204;

    // 0x180dec41c: mov rdx, rcx
    rdx = v8200;

    // 0x180dec41f: mov r14, rcx
    r14 = v8200;

    // 0x180dec422: sub rdx, rax
    rdx = t205;

    // 0x180dec42f: add rcx, rdx
    rcx = t206;

    // 0x180dec469: mov rsi, qword ptr [r12 + 0x78]
    rsi = v7249;

    // 0x180dec47f: setb bl
    rbx = t207;

    // 0x180dec485: or bl, dl
    rbx = t208;

    // 0x180dec48a: imul rcx, rsi
    rcx = v8216;

    // 0x180dec48e: add rcx, rax
    rcx = t209;

    // 0x180dec491: mov rax, qword ptr [r12 + 0x80]
    rax = v7368;

    // 0x180dec49d: mov rax, qword ptr [r12 + 0xa0]
    rax = v7096;

    // 0x180dec4a9: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v7100;

    // 0x180dec4b1: mov rax, qword ptr [r12 + 0xc8]
    rax = v7328;

    // 0x180dec4bd: mov r8, qword ptr [r12 + 0xf8]
    r8 = v7110;

    // 0x180dec4c9: mov r13, qword ptr [r12 + 0x170]
    r13 = v7748;

    // 0x180dec4d1: mov r8, qword ptr [r12 + 0x178]
    r8 = v7130;

    // 0x180dec4e0: mov r8, qword ptr [r12 + 0x198]
    r8 = v8066;

    // 0x180dec4f6: mov rax, qword ptr [r8 + rcx]
    rax = v4537;

    // 0x180dec4ff: mov r8d, eax
    r8 = t210;

    // 0x180dec502: and r8d, ebx
    r8 = t211;

    // 0x180dec505: lea ecx, [rax + 8]
    rcx = t212;

    // 0x180dec508: and ecx, ebx
    rcx = t213;

    // 0x180dec50a: mov r9, rax
    r9 = v8407;

    // 0x180dec511: shr r9, 0x17
    r9 = t214;

    // 0x180dec515: mov r11d, r9d
    r11 = t215;

    // 0x180dec518: and r11d, ebx
    r11 = t216;

    // 0x180dec51e: adc r9d, 0
    r9 = t217;

    // 0x180dec522: and ebx, r9d
    rbx = t218;

    // 0x180dec525: shl r9, 0x17
    r9 = t219;

    // 0x180dec529: or rcx, r9
    rcx = t220;

    // 0x180dec52c: mov r8, rax
    r8 = v8407;

    // 0x180dec52f: shr r8, 0x2e
    r8 = t221;

    // 0x180dec536: adc r8d, 0
    r8 = t222;

    // 0x180dec544: and rax, rcx
    rax = t223;

    // 0x180dec547: shl r8, 0x2e
    r8 = t224;

    // 0x180dec54b: or rax, r8
    rax = t225;

    // 0x180dec552: sub r14, rax
    r14 = t226;

    // 0x180dec55f: mov r11, rdx
    r11 = v8349;

    // 0x180dec562: xor r11, r9
    r11 = t227;

    // 0x180dec565: imul r11, r9
    r11 = t228;

    // 0x180dec569: mov rcx, r11
    rcx = v8582;

    // 0x180dec56c: shr rcx, 0x3c
    rcx = t229;

    // 0x180dec570: mov r8, r11
    r8 = v8582;

    // 0x180dec573: shr r8, 0x20
    r8 = t230;

    // 0x180dec577: shr r8, cl
    r8 = t231;

    // 0x180dec57a: imul r14, rsi
    r14 = v8563;

    // 0x180dec582: xor r8, r11
    r8 = t232;

    // 0x180dec585: imul r8, r9
    r8 = t233;

    // 0x180dec593: mov r9, rdx
    r9 = v8349;

    // 0x180dec596: xor r9, rsi
    r9 = t234;

    // 0x180dec599: imul r9, rsi
    r9 = t235;

    // 0x180dec59d: mov rcx, r9
    rcx = v8648;

    // 0x180dec5a0: shr rcx, 0x3c
    rcx = t236;

    // 0x180dec5a4: mov r11, r9
    r11 = v8648;

    // 0x180dec5a7: shr r11, 0x20
    r11 = t237;

    // 0x180dec5ab: shr r11, cl
    r11 = t238;

    // 0x180dec5ae: xor r11, r9
    r11 = t239;

    // 0x180dec5b1: imul r11, rsi
    r11 = t240;

    // 0x180dec5b5: xor r11, r8
    r11 = t241;

    // 0x180dec5c2: add rsi, r11
    rsi = t242;

    // 0x180dec5cf: mov rbx, rdx
    rbx = v8349;

    // 0x180dec5d2: xor rbx, r11
    rbx = t243;

    // 0x180dec5d5: imul rbx, r11
    rbx = t244;

    // 0x180dec5d9: mov rcx, rbx
    rcx = v8716;

    // 0x180dec5dc: shr rcx, 0x3c
    rcx = t245;

    // 0x180dec5e0: mov r9, rbx
    r9 = v8716;

    // 0x180dec5e3: shr r9, 0x20
    r9 = t246;

    // 0x180dec5e7: shr r9, cl
    r9 = t247;

    // 0x180dec5ea: xor r9, rbx
    r9 = t248;

    // 0x180dec5ed: imul r9, r11
    r9 = t249;

    // 0x180dec5f1: xor r9, r8
    r9 = t250;

    // 0x180dec5fe: mov rbx, rdx
    rbx = v8349;

    // 0x180dec601: xor rbx, r11
    rbx = t251;

    // 0x180dec604: imul rbx, r11
    rbx = t252;

    // 0x180dec608: mov rcx, rbx
    rcx = v8774;

    // 0x180dec60b: shr rcx, 0x3c
    rcx = t253;

    // 0x180dec60f: mov r14, rbx
    r14 = v8774;

    // 0x180dec612: shr r14, 0x20
    r14 = t254;

    // 0x180dec616: shr r14, cl
    r14 = t255;

    // 0x180dec623: xor rcx, r9
    rcx = t256;

    // 0x180dec626: xor r14, rbx
    r14 = t257;

    // 0x180dec629: imul r14, r11
    r14 = t258;

    // 0x180dec62d: xor r14, r8
    r14 = t259;

    // 0x180dec63a: xor r9, r14
    r9 = t260;

    // 0x180dec63f: or r9, rcx
    r9 = t261;

    // 0x180dec642: sete bl
    rbx = t262;

    // 0x180dec64f: xor rdx, r9
    rdx = t263;

    // 0x180dec652: imul rdx, r9
    rdx = t264;

    // 0x180dec656: mov rcx, rdx
    rcx = v8864;

    // 0x180dec659: shr rcx, 0x3c
    rcx = t265;

    // 0x180dec65d: mov r11, rdx
    r11 = v8864;

    // 0x180dec660: shr r11, 0x20
    r11 = t266;

    // 0x180dec664: shr r11, cl
    r11 = t267;

    // 0x180dec667: xor r11, rdx
    r11 = t268;

    // 0x180dec66a: imul r11, r9
    r11 = t269;

    // 0x180dec66e: xor r11, r8
    r11 = t270;

    // 0x180dec680: sete al
    rax = t271;

    // 0x180dec683: and eax, ebx
    rax = t272;

    // 0x180dec68f: mov r11, r13
    r11 = v8377;

    // 0x180dec692: xor r11, r9
    r11 = t273;

    // 0x180dec695: imul r11, r9
    r11 = t274;

    // 0x180dec699: mov rcx, r11
    rcx = v8949;

    // 0x180dec69c: shr rcx, 0x3c
    rcx = t275;

    // 0x180dec6a0: mov r8, r11
    r8 = v8949;

    // 0x180dec6a3: shr r8, 0x20
    r8 = t276;

    // 0x180dec6a7: shr r8, cl
    r8 = t277;

    // 0x180dec6aa: imul rax, rsi
    rax = t278;

    // 0x180dec6ae: xor r8, r11
    r8 = t279;

    // 0x180dec6b1: imul r8, r9
    r8 = t280;

    // 0x180dec6bf: mov r11, r13
    r11 = v8377;

    // 0x180dec6c2: xor r11, r9
    r11 = t281;

    // 0x180dec6c5: imul r11, r9
    r11 = t282;

    // 0x180dec6c9: mov rcx, r11
    rcx = v9004;

    // 0x180dec6cc: shr rcx, 0x3c
    rcx = t283;

    // 0x180dec6d0: mov rsi, r11
    rsi = v9004;

    // 0x180dec6d3: shr rsi, 0x20
    rsi = t284;

    // 0x180dec6d7: shr rsi, cl
    rsi = t285;

    // 0x180dec6da: xor rsi, r11
    rsi = t286;

    // 0x180dec6dd: imul rsi, r9
    rsi = t287;

    // 0x180dec6e1: xor r8, rsi
    r8 = t288;

    // 0x180dec6ee: xor rcx, r8
    rcx = t289;

    // 0x180dec6f1: mov rdx, rcx
    rdx = v9053;

    // 0x180dec705: mov r9, r13
    r9 = v8377;

    // 0x180dec708: xor r9, r8
    r9 = t290;

    // 0x180dec70b: imul r9, r8
    r9 = t291;

    // 0x180dec70f: mov rcx, r9
    rcx = v9084;

    // 0x180dec712: shr rcx, 0x3c
    rcx = t292;

    // 0x180dec716: mov r11, r9
    r11 = v9084;

    // 0x180dec719: shr r11, 0x20
    r11 = t293;

    // 0x180dec71d: shr r11, cl
    r11 = t294;

    // 0x180dec720: xor r11, r9
    r11 = t295;

    // 0x180dec723: imul r11, r8
    r11 = t296;

    // 0x180dec727: xor r11, rsi
    r11 = t297;

    // 0x180dec734: xor r9, r11
    r9 = t298;

    // 0x180dec75d: sub r8, rax
    r8 = t299;

    // 0x180dec760: imul r8, rcx
    r8 = v9186;

    // 0x180dec764: mov rcx, rdx
    rcx = v9060;

    // 0x180dec767: or rcx, r9
    rcx = t300;

    // 0x180dec76a: sete bl
    rbx = t301;

    // 0x180dec777: mov r11, r13
    r11 = v8377;

    // 0x180dec77a: xor r11, r9
    r11 = t302;

    // 0x180dec77d: imul r11, r9
    r11 = t303;

    // 0x180dec781: mov rcx, r11
    rcx = v9220;

    // 0x180dec784: shr rcx, 0x3c
    rcx = t304;

    // 0x180dec788: mov r14, r11
    r14 = v9220;

    // 0x180dec78b: shr r14, 0x20
    r14 = t305;

    // 0x180dec78f: shr r14, cl
    r14 = t306;

    // 0x180dec792: xor r14, r11
    r14 = t307;

    // 0x180dec795: imul r14, r9
    r14 = t308;

    // 0x180dec799: and dil, bl
    rdi = t309;

    // 0x180dec79c: xor r14, rsi
    r14 = t310;

    // 0x180dec7a9: xor r11, r14
    r11 = t311;

    // 0x180dec7b2: sete r9b
    r9 = t312;

    // 0x180dec7b6: movzx ecx, dil
    rcx = t313;

    // 0x180dec7ba: and r9d, ecx
    r9 = t314;

    // 0x180dec7bd: mov r14, r9
    r14 = v9292;

    // 0x180dec7d1: mov r9, r13
    r9 = v8377;

    // 0x180dec7d4: xor r9, rdx
    r9 = t315;

    // 0x180dec7d7: imul r9, rdx
    r9 = t316;

    // 0x180dec7db: mov rcx, r9
    rcx = v9323;

    // 0x180dec7de: shr rcx, 0x3c
    rcx = t317;

    // 0x180dec7e2: mov rbx, r9
    rbx = v9323;

    // 0x180dec7e5: shr rbx, 0x20
    rbx = t318;

    // 0x180dec7e9: shr rbx, cl
    rbx = t319;

    // 0x180dec7ec: xor rbx, r9
    rbx = t320;

    // 0x180dec7ef: imul rbx, rdx
    rbx = t321;

    // 0x180dec7f3: xor rbx, rsi
    rbx = t322;

    // 0x180dec7f6: add r8, rax
    r8 = t323;

    // 0x180dec7f9: sub rbx, r8
    rbx = t324;

    // 0x180dec806: add r10, rbx
    r10 = t325;

    // 0x180dec809: imul r10, r14
    r10 = t326;

    // 0x180dec80d: add r10, r8
    r10 = t327;

    // 0x180dec81a: mov r9, r13
    r9 = v8377;

    // 0x180dec81d: xor r9, r8
    r9 = t328;

    // 0x180dec820: imul r9, r8
    r9 = t329;

    // 0x180dec824: mov rcx, r9
    rcx = v9419;

    // 0x180dec827: shr rcx, 0x3c
    rcx = t330;

    // 0x180dec82b: mov rsi, r9
    rsi = v9419;

    // 0x180dec82e: shr rsi, 0x20
    rsi = t331;

    // 0x180dec832: shr rsi, cl
    rsi = t332;

    // 0x180dec83f: mov r14, r13
    r14 = v8377;

    // 0x180dec842: xor r14, rbx
    r14 = t333;

    // 0x180dec845: imul r14, rbx
    r14 = t334;

    // 0x180dec849: mov rcx, r14
    rcx = v9459;

    // 0x180dec84c: shr rcx, 0x3c
    rcx = t335;

    // 0x180dec850: mov rax, r14
    rax = v9459;

    // 0x180dec853: shr rax, 0x20
    rax = t336;

    // 0x180dec857: shr rax, cl
    rax = t337;

    // 0x180dec85a: xor rsi, r9
    rsi = t338;

    // 0x180dec85d: imul rsi, r8
    rsi = t339;

    // 0x180dec861: xor rax, r14
    rax = t340;

    // 0x180dec864: imul rax, rbx
    rax = t341;

    // 0x180dec868: xor rsi, rax
    rsi = t342;

    // 0x180dec875: xor r8, rsi
    r8 = t343;

    // 0x180dec882: mov r9, r13
    r9 = v8377;

    // 0x180dec885: xor r9, rsi
    r9 = t344;

    // 0x180dec888: imul r9, rsi
    r9 = t345;

    // 0x180dec88c: mov rcx, r9
    rcx = v9537;

    // 0x180dec88f: shr rcx, 0x3c
    rcx = t346;

    // 0x180dec893: mov rbx, r9
    rbx = v9537;

    // 0x180dec896: shr rbx, 0x20
    rbx = t347;

    // 0x180dec89a: shr rbx, cl
    rbx = t348;

    // 0x180dec89d: xor rbx, r9
    rbx = t349;

    // 0x180dec8a0: imul rbx, rsi
    rbx = t350;

    // 0x180dec8a4: xor rbx, rax
    rbx = t351;

    // 0x180dec8b1: xor rdi, rbx
    rdi = t352;

    // 0x180dec8c6: sub rsi, r10
    rsi = t353;

    // 0x180dec8d0: imul rsi, rcx
    rsi = v9606;

    // 0x180dec8d4: or rdi, r8
    rdi = t354;

    // 0x180dec8de: sete bl
    rbx = t355;

    // 0x180dec8eb: mov r9, r13
    r9 = v8377;

    // 0x180dec8f2: xor r9, r8
    r9 = t356;

    // 0x180dec8f5: imul r9, r8
    r9 = t357;

    // 0x180dec8f9: mov rcx, r9
    rcx = v9673;

    // 0x180dec8fc: shr rcx, 0x3c
    rcx = t358;

    // 0x180dec900: mov r14, r9
    r14 = v9673;

    // 0x180dec903: shr r14, 0x20
    r14 = t359;

    // 0x180dec907: shr r14, cl
    r14 = t360;

    // 0x180dec90a: xor r14, r9
    r14 = t361;

    // 0x180dec90d: imul r14, r8
    r14 = t362;

    // 0x180dec911: and bl, dl
    rbx = t363;

    // 0x180dec913: xor r14, rax
    r14 = t364;

    // 0x180dec920: xor rcx, r14
    rcx = t365;

    // 0x180dec92f: sete dil
    rdi = t366;

    // 0x180dec933: movzx ecx, bl
    rcx = t367;

    // 0x180dec936: and edi, ecx
    rdi = t368;

    // 0x180dec938: mov rdx, rdi
    rdx = v9756;

    // 0x180dec949: mov r8, r13
    r8 = v8377;

    // 0x180dec94c: xor r8, rdi
    r8 = t369;

    // 0x180dec94f: imul r8, rdi
    r8 = t370;

    // 0x180dec953: mov rcx, r8
    rcx = v9787;

    // 0x180dec956: shr rcx, 0x3c
    rcx = t371;

    // 0x180dec95a: mov r9, r8
    r9 = v9787;

    // 0x180dec95d: shr r9, 0x20
    r9 = t372;

    // 0x180dec961: shr r9, cl
    r9 = t373;

    // 0x180dec964: xor r9, r8
    r9 = t374;

    // 0x180dec967: imul r9, rdi
    r9 = t375;

    // 0x180dec96b: xor r9, rax
    r9 = t376;

    // 0x180dec96e: sub r9, r10
    r9 = t377;

    // 0x180dec971: sub r9, rsi
    r9 = t378;

    // 0x180dec97e: add rax, r9
    rax = t379;

    // 0x180dec981: imul rax, rdx
    rax = t380;

    // 0x180dec992: mov r13, r15
    r13 = v8181;

    // 0x180dec99c: seta bl
    rbx = t381;

    // 0x180dec9a9: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8351;

    // 0x180dec9ad: mov r9, rdx
    r9 = v9891;

    // 0x180dec9b0: xor r9, rdi
    r9 = t382;

    // 0x180dec9b3: imul r9, rdi
    r9 = t383;

    // 0x180dec9b7: mov rcx, r9
    rcx = v9902;

    // 0x180dec9ba: shr rcx, 0x3c
    rcx = t384;

    // 0x180dec9be: mov r8, r9
    r8 = v9902;

    // 0x180dec9c1: shr r8, 0x20
    r8 = t385;

    // 0x180dec9c5: shr r8, cl
    r8 = t386;

    // 0x180dec9c8: xor r8, r9
    r8 = t387;

    // 0x180dec9cb: imul r8, rdi
    r8 = t388;

    // 0x180dec9d9: mov r14, rdx
    r14 = v9891;

    // 0x180dec9dc: xor r14, r9
    r14 = t389;

    // 0x180dec9df: imul r14, r9
    r14 = t390;

    // 0x180dec9e3: mov rcx, r14
    rcx = v9953;

    // 0x180dec9e6: shr rcx, 0x3c
    rcx = t391;

    // 0x180dec9ea: mov rdi, r14
    rdi = v9953;

    // 0x180dec9ed: shr rdi, 0x20
    rdi = t392;

    // 0x180dec9f1: shr rdi, cl
    rdi = t393;

    // 0x180dec9f4: xor rdi, r14
    rdi = t394;

    // 0x180dec9f7: imul rdi, r9
    rdi = t395;

    // 0x180dec9fb: xor r8, rdi
    r8 = t396;

    // 0x180deca08: mov r14, rdx
    r14 = v9891;

    // 0x180deca0b: xor r14, r9
    r14 = t397;

    // 0x180deca0e: imul r14, r9
    r14 = t398;

    // 0x180deca12: mov rcx, r14
    rcx = v10011;

    // 0x180deca15: shr rcx, 0x3c
    rcx = t399;

    // 0x180deca19: mov r15, r14
    r15 = v10011;

    // 0x180deca1c: shr r15, 0x20
    r15 = t400;

    // 0x180deca20: shr r15, cl
    r15 = t401;

    // 0x180deca2d: xor rcx, r8
    rcx = t402;

    // 0x180deca30: xor r15, r14
    r15 = t403;

    // 0x180deca33: imul r15, r9
    r15 = t404;

    // 0x180deca37: xor r15, rdi
    r15 = t405;

    // 0x180deca44: xor r14, r15
    r14 = t406;

    // 0x180deca4d: lea r8, [rsi + rax]
    r8 = t407;

    // 0x180deca51: add r8, r10
    r8 = t408;

    // 0x180deca5e: sub r9, r8
    r9 = t409;

    // 0x180deca6d: or r14, rcx
    r14 = t410;

    // 0x180deca70: sete r14b
    r14 = t411;

    // 0x180deca85: mov r12, rdx
    r12 = v9891;

    // 0x180deca88: xor r12, r15
    r12 = t412;

    // 0x180deca8b: imul r12, r15
    r12 = t413;

    // 0x180deca8f: mov rcx, r12
    rcx = v10153;

    // 0x180deca92: shr rcx, 0x3c
    rcx = t414;

    // 0x180deca96: mov r13, r12
    r13 = v10153;

    // 0x180deca99: shr r13, 0x20
    r13 = t415;

    // 0x180deca9d: shr r13, cl
    r13 = t416;

    // 0x180decaa0: xor r13, r12
    r13 = t417;

    // 0x180decaa3: imul r13, r15
    r13 = t418;

    // 0x180decaa7: and r14b, bl
    r14 = t419;

    // 0x180decaaa: xor r13, rdi
    r13 = t420;

    // 0x180decabc: sete bl
    rbx = t421;

    // 0x180decabf: mov r15, rbx
    r15 = v10224;

    // 0x180decacc: xor rdx, rbx
    rdx = t422;

    // 0x180decacf: imul rdx, rbx
    rdx = t423;

    // 0x180decad3: mov rcx, rdx
    rcx = v10237;

    // 0x180decad6: shr rcx, 0x3c
    rcx = t424;

    // 0x180decada: mov r12, rdx
    r12 = v10237;

    // 0x180decadd: shr r12, 0x20
    r12 = t425;

    // 0x180decae1: shr r12, cl
    r12 = t426;

    // 0x180decaeb: xor r12, rdx
    r12 = t427;

    // 0x180decaee: imul r12, rbx
    r12 = t428;

    // 0x180decaf2: xor r12, rdi
    r12 = t429;

    // 0x180decaf9: mov rcx, r12
    rcx = v10286;

    // 0x180decafc: sub rcx, r10
    rcx = t430;

    // 0x180decaff: sub rcx, rsi
    rcx = t431;

    // 0x180decb02: sub rcx, rax
    rcx = t432;

    // 0x180decb05: sub rcx, r9
    rcx = v10322;

    // 0x180decb12: add rax, rcx
    rax = t433;

    // 0x180decb15: add r8, qword ptr [rbp - 0xa8]
    r8 = t434;

    // 0x180decb1c: add r8, r9
    r8 = v10348;

    // 0x180decb29: add rcx, r8
    rcx = t435;

    // 0x180decb30: add rcx, rax
    rcx = v10366;

    // 0x180decb3a: or r11, qword ptr [rbp - 0xc0]
    r11 = t436;

    // 0x180decb41: mov rdi, qword ptr [rbp - 0x68]
    rdi = v8155;

    // 0x180decb45: mov r9, qword ptr [rbp - 0x30]
    r9 = v8407;

    // 0x180decb49: sub rdi, r9
    rdi = t437;

    // 0x180decb4c: mov r12, qword ptr [rbp - 0x10]
    r12 = v10105;

    // 0x180decb50: mov rax, r12
    rax = v10416;

    // 0x180decb53: mov r10, qword ptr [rbp - 0x80]
    r10 = v9614;

    // 0x180decb57: or rax, r10
    rax = v10420;

    // 0x180decb5a: or rax, r15
    rax = v10422;

    // 0x180decb64: mov rsi, rax
    rsi = v10429;

    // 0x180decb67: mov r14, qword ptr [rbp - 0x78]
    r14 = v9756;

    // 0x180decb6b: or rsi, r14
    rsi = t438;

    // 0x180decb6e: mov cl, byte ptr [rbp - 1]
    rcx = t439;

    // 0x180decb71: mov r8b, byte ptr [rbp - 0x38]
    r8 = t440;

    // 0x180decb75: or cl, r8b
    rcx = t439;

    // 0x180decb78: or r11, qword ptr [rbp - 0xc8]
    r11 = t441;

    // 0x180decb7f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8545;

    // 0x180decb83: mov r11, qword ptr [rbp - 0x20]
    r11 = v8611;

    // 0x180decb87: mov rdx, qword ptr [r11 + rdx]
    rdx = v4537;

    // 0x180decb8b: setne bl
    rbx = t442;

    // 0x180decb8e: or bl, r8b
    rbx = t442;

    // 0x180decb91: and bl, cl
    rbx = t443;

    // 0x180decb93: movzx ecx, bl
    rcx = t444;

    // 0x180decb96: or rcx, rsi
    rcx = t445;

    // 0x180decb99: mov rsi, rdi
    rsi = v10408;

    // 0x180decb9c: imul rsi, rcx
    rsi = t446;

    // 0x180decba0: add rsi, r9
    rsi = t447;

    // 0x180decba7: mov r8, qword ptr [rbp - 0x40]
    r8 = v8273;

    // 0x180decbab: sub rdx, r8
    rdx = t448;

    // 0x180decbae: mov r9, qword ptr [rbp - 0x90]
    r9 = v9292;

    // 0x180decbb5: or r9, qword ptr [rbp - 0xa0]
    r9 = t449;

    // 0x180decbbc: imul rdx, r9
    rdx = t450;

    // 0x180decbc0: mov rsi, r14
    rsi = v10449;

    // 0x180decbc3: or rsi, r10
    rsi = t451;

    // 0x180decbc6: mov rdi, qword ptr [rbp - 0x60]
    rdi = v8364;

    // 0x180decbca: sub rdi, r8
    rdi = t452;

    // 0x180decbcd: sub rdi, rdx
    rdi = t453;

    // 0x180decbd0: imul rdi, rsi
    rdi = t454;

    // 0x180decbd4: add rdi, rdx
    rdi = t455;

    // 0x180decbd7: add r8, rdi
    r8 = t456;

    // 0x180decbda: mov rdx, r12
    rdx = v10416;

    // 0x180decbdd: or rdx, r15
    rdx = v10268;

    // 0x180decbe4: neg rdi
    rdi = t457;

    // 0x180decbeb: add rdi, r8
    rdi = v10596;

    // 0x180decc10: mov rdi, qword ptr [rbp - 0x48]
    rdi = v8336;

    // 0x180decc14: xor rsi, rdi
    rsi = t458;

    // 0x180decc17: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8323;

    // 0x180decc1b: sub rdx, rsi
    rdx = t459;

    // 0x180decc1e: imul rdx, rcx
    rdx = t460;

    // 0x180decc22: add rdx, rsi
    rdx = t461;

    // 0x180decc29: or r9, rax
    r9 = t462;

    // 0x180decc2c: mov rax, qword ptr [rbp - 0x50]
    rax = v8392;

    // 0x180decc30: sub rdi, rax
    rdi = t463;

    // 0x180decc33: or r9, r14
    r9 = t464;

    // 0x180decc36: imul r9, rdi
    r9 = t465;

    // 0x180decc3a: add r9, rax
    r9 = t466;

    // 0x180decc41: mov rdi, qword ptr [rbp - 0x98]
    rdi = v8379;

    // 0x180decc48: mov rax, rdi
    rax = v10763;

    // 0x180decc4b: shr rax, 0x1a
    rax = t467;

    // 0x180decc4f: mov r11, qword ptr [rbp - 0x58]
    r11 = v8377;

    // 0x180decc53: mov r12d, r11d
    r12 = t468;

    // 0x180decc56: and r12d, 0x1fff
    r12 = t469;

    // 0x180decc5d: shl r12d, 6
    r12 = t470;

    // 0x180decc61: shl r11d, 6
    r11 = t471;

    // 0x180decc65: and r11d, 0x3f80000
    r11 = t472;

    // 0x180decc6c: or r11d, r12d
    r11 = t473;

    // 0x180decc6f: lea r9d, [r11 + rax]
    r9 = t474;

    // 0x180decc73: and eax, r11d
    rax = t475;

    // 0x180decc76: mov ecx, r9d
    rcx = t474;

    // 0x180decc79: sub r9d, eax
    r9 = t476;

    // 0x180decc82: and ecx, r13d
    rcx = t477;

    // 0x180decc88: and r9d, r13d
    r9 = t478;

    // 0x180decc8b: and edi, 0x3ffffff
    rdi = t479;

    // 0x180decc91: imul rsi, r9, 0x455465
    rsi = t480;

    // 0x180decc98: mov rdx, rsi
    rdx = v10874;

    // 0x180decc9b: shl rdx, 0x1a
    rdx = t481;

    // 0x180decc9f: imul rax, rdi, 0x455465
    rax = t482;

    // 0x180deccaa: add rdx, rax
    rdx = t483;

    // 0x180deccad: imul r14, rdi, 0x341f75b
    r14 = t484;

    // 0x180deccb4: mov rbx, r14
    rbx = v10910;

    // 0x180deccb7: shl rbx, 0x1a
    rbx = t485;

    // 0x180deccbb: add rbx, rdx
    rbx = t486;

    // 0x180deccc8: and rdx, rax
    rdx = t487;

    // 0x180decccf: mov r10, rbx
    r10 = v10923;

    // 0x180deccd2: and r10, rax
    r10 = t488;

    // 0x180deccda: mov edx, ebx
    rdx = t489;

    // 0x180deccdc: and edx, eax
    rdx = t490;

    // 0x180deccde: add edx, edx
    rdx = t491;

    // 0x180decce0: lea ecx, [rbx + rax]
    rcx = t492;

    // 0x180decce3: and ecx, r13d
    rcx = t493;

    // 0x180decce6: neg edx
    rdx = t494;

    // 0x180decce8: add edx, ebx
    rdx = t495;

    // 0x180deccea: add edx, 0x3e690e
    rdx = t496;

    // 0x180deccf0: and edx, r13d
    rdx = t497;

    // 0x180deccf3: mov r8, r10
    r8 = v10953;

    // 0x180deccf6: shr r8, 0x1a
    r8 = t498;

    // 0x180deccfa: shr rbx, 0x19
    rbx = t499;

    // 0x180deccfe: and ebx, 0x3ad0aac
    rbx = t500;

    // 0x180decd09: setb r15b
    r15 = t501;

    // 0x180decd15: seta al
    rax = t502;

    // 0x180decd1b: add r8d, r15d
    r8 = t503;

    // 0x180decd23: add ecx, r8d
    rcx = t504;

    // 0x180decd26: mov r15d, ecx
    r15 = t504;

    // 0x180decd29: and r15d, r13d
    r15 = t505;

    // 0x180decd30: sub ecx, ebx
    rcx = t506;

    // 0x180decd32: sub ecx, eax
    rcx = t507;

    // 0x180decd34: and r13d, ecx
    r13 = t508;

    // 0x180decd37: shl rcx, 0x1a
    rcx = t509;

    // 0x180decd3b: or rdx, rcx
    rdx = t510;

    // 0x180decd3e: imul ecx, edi, 0x6bd
    rcx = t511;

    // 0x180decd44: imul edi, r9d, 0x341f75b
    rdi = t512;

    // 0x180decd4b: add ecx, edi
    rcx = t513;

    // 0x180decd4d: shr rsi, 0x1a
    rsi = t514;

    // 0x180decd51: add esi, ecx
    rsi = t515;

    // 0x180decd53: shr r14, 0x1a
    r14 = t516;

    // 0x180decd57: add r14d, esi
    r14 = t517;

    // 0x180decd5c: mov r15, qword ptr [rbp - 0x20]
    r15 = v10933;

    // 0x180decd64: seta cl
    rcx = t518;

    // 0x180decd67: mov rax, qword ptr [rbp - 0x58]
    rax = v8377;

    // 0x180decd6b: mov rsi, rax
    rsi = v11247;

    // 0x180decd6e: shr rsi, 0x1a
    rsi = t519;

    // 0x180decd72: shl esi, 6
    rsi = t520;

    // 0x180decd75: mov edi, eax
    rdi = t521;

    // 0x180decd77: shr edi, 0x14
    rdi = t522;

    // 0x180decd7a: and edi, 0x3f
    rdi = t523;

    // 0x180decd7d: or edi, esi
    rdi = t524;

    // 0x180decd7f: mov rax, qword ptr [rbp - 0x98]
    rax = v8379;

    // 0x180decd86: shr rax, 0x34
    rax = t525;

    // 0x180decd8d: adc edi, 0
    rdi = t526;

    // 0x180decd90: mov esi, eax
    rsi = t527;

    // 0x180decd92: and esi, edi
    rsi = t528;

    // 0x180decd94: mov r12d, dword ptr [rbp - 0x50]
    r12 = t477;

    // 0x180decd9b: adc si, 0
    rsi = t529;

    // 0x180decda2: adc ax, 0
    rax = t530;

    // 0x180decda6: add eax, edi
    rax = t531;

    // 0x180decda8: sub eax, esi
    rax = t532;

    // 0x180decdaa: imul esi, eax, 0x455465
    rsi = t533;

    // 0x180decdb0: add esi, r14d
    rsi = t534;

    // 0x180decdb6: adc ecx, esi
    rcx = t535;

    // 0x180decdc1: sete dil
    rdi = t536;

    // 0x180decdc5: and edi, dword ptr [rbp - 0x30]
    rdi = t537;

    // 0x180decdca: mov r8d, dword ptr [rbp - 0x28]
    r8 = t505;

    // 0x180decdd6: setb sil
    rsi = t538;

    // 0x180decdda: or esi, edi
    rsi = t539;

    // 0x180decddc: shr r10, 0x33
    r10 = t540;

    // 0x180decde0: lea edi, [r10 + rcx*2]
    rdi = t541;

    // 0x180decde4: and edi, 0x8dd
    rdi = t542;

    // 0x180decdef: seta al
    rax = t543;

    // 0x180decdf2: mov r9d, dword ptr [rbp - 0x40]
    r9 = t544;

    // 0x180decdf6: or ebx, r9d
    rbx = t545;

    // 0x180decdf9: neg ebx
    rbx = t546;

    // 0x180dece04: sete r8b
    r8 = t547;

    // 0x180dece08: and r8d, r9d
    r8 = t548;

    // 0x180dece0b: or r8d, eax
    r8 = t549;

    // 0x180dece0e: add r8d, edi
    r8 = t550;

    // 0x180dece11: add esi, ecx
    rsi = t551;

    // 0x180dece13: sub esi, r8d
    rsi = t552;

    // 0x180dece20: and rdx, rax
    rdx = t553;

    // 0x180dece23: add esi, 0x46e
    rsi = t554;

    // 0x180dece29: shl rsi, 0x34
    rsi = t555;

    // 0x180dece2d: or rdx, rsi
    rdx = t556;

    // 0x180dece30: mov cl, byte ptr [rbp - 2]
    rcx = t557;

    // 0x180dece33: mov bl, byte ptr [rbp - 1]
    rbx = t558;

    // 0x180dece36: or bl, cl
    rbx = t558;

    // 0x180dece38: mov rax, qword ptr [rbp - 0xd8]
    rax = v9729;

    // 0x180dece3f: or rax, qword ptr [rbp - 0xe0]
    rax = t559;

    // 0x180dece46: mov r12, qword ptr [rbp - 0xd0]
    r12 = v8010;

    // 0x180dece4d: mov r10, qword ptr [rbp - 0xb8]
    r10 = v10378;

    // 0x180dece58: mov rax, qword ptr [rbp - 0x68]
    rax = v10515;

    // 0x180dece61: mov rax, qword ptr [rbp - 0x60]
    rax = v10636;

    // 0x180dece6a: mov rax, qword ptr [rbp - 0x70]
    rax = v10697;

    // 0x180dece76: mov rax, qword ptr [rbp - 0x48]
    rax = v10744;

    // 0x180dece82: setne al
    rax = t560;

    // 0x180dece85: or al, cl
    rax = t560;

    // 0x180dece87: and al, bl
    rax = t561;

    // 0x180dece89: movzx eax, al
    rax = t562;

    // 0x180dece8c: mov r11, qword ptr [rbp - 0x10]
    r11 = v10606;

    // 0x180dece90: or rax, r11
    rax = v11717;

    // 0x180dece93: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8377;

    // 0x180dece97: sub rcx, rdx
    rcx = t563;

    // 0x180dece9a: imul rcx, rax
    rcx = t564;

    // 0x180dece9e: add rcx, rdx
    rcx = t565;

    // 0x180deced9: add rax, qword ptr [rbp - 0x18]
    rax = t566;

    // 0x180decee5: mov r8, qword ptr [rbp - 0xe8]
    r8 = v8168;

    // 0x180deceec: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v8142;

    // 0x180decf03: add rcx, rax
    rcx = v11819;

    // 0x180decf18: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9166;

    // 0x180decf1f: imul rax, rcx
    rax = v11846;

    // 0x180decf34: imul rdi, rcx
    rdi = v11856;

    // 0x180decf45: imul rcx, qword ptr [rbp - 0x90]
    rcx = t567;

    // 0x180decf4d: sub rdi, rcx
    rdi = t568;

    // 0x180decf5a: add rdx, rdi
    rdx = t569;

    // 0x180decf5d: imul rdx, qword ptr [rbp - 0x80]
    rdx = v11892;

    // 0x180decf62: sub rdi, rdx
    rdi = t570;

    // 0x180decf6f: add rsi, rdi
    rsi = t571;

    // 0x180decf72: imul rsi, qword ptr [rbp - 0x78]
    rsi = t572;

    // 0x180decf77: sub rdi, rsi
    rdi = t573;

    // 0x180decf7a: mov r9, rdi
    r9 = v11926;

    // 0x180decf87: add rdi, r9
    rdi = t574;

    // 0x180decf91: add rax, rcx
    rax = t575;

    // 0x180decf94: add rax, rdx
    rax = t576;

    // 0x180decf97: add rax, rsi
    rax = t577;

    // 0x180decf9a: add rax, rdi
    rax = v11974;

    // 0x180decfa7: add rcx, rax
    rcx = t578;

    // 0x180decfaa: add rcx, r10
    rcx = t579;

    // 0x180decfb4: pop rbp
    rbp = v7130;

    // 0x1803b2529: mov rsp, r12
    rsp = v11632;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v11647;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7370;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11660;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11673;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7279;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11686;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7100;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7328;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7584;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7110;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7391;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7120;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11742;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7130;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7380;

    // 0x1803b2539: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t580;
    *(uint8_t*)0x7fff001fee4e = t581;
    *(uint8_t*)0x7fff001fee4d = t582;
    *(uint8_t*)0x7fff001fee4c = t583;
    *(uint8_t*)0x7fff001fee4b = t584;
    *(uint8_t*)0x7fff001fee4a = t585;
    *(uint8_t*)0x7fff001fee49 = t586;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t587;
    *(uint8_t*)0x7fff001fee7e = t588;
    *(uint8_t*)0x7fff001fee7d = t589;
    *(uint8_t*)0x7fff001fee7c = t590;
    *(uint8_t*)0x7fff001fee7b = t591;
    *(uint8_t*)0x7fff001fee7a = t592;
    *(uint8_t*)0x7fff001fee79 = t593;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t594;
    *(uint8_t*)0x7fff001fee26 = t595;
    *(uint8_t*)0x7fff001fee25 = t596;
    *(uint8_t*)0x7fff001fee24 = t597;
    *(uint8_t*)0x7fff001fee23 = t598;
    *(uint8_t*)0x7fff001fee22 = t599;
    *(uint8_t*)0x7fff001fee21 = t600;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t601;
    *(uint8_t*)0x7fff001feebe = t602;
    *(uint8_t*)0x7fff001feebd = t603;
    *(uint8_t*)0x7fff001feebc = t604;
    *(uint8_t*)0x7fff001feebb = t605;
    *(uint8_t*)0x7fff001feeba = t606;
    *(uint8_t*)0x7fff001feeb9 = t607;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t608;
    *(uint8_t*)0x7fff001feec6 = t609;
    *(uint8_t*)0x7fff001feec5 = t610;
    *(uint8_t*)0x7fff001feec4 = t611;
    *(uint8_t*)0x7fff001feec3 = t612;
    *(uint8_t*)0x7fff001feec2 = t613;
    *(uint8_t*)0x7fff001feec1 = t614;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t615;
    *(uint8_t*)0x7fff001feee6 = t616;
    *(uint8_t*)0x7fff001feee5 = t617;
    *(uint8_t*)0x7fff001feee4 = t618;
    *(uint8_t*)0x7fff001feee3 = t619;
    *(uint8_t*)0x7fff001feee2 = t620;
    *(uint8_t*)0x7fff001feee1 = t621;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t622;
    *(uint8_t*)0x7fff001feefe = t623;
    *(uint8_t*)0x7fff001feefd = t624;
    *(uint8_t*)0x7fff001feefc = t625;
    *(uint8_t*)0x7fff001feefb = t626;
    *(uint8_t*)0x7fff001feefa = t627;
    *(uint8_t*)0x7fff001feef9 = t628;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t629;
    *(uint8_t*)0x7fff001fef0e = t630;
    *(uint8_t*)0x7fff001fef0d = t631;
    *(uint8_t*)0x7fff001fef0c = t632;
    *(uint8_t*)0x7fff001fef0b = t633;
    *(uint8_t*)0x7fff001fef0a = t634;
    *(uint8_t*)0x7fff001fef09 = t635;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t636;
    *(uint8_t*)0x7fff001fef36 = t637;
    *(uint8_t*)0x7fff001fef35 = t638;
    *(uint8_t*)0x7fff001fef34 = t639;
    *(uint8_t*)0x7fff001fef33 = t640;
    *(uint8_t*)0x7fff001fef32 = t641;
    *(uint8_t*)0x7fff001fef31 = t642;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t643;
    *(uint8_t*)0x7fff001fef66 = t644;
    *(uint8_t*)0x7fff001fef65 = t645;
    *(uint8_t*)0x7fff001fef64 = t646;
    *(uint8_t*)0x7fff001fef63 = t647;
    *(uint8_t*)0x7fff001fef62 = t648;
    *(uint8_t*)0x7fff001fef61 = t649;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t650;
    *(uint8_t*)0x7fff001fef7e = t651;
    *(uint8_t*)0x7fff001fef7d = t652;
    *(uint8_t*)0x7fff001fef7c = t653;
    *(uint8_t*)0x7fff001fef7b = t654;
    *(uint8_t*)0x7fff001fef7a = t655;
    *(uint8_t*)0x7fff001fef79 = t656;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t657;
    *(uint8_t*)0x7fff001fefbe = t658;
    *(uint8_t*)0x7fff001fefbd = t659;
    *(uint8_t*)0x7fff001fefbc = t660;
    *(uint8_t*)0x7fff001fefbb = t661;
    *(uint8_t*)0x7fff001fefba = t662;
    *(uint8_t*)0x7fff001fefb9 = t663;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180394ba7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1808ebe1d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1808ebe2e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1816d8eb5: push rbp
    *(uint8_t*)0x7fff001fee37 = t657;
    *(uint8_t*)0x7fff001fee36 = t658;
    *(uint8_t*)0x7fff001fee35 = t659;
    *(uint8_t*)0x7fff001fee34 = t660;
    *(uint8_t*)0x7fff001fee33 = t661;
    *(uint8_t*)0x7fff001fee32 = t662;
    *(uint8_t*)0x7fff001fee31 = t663;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816d8f04: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xa424904305f763e8;

    // 0x1816d8f1c: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xb4c4ceb64a7508de;

    // 0x1816d8f2d: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xb4c4ceb64a7508dd;

    // 0x1816d8f46: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2907;

    // 0x1816d8f64: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2937;

    // 0x1816d8faf: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v3018;

    // 0x1816d8fdd: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3078;

    // 0x1816d900b: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v3138;

    // 0x1816d9039: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3198;

    // 0x1816d9067: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3258;

    // 0x1816d9095: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3318;

    // 0x1816d90c3: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x88;
    *(uint8_t*)0x7fff001fed0e = 0x5b;
    *(uint8_t*)0x7fff001fed0d = 0xcf;
    *(uint8_t*)0x7fff001fed0c = 0x19;
    *(uint8_t*)0x7fff001fed0b = 0x3f;
    *(uint8_t*)0x7fff001fed0a = 0x3e;
    *(uint8_t*)0x7fff001fed09 = 0x78;
    *(uint64_t*)0x7fff001fed08 = v3378;

    // 0x1816d9121: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3480;

    // 0x1816d91a4: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v3514;

    // 0x1816d91df: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = t664;
    *(uint8_t*)0x7fff001fecfe = t665;
    *(uint8_t*)0x7fff001fecfd = t666;
    *(uint8_t*)0x7fff001fecfc = t667;
    *(uint8_t*)0x7fff001fecfb = t668;
    *(uint8_t*)0x7fff001fecfa = t669;
    *(uint8_t*)0x7fff001fecf9 = t670;
    *(uint64_t*)0x7fff001fecf8 = v3707;

    // 0x1816d9238: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x756d0fd2d9447141;

    // 0x1816d9256: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x187f11f80b4f3185;

    // 0x1816d9269: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x187f11f80b4f3186;

    // 0x1816d9331: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4083;

    // 0x1816d9338: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3840;

    // 0x1816d9342: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v4114;

    // 0x1816d935d: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t671;
    *(uint8_t*)0x7fff001fed2e = t672;
    *(uint8_t*)0x7fff001fed2d = t673;
    *(uint8_t*)0x7fff001fed2c = t674;
    *(uint8_t*)0x7fff001fed2b = t675;
    *(uint8_t*)0x7fff001fed2a = t676;
    *(uint8_t*)0x7fff001fed29 = t677;
    *(uint64_t*)0x7fff001fed28 = v4149;

    // 0x1816d9371: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = t678;
    *(uint8_t*)0x7fff001fecf6 = t679;
    *(uint8_t*)0x7fff001fecf5 = t680;
    *(uint8_t*)0x7fff001fecf4 = t681;
    *(uint8_t*)0x7fff001fecf3 = t682;
    *(uint8_t*)0x7fff001fecf2 = t683;
    *(uint8_t*)0x7fff001fecf1 = t684;
    *(uint64_t*)0x7fff001fecf0 = v3923;

    // 0x1816d93ac: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t685;
    *(uint8_t*)0x7fff001fed36 = t686;
    *(uint8_t*)0x7fff001fed35 = t687;
    *(uint8_t*)0x7fff001fed34 = t688;
    *(uint8_t*)0x7fff001fed33 = t689;
    *(uint8_t*)0x7fff001fed32 = t690;
    *(uint8_t*)0x7fff001fed31 = t691;
    *(uint64_t*)0x7fff001fed30 = v4247;

    // 0x1816d93bc: movzx ecx, dl
    *(bytes<0>*)<sym> = t692;
    *(bytes<0>*)<sym> = t693;

    // 0x1816d93bf: and edi, ecx
    *(bytes<0>*)<sym> = t694;

    // 0x1816d93c4: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t695;
    *(uint8_t*)0x7fff001fed9e = t696;
    *(uint8_t*)0x7fff001fed9d = t697;
    *(uint8_t*)0x7fff001fed9c = t698;
    *(uint8_t*)0x7fff001fed9b = t699;
    *(uint8_t*)0x7fff001fed9a = t700;
    *(uint8_t*)0x7fff001fed99 = t701;
    *(uint64_t*)0x7fff001fed98 = v4274;

    // 0x1816d93fa: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t702;
    *(uint8_t*)0x7fff001fecee = t703;
    *(uint8_t*)0x7fff001feced = t704;
    *(uint8_t*)0x7fff001fecec = t705;
    *(uint8_t*)0x7fff001feceb = t706;
    *(uint8_t*)0x7fff001fecea = t707;
    *(uint8_t*)0x7fff001fece9 = t708;
    *(uint64_t*)0x7fff001fece8 = v4345;

    // 0x1816d941b: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t709;
    *(uint8_t*)0x7fff001fee26 = t710;
    *(uint8_t*)0x7fff001fee25 = t711;
    *(uint8_t*)0x7fff001fee24 = t712;
    *(uint8_t*)0x7fff001fee23 = t713;
    *(uint8_t*)0x7fff001fee22 = t714;
    *(uint8_t*)0x7fff001fee21 = t715;
    *(uint64_t*)0x7fff001fee20 = v4393;

    // 0x1816d9495: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t716;
    *(uint8_t*)0x7fff001fed46 = t717;
    *(uint8_t*)0x7fff001fed45 = t718;
    *(uint8_t*)0x7fff001fed44 = t719;
    *(uint8_t*)0x7fff001fed43 = t720;
    *(uint8_t*)0x7fff001fed42 = t721;
    *(uint8_t*)0x7fff001fed41 = t722;
    *(uint64_t*)0x7fff001fed40 = v4537;

    // 0x1816d94db: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t723;
    *(uint8_t*)0x7fff001fed4e = t724;
    *(uint8_t*)0x7fff001fed4d = t725;
    *(uint8_t*)0x7fff001fed4c = t726;
    *(uint8_t*)0x7fff001fed4b = t727;
    *(uint8_t*)0x7fff001fed4a = t728;
    *(uint8_t*)0x7fff001fed49 = t729;
    *(uint64_t*)0x7fff001fed48 = v4615;

    // 0x1816d94f2: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t730;
    *(uint8_t*)0x7fff001fed86 = t731;
    *(uint8_t*)0x7fff001fed85 = t732;
    *(uint8_t*)0x7fff001fed84 = t733;
    *(uint8_t*)0x7fff001fed83 = t734;
    *(uint8_t*)0x7fff001fed82 = t735;
    *(uint8_t*)0x7fff001fed81 = t736;
    *(uint64_t*)0x7fff001fed80 = v4428;

    // 0x1816d952b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t737;
    *(uint8_t*)0x7fff001fed56 = t738;
    *(uint8_t*)0x7fff001fed55 = t739;
    *(uint8_t*)0x7fff001fed54 = t740;
    *(uint8_t*)0x7fff001fed53 = t741;
    *(uint8_t*)0x7fff001fed52 = t742;
    *(uint8_t*)0x7fff001fed51 = t743;
    *(uint64_t*)0x7fff001fed50 = v4708;

    // 0x1816d9532: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x1816d954f: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4758;

    // 0x1816d958c: mov qword ptr [rbp - 0xd8], r15
    *(uint64_t*)0x7fff001fed58 = v4420;

    // 0x1816d9596: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v4849;

    // 0x1816d95a1: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint64_t*)0x7fff001fed00 = v4862;

    // 0x1816d95ac: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t744;
    *(uint8_t*)0x7fff001fed7e = t745;
    *(uint8_t*)0x7fff001fed7d = t746;
    *(uint8_t*)0x7fff001fed7c = t747;
    *(uint8_t*)0x7fff001fed7b = t748;
    *(uint8_t*)0x7fff001fed7a = t749;
    *(uint8_t*)0x7fff001fed79 = t750;
    *(uint64_t*)0x7fff001fed78 = v4875;

    // 0x1816d95c1: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t751;
    *(uint8_t*)0x7fff001fed66 = t752;
    *(uint8_t*)0x7fff001fed65 = t753;
    *(uint8_t*)0x7fff001fed64 = t754;
    *(uint8_t*)0x7fff001fed63 = t755;
    *(uint8_t*)0x7fff001fed62 = t756;
    *(uint8_t*)0x7fff001fed61 = t757;
    *(uint64_t*)0x7fff001fed60 = v4890;

    // 0x1816d95cf: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t758;
    *(uint8_t*)0x7fff001fedb6 = t759;
    *(uint8_t*)0x7fff001fedb5 = t760;
    *(uint8_t*)0x7fff001fedb4 = t761;
    *(uint8_t*)0x7fff001fedb3 = t762;
    *(uint8_t*)0x7fff001fedb2 = t763;
    *(uint8_t*)0x7fff001fedb1 = t764;
    *(uint64_t*)0x7fff001fedb0 = v4903;

    // 0x1816d95e1: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t765;
    *(uint8_t*)0x7fff001fedbe = t766;
    *(uint8_t*)0x7fff001fedbd = t767;
    *(uint8_t*)0x7fff001fedbc = t768;
    *(uint8_t*)0x7fff001fedbb = t769;
    *(uint8_t*)0x7fff001fedba = t770;
    *(uint8_t*)0x7fff001fedb9 = t771;
    *(uint64_t*)0x7fff001fedb8 = v4918;

    // 0x1816d95ec: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t772;
    *(uint8_t*)0x7fff001fed26 = t773;
    *(uint8_t*)0x7fff001fed25 = t774;
    *(uint8_t*)0x7fff001fed24 = t775;
    *(uint8_t*)0x7fff001fed23 = t776;
    *(uint8_t*)0x7fff001fed22 = t777;
    *(uint8_t*)0x7fff001fed21 = t778;
    *(uint64_t*)0x7fff001fed20 = v4931;

    // 0x1816d9605: mov qword ptr [rcx + rdi], r15
    *(uint8_t*)0x7fff001fece7 = 0xaf;
    *(uint8_t*)0x7fff001fece6 = 0xf6;
    *(uint8_t*)0x7fff001fece5 = 0xd0;
    *(uint8_t*)0x7fff001fece4 = 0x8c;
    *(uint8_t*)0x7fff001fece3 = 0x36;
    *(uint8_t*)0x7fff001fece2 = 0xaf;
    *(uint8_t*)0x7fff001fece1 = 0xd;
    *(uint64_t*)0x7fff001fece0 = v4948;

    // 0x1816d960c: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v4961;

    // 0x1816d961a: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t779;
    *(uint8_t*)0x7fff001fed16 = t780;
    *(uint8_t*)0x7fff001fed15 = t781;
    *(uint8_t*)0x7fff001fed14 = t782;
    *(uint8_t*)0x7fff001fed13 = t783;
    *(uint8_t*)0x7fff001fed12 = t784;
    *(uint8_t*)0x7fff001fed11 = t785;
    *(uint64_t*)0x7fff001fed10 = v4990;

    // 0x1816d9640: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xb4;
    *(uint8_t*)0x7fff001fed1e = 0x16;
    *(uint8_t*)0x7fff001fed1d = 0xe5;
    *(uint8_t*)0x7fff001fed1c = 0xe5;
    *(uint8_t*)0x7fff001fed1b = 0xcd;
    *(uint8_t*)0x7fff001fed1a = 0x98;
    *(uint8_t*)0x7fff001fed19 = 0x69;
    *(uint64_t*)0x7fff001fed18 = v5034;

    // 0x1816d971c: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5281;

    // 0x1816d973b: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v4916;

    // 0x1816d9771: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5dd382e348507673;

    // 0x1816d9798: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v5411;

    // 0x1816d97c3: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v5434;

    // 0x1816d97d9: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5451;

    // 0x1816d97ef: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5468;

    // 0x1816d9808: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5485;

    // 0x1816d9871: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v5511;

    // 0x1816d987c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t786;
    *(uint8_t*)0x7fff001fee1e = t787;
    *(uint8_t*)0x7fff001fee1d = t788;
    *(uint8_t*)0x7fff001fee1c = t789;
    *(uint8_t*)0x7fff001fee1b = t790;
    *(uint8_t*)0x7fff001fee1a = t791;
    *(uint8_t*)0x7fff001fee19 = t792;
    *(uint64_t*)0x7fff001fee18 = v5640;

    // 0x1816d98ad: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5681;

    // 0x1816d98bb: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v5703;

    // 0x1816d9944: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5905;

    // 0x1816d994b: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v5924;

    // 0x1816d996f: movzx eax, dl
    *(bytes<0>*)<sym> = t793;
    *(bytes<0>*)<sym> = t794;

    // 0x1816d99b9: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6082;

    // 0x1816d99d9: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = t795;
    *(uint8_t*)0x7fff001fee46 = t796;
    *(uint8_t*)0x7fff001fee45 = t797;
    *(uint8_t*)0x7fff001fee44 = t798;
    *(uint8_t*)0x7fff001fee43 = t799;
    *(uint8_t*)0x7fff001fee42 = t800;
    *(uint8_t*)0x7fff001fee41 = t801;
    *(uint64_t*)0x7fff001fee40 = v6120;

    // 0x1816d99dd: mov qword ptr [r13 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t802;
    *(uint8_t*)0x7fff001fee4e = t803;
    *(uint8_t*)0x7fff001fee4d = t804;
    *(uint8_t*)0x7fff001fee4c = t805;
    *(uint8_t*)0x7fff001fee4b = t806;
    *(uint8_t*)0x7fff001fee4a = t807;
    *(uint8_t*)0x7fff001fee49 = t808;
    *(uint64_t*)0x7fff001fee48 = v5766;

    // 0x1816d99e1: mov qword ptr [r13 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t809;
    *(uint8_t*)0x7fff001feebe = t810;
    *(uint8_t*)0x7fff001feebd = t811;
    *(uint8_t*)0x7fff001feebc = t812;
    *(uint8_t*)0x7fff001feebb = t813;
    *(uint8_t*)0x7fff001feeba = t814;
    *(uint8_t*)0x7fff001feeb9 = t815;
    *(uint64_t*)0x7fff001feeb8 = v5895;

    // 0x1816d99e5: mov qword ptr [r13 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t816;
    *(uint8_t*)0x7fff001feec6 = t817;
    *(uint8_t*)0x7fff001feec5 = t818;
    *(uint8_t*)0x7fff001feec4 = t819;
    *(uint8_t*)0x7fff001feec3 = t820;
    *(uint8_t*)0x7fff001feec2 = t821;
    *(uint8_t*)0x7fff001feec1 = t822;
    *(uint64_t*)0x7fff001feec0 = v6055;

    // 0x1816d99f4: movzx edx, dl
    *(bytes<0>*)<sym> = t823;
    *(bytes<0>*)<sym> = t824;

    // 0x1816d9a01: mov qword ptr [r13 + 0xb8], r12
    *(uint8_t*)0x7fff001feeff = t825;
    *(uint8_t*)0x7fff001feefe = t826;
    *(uint8_t*)0x7fff001feefd = t827;
    *(uint8_t*)0x7fff001feefc = t828;
    *(uint8_t*)0x7fff001feefb = t829;
    *(uint8_t*)0x7fff001feefa = t830;
    *(uint8_t*)0x7fff001feef9 = t831;
    *(uint64_t*)0x7fff001feef8 = v6197;

    // 0x1816d9a44: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6254;

    // 0x1816d9a85: mov qword ptr [r13 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t832;
    *(uint8_t*)0x7fff001fef36 = t833;
    *(uint8_t*)0x7fff001fef35 = t834;
    *(uint8_t*)0x7fff001fef34 = t835;
    *(uint8_t*)0x7fff001fef33 = t836;
    *(uint8_t*)0x7fff001fef32 = t837;
    *(uint8_t*)0x7fff001fef31 = t838;
    *(uint64_t*)0x7fff001fef30 = v6348;

    // 0x1816d9aa1: mov qword ptr [r13 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t839;
    *(uint8_t*)0x7fff001fef3e = t840;
    *(uint8_t*)0x7fff001fef3d = t841;
    *(uint8_t*)0x7fff001fef3c = t842;
    *(uint8_t*)0x7fff001fef3b = t843;
    *(uint8_t*)0x7fff001fef3a = t844;
    *(uint8_t*)0x7fff001fef39 = t845;
    *(uint64_t*)0x7fff001fef38 = v6383;

    // 0x1816d9abd: mov qword ptr [r13 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t846;
    *(uint8_t*)0x7fff001fef66 = t847;
    *(uint8_t*)0x7fff001fef65 = t848;
    *(uint8_t*)0x7fff001fef64 = t849;
    *(uint8_t*)0x7fff001fef63 = t850;
    *(uint8_t*)0x7fff001fef62 = t851;
    *(uint8_t*)0x7fff001fef61 = t852;
    *(uint64_t*)0x7fff001fef60 = v6418;

    // 0x1816d9ad6: mov qword ptr [r13 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t853;
    *(uint8_t*)0x7fff001fef7e = t854;
    *(uint8_t*)0x7fff001fef7d = t855;
    *(uint8_t*)0x7fff001fef7c = t856;
    *(uint8_t*)0x7fff001fef7b = t857;
    *(uint8_t*)0x7fff001fef7a = t858;
    *(uint8_t*)0x7fff001fef79 = t859;
    *(uint64_t*)0x7fff001fef78 = v6453;

    // 0x1816d9b5f: mov qword ptr [r13 + 0x170], r9
    *(uint64_t*)0x7fff001fefb0 = v6596;

    // 0x1816d9b87: mov qword ptr [r13 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t860;
    *(uint8_t*)0x7fff001fefbe = t861;
    *(uint8_t*)0x7fff001fefbd = t862;
    *(uint8_t*)0x7fff001fefbc = t863;
    *(uint8_t*)0x7fff001fefbb = t864;
    *(uint8_t*)0x7fff001fefba = t865;
    *(uint8_t*)0x7fff001fefb9 = t866;
    *(uint64_t*)0x7fff001fefb8 = v6665;

    // 0x1816d9bd7: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t867;
    *(uint8_t*)0x7fff001fefde = t868;
    *(uint8_t*)0x7fff001fefdd = t869;
    *(uint8_t*)0x7fff001fefdc = t870;
    *(uint8_t*)0x7fff001fefdb = t871;
    *(uint8_t*)0x7fff001fefda = t872;
    *(uint8_t*)0x7fff001fefd9 = t873;
    *(uint64_t*)0x7fff001fefd8 = v6764;

    // 0x1816d9c27: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t874;
    *(uint8_t*)0x7fff001fefe6 = t875;
    *(uint8_t*)0x7fff001fefe5 = t876;
    *(uint8_t*)0x7fff001fefe4 = t877;
    *(uint8_t*)0x7fff001fefe3 = t878;
    *(uint8_t*)0x7fff001fefe2 = t879;
    *(uint8_t*)0x7fff001fefe1 = t880;
    *(uint64_t*)0x7fff001fefe0 = v6844;

    // 0x1816d9c61: mov qword ptr [r13 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v6899;

    // 0x18000fc42: push rsi
    *(uint8_t*)0x7fff001feff7 = t881;
    *(uint8_t*)0x7fff001feff6 = t882;
    *(uint8_t*)0x7fff001feff5 = t883;
    *(uint8_t*)0x7fff001feff4 = t884;
    *(uint8_t*)0x7fff001feff3 = t885;
    *(uint8_t*)0x7fff001feff2 = t886;
    *(uint8_t*)0x7fff001feff1 = t887;
    *(uint64_t*)0x7fff001feff0 = v7116;

    // 0x18000fc43: push rdi
    *(uint8_t*)0x7fff001fefef = t888;
    *(uint8_t*)0x7fff001fefee = t889;
    *(uint8_t*)0x7fff001fefed = t890;
    *(uint8_t*)0x7fff001fefec = t891;
    *(uint8_t*)0x7fff001fefeb = t892;
    *(uint8_t*)0x7fff001fefea = t893;
    *(uint8_t*)0x7fff001fefe9 = t894;
    *(uint64_t*)0x7fff001fefe8 = v7074;

    // 0x18000fc44: push rbx
    *(uint8_t*)0x7fff001fefe7 = t895;
    *(uint8_t*)0x7fff001fefe6 = t896;
    *(uint8_t*)0x7fff001fefe5 = t897;
    *(uint8_t*)0x7fff001fefe4 = t898;
    *(uint8_t*)0x7fff001fefe3 = t899;
    *(uint8_t*)0x7fff001fefe2 = t900;
    *(uint8_t*)0x7fff001fefe1 = t901;
    *(uint64_t*)0x7fff001fefe0 = v7108;

    // 0x18000fce3: test r10, rcx
    *(bytes<0>*)<sym> = t902;

    // 0x18000fd16: cmp r10, rsi
    *(bytes<0>*)<sym> = t903;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t904;
    *(uint8_t*)0x7fff001fee4e = t905;
    *(uint8_t*)0x7fff001fee4d = t906;
    *(uint8_t*)0x7fff001fee4c = t907;
    *(uint8_t*)0x7fff001fee4b = t908;
    *(uint8_t*)0x7fff001fee4a = t909;
    *(uint8_t*)0x7fff001fee49 = t910;
    *(uint64_t*)0x7fff001fee48 = v7388;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t911;
    *(uint8_t*)0x7fff001fee36 = t912;
    *(uint8_t*)0x7fff001fee35 = t913;
    *(uint8_t*)0x7fff001fee34 = t914;
    *(uint8_t*)0x7fff001fee33 = t915;
    *(uint8_t*)0x7fff001fee32 = t916;
    *(uint8_t*)0x7fff001fee31 = t917;
    *(uint64_t*)0x7fff001fee30 = v7383;

    // 0x18039013c: pushfq
    *(uint8_t*)0x7fff001fee2f = t918;
    *(uint8_t*)0x7fff001fee2e = t919;
    *(uint8_t*)0x7fff001fee2d = t920;
    *(uint8_t*)0x7fff001fee2c = t921;
    *(uint8_t*)0x7fff001fee2b = t922;
    *(uint8_t*)0x7fff001fee2a = t923;
    *(uint8_t*)0x7fff001fee29 = t924;
    *(uint64_t*)0x7fff001fee28 = t203;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = t925;
    *(uint8_t*)0x7fff001fee56 = t926;
    *(uint8_t*)0x7fff001fee55 = t927;
    *(uint8_t*)0x7fff001fee54 = t928;
    *(uint8_t*)0x7fff001fee53 = t929;
    *(uint8_t*)0x7fff001fee52 = t930;
    *(uint8_t*)0x7fff001fee51 = t924;
    *(uint64_t*)0x7fff001fee50 = v7446;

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
    *(uint8_t*)0x7fff001fee7f = t931;
    *(uint8_t*)0x7fff001fee7e = t932;
    *(uint8_t*)0x7fff001fee7d = t933;
    *(uint8_t*)0x7fff001fee7c = t934;
    *(uint8_t*)0x7fff001fee7b = t935;
    *(uint8_t*)0x7fff001fee7a = t936;
    *(uint8_t*)0x7fff001fee79 = t937;
    *(uint64_t*)0x7fff001fee78 = v7370;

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
    *(uint8_t*)0x7fff001fee2f = t911;
    *(uint8_t*)0x7fff001fee2e = t912;
    *(uint8_t*)0x7fff001fee2d = t913;
    *(uint8_t*)0x7fff001fee2c = t914;
    *(uint8_t*)0x7fff001fee2b = t915;
    *(uint8_t*)0x7fff001fee2a = t916;
    *(uint8_t*)0x7fff001fee29 = t917;
    *(uint64_t*)0x7fff001fee28 = v7460;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t938;
    *(uint8_t*)0x7fff001fee26 = t939;
    *(uint8_t*)0x7fff001fee25 = t940;
    *(uint8_t*)0x7fff001fee24 = t941;
    *(uint8_t*)0x7fff001fee23 = t942;
    *(uint8_t*)0x7fff001fee22 = t943;
    *(uint8_t*)0x7fff001fee21 = t944;
    *(uint64_t*)0x7fff001fee20 = v7385;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v7571;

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
    *(uint8_t*)0x7fff001feebf = t945;
    *(uint8_t*)0x7fff001feebe = t946;
    *(uint8_t*)0x7fff001feebd = t947;
    *(uint8_t*)0x7fff001feebc = t948;
    *(uint8_t*)0x7fff001feebb = t949;
    *(uint8_t*)0x7fff001feeba = t950;
    *(uint8_t*)0x7fff001feeb9 = t951;
    *(uint64_t*)0x7fff001feeb8 = v7249;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t931;
    *(uint8_t*)0x7fff001feec6 = t932;
    *(uint8_t*)0x7fff001feec5 = t933;
    *(uint8_t*)0x7fff001feec4 = t934;
    *(uint8_t*)0x7fff001feec3 = t935;
    *(uint8_t*)0x7fff001feec2 = t936;
    *(uint8_t*)0x7fff001feec1 = t937;
    *(uint64_t*)0x7fff001feec0 = v7368;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = t952;
    *(uint8_t*)0x7fff001feece = t953;
    *(uint8_t*)0x7fff001feecd = t954;
    *(uint8_t*)0x7fff001feecc = t955;
    *(uint8_t*)0x7fff001feecb = t956;
    *(uint8_t*)0x7fff001feeca = t957;
    *(uint8_t*)0x7fff001feec9 = t958;
    *(uint64_t*)0x7fff001feec8 = v7279;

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
    *(uint8_t*)0x7fff001feee7 = t959;
    *(uint8_t*)0x7fff001feee6 = t960;
    *(uint8_t*)0x7fff001feee5 = t961;
    *(uint8_t*)0x7fff001feee4 = t962;
    *(uint8_t*)0x7fff001feee3 = t963;
    *(uint8_t*)0x7fff001feee2 = t964;
    *(uint8_t*)0x7fff001feee1 = t965;
    *(uint64_t*)0x7fff001feee0 = v7096;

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
    *(uint8_t*)0x7fff001feeff = t966;
    *(uint8_t*)0x7fff001feefe = t967;
    *(uint8_t*)0x7fff001feefd = t968;
    *(uint8_t*)0x7fff001feefc = t969;
    *(uint8_t*)0x7fff001feefb = t970;
    *(uint8_t*)0x7fff001feefa = t971;
    *(uint8_t*)0x7fff001feef9 = t972;
    *(uint64_t*)0x7fff001feef8 = v7100;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t911;
    *(uint8_t*)0x7fff001fee36 = t912;
    *(uint8_t*)0x7fff001fee35 = t913;
    *(uint8_t*)0x7fff001fee34 = t914;
    *(uint8_t*)0x7fff001fee33 = t915;
    *(uint8_t*)0x7fff001fee32 = t916;
    *(uint8_t*)0x7fff001fee31 = t917;
    *(uint64_t*)0x7fff001fee30 = v7587;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7735;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t911;
    *(uint8_t*)0x7fff001fef0e = t912;
    *(uint8_t*)0x7fff001fef0d = t913;
    *(uint8_t*)0x7fff001fef0c = t914;
    *(uint8_t*)0x7fff001fef0b = t915;
    *(uint8_t*)0x7fff001fef0a = t916;
    *(uint8_t*)0x7fff001fef09 = t917;
    *(uint64_t*)0x7fff001fef08 = v7328;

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
    *(uint8_t*)0x7fff001fef37 = t973;
    *(uint8_t*)0x7fff001fef36 = t974;
    *(uint8_t*)0x7fff001fef35 = t975;
    *(uint8_t*)0x7fff001fef34 = t976;
    *(uint8_t*)0x7fff001fef33 = t977;
    *(uint8_t*)0x7fff001fef32 = t978;
    *(uint8_t*)0x7fff001fef31 = t979;
    *(uint64_t*)0x7fff001fef30 = v7584;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = t980;
    *(uint8_t*)0x7fff001fef3e = t981;
    *(uint8_t*)0x7fff001fef3d = t982;
    *(uint8_t*)0x7fff001fef3c = t983;
    *(uint8_t*)0x7fff001fef3b = t984;
    *(uint8_t*)0x7fff001fef3a = t985;
    *(uint8_t*)0x7fff001fef39 = t986;
    *(uint64_t*)0x7fff001fef38 = v7110;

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
    *(uint8_t*)0x7fff001fef67 = t987;
    *(uint8_t*)0x7fff001fef66 = t988;
    *(uint8_t*)0x7fff001fef65 = t989;
    *(uint8_t*)0x7fff001fef64 = t990;
    *(uint8_t*)0x7fff001fef63 = t991;
    *(uint8_t*)0x7fff001fef62 = t992;
    *(uint8_t*)0x7fff001fef61 = t993;
    *(uint64_t*)0x7fff001fef60 = v7391;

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
    *(uint8_t*)0x7fff001fef7f = t994;
    *(uint8_t*)0x7fff001fef7e = t995;
    *(uint8_t*)0x7fff001fef7d = t996;
    *(uint8_t*)0x7fff001fef7c = t997;
    *(uint8_t*)0x7fff001fef7b = t998;
    *(uint8_t*)0x7fff001fef7a = t999;
    *(uint8_t*)0x7fff001fef79 = t1000;
    *(uint64_t*)0x7fff001fef78 = v7120;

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
    *(uint8_t*)0x7fff001fefb7 = t911;
    *(uint8_t*)0x7fff001fefb6 = t912;
    *(uint8_t*)0x7fff001fefb5 = t913;
    *(uint8_t*)0x7fff001fefb4 = t914;
    *(uint8_t*)0x7fff001fefb3 = t915;
    *(uint8_t*)0x7fff001fefb2 = t916;
    *(uint8_t*)0x7fff001fefb1 = t917;
    *(uint64_t*)0x7fff001fefb0 = v7748;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t1001;
    *(uint8_t*)0x7fff001fefbe = t1002;
    *(uint8_t*)0x7fff001fefbd = t1003;
    *(uint8_t*)0x7fff001fefbc = t1004;
    *(uint8_t*)0x7fff001fefbb = t1005;
    *(uint8_t*)0x7fff001fefba = t1006;
    *(uint8_t*)0x7fff001fefb9 = t1007;
    *(uint64_t*)0x7fff001fefb8 = v7130;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = t1008;
    *(uint8_t*)0x7fff001fefd6 = t1009;
    *(uint8_t*)0x7fff001fefd5 = t1010;
    *(uint8_t*)0x7fff001fefd4 = t1011;
    *(uint8_t*)0x7fff001fefd3 = t1012;
    *(uint8_t*)0x7fff001fefd2 = t1013;
    *(uint8_t*)0x7fff001fefd1 = t1014;
    *(uint64_t*)0x7fff001fefd0 = v7380;

    // 0x1803c3d3c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8014;

    // 0x18155a16a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8047;

    // 0x18155a178: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8066;

    // 0x18155a18d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8081;

    // 0x180dec3cd: push rbp
    *(uint8_t*)0x7fff001fee37 = t1001;
    *(uint8_t*)0x7fff001fee36 = t1002;
    *(uint8_t*)0x7fff001fee35 = t1003;
    *(uint8_t*)0x7fff001fee34 = t1004;
    *(uint8_t*)0x7fff001fee33 = t1005;
    *(uint8_t*)0x7fff001fee32 = t1006;
    *(uint8_t*)0x7fff001fee31 = t1007;
    *(uint64_t*)0x7fff001fee30 = v7130;

    // 0x180dec3dc: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xa6;
    *(uint8_t*)0x7fff001fed8e = 0x50;
    *(uint8_t*)0x7fff001fed8d = 0xae;
    *(uint8_t*)0x7fff001fed8c = 0xc3;
    *(uint8_t*)0x7fff001fed8b = 0xbf;
    *(uint8_t*)0x7fff001fed8a = 0x64;
    *(uint8_t*)0x7fff001fed89 = 0x26;
    *(uint64_t*)0x7fff001fed88 = v8142;

    // 0x180dec3e8: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t1015;
    *(uint8_t*)0x7fff001fedce = t1016;
    *(uint8_t*)0x7fff001fedcd = t1017;
    *(uint8_t*)0x7fff001fedcc = t1018;
    *(uint8_t*)0x7fff001fedcb = t1019;
    *(uint8_t*)0x7fff001fedca = t1020;
    *(uint8_t*)0x7fff001fedc9 = t1021;
    *(uint64_t*)0x7fff001fedc8 = v8155;

    // 0x180dec3f1: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x7f;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xb6;
    *(uint64_t*)0x7fff001fed48 = v8168;

    // 0x180dec43c: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x81858ad0f0e221b;

    // 0x180dec43f: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180dec44d: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x81858ad0f0e221c;

    // 0x180dec462: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x322b0e738978c402;

    // 0x180dec46e: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t1022;
    *(uint8_t*)0x7fff001fedf6 = t1023;
    *(uint8_t*)0x7fff001fedf5 = t1024;
    *(uint8_t*)0x7fff001fedf4 = t1025;
    *(uint8_t*)0x7fff001fedf3 = t1026;
    *(uint8_t*)0x7fff001fedf2 = t1027;
    *(uint8_t*)0x7fff001fedf1 = t1028;
    *(uint64_t*)0x7fff001fedf0 = v8273;

    // 0x180dec47c: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x322b0e738978c401;

    // 0x180dec499: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t931;
    *(uint8_t*)0x7fff001fedc6 = t932;
    *(uint8_t*)0x7fff001fedc5 = t933;
    *(uint8_t*)0x7fff001fedc4 = t934;
    *(uint8_t*)0x7fff001fedc3 = t935;
    *(uint8_t*)0x7fff001fedc2 = t936;
    *(uint8_t*)0x7fff001fedc1 = t937;
    *(uint64_t*)0x7fff001fedc0 = v8323;

    // 0x180dec4a5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t1029;
    *(uint8_t*)0x7fff001fedee = t1030;
    *(uint8_t*)0x7fff001feded = t1031;
    *(uint8_t*)0x7fff001fedec = t1032;
    *(uint8_t*)0x7fff001fedeb = t1033;
    *(uint8_t*)0x7fff001fedea = t1034;
    *(uint8_t*)0x7fff001fede9 = t1035;
    *(uint64_t*)0x7fff001fede8 = v8336;

    // 0x180dec4b9: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t911;
    *(uint8_t*)0x7fff001fee1e = t912;
    *(uint8_t*)0x7fff001fee1d = t913;
    *(uint8_t*)0x7fff001fee1c = t914;
    *(uint8_t*)0x7fff001fee1b = t915;
    *(uint8_t*)0x7fff001fee1a = t916;
    *(uint8_t*)0x7fff001fee19 = t917;
    *(uint64_t*)0x7fff001fee18 = v8351;

    // 0x180dec4c5: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t1036;
    *(uint8_t*)0x7fff001fedd6 = t1037;
    *(uint8_t*)0x7fff001fedd5 = t1038;
    *(uint8_t*)0x7fff001fedd4 = t1039;
    *(uint8_t*)0x7fff001fedd3 = t1040;
    *(uint8_t*)0x7fff001fedd2 = t1041;
    *(uint8_t*)0x7fff001fedd1 = t1042;
    *(uint64_t*)0x7fff001fedd0 = v8364;

    // 0x180dec4d9: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t1043;
    *(uint8_t*)0x7fff001fed9e = t1044;
    *(uint8_t*)0x7fff001fed9d = t1045;
    *(uint8_t*)0x7fff001fed9c = t1046;
    *(uint8_t*)0x7fff001fed9b = t1047;
    *(uint8_t*)0x7fff001fed9a = t1048;
    *(uint8_t*)0x7fff001fed99 = t1049;
    *(uint64_t*)0x7fff001fed98 = v8379;

    // 0x180dec4e8: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x8;
    *(uint8_t*)0x7fff001fede6 = 0x3;
    *(uint8_t*)0x7fff001fede5 = 0xc9;
    *(uint8_t*)0x7fff001fede4 = 0xbc;
    *(uint64_t*)0x7fff001fede0 = v8392;

    // 0x180dec4ff: mov r8d, eax
    *(bytes<0>*)<sym> = t1050;

    // 0x180dec502: and r8d, ebx
    *(bytes<0>*)<sym> = t1051;

    // 0x180dec505: lea ecx, [rax + 8]
    *(bytes<0>*)<sym> = t1052;

    // 0x180dec508: and ecx, ebx
    *(bytes<0>*)<sym> = t1053;

    // 0x180dec50d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t1054;
    *(uint8_t*)0x7fff001fee06 = t1055;
    *(uint8_t*)0x7fff001fee05 = t1056;
    *(uint8_t*)0x7fff001fee04 = t1057;
    *(uint8_t*)0x7fff001fee03 = t1058;
    *(uint8_t*)0x7fff001fee02 = t1059;
    *(uint8_t*)0x7fff001fee01 = t1060;
    *(uint64_t*)0x7fff001fee00 = v8407;

    // 0x180dec515: mov r11d, r9d
    *(bytes<0>*)<sym> = t1061;

    // 0x180dec518: and r11d, ebx
    *(bytes<0>*)<sym> = t1062;

    // 0x180dec51b: cmp ecx, r8d
    *(bytes<0>*)<sym> = t1063;

    // 0x180dec51e: adc r9d, 0
    *(bytes<0>*)<sym> = t1064;

    // 0x180dec522: and ebx, r9d
    *(bytes<0>*)<sym> = t1065;

    // 0x180dec533: cmp ebx, r11d
    *(bytes<0>*)<sym> = t1066;

    // 0x180dec536: adc r8d, 0
    *(bytes<0>*)<sym> = t1067;

    // 0x180dec54e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t1068;
    *(uint8_t*)0x7fff001fee0e = t1069;
    *(uint8_t*)0x7fff001fee0d = t1070;
    *(uint8_t*)0x7fff001fee0c = t1071;
    *(uint8_t*)0x7fff001fee0b = t1072;
    *(uint8_t*)0x7fff001fee0a = t1073;
    *(uint8_t*)0x7fff001fee09 = t1074;
    *(uint64_t*)0x7fff001fee08 = v8545;

    // 0x180dec57e: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t1075;
    *(uint8_t*)0x7fff001fee16 = t1076;
    *(uint8_t*)0x7fff001fee15 = t1077;
    *(uint8_t*)0x7fff001fee14 = t1078;
    *(uint8_t*)0x7fff001fee13 = t1079;
    *(uint8_t*)0x7fff001fee12 = t1080;
    *(uint8_t*)0x7fff001fee11 = t1081;
    *(uint64_t*)0x7fff001fee10 = v8611;

    // 0x180dec67d: cmp r11, rcx
    *(bytes<0>*)<sym> = t1082;

    // 0x180dec683: and eax, ebx
    *(bytes<0>*)<sym> = t1083;

    // 0x180dec6f4: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t1084;
    *(uint8_t*)0x7fff001fed6e = t1085;
    *(uint8_t*)0x7fff001fed6d = t1086;
    *(uint8_t*)0x7fff001fed6c = t1087;
    *(uint8_t*)0x7fff001fed6b = t1088;
    *(uint8_t*)0x7fff001fed6a = t1089;
    *(uint8_t*)0x7fff001fed69 = t1090;
    *(uint64_t*)0x7fff001fed68 = v9053;

    // 0x180dec737: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t1091;
    *(uint8_t*)0x7fff001fed76 = t1092;
    *(uint8_t*)0x7fff001fed75 = t1093;
    *(uint8_t*)0x7fff001fed74 = t1094;
    *(uint8_t*)0x7fff001fed73 = t1095;
    *(uint8_t*)0x7fff001fed72 = t1096;
    *(uint8_t*)0x7fff001fed71 = t1097;
    *(uint64_t*)0x7fff001fed70 = v9133;

    // 0x180dec744: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x74;

    // 0x180dec74c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9166;

    // 0x180dec7b6: movzx ecx, dil
    *(bytes<0>*)<sym> = t1098;
    *(bytes<0>*)<sym> = t1099;

    // 0x180dec7ba: and r9d, ecx
    *(bytes<0>*)<sym> = t1100;

    // 0x180dec7c0: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t1101;
    *(uint8_t*)0x7fff001feda6 = t1102;
    *(uint8_t*)0x7fff001feda5 = t1103;
    *(uint8_t*)0x7fff001feda4 = t1104;
    *(uint8_t*)0x7fff001feda3 = t1105;
    *(uint8_t*)0x7fff001feda2 = t1106;
    *(uint8_t*)0x7fff001feda1 = t1107;
    *(uint64_t*)0x7fff001feda0 = v9292;

    // 0x180dec8cc: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9614;

    // 0x180dec8d7: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t1108;
    *(uint8_t*)0x7fff001fed56 = t1109;
    *(uint8_t*)0x7fff001fed55 = t1110;
    *(uint8_t*)0x7fff001fed54 = t1111;
    *(uint8_t*)0x7fff001fed53 = t1112;
    *(uint8_t*)0x7fff001fed52 = t1113;
    *(uint8_t*)0x7fff001fed51 = t1114;
    *(uint64_t*)0x7fff001fed50 = v9631;

    // 0x180dec8ee: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t911;
    *(uint8_t*)0x7fff001fedde = t912;
    *(uint8_t*)0x7fff001feddd = t913;
    *(uint8_t*)0x7fff001feddc = t914;
    *(uint8_t*)0x7fff001feddb = t915;
    *(uint8_t*)0x7fff001fedda = t916;
    *(uint8_t*)0x7fff001fedd9 = t917;
    *(uint64_t*)0x7fff001fedd8 = v8377;

    // 0x180dec923: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t1115;
    *(uint8_t*)0x7fff001fed5e = t1116;
    *(uint8_t*)0x7fff001fed5d = t1117;
    *(uint8_t*)0x7fff001fed5c = t1118;
    *(uint8_t*)0x7fff001fed5b = t1119;
    *(uint8_t*)0x7fff001fed5a = t1120;
    *(uint8_t*)0x7fff001fed59 = t1121;
    *(uint64_t*)0x7fff001fed58 = v9729;

    // 0x180dec933: movzx ecx, bl
    *(bytes<0>*)<sym> = t1122;
    *(bytes<0>*)<sym> = t1123;

    // 0x180dec936: and edi, ecx
    *(bytes<0>*)<sym> = t1124;

    // 0x180dec93b: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t1125;
    *(uint8_t*)0x7fff001fedbe = t1126;
    *(uint8_t*)0x7fff001fedbd = t1127;
    *(uint8_t*)0x7fff001fedbc = t1128;
    *(uint8_t*)0x7fff001fedbb = t1129;
    *(uint8_t*)0x7fff001fedba = t1130;
    *(uint8_t*)0x7fff001fedb9 = t1131;
    *(uint64_t*)0x7fff001fedb8 = v9756;

    // 0x180dec98f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc38ca617762ad97c;

    // 0x180dec995: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x81;
    *(uint8_t*)0x7fff001fedae = 0x83;
    *(uint8_t*)0x7fff001fedad = 0xb6;
    *(uint8_t*)0x7fff001fedac = 0xe2;
    *(uint8_t*)0x7fff001fedab = 0xad;
    *(uint8_t*)0x7fff001fedaa = 0x68;
    *(uint8_t*)0x7fff001feda9 = 0x1a;
    *(uint64_t*)0x7fff001feda8 = v8181;

    // 0x180deca65: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v10105;

    // 0x180deca7e: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v8010;

    // 0x180decab9: cmp r13, rcx
    *(bytes<0>*)<sym> = t1132;

    // 0x180decaf5: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t1133;
    *(uint8_t*)0x7fff001fee1e = t1134;
    *(uint8_t*)0x7fff001fee1d = t1135;
    *(uint8_t*)0x7fff001fee1c = t1136;
    *(uint8_t*)0x7fff001fee1b = t1137;
    *(uint8_t*)0x7fff001fee1a = t1138;
    *(uint8_t*)0x7fff001fee19 = t1139;
    *(uint64_t*)0x7fff001fee18 = v10286;

    // 0x180decb33: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t1140;
    *(uint8_t*)0x7fff001fed7e = t1141;
    *(uint8_t*)0x7fff001fed7d = t1142;
    *(uint8_t*)0x7fff001fed7c = t1143;
    *(uint8_t*)0x7fff001fed7b = t1144;
    *(uint8_t*)0x7fff001fed7a = t1145;
    *(uint8_t*)0x7fff001fed79 = t1146;
    *(uint64_t*)0x7fff001fed78 = v10378;

    // 0x180decb5d: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10268;

    // 0x180decb93: movzx ecx, bl
    *(bytes<0>*)<sym> = t1147;
    *(bytes<0>*)<sym> = t1148;

    // 0x180decba3: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t1149;
    *(uint8_t*)0x7fff001fedce = t1150;
    *(uint8_t*)0x7fff001fedcd = t1151;
    *(uint8_t*)0x7fff001fedcc = t1152;
    *(uint8_t*)0x7fff001fedcb = t1153;
    *(uint8_t*)0x7fff001fedca = t1154;
    *(uint8_t*)0x7fff001fedc9 = t1155;
    *(uint64_t*)0x7fff001fedc8 = v10515;

    // 0x180decbe0: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10606;

    // 0x180decbee: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t1156;
    *(uint8_t*)0x7fff001fedd6 = t1157;
    *(uint8_t*)0x7fff001fedd5 = t1158;
    *(uint8_t*)0x7fff001fedd4 = t1159;
    *(uint8_t*)0x7fff001fedd3 = t1160;
    *(uint8_t*)0x7fff001fedd2 = t1161;
    *(uint8_t*)0x7fff001fedd1 = t1162;
    *(uint64_t*)0x7fff001fedd0 = v10636;

    // 0x180decc25: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t1163;
    *(uint8_t*)0x7fff001fedc6 = t1164;
    *(uint8_t*)0x7fff001fedc5 = t1165;
    *(uint8_t*)0x7fff001fedc4 = t1166;
    *(uint8_t*)0x7fff001fedc3 = t1167;
    *(uint8_t*)0x7fff001fedc2 = t1168;
    *(uint8_t*)0x7fff001fedc1 = t1169;
    *(uint64_t*)0x7fff001fedc0 = v10697;

    // 0x180decc3d: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t1170;
    *(uint8_t*)0x7fff001fedee = t1171;
    *(uint8_t*)0x7fff001feded = t1172;
    *(uint8_t*)0x7fff001fedec = t1173;
    *(uint8_t*)0x7fff001fedeb = t1174;
    *(uint8_t*)0x7fff001fedea = t1175;
    *(uint8_t*)0x7fff001fede9 = t1176;
    *(uint64_t*)0x7fff001fede8 = v10744;

    // 0x180decc53: mov r12d, r11d
    *(bytes<0>*)<sym> = t1177;

    // 0x180decc56: and r12d, 0x1fff
    *(bytes<0>*)<sym> = t1178;

    // 0x180decc5d: shl r12d, 6
    *(bytes<0>*)<sym> = t1179;

    // 0x180decc61: shl r11d, 6
    *(bytes<0>*)<sym> = t1180;

    // 0x180decc65: and r11d, 0x3f80000
    *(bytes<0>*)<sym> = t1181;

    // 0x180decc6c: or r11d, r12d
    *(bytes<0>*)<sym> = t1182;

    // 0x180decc6f: lea r9d, [r11 + rax]
    *(bytes<0>*)<sym> = t1183;

    // 0x180decc73: and eax, r11d
    *(bytes<0>*)<sym> = t1184;

    // 0x180decc79: sub r9d, eax
    *(bytes<0>*)<sym> = t1185;

    // 0x180decc82: and ecx, r13d
    *(bytes<0>*)<sym> = t1186;

    // 0x180decc85: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = t1187;
    *(uint8_t*)0x7fff001fede2 = t1188;
    *(uint8_t*)0x7fff001fede1 = t1189;
    *(uint32_t*)0x7fff001fede0 = v10843;

    // 0x180decc88: and r9d, r13d
    *(bytes<0>*)<sym> = t1190;

    // 0x180decc8b: and edi, 0x3ffffff
    *(bytes<0>*)<sym> = t1191;

    // 0x180decca6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t1192;
    *(uint8_t*)0x7fff001fedfe = t1193;
    *(uint8_t*)0x7fff001fedfd = t1194;
    *(uint8_t*)0x7fff001fedfc = t1195;
    *(uint8_t*)0x7fff001fedfb = t1196;
    *(uint8_t*)0x7fff001fedfa = t1197;
    *(uint8_t*)0x7fff001fedf9 = t1198;
    *(uint64_t*)0x7fff001fedf8 = v10887;

    // 0x180decccb: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t1199;
    *(uint8_t*)0x7fff001fee16 = t1200;
    *(uint8_t*)0x7fff001fee15 = t1201;
    *(uint8_t*)0x7fff001fee14 = t1202;
    *(uint8_t*)0x7fff001fee13 = t1203;
    *(uint8_t*)0x7fff001fee12 = t1204;
    *(uint8_t*)0x7fff001fee11 = t1205;
    *(uint64_t*)0x7fff001fee10 = v10933;

    // 0x180deccda: mov edx, ebx
    *(bytes<0>*)<sym> = t1206;

    // 0x180deccdc: and edx, eax
    *(bytes<0>*)<sym> = t1207;

    // 0x180deccde: add edx, edx
    *(bytes<0>*)<sym> = t1208;

    // 0x180decce0: lea ecx, [rbx + rax]
    *(bytes<0>*)<sym> = t1209;

    // 0x180decce3: and ecx, r13d
    *(bytes<0>*)<sym> = t1210;

    // 0x180decce6: neg edx
    *(bytes<0>*)<sym> = t1211;

    // 0x180decce8: add edx, ebx
    *(bytes<0>*)<sym> = t1212;

    // 0x180deccea: add edx, 0x3e690e
    *(bytes<0>*)<sym> = t1213;

    // 0x180deccf0: and edx, r13d
    *(bytes<0>*)<sym> = t1214;

    // 0x180deccfe: and ebx, 0x3ad0aac
    *(bytes<0>*)<sym> = t1215;

    // 0x180decd07: cmp ecx, eax
    *(bytes<0>*)<sym> = t1216;

    // 0x180decd0d: mov dword ptr [rbp - 0x30], r15d
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = t1217;

    // 0x180decd13: cmp edx, ecx
    *(bytes<0>*)<sym> = t1218;

    // 0x180decd18: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = t1219;

    // 0x180decd1b: add r8d, r15d
    *(bytes<0>*)<sym> = t1220;

    // 0x180decd23: add ecx, r8d
    *(bytes<0>*)<sym> = t1221;

    // 0x180decd29: and r15d, r13d
    *(bytes<0>*)<sym> = t1222;

    // 0x180decd2c: mov dword ptr [rbp - 0x28], r15d
    *(uint8_t*)0x7fff001fee0b = t1223;
    *(uint8_t*)0x7fff001fee0a = t1224;
    *(uint8_t*)0x7fff001fee09 = t1225;
    *(uint32_t*)0x7fff001fee08 = v11122;

    // 0x180decd30: sub ecx, ebx
    *(bytes<0>*)<sym> = t1226;

    // 0x180decd32: sub ecx, eax
    *(bytes<0>*)<sym> = t1227;

    // 0x180decd34: and r13d, ecx
    *(bytes<0>*)<sym> = t1228;

    // 0x180decd3e: imul ecx, edi, 0x6bd
    *(bytes<0>*)<sym> = t1229;

    // 0x180decd44: imul edi, r9d, 0x341f75b
    *(bytes<0>*)<sym> = t1230;

    // 0x180decd4b: add ecx, edi
    *(bytes<0>*)<sym> = t1231;

    // 0x180decd51: add esi, ecx
    *(bytes<0>*)<sym> = t1232;

    // 0x180decd57: add r14d, esi
    *(bytes<0>*)<sym> = t1233;

    // 0x180decd60: cmp qword ptr [rbp - 0x38], r15
    *(bytes<0>*)<sym> = t1234;

    // 0x180decd72: shl esi, 6
    *(bytes<0>*)<sym> = t1235;

    // 0x180decd75: mov edi, eax
    *(bytes<0>*)<sym> = t1177;

    // 0x180decd77: shr edi, 0x14
    *(bytes<0>*)<sym> = t1236;

    // 0x180decd7a: and edi, 0x3f
    *(bytes<0>*)<sym> = t1237;

    // 0x180decd7d: or edi, esi
    *(bytes<0>*)<sym> = t1238;

    // 0x180decd8a: cmp r11d, r12d
    *(bytes<0>*)<sym> = t1239;

    // 0x180decd8d: adc edi, 0
    *(bytes<0>*)<sym> = t1240;

    // 0x180decd90: mov esi, eax
    *(bytes<0>*)<sym> = t1241;

    // 0x180decd92: and esi, edi
    *(bytes<0>*)<sym> = t1242;

    // 0x180decd98: cmp r12d, r9d
    *(bytes<0>*)<sym> = t1243;

    // 0x180decd9f: cmp r12d, r11d
    *(bytes<0>*)<sym> = t1244;

    // 0x180decda6: add eax, edi
    *(bytes<0>*)<sym> = t1245;

    // 0x180decda8: sub eax, esi
    *(bytes<0>*)<sym> = t1246;

    // 0x180decdaa: imul esi, eax, 0x455465
    *(bytes<0>*)<sym> = t1247;

    // 0x180decdb0: add esi, r14d
    *(bytes<0>*)<sym> = t1248;

    // 0x180decdb3: cmp r10, r15
    *(bytes<0>*)<sym> = t1249;

    // 0x180decdb6: adc ecx, esi
    *(bytes<0>*)<sym> = t1250;

    // 0x180decdba: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t1251;

    // 0x180decdc5: and edi, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t1252;

    // 0x180decdd3: cmp r8d, eax
    *(bytes<0>*)<sym> = t1253;

    // 0x180decdda: or esi, edi
    *(bytes<0>*)<sym> = t1254;

    // 0x180decde0: lea edi, [r10 + rcx*2]
    *(bytes<0>*)<sym> = t1255;

    // 0x180decde4: and edi, 0x8dd
    *(bytes<0>*)<sym> = t1256;

    // 0x180decdec: cmp r13d, r8d
    *(bytes<0>*)<sym> = t1257;

    // 0x180decdf2: mov r9d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t1219;

    // 0x180decdf6: or ebx, r9d
    *(bytes<0>*)<sym> = t1258;

    // 0x180decdf9: neg ebx
    *(bytes<0>*)<sym> = t1259;

    // 0x180decdfe: test ebx, 0x3ffffff
    *(bytes<0>*)<sym> = t1260;

    // 0x180dece08: and r8d, r9d
    *(bytes<0>*)<sym> = t1261;

    // 0x180dece0b: or r8d, eax
    *(bytes<0>*)<sym> = t1262;

    // 0x180dece0e: add r8d, edi
    *(bytes<0>*)<sym> = t1263;

    // 0x180dece11: add esi, ecx
    *(bytes<0>*)<sym> = t1264;

    // 0x180dece13: sub esi, r8d
    *(bytes<0>*)<sym> = t1265;

    // 0x180dece23: add esi, 0x46e
    *(bytes<0>*)<sym> = t1266;

    // 0x180dece54: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t1267;
    *(uint8_t*)0x7fff001fee46 = t1268;
    *(uint8_t*)0x7fff001fee45 = t1269;
    *(uint8_t*)0x7fff001fee44 = t1270;
    *(uint8_t*)0x7fff001fee43 = t1271;
    *(uint8_t*)0x7fff001fee42 = t1272;
    *(uint8_t*)0x7fff001fee41 = t1273;
    *(uint64_t*)0x7fff001fee40 = v11634;

    // 0x180dece5c: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t1274;
    *(uint8_t*)0x7fff001fee4e = t1275;
    *(uint8_t*)0x7fff001fee4d = t1276;
    *(uint8_t*)0x7fff001fee4c = t1277;
    *(uint8_t*)0x7fff001fee4b = t1278;
    *(uint8_t*)0x7fff001fee4a = t1279;
    *(uint8_t*)0x7fff001fee49 = t1280;
    *(uint64_t*)0x7fff001fee48 = v11647;

    // 0x180dece65: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t1281;
    *(uint8_t*)0x7fff001feebe = t1282;
    *(uint8_t*)0x7fff001feebd = t1283;
    *(uint8_t*)0x7fff001feebc = t1284;
    *(uint8_t*)0x7fff001feebb = t1285;
    *(uint8_t*)0x7fff001feeba = t1286;
    *(uint8_t*)0x7fff001feeb9 = t1287;
    *(uint64_t*)0x7fff001feeb8 = v11660;

    // 0x180dece6e: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t1288;
    *(uint8_t*)0x7fff001feec6 = t1289;
    *(uint8_t*)0x7fff001feec5 = t1290;
    *(uint8_t*)0x7fff001feec4 = t1291;
    *(uint8_t*)0x7fff001feec3 = t1292;
    *(uint8_t*)0x7fff001feec2 = t1293;
    *(uint8_t*)0x7fff001feec1 = t1294;
    *(uint64_t*)0x7fff001feec0 = v11673;

    // 0x180dece7a: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t1295;
    *(uint8_t*)0x7fff001feee6 = t1296;
    *(uint8_t*)0x7fff001feee5 = t1297;
    *(uint8_t*)0x7fff001feee4 = t1298;
    *(uint8_t*)0x7fff001feee3 = t1299;
    *(uint8_t*)0x7fff001feee2 = t1300;
    *(uint8_t*)0x7fff001feee1 = t1301;
    *(uint64_t*)0x7fff001feee0 = v11686;

    // 0x180dece89: movzx eax, al
    *(bytes<0>*)<sym> = t1302;
    *(bytes<0>*)<sym> = t1303;

    // 0x180decea1: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1304;
    *(uint8_t*)0x7fff001fefb6 = t1305;
    *(uint8_t*)0x7fff001fefb5 = t1306;
    *(uint8_t*)0x7fff001fefb4 = t1307;
    *(uint8_t*)0x7fff001fefb3 = t1308;
    *(uint8_t*)0x7fff001fefb2 = t1309;
    *(uint8_t*)0x7fff001fefb1 = t1310;
    *(uint64_t*)0x7fff001fefb0 = v11742;

    // 0x180decec7: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x36;
    *(uint8_t*)0x7fff001fefde = 0xab;
    *(uint8_t*)0x7fff001fefdd = 0x6c;
    *(uint8_t*)0x7fff001fefdc = 0xfa;
    *(uint8_t*)0x7fff001fefdb = 0xe2;
    *(uint8_t*)0x7fff001fefda = 0x83;
    *(uint8_t*)0x7fff001fefd9 = 0x61;
    *(uint64_t*)0x7fff001fefd8 = v11772;

    // 0x180decf06: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x80;
    *(uint8_t*)0x7fff001fefe2 = 0x3a;
    *(uint8_t*)0x7fff001fefe1 = 0x56;
    *(uint64_t*)0x7fff001fefe0 = v11827;

    // 0x1803b252c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x25;
    *(uint64_t*)0x7fff001fee38 = 0x1803b2531;

    // 0x1803b2539: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x25;
    *(uint64_t*)0x7fff001feff8 = 0x1803b253b;

    // 0x46ef5a15583e690e: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1311;
    *(uint8_t*)0x46ef5a15583e690e = t1311;

    // 0x46ef5a15583e6910: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1312;
    *(uint8_t*)0x46ef5a15583e690e = t1312;

    // 0x46ef5a15583e6912: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1313;
    *(uint8_t*)0x46ef5a15583e690e = t1313;

    // 0x46ef5a15583e6914: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1314;
    *(uint8_t*)0x46ef5a15583e690e = t1314;

    // 0x46ef5a15583e6916: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1315;
    *(uint8_t*)0x46ef5a15583e690e = t1315;

    // 0x46ef5a15583e6918: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1316;
    *(uint8_t*)0x46ef5a15583e690e = t1316;

    // 0x46ef5a15583e691a: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1317;
    *(uint8_t*)0x46ef5a15583e690e = t1317;

    // 0x46ef5a15583e691c: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1318;
    *(uint8_t*)0x46ef5a15583e690e = t1318;

    // 0x46ef5a15583e691e: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1319;
    *(uint8_t*)0x46ef5a15583e690e = t1319;

    // 0x46ef5a15583e6920: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1320;
    *(uint8_t*)0x46ef5a15583e690e = t1320;

    // 0x46ef5a15583e6922: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1321;
    *(uint8_t*)0x46ef5a15583e690e = t1321;

    // 0x46ef5a15583e6924: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1322;
    *(uint8_t*)0x46ef5a15583e690e = t1322;

    // 0x46ef5a15583e6926: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1323;
    *(uint8_t*)0x46ef5a15583e690e = t1323;

    // 0x46ef5a15583e6928: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1324;
    *(uint8_t*)0x46ef5a15583e690e = t1324;

    // 0x46ef5a15583e692a: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1325;
    *(uint8_t*)0x46ef5a15583e690e = t1325;

    // 0x46ef5a15583e692c: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1326;
    *(uint8_t*)0x46ef5a15583e690e = t1326;

    // 0x46ef5a15583e692e: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1327;
    *(uint8_t*)0x46ef5a15583e690e = t1327;

    // 0x46ef5a15583e6930: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1328;
    *(uint8_t*)0x46ef5a15583e690e = t1328;

    // 0x46ef5a15583e6932: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1329;
    *(uint8_t*)0x46ef5a15583e690e = t1329;

    // 0x46ef5a15583e6934: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1330;
    *(uint8_t*)0x46ef5a15583e690e = t1330;

    // 0x46ef5a15583e6936: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1331;
    *(uint8_t*)0x46ef5a15583e690e = t1331;

    // 0x46ef5a15583e6938: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1332;
    *(uint8_t*)0x46ef5a15583e690e = t1332;

    // 0x46ef5a15583e693a: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1333;
    *(uint8_t*)0x46ef5a15583e690e = t1333;

    // 0x46ef5a15583e693c: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1334;
    *(uint8_t*)0x46ef5a15583e690e = t1334;

    // 0x46ef5a15583e693e: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1335;
    *(uint8_t*)0x46ef5a15583e690e = t1335;

    // 0x46ef5a15583e6940: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1336;
    *(uint8_t*)0x46ef5a15583e690e = t1336;

    // 0x46ef5a15583e6942: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1337;
    *(uint8_t*)0x46ef5a15583e690e = t1337;

    // 0x46ef5a15583e6944: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1338;
    *(uint8_t*)0x46ef5a15583e690e = t1338;

    // 0x46ef5a15583e6946: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1339;
    *(uint8_t*)0x46ef5a15583e690e = t1339;

    // 0x46ef5a15583e6948: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1340;
    *(uint8_t*)0x46ef5a15583e690e = t1340;

    // 0x46ef5a15583e694a: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1341;
    *(uint8_t*)0x46ef5a15583e690e = t1341;

    // 0x46ef5a15583e694c: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1342;
    *(uint8_t*)0x46ef5a15583e690e = t1342;

    // 0x46ef5a15583e694e: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1343;
    *(uint8_t*)0x46ef5a15583e690e = t1343;

    // 0x46ef5a15583e6950: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1344;
    *(uint8_t*)0x46ef5a15583e690e = t1344;

    // 0x46ef5a15583e6952: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1345;
    *(uint8_t*)0x46ef5a15583e690e = t1345;

    // 0x46ef5a15583e6954: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1346;
    *(uint8_t*)0x46ef5a15583e690e = t1346;

    // 0x46ef5a15583e6956: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1347;
    *(uint8_t*)0x46ef5a15583e690e = t1347;

    // 0x46ef5a15583e6958: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1348;
    *(uint8_t*)0x46ef5a15583e690e = t1348;

    // 0x46ef5a15583e695a: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1349;
    *(uint8_t*)0x46ef5a15583e690e = t1349;

    // 0x46ef5a15583e695c: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1350;
    *(uint8_t*)0x46ef5a15583e690e = t1350;

    // 0x46ef5a15583e695e: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t1351;
    *(uint8_t*)0x46ef5a15583e690e = t1351;
```
