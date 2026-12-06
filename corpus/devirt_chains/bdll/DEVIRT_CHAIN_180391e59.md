# Devirtualized pseudocode — chain bdll_180391e59

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180391e59` |
| seed | `0x576929acf15b40f8` |
| insns_emulated | `1423` |
| expected_insns | `1285` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1296 |
| raw mem_writes | 1347 |
| stmts after lifting | 2643 |
| constant-only writes before fold | 1250 |
| constant-only writes after fold  | 1250 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 707 |
| CSE duplicate RHS avoided | 34 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v3166 * v3021)
    t2 = zext<?>(v3172)
    t3 = zext<?>(v3175)
    t4 = zext<?>(v3183)
    t5 = zext<?>(v3186)
    t6 = (v3225 >> 0x1e)
    t7 = zext<?>(v3234)
    t8 = zext<?>(v3237)
    t9 = concat(0x0, (((~(v3254) & ~(v3258)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3262)
   t11 = (v3265 << 0x1e)
   t12 = (v3187 | v3275)
   t13 = zext<?>(v3289)
   t14 = (v3306 >> 0x3c)
   t15 = concat(0x0, extract<7:0>(v3308))
   t16 = concat(0x0, (((~(v3325) & ~(v3329)) == 1) ? 0x1 : 0x0))
   t17 = concat(extract<63:8>(v3263), ((v3338 == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, ((((~(v3254) & ~(v3258)) == 1) ? 0x1 : 0x0) & ((v3338 == 1) ? 0x1 : 0x0)))
   t19 = concat(0x0, (((((~(v3254) & ~(v3258)) == 1) ? 0x1 : 0x0) & ((v3338 == 1) ? 0x1 : 0x0)) | (((~(v3325) & ~(v3329)) == 1) ? 0x1 : 0x0)))
   t20 = concat(0x0, ((((((~(v3254) & ~(v3258)) == 1) ? 0x1 : 0x0) & ((v3338 == 1) ? 0x1 : 0x0)) | (((~(v3325) & ~(v3329)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3308)))
   t21 = zext<?>(v3365)
   t22 = (v3366 << 0x3c)
   t23 = (v3282 & v3375)
   t24 = (v3377 | v3368)
   t25 = (v3393 - v3384)
   t26 = zext<?>(v3588)
   t27 = zext<?>(v3597)
   t28 = concat(0x0, (((~(v3636) & ~(v3640)) == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v3644)
   t30 = zext<?>(v3653)
   t31 = zext<?>(v3662)
   t32 = (v3654 << 0x1e)
   t33 = (v3598 | v3670)
   t34 = concat(extract<63:8>(v3663), (((~(v3701) & ~(v3705)) == 1) ? 0x1 : 0x0))
   t35 = concat(extract<63:8>(v3645), ((v3714 == 1) ? 0x1 : 0x0))
   t36 = concat(0x0, ((((~(v3636) & ~(v3640)) == 1) ? 0x1 : 0x0) & ((v3714 == 1) ? 0x1 : 0x0)))
   t37 = concat(0x0, (((((~(v3636) & ~(v3640)) == 1) ? 0x1 : 0x0) & ((v3714 == 1) ? 0x1 : 0x0)) | (((~(v3701) & ~(v3705)) == 1) ? 0x1 : 0x0)))
   t38 = concat(0x0, ((((((~(v3636) & ~(v3640)) == 1) ? 0x1 : 0x0) & ((v3714 == 1) ? 0x1 : 0x0)) | (((~(v3701) & ~(v3705)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3308)))
   t39 = (v3677 & v3375)
   t40 = zext<?>(v3748)
   t41 = (v3749 << 0x3c)
   t42 = (v3740 | v3751)
   t43 = (v3765 - v3758)
   t44 = zext<?>(v3779)
   t45 = zext<?>(v3824)
   t46 = zext<?>(v3832)
   t47 = zext<?>(v3871)
   t48 = concat(0x0, (((~(v3905) & ~(v3909)) == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3930)
   t50 = zext<?>(v3941)
   t51 = zext<?>(v3965)
   t52 = zext<?>(v3973)
   t53 = zext<?>(v3981)
   t54 = zext<?>(v3998)
   t55 = concat(0x0, (((~(v4015) & ~(v4019)) == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v4023)
   t57 = concat(extract<63:8>(v4024), ((v4037 == 1) ? 0x1 : 0x0))
   t58 = concat(0x0, ((((~(v3905) & ~(v3909)) == 1) ? 0x1 : 0x0) & ((v4037 == 1) ? 0x1 : 0x0)))
   t59 = concat(0x0, (((((~(v3905) & ~(v3909)) == 1) ? 0x1 : 0x0) & ((v4037 == 1) ? 0x1 : 0x0)) | (((~(v4015) & ~(v4019)) == 1) ? 0x1 : 0x0)))
   t60 = concat(extract<63:8>(v4024), 0x0)
   t61 = concat(extract<63:8>(v3942), 0x1)
   t62 = concat(extract<63:8>(v3999), extract<7:0>(v3998))
   t63 = concat(extract<63:8>(v3999), (extract<7:0>(v3998) + (((((~(v3905) & ~(v3909)) == 1) ? 0x1 : 0x0) & ((v4037 == 1) ? 0x1 : 0x0)) | (((~(v4015) & ~(v4019)) == 1) ? 0x1 : 0x0))))
   t64 = zext<?>(v4137)
   t65 = zext<?>(v4140)
   t66 = zext<?>(v4148)
   t67 = zext<?>(v4156)
   t68 = (v4342 * v3021)
   t69 = (v4350 ^ v4348)
   t70 = (v4354 * v4348)
   t71 = (v4365 >> 0x3c)
   t72 = (v4374 >> 0x20)
   t73 = (v4376 >> (zext<64>(extract<7:0>(v4367)) & 0x3f))
   t74 = (v4383 ^ v4361)
   t75 = (v4399 ^ v4397)
   t76 = (v4401 * v4397)
   t77 = (v4412 >> 0x3c)
   t78 = (v4421 >> 0x20)
   t79 = (v4423 >> (zext<64>(extract<7:0>(v4414)) & 0x3f))
   t80 = (v4390 * v4348)
   t81 = (v4430 ^ v4408)
   t82 = (v4441 * v4397)
   t83 = (v4448 ^ v4437)
   t84 = (v4461 ^ v4459)
   t85 = (v4474 * v4459)
   t86 = (v4485 >> 0x3c)
   t87 = (v4494 >> 0x20)
   t88 = (v4496 >> (zext<64>(extract<7:0>(v4487)) & 0x3f))
   t89 = (v4510 ^ v4452)
   t90 = (v4503 ^ v4481)
   t91 = (v4519 * v4459)
   t92 = (v4526 ^ v4437)
   t93 = (v4537 ^ v4530)
   t94 = (v4539 | v4512)
   t95 = concat(0x0, ((v4568 == 1) ? 0x1 : 0x0))
   t96 = (v4574 ^ v4572)
   t97 = (v4576 * v4572)
   t98 = (v4587 >> 0x3c)
   t99 = (v4596 >> 0x20)
  t100 = (v4598 >> (zext<64>(extract<7:0>(v4589)) & 0x3f))
  t101 = (v4605 ^ v4583)
  t102 = (v4612 * v4572)
  t103 = (v4619 ^ v4437)
  t104 = concat(0x0, ((v4638 == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v4644)
  t106 = (v4334 * v4645)
  t107 = (v4652 + v4548)
  t108 = (v4765 * v4767)
  t109 = (v4757 + v4769)
  t110 = (v4819 * v4645)
  t111 = (v4879 + v4887)
  t112 = (v4921 + v4913)
  t113 = (v5164 ^ v5160)
  t114 = (v5166 * v5160)
  t115 = (v5177 >> 0x3c)
  t116 = (v5186 >> 0x20)
  t117 = (v5188 >> (zext<64>(extract<7:0>(v5179)) & 0x3f))
  t118 = (v5195 ^ v5173)
  t119 = (v5225 * v5160)
  t120 = (v5238 ^ v5236)
  t121 = (v5242 * v5236)
  t122 = (v5253 >> 0x3c)
  t123 = (v5262 >> 0x20)
  t124 = (v5264 >> (zext<64>(extract<7:0>(v5255)) & 0x3f))
  t125 = (v5280 ^ v5278)
  t126 = (v5282 * v5278)
  t127 = (v5293 >> 0x3c)
  t128 = (v5302 >> 0x20)
  t129 = (v5304 >> (zext<64>(extract<7:0>(v5295)) & 0x3f))
  t130 = (v5271 ^ v5249)
  t131 = (v5318 * v5236)
  t132 = (v5311 ^ v5289)
  t133 = (v5329 * v5278)
  t134 = (v5336 ^ v5325)
  t135 = (v5347 ^ v5340)
  t136 = (v5358 ^ v5356)
  t137 = (v5360 * v5356)
  t138 = (v5371 >> 0x3c)
  t139 = (v5380 >> 0x20)
  t140 = (v5382 >> (zext<64>(extract<7:0>(v5373)) & 0x3f))
  t141 = (v5389 ^ v5367)
  t142 = (v5396 * v5356)
  t143 = (v5403 ^ v5325)
  t144 = (v5414 ^ v5407)
  t145 = (v5440 * v4767)
  t146 = (v5232 ^ v5325)
  t147 = (v5498 + v5480)
  t148 = (v5416 | v5349)
  t149 = concat(0x0, ((v5520 == 1) ? 0x1 : 0x0))
  t150 = (v5526 ^ v5524)
  t151 = (v5528 * v5524)
  t152 = (v5539 >> 0x3c)
  t153 = (v5548 >> 0x20)
  t154 = (v5550 >> (zext<64>(extract<7:0>(v5541)) & 0x3f))
  t155 = (v5557 ^ v5535)
  t156 = (v5564 * v5524)
  t157 = (v5571 ^ v5325)
  t158 = concat(0x0, ((v5590 == 1) ? 0x1 : 0x0))
  t159 = zext<?>(v5596)
  t160 = (v5619 ^ v5617)
  t161 = (v5621 * v5617)
  t162 = (v5632 >> 0x3c)
  t163 = (v5641 >> 0x20)
  t164 = (v5643 >> (zext<64>(extract<7:0>(v5634)) & 0x3f))
  t165 = (v5650 ^ v5628)
  t166 = (v5666 ^ v5664)
  t167 = (v5668 * v5664)
  t168 = (v5679 >> 0x3c)
  t169 = (v5688 >> 0x20)
  t170 = (v5690 >> (zext<64>(extract<7:0>(v5681)) & 0x3f))
  t171 = (v5657 * v5617)
  t172 = (v5697 ^ v5675)
  t173 = (v5708 * v5664)
  t174 = (v5704 ^ v5715)
  t175 = (v5728 ^ v5726)
  t176 = (v5730 * v5726)
  t177 = (v5741 >> 0x3c)
  t178 = (v5750 >> 0x20)
  t179 = (v5752 >> (zext<64>(extract<7:0>(v5743)) & 0x3f))
  t180 = (v5766 ^ v5719)
  t181 = (v5759 ^ v5737)
  t182 = (v5788 * v5726)
  t183 = (v5795 ^ v5715)
  t184 = (v5806 ^ v5799)
  t185 = (v5830 ^ v5828)
  t186 = (v5832 * v5828)
  t187 = (v5843 >> 0x3c)
  t188 = (v5852 >> 0x20)
  t189 = (v5854 >> (zext<64>(extract<7:0>(v5845)) & 0x3f))
  t190 = (v5861 ^ v5839)
  t191 = (v5868 * v5828)
  t192 = (v5875 ^ v5715)
  t193 = (v5886 ^ v5879)
  t194 = (v5500 * v5604)
  t195 = (v5923 - v5908)
  t196 = (v5950 | v5775)
  t197 = (v5952 | v5895)
  t198 = concat(0x0, ((v5971 == 1) ? 0x1 : 0x0))
  t199 = (v5977 ^ v5975)
  t200 = (v5979 * v5975)
  t201 = (v5990 >> 0x3c)
  t202 = (v5999 >> 0x20)
  t203 = (v6001 >> (zext<64>(extract<7:0>(v5992)) & 0x3f))
  t204 = (v6008 ^ v5986)
  t205 = (v6035 * v5975)
  t206 = (v6042 ^ v5715)
  t207 = (v6046 - v6053)
  t208 = (v6069 + v6061)
  t209 = (v6405 ^ v6403)
  t210 = (v6407 * v6403)
  t211 = (v6418 >> 0x3c)
  t212 = (v6427 >> 0x20)
  t213 = (v6429 >> (zext<64>(extract<7:0>(v6420)) & 0x3f))
  t214 = (v6436 ^ v6414)
  t215 = (v6443 * v6403)
  t216 = (v6450 ^ v4437)
  t217 = (v6472 - v6353)
  t218 = (v6486 - v6353)
  t219 = (v6504 + v6496)
  t220 = (v6518 ^ v6514)
  t221 = (v6520 * v6514)
  t222 = (v6531 >> 0x3c)
  t223 = (v6540 >> 0x20)
  t224 = (v6542 >> (zext<64>(extract<7:0>(v6533)) & 0x3f))
  t225 = (v6549 ^ v6527)
  t226 = (v6565 ^ v6563)
  t227 = (v6567 * v6563)
  t228 = (v6578 >> 0x3c)
  t229 = (v6587 >> 0x20)
  t230 = (v6589 >> (zext<64>(extract<7:0>(v6580)) & 0x3f))
  t231 = (v6556 * v6514)
  t232 = (v6596 ^ v6574)
  t233 = (v6607 * v6563)
  t234 = (v6643 - v6635)
  t235 = (v6614 ^ v6603)
  t236 = (v6693 ^ v6691)
  t237 = (v6695 * v6691)
  t238 = (v6706 >> 0x3c)
  t239 = (v6715 >> 0x20)
  t240 = (v6717 >> (zext<64>(extract<7:0>(v6708)) & 0x3f))
  t241 = (v6724 ^ v6702)
  t242 = (v6748 * v6691)
  t243 = (v6755 ^ v6603)
  t244 = concat(extract<63:8>(v6733), ((v6774 == 1) ? 0x1 : 0x0))
  t245 = (v6784 ^ v6782)
  t246 = (v6786 * v6782)
  t247 = (v6797 >> 0x3c)
  t248 = (v6806 >> 0x20)
  t249 = (v6808 >> (zext<64>(extract<7:0>(v6799)) & 0x3f))
  t250 = (v6815 ^ v6793)
  t251 = (v6839 * v6782)
  t252 = (v6846 ^ v6603)
  t253 = concat(extract<63:8>(v6850), ((v6865 == 1) ? 0x1 : 0x0))
  t254 = (v6875 ^ v6873)
  t255 = (v6877 * v6873)
  t256 = (v6888 >> 0x3c)
  t257 = (v6897 >> 0x20)
  t258 = (v6899 >> (zext<64>(extract<7:0>(v6890)) & 0x3f))
  t259 = (v6906 ^ v6884)
  t260 = (v6913 * v6873)
  t261 = (v6920 ^ v6603)
  t262 = (v6942 - v6353)
  t263 = (v6976 + v6968)
  t264 = (v6635 + v2792)
  t265 = concat(extract<63:8>(v6733), (((v6774 == 1) ? 0x1 : 0x0) & ((v6685 == 1) ? 0x1 : 0x0)))
  t266 = concat(extract<63:8>(v6733), ((((v6774 == 1) ? 0x1 : 0x0) & ((v6685 == 1) ? 0x1 : 0x0)) & ((v6865 == 1) ? 0x1 : 0x0)))
  t267 = zext<?>(v7017)
  t268 = (v6994 + v7033)
  t269 = zext<?>(v7092)
  t270 = zext<?>(v7097)
  t271 = zext<?>(v7106)
  t272 = zext<?>(v7117)
  t273 = zext<?>(v7127)
  t274 = zext<?>(v7137)
  t275 = zext<?>(v7145)
  t276 = zext<?>(v7155)
  t277 = zext<?>(v7165)
  t278 = zext<?>(v7175)
  t279 = zext<?>(v7183)
  t280 = zext<?>(v7191)
  t281 = zext<?>(v7199)
  t282 = (v7207 * v7200)
  t283 = -(v7226)
  t284 = (v7246 + v7209)
  t285 = (v7270 * v7226)
  t286 = (v7384 - v7377)
  t287 = (v7394 + v7386)
  t288 = (v7396 * v7404)
  t289 = (v7377 + v7406)
  t290 = (v7412 - v7419)
  t291 = (v7435 + v7427)
  t292 = (v7386 - v7462)
  t293 = (v7478 + v7470)
  t294 = (v7510 - v7500)
  t295 = (v7525 + v7517)
  t296 = (v7549 - v7539)
  t297 = (v7564 + v7556)
  t298 = (v7586 - v7578)
  t299 = (v7596 + v7578)
  t300 = (v7639 + v7637)
  t301 = (v7641 + v7629)
  t302 = (v7657 * v7649)
  t303 = (v7620 + v7659)
  t304 = (v7672 + v7674)
  t305 = (v7665 - v7676)
  t306 = (v7686 + v7678)
  t307 = (v7696 - v7676)
  t308 = (v7649 - v7710)
  t309 = (v7738 + v7746)
  t310 = (v7764 - v7672)
  t311 = (v7803 + v7795)
  t312 = (v7817 - v7672)
  t313 = (v7867 + v7859)
  t314 = (v7877 + v7710)
  t315 = (v7917 + v7909)
  t316 = (v7941 | v5808)
  t317 = (v7943 | v5768)
  t318 = concat(extract<63:8>(v7933), ((v7968 == 0) ? 0x1 : 0x0))
  t319 = concat(extract<63:8>(v7933), (((v7968 == 0) ? 0x1 : 0x0) | 0x1))
  t320 = concat(extract<63:8>(v7933), ((((v7968 == 0) ? 0x1 : 0x0) | 0x1) & 0xfb))
  t321 = zext<?>(v8046)
  t322 = (v8067 * v8060)
  t323 = (v8073 + v8069)
  t324 = (v8075 * v3060)
  t325 = (v8107 - v8100)
  t326 = (v8117 + v8109)
  t327 = (v8161 * v8119)
  t328 = (v8174 + v8168)
  t329 = (v8210 * v8212)
  t330 = (v8212 - v8203)
  t331 = (v8218 + v8226)
  t332 = (v8228 * v8136)
  t333 = (v8226 - v8230)
  t334 = (v8214 + v8234)
  t335 = (v8242 - v8203)
  t336 = (v8218 + v8234)
  t337 = (v8234 + v3047)
  t338 = (v8282 - v8203)
  t339 = (v8230 + v8203)
  t340 = (v8338 + v8330)
  t341 = concat(0x0, ((v6685 == 1) ? 0x1 : 0x0))
  t342 = concat(0x0, (((v6685 == 1) ? 0x1 : 0x0) & ((v6865 == 1) ? 0x1 : 0x0)))
  t343 = concat(0x0, ((((v6685 == 1) ? 0x1 : 0x0) & ((v6865 == 1) ? 0x1 : 0x0)) & ((v6774 == 1) ? 0x1 : 0x0)))
  t344 = zext<?>(v8516)
  t345 = zext<?>(v8519)
  t346 = (v8645 ^ v8641)
  t347 = (v8647 * v8641)
  t348 = (v8658 >> 0x3c)
  t349 = (v8667 >> 0x20)
  t350 = (v8669 >> (zext<64>(extract<7:0>(v8660)) & 0x3f))
  t351 = zext<?>(v8695)
  t352 = zext<?>(v8703)
  t353 = (v8710 ^ v8708)
  t354 = (v8712 * v8708)
  t355 = (v8723 >> 0x3c)
  t356 = (v8732 >> 0x20)
  t357 = (v8734 >> (zext<64>(extract<7:0>(v8725)) & 0x3f))
  t358 = zext<?>(v8748)
  t359 = zext<?>(v8756)
  t360 = zext<?>(v8761)
  t361 = zext<?>(v8771)
  t362 = zext<?>(v8779)
  t363 = zext<?>(v8788)
  t364 = zext<?>(v8793)
  t365 = zext<?>(v8801)
  t366 = zext<?>(v8810)
  t367 = zext<?>(v8821)
  t368 = zext<?>(v8831)
  t369 = zext<?>(v8841)
  t370 = zext<?>(v8849)
  t371 = zext<?>(v8859)
  t372 = zext<?>(v8869)
  t373 = zext<?>(v8879)
  t374 = zext<?>(v8887)
  t375 = zext<?>(v8895)
  t376 = zext<?>(v8903)
  t377 = (v8911 * v8904)
  t378 = (v8998 - v9000)
  t379 = (v9018 - v9016)
  t380 = (v9028 + v9020)
  t381 = (v9038 - v9016)
  t382 = (v9060 + v9052)
  t383 = (v9000 + v2792)
  t384 = (v9094 + v9086)
  t385 = (v9127 * v9129)
  t386 = (v9135 * v9129)
  t387 = (v9141 + v9137)
  t388 = (v9163 + v9155)
  t389 = (v9185 + v9177)
  t390 = (v9187 + 0x1d148)
  t391 = (v9215 + v9207)
  t392 = (v9237 + v9229)
  t393 = (v9259 + v9251)
  t394 = (v9131 + v2987)
  t395 = (v9329 + v9321)
  t396 = (v9331 + v7043)
  t397 = (v9525 * v9523)
  t398 = (v9531 >> 0x20)
  t399 = (v9540 >> 0x3c)
  t400 = (v9533 >> (zext<64>(extract<7:0>(v9542)) & 0x3f))
  t401 = (v9549 ^ v9527)
  t402 = (v9558 * v9523)
  t403 = (v9565 ^ v9521)
  t404 = (v9576 * v9569)
  t405 = -(v9578)
  t406 = (v9594 * v9569)
  t407 = -(v9596)
  t408 = (v9612 * v9569)
  t409 = -(v9614)
  t410 = (v9630 * v9569)
  t411 = (v9636 ^ v9521)
  t412 = (v9638 ^ v9632)
  t413 = (v9652 * v9569)
  t414 = (v9658 - v9654)
  t415 = (v9722 * v9720)
  t416 = (v9728 >> 0x20)
  t417 = (v9737 >> 0x3c)
  t418 = (v9730 >> (zext<64>(extract<7:0>(v9739)) & 0x3f))
  t419 = (v9746 ^ v9724)
  t420 = (v9753 * v9720)
  t421 = (v9760 ^ v9645)
  t422 = (v9771 * v9764)
  t423 = (v9777 ^ v9773)
  t424 = (v9786 * v9764)
  t425 = (v9792 ^ v9788)
  t426 = (v9801 * v9764)
  t427 = (v9807 ^ v9803)
  t428 = extract<63:56>(v2059)
  t429 = extract<55:48>(v2059)
  t430 = extract<47:40>(v2059)
  t431 = extract<39:32>(v2059)
  t432 = extract<31:24>(v2059)
  t433 = extract<23:16>(v2059)
  t434 = extract<15:8>(v2059)
  t435 = extract<63:56>(v2050)
  t436 = extract<55:48>(v2050)
  t437 = extract<47:40>(v2050)
  t438 = extract<39:32>(v2050)
  t439 = extract<31:24>(v2050)
  t440 = extract<23:16>(v2050)
  t441 = extract<15:8>(v2050)
  t442 = extract<63:56>(v2056)
  t443 = extract<55:48>(v2056)
  t444 = extract<47:40>(v2056)
  t445 = extract<39:32>(v2056)
  t446 = extract<31:24>(v2056)
  t447 = extract<23:16>(v2056)
  t448 = extract<15:8>(v2056)
  t449 = extract<63:56>(v2048)
  t450 = extract<55:48>(v2048)
  t451 = extract<47:40>(v2048)
  t452 = extract<39:32>(v2048)
  t453 = extract<31:24>(v2048)
  t454 = extract<23:16>(v2048)
  t455 = extract<15:8>(v2048)
  t456 = extract<63:56>(v2049)
  t457 = extract<55:48>(v2049)
  t458 = extract<47:40>(v2049)
  t459 = extract<39:32>(v2049)
  t460 = extract<31:24>(v2049)
  t461 = extract<23:16>(v2049)
  t462 = extract<15:8>(v2049)
  t463 = extract<63:56>(v2055)
  t464 = extract<55:48>(v2055)
  t465 = extract<47:40>(v2055)
  t466 = extract<39:32>(v2055)
  t467 = extract<31:24>(v2055)
  t468 = extract<23:16>(v2055)
  t469 = extract<15:8>(v2055)
  t470 = extract<63:56>(v2054)
  t471 = extract<55:48>(v2054)
  t472 = extract<47:40>(v2054)
  t473 = extract<39:32>(v2054)
  t474 = extract<31:24>(v2054)
  t475 = extract<23:16>(v2054)
  t476 = extract<15:8>(v2054)
  t477 = extract<63:56>(v2051)
  t478 = extract<55:48>(v2051)
  t479 = extract<47:40>(v2051)
  t480 = extract<39:32>(v2051)
  t481 = extract<31:24>(v2051)
  t482 = extract<23:16>(v2051)
  t483 = extract<15:8>(v2051)
  t484 = extract<63:56>(v2247)
  t485 = extract<55:48>(v2247)
  t486 = extract<47:40>(v2247)
  t487 = extract<39:32>(v2247)
  t488 = extract<31:24>(v2247)
  t489 = extract<23:16>(v2247)
  t490 = extract<15:8>(v2247)
  t491 = extract<63:56>(v2058)
  t492 = extract<55:48>(v2058)
  t493 = extract<47:40>(v2058)
  t494 = extract<39:32>(v2058)
  t495 = extract<31:24>(v2058)
  t496 = extract<23:16>(v2058)
  t497 = extract<15:8>(v2058)
  t498 = extract<63:56>(v2053)
  t499 = extract<55:48>(v2053)
  t500 = extract<47:40>(v2053)
  t501 = extract<39:32>(v2053)
  t502 = extract<31:24>(v2053)
  t503 = extract<23:16>(v2053)
  t504 = extract<15:8>(v2053)
  t505 = extract<63:56>(v2057)
  t506 = extract<55:48>(v2057)
  t507 = extract<47:40>(v2057)
  t508 = extract<39:32>(v2057)
  t509 = extract<31:24>(v2057)
  t510 = extract<23:16>(v2057)
  t511 = extract<15:8>(v2057)
  t512 = extract<63:56>(v2805)
  t513 = extract<55:48>(v2805)
  t514 = extract<47:40>(v2805)
  t515 = extract<39:32>(v2805)
  t516 = extract<31:24>(v2805)
  t517 = extract<23:16>(v2805)
  t518 = extract<15:8>(v2805)
  t519 = extract<63:56>(v2818)
  t520 = extract<55:48>(v2818)
  t521 = extract<47:40>(v2818)
  t522 = extract<39:32>(v2818)
  t523 = extract<31:24>(v2818)
  t524 = extract<23:16>(v2818)
  t525 = extract<15:8>(v2818)
  t526 = extract<63:56>(v3021)
  t527 = extract<55:48>(v3021)
  t528 = extract<47:40>(v3021)
  t529 = extract<39:32>(v3021)
  t530 = extract<31:24>(v3021)
  t531 = extract<23:16>(v3021)
  t532 = extract<15:8>(v3021)
  t533 = extract<63:56>(v3034)
  t534 = extract<55:48>(v3034)
  t535 = extract<47:40>(v3034)
  t536 = extract<39:32>(v3034)
  t537 = extract<31:24>(v3034)
  t538 = extract<23:16>(v3034)
  t539 = extract<15:8>(v3034)
  t540 = extract<63:56>(v3047)
  t541 = extract<55:48>(v3047)
  t542 = extract<47:40>(v3047)
  t543 = extract<39:32>(v3047)
  t544 = extract<31:24>(v3047)
  t545 = extract<23:16>(v3047)
  t546 = extract<15:8>(v3047)
  t547 = extract<63:56>(v3060)
  t548 = extract<55:48>(v3060)
  t549 = extract<47:40>(v3060)
  t550 = extract<39:32>(v3060)
  t551 = extract<31:24>(v3060)
  t552 = extract<23:16>(v3060)
  t553 = extract<15:8>(v3060)
  t554 = extract<63:56>(v3073)
  t555 = extract<55:48>(v3073)
  t556 = extract<47:40>(v3073)
  t557 = extract<39:32>(v3073)
  t558 = extract<31:24>(v3073)
  t559 = extract<23:16>(v3073)
  t560 = extract<15:8>(v3073)
  t561 = extract<63:56>(v3086)
  t562 = extract<55:48>(v3086)
  t563 = extract<47:40>(v3086)
  t564 = extract<39:32>(v3086)
  t565 = extract<31:24>(v3086)
  t566 = extract<23:16>(v3086)
  t567 = extract<15:8>(v3086)
  t568 = extract<31:0>(v3168)
  t569 = (v3172 & 0x3ffffffc)
  t570 = (v3183 & 0x3fffffff)
  t571 = extract<31:0>(v3227)
  t572 = (v3234 & 0x3fffffff)
  t573 = -(v3186)
  t574 = extract<31:0>((v3260 + v3227))
  t575 = (v3262 & 0x3fffffff)
  t576 = -(v3289)
  t577 = ((((((~(v3254) & ~(v3258)) == 1) ? 0x1 : 0x0) & ((v3338 == 1) ? 0x1 : 0x0)) | (((~(v3325) & ~(v3329)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3308))
  t578 = zext<?>(v3364)
  t579 = (v3588 & 0x3fffffff)
  t580 = (v3175 - v3597)
  t581 = extract<31:0>(v3642)
  t582 = (extract<31:0>(v3227) + v3644)
  t583 = (0x3fffffff & v3653)
  t584 = (v3237 - v3662)
  t585 = (v3644 & 0x3fffffff)
  t586 = ((((((~(v3636) & ~(v3640)) == 1) ? 0x1 : 0x0) & ((v3714 == 1) ? 0x1 : 0x0)) | (((~(v3701) & ~(v3705)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3308))
  t587 = zext<?>(v3747)
  t588 = (extract<31:0>(v2818) * 0xd130f4c7)
  t589 = (v3779 & 0xfff)
  t590 = extract<63:56>(v3780)
  t591 = extract<55:48>(v3780)
  t592 = extract<47:40>(v3780)
  t593 = extract<39:32>(v3780)
  t594 = extract<31:24>(v3779)
  t595 = extract<23:16>(v3779)
  t596 = extract<15:8>(v3779)
  t597 = (v3779 >> 0xc)
  t598 = -(extract<15:0>(v3824))
  t599 = (v3871 + extract<31:0>(v3911))
  t600 = (v3930 & 0xfff)
  t601 = (0xfff & v3930)
  t602 = (v3930 << 0xc)
  t603 = (v3973 | v3832)
  t604 = (v3779 >> 0x18)
  t605 = -(extract<15:0>(v3941))
  t606 = (v4023 & 0xfff)
  t607 = (extract<7:0>(v3998) + (((((~(v3905) & ~(v3909)) == 1) ? 0x1 : 0x0) & ((v4037 == 1) ? 0x1 : 0x0)) | (((~(v4015) & ~(v4019)) == 1) ? 0x1 : 0x0)))
  t608 = zext<?>(v4136)
  t609 = (v4137 << 0x18)
  t610 = (v3981 & 0xffffff)
  t611 = (v4148 | v4140)
  t612 = extract<31:24>(v4156)
  t613 = extract<23:16>(v4156)
  t614 = extract<15:8>(v4156)
  t615 = extract<63:56>(v4352)
  t616 = extract<55:48>(v4352)
  t617 = extract<47:40>(v4352)
  t618 = extract<39:32>(v4352)
  t619 = extract<31:24>(v4352)
  t620 = extract<23:16>(v4352)
  t621 = extract<15:8>(v4352)
  t622 = (v4623 - v4630)
  t623 = (extract<31:0>(v4642) & extract<31:0>(v4570))
  t624 = extract<63:56>(v4645)
  t625 = extract<55:48>(v4645)
  t626 = extract<47:40>(v4645)
  t627 = extract<39:32>(v4645)
  t628 = extract<31:24>(v4644)
  t629 = extract<23:16>(v4644)
  t630 = extract<15:8>(v4644)
  t631 = extract<63:56>(v5442)
  t632 = extract<55:48>(v5442)
  t633 = extract<47:40>(v5442)
  t634 = extract<39:32>(v5442)
  t635 = extract<31:24>(v5442)
  t636 = extract<23:16>(v5442)
  t637 = extract<15:8>(v5442)
  t638 = extract<63:56>(v5461)
  t639 = extract<55:48>(v5461)
  t640 = extract<47:40>(v5461)
  t641 = extract<39:32>(v5461)
  t642 = extract<31:24>(v5461)
  t643 = extract<23:16>(v5461)
  t644 = extract<15:8>(v5461)
  t645 = extract<63:56>(v5480)
  t646 = extract<55:48>(v5480)
  t647 = extract<47:40>(v5480)
  t648 = extract<39:32>(v5480)
  t649 = extract<31:24>(v5480)
  t650 = extract<23:16>(v5480)
  t651 = extract<15:8>(v5480)
  t652 = (v5575 - v5582)
  t653 = (extract<31:0>(v5594) & extract<31:0>(v5522))
  t654 = extract<63:56>(v5597)
  t655 = extract<55:48>(v5597)
  t656 = extract<47:40>(v5597)
  t657 = extract<39:32>(v5597)
  t658 = extract<31:24>(v5596)
  t659 = extract<23:16>(v5596)
  t660 = extract<15:8>(v5596)
  t661 = extract<63:56>(v5768)
  t662 = extract<55:48>(v5768)
  t663 = extract<47:40>(v5768)
  t664 = extract<39:32>(v5768)
  t665 = extract<31:24>(v5768)
  t666 = extract<23:16>(v5768)
  t667 = extract<15:8>(v5768)
  t668 = extract<63:56>(v5808)
  t669 = extract<55:48>(v5808)
  t670 = extract<47:40>(v5808)
  t671 = extract<39:32>(v5808)
  t672 = extract<31:24>(v5808)
  t673 = extract<23:16>(v5808)
  t674 = extract<15:8>(v5808)
  t675 = extract<63:56>(v5888)
  t676 = extract<55:48>(v5888)
  t677 = extract<47:40>(v5888)
  t678 = extract<39:32>(v5888)
  t679 = extract<31:24>(v5888)
  t680 = extract<23:16>(v5888)
  t681 = extract<15:8>(v5888)
  t682 = extract<63:56>(v6454)
  t683 = extract<55:48>(v6454)
  t684 = extract<47:40>(v6454)
  t685 = extract<39:32>(v6454)
  t686 = extract<31:24>(v6454)
  t687 = extract<23:16>(v6454)
  t688 = extract<15:8>(v6454)
  t689 = (v6670 - v6677)
  t690 = ((v6685 == 1) ? 0x1 : 0x0)
  t691 = extract<63:56>(v6733)
  t692 = extract<55:48>(v6733)
  t693 = extract<47:40>(v6733)
  t694 = extract<39:32>(v6733)
  t695 = extract<31:24>(v6733)
  t696 = extract<23:16>(v6733)
  t697 = extract<15:8>(v6733)
  t698 = (v6759 - v6766)
  t699 = (v6850 - v6857)
  t700 = extract<63:56>(v6924)
  t701 = extract<55:48>(v6924)
  t702 = extract<47:40>(v6924)
  t703 = extract<39:32>(v6924)
  t704 = extract<31:24>(v6924)
  t705 = extract<23:16>(v6924)
  t706 = extract<15:8>(v6924)
  t707 = ((((v6774 == 1) ? 0x1 : 0x0) & ((v6685 == 1) ? 0x1 : 0x0)) & ((v6865 == 1) ? 0x1 : 0x0))
  t708 = zext<?>(v7016)
  t709 = extract<63:56>(v7043)
  t710 = extract<55:48>(v7043)
  t711 = extract<47:40>(v7043)
  t712 = extract<39:32>(v7043)
  t713 = extract<31:24>(v7043)
  t714 = extract<23:16>(v7043)
  t715 = extract<15:8>(v7043)
  t716 = (0x123be781 * v3779)
  t717 = (0x5cbe5c7f + v7092)
  t718 = (v7097 + 0x91dc7b06)
  t719 = (v7106 >> 0x18)
  t720 = (v7106 >> 0x8)
  t721 = (v7127 & 0xffff00)
  t722 = (v7137 | v7117)
  t723 = (v7106 << 0x8)
  t724 = (v7155 & 0xff0000)
  t725 = (v7145 & 0xffff)
  t726 = (v7175 | v7165)
  t727 = (v7106 << 0x18)
  t728 = (v7191 | v7183)
  t729 = extract<63:56>(v7972)
  t730 = extract<55:48>(v7972)
  t731 = extract<47:40>(v7972)
  t732 = extract<39:32>(v7972)
  t733 = extract<31:24>(v7972)
  t734 = extract<23:16>(v7972)
  t735 = extract<15:8>(v7972)
  t736 = extract<63:56>(v7367)
  t737 = extract<55:48>(v7367)
  t738 = extract<47:40>(v7367)
  t739 = extract<39:32>(v7367)
  t740 = extract<31:24>(v7367)
  t741 = extract<23:16>(v7367)
  t742 = extract<15:8>(v7367)
  t743 = extract<63:56>(v7610)
  t744 = extract<55:48>(v7610)
  t745 = extract<47:40>(v7610)
  t746 = extract<39:32>(v7610)
  t747 = extract<31:24>(v7610)
  t748 = extract<23:16>(v7610)
  t749 = extract<15:8>(v7610)
  t750 = extract<63:56>(v7933)
  t751 = extract<55:48>(v7933)
  t752 = extract<47:40>(v7933)
  t753 = extract<39:32>(v7933)
  t754 = extract<31:24>(v7933)
  t755 = extract<23:16>(v7933)
  t756 = extract<15:8>(v7933)
  t757 = ((((v7968 == 0) ? 0x1 : 0x0) | 0x1) & 0xfb)
  t758 = zext<?>(v8045)
  t759 = extract<63:56>(v8083)
  t760 = extract<55:48>(v8083)
  t761 = extract<47:40>(v8083)
  t762 = extract<39:32>(v8083)
  t763 = extract<31:24>(v8083)
  t764 = extract<23:16>(v8083)
  t765 = extract<15:8>(v8083)
  t766 = extract<63:56>(v8182)
  t767 = extract<55:48>(v8182)
  t768 = extract<47:40>(v8182)
  t769 = extract<39:32>(v8182)
  t770 = extract<31:24>(v8182)
  t771 = extract<23:16>(v8182)
  t772 = extract<15:8>(v8182)
  t773 = extract<63:56>(v8352)
  t774 = extract<55:48>(v8352)
  t775 = extract<47:40>(v8352)
  t776 = extract<39:32>(v8352)
  t777 = extract<31:24>(v8352)
  t778 = extract<23:16>(v8352)
  t779 = extract<15:8>(v8352)
  t780 = ((((v6685 == 1) ? 0x1 : 0x0) & ((v6865 == 1) ? 0x1 : 0x0)) & ((v6774 == 1) ? 0x1 : 0x0))
  t781 = zext<?>(v8515)
  t782 = (v8516 | 0x6389f705)
  t783 = (extract<31:0>(v8654) ^ extract<31:0>(v8676))
  t784 = (0xc4556d8b * v8695)
  t785 = (extract<31:0>(v8719) ^ extract<31:0>(v8741))
  t786 = (0xad51d691 * v8748)
  t787 = (v8756 ^ v8703)
  t788 = (v8761 ^ 0xd9b39fa4)
  t789 = (v8771 + 0x5896e0e)
  t790 = (v8779 * v3779)
  t791 = (v8761 ^ 0x4070dfac)
  t792 = (v8793 + v8788)
  t793 = (v8801 + 0x9d1b5fea)
  t794 = (v8810 >> 0x8)
  t795 = (v8821 & 0xffff00)
  t796 = (v8810 >> 0x18)
  t797 = (v8831 | v8841)
  t798 = (v8810 << 0x8)
  t799 = (v8859 & 0xff0000)
  t800 = (v8849 & 0xffff)
  t801 = (v8879 | v8869)
  t802 = (v8810 << 0x18)
  t803 = (v8895 | v8887)
  t804 = extract<63:56>(v9108)
  t805 = extract<55:48>(v9108)
  t806 = extract<47:40>(v9108)
  t807 = extract<39:32>(v9108)
  t808 = extract<31:24>(v9108)
  t809 = extract<23:16>(v9108)
  t810 = extract<15:8>(v9108)
  t811 = extract<63:56>(v9397)
  t812 = extract<55:48>(v9397)
  t813 = extract<47:40>(v9397)
  t814 = extract<39:32>(v9397)
  t815 = extract<31:24>(v9397)
  t816 = extract<23:16>(v9397)
  t817 = extract<15:8>(v9397)
  t818 = extract<63:56>(v9401)
  t819 = extract<55:48>(v9401)
  t820 = extract<47:40>(v9401)
  t821 = extract<39:32>(v9401)
  t822 = extract<31:24>(v9401)
  t823 = extract<23:16>(v9401)
  t824 = extract<15:8>(v9401)
  t825 = extract<63:56>(v9417)
  t826 = extract<55:48>(v9417)
  t827 = extract<47:40>(v9417)
  t828 = extract<39:32>(v9417)
  t829 = extract<31:24>(v9417)
  t830 = extract<23:16>(v9417)
  t831 = extract<15:8>(v9417)
  t832 = extract<63:56>(v9375)
  t833 = extract<55:48>(v9375)
  t834 = extract<47:40>(v9375)
  t835 = extract<39:32>(v9375)
  t836 = extract<31:24>(v9375)
  t837 = extract<23:16>(v9375)
  t838 = extract<15:8>(v9375)
  t839 = extract<63:56>(v9409)
  t840 = extract<55:48>(v9409)
  t841 = extract<47:40>(v9409)
  t842 = extract<39:32>(v9409)
  t843 = extract<31:24>(v9409)
  t844 = extract<23:16>(v9409)
  t845 = extract<15:8>(v9409)
  t846 = extract<63:56>(v9556)
  t847 = extract<55:48>(v9556)
  t848 = extract<47:40>(v9556)
  t849 = extract<39:32>(v9556)
  t850 = extract<31:24>(v9556)
  t851 = extract<23:16>(v9556)
  t852 = extract<15:8>(v9556)
  t853 = extract<63:56>(v9521)
  t854 = extract<55:48>(v9521)
  t855 = extract<47:40>(v9521)
  t856 = extract<39:32>(v9521)
  t857 = extract<31:24>(v9521)
  t858 = extract<23:16>(v9521)
  t859 = extract<15:8>(v9521)
  t860 = (v9794 & v9779)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801bc111: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ba8f39: mov rbp, rsp
    rbp = v2770;

    // 0x180ba8f43: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180ba8f4e: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180ba8f5a: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180ba8f63: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x180ba8f6f: mov rdi, r12
    rdi = v2673;

    // 0x180ba8f72: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x180ba8f9e: mov r9, rsi
    r9 = v2885;

    // 0x180ba8fd6: mov rdx, rsi
    rdx = v2950;

    // 0x180ba8fd9: mov r12, rsi
    r12 = v2950;

    // 0x180ba8fec: mov rdx, rdi
    rdx = v2844;

    // 0x180ba8ff6: mov rdi, qword ptr [rdi + 0x50]
    rdi = v2234;

    // 0x180ba9004: imul rsi, rdi
    rsi = v2966;

    // 0x180ba900b: mov rcx, qword ptr [rdx + 0x78]
    rcx = v2048;

    // 0x180ba9016: mov rax, qword ptr [rdx + 0x80]
    rax = v2049;

    // 0x180ba9024: mov rax, qword ptr [rdx + 0xb8]
    rax = v2054;

    // 0x180ba9032: mov rax, qword ptr [rdx + 0xc8]
    rax = v2051;

    // 0x180ba9040: mov rax, qword ptr [rdx + 0xf0]
    rax = v2247;

    // 0x180ba904e: mov rax, qword ptr [rdx + 0x120]
    rax = v2058;

    // 0x180ba905c: mov rax, qword ptr [rdx + 0x170]
    rax = v2411;

    // 0x180ba90b5: imul r9, rcx
    r9 = t1;

    // 0x180ba90b9: mov r15d, r9d
    r15 = t2;

    // 0x180ba90bc: and r15d, 0x3ffffffc
    r15 = t3;

    // 0x180ba90c3: lea ecx, [rax + r9]
    rcx = t4;

    // 0x180ba90c7: and ecx, ebx
    rcx = t5;

    // 0x180ba90c9: mov r8, rax
    r8 = v3153;

    // 0x180ba90cc: mov r10, rax
    r10 = v3153;

    // 0x180ba90dc: mov r14, r9
    r14 = v3168;

    // 0x180ba90df: shr r14, 0x1e
    r14 = t6;

    // 0x180ba90e3: mov r11d, r14d
    r11 = t7;

    // 0x180ba90e6: and r11d, ebx
    r11 = t8;

    // 0x180ba90ed: seta al
    rax = t9;

    // 0x180ba90f0: lea esi, [rax + r14]
    rsi = t10;

    // 0x180ba90f4: add r8d, esi
    r8 = t10;

    // 0x180ba90f7: mov r13d, r8d
    r13 = t10;

    // 0x180ba90fa: shl r8, 0x1e
    r8 = t11;

    // 0x180ba90fe: or rcx, r8
    rcx = t12;

    // 0x180ba9101: and r13d, ebx
    r13 = t13;

    // 0x180ba9104: mov r8, r10
    r8 = v3196;

    // 0x180ba910b: mov r10, r9
    r10 = v3168;

    // 0x180ba910e: shr r10, 0x3c
    r10 = t14;

    // 0x180ba9112: add r8b, r10b
    r8 = t15;

    // 0x180ba9118: seta dl
    rdx = t16;

    // 0x180ba9121: sete sil
    rsi = t17;

    // 0x180ba9125: and al, sil
    rax = t18;

    // 0x180ba9128: or al, dl
    rax = t19;

    // 0x180ba912a: add al, r8b
    rax = t20;

    // 0x180ba912d: movzx eax, al
    rax = t21;

    // 0x180ba9130: shl rax, 0x3c
    rax = t22;

    // 0x180ba913e: and rcx, r13
    rcx = t23;

    // 0x180ba9141: or rcx, rax
    rcx = t24;

    // 0x180ba9144: mov rsi, r12
    rsi = v2954;

    // 0x180ba9147: mov rax, r12
    rax = v2954;

    // 0x180ba914a: sub rax, rcx
    rax = t25;

    // 0x180ba914d: imul rax, rdi
    rax = v3395;

    // 0x180ba915f: mov r8, qword ptr [rbp - 0x58]
    r8 = v2846;

    // 0x180ba918d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2987;

    // 0x180ba91a8: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2831;

    // 0x180ba91c3: sub rcx, rax
    rcx = v3526;

    // 0x180ba91d8: add rdx, rax
    rdx = v3492;

    // 0x180ba91db: lea rax, [rdx + rbp]
    rax = v2782;

    // 0x180ba91f1: add r9d, eax
    r9 = t26;

    // 0x180ba91f4: and r9d, ebx
    r9 = t27;

    // 0x180ba91f7: mov rcx, rax
    rcx = v3586;

    // 0x180ba91fa: mov rdx, rax
    rdx = v3586;

    // 0x180ba920d: seta al
    rax = t28;

    // 0x180ba9210: add ecx, eax
    rcx = t29;

    // 0x180ba9212: add r14d, ecx
    r14 = t30;

    // 0x180ba9215: and ebx, r14d
    rbx = t31;

    // 0x180ba9218: shl r14, 0x1e
    r14 = t32;

    // 0x180ba921c: or r9, r14
    r9 = t33;

    // 0x180ba9223: add dl, r10b
    rdx = t15;

    // 0x180ba9229: seta bl
    rbx = t34;

    // 0x180ba9232: sete cl
    rcx = t35;

    // 0x180ba9235: and al, cl
    rax = t36;

    // 0x180ba9237: or al, bl
    rax = t37;

    // 0x180ba9239: add al, dl
    rax = t38;

    // 0x180ba923b: and r9, r13
    r9 = t39;

    // 0x180ba923e: movzx eax, al
    rax = t40;

    // 0x180ba9241: shl rax, 0x3c
    rax = t41;

    // 0x180ba9245: or r9, rax
    r9 = t42;

    // 0x180ba9248: mov r11, rsi
    r11 = v3391;

    // 0x180ba924b: sub r11, r9
    r11 = t43;

    // 0x180ba924e: imul r11, rdi
    r11 = v3767;

    // 0x180ba9252: imul esi, dword ptr [rbp - 0x40], 0xd130f4c7
    rsi = t44;

    // 0x180ba925e: lea r13d, [r12 + rsi]
    r13 = t44;

    // 0x180ba9262: mov ecx, r13d
    rcx = t44;

    // 0x180ba9265: sub r13d, edi
    r13 = t44;

    // 0x180ba9268: sub r13d, edi
    r13 = t44;

    // 0x180ba9277: and ecx, r10d
    rcx = t45;

    // 0x180ba927a: and r13d, r10d
    r13 = t46;

    // 0x180ba9288: mov eax, esi
    rax = t44;

    // 0x180ba9291: shr eax, 0xc
    rax = t47;

    // 0x180ba9294: add ebx, eax
    rbx = t47;

    // 0x180ba92a4: seta r8b
    r8 = t48;

    // 0x180ba92b3: add ebx, r8d
    rbx = t49;

    // 0x180ba92b6: mov ecx, ebx
    rcx = t49;

    // 0x180ba92b8: and ecx, r10d
    rcx = t50;

    // 0x180ba92bb: sub ebx, r15d
    rbx = t49;

    // 0x180ba92be: sub ebx, r14d
    rbx = t49;

    // 0x180ba92c1: and r10d, ebx
    r10 = t51;

    // 0x180ba92c4: shl ebx, 0xc
    rbx = t52;

    // 0x180ba92c7: or ebx, r13d
    rbx = t53;

    // 0x180ba92ce: mov r13d, esi
    r13 = t44;

    // 0x180ba92d1: shr r13d, 0x18
    r13 = t54;

    // 0x180ba92db: seta dl
    rdx = t55;

    // 0x180ba92de: add eax, r8d
    rax = t56;

    // 0x180ba92e6: sete al
    rax = t57;

    // 0x180ba92e9: and r8b, al
    r8 = t58;

    // 0x180ba92ec: or r8b, dl
    r8 = t59;

    // 0x180ba92f3: seta al
    rax = t60;

    // 0x180ba9303: sete cl
    rcx = t61;

    // 0x180ba930f: add r13b, r12b
    r13 = t62;

    // 0x180ba9312: add r13b, r8b
    r13 = t63;

    // 0x180ba9315: sub r13b, r14b
    r13 = t63;

    // 0x180ba9318: movzx eax, r13b
    rax = t64;

    // 0x180ba931c: shl eax, 0x18
    rax = t65;

    // 0x180ba931f: and ebx, 0xffffff
    rbx = t66;

    // 0x180ba9325: or ebx, eax
    rbx = t67;

    // 0x180ba9335: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2846;

    // 0x180ba933c: mov r15, qword ptr [rbp - 0x50]
    r15 = v3498;

    // 0x180ba936a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2885;

    // 0x180ba93d0: mov r14, qword ptr [rbp - 0x28]
    r14 = v2831;

    // 0x180ba93d4: mov rdi, r14
    rdi = v4312;

    // 0x180ba93f4: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t68;

    // 0x180ba9406: mov rsi, rcx
    rsi = v4344;

    // 0x180ba9409: mov r10, rcx
    r10 = v4344;

    // 0x180ba940c: xor rsi, rax
    rsi = t69;

    // 0x180ba940f: imul rsi, rax
    rsi = t70;

    // 0x180ba9413: mov rcx, rsi
    rcx = v4361;

    // 0x180ba9416: shr rcx, 0x3c
    rcx = t71;

    // 0x180ba941a: mov r13, rsi
    r13 = v4361;

    // 0x180ba941d: shr r13, 0x20
    r13 = t72;

    // 0x180ba9421: shr r13, cl
    r13 = t73;

    // 0x180ba9424: xor r13, rsi
    r13 = t74;

    // 0x180ba9431: mov r9, r10
    r9 = v4352;

    // 0x180ba9434: xor r9, r8
    r9 = t75;

    // 0x180ba9437: imul r9, r8
    r9 = t76;

    // 0x180ba943b: mov rcx, r9
    rcx = v4408;

    // 0x180ba943e: shr rcx, 0x3c
    rcx = t77;

    // 0x180ba9442: mov rsi, r9
    rsi = v4408;

    // 0x180ba9445: shr rsi, 0x20
    rsi = t78;

    // 0x180ba9449: shr rsi, cl
    rsi = t79;

    // 0x180ba944c: imul r13, rax
    r13 = t80;

    // 0x180ba9450: xor rsi, r9
    rsi = t81;

    // 0x180ba9453: imul rsi, r8
    rsi = t82;

    // 0x180ba9457: xor rsi, r13
    rsi = t83;

    // 0x180ba9464: mov r8, r10
    r8 = v4352;

    // 0x180ba946e: xor r8, rax
    r8 = t84;

    // 0x180ba9471: imul r8, rax
    r8 = t85;

    // 0x180ba9475: mov rcx, r8
    rcx = v4481;

    // 0x180ba9478: shr rcx, 0x3c
    rcx = t86;

    // 0x180ba947c: mov r9, r8
    r9 = v4481;

    // 0x180ba947f: shr r9, 0x20
    r9 = t87;

    // 0x180ba9483: shr r9, cl
    r9 = t88;

    // 0x180ba9490: xor rcx, rsi
    rcx = t89;

    // 0x180ba9493: xor r9, r8
    r9 = t90;

    // 0x180ba9496: imul r9, rax
    r9 = t91;

    // 0x180ba949a: xor r9, r13
    r9 = t92;

    // 0x180ba94a7: xor r8, r9
    r8 = t93;

    // 0x180ba94aa: mov rax, rdx
    rax = v4310;

    // 0x180ba94b2: or r8, rcx
    r8 = t94;

    // 0x180ba94b5: sete sil
    rsi = t95;

    // 0x180ba94c3: mov r9, r10
    r9 = v4352;

    // 0x180ba94c6: xor r9, r8
    r9 = t96;

    // 0x180ba94c9: imul r9, r8
    r9 = t97;

    // 0x180ba94cd: mov rcx, r9
    rcx = v4583;

    // 0x180ba94d0: shr rcx, 0x3c
    rcx = t98;

    // 0x180ba94d4: mov r10, r9
    r10 = v4583;

    // 0x180ba94d7: shr r10, 0x20
    r10 = t99;

    // 0x180ba94db: shr r10, cl
    r10 = t100;

    // 0x180ba94de: xor r10, r9
    r10 = t101;

    // 0x180ba94e1: imul r10, r8
    r10 = t102;

    // 0x180ba94e5: xor r10, r13
    r10 = t103;

    // 0x180ba94fa: sete dl
    rdx = t104;

    // 0x180ba94fd: and edx, esi
    rdx = t105;

    // 0x180ba94ff: imul r11, rdx
    r11 = t106;

    // 0x180ba9507: add r11, rax
    r11 = t107;

    // 0x180ba951a: mov r9, qword ptr [rbp - 0x10]
    r9 = v2917;

    // 0x180ba9522: add r12, r11
    r12 = v4227;

    // 0x180ba9529: sub rax, r11
    rax = v4684;

    // 0x180ba9561: mov r12, qword ptr [rbp - 0x90]
    r12 = v3034;

    // 0x180ba9568: imul rax, r12
    rax = t108;

    // 0x180ba956c: add r11, rax
    r11 = t109;

    // 0x180ba95b3: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2987;

    // 0x180ba95b7: mov rax, rdi
    rax = v4836;

    // 0x180ba95c7: mov r8, r14
    r8 = v4312;

    // 0x180ba95d7: imul rsi, rdx
    rsi = t110;

    // 0x180ba95db: add rax, rsi
    rax = t111;

    // 0x180ba95e1: mov r14, qword ptr [rbp - 0x20]
    r14 = v3442;

    // 0x180ba95e9: sub rax, rcx
    rax = v4891;

    // 0x180ba95f6: add rdx, rax
    rdx = t112;

    // 0x180ba960d: sub rax, rcx
    rax = v4940;

    // 0x180ba9610: sub rax, rdx
    rax = v4952;

    // 0x180ba9623: add r10, rcx
    r10 = v4978;

    // 0x180ba9626: add r10, rdx
    r10 = v4986;

    // 0x180ba9629: mov r15, qword ptr [rbp - 0x30]
    r15 = v2885;

    // 0x180ba9631: add r10, rsi
    r10 = v4994;

    // 0x180ba9664: add rax, rdx
    rax = v5038;

    // 0x180ba9667: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3586;

    // 0x180ba966e: add rdx, rsi
    rdx = v5038;

    // 0x180ba9675: sub rax, rdx
    rax = v5052;

    // 0x180ba9678: add rdx, rcx
    rdx = v5029;

    // 0x180ba9696: sub rcx, rax
    rcx = v5114;

    // 0x180ba96a6: add rdx, rax
    rdx = v5082;

    // 0x180ba96b6: mov r9, rax
    r9 = v5150;

    // 0x180ba96c3: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3047;

    // 0x180ba96ca: mov rdx, rdi
    rdx = v5162;

    // 0x180ba96cd: xor rdx, rax
    rdx = t113;

    // 0x180ba96d0: imul rdx, rax
    rdx = t114;

    // 0x180ba96d4: mov rcx, rdx
    rcx = v5173;

    // 0x180ba96d7: shr rcx, 0x3c
    rcx = t115;

    // 0x180ba96db: mov r14, rdx
    r14 = v5173;

    // 0x180ba96de: shr r14, 0x20
    r14 = t116;

    // 0x180ba96e2: shr r14, cl
    r14 = t117;

    // 0x180ba96e9: add r9, rsi
    r9 = v5158;

    // 0x180ba96f0: xor r14, rdx
    r14 = t118;

    // 0x180ba96f3: imul r14, rax
    r14 = t119;

    // 0x180ba9701: mov rsi, rdi
    rsi = v5162;

    // 0x180ba9704: mov rbx, rdi
    rbx = v5162;

    // 0x180ba9707: xor rsi, rdx
    rsi = t120;

    // 0x180ba970a: imul rsi, rdx
    rsi = t121;

    // 0x180ba970e: mov rcx, rsi
    rcx = v5249;

    // 0x180ba9711: shr rcx, 0x3c
    rcx = t122;

    // 0x180ba9715: mov rax, rsi
    rax = v5249;

    // 0x180ba9718: shr rax, 0x20
    rax = t123;

    // 0x180ba971c: shr rax, cl
    rax = t124;

    // 0x180ba9729: mov r8, rbx
    r8 = v5240;

    // 0x180ba972c: xor r8, rdi
    r8 = t125;

    // 0x180ba972f: imul r8, rdi
    r8 = t126;

    // 0x180ba9733: mov rcx, r8
    rcx = v5289;

    // 0x180ba9736: shr rcx, 0x3c
    rcx = t127;

    // 0x180ba973a: mov r10, r8
    r10 = v5289;

    // 0x180ba973d: shr r10, 0x20
    r10 = t128;

    // 0x180ba9741: shr r10, cl
    r10 = t129;

    // 0x180ba9744: xor rax, rsi
    rax = t130;

    // 0x180ba9747: imul rax, rdx
    rax = t131;

    // 0x180ba974b: xor r10, r8
    r10 = t132;

    // 0x180ba974e: imul r10, rdi
    r10 = t133;

    // 0x180ba9752: xor r10, rax
    r10 = t134;

    // 0x180ba975f: xor rdx, r10
    rdx = t135;

    // 0x180ba976c: mov rdi, rbx
    rdi = v5240;

    // 0x180ba976f: xor rdi, rsi
    rdi = t136;

    // 0x180ba9772: imul rdi, rsi
    rdi = t137;

    // 0x180ba9776: mov rcx, rdi
    rcx = v5367;

    // 0x180ba9779: shr rcx, 0x3c
    rcx = t138;

    // 0x180ba977d: mov r8, rdi
    r8 = v5367;

    // 0x180ba9780: shr r8, 0x20
    r8 = t139;

    // 0x180ba9784: shr r8, cl
    r8 = t140;

    // 0x180ba9787: xor r8, rdi
    r8 = t141;

    // 0x180ba978a: imul r8, rsi
    r8 = t142;

    // 0x180ba978e: xor r8, rax
    r8 = t143;

    // 0x180ba979b: xor rcx, r8
    rcx = t144;

    // 0x180ba979e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4727;

    // 0x180ba97b4: imul rdi, r12
    rdi = t145;

    // 0x180ba97c3: add r11, rdi
    r11 = v5442;

    // 0x180ba97ca: xor r14, rax
    r14 = t146;

    // 0x180ba97de: add rsi, r14
    rsi = t147;

    // 0x180ba97e3: or rcx, rdx
    rcx = t148;

    // 0x180ba97e6: sete dil
    rdi = t149;

    // 0x180ba97f4: mov r8, rbx
    r8 = v5240;

    // 0x180ba97f7: xor r8, rdx
    r8 = t150;

    // 0x180ba97fa: imul r8, rdx
    r8 = t151;

    // 0x180ba97fe: mov rcx, r8
    rcx = v5535;

    // 0x180ba9801: shr rcx, 0x3c
    rcx = t152;

    // 0x180ba9805: mov r11, r8
    r11 = v5535;

    // 0x180ba9808: shr r11, 0x20
    r11 = t153;

    // 0x180ba980c: shr r11, cl
    r11 = t154;

    // 0x180ba980f: xor r11, r8
    r11 = t155;

    // 0x180ba9812: imul r11, rdx
    r11 = t156;

    // 0x180ba9816: xor r11, rax
    r11 = t157;

    // 0x180ba982b: sete al
    rax = t158;

    // 0x180ba982e: and eax, edi
    rax = t159;

    // 0x180ba9830: mov r9, rax
    r9 = v5597;

    // 0x180ba9841: mov rdi, rbx
    rdi = v5240;

    // 0x180ba9844: xor rdi, rdx
    rdi = t160;

    // 0x180ba9847: imul rdi, rdx
    rdi = t161;

    // 0x180ba984b: mov rcx, rdi
    rcx = v5628;

    // 0x180ba984e: shr rcx, 0x3c
    rcx = t162;

    // 0x180ba9852: mov rax, rdi
    rax = v5628;

    // 0x180ba9855: shr rax, 0x20
    rax = t163;

    // 0x180ba9859: shr rax, cl
    rax = t164;

    // 0x180ba985c: xor rax, rdi
    rax = t165;

    // 0x180ba9869: mov r11, rbx
    r11 = v5240;

    // 0x180ba986c: xor r11, r8
    r11 = t166;

    // 0x180ba986f: imul r11, r8
    r11 = t167;

    // 0x180ba9873: mov rcx, r11
    rcx = v5675;

    // 0x180ba9876: shr rcx, 0x3c
    rcx = t168;

    // 0x180ba987a: mov rdi, r11
    rdi = v5675;

    // 0x180ba987d: shr rdi, 0x20
    rdi = t169;

    // 0x180ba9881: shr rdi, cl
    rdi = t170;

    // 0x180ba9884: imul rax, rdx
    rax = t171;

    // 0x180ba9888: xor rdi, r11
    rdi = t172;

    // 0x180ba988b: imul rdi, r8
    rdi = t173;

    // 0x180ba988f: xor rax, rdi
    rax = t174;

    // 0x180ba989c: mov r8, rbx
    r8 = v5240;

    // 0x180ba989f: xor r8, rdx
    r8 = t175;

    // 0x180ba98a2: imul r8, rdx
    r8 = t176;

    // 0x180ba98a6: mov rcx, r8
    rcx = v5737;

    // 0x180ba98a9: shr rcx, 0x3c
    rcx = t177;

    // 0x180ba98ad: mov r11, r8
    r11 = v5737;

    // 0x180ba98b0: shr r11, 0x20
    r11 = t178;

    // 0x180ba98b4: shr r11, cl
    r11 = t179;

    // 0x180ba98c1: xor rcx, rax
    rcx = t180;

    // 0x180ba98c4: mov r10, rcx
    r10 = v5768;

    // 0x180ba98ce: xor r11, r8
    r11 = t181;

    // 0x180ba98d1: imul r11, rdx
    r11 = t182;

    // 0x180ba98d5: xor r11, rdi
    r11 = t183;

    // 0x180ba98e2: xor rax, r11
    rax = t184;

    // 0x180ba98e5: mov r11, rax
    r11 = v5808;

    // 0x180ba98f9: mov rdx, rbx
    rdx = v5240;

    // 0x180ba98fc: xor rdx, rax
    rdx = t185;

    // 0x180ba98ff: imul rdx, rax
    rdx = t186;

    // 0x180ba9903: mov rcx, rdx
    rcx = v5839;

    // 0x180ba9906: shr rcx, 0x3c
    rcx = t187;

    // 0x180ba990a: mov r8, rdx
    r8 = v5839;

    // 0x180ba990d: shr r8, 0x20
    r8 = t188;

    // 0x180ba9911: shr r8, cl
    r8 = t189;

    // 0x180ba9914: xor r8, rdx
    r8 = t190;

    // 0x180ba9917: imul r8, rax
    r8 = t191;

    // 0x180ba991b: xor r8, rdi
    r8 = t192;

    // 0x180ba9928: xor rax, r8
    rax = t193;

    // 0x180ba992b: mov rdx, rax
    rdx = v5888;

    // 0x180ba9935: imul rsi, r9
    rsi = t194;

    // 0x180ba9939: mov r14, qword ptr [rbp - 0x20]
    r14 = v3442;

    // 0x180ba994d: sub r9, rsi
    r9 = t195;

    // 0x180ba995b: mov rcx, r11
    rcx = v5815;

    // 0x180ba995e: or rcx, r10
    rcx = t196;

    // 0x180ba9963: or rcx, rdx
    rcx = t197;

    // 0x180ba9966: sete al
    rax = t198;

    // 0x180ba9973: mov r8, rbx
    r8 = v5240;

    // 0x180ba9976: xor r8, rdx
    r8 = t199;

    // 0x180ba9979: imul r8, rdx
    r8 = t200;

    // 0x180ba997d: mov rcx, r8
    rcx = v5986;

    // 0x180ba9980: shr rcx, 0x3c
    rcx = t201;

    // 0x180ba9984: mov r11, r8
    r11 = v5986;

    // 0x180ba9987: shr r11, 0x20
    r11 = t202;

    // 0x180ba998b: shr r11, cl
    r11 = t203;

    // 0x180ba9991: mov rbx, rax
    rbx = v6015;

    // 0x180ba9998: xor r11, r8
    r11 = t204;

    // 0x180ba999b: imul r11, rdx
    r11 = t205;

    // 0x180ba999f: xor r11, rdi
    r11 = t206;

    // 0x180ba99a2: add r9, rsi
    r9 = v5908;

    // 0x180ba99a5: sub r11, r9
    r11 = t207;

    // 0x180ba99b2: add r12, r11
    r12 = t208;

    // 0x180ba99bf: mov r8, qword ptr [rbp - 0x48]
    r8 = v3153;

    // 0x180ba99c3: mov rdi, r8
    rdi = v6081;

    // 0x180ba99c6: xor rdi, rdx
    rdi = v6079;

    // 0x180ba99cd: mov rcx, rdi
    rcx = v6092;

    // 0x180ba99d4: mov rsi, rdi
    rsi = v6092;

    // 0x180ba99e8: mov rax, r8
    rax = v6081;

    // 0x180ba99eb: xor rax, r11
    rax = v6121;

    // 0x180ba99f2: mov rcx, rax
    rcx = v6132;

    // 0x180ba99f9: mov r14, rax
    r14 = v6132;

    // 0x180ba9a2b: mov rdi, r8
    rdi = v6081;

    // 0x180ba9a2e: xor rdi, rdx
    rdi = v6199;

    // 0x180ba9a35: mov rcx, rdi
    rcx = v6210;

    // 0x180ba9a3c: mov r11, rdi
    r11 = v6210;

    // 0x180ba9a6a: xor r8, rax
    r8 = v6273;

    // 0x180ba9a71: mov rcx, r8
    rcx = v6282;

    // 0x180ba9a78: mov rdi, r8
    rdi = v6282;

    // 0x180ba9aa8: add r12, r9
    r12 = v6053;

    // 0x180ba9aab: mov rax, qword ptr [rbp - 0x10]
    rax = v2917;

    // 0x180ba9ab1: mov rsi, rcx
    rsi = v6363;

    // 0x180ba9ab8: mov r10, qword ptr [rbp - 0x38]
    r10 = v4645;

    // 0x180ba9acd: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4352;

    // 0x180ba9ad4: xor rdx, rax
    rdx = t209;

    // 0x180ba9ad7: imul rdx, rax
    rdx = t210;

    // 0x180ba9adb: mov rcx, rdx
    rcx = v6414;

    // 0x180ba9ade: shr rcx, 0x3c
    rcx = t211;

    // 0x180ba9ae2: mov r8, rdx
    r8 = v6414;

    // 0x180ba9ae5: shr r8, 0x20
    r8 = t212;

    // 0x180ba9ae9: shr r8, cl
    r8 = t213;

    // 0x180ba9aec: xor r8, rdx
    r8 = t214;

    // 0x180ba9aef: imul r8, rax
    r8 = t215;

    // 0x180ba9af3: xor r8, r13
    r8 = t216;

    // 0x180ba9b07: sub rdi, r12
    rdi = t217;

    // 0x180ba9b0e: mov rax, r8
    rax = v6454;

    // 0x180ba9b11: sub rax, r12
    rax = t218;

    // 0x180ba9b14: sub rax, rdi
    rax = v6488;

    // 0x180ba9b21: add r8, rax
    r8 = t219;

    // 0x180ba9b2e: mov r14, qword ptr [rbp - 0x88]
    r14 = v2805;

    // 0x180ba9b35: mov r9, r14
    r9 = v6516;

    // 0x180ba9b38: xor r9, rax
    r9 = t220;

    // 0x180ba9b3b: imul r9, rax
    r9 = t221;

    // 0x180ba9b3f: mov rcx, r9
    rcx = v6527;

    // 0x180ba9b42: shr rcx, 0x3c
    rcx = t222;

    // 0x180ba9b46: mov rdx, r9
    rdx = v6527;

    // 0x180ba9b49: shr rdx, 0x20
    rdx = t223;

    // 0x180ba9b4d: shr rdx, cl
    rdx = t224;

    // 0x180ba9b50: xor rdx, r9
    rdx = t225;

    // 0x180ba9b5d: mov r15, r14
    r15 = v6516;

    // 0x180ba9b60: xor r15, r9
    r15 = t226;

    // 0x180ba9b63: imul r15, r9
    r15 = t227;

    // 0x180ba9b67: mov rcx, r15
    rcx = v6574;

    // 0x180ba9b6a: shr rcx, 0x3c
    rcx = t228;

    // 0x180ba9b6e: mov r11, r15
    r11 = v6574;

    // 0x180ba9b71: shr r11, 0x20
    r11 = t229;

    // 0x180ba9b75: shr r11, cl
    r11 = t230;

    // 0x180ba9b78: imul rdx, rax
    rdx = t231;

    // 0x180ba9b7c: xor r11, r15
    r11 = t232;

    // 0x180ba9b7f: imul r11, r9
    r11 = t233;

    // 0x180ba9b87: mov rax, qword ptr [rbp - 0x30]
    rax = v2885;

    // 0x180ba9b94: add r10, r12
    r10 = v6353;

    // 0x180ba9ba1: sub rsi, r10
    rsi = t234;

    // 0x180ba9baf: xor r11, rdx
    r11 = t235;

    // 0x180ba9bcd: mov rax, r14
    rax = v6516;

    // 0x180ba9bd0: xor rax, r9
    rax = t236;

    // 0x180ba9bd3: imul rax, r9
    rax = t237;

    // 0x180ba9bd7: mov rcx, rax
    rcx = v6702;

    // 0x180ba9bda: shr rcx, 0x3c
    rcx = t238;

    // 0x180ba9bde: mov r11, rax
    r11 = v6702;

    // 0x180ba9be1: shr r11, 0x20
    r11 = t239;

    // 0x180ba9be5: shr r11, cl
    r11 = t240;

    // 0x180ba9be8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4698;

    // 0x180ba9bec: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5461;

    // 0x180ba9bf0: mov r15, qword ptr [rbp - 0x18]
    r15 = v5425;

    // 0x180ba9bf8: xor r11, rax
    r11 = t241;

    // 0x180ba9bfb: imul r11, r9
    r11 = t242;

    // 0x180ba9bff: xor r11, rdx
    r11 = t243;

    // 0x180ba9c0f: sete bl
    rbx = t244;

    // 0x180ba9c1f: mov r9, r14
    r9 = v6516;

    // 0x180ba9c22: xor r9, rax
    r9 = t245;

    // 0x180ba9c25: imul r9, rax
    r9 = t246;

    // 0x180ba9c29: mov rcx, r9
    rcx = v6793;

    // 0x180ba9c2c: shr rcx, 0x3c
    rcx = t247;

    // 0x180ba9c30: mov r11, r9
    r11 = v6793;

    // 0x180ba9c33: shr r11, 0x20
    r11 = t248;

    // 0x180ba9c37: shr r11, cl
    r11 = t249;

    // 0x180ba9c44: mov r15, qword ptr [rbp - 0x78]
    r15 = v5008;

    // 0x180ba9c48: mov r13, qword ptr [rbp - 0x70]
    r13 = v5206;

    // 0x180ba9c50: xor r11, r9
    r11 = t250;

    // 0x180ba9c53: imul r11, rax
    r11 = t251;

    // 0x180ba9c57: xor r11, rdx
    r11 = t252;

    // 0x180ba9c67: sete r11b
    r11 = t253;

    // 0x180ba9c79: mov r9, r14
    r9 = v6516;

    // 0x180ba9c7c: xor r9, rax
    r9 = t254;

    // 0x180ba9c7f: imul r9, rax
    r9 = t255;

    // 0x180ba9c83: mov rcx, r9
    rcx = v6884;

    // 0x180ba9c86: shr rcx, 0x3c
    rcx = t256;

    // 0x180ba9c8a: mov r14, r9
    r14 = v6884;

    // 0x180ba9c8d: shr r14, 0x20
    r14 = t257;

    // 0x180ba9c91: shr r14, cl
    r14 = t258;

    // 0x180ba9c94: xor r14, r9
    r14 = t259;

    // 0x180ba9c97: imul r14, rax
    r14 = t260;

    // 0x180ba9c9b: xor r14, rdx
    r14 = t261;

    // 0x180ba9ca5: mov rax, r14
    rax = v6924;

    // 0x180ba9ca8: sub rax, r12
    rax = t262;

    // 0x180ba9cab: sub rax, rdi
    rax = v6944;

    // 0x180ba9cae: sub rax, r8
    rax = v6952;

    // 0x180ba9cb1: sub rax, rsi
    rax = v6960;

    // 0x180ba9cbe: add rcx, rax
    rcx = t263;

    // 0x180ba9cc1: add r10, qword ptr [rbp - 0xc8]
    r10 = t264;

    // 0x180ba9cc8: add r10, rsi
    r10 = v6986;

    // 0x180ba9ccb: and bl, byte ptr [rbp - 1]
    rbx = t265;

    // 0x180ba9cce: and bl, r11b
    rbx = t266;

    // 0x180ba9cd1: movzx eax, bl
    rax = t267;

    // 0x180ba9cdb: mov rbx, rax
    rbx = v7020;

    // 0x180ba9ce8: add r10, rax
    r10 = t268;

    // 0x180ba9ceb: add r10, rcx
    r10 = v7035;

    // 0x180ba9cf2: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2846;

    // 0x180ba9cff: mov r12, rdx
    r12 = v7062;

    // 0x180ba9d0e: imul ecx, dword ptr [rbp - 0xb8]
    rcx = t269;

    // 0x180ba9d15: add eax, ecx
    rax = t270;

    // 0x180ba9d17: add eax, 0x91dc7b06
    rax = t271;

    // 0x180ba9d1c: mov ecx, eax
    rcx = t271;

    // 0x180ba9d1e: shr ecx, 0x18
    rcx = t272;

    // 0x180ba9d21: mov edx, eax
    rdx = t271;

    // 0x180ba9d23: shr edx, 8
    rdx = t273;

    // 0x180ba9d2b: and edx, esi
    rdx = t274;

    // 0x180ba9d2d: or edx, ecx
    rdx = t275;

    // 0x180ba9d2f: mov ecx, eax
    rcx = t271;

    // 0x180ba9d31: shl ecx, 8
    rcx = t276;

    // 0x180ba9d39: and ecx, esi
    rcx = t277;

    // 0x180ba9d40: and edx, esi
    rdx = t278;

    // 0x180ba9d42: or edx, ecx
    rdx = t279;

    // 0x180ba9d44: shl eax, 0x18
    rax = t280;

    // 0x180ba9d47: or eax, edx
    rax = t281;

    // 0x180ba9d53: imul rsi, rax
    rsi = t282;

    // 0x180ba9d57: mov rax, qword ptr [rbp - 0x20]
    rax = v6015;

    // 0x180ba9d5b: or rax, qword ptr [rbp - 0x28]
    rax = v5933;

    // 0x180ba9d5f: mov rcx, rax
    rcx = v7215;

    // 0x180ba9d62: mov r14, rax
    r14 = v7215;

    // 0x180ba9d65: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2818;

    // 0x180ba9d89: mov r11, rax
    r11 = v7240;

    // 0x180ba9d8c: sub r11, rdi
    r11 = t283;

    // 0x180ba9d8f: add r11, rsi
    r11 = t284;

    // 0x180ba9d92: add rdx, rdi
    rdx = v7226;

    // 0x180ba9d9f: imul rsi, rdi
    rsi = t285;

    // 0x180ba9da3: mov r9, qword ptr [rbp - 0x48]
    r9 = v6363;

    // 0x180ba9dab: sub rax, r11
    rax = v7240;

    // 0x180ba9dae: add r11, rdx
    r11 = v7262;

    // 0x180ba9db1: add rsi, rax
    rsi = v7272;

    // 0x180ba9db4: mov r8, qword ptr [rbp - 0x38]
    r8 = v6385;

    // 0x180ba9dbc: sub rax, rsi
    rax = v7282;

    // 0x180ba9dbf: add r11, rsi
    r11 = v7290;

    // 0x180ba9dc2: mov rcx, rbx
    rcx = v7031;

    // 0x180ba9dc5: mov r13, rbx
    r13 = v7031;

    // 0x180ba9dcc: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6653;

    // 0x180ba9dd0: or rcx, rbx
    rcx = v7343;

    // 0x180ba9ddb: add r11, rax
    r11 = v7320;

    // 0x180ba9deb: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3021;

    // 0x180ba9df2: sub rcx, rax
    rcx = t286;

    // 0x180ba9dff: add rsi, rcx
    rsi = t287;

    // 0x180ba9e02: mov r10, qword ptr [rbp - 0x50]
    r10 = v5597;

    // 0x180ba9e06: imul rsi, r10
    rsi = t288;

    // 0x180ba9e17: add rax, rsi
    rax = t289;

    // 0x180ba9e1a: sub rdi, rax
    rdi = t290;

    // 0x180ba9e27: add rdx, rdi
    rdx = t291;

    // 0x180ba9e2e: mov r15, r14
    r15 = v7224;

    // 0x180ba9e35: add rsi, rdx
    rsi = v7406;

    // 0x180ba9e38: sub rcx, rsi
    rcx = t292;

    // 0x180ba9e45: add rsi, rcx
    rsi = t293;

    // 0x180ba9e48: add rdx, rax
    rdx = v7419;

    // 0x180ba9e4f: add rdx, rsi
    rdx = v7488;

    // 0x180ba9e5f: sub rax, rdx
    rax = t294;

    // 0x180ba9e6c: add rsi, rax
    rsi = t295;

    // 0x180ba9e73: add rsi, rdx
    rsi = v7500;

    // 0x180ba9e83: sub rax, rsi
    rax = t296;

    // 0x180ba9e90: add rdx, rax
    rdx = t297;

    // 0x180ba9e97: add rdx, rsi
    rdx = v7539;

    // 0x180ba9ea4: sub rax, rdx
    rax = t298;

    // 0x180ba9eb1: add r14, rdx
    r14 = t299;

    // 0x180ba9eb8: add r14, rax
    r14 = v7598;

    // 0x180ba9ec8: mov rax, qword ptr [rbp - 0x100]
    rax = v4840;

    // 0x180ba9edc: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3034;

    // 0x180ba9ee3: add rdx, rcx
    rdx = t300;

    // 0x180ba9ee6: add rdx, rax
    rdx = t301;

    // 0x180ba9ee9: mov r8, r10
    r8 = v7404;

    // 0x180ba9eec: imul r8, rdx
    r8 = t302;

    // 0x180ba9efd: lea rdi, [rsi + r8]
    rdi = t303;

    // 0x180ba9f01: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2987;

    // 0x180ba9f05: lea rcx, [rdi + rbx]
    rcx = t304;

    // 0x180ba9f09: sub r10, rcx
    r10 = t305;

    // 0x180ba9f16: add rax, r10
    rax = t306;

    // 0x180ba9f19: mov r13, qword ptr [rbp - 0xd8]
    r13 = v5442;

    // 0x180ba9f20: sub r13, rcx
    r13 = t307;

    // 0x180ba9f27: add r8, rax
    r8 = v7659;

    // 0x180ba9f2a: sub rdx, r8
    rdx = t308;

    // 0x180ba9f31: sub r13, rax
    r13 = v7698;

    // 0x180ba9f34: sub r13, rdx
    r13 = v7730;

    // 0x180ba9f41: add r13, rcx
    r13 = t309;

    // 0x180ba9f44: mov r15, qword ptr [rbp - 0x38]
    r15 = v6385;

    // 0x180ba9f59: sub rcx, rdi
    rcx = t310;

    // 0x180ba9f5c: sub rcx, rax
    rcx = v7771;

    // 0x180ba9f5f: sub rcx, rdx
    rcx = v7779;

    // 0x180ba9f62: sub rcx, r13
    rcx = v7787;

    // 0x180ba9f6f: add r9, rcx
    r9 = t311;

    // 0x180ba9f7c: mov r10, rbx
    r10 = v7674;

    // 0x180ba9f83: sub rcx, rdi
    rcx = t312;

    // 0x180ba9f86: sub rcx, rax
    rcx = v7821;

    // 0x180ba9f89: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6653;

    // 0x180ba9f91: sub rcx, rdx
    rcx = v7829;

    // 0x180ba9f94: sub rcx, r13
    rcx = v7843;

    // 0x180ba9f97: sub rcx, r9
    rcx = v7851;

    // 0x180ba9fa4: add rax, rcx
    rax = t313;

    // 0x180ba9faa: add rsi, r8
    rsi = t314;

    // 0x180ba9fad: add rsi, rdx
    rsi = v7885;

    // 0x180ba9fb0: add rsi, r13
    rsi = v7893;

    // 0x180ba9fb3: add rsi, r9
    rsi = v7901;

    // 0x180ba9fc0: add rcx, rsi
    rcx = t315;

    // 0x180ba9fc3: mov r8, qword ptr [rbp - 0x68]
    r8 = v7031;

    // 0x180ba9fcb: add rcx, rax
    rcx = v7919;

    // 0x180ba9fce: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5888;

    // 0x180ba9fd5: or rsi, qword ptr [rbp - 0xe8]
    rsi = t316;

    // 0x180ba9fe6: or rsi, qword ptr [rbp - 0xf0]
    rsi = t317;

    // 0x180ba9fed: mov r13, qword ptr [rbp - 0x118]
    r13 = v2844;

    // 0x180ba9ff4: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7043;

    // 0x180baa00b: setne cl
    rcx = t318;

    // 0x180baa00e: or cl, dl
    rcx = t319;

    // 0x180baa010: and cl, al
    rcx = t320;

    // 0x180baa012: mov r14, qword ptr [rbp - 0x48]
    r14 = v6363;

    // 0x180baa016: mov rax, r14
    rax = v8034;

    // 0x180baa019: or rax, r15
    rax = v7756;

    // 0x180baa01c: movzx esi, cl
    rsi = t321;

    // 0x180baa01f: mov r11, qword ptr [rbp - 0x40]
    r11 = v7345;

    // 0x180baa023: mov rcx, r11
    rcx = v8049;

    // 0x180baa026: or rcx, rsi
    rcx = v8047;

    // 0x180baa029: or rcx, rax
    rcx = v8053;

    // 0x180baa036: imul rdx, rcx
    rdx = t322;

    // 0x180baa044: add rcx, rdx
    rcx = t323;

    // 0x180baa047: imul rcx, qword ptr [rbp - 0x120]
    rcx = t324;

    // 0x180baa063: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3073;

    // 0x180baa06a: sub rdi, rcx
    rdi = t325;

    // 0x180baa077: add rdx, rdi
    rdx = t326;

    // 0x180baa07a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5933;

    // 0x180baa07e: or rdi, rbx
    rdi = v7837;

    // 0x180baa081: mov r10, qword ptr [rbp - 0x50]
    r10 = v5597;

    // 0x180baa085: or rdi, r10
    rdi = v8136;

    // 0x180baa088: or rdi, qword ptr [rbp - 0x20]
    rdi = v8138;

    // 0x180baa08c: or rdi, r8
    rdi = v8145;

    // 0x180baa08f: mov r15, r8
    r15 = v7927;

    // 0x180baa092: or rdi, rax
    rdi = v8152;

    // 0x180baa095: imul rdi, rdx
    rdi = t327;

    // 0x180baa0a6: add rdx, rdi
    rdx = t328;

    // 0x180baa0c7: mov r8, qword ptr [rbp - 0x130]
    r8 = v3086;

    // 0x180baa0ce: imul rdi, r8
    rdi = t329;

    // 0x180baa0d2: sub r8, rcx
    r8 = t330;

    // 0x180baa0df: lea r9, [r8 + rdx]
    r9 = t331;

    // 0x180baa0e3: imul r9, r10
    r9 = t332;

    // 0x180baa0e7: sub rdx, r9
    rdx = t333;

    // 0x180baa0ea: add rdi, rdx
    rdi = t334;

    // 0x180baa0ed: sub rdi, rcx
    rdi = t335;

    // 0x180baa0f5: add r8, rdx
    r8 = t336;

    // 0x180baa0f8: sub r8, rdi
    r8 = v8262;

    // 0x180baa0ff: add rdx, qword ptr [rbp - 0x98]
    rdx = t337;

    // 0x180baa106: sub rdx, rcx
    rdx = t338;

    // 0x180baa109: add r9, rcx
    r9 = t339;

    // 0x180baa10c: sub rdx, rdi
    rdx = v8290;

    // 0x180baa10f: add r9, rdi
    r9 = v8298;

    // 0x180baa112: sub rdx, r8
    rdx = v8306;

    // 0x180baa115: add r9, r8
    r9 = v8314;

    // 0x180baa122: add rax, r9
    rax = t340;

    // 0x180baa129: add rax, rdx
    rax = v8340;

    // 0x180baa133: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3099;

    // 0x180baa13a: mov rax, qword ptr [rbp - 0xb0]
    rax = v3586;

    // 0x180baa141: sub rcx, rax
    rcx = v8371;

    // 0x180baa144: or rsi, r14
    rsi = v8047;

    // 0x180baa14b: add rcx, rax
    rcx = v8373;

    // 0x180baa158: sub rax, rcx
    rax = v8402;

    // 0x180baa160: add rax, rcx
    rax = v8394;

    // 0x180baa163: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5096;

    // 0x180baa16a: sub rdx, rax
    rdx = v8424;

    // 0x180baa185: sub rax, rcx
    rax = v8450;

    // 0x180baa192: add rcx, rax
    rcx = v8466;

    // 0x180baa199: add rcx, rdx
    rcx = v8448;

    // 0x180baa1a3: mov al, byte ptr [rbp - 1]
    rax = t341;

    // 0x180baa1a6: and al, byte ptr [rbp - 0x78]
    rax = t342;

    // 0x180baa1a9: and al, byte ptr [rbp - 0x80]
    rax = t343;

    // 0x180baa1ac: movzx ecx, al
    rcx = t344;

    // 0x180baa1af: or ecx, r12d
    rcx = t345;

    // 0x180baa1b5: mov r10, qword ptr [rbp - 0x138]
    r10 = v3112;

    // 0x180baa1bc: mov rax, r10
    rax = v8534;

    // 0x180baa1de: mov r9, qword ptr [rbp - 0x140]
    r9 = v3125;

    // 0x180baa1ed: add r8, rdx
    r8 = v8551;

    // 0x180baa1f0: add r8, rdi
    r8 = v8544;

    // 0x180baa1f3: add rax, r10
    rax = v8534;

    // 0x180baa215: mov r14, qword ptr [rbp - 0x148]
    r14 = v3138;

    // 0x180baa22e: mov rax, rsi
    rax = v8629;

    // 0x180baa23f: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4352;

    // 0x180baa246: mov r10, rbx
    r10 = v8643;

    // 0x180baa249: xor r10, rdi
    r10 = t346;

    // 0x180baa24c: imul r10, rdi
    r10 = t347;

    // 0x180baa250: mov rcx, r10
    rcx = v8654;

    // 0x180baa253: shr rcx, 0x3c
    rcx = t348;

    // 0x180baa257: mov r11, r10
    r11 = v8654;

    // 0x180baa25a: shr r11, 0x20
    r11 = t349;

    // 0x180baa25e: shr r11, cl
    r11 = t350;

    // 0x180baa261: add rax, r9
    rax = v8625;

    // 0x180baa268: xor r10d, r11d
    r10 = t351;

    // 0x180baa26b: imul edi, r10d
    rdi = t352;

    // 0x180baa279: mov r10, rbx
    r10 = v8643;

    // 0x180baa27c: xor r10, r8
    r10 = t353;

    // 0x180baa27f: imul r10, r8
    r10 = t354;

    // 0x180baa283: mov rcx, r10
    rcx = v8719;

    // 0x180baa286: shr rcx, 0x3c
    rcx = t355;

    // 0x180baa28a: mov r9, r10
    r9 = v8719;

    // 0x180baa28d: shr r9, 0x20
    r9 = t356;

    // 0x180baa291: shr r9, cl
    r9 = t357;

    // 0x180baa294: xor r10d, r9d
    r10 = t358;

    // 0x180baa297: imul r8d, r10d
    r8 = t359;

    // 0x180baa29b: xor r8d, edi
    r8 = t360;

    // 0x180baa29e: mov ecx, r8d
    rcx = t360;

    // 0x180baa2a1: xor r8d, 0xd9b39fa4
    r8 = t361;

    // 0x180baa2a8: add r8d, 0x5896e0e
    r8 = t362;

    // 0x180baa2af: imul r8d, dword ptr [rbp - 0xb8]
    r8 = t363;

    // 0x180baa2b7: xor ecx, 0x4070dfac
    rcx = t364;

    // 0x180baa2bd: add ecx, r8d
    rcx = t365;

    // 0x180baa2c0: add ecx, 0x9d1b5fea
    rcx = t366;

    // 0x180baa2c6: mov edi, ecx
    rdi = t366;

    // 0x180baa2c8: shr edi, 8
    rdi = t367;

    // 0x180baa2d0: and edi, ebx
    rdi = t368;

    // 0x180baa2d2: mov r8d, ecx
    r8 = t366;

    // 0x180baa2d5: shr r8d, 0x18
    r8 = t369;

    // 0x180baa2d9: or edi, r8d
    rdi = t370;

    // 0x180baa2dc: mov r8d, ecx
    r8 = t366;

    // 0x180baa2df: shl r8d, 8
    r8 = t371;

    // 0x180baa2e8: and r8d, ebx
    r8 = t372;

    // 0x180baa2f0: and edi, ebx
    rdi = t373;

    // 0x180baa2f2: or edi, r8d
    rdi = t374;

    // 0x180baa2f5: shl ecx, 0x18
    rcx = t375;

    // 0x180baa2f8: or ecx, edi
    rcx = t376;

    // 0x180baa304: imul rdi, rcx
    rdi = t377;

    // 0x180baa310: add rdi, rcx
    rdi = v8913;

    // 0x180baa313: mov rcx, r14
    rcx = v8623;

    // 0x180baa31a: add rdi, rsi
    rdi = v8923;

    // 0x180baa31d: add rcx, rsi
    rcx = v8691;

    // 0x180baa320: mov r9, qword ptr [rbp - 0x38]
    r9 = v6385;

    // 0x180baa328: add rax, rdi
    rax = v8955;

    // 0x180baa32b: sub rcx, rdi
    rcx = v8945;

    // 0x180baa333: add rcx, rax
    rcx = v8959;

    // 0x180baa347: mov rsi, qword ptr [rbp - 0x110]
    rsi = v5480;

    // 0x180baa34e: sub rax, rsi
    rax = t378;

    // 0x180baa351: mov r8, qword ptr [rbp - 0x48]
    r8 = v6363;

    // 0x180baa359: lea rcx, [rsi + rax]
    rcx = v9000;

    // 0x180baa35d: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v6454;

    // 0x180baa364: sub rdi, rcx
    rdi = t379;

    // 0x180baa371: add rdx, rdi
    rdx = t380;

    // 0x180baa374: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6924;

    // 0x180baa37b: sub rdi, rcx
    rdi = t381;

    // 0x180baa382: sub rdi, rdx
    rdi = v9040;

    // 0x180baa38f: add rcx, rdi
    rcx = t382;

    // 0x180baa392: add rsi, qword ptr [rbp - 0xc8]
    rsi = t383;

    // 0x180baa399: add rsi, rax
    rsi = v9070;

    // 0x180baa39c: add rsi, rdx
    rsi = v9078;

    // 0x180baa3a9: add rax, rsi
    rax = t384;

    // 0x180baa3b0: add rax, rcx
    rax = v9096;

    // 0x180baa3c4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5597;

    // 0x180baa3c8: imul rax, rcx
    rax = t385;

    // 0x180baa3d6: imul rdx, rcx
    rdx = t386;

    // 0x180baa3e4: add rcx, rdx
    rcx = t387;

    // 0x180baa3ec: sub rdx, rcx
    rdx = v9137;

    // 0x180baa3f9: add rsi, rdx
    rsi = t388;

    // 0x180baa401: sub rdx, rsi
    rdx = v9155;

    // 0x180baa40e: add rdi, rdx
    rdi = t389;

    // 0x180baa411: add rdi, 0x1d148
    rdi = t390;

    // 0x180baa41c: sub rdx, rdi
    rdx = v9177;

    // 0x180baa429: add r8, rdx
    r8 = t391;

    // 0x180baa430: sub rdx, r8
    rdx = v9207;

    // 0x180baa43d: add r9, rdx
    r9 = t392;

    // 0x180baa445: sub rdx, r9
    rdx = v9229;

    // 0x180baa452: add r10, rdx
    r10 = t393;

    // 0x180baa459: add rax, qword ptr [rbp - 0x60]
    rax = t394;

    // 0x180baa45d: add rax, rcx
    rax = v9273;

    // 0x180baa460: add rax, rsi
    rax = v9281;

    // 0x180baa463: add rax, rdi
    rax = v9289;

    // 0x180baa466: add rax, r8
    rax = v9297;

    // 0x180baa469: add rax, r9
    rax = v9305;

    // 0x180baa46c: add rax, r10
    rax = v9313;

    // 0x180baa479: add rcx, rax
    rcx = t395;

    // 0x180baa47c: add rcx, qword ptr [rbp - 0x18]
    rcx = t396;

    // 0x180baa480: mov r12, r13
    r12 = v7970;

    // 0x180baa48a: pop rbp
    rbp = v2057;

    // 0x1803a48ed: mov rsp, r12
    rsp = v9347;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7367;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7610;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7933;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8083;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8182;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8352;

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
    rax = v8480;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8979;

    // 0x1801987f6: mov rdi, rcx
    rdi = v9389;

    // 0x180198803: mov r8, rcx
    r8 = v9389;

    // 0x180198806: imul r8, rax
    r8 = t397;

    // 0x18019880a: mov r14, r8
    r14 = v9527;

    // 0x18019880d: shr r14, 0x20
    r14 = t398;

    // 0x180198811: mov rcx, r8
    rcx = v9527;

    // 0x180198814: shr rcx, 0x3c
    rcx = t399;

    // 0x180198818: shr r14, cl
    r14 = t400;

    // 0x18019881b: mov rsi, rdx
    rsi = v9391;

    // 0x18019881e: xor r14, r8
    r14 = t401;

    // 0x180198821: imul r14, rax
    r14 = t402;

    // 0x180198825: xor r14, rdi
    r14 = t403;

    // 0x180198832: imul rax, r14
    rax = t404;

    // 0x18019883d: neg rax
    rax = t405;

    // 0x18019884e: imul rax, r14
    rax = t406;

    // 0x180198859: neg rax
    rax = t407;

    // 0x18019885c: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019886a: imul rax, r14
    rax = t408;

    // 0x180198875: neg rax
    rax = t409;

    // 0x180198886: imul rax, r14
    rax = t410;

    // 0x180198894: xor r8, rdi
    r8 = t411;

    // 0x180198897: xor r8, rax
    r8 = t412;

    // 0x1801988a4: imul rax, r14
    rax = t413;

    // 0x1801988af: sub r9, rax
    r9 = t414;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef90;

    // 0x18000fb79: mov r11, rdx
    r11 = v9628;

    // 0x18000fb7c: mov r9, rcx
    r9 = v9592;

    // 0x18000fb89: mov rdx, r8
    rdx = v9645;

    // 0x18000fb8c: imul rdx, rax
    rdx = t415;

    // 0x18000fb90: mov r10, rdx
    r10 = v9724;

    // 0x18000fb93: shr r10, 0x20
    r10 = t416;

    // 0x18000fb97: mov rcx, rdx
    rcx = v9724;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t417;

    // 0x18000fb9e: shr r10, cl
    r10 = t418;

    // 0x18000fba1: xor r10, rdx
    r10 = t419;

    // 0x18000fba4: imul r10, rax
    r10 = t420;

    // 0x18000fba8: xor r10, r8
    r10 = t421;

    // 0x18000fbb5: imul rax, r10
    rax = t422;

    // 0x18000fbc3: xor rcx, rax
    rcx = t423;

    // 0x18000fbd0: imul rax, r10
    rax = t424;

    // 0x18000fbde: xor r8, rax
    r8 = t425;

    // 0x18000fbeb: imul rax, r10
    rax = t426;

    // 0x18000fbf9: xor rsi, rax
    rsi = t427;

    // 0x18000fbfc: mov r10, rcx
    r10 = v9779;

    // 0x18000fc04: mov rax, r10
    rax = v9816;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t428;
    *(uint8_t*)0x7fff001fee4e = t429;
    *(uint8_t*)0x7fff001fee4d = t430;
    *(uint8_t*)0x7fff001fee4c = t431;
    *(uint8_t*)0x7fff001fee4b = t432;
    *(uint8_t*)0x7fff001fee4a = t433;
    *(uint8_t*)0x7fff001fee49 = t434;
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
    *(uint8_t*)0x7fff001fee7f = t435;
    *(uint8_t*)0x7fff001fee7e = t436;
    *(uint8_t*)0x7fff001fee7d = t437;
    *(uint8_t*)0x7fff001fee7c = t438;
    *(uint8_t*)0x7fff001fee7b = t439;
    *(uint8_t*)0x7fff001fee7a = t440;
    *(uint8_t*)0x7fff001fee79 = t441;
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
    *(uint8_t*)0x7fff001fee27 = t442;
    *(uint8_t*)0x7fff001fee26 = t443;
    *(uint8_t*)0x7fff001fee25 = t444;
    *(uint8_t*)0x7fff001fee24 = t445;
    *(uint8_t*)0x7fff001fee23 = t446;
    *(uint8_t*)0x7fff001fee22 = t447;
    *(uint8_t*)0x7fff001fee21 = t448;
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
    *(uint8_t*)0x7fff001feebf = t449;
    *(uint8_t*)0x7fff001feebe = t450;
    *(uint8_t*)0x7fff001feebd = t451;
    *(uint8_t*)0x7fff001feebc = t452;
    *(uint8_t*)0x7fff001feebb = t453;
    *(uint8_t*)0x7fff001feeba = t454;
    *(uint8_t*)0x7fff001feeb9 = t455;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t456;
    *(uint8_t*)0x7fff001feec6 = t457;
    *(uint8_t*)0x7fff001feec5 = t458;
    *(uint8_t*)0x7fff001feec4 = t459;
    *(uint8_t*)0x7fff001feec3 = t460;
    *(uint8_t*)0x7fff001feec2 = t461;
    *(uint8_t*)0x7fff001feec1 = t462;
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
    *(uint8_t*)0x7fff001feee7 = t463;
    *(uint8_t*)0x7fff001feee6 = t464;
    *(uint8_t*)0x7fff001feee5 = t465;
    *(uint8_t*)0x7fff001feee4 = t466;
    *(uint8_t*)0x7fff001feee3 = t467;
    *(uint8_t*)0x7fff001feee2 = t468;
    *(uint8_t*)0x7fff001feee1 = t469;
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
    *(uint8_t*)0x7fff001feeff = t470;
    *(uint8_t*)0x7fff001feefe = t471;
    *(uint8_t*)0x7fff001feefd = t472;
    *(uint8_t*)0x7fff001feefc = t473;
    *(uint8_t*)0x7fff001feefb = t474;
    *(uint8_t*)0x7fff001feefa = t475;
    *(uint8_t*)0x7fff001feef9 = t476;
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
    *(uint8_t*)0x7fff001fef0f = t477;
    *(uint8_t*)0x7fff001fef0e = t478;
    *(uint8_t*)0x7fff001fef0d = t479;
    *(uint8_t*)0x7fff001fef0c = t480;
    *(uint8_t*)0x7fff001fef0b = t481;
    *(uint8_t*)0x7fff001fef0a = t482;
    *(uint8_t*)0x7fff001fef09 = t483;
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
    *(uint8_t*)0x7fff001fef37 = t484;
    *(uint8_t*)0x7fff001fef36 = t485;
    *(uint8_t*)0x7fff001fef35 = t486;
    *(uint8_t*)0x7fff001fef34 = t487;
    *(uint8_t*)0x7fff001fef33 = t488;
    *(uint8_t*)0x7fff001fef32 = t489;
    *(uint8_t*)0x7fff001fef31 = t490;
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
    *(uint8_t*)0x7fff001fef67 = t491;
    *(uint8_t*)0x7fff001fef66 = t492;
    *(uint8_t*)0x7fff001fef65 = t493;
    *(uint8_t*)0x7fff001fef64 = t494;
    *(uint8_t*)0x7fff001fef63 = t495;
    *(uint8_t*)0x7fff001fef62 = t496;
    *(uint8_t*)0x7fff001fef61 = t497;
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
    *(uint8_t*)0x7fff001fef7f = t498;
    *(uint8_t*)0x7fff001fef7e = t499;
    *(uint8_t*)0x7fff001fef7d = t500;
    *(uint8_t*)0x7fff001fef7c = t501;
    *(uint8_t*)0x7fff001fef7b = t502;
    *(uint8_t*)0x7fff001fef7a = t503;
    *(uint8_t*)0x7fff001fef79 = t504;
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
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t505;
    *(uint8_t*)0x7fff001fefbe = t506;
    *(uint8_t*)0x7fff001fefbd = t507;
    *(uint8_t*)0x7fff001fefbc = t508;
    *(uint8_t*)0x7fff001fefbb = t509;
    *(uint8_t*)0x7fff001fefba = t510;
    *(uint8_t*)0x7fff001fefb9 = t511;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180391e70: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801bc122: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801bc133: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ba8f38: push rbp
    *(uint8_t*)0x7fff001fee37 = t505;
    *(uint8_t*)0x7fff001fee36 = t506;
    *(uint8_t*)0x7fff001fee35 = t507;
    *(uint8_t*)0x7fff001fee34 = t508;
    *(uint8_t*)0x7fff001fee33 = t509;
    *(uint8_t*)0x7fff001fee32 = t510;
    *(uint8_t*)0x7fff001fee31 = t511;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ba8f47: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x9f;
    *(uint8_t*)0x7fff001fed6e = 0x5e;
    *(uint8_t*)0x7fff001fed6d = 0x5e;
    *(uint8_t*)0x7fff001fed6c = 0x69;
    *(uint8_t*)0x7fff001fed6b = 0x45;
    *(uint8_t*)0x7fff001fed6a = 0xd9;
    *(uint8_t*)0x7fff001fed69 = 0x57;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x180ba8f53: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t512;
    *(uint8_t*)0x7fff001fedae = t513;
    *(uint8_t*)0x7fff001fedad = t514;
    *(uint8_t*)0x7fff001fedac = t515;
    *(uint8_t*)0x7fff001fedab = t516;
    *(uint8_t*)0x7fff001fedaa = t517;
    *(uint8_t*)0x7fff001feda9 = t518;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x180ba8f5f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t519;
    *(uint8_t*)0x7fff001fedf6 = t520;
    *(uint8_t*)0x7fff001fedf5 = t521;
    *(uint8_t*)0x7fff001fedf4 = t522;
    *(uint8_t*)0x7fff001fedf3 = t523;
    *(uint8_t*)0x7fff001fedf2 = t524;
    *(uint8_t*)0x7fff001fedf1 = t525;
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x180ba8f6b: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2831;

    // 0x180ba8f7a: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x2d;
    *(uint8_t*)0x7fff001fedde = 0xd5;
    *(uint8_t*)0x7fff001feddd = 0x17;
    *(uint8_t*)0x7fff001feddc = 0x32;
    *(uint8_t*)0x7fff001feddb = 0x63;
    *(uint8_t*)0x7fff001fedda = 0x89;
    *(uint8_t*)0x7fff001fedd9 = 0xf7;
    *(uint64_t*)0x7fff001fedd8 = v2846;

    // 0x180ba8f97: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x4a9e231608485d76;

    // 0x180ba8fa1: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2885;

    // 0x180ba8fb1: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x8081ef245dfff540;

    // 0x180ba8fb8: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2917;

    // 0x180ba8fc6: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x8081ef245dfff53f;

    // 0x180ba8fef: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2844;

    // 0x180ba8ffa: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x7f;
    *(uint8_t*)0x7fff001fedd2 = 0xff;
    *(uint8_t*)0x7fff001fedd1 = 0xb6;
    *(uint64_t*)0x7fff001fedd0 = v2987;

    // 0x180ba900f: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t526;
    *(uint8_t*)0x7fff001fed8e = t527;
    *(uint8_t*)0x7fff001fed8d = t528;
    *(uint8_t*)0x7fff001fed8c = t529;
    *(uint8_t*)0x7fff001fed8b = t530;
    *(uint8_t*)0x7fff001fed8a = t531;
    *(uint8_t*)0x7fff001fed89 = t532;
    *(uint64_t*)0x7fff001fed88 = v3021;

    // 0x180ba901d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t533;
    *(uint8_t*)0x7fff001feda6 = t534;
    *(uint8_t*)0x7fff001feda5 = t535;
    *(uint8_t*)0x7fff001feda4 = t536;
    *(uint8_t*)0x7fff001feda3 = t537;
    *(uint8_t*)0x7fff001feda2 = t538;
    *(uint8_t*)0x7fff001feda1 = t539;
    *(uint64_t*)0x7fff001feda0 = v3034;

    // 0x180ba902b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t540;
    *(uint8_t*)0x7fff001fed9e = t541;
    *(uint8_t*)0x7fff001fed9d = t542;
    *(uint8_t*)0x7fff001fed9c = t543;
    *(uint8_t*)0x7fff001fed9b = t544;
    *(uint8_t*)0x7fff001fed9a = t545;
    *(uint8_t*)0x7fff001fed99 = t546;
    *(uint64_t*)0x7fff001fed98 = v3047;

    // 0x180ba9039: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t547;
    *(uint8_t*)0x7fff001fed16 = t548;
    *(uint8_t*)0x7fff001fed15 = t549;
    *(uint8_t*)0x7fff001fed14 = t550;
    *(uint8_t*)0x7fff001fed13 = t551;
    *(uint8_t*)0x7fff001fed12 = t552;
    *(uint8_t*)0x7fff001fed11 = t553;
    *(uint64_t*)0x7fff001fed10 = v3060;

    // 0x180ba9047: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t554;
    *(uint8_t*)0x7fff001fed0e = t555;
    *(uint8_t*)0x7fff001fed0d = t556;
    *(uint8_t*)0x7fff001fed0c = t557;
    *(uint8_t*)0x7fff001fed0b = t558;
    *(uint8_t*)0x7fff001fed0a = t559;
    *(uint8_t*)0x7fff001fed09 = t560;
    *(uint64_t*)0x7fff001fed08 = v3073;

    // 0x180ba9055: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t561;
    *(uint8_t*)0x7fff001fed06 = t562;
    *(uint8_t*)0x7fff001fed05 = t563;
    *(uint8_t*)0x7fff001fed04 = t564;
    *(uint8_t*)0x7fff001fed03 = t565;
    *(uint8_t*)0x7fff001fed02 = t566;
    *(uint8_t*)0x7fff001fed01 = t567;
    *(uint64_t*)0x7fff001fed00 = v3086;

    // 0x180ba9063: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3099;

    // 0x180ba9071: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3112;

    // 0x180ba907f: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3125;

    // 0x180ba908d: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3138;

    // 0x180ba90b9: mov r15d, r9d
    *(bytes<0>*)<sym> = t568;

    // 0x180ba90bc: and r15d, 0x3ffffffc
    *(bytes<0>*)<sym> = t569;

    // 0x180ba90c3: lea ecx, [rax + r9]
    *(bytes<0>*)<sym> = t568;

    // 0x180ba90c7: and ecx, ebx
    *(bytes<0>*)<sym> = t570;

    // 0x180ba90cf: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3153;

    // 0x180ba90e3: mov r11d, r14d
    *(bytes<0>*)<sym> = t571;

    // 0x180ba90e6: and r11d, ebx
    *(bytes<0>*)<sym> = t572;

    // 0x180ba90eb: cmp esi, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x180ba90f0: lea esi, [rax + r14]
    *(bytes<0>*)<sym> = t574;

    // 0x180ba9101: and r13d, ebx
    *(bytes<0>*)<sym> = t575;

    // 0x180ba9115: cmp edx, r13d
    *(bytes<0>*)<sym> = t576;

    // 0x180ba911b: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t575;

    // 0x180ba912d: movzx eax, al
    *(bytes<0>*)<sym> = t577;
    *(bytes<0>*)<sym> = t578;

    // 0x180ba9163: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd3f67fe31d9d9bcd;

    // 0x180ba9166: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180ba9176: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd3f67fe31d9d9bce;

    // 0x180ba917c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3442;

    // 0x180ba91af: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3498;

    // 0x180ba91f1: add r9d, eax
    *(bytes<0>*)<sym> = t568;

    // 0x180ba91f4: and r9d, ebx
    *(bytes<0>*)<sym> = t579;

    // 0x180ba91fd: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3586;

    // 0x180ba920a: cmp r15d, r9d
    *(bytes<0>*)<sym> = t580;

    // 0x180ba9210: add ecx, eax
    *(bytes<0>*)<sym> = t581;

    // 0x180ba9212: add r14d, ecx
    *(bytes<0>*)<sym> = t582;

    // 0x180ba9215: and ebx, r14d
    *(bytes<0>*)<sym> = t583;

    // 0x180ba9226: cmp r11d, ebx
    *(bytes<0>*)<sym> = t584;

    // 0x180ba922c: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t585;

    // 0x180ba923e: movzx eax, al
    *(bytes<0>*)<sym> = t586;
    *(bytes<0>*)<sym> = t587;

    // 0x180ba9252: imul esi, dword ptr [rbp - 0x40], 0xd130f4c7
    *(bytes<0>*)<sym> = t588;

    // 0x180ba9277: and ecx, r10d
    *(bytes<0>*)<sym> = t589;

    // 0x180ba927a: and r13d, r10d
    *(bytes<0>*)<sym> = t589;

    // 0x180ba928a: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t590;
    *(uint8_t*)0x7fff001fed7e = t591;
    *(uint8_t*)0x7fff001fed7d = t592;
    *(uint8_t*)0x7fff001fed7c = t593;
    *(uint8_t*)0x7fff001fed7b = t594;
    *(uint8_t*)0x7fff001fed7a = t595;
    *(uint8_t*)0x7fff001fed79 = t596;
    *(uint64_t*)0x7fff001fed78 = v3780;

    // 0x180ba9291: shr eax, 0xc
    *(bytes<0>*)<sym> = t597;

    // 0x180ba92a0: cmp r14w, cx
    *(bytes<0>*)<sym> = t598;

    // 0x180ba92ab: cmp r13w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ba92b3: add ebx, r8d
    *(bytes<0>*)<sym> = t599;

    // 0x180ba92b8: and ecx, r10d
    *(bytes<0>*)<sym> = t600;

    // 0x180ba92c1: and r10d, ebx
    *(bytes<0>*)<sym> = t601;

    // 0x180ba92c4: shl ebx, 0xc
    *(bytes<0>*)<sym> = t602;

    // 0x180ba92c7: or ebx, r13d
    *(bytes<0>*)<sym> = t603;

    // 0x180ba92d1: shr r13d, 0x18
    *(bytes<0>*)<sym> = t604;

    // 0x180ba92d8: cmp dx, cx
    *(bytes<0>*)<sym> = t605;

    // 0x180ba92de: add eax, r8d
    *(bytes<0>*)<sym> = t599;

    // 0x180ba92e1: test eax, 0xfff
    *(bytes<0>*)<sym> = t606;

    // 0x180ba92ef: cmp r10w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ba92fc: test r15d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ba9318: movzx eax, r13b
    *(bytes<0>*)<sym> = t607;
    *(bytes<0>*)<sym> = t608;

    // 0x180ba931c: shl eax, 0x18
    *(bytes<0>*)<sym> = t609;

    // 0x180ba931f: and ebx, 0xffffff
    *(bytes<0>*)<sym> = t610;

    // 0x180ba9325: or ebx, eax
    *(bytes<0>*)<sym> = t611;

    // 0x180ba9327: mov dword ptr [r11 + r9], ebx
    *(uint8_t*)0x7fff001fed63 = t612;
    *(uint8_t*)0x7fff001fed62 = t613;
    *(uint8_t*)0x7fff001fed61 = t614;
    *(uint32_t*)0x7fff001fed60 = v4156;

    // 0x180ba9379: mov qword ptr [rcx + r12], rdx
    *(uint64_t*)0x7fff001fed60 = v4213;

    // 0x180ba93b8: mov qword ptr [rcx + r12], rdx
    *(uint64_t*)0x7fff001fed60 = v4278;

    // 0x180ba9467: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t615;
    *(uint8_t*)0x7fff001fed96 = t616;
    *(uint8_t*)0x7fff001fed95 = t617;
    *(uint8_t*)0x7fff001fed94 = t618;
    *(uint8_t*)0x7fff001fed93 = t619;
    *(uint8_t*)0x7fff001fed92 = t620;
    *(uint8_t*)0x7fff001fed91 = t621;
    *(uint64_t*)0x7fff001fed90 = v4352;

    // 0x180ba94f2: cmp r10, rcx
    *(bytes<0>*)<sym> = t622;

    // 0x180ba94fd: and edx, esi
    *(bytes<0>*)<sym> = t623;

    // 0x180ba9503: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t624;
    *(uint8_t*)0x7fff001fedfe = t625;
    *(uint8_t*)0x7fff001fedfd = t626;
    *(uint8_t*)0x7fff001fedfc = t627;
    *(uint8_t*)0x7fff001fedfb = t628;
    *(uint8_t*)0x7fff001fedfa = t629;
    *(uint8_t*)0x7fff001fedf9 = t630;
    *(uint64_t*)0x7fff001fedf8 = v4645;

    // 0x180ba9525: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xed;
    *(uint64_t*)0x7fff001fedb0 = v4698;

    // 0x180ba9539: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4727;

    // 0x180ba95bd: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xff;
    *(uint8_t*)0x7fff001fed36 = 0xff;
    *(uint8_t*)0x7fff001fed35 = 0xff;
    *(uint8_t*)0x7fff001fed34 = 0xfe;
    *(uint8_t*)0x7fff001fed33 = 0x80;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x49;
    *(uint64_t*)0x7fff001fed30 = v4840;

    // 0x180ba9634: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0xa8;
    *(uint8_t*)0x7fff001fedbe = 0x1e;
    *(uint8_t*)0x7fff001fedbd = 0x1b;
    *(uint8_t*)0x7fff001fedbc = 0xec;
    *(uint8_t*)0x7fff001fedbb = 0xa3;
    *(uint8_t*)0x7fff001fedba = 0x3d;
    *(uint8_t*)0x7fff001fedb9 = 0xe3;
    *(uint64_t*)0x7fff001fedb8 = v5008;

    // 0x180ba968c: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x9e;
    *(uint8_t*)0x7fff001fed2e = 0x85;
    *(uint8_t*)0x7fff001fed2d = 0xca;
    *(uint8_t*)0x7fff001fed2c = 0xa9;
    *(uint8_t*)0x7fff001fed2b = 0x5d;
    *(uint8_t*)0x7fff001fed2a = 0x3d;
    *(uint8_t*)0x7fff001fed29 = 0x2d;
    *(uint64_t*)0x7fff001fed28 = v5096;

    // 0x180ba96ec: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v5206;

    // 0x180ba97a6: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v5425;

    // 0x180ba97b8: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t631;
    *(uint8_t*)0x7fff001fed5e = t632;
    *(uint8_t*)0x7fff001fed5d = t633;
    *(uint8_t*)0x7fff001fed5c = t634;
    *(uint8_t*)0x7fff001fed5b = t635;
    *(uint8_t*)0x7fff001fed5a = t636;
    *(uint8_t*)0x7fff001fed59 = t637;
    *(uint64_t*)0x7fff001fed58 = v5442;

    // 0x180ba97c6: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t638;
    *(uint8_t*)0x7fff001fedce = t639;
    *(uint8_t*)0x7fff001fedcd = t640;
    *(uint8_t*)0x7fff001fedcc = t641;
    *(uint8_t*)0x7fff001fedcb = t642;
    *(uint8_t*)0x7fff001fedca = t643;
    *(uint8_t*)0x7fff001fedc9 = t644;
    *(uint64_t*)0x7fff001fedc8 = v5461;

    // 0x180ba97cd: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = t645;
    *(uint8_t*)0x7fff001fed26 = t646;
    *(uint8_t*)0x7fff001fed25 = t647;
    *(uint8_t*)0x7fff001fed24 = t648;
    *(uint8_t*)0x7fff001fed23 = t649;
    *(uint8_t*)0x7fff001fed22 = t650;
    *(uint8_t*)0x7fff001fed21 = t651;
    *(uint64_t*)0x7fff001fed20 = v5480;

    // 0x180ba9823: cmp r11, rax
    *(bytes<0>*)<sym> = t652;

    // 0x180ba982e: and eax, edi
    *(bytes<0>*)<sym> = t653;

    // 0x180ba9833: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t654;
    *(uint8_t*)0x7fff001fede6 = t655;
    *(uint8_t*)0x7fff001fede5 = t656;
    *(uint8_t*)0x7fff001fede4 = t657;
    *(uint8_t*)0x7fff001fede3 = t658;
    *(uint8_t*)0x7fff001fede2 = t659;
    *(uint8_t*)0x7fff001fede1 = t660;
    *(uint64_t*)0x7fff001fede0 = v5597;

    // 0x180ba98c7: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t661;
    *(uint8_t*)0x7fff001fed46 = t662;
    *(uint8_t*)0x7fff001fed45 = t663;
    *(uint8_t*)0x7fff001fed44 = t664;
    *(uint8_t*)0x7fff001fed43 = t665;
    *(uint8_t*)0x7fff001fed42 = t666;
    *(uint8_t*)0x7fff001fed41 = t667;
    *(uint64_t*)0x7fff001fed40 = v5768;

    // 0x180ba98e8: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t668;
    *(uint8_t*)0x7fff001fed4e = t669;
    *(uint8_t*)0x7fff001fed4d = t670;
    *(uint8_t*)0x7fff001fed4c = t671;
    *(uint8_t*)0x7fff001fed4b = t672;
    *(uint8_t*)0x7fff001fed4a = t673;
    *(uint8_t*)0x7fff001fed49 = t674;
    *(uint64_t*)0x7fff001fed48 = v5808;

    // 0x180ba992e: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t675;
    *(uint8_t*)0x7fff001fed56 = t676;
    *(uint8_t*)0x7fff001fed55 = t677;
    *(uint8_t*)0x7fff001fed54 = t678;
    *(uint8_t*)0x7fff001fed53 = t679;
    *(uint8_t*)0x7fff001fed52 = t680;
    *(uint8_t*)0x7fff001fed51 = t681;
    *(uint64_t*)0x7fff001fed50 = v5888;

    // 0x180ba9953: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5933;

    // 0x180ba9994: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6015;

    // 0x180ba9ab4: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6363;

    // 0x180ba9abf: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6385;

    // 0x180ba9af6: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t682;
    *(uint8_t*)0x7fff001fed3e = t683;
    *(uint8_t*)0x7fff001fed3d = t684;
    *(uint8_t*)0x7fff001fed3c = t685;
    *(uint8_t*)0x7fff001fed3b = t686;
    *(uint8_t*)0x7fff001fed3a = t687;
    *(uint8_t*)0x7fff001fed39 = t688;
    *(uint64_t*)0x7fff001fed38 = v6454;

    // 0x180ba9ba7: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6653;

    // 0x180ba9bbc: cmp r11, rcx
    *(bytes<0>*)<sym> = t689;

    // 0x180ba9bbf: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t690;
    *(uint8_t*)0x7fff001fee2f = t690;

    // 0x180ba9bf4: mov qword ptr [r15 + rcx], rbx
    *(uint8_t*)0x7fff001fed67 = t691;
    *(uint8_t*)0x7fff001fed66 = t692;
    *(uint8_t*)0x7fff001fed65 = t693;
    *(uint8_t*)0x7fff001fed64 = t694;
    *(uint8_t*)0x7fff001fed63 = t695;
    *(uint8_t*)0x7fff001fed62 = t696;
    *(uint8_t*)0x7fff001fed61 = t697;
    *(uint64_t*)0x7fff001fed60 = v6733;

    // 0x180ba9c0c: cmp r11, rax
    *(bytes<0>*)<sym> = t698;

    // 0x180ba9c4c: mov qword ptr [rcx + r15], r13
    *(uint8_t*)0x180330f9f = 0x0;
    *(uint8_t*)0x180330f9e = 0x0;
    *(uint8_t*)0x180330f9d = 0x0;
    *(uint8_t*)0x180330f9c = 0x0;
    *(uint8_t*)0x180330f9b = 0x0;
    *(uint8_t*)0x180330f9a = 0x0;
    *(uint8_t*)0x180330f99 = 0x0;
    *(uint64_t*)0x180330f98 = v6826;

    // 0x180ba9c64: cmp r11, rax
    *(bytes<0>*)<sym> = t699;

    // 0x180ba9c9e: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t700;
    *(uint8_t*)0x7fff001fedae = t701;
    *(uint8_t*)0x7fff001fedad = t702;
    *(uint8_t*)0x7fff001fedac = t703;
    *(uint8_t*)0x7fff001fedab = t704;
    *(uint8_t*)0x7fff001fedaa = t705;
    *(uint8_t*)0x7fff001feda9 = t706;
    *(uint64_t*)0x7fff001feda8 = v6924;

    // 0x180ba9cd1: movzx eax, bl
    *(bytes<0>*)<sym> = t707;
    *(bytes<0>*)<sym> = t708;

    // 0x180ba9cee: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t709;
    *(uint8_t*)0x7fff001fee1e = t710;
    *(uint8_t*)0x7fff001fee1d = t711;
    *(uint8_t*)0x7fff001fee1c = t712;
    *(uint8_t*)0x7fff001fee1b = t713;
    *(uint8_t*)0x7fff001fee1a = t714;
    *(uint8_t*)0x7fff001fee19 = t715;
    *(uint64_t*)0x7fff001fee18 = v7043;

    // 0x180ba9d0e: imul ecx, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t716;

    // 0x180ba9d15: add eax, ecx
    *(bytes<0>*)<sym> = t717;

    // 0x180ba9d17: add eax, 0x91dc7b06
    *(bytes<0>*)<sym> = t718;

    // 0x180ba9d1e: shr ecx, 0x18
    *(bytes<0>*)<sym> = t719;

    // 0x180ba9d23: shr edx, 8
    *(bytes<0>*)<sym> = t720;

    // 0x180ba9d2b: and edx, esi
    *(bytes<0>*)<sym> = t721;

    // 0x180ba9d2d: or edx, ecx
    *(bytes<0>*)<sym> = t722;

    // 0x180ba9d31: shl ecx, 8
    *(bytes<0>*)<sym> = t723;

    // 0x180ba9d39: and ecx, esi
    *(bytes<0>*)<sym> = t724;

    // 0x180ba9d40: and edx, esi
    *(bytes<0>*)<sym> = t725;

    // 0x180ba9d42: or edx, ecx
    *(bytes<0>*)<sym> = t726;

    // 0x180ba9d44: shl eax, 0x18
    *(bytes<0>*)<sym> = t727;

    // 0x180ba9d47: or eax, edx
    *(bytes<0>*)<sym> = t728;

    // 0x180ba9dc8: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7031;

    // 0x180ba9dd3: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7345;

    // 0x180ba9e31: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7224;

    // 0x180ba9ff8: mov qword ptr [r13], rsi
    *(uint8_t*)0x7fff001fee47 = t729;
    *(uint8_t*)0x7fff001fee46 = t730;
    *(uint8_t*)0x7fff001fee45 = t731;
    *(uint8_t*)0x7fff001fee44 = t732;
    *(uint8_t*)0x7fff001fee43 = t733;
    *(uint8_t*)0x7fff001fee42 = t734;
    *(uint8_t*)0x7fff001fee41 = t735;
    *(uint64_t*)0x7fff001fee40 = v7972;

    // 0x180ba9ffc: mov qword ptr [r13 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t736;
    *(uint8_t*)0x7fff001fee7e = t737;
    *(uint8_t*)0x7fff001fee7d = t738;
    *(uint8_t*)0x7fff001fee7c = t739;
    *(uint8_t*)0x7fff001fee7b = t740;
    *(uint8_t*)0x7fff001fee7a = t741;
    *(uint8_t*)0x7fff001fee79 = t742;
    *(uint64_t*)0x7fff001fee78 = v7367;

    // 0x180baa000: mov qword ptr [r13 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t743;
    *(uint8_t*)0x7fff001feebe = t744;
    *(uint8_t*)0x7fff001feebd = t745;
    *(uint8_t*)0x7fff001feebc = t746;
    *(uint8_t*)0x7fff001feebb = t747;
    *(uint8_t*)0x7fff001feeba = t748;
    *(uint8_t*)0x7fff001feeb9 = t749;
    *(uint64_t*)0x7fff001feeb8 = v7610;

    // 0x180baa004: mov qword ptr [r13 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t750;
    *(uint8_t*)0x7fff001feec6 = t751;
    *(uint8_t*)0x7fff001feec5 = t752;
    *(uint8_t*)0x7fff001feec4 = t753;
    *(uint8_t*)0x7fff001feec3 = t754;
    *(uint8_t*)0x7fff001feec2 = t755;
    *(uint8_t*)0x7fff001feec1 = t756;
    *(uint64_t*)0x7fff001feec0 = v7933;

    // 0x180baa01c: movzx esi, cl
    *(bytes<0>*)<sym> = t757;
    *(bytes<0>*)<sym> = t758;

    // 0x180baa04f: mov qword ptr [r13 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t759;
    *(uint8_t*)0x7fff001fef0e = t760;
    *(uint8_t*)0x7fff001fef0d = t761;
    *(uint8_t*)0x7fff001fef0c = t762;
    *(uint8_t*)0x7fff001fef0b = t763;
    *(uint8_t*)0x7fff001fef0a = t764;
    *(uint8_t*)0x7fff001fef09 = t765;
    *(uint64_t*)0x7fff001fef08 = v8083;

    // 0x180baa0a9: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t766;
    *(uint8_t*)0x7fff001fef36 = t767;
    *(uint8_t*)0x7fff001fef35 = t768;
    *(uint8_t*)0x7fff001fef34 = t769;
    *(uint8_t*)0x7fff001fef33 = t770;
    *(uint8_t*)0x7fff001fef32 = t771;
    *(uint8_t*)0x7fff001fef31 = t772;
    *(uint64_t*)0x7fff001fef30 = v8182;

    // 0x180baa12c: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t773;
    *(uint8_t*)0x7fff001fef66 = t774;
    *(uint8_t*)0x7fff001fef65 = t775;
    *(uint8_t*)0x7fff001fef64 = t776;
    *(uint8_t*)0x7fff001fef63 = t777;
    *(uint8_t*)0x7fff001fef62 = t778;
    *(uint8_t*)0x7fff001fef61 = t779;
    *(uint64_t*)0x7fff001fef60 = v8352;

    // 0x180baa19c: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8480;

    // 0x180baa1ac: movzx ecx, al
    *(bytes<0>*)<sym> = t780;
    *(bytes<0>*)<sym> = t781;

    // 0x180baa1af: or ecx, r12d
    *(bytes<0>*)<sym> = t782;

    // 0x180baa1f9: mov qword ptr [r13 + 0x188], r8
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v8589;

    // 0x180baa200: mov qword ptr [r13 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8581;

    // 0x180baa268: xor r10d, r11d
    *(bytes<0>*)<sym> = t783;

    // 0x180baa26b: imul edi, r10d
    *(bytes<0>*)<sym> = t784;

    // 0x180baa294: xor r10d, r9d
    *(bytes<0>*)<sym> = t785;

    // 0x180baa297: imul r8d, r10d
    *(bytes<0>*)<sym> = t786;

    // 0x180baa29b: xor r8d, edi
    *(bytes<0>*)<sym> = t787;

    // 0x180baa2a1: xor r8d, 0xd9b39fa4
    *(bytes<0>*)<sym> = t788;

    // 0x180baa2a8: add r8d, 0x5896e0e
    *(bytes<0>*)<sym> = t789;

    // 0x180baa2af: imul r8d, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t790;

    // 0x180baa2b7: xor ecx, 0x4070dfac
    *(bytes<0>*)<sym> = t791;

    // 0x180baa2bd: add ecx, r8d
    *(bytes<0>*)<sym> = t792;

    // 0x180baa2c0: add ecx, 0x9d1b5fea
    *(bytes<0>*)<sym> = t793;

    // 0x180baa2c8: shr edi, 8
    *(bytes<0>*)<sym> = t794;

    // 0x180baa2d0: and edi, ebx
    *(bytes<0>*)<sym> = t795;

    // 0x180baa2d5: shr r8d, 0x18
    *(bytes<0>*)<sym> = t796;

    // 0x180baa2d9: or edi, r8d
    *(bytes<0>*)<sym> = t797;

    // 0x180baa2df: shl r8d, 8
    *(bytes<0>*)<sym> = t798;

    // 0x180baa2e8: and r8d, ebx
    *(bytes<0>*)<sym> = t799;

    // 0x180baa2f0: and edi, ebx
    *(bytes<0>*)<sym> = t800;

    // 0x180baa2f2: or edi, r8d
    *(bytes<0>*)<sym> = t801;

    // 0x180baa2f5: shl ecx, 0x18
    *(bytes<0>*)<sym> = t802;

    // 0x180baa2f8: or ecx, edi
    *(bytes<0>*)<sym> = t803;

    // 0x180baa336: mov qword ptr [r13 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v8979;

    // 0x180baa3b3: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t804;
    *(uint8_t*)0x7fff001fefde = t805;
    *(uint8_t*)0x7fff001fefdd = t806;
    *(uint8_t*)0x7fff001fefdc = t807;
    *(uint8_t*)0x7fff001fefdb = t808;
    *(uint8_t*)0x7fff001fefda = t809;
    *(uint8_t*)0x7fff001fefd9 = t810;
    *(uint64_t*)0x7fff001fefd8 = v9108;

    // 0x1803a48f0: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x48;
    *(uint64_t*)0x7fff001fee38 = 0x1803a48f5;

    // 0x1803a48fd: call 0x1801987eb
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x49;
    *(uint64_t*)0x7fff001feff8 = 0x1803a4902;

    // 0x1801987eb: push r15
    *(uint8_t*)0x7fff001feff7 = t811;
    *(uint8_t*)0x7fff001feff6 = t812;
    *(uint8_t*)0x7fff001feff5 = t813;
    *(uint8_t*)0x7fff001feff4 = t814;
    *(uint8_t*)0x7fff001feff3 = t815;
    *(uint8_t*)0x7fff001feff2 = t816;
    *(uint8_t*)0x7fff001feff1 = t817;
    *(uint64_t*)0x7fff001feff0 = v9397;

    // 0x1801987ed: push r14
    *(uint8_t*)0x7fff001fefef = t818;
    *(uint8_t*)0x7fff001fefee = t819;
    *(uint8_t*)0x7fff001fefed = t820;
    *(uint8_t*)0x7fff001fefec = t821;
    *(uint8_t*)0x7fff001fefeb = t822;
    *(uint8_t*)0x7fff001fefea = t823;
    *(uint8_t*)0x7fff001fefe9 = t824;
    *(uint64_t*)0x7fff001fefe8 = v9401;

    // 0x1801987ef: push rsi
    *(uint8_t*)0x7fff001fefe7 = t825;
    *(uint8_t*)0x7fff001fefe6 = t826;
    *(uint8_t*)0x7fff001fefe5 = t827;
    *(uint8_t*)0x7fff001fefe4 = t828;
    *(uint8_t*)0x7fff001fefe3 = t829;
    *(uint8_t*)0x7fff001fefe2 = t830;
    *(uint8_t*)0x7fff001fefe1 = t831;
    *(uint64_t*)0x7fff001fefe0 = v9417;

    // 0x1801987f0: push rdi
    *(uint8_t*)0x7fff001fefdf = t832;
    *(uint8_t*)0x7fff001fefde = t833;
    *(uint8_t*)0x7fff001fefdd = t834;
    *(uint8_t*)0x7fff001fefdc = t835;
    *(uint8_t*)0x7fff001fefdb = t836;
    *(uint8_t*)0x7fff001fefda = t837;
    *(uint8_t*)0x7fff001fefd9 = t838;
    *(uint64_t*)0x7fff001fefd8 = v9375;

    // 0x1801987f1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t839;
    *(uint8_t*)0x7fff001fefd6 = t840;
    *(uint8_t*)0x7fff001fefd5 = t841;
    *(uint8_t*)0x7fff001fefd4 = t842;
    *(uint8_t*)0x7fff001fefd3 = t843;
    *(uint8_t*)0x7fff001fefd2 = t844;
    *(uint8_t*)0x7fff001fefd1 = t845;
    *(uint64_t*)0x7fff001fefd0 = v9409;

    // 0x1801988b2: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x88;
    *(uint64_t*)0x7fff001fefa8 = 0x1801988b5;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fefa7 = t846;
    *(uint8_t*)0x7fff001fefa6 = t847;
    *(uint8_t*)0x7fff001fefa5 = t848;
    *(uint8_t*)0x7fff001fefa4 = t849;
    *(uint8_t*)0x7fff001fefa3 = t850;
    *(uint8_t*)0x7fff001fefa2 = t851;
    *(uint8_t*)0x7fff001fefa1 = t852;
    *(uint64_t*)0x7fff001fefa0 = v9556;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef9f = t853;
    *(uint8_t*)0x7fff001fef9e = t854;
    *(uint8_t*)0x7fff001fef9d = t855;
    *(uint8_t*)0x7fff001fef9c = t856;
    *(uint8_t*)0x7fff001fef9b = t857;
    *(uint8_t*)0x7fff001fef9a = t858;
    *(uint8_t*)0x7fff001fef99 = t859;
    *(uint64_t*)0x7fff001fef98 = v9521;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v9610;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t860;
```
