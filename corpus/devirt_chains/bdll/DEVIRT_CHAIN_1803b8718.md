# Devirtualized pseudocode — chain bdll_1803b8718

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b8718` |
| seed | `0xf2bcf35106284bb5` |
| insns_emulated | `3781` |
| expected_insns | `1237` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbde35847adad7ff2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1189 |
| raw mem_writes | 6260 |
| stmts after lifting | 2653 |
| constant-only writes before fold | 1170 |
| constant-only writes after fold  | 1170 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 597 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.23 |

## Final register state (meta.final_regs)

```
   rax = 0x35994c57bb6bd460
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xbde35847adad7ff4
```

## CSE common sub-expressions

```
    t1 = (v3426 ^ v3424)
    t2 = (v3430 * v3424)
    t3 = (v3441 >> 0x3c)
    t4 = (v3450 >> 0x20)
    t5 = (v3452 >> (zext<64>(extract<7:0>(v3443)) & 0x3f))
    t6 = (v3468 ^ v3466)
    t7 = (v3472 * v3466)
    t8 = (v3483 >> 0x3c)
    t9 = (v3494 >> 0x20)
   t10 = (v3496 >> (zext<64>(extract<7:0>(v3485)) & 0x3f))
   t11 = (v3459 ^ v3437)
   t12 = (v3510 * v3424)
   t13 = (v3503 ^ v3479)
   t14 = (v3521 * v3466)
   t15 = (v3528 ^ v3517)
   t16 = (v3539 ^ v3532)
   t17 = (v3550 ^ v3548)
   t18 = (v3565 * v3548)
   t19 = (v3576 >> 0x3c)
   t20 = (v3585 >> 0x20)
   t21 = (v3587 >> (zext<64>(extract<7:0>(v3578)) & 0x3f))
   t22 = (v3594 ^ v3572)
   t23 = (v3601 * v3548)
   t24 = (v3608 ^ v3517)
   t25 = (v3630 ^ v3612)
   t26 = (v3632 | v3541)
   t27 = concat(0x0, ((v3686 == 1) ? 0x1 : 0x0))
   t28 = (v3552 ^ v3690)
   t29 = (v3692 * v3690)
   t30 = (v3703 >> 0x3c)
   t31 = (v3712 >> 0x20)
   t32 = (v3714 >> (zext<64>(extract<7:0>(v3705)) & 0x3f))
   t33 = (v3721 ^ v3699)
   t34 = (v3728 * v3690)
   t35 = (v3735 ^ v3517)
   t36 = concat(0x0, ((v3754 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3762)
   t38 = (v3781 * v3763)
   t39 = (v3783 + v2234)
   t40 = zext<?>(v4162)
   t41 = zext<?>(v4356)
   t42 = (v4512 & v4508)
   t43 = (0x108 + v4510)
   t44 = (v4521 & v4508)
   t45 = (v4530 >> 0x22)
   t46 = zext<?>(v4549)
   t47 = zext<?>(v4552)
   t48 = (v4553 << 0x22)
   t49 = (v4561 | v4523)
   t50 = (v4568 - v4498)
   t51 = (v4591 & v4593)
   t52 = (0x1a8 + v4589)
   t53 = (v4602 & v4593)
   t54 = (v4611 >> 0x23)
   t55 = zext<?>(v4628)
   t56 = (v4629 << 0x23)
   t57 = (v4604 - v4506)
   t58 = (v4644 + v4637)
   t59 = (v4532 + v4713)
   t60 = (v4715 & v4508)
   t61 = zext<?>(v4732)
   t62 = (v4733 << 0x22)
   t63 = (v4750 ^ v4748)
   t64 = (v4752 * v4748)
   t65 = (v4763 >> 0x3c)
   t66 = (v4772 >> 0x20)
   t67 = (v4774 >> (zext<64>(extract<7:0>(v4765)) & 0x3f))
   t68 = (v4741 | v4717)
   t69 = (v4781 ^ v4759)
   t70 = (v4795 * v4748)
   t71 = (v4808 ^ v4806)
   t72 = (v4810 * v4806)
   t73 = (v4821 >> 0x3c)
   t74 = (v4830 >> 0x20)
   t75 = (v4832 >> (zext<64>(extract<7:0>(v4823)) & 0x3f))
   t76 = (v4839 ^ v4817)
   t77 = (v4846 * v4806)
   t78 = (v4857 - v4788)
   t79 = (v4788 - v4498)
   t80 = (v4802 ^ v4853)
   t81 = concat(0xd8c8a46648e6d6, ((v4892 == 1) ? 0x1 : 0x0))
   t82 = (v4902 ^ v4900)
   t83 = (v4904 * v4900)
   t84 = (v4915 >> 0x3c)
   t85 = (v4924 >> 0x20)
   t86 = (v4926 >> (zext<64>(extract<7:0>(v4917)) & 0x3f))
   t87 = (v4933 ^ v4911)
   t88 = (v4940 * v4900)
   t89 = (v4947 ^ v4853)
   t90 = concat(0x0, ((v4984 == 1) ? 0x1 : 0x0))
   t91 = (v5003 ^ v5001)
   t92 = (v5005 * v5001)
   t93 = (v5016 >> 0x3c)
   t94 = (v5025 >> 0x20)
   t95 = (v5027 >> (zext<64>(extract<7:0>(v5018)) & 0x3f))
   t96 = (v5034 ^ v5012)
   t97 = (v5041 * v5001)
   t98 = zext<?>(v5052)
   t99 = concat(extract<63:8>(v5053), (((v4984 == 1) ? 0x1 : 0x0) & ((v4892 == 1) ? 0x1 : 0x0)))
  t100 = (v5048 ^ v4882)
  t101 = concat(0x0, ((v5077 == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v5104)
  t103 = zext<?>(v5107)
  t104 = (v4859 * v5108)
  t105 = (v5115 + v4867)
  t106 = (v5144 & v5146)
  t107 = (0x1a0 + v5142)
  t108 = (v5155 & v5146)
  t109 = (v5164 >> 0x23)
  t110 = zext<?>(v5183)
  t111 = (v5184 << 0x23)
  t112 = (v5157 - v5199)
  t113 = (v5201 + v5192)
  t114 = (v5232 & v5234)
  t115 = (v5243 + v4589)
  t116 = (v5245 & v5234)
  t117 = (v5260 >> 0x22)
  t118 = zext<?>(v5277)
  t119 = zext<?>(v5280)
  t120 = (v5281 << 0x22)
  t121 = (v5289 | v5253)
  t122 = (v5303 - v5296)
  t123 = (v5296 - v5199)
  t124 = (v5329 >> 0x22)
  t125 = -(v5338)
  t126 = (v5340 & v5234)
  t127 = zext<?>(v5408)
  t128 = zext<?>(v5411)
  t129 = zext<?>(v5428)
  t130 = zext<?>(v5437)
  t131 = zext<?>(v5481)
  t132 = zext<?>(v5489)
  t133 = -(v5497)
  t134 = (v5499 & v5234)
  t135 = (v5514 - v5355)
  t136 = (v5524 & v5234)
  t137 = zext<?>(v5552)
  t138 = zext<?>(v5569)
  t139 = zext<?>(v5578)
  t140 = (v5438 << 0x22)
  t141 = zext<?>(v5614)
  t142 = zext<?>(v5622)
  t143 = (v5632 ^ v5630)
  t144 = (v5634 * v5630)
  t145 = (v5645 >> 0x3c)
  t146 = (v5654 >> 0x20)
  t147 = (v5656 >> (zext<64>(extract<7:0>(v5647)) & 0x3f))
  t148 = concat(extract<63:8>(v5670), (extract<7:0>(v5622) & extract<7:0>(v5489)))
  t149 = concat(extract<63:8>(v5670), ((extract<7:0>(v5622) & extract<7:0>(v5489)) ^ extract<7:0>(v5489)))
  t150 = (v5663 ^ v5641)
  t151 = (v5686 * v5630)
  t152 = (v5699 ^ v5697)
  t153 = (v5701 * v5697)
  t154 = (v5712 >> 0x3c)
  t155 = (v5721 >> 0x20)
  t156 = (v5723 >> (zext<64>(extract<7:0>(v5714)) & 0x3f))
  t157 = (v5730 ^ v5708)
  t158 = (v5737 * v5697)
  t159 = (v5693 ^ v5744)
  t160 = (v5757 ^ v5755)
  t161 = (v5759 * v5755)
  t162 = (v5770 >> 0x3c)
  t163 = (v5779 >> 0x20)
  t164 = (v5781 >> (zext<64>(extract<7:0>(v5772)) & 0x3f))
  t165 = (v5795 ^ v5748)
  t166 = (v5788 ^ v5766)
  t167 = (v5804 * v5755)
  t168 = (v5811 ^ v5744)
  t169 = (v5605 ^ v5822)
  t170 = (v5824 * v5822)
  t171 = (v5835 >> 0x3c)
  t172 = (v5844 >> 0x20)
  t173 = (v5846 >> (zext<64>(extract<7:0>(v5837)) & 0x3f))
  t174 = (v5860 ^ v5815)
  t175 = (v5862 | v5797)
  t176 = (v5853 ^ v5831)
  t177 = (v5876 * v5822)
  t178 = (v5883 ^ v5744)
  t179 = (v5894 ^ v5887)
  t180 = (v5896 | v5869)
  t181 = concat(extract<63:8>(v5670), ~(((extract<7:0>(v5622) & extract<7:0>(v5489)) ^ extract<7:0>(v5489))))
  t182 = concat(extract<63:8>(v5903), ((v5908 == 0) ? 0x1 : 0x0))
  t183 = concat(extract<63:8>(v5903), (((v5908 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5622) & extract<7:0>(v5489)) ^ extract<7:0>(v5489)))))
  t184 = concat(extract<63:8>(v5623), (extract<7:0>(v5622) & (((v5908 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5622) & extract<7:0>(v5489)) ^ extract<7:0>(v5489))))))
  t185 = concat(extract<63:8>(v5623), ((extract<7:0>(v5622) & (((v5908 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5622) & extract<7:0>(v5489)) ^ extract<7:0>(v5489))))) ^ (((v5908 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5622) & extract<7:0>(v5489)) ^ extract<7:0>(v5489))))))
  t186 = zext<?>(v5936)
  t187 = (v5937 | v5108)
  t188 = (v5959 ^ v5957)
  t189 = (v5961 * v5957)
  t190 = (v5972 >> 0x3c)
  t191 = (v5981 >> 0x20)
  t192 = (v5983 >> (zext<64>(extract<7:0>(v5974)) & 0x3f))
  t193 = (v5950 * v5305)
  t194 = (v5997 + v5321)
  t195 = (v5990 ^ v5968)
  t196 = (v6009 * v5957)
  t197 = (v6016 ^ v3517)
  t198 = (v6096 + v6060)
  t199 = (v6098 * v3763)
  t200 = (v6132 - v6106)
  t201 = (v6089 - v6146)
  t202 = (v6162 + v6154)
  t203 = (v6176 ^ v6172)
  t204 = (v6178 * v6172)
  t205 = (v6189 >> 0x3c)
  t206 = (v6198 >> 0x20)
  t207 = (v6200 >> (zext<64>(extract<7:0>(v6191)) & 0x3f))
  t208 = (v6216 ^ v6214)
  t209 = (v6220 * v6214)
  t210 = (v6231 >> 0x3c)
  t211 = (v6240 >> 0x20)
  t212 = (v6242 >> (zext<64>(extract<7:0>(v6233)) & 0x3f))
  t213 = (v6207 ^ v6185)
  t214 = (v6256 * v6172)
  t215 = (v6249 ^ v6227)
  t216 = (v6267 * v6214)
  t217 = (v6274 ^ v6263)
  t218 = (v6324 ^ v6317)
  t219 = concat(0x0, ((v6338 == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v6353)
  t221 = (v6367 ^ v6363)
  t222 = (v6369 * v6363)
  t223 = (v6380 >> 0x3c)
  t224 = (v6389 >> 0x20)
  t225 = (v6391 >> (zext<64>(extract<7:0>(v6382)) & 0x3f))
  t226 = (v6398 ^ v6376)
  t227 = (v6405 * v6363)
  t228 = (v6412 ^ v6263)
  t229 = (v6423 ^ v6416)
  t230 = concat(0x0, ((v6437 == 1) ? 0x1 : 0x0))
  t231 = (v6456 ^ v6454)
  t232 = (v6460 * v6454)
  t233 = (v6471 >> 0x3c)
  t234 = (v6480 >> 0x20)
  t235 = (v6482 >> (zext<64>(extract<7:0>(v6473)) & 0x3f))
  t236 = (v6489 ^ v6467)
  t237 = (v6496 * v6454)
  t238 = concat(extract<63:8>(v6507), (((v6338 == 1) ? 0x1 : 0x0) & ((v6437 == 1) ? 0x1 : 0x0)))
  t239 = (v6503 ^ v6263)
  t240 = (v6532 ^ v6525)
  t241 = concat(0x0, ((v6546 == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v6561)
  t243 = (v6573 ^ v6571)
  t244 = (v6575 * v6571)
  t245 = (v6586 >> 0x3c)
  t246 = (v6595 >> 0x20)
  t247 = (v6597 >> (zext<64>(extract<7:0>(v6588)) & 0x3f))
  t248 = (v6604 ^ v6582)
  t249 = (v6611 * v6571)
  t250 = (v6618 ^ v6263)
  t251 = (v6648 - v6640)
  t252 = (v6658 + v6650)
  t253 = (v6993 ^ v6991)
  t254 = (v6995 * v6991)
  t255 = (v7006 >> 0x3c)
  t256 = (v7015 >> 0x20)
  t257 = (v7017 >> (zext<64>(extract<7:0>(v7008)) & 0x3f))
  t258 = (v7031 - v6640)
  t259 = (v7024 ^ v7002)
  t260 = (v7049 * v6991)
  t261 = (v7056 ^ v4853)
  t262 = (v7127 - v6640)
  t263 = (v7153 + v7145)
  t264 = (v6640 + v3817)
  t265 = (v7187 + v7179)
  t266 = (v6432 | v6333)
  t267 = (v7247 - v7249)
  t268 = (v7240 | v6541)
  t269 = concat(0x2f4520512f7f78, ((v7284 == 0) ? 0x1 : 0x0))
  t270 = concat(0x2f4520512f7f78, (((v7284 == 0) ? 0x1 : 0x0) | 0x1))
  t271 = zext<?>(v7351)
  t272 = zext<?>(v7356)
  t273 = (v7368 & v7370)
  t274 = -(v7379)
  t275 = (v7381 & v7370)
  t276 = (v7396 - v7321)
  t277 = (v7398 & v7370)
  t278 = (v7460 * v7442)
  t279 = (v7462 + v7249)
  t280 = (v7366 >> 0x23)
  t281 = (v7492 >> 0x23)
  t282 = zext<?>(v7509)
  t283 = zext<?>(v7526)
  t284 = zext<?>(v7535)
  t285 = (v7536 << 0x23)
  t286 = (v7406 - v7551)
  t287 = (v7553 + v7544)
  t288 = zext<?>(v7608)
  t289 = (v7613 | v7611)
  t290 = -(v7615)
  t291 = (v7609 + v7622)
  t292 = (v7630 + 0x1ff)
  t293 = (v7609 + v7611)
  t294 = concat(0x0, ((v7657 == 1) ? 0x1 : 0x0))
  t295 = (v7632 & v7665)
  t296 = zext<?>(v7682)
  t297 = (v7683 << 0x22)
  t298 = (v7667 - v7600)
  t299 = (v7698 + v7691)
  t300 = zext<?>(v7718)
  t301 = (v7721 | v7611)
  t302 = (v7611 + v7719)
  t303 = -(v7723)
  t304 = (v7738 + v7719)
  t305 = (v7746 + 0x1ff)
  t306 = concat(0x0, (((~(v7771) & ~(v7775)) == 1) ? 0x1 : 0x0))
  t307 = (v7754 & v7665)
  t308 = zext<?>(v7794)
  t309 = (v7795 << 0x22)
  t310 = (v7779 - v7600)
  t311 = (v7810 + v7803)
  t312 = (v7907 & v7903)
  t313 = (v7909 + v7909)
  t314 = (v7903 + v7249)
  t315 = (v7924 - v7916)
  t316 = (v7949 - v7942)
  t317 = (v7951 * v3763)
  t318 = (v7942 + v7970)
  t319 = -(v7974)
  t320 = (v7996 & v7665)
  t321 = (v7932 & v7665)
  t322 = (v8012 >> 0x22)
  t323 = (v7905 >> 0x21)
  t324 = zext<?>(v8028)
  t325 = (v7934 & v7665)
  t326 = concat(0x0, (((~(v8052) & ~(v8056)) == 1) ? 0x1 : 0x0))
  t327 = zext<?>(v8060)
  t328 = zext<?>(v8104)
  t329 = zext<?>(v8124)
  t330 = zext<?>(v8133)
  t331 = (v8134 << 0x22)
  t332 = (v8036 - v7974)
  t333 = (v8149 + v8142)
  t334 = (v8183 - v8175)
  t335 = (v8229 - v8231)
  t336 = (v5516 + 0x27)
  t337 = (v8245 & v8253)
  t338 = zext<?>(v8276)
  t339 = (v8277 << 0x22)
  t340 = (v8255 - v8303)
  t341 = (v8311 + v8296)
  t342 = (v8272 << 0x22)
  t343 = (v8334 - v8303)
  t344 = (v8336 + v8327)
  t345 = (v7321 >> 0x11)
  t346 = (v8435 - v8461)
  t347 = (v8473 >> 0x11)
  t348 = (v8475 - v8486)
  t349 = (v8506 - v8486)
  t350 = (v8557 - v8555)
  t351 = (v8594 * v8602)
  t352 = -(v8627)
  t353 = (v8629 * v8602)
  t354 = (v8637 + v8627)
  t355 = zext<?>(v8660)
  t356 = extract<63:0>(v4162)
  t357 = -(v8663)
  t358 = extract<63:0>(v8660)
  t359 = -((v8675 + zext<?>(v8669)))
  t360 = zext<?>(v8687)
  t361 = concat(extract<63:8>(v8688), (((v5077 == 1) ? 0x1 : 0x0) & ((v4892 == 1) ? 0x1 : 0x0)))
  t362 = concat(extract<63:8>(v8688), 0x0)
  t363 = zext<?>(v8722)
  t364 = zext<?>(v8743)
  t365 = zext<?>(v8753)
  t366 = extract<127:64>(zext<?>(v8667))
  t367 = (v8870 + v8865)
  t368 = (v8869 + v8663)
  t369 = ((v8874 + v8675) + zext<?>(v8884))
  t370 = (v8922 - v8920)
  t371 = (v8932 + v8924)
  t372 = (v7060 - v8920)
  t373 = (v8964 + v8956)
  t374 = (v8920 + v3817)
  t375 = (v8990 + v8982)
  t376 = (v9023 * v3763)
  t377 = (v9029 + v9025)
  t378 = (v9051 + v9043)
  t379 = (v9073 + v9065)
  t380 = (v9095 + v9087)
  t381 = (v9133 + v7221)
  t382 = (v9149 + v9141)
  t383 = zext<?>(v9245)
  t384 = (v9326 * v9324)
  t385 = (v9332 >> 0x20)
  t386 = (v9341 >> 0x3c)
  t387 = (v9334 >> (zext<64>(extract<7:0>(v9343)) & 0x3f))
  t388 = (v9350 ^ v9328)
  t389 = (v9357 * v9324)
  t390 = (v9364 ^ v9322)
  t391 = (v9375 * v9368)
  t392 = -(v9377)
  t393 = (v9393 * v9368)
  t394 = -(v9395)
  t395 = (v9411 * v9368)
  t396 = -(v9413)
  t397 = (v9429 * v9368)
  t398 = (v9435 ^ v9322)
  t399 = (v9437 ^ v9431)
  t400 = (v9451 * v9368)
  t401 = (v9457 - v9453)
  t402 = extract<63:56>(v2059)
  t403 = extract<55:48>(v2059)
  t404 = extract<47:40>(v2059)
  t405 = extract<39:32>(v2059)
  t406 = extract<31:24>(v2059)
  t407 = extract<23:16>(v2059)
  t408 = extract<15:8>(v2059)
  t409 = extract<63:56>(v2050)
  t410 = extract<55:48>(v2050)
  t411 = extract<47:40>(v2050)
  t412 = extract<39:32>(v2050)
  t413 = extract<31:24>(v2050)
  t414 = extract<23:16>(v2050)
  t415 = extract<15:8>(v2050)
  t416 = extract<63:56>(v2056)
  t417 = extract<55:48>(v2056)
  t418 = extract<47:40>(v2056)
  t419 = extract<39:32>(v2056)
  t420 = extract<31:24>(v2056)
  t421 = extract<23:16>(v2056)
  t422 = extract<15:8>(v2056)
  t423 = extract<63:56>(v2048)
  t424 = extract<55:48>(v2048)
  t425 = extract<47:40>(v2048)
  t426 = extract<39:32>(v2048)
  t427 = extract<31:24>(v2048)
  t428 = extract<23:16>(v2048)
  t429 = extract<15:8>(v2048)
  t430 = extract<63:56>(v2049)
  t431 = extract<55:48>(v2049)
  t432 = extract<47:40>(v2049)
  t433 = extract<39:32>(v2049)
  t434 = extract<31:24>(v2049)
  t435 = extract<23:16>(v2049)
  t436 = extract<15:8>(v2049)
  t437 = extract<63:56>(v2055)
  t438 = extract<55:48>(v2055)
  t439 = extract<47:40>(v2055)
  t440 = extract<39:32>(v2055)
  t441 = extract<31:24>(v2055)
  t442 = extract<23:16>(v2055)
  t443 = extract<15:8>(v2055)
  t444 = extract<63:56>(v2054)
  t445 = extract<55:48>(v2054)
  t446 = extract<47:40>(v2054)
  t447 = extract<39:32>(v2054)
  t448 = extract<31:24>(v2054)
  t449 = extract<23:16>(v2054)
  t450 = extract<15:8>(v2054)
  t451 = extract<63:56>(v2051)
  t452 = extract<55:48>(v2051)
  t453 = extract<47:40>(v2051)
  t454 = extract<39:32>(v2051)
  t455 = extract<31:24>(v2051)
  t456 = extract<23:16>(v2051)
  t457 = extract<15:8>(v2051)
  t458 = extract<63:56>(v2247)
  t459 = extract<55:48>(v2247)
  t460 = extract<47:40>(v2247)
  t461 = extract<39:32>(v2247)
  t462 = extract<31:24>(v2247)
  t463 = extract<23:16>(v2247)
  t464 = extract<15:8>(v2247)
  t465 = extract<63:56>(v2058)
  t466 = extract<55:48>(v2058)
  t467 = extract<47:40>(v2058)
  t468 = extract<39:32>(v2058)
  t469 = extract<31:24>(v2058)
  t470 = extract<23:16>(v2058)
  t471 = extract<15:8>(v2058)
  t472 = extract<63:56>(v2053)
  t473 = extract<55:48>(v2053)
  t474 = extract<47:40>(v2053)
  t475 = extract<39:32>(v2053)
  t476 = extract<31:24>(v2053)
  t477 = extract<23:16>(v2053)
  t478 = extract<15:8>(v2053)
  t479 = extract<63:56>(v2057)
  t480 = extract<55:48>(v2057)
  t481 = extract<47:40>(v2057)
  t482 = extract<39:32>(v2057)
  t483 = extract<31:24>(v2057)
  t484 = extract<23:16>(v2057)
  t485 = extract<15:8>(v2057)
  t486 = extract<63:56>(v3470)
  t487 = extract<55:48>(v3470)
  t488 = extract<47:40>(v3470)
  t489 = extract<39:32>(v3470)
  t490 = extract<31:24>(v3470)
  t491 = extract<23:16>(v3470)
  t492 = extract<15:8>(v3470)
  t493 = extract<63:56>(v3517)
  t494 = extract<55:48>(v3517)
  t495 = extract<47:40>(v3517)
  t496 = extract<39:32>(v3517)
  t497 = extract<31:24>(v3517)
  t498 = extract<23:16>(v3517)
  t499 = extract<15:8>(v3517)
  t500 = (v3739 - v3746)
  t501 = (extract<31:0>(v3760) & extract<31:0>(v3688))
  t502 = extract<63:56>(v3763)
  t503 = extract<55:48>(v3763)
  t504 = extract<47:40>(v3763)
  t505 = extract<39:32>(v3763)
  t506 = extract<31:24>(v3762)
  t507 = extract<23:16>(v3762)
  t508 = extract<15:8>(v3762)
  t509 = extract<63:56>(v3798)
  t510 = extract<55:48>(v3798)
  t511 = extract<47:40>(v3798)
  t512 = extract<39:32>(v3798)
  t513 = extract<31:24>(v3798)
  t514 = extract<23:16>(v3798)
  t515 = extract<15:8>(v3798)
  t516 = extract<63:56>(v3830)
  t517 = extract<55:48>(v3830)
  t518 = extract<47:40>(v3830)
  t519 = extract<39:32>(v3830)
  t520 = extract<31:24>(v3830)
  t521 = extract<23:16>(v3830)
  t522 = extract<15:8>(v3830)
  t523 = extract<63:56>(v3843)
  t524 = extract<55:48>(v3843)
  t525 = extract<47:40>(v3843)
  t526 = extract<39:32>(v3843)
  t527 = extract<31:24>(v3843)
  t528 = extract<23:16>(v3843)
  t529 = extract<15:8>(v3843)
  t530 = extract<63:56>(v3856)
  t531 = extract<55:48>(v3856)
  t532 = extract<47:40>(v3856)
  t533 = extract<39:32>(v3856)
  t534 = extract<31:24>(v3856)
  t535 = extract<23:16>(v3856)
  t536 = extract<15:8>(v3856)
  t537 = extract<63:56>(v3869)
  t538 = extract<55:48>(v3869)
  t539 = extract<47:40>(v3869)
  t540 = extract<39:32>(v3869)
  t541 = extract<31:24>(v3869)
  t542 = extract<23:16>(v3869)
  t543 = extract<15:8>(v3869)
  t544 = extract<63:56>(v3886)
  t545 = extract<55:48>(v3886)
  t546 = extract<47:40>(v3886)
  t547 = extract<39:32>(v3886)
  t548 = extract<31:24>(v3886)
  t549 = extract<23:16>(v3886)
  t550 = extract<15:8>(v3886)
  t551 = extract<63:56>(v3901)
  t552 = extract<55:48>(v3901)
  t553 = extract<47:40>(v3901)
  t554 = extract<39:32>(v3901)
  t555 = extract<31:24>(v3901)
  t556 = extract<23:16>(v3901)
  t557 = extract<15:8>(v3901)
  t558 = extract<63:56>(v3899)
  t559 = extract<55:48>(v3899)
  t560 = extract<47:40>(v3899)
  t561 = extract<39:32>(v3899)
  t562 = extract<31:24>(v3899)
  t563 = extract<23:16>(v3899)
  t564 = extract<15:8>(v3899)
  t565 = extract<63:56>(v3882)
  t566 = extract<55:48>(v3882)
  t567 = extract<47:40>(v3882)
  t568 = extract<39:32>(v3882)
  t569 = extract<31:24>(v3882)
  t570 = extract<23:16>(v3882)
  t571 = extract<15:8>(v3882)
  t572 = concat(0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, v4059, v4060, v4061, v4062, v4063, v4064, v4065, v4066)
  t573 = extract<31:0>(v3882)
  t574 = (v4523 - v4514)
  t575 = extract<31:0>(v4534)
  t576 = (v4549 + zext<?>(v4543))
  t577 = (v4604 - v4595)
  t578 = (extract<31:0>(v4613) + zext<?>(v4622))
  t579 = (v4717 - v4713)
  t580 = (extract<31:0>(v4534) + zext<?>(v4726))
  t581 = (v4875 - v4884)
  t582 = ((v4892 == 1) ? 0x1 : 0x0)
  t583 = extract<63:56>(v4853)
  t584 = extract<55:48>(v4853)
  t585 = extract<47:40>(v4853)
  t586 = extract<39:32>(v4853)
  t587 = extract<31:24>(v4853)
  t588 = extract<23:16>(v4853)
  t589 = extract<15:8>(v4853)
  t590 = (v4951 - v4969)
  t591 = extract<31:0>(v4988)
  t592 = (v5062 - v5069)
  t593 = extract<63:56>(v5079)
  t594 = extract<55:48>(v5079)
  t595 = extract<47:40>(v5079)
  t596 = extract<39:32>(v5079)
  t597 = extract<31:24>(v5079)
  t598 = extract<23:16>(v5079)
  t599 = extract<15:8>(v5079)
  t600 = ((v5077 == 1) ? 0x1 : 0x0)
  t601 = extract<31:0>(v5094)
  t602 = (((v4984 == 1) ? 0x1 : 0x0) & ((v4892 == 1) ? 0x1 : 0x0))
  t603 = zext<?>(v5103)
  t604 = (v5104 & extract<31:0>(v5094))
  t605 = extract<63:56>(v5108)
  t606 = extract<55:48>(v5108)
  t607 = extract<47:40>(v5108)
  t608 = extract<39:32>(v5108)
  t609 = extract<31:24>(v5107)
  t610 = extract<23:16>(v5107)
  t611 = extract<15:8>(v5107)
  t612 = (v5157 - v5148)
  t613 = (extract<31:0>(v5168) + zext<?>(v5177))
  t614 = (v5253 - v5236)
  t615 = extract<31:0>(v5262)
  t616 = ((v5277 + 0xffffffff) + zext<?>(v5271))
  t617 = extract<63:56>(v4589)
  t618 = extract<55:48>(v4589)
  t619 = extract<47:40>(v4589)
  t620 = extract<39:32>(v4589)
  t621 = extract<31:24>(v4589)
  t622 = extract<23:16>(v4589)
  t623 = extract<15:8>(v4589)
  t624 = extract<63:56>(v5166)
  t625 = extract<55:48>(v5166)
  t626 = extract<47:40>(v5166)
  t627 = extract<39:32>(v5166)
  t628 = extract<31:24>(v5166)
  t629 = extract<23:16>(v5166)
  t630 = extract<15:8>(v5166)
  t631 = -(v5348)
  t632 = (v5408 + zext<?>(v5402))
  t633 = (v5348 - 0x1)
  t634 = ((v5411 + 0xffffffff) + zext<?>(v5422))
  t635 = (v5428 - extract<31:0>(v5331))
  t636 = (v5437 >> 0x1d)
  t637 = (v5481 & 0x1)
  t638 = extract<63:56>(v5526)
  t639 = extract<55:48>(v5526)
  t640 = extract<47:40>(v5526)
  t641 = extract<39:32>(v5526)
  t642 = extract<31:24>(v5526)
  t643 = extract<23:16>(v5526)
  t644 = extract<15:8>(v5526)
  t645 = (v5526 - v5507)
  t646 = (extract<31:0>(v5331) + zext<?>(v5546))
  t647 = (v5507 - 0x1)
  t648 = ((v5552 + 0xffffffff) + zext<?>(v5563))
  t649 = (v5569 - extract<31:0>(v5262))
  t650 = extract<63:56>(v5579)
  t651 = extract<55:48>(v5579)
  t652 = extract<47:40>(v5579)
  t653 = extract<39:32>(v5579)
  t654 = extract<31:24>(v5578)
  t655 = extract<23:16>(v5578)
  t656 = extract<15:8>(v5578)
  t657 = (v5578 >> 0x1d)
  t658 = (v5614 & 0x1)
  t659 = ((extract<7:0>(v5622) & (((v5908 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5622) & extract<7:0>(v5489)) ^ extract<7:0>(v5489))))) ^ (((v5908 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5622) & extract<7:0>(v5489)) ^ extract<7:0>(v5489)))))
  t660 = zext<?>(v5935)
  t661 = extract<63:56>(v5937)
  t662 = extract<55:48>(v5937)
  t663 = extract<47:40>(v5937)
  t664 = extract<39:32>(v5937)
  t665 = extract<31:24>(v5936)
  t666 = extract<23:16>(v5936)
  t667 = extract<15:8>(v5936)
  t668 = extract<63:56>(v6060)
  t669 = extract<55:48>(v6060)
  t670 = extract<47:40>(v6060)
  t671 = extract<39:32>(v6060)
  t672 = extract<31:24>(v6060)
  t673 = extract<23:16>(v6060)
  t674 = extract<15:8>(v6060)
  t675 = extract<63:56>(v6333)
  t676 = extract<55:48>(v6333)
  t677 = extract<47:40>(v6333)
  t678 = extract<39:32>(v6333)
  t679 = extract<31:24>(v6333)
  t680 = extract<23:16>(v6333)
  t681 = extract<15:8>(v6333)
  t682 = extract<31:0>(v6351)
  t683 = ((v6338 == 1) ? 0x1 : 0x0)
  t684 = extract<63:56>(v6541)
  t685 = extract<55:48>(v6541)
  t686 = extract<47:40>(v6541)
  t687 = extract<39:32>(v6541)
  t688 = extract<31:24>(v6541)
  t689 = extract<23:16>(v6541)
  t690 = extract<15:8>(v6541)
  t691 = extract<31:0>(v6559)
  t692 = ((v6546 == 1) ? 0x1 : 0x0)
  t693 = extract<63:56>(v6622)
  t694 = extract<55:48>(v6622)
  t695 = extract<47:40>(v6622)
  t696 = extract<39:32>(v6622)
  t697 = extract<31:24>(v6622)
  t698 = extract<23:16>(v6622)
  t699 = extract<15:8>(v6622)
  t700 = extract<63:56>(v7221)
  t701 = extract<55:48>(v7221)
  t702 = extract<47:40>(v7221)
  t703 = extract<39:32>(v7221)
  t704 = extract<31:24>(v7221)
  t705 = extract<23:16>(v7221)
  t706 = extract<15:8>(v7221)
  t707 = (((v7284 == 0) ? 0x1 : 0x0) | 0x1)
  t708 = zext<?>(v7350)
  t709 = (0x1 & v7351)
  t710 = extract<63:56>(v7442)
  t711 = extract<55:48>(v7442)
  t712 = extract<47:40>(v7442)
  t713 = extract<39:32>(v7442)
  t714 = extract<31:24>(v7356)
  t715 = extract<23:16>(v7356)
  t716 = extract<15:8>(v7356)
  t717 = extract<63:56>(v7466)
  t718 = extract<55:48>(v7466)
  t719 = extract<47:40>(v7466)
  t720 = extract<39:32>(v7466)
  t721 = extract<31:24>(v7466)
  t722 = extract<23:16>(v7466)
  t723 = extract<15:8>(v7466)
  t724 = (v7406 - v7372)
  t725 = (extract<31:0>(v7485) + zext<?>(v7503))
  t726 = (v7389 - 0x1)
  t727 = ((v7509 + 0xffffffff) + zext<?>(v7520))
  t728 = (v7526 - extract<31:0>(v7494))
  t729 = extract<31:0>(v7321)
  t730 = (v7640 - v7611)
  t731 = (v7640 - v7667)
  t732 = (extract<31:0>(v7663) - zext<?>(v7676))
  t733 = extract<31:0>(v4589)
  t734 = (v7719 - v7730)
  t735 = (v7730 - v7779)
  t736 = (extract<31:0>(v7777) - zext<?>(v7788))
  t737 = extract<63:56>(v7951)
  t738 = extract<55:48>(v7951)
  t739 = extract<47:40>(v7951)
  t740 = extract<39:32>(v7951)
  t741 = extract<31:24>(v7951)
  t742 = extract<23:16>(v7951)
  t743 = extract<15:8>(v7951)
  t744 = (extract<31:0>(v8021) & 0xd9a48f2)
  t745 = (v8036 - v8005)
  t746 = (extract<31:0>(v8058) | v8028)
  t747 = (v8005 - v7998)
  t748 = extract<63:56>(v8078)
  t749 = extract<55:48>(v8078)
  t750 = extract<47:40>(v8078)
  t751 = extract<39:32>(v8078)
  t752 = extract<31:24>(v8078)
  t753 = extract<23:16>(v8078)
  t754 = extract<15:8>(v8078)
  t755 = extract<63:56>(v8091)
  t756 = extract<55:48>(v8091)
  t757 = extract<47:40>(v8091)
  t758 = extract<39:32>(v8091)
  t759 = extract<31:24>(v8091)
  t760 = extract<23:16>(v8091)
  t761 = extract<15:8>(v8091)
  t762 = (extract<31:0>(v8014) + zext<?>(v8070))
  t763 = extract<63:56>(v7876)
  t764 = extract<55:48>(v7876)
  t765 = extract<47:40>(v7876)
  t766 = extract<39:32>(v7876)
  t767 = extract<31:24>(v7876)
  t768 = extract<23:16>(v7876)
  t769 = extract<15:8>(v7876)
  t770 = (v8104 - v8060)
  t771 = (v8124 + 0x6cd2479)
  t772 = (v8255 - v8262)
  t773 = (v5578 + zext<?>(v8266))
  t774 = extract<63:56>(v8227)
  t775 = extract<55:48>(v8227)
  t776 = extract<47:40>(v8227)
  t777 = extract<39:32>(v8227)
  t778 = extract<31:24>(v8227)
  t779 = extract<23:16>(v8227)
  t780 = extract<15:8>(v8227)
  t781 = extract<63:56>(v8442)
  t782 = extract<55:48>(v8442)
  t783 = extract<47:40>(v8442)
  t784 = extract<39:32>(v8442)
  t785 = extract<31:24>(v8442)
  t786 = extract<23:16>(v8442)
  t787 = extract<15:8>(v8442)
  t788 = extract<63:56>(v8536)
  t789 = extract<55:48>(v8536)
  t790 = extract<47:40>(v8536)
  t791 = extract<39:32>(v8536)
  t792 = extract<31:24>(v8536)
  t793 = extract<23:16>(v8536)
  t794 = extract<15:8>(v8536)
  t795 = extract<63:56>(v8608)
  t796 = extract<55:48>(v8608)
  t797 = extract<47:40>(v8608)
  t798 = extract<39:32>(v8608)
  t799 = extract<31:24>(v8608)
  t800 = extract<23:16>(v8608)
  t801 = extract<15:8>(v8608)
  t802 = extract<63:56>(v8641)
  t803 = extract<55:48>(v8641)
  t804 = extract<47:40>(v8641)
  t805 = extract<39:32>(v8641)
  t806 = extract<31:24>(v8641)
  t807 = extract<23:16>(v8641)
  t808 = extract<15:8>(v8641)
  t809 = concat(extract<31:0>((v4162 >> 0x60)), extract<31:0>((v4162 >> 0x40)), extract<31:0>((v4162 >> 0x60)), extract<31:0>((v4162 >> 0x40)))
  t810 = extract<31:0>(v8715)
  t811 = (extract<31:0>(v8741) & extract<31:0>(v6559))
  t812 = extract<63:56>(v8890)
  t813 = extract<55:48>(v8890)
  t814 = extract<47:40>(v8890)
  t815 = extract<39:32>(v8890)
  t816 = extract<31:24>(v8890)
  t817 = extract<23:16>(v8890)
  t818 = extract<15:8>(v8890)
  t819 = extract<63:56>(v8882)
  t820 = extract<55:48>(v8882)
  t821 = extract<47:40>(v8882)
  t822 = extract<39:32>(v8882)
  t823 = extract<31:24>(v8882)
  t824 = extract<23:16>(v8882)
  t825 = extract<15:8>(v8882)
  t826 = extract<63:56>(v9004)
  t827 = extract<55:48>(v9004)
  t828 = extract<47:40>(v9004)
  t829 = extract<39:32>(v9004)
  t830 = extract<31:24>(v9004)
  t831 = extract<23:16>(v9004)
  t832 = extract<15:8>(v9004)
  t833 = concat(v8899, v8900, v8901, v8902, v8903, v8904, v8905, v8906, v8910, v8911, v8912, v8913, v8914, v8915, v8916, v8917)
  t834 = extract<63:56>(v9213)
  t835 = extract<55:48>(v9213)
  t836 = extract<47:40>(v9213)
  t837 = extract<39:32>(v9213)
  t838 = extract<31:24>(v9213)
  t839 = extract<23:16>(v9213)
  t840 = extract<15:8>(v9213)
  t841 = extract<63:56>(v9229)
  t842 = extract<55:48>(v9229)
  t843 = extract<47:40>(v9229)
  t844 = extract<39:32>(v9229)
  t845 = extract<31:24>(v9229)
  t846 = extract<23:16>(v9229)
  t847 = extract<15:8>(v9229)
  t848 = extract<63:56>(v9187)
  t849 = extract<55:48>(v9187)
  t850 = extract<47:40>(v9187)
  t851 = extract<39:32>(v9187)
  t852 = extract<31:24>(v9187)
  t853 = extract<23:16>(v9187)
  t854 = extract<15:8>(v9187)
  t855 = extract<63:56>(v9221)
  t856 = extract<55:48>(v9221)
  t857 = extract<47:40>(v9221)
  t858 = extract<39:32>(v9221)
  t859 = extract<31:24>(v9221)
  t860 = extract<23:16>(v9221)
  t861 = extract<15:8>(v9221)
  t862 = extract<7:0>(v9453)
  t863 = (0x2 * extract<7:0>(v9453))
  t864 = (0x3 * extract<7:0>(v9453))
  t865 = (0x4 * extract<7:0>(v9453))
  t866 = (0x5 * extract<7:0>(v9453))
  t867 = (0x6 * extract<7:0>(v9453))
  t868 = (0x7 * extract<7:0>(v9453))
  t869 = (0x8 * extract<7:0>(v9453))
  t870 = (0x9 * extract<7:0>(v9453))
  t871 = (0xa * extract<7:0>(v9453))
  t872 = (0xb * extract<7:0>(v9453))
  t873 = (0xc * extract<7:0>(v9453))
  t874 = (0xd * extract<7:0>(v9453))
  t875 = (0xe * extract<7:0>(v9453))
  t876 = (0xf * extract<7:0>(v9453))
  t877 = (0x10 * extract<7:0>(v9453))
  t878 = (0x11 * extract<7:0>(v9453))
  t879 = (0x12 * extract<7:0>(v9453))
  t880 = (0x13 * extract<7:0>(v9453))
  t881 = (0x14 * extract<7:0>(v9453))
  t882 = (0x15 * extract<7:0>(v9453))
  t883 = (0x16 * extract<7:0>(v9453))
  t884 = (0x17 * extract<7:0>(v9453))
  t885 = (0x18 * extract<7:0>(v9453))
  t886 = (0x19 * extract<7:0>(v9453))
  t887 = (0x1a * extract<7:0>(v9453))
  t888 = (0x1b * extract<7:0>(v9453))
  t889 = (0x1c * extract<7:0>(v9453))
  t890 = (0x1d * extract<7:0>(v9453))
  t891 = (0x1e * extract<7:0>(v9453))
  t892 = (0x1f * extract<7:0>(v9453))
  t893 = (0x20 * extract<7:0>(v9453))
  t894 = (0x21 * extract<7:0>(v9453))
  t895 = (0x22 * extract<7:0>(v9453))
  t896 = (0x23 * extract<7:0>(v9453))
  t897 = (0x24 * extract<7:0>(v9453))
  t898 = (0x25 * extract<7:0>(v9453))
  t899 = (0x26 * extract<7:0>(v9453))
  t900 = (0x27 * extract<7:0>(v9453))
  t901 = (0x28 * extract<7:0>(v9453))
  t902 = (0x29 * extract<7:0>(v9453))
  t903 = (0x2a * extract<7:0>(v9453))
  t904 = (0x2b * extract<7:0>(v9453))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180865865: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807749b4: mov rbp, rsp
    rbp = v2770;

    // 0x1807749cd: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1807749df: mov rcx, rdi
    rcx = v2792;

    // 0x1807749e5: lea r8, [rax + rdi]
    r8 = v2792;

    // 0x1807749ec: mov rsi, rax
    rsi = v2805;

    // 0x1807749ef: mov r10, rax
    r10 = v2805;

    // 0x180774a26: mov r11, r10
    r11 = v2829;

    // 0x180774a29: xor r10, r9
    r10 = v2920;

    // 0x180774a30: mov rcx, r10
    rcx = v2931;

    // 0x180774a37: mov rsi, r10
    rsi = v2931;

    // 0x180774a52: mov r9, r11
    r9 = v2922;

    // 0x180774a55: mov rbx, r11
    rbx = v2922;

    // 0x180774a58: xor r9, r10
    r9 = v2971;

    // 0x180774a5f: mov rcx, r9
    rcx = v2984;

    // 0x180774a66: mov r11, r9
    r11 = v2984;

    // 0x180774a7a: mov r9, rax
    r9 = v3006;

    // 0x180774a87: mov r14, r11
    r14 = v3032;

    // 0x180774ab3: mov r10, rbx
    r10 = v2975;

    // 0x180774ab6: mov rax, rbx
    rax = v2975;

    // 0x180774abd: xor r10, rsi
    r10 = v3083;

    // 0x180774ac4: mov rcx, r10
    rcx = v3107;

    // 0x180774acb: mov rbx, r10
    rbx = v3107;

    // 0x180774adf: mov r13, r14
    r13 = v3043;

    // 0x180774afc: mov r14, rcx
    r14 = v3194;

    // 0x180774b10: mov r10, rax
    r10 = v3087;

    // 0x180774b13: xor r10, rsi
    r10 = v3209;

    // 0x180774b1a: mov rcx, r10
    rcx = v3220;

    // 0x180774b21: mov rbx, r10
    rbx = v3220;

    // 0x180774b64: imul r9, rax
    r9 = v3024;

    // 0x180774b68: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x180774b88: mov rdx, r10
    rdx = v3361;

    // 0x180774bba: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180774bc9: mov rbx, rax
    rbx = v3422;

    // 0x180774bcc: mov rsi, rax
    rsi = v3422;

    // 0x180774bcf: xor rbx, r10
    rbx = t1;

    // 0x180774bd2: imul rbx, r10
    rbx = t2;

    // 0x180774bd6: mov rcx, rbx
    rcx = v3437;

    // 0x180774bd9: shr rcx, 0x3c
    rcx = t3;

    // 0x180774bdd: mov rax, rbx
    rax = v3437;

    // 0x180774be0: shr rax, 0x20
    rax = t4;

    // 0x180774be4: shr rax, cl
    rax = t5;

    // 0x180774bf1: mov r15, rsi
    r15 = v3428;

    // 0x180774bf4: mov r11, rsi
    r11 = v3428;

    // 0x180774bf7: xor r15, r14
    r15 = t6;

    // 0x180774bfa: imul r15, r14
    r15 = t7;

    // 0x180774bfe: mov rcx, r15
    rcx = v3479;

    // 0x180774c01: shr rcx, 0x3c
    rcx = t8;

    // 0x180774c05: mov rsi, r12
    rsi = v2673;

    // 0x180774c08: mov r12, r15
    r12 = v3479;

    // 0x180774c0b: shr r12, 0x20
    r12 = t9;

    // 0x180774c0f: shr r12, cl
    r12 = t10;

    // 0x180774c12: xor rax, rbx
    rax = t11;

    // 0x180774c15: imul rax, r10
    rax = t12;

    // 0x180774c19: xor r12, r15
    r12 = t13;

    // 0x180774c1c: imul r12, r14
    r12 = t14;

    // 0x180774c20: xor r12, rax
    r12 = t15;

    // 0x180774c2d: xor r14, r12
    r14 = t16;

    // 0x180774c3a: mov rbx, r11
    rbx = v3470;

    // 0x180774c3d: mov r12, r11
    r12 = v3470;

    // 0x180774c44: xor rbx, r10
    rbx = t17;

    // 0x180774c47: imul rbx, r10
    rbx = t18;

    // 0x180774c4b: mov rcx, rbx
    rcx = v3572;

    // 0x180774c4e: shr rcx, 0x3c
    rcx = t19;

    // 0x180774c52: mov r15, rbx
    r15 = v3572;

    // 0x180774c55: shr r15, 0x20
    r15 = t20;

    // 0x180774c59: shr r15, cl
    r15 = t21;

    // 0x180774c5c: xor r15, rbx
    r15 = t22;

    // 0x180774c5f: imul r15, r10
    r15 = t23;

    // 0x180774c63: xor r15, rax
    r15 = t24;

    // 0x180774c74: xor rcx, r15
    rcx = t25;

    // 0x180774c84: mov rbx, r11
    rbx = v3648;

    // 0x180774c91: imul rbx, r10
    rbx = v3660;

    // 0x180774c98: or rcx, r14
    rcx = t26;

    // 0x180774c9b: sete r15b
    r15 = t27;

    // 0x180774ca9: xor r12, r14
    r12 = t28;

    // 0x180774cac: imul r12, r14
    r12 = t29;

    // 0x180774cb0: mov rcx, r12
    rcx = v3699;

    // 0x180774cb3: shr rcx, 0x3c
    rcx = t30;

    // 0x180774cb7: mov r13, r12
    r13 = v3699;

    // 0x180774cba: shr r13, 0x20
    r13 = t31;

    // 0x180774cbe: shr r13, cl
    r13 = t32;

    // 0x180774cc1: xor r13, r12
    r13 = t33;

    // 0x180774cc4: imul r13, r14
    r13 = t34;

    // 0x180774cc8: xor r13, rax
    r13 = t35;

    // 0x180774ce1: sete dil
    rdi = t36;

    // 0x180774ce5: and edi, r15d
    rdi = t37;

    // 0x180774cf9: imul rcx, rdi
    rcx = t38;

    // 0x180774d04: add rcx, qword ptr [rsi + 0x50]
    rcx = t39;

    // 0x180774d0f: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x180774d19: mov rcx, qword ptr [rsi + 0x38]
    rcx = v2050;

    // 0x180774d24: mov rcx, qword ptr [rsi + 0x78]
    rcx = v2048;

    // 0x180774d2f: mov rcx, qword ptr [rsi + 0x80]
    rcx = v2049;

    // 0x180774d3d: mov rcx, qword ptr [rsi + 0xa0]
    rcx = v2055;

    // 0x180774d4b: mov rdi, qword ptr [rsi + 0xb8]
    rdi = v2054;

    // 0x180774d52: mov rcx, qword ptr [rsi + 0xc0]
    rcx = v2398;

    // 0x180774d59: mov r14, qword ptr [rsi + 0xc8]
    r14 = v2051;

    // 0x180774d67: mov r14, qword ptr [rsi + 0xf0]
    r14 = v2247;

    // 0x180774d6e: mov r15, qword ptr [rsi + 0x120]
    r15 = v2058;

    // 0x180774d9c: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2792;

    // 0x180774da3: mov r12, qword ptr [rbp - 0x38]
    r12 = v2975;

    // 0x180774da7: lea r9, [r12 + rsi]
    r9 = v3951;

    // 0x180774dbf: mov r8, qword ptr [rbp - 0x30]
    r8 = v2845;

    // 0x180774dc6: mov rax, qword ptr [rbp - 0x10]
    rax = v2874;

    // 0x180774dda: mov r9, r15
    r9 = v4010;

    // 0x180774de0: mov r13, qword ptr [rbp - 0x18]
    r13 = v3309;

    // 0x180774de4: imul r9, r13
    r9 = v4014;

    // 0x180774de8: mov r14, r11
    r14 = v3648;

    // 0x180774df4: imul r14, r10
    r14 = v4046;

    // 0x180774e06: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3331;

    // 0x180774e0d: mov rdi, r15
    rdi = v4010;

    // 0x180774e24: imul r15, r13
    r15 = v4100;

    // 0x180774e28: mov r9, r11
    r9 = v3648;

    // 0x180774e3a: imul r14, r10
    r14 = v4124;

    // 0x180774e4b: movdqu xmm0, xmmword ptr [r14 + rbx]
    zmm0 = t40;

    // 0x180774e51: lea rbx, [r12 + rsi]
    rbx = v3951;

    // 0x180774e81: imul rbx, r13
    rbx = v4218;

    // 0x180774e8e: imul r11, r10
    r11 = v4246;

    // 0x180774ea2: mov r11, rdx
    r11 = v4071;

    // 0x180774ebb: imul rdi, r13
    rdi = v4298;

    // 0x180774ec8: imul r14, r10
    r14 = v4318;

    // 0x180774ed9: mov edi, dword ptr [rdi + rbx]
    rdi = t41;

    // 0x180774edc: lea r9, [r12 + rsi]
    r9 = v3951;

    // 0x180774ef5: mov rsi, r8
    rsi = v3982;

    // 0x180774f0b: imul rdx, r13
    rdx = v4412;

    // 0x180774f16: mov r8, r9
    r8 = v4424;

    // 0x180774f23: imul r8, r10
    r8 = v4438;

    // 0x180774f4b: mov r14, qword ptr [rbp - 0x68]
    r14 = v3393;

    // 0x180774f53: add r12, r9
    r12 = v4424;

    // 0x180774f56: mov r13, r9
    r13 = v4424;

    // 0x180774f63: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3470;

    // 0x180774f67: mov rdi, rsi
    rdi = v4510;

    // 0x180774f6a: and rdi, r15
    rdi = t42;

    // 0x180774f6d: lea r8, [rsi + 0x108]
    r8 = t43;

    // 0x180774f74: and r8, r15
    r8 = t44;

    // 0x180774f77: mov rdx, rsi
    rdx = v4510;

    // 0x180774f7a: mov rbx, rsi
    rbx = v4510;

    // 0x180774f7d: shr rdx, 0x22
    rdx = t45;

    // 0x180774f84: mov edi, edx
    rdi = t46;

    // 0x180774f86: adc edi, 0
    rdi = t47;

    // 0x180774f89: shl rdi, 0x22
    rdi = t48;

    // 0x180774f8d: or rdi, r8
    rdi = t49;

    // 0x180774f90: sub rdi, r12
    rdi = t50;

    // 0x180774f93: mov r10, qword ptr [rbp - 0x60]
    r10 = v3361;

    // 0x180774f9b: mov rsi, qword ptr [rdi + r12]
    rsi = v3882;

    // 0x180774f9f: mov rdi, rsi
    rdi = v4589;

    // 0x180774fac: and rdi, rax
    rdi = t51;

    // 0x180774faf: lea r8, [rsi + 0x1a8]
    r8 = t52;

    // 0x180774fb6: and r8, rax
    r8 = t53;

    // 0x180774fb9: mov r9, rsi
    r9 = v4589;

    // 0x180774fbc: shr r9, 0x23
    r9 = t54;

    // 0x180774fc3: adc r9d, 0
    r9 = t55;

    // 0x180774fc7: shl r9, 0x23
    r9 = t56;

    // 0x180774fcb: sub r8, r13
    r8 = t57;

    // 0x180774fce: add r8, r9
    r8 = t58;

    // 0x180774fe5: sub rdi, r8
    rdi = v4669;

    // 0x180774ff5: add r8, r13
    r8 = v4506;

    // 0x180774ffc: mov r13, r10
    r13 = v4583;

    // 0x180775004: lea rdi, [rbx + rcx]
    rdi = t59;

    // 0x180775008: and rdi, r15
    rdi = t60;

    // 0x18077500e: adc edx, 0
    rdx = t61;

    // 0x180775011: shl rdx, 0x22
    rdx = t62;

    // 0x18077501f: mov r14, rsi
    r14 = v4589;

    // 0x180775022: xor r14, rbx
    r14 = t63;

    // 0x180775025: imul r14, rbx
    r14 = t64;

    // 0x180775029: mov rcx, r14
    rcx = v4759;

    // 0x18077502c: shr rcx, 0x3c
    rcx = t65;

    // 0x180775030: mov r10, r14
    r10 = v4759;

    // 0x180775033: shr r10, 0x20
    r10 = t66;

    // 0x180775037: shr r10, cl
    r10 = t67;

    // 0x18077503a: or rdx, rdi
    rdx = t68;

    // 0x18077503d: xor r10, r14
    r10 = t69;

    // 0x180775040: imul r10, rbx
    r10 = t70;

    // 0x18077504e: mov r14, rsi
    r14 = v4589;

    // 0x180775051: xor r14, rdi
    r14 = t71;

    // 0x180775054: imul r14, rdi
    r14 = t72;

    // 0x180775058: mov rcx, r14
    rcx = v4817;

    // 0x18077505b: shr rcx, 0x3c
    rcx = t73;

    // 0x18077505f: mov r11, r14
    r11 = v4817;

    // 0x180775062: shr r11, 0x20
    r11 = t74;

    // 0x180775066: shr r11, cl
    r11 = t75;

    // 0x180775069: xor r11, r14
    r11 = t76;

    // 0x18077506c: imul r11, rdi
    r11 = t77;

    // 0x180775077: sub rdi, rdx
    rdi = t78;

    // 0x18077507a: sub rdx, r12
    rdx = t79;

    // 0x18077507d: xor r10, r11
    r10 = t80;

    // 0x180775080: mov rax, r11
    rax = v4853;

    // 0x180775090: sete bl
    rbx = t81;

    // 0x1807750a0: mov r14, rsi
    r14 = v4589;

    // 0x1807750a3: xor r14, r10
    r14 = t82;

    // 0x1807750a6: imul r14, r10
    r14 = t83;

    // 0x1807750aa: mov rcx, r14
    rcx = v4911;

    // 0x1807750ad: shr rcx, 0x3c
    rcx = t84;

    // 0x1807750b1: mov r15, r14
    r15 = v4911;

    // 0x1807750b4: shr r15, 0x20
    r15 = t85;

    // 0x1807750b8: shr r15, cl
    r15 = t86;

    // 0x1807750bb: xor r15, r14
    r15 = t87;

    // 0x1807750be: imul r15, r10
    r15 = t88;

    // 0x1807750c2: xor r15, r11
    r15 = t89;

    // 0x1807750d9: sete r10b
    r10 = t90;

    // 0x1807750dd: mov r11, r10
    r11 = v4986;

    // 0x1807750f1: mov r14, rsi
    r14 = v4589;

    // 0x1807750f4: xor r14, r10
    r14 = t91;

    // 0x1807750f7: imul r14, r10
    r14 = t92;

    // 0x1807750fb: mov rcx, r14
    rcx = v5012;

    // 0x1807750fe: shr rcx, 0x3c
    rcx = t93;

    // 0x180775102: mov r15, r14
    r15 = v5012;

    // 0x180775105: shr r15, 0x20
    r15 = t94;

    // 0x180775109: shr r15, cl
    r15 = t95;

    // 0x18077510c: xor r15, r14
    r15 = t96;

    // 0x18077510f: imul r15, r10
    r15 = t97;

    // 0x180775113: mov ecx, r11d
    rcx = t98;

    // 0x180775116: and cl, bl
    rcx = t99;

    // 0x180775118: xor r15, rax
    r15 = t100;

    // 0x180775128: mov rax, qword ptr [r9 + r8]
    rax = v3882;

    // 0x180775135: sete bl
    rbx = t101;

    // 0x18077513e: movzx r15d, cl
    r15 = t102;

    // 0x180775142: and r15d, ebx
    r15 = t103;

    // 0x180775145: imul rdi, r15
    rdi = t104;

    // 0x18077514d: add rdi, rdx
    rdi = t105;

    // 0x180775154: mov rdx, qword ptr [rdi + r12]
    rdx = v3882;

    // 0x180775158: mov rax, rdx
    rax = v5142;

    // 0x180775165: and rax, rcx
    rax = t106;

    // 0x180775168: lea r9, [rdx + 0x1a0]
    r9 = t107;

    // 0x18077516f: and r9, rcx
    r9 = t108;

    // 0x180775172: mov rcx, rdx
    rcx = v5142;

    // 0x180775175: mov rdi, rdx
    rdi = v5142;

    // 0x180775178: shr rcx, 0x23
    rcx = t109;

    // 0x18077517f: adc ecx, 0
    rcx = t110;

    // 0x180775182: shl rcx, 0x23
    rcx = t111;

    // 0x18077518d: sub r9, r8
    r9 = t112;

    // 0x180775190: add r9, rcx
    r9 = t113;

    // 0x18077519f: mov rax, rsi
    rax = v4589;

    // 0x1807751ac: and rax, rbx
    rax = t114;

    // 0x1807751b9: add rdx, rsi
    rdx = t115;

    // 0x1807751bc: and rdx, rbx
    rdx = t116;

    // 0x1807751bf: mov rcx, rsi
    rcx = v4589;

    // 0x1807751c2: shr rcx, 0x22
    rcx = t117;

    // 0x1807751c9: mov r11d, ecx
    r11 = t118;

    // 0x1807751cc: adc r11d, -1
    r11 = t119;

    // 0x1807751d0: shl r11, 0x22
    r11 = t120;

    // 0x1807751d4: or r11, rdx
    r11 = t121;

    // 0x1807751de: sub r14, r11
    r14 = t122;

    // 0x1807751e1: sub r11, r8
    r11 = t123;

    // 0x1807751e4: sub r11, r9
    r11 = v5313;

    // 0x1807751e7: mov r10, rdi
    r10 = v5166;

    // 0x1807751ea: shr r10, 0x22
    r10 = t124;

    // 0x1807751ee: mov r8, rdi
    r8 = v5166;

    // 0x1807751f1: neg r8
    r8 = t125;

    // 0x1807751f4: and r8, rbx
    r8 = t126;

    // 0x1807751f7: mov rax, rsi
    rax = v4589;

    // 0x1807751fe: mov r9, rsi
    r9 = v4589;

    // 0x180775204: mov rdx, rdi
    rdx = v5166;

    // 0x18077520e: mov rdi, r9
    rdi = v5370;

    // 0x180775217: mov esi, ecx
    rsi = t127;

    // 0x180775219: adc esi, 0
    rsi = t128;

    // 0x180775220: adc esi, -1
    rsi = t129;

    // 0x180775223: sub esi, r10d
    rsi = t130;

    // 0x18077522c: add r9, r8
    r9 = v5446;

    // 0x180775235: mov r9d, esi
    r9 = t130;

    // 0x180775238: adc r9d, 0
    r9 = t130;

    // 0x18077523c: shr r9d, 0x1d
    r9 = t131;

    // 0x180775240: and r9d, 1
    r9 = t132;

    // 0x180775244: mov r8, rax
    r8 = v5355;

    // 0x180775247: neg r8
    r8 = t133;

    // 0x18077524a: and r8, rbx
    r8 = t134;

    // 0x18077524d: mov r12, rdx
    r12 = v5378;

    // 0x180775250: sub r12, rax
    r12 = t135;

    // 0x180775253: mov rax, r12
    rax = v5516;

    // 0x180775256: and rax, rbx
    rax = t136;

    // 0x180775263: adc r10d, 0
    r10 = t137;

    // 0x18077526b: adc r10d, -1
    r10 = t138;

    // 0x18077526f: sub r10d, ecx
    r10 = t139;

    // 0x180775279: shl rsi, 0x22
    rsi = t140;

    // 0x18077527d: or rsi, rdi
    rsi = v5598;

    // 0x180775280: mov r8d, r10d
    r8 = t139;

    // 0x180775283: shr r8d, 0x1d
    r8 = t141;

    // 0x180775287: and r8d, 1
    r8 = t142;

    // 0x180775295: mov rdx, rsi
    rdx = v5605;

    // 0x180775298: xor rdx, r13
    rdx = t143;

    // 0x18077529b: imul rdx, r13
    rdx = t144;

    // 0x18077529f: mov rcx, rdx
    rcx = v5641;

    // 0x1807752a2: shr rcx, 0x3c
    rcx = t145;

    // 0x1807752a6: mov r10, rdx
    r10 = v5641;

    // 0x1807752a9: shr r10, 0x20
    r10 = t146;

    // 0x1807752ad: shr r10, cl
    r10 = t147;

    // 0x1807752b0: mov edi, r8d
    rdi = t142;

    // 0x1807752b3: and dil, r9b
    rdi = t148;

    // 0x1807752b6: xor dil, r9b
    rdi = t149;

    // 0x1807752b9: xor r10, rdx
    r10 = t150;

    // 0x1807752bc: imul r10, r13
    r10 = t151;

    // 0x1807752ca: mov r13, rsi
    r13 = v5605;

    // 0x1807752cd: xor r13, rdx
    r13 = t152;

    // 0x1807752d0: imul r13, rdx
    r13 = t153;

    // 0x1807752d4: mov rcx, r13
    rcx = v5708;

    // 0x1807752d7: shr rcx, 0x3c
    rcx = t154;

    // 0x1807752db: mov r9, r13
    r9 = v5708;

    // 0x1807752de: shr r9, 0x20
    r9 = t155;

    // 0x1807752e2: shr r9, cl
    r9 = t156;

    // 0x1807752e5: xor r9, r13
    r9 = t157;

    // 0x1807752e8: imul r9, rdx
    r9 = t158;

    // 0x1807752ec: xor r10, r9
    r10 = t159;

    // 0x1807752f9: mov rax, rsi
    rax = v5605;

    // 0x1807752fc: xor rax, rbx
    rax = t160;

    // 0x1807752ff: imul rax, rbx
    rax = t161;

    // 0x180775303: mov rcx, rax
    rcx = v5766;

    // 0x180775306: shr rcx, 0x3c
    rcx = t162;

    // 0x18077530a: mov r13, rax
    r13 = v5766;

    // 0x18077530d: shr r13, 0x20
    r13 = t163;

    // 0x180775311: shr r13, cl
    r13 = t164;

    // 0x18077531e: xor rdx, r10
    rdx = t165;

    // 0x180775321: xor r13, rax
    r13 = t166;

    // 0x180775324: imul r13, rbx
    r13 = t167;

    // 0x180775328: xor r13, r9
    r13 = t168;

    // 0x180775335: xor rsi, rax
    rsi = t169;

    // 0x180775338: imul rsi, rax
    rsi = t170;

    // 0x18077533c: mov rcx, rsi
    rcx = v5831;

    // 0x18077533f: shr rcx, 0x3c
    rcx = t171;

    // 0x180775343: mov r10, rsi
    r10 = v5831;

    // 0x180775346: shr r10, 0x20
    r10 = t172;

    // 0x18077534a: shr r10, cl
    r10 = t173;

    // 0x180775357: xor rcx, r13
    rcx = t174;

    // 0x18077535a: or rcx, rdx
    rcx = t175;

    // 0x18077535d: xor r10, rsi
    r10 = t176;

    // 0x180775360: imul r10, rax
    r10 = t177;

    // 0x180775364: xor r10, r9
    r10 = t178;

    // 0x180775371: xor rax, r10
    rax = t179;

    // 0x180775374: or rax, rcx
    rax = t180;

    // 0x180775377: not dil
    rdi = t181;

    // 0x18077537a: setne al
    rax = t182;

    // 0x18077537d: and al, dil
    rax = t183;

    // 0x180775380: and r8b, al
    r8 = t184;

    // 0x180775383: xor r8b, al
    r8 = t185;

    // 0x180775386: movzx edi, r8b
    rdi = t186;

    // 0x180775391: or rdi, r15
    rdi = t187;

    // 0x18077539e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3470;

    // 0x1807753a2: xor rdx, rax
    rdx = t188;

    // 0x1807753a5: imul rdx, rax
    rdx = t189;

    // 0x1807753a9: mov rcx, rdx
    rcx = v5968;

    // 0x1807753ac: shr rcx, 0x3c
    rcx = t190;

    // 0x1807753b0: mov rsi, rdx
    rsi = v5968;

    // 0x1807753b3: shr rsi, 0x20
    rsi = t191;

    // 0x1807753b7: shr rsi, cl
    rsi = t192;

    // 0x1807753ba: imul rdi, r14
    rdi = t193;

    // 0x1807753be: add rdi, r11
    rdi = t194;

    // 0x1807753c1: xor rsi, rdx
    rsi = t195;

    // 0x1807753c4: imul rsi, rax
    rsi = t196;

    // 0x1807753d2: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2975;

    // 0x1807753d6: xor rdx, rax
    rdx = v6020;

    // 0x1807753dd: mov rcx, rdx
    rcx = v6031;

    // 0x1807753e4: mov r8, rdx
    r8 = v6031;

    // 0x1807753ee: xor rsi, qword ptr [rbp - 0x50]
    rsi = t197;

    // 0x18077540e: add rax, rsi
    rax = t198;

    // 0x180775411: imul rax, qword ptr [rbp - 0x98]
    rax = t199;

    // 0x180775419: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3331;

    // 0x18077541d: mov r14, qword ptr [rbp - 0x68]
    r14 = v3393;

    // 0x180775435: sub rsi, rax
    rsi = t200;

    // 0x18077543c: add rsi, rax
    rsi = v6106;

    // 0x18077543f: sub r8, rsi
    r8 = t201;

    // 0x18077544c: add r11, r8
    r11 = t202;

    // 0x180775459: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5079;

    // 0x18077545d: mov rdx, rbx
    rdx = v6174;

    // 0x180775460: xor rdx, rax
    rdx = t203;

    // 0x180775463: imul rdx, rax
    rdx = t204;

    // 0x180775467: mov rcx, rdx
    rcx = v6185;

    // 0x18077546a: shr rcx, 0x3c
    rcx = t205;

    // 0x18077546e: mov r10, rdx
    r10 = v6185;

    // 0x180775471: shr r10, 0x20
    r10 = t206;

    // 0x180775475: shr r10, cl
    r10 = t207;

    // 0x180775482: mov r9, rbx
    r9 = v6174;

    // 0x180775485: mov r13, rbx
    r13 = v6174;

    // 0x180775488: xor r9, r8
    r9 = t208;

    // 0x18077548b: imul r9, r8
    r9 = t209;

    // 0x18077548f: mov rcx, r9
    rcx = v6227;

    // 0x180775492: shr rcx, 0x3c
    rcx = t210;

    // 0x180775496: mov rbx, r9
    rbx = v6227;

    // 0x180775499: shr rbx, 0x20
    rbx = t211;

    // 0x18077549d: shr rbx, cl
    rbx = t212;

    // 0x1807754a0: xor r10, rdx
    r10 = t213;

    // 0x1807754a3: imul r10, rax
    r10 = t214;

    // 0x1807754a7: xor rbx, r9
    rbx = t215;

    // 0x1807754aa: imul rbx, r8
    rbx = t216;

    // 0x1807754ba: mov rax, qword ptr [rbp - 0x18]
    rax = v3309;

    // 0x1807754c9: xor rbx, r10
    rbx = t217;

    // 0x1807754d8: xor rcx, rbx
    rcx = t218;

    // 0x1807754e2: sete al
    rax = t219;

    // 0x1807754e5: mov ebx, eax
    rbx = t220;

    // 0x1807754f7: mov r9, r13
    r9 = v6218;

    // 0x1807754fa: mov rdx, r13
    rdx = v6218;

    // 0x1807754fd: xor rdx, rax
    rdx = t221;

    // 0x180775500: imul rdx, rax
    rdx = t222;

    // 0x180775504: mov rcx, rdx
    rcx = v6376;

    // 0x180775507: shr rcx, 0x3c
    rcx = t223;

    // 0x18077550b: mov r8, rdx
    r8 = v6376;

    // 0x18077550e: shr r8, 0x20
    r8 = t224;

    // 0x180775512: shr r8, cl
    r8 = t225;

    // 0x180775515: xor r8, rdx
    r8 = t226;

    // 0x180775518: imul r8, rax
    r8 = t227;

    // 0x18077551c: xor r8, r10
    r8 = t228;

    // 0x18077552b: xor r15, r8
    r15 = t229;

    // 0x18077552e: sete al
    rax = t230;

    // 0x180775531: mov r13, rax
    r13 = v6439;

    // 0x180775545: mov r8, r9
    r8 = v6365;

    // 0x180775548: mov rdi, r9
    rdi = v6365;

    // 0x18077554b: xor r8, rax
    r8 = t231;

    // 0x18077554e: imul r8, rax
    r8 = t232;

    // 0x180775552: mov rcx, r8
    rcx = v6467;

    // 0x180775555: shr rcx, 0x3c
    rcx = t233;

    // 0x180775559: mov r9, r8
    r9 = v6467;

    // 0x18077555c: shr r9, 0x20
    r9 = t234;

    // 0x180775560: shr r9, cl
    r9 = t235;

    // 0x180775563: xor r9, r8
    r9 = t236;

    // 0x180775566: imul r9, rax
    r9 = t237;

    // 0x18077556a: mov ecx, ebx
    rcx = t220;

    // 0x18077556c: and cl, r13b
    rcx = t238;

    // 0x180775574: xor r9, r10
    r9 = t239;

    // 0x180775583: xor rdx, r9
    rdx = t240;

    // 0x18077558d: sete cl
    rcx = t241;

    // 0x180775590: mov edx, ecx
    rdx = t242;

    // 0x1807755a2: mov r9, rdi
    r9 = v6458;

    // 0x1807755a5: xor r9, r8
    r9 = t243;

    // 0x1807755a8: imul r9, r8
    r9 = t244;

    // 0x1807755ac: mov rcx, r9
    rcx = v6582;

    // 0x1807755af: shr rcx, 0x3c
    rcx = t245;

    // 0x1807755b3: mov rbx, r9
    rbx = v6582;

    // 0x1807755b6: shr rbx, 0x20
    rbx = t246;

    // 0x1807755ba: shr rbx, cl
    rbx = t247;

    // 0x1807755bd: xor rbx, r9
    rbx = t248;

    // 0x1807755c0: imul rbx, r8
    rbx = t249;

    // 0x1807755c4: xor rbx, r10
    rbx = t250;

    // 0x1807755ce: add r11, rsi
    r11 = v6146;

    // 0x1807755d1: mov rcx, rbx
    rcx = v6622;

    // 0x1807755d4: sub rcx, r11
    rcx = t251;

    // 0x1807755e1: add r13, rcx
    r13 = t252;

    // 0x1807755ee: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2975;

    // 0x1807755f2: mov r9, rbx
    r9 = v6670;

    // 0x1807755f5: xor r9, r8
    r9 = v6668;

    // 0x1807755fc: mov rcx, r9
    rcx = v6681;

    // 0x180775603: mov rsi, r9
    rsi = v6681;

    // 0x18077561a: mov r10, rbx
    r10 = v6670;

    // 0x18077561d: mov r14, rbx
    r14 = v6670;

    // 0x180775620: xor r10, r9
    r10 = v6717;

    // 0x180775627: mov rcx, r10
    rcx = v6730;

    // 0x18077562e: mov rbx, r10
    rbx = v6730;

    // 0x180775650: mov rax, qword ptr [rbp - 0x20]
    rax = v3331;

    // 0x180775656: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3361;

    // 0x18077567d: mov r9, r14
    r9 = v6721;

    // 0x180775680: mov rax, r14
    rax = v6721;

    // 0x180775683: xor r9, r8
    r9 = v6834;

    // 0x18077568a: mov rcx, r9
    rcx = v6847;

    // 0x180775691: mov r10, r9
    r10 = v6847;

    // 0x1807756c4: xor rax, r8
    rax = v6910;

    // 0x1807756cb: mov rcx, rax
    rcx = v6919;

    // 0x1807756d2: mov r10, rax
    r10 = v6919;

    // 0x180775709: mov r10, qword ptr [rbp - 0x30]
    r10 = v4589;

    // 0x18077570d: xor r10, rsi
    r10 = t253;

    // 0x180775710: imul r10, rsi
    r10 = t254;

    // 0x180775714: mov rcx, r10
    rcx = v7002;

    // 0x180775717: shr rcx, 0x3c
    rcx = t255;

    // 0x18077571b: mov r14, r10
    r14 = v7002;

    // 0x18077571e: shr r14, 0x20
    r14 = t256;

    // 0x180775722: shr r14, cl
    r14 = t257;

    // 0x18077572f: sub rcx, r11
    rcx = t258;

    // 0x180775732: sub rcx, r13
    rcx = v7033;

    // 0x180775735: xor r14, r10
    r14 = t259;

    // 0x180775738: imul r14, rsi
    r14 = t260;

    // 0x18077573c: xor r14, qword ptr [rbp - 0x48]
    r14 = t261;

    // 0x180775754: mov rax, r10
    rax = v7083;

    // 0x180775757: or rax, rdx
    rax = v7090;

    // 0x180775769: mov rax, r14
    rax = v7060;

    // 0x18077576c: sub rax, r11
    rax = t262;

    // 0x18077576f: sub rax, r13
    rax = v7129;

    // 0x180775772: sub rax, rcx
    rax = v7137;

    // 0x18077577f: add rsi, rax
    rsi = t263;

    // 0x180775782: add r11, qword ptr [rbp - 0xd8]
    r11 = t264;

    // 0x180775789: add r11, r13
    r11 = v7163;

    // 0x18077578c: add r11, rcx
    r11 = v7171;

    // 0x180775799: add rcx, r11
    rcx = t265;

    // 0x18077579c: mov rax, qword ptr [rbp - 0x10]
    rax = v5108;

    // 0x1807757aa: add rcx, rsi
    rcx = v7189;

    // 0x1807757b1: or r15, qword ptr [rbp - 0x108]
    r15 = t266;

    // 0x1807757b8: mov r8, qword ptr [rbp - 0x40]
    r8 = v3470;

    // 0x1807757bc: mov r13, qword ptr [rbp - 0x28]
    r13 = v5079;

    // 0x1807757c0: sub r8, r13
    r8 = t267;

    // 0x1807757c3: mov r9, rax
    r9 = v7199;

    // 0x1807757c6: or r9, rdx
    r9 = v7090;

    // 0x1807757c9: mov rax, qword ptr [rbp - 0x20]
    rax = v3331;

    // 0x1807757d3: or r15, qword ptr [rbp - 0x100]
    r15 = t268;

    // 0x1807757da: setne al
    rax = t269;

    // 0x1807757dd: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3278;

    // 0x1807757e1: or rcx, qword ptr [rbp - 0x78]
    rcx = v3176;

    // 0x1807757e8: or al, dl
    rax = t270;

    // 0x1807757ea: or rcx, qword ptr [rbp - 0x80]
    rcx = v3054;

    // 0x1807757f5: mov rsi, qword ptr [rbp - 0x120]
    rsi = v5217;

    // 0x1807757fc: lea rcx, [rsi + rcx]
    rcx = v7313;

    // 0x180775800: mov rsi, qword ptr [rbp - 0x110]
    rsi = v6278;

    // 0x180775807: mov rbx, qword ptr [rsi + rcx]
    rbx = v3882;

    // 0x18077581a: movzx eax, al
    rax = t271;

    // 0x180775820: and ecx, eax
    rcx = t272;

    // 0x180775822: mov rdi, rcx
    rdi = v7357;

    // 0x180775825: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3869;

    // 0x18077582c: mov rax, rsi
    rax = v7366;

    // 0x180775839: and rax, rdx
    rax = t273;

    // 0x18077583c: mov rcx, rbx
    rcx = v7321;

    // 0x18077583f: neg rcx
    rcx = t274;

    // 0x180775842: and rcx, rdx
    rcx = t275;

    // 0x180775845: mov r15, rsi
    r15 = v7366;

    // 0x180775848: sub r15, rbx
    r15 = t276;

    // 0x18077584b: and r15, rdx
    r15 = t277;

    // 0x180775855: or r9, r10
    r9 = v7083;

    // 0x18077585c: or rdi, r9
    rdi = v7364;

    // 0x180775863: mov rdx, r8
    rdx = v7251;

    // 0x180775866: imul rdx, rdi
    rdx = t278;

    // 0x18077586a: add rdx, r13
    rdx = t279;

    // 0x180775871: shr rsi, 0x23
    rsi = t280;

    // 0x180775875: mov rdx, rbx
    rdx = v7321;

    // 0x180775878: shr rdx, 0x23
    rdx = t281;

    // 0x18077587f: adc esi, 0
    rsi = t282;

    // 0x180775886: adc esi, -1
    rsi = t283;

    // 0x180775889: sub esi, edx
    rsi = t284;

    // 0x18077588b: shl rsi, 0x23
    rsi = t285;

    // 0x18077588f: mov r9, qword ptr [rbp - 0x160]
    r9 = v3830;

    // 0x180775896: sub r15, r9
    r15 = t286;

    // 0x180775899: add r15, rsi
    r15 = t287;

    // 0x18077589c: mov r11, qword ptr [rbp - 0x18]
    r11 = v6295;

    // 0x1807758a0: or r11, qword ptr [rbp - 0x118]
    r11 = v6114;

    // 0x1807758ab: or r11, qword ptr [rbp - 0x58]
    r11 = v6776;

    // 0x1807758b3: add r9, r15
    r9 = v7551;

    // 0x1807758b6: mov ecx, ebx
    rcx = t288;

    // 0x1807758bd: mov rdx, rcx
    rdx = v7609;

    // 0x1807758c0: or rdx, rax
    rdx = t289;

    // 0x1807758c3: neg rdx
    rdx = t290;

    // 0x1807758c6: lea r8, [rcx + rdx]
    r8 = t291;

    // 0x1807758ca: add r8, 0x1ff
    r8 = t292;

    // 0x1807758d1: add rcx, rax
    rcx = t293;

    // 0x1807758d9: setb sil
    rsi = t294;

    // 0x1807758e7: and r8, rdx
    r8 = t295;

    // 0x1807758ed: sbb esi, 0
    rsi = t296;

    // 0x1807758f0: shl rsi, 0x22
    rsi = t297;

    // 0x1807758f4: sub r8, r9
    r8 = t298;

    // 0x1807758f7: add r8, rsi
    r8 = t299;

    // 0x180775902: mov esi, dword ptr [rbp - 0x30]
    rsi = t300;

    // 0x180775905: mov rcx, rsi
    rcx = v7719;

    // 0x180775908: or rcx, rax
    rcx = t301;

    // 0x18077590b: add rax, rsi
    rax = t302;

    // 0x18077590e: neg rcx
    rcx = t303;

    // 0x180775911: add rcx, rsi
    rcx = t304;

    // 0x180775914: add rcx, 0x1ff
    rcx = t305;

    // 0x180775920: seta dil
    rdi = t306;

    // 0x180775924: and rcx, rdx
    rcx = t307;

    // 0x18077592a: sbb edi, 0
    rdi = t308;

    // 0x18077592d: shl rdi, 0x22
    rdi = t309;

    // 0x180775931: sub rcx, r9
    rcx = t310;

    // 0x180775934: add rcx, rdi
    rcx = t311;

    // 0x180775937: lea rax, [r9 + r8]
    rax = v7600;

    // 0x18077593b: sub rcx, r8
    rcx = v7818;

    // 0x18077593e: add r8, r15
    r8 = v7596;

    // 0x180775945: add rax, rcx
    rax = v7826;

    // 0x180775948: add r8, rcx
    r8 = v7844;

    // 0x180775953: add r8, rax
    r8 = v7848;

    // 0x18077597b: mov rcx, r13
    rcx = v7249;

    // 0x18077597e: mov rax, r13
    rax = v7249;

    // 0x180775981: and rax, r15
    rax = t312;

    // 0x180775984: add rax, rax
    rax = t313;

    // 0x180775987: add r15, r13
    r15 = t314;

    // 0x18077598a: mov r10, r15
    r10 = v7924;

    // 0x18077598d: sub r15, rax
    r15 = t315;

    // 0x180775997: mov r13, qword ptr [rbp - 0x88]
    r13 = v3843;

    // 0x18077599e: sub r13, rdi
    r13 = t316;

    // 0x1807759a8: imul r13, qword ptr [rbp - 0x98]
    r13 = t317;

    // 0x1807759b0: add rdi, r13
    rdi = t318;

    // 0x1807759b3: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2975;

    // 0x1807759b7: sub rsi, rdi
    rsi = t319;

    // 0x1807759be: mov r9, rcx
    r9 = v7905;

    // 0x1807759c1: and r9, rdx
    r9 = t320;

    // 0x1807759c4: and r10, rdx
    r10 = t321;

    // 0x1807759c7: mov rax, rcx
    rax = v7905;

    // 0x1807759ca: shr rax, 0x22
    rax = t322;

    // 0x1807759ce: shr rcx, 0x21
    rcx = t323;

    // 0x1807759d2: and ecx, 0xd9a48f2
    rcx = t324;

    // 0x1807759d8: and r15, rdx
    r15 = t325;

    // 0x1807759e0: seta dl
    rdx = t326;

    // 0x1807759e3: or edx, ecx
    rdx = t327;

    // 0x1807759e8: mov r9, qword ptr [rbp - 0x170]
    r9 = v3492;

    // 0x1807759ef: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7221;

    // 0x1807759f6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7466;

    // 0x1807759fe: adc eax, 0
    rax = t328;

    // 0x180775a05: sub eax, edx
    rax = t329;

    // 0x180775a07: add eax, 0x6cd2479
    rax = t330;

    // 0x180775a0c: shl rax, 0x22
    rax = t331;

    // 0x180775a10: sub r15, rdi
    r15 = t332;

    // 0x180775a13: add r15, rax
    r15 = t333;

    // 0x180775a16: lea rax, [rdi + rsi]
    rax = v7974;

    // 0x180775a1a: sub r15, rsi
    r15 = v8157;

    // 0x180775a1d: add rsi, r13
    rsi = v7970;

    // 0x180775a20: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7951;

    // 0x180775a27: sub rcx, rsi
    rcx = t334;

    // 0x180775a2f: add rax, r15
    rax = v8165;

    // 0x180775a32: sub rcx, r15
    rcx = v8185;

    // 0x180775a35: mov r13, qword ptr [rbp - 0x10]
    r13 = v7199;

    // 0x180775a3d: add rcx, rax
    rcx = v8197;

    // 0x180775a40: mov rsi, rcx
    rsi = v8219;

    // 0x180775a43: mov rdx, rbx
    rdx = v7321;

    // 0x180775a46: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3856;

    // 0x180775a4d: sub rdx, rcx
    rdx = t335;

    // 0x180775a54: add r12, 0x27
    r12 = t336;

    // 0x180775a62: and r12, rax
    r12 = t337;

    // 0x180775a65: mov rdi, qword ptr [rbp - 0x148]
    rdi = v5526;

    // 0x180775a6f: mov r8, qword ptr [rbp - 0x138]
    r8 = v5579;

    // 0x180775a76: mov eax, r8d
    rax = t139;

    // 0x180775a79: adc eax, 0
    rax = t338;

    // 0x180775a80: shl rax, 0x22
    rax = t339;

    // 0x180775a84: add rcx, rdx
    rcx = v8231;

    // 0x180775a87: sub r12, rcx
    r12 = t340;

    // 0x180775a8a: add r12, rax
    r12 = t341;

    // 0x180775a8d: shl r8, 0x22
    r8 = t342;

    // 0x180775a91: mov rax, rdi
    rax = v8262;

    // 0x180775a94: sub rax, rcx
    rax = t343;

    // 0x180775a97: add rax, r8
    rax = t344;

    // 0x180775a9a: mov r10, qword ptr [rbp - 0xc8]
    r10 = v7090;

    // 0x180775aa5: sub rax, r12
    rax = v8344;

    // 0x180775aa8: add rdx, r12
    rdx = v8354;

    // 0x180775aab: add r12, rcx
    r12 = v8303;

    // 0x180775aae: mov r8, qword ptr [rbp - 0xf8]
    r8 = v7083;

    // 0x180775ab9: add rdx, rax
    rdx = v8384;

    // 0x180775abc: add r12, rax
    r12 = v8374;

    // 0x180775ac6: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3331;

    // 0x180775ad2: shr rbx, cl
    rbx = t345;

    // 0x180775ad5: add r12, rdx
    r12 = v8396;

    // 0x180775adf: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3886;

    // 0x180775ae6: sub rbx, rdx
    rbx = t346;

    // 0x180775ae9: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4589;

    // 0x180775aed: mov rax, rdi
    rax = v8471;

    // 0x180775af0: shr rax, cl
    rax = t347;

    // 0x180775af7: add rbx, rdx
    rbx = v8461;

    // 0x180775afa: sub rax, rbx
    rax = t348;

    // 0x180775b01: mov rcx, rdi
    rcx = v8471;

    // 0x180775b04: sub rcx, rbx
    rcx = t349;

    // 0x180775b07: add rbx, rax
    rbx = v8486;

    // 0x180775b0a: sub rcx, rax
    rcx = v8508;

    // 0x180775b11: add rcx, rbx
    rcx = v8516;

    // 0x180775b1b: mov rax, qword ptr [rbp - 0x90]
    rax = v2792;

    // 0x180775b22: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5079;

    // 0x180775b26: sub rcx, rax
    rcx = t350;

    // 0x180775b2e: add rcx, rax
    rcx = v8555;

    // 0x180775b38: mov rax, qword ptr [rbp - 0x38]
    rax = v2975;

    // 0x180775b3c: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3901;

    // 0x180775b43: sub rcx, rax
    rcx = v8592;

    // 0x180775b46: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7442;

    // 0x180775b4a: imul rcx, rdx
    rcx = t351;

    // 0x180775b4e: add rcx, rax
    rcx = v8604;

    // 0x180775b58: mov rcx, qword ptr [rbp - 0x150]
    rcx = v5166;

    // 0x180775b5f: sub rax, rcx
    rax = t352;

    // 0x180775b62: imul rax, rdx
    rax = t353;

    // 0x180775b66: add rax, rcx
    rax = t354;

    // 0x180775b70: pshufd xmm1, xmm0, 0xee
    zmm1 = t355;

    // 0x180775b75: movq rcx, xmm0
    rcx = t356;

    // 0x180775b7a: mov r10, qword ptr [rbp - 0x190]
    r10 = v3927;

    // 0x180775b81: sub r10, rcx
    r10 = t357;

    // 0x180775b84: movq rdi, xmm1
    rdi = t358;

    // 0x180775b89: mov r11, qword ptr [rbp - 0x198]
    r11 = v3914;

    // 0x180775b90: sbb r11, rdi
    r11 = t359;

    // 0x180775b93: mov eax, dword ptr [rbp - 0xa4]
    rax = t360;

    // 0x180775b99: and al, byte ptr [rbp - 5]
    rax = t361;

    // 0x180775ba8: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3361;

    // 0x180775bac: and al, dl
    rax = t362;

    // 0x180775bae: mov ebx, eax
    rbx = t363;

    // 0x180775bb8: mov r8, qword ptr [rbp - 0x128]
    r8 = v6439;

    // 0x180775bbf: and r8d, dword ptr [rbp - 0x9c]
    r8 = t364;

    // 0x180775bc6: mov rax, qword ptr [rbp - 0x68]
    rax = v3393;

    // 0x180775bca: mov esi, dword ptr [rbp - 0xa0]
    rsi = t365;

    // 0x180775bd5: mov r15, r8
    r15 = v8763;

    // 0x180775be0: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3194;

    // 0x180775bef: mov r8, rax
    r8 = v8790;

    // 0x180775bf5: mov rbx, qword ptr [rbp - 0x168]
    rbx = v4986;

    // 0x180775c0f: or rax, rdx
    rax = v8821;

    // 0x180775c12: or rax, r8
    rax = v8828;

    // 0x180775c15: or rax, rbx
    rax = v8835;

    // 0x180775c18: or rax, r15
    rax = v8842;

    // 0x180775c1b: or rax, rsi
    rax = v8849;

    // 0x180775c1e: mov rsi, r11
    rsi = v8679;

    // 0x180775c21: imul rsi, rax
    rsi = v8863;

    // 0x180775c25: mul r10
    rax = v8667;
    rdx = t366;

    // 0x180775c28: add rdx, rsi
    rdx = t367;

    // 0x180775c2b: add rax, rcx
    rax = t368;

    // 0x180775c2e: adc rdx, rdi
    rdx = t369;

    // 0x180775c3f: mov rdx, qword ptr [rbp - 0x140]
    rdx = v6060;

    // 0x180775c46: mov rcx, qword ptr [rbp - 0x130]
    rcx = v6622;

    // 0x180775c4d: sub rcx, rdx
    rcx = t370;

    // 0x180775c5a: add rax, rcx
    rax = t371;

    // 0x180775c5d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6776;

    // 0x180775c65: sub r14, rdx
    r14 = t372;

    // 0x180775c68: sub r14, rax
    r14 = v8948;

    // 0x180775c75: add rcx, r14
    rcx = t373;

    // 0x180775c78: add rdx, qword ptr [rbp - 0xd8]
    rdx = t374;

    // 0x180775c7f: add rdx, rax
    rdx = v8974;

    // 0x180775c8c: add rax, rdx
    rax = t375;

    // 0x180775c93: add rax, rcx
    rax = v8992;

    // 0x180775ca7: imul rcx, qword ptr [rbp - 0x98]
    rcx = t376;

    // 0x180775cb9: add rax, rcx
    rax = t377;

    // 0x180775cc1: sub rcx, rax
    rcx = v9025;

    // 0x180775cce: add rdx, rcx
    rdx = t378;

    // 0x180775cd5: sub rcx, rdx
    rcx = v9043;

    // 0x180775ce2: add rsi, rcx
    rsi = t379;

    // 0x180775cea: sub rcx, rsi
    rcx = v9065;

    // 0x180775cf7: add rdi, rcx
    rdi = t380;

    // 0x180775cfe: add rax, qword ptr [rbp - 0x1a0]
    rax = v3798;

    // 0x180775d05: add rax, rdx
    rax = v9109;

    // 0x180775d08: add rax, rsi
    rax = v9117;

    // 0x180775d0b: add rax, rdi
    rax = v9125;

    // 0x180775d0e: add rax, qword ptr [rbp - 0x50]
    rax = t381;

    // 0x180775d1c: add rcx, rax
    rcx = t382;

    // 0x180775d1f: mov r12, r9
    r12 = v8076;

    // 0x180775d29: pop rbp
    rbp = v2057;

    // 0x1804003c7: mov rsp, r12
    rsp = v9159;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8091;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7876;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8227;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8442;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8536;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8571;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8608;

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
    rax = v8641;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t383;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801a3af5: mov rsi, rcx
    rsi = v9201;

    // 0x1801a3b02: mov rdx, rcx
    rdx = v9201;

    // 0x1801a3b05: imul rdx, rax
    rdx = t384;

    // 0x1801a3b09: mov rbx, rdx
    rbx = v9328;

    // 0x1801a3b0c: shr rbx, 0x20
    rbx = t385;

    // 0x1801a3b10: mov rcx, rdx
    rcx = v9328;

    // 0x1801a3b13: shr rcx, 0x3c
    rcx = t386;

    // 0x1801a3b17: shr rbx, cl
    rbx = t387;

    // 0x1801a3b1a: xor rbx, rdx
    rbx = t388;

    // 0x1801a3b1d: imul rbx, rax
    rbx = t389;

    // 0x1801a3b21: xor rbx, rsi
    rbx = t390;

    // 0x1801a3b2e: imul rax, rbx
    rax = t391;

    // 0x1801a3b39: neg rax
    rax = t392;

    // 0x1801a3b3c: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801a3b4a: imul rax, rbx
    rax = t393;

    // 0x1801a3b55: neg rax
    rax = t394;

    // 0x1801a3b58: mov rdi, qword ptr [rdx + rax]
    rdi = 0x0;

    // 0x1801a3b66: imul rax, rbx
    rax = t395;

    // 0x1801a3b71: neg rax
    rax = t396;

    // 0x1801a3b74: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801a3b82: imul rax, rbx
    rax = t397;

    // 0x1801a3b90: xor r8, rsi
    r8 = t398;

    // 0x1801a3b93: xor r8, rax
    r8 = t399;

    // 0x1801a3ba0: imul rax, rbx
    rax = t400;

    // 0x1801a3bab: sub r9, rax
    r9 = t401;

    // 0x1801a3bae: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t402;
    *(uint8_t*)0x7fff001fee4e = t403;
    *(uint8_t*)0x7fff001fee4d = t404;
    *(uint8_t*)0x7fff001fee4c = t405;
    *(uint8_t*)0x7fff001fee4b = t406;
    *(uint8_t*)0x7fff001fee4a = t407;
    *(uint8_t*)0x7fff001fee49 = t408;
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
    *(uint8_t*)0x7fff001fee7f = t409;
    *(uint8_t*)0x7fff001fee7e = t410;
    *(uint8_t*)0x7fff001fee7d = t411;
    *(uint8_t*)0x7fff001fee7c = t412;
    *(uint8_t*)0x7fff001fee7b = t413;
    *(uint8_t*)0x7fff001fee7a = t414;
    *(uint8_t*)0x7fff001fee79 = t415;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t416;
    *(uint8_t*)0x7fff001fee26 = t417;
    *(uint8_t*)0x7fff001fee25 = t418;
    *(uint8_t*)0x7fff001fee24 = t419;
    *(uint8_t*)0x7fff001fee23 = t420;
    *(uint8_t*)0x7fff001fee22 = t421;
    *(uint8_t*)0x7fff001fee21 = t422;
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
    *(uint8_t*)0x7fff001feebf = t423;
    *(uint8_t*)0x7fff001feebe = t424;
    *(uint8_t*)0x7fff001feebd = t425;
    *(uint8_t*)0x7fff001feebc = t426;
    *(uint8_t*)0x7fff001feebb = t427;
    *(uint8_t*)0x7fff001feeba = t428;
    *(uint8_t*)0x7fff001feeb9 = t429;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t430;
    *(uint8_t*)0x7fff001feec6 = t431;
    *(uint8_t*)0x7fff001feec5 = t432;
    *(uint8_t*)0x7fff001feec4 = t433;
    *(uint8_t*)0x7fff001feec3 = t434;
    *(uint8_t*)0x7fff001feec2 = t435;
    *(uint8_t*)0x7fff001feec1 = t436;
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
    *(uint8_t*)0x7fff001feee7 = t437;
    *(uint8_t*)0x7fff001feee6 = t438;
    *(uint8_t*)0x7fff001feee5 = t439;
    *(uint8_t*)0x7fff001feee4 = t440;
    *(uint8_t*)0x7fff001feee3 = t441;
    *(uint8_t*)0x7fff001feee2 = t442;
    *(uint8_t*)0x7fff001feee1 = t443;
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
    *(uint8_t*)0x7fff001feeff = t444;
    *(uint8_t*)0x7fff001feefe = t445;
    *(uint8_t*)0x7fff001feefd = t446;
    *(uint8_t*)0x7fff001feefc = t447;
    *(uint8_t*)0x7fff001feefb = t448;
    *(uint8_t*)0x7fff001feefa = t449;
    *(uint8_t*)0x7fff001feef9 = t450;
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
    *(uint8_t*)0x7fff001fef0f = t451;
    *(uint8_t*)0x7fff001fef0e = t452;
    *(uint8_t*)0x7fff001fef0d = t453;
    *(uint8_t*)0x7fff001fef0c = t454;
    *(uint8_t*)0x7fff001fef0b = t455;
    *(uint8_t*)0x7fff001fef0a = t456;
    *(uint8_t*)0x7fff001fef09 = t457;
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
    *(uint8_t*)0x7fff001fef37 = t458;
    *(uint8_t*)0x7fff001fef36 = t459;
    *(uint8_t*)0x7fff001fef35 = t460;
    *(uint8_t*)0x7fff001fef34 = t461;
    *(uint8_t*)0x7fff001fef33 = t462;
    *(uint8_t*)0x7fff001fef32 = t463;
    *(uint8_t*)0x7fff001fef31 = t464;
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
    *(uint8_t*)0x7fff001fef67 = t465;
    *(uint8_t*)0x7fff001fef66 = t466;
    *(uint8_t*)0x7fff001fef65 = t467;
    *(uint8_t*)0x7fff001fef64 = t468;
    *(uint8_t*)0x7fff001fef63 = t469;
    *(uint8_t*)0x7fff001fef62 = t470;
    *(uint8_t*)0x7fff001fef61 = t471;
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
    *(uint8_t*)0x7fff001fef7f = t472;
    *(uint8_t*)0x7fff001fef7e = t473;
    *(uint8_t*)0x7fff001fef7d = t474;
    *(uint8_t*)0x7fff001fef7c = t475;
    *(uint8_t*)0x7fff001fef7b = t476;
    *(uint8_t*)0x7fff001fef7a = t477;
    *(uint8_t*)0x7fff001fef79 = t478;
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
    *(uint8_t*)0x7fff001fefbf = t479;
    *(uint8_t*)0x7fff001fefbe = t480;
    *(uint8_t*)0x7fff001fefbd = t481;
    *(uint8_t*)0x7fff001fefbc = t482;
    *(uint8_t*)0x7fff001fefbb = t483;
    *(uint8_t*)0x7fff001fefba = t484;
    *(uint8_t*)0x7fff001fefb9 = t485;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803b872f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180865876: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180865887: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1807749b3: push rbp
    *(uint8_t*)0x7fff001fee37 = t479;
    *(uint8_t*)0x7fff001fee36 = t480;
    *(uint8_t*)0x7fff001fee35 = t481;
    *(uint8_t*)0x7fff001fee34 = t482;
    *(uint8_t*)0x7fff001fee33 = t483;
    *(uint8_t*)0x7fff001fee32 = t484;
    *(uint8_t*)0x7fff001fee31 = t485;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807749c6: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x1807749fc: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2845;

    // 0x180774a00: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180774a0b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2874;

    // 0x180774a18: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2820;

    // 0x180774a99: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3054;

    // 0x180774aa3: mov dword ptr [rbp - 0xac], ecx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint32_t*)0x7fff001fed84 = 0x1;

    // 0x180774ab9: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2975;

    // 0x180774ae2: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v3043;

    // 0x180774af5: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3176;

    // 0x180774aff: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3194;

    // 0x180774b48: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3278;

    // 0x180774b55: mov dword ptr [rbp - 0xa8], esi
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x1;
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x180774b60: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3309;

    // 0x180774b70: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x2f;
    *(uint8_t*)0x7fff001fee16 = 0x45;
    *(uint8_t*)0x7fff001fee15 = 0x20;
    *(uint8_t*)0x7fff001fee14 = 0x51;
    *(uint8_t*)0x7fff001fee13 = 0x2f;
    *(uint8_t*)0x7fff001fee12 = 0x7f;
    *(uint8_t*)0x7fff001fee11 = 0x78;
    *(uint64_t*)0x7fff001fee10 = v3331;

    // 0x180774b81: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xb40bc987852199ee;

    // 0x180774b8b: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3361;

    // 0x180774b9b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xfeb83f453e115d26;

    // 0x180774ba1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3393;

    // 0x180774baf: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xfeb83f453e115d25;

    // 0x180774bb6: mov byte ptr [rbp - 4], r13b
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x180774c40: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t486;
    *(uint8_t*)0x7fff001fedf6 = t487;
    *(uint8_t*)0x7fff001fedf5 = t488;
    *(uint8_t*)0x7fff001fedf4 = t489;
    *(uint8_t*)0x7fff001fedf3 = t490;
    *(uint8_t*)0x7fff001fedf2 = t491;
    *(uint8_t*)0x7fff001fedf1 = t492;
    *(uint64_t*)0x7fff001fedf0 = v3470;

    // 0x180774c66: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t493;
    *(uint8_t*)0x7fff001fede6 = t494;
    *(uint8_t*)0x7fff001fede5 = t495;
    *(uint8_t*)0x7fff001fede4 = t496;
    *(uint8_t*)0x7fff001fede3 = t497;
    *(uint8_t*)0x7fff001fede2 = t498;
    *(uint8_t*)0x7fff001fede1 = t499;
    *(uint64_t*)0x7fff001fede0 = v3517;

    // 0x180774cd5: cmp r13, rcx
    *(bytes<0>*)<sym> = t500;

    // 0x180774ce5: and edi, r15d
    *(bytes<0>*)<sym> = t501;

    // 0x180774ce8: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t502;
    *(uint8_t*)0x7fff001fed9e = t503;
    *(uint8_t*)0x7fff001fed9d = t504;
    *(uint8_t*)0x7fff001fed9c = t505;
    *(uint8_t*)0x7fff001fed9b = t506;
    *(uint8_t*)0x7fff001fed9a = t507;
    *(uint8_t*)0x7fff001fed99 = t508;
    *(uint64_t*)0x7fff001fed98 = v3763;

    // 0x180774cfd: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v3492;

    // 0x180774d08: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t509;
    *(uint8_t*)0x7fff001fec96 = t510;
    *(uint8_t*)0x7fff001fec95 = t511;
    *(uint8_t*)0x7fff001fec94 = t512;
    *(uint8_t*)0x7fff001fec93 = t513;
    *(uint8_t*)0x7fff001fec92 = t514;
    *(uint8_t*)0x7fff001fec91 = t515;
    *(uint64_t*)0x7fff001fec90 = v3798;

    // 0x180774d12: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x15;
    *(uint8_t*)0x7fff001fed5e = 0xbd;
    *(uint8_t*)0x7fff001fed5d = 0x35;
    *(uint8_t*)0x7fff001fed5c = 0x30;
    *(uint8_t*)0x7fff001fed5b = 0x7c;
    *(uint8_t*)0x7fff001fed5a = 0xf6;
    *(uint8_t*)0x7fff001fed59 = 0xad;
    *(uint64_t*)0x7fff001fed58 = v3817;

    // 0x180774d1d: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t516;
    *(uint8_t*)0x7fff001fecd6 = t517;
    *(uint8_t*)0x7fff001fecd5 = t518;
    *(uint8_t*)0x7fff001fecd4 = t519;
    *(uint8_t*)0x7fff001fecd3 = t520;
    *(uint8_t*)0x7fff001fecd2 = t521;
    *(uint8_t*)0x7fff001fecd1 = t522;
    *(uint64_t*)0x7fff001fecd0 = v3830;

    // 0x180774d28: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t523;
    *(uint8_t*)0x7fff001fedae = t524;
    *(uint8_t*)0x7fff001fedad = t525;
    *(uint8_t*)0x7fff001fedac = t526;
    *(uint8_t*)0x7fff001fedab = t527;
    *(uint8_t*)0x7fff001fedaa = t528;
    *(uint8_t*)0x7fff001feda9 = t529;
    *(uint64_t*)0x7fff001feda8 = v3843;

    // 0x180774d36: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t530;
    *(uint8_t*)0x7fff001fecbe = t531;
    *(uint8_t*)0x7fff001fecbd = t532;
    *(uint8_t*)0x7fff001fecbc = t533;
    *(uint8_t*)0x7fff001fecbb = t534;
    *(uint8_t*)0x7fff001fecba = t535;
    *(uint8_t*)0x7fff001fecb9 = t536;
    *(uint64_t*)0x7fff001fecb8 = v3856;

    // 0x180774d44: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t537;
    *(uint8_t*)0x7fff001fecde = t538;
    *(uint8_t*)0x7fff001fecdd = t539;
    *(uint8_t*)0x7fff001fecdc = t540;
    *(uint8_t*)0x7fff001fecdb = t541;
    *(uint8_t*)0x7fff001fecda = t542;
    *(uint8_t*)0x7fff001fecd9 = t543;
    *(uint64_t*)0x7fff001fecd8 = v3869;

    // 0x180774d60: mov qword ptr [rbp - 0x180], r14
    *(uint8_t*)0x7fff001fecb7 = t544;
    *(uint8_t*)0x7fff001fecb6 = t545;
    *(uint8_t*)0x7fff001fecb5 = t546;
    *(uint8_t*)0x7fff001fecb4 = t547;
    *(uint8_t*)0x7fff001fecb3 = t548;
    *(uint8_t*)0x7fff001fecb2 = t549;
    *(uint8_t*)0x7fff001fecb1 = t550;
    *(uint64_t*)0x7fff001fecb0 = v3886;

    // 0x180774d75: mov qword ptr [rbp - 0x188], r15
    *(uint8_t*)0x7fff001fecaf = t551;
    *(uint8_t*)0x7fff001fecae = t552;
    *(uint8_t*)0x7fff001fecad = t553;
    *(uint8_t*)0x7fff001fecac = t554;
    *(uint8_t*)0x7fff001fecab = t555;
    *(uint8_t*)0x7fff001fecaa = t556;
    *(uint8_t*)0x7fff001feca9 = t557;
    *(uint64_t*)0x7fff001feca8 = v3901;

    // 0x180774d83: mov qword ptr [rbp - 0x198], r15
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3914;

    // 0x180774d91: mov qword ptr [rbp - 0x190], r15
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3927;

    // 0x180774d98: mov qword ptr [rbx + r9], r14
    *(uint8_t*)0x7fff001fed47 = t558;
    *(uint8_t*)0x7fff001fed46 = t559;
    *(uint8_t*)0x7fff001fed45 = t560;
    *(uint8_t*)0x7fff001fed44 = t561;
    *(uint8_t*)0x7fff001fed43 = t562;
    *(uint8_t*)0x7fff001fed42 = t563;
    *(uint8_t*)0x7fff001fed41 = t564;
    *(uint64_t*)0x7fff001fed40 = v3899;

    // 0x180774dbc: cmp r9, r8
    *(bytes<0>*)<sym> = 0x8;

    // 0x180774df8: mov qword ptr [r14 + rbx], rdi
    *(uint8_t*)0x7fff001fed47 = t565;
    *(uint8_t*)0x7fff001fed46 = t566;
    *(uint8_t*)0x7fff001fed45 = t567;
    *(uint8_t*)0x7fff001fed44 = t568;
    *(uint8_t*)0x7fff001fed43 = t569;
    *(uint8_t*)0x7fff001fed42 = t570;
    *(uint8_t*)0x7fff001fed41 = t571;
    *(uint64_t*)0x7fff001fed40 = v3882;

    // 0x180774e4b: movdqu xmm0, xmmword ptr [r14 + rbx]
    *(bytes<0>*)<sym> = t572;

    // 0x180774e66: cmp rbx, 0x10
    *(bytes<0>*)<sym> = 0x400;

    // 0x180774e92: movdqu xmmword ptr [r11 + r14], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint8_t*)0x7fff001fed47 = v4059;
    *(uint8_t*)0x7fff001fed46 = v4060;
    *(uint8_t*)0x7fff001fed45 = v4061;
    *(uint8_t*)0x7fff001fed44 = v4062;
    *(uint8_t*)0x7fff001fed43 = v4063;
    *(uint8_t*)0x7fff001fed42 = v4064;
    *(uint8_t*)0x7fff001fed41 = v4065;
    *(uint128_t*)0x7fff001fed40 = v4162;

    // 0x180774ed9: mov edi, dword ptr [rdi + rbx]
    *(bytes<0>*)<sym> = t573;

    // 0x180774ef1: cmp r9, qword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x20;

    // 0x180774f27: mov dword ptr [r8 + rax], edi
    *(uint8_t*)0x7fff001fed43 = t569;
    *(uint8_t*)0x7fff001fed42 = t570;
    *(uint8_t*)0x7fff001fed41 = t571;
    *(uint32_t*)0x7fff001fed40 = v4356;

    // 0x180774f81: cmp r8, rdi
    *(bytes<0>*)<sym> = t574;

    // 0x180774f84: mov edi, edx
    *(bytes<0>*)<sym> = t575;

    // 0x180774f86: adc edi, 0
    *(bytes<0>*)<sym> = t576;

    // 0x180774fc0: cmp r8, rdi
    *(bytes<0>*)<sym> = t577;

    // 0x180774fc3: adc r9d, 0
    *(bytes<0>*)<sym> = t578;

    // 0x18077500b: cmp rdi, rcx
    *(bytes<0>*)<sym> = t579;

    // 0x18077500e: adc edx, 0
    *(bytes<0>*)<sym> = t580;

    // 0x18077508d: cmp r10, rcx
    *(bytes<0>*)<sym> = t581;

    // 0x180775093: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = t582;
    *(uint8_t*)0x7fff001fee2b = t582;

    // 0x1807750c5: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t583;
    *(uint8_t*)0x7fff001fedee = t584;
    *(uint8_t*)0x7fff001feded = t585;
    *(uint8_t*)0x7fff001fedec = t586;
    *(uint8_t*)0x7fff001fedeb = t587;
    *(uint8_t*)0x7fff001fedea = t588;
    *(uint8_t*)0x7fff001fede9 = t589;
    *(uint64_t*)0x7fff001fede8 = v4853;

    // 0x1807750d6: cmp r15, rcx
    *(bytes<0>*)<sym> = t590;

    // 0x1807750e0: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4986;

    // 0x180775113: mov ecx, r11d
    *(bytes<0>*)<sym> = t591;

    // 0x180775125: cmp r15, r10
    *(bytes<0>*)<sym> = t592;

    // 0x18077512c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t593;
    *(uint8_t*)0x7fff001fee0e = t594;
    *(uint8_t*)0x7fff001fee0d = t595;
    *(uint8_t*)0x7fff001fee0c = t596;
    *(uint8_t*)0x7fff001fee0b = t597;
    *(uint8_t*)0x7fff001fee0a = t598;
    *(uint8_t*)0x7fff001fee09 = t599;
    *(uint64_t*)0x7fff001fee08 = v5079;

    // 0x180775138: mov dword ptr [rbp - 0xa4], ebx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = t600;
    *(uint32_t*)0x7fff001fed8c = t601;

    // 0x18077513e: movzx r15d, cl
    *(bytes<0>*)<sym> = t602;
    *(bytes<0>*)<sym> = t603;

    // 0x180775142: and r15d, ebx
    *(bytes<0>*)<sym> = t604;

    // 0x180775149: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t605;
    *(uint8_t*)0x7fff001fee26 = t606;
    *(uint8_t*)0x7fff001fee25 = t607;
    *(uint8_t*)0x7fff001fee24 = t608;
    *(uint8_t*)0x7fff001fee23 = t609;
    *(uint8_t*)0x7fff001fee22 = t610;
    *(uint8_t*)0x7fff001fee21 = t611;
    *(uint64_t*)0x7fff001fee20 = v5108;

    // 0x18077517c: cmp r9, rax
    *(bytes<0>*)<sym> = t612;

    // 0x18077517f: adc ecx, 0
    *(bytes<0>*)<sym> = t613;

    // 0x180775198: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5217;

    // 0x1807751c6: cmp rdx, rax
    *(bytes<0>*)<sym> = t614;

    // 0x1807751c9: mov r11d, ecx
    *(bytes<0>*)<sym> = t615;

    // 0x1807751cc: adc r11d, -1
    *(bytes<0>*)<sym> = t616;

    // 0x1807751fa: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t617;
    *(uint8_t*)0x7fff001fee06 = t618;
    *(uint8_t*)0x7fff001fee05 = t619;
    *(uint8_t*)0x7fff001fee04 = t620;
    *(uint8_t*)0x7fff001fee03 = t621;
    *(uint8_t*)0x7fff001fee02 = t622;
    *(uint8_t*)0x7fff001fee01 = t623;
    *(uint64_t*)0x7fff001fee00 = v4589;

    // 0x180775207: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t624;
    *(uint8_t*)0x7fff001fece6 = t625;
    *(uint8_t*)0x7fff001fece5 = t626;
    *(uint8_t*)0x7fff001fece4 = t627;
    *(uint8_t*)0x7fff001fece3 = t628;
    *(uint8_t*)0x7fff001fece2 = t629;
    *(uint8_t*)0x7fff001fece1 = t630;
    *(uint64_t*)0x7fff001fece0 = v5166;

    // 0x180775214: cmp rdi, r8
    *(bytes<0>*)<sym> = t631;

    // 0x180775217: mov esi, ecx
    *(bytes<0>*)<sym> = t615;

    // 0x180775219: adc esi, 0
    *(bytes<0>*)<sym> = t632;

    // 0x18077521c: cmp r8, 1
    *(bytes<0>*)<sym> = t633;

    // 0x180775220: adc esi, -1
    *(bytes<0>*)<sym> = t634;

    // 0x180775223: sub esi, r10d
    *(bytes<0>*)<sym> = t635;

    // 0x180775232: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18077523c: shr r9d, 0x1d
    *(bytes<0>*)<sym> = t636;

    // 0x180775240: and r9d, 1
    *(bytes<0>*)<sym> = t637;

    // 0x180775259: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t638;
    *(uint8_t*)0x7fff001fecee = t639;
    *(uint8_t*)0x7fff001feced = t640;
    *(uint8_t*)0x7fff001fecec = t641;
    *(uint8_t*)0x7fff001feceb = t642;
    *(uint8_t*)0x7fff001fecea = t643;
    *(uint8_t*)0x7fff001fece9 = t644;
    *(uint64_t*)0x7fff001fece8 = v5526;

    // 0x180775260: cmp rax, r8
    *(bytes<0>*)<sym> = t645;

    // 0x180775263: adc r10d, 0
    *(bytes<0>*)<sym> = t646;

    // 0x180775267: cmp r8, 1
    *(bytes<0>*)<sym> = t647;

    // 0x18077526b: adc r10d, -1
    *(bytes<0>*)<sym> = t648;

    // 0x18077526f: sub r10d, ecx
    *(bytes<0>*)<sym> = t649;

    // 0x180775272: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t650;
    *(uint8_t*)0x7fff001fecfe = t651;
    *(uint8_t*)0x7fff001fecfd = t652;
    *(uint8_t*)0x7fff001fecfc = t653;
    *(uint8_t*)0x7fff001fecfb = t654;
    *(uint8_t*)0x7fff001fecfa = t655;
    *(uint8_t*)0x7fff001fecf9 = t656;
    *(uint64_t*)0x7fff001fecf8 = v5579;

    // 0x180775283: shr r8d, 0x1d
    *(bytes<0>*)<sym> = t657;

    // 0x180775287: and r8d, 1
    *(bytes<0>*)<sym> = t658;

    // 0x180775386: movzx edi, r8b
    *(bytes<0>*)<sym> = t659;
    *(bytes<0>*)<sym> = t660;

    // 0x18077538a: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t661;
    *(uint8_t*)0x7fff001fed66 = t662;
    *(uint8_t*)0x7fff001fed65 = t663;
    *(uint8_t*)0x7fff001fed64 = t664;
    *(uint8_t*)0x7fff001fed63 = t665;
    *(uint8_t*)0x7fff001fed62 = t666;
    *(uint8_t*)0x7fff001fed61 = t667;
    *(uint64_t*)0x7fff001fed60 = v5937;

    // 0x1807753f2: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t668;
    *(uint8_t*)0x7fff001fecf6 = t669;
    *(uint8_t*)0x7fff001fecf5 = t670;
    *(uint8_t*)0x7fff001fecf4 = t671;
    *(uint8_t*)0x7fff001fecf3 = t672;
    *(uint8_t*)0x7fff001fecf2 = t673;
    *(uint8_t*)0x7fff001fecf1 = t674;
    *(uint64_t*)0x7fff001fecf0 = v6060;

    // 0x180775424: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6114;

    // 0x1807754b3: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6278;

    // 0x1807754c1: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6295;

    // 0x1807754db: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t675;
    *(uint8_t*)0x7fff001fed2e = t676;
    *(uint8_t*)0x7fff001fed2d = t677;
    *(uint8_t*)0x7fff001fed2c = t678;
    *(uint8_t*)0x7fff001fed2b = t679;
    *(uint8_t*)0x7fff001fed2a = t680;
    *(uint8_t*)0x7fff001fed29 = t681;
    *(uint64_t*)0x7fff001fed28 = v6333;

    // 0x1807754e5: mov ebx, eax
    *(bytes<0>*)<sym> = t682;

    // 0x1807754e7: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = t683;
    *(uint32_t*)0x7fff001fed90 = t682;

    // 0x180775534: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6439;

    // 0x180775586: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t684;
    *(uint8_t*)0x7fff001fed36 = t685;
    *(uint8_t*)0x7fff001fed35 = t686;
    *(uint8_t*)0x7fff001fed34 = t687;
    *(uint8_t*)0x7fff001fed33 = t688;
    *(uint8_t*)0x7fff001fed32 = t689;
    *(uint8_t*)0x7fff001fed31 = t690;
    *(uint64_t*)0x7fff001fed30 = v6541;

    // 0x180775590: mov edx, ecx
    *(bytes<0>*)<sym> = t691;

    // 0x180775592: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t692;
    *(uint32_t*)0x7fff001fed94 = t691;

    // 0x1807755c7: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = t693;
    *(uint8_t*)0x7fff001fed06 = t694;
    *(uint8_t*)0x7fff001fed05 = t695;
    *(uint8_t*)0x7fff001fed04 = t696;
    *(uint8_t*)0x7fff001fed03 = t697;
    *(uint8_t*)0x7fff001fed02 = t698;
    *(uint8_t*)0x7fff001fed01 = t699;
    *(uint64_t*)0x7fff001fed00 = v6622;

    // 0x180775648: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6776;

    // 0x18077566a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x7b62899258ac92e6;

    // 0x180775670: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1807756af: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x45a215164c696f4;

    // 0x1807756b6: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1807756f6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x138334084c1ef407;

    // 0x1807756fc: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x18077575a: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7090;

    // 0x180775761: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7094;

    // 0x1807757a6: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7199;

    // 0x1807757ad: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t700;
    *(uint8_t*)0x7fff001fede6 = t701;
    *(uint8_t*)0x7fff001fede5 = t702;
    *(uint8_t*)0x7fff001fede4 = t703;
    *(uint8_t*)0x7fff001fede3 = t704;
    *(uint8_t*)0x7fff001fede2 = t705;
    *(uint8_t*)0x7fff001fede1 = t706;
    *(uint64_t*)0x7fff001fede0 = v7221;

    // 0x18077581a: movzx eax, al
    *(bytes<0>*)<sym> = t707;
    *(bytes<0>*)<sym> = t708;

    // 0x180775820: and ecx, eax
    *(bytes<0>*)<sym> = t709;

    // 0x18077584e: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7083;

    // 0x180775858: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7424;

    // 0x18077585f: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t710;
    *(uint8_t*)0x7fff001fedbe = t711;
    *(uint8_t*)0x7fff001fedbd = t712;
    *(uint8_t*)0x7fff001fedbc = t713;
    *(uint8_t*)0x7fff001fedbb = t714;
    *(uint8_t*)0x7fff001fedba = t715;
    *(uint8_t*)0x7fff001fedb9 = t716;
    *(uint64_t*)0x7fff001fedb8 = v7442;

    // 0x18077586d: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t717;
    *(uint8_t*)0x7fff001fedf6 = t718;
    *(uint8_t*)0x7fff001fedf5 = t719;
    *(uint8_t*)0x7fff001fedf4 = t720;
    *(uint8_t*)0x7fff001fedf3 = t721;
    *(uint8_t*)0x7fff001fedf2 = t722;
    *(uint8_t*)0x7fff001fedf1 = t723;
    *(uint64_t*)0x7fff001fedf0 = v7466;

    // 0x18077587c: cmp r15, rax
    *(bytes<0>*)<sym> = t724;

    // 0x18077587f: adc esi, 0
    *(bytes<0>*)<sym> = t725;

    // 0x180775882: cmp rcx, 1
    *(bytes<0>*)<sym> = t726;

    // 0x180775886: adc esi, -1
    *(bytes<0>*)<sym> = t727;

    // 0x180775889: sub esi, edx
    *(bytes<0>*)<sym> = t728;

    // 0x1807758a7: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7571;

    // 0x1807758b6: mov ecx, ebx
    *(bytes<0>*)<sym> = t729;

    // 0x1807758d6: cmp rcx, rax
    *(bytes<0>*)<sym> = t730;

    // 0x1807758ea: cmp rcx, r8
    *(bytes<0>*)<sym> = t731;

    // 0x1807758ed: sbb esi, 0
    *(bytes<0>*)<sym> = t732;

    // 0x180775902: mov esi, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t733;

    // 0x18077591d: cmp rsi, rax
    *(bytes<0>*)<sym> = t734;

    // 0x180775927: cmp rax, rcx
    *(bytes<0>*)<sym> = t735;

    // 0x18077592a: sbb edi, 0
    *(bytes<0>*)<sym> = t736;

    // 0x1807759a1: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t737;
    *(uint8_t*)0x7fff001fedae = t738;
    *(uint8_t*)0x7fff001fedad = t739;
    *(uint8_t*)0x7fff001fedac = t740;
    *(uint8_t*)0x7fff001fedab = t741;
    *(uint8_t*)0x7fff001fedaa = t742;
    *(uint8_t*)0x7fff001feda9 = t743;
    *(uint64_t*)0x7fff001feda8 = v7951;

    // 0x1807759d2: and ecx, 0xd9a48f2
    *(bytes<0>*)<sym> = t744;

    // 0x1807759dd: cmp r15, r10
    *(bytes<0>*)<sym> = t745;

    // 0x1807759e3: or edx, ecx
    *(bytes<0>*)<sym> = t746;

    // 0x1807759e5: cmp r10, r9
    *(bytes<0>*)<sym> = t747;

    // 0x1807759f3: mov qword ptr [r9], rcx
    *(uint8_t*)0x7fff001fee47 = t748;
    *(uint8_t*)0x7fff001fee46 = t749;
    *(uint8_t*)0x7fff001fee45 = t750;
    *(uint8_t*)0x7fff001fee44 = t751;
    *(uint8_t*)0x7fff001fee43 = t752;
    *(uint8_t*)0x7fff001fee42 = t753;
    *(uint8_t*)0x7fff001fee41 = t754;
    *(uint64_t*)0x7fff001fee40 = v8078;

    // 0x1807759fa: mov qword ptr [r9 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t755;
    *(uint8_t*)0x7fff001fee4e = t756;
    *(uint8_t*)0x7fff001fee4d = t757;
    *(uint8_t*)0x7fff001fee4c = t758;
    *(uint8_t*)0x7fff001fee4b = t759;
    *(uint8_t*)0x7fff001fee4a = t760;
    *(uint8_t*)0x7fff001fee49 = t761;
    *(uint64_t*)0x7fff001fee48 = v8091;

    // 0x1807759fe: adc eax, 0
    *(bytes<0>*)<sym> = t762;

    // 0x180775a01: mov qword ptr [r9 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t763;
    *(uint8_t*)0x7fff001fee7e = t764;
    *(uint8_t*)0x7fff001fee7d = t765;
    *(uint8_t*)0x7fff001fee7c = t766;
    *(uint8_t*)0x7fff001fee7b = t767;
    *(uint8_t*)0x7fff001fee7a = t768;
    *(uint8_t*)0x7fff001fee79 = t769;
    *(uint64_t*)0x7fff001fee78 = v7876;

    // 0x180775a05: sub eax, edx
    *(bytes<0>*)<sym> = t770;

    // 0x180775a07: add eax, 0x6cd2479
    *(bytes<0>*)<sym> = t771;

    // 0x180775a6c: cmp r12, rdi
    *(bytes<0>*)<sym> = t772;

    // 0x180775a79: adc eax, 0
    *(bytes<0>*)<sym> = t773;

    // 0x180775a7c: mov qword ptr [r9 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t774;
    *(uint8_t*)0x7fff001feebe = t775;
    *(uint8_t*)0x7fff001feebd = t776;
    *(uint8_t*)0x7fff001feebc = t777;
    *(uint8_t*)0x7fff001feebb = t778;
    *(uint8_t*)0x7fff001feeba = t779;
    *(uint8_t*)0x7fff001feeb9 = t780;
    *(uint64_t*)0x7fff001feeb8 = v8227;

    // 0x180775ad8: mov qword ptr [r9 + 0x80], r12
    *(uint8_t*)0x7fff001feec7 = t781;
    *(uint8_t*)0x7fff001feec6 = t782;
    *(uint8_t*)0x7fff001feec5 = t783;
    *(uint8_t*)0x7fff001feec4 = t784;
    *(uint8_t*)0x7fff001feec3 = t785;
    *(uint8_t*)0x7fff001feec2 = t786;
    *(uint8_t*)0x7fff001feec1 = t787;
    *(uint64_t*)0x7fff001feec0 = v8442;

    // 0x180775b14: mov qword ptr [r9 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t788;
    *(uint8_t*)0x7fff001fef0e = t789;
    *(uint8_t*)0x7fff001fef0d = t790;
    *(uint8_t*)0x7fff001fef0c = t791;
    *(uint8_t*)0x7fff001fef0b = t792;
    *(uint8_t*)0x7fff001fef0a = t793;
    *(uint8_t*)0x7fff001fef09 = t794;
    *(uint64_t*)0x7fff001fef08 = v8536;

    // 0x180775b31: mov qword ptr [r9 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8571;

    // 0x180775b51: mov qword ptr [r9 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t795;
    *(uint8_t*)0x7fff001fef66 = t796;
    *(uint8_t*)0x7fff001fef65 = t797;
    *(uint8_t*)0x7fff001fef64 = t798;
    *(uint8_t*)0x7fff001fef63 = t799;
    *(uint8_t*)0x7fff001fef62 = t800;
    *(uint8_t*)0x7fff001fef61 = t801;
    *(uint64_t*)0x7fff001fef60 = v8608;

    // 0x180775b69: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t802;
    *(uint8_t*)0x7fff001fefb6 = t803;
    *(uint8_t*)0x7fff001fefb5 = t804;
    *(uint8_t*)0x7fff001fefb4 = t805;
    *(uint8_t*)0x7fff001fefb3 = t806;
    *(uint8_t*)0x7fff001fefb2 = t807;
    *(uint8_t*)0x7fff001fefb1 = t808;
    *(uint64_t*)0x7fff001fefb0 = v8641;

    // 0x180775b70: pshufd xmm1, xmm0, 0xee
    *(bytes<0>*)<sym> = t809;

    // 0x180775b93: mov eax, dword ptr [rbp - 0xa4]
    *(bytes<0>*)<sym> = t601;

    // 0x180775bae: mov ebx, eax
    *(bytes<0>*)<sym> = t810;

    // 0x180775bbf: and r8d, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t811;

    // 0x180775bca: mov esi, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t682;

    // 0x180775c31: mov qword ptr [r9 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t812;
    *(uint8_t*)0x7fff001fefce = t813;
    *(uint8_t*)0x7fff001fefcd = t814;
    *(uint8_t*)0x7fff001fefcc = t815;
    *(uint8_t*)0x7fff001fefcb = t816;
    *(uint8_t*)0x7fff001fefca = t817;
    *(uint8_t*)0x7fff001fefc9 = t818;
    *(uint64_t*)0x7fff001fefc8 = v8890;

    // 0x180775c38: mov qword ptr [r9 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t819;
    *(uint8_t*)0x7fff001fefc6 = t820;
    *(uint8_t*)0x7fff001fefc5 = t821;
    *(uint8_t*)0x7fff001fefc4 = t822;
    *(uint8_t*)0x7fff001fefc3 = t823;
    *(uint8_t*)0x7fff001fefc2 = t824;
    *(uint8_t*)0x7fff001fefc1 = t825;
    *(uint64_t*)0x7fff001fefc0 = v8882;

    // 0x180775c96: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t826;
    *(uint8_t*)0x7fff001fefde = t827;
    *(uint8_t*)0x7fff001fefdd = t828;
    *(uint8_t*)0x7fff001fefdc = t829;
    *(uint8_t*)0x7fff001fefdb = t830;
    *(uint8_t*)0x7fff001fefda = t831;
    *(uint8_t*)0x7fff001fefd9 = t832;
    *(uint64_t*)0x7fff001fefd8 = v9004;

    // 0x1804003ca: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x3;
    *(uint64_t*)0x7fff001fee38 = 0x1804003cf;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t833;

    // 0x1804003d7: call 0x1801a3aec
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x3;
    *(uint64_t*)0x7fff001feff8 = 0x1804003dc;

    // 0x1801a3aec: push r14
    *(uint8_t*)0x7fff001feff7 = t834;
    *(uint8_t*)0x7fff001feff6 = t835;
    *(uint8_t*)0x7fff001feff5 = t836;
    *(uint8_t*)0x7fff001feff4 = t837;
    *(uint8_t*)0x7fff001feff3 = t838;
    *(uint8_t*)0x7fff001feff2 = t839;
    *(uint8_t*)0x7fff001feff1 = t840;
    *(uint64_t*)0x7fff001feff0 = v9213;

    // 0x1801a3aee: push rsi
    *(uint8_t*)0x7fff001fefef = t841;
    *(uint8_t*)0x7fff001fefee = t842;
    *(uint8_t*)0x7fff001fefed = t843;
    *(uint8_t*)0x7fff001fefec = t844;
    *(uint8_t*)0x7fff001fefeb = t845;
    *(uint8_t*)0x7fff001fefea = t846;
    *(uint8_t*)0x7fff001fefe9 = t847;
    *(uint64_t*)0x7fff001fefe8 = v9229;

    // 0x1801a3aef: push rdi
    *(uint8_t*)0x7fff001fefe7 = t848;
    *(uint8_t*)0x7fff001fefe6 = t849;
    *(uint8_t*)0x7fff001fefe5 = t850;
    *(uint8_t*)0x7fff001fefe4 = t851;
    *(uint8_t*)0x7fff001fefe3 = t852;
    *(uint8_t*)0x7fff001fefe2 = t853;
    *(uint8_t*)0x7fff001fefe1 = t854;
    *(uint64_t*)0x7fff001fefe0 = v9187;

    // 0x1801a3af0: push rbx
    *(uint8_t*)0x7fff001fefdf = t855;
    *(uint8_t*)0x7fff001fefde = t856;
    *(uint8_t*)0x7fff001fefdd = t857;
    *(uint8_t*)0x7fff001fefdc = t858;
    *(uint8_t*)0x7fff001fefdb = t859;
    *(uint8_t*)0x7fff001fefda = t860;
    *(uint8_t*)0x7fff001fefd9 = t861;
    *(uint64_t*)0x7fff001fefd8 = v9221;

    // 0x1801a3bae: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x1a;
    *(uint8_t*)0x7fff001fefa9 = 0x3b;
    *(uint64_t*)0x7fff001fefa8 = 0x1801a3bb1;

    // 0xbde35847adad6ce2: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t862;
    *(uint8_t*)0x35994c57bb6bd460 = t862;

    // 0xbde35847adad6ce4: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t863;
    *(uint8_t*)0x35994c57bb6bd460 = t863;

    // 0xbde35847adad6ce6: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t864;
    *(uint8_t*)0x35994c57bb6bd460 = t864;

    // 0xbde35847adad6ce8: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t865;
    *(uint8_t*)0x35994c57bb6bd460 = t865;

    // 0xbde35847adad6cea: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t866;
    *(uint8_t*)0x35994c57bb6bd460 = t866;

    // 0xbde35847adad6cec: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t867;
    *(uint8_t*)0x35994c57bb6bd460 = t867;

    // 0xbde35847adad6cee: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t868;
    *(uint8_t*)0x35994c57bb6bd460 = t868;

    // 0xbde35847adad6cf0: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t869;
    *(uint8_t*)0x35994c57bb6bd460 = t869;

    // 0xbde35847adad6cf2: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t870;
    *(uint8_t*)0x35994c57bb6bd460 = t870;

    // 0xbde35847adad6cf4: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t871;
    *(uint8_t*)0x35994c57bb6bd460 = t871;

    // 0xbde35847adad6cf6: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t872;
    *(uint8_t*)0x35994c57bb6bd460 = t872;

    // 0xbde35847adad6cf8: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t873;
    *(uint8_t*)0x35994c57bb6bd460 = t873;

    // 0xbde35847adad6cfa: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t874;
    *(uint8_t*)0x35994c57bb6bd460 = t874;

    // 0xbde35847adad6cfc: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t875;
    *(uint8_t*)0x35994c57bb6bd460 = t875;

    // 0xbde35847adad6cfe: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t876;
    *(uint8_t*)0x35994c57bb6bd460 = t876;

    // 0xbde35847adad6d00: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t877;
    *(uint8_t*)0x35994c57bb6bd460 = t877;

    // 0xbde35847adad6d02: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t878;
    *(uint8_t*)0x35994c57bb6bd460 = t878;

    // 0xbde35847adad6d04: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t879;
    *(uint8_t*)0x35994c57bb6bd460 = t879;

    // 0xbde35847adad6d06: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t880;
    *(uint8_t*)0x35994c57bb6bd460 = t880;

    // 0xbde35847adad6d08: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t881;
    *(uint8_t*)0x35994c57bb6bd460 = t881;

    // 0xbde35847adad6d0a: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t882;
    *(uint8_t*)0x35994c57bb6bd460 = t882;

    // 0xbde35847adad6d0c: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t883;
    *(uint8_t*)0x35994c57bb6bd460 = t883;

    // 0xbde35847adad6d0e: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t884;
    *(uint8_t*)0x35994c57bb6bd460 = t884;

    // 0xbde35847adad6d10: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t885;
    *(uint8_t*)0x35994c57bb6bd460 = t885;

    // 0xbde35847adad6d12: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t886;
    *(uint8_t*)0x35994c57bb6bd460 = t886;

    // 0xbde35847adad6d14: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t887;
    *(uint8_t*)0x35994c57bb6bd460 = t887;

    // 0xbde35847adad6d16: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t888;
    *(uint8_t*)0x35994c57bb6bd460 = t888;

    // 0xbde35847adad6d18: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t889;
    *(uint8_t*)0x35994c57bb6bd460 = t889;

    // 0xbde35847adad6d1a: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t890;
    *(uint8_t*)0x35994c57bb6bd460 = t890;

    // 0xbde35847adad6d1c: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t891;
    *(uint8_t*)0x35994c57bb6bd460 = t891;

    // 0xbde35847adad6d1e: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t892;
    *(uint8_t*)0x35994c57bb6bd460 = t892;

    // 0xbde35847adad6d20: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t893;
    *(uint8_t*)0x35994c57bb6bd460 = t893;

    // 0xbde35847adad6d22: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t894;
    *(uint8_t*)0x35994c57bb6bd460 = t894;

    // 0xbde35847adad6d24: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t895;
    *(uint8_t*)0x35994c57bb6bd460 = t895;

    // 0xbde35847adad6d26: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t896;
    *(uint8_t*)0x35994c57bb6bd460 = t896;

    // 0xbde35847adad6d28: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t897;
    *(uint8_t*)0x35994c57bb6bd460 = t897;

    // 0xbde35847adad6d2a: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t898;
    *(uint8_t*)0x35994c57bb6bd460 = t898;

    // 0xbde35847adad6d2c: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t899;
    *(uint8_t*)0x35994c57bb6bd460 = t899;

    // 0xbde35847adad6d2e: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t900;
    *(uint8_t*)0x35994c57bb6bd460 = t900;

    // 0xbde35847adad6d30: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t901;
    *(uint8_t*)0x35994c57bb6bd460 = t901;

    // 0xbde35847adad6d32: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t902;
    *(uint8_t*)0x35994c57bb6bd460 = t902;

    // 0xbde35847adad6d34: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t903;
    *(uint8_t*)0x35994c57bb6bd460 = t903;

    // 0xbde35847adad6d36: add byte ptr [rax], al
    *(uint8_t*)0x35994c57bb6bd460 = t904;
    *(uint8_t*)0x35994c57bb6bd460 = t904;
```
