# Devirtualized pseudocode — chain bdll_1804070da

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1804070da` |
| seed | `0x8ed20ca8c1bab4e2` |
| insns_emulated | `4000` |
| expected_insns | `827` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1a749c4e30461a25` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2027 |
| raw mem_writes | 5926 |
| stmts after lifting | 4597 |
| constant-only writes before fold | 2092 |
| constant-only writes after fold  | 2092 |
| byte-stores coalesced | 233 |
| stmts killed by DCE | 1576 |
| CSE duplicate RHS avoided | 218 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.32 |

## Final register state (meta.final_regs)

```
   rax = 0x1a749c4e30460cb9
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1a749c4e30461a27
```

## CSE common sub-expressions

```
    t1 = (v3851 ^ v3849)
    t2 = (v3853 * v3849)
    t3 = (v3864 >> 0x3c)
    t4 = (v3873 >> 0x20)
    t5 = (v3875 >> (zext<64>(extract<7:0>(v3866)) & 0x3f))
    t6 = (v3882 ^ v3860)
    t7 = (v3897 * v3849)
    t8 = (v3910 ^ v3908)
    t9 = (v3912 * v3908)
   t10 = (v3923 >> 0x3c)
   t11 = (v3932 >> 0x20)
   t12 = (v3934 >> (zext<64>(extract<7:0>(v3925)) & 0x3f))
   t13 = (v3941 ^ v3919)
   t14 = (v3948 * v3908)
   t15 = (v3955 ^ v3904)
   t16 = (v3966 ^ v3959)
   t17 = (v3977 ^ v3975)
   t18 = (v3979 * v3975)
   t19 = (v3990 >> 0x3c)
   t20 = (v3999 >> 0x20)
   t21 = (v4001 >> (zext<64>(extract<7:0>(v3992)) & 0x3f))
   t22 = (v4008 ^ v3986)
   t23 = (v4015 * v3975)
   t24 = (v4022 ^ v3904)
   t25 = (v4033 ^ v4026)
   t26 = (v4035 | v3968)
   t27 = concat(extract<63:8>(v4026), ((v4083 == 1) ? 0x1 : 0x0))
   t28 = (v4089 ^ v4087)
   t29 = (v4091 * v4087)
   t30 = (v4102 >> 0x3c)
   t31 = (v4111 >> 0x20)
   t32 = (v4113 >> (zext<64>(extract<7:0>(v4104)) & 0x3f))
   t33 = (v4120 ^ v4098)
   t34 = (v4127 * v4087)
   t35 = concat(0x0, (0x1 & ((v4083 == 1) ? 0x1 : 0x0)))
   t36 = (v4134 ^ v3904)
   t37 = concat(0x0, ((v4167 == 1) ? 0x1 : 0x0))
   t38 = (v3847 ^ v4173)
   t39 = (v4175 * v4173)
   t40 = (v4186 >> 0x3c)
   t41 = (v4195 >> 0x20)
   t42 = (v4197 >> (zext<64>(extract<7:0>(v4188)) & 0x3f))
   t43 = zext<?>(v4212)
   t44 = zext<?>(v4215)
   t45 = (v4204 ^ v4182)
   t46 = (v4234 * v4173)
   t47 = (v4241 ^ v3904)
   t48 = (v4265 - v4074)
   t49 = (v4281 + v4273)
   t50 = (v4283 * v4216)
   t51 = concat(extract<63:8>(v4216), 0x0)
   t52 = (v4313 ^ v4311)
   t53 = (v4315 * v4311)
   t54 = (v4326 >> 0x3c)
   t55 = (v4335 >> 0x20)
   t56 = (v4337 >> (zext<64>(extract<7:0>(v4328)) & 0x3f))
   t57 = (v4074 + v4291)
   t58 = (v4353 - v4351)
   t59 = (v4344 ^ v4322)
   t60 = (v4371 * v4311)
   t61 = (v4384 ^ v4382)
   t62 = (v4386 * v4382)
   t63 = (v4397 >> 0x3c)
   t64 = (v4406 >> 0x20)
   t65 = (v4408 >> (zext<64>(extract<7:0>(v4399)) & 0x3f))
   t66 = (v4415 ^ v4393)
   t67 = (v4422 * v4382)
   t68 = (v4429 ^ v4378)
   t69 = (v4442 ^ v4440)
   t70 = (v4444 * v4440)
   t71 = (v4455 >> 0x3c)
   t72 = (v4464 >> 0x20)
   t73 = (v4466 >> (zext<64>(extract<7:0>(v4457)) & 0x3f))
   t74 = (v4480 ^ v4433)
   t75 = (v4473 ^ v4451)
   t76 = (v4489 * v4440)
   t77 = (v4496 ^ v4378)
   t78 = (v4507 ^ v4500)
   t79 = (v4509 | v4482)
   t80 = concat(extract<63:8>(v4531), ((v4536 == 1) ? 0x1 : 0x0))
   t81 = (v4542 ^ v4540)
   t82 = (v4544 * v4540)
   t83 = (v4555 >> 0x3c)
   t84 = (v4564 >> 0x20)
   t85 = (v4566 >> (zext<64>(extract<7:0>(v4557)) & 0x3f))
   t86 = (v4573 ^ v4551)
   t87 = (v4580 * v4540)
   t88 = concat(extract<63:8>(v4531), 0x0)
   t89 = (v4587 ^ v4378)
   t90 = concat(0x0, ((v4620 == 1) ? 0x1 : 0x0))
   t91 = (v4309 ^ v4641)
   t92 = (v4643 * v4641)
   t93 = (v4654 >> 0x3c)
   t94 = (v4663 >> 0x20)
   t95 = (v4665 >> (zext<64>(extract<7:0>(v4656)) & 0x3f))
   t96 = (v4672 ^ v4650)
   t97 = (v4688 * v4641)
   t98 = (v4695 ^ v4378)
   t99 = (v4706 - v4074)
  t100 = (v4714 - v4291)
  t101 = (v4738 + v4730)
  t102 = (v4763 + v4351)
  t103 = (v4787 + v4779)
  t104 = -(v4830)
  t105 = (v4844 - v4840)
  t106 = (v4852 * v4216)
  t107 = (v4860 + v4840)
  t108 = (v4830 + v4864)
  t109 = -(v4864)
  t110 = (v5099 + v5091)
  t111 = (v5109 + v4809)
  t112 = (v5487 | v4216)
  t113 = (v5461 * v5509)
  t114 = (v5479 + v5527)
  t115 = zext<?>(v5590)
  t116 = zext<?>(v5593)
  t117 = zext<?>(v5601)
  t118 = zext<?>(v5610)
  t119 = zext<?>(v5615)
  t120 = (v5624 >> 0x1a)
  t121 = zext<?>(v5642)
  t122 = (v5561 ^ v5588)
  t123 = (v5668 - v5650)
  t124 = zext<?>(v5697)
  t125 = zext<?>(v5702)
  t126 = zext<?>(v5710)
  t127 = zext<?>(v5718)
  t128 = (v5726 >> 0x1b)
  t129 = zext<?>(v5744)
  t130 = zext<?>(v5747)
  t131 = concat(0x0, (((~(v5764) & ~(v5768)) == 1) ? 0x1 : 0x0))
  t132 = concat(0x0, (((~(v5781) & ~(v5785)) == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v5789)
  t134 = zext<?>(v5800)
  t135 = zext<?>(v5809)
  t136 = (v5810 << 0x1b)
  t137 = (v5719 | v5820)
  t138 = (v5588 >> 0x35)
  t139 = zext<?>(v5852)
  t140 = zext<?>(v5862)
  t141 = zext<?>(v5870)
  t142 = (v5834 >> 0x36)
  t143 = concat(0x0, (((~(v5901) & ~(v5905)) == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v5909)
  t145 = concat(0x0, ((v5930 == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v5934)
  t147 = zext<?>(v5942)
  t148 = concat(0x0, (((~(v5959) & ~(v5963)) == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v5967)
  t150 = zext<?>(v5976)
  t151 = concat(0x0, ((v5997 == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v6001)
  t153 = zext<?>(v6009)
  t154 = zext<?>(v6017)
  t155 = zext<?>(v6026)
  t156 = zext<?>(v6035)
  t157 = zext<?>(v6044)
  t158 = (v6045 << 0x36)
  t159 = (v5827 & v6060)
  t160 = (v6062 | v6053)
  t161 = (v6082 - v6080)
  t162 = (v6096 - v6076)
  t163 = (v6127 * v5489)
  t164 = (v6139 - v6155)
  t165 = (v6147 + v6155)
  t166 = (v6225 - v6217)
  t167 = (v6227 + v6235)
  t168 = (v6466 + v6496)
  t169 = (v6506 * v5489)
  t170 = (v6526 - v6514)
  t171 = (v6534 + v6514)
  t172 = (v6558 + v6550)
  t173 = (v6582 - v6496)
  t174 = (v6069 - v6604)
  t175 = (v6630 * v5509)
  t176 = (v6638 + v6626)
  t177 = (v6654 - v6652)
  t178 = (v6664 + v6656)
  t179 = (v6666 * v6694)
  t180 = (v6686 + v6696)
  t181 = (v6865 * v6694)
  t182 = (v6855 - v6873)
  t183 = (v6885 + v6877)
  t184 = (v6899 + v6873)
  t185 = (v6923 + v6915)
  t186 = (v6925 + v5113)
  t187 = (v7085 * v7083)
  t188 = (v7091 >> 0x20)
  t189 = (v7100 >> 0x3c)
  t190 = (v7093 >> (zext<64>(extract<7:0>(v7102)) & 0x3f))
  t191 = (v7109 ^ v7087)
  t192 = (v7116 * v7083)
  t193 = (v7123 ^ v6983)
  t194 = (v7134 * v7127)
  t195 = (v7140 ^ v7136)
  t196 = (v7149 * v7127)
  t197 = (v7155 ^ v7151)
  t198 = (v7164 * v7127)
  t199 = (v7170 ^ v7166)
  t200 = (v7179 * v7127)
  t201 = (v7185 ^ v7181)
  t202 = (v7204 * v7081)
  t203 = extract<127:64>((zext<?>(v7204) * zext<?>(v7081)))
  t204 = extract<63:0>(bvudiv(concat(v7207, v7206), zext<?>(v7172)))
  t205 = extract<63:0>(bvurem(concat(v7207, v7206), zext<?>(v7172)))
  t206 = (v7224 * v7081)
  t207 = extract<127:64>((zext<?>(v7224) * zext<?>(v7081)))
  t208 = (v7243 >> (zext<64>(extract<7:0>(v7142)) & 0x3f))
  t209 = extract<63:0>(bvudiv(concat(v7252, v7226), zext<?>(v7172)))
  t210 = extract<63:0>(bvurem(concat(v7252, v7226), zext<?>(v7172)))
  t211 = zext<?>(v7327)
  t212 = concat(extract<63:8>(v7477), 0x1)
  t213 = zext<?>(v9086)
  t214 = zext<?>(v9091)
  t215 = (v9099 >> 0x1a)
  t216 = concat(0x0, ((v9117 == 1) ? 0x1 : 0x0))
  t217 = zext<?>(v9125)
  t218 = (v9134 << 0x1a)
  t219 = (v9092 | v9136)
  t220 = (v9150 >> 0x34)
  t221 = concat(0x0, ((v9171 == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v9175)
  t223 = zext<?>(v9183)
  t224 = (v9143 & v9192)
  t225 = (v9213 + v9194)
  t226 = (v9184 << 0x34)
  t227 = (v9221 + v9229)
  t228 = (v9634 ^ v9630)
  t229 = (v9636 * v9630)
  t230 = (v9647 >> 0x3c)
  t231 = (v9656 >> 0x20)
  t232 = (v9658 >> (zext<64>(extract<7:0>(v9649)) & 0x3f))
  t233 = (v9674 ^ v9672)
  t234 = (v9676 * v9672)
  t235 = (v9687 >> 0x3c)
  t236 = (v9696 >> 0x20)
  t237 = (v9698 >> (zext<64>(extract<7:0>(v9689)) & 0x3f))
  t238 = (v9665 ^ v9643)
  t239 = (v9712 * v9630)
  t240 = (v9705 ^ v9683)
  t241 = (v9723 * v9672)
  t242 = (v9719 ^ v9730)
  t243 = (v9741 + v9734)
  t244 = (v9753 ^ v9751)
  t245 = (v9755 * v9751)
  t246 = (v9766 >> 0x3c)
  t247 = (v9775 >> 0x20)
  t248 = (v9777 >> (zext<64>(extract<7:0>(v9768)) & 0x3f))
  t249 = (v9784 ^ v9762)
  t250 = (v9791 * v9751)
  t251 = (v9798 ^ v9730)
  t252 = (v9809 ^ v9802)
  t253 = (v9820 ^ v9818)
  t254 = (v9822 * v9818)
  t255 = (v9833 >> 0x3c)
  t256 = (v9842 >> 0x20)
  t257 = (v9844 >> (zext<64>(extract<7:0>(v9835)) & 0x3f))
  t258 = (v9851 ^ v9829)
  t259 = (v9858 * v9818)
  t260 = (v9865 ^ v9730)
  t261 = (v9876 ^ v9869)
  t262 = (v9878 | v9811)
  t263 = concat(0x0, ((v9918 == 1) ? 0x1 : 0x0))
  t264 = (v9924 ^ v9922)
  t265 = (v9926 * v9922)
  t266 = (v9937 >> 0x3c)
  t267 = (v9946 >> 0x20)
  t268 = (v9948 >> (zext<64>(extract<7:0>(v9939)) & 0x3f))
  t269 = (v9955 ^ v9933)
  t270 = (v9962 * v9922)
  t271 = (v9969 ^ v9730)
  t272 = concat(0x0, ((v9988 == 1) ? 0x1 : 0x0))
  t273 = zext<?>(v9994)
  t274 = (v10019 ^ v10015)
  t275 = (v10021 * v10015)
  t276 = (v10032 >> 0x3c)
  t277 = (v10041 >> 0x20)
  t278 = (v10043 >> (zext<64>(extract<7:0>(v10034)) & 0x3f))
  t279 = (v10050 ^ v10028)
  t280 = (v10066 ^ v10064)
  t281 = (v10068 * v10064)
  t282 = (v10079 >> 0x3c)
  t283 = (v10088 >> 0x20)
  t284 = (v10090 >> (zext<64>(extract<7:0>(v10081)) & 0x3f))
  t285 = (v10057 * v10015)
  t286 = (v10097 ^ v10075)
  t287 = (v10108 * v10064)
  t288 = (v10115 ^ v10104)
  t289 = (v10128 ^ v10126)
  t290 = (v10130 * v10126)
  t291 = (v10141 >> 0x3c)
  t292 = (v10150 >> 0x20)
  t293 = (v10152 >> (zext<64>(extract<7:0>(v10143)) & 0x3f))
  t294 = (v10166 ^ v10119)
  t295 = (v10159 ^ v10137)
  t296 = (v10186 * v10126)
  t297 = (v10193 ^ v10104)
  t298 = (v10204 ^ v10197)
  t299 = (v10230 ^ v10226)
  t300 = (v10232 * v10226)
  t301 = (v10243 >> 0x3c)
  t302 = (v10252 >> 0x20)
  t303 = (v10254 >> (zext<64>(extract<7:0>(v10245)) & 0x3f))
  t304 = (v10261 ^ v10239)
  t305 = (v10268 * v10226)
  t306 = (v10275 ^ v10104)
  t307 = (v10286 ^ v10279)
  t308 = (v9743 * v10002)
  t309 = (v10334 - v10308)
  t310 = (v10348 | v10168)
  t311 = (v10350 | v10295)
  t312 = concat(0x0, ((v10362 == 1) ? 0x1 : 0x0))
  t313 = (v10390 ^ v10388)
  t314 = (v10392 * v10388)
  t315 = (v10403 >> 0x3c)
  t316 = (v10412 >> 0x20)
  t317 = (v10414 >> (zext<64>(extract<7:0>(v10405)) & 0x3f))
  t318 = (v10421 ^ v10399)
  t319 = (v10428 * v10388)
  t320 = (v10435 ^ v10104)
  t321 = (v10439 - v10446)
  t322 = (v10462 + v10454)
  t323 = (v10478 ^ v10476)
  t324 = (v10480 * v10476)
  t325 = (v10491 >> 0x3c)
  t326 = (v10500 >> 0x20)
  t327 = (v10502 >> (zext<64>(extract<7:0>(v10493)) & 0x3f))
  t328 = (v10509 ^ v10487)
  t329 = (v10524 * v10476)
  t330 = (v10537 ^ v10535)
  t331 = (v10539 * v10535)
  t332 = (v10550 >> 0x3c)
  t333 = (v10559 >> 0x20)
  t334 = (v10561 >> (zext<64>(extract<7:0>(v10552)) & 0x3f))
  t335 = (v10568 ^ v10546)
  t336 = (v10575 * v10535)
  t337 = (v10531 ^ v10582)
  t338 = (v10593 ^ v10586)
  t339 = (v10604 ^ v10602)
  t340 = (v10606 * v10602)
  t341 = (v10617 >> 0x3c)
  t342 = (v10626 >> 0x20)
  t343 = (v10628 >> (zext<64>(extract<7:0>(v10619)) & 0x3f))
  t344 = (v10635 ^ v10613)
  t345 = (v10642 * v10602)
  t346 = (v10649 ^ v10582)
  t347 = (v10660 ^ v10653)
  t348 = (v10706 - v10516)
  t349 = (v10662 | v10595)
  t350 = concat(extract<63:8>(v10595), ((v10738 == 1) ? 0x1 : 0x0))
  t351 = concat(extract<63:8>(v10595), 0x0)
  t352 = (v10751 ^ v10749)
  t353 = (v10753 * v10749)
  t354 = (v10764 >> 0x3c)
  t355 = (v10773 >> 0x20)
  t356 = (v10775 >> (zext<64>(extract<7:0>(v10766)) & 0x3f))
  t357 = (v10782 ^ v10760)
  t358 = (v10789 * v10749)
  t359 = (v10796 ^ v10582)
  t360 = concat(0x0, ((v10822 == 1) ? 0x1 : 0x0))
  t361 = (v9632 ^ v10828)
  t362 = (v10830 * v10828)
  t363 = (v10841 >> 0x3c)
  t364 = (v10850 >> 0x20)
  t365 = (v10852 >> (zext<64>(extract<7:0>(v10843)) & 0x3f))
  t366 = (v10859 ^ v10837)
  t367 = (v10888 * v10828)
  t368 = (v10895 ^ v10582)
  t369 = (v10917 - v10516)
  t370 = (v10977 + v10927)
  t371 = (v11157 - v11149)
  t372 = (v11339 - v10516)
  t373 = (v11378 + v11370)
  t374 = (v11149 + v8035)
  t375 = (v11404 + v11396)
  t376 = (v11448 | v10168)
  t377 = (v11457 - v11459)
  t378 = (v11450 | v10206)
  t379 = concat(0x0, ((v11571 == 0) ? 0x1 : 0x0))
  t380 = concat(0x0, (((v11571 == 0) ? 0x1 : 0x0) | 0x1))
  t381 = concat(0x0, ((((v11571 == 0) ? 0x1 : 0x0) | 0x1) & 0xc7))
  t382 = zext<?>(v11590)
  t383 = (v11461 * v11604)
  t384 = (v11622 + v11459)
  t385 = zext<?>(v11669)
  t386 = zext<?>(v11672)
  t387 = zext<?>(v11680)
  t388 = zext<?>(v11689)
  t389 = zext<?>(v11694)
  t390 = zext<?>(v11702)
  t391 = zext<?>(v11711)
  t392 = zext<?>(v11714)
  t393 = zext<?>(v11723)
  t394 = (v11731 >> 0x1a)
  t395 = (v11740 >> 0x19)
  t396 = zext<?>(v11749)
  t397 = concat(0x0, ((v11766 == 1) ? 0x1 : 0x0))
  t398 = concat(0x0, (((~(v11783) & ~(v11787)) == 1) ? 0x1 : 0x0))
  t399 = zext<?>(v11791)
  t400 = zext<?>(v11802)
  t401 = zext<?>(v11807)
  t402 = zext<?>(v11816)
  t403 = (v11817 << 0x1a)
  t404 = (v11724 | v11827)
  t405 = zext<?>(v11843)
  t406 = zext<?>(v11851)
  t407 = (v11859 >> 0x34)
  t408 = (v11868 >> 0x33)
  t409 = zext<?>(v11877)
  t410 = concat(0x0, ((v11894 == 1) ? 0x1 : 0x0))
  t411 = concat(0x0, ((v11914 == 1) ? 0x1 : 0x0))
  t412 = zext<?>(v11918)
  t413 = zext<?>(v11926)
  t414 = concat(0x0, (((~(v11943) & ~(v11947)) == 1) ? 0x1 : 0x0))
  t415 = zext<?>(v11951)
  t416 = zext<?>(v11959)
  t417 = concat(0x0, ((v11980 == 1) ? 0x1 : 0x0))
  t418 = zext<?>(v11984)
  t419 = zext<?>(v11992)
  t420 = zext<?>(v12000)
  t421 = zext<?>(v12009)
  t422 = zext<?>(v12018)
  t423 = zext<?>(v12027)
  t424 = (v12028 << 0x34)
  t425 = (v11834 & v12043)
  t426 = (v12045 | v12036)
  t427 = (v12079 - v12081)
  t428 = (v12083 + v12072)
  t429 = (v12099 - v12081)
  t430 = (v12123 + v12115)
  t431 = (v12188 * v9995)
  t432 = (v12454 - v12476)
  t433 = (v12478 + v12469)
  t434 = (v12498 & v12494)
  t435 = (v12500 + v12500)
  t436 = (v12496 + v12494)
  t437 = (v12515 - v12507)
  t438 = (v12517 & v12527)
  t439 = (v12519 & v12527)
  t440 = (v12549 >> 0x28)
  t441 = (v12558 >> 0x27)
  t442 = zext<?>(v12567)
  t443 = concat(0x0, (((~(v12584) & ~(v12588)) == 1) ? 0x1 : 0x0))
  t444 = zext<?>(v12592)
  t445 = zext<?>(v12608)
  t446 = concat(extract<63:8>(v12529), 0x68)
  t447 = zext<?>(v12627)
  t448 = zext<?>(v12636)
  t449 = (v12637 << 0x28)
  t450 = (v12645 | v12536)
  t451 = (v12667 - v12659)
  t452 = (v12686 - v12652)
  t453 = (v12712 + v12652)
  t454 = (v12652 - v12476)
  t455 = (v12743 - v12476)
  t456 = (v12882 - v12889)
  t457 = (v12899 + v12891)
  t458 = (v12942 - v12934)
  t459 = (v12920 ^ v12496)
  t460 = (v12973 - v12934)
  t461 = (v13096 - v13098)
  t462 = (v13108 * v13100)
  t463 = (v12966 - v13098)
  t464 = (v13098 + v13110)
  t465 = (v13114 - v13110)
  t466 = (v13100 - v13110)
  t467 = (v13191 - v13193)
  t468 = (v13195 * v13203)
  t469 = (v13205 + v13193)
  t470 = (v13237 - v13239)
  t471 = (v13241 + v13230)
  t472 = (v13261 * v13203)
  t473 = -(v13239)
  t474 = (v13314 + v13306)
  t475 = (v13373 - v13366)
  t476 = (v13375 + v13383)
  t477 = (v13089 * v13385)
  t478 = zext<?>(v13399)
  t479 = (v13400 - v13393)
  t480 = (v13402 - v13366)
  t481 = (v13410 + v13383)
  t482 = (v13430 - v13393)
  t483 = (v13393 + v13366)
  t484 = (v13466 + v13458)
  t485 = zext<?>(v13497)
  t486 = zext<?>(v13500)
  t487 = zext<?>(v13508)
  t488 = zext<?>(v13516)
  t489 = zext<?>(v13521)
  t490 = zext<?>(v13529)
  t491 = (v13534 >> 0x1f)
  t492 = zext<?>(v13545)
  t493 = (v13553 >> 0x1e)
  t494 = zext<?>(v13562)
  t495 = zext<?>(v13570)
  t496 = zext<?>(v13586)
  t497 = zext<?>(v13589)
  t498 = zext<?>(v13600)
  t499 = zext<?>(v13608)
  t500 = zext<?>(v13618)
  t501 = zext<?>(v13621)
  t502 = zext<?>(v13631)
  t503 = (v13632 << 0x1f)
  t504 = zext<?>(v13649)
  t505 = zext<?>(v13652)
  t506 = (v13653 | v13642)
  t507 = (v13669 & v13667)
  t508 = (v13660 >> 0x17)
  t509 = (v13678 & v13667)
  t510 = zext<?>(v13692)
  t511 = zext<?>(v13709)
  t512 = zext<?>(v13724)
  t513 = (v13685 * 0x18e353)
  t514 = (v13743 << 0x17)
  t515 = (v13671 * 0x18e353)
  t516 = (v13745 + v13752)
  t517 = (v13671 * 0x42dab0)
  t518 = (v13768 << 0x17)
  t519 = (v13770 + v13756)
  t520 = (v13756 & v13785)
  t521 = (v13785 & v13777)
  t522 = zext<?>(v13803)
  t523 = zext<?>(v13806)
  t524 = zext<?>(v13814)
  t525 = zext<?>(v13823)
  t526 = zext<?>(v13832)
  t527 = zext<?>(v13841)
  t528 = zext<?>(v13850)
  t529 = zext<?>(v13859)
  t530 = zext<?>(v13862)
  t531 = zext<?>(v13870)
  t532 = zext<?>(v13880)
  t533 = concat(0x0, (((~(v13908) & ~(v13912)) == 1) ? 0x1 : 0x0))
  t534 = zext<?>(v13916)
  t535 = zext<?>(v13921)
  t536 = zext<?>(v13926)
  t537 = (v13764 >> 0x17)
  t538 = zext<?>(v13942)
  t539 = (v13951 >> 0x1f)
  t540 = (v13739 >> 0x17)
  t541 = zext<?>(v13975)
  t542 = zext<?>(v13988)
  t543 = (v13996 >> 0x3e)
  t544 = zext<?>(v14005)
  t545 = concat(extract<63:8>(v14013), (extract<7:0>(v14005) & extract<7:0>(v13998)))
  t546 = concat(extract<63:8>(v14006), ((extract<7:0>(v14005) + extract<7:0>(v13998)) + zext<?>(v14026)))
  t547 = concat(extract<63:8>(v14006), (((extract<7:0>(v14005) + extract<7:0>(v13998)) + zext<?>(v14026)) - ((extract<7:0>(v14005) & extract<7:0>(v13998)) + zext<?>(v14042))))
  t548 = zext<?>(v14057)
  t549 = zext<?>(v14060)
  t550 = zext<?>(v14068)
  t551 = zext<?>(v14076)
  t552 = zext<?>(v14084)
  t553 = zext<?>(v14097)
  t554 = zext<?>(v14108)
  t555 = zext<?>(v14116)
  t556 = (v13794 >> 0x1e)
  t557 = zext<?>(v14133)
  t558 = zext<?>(v14141)
  t559 = zext<?>(v14153)
  t560 = zext<?>(v14161)
  t561 = zext<?>(v14177)
  t562 = zext<?>(v14188)
  t563 = zext<?>(v14197)
  t564 = (v14198 << 0x1f)
  t565 = (v14215 | v14208)
  t566 = zext<?>(v14224)
  t567 = zext<?>(v14232)
  t568 = zext<?>(v14240)
  t569 = concat(extract<63:8>(v14241), (extract<7:0>(v14240) + zext<?>(v14250)))
  t570 = concat(extract<63:8>(v14154), (((~(v14266) & ~(v14270)) == 1) ? 0x1 : 0x0))
  t571 = zext<?>(v14417)
  t572 = zext<?>(v14425)
  t573 = concat(extract<63:8>(v14402), ((v14439 == 1) ? 0x1 : 0x0))
  t574 = concat(0x0, ((((~(v13908) & ~(v13912)) == 1) ? 0x1 : 0x0) & ((v14439 == 1) ? 0x1 : 0x0)))
  t575 = concat(0x0, (((((~(v13908) & ~(v13912)) == 1) ? 0x1 : 0x0) & ((v14439 == 1) ? 0x1 : 0x0)) | (((~(v14266) & ~(v14270)) == 1) ? 0x1 : 0x0)))
  t576 = concat(extract<63:8>(v14241), ((extract<7:0>(v14240) + zext<?>(v14250)) - (((((~(v13908) & ~(v13912)) == 1) ? 0x1 : 0x0) & ((v14439 == 1) ? 0x1 : 0x0)) | (((~(v14266) & ~(v14270)) == 1) ? 0x1 : 0x0))))
  t577 = (v14465 & v14217)
  t578 = zext<?>(v14475)
  t579 = (v14476 << 0x3e)
  t580 = (v14467 | v14478)
  t581 = (v14492 - v14485)
  t582 = (v14502 * v14504)
  t583 = (v14510 - v14485)
  t584 = (v14512 - v14506)
  t585 = (v14485 + v14506)
  t586 = (v14494 - v14506)
  t587 = (v14589 + v10899)
  t588 = (v14616 * v14504)
  t589 = (v14622 * v14504)
  t590 = (v14628 + v14624)
  t591 = (v14650 + v14642)
  t592 = (v14672 + v14664)
  t593 = (v14694 + v14686)
  t594 = (v14716 + v14708)
  t595 = (v14618 + v8258)
  t596 = (v14778 + v14770)
  t597 = (v14780 + v14274)
  t598 = extract<63:56>(v2059)
  t599 = extract<55:48>(v2059)
  t600 = extract<47:40>(v2059)
  t601 = extract<39:32>(v2059)
  t602 = extract<31:24>(v2059)
  t603 = extract<23:16>(v2059)
  t604 = extract<15:8>(v2059)
  t605 = extract<63:56>(v2050)
  t606 = extract<55:48>(v2050)
  t607 = extract<47:40>(v2050)
  t608 = extract<39:32>(v2050)
  t609 = extract<31:24>(v2050)
  t610 = extract<23:16>(v2050)
  t611 = extract<15:8>(v2050)
  t612 = extract<63:56>(v2056)
  t613 = extract<55:48>(v2056)
  t614 = extract<47:40>(v2056)
  t615 = extract<39:32>(v2056)
  t616 = extract<31:24>(v2056)
  t617 = extract<23:16>(v2056)
  t618 = extract<15:8>(v2056)
  t619 = extract<63:56>(v2048)
  t620 = extract<55:48>(v2048)
  t621 = extract<47:40>(v2048)
  t622 = extract<39:32>(v2048)
  t623 = extract<31:24>(v2048)
  t624 = extract<23:16>(v2048)
  t625 = extract<15:8>(v2048)
  t626 = extract<63:56>(v2049)
  t627 = extract<55:48>(v2049)
  t628 = extract<47:40>(v2049)
  t629 = extract<39:32>(v2049)
  t630 = extract<31:24>(v2049)
  t631 = extract<23:16>(v2049)
  t632 = extract<15:8>(v2049)
  t633 = extract<63:56>(v2055)
  t634 = extract<55:48>(v2055)
  t635 = extract<47:40>(v2055)
  t636 = extract<39:32>(v2055)
  t637 = extract<31:24>(v2055)
  t638 = extract<23:16>(v2055)
  t639 = extract<15:8>(v2055)
  t640 = extract<63:56>(v2054)
  t641 = extract<55:48>(v2054)
  t642 = extract<47:40>(v2054)
  t643 = extract<39:32>(v2054)
  t644 = extract<31:24>(v2054)
  t645 = extract<23:16>(v2054)
  t646 = extract<15:8>(v2054)
  t647 = extract<63:56>(v2051)
  t648 = extract<55:48>(v2051)
  t649 = extract<47:40>(v2051)
  t650 = extract<39:32>(v2051)
  t651 = extract<31:24>(v2051)
  t652 = extract<23:16>(v2051)
  t653 = extract<15:8>(v2051)
  t654 = extract<63:56>(v2247)
  t655 = extract<55:48>(v2247)
  t656 = extract<47:40>(v2247)
  t657 = extract<39:32>(v2247)
  t658 = extract<31:24>(v2247)
  t659 = extract<23:16>(v2247)
  t660 = extract<15:8>(v2247)
  t661 = extract<63:56>(v2058)
  t662 = extract<55:48>(v2058)
  t663 = extract<47:40>(v2058)
  t664 = extract<39:32>(v2058)
  t665 = extract<31:24>(v2058)
  t666 = extract<23:16>(v2058)
  t667 = extract<15:8>(v2058)
  t668 = extract<63:56>(v2053)
  t669 = extract<55:48>(v2053)
  t670 = extract<47:40>(v2053)
  t671 = extract<39:32>(v2053)
  t672 = extract<31:24>(v2053)
  t673 = extract<23:16>(v2053)
  t674 = extract<15:8>(v2053)
  t675 = extract<63:56>(v2057)
  t676 = extract<55:48>(v2057)
  t677 = extract<47:40>(v2057)
  t678 = extract<39:32>(v2057)
  t679 = extract<31:24>(v2057)
  t680 = extract<23:16>(v2057)
  t681 = extract<15:8>(v2057)
  t682 = (v4145 - v4152)
  t683 = (0x1 & ((v4083 == 1) ? 0x1 : 0x0))
  t684 = zext<?>(v4211)
  t685 = (extract<31:0>(v4171) & v4212)
  t686 = extract<63:56>(v4216)
  t687 = extract<55:48>(v4216)
  t688 = extract<47:40>(v4216)
  t689 = extract<39:32>(v4216)
  t690 = extract<31:24>(v4215)
  t691 = extract<23:16>(v4215)
  t692 = extract<15:8>(v4215)
  t693 = extract<63:56>(v4245)
  t694 = extract<55:48>(v4245)
  t695 = extract<47:40>(v4245)
  t696 = extract<39:32>(v4245)
  t697 = extract<31:24>(v4245)
  t698 = extract<23:16>(v4245)
  t699 = extract<15:8>(v4245)
  t700 = (v4598 - v4605)
  t701 = extract<63:56>(v4801)
  t702 = extract<55:48>(v4801)
  t703 = extract<47:40>(v4801)
  t704 = extract<39:32>(v4801)
  t705 = extract<31:24>(v4801)
  t706 = extract<23:16>(v4801)
  t707 = extract<15:8>(v4801)
  t708 = extract<63:56>(v4910)
  t709 = extract<55:48>(v4910)
  t710 = extract<47:40>(v4910)
  t711 = extract<39:32>(v4910)
  t712 = extract<31:24>(v4910)
  t713 = extract<23:16>(v4910)
  t714 = extract<15:8>(v4910)
  t715 = extract<63:56>(v5113)
  t716 = extract<55:48>(v5113)
  t717 = extract<47:40>(v5113)
  t718 = extract<39:32>(v5113)
  t719 = extract<31:24>(v5113)
  t720 = extract<23:16>(v5113)
  t721 = extract<15:8>(v5113)
  t722 = extract<63:56>(v5216)
  t723 = extract<55:48>(v5216)
  t724 = extract<47:40>(v5216)
  t725 = extract<39:32>(v5216)
  t726 = extract<31:24>(v5216)
  t727 = extract<23:16>(v5216)
  t728 = extract<15:8>(v5216)
  t729 = extract<63:56>(v5229)
  t730 = extract<55:48>(v5229)
  t731 = extract<47:40>(v5229)
  t732 = extract<39:32>(v5229)
  t733 = extract<31:24>(v5229)
  t734 = extract<23:16>(v5229)
  t735 = extract<15:8>(v5229)
  t736 = extract<63:56>(v5242)
  t737 = extract<55:48>(v5242)
  t738 = extract<47:40>(v5242)
  t739 = extract<39:32>(v5242)
  t740 = extract<31:24>(v5242)
  t741 = extract<23:16>(v5242)
  t742 = extract<15:8>(v5242)
  t743 = extract<63:56>(v5255)
  t744 = extract<55:48>(v5255)
  t745 = extract<47:40>(v5255)
  t746 = extract<39:32>(v5255)
  t747 = extract<31:24>(v5255)
  t748 = extract<23:16>(v5255)
  t749 = extract<15:8>(v5255)
  t750 = extract<63:56>(v5281)
  t751 = extract<55:48>(v5281)
  t752 = extract<47:40>(v5281)
  t753 = extract<39:32>(v5281)
  t754 = extract<31:24>(v5281)
  t755 = extract<23:16>(v5281)
  t756 = extract<15:8>(v5281)
  t757 = extract<63:56>(v5489)
  t758 = extract<55:48>(v5489)
  t759 = extract<47:40>(v5489)
  t760 = extract<39:32>(v5489)
  t761 = extract<31:24>(v5489)
  t762 = extract<23:16>(v5489)
  t763 = extract<15:8>(v5489)
  t764 = extract<63:56>(v5509)
  t765 = extract<55:48>(v5509)
  t766 = extract<47:40>(v5509)
  t767 = extract<39:32>(v5509)
  t768 = extract<31:24>(v5509)
  t769 = extract<23:16>(v5509)
  t770 = extract<15:8>(v5509)
  t771 = extract<63:56>(v5531)
  t772 = extract<55:48>(v5531)
  t773 = extract<47:40>(v5531)
  t774 = extract<39:32>(v5531)
  t775 = extract<31:24>(v5531)
  t776 = extract<23:16>(v5531)
  t777 = extract<15:8>(v5531)
  t778 = extract<31:0>(v5588)
  t779 = (v5590 & 0x5959f9c5)
  t780 = (v5593 + v5593)
  t781 = extract<31:0>((v5580 + v5588))
  t782 = (v5610 - v5601)
  t783 = (extract<31:0>(v5626) & 0x9fe69a16)
  t784 = extract<63:56>(v5650)
  t785 = extract<55:48>(v5650)
  t786 = extract<47:40>(v5650)
  t787 = extract<39:32>(v5650)
  t788 = extract<31:24>(v5650)
  t789 = extract<23:16>(v5650)
  t790 = extract<15:8>(v5650)
  t791 = extract<63:56>(v5670)
  t792 = extract<55:48>(v5670)
  t793 = extract<47:40>(v5670)
  t794 = extract<39:32>(v5670)
  t795 = extract<31:24>(v5670)
  t796 = extract<23:16>(v5670)
  t797 = extract<15:8>(v5670)
  t798 = (v5697 & 0x7ffffff)
  t799 = (v5610 & 0x7ffffff)
  t800 = (v5615 & 0x7ffffff)
  t801 = extract<31:0>((v5737 + v5728))
  t802 = (extract<31:0>(v5728) & 0x7ffffff)
  t803 = (v5702 - v5710)
  t804 = (v5718 - v5710)
  t805 = (v5744 + extract<31:0>(v5770))
  t806 = (v5789 - v5642)
  t807 = (v5800 - extract<31:0>(v5787))
  t808 = (extract<31:0>(v5836) & 0x73)
  t809 = (v5789 & 0x7ffffff)
  t810 = (v5809 & 0x7ffffff)
  t811 = (v5747 - v5862)
  t812 = (0xcff34d0b + extract<31:0>(v5770))
  t813 = (v5909 & 0x7ffffff)
  t814 = (extract<31:0>(v5932) & extract<31:0>(v5770))
  t815 = (v5934 | extract<31:0>(v5907))
  t816 = (v5870 - v5862)
  t817 = (v5642 + extract<31:0>(v5787))
  t818 = -(v5967)
  t819 = (v5976 & 0x7ffffff)
  t820 = (extract<31:0>(v5999) & extract<31:0>(v5787))
  t821 = (v6001 | extract<31:0>(v5965))
  t822 = (v6009 + v5852)
  t823 = (0x39 + extract<31:0>(v5878))
  t824 = (v6026 + v5942)
  t825 = (v6035 - v6017)
  t826 = extract<63:56>(v6098)
  t827 = extract<55:48>(v6098)
  t828 = extract<47:40>(v6098)
  t829 = extract<39:32>(v6098)
  t830 = extract<31:24>(v6098)
  t831 = extract<23:16>(v6098)
  t832 = extract<15:8>(v6098)
  t833 = extract<63:56>(v6726)
  t834 = extract<55:48>(v6726)
  t835 = extract<47:40>(v6726)
  t836 = extract<39:32>(v6726)
  t837 = extract<31:24>(v6726)
  t838 = extract<23:16>(v6726)
  t839 = extract<15:8>(v6726)
  t840 = extract<63:56>(v6739)
  t841 = extract<55:48>(v6739)
  t842 = extract<47:40>(v6739)
  t843 = extract<39:32>(v6739)
  t844 = extract<31:24>(v6739)
  t845 = extract<23:16>(v6739)
  t846 = extract<15:8>(v6739)
  t847 = extract<63:56>(v6752)
  t848 = extract<55:48>(v6752)
  t849 = extract<47:40>(v6752)
  t850 = extract<39:32>(v6752)
  t851 = extract<31:24>(v6752)
  t852 = extract<23:16>(v6752)
  t853 = extract<15:8>(v6752)
  t854 = extract<63:56>(v6179)
  t855 = extract<55:48>(v6179)
  t856 = extract<47:40>(v6179)
  t857 = extract<39:32>(v6179)
  t858 = extract<31:24>(v6179)
  t859 = extract<23:16>(v6179)
  t860 = extract<15:8>(v6179)
  t861 = extract<63:56>(v6574)
  t862 = extract<55:48>(v6574)
  t863 = extract<47:40>(v6574)
  t864 = extract<39:32>(v6574)
  t865 = extract<31:24>(v6574)
  t866 = extract<23:16>(v6574)
  t867 = extract<15:8>(v6574)
  t868 = extract<63:56>(v6596)
  t869 = extract<55:48>(v6596)
  t870 = extract<47:40>(v6596)
  t871 = extract<39:32>(v6596)
  t872 = extract<31:24>(v6596)
  t873 = extract<23:16>(v6596)
  t874 = extract<15:8>(v6596)
  t875 = extract<63:56>(v6650)
  t876 = extract<55:48>(v6650)
  t877 = extract<47:40>(v6650)
  t878 = extract<39:32>(v6650)
  t879 = extract<31:24>(v6650)
  t880 = extract<23:16>(v6650)
  t881 = extract<15:8>(v6650)
  t882 = extract<63:56>(v6700)
  t883 = extract<55:48>(v6700)
  t884 = extract<47:40>(v6700)
  t885 = extract<39:32>(v6700)
  t886 = extract<31:24>(v6700)
  t887 = extract<23:16>(v6700)
  t888 = extract<15:8>(v6700)
  t889 = extract<63:56>(v7009)
  t890 = extract<55:48>(v7009)
  t891 = extract<47:40>(v7009)
  t892 = extract<39:32>(v7009)
  t893 = extract<31:24>(v7009)
  t894 = extract<23:16>(v7009)
  t895 = extract<15:8>(v7009)
  t896 = extract<63:56>(v6967)
  t897 = extract<55:48>(v6967)
  t898 = extract<47:40>(v6967)
  t899 = extract<39:32>(v6967)
  t900 = extract<31:24>(v6967)
  t901 = extract<23:16>(v6967)
  t902 = extract<15:8>(v6967)
  t903 = extract<63:56>(v7001)
  t904 = extract<55:48>(v7001)
  t905 = extract<47:40>(v7001)
  t906 = extract<39:32>(v7001)
  t907 = extract<31:24>(v7001)
  t908 = extract<23:16>(v7001)
  t909 = extract<15:8>(v7001)
  t910 = (v7157 & v7142)
  t911 = (v7157 - v7187)
  t912 = extract<63:56>(v7281)
  t913 = extract<55:48>(v7281)
  t914 = extract<47:40>(v7281)
  t915 = extract<39:32>(v7281)
  t916 = extract<31:24>(v7281)
  t917 = extract<23:16>(v7281)
  t918 = extract<15:8>(v7281)
  t919 = extract<63:56>(bvurem(concat(v7207, v7206), zext<?>(v7172)))
  t920 = extract<55:48>(bvurem(concat(v7207, v7206), zext<?>(v7172)))
  t921 = extract<47:40>(bvurem(concat(v7207, v7206), zext<?>(v7172)))
  t922 = extract<39:32>(bvurem(concat(v7207, v7206), zext<?>(v7172)))
  t923 = extract<31:24>(bvurem(concat(v7207, v7206), zext<?>(v7172)))
  t924 = extract<23:16>(bvurem(concat(v7207, v7206), zext<?>(v7172)))
  t925 = extract<15:8>(bvurem(concat(v7207, v7206), zext<?>(v7172)))
  t926 = extract<63:56>(zext<?>(v7327))
  t927 = extract<55:48>(zext<?>(v7327))
  t928 = extract<47:40>(zext<?>(v7327))
  t929 = extract<39:32>(zext<?>(v7327))
  t930 = extract<31:24>(zext<?>(v7327))
  t931 = extract<23:16>(zext<?>(v7327))
  t932 = extract<15:8>(v7327)
  t933 = extract<63:56>(v7339)
  t934 = extract<55:48>(v7339)
  t935 = extract<47:40>(v7339)
  t936 = extract<39:32>(v7339)
  t937 = extract<31:24>(v7339)
  t938 = extract<23:16>(v7339)
  t939 = extract<63:56>(bvurem(concat(v7252, v7226), zext<?>(v7172)))
  t940 = extract<55:48>(bvurem(concat(v7252, v7226), zext<?>(v7172)))
  t941 = extract<47:40>(bvurem(concat(v7252, v7226), zext<?>(v7172)))
  t942 = extract<39:32>(bvurem(concat(v7252, v7226), zext<?>(v7172)))
  t943 = extract<31:24>(bvurem(concat(v7252, v7226), zext<?>(v7172)))
  t944 = extract<23:16>(bvurem(concat(v7252, v7226), zext<?>(v7172)))
  t945 = extract<15:8>(bvurem(concat(v7252, v7226), zext<?>(v7172)))
  t946 = extract<63:56>(v7278)
  t947 = extract<55:48>(v7278)
  t948 = extract<47:40>(v7278)
  t949 = extract<39:32>(v7278)
  t950 = extract<31:24>(v7278)
  t951 = extract<23:16>(v7278)
  t952 = extract<15:8>(v7278)
  t953 = extract<63:56>(v7142)
  t954 = extract<55:48>(v7142)
  t955 = extract<47:40>(v7142)
  t956 = extract<39:32>(v7142)
  t957 = extract<31:24>(v7142)
  t958 = extract<23:16>(v7142)
  t959 = extract<15:8>(v7142)
  t960 = extract<63:56>(v7172)
  t961 = extract<55:48>(v7172)
  t962 = extract<47:40>(v7172)
  t963 = extract<39:32>(v7172)
  t964 = extract<31:24>(v7172)
  t965 = extract<23:16>(v7172)
  t966 = extract<15:8>(v7172)
  t967 = extract<63:56>(v6989)
  t968 = extract<55:48>(v6989)
  t969 = extract<47:40>(v6989)
  t970 = extract<39:32>(v6989)
  t971 = extract<31:24>(v6989)
  t972 = extract<23:16>(v6989)
  t973 = extract<15:8>(v6989)
  t974 = extract<63:56>(v6993)
  t975 = extract<55:48>(v6993)
  t976 = extract<47:40>(v6993)
  t977 = extract<39:32>(v6993)
  t978 = extract<31:24>(v6993)
  t979 = extract<23:16>(v6993)
  t980 = extract<15:8>(v6993)
  t981 = extract<63:56>(v7477)
  t982 = extract<55:48>(v7477)
  t983 = extract<47:40>(v7477)
  t984 = extract<39:32>(v7477)
  t985 = extract<31:24>(v7477)
  t986 = extract<23:16>(v7477)
  t987 = extract<15:8>(v7477)
  t988 = extract<63:56>(v7284)
  t989 = extract<55:48>(v7284)
  t990 = extract<47:40>(v7284)
  t991 = extract<39:32>(v7284)
  t992 = extract<31:24>(v7284)
  t993 = extract<23:16>(v7284)
  t994 = extract<15:8>(v7284)
  t995 = extract<63:56>(v7013)
  t996 = extract<55:48>(v7013)
  t997 = extract<47:40>(v7013)
  t998 = extract<39:32>(v7013)
  t999 = extract<31:24>(v7013)
  t1000 = extract<23:16>(v7013)
  t1001 = extract<15:8>(v7013)
  t1002 = extract<63:56>(v7023)
  t1003 = extract<55:48>(v7023)
  t1004 = extract<47:40>(v7023)
  t1005 = extract<39:32>(v7023)
  t1006 = extract<31:24>(v7023)
  t1007 = extract<23:16>(v7023)
  t1008 = extract<15:8>(v7023)
  t1009 = extract<63:56>(v7273)
  t1010 = extract<55:48>(v7273)
  t1011 = extract<47:40>(v7273)
  t1012 = extract<39:32>(v7273)
  t1013 = extract<31:24>(v7273)
  t1014 = extract<23:16>(v7273)
  t1015 = extract<15:8>(v7273)
  t1016 = extract<63:56>(v8230)
  t1017 = extract<55:48>(v8230)
  t1018 = extract<47:40>(v8230)
  t1019 = extract<39:32>(v8230)
  t1020 = extract<31:24>(v8230)
  t1021 = extract<23:16>(v8230)
  t1022 = extract<15:8>(v8230)
  t1023 = extract<63:56>(v8271)
  t1024 = extract<55:48>(v8271)
  t1025 = extract<47:40>(v8271)
  t1026 = extract<39:32>(v8271)
  t1027 = extract<31:24>(v8271)
  t1028 = extract<23:16>(v8271)
  t1029 = extract<15:8>(v8271)
  t1030 = extract<63:56>(v8297)
  t1031 = extract<55:48>(v8297)
  t1032 = extract<47:40>(v8297)
  t1033 = extract<39:32>(v8297)
  t1034 = extract<31:24>(v8297)
  t1035 = extract<23:16>(v8297)
  t1036 = extract<15:8>(v8297)
  t1037 = extract<63:56>(v8310)
  t1038 = extract<55:48>(v8310)
  t1039 = extract<47:40>(v8310)
  t1040 = extract<39:32>(v8310)
  t1041 = extract<31:24>(v8310)
  t1042 = extract<23:16>(v8310)
  t1043 = extract<15:8>(v8310)
  t1044 = extract<63:56>(v8336)
  t1045 = extract<55:48>(v8336)
  t1046 = extract<47:40>(v8336)
  t1047 = extract<39:32>(v8336)
  t1048 = extract<31:24>(v8336)
  t1049 = extract<23:16>(v8336)
  t1050 = extract<15:8>(v8336)
  t1051 = extract<63:56>(v8362)
  t1052 = extract<55:48>(v8362)
  t1053 = extract<47:40>(v8362)
  t1054 = extract<39:32>(v8362)
  t1055 = extract<31:24>(v8362)
  t1056 = extract<23:16>(v8362)
  t1057 = extract<15:8>(v8362)
  t1058 = extract<63:56>(v8375)
  t1059 = extract<55:48>(v8375)
  t1060 = extract<47:40>(v8375)
  t1061 = extract<39:32>(v8375)
  t1062 = extract<31:24>(v8375)
  t1063 = extract<23:16>(v8375)
  t1064 = extract<15:8>(v8375)
  t1065 = extract<63:56>(v8401)
  t1066 = extract<55:48>(v8401)
  t1067 = extract<47:40>(v8401)
  t1068 = extract<39:32>(v8401)
  t1069 = extract<31:24>(v8401)
  t1070 = extract<23:16>(v8401)
  t1071 = extract<15:8>(v8401)
  t1072 = extract<63:56>(v8839)
  t1073 = extract<55:48>(v8839)
  t1074 = extract<47:40>(v8839)
  t1075 = extract<39:32>(v8839)
  t1076 = extract<31:24>(v8839)
  t1077 = extract<23:16>(v8839)
  t1078 = extract<15:8>(v8839)
  t1079 = extract<31:0>((0xc + v9084))
  t1080 = (v9086 & 0x3ffffff)
  t1081 = (v9091 - 0xc)
  t1082 = (extract<31:0>(v9101) + extract<31:0>(v9123))
  t1083 = (v9125 & 0x3ffffff)
  t1084 = (extract<31:0>(v9173) & extract<31:0>(v9123))
  t1085 = (v9175 + extract<31:0>(v9152))
  t1086 = (v9973 - v9980)
  t1087 = (extract<31:0>(v9992) & extract<31:0>(v9920))
  t1088 = extract<63:56>(v9995)
  t1089 = extract<55:48>(v9995)
  t1090 = extract<47:40>(v9995)
  t1091 = extract<39:32>(v9995)
  t1092 = extract<31:24>(v9994)
  t1093 = extract<23:16>(v9994)
  t1094 = extract<15:8>(v9994)
  t1095 = extract<63:56>(v10168)
  t1096 = extract<55:48>(v10168)
  t1097 = extract<47:40>(v10168)
  t1098 = extract<39:32>(v10168)
  t1099 = extract<31:24>(v10168)
  t1100 = extract<23:16>(v10168)
  t1101 = extract<15:8>(v10168)
  t1102 = extract<63:56>(v10206)
  t1103 = extract<55:48>(v10206)
  t1104 = extract<47:40>(v10206)
  t1105 = extract<39:32>(v10206)
  t1106 = extract<31:24>(v10206)
  t1107 = extract<23:16>(v10206)
  t1108 = extract<15:8>(v10206)
  t1109 = extract<63:56>(v10288)
  t1110 = extract<55:48>(v10288)
  t1111 = extract<47:40>(v10288)
  t1112 = extract<39:32>(v10288)
  t1113 = extract<31:24>(v10288)
  t1114 = extract<23:16>(v10288)
  t1115 = extract<15:8>(v10288)
  t1116 = (v10800 - v10807)
  t1117 = extract<63:56>(v10899)
  t1118 = extract<55:48>(v10899)
  t1119 = extract<47:40>(v10899)
  t1120 = extract<39:32>(v10899)
  t1121 = extract<31:24>(v10899)
  t1122 = extract<23:16>(v10899)
  t1123 = extract<15:8>(v10899)
  t1124 = extract<63:56>(v11429)
  t1125 = extract<55:48>(v11429)
  t1126 = extract<47:40>(v11429)
  t1127 = extract<39:32>(v11429)
  t1128 = extract<31:24>(v11429)
  t1129 = extract<23:16>(v11429)
  t1130 = extract<15:8>(v11429)
  t1131 = ((((v11571 == 0) ? 0x1 : 0x0) | 0x1) & 0xc7)
  t1132 = zext<?>(v11589)
  t1133 = extract<63:56>(v11591)
  t1134 = extract<55:48>(v11591)
  t1135 = extract<47:40>(v11591)
  t1136 = extract<39:32>(v11591)
  t1137 = extract<31:24>(v11590)
  t1138 = extract<23:16>(v11590)
  t1139 = extract<15:8>(v11590)
  t1140 = extract<63:56>(v11604)
  t1141 = extract<55:48>(v11604)
  t1142 = extract<47:40>(v11604)
  t1143 = extract<39:32>(v11604)
  t1144 = extract<63:56>(v11626)
  t1145 = extract<55:48>(v11626)
  t1146 = extract<47:40>(v11626)
  t1147 = extract<39:32>(v11626)
  t1148 = extract<31:24>(v11626)
  t1149 = extract<23:16>(v11626)
  t1150 = extract<15:8>(v11626)
  t1151 = extract<31:0>(v11667)
  t1152 = (v11669 & 0x18abba7)
  t1153 = (v11672 + v11672)
  t1154 = extract<31:0>((v11667 + v11665))
  t1155 = (v11689 & 0x3ffffff)
  t1156 = -(v11680)
  t1157 = extract<31:0>((v11667 + v11703))
  t1158 = (v11711 + 0x18abba7)
  t1159 = (v11714 & 0x3ffffff)
  t1160 = (extract<31:0>(v11742) & 0x13805ce)
  t1161 = (v11694 - 0x18abba7)
  t1162 = (v11723 - v11694)
  t1163 = (extract<31:0>(v11733) + extract<31:0>(v11772))
  t1164 = extract<31:0>((v11792 + v11800))
  t1165 = (v11802 - v11749)
  t1166 = (v11807 - extract<31:0>(v11789))
  t1167 = (v11802 & 0x3ffffff)
  t1168 = (v11816 & 0x3ffffff)
  t1169 = (extract<31:0>(v11870) & 0x169)
  t1170 = (v11843 - 0x29c02e7)
  t1171 = (v11791 & 0x3ffffff)
  t1172 = (extract<31:0>(v11916) & extract<31:0>(v11772))
  t1173 = (v11918 | extract<31:0>(v11900))
  t1174 = (v11851 - v11843)
  t1175 = (v11749 | extract<31:0>(v11789))
  t1176 = -(v11951)
  t1177 = (v11959 & 0x3ffffff)
  t1178 = (extract<31:0>(v11982) & extract<31:0>(v11789))
  t1179 = (v11984 | extract<31:0>(v11949))
  t1180 = (v11992 + v11877)
  t1181 = (v11926 + extract<31:0>(v11861))
  t1182 = (v12009 - v12000)
  t1183 = (v12018 + 0xb4)
  t1184 = extract<63:56>(v12052)
  t1185 = extract<55:48>(v12052)
  t1186 = extract<47:40>(v12052)
  t1187 = extract<39:32>(v12052)
  t1188 = extract<31:24>(v12052)
  t1189 = extract<23:16>(v12052)
  t1190 = extract<15:8>(v12052)
  t1191 = extract<63:56>(v12188)
  t1192 = extract<55:48>(v12188)
  t1193 = extract<47:40>(v12188)
  t1194 = extract<39:32>(v12188)
  t1195 = extract<31:24>(v12188)
  t1196 = extract<23:16>(v12188)
  t1197 = extract<15:8>(v12188)
  t1198 = (extract<31:0>(v12560) & 0x6bbe54)
  t1199 = (v12536 - v12529)
  t1200 = (extract<31:0>(v12590) | v12567)
  t1201 = (v12529 - v12494)
  t1202 = (extract<31:0>(v12551) + zext<?>(v12602))
  t1203 = (v12608 - v12592)
  t1204 = (v12627 + 0xffb5df2a)
  t1205 = extract<63:56>(v12716)
  t1206 = extract<55:48>(v12716)
  t1207 = extract<47:40>(v12716)
  t1208 = extract<39:32>(v12716)
  t1209 = extract<31:24>(v12716)
  t1210 = extract<23:16>(v12716)
  t1211 = extract<15:8>(v12716)
  t1212 = extract<63:56>(v12859)
  t1213 = extract<55:48>(v12859)
  t1214 = extract<47:40>(v12859)
  t1215 = extract<39:32>(v12859)
  t1216 = extract<31:24>(v12859)
  t1217 = extract<23:16>(v12859)
  t1218 = extract<15:8>(v12859)
  t1219 = extract<63:56>(v13172)
  t1220 = extract<55:48>(v13172)
  t1221 = extract<47:40>(v13172)
  t1222 = extract<39:32>(v13172)
  t1223 = extract<31:24>(v13172)
  t1224 = extract<23:16>(v13172)
  t1225 = extract<15:8>(v13172)
  t1226 = extract<63:56>(v13209)
  t1227 = extract<55:48>(v13209)
  t1228 = extract<47:40>(v13209)
  t1229 = extract<39:32>(v13209)
  t1230 = extract<31:24>(v13209)
  t1231 = extract<23:16>(v13209)
  t1232 = extract<15:8>(v13209)
  t1233 = extract<63:56>(v13273)
  t1234 = extract<55:48>(v13273)
  t1235 = extract<47:40>(v13273)
  t1236 = extract<39:32>(v13273)
  t1237 = extract<31:24>(v13273)
  t1238 = extract<23:16>(v13273)
  t1239 = extract<15:8>(v13273)
  t1240 = extract<31:0>(bvurem(concat(v7207, v7206), zext<?>(v7172)))
  t1241 = extract<63:56>(v13476)
  t1242 = extract<55:48>(v13476)
  t1243 = extract<47:40>(v13476)
  t1244 = extract<39:32>(v13476)
  t1245 = extract<31:24>(v13476)
  t1246 = extract<23:16>(v13476)
  t1247 = extract<15:8>(v13476)
  t1248 = (v13497 & 0x7fff)
  t1249 = (v13500 << 0x2)
  t1250 = (v13516 & 0xfff8000)
  t1251 = extract<31:0>((v13509 + (v13522 * 0x4)))
  t1252 = (v13529 >> 0x1)
  t1253 = (extract<31:0>(bvurem(concat(v7207, v7206), zext<?>(v7172))) >> 0x1c)
  t1254 = (v13562 & 0x3)
  t1255 = (v13529 - v13508)
  t1256 = extract<31:0>((v13571 + (v13555 * 0x4)))
  t1257 = (v13586 + zext<?>(v13580))
  t1258 = (v13589 << 0x1d)
  t1259 = (v13600 | v13545)
  t1260 = extract<31:0>((v13609 + v13536))
  t1261 = (v13608 & extract<31:0>(v13536))
  t1262 = (v13618 - v13621)
  t1263 = extract<31:0>(v13532)
  t1264 = (v13649 & 0x7fffffff)
  t1265 = (v13608 & 0x7ffffffe)
  t1266 = extract<31:24>(v13692)
  t1267 = extract<23:16>(v13692)
  t1268 = extract<15:8>(v13692)
  t1269 = (v13618 & 0x7fffffff)
  t1270 = extract<31:24>(v13709)
  t1271 = extract<23:16>(v13709)
  t1272 = extract<15:8>(v13709)
  t1273 = (v13631 & 0x7fffffff)
  t1274 = extract<31:24>(v13724)
  t1275 = extract<23:16>(v13724)
  t1276 = extract<15:8>(v13724)
  t1277 = extract<31:0>(v13777)
  t1278 = (v13803 & 0x30460cb9)
  t1279 = (v13806 + v13806)
  t1280 = (0x30460cb9 + extract<31:0>(v13777))
  t1281 = -(v13814)
  t1282 = (v13832 + extract<31:0>(v13777))
  t1283 = (v13841 + 0x30460cb9)
  t1284 = (v13859 & 0x7fffffff)
  t1285 = (v13823 & 0x7fffffff)
  t1286 = (v13850 & 0x7fffffff)
  t1287 = extract<63:56>(v13881)
  t1288 = extract<55:48>(v13881)
  t1289 = extract<47:40>(v13881)
  t1290 = extract<39:32>(v13881)
  t1291 = extract<31:24>(v13880)
  t1292 = extract<23:16>(v13880)
  t1293 = extract<15:8>(v13880)
  t1294 = (v13880 - v13870)
  t1295 = (extract<31:0>(v13671) * 0x7ea090)
  t1296 = (extract<31:0>(v13685) * 0x42dab0)
  t1297 = (v13921 + v13916)
  t1298 = (extract<31:0>(v13935) + v13926)
  t1299 = (v13787 - v13752)
  t1300 = ((extract<31:0>(v13960) + v13942) + zext<?>(v13969))
  t1301 = (v13724 >> 0xf)
  t1302 = (v13589 >> 0x2)
  t1303 = (v13709 - v13692)
  t1304 = (v13709 - v13724)
  t1305 = (((extract<7:0>(v14005) + extract<7:0>(v13998)) + zext<?>(v14026)) - ((extract<7:0>(v14005) & extract<7:0>(v13998)) + zext<?>(v14042)))
  t1306 = zext<?>(v14056)
  t1307 = (v14057 << 0x10)
  t1308 = (v14060 | v13988)
  t1309 = (v14068 & 0x3ffff)
  t1310 = (v14076 * 0x18e353)
  t1311 = (v13794 - v13787)
  t1312 = ((v14084 + v13975) + zext<?>(v14091))
  t1313 = (v14097 << 0xf)
  t1314 = (extract<31:0>(v13953) | v14108)
  t1315 = (v14097 << 0x10)
  t1316 = (extract<31:0>(v14124) | v14133)
  t1317 = (v14116 & 0x7fffffff)
  t1318 = (v14141 & 0x69d27138)
  t1319 = (v13870 - v13862)
  t1320 = ((v14116 + 0x34e9389c) + zext<?>(v14171))
  t1321 = (v14177 - extract<31:0>(v13914))
  t1322 = (v14188 - v14161)
  t1323 = (v14197 & 0x7fffffff)
  t1324 = (v14177 & 0x7fffffff)
  t1325 = (v14097 >> 0x10)
  t1326 = (v14232 - v14153)
  t1327 = (v14224 - v14232)
  t1328 = extract<63:56>(v14274)
  t1329 = extract<55:48>(v14274)
  t1330 = extract<47:40>(v14274)
  t1331 = extract<39:32>(v14274)
  t1332 = extract<31:24>(v14274)
  t1333 = extract<23:16>(v14274)
  t1334 = extract<15:8>(v14274)
  t1335 = extract<63:56>(v14287)
  t1336 = extract<55:48>(v14287)
  t1337 = extract<47:40>(v14287)
  t1338 = extract<39:32>(v14287)
  t1339 = extract<31:24>(v14287)
  t1340 = extract<23:16>(v14287)
  t1341 = extract<15:8>(v14287)
  t1342 = extract<63:56>(v14313)
  t1343 = extract<55:48>(v14313)
  t1344 = extract<47:40>(v14313)
  t1345 = extract<39:32>(v14313)
  t1346 = extract<31:24>(v14313)
  t1347 = extract<23:16>(v14313)
  t1348 = extract<15:8>(v14313)
  t1349 = extract<63:56>(v14339)
  t1350 = extract<55:48>(v14339)
  t1351 = extract<47:40>(v14339)
  t1352 = extract<39:32>(v14339)
  t1353 = extract<31:24>(v14339)
  t1354 = extract<23:16>(v14339)
  t1355 = extract<15:8>(v14339)
  t1356 = extract<63:56>(v14352)
  t1357 = extract<55:48>(v14352)
  t1358 = extract<47:40>(v14352)
  t1359 = extract<39:32>(v14352)
  t1360 = extract<31:24>(v14352)
  t1361 = extract<23:16>(v14352)
  t1362 = extract<15:8>(v14352)
  t1363 = extract<63:56>(v14376)
  t1364 = extract<55:48>(v14376)
  t1365 = extract<47:40>(v14376)
  t1366 = extract<39:32>(v14376)
  t1367 = extract<31:24>(v14376)
  t1368 = extract<23:16>(v14376)
  t1369 = extract<15:8>(v14376)
  t1370 = extract<63:56>(v14389)
  t1371 = extract<55:48>(v14389)
  t1372 = extract<47:40>(v14389)
  t1373 = extract<39:32>(v14389)
  t1374 = extract<31:24>(v14389)
  t1375 = extract<23:16>(v14389)
  t1376 = extract<15:8>(v14389)
  t1377 = extract<63:56>(v14402)
  t1378 = extract<55:48>(v14402)
  t1379 = extract<47:40>(v14402)
  t1380 = extract<39:32>(v14402)
  t1381 = extract<31:24>(v14402)
  t1382 = extract<23:16>(v14402)
  t1383 = extract<15:8>(v14402)
  t1384 = (v14161 | extract<31:0>(v13914))
  t1385 = -(v14417)
  t1386 = (v14425 & 0x7fffffff)
  t1387 = ((extract<7:0>(v14240) + zext<?>(v14250)) - (((((~(v13908) & ~(v13912)) == 1) ? 0x1 : 0x0) & ((v14439 == 1) ? 0x1 : 0x0)) | (((~(v14266) & ~(v14270)) == 1) ? 0x1 : 0x0)))
  t1388 = zext<?>(v14474)
  t1389 = extract<63:56>(v14568)
  t1390 = extract<55:48>(v14568)
  t1391 = extract<47:40>(v14568)
  t1392 = extract<39:32>(v14568)
  t1393 = extract<31:24>(v14568)
  t1394 = extract<23:16>(v14568)
  t1395 = extract<15:8>(v14568)
  t1396 = extract<63:56>(v14597)
  t1397 = extract<55:48>(v14597)
  t1398 = extract<47:40>(v14597)
  t1399 = extract<39:32>(v14597)
  t1400 = extract<31:24>(v14597)
  t1401 = extract<23:16>(v14597)
  t1402 = extract<15:8>(v14597)
  t1403 = extract<7:0>(v14876)
  t1404 = (0x2 * extract<7:0>(v14876))
  t1405 = (0x3 * extract<7:0>(v14876))
  t1406 = (0x4 * extract<7:0>(v14876))
  t1407 = (0x5 * extract<7:0>(v14876))
  t1408 = (0x6 * extract<7:0>(v14876))
  t1409 = (0x7 * extract<7:0>(v14876))
  t1410 = (0x8 * extract<7:0>(v14876))
  t1411 = (0x9 * extract<7:0>(v14876))
  t1412 = (0xa * extract<7:0>(v14876))
  t1413 = (0xb * extract<7:0>(v14876))
  t1414 = (0xc * extract<7:0>(v14876))
  t1415 = (0xd * extract<7:0>(v14876))
  t1416 = (0xe * extract<7:0>(v14876))
  t1417 = (0xf * extract<7:0>(v14876))
  t1418 = (0x10 * extract<7:0>(v14876))
  t1419 = (0x11 * extract<7:0>(v14876))
  t1420 = (0x12 * extract<7:0>(v14876))
  t1421 = (0x13 * extract<7:0>(v14876))
  t1422 = (0x14 * extract<7:0>(v14876))
  t1423 = (0x15 * extract<7:0>(v14876))
  t1424 = (0x16 * extract<7:0>(v14876))
  t1425 = (0x17 * extract<7:0>(v14876))
  t1426 = (0x18 * extract<7:0>(v14876))
  t1427 = (0x19 * extract<7:0>(v14876))
  t1428 = (0x1a * extract<7:0>(v14876))
  t1429 = (0x1b * extract<7:0>(v14876))
  t1430 = (0x1c * extract<7:0>(v14876))
  t1431 = (0x1d * extract<7:0>(v14876))
  t1432 = (0x1e * extract<7:0>(v14876))
  t1433 = (0x1f * extract<7:0>(v14876))
  t1434 = (0x20 * extract<7:0>(v14876))
  t1435 = (0x21 * extract<7:0>(v14876))
  t1436 = (0x22 * extract<7:0>(v14876))
  t1437 = (0x23 * extract<7:0>(v14876))
  t1438 = (0x24 * extract<7:0>(v14876))
  t1439 = (0x25 * extract<7:0>(v14876))
  t1440 = (0x26 * extract<7:0>(v14876))
  t1441 = (0x27 * extract<7:0>(v14876))
  t1442 = (0x28 * extract<7:0>(v14876))
  t1443 = (0x29 * extract<7:0>(v14876))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180896bef: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e50f2c: mov rbp, rsp
    rbp = v2783;

    // 0x180e50f36: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180e50f3e: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x180e50f56: mov rax, rcx
    rax = v2807;

    // 0x180e50f59: mov r8, rcx
    r8 = v2807;

    // 0x180e50f6b: mov rsi, rax
    rsi = v2859;

    // 0x180e50f75: mov rsi, r8
    rsi = v2833;

    // 0x180e50f9f: mov rbx, r9
    rbx = v2939;

    // 0x180e50fac: mov rsi, r8
    rsi = v2833;

    // 0x180e50fb6: mov rcx, r8
    rcx = v2959;

    // 0x180e50fbd: mov rax, r8
    rax = v2959;

    // 0x180e50fc4: shr rax, cl
    rax = v2974;

    // 0x180e50fd1: mov r10, rsi
    r10 = v2950;

    // 0x180e50fd4: mov r11, rsi
    r11 = v2950;

    // 0x180e50fde: mov rcx, r10
    rcx = v3001;

    // 0x180e50fe5: mov r14, r10
    r14 = v3001;

    // 0x180e50fec: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x180e51023: mov r8, r11
    r8 = v2992;

    // 0x180e5102d: mov rcx, r8
    rcx = v3092;

    // 0x180e51034: mov r9, r8
    r9 = v3092;

    // 0x180e51067: mov r8, r11
    r8 = v2992;

    // 0x180e5106a: mov r13, r11
    r13 = v2992;

    // 0x180e51078: mov rcx, r8
    rcx = v3188;

    // 0x180e5107f: mov r9, r8
    r9 = v3188;

    // 0x180e510c0: mov r15, rcx
    r15 = v3249;

    // 0x180e510e5: mov rsi, rdx
    rsi = v2805;

    // 0x180e510e8: mov r8, rdx
    r8 = v2805;

    // 0x180e510eb: xor r8, rdi
    r8 = v3324;

    // 0x180e510f2: mov rcx, r8
    rcx = v3337;

    // 0x180e510f9: mov rax, r8
    rax = v3337;

    // 0x180e51106: mov r8, rdx
    r8 = v2805;

    // 0x180e51113: xor r8, r10
    r8 = v3375;

    // 0x180e5111a: mov rcx, r8
    rcx = v3384;

    // 0x180e51121: mov rdx, r8
    rdx = v3384;

    // 0x180e51136: mov rdi, rsi
    rdi = v3326;

    // 0x180e51143: xor rdi, r8
    rdi = v3430;

    // 0x180e5114a: mov rcx, rdi
    rcx = v3439;

    // 0x180e51151: mov r10, rdi
    r10 = v3439;

    // 0x180e51172: mov r8, rsi
    r8 = v3326;

    // 0x180e51183: xor r8, r10
    r8 = v3508;

    // 0x180e5118a: mov rcx, r8
    rcx = v3517;

    // 0x180e51191: mov r11, r8
    r11 = v3517;

    // 0x180e511bc: sub r8, r12
    r8 = v3575;

    // 0x180e511bf: imul r8, r9
    r8 = v3583;

    // 0x180e511f7: xor rsi, r8
    rsi = v3661;

    // 0x180e511fe: mov rcx, rsi
    rcx = v3670;

    // 0x180e51205: mov r11, rsi
    r11 = v3670;

    // 0x180e51237: mov rdx, rax
    rdx = v3741;

    // 0x180e51248: mov rdi, r13
    rdi = v3168;

    // 0x180e51252: mov rcx, rdi
    rcx = v3772;

    // 0x180e51259: mov r8, rdi
    r8 = v3772;

    // 0x180e51271: sub r8, r10
    r8 = v3812;

    // 0x180e51285: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x180e51289: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;

    // 0x180e5129b: mov r11, r8
    r11 = v3847;

    // 0x180e5129e: xor r11, rsi
    r11 = t1;

    // 0x180e512a1: imul r11, rsi
    r11 = t2;

    // 0x180e512a5: mov rcx, r11
    rcx = v3860;

    // 0x180e512a8: shr rcx, 0x3c
    rcx = t3;

    // 0x180e512ac: mov rax, r11
    rax = v3860;

    // 0x180e512af: shr rax, 0x20
    rax = t4;

    // 0x180e512b3: shr rax, cl
    rax = t5;

    // 0x180e512b6: add rdi, r10
    rdi = v3819;

    // 0x180e512b9: xor rax, r11
    rax = t6;

    // 0x180e512bc: imul rax, rsi
    rax = t7;

    // 0x180e512ca: mov r10, r8
    r10 = v3847;

    // 0x180e512cd: xor r10, rsi
    r10 = t8;

    // 0x180e512d0: imul r10, rsi
    r10 = t9;

    // 0x180e512d4: mov rcx, r10
    rcx = v3919;

    // 0x180e512d7: shr rcx, 0x3c
    rcx = t10;

    // 0x180e512db: mov r11, r10
    r11 = v3919;

    // 0x180e512de: shr r11, 0x20
    r11 = t11;

    // 0x180e512e2: shr r11, cl
    r11 = t12;

    // 0x180e512e5: xor r11, r10
    r11 = t13;

    // 0x180e512e8: imul r11, rsi
    r11 = t14;

    // 0x180e512ec: xor r11, rax
    r11 = t15;

    // 0x180e512f9: xor r10, r11
    r10 = t16;

    // 0x180e51306: mov r11, r8
    r11 = v3847;

    // 0x180e51309: xor r11, rsi
    r11 = t17;

    // 0x180e5130c: imul r11, rsi
    r11 = t18;

    // 0x180e51310: mov rcx, r11
    rcx = v3986;

    // 0x180e51313: shr rcx, 0x3c
    rcx = t19;

    // 0x180e51317: mov rbx, r11
    rbx = v3986;

    // 0x180e5131a: shr rbx, 0x20
    rbx = t20;

    // 0x180e5131e: shr rbx, cl
    rbx = t21;

    // 0x180e51321: xor rbx, r11
    rbx = t22;

    // 0x180e51324: imul rbx, rsi
    rbx = t23;

    // 0x180e51328: xor rbx, rax
    rbx = t24;

    // 0x180e51335: xor rcx, rbx
    rcx = t25;

    // 0x180e51338: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3023;

    // 0x180e51350: sub rsi, rdi
    rsi = v4064;

    // 0x180e51353: imul rsi, r11
    rsi = v4066;

    // 0x180e51357: or rcx, r10
    rcx = t26;

    // 0x180e5135a: sete bl
    rbx = t27;

    // 0x180e51367: mov r11, r8
    r11 = v3847;

    // 0x180e5136a: xor r11, r10
    r11 = t28;

    // 0x180e5136d: imul r11, r10
    r11 = t29;

    // 0x180e51371: mov rcx, r11
    rcx = v4098;

    // 0x180e51374: shr rcx, 0x3c
    rcx = t30;

    // 0x180e51378: mov r14, r11
    r14 = v4098;

    // 0x180e5137b: shr r14, 0x20
    r14 = t31;

    // 0x180e5137f: shr r14, cl
    r14 = t32;

    // 0x180e51382: xor r14, r11
    r14 = t33;

    // 0x180e51385: imul r14, r10
    r14 = t34;

    // 0x180e51389: and r9b, bl
    r9 = t35;

    // 0x180e5138c: xor r14, rax
    r14 = t36;

    // 0x180e5139f: sete r10b
    r10 = t37;

    // 0x180e513a3: mov r11, r10
    r11 = v4169;

    // 0x180e513b0: xor r8, r10
    r8 = t38;

    // 0x180e513b3: imul r8, r10
    r8 = t39;

    // 0x180e513b7: mov rcx, r8
    rcx = v4182;

    // 0x180e513ba: shr rcx, 0x3c
    rcx = t40;

    // 0x180e513be: mov rbx, r8
    rbx = v4182;

    // 0x180e513c1: shr rbx, 0x20
    rbx = t41;

    // 0x180e513c5: shr rbx, cl
    rbx = t42;

    // 0x180e513c8: movzx ecx, r9b
    rcx = t43;

    // 0x180e513cc: and r11d, ecx
    r11 = t44;

    // 0x180e513d3: xor rbx, r8
    rbx = t45;

    // 0x180e513d6: imul rbx, r10
    rbx = t46;

    // 0x180e513da: xor rbx, rax
    rbx = t47;

    // 0x180e513e4: mov rax, rbx
    rax = v4245;

    // 0x180e513e7: sub rax, rdi
    rax = v4263;

    // 0x180e513ea: sub rax, rsi
    rax = t48;

    // 0x180e513f7: add r8, rax
    r8 = t49;

    // 0x180e513fa: imul r8, r11
    r8 = t50;

    // 0x180e5140b: mov r9, rdx
    r9 = v4042;

    // 0x180e5140e: seta r11b
    r11 = t51;

    // 0x180e51412: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180e51424: mov r14, rdx
    r14 = v4309;

    // 0x180e51427: xor r14, rbx
    r14 = t52;

    // 0x180e5142a: imul r14, rbx
    r14 = t53;

    // 0x180e5142e: mov rcx, r14
    rcx = v4322;

    // 0x180e51431: shr rcx, 0x3c
    rcx = t54;

    // 0x180e51435: mov rax, r14
    rax = v4322;

    // 0x180e51438: shr rax, 0x20
    rax = t55;

    // 0x180e5143c: shr rax, cl
    rax = t56;

    // 0x180e5143f: lea r10, [rsi + r8]
    r10 = t57;

    // 0x180e5144d: sub r15, r10
    r15 = t58;

    // 0x180e51450: sub r15, rdi
    r15 = v4355;

    // 0x180e51453: xor rax, r14
    rax = t59;

    // 0x180e51456: imul rax, rbx
    rax = t60;

    // 0x180e51464: mov r12, rdx
    r12 = v4309;

    // 0x180e51467: xor r12, r14
    r12 = t61;

    // 0x180e5146a: imul r12, r14
    r12 = t62;

    // 0x180e5146e: mov rcx, r12
    rcx = v4393;

    // 0x180e51471: shr rcx, 0x3c
    rcx = t63;

    // 0x180e51475: mov rbx, r12
    rbx = v4393;

    // 0x180e51478: shr rbx, 0x20
    rbx = t64;

    // 0x180e5147c: shr rbx, cl
    rbx = t65;

    // 0x180e5147f: xor rbx, r12
    rbx = t66;

    // 0x180e51482: imul rbx, r14
    rbx = t67;

    // 0x180e51486: xor rbx, rax
    rbx = t68;

    // 0x180e51493: mov r12, rdx
    r12 = v4309;

    // 0x180e51496: xor r12, r14
    r12 = t69;

    // 0x180e51499: imul r12, r14
    r12 = t70;

    // 0x180e5149d: mov rcx, r12
    rcx = v4451;

    // 0x180e514a0: shr rcx, 0x3c
    rcx = t71;

    // 0x180e514a4: mov r13, r12
    r13 = v4451;

    // 0x180e514a7: shr r13, 0x20
    r13 = t72;

    // 0x180e514ab: shr r13, cl
    r13 = t73;

    // 0x180e514b8: xor rcx, rbx
    rcx = t74;

    // 0x180e514bb: xor r13, r12
    r13 = t75;

    // 0x180e514be: imul r13, r14
    r13 = t76;

    // 0x180e514c2: xor r13, rax
    r13 = t77;

    // 0x180e514cf: xor rbx, r13
    rbx = t78;

    // 0x180e514e0: or rbx, rcx
    rbx = t79;

    // 0x180e514e3: sete bl
    rbx = t80;

    // 0x180e514f0: mov r9, rdx
    r9 = v4309;

    // 0x180e514f3: xor r9, r14
    r9 = t81;

    // 0x180e514f6: imul r9, r14
    r9 = t82;

    // 0x180e514fa: mov rcx, r9
    rcx = v4551;

    // 0x180e514fd: shr rcx, 0x3c
    rcx = t83;

    // 0x180e51501: mov r12, r9
    r12 = v4551;

    // 0x180e51504: shr r12, 0x20
    r12 = t84;

    // 0x180e51508: shr r12, cl
    r12 = t85;

    // 0x180e5150b: xor r12, r9
    r12 = t86;

    // 0x180e5150e: imul r12, r14
    r12 = t87;

    // 0x180e51512: and bl, r11b
    rbx = t88;

    // 0x180e51515: xor r12, rax
    r12 = t89;

    // 0x180e51528: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2946;

    // 0x180e5152c: mov r9, qword ptr [rbp - 0x10]
    r9 = v3277;

    // 0x180e51530: lea rcx, [r9 + rcx]
    rcx = v4622;

    // 0x180e51538: sete r14b
    r14 = t90;

    // 0x180e51546: xor rdx, r9
    rdx = t91;

    // 0x180e51549: imul rdx, r9
    rdx = t92;

    // 0x180e5154d: mov rcx, rdx
    rcx = v4650;

    // 0x180e51550: shr rcx, 0x3c
    rcx = t93;

    // 0x180e51554: mov r11, rdx
    r11 = v4650;

    // 0x180e51557: shr r11, 0x20
    r11 = t94;

    // 0x180e5155b: shr r11, cl
    r11 = t95;

    // 0x180e51564: xor r11, rdx
    r11 = t96;

    // 0x180e51567: imul r11, r9
    r11 = t97;

    // 0x180e5156b: xor r11, rax
    r11 = t98;

    // 0x180e5156e: sub r11, rdi
    r11 = v4699;

    // 0x180e51571: sub r11, rsi
    r11 = t99;

    // 0x180e51574: sub r11, r8
    r11 = t100;

    // 0x180e51577: sub r11, r15
    r11 = v4722;

    // 0x180e51584: add rax, r11
    rax = t101;

    // 0x180e51587: mov r11, qword ptr [rbp - 0x50]
    r11 = v2673;

    // 0x180e5158b: mov rcx, qword ptr [r11]
    rcx = v2710;

    // 0x180e51595: add rdi, rcx
    rdi = v4750;

    // 0x180e51598: add rdi, r10
    rdi = t102;

    // 0x180e5159b: add rdi, r15
    rdi = v4771;

    // 0x180e515a8: add rcx, rdi
    rcx = t103;

    // 0x180e515af: add rcx, rax
    rcx = v4789;

    // 0x180e515b2: mov r10, rcx
    r10 = v4801;

    // 0x180e515cd: mov rcx, qword ptr [r11 + 8]
    rcx = v2059;

    // 0x180e515d1: sub rax, rcx
    rax = t104;

    // 0x180e515d4: imul rax, qword ptr [rbp - 0x48]
    rax = v4832;

    // 0x180e515d9: sub rdx, rcx
    rdx = t104;

    // 0x180e515dc: sub rdx, rax
    rdx = t105;

    // 0x180e515df: imul rdx, qword ptr [rbp - 0x60]
    rdx = t106;

    // 0x180e515e4: add rdx, rax
    rdx = t107;

    // 0x180e515e7: or r14, r13
    r14 = v4525;

    // 0x180e515ee: add rcx, rdx
    rcx = t108;

    // 0x180e515f1: neg rdx
    rdx = t109;

    // 0x180e515f8: add rdx, rcx
    rdx = v4890;

    // 0x180e5160c: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2992;

    // 0x180e51610: mov rsi, rdi
    rsi = v4931;

    // 0x180e5161a: mov rcx, rsi
    rcx = v4942;

    // 0x180e51621: mov rdx, rsi
    rdx = v4942;

    // 0x180e5163f: mov rcx, rdi
    rcx = v4987;

    // 0x180e51646: mov r8, rdi
    r8 = v4987;

    // 0x180e51686: mov r14, qword ptr [rbp - 0x40]
    r14 = v3023;

    // 0x180e516a4: mov rax, qword ptr [r11 + 0x38]
    rax = v2050;

    // 0x180e516a8: add rax, rdi
    rax = t110;

    // 0x180e516ab: mov rsi, qword ptr [r11 + 0x50]
    rsi = v2234;

    // 0x180e516af: mov r15, r11
    r15 = v4748;

    // 0x180e516b2: add rsi, r10
    rsi = t111;

    // 0x180e516bc: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3249;

    // 0x180e516c0: or rsi, qword ptr [rbp - 0x20]
    rsi = v3741;

    // 0x180e516d9: mov rsi, rdx
    rsi = v5079;

    // 0x180e516e0: mov r11, r13
    r11 = v5060;

    // 0x180e516f5: mov r10, qword ptr [r15 + 0x78]
    r10 = v2048;

    // 0x180e516fd: mov r10, qword ptr [r15 + 0x80]
    r10 = v2049;

    // 0x180e5170b: mov r10, qword ptr [r15 + 0xa0]
    r10 = v2055;

    // 0x180e51719: mov r10, qword ptr [r15 + 0xb8]
    r10 = v2054;

    // 0x180e51724: mov r10, qword ptr [r15 + 0xc0]
    r10 = v2398;

    // 0x180e51732: mov r10, qword ptr [r15 + 0x120]
    r10 = v2058;

    // 0x180e5173d: mov r10, qword ptr [rbp - 0x28]
    r10 = v3591;

    // 0x180e51741: mov r15, qword ptr [rbp - 8]
    r15 = v3326;

    // 0x180e51745: mov r12, qword ptr [rbp - 0x30]
    r12 = v4626;

    // 0x180e517a9: sub rax, rcx
    rax = v5101;

    // 0x180e517ac: add rcx, r9
    rcx = v5081;

    // 0x180e517bc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4046;

    // 0x180e517c0: or rsi, qword ptr [rbp - 0x60]
    rsi = t112;

    // 0x180e517c8: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4872;

    // 0x180e517cc: or rcx, rsi
    rcx = v5489;

    // 0x180e517d6: imul rax, rcx
    rax = t113;

    // 0x180e517da: add rdx, rax
    rdx = t114;

    // 0x180e51816: mov r9, qword ptr [rbp - 0x80]
    r9 = v5255;

    // 0x180e5181a: mov edx, r9d
    rdx = t115;

    // 0x180e5181d: and edx, ecx
    rdx = t116;

    // 0x180e5181f: add edx, edx
    rdx = t117;

    // 0x180e51821: lea r12d, [rcx + r9]
    r12 = t118;

    // 0x180e51825: mov eax, r12d
    rax = t118;

    // 0x180e51828: sub r12d, edx
    r12 = t119;

    // 0x180e5182b: mov rsi, r9
    rsi = v5588;

    // 0x180e5182e: shr rsi, 0x1a
    rsi = t120;

    // 0x180e51832: mov rdx, rcx
    rdx = v5580;

    // 0x180e51839: and esi, edx
    rsi = t121;

    // 0x180e5183b: xor rdi, r9
    rdi = t122;

    // 0x180e51842: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5216;

    // 0x180e51846: sub rdx, rdi
    rdx = t123;

    // 0x180e5184d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3741;

    // 0x180e51855: mov r13, rdi
    r13 = v5691;

    // 0x180e51858: mov ebx, r9d
    rbx = t124;

    // 0x180e51860: and ebx, edx
    rbx = t125;

    // 0x180e51862: and eax, edx
    rax = t126;

    // 0x180e51864: and r12d, edx
    r12 = t127;

    // 0x180e51867: mov r8, r9
    r8 = v5588;

    // 0x180e5186a: shr r8, 0x1b
    r8 = t128;

    // 0x180e5186e: mov rdi, rcx
    rdi = v5580;

    // 0x180e51875: lea r15d, [rdi + r8]
    r15 = t129;

    // 0x180e51879: and r8d, edx
    r8 = t130;

    // 0x180e51881: seta r10b
    r10 = t131;

    // 0x180e5188b: seta r11b
    r11 = t132;

    // 0x180e5188f: add r15d, r10d
    r15 = t133;

    // 0x180e51892: mov ebx, r15d
    rbx = t133;

    // 0x180e51895: sub r15d, esi
    r15 = t134;

    // 0x180e51898: sub r15d, r11d
    r15 = t135;

    // 0x180e5189b: mov r14d, r15d
    r14 = t135;

    // 0x180e5189e: shl r15, 0x1b
    r15 = t136;

    // 0x180e518a2: or r12, r15
    r12 = t137;

    // 0x180e518a5: mov r15, r9
    r15 = v5588;

    // 0x180e518a8: shr r9, 0x35
    r9 = t138;

    // 0x180e518ac: mov rax, rcx
    rax = v5580;

    // 0x180e518b3: and r9d, ecx
    r9 = t139;

    // 0x180e518bb: and ebx, ecx
    rbx = t140;

    // 0x180e518bd: and r14d, ecx
    r14 = t141;

    // 0x180e518c0: shr r15, 0x36
    r15 = t142;

    // 0x180e518cd: seta dl
    rdx = t143;

    // 0x180e518d0: add edi, r10d
    rdi = t144;

    // 0x180e518db: sete cl
    rcx = t145;

    // 0x180e518de: and ecx, r10d
    rcx = t146;

    // 0x180e518e1: or ecx, edx
    rcx = t147;

    // 0x180e518e8: seta dl
    rdx = t148;

    // 0x180e518eb: add esi, r11d
    rsi = t149;

    // 0x180e518ee: neg esi
    rsi = t150;

    // 0x180e518f8: sete dil
    rdi = t151;

    // 0x180e518fc: and edi, r11d
    rdi = t152;

    // 0x180e518ff: or edi, edx
    rdi = t153;

    // 0x180e51901: add edi, r9d
    rdi = t154;

    // 0x180e51904: add eax, r15d
    rax = t155;

    // 0x180e51907: add eax, ecx
    rax = t156;

    // 0x180e51909: sub eax, edi
    rax = t157;

    // 0x180e5190b: shl rax, 0x36
    rax = t158;

    // 0x180e51919: and r12, r15
    r12 = t159;

    // 0x180e5191c: or r12, rax
    r12 = t160;

    // 0x180e5191f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5650;

    // 0x180e51923: mov rsi, r13
    rsi = v5695;

    // 0x180e51926: lea rax, [rcx + r13]
    rax = v6076;

    // 0x180e5192a: mov r13, r12
    r13 = v6069;

    // 0x180e5192d: sub r13, rax
    r13 = t161;

    // 0x180e51935: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5281;

    // 0x180e51939: sub rdx, rcx
    rdx = t162;

    // 0x180e51940: mov rcx, rsi
    rcx = v6078;

    // 0x180e51943: add rcx, r13
    rcx = v6092;

    // 0x180e51946: sub rdx, rcx
    rdx = v6098;

    // 0x180e51949: mov rsi, rcx
    rsi = v6119;

    // 0x180e5194c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5670;

    // 0x180e51950: sub rcx, rsi
    rcx = v6137;

    // 0x180e51953: add r13, rax
    r13 = v6080;

    // 0x180e51956: imul rdx, qword ptr [rbp - 8]
    rdx = t163;

    // 0x180e5195b: sub rcx, rdx
    rcx = t164;

    // 0x180e5195e: add r13, rdx
    r13 = t165;

    // 0x180e51966: add r13, rcx
    r13 = v6167;

    // 0x180e51992: mov r15, qword ptr [rbp - 0x88]
    r15 = v5268;

    // 0x180e5199c: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5229;

    // 0x180e519a3: sub rsi, r11
    rsi = t166;

    // 0x180e519b0: add rsi, rdx
    rsi = t167;

    // 0x180e519b3: mov rax, qword ptr [rbp - 0x20]
    rax = v3741;

    // 0x180e519d0: mov rdi, r15
    rdi = v6215;

    // 0x180e519d7: mov r10, r8
    r10 = v6207;

    // 0x180e51a37: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6247;

    // 0x180e51a3b: add r11, rdi
    r11 = v6217;

    // 0x180e51a47: mov r8, qword ptr [rbp - 0x58]
    r8 = v3249;

    // 0x180e51a4f: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5242;

    // 0x180e51a56: add rdx, r9
    rdx = t168;

    // 0x180e51a59: sub rdx, rax
    rdx = v6498;

    // 0x180e51a5c: imul rdx, qword ptr [rbp - 8]
    rdx = t169;

    // 0x180e51a61: sub rsi, rdi
    rsi = v6237;

    // 0x180e51a64: sub rsi, rax
    rsi = v6518;

    // 0x180e51a67: add rax, r11
    rax = v6458;

    // 0x180e51a6a: sub rsi, rdx
    rsi = t170;

    // 0x180e51a6d: add rax, rdx
    rax = t171;

    // 0x180e51a7a: add rdx, rax
    rdx = t172;

    // 0x180e51a7d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4872;

    // 0x180e51a85: add rdx, rsi
    rdx = v6560;

    // 0x180e51a88: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2992;

    // 0x180e51a8c: sub rdi, r9
    rdi = t173;

    // 0x180e51a93: add rdi, r9
    rdi = v6496;

    // 0x180e51a96: mov rax, qword ptr [rbp - 0x28]
    rax = v5650;

    // 0x180e51a9a: sub r12, rax
    r12 = t174;

    // 0x180e51aa2: add rax, r12
    rax = v6604;

    // 0x180e51aa5: mov rcx, rax
    rcx = v6618;

    // 0x180e51aa8: mov rax, qword ptr [rbp - 0x10]
    rax = v6098;

    // 0x180e51aac: sub rax, r12
    rax = v6628;

    // 0x180e51aaf: imul rax, qword ptr [rbp - 0x98]
    rax = t175;

    // 0x180e51ab7: add rax, rcx
    rax = t176;

    // 0x180e51aba: mov r11, rax
    r11 = v6642;

    // 0x180e51abd: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3606;

    // 0x180e51ac4: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4245;

    // 0x180e51acb: sub r9, rsi
    r9 = t177;

    // 0x180e51ad8: add rax, r9
    rax = t178;

    // 0x180e51ae2: mov r9, rsi
    r9 = v6674;

    // 0x180e51af2: mov r10, qword ptr [rbp - 0x60]
    r10 = v4216;

    // 0x180e51af6: imul rax, r10
    rax = t179;

    // 0x180e51afa: add rsi, rax
    rsi = t180;

    // 0x180e51aff: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3719;

    // 0x180e51b0d: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x180e51b11: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4801;

    // 0x180e51b1c: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4910;

    // 0x180e51b28: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5531;

    // 0x180e51b59: or rax, r8
    rax = v6820;

    // 0x180e51b66: imul rcx, rax
    rcx = v6829;

    // 0x180e51b74: imul rdx, rax
    rdx = v6835;

    // 0x180e51b85: imul rax, qword ptr [rbp - 0x48]
    rax = v6843;

    // 0x180e51b9a: imul rsi, r10
    rsi = t181;

    // 0x180e51b9e: sub rdx, rsi
    rdx = t182;

    // 0x180e51bab: add rdi, rdx
    rdi = t183;

    // 0x180e51bb5: add rax, rsi
    rax = t184;

    // 0x180e51bb8: add rax, rdi
    rax = v6907;

    // 0x180e51bc5: add rcx, rax
    rcx = t185;

    // 0x180e51bc8: add rcx, qword ptr [rbp - 0xb0]
    rcx = t186;

    // 0x180e51bd6: pop rbp
    rbp = v2057;

    // 0x1803a6930: mov rsp, r12
    rsp = v6724;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6739;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6752;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6179;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6574;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6596;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6650;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18000fc45: mov r8, rcx
    r8 = v6981;

    // 0x18000fc52: mov r10, rdx
    r10 = v6983;

    // 0x18000fc55: imul r10, r9
    r10 = t187;

    // 0x18000fc59: mov rax, r10
    rax = v7087;

    // 0x18000fc5c: shr rax, 0x20
    rax = t188;

    // 0x18000fc60: mov rcx, r10
    rcx = v7087;

    // 0x18000fc63: shr rcx, 0x3c
    rcx = t189;

    // 0x18000fc67: shr rax, cl
    rax = t190;

    // 0x18000fc6a: xor rax, r10
    rax = t191;

    // 0x18000fc6d: imul rax, r9
    rax = t192;

    // 0x18000fc71: xor rax, rdx
    rax = t193;

    // 0x18000fc7e: imul rdx, rax
    rdx = t194;

    // 0x18000fc8c: xor rcx, rdx
    rcx = t195;

    // 0x18000fc99: imul rdx, rax
    rdx = t196;

    // 0x18000fca7: xor r10, rdx
    r10 = t197;

    // 0x18000fcb4: imul rdx, rax
    rdx = t198;

    // 0x18000fcc2: xor r11, rdx
    r11 = t199;

    // 0x18000fccf: imul rdx, rax
    rdx = t200;

    // 0x18000fcdd: xor rsi, rdx
    rsi = t201;

    // 0x18000fce0: mov r9, rcx
    r9 = v7142;

    // 0x18000fce8: mov rax, r9
    rax = v7194;

    // 0x18000fceb: mul r8
    rax = t202;
    rdx = t203;

    // 0x18000fcee: div r11
    rax = t204;
    rdx = t205;

    // 0x18000fcf3: mov r9, rdx
    r9 = v7212;

    // 0x18000fcfa: mov rax, r8
    rax = v7081;

    // 0x18000fcfd: mul r8
    rax = t206;
    rdx = t207;

    // 0x18000fd04: add rdx, rdi
    rdx = v7227;

    // 0x18000fd07: mov rbx, r10
    rbx = v7157;

    // 0x18000fd0a: shr rbx, cl
    rbx = t208;

    // 0x18000fd0d: add rdx, rdi
    rdx = v7235;

    // 0x18000fd10: div r11
    rax = t209;
    rdx = t210;

    // 0x18000fd13: mov r8, rdx
    r8 = v7261;

    // 0x18000fd19: mov r10, rbx
    r10 = v7245;

    // 0x18000fd1e: mov rax, r9
    rax = v7221;

    // 0x18000fd21: pop rbx
    rbx = v7001;

    // 0x18000fd22: pop rdi
    rdi = v6967;

    // 0x18000fd23: pop rsi
    rsi = v7009;

    // 0x18039013d: pop rax
    rax = t211;

    // 0x180390143: pop rax
    rax = v7276;

    // 0x18039025e: pop rbx
    rbx = v7278;

    // 0x18039025f: pop rax
    rax = v7353;

    // 0x1803901b4: pop rax
    rax = v7480;

    // 0x1800e8e8f: mov rax, qword ptr [r12]
    rax = v7907;

    // 0x1816a4cce: mov rbp, rsp
    rbp = v8000;

    // 0x1816a4cd8: mov r9, r12
    r9 = v7903;

    // 0x1816a4ce2: mov rax, qword ptr [r12]
    rax = v7940;

    // 0x1816a4ced: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v7628;

    // 0x1816a4cf5: mov r12, qword ptr [r12 + 0x198]
    r12 = v7961;

    // 0x1816a4d60: setb bl
    rbx = t212;

    // 0x1816a4d66: or bl, sil
    rbx = t212;

    // 0x1816a4d70: mov r11, r15
    r11 = v8174;

    // 0x1816a4d76: mov rsi, r11
    rsi = v8178;

    // 0x1816a4d8d: imul r8, r14
    r8 = v8198;

    // 0x1816a4d97: mov r8, r9
    r8 = v8022;

    // 0x1816a4d9a: mov r10, qword ptr [r9 + 8]
    r10 = v7281;

    // 0x1816a4dad: mov rax, qword ptr [r9 + 0x38]
    rax = v7263;

    // 0x1816a4db5: mov rax, qword ptr [r9 + 0x50]
    rax = v7464;

    // 0x1816a4dc0: mov rax, qword ptr [r9 + 0x78]
    rax = v7142;

    // 0x1816a4dc8: mov rax, qword ptr [r9 + 0x80]
    rax = v7261;

    // 0x1816a4dd3: mov r9, qword ptr [r9 + 0xa0]
    r9 = v6989;

    // 0x1816a4de1: mov rax, qword ptr [r8 + 0xb8]
    rax = v6993;

    // 0x1816a4def: mov rsi, qword ptr [r8 + 0xc8]
    rsi = v7221;

    // 0x1816a4dfd: mov rcx, qword ptr [r8 + 0xf0]
    rcx = v7477;

    // 0x1816a4e08: mov r13, qword ptr [r8 + 0xf8]
    r13 = v7003;

    // 0x1816a4e16: mov rbx, qword ptr [r8 + 0x120]
    rbx = v7284;

    // 0x1816a4e24: mov rcx, qword ptr [r8 + 0x138]
    rcx = v7013;

    // 0x1816a4e32: mov rsi, qword ptr [r8 + 0x170]
    rsi = v7641;

    // 0x1816a4e40: mov rsi, qword ptr [r8 + 0x178]
    rsi = v7023;

    // 0x1816a4e62: mov r8, r11
    r8 = v8178;

    // 0x1816a4e75: imul r9, r14
    r9 = v8437;

    // 0x1816a4e9a: mov r8, r11
    r8 = v8178;

    // 0x1816a4ead: imul r9, r14
    r9 = v8499;

    // 0x1816a4ed2: mov r8, r11
    r8 = v8178;

    // 0x1816a4ee5: imul r9, r14
    r9 = v8561;

    // 0x1816a4f0a: mov r8, r11
    r8 = v8178;

    // 0x1816a4f1d: imul r9, r14
    r9 = v8623;

    // 0x1816a4f42: mov r8, r11
    r8 = v8178;

    // 0x1816a4f55: imul r9, r14
    r9 = v8685;

    // 0x1816a4f7a: mov r8, r11
    r8 = v8178;

    // 0x1816a4f8d: imul r9, r14
    r9 = v8747;

    // 0x1816a4fb2: mov rdi, r11
    rdi = v8178;

    // 0x1816a4fc5: imul r8, r14
    r8 = v8809;

    // 0x1816a4fd9: mov rax, qword ptr [rbp - 0x60]
    rax = v8336;

    // 0x1816a4fee: mov rdi, r11
    rdi = v8178;

    // 0x1816a5001: imul r8, r14
    r8 = v8873;

    // 0x1816a5026: mov rsi, r11
    rsi = v8178;

    // 0x1816a5063: imul r8, r14
    r8 = v8943;

    // 0x1816a5078: mov r13, qword ptr [rbp - 0xd8]
    r13 = v8258;

    // 0x1816a5082: mov r8, r15
    r8 = v9014;

    // 0x1816a5095: imul r9, r14
    r9 = v9034;

    // 0x1816a50ba: mov rax, qword ptr [rbp - 0x30]
    rax = v8284;

    // 0x1816a50be: lea edi, [rax + 0xc]
    rdi = t213;

    // 0x1816a50c6: and edi, ecx
    rdi = t214;

    // 0x1816a50c8: mov r8, rax
    r8 = v9084;

    // 0x1816a50cb: shr r8, 0x1a
    r8 = t215;

    // 0x1816a50d4: setb bl
    rbx = t216;

    // 0x1816a50d7: add r8d, ebx
    r8 = t217;

    // 0x1816a50da: mov r9, r8
    r9 = v9126;

    // 0x1816a50dd: shl r9, 0x1a
    r9 = t218;

    // 0x1816a50e1: or rdi, r9
    rdi = t219;

    // 0x1816a50e4: mov r9, rax
    r9 = v9084;

    // 0x1816a50e7: shr r9, 0x34
    r9 = t220;

    // 0x1816a50f5: sete r10b
    r10 = t221;

    // 0x1816a50f9: and r10d, ebx
    r10 = t222;

    // 0x1816a50fc: add r10d, r9d
    r10 = t223;

    // 0x1816a5109: and rdi, rax
    rdi = t224;

    // 0x1816a5119: mov r9, r8
    r9 = v9203;

    // 0x1816a511f: add r9, rdi
    r9 = t225;

    // 0x1816a5122: shl r10, 0x34
    r10 = t226;

    // 0x1816a5126: add r9, r10
    r9 = t227;

    // 0x1816a5131: sub r8, r9
    r8 = v9248;

    // 0x1816a5137: add rsi, r9
    rsi = v9264;

    // 0x1816a513f: add rsi, r8
    rsi = v9272;

    // 0x1816a5170: imul rdi, r14
    rdi = v9326;

    // 0x1816a5197: mov r8, rdx
    r8 = v8048;

    // 0x1816a51bd: add rsi, rcx
    rsi = v9429;

    // 0x1816a51ca: mov r8, qword ptr [rcx + rsi]
    r8 = v8961;

    // 0x1816a51e2: mov rcx, r11
    rcx = v8178;

    // 0x1816a51f5: imul rdi, r14
    rdi = v9485;

    // 0x1816a5241: imul rcx, r14
    rcx = v9591;

    // 0x1816a525c: mov r15, qword ptr [rbp - 0x88]
    r15 = v8388;

    // 0x1816a5263: mov r9, r15
    r9 = v9632;

    // 0x1816a5266: xor r9, rax
    r9 = t228;

    // 0x1816a5269: imul r9, rax
    r9 = t229;

    // 0x1816a526d: mov rcx, r9
    rcx = v9643;

    // 0x1816a5270: shr rcx, 0x3c
    rcx = t230;

    // 0x1816a5274: mov rdi, r9
    rdi = v9643;

    // 0x1816a5277: shr rdi, 0x20
    rdi = t231;

    // 0x1816a527b: shr rdi, cl
    rdi = t232;

    // 0x1816a5288: mov rbx, r15
    rbx = v9632;

    // 0x1816a528b: xor rbx, r11
    rbx = t233;

    // 0x1816a528e: imul rbx, r11
    rbx = t234;

    // 0x1816a5292: mov rcx, rbx
    rcx = v9683;

    // 0x1816a5295: shr rcx, 0x3c
    rcx = t235;

    // 0x1816a5299: mov rsi, rbx
    rsi = v9683;

    // 0x1816a529c: shr rsi, 0x20
    rsi = t236;

    // 0x1816a52a0: shr rsi, cl
    rsi = t237;

    // 0x1816a52a3: xor rdi, r9
    rdi = t238;

    // 0x1816a52a6: imul rdi, rax
    rdi = t239;

    // 0x1816a52aa: xor rsi, rbx
    rsi = t240;

    // 0x1816a52ad: imul rsi, r11
    rsi = t241;

    // 0x1816a52b1: xor rdi, rsi
    rdi = t242;

    // 0x1816a52be: add r10, rdi
    r10 = t243;

    // 0x1816a52cb: mov r9, r15
    r9 = v9632;

    // 0x1816a52ce: xor r9, rdi
    r9 = t244;

    // 0x1816a52d1: imul r9, rdi
    r9 = t245;

    // 0x1816a52d5: mov rcx, r9
    rcx = v9762;

    // 0x1816a52d8: shr rcx, 0x3c
    rcx = t246;

    // 0x1816a52dc: mov r11, r9
    r11 = v9762;

    // 0x1816a52df: shr r11, 0x20
    r11 = t247;

    // 0x1816a52e3: shr r11, cl
    r11 = t248;

    // 0x1816a52e6: xor r11, r9
    r11 = t249;

    // 0x1816a52e9: imul r11, rdi
    r11 = t250;

    // 0x1816a52ed: xor r11, rsi
    r11 = t251;

    // 0x1816a52fa: xor r9, r11
    r9 = t252;

    // 0x1816a5307: mov r11, r15
    r11 = v9632;

    // 0x1816a530a: xor r11, rdi
    r11 = t253;

    // 0x1816a530d: imul r11, rdi
    r11 = t254;

    // 0x1816a5311: mov rcx, r11
    rcx = v9829;

    // 0x1816a5314: shr rcx, 0x3c
    rcx = t255;

    // 0x1816a5318: mov rbx, r11
    rbx = v9829;

    // 0x1816a531b: shr rbx, 0x20
    rbx = t256;

    // 0x1816a531f: shr rbx, cl
    rbx = t257;

    // 0x1816a5322: xor rbx, r11
    rbx = t258;

    // 0x1816a5325: imul rbx, rdi
    rbx = t259;

    // 0x1816a5329: xor rbx, rsi
    rbx = t260;

    // 0x1816a5336: xor rcx, rbx
    rcx = t261;

    // 0x1816a5347: or rcx, r9
    rcx = t262;

    // 0x1816a534a: sete dil
    rdi = t263;

    // 0x1816a5358: mov r11, r15
    r11 = v9632;

    // 0x1816a535b: xor r11, r9
    r11 = t264;

    // 0x1816a535e: imul r11, r9
    r11 = t265;

    // 0x1816a5362: mov rcx, r11
    rcx = v9933;

    // 0x1816a5365: shr rcx, 0x3c
    rcx = t266;

    // 0x1816a5369: mov rbx, r11
    rbx = v9933;

    // 0x1816a536c: shr rbx, 0x20
    rbx = t267;

    // 0x1816a5370: shr rbx, cl
    rbx = t268;

    // 0x1816a5373: xor rbx, r11
    rbx = t269;

    // 0x1816a5376: imul rbx, r9
    rbx = t270;

    // 0x1816a537a: xor rbx, rsi
    rbx = t271;

    // 0x1816a538f: sete cl
    rcx = t272;

    // 0x1816a5392: and ecx, edi
    rcx = t273;

    // 0x1816a5394: mov rdx, rcx
    rdx = v9995;

    // 0x1816a53a8: mov r8, qword ptr [rbp - 0x28]
    r8 = v8271;

    // 0x1816a53ac: mov r9, r8
    r9 = v10017;

    // 0x1816a53af: xor r9, rdi
    r9 = t274;

    // 0x1816a53b2: imul r9, rdi
    r9 = t275;

    // 0x1816a53b6: mov rcx, r9
    rcx = v10028;

    // 0x1816a53b9: shr rcx, 0x3c
    rcx = t276;

    // 0x1816a53bd: mov rsi, r9
    rsi = v10028;

    // 0x1816a53c0: shr rsi, 0x20
    rsi = t277;

    // 0x1816a53c4: shr rsi, cl
    rsi = t278;

    // 0x1816a53c7: xor rsi, r9
    rsi = t279;

    // 0x1816a53d4: mov rbx, r8
    rbx = v10017;

    // 0x1816a53d7: xor rbx, r11
    rbx = t280;

    // 0x1816a53da: imul rbx, r11
    rbx = t281;

    // 0x1816a53de: mov rcx, rbx
    rcx = v10075;

    // 0x1816a53e1: shr rcx, 0x3c
    rcx = t282;

    // 0x1816a53e5: mov r9, rbx
    r9 = v10075;

    // 0x1816a53e8: shr r9, 0x20
    r9 = t283;

    // 0x1816a53ec: shr r9, cl
    r9 = t284;

    // 0x1816a53ef: imul rsi, rdi
    rsi = t285;

    // 0x1816a53f3: xor r9, rbx
    r9 = t286;

    // 0x1816a53f6: imul r9, r11
    r9 = t287;

    // 0x1816a53fa: xor r9, rsi
    r9 = t288;

    // 0x1816a5407: mov r11, r8
    r11 = v10017;

    // 0x1816a540a: xor r11, rdi
    r11 = t289;

    // 0x1816a540d: imul r11, rdi
    r11 = t290;

    // 0x1816a5411: mov rcx, r11
    rcx = v10137;

    // 0x1816a5414: shr rcx, 0x3c
    rcx = t291;

    // 0x1816a5418: mov rbx, r11
    rbx = v10137;

    // 0x1816a541b: shr rbx, 0x20
    rbx = t292;

    // 0x1816a541f: shr rbx, cl
    rbx = t293;

    // 0x1816a542c: xor rax, r9
    rax = t294;

    // 0x1816a5433: xor rbx, r11
    rbx = t295;

    // 0x1816a5436: imul rbx, rdi
    rbx = t296;

    // 0x1816a543a: xor rbx, rsi
    rbx = t297;

    // 0x1816a5447: xor rcx, rbx
    rcx = t298;

    // 0x1816a544a: mov r14, rcx
    r14 = v10206;

    // 0x1816a545b: mov rbx, r8
    rbx = v10017;

    // 0x1816a545e: mov r9, r8
    r9 = v10017;

    // 0x1816a5461: xor r9, rdi
    r9 = t299;

    // 0x1816a5464: imul r9, rdi
    r9 = t300;

    // 0x1816a5468: mov rcx, r9
    rcx = v10239;

    // 0x1816a546b: shr rcx, 0x3c
    rcx = t301;

    // 0x1816a546f: mov r11, r9
    r11 = v10239;

    // 0x1816a5472: shr r11, 0x20
    r11 = t302;

    // 0x1816a5476: shr r11, cl
    r11 = t303;

    // 0x1816a5479: xor r11, r9
    r11 = t304;

    // 0x1816a547c: imul r11, rdi
    r11 = t305;

    // 0x1816a5480: xor r11, rsi
    r11 = t306;

    // 0x1816a548d: xor rcx, r11
    rcx = t307;

    // 0x1816a5490: mov r8, rcx
    r8 = v10288;

    // 0x1816a5497: imul r10, rdx
    r10 = t308;

    // 0x1816a549e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8138;

    // 0x1816a54b5: sub rdi, r10
    rdi = t309;

    // 0x1816a54bc: mov rcx, r14
    rcx = v10213;

    // 0x1816a54bf: or rcx, rax
    rcx = t310;

    // 0x1816a54c2: or rcx, r8
    rcx = t311;

    // 0x1816a54ca: sete cl
    rcx = t312;

    // 0x1816a54cf: mov r8, rcx
    r8 = v10368;

    // 0x1816a54e3: mov r11, rbx
    r11 = v10228;

    // 0x1816a54e6: xor r11, rdx
    r11 = t313;

    // 0x1816a54e9: imul r11, rdx
    r11 = t314;

    // 0x1816a54ed: mov rcx, r11
    rcx = v10399;

    // 0x1816a54f0: shr rcx, 0x3c
    rcx = t315;

    // 0x1816a54f4: mov rbx, r11
    rbx = v10399;

    // 0x1816a54f7: shr rbx, 0x20
    rbx = t316;

    // 0x1816a54fb: shr rbx, cl
    rbx = t317;

    // 0x1816a54fe: xor rbx, r11
    rbx = t318;

    // 0x1816a5501: imul rbx, rdx
    rbx = t319;

    // 0x1816a5505: xor rbx, rsi
    rbx = t320;

    // 0x1816a5508: add rdi, r10
    rdi = v10308;

    // 0x1816a550b: sub rbx, rdi
    rbx = t321;

    // 0x1816a5518: add r9, rbx
    r9 = t322;

    // 0x1816a5529: mov r11, r15
    r11 = v9632;

    // 0x1816a552c: xor r11, rax
    r11 = t323;

    // 0x1816a552f: imul r11, rax
    r11 = t324;

    // 0x1816a5533: mov rcx, r11
    rcx = v10487;

    // 0x1816a5536: shr rcx, 0x3c
    rcx = t325;

    // 0x1816a553a: mov rsi, r11
    rsi = v10487;

    // 0x1816a553d: shr rsi, 0x20
    rsi = t326;

    // 0x1816a5541: shr rsi, cl
    rsi = t327;

    // 0x1816a5544: add r9, rdi
    r9 = v10446;

    // 0x1816a5547: xor rsi, r11
    rsi = t328;

    // 0x1816a554a: imul rsi, rax
    rsi = t329;

    // 0x1816a5558: mov r11, r15
    r11 = v9632;

    // 0x1816a555b: xor r11, rdi
    r11 = t330;

    // 0x1816a555e: imul r11, rdi
    r11 = t331;

    // 0x1816a5562: mov rcx, r11
    rcx = v10546;

    // 0x1816a5565: shr rcx, 0x3c
    rcx = t332;

    // 0x1816a5569: mov rax, r11
    rax = v10546;

    // 0x1816a556c: shr rax, 0x20
    rax = t333;

    // 0x1816a5570: shr rax, cl
    rax = t334;

    // 0x1816a5573: xor rax, r11
    rax = t335;

    // 0x1816a5576: imul rax, rdi
    rax = t336;

    // 0x1816a557a: xor rsi, rax
    rsi = t337;

    // 0x1816a5587: xor rdi, rsi
    rdi = t338;

    // 0x1816a5594: mov r11, r15
    r11 = v9632;

    // 0x1816a5597: xor r11, rsi
    r11 = t339;

    // 0x1816a559a: imul r11, rsi
    r11 = t340;

    // 0x1816a559e: mov rcx, r11
    rcx = v10613;

    // 0x1816a55a1: shr rcx, 0x3c
    rcx = t341;

    // 0x1816a55a5: mov rbx, r11
    rbx = v10613;

    // 0x1816a55a8: shr rbx, 0x20
    rbx = t342;

    // 0x1816a55ac: shr rbx, cl
    rbx = t343;

    // 0x1816a55af: xor rbx, r11
    rbx = t344;

    // 0x1816a55b2: imul rbx, rsi
    rbx = t345;

    // 0x1816a55b6: xor rbx, rax
    rbx = t346;

    // 0x1816a55c3: xor rcx, rbx
    rcx = t347;

    // 0x1816a55d2: mov r14, r12
    r14 = v8050;

    // 0x1816a55d9: mov r12, qword ptr [rbp - 0x18]
    r12 = v8108;

    // 0x1816a55ea: sub rsi, r9
    rsi = t348;

    // 0x1816a55f9: or rcx, rdi
    rcx = t349;

    // 0x1816a55fc: sete dil
    rdi = t350;

    // 0x1816a5600: and dil, r12b
    rdi = t351;

    // 0x1816a560d: mov r12, r15
    r12 = v9632;

    // 0x1816a5610: xor r12, r11
    r12 = t352;

    // 0x1816a5613: imul r12, r11
    r12 = t353;

    // 0x1816a5617: mov rcx, r12
    rcx = v10760;

    // 0x1816a561a: shr rcx, 0x3c
    rcx = t354;

    // 0x1816a561e: mov r13, r12
    r13 = v10760;

    // 0x1816a5621: shr r13, 0x20
    r13 = t355;

    // 0x1816a5625: shr r13, cl
    r13 = t356;

    // 0x1816a5628: xor r13, r12
    r13 = t357;

    // 0x1816a562b: imul r13, r11
    r13 = t358;

    // 0x1816a562f: xor r13, rax
    r13 = t359;

    // 0x1816a5642: sete r8b
    r8 = t360;

    // 0x1816a5646: mov r13, r8
    r13 = v10824;

    // 0x1816a5653: xor r15, r11
    r15 = t361;

    // 0x1816a5656: imul r15, r11
    r15 = t362;

    // 0x1816a565a: mov rcx, r15
    rcx = v10837;

    // 0x1816a565d: shr rcx, 0x3c
    rcx = t363;

    // 0x1816a5661: mov r8, r15
    r8 = v10837;

    // 0x1816a5664: shr r8, 0x20
    r8 = t364;

    // 0x1816a5668: shr r8, cl
    r8 = t365;

    // 0x1816a5672: mov rdx, r13
    rdx = v10868;

    // 0x1816a5679: xor r8, r15
    r8 = t366;

    // 0x1816a567c: imul r8, r11
    r8 = t367;

    // 0x1816a5680: xor r8, rax
    r8 = t368;

    // 0x1816a568a: mov r11, r8
    r11 = v10899;

    // 0x1816a568d: sub r11, r9
    r11 = t369;

    // 0x1816a5690: sub r11, rsi
    r11 = v10919;

    // 0x1816a569d: mov r10, qword ptr [rbp - 0xb8]
    r10 = v9451;

    // 0x1816a56a4: mov r13, r10
    r13 = v10937;

    // 0x1816a56ae: mov rcx, r13
    rcx = v10948;

    // 0x1816a56b5: mov rax, r13
    rax = v10948;

    // 0x1816a56c9: add rdi, r11
    rdi = t370;

    // 0x1816a56dd: mov r13, r10
    r13 = v10937;

    // 0x1816a56e7: mov rcx, r13
    rcx = v11009;

    // 0x1816a56ee: mov r12, r13
    r12 = v11009;

    // 0x1816a5719: mov r8, r10
    r8 = v10937;

    // 0x1816a5723: mov rcx, r8
    rcx = v11076;

    // 0x1816a572a: mov r12, r8
    r12 = v11076;

    // 0x1816a5752: mov r14, qword ptr [rbp - 0x50]
    r14 = v9355;

    // 0x1816a575d: add r11, r9
    r11 = v10516;

    // 0x1816a576a: sub r12, r11
    r12 = t371;

    // 0x1816a578d: mov r15, r10
    r15 = v10937;

    // 0x1816a5790: mov rdx, r10
    rdx = v10937;

    // 0x1816a579a: mov rcx, r15
    rcx = v11206;

    // 0x1816a57a1: mov r10, r15
    r10 = v11206;

    // 0x1816a57cc: mov r14, r8
    r14 = v11277;

    // 0x1816a57e0: mov rcx, rdx
    rcx = v11290;

    // 0x1816a57e7: mov r15, rdx
    r15 = v11290;

    // 0x1816a5802: sub r15, r9
    r15 = t372;

    // 0x1816a5805: sub r15, rsi
    r15 = v11346;

    // 0x1816a5808: sub r15, rdi
    r15 = v11354;

    // 0x1816a580b: sub r15, r12
    r15 = v11362;

    // 0x1816a5818: add rax, r15
    rax = t373;

    // 0x1816a581b: add r11, qword ptr [rbp - 0xe0]
    r11 = t374;

    // 0x1816a5822: add r11, r12
    r11 = v11388;

    // 0x1816a582f: add rcx, r11
    rcx = t375;

    // 0x1816a583d: add rcx, rax
    rcx = v11406;

    // 0x1816a5847: mov r8, qword ptr [rbp - 0x70]
    r8 = v10288;

    // 0x1816a584b: or r8, qword ptr [rbp - 0x80]
    r8 = t376;

    // 0x1816a584f: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v8230;

    // 0x1816a5856: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8284;

    // 0x1816a585a: sub rdi, rdx
    rdi = t377;

    // 0x1816a585d: mov rax, r14
    rax = v11321;

    // 0x1816a5860: or rax, rbx
    rax = v11167;

    // 0x1816a5867: mov rcx, rax
    rcx = v11471;

    // 0x1816a586a: or rcx, qword ptr [rbp - 0x18]
    rcx = v10868;

    // 0x1816a586e: mov rax, rcx
    rax = v11491;

    // 0x1816a5871: mov r15, rcx
    r15 = v11491;

    // 0x1816a587b: mov r10, qword ptr [rbp - 0x10]
    r10 = v10716;

    // 0x1816a587f: or rax, r10
    rax = v11513;

    // 0x1816a5882: mov rsi, rax
    rsi = v11515;

    // 0x1816a589e: or r8, qword ptr [rbp - 0x78]
    r8 = t378;

    // 0x1816a58a2: setne cl
    rcx = t379;

    // 0x1816a58a5: or cl, bl
    rcx = t380;

    // 0x1816a58a7: and cl, al
    rcx = t381;

    // 0x1816a58a9: movzx eax, cl
    rax = t382;

    // 0x1816a58b3: or rsi, rax
    rsi = v11591;

    // 0x1816a58ba: imul rdi, rsi
    rdi = t383;

    // 0x1816a58be: add rdi, rdx
    rdi = t384;

    // 0x1816a58c5: mov rax, qword ptr [rbp - 0xc8]
    rax = v10368;

    // 0x1816a58cc: or rax, qword ptr [rbp - 0xd0]
    rax = v10316;

    // 0x1816a58dc: mov r14, qword ptr [rbp - 0x28]
    r14 = v8271;

    // 0x1816a58e0: mov eax, r14d
    rax = t385;

    // 0x1816a58e3: and eax, ecx
    rax = t386;

    // 0x1816a58e5: add eax, eax
    rax = t387;

    // 0x1816a58e7: lea ebx, [r14 + rcx]
    rbx = t388;

    // 0x1816a58f0: and ebx, edx
    rbx = t389;

    // 0x1816a58f2: neg eax
    rax = t390;

    // 0x1816a58f4: lea esi, [r14 + rax]
    rsi = t391;

    // 0x1816a58f8: add esi, 0x18abba7
    rsi = t392;

    // 0x1816a58fe: and esi, edx
    rsi = t393;

    // 0x1816a5900: mov rdx, r14
    rdx = v11667;

    // 0x1816a5903: shr rdx, 0x1a
    rdx = t394;

    // 0x1816a5907: mov rax, r14
    rax = v11667;

    // 0x1816a590a: shr rax, 0x19
    rax = t395;

    // 0x1816a590e: and eax, 0x13805ce
    rax = t396;

    // 0x1816a5917: setb dil
    rdi = t397;

    // 0x1816a591f: seta cl
    rcx = t398;

    // 0x1816a5922: add edx, edi
    rdx = t399;

    // 0x1816a592a: lea r8d, [rdx + r11]
    r8 = t400;

    // 0x1816a592e: mov ebx, r8d
    rbx = t400;

    // 0x1816a5931: sub r8d, eax
    r8 = t401;

    // 0x1816a5934: sub r8d, ecx
    r8 = t402;

    // 0x1816a5937: mov r13d, r8d
    r13 = t402;

    // 0x1816a593a: shl r8, 0x1a
    r8 = t403;

    // 0x1816a593e: or rsi, r8
    rsi = t404;

    // 0x1816a5947: and ebx, r8d
    rbx = t405;

    // 0x1816a594a: and r13d, r8d
    r13 = t406;

    // 0x1816a594d: mov r9, r14
    r9 = v11667;

    // 0x1816a5950: shr r9, 0x34
    r9 = t407;

    // 0x1816a5954: mov r12, r14
    r12 = v11667;

    // 0x1816a5957: shr r12, 0x33
    r12 = t408;

    // 0x1816a595b: and r12d, 0x169
    r12 = t409;

    // 0x1816a5968: setb r8b
    r8 = t410;

    // 0x1816a5975: sete r11b
    r11 = t411;

    // 0x1816a5979: and r11d, edi
    r11 = t412;

    // 0x1816a597c: or r11d, r8d
    r11 = t413;

    // 0x1816a5984: seta dl
    rdx = t414;

    // 0x1816a5987: or eax, ecx
    rax = t415;

    // 0x1816a5989: neg eax
    rax = t416;

    // 0x1816a5992: sete dil
    rdi = t417;

    // 0x1816a5996: and edi, ecx
    rdi = t418;

    // 0x1816a5998: or edi, edx
    rdi = t419;

    // 0x1816a599a: add edi, r12d
    rdi = t420;

    // 0x1816a599d: add r11d, r9d
    r11 = t421;

    // 0x1816a59a0: sub r11d, edi
    r11 = t422;

    // 0x1816a59a3: add r11d, 0xb4
    r11 = t423;

    // 0x1816a59aa: shl r11, 0x34
    r11 = t424;

    // 0x1816a59b8: and rsi, rax
    rsi = t425;

    // 0x1816a59bb: or rsi, r11
    rsi = t426;

    // 0x1816a59d3: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8048;

    // 0x1816a59d7: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8245;

    // 0x1816a59db: sub rcx, rdx
    rcx = t427;

    // 0x1816a59de: add rcx, rax
    rcx = t428;

    // 0x1816a59e1: mov rax, rsi
    rax = v12052;

    // 0x1816a59e4: sub rax, rdx
    rax = t429;

    // 0x1816a59e7: mov r13, qword ptr [rbp - 0x38]
    r13 = v11647;

    // 0x1816a59ef: sub rcx, rax
    rcx = v12091;

    // 0x1816a59fc: add rdi, rcx
    rdi = t430;

    // 0x1816a5a03: add rdi, rax
    rdi = v12111;

    // 0x1816a5a06: add rdx, rdi
    rdx = v12081;

    // 0x1816a5a10: add rdi, rdx
    rdi = v12145;

    // 0x1816a5a17: mov r9, r14
    r9 = v11667;

    // 0x1816a5a1a: mov r12, qword ptr [rbp - 0x48]
    r12 = v9294;

    // 0x1816a5a1e: sub r9, r12
    r9 = v12184;

    // 0x1816a5a25: imul r9, qword ptr [rbp - 0xc0]
    r9 = t431;

    // 0x1816a5a2d: mov r14, qword ptr [rbp - 0xb8]
    r14 = v9451;

    // 0x1816a5a3e: mov rcx, r14
    rcx = v12211;

    // 0x1816a5a7e: mov r11, r14
    r11 = v12211;

    // 0x1816a5ad3: lea rbx, [r9 + r12]
    rbx = v12207;

    // 0x1816a5ad7: sub rdx, rbx
    rdx = t432;

    // 0x1816a5ada: add rdx, rcx
    rdx = t433;

    // 0x1816a5ae7: mov r15, qword ptr [rbp - 0x90]
    r15 = v8310;

    // 0x1816a5aee: mov rax, r15
    rax = v12496;

    // 0x1816a5af1: and rax, rdi
    rax = t434;

    // 0x1816a5af4: add rax, rax
    rax = t435;

    // 0x1816a5af7: lea rcx, [r15 + rdi]
    rcx = t436;

    // 0x1816a5afb: mov r11, rcx
    r11 = v12515;

    // 0x1816a5afe: sub rcx, rax
    rcx = t437;

    // 0x1816a5b0b: and r11, rax
    r11 = t438;

    // 0x1816a5b0e: and rcx, rax
    rcx = t439;

    // 0x1816a5b15: mov r12, r13
    r12 = v12109;

    // 0x1816a5b18: mov rax, r15
    rax = v12496;

    // 0x1816a5b1b: shr rax, 0x28
    rax = t440;

    // 0x1816a5b1f: mov r8, r15
    r8 = v12496;

    // 0x1816a5b22: shr r8, 0x27
    r8 = t441;

    // 0x1816a5b26: and r8d, 0x6bbe54
    r8 = t442;

    // 0x1816a5b33: seta r10b
    r10 = t443;

    // 0x1816a5b37: or r10d, r8d
    r10 = t444;

    // 0x1816a5b3d: adc eax, 0
    rax = t445;

    // 0x1816a5b4a: mov r8, qword ptr [rbp - 0x120]
    r8 = v9611;

    // 0x1816a5b51: mov r11b, byte ptr [rbp - 1]
    r11 = t446;

    // 0x1816a5b59: sub eax, r10d
    rax = t447;

    // 0x1816a5b5c: add eax, 0xffb5df2a
    rax = t448;

    // 0x1816a5b61: shl rax, 0x28
    rax = t449;

    // 0x1816a5b65: or rax, rcx
    rax = t450;

    // 0x1816a5b68: add r9, rdx
    r9 = v12207;

    // 0x1816a5b6b: mov r13, qword ptr [rbp - 0x20]
    r13 = v12188;

    // 0x1816a5b6f: sub r13, r9
    r13 = t451;

    // 0x1816a5b72: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8078;

    // 0x1816a5b79: or rcx, qword ptr [rbp - 0xf8]
    rcx = v12677;

    // 0x1816a5b80: mov rdi, qword ptr [rbp - 0x138]
    rdi = v8349;

    // 0x1816a5b87: sub rdi, rax
    rdi = t452;

    // 0x1816a5b8a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10868;

    // 0x1816a5b8e: or rcx, rsi
    rcx = v12679;

    // 0x1816a5b91: or rcx, qword ptr [rbp - 0x50]
    rcx = v12698;

    // 0x1816a5b95: imul rcx, rdi
    rcx = v12688;

    // 0x1816a5b99: add rcx, rax
    rcx = t453;

    // 0x1816a5ba3: sub rax, rbx
    rax = t454;

    // 0x1816a5ba6: mov rdi, r14
    rdi = v12211;

    // 0x1816a5ba9: sub rdi, rbx
    rdi = t455;

    // 0x1816a5bac: lea rcx, [rbx + rdx]
    rcx = v12476;

    // 0x1816a5bb0: sub rax, rdx
    rax = v12735;

    // 0x1816a5bb3: sub rdi, rdx
    rdi = v12745;

    // 0x1816a5bb6: mov r9, qword ptr [rbp - 0x10]
    r9 = v10716;

    // 0x1816a5bbe: add rcx, rax
    rcx = v12753;

    // 0x1816a5bc1: sub r13, rax
    r13 = v12669;

    // 0x1816a5bc4: sub rdi, rax
    rdi = v12763;

    // 0x1816a5bc7: mov rax, r13
    rax = v12785;

    // 0x1816a5bce: add rcx, rax
    rcx = v12777;

    // 0x1816a5bd1: sub rdi, rax
    rdi = v12793;

    // 0x1816a5bd4: sub r13, rax
    r13 = v12785;

    // 0x1816a5bd7: mov r14, qword ptr [rbp - 0x100]
    r14 = v11167;

    // 0x1816a5be2: add rcx, rdi
    rcx = v12807;

    // 0x1816a5be5: sub r13, rdi
    r13 = v12823;

    // 0x1816a5be8: mov rbx, qword ptr [rbp - 0x108]
    rbx = v11321;

    // 0x1816a5bf3: add r13, rcx
    r13 = v12837;

    // 0x1816a5c04: mov r11, qword ptr [rbp - 0x40]
    r11 = v8050;

    // 0x1816a5c0b: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8284;

    // 0x1816a5c0f: sub rax, rdi
    rax = t456;

    // 0x1816a5c1c: add rdx, rax
    rdx = t457;

    // 0x1816a5c39: mov r10, r12
    r10 = v12547;

    // 0x1816a5c40: add rdi, rdx
    rdi = v12889;

    // 0x1816a5c43: mov r8, qword ptr [rbp - 0x98]
    r8 = v8375;

    // 0x1816a5c4a: sub r8, rdi
    r8 = t458;

    // 0x1816a5c51: mov r12, r9
    r12 = v12771;

    // 0x1816a5c54: add rdx, r8
    rdx = v12952;

    // 0x1816a5c57: xor rcx, r15
    rcx = t459;

    // 0x1816a5c5a: mov rax, rcx
    rax = v12966;

    // 0x1816a5c5d: sub rax, rdi
    rax = t460;

    // 0x1816a5c60: sub rax, r8
    rax = v12975;

    // 0x1816a5c63: add r8, rdi
    r8 = v12934;

    // 0x1816a5c69: mov rdi, rsi
    rdi = v12696;

    // 0x1816a5c70: sub rax, rdi
    rax = v12983;

    // 0x1816a5c73: sub rdx, rdi
    rdx = v12999;

    // 0x1816a5c76: add r8, rdi
    r8 = v12991;

    // 0x1816a5c7d: sub rdx, rax
    rdx = v13021;

    // 0x1816a5c80: add r8, rax
    r8 = v13029;

    // 0x1816a5c87: add r8, rdx
    r8 = v13049;

    // 0x1816a5c91: mov rax, rsi
    rax = v12696;

    // 0x1816a5c94: or rax, r9
    rax = v12771;

    // 0x1816a5c97: or rax, qword ptr [rbp - 0x110]
    rax = v11591;

    // 0x1816a5c9e: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v8297;

    // 0x1816a5ca5: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v12052;

    // 0x1816a5cac: sub rdi, rsi
    rdi = t461;

    // 0x1816a5caf: mov rdx, rax
    rdx = v13089;

    // 0x1816a5cb2: imul rdx, rdi
    rdx = t462;

    // 0x1816a5cb6: sub rcx, rsi
    rcx = t463;

    // 0x1816a5cb9: add rsi, rdx
    rsi = t464;

    // 0x1816a5cbc: sub rcx, rdx
    rcx = t465;

    // 0x1816a5cbf: sub rdi, rdx
    rdi = t466;

    // 0x1816a5cc6: mov r9, r14
    r9 = v12831;

    // 0x1816a5cc9: add rsi, rcx
    rsi = v13122;

    // 0x1816a5ccc: sub rdi, rcx
    rdi = v13138;

    // 0x1816a5cd3: add rdi, rsi
    rdi = v13152;

    // 0x1816a5cdd: mov rcx, r15
    rcx = v12496;

    // 0x1816a5ce0: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8271;

    // 0x1816a5ce4: sub rcx, rdx
    rcx = t467;

    // 0x1816a5ce7: mov rdi, qword ptr [rbp - 0x68]
    rdi = v11604;

    // 0x1816a5ceb: imul rcx, rdi
    rcx = t468;

    // 0x1816a5cef: add rcx, rdx
    rcx = t469;

    // 0x1816a5d06: mov r14, qword ptr [rbp - 0x58]
    r14 = v8048;

    // 0x1816a5d0a: mov rsi, qword ptr [rbp - 0x150]
    rsi = v8323;

    // 0x1816a5d11: sub r14, rsi
    r14 = t470;

    // 0x1816a5d14: add r14, rcx
    r14 = t471;

    // 0x1816a5d17: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8336;

    // 0x1816a5d1b: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9294;

    // 0x1816a5d1f: sub rcx, rdx
    rcx = v13257;

    // 0x1816a5d22: imul rcx, rdi
    rcx = t472;

    // 0x1816a5d26: add rcx, rdx
    rcx = v13269;

    // 0x1816a5d2d: mov rcx, rdx
    rcx = v13259;

    // 0x1816a5d30: sub rcx, rsi
    rcx = t473;

    // 0x1816a5d37: sub r14, rcx
    r14 = v13249;

    // 0x1816a5d44: add r15, r14
    r15 = t474;

    // 0x1816a5d4b: add r15, rcx
    r15 = v13302;

    // 0x1816a5d4e: add rsi, r15
    rsi = v13239;

    // 0x1816a5d5c: add r15, rsi
    r15 = v13336;

    // 0x1816a5d6c: mov rdi, qword ptr [rbp - 0x140]
    rdi = v8362;

    // 0x1816a5d73: sub rdi, rcx
    rdi = t475;

    // 0x1816a5d80: add rdi, rdx
    rdi = t476;

    // 0x1816a5d83: imul rax, rdi
    rax = t477;

    // 0x1816a5d87: mov r8, qword ptr [rbp - 0x88]
    r8 = v8388;

    // 0x1816a5d8e: mov esi, r8d
    rsi = t478;

    // 0x1816a5d91: sub rsi, rax
    rsi = t479;

    // 0x1816a5d94: sub rsi, rcx
    rsi = t480;

    // 0x1816a5d97: add rsi, rdx
    rsi = t481;

    // 0x1816a5d9e: sub rdi, rsi
    rdi = v13385;

    // 0x1816a5da1: sub rdi, rax
    rdi = t482;

    // 0x1816a5da8: add rax, rcx
    rax = t483;

    // 0x1816a5dab: add rax, rsi
    rax = v13450;

    // 0x1816a5db8: add rcx, rax
    rcx = t484;

    // 0x1816a5dbb: add rcx, rdi
    rcx = v13468;

    // 0x1816a5dc2: mov rdx, r8
    rdx = v13397;

    // 0x1816a5dc5: mov ecx, edx
    rcx = t485;

    // 0x1816a5dc7: and ecx, 0x7fff
    rcx = t486;

    // 0x1816a5dcd: shl ecx, 2
    rcx = t487;

    // 0x1816a5dd0: mov eax, edx
    rax = t488;

    // 0x1816a5dd2: mov r9, r8
    r9 = v13397;

    // 0x1816a5dd5: and eax, 0xfff8000
    rax = t489;

    // 0x1816a5dda: lea edx, [rcx + rax*4]
    rdx = t490;

    // 0x1816a5ddd: mov r8, qword ptr [rbp - 0xb0]
    r8 = v8230;

    // 0x1816a5de4: mov rax, r8
    rax = v13532;

    // 0x1816a5de7: shr rax, 0x1f
    rax = t491;

    // 0x1816a5deb: mov esi, edx
    rsi = t490;

    // 0x1816a5ded: shr esi, 1
    rsi = t492;

    // 0x1816a5def: mov rdi, r9
    rdi = v13519;

    // 0x1816a5df2: shr rdi, 0x1e
    rdi = t493;

    // 0x1816a5df6: shr r9d, 0x1c
    r9 = t494;

    // 0x1816a5dfa: and r9d, 3
    r9 = t495;

    // 0x1816a5e00: lea r9d, [r9 + rdi*4]
    r9 = t496;

    // 0x1816a5e04: adc r9d, 0
    r9 = t497;

    // 0x1816a5e08: mov ecx, r9d
    rcx = t497;

    // 0x1816a5e0b: shl ecx, 0x1d
    rcx = t498;

    // 0x1816a5e0e: or ecx, esi
    rcx = t499;

    // 0x1816a5e10: mov edi, ecx
    rdi = t499;

    // 0x1816a5e12: lea edx, [rcx + rax]
    rdx = t500;

    // 0x1816a5e15: and ecx, eax
    rcx = t501;

    // 0x1816a5e17: mov ebx, edx
    rbx = t500;

    // 0x1816a5e19: sub edx, ecx
    rdx = t502;

    // 0x1816a5e1b: mov ecx, edx
    rcx = t502;

    // 0x1816a5e1d: shl rdx, 0x1f
    rdx = t503;

    // 0x1816a5e21: mov esi, r8d
    rsi = t504;

    // 0x1816a5e24: and esi, 0x7fffffff
    rsi = t505;

    // 0x1816a5e2a: or rsi, rdx
    rsi = t506;

    // 0x1816a5e32: mov rdx, rsi
    rdx = v13660;

    // 0x1816a5e35: and rdx, rax
    rdx = t507;

    // 0x1816a5e38: shr rsi, 0x17
    rsi = t508;

    // 0x1816a5e3c: and rsi, rax
    rsi = t509;

    // 0x1816a5e3f: and edi, 0x7ffffffe
    rdi = t510;

    // 0x1816a5e4d: and ebx, eax
    rbx = t511;

    // 0x1816a5e52: and ecx, eax
    rcx = t512;

    // 0x1816a5e57: imul r14, rsi, 0x18e353
    r14 = t513;

    // 0x1816a5e5e: mov r11, r14
    r11 = v13739;

    // 0x1816a5e61: shl r11, 0x17
    r11 = t514;

    // 0x1816a5e65: imul rdi, rdx, 0x18e353
    rdi = t515;

    // 0x1816a5e6c: add r11, rdi
    r11 = t516;

    // 0x1816a5e6f: imul rcx, rdx, 0x42dab0
    rcx = t517;

    // 0x1816a5e76: mov r10, rcx
    r10 = v13764;

    // 0x1816a5e79: shl r10, 0x17
    r10 = t518;

    // 0x1816a5e7d: add r10, r11
    r10 = t519;

    // 0x1816a5e8a: and r11, r8
    r11 = t520;

    // 0x1816a5e8d: and r8, r10
    r8 = t521;

    // 0x1816a5e96: mov ebx, r10d
    rbx = t522;

    // 0x1816a5e99: and ebx, r13d
    rbx = t523;

    // 0x1816a5e9c: add ebx, ebx
    rbx = t524;

    // 0x1816a5e9e: add r13d, r10d
    r13 = t525;

    // 0x1816a5ea1: neg ebx
    rbx = t526;

    // 0x1816a5ea3: add ebx, r10d
    rbx = t527;

    // 0x1816a5ea6: add ebx, 0x30460cb9
    rbx = t528;

    // 0x1816a5eac: mov r12d, r10d
    r12 = t529;

    // 0x1816a5eaf: and r12d, eax
    r12 = t530;

    // 0x1816a5eb2: and r13d, eax
    r13 = t531;

    // 0x1816a5eb5: mov r10, rbx
    r10 = v13851;

    // 0x1816a5eb8: and r10d, eax
    r10 = t532;

    // 0x1816a5ec4: seta bl
    rbx = t533;

    // 0x1816a5ec7: imul edx, edx, 0x7ea090
    rdx = t534;

    // 0x1816a5ecd: imul esi, esi, 0x42dab0
    rsi = t535;

    // 0x1816a5ed3: add esi, edx
    rsi = t536;

    // 0x1816a5ed5: shr rcx, 0x17
    rcx = t537;

    // 0x1816a5ed9: add ecx, esi
    rcx = t538;

    // 0x1816a5edb: mov rsi, r8
    rsi = v13794;

    // 0x1816a5ede: shr rsi, 0x1f
    rsi = t539;

    // 0x1816a5ee2: shr r14, 0x17
    r14 = t540;

    // 0x1816a5ee9: adc r14d, ecx
    r14 = t541;

    // 0x1816a5eec: mov edi, dword ptr [rbp - 0x40]
    rdi = t512;

    // 0x1816a5eef: mov ecx, edi
    rcx = t512;

    // 0x1816a5ef1: shr ecx, 0xf
    rcx = t542;

    // 0x1816a5ef4: mov r10, qword ptr [rbp - 0xb0]
    r10 = v8230;

    // 0x1816a5efb: shr r10, 0x3e
    r10 = t543;

    // 0x1816a5eff: shr r9d, 2
    r9 = t544;

    // 0x1816a5f03: mov edx, r9d
    rdx = t544;

    // 0x1816a5f06: and dl, r10b
    rdx = t545;

    // 0x1816a5f09: mov eax, dword ptr [rbp - 0x48]
    rax = t511;

    // 0x1816a5f0f: adc r9b, r10b
    r9 = t546;

    // 0x1816a5f14: sbb r9b, dl
    r9 = t547;

    // 0x1816a5f17: movzx edx, r9b
    rdx = t548;

    // 0x1816a5f1b: shl edx, 0x10
    rdx = t549;

    // 0x1816a5f1e: or edx, ecx
    rdx = t550;

    // 0x1816a5f20: and edx, 0x3ffff
    rdx = t551;

    // 0x1816a5f26: imul edx, edx, 0x18e353
    rdx = t552;

    // 0x1816a5f2f: adc edx, r14d
    rdx = t553;

    // 0x1816a5f32: mov ecx, edx
    rcx = t553;

    // 0x1816a5f34: shl ecx, 0xf
    rcx = t554;

    // 0x1816a5f37: or esi, ecx
    rsi = t555;

    // 0x1816a5f39: shr r8, 0x1e
    r8 = t556;

    // 0x1816a5f3d: mov ecx, edx
    rcx = t553;

    // 0x1816a5f3f: shl ecx, 0x10
    rcx = t557;

    // 0x1816a5f42: or r8d, ecx
    r8 = t558;

    // 0x1816a5f45: mov ecx, esi
    rcx = t555;

    // 0x1816a5f4c: and ecx, eax
    rcx = t559;

    // 0x1816a5f4e: and r8d, 0x69d27138
    r8 = t560;

    // 0x1816a5f58: adc esi, 0x34e9389c
    rsi = t561;

    // 0x1816a5f5e: mov edi, esi
    rdi = t561;

    // 0x1816a5f60: sub edi, ebx
    rdi = t562;

    // 0x1816a5f62: sub edi, r8d
    rdi = t563;

    // 0x1816a5f65: mov r9d, edi
    r9 = t563;

    // 0x1816a5f68: shl rdi, 0x1f
    rdi = t564;

    // 0x1816a5f6c: mov r10, qword ptr [rbp - 0x58]
    r10 = v13881;

    // 0x1816a5f70: or r10, rdi
    r10 = t565;

    // 0x1816a5f73: and r9d, eax
    r9 = t566;

    // 0x1816a5f76: and esi, eax
    rsi = t567;

    // 0x1816a5f78: shr edx, 0x10
    rdx = t568;

    // 0x1816a5f7d: adc dl, 0
    rdx = t569;

    // 0x1816a5f83: mov r12, qword ptr [rbp - 0x128]
    r12 = v7903;

    // 0x1816a5f8a: mov r11, qword ptr [rbp - 0x118]
    r11 = v11429;

    // 0x1816a5f95: mov rax, qword ptr [rbp - 0x78]
    rax = v11626;

    // 0x1816a5f9e: mov rax, qword ptr [rbp - 0x70]
    rax = v12165;

    // 0x1816a5fa7: mov rax, qword ptr [rbp - 0x20]
    rax = v12859;

    // 0x1816a5fb0: mov rax, qword ptr [rbp - 0x98]
    rax = v13061;

    // 0x1816a5fbf: mov rax, qword ptr [rbp - 0xa8]
    rax = v13172;

    // 0x1816a5fce: mov rax, qword ptr [rbp - 0x90]
    rax = v13209;

    // 0x1816a5fe5: mov rax, qword ptr [rbp - 0x60]
    rax = v13273;

    // 0x1816a5ff1: mov rax, qword ptr [rbp - 0xa0]
    rax = v12716;

    // 0x1816a6000: mov rax, qword ptr [rbp - 0x30]
    rax = v13476;

    // 0x1816a600c: seta cl
    rcx = t570;

    // 0x1816a600f: or r8d, ebx
    r8 = t571;

    // 0x1816a6012: neg r8d
    r8 = t572;

    // 0x1816a601c: sete al
    rax = t573;

    // 0x1816a601f: and bl, al
    rbx = t574;

    // 0x1816a6021: or bl, cl
    rbx = t575;

    // 0x1816a6023: sub dl, bl
    rdx = t576;

    // 0x1816a602f: and rax, r10
    rax = t577;

    // 0x1816a6032: movzx ecx, dl
    rcx = t578;

    // 0x1816a6035: shl rcx, 0x3e
    rcx = t579;

    // 0x1816a6039: or rax, rcx
    rax = t580;

    // 0x1816a603c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8388;

    // 0x1816a6043: sub rdx, rax
    rdx = t581;

    // 0x1816a6046: mov rcx, rdx
    rcx = v14494;

    // 0x1816a6049: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v9995;

    // 0x1816a6050: imul rcx, rdi
    rcx = t582;

    // 0x1816a6054: mov rsi, qword ptr [rbp - 0x148]
    rsi = v9514;

    // 0x1816a605b: sub rsi, rax
    rsi = t583;

    // 0x1816a605e: sub rsi, rcx
    rsi = t584;

    // 0x1816a6066: add rax, rcx
    rax = t585;

    // 0x1816a6069: sub rdx, rcx
    rdx = t586;

    // 0x1816a606c: add rax, rsi
    rax = v14532;

    // 0x1816a606f: sub rdx, rsi
    rdx = v14540;

    // 0x1816a6077: add rdx, rax
    rdx = v14548;

    // 0x1816a6093: add rax, qword ptr [rbp - 0x130]
    rax = t587;

    // 0x1816a60ac: imul rax, rdi
    rax = t588;

    // 0x1816a60ba: imul rdx, rdi
    rdx = t589;

    // 0x1816a60c8: add rcx, rdx
    rcx = t590;

    // 0x1816a60d3: sub rdx, rcx
    rdx = v14624;

    // 0x1816a60e0: add rsi, rdx
    rsi = t591;

    // 0x1816a60eb: sub rdx, rsi
    rdx = v14642;

    // 0x1816a60f8: add rdi, rdx
    rdi = t592;

    // 0x1816a6100: sub rdx, rdi
    rdx = v14664;

    // 0x1816a610d: add r8, rdx
    r8 = t593;

    // 0x1816a6115: sub rdx, r8
    rdx = v14686;

    // 0x1816a6122: add r9, rdx
    r9 = t594;

    // 0x1816a612a: add rax, qword ptr [rbp - 0xd8]
    rax = t595;

    // 0x1816a6131: add rax, rcx
    rax = v14730;

    // 0x1816a6134: add rax, rsi
    rax = v14738;

    // 0x1816a6137: add rax, rdi
    rax = v14746;

    // 0x1816a613a: add rax, r8
    rax = v14754;

    // 0x1816a613d: add rax, r9
    rax = v14762;

    // 0x1816a614a: add rcx, rax
    rcx = t596;

    // 0x1816a614d: add rcx, r11
    rcx = t597;

    // 0x1816a6157: pop rbp
    rbp = v7023;

    // 0x1803a4baa: mov rsp, r12
    rsp = v14272;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v14287;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v14300;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14313;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v14326;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7172;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v14339;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v14352;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13356;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v14376;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v14389;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v14402;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7013;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14568;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7023;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7273;

    // 0x1803a4bba: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t598;
    *(uint8_t*)0x7fff001fee4e = t599;
    *(uint8_t*)0x7fff001fee4d = t600;
    *(uint8_t*)0x7fff001fee4c = t601;
    *(uint8_t*)0x7fff001fee4b = t602;
    *(uint8_t*)0x7fff001fee4a = t603;
    *(uint8_t*)0x7fff001fee49 = t604;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t605;
    *(uint8_t*)0x7fff001fee7e = t606;
    *(uint8_t*)0x7fff001fee7d = t607;
    *(uint8_t*)0x7fff001fee7c = t608;
    *(uint8_t*)0x7fff001fee7b = t609;
    *(uint8_t*)0x7fff001fee7a = t610;
    *(uint8_t*)0x7fff001fee79 = t611;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t612;
    *(uint8_t*)0x7fff001fee26 = t613;
    *(uint8_t*)0x7fff001fee25 = t614;
    *(uint8_t*)0x7fff001fee24 = t615;
    *(uint8_t*)0x7fff001fee23 = t616;
    *(uint8_t*)0x7fff001fee22 = t617;
    *(uint8_t*)0x7fff001fee21 = t618;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t619;
    *(uint8_t*)0x7fff001feebe = t620;
    *(uint8_t*)0x7fff001feebd = t621;
    *(uint8_t*)0x7fff001feebc = t622;
    *(uint8_t*)0x7fff001feebb = t623;
    *(uint8_t*)0x7fff001feeba = t624;
    *(uint8_t*)0x7fff001feeb9 = t625;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t626;
    *(uint8_t*)0x7fff001feec6 = t627;
    *(uint8_t*)0x7fff001feec5 = t628;
    *(uint8_t*)0x7fff001feec4 = t629;
    *(uint8_t*)0x7fff001feec3 = t630;
    *(uint8_t*)0x7fff001feec2 = t631;
    *(uint8_t*)0x7fff001feec1 = t632;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t633;
    *(uint8_t*)0x7fff001feee6 = t634;
    *(uint8_t*)0x7fff001feee5 = t635;
    *(uint8_t*)0x7fff001feee4 = t636;
    *(uint8_t*)0x7fff001feee3 = t637;
    *(uint8_t*)0x7fff001feee2 = t638;
    *(uint8_t*)0x7fff001feee1 = t639;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t640;
    *(uint8_t*)0x7fff001feefe = t641;
    *(uint8_t*)0x7fff001feefd = t642;
    *(uint8_t*)0x7fff001feefc = t643;
    *(uint8_t*)0x7fff001feefb = t644;
    *(uint8_t*)0x7fff001feefa = t645;
    *(uint8_t*)0x7fff001feef9 = t646;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t647;
    *(uint8_t*)0x7fff001fef0e = t648;
    *(uint8_t*)0x7fff001fef0d = t649;
    *(uint8_t*)0x7fff001fef0c = t650;
    *(uint8_t*)0x7fff001fef0b = t651;
    *(uint8_t*)0x7fff001fef0a = t652;
    *(uint8_t*)0x7fff001fef09 = t653;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t654;
    *(uint8_t*)0x7fff001fef36 = t655;
    *(uint8_t*)0x7fff001fef35 = t656;
    *(uint8_t*)0x7fff001fef34 = t657;
    *(uint8_t*)0x7fff001fef33 = t658;
    *(uint8_t*)0x7fff001fef32 = t659;
    *(uint8_t*)0x7fff001fef31 = t660;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t661;
    *(uint8_t*)0x7fff001fef66 = t662;
    *(uint8_t*)0x7fff001fef65 = t663;
    *(uint8_t*)0x7fff001fef64 = t664;
    *(uint8_t*)0x7fff001fef63 = t665;
    *(uint8_t*)0x7fff001fef62 = t666;
    *(uint8_t*)0x7fff001fef61 = t667;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t668;
    *(uint8_t*)0x7fff001fef7e = t669;
    *(uint8_t*)0x7fff001fef7d = t670;
    *(uint8_t*)0x7fff001fef7c = t671;
    *(uint8_t*)0x7fff001fef7b = t672;
    *(uint8_t*)0x7fff001fef7a = t673;
    *(uint8_t*)0x7fff001fef79 = t674;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t675;
    *(uint8_t*)0x7fff001fefbe = t676;
    *(uint8_t*)0x7fff001fefbd = t677;
    *(uint8_t*)0x7fff001fefbc = t678;
    *(uint8_t*)0x7fff001fefbb = t679;
    *(uint8_t*)0x7fff001fefba = t680;
    *(uint8_t*)0x7fff001fefb9 = t681;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1804070f1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180896c00: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180896c0e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180896c23: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180e50f2b: push rbp
    *(uint8_t*)0x7fff001fee37 = t675;
    *(uint8_t*)0x7fff001fee36 = t676;
    *(uint8_t*)0x7fff001fee35 = t677;
    *(uint8_t*)0x7fff001fee34 = t678;
    *(uint8_t*)0x7fff001fee33 = t679;
    *(uint8_t*)0x7fff001fee32 = t680;
    *(uint8_t*)0x7fff001fee31 = t681;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e50f46: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x180e50f62: cmp r9d, 0x68
    *(bytes<0>*)<sym> = 0x138fd73;

    // 0x180e50f7e: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = 0x76e95d7;

    // 0x180e50ff4: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3023;

    // 0x180e5106d: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v2992;

    // 0x180e5109d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x74af6397766d4985;

    // 0x180e510b4: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2946;

    // 0x180e510bc: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v3277;

    // 0x180e510c3: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3249;

    // 0x180e510d4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x226534b082acd4c;

    // 0x180e51175: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3326;

    // 0x180e511c3: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3591;

    // 0x180e511ca: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v3606;

    // 0x180e511e3: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3641;

    // 0x180e51226: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3719;

    // 0x180e5123a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3741;

    // 0x180e51342: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4046;

    // 0x180e5139c: cmp r14, rcx
    *(bytes<0>*)<sym> = t682;

    // 0x180e513c8: movzx ecx, r9b
    *(bytes<0>*)<sym> = t683;
    *(bytes<0>*)<sym> = t684;

    // 0x180e513cc: and r11d, ecx
    *(bytes<0>*)<sym> = t685;

    // 0x180e513cf: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t686;
    *(uint8_t*)0x7fff001fedd6 = t687;
    *(uint8_t*)0x7fff001fedd5 = t688;
    *(uint8_t*)0x7fff001fedd4 = t689;
    *(uint8_t*)0x7fff001fedd3 = t690;
    *(uint8_t*)0x7fff001fedd2 = t691;
    *(uint8_t*)0x7fff001fedd1 = t692;
    *(uint64_t*)0x7fff001fedd0 = v4216;

    // 0x180e513dd: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t693;
    *(uint8_t*)0x7fff001fed6e = t694;
    *(uint8_t*)0x7fff001fed6d = t695;
    *(uint8_t*)0x7fff001fed6c = t696;
    *(uint8_t*)0x7fff001fed6b = t697;
    *(uint8_t*)0x7fff001fed6a = t698;
    *(uint8_t*)0x7fff001fed69 = t699;
    *(uint64_t*)0x7fff001fed68 = v4245;

    // 0x180e51408: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x8ee9d2b94cb21614;

    // 0x180e51525: cmp r12, rcx
    *(bytes<0>*)<sym> = t700;

    // 0x180e51534: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4626;

    // 0x180e5158e: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4750;

    // 0x180e515b5: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t701;
    *(uint8_t*)0x7fff001fed8e = t702;
    *(uint8_t*)0x7fff001fed8d = t703;
    *(uint8_t*)0x7fff001fed8c = t704;
    *(uint8_t*)0x7fff001fed8b = t705;
    *(uint8_t*)0x7fff001fed8a = t706;
    *(uint8_t*)0x7fff001fed89 = t707;
    *(uint64_t*)0x7fff001fed88 = v4801;

    // 0x180e515ea: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v4872;

    // 0x180e515fb: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t708;
    *(uint8_t*)0x7fff001fed7e = t709;
    *(uint8_t*)0x7fff001fed7d = t710;
    *(uint8_t*)0x7fff001fed7c = t711;
    *(uint8_t*)0x7fff001fed7b = t712;
    *(uint8_t*)0x7fff001fed7a = t713;
    *(uint8_t*)0x7fff001fed79 = t714;
    *(uint64_t*)0x7fff001fed78 = v4910;

    // 0x180e5165e: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v5031;

    // 0x180e516b5: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t715;
    *(uint8_t*)0x7fff001fed86 = t716;
    *(uint8_t*)0x7fff001fed85 = t717;
    *(uint8_t*)0x7fff001fed84 = t718;
    *(uint8_t*)0x7fff001fed83 = t719;
    *(uint8_t*)0x7fff001fed82 = t720;
    *(uint8_t*)0x7fff001fed81 = t721;
    *(uint64_t*)0x7fff001fed80 = v5113;

    // 0x180e516c4: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v5134;

    // 0x180e516ef: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x180e516f9: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t722;
    *(uint8_t*)0x7fff001fedfe = t723;
    *(uint8_t*)0x7fff001fedfd = t724;
    *(uint8_t*)0x7fff001fedfc = t725;
    *(uint8_t*)0x7fff001fedfb = t726;
    *(uint8_t*)0x7fff001fedfa = t727;
    *(uint8_t*)0x7fff001fedf9 = t728;
    *(uint64_t*)0x7fff001fedf8 = v5216;

    // 0x180e51704: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t729;
    *(uint8_t*)0x7fff001feda6 = t730;
    *(uint8_t*)0x7fff001feda5 = t731;
    *(uint8_t*)0x7fff001feda4 = t732;
    *(uint8_t*)0x7fff001feda3 = t733;
    *(uint8_t*)0x7fff001feda2 = t734;
    *(uint8_t*)0x7fff001feda1 = t735;
    *(uint64_t*)0x7fff001feda0 = v5229;

    // 0x180e51712: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t736;
    *(uint8_t*)0x7fff001fed96 = t737;
    *(uint8_t*)0x7fff001fed95 = t738;
    *(uint8_t*)0x7fff001fed94 = t739;
    *(uint8_t*)0x7fff001fed93 = t740;
    *(uint8_t*)0x7fff001fed92 = t741;
    *(uint8_t*)0x7fff001fed91 = t742;
    *(uint64_t*)0x7fff001fed90 = v5242;

    // 0x180e51720: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t743;
    *(uint8_t*)0x7fff001fedb6 = t744;
    *(uint8_t*)0x7fff001fedb5 = t745;
    *(uint8_t*)0x7fff001fedb4 = t746;
    *(uint8_t*)0x7fff001fedb3 = t747;
    *(uint8_t*)0x7fff001fedb2 = t748;
    *(uint8_t*)0x7fff001fedb1 = t749;
    *(uint64_t*)0x7fff001fedb0 = v5255;

    // 0x180e5172b: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v5268;

    // 0x180e51739: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t750;
    *(uint8_t*)0x7fff001fee26 = t751;
    *(uint8_t*)0x7fff001fee25 = t752;
    *(uint8_t*)0x7fff001fee24 = t753;
    *(uint8_t*)0x7fff001fee23 = t754;
    *(uint8_t*)0x7fff001fee22 = t755;
    *(uint8_t*)0x7fff001fee21 = t756;
    *(uint64_t*)0x7fff001fee20 = v5281;

    // 0x180e51749: mov dword ptr [r10 + r12], r15d
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x180e51771: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0xfff40000;

    // 0x180e5177a: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0xc0000;

    // 0x180e517c4: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t757;
    *(uint8_t*)0x7fff001fee2e = t758;
    *(uint8_t*)0x7fff001fee2d = t759;
    *(uint8_t*)0x7fff001fee2c = t760;
    *(uint8_t*)0x7fff001fee2b = t761;
    *(uint8_t*)0x7fff001fee2a = t762;
    *(uint8_t*)0x7fff001fee29 = t763;
    *(uint64_t*)0x7fff001fee28 = v5489;

    // 0x180e517cf: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t764;
    *(uint8_t*)0x7fff001fed9e = t765;
    *(uint8_t*)0x7fff001fed9d = t766;
    *(uint8_t*)0x7fff001fed9c = t767;
    *(uint8_t*)0x7fff001fed9b = t768;
    *(uint8_t*)0x7fff001fed9a = t769;
    *(uint8_t*)0x7fff001fed99 = t770;
    *(uint64_t*)0x7fff001fed98 = v5509;

    // 0x180e517dd: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t771;
    *(uint8_t*)0x7fff001fee06 = t772;
    *(uint8_t*)0x7fff001fee05 = t773;
    *(uint8_t*)0x7fff001fee04 = t774;
    *(uint8_t*)0x7fff001fee03 = t775;
    *(uint8_t*)0x7fff001fee02 = t776;
    *(uint8_t*)0x7fff001fee01 = t777;
    *(uint64_t*)0x7fff001fee00 = v5531;

    // 0x180e5181a: mov edx, r9d
    *(bytes<0>*)<sym> = t778;

    // 0x180e5181d: and edx, ecx
    *(bytes<0>*)<sym> = t779;

    // 0x180e5181f: add edx, edx
    *(bytes<0>*)<sym> = t780;

    // 0x180e51821: lea r12d, [rcx + r9]
    *(bytes<0>*)<sym> = t781;

    // 0x180e51828: sub r12d, edx
    *(bytes<0>*)<sym> = t782;

    // 0x180e51839: and esi, edx
    *(bytes<0>*)<sym> = t783;

    // 0x180e5183e: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t784;
    *(uint8_t*)0x7fff001fee0e = t785;
    *(uint8_t*)0x7fff001fee0d = t786;
    *(uint8_t*)0x7fff001fee0c = t787;
    *(uint8_t*)0x7fff001fee0b = t788;
    *(uint8_t*)0x7fff001fee0a = t789;
    *(uint8_t*)0x7fff001fee09 = t790;
    *(uint64_t*)0x7fff001fee08 = v5650;

    // 0x180e51849: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t791;
    *(uint8_t*)0x7fff001fedfe = t792;
    *(uint8_t*)0x7fff001fedfd = t793;
    *(uint8_t*)0x7fff001fedfc = t794;
    *(uint8_t*)0x7fff001fedfb = t795;
    *(uint8_t*)0x7fff001fedfa = t796;
    *(uint8_t*)0x7fff001fedf9 = t797;
    *(uint64_t*)0x7fff001fedf8 = v5670;

    // 0x180e51858: mov ebx, r9d
    *(bytes<0>*)<sym> = t778;

    // 0x180e51860: and ebx, edx
    *(bytes<0>*)<sym> = t798;

    // 0x180e51862: and eax, edx
    *(bytes<0>*)<sym> = t799;

    // 0x180e51864: and r12d, edx
    *(bytes<0>*)<sym> = t800;

    // 0x180e51875: lea r15d, [rdi + r8]
    *(bytes<0>*)<sym> = t801;

    // 0x180e51879: and r8d, edx
    *(bytes<0>*)<sym> = t802;

    // 0x180e5187f: cmp ebx, eax
    *(bytes<0>*)<sym> = t803;

    // 0x180e51888: cmp r12d, eax
    *(bytes<0>*)<sym> = t804;

    // 0x180e5188f: add r15d, r10d
    *(bytes<0>*)<sym> = t805;

    // 0x180e51895: sub r15d, esi
    *(bytes<0>*)<sym> = t806;

    // 0x180e51898: sub r15d, r11d
    *(bytes<0>*)<sym> = t807;

    // 0x180e518b3: and r9d, ecx
    *(bytes<0>*)<sym> = t808;

    // 0x180e518bb: and ebx, ecx
    *(bytes<0>*)<sym> = t809;

    // 0x180e518bd: and r14d, ecx
    *(bytes<0>*)<sym> = t810;

    // 0x180e518ca: cmp r8d, ebx
    *(bytes<0>*)<sym> = t811;

    // 0x180e518d0: add edi, r10d
    *(bytes<0>*)<sym> = t812;

    // 0x180e518d5: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = t813;

    // 0x180e518de: and ecx, r10d
    *(bytes<0>*)<sym> = t814;

    // 0x180e518e1: or ecx, edx
    *(bytes<0>*)<sym> = t815;

    // 0x180e518e5: cmp r14d, ebx
    *(bytes<0>*)<sym> = t816;

    // 0x180e518eb: add esi, r11d
    *(bytes<0>*)<sym> = t817;

    // 0x180e518ee: neg esi
    *(bytes<0>*)<sym> = t818;

    // 0x180e518f2: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = t819;

    // 0x180e518fc: and edi, r11d
    *(bytes<0>*)<sym> = t820;

    // 0x180e518ff: or edi, edx
    *(bytes<0>*)<sym> = t821;

    // 0x180e51901: add edi, r9d
    *(bytes<0>*)<sym> = t822;

    // 0x180e51904: add eax, r15d
    *(bytes<0>*)<sym> = t823;

    // 0x180e51907: add eax, ecx
    *(bytes<0>*)<sym> = t824;

    // 0x180e51909: sub eax, edi
    *(bytes<0>*)<sym> = t825;

    // 0x180e5193c: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t826;
    *(uint8_t*)0x7fff001fee26 = t827;
    *(uint8_t*)0x7fff001fee25 = t828;
    *(uint8_t*)0x7fff001fee24 = t829;
    *(uint8_t*)0x7fff001fee23 = t830;
    *(uint8_t*)0x7fff001fee22 = t831;
    *(uint8_t*)0x7fff001fee21 = t832;
    *(uint64_t*)0x7fff001fee20 = v6098;

    // 0x180e519bb: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6247;

    // 0x180e519e6: cmp r9d, eax
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x180e51a09: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0xfff00020;

    // 0x180e51a13: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0xfffe0;

    // 0x180e51b18: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t833;
    *(uint8_t*)0x7fff001fee46 = t834;
    *(uint8_t*)0x7fff001fee45 = t835;
    *(uint8_t*)0x7fff001fee44 = t836;
    *(uint8_t*)0x7fff001fee43 = t837;
    *(uint8_t*)0x7fff001fee42 = t838;
    *(uint8_t*)0x7fff001fee41 = t839;
    *(uint64_t*)0x7fff001fee40 = v6726;

    // 0x180e51b23: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t840;
    *(uint8_t*)0x7fff001fee4e = t841;
    *(uint8_t*)0x7fff001fee4d = t842;
    *(uint8_t*)0x7fff001fee4c = t843;
    *(uint8_t*)0x7fff001fee4b = t844;
    *(uint8_t*)0x7fff001fee4a = t845;
    *(uint8_t*)0x7fff001fee49 = t846;
    *(uint64_t*)0x7fff001fee48 = v6739;

    // 0x180e51b2c: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t847;
    *(uint8_t*)0x7fff001fee7e = t848;
    *(uint8_t*)0x7fff001fee7d = t849;
    *(uint8_t*)0x7fff001fee7c = t850;
    *(uint8_t*)0x7fff001fee7b = t851;
    *(uint8_t*)0x7fff001fee7a = t852;
    *(uint8_t*)0x7fff001fee79 = t853;
    *(uint64_t*)0x7fff001fee78 = v6752;

    // 0x180e51b31: mov qword ptr [r12 + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t854;
    *(uint8_t*)0x7fff001feebe = t855;
    *(uint8_t*)0x7fff001feebd = t856;
    *(uint8_t*)0x7fff001feebc = t857;
    *(uint8_t*)0x7fff001feebb = t858;
    *(uint8_t*)0x7fff001feeba = t859;
    *(uint8_t*)0x7fff001feeb9 = t860;
    *(uint64_t*)0x7fff001feeb8 = v6179;

    // 0x180e51b36: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t861;
    *(uint8_t*)0x7fff001feec6 = t862;
    *(uint8_t*)0x7fff001feec5 = t863;
    *(uint8_t*)0x7fff001feec4 = t864;
    *(uint8_t*)0x7fff001feec3 = t865;
    *(uint8_t*)0x7fff001feec2 = t866;
    *(uint8_t*)0x7fff001feec1 = t867;
    *(uint64_t*)0x7fff001feec0 = v6574;

    // 0x180e51b3e: mov qword ptr [r12 + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t868;
    *(uint8_t*)0x7fff001feee6 = t869;
    *(uint8_t*)0x7fff001feee5 = t870;
    *(uint8_t*)0x7fff001feee4 = t871;
    *(uint8_t*)0x7fff001feee3 = t872;
    *(uint8_t*)0x7fff001feee2 = t873;
    *(uint8_t*)0x7fff001feee1 = t874;
    *(uint64_t*)0x7fff001feee0 = v6596;

    // 0x180e51b46: mov qword ptr [r12 + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t875;
    *(uint8_t*)0x7fff001fef66 = t876;
    *(uint8_t*)0x7fff001fef65 = t877;
    *(uint8_t*)0x7fff001fef64 = t878;
    *(uint8_t*)0x7fff001fef63 = t879;
    *(uint8_t*)0x7fff001fef62 = t880;
    *(uint8_t*)0x7fff001fef61 = t881;
    *(uint64_t*)0x7fff001fef60 = v6650;

    // 0x180e51b4e: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t882;
    *(uint8_t*)0x7fff001fefde = t883;
    *(uint8_t*)0x7fff001fefdd = t884;
    *(uint8_t*)0x7fff001fefdc = t885;
    *(uint8_t*)0x7fff001fefdb = t886;
    *(uint8_t*)0x7fff001fefda = t887;
    *(uint8_t*)0x7fff001fefd9 = t888;
    *(uint64_t*)0x7fff001fefd8 = v6700;

    // 0x18000fc42: push rsi
    *(uint8_t*)0x7fff001feff7 = t889;
    *(uint8_t*)0x7fff001feff6 = t890;
    *(uint8_t*)0x7fff001feff5 = t891;
    *(uint8_t*)0x7fff001feff4 = t892;
    *(uint8_t*)0x7fff001feff3 = t893;
    *(uint8_t*)0x7fff001feff2 = t894;
    *(uint8_t*)0x7fff001feff1 = t895;
    *(uint64_t*)0x7fff001feff0 = v7009;

    // 0x18000fc43: push rdi
    *(uint8_t*)0x7fff001fefef = t896;
    *(uint8_t*)0x7fff001fefee = t897;
    *(uint8_t*)0x7fff001fefed = t898;
    *(uint8_t*)0x7fff001fefec = t899;
    *(uint8_t*)0x7fff001fefeb = t900;
    *(uint8_t*)0x7fff001fefea = t901;
    *(uint8_t*)0x7fff001fefe9 = t902;
    *(uint64_t*)0x7fff001fefe8 = v6967;

    // 0x18000fc44: push rbx
    *(uint8_t*)0x7fff001fefe7 = t903;
    *(uint8_t*)0x7fff001fefe6 = t904;
    *(uint8_t*)0x7fff001fefe5 = t905;
    *(uint8_t*)0x7fff001fefe4 = t906;
    *(uint8_t*)0x7fff001fefe3 = t907;
    *(uint8_t*)0x7fff001fefe2 = t908;
    *(uint8_t*)0x7fff001fefe1 = t909;
    *(uint64_t*)0x7fff001fefe0 = v7001;

    // 0x18000fce3: test r10, rcx
    *(bytes<0>*)<sym> = t910;

    // 0x18000fd16: cmp r10, rsi
    *(bytes<0>*)<sym> = t911;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t912;
    *(uint8_t*)0x7fff001fee4e = t913;
    *(uint8_t*)0x7fff001fee4d = t914;
    *(uint8_t*)0x7fff001fee4c = t915;
    *(uint8_t*)0x7fff001fee4b = t916;
    *(uint8_t*)0x7fff001fee4a = t917;
    *(uint8_t*)0x7fff001fee49 = t918;
    *(uint64_t*)0x7fff001fee48 = v7281;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t919;
    *(uint8_t*)0x7fff001fee36 = t920;
    *(uint8_t*)0x7fff001fee35 = t921;
    *(uint8_t*)0x7fff001fee34 = t922;
    *(uint8_t*)0x7fff001fee33 = t923;
    *(uint8_t*)0x7fff001fee32 = t924;
    *(uint8_t*)0x7fff001fee31 = t925;
    *(uint64_t*)0x7fff001fee30 = v7276;

    // 0x18039013c: pushfq
    *(uint8_t*)0x7fff001fee2f = t926;
    *(uint8_t*)0x7fff001fee2e = t927;
    *(uint8_t*)0x7fff001fee2d = t928;
    *(uint8_t*)0x7fff001fee2c = t929;
    *(uint8_t*)0x7fff001fee2b = t930;
    *(uint8_t*)0x7fff001fee2a = t931;
    *(uint8_t*)0x7fff001fee29 = t932;
    *(uint64_t*)0x7fff001fee28 = t211;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = t933;
    *(uint8_t*)0x7fff001fee56 = t934;
    *(uint8_t*)0x7fff001fee55 = t935;
    *(uint8_t*)0x7fff001fee54 = t936;
    *(uint8_t*)0x7fff001fee53 = t937;
    *(uint8_t*)0x7fff001fee52 = t938;
    *(uint8_t*)0x7fff001fee51 = t932;
    *(uint64_t*)0x7fff001fee50 = v7339;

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
    *(uint8_t*)0x7fff001fee7f = t939;
    *(uint8_t*)0x7fff001fee7e = t940;
    *(uint8_t*)0x7fff001fee7d = t941;
    *(uint8_t*)0x7fff001fee7c = t942;
    *(uint8_t*)0x7fff001fee7b = t943;
    *(uint8_t*)0x7fff001fee7a = t944;
    *(uint8_t*)0x7fff001fee79 = t945;
    *(uint64_t*)0x7fff001fee78 = v7263;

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
    *(uint8_t*)0x7fff001fee2f = t919;
    *(uint8_t*)0x7fff001fee2e = t920;
    *(uint8_t*)0x7fff001fee2d = t921;
    *(uint8_t*)0x7fff001fee2c = t922;
    *(uint8_t*)0x7fff001fee2b = t923;
    *(uint8_t*)0x7fff001fee2a = t924;
    *(uint8_t*)0x7fff001fee29 = t925;
    *(uint64_t*)0x7fff001fee28 = v7353;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t946;
    *(uint8_t*)0x7fff001fee26 = t947;
    *(uint8_t*)0x7fff001fee25 = t948;
    *(uint8_t*)0x7fff001fee24 = t949;
    *(uint8_t*)0x7fff001fee23 = t950;
    *(uint8_t*)0x7fff001fee22 = t951;
    *(uint8_t*)0x7fff001fee21 = t952;
    *(uint64_t*)0x7fff001fee20 = v7278;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v7464;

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
    *(uint8_t*)0x7fff001feebf = t953;
    *(uint8_t*)0x7fff001feebe = t954;
    *(uint8_t*)0x7fff001feebd = t955;
    *(uint8_t*)0x7fff001feebc = t956;
    *(uint8_t*)0x7fff001feebb = t957;
    *(uint8_t*)0x7fff001feeba = t958;
    *(uint8_t*)0x7fff001feeb9 = t959;
    *(uint64_t*)0x7fff001feeb8 = v7142;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t939;
    *(uint8_t*)0x7fff001feec6 = t940;
    *(uint8_t*)0x7fff001feec5 = t941;
    *(uint8_t*)0x7fff001feec4 = t942;
    *(uint8_t*)0x7fff001feec3 = t943;
    *(uint8_t*)0x7fff001feec2 = t944;
    *(uint8_t*)0x7fff001feec1 = t945;
    *(uint64_t*)0x7fff001feec0 = v7261;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = t960;
    *(uint8_t*)0x7fff001feece = t961;
    *(uint8_t*)0x7fff001feecd = t962;
    *(uint8_t*)0x7fff001feecc = t963;
    *(uint8_t*)0x7fff001feecb = t964;
    *(uint8_t*)0x7fff001feeca = t965;
    *(uint8_t*)0x7fff001feec9 = t966;
    *(uint64_t*)0x7fff001feec8 = v7172;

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
    *(uint8_t*)0x7fff001feee7 = t967;
    *(uint8_t*)0x7fff001feee6 = t968;
    *(uint8_t*)0x7fff001feee5 = t969;
    *(uint8_t*)0x7fff001feee4 = t970;
    *(uint8_t*)0x7fff001feee3 = t971;
    *(uint8_t*)0x7fff001feee2 = t972;
    *(uint8_t*)0x7fff001feee1 = t973;
    *(uint64_t*)0x7fff001feee0 = v6989;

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
    *(uint8_t*)0x7fff001feeff = t974;
    *(uint8_t*)0x7fff001feefe = t975;
    *(uint8_t*)0x7fff001feefd = t976;
    *(uint8_t*)0x7fff001feefc = t977;
    *(uint8_t*)0x7fff001feefb = t978;
    *(uint8_t*)0x7fff001feefa = t979;
    *(uint8_t*)0x7fff001feef9 = t980;
    *(uint64_t*)0x7fff001feef8 = v6993;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t919;
    *(uint8_t*)0x7fff001fee36 = t920;
    *(uint8_t*)0x7fff001fee35 = t921;
    *(uint8_t*)0x7fff001fee34 = t922;
    *(uint8_t*)0x7fff001fee33 = t923;
    *(uint8_t*)0x7fff001fee32 = t924;
    *(uint8_t*)0x7fff001fee31 = t925;
    *(uint64_t*)0x7fff001fee30 = v7480;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7628;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t919;
    *(uint8_t*)0x7fff001fef0e = t920;
    *(uint8_t*)0x7fff001fef0d = t921;
    *(uint8_t*)0x7fff001fef0c = t922;
    *(uint8_t*)0x7fff001fef0b = t923;
    *(uint8_t*)0x7fff001fef0a = t924;
    *(uint8_t*)0x7fff001fef09 = t925;
    *(uint64_t*)0x7fff001fef08 = v7221;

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
    *(uint8_t*)0x7fff001fef37 = t981;
    *(uint8_t*)0x7fff001fef36 = t982;
    *(uint8_t*)0x7fff001fef35 = t983;
    *(uint8_t*)0x7fff001fef34 = t984;
    *(uint8_t*)0x7fff001fef33 = t985;
    *(uint8_t*)0x7fff001fef32 = t986;
    *(uint8_t*)0x7fff001fef31 = t987;
    *(uint64_t*)0x7fff001fef30 = v7477;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v7003;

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
    *(uint8_t*)0x7fff001fef67 = t988;
    *(uint8_t*)0x7fff001fef66 = t989;
    *(uint8_t*)0x7fff001fef65 = t990;
    *(uint8_t*)0x7fff001fef64 = t991;
    *(uint8_t*)0x7fff001fef63 = t992;
    *(uint8_t*)0x7fff001fef62 = t993;
    *(uint8_t*)0x7fff001fef61 = t994;
    *(uint64_t*)0x7fff001fef60 = v7284;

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
    *(uint8_t*)0x7fff001fef7f = t995;
    *(uint8_t*)0x7fff001fef7e = t996;
    *(uint8_t*)0x7fff001fef7d = t997;
    *(uint8_t*)0x7fff001fef7c = t998;
    *(uint8_t*)0x7fff001fef7b = t999;
    *(uint8_t*)0x7fff001fef7a = t1000;
    *(uint8_t*)0x7fff001fef79 = t1001;
    *(uint64_t*)0x7fff001fef78 = v7013;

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
    *(uint8_t*)0x7fff001fefb7 = t919;
    *(uint8_t*)0x7fff001fefb6 = t920;
    *(uint8_t*)0x7fff001fefb5 = t921;
    *(uint8_t*)0x7fff001fefb4 = t922;
    *(uint8_t*)0x7fff001fefb3 = t923;
    *(uint8_t*)0x7fff001fefb2 = t924;
    *(uint8_t*)0x7fff001fefb1 = t925;
    *(uint64_t*)0x7fff001fefb0 = v7641;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t1002;
    *(uint8_t*)0x7fff001fefbe = t1003;
    *(uint8_t*)0x7fff001fefbd = t1004;
    *(uint8_t*)0x7fff001fefbc = t1005;
    *(uint8_t*)0x7fff001fefbb = t1006;
    *(uint8_t*)0x7fff001fefba = t1007;
    *(uint8_t*)0x7fff001fefb9 = t1008;
    *(uint64_t*)0x7fff001fefb8 = v7023;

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
    *(uint8_t*)0x7fff001fefd7 = t1009;
    *(uint8_t*)0x7fff001fefd6 = t1010;
    *(uint8_t*)0x7fff001fefd5 = t1011;
    *(uint8_t*)0x7fff001fefd4 = t1012;
    *(uint8_t*)0x7fff001fefd3 = t1013;
    *(uint8_t*)0x7fff001fefd2 = t1014;
    *(uint8_t*)0x7fff001fefd1 = t1015;
    *(uint64_t*)0x7fff001fefd0 = v7273;

    // 0x1803a695c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7907;

    // 0x1800e8ea0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7940;

    // 0x1800e8eb1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7961;

    // 0x1816a4ccd: push rbp
    *(uint8_t*)0x7fff001fee37 = t1002;
    *(uint8_t*)0x7fff001fee36 = t1003;
    *(uint8_t*)0x7fff001fee35 = t1004;
    *(uint8_t*)0x7fff001fee34 = t1005;
    *(uint8_t*)0x7fff001fee33 = t1006;
    *(uint8_t*)0x7fff001fee32 = t1007;
    *(uint8_t*)0x7fff001fee31 = t1008;
    *(uint64_t*)0x7fff001fee30 = v7023;

    // 0x1816a4cdb: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v7903;

    // 0x1816a4ce6: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x29;
    *(uint8_t*)0x7fff001fed56 = 0x6;
    *(uint8_t*)0x7fff001fed55 = 0x52;
    *(uint8_t*)0x7fff001fed54 = 0xbe;
    *(uint8_t*)0x7fff001fed53 = 0xf0;
    *(uint8_t*)0x7fff001fed52 = 0x5f;
    *(uint8_t*)0x7fff001fed51 = 0xb9;
    *(uint64_t*)0x7fff001fed50 = v8035;

    // 0x1816a4d16: cmp r12, rax
    *(bytes<0>*)<sym> = 0x79b86636428ef831;

    // 0x1816a4d1d: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v8078;

    // 0x1816a4d30: cmp r12, rax
    *(bytes<0>*)<sym> = 0x79b86636428ef832;

    // 0x1816a4d37: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v8108;

    // 0x1816a4d48: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe2bfa633fa3d0652;

    // 0x1816a4d4f: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v8138;

    // 0x1816a4d5d: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe2bfa633fa3d0651;

    // 0x1816a4d9e: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t1016;
    *(uint8_t*)0x7fff001fed86 = t1017;
    *(uint8_t*)0x7fff001fed85 = t1018;
    *(uint8_t*)0x7fff001fed84 = t1019;
    *(uint8_t*)0x7fff001fed83 = t1020;
    *(uint8_t*)0x7fff001fed82 = t1021;
    *(uint8_t*)0x7fff001fed81 = t1022;
    *(uint64_t*)0x7fff001fed80 = v8230;

    // 0x1816a4db1: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t939;
    *(uint8_t*)0x7fff001fee16 = t940;
    *(uint8_t*)0x7fff001fee15 = t941;
    *(uint8_t*)0x7fff001fee14 = t942;
    *(uint8_t*)0x7fff001fee13 = t943;
    *(uint8_t*)0x7fff001fee12 = t944;
    *(uint8_t*)0x7fff001fee11 = t945;
    *(uint64_t*)0x7fff001fee10 = v8245;

    // 0x1816a4db9: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v8258;

    // 0x1816a4dc4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t1023;
    *(uint8_t*)0x7fff001fee0e = t1024;
    *(uint8_t*)0x7fff001fee0d = t1025;
    *(uint8_t*)0x7fff001fee0c = t1026;
    *(uint8_t*)0x7fff001fee0b = t1027;
    *(uint8_t*)0x7fff001fee0a = t1028;
    *(uint8_t*)0x7fff001fee09 = t1029;
    *(uint64_t*)0x7fff001fee08 = v8271;

    // 0x1816a4dcf: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t939;
    *(uint8_t*)0x7fff001fee06 = t940;
    *(uint8_t*)0x7fff001fee05 = t941;
    *(uint8_t*)0x7fff001fee04 = t942;
    *(uint8_t*)0x7fff001fee03 = t943;
    *(uint8_t*)0x7fff001fee02 = t944;
    *(uint8_t*)0x7fff001fee01 = t945;
    *(uint64_t*)0x7fff001fee00 = v8284;

    // 0x1816a4dda: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t1030;
    *(uint8_t*)0x7fff001fed8e = t1031;
    *(uint8_t*)0x7fff001fed8d = t1032;
    *(uint8_t*)0x7fff001fed8c = t1033;
    *(uint8_t*)0x7fff001fed8b = t1034;
    *(uint8_t*)0x7fff001fed8a = t1035;
    *(uint8_t*)0x7fff001fed89 = t1036;
    *(uint64_t*)0x7fff001fed88 = v8297;

    // 0x1816a4de8: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t1037;
    *(uint8_t*)0x7fff001feda6 = t1038;
    *(uint8_t*)0x7fff001feda5 = t1039;
    *(uint8_t*)0x7fff001feda4 = t1040;
    *(uint8_t*)0x7fff001feda3 = t1041;
    *(uint8_t*)0x7fff001feda2 = t1042;
    *(uint8_t*)0x7fff001feda1 = t1043;
    *(uint64_t*)0x7fff001feda0 = v8310;

    // 0x1816a4df6: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t919;
    *(uint8_t*)0x7fff001fece6 = t920;
    *(uint8_t*)0x7fff001fece5 = t921;
    *(uint8_t*)0x7fff001fece4 = t922;
    *(uint8_t*)0x7fff001fece3 = t923;
    *(uint8_t*)0x7fff001fece2 = t924;
    *(uint8_t*)0x7fff001fece1 = t925;
    *(uint64_t*)0x7fff001fece0 = v8323;

    // 0x1816a4e04: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t1044;
    *(uint8_t*)0x7fff001fedd6 = t1045;
    *(uint8_t*)0x7fff001fedd5 = t1046;
    *(uint8_t*)0x7fff001fedd4 = t1047;
    *(uint8_t*)0x7fff001fedd3 = t1048;
    *(uint8_t*)0x7fff001fedd2 = t1049;
    *(uint8_t*)0x7fff001fedd1 = t1050;
    *(uint64_t*)0x7fff001fedd0 = v8336;

    // 0x1816a4e0f: mov qword ptr [rbp - 0x138], r13
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x60;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v8349;

    // 0x1816a4e1d: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = t1051;
    *(uint8_t*)0x7fff001fecf6 = t1052;
    *(uint8_t*)0x7fff001fecf5 = t1053;
    *(uint8_t*)0x7fff001fecf4 = t1054;
    *(uint8_t*)0x7fff001fecf3 = t1055;
    *(uint8_t*)0x7fff001fecf2 = t1056;
    *(uint8_t*)0x7fff001fecf1 = t1057;
    *(uint64_t*)0x7fff001fecf0 = v8362;

    // 0x1816a4e2b: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t1058;
    *(uint8_t*)0x7fff001fed9e = t1059;
    *(uint8_t*)0x7fff001fed9d = t1060;
    *(uint8_t*)0x7fff001fed9c = t1061;
    *(uint8_t*)0x7fff001fed9b = t1062;
    *(uint8_t*)0x7fff001fed9a = t1063;
    *(uint8_t*)0x7fff001fed99 = t1064;
    *(uint64_t*)0x7fff001fed98 = v8375;

    // 0x1816a4e39: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t919;
    *(uint8_t*)0x7fff001fedae = t920;
    *(uint8_t*)0x7fff001fedad = t921;
    *(uint8_t*)0x7fff001fedac = t922;
    *(uint8_t*)0x7fff001fedab = t923;
    *(uint8_t*)0x7fff001fedaa = t924;
    *(uint8_t*)0x7fff001feda9 = t925;
    *(uint64_t*)0x7fff001feda8 = v8388;

    // 0x1816a4e51: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x7fff001fecd7 = t1030;
    *(uint8_t*)0x7fff001fecd6 = t1031;
    *(uint8_t*)0x7fff001fecd5 = t1032;
    *(uint8_t*)0x7fff001fecd4 = t1033;
    *(uint8_t*)0x7fff001fecd3 = t1034;
    *(uint8_t*)0x7fff001fecd2 = t1035;
    *(uint8_t*)0x7fff001fecd1 = t1036;
    *(uint64_t*)0x7fff001fecd0 = v8297;

    // 0x1816a4e89: mov qword ptr [r8 + rdi], rax
    *(uint8_t*)0x7fff001fecd7 = t1037;
    *(uint8_t*)0x7fff001fecd6 = t1038;
    *(uint8_t*)0x7fff001fecd5 = t1039;
    *(uint8_t*)0x7fff001fecd4 = t1040;
    *(uint8_t*)0x7fff001fecd3 = t1041;
    *(uint8_t*)0x7fff001fecd2 = t1042;
    *(uint8_t*)0x7fff001fecd1 = t1043;
    *(uint64_t*)0x7fff001fecd0 = v8310;

    // 0x1816a4ec1: mov qword ptr [r8 + rdi], rcx
    *(uint8_t*)0x7fff001fecd7 = t1058;
    *(uint8_t*)0x7fff001fecd6 = t1059;
    *(uint8_t*)0x7fff001fecd5 = t1060;
    *(uint8_t*)0x7fff001fecd4 = t1061;
    *(uint8_t*)0x7fff001fecd3 = t1062;
    *(uint8_t*)0x7fff001fecd2 = t1063;
    *(uint8_t*)0x7fff001fecd1 = t1064;
    *(uint64_t*)0x7fff001fecd0 = v8375;

    // 0x1816a4ef9: mov qword ptr [r8 + rdi], r13
    *(uint64_t*)0x7fff001fecd0 = v8349;

    // 0x1816a4f31: mov qword ptr [r8 + rdi], rbx
    *(uint8_t*)0x7fff001fecd7 = t1051;
    *(uint8_t*)0x7fff001fecd6 = t1052;
    *(uint8_t*)0x7fff001fecd5 = t1053;
    *(uint8_t*)0x7fff001fecd4 = t1054;
    *(uint8_t*)0x7fff001fecd3 = t1055;
    *(uint8_t*)0x7fff001fecd2 = t1056;
    *(uint8_t*)0x7fff001fecd1 = t1057;
    *(uint64_t*)0x7fff001fecd0 = v8362;

    // 0x1816a4f69: mov qword ptr [r8 + rdi], r10
    *(uint8_t*)0x7fff001fecd7 = t1016;
    *(uint8_t*)0x7fff001fecd6 = t1017;
    *(uint8_t*)0x7fff001fecd5 = t1018;
    *(uint8_t*)0x7fff001fecd4 = t1019;
    *(uint8_t*)0x7fff001fecd3 = t1020;
    *(uint8_t*)0x7fff001fecd2 = t1021;
    *(uint8_t*)0x7fff001fecd1 = t1022;
    *(uint64_t*)0x7fff001fecd0 = v8230;

    // 0x1816a4fa1: mov qword ptr [r8 + rdi], rsi
    *(uint8_t*)0x7fff001fecd7 = t1065;
    *(uint8_t*)0x7fff001fecd6 = t1066;
    *(uint8_t*)0x7fff001fecd5 = t1067;
    *(uint8_t*)0x7fff001fecd4 = t1068;
    *(uint8_t*)0x7fff001fecd3 = t1069;
    *(uint8_t*)0x7fff001fecd2 = t1070;
    *(uint8_t*)0x7fff001fecd1 = t1071;
    *(uint64_t*)0x7fff001fecd0 = v8401;

    // 0x1816a4fdd: mov qword ptr [rdi + rsi], rax
    *(uint8_t*)0x7fff001fecd7 = t1072;
    *(uint8_t*)0x7fff001fecd6 = t1073;
    *(uint8_t*)0x7fff001fecd5 = t1074;
    *(uint8_t*)0x7fff001fecd4 = t1075;
    *(uint8_t*)0x7fff001fecd3 = t1076;
    *(uint8_t*)0x7fff001fecd2 = t1077;
    *(uint8_t*)0x7fff001fecd1 = t1078;
    *(uint64_t*)0x7fff001fecd0 = v8839;

    // 0x1816a5015: movups xmmword ptr [rdi + rsi], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x1816a5067: mov qword ptr [r8 + rsi], r9
    *(uint64_t*)0x7fff001fecd0 = v8980;

    // 0x1816a50a9: mov qword ptr [r8 + rdi], rsi
    *(uint64_t*)0x7fff001fecd0 = v8961;

    // 0x1816a50be: lea edi, [rax + 0xc]
    *(bytes<0>*)<sym> = t1079;

    // 0x1816a50c6: and edi, ecx
    *(bytes<0>*)<sym> = t1080;

    // 0x1816a50d1: cmp edi, 0xc
    *(bytes<0>*)<sym> = t1081;

    // 0x1816a50d7: add r8d, ebx
    *(bytes<0>*)<sym> = t1082;

    // 0x1816a50ee: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t1083;

    // 0x1816a50f9: and r10d, ebx
    *(bytes<0>*)<sym> = t1084;

    // 0x1816a50fc: add r10d, r9d
    *(bytes<0>*)<sym> = t1085;

    // 0x1816a514f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9294;

    // 0x1816a5180: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x68bf6c85997b0fc6;

    // 0x1816a5186: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v9355;

    // 0x1816a51ce: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x12;
    *(uint8_t*)0x7fff001fed7e = 0xc6;
    *(uint8_t*)0x7fff001fed7d = 0x71;
    *(uint8_t*)0x7fff001fed7c = 0xf9;
    *(uint8_t*)0x7fff001fed7b = 0x8b;
    *(uint8_t*)0x7fff001fed7a = 0x62;
    *(uint8_t*)0x7fff001fed79 = 0x93;
    *(uint64_t*)0x7fff001fed78 = v9451;

    // 0x1816a5205: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x4;
    *(uint8_t*)0x7fff001fecec = 0xb1;
    *(uint8_t*)0x7fff001feceb = 0x9c;
    *(uint8_t*)0x7fff001fecea = 0x7e;
    *(uint8_t*)0x7fff001fece9 = 0x62;
    *(uint64_t*)0x7fff001fece8 = v9514;

    // 0x1816a520c: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v8048;

    // 0x1816a5220: mov qword ptr [rcx + rsi], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x4;
    *(uint8_t*)0x7fff001fecd4 = 0xb1;
    *(uint8_t*)0x7fff001fecd3 = 0x9c;
    *(uint8_t*)0x7fff001fecd2 = 0x7e;
    *(uint8_t*)0x7fff001fecd1 = 0x62;
    *(uint64_t*)0x7fff001fecd0 = v9514;

    // 0x1816a524b: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x1a;
    *(uint8_t*)0x7fff001fed16 = 0x5a;
    *(uint8_t*)0x7fff001fed15 = 0xa8;
    *(uint8_t*)0x7fff001fed14 = 0x6;
    *(uint8_t*)0x7fff001fed13 = 0xb0;
    *(uint8_t*)0x7fff001fed12 = 0x7;
    *(uint8_t*)0x7fff001fed11 = 0x61;
    *(uint64_t*)0x7fff001fed10 = v9611;

    // 0x1816a5342: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x68;

    // 0x1816a5387: cmp rbx, rcx
    *(bytes<0>*)<sym> = t1086;

    // 0x1816a5392: and ecx, edi
    *(bytes<0>*)<sym> = t1087;

    // 0x1816a5397: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t1088;
    *(uint8_t*)0x7fff001fed76 = t1089;
    *(uint8_t*)0x7fff001fed75 = t1090;
    *(uint8_t*)0x7fff001fed74 = t1091;
    *(uint8_t*)0x7fff001fed73 = t1092;
    *(uint8_t*)0x7fff001fed72 = t1093;
    *(uint8_t*)0x7fff001fed71 = t1094;
    *(uint64_t*)0x7fff001fed70 = v9995;

    // 0x1816a542f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t1095;
    *(uint8_t*)0x7fff001fedb6 = t1096;
    *(uint8_t*)0x7fff001fedb5 = t1097;
    *(uint8_t*)0x7fff001fedb4 = t1098;
    *(uint8_t*)0x7fff001fedb3 = t1099;
    *(uint8_t*)0x7fff001fedb2 = t1100;
    *(uint8_t*)0x7fff001fedb1 = t1101;
    *(uint64_t*)0x7fff001fedb0 = v10168;

    // 0x1816a544d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t1102;
    *(uint8_t*)0x7fff001fedbe = t1103;
    *(uint8_t*)0x7fff001fedbd = t1104;
    *(uint8_t*)0x7fff001fedbc = t1105;
    *(uint8_t*)0x7fff001fedbb = t1106;
    *(uint8_t*)0x7fff001fedba = t1107;
    *(uint8_t*)0x7fff001fedb9 = t1108;
    *(uint64_t*)0x7fff001fedb8 = v10206;

    // 0x1816a5493: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t1109;
    *(uint8_t*)0x7fff001fedc6 = t1110;
    *(uint8_t*)0x7fff001fedc5 = t1111;
    *(uint8_t*)0x7fff001fedc4 = t1112;
    *(uint8_t*)0x7fff001fedc3 = t1113;
    *(uint8_t*)0x7fff001fedc2 = t1114;
    *(uint8_t*)0x7fff001fedc1 = t1115;
    *(uint64_t*)0x7fff001fedc0 = v10288;

    // 0x1816a54a4: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10316;

    // 0x1816a54d2: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10368;

    // 0x1816a55d5: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x45;
    *(uint8_t*)0x7fff001fedf6 = 0x87;
    *(uint8_t*)0x7fff001fedf5 = 0x26;
    *(uint8_t*)0x7fff001fedf4 = 0xf2;
    *(uint64_t*)0x7fff001fedf0 = v8050;

    // 0x1816a55f1: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10716;

    // 0x1816a563f: cmp r13, rcx
    *(bytes<0>*)<sym> = t1116;

    // 0x1816a5675: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10868;

    // 0x1816a5683: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t1117;
    *(uint8_t*)0x7fff001fed06 = t1118;
    *(uint8_t*)0x7fff001fed05 = t1119;
    *(uint8_t*)0x7fff001fed04 = t1120;
    *(uint8_t*)0x7fff001fed03 = t1121;
    *(uint8_t*)0x7fff001fed02 = t1122;
    *(uint8_t*)0x7fff001fed01 = t1123;
    *(uint64_t*)0x7fff001fed00 = v10899;

    // 0x1816a5775: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11167;

    // 0x1816a57c5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfa0549d62299df3;

    // 0x1816a5832: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v11321;

    // 0x1816a5840: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t1124;
    *(uint8_t*)0x7fff001fed1e = t1125;
    *(uint8_t*)0x7fff001fed1d = t1126;
    *(uint8_t*)0x7fff001fed1c = t1127;
    *(uint8_t*)0x7fff001fed1b = t1128;
    *(uint8_t*)0x7fff001fed1a = t1129;
    *(uint8_t*)0x7fff001fed19 = t1130;
    *(uint64_t*)0x7fff001fed18 = v11429;

    // 0x1816a5863: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11471;

    // 0x1816a5874: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v11491;

    // 0x1816a5885: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11515;

    // 0x1816a5892: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v11539;

    // 0x1816a58a9: movzx eax, cl
    *(bytes<0>*)<sym> = t1131;
    *(bytes<0>*)<sym> = t1132;

    // 0x1816a58ac: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t1133;
    *(uint8_t*)0x7fff001fed26 = t1134;
    *(uint8_t*)0x7fff001fed25 = t1135;
    *(uint8_t*)0x7fff001fed24 = t1136;
    *(uint8_t*)0x7fff001fed23 = t1137;
    *(uint8_t*)0x7fff001fed22 = t1138;
    *(uint8_t*)0x7fff001fed21 = t1139;
    *(uint64_t*)0x7fff001fed20 = v11591;

    // 0x1816a58b6: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t1140;
    *(uint8_t*)0x7fff001fedce = t1141;
    *(uint8_t*)0x7fff001fedcd = t1142;
    *(uint8_t*)0x7fff001fedcc = t1143;
    *(uint8_t*)0x7fff001fedcb = t1137;
    *(uint8_t*)0x7fff001fedca = t1138;
    *(uint8_t*)0x7fff001fedc9 = t1139;
    *(uint64_t*)0x7fff001fedc8 = v11604;

    // 0x1816a58c1: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t1144;
    *(uint8_t*)0x7fff001fedbe = t1145;
    *(uint8_t*)0x7fff001fedbd = t1146;
    *(uint8_t*)0x7fff001fedbc = t1147;
    *(uint8_t*)0x7fff001fedbb = t1148;
    *(uint8_t*)0x7fff001fedba = t1149;
    *(uint8_t*)0x7fff001fedb9 = t1150;
    *(uint64_t*)0x7fff001fedb8 = v11626;

    // 0x1816a58d3: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11647;

    // 0x1816a58e0: mov eax, r14d
    *(bytes<0>*)<sym> = t1151;

    // 0x1816a58e3: and eax, ecx
    *(bytes<0>*)<sym> = t1152;

    // 0x1816a58e5: add eax, eax
    *(bytes<0>*)<sym> = t1153;

    // 0x1816a58e7: lea ebx, [r14 + rcx]
    *(bytes<0>*)<sym> = t1154;

    // 0x1816a58f0: and ebx, edx
    *(bytes<0>*)<sym> = t1155;

    // 0x1816a58f2: neg eax
    *(bytes<0>*)<sym> = t1156;

    // 0x1816a58f4: lea esi, [r14 + rax]
    *(bytes<0>*)<sym> = t1157;

    // 0x1816a58f8: add esi, 0x18abba7
    *(bytes<0>*)<sym> = t1158;

    // 0x1816a58fe: and esi, edx
    *(bytes<0>*)<sym> = t1159;

    // 0x1816a590e: and eax, 0x13805ce
    *(bytes<0>*)<sym> = t1160;

    // 0x1816a5915: cmp ebx, ecx
    *(bytes<0>*)<sym> = t1161;

    // 0x1816a591d: cmp esi, ebx
    *(bytes<0>*)<sym> = t1162;

    // 0x1816a5922: add edx, edi
    *(bytes<0>*)<sym> = t1163;

    // 0x1816a592a: lea r8d, [rdx + r11]
    *(bytes<0>*)<sym> = t1164;

    // 0x1816a5931: sub r8d, eax
    *(bytes<0>*)<sym> = t1165;

    // 0x1816a5934: sub r8d, ecx
    *(bytes<0>*)<sym> = t1166;

    // 0x1816a5947: and ebx, r8d
    *(bytes<0>*)<sym> = t1167;

    // 0x1816a594a: and r13d, r8d
    *(bytes<0>*)<sym> = t1168;

    // 0x1816a595b: and r12d, 0x169
    *(bytes<0>*)<sym> = t1169;

    // 0x1816a5965: cmp ebx, r11d
    *(bytes<0>*)<sym> = t1170;

    // 0x1816a596f: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = t1171;

    // 0x1816a5979: and r11d, edi
    *(bytes<0>*)<sym> = t1172;

    // 0x1816a597c: or r11d, r8d
    *(bytes<0>*)<sym> = t1173;

    // 0x1816a5981: cmp r13d, ebx
    *(bytes<0>*)<sym> = t1174;

    // 0x1816a5987: or eax, ecx
    *(bytes<0>*)<sym> = t1175;

    // 0x1816a5989: neg eax
    *(bytes<0>*)<sym> = t1176;

    // 0x1816a598d: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t1177;

    // 0x1816a5996: and edi, ecx
    *(bytes<0>*)<sym> = t1178;

    // 0x1816a5998: or edi, edx
    *(bytes<0>*)<sym> = t1179;

    // 0x1816a599a: add edi, r12d
    *(bytes<0>*)<sym> = t1180;

    // 0x1816a599d: add r11d, r9d
    *(bytes<0>*)<sym> = t1181;

    // 0x1816a59a0: sub r11d, edi
    *(bytes<0>*)<sym> = t1182;

    // 0x1816a59a3: add r11d, 0xb4
    *(bytes<0>*)<sym> = t1183;

    // 0x1816a59be: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t1184;
    *(uint8_t*)0x7fff001fed4e = t1185;
    *(uint8_t*)0x7fff001fed4d = t1186;
    *(uint8_t*)0x7fff001fed4c = t1187;
    *(uint8_t*)0x7fff001fed4b = t1188;
    *(uint8_t*)0x7fff001fed4a = t1189;
    *(uint8_t*)0x7fff001fed49 = t1190;
    *(uint64_t*)0x7fff001fed48 = v12052;

    // 0x1816a5a13: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t939;
    *(uint8_t*)0x7fff001fedc6 = t940;
    *(uint8_t*)0x7fff001fedc5 = t941;
    *(uint8_t*)0x7fff001fedc4 = t942;
    *(uint8_t*)0x7fff001fedc3 = t943;
    *(uint8_t*)0x7fff001fedc2 = t944;
    *(uint8_t*)0x7fff001fedc1 = t945;
    *(uint64_t*)0x7fff001fedc0 = v12165;

    // 0x1816a5a21: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t1191;
    *(uint8_t*)0x7fff001fee16 = t1192;
    *(uint8_t*)0x7fff001fee15 = t1193;
    *(uint8_t*)0x7fff001fee14 = t1194;
    *(uint8_t*)0x7fff001fee13 = t1195;
    *(uint8_t*)0x7fff001fee12 = t1196;
    *(uint8_t*)0x7fff001fee11 = t1197;
    *(uint64_t*)0x7fff001fee10 = v12188;

    // 0x1816a5a4d: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xff629348;

    // 0x1816a5a5a: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1816a5a8f: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x19c7e63;

    // 0x1816a5aa5: cmp edi, esi
    *(bytes<0>*)<sym> = 0xfd9c7e63;

    // 0x1816a5aad: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a5b26: and r8d, 0x6bbe54
    *(bytes<0>*)<sym> = t1198;

    // 0x1816a5b30: cmp rcx, r11
    *(bytes<0>*)<sym> = t1199;

    // 0x1816a5b37: or r10d, r8d
    *(bytes<0>*)<sym> = t1200;

    // 0x1816a5b3a: cmp r11, rdi
    *(bytes<0>*)<sym> = t1201;

    // 0x1816a5b3d: adc eax, 0
    *(bytes<0>*)<sym> = t1202;

    // 0x1816a5b59: sub eax, r10d
    *(bytes<0>*)<sym> = t1203;

    // 0x1816a5b5c: add eax, 0xffb5df2a
    *(bytes<0>*)<sym> = t1204;

    // 0x1816a5b9c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t1205;
    *(uint8_t*)0x7fff001fed96 = t1206;
    *(uint8_t*)0x7fff001fed95 = t1207;
    *(uint8_t*)0x7fff001fed94 = t1208;
    *(uint8_t*)0x7fff001fed93 = t1209;
    *(uint8_t*)0x7fff001fed92 = t1210;
    *(uint8_t*)0x7fff001fed91 = t1211;
    *(uint64_t*)0x7fff001fed90 = v12716;

    // 0x1816a5bf6: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t1212;
    *(uint8_t*)0x7fff001fee16 = t1213;
    *(uint8_t*)0x7fff001fee15 = t1214;
    *(uint8_t*)0x7fff001fee14 = t1215;
    *(uint8_t*)0x7fff001fee13 = t1216;
    *(uint8_t*)0x7fff001fee12 = t1217;
    *(uint8_t*)0x7fff001fee11 = t1218;
    *(uint64_t*)0x7fff001fee10 = v12859;

    // 0x1816a5c8a: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t939;
    *(uint8_t*)0x7fff001fed9e = t940;
    *(uint8_t*)0x7fff001fed9d = t941;
    *(uint8_t*)0x7fff001fed9c = t942;
    *(uint8_t*)0x7fff001fed9b = t943;
    *(uint8_t*)0x7fff001fed9a = t944;
    *(uint8_t*)0x7fff001fed99 = t945;
    *(uint64_t*)0x7fff001fed98 = v13061;

    // 0x1816a5cd6: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t1219;
    *(uint8_t*)0x7fff001fed8e = t1220;
    *(uint8_t*)0x7fff001fed8d = t1221;
    *(uint8_t*)0x7fff001fed8c = t1222;
    *(uint8_t*)0x7fff001fed8b = t1223;
    *(uint8_t*)0x7fff001fed8a = t1224;
    *(uint8_t*)0x7fff001fed89 = t1225;
    *(uint64_t*)0x7fff001fed88 = v13172;

    // 0x1816a5cf2: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t1226;
    *(uint8_t*)0x7fff001feda6 = t1227;
    *(uint8_t*)0x7fff001feda5 = t1228;
    *(uint8_t*)0x7fff001feda4 = t1229;
    *(uint8_t*)0x7fff001feda3 = t1230;
    *(uint8_t*)0x7fff001feda2 = t1231;
    *(uint8_t*)0x7fff001feda1 = t1232;
    *(uint64_t*)0x7fff001feda0 = v13209;

    // 0x1816a5d29: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t1233;
    *(uint8_t*)0x7fff001fedd6 = t1234;
    *(uint8_t*)0x7fff001fedd5 = t1235;
    *(uint8_t*)0x7fff001fedd4 = t1236;
    *(uint8_t*)0x7fff001fedd3 = t1237;
    *(uint8_t*)0x7fff001fedd2 = t1238;
    *(uint8_t*)0x7fff001fedd1 = t1239;
    *(uint64_t*)0x7fff001fedd0 = v13273;

    // 0x1816a5d8e: mov esi, r8d
    *(bytes<0>*)<sym> = t1240;

    // 0x1816a5dbe: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t1241;
    *(uint8_t*)0x7fff001fee06 = t1242;
    *(uint8_t*)0x7fff001fee05 = t1243;
    *(uint8_t*)0x7fff001fee04 = t1244;
    *(uint8_t*)0x7fff001fee03 = t1245;
    *(uint8_t*)0x7fff001fee02 = t1246;
    *(uint8_t*)0x7fff001fee01 = t1247;
    *(uint64_t*)0x7fff001fee00 = v13476;

    // 0x1816a5dc5: mov ecx, edx
    *(bytes<0>*)<sym> = t1240;

    // 0x1816a5dc7: and ecx, 0x7fff
    *(bytes<0>*)<sym> = t1248;

    // 0x1816a5dcd: shl ecx, 2
    *(bytes<0>*)<sym> = t1249;

    // 0x1816a5dd0: mov eax, edx
    *(bytes<0>*)<sym> = t1240;

    // 0x1816a5dd5: and eax, 0xfff8000
    *(bytes<0>*)<sym> = t1250;

    // 0x1816a5dda: lea edx, [rcx + rax*4]
    *(bytes<0>*)<sym> = t1251;

    // 0x1816a5ded: shr esi, 1
    *(bytes<0>*)<sym> = t1252;

    // 0x1816a5df6: shr r9d, 0x1c
    *(bytes<0>*)<sym> = t1253;

    // 0x1816a5dfa: and r9d, 3
    *(bytes<0>*)<sym> = t1254;

    // 0x1816a5dfe: cmp edx, ecx
    *(bytes<0>*)<sym> = t1255;

    // 0x1816a5e00: lea r9d, [r9 + rdi*4]
    *(bytes<0>*)<sym> = t1256;

    // 0x1816a5e04: adc r9d, 0
    *(bytes<0>*)<sym> = t1257;

    // 0x1816a5e0b: shl ecx, 0x1d
    *(bytes<0>*)<sym> = t1258;

    // 0x1816a5e0e: or ecx, esi
    *(bytes<0>*)<sym> = t1259;

    // 0x1816a5e12: lea edx, [rcx + rax]
    *(bytes<0>*)<sym> = t1260;

    // 0x1816a5e15: and ecx, eax
    *(bytes<0>*)<sym> = t1261;

    // 0x1816a5e19: sub edx, ecx
    *(bytes<0>*)<sym> = t1262;

    // 0x1816a5e21: mov esi, r8d
    *(bytes<0>*)<sym> = t1263;

    // 0x1816a5e24: and esi, 0x7fffffff
    *(bytes<0>*)<sym> = t1264;

    // 0x1816a5e3f: and edi, 0x7ffffffe
    *(bytes<0>*)<sym> = t1265;

    // 0x1816a5e45: mov dword ptr [rbp - 0x28], edi
    *(uint8_t*)0x7fff001fee0b = t1266;
    *(uint8_t*)0x7fff001fee0a = t1267;
    *(uint8_t*)0x7fff001fee09 = t1268;
    *(uint32_t*)0x7fff001fee08 = v13692;

    // 0x1816a5e4d: and ebx, eax
    *(bytes<0>*)<sym> = t1269;

    // 0x1816a5e4f: mov dword ptr [rbp - 0x48], ebx
    *(uint8_t*)0x7fff001fedeb = t1270;
    *(uint8_t*)0x7fff001fedea = t1271;
    *(uint8_t*)0x7fff001fede9 = t1272;
    *(uint32_t*)0x7fff001fede8 = v13709;

    // 0x1816a5e52: and ecx, eax
    *(bytes<0>*)<sym> = t1273;

    // 0x1816a5e54: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = t1274;
    *(uint8_t*)0x7fff001fedf2 = t1275;
    *(uint8_t*)0x7fff001fedf1 = t1276;
    *(uint32_t*)0x7fff001fedf0 = v13724;

    // 0x1816a5e96: mov ebx, r10d
    *(bytes<0>*)<sym> = t1277;

    // 0x1816a5e99: and ebx, r13d
    *(bytes<0>*)<sym> = t1278;

    // 0x1816a5e9c: add ebx, ebx
    *(bytes<0>*)<sym> = t1279;

    // 0x1816a5e9e: add r13d, r10d
    *(bytes<0>*)<sym> = t1280;

    // 0x1816a5ea1: neg ebx
    *(bytes<0>*)<sym> = t1281;

    // 0x1816a5ea3: add ebx, r10d
    *(bytes<0>*)<sym> = t1282;

    // 0x1816a5ea6: add ebx, 0x30460cb9
    *(bytes<0>*)<sym> = t1283;

    // 0x1816a5eac: mov r12d, r10d
    *(bytes<0>*)<sym> = t1277;

    // 0x1816a5eaf: and r12d, eax
    *(bytes<0>*)<sym> = t1284;

    // 0x1816a5eb2: and r13d, eax
    *(bytes<0>*)<sym> = t1285;

    // 0x1816a5eb8: and r10d, eax
    *(bytes<0>*)<sym> = t1286;

    // 0x1816a5ebb: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t1287;
    *(uint8_t*)0x7fff001fedde = t1288;
    *(uint8_t*)0x7fff001feddd = t1289;
    *(uint8_t*)0x7fff001feddc = t1290;
    *(uint8_t*)0x7fff001feddb = t1291;
    *(uint8_t*)0x7fff001fedda = t1292;
    *(uint8_t*)0x7fff001fedd9 = t1293;
    *(uint64_t*)0x7fff001fedd8 = v13881;

    // 0x1816a5ec1: cmp r10d, r13d
    *(bytes<0>*)<sym> = t1294;

    // 0x1816a5ec7: imul edx, edx, 0x7ea090
    *(bytes<0>*)<sym> = t1295;

    // 0x1816a5ecd: imul esi, esi, 0x42dab0
    *(bytes<0>*)<sym> = t1296;

    // 0x1816a5ed3: add esi, edx
    *(bytes<0>*)<sym> = t1297;

    // 0x1816a5ed9: add ecx, esi
    *(bytes<0>*)<sym> = t1298;

    // 0x1816a5ee6: cmp r11, rdi
    *(bytes<0>*)<sym> = t1299;

    // 0x1816a5ee9: adc r14d, ecx
    *(bytes<0>*)<sym> = t1300;

    // 0x1816a5ef1: shr ecx, 0xf
    *(bytes<0>*)<sym> = t1301;

    // 0x1816a5eff: shr r9d, 2
    *(bytes<0>*)<sym> = t1302;

    // 0x1816a5f0c: cmp eax, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t1303;

    // 0x1816a5f12: cmp eax, edi
    *(bytes<0>*)<sym> = t1304;

    // 0x1816a5f17: movzx edx, r9b
    *(bytes<0>*)<sym> = t1305;
    *(bytes<0>*)<sym> = t1306;

    // 0x1816a5f1b: shl edx, 0x10
    *(bytes<0>*)<sym> = t1307;

    // 0x1816a5f1e: or edx, ecx
    *(bytes<0>*)<sym> = t1308;

    // 0x1816a5f20: and edx, 0x3ffff
    *(bytes<0>*)<sym> = t1309;

    // 0x1816a5f26: imul edx, edx, 0x18e353
    *(bytes<0>*)<sym> = t1310;

    // 0x1816a5f2c: cmp r8, r11
    *(bytes<0>*)<sym> = t1311;

    // 0x1816a5f2f: adc edx, r14d
    *(bytes<0>*)<sym> = t1312;

    // 0x1816a5f34: shl ecx, 0xf
    *(bytes<0>*)<sym> = t1313;

    // 0x1816a5f37: or esi, ecx
    *(bytes<0>*)<sym> = t1314;

    // 0x1816a5f3f: shl ecx, 0x10
    *(bytes<0>*)<sym> = t1315;

    // 0x1816a5f42: or r8d, ecx
    *(bytes<0>*)<sym> = t1316;

    // 0x1816a5f4c: and ecx, eax
    *(bytes<0>*)<sym> = t1317;

    // 0x1816a5f4e: and r8d, 0x69d27138
    *(bytes<0>*)<sym> = t1318;

    // 0x1816a5f55: cmp r13d, r12d
    *(bytes<0>*)<sym> = t1319;

    // 0x1816a5f58: adc esi, 0x34e9389c
    *(bytes<0>*)<sym> = t1320;

    // 0x1816a5f60: sub edi, ebx
    *(bytes<0>*)<sym> = t1321;

    // 0x1816a5f62: sub edi, r8d
    *(bytes<0>*)<sym> = t1322;

    // 0x1816a5f73: and r9d, eax
    *(bytes<0>*)<sym> = t1323;

    // 0x1816a5f76: and esi, eax
    *(bytes<0>*)<sym> = t1324;

    // 0x1816a5f78: shr edx, 0x10
    *(bytes<0>*)<sym> = t1325;

    // 0x1816a5f7b: cmp esi, ecx
    *(bytes<0>*)<sym> = t1326;

    // 0x1816a5f80: cmp r9d, esi
    *(bytes<0>*)<sym> = t1327;

    // 0x1816a5f91: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t1328;
    *(uint8_t*)0x7fff001fee46 = t1329;
    *(uint8_t*)0x7fff001fee45 = t1330;
    *(uint8_t*)0x7fff001fee44 = t1331;
    *(uint8_t*)0x7fff001fee43 = t1332;
    *(uint8_t*)0x7fff001fee42 = t1333;
    *(uint8_t*)0x7fff001fee41 = t1334;
    *(uint64_t*)0x7fff001fee40 = v14274;

    // 0x1816a5f99: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t1335;
    *(uint8_t*)0x7fff001fee4e = t1336;
    *(uint8_t*)0x7fff001fee4d = t1337;
    *(uint8_t*)0x7fff001fee4c = t1338;
    *(uint8_t*)0x7fff001fee4b = t1339;
    *(uint8_t*)0x7fff001fee4a = t1340;
    *(uint8_t*)0x7fff001fee49 = t1341;
    *(uint64_t*)0x7fff001fee48 = v14287;

    // 0x1816a5fa2: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t939;
    *(uint8_t*)0x7fff001fee7e = t940;
    *(uint8_t*)0x7fff001fee7d = t941;
    *(uint8_t*)0x7fff001fee7c = t942;
    *(uint8_t*)0x7fff001fee7b = t943;
    *(uint8_t*)0x7fff001fee7a = t944;
    *(uint8_t*)0x7fff001fee79 = t945;
    *(uint64_t*)0x7fff001fee78 = v14300;

    // 0x1816a5fab: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t1342;
    *(uint8_t*)0x7fff001feebe = t1343;
    *(uint8_t*)0x7fff001feebd = t1344;
    *(uint8_t*)0x7fff001feebc = t1345;
    *(uint8_t*)0x7fff001feebb = t1346;
    *(uint8_t*)0x7fff001feeba = t1347;
    *(uint8_t*)0x7fff001feeb9 = t1348;
    *(uint64_t*)0x7fff001feeb8 = v14313;

    // 0x1816a5fb7: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t939;
    *(uint8_t*)0x7fff001feec6 = t940;
    *(uint8_t*)0x7fff001feec5 = t941;
    *(uint8_t*)0x7fff001feec4 = t942;
    *(uint8_t*)0x7fff001feec3 = t943;
    *(uint8_t*)0x7fff001feec2 = t944;
    *(uint8_t*)0x7fff001feec1 = t945;
    *(uint64_t*)0x7fff001feec0 = v14326;

    // 0x1816a5fc6: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t1349;
    *(uint8_t*)0x7fff001feee6 = t1350;
    *(uint8_t*)0x7fff001feee5 = t1351;
    *(uint8_t*)0x7fff001feee4 = t1352;
    *(uint8_t*)0x7fff001feee3 = t1353;
    *(uint8_t*)0x7fff001feee2 = t1354;
    *(uint8_t*)0x7fff001feee1 = t1355;
    *(uint64_t*)0x7fff001feee0 = v14339;

    // 0x1816a5fd5: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t1356;
    *(uint8_t*)0x7fff001feefe = t1357;
    *(uint8_t*)0x7fff001feefd = t1358;
    *(uint8_t*)0x7fff001feefc = t1359;
    *(uint8_t*)0x7fff001feefb = t1360;
    *(uint8_t*)0x7fff001feefa = t1361;
    *(uint8_t*)0x7fff001feef9 = t1362;
    *(uint64_t*)0x7fff001feef8 = v14352;

    // 0x1816a5fdd: mov qword ptr [r12 + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = t919;
    *(uint8_t*)0x7fff001fef0e = t920;
    *(uint8_t*)0x7fff001fef0d = t921;
    *(uint8_t*)0x7fff001fef0c = t922;
    *(uint8_t*)0x7fff001fef0b = t923;
    *(uint8_t*)0x7fff001fef0a = t924;
    *(uint8_t*)0x7fff001fef09 = t925;
    *(uint64_t*)0x7fff001fef08 = v13356;

    // 0x1816a5fe9: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t1363;
    *(uint8_t*)0x7fff001fef36 = t1364;
    *(uint8_t*)0x7fff001fef35 = t1365;
    *(uint8_t*)0x7fff001fef34 = t1366;
    *(uint8_t*)0x7fff001fef33 = t1367;
    *(uint8_t*)0x7fff001fef32 = t1368;
    *(uint8_t*)0x7fff001fef31 = t1369;
    *(uint64_t*)0x7fff001fef30 = v14376;

    // 0x1816a5ff8: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t1370;
    *(uint8_t*)0x7fff001fef3e = t1371;
    *(uint8_t*)0x7fff001fef3d = t1372;
    *(uint8_t*)0x7fff001fef3c = t1373;
    *(uint8_t*)0x7fff001fef3b = t1374;
    *(uint8_t*)0x7fff001fef3a = t1375;
    *(uint8_t*)0x7fff001fef39 = t1376;
    *(uint64_t*)0x7fff001fef38 = v14389;

    // 0x1816a6004: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t1377;
    *(uint8_t*)0x7fff001fef66 = t1378;
    *(uint8_t*)0x7fff001fef65 = t1379;
    *(uint8_t*)0x7fff001fef64 = t1380;
    *(uint8_t*)0x7fff001fef63 = t1381;
    *(uint8_t*)0x7fff001fef62 = t1382;
    *(uint8_t*)0x7fff001fef61 = t1383;
    *(uint64_t*)0x7fff001fef60 = v14402;

    // 0x1816a600f: or r8d, ebx
    *(bytes<0>*)<sym> = t1384;

    // 0x1816a6012: neg r8d
    *(bytes<0>*)<sym> = t1385;

    // 0x1816a6015: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t1386;

    // 0x1816a6032: movzx ecx, dl
    *(bytes<0>*)<sym> = t1387;
    *(bytes<0>*)<sym> = t1388;

    // 0x1816a607a: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t1389;
    *(uint8_t*)0x7fff001fefb6 = t1390;
    *(uint8_t*)0x7fff001fefb5 = t1391;
    *(uint8_t*)0x7fff001fefb4 = t1392;
    *(uint8_t*)0x7fff001fefb3 = t1393;
    *(uint8_t*)0x7fff001fefb2 = t1394;
    *(uint8_t*)0x7fff001fefb1 = t1395;
    *(uint64_t*)0x7fff001fefb0 = v14568;

    // 0x1816a609a: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1396;
    *(uint8_t*)0x7fff001fefde = t1397;
    *(uint8_t*)0x7fff001fefdd = t1398;
    *(uint8_t*)0x7fff001fefdc = t1399;
    *(uint8_t*)0x7fff001fefdb = t1400;
    *(uint8_t*)0x7fff001fefda = t1401;
    *(uint8_t*)0x7fff001fefd9 = t1402;
    *(uint64_t*)0x7fff001fefd8 = v14597;

    // 0x1803a4bad: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x4b;
    *(uint64_t*)0x7fff001fee38 = 0x1803a4bb2;

    // 0x1803a4bba: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x4b;
    *(uint64_t*)0x7fff001feff8 = 0x1803a4bbc;

    // 0x1a749c4e30460cb9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1403;
    *(uint8_t*)0x1a749c4e30460cb9 = t1403;

    // 0x1a749c4e30460cbb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1404;
    *(uint8_t*)0x1a749c4e30460cb9 = t1404;

    // 0x1a749c4e30460cbd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1405;
    *(uint8_t*)0x1a749c4e30460cb9 = t1405;

    // 0x1a749c4e30460cbf: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1406;
    *(uint8_t*)0x1a749c4e30460cb9 = t1406;

    // 0x1a749c4e30460cc1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1407;
    *(uint8_t*)0x1a749c4e30460cb9 = t1407;

    // 0x1a749c4e30460cc3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1408;
    *(uint8_t*)0x1a749c4e30460cb9 = t1408;

    // 0x1a749c4e30460cc5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1409;
    *(uint8_t*)0x1a749c4e30460cb9 = t1409;

    // 0x1a749c4e30460cc7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1410;
    *(uint8_t*)0x1a749c4e30460cb9 = t1410;

    // 0x1a749c4e30460cc9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1411;
    *(uint8_t*)0x1a749c4e30460cb9 = t1411;

    // 0x1a749c4e30460ccb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1412;
    *(uint8_t*)0x1a749c4e30460cb9 = t1412;

    // 0x1a749c4e30460ccd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1413;
    *(uint8_t*)0x1a749c4e30460cb9 = t1413;

    // 0x1a749c4e30460ccf: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1414;
    *(uint8_t*)0x1a749c4e30460cb9 = t1414;

    // 0x1a749c4e30460cd1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1415;
    *(uint8_t*)0x1a749c4e30460cb9 = t1415;

    // 0x1a749c4e30460cd3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1416;
    *(uint8_t*)0x1a749c4e30460cb9 = t1416;

    // 0x1a749c4e30460cd5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1417;
    *(uint8_t*)0x1a749c4e30460cb9 = t1417;

    // 0x1a749c4e30460cd7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1418;
    *(uint8_t*)0x1a749c4e30460cb9 = t1418;

    // 0x1a749c4e30460cd9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1419;
    *(uint8_t*)0x1a749c4e30460cb9 = t1419;

    // 0x1a749c4e30460cdb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1420;
    *(uint8_t*)0x1a749c4e30460cb9 = t1420;

    // 0x1a749c4e30460cdd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1421;
    *(uint8_t*)0x1a749c4e30460cb9 = t1421;

    // 0x1a749c4e30460cdf: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1422;
    *(uint8_t*)0x1a749c4e30460cb9 = t1422;

    // 0x1a749c4e30460ce1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1423;
    *(uint8_t*)0x1a749c4e30460cb9 = t1423;

    // 0x1a749c4e30460ce3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1424;
    *(uint8_t*)0x1a749c4e30460cb9 = t1424;

    // 0x1a749c4e30460ce5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1425;
    *(uint8_t*)0x1a749c4e30460cb9 = t1425;

    // 0x1a749c4e30460ce7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1426;
    *(uint8_t*)0x1a749c4e30460cb9 = t1426;

    // 0x1a749c4e30460ce9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1427;
    *(uint8_t*)0x1a749c4e30460cb9 = t1427;

    // 0x1a749c4e30460ceb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1428;
    *(uint8_t*)0x1a749c4e30460cb9 = t1428;

    // 0x1a749c4e30460ced: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1429;
    *(uint8_t*)0x1a749c4e30460cb9 = t1429;

    // 0x1a749c4e30460cef: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1430;
    *(uint8_t*)0x1a749c4e30460cb9 = t1430;

    // 0x1a749c4e30460cf1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1431;
    *(uint8_t*)0x1a749c4e30460cb9 = t1431;

    // 0x1a749c4e30460cf3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1432;
    *(uint8_t*)0x1a749c4e30460cb9 = t1432;

    // 0x1a749c4e30460cf5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1433;
    *(uint8_t*)0x1a749c4e30460cb9 = t1433;

    // 0x1a749c4e30460cf7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1434;
    *(uint8_t*)0x1a749c4e30460cb9 = t1434;

    // 0x1a749c4e30460cf9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1435;
    *(uint8_t*)0x1a749c4e30460cb9 = t1435;

    // 0x1a749c4e30460cfb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1436;
    *(uint8_t*)0x1a749c4e30460cb9 = t1436;

    // 0x1a749c4e30460cfd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1437;
    *(uint8_t*)0x1a749c4e30460cb9 = t1437;

    // 0x1a749c4e30460cff: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1438;
    *(uint8_t*)0x1a749c4e30460cb9 = t1438;

    // 0x1a749c4e30460d01: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1439;
    *(uint8_t*)0x1a749c4e30460cb9 = t1439;

    // 0x1a749c4e30460d03: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1440;
    *(uint8_t*)0x1a749c4e30460cb9 = t1440;

    // 0x1a749c4e30460d05: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1441;
    *(uint8_t*)0x1a749c4e30460cb9 = t1441;

    // 0x1a749c4e30460d07: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1442;
    *(uint8_t*)0x1a749c4e30460cb9 = t1442;

    // 0x1a749c4e30460d09: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1443;
    *(uint8_t*)0x1a749c4e30460cb9 = t1443;
```
