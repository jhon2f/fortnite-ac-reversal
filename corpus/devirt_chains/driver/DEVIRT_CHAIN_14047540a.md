# Devirtualized pseudocode — chain driver_14047540a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047540a` |
| seed | `0x4424df8216dd361f` |
| insns_emulated | `1498` |
| expected_insns | `1354` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1317 |
| raw mem_writes | 1953 |
| stmts after lifting | 3270 |
| constant-only writes before fold | 1715 |
| constant-only writes after fold  | 1715 |
| byte-stores coalesced | 214 |
| stmts killed by DCE | 1018 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x21ad7d4647644a01
   r13 = 0x0
   rsp = 0x7fff001fee10
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v2805 * v2792)
    t2 = (v2824 & v2822)
    t3 = (0x2 + v2807)
    t4 = (v2844 & v2822)
    t5 = (v2807 >> 0x2a)
    t6 = zext<?>(v2879)
    t7 = zext<?>(v2882)
    t8 = (v2883 << 0x2a)
    t9 = (v2891 | v2846)
   t10 = (v2980 - v2898)
   t11 = (v3090 * v3073)
   t12 = (v3103 ^ v3101)
   t13 = (v3107 * v3101)
   t14 = (v3118 >> 0x3c)
   t15 = (v3127 >> 0x20)
   t16 = (v3129 >> (zext<64>(extract<7:0>(v3120)) & 0x3f))
   t17 = (v3136 ^ v3114)
   t18 = (v3152 ^ v3150)
   t19 = (v3154 * v3150)
   t20 = (v3165 >> 0x3c)
   t21 = (v3174 >> 0x20)
   t22 = (v3176 >> (zext<64>(extract<7:0>(v3167)) & 0x3f))
   t23 = (v3143 * v3101)
   t24 = (v3183 ^ v3161)
   t25 = (v3194 * v3150)
   t26 = (v3201 ^ v3190)
   t27 = concat(0x0, ((v3240 == 0) ? 0x1 : 0x0))
   t28 = (v3272 ^ v3259)
   t29 = (v3274 * v3259)
   t30 = (v3285 >> 0x3c)
   t31 = (v3294 >> 0x20)
   t32 = (v3296 >> (zext<64>(extract<7:0>(v3287)) & 0x3f))
   t33 = (v3303 ^ v3281)
   t34 = (v3310 * v3259)
   t35 = (v3317 ^ v3190)
   t36 = concat(0x0, ((v3361 == 0) ? 0x1 : 0x0))
   t37 = concat(0x0, ((v3361 == 1) ? 0x1 : 0x0))
   t38 = (v3387 ^ v3385)
   t39 = (v3389 * v3385)
   t40 = (v3400 >> 0x3c)
   t41 = (v3409 >> 0x20)
   t42 = (v3411 >> (zext<64>(extract<7:0>(v3402)) & 0x3f))
   t43 = (v3418 ^ v3396)
   t44 = (v3425 * v3385)
   t45 = (v3432 ^ v3190)
   t46 = concat(0x0, ((v3465 == 0) ? 0x1 : 0x0))
   t47 = concat(0x0, ((v3465 == 1) ? 0x1 : 0x0))
   t48 = (v3508 ^ v3506)
   t49 = (v3510 * v3506)
   t50 = (v3521 >> 0x3c)
   t51 = (v3530 >> 0x20)
   t52 = (v3532 >> (zext<64>(extract<7:0>(v3523)) & 0x3f))
   t53 = (v3539 ^ v3517)
   t54 = (v3555 ^ v3553)
   t55 = (v3559 * v3553)
   t56 = (v3570 >> 0x3c)
   t57 = (v3579 >> 0x20)
   t58 = (v3581 >> (zext<64>(extract<7:0>(v3572)) & 0x3f))
   t59 = (v3546 * v3506)
   t60 = (v3588 ^ v3566)
   t61 = (v3599 * v3553)
   t62 = (v3595 ^ v3606)
   t63 = concat(0x0, ((v3647 == 0) ? 0x1 : 0x0))
   t64 = concat(extract<63:8>(v2055), ((v3647 == 1) ? 0x1 : 0x0))
   t65 = (v3681 ^ v3668)
   t66 = (v3683 * v3668)
   t67 = (v3694 >> 0x3c)
   t68 = (v3703 >> 0x20)
   t69 = (v3705 >> (zext<64>(extract<7:0>(v3696)) & 0x3f))
   t70 = (v3712 ^ v3690)
   t71 = (v3719 * v3668)
   t72 = (v3726 ^ v3630)
   t73 = concat(0x0, ((v3772 == 0) ? 0x1 : 0x0))
   t74 = concat(0x0, ((v3772 == 1) ? 0x1 : 0x0))
   t75 = (v3791 ^ v3789)
   t76 = (v3793 * v3789)
   t77 = (v3804 >> 0x3c)
   t78 = (v3813 >> 0x20)
   t79 = (v3815 >> (zext<64>(extract<7:0>(v3806)) & 0x3f))
   t80 = (v3822 ^ v3800)
   t81 = (v3829 * v3789)
   t82 = zext<?>(v3840)
   t83 = concat(extract<63:8>(v3841), (((v3647 == 1) ? 0x1 : 0x0) & ((v3772 == 1) ? 0x1 : 0x0)))
   t84 = concat(extract<63:8>(v3841), ((((v3647 == 1) ? 0x1 : 0x0) & ((v3772 == 1) ? 0x1 : 0x0)) & 0x1))
   t85 = (v3836 ^ v3737)
   t86 = concat(0x0, ((v3886 == 0) ? 0x1 : 0x0))
   t87 = concat(0x0, ((v3886 == 1) ? 0x1 : 0x0))
   t88 = (v3907 ^ v3905)
   t89 = (v3909 * v3905)
   t90 = (v3920 >> 0x3c)
   t91 = (v3929 >> 0x20)
   t92 = (v3931 >> (zext<64>(extract<7:0>(v3922)) & 0x3f))
   t93 = (v3938 ^ v3916)
   t94 = (v3954 ^ v3952)
   t95 = (v3956 * v3952)
   t96 = (v3967 >> 0x3c)
   t97 = (v3976 >> 0x20)
   t98 = (v3978 >> (zext<64>(extract<7:0>(v3969)) & 0x3f))
   t99 = (v3945 * v3905)
  t100 = (v3985 ^ v3963)
  t101 = (v3996 * v3952)
  t102 = (v4003 ^ v3992)
  t103 = (v4018 ^ v4016)
  t104 = (v4031 * v4016)
  t105 = (v4042 >> 0x3c)
  t106 = (v4051 >> 0x20)
  t107 = (v4053 >> (zext<64>(extract<7:0>(v4044)) & 0x3f))
  t108 = (v4067 ^ v4007)
  t109 = (v4060 ^ v4038)
  t110 = (v4076 * v4016)
  t111 = (v4083 ^ v4014)
  t112 = (v4105 ^ v4087)
  t113 = (v4107 | v4069)
  t114 = (v3903 ^ v4121)
  t115 = (v4123 * v4121)
  t116 = (v4134 >> 0x3c)
  t117 = (v4143 >> 0x20)
  t118 = (v4145 >> (zext<64>(extract<7:0>(v4136)) & 0x3f))
  t119 = (v4152 ^ v4130)
  t120 = (v4159 * v4121)
  t121 = (v4166 ^ v4014)
  t122 = (v4177 ^ v4170)
  t123 = zext<?>(v4187)
  t124 = zext<?>(v4190)
  t125 = (v4179 | v4114)
  t126 = concat(0x0, ((v4236 == 1) ? 0x1 : 0x0))
  t127 = concat(0x0, (((v3886 == 1) ? 0x1 : 0x0) & ((v3647 == 1) ? 0x1 : 0x0)))
  t128 = concat(0x0, ((((v3886 == 1) ? 0x1 : 0x0) & ((v3647 == 1) ? 0x1 : 0x0)) & 0x1))
  t129 = zext<?>(v4266)
  t130 = zext<?>(v4269)
  t131 = (v4324 | v4270)
  t132 = concat(0x0, (((v3465 == 1) ? 0x1 : 0x0) & ((v3240 == 1) ? 0x1 : 0x0)))
  t133 = concat(0x0, ((((v3465 == 1) ? 0x1 : 0x0) & ((v3240 == 1) ? 0x1 : 0x0)) & v2977))
  t134 = zext<?>(v4366)
  t135 = zext<?>(v4369)
  t136 = zext<?>(v4390)
  t137 = zext<?>(v4404)
  t138 = (v4434 | v4370)
  t139 = (v4450 * v4448)
  t140 = extract<127:64>((zext<?>(v4450) * 0x67ddf2a2fdf23462))
  t141 = (v4470 * v4441)
  t142 = (v4468 + v4472)
  t143 = (v4486 | v4493)
  t144 = (v4495 | v3888)
  t145 = (v4516 * v4509)
  t146 = (v4524 * v4522)
  t147 = extract<127:64>((zext<?>(v4524) * 0xd658c9268c8290be))
  t148 = (v4542 + v4518)
  t149 = (v4552 * v4441)
  t150 = (v4560 * v4558)
  t151 = extract<127:64>((zext<?>(v4560) * 0x435a70edd991ace4))
  t152 = (v4569 + v4554)
  t153 = (v4581 * v4579)
  t154 = extract<127:64>((zext<?>(v4581) * 0x1be452260f7d752))
  t155 = (v4592 * v4509)
  t156 = (v4590 + v4594)
  t157 = (v4606 * v4441)
  t158 = (v4614 * v4612)
  t159 = extract<127:64>((zext<?>(v4614) * 0xa345a6051b244796))
  t160 = (v4617 + v4608)
  t161 = (v4616 + v4671)
  t162 = ((v4692 + v4621) + zext<?>(v4675))
  t163 = (v4713 + v4588)
  t164 = ((v4734 + v4598) + zext<?>(v4717))
  t165 = (v4755 + v4567)
  t166 = ((v4776 + v4571) + zext<?>(v4759))
  t167 = (v4797 + v4526)
  t168 = ((v4818 + v4544) + zext<?>(v4801))
  t169 = (v4839 + v4452)
  t170 = ((v4860 + v4476) + zext<?>(v4843))
  t171 = (v4881 | v3888)
  t172 = (v4888 | v3649)
  t173 = (v4920 * v4913)
  t174 = (v4926 + v4922)
  t175 = (v4966 | v4973)
  t176 = (v4975 | v4953)
  t177 = (v4991 | v4993)
  t178 = (v4995 | v4982)
  t179 = (v5009 * v5002)
  t180 = (v5015 + v5011)
  t181 = concat(0x0, (((v3361 == 0) ? 0x1 : 0x0) | ((v3240 == 0) ? 0x1 : 0x0)))
  t182 = concat(0x0, (((v3465 == 0) ? 0x1 : 0x0) | (((v3361 == 0) ? 0x1 : 0x0) | ((v3240 == 0) ? 0x1 : 0x0))))
  t183 = concat(0x0, ((((v3465 == 0) ? 0x1 : 0x0) | (((v3361 == 0) ? 0x1 : 0x0) | ((v3240 == 0) ? 0x1 : 0x0))) & 0x38))
  t184 = (v5064 | v4993)
  t185 = zext<?>(v5085)
  t186 = (v5086 | v5066)
  t187 = (v5095 * v5088)
  t188 = (v5101 + v5097)
  t189 = (v4936 * 0x600000000400)
  t190 = (v5017 * v2057)
  t191 = (v5126 ^ v2055)
  t192 = zext<?>(v6660)
  t193 = concat(extract<63:8>(v6661), (((v3361 == 1) ? 0x1 : 0x0) & ((v3240 == 1) ? 0x1 : 0x0)))
  t194 = concat(extract<63:8>(v6661), ((((v3361 == 1) ? 0x1 : 0x0) & ((v3240 == 1) ? 0x1 : 0x0)) & 0x1))
  t195 = zext<?>(v6678)
  t196 = zext<?>(v6683)
  t197 = (v6704 ^ v6702)
  t198 = (v6706 * v6702)
  t199 = (v6717 >> 0x3c)
  t200 = (v6726 >> 0x20)
  t201 = (v6728 >> (zext<64>(extract<7:0>(v6719)) & 0x3f))
  t202 = (v6735 ^ v6713)
  t203 = (v6742 * v6702)
  t204 = (v6749 ^ v3190)
  t205 = (v6815 - v6807)
  t206 = (v6825 + v6817)
  t207 = (v6827 * v6684)
  t208 = (v6835 + v6807)
  t209 = (v6849 ^ v6847)
  t210 = (v6851 * v6847)
  t211 = (v6862 >> 0x3c)
  t212 = (v6871 >> 0x20)
  t213 = (v6873 >> (zext<64>(extract<7:0>(v6864)) & 0x3f))
  t214 = (v6880 ^ v6858)
  t215 = (v6887 * v6847)
  t216 = (v6894 ^ v3630)
  t217 = (v6916 - v6839)
  t218 = (v6930 - v6839)
  t219 = (v6932 - v6926)
  t220 = (v6948 + v6940)
  t221 = (v6950 * v4191)
  t222 = (v6926 + v6958)
  t223 = (v6962 + v6839)
  t224 = (v6972 - v6964)
  t225 = (v6988 ^ v6986)
  t226 = (v6990 * v6986)
  t227 = (v7001 >> 0x3c)
  t228 = (v7010 >> 0x20)
  t229 = (v7012 >> (zext<64>(extract<7:0>(v7003)) & 0x3f))
  t230 = (v7019 ^ v6997)
  t231 = (v7026 * v6986)
  t232 = (v7033 ^ v4014)
  t233 = (v7055 - v6839)
  t234 = (v7057 - v6926)
  t235 = (v7065 - v6958)
  t236 = (v6964 + v5199)
  t237 = (v7105 + v7097)
  t238 = (v7127 * v7129)
  t239 = (v7186 * v7129)
  t240 = (v7330 & v7311)
  t241 = (v7322 + v7272)
  t242 = (v7339 & v7311)
  t243 = zext<?>(v7382)
  t244 = zext<?>(v7399)
  t245 = zext<?>(v7424)
  t246 = (v7425 << 0x2a)
  t247 = (v7433 | v7354)
  t248 = (v7440 >>a 0x27)
  t249 = (v7495 * v7497)
  t250 = (v7499 & 0xffffffffffffff00)
  t251 = (v7503 | v7510)
  t252 = (v7519 * v7512)
  t253 = (v7525 * v7512)
  t254 = (v7447 + v7188)
  t255 = (v7188 - v7541)
  t256 = (v7521 + v7545)
  t257 = (v7527 + v7545)
  t258 = (v7567 - v7563)
  t259 = (v7575 * v6684)
  t260 = (v7598 + v7545)
  t261 = (v7606 - v7563)
  t262 = (v7614 - v7583)
  t263 = (v7630 + v7622)
  t264 = (v7640 * v7497)
  t265 = (v7497 + v7545)
  t266 = (v7642 + v7545)
  t267 = (v7541 + v7131)
  t268 = (v7646 - v7563)
  t269 = (v7654 - v7563)
  t270 = (v7662 + v7563)
  t271 = (v7670 - v7583)
  t272 = (v7678 - v7583)
  t273 = (v7686 + v7583)
  t274 = (v7694 - v7720)
  t275 = (v7702 - v7720)
  t276 = (v7710 + v7720)
  t277 = (v7724 * v7748)
  t278 = (v7732 - v7750)
  t279 = (v7740 + v7750)
  t280 = (v7878 - v7897)
  t281 = (v7911 * v7897)
  t282 = (v7913 - v7907)
  t283 = (v7925 + v7907)
  t284 = (v7937 * v7897)
  t285 = (v7939 - v7929)
  t286 = (v7929 + v7897)
  t287 = -(v7929)
  t288 = (v7943 * v7961)
  t289 = (v7951 + v7963)
  t290 = (v7975 - v7897)
  t291 = (v7977 + v7985)
  t292 = (v7987 - v7963)
  t293 = (v7953 - v7963)
  t294 = (v7967 + v8013)
  t295 = (v8003 - v8013)
  t296 = (v8033 * v7897)
  t297 = (v8035 + v8025)
  t298 = (v8025 * v7748)
  t299 = (v8017 + v8047)
  t300 = (v8039 - v8047)
  t301 = (v8166 * v8162)
  t302 = (v8172 * v8162)
  t303 = (v8168 + v7985)
  t304 = (v8186 * v7985)
  t305 = (v8188 + v8174)
  t306 = (v8192 * v7961)
  t307 = (v8178 + v8200)
  t308 = (v8174 - v8200)
  t309 = (v8222 | v8011)
  t310 = (v8226 * v8214)
  t311 = (v8206 + v8235)
  t312 = (v8235 + v8160)
  t313 = (v8257 - v8247)
  t314 = -(v8476)
  t315 = (v8500 * v8476)
  t316 = (v8502 - v8496)
  t317 = (v8514 + v8496)
  t318 = (v8526 * v8476)
  t319 = (v8476 + v8518)
  t320 = (v8528 - v8518)
  t321 = (v8540 * v8204)
  t322 = (v8532 + v8548)
  t323 = (v8548 + v8518)
  t324 = -(v8560)
  t325 = (v8568 * v5066)
  t326 = (v8576 + v8552)
  t327 = (v8608 | v7561)
  t328 = -(v8619)
  t329 = (v8633 * v8619)
  t330 = (v8635 - v8629)
  t331 = (v8639 * v8610)
  t332 = (v8610 | v8233)
  t333 = (v8769 * v8771)
  t334 = (v8771 - v8777)
  t335 = (v8773 - v8777)
  t336 = (v8779 + v8795)
  t337 = (v8667 * v8797)
  t338 = (v8787 - v8805)
  t339 = (v8809 + v8795)
  t340 = (v8797 - v8805)
  t341 = (v8805 + v7878)
  t342 = (v8817 * v8224)
  t343 = (v8825 - v8841)
  t344 = (v8833 + v8841)
  t345 = (v9016 + v8629)
  t346 = (v9018 + v8619)
  t347 = -(v9018)
  t348 = (v9038 - v9026)
  t349 = (v9042 + v5181)
  t350 = (v9028 + v9058)
  t351 = (v9040 - v9058)
  t352 = (v9070 * v9080)
  t353 = (v9087 + v9062)
  t354 = (v9142 | v4370)
  t355 = (v9387 + v6753)
  t356 = (v9403 + v6898)
  t357 = (v9395 * v9413)
  t358 = (v9381 - v9415)
  t359 = (v9405 + v9419)
  t360 = (v9427 * v9443)
  t361 = (v9435 - v9445)
  t362 = (v9451 - v9449)
  t363 = (v9467 + v9459)
  t364 = (v9483 + v9415)
  t365 = (v9491 + v9445)
  t366 = (v9507 + v9499)
  t367 = (v9572 + v7037)
  t368 = (v9675 * v9413)
  t369 = (v9665 - v9683)
  t370 = (v9695 + v9687)
  t371 = (v9687 - v9705)
  t372 = (v9717 + v9709)
  t373 = (v9719 * v9443)
  t374 = (v9709 - v9727)
  t375 = (v9739 + v9731)
  t376 = (v9761 + v9683)
  t377 = (v9769 + v9705)
  t378 = (v9777 + v7119)
  t379 = (v9785 + v9727)
  t380 = (v9793 + v9608)
  t381 = (v9899 * v10114)
  t382 = (v10120 >> 0x20)
  t383 = (v10129 >> 0x3c)
  t384 = (v10122 >> (zext<64>(extract<7:0>(v10131)) & 0x3f))
  t385 = (v10138 ^ v10116)
  t386 = (v10147 * v10114)
  t387 = (v10154 ^ v10110)
  t388 = (v10165 * v10158)
  t389 = (v10171 ^ v10167)
  t390 = concat(extract<63:8>(v10173), 0x0)
  t391 = concat(extract<63:8>(v10173), 0x8)
  t392 = extract<63:56>(v2048)
  t393 = extract<55:48>(v2048)
  t394 = extract<47:40>(v2048)
  t395 = extract<39:32>(v2048)
  t396 = extract<31:24>(v2048)
  t397 = extract<23:16>(v2048)
  t398 = extract<15:8>(v2048)
  t399 = extract<63:56>(v2050)
  t400 = extract<55:48>(v2050)
  t401 = extract<47:40>(v2050)
  t402 = extract<39:32>(v2050)
  t403 = extract<31:24>(v2050)
  t404 = extract<23:16>(v2050)
  t405 = extract<15:8>(v2050)
  t406 = extract<63:56>(v2054)
  t407 = extract<55:48>(v2054)
  t408 = extract<47:40>(v2054)
  t409 = extract<39:32>(v2054)
  t410 = extract<31:24>(v2054)
  t411 = extract<23:16>(v2054)
  t412 = extract<15:8>(v2054)
  t413 = extract<63:56>(v2058)
  t414 = extract<55:48>(v2058)
  t415 = extract<47:40>(v2058)
  t416 = extract<39:32>(v2058)
  t417 = extract<31:24>(v2058)
  t418 = extract<23:16>(v2058)
  t419 = extract<15:8>(v2058)
  t420 = extract<63:56>(v2056)
  t421 = extract<55:48>(v2056)
  t422 = extract<47:40>(v2056)
  t423 = extract<39:32>(v2056)
  t424 = extract<31:24>(v2056)
  t425 = extract<23:16>(v2056)
  t426 = extract<15:8>(v2056)
  t427 = extract<63:56>(v2051)
  t428 = extract<55:48>(v2051)
  t429 = extract<47:40>(v2051)
  t430 = extract<39:32>(v2051)
  t431 = extract<31:24>(v2051)
  t432 = extract<23:16>(v2051)
  t433 = extract<15:8>(v2051)
  t434 = extract<63:56>(v2053)
  t435 = extract<55:48>(v2053)
  t436 = extract<47:40>(v2053)
  t437 = extract<39:32>(v2053)
  t438 = extract<31:24>(v2053)
  t439 = extract<23:16>(v2053)
  t440 = extract<15:8>(v2053)
  t441 = extract<63:56>(v2055)
  t442 = extract<55:48>(v2055)
  t443 = extract<47:40>(v2055)
  t444 = extract<39:32>(v2055)
  t445 = extract<31:24>(v2055)
  t446 = extract<23:16>(v2055)
  t447 = extract<15:8>(v2055)
  t448 = extract<63:56>(v2057)
  t449 = extract<55:48>(v2057)
  t450 = extract<47:40>(v2057)
  t451 = extract<39:32>(v2057)
  t452 = extract<31:24>(v2057)
  t453 = extract<23:16>(v2057)
  t454 = extract<15:8>(v2057)
  t455 = extract<63:56>(v2403)
  t456 = extract<55:48>(v2403)
  t457 = extract<47:40>(v2403)
  t458 = extract<39:32>(v2403)
  t459 = extract<31:24>(v2403)
  t460 = extract<23:16>(v2403)
  t461 = extract<15:8>(v2403)
  t462 = extract<63:56>(v2059)
  t463 = extract<55:48>(v2059)
  t464 = extract<47:40>(v2059)
  t465 = extract<39:32>(v2059)
  t466 = extract<31:24>(v2059)
  t467 = extract<23:16>(v2059)
  t468 = extract<15:8>(v2059)
  t469 = extract<63:56>(v2049)
  t470 = extract<55:48>(v2049)
  t471 = extract<47:40>(v2049)
  t472 = extract<39:32>(v2049)
  t473 = extract<31:24>(v2049)
  t474 = extract<23:16>(v2049)
  t475 = extract<15:8>(v2049)
  t476 = extract<63:56>(v2792)
  t477 = extract<55:48>(v2792)
  t478 = extract<47:40>(v2792)
  t479 = extract<39:32>(v2792)
  t480 = extract<31:24>(v2792)
  t481 = extract<23:16>(v2792)
  t482 = extract<15:8>(v2792)
  t483 = extract<63:56>(v2807)
  t484 = extract<55:48>(v2807)
  t485 = extract<47:40>(v2807)
  t486 = extract<39:32>(v2807)
  t487 = extract<31:24>(v2807)
  t488 = extract<23:16>(v2807)
  t489 = extract<15:8>(v2807)
  t490 = extract<63:56>(v2826)
  t491 = extract<55:48>(v2826)
  t492 = extract<47:40>(v2826)
  t493 = extract<39:32>(v2826)
  t494 = extract<31:24>(v2826)
  t495 = extract<23:16>(v2826)
  t496 = extract<15:8>(v2826)
  t497 = extract<63:56>(v2853)
  t498 = extract<55:48>(v2853)
  t499 = extract<47:40>(v2853)
  t500 = extract<39:32>(v2853)
  t501 = extract<31:24>(v2853)
  t502 = extract<23:16>(v2853)
  t503 = extract<15:8>(v2853)
  t504 = (v2846 - v2826)
  t505 = extract<31:0>(v2853)
  t506 = (v2879 + zext<?>(v2873))
  t507 = extract<63:56>(v2898)
  t508 = extract<55:48>(v2898)
  t509 = extract<47:40>(v2898)
  t510 = extract<39:32>(v2898)
  t511 = extract<31:24>(v2898)
  t512 = extract<23:16>(v2898)
  t513 = extract<15:8>(v2898)
  t514 = extract<63:56>(v2990)
  t515 = extract<55:48>(v2990)
  t516 = extract<47:40>(v2990)
  t517 = extract<39:32>(v2990)
  t518 = extract<31:24>(v2990)
  t519 = extract<23:16>(v2990)
  t520 = extract<15:8>(v2990)
  t521 = extract<63:56>(v3073)
  t522 = extract<55:48>(v3073)
  t523 = extract<47:40>(v3073)
  t524 = extract<39:32>(v3073)
  t525 = extract<31:24>(v3073)
  t526 = extract<23:16>(v3073)
  t527 = extract<15:8>(v3073)
  t528 = (v3218 - v3225)
  t529 = extract<63:56>(v3105)
  t530 = extract<55:48>(v3105)
  t531 = extract<47:40>(v3105)
  t532 = extract<39:32>(v3105)
  t533 = extract<31:24>(v3105)
  t534 = extract<23:16>(v3105)
  t535 = extract<15:8>(v3105)
  t536 = extract<63:56>(v3190)
  t537 = extract<55:48>(v3190)
  t538 = extract<47:40>(v3190)
  t539 = extract<39:32>(v3190)
  t540 = extract<31:24>(v3190)
  t541 = extract<23:16>(v3190)
  t542 = extract<15:8>(v3190)
  t543 = (v3321 - v3339)
  t544 = extract<31:0>(v3376)
  t545 = (v3436 - v3443)
  t546 = (v3623 - v3632)
  t547 = extract<63:56>(v3557)
  t548 = extract<55:48>(v3557)
  t549 = extract<47:40>(v3557)
  t550 = extract<39:32>(v3557)
  t551 = extract<31:24>(v3557)
  t552 = extract<23:16>(v3557)
  t553 = extract<15:8>(v3557)
  t554 = extract<63:56>(v3630)
  t555 = extract<55:48>(v3630)
  t556 = extract<47:40>(v3630)
  t557 = extract<39:32>(v3630)
  t558 = extract<31:24>(v3630)
  t559 = extract<23:16>(v3630)
  t560 = extract<15:8>(v3630)
  t561 = (v3730 - v3750)
  t562 = extract<31:0>(v3662)
  t563 = (v3857 - v3864)
  t564 = extract<63:56>(v3903)
  t565 = extract<55:48>(v3903)
  t566 = extract<47:40>(v3903)
  t567 = extract<39:32>(v3903)
  t568 = extract<31:24>(v3903)
  t569 = extract<23:16>(v3903)
  t570 = extract<15:8>(v3903)
  t571 = extract<63:56>(v4014)
  t572 = extract<55:48>(v4014)
  t573 = extract<47:40>(v4014)
  t574 = extract<39:32>(v4014)
  t575 = extract<31:24>(v4014)
  t576 = extract<23:16>(v4014)
  t577 = extract<15:8>(v4014)
  t578 = ((((v3647 == 1) ? 0x1 : 0x0) & ((v3772 == 1) ? 0x1 : 0x0)) & 0x1)
  t579 = zext<?>(v4186)
  t580 = (v4187 & extract<31:0>(v3901))
  t581 = extract<63:56>(v4191)
  t582 = extract<55:48>(v4191)
  t583 = extract<47:40>(v4191)
  t584 = extract<39:32>(v4191)
  t585 = extract<31:24>(v4190)
  t586 = extract<23:16>(v4190)
  t587 = extract<15:8>(v4190)
  t588 = ((((v3886 == 1) ? 0x1 : 0x0) & ((v3647 == 1) ? 0x1 : 0x0)) & 0x1)
  t589 = zext<?>(v4265)
  t590 = (extract<31:0>(v3787) & v4266)
  t591 = extract<63:56>(v4331)
  t592 = extract<55:48>(v4331)
  t593 = extract<47:40>(v4331)
  t594 = extract<39:32>(v4331)
  t595 = extract<31:24>(v4331)
  t596 = extract<23:16>(v4331)
  t597 = extract<15:8>(v4331)
  t598 = ((((v3465 == 1) ? 0x1 : 0x0) & ((v3240 == 1) ? 0x1 : 0x0)) & v2977)
  t599 = zext<?>(v4365)
  t600 = (v4366 & extract<31:0>(v3376))
  t601 = extract<63:56>(v4370)
  t602 = extract<55:48>(v4370)
  t603 = extract<47:40>(v4370)
  t604 = extract<39:32>(v4370)
  t605 = extract<31:24>(v4369)
  t606 = extract<23:16>(v4369)
  t607 = extract<15:8>(v4369)
  t608 = extract<31:0>(v4388)
  t609 = extract<63:56>(v4391)
  t610 = extract<55:48>(v4391)
  t611 = extract<47:40>(v4391)
  t612 = extract<39:32>(v4391)
  t613 = (extract<31:0>(v4388) | 0x139d5839)
  t614 = extract<63:56>(v4452)
  t615 = extract<55:48>(v4452)
  t616 = extract<47:40>(v4452)
  t617 = extract<39:32>(v4452)
  t618 = extract<31:24>(v4452)
  t619 = extract<23:16>(v4452)
  t620 = extract<15:8>(v4452)
  t621 = extract<63:56>(v4526)
  t622 = extract<55:48>(v4526)
  t623 = extract<47:40>(v4526)
  t624 = extract<39:32>(v4526)
  t625 = extract<31:24>(v4526)
  t626 = extract<23:16>(v4526)
  t627 = extract<15:8>(v4526)
  t628 = extract<63:56>(v4673)
  t629 = extract<55:48>(v4673)
  t630 = extract<47:40>(v4673)
  t631 = extract<39:32>(v4673)
  t632 = extract<31:24>(v4673)
  t633 = extract<23:16>(v4673)
  t634 = extract<15:8>(v4673)
  t635 = extract<63:56>(v4694)
  t636 = extract<55:48>(v4694)
  t637 = extract<47:40>(v4694)
  t638 = extract<39:32>(v4694)
  t639 = extract<31:24>(v4694)
  t640 = extract<23:16>(v4694)
  t641 = extract<15:8>(v4694)
  t642 = extract<63:56>(v4715)
  t643 = extract<55:48>(v4715)
  t644 = extract<47:40>(v4715)
  t645 = extract<39:32>(v4715)
  t646 = extract<31:24>(v4715)
  t647 = extract<23:16>(v4715)
  t648 = extract<15:8>(v4715)
  t649 = extract<63:56>(v4736)
  t650 = extract<55:48>(v4736)
  t651 = extract<47:40>(v4736)
  t652 = extract<39:32>(v4736)
  t653 = extract<31:24>(v4736)
  t654 = extract<23:16>(v4736)
  t655 = extract<15:8>(v4736)
  t656 = extract<63:56>(v4757)
  t657 = extract<55:48>(v4757)
  t658 = extract<47:40>(v4757)
  t659 = extract<39:32>(v4757)
  t660 = extract<31:24>(v4757)
  t661 = extract<23:16>(v4757)
  t662 = extract<15:8>(v4757)
  t663 = extract<63:56>(v4778)
  t664 = extract<55:48>(v4778)
  t665 = extract<47:40>(v4778)
  t666 = extract<39:32>(v4778)
  t667 = extract<31:24>(v4778)
  t668 = extract<23:16>(v4778)
  t669 = extract<15:8>(v4778)
  t670 = extract<63:56>(v4799)
  t671 = extract<55:48>(v4799)
  t672 = extract<47:40>(v4799)
  t673 = extract<39:32>(v4799)
  t674 = extract<31:24>(v4799)
  t675 = extract<23:16>(v4799)
  t676 = extract<15:8>(v4799)
  t677 = extract<63:56>(v4820)
  t678 = extract<55:48>(v4820)
  t679 = extract<47:40>(v4820)
  t680 = extract<39:32>(v4820)
  t681 = extract<31:24>(v4820)
  t682 = extract<23:16>(v4820)
  t683 = extract<15:8>(v4820)
  t684 = extract<63:56>(v4841)
  t685 = extract<55:48>(v4841)
  t686 = extract<47:40>(v4841)
  t687 = extract<39:32>(v4841)
  t688 = extract<31:24>(v4841)
  t689 = extract<23:16>(v4841)
  t690 = extract<15:8>(v4841)
  t691 = extract<63:56>(v4862)
  t692 = extract<55:48>(v4862)
  t693 = extract<47:40>(v4862)
  t694 = extract<39:32>(v4862)
  t695 = extract<31:24>(v4862)
  t696 = extract<23:16>(v4862)
  t697 = extract<15:8>(v4862)
  t698 = extract<63:56>(v5066)
  t699 = extract<55:48>(v5066)
  t700 = extract<47:40>(v5066)
  t701 = extract<39:32>(v5066)
  t702 = extract<31:24>(v5066)
  t703 = extract<23:16>(v5066)
  t704 = extract<15:8>(v5066)
  t705 = ((((v3465 == 0) ? 0x1 : 0x0) | (((v3361 == 0) ? 0x1 : 0x0) | ((v3240 == 0) ? 0x1 : 0x0))) & 0x38)
  t706 = zext<?>(v5084)
  t707 = extract<63:56>(v5136)
  t708 = extract<55:48>(v5136)
  t709 = extract<47:40>(v5136)
  t710 = extract<39:32>(v5136)
  t711 = extract<31:24>(v5136)
  t712 = extract<23:16>(v5136)
  t713 = extract<15:8>(v5136)
  t714 = extract<63:56>(v5151)
  t715 = extract<55:48>(v5151)
  t716 = extract<47:40>(v5151)
  t717 = extract<39:32>(v5151)
  t718 = extract<31:24>(v5151)
  t719 = extract<23:16>(v5151)
  t720 = extract<15:8>(v5151)
  t721 = extract<63:56>(v5181)
  t722 = extract<55:48>(v5181)
  t723 = extract<47:40>(v5181)
  t724 = extract<39:32>(v5181)
  t725 = extract<31:24>(v5181)
  t726 = extract<23:16>(v5181)
  t727 = extract<15:8>(v5181)
  t728 = extract<63:56>(v5225)
  t729 = extract<55:48>(v5225)
  t730 = extract<47:40>(v5225)
  t731 = extract<39:32>(v5225)
  t732 = extract<31:24>(v5225)
  t733 = extract<23:16>(v5225)
  t734 = extract<15:8>(v5225)
  t735 = extract<63:56>(v5251)
  t736 = extract<55:48>(v5251)
  t737 = extract<47:40>(v5251)
  t738 = extract<39:32>(v5251)
  t739 = extract<31:24>(v5251)
  t740 = extract<23:16>(v5251)
  t741 = extract<15:8>(v5251)
  t742 = extract<63:56>(v5316)
  t743 = extract<55:48>(v5316)
  t744 = extract<47:40>(v5316)
  t745 = extract<39:32>(v5316)
  t746 = extract<31:24>(v5316)
  t747 = extract<23:16>(v5316)
  t748 = extract<15:8>(v5316)
  t749 = ((((v3361 == 1) ? 0x1 : 0x0) & ((v3240 == 1) ? 0x1 : 0x0)) & 0x1)
  t750 = zext<?>(v6677)
  t751 = (extract<31:0>(v6681) & v6678)
  t752 = extract<63:56>(v6684)
  t753 = extract<55:48>(v6684)
  t754 = extract<47:40>(v6684)
  t755 = extract<39:32>(v6684)
  t756 = extract<31:24>(v6683)
  t757 = extract<23:16>(v6683)
  t758 = extract<15:8>(v6683)
  t759 = extract<63:56>(v6753)
  t760 = extract<55:48>(v6753)
  t761 = extract<47:40>(v6753)
  t762 = extract<39:32>(v6753)
  t763 = extract<31:24>(v6753)
  t764 = extract<23:16>(v6753)
  t765 = extract<15:8>(v6753)
  t766 = extract<63:56>(v6898)
  t767 = extract<55:48>(v6898)
  t768 = extract<47:40>(v6898)
  t769 = extract<39:32>(v6898)
  t770 = extract<31:24>(v6898)
  t771 = extract<23:16>(v6898)
  t772 = extract<15:8>(v6898)
  t773 = extract<63:56>(v7037)
  t774 = extract<55:48>(v7037)
  t775 = extract<47:40>(v7037)
  t776 = extract<39:32>(v7037)
  t777 = extract<31:24>(v7037)
  t778 = extract<23:16>(v7037)
  t779 = extract<15:8>(v7037)
  t780 = extract<63:56>(v7131)
  t781 = extract<55:48>(v7131)
  t782 = extract<47:40>(v7131)
  t783 = extract<39:32>(v7131)
  t784 = extract<31:24>(v7131)
  t785 = extract<23:16>(v7131)
  t786 = extract<15:8>(v7131)
  t787 = (v7332 - v2826)
  t788 = (extract<31:0>(v7380) + zext<?>(v7374))
  t789 = ((v7382 + 0xffffffff) + 0x1)
  t790 = (v7354 - v7332)
  t791 = (v7399 + zext<?>(v7418))
  t792 = extract<63:56>(v7119)
  t793 = extract<55:48>(v7119)
  t794 = extract<47:40>(v7119)
  t795 = extract<39:32>(v7119)
  t796 = extract<31:24>(v7119)
  t797 = extract<23:16>(v7119)
  t798 = extract<15:8>(v7119)
  t799 = extract<63:56>(v7776)
  t800 = extract<55:48>(v7776)
  t801 = extract<47:40>(v7776)
  t802 = extract<39:32>(v7776)
  t803 = extract<31:24>(v7776)
  t804 = extract<23:16>(v7776)
  t805 = extract<15:8>(v7776)
  t806 = extract<63:56>(v8073)
  t807 = extract<55:48>(v8073)
  t808 = extract<47:40>(v8073)
  t809 = extract<39:32>(v8073)
  t810 = extract<31:24>(v8073)
  t811 = extract<23:16>(v8073)
  t812 = extract<15:8>(v8073)
  t813 = extract<63:56>(v8145)
  t814 = extract<55:48>(v8145)
  t815 = extract<47:40>(v8145)
  t816 = extract<39:32>(v8145)
  t817 = extract<31:24>(v8145)
  t818 = extract<23:16>(v8145)
  t819 = extract<15:8>(v8145)
  t820 = extract<63:56>(v8277)
  t821 = extract<55:48>(v8277)
  t822 = extract<47:40>(v8277)
  t823 = extract<39:32>(v8277)
  t824 = extract<31:24>(v8277)
  t825 = extract<23:16>(v8277)
  t826 = extract<15:8>(v8277)
  t827 = extract<63:56>(v8580)
  t828 = extract<55:48>(v8580)
  t829 = extract<47:40>(v8580)
  t830 = extract<39:32>(v8580)
  t831 = extract<31:24>(v8580)
  t832 = extract<23:16>(v8580)
  t833 = extract<15:8>(v8580)
  t834 = extract<63:56>(v8865)
  t835 = extract<55:48>(v8865)
  t836 = extract<47:40>(v8865)
  t837 = extract<39:32>(v8865)
  t838 = extract<31:24>(v8865)
  t839 = extract<23:16>(v8865)
  t840 = extract<15:8>(v8865)
  t841 = extract<63:56>(v8937)
  t842 = extract<55:48>(v8937)
  t843 = extract<47:40>(v8937)
  t844 = extract<39:32>(v8937)
  t845 = extract<31:24>(v8937)
  t846 = extract<23:16>(v8937)
  t847 = extract<15:8>(v8937)
  t848 = extract<63:56>(v9091)
  t849 = extract<55:48>(v9091)
  t850 = extract<47:40>(v9091)
  t851 = extract<39:32>(v9091)
  t852 = extract<31:24>(v9091)
  t853 = extract<23:16>(v9091)
  t854 = extract<15:8>(v9091)
  t855 = extract<63:56>(v9523)
  t856 = extract<55:48>(v9523)
  t857 = extract<47:40>(v9523)
  t858 = extract<39:32>(v9523)
  t859 = extract<31:24>(v9523)
  t860 = extract<23:16>(v9523)
  t861 = extract<15:8>(v9523)
  t862 = extract<63:56>(v9879)
  t863 = extract<55:48>(v9879)
  t864 = extract<47:40>(v9879)
  t865 = extract<39:32>(v9879)
  t866 = extract<31:24>(v9879)
  t867 = extract<23:16>(v9879)
  t868 = extract<15:8>(v9879)
  t869 = extract<63:56>(v9855)
  t870 = extract<55:48>(v9855)
  t871 = extract<47:40>(v9855)
  t872 = extract<39:32>(v9855)
  t873 = extract<31:24>(v9855)
  t874 = extract<23:16>(v9855)
  t875 = extract<15:8>(v9855)
  t876 = extract<63:56>(v9877)
  t877 = extract<55:48>(v9877)
  t878 = extract<47:40>(v9877)
  t879 = extract<39:32>(v9877)
  t880 = extract<31:24>(v9877)
  t881 = extract<23:16>(v9877)
  t882 = extract<15:8>(v9877)
  t883 = extract<63:56>(v9853)
  t884 = extract<55:48>(v9853)
  t885 = extract<47:40>(v9853)
  t886 = extract<39:32>(v9853)
  t887 = extract<31:24>(v9853)
  t888 = extract<23:16>(v9853)
  t889 = extract<15:8>(v9853)
  t890 = extract<63:56>(v9863)
  t891 = extract<55:48>(v9863)
  t892 = extract<47:40>(v9863)
  t893 = extract<39:32>(v9863)
  t894 = extract<31:24>(v9863)
  t895 = extract<23:16>(v9863)
  t896 = extract<15:8>(v9863)
  t897 = extract<63:56>(v9895)
  t898 = extract<55:48>(v9895)
  t899 = extract<47:40>(v9895)
  t900 = extract<39:32>(v9895)
  t901 = extract<31:24>(v9895)
  t902 = extract<23:16>(v9895)
  t903 = extract<15:8>(v9895)
  t904 = extract<63:56>(v9893)
  t905 = extract<55:48>(v9893)
  t906 = extract<47:40>(v9893)
  t907 = extract<39:32>(v9893)
  t908 = extract<31:24>(v9893)
  t909 = extract<23:16>(v9893)
  t910 = extract<15:8>(v9893)
  t911 = (v10173 - 0x40)
  t912 = (v10173 - 0x320)
  t913 = extract<63:56>(v10112)
  t914 = extract<55:48>(v10112)
  t915 = extract<47:40>(v10112)
  t916 = extract<39:32>(v10112)
  t917 = extract<31:24>(v10112)
  t918 = extract<23:16>(v10112)
  t919 = extract<15:8>(v10112)
  t920 = extract<63:56>(v10173)
  t921 = extract<55:48>(v10173)
  t922 = extract<47:40>(v10173)
  t923 = extract<39:32>(v10173)
  t924 = extract<31:24>(v10173)
  t925 = extract<23:16>(v10173)
  t926 = extract<15:8>(v10173)
  t927 = extract<63:56>(v10110)
  t928 = extract<55:48>(v10110)
  t929 = extract<47:40>(v10110)
  t930 = extract<39:32>(v10110)
  t931 = extract<31:24>(v10110)
  t932 = extract<23:16>(v10110)
  t933 = extract<15:8>(v10110)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14245d5c6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d8fd71: mov rbp, rsp
    rbp = v2770;

    // 0x140d8fd7b: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140d8fd91: imul r14, rax
    r14 = t1;

    // 0x140d8fda6: mov rcx, r14
    rcx = v2807;

    // 0x140d8fda9: and rcx, rdx
    rcx = t2;

    // 0x140d8fdb3: lea rax, [r14 + 2]
    rax = t3;

    // 0x140d8fdb7: and rax, rdx
    rax = t4;

    // 0x140d8fdba: shr r14, 0x2a
    r14 = t5;

    // 0x140d8fdc8: mov ecx, r14d
    rcx = t6;

    // 0x140d8fdcb: adc ecx, 0
    rcx = t7;

    // 0x140d8fdce: shl rcx, 0x2a
    rcx = t8;

    // 0x140d8fdd2: or rcx, rax
    rcx = t9;

    // 0x140d8fdd9: mov rdi, r12
    rdi = v2673;

    // 0x140d8fddc: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x140d8fe17: sub rax, rcx
    rax = t10;

    // 0x140d8fe1a: imul rax, rdx
    rax = v2982;

    // 0x140d8fe5e: mov rax, qword ptr [rdi + 0x170]
    rax = v2049;

    // 0x140d8fe65: mov r9, rdi
    r9 = v2916;

    // 0x140d8fe7c: imul rcx, rax
    rcx = t11;

    // 0x140d8fe8a: mov rdx, rcx
    rdx = v3097;

    // 0x140d8fe8d: mov r10, rcx
    r10 = v3097;

    // 0x140d8fe90: xor rdx, rax
    rdx = t12;

    // 0x140d8fe93: imul rdx, rax
    rdx = t13;

    // 0x140d8fe97: mov rcx, rdx
    rcx = v3114;

    // 0x140d8fe9a: shr rcx, 0x3c
    rcx = t14;

    // 0x140d8fe9e: mov rsi, rdx
    rsi = v3114;

    // 0x140d8fea1: shr rsi, 0x20
    rsi = t15;

    // 0x140d8fea5: shr rsi, cl
    rsi = t16;

    // 0x140d8fea8: xor rsi, rdx
    rsi = t17;

    // 0x140d8feb5: mov rdi, r10
    rdi = v3105;

    // 0x140d8feb8: xor rdi, rdx
    rdi = t18;

    // 0x140d8febb: imul rdi, rdx
    rdi = t19;

    // 0x140d8febf: mov rcx, rdi
    rcx = v3161;

    // 0x140d8fec2: shr rcx, 0x3c
    rcx = t20;

    // 0x140d8fec6: mov r8, rdi
    r8 = v3161;

    // 0x140d8fec9: shr r8, 0x20
    r8 = t21;

    // 0x140d8fecd: shr r8, cl
    r8 = t22;

    // 0x140d8fed0: imul rsi, rax
    rsi = t23;

    // 0x140d8fed4: xor r8, rdi
    r8 = t24;

    // 0x140d8fed7: imul r8, rdx
    r8 = t25;

    // 0x140d8fee3: xor r8, rsi
    r8 = t26;

    // 0x140d8fef5: setne al
    rax = t27;

    // 0x140d8ff14: mov rdi, r10
    rdi = v3105;

    // 0x140d8ff17: xor rdi, rdx
    rdi = t28;

    // 0x140d8ff1a: imul rdi, rdx
    rdi = t29;

    // 0x140d8ff1e: mov rcx, rdi
    rcx = v3281;

    // 0x140d8ff21: shr rcx, 0x3c
    rcx = t30;

    // 0x140d8ff25: mov r8, rdi
    r8 = v3281;

    // 0x140d8ff28: shr r8, 0x20
    r8 = t31;

    // 0x140d8ff2c: shr r8, cl
    r8 = t32;

    // 0x140d8ff2f: xor r8, rdi
    r8 = t33;

    // 0x140d8ff32: imul r8, rdx
    r8 = t34;

    // 0x140d8ff36: xor r8, rsi
    r8 = t35;

    // 0x140d8ff51: setne dl
    rdx = t36;

    // 0x140d8ff58: sete al
    rax = t37;

    // 0x140d8ff68: mov rdi, r10
    rdi = v3105;

    // 0x140d8ff6b: xor rdi, rdx
    rdi = t38;

    // 0x140d8ff6e: imul rdi, rdx
    rdi = t39;

    // 0x140d8ff72: mov rcx, rdi
    rcx = v3396;

    // 0x140d8ff75: shr rcx, 0x3c
    rcx = t40;

    // 0x140d8ff79: mov r8, rdi
    r8 = v3396;

    // 0x140d8ff7c: shr r8, 0x20
    r8 = t41;

    // 0x140d8ff80: shr r8, cl
    r8 = t42;

    // 0x140d8ff83: xor r8, rdi
    r8 = t43;

    // 0x140d8ff86: imul r8, rdx
    r8 = t44;

    // 0x140d8ff8a: xor r8, rsi
    r8 = t45;

    // 0x140d8ff9e: setne dl
    rdx = t46;

    // 0x140d8ffa5: sete al
    rax = t47;

    // 0x140d8ffac: mov rax, qword ptr [r9 + 0x158]
    rax = v2059;

    // 0x140d8ffc4: mov r8, rax
    r8 = v3493;

    // 0x140d8ffc7: xor r8, rdi
    r8 = t48;

    // 0x140d8ffca: imul r8, rdi
    r8 = t49;

    // 0x140d8ffce: mov rcx, r8
    rcx = v3517;

    // 0x140d8ffd1: shr rcx, 0x3c
    rcx = t50;

    // 0x140d8ffd5: mov rdx, r8
    rdx = v3517;

    // 0x140d8ffd8: shr rdx, 0x20
    rdx = t51;

    // 0x140d8ffdc: shr rdx, cl
    rdx = t52;

    // 0x140d8ffdf: xor rdx, r8
    rdx = t53;

    // 0x140d8ffec: mov r10, rax
    r10 = v3493;

    // 0x140d8ffef: mov r11, rax
    r11 = v3493;

    // 0x140d8fff2: xor r10, r8
    r10 = t54;

    // 0x140d8fff5: imul r10, r8
    r10 = t55;

    // 0x140d8fff9: mov rcx, r10
    rcx = v3566;

    // 0x140d8fffc: shr rcx, 0x3c
    rcx = t56;

    // 0x140d90000: mov rax, r10
    rax = v3566;

    // 0x140d90003: shr rax, 0x20
    rax = t57;

    // 0x140d90007: shr rax, cl
    rax = t58;

    // 0x140d9000a: imul rdx, rdi
    rdx = t59;

    // 0x140d9000e: xor rax, r10
    rax = t60;

    // 0x140d90011: imul rax, r8
    rax = t61;

    // 0x140d9001d: xor rdx, rax
    rdx = t62;

    // 0x140d90020: mov r10, rax
    r10 = v3606;

    // 0x140d90032: setne al
    rax = t63;

    // 0x140d90039: sete r15b
    r15 = t64;

    // 0x140d90052: mov rdi, r11
    rdi = v3557;

    // 0x140d90055: xor rdi, rdx
    rdi = t65;

    // 0x140d90058: imul rdi, rdx
    rdi = t66;

    // 0x140d9005c: mov rcx, rdi
    rcx = v3690;

    // 0x140d9005f: shr rcx, 0x3c
    rcx = t67;

    // 0x140d90063: mov r8, rdi
    r8 = v3690;

    // 0x140d90066: shr r8, 0x20
    r8 = t68;

    // 0x140d9006a: shr r8, cl
    r8 = t69;

    // 0x140d9006d: xor r8, rdi
    r8 = t70;

    // 0x140d90070: imul r8, rdx
    r8 = t71;

    // 0x140d90074: xor r8, r10
    r8 = t72;

    // 0x140d90077: mov rdx, r10
    rdx = v3630;

    // 0x140d90092: setne dil
    rdi = t73;

    // 0x140d9009d: sete sil
    rsi = t74;

    // 0x140d900ab: mov r8, r11
    r8 = v3557;

    // 0x140d900ae: xor r8, rdi
    r8 = t75;

    // 0x140d900b1: imul r8, rdi
    r8 = t76;

    // 0x140d900b5: mov rcx, r8
    rcx = v3800;

    // 0x140d900b8: shr rcx, 0x3c
    rcx = t77;

    // 0x140d900bc: mov r10, r8
    r10 = v3800;

    // 0x140d900bf: shr r10, 0x20
    r10 = t78;

    // 0x140d900c3: shr r10, cl
    r10 = t79;

    // 0x140d900c6: xor r10, r8
    r10 = t80;

    // 0x140d900c9: imul r10, rdi
    r10 = t81;

    // 0x140d900cd: mov r8d, r15d
    r8 = t82;

    // 0x140d900d0: and r8b, sil
    r8 = t83;

    // 0x140d900d3: and r8b, bl
    r8 = t84;

    // 0x140d900d6: xor r10, rdx
    r10 = t85;

    // 0x140d900ea: setne al
    rax = t86;

    // 0x140d900f1: sete dil
    rdi = t87;

    // 0x140d900f5: mov rax, qword ptr [r9 + 0xe8]
    rax = v2051;

    // 0x140d90106: mov r11, rax
    r11 = v3903;

    // 0x140d90109: xor r11, r10
    r11 = t88;

    // 0x140d9010c: imul r11, r10
    r11 = t89;

    // 0x140d90110: mov rcx, r11
    rcx = v3916;

    // 0x140d90113: shr rcx, 0x3c
    rcx = t90;

    // 0x140d90117: mov r15, r11
    r15 = v3916;

    // 0x140d9011a: shr r15, 0x20
    r15 = t91;

    // 0x140d9011e: shr r15, cl
    r15 = t92;

    // 0x140d90121: xor r15, r11
    r15 = t93;

    // 0x140d9012e: mov r13, rax
    r13 = v3903;

    // 0x140d90131: xor r13, rdx
    r13 = t94;

    // 0x140d90134: imul r13, rdx
    r13 = t95;

    // 0x140d90138: mov rcx, r13
    rcx = v3963;

    // 0x140d9013b: shr rcx, 0x3c
    rcx = t96;

    // 0x140d9013f: mov r11, r13
    r11 = v3963;

    // 0x140d90142: shr r11, 0x20
    r11 = t97;

    // 0x140d90146: shr r11, cl
    r11 = t98;

    // 0x140d90149: imul r15, r10
    r15 = t99;

    // 0x140d9014d: xor r11, r13
    r11 = t100;

    // 0x140d90150: imul r11, rdx
    r11 = t101;

    // 0x140d90154: xor r11, r15
    r11 = t102;

    // 0x140d90157: mov rdx, r15
    rdx = v3992;

    // 0x140d90164: mov r15, rax
    r15 = v3903;

    // 0x140d9016e: xor r15, r10
    r15 = t103;

    // 0x140d90171: imul r15, r10
    r15 = t104;

    // 0x140d90175: mov rcx, r15
    rcx = v4038;

    // 0x140d90178: shr rcx, 0x3c
    rcx = t105;

    // 0x140d9017c: mov r13, r15
    r13 = v4038;

    // 0x140d9017f: shr r13, 0x20
    r13 = t106;

    // 0x140d90183: shr r13, cl
    r13 = t107;

    // 0x140d90190: xor rcx, r11
    rcx = t108;

    // 0x140d90193: xor r13, r15
    r13 = t109;

    // 0x140d90196: imul r13, r10
    r13 = t110;

    // 0x140d9019a: xor r13, rdx
    r13 = t111;

    // 0x140d901ae: xor r10, r13
    r10 = t112;

    // 0x140d901b1: or r10, rcx
    r10 = t113;

    // 0x140d901be: xor rax, r11
    rax = t114;

    // 0x140d901c1: imul rax, r11
    rax = t115;

    // 0x140d901c5: mov rcx, rax
    rcx = v4130;

    // 0x140d901c8: shr rcx, 0x3c
    rcx = t116;

    // 0x140d901cc: mov r13, rax
    r13 = v4130;

    // 0x140d901cf: shr r13, 0x20
    r13 = t117;

    // 0x140d901d3: shr r13, cl
    r13 = t118;

    // 0x140d901d6: xor r13, rax
    r13 = t119;

    // 0x140d901d9: imul r13, r11
    r13 = t120;

    // 0x140d901dd: xor r13, rdx
    r13 = t121;

    // 0x140d901ea: xor rcx, r13
    rcx = t122;

    // 0x140d901ed: movzx eax, r8b
    rax = t123;

    // 0x140d901f1: and eax, edi
    rax = t124;

    // 0x140d901fa: mov r9, qword ptr [rbp - 8]
    r9 = v3022;

    // 0x140d9020d: or rcx, r10
    rcx = t125;

    // 0x140d90210: sete r8b
    r8 = t126;

    // 0x140d90214: and dil, byte ptr [rbp - 0x70]
    rdi = t127;

    // 0x140d9021f: and dil, bl
    rdi = t128;

    // 0x140d90222: movzx ecx, dil
    rcx = t129;

    // 0x140d90226: and esi, ecx
    rsi = t130;

    // 0x140d90242: or rcx, qword ptr [rbp - 0x18]
    rcx = v2937;

    // 0x140d90246: or rcx, rax
    rcx = v4310;

    // 0x140d90249: or rcx, rsi
    rcx = t131;

    // 0x140d90253: mov rax, qword ptr [rbp - 0x30]
    rax = v3480;

    // 0x140d90257: and al, byte ptr [rbp - 0x60]
    rax = t132;

    // 0x140d9025a: and al, byte ptr [rbp - 0x48]
    rax = t133;

    // 0x140d9025d: movzx edx, al
    rdx = t134;

    // 0x140d90260: and edx, dword ptr [rbp - 0x58]
    rdx = t135;

    // 0x140d9026a: mov rax, r8
    rax = v4238;

    // 0x140d9026d: mov esi, eax
    rsi = t136;

    // 0x140d90273: or eax, r14d
    rax = t137;

    // 0x140d90279: mov rdi, rax
    rdi = v4412;

    // 0x140d9027c: mov r10, rax
    r10 = v4412;

    // 0x140d90286: or rdi, rcx
    rdi = v4331;

    // 0x140d90289: or rdi, rdx
    rdi = t138;

    // 0x140d90296: mov rax, rdi
    rax = v4441;

    // 0x140d90299: mul rcx
    rax = t139;
    rdx = t140;

    // 0x140d902a3: mov rsi, rdx
    rsi = v4453;

    // 0x140d902b0: imul rax, rdi
    rax = t141;

    // 0x140d902b4: add rsi, rax
    rsi = t142;

    // 0x140d902b7: mov r8, r12
    r8 = v3052;

    // 0x140d902ba: or r8, qword ptr [rbp - 0x20]
    r8 = v3649;

    // 0x140d902be: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3774;

    // 0x140d902c5: or r8, r14
    r8 = t143;

    // 0x140d902c8: or r8, qword ptr [rbp - 0x10]
    r8 = t144;

    // 0x140d902cc: or r8, r10
    r8 = v4502;

    // 0x140d902d9: imul r10, r8
    r10 = t145;

    // 0x140d902e7: mov rax, r8
    rax = v4509;

    // 0x140d902ea: mul rdx
    rax = t146;
    rdx = t147;

    // 0x140d902f1: mov rbx, rdx
    rbx = v4527;

    // 0x140d902f4: add rbx, r10
    rbx = t148;

    // 0x140d90301: imul r10, rdi
    r10 = t149;

    // 0x140d9030f: mov rax, rdi
    rax = v4441;

    // 0x140d90312: mul rdx
    rax = t150;
    rdx = t151;

    // 0x140d90315: mov r15, rax
    r15 = v4562;

    // 0x140d90318: mov r11, rdx
    r11 = v4563;

    // 0x140d9031b: add r11, r10
    r11 = t152;

    // 0x140d90328: mov rax, r8
    rax = v4509;

    // 0x140d9032b: mul rdx
    rax = t153;
    rdx = t154;

    // 0x140d9032e: mov r13, rax
    r13 = v4583;

    // 0x140d90331: mov r10, rdx
    r10 = v4584;

    // 0x140d9033e: imul rax, r8
    rax = t155;

    // 0x140d90342: add r10, rax
    r10 = t156;

    // 0x140d9034f: imul r8, rdi
    r8 = t157;

    // 0x140d9035d: mov rax, rdi
    rax = v4441;

    // 0x140d90360: mul rdx
    rax = t158;
    rdx = t159;

    // 0x140d90363: add rdx, r8
    rdx = t160;

    // 0x140d90366: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4391;

    // 0x140d90380: mov rdi, rcx
    rdi = v4631;

    // 0x140d90383: or rdi, r8
    rdi = v4649;

    // 0x140d90390: add rax, rcx
    rax = t161;

    // 0x140d903a4: adc rax, rdx
    rax = t162;

    // 0x140d903b8: add rax, r13
    rax = t163;

    // 0x140d903c9: adc rax, r10
    rax = t164;

    // 0x140d903dd: add rax, r15
    rax = t165;

    // 0x140d903f1: adc rax, r11
    rax = t166;

    // 0x140d90405: add rax, qword ptr [rbp - 0x50]
    rax = t167;

    // 0x140d90417: adc rax, rbx
    rax = t168;

    // 0x140d9042b: add r13, qword ptr [rbp - 0xa0]
    r13 = t169;

    // 0x140d90443: adc rax, rsi
    rax = t170;

    // 0x140d9044d: or r12, r14
    r12 = v4493;

    // 0x140d90450: or r12, qword ptr [rbp - 0x10]
    r12 = t171;

    // 0x140d90454: or r12, qword ptr [rbp - 0x20]
    r12 = t172;

    // 0x140d9045f: or r12, rdi
    r12 = v4895;

    // 0x140d9046c: imul rax, r12
    rax = t173;

    // 0x140d9047a: add rcx, rax
    rcx = t174;

    // 0x140d9047d: mov r8, rcx
    r8 = v4928;

    // 0x140d90488: mov rax, rdi
    rax = v4664;

    // 0x140d9048b: or rax, rcx
    rax = v4938;

    // 0x140d9048e: mov r9, qword ptr [rbp - 0x90]
    r9 = v3242;

    // 0x140d90495: mov rcx, r9
    rcx = v4960;

    // 0x140d90498: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2937;

    // 0x140d9049c: or rcx, rdi
    rcx = v4962;

    // 0x140d9049f: mov r10, qword ptr [rbp - 0x78]
    r10 = v3363;

    // 0x140d904a3: or rcx, r10
    rcx = t175;

    // 0x140d904a6: or rcx, rax
    rcx = t176;

    // 0x140d904a9: mov r11, qword ptr [rbp - 0x68]
    r11 = v3467;

    // 0x140d904ad: mov rdx, r11
    rdx = v4989;

    // 0x140d904b0: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4191;

    // 0x140d904b7: or rdx, rsi
    rdx = t177;

    // 0x140d904ba: or rdx, rcx
    rdx = t178;

    // 0x140d904c7: imul rcx, rdx
    rcx = t179;

    // 0x140d904d5: add rdx, rcx
    rdx = t180;

    // 0x140d904d8: or r10b, r9b
    r10 = t181;

    // 0x140d904db: mov rcx, rdi
    rcx = v4964;

    // 0x140d904de: or r11b, cl
    r11 = t46;

    // 0x140d904e1: or r11b, r10b
    r11 = t182;

    // 0x140d904e4: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4277;

    // 0x140d904ee: and r11b, dil
    r11 = t183;

    // 0x140d904f1: mov rcx, rax
    rcx = v4953;

    // 0x140d904f4: or rcx, rsi
    rcx = t184;

    // 0x140d904fe: movzx eax, r11b
    rax = t185;

    // 0x140d90502: or rax, rcx
    rax = t186;

    // 0x140d9050f: imul rcx, rax
    rcx = t187;

    // 0x140d9051d: add rax, rcx
    rax = t188;

    // 0x140d90520: mov rsi, rax
    rsi = v5103;

    // 0x140d9052d: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2918;

    // 0x140d90544: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3075;

    // 0x140d9054b: imul r8, qword ptr [r9 + 0x48]
    r8 = t189;

    // 0x140d90557: imul rdx, qword ptr [r9 + 0x120]
    rdx = t190;

    // 0x140d90575: xor rcx, qword ptr [r9 + 0x100]
    rcx = t191;

    // 0x140d90583: mov rax, qword ptr [r9]
    rax = v2710;

    // 0x140d90598: mov rax, qword ptr [r9 + 0x30]
    rax = v2050;

    // 0x140d905ae: mov rax, qword ptr [r9 + 0x50]
    rax = v2054;

    // 0x140d905c4: mov rdx, qword ptr [r9 + 0xa8]
    rdx = v2315;

    // 0x140d905cf: mov rax, qword ptr [r9 + 0xc0]
    rax = v2390;

    // 0x140d905da: mov rax, qword ptr [r9 + 0xf0]
    rax = v2406;

    // 0x140d905e8: mov rax, qword ptr [r9 + 0xf8]
    rax = v2053;

    // 0x140d90648: mov rax, qword ptr [rbp - 0x80]
    rax = v2898;

    // 0x140d9064c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2990;

    // 0x140d9065b: mov rcx, rdx
    rcx = v5277;

    // 0x140d90682: mov r11, rax
    r11 = v5395;

    // 0x140d90685: xor r11, r9
    r11 = v5437;

    // 0x140d9068c: mov rcx, r11
    rcx = v5448;

    // 0x140d90693: mov rdx, r11
    rdx = v5448;

    // 0x140d906bb: mov r9, rax
    r9 = v5395;

    // 0x140d906be: xor r9, rsi
    r9 = v5498;

    // 0x140d906c5: mov rcx, r9
    rcx = v5509;

    // 0x140d906cc: mov r11, r9
    r11 = v5509;

    // 0x140d9074b: mov r9, rax
    r9 = v5395;

    // 0x140d9074e: xor r9, rdx
    r9 = v5660;

    // 0x140d90755: mov rcx, r9
    rcx = v5682;

    // 0x140d9075c: mov rbx, r9
    rbx = v5682;

    // 0x140d9078b: or rcx, rsi
    rcx = v5640;

    // 0x140d9079b: xor rax, rsi
    rax = v5774;

    // 0x140d907a2: mov rcx, rax
    rcx = v5783;

    // 0x140d907a9: mov rbx, rax
    rbx = v5783;

    // 0x140d907e1: imul rdi, rcx
    rdi = v5479;

    // 0x140d907e5: mov r9, rcx
    r9 = v5864;

    // 0x140d907f2: mov rcx, rbx
    rcx = v5879;

    // 0x140d90805: mov r10, qword ptr [rbp - 0x10]
    r10 = v5277;

    // 0x140d90810: mov rsi, rdx
    rsi = v5912;

    // 0x140d9081a: mov r13, qword ptr [rbp - 0x48]
    r13 = v2967;

    // 0x140d9081e: imul rcx, r13
    rcx = v5889;

    // 0x140d90828: mov r14, qword ptr [rbp - 8]
    r14 = v3022;

    // 0x140d90842: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2918;

    // 0x140d9084c: mov r15, qword ptr [rbp - 0xe8]
    r15 = v5401;

    // 0x140d90863: imul rsi, r9
    rsi = v5996;

    // 0x140d90867: mov rax, rbx
    rax = v5879;

    // 0x140d90883: imul rax, r13
    rax = v6010;

    // 0x140d90895: mov rsi, r8
    rsi = v5975;

    // 0x140d908bb: imul rdx, r9
    rdx = v6114;

    // 0x140d908c2: mov rcx, rbx
    rcx = v5879;

    // 0x140d908cb: imul rcx, r13
    rcx = v6136;

    // 0x140d908e6: mov rdi, r14
    rdi = v5954;

    // 0x140d908e9: mov rax, qword ptr [rcx + r12]
    rax = v6043;

    // 0x140d9090b: mov rdx, rcx
    rdx = v6220;

    // 0x140d9091b: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3071;

    // 0x140d90922: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2937;

    // 0x140d90926: or rdx, r8
    rdx = v6240;

    // 0x140d90929: imul rcx, rdx
    rcx = v6232;

    // 0x140d9096b: imul rcx, r9
    rcx = v6316;

    // 0x140d90983: mov r14, r15
    r14 = v5984;

    // 0x140d90996: imul rdx, r13
    rdx = v6368;

    // 0x140d909cb: imul rcx, r8
    rcx = v6415;

    // 0x140d909f3: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5290;

    // 0x140d90a0a: imul rdx, r13
    rdx = v6503;

    // 0x140d90a1b: mov r14, rsi
    r14 = v6078;

    // 0x140d90a31: imul rsi, r8
    rsi = v6544;

    // 0x140d90a55: mov r10, qword ptr [rbp - 0xf0]
    r10 = v5395;

    // 0x140d90a5c: mov rdx, r10
    rdx = v6592;

    // 0x140d90a5f: xor rdx, rax
    rdx = v6590;

    // 0x140d90a66: mov rcx, rdx
    rcx = v6603;

    // 0x140d90a6d: mov rsi, rdx
    rsi = v6603;

    // 0x140d90a8e: mov ecx, dword ptr [rbp - 0x58]
    rcx = t192;

    // 0x140d90a91: and cl, byte ptr [rbp - 0x60]
    rcx = t193;

    // 0x140d90a94: and cl, r13b
    rcx = t194;

    // 0x140d90a97: movzx ecx, cl
    rcx = t195;

    // 0x140d90a9a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3480;

    // 0x140d90a9e: and edi, ecx
    rdi = t196;

    // 0x140d90aae: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v3105;

    // 0x140d90ab5: xor rsi, rdx
    rsi = t197;

    // 0x140d90ab8: imul rsi, rdx
    rsi = t198;

    // 0x140d90abc: mov rcx, rsi
    rcx = v6713;

    // 0x140d90abf: shr rcx, 0x3c
    rcx = t199;

    // 0x140d90ac3: mov r8, rsi
    r8 = v6713;

    // 0x140d90ac6: shr r8, 0x20
    r8 = t200;

    // 0x140d90aca: shr r8, cl
    r8 = t201;

    // 0x140d90acd: xor r8, rsi
    r8 = t202;

    // 0x140d90ad0: imul r8, rdx
    r8 = t203;

    // 0x140d90ad4: xor r8, qword ptr [rbp - 0x1a0]
    r8 = t204;

    // 0x140d90adf: imul rax, r9
    rax = v6652;

    // 0x140d90af7: imul rcx, r13
    rcx = v6795;

    // 0x140d90afe: mov rax, r8
    rax = v6753;

    // 0x140d90b01: sub rax, rcx
    rax = t205;

    // 0x140d90b0e: add rsi, rax
    rsi = t206;

    // 0x140d90b11: imul rsi, rdi
    rsi = t207;

    // 0x140d90b15: add rsi, rcx
    rsi = t208;

    // 0x140d90b22: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3557;

    // 0x140d90b29: xor rdx, rax
    rdx = t209;

    // 0x140d90b2c: imul rdx, rax
    rdx = t210;

    // 0x140d90b30: mov rcx, rdx
    rcx = v6858;

    // 0x140d90b33: shr rcx, 0x3c
    rcx = t211;

    // 0x140d90b37: mov rdi, rdx
    rdi = v6858;

    // 0x140d90b3a: shr rdi, 0x20
    rdi = t212;

    // 0x140d90b3e: shr rdi, cl
    rdi = t213;

    // 0x140d90b41: xor rdi, rdx
    rdi = t214;

    // 0x140d90b44: imul rdi, rax
    rdi = t215;

    // 0x140d90b48: xor rdi, qword ptr [rbp - 0x168]
    rdi = t216;

    // 0x140d90b5d: sub rdx, rsi
    rdx = t217;

    // 0x140d90b60: imul rdx, qword ptr [rbp - 0x20]
    rdx = v6918;

    // 0x140d90b65: mov rax, rdi
    rax = v6898;

    // 0x140d90b68: sub rax, rsi
    rax = t218;

    // 0x140d90b6b: sub rax, rdx
    rax = t219;

    // 0x140d90b78: add r11, rax
    r11 = t220;

    // 0x140d90b7b: imul r11, qword ptr [rbp - 0x98]
    r11 = t221;

    // 0x140d90b83: lea r8, [rdx + r11]
    r8 = t222;

    // 0x140d90b87: add r8, rsi
    r8 = t223;

    // 0x140d90b94: sub rax, r8
    rax = t224;

    // 0x140d90ba9: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3903;

    // 0x140d90bb0: xor r13, rdi
    r13 = t225;

    // 0x140d90bb3: imul r13, rdi
    r13 = t226;

    // 0x140d90bb7: mov rcx, r13
    rcx = v6997;

    // 0x140d90bba: shr rcx, 0x3c
    rcx = t227;

    // 0x140d90bbe: mov r9, r13
    r9 = v6997;

    // 0x140d90bc1: shr r9, 0x20
    r9 = t228;

    // 0x140d90bc5: shr r9, cl
    r9 = t229;

    // 0x140d90bc8: xor r9, r13
    r9 = t230;

    // 0x140d90bcb: imul r9, rdi
    r9 = t231;

    // 0x140d90bcf: xor r9, qword ptr [rbp - 0x138]
    r9 = t232;

    // 0x140d90bda: mov rcx, r9
    rcx = v7037;

    // 0x140d90bdd: sub rcx, rsi
    rcx = t233;

    // 0x140d90be0: sub rcx, rdx
    rcx = t234;

    // 0x140d90be3: sub rcx, r11
    rcx = t235;

    // 0x140d90be6: add r8, qword ptr [rbp - 0x90]
    r8 = t236;

    // 0x140d90bed: add r8, rax
    r8 = v7081;

    // 0x140d90bf0: sub rcx, rax
    rcx = v7073;

    // 0x140d90bfd: add r9, rcx
    r9 = t237;

    // 0x140d90c05: add r9, r8
    r9 = v7089;

    // 0x140d90c12: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2898;

    // 0x140d90c16: imul rax, rdx
    rax = t238;

    // 0x140d90c28: mov r11, r10
    r11 = v6592;

    // 0x140d90c2b: xor r11, rdi
    r11 = v7146;

    // 0x140d90c32: mov rcx, r11
    rcx = v7157;

    // 0x140d90c39: mov rsi, r11
    rsi = v7157;

    // 0x140d90c4d: imul rax, rdx
    rax = t239;

    // 0x140d90c62: mov rdx, r10
    rdx = v6592;

    // 0x140d90c65: xor rdx, rdi
    rdx = v7203;

    // 0x140d90c6c: mov rcx, rdx
    rcx = v7214;

    // 0x140d90c73: mov r11, rdx
    r11 = v7214;

    // 0x140d90ca1: mov r8, r14
    r8 = v6524;

    // 0x140d90cad: mov r14, qword ptr [rbp - 0x40]
    r14 = v5960;

    // 0x140d90cb1: mov rdi, r14
    rdi = v7299;

    // 0x140d90cc4: mov r11, qword ptr [rbp - 0x210]
    r11 = v2807;

    // 0x140d90ccb: sub r11, r14
    r11 = v7320;

    // 0x140d90cce: mov r10, r11
    r10 = v7322;

    // 0x140d90cd1: and r10, rdx
    r10 = t240;

    // 0x140d90cd4: add r11, rsi
    r11 = t241;

    // 0x140d90cd7: and r11, rdx
    r11 = t242;

    // 0x140d90cda: mov rdx, r11
    rdx = v7347;

    // 0x140d90cdd: mov r11, r14
    r11 = v7299;

    // 0x140d90cef: mov r14, qword ptr [rbp - 0x170]
    r14 = v2853;

    // 0x140d90cf6: adc r14d, 0
    r14 = t243;

    // 0x140d90cfe: adc r14d, -1
    r14 = t244;

    // 0x140d90d02: sub r14d, r11d
    r14 = t244;

    // 0x140d90d08: adc r14d, esi
    r14 = t245;

    // 0x140d90d0b: shl r14, 0x2a
    r14 = t246;

    // 0x140d90d0f: or r14, rdx
    r14 = t247;

    // 0x140d90d12: sar r14, cl
    r14 = t248;

    // 0x140d90d19: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3075;

    // 0x140d90d37: mov r9, qword ptr [rbp - 0x228]
    r9 = v2792;

    // 0x140d90d3e: imul rsi, r9
    rsi = t249;

    // 0x140d90d42: and rsi, 0xffffffffffffff00
    rsi = t250;

    // 0x140d90d4c: or rsi, rcx
    rsi = t251;

    // 0x140d90d59: imul rcx, rsi
    rcx = t252;

    // 0x140d90d67: imul rdx, rsi
    rdx = t253;

    // 0x140d90d6b: add r14, rax
    r14 = t254;

    // 0x140d90d6e: mov r10, qword ptr [rbp - 0x38]
    r10 = v5875;

    // 0x140d90d72: imul r14, r10
    r14 = v7531;

    // 0x140d90d76: sub rax, r14
    rax = t255;

    // 0x140d90d79: add rcx, rax
    rcx = t256;

    // 0x140d90d7c: mov r15, qword ptr [rbp - 0x18]
    r15 = v6775;

    // 0x140d90d80: imul rcx, r15
    rcx = v7553;

    // 0x140d90d84: add rdx, rax
    rdx = t257;

    // 0x140d90d87: sub rdx, rcx
    rdx = t258;

    // 0x140d90d8a: imul rdx, qword ptr [rbp - 0x30]
    rdx = t259;

    // 0x140d90d9c: mov r13, qword ptr [rbp - 0x10]
    r13 = v5277;

    // 0x140d90da3: add rdi, rax
    rdi = t260;

    // 0x140d90da6: sub rdi, rcx
    rdi = t261;

    // 0x140d90da9: sub rdi, rdx
    rdi = t262;

    // 0x140d90db6: add rsi, rdi
    rsi = t263;

    // 0x140d90dc3: imul rdi, r9
    rdi = t264;

    // 0x140d90dc7: add r9, rax
    r9 = t265;

    // 0x140d90dca: add rdi, rax
    rdi = t266;

    // 0x140d90dcd: add r14, qword ptr [rbp - 8]
    r14 = t267;

    // 0x140d90dd1: sub r9, rcx
    r9 = t268;

    // 0x140d90dd4: sub rdi, rcx
    rdi = t269;

    // 0x140d90dd7: add r14, rcx
    r14 = t270;

    // 0x140d90dda: sub r9, rdx
    r9 = t271;

    // 0x140d90ddd: sub rdi, rdx
    rdi = t272;

    // 0x140d90de0: add r14, rdx
    r14 = t273;

    // 0x140d90de3: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4938;

    // 0x140d90de7: imul rsi, rbx
    rsi = v7632;

    // 0x140d90deb: sub r9, rsi
    r9 = t274;

    // 0x140d90dee: sub rdi, rsi
    rdi = t275;

    // 0x140d90df1: add r14, rsi
    r14 = t276;

    // 0x140d90df4: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4191;

    // 0x140d90dfb: imul r9, rsi
    r9 = t277;

    // 0x140d90dff: sub rdi, r9
    rdi = t278;

    // 0x140d90e02: add r14, r9
    r14 = t279;

    // 0x140d90e05: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4664;

    // 0x140d90e10: add r14, rdi
    r14 = v7762;

    // 0x140d90e18: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4862;

    // 0x140d90e1f: mov rdx, qword ptr [rbp - 0x118]
    rdx = v5212;

    // 0x140d90e2a: mov rax, qword ptr [rbp - 0x108]
    rax = v4841;

    // 0x140d90e34: add rdx, rcx
    rdx = v7799;

    // 0x140d90e37: add rdx, qword ptr [rbp - 0x110]
    rdx = v5549;

    // 0x140d90e6d: mov r14, qword ptr [rbp - 0x120]
    r14 = v5225;

    // 0x140d90e74: sub rdx, r14
    rdx = t280;

    // 0x140d90e77: imul rdx, r10
    rdx = v7899;

    // 0x140d90e85: imul rax, r14
    rax = t281;

    // 0x140d90e89: sub rax, rdx
    rax = t282;

    // 0x140d90e8c: imul rax, r15
    rax = v7917;

    // 0x140d90e90: add rax, rdx
    rax = t283;

    // 0x140d90e9d: imul rdi, r14
    rdi = t284;

    // 0x140d90ea1: sub rdi, rax
    rdi = t285;

    // 0x140d90ea4: lea rdx, [rax + r14]
    rdx = t286;

    // 0x140d90ea8: neg rax
    rax = t287;

    // 0x140d90eab: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6684;

    // 0x140d90eaf: imul rdi, rcx
    rdi = t288;

    // 0x140d90eb3: add rdx, rdi
    rdx = t289;

    // 0x140d90eb6: mov r8, rax
    r8 = v7953;

    // 0x140d90eb9: sub r8, r14
    r8 = t290;

    // 0x140d90ebc: mov r10, qword ptr [rbp - 0x130]
    r10 = v5251;

    // 0x140d90ec3: add r8, r10
    r8 = t291;

    // 0x140d90ec6: sub r8, rdi
    r8 = t292;

    // 0x140d90ec9: sub rax, rdi
    rax = t293;

    // 0x140d90ecc: mov r9, rbx
    r9 = v7718;

    // 0x140d90ecf: imul r8, rbx
    r8 = v7995;

    // 0x140d90ed3: add rdx, r8
    rdx = t294;

    // 0x140d90ed6: sub rax, r8
    rax = t295;

    // 0x140d90ee3: imul rdi, r14
    rdi = t296;

    // 0x140d90ee7: add rdi, rax
    rdi = t297;

    // 0x140d90eea: imul rax, rsi
    rax = t298;

    // 0x140d90eee: add rdx, rax
    rdx = t299;

    // 0x140d90ef1: sub rdi, rax
    rdi = t300;

    // 0x140d90ef8: mov r14, r11
    r14 = v7770;

    // 0x140d90efb: add rdi, rdx
    rdi = v8051;

    // 0x140d90f03: mov rdi, qword ptr [rbp - 0x198]
    rdi = v4820;

    // 0x140d90f0a: mov rdx, qword ptr [rbp - 0x140]
    rdx = v5238;

    // 0x140d90f15: mov rax, qword ptr [rbp - 0x50]
    rax = v4799;

    // 0x140d90f1c: add rdx, rdi
    rdx = v8096;

    // 0x140d90f1f: add rdx, qword ptr [rbp - 0x128]
    rdx = v5564;

    // 0x140d90f30: mov rax, qword ptr [rbp - 0x150]
    rax = v5136;

    // 0x140d90f3c: mov rdi, r15
    rdi = v7561;

    // 0x140d90f3f: mov r8, r10
    r8 = v7985;

    // 0x140d90f42: imul rdi, r10
    rdi = v7985;

    // 0x140d90f50: imul rax, rdi
    rax = t301;

    // 0x140d90f5e: imul rdx, rdi
    rdx = t302;

    // 0x140d90f62: add rax, r10
    rax = t303;

    // 0x140d90f6f: imul rdi, r10
    rdi = t304;

    // 0x140d90f73: add rdi, rdx
    rdi = t305;

    // 0x140d90f76: imul rdi, rcx
    rdi = t306;

    // 0x140d90f7a: mov r10, rcx
    r10 = v7961;

    // 0x140d90f7d: add rax, rdi
    rax = t307;

    // 0x140d90f80: sub rdx, rdi
    rdx = t308;

    // 0x140d90f83: mov rdi, rsi
    rdi = v7748;

    // 0x140d90f86: mov rbx, rsi
    rbx = v7748;

    // 0x140d90f89: or rdi, r9
    rdi = t309;

    // 0x140d90f8c: mov rcx, r9
    rcx = v8011;

    // 0x140d90f8f: imul rdi, rdx
    rdi = t310;

    // 0x140d90f93: add rax, rdi
    rax = t311;

    // 0x140d90f96: add rdi, r8
    rdi = t312;

    // 0x140d90f99: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5960;

    // 0x140d90f9d: add rdx, rsi
    rdx = v8214;

    // 0x140d90fa0: sub rdx, rdi
    rdx = t313;

    // 0x140d90fa7: add rdx, rax
    rdx = v8239;

    // 0x140d90faf: mov rax, qword ptr [rbp - 0xd0]
    rax = v4757;

    // 0x140d90fb6: mov r8, qword ptr [rbp - 0x178]
    r8 = v5264;

    // 0x140d90fc0: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v4778;

    // 0x140d90fcb: add rdx, rdi
    rdx = v8307;

    // 0x140d90fce: add rdx, qword ptr [rbp - 0x148]
    rdx = v5579;

    // 0x140d90fe9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5277;

    // 0x140d90ff5: add rax, rdx
    rax = v8351;

    // 0x140d90ff8: mov r9, rax
    r9 = v8361;

    // 0x140d91002: mov rdi, rax
    rdi = v8371;

    // 0x140d91005: or rdi, rdx
    rdi = v8373;

    // 0x140d91008: add rdx, rax
    rdx = v8373;

    // 0x140d91018: add rax, rdi
    rax = v8392;

    // 0x140d91041: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3903;

    // 0x140d91048: sub rax, rdi
    rax = t314;

    // 0x140d9104b: add rax, r8
    rax = v8478;

    // 0x140d9104e: mov r9, qword ptr [rbp - 0x38]
    r9 = v5875;

    // 0x140d91052: imul rax, r9
    rax = v8486;

    // 0x140d91060: imul rdx, rdi
    rdx = t315;

    // 0x140d91064: sub rdx, rax
    rdx = t316;

    // 0x140d91067: imul rdx, r15
    rdx = v8506;

    // 0x140d9106b: add rdx, rax
    rdx = t317;

    // 0x140d91078: imul rax, rdi
    rax = t318;

    // 0x140d9107c: add rdi, rdx
    rdi = t319;

    // 0x140d9107f: sub rax, rdx
    rax = t320;

    // 0x140d91082: imul rax, r10
    rax = t321;

    // 0x140d91086: add rdi, rax
    rdi = t322;

    // 0x140d91089: add rax, rdx
    rax = t323;

    // 0x140d9108c: neg rax
    rax = t324;

    // 0x140d9108f: imul rax, qword ptr [rbp - 0x1b8]
    rax = t325;

    // 0x140d91097: add rax, rdi
    rax = t326;

    // 0x140d910a2: mov rdx, qword ptr [rbp - 0x190]
    rdx = v5647;

    // 0x140d910a9: or rdx, qword ptr [rbp - 0x160]
    rdx = v5847;

    // 0x140d910b0: mov rax, r10
    rax = v8204;

    // 0x140d910b3: or rax, r15
    rax = t327;

    // 0x140d910b6: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6188;

    // 0x140d910ba: mov r13, qword ptr [rbp - 0x248]
    r13 = v3073;

    // 0x140d910c1: sub rdi, r13
    rdi = t328;

    // 0x140d910c4: imul rdi, r9
    rdi = v8621;

    // 0x140d910d2: imul r11, r13
    r11 = t329;

    // 0x140d910d6: sub r11, rdi
    r11 = t330;

    // 0x140d910d9: imul r11, rax
    r11 = t331;

    // 0x140d910dd: mov r10, rcx
    r10 = v8233;

    // 0x140d910e0: or rax, rcx
    rax = t332;

    // 0x140d910e3: or rax, qword ptr [rbp - 0x1b0]
    rax = v8653;

    // 0x140d910ea: or rax, rdx
    rax = v8660;

    // 0x140d910f7: mov r9, qword ptr [rbp - 0x1d8]
    r9 = v5303;

    // 0x140d91110: mov r15, qword ptr [rbp - 0x188]
    r15 = v6043;

    // 0x140d91117: sub r9, r15
    r9 = v8676;

    // 0x140d9111e: add r9, r15
    r9 = v8688;

    // 0x140d91121: sub rdx, r9
    rdx = v8678;

    // 0x140d91128: sub r8, r9
    r8 = v8684;

    // 0x140d9112b: sub r8, rdx
    r8 = v8722;

    // 0x140d9112e: add rdx, r9
    rdx = v8702;

    // 0x140d91135: add rdx, r8
    rdx = v8746;

    // 0x140d9114a: mov r8, qword ptr [rbp - 0x1e0]
    r8 = v5316;

    // 0x140d91151: imul rdx, r8
    rdx = t333;

    // 0x140d91155: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7857;

    // 0x140d91159: sub r8, rcx
    r8 = t334;

    // 0x140d9115c: sub rdx, rcx
    rdx = t335;

    // 0x140d91169: add r8, rsi
    r8 = t336;

    // 0x140d9116c: imul rax, r8
    rax = t337;

    // 0x140d91170: sub rdx, rax
    rdx = t338;

    // 0x140d91173: add rdx, rsi
    rdx = t339;

    // 0x140d91176: sub r8, rax
    r8 = t340;

    // 0x140d91179: add rax, qword ptr [rbp - 8]
    rax = t341;

    // 0x140d9117d: imul rdx, rbx
    rdx = t342;

    // 0x140d91181: sub r8, rdx
    r8 = t343;

    // 0x140d91184: add rax, rdx
    rax = t344;

    // 0x140d9118b: add rax, r8
    rax = v8853;

    // 0x140d91196: mov rax, qword ptr [rbp - 0x70]
    rax = v4715;

    // 0x140d9119a: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v5329;

    // 0x140d911a4: mov rcx, qword ptr [rbp - 0x208]
    rcx = v4736;

    // 0x140d911af: add rdx, rcx
    rdx = v8895;

    // 0x140d911b2: add rdx, qword ptr [rbp - 0x1c8]
    rdx = v5594;

    // 0x140d911c9: mov rax, qword ptr [rbp - 0x200]
    rax = v5151;

    // 0x140d911d8: mov rax, qword ptr [rbp - 0x1f8]
    rax = v5166;

    // 0x140d911e7: mov rax, qword ptr [rbp - 0x88]
    rax = v4673;

    // 0x140d911ee: mov rsi, qword ptr [rbp - 0x1f0]
    rsi = v5342;

    // 0x140d911f8: mov rcx, qword ptr [rbp - 0x218]
    rcx = v4694;

    // 0x140d91203: add rdx, rcx
    rdx = v8974;

    // 0x140d91206: add rdx, qword ptr [rbp - 0x1d0]
    rdx = v5609;

    // 0x140d9121d: mov rdx, r11
    rdx = v8647;

    // 0x140d91220: add rdx, rdi
    rdx = t345;

    // 0x140d91223: mov rsi, r13
    rsi = v8619;

    // 0x140d91226: lea rax, [rdx + r13]
    rax = t346;

    // 0x140d9122a: neg rdx
    rdx = t347;

    // 0x140d9122d: mov rcx, rdx
    rcx = v9030;

    // 0x140d91230: mov r13, rdx
    r13 = v9030;

    // 0x140d91233: sub rcx, rsi
    rcx = t348;

    // 0x140d91236: add rcx, qword ptr [rbp - 0xa0]
    rcx = t349;

    // 0x140d9123d: imul rcx, r10
    rcx = v9050;

    // 0x140d91241: add rax, rcx
    rax = t350;

    // 0x140d91244: sub r13, rcx
    r13 = t351;

    // 0x140d91247: mov rcx, r14
    rcx = v8071;

    // 0x140d9124a: or rcx, rbx
    rcx = v8224;

    // 0x140d9124d: imul r13, rcx
    r13 = t352;

    // 0x140d91251: add r13, rax
    r13 = t353;

    // 0x140d9125e: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5368;

    // 0x140d91265: mov rcx, rdi
    rcx = v9101;

    // 0x140d91276: mov rax, rdi
    rax = v9101;

    // 0x140d9127c: mov r11, rax
    r11 = v9113;

    // 0x140d9127f: add rdx, rcx
    rdx = v9105;

    // 0x140d91282: mov r15, qword ptr [rbp - 0xb0]
    r15 = v5355;

    // 0x140d9128d: add r9, rdx
    r9 = v9120;

    // 0x140d91290: mov rax, qword ptr [rbp - 0x238]
    rax = v4331;

    // 0x140d91297: or rax, qword ptr [rbp - 0x230]
    rax = t354;

    // 0x140d9129e: mov rsi, rax
    rsi = v9144;

    // 0x140d912a8: mov r8, rax
    r8 = v9157;

    // 0x140d912ab: mov rcx, rdx
    rcx = v9158;

    // 0x140d912ae: or rcx, rsi
    rcx = v9153;

    // 0x140d912bb: mov rbx, rcx
    rbx = v9166;

    // 0x140d912c5: mov r10, rax
    r10 = v9181;

    // 0x140d912c8: mov rsi, rdx
    rsi = v9182;

    // 0x140d912d9: add rsi, rax
    rsi = v9192;

    // 0x140d912dc: add rsi, rbx
    rsi = v9177;

    // 0x140d912df: add r10, r11
    r10 = v9118;

    // 0x140d912fd: mov rax, rdi
    rax = v9101;

    // 0x140d91303: mov r9, rax
    r9 = v9238;

    // 0x140d91306: add rdx, r11
    rdx = v9230;

    // 0x140d91309: mov rax, r15
    rax = v9128;

    // 0x140d91310: add rax, rdx
    rax = v9245;

    // 0x140d91313: mov r11, rax
    r11 = v9259;

    // 0x140d91324: mov rax, r8
    rax = v9162;

    // 0x140d9132e: add rdx, r14
    rdx = v9282;

    // 0x140d91331: add rdx, rcx
    rdx = v9271;

    // 0x140d91334: add rax, r9
    rax = v9243;

    // 0x140d91342: mov rcx, qword ptr [rbp - 0x240]
    rcx = v4412;

    // 0x140d91351: add rax, r10
    rax = v9212;

    // 0x140d91371: mov r8, qword ptr [rbp - 0x18]
    r8 = v6775;

    // 0x140d91375: imul rcx, r8
    rcx = v9377;

    // 0x140d91386: add rax, qword ptr [rbp - 0x60]
    rax = t355;

    // 0x140d91394: add rdx, qword ptr [rbp - 0x48]
    rdx = t356;

    // 0x140d91398: mov r9, qword ptr [rbp - 0x30]
    r9 = v6684;

    // 0x140d9139c: imul rax, r9
    rax = t357;

    // 0x140d913a0: sub rcx, rax
    rcx = t358;

    // 0x140d913a3: add rdx, rcx
    rdx = t359;

    // 0x140d913a6: add rcx, qword ptr [rbp - 0x78]
    rcx = v9419;

    // 0x140d913aa: mov r10, qword ptr [rbp - 0x98]
    r10 = v4191;

    // 0x140d913b1: imul rdx, r10
    rdx = t360;

    // 0x140d913b5: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5199;

    // 0x140d913bc: sub rcx, rdx
    rcx = t361;

    // 0x140d913bf: sub rcx, rdi
    rcx = t362;

    // 0x140d913cc: add rsi, rcx
    rsi = t363;

    // 0x140d913d9: imul rcx, r8
    rcx = v9477;

    // 0x140d913e0: add rcx, rax
    rcx = t364;

    // 0x140d913e3: add rcx, rdx
    rcx = t365;

    // 0x140d913f0: add rax, rcx
    rax = t366;

    // 0x140d913f3: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4664;

    // 0x140d913fe: add rax, rsi
    rax = v9509;

    // 0x140d91439: add rax, qword ptr [rbp - 0x58]
    rax = t367;

    // 0x140d91442: mov rcx, rdi
    rcx = v9449;

    // 0x140d91445: mov r11, qword ptr [rbp - 0x68]
    r11 = v5290;

    // 0x140d9144c: add rcx, rax
    rcx = v9590;

    // 0x140d9144f: mov rax, rcx
    rax = v9598;

    // 0x140d91477: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5875;

    // 0x140d9147b: imul rax, rdx
    rax = v9637;

    // 0x140d91489: imul rsi, rdx
    rsi = v9645;

    // 0x140d9149a: imul rdx, r8
    rdx = v9653;

    // 0x140d914ae: imul rdi, r9
    rdi = t368;

    // 0x140d914b2: sub rsi, rdi
    rsi = t369;

    // 0x140d914bf: add r8, rsi
    r8 = t370;

    // 0x140d914c2: imul r8, qword ptr [rbp - 0x20]
    r8 = v9697;

    // 0x140d914c7: sub rsi, r8
    rsi = t371;

    // 0x140d914d4: add r9, rsi
    r9 = t372;

    // 0x140d914d7: imul r9, r10
    r9 = t373;

    // 0x140d914db: sub rsi, r9
    rsi = t374;

    // 0x140d914e8: add r10, rsi
    r10 = t375;

    // 0x140d914f5: add rax, rdi
    rax = t376;

    // 0x140d914f8: add rax, r8
    rax = t377;

    // 0x140d914fb: add rax, qword ptr [r12]
    rax = t378;

    // 0x140d914ff: add rax, r9
    rax = t379;

    // 0x140d91502: add rax, rcx
    rax = t380;

    // 0x140d91505: add rax, r10
    rax = v9801;

    // 0x140d9150f: pop rbp
    rbp = v2057;

    // 0x1403ed052: mov rsp, r12
    rsp = v7465;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7776;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8073;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8145;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8277;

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
    r9 = v8580;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8750;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8865;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8937;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8950;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9091;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v9849;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v9899;

    // 0x14001ac30: mov rdi, rcx
    rdi = v9843;

    // 0x14001ac3d: imul rdx, rax
    rdx = t381;

    // 0x14001ac41: mov r15, rdx
    r15 = v10116;

    // 0x14001ac44: shr r15, 0x20
    r15 = t382;

    // 0x14001ac48: mov rcx, rdx
    rcx = v10116;

    // 0x14001ac4b: shr rcx, 0x3c
    rcx = t383;

    // 0x14001ac4f: shr r15, cl
    r15 = t384;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = t385;

    // 0x14001ac5f: imul r15, rax
    r15 = t386;

    // 0x14001ac63: xor r15, rbx
    r15 = t387;

    // 0x14001ac70: imul rax, r15
    rax = t388;

    // 0x14001ac7e: xor r8, rax
    r8 = t389;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v10187;

    // 0x14027c200: mov rax, rcx
    rax = v10189;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t390;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t391;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t392;
    *(uint8_t*)0x7fff001fee4e = t393;
    *(uint8_t*)0x7fff001fee4d = t394;
    *(uint8_t*)0x7fff001fee4c = t395;
    *(uint8_t*)0x7fff001fee4b = t396;
    *(uint8_t*)0x7fff001fee4a = t397;
    *(uint8_t*)0x7fff001fee49 = t398;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t399;
    *(uint8_t*)0x7fff001fee76 = t400;
    *(uint8_t*)0x7fff001fee75 = t401;
    *(uint8_t*)0x7fff001fee74 = t402;
    *(uint8_t*)0x7fff001fee73 = t403;
    *(uint8_t*)0x7fff001fee72 = t404;
    *(uint8_t*)0x7fff001fee71 = t405;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t406;
    *(uint8_t*)0x7fff001fee96 = t407;
    *(uint8_t*)0x7fff001fee95 = t408;
    *(uint8_t*)0x7fff001fee94 = t409;
    *(uint8_t*)0x7fff001fee93 = t410;
    *(uint8_t*)0x7fff001fee92 = t411;
    *(uint8_t*)0x7fff001fee91 = t412;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t413;
    *(uint8_t*)0x7fff001feece = t414;
    *(uint8_t*)0x7fff001feecd = t415;
    *(uint8_t*)0x7fff001feecc = t416;
    *(uint8_t*)0x7fff001feecb = t417;
    *(uint8_t*)0x7fff001feeca = t418;
    *(uint8_t*)0x7fff001feec9 = t419;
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
    *(uint8_t*)0x7fff001fee27 = t420;
    *(uint8_t*)0x7fff001fee26 = t421;
    *(uint8_t*)0x7fff001fee25 = t422;
    *(uint8_t*)0x7fff001fee24 = t423;
    *(uint8_t*)0x7fff001fee23 = t424;
    *(uint8_t*)0x7fff001fee22 = t425;
    *(uint8_t*)0x7fff001fee21 = t426;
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
    *(uint8_t*)0x7fff001fef2f = t427;
    *(uint8_t*)0x7fff001fef2e = t428;
    *(uint8_t*)0x7fff001fef2d = t429;
    *(uint8_t*)0x7fff001fef2c = t430;
    *(uint8_t*)0x7fff001fef2b = t431;
    *(uint8_t*)0x7fff001fef2a = t432;
    *(uint8_t*)0x7fff001fef29 = t433;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t434;
    *(uint8_t*)0x7fff001fef3e = t435;
    *(uint8_t*)0x7fff001fef3d = t436;
    *(uint8_t*)0x7fff001fef3c = t437;
    *(uint8_t*)0x7fff001fef3b = t438;
    *(uint8_t*)0x7fff001fef3a = t439;
    *(uint8_t*)0x7fff001fef39 = t440;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t441;
    *(uint8_t*)0x7fff001fef46 = t442;
    *(uint8_t*)0x7fff001fef45 = t443;
    *(uint8_t*)0x7fff001fef44 = t444;
    *(uint8_t*)0x7fff001fef43 = t445;
    *(uint8_t*)0x7fff001fef42 = t446;
    *(uint8_t*)0x7fff001fef41 = t447;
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
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t448;
    *(uint8_t*)0x7fff001fef66 = t449;
    *(uint8_t*)0x7fff001fef65 = t450;
    *(uint8_t*)0x7fff001fef64 = t451;
    *(uint8_t*)0x7fff001fef63 = t452;
    *(uint8_t*)0x7fff001fef62 = t453;
    *(uint8_t*)0x7fff001fef61 = t454;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t455;
    *(uint8_t*)0x7fff001fef96 = t456;
    *(uint8_t*)0x7fff001fef95 = t457;
    *(uint8_t*)0x7fff001fef94 = t458;
    *(uint8_t*)0x7fff001fef93 = t459;
    *(uint8_t*)0x7fff001fef92 = t460;
    *(uint8_t*)0x7fff001fef91 = t461;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t462;
    *(uint8_t*)0x7fff001fef9e = t463;
    *(uint8_t*)0x7fff001fef9d = t464;
    *(uint8_t*)0x7fff001fef9c = t465;
    *(uint8_t*)0x7fff001fef9b = t466;
    *(uint8_t*)0x7fff001fef9a = t467;
    *(uint8_t*)0x7fff001fef99 = t468;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t469;
    *(uint8_t*)0x7fff001fefb6 = t470;
    *(uint8_t*)0x7fff001fefb5 = t471;
    *(uint8_t*)0x7fff001fefb4 = t472;
    *(uint8_t*)0x7fff001fefb3 = t473;
    *(uint8_t*)0x7fff001fefb2 = t474;
    *(uint8_t*)0x7fff001fefb1 = t475;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140475421: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14245d5d7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14245d5e8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d8fd70: push rbp
    *(uint8_t*)0x7fff001fee37 = t448;
    *(uint8_t*)0x7fff001fee36 = t449;
    *(uint8_t*)0x7fff001fee35 = t450;
    *(uint8_t*)0x7fff001fee34 = t451;
    *(uint8_t*)0x7fff001fee33 = t452;
    *(uint8_t*)0x7fff001fee32 = t453;
    *(uint8_t*)0x7fff001fee31 = t454;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d8fd80: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = t476;
    *(uint8_t*)0x7fff001fec0e = t477;
    *(uint8_t*)0x7fff001fec0d = t478;
    *(uint8_t*)0x7fff001fec0c = t479;
    *(uint8_t*)0x7fff001fec0b = t480;
    *(uint8_t*)0x7fff001fec0a = t481;
    *(uint8_t*)0x7fff001fec09 = t482;
    *(uint64_t*)0x7fff001fec08 = v2792;

    // 0x140d8fd95: mov qword ptr [rbp - 0x210], r14
    *(uint8_t*)0x7fff001fec27 = t483;
    *(uint8_t*)0x7fff001fec26 = t484;
    *(uint8_t*)0x7fff001fec25 = t485;
    *(uint8_t*)0x7fff001fec24 = t486;
    *(uint8_t*)0x7fff001fec23 = t487;
    *(uint8_t*)0x7fff001fec22 = t488;
    *(uint8_t*)0x7fff001fec21 = t489;
    *(uint64_t*)0x7fff001fec20 = v2807;

    // 0x140d8fdac: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = t490;
    *(uint8_t*)0x7fff001fec16 = t491;
    *(uint8_t*)0x7fff001fec15 = t492;
    *(uint8_t*)0x7fff001fec14 = t493;
    *(uint8_t*)0x7fff001fec13 = t494;
    *(uint8_t*)0x7fff001fec12 = t495;
    *(uint8_t*)0x7fff001fec11 = t496;
    *(uint64_t*)0x7fff001fec10 = v2826;

    // 0x140d8fdbe: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = t497;
    *(uint8_t*)0x7fff001fecc6 = t498;
    *(uint8_t*)0x7fff001fecc5 = t499;
    *(uint8_t*)0x7fff001fecc4 = t500;
    *(uint8_t*)0x7fff001fecc3 = t501;
    *(uint8_t*)0x7fff001fecc2 = t502;
    *(uint8_t*)0x7fff001fecc1 = t503;
    *(uint64_t*)0x7fff001fecc0 = v2853;

    // 0x140d8fdc5: cmp rax, rcx
    *(bytes<0>*)<sym> = t504;

    // 0x140d8fdc8: mov ecx, r14d
    *(bytes<0>*)<sym> = t505;

    // 0x140d8fdcb: adc ecx, 0
    *(bytes<0>*)<sym> = t506;

    // 0x140d8fdd5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t507;
    *(uint8_t*)0x7fff001fedb6 = t508;
    *(uint8_t*)0x7fff001fedb5 = t509;
    *(uint8_t*)0x7fff001fedb4 = t510;
    *(uint8_t*)0x7fff001fedb3 = t511;
    *(uint8_t*)0x7fff001fedb2 = t512;
    *(uint8_t*)0x7fff001fedb1 = t513;
    *(uint64_t*)0x7fff001fedb0 = v2898;

    // 0x140d8fdf0: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4c6b6f907ea426d9;

    // 0x140d8fdf6: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2937;

    // 0x140d8fe06: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4c6b6f907ea426da;

    // 0x140d8fe0c: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2967;

    // 0x140d8fe1e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t514;
    *(uint8_t*)0x7fff001fedfe = t515;
    *(uint8_t*)0x7fff001fedfd = t516;
    *(uint8_t*)0x7fff001fedfc = t517;
    *(uint8_t*)0x7fff001fedfb = t518;
    *(uint8_t*)0x7fff001fedfa = t519;
    *(uint8_t*)0x7fff001fedf9 = t520;
    *(uint64_t*)0x7fff001fedf8 = v2990;

    // 0x140d8fe2e: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfffb67948d221100;

    // 0x140d8fe34: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3022;

    // 0x140d8fe45: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1876d93df44bae9f;

    // 0x140d8fe58: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1876d93df44baea0;

    // 0x140d8fe68: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = t521;
    *(uint8_t*)0x7fff001febee = t522;
    *(uint8_t*)0x7fff001febed = t523;
    *(uint8_t*)0x7fff001febec = t524;
    *(uint8_t*)0x7fff001febeb = t525;
    *(uint8_t*)0x7fff001febea = t526;
    *(uint8_t*)0x7fff001febe9 = t527;
    *(uint64_t*)0x7fff001febe8 = v3073;

    // 0x140d8fef2: cmp r8, rcx
    *(bytes<0>*)<sym> = t528;

    // 0x140d8fef8: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3242;

    // 0x140d8ff0d: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = t529;
    *(uint8_t*)0x7fff001fec8e = t530;
    *(uint8_t*)0x7fff001fec8d = t531;
    *(uint8_t*)0x7fff001fec8c = t532;
    *(uint8_t*)0x7fff001fec8b = t533;
    *(uint8_t*)0x7fff001fec8a = t534;
    *(uint8_t*)0x7fff001fec89 = t535;
    *(uint64_t*)0x7fff001fec88 = v3105;

    // 0x140d8ff39: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = t536;
    *(uint8_t*)0x7fff001fec96 = t537;
    *(uint8_t*)0x7fff001fec95 = t538;
    *(uint8_t*)0x7fff001fec94 = t539;
    *(uint8_t*)0x7fff001fec93 = t540;
    *(uint8_t*)0x7fff001fec92 = t541;
    *(uint8_t*)0x7fff001fec91 = t542;
    *(uint64_t*)0x7fff001fec90 = v3190;

    // 0x140d8ff4e: cmp r8, rcx
    *(bytes<0>*)<sym> = t543;

    // 0x140d8ff54: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3363;

    // 0x140d8ff5b: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = t544;

    // 0x140d8ff9b: cmp r8, rcx
    *(bytes<0>*)<sym> = t545;

    // 0x140d8ffa1: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3467;

    // 0x140d8ffa8: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3480;

    // 0x140d8ffb3: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v3075;

    // 0x140d9002f: cmp rdx, rcx
    *(bytes<0>*)<sym> = t546;

    // 0x140d90035: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3649;

    // 0x140d9004b: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = t547;
    *(uint8_t*)0x7fff001fecb6 = t548;
    *(uint8_t*)0x7fff001fecb5 = t549;
    *(uint8_t*)0x7fff001fecb4 = t550;
    *(uint8_t*)0x7fff001fecb3 = t551;
    *(uint8_t*)0x7fff001fecb2 = t552;
    *(uint8_t*)0x7fff001fecb1 = t553;
    *(uint64_t*)0x7fff001fecb0 = v3557;

    // 0x140d9007a: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = t554;
    *(uint8_t*)0x7fff001fecce = t555;
    *(uint8_t*)0x7fff001feccd = t556;
    *(uint8_t*)0x7fff001feccc = t557;
    *(uint8_t*)0x7fff001feccb = t558;
    *(uint8_t*)0x7fff001fecca = t559;
    *(uint8_t*)0x7fff001fecc9 = t560;
    *(uint64_t*)0x7fff001fecc8 = v3630;

    // 0x140d9008f: cmp r8, rcx
    *(bytes<0>*)<sym> = t561;

    // 0x140d90096: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v3774;

    // 0x140d900cd: mov r8d, r15d
    *(bytes<0>*)<sym> = t562;

    // 0x140d900e7: cmp r10, rcx
    *(bytes<0>*)<sym> = t563;

    // 0x140d900ed: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3888;

    // 0x140d90167: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t564;
    *(uint8_t*)0x7fff001fed5e = t565;
    *(uint8_t*)0x7fff001fed5d = t566;
    *(uint8_t*)0x7fff001fed5c = t567;
    *(uint8_t*)0x7fff001fed5b = t568;
    *(uint8_t*)0x7fff001fed5a = t569;
    *(uint8_t*)0x7fff001fed59 = t570;
    *(uint64_t*)0x7fff001fed58 = v3903;

    // 0x140d9019d: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t571;
    *(uint8_t*)0x7fff001fecfe = t572;
    *(uint8_t*)0x7fff001fecfd = t573;
    *(uint8_t*)0x7fff001fecfc = t574;
    *(uint8_t*)0x7fff001fecfb = t575;
    *(uint8_t*)0x7fff001fecfa = t576;
    *(uint8_t*)0x7fff001fecf9 = t577;
    *(uint64_t*)0x7fff001fecf8 = v4014;

    // 0x140d901ed: movzx eax, r8b
    *(bytes<0>*)<sym> = t578;
    *(bytes<0>*)<sym> = t579;

    // 0x140d901f1: and eax, edi
    *(bytes<0>*)<sym> = t580;

    // 0x140d901f3: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t581;
    *(uint8_t*)0x7fff001fed9e = t582;
    *(uint8_t*)0x7fff001fed9d = t583;
    *(uint8_t*)0x7fff001fed9c = t584;
    *(uint8_t*)0x7fff001fed9b = t585;
    *(uint8_t*)0x7fff001fed9a = t586;
    *(uint8_t*)0x7fff001fed99 = t587;
    *(uint64_t*)0x7fff001fed98 = v4191;

    // 0x140d90218: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3071;

    // 0x140d90222: movzx ecx, dil
    *(bytes<0>*)<sym> = t588;
    *(bytes<0>*)<sym> = t589;

    // 0x140d90226: and esi, ecx
    *(bytes<0>*)<sym> = t590;

    // 0x140d9022c: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4277;

    // 0x140d90236: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0xd9;
    *(uint8_t*)0x7fff001fed7e = 0x24;
    *(uint8_t*)0x7fff001fed7d = 0x48;
    *(uint8_t*)0x7fff001fed7c = 0x8a;
    *(uint8_t*)0x7fff001fed7b = 0x13;
    *(uint8_t*)0x7fff001fed7a = 0x9d;
    *(uint8_t*)0x7fff001fed79 = 0x58;
    *(uint64_t*)0x7fff001fed78 = v2918;

    // 0x140d9024c: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = t591;
    *(uint8_t*)0x7fff001febfe = t592;
    *(uint8_t*)0x7fff001febfd = t593;
    *(uint8_t*)0x7fff001febfc = t594;
    *(uint8_t*)0x7fff001febfb = t595;
    *(uint8_t*)0x7fff001febfa = t596;
    *(uint8_t*)0x7fff001febf9 = t597;
    *(uint64_t*)0x7fff001febf8 = v4331;

    // 0x140d9025d: movzx edx, al
    *(bytes<0>*)<sym> = t598;
    *(bytes<0>*)<sym> = t599;

    // 0x140d90260: and edx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t600;

    // 0x140d90263: mov qword ptr [rbp - 0x230], rdx
    *(uint8_t*)0x7fff001fec07 = t601;
    *(uint8_t*)0x7fff001fec06 = t602;
    *(uint8_t*)0x7fff001fec05 = t603;
    *(uint8_t*)0x7fff001fec04 = t604;
    *(uint8_t*)0x7fff001fec03 = t605;
    *(uint8_t*)0x7fff001fec02 = t606;
    *(uint8_t*)0x7fff001fec01 = t607;
    *(uint64_t*)0x7fff001fec00 = v4370;

    // 0x140d9026d: mov esi, eax
    *(bytes<0>*)<sym> = t608;

    // 0x140d9026f: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t609;
    *(uint8_t*)0x7fff001fee0e = t610;
    *(uint8_t*)0x7fff001fee0d = t611;
    *(uint8_t*)0x7fff001fee0c = t612;
    *(uint64_t*)0x7fff001fee08 = v4391;

    // 0x140d90273: or eax, r14d
    *(bytes<0>*)<sym> = t613;

    // 0x140d9027f: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v4412;

    // 0x140d9029c: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t614;
    *(uint8_t*)0x7fff001fed96 = t615;
    *(uint8_t*)0x7fff001fed95 = t616;
    *(uint8_t*)0x7fff001fed94 = t617;
    *(uint8_t*)0x7fff001fed93 = t618;
    *(uint8_t*)0x7fff001fed92 = t619;
    *(uint8_t*)0x7fff001fed91 = t620;
    *(uint64_t*)0x7fff001fed90 = v4452;

    // 0x140d902ed: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t621;
    *(uint8_t*)0x7fff001fede6 = t622;
    *(uint8_t*)0x7fff001fede5 = t623;
    *(uint8_t*)0x7fff001fede4 = t624;
    *(uint8_t*)0x7fff001fede3 = t625;
    *(uint8_t*)0x7fff001fede2 = t626;
    *(uint8_t*)0x7fff001fede1 = t627;
    *(uint64_t*)0x7fff001fede0 = v4526;

    // 0x140d9036d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4631;

    // 0x140d90379: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4649;

    // 0x140d90393: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t628;
    *(uint8_t*)0x7fff001fedae = t629;
    *(uint8_t*)0x7fff001fedad = t630;
    *(uint8_t*)0x7fff001fedac = t631;
    *(uint8_t*)0x7fff001fedab = t632;
    *(uint8_t*)0x7fff001fedaa = t633;
    *(uint8_t*)0x7fff001feda9 = t634;
    *(uint64_t*)0x7fff001feda8 = v4673;

    // 0x140d903a7: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = t635;
    *(uint8_t*)0x7fff001fec1e = t636;
    *(uint8_t*)0x7fff001fec1d = t637;
    *(uint8_t*)0x7fff001fec1c = t638;
    *(uint8_t*)0x7fff001fec1b = t639;
    *(uint8_t*)0x7fff001fec1a = t640;
    *(uint8_t*)0x7fff001fec19 = t641;
    *(uint64_t*)0x7fff001fec18 = v4694;

    // 0x140d903bb: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t642;
    *(uint8_t*)0x7fff001fedc6 = t643;
    *(uint8_t*)0x7fff001fedc5 = t644;
    *(uint8_t*)0x7fff001fedc4 = t645;
    *(uint8_t*)0x7fff001fedc3 = t646;
    *(uint8_t*)0x7fff001fedc2 = t647;
    *(uint8_t*)0x7fff001fedc1 = t648;
    *(uint64_t*)0x7fff001fedc0 = v4715;

    // 0x140d903cc: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = t649;
    *(uint8_t*)0x7fff001fec2e = t650;
    *(uint8_t*)0x7fff001fec2d = t651;
    *(uint8_t*)0x7fff001fec2c = t652;
    *(uint8_t*)0x7fff001fec2b = t653;
    *(uint8_t*)0x7fff001fec2a = t654;
    *(uint8_t*)0x7fff001fec29 = t655;
    *(uint64_t*)0x7fff001fec28 = v4736;

    // 0x140d903e0: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t656;
    *(uint8_t*)0x7fff001fed66 = t657;
    *(uint8_t*)0x7fff001fed65 = t658;
    *(uint8_t*)0x7fff001fed64 = t659;
    *(uint8_t*)0x7fff001fed63 = t660;
    *(uint8_t*)0x7fff001fed62 = t661;
    *(uint8_t*)0x7fff001fed61 = t662;
    *(uint64_t*)0x7fff001fed60 = v4757;

    // 0x140d903f4: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t663;
    *(uint8_t*)0x7fff001fec76 = t664;
    *(uint8_t*)0x7fff001fec75 = t665;
    *(uint8_t*)0x7fff001fec74 = t666;
    *(uint8_t*)0x7fff001fec73 = t667;
    *(uint8_t*)0x7fff001fec72 = t668;
    *(uint8_t*)0x7fff001fec71 = t669;
    *(uint64_t*)0x7fff001fec70 = v4778;

    // 0x140d90409: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t670;
    *(uint8_t*)0x7fff001fede6 = t671;
    *(uint8_t*)0x7fff001fede5 = t672;
    *(uint8_t*)0x7fff001fede4 = t673;
    *(uint8_t*)0x7fff001fede3 = t674;
    *(uint8_t*)0x7fff001fede2 = t675;
    *(uint8_t*)0x7fff001fede1 = t676;
    *(uint64_t*)0x7fff001fede0 = v4799;

    // 0x140d9041a: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t677;
    *(uint8_t*)0x7fff001fec9e = t678;
    *(uint8_t*)0x7fff001fec9d = t679;
    *(uint8_t*)0x7fff001fec9c = t680;
    *(uint8_t*)0x7fff001fec9b = t681;
    *(uint8_t*)0x7fff001fec9a = t682;
    *(uint8_t*)0x7fff001fec99 = t683;
    *(uint64_t*)0x7fff001fec98 = v4820;

    // 0x140d90432: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = t684;
    *(uint8_t*)0x7fff001fed2e = t685;
    *(uint8_t*)0x7fff001fed2d = t686;
    *(uint8_t*)0x7fff001fed2c = t687;
    *(uint8_t*)0x7fff001fed2b = t688;
    *(uint8_t*)0x7fff001fed2a = t689;
    *(uint8_t*)0x7fff001fed29 = t690;
    *(uint64_t*)0x7fff001fed28 = v4841;

    // 0x140d90446: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t691;
    *(uint8_t*)0x7fff001fecde = t692;
    *(uint8_t*)0x7fff001fecdd = t693;
    *(uint8_t*)0x7fff001fecdc = t694;
    *(uint8_t*)0x7fff001fecdb = t695;
    *(uint8_t*)0x7fff001fecda = t696;
    *(uint8_t*)0x7fff001fecd9 = t697;
    *(uint64_t*)0x7fff001fecd8 = v4862;

    // 0x140d90458: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4664;

    // 0x140d90484: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4938;

    // 0x140d904f7: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t698;
    *(uint8_t*)0x7fff001fec7e = t699;
    *(uint8_t*)0x7fff001fec7d = t700;
    *(uint8_t*)0x7fff001fec7c = t701;
    *(uint8_t*)0x7fff001fec7b = t702;
    *(uint8_t*)0x7fff001fec7a = t703;
    *(uint8_t*)0x7fff001fec79 = t704;
    *(uint64_t*)0x7fff001fec78 = v5066;

    // 0x140d904fe: movzx eax, r11b
    *(bytes<0>*)<sym> = t705;
    *(bytes<0>*)<sym> = t706;

    // 0x140d90550: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t707;
    *(uint8_t*)0x7fff001fece6 = t708;
    *(uint8_t*)0x7fff001fece5 = t709;
    *(uint8_t*)0x7fff001fece4 = t710;
    *(uint8_t*)0x7fff001fece3 = t711;
    *(uint8_t*)0x7fff001fece2 = t712;
    *(uint8_t*)0x7fff001fece1 = t713;
    *(uint64_t*)0x7fff001fece0 = v5136;

    // 0x140d9055f: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = t714;
    *(uint8_t*)0x7fff001fec36 = t715;
    *(uint8_t*)0x7fff001fec35 = t716;
    *(uint8_t*)0x7fff001fec34 = t717;
    *(uint8_t*)0x7fff001fec33 = t718;
    *(uint8_t*)0x7fff001fec32 = t719;
    *(uint8_t*)0x7fff001fec31 = t720;
    *(uint64_t*)0x7fff001fec30 = v5151;

    // 0x140d9056e: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v5166;

    // 0x140d9057c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t721;
    *(uint8_t*)0x7fff001fed96 = t722;
    *(uint8_t*)0x7fff001fed95 = t723;
    *(uint8_t*)0x7fff001fed94 = t724;
    *(uint8_t*)0x7fff001fed93 = t725;
    *(uint8_t*)0x7fff001fed92 = t726;
    *(uint8_t*)0x7fff001fed91 = t727;
    *(uint64_t*)0x7fff001fed90 = v5181;

    // 0x140d90586: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x2f;
    *(uint8_t*)0x7fff001feda6 = 0x6a;
    *(uint8_t*)0x7fff001feda5 = 0x4e;
    *(uint8_t*)0x7fff001feda4 = 0x55;
    *(uint8_t*)0x7fff001feda3 = 0xd6;
    *(uint8_t*)0x7fff001feda2 = 0xa6;
    *(uint8_t*)0x7fff001feda1 = 0x2f;
    *(uint64_t*)0x7fff001feda0 = v5199;

    // 0x140d90591: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5212;

    // 0x140d9059c: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t728;
    *(uint8_t*)0x7fff001fed16 = t729;
    *(uint8_t*)0x7fff001fed15 = t730;
    *(uint8_t*)0x7fff001fed14 = t731;
    *(uint8_t*)0x7fff001fed13 = t732;
    *(uint8_t*)0x7fff001fed12 = t733;
    *(uint8_t*)0x7fff001fed11 = t734;
    *(uint64_t*)0x7fff001fed10 = v5225;

    // 0x140d905a7: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5238;

    // 0x140d905b2: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t735;
    *(uint8_t*)0x7fff001fed06 = t736;
    *(uint8_t*)0x7fff001fed05 = t737;
    *(uint8_t*)0x7fff001fed04 = t738;
    *(uint8_t*)0x7fff001fed03 = t739;
    *(uint8_t*)0x7fff001fed02 = t740;
    *(uint8_t*)0x7fff001fed01 = t741;
    *(uint64_t*)0x7fff001fed00 = v5251;

    // 0x140d905bd: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5264;

    // 0x140d905cb: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5277;

    // 0x140d905d6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v5290;

    // 0x140d905e1: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v5303;

    // 0x140d905ef: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = t742;
    *(uint8_t*)0x7fff001fec56 = t743;
    *(uint8_t*)0x7fff001fec55 = t744;
    *(uint8_t*)0x7fff001fec54 = t745;
    *(uint8_t*)0x7fff001fec53 = t746;
    *(uint8_t*)0x7fff001fec52 = t747;
    *(uint8_t*)0x7fff001fec51 = t748;
    *(uint64_t*)0x7fff001fec50 = v5316;

    // 0x140d905fd: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v5329;

    // 0x140d9060b: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v5342;

    // 0x140d90619: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5355;

    // 0x140d90627: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5368;

    // 0x140d90661: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v5401;

    // 0x140d906e1: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5549;

    // 0x140d906ed: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5564;

    // 0x140d906fc: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5579;

    // 0x140d90708: mov qword ptr [rbp - 0x1c8], r14
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v5594;

    // 0x140d90717: mov qword ptr [rbp - 0x1d0], r15
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v5609;

    // 0x140d90733: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5647;

    // 0x140d90744: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5395;

    // 0x140d90782: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v5745;

    // 0x140d907c9: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d907d0: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5847;

    // 0x140d90834: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5960;

    // 0x140d9087c: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v6043;

    // 0x140d90887: mov qword ptr [rax + rsi], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6043;

    // 0x140d908ed: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6188;

    // 0x140d9094b: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001fed53 = 0xe;
    *(uint8_t*)0x7fff001fed52 = 0xc8;
    *(uint8_t*)0x7fff001fed51 = 0xe5;
    *(uint32_t*)0x7fff001fed50 = 0xec8e534;

    // 0x140d9096f: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5875;

    // 0x140d90a8e: mov ecx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t544;

    // 0x140d90a97: movzx ecx, cl
    *(bytes<0>*)<sym> = t749;
    *(bytes<0>*)<sym> = t750;

    // 0x140d90a9e: and edi, ecx
    *(bytes<0>*)<sym> = t751;

    // 0x140d90aa0: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t752;
    *(uint8_t*)0x7fff001fee06 = t753;
    *(uint8_t*)0x7fff001fee05 = t754;
    *(uint8_t*)0x7fff001fee04 = t755;
    *(uint8_t*)0x7fff001fee03 = t756;
    *(uint8_t*)0x7fff001fee02 = t757;
    *(uint8_t*)0x7fff001fee01 = t758;
    *(uint64_t*)0x7fff001fee00 = v6684;

    // 0x140d90adb: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t759;
    *(uint8_t*)0x7fff001fedd6 = t760;
    *(uint8_t*)0x7fff001fedd5 = t761;
    *(uint8_t*)0x7fff001fedd4 = t762;
    *(uint8_t*)0x7fff001fedd3 = t763;
    *(uint8_t*)0x7fff001fedd2 = t764;
    *(uint8_t*)0x7fff001fedd1 = t765;
    *(uint64_t*)0x7fff001fedd0 = v6753;

    // 0x140d90ae6: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v6775;

    // 0x140d90b4f: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t766;
    *(uint8_t*)0x7fff001fedee = t767;
    *(uint8_t*)0x7fff001feded = t768;
    *(uint8_t*)0x7fff001fedec = t769;
    *(uint8_t*)0x7fff001fedeb = t770;
    *(uint8_t*)0x7fff001fedea = t771;
    *(uint8_t*)0x7fff001fede9 = t772;
    *(uint64_t*)0x7fff001fede8 = v6898;

    // 0x140d90bd6: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t773;
    *(uint8_t*)0x7fff001fedde = t774;
    *(uint8_t*)0x7fff001feddd = t775;
    *(uint8_t*)0x7fff001feddc = t776;
    *(uint8_t*)0x7fff001feddb = t777;
    *(uint8_t*)0x7fff001fedda = t778;
    *(uint8_t*)0x7fff001fedd9 = t779;
    *(uint64_t*)0x7fff001fedd8 = v7037;

    // 0x140d90c1a: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t780;
    *(uint8_t*)0x7fff001fee2e = t781;
    *(uint8_t*)0x7fff001fee2d = t782;
    *(uint8_t*)0x7fff001fee2c = t783;
    *(uint8_t*)0x7fff001fee2b = t784;
    *(uint8_t*)0x7fff001fee2a = t785;
    *(uint8_t*)0x7fff001fee29 = t786;
    *(uint64_t*)0x7fff001fee28 = v7131;

    // 0x140d90ce8: cmp r10, qword ptr [rbp - 0x220]
    *(bytes<0>*)<sym> = t787;

    // 0x140d90cf6: adc r14d, 0
    *(bytes<0>*)<sym> = t788;

    // 0x140d90cfa: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x140d90cfe: adc r14d, -1
    *(bytes<0>*)<sym> = t789;

    // 0x140d90d05: cmp rdx, r10
    *(bytes<0>*)<sym> = t790;

    // 0x140d90d08: adc r14d, esi
    *(bytes<0>*)<sym> = t791;

    // 0x140d90d15: mov qword ptr [rbx + r12], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v6582;

    // 0x140d90d20: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t792;
    *(uint8_t*)0x7fff001fee46 = t793;
    *(uint8_t*)0x7fff001fee45 = t794;
    *(uint8_t*)0x7fff001fee44 = t795;
    *(uint8_t*)0x7fff001fee43 = t796;
    *(uint8_t*)0x7fff001fee42 = t797;
    *(uint8_t*)0x7fff001fee41 = t798;
    *(uint64_t*)0x7fff001fee40 = v7119;

    // 0x140d90e13: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t799;
    *(uint8_t*)0x7fff001fee4e = t800;
    *(uint8_t*)0x7fff001fee4d = t801;
    *(uint8_t*)0x7fff001fee4c = t802;
    *(uint8_t*)0x7fff001fee4b = t803;
    *(uint8_t*)0x7fff001fee4a = t804;
    *(uint8_t*)0x7fff001fee49 = t805;
    *(uint64_t*)0x7fff001fee48 = v7776;

    // 0x140d90e3e: mov qword ptr [r12 + 0x18], rdx
    *(uint64_t*)0x7fff001fee58 = v7818;

    // 0x140d90e43: mov qword ptr [r12 + 0x10], rax
    *(uint64_t*)0x7fff001fee50 = v7805;

    // 0x140d90e58: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x7f;
    *(uint8_t*)0x7fff001fedb6 = 0x37;
    *(uint8_t*)0x7fff001fedb5 = 0x53;
    *(uint8_t*)0x7fff001fedb4 = 0x2a;
    *(uint8_t*)0x7fff001fedb3 = 0x39;
    *(uint8_t*)0x7fff001fedb2 = 0x89;
    *(uint8_t*)0x7fff001fedb1 = 0x37;
    *(uint64_t*)0x7fff001fedb0 = v7857;

    // 0x140d90e69: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v7878;

    // 0x140d90efe: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t806;
    *(uint8_t*)0x7fff001fee76 = t807;
    *(uint8_t*)0x7fff001fee75 = t808;
    *(uint8_t*)0x7fff001fee74 = t809;
    *(uint8_t*)0x7fff001fee73 = t810;
    *(uint8_t*)0x7fff001fee72 = t811;
    *(uint8_t*)0x7fff001fee71 = t812;
    *(uint64_t*)0x7fff001fee70 = v8073;

    // 0x140d90f26: mov qword ptr [r12 + 0x38], rax
    *(uint64_t*)0x7fff001fee78 = v8102;

    // 0x140d90f2b: mov qword ptr [r12 + 0x40], rdx
    *(uint64_t*)0x7fff001fee80 = v8115;

    // 0x140d90f37: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t813;
    *(uint8_t*)0x7fff001fee8e = t814;
    *(uint8_t*)0x7fff001fee8d = t815;
    *(uint8_t*)0x7fff001fee8c = t816;
    *(uint8_t*)0x7fff001fee8b = t817;
    *(uint8_t*)0x7fff001fee8a = t818;
    *(uint8_t*)0x7fff001fee89 = t819;
    *(uint64_t*)0x7fff001fee88 = v8145;

    // 0x140d90faa: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t820;
    *(uint8_t*)0x7fff001fee96 = t821;
    *(uint8_t*)0x7fff001fee95 = t822;
    *(uint8_t*)0x7fff001fee94 = t823;
    *(uint8_t*)0x7fff001fee93 = t824;
    *(uint8_t*)0x7fff001fee92 = t825;
    *(uint8_t*)0x7fff001fee91 = t826;
    *(uint64_t*)0x7fff001fee90 = v8277;

    // 0x140d90fd5: mov qword ptr [r12 + 0x58], rax
    *(uint64_t*)0x7fff001fee98 = v8300;

    // 0x140d90fda: mov qword ptr [r12 + 0x60], rdx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v8319;

    // 0x140d91011: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xfffffffffffc0001;

    // 0x140d91021: cmp rdx, rax
    *(bytes<0>*)<sym> = v8384;

    // 0x140d91028: mov qword ptr [r12 + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8369;

    // 0x140d9109a: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t827;
    *(uint8_t*)0x7fff001fef2e = t828;
    *(uint8_t*)0x7fff001fef2d = t829;
    *(uint8_t*)0x7fff001fef2c = t830;
    *(uint8_t*)0x7fff001fef2b = t831;
    *(uint8_t*)0x7fff001fef2a = t832;
    *(uint8_t*)0x7fff001fef29 = t833;
    *(uint64_t*)0x7fff001fef28 = v8580;

    // 0x140d91138: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8750;

    // 0x140d9118e: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t834;
    *(uint8_t*)0x7fff001fef3e = t835;
    *(uint8_t*)0x7fff001fef3d = t836;
    *(uint8_t*)0x7fff001fef3c = t837;
    *(uint8_t*)0x7fff001fef3b = t838;
    *(uint8_t*)0x7fff001fef3a = t839;
    *(uint8_t*)0x7fff001fef39 = t840;
    *(uint64_t*)0x7fff001fef38 = v8865;

    // 0x140d911b9: mov qword ptr [r12 + 0x110], rax
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v8888;

    // 0x140d911c1: mov qword ptr [r12 + 0x118], rdx
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v8907;

    // 0x140d911d0: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t841;
    *(uint8_t*)0x7fff001fef66 = t842;
    *(uint8_t*)0x7fff001fef65 = t843;
    *(uint8_t*)0x7fff001fef64 = t844;
    *(uint8_t*)0x7fff001fef63 = t845;
    *(uint8_t*)0x7fff001fef62 = t846;
    *(uint8_t*)0x7fff001fef61 = t847;
    *(uint64_t*)0x7fff001fef60 = v8937;

    // 0x140d911df: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8950;

    // 0x140d9120d: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v8986;

    // 0x140d91215: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v8967;

    // 0x140d9133a: mov qword ptr [r12 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t848;
    *(uint8_t*)0x7fff001fefb6 = t849;
    *(uint8_t*)0x7fff001fefb5 = t850;
    *(uint8_t*)0x7fff001fefb4 = t851;
    *(uint8_t*)0x7fff001fefb3 = t852;
    *(uint8_t*)0x7fff001fefb2 = t853;
    *(uint8_t*)0x7fff001fefb1 = t854;
    *(uint64_t*)0x7fff001fefb0 = v9091;

    // 0x140d91357: mov qword ptr [r12 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v9347;

    // 0x140d9135f: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v9339;

    // 0x140d91401: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t855;
    *(uint8_t*)0x7fff001fefde = t856;
    *(uint8_t*)0x7fff001fefdd = t857;
    *(uint8_t*)0x7fff001fefdc = t858;
    *(uint8_t*)0x7fff001fefdb = t859;
    *(uint8_t*)0x7fff001fefda = t860;
    *(uint8_t*)0x7fff001fefd9 = t861;
    *(uint64_t*)0x7fff001fefd8 = v9523;

    // 0x140d91427: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9553;

    // 0x140d91465: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v9618;

    // 0x1403ed055: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xd0;
    *(uint64_t*)0x7fff001fee38 = 0x1403ed05a;

    // 0x1403ed062: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xd0;
    *(uint64_t*)0x7fff001feff8 = 0x1403ed066;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t862;
    *(uint8_t*)0x7fff001feff6 = t863;
    *(uint8_t*)0x7fff001feff5 = t864;
    *(uint8_t*)0x7fff001feff4 = t865;
    *(uint8_t*)0x7fff001feff3 = t866;
    *(uint8_t*)0x7fff001feff2 = t867;
    *(uint8_t*)0x7fff001feff1 = t868;
    *(uint64_t*)0x7fff001feff0 = v9879;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t869;
    *(uint8_t*)0x7fff001fefee = t870;
    *(uint8_t*)0x7fff001fefed = t871;
    *(uint8_t*)0x7fff001fefec = t872;
    *(uint8_t*)0x7fff001fefeb = t873;
    *(uint8_t*)0x7fff001fefea = t874;
    *(uint8_t*)0x7fff001fefe9 = t875;
    *(uint64_t*)0x7fff001fefe8 = v9855;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t876;
    *(uint8_t*)0x7fff001fefe6 = t877;
    *(uint8_t*)0x7fff001fefe5 = t878;
    *(uint8_t*)0x7fff001fefe4 = t879;
    *(uint8_t*)0x7fff001fefe3 = t880;
    *(uint8_t*)0x7fff001fefe2 = t881;
    *(uint8_t*)0x7fff001fefe1 = t882;
    *(uint64_t*)0x7fff001fefe0 = v9877;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = t883;
    *(uint8_t*)0x7fff001fefde = t884;
    *(uint8_t*)0x7fff001fefdd = t885;
    *(uint8_t*)0x7fff001fefdc = t886;
    *(uint8_t*)0x7fff001fefdb = t887;
    *(uint8_t*)0x7fff001fefda = t888;
    *(uint8_t*)0x7fff001fefd9 = t889;
    *(uint64_t*)0x7fff001fefd8 = v9853;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t890;
    *(uint8_t*)0x7fff001fefd6 = t891;
    *(uint8_t*)0x7fff001fefd5 = t892;
    *(uint8_t*)0x7fff001fefd4 = t893;
    *(uint8_t*)0x7fff001fefd3 = t894;
    *(uint8_t*)0x7fff001fefd2 = t895;
    *(uint8_t*)0x7fff001fefd1 = t896;
    *(uint64_t*)0x7fff001fefd0 = v9863;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t897;
    *(uint8_t*)0x7fff001fefce = t898;
    *(uint8_t*)0x7fff001fefcd = t899;
    *(uint8_t*)0x7fff001fefcc = t900;
    *(uint8_t*)0x7fff001fefcb = t901;
    *(uint8_t*)0x7fff001fefca = t902;
    *(uint8_t*)0x7fff001fefc9 = t903;
    *(uint64_t*)0x7fff001fefc8 = v9895;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t904;
    *(uint8_t*)0x7fff001fefc6 = t905;
    *(uint8_t*)0x7fff001fefc5 = t906;
    *(uint8_t*)0x7fff001fefc4 = t907;
    *(uint8_t*)0x7fff001fefc3 = t908;
    *(uint8_t*)0x7fff001fefc2 = t909;
    *(uint8_t*)0x7fff001fefc1 = t910;
    *(uint64_t*)0x7fff001fefc0 = v9893;

    // 0x14001abfa: movdqa xmmword ptr [rsp + 0x110], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14001ac04: movdqa xmmword ptr [rsp + 0x100], xmm9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14001ac0e: movdqa xmmword ptr [rsp + 0xf0], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14001ac18: movdqa xmmword ptr [rsp + 0xe0], xmm7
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

    // 0x14001ac21: movdqa xmmword ptr [rsp + 0xd0], xmm6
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

    // 0x14001ac8e: call 0x14027c200
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x1;
    *(uint8_t*)0x7fff001fee99 = 0xac;
    *(uint64_t*)0x7fff001fee98 = 0x14001ac93;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t911;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t912;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = t913;
    *(uint8_t*)0x7fff001fee96 = t914;
    *(uint8_t*)0x7fff001fee95 = t915;
    *(uint8_t*)0x7fff001fee94 = t916;
    *(uint8_t*)0x7fff001fee93 = t917;
    *(uint8_t*)0x7fff001fee92 = t918;
    *(uint8_t*)0x7fff001fee91 = t919;
    *(uint64_t*)0x7fff001fee90 = v10112;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x27;
    *(uint8_t*)0x7fff001fee89 = 0xc3;
    *(uint64_t*)0x7fff001fee88 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee87 = 0x1;
    *(uint8_t*)0x7fff001fee86 = 0x1;
    *(uint8_t*)0x7fff001fee85 = 0x1;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x1;
    *(uint8_t*)0x7fff001fee82 = 0x1;
    *(uint8_t*)0x7fff001fee81 = 0x1;
    *(uint64_t*)0x7fff001fee80 = v10214;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = t920;
    *(uint8_t*)0x7fff001fee7e = t921;
    *(uint8_t*)0x7fff001fee7d = t922;
    *(uint8_t*)0x7fff001fee7c = t923;
    *(uint8_t*)0x7fff001fee7b = t924;
    *(uint8_t*)0x7fff001fee7a = t925;
    *(uint8_t*)0x7fff001fee79 = t926;
    *(uint64_t*)0x7fff001fee78 = v10173;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v10216;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v10189;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v10210;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x27;
    *(uint8_t*)0x7fff001fee29 = 0xc3;
    *(uint64_t*)0x7fff001fee28 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee27 = t927;
    *(uint8_t*)0x7fff001fee26 = t928;
    *(uint8_t*)0x7fff001fee25 = t929;
    *(uint8_t*)0x7fff001fee24 = t930;
    *(uint8_t*)0x7fff001fee23 = t931;
    *(uint8_t*)0x7fff001fee22 = t932;
    *(uint8_t*)0x7fff001fee21 = t933;
    *(uint64_t*)0x7fff001fee20 = v10110;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint32_t*)0x7fff001fee10 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee17 = 0x2;
    *(uint8_t*)0x7fff001fee16 = 0x10;
    *(uint8_t*)0x7fff001fee15 = 0x8;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0xe3;
    *(uint32_t*)0x7fff001fee18 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee1f = 0xbf;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint32_t*)0x7fff001fee1c = 0xbfebfbff;
```
