# Devirtualized pseudocode — chain driver_14042ddd6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042ddd6` |
| seed | `0xd6716ced490db0a8` |
| insns_emulated | `3134` |
| expected_insns | `959` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe86dda219583e8e2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 943 |
| raw mem_writes | 5322 |
| stmts after lifting | 2191 |
| constant-only writes before fold | 1028 |
| constant-only writes after fold  | 1028 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 515 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.19 |

## Final register state (meta.final_regs)

```
   rax = 0xc87b72311cd4e076
   rcx = 0x2c3938c8c9833782
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xe86dda219583e8e4
```

## CSE common sub-expressions

```
    t1 = (v3537 ^ v3535)
    t2 = (v3541 * v3535)
    t3 = (v3552 >> 0x3c)
    t4 = (v3561 >> 0x20)
    t5 = (v3563 >> (zext<64>(extract<7:0>(v3554)) & 0x3f))
    t6 = (v3570 ^ v3548)
    t7 = (v3586 ^ v3584)
    t8 = (v3588 * v3584)
    t9 = (v3599 >> 0x3c)
   t10 = (v3608 >> 0x20)
   t11 = (v3610 >> (zext<64>(extract<7:0>(v3601)) & 0x3f))
   t12 = (v3577 * v3535)
   t13 = (v3617 ^ v3595)
   t14 = (v3628 * v3584)
   t15 = (v3624 ^ v3635)
   t16 = (v3648 ^ v3646)
   t17 = (v3650 * v3646)
   t18 = (v3661 >> 0x3c)
   t19 = (v3670 >> 0x20)
   t20 = (v3672 >> (zext<64>(extract<7:0>(v3663)) & 0x3f))
   t21 = (v3686 ^ v3639)
   t22 = (v3679 ^ v3657)
   t23 = (v3695 * v3646)
   t24 = (v3702 ^ v3635)
   t25 = (v3713 ^ v3706)
   t26 = (v3715 | v3688)
   t27 = (v3731 ^ v3729)
   t28 = (v3744 * v3729)
   t29 = (v3755 >> 0x3c)
   t30 = (v3764 >> 0x20)
   t31 = (v3766 >> (zext<64>(extract<7:0>(v3757)) & 0x3f))
   t32 = (v3773 ^ v3751)
   t33 = (v3780 * v3729)
   t34 = (v3787 ^ v3635)
   t35 = (v3798 ^ v3791)
   t36 = (v3800 | v3722)
   t37 = concat(0x0, ((v3854 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3860)
   t39 = (v3883 ^ v3881)
   t40 = (v3885 * v3881)
   t41 = (v3896 >> 0x3c)
   t42 = (v3905 >> 0x20)
   t43 = (v3907 >> (zext<64>(extract<7:0>(v3898)) & 0x3f))
   t44 = (v3914 ^ v3892)
   t45 = (v3921 * v3881)
   t46 = (v3928 ^ v3635)
   t47 = (v3932 - v3939)
   t48 = (v3955 + v3947)
   t49 = (v3957 * v3868)
   t50 = (v3965 + v3939)
   t51 = (v4020 - v3969)
   t52 = zext<?>(v4062)
   t53 = zext<?>(v4065)
   t54 = zext<?>(v4073)
   t55 = zext<?>(v4076)
   t56 = (v4084 >> 0x15)
   t57 = zext<?>(v4095)
   t58 = zext<?>(v4098)
   t59 = concat(0x0, (((~(v4124) & ~(v4128)) == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v4132)
   t61 = zext<?>(v4141)
   t62 = (v4142 << 0x15)
   t63 = (v4077 | v4152)
   t64 = zext<?>(v4166)
   t65 = (v4174 >> 0x2a)
   t66 = zext<?>(v4194)
   t67 = zext<?>(v4197)
   t68 = concat(0x0, (((~(v4234) & ~(v4238)) == 1) ? 0x1 : 0x0))
   t69 = concat(0x0, ((v4254 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v4258)
   t71 = zext<?>(v4261)
   t72 = zext<?>(v4269)
   t73 = zext<?>(v4277)
   t74 = (v4286 & v4159)
   t75 = zext<?>(v4295)
   t76 = zext<?>(v4304)
   t77 = (v4296 << 0x2a)
   t78 = (v4288 | v4312)
   t79 = (v4326 >> 0x3f)
   t80 = zext<?>(v4342)
   t81 = concat(0x0, (((~(v4352) & ~(v4356)) == 1) ? 0x1 : 0x0))
   t82 = concat(0x0, (((v4254 == 1) ? 0x1 : 0x0) & (((~(v4124) & ~(v4128)) == 1) ? 0x1 : 0x0)))
   t83 = concat(0x0, ((((~(v4234) & ~(v4238)) == 1) ? 0x1 : 0x0) | (((v4254 == 1) ? 0x1 : 0x0) & (((~(v4124) & ~(v4128)) == 1) ? 0x1 : 0x0))))
   t84 = concat(extract<63:8>(v4305), ((v4379 == 1) ? 0x1 : 0x0))
   t85 = concat(extract<63:8>(v4305), (((v4379 == 1) ? 0x1 : 0x0) & ((((~(v4234) & ~(v4238)) == 1) ? 0x1 : 0x0) | (((v4254 == 1) ? 0x1 : 0x0) & (((~(v4124) & ~(v4128)) == 1) ? 0x1 : 0x0)))))
   t86 = concat(extract<63:8>(v4305), ((((v4379 == 1) ? 0x1 : 0x0) & ((((~(v4234) & ~(v4238)) == 1) ? 0x1 : 0x0) | (((v4254 == 1) ? 0x1 : 0x0) & (((~(v4124) & ~(v4128)) == 1) ? 0x1 : 0x0)))) | (((~(v4352) & ~(v4356)) == 1) ? 0x1 : 0x0)))
   t87 = concat(extract<63:8>(v4305), (((((v4379 == 1) ? 0x1 : 0x0) & ((((~(v4234) & ~(v4238)) == 1) ? 0x1 : 0x0) | (((v4254 == 1) ? 0x1 : 0x0) & (((~(v4124) & ~(v4128)) == 1) ? 0x1 : 0x0)))) | (((~(v4352) & ~(v4356)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4328)))
   t88 = zext<?>(v4405)
   t89 = (v4406 << 0x3f)
   t90 = ((extract<0:0>((v4319 >> 0x3f)) == 0) ? v4319 : (v4319 & (v4319 - 0x8000000000000000)))
   t91 = (v4416 | v4408)
   t92 = (v4427 ^ v4425)
   t93 = (v4429 * v4425)
   t94 = (v4440 >> 0x3c)
   t95 = (v4449 >> 0x20)
   t96 = (v4451 >> (zext<64>(extract<7:0>(v4442)) & 0x3f))
   t97 = (v4467 ^ v4465)
   t98 = (v4469 * v4465)
   t99 = (v4480 >> 0x3c)
  t100 = (v4489 >> 0x20)
  t101 = (v4491 >> (zext<64>(extract<7:0>(v4482)) & 0x3f))
  t102 = (v4458 ^ v4436)
  t103 = (v4505 * v4425)
  t104 = (v4498 ^ v4476)
  t105 = (v4516 * v4465)
  t106 = (v4523 ^ v4512)
  t107 = (v4549 - v4547)
  t108 = (v4559 + v4551)
  t109 = (v4586 ^ v4584)
  t110 = (v4588 * v4584)
  t111 = (v4599 >> 0x3c)
  t112 = (v4608 >> 0x20)
  t113 = (v4610 >> (zext<64>(extract<7:0>(v4601)) & 0x3f))
  t114 = (v4617 ^ v4595)
  t115 = (v4633 ^ v4631)
  t116 = (v4635 * v4631)
  t117 = (v4646 >> 0x3c)
  t118 = (v4655 >> 0x20)
  t119 = (v4657 >> (zext<64>(extract<7:0>(v4648)) & 0x3f))
  t120 = (v4624 * v4584)
  t121 = (v4664 ^ v4642)
  t122 = (v4675 * v4631)
  t123 = (v4682 ^ v4671)
  t124 = (v4695 ^ v4693)
  t125 = (v4708 * v4693)
  t126 = (v4719 >> 0x3c)
  t127 = (v4728 >> 0x20)
  t128 = (v4730 >> (zext<64>(extract<7:0>(v4721)) & 0x3f))
  t129 = (v4744 ^ v4686)
  t130 = (v4737 ^ v4715)
  t131 = (v4753 * v4693)
  t132 = (v4760 ^ v4671)
  t133 = (v4771 ^ v4764)
  t134 = (v4773 | v4746)
  t135 = (v4789 ^ v4787)
  t136 = (v4791 * v4787)
  t137 = (v4802 >> 0x3c)
  t138 = (v4811 >> 0x20)
  t139 = (v4813 >> (zext<64>(extract<7:0>(v4804)) & 0x3f))
  t140 = (v4820 ^ v4798)
  t141 = (v4827 * v4787)
  t142 = (v4834 ^ v4671)
  t143 = (v4845 ^ v4838)
  t144 = -(v4547)
  t145 = (v4847 | v4780)
  t146 = concat(0x4d32668d8b7389, ((v4867 == 0) ? 0x1 : 0x0))
  t147 = (v4873 ^ v4871)
  t148 = (v4875 * v4871)
  t149 = (v4886 >> 0x3c)
  t150 = (v4895 >> 0x20)
  t151 = (v4897 >> (zext<64>(extract<7:0>(v4888)) & 0x3f))
  t152 = (v4904 ^ v4882)
  t153 = (v4918 * v4871)
  t154 = (v4925 ^ v4512)
  t155 = concat(extract<63:8>(v4838), ((v4944 == 1) ? 0x1 : 0x0))
  t156 = (v4950 ^ v4948)
  t157 = (v4952 * v4948)
  t158 = (v4963 >> 0x3c)
  t159 = (v4972 >> 0x20)
  t160 = (v4974 >> (zext<64>(extract<7:0>(v4965)) & 0x3f))
  t161 = (v4981 ^ v4959)
  t162 = (v5100 * v4948)
  t163 = concat(extract<63:8>(v4838), 0x0)
  t164 = (v5107 ^ v4512)
  t165 = concat(extract<63:8>(v5118), ((v5133 == 1) ? 0x1 : 0x0))
  t166 = (v4418 ^ v5137)
  t167 = (v5139 * v5137)
  t168 = (v5150 >> 0x3c)
  t169 = (v5159 >> 0x20)
  t170 = (v5161 >> (zext<64>(extract<7:0>(v5152)) & 0x3f))
  t171 = (v5168 ^ v5146)
  t172 = (v5175 * v5137)
  t173 = (v5182 ^ v4512)
  t174 = concat(extract<63:8>(v5118), 0x0)
  t175 = concat(0x0, ((v5208 == 1) ? 0x1 : 0x0))
  t176 = (v5273 + v5265)
  t177 = (v5299 + v5291)
  t178 = (v3969 + v4988)
  t179 = (v5341 + v5333)
  t180 = zext<?>(v5416)
  t181 = zext<?>(v5419)
  t182 = zext<?>(v5427)
  t183 = zext<?>(v5430)
  t184 = zext<?>(v5438)
  t185 = zext<?>(v5447)
  t186 = zext<?>(v5450)
  t187 = zext<?>(v5458)
  t188 = zext<?>(v5467)
  t189 = zext<?>(v5476)
  t190 = zext<?>(v5485)
  t191 = (v5493 >> 0x18)
  t192 = zext<?>(v5502)
  t193 = zext<?>(v5505)
  t194 = (v5513 >> 0x17)
  t195 = zext<?>(v5522)
  t196 = concat(0x0, (((~(v5539) & ~(v5543)) == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v5555)
  t198 = zext<?>(v5566)
  t199 = zext<?>(v5575)
  t200 = (v5576 << 0x18)
  t201 = (v5486 | v5586)
  t202 = zext<?>(v5600)
  t203 = zext<?>(v5608)
  t204 = (v5616 >> 0x30)
  t205 = (v5625 >> 0x2f)
  t206 = zext<?>(v5634)
  t207 = concat(0x0, (((~(v5651) & ~(v5655)) == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v5659)
  t209 = zext<?>(v5668)
  t210 = concat(0x0, ((v5689 == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v5693)
  t212 = zext<?>(v5701)
  t213 = zext<?>(v5709)
  t214 = concat(extract<63:16>(v5618), (extract<15:0>(v5618) + zext<?>(v5720)))
  t215 = zext<?>(v5734)
  t216 = (v5743 & v5593)
  t217 = zext<?>(v5752)
  t218 = (v5753 << 0x30)
  t219 = (v5745 | v5761)
  t220 = (v5786 - v5788)
  t221 = (v5828 - v5788)
  t222 = (v5788 + v5800)
  t223 = (v5001 - v5855)
  t224 = (v5873 * v5863)
  t225 = (v5847 - v5875)
  t226 = (v5879 - v5800)
  t227 = (v5863 - v5875)
  t228 = (v5875 + v5855)
  t229 = (v6017 * v6019)
  t230 = (v6027 * v6025)
  t231 = (v6033 * v6019)
  t232 = (v6009 + v6029)
  t233 = (v6054 + v6029)
  t234 = (v6021 + v6069)
  t235 = (v6040 - v6069)
  t236 = (v6061 - v6069)
  t237 = (v6106 * v6081)
  t238 = (v6089 - v6113)
  t239 = (v6125 + v6117)
  t240 = (v6073 + v6113)
  t241 = (v6081 - v6113)
  t242 = zext<?>(v6183)
  t243 = zext<?>(v6186)
  t244 = zext<?>(v6194)
  t245 = zext<?>(v6205)
  t246 = zext<?>(v6210)
  t247 = zext<?>(v6218)
  t248 = zext<?>(v6227)
  t249 = zext<?>(v6230)
  t250 = zext<?>(v6239)
  t251 = (v6247 >> 0x1b)
  t252 = (v6256 >> 0x1a)
  t253 = zext<?>(v6265)
  t254 = concat(0x0, ((v6282 == 1) ? 0x1 : 0x0))
  t255 = concat(0x0, (((~(v6299) & ~(v6303)) == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v6307)
  t257 = zext<?>(v6318)
  t258 = zext<?>(v6325)
  t259 = zext<?>(v6333)
  t260 = zext<?>(v6342)
  t261 = zext<?>(v6351)
  t262 = (v6343 << 0x1b)
  t263 = (v6240 | v6359)
  t264 = (v6373 >> 0x36)
  t265 = (v6382 >> 0x35)
  t266 = zext<?>(v6391)
  t267 = concat(0x0, ((v6411 == 1) ? 0x1 : 0x0))
  t268 = zext<?>(v6415)
  t269 = concat(0x0, ((v6432 == 1) ? 0x1 : 0x0))
  t270 = zext<?>(v6440)
  t271 = concat(0x0, (((~(v6457) & ~(v6461)) == 1) ? 0x1 : 0x0))
  t272 = zext<?>(v6509)
  t273 = concat(0x0, ((v6516 == 1) ? 0x1 : 0x0))
  t274 = zext<?>(v6520)
  t275 = zext<?>(v6528)
  t276 = zext<?>(v6536)
  t277 = zext<?>(v6545)
  t278 = zext<?>(v6554)
  t279 = (v6563 & v6366)
  t280 = zext<?>(v6572)
  t281 = (v6573 << 0x36)
  t282 = (v6565 | v6581)
  t283 = (v5414 - v6588)
  t284 = (v6616 | v6623)
  t285 = (v6634 * v6595)
  t286 = (v6641 + v6588)
  t287 = (v6697 | v6607)
  t288 = (v6701 * v6689)
  t289 = (v6668 + v6708)
  t290 = (v6720 - v6712)
  t291 = (v6730 + v6722)
  t292 = (v6689 - v6744)
  t293 = -(v6712)
  t294 = (v6816 + v6687)
  t295 = (v6876 + v6868)
  t296 = (v6979 - v6981)
  t297 = (v6972 * v6983)
  t298 = (v6991 + v6981)
  t299 = (v7039 - v7037)
  t300 = (v7049 + v7037)
  t301 = (v6913 - v6588)
  t302 = (v7080 + v7072)
  t303 = (v7090 + v6588)
  t304 = (v7102 - v7106)
  t305 = (v7116 + v7106)
  t306 = (v7128 * v7120)
  t307 = (v7104 - v7094)
  t308 = (v7142 * v6699)
  t309 = (v7148 - v7094)
  t310 = (v7150 - v7144)
  t311 = (v7134 - v7170)
  t312 = (v7170 + v7094)
  t313 = (v7130 - v7094)
  t314 = (v7188 - v7144)
  t315 = (v7247 + v4527)
  t316 = (v7277 * v6699)
  t317 = (v7271 - v7285)
  t318 = (v7297 + v7289)
  t319 = (v7317 + v7336)
  t320 = (v7641 + v7633)
  t321 = (v7655 + v7663)
  t322 = (v7677 + v7285)
  t323 = (v7717 + v5373)
  t324 = (v7733 + v7725)
  t325 = (v7913 * v7911)
  t326 = (v7919 >> 0x20)
  t327 = (v7928 >> 0x3c)
  t328 = (v7921 >> (zext<64>(extract<7:0>(v7930)) & 0x3f))
  t329 = (v7937 ^ v7915)
  t330 = (v7944 * v7911)
  t331 = (v7951 ^ v7909)
  t332 = (v7962 * v7955)
  t333 = (v7968 ^ v7909)
  t334 = (v7970 ^ v7964)
  t335 = (v7984 * v7955)
  t336 = (v7990 ^ v7986)
  t337 = (v7999 * v7955)
  t338 = (v8005 - v8001)
  t339 = extract<63:56>(v2048)
  t340 = extract<55:48>(v2048)
  t341 = extract<47:40>(v2048)
  t342 = extract<39:32>(v2048)
  t343 = extract<31:24>(v2048)
  t344 = extract<23:16>(v2048)
  t345 = extract<15:8>(v2048)
  t346 = extract<63:56>(v2050)
  t347 = extract<55:48>(v2050)
  t348 = extract<47:40>(v2050)
  t349 = extract<39:32>(v2050)
  t350 = extract<31:24>(v2050)
  t351 = extract<23:16>(v2050)
  t352 = extract<15:8>(v2050)
  t353 = extract<63:56>(v2054)
  t354 = extract<55:48>(v2054)
  t355 = extract<47:40>(v2054)
  t356 = extract<39:32>(v2054)
  t357 = extract<31:24>(v2054)
  t358 = extract<23:16>(v2054)
  t359 = extract<15:8>(v2054)
  t360 = extract<63:56>(v2058)
  t361 = extract<55:48>(v2058)
  t362 = extract<47:40>(v2058)
  t363 = extract<39:32>(v2058)
  t364 = extract<31:24>(v2058)
  t365 = extract<23:16>(v2058)
  t366 = extract<15:8>(v2058)
  t367 = extract<63:56>(v2056)
  t368 = extract<55:48>(v2056)
  t369 = extract<47:40>(v2056)
  t370 = extract<39:32>(v2056)
  t371 = extract<31:24>(v2056)
  t372 = extract<23:16>(v2056)
  t373 = extract<15:8>(v2056)
  t374 = extract<63:56>(v2051)
  t375 = extract<55:48>(v2051)
  t376 = extract<47:40>(v2051)
  t377 = extract<39:32>(v2051)
  t378 = extract<31:24>(v2051)
  t379 = extract<23:16>(v2051)
  t380 = extract<15:8>(v2051)
  t381 = extract<63:56>(v2053)
  t382 = extract<55:48>(v2053)
  t383 = extract<47:40>(v2053)
  t384 = extract<39:32>(v2053)
  t385 = extract<31:24>(v2053)
  t386 = extract<23:16>(v2053)
  t387 = extract<15:8>(v2053)
  t388 = extract<63:56>(v2055)
  t389 = extract<55:48>(v2055)
  t390 = extract<47:40>(v2055)
  t391 = extract<39:32>(v2055)
  t392 = extract<31:24>(v2055)
  t393 = extract<23:16>(v2055)
  t394 = extract<15:8>(v2055)
  t395 = extract<63:56>(v2057)
  t396 = extract<55:48>(v2057)
  t397 = extract<47:40>(v2057)
  t398 = extract<39:32>(v2057)
  t399 = extract<31:24>(v2057)
  t400 = extract<23:16>(v2057)
  t401 = extract<15:8>(v2057)
  t402 = extract<63:56>(v2403)
  t403 = extract<55:48>(v2403)
  t404 = extract<47:40>(v2403)
  t405 = extract<39:32>(v2403)
  t406 = extract<31:24>(v2403)
  t407 = extract<23:16>(v2403)
  t408 = extract<15:8>(v2403)
  t409 = extract<63:56>(v2059)
  t410 = extract<55:48>(v2059)
  t411 = extract<47:40>(v2059)
  t412 = extract<39:32>(v2059)
  t413 = extract<31:24>(v2059)
  t414 = extract<23:16>(v2059)
  t415 = extract<15:8>(v2059)
  t416 = extract<63:56>(v2049)
  t417 = extract<55:48>(v2049)
  t418 = extract<47:40>(v2049)
  t419 = extract<39:32>(v2049)
  t420 = extract<31:24>(v2049)
  t421 = extract<23:16>(v2049)
  t422 = extract<15:8>(v2049)
  t423 = extract<63:56>(v3539)
  t424 = extract<55:48>(v3539)
  t425 = extract<47:40>(v3539)
  t426 = extract<39:32>(v3539)
  t427 = extract<31:24>(v3539)
  t428 = extract<23:16>(v3539)
  t429 = extract<15:8>(v3539)
  t430 = (extract<31:0>(v3858) & 0x1)
  t431 = extract<63:56>(v3861)
  t432 = extract<55:48>(v3861)
  t433 = extract<47:40>(v3861)
  t434 = extract<39:32>(v3861)
  t435 = extract<31:24>(v3860)
  t436 = extract<23:16>(v3860)
  t437 = extract<15:8>(v3860)
  t438 = extract<31:0>(v4058)
  t439 = (v4062 & 0x1fffff)
  t440 = extract<31:0>((v4007 + v4058))
  t441 = (v4073 & 0x1fffff)
  t442 = extract<31:0>(v4088)
  t443 = (v4095 & 0x1fffff)
  t444 = (v4065 - v4076)
  t445 = (0x75e1981b + extract<31:0>(v4130))
  t446 = (extract<31:0>(v4088) + v4132)
  t447 = (v4141 & 0x1fffff)
  t448 = extract<63:56>(v4086)
  t449 = extract<55:48>(v4086)
  t450 = extract<47:40>(v4086)
  t451 = extract<39:32>(v4086)
  t452 = extract<31:24>(v4086)
  t453 = extract<23:16>(v4086)
  t454 = extract<15:8>(v4086)
  t455 = extract<31:0>(v4187)
  t456 = (v4194 & 0x1fffff)
  t457 = (v4098 - v4166)
  t458 = (v4132 & 0x1fffff)
  t459 = extract<31:0>(v4256)
  t460 = (v4258 & extract<31:0>(v4130))
  t461 = (v4261 | extract<31:0>(v4240))
  t462 = (v4269 + 0x1163af)
  t463 = (extract<31:0>(v4187) + v4277)
  t464 = (0x1fffff & v4295)
  t465 = extract<31:0>(v4328)
  t466 = (v4197 - v4304)
  t467 = (v4277 & 0x1fffff)
  t468 = (((((v4379 == 1) ? 0x1 : 0x0) & ((((~(v4234) & ~(v4238)) == 1) ? 0x1 : 0x0) | (((v4254 == 1) ? 0x1 : 0x0) & (((~(v4124) & ~(v4128)) == 1) ? 0x1 : 0x0)))) | (((~(v4352) & ~(v4356)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4328))
  t469 = zext<?>(v4404)
  t470 = extract<63:56>(v4527)
  t471 = extract<55:48>(v4527)
  t472 = extract<47:40>(v4527)
  t473 = extract<39:32>(v4527)
  t474 = extract<31:24>(v4527)
  t475 = extract<23:16>(v4527)
  t476 = extract<15:8>(v4527)
  t477 = extract<63:56>(v4561)
  t478 = extract<55:48>(v4561)
  t479 = extract<47:40>(v4561)
  t480 = extract<39:32>(v4561)
  t481 = extract<31:24>(v4561)
  t482 = extract<23:16>(v4561)
  t483 = extract<15:8>(v4561)
  t484 = extract<63:56>(v4582)
  t485 = extract<55:48>(v4582)
  t486 = extract<47:40>(v4582)
  t487 = extract<39:32>(v4582)
  t488 = extract<31:24>(v4582)
  t489 = extract<23:16>(v4582)
  t490 = extract<15:8>(v4582)
  t491 = (v4929 - v4936)
  t492 = extract<63:56>(v5003)
  t493 = extract<55:48>(v5003)
  t494 = extract<47:40>(v5003)
  t495 = extract<39:32>(v5003)
  t496 = extract<31:24>(v5003)
  t497 = extract<23:16>(v5003)
  t498 = extract<15:8>(v5003)
  t499 = extract<63:56>(v5016)
  t500 = extract<55:48>(v5016)
  t501 = extract<47:40>(v5016)
  t502 = extract<39:32>(v5016)
  t503 = extract<31:24>(v5016)
  t504 = extract<23:16>(v5016)
  t505 = extract<15:8>(v5016)
  t506 = extract<63:56>(v5029)
  t507 = extract<55:48>(v5029)
  t508 = extract<47:40>(v5029)
  t509 = extract<39:32>(v5029)
  t510 = extract<31:24>(v5029)
  t511 = extract<23:16>(v5029)
  t512 = extract<15:8>(v5029)
  t513 = extract<63:56>(v5042)
  t514 = extract<55:48>(v5042)
  t515 = extract<47:40>(v5042)
  t516 = extract<39:32>(v5042)
  t517 = extract<31:24>(v5042)
  t518 = extract<23:16>(v5042)
  t519 = extract<15:8>(v5042)
  t520 = (v5118 - v5125)
  t521 = (v5186 - v5200)
  t522 = extract<63:56>(v5373)
  t523 = extract<55:48>(v5373)
  t524 = extract<47:40>(v5373)
  t525 = extract<39:32>(v5373)
  t526 = extract<31:24>(v5373)
  t527 = extract<23:16>(v5373)
  t528 = extract<15:8>(v5373)
  t529 = extract<31:0>(v5414)
  t530 = (v5416 & 0xffffff)
  t531 = (v5427 & 0x3b1936)
  t532 = (v5430 + v5430)
  t533 = extract<31:0>((0xffffffffffbb1936 + v5414))
  t534 = (v5447 & 0xffffff)
  t535 = -(v5438)
  t536 = (v5458 + extract<31:0>(v5414))
  t537 = (v5467 + 0xffbb1936)
  t538 = (v5476 & 0xffffff)
  t539 = extract<31:0>(v5495)
  t540 = (v5502 & 0xffffff)
  t541 = (extract<31:0>(v5515) & 0xff9bd8cd)
  t542 = (v5485 - v5450)
  t543 = (v5450 - v5419)
  t544 = ((extract<31:0>(v5495) + 0xffcdec66) + zext<?>(v5549))
  t545 = (v5555 - v5522)
  t546 = (v5566 - extract<31:0>(v5545))
  t547 = (v5575 & 0xffffff)
  t548 = (v5555 & 0xffffff)
  t549 = (extract<31:0>(v5627) & 0x5815)
  t550 = (v5600 - v5608)
  t551 = (v5522 + extract<31:0>(v5545))
  t552 = -(v5659)
  t553 = (v5668 & 0xffffff)
  t554 = (extract<31:0>(v5691) & extract<31:0>(v5545))
  t555 = (v5693 | extract<31:0>(v5657))
  t556 = (v5701 + v5634)
  t557 = (v5608 - v5505)
  t558 = (extract<31:0>(v5726) - v5709)
  t559 = (v5734 + 0x2c0a)
  t560 = extract<63:56>(v5768)
  t561 = extract<55:48>(v5768)
  t562 = extract<47:40>(v5768)
  t563 = extract<39:32>(v5768)
  t564 = extract<31:24>(v5768)
  t565 = extract<23:16>(v5768)
  t566 = extract<15:8>(v5768)
  t567 = (v6183 & 0x286c448)
  t568 = (v6186 + v6186)
  t569 = extract<31:0>((v5414 + v6203))
  t570 = (v6205 & 0x7ffffff)
  t571 = -(v6194)
  t572 = extract<31:0>((v5414 + v6219))
  t573 = (v6227 + 0x686c448)
  t574 = (v6230 & 0x7ffffff)
  t575 = (extract<31:0>(v6258) & 0x77b7cf)
  t576 = (v6210 - 0x686c448)
  t577 = (v6239 - v6210)
  t578 = (extract<31:0>(v6249) + extract<31:0>(v6288))
  t579 = extract<31:0>((v6308 + v6316))
  t580 = (v6318 & 0x7ffffff)
  t581 = (v6318 - v6265)
  t582 = (v6333 - extract<31:0>(v6305))
  t583 = (0x7ffffff & v6342)
  t584 = (extract<31:0>(v6384) & 0x107)
  t585 = (v6307 & 0x7ffffff)
  t586 = (extract<31:0>(v6413) & extract<31:0>(v6288))
  t587 = (v6325 - 0x43bdbe7)
  t588 = (extract<31:0>(v6438) | v6415)
  t589 = (v6351 - v6325)
  t590 = extract<63:56>(v6465)
  t591 = extract<55:48>(v6465)
  t592 = extract<47:40>(v6465)
  t593 = extract<39:32>(v6465)
  t594 = extract<31:24>(v6465)
  t595 = extract<23:16>(v6465)
  t596 = extract<15:8>(v6465)
  t597 = extract<63:56>(v5988)
  t598 = extract<55:48>(v5988)
  t599 = extract<47:40>(v5988)
  t600 = extract<39:32>(v5988)
  t601 = extract<31:24>(v5988)
  t602 = extract<23:16>(v5988)
  t603 = extract<15:8>(v5988)
  t604 = extract<63:56>(v6175)
  t605 = extract<55:48>(v6175)
  t606 = extract<47:40>(v6175)
  t607 = extract<39:32>(v6175)
  t608 = extract<31:24>(v6175)
  t609 = extract<23:16>(v6175)
  t610 = extract<15:8>(v6175)
  t611 = (v6265 + extract<31:0>(v6305))
  t612 = (extract<31:0>(v6518) & extract<31:0>(v6305))
  t613 = (v6520 | extract<31:0>(v6500))
  t614 = (v6528 + v6391)
  t615 = (v6440 + extract<31:0>(v6375))
  t616 = (v6545 - v6536)
  t617 = (v6554 + 0x283)
  t618 = extract<63:56>(v6645)
  t619 = extract<55:48>(v6645)
  t620 = extract<47:40>(v6645)
  t621 = extract<39:32>(v6645)
  t622 = extract<31:24>(v6645)
  t623 = extract<23:16>(v6645)
  t624 = extract<15:8>(v6645)
  t625 = extract<63:56>(v6890)
  t626 = extract<55:48>(v6890)
  t627 = extract<47:40>(v6890)
  t628 = extract<39:32>(v6890)
  t629 = extract<31:24>(v6890)
  t630 = extract<23:16>(v6890)
  t631 = extract<15:8>(v6890)
  t632 = extract<63:56>(v6995)
  t633 = extract<55:48>(v6995)
  t634 = extract<47:40>(v6995)
  t635 = extract<39:32>(v6995)
  t636 = extract<31:24>(v6995)
  t637 = extract<23:16>(v6995)
  t638 = extract<15:8>(v6995)
  t639 = extract<63:56>(v7053)
  t640 = extract<55:48>(v7053)
  t641 = extract<47:40>(v7053)
  t642 = extract<39:32>(v7053)
  t643 = extract<31:24>(v7053)
  t644 = extract<23:16>(v7053)
  t645 = extract<15:8>(v7053)
  t646 = extract<63:56>(v7317)
  t647 = extract<55:48>(v7317)
  t648 = extract<47:40>(v7317)
  t649 = extract<39:32>(v7317)
  t650 = extract<31:24>(v7317)
  t651 = extract<23:16>(v7317)
  t652 = extract<15:8>(v7317)
  t653 = extract<63:56>(v7406)
  t654 = extract<55:48>(v7406)
  t655 = extract<47:40>(v7406)
  t656 = extract<39:32>(v7406)
  t657 = extract<31:24>(v7406)
  t658 = extract<23:16>(v7406)
  t659 = extract<15:8>(v7406)
  t660 = extract<63:56>(v7783)
  t661 = extract<55:48>(v7783)
  t662 = extract<47:40>(v7783)
  t663 = extract<39:32>(v7783)
  t664 = extract<31:24>(v7783)
  t665 = extract<23:16>(v7783)
  t666 = extract<15:8>(v7783)
  t667 = extract<63:56>(v7791)
  t668 = extract<55:48>(v7791)
  t669 = extract<47:40>(v7791)
  t670 = extract<39:32>(v7791)
  t671 = extract<31:24>(v7791)
  t672 = extract<23:16>(v7791)
  t673 = extract<15:8>(v7791)
  t674 = extract<63:56>(v7823)
  t675 = extract<55:48>(v7823)
  t676 = extract<47:40>(v7823)
  t677 = extract<39:32>(v7823)
  t678 = extract<31:24>(v7823)
  t679 = extract<23:16>(v7823)
  t680 = extract<15:8>(v7823)
  t681 = extract<63:56>(v7821)
  t682 = extract<55:48>(v7821)
  t683 = extract<47:40>(v7821)
  t684 = extract<39:32>(v7821)
  t685 = extract<31:24>(v7821)
  t686 = extract<23:16>(v7821)
  t687 = extract<15:8>(v7821)
  t688 = extract<7:0>(v8001)
  t689 = (0x2 * extract<7:0>(v8001))
  t690 = (0x3 * extract<7:0>(v8001))
  t691 = (0x4 * extract<7:0>(v8001))
  t692 = (0x5 * extract<7:0>(v8001))
  t693 = (0x6 * extract<7:0>(v8001))
  t694 = (0x7 * extract<7:0>(v8001))
  t695 = (0x8 * extract<7:0>(v8001))
  t696 = (0x9 * extract<7:0>(v8001))
  t697 = (0xa * extract<7:0>(v8001))
  t698 = (0xb * extract<7:0>(v8001))
  t699 = (0xc * extract<7:0>(v8001))
  t700 = (0xd * extract<7:0>(v8001))
  t701 = (0xe * extract<7:0>(v8001))
  t702 = (0xf * extract<7:0>(v8001))
  t703 = (0x10 * extract<7:0>(v8001))
  t704 = (0x11 * extract<7:0>(v8001))
  t705 = (0x12 * extract<7:0>(v8001))
  t706 = (0x13 * extract<7:0>(v8001))
  t707 = (0x14 * extract<7:0>(v8001))
  t708 = (0x15 * extract<7:0>(v8001))
  t709 = (0x16 * extract<7:0>(v8001))
  t710 = (0x17 * extract<7:0>(v8001))
  t711 = (0x18 * extract<7:0>(v8001))
  t712 = (0x19 * extract<7:0>(v8001))
  t713 = (0x1a * extract<7:0>(v8001))
  t714 = (0x1b * extract<7:0>(v8001))
  t715 = (0x1c * extract<7:0>(v8001))
  t716 = (0x1d * extract<7:0>(v8001))
  t717 = (0x1e * extract<7:0>(v8001))
  t718 = (0x1f * extract<7:0>(v8001))
  t719 = (0x20 * extract<7:0>(v8001))
  t720 = (0x21 * extract<7:0>(v8001))
  t721 = (0x22 * extract<7:0>(v8001))
  t722 = (0x23 * extract<7:0>(v8001))
  t723 = (0x24 * extract<7:0>(v8001))
  t724 = (0x25 * extract<7:0>(v8001))
  t725 = (0x26 * extract<7:0>(v8001))
  t726 = (0x27 * extract<7:0>(v8001))
  t727 = (0x28 * extract<7:0>(v8001))
  t728 = (0x29 * extract<7:0>(v8001))
  t729 = (0x2a * extract<7:0>(v8001))
  t730 = (0x2b * extract<7:0>(v8001))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f16ea0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14113f747: mov rbp, rsp
    rbp = v2809;

    // 0x14113f751: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14113f759: mov rsi, qword ptr [r12 + 0x1b0]
    rsi = v2770;

    // 0x14113f79b: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x14113f7c4: imul rcx, r10
    rcx = v2925;

    // 0x14113f7f2: mov rdi, rsi
    rdi = v2833;

    // 0x14113f7f9: mov rbx, r9
    rbx = v2986;

    // 0x14113f7fc: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x14113f82c: mov r15, rbx
    r15 = v2988;

    // 0x14113f839: add r11, rdx
    r11 = v3064;

    // 0x14113f85a: mov r14, rdi
    r14 = v2984;

    // 0x14113f86d: imul rdi, r10
    rdi = v3121;

    // 0x14113f881: mov r11, rdx
    r11 = v3143;

    // 0x14113f89c: mov r9, rdx
    r9 = v3155;

    // 0x14113f89f: xor r9, r8
    r9 = v3159;

    // 0x14113f8a6: mov rcx, r9
    rcx = v3170;

    // 0x14113f8ad: mov rsi, r9
    rsi = v3170;

    // 0x14113f8cf: mov r8, rdx
    r8 = v3155;

    // 0x14113f8d2: xor r8, rdi
    r8 = v3229;

    // 0x14113f8d9: mov rcx, r8
    rcx = v3240;

    // 0x14113f8e0: mov r9, r8
    r9 = v3240;

    // 0x14113f90b: mov r11, rdx
    r11 = v3155;

    // 0x14113f90e: xor r11, r9
    r11 = v3297;

    // 0x14113f915: mov rcx, r11
    rcx = v3308;

    // 0x14113f91c: mov r8, r11
    r8 = v3308;

    // 0x14113f93a: mov r11, rdx
    r11 = v3155;

    // 0x14113f93d: xor r11, r9
    r11 = v3355;

    // 0x14113f944: mov rcx, r11
    rcx = v3366;

    // 0x14113f94b: mov rbx, r11
    rbx = v3366;

    // 0x14113f952: shr rbx, cl
    rbx = v3381;

    // 0x14113f98b: xor rdx, r8
    rdx = v3447;

    // 0x14113f992: mov rcx, rdx
    rcx = v3456;

    // 0x14113f999: mov r9, rdx
    r9 = v3456;

    // 0x14113f9c5: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14113f9d7: mov rsi, rcx
    rsi = v3533;

    // 0x14113f9da: mov rbx, rcx
    rbx = v3533;

    // 0x14113f9dd: xor rsi, r8
    rsi = t1;

    // 0x14113f9e0: imul rsi, r8
    rsi = t2;

    // 0x14113f9e4: mov rcx, rsi
    rcx = v3548;

    // 0x14113f9e7: shr rcx, 0x3c
    rcx = t3;

    // 0x14113f9eb: mov rdi, rsi
    rdi = v3548;

    // 0x14113f9ee: shr rdi, 0x20
    rdi = t4;

    // 0x14113f9f2: shr rdi, cl
    rdi = t5;

    // 0x14113f9f5: xor rdi, rsi
    rdi = t6;

    // 0x14113fa02: mov r11, rbx
    r11 = v3539;

    // 0x14113fa05: xor r11, r9
    r11 = t7;

    // 0x14113fa08: imul r11, r9
    r11 = t8;

    // 0x14113fa0c: mov rcx, r11
    rcx = v3595;

    // 0x14113fa0f: shr rcx, 0x3c
    rcx = t9;

    // 0x14113fa13: mov rsi, r11
    rsi = v3595;

    // 0x14113fa16: shr rsi, 0x20
    rsi = t10;

    // 0x14113fa1a: shr rsi, cl
    rsi = t11;

    // 0x14113fa1d: imul rdi, r8
    rdi = t12;

    // 0x14113fa21: xor rsi, r11
    rsi = t13;

    // 0x14113fa24: imul rsi, r9
    rsi = t14;

    // 0x14113fa28: xor rdi, rsi
    rdi = t15;

    // 0x14113fa35: mov r9, rbx
    r9 = v3539;

    // 0x14113fa38: xor r9, r8
    r9 = t16;

    // 0x14113fa3b: imul r9, r8
    r9 = t17;

    // 0x14113fa3f: mov rcx, r9
    rcx = v3657;

    // 0x14113fa42: shr rcx, 0x3c
    rcx = t18;

    // 0x14113fa46: mov r11, r9
    r11 = v3657;

    // 0x14113fa49: shr r11, 0x20
    r11 = t19;

    // 0x14113fa4d: shr r11, cl
    r11 = t20;

    // 0x14113fa5a: xor rcx, rdi
    rcx = t21;

    // 0x14113fa5d: xor r11, r9
    r11 = t22;

    // 0x14113fa60: imul r11, r8
    r11 = t23;

    // 0x14113fa64: xor r11, rsi
    r11 = t24;

    // 0x14113fa71: xor r8, r11
    r8 = t25;

    // 0x14113fa74: or r8, rcx
    r8 = t26;

    // 0x14113fa81: mov r9, rbx
    r9 = v3539;

    // 0x14113fa8b: xor r9, rdi
    r9 = t27;

    // 0x14113fa8e: imul r9, rdi
    r9 = t28;

    // 0x14113fa92: mov rcx, r9
    rcx = v3751;

    // 0x14113fa95: shr rcx, 0x3c
    rcx = t29;

    // 0x14113fa99: mov r11, r9
    r11 = v3751;

    // 0x14113fa9c: shr r11, 0x20
    r11 = t30;

    // 0x14113faa0: shr r11, cl
    r11 = t31;

    // 0x14113faa3: xor r11, r9
    r11 = t32;

    // 0x14113faa6: imul r11, rdi
    r11 = t33;

    // 0x14113faaa: xor r11, rsi
    r11 = t34;

    // 0x14113fab7: xor rcx, r11
    rcx = t35;

    // 0x14113face: sub rdi, rdx
    rdi = v3827;

    // 0x14113fad8: imul rdi, r9
    rdi = v3837;

    // 0x14113fadc: or rcx, r8
    rcx = t36;

    // 0x14113fae4: sete cl
    rcx = t37;

    // 0x14113fae7: and ecx, r10d
    rcx = t38;

    // 0x14113faea: mov r11, rcx
    r11 = v3861;

    // 0x14113fafb: mov r9, rbx
    r9 = v3539;

    // 0x14113fafe: xor r9, r8
    r9 = t39;

    // 0x14113fb01: imul r9, r8
    r9 = t40;

    // 0x14113fb05: mov rcx, r9
    rcx = v3892;

    // 0x14113fb08: shr rcx, 0x3c
    rcx = t41;

    // 0x14113fb0c: mov r10, r9
    r10 = v3892;

    // 0x14113fb0f: shr r10, 0x20
    r10 = t42;

    // 0x14113fb13: shr r10, cl
    r10 = t43;

    // 0x14113fb16: xor r10, r9
    r10 = t44;

    // 0x14113fb19: imul r10, r8
    r10 = t45;

    // 0x14113fb1d: xor r10, rsi
    r10 = t46;

    // 0x14113fb20: add rdi, rdx
    rdi = v3845;

    // 0x14113fb23: sub r10, rdi
    r10 = t47;

    // 0x14113fb30: add r13, r10
    r13 = t48;

    // 0x14113fb33: imul r13, r11
    r13 = t49;

    // 0x14113fb37: add r13, rdi
    r13 = t50;

    // 0x14113fb6c: sub rdx, r13
    rdx = t51;

    // 0x14113fb7e: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14113fb8b: mov ebx, eax
    rbx = t52;

    // 0x14113fb8d: and ebx, edx
    rbx = t53;

    // 0x14113fb8f: lea edi, [rcx + rax]
    rdi = t54;

    // 0x14113fb92: and edi, edx
    rdi = t55;

    // 0x14113fb94: mov r9, rax
    r9 = v4058;

    // 0x14113fb97: mov r8, rax
    r8 = v4058;

    // 0x14113fb9a: shr r9, 0x15
    r9 = t56;

    // 0x14113fb9e: mov r10d, r9d
    r10 = t57;

    // 0x14113fba1: and r10d, edx
    r10 = t58;

    // 0x14113fba4: mov rax, rcx
    rax = v4007;

    // 0x14113fbaf: seta sil
    rsi = t59;

    // 0x14113fbb3: add eax, esi
    rax = t60;

    // 0x14113fbb5: add r9d, eax
    r9 = t61;

    // 0x14113fbb8: mov r11d, r9d
    r11 = t61;

    // 0x14113fbbb: shl r9, 0x15
    r9 = t62;

    // 0x14113fbbf: or rdi, r9
    rdi = t63;

    // 0x14113fbc2: and r11d, edx
    r11 = t64;

    // 0x14113fbc5: mov r15, r8
    r15 = v4086;

    // 0x14113fbcf: shr r15, 0x2a
    r15 = t65;

    // 0x14113fbd3: mov r9d, r15d
    r9 = t66;

    // 0x14113fbd6: and r9d, edx
    r9 = t67;

    // 0x14113fbdd: mov r12, rcx
    r12 = v4007;

    // 0x14113fbe9: seta bl
    rbx = t68;

    // 0x14113fbf4: sete r10b
    r10 = t69;

    // 0x14113fbf8: mov r11d, r10d
    r11 = t70;

    // 0x14113fbfb: and r11d, esi
    r11 = t71;

    // 0x14113fbfe: or r11d, ebx
    r11 = t72;

    // 0x14113fc01: add r11d, r12d
    r11 = t73;

    // 0x14113fc0e: and r14, rdi
    r14 = t74;

    // 0x14113fc11: add r15d, r11d
    r15 = t75;

    // 0x14113fc14: and edx, r15d
    rdx = t76;

    // 0x14113fc17: shl r15, 0x2a
    r15 = t77;

    // 0x14113fc1b: or r14, r15
    r14 = t78;

    // 0x14113fc1e: mov rdi, r8
    rdi = v4086;

    // 0x14113fc21: shr rdi, 0x3f
    rdi = t79;

    // 0x14113fc29: xor edi, ecx
    rdi = t80;

    // 0x14113fc2e: seta cl
    rcx = t81;

    // 0x14113fc31: and r10b, sil
    r10 = t82;

    // 0x14113fc34: or bl, r10b
    rbx = t83;

    // 0x14113fc3e: sete dl
    rdx = t84;

    // 0x14113fc41: and dl, bl
    rdx = t85;

    // 0x14113fc43: or dl, cl
    rdx = t86;

    // 0x14113fc45: xor dl, dil
    rdx = t87;

    // 0x14113fc48: movzx ecx, dl
    rcx = t88;

    // 0x14113fc4b: shl rcx, 0x3f
    rcx = t89;

    // 0x14113fc4f: btr r14, 0x3f
    r14 = t90;

    // 0x14113fc54: or r14, rcx
    r14 = t91;

    // 0x14113fc61: mov rdi, r14
    rdi = v4418;

    // 0x14113fc64: xor rdi, rsi
    rdi = t92;

    // 0x14113fc67: imul rdi, rsi
    rdi = t93;

    // 0x14113fc6b: mov rcx, rdi
    rcx = v4436;

    // 0x14113fc6e: shr rcx, 0x3c
    rcx = t94;

    // 0x14113fc72: mov rdx, rdi
    rdx = v4436;

    // 0x14113fc75: shr rdx, 0x20
    rdx = t95;

    // 0x14113fc79: shr rdx, cl
    rdx = t96;

    // 0x14113fc86: mov r10, r14
    r10 = v4418;

    // 0x14113fc89: xor r10, r9
    r10 = t97;

    // 0x14113fc8c: imul r10, r9
    r10 = t98;

    // 0x14113fc90: mov rcx, r10
    rcx = v4476;

    // 0x14113fc93: shr rcx, 0x3c
    rcx = t99;

    // 0x14113fc97: mov rax, r10
    rax = v4476;

    // 0x14113fc9a: shr rax, 0x20
    rax = t100;

    // 0x14113fc9e: shr rax, cl
    rax = t101;

    // 0x14113fca1: xor rdx, rdi
    rdx = t102;

    // 0x14113fca4: imul rdx, rsi
    rdx = t103;

    // 0x14113fca8: xor rax, r10
    rax = t104;

    // 0x14113fcab: imul rax, r9
    rax = t105;

    // 0x14113fcaf: xor rax, rdx
    rax = t106;

    // 0x14113fcb9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4043;

    // 0x14113fcbd: lea rdi, [rcx + r13]
    rdi = v3969;

    // 0x14113fcc1: mov rcx, rax
    rcx = v4527;

    // 0x14113fcc4: sub rcx, rdi
    rcx = t107;

    // 0x14113fcd1: add rax, rcx
    rax = t108;

    // 0x14113fcd8: mov r10, qword ptr [rbp - 0x40]
    r10 = v2673;

    // 0x14113fcdc: mov rax, qword ptr [r10 + 0x158]
    rax = v2059;

    // 0x14113fced: mov rbx, rax
    rbx = v4582;

    // 0x14113fcf0: xor rbx, r9
    rbx = t109;

    // 0x14113fcf3: imul rbx, r9
    rbx = t110;

    // 0x14113fcf7: mov rcx, rbx
    rcx = v4595;

    // 0x14113fcfa: shr rcx, 0x3c
    rcx = t111;

    // 0x14113fcfe: mov rsi, rbx
    rsi = v4595;

    // 0x14113fd01: shr rsi, 0x20
    rsi = t112;

    // 0x14113fd05: shr rsi, cl
    rsi = t113;

    // 0x14113fd08: xor rsi, rbx
    rsi = t114;

    // 0x14113fd15: mov r12, rax
    r12 = v4582;

    // 0x14113fd18: xor r12, r15
    r12 = t115;

    // 0x14113fd1b: imul r12, r15
    r12 = t116;

    // 0x14113fd1f: mov rcx, r12
    rcx = v4642;

    // 0x14113fd22: shr rcx, 0x3c
    rcx = t117;

    // 0x14113fd26: mov rbx, r12
    rbx = v4642;

    // 0x14113fd29: shr rbx, 0x20
    rbx = t118;

    // 0x14113fd2d: shr rbx, cl
    rbx = t119;

    // 0x14113fd30: imul rsi, r9
    rsi = t120;

    // 0x14113fd34: xor rbx, r12
    rbx = t121;

    // 0x14113fd37: imul rbx, r15
    rbx = t122;

    // 0x14113fd3b: xor rbx, rsi
    rbx = t123;

    // 0x14113fd48: mov r15, rax
    r15 = v4582;

    // 0x14113fd4f: xor r15, r9
    r15 = t124;

    // 0x14113fd52: imul r15, r9
    r15 = t125;

    // 0x14113fd56: mov rcx, r15
    rcx = v4715;

    // 0x14113fd59: shr rcx, 0x3c
    rcx = t126;

    // 0x14113fd5d: mov r12, r15
    r12 = v4715;

    // 0x14113fd60: shr r12, 0x20
    r12 = t127;

    // 0x14113fd64: shr r12, cl
    r12 = t128;

    // 0x14113fd71: xor rcx, rbx
    rcx = t129;

    // 0x14113fd74: xor r12, r15
    r12 = t130;

    // 0x14113fd77: imul r12, r9
    r12 = t131;

    // 0x14113fd7b: xor r12, rsi
    r12 = t132;

    // 0x14113fd88: xor r9, r12
    r9 = t133;

    // 0x14113fd8b: or r9, rcx
    r9 = t134;

    // 0x14113fd98: mov r15, rax
    r15 = v4582;

    // 0x14113fd9b: xor r15, rbx
    r15 = t135;

    // 0x14113fd9e: imul r15, rbx
    r15 = t136;

    // 0x14113fda2: mov rcx, r15
    rcx = v4798;

    // 0x14113fda5: shr rcx, 0x3c
    rcx = t137;

    // 0x14113fda9: mov r12, r15
    r12 = v4798;

    // 0x14113fdac: shr r12, 0x20
    r12 = t138;

    // 0x14113fdb0: shr r12, cl
    r12 = t139;

    // 0x14113fdb3: xor r12, r15
    r12 = t140;

    // 0x14113fdb6: imul r12, rbx
    r12 = t141;

    // 0x14113fdba: xor r12, rsi
    r12 = t142;

    // 0x14113fdc7: xor rcx, r12
    rcx = t143;

    // 0x14113fdca: neg rdi
    rdi = t144;

    // 0x14113fdcd: or rcx, r9
    rcx = t145;

    // 0x14113fdd0: setne bl
    rbx = t146;

    // 0x14113fddd: mov r9, r14
    r9 = v4418;

    // 0x14113fde0: xor r9, rsi
    r9 = t147;

    // 0x14113fde3: imul r9, rsi
    r9 = t148;

    // 0x14113fde7: mov rcx, r9
    rcx = v4882;

    // 0x14113fdea: shr rcx, 0x3c
    rcx = t149;

    // 0x14113fdee: mov r15, r9
    r15 = v4882;

    // 0x14113fdf1: shr r15, 0x20
    r15 = t150;

    // 0x14113fdf5: shr r15, cl
    r15 = t151;

    // 0x14113fdfb: xor r15, r9
    r15 = t152;

    // 0x14113fdfe: imul r15, rsi
    r15 = t153;

    // 0x14113fe02: xor r15, rdx
    r15 = t154;

    // 0x14113fe12: sete r12b
    r12 = t155;

    // 0x14113fe20: mov r8, r14
    r8 = v4418;

    // 0x14113fe23: xor r8, r15
    r8 = t156;

    // 0x14113fe26: imul r8, r15
    r8 = t157;

    // 0x14113fe2a: mov rcx, r8
    rcx = v4959;

    // 0x14113fe2d: shr rcx, 0x3c
    rcx = t158;

    // 0x14113fe31: mov rax, r8
    rax = v4959;

    // 0x14113fe34: shr rax, 0x20
    rax = t159;

    // 0x14113fe38: shr rax, cl
    rax = t160;

    // 0x14113fe3b: mov rsi, qword ptr [r10]
    rsi = v2710;

    // 0x14113fe42: mov r9, qword ptr [r10 + 8]
    r9 = v2048;

    // 0x14113fe46: mov rsi, qword ptr [r10 + 0x30]
    rsi = v2050;

    // 0x14113fe4e: mov rsi, qword ptr [r10 + 0x120]
    rsi = v2057;

    // 0x14113fe5c: mov rsi, qword ptr [r10 + 0x150]
    rsi = v2403;

    // 0x14113fe6a: mov rsi, qword ptr [r10 + 0x170]
    rsi = v2049;

    // 0x14113fe78: mov rsi, qword ptr [r10 + 0x198]
    rsi = v2729;

    // 0x14113fe86: mov rsi, qword ptr [r10 + 0x1a0]
    rsi = v2742;

    // 0x14113fea5: mov r11, qword ptr [rbp - 0x18]
    r11 = v3072;

    // 0x14113fea9: mov r10, qword ptr [rbp - 0x30]
    r10 = v3199;

    // 0x14113feb1: xor rax, r8
    rax = t161;

    // 0x14113feb4: imul rax, r15
    rax = t162;

    // 0x14113feb8: and r12b, bl
    r12 = t163;

    // 0x14113febb: xor rax, rdx
    rax = t164;

    // 0x14113fecb: sete al
    rax = t165;

    // 0x14113fed8: xor r14, r8
    r14 = t166;

    // 0x14113fedb: imul r14, r8
    r14 = t167;

    // 0x14113fedf: mov rcx, r14
    rcx = v5146;

    // 0x14113fee2: shr rcx, 0x3c
    rcx = t168;

    // 0x14113fee6: mov rbx, r14
    rbx = v5146;

    // 0x14113fee9: shr rbx, 0x20
    rbx = t169;

    // 0x14113feed: shr rbx, cl
    rbx = t170;

    // 0x14113fef0: xor rbx, r14
    rbx = t171;

    // 0x14113fef3: imul rbx, r8
    rbx = t172;

    // 0x14113fef7: xor rbx, rdx
    rbx = t173;

    // 0x14113fefa: and al, r12b
    rax = t174;

    // 0x14113ff0f: sete cl
    rcx = t175;

    // 0x14113ff1b: mov r8, qword ptr [rbp - 0x28]
    r8 = v4561;

    // 0x14113ff2d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3109;

    // 0x14113ff39: mov r11, rcx
    r11 = v5242;

    // 0x14113ff3e: sub rdi, r8
    rdi = v4854;

    // 0x14113ff4b: add rcx, rdi
    rcx = t176;

    // 0x14113ff55: mov r15, rdx
    r15 = v5283;

    // 0x14113ff58: sub rdi, rcx
    rdi = v5265;

    // 0x14113ff65: add rdx, rdi
    rdx = t177;

    // 0x14113ff68: add r13, qword ptr [rbp - 0x20]
    r13 = t178;

    // 0x14113ff6c: add r13, qword ptr [rbp - 0x10]
    r13 = v5309;

    // 0x14113ff70: add r13, r8
    r13 = v5317;

    // 0x14113ff73: add r13, rcx
    r13 = v5325;

    // 0x14113ff80: add rcx, r13
    rcx = t179;

    // 0x14113ff90: mov r13, rax
    r13 = v5365;

    // 0x14113ff93: add rcx, rdx
    rcx = v5343;

    // 0x14113ffa8: mov r12, qword ptr [rbp - 0x90]
    r12 = v3539;

    // 0x14113ffaf: mov r8d, r12d
    r8 = t180;

    // 0x14113ffb2: and r8d, esi
    r8 = t181;

    // 0x14113ffb5: mov eax, r12d
    rax = t182;

    // 0x14113ffb8: and eax, 0x3b1936
    rax = t183;

    // 0x14113ffbd: add eax, eax
    rax = t184;

    // 0x14113ffbf: lea r10d, [r12 - 0x44e6ca]
    r10 = t185;

    // 0x14113ffc7: and r10d, esi
    r10 = t186;

    // 0x14113ffca: neg eax
    rax = t187;

    // 0x14113ffcc: add eax, r12d
    rax = t188;

    // 0x14113ffcf: add eax, 0xffbb1936
    rax = t189;

    // 0x14113ffd4: and eax, esi
    rax = t190;

    // 0x14113ffd6: mov rcx, r12
    rcx = v5414;

    // 0x14113ffd9: shr rcx, 0x18
    rcx = t191;

    // 0x14113ffdd: mov edx, ecx
    rdx = t192;

    // 0x14113ffdf: and edx, esi
    rdx = t193;

    // 0x14113ffe1: mov rdi, r12
    rdi = v5414;

    // 0x14113ffe4: shr rdi, 0x17
    rdi = t194;

    // 0x14113ffe8: and edi, 0xff9bd8cd
    rdi = t195;

    // 0x14113fff3: seta bl
    rbx = t196;

    // 0x14113fff9: adc ecx, 0xffcdec66
    rcx = t197;

    // 0x14113ffff: mov r8d, ecx
    r8 = t197;

    // 0x141140002: sub r8d, edi
    r8 = t198;

    // 0x141140005: sub r8d, ebx
    r8 = t199;

    // 0x141140008: mov r10d, r8d
    r10 = t199;

    // 0x14114000b: shl r8, 0x18
    r8 = t200;

    // 0x14114000f: or rax, r8
    rax = t201;

    // 0x141140012: and r10d, esi
    r10 = t202;

    // 0x141140015: and ecx, esi
    rcx = t203;

    // 0x141140017: mov rsi, r12
    rsi = v5414;

    // 0x14114001a: shr rsi, 0x30
    rsi = t204;

    // 0x14114001e: mov r8, r12
    r8 = v5414;

    // 0x141140021: shr r8, 0x2f
    r8 = t205;

    // 0x141140025: and r8d, 0x5815
    r8 = t206;

    // 0x141140032: seta r14b
    r14 = t207;

    // 0x141140036: add edi, ebx
    rdi = t208;

    // 0x141140038: neg edi
    rdi = t209;

    // 0x141140043: sete r10b
    r10 = t210;

    // 0x141140047: and r10d, ebx
    r10 = t211;

    // 0x14114004a: or r10d, r14d
    r10 = t212;

    // 0x14114004d: add r10d, r8d
    r10 = t213;

    // 0x141140052: adc si, 0
    rsi = t214;

    // 0x141140056: sub esi, r10d
    rsi = t215;

    // 0x141140063: and rcx, rax
    rcx = t216;

    // 0x141140066: add esi, 0x2c0a
    rsi = t217;

    // 0x14114006c: shl rsi, 0x30
    rsi = t218;

    // 0x141140070: or rcx, rsi
    rcx = t219;

    // 0x14114007a: mov rax, rcx
    rax = v5768;

    // 0x14114007d: mov rdx, qword ptr [rbp - 8]
    rdx = v4582;

    // 0x141140081: sub rax, rdx
    rax = t220;

    // 0x141140084: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3809;

    // 0x141140088: imul rax, rbx
    rax = v5790;

    // 0x141140096: mov rdi, r11
    rdi = v5256;

    // 0x1411400b1: sub rcx, rdx
    rcx = t221;

    // 0x1411400b4: add rdx, rax
    rdx = t222;

    // 0x1411400b7: sub r9, rdx
    r9 = t223;

    // 0x1411400ba: mov r11, qword ptr [rbp - 0x58]
    r11 = v3861;

    // 0x1411400be: mov rsi, r11
    rsi = v5871;

    // 0x1411400c1: imul rsi, r9
    rsi = t224;

    // 0x1411400c5: sub rcx, rsi
    rcx = t225;

    // 0x1411400c8: sub rcx, rax
    rcx = t226;

    // 0x1411400cb: mov r14, qword ptr [rbp - 0x50]
    r14 = v4030;

    // 0x1411400d3: sub r9, rsi
    r9 = t227;

    // 0x1411400d6: sub r9, rcx
    r9 = v5901;

    // 0x1411400dd: mov rax, r15
    rax = v5289;

    // 0x1411400e0: or rax, r13
    rax = v5371;

    // 0x1411400eb: mov r10, qword ptr [rbp - 0x18]
    r10 = v5216;

    // 0x1411400ef: or rax, r10
    rax = v5959;

    // 0x1411400f6: add rsi, rdx
    rsi = t228;

    // 0x1411400f9: add rsi, rcx
    rsi = v5972;

    // 0x1411400fc: add rsi, rax
    rsi = v5980;

    // 0x14114010c: mov r9, rdi
    r9 = v5806;

    // 0x141140126: mov r8, qword ptr [rbp - 0x70]
    r8 = v5003;

    // 0x14114012a: imul rcx, r8
    rcx = t229;

    // 0x141140138: mov rdx, r8
    rdx = v6019;

    // 0x14114013b: imul rdx, rdi
    rdx = t230;

    // 0x141140142: imul rdi, r8
    rdi = t231;

    // 0x141140146: add rax, rdx
    rax = t232;

    // 0x141140156: add r8, rdx
    r8 = t233;

    // 0x141140159: imul rax, rbx
    rax = v6044;

    // 0x14114015d: add rcx, rax
    rcx = t234;

    // 0x141140160: sub rdi, rax
    rdi = t235;

    // 0x141140163: sub r8, rax
    r8 = t236;

    // 0x141140166: mov rax, r11
    rax = v5871;

    // 0x141140169: or rax, r14
    rax = v6097;

    // 0x14114016c: or rax, r10
    rax = v6099;

    // 0x14114016f: imul rax, rdi
    rax = t237;

    // 0x141140173: sub r8, rax
    r8 = t238;

    // 0x141140180: add rdx, r8
    rdx = t239;

    // 0x141140183: add rcx, rax
    rcx = t240;

    // 0x141140186: sub rdi, rax
    rdi = t241;

    // 0x14114018d: add rcx, rdx
    rcx = v6135;

    // 0x141140190: sub rdi, rdx
    rdi = v6143;

    // 0x141140197: add rdi, rcx
    rdi = v6155;

    // 0x14114019a: mov eax, r12d
    rax = t242;

    // 0x14114019d: and eax, 0x286c448
    rax = t243;

    // 0x1411401a2: add eax, eax
    rax = t244;

    // 0x1411401a9: lea r14d, [r12 + rcx]
    r14 = t245;

    // 0x1411401b2: and r14d, edx
    r14 = t246;

    // 0x1411401b5: neg eax
    rax = t247;

    // 0x1411401b7: lea r8d, [r12 + rax]
    r8 = t248;

    // 0x1411401bb: add r8d, 0x686c448
    r8 = t249;

    // 0x1411401c2: and r8d, edx
    r8 = t250;

    // 0x1411401c5: mov r9, r12
    r9 = v5414;

    // 0x1411401c8: shr r9, 0x1b
    r9 = t251;

    // 0x1411401cc: mov r11, r12
    r11 = v5414;

    // 0x1411401cf: shr r11, 0x1a
    r11 = t252;

    // 0x1411401d3: and r11d, 0x77b7cf
    r11 = t253;

    // 0x1411401df: setb al
    rax = t254;

    // 0x1411401e7: seta bl
    rbx = t255;

    // 0x1411401ea: add r9d, eax
    r9 = t256;

    // 0x1411401f2: lea r14d, [r9 + rcx]
    r14 = t257;

    // 0x1411401fc: mov ecx, r14d
    rcx = t257;

    // 0x1411401ff: and ecx, edx
    rcx = t258;

    // 0x141140201: sub r14d, r11d
    r14 = t259;

    // 0x141140204: sub r14d, ebx
    r14 = t260;

    // 0x141140207: and edx, r14d
    rdx = t261;

    // 0x14114020a: shl r14, 0x1b
    r14 = t262;

    // 0x14114020e: or r8, r14
    r8 = t263;

    // 0x141140211: mov r15, r12
    r15 = v5414;

    // 0x141140214: shr r15, 0x36
    r15 = t264;

    // 0x141140218: mov r14, r12
    r14 = v5414;

    // 0x14114021b: shr r14, 0x35
    r14 = t265;

    // 0x14114021f: and r14d, 0x107
    r14 = t266;

    // 0x141140230: sete r13b
    r13 = t267;

    // 0x141140234: and r13d, eax
    r13 = t268;

    // 0x14114023c: setb al
    rax = t269;

    // 0x14114023f: or eax, r13d
    rax = t270;

    // 0x141140247: mov r13, qword ptr [rbp - 0x40]
    r13 = v2673;

    // 0x14114024b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5373;

    // 0x14114025b: seta r9b
    r9 = t271;

    // 0x141140261: add r11d, ebx
    r11 = t272;

    // 0x141140264: sete cl
    rcx = t273;

    // 0x141140267: and ecx, ebx
    rcx = t274;

    // 0x141140269: or ecx, r9d
    rcx = t275;

    // 0x14114026c: add ecx, r14d
    rcx = t276;

    // 0x14114026f: add eax, r15d
    rax = t277;

    // 0x141140272: sub eax, ecx
    rax = t278;

    // 0x14114027e: and rsi, r8
    rsi = t279;

    // 0x141140281: add eax, 0x283
    rax = t280;

    // 0x141140286: shl rax, 0x36
    rax = t281;

    // 0x14114028a: or rsi, rax
    rsi = t282;

    // 0x14114028d: sub r12, rsi
    r12 = t283;

    // 0x141140290: mov r14, qword ptr [rbp - 0x50]
    r14 = v4030;

    // 0x141140294: mov rax, r14
    rax = v6603;

    // 0x141140297: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3809;

    // 0x14114029b: or rax, rbx
    rax = v6607;

    // 0x14114029e: or rax, qword ptr [rbp - 8]
    rax = v6609;

    // 0x1411402a2: mov r8, qword ptr [rbp - 0x58]
    r8 = v3861;

    // 0x1411402a6: or rax, r8
    rax = t284;

    // 0x1411402a9: mov r11, qword ptr [rbp - 0x18]
    r11 = v5216;

    // 0x1411402ad: or rax, r11
    rax = v6625;

    // 0x1411402b0: imul rax, r12
    rax = t285;

    // 0x1411402b4: add rax, rsi
    rax = t286;

    // 0x1411402c8: mov r12, qword ptr [rbp - 0x48]
    r12 = v3109;

    // 0x1411402cf: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2990;

    // 0x1411402d6: mov rcx, r9
    rcx = v6675;

    // 0x1411402e9: mov rdx, r8
    rdx = v6623;

    // 0x1411402ec: mov r10, r8
    r10 = v6623;

    // 0x1411402ef: or rdx, rbx
    rdx = t287;

    // 0x1411402f2: imul rdx, rcx
    rdx = t288;

    // 0x1411402f6: add rdi, rdx
    rdi = t289;

    // 0x1411402f9: mov r15, qword ptr [rbp - 0x68]
    r15 = v5808;

    // 0x1411402fd: sub r15, rdi
    r15 = t290;

    // 0x14114030a: add r8, r15
    r8 = t291;

    // 0x141140311: add rdx, r8
    rdx = v6708;

    // 0x141140314: sub rcx, rdx
    rcx = t292;

    // 0x141140317: mov rdx, r9
    rdx = v6675;

    // 0x14114031a: mov r9, qword ptr [rbp - 0x98]
    r9 = v5055;

    // 0x141140324: mov r15, qword ptr [rbp - 0x80]
    r15 = v5394;

    // 0x141140328: imul rdx, r15
    rdx = v6764;

    // 0x14114032f: mov r9, rdx
    r9 = v6778;

    // 0x141140340: mov r9, r11
    r9 = v6632;

    // 0x141140347: sub rdx, rdi
    rdx = t293;

    // 0x14114034a: sub rdx, r8
    rdx = v6800;

    // 0x14114034d: sub rdx, r9
    rdx = v6808;

    // 0x141140350: add rdx, rax
    rdx = t294;

    // 0x141140353: add r8, rdi
    r8 = v6712;

    // 0x141140356: sub rcx, r9
    rcx = v6752;

    // 0x141140359: add r8, r9
    r8 = v6832;

    // 0x141140361: sub rcx, rdx
    rcx = v6840;

    // 0x141140364: add r8, rdx
    r8 = v6848;

    // 0x141140371: add rax, r8
    rax = t295;

    // 0x141140379: add rax, rcx
    rax = v6878;

    // 0x14114038d: mov rax, r12
    rax = v6666;

    // 0x1411403a8: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2861;

    // 0x1411403af: or rcx, rax
    rcx = v6933;

    // 0x1411403b2: or rcx, r14
    rcx = v6603;

    // 0x1411403b5: mov r12, qword ptr [rbp - 8]
    r12 = v5930;

    // 0x1411403b9: or rcx, r12
    rcx = v6956;

    // 0x1411403bc: or rcx, r10
    rcx = v6699;

    // 0x1411403bf: or rcx, r11
    rcx = v6965;

    // 0x1411403c2: mov r8, qword ptr [rbp - 0xa0]
    r8 = v5016;

    // 0x1411403c9: mov r9, qword ptr [rbp - 0x88]
    r9 = v5768;

    // 0x1411403d0: sub r8, r9
    r8 = t296;

    // 0x1411403d3: imul rcx, r8
    rcx = t297;

    // 0x1411403d7: add rcx, r9
    rcx = t298;

    // 0x1411403e1: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2954;

    // 0x1411403e8: or rcx, rax
    rcx = v7014;

    // 0x1411403eb: or rcx, r12
    rcx = v7016;

    // 0x1411403ee: or rcx, r11
    rcx = v7023;

    // 0x1411403f1: mov rax, qword ptr [rbp - 0xc8]
    rax = v4086;

    // 0x1411403f8: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5029;

    // 0x1411403ff: sub r8, rax
    r8 = t299;

    // 0x141140402: imul rcx, r8
    rcx = v7041;

    // 0x141140406: add rcx, rax
    rcx = t300;

    // 0x141140410: sub rdi, rsi
    rdi = t301;

    // 0x14114041d: add rax, rdi
    rax = t302;

    // 0x141140420: imul rax, rbx
    rax = v7082;

    // 0x141140424: add rax, rsi
    rax = t303;

    // 0x141140427: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5042;

    // 0x14114042e: mov rsi, rcx
    rsi = v7102;

    // 0x141140431: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5068;

    // 0x141140438: sub rcx, rdi
    rcx = t304;

    // 0x14114043b: imul rcx, r15
    rcx = v7108;

    // 0x14114043f: add rcx, rdi
    rcx = t305;

    // 0x14114044c: imul rdi, rcx
    rdi = t306;

    // 0x141140450: sub rsi, rax
    rsi = t307;

    // 0x141140453: mov rcx, rsi
    rcx = v7134;

    // 0x141140456: imul rcx, r10
    rcx = t308;

    // 0x14114045a: mov r8, qword ptr [rbp - 0x78]
    r8 = v5828;

    // 0x14114045e: sub r8, rax
    r8 = t309;

    // 0x141140461: sub r8, rcx
    r8 = t310;

    // 0x141140468: lea r12, [rcx + r8]
    r12 = v7144;

    // 0x14114046c: sub rsi, r12
    rsi = t311;

    // 0x14114046f: add r12, rax
    r12 = t312;

    // 0x141140472: sub rdi, rax
    rdi = t313;

    // 0x141140475: sub rdi, rcx
    rdi = t314;

    // 0x141140478: sub rdi, r8
    rdi = v7196;

    // 0x14114047b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2893;

    // 0x141140489: mov rax, qword ptr [rbp - 0x20]
    rax = v4988;

    // 0x14114049e: add r8, qword ptr [rbp - 0xc0]
    r8 = t315;

    // 0x1411404af: imul r15, rbx
    r15 = v7263;

    // 0x1411404bd: imul rbx, rax
    rbx = v7269;

    // 0x1411404ce: imul r13, r10
    r13 = t316;

    // 0x1411404d2: sub rbx, r13
    rbx = t317;

    // 0x1411404df: add rax, rbx
    rax = t318;

    // 0x1411404e6: mov r14, qword ptr [rbp - 0x18]
    r14 = v5216;

    // 0x1411404ee: sub rbx, rax
    rbx = v7289;

    // 0x1411404ff: add rbx, r10
    rbx = t319;

    // 0x14114050a: sub rdi, r14
    rdi = v7204;

    // 0x14114050d: mov r11, qword ptr [rbp - 0x30]
    r11 = v5289;

    // 0x141140515: sub rsi, rdi
    rsi = v7172;

    // 0x141140518: sub rsi, r14
    rsi = v7368;

    // 0x14114051b: add r14, r12
    r14 = v7180;

    // 0x14114051e: add r14, rdi
    r14 = v7384;

    // 0x141140521: mov r12, qword ptr [rbp - 0x28]
    r12 = v5371;

    // 0x141140529: add r14, rsi
    r14 = v7392;

    // 0x14114052c: mov r10, qword ptr [rbp - 0x40]
    r10 = v2673;

    // 0x141140537: sub rcx, r8
    rcx = v7233;

    // 0x14114054b: sub r9, r8
    r9 = v7243;

    // 0x14114054e: sub r9, rsi
    r9 = v7449;

    // 0x14114055e: mov r9, qword ptr [rbp - 0x60]
    r9 = v2893;

    // 0x141140565: add rdx, r8
    rdx = v7477;

    // 0x141140568: add rdx, rsi
    rdx = v7485;

    // 0x14114057c: add rsi, rdi
    rsi = v7503;

    // 0x141140586: mov r8, qword ptr [rbp - 0x20]
    r8 = v4988;

    // 0x14114058a: mov rcx, qword ptr [rbp - 8]
    rcx = v7214;

    // 0x1411405b2: add rdi, rdx
    rdi = v7566;

    // 0x1411405e1: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7317;

    // 0x1411405e5: sub rsi, rbx
    rsi = v7631;

    // 0x1411405f2: add rdx, rsi
    rdx = t320;

    // 0x1411405f9: sub rsi, rdx
    rsi = v7633;

    // 0x141140606: add rsi, rcx
    rsi = t321;

    // 0x141140610: add r15, r13
    r15 = t322;

    // 0x141140613: add r15, rax
    r15 = v7685;

    // 0x141140616: add r15, rbx
    r15 = v7693;

    // 0x141140619: add r15, rdx
    r15 = v7701;

    // 0x14114061c: add r15, rsi
    r15 = v7709;

    // 0x14114061f: add r15, qword ptr [rbp - 0x10]
    r15 = t323;

    // 0x14114062d: add rax, r15
    rax = t324;

    // 0x141140630: mov r12, r10
    r12 = v7414;

    // 0x14114063a: pop rbp
    rbp = v2057;

    // 0x1403eba9e: mov rsp, r12
    rsp = v7743;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5988;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6175;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6645;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6890;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6995;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7053;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7406;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0cbf: mov rbx, r8
    rbx = v7777;

    // 0x1401b0cc2: mov rsi, rdx
    rsi = v7827;

    // 0x1401b0cc5: mov rdi, rcx
    rdi = v7771;

    // 0x1401b0cd2: mov rdx, rcx
    rdx = v7771;

    // 0x1401b0cd5: imul rdx, rax
    rdx = t325;

    // 0x1401b0cd9: mov r14, rdx
    r14 = v7915;

    // 0x1401b0cdc: shr r14, 0x20
    r14 = t326;

    // 0x1401b0ce0: mov rcx, rdx
    rcx = v7915;

    // 0x1401b0ce3: shr rcx, 0x3c
    rcx = t327;

    // 0x1401b0ce7: shr r14, cl
    r14 = t328;

    // 0x1401b0cea: xor r14, rdx
    r14 = t329;

    // 0x1401b0ced: imul r14, rax
    r14 = t330;

    // 0x1401b0cf1: xor r14, rdi
    r14 = t331;

    // 0x1401b0cfe: imul rax, r14
    rax = t332;

    // 0x1401b0d0c: xor rcx, rdi
    rcx = t333;

    // 0x1401b0d0f: xor rcx, rax
    rcx = t334;

    // 0x1401b0d1c: imul rax, r14
    rax = t335;

    // 0x1401b0d2a: xor r8, rax
    r8 = t336;

    // 0x1401b0d37: imul rax, r14
    rax = t337;

    // 0x1401b0d42: sub r9, rax
    r9 = t338;

    // 0x1401b0d45: xor edx, edx
    rdx = 0x0;

    // 0x1401b0d47: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t339;
    *(uint8_t*)0x7fff001fee4e = t340;
    *(uint8_t*)0x7fff001fee4d = t341;
    *(uint8_t*)0x7fff001fee4c = t342;
    *(uint8_t*)0x7fff001fee4b = t343;
    *(uint8_t*)0x7fff001fee4a = t344;
    *(uint8_t*)0x7fff001fee49 = t345;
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
    *(uint8_t*)0x7fff001fee77 = t346;
    *(uint8_t*)0x7fff001fee76 = t347;
    *(uint8_t*)0x7fff001fee75 = t348;
    *(uint8_t*)0x7fff001fee74 = t349;
    *(uint8_t*)0x7fff001fee73 = t350;
    *(uint8_t*)0x7fff001fee72 = t351;
    *(uint8_t*)0x7fff001fee71 = t352;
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
    *(uint8_t*)0x7fff001fee97 = t353;
    *(uint8_t*)0x7fff001fee96 = t354;
    *(uint8_t*)0x7fff001fee95 = t355;
    *(uint8_t*)0x7fff001fee94 = t356;
    *(uint8_t*)0x7fff001fee93 = t357;
    *(uint8_t*)0x7fff001fee92 = t358;
    *(uint8_t*)0x7fff001fee91 = t359;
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
    *(uint8_t*)0x7fff001feecf = t360;
    *(uint8_t*)0x7fff001feece = t361;
    *(uint8_t*)0x7fff001feecd = t362;
    *(uint8_t*)0x7fff001feecc = t363;
    *(uint8_t*)0x7fff001feecb = t364;
    *(uint8_t*)0x7fff001feeca = t365;
    *(uint8_t*)0x7fff001feec9 = t366;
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
    *(uint8_t*)0x7fff001fee27 = t367;
    *(uint8_t*)0x7fff001fee26 = t368;
    *(uint8_t*)0x7fff001fee25 = t369;
    *(uint8_t*)0x7fff001fee24 = t370;
    *(uint8_t*)0x7fff001fee23 = t371;
    *(uint8_t*)0x7fff001fee22 = t372;
    *(uint8_t*)0x7fff001fee21 = t373;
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
    *(uint8_t*)0x7fff001fef2f = t374;
    *(uint8_t*)0x7fff001fef2e = t375;
    *(uint8_t*)0x7fff001fef2d = t376;
    *(uint8_t*)0x7fff001fef2c = t377;
    *(uint8_t*)0x7fff001fef2b = t378;
    *(uint8_t*)0x7fff001fef2a = t379;
    *(uint8_t*)0x7fff001fef29 = t380;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t381;
    *(uint8_t*)0x7fff001fef3e = t382;
    *(uint8_t*)0x7fff001fef3d = t383;
    *(uint8_t*)0x7fff001fef3c = t384;
    *(uint8_t*)0x7fff001fef3b = t385;
    *(uint8_t*)0x7fff001fef3a = t386;
    *(uint8_t*)0x7fff001fef39 = t387;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t388;
    *(uint8_t*)0x7fff001fef46 = t389;
    *(uint8_t*)0x7fff001fef45 = t390;
    *(uint8_t*)0x7fff001fef44 = t391;
    *(uint8_t*)0x7fff001fef43 = t392;
    *(uint8_t*)0x7fff001fef42 = t393;
    *(uint8_t*)0x7fff001fef41 = t394;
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
    *(uint8_t*)0x7fff001fef67 = t395;
    *(uint8_t*)0x7fff001fef66 = t396;
    *(uint8_t*)0x7fff001fef65 = t397;
    *(uint8_t*)0x7fff001fef64 = t398;
    *(uint8_t*)0x7fff001fef63 = t399;
    *(uint8_t*)0x7fff001fef62 = t400;
    *(uint8_t*)0x7fff001fef61 = t401;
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
    *(uint8_t*)0x7fff001fef97 = t402;
    *(uint8_t*)0x7fff001fef96 = t403;
    *(uint8_t*)0x7fff001fef95 = t404;
    *(uint8_t*)0x7fff001fef94 = t405;
    *(uint8_t*)0x7fff001fef93 = t406;
    *(uint8_t*)0x7fff001fef92 = t407;
    *(uint8_t*)0x7fff001fef91 = t408;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t409;
    *(uint8_t*)0x7fff001fef9e = t410;
    *(uint8_t*)0x7fff001fef9d = t411;
    *(uint8_t*)0x7fff001fef9c = t412;
    *(uint8_t*)0x7fff001fef9b = t413;
    *(uint8_t*)0x7fff001fef9a = t414;
    *(uint8_t*)0x7fff001fef99 = t415;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t416;
    *(uint8_t*)0x7fff001fefb6 = t417;
    *(uint8_t*)0x7fff001fefb5 = t418;
    *(uint8_t*)0x7fff001fefb4 = t419;
    *(uint8_t*)0x7fff001fefb3 = t420;
    *(uint8_t*)0x7fff001fefb2 = t421;
    *(uint8_t*)0x7fff001fefb1 = t422;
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

    // 0x14042dded: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f16eb1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f16ebf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141f16ed1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141f16ee3: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x141f16ef8: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x14113f746: push rbp
    *(uint8_t*)0x7fff001fee37 = t395;
    *(uint8_t*)0x7fff001fee36 = t396;
    *(uint8_t*)0x7fff001fee35 = t397;
    *(uint8_t*)0x7fff001fee34 = t398;
    *(uint8_t*)0x7fff001fee33 = t399;
    *(uint8_t*)0x7fff001fee32 = t400;
    *(uint8_t*)0x7fff001fee31 = t401;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14113f77a: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1add6aec7017f61;

    // 0x14113f780: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2861;

    // 0x14113f794: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1add6aec7017f62;

    // 0x14113f7a3: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v2893;

    // 0x14113f7d4: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xe53f9c4b7715e5a3;

    // 0x14113f7db: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2954;

    // 0x14113f7ef: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xe53f9c4b7715e5a4;

    // 0x14113f804: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2990;

    // 0x14113f82f: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2988;

    // 0x14113f83c: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3072;

    // 0x14113f8ba: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3199;

    // 0x14113f9b9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7d9f52551946899a;

    // 0x14113fa84: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t423;
    *(uint8_t*)0x7fff001feda6 = t424;
    *(uint8_t*)0x7fff001feda5 = t425;
    *(uint8_t*)0x7fff001feda4 = t426;
    *(uint8_t*)0x7fff001feda3 = t427;
    *(uint8_t*)0x7fff001feda2 = t428;
    *(uint8_t*)0x7fff001feda1 = t429;
    *(uint64_t*)0x7fff001feda0 = v3539;

    // 0x14113fac0: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3809;

    // 0x14113fae7: and ecx, r10d
    *(bytes<0>*)<sym> = t430;

    // 0x14113faed: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t431;
    *(uint8_t*)0x7fff001fedde = t432;
    *(uint8_t*)0x7fff001feddd = t433;
    *(uint8_t*)0x7fff001feddc = t434;
    *(uint8_t*)0x7fff001feddb = t435;
    *(uint8_t*)0x7fff001fedda = t436;
    *(uint8_t*)0x7fff001fedd9 = t437;
    *(uint64_t*)0x7fff001fedd8 = v3861;

    // 0x14113fb44: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x49;
    *(uint8_t*)0x7fff001fedee = 0x17;
    *(uint8_t*)0x7fff001feded = 0x5f;
    *(uint8_t*)0x7fff001fedec = 0x63;
    *(uint8_t*)0x7fff001fedeb = 0x4;
    *(uint8_t*)0x7fff001fedea = 0xc2;
    *(uint8_t*)0x7fff001fede9 = 0xd;
    *(uint64_t*)0x7fff001fede8 = v3109;

    // 0x14113fb72: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4030;

    // 0x14113fb7a: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4043;

    // 0x14113fb8b: mov ebx, eax
    *(bytes<0>*)<sym> = t438;

    // 0x14113fb8d: and ebx, edx
    *(bytes<0>*)<sym> = t439;

    // 0x14113fb8f: lea edi, [rcx + rax]
    *(bytes<0>*)<sym> = t440;

    // 0x14113fb92: and edi, edx
    *(bytes<0>*)<sym> = t441;

    // 0x14113fb9e: mov r10d, r9d
    *(bytes<0>*)<sym> = t442;

    // 0x14113fba1: and r10d, edx
    *(bytes<0>*)<sym> = t443;

    // 0x14113fbad: cmp ebx, edi
    *(bytes<0>*)<sym> = t444;

    // 0x14113fbb3: add eax, esi
    *(bytes<0>*)<sym> = t445;

    // 0x14113fbb5: add r9d, eax
    *(bytes<0>*)<sym> = t446;

    // 0x14113fbc2: and r11d, edx
    *(bytes<0>*)<sym> = t447;

    // 0x14113fbc8: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t448;
    *(uint8_t*)0x7fff001fed6e = t449;
    *(uint8_t*)0x7fff001fed6d = t450;
    *(uint8_t*)0x7fff001fed6c = t451;
    *(uint8_t*)0x7fff001fed6b = t452;
    *(uint8_t*)0x7fff001fed6a = t453;
    *(uint8_t*)0x7fff001fed69 = t454;
    *(uint64_t*)0x7fff001fed68 = v4086;

    // 0x14113fbd3: mov r9d, r15d
    *(bytes<0>*)<sym> = t455;

    // 0x14113fbd6: and r9d, edx
    *(bytes<0>*)<sym> = t456;

    // 0x14113fbd9: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x14113fbe6: cmp r10d, r11d
    *(bytes<0>*)<sym> = t457;

    // 0x14113fbef: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t458;

    // 0x14113fbf8: mov r11d, r10d
    *(bytes<0>*)<sym> = t459;

    // 0x14113fbfb: and r11d, esi
    *(bytes<0>*)<sym> = t460;

    // 0x14113fbfe: or r11d, ebx
    *(bytes<0>*)<sym> = t461;

    // 0x14113fc01: add r11d, r12d
    *(bytes<0>*)<sym> = t462;

    // 0x14113fc11: add r15d, r11d
    *(bytes<0>*)<sym> = t463;

    // 0x14113fc14: and edx, r15d
    *(bytes<0>*)<sym> = t464;

    // 0x14113fc29: xor edi, ecx
    *(bytes<0>*)<sym> = t465;

    // 0x14113fc2b: cmp r9d, edx
    *(bytes<0>*)<sym> = t466;

    // 0x14113fc37: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t467;

    // 0x14113fc48: movzx ecx, dl
    *(bytes<0>*)<sym> = t468;
    *(bytes<0>*)<sym> = t469;

    // 0x14113fcb2: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t470;
    *(uint8_t*)0x7fff001fed76 = t471;
    *(uint8_t*)0x7fff001fed75 = t472;
    *(uint8_t*)0x7fff001fed74 = t473;
    *(uint8_t*)0x7fff001fed73 = t474;
    *(uint8_t*)0x7fff001fed72 = t475;
    *(uint8_t*)0x7fff001fed71 = t476;
    *(uint64_t*)0x7fff001fed70 = v4527;

    // 0x14113fcd4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t477;
    *(uint8_t*)0x7fff001fee0e = t478;
    *(uint8_t*)0x7fff001fee0d = t479;
    *(uint8_t*)0x7fff001fee0c = t480;
    *(uint8_t*)0x7fff001fee0b = t481;
    *(uint8_t*)0x7fff001fee0a = t482;
    *(uint8_t*)0x7fff001fee09 = t483;
    *(uint64_t*)0x7fff001fee08 = v4561;

    // 0x14113fd4b: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t484;
    *(uint8_t*)0x7fff001fee2e = t485;
    *(uint8_t*)0x7fff001fee2d = t486;
    *(uint8_t*)0x7fff001fee2c = t487;
    *(uint8_t*)0x7fff001fee2b = t488;
    *(uint8_t*)0x7fff001fee2a = t489;
    *(uint8_t*)0x7fff001fee29 = t490;
    *(uint64_t*)0x7fff001fee28 = v4582;

    // 0x14113fe0f: cmp r15, rcx
    *(bytes<0>*)<sym> = t491;

    // 0x14113fe3e: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0xdb;
    *(uint8_t*)0x7fff001fee16 = 0xe3;
    *(uint8_t*)0x7fff001fee15 = 0xaa;
    *(uint8_t*)0x7fff001fee14 = 0x42;
    *(uint8_t*)0x7fff001fee13 = 0x69;
    *(uint8_t*)0x7fff001fee12 = 0x5;
    *(uint8_t*)0x7fff001fee11 = 0x87;
    *(uint64_t*)0x7fff001fee10 = v4988;

    // 0x14113fe4a: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t492;
    *(uint8_t*)0x7fff001fedc6 = t493;
    *(uint8_t*)0x7fff001fedc5 = t494;
    *(uint8_t*)0x7fff001fedc4 = t495;
    *(uint8_t*)0x7fff001fedc3 = t496;
    *(uint8_t*)0x7fff001fedc2 = t497;
    *(uint8_t*)0x7fff001fedc1 = t498;
    *(uint64_t*)0x7fff001fedc0 = v5003;

    // 0x14113fe55: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t499;
    *(uint8_t*)0x7fff001fed96 = t500;
    *(uint8_t*)0x7fff001fed95 = t501;
    *(uint8_t*)0x7fff001fed94 = t502;
    *(uint8_t*)0x7fff001fed93 = t503;
    *(uint8_t*)0x7fff001fed92 = t504;
    *(uint8_t*)0x7fff001fed91 = t505;
    *(uint64_t*)0x7fff001fed90 = v5016;

    // 0x14113fe63: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t506;
    *(uint8_t*)0x7fff001fed8e = t507;
    *(uint8_t*)0x7fff001fed8d = t508;
    *(uint8_t*)0x7fff001fed8c = t509;
    *(uint8_t*)0x7fff001fed8b = t510;
    *(uint8_t*)0x7fff001fed8a = t511;
    *(uint8_t*)0x7fff001fed89 = t512;
    *(uint64_t*)0x7fff001fed88 = v5029;

    // 0x14113fe71: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t513;
    *(uint8_t*)0x7fff001fed7e = t514;
    *(uint8_t*)0x7fff001fed7d = t515;
    *(uint8_t*)0x7fff001fed7c = t516;
    *(uint8_t*)0x7fff001fed7b = t517;
    *(uint8_t*)0x7fff001fed7a = t518;
    *(uint8_t*)0x7fff001fed79 = t519;
    *(uint64_t*)0x7fff001fed78 = v5042;

    // 0x14113fe7f: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x88;
    *(uint8_t*)0x7fff001fed9e = 0xb8;
    *(uint8_t*)0x7fff001fed9d = 0x6a;
    *(uint8_t*)0x7fff001fed9c = 0x5b;
    *(uint8_t*)0x7fff001fed9b = 0xae;
    *(uint8_t*)0x7fff001fed9a = 0xe2;
    *(uint8_t*)0x7fff001fed99 = 0x7e;
    *(uint64_t*)0x7fff001fed98 = v5055;

    // 0x14113fe8d: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x5f;
    *(uint8_t*)0x7fff001fed86 = 0xdc;
    *(uint8_t*)0x7fff001fed85 = 0xb1;
    *(uint8_t*)0x7fff001fed84 = 0x58;
    *(uint8_t*)0x7fff001fed83 = 0x64;
    *(uint8_t*)0x7fff001fed82 = 0xf5;
    *(uint8_t*)0x7fff001fed81 = 0xb6;
    *(uint64_t*)0x7fff001fed80 = v5068;

    // 0x14113fead: mov qword ptr [rcx + r11], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xc;
    *(uint64_t*)0x7fff001ff008 = v5087;

    // 0x14113fec8: cmp rax, rcx
    *(bytes<0>*)<sym> = t520;

    // 0x14113ff07: cmp rbx, rcx
    *(bytes<0>*)<sym> = t521;

    // 0x14113ff17: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5216;

    // 0x14113ff31: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xd9d8b221180e4b64;

    // 0x14113ff96: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t522;
    *(uint8_t*)0x7fff001fee26 = t523;
    *(uint8_t*)0x7fff001fee25 = t524;
    *(uint8_t*)0x7fff001fee24 = t525;
    *(uint8_t*)0x7fff001fee23 = t526;
    *(uint8_t*)0x7fff001fee22 = t527;
    *(uint8_t*)0x7fff001fee21 = t528;
    *(uint64_t*)0x7fff001fee20 = v5373;

    // 0x14113ff9f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5394;

    // 0x14113ffaf: mov r8d, r12d
    *(bytes<0>*)<sym> = t529;

    // 0x14113ffb2: and r8d, esi
    *(bytes<0>*)<sym> = t530;

    // 0x14113ffb5: mov eax, r12d
    *(bytes<0>*)<sym> = t529;

    // 0x14113ffb8: and eax, 0x3b1936
    *(bytes<0>*)<sym> = t531;

    // 0x14113ffbd: add eax, eax
    *(bytes<0>*)<sym> = t532;

    // 0x14113ffbf: lea r10d, [r12 - 0x44e6ca]
    *(bytes<0>*)<sym> = t533;

    // 0x14113ffc7: and r10d, esi
    *(bytes<0>*)<sym> = t534;

    // 0x14113ffca: neg eax
    *(bytes<0>*)<sym> = t535;

    // 0x14113ffcc: add eax, r12d
    *(bytes<0>*)<sym> = t536;

    // 0x14113ffcf: add eax, 0xffbb1936
    *(bytes<0>*)<sym> = t537;

    // 0x14113ffd4: and eax, esi
    *(bytes<0>*)<sym> = t538;

    // 0x14113ffdd: mov edx, ecx
    *(bytes<0>*)<sym> = t539;

    // 0x14113ffdf: and edx, esi
    *(bytes<0>*)<sym> = t540;

    // 0x14113ffe8: and edi, 0xff9bd8cd
    *(bytes<0>*)<sym> = t541;

    // 0x14113fff0: cmp eax, r10d
    *(bytes<0>*)<sym> = t542;

    // 0x14113fff6: cmp r10d, r8d
    *(bytes<0>*)<sym> = t543;

    // 0x14113fff9: adc ecx, 0xffcdec66
    *(bytes<0>*)<sym> = t544;

    // 0x141140002: sub r8d, edi
    *(bytes<0>*)<sym> = t545;

    // 0x141140005: sub r8d, ebx
    *(bytes<0>*)<sym> = t546;

    // 0x141140012: and r10d, esi
    *(bytes<0>*)<sym> = t547;

    // 0x141140015: and ecx, esi
    *(bytes<0>*)<sym> = t548;

    // 0x141140025: and r8d, 0x5815
    *(bytes<0>*)<sym> = t549;

    // 0x14114002f: cmp r10d, ecx
    *(bytes<0>*)<sym> = t550;

    // 0x141140036: add edi, ebx
    *(bytes<0>*)<sym> = t551;

    // 0x141140038: neg edi
    *(bytes<0>*)<sym> = t552;

    // 0x14114003d: test edi, 0xffffff
    *(bytes<0>*)<sym> = t553;

    // 0x141140047: and r10d, ebx
    *(bytes<0>*)<sym> = t554;

    // 0x14114004a: or r10d, r14d
    *(bytes<0>*)<sym> = t555;

    // 0x14114004d: add r10d, r8d
    *(bytes<0>*)<sym> = t556;

    // 0x141140050: cmp ecx, edx
    *(bytes<0>*)<sym> = t557;

    // 0x141140056: sub esi, r10d
    *(bytes<0>*)<sym> = t558;

    // 0x141140066: add esi, 0x2c0a
    *(bytes<0>*)<sym> = t559;

    // 0x141140073: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t560;
    *(uint8_t*)0x7fff001fedae = t561;
    *(uint8_t*)0x7fff001fedad = t562;
    *(uint8_t*)0x7fff001fedac = t563;
    *(uint8_t*)0x7fff001fedab = t564;
    *(uint8_t*)0x7fff001fedaa = t565;
    *(uint8_t*)0x7fff001feda9 = t566;
    *(uint64_t*)0x7fff001feda8 = v5768;

    // 0x14114009c: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0xf2;
    *(uint8_t*)0x7fff001fedce = 0xf;
    *(uint8_t*)0x7fff001fedcd = 0xf5;
    *(uint8_t*)0x7fff001fedcc = 0x20;
    *(uint8_t*)0x7fff001fedcb = 0x77;
    *(uint8_t*)0x7fff001fedca = 0xd4;
    *(uint8_t*)0x7fff001fedc9 = 0x23;
    *(uint64_t*)0x7fff001fedc8 = v5808;

    // 0x1411400ad: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x1f;
    *(uint8_t*)0x7fff001fedbe = 0xb8;
    *(uint8_t*)0x7fff001fedbd = 0x1;
    *(uint8_t*)0x7fff001fedbc = 0xf7;
    *(uint8_t*)0x7fff001fedbb = 0x35;
    *(uint8_t*)0x7fff001fedba = 0x28;
    *(uint8_t*)0x7fff001fedb9 = 0xaf;
    *(uint64_t*)0x7fff001fedb8 = v5828;

    // 0x1411400d9: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5289;

    // 0x1411400e3: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5930;

    // 0x1411400e7: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5371;

    // 0x14114019a: mov eax, r12d
    *(bytes<0>*)<sym> = t529;

    // 0x14114019d: and eax, 0x286c448
    *(bytes<0>*)<sym> = t567;

    // 0x1411401a2: add eax, eax
    *(bytes<0>*)<sym> = t568;

    // 0x1411401a9: lea r14d, [r12 + rcx]
    *(bytes<0>*)<sym> = t569;

    // 0x1411401b2: and r14d, edx
    *(bytes<0>*)<sym> = t570;

    // 0x1411401b5: neg eax
    *(bytes<0>*)<sym> = t571;

    // 0x1411401b7: lea r8d, [r12 + rax]
    *(bytes<0>*)<sym> = t572;

    // 0x1411401bb: add r8d, 0x686c448
    *(bytes<0>*)<sym> = t573;

    // 0x1411401c2: and r8d, edx
    *(bytes<0>*)<sym> = t574;

    // 0x1411401d3: and r11d, 0x77b7cf
    *(bytes<0>*)<sym> = t575;

    // 0x1411401dc: cmp r14d, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x1411401e4: cmp r8d, r14d
    *(bytes<0>*)<sym> = t577;

    // 0x1411401ea: add r9d, eax
    *(bytes<0>*)<sym> = t578;

    // 0x1411401f2: lea r14d, [r9 + rcx]
    *(bytes<0>*)<sym> = t579;

    // 0x1411401ff: and ecx, edx
    *(bytes<0>*)<sym> = t580;

    // 0x141140201: sub r14d, r11d
    *(bytes<0>*)<sym> = t581;

    // 0x141140204: sub r14d, ebx
    *(bytes<0>*)<sym> = t582;

    // 0x141140207: and edx, r14d
    *(bytes<0>*)<sym> = t583;

    // 0x14114021f: and r14d, 0x107
    *(bytes<0>*)<sym> = t584;

    // 0x141140229: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = t585;

    // 0x141140234: and r13d, eax
    *(bytes<0>*)<sym> = t586;

    // 0x141140239: cmp ecx, r10d
    *(bytes<0>*)<sym> = t587;

    // 0x14114023f: or eax, r13d
    *(bytes<0>*)<sym> = t588;

    // 0x141140245: cmp edx, ecx
    *(bytes<0>*)<sym> = t589;

    // 0x14114024f: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = t590;
    *(uint8_t*)0x7fff001fee46 = t591;
    *(uint8_t*)0x7fff001fee45 = t592;
    *(uint8_t*)0x7fff001fee44 = t593;
    *(uint8_t*)0x7fff001fee43 = t594;
    *(uint8_t*)0x7fff001fee42 = t595;
    *(uint8_t*)0x7fff001fee41 = t596;
    *(uint64_t*)0x7fff001fee40 = v6465;

    // 0x141140253: mov qword ptr [r13 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t597;
    *(uint8_t*)0x7fff001fee4e = t598;
    *(uint8_t*)0x7fff001fee4d = t599;
    *(uint8_t*)0x7fff001fee4c = t600;
    *(uint8_t*)0x7fff001fee4b = t601;
    *(uint8_t*)0x7fff001fee4a = t602;
    *(uint8_t*)0x7fff001fee49 = t603;
    *(uint64_t*)0x7fff001fee48 = v5988;

    // 0x141140257: mov qword ptr [r13 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t604;
    *(uint8_t*)0x7fff001fee76 = t605;
    *(uint8_t*)0x7fff001fee75 = t606;
    *(uint8_t*)0x7fff001fee74 = t607;
    *(uint8_t*)0x7fff001fee73 = t608;
    *(uint8_t*)0x7fff001fee72 = t609;
    *(uint8_t*)0x7fff001fee71 = t610;
    *(uint64_t*)0x7fff001fee70 = v6175;

    // 0x141140261: add r11d, ebx
    *(bytes<0>*)<sym> = t611;

    // 0x141140267: and ecx, ebx
    *(bytes<0>*)<sym> = t612;

    // 0x141140269: or ecx, r9d
    *(bytes<0>*)<sym> = t613;

    // 0x14114026c: add ecx, r14d
    *(bytes<0>*)<sym> = t614;

    // 0x14114026f: add eax, r15d
    *(bytes<0>*)<sym> = t615;

    // 0x141140272: sub eax, ecx
    *(bytes<0>*)<sym> = t616;

    // 0x141140281: add eax, 0x283
    *(bytes<0>*)<sym> = t617;

    // 0x1411402b7: mov qword ptr [r13 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t618;
    *(uint8_t*)0x7fff001feece = t619;
    *(uint8_t*)0x7fff001feecd = t620;
    *(uint8_t*)0x7fff001feecc = t621;
    *(uint8_t*)0x7fff001feecb = t622;
    *(uint8_t*)0x7fff001feeca = t623;
    *(uint8_t*)0x7fff001feec9 = t624;
    *(uint64_t*)0x7fff001feec8 = v6645;

    // 0x14114037c: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t625;
    *(uint8_t*)0x7fff001fef36 = t626;
    *(uint8_t*)0x7fff001fef35 = t627;
    *(uint8_t*)0x7fff001fef34 = t628;
    *(uint8_t*)0x7fff001fef33 = t629;
    *(uint8_t*)0x7fff001fef32 = t630;
    *(uint8_t*)0x7fff001fef31 = t631;
    *(uint64_t*)0x7fff001fef30 = v6890;

    // 0x1411403da: mov qword ptr [r13 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t632;
    *(uint8_t*)0x7fff001fef66 = t633;
    *(uint8_t*)0x7fff001fef65 = t634;
    *(uint8_t*)0x7fff001fef64 = t635;
    *(uint8_t*)0x7fff001fef63 = t636;
    *(uint8_t*)0x7fff001fef62 = t637;
    *(uint8_t*)0x7fff001fef61 = t638;
    *(uint64_t*)0x7fff001fef60 = v6995;

    // 0x141140409: mov qword ptr [r13 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t639;
    *(uint8_t*)0x7fff001fef96 = t640;
    *(uint8_t*)0x7fff001fef95 = t641;
    *(uint8_t*)0x7fff001fef94 = t642;
    *(uint8_t*)0x7fff001fef93 = t643;
    *(uint8_t*)0x7fff001fef92 = t644;
    *(uint8_t*)0x7fff001fef91 = t645;
    *(uint64_t*)0x7fff001fef90 = v7053;

    // 0x141140482: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0xff;
    *(uint8_t*)0x7fff001fee2e = 0xff;
    *(uint8_t*)0x7fff001fee2d = 0xff;
    *(uint8_t*)0x7fff001fee2c = 0xfe;
    *(uint8_t*)0x7fff001fee2b = 0xbf;
    *(uint8_t*)0x7fff001fee2a = 0xff;
    *(uint8_t*)0x7fff001fee29 = 0xc2;
    *(uint64_t*)0x7fff001fee28 = v7214;

    // 0x1411404f1: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t646;
    *(uint8_t*)0x7fff001fedfe = t647;
    *(uint8_t*)0x7fff001fedfd = t648;
    *(uint8_t*)0x7fff001fedfc = t649;
    *(uint8_t*)0x7fff001fedfb = t650;
    *(uint8_t*)0x7fff001fedfa = t651;
    *(uint8_t*)0x7fff001fedf9 = t652;
    *(uint64_t*)0x7fff001fedf8 = v7317;

    // 0x141140530: mov qword ptr [r10 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t653;
    *(uint8_t*)0x7fff001fefb6 = t654;
    *(uint8_t*)0x7fff001fefb5 = t655;
    *(uint8_t*)0x7fff001fefb4 = t656;
    *(uint8_t*)0x7fff001fefb3 = t657;
    *(uint8_t*)0x7fff001fefb2 = t658;
    *(uint8_t*)0x7fff001fefb1 = t659;
    *(uint64_t*)0x7fff001fefb0 = v7406;

    // 0x14114057f: mov qword ptr [r10 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v7515;

    // 0x1411405b5: mov qword ptr [r10 + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v7578;

    // 0x1411405c6: mov qword ptr [r10 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v7597;

    // 0x1411405da: mov qword ptr [r10 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v7612;

    // 0x1403ebaa1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xba;
    *(uint64_t*)0x7fff001fee38 = 0x1403ebaa6;

    // 0x1403ebaae: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xba;
    *(uint64_t*)0x7fff001feff8 = 0x1403ebab2;

    // 0x1401b0cb6: push r14
    *(uint8_t*)0x7fff001feff7 = t660;
    *(uint8_t*)0x7fff001feff6 = t661;
    *(uint8_t*)0x7fff001feff5 = t662;
    *(uint8_t*)0x7fff001feff4 = t663;
    *(uint8_t*)0x7fff001feff3 = t664;
    *(uint8_t*)0x7fff001feff2 = t665;
    *(uint8_t*)0x7fff001feff1 = t666;
    *(uint64_t*)0x7fff001feff0 = v7783;

    // 0x1401b0cb8: push rsi
    *(uint8_t*)0x7fff001fefef = t667;
    *(uint8_t*)0x7fff001fefee = t668;
    *(uint8_t*)0x7fff001fefed = t669;
    *(uint8_t*)0x7fff001fefec = t670;
    *(uint8_t*)0x7fff001fefeb = t671;
    *(uint8_t*)0x7fff001fefea = t672;
    *(uint8_t*)0x7fff001fefe9 = t673;
    *(uint64_t*)0x7fff001fefe8 = v7791;

    // 0x1401b0cb9: push rdi
    *(uint8_t*)0x7fff001fefe7 = t674;
    *(uint8_t*)0x7fff001fefe6 = t675;
    *(uint8_t*)0x7fff001fefe5 = t676;
    *(uint8_t*)0x7fff001fefe4 = t677;
    *(uint8_t*)0x7fff001fefe3 = t678;
    *(uint8_t*)0x7fff001fefe2 = t679;
    *(uint8_t*)0x7fff001fefe1 = t680;
    *(uint64_t*)0x7fff001fefe0 = v7823;

    // 0x1401b0cba: push rbx
    *(uint8_t*)0x7fff001fefdf = t681;
    *(uint8_t*)0x7fff001fefde = t682;
    *(uint8_t*)0x7fff001fefdd = t683;
    *(uint8_t*)0x7fff001fefdc = t684;
    *(uint8_t*)0x7fff001fefdb = t685;
    *(uint8_t*)0x7fff001fefda = t686;
    *(uint8_t*)0x7fff001fefd9 = t687;
    *(uint64_t*)0x7fff001fefd8 = v7821;

    // 0x1401b0d47: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1b;
    *(uint8_t*)0x7fff001fefa9 = 0xd;
    *(uint64_t*)0x7fff001fefa8 = 0x1401b0d4a;

    // 0xe86dda219583d8a4: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t688;
    *(uint8_t*)0xc87b72311cd4e076 = t688;

    // 0xe86dda219583d8a6: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t689;
    *(uint8_t*)0xc87b72311cd4e076 = t689;

    // 0xe86dda219583d8a8: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t690;
    *(uint8_t*)0xc87b72311cd4e076 = t690;

    // 0xe86dda219583d8aa: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t691;
    *(uint8_t*)0xc87b72311cd4e076 = t691;

    // 0xe86dda219583d8ac: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t692;
    *(uint8_t*)0xc87b72311cd4e076 = t692;

    // 0xe86dda219583d8ae: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t693;
    *(uint8_t*)0xc87b72311cd4e076 = t693;

    // 0xe86dda219583d8b0: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t694;
    *(uint8_t*)0xc87b72311cd4e076 = t694;

    // 0xe86dda219583d8b2: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t695;
    *(uint8_t*)0xc87b72311cd4e076 = t695;

    // 0xe86dda219583d8b4: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t696;
    *(uint8_t*)0xc87b72311cd4e076 = t696;

    // 0xe86dda219583d8b6: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t697;
    *(uint8_t*)0xc87b72311cd4e076 = t697;

    // 0xe86dda219583d8b8: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t698;
    *(uint8_t*)0xc87b72311cd4e076 = t698;

    // 0xe86dda219583d8ba: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t699;
    *(uint8_t*)0xc87b72311cd4e076 = t699;

    // 0xe86dda219583d8bc: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t700;
    *(uint8_t*)0xc87b72311cd4e076 = t700;

    // 0xe86dda219583d8be: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t701;
    *(uint8_t*)0xc87b72311cd4e076 = t701;

    // 0xe86dda219583d8c0: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t702;
    *(uint8_t*)0xc87b72311cd4e076 = t702;

    // 0xe86dda219583d8c2: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t703;
    *(uint8_t*)0xc87b72311cd4e076 = t703;

    // 0xe86dda219583d8c4: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t704;
    *(uint8_t*)0xc87b72311cd4e076 = t704;

    // 0xe86dda219583d8c6: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t705;
    *(uint8_t*)0xc87b72311cd4e076 = t705;

    // 0xe86dda219583d8c8: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t706;
    *(uint8_t*)0xc87b72311cd4e076 = t706;

    // 0xe86dda219583d8ca: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t707;
    *(uint8_t*)0xc87b72311cd4e076 = t707;

    // 0xe86dda219583d8cc: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t708;
    *(uint8_t*)0xc87b72311cd4e076 = t708;

    // 0xe86dda219583d8ce: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t709;
    *(uint8_t*)0xc87b72311cd4e076 = t709;

    // 0xe86dda219583d8d0: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t710;
    *(uint8_t*)0xc87b72311cd4e076 = t710;

    // 0xe86dda219583d8d2: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t711;
    *(uint8_t*)0xc87b72311cd4e076 = t711;

    // 0xe86dda219583d8d4: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t712;
    *(uint8_t*)0xc87b72311cd4e076 = t712;

    // 0xe86dda219583d8d6: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t713;
    *(uint8_t*)0xc87b72311cd4e076 = t713;

    // 0xe86dda219583d8d8: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t714;
    *(uint8_t*)0xc87b72311cd4e076 = t714;

    // 0xe86dda219583d8da: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t715;
    *(uint8_t*)0xc87b72311cd4e076 = t715;

    // 0xe86dda219583d8dc: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t716;
    *(uint8_t*)0xc87b72311cd4e076 = t716;

    // 0xe86dda219583d8de: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t717;
    *(uint8_t*)0xc87b72311cd4e076 = t717;

    // 0xe86dda219583d8e0: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t718;
    *(uint8_t*)0xc87b72311cd4e076 = t718;

    // 0xe86dda219583d8e2: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t719;
    *(uint8_t*)0xc87b72311cd4e076 = t719;

    // 0xe86dda219583d8e4: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t720;
    *(uint8_t*)0xc87b72311cd4e076 = t720;

    // 0xe86dda219583d8e6: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t721;
    *(uint8_t*)0xc87b72311cd4e076 = t721;

    // 0xe86dda219583d8e8: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t722;
    *(uint8_t*)0xc87b72311cd4e076 = t722;

    // 0xe86dda219583d8ea: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t723;
    *(uint8_t*)0xc87b72311cd4e076 = t723;

    // 0xe86dda219583d8ec: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t724;
    *(uint8_t*)0xc87b72311cd4e076 = t724;

    // 0xe86dda219583d8ee: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t725;
    *(uint8_t*)0xc87b72311cd4e076 = t725;

    // 0xe86dda219583d8f0: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t726;
    *(uint8_t*)0xc87b72311cd4e076 = t726;

    // 0xe86dda219583d8f2: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t727;
    *(uint8_t*)0xc87b72311cd4e076 = t727;

    // 0xe86dda219583d8f4: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t728;
    *(uint8_t*)0xc87b72311cd4e076 = t728;

    // 0xe86dda219583d8f6: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t729;
    *(uint8_t*)0xc87b72311cd4e076 = t729;

    // 0xe86dda219583d8f8: add byte ptr [rax], al
    *(uint8_t*)0xc87b72311cd4e076 = t730;
    *(uint8_t*)0xc87b72311cd4e076 = t730;
```
