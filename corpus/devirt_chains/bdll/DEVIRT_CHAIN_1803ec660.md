# Devirtualized pseudocode — chain bdll_1803ec660

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ec660` |
| seed | `0x45ac68a6ab91c45c` |
| insns_emulated | `1664` |
| expected_insns | `14346` |
| halt_reason | `cpu_fault=3 (disasm='cvtsi2ss xmm0, rax' va=0x180390015)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180390015` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1455 |
| raw mem_writes | 1712 |
| stmts after lifting | 3167 |
| constant-only writes before fold | 1893 |
| constant-only writes after fold  | 1893 |
| byte-stores coalesced | 167 |
| stmts killed by DCE | 1079 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x74fc556bc0433240
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x180390015
```

## CSE common sub-expressions

```
    t1 = (v2950 * v2053)
    t2 = (v3075 * v2985)
    t3 = (v3092 & v3119)
    t4 = (v3077 >> 0x29)
    t5 = zext<?>(v3259)
    t6 = zext<?>(v3275)
    t7 = zext<?>(v3292)
    t8 = zext<?>(v3301)
    t9 = zext<?>(v3313)
   t10 = (v3332 & v3334)
   t11 = zext<?>(v3354)
   t12 = zext<?>(v3393)
   t13 = zext<?>(v3412)
   t14 = zext<?>(v3420)
   t15 = (v3429 << 0x28)
   t16 = (v3457 & v3472)
   t17 = zext<?>(v3499)
   t18 = concat(0x0, (((~(v3524) & ~(v3528)) == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3532)
   t20 = (v3533 << 0x29)
   t21 = (v3542 - v3544)
   t22 = (v3546 + v3535)
   t23 = (v3568 + 0x8)
   t24 = (v3570 & v3472)
   t25 = zext<?>(v3593)
   t26 = (v3594 << 0x29)
   t27 = (v3602 | v3578)
   t28 = (v3629 - v3544)
   t29 = (v3641 & v3472)
   t30 = (v3650 & v3472)
   t31 = (v3004 >> 0x29)
   t32 = zext<?>(v3683)
   t33 = (v3684 << 0x29)
   t34 = (v3692 | v3652)
   t35 = (v3708 ^ v3706)
   t36 = (v3710 * v3706)
   t37 = (v3721 >> 0x3c)
   t38 = (v3730 >> 0x20)
   t39 = (v3732 >> (zext<64>(extract<7:0>(v3723)) & 0x3f))
   t40 = (v3739 ^ v3717)
   t41 = (v3746 * v3706)
   t42 = (v3761 ^ v3759)
   t43 = (v3763 * v3759)
   t44 = (v3774 >> 0x3c)
   t45 = (v3783 >> 0x20)
   t46 = (v3785 >> (zext<64>(extract<7:0>(v3776)) & 0x3f))
   t47 = (v3792 ^ v3770)
   t48 = (v3799 * v3759)
   t49 = (v3806 ^ v3757)
   t50 = (v3819 ^ v3810)
   t51 = (v3830 ^ v3828)
   t52 = (v3843 * v3828)
   t53 = (v3854 >> 0x3c)
   t54 = (v3863 >> 0x20)
   t55 = (v3865 >> (zext<64>(extract<7:0>(v3856)) & 0x3f))
   t56 = (v3872 ^ v3850)
   t57 = (v3879 * v3828)
   t58 = (v3886 ^ v3817)
   t59 = (v3908 ^ v3890)
   t60 = (v3910 | v3821)
   t61 = concat(0x0, ((v3929 == 1) ? 0x1 : 0x0))
   t62 = (v3699 ^ v3933)
   t63 = (v3935 * v3933)
   t64 = (v3946 >> 0x3c)
   t65 = (v3955 >> 0x20)
   t66 = (v3957 >> (zext<64>(extract<7:0>(v3948)) & 0x3f))
   t67 = (v3964 ^ v3942)
   t68 = (v3971 * v3933)
   t69 = (v3978 ^ v3817)
   t70 = concat(0x0, ((v3997 == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v4003)
   t72 = (v4013 - v3609)
   t73 = (v4017 * v4004)
   t74 = (v4025 + v3631)
   t75 = (v4043 >> 0x29)
   t76 = (v4041 + 0x10)
   t77 = (v4063 & v3659)
   t78 = zext<?>(v4086)
   t79 = (v4087 << 0x29)
   t80 = (v4095 | v4071)
   t81 = (v4109 - v4102)
   t82 = (v4102 - v3639)
   t83 = (v4111 * v4004)
   t84 = (v4140 + v4119)
   t85 = (v4246 * v4127)
   t86 = (v4272 + v4280)
   t87 = (v5648 * v5641)
   t88 = (v5650 + v4671)
   t89 = (0x8 + v5670)
   t90 = (v5672 & v5674)
   t91 = zext<?>(v5693)
   t92 = zext<?>(v5696)
   t93 = (v5697 << 0x29)
   t94 = (v5705 | v5676)
   t95 = (v5745 - v5730)
   t96 = (v5766 - v5712)
   t97 = -(v5796)
   t98 = (v5798 & v5674)
   t99 = -(v5670)
  t100 = zext<?>(v5844)
  t101 = zext<?>(v5853)
  t102 = (v5817 & v5813)
  t103 = zext<?>(v5877)
  t104 = (v5878 << 0x29)
  t105 = (v5886 | v5862)
  t106 = (v5902 ^ v5900)
  t107 = (v5906 * v5900)
  t108 = (v5917 >> 0x3c)
  t109 = (v5926 >> 0x20)
  t110 = (v5928 >> (zext<64>(extract<7:0>(v5919)) & 0x3f))
  t111 = (v5935 ^ v5913)
  t112 = (v5942 * v5900)
  t113 = (v5957 ^ v5955)
  t114 = (v5961 * v5955)
  t115 = (v5972 >> 0x3c)
  t116 = (v5981 >> 0x20)
  t117 = (v5983 >> (zext<64>(extract<7:0>(v5974)) & 0x3f))
  t118 = (v5990 ^ v5968)
  t119 = (v5997 * v5955)
  t120 = (v6004 ^ v5953)
  t121 = concat(0x0, ((v6032 == 1) ? 0x1 : 0x0))
  t122 = (v6038 ^ v6036)
  t123 = (v6053 * v6036)
  t124 = (v6064 >> 0x3c)
  t125 = (v6073 >> 0x20)
  t126 = (v6075 >> (zext<64>(extract<7:0>(v6066)) & 0x3f))
  t127 = (v6082 ^ v6060)
  t128 = (v6089 * v6036)
  t129 = (v6096 ^ v6015)
  t130 = concat(0x0, ((v6126 == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v6132)
  t132 = (v6151 ^ v6149)
  t133 = (v6153 * v6149)
  t134 = (v6164 >> 0x3c)
  t135 = (v6173 >> 0x20)
  t136 = (v6175 >> (zext<64>(extract<7:0>(v6166)) & 0x3f))
  t137 = (v6182 ^ v6160)
  t138 = (v6189 * v6149)
  t139 = (v6196 ^ v6015)
  t140 = concat(0x0, ((v6215 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v6230)
  t142 = (v5641 | v6231)
  t143 = (v6245 * v5768)
  t144 = (v6247 + v5747)
  t145 = (v6294 * v6238)
  t146 = (v6302 + v6282)
  t147 = (v6374 * v6238)
  t148 = (v6390 + v6382)
  t149 = (v6550 * v6238)
  t150 = (v6558 + v6540)
  t151 = (v6730 * v6238)
  t152 = (v6712 + v6738)
  t153 = (v6779 * v6238)
  t154 = (v6787 + v6793)
  t155 = (v6820 + v6738)
  t156 = (v6867 ^ v6863)
  t157 = (v6869 * v6863)
  t158 = (v6880 >> 0x3c)
  t159 = (v6889 >> 0x20)
  t160 = (v6891 >> (zext<64>(extract<7:0>(v6882)) & 0x3f))
  t161 = (v6865 ^ v6905)
  t162 = (v6907 * v6905)
  t163 = (v6918 >> 0x3c)
  t164 = (v6927 >> 0x20)
  t165 = (v6929 >> (zext<64>(extract<7:0>(v6920)) & 0x3f))
  t166 = zext<?>(v6943)
  t167 = zext<?>(v6951)
  t168 = zext<?>(v6956)
  t169 = zext<?>(v6964)
  t170 = zext<?>(v6969)
  t171 = concat(extract<63:8>(v6970), (extract<7:0>(v6969) ^ 0x63))
  t172 = concat(extract<63:8>(v6970), ((extract<7:0>(v6969) ^ 0x63) + 0x48))
  t173 = zext<?>(v7022)
  t174 = (v6988 << (zext<64>(((extract<7:0>(v6969) ^ 0x63) + 0x48)) & 0x3f))
  t175 = (v6856 * v5768)
  t176 = (v7047 & v7049)
  t177 = (v7091 >> 0x14)
  t178 = (v7093 & v7049)
  t179 = (v7051 * v3336)
  t180 = (v7152 * v3394)
  t181 = (v7025 >> 0x28)
  t182 = (v7107 & v7158)
  t183 = (v7100 * v3314)
  t184 = zext<?>(v7182)
  t185 = zext<?>(v7185)
  t186 = (v7241 + v7032)
  t187 = (v7178 + v7154)
  t188 = (v7298 << 0x14)
  t189 = (v7355 + v7340)
  t190 = (v7371 << 0x28)
  t191 = (v7400 & v7402)
  t192 = (v7413 & v7402)
  t193 = zext<?>(v7422)
  t194 = (v7415 - v5712)
  t195 = (v7446 - v7032)
  t196 = (v7438 << 0x29)
  t197 = (v7454 + v7462)
  t198 = (v7469 * v7477)
  t199 = (v7479 + v7243)
  t200 = (v7765 * v7477)
  t201 = zext<?>(v8290)
  t202 = (v8311 ^ v8309)
  t203 = (v8313 * v8309)
  t204 = (v8324 >> 0x3c)
  t205 = (v8333 >> 0x20)
  t206 = (v8337 >> (zext<64>(extract<7:0>(v8326)) & 0x3f))
  t207 = (v8344 ^ v8335)
  t208 = (v8369 * v8309)
  t209 = (v8376 ^ v6015)
  t210 = (v8431 + v8406)
  t211 = (v8497 + v8447)
  t212 = (v8945 ^ v8943)
  t213 = (v8947 * v8943)
  t214 = (v8958 >> 0x3c)
  t215 = (v8967 >> 0x20)
  t216 = (v8969 >> (zext<64>(extract<7:0>(v8960)) & 0x3f))
  t217 = (v8976 ^ v8954)
  t218 = (v8992 * v8943)
  t219 = (v8999 ^ v3817)
  t220 = (v9078 + v9070)
  t221 = -(v9172)
  t222 = (v10102 - v10118)
  t223 = (v10158 * v10142)
  t224 = (v10160 - v10150)
  t225 = (v10186 * v10142)
  t226 = (v10142 * v10192)
  t227 = (v10198 * v10192)
  t228 = (v10194 - v10178)
  t229 = (v10188 - v10178)
  t230 = (v10200 - v10178)
  t231 = -(v10505)
  t232 = -(v10521)
  t233 = (v10612 * v10505)
  t234 = (v10841 + v10765)
  t235 = (v10851 + v8406)
  t236 = (v10877 + v10875)
  t237 = (v10765 + v9003)
  t238 = (v11004 + v10996)
  t239 = extract<63:56>(v2059)
  t240 = extract<55:48>(v2059)
  t241 = extract<47:40>(v2059)
  t242 = extract<39:32>(v2059)
  t243 = extract<31:24>(v2059)
  t244 = extract<23:16>(v2059)
  t245 = extract<15:8>(v2059)
  t246 = extract<63:56>(v2050)
  t247 = extract<55:48>(v2050)
  t248 = extract<47:40>(v2050)
  t249 = extract<39:32>(v2050)
  t250 = extract<31:24>(v2050)
  t251 = extract<23:16>(v2050)
  t252 = extract<15:8>(v2050)
  t253 = extract<63:56>(v2056)
  t254 = extract<55:48>(v2056)
  t255 = extract<47:40>(v2056)
  t256 = extract<39:32>(v2056)
  t257 = extract<31:24>(v2056)
  t258 = extract<23:16>(v2056)
  t259 = extract<15:8>(v2056)
  t260 = extract<63:56>(v2048)
  t261 = extract<55:48>(v2048)
  t262 = extract<47:40>(v2048)
  t263 = extract<39:32>(v2048)
  t264 = extract<31:24>(v2048)
  t265 = extract<23:16>(v2048)
  t266 = extract<15:8>(v2048)
  t267 = extract<63:56>(v2049)
  t268 = extract<55:48>(v2049)
  t269 = extract<47:40>(v2049)
  t270 = extract<39:32>(v2049)
  t271 = extract<31:24>(v2049)
  t272 = extract<23:16>(v2049)
  t273 = extract<15:8>(v2049)
  t274 = extract<63:56>(v2055)
  t275 = extract<55:48>(v2055)
  t276 = extract<47:40>(v2055)
  t277 = extract<39:32>(v2055)
  t278 = extract<31:24>(v2055)
  t279 = extract<23:16>(v2055)
  t280 = extract<15:8>(v2055)
  t281 = extract<63:56>(v2054)
  t282 = extract<55:48>(v2054)
  t283 = extract<47:40>(v2054)
  t284 = extract<39:32>(v2054)
  t285 = extract<31:24>(v2054)
  t286 = extract<23:16>(v2054)
  t287 = extract<15:8>(v2054)
  t288 = extract<63:56>(v2051)
  t289 = extract<55:48>(v2051)
  t290 = extract<47:40>(v2051)
  t291 = extract<39:32>(v2051)
  t292 = extract<31:24>(v2051)
  t293 = extract<23:16>(v2051)
  t294 = extract<15:8>(v2051)
  t295 = extract<63:56>(v2247)
  t296 = extract<55:48>(v2247)
  t297 = extract<47:40>(v2247)
  t298 = extract<39:32>(v2247)
  t299 = extract<31:24>(v2247)
  t300 = extract<23:16>(v2247)
  t301 = extract<15:8>(v2247)
  t302 = extract<63:56>(v2058)
  t303 = extract<55:48>(v2058)
  t304 = extract<47:40>(v2058)
  t305 = extract<39:32>(v2058)
  t306 = extract<31:24>(v2058)
  t307 = extract<23:16>(v2058)
  t308 = extract<15:8>(v2058)
  t309 = extract<63:56>(v2053)
  t310 = extract<55:48>(v2053)
  t311 = extract<47:40>(v2053)
  t312 = extract<39:32>(v2053)
  t313 = extract<31:24>(v2053)
  t314 = extract<23:16>(v2053)
  t315 = extract<15:8>(v2053)
  t316 = extract<63:56>(v2057)
  t317 = extract<55:48>(v2057)
  t318 = extract<47:40>(v2057)
  t319 = extract<39:32>(v2057)
  t320 = extract<31:24>(v2057)
  t321 = extract<23:16>(v2057)
  t322 = extract<15:8>(v2057)
  t323 = extract<63:56>(v2818)
  t324 = extract<55:48>(v2818)
  t325 = extract<47:40>(v2818)
  t326 = extract<39:32>(v2818)
  t327 = extract<31:24>(v2818)
  t328 = extract<23:16>(v2818)
  t329 = extract<15:8>(v2818)
  t330 = extract<63:56>(v2844)
  t331 = extract<55:48>(v2844)
  t332 = extract<47:40>(v2844)
  t333 = extract<39:32>(v2844)
  t334 = extract<31:24>(v2844)
  t335 = extract<23:16>(v2844)
  t336 = extract<15:8>(v2844)
  t337 = extract<63:56>(v2985)
  t338 = extract<55:48>(v2985)
  t339 = extract<47:40>(v2985)
  t340 = extract<39:32>(v2985)
  t341 = extract<31:24>(v2985)
  t342 = extract<23:16>(v2985)
  t343 = extract<15:8>(v2985)
  t344 = extract<63:56>(v3021)
  t345 = extract<55:48>(v3021)
  t346 = extract<47:40>(v3021)
  t347 = extract<39:32>(v3021)
  t348 = extract<31:24>(v3021)
  t349 = extract<23:16>(v3021)
  t350 = extract<15:8>(v3021)
  t351 = extract<31:0>(v3250)
  t352 = (extract<31:0>(v3250) + zext<?>(v3269))
  t353 = (v3275 - (v3259 + zext<?>(v3286)))
  t354 = extract<31:0>((v3293 * 0x2))
  t355 = (v3301 & 0xffffff)
  t356 = extract<63:56>(v3314)
  t357 = extract<55:48>(v3314)
  t358 = extract<47:40>(v3314)
  t359 = extract<39:32>(v3314)
  t360 = extract<31:24>(v3313)
  t361 = extract<23:16>(v3313)
  t362 = extract<15:8>(v3313)
  t363 = extract<63:56>(v3336)
  t364 = extract<55:48>(v3336)
  t365 = extract<47:40>(v3336)
  t366 = extract<39:32>(v3336)
  t367 = extract<31:24>(v3336)
  t368 = extract<23:16>(v3336)
  t369 = extract<15:8>(v3336)
  t370 = (extract<31:0>(v3336) << 0x4)
  t371 = (v3313 >> 0x14)
  t372 = extract<63:56>(v3394)
  t373 = extract<55:48>(v3394)
  t374 = extract<47:40>(v3394)
  t375 = extract<39:32>(v3394)
  t376 = extract<31:24>(v3393)
  t377 = extract<23:16>(v3393)
  t378 = extract<15:8>(v3393)
  t379 = (v3393 << 0x18)
  t380 = (v3412 + v3354)
  t381 = extract<63:56>(v3431)
  t382 = extract<55:48>(v3431)
  t383 = extract<47:40>(v3431)
  t384 = extract<39:32>(v3431)
  t385 = extract<31:24>(v3431)
  t386 = extract<23:16>(v3431)
  t387 = extract<15:8>(v3431)
  t388 = (v3420 >> 0x1)
  t389 = -(v3474)
  t390 = extract<31:0>((v3507 + v3530))
  t391 = (v3578 - v3474)
  t392 = ((v3499 + extract<31:0>(v3530)) + zext<?>(v3587))
  t393 = extract<31:0>(v3668)
  t394 = extract<63:56>(v3699)
  t395 = extract<55:48>(v3699)
  t396 = extract<47:40>(v3699)
  t397 = extract<39:32>(v3699)
  t398 = extract<31:24>(v3699)
  t399 = extract<23:16>(v3699)
  t400 = extract<15:8>(v3699)
  t401 = extract<63:56>(v3817)
  t402 = extract<55:48>(v3817)
  t403 = extract<47:40>(v3817)
  t404 = extract<39:32>(v3817)
  t405 = extract<31:24>(v3817)
  t406 = extract<23:16>(v3817)
  t407 = extract<15:8>(v3817)
  t408 = (v3982 - v3989)
  t409 = (extract<31:0>(v4001) & extract<31:0>(v3931))
  t410 = extract<63:56>(v4045)
  t411 = extract<55:48>(v4045)
  t412 = extract<47:40>(v4045)
  t413 = extract<39:32>(v4045)
  t414 = extract<31:24>(v4045)
  t415 = extract<23:16>(v4045)
  t416 = extract<15:8>(v4045)
  t417 = (v4071 - 0x10)
  t418 = (extract<31:0>(v4045) + zext<?>(v4080))
  t419 = extract<63:56>(v4004)
  t420 = extract<55:48>(v4004)
  t421 = extract<47:40>(v4004)
  t422 = extract<39:32>(v4004)
  t423 = extract<31:24>(v4003)
  t424 = extract<23:16>(v4003)
  t425 = extract<15:8>(v4003)
  t426 = (v5676 - 0x8)
  t427 = extract<31:0>(v5691)
  t428 = (v5693 + zext<?>(v5685))
  t429 = extract<63:56>(v5712)
  t430 = extract<55:48>(v5712)
  t431 = extract<47:40>(v5712)
  t432 = extract<39:32>(v5712)
  t433 = extract<31:24>(v5712)
  t434 = extract<23:16>(v5712)
  t435 = extract<15:8>(v5712)
  t436 = extract<63:56>(v5747)
  t437 = extract<55:48>(v5747)
  t438 = extract<47:40>(v5747)
  t439 = extract<39:32>(v5747)
  t440 = extract<31:24>(v5747)
  t441 = extract<23:16>(v5747)
  t442 = extract<15:8>(v5747)
  t443 = extract<63:56>(v5768)
  t444 = extract<55:48>(v5768)
  t445 = extract<47:40>(v5768)
  t446 = extract<39:32>(v5768)
  t447 = extract<31:24>(v5768)
  t448 = extract<23:16>(v5768)
  t449 = extract<15:8>(v5768)
  t450 = (v5806 - 0x1)
  t451 = (0xffffffff + zext<?>(v5836))
  t452 = (v5844 - extract<31:0>(v5691))
  t453 = (v5853 + zext<?>(v5871))
  t454 = (v6008 - v6017)
  t455 = extract<63:56>(v5959)
  t456 = extract<55:48>(v5959)
  t457 = extract<47:40>(v5959)
  t458 = extract<39:32>(v5959)
  t459 = extract<31:24>(v5959)
  t460 = extract<23:16>(v5959)
  t461 = extract<15:8>(v5959)
  t462 = extract<63:56>(v6015)
  t463 = extract<55:48>(v6015)
  t464 = extract<47:40>(v6015)
  t465 = extract<39:32>(v6015)
  t466 = extract<31:24>(v6015)
  t467 = extract<23:16>(v6015)
  t468 = extract<15:8>(v6015)
  t469 = (v6100 - v6118)
  t470 = (extract<31:0>(v6130) & extract<31:0>(v6034))
  t471 = extract<31:24>(v6132)
  t472 = extract<23:16>(v6132)
  t473 = extract<15:8>(v6132)
  t474 = extract<7:0>(v6132)
  t475 = (v6200 - v6207)
  t476 = ((v6215 == 1) ? 0x1 : 0x0)
  t477 = extract<31:0>(v6219)
  t478 = (v6132 & extract<31:0>(v6219))
  t479 = extract<63:56>(v6801)
  t480 = extract<55:48>(v6801)
  t481 = extract<47:40>(v6801)
  t482 = extract<39:32>(v6801)
  t483 = extract<31:24>(v6801)
  t484 = extract<23:16>(v6801)
  t485 = extract<15:8>(v6801)
  t486 = extract<63:56>(v6828)
  t487 = extract<55:48>(v6828)
  t488 = extract<47:40>(v6828)
  t489 = extract<39:32>(v6828)
  t490 = extract<31:24>(v6828)
  t491 = extract<23:16>(v6828)
  t492 = extract<15:8>(v6828)
  t493 = (extract<31:0>(v6876) ^ extract<31:0>(v6898))
  t494 = (0x31a27577 * v6943)
  t495 = (extract<31:0>(v6914) ^ extract<31:0>(v6936))
  t496 = (0xdce8e649 * v6956)
  t497 = (v6964 ^ v6951)
  t498 = extract<31:0>(v7014)
  t499 = extract<63:56>(v7032)
  t500 = extract<55:48>(v7032)
  t501 = extract<47:40>(v7032)
  t502 = extract<39:32>(v7032)
  t503 = extract<31:24>(v7032)
  t504 = extract<23:16>(v7032)
  t505 = extract<15:8>(v7032)
  t506 = extract<31:0>(v7158)
  t507 = (v7182 >> 0x14)
  t508 = extract<63:56>(v7382)
  t509 = extract<55:48>(v7382)
  t510 = extract<47:40>(v7382)
  t511 = extract<39:32>(v7382)
  t512 = extract<31:24>(v7382)
  t513 = extract<23:16>(v7382)
  t514 = extract<15:8>(v7382)
  t515 = (extract<31:0>(v7373) >> 0x1)
  t516 = extract<63:56>(v7777)
  t517 = extract<55:48>(v7777)
  t518 = extract<47:40>(v7777)
  t519 = extract<39:32>(v7777)
  t520 = extract<31:24>(v7777)
  t521 = extract<23:16>(v7777)
  t522 = extract<15:8>(v7777)
  t523 = extract<63:56>(v8380)
  t524 = extract<55:48>(v8380)
  t525 = extract<47:40>(v8380)
  t526 = extract<39:32>(v8380)
  t527 = extract<31:24>(v8380)
  t528 = extract<23:16>(v8380)
  t529 = extract<15:8>(v8380)
  t530 = extract<63:56>(v8678)
  t531 = extract<55:48>(v8678)
  t532 = extract<47:40>(v8678)
  t533 = extract<39:32>(v8678)
  t534 = extract<31:24>(v8678)
  t535 = extract<23:16>(v8678)
  t536 = extract<15:8>(v8678)
  t537 = extract<63:56>(v8767)
  t538 = extract<55:48>(v8767)
  t539 = extract<47:40>(v8767)
  t540 = extract<39:32>(v8767)
  t541 = extract<31:24>(v8767)
  t542 = extract<23:16>(v8767)
  t543 = extract<15:8>(v8767)
  t544 = extract<63:56>(v9003)
  t545 = extract<55:48>(v9003)
  t546 = extract<47:40>(v9003)
  t547 = extract<39:32>(v9003)
  t548 = extract<31:24>(v9003)
  t549 = extract<23:16>(v9003)
  t550 = extract<15:8>(v9003)
  t551 = extract<63:56>(v9244)
  t552 = extract<55:48>(v9244)
  t553 = extract<47:40>(v9244)
  t554 = extract<39:32>(v9244)
  t555 = extract<31:24>(v9244)
  t556 = extract<23:16>(v9244)
  t557 = extract<15:8>(v9244)
  t558 = extract<63:56>(v9897)
  t559 = extract<55:48>(v9897)
  t560 = extract<47:40>(v9897)
  t561 = extract<39:32>(v9897)
  t562 = extract<31:24>(v9897)
  t563 = extract<23:16>(v9897)
  t564 = extract<15:8>(v9897)
  t565 = extract<63:56>(v9403)
  t566 = extract<55:48>(v9403)
  t567 = extract<47:40>(v9403)
  t568 = extract<39:32>(v9403)
  t569 = extract<31:24>(v9403)
  t570 = extract<23:16>(v9403)
  t571 = extract<15:8>(v9403)
  t572 = extract<63:56>(v10284)
  t573 = extract<55:48>(v10284)
  t574 = extract<47:40>(v10284)
  t575 = extract<39:32>(v10284)
  t576 = extract<31:24>(v10284)
  t577 = extract<23:16>(v10284)
  t578 = extract<15:8>(v10284)
  t579 = extract<63:56>(v10646)
  t580 = extract<55:48>(v10646)
  t581 = extract<47:40>(v10646)
  t582 = extract<39:32>(v10646)
  t583 = extract<31:24>(v10646)
  t584 = extract<23:16>(v10646)
  t585 = extract<15:8>(v10646)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b01b47: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18176b8f6: mov rbp, rsp
    rbp = v2770;

    // 0x18176b900: mov r8, r12
    r8 = v2673;

    // 0x18176b90a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18176b915: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18176b921: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18176b92d: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18176b936: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x18176b952: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x18176b9c0: mov rsi, qword ptr [r8 + 0x80]
    rsi = v2049;

    // 0x18176b9ce: movups xmm0, xmmword ptr [r8 + 0x150]
    zmm0 = 0x0;

    // 0x18176b9da: imul r12, qword ptr [r8 + 0x138]
    r12 = t1;

    // 0x18176b9f0: mov rdx, qword ptr [r8 + 0xc8]
    rdx = v2051;

    // 0x18176ba0c: mov rdx, qword ptr [r8 + 0x170]
    rdx = v2411;

    // 0x18176ba36: imul rdx, rsi
    rdx = t2;

    // 0x18176ba3a: mov rsi, rax
    rsi = v3073;

    // 0x18176ba3d: or rsi, rdx
    rsi = v3077;

    // 0x18176ba40: lea r11, [rax + rdx]
    r11 = v3077;

    // 0x18176ba44: mov rdi, r11
    rdi = v3090;

    // 0x18176ba60: mov rcx, r15
    rcx = v3117;

    // 0x18176ba66: mov r9, rax
    r9 = v3073;

    // 0x18176ba6c: and rdi, rsi
    rdi = t3;

    // 0x18176ba6f: mov r10, r11
    r10 = v3094;

    // 0x18176ba7b: mov rsi, r11
    rsi = v3094;

    // 0x18176ba99: mov r8, r11
    r8 = v3191;

    // 0x18176baa0: or r8, rsi
    r8 = v3177;

    // 0x18176baa9: mov r11, r10
    r11 = v3148;

    // 0x18176bab4: shr rdx, 0x29
    rdx = t4;

    // 0x18176babb: or r14d, edx
    r14 = t5;

    // 0x18176bac1: adc eax, edx
    rax = t6;

    // 0x18176bac6: sbb eax, r14d
    rax = t7;

    // 0x18176bac9: lea edi, [r11 + rax*2]
    rdi = t8;

    // 0x18176bada: and edi, 0xffffff
    rdi = t9;

    // 0x18176bae7: mov rdx, rdi
    rdx = v3314;

    // 0x18176baf0: and rdx, r8
    rdx = t10;

    // 0x18176bafa: shl edx, 4
    rdx = t11;

    // 0x18176bb00: mov rsi, rax
    rsi = v3306;

    // 0x18176bb0a: adc edx, ebx
    rdx = t11;

    // 0x18176bb0c: mov eax, edi
    rax = t9;

    // 0x18176bb0e: shr eax, 0x14
    rax = t12;

    // 0x18176bb18: shl eax, 0x18
    rax = t13;

    // 0x18176bb1b: add eax, edx
    rax = t14;

    // 0x18176bb1d: mov r8, rax
    r8 = v3421;

    // 0x18176bb20: shl r8, 0x28
    r8 = t15;

    // 0x18176bb28: add rsi, r15
    rsi = v3117;

    // 0x18176bb2b: lea rdx, [rsi + r8]
    rdx = v3431;

    // 0x18176bb2f: mov r9, r8
    r9 = v3431;

    // 0x18176bb43: and rdx, r11
    rdx = t16;

    // 0x18176bb4e: shr eax, 1
    rax = t17;

    // 0x18176bb50: add eax, r15d
    rax = t17;

    // 0x18176bb58: seta dil
    rdi = t18;

    // 0x18176bb5c: lea ecx, [rax + rdi]
    rcx = t19;

    // 0x18176bb5f: shl rcx, 0x29
    rcx = t20;

    // 0x18176bb63: mov r8, rdx
    r8 = v3474;

    // 0x18176bb6d: sub r8, r10
    r8 = t21;

    // 0x18176bb70: add r8, rcx
    r8 = t22;

    // 0x18176bb73: mov r15, r13
    r15 = v2876;

    // 0x18176bb7a: lea rcx, [r9 + rsi]
    rcx = v3459;

    // 0x18176bb7e: add rcx, 8
    rcx = t23;

    // 0x18176bb82: and rcx, r11
    rcx = t24;

    // 0x18176bb88: adc eax, edi
    rax = t25;

    // 0x18176bb8a: shl rax, 0x29
    rax = t26;

    // 0x18176bb8e: or rax, rcx
    rax = t27;

    // 0x18176bb9c: mov rdx, rax
    rdx = v3609;

    // 0x18176bb9f: sub rdx, r10
    rdx = t28;

    // 0x18176bba2: mov rbx, r10
    rbx = v3544;

    // 0x18176bba5: mov rcx, r12
    rcx = v3004;

    // 0x18176bba8: and rcx, r11
    rcx = t29;

    // 0x18176bbab: lea rsi, [r12 + rdi]
    rsi = v3004;

    // 0x18176bbaf: and rsi, r11
    rsi = t30;

    // 0x18176bbb2: mov r14, r11
    r14 = v3472;

    // 0x18176bbb9: shr r12, 0x29
    r12 = t31;

    // 0x18176bbc0: adc r12d, edi
    r12 = t32;

    // 0x18176bbc3: shl r12, 0x29
    r12 = t33;

    // 0x18176bbc7: or r12, rsi
    r12 = t34;

    // 0x18176bbd4: mov rdi, r12
    rdi = v3699;

    // 0x18176bbd7: xor rdi, rsi
    rdi = t35;

    // 0x18176bbda: imul rdi, rsi
    rdi = t36;

    // 0x18176bbde: mov rcx, rdi
    rcx = v3717;

    // 0x18176bbe1: shr rcx, 0x3c
    rcx = t37;

    // 0x18176bbe5: mov r8, rdi
    r8 = v3717;

    // 0x18176bbe8: shr r8, 0x20
    r8 = t38;

    // 0x18176bbec: shr r8, cl
    r8 = t39;

    // 0x18176bbef: xor r8, rdi
    r8 = t40;

    // 0x18176bbf2: imul r8, rsi
    r8 = t41;

    // 0x18176bbf6: mov r9, r8
    r9 = v3753;

    // 0x18176bc03: mov rdi, r12
    rdi = v3699;

    // 0x18176bc06: xor rdi, rsi
    rdi = t42;

    // 0x18176bc09: imul rdi, rsi
    rdi = t43;

    // 0x18176bc0d: mov rcx, rdi
    rcx = v3770;

    // 0x18176bc10: shr rcx, 0x3c
    rcx = t44;

    // 0x18176bc14: mov r8, rdi
    r8 = v3770;

    // 0x18176bc17: shr r8, 0x20
    r8 = t45;

    // 0x18176bc1b: shr r8, cl
    r8 = t46;

    // 0x18176bc1e: xor r8, rdi
    r8 = t47;

    // 0x18176bc21: imul r8, rsi
    r8 = t48;

    // 0x18176bc25: xor r8, r9
    r8 = t49;

    // 0x18176bc28: mov r10, r9
    r10 = v3757;

    // 0x18176bc35: xor rdi, r8
    rdi = t50;

    // 0x18176bc42: mov r8, r12
    r8 = v3699;

    // 0x18176bc49: xor r8, rsi
    r8 = t51;

    // 0x18176bc4c: imul r8, rsi
    r8 = t52;

    // 0x18176bc50: mov rcx, r8
    rcx = v3850;

    // 0x18176bc53: shr rcx, 0x3c
    rcx = t53;

    // 0x18176bc57: mov r9, r8
    r9 = v3850;

    // 0x18176bc5a: shr r9, 0x20
    r9 = t54;

    // 0x18176bc5e: shr r9, cl
    r9 = t55;

    // 0x18176bc61: xor r9, r8
    r9 = t56;

    // 0x18176bc64: imul r9, rsi
    r9 = t57;

    // 0x18176bc68: xor r9, r10
    r9 = t58;

    // 0x18176bc7c: xor rcx, r9
    rcx = t59;

    // 0x18176bc81: or rcx, rdi
    rcx = t60;

    // 0x18176bc84: sete sil
    rsi = t61;

    // 0x18176bc92: xor r12, rdi
    r12 = t62;

    // 0x18176bc95: imul r12, rdi
    r12 = t63;

    // 0x18176bc99: mov rcx, r12
    rcx = v3942;

    // 0x18176bc9c: shr rcx, 0x3c
    rcx = t64;

    // 0x18176bca0: mov r9, r12
    r9 = v3942;

    // 0x18176bca3: shr r9, 0x20
    r9 = t65;

    // 0x18176bca7: shr r9, cl
    r9 = t66;

    // 0x18176bcaa: xor r9, r12
    r9 = t67;

    // 0x18176bcad: imul r9, rdi
    r9 = t68;

    // 0x18176bcb1: xor r9, r10
    r9 = t69;

    // 0x18176bcc6: sete dil
    rdi = t70;

    // 0x18176bcca: and edi, esi
    rdi = t71;

    // 0x18176bcd3: mov rcx, rsi
    rcx = v4011;

    // 0x18176bcd6: mov r11, rsi
    r11 = v4011;

    // 0x18176bcd9: sub rcx, rax
    rcx = t72;

    // 0x18176bcdc: imul rcx, rdi
    rcx = t73;

    // 0x18176bce0: add rcx, rdx
    rcx = t74;

    // 0x18176bce7: mov rax, qword ptr [rbp - 0x28]
    rax = v2844;

    // 0x18176bceb: mov rdx, rax
    rdx = v4041;

    // 0x18176bcee: shr rdx, 0x29
    rdx = t75;

    // 0x18176bcf9: add rax, 0x10
    rax = t76;

    // 0x18176bcfd: and rax, r14
    rax = t77;

    // 0x18176bd04: adc edx, 0
    rdx = t78;

    // 0x18176bd07: shl rdx, 0x29
    rdx = t79;

    // 0x18176bd0b: or rdx, rax
    rdx = t80;

    // 0x18176bd0e: mov rax, rsi
    rax = v4011;

    // 0x18176bd11: sub rax, rdx
    rax = t81;

    // 0x18176bd14: sub rdx, rbx
    rdx = t82;

    // 0x18176bd17: mov r9, rdi
    r9 = v4004;

    // 0x18176bd1e: imul rax, rdi
    rax = t83;

    // 0x18176bd22: add rax, rdx
    rax = t84;

    // 0x18176bd29: mov r13, rbx
    r13 = v3639;

    // 0x18176bd30: mov r12, r15
    r12 = v3562;

    // 0x18176bd41: mov r10, qword ptr [rbp - 0x18]
    r10 = v2878;

    // 0x18176bd45: mov rdx, r10
    rdx = v4171;

    // 0x18176bd4b: mov rdi, rdx
    rdi = v4175;

    // 0x18176bd52: mov rdx, r8
    rdx = v4152;

    // 0x18176bd6b: or rdx, rsi
    rdx = v4207;

    // 0x18176bd6e: mov rsi, r11
    rsi = v4015;

    // 0x18176bd87: imul rsi, r9
    rsi = t85;

    // 0x18176bd8b: add rdx, rsi
    rdx = t86;

    // 0x18176bd95: add rcx, rdx
    rcx = v4296;

    // 0x18176bdae: mov r15, qword ptr [rbp - 0x128]
    r15 = v3047;

    // 0x18176bdc3: mov rsi, r15
    rsi = v4320;

    // 0x18176bde4: mov r10, rsi
    r10 = v4349;

    // 0x18176bdee: mov rsi, rdx
    rsi = v4391;

    // 0x18176bdf5: or rax, rsi
    rax = v4340;

    // 0x18176bdf8: mov rsi, r15
    rsi = v4320;

    // 0x18176be0d: mov r14, rsi
    r14 = v4424;

    // 0x18176be2b: or rax, rcx
    rax = v4479;

    // 0x18176be2e: mov rcx, r13
    rcx = v4154;

    // 0x18176be54: mov rdx, rcx
    rdx = v4557;

    // 0x18176be5b: or r15, rdx
    r15 = v4533;

    // 0x18176be76: or r15, rax
    r15 = v4608;

    // 0x18176be7d: mov rax, r13
    rax = v4154;

    // 0x18176be92: mov rax, r8
    rax = v4152;

    // 0x18176be9f: sub r11, r8
    r11 = v4015;

    // 0x18176bec3: mov r8, rdi
    r8 = v4312;

    // 0x18176bf79: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4312;

    // 0x18176bf83: mov r9, qword ptr [rbp - 0x30]
    r9 = v4316;

    // 0x18176bfc7: mov rcx, rsi
    rcx = v5057;

    // 0x18176bfdc: mov rsi, rcx
    rsi = v5218;

    // 0x18176bfdf: mov r8, rcx
    r8 = v5218;

    // 0x18176bfe2: xor rsi, rax
    rsi = v5225;

    // 0x18176bfe9: mov rcx, rsi
    rcx = v5238;

    // 0x18176bff0: mov rdx, rsi
    rdx = v5238;

    // 0x18176c007: mov rdi, r8
    rdi = v5229;

    // 0x18176c00a: mov r9, r8
    r9 = v5229;

    // 0x18176c00d: xor rdi, rsi
    rdi = v5274;

    // 0x18176c014: mov rcx, rdi
    rcx = v5287;

    // 0x18176c01b: mov r8, rdi
    r8 = v5287;

    // 0x18176c033: mov r10, r8
    r10 = v5327;

    // 0x18176c05d: mov rsi, r9
    rsi = v5278;

    // 0x18176c060: xor rsi, rdx
    rsi = v5369;

    // 0x18176c067: mov rcx, rsi
    rcx = v5391;

    // 0x18176c06e: mov rdi, rsi
    rdi = v5391;

    // 0x18176c078: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4615;

    // 0x18176c07c: mov r8, qword ptr [rbp - 0x68]
    r8 = v4643;

    // 0x18176c0b6: mov rdi, r9
    rdi = v5278;

    // 0x18176c0b9: xor rdi, rsi
    rdi = v5501;

    // 0x18176c0c0: mov rcx, rdi
    rcx = v5512;

    // 0x18176c0c7: mov r8, rdi
    r8 = v5512;

    // 0x18176c103: or rdx, rax
    rdx = v5349;

    // 0x18176c10d: mov r15, qword ptr [rbp - 0x60]
    r15 = v4004;

    // 0x18176c111: or r15, rdi
    r15 = v5632;

    // 0x18176c114: or r15, rcx
    r15 = v5634;

    // 0x18176c117: mov rax, qword ptr [rbp - 0xd0]
    rax = v4690;

    // 0x18176c11e: imul rax, r15
    rax = t87;

    // 0x18176c122: add rax, qword ptr [rbp - 0x90]
    rax = t88;

    // 0x18176c129: mov r10, qword ptr [rbp - 0x40]
    r10 = v4160;

    // 0x18176c131: mov rdx, rax
    rdx = v5664;

    // 0x18176c134: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2844;

    // 0x18176c138: lea rax, [rsi + 8]
    rax = t89;

    // 0x18176c146: and rax, rcx
    rax = t90;

    // 0x18176c14d: mov r11, qword ptr [rbp - 0x98]
    r11 = v4045;

    // 0x18176c154: mov r8d, r11d
    r8 = t91;

    // 0x18176c157: adc r8d, 0
    r8 = t92;

    // 0x18176c15b: shl r8, 0x29
    r8 = t93;

    // 0x18176c15f: or r8, rax
    r8 = t94;

    // 0x18176c17b: mov r9, r8
    r9 = v5712;

    // 0x18176c17e: sub r9, rax
    r9 = t95;

    // 0x18176c18f: sub rdi, r8
    rdi = t96;

    // 0x18176c199: mov r12, rdx
    r12 = v5732;

    // 0x18176c19f: mov rax, rsi
    rax = v5670;

    // 0x18176c1a2: neg rax
    rax = t97;

    // 0x18176c1a5: and rax, rcx
    rax = t98;

    // 0x18176c1a8: mov r8, rcx
    r8 = v5674;

    // 0x18176c1ab: mov rcx, rdx
    rcx = v5732;

    // 0x18176c1ae: sub rcx, rsi
    rcx = t99;

    // 0x18176c1b1: mov r13, rdx
    r13 = v5732;

    // 0x18176c1bf: adc esi, -1
    rsi = t100;

    // 0x18176c1c2: sub esi, r11d
    rsi = t101;

    // 0x18176c1c5: and rcx, r8
    rcx = t102;

    // 0x18176c1cb: adc esi, 0
    rsi = t103;

    // 0x18176c1ce: shl rsi, 0x29
    rsi = t104;

    // 0x18176c1d2: or rsi, rcx
    rsi = t105;

    // 0x18176c1df: mov rdx, rsi
    rdx = v5893;

    // 0x18176c1e2: mov r11, rsi
    r11 = v5893;

    // 0x18176c1e5: xor rdx, rax
    rdx = t106;

    // 0x18176c1e8: imul rdx, rax
    rdx = t107;

    // 0x18176c1ec: mov rcx, rdx
    rcx = v5913;

    // 0x18176c1ef: shr rcx, 0x3c
    rcx = t108;

    // 0x18176c1f3: mov rsi, rdx
    rsi = v5913;

    // 0x18176c1f6: shr rsi, 0x20
    rsi = t109;

    // 0x18176c1fa: shr rsi, cl
    rsi = t110;

    // 0x18176c1fd: xor rsi, rdx
    rsi = t111;

    // 0x18176c200: imul rsi, rax
    rsi = t112;

    // 0x18176c204: mov r8, rsi
    r8 = v5949;

    // 0x18176c211: mov rdx, r11
    rdx = v5904;

    // 0x18176c214: mov rbx, r11
    rbx = v5904;

    // 0x18176c217: xor rdx, rax
    rdx = t113;

    // 0x18176c21a: imul rdx, rax
    rdx = t114;

    // 0x18176c21e: mov rcx, rdx
    rcx = v5968;

    // 0x18176c221: shr rcx, 0x3c
    rcx = t115;

    // 0x18176c225: mov rsi, rdx
    rsi = v5968;

    // 0x18176c228: shr rsi, 0x20
    rsi = t116;

    // 0x18176c22c: shr rsi, cl
    rsi = t117;

    // 0x18176c22f: xor rsi, rdx
    rsi = t118;

    // 0x18176c232: imul rsi, rax
    rsi = t119;

    // 0x18176c236: xor rsi, r8
    rsi = t120;

    // 0x18176c239: mov r11, r8
    r11 = v5953;

    // 0x18176c24b: sete al
    rax = t121;

    // 0x18176c258: mov rsi, rbx
    rsi = v5959;

    // 0x18176c25b: mov r14, rbx
    r14 = v5959;

    // 0x18176c265: xor rsi, rdx
    rsi = t122;

    // 0x18176c268: imul rsi, rdx
    rsi = t123;

    // 0x18176c26c: mov rcx, rsi
    rcx = v6060;

    // 0x18176c26f: shr rcx, 0x3c
    rcx = t124;

    // 0x18176c273: mov r8, rsi
    r8 = v6060;

    // 0x18176c276: shr r8, 0x20
    r8 = t125;

    // 0x18176c27a: shr r8, cl
    r8 = t126;

    // 0x18176c27d: xor r8, rsi
    r8 = t127;

    // 0x18176c280: imul r8, rdx
    r8 = t128;

    // 0x18176c284: xor r8, r11
    r8 = t129;

    // 0x18176c2a0: sete cl
    rcx = t130;

    // 0x18176c2a3: and ecx, eax
    rcx = t131;

    // 0x18176c2a5: mov ebx, ecx
    rbx = t131;

    // 0x18176c2b7: mov rdx, r14
    rdx = v6040;

    // 0x18176c2ba: xor rdx, rax
    rdx = t132;

    // 0x18176c2bd: imul rdx, rax
    rdx = t133;

    // 0x18176c2c1: mov rcx, rdx
    rcx = v6160;

    // 0x18176c2c4: shr rcx, 0x3c
    rcx = t134;

    // 0x18176c2c8: mov rsi, rdx
    rsi = v6160;

    // 0x18176c2cb: shr rsi, 0x20
    rsi = t135;

    // 0x18176c2cf: shr rsi, cl
    rsi = t136;

    // 0x18176c2d2: xor rsi, rdx
    rsi = t137;

    // 0x18176c2d5: imul rsi, rax
    rsi = t138;

    // 0x18176c2d9: xor rsi, r11
    rsi = t139;

    // 0x18176c2ee: sete al
    rax = t140;

    // 0x18176c2f7: mov ecx, ebx
    rcx = t131;

    // 0x18176c2f9: and ecx, eax
    rcx = t141;

    // 0x18176c2fb: or r15, rcx
    r15 = t142;

    // 0x18176c2fe: mov rax, r15
    rax = v6238;

    // 0x18176c301: imul rax, rdi
    rax = t143;

    // 0x18176c305: add rax, r9
    rax = t144;

    // 0x18176c308: mov r14, r10
    r14 = v5662;

    // 0x18176c321: mov rax, rsi
    rax = v6267;

    // 0x18176c32e: mov rdx, r9
    rdx = v6290;

    // 0x18176c331: sub rdx, rsi
    rdx = v6292;

    // 0x18176c334: imul rdx, r15
    rdx = t145;

    // 0x18176c338: add rdx, rax
    rdx = t146;

    // 0x18176c33f: mov r8, qword ptr [rbp - 0x128]
    r8 = v3047;

    // 0x18176c346: mov rax, r8
    rax = v6318;

    // 0x18176c369: or rax, rsi
    rax = v6333;

    // 0x18176c36c: mov rsi, r9
    rsi = v6290;

    // 0x18176c36f: mov rdi, r9
    rdi = v6290;

    // 0x18176c378: imul rsi, r15
    rsi = t147;

    // 0x18176c37c: add rsi, rax
    rsi = t148;

    // 0x18176c383: mov r9, rsi
    r9 = v6402;

    // 0x18176c39b: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4349;

    // 0x18176c3ad: or rax, r11
    rax = v6423;

    // 0x18176c3bc: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4424;

    // 0x18176c3da: or rax, rdx
    rax = v6511;

    // 0x18176c3dd: mov r8, qword ptr [r9 + r10]
    r8 = v6318;

    // 0x18176c3e8: mov rdx, r8
    rdx = v6525;

    // 0x18176c3ee: mov rsi, rdi
    rsi = v6372;

    // 0x18176c3f1: sub rsi, r8
    rsi = v6548;

    // 0x18176c3f4: imul rsi, r15
    rsi = t149;

    // 0x18176c3f8: add rsi, rdx
    rsi = t150;

    // 0x18176c405: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2857;

    // 0x18176c40c: mov r11, qword ptr [rbp - 0x90]
    r11 = v5732;

    // 0x18176c413: mov r8, r11
    r8 = v6581;

    // 0x18176c437: add r8, r10
    r8 = v6613;

    // 0x18176c46b: or r13, rdx
    r13 = v6653;

    // 0x18176c46e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4175;

    // 0x18176c478: mov rsi, rdx
    rsi = v6700;

    // 0x18176c48c: mov rsi, rdi
    rsi = v6372;

    // 0x18176c492: imul rsi, r15
    rsi = t151;

    // 0x18176c496: add rdx, rsi
    rdx = t152;

    // 0x18176c49d: add rax, rdx
    rax = v6720;

    // 0x18176c4b2: mov rdx, rdi
    rdx = v6372;

    // 0x18176c4b5: sub rdx, rax
    rdx = v6777;

    // 0x18176c4b8: imul rdx, r15
    rdx = t153;

    // 0x18176c4c6: add rdx, rax
    rdx = t154;

    // 0x18176c4d0: add r13, rsi
    r13 = t155;

    // 0x18176c4d7: mov r12, qword ptr [rbp - 0x10]
    r12 = v5619;

    // 0x18176c4db: or r12, qword ptr [rbp - 0xb0]
    r12 = v5592;

    // 0x18176c4e2: or r12, rcx
    r12 = v6231;

    // 0x18176c4ef: mov r8, qword ptr [rbp - 0x78]
    r8 = v3699;

    // 0x18176c4f3: mov rdx, r8
    rdx = v6865;

    // 0x18176c4f6: xor rdx, rax
    rdx = t156;

    // 0x18176c4f9: imul rdx, rax
    rdx = t157;

    // 0x18176c4fd: mov rcx, rdx
    rcx = v6876;

    // 0x18176c500: shr rcx, 0x3c
    rcx = t158;

    // 0x18176c504: mov rdi, rdx
    rdi = v6876;

    // 0x18176c507: shr rdi, 0x20
    rdi = t159;

    // 0x18176c50b: shr rdi, cl
    rdi = t160;

    // 0x18176c518: xor r8, rsi
    r8 = t161;

    // 0x18176c51b: imul r8, rsi
    r8 = t162;

    // 0x18176c51f: mov rcx, r8
    rcx = v6914;

    // 0x18176c522: shr rcx, 0x3c
    rcx = t163;

    // 0x18176c526: mov r10, r8
    r10 = v6914;

    // 0x18176c529: shr r10, 0x20
    r10 = t164;

    // 0x18176c52d: shr r10, cl
    r10 = t165;

    // 0x18176c530: xor edx, edi
    rdx = t166;

    // 0x18176c532: imul eax, edx
    rax = t167;

    // 0x18176c535: xor r8d, r10d
    r8 = t168;

    // 0x18176c538: imul esi, r8d
    rsi = t169;

    // 0x18176c53c: xor esi, eax
    rsi = t170;

    // 0x18176c55f: xor sil, 0x63
    rsi = t171;

    // 0x18176c563: add sil, 0x48
    rsi = t172;

    // 0x18176c567: mov ecx, esi
    rcx = t173;

    // 0x18176c569: shl rdx, cl
    rdx = t174;

    // 0x18176c56c: imul r12, qword ptr [rbp - 0xa0]
    r12 = t175;

    // 0x18176c578: mov rcx, rdx
    rcx = v7025;

    // 0x18176c580: and rcx, rax
    rcx = t176;

    // 0x18176c583: mov r15, rcx
    r15 = v7051;

    // 0x18176c586: mov r13, qword ptr [rbp - 0x110]
    r13 = v3159;

    // 0x18176c591: mov r9, rcx
    r9 = v7051;

    // 0x18176c594: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3191;

    // 0x18176c59f: mov r8, r9
    r8 = v7070;

    // 0x18176c5a6: add r8, r15
    r8 = v7062;

    // 0x18176c5a9: mov rbx, rdx
    rbx = v7025;

    // 0x18176c5ac: shr rbx, 0x14
    rbx = t177;

    // 0x18176c5b0: and rbx, rax
    rbx = t178;

    // 0x18176c5b9: mov rax, rbx
    rax = v7100;

    // 0x18176c5c0: mov rdi, rax
    rdi = v7111;

    // 0x18176c5c7: add rdi, r8
    rdi = v7083;

    // 0x18176c5da: imul rcx, qword ptr [rbp - 0xf8]
    rcx = t179;

    // 0x18176c5e2: mov r14, rdx
    r14 = v7025;

    // 0x18176c5e5: imul r14, qword ptr [rbp - 0xf0]
    r14 = t180;

    // 0x18176c5ed: shr rdx, 0x28
    rdx = t181;

    // 0x18176c5f1: and r11, rdx
    r11 = t182;

    // 0x18176c5f8: mov r10, rbx
    r10 = v7100;

    // 0x18176c5fb: imul rbx, qword ptr [rbp - 0x108]
    rbx = t183;

    // 0x18176c603: mov r13d, edx
    r13 = t184;

    // 0x18176c606: shr r13d, 0x14
    r13 = t185;

    // 0x18176c617: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4160;

    // 0x18176c61b: mov r12, qword ptr [rbp - 0x18]
    r12 = v6801;

    // 0x18176c627: mov r12, qword ptr [rbp - 0x38]
    r12 = v6828;

    // 0x18176c633: mov r12, qword ptr [rbp - 0xa8]
    r12 = v5747;

    // 0x18176c63a: add r12, qword ptr [rbp - 0x10]
    r12 = t186;

    // 0x18176c64f: add rbx, r14
    rbx = t187;

    // 0x18176c652: add rdx, r13
    rdx = v7193;

    // 0x18176c655: add rdx, rbx
    rdx = v7282;

    // 0x18176c658: add r10, rcx
    r10 = v7148;

    // 0x18176c65b: add r10, rax
    r10 = v7306;

    // 0x18176c65e: mov rax, r11
    rax = v7172;

    // 0x18176c661: add rax, r9
    rax = v7258;

    // 0x18176c664: add rax, r10
    rax = v7314;

    // 0x18176c667: shl rdx, 0x14
    rdx = t188;

    // 0x18176c66e: adc rax, rsi
    rax = v7332;

    // 0x18176c671: add rax, rdx
    rax = t189;

    // 0x18176c674: mov rdx, rax
    rdx = v7363;

    // 0x18176c677: mov rsi, rax
    rsi = v7363;

    // 0x18176c67a: shl rdx, 0x28
    rdx = t190;

    // 0x18176c67e: or rdx, rdi
    rdx = v7375;

    // 0x18176c688: mov rax, rdx
    rax = v7382;

    // 0x18176c695: and rax, rdi
    rax = t191;

    // 0x18176c698: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3117;

    // 0x18176c69c: lea r10, [rdx + rcx]
    r10 = v7382;

    // 0x18176c6a0: and r10, rdi
    r10 = t192;

    // 0x18176c6a3: shr esi, 1
    rsi = t193;

    // 0x18176c6a8: adc esi, dword ptr [rbp - 0x70]
    rsi = t193;

    // 0x18176c6ab: sub r10, qword ptr [rbp - 0xb8]
    r10 = t194;

    // 0x18176c6b2: sub r10, qword ptr [rbp - 0x10]
    r10 = t195;

    // 0x18176c6b6: shl rsi, 0x29
    rsi = t196;

    // 0x18176c6ba: add r10, rsi
    r10 = t197;

    // 0x18176c6bd: mov r9, qword ptr [rbp - 0x60]
    r9 = v4004;

    // 0x18176c6c1: imul r10, r9
    r10 = t198;

    // 0x18176c6c5: add r10, r12
    r10 = t199;

    // 0x18176c6d2: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4316;

    // 0x18176c6d6: mov rsi, rbx
    rsi = v7493;

    // 0x18176c6d9: xor rsi, rax
    rsi = v7491;

    // 0x18176c6e0: mov rcx, rsi
    rcx = v7504;

    // 0x18176c6e7: mov rdi, rsi
    rdi = v7504;

    // 0x18176c6f4: mov r11, rdi
    r11 = v7533;

    // 0x18176c701: mov r8, rbx
    r8 = v7493;

    // 0x18176c704: xor r8, rdi
    r8 = v7542;

    // 0x18176c70b: mov rcx, r8
    rcx = v7553;

    // 0x18176c712: mov rsi, r8
    rsi = v7553;

    // 0x18176c731: mov rdi, rbx
    rdi = v7493;

    // 0x18176c734: xor rdi, rax
    rdi = v7597;

    // 0x18176c73b: mov rcx, rdi
    rcx = v7608;

    // 0x18176c742: mov r8, rdi
    r8 = v7608;

    // 0x18176c763: mov rdx, rax
    rdx = v7657;

    // 0x18176c777: mov rdi, rbx
    rdi = v7493;

    // 0x18176c77a: xor rdi, rax
    rdi = v7677;

    // 0x18176c781: mov rcx, rdi
    rcx = v7688;

    // 0x18176c788: mov r8, rdi
    r8 = v7688;

    // 0x18176c78f: shr r8, cl
    r8 = v7703;

    // 0x18176c7b0: mov r12, qword ptr [rbp - 0x40]
    r12 = v4160;

    // 0x18176c7b8: mov rax, qword ptr [rbp - 0x28]
    rax = v2844;

    // 0x18176c7bc: mov r14, qword ptr [rbp - 0x50]
    r14 = v6764;

    // 0x18176c7c0: sub rax, r14
    rax = v7761;

    // 0x18176c7c3: imul rax, r9
    rax = t200;

    // 0x18176c7c7: add rax, r14
    rax = v7773;

    // 0x18176c7fa: mov rdi, rbx
    rdi = v7493;

    // 0x18176c7fd: xor rdi, r8
    rdi = v7840;

    // 0x18176c804: mov rcx, rdi
    rcx = v7851;

    // 0x18176c80b: mov r9, rdi
    r9 = v7851;

    // 0x18176c845: mov rax, r14
    rax = v7763;

    // 0x18176c84c: mov rdx, r14
    rdx = v7763;

    // 0x18176c899: sub rsi, r15
    rsi = v8073;

    // 0x18176c8a7: add rsi, r15
    rsi = v7940;

    // 0x18176c8b4: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5278;

    // 0x18176c8bb: xor rdi, rax
    rdi = v8108;

    // 0x18176c8c2: mov rcx, rdi
    rcx = v8119;

    // 0x18176c8c9: mov r8, rdi
    r8 = v8119;

    // 0x18176c8e1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2857;

    // 0x18176c8f6: sub r11, rsi
    r11 = v8186;

    // 0x18176c8fd: mov r9, r8
    r9 = v8159;

    // 0x18176c907: sub r8, rsi
    r8 = v8159;

    // 0x18176c90a: sub r8, r11
    r8 = v8213;

    // 0x18176c91a: mov r13, qword ptr [rbp - 0x68]
    r13 = v5488;

    // 0x18176c924: mov rax, qword ptr [rbp - 0x58]
    rax = v5356;

    // 0x18176c938: mov rbx, rax
    rbx = v8270;

    // 0x18176c93f: mov eax, dword ptr [rbp - 0x13c]
    rax = t201;

    // 0x18176c95a: mov rax, qword ptr [rbp - 0x188]
    rax = v5959;

    // 0x18176c961: xor rax, r8
    rax = t202;

    // 0x18176c964: imul rax, r8
    rax = t203;

    // 0x18176c968: mov rcx, rax
    rcx = v8320;

    // 0x18176c96b: shr rcx, 0x3c
    rcx = t204;

    // 0x18176c96f: mov r15, rax
    r15 = v8320;

    // 0x18176c972: mov r12, rax
    r12 = v8320;

    // 0x18176c975: shr r15, 0x20
    r15 = t205;

    // 0x18176c979: shr r15, cl
    r15 = t206;

    // 0x18176c97c: mov rax, r13
    rax = v8252;

    // 0x18176c983: mov rdi, rax
    rdi = v8360;

    // 0x18176c986: xor r15, r12
    r15 = t207;

    // 0x18176c989: imul r15, r8
    r15 = t208;

    // 0x18176c98d: xor r15, qword ptr [rbp - 0x190]
    r15 = t209;

    // 0x18176c99f: mov rax, r9
    rax = v8200;

    // 0x18176c9a2: mov rcx, qword ptr [rbp - 0x180]
    rcx = v6988;

    // 0x18176c9b3: mov r9, r15
    r9 = v8380;

    // 0x18176c9b6: sub r9, rsi
    r9 = v8421;

    // 0x18176c9b9: sub r9, r11
    r9 = v8423;

    // 0x18176c9bc: add r9, rax
    r9 = t210;

    // 0x18176c9bf: sub r9, r14
    r9 = v8439;

    // 0x18176c9cc: mov rdx, qword ptr [rbp - 0x158]
    rdx = v4152;

    // 0x18176c9d3: mov r13, rdx
    r13 = v8457;

    // 0x18176c9d6: xor r13, r12
    r13 = v8455;

    // 0x18176c9dd: mov rcx, r13
    rcx = v8468;

    // 0x18176c9e4: mov rbx, r13
    rbx = v8468;

    // 0x18176c9f8: add r8, r9
    r8 = t211;

    // 0x18176ca0c: mov r13, rdx
    r13 = v8457;

    // 0x18176ca0f: xor r13, r12
    r13 = v8518;

    // 0x18176ca16: mov rcx, r13
    rcx = v8529;

    // 0x18176ca1d: mov r9, r13
    r9 = v8529;

    // 0x18176ca3b: mov rax, rdx
    rax = v8457;

    // 0x18176ca3e: xor rax, r12
    rax = v8576;

    // 0x18176ca45: mov rcx, rax
    rcx = v8587;

    // 0x18176ca4c: mov r13, rax
    r13 = v8587;

    // 0x18176ca7a: mov r15, rdi
    r15 = v8367;

    // 0x18176ca8f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2844;

    // 0x18176ca93: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7209;

    // 0x18176ca9b: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6525;

    // 0x18176caa2: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7226;

    // 0x18176caaa: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6267;

    // 0x18176cab1: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v6402;

    // 0x18176cabc: mov rdi, rax
    rdi = v8676;

    // 0x18176cacc: mov r13, rdx
    r13 = v8457;

    // 0x18176cacf: xor r13, r9
    r13 = v8727;

    // 0x18176cad6: mov rcx, r13
    rcx = v8738;

    // 0x18176cadd: mov r12, r13
    r12 = v8738;

    // 0x18176cae7: mov rcx, qword ptr [rbp - 0x178]
    rcx = v7777;

    // 0x18176caf9: mov r13, qword ptr [rbp - 0x40]
    r13 = v4160;

    // 0x18176cb1d: mov r12, rcx
    r12 = v8823;

    // 0x18176cb2a: xor rdx, rax
    rdx = v8832;

    // 0x18176cb31: mov rcx, rdx
    rcx = v8841;

    // 0x18176cb38: mov r9, rdx
    r9 = v8841;

    // 0x18176cb53: mov rax, r9
    rax = v8881;

    // 0x18176cb56: sub rax, rsi
    rax = v8899;

    // 0x18176cb59: sub rax, r11
    rax = v8901;

    // 0x18176cb5c: sub rax, r14
    rax = v8909;

    // 0x18176cb5f: sub rax, r8
    rax = v8917;

    // 0x18176cb79: mov r9, qword ptr [rbp - 0x78]
    r9 = v3699;

    // 0x18176cb7d: xor r9, rax
    r9 = t212;

    // 0x18176cb80: imul r9, rax
    r9 = t213;

    // 0x18176cb84: mov rcx, r9
    rcx = v8954;

    // 0x18176cb87: shr rcx, 0x3c
    rcx = t214;

    // 0x18176cb8b: mov rdi, r9
    rdi = v8954;

    // 0x18176cb8e: shr rdi, 0x20
    rdi = t215;

    // 0x18176cb92: shr rdi, cl
    rdi = t216;

    // 0x18176cb95: mov r10, qword ptr [rbp - 0x60]
    r10 = v4004;

    // 0x18176cb9c: xor rdi, r9
    rdi = t217;

    // 0x18176cb9f: imul rdi, rax
    rdi = t218;

    // 0x18176cba3: xor rdi, qword ptr [rbp - 0x118]
    rdi = t219;

    // 0x18176cbb6: mov rax, rdi
    rax = v9003;

    // 0x18176cbb9: sub rax, rsi
    rax = v9036;

    // 0x18176cbbc: sub rax, r11
    rax = v9038;

    // 0x18176cbbf: sub rax, r14
    rax = v9046;

    // 0x18176cbc2: sub rax, r8
    rax = v9054;

    // 0x18176cbc5: sub rax, rdx
    rax = v9062;

    // 0x18176cbd2: add rcx, rax
    rcx = t220;

    // 0x18176cbd5: add rsi, qword ptr [rbp - 0x138]
    rsi = v2805;

    // 0x18176cbdc: add rsi, r11
    rsi = v9088;

    // 0x18176cbdf: add rsi, r14
    rsi = v9096;

    // 0x18176cbe2: add rsi, r8
    rsi = v9104;

    // 0x18176cbe5: add rsi, rdx
    rsi = v9112;

    // 0x18176cbfd: add rdx, rcx
    rdx = v9130;

    // 0x18176cc04: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2818;

    // 0x18176cc0b: mov r13, qword ptr [rbp - 0x48]
    r13 = v3117;

    // 0x18176cc0f: sub r13, rcx
    r13 = t221;

    // 0x18176cc12: mov rdx, r12
    rdx = v8830;

    // 0x18176cc15: or rdx, qword ptr [rbp - 0x80]
    rdx = v8168;

    // 0x18176cc19: or r15, qword ptr [rbp - 0x58]
    r15 = v8270;

    // 0x18176cc21: or rdx, r10
    rdx = v8985;

    // 0x18176cc24: or rdx, r15
    rdx = v9193;

    // 0x18176cc27: mov rax, r13
    rax = v9176;

    // 0x18176cc2e: mov rsi, rdx
    rsi = v9218;

    // 0x18176cc38: add rax, rcx
    rax = v9172;

    // 0x18176cc3f: mov r14, qword ptr [rbp - 0x30]
    r14 = v8003;

    // 0x18176cc43: mov rax, r14
    rax = v9263;

    // 0x18176cc4a: mov r10, qword ptr [rbp - 0xa0]
    r10 = v7977;

    // 0x18176cc51: lea rdx, [r10 + rax]
    rdx = v9274;

    // 0x18176cc5a: mov rax, r11
    rax = v9278;

    // 0x18176cc6e: or rdx, rax
    rdx = v9291;

    // 0x18176cc71: mov rax, rdx
    rax = v9298;

    // 0x18176cc7b: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7900;

    // 0x18176cc89: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2857;

    // 0x18176cc96: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2844;

    // 0x18176cc9a: sub rcx, rax
    rcx = v9351;

    // 0x18176ccaa: mov r8, qword ptr [rbp - 0x70]
    r8 = v8083;

    // 0x18176ccb8: or rdi, rsi
    rdi = v9385;

    // 0x18176ccbb: imul rdi, rcx
    rdi = v9353;

    // 0x18176ccbf: add rdi, rax
    rdi = v9399;

    // 0x18176ccc5: mov rdx, r10
    rdx = v9274;

    // 0x18176ccd4: mov rax, qword ptr [rbp - 0xb0]
    rax = v7962;

    // 0x18176cce0: mov r10, qword ptr [rbp - 0x50]
    r10 = v6764;

    // 0x18176ccfb: mov rcx, r8
    rcx = v9377;

    // 0x18176ccfe: or rcx, qword ptr [rbp - 0x10]
    rcx = v7922;

    // 0x18176cd81: or r14, rax
    r14 = v9537;

    // 0x18176cdcc: mov r15, qword ptr [rbp - 0x70]
    r15 = v8083;

    // 0x18176cdd6: mov rax, qword ptr [rbp - 0x130]
    rax = v2673;

    // 0x18176cddd: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9153;

    // 0x18176cde4: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9244;

    // 0x18176cdf0: mov rdi, rax
    rdi = v9882;

    // 0x18176ce00: mov rdx, qword ptr [rbp - 0x168]
    rdx = v2831;

    // 0x18176ce0a: mov rax, rdx
    rax = v9936;

    // 0x18176ce28: mov rax, qword ptr [rbp - 0x10]
    rax = v7922;

    // 0x18176ce3d: sub r10, rcx
    r10 = v9992;

    // 0x18176ce60: add r10, r13
    r10 = v10023;

    // 0x18176ce63: mov rax, r15
    rax = v9865;

    // 0x18176ce8b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v9730;

    // 0x18176ce99: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v2985;

    // 0x18176cea0: sub rsi, rcx
    rsi = t222;

    // 0x18176cea3: add rsi, rax
    rsi = v10120;

    // 0x18176ceab: mov r10, qword ptr [rbp - 0x198]
    r10 = v3431;

    // 0x18176ceb2: add r10, qword ptr [rbp - 0x1a0]
    r10 = v10140;

    // 0x18176ceb9: add rsi, rcx
    rsi = v10118;

    // 0x18176cec6: imul rax, r10
    rax = t223;

    // 0x18176ceca: sub rax, rsi
    rax = t224;

    // 0x18176cecd: mov r9, qword ptr [rbp - 0x80]
    r9 = v8168;

    // 0x18176ced5: add rax, rsi
    rax = v10150;

    // 0x18176cee2: imul r8, r10
    r8 = t225;

    // 0x18176cef0: imul r10, r11
    r10 = t226;

    // 0x18176cef4: mov rcx, qword ptr [rbp - 0x108]
    rcx = v7382;

    // 0x18176cefb: imul rcx, r11
    rcx = t227;

    // 0x18176ceff: sub r10, rax
    r10 = t228;

    // 0x18176cf07: sub r8, rax
    r8 = t229;

    // 0x18176cf0a: sub r8, r10
    r8 = v10216;

    // 0x18176cf0d: sub rcx, rax
    rcx = t230;

    // 0x18176cf10: sub rcx, r10
    rcx = v10232;

    // 0x18176cf13: add r10, rax
    r10 = v10178;

    // 0x18176cf16: mov r12, qword ptr [rbp - 0x38]
    r12 = v8830;

    // 0x18176cf1e: sub rcx, r8
    rcx = v10240;

    // 0x18176cf21: add r10, r8
    r10 = v10248;

    // 0x18176cf24: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8985;

    // 0x18176cf2c: add r10, rcx
    r10 = v10270;

    // 0x18176cf40: mov r11, qword ptr [rbp - 0x160]
    r11 = v4312;

    // 0x18176cf4b: mov rbx, qword ptr [rbp - 0x1b8]
    rbx = v3008;

    // 0x18176cf52: sub rax, rbx
    rax = v10307;

    // 0x18176cf63: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6525;

    // 0x18176cf8b: sub rcx, r14
    rcx = v10329;

    // 0x18176cf8e: mov rbx, qword ptr [rbp - 0x58]
    rbx = v8270;

    // 0x18176cf96: sub r11, r14
    r11 = v10339;

    // 0x18176cf99: sub r10, r14
    r10 = v10335;

    // 0x18176cf9c: add r14, rcx
    r14 = v10366;

    // 0x18176cf9f: sub r11, rcx
    r11 = v10370;

    // 0x18176cfa2: sub r10, rcx
    r10 = v10378;

    // 0x18176cfa5: add rcx, rax
    rcx = v10321;

    // 0x18176cfa8: sub r8, rcx
    r8 = v10350;

    // 0x18176cfab: mov r15, qword ptr [rbp - 0x68]
    r15 = v8367;

    // 0x18176cfb3: add r14, r11
    r14 = v10428;

    // 0x18176cfb6: sub r10, r11
    r10 = v10402;

    // 0x18176cfb9: sub r8, r11
    r8 = v10418;

    // 0x18176cfc0: mov rdi, r12
    rdi = v10256;

    // 0x18176cfc3: add r14, r10
    r14 = v10456;

    // 0x18176cfc6: sub r8, r10
    r8 = v10448;

    // 0x18176cfc9: mov r12, rsi
    r12 = v10278;

    // 0x18176cfd0: add r8, r14
    r8 = v10462;

    // 0x18176cfd3: mov r10, qword ptr [rbp - 0x130]
    r10 = v2673;

    // 0x18176cfe1: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v3021;

    // 0x18176cfe8: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4152;

    // 0x18176cfef: sub rcx, r8
    rcx = t231;

    // 0x18176cff6: lea rax, [rcx + r8]
    rax = v10505;

    // 0x18176cffa: mov r14, qword ptr [rbp - 0x90]
    r14 = v5732;

    // 0x18176d001: sub r14, rax
    r14 = t232;

    // 0x18176d004: sub r13, qword ptr [rbp - 0x48]
    r13 = v10019;

    // 0x18176d012: add rsi, r13
    rsi = v10541;

    // 0x18176d01d: sub r13, rsi
    r13 = v10533;

    // 0x18176d02a: add rsi, r13
    rsi = v10574;

    // 0x18176d02d: mov r11, qword ptr [rbp - 0x18]
    r11 = v9193;

    // 0x18176d039: or r11, rdi
    r11 = v10460;

    // 0x18176d04a: imul r14, r8
    r14 = t233;

    // 0x18176d04e: sub r14, rcx
    r14 = v10614;

    // 0x18176d051: add rax, r11
    rax = v10521;

    // 0x18176d054: sub r14, r11
    r14 = v10618;

    // 0x18176d05b: add r14, rax
    r14 = v10626;

    // 0x18176d065: mov rax, qword ptr [rbp - 0x128]
    rax = v3047;

    // 0x18176d06c: mov r8, qword ptr [rbp - 0x1c8]
    r8 = v3034;

    // 0x18176d073: sub r8, rax
    r8 = v10667;

    // 0x18176d076: mov rcx, qword ptr [rbp - 0x118]
    rcx = v9218;

    // 0x18176d081: add r8, rax
    r8 = v10665;

    // 0x18176d08b: mov r8, qword ptr [rbp - 0x120]
    r8 = v9298;

    // 0x18176d099: add rax, r8
    rax = v10702;

    // 0x18176d0a3: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v3060;

    // 0x18176d0aa: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3616;

    // 0x18176d0b1: sub rcx, r8
    rcx = v10737;

    // 0x18176d0b4: mov r12, rcx
    r12 = v10739;

    // 0x18176d0bb: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v9977;

    // 0x18176d0c2: sub rdx, rdi
    rdx = v9936;

    // 0x18176d0c5: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10002;

    // 0x18176d0c9: sub rdx, rsi
    rdx = v10755;

    // 0x18176d0ee: mov r11, rdx
    r11 = v10765;

    // 0x18176d0f1: sub r11, rax
    r11 = v10797;

    // 0x18176d0f7: add r8, r12
    r8 = v10749;

    // 0x18176d0fa: mov r9, qword ptr [rbp - 0x98]
    r9 = v6267;

    // 0x18176d101: sub r9, r8
    r9 = v10823;

    // 0x18176d108: imul r14, rbx
    r14 = 0x0;

    // 0x18176d10c: mov r11, qword ptr [rbp - 0x100]
    r11 = v8380;

    // 0x18176d113: add r11, rdx
    r11 = t234;

    // 0x18176d116: sub r11, rax
    r11 = v10843;

    // 0x18176d119: add r11, qword ptr [rbp - 0xf8]
    r11 = t235;

    // 0x18176d120: sub r11, r14
    r11 = v10859;

    // 0x18176d123: mov rbx, r11
    rbx = v10867;

    // 0x18176d130: add r11, rbx
    r11 = t236;

    // 0x18176d133: imul r11, r15
    r11 = 0x0;

    // 0x18176d137: mov rbx, r15
    rbx = v10426;

    // 0x18176d13a: add rsi, rax
    rsi = v10783;

    // 0x18176d141: mov r15, qword ptr [rbp - 0xe0]
    r15 = v9946;

    // 0x18176d148: sub r15, rsi
    r15 = v10912;

    // 0x18176d14b: sub r15, rdi
    r15 = v10914;

    // 0x18176d14e: sub r15, r14
    r15 = v10922;

    // 0x18176d151: sub r15, r11
    r15 = v10930;

    // 0x18176d154: mov rsi, r15
    rsi = v10938;

    // 0x18176d164: add rdx, qword ptr [rbp - 0x78]
    rdx = t237;

    // 0x18176d168: sub rdx, rax
    rdx = v10958;

    // 0x18176d16b: mov r10, qword ptr [rbp - 0x38]
    r10 = v8830;

    // 0x18176d16f: imul r15, r10
    r15 = 0x0;

    // 0x18176d173: sub rdx, r14
    rdx = v10966;

    // 0x18176d176: sub rdx, r11
    rdx = v10980;

    // 0x18176d179: sub rdx, r15
    rdx = v10988;

    // 0x18176d186: add rax, rdx
    rax = t238;

    // 0x18176d189: sub r13, qword ptr [rbp - 0x20]
    r13 = v10566;

    // 0x18176d197: add rdx, r13
    rdx = v11022;

    // 0x18176d19a: imul rdx, r10
    rdx = 0x0;

    // 0x18176d19e: sub r13, rdx
    r13 = v11014;

    // 0x18176d1ab: add r13, rsi
    r13 = v11044;

    // 0x18176d1ae: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8985;

    // 0x18176d1b6: imul r13, rsi
    r13 = 0x0;

    // 0x18176d1ba: or rsi, r10
    rsi = v10974;

    // 0x18176d1bd: or rsi, rbx
    rsi = v10891;

    // 0x18176d1c0: sub rcx, r12
    rcx = v10739;

    // 0x18176d1c3: add r8, r9
    r8 = v10833;

    // 0x18176d1c6: sub rcx, r9
    rcx = v11078;

    // 0x18176d1cd: add rcx, r8
    rcx = v11086;

    // 0x18176d1d0: mov rbx, qword ptr [rbp - 0x130]
    rbx = v2673;

    // 0x18176d1ed: mov r12, qword ptr [rbp - 0x168]
    r12 = v2831;

    // 0x18176d1f4: add rsi, r12
    rsi = v11133;

    // 0x18176d1f7: mov r8, qword ptr [rbp - 0x138]
    r8 = v2805;

    // 0x18176d201: mov rcx, rdi
    rcx = v10753;

    // 0x18176d204: add rcx, r12
    rcx = v11145;

    // 0x18176d207: add rcx, qword ptr [rbp - 0x28]
    rcx = v11155;

    // 0x18176d20b: add rcx, r14
    rcx = v11163;

    // 0x18176d20e: add rcx, r11
    rcx = v11171;

    // 0x18176d211: add rcx, r15
    rcx = v11179;

    // 0x18176d221: add r9, rax
    r9 = v11197;

    // 0x18176d224: mov r12, rbx
    r12 = v11114;

    // 0x18176d246: add rdi, rax
    rdi = v11232;

    // 0x18176d272: add rdi, rax
    rdi = v11275;

    // 0x18176d297: add rsi, qword ptr [rbp - 0x48]
    rsi = v11135;

    // 0x18176d29b: add rsi, qword ptr [rbp - 0x30]
    rsi = v11325;

    // 0x18176d29f: add rsi, qword ptr [rbp - 0x20]
    rsi = v11333;

    // 0x18176d2a3: add rsi, rdx
    rsi = v11341;

    // 0x18176d2a6: add rsi, r13
    rsi = v11349;

    // 0x18176d2c1: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x180390005: mov rbp, qword ptr [r12 + 0x198]
    rbp = v11205;

    // 0x18039000d: mov rax, qword ptr [r12 + 0x170]
    rax = v10716;

    // 0x1803ec668: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xc6;
    *(uint64_t*)0x7fff001fee38 = 0x1803ec66d;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t239;
    *(uint8_t*)0x7fff001fee4e = t240;
    *(uint8_t*)0x7fff001fee4d = t241;
    *(uint8_t*)0x7fff001fee4c = t242;
    *(uint8_t*)0x7fff001fee4b = t243;
    *(uint8_t*)0x7fff001fee4a = t244;
    *(uint8_t*)0x7fff001fee49 = t245;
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
    *(uint8_t*)0x7fff001fee7f = t246;
    *(uint8_t*)0x7fff001fee7e = t247;
    *(uint8_t*)0x7fff001fee7d = t248;
    *(uint8_t*)0x7fff001fee7c = t249;
    *(uint8_t*)0x7fff001fee7b = t250;
    *(uint8_t*)0x7fff001fee7a = t251;
    *(uint8_t*)0x7fff001fee79 = t252;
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
    *(uint8_t*)0x7fff001fee27 = t253;
    *(uint8_t*)0x7fff001fee26 = t254;
    *(uint8_t*)0x7fff001fee25 = t255;
    *(uint8_t*)0x7fff001fee24 = t256;
    *(uint8_t*)0x7fff001fee23 = t257;
    *(uint8_t*)0x7fff001fee22 = t258;
    *(uint8_t*)0x7fff001fee21 = t259;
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
    *(uint8_t*)0x7fff001feebf = t260;
    *(uint8_t*)0x7fff001feebe = t261;
    *(uint8_t*)0x7fff001feebd = t262;
    *(uint8_t*)0x7fff001feebc = t263;
    *(uint8_t*)0x7fff001feebb = t264;
    *(uint8_t*)0x7fff001feeba = t265;
    *(uint8_t*)0x7fff001feeb9 = t266;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t267;
    *(uint8_t*)0x7fff001feec6 = t268;
    *(uint8_t*)0x7fff001feec5 = t269;
    *(uint8_t*)0x7fff001feec4 = t270;
    *(uint8_t*)0x7fff001feec3 = t271;
    *(uint8_t*)0x7fff001feec2 = t272;
    *(uint8_t*)0x7fff001feec1 = t273;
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
    *(uint8_t*)0x7fff001feee7 = t274;
    *(uint8_t*)0x7fff001feee6 = t275;
    *(uint8_t*)0x7fff001feee5 = t276;
    *(uint8_t*)0x7fff001feee4 = t277;
    *(uint8_t*)0x7fff001feee3 = t278;
    *(uint8_t*)0x7fff001feee2 = t279;
    *(uint8_t*)0x7fff001feee1 = t280;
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
    *(uint8_t*)0x7fff001feeff = t281;
    *(uint8_t*)0x7fff001feefe = t282;
    *(uint8_t*)0x7fff001feefd = t283;
    *(uint8_t*)0x7fff001feefc = t284;
    *(uint8_t*)0x7fff001feefb = t285;
    *(uint8_t*)0x7fff001feefa = t286;
    *(uint8_t*)0x7fff001feef9 = t287;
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
    *(uint8_t*)0x7fff001fef0f = t288;
    *(uint8_t*)0x7fff001fef0e = t289;
    *(uint8_t*)0x7fff001fef0d = t290;
    *(uint8_t*)0x7fff001fef0c = t291;
    *(uint8_t*)0x7fff001fef0b = t292;
    *(uint8_t*)0x7fff001fef0a = t293;
    *(uint8_t*)0x7fff001fef09 = t294;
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
    *(uint8_t*)0x7fff001fef37 = t295;
    *(uint8_t*)0x7fff001fef36 = t296;
    *(uint8_t*)0x7fff001fef35 = t297;
    *(uint8_t*)0x7fff001fef34 = t298;
    *(uint8_t*)0x7fff001fef33 = t299;
    *(uint8_t*)0x7fff001fef32 = t300;
    *(uint8_t*)0x7fff001fef31 = t301;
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
    *(uint8_t*)0x7fff001fef67 = t302;
    *(uint8_t*)0x7fff001fef66 = t303;
    *(uint8_t*)0x7fff001fef65 = t304;
    *(uint8_t*)0x7fff001fef64 = t305;
    *(uint8_t*)0x7fff001fef63 = t306;
    *(uint8_t*)0x7fff001fef62 = t307;
    *(uint8_t*)0x7fff001fef61 = t308;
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
    *(uint8_t*)0x7fff001fef7f = t309;
    *(uint8_t*)0x7fff001fef7e = t310;
    *(uint8_t*)0x7fff001fef7d = t311;
    *(uint8_t*)0x7fff001fef7c = t312;
    *(uint8_t*)0x7fff001fef7b = t313;
    *(uint8_t*)0x7fff001fef7a = t314;
    *(uint8_t*)0x7fff001fef79 = t315;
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
    *(uint8_t*)0x7fff001fefbf = t316;
    *(uint8_t*)0x7fff001fefbe = t317;
    *(uint8_t*)0x7fff001fefbd = t318;
    *(uint8_t*)0x7fff001fefbc = t319;
    *(uint8_t*)0x7fff001fefbb = t320;
    *(uint8_t*)0x7fff001fefba = t321;
    *(uint8_t*)0x7fff001fefb9 = t322;
    *(uint64_t*)0x7fff001fefb8 = v2057;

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

    // 0x1803ec677: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b01b58: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b01b69: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18176b8f5: push rbp
    *(uint8_t*)0x7fff001fee37 = t316;
    *(uint8_t*)0x7fff001fee36 = t317;
    *(uint8_t*)0x7fff001fee35 = t318;
    *(uint8_t*)0x7fff001fee34 = t319;
    *(uint8_t*)0x7fff001fee33 = t320;
    *(uint8_t*)0x7fff001fee32 = t321;
    *(uint8_t*)0x7fff001fee31 = t322;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18176b903: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x18176b90e: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x74;
    *(uint8_t*)0x7fff001fecfe = 0xfc;
    *(uint8_t*)0x7fff001fecfd = 0x55;
    *(uint8_t*)0x7fff001fecfc = 0x6a;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x43;
    *(uint8_t*)0x7fff001fecf9 = 0x7b;
    *(uint64_t*)0x7fff001fecf8 = v2805;

    // 0x18176b91a: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t323;
    *(uint8_t*)0x7fff001fed16 = t324;
    *(uint8_t*)0x7fff001fed15 = t325;
    *(uint8_t*)0x7fff001fed14 = t326;
    *(uint8_t*)0x7fff001fed13 = t327;
    *(uint8_t*)0x7fff001fed12 = t328;
    *(uint8_t*)0x7fff001fed11 = t329;
    *(uint64_t*)0x7fff001fed10 = v2818;

    // 0x18176b926: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x7f;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xb6;
    *(uint64_t*)0x7fff001fecc8 = v2831;

    // 0x18176b932: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t330;
    *(uint8_t*)0x7fff001fee0e = t331;
    *(uint8_t*)0x7fff001fee0d = t332;
    *(uint8_t*)0x7fff001fee0c = t333;
    *(uint8_t*)0x7fff001fee0b = t334;
    *(uint8_t*)0x7fff001fee0a = t335;
    *(uint8_t*)0x7fff001fee09 = t336;
    *(uint64_t*)0x7fff001fee08 = v2844;

    // 0x18176b94b: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x9744f5ac1ae679a0;

    // 0x18176b95a: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2878;

    // 0x18176b96b: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2857;

    // 0x18176b9c7: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = t337;
    *(uint8_t*)0x7fff001fec86 = t338;
    *(uint8_t*)0x7fff001fec85 = t339;
    *(uint8_t*)0x7fff001fec84 = t340;
    *(uint8_t*)0x7fff001fec83 = t341;
    *(uint8_t*)0x7fff001fec82 = t342;
    *(uint8_t*)0x7fff001fec81 = t343;
    *(uint64_t*)0x7fff001fec80 = v2985;

    // 0x18176b9e9: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3008;

    // 0x18176b9f7: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = t344;
    *(uint8_t*)0x7fff001fec76 = t345;
    *(uint8_t*)0x7fff001fec75 = t346;
    *(uint8_t*)0x7fff001fec74 = t347;
    *(uint8_t*)0x7fff001fec73 = t348;
    *(uint8_t*)0x7fff001fec72 = t349;
    *(uint8_t*)0x7fff001fec71 = t350;
    *(uint64_t*)0x7fff001fec70 = v3021;

    // 0x18176ba05: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x60;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x4;
    *(uint64_t*)0x7fff001fec68 = v3034;

    // 0x18176ba13: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3047;

    // 0x18176ba21: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3060;

    // 0x18176ba4a: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v3094;

    // 0x18176ba81: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v3159;

    // 0x18176ba92: mov qword ptr [rbp - 0x100], r11
    *(uint64_t*)0x7fff001fed30 = v3191;

    // 0x18176babb: or r14d, edx
    *(bytes<0>*)<sym> = t351;

    // 0x18176babe: cmp rdi, r9
    *(bytes<0>*)<sym> = v3139;

    // 0x18176bac1: adc eax, edx
    *(bytes<0>*)<sym> = t352;

    // 0x18176bac3: cmp rdi, r10
    *(bytes<0>*)<sym> = v3139;

    // 0x18176bac6: sbb eax, r14d
    *(bytes<0>*)<sym> = t353;

    // 0x18176bac9: lea edi, [r11 + rax*2]
    *(bytes<0>*)<sym> = t354;

    // 0x18176bada: and edi, 0xffffff
    *(bytes<0>*)<sym> = t355;

    // 0x18176bae0: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t356;
    *(uint8_t*)0x7fff001fed2e = t357;
    *(uint8_t*)0x7fff001fed2d = t358;
    *(uint8_t*)0x7fff001fed2c = t359;
    *(uint8_t*)0x7fff001fed2b = t360;
    *(uint8_t*)0x7fff001fed2a = t361;
    *(uint8_t*)0x7fff001fed29 = t362;
    *(uint64_t*)0x7fff001fed28 = v3314;

    // 0x18176baf3: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t363;
    *(uint8_t*)0x7fff001fed3e = t364;
    *(uint8_t*)0x7fff001fed3d = t365;
    *(uint8_t*)0x7fff001fed3c = t366;
    *(uint8_t*)0x7fff001fed3b = t367;
    *(uint8_t*)0x7fff001fed3a = t368;
    *(uint8_t*)0x7fff001fed39 = t369;
    *(uint64_t*)0x7fff001fed38 = v3336;

    // 0x18176bafa: shl edx, 4
    *(bytes<0>*)<sym> = t370;

    // 0x18176bafd: cmp rax, rsi
    *(bytes<0>*)<sym> = v3306;

    // 0x18176bb03: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3306;

    // 0x18176bb0e: shr eax, 0x14
    *(bytes<0>*)<sym> = t371;

    // 0x18176bb11: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t372;
    *(uint8_t*)0x7fff001fed46 = t373;
    *(uint8_t*)0x7fff001fed45 = t374;
    *(uint8_t*)0x7fff001fed44 = t375;
    *(uint8_t*)0x7fff001fed43 = t376;
    *(uint8_t*)0x7fff001fed42 = t377;
    *(uint8_t*)0x7fff001fed41 = t378;
    *(uint64_t*)0x7fff001fed40 = v3394;

    // 0x18176bb18: shl eax, 0x18
    *(bytes<0>*)<sym> = t379;

    // 0x18176bb1b: add eax, edx
    *(bytes<0>*)<sym> = t380;

    // 0x18176bb24: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v3117;

    // 0x18176bb32: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = t381;
    *(uint8_t*)0x7fff001fec9e = t382;
    *(uint8_t*)0x7fff001fec9d = t383;
    *(uint8_t*)0x7fff001fec9c = t384;
    *(uint8_t*)0x7fff001fec9b = t385;
    *(uint8_t*)0x7fff001fec9a = t386;
    *(uint8_t*)0x7fff001fec99 = t387;
    *(uint64_t*)0x7fff001fec98 = v3431;

    // 0x18176bb4a: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v3481;

    // 0x18176bb4e: shr eax, 1
    *(bytes<0>*)<sym> = t388;

    // 0x18176bb55: cmp rcx, rdx
    *(bytes<0>*)<sym> = t389;

    // 0x18176bb5c: lea ecx, [rax + rdi]
    *(bytes<0>*)<sym> = t390;

    // 0x18176bb85: cmp rcx, rdx
    *(bytes<0>*)<sym> = t391;

    // 0x18176bb88: adc eax, edi
    *(bytes<0>*)<sym> = t392;

    // 0x18176bb95: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3616;

    // 0x18176bbbd: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176bbc0: adc r12d, edi
    *(bytes<0>*)<sym> = t393;

    // 0x18176bc45: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = t394;
    *(uint8_t*)0x7fff001fedbe = t395;
    *(uint8_t*)0x7fff001fedbd = t396;
    *(uint8_t*)0x7fff001fedbc = t397;
    *(uint8_t*)0x7fff001fedbb = t398;
    *(uint8_t*)0x7fff001fedba = t399;
    *(uint8_t*)0x7fff001fedb9 = t400;
    *(uint64_t*)0x7fff001fedb8 = v3699;

    // 0x18176bc6b: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t401;
    *(uint8_t*)0x7fff001fed1e = t402;
    *(uint8_t*)0x7fff001fed1d = t403;
    *(uint8_t*)0x7fff001fed1c = t404;
    *(uint8_t*)0x7fff001fed1b = t405;
    *(uint8_t*)0x7fff001fed1a = t406;
    *(uint8_t*)0x7fff001fed19 = t407;
    *(uint64_t*)0x7fff001fed18 = v3817;

    // 0x18176bcbe: cmp r9, rcx
    *(bytes<0>*)<sym> = t408;

    // 0x18176bcca: and edi, esi
    *(bytes<0>*)<sym> = t409;

    // 0x18176bcf2: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t410;
    *(uint8_t*)0x7fff001fed9e = t411;
    *(uint8_t*)0x7fff001fed9d = t412;
    *(uint8_t*)0x7fff001fed9c = t413;
    *(uint8_t*)0x7fff001fed9b = t414;
    *(uint8_t*)0x7fff001fed9a = t415;
    *(uint8_t*)0x7fff001fed99 = t416;
    *(uint64_t*)0x7fff001fed98 = v4045;

    // 0x18176bd00: cmp rax, 0x10
    *(bytes<0>*)<sym> = t417;

    // 0x18176bd04: adc edx, 0
    *(bytes<0>*)<sym> = t418;

    // 0x18176bd1a: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t419;
    *(uint8_t*)0x7fff001fedd6 = t420;
    *(uint8_t*)0x7fff001fedd5 = t421;
    *(uint8_t*)0x7fff001fedd4 = t422;
    *(uint8_t*)0x7fff001fedd3 = t423;
    *(uint8_t*)0x7fff001fedd2 = t424;
    *(uint8_t*)0x7fff001fedd1 = t425;
    *(uint64_t*)0x7fff001fedd0 = v4004;

    // 0x18176bd4e: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4175;

    // 0x18176bd60: cmp rsi, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176bdce: mov dword ptr [rbp - 0x88], edx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x18176bddb: cmp eax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176bde7: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4349;

    // 0x18176bdff: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176be10: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v4424;

    // 0x18176be34: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v4160;

    // 0x18176be3c: mov dword ptr [rcx + rax], r9d
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint8_t*)0x10 = 0x0;
    *(uint32_t*)0x10 = 0x0;

    // 0x18176be49: cmp r15d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176be5e: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176be79: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v4615;

    // 0x18176be87: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4643;

    // 0x18176be8b: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4152;

    // 0x18176be98: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4671;

    // 0x18176bea2: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v4690;

    // 0x18176bec6: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4312;

    // 0x18176bed9: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4316;

    // 0x18176bee3: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176beed: test ebx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176bf1c: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x18176bf29: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176bf3e: cmp r14w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176bf48: test r11d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176bf8b: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176bf9d: cmp word ptr [rbp - 0x58], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176bfab: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176c048: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5356;

    // 0x18176c056: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v5278;

    // 0x18176c080: movups xmmword ptr [r8 + rcx], xmm0
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint8_t*)0x20 = 0x0;
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint128_t*)0x18 = 0x0;

    // 0x18176c08f: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v5338;

    // 0x18176c0a8: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5488;

    // 0x18176c0e9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176c0f0: mov dword ptr [rbp - 0xe8], esi
    *(uint32_t*)0x7fff001fed48 = 0x1;

    // 0x18176c0fa: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v5592;

    // 0x18176c109: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5619;

    // 0x18176c149: cmp rax, 8
    *(bytes<0>*)<sym> = t426;

    // 0x18176c154: mov r8d, r11d
    *(bytes<0>*)<sym> = t427;

    // 0x18176c157: adc r8d, 0
    *(bytes<0>*)<sym> = t428;

    // 0x18176c162: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t429;
    *(uint8_t*)0x7fff001fed7e = t430;
    *(uint8_t*)0x7fff001fed7d = t431;
    *(uint8_t*)0x7fff001fed7c = t432;
    *(uint8_t*)0x7fff001fed7b = t433;
    *(uint8_t*)0x7fff001fed7a = t434;
    *(uint8_t*)0x7fff001fed79 = t435;
    *(uint64_t*)0x7fff001fed78 = v5712;

    // 0x18176c174: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5732;

    // 0x18176c181: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t436;
    *(uint8_t*)0x7fff001fed8e = t437;
    *(uint8_t*)0x7fff001fed8d = t438;
    *(uint8_t*)0x7fff001fed8c = t439;
    *(uint8_t*)0x7fff001fed8b = t440;
    *(uint8_t*)0x7fff001fed8a = t441;
    *(uint8_t*)0x7fff001fed89 = t442;
    *(uint64_t*)0x7fff001fed88 = v5747;

    // 0x18176c192: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t443;
    *(uint8_t*)0x7fff001fed96 = t444;
    *(uint8_t*)0x7fff001fed95 = t445;
    *(uint8_t*)0x7fff001fed94 = t446;
    *(uint8_t*)0x7fff001fed93 = t447;
    *(uint8_t*)0x7fff001fed92 = t448;
    *(uint8_t*)0x7fff001fed91 = t449;
    *(uint64_t*)0x7fff001fed90 = v5768;

    // 0x18176c1b8: cmp rax, 1
    *(bytes<0>*)<sym> = t450;

    // 0x18176c1bf: adc esi, -1
    *(bytes<0>*)<sym> = t451;

    // 0x18176c1c2: sub esi, r11d
    *(bytes<0>*)<sym> = t452;

    // 0x18176c1c8: cmp rcx, r12
    *(bytes<0>*)<sym> = v5862;

    // 0x18176c1cb: adc esi, 0
    *(bytes<0>*)<sym> = t453;

    // 0x18176c248: cmp rsi, rcx
    *(bytes<0>*)<sym> = t454;

    // 0x18176c25e: mov qword ptr [rbp - 0x188], rbx
    *(uint8_t*)0x7fff001fecaf = t455;
    *(uint8_t*)0x7fff001fecae = t456;
    *(uint8_t*)0x7fff001fecad = t457;
    *(uint8_t*)0x7fff001fecac = t458;
    *(uint8_t*)0x7fff001fecab = t459;
    *(uint8_t*)0x7fff001fecaa = t460;
    *(uint8_t*)0x7fff001feca9 = t461;
    *(uint64_t*)0x7fff001feca8 = v5959;

    // 0x18176c287: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = t462;
    *(uint8_t*)0x7fff001feca6 = t463;
    *(uint8_t*)0x7fff001feca5 = t464;
    *(uint8_t*)0x7fff001feca4 = t465;
    *(uint8_t*)0x7fff001feca3 = t466;
    *(uint8_t*)0x7fff001feca2 = t467;
    *(uint8_t*)0x7fff001feca1 = t468;
    *(uint64_t*)0x7fff001feca0 = v6015;

    // 0x18176c298: cmp r8, rcx
    *(bytes<0>*)<sym> = t469;

    // 0x18176c2a3: and ecx, eax
    *(bytes<0>*)<sym> = t470;

    // 0x18176c2a7: mov dword ptr [rbp - 0x140], ecx
    *(uint8_t*)0x7fff001fecf3 = t471;
    *(uint8_t*)0x7fff001fecf2 = t472;
    *(uint8_t*)0x7fff001fecf1 = t473;
    *(uint8_t*)0x7fff001fecf0 = t474;
    *(uint32_t*)0x7fff001fecf0 = v6132;

    // 0x18176c2e6: cmp rsi, rax
    *(bytes<0>*)<sym> = t475;

    // 0x18176c2f1: mov dword ptr [rbp - 0x13c], eax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = t476;
    *(uint32_t*)0x7fff001fecf4 = t477;

    // 0x18176c2f9: and ecx, eax
    *(bytes<0>*)<sym> = t478;

    // 0x18176c31a: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6267;

    // 0x18176c35e: cmp rsi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176c386: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6402;

    // 0x18176c398: cmp eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x28;

    // 0x18176c3b2: cmp esi, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176c3b8: mov qword ptr [rdx + r10], r8
    *(uint64_t*)0x7fff001fece0 = v6318;

    // 0x18176c3e1: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6525;

    // 0x18176c43e: mov qword ptr [rsi + rax], r8
    *(uint8_t*)0x2f = 0x0;
    *(uint8_t*)0x2e = 0x0;
    *(uint8_t*)0x2d = 0x0;
    *(uint8_t*)0x2c = 0x0;
    *(uint8_t*)0x2b = 0x0;
    *(uint8_t*)0x2a = 0x0;
    *(uint8_t*)0x29 = 0x0;
    *(uint64_t*)0x28 = v6617;

    // 0x18176c460: cmp rdx, r12
    *(bytes<0>*)<sym> = v6653;

    // 0x18176c4ae: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6764;

    // 0x18176c4c9: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t479;
    *(uint8_t*)0x7fff001fee1e = t480;
    *(uint8_t*)0x7fff001fee1d = t481;
    *(uint8_t*)0x7fff001fee1c = t482;
    *(uint8_t*)0x7fff001fee1b = t483;
    *(uint8_t*)0x7fff001fee1a = t484;
    *(uint8_t*)0x7fff001fee19 = t485;
    *(uint64_t*)0x7fff001fee18 = v6801;

    // 0x18176c4d3: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t486;
    *(uint8_t*)0x7fff001fedfe = t487;
    *(uint8_t*)0x7fff001fedfd = t488;
    *(uint8_t*)0x7fff001fedfc = t489;
    *(uint8_t*)0x7fff001fedfb = t490;
    *(uint8_t*)0x7fff001fedfa = t491;
    *(uint8_t*)0x7fff001fedf9 = t492;
    *(uint64_t*)0x7fff001fedf8 = v6828;

    // 0x18176c530: xor edx, edi
    *(bytes<0>*)<sym> = t493;

    // 0x18176c532: imul eax, edx
    *(bytes<0>*)<sym> = t494;

    // 0x18176c535: xor r8d, r10d
    *(bytes<0>*)<sym> = t495;

    // 0x18176c538: imul esi, r8d
    *(bytes<0>*)<sym> = t496;

    // 0x18176c53c: xor esi, eax
    *(bytes<0>*)<sym> = t497;

    // 0x18176c558: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0xd4;
    *(uint8_t*)0x7fff001fecb6 = 0x24;
    *(uint8_t*)0x7fff001fecb5 = 0xd8;
    *(uint8_t*)0x7fff001fecb4 = 0x40;
    *(uint8_t*)0x7fff001fecb3 = 0x14;
    *(uint8_t*)0x7fff001fecb2 = 0xac;
    *(uint8_t*)0x7fff001fecb1 = 0xd6;
    *(uint64_t*)0x7fff001fecb0 = v6988;

    // 0x18176c567: mov ecx, esi
    *(bytes<0>*)<sym> = t498;

    // 0x18176c574: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t499;
    *(uint8_t*)0x7fff001fee26 = t500;
    *(uint8_t*)0x7fff001fee25 = t501;
    *(uint8_t*)0x7fff001fee24 = t502;
    *(uint8_t*)0x7fff001fee23 = t503;
    *(uint8_t*)0x7fff001fee22 = t504;
    *(uint8_t*)0x7fff001fee21 = t505;
    *(uint64_t*)0x7fff001fee20 = v7032;

    // 0x18176c603: mov r13d, edx
    *(bytes<0>*)<sym> = t506;

    // 0x18176c606: shr r13d, 0x14
    *(bytes<0>*)<sym> = t507;

    // 0x18176c623: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v7209;

    // 0x18176c62f: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v7226;

    // 0x18176c648: cmp r15, r8
    *(bytes<0>*)<sym> = v7062;

    // 0x18176c66b: cmp rdi, r8
    *(bytes<0>*)<sym> = v7141;

    // 0x18176c681: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t508;
    *(uint8_t*)0x7fff001fed2e = t509;
    *(uint8_t*)0x7fff001fed2d = t510;
    *(uint8_t*)0x7fff001fed2c = t511;
    *(uint8_t*)0x7fff001fed2b = t512;
    *(uint8_t*)0x7fff001fed2a = t513;
    *(uint8_t*)0x7fff001fed29 = t514;
    *(uint64_t*)0x7fff001fed28 = v7382;

    // 0x18176c6a3: shr esi, 1
    *(bytes<0>*)<sym> = t515;

    // 0x18176c6a5: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176c766: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xcb;
    *(uint8_t*)0x7fff001fed7e = 0xbe;
    *(uint8_t*)0x7fff001fed7d = 0xae;
    *(uint8_t*)0x7fff001fed7c = 0x9e;
    *(uint8_t*)0x7fff001fed7b = 0x19;
    *(uint8_t*)0x7fff001fed7a = 0xf4;
    *(uint8_t*)0x7fff001fed79 = 0xf5;
    *(uint64_t*)0x7fff001fed78 = v7657;

    // 0x18176c7a9: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x57;
    *(uint8_t*)0x7fff001fed76 = 0x6c;
    *(uint8_t*)0x7fff001fed75 = 0xb3;
    *(uint8_t*)0x7fff001fed74 = 0x2b;
    *(uint8_t*)0x7fff001fed73 = 0x1e;
    *(uint8_t*)0x7fff001fed72 = 0x64;
    *(uint8_t*)0x7fff001fed71 = 0x54;
    *(uint64_t*)0x7fff001fed70 = v7737;

    // 0x18176c7ca: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t516;
    *(uint8_t*)0x7fff001fecbe = t517;
    *(uint8_t*)0x7fff001fecbd = t518;
    *(uint8_t*)0x7fff001fecbc = t519;
    *(uint8_t*)0x7fff001fecbb = t520;
    *(uint8_t*)0x7fff001fecba = t521;
    *(uint8_t*)0x7fff001fecb9 = t522;
    *(uint64_t*)0x7fff001fecb8 = v7777;

    // 0x18176c7d4: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0xf0;
    *(uint8_t*)0x7fff001fed26 = 0xb3;
    *(uint8_t*)0x7fff001fed25 = 0xc1;
    *(uint8_t*)0x7fff001fed24 = 0x2b;
    *(uint8_t*)0x7fff001fed23 = 0x6;
    *(uint8_t*)0x7fff001fed22 = 0xc9;
    *(uint8_t*)0x7fff001fed21 = 0xd5;
    *(uint64_t*)0x7fff001fed20 = v7796;

    // 0x18176c82c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xf6;
    *(uint8_t*)0x7fff001fed8e = 0xf7;
    *(uint8_t*)0x7fff001fed8d = 0xeb;
    *(uint8_t*)0x7fff001fed8c = 0x6c;
    *(uint8_t*)0x7fff001fed8b = 0xe9;
    *(uint8_t*)0x7fff001fed8a = 0x8c;
    *(uint8_t*)0x7fff001fed89 = 0x4d;
    *(uint64_t*)0x7fff001fed88 = v7900;

    // 0x18176c83d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7922;

    // 0x18176c857: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7962;

    // 0x18176c865: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7977;

    // 0x18176c86c: cmp esi, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176c872: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v8003;

    // 0x18176c878: mov dword ptr [rbp - 0xc8], edx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x18176c887: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18176c89f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8083;

    // 0x18176c8e8: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8168;

    // 0x18176c900: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x4f;
    *(uint8_t*)0x7fff001fed46 = 0x96;
    *(uint8_t*)0x7fff001fed45 = 0x85;
    *(uint8_t*)0x7fff001fed44 = 0xc4;
    *(uint8_t*)0x7fff001fed43 = 0xe4;
    *(uint8_t*)0x7fff001fed42 = 0xd8;
    *(uint8_t*)0x7fff001fed41 = 0x84;
    *(uint64_t*)0x7fff001fed40 = v8159;

    // 0x18176c93b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8270;

    // 0x18176c93f: mov eax, dword ptr [rbp - 0x13c]
    *(bytes<0>*)<sym> = t477;

    // 0x18176c994: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = t523;
    *(uint8_t*)0x7fff001fed36 = t524;
    *(uint8_t*)0x7fff001fed35 = t525;
    *(uint8_t*)0x7fff001fed34 = t526;
    *(uint8_t*)0x7fff001fed33 = t527;
    *(uint8_t*)0x7fff001fed32 = t528;
    *(uint8_t*)0x7fff001fed31 = t529;
    *(uint64_t*)0x7fff001fed30 = v8380;

    // 0x18176c9ac: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x26;
    *(uint8_t*)0x7fff001fed3e = 0x9f;
    *(uint8_t*)0x7fff001fed3d = 0x2d;
    *(uint8_t*)0x7fff001fed3c = 0xb;
    *(uint8_t*)0x7fff001fed3b = 0x89;
    *(uint8_t*)0x7fff001fed3a = 0xc9;
    *(uint8_t*)0x7fff001fed39 = 0xb1;
    *(uint64_t*)0x7fff001fed38 = v8406;

    // 0x18176ca7d: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8367;

    // 0x18176ca97: mov qword ptr [rdi + rax], rcx
    *(uint8_t*)0x7fff001fece7 = t530;
    *(uint8_t*)0x7fff001fece6 = t531;
    *(uint8_t*)0x7fff001fece5 = t532;
    *(uint8_t*)0x7fff001fece4 = t533;
    *(uint8_t*)0x7fff001fece3 = t534;
    *(uint8_t*)0x7fff001fece2 = t535;
    *(uint8_t*)0x7fff001fece1 = t536;
    *(uint64_t*)0x7fff001fece0 = v8678;

    // 0x18176caa6: mov qword ptr [rdi + rax], rcx
    *(uint64_t*)0x7fff001fece0 = v8693;

    // 0x18176cab8: mov qword ptr [rdi + rax], rcx
    *(uint64_t*)0x7fff001fece0 = v8708;

    // 0x18176caee: mov qword ptr [r10 + rdi], rcx
    *(uint8_t*)0x7fff001fece7 = t537;
    *(uint8_t*)0x7fff001fece6 = t538;
    *(uint8_t*)0x7fff001fece5 = t539;
    *(uint8_t*)0x7fff001fece4 = t540;
    *(uint8_t*)0x7fff001fece3 = t541;
    *(uint8_t*)0x7fff001fece2 = t542;
    *(uint8_t*)0x7fff001fece1 = t543;
    *(uint64_t*)0x7fff001fece0 = v8767;

    // 0x18176cb0d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xd316aa638e953eb9;

    // 0x18176cb4c: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0xd;
    *(uint8_t*)0x7fff001fed4e = 0xe2;
    *(uint8_t*)0x7fff001fed4d = 0xf3;
    *(uint8_t*)0x7fff001fed4c = 0x42;
    *(uint8_t*)0x7fff001fed4b = 0x9e;
    *(uint8_t*)0x7fff001fed4a = 0x69;
    *(uint8_t*)0x7fff001fed49 = 0xbb;
    *(uint64_t*)0x7fff001fed48 = v8881;

    // 0x18176cbaa: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t544;
    *(uint8_t*)0x7fff001fedbe = t545;
    *(uint8_t*)0x7fff001fedbd = t546;
    *(uint8_t*)0x7fff001fedbc = t547;
    *(uint8_t*)0x7fff001fedbb = t548;
    *(uint8_t*)0x7fff001fedba = t549;
    *(uint8_t*)0x7fff001fedb9 = t550;
    *(uint64_t*)0x7fff001fedb8 = v9003;

    // 0x18176cbae: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8830;

    // 0x18176cbf5: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8985;

    // 0x18176cc00: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x38;
    *(uint8_t*)0x7fff001fedf6 = 0x98;
    *(uint8_t*)0x7fff001fedf5 = 0x78;
    *(uint8_t*)0x7fff001fedf4 = 0xf1;
    *(uint8_t*)0x7fff001fedf3 = 0x6d;
    *(uint8_t*)0x7fff001fedf2 = 0xba;
    *(uint8_t*)0x7fff001fedf1 = 0xca;
    *(uint64_t*)0x7fff001fedf0 = v9153;

    // 0x18176cc1d: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9193;

    // 0x18176cc31: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v9218;

    // 0x18176cc3b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t551;
    *(uint8_t*)0x7fff001fedee = t552;
    *(uint8_t*)0x7fff001feded = t553;
    *(uint8_t*)0x7fff001fedec = t554;
    *(uint8_t*)0x7fff001fedeb = t555;
    *(uint8_t*)0x7fff001fedea = t556;
    *(uint8_t*)0x7fff001fede9 = t557;
    *(uint64_t*)0x7fff001fede8 = v9244;

    // 0x18176cc74: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v9298;

    // 0x18176cd02: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v9496;

    // 0x18176cd25: cmp edx, eax
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x18176cd2e: cmp r9d, eax
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x18176cd43: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176cd68: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176cd6e: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x18176cd84: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v9730;

    // 0x18176cd8b: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176cda2: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176cdab: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176cdbe: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176cdd3: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176cde1: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = 0x38;
    *(uint8_t*)0x7fff001fee46 = 0x98;
    *(uint8_t*)0x7fff001fee45 = 0x78;
    *(uint8_t*)0x7fff001fee44 = 0xf1;
    *(uint8_t*)0x7fff001fee43 = 0x6d;
    *(uint8_t*)0x7fff001fee42 = 0xba;
    *(uint8_t*)0x7fff001fee41 = 0xca;
    *(uint64_t*)0x7fff001fee40 = v9884;

    // 0x18176cde8: mov qword ptr [rax + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t558;
    *(uint8_t*)0x7fff001fee7e = t559;
    *(uint8_t*)0x7fff001fee7d = t560;
    *(uint8_t*)0x7fff001fee7c = t561;
    *(uint8_t*)0x7fff001fee7b = t562;
    *(uint8_t*)0x7fff001fee7a = t563;
    *(uint8_t*)0x7fff001fee79 = t564;
    *(uint64_t*)0x7fff001fee78 = v9897;

    // 0x18176cdec: mov qword ptr [rax + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t565;
    *(uint8_t*)0x7fff001feebe = t566;
    *(uint8_t*)0x7fff001feebd = t567;
    *(uint8_t*)0x7fff001feebc = t568;
    *(uint8_t*)0x7fff001feebb = t569;
    *(uint8_t*)0x7fff001feeba = t570;
    *(uint8_t*)0x7fff001feeb9 = t571;
    *(uint64_t*)0x7fff001feeb8 = v9403;

    // 0x18176cdf7: test ebx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176ce14: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x8b;
    *(uint8_t*)0x7fff001fed56 = 0x3;
    *(uint8_t*)0x7fff001fed55 = 0xaa;
    *(uint8_t*)0x7fff001fed54 = 0x94;
    *(uint8_t*)0x7fff001fed53 = 0x3f;
    *(uint8_t*)0x7fff001fed52 = 0xbc;
    *(uint8_t*)0x7fff001fed51 = 0xcd;
    *(uint64_t*)0x7fff001fed50 = v9946;

    // 0x18176ce30: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9977;

    // 0x18176ce44: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v10002;

    // 0x18176ce6a: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10035;

    // 0x18176cf2f: mov qword ptr [rdi + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t572;
    *(uint8_t*)0x7fff001feec6 = t573;
    *(uint8_t*)0x7fff001feec5 = t574;
    *(uint8_t*)0x7fff001feec4 = t575;
    *(uint8_t*)0x7fff001feec3 = t576;
    *(uint8_t*)0x7fff001feec2 = t577;
    *(uint8_t*)0x7fff001feec1 = t578;
    *(uint64_t*)0x7fff001feec0 = v10284;

    // 0x18176cfda: mov qword ptr [r10 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v10484;

    // 0x18176d019: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10551;

    // 0x18176d035: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10586;

    // 0x18176d05e: mov qword ptr [r10 + 0xc8], r14
    *(uint8_t*)0x7fff001fef0f = t579;
    *(uint8_t*)0x7fff001fef0e = t580;
    *(uint8_t*)0x7fff001fef0d = t581;
    *(uint8_t*)0x7fff001fef0c = t582;
    *(uint8_t*)0x7fff001fef0b = t583;
    *(uint8_t*)0x7fff001fef0a = t584;
    *(uint8_t*)0x7fff001fef09 = t585;
    *(uint64_t*)0x7fff001fef08 = v10646;

    // 0x18176d084: mov qword ptr [r10 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v10683;

    // 0x18176d09c: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10716;

    // 0x18176d13d: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10893;

    // 0x18176d1d7: mov qword ptr [rbx + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v11106;

    // 0x18176d227: mov qword ptr [rbx + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x80;
    *(uint8_t*)0x7fff001fefda = 0x3b;
    *(uint8_t*)0x7fff001fefd9 = 0xa1;
    *(uint64_t*)0x7fff001fefd8 = v11205;

    // 0x18176d249: mov qword ptr [rbx + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = 0x33;
    *(uint8_t*)0x7fff001fefe6 = 0x62;
    *(uint8_t*)0x7fff001fefe5 = 0x8c;
    *(uint8_t*)0x7fff001fefe4 = 0x61;
    *(uint8_t*)0x7fff001fefe3 = 0x99;
    *(uint8_t*)0x7fff001fefe2 = 0xe;
    *(uint8_t*)0x7fff001fefe1 = 0xf6;
    *(uint64_t*)0x7fff001fefe0 = v11234;

    // 0x18176d275: mov qword ptr [rbx + 0x1a8], rdi
    *(uint8_t*)0x7fff001fefef = 0x77;
    *(uint8_t*)0x7fff001fefee = 0x28;
    *(uint8_t*)0x7fff001fefed = 0x86;
    *(uint8_t*)0x7fff001fefec = 0x34;
    *(uint8_t*)0x7fff001fefeb = 0x9;
    *(uint8_t*)0x7fff001fefea = 0xd8;
    *(uint8_t*)0x7fff001fefe9 = 0x1b;
    *(uint64_t*)0x7fff001fefe8 = v11277;

    // 0x18176d290: mov qword ptr [rbx + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0xa6;
    *(uint8_t*)0x7fff001feff6 = 0x8c;
    *(uint8_t*)0x7fff001feff5 = 0x80;
    *(uint8_t*)0x7fff001feff4 = 0x40;
    *(uint8_t*)0x7fff001feff3 = 0xbf;
    *(uint8_t*)0x7fff001feff2 = 0x10;
    *(uint8_t*)0x7fff001feff1 = 0x64;
    *(uint64_t*)0x7fff001feff0 = v11306;
```
