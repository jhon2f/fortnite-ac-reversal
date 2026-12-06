# Devirtualized pseudocode — chain driver_14048168a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048168a` |
| seed | `0x15165cfc8d4b50c9` |
| insns_emulated | `4000` |
| expected_insns | `1593` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x64eba853f5f58eb6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1528 |
| raw mem_writes | 6335 |
| stmts after lifting | 3327 |
| constant-only writes before fold | 1644 |
| constant-only writes after fold  | 1644 |
| byte-stores coalesced | 236 |
| stmts killed by DCE | 783 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xcc7e3b0819f7ab29
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0xaf2db4daf090046e
   rsp = 0x7fff001fefa8
   rip = 0x64eba853f5f58eb8
```

## CSE common sub-expressions

```
    t1 = (v2869 - v2865)
    t2 = (v2879 - v2809)
    t3 = (v2889 + v2881)
    t4 = (v2809 + v2865)
    t5 = (v2992 + v2057)
    t6 = (v3192 - v3185)
    t7 = (v3202 + v3194)
    t8 = (v3185 + v2865)
    t9 = (v3262 - v3255)
   t10 = (v3272 + v3264)
   t11 = (v3255 + v2865)
   t12 = (v3343 - v3336)
   t13 = (v3353 + v3345)
   t14 = (v3336 + v2865)
   t15 = (v3413 - v3406)
   t16 = (v3423 + v3415)
   t17 = (v3406 + v2865)
   t18 = (v2871 - v3476)
   t19 = (v3497 + v3489)
   t20 = (v3476 + v2865)
   t21 = (v3160 + v3594)
   t22 = (v4209 * v3013)
   t23 = (v4215 >> 0xf)
   t24 = (v4224 >> 0x16)
   t25 = zext<?>(v4233)
   t26 = zext<?>(v4241)
   t27 = zext<?>(v4244)
   t28 = (v4252 >> 0x18)
   t29 = zext<?>(v4263)
   t30 = zext<?>(v4277)
   t31 = zext<?>(v4285)
   t32 = zext<?>(v4295)
   t33 = zext<?>(v4303)
   t34 = zext<?>(v4311)
   t35 = zext<?>(v4319)
   t36 = zext<?>(v4334)
   t37 = zext<?>(v4342)
   t38 = zext<?>(v4350)
   t39 = zext<?>(v4353)
   t40 = zext<?>(v4361)
   t41 = zext<?>(v4364)
   t42 = zext<?>(v4372)
   t43 = (v4380 >> 0x15)
   t44 = zext<?>(v4389)
   t45 = zext<?>(v4397)
   t46 = zext<?>(v4402)
   t47 = zext<?>(v4410)
   t48 = (v4429 >> 0x8)
   t49 = zext<?>(v4449)
   t50 = zext<?>(v4452)
   t51 = zext<?>(v4460)
   t52 = zext<?>(v4468)
   t53 = zext<?>(v4476)
   t54 = zext<?>(v4484)
   t55 = zext<?>(v4487)
   t56 = zext<?>(v4495)
   t57 = (v4503 >> 0xb)
   t58 = (v4512 >> 0x7)
   t59 = zext<?>(v4521)
   t60 = zext<?>(v4524)
   t61 = zext<?>(v4532)
   t62 = zext<?>(v4540)
   t63 = zext<?>(v4543)
   t64 = zext<?>(v4546)
   t65 = concat(extract<63:8>(v4541), (extract<7:0>(v4505) ^ extract<7:0>(v4514)))
   t66 = zext<?>(v4565)
   t67 = zext<?>(v4568)
   t68 = zext<?>(v4578)
   t69 = zext<?>(v4587)
   t70 = zext<?>(v4595)
   t71 = (v4605 >> 0xd)
   t72 = (v4614 >> 0x14)
   t73 = (v4623 >> 0x4)
   t74 = zext<?>(v4632)
   t75 = zext<?>(v4635)
   t76 = zext<?>(v4643)
   t77 = zext<?>(v4646)
   t78 = zext<?>(v4654)
   t79 = zext<?>(v4662)
   t80 = zext<?>(v4670)
   t81 = zext<?>(v4678)
   t82 = zext<?>(v4686)
   t83 = zext<?>(v4694)
   t84 = zext<?>(v4702)
   t85 = zext<?>(v4710)
   t86 = zext<?>(v4718)
   t87 = zext<?>(v4726)
   t88 = zext<?>(v4729)
   t89 = zext<?>(v4737)
   t90 = zext<?>(v4745)
   t91 = zext<?>(v4748)
   t92 = zext<?>(v4756)
   t93 = zext<?>(v4764)
   t94 = zext<?>(v4772)
   t95 = zext<?>(v4780)
   t96 = zext<?>(v4788)
   t97 = zext<?>(v4796)
   t98 = concat(extract<63:8>(v4616), (extract<7:0>(v4616) ^ extract<7:0>(v4625)))
   t99 = concat(extract<63:8>(v4616), ((extract<7:0>(v4616) ^ extract<7:0>(v4625)) ^ extract<7:0>(v4635)))
  t100 = zext<?>(v4864)
  t101 = zext<?>(v4867)
  t102 = zext<?>(v4875)
  t103 = zext<?>(v4878)
  t104 = zext<?>(v4886)
  t105 = zext<?>(v4894)
  t106 = zext<?>(v4904)
  t107 = zext<?>(v4912)
  t108 = concat(extract<63:8>(v4607), (extract<7:0>(v4607) ^ extract<7:0>(v4625)))
  t109 = concat(extract<63:8>(v4607), ((extract<7:0>(v4607) ^ extract<7:0>(v4625)) ^ extract<7:0>(v4729)))
  t110 = zext<?>(v4934)
  t111 = zext<?>(v4937)
  t112 = zext<?>(v4945)
  t113 = zext<?>(v4948)
  t114 = zext<?>(v4956)
  t115 = zext<?>(v4964)
  t116 = zext<?>(v4967)
  t117 = zext<?>(v4975)
  t118 = zext<?>(v4983)
  t119 = zext<?>(v4991)
  t120 = zext<?>(v4999)
  t121 = zext<?>(v5002)
  t122 = zext<?>(v5010)
  t123 = concat(extract<63:8>(v4636), (extract<7:0>(v4505) ^ extract<7:0>(v4514)))
  t124 = concat(extract<63:8>(v4607), (((extract<7:0>(v4607) ^ extract<7:0>(v4625)) ^ extract<7:0>(v4729)) ^ (extract<7:0>(v4505) ^ extract<7:0>(v4514))))
  t125 = zext<?>(v5028)
  t126 = zext<?>(v5031)
  t127 = zext<?>(v5039)
  t128 = zext<?>(v5047)
  t129 = zext<?>(v5084)
  t130 = zext<?>(v5092)
  t131 = concat(extract<63:8>(v4616), (((extract<7:0>(v4616) ^ extract<7:0>(v4625)) ^ extract<7:0>(v4635)) ^ (extract<7:0>(v4505) ^ extract<7:0>(v4514))))
  t132 = zext<?>(v5132)
  t133 = zext<?>(v5135)
  t134 = zext<?>(v5143)
  t135 = zext<?>(v5167)
  t136 = concat(extract<63:16>(v5168), (extract<15:0>(v5167) + zext<?>(v5177)))
  t137 = zext<?>(v5191)
  t138 = zext<?>(v5200)
  t139 = zext<?>(v5208)
  t140 = (v5277 * v3108)
  t141 = zext<?>(v5316)
  t142 = zext<?>(v5319)
  t143 = zext<?>(v5329)
  t144 = zext<?>(v5332)
  t145 = (v5351 >> 0x1b)
  t146 = zext<?>(v5360)
  t147 = zext<?>(v5363)
  t148 = zext<?>(v5396)
  t149 = zext<?>(v5405)
  t150 = (v5397 << 0x1b)
  t151 = (v5333 | v5413)
  t152 = (v5310 >> 0x36)
  t153 = zext<?>(v5443)
  t154 = (v5507 & v5420)
  t155 = (v5499 << 0x36)
  t156 = (v5509 | v5516)
  t157 = (v5532 ^ v5530)
  t158 = (v5534 * v5530)
  t159 = (v5545 >> 0x3c)
  t160 = (v5554 >> 0x20)
  t161 = (v5556 >> (zext<64>(extract<7:0>(v5547)) & 0x3f))
  t162 = (v5563 ^ v5541)
  t163 = (v5570 * v5530)
  t164 = (v5583 ^ v5581)
  t165 = (v5585 * v5581)
  t166 = (v5596 >> 0x3c)
  t167 = (v5605 >> 0x20)
  t168 = (v5607 >> (zext<64>(extract<7:0>(v5598)) & 0x3f))
  t169 = (v5614 ^ v5592)
  t170 = (v5621 * v5581)
  t171 = (v5577 ^ v5628)
  t172 = (v5639 ^ v5632)
  t173 = (v5650 ^ v5648)
  t174 = (v5652 * v5648)
  t175 = (v5663 >> 0x3c)
  t176 = (v5672 >> 0x20)
  t177 = (v5674 >> (zext<64>(extract<7:0>(v5665)) & 0x3f))
  t178 = (v5681 ^ v5659)
  t179 = (v5688 * v5648)
  t180 = (v5695 ^ v5628)
  t181 = (v5717 ^ v5699)
  t182 = (v5719 | v5641)
  t183 = concat(0x0, ((v5738 == 1) ? 0x1 : 0x0))
  t184 = (v5755 ^ v5753)
  t185 = (v5757 * v5753)
  t186 = (v5768 >> 0x3c)
  t187 = (v5777 >> 0x20)
  t188 = (v5779 >> (zext<64>(extract<7:0>(v5770)) & 0x3f))
  t189 = (v5786 ^ v5764)
  t190 = (v5793 * v5753)
  t191 = (v5800 ^ v5628)
  t192 = (v5811 ^ v5804)
  t193 = concat(0x0, ((v5818 == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v5835)
  t195 = (v5258 * v5836)
  t196 = (v6003 + v5856)
  t197 = (v6482 ^ v6478)
  t198 = (v6484 * v6478)
  t199 = (v6495 >> 0x3c)
  t200 = (v6504 >> 0x20)
  t201 = (v6506 >> (zext<64>(extract<7:0>(v6497)) & 0x3f))
  t202 = (v6522 ^ v6520)
  t203 = (v6526 * v6520)
  t204 = (v6537 >> 0x3c)
  t205 = (v6546 >> 0x20)
  t206 = (v6548 >> (zext<64>(extract<7:0>(v6539)) & 0x3f))
  t207 = (v6513 ^ v6491)
  t208 = (v6562 * v6478)
  t209 = (v6555 ^ v6533)
  t210 = (v6573 * v6520)
  t211 = (v6586 ^ v6584)
  t212 = (v6588 * v6584)
  t213 = (v6599 >> 0x3c)
  t214 = (v6608 >> 0x20)
  t215 = (v6610 >> (zext<64>(extract<7:0>(v6601)) & 0x3f))
  t216 = (v6617 ^ v6595)
  t217 = (v6624 * v6584)
  t218 = (v6631 ^ v6569)
  t219 = (v6644 ^ v6642)
  t220 = (v6646 * v6642)
  t221 = (v6657 >> 0x3c)
  t222 = (v6666 >> 0x20)
  t223 = (v6668 >> (zext<64>(extract<7:0>(v6659)) & 0x3f))
  t224 = (v6682 ^ v6635)
  t225 = (v6675 ^ v6653)
  t226 = (v6691 * v6642)
  t227 = (v6698 ^ v6569)
  t228 = (v6709 ^ v6702)
  t229 = (v6580 ^ v6569)
  t230 = (v6736 + v6718)
  t231 = (v6711 | v6684)
  t232 = concat(0x0, ((v6758 == 1) ? 0x1 : 0x0))
  t233 = (v6764 ^ v6762)
  t234 = (v6766 * v6762)
  t235 = (v6777 >> 0x3c)
  t236 = (v6786 >> 0x20)
  t237 = (v6788 >> (zext<64>(extract<7:0>(v6779)) & 0x3f))
  t238 = (v6795 ^ v6773)
  t239 = (v6802 * v6762)
  t240 = (v6809 ^ v6569)
  t241 = concat(0x0, ((v6828 == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v6834)
  t243 = (v6738 * v6842)
  t244 = (v6974 - v6959)
  t245 = (v7305 - v7312)
  t246 = (v7328 + v7320)
  t247 = (v5523 ^ v7370)
  t248 = (v7372 * v7370)
  t249 = (v7383 >> 0x3c)
  t250 = (v7392 >> 0x20)
  t251 = (v7394 >> (zext<64>(extract<7:0>(v7385)) & 0x3f))
  t252 = (v7401 ^ v7379)
  t253 = (v7408 * v7370)
  t254 = (v7415 ^ v5628)
  t255 = (v7419 - v7362)
  t256 = (v7434 + v7426)
  t257 = (v7508 - v7362)
  t258 = (v7537 - v7362)
  t259 = (v7600 ^ v7596)
  t260 = (v7602 * v7596)
  t261 = (v7613 >> 0x3c)
  t262 = (v7622 >> 0x20)
  t263 = (v7624 >> (zext<64>(extract<7:0>(v7615)) & 0x3f))
  t264 = (v7638 + v7588)
  t265 = (v7631 ^ v7609)
  t266 = (v7648 * v7596)
  t267 = (v7661 ^ v7659)
  t268 = (v7663 * v7659)
  t269 = (v7674 >> 0x3c)
  t270 = (v7683 >> 0x20)
  t271 = (v7685 >> (zext<64>(extract<7:0>(v7676)) & 0x3f))
  t272 = (v7692 ^ v7670)
  t273 = (v7699 * v7659)
  t274 = (v7706 ^ v7655)
  t275 = concat(0x8d64d4b36eabf, ((v7749 == 1) ? 0x1 : 0x0))
  t276 = (v7759 ^ v7757)
  t277 = (v7761 * v7757)
  t278 = (v7772 >> 0x3c)
  t279 = (v7781 >> 0x20)
  t280 = (v7783 >> (zext<64>(extract<7:0>(v7774)) & 0x3f))
  t281 = (v7790 ^ v7768)
  t282 = (v7797 * v7757)
  t283 = (v7804 ^ v7655)
  t284 = concat(0x0, ((v7823 == 1) ? 0x1 : 0x0))
  t285 = (v7833 ^ v7831)
  t286 = (v7835 * v7831)
  t287 = (v7846 >> 0x3c)
  t288 = (v7855 >> 0x20)
  t289 = (v7857 >> (zext<64>(extract<7:0>(v7848)) & 0x3f))
  t290 = (v7864 ^ v7842)
  t291 = (v7871 * v7831)
  t292 = (v7878 ^ v7655)
  t293 = concat(extract<63:8>(v7320), ((v7897 == 1) ? 0x1 : 0x0))
  t294 = (v7907 ^ v7905)
  t295 = (v7909 * v7905)
  t296 = (v7920 >> 0x3c)
  t297 = (v7929 >> 0x20)
  t298 = (v7931 >> (zext<64>(extract<7:0>(v7922)) & 0x3f))
  t299 = (v7938 ^ v7916)
  t300 = (v7958 * v7905)
  t301 = (v7965 ^ v7655)
  t302 = (v7987 - v7362)
  t303 = (v8021 + v8013)
  t304 = (v7362 + v2792)
  t305 = concat(0x0, (((v7823 == 1) ? 0x1 : 0x0) & ((v7749 == 1) ? 0x1 : 0x0)))
  t306 = concat(0x0, ((((v7823 == 1) ? 0x1 : 0x0) & ((v7749 == 1) ? 0x1 : 0x0)) & ((v7897 == 1) ? 0x1 : 0x0)))
  t307 = zext<?>(v8078)
  t308 = zext<?>(v8148)
  t309 = zext<?>(v8151)
  t310 = zext<?>(v8182)
  t311 = zext<?>(v8209)
  t312 = zext<?>(v8217)
  t313 = (v8229 * v8225)
  t314 = zext<?>(v8264)
  t315 = zext<?>(v8291)
  t316 = (v8235 * v8299)
  t317 = zext<?>(v8313)
  t318 = zext<?>(v8325)
  t319 = zext<?>(v8333)
  t320 = zext<?>(v8379)
  t321 = zext<?>(v8387)
  t322 = zext<?>(v8395)
  t323 = zext<?>(v8412)
  t324 = zext<?>(v8428)
  t325 = zext<?>(v8436)
  t326 = (v8444 - v8305)
  t327 = (v8484 - v8305)
  t328 = (v8505 + v8515)
  t329 = (v8559 - v8305)
  t330 = (v8561 + v8573)
  t331 = (v8607 * v8437)
  t332 = (v8609 - v8551)
  t333 = (v8641 + v8633)
  t334 = (v8437 * v8225)
  t335 = (v8651 - v8551)
  t336 = (v8738 & v8734)
  t337 = (v8740 + v8740)
  t338 = (v8736 + v8734)
  t339 = (v8755 - v8747)
  t340 = (v8757 & v8767)
  t341 = (v8776 >> 0x23)
  t342 = (v8736 >> 0x22)
  t343 = zext<?>(v8792)
  t344 = (v8759 & v8767)
  t345 = concat(0x0, (((~(v8816) & ~(v8820)) == 1) ? 0x1 : 0x0))
  t346 = zext<?>(v8824)
  t347 = zext<?>(v8840)
  t348 = zext<?>(v8849)
  t349 = zext<?>(v8858)
  t350 = (v8859 << 0x23)
  t351 = (v8867 | v8800)
  t352 = (v8901 - v8874)
  t353 = (v8883 * v8903)
  t354 = (v8911 + v8874)
  t355 = (v8917 - v8924)
  t356 = (v8934 + v8926)
  t357 = (v8903 - v8911)
  t358 = (v9015 - v8874)
  t359 = (v9017 - v8911)
  t360 = (v9222 * v9224)
  t361 = (v9230 - v9226)
  t362 = (v9224 - v9226)
  t363 = (v9226 + v3598)
  t364 = (v9451 * v9453)
  t365 = (v9467 * v9469)
  t366 = (v9453 - v9475)
  t367 = (v9515 - v9475)
  t368 = (v9538 + v9530)
  t369 = (v9459 - v9556)
  t370 = (v10006 - v8874)
  t371 = (v9999 * v10008)
  t372 = (v10016 + v8874)
  t373 = (v10084 + v10080)
  t374 = (v10094 - v10096)
  t375 = (v10098 - v10106)
  t376 = (v10116 + v10108)
  t377 = (v10151 | v5733)
  t378 = (0x44806 + (v10160 + v10162))
  t379 = concat(0x0, ((v10158 == 0) ? 0x1 : 0x0))
  t380 = concat(0x0, (((v10158 == 0) ? 0x1 : 0x0) | 0x1))
  t381 = zext<?>(v10294)
  t382 = zext<?>(v10299)
  t383 = (v10317 * v10118)
  t384 = (v10309 - v10324)
  t385 = (v10338 + v10336)
  t386 = (v10118 - v10324)
  t387 = (v10324 + v8484)
  t388 = (v10376 + v10384)
  t389 = (v10417 - v10096)
  t390 = (v10419 - v8968)
  t391 = (v10437 + v10435)
  t392 = (v10447 + v8996)
  t393 = concat(0x38c8aba0013180, ((v7823 == 1) ? 0x1 : 0x0))
  t394 = concat(0x38c8aba0013180, (((v7823 == 1) ? 0x1 : 0x0) & ((v7897 == 1) ? 0x1 : 0x0)))
  t395 = concat(0x38c8aba0013180, ((((v7823 == 1) ? 0x1 : 0x0) & ((v7897 == 1) ? 0x1 : 0x0)) & ((v7749 == 1) ? 0x1 : 0x0)))
  t396 = zext<?>(v10527)
  t397 = (v10713 * v10705)
  t398 = (v10694 - v10719)
  t399 = (v10737 + v10729)
  t400 = (v10705 - v10751)
  t401 = (v10767 & v10769)
  t402 = (v10771 + v10771)
  t403 = (v10786 + v10769)
  t404 = (v10788 - v10778)
  t405 = (v10814 & v10816)
  t406 = (v10796 & v10816)
  t407 = (v10832 >> 0x27)
  t408 = (v10769 >> 0x26)
  t409 = zext<?>(v10848)
  t410 = zext<?>(v10864)
  t411 = (v10798 & v10816)
  t412 = zext<?>(v10888)
  t413 = zext<?>(v10897)
  t414 = (v10898 << 0x27)
  t415 = (v10873 - v10719)
  t416 = (v10913 + v10906)
  t417 = (v11018 - v11020)
  t418 = (v11044 - v11036)
  t419 = (v11058 - v11036)
  t420 = (v11078 + v11076)
  t421 = (v11036 + v2792)
  t422 = (v11104 + v11096)
  t423 = (v11137 * v10605)
  t424 = (v11145 + v11141)
  t425 = (v11167 + v11159)
  t426 = (v11189 + v11181)
  t427 = (v11211 + v11203)
  t428 = (v11235 + v11225)
  t429 = (v11139 * v11249)
  t430 = (v11255 + v11249)
  t431 = (v11251 + v3067)
  t432 = (v11331 + v11323)
  t433 = (v11333 + v10164)
  t434 = (v11517 * v11515)
  t435 = (v11523 >> 0x20)
  t436 = (v11532 >> 0x3c)
  t437 = (v11525 >> (zext<64>(extract<7:0>(v11534)) & 0x3f))
  t438 = (v11541 ^ v11519)
  t439 = (v11550 * v11515)
  t440 = (v11557 ^ v11511)
  t441 = (v11513 << 0x30)
  t442 = (v11568 | v11407)
  t443 = (v11582 * v11561)
  t444 = -(v11584)
  t445 = (v11600 * v11561)
  t446 = (v11606 ^ v11511)
  t447 = (v11608 ^ v11602)
  t448 = (v11622 * v11561)
  t449 = (v11628 - v11624)
  t450 = extract<63:56>(v2048)
  t451 = extract<55:48>(v2048)
  t452 = extract<47:40>(v2048)
  t453 = extract<39:32>(v2048)
  t454 = extract<31:24>(v2048)
  t455 = extract<23:16>(v2048)
  t456 = extract<15:8>(v2048)
  t457 = extract<63:56>(v2050)
  t458 = extract<55:48>(v2050)
  t459 = extract<47:40>(v2050)
  t460 = extract<39:32>(v2050)
  t461 = extract<31:24>(v2050)
  t462 = extract<23:16>(v2050)
  t463 = extract<15:8>(v2050)
  t464 = extract<63:56>(v2054)
  t465 = extract<55:48>(v2054)
  t466 = extract<47:40>(v2054)
  t467 = extract<39:32>(v2054)
  t468 = extract<31:24>(v2054)
  t469 = extract<23:16>(v2054)
  t470 = extract<15:8>(v2054)
  t471 = extract<63:56>(v2058)
  t472 = extract<55:48>(v2058)
  t473 = extract<47:40>(v2058)
  t474 = extract<39:32>(v2058)
  t475 = extract<31:24>(v2058)
  t476 = extract<23:16>(v2058)
  t477 = extract<15:8>(v2058)
  t478 = extract<63:56>(v2056)
  t479 = extract<55:48>(v2056)
  t480 = extract<47:40>(v2056)
  t481 = extract<39:32>(v2056)
  t482 = extract<31:24>(v2056)
  t483 = extract<23:16>(v2056)
  t484 = extract<15:8>(v2056)
  t485 = extract<63:56>(v2051)
  t486 = extract<55:48>(v2051)
  t487 = extract<47:40>(v2051)
  t488 = extract<39:32>(v2051)
  t489 = extract<31:24>(v2051)
  t490 = extract<23:16>(v2051)
  t491 = extract<15:8>(v2051)
  t492 = extract<63:56>(v2053)
  t493 = extract<55:48>(v2053)
  t494 = extract<47:40>(v2053)
  t495 = extract<39:32>(v2053)
  t496 = extract<31:24>(v2053)
  t497 = extract<23:16>(v2053)
  t498 = extract<15:8>(v2053)
  t499 = extract<63:56>(v2055)
  t500 = extract<55:48>(v2055)
  t501 = extract<47:40>(v2055)
  t502 = extract<39:32>(v2055)
  t503 = extract<31:24>(v2055)
  t504 = extract<23:16>(v2055)
  t505 = extract<15:8>(v2055)
  t506 = extract<63:56>(v2057)
  t507 = extract<55:48>(v2057)
  t508 = extract<47:40>(v2057)
  t509 = extract<39:32>(v2057)
  t510 = extract<31:24>(v2057)
  t511 = extract<23:16>(v2057)
  t512 = extract<15:8>(v2057)
  t513 = extract<63:56>(v2403)
  t514 = extract<55:48>(v2403)
  t515 = extract<47:40>(v2403)
  t516 = extract<39:32>(v2403)
  t517 = extract<31:24>(v2403)
  t518 = extract<23:16>(v2403)
  t519 = extract<15:8>(v2403)
  t520 = extract<63:56>(v2059)
  t521 = extract<55:48>(v2059)
  t522 = extract<47:40>(v2059)
  t523 = extract<39:32>(v2059)
  t524 = extract<31:24>(v2059)
  t525 = extract<23:16>(v2059)
  t526 = extract<15:8>(v2059)
  t527 = extract<63:56>(v2049)
  t528 = extract<55:48>(v2049)
  t529 = extract<47:40>(v2049)
  t530 = extract<39:32>(v2049)
  t531 = extract<31:24>(v2049)
  t532 = extract<23:16>(v2049)
  t533 = extract<15:8>(v2049)
  t534 = extract<63:56>(v2994)
  t535 = extract<55:48>(v2994)
  t536 = extract<47:40>(v2994)
  t537 = extract<39:32>(v2994)
  t538 = extract<31:24>(v2994)
  t539 = extract<23:16>(v2994)
  t540 = extract<15:8>(v2994)
  t541 = extract<63:56>(v3013)
  t542 = extract<55:48>(v3013)
  t543 = extract<47:40>(v3013)
  t544 = extract<39:32>(v3013)
  t545 = extract<31:24>(v3013)
  t546 = extract<23:16>(v3013)
  t547 = extract<15:8>(v3013)
  t548 = extract<63:56>(v3026)
  t549 = extract<55:48>(v3026)
  t550 = extract<47:40>(v3026)
  t551 = extract<39:32>(v3026)
  t552 = extract<31:24>(v3026)
  t553 = extract<23:16>(v3026)
  t554 = extract<15:8>(v3026)
  t555 = extract<63:56>(v3052)
  t556 = extract<55:48>(v3052)
  t557 = extract<47:40>(v3052)
  t558 = extract<39:32>(v3052)
  t559 = extract<31:24>(v3052)
  t560 = extract<23:16>(v3052)
  t561 = extract<15:8>(v3052)
  t562 = extract<63:56>(v3069)
  t563 = extract<55:48>(v3069)
  t564 = extract<47:40>(v3069)
  t565 = extract<39:32>(v3069)
  t566 = extract<31:24>(v3069)
  t567 = extract<23:16>(v3069)
  t568 = extract<15:8>(v3069)
  t569 = extract<63:56>(v3095)
  t570 = extract<55:48>(v3095)
  t571 = extract<47:40>(v3095)
  t572 = extract<39:32>(v3095)
  t573 = extract<31:24>(v3095)
  t574 = extract<23:16>(v3095)
  t575 = extract<15:8>(v3095)
  t576 = extract<63:56>(v3108)
  t577 = extract<55:48>(v3108)
  t578 = extract<47:40>(v3108)
  t579 = extract<39:32>(v3108)
  t580 = extract<31:24>(v3108)
  t581 = extract<23:16>(v3108)
  t582 = extract<15:8>(v3108)
  t583 = extract<63:56>(v3147)
  t584 = extract<55:48>(v3147)
  t585 = extract<47:40>(v3147)
  t586 = extract<39:32>(v3147)
  t587 = extract<31:24>(v3147)
  t588 = extract<23:16>(v3147)
  t589 = extract<15:8>(v3147)
  t590 = extract<63:56>(v2865)
  t591 = extract<55:48>(v2865)
  t592 = extract<47:40>(v2865)
  t593 = extract<39:32>(v2865)
  t594 = extract<31:24>(v2865)
  t595 = extract<23:16>(v2865)
  t596 = extract<15:8>(v2865)
  t597 = extract<63:56>(v3749)
  t598 = extract<55:48>(v3749)
  t599 = extract<47:40>(v3749)
  t600 = extract<39:32>(v3749)
  t601 = extract<31:24>(v3749)
  t602 = extract<23:16>(v3749)
  t603 = extract<15:8>(v3749)
  t604 = (extract<31:0>(v4226) ^ extract<31:0>(v4217))
  t605 = extract<31:0>(v4211)
  t606 = (v4241 >> 0x1f)
  t607 = extract<31:0>(v4254)
  t608 = extract<63:56>(v4254)
  t609 = extract<55:48>(v4254)
  t610 = extract<47:40>(v4254)
  t611 = extract<39:32>(v4254)
  t612 = extract<31:24>(v4254)
  t613 = extract<23:16>(v4254)
  t614 = extract<15:8>(v4254)
  t615 = (v4263 & 0xff)
  t616 = (v4277 ^ v4244)
  t617 = (v4233 ^ extract<31:0>(v4254))
  t618 = (v4295 & 0xff)
  t619 = (v4303 ^ v4244)
  t620 = (v4244 ^ v4233)
  t621 = extract<31:24>(v4319)
  t622 = extract<23:16>(v4319)
  t623 = extract<15:8>(v4319)
  t624 = (v4233 & 0xff)
  t625 = (v4285 ^ v4334)
  t626 = (v4350 >> 0xe)
  t627 = (v4361 >> 0x17)
  t628 = (v4364 ^ v4353)
  t629 = (v4372 ^ extract<31:0>(v4382))
  t630 = extract<31:0>(v4382)
  t631 = (v4397 & 0x7ff)
  t632 = (v4402 ^ extract<31:0>(v4217))
  t633 = extract<63:56>(v4431)
  t634 = extract<55:48>(v4431)
  t635 = extract<47:40>(v4431)
  t636 = extract<39:32>(v4431)
  t637 = extract<31:24>(v4431)
  t638 = extract<23:16>(v4431)
  t639 = extract<15:8>(v4431)
  t640 = (v4449 >> 0x13)
  t641 = (v4452 & 0x7ff)
  t642 = (v4460 ^ extract<31:0>(v4431))
  t643 = (v4410 ^ v4468)
  t644 = (v4484 >> 0xc)
  t645 = (v4487 & 0x7ff)
  t646 = (v4521 >> 0x12)
  t647 = (v4524 ^ extract<31:0>(v4505))
  t648 = extract<31:0>(v4505)
  t649 = (v4543 ^ extract<31:0>(v4514))
  t650 = extract<31:0>(v4514)
  t651 = (v4565 ^ extract<31:0>(v4211))
  t652 = (v4568 + v4568)
  t653 = (v4578 ^ v4495)
  t654 = (v4587 ^ v4476)
  t655 = extract<31:0>(v4607)
  t656 = (v4632 ^ extract<31:0>(v4603))
  t657 = extract<31:0>(v4616)
  t658 = (v4643 ^ extract<31:0>(v4625))
  t659 = (v4646 ^ v4635)
  t660 = (v4654 ^ v4546)
  t661 = (v4568 << 0x9)
  t662 = (v4662 ^ v4670)
  t663 = (v4678 << 0x8)
  t664 = (v4686 & 0x70000)
  t665 = (v4595 & 0xff00)
  t666 = (v4342 | v4702)
  t667 = (v4710 | v4694)
  t668 = (v4726 ^ extract<31:0>(v4603))
  t669 = (v4546 ^ v4729)
  t670 = (v4745 ^ extract<31:0>(v4625))
  t671 = (v4748 ^ v4737)
  t672 = (v4756 ^ v4670)
  t673 = (v4311 | v4702)
  t674 = (v4764 << 0x8)
  t675 = (v4780 & 0x30000)
  t676 = (v4772 | v4788)
  t677 = extract<63:56>(v4603)
  t678 = extract<55:48>(v4603)
  t679 = extract<47:40>(v4603)
  t680 = extract<39:32>(v4603)
  t681 = extract<31:24>(v4603)
  t682 = extract<23:16>(v4603)
  t683 = extract<15:8>(v4603)
  t684 = extract<31:0>(v4603)
  t685 = (v4864 >> 0x2)
  t686 = (v4875 >> 0x9)
  t687 = (v4878 ^ v4867)
  t688 = (v4532 ^ v4886)
  t689 = (v4319 ^ v4894)
  t690 = (v4904 ^ extract<31:0>(v4254))
  t691 = (v4934 >> 0x11)
  t692 = (v4945 >> 0xa)
  t693 = (v4948 ^ v4937)
  t694 = (v4964 >> 0x1)
  t695 = (v4967 ^ extract<31:0>(v4431))
  t696 = (v4975 ^ v4956)
  t697 = (v4389 ^ v4983)
  t698 = (v4999 >> 0x1e)
  t699 = (v5002 ^ v4991)
  t700 = (((extract<7:0>(v4607) ^ extract<7:0>(v4625)) ^ extract<7:0>(v4729)) ^ (extract<7:0>(v4505) ^ extract<7:0>(v4514)))
  t701 = zext<?>(v5027)
  t702 = (v5028 << 0x6)
  t703 = (v5010 & 0x3f)
  t704 = (v5039 | v5031)
  t705 = (v4718 & 0x7ffff)
  t706 = (((extract<7:0>(v4616) ^ extract<7:0>(v4625)) ^ extract<7:0>(v4635)) ^ (extract<7:0>(v4505) ^ extract<7:0>(v4514)))
  t707 = zext<?>(v5131)
  t708 = (v5132 << 0x5)
  t709 = (v4912 & 0x1f)
  t710 = (v5143 | v5135)
  t711 = extract<31:0>(v5183)
  t712 = (v5191 << 0x13)
  t713 = (v5200 | v5092)
  t714 = extract<31:24>(v5208)
  t715 = extract<23:16>(v5208)
  t716 = extract<15:8>(v5208)
  t717 = extract<31:0>(v5310)
  t718 = (v5316 & 0x7ffffff)
  t719 = (v5329 & 0x7ffffff)
  t720 = extract<31:0>(v5353)
  t721 = (v5360 & 0x7ffffff)
  t722 = (0x7ffffff & v5396)
  t723 = extract<31:0>(v5436)
  t724 = extract<63:56>(v5628)
  t725 = extract<55:48>(v5628)
  t726 = extract<47:40>(v5628)
  t727 = extract<39:32>(v5628)
  t728 = extract<31:24>(v5628)
  t729 = extract<23:16>(v5628)
  t730 = extract<15:8>(v5628)
  t731 = extract<63:56>(v5733)
  t732 = extract<55:48>(v5733)
  t733 = extract<47:40>(v5733)
  t734 = extract<39:32>(v5733)
  t735 = extract<31:24>(v5733)
  t736 = extract<23:16>(v5733)
  t737 = extract<15:8>(v5733)
  t738 = extract<63:56>(v5813)
  t739 = extract<55:48>(v5813)
  t740 = extract<47:40>(v5813)
  t741 = extract<39:32>(v5813)
  t742 = extract<31:24>(v5813)
  t743 = extract<23:16>(v5813)
  t744 = extract<15:8>(v5813)
  t745 = (extract<31:0>(v5833) & extract<31:0>(v5751))
  t746 = extract<63:56>(v5836)
  t747 = extract<55:48>(v5836)
  t748 = extract<47:40>(v5836)
  t749 = extract<39:32>(v5836)
  t750 = extract<31:24>(v5835)
  t751 = extract<23:16>(v5835)
  t752 = extract<15:8>(v5835)
  t753 = extract<63:56>(v6718)
  t754 = extract<55:48>(v6718)
  t755 = extract<47:40>(v6718)
  t756 = extract<39:32>(v6718)
  t757 = extract<31:24>(v6718)
  t758 = extract<23:16>(v6718)
  t759 = extract<15:8>(v6718)
  t760 = (v6813 - v6820)
  t761 = (extract<31:0>(v6832) & extract<31:0>(v6760))
  t762 = extract<63:56>(v6835)
  t763 = extract<55:48>(v6835)
  t764 = extract<47:40>(v6835)
  t765 = extract<39:32>(v6835)
  t766 = extract<31:24>(v6834)
  t767 = extract<23:16>(v6834)
  t768 = extract<15:8>(v6834)
  t769 = (v7734 - v7741)
  t770 = ((v7749 == 1) ? 0x1 : 0x0)
  t771 = (v7808 - v7815)
  t772 = ((v7823 == 1) ? 0x1 : 0x0)
  t773 = (v7882 - v7889)
  t774 = ((v7897 == 1) ? 0x1 : 0x0)
  t775 = extract<7:0>(v5208)
  t776 = extract<63:56>(v7969)
  t777 = extract<55:48>(v7969)
  t778 = extract<47:40>(v7969)
  t779 = extract<39:32>(v7969)
  t780 = extract<31:24>(v7969)
  t781 = extract<23:16>(v7969)
  t782 = extract<15:8>(v7969)
  t783 = ((((v7823 == 1) ? 0x1 : 0x0) & ((v7749 == 1) ? 0x1 : 0x0)) & ((v7897 == 1) ? 0x1 : 0x0))
  t784 = zext<?>(v8077)
  t785 = extract<31:0>(v8146)
  t786 = (v8148 >> 0x13)
  t787 = extract<63:56>(v8163)
  t788 = extract<55:48>(v8163)
  t789 = extract<47:40>(v8163)
  t790 = extract<39:32>(v8163)
  t791 = extract<31:24>(v8163)
  t792 = extract<23:16>(v8163)
  t793 = extract<15:8>(v8163)
  t794 = (v8151 ^ extract<31:0>(v8146))
  t795 = (v8182 << 0x1d)
  t796 = (v8209 ^ v8182)
  t797 = (v8217 >> 0x4)
  t798 = (v8217 >> 0x19)
  t799 = (v8291 ^ v8217)
  t800 = (v8313 << 0x4)
  t801 = (v8325 | v8264)
  t802 = (v8313 << 0x1c)
  t803 = (v8379 & 0x166084ac)
  t804 = (v8387 | v8333)
  t805 = (v8313 >> 0x1c)
  t806 = (v8412 & 0xe17299d4)
  t807 = (v8428 | v8395)
  t808 = extract<63:56>(v8715)
  t809 = extract<55:48>(v8715)
  t810 = extract<47:40>(v8715)
  t811 = extract<39:32>(v8715)
  t812 = extract<31:24>(v8715)
  t813 = extract<23:16>(v8715)
  t814 = extract<15:8>(v8715)
  t815 = (extract<31:0>(v8785) & 0xbcb6d36)
  t816 = (v8800 - v8769)
  t817 = (extract<31:0>(v8822) | v8792)
  t818 = (v8769 - v8734)
  t819 = (extract<31:0>(v8778) + zext<?>(v8834))
  t820 = (v8840 - v8824)
  t821 = (v8849 + 0x15e5b69b)
  t822 = extract<63:56>(v8883)
  t823 = extract<55:48>(v8883)
  t824 = extract<47:40>(v8883)
  t825 = extract<39:32>(v8883)
  t826 = extract<63:56>(v10164)
  t827 = extract<55:48>(v10164)
  t828 = extract<47:40>(v10164)
  t829 = extract<39:32>(v10164)
  t830 = extract<31:24>(v10164)
  t831 = extract<23:16>(v10164)
  t832 = extract<15:8>(v10164)
  t833 = extract<63:56>(v10190)
  t834 = extract<55:48>(v10190)
  t835 = extract<47:40>(v10190)
  t836 = extract<39:32>(v10190)
  t837 = extract<31:24>(v10190)
  t838 = extract<23:16>(v10190)
  t839 = extract<15:8>(v10190)
  t840 = extract<63:56>(v9105)
  t841 = extract<55:48>(v9105)
  t842 = extract<47:40>(v9105)
  t843 = extract<39:32>(v9105)
  t844 = extract<31:24>(v9105)
  t845 = extract<23:16>(v9105)
  t846 = extract<15:8>(v9105)
  t847 = extract<63:56>(v9311)
  t848 = extract<55:48>(v9311)
  t849 = extract<47:40>(v9311)
  t850 = extract<39:32>(v9311)
  t851 = extract<31:24>(v9311)
  t852 = extract<23:16>(v9311)
  t853 = extract<15:8>(v9311)
  t854 = extract<63:56>(v9596)
  t855 = extract<55:48>(v9596)
  t856 = extract<47:40>(v9596)
  t857 = extract<39:32>(v9596)
  t858 = extract<31:24>(v9596)
  t859 = extract<23:16>(v9596)
  t860 = extract<15:8>(v9596)
  t861 = extract<63:56>(v10020)
  t862 = extract<55:48>(v10020)
  t863 = extract<47:40>(v10020)
  t864 = extract<39:32>(v10020)
  t865 = extract<31:24>(v10020)
  t866 = extract<23:16>(v10020)
  t867 = extract<15:8>(v10020)
  t868 = extract<63:56>(v10086)
  t869 = extract<55:48>(v10086)
  t870 = extract<47:40>(v10086)
  t871 = extract<39:32>(v10086)
  t872 = extract<31:24>(v10086)
  t873 = extract<23:16>(v10086)
  t874 = extract<15:8>(v10086)
  t875 = (((v10158 == 0) ? 0x1 : 0x0) | 0x1)
  t876 = zext<?>(v10293)
  t877 = (0x1 & v10294)
  t878 = extract<63:56>(v10398)
  t879 = extract<55:48>(v10398)
  t880 = extract<47:40>(v10398)
  t881 = extract<39:32>(v10398)
  t882 = extract<31:24>(v10398)
  t883 = extract<23:16>(v10398)
  t884 = extract<15:8>(v10398)
  t885 = extract<63:56>(v10451)
  t886 = extract<55:48>(v10451)
  t887 = extract<47:40>(v10451)
  t888 = extract<39:32>(v10451)
  t889 = extract<31:24>(v10451)
  t890 = extract<23:16>(v10451)
  t891 = extract<15:8>(v10451)
  t892 = ((((v7823 == 1) ? 0x1 : 0x0) & ((v7897 == 1) ? 0x1 : 0x0)) & ((v7749 == 1) ? 0x1 : 0x0))
  t893 = zext<?>(v10526)
  t894 = (extract<31:0>(v10841) & 0x1c7ec85)
  t895 = (v10825 - v10818)
  t896 = (extract<31:0>(v10834) + zext<?>(v10858))
  t897 = (v10825 - v10873)
  t898 = (v10864 - (v10848 + zext<?>(v10882)))
  t899 = (v10888 + 0x1e3f642)
  t900 = extract<63:56>(v10999)
  t901 = extract<55:48>(v10999)
  t902 = extract<47:40>(v10999)
  t903 = extract<39:32>(v10999)
  t904 = extract<31:24>(v10999)
  t905 = extract<23:16>(v10999)
  t906 = extract<15:8>(v10999)
  t907 = extract<63:56>(v11118)
  t908 = extract<55:48>(v11118)
  t909 = extract<47:40>(v11118)
  t910 = extract<39:32>(v11118)
  t911 = extract<31:24>(v11118)
  t912 = extract<23:16>(v11118)
  t913 = extract<15:8>(v11118)
  t914 = extract<63:56>(v11389)
  t915 = extract<55:48>(v11389)
  t916 = extract<47:40>(v11389)
  t917 = extract<39:32>(v11389)
  t918 = extract<31:24>(v11389)
  t919 = extract<23:16>(v11389)
  t920 = extract<15:8>(v11389)
  t921 = extract<63:56>(v11397)
  t922 = extract<55:48>(v11397)
  t923 = extract<47:40>(v11397)
  t924 = extract<39:32>(v11397)
  t925 = extract<31:24>(v11397)
  t926 = extract<23:16>(v11397)
  t927 = extract<15:8>(v11397)
  t928 = extract<63:56>(v11429)
  t929 = extract<55:48>(v11429)
  t930 = extract<47:40>(v11429)
  t931 = extract<39:32>(v11429)
  t932 = extract<31:24>(v11429)
  t933 = extract<23:16>(v11429)
  t934 = extract<15:8>(v11429)
  t935 = extract<63:56>(v11427)
  t936 = extract<55:48>(v11427)
  t937 = extract<47:40>(v11427)
  t938 = extract<39:32>(v11427)
  t939 = extract<31:24>(v11427)
  t940 = extract<23:16>(v11427)
  t941 = extract<15:8>(v11427)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a508f1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14160d69d: mov rbp, rsp
    rbp = v2770;

    // 0x14160d6a7: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14160d6b2: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14160d6f5: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x14160d704: mov rax, rbx
    rax = v2867;

    // 0x14160d707: sub rax, r9
    rax = t1;

    // 0x14160d70a: mov rdx, rax
    rdx = v2871;

    // 0x14160d70d: sub rdx, rcx
    rdx = t2;

    // 0x14160d71a: add rsi, rdx
    rsi = t3;

    // 0x14160d721: add rcx, r9
    rcx = t4;

    // 0x14160d724: add rcx, rsi
    rcx = v2903;

    // 0x14160d774: add rdx, qword ptr [r12 + 0x120]
    rdx = t5;

    // 0x14160d783: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x14160d78c: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x14160d7a1: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x14160d7b0: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14160d7b8: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x14160d7c0: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x14160d7cf: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14160d7db: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x14160d7ea: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x14160d817: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14160d826: mov r14, qword ptr [r12 + 0x50]
    r14 = v2054;

    // 0x14160d847: mov rdx, rax
    rdx = v2871;

    // 0x14160d84a: sub rdx, rcx
    rdx = t6;

    // 0x14160d857: add rsi, rdx
    rsi = t7;

    // 0x14160d85e: add rcx, r9
    rcx = t8;

    // 0x14160d861: add rcx, rsi
    rcx = v3216;

    // 0x14160d880: mov rdx, rax
    rdx = v2871;

    // 0x14160d883: sub rdx, rcx
    rdx = t9;

    // 0x14160d890: add rsi, rdx
    rsi = t10;

    // 0x14160d897: add rcx, r9
    rcx = t11;

    // 0x14160d8a1: add rcx, rsi
    rcx = v3286;

    // 0x14160d8c0: mov rdx, rax
    rdx = v2871;

    // 0x14160d8c3: sub rdx, rcx
    rdx = t12;

    // 0x14160d8d0: add rsi, rdx
    rsi = t13;

    // 0x14160d8d7: add rcx, r9
    rcx = t14;

    // 0x14160d8da: add rcx, rsi
    rcx = v3367;

    // 0x14160d8f9: mov rdx, rax
    rdx = v2871;

    // 0x14160d8fc: sub rdx, rcx
    rdx = t15;

    // 0x14160d909: add rsi, rdx
    rsi = t16;

    // 0x14160d910: add rcx, r9
    rcx = t17;

    // 0x14160d913: add rcx, rsi
    rcx = v3437;

    // 0x14160d932: mov rdx, r11
    rdx = v2863;

    // 0x14160d939: sub rax, rcx
    rax = t18;

    // 0x14160d946: add rsi, rax
    rsi = t19;

    // 0x14160d94d: add rcx, r9
    rcx = t20;

    // 0x14160d950: add rcx, rsi
    rcx = v3511;

    // 0x14160d985: mov rsi, rcx
    rsi = v3586;

    // 0x14160d9d6: mov rcx, rbx
    rcx = v2867;

    // 0x14160d9d9: mov r9, rbx
    r9 = v2867;

    // 0x14160d9fd: add rax, rdx
    rax = v3718;

    // 0x14160da15: add r14, rsi
    r14 = t21;

    // 0x14160da52: mov rcx, r8
    rcx = v3065;

    // 0x14160da7e: mov rdi, rsi
    rdi = v3853;

    // 0x14160daab: mov rdx, r13
    rdx = v3868;

    // 0x14160dabe: add rcx, rsi
    rcx = v3929;

    // 0x14160dace: mov rdi, r8
    rdi = v3065;

    // 0x14160db16: sub r8, r9
    r8 = v4042;

    // 0x14160db29: add rsi, r9
    rsi = v4068;

    // 0x14160db34: add rsi, rdi
    rsi = v4076;

    // 0x14160db5b: add r13, rcx
    r13 = v4124;

    // 0x14160db71: add r13, rcx
    r13 = v4182;

    // 0x14160db82: imul r9, qword ptr [rbp - 0x68]
    r9 = t22;

    // 0x14160db87: mov rax, r9
    rax = v4211;

    // 0x14160db8a: shr rax, 0xf
    rax = t23;

    // 0x14160db8e: mov rcx, r9
    rcx = v4211;

    // 0x14160db91: shr rcx, 0x16
    rcx = t24;

    // 0x14160db95: xor ecx, eax
    rcx = t25;

    // 0x14160db97: mov edx, r9d
    rdx = t26;

    // 0x14160db9a: shr edx, 0x1f
    rdx = t27;

    // 0x14160db9d: mov rsi, r9
    rsi = v4211;

    // 0x14160dba0: shr rsi, 0x18
    rsi = t28;

    // 0x14160dbaa: mov r15d, esi
    r15 = t29;

    // 0x14160dbb1: and r15d, r11d
    r15 = t30;

    // 0x14160dbb4: xor r15d, edx
    r15 = t31;

    // 0x14160dbb7: mov r10d, ecx
    r10 = t25;

    // 0x14160dbba: xor r10d, esi
    r10 = t32;

    // 0x14160dbbd: and r10d, r11d
    r10 = t33;

    // 0x14160dbc0: xor r10d, edx
    r10 = t34;

    // 0x14160dbc3: xor edx, ecx
    rdx = t35;

    // 0x14160dbc8: and ecx, r11d
    rcx = t36;

    // 0x14160dbcb: xor r15d, ecx
    r15 = t37;

    // 0x14160dbce: mov ecx, r9d
    rcx = t38;

    // 0x14160dbd1: shr ecx, 0xe
    rcx = t39;

    // 0x14160dbd4: mov r14d, r9d
    r14 = t40;

    // 0x14160dbd7: shr r14d, 0x17
    r14 = t41;

    // 0x14160dbdb: xor r14d, ecx
    r14 = t42;

    // 0x14160dbde: mov rcx, r9
    rcx = v4211;

    // 0x14160dbe1: shr rcx, 0x15
    rcx = t43;

    // 0x14160dbe5: xor r14d, ecx
    r14 = t44;

    // 0x14160dbe8: mov edx, ecx
    rdx = t45;

    // 0x14160dbef: and edx, ecx
    rdx = t46;

    // 0x14160dbf1: xor edx, eax
    rdx = t47;

    // 0x14160dbfa: mov rsi, r9
    rsi = v4211;

    // 0x14160dbfd: shr rsi, 8
    rsi = t48;

    // 0x14160dc05: mov eax, r9d
    rax = t49;

    // 0x14160dc08: shr eax, 0x13
    rax = t50;

    // 0x14160dc0b: and eax, ecx
    rax = t51;

    // 0x14160dc0d: xor eax, esi
    rax = t52;

    // 0x14160dc0f: xor edx, eax
    rdx = t53;

    // 0x14160dc11: mov esi, r9d
    rsi = t54;

    // 0x14160dc14: shr esi, 0xc
    rsi = t55;

    // 0x14160dc17: and esi, ecx
    rsi = t56;

    // 0x14160dc19: mov rax, r9
    rax = v4211;

    // 0x14160dc1c: shr rax, 0xb
    rax = t57;

    // 0x14160dc20: mov r11, r9
    r11 = v4211;

    // 0x14160dc23: shr r11, 7
    r11 = t58;

    // 0x14160dc27: mov ecx, r9d
    rcx = t59;

    // 0x14160dc2a: shr ecx, 0x12
    rcx = t60;

    // 0x14160dc2d: xor ecx, eax
    rcx = t61;

    // 0x14160dc2f: mov ebx, eax
    rbx = t62;

    // 0x14160dc31: mov edi, eax
    rdi = t63;

    // 0x14160dc33: xor edi, r11d
    rdi = t64;

    // 0x14160dc36: xor bl, r11b
    rbx = t65;

    // 0x14160dc3c: mov ebx, r11d
    rbx = t66;

    // 0x14160dc3f: xor ebx, r9d
    rbx = t67;

    // 0x14160dc42: mov r8d, ebx
    r8 = t67;

    // 0x14160dc45: add ebx, ebx
    rbx = t68;

    // 0x14160dc47: xor ebx, esi
    rbx = t69;

    // 0x14160dc49: xor ebx, edx
    rbx = t70;

    // 0x14160dc4b: mov r12, r9
    r12 = v4211;

    // 0x14160dc4e: mov r13, r9
    r13 = v4211;

    // 0x14160dc51: shr r13, 0xd
    r13 = t71;

    // 0x14160dc55: mov r11, r9
    r11 = v4211;

    // 0x14160dc58: shr r11, 0x14
    r11 = t72;

    // 0x14160dc5c: mov rsi, r9
    rsi = v4211;

    // 0x14160dc5f: shr rsi, 4
    rsi = t73;

    // 0x14160dc63: mov r9d, r13d
    r9 = t74;

    // 0x14160dc66: xor r9d, r12d
    r9 = t75;

    // 0x14160dc69: mov eax, r11d
    rax = t76;

    // 0x14160dc6c: xor eax, esi
    rax = t77;

    // 0x14160dc6e: xor eax, r9d
    rax = t78;

    // 0x14160dc71: xor eax, edi
    rax = t79;

    // 0x14160dc73: shl r8d, 9
    r8 = t80;

    // 0x14160dc77: xor eax, r8d
    rax = t81;

    // 0x14160dc7a: shl eax, 8
    rax = t82;

    // 0x14160dc7d: and eax, 0x70000
    rax = t83;

    // 0x14160dc82: and ebx, 0xff00
    rbx = t84;

    // 0x14160dc88: or r15d, ebx
    r15 = t85;

    // 0x14160dc8b: or r15d, eax
    r15 = t86;

    // 0x14160dc8e: mov edx, r11d
    rdx = t87;

    // 0x14160dc91: xor edx, r12d
    rdx = t88;

    // 0x14160dc94: xor edi, edx
    rdi = t89;

    // 0x14160dc96: mov eax, r13d
    rax = t90;

    // 0x14160dc99: xor eax, esi
    rax = t91;

    // 0x14160dc9b: xor eax, edi
    rax = t92;

    // 0x14160dc9d: xor eax, r8d
    rax = t93;

    // 0x14160dca0: or r10d, ebx
    r10 = t94;

    // 0x14160dca3: shl eax, 8
    rax = t95;

    // 0x14160dca6: and eax, 0x30000
    rax = t96;

    // 0x14160dcab: or r10d, eax
    r10 = t97;

    // 0x14160dcb2: add r15d, r8d
    r15 = t86;

    // 0x14160dcbb: mov edi, r15d
    rdi = t86;

    // 0x14160dcbe: sub r15d, r10d
    r15 = t86;

    // 0x14160dcc1: xor r11b, sil
    r11 = t98;

    // 0x14160dcc4: xor r11b, r9b
    r11 = t99;

    // 0x14160dcce: mov eax, r12d
    rax = t100;

    // 0x14160dcd1: shr eax, 2
    rax = t101;

    // 0x14160dcd4: mov ebx, r12d
    rbx = t102;

    // 0x14160dcd7: shr ebx, 9
    rbx = t103;

    // 0x14160dcda: xor ebx, eax
    rbx = t104;

    // 0x14160dcdc: xor ecx, ebx
    rcx = t105;

    // 0x14160dcde: mov ebx, dword ptr [rbp - 0x28]
    rbx = t35;

    // 0x14160dce1: xor ebx, ecx
    rbx = t106;

    // 0x14160dce3: xor ebx, dword ptr [rbp - 0x18]
    rbx = t107;

    // 0x14160dce6: xor r13b, sil
    r13 = t108;

    // 0x14160dce9: xor r13b, dl
    r13 = t109;

    // 0x14160dcec: mov eax, r12d
    rax = t110;

    // 0x14160dcef: shr eax, 0x11
    rax = t111;

    // 0x14160dcf2: mov ecx, r12d
    rcx = t112;

    // 0x14160dcf5: shr ecx, 0xa
    rcx = t113;

    // 0x14160dcf8: xor ecx, eax
    rcx = t114;

    // 0x14160dcfa: mov eax, r12d
    rax = t115;

    // 0x14160dcfd: shr eax, 1
    rax = t116;

    // 0x14160dcff: xor eax, dword ptr [rbp - 0x40]
    rax = t117;

    // 0x14160dd02: xor eax, ecx
    rax = t118;

    // 0x14160dd04: xor r14d, eax
    r14 = t119;

    // 0x14160dd07: mov eax, r12d
    rax = t120;

    // 0x14160dd0a: shr eax, 0x1e
    rax = t121;

    // 0x14160dd0d: xor eax, r14d
    rax = t122;

    // 0x14160dd10: mov r9b, byte ptr [rbp - 0x38]
    r9 = t123;

    // 0x14160dd14: xor r13b, r9b
    r13 = t124;

    // 0x14160dd17: movzx ecx, r13b
    rcx = t125;

    // 0x14160dd1b: shl ecx, 6
    rcx = t126;

    // 0x14160dd1e: and eax, 0x3f
    rax = t127;

    // 0x14160dd21: or eax, ecx
    rax = t128;

    // 0x14160dd38: and edi, esi
    rdi = t129;

    // 0x14160dd3a: and r15d, esi
    r15 = t130;

    // 0x14160dd3d: xor r11b, r9b
    r11 = t131;

    // 0x14160dd40: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4190;

    // 0x14160dd50: movzx esi, r11b
    rsi = t132;

    // 0x14160dd54: shl esi, 5
    rsi = t133;

    // 0x14160dd57: and ebx, 0x1f
    rbx = t134;

    // 0x14160dd61: or ebx, esi
    rbx = t135;

    // 0x14160dd65: adc bx, dx
    rbx = t136;

    // 0x14160dd68: sub ebx, eax
    rbx = t137;

    // 0x14160dd6a: shl ebx, 0x13
    rbx = t138;

    // 0x14160dd6d: or ebx, r15d
    rbx = t139;

    // 0x14160dd7a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3065;

    // 0x14160dd7e: mov r15, rdx
    r15 = v5225;

    // 0x14160dd8e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2805;

    // 0x14160ddd2: imul rcx, qword ptr [rbp - 0xa0]
    rcx = t140;

    // 0x14160dddf: mov ebx, ecx
    rbx = t141;

    // 0x14160dde1: and ebx, edx
    rbx = t142;

    // 0x14160dde3: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4124;

    // 0x14160dde7: lea eax, [rdi + rcx]
    rax = t143;

    // 0x14160ddea: and eax, edx
    rax = t144;

    // 0x14160ddec: mov rsi, rdi
    rsi = v5327;

    // 0x14160ddef: mov r8, rdi
    r8 = v5327;

    // 0x14160ddf6: mov r10, rcx
    r10 = v5310;

    // 0x14160ddf9: shr r10, 0x1b
    r10 = t145;

    // 0x14160ddfd: mov r14d, r10d
    r14 = t146;

    // 0x14160de00: and r14d, edx
    r14 = t147;

    // 0x14160de0d: add r10d, esi
    r10 = t148;

    // 0x14160de10: and edx, r10d
    rdx = t149;

    // 0x14160de13: shl r10, 0x1b
    r10 = t150;

    // 0x14160de17: or rax, r10
    rax = t151;

    // 0x14160de1a: mov r10, r8
    r10 = v5342;

    // 0x14160de21: shr rcx, 0x36
    rcx = t152;

    // 0x14160de25: add ecx, r10d
    rcx = t153;

    // 0x14160de3f: add edx, ecx
    rdx = t153;

    // 0x14160de4b: and rbx, rax
    rbx = t154;

    // 0x14160de4e: shl rdx, 0x36
    rdx = t155;

    // 0x14160de52: or rbx, rdx
    rbx = t156;

    // 0x14160de5f: mov rsi, rbx
    rsi = v5523;

    // 0x14160de62: xor rsi, rdx
    rsi = t157;

    // 0x14160de65: imul rsi, rdx
    rsi = t158;

    // 0x14160de69: mov rcx, rsi
    rcx = v5541;

    // 0x14160de6c: shr rcx, 0x3c
    rcx = t159;

    // 0x14160de70: mov rax, rsi
    rax = v5541;

    // 0x14160de73: shr rax, 0x20
    rax = t160;

    // 0x14160de77: shr rax, cl
    rax = t161;

    // 0x14160de7a: xor rax, rsi
    rax = t162;

    // 0x14160de7d: imul rax, rdx
    rax = t163;

    // 0x14160de8b: mov rsi, rbx
    rsi = v5523;

    // 0x14160de8e: xor rsi, rdx
    rsi = t164;

    // 0x14160de91: imul rsi, rdx
    rsi = t165;

    // 0x14160de95: mov rcx, rsi
    rcx = v5592;

    // 0x14160de98: shr rcx, 0x3c
    rcx = t166;

    // 0x14160de9c: mov rdi, rsi
    rdi = v5592;

    // 0x14160de9f: shr rdi, 0x20
    rdi = t167;

    // 0x14160dea3: shr rdi, cl
    rdi = t168;

    // 0x14160dea6: xor rdi, rsi
    rdi = t169;

    // 0x14160dea9: imul rdi, rdx
    rdi = t170;

    // 0x14160dead: xor rax, rdi
    rax = t171;

    // 0x14160deba: xor rdx, rax
    rdx = t172;

    // 0x14160dec7: mov rsi, rbx
    rsi = v5523;

    // 0x14160deca: xor rsi, rax
    rsi = t173;

    // 0x14160decd: imul rsi, rax
    rsi = t174;

    // 0x14160ded1: mov rcx, rsi
    rcx = v5659;

    // 0x14160ded4: shr rcx, 0x3c
    rcx = t175;

    // 0x14160ded8: mov r10, rsi
    r10 = v5659;

    // 0x14160dedb: shr r10, 0x20
    r10 = t176;

    // 0x14160dedf: shr r10, cl
    r10 = t177;

    // 0x14160dee2: xor r10, rsi
    r10 = t178;

    // 0x14160dee5: imul r10, rax
    r10 = t179;

    // 0x14160dee9: xor r10, rdi
    r10 = t180;

    // 0x14160defa: xor rcx, r10
    rcx = t181;

    // 0x14160deff: or rcx, rdx
    rcx = t182;

    // 0x14160df09: sete al
    rax = t183;

    // 0x14160df16: mov rsi, rbx
    rsi = v5523;

    // 0x14160df19: xor rsi, rdx
    rsi = t184;

    // 0x14160df1c: imul rsi, rdx
    rsi = t185;

    // 0x14160df20: mov rcx, rsi
    rcx = v5764;

    // 0x14160df23: shr rcx, 0x3c
    rcx = t186;

    // 0x14160df27: mov r10, rsi
    r10 = v5764;

    // 0x14160df2a: shr r10, 0x20
    r10 = t187;

    // 0x14160df2e: shr r10, cl
    r10 = t188;

    // 0x14160df31: xor r10, rsi
    r10 = t189;

    // 0x14160df34: imul r10, rdx
    r10 = t190;

    // 0x14160df38: xor r10, rdi
    r10 = t191;

    // 0x14160df45: xor rcx, r10
    rcx = t192;

    // 0x14160df55: sete r9b
    r9 = t193;

    // 0x14160df59: and r9d, eax
    r9 = t194;

    // 0x14160dfa8: mov rdx, rdi
    rdx = v5895;

    // 0x14160dfab: xor rdx, rax
    rdx = v5899;

    // 0x14160dfb2: mov rcx, rdx
    rcx = v5910;

    // 0x14160dfb9: mov r8, rdx
    r8 = v5910;

    // 0x14160dfcd: mov r14, rdi
    r14 = v5895;

    // 0x14160dfd0: xor r14, rsi
    r14 = v5939;

    // 0x14160dfd7: mov rcx, r14
    rcx = v5950;

    // 0x14160dfde: mov r15, r14
    r15 = v5950;

    // 0x14160dfef: mov rax, r8
    rax = v5986;

    // 0x14160dff9: imul r12, r9
    r12 = t195;

    // 0x14160dffd: add r12, r10
    r12 = t196;

    // 0x14160e000: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2863;

    // 0x14160e00e: mov r9, rax
    r9 = v5990;

    // 0x14160e03b: mov rdx, rdi
    rdx = v5895;

    // 0x14160e03e: xor rdx, rax
    rdx = v6061;

    // 0x14160e045: mov rcx, rdx
    rcx = v6083;

    // 0x14160e04c: mov rsi, rdx
    rsi = v6083;

    // 0x14160e091: xor rdi, rax
    rdi = v6184;

    // 0x14160e098: mov rcx, rdi
    rcx = v6193;

    // 0x14160e09f: mov rsi, rdi
    rsi = v6193;

    // 0x14160e0e2: add r11, r10
    r11 = v5856;

    // 0x14160e0e5: sub r11, r12
    r11 = v6295;

    // 0x14160e0ec: add r13, r12
    r13 = v6311;

    // 0x14160e0ef: mov r9, qword ptr [rbp - 0x58]
    r9 = v3799;

    // 0x14160e0f7: add r13, r11
    r13 = v6319;

    // 0x14160e10b: mov r13, qword ptr [rbp - 0x30]
    r13 = v2805;

    // 0x14160e143: sub rcx, rdx
    rcx = v6403;

    // 0x14160e15a: add rax, rdx
    rax = v6429;

    // 0x14160e16e: add rcx, rsi
    rcx = v6447;

    // 0x14160e182: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3108;

    // 0x14160e189: mov rdx, r11
    rdx = v6480;

    // 0x14160e18c: xor rdx, rax
    rdx = t197;

    // 0x14160e18f: imul rdx, rax
    rdx = t198;

    // 0x14160e193: mov rcx, rdx
    rcx = v6491;

    // 0x14160e196: shr rcx, 0x3c
    rcx = t199;

    // 0x14160e19a: mov r10, rdx
    r10 = v6491;

    // 0x14160e19d: shr r10, 0x20
    r10 = t200;

    // 0x14160e1a1: shr r10, cl
    r10 = t201;

    // 0x14160e1ae: mov r9, r11
    r9 = v6480;

    // 0x14160e1b1: mov r14, r11
    r14 = v6480;

    // 0x14160e1b4: xor r9, rsi
    r9 = t202;

    // 0x14160e1b7: imul r9, rsi
    r9 = t203;

    // 0x14160e1bb: mov rcx, r9
    rcx = v6533;

    // 0x14160e1be: shr rcx, 0x3c
    rcx = t204;

    // 0x14160e1c2: mov r11, r9
    r11 = v6533;

    // 0x14160e1c5: shr r11, 0x20
    r11 = t205;

    // 0x14160e1c9: shr r11, cl
    r11 = t206;

    // 0x14160e1cc: xor r10, rdx
    r10 = t207;

    // 0x14160e1cf: imul r10, rax
    r10 = t208;

    // 0x14160e1d3: xor r11, r9
    r11 = t209;

    // 0x14160e1d6: imul r11, rsi
    r11 = t210;

    // 0x14160e1e4: mov rsi, r14
    rsi = v6524;

    // 0x14160e1e7: xor rsi, rdx
    rsi = t211;

    // 0x14160e1ea: imul rsi, rdx
    rsi = t212;

    // 0x14160e1ee: mov rcx, rsi
    rcx = v6595;

    // 0x14160e1f1: shr rcx, 0x3c
    rcx = t213;

    // 0x14160e1f5: mov rax, rsi
    rax = v6595;

    // 0x14160e1f8: shr rax, 0x20
    rax = t214;

    // 0x14160e1fc: shr rax, cl
    rax = t215;

    // 0x14160e1ff: xor rax, rsi
    rax = t216;

    // 0x14160e202: imul rax, rdx
    rax = t217;

    // 0x14160e206: xor rax, r10
    rax = t218;

    // 0x14160e213: mov rsi, r14
    rsi = v6524;

    // 0x14160e216: xor rsi, rdx
    rsi = t219;

    // 0x14160e219: imul rsi, rdx
    rsi = t220;

    // 0x14160e21d: mov rcx, rsi
    rcx = v6653;

    // 0x14160e220: shr rcx, 0x3c
    rcx = t221;

    // 0x14160e224: mov r9, rsi
    r9 = v6653;

    // 0x14160e227: shr r9, 0x20
    r9 = t222;

    // 0x14160e22b: shr r9, cl
    r9 = t223;

    // 0x14160e238: xor rcx, rax
    rcx = t224;

    // 0x14160e23b: xor r9, rsi
    r9 = t225;

    // 0x14160e23e: imul r9, rdx
    r9 = t226;

    // 0x14160e242: xor r9, r10
    r9 = t227;

    // 0x14160e24f: xor rdx, r9
    rdx = t228;

    // 0x14160e252: xor r11, r10
    r11 = t229;

    // 0x14160e266: add r9, r11
    r9 = t230;

    // 0x14160e26b: or rdx, rcx
    rdx = t231;

    // 0x14160e26e: sete al
    rax = t232;

    // 0x14160e27b: mov rsi, r14
    rsi = v6524;

    // 0x14160e27e: xor rsi, rdx
    rsi = t233;

    // 0x14160e281: imul rsi, rdx
    rsi = t234;

    // 0x14160e285: mov rcx, rsi
    rcx = v6773;

    // 0x14160e288: shr rcx, 0x3c
    rcx = t235;

    // 0x14160e28c: mov r11, rsi
    r11 = v6773;

    // 0x14160e28f: shr r11, 0x20
    r11 = t236;

    // 0x14160e293: shr r11, cl
    r11 = t237;

    // 0x14160e296: xor r11, rsi
    r11 = t238;

    // 0x14160e299: imul r11, rdx
    r11 = t239;

    // 0x14160e29d: xor r11, r10
    r11 = t240;

    // 0x14160e2b2: sete cl
    rcx = t241;

    // 0x14160e2b5: and ecx, eax
    rcx = t242;

    // 0x14160e2b7: mov r15, rcx
    r15 = v6835;

    // 0x14160e2c8: mov r12, qword ptr [rbp - 0x60]
    r12 = v4124;

    // 0x14160e2cc: mov rsi, r12
    rsi = v6857;

    // 0x14160e2cf: xor rsi, rdx
    rsi = v6855;

    // 0x14160e2d6: mov rcx, rsi
    rcx = v6868;

    // 0x14160e2dd: mov rax, rsi
    rax = v6868;

    // 0x14160e2e4: shr rax, cl
    rax = v6883;

    // 0x14160e2f1: mov r14, r12
    r14 = v6857;

    // 0x14160e2f4: xor r14, r11
    r14 = v6897;

    // 0x14160e2fb: mov rcx, r14
    rcx = v6908;

    // 0x14160e302: mov r10, r14
    r10 = v6908;

    // 0x14160e309: shr r10, cl
    r10 = v6923;

    // 0x14160e31a: imul r9, r15
    r9 = t243;

    // 0x14160e31e: mov r11, r8
    r11 = v6015;

    // 0x14160e331: sub r15, r9
    r15 = t244;

    // 0x14160e370: mov rdx, r12
    rdx = v6857;

    // 0x14160e373: xor rdx, rax
    rdx = v7046;

    // 0x14160e37a: mov rcx, rdx
    rcx = v7057;

    // 0x14160e381: mov rsi, rdx
    rsi = v7057;

    // 0x14160e3c1: mov rdx, r12
    rdx = v6857;

    // 0x14160e3c4: xor rdx, rax
    rdx = v7142;

    // 0x14160e3cb: mov rcx, rdx
    rcx = v7153;

    // 0x14160e3d2: mov rsi, rdx
    rsi = v7153;

    // 0x14160e419: mov rsi, r12
    rsi = v6857;

    // 0x14160e41c: xor rsi, rdx
    rsi = v7254;

    // 0x14160e423: mov rcx, rsi
    rcx = v7265;

    // 0x14160e42a: mov r14, rsi
    r14 = v7265;

    // 0x14160e43e: add r15, r9
    r15 = v6959;

    // 0x14160e441: sub r14, r15
    r14 = t245;

    // 0x14160e44e: add r9, r14
    r9 = t246;

    // 0x14160e461: add r9, r15
    r9 = v7312;

    // 0x14160e46e: xor rbx, rax
    rbx = t247;

    // 0x14160e471: imul rbx, rax
    rbx = t248;

    // 0x14160e475: mov rcx, rbx
    rcx = v7379;

    // 0x14160e478: shr rcx, 0x3c
    rcx = t249;

    // 0x14160e47c: mov rdx, rbx
    rdx = v7379;

    // 0x14160e47f: shr rdx, 0x20
    rdx = t250;

    // 0x14160e483: shr rdx, cl
    rdx = t251;

    // 0x14160e486: xor rdx, rbx
    rdx = t252;

    // 0x14160e489: imul rdx, rax
    rdx = t253;

    // 0x14160e48d: xor rdx, qword ptr [rbp - 0x18]
    rdx = t254;

    // 0x14160e491: sub rdx, r9
    rdx = t255;

    // 0x14160e49e: add rdi, rdx
    rdi = t256;

    // 0x14160e4a1: mov rax, qword ptr [rbp - 0x40]
    rax = v5836;

    // 0x14160e4ba: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5895;

    // 0x14160e4c1: xor rsi, rdx
    rsi = v7468;

    // 0x14160e4c8: mov rcx, rsi
    rcx = v7479;

    // 0x14160e4cf: mov rax, rsi
    rax = v7479;

    // 0x14160e4e3: sub r15, r9
    r15 = t257;

    // 0x14160e4e6: sub r15, rdi
    r15 = v7510;

    // 0x14160e4f4: mov r10, qword ptr [rbp - 0x58]
    r10 = v3799;

    // 0x14160e509: sub rax, r9
    rax = t258;

    // 0x14160e50c: sub rax, rdi
    rax = v7572;

    // 0x14160e50f: sub rax, r15
    rax = v7580;

    // 0x14160e51c: mov r11, qword ptr [rbp - 0x70]
    r11 = v3026;

    // 0x14160e520: mov rsi, r11
    rsi = v7598;

    // 0x14160e523: xor rsi, rdx
    rsi = t259;

    // 0x14160e526: imul rsi, rdx
    rsi = t260;

    // 0x14160e52a: mov rcx, rsi
    rcx = v7609;

    // 0x14160e52d: shr rcx, 0x3c
    rcx = t261;

    // 0x14160e531: mov rbx, rsi
    rbx = v7609;

    // 0x14160e534: shr rbx, 0x20
    rbx = t262;

    // 0x14160e538: shr rbx, cl
    rbx = t263;

    // 0x14160e545: add r8, rax
    r8 = t264;

    // 0x14160e548: xor rbx, rsi
    rbx = t265;

    // 0x14160e54b: imul rbx, rdx
    rbx = t266;

    // 0x14160e559: mov rdx, r11
    rdx = v7598;

    // 0x14160e55c: xor rdx, rax
    rdx = t267;

    // 0x14160e55f: imul rdx, rax
    rdx = t268;

    // 0x14160e563: mov rcx, rdx
    rcx = v7670;

    // 0x14160e566: shr rcx, 0x3c
    rcx = t269;

    // 0x14160e56a: mov rsi, rdx
    rsi = v7670;

    // 0x14160e56d: shr rsi, 0x20
    rsi = t270;

    // 0x14160e571: shr rsi, cl
    rsi = t271;

    // 0x14160e574: xor rsi, rdx
    rsi = t272;

    // 0x14160e577: imul rsi, rax
    rsi = t273;

    // 0x14160e57b: mov rax, qword ptr [rbp - 0x20]
    rax = v6273;

    // 0x14160e58a: xor rsi, rbx
    rsi = t274;

    // 0x14160e59a: sete r13b
    r13 = t275;

    // 0x14160e5ac: mov rdx, r11
    rdx = v7598;

    // 0x14160e5af: xor rdx, rax
    rdx = t276;

    // 0x14160e5b2: imul rdx, rax
    rdx = t277;

    // 0x14160e5b6: mov rcx, rdx
    rcx = v7768;

    // 0x14160e5b9: shr rcx, 0x3c
    rcx = t278;

    // 0x14160e5bd: mov rsi, rdx
    rsi = v7768;

    // 0x14160e5c0: shr rsi, 0x20
    rsi = t279;

    // 0x14160e5c4: shr rsi, cl
    rsi = t280;

    // 0x14160e5c7: xor rsi, rdx
    rsi = t281;

    // 0x14160e5ca: imul rsi, rax
    rsi = t282;

    // 0x14160e5ce: xor rsi, rbx
    rsi = t283;

    // 0x14160e5de: sete r12b
    r12 = t284;

    // 0x14160e5f0: mov rdx, r11
    rdx = v7598;

    // 0x14160e5f3: xor rdx, rax
    rdx = t285;

    // 0x14160e5f6: imul rdx, rax
    rdx = t286;

    // 0x14160e5fa: mov rcx, rdx
    rcx = v7842;

    // 0x14160e5fd: shr rcx, 0x3c
    rcx = t287;

    // 0x14160e601: mov rsi, rdx
    rsi = v7842;

    // 0x14160e604: shr rsi, 0x20
    rsi = t288;

    // 0x14160e608: shr rsi, cl
    rsi = t289;

    // 0x14160e60b: xor rsi, rdx
    rsi = t290;

    // 0x14160e60e: imul rsi, rax
    rsi = t291;

    // 0x14160e612: xor rsi, rbx
    rsi = t292;

    // 0x14160e622: sete r14b
    r14 = t293;

    // 0x14160e634: mov rdx, r11
    rdx = v7598;

    // 0x14160e637: xor rdx, rax
    rdx = t294;

    // 0x14160e63a: imul rdx, rax
    rdx = t295;

    // 0x14160e63e: mov rcx, rdx
    rcx = v7916;

    // 0x14160e641: shr rcx, 0x3c
    rcx = t296;

    // 0x14160e645: mov r10, rdx
    r10 = v7916;

    // 0x14160e648: shr r10, 0x20
    r10 = t297;

    // 0x14160e64c: shr r10, cl
    r10 = t298;

    // 0x14160e656: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5109;

    // 0x14160e65a: mov r11d, dword ptr [rbp - 0x28]
    r11 = t139;

    // 0x14160e662: xor r10, rdx
    r10 = t299;

    // 0x14160e665: imul r10, rax
    r10 = t300;

    // 0x14160e669: xor r10, rbx
    r10 = t301;

    // 0x14160e670: mov rax, r10
    rax = v7969;

    // 0x14160e673: sub rax, r9
    rax = t302;

    // 0x14160e676: sub rax, rdi
    rax = v7989;

    // 0x14160e679: sub rax, r15
    rax = v7997;

    // 0x14160e67c: sub rax, r8
    rax = v8005;

    // 0x14160e689: add rdx, rax
    rdx = t303;

    // 0x14160e68c: add r9, qword ptr [rbp - 0xf0]
    r9 = t304;

    // 0x14160e693: add r9, rdi
    r9 = v8031;

    // 0x14160e696: add r9, r15
    r9 = v8039;

    // 0x14160e699: add r9, r8
    r9 = v8047;

    // 0x14160e69c: and r12b, r13b
    r12 = t305;

    // 0x14160e69f: and r12b, r14b
    r12 = t306;

    // 0x14160e6a2: movzx eax, r12b
    rax = t307;

    // 0x14160e6a9: mov rdi, rax
    rdi = v8081;

    // 0x14160e6b0: mov r11, qword ptr [rbp - 0x30]
    r11 = v2805;

    // 0x14160e6bd: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3736;

    // 0x14160e6d0: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4603;

    // 0x14160e6d7: mov eax, esi
    rax = t308;

    // 0x14160e6d9: shr eax, cl
    rax = t309;

    // 0x14160e6df: add r9, rdx
    r9 = v8055;

    // 0x14160e6e9: xor eax, esi
    rax = t310;

    // 0x14160e6f4: mov ebx, eax
    rbx = t310;

    // 0x14160e6f6: shl ebx, cl
    rbx = t311;

    // 0x14160e6f8: xor ebx, eax
    rbx = t312;

    // 0x14160e704: mov r10, qword ptr [rbp - 0x68]
    r10 = v3013;

    // 0x14160e708: mov rdi, r10
    rdi = v8227;

    // 0x14160e70b: imul rdi, rsi
    rdi = t313;

    // 0x14160e70f: sub rdi, r8
    rdi = v8231;

    // 0x14160e719: mov r9d, ebx
    r9 = t312;

    // 0x14160e71e: shr r9d, cl
    r9 = t314;

    // 0x14160e72a: mov edx, ebx
    rdx = t312;

    // 0x14160e72c: shr edx, cl
    rdx = t315;

    // 0x14160e72e: mov r12, qword ptr [rbp - 0x38]
    r12 = v6835;

    // 0x14160e732: imul rdi, r12
    rdi = t316;

    // 0x14160e736: add rdi, r8
    rdi = v8301;

    // 0x14160e739: xor edx, ebx
    rdx = t317;

    // 0x14160e73b: mov ebx, edx
    rbx = t317;

    // 0x14160e73f: shl ebx, cl
    rbx = t318;

    // 0x14160e741: or ebx, r9d
    rbx = t319;

    // 0x14160e744: mov r9, r11
    r9 = v8101;

    // 0x14160e75d: mov r8d, edx
    r8 = t317;

    // 0x14160e760: shl r8d, cl
    r8 = t320;

    // 0x14160e763: and r8d, eax
    r8 = t321;

    // 0x14160e766: or r8d, ebx
    r8 = t322;

    // 0x14160e771: shr edx, cl
    rdx = t323;

    // 0x14160e778: and edx, eax
    rdx = t324;

    // 0x14160e77a: or edx, r8d
    rdx = t325;

    // 0x14160e77d: mov rax, r10
    rax = v8227;

    // 0x14160e780: sub rax, rdi
    rax = t326;

    // 0x14160e783: mov r14, qword ptr [rbp - 0x98]
    r14 = v6984;

    // 0x14160e7a2: mov r13, r11
    r13 = v8101;

    // 0x14160e7a5: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3065;

    // 0x14160e7b1: sub r15, rdi
    r15 = t327;

    // 0x14160e7b4: sub r15, rax
    r15 = v8497;

    // 0x14160e7b7: mov r9, rax
    r9 = v8456;

    // 0x14160e7c4: add r15, rax
    r15 = t328;

    // 0x14160e7c7: mov rax, qword ptr [rbp - 0x40]
    rax = v7446;

    // 0x14160e7cb: or rax, qword ptr [rbp - 0xc0]
    rax = v7340;

    // 0x14160e7de: add rax, rdi
    rax = v8305;

    // 0x14160e7e1: mov r8, rcx
    r8 = v8482;

    // 0x14160e7e4: sub r8, rdi
    r8 = t329;

    // 0x14160e7e7: lea rcx, [rdi + r9]
    rcx = v8305;

    // 0x14160e7ff: add r8, rdi
    r8 = t330;

    // 0x14160e802: sub r8, r9
    r8 = v8591;

    // 0x14160e80f: imul rdi, rdx
    rdi = t331;

    // 0x14160e813: sub rdi, rax
    rdi = t332;

    // 0x14160e81b: sub r8, rdi
    r8 = v8599;

    // 0x14160e81e: sub r8, r15
    r8 = v8625;

    // 0x14160e82b: add r10, r8
    r10 = t333;

    // 0x14160e82e: imul rdx, rsi
    rdx = t334;

    // 0x14160e832: sub rdx, rax
    rdx = t335;

    // 0x14160e835: add r15, rcx
    r15 = v8569;

    // 0x14160e838: sub rdx, rdi
    rdx = v8655;

    // 0x14160e83b: add r15, rdi
    r15 = v8663;

    // 0x14160e83e: mov r9, qword ptr [rbp - 0x20]
    r9 = v7712;

    // 0x14160e846: sub rdx, r10
    rdx = v8671;

    // 0x14160e849: add r15, r10
    r15 = v8679;

    // 0x14160e84c: mov r10, qword ptr [rbp - 0x10]
    r10 = v8081;

    // 0x14160e854: add r15, rdx
    r15 = v8701;

    // 0x14160e868: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3052;

    // 0x14160e86f: mov rax, r8
    rax = v8736;

    // 0x14160e872: and rax, rdx
    rax = t336;

    // 0x14160e875: add rax, rax
    rax = t337;

    // 0x14160e878: lea rcx, [r8 + rdx]
    rcx = t338;

    // 0x14160e87c: mov rsi, rcx
    rsi = v8755;

    // 0x14160e87f: sub rcx, rax
    rcx = t339;

    // 0x14160e88c: and rsi, r15
    rsi = t340;

    // 0x14160e88f: mov r11, r8
    r11 = v8736;

    // 0x14160e892: shr r11, 0x23
    r11 = t341;

    // 0x14160e896: shr r8, 0x22
    r8 = t342;

    // 0x14160e89a: and r8d, 0xbcb6d36
    r8 = t343;

    // 0x14160e8a1: and rcx, r15
    rcx = t344;

    // 0x14160e8a9: seta bl
    rbx = t345;

    // 0x14160e8ac: or ebx, r8d
    rbx = t346;

    // 0x14160e8b2: adc r11d, 0
    r11 = t347;

    // 0x14160e8b6: sub r11d, ebx
    r11 = t348;

    // 0x14160e8b9: add r11d, 0x15e5b69b
    r11 = t349;

    // 0x14160e8c0: shl r11, 0x23
    r11 = t350;

    // 0x14160e8c4: or r11, rcx
    r11 = t351;

    // 0x14160e8c7: mov rdx, r12
    rdx = v8299;

    // 0x14160e8ca: or rdx, r14
    rdx = v8881;

    // 0x14160e8d4: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3026;

    // 0x14160e8d8: sub rdi, r11
    rdi = t352;

    // 0x14160e8db: imul rdx, rdi
    rdx = t353;

    // 0x14160e8ec: lea rcx, [rdx + r11]
    rcx = t354;

    // 0x14160e8f0: sub rsi, rcx
    rsi = t355;

    // 0x14160e8fd: add rbx, rsi
    rbx = t356;

    // 0x14160e900: mov rax, qword ptr [rbp - 0x28]
    rax = v8527;

    // 0x14160e908: sub rdi, rdx
    rdi = t357;

    // 0x14160e90b: sub rdi, rbx
    rdi = v8950;

    // 0x14160e937: mov rsi, r8
    rsi = v8996;

    // 0x14160e93a: sub rsi, r11
    rsi = t358;

    // 0x14160e93d: sub rsi, rdx
    rsi = t359;

    // 0x14160e940: mov rdx, rdi
    rdx = v8958;

    // 0x14160e943: mov r8, qword ptr [rbp - 0x18]
    r8 = v7555;

    // 0x14160e94b: sub rsi, rdx
    rsi = v9025;

    // 0x14160e94e: sub rsi, rbx
    rsi = v9041;

    // 0x14160e951: add rbx, rcx
    rbx = v8924;

    // 0x14160e954: sub rdi, rdx
    rdi = v8958;

    // 0x14160e957: add rbx, rdx
    rbx = v9057;

    // 0x14160e95e: sub rdi, rsi
    rdi = v9065;

    // 0x14160e961: add rbx, rsi
    rbx = v9073;

    // 0x14160e968: add rbx, rdi
    rbx = v9093;

    // 0x14160e978: mov rdi, qword ptr [rbp - 0x190]
    rdi = v3039;

    // 0x14160e97f: mov rdx, rdi
    rdx = v9122;

    // 0x14160e992: mov rdx, qword ptr [rbp - 0x138]
    rdx = v6150;

    // 0x14160e9bd: or rcx, r10
    rcx = v9179;

    // 0x14160e9c7: imul rsi, rcx
    rsi = v9136;

    // 0x14160e9d2: mov r13, r12
    r13 = v8299;

    // 0x14160e9d5: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3749;

    // 0x14160e9dc: imul r13, rsi
    r13 = t360;

    // 0x14160e9e0: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3594;

    // 0x14160e9e7: sub rcx, r13
    rcx = t361;

    // 0x14160e9ea: add rcx, qword ptr [rbp - 0x60]
    rcx = v9232;

    // 0x14160e9ee: mov r12, qword ptr [rbp - 0x98]
    r12 = v6984;

    // 0x14160e9f5: or rax, r12
    rax = v9248;

    // 0x14160e9fc: or r10, r8
    r10 = v9035;

    // 0x14160e9ff: or r10, r9
    r10 = v8687;

    // 0x14160ea02: sub rsi, r13
    rsi = t362;

    // 0x14160ea05: sub rsi, rax
    rsi = v9275;

    // 0x14160ea0c: add r13, qword ptr [rbp - 0x188]
    r13 = t363;

    // 0x14160ea13: add r13, rax
    r13 = v9295;

    // 0x14160ea16: add r13, rsi
    r13 = v9303;

    // 0x14160ea19: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3736;

    // 0x14160ea20: mov rdx, r8
    rdx = v9319;

    // 0x14160ea23: or rdx, rdi
    rdx = v9122;

    // 0x14160ea26: lea rcx, [r8 + rdi]
    rcx = v9122;

    // 0x14160ea2a: mov rsi, rcx
    rsi = v9330;

    // 0x14160ea30: mov rdx, r8
    rdx = v9319;

    // 0x14160ea60: mov rdx, qword ptr [rbp - 0x148]
    rdx = v6333;

    // 0x14160ea67: mov rsi, qword ptr [rbp - 0x130]
    rsi = v6459;

    // 0x14160ea76: or r8, rcx
    r8 = v9397;

    // 0x14160ea83: mov rsi, qword ptr [rbp - 0x198]
    rsi = v3069;

    // 0x14160ea8a: imul r9, rsi
    r9 = t364;

    // 0x14160ea8e: sub r9, r8
    r9 = v9455;

    // 0x14160ea91: mov rax, r9
    rax = v9459;

    // 0x14160ea94: mov r14, qword ptr [rbp - 0x38]
    r14 = v6835;

    // 0x14160ea98: imul rax, r14
    rax = t365;

    // 0x14160ea9c: add r8, rax
    r8 = v9471;

    // 0x14160ea9f: sub rsi, r8
    rsi = t366;

    // 0x14160eaa2: mov r10, qword ptr [rbp - 0x18]
    r10 = v7555;

    // 0x14160eaa6: or r10, r12
    r10 = v9248;

    // 0x14160eaa9: mov rdi, r12
    rdi = v9248;

    // 0x14160eaac: or r10, qword ptr [rbp - 0x28]
    r10 = v8527;

    // 0x14160eac2: sub rcx, r8
    rcx = t367;

    // 0x14160eac5: sub rcx, rsi
    rcx = v9522;

    // 0x14160ead2: add rdx, rcx
    rdx = t368;

    // 0x14160ead5: add r8, rsi
    r8 = v9475;

    // 0x14160ead8: add rsi, rax
    rsi = v9471;

    // 0x14160eadb: sub r9, rsi
    r9 = t369;

    // 0x14160eae3: add r8, rdx
    r8 = v9548;

    // 0x14160eae6: sub r9, rdx
    r9 = v9564;

    // 0x14160eaee: add r9, r8
    r9 = v9576;

    // 0x14160eaf1: mov r12, r14
    r12 = v9469;

    // 0x14160eaf4: mov rax, qword ptr [rbp - 0x48]
    rax = v3082;

    // 0x14160eb18: add r12, rax
    r12 = v9606;

    // 0x14160eb1b: mov r14, rsi
    r14 = v9614;

    // 0x14160eb1e: sub r14, rax
    r14 = v9632;

    // 0x14160eb21: add r14, qword ptr [rbp - 0x60]
    r14 = v4124;

    // 0x14160eb33: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v5895;

    // 0x14160eb3a: mov rax, rdi
    rax = v9656;

    // 0x14160eb3d: xor rax, r8
    rax = v9654;

    // 0x14160eb44: mov rcx, rax
    rcx = v9667;

    // 0x14160eb4b: mov rdx, rax
    rdx = v9667;

    // 0x14160eb55: add r12, r14
    r12 = v9650;

    // 0x14160eb58: sub rsi, r14
    rsi = v9614;

    // 0x14160eb6c: xor rdi, rax
    rdi = v9723;

    // 0x14160eb73: mov rcx, rdi
    rcx = v9732;

    // 0x14160eb7a: mov r8, rdi
    r8 = v9732;

    // 0x14160eb9b: mov rax, qword ptr [rbp - 0x48]
    rax = v3082;

    // 0x14160ebad: add rcx, rdx
    rcx = v9781;

    // 0x14160ebbe: mov rdx, rax
    rdx = v9788;

    // 0x14160ebcf: add r14, rsi
    r14 = v9704;

    // 0x14160ebd2: mov r8, qword ptr [rbp - 0x28]
    r8 = v8527;

    // 0x14160ebda: add rcx, rsi
    rcx = v9796;

    // 0x14160ebdd: add rax, rsi
    rax = v9704;

    // 0x14160ebe0: sub rsi, r14
    rsi = v9704;

    // 0x14160ebed: add rdx, rsi
    rdx = v9856;

    // 0x14160ebf0: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7555;

    // 0x14160ebf8: sub rcx, r14
    rcx = v9832;

    // 0x14160ebfb: sub rcx, rdx
    rcx = v9872;

    // 0x14160ec0b: add r12, r14
    r12 = v9828;

    // 0x14160ec0e: sub rax, r14
    rax = v9840;

    // 0x14160ec11: add r12, rdx
    r12 = v9868;

    // 0x14160ec14: sub rax, rdx
    rax = v9906;

    // 0x14160ec17: mov r14, qword ptr [rbp - 0x20]
    r14 = v7712;

    // 0x14160ec1f: add r12, rsi
    r12 = v9932;

    // 0x14160ec22: sub rax, rsi
    rax = v9922;

    // 0x14160ec25: add rax, r15
    rax = v9618;

    // 0x14160ec2b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8081;

    // 0x14160ec33: add rax, r12
    rax = v9936;

    // 0x14160ec36: mov rcx, rsi
    rcx = v9967;

    // 0x14160ec39: mov r12, rsi
    r12 = v9967;

    // 0x14160ec3c: or rcx, r14
    rcx = v9930;

    // 0x14160ec3f: or rcx, qword ptr [rbp - 0x38]
    rcx = v6835;

    // 0x14160ec43: or rcx, r10
    rcx = v9992;

    // 0x14160ec46: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v3095;

    // 0x14160ec4d: sub rdx, r11
    rdx = t370;

    // 0x14160ec50: imul rcx, rdx
    rcx = t371;

    // 0x14160ec54: add rcx, r11
    rcx = t372;

    // 0x14160ec57: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2805;

    // 0x14160ec63: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v2833;

    // 0x14160ec6a: or rdx, rsi
    rdx = v10041;

    // 0x14160ec6d: or rdx, rdi
    rdx = v10043;

    // 0x14160ec70: mov r15, rdi
    r15 = v9866;

    // 0x14160ec73: or rdx, r12
    rdx = v10050;

    // 0x14160ec76: or rdx, r14
    rdx = v10059;

    // 0x14160ec79: or rdx, r8
    rdx = v10066;

    // 0x14160ec7c: imul rdx, qword ptr [rbp - 0x1b0]
    rdx = v2994;

    // 0x14160ec8e: add r14, rdx
    r14 = t373;

    // 0x14160ec91: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v2865;

    // 0x14160ec98: mov r12, qword ptr [rbp - 0x50]
    r12 = v3065;

    // 0x14160ec9c: sub rdx, r12
    rdx = t374;

    // 0x14160ec9f: mov r11, qword ptr [rbp - 0x108]
    r11 = v8462;

    // 0x14160eca6: sub rdx, r11
    rdx = t375;

    // 0x14160ecb3: add r10, rdx
    r10 = t376;

    // 0x14160ecb6: mov rdx, qword ptr [rbp - 0x140]
    rdx = v7113;

    // 0x14160ecd1: mov r8, qword ptr [rbp - 0x160]
    r8 = v5813;

    // 0x14160ecd8: or r8, qword ptr [rbp - 0x168]
    r8 = t377;

    // 0x14160ece9: mov rdi, qword ptr [rbp - 0x118]
    rdi = v8163;

    // 0x14160ecf0: lea rdi, [r8 + rdi + 0x44806]
    rdi = t378;

    // 0x14160ecfc: mov r8, qword ptr [rbp - 0x170]
    r8 = v2673;

    // 0x14160ed06: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v8715;

    // 0x14160ed15: mov rdi, qword ptr [rbp - 0x80]
    rdi = v9203;

    // 0x14160ed3d: mov r13, r8
    r13 = v10177;

    // 0x14160ed40: setne al
    rax = t379;

    // 0x14160ed43: or al, sil
    rax = t380;

    // 0x14160ed46: movzx ecx, al
    rcx = t381;

    // 0x14160ed4c: and eax, ecx
    rax = t382;

    // 0x14160ed4e: mov rcx, qword ptr [rbp - 0x110]
    rcx = v8573;

    // 0x14160ed58: or rax, r15
    rax = v10300;

    // 0x14160ed5b: imul rax, r10
    rax = t383;

    // 0x14160ed5f: sub rcx, rax
    rcx = t384;

    // 0x14160ed62: mov rdx, rcx
    rdx = v10328;

    // 0x14160ed6f: add rcx, rdx
    rcx = t385;

    // 0x14160ed72: sub r10, rax
    r10 = t386;

    // 0x14160ed75: add rax, qword ptr [rbp - 0x68]
    rax = t387;

    // 0x14160ed7e: sub r10, rcx
    r10 = v10348;

    // 0x14160ed81: add rax, rcx
    rax = v10356;

    // 0x14160ed8e: add rax, rcx
    rax = t388;

    // 0x14160ed96: add rax, r10
    rax = v10386;

    // 0x14160eda0: mov rax, qword ptr [rbp - 0xa0]
    rax = v3108;

    // 0x14160eda7: sub rax, r12
    rax = t389;

    // 0x14160edaa: sub rax, qword ptr [rbp - 0x100]
    rax = t390;

    // 0x14160edb1: mov rcx, rax
    rcx = v10427;

    // 0x14160edbe: add rax, rcx
    rax = t391;

    // 0x14160edc1: imul rax, qword ptr [rbp - 0x90]
    rax = v10439;

    // 0x14160edc9: add rax, qword ptr [rbp - 0x70]
    rax = t392;

    // 0x14160edd4: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v3134;

    // 0x14160edec: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v3121;

    // 0x14160ee06: mov al, byte ptr [rbp - 2]
    rax = t393;

    // 0x14160ee09: and al, byte ptr [rbp - 1]
    rax = t394;

    // 0x14160ee0c: and al, byte ptr [rbp - 3]
    rax = t395;

    // 0x14160ee0f: movzx eax, al
    rax = t396;

    // 0x14160ee12: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3799;

    // 0x14160ee20: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2863;

    // 0x14160ee42: mov r8, qword ptr [rbp - 0x30]
    r8 = v2805;

    // 0x14160ee51: mov r9, qword ptr [rbp - 0x38]
    r9 = v6835;

    // 0x14160ee55: or eax, r9d
    rax = t242;

    // 0x14160ee58: or eax, ebx
    rax = t242;

    // 0x14160ee5a: or eax, esi
    rax = t242;

    // 0x14160ee5c: mov r15, qword ptr [rbp - 0x40]
    r15 = v7446;

    // 0x14160ee60: or eax, r15d
    rax = t242;

    // 0x14160ee6a: add rdx, rdi
    rdx = v10637;

    // 0x14160ee6d: add rax, qword ptr [rbp - 0x1e0]
    rax = v2948;

    // 0x14160ee96: mov r10, qword ptr [rbp - 0x1d8]
    r10 = v3147;

    // 0x14160ee9d: mov r14, qword ptr [rbp - 0x60]
    r14 = v4124;

    // 0x14160eea1: sub r10, r14
    r10 = v10701;

    // 0x14160eea4: mov rax, qword ptr [rbp - 0x88]
    rax = v8883;

    // 0x14160eeab: imul rax, r10
    rax = t397;

    // 0x14160eeaf: add r14, rax
    r14 = v10715;

    // 0x14160eeb2: mov rdx, rax
    rdx = v10715;

    // 0x14160eeb5: sub rcx, r14
    rcx = t398;

    // 0x14160eec2: add rax, rcx
    rax = t399;

    // 0x14160eeca: add rdx, rax
    rdx = v10727;

    // 0x14160eecd: sub r10, rdx
    r10 = t400;

    // 0x14160eeda: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3052;

    // 0x14160eee1: and rdx, r11
    rdx = t401;

    // 0x14160eee4: add rdx, rdx
    rdx = t402;

    // 0x14160eef1: add rcx, r11
    rcx = t403;

    // 0x14160eef4: mov rsi, rcx
    rsi = v10788;

    // 0x14160eef7: sub rcx, rdx
    rcx = t404;

    // 0x14160eefa: mov rdx, r10
    rdx = v10759;

    // 0x14160eefd: mov r12, qword ptr [rbp - 0x18]
    r12 = v7555;

    // 0x14160ef05: mov rdi, r11
    rdi = v10769;

    // 0x14160ef12: and rdi, rbx
    rdi = t405;

    // 0x14160ef15: and rsi, rbx
    rsi = t406;

    // 0x14160ef18: mov r8, r11
    r8 = v10769;

    // 0x14160ef1b: shr r8, 0x27
    r8 = t407;

    // 0x14160ef1f: shr r11, 0x26
    r11 = t408;

    // 0x14160ef23: and r11d, 0x1c7ec85
    r11 = t409;

    // 0x14160ef2d: adc r8d, 0
    r8 = t410;

    // 0x14160ef31: and rcx, rbx
    rcx = t411;

    // 0x14160ef37: sbb r8d, r11d
    r8 = t412;

    // 0x14160ef3a: add r8d, 0x1e3f642
    r8 = t413;

    // 0x14160ef41: shl r8, 0x27
    r8 = t414;

    // 0x14160ef45: sub rcx, r14
    rcx = t415;

    // 0x14160ef48: add rcx, r8
    rcx = t416;

    // 0x14160ef4b: sub rcx, rdx
    rcx = v10921;

    // 0x14160ef4e: sub rcx, rax
    rcx = v10929;

    // 0x14160ef51: add rax, r14
    rax = v10719;

    // 0x14160ef54: mov rsi, r10
    rsi = v10759;

    // 0x14160ef57: sub rsi, rdx
    rsi = v10953;

    // 0x14160ef5a: add rax, rdx
    rax = v10945;

    // 0x14160ef5d: mov r8, qword ptr [rbp - 0x20]
    r8 = v7712;

    // 0x14160ef65: sub rsi, rcx
    rsi = v10955;

    // 0x14160ef68: add rax, rcx
    rax = v10963;

    // 0x14160ef6b: mov r11, qword ptr [rbp - 0x10]
    r11 = v8081;

    // 0x14160ef73: add rax, rsi
    rax = v10985;

    // 0x14160ef87: mov rcx, qword ptr [rbp - 0x158]
    rcx = v6718;

    // 0x14160ef8e: sub rax, rcx
    rax = t417;

    // 0x14160ef91: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6984;

    // 0x14160ef9c: add rax, rcx
    rax = v11020;

    // 0x14160efa9: sub rcx, rax
    rcx = t418;

    // 0x14160efb0: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7969;

    // 0x14160efb4: sub rdx, rax
    rdx = t419;

    // 0x14160efb7: sub rdx, rcx
    rdx = v11060;

    // 0x14160efba: mov rdi, rdx
    rdi = v11068;

    // 0x14160efc7: add rdx, rdi
    rdx = t420;

    // 0x14160efca: add rax, qword ptr [rbp - 0xf0]
    rax = t421;

    // 0x14160efd1: add rax, rcx
    rax = v11088;

    // 0x14160efde: add rcx, rax
    rcx = t422;

    // 0x14160efe5: add rcx, rdx
    rcx = v11106;

    // 0x14160eff9: mov r10, r9
    r10 = v10605;

    // 0x14160effc: imul rax, r9
    rax = t423;

    // 0x14160f00a: add rcx, rax
    rcx = t424;

    // 0x14160f011: sub rax, rcx
    rax = v11141;

    // 0x14160f01e: add rdx, rax
    rdx = t425;

    // 0x14160f029: sub rax, rdx
    rax = v11159;

    // 0x14160f036: add rdi, rax
    rdi = t426;

    // 0x14160f03d: sub rax, rdi
    rax = v11181;

    // 0x14160f04a: add rsi, rax
    rsi = t427;

    // 0x14160f051: sub rax, rsi
    rax = v11203;

    // 0x14160f054: mov r9, rsi
    r9 = v11221;

    // 0x14160f061: add rsi, rax
    rsi = t428;

    // 0x14160f072: imul r10, r8
    r10 = t429;

    // 0x14160f076: sub rax, rsi
    rax = v11225;

    // 0x14160f079: add rax, r8
    rax = t430;

    // 0x14160f080: add r10, qword ptr [rbp - 0xe8]
    r10 = t431;

    // 0x14160f087: add r10, rcx
    r10 = v11275;

    // 0x14160f08a: add r10, rdx
    r10 = v11283;

    // 0x14160f08d: add r10, rdi
    r10 = v11291;

    // 0x14160f090: add r10, r9
    r10 = v11299;

    // 0x14160f093: add r10, rsi
    r10 = v11307;

    // 0x14160f096: add r10, rax
    r10 = v11315;

    // 0x14160f0a3: add rax, r10
    rax = t432;

    // 0x14160f0a6: add rax, qword ptr [rbp - 0x48]
    rax = t433;

    // 0x14160f0aa: mov r12, r13
    r12 = v10282;

    // 0x14160f0b4: pop rbp
    rbp = v2057;

    // 0x1404535c3: mov rsp, r12
    rsp = v11349;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10190;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9105;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10214;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9311;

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
    r9 = v9596;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9973;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10020;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10086;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10398;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10451;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10999;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11383;

    // 0x14014ff7b: mov rax, rcx
    rax = v11377;

    // 0x14014ff88: mov r10, rsi
    r10 = v11511;

    // 0x14014ff8b: imul r10, r8
    r10 = t434;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11519;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t435;

    // 0x14014ff96: mov rcx, r10
    rcx = v11519;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t436;

    // 0x14014ff9d: shr rbx, cl
    rbx = t437;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11433;

    // 0x14014ffa3: xor rbx, r10
    rbx = t438;

    // 0x14014ffa6: imul rbx, r8
    rbx = t439;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t440;

    // 0x14014ffad: shl rax, 0x30
    rax = t441;

    // 0x14014ffb1: or rax, r9
    rax = t442;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t443;

    // 0x14014ffc9: neg rcx
    rcx = t444;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t445;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t446;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t447;

    // 0x14014fff8: imul rdx, rbx
    rdx = t448;

    // 0x140150003: sub r9, rdx
    r9 = t449;

    // 0x140150006: mov rdx, rax
    rdx = v11575;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t450;
    *(uint8_t*)0x7fff001fee4e = t451;
    *(uint8_t*)0x7fff001fee4d = t452;
    *(uint8_t*)0x7fff001fee4c = t453;
    *(uint8_t*)0x7fff001fee4b = t454;
    *(uint8_t*)0x7fff001fee4a = t455;
    *(uint8_t*)0x7fff001fee49 = t456;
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
    *(uint8_t*)0x7fff001fee77 = t457;
    *(uint8_t*)0x7fff001fee76 = t458;
    *(uint8_t*)0x7fff001fee75 = t459;
    *(uint8_t*)0x7fff001fee74 = t460;
    *(uint8_t*)0x7fff001fee73 = t461;
    *(uint8_t*)0x7fff001fee72 = t462;
    *(uint8_t*)0x7fff001fee71 = t463;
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
    *(uint8_t*)0x7fff001fee97 = t464;
    *(uint8_t*)0x7fff001fee96 = t465;
    *(uint8_t*)0x7fff001fee95 = t466;
    *(uint8_t*)0x7fff001fee94 = t467;
    *(uint8_t*)0x7fff001fee93 = t468;
    *(uint8_t*)0x7fff001fee92 = t469;
    *(uint8_t*)0x7fff001fee91 = t470;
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
    *(uint8_t*)0x7fff001feecf = t471;
    *(uint8_t*)0x7fff001feece = t472;
    *(uint8_t*)0x7fff001feecd = t473;
    *(uint8_t*)0x7fff001feecc = t474;
    *(uint8_t*)0x7fff001feecb = t475;
    *(uint8_t*)0x7fff001feeca = t476;
    *(uint8_t*)0x7fff001feec9 = t477;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t478;
    *(uint8_t*)0x7fff001fee26 = t479;
    *(uint8_t*)0x7fff001fee25 = t480;
    *(uint8_t*)0x7fff001fee24 = t481;
    *(uint8_t*)0x7fff001fee23 = t482;
    *(uint8_t*)0x7fff001fee22 = t483;
    *(uint8_t*)0x7fff001fee21 = t484;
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
    *(uint8_t*)0x7fff001fef2f = t485;
    *(uint8_t*)0x7fff001fef2e = t486;
    *(uint8_t*)0x7fff001fef2d = t487;
    *(uint8_t*)0x7fff001fef2c = t488;
    *(uint8_t*)0x7fff001fef2b = t489;
    *(uint8_t*)0x7fff001fef2a = t490;
    *(uint8_t*)0x7fff001fef29 = t491;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t492;
    *(uint8_t*)0x7fff001fef3e = t493;
    *(uint8_t*)0x7fff001fef3d = t494;
    *(uint8_t*)0x7fff001fef3c = t495;
    *(uint8_t*)0x7fff001fef3b = t496;
    *(uint8_t*)0x7fff001fef3a = t497;
    *(uint8_t*)0x7fff001fef39 = t498;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t499;
    *(uint8_t*)0x7fff001fef46 = t500;
    *(uint8_t*)0x7fff001fef45 = t501;
    *(uint8_t*)0x7fff001fef44 = t502;
    *(uint8_t*)0x7fff001fef43 = t503;
    *(uint8_t*)0x7fff001fef42 = t504;
    *(uint8_t*)0x7fff001fef41 = t505;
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
    *(uint8_t*)0x7fff001fef67 = t506;
    *(uint8_t*)0x7fff001fef66 = t507;
    *(uint8_t*)0x7fff001fef65 = t508;
    *(uint8_t*)0x7fff001fef64 = t509;
    *(uint8_t*)0x7fff001fef63 = t510;
    *(uint8_t*)0x7fff001fef62 = t511;
    *(uint8_t*)0x7fff001fef61 = t512;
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
    *(uint8_t*)0x7fff001fef97 = t513;
    *(uint8_t*)0x7fff001fef96 = t514;
    *(uint8_t*)0x7fff001fef95 = t515;
    *(uint8_t*)0x7fff001fef94 = t516;
    *(uint8_t*)0x7fff001fef93 = t517;
    *(uint8_t*)0x7fff001fef92 = t518;
    *(uint8_t*)0x7fff001fef91 = t519;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t520;
    *(uint8_t*)0x7fff001fef9e = t521;
    *(uint8_t*)0x7fff001fef9d = t522;
    *(uint8_t*)0x7fff001fef9c = t523;
    *(uint8_t*)0x7fff001fef9b = t524;
    *(uint8_t*)0x7fff001fef9a = t525;
    *(uint8_t*)0x7fff001fef99 = t526;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t527;
    *(uint8_t*)0x7fff001fefb6 = t528;
    *(uint8_t*)0x7fff001fefb5 = t529;
    *(uint8_t*)0x7fff001fefb4 = t530;
    *(uint8_t*)0x7fff001fefb3 = t531;
    *(uint8_t*)0x7fff001fefb2 = t532;
    *(uint8_t*)0x7fff001fefb1 = t533;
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

    // 0x1404816a1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a50902: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a50913: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14160d69c: push rbp
    *(uint8_t*)0x7fff001fee37 = t506;
    *(uint8_t*)0x7fff001fee36 = t507;
    *(uint8_t*)0x7fff001fee35 = t508;
    *(uint8_t*)0x7fff001fee34 = t509;
    *(uint8_t*)0x7fff001fee33 = t510;
    *(uint8_t*)0x7fff001fee32 = t511;
    *(uint8_t*)0x7fff001fee31 = t512;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14160d6ab: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xb9;
    *(uint8_t*)0x7fff001fed46 = 0x74;
    *(uint8_t*)0x7fff001fed45 = 0x70;
    *(uint8_t*)0x7fff001fed44 = 0x61;
    *(uint8_t*)0x7fff001fed43 = 0xb1;
    *(uint8_t*)0x7fff001fed42 = 0x2d;
    *(uint8_t*)0x7fff001fed41 = 0x70;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x14160d6d3: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf398069c27424e49;

    // 0x14160d6da: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v2833;

    // 0x14160d6ee: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf398069c27424e4a;

    // 0x14160d734: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0xea;
    *(uint8_t*)0x7fff001fec66 = 0x78;
    *(uint8_t*)0x7fff001fec65 = 0x85;
    *(uint8_t*)0x7fff001fec64 = 0xcc;
    *(uint8_t*)0x7fff001fec63 = 0xb8;
    *(uint8_t*)0x7fff001fec62 = 0x7e;
    *(uint8_t*)0x7fff001fec61 = 0x8a;
    *(uint64_t*)0x7fff001fec60 = v2921;

    // 0x14160d74a: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v2948;

    // 0x14160d755: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v2967;

    // 0x14160d77c: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t534;
    *(uint8_t*)0x7fff001fec86 = t535;
    *(uint8_t*)0x7fff001fec85 = t536;
    *(uint8_t*)0x7fff001fec84 = t537;
    *(uint8_t*)0x7fff001fec83 = t538;
    *(uint8_t*)0x7fff001fec82 = t539;
    *(uint8_t*)0x7fff001fec81 = t540;
    *(uint64_t*)0x7fff001fec80 = v2994;

    // 0x14160d788: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t541;
    *(uint8_t*)0x7fff001fedce = t542;
    *(uint8_t*)0x7fff001fedcd = t543;
    *(uint8_t*)0x7fff001fedcc = t544;
    *(uint8_t*)0x7fff001fedcb = t545;
    *(uint8_t*)0x7fff001fedca = t546;
    *(uint8_t*)0x7fff001fedc9 = t547;
    *(uint64_t*)0x7fff001fedc8 = v3013;

    // 0x14160d791: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t548;
    *(uint8_t*)0x7fff001fedc6 = t549;
    *(uint8_t*)0x7fff001fedc5 = t550;
    *(uint8_t*)0x7fff001fedc4 = t551;
    *(uint8_t*)0x7fff001fedc3 = t552;
    *(uint8_t*)0x7fff001fedc2 = t553;
    *(uint8_t*)0x7fff001fedc1 = t554;
    *(uint64_t*)0x7fff001fedc0 = v3026;

    // 0x14160d79a: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x60;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x4;
    *(uint64_t*)0x7fff001feca0 = v3039;

    // 0x14160d7a9: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t555;
    *(uint8_t*)0x7fff001fed56 = t556;
    *(uint8_t*)0x7fff001fed55 = t557;
    *(uint8_t*)0x7fff001fed54 = t558;
    *(uint8_t*)0x7fff001fed53 = t559;
    *(uint8_t*)0x7fff001fed52 = t560;
    *(uint8_t*)0x7fff001fed51 = t561;
    *(uint64_t*)0x7fff001fed50 = v3052;

    // 0x14160d7c8: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t562;
    *(uint8_t*)0x7fff001fec9e = t563;
    *(uint8_t*)0x7fff001fec9d = t564;
    *(uint8_t*)0x7fff001fec9c = t565;
    *(uint8_t*)0x7fff001fec9b = t566;
    *(uint8_t*)0x7fff001fec9a = t567;
    *(uint8_t*)0x7fff001fec99 = t568;
    *(uint64_t*)0x7fff001fec98 = v3069;

    // 0x14160d7d7: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3082;

    // 0x14160d7e3: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t569;
    *(uint8_t*)0x7fff001fec8e = t570;
    *(uint8_t*)0x7fff001fec8d = t571;
    *(uint8_t*)0x7fff001fec8c = t572;
    *(uint8_t*)0x7fff001fec8b = t573;
    *(uint8_t*)0x7fff001fec8a = t574;
    *(uint8_t*)0x7fff001fec89 = t575;
    *(uint64_t*)0x7fff001fec88 = v3095;

    // 0x14160d7f2: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t576;
    *(uint8_t*)0x7fff001fed96 = t577;
    *(uint8_t*)0x7fff001fed95 = t578;
    *(uint8_t*)0x7fff001fed94 = t579;
    *(uint8_t*)0x7fff001fed93 = t580;
    *(uint8_t*)0x7fff001fed92 = t581;
    *(uint8_t*)0x7fff001fed91 = t582;
    *(uint64_t*)0x7fff001fed90 = v3108;

    // 0x14160d801: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3121;

    // 0x14160d810: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3134;

    // 0x14160d81f: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = t583;
    *(uint8_t*)0x7fff001fec5e = t584;
    *(uint8_t*)0x7fff001fec5d = t585;
    *(uint8_t*)0x7fff001fec5c = t586;
    *(uint8_t*)0x7fff001fec5b = t587;
    *(uint8_t*)0x7fff001fec5a = t588;
    *(uint8_t*)0x7fff001fec59 = t589;
    *(uint64_t*)0x7fff001fec58 = v3147;

    // 0x14160d835: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x6f = 0x0;
    *(uint8_t*)0x6e = 0x0;
    *(uint8_t*)0x6d = 0x0;
    *(uint8_t*)0x6c = 0x0;
    *(uint8_t*)0x6b = 0x0;
    *(uint8_t*)0x6a = 0x0;
    *(uint8_t*)0x69 = 0x0;
    *(uint8_t*)0x68 = 0x0;
    *(uint8_t*)0x67 = 0x0;
    *(uint8_t*)0x66 = 0x0;
    *(uint8_t*)0x65 = 0x0;
    *(uint8_t*)0x64 = 0x0;
    *(uint8_t*)0x63 = 0x0;
    *(uint8_t*)0x62 = 0x0;
    *(uint8_t*)0x61 = 0x0;
    *(uint128_t*)0x60 = 0x0;

    // 0x14160d86e: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x5f = 0x0;
    *(uint8_t*)0x5e = 0x0;
    *(uint8_t*)0x5d = 0x0;
    *(uint8_t*)0x5c = 0x0;
    *(uint8_t*)0x5b = 0x0;
    *(uint8_t*)0x5a = 0x0;
    *(uint8_t*)0x59 = 0x0;
    *(uint8_t*)0x58 = 0x0;
    *(uint8_t*)0x57 = 0x0;
    *(uint8_t*)0x56 = 0x0;
    *(uint8_t*)0x55 = 0x0;
    *(uint8_t*)0x54 = 0x0;
    *(uint8_t*)0x53 = 0x0;
    *(uint8_t*)0x52 = 0x0;
    *(uint8_t*)0x51 = 0x0;
    *(uint128_t*)0x50 = 0x0;

    // 0x14160d89a: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = t590;
    *(uint8_t*)0x7fff001fec96 = t591;
    *(uint8_t*)0x7fff001fec95 = t592;
    *(uint8_t*)0x7fff001fec94 = t593;
    *(uint8_t*)0x7fff001fec93 = t594;
    *(uint8_t*)0x7fff001fec92 = t595;
    *(uint8_t*)0x7fff001fec91 = t596;
    *(uint64_t*)0x7fff001fec90 = v2865;

    // 0x14160d8ae: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x4f = 0x0;
    *(uint8_t*)0x4e = 0x0;
    *(uint8_t*)0x4d = 0x0;
    *(uint8_t*)0x4c = 0x0;
    *(uint8_t*)0x4b = 0x0;
    *(uint8_t*)0x4a = 0x0;
    *(uint8_t*)0x49 = 0x0;
    *(uint8_t*)0x48 = 0x0;
    *(uint8_t*)0x47 = 0x0;
    *(uint8_t*)0x46 = 0x0;
    *(uint8_t*)0x45 = 0x0;
    *(uint8_t*)0x44 = 0x0;
    *(uint8_t*)0x43 = 0x0;
    *(uint8_t*)0x42 = 0x0;
    *(uint8_t*)0x41 = 0x0;
    *(uint128_t*)0x40 = 0x0;

    // 0x14160d8e7: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint8_t*)0x38 = 0x0;
    *(uint8_t*)0x37 = 0x0;
    *(uint8_t*)0x36 = 0x0;
    *(uint8_t*)0x35 = 0x0;
    *(uint8_t*)0x34 = 0x0;
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint128_t*)0x30 = 0x0;

    // 0x14160d920: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x2f = 0x0;
    *(uint8_t*)0x2e = 0x0;
    *(uint8_t*)0x2d = 0x0;
    *(uint8_t*)0x2c = 0x0;
    *(uint8_t*)0x2b = 0x0;
    *(uint8_t*)0x2a = 0x0;
    *(uint8_t*)0x29 = 0x0;
    *(uint8_t*)0x28 = 0x0;
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint128_t*)0x20 = 0x0;

    // 0x14160d95d: movdqu xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint8_t*)0x18 = 0x0;
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint128_t*)0x10 = 0x0;

    // 0x14160d962: movdqu xmmword ptr [rdx + r9], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x14160d995: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xf0;
    *(uint64_t*)0x7fff001feca8 = v3598;

    // 0x14160d9ba: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0xff;
    *(uint8_t*)0x7fff001fecb6 = 0xff;
    *(uint8_t*)0x7fff001fecb5 = 0x80;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0xff;
    *(uint8_t*)0x7fff001fecb2 = 0xe0;
    *(uint8_t*)0x7fff001fecb1 = 0xf;
    *(uint64_t*)0x7fff001fecb0 = v3594;

    // 0x14160d9c5: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint64_t*)0x7fff001ff048 = v3628;

    // 0x14160d9f3: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2863;

    // 0x14160da0e: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3736;

    // 0x14160da18: mov qword ptr [rbp - 0x178], r14
    *(uint8_t*)0x7fff001fecbf = t597;
    *(uint8_t*)0x7fff001fecbe = t598;
    *(uint8_t*)0x7fff001fecbd = t599;
    *(uint8_t*)0x7fff001fecbc = t600;
    *(uint8_t*)0x7fff001fecbb = t601;
    *(uint8_t*)0x7fff001fecba = t602;
    *(uint8_t*)0x7fff001fecb9 = t603;
    *(uint64_t*)0x7fff001fecb8 = v3749;

    // 0x14160da29: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdcdf841b9136ff55;

    // 0x14160da3f: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdcdf841b9136ff56;

    // 0x14160da55: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v3065;

    // 0x14160dab2: cmp rcx, rdi
    *(bytes<0>*)<sym> = v3883;

    // 0x14160dad1: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3067;

    // 0x14160dae8: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x8;
    *(uint8_t*)0x7fff001fee06 = 0xd6;
    *(uint8_t*)0x7fff001fee05 = 0x4d;
    *(uint8_t*)0x7fff001fee04 = 0x4b;
    *(uint8_t*)0x7fff001fee03 = 0x36;
    *(uint8_t*)0x7fff001fee02 = 0xea;
    *(uint8_t*)0x7fff001fee01 = 0xbf;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x14160db2c: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3799;

    // 0x14160db46: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x14160db57: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4124;

    // 0x14160db65: cmp r13, rax
    *(bytes<0>*)<sym> = v4145;

    // 0x14160db74: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v4190;

    // 0x14160db95: xor ecx, eax
    *(bytes<0>*)<sym> = t604;

    // 0x14160db97: mov edx, r9d
    *(bytes<0>*)<sym> = t605;

    // 0x14160db9a: shr edx, 0x1f
    *(bytes<0>*)<sym> = t606;

    // 0x14160dbaa: mov r15d, esi
    *(bytes<0>*)<sym> = t607;

    // 0x14160dbad: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t608;
    *(uint8_t*)0x7fff001fee1e = t609;
    *(uint8_t*)0x7fff001fee1d = t610;
    *(uint8_t*)0x7fff001fee1c = t611;
    *(uint8_t*)0x7fff001fee1b = t612;
    *(uint8_t*)0x7fff001fee1a = t613;
    *(uint8_t*)0x7fff001fee19 = t614;
    *(uint64_t*)0x7fff001fee18 = v4254;

    // 0x14160dbb1: and r15d, r11d
    *(bytes<0>*)<sym> = t615;

    // 0x14160dbb4: xor r15d, edx
    *(bytes<0>*)<sym> = t616;

    // 0x14160dbba: xor r10d, esi
    *(bytes<0>*)<sym> = t617;

    // 0x14160dbbd: and r10d, r11d
    *(bytes<0>*)<sym> = t618;

    // 0x14160dbc0: xor r10d, edx
    *(bytes<0>*)<sym> = t619;

    // 0x14160dbc3: xor edx, ecx
    *(bytes<0>*)<sym> = t620;

    // 0x14160dbc5: mov dword ptr [rbp - 0x28], edx
    *(uint8_t*)0x7fff001fee0b = t621;
    *(uint8_t*)0x7fff001fee0a = t622;
    *(uint8_t*)0x7fff001fee09 = t623;
    *(uint32_t*)0x7fff001fee08 = v4319;

    // 0x14160dbc8: and ecx, r11d
    *(bytes<0>*)<sym> = t624;

    // 0x14160dbcb: xor r15d, ecx
    *(bytes<0>*)<sym> = t625;

    // 0x14160dbce: mov ecx, r9d
    *(bytes<0>*)<sym> = t605;

    // 0x14160dbd1: shr ecx, 0xe
    *(bytes<0>*)<sym> = t626;

    // 0x14160dbd4: mov r14d, r9d
    *(bytes<0>*)<sym> = t605;

    // 0x14160dbd7: shr r14d, 0x17
    *(bytes<0>*)<sym> = t627;

    // 0x14160dbdb: xor r14d, ecx
    *(bytes<0>*)<sym> = t628;

    // 0x14160dbe5: xor r14d, ecx
    *(bytes<0>*)<sym> = t629;

    // 0x14160dbe8: mov edx, ecx
    *(bytes<0>*)<sym> = t630;

    // 0x14160dbef: and edx, ecx
    *(bytes<0>*)<sym> = t631;

    // 0x14160dbf1: xor edx, eax
    *(bytes<0>*)<sym> = t632;

    // 0x14160dbf3: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x14160dc01: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t633;
    *(uint8_t*)0x7fff001fedf6 = t634;
    *(uint8_t*)0x7fff001fedf5 = t635;
    *(uint8_t*)0x7fff001fedf4 = t636;
    *(uint8_t*)0x7fff001fedf3 = t637;
    *(uint8_t*)0x7fff001fedf2 = t638;
    *(uint8_t*)0x7fff001fedf1 = t639;
    *(uint64_t*)0x7fff001fedf0 = v4431;

    // 0x14160dc05: mov eax, r9d
    *(bytes<0>*)<sym> = t605;

    // 0x14160dc08: shr eax, 0x13
    *(bytes<0>*)<sym> = t640;

    // 0x14160dc0b: and eax, ecx
    *(bytes<0>*)<sym> = t641;

    // 0x14160dc0d: xor eax, esi
    *(bytes<0>*)<sym> = t642;

    // 0x14160dc0f: xor edx, eax
    *(bytes<0>*)<sym> = t643;

    // 0x14160dc11: mov esi, r9d
    *(bytes<0>*)<sym> = t605;

    // 0x14160dc14: shr esi, 0xc
    *(bytes<0>*)<sym> = t644;

    // 0x14160dc17: and esi, ecx
    *(bytes<0>*)<sym> = t645;

    // 0x14160dc27: mov ecx, r9d
    *(bytes<0>*)<sym> = t605;

    // 0x14160dc2a: shr ecx, 0x12
    *(bytes<0>*)<sym> = t646;

    // 0x14160dc2d: xor ecx, eax
    *(bytes<0>*)<sym> = t647;

    // 0x14160dc2f: mov ebx, eax
    *(bytes<0>*)<sym> = t648;

    // 0x14160dc31: mov edi, eax
    *(bytes<0>*)<sym> = t648;

    // 0x14160dc33: xor edi, r11d
    *(bytes<0>*)<sym> = t649;

    // 0x14160dc3c: mov ebx, r11d
    *(bytes<0>*)<sym> = t650;

    // 0x14160dc3f: xor ebx, r9d
    *(bytes<0>*)<sym> = t651;

    // 0x14160dc45: add ebx, ebx
    *(bytes<0>*)<sym> = t652;

    // 0x14160dc47: xor ebx, esi
    *(bytes<0>*)<sym> = t653;

    // 0x14160dc49: xor ebx, edx
    *(bytes<0>*)<sym> = t654;

    // 0x14160dc63: mov r9d, r13d
    *(bytes<0>*)<sym> = t655;

    // 0x14160dc66: xor r9d, r12d
    *(bytes<0>*)<sym> = t656;

    // 0x14160dc69: mov eax, r11d
    *(bytes<0>*)<sym> = t657;

    // 0x14160dc6c: xor eax, esi
    *(bytes<0>*)<sym> = t658;

    // 0x14160dc6e: xor eax, r9d
    *(bytes<0>*)<sym> = t659;

    // 0x14160dc71: xor eax, edi
    *(bytes<0>*)<sym> = t660;

    // 0x14160dc73: shl r8d, 9
    *(bytes<0>*)<sym> = t661;

    // 0x14160dc77: xor eax, r8d
    *(bytes<0>*)<sym> = t662;

    // 0x14160dc7a: shl eax, 8
    *(bytes<0>*)<sym> = t663;

    // 0x14160dc7d: and eax, 0x70000
    *(bytes<0>*)<sym> = t664;

    // 0x14160dc82: and ebx, 0xff00
    *(bytes<0>*)<sym> = t665;

    // 0x14160dc88: or r15d, ebx
    *(bytes<0>*)<sym> = t666;

    // 0x14160dc8b: or r15d, eax
    *(bytes<0>*)<sym> = t667;

    // 0x14160dc8e: mov edx, r11d
    *(bytes<0>*)<sym> = t657;

    // 0x14160dc91: xor edx, r12d
    *(bytes<0>*)<sym> = t668;

    // 0x14160dc94: xor edi, edx
    *(bytes<0>*)<sym> = t669;

    // 0x14160dc96: mov eax, r13d
    *(bytes<0>*)<sym> = t655;

    // 0x14160dc99: xor eax, esi
    *(bytes<0>*)<sym> = t670;

    // 0x14160dc9b: xor eax, edi
    *(bytes<0>*)<sym> = t671;

    // 0x14160dc9d: xor eax, r8d
    *(bytes<0>*)<sym> = t672;

    // 0x14160dca0: or r10d, ebx
    *(bytes<0>*)<sym> = t673;

    // 0x14160dca3: shl eax, 8
    *(bytes<0>*)<sym> = t674;

    // 0x14160dca6: and eax, 0x30000
    *(bytes<0>*)<sym> = t675;

    // 0x14160dcab: or r10d, eax
    *(bytes<0>*)<sym> = t676;

    // 0x14160dcc7: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t677;
    *(uint8_t*)0x7fff001fedae = t678;
    *(uint8_t*)0x7fff001fedad = t679;
    *(uint8_t*)0x7fff001fedac = t680;
    *(uint8_t*)0x7fff001fedab = t681;
    *(uint8_t*)0x7fff001fedaa = t682;
    *(uint8_t*)0x7fff001feda9 = t683;
    *(uint64_t*)0x7fff001feda8 = v4603;

    // 0x14160dcce: mov eax, r12d
    *(bytes<0>*)<sym> = t684;

    // 0x14160dcd1: shr eax, 2
    *(bytes<0>*)<sym> = t685;

    // 0x14160dcd4: mov ebx, r12d
    *(bytes<0>*)<sym> = t684;

    // 0x14160dcd7: shr ebx, 9
    *(bytes<0>*)<sym> = t686;

    // 0x14160dcda: xor ebx, eax
    *(bytes<0>*)<sym> = t687;

    // 0x14160dcdc: xor ecx, ebx
    *(bytes<0>*)<sym> = t688;

    // 0x14160dce1: xor ebx, ecx
    *(bytes<0>*)<sym> = t689;

    // 0x14160dce3: xor ebx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t690;

    // 0x14160dcec: mov eax, r12d
    *(bytes<0>*)<sym> = t684;

    // 0x14160dcef: shr eax, 0x11
    *(bytes<0>*)<sym> = t691;

    // 0x14160dcf2: mov ecx, r12d
    *(bytes<0>*)<sym> = t684;

    // 0x14160dcf5: shr ecx, 0xa
    *(bytes<0>*)<sym> = t692;

    // 0x14160dcf8: xor ecx, eax
    *(bytes<0>*)<sym> = t693;

    // 0x14160dcfa: mov eax, r12d
    *(bytes<0>*)<sym> = t684;

    // 0x14160dcfd: shr eax, 1
    *(bytes<0>*)<sym> = t694;

    // 0x14160dcff: xor eax, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t695;

    // 0x14160dd02: xor eax, ecx
    *(bytes<0>*)<sym> = t696;

    // 0x14160dd04: xor r14d, eax
    *(bytes<0>*)<sym> = t697;

    // 0x14160dd07: mov eax, r12d
    *(bytes<0>*)<sym> = t684;

    // 0x14160dd0a: shr eax, 0x1e
    *(bytes<0>*)<sym> = t698;

    // 0x14160dd0d: xor eax, r14d
    *(bytes<0>*)<sym> = t699;

    // 0x14160dd17: movzx ecx, r13b
    *(bytes<0>*)<sym> = t700;
    *(bytes<0>*)<sym> = t701;

    // 0x14160dd1b: shl ecx, 6
    *(bytes<0>*)<sym> = t702;

    // 0x14160dd1e: and eax, 0x3f
    *(bytes<0>*)<sym> = t703;

    // 0x14160dd21: or eax, ecx
    *(bytes<0>*)<sym> = t704;

    // 0x14160dd38: and edi, esi
    *(bytes<0>*)<sym> = t705;

    // 0x14160dd3a: and r15d, esi
    *(bytes<0>*)<sym> = t705;

    // 0x14160dd49: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5109;

    // 0x14160dd50: movzx esi, r11b
    *(bytes<0>*)<sym> = t706;
    *(bytes<0>*)<sym> = t707;

    // 0x14160dd54: shl esi, 5
    *(bytes<0>*)<sym> = t708;

    // 0x14160dd57: and ebx, 0x1f
    *(bytes<0>*)<sym> = t709;

    // 0x14160dd5a: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14160dd61: or ebx, esi
    *(bytes<0>*)<sym> = t710;

    // 0x14160dd63: cmp edi, ecx
    *(bytes<0>*)<sym> = v5084;

    // 0x14160dd68: sub ebx, eax
    *(bytes<0>*)<sym> = t711;

    // 0x14160dd6a: shl ebx, 0x13
    *(bytes<0>*)<sym> = t712;

    // 0x14160dd6d: or ebx, r15d
    *(bytes<0>*)<sym> = t713;

    // 0x14160dd70: mov dword ptr [rbp - 0x28], ebx
    *(uint8_t*)0x7fff001fee0b = t714;
    *(uint8_t*)0x7fff001fee0a = t715;
    *(uint8_t*)0x7fff001fee09 = t716;
    *(uint32_t*)0x7fff001fee08 = v5208;

    // 0x14160dddf: mov ebx, ecx
    *(bytes<0>*)<sym> = t717;

    // 0x14160dde1: and ebx, edx
    *(bytes<0>*)<sym> = t718;

    // 0x14160dde7: lea eax, [rdi + rcx]
    *(bytes<0>*)<sym> = t717;

    // 0x14160ddea: and eax, edx
    *(bytes<0>*)<sym> = t719;

    // 0x14160ddfd: mov r14d, r10d
    *(bytes<0>*)<sym> = t720;

    // 0x14160de00: and r14d, edx
    *(bytes<0>*)<sym> = t721;

    // 0x14160de05: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14160de0d: add r10d, esi
    *(bytes<0>*)<sym> = t720;

    // 0x14160de10: and edx, r10d
    *(bytes<0>*)<sym> = t722;

    // 0x14160de25: add ecx, r10d
    *(bytes<0>*)<sym> = t723;

    // 0x14160de2a: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14160de32: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14160deec: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t724;
    *(uint8_t*)0x7fff001fee1e = t725;
    *(uint8_t*)0x7fff001fee1d = t726;
    *(uint8_t*)0x7fff001fee1c = t727;
    *(uint8_t*)0x7fff001fee1b = t728;
    *(uint8_t*)0x7fff001fee1a = t729;
    *(uint8_t*)0x7fff001fee19 = t730;
    *(uint64_t*)0x7fff001fee18 = v5628;

    // 0x14160df02: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t731;
    *(uint8_t*)0x7fff001fecce = t732;
    *(uint8_t*)0x7fff001feccd = t733;
    *(uint8_t*)0x7fff001feccc = t734;
    *(uint8_t*)0x7fff001feccb = t735;
    *(uint8_t*)0x7fff001fecca = t736;
    *(uint8_t*)0x7fff001fecc9 = t737;
    *(uint64_t*)0x7fff001fecc8 = v5733;

    // 0x14160df48: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t738;
    *(uint8_t*)0x7fff001fecd6 = t739;
    *(uint8_t*)0x7fff001fecd5 = t740;
    *(uint8_t*)0x7fff001fecd4 = t741;
    *(uint8_t*)0x7fff001fecd3 = t742;
    *(uint8_t*)0x7fff001fecd2 = t743;
    *(uint8_t*)0x7fff001fecd1 = t744;
    *(uint64_t*)0x7fff001fecd0 = v5813;

    // 0x14160df59: and r9d, eax
    *(bytes<0>*)<sym> = t745;

    // 0x14160df5c: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t746;
    *(uint8_t*)0x7fff001fedf6 = t747;
    *(uint8_t*)0x7fff001fedf5 = t748;
    *(uint8_t*)0x7fff001fedf4 = t749;
    *(uint8_t*)0x7fff001fedf3 = t750;
    *(uint8_t*)0x7fff001fedf2 = t751;
    *(uint8_t*)0x7fff001fedf1 = t752;
    *(uint64_t*)0x7fff001fedf0 = v5836;

    // 0x14160e020: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v6039;

    // 0x14160e034: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5895;

    // 0x14160e05d: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v6028;

    // 0x14160e073: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0xc6;
    *(uint8_t*)0x7fff001fecfe = 0x8d;
    *(uint8_t*)0x7fff001fecfd = 0x43;
    *(uint8_t*)0x7fff001fecfc = 0x7b;
    *(uint8_t*)0x7fff001fecfb = 0xa4;
    *(uint8_t*)0x7fff001fecfa = 0x30;
    *(uint8_t*)0x7fff001fecf9 = 0x34;
    *(uint64_t*)0x7fff001fecf8 = v6150;

    // 0x14160e080: mov dword ptr [rbp - 0xb4], r14d
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x14160e0c0: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0xd3;
    *(uint8_t*)0x7fff001fed16 = 0x9c;
    *(uint8_t*)0x7fff001fed15 = 0xca;
    *(uint8_t*)0x7fff001fed14 = 0xc8;
    *(uint8_t*)0x7fff001fed13 = 0x29;
    *(uint8_t*)0x7fff001fed12 = 0xa0;
    *(uint8_t*)0x7fff001fed11 = 0xdb;
    *(uint64_t*)0x7fff001fed10 = v6242;

    // 0x14160e0cf: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x14160e0da: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6273;

    // 0x14160e0fa: mov qword ptr [rbp - 0x148], r13
    *(uint8_t*)0x7fff001fecef = 0xa8;
    *(uint8_t*)0x7fff001fecee = 0xbf;
    *(uint8_t*)0x7fff001feced = 0x92;
    *(uint8_t*)0x7fff001fecec = 0xac;
    *(uint8_t*)0x7fff001feceb = 0x3f;
    *(uint8_t*)0x7fff001fecea = 0xc6;
    *(uint8_t*)0x7fff001fece9 = 0x61;
    *(uint64_t*)0x7fff001fece8 = v6333;

    // 0x14160e171: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x14;
    *(uint8_t*)0x7fff001fed01 = 0xff;
    *(uint64_t*)0x7fff001fed00 = v6459;

    // 0x14160e255: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = t753;
    *(uint8_t*)0x7fff001fecde = t754;
    *(uint8_t*)0x7fff001fecdd = t755;
    *(uint8_t*)0x7fff001fecdc = t756;
    *(uint8_t*)0x7fff001fecdb = t757;
    *(uint8_t*)0x7fff001fecda = t758;
    *(uint8_t*)0x7fff001fecd9 = t759;
    *(uint64_t*)0x7fff001fecd8 = v6718;

    // 0x14160e2aa: cmp r11, rcx
    *(bytes<0>*)<sym> = t760;

    // 0x14160e2b5: and ecx, eax
    *(bytes<0>*)<sym> = t761;

    // 0x14160e2ba: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t762;
    *(uint8_t*)0x7fff001fedfe = t763;
    *(uint8_t*)0x7fff001fedfd = t764;
    *(uint8_t*)0x7fff001fedfc = t765;
    *(uint8_t*)0x7fff001fedfb = t766;
    *(uint8_t*)0x7fff001fedfa = t767;
    *(uint8_t*)0x7fff001fedf9 = t768;
    *(uint64_t*)0x7fff001fedf8 = v6835;

    // 0x14160e337: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6984;

    // 0x14160e354: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x44;
    *(uint8_t*)0x7fff001fece6 = 0x63;
    *(uint8_t*)0x7fff001fece5 = 0xe6;
    *(uint8_t*)0x7fff001fece4 = 0x8c;
    *(uint8_t*)0x7fff001fece3 = 0x3a;
    *(uint8_t*)0x7fff001fece2 = 0x81;
    *(uint8_t*)0x7fff001fece1 = 0x68;
    *(uint64_t*)0x7fff001fece0 = v7017;

    // 0x14160e360: mov dword ptr [rbp - 0xac], ecx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x14160e3a4: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x9e;
    *(uint8_t*)0x7fff001fecf6 = 0xe1;
    *(uint8_t*)0x7fff001fecf5 = 0xd4;
    *(uint8_t*)0x7fff001fecf4 = 0xf1;
    *(uint8_t*)0x7fff001fecf3 = 0x66;
    *(uint8_t*)0x7fff001fecf2 = 0xa1;
    *(uint8_t*)0x7fff001fecf1 = 0x5e;
    *(uint64_t*)0x7fff001fecf0 = v7113;

    // 0x14160e3b1: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x14160e3fd: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x69;
    *(uint8_t*)0x7fff001fed0e = 0x66;
    *(uint8_t*)0x7fff001fed0d = 0xa7;
    *(uint8_t*)0x7fff001fed0c = 0x24;
    *(uint8_t*)0x7fff001fed0b = 0xca;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0x83;
    *(uint64_t*)0x7fff001fed08 = v7225;

    // 0x14160e409: mov dword ptr [rbp - 0xa4], ecx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x14160e456: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7340;

    // 0x14160e4a8: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7446;

    // 0x14160e501: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7555;

    // 0x14160e582: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7712;

    // 0x14160e597: cmp rsi, rax
    *(bytes<0>*)<sym> = t769;

    // 0x14160e59e: mov byte ptr [rbp - 3], r13b
    *(uint8_t*)0x7fff001fee2d = t770;
    *(uint8_t*)0x7fff001fee2d = t770;

    // 0x14160e5db: cmp rsi, rax
    *(bytes<0>*)<sym> = t771;

    // 0x14160e5e2: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = t772;
    *(uint8_t*)0x7fff001fee2e = t772;

    // 0x14160e61f: cmp rsi, rax
    *(bytes<0>*)<sym> = t773;

    // 0x14160e626: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = t774;
    *(uint8_t*)0x7fff001fee2f = t774;

    // 0x14160e65e: mov dword ptr [rsi + rcx], r11d
    *(uint8_t*)0x7fff001fec33 = t714;
    *(uint8_t*)0x7fff001fec32 = t715;
    *(uint8_t*)0x7fff001fec31 = t716;
    *(uint8_t*)0x7fff001fec30 = t775;
    *(uint32_t*)0x7fff001fec30 = v5208;

    // 0x14160e66c: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t776;
    *(uint8_t*)0x7fff001fedbe = t777;
    *(uint8_t*)0x7fff001fedbd = t778;
    *(uint8_t*)0x7fff001fedbc = t779;
    *(uint8_t*)0x7fff001fedbb = t780;
    *(uint8_t*)0x7fff001fedba = t781;
    *(uint8_t*)0x7fff001fedb9 = t782;
    *(uint64_t*)0x7fff001fedb8 = v7969;

    // 0x14160e6a2: movzx eax, r12b
    *(bytes<0>*)<sym> = t783;
    *(bytes<0>*)<sym> = t784;

    // 0x14160e6ac: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8081;

    // 0x14160e6d7: mov eax, esi
    *(bytes<0>*)<sym> = t785;

    // 0x14160e6d9: shr eax, cl
    *(bytes<0>*)<sym> = t786;

    // 0x14160e6e2: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t787;
    *(uint8_t*)0x7fff001fed1e = t788;
    *(uint8_t*)0x7fff001fed1d = t789;
    *(uint8_t*)0x7fff001fed1c = t790;
    *(uint8_t*)0x7fff001fed1b = t791;
    *(uint8_t*)0x7fff001fed1a = t792;
    *(uint8_t*)0x7fff001fed19 = t793;
    *(uint64_t*)0x7fff001fed18 = v8163;

    // 0x14160e6e9: xor eax, esi
    *(bytes<0>*)<sym> = t794;

    // 0x14160e6f6: shl ebx, cl
    *(bytes<0>*)<sym> = t795;

    // 0x14160e6f8: xor ebx, eax
    *(bytes<0>*)<sym> = t796;

    // 0x14160e71e: shr r9d, cl
    *(bytes<0>*)<sym> = t797;

    // 0x14160e72c: shr edx, cl
    *(bytes<0>*)<sym> = t798;

    // 0x14160e739: xor edx, ebx
    *(bytes<0>*)<sym> = t799;

    // 0x14160e73f: shl ebx, cl
    *(bytes<0>*)<sym> = t800;

    // 0x14160e741: or ebx, r9d
    *(bytes<0>*)<sym> = t801;

    // 0x14160e760: shl r8d, cl
    *(bytes<0>*)<sym> = t802;

    // 0x14160e763: and r8d, eax
    *(bytes<0>*)<sym> = t803;

    // 0x14160e766: or r8d, ebx
    *(bytes<0>*)<sym> = t804;

    // 0x14160e771: shr edx, cl
    *(bytes<0>*)<sym> = t805;

    // 0x14160e778: and edx, eax
    *(bytes<0>*)<sym> = t806;

    // 0x14160e77a: or edx, r8d
    *(bytes<0>*)<sym> = t807;

    // 0x14160e79b: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x72;
    *(uint8_t*)0x7fff001fed2e = 0x1c;
    *(uint8_t*)0x7fff001fed2d = 0x4e;
    *(uint8_t*)0x7fff001fed2c = 0xe4;
    *(uint8_t*)0x7fff001fed2b = 0xa4;
    *(uint8_t*)0x7fff001fed2a = 0x19;
    *(uint8_t*)0x7fff001fed29 = 0x18;
    *(uint64_t*)0x7fff001fed28 = v8462;

    // 0x14160e7ad: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x72;
    *(uint8_t*)0x7fff001fedce = 0x1c;
    *(uint8_t*)0x7fff001fedcd = 0xce;
    *(uint8_t*)0x7fff001fedcc = 0xe3;
    *(uint8_t*)0x7fff001fedcb = 0xa4;
    *(uint8_t*)0x7fff001fedca = 0x39;
    *(uint8_t*)0x7fff001fedc9 = 0x8;
    *(uint64_t*)0x7fff001fedc8 = v8484;

    // 0x14160e7d2: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8527;

    // 0x14160e7f8: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x9d;
    *(uint8_t*)0x7fff001fed26 = 0x4a;
    *(uint8_t*)0x7fff001fed25 = 0x68;
    *(uint8_t*)0x7fff001fed24 = 0x3e;
    *(uint8_t*)0x7fff001fed23 = 0x4a;
    *(uint8_t*)0x7fff001fed22 = 0x8e;
    *(uint8_t*)0x7fff001fed21 = 0xb9;
    *(uint64_t*)0x7fff001fed20 = v8573;

    // 0x14160e857: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = t808;
    *(uint8_t*)0x7fff001fed3e = t809;
    *(uint8_t*)0x7fff001fed3d = t810;
    *(uint8_t*)0x7fff001fed3c = t811;
    *(uint8_t*)0x7fff001fed3b = t812;
    *(uint8_t*)0x7fff001fed3a = t813;
    *(uint8_t*)0x7fff001fed39 = t814;
    *(uint64_t*)0x7fff001fed38 = v8715;

    // 0x14160e89a: and r8d, 0xbcb6d36
    *(bytes<0>*)<sym> = t815;

    // 0x14160e8a6: cmp rcx, rsi
    *(bytes<0>*)<sym> = t816;

    // 0x14160e8ac: or ebx, r8d
    *(bytes<0>*)<sym> = t817;

    // 0x14160e8af: cmp rsi, rdx
    *(bytes<0>*)<sym> = t818;

    // 0x14160e8b2: adc r11d, 0
    *(bytes<0>*)<sym> = t819;

    // 0x14160e8b6: sub r11d, ebx
    *(bytes<0>*)<sym> = t820;

    // 0x14160e8b9: add r11d, 0x15e5b69b
    *(bytes<0>*)<sym> = t821;

    // 0x14160e8cd: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t822;
    *(uint8_t*)0x7fff001fedae = t823;
    *(uint8_t*)0x7fff001fedad = t824;
    *(uint8_t*)0x7fff001fedac = t825;
    *(uint8_t*)0x7fff001fedab = t766;
    *(uint8_t*)0x7fff001fedaa = t767;
    *(uint8_t*)0x7fff001feda9 = t768;
    *(uint64_t*)0x7fff001feda8 = v8883;

    // 0x14160e91b: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x46;
    *(uint8_t*)0x7fff001fed36 = 0xef;
    *(uint8_t*)0x7fff001fed35 = 0x3c;
    *(uint8_t*)0x7fff001fed34 = 0x9;
    *(uint8_t*)0x7fff001fed33 = 0xdf;
    *(uint8_t*)0x7fff001fed32 = 0xd9;
    *(uint8_t*)0x7fff001fed31 = 0x15;
    *(uint64_t*)0x7fff001fed30 = v8968;

    // 0x14160e933: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x24;
    *(uint8_t*)0x7fff001fedc6 = 0x9;
    *(uint8_t*)0x7fff001fedc5 = 0x8e;
    *(uint8_t*)0x7fff001fedc4 = 0xb5;
    *(uint8_t*)0x7fff001fedc3 = 0xee;
    *(uint8_t*)0x7fff001fedc2 = 0x91;
    *(uint8_t*)0x7fff001fedc1 = 0x77;
    *(uint64_t*)0x7fff001fedc0 = v8996;

    // 0x14160e9c0: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9181;

    // 0x14160e9ce: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x4;
    *(uint64_t*)0x7fff001fedb0 = v9203;

    // 0x14160ea47: cmp rsi, rdx
    *(bytes<0>*)<sym> = v9351;

    // 0x14160ea50: cmp rsi, rcx
    *(bytes<0>*)<sym> = v9351;

    // 0x14160ea6e: mov qword ptr [rax + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9424;

    // 0x14160ecf8: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t826;
    *(uint8_t*)0x7fff001fedee = t827;
    *(uint8_t*)0x7fff001feded = t828;
    *(uint8_t*)0x7fff001fedec = t829;
    *(uint8_t*)0x7fff001fedeb = t830;
    *(uint8_t*)0x7fff001fedea = t831;
    *(uint8_t*)0x7fff001fede9 = t832;
    *(uint64_t*)0x7fff001fede8 = v10164;

    // 0x14160ed03: mov qword ptr [r8], rdi
    *(uint8_t*)0x7fff001fee47 = t826;
    *(uint8_t*)0x7fff001fee46 = t827;
    *(uint8_t*)0x7fff001fee45 = t828;
    *(uint8_t*)0x7fff001fee44 = t829;
    *(uint8_t*)0x7fff001fee43 = t830;
    *(uint8_t*)0x7fff001fee42 = t831;
    *(uint8_t*)0x7fff001fee41 = t832;
    *(uint64_t*)0x7fff001fee40 = v10164;

    // 0x14160ed0d: mov qword ptr [r8 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t833;
    *(uint8_t*)0x7fff001fee4e = t834;
    *(uint8_t*)0x7fff001fee4d = t835;
    *(uint8_t*)0x7fff001fee4c = t836;
    *(uint8_t*)0x7fff001fee4b = t837;
    *(uint8_t*)0x7fff001fee4a = t838;
    *(uint8_t*)0x7fff001fee49 = t839;
    *(uint64_t*)0x7fff001fee48 = v10190;

    // 0x14160ed11: mov qword ptr [r8 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t840;
    *(uint8_t*)0x7fff001fee76 = t841;
    *(uint8_t*)0x7fff001fee75 = t842;
    *(uint8_t*)0x7fff001fee74 = t843;
    *(uint8_t*)0x7fff001fee73 = t844;
    *(uint8_t*)0x7fff001fee72 = t845;
    *(uint8_t*)0x7fff001fee71 = t846;
    *(uint64_t*)0x7fff001fee70 = v9105;

    // 0x14160ed19: mov qword ptr [r8 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v10214;

    // 0x14160ed1d: mov qword ptr [r8 + 0x50], r13
    *(uint8_t*)0x7fff001fee97 = t847;
    *(uint8_t*)0x7fff001fee96 = t848;
    *(uint8_t*)0x7fff001fee95 = t849;
    *(uint8_t*)0x7fff001fee94 = t850;
    *(uint8_t*)0x7fff001fee93 = t851;
    *(uint8_t*)0x7fff001fee92 = t852;
    *(uint8_t*)0x7fff001fee91 = t853;
    *(uint64_t*)0x7fff001fee90 = v9311;

    // 0x14160ed21: mov qword ptr [r8 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t854;
    *(uint8_t*)0x7fff001fef2e = t855;
    *(uint8_t*)0x7fff001fef2d = t856;
    *(uint8_t*)0x7fff001fef2c = t857;
    *(uint8_t*)0x7fff001fef2b = t858;
    *(uint8_t*)0x7fff001fef2a = t859;
    *(uint8_t*)0x7fff001fef29 = t860;
    *(uint64_t*)0x7fff001fef28 = v9596;

    // 0x14160ed28: mov qword ptr [r8 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9973;

    // 0x14160ed2f: mov qword ptr [r8 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t861;
    *(uint8_t*)0x7fff001fef3e = t862;
    *(uint8_t*)0x7fff001fef3d = t863;
    *(uint8_t*)0x7fff001fef3c = t864;
    *(uint8_t*)0x7fff001fef3b = t865;
    *(uint8_t*)0x7fff001fef3a = t866;
    *(uint8_t*)0x7fff001fef39 = t867;
    *(uint64_t*)0x7fff001fef38 = v10020;

    // 0x14160ed36: mov qword ptr [r8 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t868;
    *(uint8_t*)0x7fff001fef66 = t869;
    *(uint8_t*)0x7fff001fef65 = t870;
    *(uint8_t*)0x7fff001fef64 = t871;
    *(uint8_t*)0x7fff001fef63 = t872;
    *(uint8_t*)0x7fff001fef62 = t873;
    *(uint8_t*)0x7fff001fef61 = t874;
    *(uint64_t*)0x7fff001fef60 = v10086;

    // 0x14160ed46: movzx ecx, al
    *(bytes<0>*)<sym> = t875;
    *(bytes<0>*)<sym> = t876;

    // 0x14160ed4c: and eax, ecx
    *(bytes<0>*)<sym> = t877;

    // 0x14160ed99: mov qword ptr [r8 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t878;
    *(uint8_t*)0x7fff001fef96 = t879;
    *(uint8_t*)0x7fff001fef95 = t880;
    *(uint8_t*)0x7fff001fef94 = t881;
    *(uint8_t*)0x7fff001fef93 = t882;
    *(uint8_t*)0x7fff001fef92 = t883;
    *(uint8_t*)0x7fff001fef91 = t884;
    *(uint64_t*)0x7fff001fef90 = v10398;

    // 0x14160edcd: mov qword ptr [r8 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t885;
    *(uint8_t*)0x7fff001fef9e = t886;
    *(uint8_t*)0x7fff001fef9d = t887;
    *(uint8_t*)0x7fff001fef9c = t888;
    *(uint8_t*)0x7fff001fef9b = t889;
    *(uint8_t*)0x7fff001fef9a = t890;
    *(uint8_t*)0x7fff001fef99 = t891;
    *(uint64_t*)0x7fff001fef98 = v10451;

    // 0x14160ee0f: movzx eax, al
    *(bytes<0>*)<sym> = t892;
    *(bytes<0>*)<sym> = t893;

    // 0x14160ee7b: mov qword ptr [r13 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v10662;

    // 0x14160ee82: mov qword ptr [r13 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v10654;

    // 0x14160ef23: and r11d, 0x1c7ec85
    *(bytes<0>*)<sym> = t894;

    // 0x14160ef2a: cmp rsi, rdi
    *(bytes<0>*)<sym> = t895;

    // 0x14160ef2d: adc r8d, 0
    *(bytes<0>*)<sym> = t896;

    // 0x14160ef34: cmp rsi, rcx
    *(bytes<0>*)<sym> = t897;

    // 0x14160ef37: sbb r8d, r11d
    *(bytes<0>*)<sym> = t898;

    // 0x14160ef3a: add r8d, 0x1e3f642
    *(bytes<0>*)<sym> = t899;

    // 0x14160ef76: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t900;
    *(uint8_t*)0x7fff001fefb6 = t901;
    *(uint8_t*)0x7fff001fefb5 = t902;
    *(uint8_t*)0x7fff001fefb4 = t903;
    *(uint8_t*)0x7fff001fefb3 = t904;
    *(uint8_t*)0x7fff001fefb2 = t905;
    *(uint8_t*)0x7fff001fefb1 = t906;
    *(uint64_t*)0x7fff001fefb0 = v10999;

    // 0x14160efe8: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t907;
    *(uint8_t*)0x7fff001fefde = t908;
    *(uint8_t*)0x7fff001fefdd = t909;
    *(uint8_t*)0x7fff001fefdc = t910;
    *(uint8_t*)0x7fff001fefdb = t911;
    *(uint8_t*)0x7fff001fefda = t912;
    *(uint8_t*)0x7fff001fefd9 = t913;
    *(uint64_t*)0x7fff001fefd8 = v11118;

    // 0x1404535c6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x35;
    *(uint64_t*)0x7fff001fee38 = 0x1404535cb;

    // 0x1404535d3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x35;
    *(uint64_t*)0x7fff001feff8 = 0x1404535d7;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t914;
    *(uint8_t*)0x7fff001feff6 = t915;
    *(uint8_t*)0x7fff001feff5 = t916;
    *(uint8_t*)0x7fff001feff4 = t917;
    *(uint8_t*)0x7fff001feff3 = t918;
    *(uint8_t*)0x7fff001feff2 = t919;
    *(uint8_t*)0x7fff001feff1 = t920;
    *(uint64_t*)0x7fff001feff0 = v11389;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t921;
    *(uint8_t*)0x7fff001fefee = t922;
    *(uint8_t*)0x7fff001fefed = t923;
    *(uint8_t*)0x7fff001fefec = t924;
    *(uint8_t*)0x7fff001fefeb = t925;
    *(uint8_t*)0x7fff001fefea = t926;
    *(uint8_t*)0x7fff001fefe9 = t927;
    *(uint64_t*)0x7fff001fefe8 = v11397;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t928;
    *(uint8_t*)0x7fff001fefe6 = t929;
    *(uint8_t*)0x7fff001fefe5 = t930;
    *(uint8_t*)0x7fff001fefe4 = t931;
    *(uint8_t*)0x7fff001fefe3 = t932;
    *(uint8_t*)0x7fff001fefe2 = t933;
    *(uint8_t*)0x7fff001fefe1 = t934;
    *(uint64_t*)0x7fff001fefe0 = v11429;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t935;
    *(uint8_t*)0x7fff001fefde = t936;
    *(uint8_t*)0x7fff001fefdd = t937;
    *(uint8_t*)0x7fff001fefdc = t938;
    *(uint8_t*)0x7fff001fefdb = t939;
    *(uint8_t*)0x7fff001fefda = t940;
    *(uint8_t*)0x7fff001fefd9 = t941;
    *(uint64_t*)0x7fff001fefd8 = v11427;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;
```
