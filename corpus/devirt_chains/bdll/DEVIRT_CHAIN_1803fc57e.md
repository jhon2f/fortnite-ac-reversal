# Devirtualized pseudocode — chain bdll_1803fc57e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fc57e` |
| seed | `0xee1dad2b9f385e54` |
| insns_emulated | `4000` |
| expected_insns | `1797` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa7a9e26ed3948556` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1709 |
| raw mem_writes | 6078 |
| stmts after lifting | 3715 |
| constant-only writes before fold | 1916 |
| constant-only writes after fold  | 1916 |
| byte-stores coalesced | 190 |
| stmts killed by DCE | 1156 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.83 |

## Final register state (meta.final_regs)

```
   rax = 0xa7a9e26ed394751e
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef68
   rip = 0xa7a9e26ed3948558
```

## CSE common sub-expressions

```
    t1 = (v2807 - v2792)
    t2 = (v2819 - v2798)
    t3 = (v2829 + v2821)
    t4 = (v2798 + v2792)
    t5 = (v2811 - v2980)
    t6 = (v2995 + v2987)
    t7 = (v2980 + v2792)
    t8 = zext<?>(v3029)
    t9 = zext<?>(v3032)
   t10 = zext<?>(v3040)
   t11 = zext<?>(v3043)
   t12 = (v3051 >> 0x1d)
   t13 = zext<?>(v3060)
   t14 = zext<?>(v3063)
   t15 = zext<?>(v3086)
   t16 = zext<?>(v3089)
   t17 = (v3090 << 0x1d)
   t18 = (v3044 | v3100)
   t19 = zext<?>(v3114)
   t20 = (v3122 >> 0x3a)
   t21 = zext<?>(v3139)
   t22 = concat(extract<63:8>(v3140), (extract<7:0>(v3124) + zext<?>(v3133)))
   t23 = zext<?>(v3556)
   t24 = (v3557 << 0x3a)
   t25 = (v3107 & v3566)
   t26 = (v3568 | v3559)
   t27 = (v3607 - v3575)
   t28 = (v3625 + v3027)
   t29 = (v3632 - v3575)
   t30 = (v3640 - v3619)
   t31 = (v3656 + v3648)
   t32 = (v3575 + v3619)
   t33 = (v3609 - v3619)
   t34 = (v3666 + v3684)
   t35 = (v3674 - v3684)
   t36 = zext<?>(v3783)
   t37 = zext<?>(v3788)
   t38 = concat(0x0, ((v3805 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3813)
   t40 = (v3816 << 0x1d)
   t41 = (v3789 | v3818)
   t42 = concat(extract<63:8>(v3814), ((v3837 == 1) ? 0x1 : 0x0))
   t43 = concat(0x0, (((v3805 == 1) ? 0x1 : 0x0) & ((v3837 == 1) ? 0x1 : 0x0)))
   t44 = concat(0x0, ((((v3805 == 1) ? 0x1 : 0x0) & ((v3837 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3124)))
   t45 = zext<?>(v3857)
   t46 = (v3858 << 0x3a)
   t47 = (v3825 & v3867)
   t48 = (v3869 | v3860)
   t49 = (v3883 - v3876)
   t50 = (v3901 + v2792)
   t51 = (v3908 - v3876)
   t52 = (v3916 - v3895)
   t53 = (v3932 + v3924)
   t54 = (v3876 + v3895)
   t55 = (v3885 - v3895)
   t56 = (v3942 + v3958)
   t57 = (v3950 - v3958)
   t58 = zext<?>(v3997)
   t59 = zext<?>(v4002)
   t60 = concat(0x0, ((v4019 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v4027)
   t62 = (v4030 << 0x1d)
   t63 = (v4003 | v4032)
   t64 = concat(extract<63:8>(v4028), ((v4051 == 1) ? 0x1 : 0x0))
   t65 = concat(0x0, (((v4019 == 1) ? 0x1 : 0x0) & ((v4051 == 1) ? 0x1 : 0x0)))
   t66 = concat(0x0, ((((v4019 == 1) ? 0x1 : 0x0) & ((v4051 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3124)))
   t67 = zext<?>(v4071)
   t68 = (v4072 << 0x3a)
   t69 = (v4039 & v4081)
   t70 = (v4083 | v4074)
   t71 = (v4099 - v4090)
   t72 = zext<?>(v4117)
   t73 = zext<?>(v4122)
   t74 = zext<?>(v4138)
   t75 = zext<?>(v4141)
   t76 = (v4142 << 0x1d)
   t77 = (v4123 | v4152)
   t78 = zext<?>(v4166)
   t79 = zext<?>(v4184)
   t80 = concat(extract<63:8>(v4185), (extract<7:0>(v3124) + zext<?>(v4178)))
   t81 = zext<?>(v4196)
   t82 = (v4197 << 0x3a)
   t83 = (v4159 & v4081)
   t84 = (v4206 | v4199)
   t85 = (v4220 - v4213)
   t86 = zext<?>(v4238)
   t87 = zext<?>(v4243)
   t88 = concat(0x0, ((v4260 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v4268)
   t90 = (v4271 << 0x1d)
   t91 = (v4244 | v4273)
   t92 = concat(extract<63:8>(v4185), ((v4292 == 1) ? 0x1 : 0x0))
   t93 = concat(0x0, (((v4260 == 1) ? 0x1 : 0x0) & ((v4292 == 1) ? 0x1 : 0x0)))
   t94 = concat(0x0, ((((v4260 == 1) ? 0x1 : 0x0) & ((v4292 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3124)))
   t95 = zext<?>(v4312)
   t96 = (v4313 << 0x3a)
   t97 = (v4280 & v4081)
   t98 = (v4322 | v4315)
   t99 = (v4336 - v4329)
  t100 = zext<?>(v4354)
  t101 = zext<?>(v4357)
  t102 = concat(0x0, ((v4374 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v4382)
  t104 = (v4385 << 0x1d)
  t105 = (v4358 | v4387)
  t106 = concat(extract<63:8>(v4185), ((v4406 == 1) ? 0x1 : 0x0))
  t107 = concat(0x0, (((v4374 == 1) ? 0x1 : 0x0) & ((v4406 == 1) ? 0x1 : 0x0)))
  t108 = concat(0x0, ((((v4374 == 1) ? 0x1 : 0x0) & ((v4406 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3124)))
  t109 = zext<?>(v4426)
  t110 = (v4427 << 0x3a)
  t111 = (v4394 & v4081)
  t112 = (v4436 | v4429)
  t113 = (v4450 - v4443)
  t114 = zext<?>(v4468)
  t115 = zext<?>(v4477)
  t116 = concat(0x0, ((v4494 == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v4502)
  t118 = (v4505 << 0x1d)
  t119 = (v4478 | v4507)
  t120 = concat(extract<63:8>(v4185), ((v4526 == 1) ? 0x1 : 0x0))
  t121 = concat(0x0, (((v4494 == 1) ? 0x1 : 0x0) & ((v4526 == 1) ? 0x1 : 0x0)))
  t122 = concat(0x0, ((((v4494 == 1) ? 0x1 : 0x0) & ((v4526 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3124)))
  t123 = zext<?>(v4546)
  t124 = (v4547 << 0x3a)
  t125 = (v4514 & v4081)
  t126 = (v4556 | v4549)
  t127 = (v4581 - v4563)
  t128 = zext<?>(v4608)
  t129 = zext<?>(v4611)
  t130 = concat(0x0, ((v4628 == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v4636)
  t132 = (v4639 << 0x1d)
  t133 = (v4612 | v4641)
  t134 = concat(extract<63:8>(v4185), ((v4660 == 1) ? 0x1 : 0x0))
  t135 = concat(0x0, (((v4628 == 1) ? 0x1 : 0x0) & ((v4660 == 1) ? 0x1 : 0x0)))
  t136 = concat(0x0, ((((v4628 == 1) ? 0x1 : 0x0) & ((v4660 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3124)))
  t137 = zext<?>(v4680)
  t138 = (v4681 << 0x3a)
  t139 = (v4648 & v4081)
  t140 = (v4690 | v4683)
  t141 = zext<?>(v4717)
  t142 = zext<?>(v4720)
  t143 = (v4097 - v4697)
  t144 = concat(0x0, ((v4762 == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v4770)
  t146 = (v4779 << 0x1d)
  t147 = (v4721 | v4781)
  t148 = concat(extract<63:8>(v4738), ((v4800 == 1) ? 0x1 : 0x0))
  t149 = concat(0x0, (((v4762 == 1) ? 0x1 : 0x0) & ((v4800 == 1) ? 0x1 : 0x0)))
  t150 = concat(0x0, ((((v4762 == 1) ? 0x1 : 0x0) & ((v4800 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3124)))
  t151 = (v4788 & v4081)
  t152 = zext<?>(v4827)
  t153 = (v4828 << 0x3a)
  t154 = (v4819 | v4830)
  t155 = (v4728 - v4844)
  t156 = (v5251 >> 0x2a)
  t157 = (v4241 + v5271)
  t158 = (v5273 & v5281)
  t159 = zext<?>(v5309)
  t160 = zext<?>(v5312)
  t161 = (v5325 ^ v5321)
  t162 = (v5327 * v5321)
  t163 = (v5338 >> 0x3c)
  t164 = (v5364 >> 0x32)
  t165 = zext<?>(v5375)
  t166 = (v5368 >> (zext<64>(extract<7:0>(v5340)) & 0x3f))
  t167 = (v5313 << 0x2a)
  t168 = (v5385 | v5283)
  t169 = (v5378 ^ v5334)
  t170 = (v5399 * v5321)
  t171 = (v5412 ^ v5410)
  t172 = (v5416 * v5410)
  t173 = (v5427 >> 0x3c)
  t174 = (v5436 >> 0x32)
  t175 = zext<?>(v5447)
  t176 = (v5440 >> (zext<64>(extract<7:0>(v5429)) & 0x3f))
  t177 = (v5450 ^ v5423)
  t178 = (v5457 * v5410)
  t179 = (v5468 - v5392)
  t180 = (v5464 ^ v5406)
  t181 = concat(0x0, ((v5500 == 1) ? 0x1 : 0x0))
  t182 = (v5513 ^ v5511)
  t183 = (v5515 * v5511)
  t184 = (v5526 >> 0x3c)
  t185 = (v5535 >> 0x32)
  t186 = zext<?>(v5550)
  t187 = (v5543 >> (zext<64>(extract<7:0>(v5528)) & 0x3f))
  t188 = (v5553 ^ v5522)
  t189 = (v5572 * v5511)
  t190 = (v5579 ^ v5406)
  t191 = concat(0x0, ((v5605 == 1) ? 0x1 : 0x0))
  t192 = (v5414 ^ v5616)
  t193 = (v5618 * v5616)
  t194 = (v5629 >> 0x3c)
  t195 = (v5638 >> 0x32)
  t196 = zext<?>(v5649)
  t197 = (v5642 >> (zext<64>(extract<7:0>(v5631)) & 0x3f))
  t198 = (v5652 ^ v5625)
  t199 = (v5665 * v5616)
  t200 = (v5672 ^ v5406)
  t201 = zext<?>(v5683)
  t202 = concat(extract<63:8>(v5684), (((v5605 == 1) ? 0x1 : 0x0) & v5508))
  t203 = concat(0x0, ((v5701 == 1) ? 0x1 : 0x0))
  t204 = (v5801 + v5392)
  t205 = zext<?>(v5818)
  t206 = zext<?>(v5821)
  t207 = (v5470 * v5822)
  t208 = (v5809 - v5236)
  t209 = (v5844 + v5840)
  t210 = (v5898 + v5905)
  t211 = (v5915 - v5907)
  t212 = (v5925 + v5917)
  t213 = (v6000 - v5992)
  t214 = (v6002 + v5985)
  t215 = (v6010 - v6032)
  t216 = (v6044 + v6036)
  t217 = (v5905 + v6069)
  t218 = (v6071 & v6073)
  t219 = zext<?>(v6092)
  t220 = (v6093 << 0x2a)
  t221 = (v6101 | v6075)
  t222 = (v6327 - v6154)
  t223 = (v6467 + v6154)
  t224 = (v6329 * v6452)
  t225 = (v6475 - v6498)
  t226 = (v6500 + v6483)
  t227 = (v6516 + v6498)
  t228 = (v6611 * v6452)
  t229 = (v6633 + v6621)
  t230 = (v7081 ^ v7077)
  t231 = (v7083 * v7077)
  t232 = (v7094 >> 0x3c)
  t233 = (v7120 >> 0x6)
  t234 = zext<?>(v7131)
  t235 = (v7124 >> (zext<64>(extract<7:0>(v7096)) & 0x3f))
  t236 = (v7143 ^ v7141)
  t237 = (v7145 * v7141)
  t238 = (v7156 >> 0x3c)
  t239 = (v7165 >> 0x6)
  t240 = zext<?>(v7176)
  t241 = (v7169 >> (zext<64>(extract<7:0>(v7158)) & 0x3f))
  t242 = (v7134 ^ v7090)
  t243 = (v7186 * v7077)
  t244 = (v7179 ^ v7152)
  t245 = (v7197 * v7141)
  t246 = (v7193 ^ v7204)
  t247 = (v7217 ^ v7215)
  t248 = (v7219 * v7215)
  t249 = (v7230 >> 0x3c)
  t250 = (v7239 >> 0x6)
  t251 = zext<?>(v7250)
  t252 = (v7243 >> (zext<64>(extract<7:0>(v7232)) & 0x3f))
  t253 = (v7260 ^ v7208)
  t254 = (v7253 ^ v7226)
  t255 = (v7269 * v7215)
  t256 = (v7276 ^ v7204)
  t257 = (v7287 ^ v7280)
  t258 = (v7289 | v7262)
  t259 = concat(0x0, ((v7397 == 1) ? 0x1 : 0x0))
  t260 = (v7403 ^ v7401)
  t261 = (v7405 * v7401)
  t262 = (v7416 >> 0x3c)
  t263 = (v7425 >> 0x6)
  t264 = zext<?>(v7436)
  t265 = (v7429 >> (zext<64>(extract<7:0>(v7418)) & 0x3f))
  t266 = (v7439 ^ v7412)
  t267 = (v7446 * v7401)
  t268 = concat(0x0, (((v7397 == 1) ? 0x1 : 0x0) & 0x1))
  t269 = (v7453 ^ v7204)
  t270 = concat(0x0, ((v7486 == 1) ? 0x1 : 0x0))
  t271 = (v7492 ^ v7490)
  t272 = (v7494 * v7490)
  t273 = (v7505 >> 0x3c)
  t274 = (v7514 >> 0x6)
  t275 = zext<?>(v7527)
  t276 = (v7520 >> (zext<64>(extract<7:0>(v7507)) & 0x3f))
  t277 = (v7530 ^ v7516)
  t278 = (v7537 * v7490)
  t279 = (v7544 ^ v7204)
  t280 = zext<?>(v7567)
  t281 = zext<?>(v7570)
  t282 = (v7597 + v7548)
  t283 = (v7599 + v7589)
  t284 = (v7607 * v7571)
  t285 = (v7388 + v7615)
  t286 = (v7589 - v7615)
  t287 = (v7790 + v7700)
  t288 = (v7821 + v7619)
  t289 = (v7840 + v7813)
  t290 = concat(extract<63:8>(v7700), 0x0)
  t291 = zext<?>(v8035)
  t292 = concat(extract<63:8>(v8036), 0x0)
  t293 = (v8172 - v7619)
  t294 = (v8174 - v7813)
  t295 = (v8190 + v8182)
  t296 = (v8200 - v7813)
  t297 = (v8375 + v8292)
  t298 = concat(extract<63:8>(v7813), 0x0)
  t299 = concat(extract<63:8>(v7619), 0x0)
  t300 = (v8969 + v8961)
  t301 = (v9045 | v9038)
  t302 = (v9019 * v9079)
  t303 = zext<?>(v9331)
  t304 = zext<?>(v9334)
  t305 = zext<?>(v9342)
  t306 = zext<?>(v9345)
  t307 = concat(extract<63:8>(v9353), 0x0)
  t308 = zext<?>(v9414)
  t309 = (v9678 * v9680)
  t310 = (v9410 | v7375)
  t311 = (v9693 * v9680)
  t312 = (v9710 * v9706)
  t313 = (v9712 + v9682)
  t314 = (v9724 * v9706)
  t315 = (v9732 * v9730)
  t316 = (v9738 * v9680)
  t317 = (v9734 + v2792)
  t318 = (v9749 + v9726)
  t319 = (v9745 + v9726)
  t320 = (v9716 + v9797)
  t321 = (v9765 - v9797)
  t322 = (v9864 * v9866)
  t323 = (v9872 * v9866)
  t324 = (v9878 * v9874)
  t325 = (v9880 + v9868)
  t326 = (v9892 * v9874)
  t327 = (v9900 * v9898)
  t328 = (v9906 * v9866)
  t329 = (v9917 * v9866)
  t330 = (v9923 * v9866)
  t331 = (v9902 + v9894)
  t332 = (v9894 - v9947)
  t333 = (v9913 + v9951)
  t334 = (v9919 + v9951)
  t335 = (v9925 + v9951)
  t336 = (v9947 + v9884)
  t337 = (v10216 * v10224)
  t338 = (v9038 | v7375)
  t339 = (v10249 * v10260)
  t340 = -(v10268)
  t341 = (v10260 - v10268)
  t342 = (v10282 + v10308)
  t343 = (v10298 - v10308)
  t344 = (v10421 * v10423)
  t345 = (v10431 * v9052)
  t346 = (v10405 * v10443)
  t347 = (v10449 - v10439)
  t348 = (v10413 - v10445)
  t349 = (v10445 + v10371)
  t350 = (v10488 + v10379)
  t351 = (v10496 + v10484)
  t352 = (v10572 * v10224)
  t353 = (v10607 * v10224)
  t354 = (v10754 * v10224)
  t355 = (v11370 * v10443)
  t356 = (v11382 - v11378)
  t357 = (v11392 + v11384)
  t358 = -(v11378)
  t359 = (v11426 + v11418)
  t360 = (v11450 + v11448)
  t361 = (v11378 + v7821)
  t362 = (v11484 + v11476)
  t363 = (v11547 + v7548)
  t364 = (v11549 * v7571)
  t365 = (v11575 + v11557)
  t366 = (v11602 * v10443)
  t367 = (v11610 * v10443)
  t368 = (v11622 + v11618)
  t369 = (v11618 - v11632)
  t370 = (v11644 + v11636)
  t371 = (v11666 + v11658)
  t372 = (v11690 + v11688)
  t373 = (v11604 + v11561)
  t374 = (v11704 + v11632)
  t375 = (v11736 + v8994)
  t376 = (v11573 + v11744)
  t377 = (v11752 + 0x64c74)
  t378 = (v11994 * v11992)
  t379 = (v12000 >> 0x20)
  t380 = (v12009 >> 0x3c)
  t381 = (v12002 >> (zext<64>(extract<7:0>(v12011)) & 0x3f))
  t382 = (v12018 ^ v11996)
  t383 = (v12029 * v11992)
  t384 = (v12038 ^ v11976)
  t385 = (v12036 * v12042)
  t386 = (v12027 ^ v11976)
  t387 = (v12072 ^ v12068)
  t388 = (v12025 * v12042)
  t389 = (v11984 ^ v11976)
  t390 = (v12090 ^ v12086)
  t391 = (v11982 * v12042)
  t392 = (v12104 ^ v11980)
  t393 = (v11990 * v12042)
  t394 = -(v12115)
  t395 = (v12131 * v12042)
  t396 = -(v12133)
  t397 = (v12149 * v12042)
  t398 = -(v12151)
  t399 = (v11988 * v12042)
  t400 = -(v12167)
  t401 = (v11986 * v12042)
  t402 = (v12187 - v12183)
  t403 = extract<63:56>(v2059)
  t404 = extract<55:48>(v2059)
  t405 = extract<47:40>(v2059)
  t406 = extract<39:32>(v2059)
  t407 = extract<31:24>(v2059)
  t408 = extract<23:16>(v2059)
  t409 = extract<15:8>(v2059)
  t410 = extract<63:56>(v2050)
  t411 = extract<55:48>(v2050)
  t412 = extract<47:40>(v2050)
  t413 = extract<39:32>(v2050)
  t414 = extract<31:24>(v2050)
  t415 = extract<23:16>(v2050)
  t416 = extract<15:8>(v2050)
  t417 = extract<63:56>(v2056)
  t418 = extract<55:48>(v2056)
  t419 = extract<47:40>(v2056)
  t420 = extract<39:32>(v2056)
  t421 = extract<31:24>(v2056)
  t422 = extract<23:16>(v2056)
  t423 = extract<15:8>(v2056)
  t424 = extract<63:56>(v2048)
  t425 = extract<55:48>(v2048)
  t426 = extract<47:40>(v2048)
  t427 = extract<39:32>(v2048)
  t428 = extract<31:24>(v2048)
  t429 = extract<23:16>(v2048)
  t430 = extract<15:8>(v2048)
  t431 = extract<63:56>(v2049)
  t432 = extract<55:48>(v2049)
  t433 = extract<47:40>(v2049)
  t434 = extract<39:32>(v2049)
  t435 = extract<31:24>(v2049)
  t436 = extract<23:16>(v2049)
  t437 = extract<15:8>(v2049)
  t438 = extract<63:56>(v2055)
  t439 = extract<55:48>(v2055)
  t440 = extract<47:40>(v2055)
  t441 = extract<39:32>(v2055)
  t442 = extract<31:24>(v2055)
  t443 = extract<23:16>(v2055)
  t444 = extract<15:8>(v2055)
  t445 = extract<63:56>(v2054)
  t446 = extract<55:48>(v2054)
  t447 = extract<47:40>(v2054)
  t448 = extract<39:32>(v2054)
  t449 = extract<31:24>(v2054)
  t450 = extract<23:16>(v2054)
  t451 = extract<15:8>(v2054)
  t452 = extract<63:56>(v2051)
  t453 = extract<55:48>(v2051)
  t454 = extract<47:40>(v2051)
  t455 = extract<39:32>(v2051)
  t456 = extract<31:24>(v2051)
  t457 = extract<23:16>(v2051)
  t458 = extract<15:8>(v2051)
  t459 = extract<63:56>(v2247)
  t460 = extract<55:48>(v2247)
  t461 = extract<47:40>(v2247)
  t462 = extract<39:32>(v2247)
  t463 = extract<31:24>(v2247)
  t464 = extract<23:16>(v2247)
  t465 = extract<15:8>(v2247)
  t466 = extract<63:56>(v2058)
  t467 = extract<55:48>(v2058)
  t468 = extract<47:40>(v2058)
  t469 = extract<39:32>(v2058)
  t470 = extract<31:24>(v2058)
  t471 = extract<23:16>(v2058)
  t472 = extract<15:8>(v2058)
  t473 = extract<63:56>(v2053)
  t474 = extract<55:48>(v2053)
  t475 = extract<47:40>(v2053)
  t476 = extract<39:32>(v2053)
  t477 = extract<31:24>(v2053)
  t478 = extract<23:16>(v2053)
  t479 = extract<15:8>(v2053)
  t480 = extract<63:56>(v2057)
  t481 = extract<55:48>(v2057)
  t482 = extract<47:40>(v2057)
  t483 = extract<39:32>(v2057)
  t484 = extract<31:24>(v2057)
  t485 = extract<23:16>(v2057)
  t486 = extract<15:8>(v2057)
  t487 = extract<63:56>(v2792)
  t488 = extract<55:48>(v2792)
  t489 = extract<47:40>(v2792)
  t490 = extract<39:32>(v2792)
  t491 = extract<31:24>(v2792)
  t492 = extract<23:16>(v2792)
  t493 = extract<15:8>(v2792)
  t494 = extract<31:0>(v3027)
  t495 = (v3029 & 0x1fffffff)
  t496 = extract<31:0>((0xfd0 + v2913))
  t497 = (v3040 & 0x1fffffff)
  t498 = extract<31:0>(v3053)
  t499 = (v3060 & 0x1fffffff)
  t500 = extract<31:24>(v3063)
  t501 = extract<23:16>(v3063)
  t502 = extract<15:8>(v3063)
  t503 = (v3043 - v3032)
  t504 = (v3086 + zext<?>(v3080))
  t505 = (v3089 & 0x1fffffff)
  t506 = (v3114 - v3063)
  t507 = extract<31:0>(v3124)
  t508 = extract<63:56>(v3163)
  t509 = extract<55:48>(v3163)
  t510 = extract<47:40>(v3163)
  t511 = extract<39:32>(v3163)
  t512 = extract<31:24>(v3163)
  t513 = extract<23:16>(v3163)
  t514 = extract<15:8>(v3163)
  t515 = extract<63:56>(v3176)
  t516 = extract<55:48>(v3176)
  t517 = extract<47:40>(v3176)
  t518 = extract<39:32>(v3176)
  t519 = extract<31:24>(v3176)
  t520 = extract<23:16>(v3176)
  t521 = extract<15:8>(v3176)
  t522 = extract<63:56>(v3280)
  t523 = extract<55:48>(v3280)
  t524 = extract<47:40>(v3280)
  t525 = extract<39:32>(v3280)
  t526 = extract<31:24>(v3280)
  t527 = extract<23:16>(v3280)
  t528 = extract<15:8>(v3280)
  t529 = extract<63:56>(v3293)
  t530 = extract<55:48>(v3293)
  t531 = extract<47:40>(v3293)
  t532 = extract<39:32>(v3293)
  t533 = extract<31:24>(v3293)
  t534 = extract<23:16>(v3293)
  t535 = extract<15:8>(v3293)
  t536 = extract<63:56>(v3345)
  t537 = extract<55:48>(v3345)
  t538 = extract<47:40>(v3345)
  t539 = extract<39:32>(v3345)
  t540 = extract<31:24>(v3345)
  t541 = extract<23:16>(v3345)
  t542 = extract<15:8>(v3345)
  t543 = extract<63:56>(v3358)
  t544 = extract<55:48>(v3358)
  t545 = extract<47:40>(v3358)
  t546 = extract<39:32>(v3358)
  t547 = extract<31:24>(v3358)
  t548 = extract<23:16>(v3358)
  t549 = extract<15:8>(v3358)
  t550 = extract<63:56>(v3384)
  t551 = extract<55:48>(v3384)
  t552 = extract<47:40>(v3384)
  t553 = extract<39:32>(v3384)
  t554 = extract<31:24>(v3384)
  t555 = extract<23:16>(v3384)
  t556 = extract<15:8>(v3384)
  t557 = extract<63:56>(v3397)
  t558 = extract<55:48>(v3397)
  t559 = extract<47:40>(v3397)
  t560 = extract<39:32>(v3397)
  t561 = extract<31:24>(v3397)
  t562 = extract<23:16>(v3397)
  t563 = extract<15:8>(v3397)
  t564 = extract<63:56>(v3423)
  t565 = extract<55:48>(v3423)
  t566 = extract<47:40>(v3423)
  t567 = extract<39:32>(v3423)
  t568 = extract<31:24>(v3423)
  t569 = extract<23:16>(v3423)
  t570 = extract<15:8>(v3423)
  t571 = (extract<7:0>(v3124) + zext<?>(v3133))
  t572 = zext<?>(v3555)
  t573 = extract<31:0>((v3027 + v3781))
  t574 = (v3783 & 0x1fffffff)
  t575 = (v3788 - 0x11d0)
  t576 = extract<31:0>((v3811 + v3053))
  t577 = (v3813 & 0x1fffffff)
  t578 = ((((v3805 == 1) ? 0x1 : 0x0) & ((v3837 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3124))
  t579 = zext<?>(v3856)
  t580 = extract<31:0>((v3027 + v3995))
  t581 = (v3997 & 0x1fffffff)
  t582 = (v4002 - 0x1280)
  t583 = extract<31:0>((v4025 + v3053))
  t584 = (v4027 & 0x1fffffff)
  t585 = ((((v4019 == 1) ? 0x1 : 0x0) & ((v4051 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3124))
  t586 = zext<?>(v4070)
  t587 = extract<31:0>((0x1290 + v3027))
  t588 = (v4117 & 0x1fffffff)
  t589 = (v4122 - v3032)
  t590 = (v4138 + zext<?>(v4132))
  t591 = (v4141 & 0x1fffffff)
  t592 = (v4166 - v3063)
  t593 = (extract<7:0>(v3124) + zext<?>(v4178))
  t594 = zext<?>(v4195)
  t595 = extract<31:0>((v4115 + v4236))
  t596 = (v4238 & 0x1fffffff)
  t597 = (v4243 - 0x12a0)
  t598 = extract<31:0>((v4266 + v3053))
  t599 = (v4268 & 0x1fffffff)
  t600 = ((((v4260 == 1) ? 0x1 : 0x0) & ((v4292 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3124))
  t601 = zext<?>(v4311)
  t602 = extract<31:0>((v4115 + v4352))
  t603 = (v4354 & 0x1fffffff)
  t604 = (v4357 - 0x12b0)
  t605 = extract<31:0>((v4380 + v3053))
  t606 = (v4382 & 0x1fffffff)
  t607 = ((((v4374 == 1) ? 0x1 : 0x0) & ((v4406 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3124))
  t608 = zext<?>(v4425)
  t609 = (extract<31:0>(v4115) + 0x12c0)
  t610 = (v4468 & 0x1fffffff)
  t611 = (v4477 - 0x12c0)
  t612 = extract<31:0>((v4500 + v3053))
  t613 = (v4502 & 0x1fffffff)
  t614 = ((((v4494 == 1) ? 0x1 : 0x0) & ((v4526 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3124))
  t615 = zext<?>(v4545)
  t616 = extract<63:56>(v4563)
  t617 = extract<55:48>(v4563)
  t618 = extract<47:40>(v4563)
  t619 = extract<39:32>(v4563)
  t620 = extract<31:24>(v4563)
  t621 = extract<23:16>(v4563)
  t622 = extract<15:8>(v4563)
  t623 = extract<63:56>(v4591)
  t624 = extract<55:48>(v4591)
  t625 = extract<47:40>(v4591)
  t626 = extract<39:32>(v4591)
  t627 = extract<31:24>(v4591)
  t628 = extract<23:16>(v4591)
  t629 = extract<15:8>(v4591)
  t630 = extract<31:0>((v4241 + v4606))
  t631 = (v4608 & 0x1fffffff)
  t632 = (v4611 - 0x12d0)
  t633 = extract<31:0>((v4634 + v3053))
  t634 = (v4636 & 0x1fffffff)
  t635 = ((((v4628 == 1) ? 0x1 : 0x0) & ((v4660 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3124))
  t636 = zext<?>(v4679)
  t637 = extract<63:56>(v4697)
  t638 = extract<55:48>(v4697)
  t639 = extract<47:40>(v4697)
  t640 = extract<39:32>(v4697)
  t641 = extract<31:24>(v4697)
  t642 = extract<23:16>(v4697)
  t643 = extract<15:8>(v4697)
  t644 = extract<31:0>((v4241 + v4715))
  t645 = (v4717 & 0x1fffffff)
  t646 = extract<63:56>(v4738)
  t647 = extract<55:48>(v4738)
  t648 = extract<47:40>(v4738)
  t649 = extract<39:32>(v4738)
  t650 = extract<31:24>(v4738)
  t651 = extract<23:16>(v4738)
  t652 = extract<15:8>(v4738)
  t653 = (v4720 - 0x12e0)
  t654 = (extract<31:0>(v3053) + extract<31:0>(v4768))
  t655 = (v4770 & 0x1fffffff)
  t656 = ((((v4762 == 1) ? 0x1 : 0x0) & ((v4800 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3124))
  t657 = zext<?>(v4826)
  t658 = extract<63:56>(v4837)
  t659 = extract<55:48>(v4837)
  t660 = extract<47:40>(v4837)
  t661 = extract<39:32>(v4837)
  t662 = extract<31:24>(v4837)
  t663 = extract<23:16>(v4837)
  t664 = extract<15:8>(v4837)
  t665 = extract<63:56>(v5183)
  t666 = extract<55:48>(v5183)
  t667 = extract<47:40>(v5183)
  t668 = extract<39:32>(v5183)
  t669 = extract<31:24>(v5183)
  t670 = extract<23:16>(v5183)
  t671 = extract<15:8>(v5183)
  t672 = extract<63:56>(v4241)
  t673 = extract<55:48>(v4241)
  t674 = extract<47:40>(v4241)
  t675 = extract<39:32>(v4241)
  t676 = extract<31:24>(v4241)
  t677 = extract<23:16>(v4241)
  t678 = extract<15:8>(v4241)
  t679 = extract<63:56>(v5253)
  t680 = extract<55:48>(v5253)
  t681 = extract<47:40>(v5253)
  t682 = extract<39:32>(v5253)
  t683 = extract<31:24>(v5253)
  t684 = extract<23:16>(v5253)
  t685 = extract<15:8>(v5253)
  t686 = (v5283 - v5271)
  t687 = extract<31:0>(v5253)
  t688 = (v5309 + zext<?>(v5292))
  t689 = extract<31:0>(v5340)
  t690 = extract<31:0>(v5429)
  t691 = (v5478 - v5485)
  t692 = ((v5500 == 1) ? 0x1 : 0x0)
  t693 = extract<31:0>(v5502)
  t694 = extract<31:0>(v5528)
  t695 = (v5583 - v5590)
  t696 = ((v5605 == 1) ? 0x1 : 0x0)
  t697 = extract<31:0>(v5607)
  t698 = extract<31:0>(v5631)
  t699 = (v5676 - v5693)
  t700 = ((v5701 == 1) ? 0x1 : 0x0)
  t701 = extract<31:0>(v5790)
  t702 = (((v5605 == 1) ? 0x1 : 0x0) & v5508)
  t703 = zext<?>(v5817)
  t704 = (v5818 & extract<31:0>(v5790))
  t705 = extract<63:56>(v5822)
  t706 = extract<55:48>(v5822)
  t707 = extract<47:40>(v5822)
  t708 = extract<39:32>(v5822)
  t709 = extract<31:24>(v5821)
  t710 = extract<23:16>(v5821)
  t711 = extract<15:8>(v5821)
  t712 = extract<63:56>(v6054)
  t713 = extract<55:48>(v6054)
  t714 = extract<47:40>(v6054)
  t715 = extract<39:32>(v6054)
  t716 = extract<31:24>(v6054)
  t717 = extract<23:16>(v6054)
  t718 = extract<15:8>(v6054)
  t719 = (v6075 - v6069)
  t720 = (extract<31:0>(v6090) + zext<?>(v6084))
  t721 = extract<63:56>(v6452)
  t722 = extract<55:48>(v6452)
  t723 = extract<47:40>(v6452)
  t724 = extract<39:32>(v6452)
  t725 = extract<31:0>(v7096)
  t726 = extract<31:0>(v7158)
  t727 = extract<31:0>(v7232)
  t728 = extract<31:0>(v7418)
  t729 = (v7464 - v7471)
  t730 = extract<31:0>(v7507)
  t731 = extract<63:56>(v7548)
  t732 = extract<55:48>(v7548)
  t733 = extract<47:40>(v7548)
  t734 = extract<39:32>(v7548)
  t735 = extract<31:24>(v7548)
  t736 = extract<23:16>(v7548)
  t737 = extract<15:8>(v7548)
  t738 = (((v7397 == 1) ? 0x1 : 0x0) & 0x1)
  t739 = zext<?>(v7566)
  t740 = (extract<31:0>(v7488) & v7567)
  t741 = extract<63:56>(v7571)
  t742 = extract<55:48>(v7571)
  t743 = extract<47:40>(v7571)
  t744 = extract<39:32>(v7571)
  t745 = extract<31:24>(v7570)
  t746 = extract<23:16>(v7570)
  t747 = extract<15:8>(v7570)
  t748 = extract<63:56>(v7692)
  t749 = extract<55:48>(v7692)
  t750 = extract<47:40>(v7692)
  t751 = extract<39:32>(v7692)
  t752 = extract<31:24>(v7692)
  t753 = extract<23:16>(v7692)
  t754 = extract<15:8>(v7692)
  t755 = extract<63:56>(v7842)
  t756 = extract<55:48>(v7842)
  t757 = extract<47:40>(v7842)
  t758 = extract<39:32>(v7842)
  t759 = extract<31:24>(v7842)
  t760 = extract<23:16>(v7842)
  t761 = extract<15:8>(v7842)
  t762 = extract<31:0>(v7878)
  t763 = extract<63:56>(v8402)
  t764 = extract<55:48>(v8402)
  t765 = extract<47:40>(v8402)
  t766 = extract<39:32>(v8402)
  t767 = extract<31:24>(v8402)
  t768 = extract<23:16>(v8402)
  t769 = extract<15:8>(v8402)
  t770 = extract<63:56>(v8994)
  t771 = extract<55:48>(v8994)
  t772 = extract<47:40>(v8994)
  t773 = extract<39:32>(v8994)
  t774 = extract<31:24>(v8994)
  t775 = extract<23:16>(v8994)
  t776 = extract<15:8>(v8994)
  t777 = extract<63:56>(v9052)
  t778 = extract<55:48>(v9052)
  t779 = extract<47:40>(v9052)
  t780 = extract<39:32>(v9052)
  t781 = extract<31:24>(v9052)
  t782 = extract<23:16>(v9052)
  t783 = extract<15:8>(v9052)
  t784 = extract<63:56>(v9079)
  t785 = extract<55:48>(v9079)
  t786 = extract<47:40>(v9079)
  t787 = extract<39:32>(v9079)
  t788 = extract<31:24>(v9079)
  t789 = extract<23:16>(v9079)
  t790 = extract<15:8>(v9079)
  t791 = extract<63:56>(v9112)
  t792 = extract<55:48>(v9112)
  t793 = extract<47:40>(v9112)
  t794 = extract<39:32>(v9112)
  t795 = extract<31:24>(v9112)
  t796 = extract<23:16>(v9112)
  t797 = extract<15:8>(v9112)
  t798 = extract<63:56>(v9189)
  t799 = extract<55:48>(v9189)
  t800 = extract<47:40>(v9189)
  t801 = extract<39:32>(v9189)
  t802 = extract<31:24>(v9189)
  t803 = extract<23:16>(v9189)
  t804 = extract<15:8>(v9189)
  t805 = (v9331 & extract<31:0>(v5790))
  t806 = (v9342 & v9334)
  t807 = (0x1 | v7570)
  t808 = extract<63:56>(v9521)
  t809 = extract<55:48>(v9521)
  t810 = extract<47:40>(v9521)
  t811 = extract<39:32>(v9521)
  t812 = extract<31:24>(v9414)
  t813 = extract<23:16>(v9414)
  t814 = extract<15:8>(v9414)
  t815 = extract<63:56>(v9686)
  t816 = extract<55:48>(v9686)
  t817 = extract<47:40>(v9686)
  t818 = extract<39:32>(v9686)
  t819 = extract<31:24>(v9686)
  t820 = extract<23:16>(v9686)
  t821 = extract<15:8>(v9686)
  t822 = extract<63:56>(v9845)
  t823 = extract<55:48>(v9845)
  t824 = extract<47:40>(v9845)
  t825 = extract<39:32>(v9845)
  t826 = extract<31:24>(v9845)
  t827 = extract<23:16>(v9845)
  t828 = extract<15:8>(v9845)
  t829 = extract<63:56>(v10043)
  t830 = extract<55:48>(v10043)
  t831 = extract<47:40>(v10043)
  t832 = extract<39:32>(v10043)
  t833 = extract<31:24>(v10043)
  t834 = extract<23:16>(v10043)
  t835 = extract<15:8>(v10043)
  t836 = extract<63:56>(v10230)
  t837 = extract<55:48>(v10230)
  t838 = extract<47:40>(v10230)
  t839 = extract<39:32>(v10230)
  t840 = extract<31:24>(v10230)
  t841 = extract<23:16>(v10230)
  t842 = extract<15:8>(v10230)
  t843 = extract<63:56>(v10334)
  t844 = extract<55:48>(v10334)
  t845 = extract<47:40>(v10334)
  t846 = extract<39:32>(v10334)
  t847 = extract<31:24>(v10334)
  t848 = extract<23:16>(v10334)
  t849 = extract<15:8>(v10334)
  t850 = extract<63:56>(v10504)
  t851 = extract<55:48>(v10504)
  t852 = extract<47:40>(v10504)
  t853 = extract<39:32>(v10504)
  t854 = extract<31:24>(v10504)
  t855 = extract<23:16>(v10504)
  t856 = extract<15:8>(v10504)
  t857 = extract<63:56>(v10549)
  t858 = extract<55:48>(v10549)
  t859 = extract<47:40>(v10549)
  t860 = extract<39:32>(v10549)
  t861 = extract<31:24>(v10549)
  t862 = extract<23:16>(v10549)
  t863 = extract<15:8>(v10549)
  t864 = extract<63:56>(v10584)
  t865 = extract<55:48>(v10584)
  t866 = extract<47:40>(v10584)
  t867 = extract<39:32>(v10584)
  t868 = extract<31:24>(v10584)
  t869 = extract<23:16>(v10584)
  t870 = extract<15:8>(v10584)
  t871 = extract<63:56>(v10619)
  t872 = extract<55:48>(v10619)
  t873 = extract<47:40>(v10619)
  t874 = extract<39:32>(v10619)
  t875 = extract<31:24>(v10619)
  t876 = extract<23:16>(v10619)
  t877 = extract<15:8>(v10619)
  t878 = extract<63:56>(v10646)
  t879 = extract<55:48>(v10646)
  t880 = extract<47:40>(v10646)
  t881 = extract<39:32>(v10646)
  t882 = extract<31:24>(v10646)
  t883 = extract<23:16>(v10646)
  t884 = extract<15:8>(v10646)
  t885 = extract<63:56>(v10774)
  t886 = extract<55:48>(v10774)
  t887 = extract<47:40>(v10774)
  t888 = extract<39:32>(v10774)
  t889 = extract<31:24>(v10774)
  t890 = extract<23:16>(v10774)
  t891 = extract<15:8>(v10774)
  t892 = extract<63:56>(v11498)
  t893 = extract<55:48>(v11498)
  t894 = extract<47:40>(v11498)
  t895 = extract<39:32>(v11498)
  t896 = extract<31:24>(v11498)
  t897 = extract<23:16>(v11498)
  t898 = extract<15:8>(v11498)
  t899 = extract<63:56>(v11583)
  t900 = extract<55:48>(v11583)
  t901 = extract<47:40>(v11583)
  t902 = extract<39:32>(v11583)
  t903 = extract<31:24>(v11583)
  t904 = extract<23:16>(v11583)
  t905 = extract<15:8>(v11583)
  t906 = extract<63:56>(v11816)
  t907 = extract<55:48>(v11816)
  t908 = extract<47:40>(v11816)
  t909 = extract<39:32>(v11816)
  t910 = extract<31:24>(v11816)
  t911 = extract<23:16>(v11816)
  t912 = extract<15:8>(v11816)
  t913 = extract<63:56>(v11820)
  t914 = extract<55:48>(v11820)
  t915 = extract<47:40>(v11820)
  t916 = extract<39:32>(v11820)
  t917 = extract<31:24>(v11820)
  t918 = extract<23:16>(v11820)
  t919 = extract<15:8>(v11820)
  t920 = extract<63:56>(v11840)
  t921 = extract<55:48>(v11840)
  t922 = extract<47:40>(v11840)
  t923 = extract<39:32>(v11840)
  t924 = extract<31:24>(v11840)
  t925 = extract<23:16>(v11840)
  t926 = extract<15:8>(v11840)
  t927 = extract<63:56>(v11830)
  t928 = extract<55:48>(v11830)
  t929 = extract<47:40>(v11830)
  t930 = extract<39:32>(v11830)
  t931 = extract<31:24>(v11830)
  t932 = extract<23:16>(v11830)
  t933 = extract<15:8>(v11830)
  t934 = extract<63:56>(v11836)
  t935 = extract<55:48>(v11836)
  t936 = extract<47:40>(v11836)
  t937 = extract<39:32>(v11836)
  t938 = extract<31:24>(v11836)
  t939 = extract<23:16>(v11836)
  t940 = extract<15:8>(v11836)
  t941 = extract<63:56>(v11794)
  t942 = extract<55:48>(v11794)
  t943 = extract<47:40>(v11794)
  t944 = extract<39:32>(v11794)
  t945 = extract<31:24>(v11794)
  t946 = extract<23:16>(v11794)
  t947 = extract<15:8>(v11794)
  t948 = extract<63:56>(v11850)
  t949 = extract<55:48>(v11850)
  t950 = extract<47:40>(v11850)
  t951 = extract<39:32>(v11850)
  t952 = extract<31:24>(v11850)
  t953 = extract<23:16>(v11850)
  t954 = extract<15:8>(v11850)
  t955 = extract<63:56>(v11828)
  t956 = extract<55:48>(v11828)
  t957 = extract<47:40>(v11828)
  t958 = extract<39:32>(v11828)
  t959 = extract<31:24>(v11828)
  t960 = extract<23:16>(v11828)
  t961 = extract<15:8>(v11828)
  t962 = extract<63:56>(v11978)
  t963 = extract<55:48>(v11978)
  t964 = extract<47:40>(v11978)
  t965 = extract<39:32>(v11978)
  t966 = extract<31:24>(v11978)
  t967 = extract<23:16>(v11978)
  t968 = extract<15:8>(v11978)
  t969 = extract<7:0>(v12189)
  t970 = (0x2 * extract<7:0>(v12189))
  t971 = (0x3 * extract<7:0>(v12189))
  t972 = (0x4 * extract<7:0>(v12189))
  t973 = (0x5 * extract<7:0>(v12189))
  t974 = (0x6 * extract<7:0>(v12189))
  t975 = (0x7 * extract<7:0>(v12189))
  t976 = (0x8 * extract<7:0>(v12189))
  t977 = (0x9 * extract<7:0>(v12189))
  t978 = (0xa * extract<7:0>(v12189))
  t979 = (0xb * extract<7:0>(v12189))
  t980 = (0xc * extract<7:0>(v12189))
  t981 = (0xd * extract<7:0>(v12189))
  t982 = (0xe * extract<7:0>(v12189))
  t983 = (0xf * extract<7:0>(v12189))
  t984 = (0x10 * extract<7:0>(v12189))
  t985 = (0x11 * extract<7:0>(v12189))
  t986 = (0x12 * extract<7:0>(v12189))
  t987 = (0x13 * extract<7:0>(v12189))
  t988 = (0x14 * extract<7:0>(v12189))
  t989 = (0x15 * extract<7:0>(v12189))
  t990 = (0x16 * extract<7:0>(v12189))
  t991 = (0x17 * extract<7:0>(v12189))
  t992 = (0x18 * extract<7:0>(v12189))
  t993 = (0x19 * extract<7:0>(v12189))
  t994 = (0x1a * extract<7:0>(v12189))
  t995 = (0x1b * extract<7:0>(v12189))
  t996 = (0x1c * extract<7:0>(v12189))
  t997 = (0x1d * extract<7:0>(v12189))
  t998 = (0x1e * extract<7:0>(v12189))
  t999 = (0x1f * extract<7:0>(v12189))
  t1000 = (0x20 * extract<7:0>(v12189))
  t1001 = (0x21 * extract<7:0>(v12189))
  t1002 = (0x22 * extract<7:0>(v12189))
  t1003 = (0x23 * extract<7:0>(v12189))
  t1004 = (0x24 * extract<7:0>(v12189))
  t1005 = (0x25 * extract<7:0>(v12189))
  t1006 = (0x26 * extract<7:0>(v12189))
  t1007 = (0x27 * extract<7:0>(v12189))
  t1008 = (0x28 * extract<7:0>(v12189))
  t1009 = (0x29 * extract<7:0>(v12189))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800e184f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181755976: mov rbp, rsp
    rbp = v2770;

    // 0x181755980: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;

    // 0x181755988: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1817559a4: mov rax, rcx
    rax = v2805;

    // 0x1817559a7: mov r15, rcx
    r15 = v2805;

    // 0x1817559aa: sub rax, r8
    rax = t1;

    // 0x1817559ad: mov rdx, rax
    rdx = v2811;

    // 0x1817559b0: sub rdx, rdi
    rdx = t2;

    // 0x1817559bd: add rcx, rdx
    rcx = t3;

    // 0x181755a01: mov r11, qword ptr [r12 + 0x178]
    r11 = v2057;

    // 0x181755a2e: add rdi, r8
    rdi = t4;

    // 0x181755a31: add rdi, rcx
    rdi = v2962;

    // 0x181755a41: sub rax, r10
    rax = t5;

    // 0x181755a4e: add rcx, rax
    rcx = t6;

    // 0x181755a55: add r10, r8
    r10 = t7;

    // 0x181755a58: add r10, rcx
    r10 = v3009;

    // 0x181755a60: mov rsi, r11
    rsi = v2913;

    // 0x181755a63: mov ebx, esi
    rbx = t8;

    // 0x181755a65: and ebx, eax
    rbx = t9;

    // 0x181755a67: lea r9d, [r11 + 0xfd0]
    r9 = t10;

    // 0x181755a6e: and r9d, eax
    r9 = t11;

    // 0x181755a71: mov r13, r11
    r13 = v2913;

    // 0x181755a74: shr r13, 0x1d
    r13 = t12;

    // 0x181755a78: mov ecx, r13d
    rcx = t13;

    // 0x181755a7b: and ecx, eax
    rcx = t14;

    // 0x181755a83: mov edx, r13d
    rdx = t15;

    // 0x181755a86: adc edx, 0
    rdx = t16;

    // 0x181755a89: mov r8d, edx
    r8 = t16;

    // 0x181755a8c: shl rdx, 0x1d
    rdx = t17;

    // 0x181755a90: or r9, rdx
    r9 = t18;

    // 0x181755a93: and r8d, eax
    r8 = t19;

    // 0x181755a96: mov rdx, r11
    rdx = v2913;

    // 0x181755a99: shr rdx, 0x3a
    rdx = t20;

    // 0x181755aa0: mov r8d, edx
    r8 = t21;

    // 0x181755aa3: adc r8b, 0
    r8 = t22;

    // 0x181755aa7: mov r11, qword ptr [r12]
    r11 = v2710;

    // 0x181755ab2: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x181755abe: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181755ae2: mov r11, qword ptr [r12 + 0x50]
    r11 = v2234;

    // 0x181755b1e: mov r11, qword ptr [r12 + 0x78]
    r11 = v2048;

    // 0x181755b2a: mov r11, qword ptr [r12 + 0x80]
    r11 = v2049;

    // 0x181755b66: mov r11, qword ptr [r12 + 0xa0]
    r11 = v2055;

    // 0x181755b75: mov r11, qword ptr [r12 + 0xb8]
    r11 = v2054;

    // 0x181755b84: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x181755b93: mov r11, qword ptr [r12 + 0xc8]
    r11 = v2051;

    // 0x181755ba2: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x181755bc0: mov r11, qword ptr [r12 + 0x120]
    r11 = v2058;

    // 0x181755c29: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x181755c5c: movzx edi, r8b
    rdi = t23;

    // 0x181755c60: shl rdi, 0x3a
    rdi = t24;

    // 0x181755c6e: and r9, rax
    r9 = t25;

    // 0x181755c71: or r9, rdi
    r9 = t26;

    // 0x181755c81: mov rcx, r14
    rcx = v2794;

    // 0x181755c99: mov rdi, r15
    rdi = v2809;

    // 0x181755c9c: sub rdi, r9
    rdi = t27;

    // 0x181755c9f: mov r11, rdi
    r11 = v3609;

    // 0x181755ca2: imul r11, r8
    r11 = v3617;

    // 0x181755cb3: add r14, rsi
    r14 = t28;

    // 0x181755cb6: sub r14, r9
    r14 = t29;

    // 0x181755cb9: sub r14, r11
    r14 = t30;

    // 0x181755cc6: add r15, r14
    r15 = t31;

    // 0x181755cc9: add r9, r11
    r9 = t32;

    // 0x181755ccc: sub rdi, r11
    rdi = t33;

    // 0x181755ccf: mov rax, qword ptr [rbp - 0x58]
    rax = v2900;

    // 0x181755cd3: imul r15, rax
    r15 = v3658;

    // 0x181755cd7: add r9, r15
    r9 = t34;

    // 0x181755cda: sub rdi, r15
    rdi = t35;

    // 0x181755d0b: imul r14, rax
    r14 = v3734;

    // 0x181755d12: mov r15, qword ptr [rbp - 0x38]
    r15 = v2870;

    // 0x181755d24: lea edi, [rsi + r9]
    rdi = t36;

    // 0x181755d2e: and edi, r10d
    rdi = t37;

    // 0x181755d37: setb r10b
    r10 = t38;

    // 0x181755d3b: lea r9d, [r10 + r13]
    r9 = t39;

    // 0x181755d3f: mov r11, r9
    r11 = v3814;

    // 0x181755d42: shl r11, 0x1d
    r11 = t40;

    // 0x181755d46: or rdi, r11
    rdi = t41;

    // 0x181755d50: sete r9b
    r9 = t42;

    // 0x181755d54: and r10b, r9b
    r10 = t43;

    // 0x181755d57: add r10b, dl
    r10 = t44;

    // 0x181755d5a: movzx r9d, r10b
    r9 = t45;

    // 0x181755d5e: shl r9, 0x3a
    r9 = t46;

    // 0x181755d6c: and rdi, r10
    rdi = t47;

    // 0x181755d6f: or rdi, r9
    rdi = t48;

    // 0x181755d79: sub r9, rdi
    r9 = t49;

    // 0x181755d7c: mov r10, r9
    r10 = v3885;

    // 0x181755d7f: imul r10, r8
    r10 = v3893;

    // 0x181755d90: add r11, qword ptr [rbp - 0xc0]
    r11 = t50;

    // 0x181755d97: sub r11, rdi
    r11 = t51;

    // 0x181755d9a: sub r11, r10
    r11 = t52;

    // 0x181755da7: add r14, r11
    r14 = t53;

    // 0x181755daa: add rdi, r10
    rdi = t54;

    // 0x181755dad: sub r9, r10
    r9 = t55;

    // 0x181755db0: imul r14, rax
    r14 = v3934;

    // 0x181755db4: add rdi, r14
    rdi = t56;

    // 0x181755db7: sub r9, r14
    r9 = t57;

    // 0x181755dcf: lea edi, [rsi + r9]
    rdi = t58;

    // 0x181755dd8: and edi, eax
    rdi = t59;

    // 0x181755de0: setb r10b
    r10 = t60;

    // 0x181755de4: lea r9d, [r10 + r13]
    r9 = t61;

    // 0x181755de8: mov r11, r9
    r11 = v4028;

    // 0x181755deb: shl r11, 0x1d
    r11 = t62;

    // 0x181755def: or rdi, r11
    rdi = t63;

    // 0x181755df9: sete r9b
    r9 = t64;

    // 0x181755dfd: and r10b, r9b
    r10 = t65;

    // 0x181755e00: add r10b, dl
    r10 = t66;

    // 0x181755e03: movzx r9d, r10b
    r9 = t67;

    // 0x181755e07: shl r9, 0x3a
    r9 = t68;

    // 0x181755e15: and rdi, r15
    rdi = t69;

    // 0x181755e18: or rdi, r9
    rdi = t70;

    // 0x181755e22: mov r9, rax
    r9 = v4097;

    // 0x181755e25: sub r9, rdi
    r9 = t71;

    // 0x181755e28: imul r9, r8
    r9 = v4101;

    // 0x181755e32: mov rcx, rsi
    rcx = v3027;

    // 0x181755e35: lea edi, [rsi + 0x1290]
    rdi = t72;

    // 0x181755e41: and edi, r10d
    rdi = t73;

    // 0x181755e46: mov r9d, r13d
    r9 = t74;

    // 0x181755e49: adc r9d, 0
    r9 = t75;

    // 0x181755e4d: mov ebx, r9d
    rbx = t75;

    // 0x181755e50: shl r9, 0x1d
    r9 = t76;

    // 0x181755e54: or rdi, r9
    rdi = t77;

    // 0x181755e57: and ebx, r10d
    rbx = t78;

    // 0x181755e63: mov ebx, edx
    rbx = t79;

    // 0x181755e65: adc bl, 0
    rbx = t80;

    // 0x181755e68: movzx esi, bl
    rsi = t81;

    // 0x181755e6b: shl rsi, 0x3a
    rsi = t82;

    // 0x181755e6f: and rdi, r15
    rdi = t83;

    // 0x181755e72: or rdi, rsi
    rdi = t84;

    // 0x181755e75: mov rsi, rax
    rsi = v4097;

    // 0x181755e78: sub rsi, rdi
    rsi = t85;

    // 0x181755e7b: imul rsi, r8
    rsi = v4222;

    // 0x181755e89: lea esi, [rcx + rdi]
    rsi = t86;

    // 0x181755e8c: mov r11, rcx
    r11 = v4115;

    // 0x181755e8f: and esi, r14d
    rsi = t87;

    // 0x181755e97: setb r9b
    r9 = t88;

    // 0x181755e9b: lea edi, [r9 + r13]
    rdi = t89;

    // 0x181755e9f: mov r10, rdi
    r10 = v4269;

    // 0x181755ea2: shl r10, 0x1d
    r10 = t90;

    // 0x181755ea6: or rsi, r10
    rsi = t91;

    // 0x181755eaf: sete bl
    rbx = t92;

    // 0x181755eb2: and r9b, bl
    r9 = t93;

    // 0x181755eb5: add r9b, dl
    r9 = t94;

    // 0x181755eb8: movzx edi, r9b
    rdi = t95;

    // 0x181755ebc: shl rdi, 0x3a
    rdi = t96;

    // 0x181755ec0: and rsi, r15
    rsi = t97;

    // 0x181755ec3: or rsi, rdi
    rsi = t98;

    // 0x181755ec6: mov rdi, rax
    rdi = v4097;

    // 0x181755ec9: sub rdi, rsi
    rdi = t99;

    // 0x181755ecc: imul rdi, r8
    rdi = v4338;

    // 0x181755eda: lea esi, [rcx + rdi]
    rsi = t100;

    // 0x181755edd: and esi, r14d
    rsi = t101;

    // 0x181755ee5: setb r9b
    r9 = t102;

    // 0x181755ee9: lea edi, [r9 + r13]
    rdi = t103;

    // 0x181755eed: mov r10, rdi
    r10 = v4383;

    // 0x181755ef0: shl r10, 0x1d
    r10 = t104;

    // 0x181755ef4: or rsi, r10
    rsi = t105;

    // 0x181755efd: sete bl
    rbx = t106;

    // 0x181755f00: and r9b, bl
    r9 = t107;

    // 0x181755f03: add r9b, dl
    r9 = t108;

    // 0x181755f06: movzx edi, r9b
    rdi = t109;

    // 0x181755f0a: shl rdi, 0x3a
    rdi = t110;

    // 0x181755f0e: and rsi, r15
    rsi = t111;

    // 0x181755f11: or rsi, rdi
    rsi = t112;

    // 0x181755f14: mov rdi, rax
    rdi = v4097;

    // 0x181755f17: sub rdi, rsi
    rdi = t113;

    // 0x181755f1a: imul rdi, r8
    rdi = v4452;

    // 0x181755f28: add ecx, esi
    rcx = t114;

    // 0x181755f2a: and ecx, r14d
    rcx = t115;

    // 0x181755f31: setb dil
    rdi = t116;

    // 0x181755f35: lea esi, [rdi + r13]
    rsi = t117;

    // 0x181755f39: mov r9, rsi
    r9 = v4503;

    // 0x181755f3c: shl r9, 0x1d
    r9 = t118;

    // 0x181755f40: or rcx, r9
    rcx = t119;

    // 0x181755f49: sete bl
    rbx = t120;

    // 0x181755f4c: and dil, bl
    rdi = t121;

    // 0x181755f4f: add dil, dl
    rdi = t122;

    // 0x181755f52: movzx esi, dil
    rsi = t123;

    // 0x181755f56: shl rsi, 0x3a
    rsi = t124;

    // 0x181755f5a: and rcx, r15
    rcx = t125;

    // 0x181755f5d: or rcx, rsi
    rcx = t126;

    // 0x181755f64: mov rsi, rax
    rsi = v4097;

    // 0x181755f67: sub rsi, rcx
    rsi = t127;

    // 0x181755f6a: imul rsi, r8
    rsi = v4583;

    // 0x181755f77: lea ecx, [r11 + rsi]
    rcx = t128;

    // 0x181755f7b: and ecx, r14d
    rcx = t129;

    // 0x181755f82: setb dil
    rdi = t130;

    // 0x181755f86: lea esi, [rdi + r13]
    rsi = t131;

    // 0x181755f8a: mov r9, rsi
    r9 = v4637;

    // 0x181755f8d: shl r9, 0x1d
    r9 = t132;

    // 0x181755f91: or rcx, r9
    rcx = t133;

    // 0x181755f9a: sete bl
    rbx = t134;

    // 0x181755f9d: and dil, bl
    rdi = t135;

    // 0x181755fa0: add dil, dl
    rdi = t136;

    // 0x181755fa3: movzx esi, dil
    rsi = t137;

    // 0x181755fa7: shl rsi, 0x3a
    rsi = t138;

    // 0x181755fab: and rcx, r15
    rcx = t139;

    // 0x181755fae: or rcx, rsi
    rcx = t140;

    // 0x181755fba: lea r9d, [r11 + rsi]
    r9 = t141;

    // 0x181755fbe: and r9d, r14d
    r9 = t142;

    // 0x181755fc1: mov rdi, rax
    rdi = v4097;

    // 0x181755fc4: sub rax, rcx
    rax = t143;

    // 0x181755fc7: imul rax, r8
    rax = v4730;

    // 0x181755fd4: setb cl
    rcx = t144;

    // 0x181755fd7: add r13d, ecx
    r13 = t145;

    // 0x181755fda: mov rsi, r13
    rsi = v4771;

    // 0x181755fdd: shl rsi, 0x1d
    rsi = t146;

    // 0x181755fe1: or r9, rsi
    r9 = t147;

    // 0x181755feb: sete al
    rax = t148;

    // 0x181755fee: and cl, al
    rcx = t149;

    // 0x181755ff0: add cl, dl
    rcx = t150;

    // 0x181755ff2: and r9, r15
    r9 = t151;

    // 0x181755ff5: movzx eax, cl
    rax = t152;

    // 0x181755ff8: shl rax, 0x3a
    rax = t153;

    // 0x181755ffc: or r9, rax
    r9 = t154;

    // 0x181755fff: mov rbx, r9
    rbx = v4837;

    // 0x181756010: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3591;

    // 0x181756017: mov r13, rdi
    r13 = v4728;

    // 0x18175601a: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3371;

    // 0x181756024: mov rax, r13
    rax = v4872;

    // 0x181756037: imul rcx, r8
    rcx = v4892;

    // 0x18175604f: mov rdx, rsi
    rdx = v4859;

    // 0x181756055: mov rax, r13
    rax = v4872;

    // 0x181756068: imul rcx, r8
    rcx = v4954;

    // 0x181756083: mov rax, r13
    rax = v4872;

    // 0x181756096: imul rcx, r8
    rcx = v5014;

    // 0x1817560b1: mov rax, r13
    rax = v4872;

    // 0x1817560c4: imul rcx, r8
    rcx = v5074;

    // 0x1817560e2: mov rsi, rdx
    rsi = v4933;

    // 0x1817560e5: mov rcx, r13
    rcx = v4872;

    // 0x1817560f8: imul rdx, r8
    rdx = v5136;

    // 0x181756109: sub rdi, rbx
    rdi = t155;

    // 0x18175610c: imul rdi, r8
    rdi = v5175;

    // 0x181756138: imul r13, r8
    r13 = v5228;

    // 0x181756140: mov rdx, r11
    rdx = v4241;

    // 0x181756143: shr rdx, 0x2a
    rdx = t156;

    // 0x181756150: add r11, rcx
    r11 = t157;

    // 0x18175615d: and r11, rax
    r11 = t158;

    // 0x18175616a: mov r12d, edx
    r12 = t159;

    // 0x18175616d: adc r12d, 0
    r12 = t160;

    // 0x18175617b: mov rax, qword ptr [rbp - 0x108]
    rax = v3397;

    // 0x181756182: mov rdx, rax
    rdx = v5323;

    // 0x181756185: xor rdx, rdi
    rdx = t161;

    // 0x181756188: imul rdx, rdi
    rdx = t162;

    // 0x18175618c: mov r14, rdx
    r14 = v5334;

    // 0x18175618f: shr r14, 0x3c
    r14 = t163;

    // 0x18175619e: mov r9, rdx
    r9 = v5334;

    // 0x1817561a4: shr r9, cl
    r9 = t164;

    // 0x1817561a7: mov ecx, r14d
    rcx = t165;

    // 0x1817561aa: shr r9, cl
    r9 = t166;

    // 0x1817561ad: shl r12, 0x2a
    r12 = t167;

    // 0x1817561b1: or r12, r11
    r12 = t168;

    // 0x1817561b4: xor r9, rdx
    r9 = t169;

    // 0x1817561b7: imul r9, rdi
    r9 = t170;

    // 0x1817561c5: mov rdx, rax
    rdx = v5323;

    // 0x1817561c8: mov rsi, rax
    rsi = v5323;

    // 0x1817561cb: xor rdx, r11
    rdx = t171;

    // 0x1817561ce: imul rdx, r11
    rdx = t172;

    // 0x1817561d2: mov rax, rdx
    rax = v5423;

    // 0x1817561d5: shr rax, 0x3c
    rax = t173;

    // 0x1817561d9: mov r14, rdx
    r14 = v5423;

    // 0x1817561df: shr r14, cl
    r14 = t174;

    // 0x1817561e2: mov ecx, eax
    rcx = t175;

    // 0x1817561e4: shr r14, cl
    r14 = t176;

    // 0x1817561e7: xor r14, rdx
    r14 = t177;

    // 0x1817561ea: imul r14, r11
    r14 = t178;

    // 0x1817561f5: sub r11, r12
    r11 = t179;

    // 0x1817561f8: xor r14, r9
    r14 = t180;

    // 0x18175620a: sete cl
    rcx = t181;

    // 0x18175621d: mov rdx, rsi
    rdx = v5414;

    // 0x181756220: xor rdx, rbx
    rdx = t182;

    // 0x181756223: imul rdx, rbx
    rdx = t183;

    // 0x181756227: mov rax, rdx
    rax = v5522;

    // 0x18175622a: shr rax, 0x3c
    rax = t184;

    // 0x18175622e: mov r14, rdx
    r14 = v5522;

    // 0x18175623b: shr r14, cl
    r14 = t185;

    // 0x18175623e: mov ecx, eax
    rcx = t186;

    // 0x181756240: shr r14, cl
    r14 = t187;

    // 0x181756243: mov rax, qword ptr [rbp - 0x10]
    rax = v4563;

    // 0x181756247: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4591;

    // 0x181756250: mov rax, qword ptr [rbp - 0x78]
    rax = v4697;

    // 0x181756254: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4738;

    // 0x18175625d: xor r14, rdx
    r14 = t188;

    // 0x181756260: imul r14, rbx
    r14 = t189;

    // 0x181756264: xor r14, r9
    r14 = t190;

    // 0x181756276: sete dil
    rdi = t191;

    // 0x18175628a: xor rsi, rax
    rsi = t192;

    // 0x18175628d: imul rsi, rax
    rsi = t193;

    // 0x181756291: mov rdx, rsi
    rdx = v5625;

    // 0x181756294: shr rdx, 0x3c
    rdx = t194;

    // 0x181756298: mov r14, rsi
    r14 = v5625;

    // 0x18175629e: shr r14, cl
    r14 = t195;

    // 0x1817562a1: mov ecx, edx
    rcx = t196;

    // 0x1817562a3: shr r14, cl
    r14 = t197;

    // 0x1817562a6: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4837;

    // 0x1817562aa: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5183;

    // 0x1817562b6: xor r14, rsi
    r14 = t198;

    // 0x1817562b9: imul r14, rax
    r14 = t199;

    // 0x1817562bd: xor r14, r9
    r14 = t200;

    // 0x1817562c0: mov eax, edi
    rax = t201;

    // 0x1817562c2: and al, byte ptr [rbp - 0x84]
    rax = t202;

    // 0x1817562df: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4912;

    // 0x1817562f8: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4974;

    // 0x18175630e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5034;

    // 0x181756327: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5094;

    // 0x181756343: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5156;

    // 0x18175635a: sete cl
    rcx = t203;

    // 0x181756363: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3371;

    // 0x18175636d: add r10, r12
    r10 = t204;

    // 0x181756370: movzx eax, al
    rax = t205;

    // 0x181756373: and eax, ecx
    rax = t206;

    // 0x181756379: imul r11, rax
    r11 = t207;

    // 0x18175637d: sub r10, r13
    r10 = t208;

    // 0x181756380: add r10, r11
    r10 = t209;

    // 0x181756386: mov r11, rdx
    r11 = v5799;

    // 0x181756391: add r15, r10
    r15 = v5870;

    // 0x1817563ac: mov r8, qword ptr [rbp - 0x40]
    r8 = v3591;

    // 0x1817563b3: mov r9, qword ptr [rbp - 0x50]
    r9 = v4241;

    // 0x1817563b7: add rax, r9
    rax = t210;

    // 0x1817563c1: sub rcx, rax
    rcx = t211;

    // 0x1817563ce: add rdx, rcx
    rdx = t212;

    // 0x1817563d6: add rdx, rax
    rdx = v5907;

    // 0x1817563e3: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3982;

    // 0x1817563f8: mov rcx, r8
    rcx = v5896;

    // 0x18175641b: mov rcx, r9
    rcx = v5905;

    // 0x18175641e: sub rcx, rdi
    rcx = t213;

    // 0x181756421: add rcx, rax
    rcx = t214;

    // 0x181756435: imul rax, qword ptr [rbp - 0x70]
    rax = v6024;

    // 0x18175643a: sub rcx, rax
    rcx = t215;

    // 0x181756447: add rdx, rcx
    rdx = t216;

    // 0x18175644a: imul rdx, qword ptr [rbp - 0x58]
    rdx = v6046;

    // 0x181756458: lea r14, [r9 + rcx]
    r14 = t217;

    // 0x181756466: and r14, rdx
    r14 = t218;

    // 0x18175646c: mov r9, qword ptr [rbp - 0x28]
    r9 = v5253;

    // 0x181756470: adc r9d, 0
    r9 = t219;

    // 0x181756474: shl r9, 0x2a
    r9 = t220;

    // 0x181756482: mov rbx, rsi
    rbx = v5892;

    // 0x181756485: xor rbx, r13
    rbx = v6108;

    // 0x18175648c: mov rdx, rbx
    rdx = v6119;

    // 0x181756493: mov r10, rbx
    r10 = v6119;

    // 0x1817564a8: or r9, r14
    r9 = t221;

    // 0x1817564b5: mov r12, rsi
    r12 = v5892;

    // 0x1817564b8: xor r12, r15
    r12 = v6161;

    // 0x1817564bf: mov rdx, r12
    rdx = v6172;

    // 0x1817564c6: mov r14, r12
    r14 = v6172;

    // 0x1817564ef: mov rbx, rsi
    rbx = v5892;

    // 0x1817564f9: xor rbx, r12
    rbx = v6234;

    // 0x181756500: mov rdx, rbx
    rdx = v6256;

    // 0x181756507: mov r15, rbx
    r15 = v6256;

    // 0x181756543: sub r11, r9
    r11 = t222;

    // 0x181756561: xor rsi, rbx
    rsi = v6362;

    // 0x181756568: mov rdx, rsi
    rdx = v6371;

    // 0x18175656f: mov r15, rsi
    r15 = v6371;

    // 0x1817565a7: or edx, dword ptr [rbp - 0x10]
    rdx = t206;

    // 0x1817565b4: add r8, r9
    r8 = t223;

    // 0x1817565b7: imul r11, rdx
    r11 = t224;

    // 0x1817565c2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6054;

    // 0x1817565c6: sub r8, rcx
    r8 = t225;

    // 0x1817565c9: add r8, r11
    r8 = t226;

    // 0x1817565cf: add rdi, rcx
    rdi = t227;

    // 0x1817565d2: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2870;

    // 0x1817565da: add rdi, r8
    rdi = v6524;

    // 0x18175660f: or rdi, rax
    rdi = v6565;

    // 0x181756626: imul rcx, rdx
    rcx = t228;

    // 0x18175662a: mov r10, rcx
    r10 = v6629;

    // 0x181756637: mov r14, qword ptr [rbp - 0x48]
    r14 = v5724;

    // 0x18175663b: mov r9, r14
    r9 = v6637;

    // 0x18175663e: xor r9, r8
    r9 = v6635;

    // 0x181756645: mov rsi, r9
    rsi = v6648;

    // 0x18175664c: mov r13, qword ptr [rbp - 0x40]
    r13 = v3591;

    // 0x181756659: mov rax, r9
    rax = v6648;

    // 0x181756666: add r10, rdi
    r10 = t229;

    // 0x181756669: mov r15, r10
    r15 = v6700;

    // 0x181756676: mov r11, r14
    r11 = v6637;

    // 0x181756679: xor r11, r10
    r11 = v6710;

    // 0x181756680: mov rsi, r11
    rsi = v6721;

    // 0x181756687: mov rdi, r11
    rdi = v6721;

    // 0x1817566af: mov r11, r14
    r11 = v6637;

    // 0x1817566b2: mov r9, r14
    r9 = v6637;

    // 0x1817566b5: xor r9, r8
    r9 = v6783;

    // 0x1817566bc: mov rsi, r9
    rsi = v6796;

    // 0x1817566c3: mov r10, r9
    r10 = v6796;

    // 0x1817566cd: shr r10, cl
    r10 = v6813;

    // 0x18175670e: mov r8, r11
    r8 = v6785;

    // 0x181756711: xor r8, rdi
    r8 = v6888;

    // 0x181756718: mov rsi, r8
    rsi = v6899;

    // 0x18175671f: mov r9, r8
    r9 = v6899;

    // 0x18175675b: mov r8, r11
    r8 = v6785;

    // 0x18175675e: xor r8, rdi
    r8 = v6978;

    // 0x181756765: mov rsi, r8
    rsi = v6989;

    // 0x18175676c: mov r9, r8
    r9 = v6989;

    // 0x181756776: shr r9, cl
    r9 = v7006;

    // 0x1817567ad: mov r12, qword ptr [rbp - 0x50]
    r12 = v4241;

    // 0x1817567b1: mov r10, r12
    r10 = v7079;

    // 0x1817567b4: xor r10, r9
    r10 = t230;

    // 0x1817567b7: imul r10, r9
    r10 = t231;

    // 0x1817567bb: mov rsi, r10
    rsi = v7090;

    // 0x1817567be: shr rsi, 0x3c
    rsi = t232;

    // 0x1817567cb: mov r8, r10
    r8 = v7090;

    // 0x1817567d0: shr r8, cl
    r8 = t233;

    // 0x1817567d3: mov ecx, esi
    rcx = t234;

    // 0x1817567d5: shr r8, cl
    r8 = t235;

    // 0x1817567e2: mov rbx, r12
    rbx = v7079;

    // 0x1817567e5: xor rbx, r11
    rbx = t236;

    // 0x1817567e8: imul rbx, r11
    rbx = t237;

    // 0x1817567ec: mov rsi, rbx
    rsi = v7152;

    // 0x1817567ef: shr rsi, 0x3c
    rsi = t238;

    // 0x1817567f3: mov rdi, rbx
    rdi = v7152;

    // 0x1817567f8: shr rdi, cl
    rdi = t239;

    // 0x1817567fb: mov ecx, esi
    rcx = t240;

    // 0x1817567fd: shr rdi, cl
    rdi = t241;

    // 0x181756800: xor r8, r10
    r8 = t242;

    // 0x181756803: imul r8, r9
    r8 = t243;

    // 0x181756807: xor rdi, rbx
    rdi = t244;

    // 0x18175680a: imul rdi, r11
    rdi = t245;

    // 0x18175680e: xor r8, rdi
    r8 = t246;

    // 0x18175681b: mov r10, r12
    r10 = v7079;

    // 0x18175681e: xor r10, r9
    r10 = t247;

    // 0x181756821: imul r10, r9
    r10 = t248;

    // 0x181756825: mov rsi, r10
    rsi = v7226;

    // 0x181756828: shr rsi, 0x3c
    rsi = t249;

    // 0x18175682c: mov r11, r10
    r11 = v7226;

    // 0x181756831: shr r11, cl
    r11 = t250;

    // 0x181756834: mov ecx, esi
    rcx = t251;

    // 0x181756836: shr r11, cl
    r11 = t252;

    // 0x181756843: xor rcx, r8
    rcx = t253;

    // 0x181756846: xor r11, r10
    r11 = t254;

    // 0x181756849: imul r11, r9
    r11 = t255;

    // 0x18175684d: xor r11, rdi
    r11 = t256;

    // 0x18175685a: xor rsi, r11
    rsi = t257;

    // 0x18175686f: mov r11, qword ptr [rbp - 0x70]
    r11 = v3601;

    // 0x181756879: mov rax, r14
    rax = v7316;

    // 0x18175687f: mov r15, rax
    r15 = v7344;

    // 0x181756893: sub r13, r14
    r13 = v7365;

    // 0x18175689d: imul r13, rax
    r13 = v7367;

    // 0x1817568a1: or rsi, rcx
    rsi = t258;

    // 0x1817568a4: sete bl
    rbx = t259;

    // 0x1817568b1: mov r9, r12
    r9 = v7079;

    // 0x1817568b4: xor r9, r8
    r9 = t260;

    // 0x1817568b7: imul r9, r8
    r9 = t261;

    // 0x1817568bb: mov rsi, r9
    rsi = v7412;

    // 0x1817568be: shr rsi, 0x3c
    rsi = t262;

    // 0x1817568c2: mov r10, r9
    r10 = v7412;

    // 0x1817568c7: shr r10, cl
    r10 = t263;

    // 0x1817568ca: mov ecx, esi
    rcx = t264;

    // 0x1817568cc: shr r10, cl
    r10 = t265;

    // 0x1817568cf: xor r10, r9
    r10 = t266;

    // 0x1817568d2: imul r10, r8
    r10 = t267;

    // 0x1817568d6: and bl, r11b
    rbx = t268;

    // 0x1817568d9: xor r10, rdi
    r10 = t269;

    // 0x1817568ec: sete r11b
    r11 = t270;

    // 0x1817568fa: mov rcx, r12
    rcx = v7079;

    // 0x1817568fd: xor rcx, r8
    rcx = t271;

    // 0x181756900: imul rcx, r8
    rcx = t272;

    // 0x181756904: mov rsi, rcx
    rsi = v7501;

    // 0x181756907: shr rsi, 0x3c
    rsi = t273;

    // 0x18175690b: mov r10, rcx
    r10 = v7501;

    // 0x18175690e: mov r9, rcx
    r9 = v7501;

    // 0x181756913: shr r10, cl
    r10 = t274;

    // 0x181756916: mov ecx, esi
    rcx = t275;

    // 0x181756918: shr r10, cl
    r10 = t276;

    // 0x18175691b: xor r10, r9
    r10 = t277;

    // 0x18175691e: imul r10, r8
    r10 = t278;

    // 0x181756922: xor r10, rdi
    r10 = t279;

    // 0x18175692c: movzx ecx, bl
    rcx = t280;

    // 0x18175692f: and r11d, ecx
    r11 = t281;

    // 0x181756943: add rdi, r10
    rdi = t282;

    // 0x181756946: add rdi, r15
    rdi = t283;

    // 0x181756949: imul rdi, r11
    rdi = t284;

    // 0x18175694d: add r13, rdi
    r13 = t285;

    // 0x18175695a: mov r12, qword ptr [rbp - 0x100]
    r12 = v3514;

    // 0x181756961: mov r11, r12
    r11 = v7629;

    // 0x181756964: xor r11, r9
    r11 = v7627;

    // 0x18175696b: mov rsi, r11
    rsi = v7640;

    // 0x181756972: mov rax, qword ptr [rbp - 0x40]
    rax = v3591;

    // 0x18175697e: mov r10, r11
    r10 = v7640;

    // 0x18175698b: sub r15, rdi
    r15 = t286;

    // 0x18175698e: mov r8, r15
    r8 = v7692;

    // 0x18175699f: mov rbx, r12
    rbx = v7629;

    // 0x1817569a2: xor rbx, rdi
    rbx = v7713;

    // 0x1817569a9: mov rsi, rbx
    rsi = v7724;

    // 0x1817569b0: mov r14, rbx
    r14 = v7724;

    // 0x1817569cb: mov r15, qword ptr [rbp - 0x58]
    r15 = v2900;

    // 0x1817569de: add rbx, r8
    rbx = t287;

    // 0x1817569e8: imul rbx, rax
    rbx = v7792;

    // 0x1817569ec: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3150;

    // 0x1817569f3: mov rax, qword ptr [rbp - 0x30]
    rax = v7316;

    // 0x1817569f7: add rcx, rax
    rcx = v7817;

    // 0x181756a01: lea rax, [rcx + r13]
    rax = t288;

    // 0x181756a05: add rax, rbx
    rax = t289;

    // 0x181756a1c: sete r8b
    r8 = t290;

    // 0x181756a2e: mov r9, r12
    r9 = v7629;

    // 0x181756a31: xor r9, rdi
    r9 = v7884;

    // 0x181756a38: mov rsi, r9
    rsi = v7895;

    // 0x181756a3f: mov r14, r9
    r14 = v7895;

    // 0x181756a68: mov r11, rax
    r11 = v7963;

    // 0x181756a79: mov r9, r12
    r9 = v7629;

    // 0x181756a7c: mov rax, r12
    rax = v7629;

    // 0x181756a7f: xor r9, rsi
    r9 = v7978;

    // 0x181756a86: mov rdi, r9
    rdi = v7991;

    // 0x181756a8d: mov r12, r9
    r12 = v7991;

    // 0x181756aa1: mov r14d, r8d
    r14 = t291;

    // 0x181756aa4: and r14b, r11b
    r14 = t292;

    // 0x181756aa7: and r14b, r15b
    r14 = t292;

    // 0x181756ac3: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6850;

    // 0x181756ae2: xor rax, rsi
    rax = v8093;

    // 0x181756ae9: mov rdi, rax
    rdi = v8102;

    // 0x181756af0: mov r9, rax
    r9 = v8102;

    // 0x181756afa: shr r9, cl
    r9 = v8119;

    // 0x181756b07: sub r9, qword ptr [rbp - 0x30]
    r9 = v8146;

    // 0x181756b12: mov rcx, r9
    rcx = v8153;

    // 0x181756b15: sub rcx, r13
    rcx = t293;

    // 0x181756b18: sub rcx, rbx
    rcx = t294;

    // 0x181756b25: add rdi, rcx
    rdi = t295;

    // 0x181756b28: mov r8, qword ptr [rbp - 0x20]
    r8 = v7692;

    // 0x181756b2c: sub r8, rbx
    r8 = t296;

    // 0x181756b48: mov r9, r15
    r9 = v8080;

    // 0x181756b4b: mov r10, r15
    r10 = v8080;

    // 0x181756b4e: xor r10, rsi
    r10 = v8234;

    // 0x181756b55: mov rdx, r10
    rdx = v8247;

    // 0x181756b5c: mov rax, r10
    rax = v8247;

    // 0x181756b71: mov r11, qword ptr [rbp - 0x18]
    r11 = v7842;

    // 0x181756b75: add r11, rdi
    r11 = v8282;

    // 0x181756b78: sub r8, rdi
    r8 = v8202;

    // 0x181756b8c: mov rdi, r9
    rdi = v8236;

    // 0x181756b8f: xor rdi, rsi
    rdi = v8311;

    // 0x181756b96: mov rdx, rdi
    rdx = v8322;

    // 0x181756b9d: mov r10, rdi
    r10 = v8322;

    // 0x181756bb2: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3591;

    // 0x181756bc3: add r14, r8
    r14 = t297;

    // 0x181756bd1: add r11, r14
    r11 = v8284;

    // 0x181756be8: sete bl
    rbx = t298;

    // 0x181756bf8: mov rdi, r9
    rdi = v8236;

    // 0x181756c02: xor rdi, rsi
    rdi = v8444;

    // 0x181756c09: mov rdx, rdi
    rdx = v8466;

    // 0x181756c10: mov r10, rdi
    r10 = v8466;

    // 0x181756c35: sete r13b
    r13 = t299;

    // 0x181756c47: mov rdi, r9
    rdi = v8236;

    // 0x181756c4a: xor rdi, rsi
    rdi = v8533;

    // 0x181756c51: mov rdx, rdi
    rdx = v8544;

    // 0x181756c58: mov r10, rdi
    r10 = v8544;

    // 0x181756c70: and r13b, bl
    r13 = t299;

    // 0x181756c80: sete bl
    rbx = t298;

    // 0x181756c90: mov r9, qword ptr [rbp - 0x98]
    r9 = v5892;

    // 0x181756c97: mov rsi, r9
    rsi = v8620;

    // 0x181756c9a: xor rsi, rax
    rsi = v8618;

    // 0x181756ca1: mov rdx, rsi
    rdx = v8631;

    // 0x181756ca8: mov rdi, rsi
    rdi = v8631;

    // 0x181756cc3: mov r10, r9
    r10 = v8620;

    // 0x181756cc6: xor r10, rsi
    r10 = v8671;

    // 0x181756ccd: mov rdx, r10
    rdx = v8682;

    // 0x181756cd4: mov r12, r10
    r12 = v8682;

    // 0x181756ced: and r13b, bl
    r13 = t299;

    // 0x181756d11: mov r12, r9
    r12 = v8620;

    // 0x181756d14: xor r12, rsi
    r12 = v8763;

    // 0x181756d1b: mov rdx, r12
    rdx = v8774;

    // 0x181756d22: mov r10, r12
    r10 = v8774;

    // 0x181756d58: mov rdx, r9
    rdx = v8620;

    // 0x181756d5b: xor rdx, rsi
    rdx = v8844;

    // 0x181756d62: mov rax, rdx
    rax = v8855;

    // 0x181756d69: mov r10, rdx
    r10 = v8855;

    // 0x181756d77: xor r10, rdx
    r10 = v8855;

    // 0x181756d9e: or ecx, dword ptr [rbp - 0xa8]
    rcx = t206;

    // 0x181756da8: or ecx, eax
    rcx = t206;

    // 0x181756daa: mov rsi, r8
    rsi = v8292;

    // 0x181756dad: sub rsi, r14
    rsi = v8959;

    // 0x181756dba: add rax, rsi
    rax = t300;

    // 0x181756dbd: mov r9, qword ptr [rbp - 0x38]
    r9 = v2870;

    // 0x181756dc8: mov rdi, rcx
    rdi = v8981;

    // 0x181756dcb: add rax, qword ptr [rbp - 0x18]
    rax = v8402;

    // 0x181756dcf: mov r13, qword ptr [rbp - 0xf8]
    r13 = v2673;

    // 0x181756dda: mov rax, qword ptr [rbp - 0x160]
    rax = v3163;

    // 0x181756de1: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5724;

    // 0x181756de5: sub rax, rcx
    rax = v9015;

    // 0x181756de8: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7375;

    // 0x181756df0: mov r14, qword ptr [rbp - 0x10]
    r14 = v7298;

    // 0x181756df4: or r14, qword ptr [rbp - 0x50]
    r14 = v7571;

    // 0x181756df8: or rsi, qword ptr [rbp - 0x28]
    rsi = v9029;

    // 0x181756dfc: or rsi, r14
    rsi = t301;

    // 0x181756e03: mov rdx, rsi
    rdx = v9052;

    // 0x181756e06: or rdx, qword ptr [rbp - 0x20]
    rdx = v9070;

    // 0x181756e0a: or rdx, rdi
    rdx = v9072;

    // 0x181756e1b: imul rax, rdx
    rax = t302;

    // 0x181756e1f: add rax, rcx
    rax = v9108;

    // 0x181756e26: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3591;

    // 0x181756e31: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3176;

    // 0x181756e38: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6548;

    // 0x181756e3c: sub rcx, rdx
    rcx = v9144;

    // 0x181756e47: or r8, rdi
    r8 = v9158;

    // 0x181756e4e: mov rax, rcx
    rax = v9148;

    // 0x181756e51: imul rax, r8
    rax = v9183;

    // 0x181756e55: add rax, rdx
    rax = v9185;

    // 0x181756e66: mov r10, qword ptr [rbp - 0x170]
    r10 = v3202;

    // 0x181756e6d: sub r10, r13
    r10 = v9212;

    // 0x181756e75: mov r8, qword ptr [rbp - 0x178]
    r8 = v3189;

    // 0x181756e7c: sbb r8, r15
    r8 = v9224;

    // 0x181756e9c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2900;

    // 0x181756ea0: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3601;

    // 0x181756eab: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7963;

    // 0x181756ebb: mov rsi, rdx
    rsi = v9308;

    // 0x181756ec4: mov eax, dword ptr [rbp - 0x84]
    rax = t303;

    // 0x181756eca: and eax, dword ptr [rbp - 0xd8]
    rax = t304;

    // 0x181756ed0: mov ecx, dword ptr [rbp - 0xdc]
    rcx = t305;

    // 0x181756ed6: and ecx, eax
    rcx = t306;

    // 0x181756ed8: or ecx, r11d
    rcx = t306;

    // 0x181756eea: or eax, ecx
    rax = t306;

    // 0x181756eec: mov cl, byte ptr [rbp - 2]
    rcx = t307;

    // 0x181756eef: and cl, byte ptr [rbp - 1]
    rcx = t307;

    // 0x181756ef2: and cl, byte ptr [rbp - 3]
    rcx = t307;

    // 0x181756ef8: or edx, eax
    rdx = t306;

    // 0x181756efd: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7571;

    // 0x181756f01: mov rax, rsi
    rax = v9315;

    // 0x181756f04: or eax, ebx
    rax = t308;

    // 0x181756f06: or eax, edi
    rax = t308;

    // 0x181756f08: or eax, edx
    rax = t308;

    // 0x181756f0e: mov rdi, rax
    rdi = v9429;

    // 0x181756f14: add rdx, r8
    rdx = v9436;

    // 0x181756f17: add rax, r13
    rax = v9210;

    // 0x181756f1d: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2673;

    // 0x181756f36: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3241;

    // 0x181756f3d: sub rdx, rcx
    rdx = v9499;

    // 0x181756f45: mov r9, qword ptr [rbp - 0x188]
    r9 = v3228;

    // 0x181756f4c: sbb r9, rsi
    r9 = v9511;

    // 0x181756f4f: mov rax, rdi
    rax = v9440;

    // 0x181756f56: mov rdi, r9
    rdi = v9523;

    // 0x181756f59: mov r9, rax
    r9 = v9521;

    // 0x181756f63: add rdx, rdi
    rdx = v9527;

    // 0x181756f66: add rax, rcx
    rax = v9497;

    // 0x181756f7e: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3267;

    // 0x181756f85: sub rdx, rcx
    rdx = v9597;

    // 0x181756f8d: mov rax, qword ptr [rbp - 0x198]
    rax = v3254;

    // 0x181756f94: sbb rax, rsi
    rax = v9609;

    // 0x181756f9b: mov rdi, rax
    rdi = v9619;

    // 0x181756f9e: mov rax, r9
    rax = v9529;

    // 0x181756fa4: add rdx, rdi
    rdx = v9623;

    // 0x181756fa7: add rax, rcx
    rax = v9595;

    // 0x181756fbf: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v3280;

    // 0x181756fc6: imul rcx, rdi
    rcx = t309;

    // 0x181756fca: or rbx, qword ptr [rbp - 0x80]
    rbx = t310;

    // 0x181756fce: mov rdx, rbx
    rdx = v9686;

    // 0x181756fd5: imul rdx, rdi
    rdx = t311;

    // 0x181756fe3: imul rax, rdx
    rax = t312;

    // 0x181756fe7: add rax, rcx
    rax = t313;

    // 0x181756ff4: imul rsi, rdx
    rsi = t314;

    // 0x181757002: mov rdx, rdi
    rdx = v9680;

    // 0x181757005: imul rdx, rcx
    rdx = t315;

    // 0x18175700c: imul rcx, rdi
    rcx = t316;

    // 0x181757010: add rdx, qword ptr [rbp - 0xc0]
    rdx = t317;

    // 0x181757017: add rdx, rsi
    rdx = t318;

    // 0x18175701a: add rcx, rsi
    rcx = t319;

    // 0x18175701d: mov r15, qword ptr [rbp - 0x28]
    r15 = v8212;

    // 0x181757021: mov rsi, r15
    rsi = v9773;

    // 0x181757024: mov r13, qword ptr [rbp - 0x68]
    r13 = v7800;

    // 0x181757028: or rsi, r13
    rsi = v9777;

    // 0x18175702f: imul rdx, rsi
    rdx = v9757;

    // 0x181757033: add rax, rdx
    rax = t320;

    // 0x181757036: sub rcx, rdx
    rcx = t321;

    // 0x181757039: mov r11, qword ptr [rbp - 0xa8]
    r11 = v8992;

    // 0x181757040: mov rdx, r11
    rdx = v9817;

    // 0x181757043: mov r10, qword ptr [rbp - 0x20]
    r10 = v8385;

    // 0x181757047: or rdx, r10
    rdx = v9821;

    // 0x181757052: add rcx, rax
    rcx = v9801;

    // 0x181757063: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v3293;

    // 0x18175706a: imul rax, rsi
    rax = t322;

    // 0x18175706e: mov rcx, rbx
    rcx = v9686;

    // 0x181757071: imul rcx, rsi
    rcx = t323;

    // 0x18175707f: imul rdi, rcx
    rdi = t324;

    // 0x181757083: add rdi, rax
    rdi = t325;

    // 0x181757090: imul r12, rcx
    r12 = t326;

    // 0x18175709e: mov rax, rsi
    rax = v9866;

    // 0x1817570a1: imul rax, r9
    rax = t327;

    // 0x1817570a8: imul r9, rsi
    r9 = t328;

    // 0x1817570b6: imul rdx, rsi
    rdx = t329;

    // 0x1817570c4: imul rcx, rsi
    rcx = t330;

    // 0x1817570c8: add rax, r12
    rax = t331;

    // 0x1817570cb: mov rbx, qword ptr [rbp - 0x78]
    rbx = v6548;

    // 0x1817570cf: add rax, rbx
    rax = v9929;

    // 0x1817570d2: imul rax, r13
    rax = v9939;

    // 0x1817570d6: sub r12, rax
    r12 = t332;

    // 0x1817570d9: add r9, r12
    r9 = t333;

    // 0x1817570dc: add rdx, r12
    rdx = t334;

    // 0x1817570df: add rcx, r12
    rcx = t335;

    // 0x1817570e2: add rax, rdi
    rax = t336;

    // 0x1817570e9: sub rdx, r9
    rdx = v9967;

    // 0x1817570ec: sub rcx, r9
    rcx = v9975;

    // 0x1817570ef: add rax, r9
    rax = v9983;

    // 0x1817570f6: sub rcx, rdx
    rcx = v10003;

    // 0x1817570f9: add rax, rdx
    rax = v10011;

    // 0x181757100: add rax, rcx
    rax = v10031;

    // 0x18175710a: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v3306;

    // 0x181757123: add rcx, rsi
    rcx = v10062;

    // 0x181757142: add rsi, rdx
    rsi = v10084;

    // 0x181757149: mov r13, r11
    r13 = v9817;

    // 0x18175714c: add rsi, rcx
    rsi = v10074;

    // 0x181757160: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v3332;

    // 0x181757167: sub rdx, rcx
    rdx = v10131;

    // 0x18175716f: mov rax, qword ptr [rbp - 0x1c0]
    rax = v3319;

    // 0x181757176: sbb rax, rsi
    rax = v10143;

    // 0x181757179: mov r11, qword ptr [rbp - 0x60]
    r11 = v9521;

    // 0x181757181: mov r9, rax
    r9 = v10155;

    // 0x181757184: mov rax, r11
    rax = v10153;

    // 0x18175718a: add rdx, r9
    rdx = v10159;

    // 0x18175718d: add rax, rcx
    rax = v10129;

    // 0x1817571a1: mov rax, qword ptr [rbp - 0x1d0]
    rax = v3345;

    // 0x1817571a8: sub rax, rbx
    rax = v10214;

    // 0x1817571ab: mov r10, qword ptr [rbp - 0x90]
    r10 = v9079;

    // 0x1817571b2: imul rax, r10
    rax = t337;

    // 0x1817571b6: add rax, rbx
    rax = v10226;

    // 0x1817571c0: or r14, qword ptr [rbp - 0x80]
    r14 = t338;

    // 0x1817571c4: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v3358;

    // 0x1817571cb: mov rax, qword ptr [rbp - 0x98]
    rax = v5892;

    // 0x1817571d2: sub rcx, rax
    rcx = v10256;

    // 0x1817571d5: imul r14, rcx
    r14 = t339;

    // 0x1817571d9: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v3542;

    // 0x1817571e0: sub rdx, rax
    rdx = v10272;

    // 0x1817571e3: add rax, r14
    rax = v10268;

    // 0x1817571e6: sub rdx, r14
    rdx = t340;

    // 0x1817571e9: sub rcx, r14
    rcx = t341;

    // 0x1817571ec: mov rbx, qword ptr [rbp - 0x58]
    rbx = v9779;

    // 0x1817571f0: imul rdx, rbx
    rdx = v10290;

    // 0x1817571f4: add rax, rdx
    rax = t342;

    // 0x1817571f7: sub rcx, rdx
    rcx = t343;

    // 0x1817571fa: mov r14, qword ptr [rbp - 0x70]
    r14 = v9823;

    // 0x181757202: add rcx, rax
    rcx = v10312;

    // 0x181757216: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3371;

    // 0x18175722b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7298;

    // 0x18175722f: mov rax, rsi
    rax = v10363;

    // 0x181757236: add rax, rcx
    rax = v10357;

    // 0x181757247: add rsi, rdx
    rsi = v10361;

    // 0x181757276: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v3423;

    // 0x18175727d: imul r12, rdi
    r12 = t344;

    // 0x181757281: mov rsi, qword ptr [rbp - 0x150]
    rsi = v5741;

    // 0x181757288: sub rdi, rsi
    rdi = v10423;

    // 0x18175728b: imul rdi, qword ptr [rbp - 0x18]
    rdi = t345;

    // 0x181757290: mov r15, qword ptr [rbp - 0x38]
    r15 = v9686;

    // 0x181757294: imul rdx, r15
    rdx = t346;

    // 0x181757298: sub r12, rsi
    r12 = v10425;

    // 0x18175729b: sub r12, rdi
    r12 = t347;

    // 0x1817572a2: or r14, rbx
    r14 = v10306;

    // 0x1817572a5: sub r9, rdx
    r9 = t348;

    // 0x1817572a8: imul r9, r14
    r9 = v10476;

    // 0x1817572ac: add rdx, rax
    rdx = t349;

    // 0x1817572af: add rdx, rcx
    rdx = t350;

    // 0x1817572b2: add rdx, r9
    rdx = t351;

    // 0x1817572c6: mov rdx, qword ptr [rbp - 0x128]
    rdx = v8236;

    // 0x1817572df: add rcx, qword ptr [rbp - 0x1e8]
    rcx = v3384;

    // 0x1817572e6: imul rcx, qword ptr [rbp - 0x48]
    rcx = v10537;

    // 0x1817572eb: add rcx, rax
    rcx = v10545;

    // 0x1817572f5: mov rax, qword ptr [rbp - 0x108]
    rax = v3397;

    // 0x1817572fc: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5707;

    // 0x181757303: sub rax, rcx
    rax = v10568;

    // 0x181757306: imul rax, r10
    rax = t352;

    // 0x18175730a: add rax, rcx
    rax = v10580;

    // 0x181757314: mov rax, qword ptr [rbp - 0x1f0]
    rax = v3410;

    // 0x18175731b: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5758;

    // 0x181757322: sub rax, rcx
    rax = v10603;

    // 0x181757325: imul rax, r10
    rax = t353;

    // 0x181757329: add rax, rcx
    rax = v10615;

    // 0x181757333: add r12, rdi
    r12 = v10439;

    // 0x181757336: add r12, rsi
    r12 = v10638;

    // 0x181757343: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v3449;

    // 0x18175734a: sub rdx, rcx
    rdx = v10658;

    // 0x181757352: mov rdi, qword ptr [rbp - 0x200]
    rdi = v3436;

    // 0x181757359: sbb rdi, rsi
    rdi = v10670;

    // 0x181757363: mov rax, r11
    rax = v10153;

    // 0x18175736d: add rdx, rdi
    rdx = v10698;

    // 0x181757370: add rax, rcx
    rax = v10656;

    // 0x181757384: mov r12, r8
    r12 = v9471;

    // 0x181757387: mov rax, qword ptr [rbp - 0xc0]
    rax = v2792;

    // 0x18175738e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5775;

    // 0x181757395: sub rax, rcx
    rax = v10750;

    // 0x181757398: imul rax, r10
    rax = t354;

    // 0x18175739c: add rax, rcx
    rax = v10762;

    // 0x18175739f: mov rdi, rax
    rdi = v10766;

    // 0x1817573ac: mov rdx, qword ptr [rbp - 0x208]
    rdx = v3475;

    // 0x1817573b3: sub rdx, rcx
    rdx = v10780;

    // 0x1817573bb: mov rax, qword ptr [rbp - 0x210]
    rax = v3462;

    // 0x1817573c2: sbb rax, rsi
    rax = v10792;

    // 0x1817573c9: mov r8, rax
    r8 = v10802;

    // 0x1817573cc: mov rax, r11
    rax = v10153;

    // 0x1817573d2: add rdx, r8
    rdx = v10806;

    // 0x1817573d5: add rax, rcx
    rax = v10778;

    // 0x1817573f5: mov r8, qword ptr [rbp - 0x218]
    r8 = v3501;

    // 0x1817573fc: sub r8, rcx
    r8 = v10865;

    // 0x181757404: mov rdi, qword ptr [rbp - 0x220]
    rdi = v3488;

    // 0x18175740b: sbb rdi, rsi
    rdi = v10877;

    // 0x181757416: mov rax, r11
    rax = v10153;

    // 0x181757420: add rdx, rdi
    rdx = v10905;

    // 0x181757423: add rax, rcx
    rax = v10863;

    // 0x181757439: mov r11, qword ptr [rbp - 0x110]
    r11 = v3982;

    // 0x181757472: or rax, rcx
    rax = v11043;

    // 0x181757483: mov rcx, rax
    rcx = v11052;

    // 0x181757494: mov r9, qword ptr [rbp - 0x100]
    r9 = v3514;

    // 0x18175749f: add rax, rsi
    rax = v11061;

    // 0x1817574b5: sub rsi, rax
    rsi = v11061;

    // 0x1817574b8: add rdx, rsi
    rdx = v11097;

    // 0x1817574bf: add r11, rsi
    r11 = v11097;

    // 0x1817574c2: sub r11, rdx
    r11 = v11117;

    // 0x1817574e5: add r8, rsi
    r8 = v11097;

    // 0x1817574e8: add rdi, rsi
    rdi = v11097;

    // 0x1817574eb: add rax, rcx
    rax = v11069;

    // 0x1817574ee: sub r8, rdx
    r8 = v11149;

    // 0x1817574f1: sub rdi, rdx
    rdi = v11157;

    // 0x1817574f4: add rax, rdx
    rax = v11113;

    // 0x1817574f7: sub r8, r11
    r8 = v11173;

    // 0x1817574fa: sub rdi, r11
    rdi = v11181;

    // 0x1817574fd: add rax, r11
    rax = v11133;

    // 0x181757500: mov rbx, qword ptr [rbp - 0x20]
    rbx = v8385;

    // 0x181757508: sub rdi, r8
    rdi = v11205;

    // 0x18175750b: add rax, r8
    rax = v11223;

    // 0x181757512: add rax, rdi
    rax = v11243;

    // 0x181757527: mov r8, qword ptr [rbp - 0x40]
    r8 = v3591;

    // 0x18175752e: mov rdx, qword ptr [rbp - 0x228]
    rdx = v3527;

    // 0x181757535: sub rax, rdx
    rax = v11270;

    // 0x181757557: add rdx, rcx
    rdx = v11297;

    // 0x18175755a: sub rax, rcx
    rax = v11303;

    // 0x181757561: add rax, rdx
    rax = v11307;

    // 0x18175756c: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3150;

    // 0x181757573: mov rax, qword ptr [rbp - 0x78]
    rax = v6548;

    // 0x18175757a: sub rax, qword ptr [rbp - 0x30]
    rax = v11350;

    // 0x18175757e: mov rcx, rax
    rcx = v11358;

    // 0x18175758e: imul rax, r15
    rax = t355;

    // 0x181757592: mov rdx, qword ptr [rbp - 0x130]
    rdx = v8153;

    // 0x181757599: sub rdx, rax
    rdx = t356;

    // 0x1817575a6: add rcx, rdx
    rcx = t357;

    // 0x1817575a9: mov r10, qword ptr [rbp - 0x28]
    r10 = v8212;

    // 0x1817575b1: mov rsi, qword ptr [rbp - 0x140]
    rsi = v7344;

    // 0x1817575b8: sub rsi, rax
    rsi = t358;

    // 0x1817575bb: sub rsi, rcx
    rsi = v11410;

    // 0x1817575c8: add rdx, rsi
    rdx = t359;

    // 0x1817575cf: sub rsi, rdx
    rsi = v11418;

    // 0x1817575d2: mov r9, rsi
    r9 = v11440;

    // 0x1817575df: add rsi, r9
    rsi = t360;

    // 0x1817575e2: add rax, qword ptr [rbp - 0x138]
    rax = t361;

    // 0x1817575e9: add rax, rcx
    rax = v11460;

    // 0x1817575ec: add rax, rdx
    rax = v11468;

    // 0x1817575f9: add rcx, rax
    rcx = t362;

    // 0x181757600: add rcx, rsi
    rcx = v11486;

    // 0x181757637: add rcx, qword ptr [rbp - 0x148]
    rcx = t363;

    // 0x18175763e: imul rcx, qword ptr [rbp - 0x50]
    rcx = t364;

    // 0x181757643: mov r9, qword ptr [rbp - 0x230]
    r9 = v3215;

    // 0x18175764a: mov rdx, rdi
    rdx = v11346;

    // 0x18175765d: add rdx, rcx
    rdx = t365;

    // 0x181757672: imul rcx, r15
    rcx = t366;

    // 0x181757687: imul r8, r15
    r8 = t367;

    // 0x181757695: add rdx, r8
    rdx = t368;

    // 0x181757698: imul rdx, qword ptr [rbp - 0x68]
    rdx = v11624;

    // 0x18175769d: sub r8, rdx
    r8 = t369;

    // 0x1817576aa: add rsi, r8
    rsi = t370;

    // 0x1817576b1: sub r8, rsi
    r8 = v11636;

    // 0x1817576be: add rdi, r8
    rdi = t371;

    // 0x1817576c5: sub r8, rdi
    r8 = v11658;

    // 0x1817576c8: mov r10, r8
    r10 = v11680;

    // 0x1817576d5: add r8, r10
    r8 = t372;

    // 0x1817576dc: add rcx, r9
    rcx = t373;

    // 0x1817576df: add rcx, rdx
    rcx = t374;

    // 0x1817576e2: add rcx, rsi
    rcx = v11712;

    // 0x1817576e5: add rcx, rdi
    rcx = v11720;

    // 0x1817576e8: add rcx, r8
    rcx = v11728;

    // 0x1817576eb: add rcx, qword ptr [r12]
    rcx = t375;

    // 0x1817576ef: add rax, rcx
    rax = t376;

    // 0x1817576f2: add rax, 0x64c74
    rax = t377;

    // 0x1817576ff: pop rbp
    rbp = v2057;

    // 0x1803df831: mov rsp, r12
    rsp = v10748;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9112;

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
    rcx = v9845;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10043;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v10108;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10230;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10334;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10549;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10584;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10619;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10646;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v10774;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11247;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v11327;

    // 0x180185c29: mov r15, rdx
    r15 = v11810;

    // 0x180185c2c: mov r8, rcx
    r8 = v11808;

    // 0x180185c2f: movabs r10, 0xf384325fc887ed70
    r10 = 0xf384325fc887ed70;

    // 0x180185c75: mov rax, r15
    rax = v11976;

    // 0x180185c78: imul rax, rdx
    rax = t378;

    // 0x180185c7c: mov rbp, rax
    rbp = v11996;

    // 0x180185c7f: shr rbp, 0x20
    rbp = t379;

    // 0x180185c83: mov rcx, rax
    rcx = v11996;

    // 0x180185c86: shr rcx, 0x3c
    rcx = t380;

    // 0x180185c8a: shr rbp, cl
    rbp = t381;

    // 0x180185ca1: xor rbp, rax
    rbp = t382;

    // 0x180185cae: imul rbp, rdx
    rbp = t383;

    // 0x180185cb2: xor rbp, r15
    rbp = t384;

    // 0x180185e2a: imul rax, rbp
    rax = t385;

    // 0x180185e2e: xor r14, r15
    r14 = t386;

    // 0x180185e31: xor r14, rax
    r14 = t387;

    // 0x180185e34: imul rsi, rbp
    rsi = t388;

    // 0x180185e38: xor rbx, r15
    rbx = t389;

    // 0x180185e3b: xor rbx, rsi
    rbx = t390;

    // 0x180185e3e: imul rdi, rbp
    rdi = t391;

    // 0x180185e42: xor rdi, r10
    rdi = t392;

    // 0x180185e45: imul r12, rbp
    r12 = t393;

    // 0x180185e50: neg r12
    r12 = t394;

    // 0x180185e53: mov r15, qword ptr [rax + r12]
    r15 = 0x0;

    // 0x180185e61: imul rax, rbp
    rax = t395;

    // 0x180185e6c: neg rax
    rax = t396;

    // 0x180185e6f: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185e7d: imul rax, rbp
    rax = t397;

    // 0x180185e88: neg rax
    rax = t398;

    // 0x180185e8b: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x180185e8f: imul r13, rbp
    r13 = t399;

    // 0x180185e9a: neg r13
    r13 = t400;

    // 0x180185e9d: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x180185ea1: imul r9, rbp
    r9 = t401;

    // 0x180185eac: sub rax, r9
    rax = t402;

    // 0x180185eaf: mov r8, r14
    r8 = v12079;

    // 0x180185eb2: call rax
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t403;
    *(uint8_t*)0x7fff001fee4e = t404;
    *(uint8_t*)0x7fff001fee4d = t405;
    *(uint8_t*)0x7fff001fee4c = t406;
    *(uint8_t*)0x7fff001fee4b = t407;
    *(uint8_t*)0x7fff001fee4a = t408;
    *(uint8_t*)0x7fff001fee49 = t409;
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
    *(uint8_t*)0x7fff001fee7f = t410;
    *(uint8_t*)0x7fff001fee7e = t411;
    *(uint8_t*)0x7fff001fee7d = t412;
    *(uint8_t*)0x7fff001fee7c = t413;
    *(uint8_t*)0x7fff001fee7b = t414;
    *(uint8_t*)0x7fff001fee7a = t415;
    *(uint8_t*)0x7fff001fee79 = t416;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t417;
    *(uint8_t*)0x7fff001fee26 = t418;
    *(uint8_t*)0x7fff001fee25 = t419;
    *(uint8_t*)0x7fff001fee24 = t420;
    *(uint8_t*)0x7fff001fee23 = t421;
    *(uint8_t*)0x7fff001fee22 = t422;
    *(uint8_t*)0x7fff001fee21 = t423;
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
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t424;
    *(uint8_t*)0x7fff001feebe = t425;
    *(uint8_t*)0x7fff001feebd = t426;
    *(uint8_t*)0x7fff001feebc = t427;
    *(uint8_t*)0x7fff001feebb = t428;
    *(uint8_t*)0x7fff001feeba = t429;
    *(uint8_t*)0x7fff001feeb9 = t430;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t431;
    *(uint8_t*)0x7fff001feec6 = t432;
    *(uint8_t*)0x7fff001feec5 = t433;
    *(uint8_t*)0x7fff001feec4 = t434;
    *(uint8_t*)0x7fff001feec3 = t435;
    *(uint8_t*)0x7fff001feec2 = t436;
    *(uint8_t*)0x7fff001feec1 = t437;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t438;
    *(uint8_t*)0x7fff001feee6 = t439;
    *(uint8_t*)0x7fff001feee5 = t440;
    *(uint8_t*)0x7fff001feee4 = t441;
    *(uint8_t*)0x7fff001feee3 = t442;
    *(uint8_t*)0x7fff001feee2 = t443;
    *(uint8_t*)0x7fff001feee1 = t444;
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
    *(uint8_t*)0x7fff001feeff = t445;
    *(uint8_t*)0x7fff001feefe = t446;
    *(uint8_t*)0x7fff001feefd = t447;
    *(uint8_t*)0x7fff001feefc = t448;
    *(uint8_t*)0x7fff001feefb = t449;
    *(uint8_t*)0x7fff001feefa = t450;
    *(uint8_t*)0x7fff001feef9 = t451;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t452;
    *(uint8_t*)0x7fff001fef0e = t453;
    *(uint8_t*)0x7fff001fef0d = t454;
    *(uint8_t*)0x7fff001fef0c = t455;
    *(uint8_t*)0x7fff001fef0b = t456;
    *(uint8_t*)0x7fff001fef0a = t457;
    *(uint8_t*)0x7fff001fef09 = t458;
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
    *(uint8_t*)0x7fff001fef37 = t459;
    *(uint8_t*)0x7fff001fef36 = t460;
    *(uint8_t*)0x7fff001fef35 = t461;
    *(uint8_t*)0x7fff001fef34 = t462;
    *(uint8_t*)0x7fff001fef33 = t463;
    *(uint8_t*)0x7fff001fef32 = t464;
    *(uint8_t*)0x7fff001fef31 = t465;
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
    *(uint8_t*)0x7fff001fef67 = t466;
    *(uint8_t*)0x7fff001fef66 = t467;
    *(uint8_t*)0x7fff001fef65 = t468;
    *(uint8_t*)0x7fff001fef64 = t469;
    *(uint8_t*)0x7fff001fef63 = t470;
    *(uint8_t*)0x7fff001fef62 = t471;
    *(uint8_t*)0x7fff001fef61 = t472;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t473;
    *(uint8_t*)0x7fff001fef7e = t474;
    *(uint8_t*)0x7fff001fef7d = t475;
    *(uint8_t*)0x7fff001fef7c = t476;
    *(uint8_t*)0x7fff001fef7b = t477;
    *(uint8_t*)0x7fff001fef7a = t478;
    *(uint8_t*)0x7fff001fef79 = t479;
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
    *(uint8_t*)0x7fff001fefbf = t480;
    *(uint8_t*)0x7fff001fefbe = t481;
    *(uint8_t*)0x7fff001fefbd = t482;
    *(uint8_t*)0x7fff001fefbc = t483;
    *(uint8_t*)0x7fff001fefbb = t484;
    *(uint8_t*)0x7fff001fefba = t485;
    *(uint8_t*)0x7fff001fefb9 = t486;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803fc595: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800e1860: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800e1871: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181755975: push rbp
    *(uint8_t*)0x7fff001fee37 = t480;
    *(uint8_t*)0x7fff001fee36 = t481;
    *(uint8_t*)0x7fff001fee35 = t482;
    *(uint8_t*)0x7fff001fee34 = t483;
    *(uint8_t*)0x7fff001fee33 = t484;
    *(uint8_t*)0x7fff001fee32 = t485;
    *(uint8_t*)0x7fff001fee31 = t486;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1817559ca: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xfb95d16bb449c035;

    // 0x1817559cd: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x1817559de: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xfb95d16bb449c036;

    // 0x1817559e5: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2870;

    // 0x1817559f6: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xf557af2b5a644e6;

    // 0x1817559fd: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v2900;

    // 0x181755a13: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xf557af2b5a644e5;

    // 0x181755a23: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2934;

    // 0x181755a27: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t487;
    *(uint8_t*)0x7fff001fed76 = t488;
    *(uint8_t*)0x7fff001fed75 = t489;
    *(uint8_t*)0x7fff001fed74 = t490;
    *(uint8_t*)0x7fff001fed73 = t491;
    *(uint8_t*)0x7fff001fed72 = t492;
    *(uint8_t*)0x7fff001fed71 = t493;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x181755a63: mov ebx, esi
    *(bytes<0>*)<sym> = t494;

    // 0x181755a65: and ebx, eax
    *(bytes<0>*)<sym> = t495;

    // 0x181755a67: lea r9d, [r11 + 0xfd0]
    *(bytes<0>*)<sym> = t496;

    // 0x181755a6e: and r9d, eax
    *(bytes<0>*)<sym> = t497;

    // 0x181755a78: mov ecx, r13d
    *(bytes<0>*)<sym> = t498;

    // 0x181755a7b: and ecx, eax
    *(bytes<0>*)<sym> = t499;

    // 0x181755a7d: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = t500;
    *(uint8_t*)0x7fff001fee22 = t501;
    *(uint8_t*)0x7fff001fee21 = t502;
    *(uint32_t*)0x7fff001fee20 = v3063;

    // 0x181755a80: cmp r9d, ebx
    *(bytes<0>*)<sym> = t503;

    // 0x181755a83: mov edx, r13d
    *(bytes<0>*)<sym> = t498;

    // 0x181755a86: adc edx, 0
    *(bytes<0>*)<sym> = t504;

    // 0x181755a93: and r8d, eax
    *(bytes<0>*)<sym> = t505;

    // 0x181755a9d: cmp r8d, ecx
    *(bytes<0>*)<sym> = t506;

    // 0x181755aa0: mov r8d, edx
    *(bytes<0>*)<sym> = t507;

    // 0x181755aab: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x83;
    *(uint8_t*)0x7fff001fed1e = 0x33;
    *(uint8_t*)0x7fff001fed1d = 0x70;
    *(uint8_t*)0x7fff001fed1c = 0xb3;
    *(uint8_t*)0x7fff001fed1b = 0xa7;
    *(uint8_t*)0x7fff001fed1a = 0xa;
    *(uint8_t*)0x7fff001fed19 = 0x29;
    *(uint64_t*)0x7fff001fed18 = v3150;

    // 0x181755ab7: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t508;
    *(uint8_t*)0x7fff001fecd6 = t509;
    *(uint8_t*)0x7fff001fecd5 = t510;
    *(uint8_t*)0x7fff001fecd4 = t511;
    *(uint8_t*)0x7fff001fecd3 = t512;
    *(uint8_t*)0x7fff001fecd2 = t513;
    *(uint8_t*)0x7fff001fecd1 = t514;
    *(uint64_t*)0x7fff001fecd0 = v3163;

    // 0x181755ac3: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t515;
    *(uint8_t*)0x7fff001fecce = t516;
    *(uint8_t*)0x7fff001feccd = t517;
    *(uint8_t*)0x7fff001feccc = t518;
    *(uint8_t*)0x7fff001feccb = t519;
    *(uint8_t*)0x7fff001fecca = t520;
    *(uint8_t*)0x7fff001fecc9 = t521;
    *(uint64_t*)0x7fff001fecc8 = v3176;

    // 0x181755acf: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3189;

    // 0x181755adb: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3202;

    // 0x181755ae7: mov qword ptr [rbp - 0x230], r11
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x1;
    *(uint8_t*)0x7fff001fec03 = 0x7f;
    *(uint8_t*)0x7fff001fec02 = 0xff;
    *(uint8_t*)0x7fff001fec01 = 0xb6;
    *(uint64_t*)0x7fff001fec00 = v3215;

    // 0x181755af3: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3228;

    // 0x181755aff: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3241;

    // 0x181755b0b: mov qword ptr [rbp - 0x198], r11
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3254;

    // 0x181755b17: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3267;

    // 0x181755b23: mov qword ptr [rbp - 0x1a0], r11
    *(uint8_t*)0x7fff001fec97 = t522;
    *(uint8_t*)0x7fff001fec96 = t523;
    *(uint8_t*)0x7fff001fec95 = t524;
    *(uint8_t*)0x7fff001fec94 = t525;
    *(uint8_t*)0x7fff001fec93 = t526;
    *(uint8_t*)0x7fff001fec92 = t527;
    *(uint8_t*)0x7fff001fec91 = t528;
    *(uint64_t*)0x7fff001fec90 = v3280;

    // 0x181755b32: mov qword ptr [rbp - 0x1a8], r11
    *(uint8_t*)0x7fff001fec8f = t529;
    *(uint8_t*)0x7fff001fec8e = t530;
    *(uint8_t*)0x7fff001fec8d = t531;
    *(uint8_t*)0x7fff001fec8c = t532;
    *(uint8_t*)0x7fff001fec8b = t533;
    *(uint8_t*)0x7fff001fec8a = t534;
    *(uint8_t*)0x7fff001fec89 = t535;
    *(uint64_t*)0x7fff001fec88 = v3293;

    // 0x181755b41: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3306;

    // 0x181755b50: mov qword ptr [rbp - 0x1c0], r11
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3319;

    // 0x181755b5f: mov qword ptr [rbp - 0x1b8], r11
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3332;

    // 0x181755b6e: mov qword ptr [rbp - 0x1d0], r11
    *(uint8_t*)0x7fff001fec67 = t536;
    *(uint8_t*)0x7fff001fec66 = t537;
    *(uint8_t*)0x7fff001fec65 = t538;
    *(uint8_t*)0x7fff001fec64 = t539;
    *(uint8_t*)0x7fff001fec63 = t540;
    *(uint8_t*)0x7fff001fec62 = t541;
    *(uint8_t*)0x7fff001fec61 = t542;
    *(uint64_t*)0x7fff001fec60 = v3345;

    // 0x181755b7d: mov qword ptr [rbp - 0x1d8], r11
    *(uint8_t*)0x7fff001fec5f = t543;
    *(uint8_t*)0x7fff001fec5e = t544;
    *(uint8_t*)0x7fff001fec5d = t545;
    *(uint8_t*)0x7fff001fec5c = t546;
    *(uint8_t*)0x7fff001fec5b = t547;
    *(uint8_t*)0x7fff001fec5a = t548;
    *(uint8_t*)0x7fff001fec59 = t549;
    *(uint64_t*)0x7fff001fec58 = v3358;

    // 0x181755b8c: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v3371;

    // 0x181755b9b: mov qword ptr [rbp - 0x1e8], r11
    *(uint8_t*)0x7fff001fec4f = t550;
    *(uint8_t*)0x7fff001fec4e = t551;
    *(uint8_t*)0x7fff001fec4d = t552;
    *(uint8_t*)0x7fff001fec4c = t553;
    *(uint8_t*)0x7fff001fec4b = t554;
    *(uint8_t*)0x7fff001fec4a = t555;
    *(uint8_t*)0x7fff001fec49 = t556;
    *(uint64_t*)0x7fff001fec48 = v3384;

    // 0x181755baa: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t557;
    *(uint8_t*)0x7fff001fed2e = t558;
    *(uint8_t*)0x7fff001fed2d = t559;
    *(uint8_t*)0x7fff001fed2c = t560;
    *(uint8_t*)0x7fff001fed2b = t561;
    *(uint8_t*)0x7fff001fed2a = t562;
    *(uint8_t*)0x7fff001fed29 = t563;
    *(uint64_t*)0x7fff001fed28 = v3397;

    // 0x181755bb9: mov qword ptr [rbp - 0x1f0], r11
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x60;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x4;
    *(uint64_t*)0x7fff001fec40 = v3410;

    // 0x181755bc8: mov qword ptr [rbp - 0x1e0], r11
    *(uint8_t*)0x7fff001fec57 = t564;
    *(uint8_t*)0x7fff001fec56 = t565;
    *(uint8_t*)0x7fff001fec55 = t566;
    *(uint8_t*)0x7fff001fec54 = t567;
    *(uint8_t*)0x7fff001fec53 = t568;
    *(uint8_t*)0x7fff001fec52 = t569;
    *(uint8_t*)0x7fff001fec51 = t570;
    *(uint64_t*)0x7fff001fec50 = v3423;

    // 0x181755bd7: mov qword ptr [rbp - 0x200], r11
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3436;

    // 0x181755be6: mov qword ptr [rbp - 0x1f8], r11
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3449;

    // 0x181755bf5: mov qword ptr [rbp - 0x210], r11
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v3462;

    // 0x181755c04: mov qword ptr [rbp - 0x208], r11
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v3475;

    // 0x181755c13: mov qword ptr [rbp - 0x220], r11
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v3488;

    // 0x181755c22: mov qword ptr [rbp - 0x218], r11
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v3501;

    // 0x181755c31: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3514;

    // 0x181755c40: mov qword ptr [rbp - 0x228], r11
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v3527;

    // 0x181755c55: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3542;

    // 0x181755c5c: movzx edi, r8b
    *(bytes<0>*)<sym> = t571;
    *(bytes<0>*)<sym> = t572;

    // 0x181755c84: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x69b75e03caae6898;

    // 0x181755cea: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xd1;
    *(uint8_t*)0x7fff001fedf6 = 0x7c;
    *(uint8_t*)0x7fff001fedf5 = 0x91;
    *(uint8_t*)0x7fff001fedf4 = 0x61;
    *(uint8_t*)0x7fff001fedf3 = 0xcc;
    *(uint8_t*)0x7fff001fedf2 = 0xe7;
    *(uint8_t*)0x7fff001fedf1 = 0x3;
    *(uint64_t*)0x7fff001fedf0 = v3591;

    // 0x181755d1a: mov qword ptr [rdi + r9], r10
    *(uint8_t*)0x11d7 = 0x0;
    *(uint8_t*)0x11d6 = 0x0;
    *(uint8_t*)0x11d5 = 0x0;
    *(uint8_t*)0x11d4 = 0x0;
    *(uint8_t*)0x11d3 = 0x0;
    *(uint8_t*)0x11d2 = 0x0;
    *(uint8_t*)0x11d1 = 0x0;
    *(uint64_t*)0x11d0 = v3756;

    // 0x181755d24: lea edi, [rsi + r9]
    *(bytes<0>*)<sym> = t573;

    // 0x181755d2e: and edi, r10d
    *(bytes<0>*)<sym> = t574;

    // 0x181755d34: cmp edi, r9d
    *(bytes<0>*)<sym> = t575;

    // 0x181755d3b: lea r9d, [r10 + r13]
    *(bytes<0>*)<sym> = t576;

    // 0x181755d49: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = t577;

    // 0x181755d5a: movzx r9d, r10b
    *(bytes<0>*)<sym> = t578;
    *(bytes<0>*)<sym> = t579;

    // 0x181755dc2: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3982;

    // 0x181755dcf: lea edi, [rsi + r9]
    *(bytes<0>*)<sym> = t580;

    // 0x181755dd8: and edi, eax
    *(bytes<0>*)<sym> = t581;

    // 0x181755ddd: cmp edi, r9d
    *(bytes<0>*)<sym> = t582;

    // 0x181755de4: lea r9d, [r10 + r13]
    *(bytes<0>*)<sym> = t583;

    // 0x181755df2: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = t584;

    // 0x181755e03: movzx r9d, r10b
    *(bytes<0>*)<sym> = t585;
    *(bytes<0>*)<sym> = t586;

    // 0x181755e35: lea edi, [rsi + 0x1290]
    *(bytes<0>*)<sym> = t587;

    // 0x181755e41: and edi, r10d
    *(bytes<0>*)<sym> = t588;

    // 0x181755e44: cmp edi, ebx
    *(bytes<0>*)<sym> = t589;

    // 0x181755e46: mov r9d, r13d
    *(bytes<0>*)<sym> = t498;

    // 0x181755e49: adc r9d, 0
    *(bytes<0>*)<sym> = t590;

    // 0x181755e57: and ebx, r10d
    *(bytes<0>*)<sym> = t591;

    // 0x181755e60: cmp ebx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t592;

    // 0x181755e63: mov ebx, edx
    *(bytes<0>*)<sym> = t507;

    // 0x181755e68: movzx esi, bl
    *(bytes<0>*)<sym> = t593;
    *(bytes<0>*)<sym> = t594;

    // 0x181755e89: lea esi, [rcx + rdi]
    *(bytes<0>*)<sym> = t595;

    // 0x181755e8f: and esi, r14d
    *(bytes<0>*)<sym> = t596;

    // 0x181755e95: cmp esi, edi
    *(bytes<0>*)<sym> = t597;

    // 0x181755e9b: lea edi, [r9 + r13]
    *(bytes<0>*)<sym> = t598;

    // 0x181755ea9: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = t599;

    // 0x181755eb8: movzx edi, r9b
    *(bytes<0>*)<sym> = t600;
    *(bytes<0>*)<sym> = t601;

    // 0x181755eda: lea esi, [rcx + rdi]
    *(bytes<0>*)<sym> = t602;

    // 0x181755edd: and esi, r14d
    *(bytes<0>*)<sym> = t603;

    // 0x181755ee3: cmp esi, edi
    *(bytes<0>*)<sym> = t604;

    // 0x181755ee9: lea edi, [r9 + r13]
    *(bytes<0>*)<sym> = t605;

    // 0x181755ef7: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = t606;

    // 0x181755f06: movzx edi, r9b
    *(bytes<0>*)<sym> = t607;
    *(bytes<0>*)<sym> = t608;

    // 0x181755f28: add ecx, esi
    *(bytes<0>*)<sym> = t609;

    // 0x181755f2a: and ecx, r14d
    *(bytes<0>*)<sym> = t610;

    // 0x181755f2f: cmp ecx, esi
    *(bytes<0>*)<sym> = t611;

    // 0x181755f35: lea esi, [rdi + r13]
    *(bytes<0>*)<sym> = t612;

    // 0x181755f43: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t613;

    // 0x181755f52: movzx esi, dil
    *(bytes<0>*)<sym> = t614;
    *(bytes<0>*)<sym> = t615;

    // 0x181755f60: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t616;
    *(uint8_t*)0x7fff001fee26 = t617;
    *(uint8_t*)0x7fff001fee25 = t618;
    *(uint8_t*)0x7fff001fee24 = t619;
    *(uint8_t*)0x7fff001fee23 = t620;
    *(uint8_t*)0x7fff001fee22 = t621;
    *(uint8_t*)0x7fff001fee21 = t622;
    *(uint64_t*)0x7fff001fee20 = v4563;

    // 0x181755f6e: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t623;
    *(uint8_t*)0x7fff001fedb6 = t624;
    *(uint8_t*)0x7fff001fedb5 = t625;
    *(uint8_t*)0x7fff001fedb4 = t626;
    *(uint8_t*)0x7fff001fedb3 = t627;
    *(uint8_t*)0x7fff001fedb2 = t628;
    *(uint8_t*)0x7fff001fedb1 = t629;
    *(uint64_t*)0x7fff001fedb0 = v4591;

    // 0x181755f77: lea ecx, [r11 + rsi]
    *(bytes<0>*)<sym> = t630;

    // 0x181755f7b: and ecx, r14d
    *(bytes<0>*)<sym> = t631;

    // 0x181755f80: cmp ecx, esi
    *(bytes<0>*)<sym> = t632;

    // 0x181755f86: lea esi, [rdi + r13]
    *(bytes<0>*)<sym> = t633;

    // 0x181755f94: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t634;

    // 0x181755fa3: movzx esi, dil
    *(bytes<0>*)<sym> = t635;
    *(bytes<0>*)<sym> = t636;

    // 0x181755fb1: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t637;
    *(uint8_t*)0x7fff001fedbe = t638;
    *(uint8_t*)0x7fff001fedbd = t639;
    *(uint8_t*)0x7fff001fedbc = t640;
    *(uint8_t*)0x7fff001fedbb = t641;
    *(uint8_t*)0x7fff001fedba = t642;
    *(uint8_t*)0x7fff001fedb9 = t643;
    *(uint64_t*)0x7fff001fedb8 = v4697;

    // 0x181755fba: lea r9d, [r11 + rsi]
    *(bytes<0>*)<sym> = t644;

    // 0x181755fbe: and r9d, r14d
    *(bytes<0>*)<sym> = t645;

    // 0x181755fcb: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t646;
    *(uint8_t*)0x7fff001fedce = t647;
    *(uint8_t*)0x7fff001fedcd = t648;
    *(uint8_t*)0x7fff001fedcc = t649;
    *(uint8_t*)0x7fff001fedcb = t650;
    *(uint8_t*)0x7fff001fedca = t651;
    *(uint8_t*)0x7fff001fedc9 = t652;
    *(uint64_t*)0x7fff001fedc8 = v4738;

    // 0x181755fd1: cmp r9d, esi
    *(bytes<0>*)<sym> = t653;

    // 0x181755fd7: add r13d, ecx
    *(bytes<0>*)<sym> = t654;

    // 0x181755fe4: test r13d, 0x1fffffff
    *(bytes<0>*)<sym> = t655;

    // 0x181755ff5: movzx eax, cl
    *(bytes<0>*)<sym> = t656;
    *(bytes<0>*)<sym> = t657;

    // 0x181756002: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t658;
    *(uint8_t*)0x7fff001fedee = t659;
    *(uint8_t*)0x7fff001feded = t660;
    *(uint8_t*)0x7fff001fedec = t661;
    *(uint8_t*)0x7fff001fedeb = t662;
    *(uint8_t*)0x7fff001fedea = t663;
    *(uint8_t*)0x7fff001fede9 = t664;
    *(uint64_t*)0x7fff001fede8 = v4837;

    // 0x181756041: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v4912;

    // 0x181756072: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v4974;

    // 0x1817560a0: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5034;

    // 0x1817560ce: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v5094;

    // 0x181756102: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v5156;

    // 0x181756110: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t665;
    *(uint8_t*)0x7fff001fed86 = t666;
    *(uint8_t*)0x7fff001fed85 = t667;
    *(uint8_t*)0x7fff001fed84 = t668;
    *(uint8_t*)0x7fff001fed83 = t669;
    *(uint8_t*)0x7fff001fed82 = t670;
    *(uint8_t*)0x7fff001fed81 = t671;
    *(uint64_t*)0x7fff001fed80 = v5183;

    // 0x181756117: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v3601;

    // 0x18175613c: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t672;
    *(uint8_t*)0x7fff001fede6 = t673;
    *(uint8_t*)0x7fff001fede5 = t674;
    *(uint8_t*)0x7fff001fede4 = t675;
    *(uint8_t*)0x7fff001fede3 = t676;
    *(uint8_t*)0x7fff001fede2 = t677;
    *(uint8_t*)0x7fff001fede1 = t678;
    *(uint64_t*)0x7fff001fede0 = v4241;

    // 0x181756147: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t679;
    *(uint8_t*)0x7fff001fee0e = t680;
    *(uint8_t*)0x7fff001fee0d = t681;
    *(uint8_t*)0x7fff001fee0c = t682;
    *(uint8_t*)0x7fff001fee0b = t683;
    *(uint8_t*)0x7fff001fee0a = t684;
    *(uint8_t*)0x7fff001fee09 = t685;
    *(uint64_t*)0x7fff001fee08 = v5253;

    // 0x181756160: cmp r11, rcx
    *(bytes<0>*)<sym> = t686;

    // 0x181756163: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x18175616a: mov r12d, edx
    *(bytes<0>*)<sym> = t687;

    // 0x18175616d: adc r12d, 0
    *(bytes<0>*)<sym> = t688;

    // 0x1817561a7: mov ecx, r14d
    *(bytes<0>*)<sym> = t689;

    // 0x1817561e2: mov ecx, eax
    *(bytes<0>*)<sym> = t690;

    // 0x181756207: cmp r14, rax
    *(bytes<0>*)<sym> = t691;

    // 0x18175620d: mov dword ptr [rbp - 0x84], ecx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = t692;
    *(uint32_t*)0x7fff001fedac = t693;

    // 0x18175623e: mov ecx, eax
    *(bytes<0>*)<sym> = t694;

    // 0x181756273: cmp r14, rax
    *(bytes<0>*)<sym> = t695;

    // 0x18175627a: mov dword ptr [rbp - 0xdc], edi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = t696;
    *(uint32_t*)0x7fff001fed54 = t697;

    // 0x1817562a1: mov ecx, edx
    *(bytes<0>*)<sym> = t698;

    // 0x1817562c0: mov eax, edi
    *(bytes<0>*)<sym> = t697;

    // 0x1817562d2: cmp r14, rcx
    *(bytes<0>*)<sym> = t699;

    // 0x1817562e7: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5707;

    // 0x181756300: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5724;

    // 0x181756316: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5741;

    // 0x181756332: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5758;

    // 0x18175634e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5775;

    // 0x18175635d: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = t700;
    *(uint32_t*)0x7fff001fed58 = t701;

    // 0x181756370: movzx eax, al
    *(bytes<0>*)<sym> = t702;
    *(bytes<0>*)<sym> = t703;

    // 0x181756373: and eax, ecx
    *(bytes<0>*)<sym> = t704;

    // 0x181756375: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t705;
    *(uint8_t*)0x7fff001fee26 = t706;
    *(uint8_t*)0x7fff001fee25 = t707;
    *(uint8_t*)0x7fff001fee24 = t708;
    *(uint8_t*)0x7fff001fee23 = t709;
    *(uint8_t*)0x7fff001fee22 = t710;
    *(uint8_t*)0x7fff001fee21 = t711;
    *(uint64_t*)0x7fff001fee20 = v5822;

    // 0x1817563ea: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x10a7 = 0x0;
    *(uint8_t*)0x10a6 = 0x0;
    *(uint8_t*)0x10a5 = 0x0;
    *(uint8_t*)0x10a4 = 0x0;
    *(uint8_t*)0x10a3 = 0x0;
    *(uint8_t*)0x10a2 = 0x0;
    *(uint8_t*)0x10a1 = 0x0;
    *(uint64_t*)0x10a0 = v5949;

    // 0x18175644f: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t712;
    *(uint8_t*)0x7fff001fee06 = t713;
    *(uint8_t*)0x7fff001fee05 = t714;
    *(uint8_t*)0x7fff001fee04 = t715;
    *(uint8_t*)0x7fff001fee03 = t716;
    *(uint8_t*)0x7fff001fee02 = t717;
    *(uint8_t*)0x7fff001fee01 = t718;
    *(uint64_t*)0x7fff001fee00 = v6054;

    // 0x181756469: cmp r14, rcx
    *(bytes<0>*)<sym> = t719;

    // 0x181756470: adc r9d, 0
    *(bytes<0>*)<sym> = t720;

    // 0x1817564f2: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5892;

    // 0x181756551: mov dword ptr [rbp - 0xd4], ebx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x181756591: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x801080055d27f773;

    // 0x18175659c: mov dword ptr [rbp - 0xd0], ecx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1817565bb: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t721;
    *(uint8_t*)0x7fff001fed8e = t722;
    *(uint8_t*)0x7fff001fed8d = t723;
    *(uint8_t*)0x7fff001fed8c = t724;
    *(uint8_t*)0x7fff001fed8b = t709;
    *(uint8_t*)0x7fff001fed8a = t710;
    *(uint8_t*)0x7fff001fed89 = t711;
    *(uint64_t*)0x7fff001fed88 = v6452;

    // 0x1817565eb: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6548;

    // 0x181756604: cmp rax, 0xa
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817566e8: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v6850;

    // 0x1817566f9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf671f00b2c4df049;

    // 0x181756700: mov byte ptr [rbp - 5], r10b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x181756742: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbf9646dd0e86c907;

    // 0x18175674b: mov dword ptr [rbp - 0xcc], esi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x181756794: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x243f143bdcf738b9;

    // 0x18175679d: mov dword ptr [rbp - 0xc8], edx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1817567d3: mov ecx, esi
    *(bytes<0>*)<sym> = t725;

    // 0x1817567fb: mov ecx, esi
    *(bytes<0>*)<sym> = t726;

    // 0x181756834: mov ecx, esi
    *(bytes<0>*)<sym> = t727;

    // 0x181756863: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7298;

    // 0x18175686b: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7316;

    // 0x181756882: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v7344;

    // 0x181756899: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7375;

    // 0x1817568ca: mov ecx, esi
    *(bytes<0>*)<sym> = t728;

    // 0x1817568e9: cmp r10, rcx
    *(bytes<0>*)<sym> = t729;

    // 0x181756916: mov ecx, esi
    *(bytes<0>*)<sym> = t730;

    // 0x181756925: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t731;
    *(uint8_t*)0x7fff001fecee = t732;
    *(uint8_t*)0x7fff001feced = t733;
    *(uint8_t*)0x7fff001fecec = t734;
    *(uint8_t*)0x7fff001feceb = t735;
    *(uint8_t*)0x7fff001fecea = t736;
    *(uint8_t*)0x7fff001fece9 = t737;
    *(uint64_t*)0x7fff001fece8 = v7548;

    // 0x18175692c: movzx ecx, bl
    *(bytes<0>*)<sym> = t738;
    *(bytes<0>*)<sym> = t739;

    // 0x18175692f: and r11d, ecx
    *(bytes<0>*)<sym> = t740;

    // 0x181756932: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t741;
    *(uint8_t*)0x7fff001fede6 = t742;
    *(uint8_t*)0x7fff001fede5 = t743;
    *(uint8_t*)0x7fff001fede4 = t744;
    *(uint8_t*)0x7fff001fede3 = t745;
    *(uint8_t*)0x7fff001fede2 = t746;
    *(uint8_t*)0x7fff001fede1 = t747;
    *(uint64_t*)0x7fff001fede0 = v7571;

    // 0x181756991: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t748;
    *(uint8_t*)0x7fff001fee16 = t749;
    *(uint8_t*)0x7fff001fee15 = t750;
    *(uint8_t*)0x7fff001fee14 = t751;
    *(uint8_t*)0x7fff001fee13 = t752;
    *(uint8_t*)0x7fff001fee12 = t753;
    *(uint8_t*)0x7fff001fee11 = t754;
    *(uint64_t*)0x7fff001fee10 = v7692;

    // 0x1817569e4: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7800;

    // 0x1817569fa: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x83;
    *(uint8_t*)0x7fff001fecfe = 0x33;
    *(uint8_t*)0x7fff001fecfd = 0x70;
    *(uint8_t*)0x7fff001fecfc = 0xb3;
    *(uint8_t*)0x7fff001fecfb = 0xa7;
    *(uint8_t*)0x7fff001fecfa = 0xa;
    *(uint8_t*)0x7fff001fecf9 = 0x29;
    *(uint64_t*)0x7fff001fecf8 = v7821;

    // 0x181756a08: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t755;
    *(uint8_t*)0x7fff001fee1e = t756;
    *(uint8_t*)0x7fff001fee1d = t757;
    *(uint8_t*)0x7fff001fee1c = t758;
    *(uint8_t*)0x7fff001fee1b = t759;
    *(uint8_t*)0x7fff001fee1a = t760;
    *(uint8_t*)0x7fff001fee19 = t761;
    *(uint64_t*)0x7fff001fee18 = v7842;

    // 0x181756a19: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb2d7f17f88cefc72;

    // 0x181756a20: mov byte ptr [rbp - 4], r8b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x181756a62: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x34a782a236694cf3;

    // 0x181756a6b: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v7963;

    // 0x181756aa1: mov r14d, r8d
    *(bytes<0>*)<sym> = t762;

    // 0x181756ab9: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x220682cc0c16881b;

    // 0x181756ad2: mov dword ptr [rbp - 0xc4], edi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x181756b0b: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x8b;
    *(uint8_t*)0x7fff001fed06 = 0x78;
    *(uint8_t*)0x7fff001fed05 = 0x1c;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x5c;
    *(uint8_t*)0x7fff001fed02 = 0xbd;
    *(uint8_t*)0x7fff001fed01 = 0x2a;
    *(uint64_t*)0x7fff001fed00 = v8153;

    // 0x181756b36: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8212;

    // 0x181756bc9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8385;

    // 0x181756bd4: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t763;
    *(uint8_t*)0x7fff001fee1e = t764;
    *(uint8_t*)0x7fff001fee1d = t765;
    *(uint8_t*)0x7fff001fee1c = t766;
    *(uint8_t*)0x7fff001fee1b = t767;
    *(uint8_t*)0x7fff001fee1a = t768;
    *(uint8_t*)0x7fff001fee19 = t769;
    *(uint64_t*)0x7fff001fee18 = v8402;

    // 0x181756be5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1235acfa21135df;

    // 0x181756beb: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x181756bfb: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8236;

    // 0x181756c32: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd4757a9e3af739f7;

    // 0x181756c39: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x181756c7d: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa9e8c2d08c59d3a4;

    // 0x181756c83: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x181756d00: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x101361f3f608a7c7;

    // 0x181756d47: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x42ff8c83a0cdd224;

    // 0x181756d93: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x153ab8ac85f1fa2d;

    // 0x181756dd6: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = t770;
    *(uint8_t*)0x7fff001fee46 = t771;
    *(uint8_t*)0x7fff001fee45 = t772;
    *(uint8_t*)0x7fff001fee44 = t773;
    *(uint8_t*)0x7fff001fee43 = t774;
    *(uint8_t*)0x7fff001fee42 = t775;
    *(uint8_t*)0x7fff001fee41 = t776;
    *(uint64_t*)0x7fff001fee40 = v8994;

    // 0x181756dff: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t777;
    *(uint8_t*)0x7fff001fee1e = t778;
    *(uint8_t*)0x7fff001fee1d = t779;
    *(uint8_t*)0x7fff001fee1c = t780;
    *(uint8_t*)0x7fff001fee1b = t781;
    *(uint8_t*)0x7fff001fee1a = t782;
    *(uint8_t*)0x7fff001fee19 = t783;
    *(uint64_t*)0x7fff001fee18 = v9052;

    // 0x181756e0d: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8992;

    // 0x181756e14: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t784;
    *(uint8_t*)0x7fff001feda6 = t785;
    *(uint8_t*)0x7fff001feda5 = t786;
    *(uint8_t*)0x7fff001feda4 = t787;
    *(uint8_t*)0x7fff001feda3 = t788;
    *(uint8_t*)0x7fff001feda2 = t789;
    *(uint8_t*)0x7fff001feda1 = t790;
    *(uint64_t*)0x7fff001feda0 = v9079;

    // 0x181756e22: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t791;
    *(uint8_t*)0x7fff001fee4e = t792;
    *(uint8_t*)0x7fff001fee4d = t793;
    *(uint8_t*)0x7fff001fee4c = t794;
    *(uint8_t*)0x7fff001fee4b = t795;
    *(uint8_t*)0x7fff001fee4a = t796;
    *(uint8_t*)0x7fff001fee49 = t797;
    *(uint64_t*)0x7fff001fee48 = v9112;

    // 0x181756e4a: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9165;

    // 0x181756e58: mov qword ptr [r13 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t798;
    *(uint8_t*)0x7fff001fee7e = t799;
    *(uint8_t*)0x7fff001fee7d = t800;
    *(uint8_t*)0x7fff001fee7c = t801;
    *(uint8_t*)0x7fff001fee7b = t802;
    *(uint8_t*)0x7fff001fee7a = t803;
    *(uint8_t*)0x7fff001fee79 = t804;
    *(uint64_t*)0x7fff001fee78 = v9189;

    // 0x181756ec4: mov eax, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = t693;

    // 0x181756eca: and eax, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t805;

    // 0x181756ed0: mov ecx, dword ptr [rbp - 0xdc]
    *(bytes<0>*)<sym> = t697;

    // 0x181756ed6: and ecx, eax
    *(bytes<0>*)<sym> = t806;

    // 0x181756f04: or eax, ebx
    *(bytes<0>*)<sym> = t807;

    // 0x181756f24: mov qword ptr [r8 + 0x40], rax
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v9455;

    // 0x181756f28: mov qword ptr [r8 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v9463;

    // 0x181756f5c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t808;
    *(uint8_t*)0x7fff001fedd6 = t809;
    *(uint8_t*)0x7fff001fedd5 = t810;
    *(uint8_t*)0x7fff001fedd4 = t811;
    *(uint8_t*)0x7fff001fedd3 = t812;
    *(uint8_t*)0x7fff001fedd2 = t813;
    *(uint8_t*)0x7fff001fedd1 = t814;
    *(uint64_t*)0x7fff001fedd0 = v9521;

    // 0x181756f6c: mov qword ptr [r8 + 0x58], rax
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v9555;

    // 0x181756f70: mov qword ptr [r8 + 0x60], rdx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v9563;

    // 0x181756fad: mov qword ptr [r8 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v9640;

    // 0x181756fb1: mov qword ptr [r8 + 0x70], rdx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v9648;

    // 0x181756fd1: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t815;
    *(uint8_t*)0x7fff001fedfe = t816;
    *(uint8_t*)0x7fff001fedfd = t817;
    *(uint8_t*)0x7fff001fedfc = t818;
    *(uint8_t*)0x7fff001fedfb = t819;
    *(uint8_t*)0x7fff001fedfa = t820;
    *(uint8_t*)0x7fff001fedf9 = t821;
    *(uint64_t*)0x7fff001fedf8 = v9686;

    // 0x18175702b: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9779;

    // 0x18175704a: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9823;

    // 0x181757055: mov qword ptr [r8 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t822;
    *(uint8_t*)0x7fff001feebe = t823;
    *(uint8_t*)0x7fff001feebd = t824;
    *(uint8_t*)0x7fff001feebc = t825;
    *(uint8_t*)0x7fff001feebb = t826;
    *(uint8_t*)0x7fff001feeba = t827;
    *(uint8_t*)0x7fff001feeb9 = t828;
    *(uint64_t*)0x7fff001feeb8 = v9845;

    // 0x181757103: mov qword ptr [r8 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t829;
    *(uint8_t*)0x7fff001feec6 = t830;
    *(uint8_t*)0x7fff001feec5 = t831;
    *(uint8_t*)0x7fff001feec4 = t832;
    *(uint8_t*)0x7fff001feec3 = t833;
    *(uint8_t*)0x7fff001feec2 = t834;
    *(uint8_t*)0x7fff001feec1 = t835;
    *(uint64_t*)0x7fff001feec0 = v10043;

    // 0x18175714f: mov qword ptr [r8 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v10108;

    // 0x181757193: mov qword ptr [r8 + 0x90], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v10176;

    // 0x18175719a: mov qword ptr [r8 + 0x98], rdx
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint64_t*)0x7fff001feed8 = v10184;

    // 0x1817571b9: mov qword ptr [r8 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t836;
    *(uint8_t*)0x7fff001feee6 = t837;
    *(uint8_t*)0x7fff001feee5 = t838;
    *(uint8_t*)0x7fff001feee4 = t839;
    *(uint8_t*)0x7fff001feee3 = t840;
    *(uint8_t*)0x7fff001feee2 = t841;
    *(uint8_t*)0x7fff001feee1 = t842;
    *(uint64_t*)0x7fff001feee0 = v10230;

    // 0x181757205: mov qword ptr [r8 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t843;
    *(uint8_t*)0x7fff001feefe = t844;
    *(uint8_t*)0x7fff001feefd = t845;
    *(uint8_t*)0x7fff001feefc = t846;
    *(uint8_t*)0x7fff001feefb = t847;
    *(uint8_t*)0x7fff001feefa = t848;
    *(uint8_t*)0x7fff001feef9 = t849;
    *(uint64_t*)0x7fff001feef8 = v10334;

    // 0x1817572b5: mov qword ptr [r8 + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = t850;
    *(uint8_t*)0x7fff001fef06 = t851;
    *(uint8_t*)0x7fff001fef05 = t852;
    *(uint8_t*)0x7fff001fef04 = t853;
    *(uint8_t*)0x7fff001fef03 = t854;
    *(uint8_t*)0x7fff001fef02 = t855;
    *(uint8_t*)0x7fff001fef01 = t856;
    *(uint64_t*)0x7fff001fef00 = v10504;

    // 0x1817572ee: mov qword ptr [r8 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t857;
    *(uint8_t*)0x7fff001fef0e = t858;
    *(uint8_t*)0x7fff001fef0d = t859;
    *(uint8_t*)0x7fff001fef0c = t860;
    *(uint8_t*)0x7fff001fef0b = t861;
    *(uint8_t*)0x7fff001fef0a = t862;
    *(uint8_t*)0x7fff001fef09 = t863;
    *(uint64_t*)0x7fff001fef08 = v10549;

    // 0x18175730d: mov qword ptr [r8 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t864;
    *(uint8_t*)0x7fff001fef36 = t865;
    *(uint8_t*)0x7fff001fef35 = t866;
    *(uint8_t*)0x7fff001fef34 = t867;
    *(uint8_t*)0x7fff001fef33 = t868;
    *(uint8_t*)0x7fff001fef32 = t869;
    *(uint8_t*)0x7fff001fef31 = t870;
    *(uint64_t*)0x7fff001fef30 = v10584;

    // 0x18175732c: mov qword ptr [r8 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t871;
    *(uint8_t*)0x7fff001fef3e = t872;
    *(uint8_t*)0x7fff001fef3d = t873;
    *(uint8_t*)0x7fff001fef3c = t874;
    *(uint8_t*)0x7fff001fef3b = t875;
    *(uint8_t*)0x7fff001fef3a = t876;
    *(uint8_t*)0x7fff001fef39 = t877;
    *(uint64_t*)0x7fff001fef38 = v10619;

    // 0x18175735c: mov qword ptr [r8 + 0x120], r12
    *(uint8_t*)0x7fff001fef67 = t878;
    *(uint8_t*)0x7fff001fef66 = t879;
    *(uint8_t*)0x7fff001fef65 = t880;
    *(uint8_t*)0x7fff001fef64 = t881;
    *(uint8_t*)0x7fff001fef63 = t882;
    *(uint8_t*)0x7fff001fef62 = t883;
    *(uint8_t*)0x7fff001fef61 = t884;
    *(uint64_t*)0x7fff001fef60 = v10646;

    // 0x181757376: mov qword ptr [r8 + 0x128], rax
    *(uint64_t*)0x7fff001fef68 = v10710;

    // 0x18175737d: mov qword ptr [r8 + 0x130], rdx
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v10718;

    // 0x1817573db: mov qword ptr [r12 + 0x138], rdi
    *(uint8_t*)0x7fff001fef7f = t885;
    *(uint8_t*)0x7fff001fef7e = t886;
    *(uint8_t*)0x7fff001fef7d = t887;
    *(uint8_t*)0x7fff001fef7c = t888;
    *(uint8_t*)0x7fff001fef7b = t889;
    *(uint8_t*)0x7fff001fef7a = t890;
    *(uint8_t*)0x7fff001fef79 = t891;
    *(uint64_t*)0x7fff001fef78 = v10774;

    // 0x1817573e3: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v10823;

    // 0x18175740e: mov qword ptr [r12 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v10831;

    // 0x181757429: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v10917;

    // 0x181757431: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v10925;

    // 0x181757455: cmp al, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x18175745d: cmp dl, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x181757515: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11247;

    // 0x181757564: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v11327;

    // 0x181757603: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t892;
    *(uint8_t*)0x7fff001fefde = t893;
    *(uint8_t*)0x7fff001fefdd = t894;
    *(uint8_t*)0x7fff001fefdc = t895;
    *(uint8_t*)0x7fff001fefdb = t896;
    *(uint8_t*)0x7fff001fefda = t897;
    *(uint8_t*)0x7fff001fefd9 = t898;
    *(uint64_t*)0x7fff001fefd8 = v11498;

    // 0x181757625: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v11528;

    // 0x181757660: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t899;
    *(uint8_t*)0x7fff001fefee = t900;
    *(uint8_t*)0x7fff001fefed = t901;
    *(uint8_t*)0x7fff001fefec = t902;
    *(uint8_t*)0x7fff001fefeb = t903;
    *(uint8_t*)0x7fff001fefea = t904;
    *(uint8_t*)0x7fff001fefe9 = t905;
    *(uint64_t*)0x7fff001fefe8 = v11583;

    // 0x1803df834: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xf8;
    *(uint64_t*)0x7fff001fee38 = 0x1803df839;

    // 0x1803df841: call 0x180185c19
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xf8;
    *(uint64_t*)0x7fff001feff8 = 0x1803df846;

    // 0x180185c19: push r15
    *(uint8_t*)0x7fff001feff7 = t906;
    *(uint8_t*)0x7fff001feff6 = t907;
    *(uint8_t*)0x7fff001feff5 = t908;
    *(uint8_t*)0x7fff001feff4 = t909;
    *(uint8_t*)0x7fff001feff3 = t910;
    *(uint8_t*)0x7fff001feff2 = t911;
    *(uint8_t*)0x7fff001feff1 = t912;
    *(uint64_t*)0x7fff001feff0 = v11816;

    // 0x180185c1b: push r14
    *(uint8_t*)0x7fff001fefef = t913;
    *(uint8_t*)0x7fff001fefee = t914;
    *(uint8_t*)0x7fff001fefed = t915;
    *(uint8_t*)0x7fff001fefec = t916;
    *(uint8_t*)0x7fff001fefeb = t917;
    *(uint8_t*)0x7fff001fefea = t918;
    *(uint8_t*)0x7fff001fefe9 = t919;
    *(uint64_t*)0x7fff001fefe8 = v11820;

    // 0x180185c1d: push r13
    *(uint8_t*)0x7fff001fefe7 = t920;
    *(uint8_t*)0x7fff001fefe6 = t921;
    *(uint8_t*)0x7fff001fefe5 = t922;
    *(uint8_t*)0x7fff001fefe4 = t923;
    *(uint8_t*)0x7fff001fefe3 = t924;
    *(uint8_t*)0x7fff001fefe2 = t925;
    *(uint8_t*)0x7fff001fefe1 = t926;
    *(uint64_t*)0x7fff001fefe0 = v11840;

    // 0x180185c1f: push r12
    *(uint8_t*)0x7fff001fefdf = t927;
    *(uint8_t*)0x7fff001fefde = t928;
    *(uint8_t*)0x7fff001fefdd = t929;
    *(uint8_t*)0x7fff001fefdc = t930;
    *(uint8_t*)0x7fff001fefdb = t931;
    *(uint8_t*)0x7fff001fefda = t932;
    *(uint8_t*)0x7fff001fefd9 = t933;
    *(uint64_t*)0x7fff001fefd8 = v11830;

    // 0x180185c21: push rsi
    *(uint8_t*)0x7fff001fefd7 = t934;
    *(uint8_t*)0x7fff001fefd6 = t935;
    *(uint8_t*)0x7fff001fefd5 = t936;
    *(uint8_t*)0x7fff001fefd4 = t937;
    *(uint8_t*)0x7fff001fefd3 = t938;
    *(uint8_t*)0x7fff001fefd2 = t939;
    *(uint8_t*)0x7fff001fefd1 = t940;
    *(uint64_t*)0x7fff001fefd0 = v11836;

    // 0x180185c22: push rdi
    *(uint8_t*)0x7fff001fefcf = t941;
    *(uint8_t*)0x7fff001fefce = t942;
    *(uint8_t*)0x7fff001fefcd = t943;
    *(uint8_t*)0x7fff001fefcc = t944;
    *(uint8_t*)0x7fff001fefcb = t945;
    *(uint8_t*)0x7fff001fefca = t946;
    *(uint8_t*)0x7fff001fefc9 = t947;
    *(uint64_t*)0x7fff001fefc8 = v11794;

    // 0x180185c23: push rbp
    *(uint8_t*)0x7fff001fefc7 = t948;
    *(uint8_t*)0x7fff001fefc6 = t949;
    *(uint8_t*)0x7fff001fefc5 = t950;
    *(uint8_t*)0x7fff001fefc4 = t951;
    *(uint8_t*)0x7fff001fefc3 = t952;
    *(uint8_t*)0x7fff001fefc2 = t953;
    *(uint8_t*)0x7fff001fefc1 = t954;
    *(uint64_t*)0x7fff001fefc0 = v11850;

    // 0x180185c24: push rbx
    *(uint8_t*)0x7fff001fefbf = t955;
    *(uint8_t*)0x7fff001fefbe = t956;
    *(uint8_t*)0x7fff001fefbd = t957;
    *(uint8_t*)0x7fff001fefbc = t958;
    *(uint8_t*)0x7fff001fefbb = t959;
    *(uint8_t*)0x7fff001fefba = t960;
    *(uint8_t*)0x7fff001fefb9 = t961;
    *(uint64_t*)0x7fff001fefb8 = v11828;

    // 0x180185cb5: test r8, r8
    *(bytes<0>*)<sym> = v11978;

    // 0x180185cb8: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = t962;
    *(uint8_t*)0x7fff001fef9e = t963;
    *(uint8_t*)0x7fff001fef9d = t964;
    *(uint8_t*)0x7fff001fef9c = t965;
    *(uint8_t*)0x7fff001fef9b = t966;
    *(uint8_t*)0x7fff001fef9a = t967;
    *(uint8_t*)0x7fff001fef99 = t968;
    *(uint64_t*)0x7fff001fef98 = v11978;

    // 0x180185eb2: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x18;
    *(uint8_t*)0x7fff001fef69 = 0x5e;
    *(uint64_t*)0x7fff001fef68 = 0x180185eb4;

    // 0xa7a9e26ed394751e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t969;
    *(uint8_t*)0xa7a9e26ed394751e = t969;

    // 0xa7a9e26ed3947520: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t970;
    *(uint8_t*)0xa7a9e26ed394751e = t970;

    // 0xa7a9e26ed3947522: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t971;
    *(uint8_t*)0xa7a9e26ed394751e = t971;

    // 0xa7a9e26ed3947524: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t972;
    *(uint8_t*)0xa7a9e26ed394751e = t972;

    // 0xa7a9e26ed3947526: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t973;
    *(uint8_t*)0xa7a9e26ed394751e = t973;

    // 0xa7a9e26ed3947528: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t974;
    *(uint8_t*)0xa7a9e26ed394751e = t974;

    // 0xa7a9e26ed394752a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t975;
    *(uint8_t*)0xa7a9e26ed394751e = t975;

    // 0xa7a9e26ed394752c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t976;
    *(uint8_t*)0xa7a9e26ed394751e = t976;

    // 0xa7a9e26ed394752e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t977;
    *(uint8_t*)0xa7a9e26ed394751e = t977;

    // 0xa7a9e26ed3947530: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t978;
    *(uint8_t*)0xa7a9e26ed394751e = t978;

    // 0xa7a9e26ed3947532: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t979;
    *(uint8_t*)0xa7a9e26ed394751e = t979;

    // 0xa7a9e26ed3947534: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t980;
    *(uint8_t*)0xa7a9e26ed394751e = t980;

    // 0xa7a9e26ed3947536: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t981;
    *(uint8_t*)0xa7a9e26ed394751e = t981;

    // 0xa7a9e26ed3947538: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t982;
    *(uint8_t*)0xa7a9e26ed394751e = t982;

    // 0xa7a9e26ed394753a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t983;
    *(uint8_t*)0xa7a9e26ed394751e = t983;

    // 0xa7a9e26ed394753c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t984;
    *(uint8_t*)0xa7a9e26ed394751e = t984;

    // 0xa7a9e26ed394753e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t985;
    *(uint8_t*)0xa7a9e26ed394751e = t985;

    // 0xa7a9e26ed3947540: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t986;
    *(uint8_t*)0xa7a9e26ed394751e = t986;

    // 0xa7a9e26ed3947542: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t987;
    *(uint8_t*)0xa7a9e26ed394751e = t987;

    // 0xa7a9e26ed3947544: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t988;
    *(uint8_t*)0xa7a9e26ed394751e = t988;

    // 0xa7a9e26ed3947546: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t989;
    *(uint8_t*)0xa7a9e26ed394751e = t989;

    // 0xa7a9e26ed3947548: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t990;
    *(uint8_t*)0xa7a9e26ed394751e = t990;

    // 0xa7a9e26ed394754a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t991;
    *(uint8_t*)0xa7a9e26ed394751e = t991;

    // 0xa7a9e26ed394754c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t992;
    *(uint8_t*)0xa7a9e26ed394751e = t992;

    // 0xa7a9e26ed394754e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t993;
    *(uint8_t*)0xa7a9e26ed394751e = t993;

    // 0xa7a9e26ed3947550: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t994;
    *(uint8_t*)0xa7a9e26ed394751e = t994;

    // 0xa7a9e26ed3947552: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t995;
    *(uint8_t*)0xa7a9e26ed394751e = t995;

    // 0xa7a9e26ed3947554: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t996;
    *(uint8_t*)0xa7a9e26ed394751e = t996;

    // 0xa7a9e26ed3947556: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t997;
    *(uint8_t*)0xa7a9e26ed394751e = t997;

    // 0xa7a9e26ed3947558: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t998;
    *(uint8_t*)0xa7a9e26ed394751e = t998;

    // 0xa7a9e26ed394755a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t999;
    *(uint8_t*)0xa7a9e26ed394751e = t999;

    // 0xa7a9e26ed394755c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1000;
    *(uint8_t*)0xa7a9e26ed394751e = t1000;

    // 0xa7a9e26ed394755e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1001;
    *(uint8_t*)0xa7a9e26ed394751e = t1001;

    // 0xa7a9e26ed3947560: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1002;
    *(uint8_t*)0xa7a9e26ed394751e = t1002;

    // 0xa7a9e26ed3947562: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1003;
    *(uint8_t*)0xa7a9e26ed394751e = t1003;

    // 0xa7a9e26ed3947564: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1004;
    *(uint8_t*)0xa7a9e26ed394751e = t1004;

    // 0xa7a9e26ed3947566: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1005;
    *(uint8_t*)0xa7a9e26ed394751e = t1005;

    // 0xa7a9e26ed3947568: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1006;
    *(uint8_t*)0xa7a9e26ed394751e = t1006;

    // 0xa7a9e26ed394756a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1007;
    *(uint8_t*)0xa7a9e26ed394751e = t1007;

    // 0xa7a9e26ed394756c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1008;
    *(uint8_t*)0xa7a9e26ed394751e = t1008;

    // 0xa7a9e26ed394756e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1009;
    *(uint8_t*)0xa7a9e26ed394751e = t1009;
```
