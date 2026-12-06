# Devirtualized pseudocode — chain bdll_1803e7292

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e7292` |
| seed | `0xc53bb1f096573345` |
| insns_emulated | `1531` |
| expected_insns | `804` |
| halt_reason | `cpu_fault=3 (disasm='int 0x29' va=0x18040669a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18040669a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1372 |
| raw mem_writes | 1740 |
| stmts after lifting | 3112 |
| constant-only writes before fold | 1653 |
| constant-only writes after fold  | 1653 |
| byte-stores coalesced | 162 |
| stmts killed by DCE | 1113 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xeac
   rcx = 0x1b4619d5b0cd185
   rdx = 0xfe4b9e6424f2e4e4
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x18040669a
```

## CSE common sub-expressions

```
    t1 = (v3224 + v3216)
    t2 = (v3212 ^ v2058)
    t3 = (v3807 ^ v3805)
    t4 = (v3811 * v3805)
    t5 = (v3822 >> 0x3c)
    t6 = (v3831 >> 0x20)
    t7 = (v3833 >> (zext<64>(extract<7:0>(v3824)) & 0x3f))
    t8 = (v3840 ^ v3818)
    t9 = (v3856 ^ v3854)
   t10 = (v3858 * v3854)
   t11 = (v3869 >> 0x3c)
   t12 = (v3878 >> 0x20)
   t13 = (v3880 >> (zext<64>(extract<7:0>(v3871)) & 0x3f))
   t14 = (v3847 * v3805)
   t15 = (v3887 ^ v3865)
   t16 = (v3898 * v3854)
   t17 = (v3894 ^ v3905)
   t18 = (v3918 ^ v3916)
   t19 = (v3920 * v3916)
   t20 = (v3931 >> 0x3c)
   t21 = (v3940 >> 0x20)
   t22 = (v3942 >> (zext<64>(extract<7:0>(v3933)) & 0x3f))
   t23 = (v3956 ^ v3909)
   t24 = (v3949 ^ v3927)
   t25 = (v3965 * v3916)
   t26 = (v3972 ^ v3905)
   t27 = (v3983 ^ v3976)
   t28 = (v3985 | v3958)
   t29 = (v4001 ^ v3999)
   t30 = (v4016 * v3999)
   t31 = (v4027 >> 0x3c)
   t32 = (v4036 >> 0x20)
   t33 = (v4038 >> (zext<64>(extract<7:0>(v4029)) & 0x3f))
   t34 = (v4045 ^ v4023)
   t35 = (v4052 * v3999)
   t36 = (v4059 ^ v3905)
   t37 = (v4070 ^ v4063)
   t38 = (v4072 | v3992)
   t39 = concat(0x0, ((v4135 == 1) ? 0x1 : 0x0))
   t40 = (v4143 ^ v4141)
   t41 = (v4145 * v4141)
   t42 = (v4156 >> 0x3c)
   t43 = (v4165 >> 0x20)
   t44 = (v4167 >> (zext<64>(extract<7:0>(v4158)) & 0x3f))
   t45 = zext<?>(v4181)
   t46 = (v4174 ^ v4152)
   t47 = (v4200 * v4141)
   t48 = (v4207 ^ v3905)
   t49 = (v4237 - v4229)
   t50 = (v4247 + v4239)
   t51 = (v4249 * v4182)
   t52 = (v4257 + v4229)
   t53 = (v4448 - v4303)
   t54 = (v4918 - v4303)
   t55 = (v4920 - v4471)
   t56 = (v4936 + v4928)
   t57 = (v4948 ^ v4946)
   t58 = (v4950 * v4946)
   t59 = (v4961 >> 0x3c)
   t60 = (v4970 >> 0x20)
   t61 = (v4972 >> (zext<64>(extract<7:0>(v4963)) & 0x3f))
   t62 = (v4979 ^ v4957)
   t63 = (v4995 ^ v4993)
   t64 = (v4997 * v4993)
   t65 = (v5008 >> 0x3c)
   t66 = (v5017 >> 0x20)
   t67 = (v5019 >> (zext<64>(extract<7:0>(v5010)) & 0x3f))
   t68 = (v4986 * v4946)
   t69 = (v5026 ^ v5004)
   t70 = (v5037 * v4993)
   t71 = (v5044 ^ v5033)
   t72 = (v5057 ^ v5055)
   t73 = (v5059 * v5055)
   t74 = (v5070 >> 0x3c)
   t75 = (v5079 >> 0x20)
   t76 = (v5081 >> (zext<64>(extract<7:0>(v5072)) & 0x3f))
   t77 = (v5095 ^ v5048)
   t78 = (v5088 ^ v5066)
   t79 = (v5104 * v5055)
   t80 = (v5111 ^ v5033)
   t81 = (v5122 ^ v5115)
   t82 = (v5124 | v5097)
   t83 = (v4566 ^ v5138)
   t84 = (v5140 * v5138)
   t85 = (v5151 >> 0x3c)
   t86 = (v5160 >> 0x20)
   t87 = (v5162 >> (zext<64>(extract<7:0>(v5153)) & 0x3f))
   t88 = (v5169 ^ v5147)
   t89 = (v5176 * v5138)
   t90 = (v5183 ^ v5033)
   t91 = (v5194 ^ v5187)
   t92 = (v5218 + v4303)
   t93 = (v5228 - v5220)
   t94 = (v5196 | v5131)
   t95 = concat(0x0, ((v5267 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v5311)
   t97 = (v5344 - v4303)
   t98 = (v5346 - v4471)
   t99 = (v5378 + v5370)
  t100 = (v5220 + v4553)
  t101 = (v5404 + v5396)
  t102 = (v5518 + v3255)
  t103 = (v5547 - v5554)
  t104 = (v5564 + v5556)
  t105 = (v5597 * v5554)
  t106 = (v5599 - v5593)
  t107 = (v5593 + v5554)
  t108 = (v5625 - v5617)
  t109 = (v5627 - v5554)
  t110 = (v5585 + v5635)
  t111 = (v5651 * v5554)
  t112 = (v5653 - v5617)
  t113 = (v5727 - v5720)
  t114 = (v5737 + v5729)
  t115 = (v5749 + v5757)
  t116 = zext<?>(v5952)
  t117 = (v5953 ^ v5900)
  t118 = -(v5957)
  t119 = (v6001 - v5957)
  t120 = (v6186 | v6188)
  t121 = (v6190 * v6176)
  t122 = (v6197 + v5919)
  t123 = (v6209 - v6201)
  t124 = (v6233 - v6225)
  t125 = (v6243 + v6225)
  t126 = (v6312 - v6310)
  t127 = (v6314 - v6302)
  t128 = (v6332 + v6330)
  t129 = (v6334 * v6184)
  t130 = (v6358 - v6342)
  t131 = (v6376 + v6374)
  t132 = (v6400 - v6342)
  t133 = (v6424 + v6416)
  t134 = (v6452 + v6342)
  t135 = (v6476 + v6468)
  t136 = (v6532 * v6346)
  t137 = (v6526 - v6534)
  t138 = (v6546 + v6538)
  t139 = (v6538 - v6556)
  t140 = (v6568 + v6560)
  t141 = (v6590 + v6582)
  t142 = (v6604 + v6530)
  t143 = (v6624 + v6534)
  t144 = (v6632 + v6556)
  t145 = (v6672 + v6664)
  t146 = (v6674 + v5418)
  t147 = (v7519 ^ v7517)
  t148 = (v7521 * v7517)
  t149 = (v7532 >> 0x3c)
  t150 = (v7541 >> 0x20)
  t151 = (v7543 >> (zext<64>(extract<7:0>(v7534)) & 0x3f))
  t152 = (v7559 ^ v7557)
  t153 = (v7561 * v7557)
  t154 = (v7572 >> 0x3c)
  t155 = (v7581 >> 0x20)
  t156 = (v7583 >> (zext<64>(extract<7:0>(v7574)) & 0x3f))
  t157 = (v7550 ^ v7528)
  t158 = (v7597 * v7517)
  t159 = (v7590 ^ v7568)
  t160 = (v7608 * v7557)
  t161 = (v7615 ^ v7604)
  t162 = (v7626 + v7619)
  t163 = (v7638 ^ v7636)
  t164 = (v7640 * v7636)
  t165 = (v7651 >> 0x3c)
  t166 = (v7660 >> 0x20)
  t167 = (v7662 >> (zext<64>(extract<7:0>(v7653)) & 0x3f))
  t168 = (v7669 ^ v7647)
  t169 = (v7676 * v7636)
  t170 = (v7683 ^ v7604)
  t171 = (v7694 ^ v7687)
  t172 = (v7705 ^ v7703)
  t173 = (v7718 * v7703)
  t174 = (v7729 >> 0x3c)
  t175 = (v7738 >> 0x20)
  t176 = (v7740 >> (zext<64>(extract<7:0>(v7731)) & 0x3f))
  t177 = (v7747 ^ v7725)
  t178 = (v7754 * v7703)
  t179 = (v7761 ^ v7604)
  t180 = (v7772 ^ v7765)
  t181 = (v7774 | v7696)
  t182 = concat(0x0, ((v7793 == 1) ? 0x1 : 0x0))
  t183 = (v7799 ^ v7797)
  t184 = (v7801 * v7797)
  t185 = (v7812 >> 0x3c)
  t186 = (v7821 >> 0x20)
  t187 = (v7823 >> (zext<64>(extract<7:0>(v7814)) & 0x3f))
  t188 = (v7830 ^ v7808)
  t189 = (v7839 * v7797)
  t190 = (v7846 ^ v7604)
  t191 = concat(0x0, ((v7865 == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v7871)
  t193 = (v7628 * v7872)
  t194 = (v7941 ^ v7939)
  t195 = (v7943 * v7939)
  t196 = (v7954 >> 0x3c)
  t197 = (v7963 >> 0x20)
  t198 = (v7965 >> (zext<64>(extract<7:0>(v7956)) & 0x3f))
  t199 = (v7937 - v7890)
  t200 = (v7972 ^ v7950)
  t201 = (v7991 * v7939)
  t202 = (v8004 ^ v8002)
  t203 = (v8006 * v8002)
  t204 = (v8017 >> 0x3c)
  t205 = (v8026 >> 0x20)
  t206 = (v8028 >> (zext<64>(extract<7:0>(v8019)) & 0x3f))
  t207 = (v8035 ^ v8013)
  t208 = (v8042 * v8002)
  t209 = (v7998 ^ v8049)
  t210 = (v8062 ^ v8060)
  t211 = (v8064 * v8060)
  t212 = (v8075 >> 0x3c)
  t213 = (v8084 >> 0x20)
  t214 = (v8086 >> (zext<64>(extract<7:0>(v8077)) & 0x3f))
  t215 = (v8093 ^ v8053)
  t216 = (v8095 ^ v8071)
  t217 = (v8109 * v8060)
  t218 = (v8116 ^ v8049)
  t219 = (v8127 ^ v8120)
  t220 = (v8129 | v8102)
  t221 = concat(extract<63:8>(v8053), ((v8141 == 1) ? 0x1 : 0x0))
  t222 = (v8147 ^ v8145)
  t223 = (v8149 * v8145)
  t224 = (v8160 >> 0x3c)
  t225 = (v8169 >> 0x20)
  t226 = (v8171 >> (zext<64>(extract<7:0>(v8162)) & 0x3f))
  t227 = concat(0x0, (0x1 & ((v8141 == 1) ? 0x1 : 0x0)))
  t228 = (v8178 ^ v8156)
  t229 = (v8194 * v8145)
  t230 = (v8201 ^ v8049)
  t231 = concat(0x0, ((v8227 == 1) ? 0x1 : 0x0))
  t232 = (v7913 ^ v8233)
  t233 = (v8235 * v8233)
  t234 = (v8246 >> 0x3c)
  t235 = (v8266 >> 0x20)
  t236 = (v8268 >> (zext<64>(extract<7:0>(v8248)) & 0x3f))
  t237 = zext<?>(v8283)
  t238 = zext<?>(v8286)
  t239 = (v8275 ^ v8242)
  t240 = (v8305 * v8233)
  t241 = (v8312 ^ v8049)
  t242 = (v7987 + v7890)
  t243 = (v8342 - v8334)
  t244 = (v8352 + v8344)
  t245 = (v8354 * v8287)
  t246 = concat(extract<63:8>(v8049), 0x0)
  t247 = (v8362 + v8334)
  t248 = (v8388 ^ v8386)
  t249 = (v8390 * v8386)
  t250 = (v8401 >> 0x3c)
  t251 = (v8410 >> 0x20)
  t252 = (v8412 >> (zext<64>(extract<7:0>(v8403)) & 0x3f))
  t253 = (v8428 ^ v8426)
  t254 = (v8430 * v8426)
  t255 = (v8441 >> 0x3c)
  t256 = (v8450 >> 0x20)
  t257 = (v8452 >> (zext<64>(extract<7:0>(v8443)) & 0x3f))
  t258 = (v8419 ^ v8397)
  t259 = (v8466 * v8386)
  t260 = (v8459 ^ v8437)
  t261 = (v8477 * v8426)
  t262 = (v8473 ^ v8484)
  t263 = (v8495 ^ v8488)
  t264 = (v8506 ^ v8504)
  t265 = (v8508 * v8504)
  t266 = (v8519 >> 0x3c)
  t267 = (v8528 >> 0x20)
  t268 = (v8530 >> (zext<64>(extract<7:0>(v8521)) & 0x3f))
  t269 = (v8539 ^ v8515)
  t270 = (v8553 * v8504)
  t271 = (v8573 ^ v8484)
  t272 = (v8584 ^ v8577)
  t273 = (v8593 - v8378)
  t274 = (v8586 | v8497)
  t275 = concat(0xf2e6dd, ((v8612 == 1) ? 0x1 : 0x0))
  t276 = (v8618 ^ v8616)
  t277 = (v8631 * v8616)
  t278 = (v8642 >> 0x3c)
  t279 = (v8651 >> 0x20)
  t280 = (v8653 >> (zext<64>(extract<7:0>(v8644)) & 0x3f))
  t281 = (v8660 ^ v8638)
  t282 = (v8667 * v8616)
  t283 = (v8681 ^ v8484)
  t284 = concat(0x0, ((v8700 == 1) ? 0x1 : 0x0))
  t285 = (v8185 ^ v8728)
  t286 = (v8730 * v8728)
  t287 = (v8741 >> 0x3c)
  t288 = (v8750 >> 0x20)
  t289 = (v8752 >> (zext<64>(extract<7:0>(v8743)) & 0x3f))
  t290 = (v8759 ^ v8737)
  t291 = (v8766 * v8728)
  t292 = (v8773 ^ v8484)
  t293 = (v8795 - v8378)
  t294 = (v8813 + v8805)
  t295 = concat(extract<63:8>(v8437), 0x1)
  t296 = (v8866 ^ v8862)
  t297 = (v8868 * v8862)
  t298 = (v8879 >> 0x3c)
  t299 = (v8888 >> 0x20)
  t300 = (v8890 >> (zext<64>(extract<7:0>(v8881)) & 0x3f))
  t301 = (v8897 ^ v8875)
  t302 = (v8904 * v8862)
  t303 = (v8917 ^ v8915)
  t304 = (v8919 * v8915)
  t305 = (v8930 >> 0x3c)
  t306 = (v8939 >> 0x20)
  t307 = (v8941 >> (zext<64>(extract<7:0>(v8932)) & 0x3f))
  t308 = (v8948 ^ v8926)
  t309 = (v8955 * v8915)
  t310 = (v8962 ^ v8911)
  t311 = (v8973 ^ v8966)
  t312 = (v8984 ^ v8982)
  t313 = (v8986 * v8982)
  t314 = (v8997 >> 0x3c)
  t315 = (v9006 >> 0x20)
  t316 = (v9008 >> (zext<64>(extract<7:0>(v8999)) & 0x3f))
  t317 = (v9015 ^ v8993)
  t318 = (v9022 * v8982)
  t319 = (v9029 ^ v8911)
  t320 = (v9042 ^ v9040)
  t321 = (v9044 * v9040)
  t322 = (v9055 >> 0x3c)
  t323 = (v9064 >> 0x20)
  t324 = (v9066 >> (zext<64>(extract<7:0>(v9057)) & 0x3f))
  t325 = (v9080 ^ v9033)
  t326 = (v9082 | v8975)
  t327 = (v9073 ^ v9051)
  t328 = (v9096 * v9040)
  t329 = (v9103 ^ v8911)
  t330 = (v9114 ^ v9107)
  t331 = (v9142 - v9134)
  t332 = (v9116 | v9089)
  t333 = concat(0x0, ((v9181 == 1) ? 0x1 : 0x0))
  t334 = (v9194 ^ v9192)
  t335 = (v9196 * v9192)
  t336 = (v9207 >> 0x3c)
  t337 = (v9216 >> 0x20)
  t338 = (v9218 >> (zext<64>(extract<7:0>(v9209)) & 0x3f))
  t339 = (v9225 ^ v9203)
  t340 = (v9232 * v9192)
  t341 = (v9239 ^ v8911)
  t342 = (v9261 - v8378)
  t343 = (v9295 + v9287)
  t344 = (v9134 + v9307)
  t345 = (v9336 + v9328)
  t346 = (v9389 - v9382)
  t347 = (v9401 + v9393)
  t348 = concat(extract<63:8>(v8437), 0x55)
  t349 = (v9455 + v9449)
  t350 = (v9471 - v8864)
  t351 = (v9481 * v9473)
  t352 = (v8864 + v9483)
  t353 = (v9497 - v9487)
  t354 = (v9512 + v9504)
  t355 = (v9522 | v7917)
  t356 = (v9514 * v9524)
  t357 = (v9483 + v9531)
  t358 = (v9473 - v9535)
  t359 = (v9555 & v9553)
  t360 = (v9557 + v9557)
  t361 = (v9551 + v9553)
  t362 = (v9572 - v9564)
  t363 = (v9574 & v9584)
  t364 = (v9576 & v9584)
  t365 = (v9615 >> 0x26)
  t366 = (v9624 >> 0x25)
  t367 = zext<?>(v9633)
  t368 = concat(0x0, (((~(v9650) & ~(v9654)) == 1) ? 0x1 : 0x0))
  t369 = zext<?>(v9658)
  t370 = zext<?>(v9691)
  t371 = zext<?>(v9718)
  t372 = zext<?>(v9727)
  t373 = zext<?>(v9736)
  t374 = (v9737 << 0x26)
  t375 = (v9593 - v9487)
  t376 = (v9752 + v9745)
  t377 = (v9768 - v9531)
  t378 = (v9531 + v9487)
  t379 = (v9870 ^ v9551)
  t380 = (v9885 * v9887)
  t381 = (v9887 - v9878)
  t382 = (v9901 * v9903)
  t383 = (v9878 + v9905)
  t384 = (v9889 - v9909)
  t385 = (v9917 * v9524)
  t386 = (v9905 + v9925)
  t387 = (v9893 - v9929)
  t388 = (v9953 - v9909)
  t389 = (v9968 - v9925)
  t390 = (v9984 + v9976)
  t391 = (v9925 + v9909)
  t392 = (v10061 * v9689)
  t393 = (v9689 - v9692)
  t394 = (v10075 * v9903)
  t395 = (v10063 - v9692)
  t396 = (v10081 - v10077)
  t397 = (v10089 * v9524)
  t398 = (v10077 + v9692)
  t399 = (v10067 - v10077)
  t400 = (v10101 + v10097)
  t401 = (v10103 - v10097)
  t402 = (v10127 * v9903)
  t403 = (v10133 + v10129)
  t404 = (v10129 - v10143)
  t405 = (v10155 + v10147)
  t406 = (v10157 * v10165)
  t407 = (v10147 - v10167)
  t408 = (v10179 + v10171)
  t409 = (v10201 + v10193)
  t410 = (v10260 * v10165)
  t411 = (v10281 - v10268)
  t412 = (v10297 + v10289)
  t413 = (v10311 - v10268)
  t414 = (v10331 + v10329)
  t415 = (v10268 + v10256)
  t416 = (v10357 + v10349)
  t417 = (v10390 * v7872)
  t418 = (v10392 + v10254)
  t419 = (v10254 - v10404)
  t420 = (v10414 + v10406)
  t421 = (v10406 + v8777)
  t422 = (v10444 + v10436)
  t423 = (v10404 + v10252)
  t424 = (v10476 + v10474)
  t425 = (v10513 + v10505)
  t426 = (v10396 + v10143)
  t427 = (v10527 + v10167)
  t428 = (v10567 + v10559)
  t429 = (v10569 + v9361)
  t430 = extract<63:56>(v2059)
  t431 = extract<55:48>(v2059)
  t432 = extract<47:40>(v2059)
  t433 = extract<39:32>(v2059)
  t434 = extract<31:24>(v2059)
  t435 = extract<23:16>(v2059)
  t436 = extract<15:8>(v2059)
  t437 = extract<63:56>(v2050)
  t438 = extract<55:48>(v2050)
  t439 = extract<47:40>(v2050)
  t440 = extract<39:32>(v2050)
  t441 = extract<31:24>(v2050)
  t442 = extract<23:16>(v2050)
  t443 = extract<15:8>(v2050)
  t444 = extract<63:56>(v2056)
  t445 = extract<55:48>(v2056)
  t446 = extract<47:40>(v2056)
  t447 = extract<39:32>(v2056)
  t448 = extract<31:24>(v2056)
  t449 = extract<23:16>(v2056)
  t450 = extract<15:8>(v2056)
  t451 = extract<63:56>(v2048)
  t452 = extract<55:48>(v2048)
  t453 = extract<47:40>(v2048)
  t454 = extract<39:32>(v2048)
  t455 = extract<31:24>(v2048)
  t456 = extract<23:16>(v2048)
  t457 = extract<15:8>(v2048)
  t458 = extract<63:56>(v2049)
  t459 = extract<55:48>(v2049)
  t460 = extract<47:40>(v2049)
  t461 = extract<39:32>(v2049)
  t462 = extract<31:24>(v2049)
  t463 = extract<23:16>(v2049)
  t464 = extract<15:8>(v2049)
  t465 = extract<63:56>(v2055)
  t466 = extract<55:48>(v2055)
  t467 = extract<47:40>(v2055)
  t468 = extract<39:32>(v2055)
  t469 = extract<31:24>(v2055)
  t470 = extract<23:16>(v2055)
  t471 = extract<15:8>(v2055)
  t472 = extract<63:56>(v2054)
  t473 = extract<55:48>(v2054)
  t474 = extract<47:40>(v2054)
  t475 = extract<39:32>(v2054)
  t476 = extract<31:24>(v2054)
  t477 = extract<23:16>(v2054)
  t478 = extract<15:8>(v2054)
  t479 = extract<63:56>(v2051)
  t480 = extract<55:48>(v2051)
  t481 = extract<47:40>(v2051)
  t482 = extract<39:32>(v2051)
  t483 = extract<31:24>(v2051)
  t484 = extract<23:16>(v2051)
  t485 = extract<15:8>(v2051)
  t486 = extract<63:56>(v2247)
  t487 = extract<55:48>(v2247)
  t488 = extract<47:40>(v2247)
  t489 = extract<39:32>(v2247)
  t490 = extract<31:24>(v2247)
  t491 = extract<23:16>(v2247)
  t492 = extract<15:8>(v2247)
  t493 = extract<63:56>(v2058)
  t494 = extract<55:48>(v2058)
  t495 = extract<47:40>(v2058)
  t496 = extract<39:32>(v2058)
  t497 = extract<31:24>(v2058)
  t498 = extract<23:16>(v2058)
  t499 = extract<15:8>(v2058)
  t500 = extract<63:56>(v2053)
  t501 = extract<55:48>(v2053)
  t502 = extract<47:40>(v2053)
  t503 = extract<39:32>(v2053)
  t504 = extract<31:24>(v2053)
  t505 = extract<23:16>(v2053)
  t506 = extract<15:8>(v2053)
  t507 = extract<63:56>(v2057)
  t508 = extract<55:48>(v2057)
  t509 = extract<47:40>(v2057)
  t510 = extract<39:32>(v2057)
  t511 = extract<31:24>(v2057)
  t512 = extract<23:16>(v2057)
  t513 = extract<15:8>(v2057)
  t514 = extract<63:56>(v3226)
  t515 = extract<55:48>(v3226)
  t516 = extract<47:40>(v3226)
  t517 = extract<39:32>(v3226)
  t518 = extract<31:24>(v3226)
  t519 = extract<23:16>(v3226)
  t520 = extract<15:8>(v3226)
  t521 = extract<63:56>(v3626)
  t522 = extract<55:48>(v3626)
  t523 = extract<47:40>(v3626)
  t524 = extract<39:32>(v3626)
  t525 = extract<31:24>(v3626)
  t526 = extract<23:16>(v3626)
  t527 = extract<15:8>(v3626)
  t528 = extract<63:56>(v3809)
  t529 = extract<55:48>(v3809)
  t530 = extract<47:40>(v3809)
  t531 = extract<39:32>(v3809)
  t532 = extract<31:24>(v3809)
  t533 = extract<23:16>(v3809)
  t534 = extract<15:8>(v3809)
  t535 = (extract<31:0>(v4139) & 0x1)
  t536 = extract<63:56>(v4182)
  t537 = extract<55:48>(v4182)
  t538 = extract<47:40>(v4182)
  t539 = extract<39:32>(v4182)
  t540 = extract<31:24>(v4181)
  t541 = extract<23:16>(v4181)
  t542 = extract<15:8>(v4181)
  t543 = extract<63:56>(v4211)
  t544 = extract<55:48>(v4211)
  t545 = extract<47:40>(v4211)
  t546 = extract<39:32>(v4211)
  t547 = extract<31:24>(v4211)
  t548 = extract<23:16>(v4211)
  t549 = extract<15:8>(v4211)
  t550 = extract<63:56>(v4581)
  t551 = extract<55:48>(v4581)
  t552 = extract<47:40>(v4581)
  t553 = extract<39:32>(v4581)
  t554 = extract<31:24>(v4581)
  t555 = extract<23:16>(v4581)
  t556 = extract<15:8>(v4581)
  t557 = extract<63:56>(v4594)
  t558 = extract<55:48>(v4594)
  t559 = extract<47:40>(v4594)
  t560 = extract<39:32>(v4594)
  t561 = extract<31:24>(v4594)
  t562 = extract<23:16>(v4594)
  t563 = extract<15:8>(v4594)
  t564 = extract<63:56>(v4607)
  t565 = extract<55:48>(v4607)
  t566 = extract<47:40>(v4607)
  t567 = extract<39:32>(v4607)
  t568 = extract<31:24>(v4607)
  t569 = extract<23:16>(v4607)
  t570 = extract<15:8>(v4607)
  t571 = extract<63:56>(v4659)
  t572 = extract<55:48>(v4659)
  t573 = extract<47:40>(v4659)
  t574 = extract<39:32>(v4659)
  t575 = extract<31:24>(v4659)
  t576 = extract<23:16>(v4659)
  t577 = extract<15:8>(v4659)
  t578 = (extract<31:0>(v5269) | 0x1)
  t579 = extract<63:56>(v5418)
  t580 = extract<55:48>(v5418)
  t581 = extract<47:40>(v5418)
  t582 = extract<39:32>(v5418)
  t583 = extract<31:24>(v5418)
  t584 = extract<23:16>(v5418)
  t585 = extract<15:8>(v5418)
  t586 = extract<63:56>(v5497)
  t587 = extract<55:48>(v5497)
  t588 = extract<47:40>(v5497)
  t589 = extract<39:32>(v5497)
  t590 = extract<31:24>(v5497)
  t591 = extract<23:16>(v5497)
  t592 = extract<15:8>(v5497)
  t593 = extract<63:56>(v5522)
  t594 = extract<55:48>(v5522)
  t595 = extract<47:40>(v5522)
  t596 = extract<39:32>(v5522)
  t597 = extract<31:24>(v5522)
  t598 = extract<23:16>(v5522)
  t599 = extract<15:8>(v5522)
  t600 = extract<63:56>(v5699)
  t601 = extract<55:48>(v5699)
  t602 = extract<47:40>(v5699)
  t603 = extract<39:32>(v5699)
  t604 = extract<31:24>(v5699)
  t605 = extract<23:16>(v5699)
  t606 = extract<15:8>(v5699)
  t607 = extract<63:56>(v5761)
  t608 = extract<55:48>(v5761)
  t609 = extract<47:40>(v5761)
  t610 = extract<39:32>(v5761)
  t611 = extract<31:24>(v5761)
  t612 = extract<23:16>(v5761)
  t613 = extract<15:8>(v5761)
  t614 = extract<63:56>(v5841)
  t615 = extract<55:48>(v5841)
  t616 = extract<47:40>(v5841)
  t617 = extract<39:32>(v5841)
  t618 = extract<31:24>(v5841)
  t619 = extract<23:16>(v5841)
  t620 = extract<15:8>(v5841)
  t621 = (0xe5037757 * extract<31:0>(v5839))
  t622 = extract<63:56>(v6057)
  t623 = extract<55:48>(v6057)
  t624 = extract<47:40>(v6057)
  t625 = extract<39:32>(v6057)
  t626 = extract<31:24>(v6057)
  t627 = extract<23:16>(v6057)
  t628 = extract<15:8>(v6057)
  t629 = extract<63:56>(v6257)
  t630 = extract<55:48>(v6257)
  t631 = extract<47:40>(v6257)
  t632 = extract<39:32>(v6257)
  t633 = extract<31:24>(v6257)
  t634 = extract<23:16>(v6257)
  t635 = extract<15:8>(v6257)
  t636 = extract<63:56>(v6490)
  t637 = extract<55:48>(v6490)
  t638 = extract<47:40>(v6490)
  t639 = extract<39:32>(v6490)
  t640 = extract<31:24>(v6490)
  t641 = extract<23:16>(v6490)
  t642 = extract<15:8>(v6490)
  t643 = extract<63:56>(v6716)
  t644 = extract<55:48>(v6716)
  t645 = extract<47:40>(v6716)
  t646 = extract<39:32>(v6716)
  t647 = extract<31:24>(v6716)
  t648 = extract<23:16>(v6716)
  t649 = extract<15:8>(v6716)
  t650 = extract<63:56>(v6770)
  t651 = extract<55:48>(v6770)
  t652 = extract<47:40>(v6770)
  t653 = extract<39:32>(v6770)
  t654 = extract<31:24>(v6770)
  t655 = extract<23:16>(v6770)
  t656 = extract<15:8>(v6770)
  t657 = extract<63:56>(v6722)
  t658 = extract<55:48>(v6722)
  t659 = extract<47:40>(v6722)
  t660 = extract<39:32>(v6722)
  t661 = extract<31:24>(v6722)
  t662 = extract<23:16>(v6722)
  t663 = extract<15:8>(v6722)
  t664 = extract<63:56>(v6848)
  t665 = extract<55:48>(v6848)
  t666 = extract<47:40>(v6848)
  t667 = extract<39:32>(v6848)
  t668 = extract<31:24>(v6848)
  t669 = extract<23:16>(v6848)
  t670 = extract<15:8>(v6848)
  t671 = extract<63:56>(v6750)
  t672 = extract<55:48>(v6750)
  t673 = extract<47:40>(v6750)
  t674 = extract<39:32>(v6750)
  t675 = extract<31:24>(v6750)
  t676 = extract<23:16>(v6750)
  t677 = extract<15:8>(v6750)
  t678 = extract<63:56>(v6732)
  t679 = extract<55:48>(v6732)
  t680 = extract<47:40>(v6732)
  t681 = extract<39:32>(v6732)
  t682 = extract<31:24>(v6732)
  t683 = extract<23:16>(v6732)
  t684 = extract<15:8>(v6732)
  t685 = extract<63:56>(v6738)
  t686 = extract<55:48>(v6738)
  t687 = extract<47:40>(v6738)
  t688 = extract<39:32>(v6738)
  t689 = extract<31:24>(v6738)
  t690 = extract<23:16>(v6738)
  t691 = extract<15:8>(v6738)
  t692 = extract<63:56>(v6742)
  t693 = extract<55:48>(v6742)
  t694 = extract<47:40>(v6742)
  t695 = extract<39:32>(v6742)
  t696 = extract<31:24>(v6742)
  t697 = extract<23:16>(v6742)
  t698 = extract<15:8>(v6742)
  t699 = extract<63:56>(v6975)
  t700 = extract<55:48>(v6975)
  t701 = extract<47:40>(v6975)
  t702 = extract<39:32>(v6975)
  t703 = extract<31:24>(v6975)
  t704 = extract<23:16>(v6975)
  t705 = extract<15:8>(v6975)
  t706 = extract<63:56>(v6744)
  t707 = extract<55:48>(v6744)
  t708 = extract<47:40>(v6744)
  t709 = extract<39:32>(v6744)
  t710 = extract<31:24>(v6744)
  t711 = extract<23:16>(v6744)
  t712 = extract<15:8>(v6744)
  t713 = extract<63:56>(v6972)
  t714 = extract<55:48>(v6972)
  t715 = extract<47:40>(v6972)
  t716 = extract<39:32>(v6972)
  t717 = extract<31:24>(v6972)
  t718 = extract<23:16>(v6972)
  t719 = extract<15:8>(v6972)
  t720 = extract<63:56>(v6758)
  t721 = extract<55:48>(v6758)
  t722 = extract<47:40>(v6758)
  t723 = extract<39:32>(v6758)
  t724 = extract<31:24>(v6758)
  t725 = extract<23:16>(v6758)
  t726 = extract<15:8>(v6758)
  t727 = extract<63:56>(v6762)
  t728 = extract<55:48>(v6762)
  t729 = extract<47:40>(v6762)
  t730 = extract<39:32>(v6762)
  t731 = extract<31:24>(v6762)
  t732 = extract<23:16>(v6762)
  t733 = extract<15:8>(v6762)
  t734 = extract<63:56>(v7136)
  t735 = extract<55:48>(v7136)
  t736 = extract<47:40>(v7136)
  t737 = extract<39:32>(v7136)
  t738 = extract<31:24>(v7136)
  t739 = extract<23:16>(v7136)
  t740 = extract<15:8>(v7136)
  t741 = extract<63:56>(v6772)
  t742 = extract<55:48>(v6772)
  t743 = extract<47:40>(v6772)
  t744 = extract<39:32>(v6772)
  t745 = extract<31:24>(v6772)
  t746 = extract<23:16>(v6772)
  t747 = extract<15:8>(v6772)
  t748 = extract<63:56>(v7515)
  t749 = extract<55:48>(v7515)
  t750 = extract<47:40>(v7515)
  t751 = extract<39:32>(v7515)
  t752 = extract<31:24>(v7515)
  t753 = extract<23:16>(v7515)
  t754 = extract<15:8>(v7515)
  t755 = (v7850 - v7857)
  t756 = (extract<31:0>(v7869) & extract<31:0>(v7795))
  t757 = extract<63:56>(v7872)
  t758 = extract<55:48>(v7872)
  t759 = extract<47:40>(v7872)
  t760 = extract<39:32>(v7872)
  t761 = extract<31:24>(v7871)
  t762 = extract<23:16>(v7871)
  t763 = extract<15:8>(v7871)
  t764 = (v8205 - v8212)
  t765 = (0x1 & ((v8141 == 1) ? 0x1 : 0x0))
  t766 = zext<?>(v8282)
  t767 = (extract<31:0>(v8231) & v8283)
  t768 = extract<63:56>(v8287)
  t769 = extract<55:48>(v8287)
  t770 = extract<47:40>(v8287)
  t771 = extract<39:32>(v8287)
  t772 = extract<31:24>(v8286)
  t773 = extract<23:16>(v8286)
  t774 = extract<15:8>(v8286)
  t775 = extract<63:56>(v8316)
  t776 = extract<55:48>(v8316)
  t777 = extract<47:40>(v8316)
  t778 = extract<39:32>(v8316)
  t779 = extract<31:24>(v8316)
  t780 = extract<23:16>(v8316)
  t781 = extract<15:8>(v8316)
  t782 = extract<63:56>(v8185)
  t783 = extract<55:48>(v8185)
  t784 = extract<47:40>(v8185)
  t785 = extract<39:32>(v8185)
  t786 = extract<31:24>(v8185)
  t787 = extract<23:16>(v8185)
  t788 = extract<15:8>(v8185)
  t789 = (v8685 - v8692)
  t790 = extract<63:56>(v8777)
  t791 = extract<55:48>(v8777)
  t792 = extract<47:40>(v8777)
  t793 = extract<39:32>(v8777)
  t794 = extract<31:24>(v8777)
  t795 = extract<23:16>(v8777)
  t796 = extract<15:8>(v8777)
  t797 = extract<63:56>(v9243)
  t798 = extract<55:48>(v9243)
  t799 = extract<47:40>(v9243)
  t800 = extract<39:32>(v9243)
  t801 = extract<31:24>(v9243)
  t802 = extract<23:16>(v9243)
  t803 = extract<15:8>(v9243)
  t804 = extract<63:56>(v9361)
  t805 = extract<55:48>(v9361)
  t806 = extract<47:40>(v9361)
  t807 = extract<39:32>(v9361)
  t808 = extract<31:24>(v9361)
  t809 = extract<23:16>(v9361)
  t810 = extract<15:8>(v9361)
  t811 = (extract<31:0>(v9626) & 0x296c876)
  t812 = (v9593 - v9586)
  t813 = (extract<31:0>(v9656) | v9633)
  t814 = (v9586 - v9553)
  t815 = extract<31:0>(v7136)
  t816 = extract<63:56>(v9694)
  t817 = extract<55:48>(v9694)
  t818 = extract<47:40>(v9694)
  t819 = extract<39:32>(v9694)
  t820 = extract<31:24>(v9694)
  t821 = extract<23:16>(v9694)
  t822 = extract<15:8>(v9694)
  t823 = extract<63:56>(v9463)
  t824 = extract<55:48>(v9463)
  t825 = extract<47:40>(v9463)
  t826 = extract<39:32>(v9463)
  t827 = extract<31:24>(v9463)
  t828 = extract<23:16>(v9463)
  t829 = extract<15:8>(v9463)
  t830 = (extract<31:0>(v9617) + zext<?>(v9668))
  t831 = (v9718 - v9658)
  t832 = (v9727 + 0x14b643b)
  t833 = extract<63:56>(v9836)
  t834 = extract<55:48>(v9836)
  t835 = extract<47:40>(v9836)
  t836 = extract<39:32>(v9836)
  t837 = extract<31:24>(v9836)
  t838 = extract<23:16>(v9836)
  t839 = extract<15:8>(v9836)
  t840 = extract<63:56>(v10042)
  t841 = extract<55:48>(v10042)
  t842 = extract<47:40>(v10042)
  t843 = extract<39:32>(v10042)
  t844 = extract<31:24>(v10042)
  t845 = extract<23:16>(v10042)
  t846 = extract<15:8>(v10042)
  t847 = extract<63:56>(v10233)
  t848 = extract<55:48>(v10233)
  t849 = extract<47:40>(v10233)
  t850 = extract<39:32>(v10233)
  t851 = extract<31:24>(v10233)
  t852 = extract<23:16>(v10233)
  t853 = extract<15:8>(v10233)
  t854 = extract<63:56>(v10371)
  t855 = extract<55:48>(v10371)
  t856 = extract<47:40>(v10371)
  t857 = extract<39:32>(v10371)
  t858 = extract<31:24>(v10371)
  t859 = extract<23:16>(v10371)
  t860 = extract<15:8>(v10371)
  t861 = extract<63:56>(v10486)
  t862 = extract<55:48>(v10486)
  t863 = extract<47:40>(v10486)
  t864 = extract<39:32>(v10486)
  t865 = extract<31:24>(v10486)
  t866 = extract<23:16>(v10486)
  t867 = extract<15:8>(v10486)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1811fffe5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1815a6ff2: mov rbp, rsp
    rbp = v2770;

    // 0x1815a6ffc: mov rbx, r12
    rbx = v2673;

    // 0x1815a6fff: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x1815a7007: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1815a7038: mov rax, r10
    rax = v2794;

    // 0x1815a7045: mov rsi, r10
    rsi = v2794;

    // 0x1815a7048: xor rsi, rdx
    rsi = v2835;

    // 0x1815a704f: mov rcx, rsi
    rcx = v2846;

    // 0x1815a7056: mov rdi, rsi
    rdi = v2846;

    // 0x1815a705d: shr rdi, cl
    rdi = v2861;

    // 0x1815a706a: mov r11, rdi
    r11 = v2890;

    // 0x1815a7077: mov rsi, r10
    rsi = v2794;

    // 0x1815a707a: xor rsi, rdx
    rsi = v2896;

    // 0x1815a7081: mov rcx, rsi
    rcx = v2907;

    // 0x1815a7088: mov rdi, rsi
    rdi = v2907;

    // 0x1815a70b3: mov rsi, r10
    rsi = v2794;

    // 0x1815a70b6: xor rsi, rdi
    rsi = v2963;

    // 0x1815a70bd: mov rcx, rsi
    rcx = v2974;

    // 0x1815a70c4: mov r9, rsi
    r9 = v2974;

    // 0x1815a70d8: mov r12, rdx
    r12 = v3003;

    // 0x1815a70e2: sub r12, r10
    r12 = v3012;

    // 0x1815a70ff: or rcx, r8
    rcx = v2956;

    // 0x1815a7110: mov r9, r10
    r9 = v2794;

    // 0x1815a7113: xor r9, r8
    r9 = v3080;

    // 0x1815a711a: mov rcx, r9
    rcx = v3091;

    // 0x1815a7121: mov r10, r9
    r10 = v3091;

    // 0x1815a714c: imul r12, rcx
    r12 = v3025;

    // 0x1815a7150: mov r8, rcx
    r8 = v3152;

    // 0x1815a7184: mov r14, rsi
    r14 = v3204;

    // 0x1815a7194: mov rcx, qword ptr [rbx + 0x78]
    rcx = v2048;

    // 0x1815a7198: add rcx, rdi
    rcx = t1;

    // 0x1815a71bd: mov r10, qword ptr [rbx + 0xc0]
    r10 = v2398;

    // 0x1815a71ce: imul rdi, r8
    rdi = v3287;

    // 0x1815a71d9: mov rax, qword ptr [rbx + 0x10]
    rax = v2109;

    // 0x1815a71e7: mov r9, rax
    r9 = v3320;

    // 0x1815a71f1: mov rcx, r9
    rcx = v3333;

    // 0x1815a71f8: mov rdx, r9
    rdx = v3333;

    // 0x1815a7219: mov r8, rax
    r8 = v3320;

    // 0x1815a7223: mov rcx, r8
    rcx = v3400;

    // 0x1815a722a: mov rbx, r8
    rbx = v3400;

    // 0x1815a723e: mov r10, rax
    r10 = v3320;

    // 0x1815a7248: mov rcx, r10
    rcx = v3440;

    // 0x1815a724f: mov r11, r10
    r11 = v3440;

    // 0x1815a7281: mov r9, rax
    r9 = v3320;

    // 0x1815a728b: mov rcx, r9
    rcx = v3518;

    // 0x1815a7292: mov r10, r9
    r10 = v3518;

    // 0x1815a72d4: mov r12, qword ptr [rbp - 0x28]
    r12 = v2792;

    // 0x1815a72d8: xor r14, qword ptr [r12 + 0x120]
    r14 = t2;

    // 0x1815a7318: mov rcx, rax
    rcx = v3701;

    // 0x1815a731f: mov r9, rax
    r9 = v3701;

    // 0x1815a7367: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1815a7376: mov rdx, rcx
    rdx = v3803;

    // 0x1815a7379: mov rbx, rcx
    rbx = v3803;

    // 0x1815a737c: xor rdx, r9
    rdx = t3;

    // 0x1815a737f: imul rdx, r9
    rdx = t4;

    // 0x1815a7383: mov rcx, rdx
    rcx = v3818;

    // 0x1815a7386: shr rcx, 0x3c
    rcx = t5;

    // 0x1815a738a: mov r8, rdx
    r8 = v3818;

    // 0x1815a738d: shr r8, 0x20
    r8 = t6;

    // 0x1815a7391: shr r8, cl
    r8 = t7;

    // 0x1815a7394: xor r8, rdx
    r8 = t8;

    // 0x1815a73a1: mov r11, rbx
    r11 = v3809;

    // 0x1815a73a4: xor r11, r10
    r11 = t9;

    // 0x1815a73a7: imul r11, r10
    r11 = t10;

    // 0x1815a73ab: mov rcx, r11
    rcx = v3865;

    // 0x1815a73ae: shr rcx, 0x3c
    rcx = t11;

    // 0x1815a73b2: mov rdx, r11
    rdx = v3865;

    // 0x1815a73b5: shr rdx, 0x20
    rdx = t12;

    // 0x1815a73b9: shr rdx, cl
    rdx = t13;

    // 0x1815a73bc: imul r8, r9
    r8 = t14;

    // 0x1815a73c0: xor rdx, r11
    rdx = t15;

    // 0x1815a73c3: imul rdx, r10
    rdx = t16;

    // 0x1815a73c7: xor r8, rdx
    r8 = t17;

    // 0x1815a73d4: mov r10, rbx
    r10 = v3809;

    // 0x1815a73d7: xor r10, r9
    r10 = t18;

    // 0x1815a73da: imul r10, r9
    r10 = t19;

    // 0x1815a73de: mov rcx, r10
    rcx = v3927;

    // 0x1815a73e1: shr rcx, 0x3c
    rcx = t20;

    // 0x1815a73e5: mov r11, r10
    r11 = v3927;

    // 0x1815a73e8: shr r11, 0x20
    r11 = t21;

    // 0x1815a73ec: shr r11, cl
    r11 = t22;

    // 0x1815a73f9: xor rcx, r8
    rcx = t23;

    // 0x1815a73fc: xor r11, r10
    r11 = t24;

    // 0x1815a73ff: imul r11, r9
    r11 = t25;

    // 0x1815a7403: xor r11, rdx
    r11 = t26;

    // 0x1815a7410: xor r9, r11
    r9 = t27;

    // 0x1815a7413: or r9, rcx
    r9 = t28;

    // 0x1815a7420: mov r10, rbx
    r10 = v3809;

    // 0x1815a7423: mov r14, rbx
    r14 = v3809;

    // 0x1815a742a: xor r10, r8
    r10 = t29;

    // 0x1815a742d: imul r10, r8
    r10 = t30;

    // 0x1815a7431: mov rcx, r10
    rcx = v4023;

    // 0x1815a7434: shr rcx, 0x3c
    rcx = t31;

    // 0x1815a7438: mov r11, r10
    r11 = v4023;

    // 0x1815a743b: shr r11, 0x20
    r11 = t32;

    // 0x1815a743f: shr r11, cl
    r11 = t33;

    // 0x1815a7442: xor r11, r10
    r11 = t34;

    // 0x1815a7445: imul r11, r8
    r11 = t35;

    // 0x1815a7449: xor r11, rdx
    r11 = t36;

    // 0x1815a7456: xor rcx, r11
    rcx = t37;

    // 0x1815a7473: sub r8, rdi
    r8 = v4101;

    // 0x1815a747d: imul r8, r10
    r8 = v4111;

    // 0x1815a7484: or rcx, r9
    rcx = t38;

    // 0x1815a7487: sete r10b
    r10 = t39;

    // 0x1815a748b: mov r11, r10
    r11 = v4137;

    // 0x1815a7498: mov r10, r14
    r10 = v4003;

    // 0x1815a749b: xor r10, r9
    r10 = t40;

    // 0x1815a749e: imul r10, r9
    r10 = t41;

    // 0x1815a74a2: mov rcx, r10
    rcx = v4152;

    // 0x1815a74a5: shr rcx, 0x3c
    rcx = t42;

    // 0x1815a74a9: mov rbx, r10
    rbx = v4152;

    // 0x1815a74ac: shr rbx, 0x20
    rbx = t43;

    // 0x1815a74b0: shr rbx, cl
    rbx = t44;

    // 0x1815a74b3: and r11d, eax
    r11 = t45;

    // 0x1815a74bd: xor rbx, r10
    rbx = t46;

    // 0x1815a74c0: imul rbx, r9
    rbx = t47;

    // 0x1815a74c4: xor rbx, rdx
    rbx = t48;

    // 0x1815a74ce: add r8, rdi
    r8 = v4119;

    // 0x1815a74d1: mov rax, rbx
    rax = v4211;

    // 0x1815a74d4: sub rax, r8
    rax = t49;

    // 0x1815a74e1: add r14, rax
    r14 = t50;

    // 0x1815a74e4: imul r14, r11
    r14 = t51;

    // 0x1815a750f: add r14, r8
    r14 = t52;

    // 0x1815a751c: mov r11, qword ptr [rbp - 0x98]
    r11 = v2794;

    // 0x1815a7523: mov rdi, r11
    rdi = v4313;

    // 0x1815a7526: xor rdi, rax
    rdi = v4311;

    // 0x1815a752d: mov rcx, rdi
    rcx = v4324;

    // 0x1815a7534: mov r8, rdi
    r8 = v4324;

    // 0x1815a754b: mov rbx, r11
    rbx = v4313;

    // 0x1815a754e: xor rbx, rdi
    rbx = v4360;

    // 0x1815a7555: mov rcx, rbx
    rcx = v4371;

    // 0x1815a755c: mov r9, rbx
    r9 = v4371;

    // 0x1815a7563: shr r9, cl
    r9 = v4386;

    // 0x1815a758d: sub rbx, r14
    rbx = t53;

    // 0x1815a7597: imul rbx, rax
    rbx = v4450;

    // 0x1815a75c1: mov rax, r12
    rax = v3624;

    // 0x1815a75c4: mov r12, r11
    r12 = v4313;

    // 0x1815a75c7: xor r12, r9
    r12 = v4511;

    // 0x1815a75ce: mov rcx, r12
    rcx = v4524;

    // 0x1815a75d5: mov r15, r12
    r15 = v4524;

    // 0x1815a75df: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1815a75e6: mov rdx, qword ptr [rax + 8]
    rdx = v2059;

    // 0x1815a75ea: mov rcx, qword ptr [rax + 0x50]
    rcx = v2234;

    // 0x1815a75f5: mov rcx, qword ptr [rax + 0x80]
    rcx = v2049;

    // 0x1815a7600: mov rcx, qword ptr [rax + 0xc8]
    rcx = v2051;

    // 0x1815a760b: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2247;

    // 0x1815a7639: mov rax, qword ptr [rbp - 0x10]
    rax = v3585;

    // 0x1815a7645: mov rax, qword ptr [rbp - 0x50]
    rax = v3626;

    // 0x1815a7681: mov r9, r11
    r9 = v4313;

    // 0x1815a7684: xor r9, rdi
    r9 = v4728;

    // 0x1815a768b: mov rcx, r9
    rcx = v4739;

    // 0x1815a7692: mov r12, r9
    r12 = v4739;

    // 0x1815a76cd: mov rdi, rax
    rdi = v4829;

    // 0x1815a76de: mov rsi, r11
    rsi = v4313;

    // 0x1815a76e1: xor rsi, rax
    rsi = v4849;

    // 0x1815a76e8: mov rcx, rsi
    rcx = v4860;

    // 0x1815a76ef: mov r9, rsi
    r9 = v4860;

    // 0x1815a7707: mov rcx, r9
    rcx = v4900;

    // 0x1815a770a: sub rcx, r14
    rcx = t54;

    // 0x1815a770d: sub rcx, rbx
    rcx = t55;

    // 0x1815a771a: add r10, rcx
    r10 = t56;

    // 0x1815a7727: mov rsi, rdx
    rsi = v4566;

    // 0x1815a772a: xor rsi, r9
    rsi = t57;

    // 0x1815a772d: imul rsi, r9
    rsi = t58;

    // 0x1815a7731: mov rcx, rsi
    rcx = v4957;

    // 0x1815a7734: shr rcx, 0x3c
    rcx = t59;

    // 0x1815a7738: mov r8, rsi
    r8 = v4957;

    // 0x1815a773b: shr r8, 0x20
    r8 = t60;

    // 0x1815a773f: shr r8, cl
    r8 = t61;

    // 0x1815a7742: xor r8, rsi
    r8 = t62;

    // 0x1815a774f: mov rax, rdx
    rax = v4566;

    // 0x1815a7752: xor rax, r12
    rax = t63;

    // 0x1815a7755: imul rax, r12
    rax = t64;

    // 0x1815a7759: mov rcx, rax
    rcx = v5004;

    // 0x1815a775c: shr rcx, 0x3c
    rcx = t65;

    // 0x1815a7760: mov rsi, rax
    rsi = v5004;

    // 0x1815a7763: shr rsi, 0x20
    rsi = t66;

    // 0x1815a7767: shr rsi, cl
    rsi = t67;

    // 0x1815a776a: imul r8, r9
    r8 = t68;

    // 0x1815a776e: xor rsi, rax
    rsi = t69;

    // 0x1815a7771: imul rsi, r12
    rsi = t70;

    // 0x1815a7775: xor rsi, r8
    rsi = t71;

    // 0x1815a7782: mov r9, rdx
    r9 = v4566;

    // 0x1815a7785: xor r9, rax
    r9 = t72;

    // 0x1815a7788: imul r9, rax
    r9 = t73;

    // 0x1815a778c: mov rcx, r9
    rcx = v5066;

    // 0x1815a778f: shr rcx, 0x3c
    rcx = t74;

    // 0x1815a7793: mov r12, r9
    r12 = v5066;

    // 0x1815a7796: shr r12, 0x20
    r12 = t75;

    // 0x1815a779a: shr r12, cl
    r12 = t76;

    // 0x1815a77a7: xor rcx, rsi
    rcx = t77;

    // 0x1815a77aa: xor r12, r9
    r12 = t78;

    // 0x1815a77ad: imul r12, rax
    r12 = t79;

    // 0x1815a77b1: xor r12, r8
    r12 = t80;

    // 0x1815a77be: xor rsi, r12
    rsi = t81;

    // 0x1815a77c1: or rsi, rcx
    rsi = t82;

    // 0x1815a77ce: xor rdx, rax
    rdx = t83;

    // 0x1815a77d1: imul rdx, rax
    rdx = t84;

    // 0x1815a77d5: mov rcx, rdx
    rcx = v5147;

    // 0x1815a77d8: shr rcx, 0x3c
    rcx = t85;

    // 0x1815a77dc: mov r9, rdx
    r9 = v5147;

    // 0x1815a77df: shr r9, 0x20
    r9 = t86;

    // 0x1815a77e3: shr r9, cl
    r9 = t87;

    // 0x1815a77e6: xor r9, rdx
    r9 = t88;

    // 0x1815a77e9: imul r9, rax
    r9 = t89;

    // 0x1815a77ed: xor r9, r8
    r9 = t90;

    // 0x1815a77fa: xor rcx, r9
    rcx = t91;

    // 0x1815a7801: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2829;

    // 0x1815a780f: lea rax, [rbx + r10]
    rax = v4471;

    // 0x1815a7813: add rax, r14
    rax = t92;

    // 0x1815a7820: sub rdx, rax
    rdx = t93;

    // 0x1815a7832: or rcx, rsi
    rcx = t94;

    // 0x1815a7835: sete r15b
    r15 = t95;

    // 0x1815a7843: mov r12, r11
    r12 = v4313;

    // 0x1815a7846: xor r12, r9
    r12 = v5271;

    // 0x1815a784d: mov rcx, r12
    rcx = v5282;

    // 0x1815a7854: mov r8, r12
    r8 = v5282;

    // 0x1815a785e: or r15d, dword ptr [rbp - 0xd0]
    r15 = t96;

    // 0x1815a7873: mov rcx, r8
    rcx = v5337;

    // 0x1815a7876: sub rcx, r14
    rcx = t97;

    // 0x1815a7879: sub rcx, rbx
    rcx = t98;

    // 0x1815a787c: sub rcx, r10
    rcx = v5354;

    // 0x1815a787f: sub rcx, rdx
    rcx = v5362;

    // 0x1815a788c: add rdi, rcx
    rdi = t99;

    // 0x1815a788f: add rax, qword ptr [rbp - 0x40]
    rax = t100;

    // 0x1815a7893: add rax, rdx
    rax = v5388;

    // 0x1815a78a0: add rcx, rax
    rcx = t101;

    // 0x1815a78a7: add rcx, rdi
    rcx = v5406;

    // 0x1815a78b7: mov r13, qword ptr [rbp - 0x28]
    r13 = v2792;

    // 0x1815a78bf: mov r12, r11
    r12 = v4313;

    // 0x1815a78c2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3809;

    // 0x1815a78c6: sub rcx, r11
    rcx = v5463;

    // 0x1815a78cf: or rdx, r15
    rdx = v5475;

    // 0x1815a78d2: mov r11, r15
    r11 = v5319;

    // 0x1815a78d5: mov rax, rcx
    rax = v5465;

    // 0x1815a78d8: imul rax, rdx
    rax = v5491;

    // 0x1815a78dc: add rax, r12
    rax = v5493;

    // 0x1815a78e3: mov rax, qword ptr [rbp - 0xf0]
    rax = v3226;

    // 0x1815a78ea: imul rax, rdx
    rax = v5516;

    // 0x1815a78ee: add rax, qword ptr [rbp - 0xe8]
    rax = t102;

    // 0x1815a78f9: mov r15, r13
    r15 = v5448;

    // 0x1815a7906: mov r13, qword ptr [rbp - 0x30]
    r13 = v2796;

    // 0x1815a790d: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4581;

    // 0x1815a7911: sub r9, rsi
    r9 = t103;

    // 0x1815a791e: add rax, r9
    rax = t104;

    // 0x1815a793b: imul rax, qword ptr [rbp - 0x48]
    rax = v5566;

    // 0x1815a794a: imul r10, rsi
    r10 = t105;

    // 0x1815a794e: sub r10, rax
    r10 = t106;

    // 0x1815a7956: lea r9, [rax + rsi]
    r9 = t107;

    // 0x1815a795a: add rax, r10
    rax = v5593;

    // 0x1815a795d: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3285;

    // 0x1815a7964: sub rcx, rax
    rcx = t108;

    // 0x1815a7967: sub rcx, rsi
    rcx = t109;

    // 0x1815a796a: add rbx, rcx
    rbx = t110;

    // 0x1815a7977: imul r14, rsi
    r14 = t111;

    // 0x1815a797b: sub r14, rax
    r14 = t112;

    // 0x1815a797e: add r10, r9
    r10 = v5615;

    // 0x1815a7981: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5238;

    // 0x1815a7989: sub r14, rbx
    r14 = v5657;

    // 0x1815a798c: add r10, rbx
    r10 = v5665;

    // 0x1815a7993: add r10, r14
    r10 = v5687;

    // 0x1815a79aa: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4594;

    // 0x1815a79ae: sub rsi, rax
    rsi = t113;

    // 0x1815a79bb: add r9, rsi
    r9 = t114;

    // 0x1815a79cb: imul r9, rdx
    r9 = v5739;

    // 0x1815a79cf: add r10, r9
    r10 = t115;

    // 0x1815a79d9: mov rax, qword ptr [rbp - 0xb0]
    rax = v4498;

    // 0x1815a79e4: mov r10, rcx
    r10 = v5673;

    // 0x1815a79e7: or r10, qword ptr [rbp - 0x38]
    r10 = v4278;

    // 0x1815a79eb: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4706;

    // 0x1815a79f2: or rcx, r10
    rcx = v5798;

    // 0x1815a79f8: or rax, r11
    rax = v5807;

    // 0x1815a79fb: mov rcx, rax
    rcx = v5814;

    // 0x1815a7a08: imul rax, rcx
    rax = v5823;

    // 0x1815a7a19: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4607;

    // 0x1815a7a20: imul r9, rcx
    r9 = v5839;

    // 0x1815a7a2b: mov rax, qword ptr [rbp - 0xa8]
    rax = v4620;

    // 0x1815a7a32: sub rax, r12
    rax = v5856;

    // 0x1815a7a35: imul rax, rdx
    rax = v5858;

    // 0x1815a7a39: add rax, r12
    rax = v5866;

    // 0x1815a7a95: imul r9d, ecx
    r9 = t116;

    // 0x1815a7a99: xor r9, rdx
    r9 = t117;

    // 0x1815a7a9f: sub r12, r9
    r12 = t118;

    // 0x1815a7aa2: mov r13, qword ptr [rbp - 0x18]
    r13 = v4829;

    // 0x1815a7aa6: or rdi, r13
    rdi = v5979;

    // 0x1815a7aa9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4278;

    // 0x1815a7aad: or rcx, rdi
    rcx = v5981;

    // 0x1815a7ab4: mov rax, qword ptr [rbp - 0x50]
    rax = v3626;

    // 0x1815a7ab8: sub rax, r9
    rax = t119;

    // 0x1815a7abb: lea rdx, [rcx + r9]
    rdx = v5957;

    // 0x1815a7abf: sub rax, rcx
    rax = v6003;

    // 0x1815a7ac2: mov r9, r12
    r9 = v5971;

    // 0x1815a7ac5: sub r9, rcx
    r9 = v6021;

    // 0x1815a7acd: add rdx, rax
    rdx = v6011;

    // 0x1815a7ad0: sub r9, rax
    r9 = v6023;

    // 0x1815a7ad3: mov r15, r11
    r15 = v5489;

    // 0x1815a7ada: add r9, rdx
    r9 = v6035;

    // 0x1815a7add: mov r12, qword ptr [rbp - 0x28]
    r12 = v2792;

    // 0x1815a7ae9: or rdi, r10
    rdi = v5791;

    // 0x1815a7af9: mov rax, qword ptr [rbp - 0xb8]
    rax = v4633;

    // 0x1815a7b00: lea r9, [rdx + rax]
    r9 = v6087;

    // 0x1815a7b16: add r9, rdx
    r9 = v6087;

    // 0x1815a7b19: sub r9, rdi
    r9 = v6109;

    // 0x1815a7b1c: add rdi, r14
    rdi = v5910;

    // 0x1815a7b30: add rdx, r9
    rdx = v6135;

    // 0x1815a7b4b: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4182;

    // 0x1815a7b52: mov rdi, r10
    rdi = v6184;

    // 0x1815a7b55: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4088;

    // 0x1815a7b5c: or rdi, r9
    rdi = t120;

    // 0x1815a7b5f: imul rdi, rdx
    rdi = t121;

    // 0x1815a7b63: add rdi, rsi
    rdi = t122;

    // 0x1815a7b70: sub rax, rdi
    rax = t123;

    // 0x1815a7b73: mov rsi, r13
    rsi = v5979;

    // 0x1815a7b7a: add rax, rdi
    rax = v6201;

    // 0x1815a7b87: sub rdx, rax
    rdx = t124;

    // 0x1815a7b94: add rdi, rax
    rdi = t125;

    // 0x1815a7b9b: add rdi, rdx
    rdi = v6245;

    // 0x1815a7bb7: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3762;

    // 0x1815a7bc7: sub rdx, rax
    rdx = v6292;

    // 0x1815a7bca: imul rdx, r9
    rdx = v6294;

    // 0x1815a7bce: mov r13, r9
    r13 = v6188;

    // 0x1815a7bd1: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4568;

    // 0x1815a7bd8: lea r9, [rax + r14]
    r9 = v6308;

    // 0x1815a7bdc: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4211;

    // 0x1815a7be3: sub rdi, r9
    rdi = t126;

    // 0x1815a7be6: sub rdi, rdx
    rdi = t127;

    // 0x1815a7be9: mov rbx, rdi
    rbx = v6322;

    // 0x1815a7bf6: add rdi, rbx
    rdi = t128;

    // 0x1815a7bf9: imul rdi, r10
    rdi = t129;

    // 0x1815a7bfd: mov rbx, r10
    rbx = v6184;

    // 0x1815a7c00: mov r10, qword ptr [rbp - 0x68]
    r10 = v4900;

    // 0x1815a7c0a: sub r10, rdi
    r10 = t130;

    // 0x1815a7c0d: mov r11, r10
    r11 = v6366;

    // 0x1815a7c1a: add r10, r11
    r10 = t131;

    // 0x1815a7c24: mov r11, rsi
    r11 = v6219;

    // 0x1815a7c2a: sub r8, rdi
    r8 = t132;

    // 0x1815a7c2d: sub r8, r10
    r8 = v6408;

    // 0x1815a7c3a: add r9, r8
    r9 = t133;

    // 0x1815a7c3d: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4553;

    // 0x1815a7c44: add rsi, rax
    rsi = v6436;

    // 0x1815a7c4a: add rsi, rdi
    rsi = t134;

    // 0x1815a7c4d: add rsi, r10
    rsi = v6460;

    // 0x1815a7c5a: add rax, rsi
    rax = t135;

    // 0x1815a7c61: add rax, r9
    rax = v6478;

    // 0x1815a7c6c: mov r8, r13
    r8 = v6306;

    // 0x1815a7c6f: or r8, rcx
    r8 = v6509;

    // 0x1815a7c7c: imul rax, r8
    rax = v6518;

    // 0x1815a7c8a: imul r8, rcx
    r8 = v6524;

    // 0x1815a7c9c: imul rdx, rbx
    rdx = t136;

    // 0x1815a7ca0: sub r8, rdx
    r8 = t137;

    // 0x1815a7cad: add rsi, r8
    rsi = t138;

    // 0x1815a7cb0: imul rsi, qword ptr [rbp - 0x48]
    rsi = v6548;

    // 0x1815a7cb5: sub r8, rsi
    r8 = t139;

    // 0x1815a7cc2: add r9, r8
    r9 = t140;

    // 0x1815a7cc9: sub r8, r9
    r8 = v6560;

    // 0x1815a7cd6: add r10, r8
    r10 = t141;

    // 0x1815a7cde: sub r8, r10
    r8 = v6582;

    // 0x1815a7ce1: add r8, rdi
    r8 = t142;

    // 0x1815a7ceb: add rax, rdx
    rax = t143;

    // 0x1815a7cee: add rax, rsi
    rax = t144;

    // 0x1815a7cf1: add rax, r9
    rax = v6640;

    // 0x1815a7cf4: add rax, r10
    rax = v6648;

    // 0x1815a7cf7: add rax, r8
    rax = v6656;

    // 0x1815a7d04: add rdx, rax
    rdx = t145;

    // 0x1815a7d07: add rdx, qword ptr [rbp - 0x20]
    rdx = t146;

    // 0x1815a7d12: pop rbp
    rbp = v2057;

    // 0x1803cfbc1: mov rsp, r12
    rsp = v6065;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5497;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5522;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5699;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5761;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5841;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v5870;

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
    rax = v6057;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6147;

    // 0x180390143: pop rax
    rax = v6770;

    // 0x18039025e: pop rbx
    rbx = v6750;

    // 0x18039025f: pop rax
    rax = v6848;

    // 0x1803901b4: pop rax
    rax = v6975;

    // 0x180887970: mov rax, qword ptr [r12]
    rax = v7402;

    // 0x180babce5: mov r8, qword ptr [r12 + 8]
    r8 = v6716;

    // 0x180babcf4: mov rsi, r8
    rsi = v7515;

    // 0x180babcf7: xor rsi, rax
    rsi = t147;

    // 0x180babcfa: imul rsi, rax
    rsi = t148;

    // 0x180babcfe: mov rcx, rsi
    rcx = v7528;

    // 0x180babd01: shr rcx, 0x3c
    rcx = t149;

    // 0x180babd05: mov rdx, rsi
    rdx = v7528;

    // 0x180babd08: shr rdx, 0x20
    rdx = t150;

    // 0x180babd0c: shr rdx, cl
    rdx = t151;

    // 0x180babd19: mov r9, r8
    r9 = v7515;

    // 0x180babd1c: xor r9, rdi
    r9 = t152;

    // 0x180babd1f: imul r9, rdi
    r9 = t153;

    // 0x180babd23: mov rcx, r9
    rcx = v7568;

    // 0x180babd26: shr rcx, 0x3c
    rcx = t154;

    // 0x180babd2a: mov r10, r9
    r10 = v7568;

    // 0x180babd2d: shr r10, 0x20
    r10 = t155;

    // 0x180babd31: shr r10, cl
    r10 = t156;

    // 0x180babd34: xor rdx, rsi
    rdx = t157;

    // 0x180babd37: imul rdx, rax
    rdx = t158;

    // 0x180babd3b: xor r10, r9
    r10 = t159;

    // 0x180babd3e: imul r10, rdi
    r10 = t160;

    // 0x180babd42: xor r10, rdx
    r10 = t161;

    // 0x180babd4f: add rax, r10
    rax = t162;

    // 0x180babd5c: mov rdi, r8
    rdi = v7515;

    // 0x180babd5f: xor rdi, rsi
    rdi = t163;

    // 0x180babd62: imul rdi, rsi
    rdi = t164;

    // 0x180babd66: mov rcx, rdi
    rcx = v7647;

    // 0x180babd69: shr rcx, 0x3c
    rcx = t165;

    // 0x180babd6d: mov r9, rdi
    r9 = v7647;

    // 0x180babd70: shr r9, 0x20
    r9 = t166;

    // 0x180babd74: shr r9, cl
    r9 = t167;

    // 0x180babd77: xor r9, rdi
    r9 = t168;

    // 0x180babd7a: imul r9, rsi
    r9 = t169;

    // 0x180babd7e: xor r9, rdx
    r9 = t170;

    // 0x180babd8b: xor rdi, r9
    rdi = t171;

    // 0x180babd98: mov r9, r8
    r9 = v7515;

    // 0x180babd9f: xor r9, rsi
    r9 = t172;

    // 0x180babda2: imul r9, rsi
    r9 = t173;

    // 0x180babda6: mov rcx, r9
    rcx = v7725;

    // 0x180babda9: shr rcx, 0x3c
    rcx = t174;

    // 0x180babdad: mov r10, r9
    r10 = v7725;

    // 0x180babdb0: shr r10, 0x20
    r10 = t175;

    // 0x180babdb4: shr r10, cl
    r10 = t176;

    // 0x180babdb7: xor r10, r9
    r10 = t177;

    // 0x180babdba: imul r10, rsi
    r10 = t178;

    // 0x180babdbe: xor r10, rdx
    r10 = t179;

    // 0x180babdcb: xor rcx, r10
    rcx = t180;

    // 0x180babdd0: or rcx, rdi
    rcx = t181;

    // 0x180babdd3: sete sil
    rsi = t182;

    // 0x180babde1: mov r9, r8
    r9 = v7515;

    // 0x180babde4: xor r9, rdi
    r9 = t183;

    // 0x180babde7: imul r9, rdi
    r9 = t184;

    // 0x180babdeb: mov rcx, r9
    rcx = v7808;

    // 0x180babdee: shr rcx, 0x3c
    rcx = t185;

    // 0x180babdf2: mov r10, r9
    r10 = v7808;

    // 0x180babdf5: shr r10, 0x20
    r10 = t186;

    // 0x180babdf9: shr r10, cl
    r10 = t187;

    // 0x180babdfc: mov rbp, qword ptr [r12 + 0x198]
    rbp = v7456;

    // 0x180babe04: xor r10, r9
    r10 = t188;

    // 0x180babe07: imul r10, rdi
    r10 = t189;

    // 0x180babe0b: xor r10, rdx
    r10 = t190;

    // 0x180babe20: sete cl
    rcx = t191;

    // 0x180babe23: and ecx, esi
    rcx = t192;

    // 0x180babe2a: imul rax, rcx
    rax = t193;

    // 0x180babe40: mov r9, qword ptr [r12 + 0x138]
    r9 = v6762;

    // 0x180babe4c: mov r11, rcx
    r11 = v7917;

    // 0x180babe68: mov r10, r9
    r10 = v7913;

    // 0x180babe6b: xor r10, rdx
    r10 = t194;

    // 0x180babe6e: imul r10, rdx
    r10 = t195;

    // 0x180babe72: mov rcx, r10
    rcx = v7950;

    // 0x180babe75: shr rcx, 0x3c
    rcx = t196;

    // 0x180babe79: mov rdi, r10
    rdi = v7950;

    // 0x180babe7c: shr rdi, 0x20
    rdi = t197;

    // 0x180babe80: shr rdi, cl
    rdi = t198;

    // 0x180babe83: sub rsi, rax
    rsi = t199;

    // 0x180babe86: imul rsi, r11
    rsi = v7979;

    // 0x180babe8a: xor rdi, r10
    rdi = t200;

    // 0x180babe8d: imul rdi, rdx
    rdi = t201;

    // 0x180babe9b: mov r11, r9
    r11 = v7913;

    // 0x180babe9e: xor r11, r10
    r11 = t202;

    // 0x180babea1: imul r11, r10
    r11 = t203;

    // 0x180babea5: mov rcx, r11
    rcx = v8013;

    // 0x180babea8: shr rcx, 0x3c
    rcx = t204;

    // 0x180babeac: mov rdx, r11
    rdx = v8013;

    // 0x180babeaf: shr rdx, 0x20
    rdx = t205;

    // 0x180babeb3: shr rdx, cl
    rdx = t206;

    // 0x180babeb6: xor rdx, r11
    rdx = t207;

    // 0x180babeb9: imul rdx, r10
    rdx = t208;

    // 0x180babebd: xor rdi, rdx
    rdi = t209;

    // 0x180babeca: mov r11, r9
    r11 = v7913;

    // 0x180babecd: xor r11, r10
    r11 = t210;

    // 0x180babed0: imul r11, r10
    r11 = t211;

    // 0x180babed4: mov rcx, r11
    rcx = v8071;

    // 0x180babed7: shr rcx, 0x3c
    rcx = t212;

    // 0x180babedb: mov r14, r11
    r14 = v8071;

    // 0x180babede: shr r14, 0x20
    r14 = t213;

    // 0x180babeec: shr r14, cl
    r14 = t214;

    // 0x180babeef: xor r15, rdi
    r15 = t215;

    // 0x180babef2: xor r14, r11
    r14 = t216;

    // 0x180babef5: imul r14, r10
    r14 = t217;

    // 0x180babef9: xor r14, rdx
    r14 = t218;

    // 0x180babf06: xor rcx, r14
    rcx = t219;

    // 0x180babf09: or rcx, r15
    rcx = t220;

    // 0x180babf0c: sete dil
    rdi = t221;

    // 0x180babf1a: mov r11, r9
    r11 = v7913;

    // 0x180babf1d: xor r11, r10
    r11 = t222;

    // 0x180babf20: imul r11, r10
    r11 = t223;

    // 0x180babf24: mov rcx, r11
    rcx = v8156;

    // 0x180babf27: shr rcx, 0x3c
    rcx = t224;

    // 0x180babf2b: mov r14, r11
    r14 = v8156;

    // 0x180babf2e: shr r14, 0x20
    r14 = t225;

    // 0x180babf32: shr r14, cl
    r14 = t226;

    // 0x180babf35: mov r8, qword ptr [r12 + 0x80]
    r8 = v6732;

    // 0x180babf3d: and bl, dil
    rbx = t227;

    // 0x180babf40: xor r14, r11
    r14 = t228;

    // 0x180babf43: imul r14, r10
    r14 = t229;

    // 0x180babf47: xor r14, rdx
    r14 = t230;

    // 0x180babf59: sete dil
    rdi = t231;

    // 0x180babf5d: mov r11, rdi
    r11 = v8229;

    // 0x180babf6a: xor r9, rdi
    r9 = t232;

    // 0x180babf6d: imul r9, rdi
    r9 = t233;

    // 0x180babf71: mov rcx, r9
    rcx = v8242;

    // 0x180babf74: shr rcx, 0x3c
    rcx = t234;

    // 0x180babf7d: mov r10, r9
    r10 = v8242;

    // 0x180babf80: shr r10, 0x20
    r10 = t235;

    // 0x180babf84: shr r10, cl
    r10 = t236;

    // 0x180babf87: movzx ecx, bl
    rcx = t237;

    // 0x180babf8a: and r11d, ecx
    r11 = t238;

    // 0x180babf92: xor r10, r9
    r10 = t239;

    // 0x180babf95: imul r10, rdi
    r10 = t240;

    // 0x180babf99: xor r10, rdx
    r10 = t241;

    // 0x180babfa1: add rsi, rax
    rsi = t242;

    // 0x180babfa4: mov rax, r10
    rax = v8316;

    // 0x180babfa7: sub rax, rsi
    rax = t243;

    // 0x180babfb4: add r13, rax
    r13 = t244;

    // 0x180babfb7: imul r13, r11
    r13 = t245;

    // 0x180babfc8: seta dl
    rdx = t246;

    // 0x180babfcb: add r13, rsi
    r13 = t247;

    // 0x180babfd8: mov r9, r8
    r9 = v8185;

    // 0x180babfdb: xor r9, rdi
    r9 = t248;

    // 0x180babfde: imul r9, rdi
    r9 = t249;

    // 0x180babfe2: mov rcx, r9
    rcx = v8397;

    // 0x180babfe5: shr rcx, 0x3c
    rcx = t250;

    // 0x180babfe9: mov rax, r9
    rax = v8397;

    // 0x180babfec: shr rax, 0x20
    rax = t251;

    // 0x180babff0: shr rax, cl
    rax = t252;

    // 0x180babffd: mov r11, r8
    r11 = v8185;

    // 0x180bac000: xor r11, r10
    r11 = t253;

    // 0x180bac003: imul r11, r10
    r11 = t254;

    // 0x180bac007: mov rcx, r11
    rcx = v8437;

    // 0x180bac00a: shr rcx, 0x3c
    rcx = t255;

    // 0x180bac00e: mov rsi, r11
    rsi = v8437;

    // 0x180bac011: shr rsi, 0x20
    rsi = t256;

    // 0x180bac015: shr rsi, cl
    rsi = t257;

    // 0x180bac018: xor rax, r9
    rax = t258;

    // 0x180bac01b: imul rax, rdi
    rax = t259;

    // 0x180bac01f: xor rsi, r11
    rsi = t260;

    // 0x180bac022: imul rsi, r10
    rsi = t261;

    // 0x180bac026: xor rax, rsi
    rax = t262;

    // 0x180bac033: xor rdi, rax
    rdi = t263;

    // 0x180bac040: mov r9, r8
    r9 = v8185;

    // 0x180bac043: xor r9, rax
    r9 = t264;

    // 0x180bac046: imul r9, rax
    r9 = t265;

    // 0x180bac04a: mov rcx, r9
    rcx = v8515;

    // 0x180bac04d: shr rcx, 0x3c
    rcx = t266;

    // 0x180bac051: mov r10, r9
    r10 = v8515;

    // 0x180bac054: shr r10, 0x20
    r10 = t267;

    // 0x180bac05a: shr r10, cl
    r10 = t268;

    // 0x180bac05f: xor r10, r9
    r10 = t269;

    // 0x180bac06b: imul r10, rax
    r10 = t270;

    // 0x180bac06f: xor r10, rsi
    r10 = t271;

    // 0x180bac07c: xor rcx, r10
    rcx = t272;

    // 0x180bac089: sub rax, r13
    rax = t273;

    // 0x180bac090: or rcx, rdi
    rcx = t274;

    // 0x180bac093: sete bl
    rbx = t275;

    // 0x180bac0a0: mov r9, r8
    r9 = v8185;

    // 0x180bac0a8: xor r9, rdi
    r9 = t276;

    // 0x180bac0ab: imul r9, rdi
    r9 = t277;

    // 0x180bac0af: mov rcx, r9
    rcx = v8638;

    // 0x180bac0b2: shr rcx, 0x3c
    rcx = t278;

    // 0x180bac0b6: mov r10, r9
    r10 = v8638;

    // 0x180bac0b9: shr r10, 0x20
    r10 = t279;

    // 0x180bac0bd: shr r10, cl
    r10 = t280;

    // 0x180bac0c0: xor r10, r9
    r10 = t281;

    // 0x180bac0c5: imul r10, rdi
    r10 = t282;

    // 0x180bac0c9: xor r10, rsi
    r10 = t283;

    // 0x180bac0de: sete dl
    rdx = t284;

    // 0x180bac0e6: mov r9, rdx
    r9 = v8708;

    // 0x180bac0f8: xor r8, rdx
    r8 = t285;

    // 0x180bac0fb: imul r8, rdx
    r8 = t286;

    // 0x180bac0ff: mov rcx, r8
    rcx = v8737;

    // 0x180bac102: shr rcx, 0x3c
    rcx = t287;

    // 0x180bac106: mov r10, r8
    r10 = v8737;

    // 0x180bac109: shr r10, 0x20
    r10 = t288;

    // 0x180bac10d: shr r10, cl
    r10 = t289;

    // 0x180bac110: xor r10, r8
    r10 = t290;

    // 0x180bac113: imul r10, rdx
    r10 = t291;

    // 0x180bac117: xor r10, rsi
    r10 = t292;

    // 0x180bac11f: mov rcx, r10
    rcx = v8777;

    // 0x180bac122: sub rcx, r13
    rcx = t293;

    // 0x180bac125: sub rcx, rax
    rcx = v8797;

    // 0x180bac132: add rsi, rcx
    rsi = t294;

    // 0x180bac143: mov r15, rbp
    r15 = v7837;

    // 0x180bac149: setb r11b
    r11 = t295;

    // 0x180bac15f: mov r8, rdx
    r8 = v8858;

    // 0x180bac16c: mov r14, qword ptr [rsp]
    r14 = v7515;

    // 0x180bac170: mov r9, r14
    r9 = v8864;

    // 0x180bac173: xor r9, rdi
    r9 = t296;

    // 0x180bac176: imul r9, rdi
    r9 = t297;

    // 0x180bac17a: mov rcx, r9
    rcx = v8875;

    // 0x180bac17d: shr rcx, 0x3c
    rcx = t298;

    // 0x180bac181: mov rdx, r9
    rdx = v8875;

    // 0x180bac184: shr rdx, 0x20
    rdx = t299;

    // 0x180bac188: shr rdx, cl
    rdx = t300;

    // 0x180bac18b: xor rdx, r9
    rdx = t301;

    // 0x180bac18e: imul rdx, rdi
    rdx = t302;

    // 0x180bac19c: mov r9, r14
    r9 = v8864;

    // 0x180bac19f: xor r9, rdi
    r9 = t303;

    // 0x180bac1a2: imul r9, rdi
    r9 = t304;

    // 0x180bac1a6: mov rcx, r9
    rcx = v8926;

    // 0x180bac1a9: shr rcx, 0x3c
    rcx = t305;

    // 0x180bac1ad: mov r10, r9
    r10 = v8926;

    // 0x180bac1b0: shr r10, 0x20
    r10 = t306;

    // 0x180bac1b4: shr r10, cl
    r10 = t307;

    // 0x180bac1b7: xor r10, r9
    r10 = t308;

    // 0x180bac1ba: imul r10, rdi
    r10 = t309;

    // 0x180bac1be: xor r10, rdx
    r10 = t310;

    // 0x180bac1cb: xor rdi, r10
    rdi = t311;

    // 0x180bac1d8: mov rbx, r14
    rbx = v8864;

    // 0x180bac1db: xor rbx, r10
    rbx = t312;

    // 0x180bac1de: imul rbx, r10
    rbx = t313;

    // 0x180bac1e2: mov rcx, rbx
    rcx = v8993;

    // 0x180bac1e5: shr rcx, 0x3c
    rcx = t314;

    // 0x180bac1e9: mov r9, rbx
    r9 = v8993;

    // 0x180bac1ec: shr r9, 0x20
    r9 = t315;

    // 0x180bac1f0: shr r9, cl
    r9 = t316;

    // 0x180bac1f3: xor r9, rbx
    r9 = t317;

    // 0x180bac1f6: imul r9, r10
    r9 = t318;

    // 0x180bac1fa: xor r9, rdx
    r9 = t319;

    // 0x180bac207: mov rbx, r14
    rbx = v8864;

    // 0x180bac20a: xor rbx, r10
    rbx = t320;

    // 0x180bac20d: imul rbx, r10
    rbx = t321;

    // 0x180bac211: mov rcx, rbx
    rcx = v9051;

    // 0x180bac214: shr rcx, 0x3c
    rcx = t322;

    // 0x180bac218: mov rbp, rbx
    rbp = v9051;

    // 0x180bac21b: shr rbp, 0x20
    rbp = t323;

    // 0x180bac21f: shr rbp, cl
    rbp = t324;

    // 0x180bac22c: xor rcx, r9
    rcx = t325;

    // 0x180bac22f: or rcx, rdi
    rcx = t326;

    // 0x180bac232: xor rbp, rbx
    rbp = t327;

    // 0x180bac235: imul rbp, r10
    rbp = t328;

    // 0x180bac239: xor rbp, rdx
    rbp = t329;

    // 0x180bac246: xor r9, rbp
    r9 = t330;

    // 0x180bac253: add rdi, r13
    rdi = v8378;

    // 0x180bac260: sub r10, rdi
    r10 = t331;

    // 0x180bac271: or r9, rcx
    r9 = t332;

    // 0x180bac274: sete bl
    rbx = t333;

    // 0x180bac284: mov rbp, r14
    rbp = v8864;

    // 0x180bac287: xor rbp, rbx
    rbp = t334;

    // 0x180bac28a: imul rbp, rbx
    rbp = t335;

    // 0x180bac28e: mov rcx, rbp
    rcx = v9203;

    // 0x180bac291: shr rcx, 0x3c
    rcx = t336;

    // 0x180bac295: mov r9, rbp
    r9 = v9203;

    // 0x180bac298: shr r9, 0x20
    r9 = t337;

    // 0x180bac29c: shr r9, cl
    r9 = t338;

    // 0x180bac29f: xor r9, rbp
    r9 = t339;

    // 0x180bac2a2: imul r9, rbx
    r9 = t340;

    // 0x180bac2a6: xor r9, rdx
    r9 = t341;

    // 0x180bac2ae: mov rcx, r9
    rcx = v9243;

    // 0x180bac2b1: sub rcx, r13
    rcx = t342;

    // 0x180bac2b4: sub rcx, rax
    rcx = v9263;

    // 0x180bac2b7: sub rcx, rsi
    rcx = v9271;

    // 0x180bac2ba: sub rcx, r10
    rcx = v9279;

    // 0x180bac2c7: add rax, rcx
    rax = t343;

    // 0x180bac2ca: mov rdx, qword ptr [rsp + 0x58]
    rdx = v7398;

    // 0x180bac2cf: mov rcx, qword ptr [rdx]
    rcx = v7435;

    // 0x180bac2d7: add rdi, rcx
    rdi = t344;

    // 0x180bac2da: add rdi, r10
    rdi = v9320;

    // 0x180bac2e7: add rcx, rdi
    rcx = t345;

    // 0x180bac2f3: add rcx, rax
    rcx = v9338;

    // 0x180bac308: mov rcx, qword ptr [rdx + 0x38]
    rcx = v6722;

    // 0x180bac30c: mov r10, rdx
    r10 = v9305;

    // 0x180bac30f: sub rcx, rax
    rcx = t346;

    // 0x180bac31c: add rdx, rcx
    rdx = t347;

    // 0x180bac329: or r11b, cl
    r11 = t348;

    // 0x180bac333: or rcx, r8
    rcx = v9435;

    // 0x180bac336: imul rcx, rdx
    rcx = v9403;

    // 0x180bac347: add r8, rcx
    r8 = t349;

    // 0x180bac34a: mov rdx, qword ptr [r10 + 0x78]
    rdx = v6782;

    // 0x180bac34e: sub rdx, r14
    rdx = t350;

    // 0x180bac351: mov rsi, qword ptr [rsp + 8]
    rsi = v7872;

    // 0x180bac356: imul rsi, rdx
    rsi = t351;

    // 0x180bac35a: add r14, rsi
    r14 = t352;

    // 0x180bac36a: sub rdi, r14
    rdi = t353;

    // 0x180bac377: add rcx, rdi
    rcx = t354;

    // 0x180bac37a: mov r15, qword ptr [rsp + 0x20]
    r15 = v8287;

    // 0x180bac37f: or r15, qword ptr [rsp + 0x38]
    r15 = t355;

    // 0x180bac384: imul rcx, r15
    rcx = t356;

    // 0x180bac388: add rsi, rcx
    rsi = t357;

    // 0x180bac38b: sub rdx, rsi
    rdx = t358;

    // 0x180bac38e: mov r9, qword ptr [r10 + 0x120]
    r9 = v6758;

    // 0x180bac39f: mov r11, r9
    r11 = v9551;

    // 0x180bac3a2: and r11, rbx
    r11 = t359;

    // 0x180bac3a5: add r11, r11
    r11 = t360;

    // 0x180bac3a8: lea rbp, [r9 + rbx]
    rbp = t361;

    // 0x180bac3ac: mov r13, rbp
    r13 = v9572;

    // 0x180bac3af: sub rbp, r11
    rbp = t362;

    // 0x180bac3bc: and r13, r11
    r13 = t363;

    // 0x180bac3bf: and rbp, r11
    rbp = t364;

    // 0x180bac3c2: mov r12, qword ptr [rsp + 0x28]
    r12 = v8708;

    // 0x180bac3c7: or r12, qword ptr [rsp + 0x30]
    r12 = v8560;

    // 0x180bac3cc: mov r11, r12
    r11 = v9602;

    // 0x180bac3d3: mov rsi, r9
    rsi = v9551;

    // 0x180bac3d6: shr rsi, 0x26
    rsi = t365;

    // 0x180bac3da: mov rdi, r9
    rdi = v9551;

    // 0x180bac3dd: shr rdi, 0x25
    rdi = t366;

    // 0x180bac3e1: and edi, 0x296c876
    rdi = t367;

    // 0x180bac3ec: seta al
    rax = t368;

    // 0x180bac3ef: or eax, edi
    rax = t369;

    // 0x180bac3f4: mov rdi, r10
    rdi = v9391;

    // 0x180bac3f7: mov r10, qword ptr [r10 + 0x50]
    r10 = v6959;

    // 0x180bac3ff: mov r13, qword ptr [rdi + 0xf0]
    r13 = v6972;

    // 0x180bac406: mov r10d, dword ptr [rdi + 0x170]
    r10 = t370;

    // 0x180bac40d: mov rbx, qword ptr [rsp + 0x18]
    rbx = v9361;

    // 0x180bac419: adc esi, 0
    rsi = t371;

    // 0x180bac41c: sub esi, eax
    rsi = t372;

    // 0x180bac41e: add esi, 0x14b643b
    rsi = t373;

    // 0x180bac424: shl rsi, 0x26
    rsi = t374;

    // 0x180bac428: sub rbp, r14
    rbp = t375;

    // 0x180bac42b: add rbp, rsi
    rbp = t376;

    // 0x180bac42e: sub rbp, r11
    rbp = v9760;

    // 0x180bac431: sub rbp, rcx
    rbp = t377;

    // 0x180bac434: add rcx, r14
    rcx = t378;

    // 0x180bac437: sub rdx, r11
    rdx = v9543;

    // 0x180bac43a: add rcx, r11
    rcx = v9784;

    // 0x180bac43d: mov r14, qword ptr [rsp + 0x48]
    r14 = v9152;

    // 0x180bac446: sub rdx, rbp
    rdx = v9792;

    // 0x180bac449: add rcx, rbp
    rcx = v9800;

    // 0x180bac44c: mov rbx, qword ptr [rsp + 0x40]
    rbx = v9185;

    // 0x180bac455: add rcx, rdx
    rcx = v9822;

    // 0x180bac45c: mov rbp, rdi
    rbp = v9674;

    // 0x180bac469: mov r8, qword ptr [rsp + 0x10]
    r8 = v8829;

    // 0x180bac47e: xor rax, r9
    rax = t379;

    // 0x180bac48b: mov rdx, qword ptr [rsp + 0x68]
    rdx = v8185;

    // 0x180bac490: imul rcx, rdx
    rcx = t380;

    // 0x180bac494: sub rdx, rax
    rdx = t381;

    // 0x180bac497: mov rsi, rdx
    rsi = v9893;

    // 0x180bac49a: mov r9, qword ptr [rsp + 8]
    r9 = v7872;

    // 0x180bac49f: imul rsi, r9
    rsi = t382;

    // 0x180bac4a3: add rax, rsi
    rax = t383;

    // 0x180bac4a6: sub rcx, rax
    rcx = t384;

    // 0x180bac4a9: imul rcx, r15
    rcx = t385;

    // 0x180bac4ad: add rsi, rcx
    rsi = t386;

    // 0x180bac4b0: sub rdx, rsi
    rdx = t387;

    // 0x180bac4b3: mov rsi, rdx
    rsi = v9937;

    // 0x180bac4c7: sub rdi, rax
    rdi = t388;

    // 0x180bac4ca: sub rdi, rsi
    rdi = v9960;

    // 0x180bac4cd: sub rdi, rcx
    rdi = t389;

    // 0x180bac4da: add r8, rdi
    r8 = t390;

    // 0x180bac4dd: add rcx, rax
    rcx = t391;

    // 0x180bac4e0: sub rdx, rsi
    rdx = v9937;

    // 0x180bac4e3: add rcx, rsi
    rcx = v9994;

    // 0x180bac4ea: sub rdx, r8
    rdx = v10002;

    // 0x180bac4ed: add rcx, r8
    rcx = v10010;

    // 0x180bac4f4: add rcx, rdx
    rcx = v10030;

    // 0x180bac508: imul rax, r13
    rax = t392;

    // 0x180bac50c: sub r13, r10
    r13 = t393;

    // 0x180bac50f: mov rdx, r13
    rdx = v10067;

    // 0x180bac512: imul rdx, r9
    rdx = t394;

    // 0x180bac516: sub rax, r10
    rax = t395;

    // 0x180bac519: sub rax, rdx
    rax = t396;

    // 0x180bac51c: imul rax, r15
    rax = t397;

    // 0x180bac520: lea rcx, [rdx + r10]
    rcx = t398;

    // 0x180bac524: sub r13, rdx
    r13 = t399;

    // 0x180bac527: add rcx, rax
    rcx = t400;

    // 0x180bac52a: sub r13, rax
    r13 = t401;

    // 0x180bac537: imul rdx, r9
    rdx = t402;

    // 0x180bac545: add rax, rdx
    rax = t403;

    // 0x180bac548: imul rax, qword ptr [rsp + 0x38]
    rax = v10135;

    // 0x180bac54e: sub rdx, rax
    rdx = t404;

    // 0x180bac55b: add rdi, rdx
    rdi = t405;

    // 0x180bac55e: mov r11, qword ptr [rsp + 0x20]
    r11 = v8287;

    // 0x180bac563: imul rdi, r11
    rdi = t406;

    // 0x180bac567: sub rdx, rdi
    rdx = t407;

    // 0x180bac574: add rsi, rdx
    rsi = t408;

    // 0x180bac577: imul rsi, r12
    rsi = 0x0;

    // 0x180bac57b: sub rdx, rsi
    rdx = v10171;

    // 0x180bac588: add r10, rdx
    r10 = t409;

    // 0x180bac58b: imul r10, r14
    r10 = 0x0;

    // 0x180bac58f: or r14, rbx
    r14 = v9830;

    // 0x180bac592: or r14, r12
    r14 = v9602;

    // 0x180bac599: add r13, rcx
    r13 = v10111;

    // 0x180bac5a3: mov r15, qword ptr [rsp + 0x60]
    r15 = v9307;

    // 0x180bac5a8: mov r14, qword ptr [rsp]
    r14 = v9676;

    // 0x180bac5bd: imul r8, r11
    r8 = t410;

    // 0x180bac5d3: sub r9, r8
    r9 = t411;

    // 0x180bac5e0: add r11, r9
    r11 = t412;

    // 0x180bac5e7: mov r9, qword ptr [rsp + 0x50]
    r9 = v9243;

    // 0x180bac5ec: sub r9, r8
    r9 = t413;

    // 0x180bac5ef: sub r9, r11
    r9 = v10313;

    // 0x180bac5f2: mov r12, r9
    r12 = v10321;

    // 0x180bac5ff: add r9, r12
    r9 = t414;

    // 0x180bac602: add r8, rcx
    r8 = t415;

    // 0x180bac605: add r8, r11
    r8 = v10341;

    // 0x180bac612: add rcx, r8
    rcx = t416;

    // 0x180bac619: add rcx, r9
    rcx = v10359;

    // 0x180bac62d: imul rcx, qword ptr [rsp + 8]
    rcx = t417;

    // 0x180bac633: add rcx, r14
    rcx = t418;

    // 0x180bac636: mov r8, qword ptr [rsp + 0x78]
    r8 = v8316;

    // 0x180bac63b: sub r14, r8
    r14 = t419;

    // 0x180bac648: add r9, r14
    r9 = t420;

    // 0x180bac651: add r14, qword ptr [rsp + 0x70]
    r14 = t421;

    // 0x180bac656: sub r14, r9
    r14 = v10428;

    // 0x180bac663: add r11, r14
    r11 = t422;

    // 0x180bac666: imul r11, qword ptr [rsp + 0x28]
    r11 = 0x0;

    // 0x180bac66c: add r8, r15
    r8 = t423;

    // 0x180bac66f: add r8, r9
    r8 = v10458;

    // 0x180bac672: mov r9, r8
    r9 = v10466;

    // 0x180bac67f: add r8, r9
    r8 = t424;

    // 0x180bac682: add r8, r11
    r8 = v10478;

    // 0x180bac68c: sub rdx, r10
    rdx = v10193;

    // 0x180bac699: add r8, rdx
    r8 = t425;

    // 0x180bac69c: imul r8, rbx
    r8 = 0x0;

    // 0x180bac6a0: add rcx, rax
    rcx = t426;

    // 0x180bac6a3: add rcx, rdi
    rcx = t427;

    // 0x180bac6a6: add rcx, rsi
    rcx = v10535;

    // 0x180bac6a9: add rcx, r10
    rcx = v10543;

    // 0x180bac6ac: add rcx, r8
    rcx = v10551;

    // 0x180bac6b9: add rax, rcx
    rax = t428;

    // 0x180bac6bc: add rax, qword ptr [rsp + 0x18]
    rax = t429;

    // 0x180bac6c1: mov r12, rbp
    r12 = v9855;

    // 0x180bac6cb: pop rbp
    rbp = v6772;
    rsp = 0x7fff001fee38;

    // 0x18040668d: mov rbp, qword ptr [r12 + 0x198]
    rbp = v10371;

    // 0x180406695: mov rax, qword ptr [r12 + 0x78]
    rax = v9836;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t430;
    *(uint8_t*)0x7fff001fee4e = t431;
    *(uint8_t*)0x7fff001fee4d = t432;
    *(uint8_t*)0x7fff001fee4c = t433;
    *(uint8_t*)0x7fff001fee4b = t434;
    *(uint8_t*)0x7fff001fee4a = t435;
    *(uint8_t*)0x7fff001fee49 = t436;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t437;
    *(uint8_t*)0x7fff001fee7e = t438;
    *(uint8_t*)0x7fff001fee7d = t439;
    *(uint8_t*)0x7fff001fee7c = t440;
    *(uint8_t*)0x7fff001fee7b = t441;
    *(uint8_t*)0x7fff001fee7a = t442;
    *(uint8_t*)0x7fff001fee79 = t443;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t444;
    *(uint8_t*)0x7fff001fee26 = t445;
    *(uint8_t*)0x7fff001fee25 = t446;
    *(uint8_t*)0x7fff001fee24 = t447;
    *(uint8_t*)0x7fff001fee23 = t448;
    *(uint8_t*)0x7fff001fee22 = t449;
    *(uint8_t*)0x7fff001fee21 = t450;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t451;
    *(uint8_t*)0x7fff001feebe = t452;
    *(uint8_t*)0x7fff001feebd = t453;
    *(uint8_t*)0x7fff001feebc = t454;
    *(uint8_t*)0x7fff001feebb = t455;
    *(uint8_t*)0x7fff001feeba = t456;
    *(uint8_t*)0x7fff001feeb9 = t457;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t458;
    *(uint8_t*)0x7fff001feec6 = t459;
    *(uint8_t*)0x7fff001feec5 = t460;
    *(uint8_t*)0x7fff001feec4 = t461;
    *(uint8_t*)0x7fff001feec3 = t462;
    *(uint8_t*)0x7fff001feec2 = t463;
    *(uint8_t*)0x7fff001feec1 = t464;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t465;
    *(uint8_t*)0x7fff001feee6 = t466;
    *(uint8_t*)0x7fff001feee5 = t467;
    *(uint8_t*)0x7fff001feee4 = t468;
    *(uint8_t*)0x7fff001feee3 = t469;
    *(uint8_t*)0x7fff001feee2 = t470;
    *(uint8_t*)0x7fff001feee1 = t471;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t472;
    *(uint8_t*)0x7fff001feefe = t473;
    *(uint8_t*)0x7fff001feefd = t474;
    *(uint8_t*)0x7fff001feefc = t475;
    *(uint8_t*)0x7fff001feefb = t476;
    *(uint8_t*)0x7fff001feefa = t477;
    *(uint8_t*)0x7fff001feef9 = t478;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t479;
    *(uint8_t*)0x7fff001fef0e = t480;
    *(uint8_t*)0x7fff001fef0d = t481;
    *(uint8_t*)0x7fff001fef0c = t482;
    *(uint8_t*)0x7fff001fef0b = t483;
    *(uint8_t*)0x7fff001fef0a = t484;
    *(uint8_t*)0x7fff001fef09 = t485;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t486;
    *(uint8_t*)0x7fff001fef36 = t487;
    *(uint8_t*)0x7fff001fef35 = t488;
    *(uint8_t*)0x7fff001fef34 = t489;
    *(uint8_t*)0x7fff001fef33 = t490;
    *(uint8_t*)0x7fff001fef32 = t491;
    *(uint8_t*)0x7fff001fef31 = t492;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t493;
    *(uint8_t*)0x7fff001fef66 = t494;
    *(uint8_t*)0x7fff001fef65 = t495;
    *(uint8_t*)0x7fff001fef64 = t496;
    *(uint8_t*)0x7fff001fef63 = t497;
    *(uint8_t*)0x7fff001fef62 = t498;
    *(uint8_t*)0x7fff001fef61 = t499;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t500;
    *(uint8_t*)0x7fff001fef7e = t501;
    *(uint8_t*)0x7fff001fef7d = t502;
    *(uint8_t*)0x7fff001fef7c = t503;
    *(uint8_t*)0x7fff001fef7b = t504;
    *(uint8_t*)0x7fff001fef7a = t505;
    *(uint8_t*)0x7fff001fef79 = t506;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t507;
    *(uint8_t*)0x7fff001fefbe = t508;
    *(uint8_t*)0x7fff001fefbd = t509;
    *(uint8_t*)0x7fff001fefbc = t510;
    *(uint8_t*)0x7fff001fefbb = t511;
    *(uint8_t*)0x7fff001fefba = t512;
    *(uint8_t*)0x7fff001fefb9 = t513;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803e72a9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1811ffff6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181200007: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1815a6ff1: push rbp
    *(uint8_t*)0x7fff001fee37 = t507;
    *(uint8_t*)0x7fff001fee36 = t508;
    *(uint8_t*)0x7fff001fee35 = t509;
    *(uint8_t*)0x7fff001fee34 = t510;
    *(uint8_t*)0x7fff001fee33 = t511;
    *(uint8_t*)0x7fff001fee32 = t512;
    *(uint8_t*)0x7fff001fee31 = t513;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1815a7019: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf5ee2d4f784c75a9;

    // 0x1815a702d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf5ee2d4f784c75aa;

    // 0x1815a70db: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x1815a70e9: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2894;

    // 0x1815a713f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815a7153: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3152;

    // 0x1815a719b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t514;
    *(uint8_t*)0x7fff001fed46 = t515;
    *(uint8_t*)0x7fff001fed45 = t516;
    *(uint8_t*)0x7fff001fed44 = t517;
    *(uint8_t*)0x7fff001fed43 = t518;
    *(uint8_t*)0x7fff001fed42 = t519;
    *(uint8_t*)0x7fff001fed41 = t520;
    *(uint64_t*)0x7fff001fed40 = v3226;

    // 0x1815a71b2: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x7a;
    *(uint8_t*)0x7fff001fed4e = 0x84;
    *(uint8_t*)0x7fff001fed4d = 0x24;
    *(uint8_t*)0x7fff001fed4c = 0xe9;
    *(uint8_t*)0x7fff001fed4b = 0xeb;
    *(uint8_t*)0x7fff001fed4a = 0x5;
    *(uint8_t*)0x7fff001fed49 = 0x9f;
    *(uint64_t*)0x7fff001fed48 = v3255;

    // 0x1815a71b9: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x1815a71c7: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v3285;

    // 0x1815a72b3: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2829;

    // 0x1815a72be: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v3585;

    // 0x1815a72d1: mov dword ptr [rbp - 0x18], edi
    *(uint32_t*)0x7fff001fee18 = 0xd607f2da;

    // 0x1815a72e0: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t521;
    *(uint8_t*)0x7fff001fede6 = t522;
    *(uint8_t*)0x7fff001fede5 = t523;
    *(uint8_t*)0x7fff001fede4 = t524;
    *(uint8_t*)0x7fff001fede3 = t525;
    *(uint8_t*)0x7fff001fede2 = t526;
    *(uint8_t*)0x7fff001fede1 = t527;
    *(uint64_t*)0x7fff001fede0 = v3626;

    // 0x1815a72eb: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x57;
    *(uint8_t*)0x7fff001fed2e = 0xf4;
    *(uint8_t*)0x7fff001fed2d = 0xa2;
    *(uint8_t*)0x7fff001fed2c = 0x1e;
    *(uint8_t*)0x7fff001fed2b = 0x16;
    *(uint8_t*)0x7fff001fed2a = 0xdd;
    *(uint8_t*)0x7fff001fed29 = 0x8e;
    *(uint64_t*)0x7fff001fed28 = v3648;

    // 0x1815a733d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x8f15ee7e56172ed4;

    // 0x1815a734a: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3762;

    // 0x1815a7361: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3c45a9bd7720e796;

    // 0x1815a7426: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t528;
    *(uint8_t*)0x7fff001fedd6 = t529;
    *(uint8_t*)0x7fff001fedd5 = t530;
    *(uint8_t*)0x7fff001fedd4 = t531;
    *(uint8_t*)0x7fff001fedd3 = t532;
    *(uint8_t*)0x7fff001fedd2 = t533;
    *(uint8_t*)0x7fff001fedd1 = t534;
    *(uint64_t*)0x7fff001fedd0 = v3809;

    // 0x1815a7462: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4088;

    // 0x1815a74b3: and r11d, eax
    *(bytes<0>*)<sym> = t535;

    // 0x1815a74b6: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t536;
    *(uint8_t*)0x7fff001fed5e = t537;
    *(uint8_t*)0x7fff001fed5d = t538;
    *(uint8_t*)0x7fff001fed5c = t539;
    *(uint8_t*)0x7fff001fed5b = t540;
    *(uint8_t*)0x7fff001fed5a = t541;
    *(uint8_t*)0x7fff001fed59 = t542;
    *(uint64_t*)0x7fff001fed58 = v4182;

    // 0x1815a74c7: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t543;
    *(uint8_t*)0x7fff001fed56 = t544;
    *(uint8_t*)0x7fff001fed55 = t545;
    *(uint8_t*)0x7fff001fed54 = t546;
    *(uint8_t*)0x7fff001fed53 = t547;
    *(uint8_t*)0x7fff001fed52 = t548;
    *(uint8_t*)0x7fff001fed51 = t549;
    *(uint64_t*)0x7fff001fed50 = v4211;

    // 0x1815a74f4: cmp r15, rax
    *(bytes<0>*)<sym> = 0x906a30637a363c3;

    // 0x1815a74fa: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4278;

    // 0x1815a7508: cmp r15, rax
    *(bytes<0>*)<sym> = 0x906a30637a363c4;

    // 0x1815a7571: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v2796;

    // 0x1815a7593: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4458;

    // 0x1815a75b0: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4498;

    // 0x1815a75e2: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4553;

    // 0x1815a75ee: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x7f;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xb6;
    *(uint64_t*)0x7fff001fed70 = v4568;

    // 0x1815a75fc: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t550;
    *(uint8_t*)0x7fff001fedc6 = t551;
    *(uint8_t*)0x7fff001fedc5 = t552;
    *(uint8_t*)0x7fff001fedc4 = t553;
    *(uint8_t*)0x7fff001fedc3 = t554;
    *(uint8_t*)0x7fff001fedc2 = t555;
    *(uint8_t*)0x7fff001fedc1 = t556;
    *(uint64_t*)0x7fff001fedc0 = v4581;

    // 0x1815a7607: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t557;
    *(uint8_t*)0x7fff001fedb6 = t558;
    *(uint8_t*)0x7fff001fedb5 = t559;
    *(uint8_t*)0x7fff001fedb4 = t560;
    *(uint8_t*)0x7fff001fedb3 = t561;
    *(uint8_t*)0x7fff001fedb2 = t562;
    *(uint8_t*)0x7fff001fedb1 = t563;
    *(uint64_t*)0x7fff001fedb0 = v4594;

    // 0x1815a7612: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t564;
    *(uint8_t*)0x7fff001fed96 = t565;
    *(uint8_t*)0x7fff001fed95 = t566;
    *(uint8_t*)0x7fff001fed94 = t567;
    *(uint8_t*)0x7fff001fed93 = t568;
    *(uint8_t*)0x7fff001fed92 = t569;
    *(uint8_t*)0x7fff001fed91 = t570;
    *(uint64_t*)0x7fff001fed90 = v4607;

    // 0x1815a7620: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v4620;

    // 0x1815a762e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4633;

    // 0x1815a7641: mov dword ptr [rax + rcx], r10d
    *(uint32_t*)0x7fff001fedd8 = 0xd607f2da;

    // 0x1815a7649: mov qword ptr [rsi + rcx], rax
    *(uint8_t*)0x7fff001feddf = t571;
    *(uint8_t*)0x7fff001fedde = t572;
    *(uint8_t*)0x7fff001feddd = t573;
    *(uint8_t*)0x7fff001feddc = t574;
    *(uint8_t*)0x7fff001feddb = t575;
    *(uint8_t*)0x7fff001fedda = t576;
    *(uint8_t*)0x7fff001fedd9 = t577;
    *(uint64_t*)0x7fff001fedd8 = v4659;

    // 0x1815a7669: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4706;

    // 0x1815a76b5: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf6fe35f21ee94fd7;

    // 0x1815a76bb: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4810;

    // 0x1815a76d0: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4829;

    // 0x1815a7703: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v4900;

    // 0x1815a7827: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5238;

    // 0x1815a785e: or r15d, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t578;

    // 0x1815a78aa: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t579;
    *(uint8_t*)0x7fff001fee16 = t580;
    *(uint8_t*)0x7fff001fee15 = t581;
    *(uint8_t*)0x7fff001fee14 = t582;
    *(uint8_t*)0x7fff001fee13 = t583;
    *(uint8_t*)0x7fff001fee12 = t584;
    *(uint8_t*)0x7fff001fee11 = t585;
    *(uint64_t*)0x7fff001fee10 = v5418;

    // 0x1815a78bb: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = t579;
    *(uint8_t*)0x7fff001fee46 = t580;
    *(uint8_t*)0x7fff001fee45 = t581;
    *(uint8_t*)0x7fff001fee44 = t582;
    *(uint8_t*)0x7fff001fee43 = t583;
    *(uint8_t*)0x7fff001fee42 = t584;
    *(uint8_t*)0x7fff001fee41 = t585;
    *(uint64_t*)0x7fff001fee40 = v5418;

    // 0x1815a78df: mov qword ptr [r13 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t586;
    *(uint8_t*)0x7fff001fee7e = t587;
    *(uint8_t*)0x7fff001fee7d = t588;
    *(uint8_t*)0x7fff001fee7c = t589;
    *(uint8_t*)0x7fff001fee7b = t590;
    *(uint8_t*)0x7fff001fee7a = t591;
    *(uint8_t*)0x7fff001fee79 = t592;
    *(uint64_t*)0x7fff001fee78 = v5497;

    // 0x1815a78f5: mov qword ptr [r13 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t593;
    *(uint8_t*)0x7fff001feebe = t594;
    *(uint8_t*)0x7fff001feebd = t595;
    *(uint8_t*)0x7fff001feebc = t596;
    *(uint8_t*)0x7fff001feebb = t597;
    *(uint8_t*)0x7fff001feeba = t598;
    *(uint8_t*)0x7fff001feeb9 = t599;
    *(uint64_t*)0x7fff001feeb8 = v5522;

    // 0x1815a7996: mov qword ptr [r15 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t600;
    *(uint8_t*)0x7fff001feec6 = t601;
    *(uint8_t*)0x7fff001feec5 = t602;
    *(uint8_t*)0x7fff001feec4 = t603;
    *(uint8_t*)0x7fff001feec3 = t604;
    *(uint8_t*)0x7fff001feec2 = t605;
    *(uint8_t*)0x7fff001feec1 = t606;
    *(uint64_t*)0x7fff001feec0 = v5699;

    // 0x1815a79d2: mov qword ptr [r15 + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t607;
    *(uint8_t*)0x7fff001fef0e = t608;
    *(uint8_t*)0x7fff001fef0d = t609;
    *(uint8_t*)0x7fff001fef0c = t610;
    *(uint8_t*)0x7fff001fef0b = t611;
    *(uint8_t*)0x7fff001fef0a = t612;
    *(uint8_t*)0x7fff001fef09 = t613;
    *(uint64_t*)0x7fff001fef08 = v5761;

    // 0x1815a7a24: mov qword ptr [r15 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t614;
    *(uint8_t*)0x7fff001fef36 = t615;
    *(uint8_t*)0x7fff001fef35 = t616;
    *(uint8_t*)0x7fff001fef34 = t617;
    *(uint8_t*)0x7fff001fef33 = t618;
    *(uint8_t*)0x7fff001fef32 = t619;
    *(uint8_t*)0x7fff001fef31 = t620;
    *(uint64_t*)0x7fff001fef30 = v5841;

    // 0x1815a7a3c: mov qword ptr [r15 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v5870;

    // 0x1815a7a95: imul r9d, ecx
    *(bytes<0>*)<sym> = t621;

    // 0x1815a7ae1: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t622;
    *(uint8_t*)0x7fff001fefb6 = t623;
    *(uint8_t*)0x7fff001fefb5 = t624;
    *(uint8_t*)0x7fff001fefb4 = t625;
    *(uint8_t*)0x7fff001fefb3 = t626;
    *(uint8_t*)0x7fff001fefb2 = t627;
    *(uint8_t*)0x7fff001fefb1 = t628;
    *(uint64_t*)0x7fff001fefb0 = v6057;

    // 0x1815a7b33: mov qword ptr [r12 + 0x190], rdx
    *(uint64_t*)0x7fff001fefd0 = v6147;

    // 0x1815a7b9e: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t629;
    *(uint8_t*)0x7fff001fefde = t630;
    *(uint8_t*)0x7fff001fefdd = t631;
    *(uint8_t*)0x7fff001fefdc = t632;
    *(uint8_t*)0x7fff001fefdb = t633;
    *(uint8_t*)0x7fff001fefda = t634;
    *(uint8_t*)0x7fff001fefd9 = t635;
    *(uint64_t*)0x7fff001fefd8 = v6257;

    // 0x1815a7c64: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t636;
    *(uint8_t*)0x7fff001fefe6 = t637;
    *(uint8_t*)0x7fff001fefe5 = t638;
    *(uint8_t*)0x7fff001fefe4 = t639;
    *(uint8_t*)0x7fff001fefe3 = t640;
    *(uint8_t*)0x7fff001fefe2 = t641;
    *(uint8_t*)0x7fff001fefe1 = t642;
    *(uint64_t*)0x7fff001fefe0 = v6490;

    // 0x1803cfbdb: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xfb;
    *(uint64_t*)0x7fff001fee38 = 0x1803cfbe0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t643;
    *(uint8_t*)0x7fff001fee4e = t644;
    *(uint8_t*)0x7fff001fee4d = t645;
    *(uint8_t*)0x7fff001fee4c = t646;
    *(uint8_t*)0x7fff001fee4b = t647;
    *(uint8_t*)0x7fff001fee4a = t648;
    *(uint8_t*)0x7fff001fee49 = t649;
    *(uint64_t*)0x7fff001fee48 = v6716;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t650;
    *(uint8_t*)0x7fff001fee36 = t651;
    *(uint8_t*)0x7fff001fee35 = t652;
    *(uint8_t*)0x7fff001fee34 = t653;
    *(uint8_t*)0x7fff001fee33 = t654;
    *(uint8_t*)0x7fff001fee32 = t655;
    *(uint8_t*)0x7fff001fee31 = t656;
    *(uint64_t*)0x7fff001fee30 = v6770;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6834;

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
    *(uint8_t*)0x7fff001fee7f = t657;
    *(uint8_t*)0x7fff001fee7e = t658;
    *(uint8_t*)0x7fff001fee7d = t659;
    *(uint8_t*)0x7fff001fee7c = t660;
    *(uint8_t*)0x7fff001fee7b = t661;
    *(uint8_t*)0x7fff001fee7a = t662;
    *(uint8_t*)0x7fff001fee79 = t663;
    *(uint64_t*)0x7fff001fee78 = v6722;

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
    *(uint8_t*)0x7fff001fee2f = t664;
    *(uint8_t*)0x7fff001fee2e = t665;
    *(uint8_t*)0x7fff001fee2d = t666;
    *(uint8_t*)0x7fff001fee2c = t667;
    *(uint8_t*)0x7fff001fee2b = t668;
    *(uint8_t*)0x7fff001fee2a = t669;
    *(uint8_t*)0x7fff001fee29 = t670;
    *(uint64_t*)0x7fff001fee28 = v6848;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t671;
    *(uint8_t*)0x7fff001fee26 = t672;
    *(uint8_t*)0x7fff001fee25 = t673;
    *(uint8_t*)0x7fff001fee24 = t674;
    *(uint8_t*)0x7fff001fee23 = t675;
    *(uint8_t*)0x7fff001fee22 = t676;
    *(uint8_t*)0x7fff001fee21 = t677;
    *(uint64_t*)0x7fff001fee20 = v6750;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v6959;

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
    *(uint64_t*)0x7fff001feeb8 = v6782;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t678;
    *(uint8_t*)0x7fff001feec6 = t679;
    *(uint8_t*)0x7fff001feec5 = t680;
    *(uint8_t*)0x7fff001feec4 = t681;
    *(uint8_t*)0x7fff001feec3 = t682;
    *(uint8_t*)0x7fff001feec2 = t683;
    *(uint8_t*)0x7fff001feec1 = t684;
    *(uint64_t*)0x7fff001feec0 = v6732;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6783;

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
    *(uint8_t*)0x7fff001feee7 = t685;
    *(uint8_t*)0x7fff001feee6 = t686;
    *(uint8_t*)0x7fff001feee5 = t687;
    *(uint8_t*)0x7fff001feee4 = t688;
    *(uint8_t*)0x7fff001feee3 = t689;
    *(uint8_t*)0x7fff001feee2 = t690;
    *(uint8_t*)0x7fff001feee1 = t691;
    *(uint64_t*)0x7fff001feee0 = v6738;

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
    *(uint8_t*)0x7fff001feeff = t692;
    *(uint8_t*)0x7fff001feefe = t693;
    *(uint8_t*)0x7fff001feefd = t694;
    *(uint8_t*)0x7fff001feefc = t695;
    *(uint8_t*)0x7fff001feefb = t696;
    *(uint8_t*)0x7fff001feefa = t697;
    *(uint8_t*)0x7fff001feef9 = t698;
    *(uint64_t*)0x7fff001feef8 = v6742;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t699;
    *(uint8_t*)0x7fff001fee36 = t700;
    *(uint8_t*)0x7fff001fee35 = t701;
    *(uint8_t*)0x7fff001fee34 = t702;
    *(uint8_t*)0x7fff001fee33 = t703;
    *(uint8_t*)0x7fff001fee32 = t704;
    *(uint8_t*)0x7fff001fee31 = t705;
    *(uint64_t*)0x7fff001fee30 = v6975;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7123;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t706;
    *(uint8_t*)0x7fff001fef0e = t707;
    *(uint8_t*)0x7fff001fef0d = t708;
    *(uint8_t*)0x7fff001fef0c = t709;
    *(uint8_t*)0x7fff001fef0b = t710;
    *(uint8_t*)0x7fff001fef0a = t711;
    *(uint8_t*)0x7fff001fef09 = t712;
    *(uint64_t*)0x7fff001fef08 = v6744;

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
    *(uint8_t*)0x7fff001fef37 = t713;
    *(uint8_t*)0x7fff001fef36 = t714;
    *(uint8_t*)0x7fff001fef35 = t715;
    *(uint8_t*)0x7fff001fef34 = t716;
    *(uint8_t*)0x7fff001fef33 = t717;
    *(uint8_t*)0x7fff001fef32 = t718;
    *(uint8_t*)0x7fff001fef31 = t719;
    *(uint64_t*)0x7fff001fef30 = v6972;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6752;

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
    *(uint8_t*)0x7fff001fef67 = t720;
    *(uint8_t*)0x7fff001fef66 = t721;
    *(uint8_t*)0x7fff001fef65 = t722;
    *(uint8_t*)0x7fff001fef64 = t723;
    *(uint8_t*)0x7fff001fef63 = t724;
    *(uint8_t*)0x7fff001fef62 = t725;
    *(uint8_t*)0x7fff001fef61 = t726;
    *(uint64_t*)0x7fff001fef60 = v6758;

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
    *(uint8_t*)0x7fff001fef7f = t727;
    *(uint8_t*)0x7fff001fef7e = t728;
    *(uint8_t*)0x7fff001fef7d = t729;
    *(uint8_t*)0x7fff001fef7c = t730;
    *(uint8_t*)0x7fff001fef7b = t731;
    *(uint8_t*)0x7fff001fef7a = t732;
    *(uint8_t*)0x7fff001fef79 = t733;
    *(uint64_t*)0x7fff001fef78 = v6762;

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
    *(uint8_t*)0x7fff001fefb7 = t734;
    *(uint8_t*)0x7fff001fefb6 = t735;
    *(uint8_t*)0x7fff001fefb5 = t736;
    *(uint8_t*)0x7fff001fefb4 = t737;
    *(uint8_t*)0x7fff001fefb3 = t738;
    *(uint8_t*)0x7fff001fefb2 = t739;
    *(uint8_t*)0x7fff001fefb1 = t740;
    *(uint64_t*)0x7fff001fefb0 = v7136;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t741;
    *(uint8_t*)0x7fff001fefbe = t742;
    *(uint8_t*)0x7fff001fefbd = t743;
    *(uint8_t*)0x7fff001fefbc = t744;
    *(uint8_t*)0x7fff001fefbb = t745;
    *(uint8_t*)0x7fff001fefba = t746;
    *(uint8_t*)0x7fff001fefb9 = t747;
    *(uint64_t*)0x7fff001fefb8 = v6772;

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
    *(uint8_t*)0x7fff001fefd7 = 0xff;
    *(uint8_t*)0x7fff001fefd6 = 0xff;
    *(uint8_t*)0x7fff001fefd5 = 0xff;
    *(uint8_t*)0x7fff001fefd4 = 0xff;
    *(uint8_t*)0x7fff001fefd3 = 0xff;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xff;
    *(uint64_t*)0x7fff001fefd0 = v6776;

    // 0x1803cfbea: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7402;

    // 0x180887981: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7435;

    // 0x180887992: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7456;

    // 0x180babcdd: push rbp
    *(uint8_t*)0x7fff001fee37 = t741;
    *(uint8_t*)0x7fff001fee36 = t742;
    *(uint8_t*)0x7fff001fee35 = t743;
    *(uint8_t*)0x7fff001fee34 = t744;
    *(uint8_t*)0x7fff001fee33 = t745;
    *(uint8_t*)0x7fff001fee32 = t746;
    *(uint8_t*)0x7fff001fee31 = t747;
    *(uint64_t*)0x7fff001fee30 = v6772;

    // 0x180babd9b: mov qword ptr [rsp], r8
    *(uint8_t*)0x7fff001fedb7 = t748;
    *(uint8_t*)0x7fff001fedb6 = t749;
    *(uint8_t*)0x7fff001fedb5 = t750;
    *(uint8_t*)0x7fff001fedb4 = t751;
    *(uint8_t*)0x7fff001fedb3 = t752;
    *(uint8_t*)0x7fff001fedb2 = t753;
    *(uint8_t*)0x7fff001fedb1 = t754;
    *(uint64_t*)0x7fff001fedb0 = v7515;

    // 0x180babe18: cmp r10, rcx
    *(bytes<0>*)<sym> = t755;

    // 0x180babe23: and ecx, esi
    *(bytes<0>*)<sym> = t756;

    // 0x180babe25: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fedbf = t757;
    *(uint8_t*)0x7fff001fedbe = t758;
    *(uint8_t*)0x7fff001fedbd = t759;
    *(uint8_t*)0x7fff001fedbc = t760;
    *(uint8_t*)0x7fff001fedbb = t761;
    *(uint8_t*)0x7fff001fedba = t762;
    *(uint8_t*)0x7fff001fedb9 = t763;
    *(uint64_t*)0x7fff001fedb8 = v7872;

    // 0x180babe3a: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0x1e524ae951caba82;

    // 0x180babe4f: mov qword ptr [rsp + 0x38], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7917;

    // 0x180babf56: cmp r14, rcx
    *(bytes<0>*)<sym> = t764;

    // 0x180babf78: mov qword ptr [rsp + 0x58], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v7398;

    // 0x180babf87: movzx ecx, bl
    *(bytes<0>*)<sym> = t765;
    *(bytes<0>*)<sym> = t766;

    // 0x180babf8a: and r11d, ecx
    *(bytes<0>*)<sym> = t767;

    // 0x180babf8d: mov qword ptr [rsp + 0x20], r11
    *(uint8_t*)0x7fff001fedd7 = t768;
    *(uint8_t*)0x7fff001fedd6 = t769;
    *(uint8_t*)0x7fff001fedd5 = t770;
    *(uint8_t*)0x7fff001fedd4 = t771;
    *(uint8_t*)0x7fff001fedd3 = t772;
    *(uint8_t*)0x7fff001fedd2 = t773;
    *(uint8_t*)0x7fff001fedd1 = t774;
    *(uint64_t*)0x7fff001fedd0 = v8287;

    // 0x180babf9c: mov qword ptr [rsp + 0x78], r10
    *(uint8_t*)0x7fff001fee2f = t775;
    *(uint8_t*)0x7fff001fee2e = t776;
    *(uint8_t*)0x7fff001fee2d = t777;
    *(uint8_t*)0x7fff001fee2c = t778;
    *(uint8_t*)0x7fff001fee2b = t779;
    *(uint8_t*)0x7fff001fee2a = t780;
    *(uint8_t*)0x7fff001fee29 = t781;
    *(uint64_t*)0x7fff001fee28 = v8316;

    // 0x180babfc5: cmp rbp, rax
    *(bytes<0>*)<sym> = 0xda06bf3074f9df8c;

    // 0x180bac066: mov qword ptr [rsp + 0x30], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8560;

    // 0x180bac0a3: mov qword ptr [rsp + 0x68], r8
    *(uint8_t*)0x7fff001fee1f = t782;
    *(uint8_t*)0x7fff001fee1e = t783;
    *(uint8_t*)0x7fff001fee1d = t784;
    *(uint8_t*)0x7fff001fee1c = t785;
    *(uint8_t*)0x7fff001fee1b = t786;
    *(uint8_t*)0x7fff001fee1a = t787;
    *(uint8_t*)0x7fff001fee19 = t788;
    *(uint64_t*)0x7fff001fee18 = v8185;

    // 0x180bac0d6: cmp r10, rcx
    *(bytes<0>*)<sym> = t789;

    // 0x180bac0e9: mov qword ptr [rsp + 0x28], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8708;

    // 0x180bac11a: mov qword ptr [rsp + 0x70], r10
    *(uint8_t*)0x7fff001fee27 = t790;
    *(uint8_t*)0x7fff001fee26 = t791;
    *(uint8_t*)0x7fff001fee25 = t792;
    *(uint8_t*)0x7fff001fee24 = t793;
    *(uint8_t*)0x7fff001fee23 = t794;
    *(uint8_t*)0x7fff001fee22 = t795;
    *(uint8_t*)0x7fff001fee21 = t796;
    *(uint64_t*)0x7fff001fee20 = v8777;

    // 0x180bac146: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0x67e6298066687079;

    // 0x180bac159: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0x67e629806668707a;

    // 0x180bac266: mov qword ptr [rsp + 0x48], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9152;

    // 0x180bac2a9: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fee07 = t797;
    *(uint8_t*)0x7fff001fee06 = t798;
    *(uint8_t*)0x7fff001fee05 = t799;
    *(uint8_t*)0x7fff001fee04 = t800;
    *(uint8_t*)0x7fff001fee03 = t801;
    *(uint8_t*)0x7fff001fee02 = t802;
    *(uint8_t*)0x7fff001fee01 = t803;
    *(uint64_t*)0x7fff001fee00 = v9243;

    // 0x180bac2d2: mov qword ptr [rsp + 0x60], rcx
    *(uint8_t*)0x7fff001fee17 = 0x37;
    *(uint8_t*)0x7fff001fee16 = 0xa6;
    *(uint8_t*)0x7fff001fee15 = 0x14;
    *(uint8_t*)0x7fff001fee14 = 0x2e;
    *(uint8_t*)0x7fff001fee13 = 0xe1;
    *(uint8_t*)0x7fff001fee12 = 0xee;
    *(uint8_t*)0x7fff001fee11 = 0x55;
    *(uint64_t*)0x7fff001fee10 = v9307;

    // 0x180bac2ea: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9185;

    // 0x180bac2f6: mov qword ptr [rsp + 0x18], rcx
    *(uint8_t*)0x7fff001fedcf = t804;
    *(uint8_t*)0x7fff001fedce = t805;
    *(uint8_t*)0x7fff001fedcd = t806;
    *(uint8_t*)0x7fff001fedcc = t807;
    *(uint8_t*)0x7fff001fedcb = t808;
    *(uint8_t*)0x7fff001fedca = t809;
    *(uint8_t*)0x7fff001fedc9 = t810;
    *(uint64_t*)0x7fff001fedc8 = v9361;

    // 0x180bac322: mov qword ptr [rsp + 0x10], r15
    *(uint8_t*)0x7fff001fedc7 = 0x4c;
    *(uint8_t*)0x7fff001fedc6 = 0xc8;
    *(uint8_t*)0x7fff001fedc5 = 0x33;
    *(uint8_t*)0x7fff001fedc4 = 0xc7;
    *(uint8_t*)0x7fff001fedc3 = 0xf2;
    *(uint8_t*)0x7fff001fedc2 = 0xe6;
    *(uint8_t*)0x7fff001fedc1 = 0xdd;
    *(uint64_t*)0x7fff001fedc0 = v8829;

    // 0x180bac3e1: and edi, 0x296c876
    *(bytes<0>*)<sym> = t811;

    // 0x180bac3e9: cmp rbp, r13
    *(bytes<0>*)<sym> = t812;

    // 0x180bac3ef: or eax, edi
    *(bytes<0>*)<sym> = t813;

    // 0x180bac3f1: cmp r13, rbx
    *(bytes<0>*)<sym> = t814;

    // 0x180bac3fb: mov qword ptr [rsp], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x7f;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xb6;
    *(uint64_t*)0x7fff001fedb0 = v9676;

    // 0x180bac406: mov r10d, dword ptr [rdi + 0x170]
    *(bytes<0>*)<sym> = t815;

    // 0x180bac412: mov qword ptr [rdi], rbx
    *(uint8_t*)0x7fff001fee47 = t816;
    *(uint8_t*)0x7fff001fee46 = t817;
    *(uint8_t*)0x7fff001fee45 = t818;
    *(uint8_t*)0x7fff001fee44 = t819;
    *(uint8_t*)0x7fff001fee43 = t820;
    *(uint8_t*)0x7fff001fee42 = t821;
    *(uint8_t*)0x7fff001fee41 = t822;
    *(uint64_t*)0x7fff001fee40 = v9694;

    // 0x180bac415: mov qword ptr [rdi + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t823;
    *(uint8_t*)0x7fff001fee7e = t824;
    *(uint8_t*)0x7fff001fee7d = t825;
    *(uint8_t*)0x7fff001fee7c = t826;
    *(uint8_t*)0x7fff001fee7b = t827;
    *(uint8_t*)0x7fff001fee7a = t828;
    *(uint8_t*)0x7fff001fee79 = t829;
    *(uint64_t*)0x7fff001fee78 = v9463;

    // 0x180bac419: adc esi, 0
    *(bytes<0>*)<sym> = t830;

    // 0x180bac41c: sub esi, eax
    *(bytes<0>*)<sym> = t831;

    // 0x180bac41e: add esi, 0x14b643b
    *(bytes<0>*)<sym> = t832;

    // 0x180bac458: mov qword ptr [rdi + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t833;
    *(uint8_t*)0x7fff001feebe = t834;
    *(uint8_t*)0x7fff001feebd = t835;
    *(uint8_t*)0x7fff001feebc = t836;
    *(uint8_t*)0x7fff001feebb = t837;
    *(uint8_t*)0x7fff001feeba = t838;
    *(uint8_t*)0x7fff001feeb9 = t839;
    *(uint64_t*)0x7fff001feeb8 = v9836;

    // 0x180bac4f7: mov qword ptr [rbp + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t840;
    *(uint8_t*)0x7fff001feec6 = t841;
    *(uint8_t*)0x7fff001feec5 = t842;
    *(uint8_t*)0x7fff001feec4 = t843;
    *(uint8_t*)0x7fff001feec3 = t844;
    *(uint8_t*)0x7fff001feec2 = t845;
    *(uint8_t*)0x7fff001feec1 = t846;
    *(uint64_t*)0x7fff001feec0 = v10042;

    // 0x180bac59c: mov qword ptr [rbp + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t847;
    *(uint8_t*)0x7fff001fef36 = t848;
    *(uint8_t*)0x7fff001fef35 = t849;
    *(uint8_t*)0x7fff001fef34 = t850;
    *(uint8_t*)0x7fff001fef33 = t851;
    *(uint8_t*)0x7fff001fef32 = t852;
    *(uint8_t*)0x7fff001fef31 = t853;
    *(uint64_t*)0x7fff001fef30 = v10233;

    // 0x180bac61c: mov qword ptr [rbp + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t854;
    *(uint8_t*)0x7fff001fefde = t855;
    *(uint8_t*)0x7fff001fefdd = t856;
    *(uint8_t*)0x7fff001fefdc = t857;
    *(uint8_t*)0x7fff001fefdb = t858;
    *(uint8_t*)0x7fff001fefda = t859;
    *(uint8_t*)0x7fff001fefd9 = t860;
    *(uint64_t*)0x7fff001fefd8 = v10371;

    // 0x180bac685: mov qword ptr [rbp + 0x1a0], r8
    *(uint8_t*)0x7fff001fefe7 = t861;
    *(uint8_t*)0x7fff001fefe6 = t862;
    *(uint8_t*)0x7fff001fefe5 = t863;
    *(uint8_t*)0x7fff001fefe4 = t864;
    *(uint8_t*)0x7fff001fefe3 = t865;
    *(uint8_t*)0x7fff001fefe2 = t866;
    *(uint8_t*)0x7fff001fefe1 = t867;
    *(uint64_t*)0x7fff001fefe0 = v10486;
```
