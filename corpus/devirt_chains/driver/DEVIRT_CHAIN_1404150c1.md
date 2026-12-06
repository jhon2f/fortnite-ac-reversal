# Devirtualized pseudocode — chain driver_1404150c1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404150c1` |
| seed | `0xceb3a73524936968` |
| insns_emulated | `4000` |
| expected_insns | `1367` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9841cc8348e8fbb8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1306 |
| raw mem_writes | 6526 |
| stmts after lifting | 2842 |
| constant-only writes before fold | 1460 |
| constant-only writes after fold  | 1460 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 847 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x1aa2a1766816370
   rcx = 0x4d
   rdx = 0x1aa2a1766816370
   r12 = 0x7fff001ff0f0
   r13 = 0x7fff001ff030
   rsp = 0x7fff001fef88
   rip = 0x9841cc8348e8fbba
```

## CSE common sub-expressions

```
    t1 = (v2903 - v2844)
    t2 = (v2907 - v2861)
    t3 = (v2923 + v2915)
    t4 = (v2861 + v2844)
    t5 = (v2952 + v2935)
    t6 = zext<?>(v3050)
    t7 = (v3282 * v2818)
    t8 = (v3288 >> 0x30)
    t9 = (v3297 * v3064)
   t10 = (v3303 >> 0x30)
   t11 = (v3323 >> 0x18)
   t12 = zext<?>(v3334)
   t13 = zext<?>(v3348)
   t14 = zext<?>(v3363)
   t15 = zext<?>(v3366)
   t16 = zext<?>(v3381)
   t17 = zext<?>(v3386)
   t18 = concat(0x0, ((v3407 == 0) ? 0x1 : 0x0))
   t19 = zext<?>(v3411)
   t20 = zext<?>(v3416)
   t21 = concat(0x0, ((v3444 == 0) ? 0x1 : 0x0))
   t22 = concat(0x0, ((v3444 == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v3450)
   t24 = zext<?>(v3458)
   t25 = (v3466 >> 0x18)
   t26 = zext<?>(v3475)
   t27 = zext<?>(v3478)
   t28 = zext<?>(v3486)
   t29 = zext<?>(v3489)
   t30 = zext<?>(v3497)
   t31 = zext<?>(v3511)
   t32 = zext<?>(v3533)
   t33 = concat(0x0, (((~(v3550) & ~(v3554)) == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v3558)
   t35 = zext<?>(v3561)
   t36 = zext<?>(v3570)
   t37 = zext<?>(v3581)
   t38 = concat(0x0, (((~(v3598) & ~(v3602)) == 1) ? 0x1 : 0x0))
   t39 = concat(0x0, ((v3618 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v3622)
   t41 = zext<?>(v3630)
   t42 = zext<?>(v3638)
   t43 = zext<?>(v3647)
   t44 = zext<?>(v3656)
   t45 = (v3520 >> 0x3f)
   t46 = (v3672 >> 0x3f)
   t47 = zext<?>(v3681)
   t48 = zext<?>(v3684)
   t49 = (v3571 << 0x18)
   t50 = (v3534 | v3692)
   t51 = zext<?>(v3707)
   t52 = (v3657 << 0x30)
   t53 = (v3699 & v3717)
   t54 = (v3719 | v3710)
   t55 = zext<?>(v3733)
   t56 = zext<?>(v3741)
   t57 = concat(extract<63:8>(v3742), (extract<7:0>(v3674) ^ extract<7:0>(v3733)))
   t58 = concat(extract<63:8>(v3742), ((extract<7:0>(v3674) ^ extract<7:0>(v3733)) & extract<7:0>(v3684)))
   t59 = (v3760 ^ v3758)
   t60 = (v3762 * v3758)
   t61 = (v3773 >> 0x3c)
   t62 = (v3782 >> 0x20)
   t63 = (v3784 >> (zext<64>(extract<7:0>(v3775)) & 0x3f))
   t64 = concat(extract<63:8>(v3742), (((extract<7:0>(v3674) ^ extract<7:0>(v3733)) & extract<7:0>(v3684)) ^ extract<7:0>(v3733)))
   t65 = (v3791 ^ v3769)
   t66 = (v3805 * v3758)
   t67 = (v3818 ^ v3816)
   t68 = (v3820 * v3816)
   t69 = (v3831 >> 0x3c)
   t70 = (v3840 >> 0x20)
   t71 = (v3842 >> (zext<64>(extract<7:0>(v3833)) & 0x3f))
   t72 = (v3849 ^ v3827)
   t73 = (v3856 * v3816)
   t74 = (v3812 ^ v3863)
   t75 = (v3874 ^ v3867)
   t76 = (v3885 ^ v3883)
   t77 = (v3887 * v3883)
   t78 = (v3898 >> 0x3c)
   t79 = (v3907 >> 0x20)
   t80 = (v3909 >> (zext<64>(extract<7:0>(v3900)) & 0x3f))
   t81 = (v3916 ^ v3894)
   t82 = (v3923 * v3883)
   t83 = (v3930 ^ v3863)
   t84 = (v3941 ^ v3934)
   t85 = (v3726 ^ v3950)
   t86 = (v3952 * v3950)
   t87 = (v3963 >> 0x3c)
   t88 = (v3972 >> 0x20)
   t89 = (v3974 >> (zext<64>(extract<7:0>(v3965)) & 0x3f))
   t90 = (v3943 | v3876)
   t91 = (v3981 ^ v3959)
   t92 = (v3995 * v3950)
   t93 = (v4002 ^ v3863)
   t94 = (v4013 ^ v4006)
   t95 = (v4015 | v3988)
   t96 = concat(extract<63:8>(v3742), ~((((extract<7:0>(v3674) ^ extract<7:0>(v3733)) & extract<7:0>(v3684)) ^ extract<7:0>(v3733))))
   t97 = concat(extract<63:8>(v3988), ((v4027 == 0) ? 0x1 : 0x0))
   t98 = concat(extract<63:8>(v3988), (((v4027 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3674) ^ extract<7:0>(v3733)) & extract<7:0>(v3684)) ^ extract<7:0>(v3733)))))
   t99 = concat(extract<63:8>(v3674), (extract<7:0>(v3674) ^ (((v4027 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3674) ^ extract<7:0>(v3733)) & extract<7:0>(v3684)) ^ extract<7:0>(v3733))))))
  t100 = concat(extract<63:8>(v3674), ((extract<7:0>(v3674) ^ (((v4027 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3674) ^ extract<7:0>(v3733)) & extract<7:0>(v3684)) ^ extract<7:0>(v3733))))) & extract<7:0>(v3684)))
  t101 = concat(extract<63:8>(v3674), (((extract<7:0>(v3674) ^ (((v4027 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3674) ^ extract<7:0>(v3733)) & extract<7:0>(v3684)) ^ extract<7:0>(v3733))))) & extract<7:0>(v3684)) ^ (((v4027 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3674) ^ extract<7:0>(v3733)) & extract<7:0>(v3684)) ^ extract<7:0>(v3733))))))
  t102 = zext<?>(v4062)
  t103 = (v4065 * v4063)
  t104 = (v4172 - v4067)
  t105 = (v4067 + v4155)
  t106 = (v4346 * v4071)
  t107 = (v4339 + v4354)
  t108 = (v4360 - v4354)
  t109 = zext<?>(v5133)
  t110 = concat(v4135, v4136, v4137, v4138, v5149, v5150, v5151, v5152)
  t111 = zext<?>(v5226)
  t112 = zext<?>(v5229)
  t113 = (v5237 >> 0x18)
  t114 = concat(0x0, (((~(v5268) & ~(v5272)) == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v5276)
  t116 = zext<?>(v5287)
  t117 = zext<?>(v5296)
  t118 = (v5288 << 0x18)
  t119 = (v5230 | v5304)
  t120 = (v5239 >> 0x30)
  t121 = zext<?>(v5325)
  t122 = concat(0x0, (((~(v5343) & ~(v5347)) == 1) ? 0x1 : 0x0))
  t123 = concat(0x0, ((v5363 == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v5367)
  t125 = zext<?>(v5375)
  t126 = zext<?>(v5383)
  t127 = (v5311 & v5392)
  t128 = (v5384 << 0x30)
  t129 = (v5394 - v5210)
  t130 = (v5408 + v5401)
  t131 = (v5418 * v5453)
  t132 = (v5455 + v5216)
  t133 = (v5445 - v5469)
  t134 = (v5481 + v5473)
  t135 = (v5469 + v5214)
  t136 = (v5660 + v5641)
  t137 = (v5662 + v5632)
  t138 = (v5622 * v5453)
  t139 = (v5216 + v5686)
  t140 = (v6167 - v5698)
  t141 = (v5698 + v5573)
  t142 = (v6193 - v5686)
  t143 = (v6823 ^ v6819)
  t144 = (v6825 * v6819)
  t145 = (v6836 >> 0x3c)
  t146 = (v6845 >> 0x20)
  t147 = (v6847 >> (zext<64>(extract<7:0>(v6838)) & 0x3f))
  t148 = (v6863 ^ v6861)
  t149 = (v6865 * v6861)
  t150 = (v6876 >> 0x3c)
  t151 = (v6885 >> 0x20)
  t152 = (v6887 >> (zext<64>(extract<7:0>(v6878)) & 0x3f))
  t153 = (v6854 ^ v6832)
  t154 = (v6901 * v6819)
  t155 = (v6894 ^ v6872)
  t156 = (v6912 * v6861)
  t157 = (v6908 ^ v6919)
  t158 = (v6930 ^ v6923)
  t159 = (v6941 ^ v6939)
  t160 = (v6943 * v6939)
  t161 = (v6954 >> 0x3c)
  t162 = (v6963 >> 0x20)
  t163 = (v6965 >> (zext<64>(extract<7:0>(v6956)) & 0x3f))
  t164 = (v6972 ^ v6950)
  t165 = (v6979 * v6939)
  t166 = (v6986 ^ v6919)
  t167 = (v6997 ^ v6990)
  t168 = (v6999 | v6932)
  t169 = concat(extract<63:8>(v7046), ((v7051 == 1) ? 0x1 : 0x0))
  t170 = (v7068 ^ v7066)
  t171 = (v7070 * v7066)
  t172 = (v7081 >> 0x3c)
  t173 = (v7090 >> 0x20)
  t174 = (v7092 >> (zext<64>(extract<7:0>(v7083)) & 0x3f))
  t175 = (v7106 + v5686)
  t176 = (v7099 ^ v7077)
  t177 = (v7127 * v7066)
  t178 = concat(extract<63:8>(v7046), (((v7051 == 1) ? 0x1 : 0x0) & 0x1))
  t179 = (v7134 ^ v6919)
  t180 = (v7154 ^ v7147)
  t181 = concat(0x0, ((v7161 == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v7179)
  t183 = zext<?>(v7182)
  t184 = (v7205 ^ v7203)
  t185 = (v7207 * v7203)
  t186 = (v7218 >> 0x3c)
  t187 = (v7227 >> 0x20)
  t188 = (v7229 >> (zext<64>(extract<7:0>(v7220)) & 0x3f))
  t189 = (v7236 ^ v7214)
  t190 = (v7243 * v7203)
  t191 = (v7250 ^ v6919)
  t192 = (v7280 - v7272)
  t193 = (v7290 + v7282)
  t194 = (v7292 * v7190)
  t195 = (v7300 + v7272)
  t196 = (v7312 - v7304)
  t197 = concat(0x0, (0x1 & v4081))
  t198 = zext<?>(v7372)
  t199 = (v7314 * v7373)
  t200 = (v7390 - v7304)
  t201 = (v7392 - v7386)
  t202 = (v7833 - v7304)
  t203 = (v7835 - v7386)
  t204 = (v7843 - v7605)
  t205 = (v7899 + v7851)
  t206 = (v7940 - v7304)
  t207 = (v7951 - v7386)
  t208 = (v7959 - v7605)
  t209 = (v7983 + v7975)
  t210 = (v7304 + v2792)
  t211 = (v7993 + v7386)
  t212 = (v8001 + v7605)
  t213 = (v8017 + v8025)
  t214 = (v8078 - v8041)
  t215 = (v8088 | v7014)
  t216 = (v8099 - v8097)
  t217 = (v8119 - v8117)
  t218 = (v8121 * v8090)
  t219 = (v8133 | v8140)
  t220 = (v8142 * v8080)
  t221 = (v8153 - v8149)
  t222 = (v8080 - v8149)
  t223 = (v8149 + v8041)
  t224 = (v8171 + v8183)
  t225 = (v8163 - v8183)
  t226 = (v8155 - v8183)
  t227 = (v8231 + v8215)
  t228 = (v8117 + v8129)
  t229 = (v8261 - v8097)
  t230 = (v8275 + v8263)
  t231 = (v8101 - v8251)
  t232 = (v8282 - v8251)
  t233 = (v8319 - v8251)
  t234 = (v8301 * v8140)
  t235 = (v8243 + v8331)
  t236 = (v8309 - v8331)
  t237 = (v8323 - v8097)
  t238 = (v8351 - v8331)
  t239 = (v8343 + v8367)
  t240 = (v8359 - v8381)
  t241 = (v8393 + v8385)
  t242 = (v8335 + v8381)
  t243 = (v8369 - v8381)
  t244 = (v8443 + v8425)
  t245 = (v8548 - v2998)
  t246 = concat(extract<63:8>(v8550), 0x1)
  t247 = (v8629 | v7046)
  t248 = (0x11bfd + (v8638 + v8029))
  t249 = concat(0x0, ((v8636 == 0) ? 0x1 : 0x0))
  t250 = (v8701 + v8703)
  t251 = (v8726 - v2844)
  t252 = (v8745 - v8730)
  t253 = (v8761 + v8753)
  t254 = (v8773 - v8775)
  t255 = (v8799 * v5208)
  t256 = (v8801 - v8791)
  t257 = (v8815 + v8791)
  t258 = (v8827 + v7254)
  t259 = (v8829 * v8837)
  t260 = (v8843 - v8839)
  t261 = (v8845 * v8853)
  t262 = (v8870 - v8839)
  t263 = (v8872 - v8855)
  t264 = (v8888 + v8880)
  t265 = (v8927 - v8819)
  t266 = (v8933 * v8837)
  t267 = (v8955 * v8837)
  t268 = (v8929 - v8819)
  t269 = (v8978 - v8941)
  t270 = (v8986 * v8853)
  t271 = (v8945 - v8963)
  t272 = (v9006 + v8998)
  t273 = (v9008 * v8853)
  t274 = concat(extract<63:8>(v8837), 0x0)
  t275 = concat(extract<63:8>(v9047), ~(v4061))
  t276 = concat(extract<63:8>(v9047), 0x0)
  t277 = -(v8819)
  t278 = (v9105 - v8941)
  t279 = (v9113 - v8994)
  t280 = -(v9092)
  t281 = (v9135 - v8941)
  t282 = (v9143 - v8994)
  t283 = (v9151 - v9131)
  t284 = (v8998 - v9016)
  t285 = (v9194 + v9186)
  t286 = (v9186 - v9204)
  t287 = (v8904 + v9219)
  t288 = (v9284 + v2998)
  t289 = (v9311 - v3037)
  t290 = (v9326 + v9318)
  t291 = (v9386 + v9384)
  t292 = (v9390 - v9386)
  t293 = (v9418 + v9402)
  t294 = -(v9573)
  t295 = (v9573 + v9350)
  t296 = (v9575 - v9350)
  t297 = (v9601 + v9583)
  t298 = -(v9624)
  t299 = (v9624 + v8941)
  t300 = (v9626 - v8941)
  t301 = (v9634 + v8994)
  t302 = (v9642 - v8994)
  t303 = (v9650 + v9131)
  t304 = (v9658 - v9131)
  t305 = (v9698 + v9682)
  t306 = (v8839 + v2792)
  t307 = (v9721 + v8855)
  t308 = (v9737 + v9729)
  t309 = (v9776 + v9784)
  t310 = (v9806 + v8963)
  t311 = (v9814 + v9016)
  t312 = (v9822 + v9204)
  t313 = (v9838 + v9794)
  t314 = (v9854 + v9846)
  t315 = (v9856 + v8640)
  t316 = (v9928 * v10038)
  t317 = (v10044 >> 0x20)
  t318 = (v10053 >> 0x3c)
  t319 = (v10046 >> (zext<64>(extract<7:0>(v10055)) & 0x3f))
  t320 = (v10062 ^ v10040)
  t321 = (v10069 * v10038)
  t322 = (v10076 ^ v10032)
  t323 = (v10087 * v10080)
  t324 = (v10093 ^ v10032)
  t325 = (v10095 ^ v10089)
  t326 = zext<?>(v10109)
  t327 = zext<?>(v10112)
  t328 = (v10102 >> 0x7)
  t329 = (v10127 * v10080)
  t330 = (v10133 - v10129)
  t331 = extract<63:56>(v2048)
  t332 = extract<55:48>(v2048)
  t333 = extract<47:40>(v2048)
  t334 = extract<39:32>(v2048)
  t335 = extract<31:24>(v2048)
  t336 = extract<23:16>(v2048)
  t337 = extract<15:8>(v2048)
  t338 = extract<63:56>(v2050)
  t339 = extract<55:48>(v2050)
  t340 = extract<47:40>(v2050)
  t341 = extract<39:32>(v2050)
  t342 = extract<31:24>(v2050)
  t343 = extract<23:16>(v2050)
  t344 = extract<15:8>(v2050)
  t345 = extract<63:56>(v2054)
  t346 = extract<55:48>(v2054)
  t347 = extract<47:40>(v2054)
  t348 = extract<39:32>(v2054)
  t349 = extract<31:24>(v2054)
  t350 = extract<23:16>(v2054)
  t351 = extract<15:8>(v2054)
  t352 = extract<63:56>(v2058)
  t353 = extract<55:48>(v2058)
  t354 = extract<47:40>(v2058)
  t355 = extract<39:32>(v2058)
  t356 = extract<31:24>(v2058)
  t357 = extract<23:16>(v2058)
  t358 = extract<15:8>(v2058)
  t359 = extract<63:56>(v2056)
  t360 = extract<55:48>(v2056)
  t361 = extract<47:40>(v2056)
  t362 = extract<39:32>(v2056)
  t363 = extract<31:24>(v2056)
  t364 = extract<23:16>(v2056)
  t365 = extract<15:8>(v2056)
  t366 = extract<63:56>(v2051)
  t367 = extract<55:48>(v2051)
  t368 = extract<47:40>(v2051)
  t369 = extract<39:32>(v2051)
  t370 = extract<31:24>(v2051)
  t371 = extract<23:16>(v2051)
  t372 = extract<15:8>(v2051)
  t373 = extract<63:56>(v2053)
  t374 = extract<55:48>(v2053)
  t375 = extract<47:40>(v2053)
  t376 = extract<39:32>(v2053)
  t377 = extract<31:24>(v2053)
  t378 = extract<23:16>(v2053)
  t379 = extract<15:8>(v2053)
  t380 = extract<63:56>(v2055)
  t381 = extract<55:48>(v2055)
  t382 = extract<47:40>(v2055)
  t383 = extract<39:32>(v2055)
  t384 = extract<31:24>(v2055)
  t385 = extract<23:16>(v2055)
  t386 = extract<15:8>(v2055)
  t387 = extract<63:56>(v2057)
  t388 = extract<55:48>(v2057)
  t389 = extract<47:40>(v2057)
  t390 = extract<39:32>(v2057)
  t391 = extract<31:24>(v2057)
  t392 = extract<23:16>(v2057)
  t393 = extract<15:8>(v2057)
  t394 = extract<63:56>(v2403)
  t395 = extract<55:48>(v2403)
  t396 = extract<47:40>(v2403)
  t397 = extract<39:32>(v2403)
  t398 = extract<31:24>(v2403)
  t399 = extract<23:16>(v2403)
  t400 = extract<15:8>(v2403)
  t401 = extract<63:56>(v2059)
  t402 = extract<55:48>(v2059)
  t403 = extract<47:40>(v2059)
  t404 = extract<39:32>(v2059)
  t405 = extract<31:24>(v2059)
  t406 = extract<23:16>(v2059)
  t407 = extract<15:8>(v2059)
  t408 = extract<63:56>(v2049)
  t409 = extract<55:48>(v2049)
  t410 = extract<47:40>(v2049)
  t411 = extract<39:32>(v2049)
  t412 = extract<31:24>(v2049)
  t413 = extract<23:16>(v2049)
  t414 = extract<15:8>(v2049)
  t415 = extract<63:56>(v2805)
  t416 = extract<55:48>(v2805)
  t417 = extract<47:40>(v2805)
  t418 = extract<39:32>(v2805)
  t419 = extract<31:24>(v2805)
  t420 = extract<23:16>(v2805)
  t421 = extract<15:8>(v2805)
  t422 = extract<63:56>(v2818)
  t423 = extract<55:48>(v2818)
  t424 = extract<47:40>(v2818)
  t425 = extract<39:32>(v2818)
  t426 = extract<31:24>(v2818)
  t427 = extract<23:16>(v2818)
  t428 = extract<15:8>(v2818)
  t429 = extract<63:56>(v2844)
  t430 = extract<55:48>(v2844)
  t431 = extract<47:40>(v2844)
  t432 = extract<39:32>(v2844)
  t433 = extract<31:24>(v2844)
  t434 = extract<23:16>(v2844)
  t435 = extract<15:8>(v2844)
  t436 = extract<63:56>(v2998)
  t437 = extract<55:48>(v2998)
  t438 = extract<47:40>(v2998)
  t439 = extract<39:32>(v2998)
  t440 = extract<31:24>(v2998)
  t441 = extract<23:16>(v2998)
  t442 = extract<15:8>(v2998)
  t443 = extract<63:56>(v3024)
  t444 = extract<55:48>(v3024)
  t445 = extract<47:40>(v3024)
  t446 = extract<39:32>(v3024)
  t447 = extract<31:24>(v3024)
  t448 = extract<23:16>(v3024)
  t449 = extract<15:8>(v3024)
  t450 = extract<63:56>(v3037)
  t451 = extract<55:48>(v3037)
  t452 = extract<47:40>(v3037)
  t453 = extract<39:32>(v3037)
  t454 = extract<31:24>(v3037)
  t455 = extract<23:16>(v3037)
  t456 = extract<15:8>(v3037)
  t457 = extract<31:0>(v2403)
  t458 = extract<63:56>(v3051)
  t459 = extract<55:48>(v3051)
  t460 = extract<47:40>(v3051)
  t461 = extract<39:32>(v3051)
  t462 = extract<63:56>(v3064)
  t463 = extract<55:48>(v3064)
  t464 = extract<47:40>(v3064)
  t465 = extract<39:32>(v3064)
  t466 = extract<31:24>(v3064)
  t467 = extract<23:16>(v3064)
  t468 = extract<15:8>(v3064)
  t469 = extract<63:56>(v3305)
  t470 = extract<55:48>(v3305)
  t471 = extract<47:40>(v3305)
  t472 = extract<39:32>(v3305)
  t473 = extract<31:24>(v3305)
  t474 = extract<23:16>(v3305)
  t475 = extract<15:8>(v3305)
  t476 = extract<31:0>(v3325)
  t477 = extract<63:56>(v3325)
  t478 = extract<55:48>(v3325)
  t479 = extract<47:40>(v3325)
  t480 = extract<39:32>(v3325)
  t481 = extract<31:24>(v3325)
  t482 = extract<23:16>(v3325)
  t483 = extract<15:8>(v3325)
  t484 = (v3334 & 0xffffff)
  t485 = extract<31:24>(v3348)
  t486 = extract<23:16>(v3348)
  t487 = extract<15:8>(v3348)
  t488 = extract<31:0>(v3299)
  t489 = (v3363 & 0xffffff)
  t490 = extract<31:24>(v3366)
  t491 = extract<23:16>(v3366)
  t492 = extract<15:8>(v3366)
  t493 = -(v3381)
  t494 = (v3386 & 0xffffff)
  t495 = extract<31:0>((v3325 + v3409))
  t496 = -(v3411)
  t497 = (v3416 & 0xffffff)
  t498 = (extract<31:0>(v3448) & extract<31:0>(v3409))
  t499 = (v3450 | extract<31:0>(v3446))
  t500 = extract<31:0>(v3468)
  t501 = (v3475 & 0xffffff)
  t502 = extract<31:0>(v3284)
  t503 = (v3486 & 0xffffff)
  t504 = extract<63:56>(v3284)
  t505 = extract<55:48>(v3284)
  t506 = extract<47:40>(v3284)
  t507 = extract<39:32>(v3284)
  t508 = extract<31:24>(v3284)
  t509 = extract<23:16>(v3284)
  t510 = extract<15:8>(v3284)
  t511 = (v3497 - extract<31:0>(v3384))
  t512 = extract<63:56>(v3384)
  t513 = extract<55:48>(v3384)
  t514 = extract<47:40>(v3384)
  t515 = extract<39:32>(v3384)
  t516 = extract<31:24>(v3384)
  t517 = extract<23:16>(v3384)
  t518 = extract<15:8>(v3384)
  t519 = (v3511 & 0xffffff)
  t520 = (v3489 - v3533)
  t521 = extract<31:0>(v3556)
  t522 = (v3558 - v3411)
  t523 = (extract<31:0>(v3468) + v3561)
  t524 = (v3570 & 0xffffff)
  t525 = (v3478 - v3581)
  t526 = (v3561 & 0xffffff)
  t527 = (extract<31:0>(v3620) & extract<31:0>(v3556))
  t528 = (v3622 | extract<31:0>(v3604))
  t529 = (v3630 + extract<31:0>(v3290))
  t530 = (v3458 + extract<31:0>(v3305))
  t531 = (v3638 - v3647)
  t532 = extract<31:0>(v3674)
  t533 = (v3681 ^ extract<31:0>(v3665))
  t534 = extract<15:0>(v3656)
  t535 = zext<?>(v3706)
  t536 = (v3707 >> 0xf)
  t537 = (((extract<7:0>(v3674) ^ (((v4027 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3674) ^ extract<7:0>(v3733)) & extract<7:0>(v3684)) ^ extract<7:0>(v3733))))) & extract<7:0>(v3684)) ^ (((v4027 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3674) ^ extract<7:0>(v3733)) & extract<7:0>(v3684)) ^ extract<7:0>(v3733)))))
  t538 = zext<?>(v4061)
  t539 = extract<63:56>(v4063)
  t540 = extract<55:48>(v4063)
  t541 = extract<47:40>(v4063)
  t542 = extract<39:32>(v4063)
  t543 = extract<31:24>(v4062)
  t544 = extract<23:16>(v4062)
  t545 = extract<15:8>(v4062)
  t546 = extract<63:56>(v4368)
  t547 = extract<55:48>(v4368)
  t548 = extract<47:40>(v4368)
  t549 = extract<39:32>(v4368)
  t550 = extract<31:24>(v4368)
  t551 = extract<23:16>(v4368)
  t552 = extract<15:8>(v4368)
  t553 = (0xba8b8b * concat(v4078, v4079, v4080, v4081))
  t554 = extract<31:24>(v5133)
  t555 = extract<23:16>(v5133)
  t556 = extract<15:8>(v5133)
  t557 = extract<31:0>((v5208 + v5224))
  t558 = (v5226 & 0xffffff)
  t559 = (v3366 - v5229)
  t560 = (extract<31:0>(v5252) + extract<31:0>(v5274))
  t561 = (extract<31:0>(v5285) + v5276)
  t562 = (0xffffff & v5287)
  t563 = (extract<31:0>(v5318) + extract<31:0>(v3305))
  t564 = (v3348 - v5296)
  t565 = (v5276 & 0xffffff)
  t566 = (extract<31:0>(v5365) & extract<31:0>(v5274))
  t567 = (v5367 | extract<31:0>(v5349))
  t568 = (v5375 + v5325)
  t569 = extract<63:56>(v7046)
  t570 = extract<55:48>(v7046)
  t571 = extract<47:40>(v7046)
  t572 = extract<39:32>(v7046)
  t573 = extract<31:24>(v7046)
  t574 = extract<23:16>(v7046)
  t575 = extract<15:8>(v7046)
  t576 = extract<63:56>(v7108)
  t577 = extract<55:48>(v7108)
  t578 = extract<47:40>(v7108)
  t579 = extract<39:32>(v7108)
  t580 = extract<31:24>(v7108)
  t581 = extract<23:16>(v7108)
  t582 = extract<15:8>(v7108)
  t583 = extract<63:56>(v7156)
  t584 = extract<55:48>(v7156)
  t585 = extract<47:40>(v7156)
  t586 = extract<39:32>(v7156)
  t587 = extract<31:24>(v7156)
  t588 = extract<23:16>(v7156)
  t589 = extract<15:8>(v7156)
  t590 = (((v7051 == 1) ? 0x1 : 0x0) & 0x1)
  t591 = zext<?>(v7178)
  t592 = (extract<31:0>(v7176) & v7179)
  t593 = extract<63:56>(v7183)
  t594 = extract<55:48>(v7183)
  t595 = extract<47:40>(v7183)
  t596 = extract<39:32>(v7183)
  t597 = extract<31:24>(v7182)
  t598 = extract<23:16>(v7182)
  t599 = extract<15:8>(v7182)
  t600 = extract<63:56>(v7254)
  t601 = extract<55:48>(v7254)
  t602 = extract<47:40>(v7254)
  t603 = extract<39:32>(v7254)
  t604 = extract<31:24>(v7254)
  t605 = extract<23:16>(v7254)
  t606 = extract<15:8>(v7254)
  t607 = (0x1 & v4081)
  t608 = zext<?>(v7371)
  t609 = extract<63:56>(v7373)
  t610 = extract<55:48>(v7373)
  t611 = extract<47:40>(v7373)
  t612 = extract<39:32>(v7373)
  t613 = extract<31:24>(v7372)
  t614 = extract<23:16>(v7372)
  t615 = extract<15:8>(v7372)
  t616 = extract<63:56>(v8282)
  t617 = extract<55:48>(v8282)
  t618 = extract<47:40>(v8282)
  t619 = extract<39:32>(v8282)
  t620 = extract<31:24>(v8282)
  t621 = extract<23:16>(v8282)
  t622 = extract<15:8>(v8282)
  t623 = extract<63:56>(v8550)
  t624 = extract<55:48>(v8550)
  t625 = extract<47:40>(v8550)
  t626 = extract<39:32>(v8550)
  t627 = extract<31:24>(v8550)
  t628 = extract<23:16>(v8550)
  t629 = extract<15:8>(v8550)
  t630 = extract<63:56>(v8640)
  t631 = extract<55:48>(v8640)
  t632 = extract<47:40>(v8640)
  t633 = extract<39:32>(v8640)
  t634 = extract<31:24>(v8640)
  t635 = extract<23:16>(v8640)
  t636 = extract<15:8>(v8640)
  t637 = extract<63:56>(v8235)
  t638 = extract<55:48>(v8235)
  t639 = extract<47:40>(v8235)
  t640 = extract<39:32>(v8235)
  t641 = extract<31:24>(v8235)
  t642 = extract<23:16>(v8235)
  t643 = extract<15:8>(v8235)
  t644 = extract<63:56>(v8447)
  t645 = extract<55:48>(v8447)
  t646 = extract<47:40>(v8447)
  t647 = extract<39:32>(v8447)
  t648 = extract<31:24>(v8447)
  t649 = extract<23:16>(v8447)
  t650 = extract<15:8>(v8447)
  t651 = extract<63:56>(v8705)
  t652 = extract<55:48>(v8705)
  t653 = extract<47:40>(v8705)
  t654 = extract<39:32>(v8705)
  t655 = extract<31:24>(v8705)
  t656 = extract<23:16>(v8705)
  t657 = extract<15:8>(v8705)
  t658 = extract<63:56>(v8730)
  t659 = extract<55:48>(v8730)
  t660 = extract<47:40>(v8730)
  t661 = extract<39:32>(v8730)
  t662 = extract<31:24>(v8730)
  t663 = extract<23:16>(v8730)
  t664 = extract<15:8>(v8730)
  t665 = extract<63:56>(v8855)
  t666 = extract<55:48>(v8855)
  t667 = extract<47:40>(v8855)
  t668 = extract<39:32>(v8855)
  t669 = extract<31:24>(v8855)
  t670 = extract<23:16>(v8855)
  t671 = extract<15:8>(v8855)
  t672 = extract<63:56>(v8963)
  t673 = extract<55:48>(v8963)
  t674 = extract<47:40>(v8963)
  t675 = extract<39:32>(v8963)
  t676 = extract<31:24>(v8963)
  t677 = extract<23:16>(v8963)
  t678 = extract<15:8>(v8963)
  t679 = extract<63:56>(v9016)
  t680 = extract<55:48>(v9016)
  t681 = extract<47:40>(v9016)
  t682 = extract<39:32>(v9016)
  t683 = extract<31:24>(v9016)
  t684 = extract<23:16>(v9016)
  t685 = extract<15:8>(v9016)
  t686 = extract<63:56>(v8819)
  t687 = extract<55:48>(v8819)
  t688 = extract<47:40>(v8819)
  t689 = extract<39:32>(v8819)
  t690 = extract<31:24>(v8819)
  t691 = extract<23:16>(v8819)
  t692 = extract<15:8>(v8819)
  t693 = extract<63:56>(v9204)
  t694 = extract<55:48>(v9204)
  t695 = extract<47:40>(v9204)
  t696 = extract<39:32>(v9204)
  t697 = extract<31:24>(v9204)
  t698 = extract<23:16>(v9204)
  t699 = extract<15:8>(v9204)
  t700 = extract<63:56>(v9288)
  t701 = extract<55:48>(v9288)
  t702 = extract<47:40>(v9288)
  t703 = extract<39:32>(v9288)
  t704 = extract<31:24>(v9288)
  t705 = extract<23:16>(v9288)
  t706 = extract<15:8>(v9288)
  t707 = extract<63:56>(v9422)
  t708 = extract<55:48>(v9422)
  t709 = extract<47:40>(v9422)
  t710 = extract<39:32>(v9422)
  t711 = extract<31:24>(v9422)
  t712 = extract<23:16>(v9422)
  t713 = extract<15:8>(v9422)
  t714 = extract<63:56>(v9605)
  t715 = extract<55:48>(v9605)
  t716 = extract<47:40>(v9605)
  t717 = extract<39:32>(v9605)
  t718 = extract<31:24>(v9605)
  t719 = extract<23:16>(v9605)
  t720 = extract<15:8>(v9605)
  t721 = extract<63:56>(v9702)
  t722 = extract<55:48>(v9702)
  t723 = extract<47:40>(v9702)
  t724 = extract<39:32>(v9702)
  t725 = extract<31:24>(v9702)
  t726 = extract<23:16>(v9702)
  t727 = extract<15:8>(v9702)
  t728 = extract<63:56>(v9747)
  t729 = extract<55:48>(v9747)
  t730 = extract<47:40>(v9747)
  t731 = extract<39:32>(v9747)
  t732 = extract<31:24>(v9747)
  t733 = extract<23:16>(v9747)
  t734 = extract<15:8>(v9747)
  t735 = extract<63:56>(v9910)
  t736 = extract<55:48>(v9910)
  t737 = extract<47:40>(v9910)
  t738 = extract<39:32>(v9910)
  t739 = extract<31:24>(v9910)
  t740 = extract<23:16>(v9910)
  t741 = extract<15:8>(v9910)
  t742 = extract<63:56>(v9918)
  t743 = extract<55:48>(v9918)
  t744 = extract<47:40>(v9918)
  t745 = extract<39:32>(v9918)
  t746 = extract<31:24>(v9918)
  t747 = extract<23:16>(v9918)
  t748 = extract<15:8>(v9918)
  t749 = extract<63:56>(v9950)
  t750 = extract<55:48>(v9950)
  t751 = extract<47:40>(v9950)
  t752 = extract<39:32>(v9950)
  t753 = extract<31:24>(v9950)
  t754 = extract<23:16>(v9950)
  t755 = extract<15:8>(v9950)
  t756 = extract<63:56>(v9948)
  t757 = extract<55:48>(v9948)
  t758 = extract<47:40>(v9948)
  t759 = extract<39:32>(v9948)
  t760 = extract<31:24>(v9948)
  t761 = extract<23:16>(v9948)
  t762 = extract<15:8>(v9948)
  t763 = extract<31:0>(v10102)
  t764 = (v10109 & 0x7f)
  t765 = extract<31:24>(v9954)
  t766 = extract<23:16>(v9954)
  t767 = extract<15:8>(v9954)
  t768 = extract<31:0>(v9954)
  t769 = extract<7:0>(v10120)
  t770 = (0x2 * extract<7:0>(v10120))
  t771 = (0x3 * extract<7:0>(v10120))
  t772 = (0x4 * extract<7:0>(v10120))
  t773 = (0x5 * extract<7:0>(v10120))
  t774 = (0x6 * extract<7:0>(v10120))
  t775 = (0x7 * extract<7:0>(v10120))
  t776 = (0x8 * extract<7:0>(v10120))
  t777 = (0x9 * extract<7:0>(v10120))
  t778 = (0xa * extract<7:0>(v10120))
  t779 = (0xb * extract<7:0>(v10120))
  t780 = (0xc * extract<7:0>(v10120))
  t781 = (0xd * extract<7:0>(v10120))
  t782 = (0xe * extract<7:0>(v10120))
  t783 = (0xf * extract<7:0>(v10120))
  t784 = (0x10 * extract<7:0>(v10120))
  t785 = (0x11 * extract<7:0>(v10120))
  t786 = (0x12 * extract<7:0>(v10120))
  t787 = (0x13 * extract<7:0>(v10120))
  t788 = (0x14 * extract<7:0>(v10120))
  t789 = (0x15 * extract<7:0>(v10120))
  t790 = (0x16 * extract<7:0>(v10120))
  t791 = (0x17 * extract<7:0>(v10120))
  t792 = (0x18 * extract<7:0>(v10120))
  t793 = (0x19 * extract<7:0>(v10120))
  t794 = (0x1a * extract<7:0>(v10120))
  t795 = (0x1b * extract<7:0>(v10120))
  t796 = (0x1c * extract<7:0>(v10120))
  t797 = (0x1d * extract<7:0>(v10120))
  t798 = (0x1e * extract<7:0>(v10120))
  t799 = (0x1f * extract<7:0>(v10120))
  t800 = (0x20 * extract<7:0>(v10120))
  t801 = (0x21 * extract<7:0>(v10120))
  t802 = (0x22 * extract<7:0>(v10120))
  t803 = (0x23 * extract<7:0>(v10120))
  t804 = (0x24 * extract<7:0>(v10120))
  t805 = (0x25 * extract<7:0>(v10120))
  t806 = (0x26 * extract<7:0>(v10120))
  t807 = (0x27 * extract<7:0>(v10120))
  t808 = (0x28 * extract<7:0>(v10120))
  t809 = (0x29 * extract<7:0>(v10120))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1415e4519: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c99e14: mov rbp, rsp
    rbp = v2770;

    // 0x141c99e1e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141c99e29: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141c99e32: mov r9, qword ptr [r12 + 0x30]
    r9 = v2050;

    // 0x141c99e47: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x141c99e56: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141c99e99: mov rcx, rdx
    rcx = v2901;

    // 0x141c99e9c: mov r10, rdx
    r10 = v2901;

    // 0x141c99e9f: sub rcx, rsi
    rcx = t1;

    // 0x141c99ea2: sub rcx, rax
    rcx = t2;

    // 0x141c99eaf: add rdx, rcx
    rdx = t3;

    // 0x141c99eb2: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141c99eba: imul rdx, rdi
    rdx = v2925;

    // 0x141c99ebe: mov r11, rdi
    r11 = v2899;

    // 0x141c99ec5: add rax, rsi
    rax = t4;

    // 0x141c99ec8: add rax, rdx
    rax = t5;

    // 0x141c99ed9: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141c99ee8: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141c99ef7: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141c99f06: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141c99f15: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141c99f24: mov edx, dword ptr [r12 + 0x150]
    rdx = t6;

    // 0x141c99f33: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141c99f5d: mov rax, r10
    rax = v2905;

    // 0x141c99f77: imul rcx, r11
    rcx = v3124;

    // 0x141c99fea: imul r10, r9
    r10 = t7;

    // 0x141c99fee: mov rax, r10
    rax = v3284;

    // 0x141c99ff1: shr rax, 0x30
    rax = t8;

    // 0x141c99fff: imul rdx, rdi
    rdx = t9;

    // 0x141c9a003: mov r12, rdx
    r12 = v3299;

    // 0x141c9a006: shr r12, 0x30
    r12 = t10;

    // 0x141c9a00e: mov rsi, rdx
    rsi = v3299;

    // 0x141c9a011: shr rsi, 0x18
    rsi = t11;

    // 0x141c9a01b: mov ecx, esi
    rcx = t12;

    // 0x141c9a021: and ecx, r15d
    rcx = t13;

    // 0x141c9a027: mov ecx, edx
    rcx = t14;

    // 0x141c9a029: and ecx, r15d
    rcx = t15;

    // 0x141c9a02f: mov ecx, edx
    rcx = t16;

    // 0x141c9a031: mov r11, rdx
    r11 = v3299;

    // 0x141c9a034: neg ecx
    rcx = t17;

    // 0x141c9a03e: setne dil
    rdi = t18;

    // 0x141c9a042: lea edx, [rsi + rdi]
    rdx = t19;

    // 0x141c9a045: mov ecx, edx
    rcx = t19;

    // 0x141c9a047: neg ecx
    rcx = t20;

    // 0x141c9a053: setne bl
    rbx = t21;

    // 0x141c9a056: sete sil
    rsi = t22;

    // 0x141c9a05a: and esi, edi
    rsi = t23;

    // 0x141c9a05c: or esi, ebx
    rsi = t24;

    // 0x141c9a05e: mov rcx, r10
    rcx = v3284;

    // 0x141c9a061: shr rcx, 0x18
    rcx = t25;

    // 0x141c9a065: mov ebx, ecx
    rbx = t26;

    // 0x141c9a067: and ebx, r15d
    rbx = t27;

    // 0x141c9a06a: mov r8d, r10d
    r8 = t28;

    // 0x141c9a06d: and r8d, r15d
    r8 = t29;

    // 0x141c9a070: mov r9d, r10d
    r9 = t30;

    // 0x141c9a07a: sub r9d, r11d
    r9 = t31;

    // 0x141c9a07d: mov rdi, r11
    rdi = v3384;

    // 0x141c9a084: and r9d, r15d
    r9 = t32;

    // 0x141c9a08d: seta r11b
    r11 = t33;

    // 0x141c9a091: mov r8d, r11d
    r8 = t34;

    // 0x141c9a094: sub r8d, edx
    r8 = t35;

    // 0x141c9a097: add ecx, r8d
    rcx = t36;

    // 0x141c9a09a: mov edx, ecx
    rdx = t36;

    // 0x141c9a09c: and edx, r15d
    rdx = t37;

    // 0x141c9a0a4: seta r15b
    r15 = t38;

    // 0x141c9a0b1: sete bl
    rbx = t39;

    // 0x141c9a0b4: and ebx, r11d
    rbx = t40;

    // 0x141c9a0b7: or ebx, r15d
    rbx = t41;

    // 0x141c9a0ba: add ebx, eax
    rbx = t42;

    // 0x141c9a0bc: add esi, r12d
    rsi = t43;

    // 0x141c9a0bf: sub ebx, esi
    rbx = t44;

    // 0x141c9a0c1: shr rdi, 0x3f
    rdi = t45;

    // 0x141c9a0c5: mov rsi, r10
    rsi = v3284;

    // 0x141c9a0c8: shr rsi, 0x3f
    rsi = t46;

    // 0x141c9a0cc: mov r8d, esi
    r8 = t47;

    // 0x141c9a0cf: xor r8d, edi
    r8 = t48;

    // 0x141c9a0d2: shl rcx, 0x18
    rcx = t49;

    // 0x141c9a0d6: or r9, rcx
    r9 = t50;

    // 0x141c9a0d9: movzx edx, bx
    rdx = t51;

    // 0x141c9a0dc: shl rbx, 0x30
    rbx = t52;

    // 0x141c9a0ea: and r9, r10
    r9 = t53;

    // 0x141c9a0ed: or r9, rbx
    r9 = t54;

    // 0x141c9a0f0: shr edx, 0xf
    rdx = t55;

    // 0x141c9a0f3: mov ebx, esi
    rbx = t56;

    // 0x141c9a0f5: xor bl, dl
    rbx = t57;

    // 0x141c9a0f7: and bl, r8b
    rbx = t58;

    // 0x141c9a104: mov r15, r9
    r15 = v3726;

    // 0x141c9a107: xor r15, r11
    r15 = t59;

    // 0x141c9a10a: imul r15, r11
    r15 = t60;

    // 0x141c9a10e: mov rcx, r15
    rcx = v3769;

    // 0x141c9a111: shr rcx, 0x3c
    rcx = t61;

    // 0x141c9a115: mov rax, r15
    rax = v3769;

    // 0x141c9a118: shr rax, 0x20
    rax = t62;

    // 0x141c9a11c: shr rax, cl
    rax = t63;

    // 0x141c9a11f: xor bl, dl
    rbx = t64;

    // 0x141c9a121: xor rax, r15
    rax = t65;

    // 0x141c9a124: imul rax, r11
    rax = t66;

    // 0x141c9a132: mov r15, r9
    r15 = v3726;

    // 0x141c9a135: xor r15, r11
    r15 = t67;

    // 0x141c9a138: imul r15, r11
    r15 = t68;

    // 0x141c9a13c: mov rcx, r15
    rcx = v3827;

    // 0x141c9a13f: shr rcx, 0x3c
    rcx = t69;

    // 0x141c9a143: mov rdx, r15
    rdx = v3827;

    // 0x141c9a146: shr rdx, 0x20
    rdx = t70;

    // 0x141c9a14a: shr rdx, cl
    rdx = t71;

    // 0x141c9a14d: xor rdx, r15
    rdx = t72;

    // 0x141c9a150: imul rdx, r11
    rdx = t73;

    // 0x141c9a154: xor rax, rdx
    rax = t74;

    // 0x141c9a161: xor r11, rax
    r11 = t75;

    // 0x141c9a16e: mov rdi, r9
    rdi = v3726;

    // 0x141c9a171: xor rdi, rax
    rdi = t76;

    // 0x141c9a174: imul rdi, rax
    rdi = t77;

    // 0x141c9a178: mov rcx, rdi
    rcx = v3894;

    // 0x141c9a17b: shr rcx, 0x3c
    rcx = t78;

    // 0x141c9a17f: mov r15, rdi
    r15 = v3894;

    // 0x141c9a182: shr r15, 0x20
    r15 = t79;

    // 0x141c9a186: shr r15, cl
    r15 = t80;

    // 0x141c9a189: xor r15, rdi
    r15 = t81;

    // 0x141c9a18c: imul r15, rax
    r15 = t82;

    // 0x141c9a190: xor r15, rdx
    r15 = t83;

    // 0x141c9a19d: xor rax, r15
    rax = t84;

    // 0x141c9a1aa: xor r9, rdi
    r9 = t85;

    // 0x141c9a1ad: imul r9, rdi
    r9 = t86;

    // 0x141c9a1b1: mov rcx, r9
    rcx = v3959;

    // 0x141c9a1b4: shr rcx, 0x3c
    rcx = t87;

    // 0x141c9a1b8: mov r15, r9
    r15 = v3959;

    // 0x141c9a1bb: shr r15, 0x20
    r15 = t88;

    // 0x141c9a1bf: shr r15, cl
    r15 = t89;

    // 0x141c9a1c2: or rax, r11
    rax = t90;

    // 0x141c9a1c5: xor r15, r9
    r15 = t91;

    // 0x141c9a1c8: imul r15, rdi
    r15 = t92;

    // 0x141c9a1cc: xor r15, rdx
    r15 = t93;

    // 0x141c9a1d9: xor rcx, r15
    rcx = t94;

    // 0x141c9a1dc: or rcx, rax
    rcx = t95;

    // 0x141c9a1df: not bl
    rbx = t96;

    // 0x141c9a1e1: setne al
    rax = t97;

    // 0x141c9a1e4: and al, bl
    rax = t98;

    // 0x141c9a1e6: xor sil, al
    rsi = t99;

    // 0x141c9a1e9: and sil, r8b
    rsi = t100;

    // 0x141c9a1ec: xor sil, al
    rsi = t101;

    // 0x141c9a1ef: movzx eax, sil
    rax = t102;

    // 0x141c9a1f3: mov r11, qword ptr [rbp - 0x38]
    r11 = v3263;

    // 0x141c9a1f7: imul r11, rax
    r11 = t103;

    // 0x141c9a1fb: mov r15, rax
    r15 = v4063;

    // 0x141c9a20c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2857;

    // 0x141c9a237: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3193;

    // 0x141c9a25d: sub r14, r11
    r14 = t104;

    // 0x141c9a263: imul r14, rax
    r14 = v4180;

    // 0x141c9a267: mov r9, rax
    r9 = v4188;

    // 0x141c9a26e: add r11, rcx
    r11 = t105;

    // 0x141c9a271: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3011;

    // 0x141c9a286: mov rsi, rdi
    rsi = v4215;

    // 0x141c9a289: mov r8, rdi
    r8 = v4215;

    // 0x141c9a29f: or rax, rsi
    rax = v4230;

    // 0x141c9a2a4: mov rsi, r8
    rsi = v4239;

    // 0x141c9a2bf: or rax, rdx
    rax = v4332;

    // 0x141c9a2c5: imul rcx, r15
    rcx = t106;

    // 0x141c9a2d3: add rax, rcx
    rax = t107;

    // 0x141c9a2da: sub r15, rcx
    r15 = t108;

    // 0x141c9a2dd: imul r15, r9
    r15 = v4387;

    // 0x141c9a4af: imul eax, dword ptr [rbp - 0x68]
    rax = t109;

    // 0x141c9a4b3: add eax, r12d
    rax = t109;

    // 0x141c9a4b6: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4368;

    // 0x141c9a4c8: mov r11, qword ptr [rbp - 0x70]
    r11 = v2857;

    // 0x141c9a4cf: mov r8, qword ptr [rbp - 0x18]
    r8 = v3095;

    // 0x141c9a4e3: imul rdi, qword ptr [rbp - 0x20]
    rdi = v5178;

    // 0x141c9a4f9: mov rax, qword ptr [rdi + rax]
    rax = t110;

    // 0x141c9a504: mov r12, r15
    r12 = v5210;

    // 0x141c9a511: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3384;

    // 0x141c9a515: lea r9d, [rax + rdi]
    r9 = t111;

    // 0x141c9a519: and r9d, r13d
    r9 = t112;

    // 0x141c9a51c: mov rdi, rax
    rdi = v5208;

    // 0x141c9a51f: mov r8, rax
    r8 = v5208;

    // 0x141c9a529: shr rdi, 0x18
    rdi = t113;

    // 0x141c9a533: seta al
    rax = t114;

    // 0x141c9a536: add edi, eax
    rdi = t115;

    // 0x141c9a538: mov r10, qword ptr [rbp - 0x50]
    r10 = v3325;

    // 0x141c9a53c: add r10d, edi
    r10 = t116;

    // 0x141c9a53f: and r13d, r10d
    r13 = t117;

    // 0x141c9a542: shl r10, 0x18
    r10 = t118;

    // 0x141c9a546: or r9, r10
    r9 = t119;

    // 0x141c9a549: shr r8, 0x30
    r8 = t120;

    // 0x141c9a54d: add r8d, dword ptr [rbp - 0x48]
    r8 = t121;

    // 0x141c9a557: seta bl
    rbx = t122;

    // 0x141c9a563: sete r10b
    r10 = t123;

    // 0x141c9a567: and r10d, eax
    r10 = t124;

    // 0x141c9a56a: or r10d, ebx
    r10 = t125;

    // 0x141c9a56d: add r10d, r8d
    r10 = t126;

    // 0x141c9a57a: and r9, rax
    r9 = t127;

    // 0x141c9a57d: shl r10, 0x30
    r10 = t128;

    // 0x141c9a581: sub r9, r15
    r9 = t129;

    // 0x141c9a584: mov r13, r15
    r13 = v5210;

    // 0x141c9a587: add r9, r10
    r9 = t130;

    // 0x141c9a597: mov r8, qword ptr [rbp - 0x80]
    r8 = v2831;

    // 0x141c9a5a1: mov r10, qword ptr [rbp - 0x68]
    r10 = v4063;

    // 0x141c9a5a5: imul r9, r10
    r9 = t131;

    // 0x141c9a5a9: add r9, r12
    r9 = t132;

    // 0x141c9a5ac: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2899;

    // 0x141c9a5b0: imul r9, rbx
    r9 = v5459;

    // 0x141c9a5b4: sub r8, r9
    r8 = t133;

    // 0x141c9a5c1: add rdi, r8
    rdi = t134;

    // 0x141c9a5df: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4117;

    // 0x141c9a5e7: mov r15, r14
    r15 = v5214;

    // 0x141c9a5ea: add r9, r14
    r9 = t135;

    // 0x141c9a5ed: imul rdi, rcx
    rdi = v5483;

    // 0x141c9a5f1: mov r14, rcx
    r14 = v5559;

    // 0x141c9a605: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2933;

    // 0x141c9a63a: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2844;

    // 0x141c9a641: add rcx, rdx
    rcx = t136;

    // 0x141c9a644: add rcx, rax
    rcx = t137;

    // 0x141c9a647: imul rcx, r14
    rcx = v5670;

    // 0x141c9a64b: mov rdx, r14
    rdx = v5587;

    // 0x141c9a652: imul r13, r10
    r13 = t138;

    // 0x141c9a656: add r12, r13
    r12 = t139;

    // 0x141c9a659: imul r12, rbx
    r12 = v5690;

    // 0x141c9a666: mov rsi, rdi
    rsi = v5684;

    // 0x141c9a669: mov r9, rdi
    r9 = v5684;

    // 0x141c9a67b: mov r8, rsi
    r8 = v5739;

    // 0x141c9a682: or rcx, r8
    rcx = v5704;

    // 0x141c9a685: mov r8, r9
    r8 = v5713;

    // 0x141c9a688: mov r14, r9
    r14 = v5713;

    // 0x141c9a6b3: or r8, r9
    r8 = v5807;

    // 0x141c9a6c0: mov rsi, r14
    rsi = v5765;

    // 0x141c9a6c3: xor rsi, r9
    rsi = v5828;

    // 0x141c9a6ca: mov rcx, rsi
    rcx = v5839;

    // 0x141c9a6d1: mov rdi, rsi
    rdi = v5839;

    // 0x141c9a6e8: mov rbx, r14
    rbx = v5765;

    // 0x141c9a6eb: xor rbx, r11
    rbx = v5875;

    // 0x141c9a6f2: mov rcx, rbx
    rcx = v5886;

    // 0x141c9a6f9: mov rsi, rbx
    rsi = v5886;

    // 0x141c9a71b: mov r11, r14
    r11 = v5765;

    // 0x141c9a722: xor r11, r9
    r11 = v5937;

    // 0x141c9a729: mov rcx, r11
    rcx = v5959;

    // 0x141c9a730: mov rbx, r11
    rbx = v5959;

    // 0x141c9a765: mov rdi, r8
    rdi = v5821;

    // 0x141c9a76d: or r9, rcx
    r9 = v5990;

    // 0x141c9a77d: mov r11, r14
    r11 = v5765;

    // 0x141c9a780: xor r11, r9
    r11 = v6061;

    // 0x141c9a787: mov rcx, r11
    rcx = v6072;

    // 0x141c9a78e: mov r14, r11
    r14 = v6072;

    // 0x141c9a7c7: mov rcx, rsi
    rcx = v6151;

    // 0x141c9a7cd: imul rcx, r9
    rcx = v6155;

    // 0x141c9a7d4: sub rcx, r12
    rcx = t140;

    // 0x141c9a7d7: lea rdi, [r12 + r15]
    rdi = t141;

    // 0x141c9a7db: mov r12, rdx
    r12 = v5682;

    // 0x141c9a7de: imul rcx, rdx
    rcx = v6175;

    // 0x141c9a7e9: sub r15, r13
    r15 = t142;

    // 0x141c9a7ec: imul r15, qword ptr [rbp - 0x20]
    r15 = v6201;

    // 0x141c9a83e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5641;

    // 0x141c9a853: mov r10, qword ptr [rbp - 0x70]
    r10 = v2857;

    // 0x141c9a864: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3011;

    // 0x141c9a86b: mov r11, rsi
    r11 = v6382;

    // 0x141c9a86e: xor r11, r9
    r11 = v6380;

    // 0x141c9a875: mov rcx, r11
    rcx = v6393;

    // 0x141c9a87c: mov rdi, r11
    rdi = v6393;

    // 0x141c9a8b2: mov r9, rsi
    r9 = v6382;

    // 0x141c9a8b5: xor r9, rax
    r9 = v6462;

    // 0x141c9a8bc: mov rcx, r9
    rcx = v6473;

    // 0x141c9a8c3: mov r11, r9
    r11 = v6473;

    // 0x141c9a8e1: mov r14, rsi
    r14 = v6382;

    // 0x141c9a8e4: xor r14, rbx
    r14 = v6520;

    // 0x141c9a8eb: mov rcx, r14
    rcx = v6531;

    // 0x141c9a8f2: mov r9, r14
    r9 = v6531;

    // 0x141c9a91d: mov rbx, rsi
    rbx = v6382;

    // 0x141c9a920: xor rbx, r11
    rbx = v6588;

    // 0x141c9a927: mov rcx, rbx
    rcx = v6599;

    // 0x141c9a92e: mov r14, rbx
    r14 = v6599;

    // 0x141c9a935: shr r14, cl
    r14 = v6614;

    // 0x141c9a96a: imul rdx, r12
    rdx = v6361;

    // 0x141c9a984: mov r11, rsi
    r11 = v6382;

    // 0x141c9a987: xor r11, r9
    r11 = v6717;

    // 0x141c9a98e: mov rcx, r11
    rcx = v6728;

    // 0x141c9a995: mov r14, r11
    r14 = v6728;

    // 0x141c9a9c7: mov rdx, rax
    rdx = v6799;

    // 0x141c9a9d8: mov rax, qword ptr [rbp - 0x60]
    rax = v3384;

    // 0x141c9a9dc: mov rbx, rax
    rbx = v6821;

    // 0x141c9a9df: xor rbx, r11
    rbx = t143;

    // 0x141c9a9e2: imul rbx, r11
    rbx = t144;

    // 0x141c9a9e6: mov rcx, rbx
    rcx = v6832;

    // 0x141c9a9e9: shr rcx, 0x3c
    rcx = t145;

    // 0x141c9a9ed: mov r9, rbx
    r9 = v6832;

    // 0x141c9a9f0: shr r9, 0x20
    r9 = t146;

    // 0x141c9a9f4: shr r9, cl
    r9 = t147;

    // 0x141c9aa01: mov r12, rax
    r12 = v6821;

    // 0x141c9aa04: xor r12, r14
    r12 = t148;

    // 0x141c9aa07: imul r12, r14
    r12 = t149;

    // 0x141c9aa0b: mov rcx, r12
    rcx = v6872;

    // 0x141c9aa0e: shr rcx, 0x3c
    rcx = t150;

    // 0x141c9aa12: mov rdi, r12
    rdi = v6872;

    // 0x141c9aa15: shr rdi, 0x20
    rdi = t151;

    // 0x141c9aa19: shr rdi, cl
    rdi = t152;

    // 0x141c9aa1c: xor r9, rbx
    r9 = t153;

    // 0x141c9aa1f: imul r9, r11
    r9 = t154;

    // 0x141c9aa23: xor rdi, r12
    rdi = t155;

    // 0x141c9aa26: imul rdi, r14
    rdi = t156;

    // 0x141c9aa2a: xor r9, rdi
    r9 = t157;

    // 0x141c9aa37: xor r11, r9
    r11 = t158;

    // 0x141c9aa44: mov rbx, rax
    rbx = v6821;

    // 0x141c9aa47: xor rbx, r9
    rbx = t159;

    // 0x141c9aa4a: imul rbx, r9
    rbx = t160;

    // 0x141c9aa4e: mov rcx, rbx
    rcx = v6950;

    // 0x141c9aa51: shr rcx, 0x3c
    rcx = t161;

    // 0x141c9aa55: mov r14, rbx
    r14 = v6950;

    // 0x141c9aa58: shr r14, 0x20
    r14 = t162;

    // 0x141c9aa5c: shr r14, cl
    r14 = t163;

    // 0x141c9aa5f: xor r14, rbx
    r14 = t164;

    // 0x141c9aa62: imul r14, r9
    r14 = t165;

    // 0x141c9aa66: xor r14, rdi
    r14 = t166;

    // 0x141c9aa73: xor rbx, r14
    rbx = t167;

    // 0x141c9aa7d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2899;

    // 0x141c9aa91: sub r9, r8
    r9 = v7032;

    // 0x141c9aa94: imul r9, rcx
    r9 = v7034;

    // 0x141c9aa98: or rbx, r11
    rbx = t168;

    // 0x141c9aaa2: sete bl
    rbx = t169;

    // 0x141c9aaaf: mov r14, rax
    r14 = v6821;

    // 0x141c9aab2: xor r14, r11
    r14 = t170;

    // 0x141c9aab5: imul r14, r11
    r14 = t171;

    // 0x141c9aab9: mov rcx, r14
    rcx = v7077;

    // 0x141c9aabc: shr rcx, 0x3c
    rcx = t172;

    // 0x141c9aac0: mov r12, r14
    r12 = v7077;

    // 0x141c9aac3: shr r12, 0x20
    r12 = t173;

    // 0x141c9aac7: shr r12, cl
    r12 = t174;

    // 0x141c9aad1: add rcx, r13
    rcx = t175;

    // 0x141c9aadb: xor r12, r14
    r12 = t176;

    // 0x141c9aade: imul r12, r11
    r12 = t177;

    // 0x141c9aae2: and bl, sil
    rbx = t178;

    // 0x141c9aae5: mov r11, rsi
    r11 = v7012;

    // 0x141c9aae8: xor r12, rdi
    r12 = t179;

    // 0x141c9aaf5: xor rcx, r12
    rcx = t180;

    // 0x141c9ab04: sete dl
    rdx = t181;

    // 0x141c9ab07: movzx ecx, bl
    rcx = t182;

    // 0x141c9ab0a: and edx, ecx
    rdx = t183;

    // 0x141c9ab0c: mov rbx, rdx
    rbx = v7183;

    // 0x141c9ab1d: mov rsi, rax
    rsi = v6821;

    // 0x141c9ab20: xor rsi, rdx
    rsi = t184;

    // 0x141c9ab23: imul rsi, rdx
    rsi = t185;

    // 0x141c9ab27: mov rcx, rsi
    rcx = v7214;

    // 0x141c9ab2a: shr rcx, 0x3c
    rcx = t186;

    // 0x141c9ab2e: mov rax, rsi
    rax = v7214;

    // 0x141c9ab31: shr rax, 0x20
    rax = t187;

    // 0x141c9ab35: shr rax, cl
    rax = t188;

    // 0x141c9ab38: xor rax, rsi
    rax = t189;

    // 0x141c9ab3b: imul rax, rdx
    rax = t190;

    // 0x141c9ab3f: xor rax, rdi
    rax = t191;

    // 0x141c9ab49: add r9, r8
    r9 = v7042;

    // 0x141c9ab4c: mov rcx, rax
    rcx = v7254;

    // 0x141c9ab4f: sub rcx, r9
    rcx = t192;

    // 0x141c9ab5c: add r10, rcx
    r10 = t193;

    // 0x141c9ab5f: imul r10, rbx
    r10 = t194;

    // 0x141c9ab63: add r10, r9
    r10 = t195;

    // 0x141c9ab70: sub rsi, r10
    rsi = t196;

    // 0x141c9ab73: and r11b, byte ptr [rbp - 0x68]
    r11 = t197;

    // 0x141c9ab81: mov rax, qword ptr [rbp - 0x40]
    rax = v5765;

    // 0x141c9ab85: mov rbx, rax
    rbx = v7331;

    // 0x141c9ab88: xor rbx, rdi
    rbx = v7329;

    // 0x141c9ab8f: mov rcx, rbx
    rcx = v7342;

    // 0x141c9ab96: mov r9, rbx
    r9 = v7342;

    // 0x141c9aba0: movzx ecx, r11b
    rcx = t198;

    // 0x141c9aba8: imul rsi, rcx
    rsi = t199;

    // 0x141c9abb6: sub r13, r10
    r13 = t200;

    // 0x141c9abb9: sub r13, rsi
    r13 = t201;

    // 0x141c9abcd: mov r14, rax
    r14 = v7331;

    // 0x141c9abd0: mov r12, rax
    r12 = v7331;

    // 0x141c9abd3: xor r14, rbx
    r14 = v7419;

    // 0x141c9abda: mov rcx, r14
    rcx = v7432;

    // 0x141c9abe1: mov rdi, r14
    rdi = v7432;

    // 0x141c9ac02: mov rdx, rax
    rdx = v7481;

    // 0x141c9ac16: mov rbx, r12
    rbx = v7423;

    // 0x141c9ac19: xor rbx, r9
    rbx = v7501;

    // 0x141c9ac20: mov rcx, rbx
    rcx = v7512;

    // 0x141c9ac27: mov r14, rbx
    r14 = v7512;

    // 0x141c9ac4f: mov r11, qword ptr [rbp - 0x70]
    r11 = v2857;

    // 0x141c9ac56: mov r8, qword ptr [rbp - 0x38]
    r8 = v4117;

    // 0x141c9ac67: imul r13, rax
    r13 = v7400;

    // 0x141c9ac6b: mov rcx, rdx
    rcx = v7488;

    // 0x141c9ac7e: mov rdx, r12
    rdx = v7423;

    // 0x141c9ac81: xor rdx, r14
    rdx = v7620;

    // 0x141c9ac88: mov rcx, rdx
    rcx = v7631;

    // 0x141c9ac8f: mov rax, rdx
    rax = v7631;

    // 0x141c9ac99: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6333;

    // 0x141c9ac9d: mov r9, qword ptr [rbp - 0x98]
    r9 = v7108;

    // 0x141c9acaf: mov r9, qword ptr [rbp - 0xa0]
    r9 = v6432;

    // 0x141c9acb6: mov r15, qword ptr [rbp - 0x10]
    r15 = v6686;

    // 0x141c9ace9: mov r14, rcx
    r14 = v7744;

    // 0x141c9acfa: mov rdx, r12
    rdx = v7423;

    // 0x141c9acfd: xor rdx, rax
    rdx = v7764;

    // 0x141c9ad04: mov rcx, rdx
    rcx = v7775;

    // 0x141c9ad0b: mov r9, rdx
    r9 = v7775;

    // 0x141c9ad26: mov rax, r9
    rax = v7815;

    // 0x141c9ad29: sub rax, r10
    rax = t202;

    // 0x141c9ad2c: sub rax, rsi
    rax = t203;

    // 0x141c9ad2f: sub rax, r13
    rax = t204;

    // 0x141c9ad3c: mov rdi, r12
    rdi = v7423;

    // 0x141c9ad3f: xor rdi, rdx
    rdi = v7859;

    // 0x141c9ad46: mov rcx, rdi
    rcx = v7870;

    // 0x141c9ad4d: mov rbx, rdi
    rbx = v7870;

    // 0x141c9ad61: add rcx, rax
    rcx = t205;

    // 0x141c9ad64: mov r9, qword ptr [rbp - 0x18]
    r9 = v6133;

    // 0x141c9ad81: sub rbx, r10
    rbx = t206;

    // 0x141c9ad84: sub rbx, rsi
    rbx = t207;

    // 0x141c9ad87: sub rbx, r13
    rbx = t208;

    // 0x141c9ad8a: sub rbx, rcx
    rbx = v7967;

    // 0x141c9ad97: add rax, rbx
    rax = t209;

    // 0x141c9ad9a: add r10, qword ptr [rbp - 0x100]
    r10 = t210;

    // 0x141c9ada1: add r10, rsi
    r10 = t211;

    // 0x141c9ada4: add r10, r13
    r10 = t212;

    // 0x141c9ada7: add r10, rcx
    r10 = v8009;

    // 0x141c9adaa: imul rax, r9
    rax = v7985;

    // 0x141c9adae: add r10, rax
    r10 = t213;

    // 0x141c9adb1: mov r14, qword ptr [rbp - 0x28]
    r14 = v2933;

    // 0x141c9adb5: mov rax, r14
    rax = v8037;

    // 0x141c9adb8: mov r15, qword ptr [rbp - 0x80]
    r15 = v2831;

    // 0x141c9addc: mov r11, qword ptr [rbp - 0x78]
    r11 = v2805;

    // 0x141c9ade0: sub r11, r15
    r11 = t214;

    // 0x141c9ade3: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7183;

    // 0x141c9ade7: or rcx, qword ptr [rbp - 0x50]
    rcx = t215;

    // 0x141c9adeb: mov r12, qword ptr [rbp - 0x90]
    r12 = v2844;

    // 0x141c9adf2: mov r13, qword ptr [rbp - 0x168]
    r13 = v2818;

    // 0x141c9adf9: sub r13, r12
    r13 = t216;

    // 0x141c9adfc: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6799;

    // 0x141c9ae00: mov rax, rdi
    rax = v8109;

    // 0x141c9ae07: lea rbx, [rax + r12]
    rbx = v8097;

    // 0x141c9ae0b: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3284;

    // 0x141c9ae12: sub rdx, rbx
    rdx = t217;

    // 0x141c9ae15: imul rdx, rcx
    rdx = t218;

    // 0x141c9ae19: or rcx, rdi
    rcx = v8090;

    // 0x141c9ae1c: mov r9, qword ptr [rbp - 0x30]
    r9 = v7373;

    // 0x141c9ae20: or rcx, r9
    rcx = t219;

    // 0x141c9ae23: imul rcx, r11
    rcx = t220;

    // 0x141c9ae27: mov rsi, r8
    rsi = v8070;

    // 0x141c9ae2a: sub rsi, rcx
    rsi = t221;

    // 0x141c9ae2d: sub r11, rcx
    r11 = t222;

    // 0x141c9ae30: add rcx, r15
    rcx = t223;

    // 0x141c9ae33: mov rdi, rsi
    rdi = v8155;

    // 0x141c9ae36: mov r15, qword ptr [rbp - 0xd8]
    r15 = v7592;

    // 0x141c9ae3d: imul rdi, r15
    rdi = v8179;

    // 0x141c9ae41: add rcx, rdi
    rcx = t224;

    // 0x141c9ae44: sub r11, rdi
    r11 = t225;

    // 0x141c9ae47: sub rsi, rdi
    rsi = t226;

    // 0x141c9ae4f: add rcx, r11
    rcx = v8187;

    // 0x141c9ae52: sub rsi, r11
    rsi = v8203;

    // 0x141c9ae55: imul rsi, qword ptr [rbp - 0x18]
    rsi = v8223;

    // 0x141c9ae5a: add rsi, rcx
    rsi = t227;

    // 0x141c9ae5d: add rbx, rdx
    rbx = t228;

    // 0x141c9ae60: add rdx, rax
    rdx = v8129;

    // 0x141c9ae63: mov rcx, r14
    rcx = v8037;

    // 0x141c9ae66: mov rax, r14
    rax = v8037;

    // 0x141c9ae69: sub rax, r12
    rax = t229;

    // 0x141c9ae76: mov r11, qword ptr [rbp - 0x70]
    r11 = v2857;

    // 0x141c9ae7d: add rdi, rax
    rdi = t230;

    // 0x141c9ae84: sub r13, rdx
    r13 = t231;

    // 0x141c9ae87: sub rdi, rdx
    rdi = t232;

    // 0x141c9ae98: sub r14, rdx
    r14 = t233;

    // 0x141c9ae9b: imul r13, r9
    r13 = t234;

    // 0x141c9ae9f: add rbx, r13
    rbx = t235;

    // 0x141c9aea2: sub rdi, r13
    rdi = t236;

    // 0x141c9aea5: sub r14, r12
    r14 = t237;

    // 0x141c9aea8: sub r14, r13
    r14 = t238;

    // 0x141c9aeb5: add rdi, rax
    rdi = t239;

    // 0x141c9aeb8: mov r13, rdi
    r13 = v8369;

    // 0x141c9aebb: mov r12, r15
    r12 = v8181;

    // 0x141c9aebe: imul r13, r15
    r13 = v8377;

    // 0x141c9aec2: sub r14, r13
    r14 = t240;

    // 0x141c9aecf: add rax, r14
    rax = t241;

    // 0x141c9aed2: add rbx, r13
    rbx = t242;

    // 0x141c9aed5: sub rdi, r13
    rdi = t243;

    // 0x141c9aed8: mov r9, qword ptr [rbp - 0x10]
    r9 = v7744;

    // 0x141c9aee0: add rbx, rax
    rbx = v8403;

    // 0x141c9aee3: sub rdi, rax
    rdi = v8411;

    // 0x141c9aee6: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7911;

    // 0x141c9aeea: imul rdi, rcx
    rdi = v8433;

    // 0x141c9aeee: add rdi, rbx
    rdi = t244;

    // 0x141c9aef1: mov rax, r15
    rax = v8181;

    // 0x141c9aef4: imul rax, r8
    rax = v8070;

    // 0x141c9af02: mov r15, qword ptr [rbp - 0x28]
    r15 = v2933;

    // 0x141c9af0a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2831;

    // 0x141c9af2c: add rbx, r14
    rbx = v8497;

    // 0x141c9af2f: sub r8, r14
    r8 = v8499;

    // 0x141c9af36: add r8, rbx
    r8 = v8511;

    // 0x141c9af39: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7722;

    // 0x141c9af47: mov rax, qword ptr [rbp - 0xc0]
    rax = v3024;

    // 0x141c9af4e: sub rax, qword ptr [rbp - 0xe8]
    rax = t245;

    // 0x141c9af63: setne al
    rax = t246;

    // 0x141c9af66: mov rcx, qword ptr [rbp - 0x130]
    rcx = v6777;

    // 0x141c9af74: or al, byte ptr [rbp - 1]
    rax = t246;

    // 0x141c9af94: mov rax, qword ptr [rbp - 0x118]
    rax = v7156;

    // 0x141c9af9b: or rax, qword ptr [rbp - 0x120]
    rax = t247;

    // 0x141c9afac: lea rcx, [rax + r10 + 0x11bfd]
    rcx = t248;

    // 0x141c9afb8: mov rax, qword ptr [rbp - 0xe0]
    rax = v2673;

    // 0x141c9afce: setne r14b
    r14 = t249;

    // 0x141c9afd2: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8282;

    // 0x141c9afe0: add rdx, rax
    rdx = t250;

    // 0x141c9aff5: imul r12, rdx
    r12 = v8705;

    // 0x141c9affd: sub rax, qword ptr [rbp - 0x90]
    rax = t251;

    // 0x141c9b004: sub rax, r12
    rax = t252;

    // 0x141c9b011: add rdx, rax
    rdx = t253;

    // 0x141c9b014: mov r12, rdx
    r12 = v8763;

    // 0x141c9b017: mov rax, qword ptr [rbp - 0xa8]
    rax = v3064;

    // 0x141c9b01e: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3051;

    // 0x141c9b025: sub rax, rdx
    rax = t254;

    // 0x141c9b028: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6799;

    // 0x141c9b030: add rax, rdx
    rax = v8775;

    // 0x141c9b03d: imul rsi, qword ptr [rbp - 0x158]
    rsi = t255;

    // 0x141c9b045: sub rsi, rax
    rsi = t256;

    // 0x141c9b048: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7014;

    // 0x141c9b04c: imul rsi, rdx
    rsi = v8805;

    // 0x141c9b050: add rsi, rax
    rsi = t257;

    // 0x141c9b05d: add r11, qword ptr [rbp - 0x148]
    r11 = t258;

    // 0x141c9b064: mov rax, qword ptr [rbp - 0x48]
    rax = v7183;

    // 0x141c9b068: imul r11, rax
    r11 = t259;

    // 0x141c9b076: sub r9, r11
    r9 = t260;

    // 0x141c9b079: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7373;

    // 0x141c9b07d: imul r9, rcx
    r9 = t261;

    // 0x141c9b088: mov r8, qword ptr [rbp - 0x98]
    r8 = v7815;

    // 0x141c9b08f: sub r8, r11
    r8 = t262;

    // 0x141c9b092: sub r8, r9
    r8 = t263;

    // 0x141c9b09f: add rbx, r8
    rbx = t264;

    // 0x141c9b0ba: lea r8, [r15 + r13]
    r8 = v8904;

    // 0x141c9b0be: imul r8, rdx
    r8 = v8906;

    // 0x141c9b0c2: mov rdx, r8
    rdx = v8908;

    // 0x141c9b0d3: mov r9, qword ptr [rbp - 0x58]
    r9 = v6333;

    // 0x141c9b0d7: imul r8, r9
    r8 = v8925;

    // 0x141c9b0db: sub r9, rsi
    r9 = t265;

    // 0x141c9b0de: imul r9, rax
    r9 = t266;

    // 0x141c9b0f2: imul rdx, rax
    rdx = t267;

    // 0x141c9b0fa: sub r8, rsi
    r8 = t268;

    // 0x141c9b0fd: sub r8, r9
    r8 = t269;

    // 0x141c9b100: imul r8, rcx
    r8 = t270;

    // 0x141c9b104: sub r15, rdx
    r15 = t271;

    // 0x141c9b111: add r10, r15
    r10 = t272;

    // 0x141c9b114: imul r10, rcx
    r10 = t273;

    // 0x141c9b11c: mov al, byte ptr [rbp - 0x88]
    rax = t274;

    // 0x141c9b122: or r14b, al
    r14 = t249;

    // 0x141c9b129: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4063;

    // 0x141c9b12d: not dl
    rdx = t275;

    // 0x141c9b12f: or dl, al
    rdx = t275;

    // 0x141c9b131: and dl, r14b
    rdx = t276;

    // 0x141c9b134: mov rax, rdx
    rax = v9058;

    // 0x141c9b137: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7744;

    // 0x141c9b14d: mov rdi, qword ptr [rbp - 0x150]
    rdi = v6191;

    // 0x141c9b158: mov r14, rsi
    r14 = v8819;

    // 0x141c9b162: sub rdi, rsi
    rdi = t277;

    // 0x141c9b165: sub rdi, r9
    rdi = t278;

    // 0x141c9b168: sub rdi, r8
    rdi = t279;

    // 0x141c9b16b: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v7592;

    // 0x141c9b172: imul rdi, rsi
    rdi = v9121;

    // 0x141c9b176: sub rdx, r14
    rdx = t280;

    // 0x141c9b179: sub rdx, r9
    rdx = t281;

    // 0x141c9b17c: sub rdx, r8
    rdx = t282;

    // 0x141c9b17f: sub rdx, rdi
    rdx = t283;

    // 0x141c9b191: sub r15, r10
    r15 = t284;

    // 0x141c9b19e: add r10, r15
    r10 = t285;

    // 0x141c9b1a1: imul r10, rsi
    r10 = v9196;

    // 0x141c9b1a9: sub r15, r10
    r15 = t286;

    // 0x141c9b1ac: add r13, r15
    r13 = t287;

    // 0x141c9b1b7: or rcx, rsi
    rcx = v9129;

    // 0x141c9b1c9: mov r10, qword ptr [rbp - 0x18]
    r10 = v7911;

    // 0x141c9b1d0: imul r14, qword ptr [rbp - 0xc0]
    r14 = v8550;

    // 0x141c9b1d8: add r14, qword ptr [rbp - 0xe8]
    r14 = t288;

    // 0x141c9b1df: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x141c9b1fc: sub r14, qword ptr [rbp - 0xf0]
    r14 = t289;

    // 0x141c9b20d: add rsi, r14
    rsi = t290;

    // 0x141c9b210: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5765;

    // 0x141c9b214: mov r14, rbx
    r14 = v9336;

    // 0x141c9b217: mov rax, qword ptr [rbp - 0xb8]
    rax = v3011;

    // 0x141c9b21e: sub r14, rax
    r14 = v9338;

    // 0x141c9b221: imul rsi, rcx
    rsi = v9328;

    // 0x141c9b22c: add rcx, rax
    rcx = v9340;

    // 0x141c9b237: mov rax, qword ptr [rbp - 0x90]
    rax = v2844;

    // 0x141c9b23e: mov r14, qword ptr [rbp - 0x28]
    r14 = v8730;

    // 0x141c9b242: lea rcx, [r14 + rax]
    rcx = t291;

    // 0x141c9b246: mov rax, qword ptr [rbp - 0x60]
    rax = v8705;

    // 0x141c9b24a: sub rax, r14
    rax = t292;

    // 0x141c9b24d: mov r14, qword ptr [rbp - 0x48]
    r14 = v9069;

    // 0x141c9b251: add rcx, r14
    rcx = v9388;

    // 0x141c9b254: sub rax, r14
    rax = v9392;

    // 0x141c9b257: imul rax, r10
    rax = v9410;

    // 0x141c9b25b: add rax, rcx
    rax = t293;

    // 0x141c9b266: mov r10, r12
    r10 = v9296;

    // 0x141c9b273: mov rax, rbx
    rax = v9336;

    // 0x141c9b276: mov r14, rbx
    r14 = v9336;

    // 0x141c9b279: xor rax, r13
    rax = v9443;

    // 0x141c9b280: mov rcx, rax
    rcx = v9456;

    // 0x141c9b287: mov r12, rax
    r12 = v9456;

    // 0x141c9b2a2: xor r14, rbx
    r14 = v9496;

    // 0x141c9b2a9: mov rax, r14
    rax = v9505;

    // 0x141c9b2ac: mov rcx, r14
    rcx = v9505;

    // 0x141c9b2de: mov rax, rcx
    rax = v9563;

    // 0x141c9b2e1: mov r14, qword ptr [rbp - 0xf0]
    r14 = v3037;

    // 0x141c9b2e8: sub rax, r14
    rax = t294;

    // 0x141c9b2eb: add r14, rsi
    r14 = t295;

    // 0x141c9b2ee: sub rax, rsi
    rax = t296;

    // 0x141c9b2f1: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7911;

    // 0x141c9b2f5: imul rax, rsi
    rax = v9591;

    // 0x141c9b2f9: add rax, r14
    rax = t297;

    // 0x141c9b303: mov rax, qword ptr [rbp - 0xa8]
    rax = v8819;

    // 0x141c9b30a: sub rcx, rax
    rcx = t298;

    // 0x141c9b30d: add rax, r9
    rax = t299;

    // 0x141c9b310: sub rcx, r9
    rcx = t300;

    // 0x141c9b313: add rax, r8
    rax = t301;

    // 0x141c9b316: sub rcx, r8
    rcx = t302;

    // 0x141c9b319: add rax, rdi
    rax = t303;

    // 0x141c9b31c: sub rcx, rdi
    rcx = t304;

    // 0x141c9b31f: add rax, rdx
    rax = v9666;

    // 0x141c9b322: sub rcx, rdx
    rcx = v9674;

    // 0x141c9b325: imul rcx, rsi
    rcx = v9690;

    // 0x141c9b329: add rcx, rax
    rcx = t305;

    // 0x141c9b333: add r11, qword ptr [rbp - 0x100]
    r11 = t306;

    // 0x141c9b33a: add r11, qword ptr [rbp - 0xb0]
    r11 = t307;

    // 0x141c9b34b: add rax, r11
    rax = t308;

    // 0x141c9b34e: add rax, qword ptr [rbp - 0x88]
    rax = v9739;

    // 0x141c9b35c: mov r12, r10
    r12 = v9441;

    // 0x141c9b36e: mov r10, qword ptr [rbp - 0x78]
    r10 = v9235;

    // 0x141c9b372: sub r15, r10
    r15 = v9219;

    // 0x141c9b37f: add r15, rcx
    r15 = t309;

    // 0x141c9b382: imul r15, rsi
    r15 = v9786;

    // 0x141c9b386: add rax, qword ptr [rbp - 0xf8]
    rax = v2985;

    // 0x141c9b391: add rax, qword ptr [rbp - 0x58]
    rax = t310;

    // 0x141c9b395: add rax, qword ptr [rbp - 0x30]
    rax = t311;

    // 0x141c9b399: add rax, qword ptr [rbp - 0x68]
    rax = t312;

    // 0x141c9b39d: add rax, r10
    rax = v9830;

    // 0x141c9b3a0: add rax, r15
    rax = t313;

    // 0x141c9b3ad: add rcx, rax
    rcx = t314;

    // 0x141c9b3b0: add rcx, qword ptr [rbp - 0x80]
    rcx = t315;

    // 0x141c9b3bb: pop rbp
    rbp = v2057;

    // 0x14041bae9: mov rsp, r12
    rsp = v9766;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8235;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8447;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8531;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v9288;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9365;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9422;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9605;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9702;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140215df1: mov rsi, r9
    rsi = v9928;

    // 0x140215df4: mov rdi, r8
    rdi = v9904;

    // 0x140215df7: mov r8, rcx
    r8 = v9898;

    // 0x140215e04: imul r9, rax
    r9 = t316;

    // 0x140215e08: mov r14, r9
    r14 = v10040;

    // 0x140215e0b: shr r14, 0x20
    r14 = t317;

    // 0x140215e0f: mov rcx, r9
    rcx = v10040;

    // 0x140215e12: shr rcx, 0x3c
    rcx = t318;

    // 0x140215e16: shr r14, cl
    r14 = t319;

    // 0x140215e19: xor r14, r9
    r14 = t320;

    // 0x140215e1c: imul r14, rax
    r14 = t321;

    // 0x140215e20: xor r14, rsi
    r14 = t322;

    // 0x140215e2d: imul rcx, r14
    rcx = t323;

    // 0x140215e3b: xor rax, rsi
    rax = t324;

    // 0x140215e3e: xor rax, rcx
    rax = t325;

    // 0x140215e41: mov ecx, eax
    rcx = t326;

    // 0x140215e43: and ecx, 0x7f
    rcx = t327;

    // 0x140215e46: shr rax, 7
    rax = t328;

    // 0x140215e54: imul r9, r14
    r9 = t329;

    // 0x140215e5f: sub r10, r9
    r10 = t330;

    // 0x140215e70: lea r9, [rsp + 0x40]
    r9 = 0x7fff001fefd0;

    // 0x140215e75: mov rdx, rax
    rdx = v10120;

    // 0x140215e78: call r10
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t331;
    *(uint8_t*)0x7fff001fee4e = t332;
    *(uint8_t*)0x7fff001fee4d = t333;
    *(uint8_t*)0x7fff001fee4c = t334;
    *(uint8_t*)0x7fff001fee4b = t335;
    *(uint8_t*)0x7fff001fee4a = t336;
    *(uint8_t*)0x7fff001fee49 = t337;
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
    *(uint8_t*)0x7fff001fee77 = t338;
    *(uint8_t*)0x7fff001fee76 = t339;
    *(uint8_t*)0x7fff001fee75 = t340;
    *(uint8_t*)0x7fff001fee74 = t341;
    *(uint8_t*)0x7fff001fee73 = t342;
    *(uint8_t*)0x7fff001fee72 = t343;
    *(uint8_t*)0x7fff001fee71 = t344;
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
    *(uint8_t*)0x7fff001fee97 = t345;
    *(uint8_t*)0x7fff001fee96 = t346;
    *(uint8_t*)0x7fff001fee95 = t347;
    *(uint8_t*)0x7fff001fee94 = t348;
    *(uint8_t*)0x7fff001fee93 = t349;
    *(uint8_t*)0x7fff001fee92 = t350;
    *(uint8_t*)0x7fff001fee91 = t351;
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
    *(uint8_t*)0x7fff001feecf = t352;
    *(uint8_t*)0x7fff001feece = t353;
    *(uint8_t*)0x7fff001feecd = t354;
    *(uint8_t*)0x7fff001feecc = t355;
    *(uint8_t*)0x7fff001feecb = t356;
    *(uint8_t*)0x7fff001feeca = t357;
    *(uint8_t*)0x7fff001feec9 = t358;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t359;
    *(uint8_t*)0x7fff001fee26 = t360;
    *(uint8_t*)0x7fff001fee25 = t361;
    *(uint8_t*)0x7fff001fee24 = t362;
    *(uint8_t*)0x7fff001fee23 = t363;
    *(uint8_t*)0x7fff001fee22 = t364;
    *(uint8_t*)0x7fff001fee21 = t365;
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
    *(uint8_t*)0x7fff001fef2f = t366;
    *(uint8_t*)0x7fff001fef2e = t367;
    *(uint8_t*)0x7fff001fef2d = t368;
    *(uint8_t*)0x7fff001fef2c = t369;
    *(uint8_t*)0x7fff001fef2b = t370;
    *(uint8_t*)0x7fff001fef2a = t371;
    *(uint8_t*)0x7fff001fef29 = t372;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t373;
    *(uint8_t*)0x7fff001fef3e = t374;
    *(uint8_t*)0x7fff001fef3d = t375;
    *(uint8_t*)0x7fff001fef3c = t376;
    *(uint8_t*)0x7fff001fef3b = t377;
    *(uint8_t*)0x7fff001fef3a = t378;
    *(uint8_t*)0x7fff001fef39 = t379;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t380;
    *(uint8_t*)0x7fff001fef46 = t381;
    *(uint8_t*)0x7fff001fef45 = t382;
    *(uint8_t*)0x7fff001fef44 = t383;
    *(uint8_t*)0x7fff001fef43 = t384;
    *(uint8_t*)0x7fff001fef42 = t385;
    *(uint8_t*)0x7fff001fef41 = t386;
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
    *(uint8_t*)0x7fff001fef67 = t387;
    *(uint8_t*)0x7fff001fef66 = t388;
    *(uint8_t*)0x7fff001fef65 = t389;
    *(uint8_t*)0x7fff001fef64 = t390;
    *(uint8_t*)0x7fff001fef63 = t391;
    *(uint8_t*)0x7fff001fef62 = t392;
    *(uint8_t*)0x7fff001fef61 = t393;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t394;
    *(uint8_t*)0x7fff001fef96 = t395;
    *(uint8_t*)0x7fff001fef95 = t396;
    *(uint8_t*)0x7fff001fef94 = t397;
    *(uint8_t*)0x7fff001fef93 = t398;
    *(uint8_t*)0x7fff001fef92 = t399;
    *(uint8_t*)0x7fff001fef91 = t400;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t401;
    *(uint8_t*)0x7fff001fef9e = t402;
    *(uint8_t*)0x7fff001fef9d = t403;
    *(uint8_t*)0x7fff001fef9c = t404;
    *(uint8_t*)0x7fff001fef9b = t405;
    *(uint8_t*)0x7fff001fef9a = t406;
    *(uint8_t*)0x7fff001fef99 = t407;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t408;
    *(uint8_t*)0x7fff001fefb6 = t409;
    *(uint8_t*)0x7fff001fefb5 = t410;
    *(uint8_t*)0x7fff001fefb4 = t411;
    *(uint8_t*)0x7fff001fefb3 = t412;
    *(uint8_t*)0x7fff001fefb2 = t413;
    *(uint8_t*)0x7fff001fefb1 = t414;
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

    // 0x1404150d8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1415e452a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1415e453b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c99e13: push rbp
    *(uint8_t*)0x7fff001fee37 = t387;
    *(uint8_t*)0x7fff001fee36 = t388;
    *(uint8_t*)0x7fff001fee35 = t389;
    *(uint8_t*)0x7fff001fee34 = t390;
    *(uint8_t*)0x7fff001fee33 = t391;
    *(uint8_t*)0x7fff001fee32 = t392;
    *(uint8_t*)0x7fff001fee31 = t393;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c99e22: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x98;
    *(uint8_t*)0x7fff001fed36 = 0xd9;
    *(uint8_t*)0x7fff001fed35 = 0xf8;
    *(uint8_t*)0x7fff001fed34 = 0xfa;
    *(uint8_t*)0x7fff001fed33 = 0xff;
    *(uint8_t*)0x7fff001fed32 = 0x48;
    *(uint8_t*)0x7fff001fed31 = 0xf9;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x141c99e2e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t415;
    *(uint8_t*)0x7fff001fedbe = t416;
    *(uint8_t*)0x7fff001fedbd = t417;
    *(uint8_t*)0x7fff001fedbc = t418;
    *(uint8_t*)0x7fff001fedbb = t419;
    *(uint8_t*)0x7fff001fedba = t420;
    *(uint8_t*)0x7fff001fedb9 = t421;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x141c99e37: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = t422;
    *(uint8_t*)0x7fff001fecce = t423;
    *(uint8_t*)0x7fff001feccd = t424;
    *(uint8_t*)0x7fff001feccc = t425;
    *(uint8_t*)0x7fff001feccb = t426;
    *(uint8_t*)0x7fff001fecca = t427;
    *(uint8_t*)0x7fff001fecc9 = t428;
    *(uint64_t*)0x7fff001fecc8 = v2818;

    // 0x141c99e43: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2831;

    // 0x141c99e4f: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t429;
    *(uint8_t*)0x7fff001feda6 = t430;
    *(uint8_t*)0x7fff001feda5 = t431;
    *(uint8_t*)0x7fff001feda4 = t432;
    *(uint8_t*)0x7fff001feda3 = t433;
    *(uint8_t*)0x7fff001feda2 = t434;
    *(uint8_t*)0x7fff001feda1 = t435;
    *(uint64_t*)0x7fff001feda0 = v2844;

    // 0x141c99e75: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x35c119fc9d889d65;

    // 0x141c99e8b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x35c119fc9d889d66;

    // 0x141c99ec1: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2899;

    // 0x141c99ee1: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v2985;

    // 0x141c99ef0: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t436;
    *(uint8_t*)0x7fff001fed4e = t437;
    *(uint8_t*)0x7fff001fed4d = t438;
    *(uint8_t*)0x7fff001fed4c = t439;
    *(uint8_t*)0x7fff001fed4b = t440;
    *(uint8_t*)0x7fff001fed4a = t441;
    *(uint8_t*)0x7fff001fed49 = t442;
    *(uint64_t*)0x7fff001fed48 = v2998;

    // 0x141c99eff: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3011;

    // 0x141c99f0e: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t443;
    *(uint8_t*)0x7fff001fed76 = t444;
    *(uint8_t*)0x7fff001fed75 = t445;
    *(uint8_t*)0x7fff001fed74 = t446;
    *(uint8_t*)0x7fff001fed73 = t447;
    *(uint8_t*)0x7fff001fed72 = t448;
    *(uint8_t*)0x7fff001fed71 = t449;
    *(uint64_t*)0x7fff001fed70 = v3024;

    // 0x141c99f1d: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t450;
    *(uint8_t*)0x7fff001fed46 = t451;
    *(uint8_t*)0x7fff001fed45 = t452;
    *(uint8_t*)0x7fff001fed44 = t453;
    *(uint8_t*)0x7fff001fed43 = t454;
    *(uint8_t*)0x7fff001fed42 = t455;
    *(uint8_t*)0x7fff001fed41 = t456;
    *(uint64_t*)0x7fff001fed40 = v3037;

    // 0x141c99f24: mov edx, dword ptr [r12 + 0x150]
    *(bytes<0>*)<sym> = t457;

    // 0x141c99f2c: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t458;
    *(uint8_t*)0x7fff001fed86 = t459;
    *(uint8_t*)0x7fff001fed85 = t460;
    *(uint8_t*)0x7fff001fed84 = t461;
    *(uint8_t*)0x7fff001fed83 = t398;
    *(uint8_t*)0x7fff001fed82 = t399;
    *(uint8_t*)0x7fff001fed81 = t400;
    *(uint64_t*)0x7fff001fed80 = v3051;

    // 0x141c99f3b: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t462;
    *(uint8_t*)0x7fff001fed8e = t463;
    *(uint8_t*)0x7fff001fed8d = t464;
    *(uint8_t*)0x7fff001fed8c = t465;
    *(uint8_t*)0x7fff001fed8b = t466;
    *(uint8_t*)0x7fff001fed8a = t467;
    *(uint8_t*)0x7fff001fed89 = t468;
    *(uint64_t*)0x7fff001fed88 = v3064;

    // 0x141c99f4c: mov word ptr [rdx + rax], cx
    *(uint16_t*)0x7fff001fed60 = 0x2237;

    // 0x141c99f63: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3095;

    // 0x141c99f7e: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2933;

    // 0x141c99f8f: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0xb4;
    *(uint8_t*)0x7fff001fedc6 = 0x2b;
    *(uint8_t*)0x7fff001fedc5 = 0xfc;
    *(uint8_t*)0x7fff001fedc4 = 0x7f;
    *(uint8_t*)0x7fff001fedc3 = 0xa6;
    *(uint8_t*)0x7fff001fedc2 = 0x89;
    *(uint8_t*)0x7fff001fedc1 = 0x2c;
    *(uint64_t*)0x7fff001fedc0 = v2857;

    // 0x141c99fa6: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3193;

    // 0x141c99fb7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3214;

    // 0x141c99fcf: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x141c99fdc: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3263;

    // 0x141c9a00a: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t469;
    *(uint8_t*)0x7fff001fedee = t470;
    *(uint8_t*)0x7fff001feded = t471;
    *(uint8_t*)0x7fff001fedec = t472;
    *(uint8_t*)0x7fff001fedeb = t473;
    *(uint8_t*)0x7fff001fedea = t474;
    *(uint8_t*)0x7fff001fede9 = t475;
    *(uint64_t*)0x7fff001fede8 = v3305;

    // 0x141c9a01b: mov ecx, esi
    *(bytes<0>*)<sym> = t476;

    // 0x141c9a01d: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t477;
    *(uint8_t*)0x7fff001fede6 = t478;
    *(uint8_t*)0x7fff001fede5 = t479;
    *(uint8_t*)0x7fff001fede4 = t480;
    *(uint8_t*)0x7fff001fede3 = t481;
    *(uint8_t*)0x7fff001fede2 = t482;
    *(uint8_t*)0x7fff001fede1 = t483;
    *(uint64_t*)0x7fff001fede0 = v3325;

    // 0x141c9a021: and ecx, r15d
    *(bytes<0>*)<sym> = t484;

    // 0x141c9a024: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = t485;
    *(uint8_t*)0x7fff001fee22 = t486;
    *(uint8_t*)0x7fff001fee21 = t487;
    *(uint32_t*)0x7fff001fee20 = v3348;

    // 0x141c9a027: mov ecx, edx
    *(bytes<0>*)<sym> = t488;

    // 0x141c9a029: and ecx, r15d
    *(bytes<0>*)<sym> = t489;

    // 0x141c9a02c: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = t490;
    *(uint8_t*)0x7fff001fedda = t491;
    *(uint8_t*)0x7fff001fedd9 = t492;
    *(uint32_t*)0x7fff001fedd8 = v3366;

    // 0x141c9a02f: mov ecx, edx
    *(bytes<0>*)<sym> = t488;

    // 0x141c9a034: neg ecx
    *(bytes<0>*)<sym> = t493;

    // 0x141c9a038: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t494;

    // 0x141c9a042: lea edx, [rsi + rdi]
    *(bytes<0>*)<sym> = t495;

    // 0x141c9a047: neg ecx
    *(bytes<0>*)<sym> = t496;

    // 0x141c9a04d: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t497;

    // 0x141c9a05a: and esi, edi
    *(bytes<0>*)<sym> = t498;

    // 0x141c9a05c: or esi, ebx
    *(bytes<0>*)<sym> = t499;

    // 0x141c9a065: mov ebx, ecx
    *(bytes<0>*)<sym> = t500;

    // 0x141c9a067: and ebx, r15d
    *(bytes<0>*)<sym> = t501;

    // 0x141c9a06a: mov r8d, r10d
    *(bytes<0>*)<sym> = t502;

    // 0x141c9a06d: and r8d, r15d
    *(bytes<0>*)<sym> = t503;

    // 0x141c9a070: mov r9d, r10d
    *(bytes<0>*)<sym> = t502;

    // 0x141c9a073: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t504;
    *(uint8_t*)0x7fff001fecd6 = t505;
    *(uint8_t*)0x7fff001fecd5 = t506;
    *(uint8_t*)0x7fff001fecd4 = t507;
    *(uint8_t*)0x7fff001fecd3 = t508;
    *(uint8_t*)0x7fff001fecd2 = t509;
    *(uint8_t*)0x7fff001fecd1 = t510;
    *(uint64_t*)0x7fff001fecd0 = v3284;

    // 0x141c9a07a: sub r9d, r11d
    *(bytes<0>*)<sym> = t511;

    // 0x141c9a080: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t512;
    *(uint8_t*)0x7fff001fedd6 = t513;
    *(uint8_t*)0x7fff001fedd5 = t514;
    *(uint8_t*)0x7fff001fedd4 = t515;
    *(uint8_t*)0x7fff001fedd3 = t516;
    *(uint8_t*)0x7fff001fedd2 = t517;
    *(uint8_t*)0x7fff001fedd1 = t518;
    *(uint64_t*)0x7fff001fedd0 = v3384;

    // 0x141c9a084: and r9d, r15d
    *(bytes<0>*)<sym> = t519;

    // 0x141c9a08a: cmp r8d, r9d
    *(bytes<0>*)<sym> = t520;

    // 0x141c9a091: mov r8d, r11d
    *(bytes<0>*)<sym> = t521;

    // 0x141c9a094: sub r8d, edx
    *(bytes<0>*)<sym> = t522;

    // 0x141c9a097: add ecx, r8d
    *(bytes<0>*)<sym> = t523;

    // 0x141c9a09c: and edx, r15d
    *(bytes<0>*)<sym> = t524;

    // 0x141c9a0a2: cmp ebx, edx
    *(bytes<0>*)<sym> = t525;

    // 0x141c9a0aa: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t526;

    // 0x141c9a0b4: and ebx, r11d
    *(bytes<0>*)<sym> = t527;

    // 0x141c9a0b7: or ebx, r15d
    *(bytes<0>*)<sym> = t528;

    // 0x141c9a0ba: add ebx, eax
    *(bytes<0>*)<sym> = t529;

    // 0x141c9a0bc: add esi, r12d
    *(bytes<0>*)<sym> = t530;

    // 0x141c9a0bf: sub ebx, esi
    *(bytes<0>*)<sym> = t531;

    // 0x141c9a0cc: mov r8d, esi
    *(bytes<0>*)<sym> = t532;

    // 0x141c9a0cf: xor r8d, edi
    *(bytes<0>*)<sym> = t533;

    // 0x141c9a0d9: movzx edx, bx
    *(bytes<0>*)<sym> = t534;
    *(bytes<0>*)<sym> = t535;

    // 0x141c9a0f0: shr edx, 0xf
    *(bytes<0>*)<sym> = t536;

    // 0x141c9a0f3: mov ebx, esi
    *(bytes<0>*)<sym> = t532;

    // 0x141c9a1ef: movzx eax, sil
    *(bytes<0>*)<sym> = t537;
    *(bytes<0>*)<sym> = t538;

    // 0x141c9a1fe: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t539;
    *(uint8_t*)0x7fff001fedce = t540;
    *(uint8_t*)0x7fff001fedcd = t541;
    *(uint8_t*)0x7fff001fedcc = t542;
    *(uint8_t*)0x7fff001fedcb = t543;
    *(uint8_t*)0x7fff001fedca = t544;
    *(uint8_t*)0x7fff001fedc9 = t545;
    *(uint64_t*)0x7fff001fedc8 = v4063;

    // 0x141c9a210: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x1223c96f364f845b;

    // 0x141c9a213: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141c9a223: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x1223c96f364f845c;

    // 0x141c9a229: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4117;

    // 0x141c9a23b: mov qword ptr [rax + r13], rcx
    *(uint8_t*)0x7fff001fed67 = 0x1e;
    *(uint8_t*)0x7fff001fed66 = 0x44;
    *(uint8_t*)0x7fff001fed65 = 0xac;
    *(uint8_t*)0x7fff001fed64 = 0x73;
    *(uint64_t*)0x7fff001fed60 = v4132;

    // 0x141c9a26a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4188;

    // 0x141c9a294: cmp eax, edx
    *(bytes<0>*)<sym> = 0x1c;

    // 0x141c9a2ab: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c9a2d6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t546;
    *(uint8_t*)0x7fff001fedf6 = t547;
    *(uint8_t*)0x7fff001fedf5 = t548;
    *(uint8_t*)0x7fff001fedf4 = t549;
    *(uint8_t*)0x7fff001fedf3 = t550;
    *(uint8_t*)0x7fff001fedf2 = t551;
    *(uint8_t*)0x7fff001fedf1 = t552;
    *(uint64_t*)0x7fff001fedf0 = v4368;

    // 0x141c9a323: cmp si, dx
    *(bytes<0>*)<sym> = 0xd44e;

    // 0x141c9a32d: cmp ax, dx
    *(bytes<0>*)<sym> = 0xa89c;

    // 0x141c9a361: cmp di, dx
    *(bytes<0>*)<sym> = 0x3218;

    // 0x141c9a36b: test ecx, 0x7fff
    *(bytes<0>*)<sym> = 0x4de8;

    // 0x141c9a37a: cmp si, dx
    *(bytes<0>*)<sym> = 0xe430;

    // 0x141c9a385: test ebx, 0x7fff
    *(bytes<0>*)<sym> = 0x6430;

    // 0x141c9a414: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x5ba;

    // 0x141c9a44d: cmp eax, edi
    *(bytes<0>*)<sym> = 0xffb66000;

    // 0x141c9a453: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xff18a000;

    // 0x141c9a47f: test r10d, 0x7fff
    *(bytes<0>*)<sym> = 0xe1b;

    // 0x141c9a48c: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xffff8e1b;

    // 0x141c9a4af: imul eax, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t553;

    // 0x141c9a4ba: mov dword ptr [r15 + rdi], eax
    *(uint8_t*)0x7fff001fed63 = t554;
    *(uint8_t*)0x7fff001fed62 = t555;
    *(uint8_t*)0x7fff001fed61 = t556;
    *(uint32_t*)0x7fff001fed60 = v5133;

    // 0x141c9a515: lea r9d, [rax + rdi]
    *(bytes<0>*)<sym> = t557;

    // 0x141c9a519: and r9d, r13d
    *(bytes<0>*)<sym> = t558;

    // 0x141c9a522: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = v4135;
    *(uint8_t*)0x7fff001fecde = v4136;
    *(uint8_t*)0x7fff001fecdd = v4137;
    *(uint8_t*)0x7fff001fecdc = v4138;
    *(uint8_t*)0x7fff001fecdb = v5149;
    *(uint8_t*)0x7fff001fecda = v5150;
    *(uint8_t*)0x7fff001fecd9 = v5151;
    *(uint64_t*)0x7fff001fecd8 = v5208;

    // 0x141c9a52f: cmp dword ptr [rbp - 0x58], r9d
    *(bytes<0>*)<sym> = t559;

    // 0x141c9a536: add edi, eax
    *(bytes<0>*)<sym> = t560;

    // 0x141c9a53c: add r10d, edi
    *(bytes<0>*)<sym> = t561;

    // 0x141c9a53f: and r13d, r10d
    *(bytes<0>*)<sym> = t562;

    // 0x141c9a54d: add r8d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t563;

    // 0x141c9a553: cmp dword ptr [rbp - 0x10], r13d
    *(bytes<0>*)<sym> = t564;

    // 0x141c9a55d: test edi, 0xffffff
    *(bytes<0>*)<sym> = t565;

    // 0x141c9a567: and r10d, eax
    *(bytes<0>*)<sym> = t566;

    // 0x141c9a56a: or r10d, ebx
    *(bytes<0>*)<sym> = t567;

    // 0x141c9a56d: add r10d, r8d
    *(bytes<0>*)<sym> = t568;

    // 0x141c9a5f4: mov byte ptr [rdi + r9], al
    *(uint8_t*)0x600000000471 = 0x1;

    // 0x141c9a636: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5641;

    // 0x141c9a672: cmp ecx, 0xc
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c9a692: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c9a71e: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5765;

    // 0x141c9a751: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0xf4;
    *(uint8_t*)0x7fff001fed0e = 0xb6;
    *(uint8_t*)0x7fff001fed0d = 0x74;
    *(uint8_t*)0x7fff001fed0c = 0x7;
    *(uint8_t*)0x7fff001fed0b = 0xd2;
    *(uint8_t*)0x7fff001fed0a = 0xba;
    *(uint8_t*)0x7fff001fed09 = 0x7d;
    *(uint64_t*)0x7fff001fed08 = v5926;

    // 0x141c9a7ac: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c9a7bc: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v6133;

    // 0x141c9a801: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6191;

    // 0x141c9a80b: cmp di, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c9a822: cmp cx, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c9a83a: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v6333;

    // 0x141c9a89a: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v6432;

    // 0x141c9a945: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xa7;
    *(uint8_t*)0x7fff001fecfe = 0x79;
    *(uint8_t*)0x7fff001fecfd = 0x6f;
    *(uint8_t*)0x7fff001fecfc = 0xa8;
    *(uint8_t*)0x7fff001fecfb = 0x68;
    *(uint8_t*)0x7fff001fecfa = 0x62;
    *(uint8_t*)0x7fff001fecf9 = 0x2c;
    *(uint64_t*)0x7fff001fecf8 = v6630;

    // 0x141c9a963: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xb9;
    *(uint8_t*)0x7fff001fecf6 = 0x9a;
    *(uint8_t*)0x7fff001fecf5 = 0x68;
    *(uint8_t*)0x7fff001fecf4 = 0x31;
    *(uint8_t*)0x7fff001fecf3 = 0x8f;
    *(uint8_t*)0x7fff001fecf2 = 0xdc;
    *(uint8_t*)0x7fff001fecf1 = 0xc7;
    *(uint64_t*)0x7fff001fecf0 = v6668;

    // 0x141c9a96e: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6686;

    // 0x141c9a9b6: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xac;
    *(uint8_t*)0x7fff001fed06 = 0x2f;
    *(uint8_t*)0x7fff001fed05 = 0xeb;
    *(uint8_t*)0x7fff001fed04 = 0x60;
    *(uint8_t*)0x7fff001fed03 = 0x8d;
    *(uint8_t*)0x7fff001fed02 = 0x81;
    *(uint8_t*)0x7fff001fed01 = 0xa2;
    *(uint64_t*)0x7fff001fed00 = v6777;

    // 0x141c9a9ca: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6799;

    // 0x141c9aa83: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v7014;

    // 0x141c9aa9b: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t569;
    *(uint8_t*)0x7fff001fed16 = t570;
    *(uint8_t*)0x7fff001fed15 = t571;
    *(uint8_t*)0x7fff001fed14 = t572;
    *(uint8_t*)0x7fff001fed13 = t573;
    *(uint8_t*)0x7fff001fed12 = t574;
    *(uint8_t*)0x7fff001fed11 = t575;
    *(uint64_t*)0x7fff001fed10 = v7046;

    // 0x141c9aad4: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t576;
    *(uint8_t*)0x7fff001fed9e = t577;
    *(uint8_t*)0x7fff001fed9d = t578;
    *(uint8_t*)0x7fff001fed9c = t579;
    *(uint8_t*)0x7fff001fed9b = t580;
    *(uint8_t*)0x7fff001fed9a = t581;
    *(uint8_t*)0x7fff001fed99 = t582;
    *(uint64_t*)0x7fff001fed98 = v7108;

    // 0x141c9aaf8: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t583;
    *(uint8_t*)0x7fff001fed1e = t584;
    *(uint8_t*)0x7fff001fed1d = t585;
    *(uint8_t*)0x7fff001fed1c = t586;
    *(uint8_t*)0x7fff001fed1b = t587;
    *(uint8_t*)0x7fff001fed1a = t588;
    *(uint8_t*)0x7fff001fed19 = t589;
    *(uint64_t*)0x7fff001fed18 = v7156;

    // 0x141c9ab07: movzx ecx, bl
    *(bytes<0>*)<sym> = t590;
    *(bytes<0>*)<sym> = t591;

    // 0x141c9ab0a: and edx, ecx
    *(bytes<0>*)<sym> = t592;

    // 0x141c9ab0f: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t593;
    *(uint8_t*)0x7fff001fedee = t594;
    *(uint8_t*)0x7fff001feded = t595;
    *(uint8_t*)0x7fff001fedec = t596;
    *(uint8_t*)0x7fff001fedeb = t597;
    *(uint8_t*)0x7fff001fedea = t598;
    *(uint8_t*)0x7fff001fede9 = t599;
    *(uint64_t*)0x7fff001fede8 = v7183;

    // 0x141c9ab42: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t600;
    *(uint8_t*)0x7fff001fecee = t601;
    *(uint8_t*)0x7fff001feced = t602;
    *(uint8_t*)0x7fff001fecec = t603;
    *(uint8_t*)0x7fff001feceb = t604;
    *(uint8_t*)0x7fff001fecea = t605;
    *(uint8_t*)0x7fff001fece9 = t606;
    *(uint64_t*)0x7fff001fece8 = v7254;

    // 0x141c9aba0: movzx ecx, r11b
    *(bytes<0>*)<sym> = t607;
    *(bytes<0>*)<sym> = t608;

    // 0x141c9aba4: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t609;
    *(uint8_t*)0x7fff001fee06 = t610;
    *(uint8_t*)0x7fff001fee05 = t611;
    *(uint8_t*)0x7fff001fee04 = t612;
    *(uint8_t*)0x7fff001fee03 = t613;
    *(uint8_t*)0x7fff001fee02 = t614;
    *(uint8_t*)0x7fff001fee01 = t615;
    *(uint64_t*)0x7fff001fee00 = v7373;

    // 0x141c9ac05: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x21;
    *(uint8_t*)0x7fff001fed26 = 0x56;
    *(uint8_t*)0x7fff001fed25 = 0x86;
    *(uint8_t*)0x7fff001fed24 = 0xdf;
    *(uint8_t*)0x7fff001fed23 = 0x58;
    *(uint8_t*)0x7fff001fed22 = 0xe3;
    *(uint8_t*)0x7fff001fed21 = 0xc9;
    *(uint64_t*)0x7fff001fed20 = v7481;

    // 0x141c9ac48: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x31;
    *(uint8_t*)0x7fff001fed2e = 0x9c;
    *(uint8_t*)0x7fff001fed2d = 0xa4;
    *(uint8_t*)0x7fff001fed2c = 0x31;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0x7e;
    *(uint8_t*)0x7fff001fed29 = 0xfd;
    *(uint64_t*)0x7fff001fed28 = v7561;

    // 0x141c9ac60: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7592;

    // 0x141c9aca4: mov dword ptr [r15 + r9], ecx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x1;

    // 0x141c9acba: mov qword ptr [r15 + rcx], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x21;
    *(uint8_t*)0x7fff001ff009 = 0x5d;
    *(uint64_t*)0x7fff001ff008 = v7673;

    // 0x141c9acda: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0xec;
    *(uint8_t*)0x7fff001fed96 = 0x88;
    *(uint8_t*)0x7fff001fed95 = 0x4e;
    *(uint8_t*)0x7fff001fed94 = 0x59;
    *(uint8_t*)0x7fff001fed93 = 0xf1;
    *(uint8_t*)0x7fff001fed92 = 0x51;
    *(uint8_t*)0x7fff001fed91 = 0x4e;
    *(uint64_t*)0x7fff001fed90 = v7722;

    // 0x141c9acec: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7744;

    // 0x141c9ad1f: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x46;
    *(uint8_t*)0x7fff001fed9e = 0xb3;
    *(uint8_t*)0x7fff001fed9d = 0xf4;
    *(uint8_t*)0x7fff001fed9c = 0xc3;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x38;
    *(uint8_t*)0x7fff001fed99 = 0x17;
    *(uint64_t*)0x7fff001fed98 = v7815;

    // 0x141c9ad6b: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7911;

    // 0x141c9ae80: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t616;
    *(uint8_t*)0x7fff001fedd6 = t617;
    *(uint8_t*)0x7fff001fedd5 = t618;
    *(uint8_t*)0x7fff001fedd4 = t619;
    *(uint8_t*)0x7fff001fedd3 = t620;
    *(uint8_t*)0x7fff001fedd2 = t621;
    *(uint8_t*)0x7fff001fedd1 = t622;
    *(uint64_t*)0x7fff001fedd0 = v8282;

    // 0x141c9af55: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t623;
    *(uint8_t*)0x7fff001fed76 = t624;
    *(uint8_t*)0x7fff001fed75 = t625;
    *(uint8_t*)0x7fff001fed74 = t626;
    *(uint8_t*)0x7fff001fed73 = t627;
    *(uint8_t*)0x7fff001fed72 = t628;
    *(uint8_t*)0x7fff001fed71 = t629;
    *(uint64_t*)0x7fff001fed70 = v8550;

    // 0x141c9afb4: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t630;
    *(uint8_t*)0x7fff001fedb6 = t631;
    *(uint8_t*)0x7fff001fedb5 = t632;
    *(uint8_t*)0x7fff001fedb4 = t633;
    *(uint8_t*)0x7fff001fedb3 = t634;
    *(uint8_t*)0x7fff001fedb2 = t635;
    *(uint8_t*)0x7fff001fedb1 = t636;
    *(uint64_t*)0x7fff001fedb0 = v8640;

    // 0x141c9afbf: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t630;
    *(uint8_t*)0x7fff001fee46 = t631;
    *(uint8_t*)0x7fff001fee45 = t632;
    *(uint8_t*)0x7fff001fee44 = t633;
    *(uint8_t*)0x7fff001fee43 = t634;
    *(uint8_t*)0x7fff001fee42 = t635;
    *(uint8_t*)0x7fff001fee41 = t636;
    *(uint64_t*)0x7fff001fee40 = v8640;

    // 0x141c9afc2: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t637;
    *(uint8_t*)0x7fff001fee4e = t638;
    *(uint8_t*)0x7fff001fee4d = t639;
    *(uint8_t*)0x7fff001fee4c = t640;
    *(uint8_t*)0x7fff001fee4b = t641;
    *(uint8_t*)0x7fff001fee4a = t642;
    *(uint8_t*)0x7fff001fee49 = t643;
    *(uint64_t*)0x7fff001fee48 = v8235;

    // 0x141c9afc6: mov qword ptr [rax + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t644;
    *(uint8_t*)0x7fff001fee76 = t645;
    *(uint8_t*)0x7fff001fee75 = t646;
    *(uint8_t*)0x7fff001fee74 = t647;
    *(uint8_t*)0x7fff001fee73 = t648;
    *(uint8_t*)0x7fff001fee72 = t649;
    *(uint8_t*)0x7fff001fee71 = t650;
    *(uint64_t*)0x7fff001fee70 = v8447;

    // 0x141c9afca: mov qword ptr [rax + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x7f;
    *(uint8_t*)0x7fff001fee8c = 0xff;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x1f;
    *(uint8_t*)0x7fff001fee89 = 0xf0;
    *(uint64_t*)0x7fff001fee88 = v8531;

    // 0x141c9afe3: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t651;
    *(uint8_t*)0x7fff001fedd6 = t652;
    *(uint8_t*)0x7fff001fedd5 = t653;
    *(uint8_t*)0x7fff001fedd4 = t654;
    *(uint8_t*)0x7fff001fedd3 = t655;
    *(uint8_t*)0x7fff001fedd2 = t656;
    *(uint8_t*)0x7fff001fedd1 = t657;
    *(uint64_t*)0x7fff001fedd0 = v8705;

    // 0x141c9aff9: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t658;
    *(uint8_t*)0x7fff001fee0e = t659;
    *(uint8_t*)0x7fff001fee0d = t660;
    *(uint8_t*)0x7fff001fee0c = t661;
    *(uint8_t*)0x7fff001fee0b = t662;
    *(uint8_t*)0x7fff001fee0a = t663;
    *(uint8_t*)0x7fff001fee09 = t664;
    *(uint64_t*)0x7fff001fee08 = v8730;

    // 0x141c9b081: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t665;
    *(uint8_t*)0x7fff001fed86 = t666;
    *(uint8_t*)0x7fff001fed85 = t667;
    *(uint8_t*)0x7fff001fed84 = t668;
    *(uint8_t*)0x7fff001fed83 = t669;
    *(uint8_t*)0x7fff001fed82 = t670;
    *(uint8_t*)0x7fff001fed81 = t671;
    *(uint64_t*)0x7fff001fed80 = v8855;

    // 0x141c9b0c5: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0xc7;
    *(uint8_t*)0x7fff001fede6 = 0x97;
    *(uint8_t*)0x7fff001fede5 = 0x58;
    *(uint8_t*)0x7fff001fede4 = 0x2c;
    *(uint8_t*)0x7fff001fede3 = 0x6e;
    *(uint8_t*)0x7fff001fede2 = 0xb6;
    *(uint8_t*)0x7fff001fede1 = 0x58;
    *(uint64_t*)0x7fff001fede0 = v8908;

    // 0x141c9b0f6: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t672;
    *(uint8_t*)0x7fff001fedde = t673;
    *(uint8_t*)0x7fff001feddd = t674;
    *(uint8_t*)0x7fff001feddc = t675;
    *(uint8_t*)0x7fff001feddb = t676;
    *(uint8_t*)0x7fff001fedda = t677;
    *(uint8_t*)0x7fff001fedd9 = t678;
    *(uint64_t*)0x7fff001fedd8 = v8963;

    // 0x141c9b118: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t679;
    *(uint8_t*)0x7fff001fee06 = t680;
    *(uint8_t*)0x7fff001fee05 = t681;
    *(uint8_t*)0x7fff001fee04 = t682;
    *(uint8_t*)0x7fff001fee03 = t683;
    *(uint8_t*)0x7fff001fee02 = t684;
    *(uint8_t*)0x7fff001fee01 = t685;
    *(uint64_t*)0x7fff001fee00 = v9016;

    // 0x141c9b13f: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9069;

    // 0x141c9b15b: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t686;
    *(uint8_t*)0x7fff001fed8e = t687;
    *(uint8_t*)0x7fff001fed8d = t688;
    *(uint8_t*)0x7fff001fed8c = t689;
    *(uint8_t*)0x7fff001fed8b = t690;
    *(uint8_t*)0x7fff001fed8a = t691;
    *(uint8_t*)0x7fff001fed89 = t692;
    *(uint64_t*)0x7fff001fed88 = v8819;

    // 0x141c9b18a: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9171;

    // 0x141c9b1a5: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t693;
    *(uint8_t*)0x7fff001fedce = t694;
    *(uint8_t*)0x7fff001fedcd = t695;
    *(uint8_t*)0x7fff001fedcc = t696;
    *(uint8_t*)0x7fff001fedcb = t697;
    *(uint8_t*)0x7fff001fedca = t698;
    *(uint8_t*)0x7fff001fedc9 = t699;
    *(uint64_t*)0x7fff001fedc8 = v9204;

    // 0x141c9b1b3: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9235;

    // 0x141c9b1e6: mov qword ptr [r12 + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t700;
    *(uint8_t*)0x7fff001fef2e = t701;
    *(uint8_t*)0x7fff001fef2d = t702;
    *(uint8_t*)0x7fff001fef2c = t703;
    *(uint8_t*)0x7fff001fef2b = t704;
    *(uint8_t*)0x7fff001fef2a = t705;
    *(uint8_t*)0x7fff001fef29 = t706;
    *(uint64_t*)0x7fff001fef28 = v9288;

    // 0x141c9b22f: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9365;

    // 0x141c9b25e: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t707;
    *(uint8_t*)0x7fff001fef3e = t708;
    *(uint8_t*)0x7fff001fef3d = t709;
    *(uint8_t*)0x7fff001fef3c = t710;
    *(uint8_t*)0x7fff001fef3b = t711;
    *(uint8_t*)0x7fff001fef3a = t712;
    *(uint8_t*)0x7fff001fef39 = t713;
    *(uint64_t*)0x7fff001fef38 = v9422;

    // 0x141c9b2fc: mov qword ptr [r10 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t714;
    *(uint8_t*)0x7fff001fef66 = t715;
    *(uint8_t*)0x7fff001fef65 = t716;
    *(uint8_t*)0x7fff001fef64 = t717;
    *(uint8_t*)0x7fff001fef63 = t718;
    *(uint8_t*)0x7fff001fef62 = t719;
    *(uint8_t*)0x7fff001fef61 = t720;
    *(uint64_t*)0x7fff001fef60 = v9605;

    // 0x141c9b32c: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t721;
    *(uint8_t*)0x7fff001fefb6 = t722;
    *(uint8_t*)0x7fff001fefb5 = t723;
    *(uint8_t*)0x7fff001fefb4 = t724;
    *(uint8_t*)0x7fff001fefb3 = t725;
    *(uint8_t*)0x7fff001fefb2 = t726;
    *(uint8_t*)0x7fff001fefb1 = t727;
    *(uint64_t*)0x7fff001fefb0 = v9702;

    // 0x141c9b355: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t728;
    *(uint8_t*)0x7fff001fefde = t729;
    *(uint8_t*)0x7fff001fefdd = t730;
    *(uint8_t*)0x7fff001fefdc = t731;
    *(uint8_t*)0x7fff001fefdb = t732;
    *(uint8_t*)0x7fff001fefda = t733;
    *(uint8_t*)0x7fff001fefd9 = t734;
    *(uint64_t*)0x7fff001fefd8 = v9747;

    // 0x14041baec: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xba;
    *(uint64_t*)0x7fff001fee38 = 0x14041baf1;

    // 0x14041baf9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xba;
    *(uint64_t*)0x7fff001feff8 = 0x14041bafd;

    // 0x140215de8: push r14
    *(uint8_t*)0x7fff001feff7 = t735;
    *(uint8_t*)0x7fff001feff6 = t736;
    *(uint8_t*)0x7fff001feff5 = t737;
    *(uint8_t*)0x7fff001feff4 = t738;
    *(uint8_t*)0x7fff001feff3 = t739;
    *(uint8_t*)0x7fff001feff2 = t740;
    *(uint8_t*)0x7fff001feff1 = t741;
    *(uint64_t*)0x7fff001feff0 = v9910;

    // 0x140215dea: push rsi
    *(uint8_t*)0x7fff001fefef = t742;
    *(uint8_t*)0x7fff001fefee = t743;
    *(uint8_t*)0x7fff001fefed = t744;
    *(uint8_t*)0x7fff001fefec = t745;
    *(uint8_t*)0x7fff001fefeb = t746;
    *(uint8_t*)0x7fff001fefea = t747;
    *(uint8_t*)0x7fff001fefe9 = t748;
    *(uint64_t*)0x7fff001fefe8 = v9918;

    // 0x140215deb: push rdi
    *(uint8_t*)0x7fff001fefe7 = t749;
    *(uint8_t*)0x7fff001fefe6 = t750;
    *(uint8_t*)0x7fff001fefe5 = t751;
    *(uint8_t*)0x7fff001fefe4 = t752;
    *(uint8_t*)0x7fff001fefe3 = t753;
    *(uint8_t*)0x7fff001fefe2 = t754;
    *(uint8_t*)0x7fff001fefe1 = t755;
    *(uint64_t*)0x7fff001fefe0 = v9950;

    // 0x140215dec: push rbx
    *(uint8_t*)0x7fff001fefdf = t756;
    *(uint8_t*)0x7fff001fefde = t757;
    *(uint8_t*)0x7fff001fefdd = t758;
    *(uint8_t*)0x7fff001fefdc = t759;
    *(uint8_t*)0x7fff001fefdb = t760;
    *(uint8_t*)0x7fff001fefda = t761;
    *(uint8_t*)0x7fff001fefd9 = t762;
    *(uint64_t*)0x7fff001fefd8 = v9948;

    // 0x140215e41: mov ecx, eax
    *(bytes<0>*)<sym> = t763;

    // 0x140215e43: and ecx, 0x7f
    *(bytes<0>*)<sym> = t764;

    // 0x140215e62: mov dword ptr [rsp + 0x28], edx
    *(uint8_t*)0x7fff001fefbb = t765;
    *(uint8_t*)0x7fff001fefba = t766;
    *(uint8_t*)0x7fff001fefb9 = t767;
    *(uint32_t*)0x7fff001fefb8 = t768;

    // 0x140215e6b: mov qword ptr [rsp + 0x20], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xef;
    *(uint64_t*)0x7fff001fefb0 = v10150;

    // 0x140215e78: call r10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x21;
    *(uint8_t*)0x7fff001fef89 = 0x5e;
    *(uint64_t*)0x7fff001fef88 = 0x140215e7b;

    // 0x9841cc8348e8e7ea: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t769;
    *(uint8_t*)0x1aa2a1766816370 = t769;

    // 0x9841cc8348e8e7ec: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t770;
    *(uint8_t*)0x1aa2a1766816370 = t770;

    // 0x9841cc8348e8e7ee: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t771;
    *(uint8_t*)0x1aa2a1766816370 = t771;

    // 0x9841cc8348e8e7f0: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t772;
    *(uint8_t*)0x1aa2a1766816370 = t772;

    // 0x9841cc8348e8e7f2: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t773;
    *(uint8_t*)0x1aa2a1766816370 = t773;

    // 0x9841cc8348e8e7f4: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t774;
    *(uint8_t*)0x1aa2a1766816370 = t774;

    // 0x9841cc8348e8e7f6: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t775;
    *(uint8_t*)0x1aa2a1766816370 = t775;

    // 0x9841cc8348e8e7f8: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t776;
    *(uint8_t*)0x1aa2a1766816370 = t776;

    // 0x9841cc8348e8e7fa: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t777;
    *(uint8_t*)0x1aa2a1766816370 = t777;

    // 0x9841cc8348e8e7fc: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t778;
    *(uint8_t*)0x1aa2a1766816370 = t778;

    // 0x9841cc8348e8e7fe: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t779;
    *(uint8_t*)0x1aa2a1766816370 = t779;

    // 0x9841cc8348e8e800: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t780;
    *(uint8_t*)0x1aa2a1766816370 = t780;

    // 0x9841cc8348e8e802: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t781;
    *(uint8_t*)0x1aa2a1766816370 = t781;

    // 0x9841cc8348e8e804: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t782;
    *(uint8_t*)0x1aa2a1766816370 = t782;

    // 0x9841cc8348e8e806: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t783;
    *(uint8_t*)0x1aa2a1766816370 = t783;

    // 0x9841cc8348e8e808: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t784;
    *(uint8_t*)0x1aa2a1766816370 = t784;

    // 0x9841cc8348e8e80a: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t785;
    *(uint8_t*)0x1aa2a1766816370 = t785;

    // 0x9841cc8348e8e80c: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t786;
    *(uint8_t*)0x1aa2a1766816370 = t786;

    // 0x9841cc8348e8e80e: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t787;
    *(uint8_t*)0x1aa2a1766816370 = t787;

    // 0x9841cc8348e8e810: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t788;
    *(uint8_t*)0x1aa2a1766816370 = t788;

    // 0x9841cc8348e8e812: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t789;
    *(uint8_t*)0x1aa2a1766816370 = t789;

    // 0x9841cc8348e8e814: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t790;
    *(uint8_t*)0x1aa2a1766816370 = t790;

    // 0x9841cc8348e8e816: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t791;
    *(uint8_t*)0x1aa2a1766816370 = t791;

    // 0x9841cc8348e8e818: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t792;
    *(uint8_t*)0x1aa2a1766816370 = t792;

    // 0x9841cc8348e8e81a: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t793;
    *(uint8_t*)0x1aa2a1766816370 = t793;

    // 0x9841cc8348e8e81c: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t794;
    *(uint8_t*)0x1aa2a1766816370 = t794;

    // 0x9841cc8348e8e81e: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t795;
    *(uint8_t*)0x1aa2a1766816370 = t795;

    // 0x9841cc8348e8e820: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t796;
    *(uint8_t*)0x1aa2a1766816370 = t796;

    // 0x9841cc8348e8e822: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t797;
    *(uint8_t*)0x1aa2a1766816370 = t797;

    // 0x9841cc8348e8e824: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t798;
    *(uint8_t*)0x1aa2a1766816370 = t798;

    // 0x9841cc8348e8e826: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t799;
    *(uint8_t*)0x1aa2a1766816370 = t799;

    // 0x9841cc8348e8e828: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t800;
    *(uint8_t*)0x1aa2a1766816370 = t800;

    // 0x9841cc8348e8e82a: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t801;
    *(uint8_t*)0x1aa2a1766816370 = t801;

    // 0x9841cc8348e8e82c: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t802;
    *(uint8_t*)0x1aa2a1766816370 = t802;

    // 0x9841cc8348e8e82e: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t803;
    *(uint8_t*)0x1aa2a1766816370 = t803;

    // 0x9841cc8348e8e830: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t804;
    *(uint8_t*)0x1aa2a1766816370 = t804;

    // 0x9841cc8348e8e832: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t805;
    *(uint8_t*)0x1aa2a1766816370 = t805;

    // 0x9841cc8348e8e834: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t806;
    *(uint8_t*)0x1aa2a1766816370 = t806;

    // 0x9841cc8348e8e836: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t807;
    *(uint8_t*)0x1aa2a1766816370 = t807;

    // 0x9841cc8348e8e838: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t808;
    *(uint8_t*)0x1aa2a1766816370 = t808;

    // 0x9841cc8348e8e83a: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t809;
    *(uint8_t*)0x1aa2a1766816370 = t809;
```
