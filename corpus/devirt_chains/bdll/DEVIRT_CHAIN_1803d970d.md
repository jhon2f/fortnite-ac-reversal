# Devirtualized pseudocode — chain bdll_1803d970d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d970d` |
| seed | `0xaa827b8ed7c7dd3f` |
| insns_emulated | `1383` |
| expected_insns | `1322` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803b8bc3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1203 |
| raw mem_writes | 1685 |
| stmts after lifting | 2888 |
| constant-only writes before fold | 1111 |
| constant-only writes after fold  | 1111 |
| byte-stores coalesced | 175 |
| stmts killed by DCE | 786 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff040
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2981)
    t2 = zext<?>(v2984)
    t3 = zext<?>(v2992)
    t4 = zext<?>(v2999)
    t5 = zext<?>(v3007)
    t6 = zext<?>(v3016)
    t7 = zext<?>(v3025)
    t8 = zext<?>(v3034)
    t9 = concat(0x0, ((v3051 == 1) ? 0x1 : 0x0))
   t10 = concat(0x0, (((~(v3068) & ~(v3072)) == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v3076)
   t12 = zext<?>(v3079)
   t13 = (v3088 << 0x19)
   t14 = (v3035 | v3090)
   t15 = zext<?>(v3104)
   t16 = zext<?>(v3107)
   t17 = zext<?>(v3115)
   t18 = zext<?>(v3118)
   t19 = concat(extract<63:8>(v2050), ((v3125 == 1) ? 0x1 : 0x0))
   t20 = concat(0x0, (((v3051 == 1) ? 0x1 : 0x0) & ((v3125 == 1) ? 0x1 : 0x0)))
   t21 = concat(0x0, (((~(v3145) & ~(v3149)) == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v3160)
   t23 = zext<?>(v3172)
   t24 = concat(0x0, ((v3167 == 1) ? 0x1 : 0x0))
   t25 = zext<?>(v3177)
   t26 = zext<?>(v3185)
   t27 = zext<?>(v3193)
   t28 = (v3194 << 0x32)
   t29 = (v3209 & v3097)
   t30 = (v3211 | v3202)
   t31 = (v3169 ^ v3236)
   t32 = (v3240 * v3236)
   t33 = (v3251 >> 0x3c)
   t34 = (v3260 >> 0x20)
   t35 = (v3262 >> (zext<64>(extract<7:0>(v3253)) & 0x3f))
   t36 = (v3278 ^ v3276)
   t37 = (v3282 * v3276)
   t38 = (v3293 >> 0x3c)
   t39 = (v3302 >> 0x20)
   t40 = (v3304 >> (zext<64>(extract<7:0>(v3295)) & 0x3f))
   t41 = (v3269 ^ v3247)
   t42 = (v3318 * v3236)
   t43 = (v3311 ^ v3289)
   t44 = (v3329 * v3276)
   t45 = (v3325 ^ v3336)
   t46 = (v3347 + v3340)
   t47 = (v3359 ^ v3357)
   t48 = (v3361 * v3357)
   t49 = (v3372 >> 0x3c)
   t50 = (v3381 >> 0x20)
   t51 = (v3383 >> (zext<64>(extract<7:0>(v3374)) & 0x3f))
   t52 = (v3390 ^ v3368)
   t53 = (v3397 * v3357)
   t54 = (v3404 ^ v3336)
   t55 = (v3415 ^ v3408)
   t56 = (v3426 ^ v3424)
   t57 = (v3439 * v3424)
   t58 = (v3450 >> 0x3c)
   t59 = (v3459 >> 0x20)
   t60 = (v3461 >> (zext<64>(extract<7:0>(v3452)) & 0x3f))
   t61 = (v3468 ^ v3446)
   t62 = (v3475 * v3424)
   t63 = (v3482 ^ v3336)
   t64 = (v3493 ^ v3486)
   t65 = (v3495 | v3417)
   t66 = concat(0x0, ((v3514 == 1) ? 0x1 : 0x0))
   t67 = (v3520 ^ v3518)
   t68 = (v3522 * v3518)
   t69 = (v3533 >> 0x3c)
   t70 = (v3542 >> 0x20)
   t71 = (v3544 >> (zext<64>(extract<7:0>(v3535)) & 0x3f))
   t72 = (v3551 ^ v3529)
   t73 = (v3558 * v3518)
   t74 = (v3565 ^ v3336)
   t75 = concat(0x0, ((v3591 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v3597)
   t77 = (v3598 * v3349)
   t78 = (v3816 - v3605)
   t79 = (v3826 + v3605)
   t80 = (v4009 - v4016)
   t81 = (v4032 + v4024)
   t82 = (v4068 ^ v4066)
   t83 = (v4070 * v4066)
   t84 = (v4081 >> 0x3c)
   t85 = (v4090 >> 0x20)
   t86 = (v4092 >> (zext<64>(extract<7:0>(v4083)) & 0x3f))
   t87 = (v4099 ^ v4077)
   t88 = (v4115 ^ v4113)
   t89 = (v4117 * v4113)
   t90 = (v4128 >> 0x3c)
   t91 = (v4137 >> 0x20)
   t92 = (v4139 >> (zext<64>(extract<7:0>(v4130)) & 0x3f))
   t93 = (v4106 * v4066)
   t94 = (v4146 ^ v4124)
   t95 = (v4157 * v4113)
   t96 = (v4164 ^ v4153)
   t97 = (v4177 ^ v4175)
   t98 = (v4179 * v4175)
   t99 = (v4190 >> 0x3c)
  t100 = (v4199 >> 0x20)
  t101 = (v4201 >> (zext<64>(extract<7:0>(v4192)) & 0x3f))
  t102 = (v4215 ^ v4168)
  t103 = (v4208 ^ v4186)
  t104 = (v4224 * v4175)
  t105 = (v4231 ^ v4153)
  t106 = (v4242 ^ v4235)
  t107 = (v4262 - v4058)
  t108 = (v4244 | v4217)
  t109 = concat(0xcc5467, ((v4307 == 1) ? 0x1 : 0x0))
  t110 = (v4324 ^ v4311)
  t111 = (v4326 * v4311)
  t112 = (v4337 >> 0x3c)
  t113 = (v4346 >> 0x20)
  t114 = (v4348 >> (zext<64>(extract<7:0>(v4339)) & 0x3f))
  t115 = (v4355 ^ v4333)
  t116 = (v4362 * v4311)
  t117 = concat(0xcc5467, (((v4307 == 1) ? 0x1 : 0x0) & 0x1))
  t118 = (v4369 ^ v4153)
  t119 = concat(0x0, ((v4402 == 1) ? 0x1 : 0x0))
  t120 = (v4410 ^ v4408)
  t121 = (v4412 * v4408)
  t122 = (v4423 >> 0x3c)
  t123 = (v4432 >> 0x20)
  t124 = (v4434 >> (zext<64>(extract<7:0>(v4425)) & 0x3f))
  t125 = zext<?>(v4449)
  t126 = zext<?>(v4452)
  t127 = (v4441 ^ v4419)
  t128 = (v4471 * v4408)
  t129 = (v4478 ^ v4153)
  t130 = (v4489 - v4058)
  t131 = (v4502 - v4289)
  t132 = (v4518 + v4510)
  t133 = (v4520 * v4453)
  t134 = concat(extract<63:8>(v2995), 0x1)
  t135 = (v4559 ^ v4557)
  t136 = (v4561 * v4557)
  t137 = (v4572 >> 0x3c)
  t138 = (v4581 >> 0x20)
  t139 = (v4583 >> (zext<64>(extract<7:0>(v4574)) & 0x3f))
  t140 = (v4590 ^ v4568)
  t141 = (v4677 * v4557)
  t142 = (v4690 ^ v4688)
  t143 = (v4692 * v4688)
  t144 = (v4703 >> 0x3c)
  t145 = (v4712 >> 0x20)
  t146 = (v4714 >> (zext<64>(extract<7:0>(v4705)) & 0x3f))
  t147 = (v4721 ^ v4699)
  t148 = (v4728 * v4688)
  t149 = (v4735 ^ v4684)
  t150 = (v4746 ^ v4739)
  t151 = (v4757 ^ v4755)
  t152 = (v4759 * v4755)
  t153 = (v4770 >> 0x3c)
  t154 = (v4779 >> 0x20)
  t155 = (v4781 >> (zext<64>(extract<7:0>(v4772)) & 0x3f))
  t156 = (v4788 ^ v4766)
  t157 = (v4795 * v4755)
  t158 = (v4802 ^ v4684)
  t159 = (v4813 ^ v4806)
  t160 = (v4831 + v4528)
  t161 = (v4833 + v4058)
  t162 = (v4843 - v4835)
  t163 = (v4815 | v4748)
  t164 = concat(0xcc5467, ((v4875 == 1) ? 0x1 : 0x0))
  t165 = (v4881 ^ v4879)
  t166 = (v4883 * v4879)
  t167 = (v4894 >> 0x3c)
  t168 = (v4903 >> 0x20)
  t169 = (v4905 >> (zext<64>(extract<7:0>(v4896)) & 0x3f))
  t170 = (v4912 ^ v4890)
  t171 = (v4936 * v4879)
  t172 = concat(0xcc5467, (((v4875 == 1) ? 0x1 : 0x0) & 0x1))
  t173 = (v4943 ^ v4684)
  t174 = concat(0x0, ((v4976 == 1) ? 0x1 : 0x0))
  t175 = (v4555 ^ v4980)
  t176 = (v4982 * v4980)
  t177 = (v4993 >> 0x3c)
  t178 = (v5002 >> 0x20)
  t179 = (v5004 >> (zext<64>(extract<7:0>(v4995)) & 0x3f))
  t180 = zext<?>(v5019)
  t181 = zext<?>(v5022)
  t182 = (v5011 ^ v4989)
  t183 = (v5030 * v4980)
  t184 = (v5037 ^ v4684)
  t185 = (v5048 - v4058)
  t186 = (v5050 - v4285)
  t187 = (v5058 - v4528)
  t188 = (v5066 - v4866)
  t189 = (v5082 + v5074)
  t190 = (v4835 + v4608)
  t191 = (v5092 + v4866)
  t192 = (v5108 + v5100)
  t193 = (v5084 * v5023)
  t194 = (v5110 + v5118)
  t195 = (v5187 >> 0x18)
  t196 = (v5196 | v5198)
  t197 = (v5222 | v5023)
  t198 = (v5229 | v5200)
  t199 = (v5250 - v5252)
  t200 = (v5254 * v5243)
  t201 = (v5262 + v5252)
  t202 = (v5276 - v5189)
  t203 = (v5278 * v5243)
  t204 = (v5286 + v5189)
  t205 = (v5324 - v5326)
  t206 = (v5328 * v5243)
  t207 = (v5336 + v5326)
  t208 = -(v5326)
  t209 = (v5361 * v5243)
  t210 = (v5369 + v5326)
  t211 = (v5383 - v5145)
  t212 = (v5393 + v5385)
  t213 = (v5395 * v5243)
  t214 = (v5409 + v5403)
  t215 = (v5476 + v4482)
  t216 = (v5478 * v5198)
  t217 = (v5490 - v5486)
  t218 = (v5041 - v5486)
  t219 = (v5504 - v5500)
  t220 = (v5520 + v5512)
  t221 = (v5522 * v5023)
  t222 = (v5023 | v5220)
  t223 = (v5468 * v5534)
  t224 = (v5543 + v5551)
  t225 = (v5578 + v5486)
  t226 = (v5586 + v5500)
  t227 = (v5604 + v5602)
  t228 = (v5606 + v5530)
  t229 = (v5664 * v5200)
  t230 = (v5658 - v5672)
  t231 = (v5686 + v5684)
  t232 = (v5688 * v5534)
  t233 = (v5700 + v5672)
  t234 = (v5708 + v5696)
  t235 = (v5724 + v5716)
  t236 = (v5726 + v5122)
  t237 = (v5742 + v5756)
  t238 = zext<?>(v5782)
  t239 = zext<?>(v5843)
  t240 = zext<?>(v5964)
  t241 = zext<?>(v5995)
  t242 = zext<?>(v6086)
  t243 = zext<?>(v6177)
  t244 = zext<?>(v6208)
  t245 = zext<?>(v6239)
  t246 = zext<?>(v6300)
  t247 = zext<?>(v6331)
  t248 = zext<?>(v6452)
  t249 = zext<?>(v6543)
  t250 = (v5762 + v5756)
  t251 = (v6566 & 0xfffffffffffffff0)
  t252 = (v6577 - 0x8)
  t253 = (v6596 + v6594)
  t254 = (v6617 + v6594)
  t255 = (v6598 + 0x17fffb669)
  t256 = (v6646 + v6638)
  t257 = (v6584 - 0x8)
  t258 = (v6658 - 0xa0)
  t259 = (v6688 ^ v6686)
  t260 = concat(0x0, (((~(v6708) & ~(v6712)) == 1) ? 0x1 : 0x0))
  t261 = (0xffffffffffffff60 + v6670)
  t262 = (v6716 - v6684)
  t263 = (v6726 - v6690)
  t264 = (v6736 + v6728)
  t265 = (v6738 * v6714)
  t266 = (v6690 + v6684)
  t267 = (v6750 + v6746)
  t268 = (v6777 ^ v6686)
  t269 = (v6786 + v6779)
  t270 = (v6807 ^ v6686)
  t271 = (v6718 - v6809)
  t272 = (v6824 + v6816)
  t273 = (v6826 * v6714)
  t274 = (v6809 + v6684)
  t275 = (v6838 + v6834)
  t276 = zext<?>(v6869)
  t277 = zext<?>(v6872)
  t278 = zext<?>(v6880)
  t279 = zext<?>(v6887)
  t280 = zext<?>(v6895)
  t281 = zext<?>(v6904)
  t282 = zext<?>(v6913)
  t283 = zext<?>(v6922)
  t284 = concat(0x0, ((v6939 == 1) ? 0x1 : 0x0))
  t285 = concat(0x0, (((~(v6956) & ~(v6960)) == 1) ? 0x1 : 0x0))
  t286 = zext<?>(v6964)
  t287 = zext<?>(v6967)
  t288 = (v6976 << 0x19)
  t289 = (v6923 | v6978)
  t290 = zext<?>(v6992)
  t291 = zext<?>(v6995)
  t292 = zext<?>(v7003)
  t293 = zext<?>(v7006)
  t294 = concat(extract<63:8>(v5500), ((v7013 == 1) ? 0x1 : 0x0))
  t295 = concat(0x0, (((v6939 == 1) ? 0x1 : 0x0) & ((v7013 == 1) ? 0x1 : 0x0)))
  t296 = concat(0x0, (((~(v7033) & ~(v7037)) == 1) ? 0x1 : 0x0))
  t297 = zext<?>(v7048)
  t298 = zext<?>(v7060)
  t299 = concat(0x0, ((v7055 == 1) ? 0x1 : 0x0))
  t300 = zext<?>(v7065)
  t301 = zext<?>(v7073)
  t302 = zext<?>(v7081)
  t303 = (v7082 << 0x32)
  t304 = (v7097 & v6985)
  t305 = (v7099 | v7090)
  t306 = (v7057 ^ v7124)
  t307 = (v7128 * v7124)
  t308 = (v7139 >> 0x3c)
  t309 = (v7148 >> 0x20)
  t310 = (v7150 >> (zext<64>(extract<7:0>(v7141)) & 0x3f))
  t311 = (v7166 ^ v7164)
  t312 = (v7170 * v7164)
  t313 = (v7181 >> 0x3c)
  t314 = (v7190 >> 0x20)
  t315 = (v7192 >> (zext<64>(extract<7:0>(v7183)) & 0x3f))
  t316 = (v7157 ^ v7135)
  t317 = (v7206 * v7124)
  t318 = (v7199 ^ v7177)
  t319 = (v7217 * v7164)
  t320 = (v7213 ^ v7224)
  t321 = (v7235 + v7228)
  t322 = (v7247 ^ v7245)
  t323 = (v7249 * v7245)
  t324 = (v7260 >> 0x3c)
  t325 = (v7269 >> 0x20)
  t326 = (v7271 >> (zext<64>(extract<7:0>(v7262)) & 0x3f))
  t327 = (v7278 ^ v7256)
  t328 = (v7285 * v7245)
  t329 = (v7292 ^ v7224)
  t330 = (v7303 ^ v7296)
  t331 = (v7314 ^ v7312)
  t332 = (v7327 * v7312)
  t333 = (v7338 >> 0x3c)
  t334 = (v7347 >> 0x20)
  t335 = (v7349 >> (zext<64>(extract<7:0>(v7340)) & 0x3f))
  t336 = (v7356 ^ v7334)
  t337 = (v7363 * v7312)
  t338 = (v7370 ^ v7224)
  t339 = (v7381 ^ v7374)
  t340 = (v7383 | v7305)
  t341 = concat(0x0, ((v7402 == 1) ? 0x1 : 0x0))
  t342 = (v7408 ^ v7406)
  t343 = (v7410 * v7406)
  t344 = (v7421 >> 0x3c)
  t345 = (v7430 >> 0x20)
  t346 = (v7432 >> (zext<64>(extract<7:0>(v7423)) & 0x3f))
  t347 = (v7439 ^ v7417)
  t348 = (v7446 * v7406)
  t349 = (v7453 ^ v7224)
  t350 = concat(0x0, ((v7479 == 1) ? 0x1 : 0x0))
  t351 = zext<?>(v7485)
  t352 = (v7486 * v7237)
  t353 = (v7499 ^ v7497)
  t354 = (v7501 * v7497)
  t355 = (v7512 >> 0x3c)
  t356 = (v7521 >> 0x20)
  t357 = (v7523 >> (zext<64>(extract<7:0>(v7514)) & 0x3f))
  t358 = (v7539 ^ v7537)
  t359 = (v7541 * v7537)
  t360 = (v7552 >> 0x3c)
  t361 = (v7561 >> 0x20)
  t362 = (v7563 >> (zext<64>(extract<7:0>(v7554)) & 0x3f))
  t363 = (v7530 ^ v7508)
  t364 = (v7577 * v7497)
  t365 = (v7570 ^ v7548)
  t366 = (v7588 * v7537)
  t367 = (v7584 ^ v7595)
  t368 = (v7606 ^ v7599)
  t369 = (v7619 ^ v7615)
  t370 = (v7621 * v7615)
  t371 = (v7632 >> 0x3c)
  t372 = (v7641 >> 0x20)
  t373 = (v7643 >> (zext<64>(extract<7:0>(v7634)) & 0x3f))
  t374 = (v7650 ^ v7628)
  t375 = (v7657 * v7615)
  t376 = (v7664 ^ v7595)
  t377 = (v7675 ^ v7668)
  t378 = zext<?>(v7684)
  t379 = zext<?>(v7687)
  t380 = (v7706 - v7493)
  t381 = (v7708 * v7688)
  t382 = (v7677 | v7608)
  t383 = concat(extract<63:8>(v7481), ((v7725 == 1) ? 0x1 : 0x0))
  t384 = (v7731 ^ v7729)
  t385 = (v7746 * v7729)
  t386 = (v7757 >> 0x3c)
  t387 = (v7766 >> 0x20)
  t388 = (v7768 >> (zext<64>(extract<7:0>(v7759)) & 0x3f))
  t389 = (v7775 ^ v7753)
  t390 = (v7782 * v7729)
  t391 = concat(0x0, ((((~(v6708) & ~(v6712)) == 1) ? 0x1 : 0x0) & ((v7725 == 1) ? 0x1 : 0x0)))
  t392 = (v7789 ^ v7595)
  t393 = concat(0x0, ((v7822 == 1) ? 0x1 : 0x0))
  t394 = (v7830 ^ v7828)
  t395 = (v7832 * v7828)
  t396 = (v7843 >> 0x3c)
  t397 = (v7852 >> 0x20)
  t398 = (v7854 >> (zext<64>(extract<7:0>(v7845)) & 0x3f))
  t399 = zext<?>(v7869)
  t400 = zext<?>(v7872)
  t401 = (v7861 ^ v7839)
  t402 = (v7891 * v7828)
  t403 = (v7898 ^ v7595)
  t404 = (v7716 + v7493)
  t405 = (v7902 - v7909)
  t406 = (v7925 + v7917)
  t407 = (v7927 * v7873)
  t408 = concat(extract<63:8>(v7595), (((~(v7943) & ~(v7947)) == 1) ? 0x1 : 0x0))
  t409 = (v7935 + v7909)
  t410 = (v7961 ^ v7959)
  t411 = (v7963 * v7959)
  t412 = (v7974 >> 0x3c)
  t413 = (v7983 >> 0x20)
  t414 = (v7985 >> (zext<64>(extract<7:0>(v7976)) & 0x3f))
  t415 = (v7992 ^ v7970)
  t416 = (v8008 ^ v8006)
  t417 = (v8010 * v8006)
  t418 = (v8021 >> 0x3c)
  t419 = (v8030 >> 0x20)
  t420 = (v8032 >> (zext<64>(extract<7:0>(v8023)) & 0x3f))
  t421 = (v7999 * v7959)
  t422 = (v8039 ^ v8017)
  t423 = (v8050 * v8006)
  t424 = (v8057 ^ v8046)
  t425 = (v8070 ^ v8068)
  t426 = (v8072 * v8068)
  t427 = (v8083 >> 0x3c)
  t428 = (v8092 >> 0x20)
  t429 = (v8094 >> (zext<64>(extract<7:0>(v8085)) & 0x3f))
  t430 = (v8108 ^ v8061)
  t431 = (v8101 ^ v8079)
  t432 = (v8117 * v8068)
  t433 = (v8124 ^ v8046)
  t434 = (v8135 ^ v8128)
  t435 = zext<?>(v8146)
  t436 = concat(extract<63:8>(v8147), (extract<7:0>(v8144) & (((~(v7943) & ~(v7947)) == 1) ? 0x1 : 0x0)))
  t437 = (v8156 - v7951)
  t438 = zext<?>(v8167)
  t439 = (v8158 * v8168)
  t440 = (v8137 | v8110)
  t441 = concat(extract<63:8>(v8147), ((v8203 == 1) ? 0x1 : 0x0))
  t442 = (v8220 ^ v8207)
  t443 = (v8222 * v8207)
  t444 = (v8233 >> 0x3c)
  t445 = (v8242 >> 0x20)
  t446 = (v8244 >> (zext<64>(extract<7:0>(v8235)) & 0x3f))
  t447 = (v8251 ^ v8229)
  t448 = (v8258 * v8207)
  t449 = concat(extract<63:8>(v8147), (((v8203 == 1) ? 0x1 : 0x0) & (((~(v7943) & ~(v7947)) == 1) ? 0x1 : 0x0)))
  t450 = (v8265 ^ v8046)
  t451 = concat(0x0, ((v8298 == 1) ? 0x1 : 0x0))
  t452 = (v8306 ^ v8304)
  t453 = (v8308 * v8304)
  t454 = (v8319 >> 0x3c)
  t455 = (v8328 >> 0x20)
  t456 = (v8330 >> (zext<64>(extract<7:0>(v8321)) & 0x3f))
  t457 = zext<?>(v8345)
  t458 = zext<?>(v8348)
  t459 = (v8337 ^ v8315)
  t460 = (v8367 * v8304)
  t461 = (v8374 ^ v8046)
  t462 = (v8385 - v7951)
  t463 = (v8398 - v8185)
  t464 = (v8414 + v8406)
  t465 = (v8416 * v8349)
  t466 = concat(extract<63:8>(v6883), (((~(v8432) & ~(v8436)) == 1) ? 0x1 : 0x0))
  t467 = (v8455 ^ v8453)
  t468 = (v8457 * v8453)
  t469 = (v8468 >> 0x3c)
  t470 = (v8477 >> 0x20)
  t471 = (v8479 >> (zext<64>(extract<7:0>(v8470)) & 0x3f))
  t472 = (v8486 ^ v8464)
  t473 = (v8573 * v8453)
  t474 = (v8586 ^ v8584)
  t475 = (v8588 * v8584)
  t476 = (v8599 >> 0x3c)
  t477 = (v8608 >> 0x20)
  t478 = (v8610 >> (zext<64>(extract<7:0>(v8601)) & 0x3f))
  t479 = (v8617 ^ v8595)
  t480 = (v8624 * v8584)
  t481 = (v8631 ^ v8580)
  t482 = (v8642 ^ v8635)
  t483 = (v8653 ^ v8651)
  t484 = (v8655 * v8651)
  t485 = (v8666 >> 0x3c)
  t486 = (v8675 >> 0x20)
  t487 = (v8677 >> (zext<64>(extract<7:0>(v8668)) & 0x3f))
  t488 = (v8684 ^ v8662)
  t489 = (v8691 * v8651)
  t490 = (v8698 ^ v8580)
  t491 = (v8709 ^ v8702)
  t492 = zext<?>(v8718)
  t493 = concat(extract<63:8>(v8719), (extract<7:0>(v8144) & (((~(v8432) & ~(v8436)) == 1) ? 0x1 : 0x0)))
  t494 = (v8728 + v8424)
  t495 = (v8730 + v7951)
  t496 = (v8740 - v8732)
  t497 = zext<?>(v8751)
  t498 = (v8742 * v8752)
  t499 = (v8711 | v8644)
  t500 = concat(extract<63:8>(v8719), ((v8774 == 1) ? 0x1 : 0x0))
  t501 = (v8780 ^ v8778)
  t502 = (v8782 * v8778)
  t503 = (v8793 >> 0x3c)
  t504 = (v8802 >> 0x20)
  t505 = (v8804 >> (zext<64>(extract<7:0>(v8795)) & 0x3f))
  t506 = (v8811 ^ v8789)
  t507 = (v8835 * v8778)
  t508 = concat(extract<63:8>(v8719), (((v8774 == 1) ? 0x1 : 0x0) & (((~(v8432) & ~(v8436)) == 1) ? 0x1 : 0x0)))
  t509 = (v8842 ^ v8580)
  t510 = concat(0x0, ((v8875 == 1) ? 0x1 : 0x0))
  t511 = (v8451 ^ v8879)
  t512 = (v8881 * v8879)
  t513 = (v8892 >> 0x3c)
  t514 = (v8901 >> 0x20)
  t515 = (v8903 >> (zext<64>(extract<7:0>(v8894)) & 0x3f))
  t516 = zext<?>(v8918)
  t517 = zext<?>(v8921)
  t518 = (v8910 ^ v8888)
  t519 = (v8929 * v8879)
  t520 = (v8936 ^ v8580)
  t521 = (v8947 - v7951)
  t522 = (v8949 - v8181)
  t523 = (v8957 - v8424)
  t524 = (v8965 - v8765)
  t525 = (v8981 + v8973)
  t526 = (v8732 + v8504)
  t527 = (v8991 + v8765)
  t528 = (v9007 + v8999)
  t529 = (v8983 * v8922)
  t530 = (v9009 + v9017)
  t531 = (v9040 ^ v9042)
  t532 = (v9051 ^ v9042)
  t533 = (v9060 ^ v9042)
  t534 = concat(extract<63:8>(v9042), (extract<7:0>(v9042) ^ 0x21))
  t535 = concat(extract<63:8>(v9042), ((extract<7:0>(v9042) ^ 0x21) + 0x5e))
  t536 = (v9086 >> (zext<64>(((extract<7:0>(v9042) ^ 0x21) + 0x5e)) & 0x3f))
  t537 = (v9095 | v9097)
  t538 = (v9117 | v9119)
  t539 = (v9121 | v8922)
  t540 = (v9128 | v9099)
  t541 = (v9135 | v7873)
  t542 = (v9149 - v9151)
  t543 = (v9153 * v9142)
  t544 = (v9161 + v9151)
  t545 = (v9175 - v9088)
  t546 = (v9177 * v9142)
  t547 = (v9185 + v9088)
  t548 = (v9223 - v9225)
  t549 = (v9227 * v9142)
  t550 = (v9235 + v9225)
  t551 = (v9258 - v9225)
  t552 = (v9260 * v9142)
  t553 = (v9268 + v9225)
  t554 = (v9282 - v9044)
  t555 = (v9292 + v9284)
  t556 = (v9294 * v9142)
  t557 = (v9306 + v9044)
  t558 = (v9308 + v9302)
  t559 = (v9062 - v9053)
  t560 = (v9365 + v9357)
  t561 = (v9375 + v8378)
  t562 = (v9377 * v9097)
  t563 = (v9389 - v9385)
  t564 = (v9391 * v9119)
  t565 = (v8940 - v9385)
  t566 = (v9403 - v9399)
  t567 = (v9419 + v9411)
  t568 = (v9421 * v8922)
  t569 = (v8922 | v9119)
  t570 = (v9440 + v9053)
  t571 = (v9367 * v9433)
  t572 = (v9442 + v9450)
  t573 = (v9475 + v9473)
  t574 = (v9477 + v9385)
  t575 = (v9485 + v9399)
  t576 = (v9503 + v9501)
  t577 = (v9505 + v9429)
  t578 = (v9532 | v7688)
  t579 = (v9541 * v9534)
  t580 = (v9549 * v9534)
  t581 = (v9561 + v9557)
  t582 = (v9563 * v9099)
  t583 = (v9557 - v9571)
  t584 = (v9585 + v9583)
  t585 = (v9587 * v9433)
  t586 = (v9543 + v9473)
  t587 = (v9599 + v9571)
  t588 = (v9607 + v9595)
  t589 = (v9623 + v9615)
  t590 = (v9625 + v9021)
  t591 = (v6672 + 0xa0)
  t592 = (v9643 + 0x8)
  t593 = (v9655 - 0x8)
  t594 = (v9657 + 0x8)
  t595 = (0x1c0 + v9732)
  t596 = (v9733 + 0x8)
  t597 = extract<63:56>(v2059)
  t598 = extract<55:48>(v2059)
  t599 = extract<47:40>(v2059)
  t600 = extract<39:32>(v2059)
  t601 = extract<31:24>(v2059)
  t602 = extract<23:16>(v2059)
  t603 = extract<15:8>(v2059)
  t604 = extract<63:56>(v2050)
  t605 = extract<55:48>(v2050)
  t606 = extract<47:40>(v2050)
  t607 = extract<39:32>(v2050)
  t608 = extract<31:24>(v2050)
  t609 = extract<23:16>(v2050)
  t610 = extract<15:8>(v2050)
  t611 = extract<63:56>(v2056)
  t612 = extract<55:48>(v2056)
  t613 = extract<47:40>(v2056)
  t614 = extract<39:32>(v2056)
  t615 = extract<31:24>(v2056)
  t616 = extract<23:16>(v2056)
  t617 = extract<15:8>(v2056)
  t618 = extract<63:56>(v2048)
  t619 = extract<55:48>(v2048)
  t620 = extract<47:40>(v2048)
  t621 = extract<39:32>(v2048)
  t622 = extract<31:24>(v2048)
  t623 = extract<23:16>(v2048)
  t624 = extract<15:8>(v2048)
  t625 = extract<63:56>(v2049)
  t626 = extract<55:48>(v2049)
  t627 = extract<47:40>(v2049)
  t628 = extract<39:32>(v2049)
  t629 = extract<31:24>(v2049)
  t630 = extract<23:16>(v2049)
  t631 = extract<15:8>(v2049)
  t632 = extract<63:56>(v2055)
  t633 = extract<55:48>(v2055)
  t634 = extract<47:40>(v2055)
  t635 = extract<39:32>(v2055)
  t636 = extract<31:24>(v2055)
  t637 = extract<23:16>(v2055)
  t638 = extract<15:8>(v2055)
  t639 = extract<63:56>(v2054)
  t640 = extract<55:48>(v2054)
  t641 = extract<47:40>(v2054)
  t642 = extract<39:32>(v2054)
  t643 = extract<31:24>(v2054)
  t644 = extract<23:16>(v2054)
  t645 = extract<15:8>(v2054)
  t646 = extract<63:56>(v2051)
  t647 = extract<55:48>(v2051)
  t648 = extract<47:40>(v2051)
  t649 = extract<39:32>(v2051)
  t650 = extract<31:24>(v2051)
  t651 = extract<23:16>(v2051)
  t652 = extract<15:8>(v2051)
  t653 = extract<63:56>(v2247)
  t654 = extract<55:48>(v2247)
  t655 = extract<47:40>(v2247)
  t656 = extract<39:32>(v2247)
  t657 = extract<31:24>(v2247)
  t658 = extract<23:16>(v2247)
  t659 = extract<15:8>(v2247)
  t660 = extract<63:56>(v2058)
  t661 = extract<55:48>(v2058)
  t662 = extract<47:40>(v2058)
  t663 = extract<39:32>(v2058)
  t664 = extract<31:24>(v2058)
  t665 = extract<23:16>(v2058)
  t666 = extract<15:8>(v2058)
  t667 = extract<63:56>(v2053)
  t668 = extract<55:48>(v2053)
  t669 = extract<47:40>(v2053)
  t670 = extract<39:32>(v2053)
  t671 = extract<31:24>(v2053)
  t672 = extract<23:16>(v2053)
  t673 = extract<15:8>(v2053)
  t674 = extract<63:56>(v2057)
  t675 = extract<55:48>(v2057)
  t676 = extract<47:40>(v2057)
  t677 = extract<39:32>(v2057)
  t678 = extract<31:24>(v2057)
  t679 = extract<23:16>(v2057)
  t680 = extract<15:8>(v2057)
  t681 = extract<31:0>(v2979)
  t682 = (v2981 | 0x3fff)
  t683 = extract<31:0>((v2794 + v2977))
  t684 = (v2992 & 0x1ffffff)
  t685 = -(v2984)
  t686 = (v3007 + extract<31:0>(v2794))
  t687 = (v3016 + 0x3fff)
  t688 = (v3025 & 0x1ffffff)
  t689 = (v2999 - 0x3fff)
  t690 = (v3034 - v2999)
  t691 = extract<31:0>(v3057)
  t692 = (v3076 - extract<31:0>(v3074))
  t693 = extract<31:0>(v2995)
  t694 = (v3104 >> 0x19)
  t695 = (v3115 + v3107)
  t696 = (v3079 - v3118)
  t697 = (v3107 + extract<31:0>(v3074))
  t698 = (((v3051 == 1) ? 0x1 : 0x0) & ((v3125 == 1) ? 0x1 : 0x0))
  t699 = zext<?>(v3171)
  t700 = (extract<31:0>(v3175) & extract<31:0>(v3074))
  t701 = (v3177 | extract<31:0>(v3151))
  t702 = (v3172 - v3185)
  t703 = extract<63:56>(v3218)
  t704 = extract<55:48>(v3218)
  t705 = extract<47:40>(v3218)
  t706 = extract<39:32>(v3218)
  t707 = extract<31:24>(v3218)
  t708 = extract<23:16>(v3218)
  t709 = extract<15:8>(v3218)
  t710 = extract<63:56>(v3280)
  t711 = extract<55:48>(v3280)
  t712 = extract<47:40>(v3280)
  t713 = extract<39:32>(v3280)
  t714 = extract<31:24>(v3280)
  t715 = extract<23:16>(v3280)
  t716 = extract<15:8>(v3280)
  t717 = (v3569 - v3576)
  t718 = (extract<31:0>(v3595) & extract<31:0>(v3516))
  t719 = extract<63:56>(v4285)
  t720 = extract<55:48>(v4285)
  t721 = extract<47:40>(v4285)
  t722 = extract<39:32>(v4285)
  t723 = extract<31:24>(v4285)
  t724 = extract<23:16>(v4285)
  t725 = extract<15:8>(v4285)
  t726 = extract<63:56>(v2995)
  t727 = extract<55:48>(v2995)
  t728 = extract<47:40>(v2995)
  t729 = extract<39:32>(v2995)
  t730 = extract<31:24>(v2995)
  t731 = extract<23:16>(v2995)
  t732 = extract<15:8>(v2995)
  t733 = (v4380 - v4387)
  t734 = (((v4307 == 1) ? 0x1 : 0x0) & 0x1)
  t735 = zext<?>(v4448)
  t736 = (extract<31:0>(v4406) & v4449)
  t737 = extract<63:56>(v4453)
  t738 = extract<55:48>(v4453)
  t739 = extract<47:40>(v4453)
  t740 = extract<39:32>(v4453)
  t741 = extract<31:24>(v4452)
  t742 = extract<23:16>(v4452)
  t743 = extract<15:8>(v4452)
  t744 = extract<63:56>(v4058)
  t745 = extract<55:48>(v4058)
  t746 = extract<47:40>(v4058)
  t747 = extract<39:32>(v4058)
  t748 = extract<31:24>(v4058)
  t749 = extract<23:16>(v4058)
  t750 = extract<15:8>(v4058)
  t751 = extract<63:56>(v4621)
  t752 = extract<55:48>(v4621)
  t753 = extract<47:40>(v4621)
  t754 = extract<39:32>(v4621)
  t755 = extract<31:24>(v4621)
  t756 = extract<23:16>(v4621)
  t757 = extract<15:8>(v4621)
  t758 = extract<63:56>(v4647)
  t759 = extract<55:48>(v4647)
  t760 = extract<47:40>(v4647)
  t761 = extract<39:32>(v4647)
  t762 = extract<31:24>(v4647)
  t763 = extract<23:16>(v4647)
  t764 = extract<15:8>(v4647)
  t765 = extract<63:56>(v4923)
  t766 = extract<55:48>(v4923)
  t767 = extract<47:40>(v4923)
  t768 = extract<39:32>(v4923)
  t769 = extract<31:24>(v4923)
  t770 = extract<23:16>(v4923)
  t771 = extract<15:8>(v4923)
  t772 = (v4954 - v4961)
  t773 = (((v4875 == 1) ? 0x1 : 0x0) & 0x1)
  t774 = zext<?>(v5018)
  t775 = (extract<31:0>(v4978) & v5019)
  t776 = extract<63:56>(v5122)
  t777 = extract<55:48>(v5122)
  t778 = extract<47:40>(v5122)
  t779 = extract<39:32>(v5122)
  t780 = extract<31:24>(v5122)
  t781 = extract<23:16>(v5122)
  t782 = extract<15:8>(v5122)
  t783 = extract<63:56>(v5200)
  t784 = extract<55:48>(v5200)
  t785 = extract<47:40>(v5200)
  t786 = extract<39:32>(v5200)
  t787 = extract<31:24>(v5200)
  t788 = extract<23:16>(v5200)
  t789 = extract<15:8>(v5200)
  t790 = extract<63:56>(v5300)
  t791 = extract<55:48>(v5300)
  t792 = extract<47:40>(v5300)
  t793 = extract<39:32>(v5300)
  t794 = extract<31:24>(v5300)
  t795 = extract<23:16>(v5300)
  t796 = extract<15:8>(v5300)
  t797 = extract<63:56>(v5290)
  t798 = extract<55:48>(v5290)
  t799 = extract<47:40>(v5290)
  t800 = extract<39:32>(v5290)
  t801 = extract<31:24>(v5290)
  t802 = extract<23:16>(v5290)
  t803 = extract<15:8>(v5290)
  t804 = extract<63:56>(v5340)
  t805 = extract<55:48>(v5340)
  t806 = extract<47:40>(v5340)
  t807 = extract<39:32>(v5340)
  t808 = extract<31:24>(v5340)
  t809 = extract<23:16>(v5340)
  t810 = extract<15:8>(v5340)
  t811 = extract<63:56>(v5417)
  t812 = extract<55:48>(v5417)
  t813 = extract<47:40>(v5417)
  t814 = extract<39:32>(v5417)
  t815 = extract<31:24>(v5417)
  t816 = extract<23:16>(v5417)
  t817 = extract<15:8>(v5417)
  t818 = extract<63:56>(v5274)
  t819 = extract<55:48>(v5274)
  t820 = extract<47:40>(v5274)
  t821 = extract<39:32>(v5274)
  t822 = extract<31:24>(v5274)
  t823 = extract<23:16>(v5274)
  t824 = extract<15:8>(v5274)
  t825 = extract<63:56>(v5381)
  t826 = extract<55:48>(v5381)
  t827 = extract<47:40>(v5381)
  t828 = extract<39:32>(v5381)
  t829 = extract<31:24>(v5381)
  t830 = extract<23:16>(v5381)
  t831 = extract<15:8>(v5381)
  t832 = extract<63:56>(v5555)
  t833 = extract<55:48>(v5555)
  t834 = extract<47:40>(v5555)
  t835 = extract<39:32>(v5555)
  t836 = extract<31:24>(v5555)
  t837 = extract<23:16>(v5555)
  t838 = extract<15:8>(v5555)
  t839 = extract<63:56>(v5614)
  t840 = extract<55:48>(v5614)
  t841 = extract<47:40>(v5614)
  t842 = extract<39:32>(v5614)
  t843 = extract<31:24>(v5614)
  t844 = extract<23:16>(v5614)
  t845 = extract<15:8>(v5614)
  t846 = concat(v5564, v5565, v5566, v5567, v5568, v5569, v5570, v5571, v2663, v2664, v2665, v2666, v2667, v2668, v2669, v2670)
  t847 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v5448, v5449, v5450, v5451, v5452, v5453, v5454, v5455)
  t848 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t849 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t850 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t851 = concat(v5437, v5438, v5439, v5440, v5441, v5442, v5443, v5444, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t852 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t853 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t854 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v5426, v5427, v5428, v5429, v5430, v5431, v5432, v5433)
  t855 = concat(v5349, v5350, v5351, v5352, v5353, v5354, v5355, v5356, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t856 = concat(v5314, v5315, v5316, v5317, v5318, v5319, v5320, v5321, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t857 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v5303, v5304, v5305, v5306, v5307, v5308, v5309, v5310)
  t858 = extract<63:56>(v6598)
  t859 = extract<55:48>(v6598)
  t860 = extract<47:40>(v6598)
  t861 = extract<39:32>(v6598)
  t862 = extract<31:24>(v6598)
  t863 = extract<23:16>(v6598)
  t864 = extract<15:8>(v6598)
  t865 = extract<63:56>(v6619)
  t866 = extract<55:48>(v6619)
  t867 = extract<47:40>(v6619)
  t868 = extract<39:32>(v6619)
  t869 = extract<31:24>(v6619)
  t870 = extract<23:16>(v6619)
  t871 = extract<15:8>(v6619)
  t872 = extract<63:56>(v5752)
  t873 = extract<55:48>(v5752)
  t874 = extract<47:40>(v5752)
  t875 = extract<39:32>(v5752)
  t876 = extract<31:24>(v5752)
  t877 = extract<23:16>(v5752)
  t878 = extract<15:8>(v5752)
  t879 = (v6686 - v6697)
  t880 = extract<63:56>(v6758)
  t881 = extract<55:48>(v6758)
  t882 = extract<47:40>(v6758)
  t883 = extract<39:32>(v6758)
  t884 = extract<31:24>(v6758)
  t885 = extract<23:16>(v6758)
  t886 = extract<15:8>(v6758)
  t887 = extract<63:56>(v6788)
  t888 = extract<55:48>(v6788)
  t889 = extract<47:40>(v6788)
  t890 = extract<39:32>(v6788)
  t891 = extract<31:24>(v6788)
  t892 = extract<23:16>(v6788)
  t893 = extract<15:8>(v6788)
  t894 = extract<63:56>(v6846)
  t895 = extract<55:48>(v6846)
  t896 = extract<47:40>(v6846)
  t897 = extract<39:32>(v6846)
  t898 = extract<31:24>(v6846)
  t899 = extract<23:16>(v6846)
  t900 = extract<15:8>(v6846)
  t901 = extract<31:0>(v6867)
  t902 = (v6869 | 0x3fff)
  t903 = extract<31:0>((v6682 + v6865))
  t904 = (v6880 & 0x1ffffff)
  t905 = -(v6872)
  t906 = (v6895 + extract<31:0>(v6682))
  t907 = (v6904 + 0x3fff)
  t908 = (v6913 & 0x1ffffff)
  t909 = (v6887 - 0x3fff)
  t910 = (v6922 - v6887)
  t911 = extract<31:0>(v6945)
  t912 = (v6964 - extract<31:0>(v6962))
  t913 = extract<31:0>(v6883)
  t914 = (v6992 >> 0x19)
  t915 = (v7003 + v6995)
  t916 = (v6967 - v7006)
  t917 = (v6995 + extract<31:0>(v6962))
  t918 = (((v6939 == 1) ? 0x1 : 0x0) & ((v7013 == 1) ? 0x1 : 0x0))
  t919 = zext<?>(v7059)
  t920 = (extract<31:0>(v7063) & extract<31:0>(v6962))
  t921 = (v7065 | extract<31:0>(v7039))
  t922 = (v7060 - v7073)
  t923 = extract<63:56>(v7106)
  t924 = extract<55:48>(v7106)
  t925 = extract<47:40>(v7106)
  t926 = extract<39:32>(v7106)
  t927 = extract<31:24>(v7106)
  t928 = extract<23:16>(v7106)
  t929 = extract<15:8>(v7106)
  t930 = extract<63:56>(v7168)
  t931 = extract<55:48>(v7168)
  t932 = extract<47:40>(v7168)
  t933 = extract<39:32>(v7168)
  t934 = extract<31:24>(v7168)
  t935 = extract<23:16>(v7168)
  t936 = extract<15:8>(v7168)
  t937 = (v7457 - v7464)
  t938 = (extract<31:0>(v7483) & extract<31:0>(v7404))
  t939 = extract<31:0>(v6686)
  t940 = (v7684 & extract<31:0>(v6714))
  t941 = extract<63:56>(v7688)
  t942 = extract<55:48>(v7688)
  t943 = extract<47:40>(v7688)
  t944 = extract<39:32>(v7688)
  t945 = extract<31:24>(v7687)
  t946 = extract<23:16>(v7687)
  t947 = extract<15:8>(v7687)
  t948 = extract<63:56>(v7617)
  t949 = extract<55:48>(v7617)
  t950 = extract<47:40>(v7617)
  t951 = extract<39:32>(v7617)
  t952 = extract<31:24>(v7617)
  t953 = extract<23:16>(v7617)
  t954 = extract<15:8>(v7617)
  t955 = (v7800 - v7807)
  t956 = ((((~(v6708) & ~(v6712)) == 1) ? 0x1 : 0x0) & ((v7725 == 1) ? 0x1 : 0x0))
  t957 = zext<?>(v7868)
  t958 = (extract<31:0>(v7826) & v7869)
  t959 = extract<63:56>(v7873)
  t960 = extract<55:48>(v7873)
  t961 = extract<47:40>(v7873)
  t962 = extract<39:32>(v7873)
  t963 = extract<31:24>(v7872)
  t964 = extract<23:16>(v7872)
  t965 = extract<15:8>(v7872)
  t966 = (v6686 - v7939)
  t967 = extract<31:0>(v8144)
  t968 = (extract<7:0>(v8144) & (((~(v7943) & ~(v7947)) == 1) ? 0x1 : 0x0))
  t969 = zext<?>(v8166)
  t970 = extract<63:56>(v8168)
  t971 = extract<55:48>(v8168)
  t972 = extract<47:40>(v8168)
  t973 = extract<39:32>(v8168)
  t974 = extract<31:24>(v8167)
  t975 = extract<23:16>(v8167)
  t976 = extract<15:8>(v8167)
  t977 = extract<63:56>(v8181)
  t978 = extract<55:48>(v8181)
  t979 = extract<47:40>(v8181)
  t980 = extract<39:32>(v8181)
  t981 = extract<31:24>(v8181)
  t982 = extract<23:16>(v8181)
  t983 = extract<15:8>(v8181)
  t984 = extract<63:56>(v6883)
  t985 = extract<55:48>(v6883)
  t986 = extract<47:40>(v6883)
  t987 = extract<39:32>(v6883)
  t988 = extract<31:24>(v6883)
  t989 = extract<23:16>(v6883)
  t990 = extract<15:8>(v6883)
  t991 = (v8276 - v8283)
  t992 = (((v8203 == 1) ? 0x1 : 0x0) & (((~(v7943) & ~(v7947)) == 1) ? 0x1 : 0x0))
  t993 = zext<?>(v8344)
  t994 = (extract<31:0>(v8302) & v8345)
  t995 = extract<63:56>(v8349)
  t996 = extract<55:48>(v8349)
  t997 = extract<47:40>(v8349)
  t998 = extract<39:32>(v8349)
  t999 = extract<31:24>(v8348)
  t1000 = extract<23:16>(v8348)
  t1001 = extract<15:8>(v8348)
  t1002 = extract<63:56>(v7951)
  t1003 = extract<55:48>(v7951)
  t1004 = extract<47:40>(v7951)
  t1005 = extract<39:32>(v7951)
  t1006 = extract<31:24>(v7951)
  t1007 = extract<23:16>(v7951)
  t1008 = extract<15:8>(v7951)
  t1009 = (v8144 - v8428)
  t1010 = extract<63:56>(v8144)
  t1011 = extract<55:48>(v8144)
  t1012 = extract<47:40>(v8144)
  t1013 = extract<39:32>(v8144)
  t1014 = extract<31:24>(v8144)
  t1015 = extract<23:16>(v8144)
  t1016 = extract<15:8>(v8144)
  t1017 = extract<63:56>(v6680)
  t1018 = extract<55:48>(v6680)
  t1019 = extract<47:40>(v6680)
  t1020 = extract<39:32>(v6680)
  t1021 = extract<31:24>(v6680)
  t1022 = extract<23:16>(v6680)
  t1023 = extract<15:8>(v6680)
  t1024 = extract<63:56>(v8504)
  t1025 = extract<55:48>(v8504)
  t1026 = extract<47:40>(v8504)
  t1027 = extract<39:32>(v8504)
  t1028 = extract<31:24>(v8504)
  t1029 = extract<23:16>(v8504)
  t1030 = extract<15:8>(v8504)
  t1031 = extract<63:56>(v8517)
  t1032 = extract<55:48>(v8517)
  t1033 = extract<47:40>(v8517)
  t1034 = extract<39:32>(v8517)
  t1035 = extract<31:24>(v8517)
  t1036 = extract<23:16>(v8517)
  t1037 = extract<15:8>(v8517)
  t1038 = extract<63:56>(v8543)
  t1039 = extract<55:48>(v8543)
  t1040 = extract<47:40>(v8543)
  t1041 = extract<39:32>(v8543)
  t1042 = extract<31:24>(v8543)
  t1043 = extract<23:16>(v8543)
  t1044 = extract<15:8>(v8543)
  t1045 = extract<63:56>(v8560)
  t1046 = extract<55:48>(v8560)
  t1047 = extract<47:40>(v8560)
  t1048 = extract<39:32>(v8560)
  t1049 = extract<31:24>(v8560)
  t1050 = extract<23:16>(v8560)
  t1051 = extract<15:8>(v8560)
  t1052 = (extract<7:0>(v8144) & (((~(v8432) & ~(v8436)) == 1) ? 0x1 : 0x0))
  t1053 = zext<?>(v8750)
  t1054 = extract<63:56>(v8752)
  t1055 = extract<55:48>(v8752)
  t1056 = extract<47:40>(v8752)
  t1057 = extract<39:32>(v8752)
  t1058 = extract<31:24>(v8751)
  t1059 = extract<23:16>(v8751)
  t1060 = extract<15:8>(v8751)
  t1061 = extract<63:56>(v8822)
  t1062 = extract<55:48>(v8822)
  t1063 = extract<47:40>(v8822)
  t1064 = extract<39:32>(v8822)
  t1065 = extract<31:24>(v8822)
  t1066 = extract<23:16>(v8822)
  t1067 = extract<15:8>(v8822)
  t1068 = (v8853 - v8860)
  t1069 = (((v8774 == 1) ? 0x1 : 0x0) & (((~(v8432) & ~(v8436)) == 1) ? 0x1 : 0x0))
  t1070 = zext<?>(v8917)
  t1071 = (extract<31:0>(v8877) & v8918)
  t1072 = extract<63:56>(v9021)
  t1073 = extract<55:48>(v9021)
  t1074 = extract<47:40>(v9021)
  t1075 = extract<39:32>(v9021)
  t1076 = extract<31:24>(v9021)
  t1077 = extract<23:16>(v9021)
  t1078 = extract<15:8>(v9021)
  t1079 = extract<63:56>(v9099)
  t1080 = extract<55:48>(v9099)
  t1081 = extract<47:40>(v9099)
  t1082 = extract<39:32>(v9099)
  t1083 = extract<31:24>(v9099)
  t1084 = extract<23:16>(v9099)
  t1085 = extract<15:8>(v9099)
  t1086 = extract<63:56>(v9199)
  t1087 = extract<55:48>(v9199)
  t1088 = extract<47:40>(v9199)
  t1089 = extract<39:32>(v9199)
  t1090 = extract<31:24>(v9199)
  t1091 = extract<23:16>(v9199)
  t1092 = extract<15:8>(v9199)
  t1093 = extract<63:56>(v9189)
  t1094 = extract<55:48>(v9189)
  t1095 = extract<47:40>(v9189)
  t1096 = extract<39:32>(v9189)
  t1097 = extract<31:24>(v9189)
  t1098 = extract<23:16>(v9189)
  t1099 = extract<15:8>(v9189)
  t1100 = extract<63:56>(v9239)
  t1101 = extract<55:48>(v9239)
  t1102 = extract<47:40>(v9239)
  t1103 = extract<39:32>(v9239)
  t1104 = extract<31:24>(v9239)
  t1105 = extract<23:16>(v9239)
  t1106 = extract<15:8>(v9239)
  t1107 = extract<63:56>(v9316)
  t1108 = extract<55:48>(v9316)
  t1109 = extract<47:40>(v9316)
  t1110 = extract<39:32>(v9316)
  t1111 = extract<31:24>(v9316)
  t1112 = extract<23:16>(v9316)
  t1113 = extract<15:8>(v9316)
  t1114 = extract<63:56>(v9173)
  t1115 = extract<55:48>(v9173)
  t1116 = extract<47:40>(v9173)
  t1117 = extract<39:32>(v9173)
  t1118 = extract<31:24>(v9173)
  t1119 = extract<23:16>(v9173)
  t1120 = extract<15:8>(v9173)
  t1121 = extract<63:56>(v9280)
  t1122 = extract<55:48>(v9280)
  t1123 = extract<47:40>(v9280)
  t1124 = extract<39:32>(v9280)
  t1125 = extract<31:24>(v9280)
  t1126 = extract<23:16>(v9280)
  t1127 = extract<15:8>(v9280)
  t1128 = extract<63:56>(v9454)
  t1129 = extract<55:48>(v9454)
  t1130 = extract<47:40>(v9454)
  t1131 = extract<39:32>(v9454)
  t1132 = extract<31:24>(v9454)
  t1133 = extract<23:16>(v9454)
  t1134 = extract<15:8>(v9454)
  t1135 = extract<63:56>(v9513)
  t1136 = extract<55:48>(v9513)
  t1137 = extract<47:40>(v9513)
  t1138 = extract<39:32>(v9513)
  t1139 = extract<31:24>(v9513)
  t1140 = extract<23:16>(v9513)
  t1141 = extract<15:8>(v9513)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d47932: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180dffb80: mov rbp, rsp
    rbp = v2770;

    // 0x180dffb8a: mov r15, r12
    r15 = v2673;

    // 0x180dffb8d: mov rdi, qword ptr [r12 + 0x78]
    rdi = v2048;

    // 0x180dffb92: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180dffb9a: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180dffbcd: mov rdx, rcx
    rdx = v2830;

    // 0x180dffbe0: imul rsi, r13
    rsi = v2850;

    // 0x180dffc2c: imul rdx, r13
    rdx = v2938;

    // 0x180dffc42: mov rcx, rdi
    rcx = v2794;

    // 0x180dffc45: mov eax, ecx
    rax = t1;

    // 0x180dffc47: or eax, edx
    rax = t2;

    // 0x180dffc49: lea esi, [rdi + rdx]
    rsi = t3;

    // 0x180dffc4c: mov r11, rdi
    r11 = v2794;

    // 0x180dffc54: and esi, ecx
    rsi = t4;

    // 0x180dffc56: neg eax
    rax = t5;

    // 0x180dffc58: add eax, edi
    rax = t6;

    // 0x180dffc5a: add eax, 0x3fff
    rax = t7;

    // 0x180dffc5f: and eax, ecx
    rax = t8;

    // 0x180dffc65: setb cl
    rcx = t9;

    // 0x180dffc6c: seta dl
    rdx = t10;

    // 0x180dffc6f: mov esi, ecx
    rsi = t11;

    // 0x180dffc71: sub esi, edx
    rsi = t12;

    // 0x180dffc73: mov rdi, rsi
    rdi = v3080;

    // 0x180dffc76: shl rdi, 0x19
    rdi = t13;

    // 0x180dffc7a: or rax, rdi
    rax = t14;

    // 0x180dffc7d: mov edi, r11d
    rdi = t15;

    // 0x180dffc80: shr edi, 0x19
    rdi = t16;

    // 0x180dffc83: mov ebx, ecx
    rbx = t17;

    // 0x180dffc85: add ebx, edi
    rbx = t18;

    // 0x180dffc87: sete r8b
    r8 = t19;

    // 0x180dffc8b: and cl, r8b
    rcx = t20;

    // 0x180dffc93: seta r8b
    r8 = t21;

    // 0x180dffc99: add edi, edx
    rdi = t22;

    // 0x180dffc9b: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x180dffca3: movzx ecx, cl
    rcx = t23;

    // 0x180dffca6: sete sil
    rsi = t24;

    // 0x180dffcaa: and esi, edx
    rsi = t25;

    // 0x180dffcac: or esi, r8d
    rsi = t26;

    // 0x180dffcaf: sub ecx, esi
    rcx = t27;

    // 0x180dffcb1: shl rcx, 0x32
    rcx = t28;

    // 0x180dffcbf: and rdx, rax
    rdx = t29;

    // 0x180dffcc2: or rdx, rcx
    rdx = t30;

    // 0x180dffcd3: mov rax, rdi
    rax = v3169;

    // 0x180dffcd6: xor rdi, rdx
    rdi = t31;

    // 0x180dffcd9: imul rdi, rdx
    rdi = t32;

    // 0x180dffcdd: mov rcx, rdi
    rcx = v3247;

    // 0x180dffce0: shr rcx, 0x3c
    rcx = t33;

    // 0x180dffce4: mov rsi, rdi
    rsi = v3247;

    // 0x180dffce7: shr rsi, 0x20
    rsi = t34;

    // 0x180dffceb: shr rsi, cl
    rsi = t35;

    // 0x180dffcf8: mov r9, rax
    r9 = v3238;

    // 0x180dffcfb: mov r10, rax
    r10 = v3238;

    // 0x180dffcfe: xor r9, r8
    r9 = t36;

    // 0x180dffd01: imul r9, r8
    r9 = t37;

    // 0x180dffd05: mov rcx, r9
    rcx = v3289;

    // 0x180dffd08: shr rcx, 0x3c
    rcx = t38;

    // 0x180dffd0c: mov rax, r9
    rax = v3289;

    // 0x180dffd0f: shr rax, 0x20
    rax = t39;

    // 0x180dffd13: shr rax, cl
    rax = t40;

    // 0x180dffd16: xor rsi, rdi
    rsi = t41;

    // 0x180dffd19: imul rsi, rdx
    rsi = t42;

    // 0x180dffd1d: xor rax, r9
    rax = t43;

    // 0x180dffd20: imul rax, r8
    rax = t44;

    // 0x180dffd24: xor rsi, rax
    rsi = t45;

    // 0x180dffd31: add rdx, rsi
    rdx = t46;

    // 0x180dffd3e: mov rdi, r10
    rdi = v3280;

    // 0x180dffd41: xor rdi, rsi
    rdi = t47;

    // 0x180dffd44: imul rdi, rsi
    rdi = t48;

    // 0x180dffd48: mov rcx, rdi
    rcx = v3368;

    // 0x180dffd4b: shr rcx, 0x3c
    rcx = t49;

    // 0x180dffd4f: mov r8, rdi
    r8 = v3368;

    // 0x180dffd52: shr r8, 0x20
    r8 = t50;

    // 0x180dffd56: shr r8, cl
    r8 = t51;

    // 0x180dffd59: xor r8, rdi
    r8 = t52;

    // 0x180dffd5c: imul r8, rsi
    r8 = t53;

    // 0x180dffd60: xor r8, rax
    r8 = t54;

    // 0x180dffd6d: xor rdi, r8
    rdi = t55;

    // 0x180dffd7a: mov r8, r10
    r8 = v3280;

    // 0x180dffd84: xor r8, rsi
    r8 = t56;

    // 0x180dffd87: imul r8, rsi
    r8 = t57;

    // 0x180dffd8b: mov rcx, r8
    rcx = v3446;

    // 0x180dffd8e: shr rcx, 0x3c
    rcx = t58;

    // 0x180dffd92: mov r9, r8
    r9 = v3446;

    // 0x180dffd95: shr r9, 0x20
    r9 = t59;

    // 0x180dffd99: shr r9, cl
    r9 = t60;

    // 0x180dffd9c: xor r9, r8
    r9 = t61;

    // 0x180dffd9f: imul r9, rsi
    r9 = t62;

    // 0x180dffda3: xor r9, rax
    r9 = t63;

    // 0x180dffdb0: xor rcx, r9
    rcx = t64;

    // 0x180dffdb5: or rcx, rdi
    rcx = t65;

    // 0x180dffdb8: sete sil
    rsi = t66;

    // 0x180dffdc6: mov r8, r10
    r8 = v3280;

    // 0x180dffdc9: xor r8, rdi
    r8 = t67;

    // 0x180dffdcc: imul r8, rdi
    r8 = t68;

    // 0x180dffdd0: mov rcx, r8
    rcx = v3529;

    // 0x180dffdd3: shr rcx, 0x3c
    rcx = t69;

    // 0x180dffdd7: mov r9, r8
    r9 = v3529;

    // 0x180dffdda: shr r9, 0x20
    r9 = t70;

    // 0x180dffdde: shr r9, cl
    r9 = t71;

    // 0x180dffde1: xor r9, r8
    r9 = t72;

    // 0x180dffde4: imul r9, rdi
    r9 = t73;

    // 0x180dffde8: xor r9, rax
    r9 = t74;

    // 0x180dffdfa: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2411;

    // 0x180dffe02: sete al
    rax = t75;

    // 0x180dffe05: and eax, esi
    rax = t76;

    // 0x180dffe07: imul rax, rdx
    rax = t77;

    // 0x180dffe15: mov r8, rbx
    r8 = v3593;

    // 0x180dffe18: xor r8, rdi
    r8 = v3609;

    // 0x180dffe1f: mov rcx, r8
    rcx = v3620;

    // 0x180dffe26: mov rsi, r8
    rsi = v3620;

    // 0x180dffe3a: mov r10, rbx
    r10 = v3593;

    // 0x180dffe3d: xor r10, r9
    r10 = v3649;

    // 0x180dffe44: mov rcx, r10
    rcx = v3660;

    // 0x180dffe4b: mov rdx, r10
    rdx = v3660;

    // 0x180dffe7d: mov r10, rbx
    r10 = v3593;

    // 0x180dffe80: mov r8, rbx
    r8 = v3593;

    // 0x180dffe83: xor r8, rsi
    r8 = v3727;

    // 0x180dffe8a: mov rcx, r8
    rcx = v3740;

    // 0x180dffe91: mov r9, r8
    r9 = v3740;

    // 0x180dffe98: shr r9, cl
    r9 = v3755;

    // 0x180dffec6: sub rsi, rax
    rsi = t78;

    // 0x180dffec9: imul rsi, r8
    rsi = v3818;

    // 0x180dffedd: mov r8, r10
    r8 = v3729;

    // 0x180dffee0: mov r12, r10
    r12 = v3729;

    // 0x180dffee7: xor r8, rdi
    r8 = v3839;

    // 0x180dffeee: mov rcx, r8
    rcx = v3863;

    // 0x180dffef5: mov r9, r8
    r9 = v3863;

    // 0x180dfff1f: mov r10, rdi
    r10 = v3934;

    // 0x180dfff2c: mov r8, r12
    r8 = v3843;

    // 0x180dfff2f: xor r8, rdi
    r8 = v3938;

    // 0x180dfff36: mov rcx, r8
    rcx = v3949;

    // 0x180dfff3d: mov r9, r8
    r9 = v3949;

    // 0x180dfff5c: add rsi, rax
    rsi = t79;

    // 0x180dfff5f: sub r9, rsi
    r9 = t80;

    // 0x180dfff6c: add r13, r9
    r13 = t81;

    // 0x180dfff83: add r13, rsi
    r13 = v4016;

    // 0x180dfff90: mov rdi, r11
    rdi = v2995;

    // 0x180dfff93: xor rdi, rsi
    rdi = t82;

    // 0x180dfff96: imul rdi, rsi
    rdi = t83;

    // 0x180dfff9a: mov rcx, rdi
    rcx = v4077;

    // 0x180dfff9d: shr rcx, 0x3c
    rcx = t84;

    // 0x180dfffa1: mov rax, rdi
    rax = v4077;

    // 0x180dfffa4: shr rax, 0x20
    rax = t85;

    // 0x180dfffa8: shr rax, cl
    rax = t86;

    // 0x180dfffab: xor rax, rdi
    rax = t87;

    // 0x180dfffb8: mov r9, r11
    r9 = v2995;

    // 0x180dfffbb: xor r9, r8
    r9 = t88;

    // 0x180dfffbe: imul r9, r8
    r9 = t89;

    // 0x180dfffc2: mov rcx, r9
    rcx = v4124;

    // 0x180dfffc5: shr rcx, 0x3c
    rcx = t90;

    // 0x180dfffc9: mov rdi, r9
    rdi = v4124;

    // 0x180dfffcc: shr rdi, 0x20
    rdi = t91;

    // 0x180dfffd0: shr rdi, cl
    rdi = t92;

    // 0x180dfffd3: imul rax, rsi
    rax = t93;

    // 0x180dfffd7: xor rdi, r9
    rdi = t94;

    // 0x180dfffda: imul rdi, r8
    rdi = t95;

    // 0x180dfffde: xor rdi, rax
    rdi = t96;

    // 0x180dfffeb: mov r8, r11
    r8 = v2995;

    // 0x180dfffee: xor r8, rsi
    r8 = t97;

    // 0x180dffff1: imul r8, rsi
    r8 = t98;

    // 0x180dffff5: mov rcx, r8
    rcx = v4186;

    // 0x180dffff8: shr rcx, 0x3c
    rcx = t99;

    // 0x180dffffc: mov r9, r8
    r9 = v4186;

    // 0x180dfffff: shr r9, 0x20
    r9 = t100;

    // 0x180e00003: shr r9, cl
    r9 = t101;

    // 0x180e00010: xor rcx, rdi
    rcx = t102;

    // 0x180e00013: xor r9, r8
    r9 = t103;

    // 0x180e00016: imul r9, rsi
    r9 = t104;

    // 0x180e0001a: xor r9, rax
    r9 = t105;

    // 0x180e00027: xor rsi, r9
    rsi = t106;

    // 0x180e0002a: mov r9, r14
    r9 = v2798;

    // 0x180e0003c: sub r8, r13
    r8 = t107;

    // 0x180e00046: imul r8, rdi
    r8 = v4264;

    // 0x180e0004a: mov r14, r8
    r14 = v4285;

    // 0x180e00051: or rsi, rcx
    rsi = t108;

    // 0x180e00054: sete bl
    rbx = t109;

    // 0x180e00065: mov rdi, r11
    rdi = v2995;

    // 0x180e00068: xor rdi, rsi
    rdi = t110;

    // 0x180e0006b: imul rdi, rsi
    rdi = t111;

    // 0x180e0006f: mov rcx, rdi
    rcx = v4333;

    // 0x180e00072: shr rcx, 0x3c
    rcx = t112;

    // 0x180e00076: mov r8, rdi
    r8 = v4333;

    // 0x180e00079: shr r8, 0x20
    r8 = t113;

    // 0x180e0007d: shr r8, cl
    r8 = t114;

    // 0x180e00080: xor r8, rdi
    r8 = t115;

    // 0x180e00083: imul r8, rsi
    r8 = t116;

    // 0x180e00087: and bl, dl
    rbx = t117;

    // 0x180e00089: xor r8, rax
    r8 = t118;

    // 0x180e0009b: sete dl
    rdx = t119;

    // 0x180e0009e: mov rdi, rdx
    rdi = v4404;

    // 0x180e000ab: mov rsi, r11
    rsi = v2995;

    // 0x180e000ae: xor rsi, rdx
    rsi = t120;

    // 0x180e000b1: imul rsi, rdx
    rsi = t121;

    // 0x180e000b5: mov rcx, rsi
    rcx = v4419;

    // 0x180e000b8: shr rcx, 0x3c
    rcx = t122;

    // 0x180e000bc: mov r12, rsi
    r12 = v4419;

    // 0x180e000bf: shr r12, 0x20
    r12 = t123;

    // 0x180e000c3: shr r12, cl
    r12 = t124;

    // 0x180e000c6: movzx ecx, bl
    rcx = t125;

    // 0x180e000c9: and edi, ecx
    rdi = t126;

    // 0x180e000cf: xor r12, rsi
    r12 = t127;

    // 0x180e000d2: imul r12, rdx
    r12 = t128;

    // 0x180e000d6: xor r12, rax
    r12 = t129;

    // 0x180e000d9: mov rax, r12
    rax = v4482;

    // 0x180e000e0: sub rax, r13
    rax = t130;

    // 0x180e000e3: sub rax, r14
    rax = t131;

    // 0x180e000f0: add r14, rax
    r14 = t132;

    // 0x180e000f3: imul r14, rdi
    r14 = t133;

    // 0x180e00108: seta r11b
    r11 = t134;

    // 0x180e0010c: mov r10, qword ptr [r15 + 0xb8]
    r10 = v2054;

    // 0x180e0011d: mov r8, r10
    r8 = v4555;

    // 0x180e00120: xor r8, rsi
    r8 = t135;

    // 0x180e00123: imul r8, rsi
    r8 = t136;

    // 0x180e00127: mov rcx, r8
    rcx = v4568;

    // 0x180e0012a: shr rcx, 0x3c
    rcx = t137;

    // 0x180e0012e: mov rax, r8
    rax = v4568;

    // 0x180e00131: shr rax, 0x20
    rax = t138;

    // 0x180e00135: shr rax, cl
    rax = t139;

    // 0x180e0013c: mov rcx, qword ptr [r15]
    rcx = v2710;

    // 0x180e00143: mov rcx, qword ptr [r15 + 0x38]
    rcx = v2050;

    // 0x180e0014b: mov rcx, qword ptr [r15 + 0x50]
    rcx = v2234;

    // 0x180e00153: mov rcx, qword ptr [r15 + 0x80]
    rcx = v2049;

    // 0x180e00168: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2870;

    // 0x180e0016c: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2900;

    // 0x180e00177: xor rax, r8
    rax = t140;

    // 0x180e0017a: imul rax, rsi
    rax = t141;

    // 0x180e00188: mov r8, r10
    r8 = v4555;

    // 0x180e0018b: xor r8, rsi
    r8 = t142;

    // 0x180e0018e: imul r8, rsi
    r8 = t143;

    // 0x180e00192: mov rcx, r8
    rcx = v4699;

    // 0x180e00195: shr rcx, 0x3c
    rcx = t144;

    // 0x180e00199: mov rbx, r8
    rbx = v4699;

    // 0x180e0019c: shr rbx, 0x20
    rbx = t145;

    // 0x180e001a0: shr rbx, cl
    rbx = t146;

    // 0x180e001a3: xor rbx, r8
    rbx = t147;

    // 0x180e001a6: imul rbx, rsi
    rbx = t148;

    // 0x180e001aa: xor rbx, rax
    rbx = t149;

    // 0x180e001b7: xor rdi, rbx
    rdi = t150;

    // 0x180e001c4: mov r8, r10
    r8 = v4555;

    // 0x180e001c7: xor r8, rsi
    r8 = t151;

    // 0x180e001ca: imul r8, rsi
    r8 = t152;

    // 0x180e001ce: mov rcx, r8
    rcx = v4766;

    // 0x180e001d1: shr rcx, 0x3c
    rcx = t153;

    // 0x180e001d5: mov rbx, r8
    rbx = v4766;

    // 0x180e001d8: shr rbx, 0x20
    rbx = t154;

    // 0x180e001dc: shr rbx, cl
    rbx = t155;

    // 0x180e001df: xor rbx, r8
    rbx = t156;

    // 0x180e001e2: imul rbx, rsi
    rbx = t157;

    // 0x180e001e6: xor rbx, rax
    rbx = t158;

    // 0x180e001f3: xor rcx, rbx
    rcx = t159;

    // 0x180e001fc: mov rdx, qword ptr [rbp - 8]
    rdx = v4285;

    // 0x180e00200: lea rsi, [rdx + r14]
    rsi = t160;

    // 0x180e00204: add rsi, r13
    rsi = t161;

    // 0x180e00211: sub r8, rsi
    r8 = t162;

    // 0x180e0021b: imul r8, rdx
    r8 = v4845;

    // 0x180e0021f: or rcx, rdi
    rcx = t163;

    // 0x180e00222: sete bl
    rbx = t164;

    // 0x180e0022f: mov r9, r10
    r9 = v4555;

    // 0x180e00232: xor r9, rdx
    r9 = t165;

    // 0x180e00235: imul r9, rdx
    r9 = t166;

    // 0x180e00239: mov rcx, r9
    rcx = v4890;

    // 0x180e0023c: shr rcx, 0x3c
    rcx = t167;

    // 0x180e00240: mov rdi, r9
    rdi = v4890;

    // 0x180e00243: shr rdi, 0x20
    rdi = t168;

    // 0x180e00247: shr rdi, cl
    rdi = t169;

    // 0x180e00254: mov r13, qword ptr [rbp - 0x98]
    r13 = v2958;

    // 0x180e0025b: mov r15, qword ptr [rbp - 0x80]
    r15 = v3218;

    // 0x180e00263: xor rdi, r9
    rdi = t170;

    // 0x180e00266: imul rdi, rdx
    rdi = t171;

    // 0x180e0026a: and bl, r11b
    rbx = t172;

    // 0x180e0026d: xor rdi, rax
    rdi = t173;

    // 0x180e00280: sete r9b
    r9 = t174;

    // 0x180e0028e: xor r10, rdi
    r10 = t175;

    // 0x180e00291: imul r10, rdi
    r10 = t176;

    // 0x180e00295: mov rcx, r10
    rcx = v4989;

    // 0x180e00298: shr rcx, 0x3c
    rcx = t177;

    // 0x180e0029c: mov rdx, r10
    rdx = v4989;

    // 0x180e0029f: shr rdx, 0x20
    rdx = t178;

    // 0x180e002a3: shr rdx, cl
    rdx = t179;

    // 0x180e002a6: movzx ecx, bl
    rcx = t180;

    // 0x180e002a9: and r9d, ecx
    r9 = t181;

    // 0x180e002ac: xor rdx, r10
    rdx = t182;

    // 0x180e002af: imul rdx, rdi
    rdx = t183;

    // 0x180e002b3: xor rdx, rax
    rdx = t184;

    // 0x180e002b6: mov rax, rdx
    rax = v5041;

    // 0x180e002b9: sub rax, qword ptr [rbp - 0x38]
    rax = t185;

    // 0x180e002bd: sub rax, qword ptr [rbp - 8]
    rax = t186;

    // 0x180e002c1: sub rax, r14
    rax = t187;

    // 0x180e002c4: sub rax, r8
    rax = t188;

    // 0x180e002d1: add rcx, rax
    rcx = t189;

    // 0x180e002d4: add rsi, qword ptr [rbp - 0x20]
    rsi = t190;

    // 0x180e002d8: add rsi, r8
    rsi = t191;

    // 0x180e002e5: add rax, rsi
    rax = t192;

    // 0x180e002e8: imul rcx, r9
    rcx = t193;

    // 0x180e002ec: add rax, rcx
    rax = t194;

    // 0x180e002fd: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4251;

    // 0x180e00324: mov r15, qword ptr [rbp - 0x68]
    r15 = v2995;

    // 0x180e00328: mov r10, r15
    r10 = v5185;

    // 0x180e0032b: shr r10, cl
    r10 = t195;

    // 0x180e0032e: mov rax, qword ptr [rbp - 0x18]
    rax = v4272;

    // 0x180e00332: mov r11, qword ptr [rbp - 0x60]
    r11 = v4453;

    // 0x180e00336: or rax, r11
    rax = t196;

    // 0x180e0033d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3798;

    // 0x180e00341: mov r13, qword ptr [rbp - 0x10]
    r13 = v4853;

    // 0x180e00345: or rcx, r13
    rcx = v5218;

    // 0x180e00348: or rcx, r9
    rcx = t197;

    // 0x180e0034b: or rcx, rax
    rcx = t198;

    // 0x180e0034e: or rcx, qword ptr [rbp - 0x28]
    rcx = v5236;

    // 0x180e00352: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3280;

    // 0x180e00359: mov rax, qword ptr [rbp - 0x48]
    rax = v4621;

    // 0x180e0035d: sub rbx, rax
    rbx = t199;

    // 0x180e00360: imul rbx, rcx
    rbx = t200;

    // 0x180e00364: add rbx, rax
    rbx = t201;

    // 0x180e00367: mov r14, rbx
    r14 = v5266;

    // 0x180e0036a: mov rbx, rax
    rbx = v5252;

    // 0x180e0036d: sub rbx, r10
    rbx = t202;

    // 0x180e00370: imul rbx, rcx
    rbx = t203;

    // 0x180e00374: add rbx, r10
    rbx = t204;

    // 0x180e00377: mov rax, qword ptr [rbp - 0x50]
    rax = v2792;

    // 0x180e0037b: mov r10, qword ptr [rbp - 8]
    r10 = v5122;

    // 0x180e00386: mov r10, r15
    r10 = v5185;

    // 0x180e00389: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4647;

    // 0x180e0038d: sub r10, rbx
    r10 = t205;

    // 0x180e00390: imul r10, rcx
    r10 = t206;

    // 0x180e00394: add r10, rbx
    r10 = t207;

    // 0x180e0039b: mov r10, qword ptr [rbp - 0x78]
    r10 = v3729;

    // 0x180e0039f: sub r10, rbx
    r10 = t208;

    // 0x180e003a2: imul r10, rcx
    r10 = t209;

    // 0x180e003a6: add r10, rbx
    r10 = t210;

    // 0x180e003a9: mov r15, r10
    r15 = v5373;

    // 0x180e003ac: mov r10, rbx
    r10 = v5326;

    // 0x180e003af: sub r10, rdi
    r10 = t211;

    // 0x180e003bc: add rbx, r10
    rbx = t212;

    // 0x180e003bf: imul rbx, rcx
    rbx = t213;

    // 0x180e003d0: add rcx, rbx
    rcx = t214;

    // 0x180e00402: add rdi, r12
    rdi = t215;

    // 0x180e00405: imul rdi, r11
    rdi = t216;

    // 0x180e00410: sub r8, rdi
    r8 = t217;

    // 0x180e00413: imul r8, r13
    r8 = v5492;

    // 0x180e00417: sub rdx, rdi
    rdx = t218;

    // 0x180e0041a: sub rdx, r8
    rdx = t219;

    // 0x180e00427: add r10, rdx
    r10 = t220;

    // 0x180e0042a: imul r10, r9
    r10 = t221;

    // 0x180e0042e: or r9, r13
    r9 = t222;

    // 0x180e0043e: imul rcx, r9
    rcx = t223;

    // 0x180e00442: add rdx, rcx
    rdx = t224;

    // 0x180e0044c: mov r11, qword ptr [rbp - 0x70]
    r11 = v4634;

    // 0x180e00450: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4608;

    // 0x180e00457: add rcx, rdi
    rcx = t225;

    // 0x180e0045a: add rcx, r8
    rcx = t226;

    // 0x180e0045d: mov rdx, rcx
    rdx = v5594;

    // 0x180e0046a: add rcx, rdx
    rcx = t227;

    // 0x180e0046d: add rcx, r10
    rcx = t228;

    // 0x180e00477: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3980;

    // 0x180e0047b: or rdx, qword ptr [rbp - 0x30]
    rdx = v3798;

    // 0x180e00489: imul rcx, rdx
    rcx = v5642;

    // 0x180e0049e: imul rsi, rdx
    rsi = v5650;

    // 0x180e004af: imul rdx, qword ptr [rbp - 0x18]
    rdx = t229;

    // 0x180e004b4: sub rsi, rdx
    rsi = t230;

    // 0x180e004b7: mov rdi, rsi
    rdi = v5676;

    // 0x180e004c4: add rsi, rdi
    rsi = t231;

    // 0x180e004c7: imul rsi, r9
    rsi = t232;

    // 0x180e004ce: add rcx, rdx
    rcx = t233;

    // 0x180e004d1: add rcx, rsi
    rcx = t234;

    // 0x180e004de: add rdx, rcx
    rdx = t235;

    // 0x180e004e1: add rdx, qword ptr [rbp - 8]
    rdx = t236;

    // 0x180e004e5: mov r12, rax
    r12 = v5298;

    // 0x180e004ef: pop rbp
    rbp = v2057;

    // 0x180390588: mov rax, qword ptr [r12 + 0x198]
    rax = v5555;

    // 0x180390590: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5614;

    // 0x18039059f: mov rsp, r12
    rsp = v5742;

    // 0x1803905a2: lea rdx, [r12 + rax]
    rdx = t237;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t238;
    zmm0 = t239;
    zmm0 = t240;
    zmm0 = t241;
    zmm0 = t242;
    zmm0 = t243;
    zmm0 = t244;
    zmm0 = t245;
    zmm0 = t246;
    zmm0 = t247;
    zmm0 = t248;
    zmm0 = t249;

    // 0x1803905ba: add rsp, rax
    rsp = t250;

    // 0x1803905d6: mov r12, rsp
    r12 = v6566;

    // 0x1803905d9: and rsp, 0xfffffffffffffff0
    rsp = t251;

    // 0x1803905dd: sub rsp, 8
    rsp = t252;

    // 0x1809cba93: mov rax, qword ptr [r12]
    rax = v5300;

    // 0x1809cbaa1: add rcx, rax
    rcx = t253;

    // 0x1809cbab2: add rdx, rax
    rdx = t254;

    // 0x1809cbabd: add rcx, qword ptr [r12 + 0x50]
    rcx = t255;

    // 0x1809cbacc: add rax, rcx
    rax = t256;

    // 0x180dffb7f: push rbp
    rsp = t257;

    // 0x180dffb80: mov rbp, rsp
    rbp = v6658;

    // 0x180dffb83: sub rsp, 0xa0
    rsp = t258;

    // 0x180dffb8a: mov r15, r12
    r15 = v6575;

    // 0x180dffb8d: mov rdi, qword ptr [r12 + 0x78]
    rdi = v5340;

    // 0x180dffb9a: mov r14, qword ptr [r12 + 0x198]
    r14 = v6619;

    // 0x180dffbac: xor r9, r14
    r9 = t259;

    // 0x180dffbbf: seta r13b
    r13 = t260;

    // 0x180dffbc3: lea rcx, [rbp - 0xa0]
    rcx = t261;

    // 0x180dffbca: sub rcx, rax
    rcx = t262;

    // 0x180dffbcd: mov rdx, rcx
    rdx = v6718;

    // 0x180dffbd0: sub rdx, r9
    rdx = t263;

    // 0x180dffbdd: add rsi, rdx
    rsi = t264;

    // 0x180dffbe0: imul rsi, r13
    rsi = t265;

    // 0x180dffbe4: add r9, rax
    r9 = t266;

    // 0x180dffbe7: add r9, rsi
    r9 = t267;

    // 0x180dffbf8: xor rdx, r14
    rdx = t268;

    // 0x180dffc05: add rsi, rdx
    rsi = t269;

    // 0x180dffc19: xor rsi, r14
    rsi = t270;

    // 0x180dffc1c: sub rcx, rsi
    rcx = t271;

    // 0x180dffc29: add rdx, rcx
    rdx = t272;

    // 0x180dffc2c: imul rdx, r13
    rdx = t273;

    // 0x180dffc30: add rsi, rax
    rsi = t274;

    // 0x180dffc33: add rsi, rdx
    rsi = t275;

    // 0x180dffc42: mov rcx, rdi
    rcx = v6682;

    // 0x180dffc45: mov eax, ecx
    rax = t276;

    // 0x180dffc47: or eax, edx
    rax = t277;

    // 0x180dffc49: lea esi, [rdi + rdx]
    rsi = t278;

    // 0x180dffc4c: mov r11, rdi
    r11 = v6682;

    // 0x180dffc54: and esi, ecx
    rsi = t279;

    // 0x180dffc56: neg eax
    rax = t280;

    // 0x180dffc58: add eax, edi
    rax = t281;

    // 0x180dffc5a: add eax, 0x3fff
    rax = t282;

    // 0x180dffc5f: and eax, ecx
    rax = t283;

    // 0x180dffc65: setb cl
    rcx = t284;

    // 0x180dffc6c: seta dl
    rdx = t285;

    // 0x180dffc6f: mov esi, ecx
    rsi = t286;

    // 0x180dffc71: sub esi, edx
    rsi = t287;

    // 0x180dffc73: mov rdi, rsi
    rdi = v6968;

    // 0x180dffc76: shl rdi, 0x19
    rdi = t288;

    // 0x180dffc7a: or rax, rdi
    rax = t289;

    // 0x180dffc7d: mov edi, r11d
    rdi = t290;

    // 0x180dffc80: shr edi, 0x19
    rdi = t291;

    // 0x180dffc83: mov ebx, ecx
    rbx = t292;

    // 0x180dffc85: add ebx, edi
    rbx = t293;

    // 0x180dffc87: sete r8b
    r8 = t294;

    // 0x180dffc8b: and cl, r8b
    rcx = t295;

    // 0x180dffc93: seta r8b
    r8 = t296;

    // 0x180dffc99: add edi, edx
    rdi = t297;

    // 0x180dffc9b: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v5274;

    // 0x180dffca3: movzx ecx, cl
    rcx = t298;

    // 0x180dffca6: sete sil
    rsi = t299;

    // 0x180dffcaa: and esi, edx
    rsi = t300;

    // 0x180dffcac: or esi, r8d
    rsi = t301;

    // 0x180dffcaf: sub ecx, esi
    rcx = t302;

    // 0x180dffcb1: shl rcx, 0x32
    rcx = t303;

    // 0x180dffcbf: and rdx, rax
    rdx = t304;

    // 0x180dffcc2: or rdx, rcx
    rdx = t305;

    // 0x180dffcd3: mov rax, rdi
    rax = v7057;

    // 0x180dffcd6: xor rdi, rdx
    rdi = t306;

    // 0x180dffcd9: imul rdi, rdx
    rdi = t307;

    // 0x180dffcdd: mov rcx, rdi
    rcx = v7135;

    // 0x180dffce0: shr rcx, 0x3c
    rcx = t308;

    // 0x180dffce4: mov rsi, rdi
    rsi = v7135;

    // 0x180dffce7: shr rsi, 0x20
    rsi = t309;

    // 0x180dffceb: shr rsi, cl
    rsi = t310;

    // 0x180dffcf8: mov r9, rax
    r9 = v7126;

    // 0x180dffcfb: mov r10, rax
    r10 = v7126;

    // 0x180dffcfe: xor r9, r8
    r9 = t311;

    // 0x180dffd01: imul r9, r8
    r9 = t312;

    // 0x180dffd05: mov rcx, r9
    rcx = v7177;

    // 0x180dffd08: shr rcx, 0x3c
    rcx = t313;

    // 0x180dffd0c: mov rax, r9
    rax = v7177;

    // 0x180dffd0f: shr rax, 0x20
    rax = t314;

    // 0x180dffd13: shr rax, cl
    rax = t315;

    // 0x180dffd16: xor rsi, rdi
    rsi = t316;

    // 0x180dffd19: imul rsi, rdx
    rsi = t317;

    // 0x180dffd1d: xor rax, r9
    rax = t318;

    // 0x180dffd20: imul rax, r8
    rax = t319;

    // 0x180dffd24: xor rsi, rax
    rsi = t320;

    // 0x180dffd31: add rdx, rsi
    rdx = t321;

    // 0x180dffd3e: mov rdi, r10
    rdi = v7168;

    // 0x180dffd41: xor rdi, rsi
    rdi = t322;

    // 0x180dffd44: imul rdi, rsi
    rdi = t323;

    // 0x180dffd48: mov rcx, rdi
    rcx = v7256;

    // 0x180dffd4b: shr rcx, 0x3c
    rcx = t324;

    // 0x180dffd4f: mov r8, rdi
    r8 = v7256;

    // 0x180dffd52: shr r8, 0x20
    r8 = t325;

    // 0x180dffd56: shr r8, cl
    r8 = t326;

    // 0x180dffd59: xor r8, rdi
    r8 = t327;

    // 0x180dffd5c: imul r8, rsi
    r8 = t328;

    // 0x180dffd60: xor r8, rax
    r8 = t329;

    // 0x180dffd6d: xor rdi, r8
    rdi = t330;

    // 0x180dffd7a: mov r8, r10
    r8 = v7168;

    // 0x180dffd84: xor r8, rsi
    r8 = t331;

    // 0x180dffd87: imul r8, rsi
    r8 = t332;

    // 0x180dffd8b: mov rcx, r8
    rcx = v7334;

    // 0x180dffd8e: shr rcx, 0x3c
    rcx = t333;

    // 0x180dffd92: mov r9, r8
    r9 = v7334;

    // 0x180dffd95: shr r9, 0x20
    r9 = t334;

    // 0x180dffd99: shr r9, cl
    r9 = t335;

    // 0x180dffd9c: xor r9, r8
    r9 = t336;

    // 0x180dffd9f: imul r9, rsi
    r9 = t337;

    // 0x180dffda3: xor r9, rax
    r9 = t338;

    // 0x180dffdb0: xor rcx, r9
    rcx = t339;

    // 0x180dffdb5: or rcx, rdi
    rcx = t340;

    // 0x180dffdb8: sete sil
    rsi = t341;

    // 0x180dffdc6: mov r8, r10
    r8 = v7168;

    // 0x180dffdc9: xor r8, rdi
    r8 = t342;

    // 0x180dffdcc: imul r8, rdi
    r8 = t343;

    // 0x180dffdd0: mov rcx, r8
    rcx = v7417;

    // 0x180dffdd3: shr rcx, 0x3c
    rcx = t344;

    // 0x180dffdd7: mov r9, r8
    r9 = v7417;

    // 0x180dffdda: shr r9, 0x20
    r9 = t345;

    // 0x180dffdde: shr r9, cl
    r9 = t346;

    // 0x180dffde1: xor r9, r8
    r9 = t347;

    // 0x180dffde4: imul r9, rdi
    r9 = t348;

    // 0x180dffde8: xor r9, rax
    r9 = t349;

    // 0x180dffdfa: mov rbx, qword ptr [r12 + 0x170]
    rbx = v5381;

    // 0x180dffe02: sete al
    rax = t350;

    // 0x180dffe05: and eax, esi
    rax = t351;

    // 0x180dffe07: imul rax, rdx
    rax = t352;

    // 0x180dffe15: mov r8, rbx
    r8 = v7481;

    // 0x180dffe18: xor r8, rdi
    r8 = t353;

    // 0x180dffe1b: imul r8, rdi
    r8 = t354;

    // 0x180dffe1f: mov rcx, r8
    rcx = v7508;

    // 0x180dffe22: shr rcx, 0x3c
    rcx = t355;

    // 0x180dffe26: mov rsi, r8
    rsi = v7508;

    // 0x180dffe29: shr rsi, 0x20
    rsi = t356;

    // 0x180dffe2d: shr rsi, cl
    rsi = t357;

    // 0x180dffe3a: mov r10, rbx
    r10 = v7481;

    // 0x180dffe3d: xor r10, r9
    r10 = t358;

    // 0x180dffe40: imul r10, r9
    r10 = t359;

    // 0x180dffe44: mov rcx, r10
    rcx = v7548;

    // 0x180dffe47: shr rcx, 0x3c
    rcx = t360;

    // 0x180dffe4b: mov rdx, r10
    rdx = v7548;

    // 0x180dffe4e: shr rdx, 0x20
    rdx = t361;

    // 0x180dffe52: shr rdx, cl
    rdx = t362;

    // 0x180dffe55: xor rsi, r8
    rsi = t363;

    // 0x180dffe58: imul rsi, rdi
    rsi = t364;

    // 0x180dffe5c: xor rdx, r10
    rdx = t365;

    // 0x180dffe5f: imul rdx, r9
    rdx = t366;

    // 0x180dffe63: xor rsi, rdx
    rsi = t367;

    // 0x180dffe70: xor rdi, rsi
    rdi = t368;

    // 0x180dffe7d: mov r10, rbx
    r10 = v7481;

    // 0x180dffe80: mov r8, rbx
    r8 = v7481;

    // 0x180dffe83: xor r8, rsi
    r8 = t369;

    // 0x180dffe86: imul r8, rsi
    r8 = t370;

    // 0x180dffe8a: mov rcx, r8
    rcx = v7628;

    // 0x180dffe8d: shr rcx, 0x3c
    rcx = t371;

    // 0x180dffe91: mov r9, r8
    r9 = v7628;

    // 0x180dffe94: shr r9, 0x20
    r9 = t372;

    // 0x180dffe98: shr r9, cl
    r9 = t373;

    // 0x180dffe9b: xor r9, r8
    r9 = t374;

    // 0x180dffe9e: imul r9, rsi
    r9 = t375;

    // 0x180dffea2: xor r9, rdx
    r9 = t376;

    // 0x180dffeaf: xor rcx, r9
    rcx = t377;

    // 0x180dffeb2: mov r8d, r14d
    r8 = t378;

    // 0x180dffeb5: and r8d, r13d
    r8 = t379;

    // 0x180dffec6: sub rsi, rax
    rsi = t380;

    // 0x180dffec9: imul rsi, r8
    rsi = t381;

    // 0x180dffecd: or rcx, rdi
    rcx = t382;

    // 0x180dffed0: sete bl
    rbx = t383;

    // 0x180dffedd: mov r8, r10
    r8 = v7617;

    // 0x180dffee0: mov r12, r10
    r12 = v7617;

    // 0x180dffee7: xor r8, rdi
    r8 = t384;

    // 0x180dffeea: imul r8, rdi
    r8 = t385;

    // 0x180dffeee: mov rcx, r8
    rcx = v7753;

    // 0x180dffef1: shr rcx, 0x3c
    rcx = t386;

    // 0x180dffef5: mov r9, r8
    r9 = v7753;

    // 0x180dffef8: shr r9, 0x20
    r9 = t387;

    // 0x180dffefc: shr r9, cl
    r9 = t388;

    // 0x180dffeff: xor r9, r8
    r9 = t389;

    // 0x180dfff02: imul r9, rdi
    r9 = t390;

    // 0x180dfff06: and r13b, bl
    r13 = t391;

    // 0x180dfff09: xor r9, rdx
    r9 = t392;

    // 0x180dfff1b: sete dil
    rdi = t393;

    // 0x180dfff1f: mov r10, rdi
    r10 = v7824;

    // 0x180dfff2c: mov r8, r12
    r8 = v7733;

    // 0x180dfff2f: xor r8, rdi
    r8 = t394;

    // 0x180dfff32: imul r8, rdi
    r8 = t395;

    // 0x180dfff36: mov rcx, r8
    rcx = v7839;

    // 0x180dfff39: shr rcx, 0x3c
    rcx = t396;

    // 0x180dfff3d: mov r9, r8
    r9 = v7839;

    // 0x180dfff40: shr r9, 0x20
    r9 = t397;

    // 0x180dfff44: shr r9, cl
    r9 = t398;

    // 0x180dfff47: movzx ecx, r13b
    rcx = t399;

    // 0x180dfff4b: and r10d, ecx
    r10 = t400;

    // 0x180dfff52: xor r9, r8
    r9 = t401;

    // 0x180dfff55: imul r9, rdi
    r9 = t402;

    // 0x180dfff59: xor r9, rdx
    r9 = t403;

    // 0x180dfff5c: add rsi, rax
    rsi = t404;

    // 0x180dfff5f: sub r9, rsi
    r9 = t405;

    // 0x180dfff6c: add r13, r9
    r13 = t406;

    // 0x180dfff6f: imul r13, r10
    r13 = t407;

    // 0x180dfff80: seta dl
    rdx = t408;

    // 0x180dfff83: add r13, rsi
    r13 = t409;

    // 0x180dfff90: mov rdi, r11
    rdi = v6883;

    // 0x180dfff93: xor rdi, rsi
    rdi = t410;

    // 0x180dfff96: imul rdi, rsi
    rdi = t411;

    // 0x180dfff9a: mov rcx, rdi
    rcx = v7970;

    // 0x180dfff9d: shr rcx, 0x3c
    rcx = t412;

    // 0x180dfffa1: mov rax, rdi
    rax = v7970;

    // 0x180dfffa4: shr rax, 0x20
    rax = t413;

    // 0x180dfffa8: shr rax, cl
    rax = t414;

    // 0x180dfffab: xor rax, rdi
    rax = t415;

    // 0x180dfffb8: mov r9, r11
    r9 = v6883;

    // 0x180dfffbb: xor r9, r8
    r9 = t416;

    // 0x180dfffbe: imul r9, r8
    r9 = t417;

    // 0x180dfffc2: mov rcx, r9
    rcx = v8017;

    // 0x180dfffc5: shr rcx, 0x3c
    rcx = t418;

    // 0x180dfffc9: mov rdi, r9
    rdi = v8017;

    // 0x180dfffcc: shr rdi, 0x20
    rdi = t419;

    // 0x180dfffd0: shr rdi, cl
    rdi = t420;

    // 0x180dfffd3: imul rax, rsi
    rax = t421;

    // 0x180dfffd7: xor rdi, r9
    rdi = t422;

    // 0x180dfffda: imul rdi, r8
    rdi = t423;

    // 0x180dfffde: xor rdi, rax
    rdi = t424;

    // 0x180dfffeb: mov r8, r11
    r8 = v6883;

    // 0x180dfffee: xor r8, rsi
    r8 = t425;

    // 0x180dffff1: imul r8, rsi
    r8 = t426;

    // 0x180dffff5: mov rcx, r8
    rcx = v8079;

    // 0x180dffff8: shr rcx, 0x3c
    rcx = t427;

    // 0x180dffffc: mov r9, r8
    r9 = v8079;

    // 0x180dfffff: shr r9, 0x20
    r9 = t428;

    // 0x180e00003: shr r9, cl
    r9 = t429;

    // 0x180e00010: xor rcx, rdi
    rcx = t430;

    // 0x180e00013: xor r9, r8
    r9 = t431;

    // 0x180e00016: imul r9, rsi
    r9 = t432;

    // 0x180e0001a: xor r9, rax
    r9 = t433;

    // 0x180e00027: xor rsi, r9
    rsi = t434;

    // 0x180e0002a: mov r9, r14
    r9 = v6686;

    // 0x180e0002d: mov ebx, r9d
    rbx = t435;

    // 0x180e00030: and bl, dl
    rbx = t436;

    // 0x180e0003c: sub r8, r13
    r8 = t437;

    // 0x180e0003f: movzx edi, bl
    rdi = t438;

    // 0x180e00046: imul r8, rdi
    r8 = t439;

    // 0x180e0004a: mov r14, r8
    r14 = v8181;

    // 0x180e00051: or rsi, rcx
    rsi = t440;

    // 0x180e00054: sete bl
    rbx = t441;

    // 0x180e00065: mov rdi, r11
    rdi = v6883;

    // 0x180e00068: xor rdi, rsi
    rdi = t442;

    // 0x180e0006b: imul rdi, rsi
    rdi = t443;

    // 0x180e0006f: mov rcx, rdi
    rcx = v8229;

    // 0x180e00072: shr rcx, 0x3c
    rcx = t444;

    // 0x180e00076: mov r8, rdi
    r8 = v8229;

    // 0x180e00079: shr r8, 0x20
    r8 = t445;

    // 0x180e0007d: shr r8, cl
    r8 = t446;

    // 0x180e00080: xor r8, rdi
    r8 = t447;

    // 0x180e00083: imul r8, rsi
    r8 = t448;

    // 0x180e00087: and bl, dl
    rbx = t449;

    // 0x180e00089: xor r8, rax
    r8 = t450;

    // 0x180e0009b: sete dl
    rdx = t451;

    // 0x180e0009e: mov rdi, rdx
    rdi = v8300;

    // 0x180e000ab: mov rsi, r11
    rsi = v6883;

    // 0x180e000ae: xor rsi, rdx
    rsi = t452;

    // 0x180e000b1: imul rsi, rdx
    rsi = t453;

    // 0x180e000b5: mov rcx, rsi
    rcx = v8315;

    // 0x180e000b8: shr rcx, 0x3c
    rcx = t454;

    // 0x180e000bc: mov r12, rsi
    r12 = v8315;

    // 0x180e000bf: shr r12, 0x20
    r12 = t455;

    // 0x180e000c3: shr r12, cl
    r12 = t456;

    // 0x180e000c6: movzx ecx, bl
    rcx = t457;

    // 0x180e000c9: and edi, ecx
    rdi = t458;

    // 0x180e000cf: xor r12, rsi
    r12 = t459;

    // 0x180e000d2: imul r12, rdx
    r12 = t460;

    // 0x180e000d6: xor r12, rax
    r12 = t461;

    // 0x180e000d9: mov rax, r12
    rax = v8378;

    // 0x180e000e0: sub rax, r13
    rax = t462;

    // 0x180e000e3: sub rax, r14
    rax = t463;

    // 0x180e000f0: add r14, rax
    r14 = t464;

    // 0x180e000f3: imul r14, rdi
    r14 = t465;

    // 0x180e00108: seta r11b
    r11 = t466;

    // 0x180e0010c: mov r10, qword ptr [r15 + 0xb8]
    r10 = v2054;

    // 0x180e0011d: mov r8, r10
    r8 = v8451;

    // 0x180e00120: xor r8, rsi
    r8 = t467;

    // 0x180e00123: imul r8, rsi
    r8 = t468;

    // 0x180e00127: mov rcx, r8
    rcx = v8464;

    // 0x180e0012a: shr rcx, 0x3c
    rcx = t469;

    // 0x180e0012e: mov rax, r8
    rax = v8464;

    // 0x180e00131: shr rax, 0x20
    rax = t470;

    // 0x180e00135: shr rax, cl
    rax = t471;

    // 0x180e0013c: mov rcx, qword ptr [r15]
    rcx = v6598;

    // 0x180e00143: mov rcx, qword ptr [r15 + 0x38]
    rcx = v5290;

    // 0x180e00153: mov rcx, qword ptr [r15 + 0x80]
    rcx = v5417;

    // 0x180e00168: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6758;

    // 0x180e0016c: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6788;

    // 0x180e00177: xor rax, r8
    rax = t472;

    // 0x180e0017a: imul rax, rsi
    rax = t473;

    // 0x180e00188: mov r8, r10
    r8 = v8451;

    // 0x180e0018b: xor r8, rsi
    r8 = t474;

    // 0x180e0018e: imul r8, rsi
    r8 = t475;

    // 0x180e00192: mov rcx, r8
    rcx = v8595;

    // 0x180e00195: shr rcx, 0x3c
    rcx = t476;

    // 0x180e00199: mov rbx, r8
    rbx = v8595;

    // 0x180e0019c: shr rbx, 0x20
    rbx = t477;

    // 0x180e001a0: shr rbx, cl
    rbx = t478;

    // 0x180e001a3: xor rbx, r8
    rbx = t479;

    // 0x180e001a6: imul rbx, rsi
    rbx = t480;

    // 0x180e001aa: xor rbx, rax
    rbx = t481;

    // 0x180e001b7: xor rdi, rbx
    rdi = t482;

    // 0x180e001c4: mov r8, r10
    r8 = v8451;

    // 0x180e001c7: xor r8, rsi
    r8 = t483;

    // 0x180e001ca: imul r8, rsi
    r8 = t484;

    // 0x180e001ce: mov rcx, r8
    rcx = v8662;

    // 0x180e001d1: shr rcx, 0x3c
    rcx = t485;

    // 0x180e001d5: mov rbx, r8
    rbx = v8662;

    // 0x180e001d8: shr rbx, 0x20
    rbx = t486;

    // 0x180e001dc: shr rbx, cl
    rbx = t487;

    // 0x180e001df: xor rbx, r8
    rbx = t488;

    // 0x180e001e2: imul rbx, rsi
    rbx = t489;

    // 0x180e001e6: xor rbx, rax
    rbx = t490;

    // 0x180e001f3: xor rcx, rbx
    rcx = t491;

    // 0x180e001f6: mov ebx, r9d
    rbx = t492;

    // 0x180e001f9: and bl, r11b
    rbx = t493;

    // 0x180e001fc: mov rdx, qword ptr [rbp - 8]
    rdx = v8181;

    // 0x180e00200: lea rsi, [rdx + r14]
    rsi = t494;

    // 0x180e00204: add rsi, r13
    rsi = t495;

    // 0x180e00211: sub r8, rsi
    r8 = t496;

    // 0x180e00214: movzx edx, bl
    rdx = t497;

    // 0x180e0021b: imul r8, rdx
    r8 = t498;

    // 0x180e0021f: or rcx, rdi
    rcx = t499;

    // 0x180e00222: sete bl
    rbx = t500;

    // 0x180e0022f: mov r9, r10
    r9 = v8451;

    // 0x180e00232: xor r9, rdx
    r9 = t501;

    // 0x180e00235: imul r9, rdx
    r9 = t502;

    // 0x180e00239: mov rcx, r9
    rcx = v8789;

    // 0x180e0023c: shr rcx, 0x3c
    rcx = t503;

    // 0x180e00240: mov rdi, r9
    rdi = v8789;

    // 0x180e00243: shr rdi, 0x20
    rdi = t504;

    // 0x180e00247: shr rdi, cl
    rdi = t505;

    // 0x180e00254: mov r13, qword ptr [rbp - 0x98]
    r13 = v6846;

    // 0x180e0025b: mov r15, qword ptr [rbp - 0x80]
    r15 = v7106;

    // 0x180e00263: xor rdi, r9
    rdi = t506;

    // 0x180e00266: imul rdi, rdx
    rdi = t507;

    // 0x180e0026a: and bl, r11b
    rbx = t508;

    // 0x180e0026d: xor rdi, rax
    rdi = t509;

    // 0x180e00280: sete r9b
    r9 = t510;

    // 0x180e0028e: xor r10, rdi
    r10 = t511;

    // 0x180e00291: imul r10, rdi
    r10 = t512;

    // 0x180e00295: mov rcx, r10
    rcx = v8888;

    // 0x180e00298: shr rcx, 0x3c
    rcx = t513;

    // 0x180e0029c: mov rdx, r10
    rdx = v8888;

    // 0x180e0029f: shr rdx, 0x20
    rdx = t514;

    // 0x180e002a3: shr rdx, cl
    rdx = t515;

    // 0x180e002a6: movzx ecx, bl
    rcx = t516;

    // 0x180e002a9: and r9d, ecx
    r9 = t517;

    // 0x180e002ac: xor rdx, r10
    rdx = t518;

    // 0x180e002af: imul rdx, rdi
    rdx = t519;

    // 0x180e002b3: xor rdx, rax
    rdx = t520;

    // 0x180e002b6: mov rax, rdx
    rax = v8940;

    // 0x180e002b9: sub rax, qword ptr [rbp - 0x38]
    rax = t521;

    // 0x180e002bd: sub rax, qword ptr [rbp - 8]
    rax = t522;

    // 0x180e002c1: sub rax, r14
    rax = t523;

    // 0x180e002c4: sub rax, r8
    rax = t524;

    // 0x180e002d1: add rcx, rax
    rcx = t525;

    // 0x180e002d4: add rsi, qword ptr [rbp - 0x20]
    rsi = t526;

    // 0x180e002d8: add rsi, r8
    rsi = t527;

    // 0x180e002e5: add rax, rsi
    rax = t528;

    // 0x180e002e8: imul rcx, r9
    rcx = t529;

    // 0x180e002ec: add rax, rcx
    rax = t530;

    // 0x180e002fd: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8144;

    // 0x180e00301: xor rdi, rcx
    rdi = t531;

    // 0x180e0030e: xor rsi, rcx
    rsi = t532;

    // 0x180e0031b: xor r8, rcx
    r8 = t533;

    // 0x180e0031e: xor cl, 0x21
    rcx = t534;

    // 0x180e00321: add cl, 0x5e
    rcx = t535;

    // 0x180e00324: mov r15, qword ptr [rbp - 0x68]
    r15 = v6883;

    // 0x180e00328: mov r10, r15
    r10 = v9084;

    // 0x180e0032b: shr r10, cl
    r10 = t536;

    // 0x180e0032e: mov rax, qword ptr [rbp - 0x18]
    rax = v8168;

    // 0x180e00332: mov r11, qword ptr [rbp - 0x60]
    r11 = v8349;

    // 0x180e00336: or rax, r11
    rax = t537;

    // 0x180e0033d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7688;

    // 0x180e00341: mov r13, qword ptr [rbp - 0x10]
    r13 = v8752;

    // 0x180e00345: or rcx, r13
    rcx = t538;

    // 0x180e00348: or rcx, r9
    rcx = t539;

    // 0x180e0034b: or rcx, rax
    rcx = t540;

    // 0x180e0034e: or rcx, qword ptr [rbp - 0x28]
    rcx = t541;

    // 0x180e00352: mov rbx, qword ptr [rbp - 0x90]
    rbx = v7168;

    // 0x180e00359: mov rax, qword ptr [rbp - 0x48]
    rax = v8517;

    // 0x180e0035d: sub rbx, rax
    rbx = t542;

    // 0x180e00360: imul rbx, rcx
    rbx = t543;

    // 0x180e00364: add rbx, rax
    rbx = t544;

    // 0x180e00367: mov r14, rbx
    r14 = v9165;

    // 0x180e0036a: mov rbx, rax
    rbx = v9151;

    // 0x180e0036d: sub rbx, r10
    rbx = t545;

    // 0x180e00370: imul rbx, rcx
    rbx = t546;

    // 0x180e00374: add rbx, r10
    rbx = t547;

    // 0x180e00377: mov rax, qword ptr [rbp - 0x50]
    rax = v6680;

    // 0x180e0037b: mov r10, qword ptr [rbp - 8]
    r10 = v9021;

    // 0x180e00386: mov r10, r15
    r10 = v9084;

    // 0x180e00389: mov rbx, qword ptr [rbp - 0x58]
    rbx = v8543;

    // 0x180e0038d: sub r10, rbx
    r10 = t548;

    // 0x180e00390: imul r10, rcx
    r10 = t549;

    // 0x180e00394: add r10, rbx
    r10 = t550;

    // 0x180e0039b: mov r10, qword ptr [rbp - 0x78]
    r10 = v7617;

    // 0x180e0039f: sub r10, rbx
    r10 = t551;

    // 0x180e003a2: imul r10, rcx
    r10 = t552;

    // 0x180e003a6: add r10, rbx
    r10 = t553;

    // 0x180e003a9: mov r15, r10
    r15 = v9272;

    // 0x180e003ac: mov r10, rbx
    r10 = v9225;

    // 0x180e003af: sub r10, rdi
    r10 = t554;

    // 0x180e003bc: add rbx, r10
    rbx = t555;

    // 0x180e003bf: imul rbx, rcx
    rbx = t556;

    // 0x180e003cd: add rcx, rdi
    rcx = t557;

    // 0x180e003d0: add rcx, rbx
    rcx = t558;

    // 0x180e003e8: sub r8, rsi
    r8 = t559;

    // 0x180e003f5: add rcx, r8
    rcx = t560;

    // 0x180e00402: add rdi, r12
    rdi = t561;

    // 0x180e00405: imul rdi, r11
    rdi = t562;

    // 0x180e00410: sub r8, rdi
    r8 = t563;

    // 0x180e00413: imul r8, r13
    r8 = t564;

    // 0x180e00417: sub rdx, rdi
    rdx = t565;

    // 0x180e0041a: sub rdx, r8
    rdx = t566;

    // 0x180e00427: add r10, rdx
    r10 = t567;

    // 0x180e0042a: imul r10, r9
    r10 = t568;

    // 0x180e0042e: or r9, r13
    r9 = t569;

    // 0x180e0043b: add rdx, rsi
    rdx = t570;

    // 0x180e0043e: imul rcx, r9
    rcx = t571;

    // 0x180e00442: add rdx, rcx
    rdx = t572;

    // 0x180e0044c: mov r11, qword ptr [rbp - 0x70]
    r11 = v8530;

    // 0x180e00450: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8504;

    // 0x180e00454: add rcx, r11
    rcx = t573;

    // 0x180e00457: add rcx, rdi
    rcx = t574;

    // 0x180e0045a: add rcx, r8
    rcx = t575;

    // 0x180e0045d: mov rdx, rcx
    rdx = v9493;

    // 0x180e0046a: add rcx, rdx
    rcx = t576;

    // 0x180e0046d: add rcx, r10
    rcx = t577;

    // 0x180e00477: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7873;

    // 0x180e0047b: or rdx, qword ptr [rbp - 0x30]
    rdx = t578;

    // 0x180e00489: imul rcx, rdx
    rcx = t579;

    // 0x180e0049e: imul rsi, rdx
    rsi = t580;

    // 0x180e004ac: add rdx, rsi
    rdx = t581;

    // 0x180e004af: imul rdx, qword ptr [rbp - 0x18]
    rdx = t582;

    // 0x180e004b4: sub rsi, rdx
    rsi = t583;

    // 0x180e004b7: mov rdi, rsi
    rdi = v9575;

    // 0x180e004c4: add rsi, rdi
    rsi = t584;

    // 0x180e004c7: imul rsi, r9
    rsi = t585;

    // 0x180e004cb: add rcx, r11
    rcx = t586;

    // 0x180e004ce: add rcx, rdx
    rcx = t587;

    // 0x180e004d1: add rcx, rsi
    rcx = t588;

    // 0x180e004de: add rdx, rcx
    rdx = t589;

    // 0x180e004e1: add rdx, qword ptr [rbp - 8]
    rdx = t590;

    // 0x180e004e5: mov r12, rax
    r12 = v9197;

    // 0x180e004e8: add rsp, 0xa0
    rsp = t591;

    // 0x180e004ef: pop rbp
    rbp = v5752;
    rsp = t592;

    // 0x1803b8bb3: mov rsp, r12
    rsp = v9641;

    // 0x1803b8bb6: call 0x180390039
    rsp = t593;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9189;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9239;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9316;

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
    r9 = v9173;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v9280;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180390124: ret
    rsp = t594;

    // 0x1803b8bbb: lea rsp, [rsp + 0x1c0]
    rsp = t595;

    // 0x1803b8bc3: ret
    rsp = t596;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t597;
    *(uint8_t*)0x7fff001fee4e = t598;
    *(uint8_t*)0x7fff001fee4d = t599;
    *(uint8_t*)0x7fff001fee4c = t600;
    *(uint8_t*)0x7fff001fee4b = t601;
    *(uint8_t*)0x7fff001fee4a = t602;
    *(uint8_t*)0x7fff001fee49 = t603;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t604;
    *(uint8_t*)0x7fff001fee7e = t605;
    *(uint8_t*)0x7fff001fee7d = t606;
    *(uint8_t*)0x7fff001fee7c = t607;
    *(uint8_t*)0x7fff001fee7b = t608;
    *(uint8_t*)0x7fff001fee7a = t609;
    *(uint8_t*)0x7fff001fee79 = t610;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t611;
    *(uint8_t*)0x7fff001fee26 = t612;
    *(uint8_t*)0x7fff001fee25 = t613;
    *(uint8_t*)0x7fff001fee24 = t614;
    *(uint8_t*)0x7fff001fee23 = t615;
    *(uint8_t*)0x7fff001fee22 = t616;
    *(uint8_t*)0x7fff001fee21 = t617;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t618;
    *(uint8_t*)0x7fff001feebe = t619;
    *(uint8_t*)0x7fff001feebd = t620;
    *(uint8_t*)0x7fff001feebc = t621;
    *(uint8_t*)0x7fff001feebb = t622;
    *(uint8_t*)0x7fff001feeba = t623;
    *(uint8_t*)0x7fff001feeb9 = t624;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t625;
    *(uint8_t*)0x7fff001feec6 = t626;
    *(uint8_t*)0x7fff001feec5 = t627;
    *(uint8_t*)0x7fff001feec4 = t628;
    *(uint8_t*)0x7fff001feec3 = t629;
    *(uint8_t*)0x7fff001feec2 = t630;
    *(uint8_t*)0x7fff001feec1 = t631;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t632;
    *(uint8_t*)0x7fff001feee6 = t633;
    *(uint8_t*)0x7fff001feee5 = t634;
    *(uint8_t*)0x7fff001feee4 = t635;
    *(uint8_t*)0x7fff001feee3 = t636;
    *(uint8_t*)0x7fff001feee2 = t637;
    *(uint8_t*)0x7fff001feee1 = t638;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t639;
    *(uint8_t*)0x7fff001feefe = t640;
    *(uint8_t*)0x7fff001feefd = t641;
    *(uint8_t*)0x7fff001feefc = t642;
    *(uint8_t*)0x7fff001feefb = t643;
    *(uint8_t*)0x7fff001feefa = t644;
    *(uint8_t*)0x7fff001feef9 = t645;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t646;
    *(uint8_t*)0x7fff001fef0e = t647;
    *(uint8_t*)0x7fff001fef0d = t648;
    *(uint8_t*)0x7fff001fef0c = t649;
    *(uint8_t*)0x7fff001fef0b = t650;
    *(uint8_t*)0x7fff001fef0a = t651;
    *(uint8_t*)0x7fff001fef09 = t652;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t653;
    *(uint8_t*)0x7fff001fef36 = t654;
    *(uint8_t*)0x7fff001fef35 = t655;
    *(uint8_t*)0x7fff001fef34 = t656;
    *(uint8_t*)0x7fff001fef33 = t657;
    *(uint8_t*)0x7fff001fef32 = t658;
    *(uint8_t*)0x7fff001fef31 = t659;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t660;
    *(uint8_t*)0x7fff001fef66 = t661;
    *(uint8_t*)0x7fff001fef65 = t662;
    *(uint8_t*)0x7fff001fef64 = t663;
    *(uint8_t*)0x7fff001fef63 = t664;
    *(uint8_t*)0x7fff001fef62 = t665;
    *(uint8_t*)0x7fff001fef61 = t666;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t667;
    *(uint8_t*)0x7fff001fef7e = t668;
    *(uint8_t*)0x7fff001fef7d = t669;
    *(uint8_t*)0x7fff001fef7c = t670;
    *(uint8_t*)0x7fff001fef7b = t671;
    *(uint8_t*)0x7fff001fef7a = t672;
    *(uint8_t*)0x7fff001fef79 = t673;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t674;
    *(uint8_t*)0x7fff001fefbe = t675;
    *(uint8_t*)0x7fff001fefbd = t676;
    *(uint8_t*)0x7fff001fefbc = t677;
    *(uint8_t*)0x7fff001fefbb = t678;
    *(uint8_t*)0x7fff001fefba = t679;
    *(uint8_t*)0x7fff001fefb9 = t680;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803d9724: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d47943: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d47954: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180dffb7f: push rbp
    *(uint8_t*)0x7fff001fee37 = t674;
    *(uint8_t*)0x7fff001fee36 = t675;
    *(uint8_t*)0x7fff001fee35 = t676;
    *(uint8_t*)0x7fff001fee34 = t677;
    *(uint8_t*)0x7fff001fee33 = t678;
    *(uint8_t*)0x7fff001fee32 = t679;
    *(uint8_t*)0x7fff001fee31 = t680;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180dffbbc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x96b1b259f6451c92;

    // 0x180dffbea: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2870;

    // 0x180dffc08: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0xd0;
    *(uint8_t*)0x7fff001fedae = 0xeb;
    *(uint8_t*)0x7fff001fedad = 0xb4;
    *(uint8_t*)0x7fff001fedac = 0x4e;
    *(uint8_t*)0x7fff001fedab = 0xb5;
    *(uint8_t*)0x7fff001fedaa = 0x27;
    *(uint8_t*)0x7fff001feda9 = 0x16;
    *(uint64_t*)0x7fff001feda8 = v2900;

    // 0x180dffc36: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x84;
    *(uint8_t*)0x7fff001fed9e = 0x5;
    *(uint8_t*)0x7fff001fed9d = 0x41;
    *(uint8_t*)0x7fff001fed9c = 0x8d;
    *(uint8_t*)0x7fff001fed9b = 0x53;
    *(uint8_t*)0x7fff001fed9a = 0x2f;
    *(uint8_t*)0x7fff001fed99 = 0x5d;
    *(uint64_t*)0x7fff001fed98 = v2958;

    // 0x180dffc45: mov eax, ecx
    *(bytes<0>*)<sym> = t681;

    // 0x180dffc47: or eax, edx
    *(bytes<0>*)<sym> = t682;

    // 0x180dffc49: lea esi, [rdi + rdx]
    *(bytes<0>*)<sym> = t683;

    // 0x180dffc54: and esi, ecx
    *(bytes<0>*)<sym> = t684;

    // 0x180dffc56: neg eax
    *(bytes<0>*)<sym> = t685;

    // 0x180dffc58: add eax, edi
    *(bytes<0>*)<sym> = t686;

    // 0x180dffc5a: add eax, 0x3fff
    *(bytes<0>*)<sym> = t687;

    // 0x180dffc5f: and eax, ecx
    *(bytes<0>*)<sym> = t688;

    // 0x180dffc63: cmp esi, edx
    *(bytes<0>*)<sym> = t689;

    // 0x180dffc6a: cmp eax, esi
    *(bytes<0>*)<sym> = t690;

    // 0x180dffc6f: mov esi, ecx
    *(bytes<0>*)<sym> = t691;

    // 0x180dffc71: sub esi, edx
    *(bytes<0>*)<sym> = t692;

    // 0x180dffc7d: mov edi, r11d
    *(bytes<0>*)<sym> = t693;

    // 0x180dffc80: shr edi, 0x19
    *(bytes<0>*)<sym> = t694;

    // 0x180dffc83: mov ebx, ecx
    *(bytes<0>*)<sym> = t691;

    // 0x180dffc85: add ebx, edi
    *(bytes<0>*)<sym> = t695;

    // 0x180dffc91: cmp esi, ebx
    *(bytes<0>*)<sym> = t696;

    // 0x180dffc99: add edi, edx
    *(bytes<0>*)<sym> = t697;

    // 0x180dffca3: movzx ecx, cl
    *(bytes<0>*)<sym> = t698;
    *(bytes<0>*)<sym> = t699;

    // 0x180dffcaa: and esi, edx
    *(bytes<0>*)<sym> = t700;

    // 0x180dffcac: or esi, r8d
    *(bytes<0>*)<sym> = t701;

    // 0x180dffcaf: sub ecx, esi
    *(bytes<0>*)<sym> = t702;

    // 0x180dffcc5: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t703;
    *(uint8_t*)0x7fff001fedb6 = t704;
    *(uint8_t*)0x7fff001fedb5 = t705;
    *(uint8_t*)0x7fff001fedb4 = t706;
    *(uint8_t*)0x7fff001fedb3 = t707;
    *(uint8_t*)0x7fff001fedb2 = t708;
    *(uint8_t*)0x7fff001fedb1 = t709;
    *(uint64_t*)0x7fff001fedb0 = v3218;

    // 0x180dffd7d: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t710;
    *(uint8_t*)0x7fff001feda6 = t711;
    *(uint8_t*)0x7fff001feda5 = t712;
    *(uint8_t*)0x7fff001feda4 = t713;
    *(uint8_t*)0x7fff001feda3 = t714;
    *(uint8_t*)0x7fff001feda2 = t715;
    *(uint8_t*)0x7fff001feda1 = t716;
    *(uint64_t*)0x7fff001feda0 = v3280;

    // 0x180dffdf7: cmp r9, rcx
    *(bytes<0>*)<sym> = t717;

    // 0x180dffe05: and eax, esi
    *(bytes<0>*)<sym> = t718;

    // 0x180dffeb8: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3798;

    // 0x180dffee3: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3729;

    // 0x180dfff18: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa5d7fbcdd24b904c;

    // 0x180dfff4e: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3980;

    // 0x180dfff7d: cmp r14, rax
    *(bytes<0>*)<sym> = 0x61b589529ed22e0c;

    // 0x180e00042: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4272;

    // 0x180e0004d: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t719;
    *(uint8_t*)0x7fff001fee2e = t720;
    *(uint8_t*)0x7fff001fee2d = t721;
    *(uint8_t*)0x7fff001fee2c = t722;
    *(uint8_t*)0x7fff001fee2b = t723;
    *(uint8_t*)0x7fff001fee2a = t724;
    *(uint8_t*)0x7fff001fee29 = t725;
    *(uint64_t*)0x7fff001fee28 = v4285;

    // 0x180e00061: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t726;
    *(uint8_t*)0x7fff001fedce = t727;
    *(uint8_t*)0x7fff001fedcd = t728;
    *(uint8_t*)0x7fff001fedcc = t729;
    *(uint8_t*)0x7fff001fedcb = t730;
    *(uint8_t*)0x7fff001fedca = t731;
    *(uint8_t*)0x7fff001fedc9 = t732;
    *(uint64_t*)0x7fff001fedc8 = v2995;

    // 0x180e00098: cmp r8, rcx
    *(bytes<0>*)<sym> = t733;

    // 0x180e000c6: movzx ecx, bl
    *(bytes<0>*)<sym> = t734;
    *(bytes<0>*)<sym> = t735;

    // 0x180e000c9: and edi, ecx
    *(bytes<0>*)<sym> = t736;

    // 0x180e000cb: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t737;
    *(uint8_t*)0x7fff001fedd6 = t738;
    *(uint8_t*)0x7fff001fedd5 = t739;
    *(uint8_t*)0x7fff001fedd4 = t740;
    *(uint8_t*)0x7fff001fedd3 = t741;
    *(uint8_t*)0x7fff001fedd2 = t742;
    *(uint8_t*)0x7fff001fedd1 = t743;
    *(uint64_t*)0x7fff001fedd0 = v4453;

    // 0x180e000dc: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t744;
    *(uint8_t*)0x7fff001fedfe = t745;
    *(uint8_t*)0x7fff001fedfd = t746;
    *(uint8_t*)0x7fff001fedfc = t747;
    *(uint8_t*)0x7fff001fedfb = t748;
    *(uint8_t*)0x7fff001fedfa = t749;
    *(uint8_t*)0x7fff001fedf9 = t750;
    *(uint64_t*)0x7fff001fedf8 = v4058;

    // 0x180e00101: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1488389e4f623ba;

    // 0x180e00104: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4251;

    // 0x180e00138: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x180e0013f: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4608;

    // 0x180e00147: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t751;
    *(uint8_t*)0x7fff001fedee = t752;
    *(uint8_t*)0x7fff001feded = t753;
    *(uint8_t*)0x7fff001fedec = t754;
    *(uint8_t*)0x7fff001fedeb = t755;
    *(uint8_t*)0x7fff001fedea = t756;
    *(uint8_t*)0x7fff001fede9 = t757;
    *(uint64_t*)0x7fff001fede8 = v4621;

    // 0x180e0014f: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4634;

    // 0x180e0015a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t758;
    *(uint8_t*)0x7fff001fedde = t759;
    *(uint8_t*)0x7fff001feddd = t760;
    *(uint8_t*)0x7fff001feddc = t761;
    *(uint8_t*)0x7fff001feddb = t762;
    *(uint8_t*)0x7fff001fedda = t763;
    *(uint8_t*)0x7fff001fedd9 = t764;
    *(uint64_t*)0x7fff001fedd8 = v4647;

    // 0x180e00173: mov qword ptr [rcx + rdx], rdi
    *(uint64_t*)0x7fff001fed90 = v4664;

    // 0x180e00217: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4853;

    // 0x180e0025f: mov qword ptr [rcx + r13], r15
    *(uint8_t*)0x7fff001fed97 = t765;
    *(uint8_t*)0x7fff001fed96 = t766;
    *(uint8_t*)0x7fff001fed95 = t767;
    *(uint8_t*)0x7fff001fed94 = t768;
    *(uint8_t*)0x7fff001fed93 = t769;
    *(uint8_t*)0x7fff001fed92 = t770;
    *(uint8_t*)0x7fff001fed91 = t771;
    *(uint64_t*)0x7fff001fed90 = v4923;

    // 0x180e0027d: cmp rdi, rcx
    *(bytes<0>*)<sym> = t772;

    // 0x180e002a6: movzx ecx, bl
    *(bytes<0>*)<sym> = t773;
    *(bytes<0>*)<sym> = t774;

    // 0x180e002a9: and r9d, ecx
    *(bytes<0>*)<sym> = t775;

    // 0x180e002ef: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t776;
    *(uint8_t*)0x7fff001fee2e = t777;
    *(uint8_t*)0x7fff001fee2d = t778;
    *(uint8_t*)0x7fff001fee2c = t779;
    *(uint8_t*)0x7fff001fee2b = t780;
    *(uint8_t*)0x7fff001fee2a = t781;
    *(uint8_t*)0x7fff001fee29 = t782;
    *(uint64_t*)0x7fff001fee28 = v5122;

    // 0x180e00339: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t783;
    *(uint8_t*)0x7fff001fee1e = t784;
    *(uint8_t*)0x7fff001fee1d = t785;
    *(uint8_t*)0x7fff001fee1c = t786;
    *(uint8_t*)0x7fff001fee1b = t787;
    *(uint8_t*)0x7fff001fee1a = t788;
    *(uint8_t*)0x7fff001fee19 = t789;
    *(uint64_t*)0x7fff001fee18 = v5200;

    // 0x180e0037f: mov qword ptr [rax], r10
    *(uint8_t*)0x7fff001fee47 = t790;
    *(uint8_t*)0x7fff001fee46 = t791;
    *(uint8_t*)0x7fff001fee45 = t792;
    *(uint8_t*)0x7fff001fee44 = t793;
    *(uint8_t*)0x7fff001fee43 = t794;
    *(uint8_t*)0x7fff001fee42 = t795;
    *(uint8_t*)0x7fff001fee41 = t796;
    *(uint64_t*)0x7fff001fee40 = v5300;

    // 0x180e00382: mov qword ptr [rax + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t797;
    *(uint8_t*)0x7fff001fee7e = t798;
    *(uint8_t*)0x7fff001fee7d = t799;
    *(uint8_t*)0x7fff001fee7c = t800;
    *(uint8_t*)0x7fff001fee7b = t801;
    *(uint8_t*)0x7fff001fee7a = t802;
    *(uint8_t*)0x7fff001fee79 = t803;
    *(uint64_t*)0x7fff001fee78 = v5290;

    // 0x180e00397: mov qword ptr [rax + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t804;
    *(uint8_t*)0x7fff001feebe = t805;
    *(uint8_t*)0x7fff001feebd = t806;
    *(uint8_t*)0x7fff001feebc = t807;
    *(uint8_t*)0x7fff001feebb = t808;
    *(uint8_t*)0x7fff001feeba = t809;
    *(uint8_t*)0x7fff001feeb9 = t810;
    *(uint64_t*)0x7fff001feeb8 = v5340;

    // 0x180e003d3: mov qword ptr [rax + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t811;
    *(uint8_t*)0x7fff001feec6 = t812;
    *(uint8_t*)0x7fff001feec5 = t813;
    *(uint8_t*)0x7fff001feec4 = t814;
    *(uint8_t*)0x7fff001feec3 = t815;
    *(uint8_t*)0x7fff001feec2 = t816;
    *(uint8_t*)0x7fff001feec1 = t817;
    *(uint64_t*)0x7fff001feec0 = v5417;

    // 0x180e003da: mov qword ptr [rax + 0xc8], r14
    *(uint8_t*)0x7fff001fef0f = t818;
    *(uint8_t*)0x7fff001fef0e = t819;
    *(uint8_t*)0x7fff001fef0d = t820;
    *(uint8_t*)0x7fff001fef0c = t821;
    *(uint8_t*)0x7fff001fef0b = t822;
    *(uint8_t*)0x7fff001fef0a = t823;
    *(uint8_t*)0x7fff001fef09 = t824;
    *(uint64_t*)0x7fff001fef08 = v5274;

    // 0x180e003e1: mov qword ptr [rax + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t825;
    *(uint8_t*)0x7fff001fefb6 = t826;
    *(uint8_t*)0x7fff001fefb5 = t827;
    *(uint8_t*)0x7fff001fefb4 = t828;
    *(uint8_t*)0x7fff001fefb3 = t829;
    *(uint8_t*)0x7fff001fefb2 = t830;
    *(uint8_t*)0x7fff001fefb1 = t831;
    *(uint64_t*)0x7fff001fefb0 = v5381;

    // 0x180e00445: mov qword ptr [rax + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t832;
    *(uint8_t*)0x7fff001fefde = t833;
    *(uint8_t*)0x7fff001fefdd = t834;
    *(uint8_t*)0x7fff001fefdc = t835;
    *(uint8_t*)0x7fff001fefdb = t836;
    *(uint8_t*)0x7fff001fefda = t837;
    *(uint8_t*)0x7fff001fefd9 = t838;
    *(uint64_t*)0x7fff001fefd8 = v5555;

    // 0x180e00470: mov qword ptr [rax + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t839;
    *(uint8_t*)0x7fff001fefe6 = t840;
    *(uint8_t*)0x7fff001fefe5 = t841;
    *(uint8_t*)0x7fff001fefe4 = t842;
    *(uint8_t*)0x7fff001fefe3 = t843;
    *(uint8_t*)0x7fff001fefe2 = t844;
    *(uint8_t*)0x7fff001fefe1 = t845;
    *(uint64_t*)0x7fff001fefe0 = v5614;

    // 0x1803905a6: test rax, rax
    *(bytes<0>*)<sym> = v5756;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t846;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v5564;
    *(uint8_t*)0x7fff001ff016 = v5565;
    *(uint8_t*)0x7fff001ff015 = v5566;
    *(uint8_t*)0x7fff001ff014 = v5567;
    *(uint8_t*)0x7fff001ff013 = v5568;
    *(uint8_t*)0x7fff001ff012 = v5569;
    *(uint8_t*)0x7fff001ff011 = v5570;
    *(uint8_t*)0x7fff001ff00f = v2663;
    *(uint8_t*)0x7fff001ff00e = v2664;
    *(uint8_t*)0x7fff001ff00d = v2665;
    *(uint8_t*)0x7fff001ff00c = v2666;
    *(uint8_t*)0x7fff001ff00b = v2667;
    *(uint8_t*)0x7fff001ff00a = v2668;
    *(uint8_t*)0x7fff001ff009 = v2669;
    *(uint128_t*)0x7fff001ff008 = v5782;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t847;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2633;
    *(uint8_t*)0x7fff001feff6 = v2634;
    *(uint8_t*)0x7fff001feff5 = v2635;
    *(uint8_t*)0x7fff001feff4 = v2636;
    *(uint8_t*)0x7fff001feff3 = v2637;
    *(uint8_t*)0x7fff001feff2 = v2638;
    *(uint8_t*)0x7fff001feff1 = v2639;
    *(uint8_t*)0x7fff001feff0 = v2640;
    *(uint8_t*)0x7fff001fefef = v5448;
    *(uint8_t*)0x7fff001fefee = v5449;
    *(uint8_t*)0x7fff001fefed = v5450;
    *(uint8_t*)0x7fff001fefec = v5451;
    *(uint8_t*)0x7fff001fefeb = v5452;
    *(uint8_t*)0x7fff001fefea = v5453;
    *(uint8_t*)0x7fff001fefe9 = v5454;
    *(uint128_t*)0x7fff001fefe8 = v5843;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t848;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2554;
    *(uint8_t*)0x7fff001fefb6 = v2555;
    *(uint8_t*)0x7fff001fefb5 = v2556;
    *(uint8_t*)0x7fff001fefb4 = v2557;
    *(uint8_t*)0x7fff001fefb3 = v2558;
    *(uint8_t*)0x7fff001fefb2 = v2559;
    *(uint8_t*)0x7fff001fefb1 = v2560;
    *(uint8_t*)0x7fff001fefaf = v2535;
    *(uint8_t*)0x7fff001fefae = v2536;
    *(uint8_t*)0x7fff001fefad = v2537;
    *(uint8_t*)0x7fff001fefac = v2538;
    *(uint8_t*)0x7fff001fefab = v2539;
    *(uint8_t*)0x7fff001fefaa = v2540;
    *(uint8_t*)0x7fff001fefa9 = v2541;
    *(uint128_t*)0x7fff001fefa8 = v5964;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t849;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2543;
    *(uint8_t*)0x7fff001fefa6 = v2544;
    *(uint8_t*)0x7fff001fefa5 = v2545;
    *(uint8_t*)0x7fff001fefa4 = v2546;
    *(uint8_t*)0x7fff001fefa3 = v2547;
    *(uint8_t*)0x7fff001fefa2 = v2548;
    *(uint8_t*)0x7fff001fefa1 = v2549;
    *(uint8_t*)0x7fff001fef9f = v2524;
    *(uint8_t*)0x7fff001fef9e = v2525;
    *(uint8_t*)0x7fff001fef9d = v2526;
    *(uint8_t*)0x7fff001fef9c = v2527;
    *(uint8_t*)0x7fff001fef9b = v2528;
    *(uint8_t*)0x7fff001fef9a = v2529;
    *(uint8_t*)0x7fff001fef99 = v2530;
    *(uint128_t*)0x7fff001fef98 = v5995;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t850;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2475;
    *(uint8_t*)0x7fff001fef76 = v2476;
    *(uint8_t*)0x7fff001fef75 = v2477;
    *(uint8_t*)0x7fff001fef74 = v2478;
    *(uint8_t*)0x7fff001fef73 = v2479;
    *(uint8_t*)0x7fff001fef72 = v2480;
    *(uint8_t*)0x7fff001fef71 = v2481;
    *(uint8_t*)0x7fff001fef70 = v2482;
    *(uint8_t*)0x7fff001fef6f = v2464;
    *(uint8_t*)0x7fff001fef6e = v2465;
    *(uint8_t*)0x7fff001fef6d = v2466;
    *(uint8_t*)0x7fff001fef6c = v2467;
    *(uint8_t*)0x7fff001fef6b = v2468;
    *(uint8_t*)0x7fff001fef6a = v2469;
    *(uint8_t*)0x7fff001fef69 = v2470;
    *(uint128_t*)0x7fff001fef68 = v6086;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t851;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v5437;
    *(uint8_t*)0x7fff001fef46 = v5438;
    *(uint8_t*)0x7fff001fef45 = v5439;
    *(uint8_t*)0x7fff001fef44 = v5440;
    *(uint8_t*)0x7fff001fef43 = v5441;
    *(uint8_t*)0x7fff001fef42 = v5442;
    *(uint8_t*)0x7fff001fef41 = v5443;
    *(uint8_t*)0x7fff001fef3f = v2401;
    *(uint8_t*)0x7fff001fef3e = v2402;
    *(uint8_t*)0x7fff001fef3d = v2403;
    *(uint8_t*)0x7fff001fef3c = v2404;
    *(uint8_t*)0x7fff001fef3b = v2405;
    *(uint8_t*)0x7fff001fef3a = v2406;
    *(uint8_t*)0x7fff001fef39 = v2407;
    *(uint128_t*)0x7fff001fef38 = v6177;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t852;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v2376;
    *(uint8_t*)0x7fff001fef36 = v2377;
    *(uint8_t*)0x7fff001fef35 = v2378;
    *(uint8_t*)0x7fff001fef34 = v2379;
    *(uint8_t*)0x7fff001fef33 = v2380;
    *(uint8_t*)0x7fff001fef32 = v2381;
    *(uint8_t*)0x7fff001fef31 = v2382;
    *(uint8_t*)0x7fff001fef2f = v2357;
    *(uint8_t*)0x7fff001fef2e = v2358;
    *(uint8_t*)0x7fff001fef2d = v2359;
    *(uint8_t*)0x7fff001fef2c = v2360;
    *(uint8_t*)0x7fff001fef2b = v2361;
    *(uint8_t*)0x7fff001fef2a = v2362;
    *(uint8_t*)0x7fff001fef29 = v2363;
    *(uint128_t*)0x7fff001fef28 = v6208;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t853;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v2365;
    *(uint8_t*)0x7fff001fef26 = v2366;
    *(uint8_t*)0x7fff001fef25 = v2367;
    *(uint8_t*)0x7fff001fef24 = v2368;
    *(uint8_t*)0x7fff001fef23 = v2369;
    *(uint8_t*)0x7fff001fef22 = v2370;
    *(uint8_t*)0x7fff001fef21 = v2371;
    *(uint8_t*)0x7fff001fef1f = v2346;
    *(uint8_t*)0x7fff001fef1e = v2347;
    *(uint8_t*)0x7fff001fef1d = v2348;
    *(uint8_t*)0x7fff001fef1c = v2349;
    *(uint8_t*)0x7fff001fef1b = v2350;
    *(uint8_t*)0x7fff001fef1a = v2351;
    *(uint8_t*)0x7fff001fef19 = v2352;
    *(uint128_t*)0x7fff001fef18 = v6239;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t854;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2316;
    *(uint8_t*)0x7fff001fef06 = v2317;
    *(uint8_t*)0x7fff001fef05 = v2318;
    *(uint8_t*)0x7fff001fef04 = v2319;
    *(uint8_t*)0x7fff001fef03 = v2320;
    *(uint8_t*)0x7fff001fef02 = v2321;
    *(uint8_t*)0x7fff001fef01 = v2322;
    *(uint8_t*)0x7fff001feeff = v5426;
    *(uint8_t*)0x7fff001feefe = v5427;
    *(uint8_t*)0x7fff001feefd = v5428;
    *(uint8_t*)0x7fff001feefc = v5429;
    *(uint8_t*)0x7fff001feefb = v5430;
    *(uint8_t*)0x7fff001feefa = v5431;
    *(uint8_t*)0x7fff001feef9 = v5432;
    *(uint128_t*)0x7fff001feef8 = v6300;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t855;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v5349;
    *(uint8_t*)0x7fff001feef6 = v5350;
    *(uint8_t*)0x7fff001feef5 = v5351;
    *(uint8_t*)0x7fff001feef4 = v5352;
    *(uint8_t*)0x7fff001feef3 = v5353;
    *(uint8_t*)0x7fff001feef2 = v5354;
    *(uint8_t*)0x7fff001feef1 = v5355;
    *(uint8_t*)0x7fff001feeef = v2275;
    *(uint8_t*)0x7fff001feeee = v2276;
    *(uint8_t*)0x7fff001feeed = v2277;
    *(uint8_t*)0x7fff001feeec = v2278;
    *(uint8_t*)0x7fff001feeeb = v2279;
    *(uint8_t*)0x7fff001feeea = v2280;
    *(uint8_t*)0x7fff001feee9 = v2281;
    *(uint128_t*)0x7fff001feee8 = v6331;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x7f;
    *(uint8_t*)0x7fff001feeca = 0xff;
    *(uint8_t*)0x7fff001feec9 = 0xb6;
    *(uint128_t*)0x7fff001feec8 = 0x17fffb669;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t856;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v5314;
    *(uint8_t*)0x7fff001feeb6 = v5315;
    *(uint8_t*)0x7fff001feeb5 = v5316;
    *(uint8_t*)0x7fff001feeb4 = v5317;
    *(uint8_t*)0x7fff001feeb3 = v5318;
    *(uint8_t*)0x7fff001feeb2 = v5319;
    *(uint8_t*)0x7fff001feeb1 = v5320;
    *(uint8_t*)0x7fff001feeaf = v2146;
    *(uint8_t*)0x7fff001feeae = v2147;
    *(uint8_t*)0x7fff001feead = v2148;
    *(uint8_t*)0x7fff001feeac = v2149;
    *(uint8_t*)0x7fff001feeab = v2150;
    *(uint8_t*)0x7fff001feeaa = v2151;
    *(uint8_t*)0x7fff001feea9 = v2152;
    *(uint128_t*)0x7fff001feea8 = v6452;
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
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x2;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t857;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v2075;
    *(uint8_t*)0x7fff001fee86 = v2076;
    *(uint8_t*)0x7fff001fee85 = v2077;
    *(uint8_t*)0x7fff001fee84 = v2078;
    *(uint8_t*)0x7fff001fee83 = v2079;
    *(uint8_t*)0x7fff001fee82 = v2080;
    *(uint8_t*)0x7fff001fee81 = v2081;
    *(uint8_t*)0x7fff001fee7f = v5303;
    *(uint8_t*)0x7fff001fee7e = v5304;
    *(uint8_t*)0x7fff001fee7d = v5305;
    *(uint8_t*)0x7fff001fee7c = v5306;
    *(uint8_t*)0x7fff001fee7b = v5307;
    *(uint8_t*)0x7fff001fee7a = v5308;
    *(uint8_t*)0x7fff001fee79 = v5309;
    *(uint128_t*)0x7fff001fee78 = v6543;

    // 0x1809cbaa4: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee7f = t858;
    *(uint8_t*)0x7fff001fee7e = t859;
    *(uint8_t*)0x7fff001fee7d = t860;
    *(uint8_t*)0x7fff001fee7c = t861;
    *(uint8_t*)0x7fff001fee7b = t862;
    *(uint8_t*)0x7fff001fee7a = t863;
    *(uint8_t*)0x7fff001fee79 = t864;
    *(uint64_t*)0x7fff001fee78 = v6598;

    // 0x1809cbab5: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff017 = t865;
    *(uint8_t*)0x7fff001ff016 = t866;
    *(uint8_t*)0x7fff001ff015 = t867;
    *(uint8_t*)0x7fff001ff014 = t868;
    *(uint8_t*)0x7fff001ff013 = t869;
    *(uint8_t*)0x7fff001ff012 = t870;
    *(uint8_t*)0x7fff001ff011 = t871;
    *(uint64_t*)0x7fff001ff010 = v6619;

    // 0x180dffb7f: push rbp
    *(uint8_t*)0x7fff001fee67 = t872;
    *(uint8_t*)0x7fff001fee66 = t873;
    *(uint8_t*)0x7fff001fee65 = t874;
    *(uint8_t*)0x7fff001fee64 = t875;
    *(uint8_t*)0x7fff001fee63 = t876;
    *(uint8_t*)0x7fff001fee62 = t877;
    *(uint8_t*)0x7fff001fee61 = t878;
    *(uint64_t*)0x7fff001fee60 = v5752;

    // 0x180dffbbc: cmp r14, rcx
    *(bytes<0>*)<sym> = t879;

    // 0x180dffbea: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee57 = t880;
    *(uint8_t*)0x7fff001fee56 = t881;
    *(uint8_t*)0x7fff001fee55 = t882;
    *(uint8_t*)0x7fff001fee54 = t883;
    *(uint8_t*)0x7fff001fee53 = t884;
    *(uint8_t*)0x7fff001fee52 = t885;
    *(uint8_t*)0x7fff001fee51 = t886;
    *(uint64_t*)0x7fff001fee50 = v6758;

    // 0x180dffc08: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001feddf = t887;
    *(uint8_t*)0x7fff001fedde = t888;
    *(uint8_t*)0x7fff001feddd = t889;
    *(uint8_t*)0x7fff001feddc = t890;
    *(uint8_t*)0x7fff001feddb = t891;
    *(uint8_t*)0x7fff001fedda = t892;
    *(uint8_t*)0x7fff001fedd9 = t893;
    *(uint64_t*)0x7fff001fedd8 = v6788;

    // 0x180dffc36: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fedcf = t894;
    *(uint8_t*)0x7fff001fedce = t895;
    *(uint8_t*)0x7fff001fedcd = t896;
    *(uint8_t*)0x7fff001fedcc = t897;
    *(uint8_t*)0x7fff001fedcb = t898;
    *(uint8_t*)0x7fff001fedca = t899;
    *(uint8_t*)0x7fff001fedc9 = t900;
    *(uint64_t*)0x7fff001fedc8 = v6846;

    // 0x180dffc45: mov eax, ecx
    *(bytes<0>*)<sym> = t901;

    // 0x180dffc47: or eax, edx
    *(bytes<0>*)<sym> = t902;

    // 0x180dffc49: lea esi, [rdi + rdx]
    *(bytes<0>*)<sym> = t903;

    // 0x180dffc54: and esi, ecx
    *(bytes<0>*)<sym> = t904;

    // 0x180dffc56: neg eax
    *(bytes<0>*)<sym> = t905;

    // 0x180dffc58: add eax, edi
    *(bytes<0>*)<sym> = t906;

    // 0x180dffc5a: add eax, 0x3fff
    *(bytes<0>*)<sym> = t907;

    // 0x180dffc5f: and eax, ecx
    *(bytes<0>*)<sym> = t908;

    // 0x180dffc63: cmp esi, edx
    *(bytes<0>*)<sym> = t909;

    // 0x180dffc6a: cmp eax, esi
    *(bytes<0>*)<sym> = t910;

    // 0x180dffc6f: mov esi, ecx
    *(bytes<0>*)<sym> = t911;

    // 0x180dffc71: sub esi, edx
    *(bytes<0>*)<sym> = t912;

    // 0x180dffc7d: mov edi, r11d
    *(bytes<0>*)<sym> = t913;

    // 0x180dffc80: shr edi, 0x19
    *(bytes<0>*)<sym> = t914;

    // 0x180dffc83: mov ebx, ecx
    *(bytes<0>*)<sym> = t911;

    // 0x180dffc85: add ebx, edi
    *(bytes<0>*)<sym> = t915;

    // 0x180dffc91: cmp esi, ebx
    *(bytes<0>*)<sym> = t916;

    // 0x180dffc99: add edi, edx
    *(bytes<0>*)<sym> = t917;

    // 0x180dffca3: movzx ecx, cl
    *(bytes<0>*)<sym> = t918;
    *(bytes<0>*)<sym> = t919;

    // 0x180dffcaa: and esi, edx
    *(bytes<0>*)<sym> = t920;

    // 0x180dffcac: or esi, r8d
    *(bytes<0>*)<sym> = t921;

    // 0x180dffcaf: sub ecx, esi
    *(bytes<0>*)<sym> = t922;

    // 0x180dffcc5: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fede7 = t923;
    *(uint8_t*)0x7fff001fede6 = t924;
    *(uint8_t*)0x7fff001fede5 = t925;
    *(uint8_t*)0x7fff001fede4 = t926;
    *(uint8_t*)0x7fff001fede3 = t927;
    *(uint8_t*)0x7fff001fede2 = t928;
    *(uint8_t*)0x7fff001fede1 = t929;
    *(uint64_t*)0x7fff001fede0 = v7106;

    // 0x180dffd7d: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001fedd7 = t930;
    *(uint8_t*)0x7fff001fedd6 = t931;
    *(uint8_t*)0x7fff001fedd5 = t932;
    *(uint8_t*)0x7fff001fedd4 = t933;
    *(uint8_t*)0x7fff001fedd3 = t934;
    *(uint8_t*)0x7fff001fedd2 = t935;
    *(uint8_t*)0x7fff001fedd1 = t936;
    *(uint64_t*)0x7fff001fedd0 = v7168;

    // 0x180dffdf7: cmp r9, rcx
    *(bytes<0>*)<sym> = t937;

    // 0x180dffe05: and eax, esi
    *(bytes<0>*)<sym> = t938;

    // 0x180dffeb2: mov r8d, r14d
    *(bytes<0>*)<sym> = t939;

    // 0x180dffeb5: and r8d, r13d
    *(bytes<0>*)<sym> = t940;

    // 0x180dffeb8: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee37 = t941;
    *(uint8_t*)0x7fff001fee36 = t942;
    *(uint8_t*)0x7fff001fee35 = t943;
    *(uint8_t*)0x7fff001fee34 = t944;
    *(uint8_t*)0x7fff001fee33 = t945;
    *(uint8_t*)0x7fff001fee32 = t946;
    *(uint8_t*)0x7fff001fee31 = t947;
    *(uint64_t*)0x7fff001fee30 = v7688;

    // 0x180dffee3: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedef = t948;
    *(uint8_t*)0x7fff001fedee = t949;
    *(uint8_t*)0x7fff001feded = t950;
    *(uint8_t*)0x7fff001fedec = t951;
    *(uint8_t*)0x7fff001fedeb = t952;
    *(uint8_t*)0x7fff001fedea = t953;
    *(uint8_t*)0x7fff001fede9 = t954;
    *(uint64_t*)0x7fff001fede8 = v7617;

    // 0x180dfff18: cmp r9, rcx
    *(bytes<0>*)<sym> = t955;

    // 0x180dfff47: movzx ecx, r13b
    *(bytes<0>*)<sym> = t956;
    *(bytes<0>*)<sym> = t957;

    // 0x180dfff4b: and r10d, ecx
    *(bytes<0>*)<sym> = t958;

    // 0x180dfff4e: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee3f = t959;
    *(uint8_t*)0x7fff001fee3e = t960;
    *(uint8_t*)0x7fff001fee3d = t961;
    *(uint8_t*)0x7fff001fee3c = t962;
    *(uint8_t*)0x7fff001fee3b = t963;
    *(uint8_t*)0x7fff001fee3a = t964;
    *(uint8_t*)0x7fff001fee39 = t965;
    *(uint64_t*)0x7fff001fee38 = v7873;

    // 0x180dfff7d: cmp r14, rax
    *(bytes<0>*)<sym> = t966;

    // 0x180e0002d: mov ebx, r9d
    *(bytes<0>*)<sym> = t967;

    // 0x180e0003f: movzx edi, bl
    *(bytes<0>*)<sym> = t968;
    *(bytes<0>*)<sym> = t969;

    // 0x180e00042: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee4f = t970;
    *(uint8_t*)0x7fff001fee4e = t971;
    *(uint8_t*)0x7fff001fee4d = t972;
    *(uint8_t*)0x7fff001fee4c = t973;
    *(uint8_t*)0x7fff001fee4b = t974;
    *(uint8_t*)0x7fff001fee4a = t975;
    *(uint8_t*)0x7fff001fee49 = t976;
    *(uint64_t*)0x7fff001fee48 = v8168;

    // 0x180e0004d: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee5f = t977;
    *(uint8_t*)0x7fff001fee5e = t978;
    *(uint8_t*)0x7fff001fee5d = t979;
    *(uint8_t*)0x7fff001fee5c = t980;
    *(uint8_t*)0x7fff001fee5b = t981;
    *(uint8_t*)0x7fff001fee5a = t982;
    *(uint8_t*)0x7fff001fee59 = t983;
    *(uint64_t*)0x7fff001fee58 = v8181;

    // 0x180e00061: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedff = t984;
    *(uint8_t*)0x7fff001fedfe = t985;
    *(uint8_t*)0x7fff001fedfd = t986;
    *(uint8_t*)0x7fff001fedfc = t987;
    *(uint8_t*)0x7fff001fedfb = t988;
    *(uint8_t*)0x7fff001fedfa = t989;
    *(uint8_t*)0x7fff001fedf9 = t990;
    *(uint64_t*)0x7fff001fedf8 = v6883;

    // 0x180e00098: cmp r8, rcx
    *(bytes<0>*)<sym> = t991;

    // 0x180e000c6: movzx ecx, bl
    *(bytes<0>*)<sym> = t992;
    *(bytes<0>*)<sym> = t993;

    // 0x180e000c9: and edi, ecx
    *(bytes<0>*)<sym> = t994;

    // 0x180e000cb: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fee07 = t995;
    *(uint8_t*)0x7fff001fee06 = t996;
    *(uint8_t*)0x7fff001fee05 = t997;
    *(uint8_t*)0x7fff001fee04 = t998;
    *(uint8_t*)0x7fff001fee03 = t999;
    *(uint8_t*)0x7fff001fee02 = t1000;
    *(uint8_t*)0x7fff001fee01 = t1001;
    *(uint64_t*)0x7fff001fee00 = v8349;

    // 0x180e000dc: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fee2f = t1002;
    *(uint8_t*)0x7fff001fee2e = t1003;
    *(uint8_t*)0x7fff001fee2d = t1004;
    *(uint8_t*)0x7fff001fee2c = t1005;
    *(uint8_t*)0x7fff001fee2b = t1006;
    *(uint8_t*)0x7fff001fee2a = t1007;
    *(uint8_t*)0x7fff001fee29 = t1008;
    *(uint64_t*)0x7fff001fee28 = v7951;

    // 0x180e00101: cmp r9, rax
    *(bytes<0>*)<sym> = t1009;

    // 0x180e00104: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fee27 = t1010;
    *(uint8_t*)0x7fff001fee26 = t1011;
    *(uint8_t*)0x7fff001fee25 = t1012;
    *(uint8_t*)0x7fff001fee24 = t1013;
    *(uint8_t*)0x7fff001fee23 = t1014;
    *(uint8_t*)0x7fff001fee22 = t1015;
    *(uint8_t*)0x7fff001fee21 = t1016;
    *(uint64_t*)0x7fff001fee20 = v8144;

    // 0x180e00138: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fee17 = t1017;
    *(uint8_t*)0x7fff001fee16 = t1018;
    *(uint8_t*)0x7fff001fee15 = t1019;
    *(uint8_t*)0x7fff001fee14 = t1020;
    *(uint8_t*)0x7fff001fee13 = t1021;
    *(uint8_t*)0x7fff001fee12 = t1022;
    *(uint8_t*)0x7fff001fee11 = t1023;
    *(uint64_t*)0x7fff001fee10 = v6680;

    // 0x180e0013f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee47 = t1024;
    *(uint8_t*)0x7fff001fee46 = t1025;
    *(uint8_t*)0x7fff001fee45 = t1026;
    *(uint8_t*)0x7fff001fee44 = t1027;
    *(uint8_t*)0x7fff001fee43 = t1028;
    *(uint8_t*)0x7fff001fee42 = t1029;
    *(uint8_t*)0x7fff001fee41 = t1030;
    *(uint64_t*)0x7fff001fee40 = v8504;

    // 0x180e00147: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fee1f = t1031;
    *(uint8_t*)0x7fff001fee1e = t1032;
    *(uint8_t*)0x7fff001fee1d = t1033;
    *(uint8_t*)0x7fff001fee1c = t1034;
    *(uint8_t*)0x7fff001fee1b = t1035;
    *(uint8_t*)0x7fff001fee1a = t1036;
    *(uint8_t*)0x7fff001fee19 = t1037;
    *(uint64_t*)0x7fff001fee18 = v8517;

    // 0x180e0014f: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x7f;
    *(uint8_t*)0x7fff001fedf2 = 0xff;
    *(uint8_t*)0x7fff001fedf1 = 0xb6;
    *(uint64_t*)0x7fff001fedf0 = v8530;

    // 0x180e0015a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fee0f = t1038;
    *(uint8_t*)0x7fff001fee0e = t1039;
    *(uint8_t*)0x7fff001fee0d = t1040;
    *(uint8_t*)0x7fff001fee0c = t1041;
    *(uint8_t*)0x7fff001fee0b = t1042;
    *(uint8_t*)0x7fff001fee0a = t1043;
    *(uint8_t*)0x7fff001fee09 = t1044;
    *(uint64_t*)0x7fff001fee08 = v8543;

    // 0x180e00173: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001fedc7 = t1045;
    *(uint8_t*)0x7fff001fedc6 = t1046;
    *(uint8_t*)0x7fff001fedc5 = t1047;
    *(uint8_t*)0x7fff001fedc4 = t1048;
    *(uint8_t*)0x7fff001fedc3 = t1049;
    *(uint8_t*)0x7fff001fedc2 = t1050;
    *(uint8_t*)0x7fff001fedc1 = t1051;
    *(uint64_t*)0x7fff001fedc0 = v8560;

    // 0x180e001f6: mov ebx, r9d
    *(bytes<0>*)<sym> = t967;

    // 0x180e00214: movzx edx, bl
    *(bytes<0>*)<sym> = t1052;
    *(bytes<0>*)<sym> = t1053;

    // 0x180e00217: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee57 = t1054;
    *(uint8_t*)0x7fff001fee56 = t1055;
    *(uint8_t*)0x7fff001fee55 = t1056;
    *(uint8_t*)0x7fff001fee54 = t1057;
    *(uint8_t*)0x7fff001fee53 = t1058;
    *(uint8_t*)0x7fff001fee52 = t1059;
    *(uint8_t*)0x7fff001fee51 = t1060;
    *(uint64_t*)0x7fff001fee50 = v8752;

    // 0x180e0025f: mov qword ptr [rcx + r13], r15
    *(uint8_t*)0x7fff001fedc7 = t1061;
    *(uint8_t*)0x7fff001fedc6 = t1062;
    *(uint8_t*)0x7fff001fedc5 = t1063;
    *(uint8_t*)0x7fff001fedc4 = t1064;
    *(uint8_t*)0x7fff001fedc3 = t1065;
    *(uint8_t*)0x7fff001fedc2 = t1066;
    *(uint8_t*)0x7fff001fedc1 = t1067;
    *(uint64_t*)0x7fff001fedc0 = v8822;

    // 0x180e0027d: cmp rdi, rcx
    *(bytes<0>*)<sym> = t1068;

    // 0x180e002a6: movzx ecx, bl
    *(bytes<0>*)<sym> = t1069;
    *(bytes<0>*)<sym> = t1070;

    // 0x180e002a9: and r9d, ecx
    *(bytes<0>*)<sym> = t1071;

    // 0x180e002ef: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee5f = t1072;
    *(uint8_t*)0x7fff001fee5e = t1073;
    *(uint8_t*)0x7fff001fee5d = t1074;
    *(uint8_t*)0x7fff001fee5c = t1075;
    *(uint8_t*)0x7fff001fee5b = t1076;
    *(uint8_t*)0x7fff001fee5a = t1077;
    *(uint8_t*)0x7fff001fee59 = t1078;
    *(uint64_t*)0x7fff001fee58 = v9021;

    // 0x180e00339: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee4f = t1079;
    *(uint8_t*)0x7fff001fee4e = t1080;
    *(uint8_t*)0x7fff001fee4d = t1081;
    *(uint8_t*)0x7fff001fee4c = t1082;
    *(uint8_t*)0x7fff001fee4b = t1083;
    *(uint8_t*)0x7fff001fee4a = t1084;
    *(uint8_t*)0x7fff001fee49 = t1085;
    *(uint64_t*)0x7fff001fee48 = v9099;

    // 0x180e0037f: mov qword ptr [rax], r10
    *(uint8_t*)0x7fff001fee7f = t1086;
    *(uint8_t*)0x7fff001fee7e = t1087;
    *(uint8_t*)0x7fff001fee7d = t1088;
    *(uint8_t*)0x7fff001fee7c = t1089;
    *(uint8_t*)0x7fff001fee7b = t1090;
    *(uint8_t*)0x7fff001fee7a = t1091;
    *(uint8_t*)0x7fff001fee79 = t1092;
    *(uint64_t*)0x7fff001fee78 = v9199;

    // 0x180e00382: mov qword ptr [rax + 0x38], rbx
    *(uint8_t*)0x7fff001feeb7 = t1093;
    *(uint8_t*)0x7fff001feeb6 = t1094;
    *(uint8_t*)0x7fff001feeb5 = t1095;
    *(uint8_t*)0x7fff001feeb4 = t1096;
    *(uint8_t*)0x7fff001feeb3 = t1097;
    *(uint8_t*)0x7fff001feeb2 = t1098;
    *(uint8_t*)0x7fff001feeb1 = t1099;
    *(uint64_t*)0x7fff001feeb0 = v9189;

    // 0x180e00397: mov qword ptr [rax + 0x78], r10
    *(uint8_t*)0x7fff001feef7 = t1100;
    *(uint8_t*)0x7fff001feef6 = t1101;
    *(uint8_t*)0x7fff001feef5 = t1102;
    *(uint8_t*)0x7fff001feef4 = t1103;
    *(uint8_t*)0x7fff001feef3 = t1104;
    *(uint8_t*)0x7fff001feef2 = t1105;
    *(uint8_t*)0x7fff001feef1 = t1106;
    *(uint64_t*)0x7fff001feef0 = v9239;

    // 0x180e003d3: mov qword ptr [rax + 0x80], rcx
    *(uint8_t*)0x7fff001feeff = t1107;
    *(uint8_t*)0x7fff001feefe = t1108;
    *(uint8_t*)0x7fff001feefd = t1109;
    *(uint8_t*)0x7fff001feefc = t1110;
    *(uint8_t*)0x7fff001feefb = t1111;
    *(uint8_t*)0x7fff001feefa = t1112;
    *(uint8_t*)0x7fff001feef9 = t1113;
    *(uint64_t*)0x7fff001feef8 = v9316;

    // 0x180e003da: mov qword ptr [rax + 0xc8], r14
    *(uint8_t*)0x7fff001fef47 = t1114;
    *(uint8_t*)0x7fff001fef46 = t1115;
    *(uint8_t*)0x7fff001fef45 = t1116;
    *(uint8_t*)0x7fff001fef44 = t1117;
    *(uint8_t*)0x7fff001fef43 = t1118;
    *(uint8_t*)0x7fff001fef42 = t1119;
    *(uint8_t*)0x7fff001fef41 = t1120;
    *(uint64_t*)0x7fff001fef40 = v9173;

    // 0x180e003e1: mov qword ptr [rax + 0x170], r15
    *(uint8_t*)0x7fff001fefef = t1121;
    *(uint8_t*)0x7fff001fefee = t1122;
    *(uint8_t*)0x7fff001fefed = t1123;
    *(uint8_t*)0x7fff001fefec = t1124;
    *(uint8_t*)0x7fff001fefeb = t1125;
    *(uint8_t*)0x7fff001fefea = t1126;
    *(uint8_t*)0x7fff001fefe9 = t1127;
    *(uint64_t*)0x7fff001fefe8 = v9280;

    // 0x180e00445: mov qword ptr [rax + 0x198], rdx
    *(uint8_t*)0x7fff001ff017 = t1128;
    *(uint8_t*)0x7fff001ff016 = t1129;
    *(uint8_t*)0x7fff001ff015 = t1130;
    *(uint8_t*)0x7fff001ff014 = t1131;
    *(uint8_t*)0x7fff001ff013 = t1132;
    *(uint8_t*)0x7fff001ff012 = t1133;
    *(uint8_t*)0x7fff001ff011 = t1134;
    *(uint64_t*)0x7fff001ff010 = v9454;

    // 0x180e00470: mov qword ptr [rax + 0x1a0], rcx
    *(uint8_t*)0x7fff001ff01f = t1135;
    *(uint8_t*)0x7fff001ff01e = t1136;
    *(uint8_t*)0x7fff001ff01d = t1137;
    *(uint8_t*)0x7fff001ff01c = t1138;
    *(uint8_t*)0x7fff001ff01b = t1139;
    *(uint8_t*)0x7fff001ff01a = t1140;
    *(uint8_t*)0x7fff001ff019 = t1141;
    *(uint64_t*)0x7fff001ff018 = v9513;

    // 0x1803b8bb6: call 0x180390039
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x80;
    *(uint8_t*)0x7fff001fee72 = 0x3b;
    *(uint8_t*)0x7fff001fee71 = 0x8b;
    *(uint64_t*)0x7fff001fee70 = 0x1803b8bbb;
```
