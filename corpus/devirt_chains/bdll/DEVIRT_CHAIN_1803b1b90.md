# Devirtualized pseudocode — chain bdll_1803b1b90

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b1b90` |
| seed | `0xc85cb3cf42744471` |
| insns_emulated | `3550` |
| expected_insns | `1067` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe9afd82561153cd` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1046 |
| raw mem_writes | 6134 |
| stmts after lifting | 2522 |
| constant-only writes before fold | 1109 |
| constant-only writes after fold  | 1109 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 483 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.08 |

## Final register state (meta.final_regs)

```
   rax = 0xb9818bad5e6c8193
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xe9afd82561153cf
```

## CSE common sub-expressions

```
    t1 = (v2972 ^ v2970)
    t2 = (v2974 * v2970)
    t3 = (v2985 >> 0x3c)
    t4 = (v2994 >> 0x20)
    t5 = (v2996 >> (zext<64>(extract<7:0>(v2987)) & 0x3f))
    t6 = (v3012 ^ v3010)
    t7 = (v3014 * v3010)
    t8 = (v3025 >> 0x3c)
    t9 = (v3034 >> 0x20)
   t10 = (v3036 >> (zext<64>(extract<7:0>(v3027)) & 0x3f))
   t11 = (v3003 ^ v2981)
   t12 = (v3050 * v2970)
   t13 = (v3043 ^ v3021)
   t14 = (v3061 * v3010)
   t15 = (v3068 ^ v3057)
   t16 = (v3079 ^ v3072)
   t17 = (v3090 ^ v3088)
   t18 = (v3092 * v3088)
   t19 = (v3103 >> 0x3c)
   t20 = (v3112 >> 0x20)
   t21 = (v3114 >> (zext<64>(extract<7:0>(v3105)) & 0x3f))
   t22 = (v3121 ^ v3099)
   t23 = (v3128 * v3088)
   t24 = (v3135 ^ v3057)
   t25 = (v3146 ^ v3139)
   t26 = (v3148 | v3081)
   t27 = concat(0x0, ((v3167 == 1) ? 0x1 : 0x0))
   t28 = (v3173 ^ v3171)
   t29 = (v3186 * v3171)
   t30 = (v3197 >> 0x3c)
   t31 = (v3206 >> 0x20)
   t32 = (v3208 >> (zext<64>(extract<7:0>(v3199)) & 0x3f))
   t33 = (v3215 ^ v3193)
   t34 = (v3222 * v3171)
   t35 = (v3229 ^ v3057)
   t36 = concat(0x0, ((v3248 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3254)
   t38 = (v3371 * v3262)
   t39 = (v3373 + v2234)
   t40 = (v3641 ^ v3639)
   t41 = (v3643 * v3639)
   t42 = (v3654 >> 0x3c)
   t43 = (v3663 >> 0x20)
   t44 = (v3665 >> (zext<64>(extract<7:0>(v3656)) & 0x3f))
   t45 = (v3672 ^ v3650)
   t46 = (v3679 * v3639)
   t47 = (v3686 ^ v3057)
   t48 = (v3637 ^ v3791)
   t49 = (v3822 + v3690)
   t50 = (v3824 * v3377)
   t51 = (v3870 ^ v3868)
   t52 = (v3874 * v3868)
   t53 = (v3885 >> 0x3c)
   t54 = (v3894 >> 0x20)
   t55 = (v3896 >> (zext<64>(extract<7:0>(v3887)) & 0x3f))
   t56 = (v3903 ^ v3881)
   t57 = (v3910 * v3868)
   t58 = (v3923 ^ v3921)
   t59 = (v3925 * v3921)
   t60 = (v3936 >> 0x3c)
   t61 = (v3945 >> 0x20)
   t62 = (v3947 >> (zext<64>(extract<7:0>(v3938)) & 0x3f))
   t63 = (v3954 ^ v3932)
   t64 = (v3961 * v3921)
   t65 = (v3968 ^ v3917)
   t66 = (v3981 ^ v3979)
   t67 = (v3985 * v3979)
   t68 = (v3996 >> 0x3c)
   t69 = (v4005 >> 0x20)
   t70 = (v4007 >> (zext<64>(extract<7:0>(v3998)) & 0x3f))
   t71 = (v4021 ^ v3972)
   t72 = (v4014 ^ v3992)
   t73 = (v4030 * v3979)
   t74 = (v4037 ^ v3917)
   t75 = (v4048 ^ v4041)
   t76 = (v4050 | v4023)
   t77 = (v4066 ^ v4064)
   t78 = (v4079 * v4064)
   t79 = (v4090 >> 0x3c)
   t80 = (v4099 >> 0x20)
   t81 = (v4101 >> (zext<64>(extract<7:0>(v4092)) & 0x3f))
   t82 = (v4108 ^ v4086)
   t83 = (v4115 * v4064)
   t84 = (v4122 ^ v3917)
   t85 = (v4133 ^ v4126)
   t86 = (v4162 - v3832)
   t87 = (v4135 | v4057)
   t88 = concat(0x0, ((v4188 == 1) ? 0x1 : 0x0))
   t89 = (v4196 ^ v4194)
   t90 = (v4198 * v4194)
   t91 = (v4209 >> 0x3c)
   t92 = (v4218 >> 0x20)
   t93 = (v4220 >> (zext<64>(extract<7:0>(v4211)) & 0x3f))
   t94 = zext<?>(v4234)
   t95 = (v4227 ^ v4205)
   t96 = (v4255 * v4194)
   t97 = (v4262 ^ v3917)
   t98 = (v4172 + v3832)
   t99 = (v4292 - v4284)
  t100 = (v4302 + v4294)
  t101 = (v4316 ^ v4314)
  t102 = (v4318 * v4314)
  t103 = (v4329 >> 0x3c)
  t104 = (v4338 >> 0x20)
  t105 = (v4340 >> (zext<64>(extract<7:0>(v4331)) & 0x3f))
  t106 = (v4347 ^ v4325)
  t107 = (v4363 ^ v4361)
  t108 = (v4365 * v4361)
  t109 = (v4376 >> 0x3c)
  t110 = (v4385 >> 0x20)
  t111 = (v4387 >> (zext<64>(extract<7:0>(v4378)) & 0x3f))
  t112 = (v4354 * v4314)
  t113 = (v4394 ^ v4372)
  t114 = (v4405 * v4361)
  t115 = (v4412 ^ v4401)
  t116 = (v4425 ^ v4423)
  t117 = (v4427 * v4423)
  t118 = (v4438 >> 0x3c)
  t119 = (v4447 >> 0x20)
  t120 = (v4449 >> (zext<64>(extract<7:0>(v4440)) & 0x3f))
  t121 = (v4463 ^ v4416)
  t122 = (v4456 ^ v4434)
  t123 = (v4472 * v4423)
  t124 = (v4479 ^ v4401)
  t125 = (v4490 ^ v4483)
  t126 = (v4492 | v4465)
  t127 = (v4312 ^ v4519)
  t128 = (v4521 * v4519)
  t129 = (v4532 >> 0x3c)
  t130 = (v4541 >> 0x20)
  t131 = (v4543 >> (zext<64>(extract<7:0>(v4534)) & 0x3f))
  t132 = (v4550 ^ v4528)
  t133 = (v4557 * v4519)
  t134 = (v4564 ^ v4401)
  t135 = (v4304 * v4242)
  t136 = (v4579 ^ v4568)
  t137 = concat(0x0, ((v4593 == 1) ? 0x1 : 0x0))
  t138 = (v4588 | v4506)
  t139 = concat(0x0, ((v4613 == 0) ? 0x1 : 0x0))
  t140 = (v4575 + v4284)
  t141 = zext<?>(v4638)
  t142 = (v4657 - v4619)
  t143 = (v4659 * v4639)
  t144 = (v4619 + v4667)
  t145 = (v4695 - v4682)
  t146 = (v4731 * v4716)
  t147 = (v4737 >> 0x1a)
  t148 = zext<?>(v4746)
  t149 = zext<?>(v4753)
  t150 = concat(0x0, ((v4770 == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v4778)
  t152 = concat(0x0, ((v4793 == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v4797)
  t154 = zext<?>(v4816)
  t155 = zext<?>(v4821)
  t156 = concat(0x0, ((v4840 == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v4848)
  t158 = concat(0x0, ((v4874 == 1) ? 0x1 : 0x0))
  t159 = zext<?>(v4878)
  t160 = zext<?>(v4886)
  t161 = zext<?>(v4889)
  t162 = zext<?>(v4897)
  t163 = concat(0x0, ((v4918 == 0) ? 0x1 : 0x0))
  t164 = zext<?>(v4922)
  t165 = concat(0x0, ((v4942 == 0) ? 0x1 : 0x0))
  t166 = zext<?>(v4946)
  t167 = zext<?>(v4957)
  t168 = concat(0x0, ((v4985 == 0) ? 0x1 : 0x0))
  t169 = concat(0x0, ((v4985 == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v4991)
  t171 = zext<?>(v4999)
  t172 = zext<?>(v5009)
  t173 = zext<?>(v5017)
  t174 = zext<?>(v5026)
  t175 = zext<?>(v5029)
  t176 = zext<?>(v5038)
  t177 = concat(0x0, (((~(v5050) & ~(v5054)) == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v5069)
  t179 = zext<?>(v5072)
  t180 = concat(0x0, ((v5093 == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v5097)
  t182 = zext<?>(v5106)
  t183 = zext<?>(v5115)
  t184 = zext<?>(v5123)
  t185 = concat(0x0, (((~(v5141) & ~(v5145)) == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v5149)
  t187 = zext<?>(v5160)
  t188 = zext<?>(v5170)
  t189 = zext<?>(v5190)
  t190 = concat(0x0, (((~(v5207) & ~(v5211)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v5215)
  t192 = concat(extract<63:8>(v5161), (((~(v5225) & ~(v5229)) == 1) ? 0x1 : 0x0))
  t193 = concat(0x0, ((((~(v5141) & ~(v5145)) == 1) ? 0x1 : 0x0) | (((~(v5225) & ~(v5229)) == 1) ? 0x1 : 0x0)))
  t194 = zext<?>(v5241)
  t195 = zext<?>(v5244)
  t196 = zext<?>(v5266)
  t197 = zext<?>(v5269)
  t198 = zext<?>(v5278)
  t199 = (v4733 >> 0x34)
  t200 = zext<?>(v5296)
  t201 = (v5150 << 0x1a)
  t202 = (v5039 | v5316)
  t203 = (v5330 & v5323)
  t204 = (v5279 << 0x34)
  t205 = (v5332 | v5341)
  t206 = zext<?>(v5355)
  t207 = zext<?>(v5363)
  t208 = (v5287 >> 0x3f)
  t209 = zext<?>(v5380)
  t210 = zext<?>(v5388)
  t211 = concat(extract<63:8>(v5371), (extract<7:0>(v5371) ^ extract<7:0>(v5388)))
  t212 = concat(extract<63:8>(v5403), (extract<7:0>(v5388) ^ extract<7:0>(v5363)))
  t213 = (v5414 ^ v5412)
  t214 = (v5416 * v5412)
  t215 = (v5427 >> 0x3c)
  t216 = (v5436 >> 0x20)
  t217 = (v5438 >> (zext<64>(extract<7:0>(v5429)) & 0x3f))
  t218 = concat(extract<63:8>(v5403), ((extract<7:0>(v5388) ^ extract<7:0>(v5363)) & (extract<7:0>(v5371) ^ extract<7:0>(v5388))))
  t219 = concat(extract<63:8>(v5403), (((extract<7:0>(v5388) ^ extract<7:0>(v5363)) & (extract<7:0>(v5371) ^ extract<7:0>(v5388))) ^ extract<7:0>(v5363)))
  t220 = (v5445 ^ v5423)
  t221 = (v5466 * v5412)
  t222 = (v5479 ^ v5477)
  t223 = (v5481 * v5477)
  t224 = (v5492 >> 0x3c)
  t225 = (v5501 >> 0x20)
  t226 = (v5503 >> (zext<64>(extract<7:0>(v5494)) & 0x3f))
  t227 = (v5510 ^ v5488)
  t228 = (v5517 * v5477)
  t229 = (v5524 ^ v5473)
  t230 = (v5537 ^ v5535)
  t231 = (v5539 * v5535)
  t232 = (v5550 >> 0x3c)
  t233 = (v5559 >> 0x20)
  t234 = (v5561 >> (zext<64>(extract<7:0>(v5552)) & 0x3f))
  t235 = (v5575 ^ v5528)
  t236 = (v5568 ^ v5546)
  t237 = (v5584 * v5535)
  t238 = (v5591 ^ v5473)
  t239 = (v5348 ^ v5602)
  t240 = (v5604 * v5602)
  t241 = (v5615 >> 0x3c)
  t242 = (v5624 >> 0x20)
  t243 = (v5626 >> (zext<64>(extract<7:0>(v5617)) & 0x3f))
  t244 = (v5640 ^ v5595)
  t245 = (v5642 | v5577)
  t246 = (v5633 ^ v5611)
  t247 = (v5656 * v5602)
  t248 = (v5663 ^ v5473)
  t249 = (v5674 ^ v5667)
  t250 = (v5676 | v5649)
  t251 = concat(extract<63:8>(v5403), ~((((extract<7:0>(v5388) ^ extract<7:0>(v5363)) & (extract<7:0>(v5371) ^ extract<7:0>(v5388))) ^ extract<7:0>(v5363))))
  t252 = concat(extract<63:8>(v5649), ((v5688 == 0) ? 0x1 : 0x0))
  t253 = concat(extract<63:8>(v5649), (((v5688 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5388) ^ extract<7:0>(v5363)) & (extract<7:0>(v5371) ^ extract<7:0>(v5388))) ^ extract<7:0>(v5363)))))
  t254 = concat(extract<63:8>(v5389), (extract<7:0>(v5388) ^ (((v5688 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5388) ^ extract<7:0>(v5363)) & (extract<7:0>(v5371) ^ extract<7:0>(v5388))) ^ extract<7:0>(v5363))))))
  t255 = concat(extract<63:8>(v5389), ((extract<7:0>(v5388) ^ (((v5688 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5388) ^ extract<7:0>(v5363)) & (extract<7:0>(v5371) ^ extract<7:0>(v5388))) ^ extract<7:0>(v5363))))) & (extract<7:0>(v5371) ^ extract<7:0>(v5388))))
  t256 = concat(extract<63:8>(v5389), (((extract<7:0>(v5388) ^ (((v5688 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5388) ^ extract<7:0>(v5363)) & (extract<7:0>(v5371) ^ extract<7:0>(v5388))) ^ extract<7:0>(v5363))))) & (extract<7:0>(v5371) ^ extract<7:0>(v5388))) ^ (((v5688 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5388) ^ extract<7:0>(v5363)) & (extract<7:0>(v5371) ^ extract<7:0>(v5388))) ^ extract<7:0>(v5363))))))
  t257 = zext<?>(v5723)
  t258 = zext<?>(v5735)
  t259 = (v5754 * v5736)
  t260 = (v5771 + v5756)
  t261 = (v5827 - v5773)
  t262 = (v6403 - v6405)
  t263 = (v6407 - v6415)
  t264 = (v6417 - v6425)
  t265 = (v6427 - v6012)
  t266 = (v6443 + v6435)
  t267 = (v6405 + v6023)
  t268 = (v6453 + v6415)
  t269 = (v6461 + v6425)
  t270 = (v6469 + v6012)
  t271 = (v6499 * v6497)
  t272 = concat(0x0, ((v6518 == 1) ? 0x1 : 0x0))
  t273 = zext<?>(v6524)
  t274 = (v6554 | v6534)
  t275 = (v6563 * v6036)
  t276 = (v6571 * v6565)
  t277 = (v6573 + v6501)
  t278 = (v6036 * v6569)
  t279 = (v6589 * v6565)
  t280 = (v6601 + v6585)
  t281 = (v6597 + v6585)
  t282 = (v6603 + v6591)
  t283 = (v6611 + v6591)
  t284 = (v6577 + v6637)
  t285 = (v6627 - v6637)
  t286 = (v6657 + v6649)
  t287 = (v6679 + v6489)
  t288 = (v6681 + 0x55ca1)
  t289 = (v6736 * v6732)
  t290 = (v6556 * v6734)
  t291 = (v6748 * v6742)
  t292 = (v6750 + v6738)
  t293 = (v6734 * v6746)
  t294 = (v6766 * v6742)
  t295 = (v6768 + v6762)
  t296 = (v6772 + v6780)
  t297 = (v6780 * v6732)
  t298 = (v6784 + v6772)
  t299 = (v6788 - v6796)
  t300 = (v6796 + v6754)
  t301 = (v6841 * v6843)
  t302 = (v6849 * v6845)
  t303 = (v6855 * v6845)
  t304 = (v6851 + v6843)
  t305 = (v6869 * v6843)
  t306 = (v6871 + v6857)
  t307 = (v6875 * v6883)
  t308 = (v6861 + v6885)
  t309 = (v6857 - v6885)
  t310 = (v6905 * v6843)
  t311 = (v6907 + v6897)
  t312 = (v6911 * v6552)
  t313 = (v6889 + v6919)
  t314 = (v6919 + v6843)
  t315 = (v6943 + v6897)
  t316 = (v6950 - v6931)
  t317 = (v6966 + v6958)
  t318 = (v6985 + v6923)
  t319 = concat(extract<63:8>(v7008), ~(v5722))
  t320 = concat(0x0, ~(v5722))
  t321 = zext<?>(v7034)
  t322 = zext<?>(v7043)
  t323 = zext<?>(v7046)
  t324 = zext<?>(v7054)
  t325 = (v7102 * v7104)
  t326 = (v7110 * v7106)
  t327 = (v7112 + v7104)
  t328 = (v7124 * v7104)
  t329 = (v7130 * v7106)
  t330 = (v7126 + v7132)
  t331 = (v7144 | v6883)
  t332 = (v7136 * v7146)
  t333 = (v7116 + v7155)
  t334 = (v7132 - v7155)
  t335 = (v7175 + v7159)
  t336 = (v7198 * v7200)
  t337 = (v7206 * v7202)
  t338 = (v7208 + v7200)
  t339 = (v7220 * v7200)
  t340 = (v7226 * v7202)
  t341 = (v7222 + v7228)
  t342 = (v7232 * v7146)
  t343 = (v7212 + v7240)
  t344 = (v7228 - v7240)
  t345 = (v7260 + v7244)
  t346 = -(v7283)
  t347 = (v7295 + v7283)
  t348 = zext<?>(v7320)
  t349 = (v7321 | v6978)
  t350 = (v7328 * v7339)
  t351 = (v7615 << 0x1a)
  t352 = (v7624 | v7617)
  t353 = zext<?>(v7635)
  t354 = (v7644 & v7626)
  t355 = (v7636 << 0x34)
  t356 = (v7646 | v7653)
  t357 = (v7669 * v7660)
  t358 = (v7675 * v7660)
  t359 = (v7683 * v7153)
  t360 = (v7695 - v7691)
  t361 = (v7703 * v7448)
  t362 = (v7713 + v7691)
  t363 = -(v7717)
  t364 = (v7725 + v7747)
  t365 = (v7731 - v7747)
  t366 = (v7792 + v3690)
  t367 = (v7794 * v7802)
  t368 = (v7808 - v7804)
  t369 = (v7820 + v7804)
  t370 = (v7832 - v7824)
  t371 = (v7842 + v7834)
  t372 = (v7844 * v7372)
  t373 = (v7852 + v7824)
  t374 = (v7864 - v7856)
  t375 = (v7866 * v7153)
  t376 = (v7880 - v7856)
  t377 = (v7882 - v7876)
  t378 = (v7890 * v7711)
  t379 = (v6396 - v7856)
  t380 = (v7902 - v7876)
  t381 = (v7910 - v7898)
  t382 = (v7926 + v7918)
  t383 = (v7856 + v6023)
  t384 = (v7936 + v7876)
  t385 = (v7944 + v7898)
  t386 = (v7960 + v7952)
  t387 = (v7993 * v7802)
  t388 = (v7999 + v7995)
  t389 = (v7995 - v8009)
  t390 = (v8021 + v8013)
  t391 = (v8023 * v7372)
  t392 = (v8013 - v8031)
  t393 = (v8035 + v8043)
  t394 = (v8045 * v7874)
  t395 = (v8035 - v8047)
  t396 = (v8059 + v8051)
  t397 = (v8061 * v7711)
  t398 = (v8051 - v8069)
  t399 = (v8081 + v8073)
  t400 = (v8073 - v8091)
  t401 = (v8095 + v8043)
  t402 = (v8009 + v3390)
  t403 = (v8115 + v8031)
  t404 = (v8123 + v8047)
  t405 = (v8131 + v8069)
  t406 = (v8139 + v8091)
  t407 = (v8163 + v8155)
  t408 = (v8165 + v6689)
  t409 = (v8371 * v8369)
  t410 = (v8377 >> 0x20)
  t411 = (v8386 >> 0x3c)
  t412 = (v8379 >> (zext<64>(extract<7:0>(v8388)) & 0x3f))
  t413 = (v8395 ^ v8373)
  t414 = (v8402 * v8369)
  t415 = (v8409 ^ v8367)
  t416 = (v8420 * v8413)
  t417 = -(v8422)
  t418 = (v8438 * v8413)
  t419 = -(v8440)
  t420 = (v8456 * v8413)
  t421 = -(v8458)
  t422 = (v8474 * v8413)
  t423 = -(v8476)
  t424 = (v8492 * v8413)
  t425 = (v8498 ^ v8367)
  t426 = (v8500 ^ v8494)
  t427 = (v8514 * v8413)
  t428 = (v8520 - v8516)
  t429 = extract<63:56>(v2059)
  t430 = extract<55:48>(v2059)
  t431 = extract<47:40>(v2059)
  t432 = extract<39:32>(v2059)
  t433 = extract<31:24>(v2059)
  t434 = extract<23:16>(v2059)
  t435 = extract<15:8>(v2059)
  t436 = extract<63:56>(v2050)
  t437 = extract<55:48>(v2050)
  t438 = extract<47:40>(v2050)
  t439 = extract<39:32>(v2050)
  t440 = extract<31:24>(v2050)
  t441 = extract<23:16>(v2050)
  t442 = extract<15:8>(v2050)
  t443 = extract<63:56>(v2056)
  t444 = extract<55:48>(v2056)
  t445 = extract<47:40>(v2056)
  t446 = extract<39:32>(v2056)
  t447 = extract<31:24>(v2056)
  t448 = extract<23:16>(v2056)
  t449 = extract<15:8>(v2056)
  t450 = extract<63:56>(v2048)
  t451 = extract<55:48>(v2048)
  t452 = extract<47:40>(v2048)
  t453 = extract<39:32>(v2048)
  t454 = extract<31:24>(v2048)
  t455 = extract<23:16>(v2048)
  t456 = extract<15:8>(v2048)
  t457 = extract<63:56>(v2049)
  t458 = extract<55:48>(v2049)
  t459 = extract<47:40>(v2049)
  t460 = extract<39:32>(v2049)
  t461 = extract<31:24>(v2049)
  t462 = extract<23:16>(v2049)
  t463 = extract<15:8>(v2049)
  t464 = extract<63:56>(v2055)
  t465 = extract<55:48>(v2055)
  t466 = extract<47:40>(v2055)
  t467 = extract<39:32>(v2055)
  t468 = extract<31:24>(v2055)
  t469 = extract<23:16>(v2055)
  t470 = extract<15:8>(v2055)
  t471 = extract<63:56>(v2054)
  t472 = extract<55:48>(v2054)
  t473 = extract<47:40>(v2054)
  t474 = extract<39:32>(v2054)
  t475 = extract<31:24>(v2054)
  t476 = extract<23:16>(v2054)
  t477 = extract<15:8>(v2054)
  t478 = extract<63:56>(v2051)
  t479 = extract<55:48>(v2051)
  t480 = extract<47:40>(v2051)
  t481 = extract<39:32>(v2051)
  t482 = extract<31:24>(v2051)
  t483 = extract<23:16>(v2051)
  t484 = extract<15:8>(v2051)
  t485 = extract<63:56>(v2247)
  t486 = extract<55:48>(v2247)
  t487 = extract<47:40>(v2247)
  t488 = extract<39:32>(v2247)
  t489 = extract<31:24>(v2247)
  t490 = extract<23:16>(v2247)
  t491 = extract<15:8>(v2247)
  t492 = extract<63:56>(v2058)
  t493 = extract<55:48>(v2058)
  t494 = extract<47:40>(v2058)
  t495 = extract<39:32>(v2058)
  t496 = extract<31:24>(v2058)
  t497 = extract<23:16>(v2058)
  t498 = extract<15:8>(v2058)
  t499 = extract<63:56>(v2053)
  t500 = extract<55:48>(v2053)
  t501 = extract<47:40>(v2053)
  t502 = extract<39:32>(v2053)
  t503 = extract<31:24>(v2053)
  t504 = extract<23:16>(v2053)
  t505 = extract<15:8>(v2053)
  t506 = extract<63:56>(v2057)
  t507 = extract<55:48>(v2057)
  t508 = extract<47:40>(v2057)
  t509 = extract<39:32>(v2057)
  t510 = extract<31:24>(v2057)
  t511 = extract<23:16>(v2057)
  t512 = extract<15:8>(v2057)
  t513 = extract<63:56>(v2794)
  t514 = extract<55:48>(v2794)
  t515 = extract<47:40>(v2794)
  t516 = extract<39:32>(v2794)
  t517 = extract<31:24>(v2794)
  t518 = extract<23:16>(v2794)
  t519 = extract<15:8>(v2794)
  t520 = (v3233 - v3240)
  t521 = (extract<31:0>(v3252) & extract<31:0>(v3169))
  t522 = extract<63:56>(v3262)
  t523 = extract<55:48>(v3262)
  t524 = extract<47:40>(v3262)
  t525 = extract<39:32>(v3262)
  t526 = extract<31:24>(v3254)
  t527 = extract<23:16>(v3254)
  t528 = extract<15:8>(v3254)
  t529 = extract<63:56>(v3390)
  t530 = extract<55:48>(v3390)
  t531 = extract<47:40>(v3390)
  t532 = extract<39:32>(v3390)
  t533 = extract<31:24>(v3390)
  t534 = extract<23:16>(v3390)
  t535 = extract<15:8>(v3390)
  t536 = extract<63:56>(v3690)
  t537 = extract<55:48>(v3690)
  t538 = extract<47:40>(v3690)
  t539 = extract<39:32>(v3690)
  t540 = extract<31:24>(v3690)
  t541 = extract<23:16>(v3690)
  t542 = extract<15:8>(v3690)
  t543 = extract<63:56>(v3791)
  t544 = extract<55:48>(v3791)
  t545 = extract<47:40>(v3791)
  t546 = extract<39:32>(v3791)
  t547 = extract<31:24>(v3791)
  t548 = extract<23:16>(v3791)
  t549 = extract<15:8>(v3791)
  t550 = extract<63:56>(v3804)
  t551 = extract<55:48>(v3804)
  t552 = extract<47:40>(v3804)
  t553 = extract<39:32>(v3804)
  t554 = extract<31:24>(v3804)
  t555 = extract<23:16>(v3804)
  t556 = extract<15:8>(v3804)
  t557 = extract<63:56>(v3983)
  t558 = extract<55:48>(v3983)
  t559 = extract<47:40>(v3983)
  t560 = extract<39:32>(v3983)
  t561 = extract<31:24>(v3983)
  t562 = extract<23:16>(v3983)
  t563 = extract<15:8>(v3983)
  t564 = (extract<31:0>(v4192) & 0x1)
  t565 = extract<63:56>(v4235)
  t566 = extract<55:48>(v4235)
  t567 = extract<47:40>(v4235)
  t568 = extract<39:32>(v4235)
  t569 = extract<31:24>(v4234)
  t570 = extract<23:16>(v4234)
  t571 = extract<15:8>(v4234)
  t572 = extract<63:56>(v4266)
  t573 = extract<55:48>(v4266)
  t574 = extract<47:40>(v4266)
  t575 = extract<39:32>(v4266)
  t576 = extract<31:24>(v4266)
  t577 = extract<23:16>(v4266)
  t578 = extract<15:8>(v4266)
  t579 = extract<63:56>(v4499)
  t580 = extract<55:48>(v4499)
  t581 = extract<47:40>(v4499)
  t582 = extract<39:32>(v4499)
  t583 = extract<31:24>(v4499)
  t584 = extract<23:16>(v4499)
  t585 = extract<15:8>(v4499)
  t586 = extract<63:56>(v4619)
  t587 = extract<55:48>(v4619)
  t588 = extract<47:40>(v4619)
  t589 = extract<39:32>(v4619)
  t590 = extract<31:24>(v4619)
  t591 = extract<23:16>(v4619)
  t592 = extract<15:8>(v4619)
  t593 = (extract<31:0>(v4617) & 0x1)
  t594 = extract<63:56>(v4639)
  t595 = extract<55:48>(v4639)
  t596 = extract<47:40>(v4639)
  t597 = extract<39:32>(v4639)
  t598 = extract<31:24>(v4638)
  t599 = extract<23:16>(v4638)
  t600 = extract<15:8>(v4638)
  t601 = extract<63:56>(v4667)
  t602 = extract<55:48>(v4667)
  t603 = extract<47:40>(v4667)
  t604 = extract<39:32>(v4667)
  t605 = extract<31:24>(v4667)
  t606 = extract<23:16>(v4667)
  t607 = extract<15:8>(v4667)
  t608 = extract<63:56>(v4682)
  t609 = extract<55:48>(v4682)
  t610 = extract<47:40>(v4682)
  t611 = extract<39:32>(v4682)
  t612 = extract<31:24>(v4682)
  t613 = extract<23:16>(v4682)
  t614 = extract<15:8>(v4682)
  t615 = extract<63:56>(v4697)
  t616 = extract<55:48>(v4697)
  t617 = extract<47:40>(v4697)
  t618 = extract<39:32>(v4697)
  t619 = extract<31:24>(v4697)
  t620 = extract<23:16>(v4697)
  t621 = extract<15:8>(v4697)
  t622 = extract<63:56>(v4716)
  t623 = extract<55:48>(v4716)
  t624 = extract<47:40>(v4716)
  t625 = extract<39:32>(v4716)
  t626 = extract<31:24>(v4716)
  t627 = extract<23:16>(v4716)
  t628 = extract<15:8>(v4716)
  t629 = extract<31:0>((0x3f + v4733))
  t630 = (v4746 & 0x3ffffff)
  t631 = (v4753 - 0x3f)
  t632 = extract<31:0>((v4776 + v4739))
  t633 = (v4778 & 0x3ffffff)
  t634 = (extract<31:0>(v4795) & extract<31:0>(v4776))
  t635 = extract<63:56>(v4798)
  t636 = extract<55:48>(v4798)
  t637 = extract<47:40>(v4798)
  t638 = extract<39:32>(v4798)
  t639 = extract<31:24>(v4797)
  t640 = extract<23:16>(v4797)
  t641 = extract<15:8>(v4797)
  t642 = extract<31:0>((v4733 + v4749))
  t643 = (v4816 & 0x3ffffff)
  t644 = (v4821 - 0x3ffffc0)
  t645 = extract<31:0>((v4779 + v4846))
  t646 = extract<63:56>(v4849)
  t647 = extract<55:48>(v4849)
  t648 = extract<47:40>(v4849)
  t649 = extract<39:32>(v4849)
  t650 = extract<31:24>((v4779 + v4846))
  t651 = extract<23:16>((v4779 + v4846))
  t652 = extract<15:8>((v4779 + v4846))
  t653 = (v4848 & 0x3ffffff)
  t654 = (extract<31:0>(v4876) & extract<31:0>(v4846))
  t655 = extract<31:0>((v4846 + v4779))
  t656 = (v4886 - 0x1)
  t657 = (v4889 & 0x3ffffff)
  t658 = (v4897 - 0x3ffffff)
  t659 = (extract<31:0>(v4920) | v4878)
  t660 = (extract<31:0>(v4733) & 0x3ffffff)
  t661 = (extract<31:0>(v4739) + extract<31:0>(v4944))
  t662 = -(v4946)
  t663 = (v4957 & 0x3ffffff)
  t664 = (extract<31:0>(v4989) & extract<31:0>(v4944))
  t665 = (v4991 | extract<31:0>(v4987))
  t666 = (v4746 | 0x3ffffc0)
  t667 = (v4816 - v5009)
  t668 = ~(v5009)
  t669 = (v5017 & 0x3ffffff)
  t670 = extract<15:0>(v5026)
  t671 = zext<?>(v5037)
  t672 = (v5029 - v5038)
  t673 = extract<63:56>(v5030)
  t674 = extract<55:48>(v5030)
  t675 = extract<47:40>(v5030)
  t676 = extract<39:32>(v5030)
  t677 = extract<31:24>(v5029)
  t678 = extract<23:16>(v5029)
  t679 = extract<15:8>(v5029)
  t680 = extract<31:0>(v5067)
  t681 = (v5069 - v4946)
  t682 = (v5072 & 0x3ffffff)
  t683 = (extract<31:0>(v4776) + extract<31:0>(v4846))
  t684 = (v5097 - extract<31:0>(v4944))
  t685 = (extract<31:0>(v5095) & extract<31:0>(v5067))
  t686 = (v5106 + extract<31:0>(v5067))
  t687 = (v5029 - v4821)
  t688 = (v5123 - extract<31:0>(v5147))
  t689 = (v5149 & 0x3ffffff)
  t690 = (v4848 - extract<31:0>(v5147))
  t691 = extract<63:56>(v5171)
  t692 = extract<55:48>(v5171)
  t693 = extract<47:40>(v5171)
  t694 = extract<39:32>(v5171)
  t695 = extract<31:24>(v5170)
  t696 = extract<23:16>(v5170)
  t697 = extract<15:8>(v5170)
  t698 = (0x3ffffff & v5170)
  t699 = (v5190 - v5160)
  t700 = (extract<31:0>(v5213) | v5115)
  t701 = (v5190 - v4897)
  t702 = ((((~(v5141) & ~(v5145)) == 1) ? 0x1 : 0x0) | (((~(v5225) & ~(v5229)) == 1) ? 0x1 : 0x0))
  t703 = zext<?>(v5240)
  t704 = (v4922 - v5241)
  t705 = extract<63:56>(v5245)
  t706 = extract<55:48>(v5245)
  t707 = extract<47:40>(v5245)
  t708 = extract<39:32>(v5245)
  t709 = extract<31:24>(v5244)
  t710 = extract<23:16>(v5244)
  t711 = extract<15:8>(v5244)
  t712 = extract<31:0>((v5245 + v5264))
  t713 = (v5266 - v4999)
  t714 = (v5269 + v5215)
  t715 = (extract<31:0>(v5289) + v4797)
  t716 = extract<63:56>(v5297)
  t717 = extract<55:48>(v5297)
  t718 = extract<47:40>(v5297)
  t719 = extract<39:32>(v5297)
  t720 = extract<31:24>(v5296)
  t721 = extract<23:16>(v5296)
  t722 = extract<15:8>(v5296)
  t723 = (v5278 >> 0xb)
  t724 = (v5355 & 0x1)
  t725 = (v5296 >> 0xb)
  t726 = (v5380 & 0x1)
  t727 = (((extract<7:0>(v5388) ^ (((v5688 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5388) ^ extract<7:0>(v5363)) & (extract<7:0>(v5371) ^ extract<7:0>(v5388))) ^ extract<7:0>(v5363))))) & (extract<7:0>(v5371) ^ extract<7:0>(v5388))) ^ (((v5688 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5388) ^ extract<7:0>(v5363)) & (extract<7:0>(v5371) ^ extract<7:0>(v5388))) ^ extract<7:0>(v5363)))))
  t728 = zext<?>(v5722)
  t729 = extract<31:24>(v5723)
  t730 = extract<23:16>(v5723)
  t731 = extract<15:8>(v5723)
  t732 = (0x1 & v5723)
  t733 = extract<63:56>(v5736)
  t734 = extract<55:48>(v5736)
  t735 = extract<47:40>(v5736)
  t736 = extract<39:32>(v5736)
  t737 = extract<31:24>(v5735)
  t738 = extract<23:16>(v5735)
  t739 = extract<15:8>(v5735)
  t740 = extract<63:56>(v5756)
  t741 = extract<55:48>(v5756)
  t742 = extract<47:40>(v5756)
  t743 = extract<39:32>(v5756)
  t744 = extract<31:24>(v5756)
  t745 = extract<23:16>(v5756)
  t746 = extract<15:8>(v5756)
  t747 = extract<63:56>(v6051)
  t748 = extract<55:48>(v6051)
  t749 = extract<47:40>(v6051)
  t750 = extract<39:32>(v6051)
  t751 = extract<31:24>(v6051)
  t752 = extract<23:16>(v6051)
  t753 = extract<15:8>(v6051)
  t754 = extract<63:56>(v6064)
  t755 = extract<55:48>(v6064)
  t756 = extract<47:40>(v6064)
  t757 = extract<39:32>(v6064)
  t758 = extract<31:24>(v6064)
  t759 = extract<23:16>(v6064)
  t760 = extract<15:8>(v6064)
  t761 = extract<63:56>(v6279)
  t762 = extract<55:48>(v6279)
  t763 = extract<47:40>(v6279)
  t764 = extract<39:32>(v6279)
  t765 = extract<31:24>(v6279)
  t766 = extract<23:16>(v6279)
  t767 = extract<15:8>(v6279)
  t768 = (extract<31:0>(v6522) & extract<31:0>(v6520))
  t769 = extract<63:56>(v6534)
  t770 = extract<55:48>(v6534)
  t771 = extract<47:40>(v6534)
  t772 = extract<39:32>(v6534)
  t773 = extract<31:24>(v6524)
  t774 = extract<23:16>(v6524)
  t775 = extract<15:8>(v6524)
  t776 = extract<63:56>(v6689)
  t777 = extract<55:48>(v6689)
  t778 = extract<47:40>(v6689)
  t779 = extract<39:32>(v6689)
  t780 = extract<31:24>(v6689)
  t781 = extract<23:16>(v6689)
  t782 = extract<15:8>(v6689)
  t783 = extract<63:56>(v6671)
  t784 = extract<55:48>(v6671)
  t785 = extract<47:40>(v6671)
  t786 = extract<39:32>(v6671)
  t787 = extract<31:24>(v6671)
  t788 = extract<23:16>(v6671)
  t789 = extract<15:8>(v6671)
  t790 = extract<63:56>(v6820)
  t791 = extract<55:48>(v6820)
  t792 = extract<47:40>(v6820)
  t793 = extract<39:32>(v6820)
  t794 = extract<31:24>(v6820)
  t795 = extract<23:16>(v6820)
  t796 = extract<15:8>(v6820)
  t797 = extract<63:56>(v6989)
  t798 = extract<55:48>(v6989)
  t799 = extract<47:40>(v6989)
  t800 = extract<39:32>(v6989)
  t801 = extract<31:24>(v6989)
  t802 = extract<23:16>(v6989)
  t803 = extract<15:8>(v6989)
  t804 = (0x2e & v4638)
  t805 = ~(v5722)
  t806 = zext<?>(v7042)
  t807 = (v7043 & 0x1)
  t808 = (v7034 & v7046)
  t809 = extract<63:56>(v7179)
  t810 = extract<55:48>(v7179)
  t811 = extract<47:40>(v7179)
  t812 = extract<39:32>(v7179)
  t813 = extract<31:24>(v7179)
  t814 = extract<23:16>(v7179)
  t815 = extract<15:8>(v7179)
  t816 = extract<63:56>(v7264)
  t817 = extract<55:48>(v7264)
  t818 = extract<47:40>(v7264)
  t819 = extract<39:32>(v7264)
  t820 = extract<31:24>(v7264)
  t821 = extract<23:16>(v7264)
  t822 = extract<15:8>(v7264)
  t823 = extract<63:56>(v7299)
  t824 = extract<55:48>(v7299)
  t825 = extract<47:40>(v7299)
  t826 = extract<39:32>(v7299)
  t827 = extract<31:24>(v7299)
  t828 = extract<23:16>(v7299)
  t829 = extract<15:8>(v7299)
  t830 = (v6524 & v7046)
  t831 = extract<63:56>(v7351)
  t832 = extract<55:48>(v7351)
  t833 = extract<47:40>(v7351)
  t834 = extract<39:32>(v7351)
  t835 = extract<31:24>(v7351)
  t836 = extract<23:16>(v7351)
  t837 = extract<15:8>(v7351)
  t838 = (v5296 + v5244)
  t839 = extract<63:56>(v7773)
  t840 = extract<55:48>(v7773)
  t841 = extract<47:40>(v7773)
  t842 = extract<39:32>(v7773)
  t843 = extract<31:24>(v7773)
  t844 = extract<23:16>(v7773)
  t845 = extract<15:8>(v7773)
  t846 = extract<63:56>(v7974)
  t847 = extract<55:48>(v7974)
  t848 = extract<47:40>(v7974)
  t849 = extract<39:32>(v7974)
  t850 = extract<31:24>(v7974)
  t851 = extract<23:16>(v7974)
  t852 = extract<15:8>(v7974)
  t853 = extract<63:56>(v8229)
  t854 = extract<55:48>(v8229)
  t855 = extract<47:40>(v8229)
  t856 = extract<39:32>(v8229)
  t857 = extract<31:24>(v8229)
  t858 = extract<23:16>(v8229)
  t859 = extract<15:8>(v8229)
  t860 = extract<63:56>(v8233)
  t861 = extract<55:48>(v8233)
  t862 = extract<47:40>(v8233)
  t863 = extract<39:32>(v8233)
  t864 = extract<31:24>(v8233)
  t865 = extract<23:16>(v8233)
  t866 = extract<15:8>(v8233)
  t867 = extract<63:56>(v8249)
  t868 = extract<55:48>(v8249)
  t869 = extract<47:40>(v8249)
  t870 = extract<39:32>(v8249)
  t871 = extract<31:24>(v8249)
  t872 = extract<23:16>(v8249)
  t873 = extract<15:8>(v8249)
  t874 = extract<63:56>(v8207)
  t875 = extract<55:48>(v8207)
  t876 = extract<47:40>(v8207)
  t877 = extract<39:32>(v8207)
  t878 = extract<31:24>(v8207)
  t879 = extract<23:16>(v8207)
  t880 = extract<15:8>(v8207)
  t881 = extract<63:56>(v8241)
  t882 = extract<55:48>(v8241)
  t883 = extract<47:40>(v8241)
  t884 = extract<39:32>(v8241)
  t885 = extract<31:24>(v8241)
  t886 = extract<23:16>(v8241)
  t887 = extract<15:8>(v8241)
  t888 = extract<7:0>(v8516)
  t889 = (0x2 * extract<7:0>(v8516))
  t890 = (0x3 * extract<7:0>(v8516))
  t891 = (0x4 * extract<7:0>(v8516))
  t892 = (0x5 * extract<7:0>(v8516))
  t893 = (0x6 * extract<7:0>(v8516))
  t894 = (0x7 * extract<7:0>(v8516))
  t895 = (0x8 * extract<7:0>(v8516))
  t896 = (0x9 * extract<7:0>(v8516))
  t897 = (0xa * extract<7:0>(v8516))
  t898 = (0xb * extract<7:0>(v8516))
  t899 = (0xc * extract<7:0>(v8516))
  t900 = (0xd * extract<7:0>(v8516))
  t901 = (0xe * extract<7:0>(v8516))
  t902 = (0xf * extract<7:0>(v8516))
  t903 = (0x10 * extract<7:0>(v8516))
  t904 = (0x11 * extract<7:0>(v8516))
  t905 = (0x12 * extract<7:0>(v8516))
  t906 = (0x13 * extract<7:0>(v8516))
  t907 = (0x14 * extract<7:0>(v8516))
  t908 = (0x15 * extract<7:0>(v8516))
  t909 = (0x16 * extract<7:0>(v8516))
  t910 = (0x17 * extract<7:0>(v8516))
  t911 = (0x18 * extract<7:0>(v8516))
  t912 = (0x19 * extract<7:0>(v8516))
  t913 = (0x1a * extract<7:0>(v8516))
  t914 = (0x1b * extract<7:0>(v8516))
  t915 = (0x1c * extract<7:0>(v8516))
  t916 = (0x1d * extract<7:0>(v8516))
  t917 = (0x1e * extract<7:0>(v8516))
  t918 = (0x1f * extract<7:0>(v8516))
  t919 = (0x20 * extract<7:0>(v8516))
  t920 = (0x21 * extract<7:0>(v8516))
  t921 = (0x22 * extract<7:0>(v8516))
  t922 = (0x23 * extract<7:0>(v8516))
  t923 = (0x24 * extract<7:0>(v8516))
  t924 = (0x25 * extract<7:0>(v8516))
  t925 = (0x26 * extract<7:0>(v8516))
  t926 = (0x27 * extract<7:0>(v8516))
  t927 = (0x28 * extract<7:0>(v8516))
  t928 = (0x29 * extract<7:0>(v8516))
  t929 = (0x2a * extract<7:0>(v8516))
  t930 = (0x2b * extract<7:0>(v8516))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18001dad2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1808d7bed: mov rbp, rsp
    rbp = v2770;

    // 0x1808d7bf7: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x1808d7bff: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2058;

    // 0x1808d7c07: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1808d7c0f: mov r15, r12
    r15 = v2673;

    // 0x1808d7c2d: mov rcx, rdx
    rcx = v2828;

    // 0x1808d7c30: mov r12, rdx
    r12 = v2828;

    // 0x1808d7c9b: or rcx, r10
    rcx = v2883;

    // 0x1808d7c9e: imul rcx, rdx
    rcx = v2844;

    // 0x1808d7cb3: mov rsi, rbx
    rsi = v2794;

    // 0x1808d7cb6: xor rsi, rdx
    rsi = t1;

    // 0x1808d7cb9: imul rsi, rdx
    rsi = t2;

    // 0x1808d7cbd: mov rcx, rsi
    rcx = v2981;

    // 0x1808d7cc0: shr rcx, 0x3c
    rcx = t3;

    // 0x1808d7cc4: mov rax, rsi
    rax = v2981;

    // 0x1808d7cc7: shr rax, 0x20
    rax = t4;

    // 0x1808d7ccb: shr rax, cl
    rax = t5;

    // 0x1808d7cd8: mov r8, rbx
    r8 = v2794;

    // 0x1808d7cdb: xor r8, rdi
    r8 = t6;

    // 0x1808d7cde: imul r8, rdi
    r8 = t7;

    // 0x1808d7ce2: mov rcx, r8
    rcx = v3021;

    // 0x1808d7ce5: shr rcx, 0x3c
    rcx = t8;

    // 0x1808d7ce9: mov r9, r8
    r9 = v3021;

    // 0x1808d7cec: shr r9, 0x20
    r9 = t9;

    // 0x1808d7cf0: shr r9, cl
    r9 = t10;

    // 0x1808d7cf3: xor rax, rsi
    rax = t11;

    // 0x1808d7cf6: imul rax, rdx
    rax = t12;

    // 0x1808d7cfa: xor r9, r8
    r9 = t13;

    // 0x1808d7cfd: imul r9, rdi
    r9 = t14;

    // 0x1808d7d01: xor r9, rax
    r9 = t15;

    // 0x1808d7d0e: xor rsi, r9
    rsi = t16;

    // 0x1808d7d1b: mov rdi, rbx
    rdi = v2794;

    // 0x1808d7d1e: xor rdi, rdx
    rdi = t17;

    // 0x1808d7d21: imul rdi, rdx
    rdi = t18;

    // 0x1808d7d25: mov rcx, rdi
    rcx = v3099;

    // 0x1808d7d28: shr rcx, 0x3c
    rcx = t19;

    // 0x1808d7d2c: mov r8, rdi
    r8 = v3099;

    // 0x1808d7d2f: shr r8, 0x20
    r8 = t20;

    // 0x1808d7d33: shr r8, cl
    r8 = t21;

    // 0x1808d7d36: xor r8, rdi
    r8 = t22;

    // 0x1808d7d39: imul r8, rdx
    r8 = t23;

    // 0x1808d7d3d: xor r8, rax
    r8 = t24;

    // 0x1808d7d4a: xor rcx, r8
    rcx = t25;

    // 0x1808d7d4f: or rcx, rsi
    rcx = t26;

    // 0x1808d7d52: sete dl
    rdx = t27;

    // 0x1808d7d5f: mov rdi, rbx
    rdi = v2794;

    // 0x1808d7d69: xor rdi, rsi
    rdi = t28;

    // 0x1808d7d6c: imul rdi, rsi
    rdi = t29;

    // 0x1808d7d70: mov rcx, rdi
    rcx = v3193;

    // 0x1808d7d73: shr rcx, 0x3c
    rcx = t30;

    // 0x1808d7d77: mov r8, rdi
    r8 = v3193;

    // 0x1808d7d7a: shr r8, 0x20
    r8 = t31;

    // 0x1808d7d7e: shr r8, cl
    r8 = t32;

    // 0x1808d7d81: xor r8, rdi
    r8 = t33;

    // 0x1808d7d84: imul r8, rsi
    r8 = t34;

    // 0x1808d7d88: xor r8, rax
    r8 = t35;

    // 0x1808d7d9d: sete cl
    rcx = t36;

    // 0x1808d7da0: and ecx, edx
    rcx = t37;

    // 0x1808d7da2: mov rsi, rcx
    rsi = v3255;

    // 0x1808d7dac: mov rcx, r14
    rcx = v2792;

    // 0x1808d7dcf: mov r8, rdi
    r8 = v3304;

    // 0x1808d7e17: imul rdx, rsi
    rdx = t38;

    // 0x1808d7e1b: mov rdi, rsi
    rdi = v3262;

    // 0x1808d7e25: add rdx, qword ptr [r15 + 0x50]
    rdx = t39;

    // 0x1808d7e30: imul r8, r10
    r8 = v3312;

    // 0x1808d7e3b: imul r9, r10
    r9 = v3363;

    // 0x1808d7e8c: mov r12, rsi
    r12 = v3514;

    // 0x1808d7eac: mov r14, rsi
    r14 = v3543;

    // 0x1808d7f0a: mov r9, rdx
    r9 = v3629;

    // 0x1808d7f17: mov rsi, rbx
    rsi = v2794;

    // 0x1808d7f1a: xor rsi, rdx
    rsi = t40;

    // 0x1808d7f1d: imul rsi, rdx
    rsi = t41;

    // 0x1808d7f21: mov rcx, rsi
    rcx = v3650;

    // 0x1808d7f24: shr rcx, 0x3c
    rcx = t42;

    // 0x1808d7f28: mov r8, rsi
    r8 = v3650;

    // 0x1808d7f2b: shr r8, 0x20
    r8 = t43;

    // 0x1808d7f2f: shr r8, cl
    r8 = t44;

    // 0x1808d7f32: xor r8, rsi
    r8 = t45;

    // 0x1808d7f35: imul r8, rdx
    r8 = t46;

    // 0x1808d7f39: xor r8, rax
    r8 = t47;

    // 0x1808d7f47: imul r12, r10
    r12 = v3522;

    // 0x1808d7f5c: imul r14, r10
    r14 = v3736;

    // 0x1808d7f67: imul r13, r10
    r13 = v3583;

    // 0x1808d7f72: imul r15, r10
    r15 = v3610;

    // 0x1808d7f7d: mov r14, qword ptr [rbp - 0x38]
    r14 = v2673;

    // 0x1808d7f81: mov rax, qword ptr [r14 + 0x138]
    rax = v2053;

    // 0x1808d7f8f: xor r9, rax
    r9 = t48;

    // 0x1808d7fa0: add rax, r8
    rax = t49;

    // 0x1808d7fa3: imul rax, rdi
    rax = t50;

    // 0x1808d7fbe: mov rcx, qword ptr [r14 + 0x78]
    rcx = v2048;

    // 0x1808d7fcc: mov r8, rcx
    r8 = v3866;

    // 0x1808d7fcf: mov r10, rcx
    r10 = v3866;

    // 0x1808d7fd2: xor r8, rdx
    r8 = t51;

    // 0x1808d7fd5: imul r8, rdx
    r8 = t52;

    // 0x1808d7fd9: mov rcx, r8
    rcx = v3881;

    // 0x1808d7fdc: shr rcx, 0x3c
    rcx = t53;

    // 0x1808d7fe0: mov rdi, r8
    rdi = v3881;

    // 0x1808d7fe3: shr rdi, 0x20
    rdi = t54;

    // 0x1808d7fe7: shr rdi, cl
    rdi = t55;

    // 0x1808d7fea: xor rdi, r8
    rdi = t56;

    // 0x1808d7fed: imul rdi, rdx
    rdi = t57;

    // 0x1808d7ffb: mov r9, r10
    r9 = v3872;

    // 0x1808d7ffe: xor r9, r8
    r9 = t58;

    // 0x1808d8001: imul r9, r8
    r9 = t59;

    // 0x1808d8005: mov rcx, r9
    rcx = v3932;

    // 0x1808d8008: shr rcx, 0x3c
    rcx = t60;

    // 0x1808d800c: mov rdx, r9
    rdx = v3932;

    // 0x1808d800f: shr rdx, 0x20
    rdx = t61;

    // 0x1808d8013: shr rdx, cl
    rdx = t62;

    // 0x1808d8016: xor rdx, r9
    rdx = t63;

    // 0x1808d8019: imul rdx, r8
    rdx = t64;

    // 0x1808d801d: xor rdx, rdi
    rdx = t65;

    // 0x1808d802a: mov r9, r10
    r9 = v3872;

    // 0x1808d802d: mov rbx, r10
    rbx = v3872;

    // 0x1808d8030: xor r9, r8
    r9 = t66;

    // 0x1808d8033: imul r9, r8
    r9 = t67;

    // 0x1808d8037: mov rcx, r9
    rcx = v3992;

    // 0x1808d803a: shr rcx, 0x3c
    rcx = t68;

    // 0x1808d803e: mov r10, r9
    r10 = v3992;

    // 0x1808d8041: shr r10, 0x20
    r10 = t69;

    // 0x1808d8045: shr r10, cl
    r10 = t70;

    // 0x1808d8052: xor rcx, rdx
    rcx = t71;

    // 0x1808d8055: xor r10, r9
    r10 = t72;

    // 0x1808d8058: imul r10, r8
    r10 = t73;

    // 0x1808d805c: xor r10, rdi
    r10 = t74;

    // 0x1808d8069: xor r8, r10
    r8 = t75;

    // 0x1808d806c: or r8, rcx
    r8 = t76;

    // 0x1808d8079: mov r9, rbx
    r9 = v3983;

    // 0x1808d8083: xor r9, rdx
    r9 = t77;

    // 0x1808d8086: imul r9, rdx
    r9 = t78;

    // 0x1808d808a: mov rcx, r9
    rcx = v4086;

    // 0x1808d808d: shr rcx, 0x3c
    rcx = t79;

    // 0x1808d8091: mov r10, r9
    r10 = v4086;

    // 0x1808d8094: shr r10, 0x20
    r10 = t80;

    // 0x1808d8098: shr r10, cl
    r10 = t81;

    // 0x1808d809b: xor r10, r9
    r10 = t82;

    // 0x1808d809e: imul r10, rdx
    r10 = t83;

    // 0x1808d80a2: xor r10, rdi
    r10 = t84;

    // 0x1808d80af: xor rcx, r10
    rcx = t85;

    // 0x1808d80c9: sub rdx, rax
    rdx = t86;

    // 0x1808d80cc: imul rdx, r9
    rdx = v4164;

    // 0x1808d80d3: or rcx, r8
    rcx = t87;

    // 0x1808d80d6: sete r9b
    r9 = t88;

    // 0x1808d80da: mov r10, r9
    r10 = v4190;

    // 0x1808d80e7: mov r9, rbx
    r9 = v3983;

    // 0x1808d80ea: xor r9, r8
    r9 = t89;

    // 0x1808d80ed: imul r9, r8
    r9 = t90;

    // 0x1808d80f1: mov rcx, r9
    rcx = v4205;

    // 0x1808d80f4: shr rcx, 0x3c
    rcx = t91;

    // 0x1808d80f8: mov r11, r9
    r11 = v4205;

    // 0x1808d80fb: shr r11, 0x20
    r11 = t92;

    // 0x1808d80ff: shr r11, cl
    r11 = t93;

    // 0x1808d8102: and r10d, esi
    r10 = t94;

    // 0x1808d8105: mov rbx, r10
    rbx = v4235;

    // 0x1808d810f: xor r11, r9
    r11 = t95;

    // 0x1808d8112: imul r11, r8
    r11 = t96;

    // 0x1808d8116: xor r11, rdi
    r11 = t97;

    // 0x1808d8120: add rdx, rax
    rdx = t98;

    // 0x1808d8123: mov rax, r11
    rax = v4266;

    // 0x1808d8126: sub rax, rdx
    rax = t99;

    // 0x1808d8133: add r11, rax
    r11 = t100;

    // 0x1808d8136: mov rax, qword ptr [r14 + 0x38]
    rax = v2050;

    // 0x1808d8144: mov r8, rax
    r8 = v4312;

    // 0x1808d8147: xor r8, rdi
    r8 = t101;

    // 0x1808d814a: imul r8, rdi
    r8 = t102;

    // 0x1808d814e: mov rcx, r8
    rcx = v4325;

    // 0x1808d8151: shr rcx, 0x3c
    rcx = t103;

    // 0x1808d8155: mov rsi, r8
    rsi = v4325;

    // 0x1808d8158: shr rsi, 0x20
    rsi = t104;

    // 0x1808d815c: shr rsi, cl
    rsi = t105;

    // 0x1808d815f: xor rsi, r8
    rsi = t106;

    // 0x1808d816c: mov r10, rax
    r10 = v4312;

    // 0x1808d816f: xor r10, r9
    r10 = t107;

    // 0x1808d8172: imul r10, r9
    r10 = t108;

    // 0x1808d8176: mov rcx, r10
    rcx = v4372;

    // 0x1808d8179: shr rcx, 0x3c
    rcx = t109;

    // 0x1808d817d: mov r8, r10
    r8 = v4372;

    // 0x1808d8180: shr r8, 0x20
    r8 = t110;

    // 0x1808d8184: shr r8, cl
    r8 = t111;

    // 0x1808d8187: imul rsi, rdi
    rsi = t112;

    // 0x1808d818b: xor r8, r10
    r8 = t113;

    // 0x1808d818e: imul r8, r9
    r8 = t114;

    // 0x1808d8192: xor r8, rsi
    r8 = t115;

    // 0x1808d819f: mov r9, rax
    r9 = v4312;

    // 0x1808d81a2: xor r9, rdi
    r9 = t116;

    // 0x1808d81a5: imul r9, rdi
    r9 = t117;

    // 0x1808d81a9: mov rcx, r9
    rcx = v4434;

    // 0x1808d81ac: shr rcx, 0x3c
    rcx = t118;

    // 0x1808d81b0: mov r10, r9
    r10 = v4434;

    // 0x1808d81b3: shr r10, 0x20
    r10 = t119;

    // 0x1808d81b7: shr r10, cl
    r10 = t120;

    // 0x1808d81c4: xor rcx, r8
    rcx = t121;

    // 0x1808d81c7: xor r10, r9
    r10 = t122;

    // 0x1808d81ca: imul r10, rdi
    r10 = t123;

    // 0x1808d81ce: xor r10, rsi
    r10 = t124;

    // 0x1808d81db: xor rdi, r10
    rdi = t125;

    // 0x1808d81de: or rdi, rcx
    rdi = t126;

    // 0x1808d81e1: mov r9, rdi
    r9 = v4499;

    // 0x1808d81f5: xor rax, rdi
    rax = t127;

    // 0x1808d81f8: imul rax, rdi
    rax = t128;

    // 0x1808d81fc: mov rcx, rax
    rcx = v4528;

    // 0x1808d81ff: shr rcx, 0x3c
    rcx = t129;

    // 0x1808d8203: mov r8, rax
    r8 = v4528;

    // 0x1808d8206: shr r8, 0x20
    r8 = t130;

    // 0x1808d820a: shr r8, cl
    r8 = t131;

    // 0x1808d820d: xor r8, rax
    r8 = t132;

    // 0x1808d8210: imul r8, rdi
    r8 = t133;

    // 0x1808d8214: xor r8, rsi
    r8 = t134;

    // 0x1808d8217: imul r11, rbx
    r11 = t135;

    // 0x1808d8227: xor rax, r8
    rax = t136;

    // 0x1808d822a: sete cl
    rcx = t137;

    // 0x1808d8231: or rax, r9
    rax = t138;

    // 0x1808d8239: setne al
    rax = t139;

    // 0x1808d823c: add r11, rdx
    r11 = t140;

    // 0x1808d8246: and eax, dword ptr [rbp - 0x20]
    rax = t141;

    // 0x1808d825a: sub rcx, r11
    rcx = t142;

    // 0x1808d825d: imul rcx, rax
    rcx = t143;

    // 0x1808d8268: lea rax, [r11 + rcx]
    rax = t144;

    // 0x1808d827a: sub rcx, rax
    rcx = t145;

    // 0x1808d8281: mov rax, qword ptr [r14 + 0x80]
    rax = v2049;

    // 0x1808d829d: imul r14, rax
    r14 = t146;

    // 0x1808d82a1: mov r15, r14
    r15 = v4733;

    // 0x1808d82a4: shr r15, 0x1a
    r15 = t147;

    // 0x1808d82a8: lea r9d, [r14 + 0x3f]
    r9 = t148;

    // 0x1808d82b1: mov eax, r9d
    rax = t148;

    // 0x1808d82b4: and eax, esi
    rax = t149;

    // 0x1808d82bb: setb cl
    rcx = t150;

    // 0x1808d82be: lea eax, [rcx + r15]
    rax = t151;

    // 0x1808d82c9: sete dl
    rdx = t152;

    // 0x1808d82cc: and edx, ecx
    rdx = t153;

    // 0x1808d82d2: lea r12d, [r14 + rsi]
    r12 = t154;

    // 0x1808d82d6: mov ebx, r12d
    rbx = t154;

    // 0x1808d82d9: and ebx, esi
    rbx = t155;

    // 0x1808d82e5: setb r8b
    r8 = t156;

    // 0x1808d82e9: lea edi, [rax + r8]
    rdi = t157;

    // 0x1808d82f9: sete dl
    rdx = t158;

    // 0x1808d82fc: and edx, r8d
    rdx = t159;

    // 0x1808d82ff: lea r11d, [r8 + rax]
    r11 = t160;

    // 0x1808d8303: dec r11d
    r11 = t161;

    // 0x1808d8306: and r11d, esi
    r11 = t162;

    // 0x1808d830f: setne r10b
    r10 = t163;

    // 0x1808d8313: or r10d, edx
    r10 = t164;

    // 0x1808d831f: setne dl
    rdx = t165;

    // 0x1808d8322: add r15d, edx
    r15 = t166;

    // 0x1808d8325: mov eax, r15d
    rax = t166;

    // 0x1808d8328: neg eax
    rax = t167;

    // 0x1808d8334: setne r13b
    r13 = t168;

    // 0x1808d8338: sete dil
    rdi = t169;

    // 0x1808d833c: and edi, edx
    rdi = t170;

    // 0x1808d833e: or edi, r13d
    rdi = t171;

    // 0x1808d8346: or r9d, eax
    r9 = t172;

    // 0x1808d8349: sub r12d, r9d
    r12 = t173;

    // 0x1808d834c: not r9d
    r9 = t174;

    // 0x1808d834f: and r12d, esi
    r12 = t175;

    // 0x1808d8352: movzx r9d, r9w
    r9 = t176;

    // 0x1808d8362: seta al
    rax = t177;

    // 0x1808d8365: mov r13d, eax
    r13 = t178;

    // 0x1808d8368: sub r13d, r15d
    r13 = t179;

    // 0x1808d8375: sete r15b
    r15 = t180;

    // 0x1808d8379: add ecx, r8d
    rcx = t181;

    // 0x1808d837c: sub ecx, edx
    rcx = t182;

    // 0x1808d837e: and r15d, eax
    r15 = t183;

    // 0x1808d8381: add ecx, eax
    rcx = t184;

    // 0x1808d8388: seta al
    rax = t185;

    // 0x1808d838b: sub ecx, eax
    rcx = t186;

    // 0x1808d838d: mov edx, ecx
    rdx = t186;

    // 0x1808d838f: and edx, esi
    rdx = t187;

    // 0x1808d8391: mov r8, qword ptr [rbp - 0x50]
    r8 = v4849;

    // 0x1808d8395: sub r8d, eax
    r8 = t188;

    // 0x1808d839c: and esi, r8d
    rsi = t189;

    // 0x1808d83a4: seta r8b
    r8 = t190;

    // 0x1808d83a8: or r8d, r15d
    r8 = t191;

    // 0x1808d83ae: seta dl
    rdx = t192;

    // 0x1808d83b1: or al, dl
    rax = t193;

    // 0x1808d83b3: movzx eax, al
    rax = t194;

    // 0x1808d83b6: sub r10d, eax
    r10 = t195;

    // 0x1808d83c0: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4798;

    // 0x1808d83c4: lea eax, [r10 + rdx]
    rax = t196;

    // 0x1808d83c8: sub eax, edi
    rax = t197;

    // 0x1808d83ca: add eax, r8d
    rax = t198;

    // 0x1808d83cd: mov rsi, r14
    rsi = v4733;

    // 0x1808d83d0: shr r14, 0x34
    r14 = t199;

    // 0x1808d83d4: add r14d, edx
    r14 = t200;

    // 0x1808d83db: shl rcx, 0x1a
    rcx = t201;

    // 0x1808d83df: or r9, rcx
    r9 = t202;

    // 0x1808d83ec: and rdi, r9
    rdi = t203;

    // 0x1808d83ef: mov edx, eax
    rdx = t198;

    // 0x1808d83f1: shl rax, 0x34
    rax = t204;

    // 0x1808d83f5: or rdi, rax
    rdi = t205;

    // 0x1808d83f8: shr edx, 0xb
    rdx = t206;

    // 0x1808d83fb: and edx, 1
    rdx = t207;

    // 0x1808d83fe: shr rsi, 0x3f
    rsi = t208;

    // 0x1808d8402: mov eax, r14d
    rax = t200;

    // 0x1808d8405: shr eax, 0xb
    rax = t209;

    // 0x1808d8408: and eax, 1
    rax = t210;

    // 0x1808d840b: xor sil, al
    rsi = t211;

    // 0x1808d840e: mov r9d, eax
    r9 = t210;

    // 0x1808d8411: xor r9b, dl
    r9 = t212;

    // 0x1808d841e: mov r11, rdi
    r11 = v5348;

    // 0x1808d8421: xor r11, r8
    r11 = t213;

    // 0x1808d8424: imul r11, r8
    r11 = t214;

    // 0x1808d8428: mov rcx, r11
    rcx = v5423;

    // 0x1808d842b: shr rcx, 0x3c
    rcx = t215;

    // 0x1808d842f: mov r10, r11
    r10 = v5423;

    // 0x1808d8432: shr r10, 0x20
    r10 = t216;

    // 0x1808d8436: shr r10, cl
    r10 = t217;

    // 0x1808d8439: and r9b, sil
    r9 = t218;

    // 0x1808d843c: xor r9b, dl
    r9 = t219;

    // 0x1808d843f: xor r10, r11
    r10 = t220;

    // 0x1808d8442: imul r10, r8
    r10 = t221;

    // 0x1808d8450: mov r11, rdi
    r11 = v5348;

    // 0x1808d8453: xor r11, rdx
    r11 = t222;

    // 0x1808d8456: imul r11, rdx
    r11 = t223;

    // 0x1808d845a: mov rcx, r11
    rcx = v5488;

    // 0x1808d845d: shr rcx, 0x3c
    rcx = t224;

    // 0x1808d8461: mov r8, r11
    r8 = v5488;

    // 0x1808d8464: shr r8, 0x20
    r8 = t225;

    // 0x1808d8468: shr r8, cl
    r8 = t226;

    // 0x1808d846b: xor r8, r11
    r8 = t227;

    // 0x1808d846e: imul r8, rdx
    r8 = t228;

    // 0x1808d8472: xor r8, r10
    r8 = t229;

    // 0x1808d847f: mov rbx, rdi
    rbx = v5348;

    // 0x1808d8482: xor rbx, r11
    rbx = t230;

    // 0x1808d8485: imul rbx, r11
    rbx = t231;

    // 0x1808d8489: mov rcx, rbx
    rcx = v5546;

    // 0x1808d848c: shr rcx, 0x3c
    rcx = t232;

    // 0x1808d8490: mov rdx, rbx
    rdx = v5546;

    // 0x1808d8493: shr rdx, 0x20
    rdx = t233;

    // 0x1808d8497: shr rdx, cl
    rdx = t234;

    // 0x1808d84a4: xor r15, r8
    r15 = t235;

    // 0x1808d84a7: xor rdx, rbx
    rdx = t236;

    // 0x1808d84aa: imul rdx, r11
    rdx = t237;

    // 0x1808d84ae: xor rdx, r10
    rdx = t238;

    // 0x1808d84bb: xor rdi, r8
    rdi = t239;

    // 0x1808d84be: imul rdi, r8
    rdi = t240;

    // 0x1808d84c2: mov rcx, rdi
    rcx = v5611;

    // 0x1808d84c5: shr rcx, 0x3c
    rcx = t241;

    // 0x1808d84c9: mov r11, rdi
    r11 = v5611;

    // 0x1808d84cc: shr r11, 0x20
    r11 = t242;

    // 0x1808d84d0: shr r11, cl
    r11 = t243;

    // 0x1808d84dd: xor rcx, rdx
    rcx = t244;

    // 0x1808d84e0: or rcx, r15
    rcx = t245;

    // 0x1808d84e3: xor r11, rdi
    r11 = t246;

    // 0x1808d84e6: imul r11, r8
    r11 = t247;

    // 0x1808d84ea: xor r11, r10
    r11 = t248;

    // 0x1808d84f7: xor rdx, r11
    rdx = t249;

    // 0x1808d84fa: or rdx, rcx
    rdx = t250;

    // 0x1808d84fd: not r9b
    r9 = t251;

    // 0x1808d8500: setne cl
    rcx = t252;

    // 0x1808d8503: and cl, r9b
    rcx = t253;

    // 0x1808d8506: xor al, cl
    rax = t254;

    // 0x1808d8508: and al, sil
    rax = t255;

    // 0x1808d850b: xor al, cl
    rax = t256;

    // 0x1808d850d: movzx ecx, al
    rcx = t257;

    // 0x1808d8513: mov rax, qword ptr [rbp - 0x20]
    rax = v2902;

    // 0x1808d8517: and eax, ecx
    rax = t258;

    // 0x1808d851d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4697;

    // 0x1808d8521: imul rcx, rax
    rcx = t259;

    // 0x1808d8529: mov r9, qword ptr [rbp - 0x18]
    r9 = v4682;

    // 0x1808d852d: add r9, rcx
    r9 = t260;

    // 0x1808d8530: mov r10, qword ptr [rbp - 0x38]
    r10 = v2673;

    // 0x1808d8534: mov rax, qword ptr [r10 + 0x170]
    rax = v2411;

    // 0x1808d8545: mov rdi, rax
    rdi = v5783;

    // 0x1808d8548: mov r8, rax
    r8 = v5783;

    // 0x1808d854b: xor rdi, rdx
    rdi = v5785;

    // 0x1808d8552: mov rcx, rdi
    rcx = v5798;

    // 0x1808d8559: mov rax, rdi
    rax = v5798;

    // 0x1808d856d: sub r11, r9
    r11 = t261;

    // 0x1808d8581: mov rdi, r8
    rdi = v5789;

    // 0x1808d8584: mov r9, r8
    r9 = v5789;

    // 0x1808d8587: xor rdi, rdx
    rdi = v5848;

    // 0x1808d858e: mov rcx, rdi
    rcx = v5861;

    // 0x1808d8595: mov r8, rdi
    r8 = v5861;

    // 0x1808d85c0: mov r8, r9
    r8 = v5852;

    // 0x1808d85c3: mov r14, r9
    r14 = v5852;

    // 0x1808d85c6: xor r8, rdi
    r8 = v5917;

    // 0x1808d85cd: mov rcx, r8
    rcx = v5930;

    // 0x1808d85d4: mov r9, r8
    r9 = v5930;

    // 0x1808d85f5: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2796;

    // 0x1808d85fb: mov r15, qword ptr [rbp - 0x60]
    r15 = v2883;

    // 0x1808d8609: imul r11, rsi
    r11 = v5829;

    // 0x1808d8610: mov r12, qword ptr [r10]
    r12 = v2710;

    // 0x1808d861a: mov r9, qword ptr [r10 + 8]
    r9 = v2059;

    // 0x1808d862c: mov rdx, qword ptr [r10 + 0xc8]
    rdx = v2051;

    // 0x1808d863a: mov rdx, qword ptr [r10 + 0xf0]
    rdx = v2247;

    // 0x1808d867c: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2951;

    // 0x1808d8688: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3325;

    // 0x1808d8693: mov r8, qword ptr [rbp - 0x130]
    r8 = v3409;

    // 0x1808d86ab: mov r8, qword ptr [rbp - 0x138]
    r8 = v3424;

    // 0x1808d86b7: mov r8, qword ptr [rbp - 0x100]
    r8 = v3719;

    // 0x1808d86c2: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3744;

    // 0x1808d86dc: mov r10, r14
    r10 = v5921;

    // 0x1808d86df: mov rsi, r14
    rsi = v5921;

    // 0x1808d86e9: xor r10, r8
    r10 = v6213;

    // 0x1808d86f0: mov rcx, r10
    rcx = v6237;

    // 0x1808d86f7: mov rbx, r10
    rbx = v6237;

    // 0x1808d8701: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3759;

    // 0x1808d870c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3804;

    // 0x1808d8710: mov r14, qword ptr [rbp - 0x120]
    r14 = v3774;

    // 0x1808d874d: xor rsi, r8
    rsi = v6347;

    // 0x1808d8754: mov rcx, rsi
    rcx = v6356;

    // 0x1808d875b: mov rdi, rsi
    rdi = v6356;

    // 0x1808d876f: mov rax, rdi
    rax = v6396;

    // 0x1808d8772: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4619;

    // 0x1808d8779: sub rax, r14
    rax = t262;

    // 0x1808d877c: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4667;

    // 0x1808d8783: sub rax, r8
    rax = t263;

    // 0x1808d8786: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5756;

    // 0x1808d878a: sub rax, rdx
    rax = t264;

    // 0x1808d878d: sub rax, r11
    rax = t265;

    // 0x1808d879a: add rcx, rax
    rcx = t266;

    // 0x1808d879d: add r14, r12
    r14 = t267;

    // 0x1808d87a0: add r14, r8
    r14 = t268;

    // 0x1808d87a3: add r14, rdx
    r14 = t269;

    // 0x1808d87a6: add r14, r11
    r14 = t270;

    // 0x1808d87ad: add r14, rcx
    r14 = v6477;

    // 0x1808d87ba: mov r8, r9
    r8 = v6036;

    // 0x1808d87bd: imul r8, rax
    r8 = t271;

    // 0x1808d87cb: sete cl
    rcx = t272;

    // 0x1808d87ce: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4595;

    // 0x1808d87d2: and edx, ecx
    rdx = t273;

    // 0x1808d87d4: mov r13, qword ptr [rbp - 0x158]
    r13 = v2927;

    // 0x1808d87db: or rdx, r13
    rdx = v6525;

    // 0x1808d87e2: mov r11, qword ptr [rbp - 0x20]
    r11 = v5736;

    // 0x1808d87e6: mov rsi, r11
    rsi = v6552;

    // 0x1808d87e9: or rsi, rdx
    rsi = t274;

    // 0x1808d87ec: mov rbx, rsi
    rbx = v6556;

    // 0x1808d87ef: imul rbx, r9
    rbx = t275;

    // 0x1808d8801: imul rcx, rbx
    rcx = t276;

    // 0x1808d8805: add rcx, r8
    rcx = t277;

    // 0x1808d8808: imul r9, r15
    r9 = t278;

    // 0x1808d8810: imul r8, rbx
    r8 = t279;

    // 0x1808d8814: mov rbx, qword ptr [rbp - 0x148]
    rbx = v2792;

    // 0x1808d881f: mov rax, qword ptr [rbp - 0x140]
    rax = v3543;

    // 0x1808d8826: add rax, r9
    rax = t280;

    // 0x1808d8829: add rbx, r9
    rbx = t281;

    // 0x1808d882c: add rax, r8
    rax = t282;

    // 0x1808d882f: add rbx, r8
    rbx = t283;

    // 0x1808d8832: mov r15, qword ptr [rbp - 0x18]
    r15 = v5999;

    // 0x1808d8836: imul rax, r15
    rax = v6619;

    // 0x1808d883a: add rcx, rax
    rcx = t284;

    // 0x1808d883d: sub rbx, rax
    rbx = t285;

    // 0x1808d884a: add rdx, rbx
    rdx = t286;

    // 0x1808d8851: add rdx, rcx
    rdx = v6641;

    // 0x1808d885e: add rax, r14
    rax = t287;

    // 0x1808d8861: add rax, 0x55ca1
    rax = t288;

    // 0x1808d886b: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x1808d8882: mov rax, qword ptr [rbp - 0x110]
    rax = v3983;

    // 0x1808d8889: mov r8, rax
    r8 = v6734;

    // 0x1808d888c: imul r8, rdx
    r8 = t289;

    // 0x1808d8890: imul rsi, rax
    rsi = t290;

    // 0x1808d88a2: imul r14, rsi
    r14 = t291;

    // 0x1808d88a6: add r14, r8
    r14 = t292;

    // 0x1808d88a9: imul rax, rbx
    rax = t293;

    // 0x1808d88b1: imul r8, rsi
    r8 = t294;

    // 0x1808d88b5: add r8, rax
    r8 = t295;

    // 0x1808d88b8: mov rax, qword ptr [rbp - 0x70]
    rax = v3804;

    // 0x1808d88bc: lea rsi, [r8 + rax]
    rsi = t296;

    // 0x1808d88c0: imul rax, rdx
    rax = t297;

    // 0x1808d88c4: add rax, r8
    rax = t298;

    // 0x1808d88c7: imul rsi, r15
    rsi = v6782;

    // 0x1808d88cb: sub rax, rsi
    rax = t299;

    // 0x1808d88ce: add rsi, r14
    rsi = t300;

    // 0x1808d88d5: add rsi, rax
    rsi = v6808;

    // 0x1808d88dd: mov r14, qword ptr [rbp - 0xf0]
    r14 = v4235;

    // 0x1808d88e4: mov r8, r14
    r8 = v6839;

    // 0x1808d88e7: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4716;

    // 0x1808d88ee: imul r8, rcx
    r8 = t301;

    // 0x1808d88fc: imul rsi, r8
    rsi = t302;

    // 0x1808d890a: imul rdx, r8
    rdx = t303;

    // 0x1808d890e: add rsi, rcx
    rsi = t304;

    // 0x1808d891b: imul r8, rcx
    r8 = t305;

    // 0x1808d891f: add r8, rdx
    r8 = t306;

    // 0x1808d8922: mov rax, qword ptr [rbp - 0xe8]
    rax = v4639;

    // 0x1808d8929: imul r8, rax
    r8 = t307;

    // 0x1808d892d: add rsi, r8
    rsi = t308;

    // 0x1808d8930: sub rdx, r8
    rdx = t309;

    // 0x1808d893d: imul r8, rcx
    r8 = t310;

    // 0x1808d8941: add r8, rdx
    r8 = t311;

    // 0x1808d8944: imul r8, r11
    r8 = t312;

    // 0x1808d8948: add rsi, r8
    rsi = t313;

    // 0x1808d894b: add r8, rcx
    r8 = t314;

    // 0x1808d8958: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2796;

    // 0x1808d895f: add rbx, rdx
    rbx = t315;

    // 0x1808d8962: sub rbx, r8
    rbx = t316;

    // 0x1808d896f: add r8, rbx
    r8 = t317;

    // 0x1808d8972: mov rdx, r10
    rdx = v6340;

    // 0x1808d8975: or rdx, r15
    rdx = v6635;

    // 0x1808d8978: imul r8, rdx
    r8 = v6968;

    // 0x1808d897c: add r8, rsi
    r8 = t318;

    // 0x1808d8987: mov ebx, dword ptr [rbp - 0x54]
    rbx = t257;

    // 0x1808d898a: not bl
    rbx = t319;

    // 0x1808d898c: mov rsi, r13
    rsi = v6532;

    // 0x1808d898f: or sil, bl
    rsi = t320;

    // 0x1808d899d: and r8d, eax
    r8 = t321;

    // 0x1808d89a0: movzx esi, sil
    rsi = t322;

    // 0x1808d89a4: and esi, 1
    rsi = t323;

    // 0x1808d89a7: and r8d, esi
    r8 = t324;

    // 0x1808d89aa: or r8d, r10d
    r8 = t324;

    // 0x1808d89b7: mov r9, qword ptr [rbp - 0x88]
    r9 = v6038;

    // 0x1808d89c6: add rbx, r9
    rbx = v7071;

    // 0x1808d89d1: mov rcx, r14
    rcx = v6839;

    // 0x1808d89d4: mov r8, r14
    r8 = v6839;

    // 0x1808d89d7: mov r9, qword ptr [rbp - 0x90]
    r9 = v6051;

    // 0x1808d89de: imul r8, r9
    r8 = t325;

    // 0x1808d89ec: imul rbx, r8
    rbx = t326;

    // 0x1808d89f0: add rbx, r9
    rbx = t327;

    // 0x1808d89fd: imul r14, r9
    r14 = t328;

    // 0x1808d8a0b: imul r15, r8
    r15 = t329;

    // 0x1808d8a0f: add r14, r15
    r14 = t330;

    // 0x1808d8a12: mov r8, r11
    r8 = v6552;

    // 0x1808d8a15: or r8, rax
    r8 = t331;

    // 0x1808d8a18: mov r9, rax
    r9 = v6883;

    // 0x1808d8a1b: imul r14, r8
    r14 = t332;

    // 0x1808d8a1f: add rbx, r14
    rbx = t333;

    // 0x1808d8a22: sub r15, r14
    r15 = t334;

    // 0x1808d8a25: imul r15, rdx
    r15 = v7167;

    // 0x1808d8a29: add r15, rbx
    r15 = t335;

    // 0x1808d8a34: mov rbx, rcx
    rbx = v7100;

    // 0x1808d8a37: mov rax, qword ptr [rbp - 0xa0]
    rax = v6064;

    // 0x1808d8a3e: imul rbx, rax
    rbx = t336;

    // 0x1808d8a4c: imul r14, rbx
    r14 = t337;

    // 0x1808d8a50: add r14, rax
    r14 = t338;

    // 0x1808d8a5d: imul r15, rax
    r15 = t339;

    // 0x1808d8a6b: imul r13, rbx
    r13 = t340;

    // 0x1808d8a6f: add r15, r13
    r15 = t341;

    // 0x1808d8a72: imul r15, r8
    r15 = t342;

    // 0x1808d8a76: add r14, r15
    r14 = t343;

    // 0x1808d8a79: sub r13, r15
    r13 = t344;

    // 0x1808d8a7c: imul r13, rdx
    r13 = v7252;

    // 0x1808d8a80: add r13, r14
    r13 = t345;

    // 0x1808d8a8b: mov r8, qword ptr [rbp - 0x168]
    r8 = v2794;

    // 0x1808d8a92: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3325;

    // 0x1808d8a96: sub rbx, r8
    rbx = t346;

    // 0x1808d8a99: imul rbx, rdx
    rbx = v7287;

    // 0x1808d8a9d: add rbx, r8
    rbx = t347;

    // 0x1808d8aa8: mov rax, qword ptr [rbp - 0x40]
    rax = v6534;

    // 0x1808d8aac: and eax, esi
    rax = t348;

    // 0x1808d8aae: or rax, rdx
    rax = t349;

    // 0x1808d8ab1: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3791;

    // 0x1808d8ab8: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6120;

    // 0x1808d8abc: sub rdx, rsi
    rdx = v7335;

    // 0x1808d8abf: imul rax, rdx
    rax = t350;

    // 0x1808d8ac3: add rax, rsi
    rax = v7347;

    // 0x1808d8ace: mov r8, rcx
    r8 = v7100;

    // 0x1808d8ad1: mov r15, rcx
    r15 = v7100;

    // 0x1808d8ad4: mov rax, qword ptr [rbp - 0x98]
    rax = v5921;

    // 0x1808d8afb: add rdx, rax
    rdx = v7374;

    // 0x1808d8b0c: add r8, rsi
    r8 = v7388;

    // 0x1808d8b13: add rdx, r8
    rdx = v7414;

    // 0x1808d8b16: sub rsi, r8
    rsi = v7388;

    // 0x1808d8b27: add r8, rsi
    r8 = v7426;

    // 0x1808d8b2a: mov rbx, r11
    rbx = v6552;

    // 0x1808d8b31: add rdx, r8
    rdx = v7450;

    // 0x1808d8b34: sub rsi, r8
    rsi = v7426;

    // 0x1808d8b45: add r8, rsi
    r8 = v7462;

    // 0x1808d8b48: mov r14, qword ptr [rbp - 0x18]
    r14 = v5999;

    // 0x1808d8b50: add rdx, rsi
    rdx = v7486;

    // 0x1808d8b53: sub r8, rsi
    r8 = v7476;

    // 0x1808d8b5a: add r8, rdx
    r8 = v7490;

    // 0x1808d8b5d: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3457;

    // 0x1808d8b61: mov r11, qword ptr [rbp - 0xb0]
    r11 = v6090;

    // 0x1808d8b68: sub rdx, r11
    rdx = v7518;

    // 0x1808d8b6b: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3476;

    // 0x1808d8b6f: mov rax, qword ptr [rbp - 0xb8]
    rax = v6077;

    // 0x1808d8b76: sbb rsi, rax
    rsi = v7530;

    // 0x1808d8b81: mov r8, qword ptr [rbp - 0x60]
    r8 = v2883;

    // 0x1808d8b94: add rdx, r11
    rdx = v7520;

    // 0x1808d8baa: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5171;

    // 0x1808d8bae: shl rcx, 0x1a
    rcx = t351;

    // 0x1808d8bb2: mov rax, qword ptr [rbp - 0x128]
    rax = v5030;

    // 0x1808d8bb9: or rax, rcx
    rax = t352;

    // 0x1808d8bbc: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5297;

    // 0x1808d8bc0: add ecx, dword ptr [rbp - 0x108]
    rcx = t353;

    // 0x1808d8bd0: and rsi, rax
    rsi = t354;

    // 0x1808d8bd3: shl rcx, 0x34
    rcx = t355;

    // 0x1808d8bd7: or rsi, rcx
    rsi = t356;

    // 0x1808d8be8: imul r8, rsi
    r8 = t357;

    // 0x1808d8bf6: imul r11, rsi
    r11 = t358;

    // 0x1808d8bfa: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6103;

    // 0x1808d8c01: sub r8, rcx
    r8 = v7671;

    // 0x1808d8c04: imul r8, r9
    r8 = t359;

    // 0x1808d8c08: sub r11, rcx
    r11 = v7677;

    // 0x1808d8c0b: sub r11, r8
    r11 = t360;

    // 0x1808d8c0e: mov rax, rbx
    rax = v7448;

    // 0x1808d8c11: imul r11, rbx
    r11 = t361;

    // 0x1808d8c15: add r11, r8
    r11 = t362;

    // 0x1808d8c18: lea rsi, [r11 + rcx]
    rsi = v7717;

    // 0x1808d8c20: sub rcx, r11
    rcx = t363;

    // 0x1808d8c23: neg r11
    r11 = t363;

    // 0x1808d8c26: imul r11, r14
    r11 = v7739;

    // 0x1808d8c2a: mov rbx, r14
    rbx = v7484;

    // 0x1808d8c2d: add rsi, r11
    rsi = t364;

    // 0x1808d8c30: sub rcx, r11
    rcx = t365;

    // 0x1808d8c37: add rcx, rsi
    rcx = v7753;

    // 0x1808d8c4c: add rdx, qword ptr [rbp - 0x180]
    rdx = t366;

    // 0x1808d8c53: mov r11, qword ptr [rbp - 0x178]
    r11 = v3262;

    // 0x1808d8c5a: imul rdx, r11
    rdx = t367;

    // 0x1808d8c68: sub rsi, rdx
    rsi = t368;

    // 0x1808d8c6b: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4144;

    // 0x1808d8c72: imul rsi, rcx
    rsi = v7810;

    // 0x1808d8c76: add rsi, rdx
    rsi = t369;

    // 0x1808d8c79: mov r8, qword ptr [rbp - 0x160]
    r8 = v4266;

    // 0x1808d8c80: sub r8, rsi
    r8 = t370;

    // 0x1808d8c8d: add rdx, r8
    rdx = t371;

    // 0x1808d8c90: imul rdx, r15
    rdx = t372;

    // 0x1808d8c94: add rdx, rsi
    rdx = t373;

    // 0x1808d8ca1: sub rsi, rdx
    rsi = t374;

    // 0x1808d8ca4: mov r14, r9
    r14 = v7153;

    // 0x1808d8ca7: imul rsi, r9
    rsi = t375;

    // 0x1808d8cb5: sub r9, rdx
    r9 = t376;

    // 0x1808d8cb8: sub r9, rsi
    r9 = t377;

    // 0x1808d8cbb: imul r9, rax
    r9 = t378;

    // 0x1808d8cbf: sub rdi, rdx
    rdi = t379;

    // 0x1808d8cc2: sub rdi, rsi
    rdi = t380;

    // 0x1808d8cc5: sub rdi, r9
    rdi = t381;

    // 0x1808d8cd2: add r8, rdi
    r8 = t382;

    // 0x1808d8cd5: add rdx, qword ptr [rbp - 0xc0]
    rdx = t383;

    // 0x1808d8cdc: add rdx, rsi
    rdx = t384;

    // 0x1808d8cdf: add rdx, r9
    rdx = t385;

    // 0x1808d8cec: add rsi, rdx
    rsi = t386;

    // 0x1808d8cf3: add rsi, r8
    rsi = v7962;

    // 0x1808d8d08: imul rsi, r11
    rsi = t387;

    // 0x1808d8d16: add rdx, rsi
    rdx = t388;

    // 0x1808d8d19: imul rdx, rcx
    rdx = v8001;

    // 0x1808d8d1d: sub rsi, rdx
    rsi = t389;

    // 0x1808d8d2a: add rcx, rsi
    rcx = t390;

    // 0x1808d8d2d: imul rcx, r15
    rcx = t391;

    // 0x1808d8d31: sub rsi, rcx
    rsi = t392;

    // 0x1808d8d3e: lea r8, [rsi + rdi]
    r8 = t393;

    // 0x1808d8d42: imul r8, r14
    r8 = t394;

    // 0x1808d8d46: sub rsi, r8
    rsi = t395;

    // 0x1808d8d53: add r9, rsi
    r9 = t396;

    // 0x1808d8d56: imul r9, rax
    r9 = t397;

    // 0x1808d8d5a: sub rsi, r9
    rsi = t398;

    // 0x1808d8d67: add r11, rsi
    r11 = t399;

    // 0x1808d8d6a: imul r11, rbx
    r11 = v8083;

    // 0x1808d8d6e: sub rsi, r11
    rsi = t400;

    // 0x1808d8d71: add rsi, rdi
    rsi = t401;

    // 0x1808d8d78: add rdx, qword ptr [rbp - 0x188]
    rdx = t402;

    // 0x1808d8d7f: add rdx, rcx
    rdx = t403;

    // 0x1808d8d82: add rdx, r8
    rdx = t404;

    // 0x1808d8d85: add rdx, r9
    rdx = t405;

    // 0x1808d8d88: add rdx, r11
    rdx = t406;

    // 0x1808d8d8b: add rdx, rsi
    rdx = v8147;

    // 0x1808d8d98: add rax, rdx
    rax = t407;

    // 0x1808d8d9b: add rax, qword ptr [rbp - 0x10]
    rax = t408;

    // 0x1808d8da6: pop rbp
    rbp = v2057;

    // 0x1803a36a3: mov rsp, r12
    rsp = v6708;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6671;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6820;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6989;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7081;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7179;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7264;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7299;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7351;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7510;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7773;

    // 0x180185a9d: mov rsi, rdx
    rsi = v8223;

    // 0x180185aa0: mov rbx, rcx
    rbx = v8221;

    // 0x180185aad: mov rdx, rcx
    rdx = v8221;

    // 0x180185ab0: imul rdx, rax
    rdx = t409;

    // 0x180185ab4: mov r15, rdx
    r15 = v8373;

    // 0x180185ab7: shr r15, 0x20
    r15 = t410;

    // 0x180185abb: mov rcx, rdx
    rcx = v8373;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t411;

    // 0x180185ac2: shr r15, cl
    r15 = t412;

    // 0x180185ac5: xor r15, rdx
    r15 = t413;

    // 0x180185ac8: imul r15, rax
    r15 = t414;

    // 0x180185acc: xor r15, rbx
    r15 = t415;

    // 0x180185ad9: imul rax, r15
    rax = t416;

    // 0x180185ae4: neg rax
    rax = t417;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t418;

    // 0x180185b00: neg rax
    rax = t419;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t420;

    // 0x180185b1c: neg rax
    rax = t421;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t422;

    // 0x180185b38: neg rax
    rax = t423;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t424;

    // 0x180185b57: xor r8, rbx
    r8 = t425;

    // 0x180185b5a: xor r8, rax
    r8 = t426;

    // 0x180185b67: imul rax, r15
    rax = t427;

    // 0x180185b72: sub r9, rax
    r9 = t428;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t429;
    *(uint8_t*)0x7fff001fee4e = t430;
    *(uint8_t*)0x7fff001fee4d = t431;
    *(uint8_t*)0x7fff001fee4c = t432;
    *(uint8_t*)0x7fff001fee4b = t433;
    *(uint8_t*)0x7fff001fee4a = t434;
    *(uint8_t*)0x7fff001fee49 = t435;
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
    *(uint8_t*)0x7fff001fee7f = t436;
    *(uint8_t*)0x7fff001fee7e = t437;
    *(uint8_t*)0x7fff001fee7d = t438;
    *(uint8_t*)0x7fff001fee7c = t439;
    *(uint8_t*)0x7fff001fee7b = t440;
    *(uint8_t*)0x7fff001fee7a = t441;
    *(uint8_t*)0x7fff001fee79 = t442;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t443;
    *(uint8_t*)0x7fff001fee26 = t444;
    *(uint8_t*)0x7fff001fee25 = t445;
    *(uint8_t*)0x7fff001fee24 = t446;
    *(uint8_t*)0x7fff001fee23 = t447;
    *(uint8_t*)0x7fff001fee22 = t448;
    *(uint8_t*)0x7fff001fee21 = t449;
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
    *(uint8_t*)0x7fff001feebf = t450;
    *(uint8_t*)0x7fff001feebe = t451;
    *(uint8_t*)0x7fff001feebd = t452;
    *(uint8_t*)0x7fff001feebc = t453;
    *(uint8_t*)0x7fff001feebb = t454;
    *(uint8_t*)0x7fff001feeba = t455;
    *(uint8_t*)0x7fff001feeb9 = t456;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t457;
    *(uint8_t*)0x7fff001feec6 = t458;
    *(uint8_t*)0x7fff001feec5 = t459;
    *(uint8_t*)0x7fff001feec4 = t460;
    *(uint8_t*)0x7fff001feec3 = t461;
    *(uint8_t*)0x7fff001feec2 = t462;
    *(uint8_t*)0x7fff001feec1 = t463;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t464;
    *(uint8_t*)0x7fff001feee6 = t465;
    *(uint8_t*)0x7fff001feee5 = t466;
    *(uint8_t*)0x7fff001feee4 = t467;
    *(uint8_t*)0x7fff001feee3 = t468;
    *(uint8_t*)0x7fff001feee2 = t469;
    *(uint8_t*)0x7fff001feee1 = t470;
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
    *(uint8_t*)0x7fff001feeff = t471;
    *(uint8_t*)0x7fff001feefe = t472;
    *(uint8_t*)0x7fff001feefd = t473;
    *(uint8_t*)0x7fff001feefc = t474;
    *(uint8_t*)0x7fff001feefb = t475;
    *(uint8_t*)0x7fff001feefa = t476;
    *(uint8_t*)0x7fff001feef9 = t477;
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
    *(uint8_t*)0x7fff001fef0f = t478;
    *(uint8_t*)0x7fff001fef0e = t479;
    *(uint8_t*)0x7fff001fef0d = t480;
    *(uint8_t*)0x7fff001fef0c = t481;
    *(uint8_t*)0x7fff001fef0b = t482;
    *(uint8_t*)0x7fff001fef0a = t483;
    *(uint8_t*)0x7fff001fef09 = t484;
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
    *(uint8_t*)0x7fff001fef37 = t485;
    *(uint8_t*)0x7fff001fef36 = t486;
    *(uint8_t*)0x7fff001fef35 = t487;
    *(uint8_t*)0x7fff001fef34 = t488;
    *(uint8_t*)0x7fff001fef33 = t489;
    *(uint8_t*)0x7fff001fef32 = t490;
    *(uint8_t*)0x7fff001fef31 = t491;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t492;
    *(uint8_t*)0x7fff001fef66 = t493;
    *(uint8_t*)0x7fff001fef65 = t494;
    *(uint8_t*)0x7fff001fef64 = t495;
    *(uint8_t*)0x7fff001fef63 = t496;
    *(uint8_t*)0x7fff001fef62 = t497;
    *(uint8_t*)0x7fff001fef61 = t498;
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
    *(uint8_t*)0x7fff001fef7f = t499;
    *(uint8_t*)0x7fff001fef7e = t500;
    *(uint8_t*)0x7fff001fef7d = t501;
    *(uint8_t*)0x7fff001fef7c = t502;
    *(uint8_t*)0x7fff001fef7b = t503;
    *(uint8_t*)0x7fff001fef7a = t504;
    *(uint8_t*)0x7fff001fef79 = t505;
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
    *(uint8_t*)0x7fff001fefbf = t506;
    *(uint8_t*)0x7fff001fefbe = t507;
    *(uint8_t*)0x7fff001fefbd = t508;
    *(uint8_t*)0x7fff001fefbc = t509;
    *(uint8_t*)0x7fff001fefbb = t510;
    *(uint8_t*)0x7fff001fefba = t511;
    *(uint8_t*)0x7fff001fefb9 = t512;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b1ba7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18001dae3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18001daf4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1808d7bec: push rbp
    *(uint8_t*)0x7fff001fee37 = t506;
    *(uint8_t*)0x7fff001fee36 = t507;
    *(uint8_t*)0x7fff001fee35 = t508;
    *(uint8_t*)0x7fff001fee34 = t509;
    *(uint8_t*)0x7fff001fee33 = t510;
    *(uint8_t*)0x7fff001fee32 = t511;
    *(uint8_t*)0x7fff001fee31 = t512;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1808d7c12: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x1808d7c4d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xcd0af89400a1eab;

    // 0x1808d7c50: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1808d7c61: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xcd0af89400a1eac;

    // 0x1808d7c74: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1f3d3eb62bfa3e9a;

    // 0x1808d7c7b: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2902;

    // 0x1808d7c89: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1f3d3eb62bfa3e99;

    // 0x1808d7c94: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v2927;

    // 0x1808d7ca5: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2951;

    // 0x1808d7d62: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = t513;
    *(uint8_t*)0x7fff001fecce = t514;
    *(uint8_t*)0x7fff001feccd = t515;
    *(uint8_t*)0x7fff001feccc = t516;
    *(uint8_t*)0x7fff001feccb = t517;
    *(uint8_t*)0x7fff001fecca = t518;
    *(uint8_t*)0x7fff001fecc9 = t519;
    *(uint64_t*)0x7fff001fecc8 = v2794;

    // 0x1808d7d95: cmp r8, rcx
    *(bytes<0>*)<sym> = t520;

    // 0x1808d7da0: and ecx, edx
    *(bytes<0>*)<sym> = t521;

    // 0x1808d7da5: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v2792;

    // 0x1808d7dec: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3325;

    // 0x1808d7e1e: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t522;
    *(uint8_t*)0x7fff001fecbe = t523;
    *(uint8_t*)0x7fff001fecbd = t524;
    *(uint8_t*)0x7fff001fecbc = t525;
    *(uint8_t*)0x7fff001fecbb = t526;
    *(uint8_t*)0x7fff001fecba = t527;
    *(uint8_t*)0x7fff001fecb9 = t528;
    *(uint64_t*)0x7fff001fecb8 = v3262;

    // 0x1808d7e29: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t529;
    *(uint8_t*)0x7fff001fecae = t530;
    *(uint8_t*)0x7fff001fecad = t531;
    *(uint8_t*)0x7fff001fecac = t532;
    *(uint8_t*)0x7fff001fecab = t533;
    *(uint8_t*)0x7fff001fecaa = t534;
    *(uint8_t*)0x7fff001feca9 = t535;
    *(uint64_t*)0x7fff001feca8 = v3390;

    // 0x1808d7e34: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v3409;

    // 0x1808d7e3f: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v3424;

    // 0x1808d7e63: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3457;

    // 0x1808d7e6b: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3476;

    // 0x1808d7eaf: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xf1;
    *(uint64_t*)0x7fff001fecf0 = v3543;

    // 0x1808d7f3c: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = t536;
    *(uint8_t*)0x7fff001fecb6 = t537;
    *(uint8_t*)0x7fff001fecb5 = t538;
    *(uint8_t*)0x7fff001fecb4 = t539;
    *(uint8_t*)0x7fff001fecb3 = t540;
    *(uint8_t*)0x7fff001fecb2 = t541;
    *(uint8_t*)0x7fff001fecb1 = t542;
    *(uint64_t*)0x7fff001fecb0 = v3690;

    // 0x1808d7f43: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2883;

    // 0x1808d7f4b: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x5;
    *(uint64_t*)0x7fff001fed30 = v3719;

    // 0x1808d7f60: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x5;
    *(uint64_t*)0x7fff001fed38 = v3744;

    // 0x1808d7f6b: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3;
    *(uint64_t*)0x7fff001fed18 = v3759;

    // 0x1808d7f76: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v3774;

    // 0x1808d7f88: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t543;
    *(uint8_t*)0x7fff001fece6 = t544;
    *(uint8_t*)0x7fff001fece5 = t545;
    *(uint8_t*)0x7fff001fece4 = t546;
    *(uint8_t*)0x7fff001fece3 = t547;
    *(uint8_t*)0x7fff001fece2 = t548;
    *(uint8_t*)0x7fff001fece1 = t549;
    *(uint64_t*)0x7fff001fece0 = v3791;

    // 0x1808d7f92: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t550;
    *(uint8_t*)0x7fff001fedc6 = t551;
    *(uint8_t*)0x7fff001fedc5 = t552;
    *(uint8_t*)0x7fff001fedc4 = t553;
    *(uint8_t*)0x7fff001fedc3 = t554;
    *(uint8_t*)0x7fff001fedc2 = t555;
    *(uint8_t*)0x7fff001fedc1 = t556;
    *(uint64_t*)0x7fff001fedc0 = v3804;

    // 0x1808d7fb3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2a1edc0548fcb772;

    // 0x1808d7fb6: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0xd8;
    *(uint8_t*)0x7fff001fedee = 0x99;
    *(uint8_t*)0x7fff001feded = 0x42;
    *(uint8_t*)0x7fff001fedec = 0xdd;
    *(uint8_t*)0x7fff001fedeb = 0x6b;
    *(uint8_t*)0x7fff001fedea = 0x2e;
    *(uint8_t*)0x7fff001fede9 = 0xb1;
    *(uint64_t*)0x7fff001fede8 = v2796;

    // 0x1808d807c: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t557;
    *(uint8_t*)0x7fff001fed26 = t558;
    *(uint8_t*)0x7fff001fed25 = t559;
    *(uint8_t*)0x7fff001fed24 = t560;
    *(uint8_t*)0x7fff001fed23 = t561;
    *(uint8_t*)0x7fff001fed22 = t562;
    *(uint8_t*)0x7fff001fed21 = t563;
    *(uint64_t*)0x7fff001fed20 = v3983;

    // 0x1808d80b8: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4144;

    // 0x1808d8102: and r10d, esi
    *(bytes<0>*)<sym> = t564;

    // 0x1808d8108: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t565;
    *(uint8_t*)0x7fff001fed46 = t566;
    *(uint8_t*)0x7fff001fed45 = t567;
    *(uint8_t*)0x7fff001fed44 = t568;
    *(uint8_t*)0x7fff001fed43 = t569;
    *(uint8_t*)0x7fff001fed42 = t570;
    *(uint8_t*)0x7fff001fed41 = t571;
    *(uint64_t*)0x7fff001fed40 = v4235;

    // 0x1808d8119: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = t572;
    *(uint8_t*)0x7fff001fecd6 = t573;
    *(uint8_t*)0x7fff001fecd5 = t574;
    *(uint8_t*)0x7fff001fecd4 = t575;
    *(uint8_t*)0x7fff001fecd3 = t576;
    *(uint8_t*)0x7fff001fecd2 = t577;
    *(uint8_t*)0x7fff001fecd1 = t578;
    *(uint64_t*)0x7fff001fecd0 = v4266;

    // 0x1808d81e4: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t579;
    *(uint8_t*)0x7fff001fed5e = t580;
    *(uint8_t*)0x7fff001fed5d = t581;
    *(uint8_t*)0x7fff001fed5c = t582;
    *(uint8_t*)0x7fff001fed5b = t583;
    *(uint8_t*)0x7fff001fed5a = t584;
    *(uint8_t*)0x7fff001fed59 = t585;
    *(uint64_t*)0x7fff001fed58 = v4499;

    // 0x1808d822d: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4595;

    // 0x1808d823f: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t586;
    *(uint8_t*)0x7fff001fed6e = t587;
    *(uint8_t*)0x7fff001fed6d = t588;
    *(uint8_t*)0x7fff001fed6c = t589;
    *(uint8_t*)0x7fff001fed6b = t590;
    *(uint8_t*)0x7fff001fed6a = t591;
    *(uint8_t*)0x7fff001fed69 = t592;
    *(uint64_t*)0x7fff001fed68 = v4619;

    // 0x1808d8246: and eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t593;

    // 0x1808d8249: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t594;
    *(uint8_t*)0x7fff001fed4e = t595;
    *(uint8_t*)0x7fff001fed4d = t596;
    *(uint8_t*)0x7fff001fed4c = t597;
    *(uint8_t*)0x7fff001fed4b = t598;
    *(uint8_t*)0x7fff001fed4a = t599;
    *(uint8_t*)0x7fff001fed49 = t600;
    *(uint64_t*)0x7fff001fed48 = v4639;

    // 0x1808d8261: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t601;
    *(uint8_t*)0x7fff001fed66 = t602;
    *(uint8_t*)0x7fff001fed65 = t603;
    *(uint8_t*)0x7fff001fed64 = t604;
    *(uint8_t*)0x7fff001fed63 = t605;
    *(uint8_t*)0x7fff001fed62 = t606;
    *(uint8_t*)0x7fff001fed61 = t607;
    *(uint64_t*)0x7fff001fed60 = v4667;

    // 0x1808d826c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t608;
    *(uint8_t*)0x7fff001fee1e = t609;
    *(uint8_t*)0x7fff001fee1d = t610;
    *(uint8_t*)0x7fff001fee1c = t611;
    *(uint8_t*)0x7fff001fee1b = t612;
    *(uint8_t*)0x7fff001fee1a = t613;
    *(uint8_t*)0x7fff001fee19 = t614;
    *(uint64_t*)0x7fff001fee18 = v4682;

    // 0x1808d827d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t615;
    *(uint8_t*)0x7fff001fee26 = t616;
    *(uint8_t*)0x7fff001fee25 = t617;
    *(uint8_t*)0x7fff001fee24 = t618;
    *(uint8_t*)0x7fff001fee23 = t619;
    *(uint8_t*)0x7fff001fee22 = t620;
    *(uint8_t*)0x7fff001fee21 = t621;
    *(uint64_t*)0x7fff001fee20 = v4697;

    // 0x1808d8288: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t622;
    *(uint8_t*)0x7fff001fed56 = t623;
    *(uint8_t*)0x7fff001fed55 = t624;
    *(uint8_t*)0x7fff001fed54 = t625;
    *(uint8_t*)0x7fff001fed53 = t626;
    *(uint8_t*)0x7fff001fed52 = t627;
    *(uint8_t*)0x7fff001fed51 = t628;
    *(uint64_t*)0x7fff001fed50 = v4716;

    // 0x1808d82a8: lea r9d, [r14 + 0x3f]
    *(bytes<0>*)<sym> = t629;

    // 0x1808d82b4: and eax, esi
    *(bytes<0>*)<sym> = t630;

    // 0x1808d82b8: cmp eax, 0x3f
    *(bytes<0>*)<sym> = t631;

    // 0x1808d82be: lea eax, [rcx + r15]
    *(bytes<0>*)<sym> = t632;

    // 0x1808d82c4: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t633;

    // 0x1808d82cc: and edx, ecx
    *(bytes<0>*)<sym> = t634;

    // 0x1808d82ce: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t635;
    *(uint8_t*)0x7fff001fee0e = t636;
    *(uint8_t*)0x7fff001fee0d = t637;
    *(uint8_t*)0x7fff001fee0c = t638;
    *(uint8_t*)0x7fff001fee0b = t639;
    *(uint8_t*)0x7fff001fee0a = t640;
    *(uint8_t*)0x7fff001fee09 = t641;
    *(uint64_t*)0x7fff001fee08 = v4798;

    // 0x1808d82d2: lea r12d, [r14 + rsi]
    *(bytes<0>*)<sym> = t642;

    // 0x1808d82d9: and ebx, esi
    *(bytes<0>*)<sym> = t643;

    // 0x1808d82e3: cmp ebx, edx
    *(bytes<0>*)<sym> = t644;

    // 0x1808d82e9: lea edi, [rax + r8]
    *(bytes<0>*)<sym> = t645;

    // 0x1808d82ed: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t646;
    *(uint8_t*)0x7fff001fede6 = t647;
    *(uint8_t*)0x7fff001fede5 = t648;
    *(uint8_t*)0x7fff001fede4 = t649;
    *(uint8_t*)0x7fff001fede3 = t650;
    *(uint8_t*)0x7fff001fede2 = t651;
    *(uint8_t*)0x7fff001fede1 = t652;
    *(uint64_t*)0x7fff001fede0 = v4849;

    // 0x1808d82f3: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = t653;

    // 0x1808d82fc: and edx, r8d
    *(bytes<0>*)<sym> = t654;

    // 0x1808d82ff: lea r11d, [r8 + rax]
    *(bytes<0>*)<sym> = t655;

    // 0x1808d8303: dec r11d
    *(bytes<0>*)<sym> = t656;

    // 0x1808d8306: and r11d, esi
    *(bytes<0>*)<sym> = t657;

    // 0x1808d830c: cmp r11d, esi
    *(bytes<0>*)<sym> = t658;

    // 0x1808d8313: or r10d, edx
    *(bytes<0>*)<sym> = t659;

    // 0x1808d8318: test r14d, 0x3ffffff
    *(bytes<0>*)<sym> = t660;

    // 0x1808d8322: add r15d, edx
    *(bytes<0>*)<sym> = t661;

    // 0x1808d8328: neg eax
    *(bytes<0>*)<sym> = t662;

    // 0x1808d832f: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t663;

    // 0x1808d833c: and edi, edx
    *(bytes<0>*)<sym> = t664;

    // 0x1808d833e: or edi, r13d
    *(bytes<0>*)<sym> = t665;

    // 0x1808d8346: or r9d, eax
    *(bytes<0>*)<sym> = t666;

    // 0x1808d8349: sub r12d, r9d
    *(bytes<0>*)<sym> = t667;

    // 0x1808d834c: not r9d
    *(bytes<0>*)<sym> = t668;

    // 0x1808d834f: and r12d, esi
    *(bytes<0>*)<sym> = t669;

    // 0x1808d8352: movzx r9d, r9w
    *(bytes<0>*)<sym> = t670;
    *(bytes<0>*)<sym> = t671;

    // 0x1808d8358: cmp r12d, r9d
    *(bytes<0>*)<sym> = t672;

    // 0x1808d835b: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = t673;
    *(uint8_t*)0x7fff001fed0e = t674;
    *(uint8_t*)0x7fff001fed0d = t675;
    *(uint8_t*)0x7fff001fed0c = t676;
    *(uint8_t*)0x7fff001fed0b = t677;
    *(uint8_t*)0x7fff001fed0a = t678;
    *(uint8_t*)0x7fff001fed09 = t679;
    *(uint64_t*)0x7fff001fed08 = v5030;

    // 0x1808d8365: mov r13d, eax
    *(bytes<0>*)<sym> = t680;

    // 0x1808d8368: sub r13d, r15d
    *(bytes<0>*)<sym> = t681;

    // 0x1808d836e: test r13d, 0x3ffffff
    *(bytes<0>*)<sym> = t682;

    // 0x1808d8379: add ecx, r8d
    *(bytes<0>*)<sym> = t683;

    // 0x1808d837c: sub ecx, edx
    *(bytes<0>*)<sym> = t684;

    // 0x1808d837e: and r15d, eax
    *(bytes<0>*)<sym> = t685;

    // 0x1808d8381: add ecx, eax
    *(bytes<0>*)<sym> = t686;

    // 0x1808d8385: cmp r12d, ebx
    *(bytes<0>*)<sym> = t687;

    // 0x1808d838b: sub ecx, eax
    *(bytes<0>*)<sym> = t688;

    // 0x1808d838f: and edx, esi
    *(bytes<0>*)<sym> = t689;

    // 0x1808d8395: sub r8d, eax
    *(bytes<0>*)<sym> = t690;

    // 0x1808d8398: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t691;
    *(uint8_t*)0x7fff001fede6 = t692;
    *(uint8_t*)0x7fff001fede5 = t693;
    *(uint8_t*)0x7fff001fede4 = t694;
    *(uint8_t*)0x7fff001fede3 = t695;
    *(uint8_t*)0x7fff001fede2 = t696;
    *(uint8_t*)0x7fff001fede1 = t697;
    *(uint64_t*)0x7fff001fede0 = v5171;

    // 0x1808d839c: and esi, r8d
    *(bytes<0>*)<sym> = t698;

    // 0x1808d83a2: cmp esi, edx
    *(bytes<0>*)<sym> = t699;

    // 0x1808d83a8: or r8d, r15d
    *(bytes<0>*)<sym> = t700;

    // 0x1808d83ab: cmp esi, r11d
    *(bytes<0>*)<sym> = t701;

    // 0x1808d83b3: movzx eax, al
    *(bytes<0>*)<sym> = t702;
    *(bytes<0>*)<sym> = t703;

    // 0x1808d83b6: sub r10d, eax
    *(bytes<0>*)<sym> = t704;

    // 0x1808d83b9: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t705;
    *(uint8_t*)0x7fff001fed2e = t706;
    *(uint8_t*)0x7fff001fed2d = t707;
    *(uint8_t*)0x7fff001fed2c = t708;
    *(uint8_t*)0x7fff001fed2b = t709;
    *(uint8_t*)0x7fff001fed2a = t710;
    *(uint8_t*)0x7fff001fed29 = t711;
    *(uint64_t*)0x7fff001fed28 = v5245;

    // 0x1808d83c4: lea eax, [r10 + rdx]
    *(bytes<0>*)<sym> = t712;

    // 0x1808d83c8: sub eax, edi
    *(bytes<0>*)<sym> = t713;

    // 0x1808d83ca: add eax, r8d
    *(bytes<0>*)<sym> = t714;

    // 0x1808d83d4: add r14d, edx
    *(bytes<0>*)<sym> = t715;

    // 0x1808d83d7: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t716;
    *(uint8_t*)0x7fff001fee0e = t717;
    *(uint8_t*)0x7fff001fee0d = t718;
    *(uint8_t*)0x7fff001fee0c = t719;
    *(uint8_t*)0x7fff001fee0b = t720;
    *(uint8_t*)0x7fff001fee0a = t721;
    *(uint8_t*)0x7fff001fee09 = t722;
    *(uint64_t*)0x7fff001fee08 = v5297;

    // 0x1808d83f8: shr edx, 0xb
    *(bytes<0>*)<sym> = t723;

    // 0x1808d83fb: and edx, 1
    *(bytes<0>*)<sym> = t724;

    // 0x1808d8405: shr eax, 0xb
    *(bytes<0>*)<sym> = t725;

    // 0x1808d8408: and eax, 1
    *(bytes<0>*)<sym> = t726;

    // 0x1808d850d: movzx ecx, al
    *(bytes<0>*)<sym> = t727;
    *(bytes<0>*)<sym> = t728;

    // 0x1808d8510: mov dword ptr [rbp - 0x54], ecx
    *(uint8_t*)0x7fff001feddf = t729;
    *(uint8_t*)0x7fff001fedde = t730;
    *(uint8_t*)0x7fff001feddd = t731;
    *(uint8_t*)0x7fff001feddc = v5722;
    *(uint32_t*)0x7fff001feddc = v5723;

    // 0x1808d8517: and eax, ecx
    *(bytes<0>*)<sym> = t732;

    // 0x1808d8519: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t733;
    *(uint8_t*)0x7fff001fee16 = t734;
    *(uint8_t*)0x7fff001fee15 = t735;
    *(uint8_t*)0x7fff001fee14 = t736;
    *(uint8_t*)0x7fff001fee13 = t737;
    *(uint8_t*)0x7fff001fee12 = t738;
    *(uint8_t*)0x7fff001fee11 = t739;
    *(uint64_t*)0x7fff001fee10 = v5736;

    // 0x1808d8525: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t740;
    *(uint8_t*)0x7fff001fee26 = t741;
    *(uint8_t*)0x7fff001fee25 = t742;
    *(uint8_t*)0x7fff001fee24 = t743;
    *(uint8_t*)0x7fff001fee23 = t744;
    *(uint8_t*)0x7fff001fee22 = t745;
    *(uint8_t*)0x7fff001fee21 = t746;
    *(uint64_t*)0x7fff001fee20 = v5756;

    // 0x1808d8605: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5999;

    // 0x1808d8613: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0xf8;
    *(uint8_t*)0x7fff001fed76 = 0xa8;
    *(uint8_t*)0x7fff001fed75 = 0x38;
    *(uint8_t*)0x7fff001fed74 = 0x3;
    *(uint8_t*)0x7fff001fed73 = 0x7f;
    *(uint8_t*)0x7fff001fed72 = 0xde;
    *(uint8_t*)0x7fff001fed71 = 0x1;
    *(uint64_t*)0x7fff001fed70 = v6023;

    // 0x1808d8625: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6038;

    // 0x1808d8633: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t747;
    *(uint8_t*)0x7fff001feda6 = t748;
    *(uint8_t*)0x7fff001feda5 = t749;
    *(uint8_t*)0x7fff001feda4 = t750;
    *(uint8_t*)0x7fff001feda3 = t751;
    *(uint8_t*)0x7fff001feda2 = t752;
    *(uint8_t*)0x7fff001feda1 = t753;
    *(uint64_t*)0x7fff001feda0 = v6051;

    // 0x1808d8641: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t754;
    *(uint8_t*)0x7fff001fed96 = t755;
    *(uint8_t*)0x7fff001fed95 = t756;
    *(uint8_t*)0x7fff001fed94 = t757;
    *(uint8_t*)0x7fff001fed93 = t758;
    *(uint8_t*)0x7fff001fed92 = t759;
    *(uint8_t*)0x7fff001fed91 = t760;
    *(uint64_t*)0x7fff001fed90 = v6064;

    // 0x1808d864f: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6077;

    // 0x1808d865d: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6090;

    // 0x1808d866b: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6103;

    // 0x1808d8684: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6120;

    // 0x1808d869a: mov qword ptr [r8 + r13], rdx
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint64_t*)0x7fff001ff120 = v6133;

    // 0x1808d86b2: movups xmmword ptr [r8 + r13], xmm0
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint8_t*)0x7fff001ff118 = 0x0;
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint128_t*)0x7fff001ff110 = 0x0;

    // 0x1808d86be: mov qword ptr [r8 + r13], rdx
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint64_t*)0x7fff001ff1b0 = v6133;

    // 0x1808d86c9: movups xmmword ptr [rcx + r13], xmm0
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint8_t*)0x7fff001ff1a8 = 0x0;
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint128_t*)0x7fff001ff1a0 = 0x0;

    // 0x1808d86e2: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5921;

    // 0x1808d8708: mov qword ptr [rcx + r13], rdx
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint64_t*)0x7fff001ff078 = v6133;

    // 0x1808d8717: mov qword ptr [r14 + r13], rcx
    *(uint8_t*)0x7fff001ff12f = t761;
    *(uint8_t*)0x7fff001ff12e = t762;
    *(uint8_t*)0x7fff001ff12d = t763;
    *(uint8_t*)0x7fff001ff12c = t764;
    *(uint8_t*)0x7fff001ff12b = t765;
    *(uint8_t*)0x7fff001ff12a = t766;
    *(uint8_t*)0x7fff001ff129 = t767;
    *(uint64_t*)0x7fff001ff128 = v6279;

    // 0x1808d8735: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x345a32367478e660;

    // 0x1808d87c3: cmp qword ptr [rbp - 0xd8], 0
    *(bytes<0>*)<sym> = v4499;

    // 0x1808d87d2: and edx, ecx
    *(bytes<0>*)<sym> = t768;

    // 0x1808d87de: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t769;
    *(uint8_t*)0x7fff001fedf6 = t770;
    *(uint8_t*)0x7fff001fedf5 = t771;
    *(uint8_t*)0x7fff001fedf4 = t772;
    *(uint8_t*)0x7fff001fedf3 = t773;
    *(uint8_t*)0x7fff001fedf2 = t774;
    *(uint8_t*)0x7fff001fedf1 = t775;
    *(uint64_t*)0x7fff001fedf0 = v6534;

    // 0x1808d8867: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t776;
    *(uint8_t*)0x7fff001fee26 = t777;
    *(uint8_t*)0x7fff001fee25 = t778;
    *(uint8_t*)0x7fff001fee24 = t779;
    *(uint8_t*)0x7fff001fee23 = t780;
    *(uint8_t*)0x7fff001fee22 = t781;
    *(uint8_t*)0x7fff001fee21 = t782;
    *(uint64_t*)0x7fff001fee20 = v6689;

    // 0x1808d886f: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t776;
    *(uint8_t*)0x7fff001fee46 = t777;
    *(uint8_t*)0x7fff001fee45 = t778;
    *(uint8_t*)0x7fff001fee44 = t779;
    *(uint8_t*)0x7fff001fee43 = t780;
    *(uint8_t*)0x7fff001fee42 = t781;
    *(uint8_t*)0x7fff001fee41 = t782;
    *(uint64_t*)0x7fff001fee40 = v6689;

    // 0x1808d8873: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t783;
    *(uint8_t*)0x7fff001fee4e = t784;
    *(uint8_t*)0x7fff001fee4d = t785;
    *(uint8_t*)0x7fff001fee4c = t786;
    *(uint8_t*)0x7fff001fee4b = t787;
    *(uint8_t*)0x7fff001fee4a = t788;
    *(uint8_t*)0x7fff001fee49 = t789;
    *(uint64_t*)0x7fff001fee48 = v6671;

    // 0x1808d88d8: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t790;
    *(uint8_t*)0x7fff001feebe = t791;
    *(uint8_t*)0x7fff001feebd = t792;
    *(uint8_t*)0x7fff001feebc = t793;
    *(uint8_t*)0x7fff001feebb = t794;
    *(uint8_t*)0x7fff001feeba = t795;
    *(uint8_t*)0x7fff001feeb9 = t796;
    *(uint64_t*)0x7fff001feeb8 = v6820;

    // 0x1808d897f: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t797;
    *(uint8_t*)0x7fff001feec6 = t798;
    *(uint8_t*)0x7fff001feec5 = t799;
    *(uint8_t*)0x7fff001feec4 = t800;
    *(uint8_t*)0x7fff001feec3 = t801;
    *(uint8_t*)0x7fff001feec2 = t802;
    *(uint8_t*)0x7fff001feec1 = t803;
    *(uint64_t*)0x7fff001feec0 = v6989;

    // 0x1808d899d: and r8d, eax
    *(bytes<0>*)<sym> = t804;

    // 0x1808d89a0: movzx esi, sil
    *(bytes<0>*)<sym> = t805;
    *(bytes<0>*)<sym> = t806;

    // 0x1808d89a4: and esi, 1
    *(bytes<0>*)<sym> = t807;

    // 0x1808d89a7: and r8d, esi
    *(bytes<0>*)<sym> = t808;

    // 0x1808d89c9: mov qword ptr [r12 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7081;

    // 0x1808d8a2c: mov qword ptr [r12 + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = t809;
    *(uint8_t*)0x7fff001fef0e = t810;
    *(uint8_t*)0x7fff001fef0d = t811;
    *(uint8_t*)0x7fff001fef0c = t812;
    *(uint8_t*)0x7fff001fef0b = t813;
    *(uint8_t*)0x7fff001fef0a = t814;
    *(uint8_t*)0x7fff001fef09 = t815;
    *(uint64_t*)0x7fff001fef08 = v7179;

    // 0x1808d8a83: mov qword ptr [r12 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t816;
    *(uint8_t*)0x7fff001fef36 = t817;
    *(uint8_t*)0x7fff001fef35 = t818;
    *(uint8_t*)0x7fff001fef34 = t819;
    *(uint8_t*)0x7fff001fef33 = t820;
    *(uint8_t*)0x7fff001fef32 = t821;
    *(uint8_t*)0x7fff001fef31 = t822;
    *(uint64_t*)0x7fff001fef30 = v7264;

    // 0x1808d8aa0: mov qword ptr [r12 + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t823;
    *(uint8_t*)0x7fff001fef66 = t824;
    *(uint8_t*)0x7fff001fef65 = t825;
    *(uint8_t*)0x7fff001fef64 = t826;
    *(uint8_t*)0x7fff001fef63 = t827;
    *(uint8_t*)0x7fff001fef62 = t828;
    *(uint8_t*)0x7fff001fef61 = t829;
    *(uint64_t*)0x7fff001fef60 = v7299;

    // 0x1808d8aac: and eax, esi
    *(bytes<0>*)<sym> = t830;

    // 0x1808d8ac6: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t831;
    *(uint8_t*)0x7fff001fef7e = t832;
    *(uint8_t*)0x7fff001fef7d = t833;
    *(uint8_t*)0x7fff001fef7c = t834;
    *(uint8_t*)0x7fff001fef7b = t835;
    *(uint8_t*)0x7fff001fef7a = t836;
    *(uint8_t*)0x7fff001fef79 = t837;
    *(uint64_t*)0x7fff001fef78 = v7351;

    // 0x1808d8b79: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7510;

    // 0x1808d8b9a: mov qword ptr [r12 + 0x188], rsi
    *(uint64_t*)0x7fff001fefc8 = v7585;

    // 0x1808d8ba2: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7577;

    // 0x1808d8bc0: add ecx, dword ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = t838;

    // 0x1808d8c3a: mov qword ptr [r12 + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = t839;
    *(uint8_t*)0x7fff001fefd6 = t840;
    *(uint8_t*)0x7fff001fefd5 = t841;
    *(uint8_t*)0x7fff001fefd4 = t842;
    *(uint8_t*)0x7fff001fefd3 = t843;
    *(uint8_t*)0x7fff001fefd2 = t844;
    *(uint8_t*)0x7fff001fefd1 = t845;
    *(uint64_t*)0x7fff001fefd0 = v7773;

    // 0x1808d8cf6: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t846;
    *(uint8_t*)0x7fff001fefde = t847;
    *(uint8_t*)0x7fff001fefdd = t848;
    *(uint8_t*)0x7fff001fefdc = t849;
    *(uint8_t*)0x7fff001fefdb = t850;
    *(uint8_t*)0x7fff001fefda = t851;
    *(uint8_t*)0x7fff001fefd9 = t852;
    *(uint64_t*)0x7fff001fefd8 = v7974;

    // 0x1803a36a6: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x36;
    *(uint64_t*)0x7fff001fee38 = 0x1803a36ab;

    // 0x1803a36b3: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x36;
    *(uint64_t*)0x7fff001feff8 = 0x1803a36b8;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t853;
    *(uint8_t*)0x7fff001feff6 = t854;
    *(uint8_t*)0x7fff001feff5 = t855;
    *(uint8_t*)0x7fff001feff4 = t856;
    *(uint8_t*)0x7fff001feff3 = t857;
    *(uint8_t*)0x7fff001feff2 = t858;
    *(uint8_t*)0x7fff001feff1 = t859;
    *(uint64_t*)0x7fff001feff0 = v8229;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t860;
    *(uint8_t*)0x7fff001fefee = t861;
    *(uint8_t*)0x7fff001fefed = t862;
    *(uint8_t*)0x7fff001fefec = t863;
    *(uint8_t*)0x7fff001fefeb = t864;
    *(uint8_t*)0x7fff001fefea = t865;
    *(uint8_t*)0x7fff001fefe9 = t866;
    *(uint64_t*)0x7fff001fefe8 = v8233;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v8243;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t867;
    *(uint8_t*)0x7fff001fefde = t868;
    *(uint8_t*)0x7fff001fefdd = t869;
    *(uint8_t*)0x7fff001fefdc = t870;
    *(uint8_t*)0x7fff001fefdb = t871;
    *(uint8_t*)0x7fff001fefda = t872;
    *(uint8_t*)0x7fff001fefd9 = t873;
    *(uint64_t*)0x7fff001fefd8 = v8249;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t874;
    *(uint8_t*)0x7fff001fefd6 = t875;
    *(uint8_t*)0x7fff001fefd5 = t876;
    *(uint8_t*)0x7fff001fefd4 = t877;
    *(uint8_t*)0x7fff001fefd3 = t878;
    *(uint8_t*)0x7fff001fefd2 = t879;
    *(uint8_t*)0x7fff001fefd1 = t880;
    *(uint64_t*)0x7fff001fefd0 = v8207;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t881;
    *(uint8_t*)0x7fff001fefce = t882;
    *(uint8_t*)0x7fff001fefcd = t883;
    *(uint8_t*)0x7fff001fefcc = t884;
    *(uint8_t*)0x7fff001fefcb = t885;
    *(uint8_t*)0x7fff001fefca = t886;
    *(uint8_t*)0x7fff001fefc9 = t887;
    *(uint64_t*)0x7fff001fefc8 = v8241;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xe9afd8256114147: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t888;
    *(uint8_t*)0xb9818bad5e6c8193 = t888;

    // 0xe9afd8256114149: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t889;
    *(uint8_t*)0xb9818bad5e6c8193 = t889;

    // 0xe9afd825611414b: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t890;
    *(uint8_t*)0xb9818bad5e6c8193 = t890;

    // 0xe9afd825611414d: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t891;
    *(uint8_t*)0xb9818bad5e6c8193 = t891;

    // 0xe9afd825611414f: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t892;
    *(uint8_t*)0xb9818bad5e6c8193 = t892;

    // 0xe9afd8256114151: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t893;
    *(uint8_t*)0xb9818bad5e6c8193 = t893;

    // 0xe9afd8256114153: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t894;
    *(uint8_t*)0xb9818bad5e6c8193 = t894;

    // 0xe9afd8256114155: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t895;
    *(uint8_t*)0xb9818bad5e6c8193 = t895;

    // 0xe9afd8256114157: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t896;
    *(uint8_t*)0xb9818bad5e6c8193 = t896;

    // 0xe9afd8256114159: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t897;
    *(uint8_t*)0xb9818bad5e6c8193 = t897;

    // 0xe9afd825611415b: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t898;
    *(uint8_t*)0xb9818bad5e6c8193 = t898;

    // 0xe9afd825611415d: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t899;
    *(uint8_t*)0xb9818bad5e6c8193 = t899;

    // 0xe9afd825611415f: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t900;
    *(uint8_t*)0xb9818bad5e6c8193 = t900;

    // 0xe9afd8256114161: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t901;
    *(uint8_t*)0xb9818bad5e6c8193 = t901;

    // 0xe9afd8256114163: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t902;
    *(uint8_t*)0xb9818bad5e6c8193 = t902;

    // 0xe9afd8256114165: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t903;
    *(uint8_t*)0xb9818bad5e6c8193 = t903;

    // 0xe9afd8256114167: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t904;
    *(uint8_t*)0xb9818bad5e6c8193 = t904;

    // 0xe9afd8256114169: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t905;
    *(uint8_t*)0xb9818bad5e6c8193 = t905;

    // 0xe9afd825611416b: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t906;
    *(uint8_t*)0xb9818bad5e6c8193 = t906;

    // 0xe9afd825611416d: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t907;
    *(uint8_t*)0xb9818bad5e6c8193 = t907;

    // 0xe9afd825611416f: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t908;
    *(uint8_t*)0xb9818bad5e6c8193 = t908;

    // 0xe9afd8256114171: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t909;
    *(uint8_t*)0xb9818bad5e6c8193 = t909;

    // 0xe9afd8256114173: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t910;
    *(uint8_t*)0xb9818bad5e6c8193 = t910;

    // 0xe9afd8256114175: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t911;
    *(uint8_t*)0xb9818bad5e6c8193 = t911;

    // 0xe9afd8256114177: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t912;
    *(uint8_t*)0xb9818bad5e6c8193 = t912;

    // 0xe9afd8256114179: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t913;
    *(uint8_t*)0xb9818bad5e6c8193 = t913;

    // 0xe9afd825611417b: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t914;
    *(uint8_t*)0xb9818bad5e6c8193 = t914;

    // 0xe9afd825611417d: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t915;
    *(uint8_t*)0xb9818bad5e6c8193 = t915;

    // 0xe9afd825611417f: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t916;
    *(uint8_t*)0xb9818bad5e6c8193 = t916;

    // 0xe9afd8256114181: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t917;
    *(uint8_t*)0xb9818bad5e6c8193 = t917;

    // 0xe9afd8256114183: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t918;
    *(uint8_t*)0xb9818bad5e6c8193 = t918;

    // 0xe9afd8256114185: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t919;
    *(uint8_t*)0xb9818bad5e6c8193 = t919;

    // 0xe9afd8256114187: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t920;
    *(uint8_t*)0xb9818bad5e6c8193 = t920;

    // 0xe9afd8256114189: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t921;
    *(uint8_t*)0xb9818bad5e6c8193 = t921;

    // 0xe9afd825611418b: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t922;
    *(uint8_t*)0xb9818bad5e6c8193 = t922;

    // 0xe9afd825611418d: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t923;
    *(uint8_t*)0xb9818bad5e6c8193 = t923;

    // 0xe9afd825611418f: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t924;
    *(uint8_t*)0xb9818bad5e6c8193 = t924;

    // 0xe9afd8256114191: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t925;
    *(uint8_t*)0xb9818bad5e6c8193 = t925;

    // 0xe9afd8256114193: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t926;
    *(uint8_t*)0xb9818bad5e6c8193 = t926;

    // 0xe9afd8256114195: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t927;
    *(uint8_t*)0xb9818bad5e6c8193 = t927;

    // 0xe9afd8256114197: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t928;
    *(uint8_t*)0xb9818bad5e6c8193 = t928;

    // 0xe9afd8256114199: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t929;
    *(uint8_t*)0xb9818bad5e6c8193 = t929;

    // 0xe9afd825611419b: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t930;
    *(uint8_t*)0xb9818bad5e6c8193 = t930;
```
