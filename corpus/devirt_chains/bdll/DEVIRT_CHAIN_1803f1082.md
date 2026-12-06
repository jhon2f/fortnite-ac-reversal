# Devirtualized pseudocode — chain bdll_1803f1082

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f1082` |
| seed | `0x248ef5d189631596` |
| insns_emulated | `4000` |
| expected_insns | `1539` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x25792f9778baf1e8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1468 |
| raw mem_writes | 6535 |
| stmts after lifting | 3393 |
| constant-only writes before fold | 1752 |
| constant-only writes after fold  | 1752 |
| byte-stores coalesced | 267 |
| stmts killed by DCE | 1061 |
| CSE duplicate RHS avoided | 31 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7e6a7927c2e718f1
   rdx = 0x2000000
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x25792f9778baf1ea
```

## CSE common sub-expressions

```
    t1 = (v2809 * v2794)
    t2 = (v2794 * v2870)
    t3 = (v2872 + v2887)
    t4 = (v3790 ^ v3788)
    t5 = (v3792 * v3788)
    t6 = (v3803 >> 0x3c)
    t7 = (v3829 >> 0x38)
    t8 = zext<?>(v3840)
    t9 = (v3833 >> (zext<64>(extract<7:0>(v3805)) & 0x3f))
   t10 = (v3843 ^ v3799)
   t11 = (v3850 * v3788)
   t12 = (v3865 ^ v3863)
   t13 = (v3867 * v3863)
   t14 = (v3878 >> 0x3c)
   t15 = (v3887 >> 0x38)
   t16 = zext<?>(v3900)
   t17 = (v3893 >> (zext<64>(extract<7:0>(v3880)) & 0x3f))
   t18 = (v3903 ^ v3874)
   t19 = (v3910 * v3863)
   t20 = (v3917 ^ v3861)
   t21 = (v3928 ^ v3921)
   t22 = (v3939 ^ v3937)
   t23 = (v3952 * v3937)
   t24 = (v3963 >> 0x3c)
   t25 = (v3972 >> 0x38)
   t26 = zext<?>(v3987)
   t27 = (v3980 >> (zext<64>(extract<7:0>(v3965)) & 0x3f))
   t28 = (v3990 ^ v3959)
   t29 = (v3997 * v3937)
   t30 = (v4004 ^ v3861)
   t31 = (v4026 ^ v4019)
   t32 = (v4028 | v3930)
   t33 = concat(0x0, ((v4062 == 1) ? 0x1 : 0x0))
   t34 = (v3786 ^ v4066)
   t35 = (v4068 * v4066)
   t36 = (v4079 >> 0x3c)
   t37 = (v4088 >> 0x38)
   t38 = zext<?>(v4099)
   t39 = (v4092 >> (zext<64>(extract<7:0>(v4081)) & 0x3f))
   t40 = (v4102 ^ v4075)
   t41 = (v4109 * v4066)
   t42 = concat(0x0, (0x1 & ((v4062 == 1) ? 0x1 : 0x0)))
   t43 = (v4116 ^ v3861)
   t44 = concat(0x0, ((v4144 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v4151)
   t46 = zext<?>(v4154)
   t47 = (v4565 | v4683)
   t48 = (v4685 | v4676)
   t49 = (v4710 * v4692)
   t50 = (v4716 + v4712)
   t51 = (v4726 | v4683)
   t52 = (v4746 * v4728)
   t53 = (v4752 + v4748)
   t54 = (v4754 * v2055)
   t55 = (v4960 - v4953)
   t56 = (v4962 + v4970)
   t57 = (v5002 - v4984)
   t58 = (v5012 - v4953)
   t59 = (v5020 + v4970)
   t60 = (v4972 - v4984)
   t61 = (v4953 + v4928)
   t62 = (v5044 + v4984)
   t63 = (v5036 - v5062)
   t64 = (v5052 + v5062)
   t65 = (v5486 - v5477)
   t66 = (v5496 + v5488)
   t67 = (v5523 + v5525)
   t68 = (v5516 + v5527)
   t69 = (v5535 - v5477)
   t70 = (v5543 - v5510)
   t71 = (v5559 + v5551)
   t72 = (v5498 - v5510)
   t73 = (v5477 + v5577)
   t74 = (v5579 + v5510)
   t75 = (v5569 - v5595)
   t76 = (v5587 + v5595)
   t77 = (v5644 + v5527)
   t78 = (v5484 - v5661)
   t79 = (v5668 + v5676)
   t80 = (v5651 - v5661)
   t81 = (v5694 - v5688)
   t82 = (v5721 + v5713)
   t83 = (v5678 - v5688)
   t84 = (v5741 + v5577)
   t85 = (v5688 + v5760)
   t86 = (v5731 - v5776)
   t87 = (v5768 + v5776)
   t88 = zext<?>(v6451)
   t89 = zext<?>(v6454)
   t90 = zext<?>(v6462)
   t91 = zext<?>(v6465)
   t92 = (v6473 >> 0x15)
   t93 = zext<?>(v6482)
   t94 = zext<?>(v6485)
   t95 = zext<?>(v6501)
   t96 = zext<?>(v6504)
   t97 = (v6505 << 0x15)
   t98 = (v6515 | v6466)
   t99 = zext<?>(v6529)
  t100 = (v6537 >> 0x2a)
  t101 = zext<?>(v6546)
  t102 = zext<?>(v6549)
  t103 = zext<?>(v6567)
  t104 = zext<?>(v6570)
  t105 = (v6571 << 0x2a)
  t106 = (v6522 & v6588)
  t107 = (v6590 | v6581)
  t108 = zext<?>(v6604)
  t109 = (v6612 >> 0x3f)
  t110 = concat(extract<63:8>(v6581), (((~(v6623) & ~(v6627)) == 1) ? 0x1 : 0x0))
  t111 = concat(extract<63:8>(v6581), ((((~(v6623) & ~(v6627)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v6614)))
  t112 = zext<?>(v6639)
  t113 = (v6640 << 0x3f)
  t114 = ((extract<0:0>((v6597 >> 0x3f)) == 0) ? v6597 : (v6597 & (v6597 - 0x8000000000000000)))
  t115 = (v6650 | v6642)
  t116 = concat(extract<63:8>(v6642), 0x0)
  t117 = concat(extract<63:8>(v6642), 0x1)
  t118 = (v6668 - v6652)
  t119 = zext<?>(v6697)
  t120 = zext<?>(v6742)
  t121 = zext<?>(v6757)
  t122 = zext<?>(v6772)
  t123 = concat(extract<63:16>(v6758), (extract<15:0>(v6757) + zext<?>(v6798)))
  t124 = zext<?>(v6812)
  t125 = zext<?>(v6821)
  t126 = zext<?>(v6829)
  t127 = zext<?>(v6844)
  t128 = zext<?>(v6849)
  t129 = concat(0x0, ((v6866 == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v6874)
  t131 = (v6883 << 0x15)
  t132 = (v6885 | v6850)
  t133 = concat(0x0, ((v6911 == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v6915)
  t135 = zext<?>(v6923)
  t136 = zext<?>(v6934)
  t137 = (v6892 & v6942)
  t138 = (v6924 << 0x2a)
  t139 = (v6944 | v6951)
  t140 = concat(extract<63:8>(v6951), ((v6970 == 1) ? 0x1 : 0x0))
  t141 = concat(0x0, (((v6866 == 1) ? 0x1 : 0x0) & ((v6970 == 1) ? 0x1 : 0x0)))
  t142 = concat(0x0, ((((v6866 == 1) ? 0x1 : 0x0) & ((v6970 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v6614)))
  t143 = zext<?>(v6989)
  t144 = (v6990 << 0x3f)
  t145 = ((extract<0:0>((v6958 >> 0x3f)) == 0) ? v6958 : (v6958 & (v6958 - 0x8000000000000000)))
  t146 = (v7000 | v6992)
  t147 = (v7040 - v7002)
  t148 = (v7002 - v7022)
  t149 = (v7032 - v7066)
  t150 = (v7078 + v7070)
  t151 = (v7090 + v7066)
  t152 = zext<?>(v7106)
  t153 = zext<?>(v7114)
  t154 = zext<?>(v7119)
  t155 = zext<?>(v7128)
  t156 = zext<?>(v7137)
  t157 = zext<?>(v7142)
  t158 = zext<?>(v7150)
  t159 = zext<?>(v7158)
  t160 = (v7094 + v2782)
  t161 = (v7166 + 0xfffffffffffffec0)
  t162 = -(v7094)
  t163 = zext<?>(v7188)
  t164 = zext<?>(v7196)
  t165 = zext<?>(v7204)
  t166 = concat(extract<63:16>(v7205), (extract<15:0>(v7204) + zext<?>(v7214)))
  t167 = concat(extract<63:16>(v7197), ((extract<15:0>(v7196) + extract<15:0>(v7188)) + zext<?>(v7230)))
  t168 = zext<?>(v7244)
  t169 = zext<?>(v7253)
  t170 = zext<?>(v7261)
  t171 = zext<?>(v7278)
  t172 = zext<?>(v7287)
  t173 = zext<?>(v7300)
  t174 = zext<?>(v7320)
  t175 = zext<?>(v7323)
  t176 = zext<?>(v7331)
  t177 = zext<?>(v7334)
  t178 = (v7342 >> 0x1d)
  t179 = zext<?>(v7351)
  t180 = zext<?>(v7354)
  t181 = zext<?>(v7370)
  t182 = zext<?>(v7381)
  t183 = (v7371 << 0x1d)
  t184 = (v7389 | v7335)
  t185 = (v7403 >> 0x3a)
  t186 = concat(extract<63:8>(v7405), (extract<7:0>(v7405) + zext<?>(v7414)))
  t187 = (v7428 & v7396)
  t188 = zext<?>(v7438)
  t189 = (v7439 << 0x3a)
  t190 = (v7430 | v7441)
  t191 = (v7464 - v7448)
  t192 = (v7480 + v7472)
  t193 = (v7494 - v7448)
  t194 = (v7490 + v7448)
  t195 = (v7496 - v7490)
  t196 = concat(v6437, v6438, v6439, v6440, v6838, v6839, v6840, v6841)
  t197 = (v7669 + v7318)
  t198 = (v7686 + v7676)
  t199 = -(v7676)
  t200 = (v7702 + v2782)
  t201 = (v7710 + 0xfffffffffffffe20)
  t202 = (v7726 + v7718)
  t203 = (v7694 - v7736)
  t204 = (v7748 + v7740)
  t205 = (v8168 * v8170)
  t206 = (v8189 * v8187)
  t207 = (v8206 * v8170)
  t208 = (v8170 ^ v8228)
  t209 = (v8230 * v8228)
  t210 = (v8241 >> 0x3c)
  t211 = concat(extract<63:8>(v8213), 0xb8)
  t212 = (v8250 >> 0x38)
  t213 = zext<?>(v8261)
  t214 = (v8254 >> (zext<64>(extract<7:0>(v8243)) & 0x3f))
  t215 = (v8264 ^ v8237)
  t216 = (v8271 * v8228)
  t217 = (v8278 ^ v3861)
  t218 = (v8317 - v8309)
  t219 = (v8327 + v8319)
  t220 = (v8329 * v4155)
  t221 = concat(extract<63:8>(v8319), 0x20)
  t222 = (v8337 + v8309)
  t223 = (v8411 - v8385)
  t224 = (v8425 - v8385)
  t225 = (v8427 - v8421)
  t226 = (v8443 + v8435)
  t227 = concat(extract<63:8>(v8435), 0x78)
  t228 = (v8530 + v8385)
  t229 = (v8540 - v8385)
  t230 = (v8542 - v8421)
  t231 = (v8566 - v8532)
  t232 = (v8588 + v8580)
  t233 = (v8532 + v4796)
  t234 = (v8614 + v8606)
  t235 = (v8649 * v2794)
  t236 = (v8656 * v4728)
  t237 = (v8660 + v2811)
  t238 = (v8696 - v7806)
  t239 = (v7806 + v8191)
  t240 = (v8757 - v8747)
  t241 = (v8785 + v8764)
  t242 = (v8282 - v8821)
  t243 = (v8831 + v8823)
  t244 = (v8772 + v8843)
  t245 = (v8871 - v8858)
  t246 = (v8873 * v8881)
  t247 = (v8925 + v8957)
  t248 = (v8965 * v8957)
  t249 = (v8967 + v8925)
  t250 = (v8971 - v8961)
  t251 = (v8979 * v8881)
  t252 = (v8833 * v8881)
  t253 = (v9105 * v9043)
  t254 = (v9043 | v8841)
  t255 = -(v8957)
  t256 = (v9200 - v8961)
  t257 = (v9219 - v8991)
  t258 = (v9238 + v9246)
  t259 = (v9060 + v8821)
  t260 = (v8404 - v9283)
  t261 = (v9310 + v9302)
  t262 = -(v9326)
  t263 = (v9328 - v9336)
  t264 = (v9338 - v9346)
  t265 = (v9368 - v9336)
  t266 = (v9376 - v9346)
  t267 = (v9384 - v9358)
  t268 = (v9275 - v8961)
  t269 = (v9421 - v8991)
  t270 = (v9429 - v9406)
  t271 = (v9095 - v9113)
  t272 = (v9483 + v9475)
  t273 = (v9475 - v9493)
  t274 = (v9516 + v9508)
  t275 = (v9554 * v9556)
  t276 = (v9564 + v9172)
  t277 = (v9571 - v9558)
  t278 = (v9587 + v9579)
  t279 = (v9558 + v9597)
  t280 = (v9164 + v9601)
  t281 = (v9552 - v9601)
  t282 = (v9172 + v4809)
  t283 = (v9619 - v9558)
  t284 = (v9627 - v9597)
  t285 = (v9694 * v9556)
  t286 = (v9700 - v9696)
  t287 = (v9692 - v9696)
  t288 = (v9724 - v9720)
  t289 = (v9702 + v4835)
  t290 = (v9740 - v9720)
  t291 = (v9696 + v9758)
  t292 = (v9760 + v9720)
  t293 = (v9848 - v8747)
  t294 = (v9850 - v9858)
  t295 = (v9876 - v9868)
  t296 = (v9886 + v9888)
  t297 = (v9860 - v9888)
  t298 = (v9878 - v9888)
  t299 = (v9890 + v9358)
  t300 = (v9898 - v9358)
  t301 = (v9906 - v9358)
  t302 = (v10033 * v4692)
  t303 = (v10039 + v10035)
  t304 = (v10041 * v10049)
  t305 = (v10096 * v9128)
  t306 = (v10072 - v10108)
  t307 = (v10141 - v10104)
  t308 = (v10149 + v10159)
  t309 = (v10151 - v10159)
  t310 = (v10116 - v10159)
  t311 = (v10230 * v4728)
  t312 = concat(extract<63:8>(v9888), 0x78)
  t313 = zext<?>(v10266)
  t314 = (v10285 + v9758)
  t315 = zext<?>(v10334)
  t316 = (v10442 - v10444)
  t317 = (v10464 + v10456)
  t318 = (v10484 + v10476)
  t319 = (v10506 + v10498)
  t320 = (v10531 - v10533)
  t321 = (v10559 + v8961)
  t322 = (v10567 + v8991)
  t323 = (v10575 + v10533)
  t324 = (v10684 + v4796)
  t325 = (v10704 + v10702)
  t326 = (v10747 + v9113)
  t327 = (v10755 + v9493)
  t328 = (v10795 + v10787)
  t329 = (v10797 + v8628)
  t330 = (v10855 * v11027)
  t331 = (v11033 >> 0x20)
  t332 = (v11042 >> 0x3c)
  t333 = (v11035 >> (zext<64>(extract<7:0>(v11044)) & 0x3f))
  t334 = (v11051 ^ v11029)
  t335 = (v11062 * v11027)
  t336 = (v11069 ^ v11023)
  t337 = (v11060 * v11073)
  t338 = -(v11080)
  t339 = (v11058 * v11073)
  t340 = -(v11096)
  t341 = (v11122 * v11073)
  t342 = (v11128 ^ v11124)
  t343 = (v11021 << (zext<64>(extract<7:0>(v11130)) & 0x3f))
  t344 = (v11162 * v11073)
  t345 = (v11168 ^ v11023)
  t346 = (v11170 ^ v11164)
  t347 = (v11184 * v11073)
  t348 = (v11190 - v11186)
  t349 = extract<63:56>(v2059)
  t350 = extract<55:48>(v2059)
  t351 = extract<47:40>(v2059)
  t352 = extract<39:32>(v2059)
  t353 = extract<31:24>(v2059)
  t354 = extract<23:16>(v2059)
  t355 = extract<15:8>(v2059)
  t356 = extract<63:56>(v2050)
  t357 = extract<55:48>(v2050)
  t358 = extract<47:40>(v2050)
  t359 = extract<39:32>(v2050)
  t360 = extract<31:24>(v2050)
  t361 = extract<23:16>(v2050)
  t362 = extract<15:8>(v2050)
  t363 = extract<63:56>(v2056)
  t364 = extract<55:48>(v2056)
  t365 = extract<47:40>(v2056)
  t366 = extract<39:32>(v2056)
  t367 = extract<31:24>(v2056)
  t368 = extract<23:16>(v2056)
  t369 = extract<15:8>(v2056)
  t370 = extract<63:56>(v2048)
  t371 = extract<55:48>(v2048)
  t372 = extract<47:40>(v2048)
  t373 = extract<39:32>(v2048)
  t374 = extract<31:24>(v2048)
  t375 = extract<23:16>(v2048)
  t376 = extract<15:8>(v2048)
  t377 = extract<63:56>(v2049)
  t378 = extract<55:48>(v2049)
  t379 = extract<47:40>(v2049)
  t380 = extract<39:32>(v2049)
  t381 = extract<31:24>(v2049)
  t382 = extract<23:16>(v2049)
  t383 = extract<15:8>(v2049)
  t384 = extract<63:56>(v2055)
  t385 = extract<55:48>(v2055)
  t386 = extract<47:40>(v2055)
  t387 = extract<39:32>(v2055)
  t388 = extract<31:24>(v2055)
  t389 = extract<23:16>(v2055)
  t390 = extract<15:8>(v2055)
  t391 = extract<63:56>(v2054)
  t392 = extract<55:48>(v2054)
  t393 = extract<47:40>(v2054)
  t394 = extract<39:32>(v2054)
  t395 = extract<31:24>(v2054)
  t396 = extract<23:16>(v2054)
  t397 = extract<15:8>(v2054)
  t398 = extract<63:56>(v2051)
  t399 = extract<55:48>(v2051)
  t400 = extract<47:40>(v2051)
  t401 = extract<39:32>(v2051)
  t402 = extract<31:24>(v2051)
  t403 = extract<23:16>(v2051)
  t404 = extract<15:8>(v2051)
  t405 = extract<63:56>(v2247)
  t406 = extract<55:48>(v2247)
  t407 = extract<47:40>(v2247)
  t408 = extract<39:32>(v2247)
  t409 = extract<31:24>(v2247)
  t410 = extract<23:16>(v2247)
  t411 = extract<15:8>(v2247)
  t412 = extract<63:56>(v2058)
  t413 = extract<55:48>(v2058)
  t414 = extract<47:40>(v2058)
  t415 = extract<39:32>(v2058)
  t416 = extract<31:24>(v2058)
  t417 = extract<23:16>(v2058)
  t418 = extract<15:8>(v2058)
  t419 = extract<63:56>(v2053)
  t420 = extract<55:48>(v2053)
  t421 = extract<47:40>(v2053)
  t422 = extract<39:32>(v2053)
  t423 = extract<31:24>(v2053)
  t424 = extract<23:16>(v2053)
  t425 = extract<15:8>(v2053)
  t426 = extract<63:56>(v2057)
  t427 = extract<55:48>(v2057)
  t428 = extract<47:40>(v2057)
  t429 = extract<39:32>(v2057)
  t430 = extract<31:24>(v2057)
  t431 = extract<23:16>(v2057)
  t432 = extract<15:8>(v2057)
  t433 = extract<63:56>(v2794)
  t434 = extract<55:48>(v2794)
  t435 = extract<47:40>(v2794)
  t436 = extract<39:32>(v2794)
  t437 = extract<31:24>(v2794)
  t438 = extract<23:16>(v2794)
  t439 = extract<15:8>(v2794)
  t440 = extract<63:56>(v2811)
  t441 = extract<55:48>(v2811)
  t442 = extract<47:40>(v2811)
  t443 = extract<39:32>(v2811)
  t444 = extract<31:24>(v2811)
  t445 = extract<23:16>(v2811)
  t446 = extract<15:8>(v2811)
  t447 = extract<63:56>(v2872)
  t448 = extract<55:48>(v2872)
  t449 = extract<47:40>(v2872)
  t450 = extract<39:32>(v2872)
  t451 = extract<31:24>(v2872)
  t452 = extract<23:16>(v2872)
  t453 = extract<15:8>(v2872)
  t454 = extract<63:56>(v2889)
  t455 = extract<55:48>(v2889)
  t456 = extract<47:40>(v2889)
  t457 = extract<39:32>(v2889)
  t458 = extract<31:24>(v2889)
  t459 = extract<23:16>(v2889)
  t460 = extract<15:8>(v2889)
  t461 = extract<63:56>(v2904)
  t462 = extract<55:48>(v2904)
  t463 = extract<47:40>(v2904)
  t464 = extract<39:32>(v2904)
  t465 = extract<31:24>(v2904)
  t466 = extract<23:16>(v2904)
  t467 = extract<15:8>(v2904)
  t468 = extract<31:0>(v3805)
  t469 = extract<31:0>(v3880)
  t470 = extract<63:56>(v3786)
  t471 = extract<55:48>(v3786)
  t472 = extract<47:40>(v3786)
  t473 = extract<39:32>(v3786)
  t474 = extract<31:24>(v3786)
  t475 = extract<23:16>(v3786)
  t476 = extract<15:8>(v3786)
  t477 = extract<31:0>(v3965)
  t478 = extract<63:56>(v3861)
  t479 = extract<55:48>(v3861)
  t480 = extract<47:40>(v3861)
  t481 = extract<39:32>(v3861)
  t482 = extract<31:24>(v3861)
  t483 = extract<23:16>(v3861)
  t484 = extract<15:8>(v3861)
  t485 = extract<31:0>(v4081)
  t486 = (v4129 - v4136)
  t487 = (0x1 & ((v4062 == 1) ? 0x1 : 0x0))
  t488 = zext<?>(v4150)
  t489 = (extract<31:0>(v4148) & v4151)
  t490 = extract<63:56>(v4155)
  t491 = extract<55:48>(v4155)
  t492 = extract<47:40>(v4155)
  t493 = extract<39:32>(v4155)
  t494 = extract<31:24>(v4154)
  t495 = extract<23:16>(v4154)
  t496 = extract<15:8>(v4154)
  t497 = extract<63:56>(v4692)
  t498 = extract<55:48>(v4692)
  t499 = extract<47:40>(v4692)
  t500 = extract<39:32>(v4692)
  t501 = extract<31:24>(v4692)
  t502 = extract<23:16>(v4692)
  t503 = extract<15:8>(v4692)
  t504 = extract<63:56>(v4728)
  t505 = extract<55:48>(v4728)
  t506 = extract<47:40>(v4728)
  t507 = extract<39:32>(v4728)
  t508 = extract<31:24>(v4728)
  t509 = extract<23:16>(v4728)
  t510 = extract<15:8>(v4728)
  t511 = extract<63:56>(v4781)
  t512 = extract<55:48>(v4781)
  t513 = extract<47:40>(v4781)
  t514 = extract<39:32>(v4781)
  t515 = extract<31:24>(v4781)
  t516 = extract<23:16>(v4781)
  t517 = extract<15:8>(v4781)
  t518 = extract<63:56>(v4809)
  t519 = extract<55:48>(v4809)
  t520 = extract<47:40>(v4809)
  t521 = extract<39:32>(v4809)
  t522 = extract<31:24>(v4809)
  t523 = extract<23:16>(v4809)
  t524 = extract<15:8>(v4809)
  t525 = extract<63:56>(v4835)
  t526 = extract<55:48>(v4835)
  t527 = extract<47:40>(v4835)
  t528 = extract<39:32>(v4835)
  t529 = extract<31:24>(v4835)
  t530 = extract<23:16>(v4835)
  t531 = extract<15:8>(v4835)
  t532 = extract<63:56>(v4848)
  t533 = extract<55:48>(v4848)
  t534 = extract<47:40>(v4848)
  t535 = extract<39:32>(v4848)
  t536 = extract<31:24>(v4848)
  t537 = extract<23:16>(v4848)
  t538 = extract<15:8>(v4848)
  t539 = extract<63:56>(v4861)
  t540 = extract<55:48>(v4861)
  t541 = extract<47:40>(v4861)
  t542 = extract<39:32>(v4861)
  t543 = extract<31:24>(v4861)
  t544 = extract<23:16>(v4861)
  t545 = extract<15:8>(v4861)
  t546 = extract<63:56>(v4876)
  t547 = extract<55:48>(v4876)
  t548 = extract<47:40>(v4876)
  t549 = extract<39:32>(v4876)
  t550 = extract<31:24>(v4876)
  t551 = extract<23:16>(v4876)
  t552 = extract<15:8>(v4876)
  t553 = extract<63:56>(v4902)
  t554 = extract<55:48>(v4902)
  t555 = extract<47:40>(v4902)
  t556 = extract<39:32>(v4902)
  t557 = extract<31:24>(v4902)
  t558 = extract<23:16>(v4902)
  t559 = extract<15:8>(v4902)
  t560 = extract<31:0>(v6449)
  t561 = (v6451 & 0x1fffff)
  t562 = extract<31:0>((0x1c + v6449))
  t563 = (v6462 & 0x1fffff)
  t564 = extract<31:0>(v6475)
  t565 = (v6482 & 0x1fffff)
  t566 = (v6465 - v6454)
  t567 = (v6501 + zext<?>(v6495))
  t568 = (v6504 & 0x1fffff)
  t569 = extract<31:0>(v6539)
  t570 = (v6546 & 0x1fffff)
  t571 = (v6529 - v6485)
  t572 = (v6567 + zext<?>(v6561))
  t573 = (v6570 & 0x1fffff)
  t574 = (v6549 - v6604)
  t575 = ((((~(v6623) & ~(v6627)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v6614))
  t576 = zext<?>(v6638)
  t577 = (extract<31:0>(v4876) * 0xd9d33dff)
  t578 = (v6697 & 0x7ffff)
  t579 = (v6697 >> 0x13)
  t580 = extract<31:0>(v6804)
  t581 = (v6812 << 0x13)
  t582 = (v6821 | v6772)
  t583 = extract<31:24>(v6829)
  t584 = extract<23:16>(v6829)
  t585 = extract<15:8>(v6829)
  t586 = extract<31:0>((0x20 + v6449))
  t587 = (v6844 & 0x1fffff)
  t588 = (v6849 - 0x20)
  t589 = (extract<31:0>(v6475) + extract<31:0>(v6872))
  t590 = (v6874 & 0x1fffff)
  t591 = (extract<31:0>(v6913) & extract<31:0>(v6872))
  t592 = (v6915 + extract<31:0>(v6539))
  t593 = (v6923 | v6874)
  t594 = (v6934 & 0x1fffff)
  t595 = ((((v6866 == 1) ? 0x1 : 0x0) & ((v6970 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v6614))
  t596 = zext<?>(v6988)
  t597 = (v6829 & extract<31:0>(v7104))
  t598 = extract<31:0>((v7054 + v7104))
  t599 = (v7114 - v7106)
  t600 = (v7119 - v7106)
  t601 = extract<31:0>(v7104)
  t602 = (v7137 & 0x7ffff)
  t603 = (v7114 & 0x7ffff)
  t604 = (v7128 & 0x7ffff)
  t605 = (extract<31:0>(v7104) >> 0x13)
  t606 = (v6829 >> 0x13)
  t607 = (v7106 >> 0x12)
  t608 = (v7150 - v7158)
  t609 = (v7150 - v7142)
  t610 = (extract<31:0>(v7236) - extract<31:0>(v7220))
  t611 = (v7244 << 0x13)
  t612 = (v7253 | v7158)
  t613 = (0x652de2f5 - v7261)
  t614 = (v7278 + 0xda521d0b)
  t615 = (v7287 + v7261)
  t616 = extract<31:24>(v7300)
  t617 = extract<23:16>(v7300)
  t618 = extract<15:8>(v7300)
  t619 = extract<7:0>(v7300)
  t620 = extract<31:0>(v7318)
  t621 = (v7320 & 0x1fffffff)
  t622 = extract<31:0>((0x20 + v7318))
  t623 = (v7331 & 0x1fffffff)
  t624 = extract<31:0>(v7344)
  t625 = (v7351 & 0x1fffffff)
  t626 = (v7334 - v7323)
  t627 = (extract<31:0>(v7344) + zext<?>(v7364))
  t628 = (v7370 & 0x1fffffff)
  t629 = (v7381 - v7354)
  t630 = (extract<7:0>(v7405) + zext<?>(v7414))
  t631 = zext<?>(v7437)
  t632 = extract<63:56>(v8172)
  t633 = extract<55:48>(v8172)
  t634 = extract<47:40>(v8172)
  t635 = extract<39:32>(v8172)
  t636 = extract<31:24>(v8172)
  t637 = extract<23:16>(v8172)
  t638 = extract<15:8>(v8172)
  t639 = extract<63:56>(v8191)
  t640 = extract<55:48>(v8191)
  t641 = extract<47:40>(v8191)
  t642 = extract<39:32>(v8191)
  t643 = extract<31:24>(v8191)
  t644 = extract<23:16>(v8191)
  t645 = extract<15:8>(v8191)
  t646 = extract<63:56>(v8213)
  t647 = extract<55:48>(v8213)
  t648 = extract<47:40>(v8213)
  t649 = extract<39:32>(v8213)
  t650 = extract<31:24>(v8213)
  t651 = extract<23:16>(v8213)
  t652 = extract<15:8>(v8213)
  t653 = extract<31:0>(v8243)
  t654 = extract<63:56>(v8628)
  t655 = extract<55:48>(v8628)
  t656 = extract<47:40>(v8628)
  t657 = extract<39:32>(v8628)
  t658 = extract<31:24>(v8628)
  t659 = extract<23:16>(v8628)
  t660 = extract<15:8>(v8628)
  t661 = extract<63:56>(v8664)
  t662 = extract<55:48>(v8664)
  t663 = extract<47:40>(v8664)
  t664 = extract<39:32>(v8664)
  t665 = extract<31:24>(v8664)
  t666 = extract<23:16>(v8664)
  t667 = extract<15:8>(v8664)
  t668 = extract<63:56>(v8698)
  t669 = extract<55:48>(v8698)
  t670 = extract<47:40>(v8698)
  t671 = extract<39:32>(v8698)
  t672 = extract<31:24>(v8698)
  t673 = extract<23:16>(v8698)
  t674 = extract<15:8>(v8698)
  t675 = extract<63:56>(v8734)
  t676 = extract<55:48>(v8734)
  t677 = extract<47:40>(v8734)
  t678 = extract<39:32>(v8734)
  t679 = extract<31:24>(v8734)
  t680 = extract<23:16>(v8734)
  t681 = extract<15:8>(v8734)
  t682 = extract<63:56>(v8843)
  t683 = extract<55:48>(v8843)
  t684 = extract<47:40>(v8843)
  t685 = extract<39:32>(v8843)
  t686 = extract<31:24>(v8843)
  t687 = extract<23:16>(v8843)
  t688 = extract<15:8>(v8843)
  t689 = extract<63:56>(v8858)
  t690 = extract<55:48>(v8858)
  t691 = extract<47:40>(v8858)
  t692 = extract<39:32>(v8858)
  t693 = extract<31:24>(v8858)
  t694 = extract<23:16>(v8858)
  t695 = extract<15:8>(v8858)
  t696 = extract<63:56>(v8883)
  t697 = extract<55:48>(v8883)
  t698 = extract<47:40>(v8883)
  t699 = extract<39:32>(v8883)
  t700 = extract<31:24>(v8883)
  t701 = extract<23:16>(v8883)
  t702 = extract<15:8>(v8883)
  t703 = extract<63:56>(v9113)
  t704 = extract<55:48>(v9113)
  t705 = extract<47:40>(v9113)
  t706 = extract<39:32>(v9113)
  t707 = extract<31:24>(v9113)
  t708 = extract<23:16>(v9113)
  t709 = extract<15:8>(v9113)
  t710 = extract<63:56>(v9128)
  t711 = extract<55:48>(v9128)
  t712 = extract<47:40>(v9128)
  t713 = extract<39:32>(v9128)
  t714 = extract<31:24>(v9128)
  t715 = extract<23:16>(v9128)
  t716 = extract<15:8>(v9128)
  t717 = extract<63:56>(v8961)
  t718 = extract<55:48>(v8961)
  t719 = extract<47:40>(v8961)
  t720 = extract<39:32>(v8961)
  t721 = extract<31:24>(v8961)
  t722 = extract<23:16>(v8961)
  t723 = extract<15:8>(v8961)
  t724 = extract<63:56>(v8991)
  t725 = extract<55:48>(v8991)
  t726 = extract<47:40>(v8991)
  t727 = extract<39:32>(v8991)
  t728 = extract<31:24>(v8991)
  t729 = extract<23:16>(v8991)
  t730 = extract<15:8>(v8991)
  t731 = extract<63:56>(v9248)
  t732 = extract<55:48>(v9248)
  t733 = extract<47:40>(v9248)
  t734 = extract<39:32>(v9248)
  t735 = extract<31:24>(v9248)
  t736 = extract<23:16>(v9248)
  t737 = extract<15:8>(v9248)
  t738 = extract<63:56>(v9283)
  t739 = extract<55:48>(v9283)
  t740 = extract<47:40>(v9283)
  t741 = extract<39:32>(v9283)
  t742 = extract<31:24>(v9283)
  t743 = extract<23:16>(v9283)
  t744 = extract<15:8>(v9283)
  t745 = extract<63:56>(v9406)
  t746 = extract<55:48>(v9406)
  t747 = extract<47:40>(v9406)
  t748 = extract<39:32>(v9406)
  t749 = extract<31:24>(v9406)
  t750 = extract<23:16>(v9406)
  t751 = extract<15:8>(v9406)
  t752 = extract<63:56>(v9493)
  t753 = extract<55:48>(v9493)
  t754 = extract<47:40>(v9493)
  t755 = extract<39:32>(v9493)
  t756 = extract<31:24>(v9493)
  t757 = extract<23:16>(v9493)
  t758 = extract<15:8>(v9493)
  t759 = extract<63:56>(v9671)
  t760 = extract<55:48>(v9671)
  t761 = extract<47:40>(v9671)
  t762 = extract<39:32>(v9671)
  t763 = extract<31:24>(v9671)
  t764 = extract<23:16>(v9671)
  t765 = extract<15:8>(v9671)
  t766 = extract<63:56>(v9802)
  t767 = extract<55:48>(v9802)
  t768 = extract<47:40>(v9802)
  t769 = extract<39:32>(v9802)
  t770 = extract<31:24>(v9802)
  t771 = extract<23:16>(v9802)
  t772 = extract<15:8>(v9802)
  t773 = extract<63:56>(v9988)
  t774 = extract<55:48>(v9988)
  t775 = extract<47:40>(v9988)
  t776 = extract<39:32>(v9988)
  t777 = extract<31:24>(v9988)
  t778 = extract<23:16>(v9988)
  t779 = extract<15:8>(v9988)
  t780 = extract<63:56>(v10020)
  t781 = extract<55:48>(v10020)
  t782 = extract<47:40>(v10020)
  t783 = extract<39:32>(v10020)
  t784 = extract<31:24>(v10020)
  t785 = extract<23:16>(v10020)
  t786 = extract<15:8>(v10020)
  t787 = extract<63:56>(v10051)
  t788 = extract<55:48>(v10051)
  t789 = extract<47:40>(v10051)
  t790 = extract<39:32>(v10051)
  t791 = extract<31:24>(v10051)
  t792 = extract<23:16>(v10051)
  t793 = extract<15:8>(v10051)
  t794 = extract<63:56>(v10211)
  t795 = extract<55:48>(v10211)
  t796 = extract<47:40>(v10211)
  t797 = extract<39:32>(v10211)
  t798 = extract<31:24>(v10211)
  t799 = extract<23:16>(v10211)
  t800 = extract<15:8>(v10211)
  t801 = extract<31:0>(v10264)
  t802 = extract<63:56>(v10287)
  t803 = extract<55:48>(v10287)
  t804 = extract<47:40>(v10287)
  t805 = extract<39:32>(v10287)
  t806 = extract<31:24>(v10287)
  t807 = extract<23:16>(v10287)
  t808 = extract<15:8>(v10287)
  t809 = extract<63:56>(v10599)
  t810 = extract<55:48>(v10599)
  t811 = extract<47:40>(v10599)
  t812 = extract<39:32>(v10599)
  t813 = extract<31:24>(v10599)
  t814 = extract<23:16>(v10599)
  t815 = extract<15:8>(v10599)
  t816 = extract<63:56>(v10714)
  t817 = extract<55:48>(v10714)
  t818 = extract<47:40>(v10714)
  t819 = extract<39:32>(v10714)
  t820 = extract<31:24>(v10714)
  t821 = extract<23:16>(v10714)
  t822 = extract<15:8>(v10714)
  t823 = extract<63:56>(v10861)
  t824 = extract<55:48>(v10861)
  t825 = extract<47:40>(v10861)
  t826 = extract<39:32>(v10861)
  t827 = extract<31:24>(v10861)
  t828 = extract<23:16>(v10861)
  t829 = extract<15:8>(v10861)
  t830 = extract<63:56>(v10865)
  t831 = extract<55:48>(v10865)
  t832 = extract<47:40>(v10865)
  t833 = extract<39:32>(v10865)
  t834 = extract<31:24>(v10865)
  t835 = extract<23:16>(v10865)
  t836 = extract<15:8>(v10865)
  t837 = extract<63:56>(v10885)
  t838 = extract<55:48>(v10885)
  t839 = extract<47:40>(v10885)
  t840 = extract<39:32>(v10885)
  t841 = extract<31:24>(v10885)
  t842 = extract<23:16>(v10885)
  t843 = extract<15:8>(v10885)
  t844 = extract<63:56>(v10881)
  t845 = extract<55:48>(v10881)
  t846 = extract<47:40>(v10881)
  t847 = extract<39:32>(v10881)
  t848 = extract<31:24>(v10881)
  t849 = extract<23:16>(v10881)
  t850 = extract<15:8>(v10881)
  t851 = extract<63:56>(v10839)
  t852 = extract<55:48>(v10839)
  t853 = extract<47:40>(v10839)
  t854 = extract<39:32>(v10839)
  t855 = extract<31:24>(v10839)
  t856 = extract<23:16>(v10839)
  t857 = extract<15:8>(v10839)
  t858 = extract<63:56>(v10895)
  t859 = extract<55:48>(v10895)
  t860 = extract<47:40>(v10895)
  t861 = extract<39:32>(v10895)
  t862 = extract<31:24>(v10895)
  t863 = extract<23:16>(v10895)
  t864 = extract<15:8>(v10895)
  t865 = extract<63:56>(v10873)
  t866 = extract<55:48>(v10873)
  t867 = extract<47:40>(v10873)
  t868 = extract<39:32>(v10873)
  t869 = extract<31:24>(v10873)
  t870 = extract<23:16>(v10873)
  t871 = extract<15:8>(v10873)
  t872 = -(v11021)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180da3193: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180efbeed: mov rbp, rsp
    rbp = v2770;

    // 0x180efbef7: mov r13, r12
    r13 = v2673;

    // 0x180efbefa: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180efbf06: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x180efbf18: imul rax, rcx
    rax = t1;

    // 0x180efbf51: imul rcx, rax
    rcx = t2;

    // 0x180efbf60: lea rdi, [rcx + rax]
    rdi = t3;

    // 0x180efbf68: mov rax, rdx
    rax = v2857;

    // 0x180efbf6b: imul rax, rdi
    rax = v2889;

    // 0x180efbf98: mov rax, rsi
    rax = v2807;

    // 0x180efbfa2: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180efbfb4: mov r11, rdx
    r11 = v2981;

    // 0x180efbfc8: mov rdi, rcx
    rdi = v2994;

    // 0x180efbfcb: mov rbx, rcx
    rbx = v2994;

    // 0x180efbfce: xor rdi, rsi
    rdi = v3009;

    // 0x180efbfd5: mov rdx, rdi
    rdx = v3022;

    // 0x180efbfde: mov r12, rax
    r12 = v2966;

    // 0x180efbfe7: mov r8, rdi
    r8 = v3022;

    // 0x180efbff5: xor r8, rdi
    r8 = v3022;

    // 0x180efbff8: mov r9, r8
    r9 = v3074;

    // 0x180efc005: mov r10, rbx
    r10 = v3013;

    // 0x180efc008: xor r10, r8
    r10 = v3083;

    // 0x180efc00f: mov rdx, r10
    rdx = v3094;

    // 0x180efc016: mov rdi, r10
    rdi = v3094;

    // 0x180efc03c: mov r8, rbx
    r8 = v3013;

    // 0x180efc03f: mov r15, rbx
    r15 = v3013;

    // 0x180efc049: xor r8, rsi
    r8 = v3149;

    // 0x180efc050: mov rdx, r8
    rdx = v3173;

    // 0x180efc057: mov r10, r8
    r10 = v3173;

    // 0x180efc076: xor r10, r8
    r10 = v3173;

    // 0x180efc0a6: mov rdi, r15
    rdi = v3153;

    // 0x180efc0a9: xor rdi, rsi
    rdi = v3273;

    // 0x180efc0b0: mov rdx, rdi
    rdx = v3284;

    // 0x180efc0b7: mov r8, rdi
    r8 = v3284;

    // 0x180efc0c5: xor r8, rdi
    r8 = v3284;

    // 0x180efc0e1: mov r8, rax
    r8 = v3352;

    // 0x180efc0fc: mov rdi, rax
    rdi = v3358;

    // 0x180efc0ff: mov r9, rax
    r9 = v3358;

    // 0x180efc102: xor rdi, rdx
    rdi = v3362;

    // 0x180efc109: mov rsi, rdi
    rsi = v3375;

    // 0x180efc121: mov rax, rdi
    rax = v3375;

    // 0x180efc140: mov r10, r9
    r10 = v3366;

    // 0x180efc143: xor r10, r8
    r10 = v3448;

    // 0x180efc14a: mov rsi, r10
    rsi = v3459;

    // 0x180efc151: mov rbx, r10
    rbx = v3459;

    // 0x180efc170: mov r10, rax
    r10 = v3499;

    // 0x180efc1a4: mov rdi, r9
    rdi = v3366;

    // 0x180efc1a7: xor rdi, rdx
    rdi = v3563;

    // 0x180efc1ae: mov rsi, rdi
    rsi = v3585;

    // 0x180efc1b5: mov r8, rdi
    r8 = v3585;

    // 0x180efc1d1: mov rax, r10
    rax = v3521;

    // 0x180efc203: mov r8, r9
    r8 = v3366;

    // 0x180efc206: xor r8, rdi
    r8 = v3685;

    // 0x180efc20d: mov rsi, r8
    rsi = v3696;

    // 0x180efc214: mov r10, r8
    r10 = v3696;

    // 0x180efc24c: mov rdx, qword ptr [r13 + 0xf0]
    rdx = v2247;

    // 0x180efc25d: mov r8, rdx
    r8 = v3786;

    // 0x180efc260: xor r8, rdi
    r8 = t4;

    // 0x180efc263: imul r8, rdi
    r8 = t5;

    // 0x180efc267: mov rsi, r8
    rsi = v3799;

    // 0x180efc26a: shr rsi, 0x3c
    rsi = t6;

    // 0x180efc277: mov r9, r8
    r9 = v3799;

    // 0x180efc27c: shr r9, cl
    r9 = t7;

    // 0x180efc27f: mov ecx, esi
    rcx = t8;

    // 0x180efc281: shr r9, cl
    r9 = t9;

    // 0x180efc284: xor r9, r8
    r9 = t10;

    // 0x180efc287: imul r9, rdi
    r9 = t11;

    // 0x180efc28b: mov r11, r9
    r11 = v3857;

    // 0x180efc298: mov r8, rdx
    r8 = v3786;

    // 0x180efc29b: xor r8, rdi
    r8 = t12;

    // 0x180efc29e: imul r8, rdi
    r8 = t13;

    // 0x180efc2a2: mov rsi, r8
    rsi = v3874;

    // 0x180efc2a5: shr rsi, 0x3c
    rsi = t14;

    // 0x180efc2a9: mov r10, r8
    r10 = v3874;

    // 0x180efc2b1: shr r10, cl
    r10 = t15;

    // 0x180efc2b4: mov ecx, esi
    rcx = t16;

    // 0x180efc2b6: shr r10, cl
    r10 = t17;

    // 0x180efc2b9: xor r10, r8
    r10 = t18;

    // 0x180efc2bc: imul r10, rdi
    r10 = t19;

    // 0x180efc2c0: xor r10, r11
    r10 = t20;

    // 0x180efc2cd: xor rdi, r10
    rdi = t21;

    // 0x180efc2da: mov r10, rdx
    r10 = v3786;

    // 0x180efc2e4: xor r10, r8
    r10 = t22;

    // 0x180efc2e7: imul r10, r8
    r10 = t23;

    // 0x180efc2eb: mov rsi, r10
    rsi = v3959;

    // 0x180efc2ee: shr rsi, 0x3c
    rsi = t24;

    // 0x180efc2f2: mov rbx, r10
    rbx = v3959;

    // 0x180efc2ff: shr rbx, cl
    rbx = t25;

    // 0x180efc302: mov ecx, esi
    rcx = t26;

    // 0x180efc304: shr rbx, cl
    rbx = t27;

    // 0x180efc307: xor rbx, r10
    rbx = t28;

    // 0x180efc30a: imul rbx, r8
    rbx = t29;

    // 0x180efc315: xor rbx, r11
    rbx = t30;

    // 0x180efc322: xor rcx, rbx
    rcx = t31;

    // 0x180efc328: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2857;

    // 0x180efc332: or rcx, rdi
    rcx = t32;

    // 0x180efc335: sete al
    rax = t33;

    // 0x180efc342: xor rdx, rdi
    rdx = t34;

    // 0x180efc345: imul rdx, rdi
    rdx = t35;

    // 0x180efc349: mov rsi, rdx
    rsi = v4075;

    // 0x180efc34c: shr rsi, 0x3c
    rsi = t36;

    // 0x180efc350: mov r10, rdx
    r10 = v4075;

    // 0x180efc356: shr r10, cl
    r10 = t37;

    // 0x180efc359: mov ecx, esi
    rcx = t38;

    // 0x180efc35b: shr r10, cl
    r10 = t39;

    // 0x180efc35e: xor r10, rdx
    r10 = t40;

    // 0x180efc361: imul r10, rdi
    r10 = t41;

    // 0x180efc367: and cl, al
    rcx = t42;

    // 0x180efc369: xor r10, r11
    r10 = t43;

    // 0x180efc37e: sete al
    rax = t44;

    // 0x180efc381: movzx ecx, cl
    rcx = t45;

    // 0x180efc384: and eax, ecx
    rax = t46;

    // 0x180efc394: mov r11, qword ptr [rbp - 0x90]
    r11 = v2981;

    // 0x180efc39b: mov rdi, r11
    rdi = v4175;

    // 0x180efc39e: xor rdi, rsi
    rdi = v4173;

    // 0x180efc3a5: mov r8, rdi
    r8 = v4186;

    // 0x180efc3b7: mov r9, rdi
    r9 = v4186;

    // 0x180efc3d6: mov rdi, r11
    rdi = v4175;

    // 0x180efc3d9: xor rdi, rsi
    rdi = v4258;

    // 0x180efc3e0: mov r8, rdi
    r8 = v4269;

    // 0x180efc3e7: mov r10, rdi
    r10 = v4269;

    // 0x180efc3ff: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2936;

    // 0x180efc425: mov r10, r11
    r10 = v4175;

    // 0x180efc428: xor r10, rdi
    r10 = v4350;

    // 0x180efc42f: mov r8, r10
    r8 = v4361;

    // 0x180efc436: mov r12, r10
    r12 = v4361;

    // 0x180efc47a: mov r12, r11
    r12 = v4175;

    // 0x180efc47d: xor r12, r10
    r12 = v4453;

    // 0x180efc484: mov r8, r12
    r8 = v4464;

    // 0x180efc48b: mov r13, r12
    r13 = v4464;

    // 0x180efc4bc: mov rsi, rcx
    rsi = v4536;

    // 0x180efc4c6: or r14, r15
    r14 = v3784;

    // 0x180efc4c9: mov r15, qword ptr [rbp - 0x130]
    r15 = v3550;

    // 0x180efc4d0: or r15, r14
    r15 = v4563;

    // 0x180efc4d3: mov r13, qword ptr [rbp - 0x80]
    r13 = v3037;

    // 0x180efc4da: mov rax, qword ptr [rbp - 0x20]
    rax = v2968;

    // 0x180efc4e0: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3430;

    // 0x180efc4e6: mov r12, rax
    r12 = v4576;

    // 0x180efc504: or rcx, rdi
    rcx = v4607;

    // 0x180efc512: or rdx, rsi
    rdx = v4543;

    // 0x180efc51c: or rcx, rdx
    rcx = v4651;

    // 0x180efc51f: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4155;

    // 0x180efc523: or r15, rdi
    r15 = t47;

    // 0x180efc526: or r15, rcx
    r15 = t48;

    // 0x180efc53a: imul rdx, r15
    rdx = t49;

    // 0x180efc548: add rsi, rdx
    rsi = t50;

    // 0x180efc54b: mov rdx, rcx
    rdx = v4676;

    // 0x180efc54e: or rdx, rdi
    rdx = t51;

    // 0x180efc562: imul rcx, rdx
    rcx = t52;

    // 0x180efc570: add rdx, rcx
    rdx = t53;

    // 0x180efc573: mov rdi, qword ptr [rbp - 0x120]
    rdi = v2673;

    // 0x180efc590: imul rdx, qword ptr [rdi + 0xa0]
    rdx = t54;

    // 0x180efc59f: mov rcx, qword ptr [rdi]
    rcx = v2710;

    // 0x180efc5a9: mov rax, qword ptr [rdi + 0x38]
    rax = v2050;

    // 0x180efc5b4: mov rax, qword ptr [rdi + 0x50]
    rax = v2234;

    // 0x180efc5bf: mov rcx, qword ptr [rdi + 0x78]
    rcx = v2048;

    // 0x180efc5ca: mov rax, qword ptr [rdi + 0x80]
    rax = v2049;

    // 0x180efc5d8: mov rax, qword ptr [rdi + 0xb8]
    rax = v2054;

    // 0x180efc5e6: mov rbx, qword ptr [rdi + 0xc0]
    rbx = v2398;

    // 0x180efc5ed: mov rax, qword ptr [rdi + 0xc8]
    rax = v2051;

    // 0x180efc609: mov rax, qword ptr [rdi + 0x178]
    rax = v2057;

    // 0x180efc625: mov r9, qword ptr [rbp - 0x40]
    r9 = v2811;

    // 0x180efc629: mov rax, qword ptr [rbp - 0x50]
    rax = v2904;

    // 0x180efc63f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2889;

    // 0x180efc643: sub rsi, rcx
    rsi = t55;

    // 0x180efc650: add rsi, rdi
    rsi = t56;

    // 0x180efc653: mov r8, rsi
    r8 = v4972;

    // 0x180efc656: mov r14, qword ptr [rbp - 0x30]
    r14 = v2857;

    // 0x180efc65a: imul r8, r14
    r8 = v4980;

    // 0x180efc66f: mov r10, qword ptr [rbp - 0x70]
    r10 = v2872;

    // 0x180efc673: sub r10, r8
    r10 = t57;

    // 0x180efc676: add r10, r11
    r10 = v5004;

    // 0x180efc679: sub r10, rcx
    r10 = t58;

    // 0x180efc67c: add r10, rdi
    r10 = t59;

    // 0x180efc67f: sub rsi, r8
    rsi = t60;

    // 0x180efc682: add rcx, r9
    rcx = t61;

    // 0x180efc685: add rcx, r8
    rcx = t62;

    // 0x180efc688: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2936;

    // 0x180efc68c: imul r10, rdx
    r10 = v5028;

    // 0x180efc690: sub rsi, r10
    rsi = t63;

    // 0x180efc693: add rcx, r10
    rcx = t64;

    // 0x180efc69a: add rcx, rsi
    rcx = v5074;

    // 0x180efc6aa: mov rdi, r11
    rdi = v4175;

    // 0x180efc6ca: imul r10, rdx
    r10 = v5115;

    // 0x180efc6e3: mov r9, r11
    r9 = v4175;

    // 0x180efc700: mov r12, rbx
    r12 = v4874;

    // 0x180efc72f: mov r11, rsi
    r11 = v5243;

    // 0x180efc732: imul r11, r14
    r11 = v5251;

    // 0x180efc736: mov rdi, r9
    rdi = v5160;

    // 0x180efc74e: add rdi, rax
    rdi = v5241;

    // 0x180efc760: mov r11, rdx
    r11 = v5060;

    // 0x180efc763: imul rdi, rdx
    rdi = v5321;

    // 0x180efc76d: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2968;

    // 0x180efc775: add rcx, rsi
    rcx = v5367;

    // 0x180efc78c: mov rsi, r9
    rsi = v5160;

    // 0x180efc79f: imul rdi, r11
    rdi = v5421;

    // 0x180efc7d2: mov rax, qword ptr [rbp - 0x18]
    rax = v2889;

    // 0x180efc7d6: mov rdi, rax
    rdi = v5484;

    // 0x180efc7d9: sub rdi, rcx
    rdi = t65;

    // 0x180efc7e6: add rsi, rdi
    rsi = t66;

    // 0x180efc7e9: mov rdi, rsi
    rdi = v5498;

    // 0x180efc7ec: mov r8, r14
    r8 = v4982;

    // 0x180efc7ef: imul rdi, r14
    rdi = v5506;

    // 0x180efc800: mov r9, qword ptr [rbp - 0x70]
    r9 = v2872;

    // 0x180efc804: mov rbx, qword ptr [rbp - 0x110]
    rbx = v4822;

    // 0x180efc80b: add r9, rbx
    r9 = t67;

    // 0x180efc80e: add r10, r9
    r10 = t68;

    // 0x180efc811: sub r10, rcx
    r10 = t69;

    // 0x180efc814: sub r10, rdi
    r10 = t70;

    // 0x180efc821: add r12, r10
    r12 = t71;

    // 0x180efc824: sub rsi, rdi
    rsi = t72;

    // 0x180efc827: mov r14, qword ptr [rbp - 0x40]
    r14 = v2811;

    // 0x180efc82b: add rcx, r14
    rcx = t73;

    // 0x180efc82e: add rcx, rdi
    rcx = t74;

    // 0x180efc831: imul r12, r11
    r12 = v5561;

    // 0x180efc835: sub rsi, r12
    rsi = t75;

    // 0x180efc838: add rcx, r12
    rcx = t76;

    // 0x180efc83f: mov r12, rdx
    r12 = v5375;

    // 0x180efc842: add rcx, rsi
    rcx = v5607;

    // 0x180efc860: add rcx, r9
    rcx = t77;

    // 0x180efc870: sub rax, rdx
    rax = t78;

    // 0x180efc87d: add rax, rsi
    rax = t79;

    // 0x180efc880: mov rsi, rax
    rsi = v5678;

    // 0x180efc883: imul rsi, r8
    rsi = v5686;

    // 0x180efc887: mov r10, r8
    r10 = v5508;

    // 0x180efc88a: sub rcx, rdx
    rcx = t80;

    // 0x180efc894: sub rcx, rsi
    rcx = t81;

    // 0x180efc8a1: add rdi, rcx
    rdi = t82;

    // 0x180efc8a4: sub rax, rsi
    rax = t83;

    // 0x180efc8bb: add rcx, r14
    rcx = t84;

    // 0x180efc8be: add rsi, rcx
    rsi = t85;

    // 0x180efc8c1: imul rdi, r11
    rdi = v5723;

    // 0x180efc8c5: sub rax, rdi
    rax = t86;

    // 0x180efc8c8: add rsi, rdi
    rsi = t87;

    // 0x180efc8cb: mov r8, r12
    r8 = v5619;

    // 0x180efc8ed: mov rsi, rax
    rsi = v5832;

    // 0x180efc906: mov r9, r12
    r9 = v5619;

    // 0x180efc913: add rcx, rdi
    rcx = v5877;

    // 0x180efc962: add rcx, rsi
    rcx = v5956;

    // 0x180efc99a: mov r12, qword ptr [rbp - 0x60]
    r12 = v5203;

    // 0x180efc99e: mov rdx, r12
    rdx = v6013;

    // 0x180efc9be: mov r14, qword ptr [rbp - 0x88]
    r14 = v4874;

    // 0x180efc9cb: mov rdx, rcx
    rdx = v6027;

    // 0x180efc9ce: mov r8, r10
    r8 = v5692;

    // 0x180efc9d1: imul rdx, r10
    rdx = v6062;

    // 0x180efc9f1: imul rdi, r11
    rdi = v6088;

    // 0x180efc9ff: add rax, rcx
    rax = v6132;

    // 0x180efca23: imul rdx, r11
    rdx = v6171;

    // 0x180efca27: mov r15, r11
    r15 = v5353;

    // 0x180efca61: imul rax, r8
    rax = v6247;

    // 0x180efca8a: mov rcx, r12
    rcx = v6013;

    // 0x180efca9d: imul rdx, r8
    rdx = v6328;

    // 0x180efcac2: mov rcx, r12
    rcx = v6013;

    // 0x180efcad5: imul rdx, r10
    rdx = v6398;

    // 0x180efcaf2: mov r14, qword ptr [rbp - 0x150]
    r14 = v4861;

    // 0x180efcaf9: mov eax, r14d
    rax = t88;

    // 0x180efcafc: and eax, edi
    rax = t89;

    // 0x180efcafe: lea ecx, [r14 + 0x1c]
    rcx = t90;

    // 0x180efcb02: and ecx, edi
    rcx = t91;

    // 0x180efcb04: mov r8, r14
    r8 = v6449;

    // 0x180efcb07: shr r8, 0x15
    r8 = t92;

    // 0x180efcb0b: mov edx, r8d
    rdx = t93;

    // 0x180efcb0e: and edx, edi
    rdx = t94;

    // 0x180efcb12: mov r11d, r8d
    r11 = t95;

    // 0x180efcb15: adc r11d, 0
    r11 = t96;

    // 0x180efcb19: mov eax, r11d
    rax = t96;

    // 0x180efcb1c: shl r11, 0x15
    r11 = t97;

    // 0x180efcb20: or r11, rcx
    r11 = t98;

    // 0x180efcb23: and eax, edi
    rax = t99;

    // 0x180efcb25: mov r12, r14
    r12 = v6449;

    // 0x180efcb28: shr r12, 0x2a
    r12 = t100;

    // 0x180efcb2c: mov ecx, r12d
    rcx = t101;

    // 0x180efcb2f: and ecx, edi
    rcx = t102;

    // 0x180efcb38: mov eax, r12d
    rax = t103;

    // 0x180efcb3b: adc eax, 0
    rax = t104;

    // 0x180efcb3e: mov edx, eax
    rdx = t104;

    // 0x180efcb40: shl rax, 0x2a
    rax = t105;

    // 0x180efcb4e: and r11, rdi
    r11 = t106;

    // 0x180efcb51: or r11, rax
    r11 = t107;

    // 0x180efcb54: and edx, ebx
    rdx = t108;

    // 0x180efcb56: mov r10, r14
    r10 = v6449;

    // 0x180efcb59: shr r10, 0x3f
    r10 = t109;

    // 0x180efcb5f: seta al
    rax = t110;

    // 0x180efcb62: xor al, r10b
    rax = t111;

    // 0x180efcb65: movzx eax, al
    rax = t112;

    // 0x180efcb68: shl rax, 0x3f
    rax = t113;

    // 0x180efcb6c: btr r11, 0x3f
    r11 = t114;

    // 0x180efcb71: or r11, rax
    r11 = t115;

    // 0x180efcb74: mov al, byte ptr [rbp - 0x10]
    rax = t116;

    // 0x180efcb77: or al, r15b
    rax = t117;

    // 0x180efcb81: sub r9, r11
    r9 = t118;

    // 0x180efcb8b: imul r9, rax
    r9 = v6670;

    // 0x180efcb93: imul eax, dword ptr [rbp - 0x158], 0xd9d33dff
    rax = t119;

    // 0x180efcba1: lea ecx, [rsi + rax]
    rcx = t119;

    // 0x180efcba4: mov edi, ecx
    rdi = t119;

    // 0x180efcba6: sub ecx, edx
    rcx = t119;

    // 0x180efcba8: sub ecx, edx
    rcx = t119;

    // 0x180efcbb5: and edi, r15d
    rdi = t120;

    // 0x180efcbbb: shr eax, 0x13
    rax = t121;

    // 0x180efcbc1: and ecx, r15d
    rcx = t122;

    // 0x180efcbcc: adc ax, si
    rax = t123;

    // 0x180efcbcf: sub eax, edx
    rax = t124;

    // 0x180efcbd1: shl eax, 0x13
    rax = t125;

    // 0x180efcbd4: or eax, ecx
    rax = t126;

    // 0x180efcbda: lea ecx, [r14 + 0x20]
    rcx = t127;

    // 0x180efcbe3: and ecx, eax
    rcx = t128;

    // 0x180efcbea: setb al
    rax = t129;

    // 0x180efcbed: add r8d, eax
    r8 = t130;

    // 0x180efcbf0: mov r11, r8
    r11 = v6875;

    // 0x180efcbf3: shl r11, 0x15
    r11 = t131;

    // 0x180efcbf7: or r11, rcx
    r11 = t132;

    // 0x180efcc03: sete cl
    rcx = t133;

    // 0x180efcc06: and ecx, eax
    rcx = t134;

    // 0x180efcc08: add ecx, r12d
    rcx = t135;

    // 0x180efcc0b: mov edx, ecx
    rdx = t135;

    // 0x180efcc0d: or edx, r8d
    rdx = t136;

    // 0x180efcc1a: and r11, rsi
    r11 = t137;

    // 0x180efcc1d: shl rcx, 0x2a
    rcx = t138;

    // 0x180efcc21: or r11, rcx
    r11 = t139;

    // 0x180efcc2a: sete cl
    rcx = t140;

    // 0x180efcc2d: and al, cl
    rax = t141;

    // 0x180efcc2f: xor al, r10b
    rax = t142;

    // 0x180efcc32: movzx eax, al
    rax = t143;

    // 0x180efcc35: shl rax, 0x3f
    rax = t144;

    // 0x180efcc39: btr r11, 0x3f
    r11 = t145;

    // 0x180efcc3e: or r11, rax
    r11 = t146;

    // 0x180efcc4e: mov r15, qword ptr [rbp - 0x110]
    r15 = v4822;

    // 0x180efcc55: mov rdx, r15
    rdx = v7018;

    // 0x180efcc65: mov rax, r14
    rax = v7022;

    // 0x180efcc68: sub rax, r11
    rax = t147;

    // 0x180efcc6b: imul rax, qword ptr [rbp - 0x10]
    rax = v7042;

    // 0x180efcc70: mov eax, dword ptr [rax + r11]
    rax = t126;

    // 0x180efcc74: sub r11, r14
    r11 = t148;

    // 0x180efcc77: mov r12, qword ptr [rbp - 0x30]
    r12 = v2857;

    // 0x180efcc7b: imul r11, r12
    r11 = v7056;

    // 0x180efcc7f: sub rdx, r11
    rdx = t149;

    // 0x180efcc8c: add rcx, rdx
    rcx = t150;

    // 0x180efcc8f: mov r10, qword ptr [rbp - 0x38]
    r10 = v2936;

    // 0x180efcc93: imul rcx, r10
    rcx = v7080;

    // 0x180efcc97: add rcx, r11
    rcx = t151;

    // 0x180efcc9a: mov esi, eax
    rsi = t126;

    // 0x180efcc9c: mov r9, qword ptr [rbp - 0x148]
    r9 = v4809;

    // 0x180efcca3: and esi, r9d
    rsi = t152;

    // 0x180efcca6: lea edx, [rax + r9]
    rdx = t153;

    // 0x180efccaa: mov ebx, edx
    rbx = t153;

    // 0x180efccac: sub edx, esi
    rdx = t154;

    // 0x180efccae: sub edx, esi
    rdx = t155;

    // 0x180efccb0: mov r8d, r9d
    r8 = t156;

    // 0x180efccb8: and r8d, edi
    r8 = t157;

    // 0x180efccbb: and ebx, edi
    rbx = t158;

    // 0x180efccbd: and edx, edi
    rdx = t159;

    // 0x180efccbf: lea rdi, [rcx + rbp]
    rdi = t160;

    // 0x180efccc3: add rdi, -0x140
    rdi = t161;

    // 0x180efccca: neg rcx
    rcx = t162;

    // 0x180efccd2: shr r9d, 0x13
    r9 = t163;

    // 0x180efccd6: shr eax, 0x13
    rax = t164;

    // 0x180efccd9: shr esi, 0x12
    rsi = t165;

    // 0x180efccde: adc si, 0
    rsi = t166;

    // 0x180efcce5: adc ax, r9w
    rax = t167;

    // 0x180efcce9: sub eax, esi
    rax = t168;

    // 0x180efcceb: shl eax, 0x13
    rax = t169;

    // 0x180efccee: or eax, edx
    rax = t170;

    // 0x180efccf9: sub edx, eax
    rdx = t171;

    // 0x180efccfb: add edx, 0xda521d0b
    rdx = t172;

    // 0x180efcd01: imul edx, r10d
    rdx = t172;

    // 0x180efcd05: add edx, eax
    rdx = t173;

    // 0x180efcd0f: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4902;

    // 0x180efcd16: mov ecx, r9d
    rcx = t174;

    // 0x180efcd19: and ecx, eax
    rcx = t175;

    // 0x180efcd1b: lea edx, [r9 + 0x20]
    rdx = t176;

    // 0x180efcd1f: and edx, eax
    rdx = t177;

    // 0x180efcd21: mov rsi, r9
    rsi = v7318;

    // 0x180efcd24: shr rsi, 0x1d
    rsi = t178;

    // 0x180efcd28: mov edi, esi
    rdi = t179;

    // 0x180efcd2a: and edi, eax
    rdi = t180;

    // 0x180efcd2e: adc esi, 0
    rsi = t181;

    // 0x180efcd31: mov ecx, esi
    rcx = t181;

    // 0x180efcd33: and ecx, eax
    rcx = t182;

    // 0x180efcd35: shl rsi, 0x1d
    rsi = t183;

    // 0x180efcd39: or rsi, rdx
    rsi = t184;

    // 0x180efcd3c: mov rax, r9
    rax = v7318;

    // 0x180efcd3f: shr rax, 0x3a
    rax = t185;

    // 0x180efcd45: adc al, 0
    rax = t186;

    // 0x180efcd51: and rcx, rsi
    rcx = t187;

    // 0x180efcd54: movzx eax, al
    rax = t188;

    // 0x180efcd57: shl rax, 0x3a
    rax = t189;

    // 0x180efcd5b: or rcx, rax
    rcx = t190;

    // 0x180efcd6e: sub rax, rcx
    rax = t191;

    // 0x180efcd7b: add rdx, rax
    rdx = t192;

    // 0x180efcd7e: imul rdx, r12
    rdx = v7482;

    // 0x180efcd82: mov rsi, r14
    rsi = v7022;

    // 0x180efcd85: sub rsi, rcx
    rsi = t193;

    // 0x180efcd88: lea rax, [rdx + rcx]
    rax = t194;

    // 0x180efcd8c: sub rsi, rdx
    rsi = t195;

    // 0x180efcd8f: imul rsi, r10
    rsi = v7506;

    // 0x180efcd93: mov rbx, r10
    rbx = v7088;

    // 0x180efcd96: mov rsi, qword ptr [rsi + rax]
    rsi = t196;

    // 0x180efcdab: mov r11, qword ptr [rbp - 0x60]
    r11 = v5203;

    // 0x180efcdaf: mov rcx, r11
    rcx = v7542;

    // 0x180efcdc2: imul rdx, qword ptr [rbp - 0x10]
    rdx = v7556;

    // 0x180efcdc7: mov r10, qword ptr [rbp - 0x88]
    r10 = v4874;

    // 0x180efce0c: imul rax, r12
    rax = v7627;

    // 0x180efce13: mov rdx, r11
    rdx = v7542;

    // 0x180efce33: add rdx, r9
    rdx = t197;

    // 0x180efce36: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5182;

    // 0x180efce3d: add rsi, rdx
    rsi = t198;

    // 0x180efce40: neg rdx
    rdx = t199;

    // 0x180efce43: add rdx, rbp
    rdx = t200;

    // 0x180efce46: add rdx, -0x1e0
    rdx = t201;

    // 0x180efce57: add rdi, rdx
    rdi = t202;

    // 0x180efce5a: imul rcx, rbx
    rcx = v7659;

    // 0x180efce5e: sub rsi, rcx
    rsi = t203;

    // 0x180efce6b: add rdx, rsi
    rdx = t204;

    // 0x180efce6e: mov r9, qword ptr [rbp - 0x68]
    r9 = v3430;

    // 0x180efce76: add rdx, rdi
    rdx = v7750;

    // 0x180efce79: mov rdi, r10
    rdi = v7568;

    // 0x180efce82: mov r10, qword ptr [rbp - 0x20]
    r10 = v2968;

    // 0x180efce8a: add rax, rdx
    rax = v7782;

    // 0x180efce97: mov r15, qword ptr [rcx + rax]
    r15 = v7520;

    // 0x180efcec5: imul rax, r12
    rax = v7836;

    // 0x180efcee9: imul rcx, rbx
    rcx = v7875;

    // 0x180efcf04: mov r8, rdi
    r8 = v7772;

    // 0x180efcf2e: add rsi, rdi
    rsi = v7948;

    // 0x180efcf3b: add rax, rsi
    rax = v7976;

    // 0x180efcf50: mov rax, r11
    rax = v7542;

    // 0x180efcf67: imul rax, r12
    rax = v8019;

    // 0x180efcf6b: mov rsi, rax
    rsi = v8027;

    // 0x180efcf6e: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5741;

    // 0x180efcf82: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3366;

    // 0x180efcf89: xor rcx, rax
    rcx = v8043;

    // 0x180efcf90: mov r8, rcx
    r8 = v8054;

    // 0x180efcf97: mov rdi, rcx
    rdi = v8054;

    // 0x180efcf9a: mov rdx, rcx
    rdx = v8054;

    // 0x180efcfac: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6269;

    // 0x180efcfd5: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3665;

    // 0x180efcfe6: mov rbx, qword ptr [rbp - 0x118]
    rbx = v3771;

    // 0x180efcff9: mov rax, qword ptr [rbp - 0xd8]
    rax = v3786;

    // 0x180efd000: imul rcx, rax
    rcx = t205;

    // 0x180efd015: mov r14, rax
    r14 = v8170;

    // 0x180efd018: imul r14, rcx
    r14 = t206;

    // 0x180efd026: imul rcx, rax
    rcx = t207;

    // 0x180efd03b: xor rax, rdx
    rax = t208;

    // 0x180efd03e: imul rax, rdx
    rax = t209;

    // 0x180efd042: mov rdi, rax
    rdi = v8237;

    // 0x180efd045: shr rdi, 0x3c
    rdi = t210;

    // 0x180efd049: mov r8, rax
    r8 = v8237;

    // 0x180efd04c: mov cl, byte ptr [rbp - 0xf8]
    rcx = t211;

    // 0x180efd052: shr r8, cl
    r8 = t212;

    // 0x180efd055: mov ecx, edi
    rcx = t213;

    // 0x180efd057: shr r8, cl
    r8 = t214;

    // 0x180efd05a: xor r8, rax
    r8 = t215;

    // 0x180efd05d: imul r8, rdx
    r8 = t216;

    // 0x180efd061: xor r8, qword ptr [rbp - 0xf0]
    r8 = t217;

    // 0x180efd076: sub rdx, r13
    rdx = v8293;

    // 0x180efd079: mov r12, qword ptr [rbp - 0x78]
    r12 = v4039;

    // 0x180efd07d: imul rdx, r12
    rdx = v8295;

    // 0x180efd081: add rdx, r13
    rdx = v8305;

    // 0x180efd084: mov rcx, r8
    rcx = v8282;

    // 0x180efd087: sub rcx, rdx
    rcx = t218;

    // 0x180efd094: add rax, rcx
    rax = t219;

    // 0x180efd097: imul rax, qword ptr [rbp - 0x48]
    rax = t220;

    // 0x180efd0a6: mov r9, qword ptr [rbp - 0x90]
    r9 = v2981;

    // 0x180efd0ad: xor r9, rsi
    r9 = v8341;

    // 0x180efd0b4: mov rdi, r9
    rdi = v8352;

    // 0x180efd0bb: mov r11, r9
    r11 = v8352;

    // 0x180efd0be: mov cl, byte ptr [rbp - 0xe8]
    rcx = t221;

    // 0x180efd0cc: add rax, rdx
    rax = t222;

    // 0x180efd0e7: sub rdx, rax
    rdx = t223;

    // 0x180efd0ea: imul rdx, qword ptr [rbp - 0x168]
    rdx = v8413;

    // 0x180efd0f2: mov rcx, r11
    rcx = v8404;

    // 0x180efd0f5: sub rcx, rax
    rcx = t224;

    // 0x180efd0f8: sub rcx, rdx
    rcx = t225;

    // 0x180efd105: add rdi, rcx
    rdi = t226;

    // 0x180efd112: mov r10, qword ptr [rbp - 0x198]
    r10 = v3013;

    // 0x180efd119: xor r10, r9
    r10 = v8453;

    // 0x180efd120: mov rsi, r10
    rsi = v8464;

    // 0x180efd127: mov r13, r10
    r13 = v8464;

    // 0x180efd12a: mov cl, byte ptr [rbp - 1]
    rcx = t227;

    // 0x180efd135: xor r13, r10
    r13 = v8464;

    // 0x180efd152: lea rcx, [rdx + rdi]
    rcx = v8421;

    // 0x180efd156: add rcx, rax
    rcx = t228;

    // 0x180efd159: mov rsi, r13
    rsi = v8508;

    // 0x180efd15c: sub rsi, rax
    rsi = t229;

    // 0x180efd15f: sub rsi, rdx
    rsi = t230;

    // 0x180efd162: sub rsi, rdi
    rsi = v8550;

    // 0x180efd16f: sub rax, rcx
    rax = t231;

    // 0x180efd17a: sub rsi, rax
    rsi = v8558;

    // 0x180efd187: add rdx, rsi
    rdx = t232;

    // 0x180efd18a: add rcx, qword ptr [rbp - 0x190]
    rcx = t233;

    // 0x180efd191: add rcx, rax
    rcx = v8598;

    // 0x180efd19e: add rsi, rcx
    rsi = t234;

    // 0x180efd1a9: add rsi, rdx
    rsi = v8616;

    // 0x180efd1c0: imul rax, qword ptr [rbp - 0x108]
    rax = t235;

    // 0x180efd1c8: imul rax, qword ptr [rbp - 0x188]
    rax = t236;

    // 0x180efd1d0: add rax, qword ptr [rbp - 0x40]
    rax = t237;

    // 0x180efd1d4: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2673;

    // 0x180efd1e2: mov rax, qword ptr [rbp - 0x128]
    rax = v4848;

    // 0x180efd1e9: sub rax, r15
    rax = t238;

    // 0x180efd1fe: mov rcx, rbx
    rcx = v8161;

    // 0x180efd201: lea rdx, [r15 + r14]
    rdx = t239;

    // 0x180efd20c: add r15, rax
    r15 = v7806;

    // 0x180efd21d: sub rax, r15
    rax = t240;

    // 0x180efd220: mov r10, r15
    r10 = v8747;

    // 0x180efd231: add rsi, rax
    rsi = t241;

    // 0x180efd23e: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4874;

    // 0x180efd25a: mov r9, qword ptr [rbp - 0x10]
    r9 = v8113;

    // 0x180efd25e: sub r8, r9
    r8 = t242;

    // 0x180efd26b: add r15, r8
    r15 = t243;

    // 0x180efd26e: mov rax, r12
    rax = v8303;

    // 0x180efd271: imul rsi, r12
    rsi = v8787;

    // 0x180efd279: lea rbx, [r10 + rsi]
    rbx = t244;

    // 0x180efd28e: sub r8, rbx
    r8 = t245;

    // 0x180efd291: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4155;

    // 0x180efd295: imul r8, rsi
    r8 = t246;

    // 0x180efd2a4: mov r8, rdi
    r8 = v8813;

    // 0x180efd2ab: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6228;

    // 0x180efd2b2: sub rdi, r8
    rdi = v8917;

    // 0x180efd2b9: mov r12, r8
    r12 = v8911;

    // 0x180efd2c3: mov r8, qword ptr [rbp - 0x58]
    r8 = v7520;

    // 0x180efd2c7: lea r13, [rdi + r8]
    r13 = t247;

    // 0x180efd2cb: imul r13, rax
    r13 = v8959;

    // 0x180efd2d9: imul r10, r8
    r10 = t248;

    // 0x180efd2dd: add r10, rdi
    r10 = t249;

    // 0x180efd2e0: sub r10, r13
    r10 = t250;

    // 0x180efd2e3: imul r10, rsi
    r10 = t251;

    // 0x180efd2e7: mov rdi, r10
    rdi = v8987;

    // 0x180efd2ea: mov r14, rax
    r14 = v8841;

    // 0x180efd2ed: mov rdx, qword ptr [rbp - 0x160]
    rdx = v4915;

    // 0x180efd322: add r10, rdx
    r10 = v9020;

    // 0x180efd325: mov rdx, rsi
    rdx = v8881;

    // 0x180efd333: imul r15, rsi
    r15 = t252;

    // 0x180efd34f: add rsi, r14
    rsi = v9070;

    // 0x180efd352: imul rsi, rax
    rsi = v9072;

    // 0x180efd36d: imul rsi, rdx
    rsi = t253;

    // 0x180efd375: or rdx, rax
    rdx = t254;

    // 0x180efd37c: mov rax, r8
    rax = v8957;

    // 0x180efd39f: add r10, r8
    r10 = v8957;

    // 0x180efd3a2: sub rdx, r8
    rdx = t255;

    // 0x180efd3a5: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5182;

    // 0x180efd3ad: mov rax, qword ptr [rbp - 0x90]
    rax = v2981;

    // 0x180efd3b4: add rcx, rax
    rcx = v9182;

    // 0x180efd3b7: sub rcx, r12
    rcx = v9192;

    // 0x180efd3c1: sub rcx, r13
    rcx = t256;

    // 0x180efd3c8: sub rcx, rdi
    rcx = t257;

    // 0x180efd3d5: add rcx, rsi
    rcx = t258;

    // 0x180efd3d8: mov r12, rcx
    r12 = v9248;

    // 0x180efd3ed: add rcx, qword ptr [rbp - 0x18]
    rcx = v8925;

    // 0x180efd3f1: add r15, r9
    r15 = t259;

    // 0x180efd3f8: sub r11, r15
    r11 = t260;

    // 0x180efd405: add rax, r11
    rax = t261;

    // 0x180efd408: mov r15, rax
    r15 = v9312;

    // 0x180efd40b: mov r9, qword ptr [rbp - 0x20]
    r9 = v7994;

    // 0x180efd40f: mov rbx, r9
    rbx = v9322;

    // 0x180efd412: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8747;

    // 0x180efd416: sub rbx, rsi
    rbx = t262;

    // 0x180efd419: mov rax, qword ptr [rbp - 0x68]
    rax = v8843;

    // 0x180efd41d: sub rbx, rax
    rbx = t263;

    // 0x180efd420: mov r11, qword ptr [rbp - 0x60]
    r11 = v8883;

    // 0x180efd424: sub rbx, r11
    rbx = t264;

    // 0x180efd427: mov rdi, qword ptr [rbp - 0x168]
    rdi = v4607;

    // 0x180efd42e: imul rbx, rdi
    rbx = v9348;

    // 0x180efd440: sub r8, rsi
    r8 = t262;

    // 0x180efd443: sub r8, rax
    r8 = t265;

    // 0x180efd446: sub r8, r11
    r8 = t266;

    // 0x180efd449: sub r8, rbx
    r8 = t267;

    // 0x180efd44c: mov r9, qword ptr [rbp - 0x170]
    r9 = v4536;

    // 0x180efd457: imul r12, rdi
    r12 = v9256;

    // 0x180efd45f: sub rcx, r13
    rcx = t268;

    // 0x180efd462: sub rcx, qword ptr [rbp - 0x38]
    rcx = t269;

    // 0x180efd466: sub rcx, r12
    rcx = t270;

    // 0x180efd479: sub r14, qword ptr [rbp - 0x40]
    r14 = t271;

    // 0x180efd487: add rcx, r14
    rcx = t272;

    // 0x180efd48a: imul rcx, rdi
    rcx = v9485;

    // 0x180efd492: sub r14, rcx
    r14 = t273;

    // 0x180efd49f: add rcx, r14
    rcx = t274;

    // 0x180efd4a2: mov r13, r14
    r13 = v9508;

    // 0x180efd4b0: or r9, rdi
    r9 = v9356;

    // 0x180efd4b3: mov rax, qword ptr [rbp - 0x20]
    rax = v7994;

    // 0x180efd4b7: lea rsi, [rdx + rax]
    rsi = v9172;

    // 0x180efd4bb: mov rdi, rsi
    rdi = v9552;

    // 0x180efd4be: mov r14, qword ptr [rbp - 0x48]
    r14 = v9128;

    // 0x180efd4c2: imul rdi, r14
    rdi = t275;

    // 0x180efd4d4: add rax, rdx
    rax = t276;

    // 0x180efd4d7: sub rax, rdi
    rax = t277;

    // 0x180efd4e4: add rcx, rax
    rcx = t278;

    // 0x180efd4e7: imul rcx, r9
    rcx = v9589;

    // 0x180efd4eb: lea rax, [rdi + rcx]
    rax = t279;

    // 0x180efd4ef: add r10, rax
    r10 = t280;

    // 0x180efd4f2: sub rsi, rax
    rsi = t281;

    // 0x180efd4f5: add rdx, qword ptr [rbp - 0x148]
    rdx = t282;

    // 0x180efd4fc: sub rdx, rdi
    rdx = t283;

    // 0x180efd4ff: sub rdx, rcx
    rdx = t284;

    // 0x180efd502: mov rdi, qword ptr [rbp - 0x180]
    rdi = v4620;

    // 0x180efd50d: add r10, rsi
    r10 = v9603;

    // 0x180efd510: sub rdx, rsi
    rdx = v9635;

    // 0x180efd513: mov r12, qword ptr [rbp - 0x178]
    r12 = v4587;

    // 0x180efd51e: add rdx, r10
    rdx = v9649;

    // 0x180efd521: mov r15, qword ptr [rbp - 0x120]
    r15 = v2673;

    // 0x180efd52c: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v8734;

    // 0x180efd533: mov rax, rsi
    rax = v9692;

    // 0x180efd536: imul rax, r14
    rax = t285;

    // 0x180efd53a: mov r10, qword ptr [rbp - 0xc0]
    r10 = v8191;

    // 0x180efd541: sub r10, rax
    r10 = t286;

    // 0x180efd544: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2981;

    // 0x180efd54b: add rcx, r10
    rcx = v9702;

    // 0x180efd54e: imul rcx, r9
    rcx = v9712;

    // 0x180efd552: sub rsi, rax
    rsi = t287;

    // 0x180efd555: sub rsi, rcx
    rsi = t288;

    // 0x180efd558: add r10, qword ptr [rbp - 0x1a8]
    r10 = t289;

    // 0x180efd55f: sub r10, rcx
    r10 = t290;

    // 0x180efd562: mov rdx, r10
    rdx = v9748;

    // 0x180efd565: mov r10, qword ptr [rbp - 0xd0]
    r10 = v8172;

    // 0x180efd56c: add rax, r10
    rax = t291;

    // 0x180efd56f: add rax, rcx
    rax = t292;

    // 0x180efd576: mov r14, rdi
    r14 = v9643;

    // 0x180efd579: sub rdx, rsi
    rdx = v9756;

    // 0x180efd57c: add rax, rsi
    rax = v9768;

    // 0x180efd583: add rax, rdx
    rax = v9790;

    // 0x180efd5af: sub rcx, qword ptr [rbp - 0x30]
    rcx = t293;

    // 0x180efd5b3: mov rdi, qword ptr [rbp - 0x68]
    rdi = v8843;

    // 0x180efd5b7: sub rcx, rdi
    rcx = t294;

    // 0x180efd5ba: add rdi, qword ptr [rbp - 0x108]
    rdi = v9858;

    // 0x180efd5c1: mov rdx, qword ptr [rbp - 0x128]
    rdx = v8698;

    // 0x180efd5c8: sub rdx, rdi
    rdx = t295;

    // 0x180efd5cb: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v8858;

    // 0x180efd5d2: mov r11, qword ptr [rbp - 0x60]
    r11 = v8883;

    // 0x180efd5d6: add rdi, r11
    rdi = t296;

    // 0x180efd5d9: sub rcx, r11
    rcx = t297;

    // 0x180efd5dc: sub rdx, r11
    rdx = t298;

    // 0x180efd5df: add rdi, rbx
    rdi = t299;

    // 0x180efd5e2: sub rcx, rbx
    rcx = t300;

    // 0x180efd5e5: sub rdx, rbx
    rdx = t301;

    // 0x180efd5e8: add rdi, r8
    rdi = v9914;

    // 0x180efd5eb: sub rcx, r8
    rcx = v9922;

    // 0x180efd5ee: sub rdx, r8
    rdx = v9930;

    // 0x180efd5f5: add rdi, rcx
    rdi = v9938;

    // 0x180efd5f8: sub rdx, rcx
    rdx = v9954;

    // 0x180efd5fb: mov rbx, r12
    rbx = v9665;

    // 0x180efd602: add rdx, rdi
    rdx = v9966;

    // 0x180efd60c: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v4766;

    // 0x180efd61a: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v4781;

    // 0x180efd632: imul rcx, qword ptr [rbp - 0x130]
    rcx = t302;

    // 0x180efd644: add rdx, rcx
    rdx = t303;

    // 0x180efd647: mov rsi, qword ptr [rbp - 0x150]
    rsi = v4861;

    // 0x180efd64e: imul rdx, rsi
    rdx = t304;

    // 0x180efd659: mov r12, r15
    r12 = v9679;

    // 0x180efd65c: mov rdx, qword ptr [rbp - 0x158]
    rdx = v4876;

    // 0x180efd663: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7994;

    // 0x180efd667: sub rdx, rdi
    rdx = v10068;

    // 0x180efd66a: mov rcx, rdx
    rcx = v10072;

    // 0x180efd66d: mov r15, qword ptr [rbp - 0x118]
    r15 = v8732;

    // 0x180efd678: add rdi, rcx
    rdi = v10084;

    // 0x180efd67b: sub rsi, rdi
    rsi = v10049;

    // 0x180efd67e: imul rsi, qword ptr [rbp - 0x48]
    rsi = t305;

    // 0x180efd683: add rcx, rsi
    rcx = v10104;

    // 0x180efd686: sub rdx, rcx
    rdx = t306;

    // 0x180efd689: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v3390;

    // 0x180efd696: sub rax, rdi
    rax = v10134;

    // 0x180efd699: lea rcx, [rdi + rsi]
    rcx = v10104;

    // 0x180efd69d: sub rax, rsi
    rax = t307;

    // 0x180efd6a0: imul r9, rdx
    r9 = v10116;

    // 0x180efd6a4: add rcx, r9
    rcx = t308;

    // 0x180efd6a7: sub rax, r9
    rax = t309;

    // 0x180efd6aa: sub rdx, r9
    rdx = t310;

    // 0x180efd6b1: add rcx, rax
    rcx = v10163;

    // 0x180efd6b4: sub rdx, rax
    rdx = v10179;

    // 0x180efd6bb: add rdx, rcx
    rdx = v10191;

    // 0x180efd6c6: mov r8, qword ptr [rbp - 0xc8]
    r8 = v8213;

    // 0x180efd6cd: imul r8, qword ptr [rbp - 0x188]
    r8 = t311;

    // 0x180efd6df: mov r9, qword ptr [rbp - 0x198]
    r9 = v3013;

    // 0x180efd6e6: mov rsi, r9
    rsi = v10238;

    // 0x180efd6e9: xor rsi, rax
    rsi = v10236;

    // 0x180efd6f0: mov rdx, rsi
    rdx = v10249;

    // 0x180efd6f7: mov rdi, rsi
    rdi = v10249;

    // 0x180efd6fa: mov r11b, byte ptr [rbp - 1]
    r11 = t312;

    // 0x180efd6fe: mov ecx, r11d
    rcx = t313;

    // 0x180efd709: mov rcx, r8
    rcx = v10232;

    // 0x180efd70c: add rcx, r10
    rcx = t314;

    // 0x180efd721: mov rcx, r9
    rcx = v10238;

    // 0x180efd724: xor rcx, r8
    rcx = v10306;

    // 0x180efd72b: mov rdx, rcx
    rdx = v10317;

    // 0x180efd732: mov r9, rcx
    r9 = v10317;

    // 0x180efd735: mov r10, rcx
    r10 = v10317;

    // 0x180efd738: mov ecx, r11d
    rcx = t315;

    // 0x180efd74a: xor r9, r10
    r9 = v10332;

    // 0x180efd76f: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v4889;

    // 0x180efd786: mov rsi, rbx
    rsi = v9982;

    // 0x180efd78d: add rax, rdx
    rax = v10397;

    // 0x180efd798: mov rax, qword ptr [rbp - 0xf8]
    rax = v8508;

    // 0x180efd79f: mov r10, qword ptr [rbp - 0x10]
    r10 = v9283;

    // 0x180efd7a3: sub rax, r10
    rax = t316;

    // 0x180efd7a6: mov rbx, qword ptr [rbp - 0x58]
    rbx = v9460;

    // 0x180efd7aa: sub rax, rbx
    rax = v10446;

    // 0x180efd7b7: add rdx, rax
    rdx = t317;

    // 0x180efd7ba: mov r11, qword ptr [rbp - 0x98]
    r11 = v9528;

    // 0x180efd7c1: sub r13, r11
    r13 = v9526;

    // 0x180efd7ce: add rax, r13
    rax = t318;

    // 0x180efd7d5: sub r13, rax
    r13 = v10476;

    // 0x180efd7e2: add rcx, r13
    rcx = t319;

    // 0x180efd7ed: or rsi, r14
    rsi = v9780;

    // 0x180efd7f0: mov rdi, qword ptr [rbp - 0x50]
    rdi = v9248;

    // 0x180efd7f4: mov r8, qword ptr [rbp - 0x78]
    r8 = v9406;

    // 0x180efd7f8: sub rdi, r8
    rdi = t320;

    // 0x180efd7fb: mov r9, qword ptr [rbp - 0x28]
    r9 = v9445;

    // 0x180efd7ff: sub rdi, r9
    rdi = v10535;

    // 0x180efd806: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8911;

    // 0x180efd80d: add rsi, qword ptr [rbp - 0x70]
    rsi = v6269;

    // 0x180efd811: add rsi, qword ptr [rbp - 0xa8]
    rsi = t321;

    // 0x180efd818: add rsi, qword ptr [rbp - 0x38]
    rsi = t322;

    // 0x180efd81c: add rsi, r8
    rsi = t323;

    // 0x180efd81f: add rsi, r9
    rsi = v10583;

    // 0x180efd822: add rsi, rdi
    rsi = v10591;

    // 0x180efd83f: add rsi, qword ptr [rbp - 0x160]
    rsi = v4915;

    // 0x180efd846: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v4658;

    // 0x180efd84d: or rdi, qword ptr [rbp - 0x1d0]
    rdi = v4633;

    // 0x180efd854: mov r9, qword ptr [rbp - 0xe0]
    r9 = v9045;

    // 0x180efd85b: add rsi, r9
    rsi = v10641;

    // 0x180efd85e: mov r8, qword ptr [rbp - 0xe8]
    r8 = v9020;

    // 0x180efd865: sub r8, r9
    r8 = v10651;

    // 0x180efd86c: add r8, rsi
    r8 = v10643;

    // 0x180efd877: mov rsi, r10
    rsi = v10444;

    // 0x180efd87a: add rsi, qword ptr [rbp - 0x190]
    rsi = t324;

    // 0x180efd881: add rsi, rbx
    rsi = v10686;

    // 0x180efd884: mov rdi, rsi
    rdi = v10694;

    // 0x180efd891: add rsi, rdi
    rsi = t325;

    // 0x180efd894: add rsi, rdx
    rsi = v10706;

    // 0x180efd8ad: add rdx, qword ptr [rbp - 0x110]
    rdx = v4822;

    // 0x180efd8bb: add rdx, qword ptr [rbp - 0x40]
    rdx = t326;

    // 0x180efd8bf: add rdx, qword ptr [rbp - 0x18]
    rdx = t327;

    // 0x180efd8c3: add rdx, r11
    rdx = v10763;

    // 0x180efd8c6: add rdx, rax
    rdx = v10771;

    // 0x180efd8c9: add rdx, rcx
    rdx = v10779;

    // 0x180efd8d6: add rax, rdx
    rax = t328;

    // 0x180efd8d9: add rax, qword ptr [rbp - 0x100]
    rax = t329;

    // 0x180efd8e7: pop rbp
    rbp = v2057;

    // 0x1803a5c5a: mov rsp, r12
    rsp = v10066;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8664;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9671;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9802;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9988;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v10007;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10020;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10051;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10211;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10287;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10423;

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
    rax = v10599;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v10665;

    // 0x18004c3ba: mov rdi, r8
    rdi = v10845;

    // 0x18004c3bd: mov rbx, rdx
    rbx = v10855;

    // 0x18004c3c0: mov rsi, rcx
    rsi = v10853;

    // 0x18004c3cd: imul rdx, rax
    rdx = t330;

    // 0x18004c3d1: mov r13, rdx
    r13 = v11029;

    // 0x18004c3d4: shr r13, 0x20
    r13 = t331;

    // 0x18004c3d8: mov rcx, rdx
    rcx = v11029;

    // 0x18004c3db: shr rcx, 0x3c
    rcx = t332;

    // 0x18004c3df: shr r13, cl
    r13 = t333;

    // 0x18004c3f6: xor r13, rdx
    r13 = t334;

    // 0x18004c3f9: imul r13, rax
    r13 = t335;

    // 0x18004c3fd: xor r13, rbx
    r13 = t336;

    // 0x18004c400: imul r15, r13
    r15 = t337;

    // 0x18004c40b: neg r15
    r15 = t338;

    // 0x18004c412: imul r12, r13
    r12 = t339;

    // 0x18004c41d: neg r12
    r12 = t340;

    // 0x18004c424: mov r8, rax
    r8 = v11094;

    // 0x18004c427: sub r8, rdx
    r8 = v11112;

    // 0x18004c434: imul r9, r13
    r9 = t341;

    // 0x18004c442: xor rcx, r9
    rcx = t342;

    // 0x18004c451: movabs rbp, 0xe303b2dd435dedd0
    rbp = 0xe303b2dd435dedd0;

    // 0x18004c45b: shl rdi, cl
    rdi = t343;

    // 0x18004c468: imul rax, r13
    rax = t344;

    // 0x18004c476: xor rcx, rbx
    rcx = t345;

    // 0x18004c479: xor rcx, rax
    rcx = t346;

    // 0x18004c486: imul rax, r13
    rax = t347;

    // 0x18004c491: sub r8, rax
    r8 = t348;

    // 0x18004c494: mov rdx, rdi
    rdx = v11155;

    // 0x18004c497: call r8
    rsp = 0x7fff001fef88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t349;
    *(uint8_t*)0x7fff001fee4e = t350;
    *(uint8_t*)0x7fff001fee4d = t351;
    *(uint8_t*)0x7fff001fee4c = t352;
    *(uint8_t*)0x7fff001fee4b = t353;
    *(uint8_t*)0x7fff001fee4a = t354;
    *(uint8_t*)0x7fff001fee49 = t355;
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
    *(uint8_t*)0x7fff001fee7f = t356;
    *(uint8_t*)0x7fff001fee7e = t357;
    *(uint8_t*)0x7fff001fee7d = t358;
    *(uint8_t*)0x7fff001fee7c = t359;
    *(uint8_t*)0x7fff001fee7b = t360;
    *(uint8_t*)0x7fff001fee7a = t361;
    *(uint8_t*)0x7fff001fee79 = t362;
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
    *(uint8_t*)0x7fff001fee27 = t363;
    *(uint8_t*)0x7fff001fee26 = t364;
    *(uint8_t*)0x7fff001fee25 = t365;
    *(uint8_t*)0x7fff001fee24 = t366;
    *(uint8_t*)0x7fff001fee23 = t367;
    *(uint8_t*)0x7fff001fee22 = t368;
    *(uint8_t*)0x7fff001fee21 = t369;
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
    *(uint8_t*)0x7fff001feebf = t370;
    *(uint8_t*)0x7fff001feebe = t371;
    *(uint8_t*)0x7fff001feebd = t372;
    *(uint8_t*)0x7fff001feebc = t373;
    *(uint8_t*)0x7fff001feebb = t374;
    *(uint8_t*)0x7fff001feeba = t375;
    *(uint8_t*)0x7fff001feeb9 = t376;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t377;
    *(uint8_t*)0x7fff001feec6 = t378;
    *(uint8_t*)0x7fff001feec5 = t379;
    *(uint8_t*)0x7fff001feec4 = t380;
    *(uint8_t*)0x7fff001feec3 = t381;
    *(uint8_t*)0x7fff001feec2 = t382;
    *(uint8_t*)0x7fff001feec1 = t383;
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
    *(uint8_t*)0x7fff001feee7 = t384;
    *(uint8_t*)0x7fff001feee6 = t385;
    *(uint8_t*)0x7fff001feee5 = t386;
    *(uint8_t*)0x7fff001feee4 = t387;
    *(uint8_t*)0x7fff001feee3 = t388;
    *(uint8_t*)0x7fff001feee2 = t389;
    *(uint8_t*)0x7fff001feee1 = t390;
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
    *(uint8_t*)0x7fff001feeff = t391;
    *(uint8_t*)0x7fff001feefe = t392;
    *(uint8_t*)0x7fff001feefd = t393;
    *(uint8_t*)0x7fff001feefc = t394;
    *(uint8_t*)0x7fff001feefb = t395;
    *(uint8_t*)0x7fff001feefa = t396;
    *(uint8_t*)0x7fff001feef9 = t397;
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
    *(uint8_t*)0x7fff001fef0f = t398;
    *(uint8_t*)0x7fff001fef0e = t399;
    *(uint8_t*)0x7fff001fef0d = t400;
    *(uint8_t*)0x7fff001fef0c = t401;
    *(uint8_t*)0x7fff001fef0b = t402;
    *(uint8_t*)0x7fff001fef0a = t403;
    *(uint8_t*)0x7fff001fef09 = t404;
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
    *(uint8_t*)0x7fff001fef37 = t405;
    *(uint8_t*)0x7fff001fef36 = t406;
    *(uint8_t*)0x7fff001fef35 = t407;
    *(uint8_t*)0x7fff001fef34 = t408;
    *(uint8_t*)0x7fff001fef33 = t409;
    *(uint8_t*)0x7fff001fef32 = t410;
    *(uint8_t*)0x7fff001fef31 = t411;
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
    *(uint8_t*)0x7fff001fef67 = t412;
    *(uint8_t*)0x7fff001fef66 = t413;
    *(uint8_t*)0x7fff001fef65 = t414;
    *(uint8_t*)0x7fff001fef64 = t415;
    *(uint8_t*)0x7fff001fef63 = t416;
    *(uint8_t*)0x7fff001fef62 = t417;
    *(uint8_t*)0x7fff001fef61 = t418;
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
    *(uint8_t*)0x7fff001fef7f = t419;
    *(uint8_t*)0x7fff001fef7e = t420;
    *(uint8_t*)0x7fff001fef7d = t421;
    *(uint8_t*)0x7fff001fef7c = t422;
    *(uint8_t*)0x7fff001fef7b = t423;
    *(uint8_t*)0x7fff001fef7a = t424;
    *(uint8_t*)0x7fff001fef79 = t425;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t426;
    *(uint8_t*)0x7fff001fefbe = t427;
    *(uint8_t*)0x7fff001fefbd = t428;
    *(uint8_t*)0x7fff001fefbc = t429;
    *(uint8_t*)0x7fff001fefbb = t430;
    *(uint8_t*)0x7fff001fefba = t431;
    *(uint8_t*)0x7fff001fefb9 = t432;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f1099: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180da31a4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180da31b5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180efbeec: push rbp
    *(uint8_t*)0x7fff001fee37 = t426;
    *(uint8_t*)0x7fff001fee36 = t427;
    *(uint8_t*)0x7fff001fee35 = t428;
    *(uint8_t*)0x7fff001fee34 = t429;
    *(uint8_t*)0x7fff001fee33 = t430;
    *(uint8_t*)0x7fff001fee32 = t431;
    *(uint8_t*)0x7fff001fee31 = t432;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180efbeff: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t433;
    *(uint8_t*)0x7fff001fed2e = t434;
    *(uint8_t*)0x7fff001fed2d = t435;
    *(uint8_t*)0x7fff001fed2c = t436;
    *(uint8_t*)0x7fff001fed2b = t437;
    *(uint8_t*)0x7fff001fed2a = t438;
    *(uint8_t*)0x7fff001fed29 = t439;
    *(uint64_t*)0x7fff001fed28 = v2794;

    // 0x180efbf1c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t440;
    *(uint8_t*)0x7fff001fedf6 = t441;
    *(uint8_t*)0x7fff001fedf5 = t442;
    *(uint8_t*)0x7fff001fedf4 = t443;
    *(uint8_t*)0x7fff001fedf3 = t444;
    *(uint8_t*)0x7fff001fedf2 = t445;
    *(uint8_t*)0x7fff001fedf1 = t446;
    *(uint64_t*)0x7fff001fedf0 = v2811;

    // 0x180efbf2a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x772710da0ddf350d;

    // 0x180efbf3d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x772710da0ddf350e;

    // 0x180efbf43: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2857;

    // 0x180efbf55: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t447;
    *(uint8_t*)0x7fff001fedc6 = t448;
    *(uint8_t*)0x7fff001fedc5 = t449;
    *(uint8_t*)0x7fff001fedc4 = t450;
    *(uint8_t*)0x7fff001fedc3 = t451;
    *(uint8_t*)0x7fff001fedc2 = t452;
    *(uint8_t*)0x7fff001fedc1 = t453;
    *(uint64_t*)0x7fff001fedc0 = v2872;

    // 0x180efbf64: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t454;
    *(uint8_t*)0x7fff001fee1e = t455;
    *(uint8_t*)0x7fff001fee1d = t456;
    *(uint8_t*)0x7fff001fee1c = t457;
    *(uint8_t*)0x7fff001fee1b = t458;
    *(uint8_t*)0x7fff001fee1a = t459;
    *(uint8_t*)0x7fff001fee19 = t460;
    *(uint64_t*)0x7fff001fee18 = v2889;

    // 0x180efbf6f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t461;
    *(uint8_t*)0x7fff001fede6 = t462;
    *(uint8_t*)0x7fff001fede5 = t463;
    *(uint8_t*)0x7fff001fede4 = t464;
    *(uint8_t*)0x7fff001fede3 = t465;
    *(uint8_t*)0x7fff001fede2 = t466;
    *(uint8_t*)0x7fff001fede1 = t467;
    *(uint64_t*)0x7fff001fede0 = v2904;

    // 0x180efbf7f: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x2df47b7d77b27f52;

    // 0x180efbf85: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2936;

    // 0x180efbf95: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xc6f78b20c5e56342;

    // 0x180efbf9e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2968;

    // 0x180efbfaa: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x180efbfb7: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2981;

    // 0x180efc042: mov qword ptr [rbp - 0x198], rbx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3013;

    // 0x180efc05d: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = 0x78;

    // 0x180efc080: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v3127;

    // 0x180efc0db: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa613ef423373dd2b;

    // 0x180efc116: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0xdd;
    *(uint8_t*)0x7fff001fec5a = 0xb7;
    *(uint8_t*)0x7fff001fec59 = 0x71;
    *(uint64_t*)0x7fff001fec58 = v3390;

    // 0x180efc132: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3430;

    // 0x180efc182: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3532;

    // 0x180efc18c: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v3550;

    // 0x180efc19d: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v3366;

    // 0x180efc1b8: mov dword ptr [rbp - 0xc0], r11d
    *(uint32_t*)0x7fff001fed70 = 0xddb7716a;

    // 0x180efc1d4: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v3521;

    // 0x180efc1ee: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3665;

    // 0x180efc23b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbd53b8fc624f90c1;

    // 0x180efc241: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v3771;

    // 0x180efc27f: mov ecx, esi
    *(bytes<0>*)<sym> = t468;

    // 0x180efc2b4: mov ecx, esi
    *(bytes<0>*)<sym> = t469;

    // 0x180efc2dd: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t470;
    *(uint8_t*)0x7fff001fed5e = t471;
    *(uint8_t*)0x7fff001fed5d = t472;
    *(uint8_t*)0x7fff001fed5c = t473;
    *(uint8_t*)0x7fff001fed5b = t474;
    *(uint8_t*)0x7fff001fed5a = t475;
    *(uint8_t*)0x7fff001fed59 = t476;
    *(uint64_t*)0x7fff001fed58 = v3786;

    // 0x180efc302: mov ecx, esi
    *(bytes<0>*)<sym> = t477;

    // 0x180efc30e: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t478;
    *(uint8_t*)0x7fff001fed46 = t479;
    *(uint8_t*)0x7fff001fed45 = t480;
    *(uint8_t*)0x7fff001fed44 = t481;
    *(uint8_t*)0x7fff001fed43 = t482;
    *(uint8_t*)0x7fff001fed42 = t483;
    *(uint8_t*)0x7fff001fed41 = t484;
    *(uint64_t*)0x7fff001fed40 = v3861;

    // 0x180efc32e: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4039;

    // 0x180efc359: mov ecx, esi
    *(bytes<0>*)<sym> = t485;

    // 0x180efc376: cmp r10, rsi
    *(bytes<0>*)<sym> = t486;

    // 0x180efc381: movzx ecx, cl
    *(bytes<0>*)<sym> = t487;
    *(bytes<0>*)<sym> = t488;

    // 0x180efc384: and eax, ecx
    *(bytes<0>*)<sym> = t489;

    // 0x180efc386: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t490;
    *(uint8_t*)0x7fff001fedee = t491;
    *(uint8_t*)0x7fff001feded = t492;
    *(uint8_t*)0x7fff001fedec = t493;
    *(uint8_t*)0x7fff001fedeb = t494;
    *(uint8_t*)0x7fff001fedea = t495;
    *(uint8_t*)0x7fff001fede9 = t496;
    *(uint64_t*)0x7fff001fede8 = v4155;

    // 0x180efc3ac: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0xb4;
    *(uint8_t*)0x7fff001fedb6 = 0xe2;
    *(uint8_t*)0x7fff001fedb5 = 0xb7;
    *(uint8_t*)0x7fff001fedb4 = 0x9b;
    *(uint8_t*)0x7fff001fedb3 = 0xdd;
    *(uint8_t*)0x7fff001fedb2 = 0xb7;
    *(uint8_t*)0x7fff001fedb1 = 0x71;
    *(uint64_t*)0x7fff001fedb0 = v3037;

    // 0x180efc414: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3b8b8de14febd726;

    // 0x180efc456: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v4254;

    // 0x180efc469: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfe4bbe24bc6d737e;

    // 0x180efc4ad: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x235c821d307d8784;

    // 0x180efc4bf: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4536;

    // 0x180efc4e9: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4587;

    // 0x180efc4f3: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4607;

    // 0x180efc4fd: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4620;

    // 0x180efc507: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v4633;

    // 0x180efc515: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v4658;

    // 0x180efc529: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = t497;
    *(uint8_t*)0x7fff001fed06 = t498;
    *(uint8_t*)0x7fff001fed05 = t499;
    *(uint8_t*)0x7fff001fed04 = t500;
    *(uint8_t*)0x7fff001fed03 = t501;
    *(uint8_t*)0x7fff001fed02 = t502;
    *(uint8_t*)0x7fff001fed01 = t503;
    *(uint64_t*)0x7fff001fed00 = v4692;

    // 0x180efc551: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t504;
    *(uint8_t*)0x7fff001fecae = t505;
    *(uint8_t*)0x7fff001fecad = t506;
    *(uint8_t*)0x7fff001fecac = t507;
    *(uint8_t*)0x7fff001fecab = t508;
    *(uint8_t*)0x7fff001fecaa = t509;
    *(uint8_t*)0x7fff001feca9 = t510;
    *(uint64_t*)0x7fff001feca8 = v4728;

    // 0x180efc589: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4766;

    // 0x180efc598: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t511;
    *(uint8_t*)0x7fff001fec86 = t512;
    *(uint8_t*)0x7fff001fec85 = t513;
    *(uint8_t*)0x7fff001fec84 = t514;
    *(uint8_t*)0x7fff001fec83 = t515;
    *(uint8_t*)0x7fff001fec82 = t516;
    *(uint8_t*)0x7fff001fec81 = t517;
    *(uint64_t*)0x7fff001fec80 = v4781;

    // 0x180efc5a2: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0xb7;
    *(uint8_t*)0x7fff001feca6 = 0x49;
    *(uint8_t*)0x7fff001feca5 = 0x1;
    *(uint8_t*)0x7fff001feca4 = 0x93;
    *(uint8_t*)0x7fff001feca3 = 0xa7;
    *(uint8_t*)0x7fff001feca2 = 0xea;
    *(uint8_t*)0x7fff001feca1 = 0xb7;
    *(uint64_t*)0x7fff001feca0 = v4796;

    // 0x180efc5ad: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t518;
    *(uint8_t*)0x7fff001fecee = t519;
    *(uint8_t*)0x7fff001feced = t520;
    *(uint8_t*)0x7fff001fecec = t521;
    *(uint8_t*)0x7fff001feceb = t522;
    *(uint8_t*)0x7fff001fecea = t523;
    *(uint8_t*)0x7fff001fece9 = t524;
    *(uint64_t*)0x7fff001fece8 = v4809;

    // 0x180efc5b8: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v4822;

    // 0x180efc5c3: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t525;
    *(uint8_t*)0x7fff001fec8e = t526;
    *(uint8_t*)0x7fff001fec8d = t527;
    *(uint8_t*)0x7fff001fec8c = t528;
    *(uint8_t*)0x7fff001fec8b = t529;
    *(uint8_t*)0x7fff001fec8a = t530;
    *(uint8_t*)0x7fff001fec89 = t531;
    *(uint64_t*)0x7fff001fec88 = v4835;

    // 0x180efc5d1: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t532;
    *(uint8_t*)0x7fff001fed0e = t533;
    *(uint8_t*)0x7fff001fed0d = t534;
    *(uint8_t*)0x7fff001fed0c = t535;
    *(uint8_t*)0x7fff001fed0b = t536;
    *(uint8_t*)0x7fff001fed0a = t537;
    *(uint8_t*)0x7fff001fed09 = t538;
    *(uint64_t*)0x7fff001fed08 = v4848;

    // 0x180efc5df: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t539;
    *(uint8_t*)0x7fff001fece6 = t540;
    *(uint8_t*)0x7fff001fece5 = t541;
    *(uint8_t*)0x7fff001fece4 = t542;
    *(uint8_t*)0x7fff001fece3 = t543;
    *(uint8_t*)0x7fff001fece2 = t544;
    *(uint8_t*)0x7fff001fece1 = t545;
    *(uint64_t*)0x7fff001fece0 = v4861;

    // 0x180efc5f4: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t546;
    *(uint8_t*)0x7fff001fecde = t547;
    *(uint8_t*)0x7fff001fecdd = t548;
    *(uint8_t*)0x7fff001fecdc = t549;
    *(uint8_t*)0x7fff001fecdb = t550;
    *(uint8_t*)0x7fff001fecda = t551;
    *(uint8_t*)0x7fff001fecd9 = t552;
    *(uint64_t*)0x7fff001fecd8 = v4876;

    // 0x180efc602: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x60;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x4;
    *(uint64_t*)0x7fff001fec70 = v4889;

    // 0x180efc610: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t553;
    *(uint8_t*)0x7fff001fed8e = t554;
    *(uint8_t*)0x7fff001fed8d = t555;
    *(uint8_t*)0x7fff001fed8c = t556;
    *(uint8_t*)0x7fff001fed8b = t557;
    *(uint8_t*)0x7fff001fed8a = t558;
    *(uint8_t*)0x7fff001fed89 = t559;
    *(uint64_t*)0x7fff001fed88 = v4902;

    // 0x180efc61e: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4915;

    // 0x180efc668: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x2df47b7d77b27f51;

    // 0x180efc6db: mov qword ptr [rsi + rcx], r15
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v5137;

    // 0x180efc706: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v5182;

    // 0x180efc714: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v5203;

    // 0x180efc718: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v4874;

    // 0x180efc73d: cmp r10, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180efc785: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = 0xb9;
    *(uint8_t*)0x7fff001fec96 = 0x93;
    *(uint8_t*)0x7fff001fec95 = 0x4b;
    *(uint8_t*)0x7fff001fec94 = 0x2b;
    *(uint8_t*)0x7fff001fec93 = 0x85;
    *(uint8_t*)0x7fff001fec92 = 0xce;
    *(uint8_t*)0x7fff001fec91 = 0xb2;
    *(uint64_t*)0x7fff001fec90 = v5391;

    // 0x180efc7b0: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5435;

    // 0x180efc7c1: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint64_t*)0x8 = v5454;

    // 0x180efc84f: mov qword ptr [rsi + rcx], r15
    *(uint8_t*)0x18031da17 = 0x0;
    *(uint8_t*)0x18031da16 = 0x0;
    *(uint8_t*)0x18031da15 = 0x0;
    *(uint8_t*)0x18031da14 = 0x0;
    *(uint8_t*)0x18031da13 = 0x0;
    *(uint8_t*)0x18031da12 = 0x0;
    *(uint8_t*)0x18031da11 = 0x0;
    *(uint64_t*)0x18031da10 = v5137;

    // 0x180efc88d: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v5661;

    // 0x180efc8b4: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v5741;

    // 0x180efc8d2: movups xmmword ptr [rax + rsi], xmm0
    *(uint8_t*)0x18031da2f = 0x0;
    *(uint8_t*)0x18031da2e = 0x0;
    *(uint8_t*)0x18031da2d = 0x0;
    *(uint8_t*)0x18031da2c = 0x0;
    *(uint8_t*)0x18031da2b = 0x0;
    *(uint8_t*)0x18031da2a = 0x0;
    *(uint8_t*)0x18031da29 = 0x0;
    *(uint8_t*)0x18031da28 = 0x0;
    *(uint8_t*)0x18031da27 = 0x0;
    *(uint8_t*)0x18031da26 = 0x0;
    *(uint8_t*)0x18031da25 = 0x0;
    *(uint8_t*)0x18031da24 = 0x0;
    *(uint8_t*)0x18031da23 = 0x0;
    *(uint8_t*)0x18031da22 = 0x0;
    *(uint8_t*)0x18031da21 = 0x0;
    *(uint128_t*)0x18031da20 = 0x0;

    // 0x180efc93a: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x18031da37 = 0x0;
    *(uint8_t*)0x18031da36 = 0x0;
    *(uint8_t*)0x18031da35 = 0x0;
    *(uint8_t*)0x18031da34 = 0x0;
    *(uint8_t*)0x18031da33 = 0x0;
    *(uint8_t*)0x18031da32 = 0x0;
    *(uint8_t*)0x18031da31 = 0x0;
    *(uint64_t*)0x18031da30 = v5904;

    // 0x180efc989: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x18031da3f = 0x0;
    *(uint8_t*)0x18031da3e = 0x0;
    *(uint8_t*)0x18031da3d = 0x0;
    *(uint8_t*)0x18031da3c = 0x0;
    *(uint8_t*)0x18031da3b = 0x0;
    *(uint8_t*)0x18031da3a = 0x0;
    *(uint8_t*)0x18031da39 = 0x0;
    *(uint64_t*)0x18031da38 = v5983;

    // 0x180efca38: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x18031da47 = 0x0;
    *(uint8_t*)0x18031da46 = 0x0;
    *(uint8_t*)0x18031da45 = 0x0;
    *(uint8_t*)0x18031da44 = 0x0;
    *(uint8_t*)0x18031da43 = 0x0;
    *(uint8_t*)0x18031da42 = 0x0;
    *(uint8_t*)0x18031da41 = 0x0;
    *(uint64_t*)0x18031da40 = v6185;

    // 0x180efca49: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v6208;

    // 0x180efca5a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6228;

    // 0x180efca75: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x86;
    *(uint8_t*)0x7fff001fedc6 = 0x35;
    *(uint8_t*)0x7fff001fedc5 = 0xe;
    *(uint8_t*)0x7fff001fedc4 = 0xc6;
    *(uint8_t*)0x7fff001fedc3 = 0x12;
    *(uint8_t*)0x7fff001fedc2 = 0xaf;
    *(uint8_t*)0x7fff001fedc1 = 0xf6;
    *(uint64_t*)0x7fff001fedc0 = v6269;

    // 0x180efcae9: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x180efcaf9: mov eax, r14d
    *(bytes<0>*)<sym> = t560;

    // 0x180efcafc: and eax, edi
    *(bytes<0>*)<sym> = t561;

    // 0x180efcafe: lea ecx, [r14 + 0x1c]
    *(bytes<0>*)<sym> = t562;

    // 0x180efcb02: and ecx, edi
    *(bytes<0>*)<sym> = t563;

    // 0x180efcb0b: mov edx, r8d
    *(bytes<0>*)<sym> = t564;

    // 0x180efcb0e: and edx, edi
    *(bytes<0>*)<sym> = t565;

    // 0x180efcb10: cmp ecx, eax
    *(bytes<0>*)<sym> = t566;

    // 0x180efcb12: mov r11d, r8d
    *(bytes<0>*)<sym> = t564;

    // 0x180efcb15: adc r11d, 0
    *(bytes<0>*)<sym> = t567;

    // 0x180efcb23: and eax, edi
    *(bytes<0>*)<sym> = t568;

    // 0x180efcb2c: mov ecx, r12d
    *(bytes<0>*)<sym> = t569;

    // 0x180efcb2f: and ecx, edi
    *(bytes<0>*)<sym> = t570;

    // 0x180efcb36: cmp eax, edx
    *(bytes<0>*)<sym> = t571;

    // 0x180efcb38: mov eax, r12d
    *(bytes<0>*)<sym> = t569;

    // 0x180efcb3b: adc eax, 0
    *(bytes<0>*)<sym> = t572;

    // 0x180efcb54: and edx, ebx
    *(bytes<0>*)<sym> = t573;

    // 0x180efcb5d: cmp ecx, edx
    *(bytes<0>*)<sym> = t574;

    // 0x180efcb65: movzx eax, al
    *(bytes<0>*)<sym> = t575;
    *(bytes<0>*)<sym> = t576;

    // 0x180efcb87: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6678;

    // 0x180efcb93: imul eax, dword ptr [rbp - 0x158], 0xd9d33dff
    *(bytes<0>*)<sym> = t577;

    // 0x180efcbb5: and edi, r15d
    *(bytes<0>*)<sym> = t578;

    // 0x180efcbbb: shr eax, 0x13
    *(bytes<0>*)<sym> = t579;

    // 0x180efcbc1: and ecx, r15d
    *(bytes<0>*)<sym> = t578;

    // 0x180efcbc4: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180efcbca: cmp edi, ebx
    *(bytes<0>*)<sym> = v6742;

    // 0x180efcbcf: sub eax, edx
    *(bytes<0>*)<sym> = t580;

    // 0x180efcbd1: shl eax, 0x13
    *(bytes<0>*)<sym> = t581;

    // 0x180efcbd4: or eax, ecx
    *(bytes<0>*)<sym> = t582;

    // 0x180efcbd6: mov dword ptr [r9 + r11], eax
    *(uint8_t*)0x7fff001fecf3 = t583;
    *(uint8_t*)0x7fff001fecf2 = t584;
    *(uint8_t*)0x7fff001fecf1 = t585;
    *(uint32_t*)0x7fff001fecf0 = v6829;

    // 0x180efcbda: lea ecx, [r14 + 0x20]
    *(bytes<0>*)<sym> = t586;

    // 0x180efcbe3: and ecx, eax
    *(bytes<0>*)<sym> = t587;

    // 0x180efcbe7: cmp ecx, 0x20
    *(bytes<0>*)<sym> = t588;

    // 0x180efcbed: add r8d, eax
    *(bytes<0>*)<sym> = t589;

    // 0x180efcbfc: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t590;

    // 0x180efcc06: and ecx, eax
    *(bytes<0>*)<sym> = t591;

    // 0x180efcc08: add ecx, r12d
    *(bytes<0>*)<sym> = t592;

    // 0x180efcc0d: or edx, r8d
    *(bytes<0>*)<sym> = t593;

    // 0x180efcc24: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t594;

    // 0x180efcc32: movzx eax, al
    *(bytes<0>*)<sym> = t595;
    *(bytes<0>*)<sym> = t596;

    // 0x180efcca3: and esi, r9d
    *(bytes<0>*)<sym> = t597;

    // 0x180efcca6: lea edx, [rax + r9]
    *(bytes<0>*)<sym> = t598;

    // 0x180efccac: sub edx, esi
    *(bytes<0>*)<sym> = t599;

    // 0x180efccae: sub edx, esi
    *(bytes<0>*)<sym> = t600;

    // 0x180efccb0: mov r8d, r9d
    *(bytes<0>*)<sym> = t601;

    // 0x180efccb8: and r8d, edi
    *(bytes<0>*)<sym> = t602;

    // 0x180efccbb: and ebx, edi
    *(bytes<0>*)<sym> = t603;

    // 0x180efccbd: and edx, edi
    *(bytes<0>*)<sym> = t604;

    // 0x180efccd2: shr r9d, 0x13
    *(bytes<0>*)<sym> = t605;

    // 0x180efccd6: shr eax, 0x13
    *(bytes<0>*)<sym> = t606;

    // 0x180efccd9: shr esi, 0x12
    *(bytes<0>*)<sym> = t607;

    // 0x180efccdc: cmp ebx, edx
    *(bytes<0>*)<sym> = t608;

    // 0x180efcce2: cmp ebx, r8d
    *(bytes<0>*)<sym> = t609;

    // 0x180efcce9: sub eax, esi
    *(bytes<0>*)<sym> = t610;

    // 0x180efcceb: shl eax, 0x13
    *(bytes<0>*)<sym> = t611;

    // 0x180efccee: or eax, edx
    *(bytes<0>*)<sym> = t612;

    // 0x180efccf9: sub edx, eax
    *(bytes<0>*)<sym> = t613;

    // 0x180efccfb: add edx, 0xda521d0b
    *(bytes<0>*)<sym> = t614;

    // 0x180efcd05: add edx, eax
    *(bytes<0>*)<sym> = t615;

    // 0x180efcd07: mov dword ptr [rcx + rdi], edx
    *(uint8_t*)0x18031da0b = t616;
    *(uint8_t*)0x18031da0a = t617;
    *(uint8_t*)0x18031da09 = t618;
    *(uint8_t*)0x18031da08 = t619;
    *(uint32_t*)0x18031da08 = v7300;

    // 0x180efcd16: mov ecx, r9d
    *(bytes<0>*)<sym> = t620;

    // 0x180efcd19: and ecx, eax
    *(bytes<0>*)<sym> = t621;

    // 0x180efcd1b: lea edx, [r9 + 0x20]
    *(bytes<0>*)<sym> = t622;

    // 0x180efcd1f: and edx, eax
    *(bytes<0>*)<sym> = t623;

    // 0x180efcd28: mov edi, esi
    *(bytes<0>*)<sym> = t624;

    // 0x180efcd2a: and edi, eax
    *(bytes<0>*)<sym> = t625;

    // 0x180efcd2c: cmp edx, ecx
    *(bytes<0>*)<sym> = t626;

    // 0x180efcd2e: adc esi, 0
    *(bytes<0>*)<sym> = t627;

    // 0x180efcd33: and ecx, eax
    *(bytes<0>*)<sym> = t628;

    // 0x180efcd43: cmp ecx, edi
    *(bytes<0>*)<sym> = t629;

    // 0x180efcd54: movzx eax, al
    *(bytes<0>*)<sym> = t630;
    *(bytes<0>*)<sym> = t631;

    // 0x180efcd9a: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = v6437;
    *(uint8_t*)0x7fff001fedde = v6438;
    *(uint8_t*)0x7fff001feddd = v6439;
    *(uint8_t*)0x7fff001feddc = v6440;
    *(uint8_t*)0x7fff001feddb = v6838;
    *(uint8_t*)0x7fff001fedda = v6839;
    *(uint8_t*)0x7fff001fedd9 = v6840;
    *(uint64_t*)0x7fff001fedd8 = v7520;

    // 0x180efcdde: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fecf7 = v6437;
    *(uint8_t*)0x7fff001fecf6 = v6438;
    *(uint8_t*)0x7fff001fecf5 = v6439;
    *(uint8_t*)0x7fff001fecf4 = v6440;
    *(uint8_t*)0x7fff001fecf3 = v6838;
    *(uint8_t*)0x7fff001fecf2 = v6839;
    *(uint8_t*)0x7fff001fecf1 = v6840;
    *(uint64_t*)0x7fff001fecf0 = v7520;

    // 0x180efcf4c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7994;

    // 0x180efcfb0: mov qword ptr [rsi + r9], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x86;
    *(uint8_t*)0x7fff001fecf6 = 0x35;
    *(uint8_t*)0x7fff001fecf5 = 0xe;
    *(uint8_t*)0x7fff001fecf4 = 0xc6;
    *(uint8_t*)0x7fff001fecf3 = 0x12;
    *(uint8_t*)0x7fff001fecf2 = 0xaf;
    *(uint8_t*)0x7fff001fecf1 = 0xf6;
    *(uint64_t*)0x7fff001fecf0 = v8089;

    // 0x180efcfc2: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v8113;

    // 0x180efd004: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t632;
    *(uint8_t*)0x7fff001fed66 = t633;
    *(uint8_t*)0x7fff001fed65 = t634;
    *(uint8_t*)0x7fff001fed64 = t635;
    *(uint8_t*)0x7fff001fed63 = t636;
    *(uint8_t*)0x7fff001fed62 = t637;
    *(uint8_t*)0x7fff001fed61 = t638;
    *(uint64_t*)0x7fff001fed60 = v8172;

    // 0x180efd01c: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t639;
    *(uint8_t*)0x7fff001fed76 = t640;
    *(uint8_t*)0x7fff001fed75 = t641;
    *(uint8_t*)0x7fff001fed74 = t642;
    *(uint8_t*)0x7fff001fed73 = t643;
    *(uint8_t*)0x7fff001fed72 = t644;
    *(uint8_t*)0x7fff001fed71 = t645;
    *(uint64_t*)0x7fff001fed70 = v8191;

    // 0x180efd02a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t646;
    *(uint8_t*)0x7fff001fed6e = t647;
    *(uint8_t*)0x7fff001fed6d = t648;
    *(uint8_t*)0x7fff001fed6c = t649;
    *(uint8_t*)0x7fff001fed6b = t650;
    *(uint8_t*)0x7fff001fed6a = t651;
    *(uint8_t*)0x7fff001fed69 = t652;
    *(uint64_t*)0x7fff001fed68 = v8213;

    // 0x180efd055: mov ecx, edi
    *(bytes<0>*)<sym> = t653;

    // 0x180efd143: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x4f;
    *(uint8_t*)0x7fff001fed3e = 0x48;
    *(uint8_t*)0x7fff001fed3d = 0xdb;
    *(uint8_t*)0x7fff001fed3c = 0xa4;
    *(uint8_t*)0x7fff001fed3b = 0xed;
    *(uint8_t*)0x7fff001fed3a = 0xa;
    *(uint8_t*)0x7fff001fed39 = 0x4a;
    *(uint64_t*)0x7fff001fed38 = v8508;

    // 0x180efd1ac: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t654;
    *(uint8_t*)0x7fff001fed36 = t655;
    *(uint8_t*)0x7fff001fed35 = t656;
    *(uint8_t*)0x7fff001fed34 = t657;
    *(uint8_t*)0x7fff001fed33 = t658;
    *(uint8_t*)0x7fff001fed32 = t659;
    *(uint8_t*)0x7fff001fed31 = t660;
    *(uint64_t*)0x7fff001fed30 = v8628;

    // 0x180efd1db: mov qword ptr [rcx], rsi
    *(uint8_t*)0x7fff001fee47 = t654;
    *(uint8_t*)0x7fff001fee46 = t655;
    *(uint8_t*)0x7fff001fee45 = t656;
    *(uint8_t*)0x7fff001fee44 = t657;
    *(uint8_t*)0x7fff001fee43 = t658;
    *(uint8_t*)0x7fff001fee42 = t659;
    *(uint8_t*)0x7fff001fee41 = t660;
    *(uint64_t*)0x7fff001fee40 = v8628;

    // 0x180efd1de: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t661;
    *(uint8_t*)0x7fff001fee4e = t662;
    *(uint8_t*)0x7fff001fee4d = t663;
    *(uint8_t*)0x7fff001fee4c = t664;
    *(uint8_t*)0x7fff001fee4b = t665;
    *(uint8_t*)0x7fff001fee4a = t666;
    *(uint8_t*)0x7fff001fee49 = t667;
    *(uint64_t*)0x7fff001fee48 = v8664;

    // 0x180efd1ec: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t668;
    *(uint8_t*)0x7fff001fed0e = t669;
    *(uint8_t*)0x7fff001fed0d = t670;
    *(uint8_t*)0x7fff001fed0c = t671;
    *(uint8_t*)0x7fff001fed0b = t672;
    *(uint8_t*)0x7fff001fed0a = t673;
    *(uint8_t*)0x7fff001fed09 = t674;
    *(uint64_t*)0x7fff001fed08 = v8698;

    // 0x180efd1f7: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8717;

    // 0x180efd205: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t675;
    *(uint8_t*)0x7fff001fed46 = t676;
    *(uint8_t*)0x7fff001fed45 = t677;
    *(uint8_t*)0x7fff001fed44 = t678;
    *(uint8_t*)0x7fff001fed43 = t679;
    *(uint8_t*)0x7fff001fed42 = t680;
    *(uint8_t*)0x7fff001fed41 = t681;
    *(uint64_t*)0x7fff001fed40 = v8734;

    // 0x180efd223: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = v6437;
    *(uint8_t*)0x7fff001fee06 = v6438;
    *(uint8_t*)0x7fff001fee05 = v6439;
    *(uint8_t*)0x7fff001fee04 = v6440;
    *(uint8_t*)0x7fff001fee03 = v6838;
    *(uint8_t*)0x7fff001fee02 = v6839;
    *(uint8_t*)0x7fff001fee01 = v6840;
    *(uint64_t*)0x7fff001fee00 = v8747;

    // 0x180efd275: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t682;
    *(uint8_t*)0x7fff001fedce = t683;
    *(uint8_t*)0x7fff001fedcd = t684;
    *(uint8_t*)0x7fff001fedcc = t685;
    *(uint8_t*)0x7fff001fedcb = t686;
    *(uint8_t*)0x7fff001fedca = t687;
    *(uint8_t*)0x7fff001fedc9 = t688;
    *(uint64_t*)0x7fff001fedc8 = v8843;

    // 0x180efd27d: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t689;
    *(uint8_t*)0x7fff001fed96 = t690;
    *(uint8_t*)0x7fff001fed95 = t691;
    *(uint8_t*)0x7fff001fed94 = t692;
    *(uint8_t*)0x7fff001fed93 = t693;
    *(uint8_t*)0x7fff001fed92 = t694;
    *(uint8_t*)0x7fff001fed91 = t695;
    *(uint64_t*)0x7fff001fed90 = v8858;

    // 0x180efd299: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t696;
    *(uint8_t*)0x7fff001fedd6 = t697;
    *(uint8_t*)0x7fff001fedd5 = t698;
    *(uint8_t*)0x7fff001fedd4 = t699;
    *(uint8_t*)0x7fff001fedd3 = t700;
    *(uint8_t*)0x7fff001fedd2 = t701;
    *(uint8_t*)0x7fff001fedd1 = t702;
    *(uint64_t*)0x7fff001fedd0 = v8883;

    // 0x180efd29d: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v8732;

    // 0x180efd2b5: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v8925;

    // 0x180efd2bc: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8911;

    // 0x180efd2f8: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8997;

    // 0x180efd31b: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9020;

    // 0x180efd32c: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9045;

    // 0x180efd356: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0xce;
    *(uint8_t*)0x7fff001fed7e = 0x71;
    *(uint8_t*)0x7fff001fed7d = 0x8;
    *(uint8_t*)0x7fff001fed7c = 0x5f;
    *(uint8_t*)0x7fff001fed7b = 0x33;
    *(uint8_t*)0x7fff001fed7a = 0xa7;
    *(uint8_t*)0x7fff001fed79 = 0xe4;
    *(uint64_t*)0x7fff001fed78 = v9080;

    // 0x180efd371: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t703;
    *(uint8_t*)0x7fff001fedf6 = t704;
    *(uint8_t*)0x7fff001fedf5 = t705;
    *(uint8_t*)0x7fff001fedf4 = t706;
    *(uint8_t*)0x7fff001fedf3 = t707;
    *(uint8_t*)0x7fff001fedf2 = t708;
    *(uint8_t*)0x7fff001fedf1 = t709;
    *(uint64_t*)0x7fff001fedf0 = v9113;

    // 0x180efd378: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t710;
    *(uint8_t*)0x7fff001fedee = t711;
    *(uint8_t*)0x7fff001feded = t712;
    *(uint8_t*)0x7fff001fedec = t713;
    *(uint8_t*)0x7fff001fedeb = t714;
    *(uint8_t*)0x7fff001fedea = t715;
    *(uint8_t*)0x7fff001fede9 = t716;
    *(uint64_t*)0x7fff001fede8 = v9128;

    // 0x180efd3ba: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = t717;
    *(uint8_t*)0x7fff001fed8e = t718;
    *(uint8_t*)0x7fff001fed8d = t719;
    *(uint8_t*)0x7fff001fed8c = t720;
    *(uint8_t*)0x7fff001fed8b = t721;
    *(uint8_t*)0x7fff001fed8a = t722;
    *(uint8_t*)0x7fff001fed89 = t723;
    *(uint64_t*)0x7fff001fed88 = v8961;

    // 0x180efd3c4: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t724;
    *(uint8_t*)0x7fff001fedfe = t725;
    *(uint8_t*)0x7fff001fedfd = t726;
    *(uint8_t*)0x7fff001fedfc = t727;
    *(uint8_t*)0x7fff001fedfb = t728;
    *(uint8_t*)0x7fff001fedfa = t729;
    *(uint8_t*)0x7fff001fedf9 = t730;
    *(uint64_t*)0x7fff001fedf8 = v8991;

    // 0x180efd3db: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t731;
    *(uint8_t*)0x7fff001fede6 = t732;
    *(uint8_t*)0x7fff001fede5 = t733;
    *(uint8_t*)0x7fff001fede4 = t734;
    *(uint8_t*)0x7fff001fede3 = t735;
    *(uint8_t*)0x7fff001fede2 = t736;
    *(uint8_t*)0x7fff001fede1 = t737;
    *(uint64_t*)0x7fff001fede0 = v9248;

    // 0x180efd3f4: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t738;
    *(uint8_t*)0x7fff001fee26 = t739;
    *(uint8_t*)0x7fff001fee25 = t740;
    *(uint8_t*)0x7fff001fee24 = t741;
    *(uint8_t*)0x7fff001fee23 = t742;
    *(uint8_t*)0x7fff001fee22 = t743;
    *(uint8_t*)0x7fff001fee21 = t744;
    *(uint64_t*)0x7fff001fee20 = v9283;

    // 0x180efd45b: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = t745;
    *(uint8_t*)0x7fff001fedbe = t746;
    *(uint8_t*)0x7fff001fedbd = t747;
    *(uint8_t*)0x7fff001fedbc = t748;
    *(uint8_t*)0x7fff001fedbb = t749;
    *(uint8_t*)0x7fff001fedba = t750;
    *(uint8_t*)0x7fff001fedb9 = t751;
    *(uint64_t*)0x7fff001fedb8 = v9406;

    // 0x180efd46d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9445;

    // 0x180efd475: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9460;

    // 0x180efd48e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t752;
    *(uint8_t*)0x7fff001fee1e = t753;
    *(uint8_t*)0x7fff001fee1d = t754;
    *(uint8_t*)0x7fff001fee1c = t755;
    *(uint8_t*)0x7fff001fee1b = t756;
    *(uint8_t*)0x7fff001fee1a = t757;
    *(uint8_t*)0x7fff001fee19 = t758;
    *(uint64_t*)0x7fff001fee18 = v9493;

    // 0x180efd4a9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9528;

    // 0x180efd528: mov qword ptr [r15 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t759;
    *(uint8_t*)0x7fff001fee7e = t760;
    *(uint8_t*)0x7fff001fee7d = t761;
    *(uint8_t*)0x7fff001fee7c = t762;
    *(uint8_t*)0x7fff001fee7b = t763;
    *(uint8_t*)0x7fff001fee7a = t764;
    *(uint8_t*)0x7fff001fee79 = t765;
    *(uint64_t*)0x7fff001fee78 = v9671;

    // 0x180efd586: mov qword ptr [r15 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t766;
    *(uint8_t*)0x7fff001feebe = t767;
    *(uint8_t*)0x7fff001feebd = t768;
    *(uint8_t*)0x7fff001feebc = t769;
    *(uint8_t*)0x7fff001feebb = t770;
    *(uint8_t*)0x7fff001feeba = t771;
    *(uint8_t*)0x7fff001feeb9 = t772;
    *(uint64_t*)0x7fff001feeb8 = v9802;

    // 0x180efd605: mov qword ptr [r15 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t773;
    *(uint8_t*)0x7fff001feec6 = t774;
    *(uint8_t*)0x7fff001feec5 = t775;
    *(uint8_t*)0x7fff001feec4 = t776;
    *(uint8_t*)0x7fff001feec3 = t777;
    *(uint8_t*)0x7fff001feec2 = t778;
    *(uint8_t*)0x7fff001feec1 = t779;
    *(uint64_t*)0x7fff001feec0 = v9988;

    // 0x180efd613: mov qword ptr [r15 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v10007;

    // 0x180efd621: mov qword ptr [r15 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t780;
    *(uint8_t*)0x7fff001feee6 = t781;
    *(uint8_t*)0x7fff001feee5 = t782;
    *(uint8_t*)0x7fff001feee4 = t783;
    *(uint8_t*)0x7fff001feee3 = t784;
    *(uint8_t*)0x7fff001feee2 = t785;
    *(uint8_t*)0x7fff001feee1 = t786;
    *(uint64_t*)0x7fff001feee0 = v10020;

    // 0x180efd652: mov qword ptr [r15 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t787;
    *(uint8_t*)0x7fff001feefe = t788;
    *(uint8_t*)0x7fff001feefd = t789;
    *(uint8_t*)0x7fff001feefc = t790;
    *(uint8_t*)0x7fff001feefb = t791;
    *(uint8_t*)0x7fff001feefa = t792;
    *(uint8_t*)0x7fff001feef9 = t793;
    *(uint64_t*)0x7fff001feef8 = v10051;

    // 0x180efd6be: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t794;
    *(uint8_t*)0x7fff001fef0e = t795;
    *(uint8_t*)0x7fff001fef0d = t796;
    *(uint8_t*)0x7fff001fef0c = t797;
    *(uint8_t*)0x7fff001fef0b = t798;
    *(uint8_t*)0x7fff001fef0a = t799;
    *(uint8_t*)0x7fff001fef09 = t800;
    *(uint64_t*)0x7fff001fef08 = v10211;

    // 0x180efd6fe: mov ecx, r11d
    *(bytes<0>*)<sym> = t801;

    // 0x180efd70f: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t802;
    *(uint8_t*)0x7fff001fef36 = t803;
    *(uint8_t*)0x7fff001fef35 = t804;
    *(uint8_t*)0x7fff001fef34 = t805;
    *(uint8_t*)0x7fff001fef33 = t806;
    *(uint8_t*)0x7fff001fef32 = t807;
    *(uint8_t*)0x7fff001fef31 = t808;
    *(uint64_t*)0x7fff001fef30 = v10287;

    // 0x180efd738: mov ecx, r11d
    *(bytes<0>*)<sym> = t801;

    // 0x180efd790: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v10423;

    // 0x180efd825: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t809;
    *(uint8_t*)0x7fff001fefb6 = t810;
    *(uint8_t*)0x7fff001fefb5 = t811;
    *(uint8_t*)0x7fff001fefb4 = t812;
    *(uint8_t*)0x7fff001fefb3 = t813;
    *(uint8_t*)0x7fff001fefb2 = t814;
    *(uint8_t*)0x7fff001fefb1 = t815;
    *(uint64_t*)0x7fff001fefb0 = v10599;

    // 0x180efd86f: mov qword ptr [r12 + 0x190], r8
    *(uint64_t*)0x7fff001fefd0 = v10665;

    // 0x180efd897: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t816;
    *(uint8_t*)0x7fff001fefde = t817;
    *(uint8_t*)0x7fff001fefdd = t818;
    *(uint8_t*)0x7fff001fefdc = t819;
    *(uint8_t*)0x7fff001fefdb = t820;
    *(uint8_t*)0x7fff001fefda = t821;
    *(uint8_t*)0x7fff001fefd9 = t822;
    *(uint64_t*)0x7fff001fefd8 = v10714;

    // 0x1803a5c5d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x5c;
    *(uint64_t*)0x7fff001fee38 = 0x1803a5c62;

    // 0x1803a5c6a: call 0x18004c3aa
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x5c;
    *(uint64_t*)0x7fff001feff8 = 0x1803a5c6f;

    // 0x18004c3aa: push r15
    *(uint8_t*)0x7fff001feff7 = t823;
    *(uint8_t*)0x7fff001feff6 = t824;
    *(uint8_t*)0x7fff001feff5 = t825;
    *(uint8_t*)0x7fff001feff4 = t826;
    *(uint8_t*)0x7fff001feff3 = t827;
    *(uint8_t*)0x7fff001feff2 = t828;
    *(uint8_t*)0x7fff001feff1 = t829;
    *(uint64_t*)0x7fff001feff0 = v10861;

    // 0x18004c3ac: push r14
    *(uint8_t*)0x7fff001fefef = t830;
    *(uint8_t*)0x7fff001fefee = t831;
    *(uint8_t*)0x7fff001fefed = t832;
    *(uint8_t*)0x7fff001fefec = t833;
    *(uint8_t*)0x7fff001fefeb = t834;
    *(uint8_t*)0x7fff001fefea = t835;
    *(uint8_t*)0x7fff001fefe9 = t836;
    *(uint64_t*)0x7fff001fefe8 = v10865;

    // 0x18004c3ae: push r13
    *(uint8_t*)0x7fff001fefe7 = t837;
    *(uint8_t*)0x7fff001fefe6 = t838;
    *(uint8_t*)0x7fff001fefe5 = t839;
    *(uint8_t*)0x7fff001fefe4 = t840;
    *(uint8_t*)0x7fff001fefe3 = t841;
    *(uint8_t*)0x7fff001fefe2 = t842;
    *(uint8_t*)0x7fff001fefe1 = t843;
    *(uint64_t*)0x7fff001fefe0 = v10885;

    // 0x18004c3b0: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10875;

    // 0x18004c3b2: push rsi
    *(uint8_t*)0x7fff001fefd7 = t844;
    *(uint8_t*)0x7fff001fefd6 = t845;
    *(uint8_t*)0x7fff001fefd5 = t846;
    *(uint8_t*)0x7fff001fefd4 = t847;
    *(uint8_t*)0x7fff001fefd3 = t848;
    *(uint8_t*)0x7fff001fefd2 = t849;
    *(uint8_t*)0x7fff001fefd1 = t850;
    *(uint64_t*)0x7fff001fefd0 = v10881;

    // 0x18004c3b3: push rdi
    *(uint8_t*)0x7fff001fefcf = t851;
    *(uint8_t*)0x7fff001fefce = t852;
    *(uint8_t*)0x7fff001fefcd = t853;
    *(uint8_t*)0x7fff001fefcc = t854;
    *(uint8_t*)0x7fff001fefcb = t855;
    *(uint8_t*)0x7fff001fefca = t856;
    *(uint8_t*)0x7fff001fefc9 = t857;
    *(uint64_t*)0x7fff001fefc8 = v10839;

    // 0x18004c3b4: push rbp
    *(uint8_t*)0x7fff001fefc7 = t858;
    *(uint8_t*)0x7fff001fefc6 = t859;
    *(uint8_t*)0x7fff001fefc5 = t860;
    *(uint8_t*)0x7fff001fefc4 = t861;
    *(uint8_t*)0x7fff001fefc3 = t862;
    *(uint8_t*)0x7fff001fefc2 = t863;
    *(uint8_t*)0x7fff001fefc1 = t864;
    *(uint64_t*)0x7fff001fefc0 = v10895;

    // 0x18004c3b5: push rbx
    *(uint8_t*)0x7fff001fefbf = t865;
    *(uint8_t*)0x7fff001fefbe = t866;
    *(uint8_t*)0x7fff001fefbd = t867;
    *(uint8_t*)0x7fff001fefbc = t868;
    *(uint8_t*)0x7fff001fefbb = t869;
    *(uint8_t*)0x7fff001fefba = t870;
    *(uint8_t*)0x7fff001fefb9 = t871;
    *(uint64_t*)0x7fff001fefb8 = v10873;

    // 0x18004c448: cmp r8, rdi
    *(bytes<0>*)<sym> = t872;

    // 0x18004c497: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0x4;
    *(uint8_t*)0x7fff001fef89 = 0xc4;
    *(uint64_t*)0x7fff001fef88 = 0x18004c49a;
```
