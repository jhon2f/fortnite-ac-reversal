# Devirtualized pseudocode — chain driver_140489030

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140489030` |
| seed | `0xe34b8ee8ff9978d0` |
| insns_emulated | `1633` |
| expected_insns | `1572` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140396692` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1420 |
| raw mem_writes | 1937 |
| stmts after lifting | 3357 |
| constant-only writes before fold | 1540 |
| constant-only writes after fold  | 1540 |
| byte-stores coalesced | 197 |
| stmts killed by DCE | 1096 |
| CSE duplicate RHS avoided | 13 |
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
   rsp = 0x7fff001ff070
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2813 - v2805)
    t2 = (v2889 - v2805)
    t3 = (v2912 + v2891)
    t4 = (v2935 + v2927)
    t5 = (v2954 - v2947)
    t6 = (v2964 + v2956)
    t7 = (v3625 & v3724)
    t8 = (v3614 >> 0x26)
    t9 = zext<?>(v3773)
   t10 = (v3627 & v3724)
   t11 = (v3797 << 0x26)
   t12 = (v3805 | v3782)
   t13 = (v3877 ^ v3873)
   t14 = (v3879 * v3873)
   t15 = (v3890 >> 0x3c)
   t16 = (v3899 >> 0x20)
   t17 = (v3901 >> (zext<64>(extract<7:0>(v3892)) & 0x3f))
   t18 = (v3917 ^ v3915)
   t19 = (v3919 * v3915)
   t20 = (v3930 >> 0x3c)
   t21 = (v3939 >> 0x20)
   t22 = (v3941 >> (zext<64>(extract<7:0>(v3932)) & 0x3f))
   t23 = (v3908 ^ v3886)
   t24 = (v3955 * v3873)
   t25 = (v3948 ^ v3926)
   t26 = (v3966 * v3915)
   t27 = (v3962 ^ v3973)
   t28 = (v3984 + v3977)
   t29 = (v3996 ^ v3994)
   t30 = (v3998 * v3994)
   t31 = (v4009 >> 0x3c)
   t32 = (v4018 >> 0x20)
   t33 = (v4020 >> (zext<64>(extract<7:0>(v4011)) & 0x3f))
   t34 = (v4027 ^ v4005)
   t35 = (v4034 * v3994)
   t36 = (v4041 ^ v3973)
   t37 = (v4052 ^ v4045)
   t38 = (v4063 ^ v4061)
   t39 = (v4065 * v4061)
   t40 = (v4076 >> 0x3c)
   t41 = (v4085 >> 0x20)
   t42 = (v4087 >> (zext<64>(extract<7:0>(v4078)) & 0x3f))
   t43 = (v4094 ^ v4072)
   t44 = (v4101 * v4061)
   t45 = (v4108 ^ v3973)
   t46 = (v4119 ^ v4112)
   t47 = (v4121 | v4054)
   t48 = concat(0x0, ((v4144 == 1) ? 0x1 : 0x0))
   t49 = (v3875 ^ v4148)
   t50 = (v4150 * v4148)
   t51 = (v4161 >> 0x3c)
   t52 = (v4170 >> 0x20)
   t53 = (v4172 >> (zext<64>(extract<7:0>(v4163)) & 0x3f))
   t54 = (v4179 ^ v4157)
   t55 = (v4216 * v4148)
   t56 = (v4223 ^ v3973)
   t57 = concat(0x0, ((v4242 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v4248)
   t59 = (v4249 * v3986)
   t60 = (v4266 ^ v4262)
   t61 = (v4268 * v4262)
   t62 = (v4279 >> 0x3c)
   t63 = (v4288 >> 0x20)
   t64 = (v4290 >> (zext<64>(extract<7:0>(v4281)) & 0x3f))
   t65 = (v4297 ^ v4275)
   t66 = (v4313 ^ v4311)
   t67 = (v4317 * v4311)
   t68 = (v4328 >> 0x3c)
   t69 = (v4337 >> 0x20)
   t70 = (v4339 >> (zext<64>(extract<7:0>(v4330)) & 0x3f))
   t71 = (v4304 * v4262)
   t72 = (v4346 ^ v4324)
   t73 = (v4357 * v4311)
   t74 = (v4353 ^ v4364)
   t75 = (v4377 ^ v4375)
   t76 = (v4381 * v4375)
   t77 = (v4392 >> 0x3c)
   t78 = (v4401 >> 0x20)
   t79 = (v4403 >> (zext<64>(extract<7:0>(v4394)) & 0x3f))
   t80 = (v4417 ^ v4368)
   t81 = (v4410 ^ v4388)
   t82 = (v4426 * v4375)
   t83 = (v4433 ^ v4364)
   t84 = (v4444 ^ v4437)
   t85 = (v4477 - v4260)
   t86 = (v4446 | v4419)
   t87 = concat(extract<63:8>(v4502), ((v4507 == 1) ? 0x1 : 0x0))
   t88 = (v4513 ^ v4511)
   t89 = (v4515 * v4511)
   t90 = (v4526 >> 0x3c)
   t91 = (v4535 >> 0x20)
   t92 = (v4537 >> (zext<64>(extract<7:0>(v4528)) & 0x3f))
   t93 = (v4544 ^ v4522)
   t94 = (v4551 * v4511)
   t95 = (v4558 ^ v4364)
   t96 = concat(0x0, ((v4593 == 1) ? 0x1 : 0x0))
   t97 = (v4603 ^ v4601)
   t98 = (v4605 * v4601)
   t99 = (v4616 >> 0x3c)
  t100 = (v4625 >> 0x20)
  t101 = (v4627 >> (zext<64>(extract<7:0>(v4618)) & 0x3f))
  t102 = (v4634 ^ v4612)
  t103 = (v4659 * v4601)
  t104 = (v4666 ^ v4364)
  t105 = (v4696 - v4688)
  t106 = (v4706 + v4698)
  t107 = (v4971 - v4741)
  t108 = (v5157 - v4741)
  t109 = (v5184 ^ v5180)
  t110 = (v5186 * v5180)
  t111 = (v5197 >> 0x3c)
  t112 = (v5206 >> 0x20)
  t113 = (v5208 >> (zext<64>(extract<7:0>(v5199)) & 0x3f))
  t114 = (v5222 + v5172)
  t115 = (v5215 ^ v5193)
  t116 = (v5232 * v5180)
  t117 = (v5245 ^ v5243)
  t118 = (v5247 * v5243)
  t119 = (v5258 >> 0x3c)
  t120 = (v5267 >> 0x20)
  t121 = (v5269 >> (zext<64>(extract<7:0>(v5260)) & 0x3f))
  t122 = (v5276 ^ v5254)
  t123 = (v5283 * v5243)
  t124 = (v5239 ^ v5290)
  t125 = (v5303 ^ v5301)
  t126 = (v5305 * v5301)
  t127 = (v5316 >> 0x3c)
  t128 = (v5325 >> 0x20)
  t129 = (v5327 >> (zext<64>(extract<7:0>(v5318)) & 0x3f))
  t130 = (v5341 ^ v5294)
  t131 = (v5334 ^ v5312)
  t132 = (v5350 * v5301)
  t133 = (v5357 ^ v5290)
  t134 = (v5368 ^ v5361)
  t135 = (v5370 | v5343)
  t136 = (v5386 ^ v5384)
  t137 = (v5388 * v5384)
  t138 = (v5399 >> 0x3c)
  t139 = (v5408 >> 0x20)
  t140 = (v5410 >> (zext<64>(extract<7:0>(v5401)) & 0x3f))
  t141 = (v5417 ^ v5395)
  t142 = (v5424 * v5384)
  t143 = (v5431 ^ v5290)
  t144 = (v5442 ^ v5435)
  t145 = (v5476 - v5468)
  t146 = (v5444 | v5377)
  t147 = concat(0x0, ((v5504 == 1) ? 0x1 : 0x0))
  t148 = (v5510 ^ v5508)
  t149 = (v5512 * v5508)
  t150 = (v5523 >> 0x3c)
  t151 = (v5532 >> 0x20)
  t152 = (v5534 >> (zext<64>(extract<7:0>(v5525)) & 0x3f))
  t153 = (v5541 ^ v5519)
  t154 = (v5555 * v5508)
  t155 = (v5562 ^ v5290)
  t156 = (v5566 - v4741)
  t157 = (v5605 + v5597)
  t158 = (v5468 + v2984)
  t159 = (v5631 + v5623)
  t160 = (v5664 & v5660)
  t161 = (v5666 + v5666)
  t162 = (v5660 + v5662)
  t163 = (v5681 - v5673)
  t164 = (v5699 & v5701)
  t165 = (v5689 & v5701)
  t166 = (v5691 & v5701)
  t167 = zext<?>(v5726)
  t168 = (v5729 - v5182)
  t169 = (v5753 >> 0x26)
  t170 = (v5762 >> 0x25)
  t171 = zext<?>(v5771)
  t172 = concat(0x0, (((~(v5788) & ~(v5792)) == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v5796)
  t174 = zext<?>(v5836)
  t175 = zext<?>(v5845)
  t176 = zext<?>(v5854)
  t177 = (v5855 << 0x26)
  t178 = (v5717 - v5870)
  t179 = (v5872 + v5863)
  t180 = (v5931 + v2891)
  t181 = (v5943 - v5941)
  t182 = (v5965 + v5973)
  t183 = (v6006 - v5724)
  t184 = (v6008 + v3419)
  t185 = (v6016 + v6024)
  t186 = zext<?>(v6057)
  t187 = (v6058 - v5662)
  t188 = (v6221 + v4670)
  t189 = (v6261 + v6253)
  t190 = (v6213 + v4260)
  t191 = (v6447 + v5645)
  t192 = zext<?>(v6563)
  t193 = zext<?>(v6624)
  t194 = zext<?>(v6715)
  t195 = zext<?>(v6776)
  t196 = zext<?>(v6807)
  t197 = zext<?>(v6838)
  t198 = zext<?>(v7019)
  t199 = zext<?>(v7110)
  t200 = zext<?>(v7171)
  t201 = zext<?>(v7262)
  t202 = (v7315 + v7313)
  t203 = (v7336 + v7313)
  t204 = (v7317 + 0x140003dc3)
  t205 = (v7365 + v7357)
  t206 = (v7407 - v7399)
  t207 = concat(0x0, (((~(v7439) & ~(v7443)) == 1) ? 0x1 : 0x0))
  t208 = (v7409 * v7445)
  t209 = concat(0x0, (((~(v7475) & ~(v7479)) == 1) ? 0x1 : 0x0))
  t210 = (v7483 - v7399)
  t211 = (v7504 ^ v7403)
  t212 = (v7506 + v7485)
  t213 = (v7513 - v7447)
  t214 = (v7529 + v7521)
  t215 = (v7539 ^ v7403)
  t216 = (v7548 - v7541)
  t217 = (v7558 + v7550)
  t218 = (v7568 + v7541)
  t219 = (v7560 * v7481)
  t220 = (v7570 + v7591)
  t221 = (v7447 + v7399)
  t222 = (v7531 * v7481)
  t223 = (v7754 ^ v7403)
  t224 = (v7767 - v7756)
  t225 = (v7783 + v7775)
  t226 = (v7785 * v7451)
  t227 = (v7797 ^ v7403)
  t228 = (v7799 - v7756)
  t229 = (v7806 - v7793)
  t230 = (v7822 + v7814)
  t231 = (v7756 + v7401)
  t232 = (v7832 + v7793)
  t233 = (v7824 * v7481)
  t234 = (v7840 + v7848)
  t235 = (v7864 ^ v7403)
  t236 = (v7875 + v7868)
  t237 = (v7885 ^ v7403)
  t238 = (v7918 + v7887)
  t239 = (v7934 - v7405)
  t240 = (v7936 * v7481)
  t241 = (v7959 ^ v7403)
  t242 = (v7970 + v7961)
  t243 = (v7986 + v7978)
  t244 = (v7988 * v7481)
  t245 = (v8011 ^ v7403)
  t246 = (v8031 + v8013)
  t247 = (v8039 + v8041)
  t248 = (v8043 * v7481)
  t249 = zext<?>(v8055)
  t250 = zext<?>(v8058)
  t251 = zext<?>(v8066)
  t252 = (v8082 ^ v7403)
  t253 = (v8084 + v8031)
  t254 = (v8099 + v8091)
  t255 = (v8111 ^ v7403)
  t256 = (v8120 + v8113)
  t257 = (v8141 ^ v7403)
  t258 = (v8143 + v8031)
  t259 = (v8158 + v8150)
  t260 = zext<?>(v8170)
  t261 = zext<?>(v8173)
  t262 = zext<?>(v8181)
  t263 = zext<?>(v8189)
  t264 = zext<?>(v8192)
  t265 = (v8193 << 0x7)
  t266 = (v8200 | v8182)
  t267 = (v8214 & v8216)
  t268 = (v8207 + v8216)
  t269 = (v8225 - v8218)
  t270 = (v7862 >> 0x26)
  t271 = zext<?>(v8257)
  t272 = (v8265 >> 0x1f)
  t273 = zext<?>(v8274)
  t274 = zext<?>(v8282)
  t275 = zext<?>(v8290)
  t276 = (v8109 * v7481)
  t277 = (v8160 * v7481)
  t278 = (v8227 & v8330)
  t279 = (v8216 >> 0x26)
  t280 = zext<?>(v8354)
  t281 = zext<?>(v8365)
  t282 = zext<?>(v8381)
  t283 = (v8229 & v8330)
  t284 = zext<?>(v8405)
  t285 = (v8406 << 0x26)
  t286 = (v8414 | v8390)
  t287 = (v8428 ^ v7866)
  t288 = (v8430 + v8031)
  t289 = (v8445 + v8437)
  t290 = (v8455 ^ v7866)
  t291 = (v8466 + v8457)
  t292 = (v8486 ^ v8482)
  t293 = (v8488 * v8482)
  t294 = (v8499 >> 0x3c)
  t295 = (v8508 >> 0x20)
  t296 = (v8510 >> (zext<64>(extract<7:0>(v8501)) & 0x3f))
  t297 = (v8526 ^ v8524)
  t298 = (v8528 * v8524)
  t299 = (v8539 >> 0x3c)
  t300 = (v8548 >> 0x20)
  t301 = (v8550 >> (zext<64>(extract<7:0>(v8541)) & 0x3f))
  t302 = (v8517 ^ v8495)
  t303 = (v8564 * v8482)
  t304 = (v8557 ^ v8535)
  t305 = (v8575 * v8524)
  t306 = (v8571 ^ v8582)
  t307 = (v8593 + v8586)
  t308 = (v8605 ^ v8603)
  t309 = (v8607 * v8603)
  t310 = (v8618 >> 0x3c)
  t311 = (v8627 >> 0x20)
  t312 = (v8629 >> (zext<64>(extract<7:0>(v8620)) & 0x3f))
  t313 = (v8636 ^ v8614)
  t314 = (v8643 * v8603)
  t315 = (v8650 ^ v8582)
  t316 = (v8661 ^ v8654)
  t317 = (v8672 ^ v8670)
  t318 = (v8674 * v8670)
  t319 = (v8685 >> 0x3c)
  t320 = (v8694 >> 0x20)
  t321 = (v8696 >> (zext<64>(extract<7:0>(v8687)) & 0x3f))
  t322 = (v8703 ^ v8681)
  t323 = (v8710 * v8670)
  t324 = (v8717 ^ v8582)
  t325 = (v8728 ^ v8721)
  t326 = (v8447 * v8317)
  t327 = (v8730 | v8663)
  t328 = concat(0x0, ((v8753 == 1) ? 0x1 : 0x0))
  t329 = (v8484 ^ v8757)
  t330 = (v8759 * v8757)
  t331 = (v8770 >> 0x3c)
  t332 = (v8779 >> 0x20)
  t333 = (v8781 >> (zext<64>(extract<7:0>(v8772)) & 0x3f))
  t334 = (v8788 ^ v8766)
  t335 = (v8825 * v8757)
  t336 = (v8832 ^ v8582)
  t337 = concat(0x0, ((v8851 == 1) ? 0x1 : 0x0))
  t338 = zext<?>(v8857)
  t339 = (v8858 * v8595)
  t340 = (v8875 ^ v8871)
  t341 = (v8877 * v8871)
  t342 = (v8888 >> 0x3c)
  t343 = (v8897 >> 0x20)
  t344 = (v8899 >> (zext<64>(extract<7:0>(v8890)) & 0x3f))
  t345 = (v8906 ^ v8884)
  t346 = (v8922 ^ v8920)
  t347 = (v8926 * v8920)
  t348 = (v8937 >> 0x3c)
  t349 = (v8946 >> 0x20)
  t350 = (v8948 >> (zext<64>(extract<7:0>(v8939)) & 0x3f))
  t351 = (v8913 * v8871)
  t352 = (v8955 ^ v8933)
  t353 = (v8966 * v8920)
  t354 = (v8962 ^ v8973)
  t355 = (v8986 ^ v8984)
  t356 = (v8990 * v8984)
  t357 = (v9001 >> 0x3c)
  t358 = (v9010 >> 0x20)
  t359 = (v9012 >> (zext<64>(extract<7:0>(v9003)) & 0x3f))
  t360 = (v9026 ^ v8977)
  t361 = (v9019 ^ v8997)
  t362 = (v9035 * v8984)
  t363 = (v9042 ^ v8973)
  t364 = (v9053 ^ v9046)
  t365 = zext<?>(v9064)
  t366 = zext<?>(v9069)
  t367 = (v9088 - v8869)
  t368 = (v9090 * v9070)
  t369 = (v9055 | v9028)
  t370 = concat(extract<63:8>(v9113), ((v9118 == 1) ? 0x1 : 0x0))
  t371 = (v9124 ^ v9122)
  t372 = (v9126 * v9122)
  t373 = (v9137 >> 0x3c)
  t374 = (v9146 >> 0x20)
  t375 = (v9148 >> (zext<64>(extract<7:0>(v9139)) & 0x3f))
  t376 = (v9155 ^ v9133)
  t377 = (v9162 * v9122)
  t378 = concat(0x0, ((((~(v7439) & ~(v7443)) == 1) ? 0x1 : 0x0) & ((v9118 == 1) ? 0x1 : 0x0)))
  t379 = (v9169 ^ v8973)
  t380 = concat(0x0, ((v9204 == 1) ? 0x1 : 0x0))
  t381 = zext<?>(v9211)
  t382 = (v9216 ^ v9214)
  t383 = (v9218 * v9214)
  t384 = (v9229 >> 0x3c)
  t385 = (v9238 >> 0x20)
  t386 = (v9240 >> (zext<64>(extract<7:0>(v9231)) & 0x3f))
  t387 = zext<?>(v9254)
  t388 = (v9247 ^ v9225)
  t389 = (v9273 * v9214)
  t390 = (v9280 ^ v8973)
  t391 = (v9109 + v8869)
  t392 = (v9310 - v9302)
  t393 = (v9320 + v9312)
  t394 = (v9322 * v9255)
  t395 = concat(0x0, (((~(v9345) & ~(v9349)) == 1) ? 0x1 : 0x0))
  t396 = (v9330 + v9302)
  t397 = zext<?>(v9550)
  t398 = zext<?>(v9566)
  t399 = zext<?>(v9575)
  t400 = (v9589 - v9355)
  t401 = (v9591 * v9576)
  t402 = (v9775 - v9355)
  t403 = (v9782 - v9599)
  t404 = (v9802 ^ v9798)
  t405 = (v9804 * v9798)
  t406 = (v9815 >> 0x3c)
  t407 = (v9824 >> 0x20)
  t408 = (v9826 >> (zext<64>(extract<7:0>(v9817)) & 0x3f))
  t409 = (v9840 + v9790)
  t410 = (v9833 ^ v9811)
  t411 = (v9850 * v9798)
  t412 = (v9863 ^ v9861)
  t413 = (v9865 * v9861)
  t414 = (v9876 >> 0x3c)
  t415 = (v9885 >> 0x20)
  t416 = (v9887 >> (zext<64>(extract<7:0>(v9878)) & 0x3f))
  t417 = (v9894 ^ v9872)
  t418 = (v9901 * v9861)
  t419 = (v9857 ^ v9908)
  t420 = (v9921 ^ v9919)
  t421 = (v9923 * v9919)
  t422 = (v9934 >> 0x3c)
  t423 = (v9943 >> 0x20)
  t424 = (v9945 >> (zext<64>(extract<7:0>(v9936)) & 0x3f))
  t425 = (v9959 ^ v9912)
  t426 = (v9952 ^ v9930)
  t427 = (v9968 * v9919)
  t428 = (v9975 ^ v9908)
  t429 = (v9986 ^ v9979)
  t430 = (v9988 | v9961)
  t431 = (v10004 ^ v10002)
  t432 = (v10006 * v10002)
  t433 = (v10017 >> 0x3c)
  t434 = (v10026 >> 0x20)
  t435 = (v10028 >> (zext<64>(extract<7:0>(v10019)) & 0x3f))
  t436 = (v10035 ^ v10013)
  t437 = (v10042 * v10002)
  t438 = (v10049 ^ v9908)
  t439 = (v10060 ^ v10053)
  t440 = zext<?>(v10075)
  t441 = concat(extract<63:8>(v10076), ((((~(v7475) & ~(v7479)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9553)))
  t442 = (v10085 + v9355)
  t443 = (v10095 - v10087)
  t444 = zext<?>(v10106)
  t445 = (v10097 * v10107)
  t446 = (v10062 | v9995)
  t447 = concat(0x0, ((v10125 == 1) ? 0x1 : 0x0))
  t448 = (v10131 ^ v10129)
  t449 = (v10133 * v10129)
  t450 = (v10144 >> 0x3c)
  t451 = (v10153 >> 0x20)
  t452 = (v10155 >> (zext<64>(extract<7:0>(v10146)) & 0x3f))
  t453 = zext<?>(v10169)
  t454 = (v10162 ^ v10140)
  t455 = (v10177 * v10129)
  t456 = (v10184 ^ v9908)
  t457 = (v10188 - v9355)
  t458 = (v10195 - v9599)
  t459 = (v10211 - v10109)
  t460 = (v10227 + v10219)
  t461 = (v10087 + v7578)
  t462 = (v10237 + v10109)
  t463 = (v10253 + v10245)
  t464 = (v10229 * v10170)
  t465 = (v10255 + v10263)
  t466 = (v10170 | v10107)
  t467 = (v10286 & v10282)
  t468 = (v10288 + v10288)
  t469 = (v10282 + v10284)
  t470 = (v10303 - v10295)
  t471 = (v10321 & v10323)
  t472 = (v10311 & v10323)
  t473 = (v10313 & v10323)
  t474 = zext<?>(v10348)
  t475 = (v10351 - v9800)
  t476 = (v10353 * v10275)
  t477 = (v10361 + v9800)
  t478 = (v10375 >> 0x26)
  t479 = (v10384 >> 0x25)
  t480 = zext<?>(v10393)
  t481 = concat(0x0, (((~(v10410) & ~(v10414)) == 1) ? 0x1 : 0x0))
  t482 = zext<?>(v10418)
  t483 = zext<?>(v10458)
  t484 = zext<?>(v10467)
  t485 = zext<?>(v10476)
  t486 = (v10477 << 0x26)
  t487 = (v10339 - v10492)
  t488 = (v10494 + v10485)
  t489 = (v10502 * v10275)
  t490 = (v10510 + v10492)
  t491 = (v10553 + v7485)
  t492 = -(v10563)
  t493 = (v10567 * v10535)
  t494 = (v10563 + v10575)
  t495 = (v10555 - v10575)
  t496 = (v10587 + v10595)
  t497 = (v10597 * v10275)
  t498 = (v10605 + v10579)
  t499 = (v10628 - v10346)
  t500 = (v10630 + v8013)
  t501 = (v10638 + v10646)
  t502 = (v10648 * v10275)
  t503 = (v10656 + v10346)
  t504 = zext<?>(v10679)
  t505 = (v10686 * v10275)
  t506 = (v10719 * v10275)
  t507 = (v10680 - v10284)
  t508 = (v10750 * v10275)
  t509 = (v10758 + v10284)
  t510 = (v10781 ^ v10783)
  t511 = (v10785 - v10792)
  t512 = (v10802 + v10794)
  t513 = (v10812 ^ v10783)
  t514 = (v10821 + v10823)
  t515 = (v10833 + v10825)
  t516 = (v10825 - v10814)
  t517 = (v10851 + v10843)
  t518 = (v10843 + v9284)
  t519 = (v10853 * v10869)
  t520 = (v10861 - v10871)
  t521 = (v10883 + v10875)
  t522 = (v10885 * v10893)
  t523 = (v10893 | v10869)
  t524 = (v10804 * v10899)
  t525 = (v10906 + v10792)
  t526 = (v10871 + v10814)
  t527 = (v10937 + v10929)
  t528 = (v10939 + v10895)
  t529 = (v10835 + v8869)
  t530 = (v10985 * v10899)
  t531 = (v10993 * v10899)
  t532 = (v11005 + v11001)
  t533 = (v11007 * v10535)
  t534 = (v11001 - v11015)
  t535 = (v11029 + v11027)
  t536 = (v11031 * v10275)
  t537 = (v10987 + v10823)
  t538 = (v11043 + v11015)
  t539 = (v11051 + v11039)
  t540 = (v11067 + v11059)
  t541 = (v11069 + v10267)
  t542 = extract<63:56>(v2048)
  t543 = extract<55:48>(v2048)
  t544 = extract<47:40>(v2048)
  t545 = extract<39:32>(v2048)
  t546 = extract<31:24>(v2048)
  t547 = extract<23:16>(v2048)
  t548 = extract<15:8>(v2048)
  t549 = extract<63:56>(v2050)
  t550 = extract<55:48>(v2050)
  t551 = extract<47:40>(v2050)
  t552 = extract<39:32>(v2050)
  t553 = extract<31:24>(v2050)
  t554 = extract<23:16>(v2050)
  t555 = extract<15:8>(v2050)
  t556 = extract<63:56>(v2054)
  t557 = extract<55:48>(v2054)
  t558 = extract<47:40>(v2054)
  t559 = extract<39:32>(v2054)
  t560 = extract<31:24>(v2054)
  t561 = extract<23:16>(v2054)
  t562 = extract<15:8>(v2054)
  t563 = extract<63:56>(v2058)
  t564 = extract<55:48>(v2058)
  t565 = extract<47:40>(v2058)
  t566 = extract<39:32>(v2058)
  t567 = extract<31:24>(v2058)
  t568 = extract<23:16>(v2058)
  t569 = extract<15:8>(v2058)
  t570 = extract<63:56>(v2056)
  t571 = extract<55:48>(v2056)
  t572 = extract<47:40>(v2056)
  t573 = extract<39:32>(v2056)
  t574 = extract<31:24>(v2056)
  t575 = extract<23:16>(v2056)
  t576 = extract<15:8>(v2056)
  t577 = extract<63:56>(v2051)
  t578 = extract<55:48>(v2051)
  t579 = extract<47:40>(v2051)
  t580 = extract<39:32>(v2051)
  t581 = extract<31:24>(v2051)
  t582 = extract<23:16>(v2051)
  t583 = extract<15:8>(v2051)
  t584 = extract<63:56>(v2053)
  t585 = extract<55:48>(v2053)
  t586 = extract<47:40>(v2053)
  t587 = extract<39:32>(v2053)
  t588 = extract<31:24>(v2053)
  t589 = extract<23:16>(v2053)
  t590 = extract<15:8>(v2053)
  t591 = extract<63:56>(v2055)
  t592 = extract<55:48>(v2055)
  t593 = extract<47:40>(v2055)
  t594 = extract<39:32>(v2055)
  t595 = extract<31:24>(v2055)
  t596 = extract<23:16>(v2055)
  t597 = extract<15:8>(v2055)
  t598 = extract<63:56>(v2057)
  t599 = extract<55:48>(v2057)
  t600 = extract<47:40>(v2057)
  t601 = extract<39:32>(v2057)
  t602 = extract<31:24>(v2057)
  t603 = extract<23:16>(v2057)
  t604 = extract<15:8>(v2057)
  t605 = extract<63:56>(v2403)
  t606 = extract<55:48>(v2403)
  t607 = extract<47:40>(v2403)
  t608 = extract<39:32>(v2403)
  t609 = extract<31:24>(v2403)
  t610 = extract<23:16>(v2403)
  t611 = extract<15:8>(v2403)
  t612 = extract<63:56>(v2059)
  t613 = extract<55:48>(v2059)
  t614 = extract<47:40>(v2059)
  t615 = extract<39:32>(v2059)
  t616 = extract<31:24>(v2059)
  t617 = extract<23:16>(v2059)
  t618 = extract<15:8>(v2059)
  t619 = extract<63:56>(v2049)
  t620 = extract<55:48>(v2049)
  t621 = extract<47:40>(v2049)
  t622 = extract<39:32>(v2049)
  t623 = extract<31:24>(v2049)
  t624 = extract<23:16>(v2049)
  t625 = extract<15:8>(v2049)
  t626 = extract<63:56>(v2805)
  t627 = extract<55:48>(v2805)
  t628 = extract<47:40>(v2805)
  t629 = extract<39:32>(v2805)
  t630 = extract<31:24>(v2805)
  t631 = extract<23:16>(v2805)
  t632 = extract<15:8>(v2805)
  t633 = extract<63:56>(v2891)
  t634 = extract<55:48>(v2891)
  t635 = extract<47:40>(v2891)
  t636 = extract<39:32>(v2891)
  t637 = extract<31:24>(v2891)
  t638 = extract<23:16>(v2891)
  t639 = extract<15:8>(v2891)
  t640 = extract<63:56>(v3020)
  t641 = extract<55:48>(v3020)
  t642 = extract<47:40>(v3020)
  t643 = extract<39:32>(v3020)
  t644 = extract<31:24>(v3020)
  t645 = extract<23:16>(v3020)
  t646 = extract<15:8>(v3020)
  t647 = extract<63:56>(v3045)
  t648 = extract<55:48>(v3045)
  t649 = extract<47:40>(v3045)
  t650 = extract<39:32>(v3045)
  t651 = extract<31:24>(v3045)
  t652 = extract<23:16>(v3045)
  t653 = extract<15:8>(v3045)
  t654 = extract<63:56>(v3071)
  t655 = extract<55:48>(v3071)
  t656 = extract<47:40>(v3071)
  t657 = extract<39:32>(v3071)
  t658 = extract<31:24>(v3071)
  t659 = extract<23:16>(v3071)
  t660 = extract<15:8>(v3071)
  t661 = extract<63:56>(v3110)
  t662 = extract<55:48>(v3110)
  t663 = extract<47:40>(v3110)
  t664 = extract<39:32>(v3110)
  t665 = extract<31:24>(v3110)
  t666 = extract<23:16>(v3110)
  t667 = extract<15:8>(v3110)
  t668 = extract<63:56>(v3123)
  t669 = extract<55:48>(v3123)
  t670 = extract<47:40>(v3123)
  t671 = extract<39:32>(v3123)
  t672 = extract<31:24>(v3123)
  t673 = extract<23:16>(v3123)
  t674 = extract<15:8>(v3123)
  t675 = (extract<31:0>(v3733) + zext<?>(v3767))
  t676 = extract<63:56>(v3812)
  t677 = extract<55:48>(v3812)
  t678 = extract<47:40>(v3812)
  t679 = extract<39:32>(v3812)
  t680 = extract<31:24>(v3812)
  t681 = extract<23:16>(v3812)
  t682 = extract<15:8>(v3812)
  t683 = (v4227 - v4234)
  t684 = (extract<31:0>(v4246) & extract<31:0>(v4146))
  t685 = extract<63:56>(v4260)
  t686 = extract<55:48>(v4260)
  t687 = extract<47:40>(v4260)
  t688 = extract<39:32>(v4260)
  t689 = extract<31:24>(v4260)
  t690 = extract<23:16>(v4260)
  t691 = extract<15:8>(v4260)
  t692 = (v4571 - v4578)
  t693 = extract<63:56>(v4670)
  t694 = extract<55:48>(v4670)
  t695 = extract<47:40>(v4670)
  t696 = extract<39:32>(v4670)
  t697 = extract<31:24>(v4670)
  t698 = extract<23:16>(v4670)
  t699 = extract<15:8>(v4670)
  t700 = extract<31:0>(v5724)
  t701 = (extract<31:0>(v5764) & 0x134e5a)
  t702 = (v5717 - v5710)
  t703 = (extract<31:0>(v5794) | v5771)
  t704 = (v5710 - v5703)
  t705 = extract<63:56>(v5645)
  t706 = extract<55:48>(v5645)
  t707 = extract<47:40>(v5645)
  t708 = extract<39:32>(v5645)
  t709 = extract<31:24>(v5645)
  t710 = extract<23:16>(v5645)
  t711 = extract<15:8>(v5645)
  t712 = extract<63:56>(v5743)
  t713 = extract<55:48>(v5743)
  t714 = extract<47:40>(v5743)
  t715 = extract<39:32>(v5743)
  t716 = extract<31:24>(v5743)
  t717 = extract<23:16>(v5743)
  t718 = extract<15:8>(v5743)
  t719 = (extract<31:0>(v5755) + zext<?>(v5806))
  t720 = (v5836 - v5796)
  t721 = (v5845 + 0x9a72d)
  t722 = extract<63:56>(v5892)
  t723 = extract<55:48>(v5892)
  t724 = extract<47:40>(v5892)
  t725 = extract<39:32>(v5892)
  t726 = extract<31:24>(v5892)
  t727 = extract<23:16>(v5892)
  t728 = extract<15:8>(v5892)
  t729 = extract<63:56>(v5987)
  t730 = extract<55:48>(v5987)
  t731 = extract<47:40>(v5987)
  t732 = extract<39:32>(v5987)
  t733 = extract<31:24>(v5987)
  t734 = extract<23:16>(v5987)
  t735 = extract<15:8>(v5987)
  t736 = extract<63:56>(v6038)
  t737 = extract<55:48>(v6038)
  t738 = extract<47:40>(v6038)
  t739 = extract<39:32>(v6038)
  t740 = extract<31:24>(v6038)
  t741 = extract<23:16>(v6038)
  t742 = extract<15:8>(v6038)
  t743 = extract<31:0>(v5751)
  t744 = extract<63:56>(v6140)
  t745 = extract<55:48>(v6140)
  t746 = extract<47:40>(v6140)
  t747 = extract<39:32>(v6140)
  t748 = extract<31:24>(v6140)
  t749 = extract<23:16>(v6140)
  t750 = extract<15:8>(v6140)
  t751 = extract<63:56>(v6344)
  t752 = extract<55:48>(v6344)
  t753 = extract<47:40>(v6344)
  t754 = extract<39:32>(v6344)
  t755 = extract<31:24>(v6344)
  t756 = extract<23:16>(v6344)
  t757 = extract<15:8>(v6344)
  t758 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v6149, v6150, v6151, v6152, v6153, v6154, v6155, v6156)
  t759 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t760 = concat(v6118, v6119, v6120, v6121, v6122, v6123, v6124, v6125, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t761 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t762 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v6085, v6086, v6087, v6088, v6089, v6090, v6091, v6092)
  t763 = concat(v6047, v6048, v6049, v6050, v6051, v6052, v6053, v6054, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t764 = concat(v5996, v5997, v5998, v5999, v6000, v6001, v6002, v6003, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t765 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t766 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v5901, v5902, v5903, v5904, v5905, v5906, v5907, v5908)
  t767 = concat(v5826, v5827, v5828, v5829, v5830, v5831, v5832, v5833, v5815, v5816, v5817, v5818, v5819, v5820, v5821, v5822)
  t768 = extract<63:56>(v7317)
  t769 = extract<55:48>(v7317)
  t770 = extract<47:40>(v7317)
  t771 = extract<39:32>(v7317)
  t772 = extract<31:24>(v7317)
  t773 = extract<23:16>(v7317)
  t774 = extract<15:8>(v7317)
  t775 = extract<63:56>(v7338)
  t776 = extract<55:48>(v7338)
  t777 = extract<47:40>(v7338)
  t778 = extract<39:32>(v7338)
  t779 = extract<31:24>(v7338)
  t780 = extract<23:16>(v7338)
  t781 = extract<15:8>(v7338)
  t782 = extract<63:56>(v6473)
  t783 = extract<55:48>(v6473)
  t784 = extract<47:40>(v6473)
  t785 = extract<39:32>(v6473)
  t786 = extract<31:24>(v6473)
  t787 = extract<23:16>(v6473)
  t788 = extract<15:8>(v6473)
  t789 = extract<63:56>(v7399)
  t790 = extract<55:48>(v7399)
  t791 = extract<47:40>(v7399)
  t792 = extract<39:32>(v7399)
  t793 = extract<31:24>(v7399)
  t794 = extract<23:16>(v7399)
  t795 = extract<15:8>(v7399)
  t796 = (v7403 - v7428)
  t797 = (v7403 - v7464)
  t798 = extract<63:56>(v7485)
  t799 = extract<55:48>(v7485)
  t800 = extract<47:40>(v7485)
  t801 = extract<39:32>(v7485)
  t802 = extract<31:24>(v7485)
  t803 = extract<23:16>(v7485)
  t804 = extract<15:8>(v7485)
  t805 = extract<63:56>(v7578)
  t806 = extract<55:48>(v7578)
  t807 = extract<47:40>(v7578)
  t808 = extract<39:32>(v7578)
  t809 = extract<31:24>(v7578)
  t810 = extract<23:16>(v7578)
  t811 = extract<15:8>(v7578)
  t812 = extract<63:56>(v7614)
  t813 = extract<55:48>(v7614)
  t814 = extract<47:40>(v7614)
  t815 = extract<39:32>(v7614)
  t816 = extract<31:24>(v7614)
  t817 = extract<23:16>(v7614)
  t818 = extract<15:8>(v7614)
  t819 = extract<63:56>(v7639)
  t820 = extract<55:48>(v7639)
  t821 = extract<47:40>(v7639)
  t822 = extract<39:32>(v7639)
  t823 = extract<31:24>(v7639)
  t824 = extract<23:16>(v7639)
  t825 = extract<15:8>(v7639)
  t826 = extract<63:56>(v7665)
  t827 = extract<55:48>(v7665)
  t828 = extract<47:40>(v7665)
  t829 = extract<39:32>(v7665)
  t830 = extract<31:24>(v7665)
  t831 = extract<23:16>(v7665)
  t832 = extract<15:8>(v7665)
  t833 = extract<63:56>(v7704)
  t834 = extract<55:48>(v7704)
  t835 = extract<47:40>(v7704)
  t836 = extract<39:32>(v7704)
  t837 = extract<31:24>(v7704)
  t838 = extract<23:16>(v7704)
  t839 = extract<15:8>(v7704)
  t840 = extract<63:56>(v7717)
  t841 = extract<55:48>(v7717)
  t842 = extract<47:40>(v7717)
  t843 = extract<39:32>(v7717)
  t844 = extract<31:24>(v7717)
  t845 = extract<23:16>(v7717)
  t846 = extract<15:8>(v7717)
  t847 = extract<63:56>(v7595)
  t848 = extract<55:48>(v7595)
  t849 = extract<47:40>(v7595)
  t850 = extract<39:32>(v7595)
  t851 = extract<31:24>(v7595)
  t852 = extract<23:16>(v7595)
  t853 = extract<15:8>(v7595)
  t854 = extract<63:56>(v7887)
  t855 = extract<55:48>(v7887)
  t856 = extract<47:40>(v7887)
  t857 = extract<39:32>(v7887)
  t858 = extract<31:24>(v7887)
  t859 = extract<23:16>(v7887)
  t860 = extract<15:8>(v7887)
  t861 = extract<63:56>(v7877)
  t862 = extract<55:48>(v7877)
  t863 = extract<47:40>(v7877)
  t864 = extract<39:32>(v7877)
  t865 = extract<31:24>(v7877)
  t866 = extract<23:16>(v7877)
  t867 = extract<15:8>(v7877)
  t868 = extract<63:56>(v7926)
  t869 = extract<55:48>(v7926)
  t870 = extract<47:40>(v7926)
  t871 = extract<39:32>(v7926)
  t872 = extract<31:24>(v7926)
  t873 = extract<23:16>(v7926)
  t874 = extract<15:8>(v7926)
  t875 = extract<63:56>(v8013)
  t876 = extract<55:48>(v8013)
  t877 = extract<47:40>(v8013)
  t878 = extract<39:32>(v8013)
  t879 = extract<31:24>(v8013)
  t880 = extract<23:16>(v8013)
  t881 = extract<15:8>(v8013)
  t882 = extract<31:0>(v7866)
  t883 = (v8055 ^ 0xaeb702c9)
  t884 = (v8058 + 0x81e66694)
  t885 = extract<31:24>(v8066)
  t886 = extract<23:16>(v8066)
  t887 = extract<15:8>(v8066)
  t888 = extract<63:56>(v8122)
  t889 = extract<55:48>(v8122)
  t890 = extract<47:40>(v8122)
  t891 = extract<39:32>(v8122)
  t892 = extract<31:24>(v8122)
  t893 = extract<23:16>(v8122)
  t894 = extract<15:8>(v8122)
  t895 = extract<31:0>(v7862)
  t896 = (v8170 & 0x7ffff)
  t897 = (v8173 << 0x7)
  t898 = (v8189 & 0x7ff80000)
  t899 = extract<63:56>(v7862)
  t900 = extract<55:48>(v7862)
  t901 = extract<47:40>(v7862)
  t902 = extract<39:32>(v7862)
  t903 = extract<31:24>(v7862)
  t904 = extract<23:16>(v7862)
  t905 = extract<15:8>(v7862)
  t906 = (extract<31:0>(v8250) & 0x7ffff)
  t907 = (extract<31:0>(v8267) & 0x7f)
  t908 = (v8257 << 0x7)
  t909 = (v8282 | v8274)
  t910 = extract<63:56>(v8298)
  t911 = extract<55:48>(v8298)
  t912 = extract<47:40>(v8298)
  t913 = extract<39:32>(v8298)
  t914 = extract<31:24>(v8298)
  t915 = extract<23:16>(v8298)
  t916 = extract<15:8>(v8298)
  t917 = (v8207 - v8182)
  t918 = (v8290 + zext<?>(v8348))
  t919 = (v8354 & extract<31:0>(v8339))
  t920 = (v8332 - v8207)
  t921 = ((v8354 + extract<31:0>(v8339)) + zext<?>(v8375))
  t922 = (v8332 - v8390)
  t923 = (v8381 - (v8365 + zext<?>(v8399)))
  t924 = extract<63:56>(v8797)
  t925 = extract<55:48>(v8797)
  t926 = extract<47:40>(v8797)
  t927 = extract<39:32>(v8797)
  t928 = extract<31:24>(v8797)
  t929 = extract<23:16>(v8797)
  t930 = extract<15:8>(v8797)
  t931 = extract<63:56>(v8421)
  t932 = extract<55:48>(v8421)
  t933 = extract<47:40>(v8421)
  t934 = extract<39:32>(v8421)
  t935 = extract<31:24>(v8421)
  t936 = extract<23:16>(v8421)
  t937 = extract<15:8>(v8421)
  t938 = (v8836 - v8843)
  t939 = (extract<31:0>(v8855) & extract<31:0>(v8755))
  t940 = extract<31:0>(v9062)
  t941 = (v9064 & extract<31:0>(v9067))
  t942 = extract<63:56>(v9070)
  t943 = extract<55:48>(v9070)
  t944 = extract<47:40>(v9070)
  t945 = extract<39:32>(v9070)
  t946 = extract<31:24>(v9069)
  t947 = extract<23:16>(v9069)
  t948 = extract<15:8>(v9069)
  t949 = extract<63:56>(v8869)
  t950 = extract<55:48>(v8869)
  t951 = extract<47:40>(v8869)
  t952 = extract<39:32>(v8869)
  t953 = extract<31:24>(v8869)
  t954 = extract<23:16>(v8869)
  t955 = extract<15:8>(v8869)
  t956 = (v9182 - v9189)
  t957 = ((((~(v7439) & ~(v7443)) == 1) ? 0x1 : 0x0) & ((v9118 == 1) ? 0x1 : 0x0))
  t958 = zext<?>(v9210)
  t959 = (extract<31:0>(v9208) & v9211)
  t960 = extract<63:56>(v9255)
  t961 = extract<55:48>(v9255)
  t962 = extract<47:40>(v9255)
  t963 = extract<39:32>(v9255)
  t964 = extract<31:24>(v9254)
  t965 = extract<23:16>(v9254)
  t966 = extract<15:8>(v9254)
  t967 = extract<63:56>(v9284)
  t968 = extract<55:48>(v9284)
  t969 = extract<47:40>(v9284)
  t970 = extract<39:32>(v9284)
  t971 = extract<31:24>(v9284)
  t972 = extract<23:16>(v9284)
  t973 = extract<15:8>(v9284)
  t974 = (v9062 - v9334)
  t975 = extract<31:0>(v9351)
  t976 = extract<63:56>(v9351)
  t977 = extract<55:48>(v9351)
  t978 = extract<47:40>(v9351)
  t979 = extract<39:32>(v9351)
  t980 = extract<31:24>(v9351)
  t981 = extract<23:16>(v9351)
  t982 = extract<15:8>(v9351)
  t983 = (v9550 & extract<31:0>(v9353))
  t984 = extract<7:0>(v9566)
  t985 = zext<?>(v9574)
  t986 = extract<63:56>(v9576)
  t987 = extract<55:48>(v9576)
  t988 = extract<47:40>(v9576)
  t989 = extract<39:32>(v9576)
  t990 = extract<31:24>(v9575)
  t991 = extract<23:16>(v9575)
  t992 = extract<15:8>(v9575)
  t993 = extract<63:56>(v8474)
  t994 = extract<55:48>(v8474)
  t995 = extract<47:40>(v8474)
  t996 = extract<39:32>(v8474)
  t997 = extract<31:24>(v8474)
  t998 = extract<23:16>(v8474)
  t999 = extract<15:8>(v8474)
  t1000 = extract<31:0>(v10073)
  t1001 = ((((~(v7475) & ~(v7479)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9553))
  t1002 = zext<?>(v10105)
  t1003 = (extract<31:0>(v10127) & extract<31:0>(v10073))
  t1004 = extract<31:0>(v10346)
  t1005 = (extract<31:0>(v10386) & 0x134e5a)
  t1006 = (v10339 - v10332)
  t1007 = (extract<31:0>(v10416) | v10393)
  t1008 = (v10332 - v10325)
  t1009 = extract<63:56>(v10267)
  t1010 = extract<55:48>(v10267)
  t1011 = extract<47:40>(v10267)
  t1012 = extract<39:32>(v10267)
  t1013 = extract<31:24>(v10267)
  t1014 = extract<23:16>(v10267)
  t1015 = extract<15:8>(v10267)
  t1016 = extract<63:56>(v10365)
  t1017 = extract<55:48>(v10365)
  t1018 = extract<47:40>(v10365)
  t1019 = extract<39:32>(v10365)
  t1020 = extract<31:24>(v10365)
  t1021 = extract<23:16>(v10365)
  t1022 = extract<15:8>(v10365)
  t1023 = (extract<31:0>(v10377) + zext<?>(v10428))
  t1024 = (v10458 - v10418)
  t1025 = (v10467 + 0x9a72d)
  t1026 = extract<63:56>(v10514)
  t1027 = extract<55:48>(v10514)
  t1028 = extract<47:40>(v10514)
  t1029 = extract<39:32>(v10514)
  t1030 = extract<31:24>(v10514)
  t1031 = extract<23:16>(v10514)
  t1032 = extract<15:8>(v10514)
  t1033 = extract<63:56>(v10535)
  t1034 = extract<55:48>(v10535)
  t1035 = extract<47:40>(v10535)
  t1036 = extract<39:32>(v10535)
  t1037 = extract<63:56>(v10609)
  t1038 = extract<55:48>(v10609)
  t1039 = extract<47:40>(v10609)
  t1040 = extract<39:32>(v10609)
  t1041 = extract<31:24>(v10609)
  t1042 = extract<23:16>(v10609)
  t1043 = extract<15:8>(v10609)
  t1044 = extract<63:56>(v10660)
  t1045 = extract<55:48>(v10660)
  t1046 = extract<47:40>(v10660)
  t1047 = extract<39:32>(v10660)
  t1048 = extract<31:24>(v10660)
  t1049 = extract<23:16>(v10660)
  t1050 = extract<15:8>(v10660)
  t1051 = extract<31:0>(v10373)
  t1052 = extract<63:56>(v10698)
  t1053 = extract<55:48>(v10698)
  t1054 = extract<47:40>(v10698)
  t1055 = extract<39:32>(v10698)
  t1056 = extract<31:24>(v10698)
  t1057 = extract<23:16>(v10698)
  t1058 = extract<15:8>(v10698)
  t1059 = extract<63:56>(v10731)
  t1060 = extract<55:48>(v10731)
  t1061 = extract<47:40>(v10731)
  t1062 = extract<39:32>(v10731)
  t1063 = extract<31:24>(v10731)
  t1064 = extract<23:16>(v10731)
  t1065 = extract<15:8>(v10731)
  t1066 = extract<63:56>(v10762)
  t1067 = extract<55:48>(v10762)
  t1068 = extract<47:40>(v10762)
  t1069 = extract<39:32>(v10762)
  t1070 = extract<31:24>(v10762)
  t1071 = extract<23:16>(v10762)
  t1072 = extract<15:8>(v10762)
  t1073 = extract<63:56>(v10910)
  t1074 = extract<55:48>(v10910)
  t1075 = extract<47:40>(v10910)
  t1076 = extract<39:32>(v10910)
  t1077 = extract<31:24>(v10910)
  t1078 = extract<23:16>(v10910)
  t1079 = extract<15:8>(v10910)
  t1080 = extract<63:56>(v10947)
  t1081 = extract<55:48>(v10947)
  t1082 = extract<47:40>(v10947)
  t1083 = extract<39:32>(v10947)
  t1084 = extract<31:24>(v10947)
  t1085 = extract<23:16>(v10947)
  t1086 = extract<15:8>(v10947)
  t1087 = extract<63:56>(v10966)
  t1088 = extract<55:48>(v10966)
  t1089 = extract<47:40>(v10966)
  t1090 = extract<39:32>(v10966)
  t1091 = extract<31:24>(v10966)
  t1092 = extract<23:16>(v10966)
  t1093 = extract<15:8>(v10966)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f4af7d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14103df02: mov rbp, rsp
    rbp = v2783;

    // 0x14103df0c: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14103df14: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x14103df1c: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x14103df2b: mov rcx, rbx
    rcx = v2811;

    // 0x14103df2e: sub rcx, rax
    rcx = t1;

    // 0x14103df4f: mov r9, rsi
    r9 = v2851;

    // 0x14103df6a: mov rdx, r11
    rdx = v2807;

    // 0x14103df6d: sub rdx, rax
    rdx = t2;

    // 0x14103df84: add rsi, rdx
    rsi = t3;

    // 0x14103df87: sub rsi, rcx
    rsi = v2919;

    // 0x14103df94: add rdx, rsi
    rdx = t4;

    // 0x14103dfa4: mov rdi, rax
    rdi = v2805;

    // 0x14103dfa7: sub rdi, rsi
    rdi = t5;

    // 0x14103dfb4: add r8, rdi
    r8 = t6;

    // 0x14103dfc4: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x14103dfd0: add rdi, r8
    rdi = v2997;

    // 0x14103dfd7: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x14103dfe0: add rcx, rax
    rcx = v2805;

    // 0x14103dfe7: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14103dff0: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14103dffc: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14103e00b: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14103e029: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x14103e035: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x14103e041: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x14103e05e: mov rdx, rbx
    rdx = v2811;

    // 0x14103e061: mov r12, r11
    r12 = v2807;

    // 0x14103e08b: sub rdx, rsi
    rdx = v3212;

    // 0x14103e09e: add rcx, rsi
    rcx = v3238;

    // 0x14103e0a5: add rcx, rdi
    rcx = v3246;

    // 0x14103e0c0: mov r9, r10
    r9 = v2809;

    // 0x14103e0fe: mov rsi, rcx
    rsi = v3332;

    // 0x14103e119: mov rsi, rax
    rsi = v3058;

    // 0x14103e192: mov rsi, rax
    rsi = v3504;

    // 0x14103e1eb: or r8, rdi
    r8 = v3582;

    // 0x14103e1ee: mov r15, r8
    r15 = v3605;

    // 0x14103e1f1: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3045;

    // 0x14103e1f8: lea r10, [r8 + rcx]
    r10 = v3614;

    // 0x14103e1fc: mov r11, r10
    r11 = v3623;

    // 0x14103e1ff: sub r10, r15
    r10 = v3623;

    // 0x14103e202: mov rax, r13
    rax = v3268;

    // 0x14103e210: mov rbx, rax
    rbx = v3635;

    // 0x14103e22d: mov rsi, r14
    rsi = v2887;

    // 0x14103e23e: and r11, rax
    r11 = t7;

    // 0x14103e241: shr rcx, 0x26
    rcx = t8;

    // 0x14103e254: adc r13d, ecx
    r13 = t9;

    // 0x14103e257: and r10, rax
    r10 = t10;

    // 0x14103e25d: sbb r13d, edi
    r13 = t9;

    // 0x14103e260: shl r13, 0x26
    r13 = t11;

    // 0x14103e264: or r13, r10
    r13 = t12;

    // 0x14103e2ac: mov r14, qword ptr [rbp - 0x20]
    r14 = v3110;

    // 0x14103e2b0: mov rbx, r14
    rbx = v3875;

    // 0x14103e2b3: xor rbx, r8
    rbx = t13;

    // 0x14103e2b6: imul rbx, r8
    rbx = t14;

    // 0x14103e2ba: mov rcx, rbx
    rcx = v3886;

    // 0x14103e2bd: shr rcx, 0x3c
    rcx = t15;

    // 0x14103e2c1: mov r10, rbx
    r10 = v3886;

    // 0x14103e2c4: shr r10, 0x20
    r10 = t16;

    // 0x14103e2c8: shr r10, cl
    r10 = t17;

    // 0x14103e2d5: mov rdi, r14
    rdi = v3875;

    // 0x14103e2d8: xor rdi, r15
    rdi = t18;

    // 0x14103e2db: imul rdi, r15
    rdi = t19;

    // 0x14103e2df: mov rcx, rdi
    rcx = v3926;

    // 0x14103e2e2: shr rcx, 0x3c
    rcx = t20;

    // 0x14103e2e6: mov rax, rdi
    rax = v3926;

    // 0x14103e2e9: shr rax, 0x20
    rax = t21;

    // 0x14103e2ed: shr rax, cl
    rax = t22;

    // 0x14103e2f0: xor r10, rbx
    r10 = t23;

    // 0x14103e2f3: imul r10, r8
    r10 = t24;

    // 0x14103e2f7: xor rax, rdi
    rax = t25;

    // 0x14103e2fa: imul rax, r15
    rax = t26;

    // 0x14103e2fe: xor r10, rax
    r10 = t27;

    // 0x14103e30b: add r8, r10
    r8 = t28;

    // 0x14103e318: mov r10, r14
    r10 = v3875;

    // 0x14103e31b: xor r10, rdi
    r10 = t29;

    // 0x14103e31e: imul r10, rdi
    r10 = t30;

    // 0x14103e322: mov rcx, r10
    rcx = v4005;

    // 0x14103e325: shr rcx, 0x3c
    rcx = t31;

    // 0x14103e329: mov rbx, r10
    rbx = v4005;

    // 0x14103e32c: shr rbx, 0x20
    rbx = t32;

    // 0x14103e330: shr rbx, cl
    rbx = t33;

    // 0x14103e333: xor rbx, r10
    rbx = t34;

    // 0x14103e336: imul rbx, rdi
    rbx = t35;

    // 0x14103e33a: xor rbx, rax
    rbx = t36;

    // 0x14103e347: xor rdi, rbx
    rdi = t37;

    // 0x14103e354: mov rbx, r14
    rbx = v3875;

    // 0x14103e357: xor rbx, r10
    rbx = t38;

    // 0x14103e35a: imul rbx, r10
    rbx = t39;

    // 0x14103e35e: mov rcx, rbx
    rcx = v4072;

    // 0x14103e361: shr rcx, 0x3c
    rcx = t40;

    // 0x14103e365: mov r15, rbx
    r15 = v4072;

    // 0x14103e368: shr r15, 0x20
    r15 = t41;

    // 0x14103e36c: shr r15, cl
    r15 = t42;

    // 0x14103e36f: xor r15, rbx
    r15 = t43;

    // 0x14103e372: imul r15, r10
    r15 = t44;

    // 0x14103e376: xor r15, rax
    r15 = t45;

    // 0x14103e383: xor rcx, r15
    rcx = t46;

    // 0x14103e38c: or rcx, rdi
    rcx = t47;

    // 0x14103e38f: sete bl
    rbx = t48;

    // 0x14103e39c: xor r14, rdi
    r14 = t49;

    // 0x14103e39f: imul r14, rdi
    r14 = t50;

    // 0x14103e3a3: mov rcx, r14
    rcx = v4157;

    // 0x14103e3a6: shr rcx, 0x3c
    rcx = t51;

    // 0x14103e3aa: mov r10, r14
    r10 = v4157;

    // 0x14103e3ad: shr r10, 0x20
    r10 = t52;

    // 0x14103e3b1: shr r10, cl
    r10 = t53;

    // 0x14103e3bb: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3525;

    // 0x14103e3bf: mov r15, qword ptr [rbp - 0x10]
    r15 = v3692;

    // 0x14103e3cb: mov r13, rcx
    r13 = v4186;

    // 0x14103e3ce: xor r10, r14
    r10 = t54;

    // 0x14103e3d1: imul r10, rdi
    r10 = t55;

    // 0x14103e3d5: xor r10, rax
    r10 = t56;

    // 0x14103e3ea: sete al
    rax = t57;

    // 0x14103e3ed: and eax, ebx
    rax = t58;

    // 0x14103e3ef: imul rax, r8
    rax = t59;

    // 0x14103e3f3: mov rbx, rax
    rbx = v4256;

    // 0x14103e400: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3123;

    // 0x14103e404: mov rax, rdx
    rax = v4264;

    // 0x14103e407: xor rax, rdi
    rax = t60;

    // 0x14103e40a: imul rax, rdi
    rax = t61;

    // 0x14103e40e: mov rcx, rax
    rcx = v4275;

    // 0x14103e411: shr rcx, 0x3c
    rcx = t62;

    // 0x14103e415: mov rsi, rax
    rsi = v4275;

    // 0x14103e418: shr rsi, 0x20
    rsi = t63;

    // 0x14103e41c: shr rsi, cl
    rsi = t64;

    // 0x14103e41f: xor rsi, rax
    rsi = t65;

    // 0x14103e42c: mov r8, rdx
    r8 = v4264;

    // 0x14103e42f: mov r10, rdx
    r10 = v4264;

    // 0x14103e432: xor r8, rax
    r8 = t66;

    // 0x14103e435: imul r8, rax
    r8 = t67;

    // 0x14103e439: mov rcx, r8
    rcx = v4324;

    // 0x14103e43c: shr rcx, 0x3c
    rcx = t68;

    // 0x14103e440: mov rdx, r8
    rdx = v4324;

    // 0x14103e443: shr rdx, 0x20
    rdx = t69;

    // 0x14103e447: shr rdx, cl
    rdx = t70;

    // 0x14103e44a: imul rsi, rdi
    rsi = t71;

    // 0x14103e44e: xor rdx, r8
    rdx = t72;

    // 0x14103e451: imul rdx, rax
    rdx = t73;

    // 0x14103e455: xor rsi, rdx
    rsi = t74;

    // 0x14103e462: mov rdi, r10
    rdi = v4315;

    // 0x14103e465: mov r15, r10
    r15 = v4315;

    // 0x14103e468: xor rdi, rax
    rdi = t75;

    // 0x14103e46b: imul rdi, rax
    rdi = t76;

    // 0x14103e46f: mov rcx, rdi
    rcx = v4388;

    // 0x14103e472: shr rcx, 0x3c
    rcx = t77;

    // 0x14103e476: mov r8, rdi
    r8 = v4388;

    // 0x14103e479: shr r8, 0x20
    r8 = t78;

    // 0x14103e47d: shr r8, cl
    r8 = t79;

    // 0x14103e48a: xor rcx, rsi
    rcx = t80;

    // 0x14103e48d: xor r8, rdi
    r8 = t81;

    // 0x14103e490: imul r8, rax
    r8 = t82;

    // 0x14103e494: xor r8, rdx
    r8 = t83;

    // 0x14103e4a1: xor rax, r8
    rax = t84;

    // 0x14103e4a4: mov r10, r9
    r10 = v3272;

    // 0x14103e4aa: mov r14, qword ptr [rbp - 8]
    r14 = v2851;

    // 0x14103e4bf: sub rdi, rbx
    rdi = t85;

    // 0x14103e4ca: or rax, rcx
    rax = t86;

    // 0x14103e4cd: sete al
    rax = t87;

    // 0x14103e4da: mov r8, r15
    r8 = v4379;

    // 0x14103e4dd: xor r8, rsi
    r8 = t88;

    // 0x14103e4e0: imul r8, rsi
    r8 = t89;

    // 0x14103e4e4: mov rcx, r8
    rcx = v4522;

    // 0x14103e4e7: shr rcx, 0x3c
    rcx = t90;

    // 0x14103e4eb: mov r9, r8
    r9 = v4522;

    // 0x14103e4ee: shr r9, 0x20
    r9 = t91;

    // 0x14103e4f2: shr r9, cl
    r9 = t92;

    // 0x14103e4f5: xor r9, r8
    r9 = t93;

    // 0x14103e4f8: imul r9, rsi
    r9 = t94;

    // 0x14103e4fc: mov rsi, r14
    rsi = v4457;

    // 0x14103e502: xor r9, rdx
    r9 = t95;

    // 0x14103e514: sete cl
    rcx = t96;

    // 0x14103e517: mov r9, rcx
    r9 = v4595;

    // 0x14103e528: mov r8, r15
    r8 = v4379;

    // 0x14103e52b: xor r8, rsi
    r8 = t97;

    // 0x14103e52e: imul r8, rsi
    r8 = t98;

    // 0x14103e532: mov rcx, r8
    rcx = v4612;

    // 0x14103e535: shr rcx, 0x3c
    rcx = t99;

    // 0x14103e539: mov r14, r8
    r14 = v4612;

    // 0x14103e53c: shr r14, 0x20
    r14 = t100;

    // 0x14103e540: shr r14, cl
    r14 = t101;

    // 0x14103e54a: xor r14, r8
    r14 = t102;

    // 0x14103e54d: imul r14, rsi
    r14 = t103;

    // 0x14103e551: xor r14, rdx
    r14 = t104;

    // 0x14103e558: add rdi, rbx
    rdi = v4260;

    // 0x14103e55b: mov rax, r14
    rax = v4670;

    // 0x14103e55e: sub rax, rdi
    rax = t105;

    // 0x14103e56b: add r14, rax
    r14 = t106;

    // 0x14103e581: mov r15, r10
    r15 = v4453;

    // 0x14103e587: add r14, rdi
    r14 = v4688;

    // 0x14103e594: mov r10, qword ptr [rbp - 0x30]
    r10 = v3136;

    // 0x14103e598: mov rdi, r10
    rdi = v4751;

    // 0x14103e5a2: mov rcx, rdi
    rcx = v4762;

    // 0x14103e5a9: mov rax, rdi
    rax = v4762;

    // 0x14103e5bd: mov r9, r10
    r9 = v4751;

    // 0x14103e5c7: mov rcx, r9
    rcx = v4802;

    // 0x14103e5ce: mov rbx, r9
    rbx = v4802;

    // 0x14103e600: mov r8, r10
    r8 = v4751;

    // 0x14103e60a: mov rcx, r8
    rcx = v4880;

    // 0x14103e611: mov r9, r8
    r9 = v4880;

    // 0x14103e635: mov rbx, r15
    rbx = v4737;

    // 0x14103e650: sub r15, r14
    r15 = t107;

    // 0x14103e668: mov r8, r10
    r8 = v4751;

    // 0x14103e672: mov rcx, r8
    rcx = v5005;

    // 0x14103e679: mov r9, r8
    r9 = v5005;

    // 0x14103e6af: mov r11, rsi
    r11 = v5086;

    // 0x14103e6c0: mov rdi, r10
    rdi = v4751;

    // 0x14103e6ca: mov rcx, rdi
    rcx = v5117;

    // 0x14103e6d1: mov rdx, rdi
    rdx = v5117;

    // 0x14103e6e5: sub rdx, r14
    rdx = t108;

    // 0x14103e6e8: sub rdx, r15
    rdx = v5164;

    // 0x14103e6f5: mov r13, qword ptr [rbp - 0x78]
    r13 = v3020;

    // 0x14103e6f9: mov rdi, r13
    rdi = v5182;

    // 0x14103e6fc: xor rdi, rsi
    rdi = t109;

    // 0x14103e6ff: imul rdi, rsi
    rdi = t110;

    // 0x14103e703: mov rcx, rdi
    rcx = v5193;

    // 0x14103e706: shr rcx, 0x3c
    rcx = t111;

    // 0x14103e70a: mov rax, rdi
    rax = v5193;

    // 0x14103e70d: shr rax, 0x20
    rax = t112;

    // 0x14103e711: shr rax, cl
    rax = t113;

    // 0x14103e71e: add r10, rdx
    r10 = t114;

    // 0x14103e721: xor rax, rdi
    rax = t115;

    // 0x14103e724: imul rax, rsi
    rax = t116;

    // 0x14103e732: mov rdi, r13
    rdi = v5182;

    // 0x14103e735: xor rdi, rdx
    rdi = t117;

    // 0x14103e738: imul rdi, rdx
    rdi = t118;

    // 0x14103e73c: mov rcx, rdi
    rcx = v5254;

    // 0x14103e73f: shr rcx, 0x3c
    rcx = t119;

    // 0x14103e743: mov r8, rdi
    r8 = v5254;

    // 0x14103e746: shr r8, 0x20
    r8 = t120;

    // 0x14103e74a: shr r8, cl
    r8 = t121;

    // 0x14103e74d: xor r8, rdi
    r8 = t122;

    // 0x14103e750: imul r8, rdx
    r8 = t123;

    // 0x14103e754: xor rax, r8
    rax = t124;

    // 0x14103e761: mov rdi, r13
    rdi = v5182;

    // 0x14103e764: xor rdi, rdx
    rdi = t125;

    // 0x14103e767: imul rdi, rdx
    rdi = t126;

    // 0x14103e76b: mov rcx, rdi
    rcx = v5312;

    // 0x14103e76e: shr rcx, 0x3c
    rcx = t127;

    // 0x14103e772: mov r9, rdi
    r9 = v5312;

    // 0x14103e775: shr r9, 0x20
    r9 = t128;

    // 0x14103e779: shr r9, cl
    r9 = t129;

    // 0x14103e786: xor rcx, rax
    rcx = t130;

    // 0x14103e789: xor r9, rdi
    r9 = t131;

    // 0x14103e78c: imul r9, rdx
    r9 = t132;

    // 0x14103e790: xor r9, r8
    r9 = t133;

    // 0x14103e79d: xor rax, r9
    rax = t134;

    // 0x14103e7a0: or rax, rcx
    rax = t135;

    // 0x14103e7ad: mov rdi, r13
    rdi = v5182;

    // 0x14103e7b0: xor rdi, rdx
    rdi = t136;

    // 0x14103e7b3: imul rdi, rdx
    rdi = t137;

    // 0x14103e7b7: mov rcx, rdi
    rcx = v5395;

    // 0x14103e7ba: shr rcx, 0x3c
    rcx = t138;

    // 0x14103e7be: mov r9, rdi
    r9 = v5395;

    // 0x14103e7c1: shr r9, 0x20
    r9 = t139;

    // 0x14103e7c5: shr r9, cl
    r9 = t140;

    // 0x14103e7c8: xor r9, rdi
    r9 = t141;

    // 0x14103e7cb: imul r9, rdx
    r9 = t142;

    // 0x14103e7cf: xor r9, r8
    r9 = t143;

    // 0x14103e7dc: xor rcx, r9
    rcx = t144;

    // 0x14103e7e3: mov r12, qword ptr [rbp - 0x60]
    r12 = v2887;

    // 0x14103e7f1: add rsi, r14
    rsi = v4741;

    // 0x14103e7fe: sub rdi, rsi
    rdi = t145;

    // 0x14103e80c: or rcx, rax
    rcx = t146;

    // 0x14103e80f: sete r11b
    r11 = t147;

    // 0x14103e81d: mov rdx, r13
    rdx = v5182;

    // 0x14103e820: xor rdx, r9
    rdx = t148;

    // 0x14103e823: imul rdx, r9
    rdx = t149;

    // 0x14103e827: mov rcx, rdx
    rcx = v5519;

    // 0x14103e82a: shr rcx, 0x3c
    rcx = t150;

    // 0x14103e82e: mov rax, rdx
    rax = v5519;

    // 0x14103e831: shr rax, 0x20
    rax = t151;

    // 0x14103e835: shr rax, cl
    rax = t152;

    // 0x14103e83b: xor rax, rdx
    rax = t153;

    // 0x14103e83e: imul rax, r9
    rax = t154;

    // 0x14103e842: xor rax, r8
    rax = t155;

    // 0x14103e845: sub rax, r14
    rax = t156;

    // 0x14103e848: sub rax, r15
    rax = v5573;

    // 0x14103e84b: sub rax, r10
    rax = v5581;

    // 0x14103e84e: sub rax, rdi
    rax = v5589;

    // 0x14103e85b: add rcx, rax
    rcx = t157;

    // 0x14103e85e: add rsi, qword ptr [rbp - 0x48]
    rsi = t158;

    // 0x14103e862: add rsi, rdi
    rsi = v5615;

    // 0x14103e86f: add r12, rsi
    r12 = t159;

    // 0x14103e876: add r12, rcx
    r12 = v5633;

    // 0x14103e879: or r11, rbx
    r11 = v5486;

    // 0x14103e886: mov r15, qword ptr [rbp - 0x28]
    r15 = v3123;

    // 0x14103e88a: mov rcx, r15
    rcx = v5662;

    // 0x14103e88d: and rcx, rdx
    rcx = t160;

    // 0x14103e890: add rcx, rcx
    rcx = t161;

    // 0x14103e893: add rdx, r15
    rdx = t162;

    // 0x14103e896: mov rax, rdx
    rax = v5681;

    // 0x14103e899: sub rdx, rcx
    rdx = t163;

    // 0x14103e89c: mov rsi, r15
    rsi = v5662;

    // 0x14103e8a9: and rsi, rcx
    rsi = t164;

    // 0x14103e8ac: and rax, rcx
    rax = t165;

    // 0x14103e8af: and rdx, rcx
    rdx = t166;

    // 0x14103e8b2: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3071;

    // 0x14103e8b9: mov ecx, edi
    rcx = t167;

    // 0x14103e8bb: mov r8, rcx
    r8 = v5727;

    // 0x14103e8be: sub r8, r13
    r8 = t168;

    // 0x14103e8c5: add r8, r13
    r8 = v5182;

    // 0x14103e8c8: mov r14, r13
    r14 = v5182;

    // 0x14103e8cb: mov r9, r15
    r9 = v5662;

    // 0x14103e8ce: shr r9, 0x26
    r9 = t169;

    // 0x14103e8d2: mov r10, r15
    r10 = v5662;

    // 0x14103e8d5: shr r10, 0x25
    r10 = t170;

    // 0x14103e8d9: and r10d, 0x134e5a
    r10 = t171;

    // 0x14103e8e5: seta bl
    rbx = t172;

    // 0x14103e8e8: or ebx, r10d
    rbx = t173;

    // 0x14103e8ee: mov r13, qword ptr [rbp - 0x68]
    r13 = v2673;

    // 0x14103e8fa: adc r9d, 0
    r9 = t174;

    // 0x14103e8fe: sub r9d, ebx
    r9 = t175;

    // 0x14103e901: add r9d, 0x9a72d
    r9 = t176;

    // 0x14103e908: shl r9, 0x26
    r9 = t177;

    // 0x14103e90c: mov rax, qword ptr [rbp - 0x38]
    rax = v3045;

    // 0x14103e910: sub rdx, rax
    rdx = t178;

    // 0x14103e913: add rdx, r9
    rdx = t179;

    // 0x14103e91a: add rdx, rax
    rdx = v5870;

    // 0x14103e921: mov r8, qword ptr [rbp - 8]
    r8 = v5086;

    // 0x14103e925: or r8, qword ptr [rbp - 0x58]
    r8 = v4958;

    // 0x14103e92d: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3293;

    // 0x14103e934: add rsi, qword ptr [rbp - 0xb8]
    rsi = t180;

    // 0x14103e93b: mov rax, qword ptr [rbp - 0xa8]
    rax = v2805;

    // 0x14103e942: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3136;

    // 0x14103e946: sub rdx, rax
    rdx = t181;

    // 0x14103e94d: add rax, rdx
    rax = v5941;

    // 0x14103e950: sub rsi, rdx
    rsi = v5933;

    // 0x14103e95d: add rsi, rdx
    rsi = t182;

    // 0x14103e964: add rsi, rax
    rsi = v5957;

    // 0x14103e96e: mov rax, qword ptr [rbp - 0x88]
    rax = v2807;

    // 0x14103e975: sub rax, rdi
    rax = t183;

    // 0x14103e978: add rax, qword ptr [rbp - 0x90]
    rax = t184;

    // 0x14103e989: add rax, rsi
    rax = t185;

    // 0x14103e990: add rax, rdi
    rax = v5724;

    // 0x14103e99a: mov eax, r14d
    rax = t186;

    // 0x14103e99d: mov rdx, rax
    rdx = v6058;

    // 0x14103e9a0: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3084;

    // 0x14103e9a7: sub rdx, rsi
    rdx = v6060;

    // 0x14103e9ae: add rdx, rsi
    rdx = v6062;

    // 0x14103e9b8: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3097;

    // 0x14103e9bf: sub rcx, rdx
    rcx = v5727;

    // 0x14103e9c6: add rcx, rdx
    rcx = v6095;

    // 0x14103e9d0: sub rax, r15
    rax = t187;

    // 0x14103e9d7: add rax, r15
    rax = v5662;

    // 0x14103e9eb: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4737;

    // 0x14103e9f2: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3268;

    // 0x14103e9f6: sub rax, rdi
    rax = v6163;

    // 0x14103ea13: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2984;

    // 0x14103ea17: mov r10, qword ptr [rbp - 0x40]
    r10 = v3058;

    // 0x14103ea3b: add rsi, qword ptr [rbp - 0x10]
    rsi = t188;

    // 0x14103ea3f: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4459;

    // 0x14103ea47: sub rsi, r8
    rsi = v6239;

    // 0x14103ea54: add r9, rsi
    r9 = t189;

    // 0x14103ea57: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4641;

    // 0x14103ea5f: or rsi, rbx
    rsi = v6247;

    // 0x14103ea66: add rcx, rdi
    rcx = v6170;

    // 0x14103ea70: add r8, rax
    r8 = v6192;

    // 0x14103ea80: add rax, r9
    rax = v6317;

    // 0x14103ea8a: add rdx, qword ptr [rbp - 0x18]
    rdx = t190;

    // 0x14103eac2: add rcx, rdx
    rcx = v6383;

    // 0x14103eaca: sub rdx, rcx
    rdx = v6379;

    // 0x14103eacd: mov rsi, rdx
    rsi = v6397;

    // 0x14103eada: add rdx, rsi
    rdx = v6407;

    // 0x14103eae1: add rax, r10
    rax = v6201;

    // 0x14103eae4: add rax, rcx
    rax = v6421;

    // 0x14103eae7: add rax, rdx
    rax = v6429;

    // 0x14103eaf7: add rcx, r12
    rcx = t191;

    // 0x14103eafa: mov r12, r13
    r12 = v5812;

    // 0x14103eb04: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v6325;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v6344;

    // 0x14038d65a: mov rsp, r12
    rsp = v6463;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t192;
    zmm0 = t193;
    zmm0 = t194;
    zmm0 = t195;
    zmm0 = t196;
    zmm0 = t197;
    zmm0 = t198;
    zmm0 = t199;
    zmm0 = t200;
    zmm0 = t201;

    // 0x14038d691: mov r12, rsp
    r12 = v7285;

    // 0x1423b9270: mov rax, qword ptr [r12]
    rax = v5645;

    // 0x1423b927e: add rcx, rax
    rcx = t202;

    // 0x1423b928f: add rdx, rax
    rdx = t203;

    // 0x1423b929a: add rcx, qword ptr [r12 + 0xc0]
    rcx = t204;

    // 0x1423b92ac: add rax, rcx
    rax = t205;

    // 0x14103df02: mov rbp, rsp
    rbp = v7377;

    // 0x14103df0c: mov rax, qword ptr [r12 + 0x88]
    rax = v5987;

    // 0x14103df1c: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v7338;

    // 0x14103df2b: mov rcx, rbx
    rcx = v7405;

    // 0x14103df2e: sub rcx, rax
    rcx = t206;

    // 0x14103df47: seta sil
    rsi = t207;

    // 0x14103df4b: imul rcx, rsi
    rcx = t208;

    // 0x14103df4f: mov r9, rsi
    r9 = v7445;

    // 0x14103df66: seta r14b
    r14 = t209;

    // 0x14103df6a: mov rdx, r11
    rdx = v7401;

    // 0x14103df6d: sub rdx, rax
    rdx = t210;

    // 0x14103df81: xor rsi, r10
    rsi = t211;

    // 0x14103df84: add rsi, rdx
    rsi = t212;

    // 0x14103df87: sub rsi, rcx
    rsi = t213;

    // 0x14103df94: add rdx, rsi
    rdx = t214;

    // 0x14103dfa1: xor rsi, r10
    rsi = t215;

    // 0x14103dfa4: mov rdi, rax
    rdi = v7399;

    // 0x14103dfa7: sub rdi, rsi
    rdi = t216;

    // 0x14103dfb4: add r8, rdi
    r8 = t217;

    // 0x14103dfc1: add rdi, rsi
    rdi = t218;

    // 0x14103dfc4: mov rsi, qword ptr [r12]
    rsi = v7317;

    // 0x14103dfcc: imul r8, r14
    r8 = t219;

    // 0x14103dfd0: add rdi, r8
    rdi = t220;

    // 0x14103dfd7: mov rsi, qword ptr [r12 + 8]
    rsi = v5743;

    // 0x14103dfe0: add rcx, rax
    rcx = t221;

    // 0x14103dfe3: imul rdx, r14
    rdx = t222;

    // 0x14103dfe7: mov rax, qword ptr [r12 + 0x30]
    rax = v5892;

    // 0x14103dffc: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v6038;

    // 0x14103e029: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x14103e035: mov rsi, qword ptr [r12 + 0x170]
    rsi = v6140;

    // 0x14103e05b: xor rcx, r10
    rcx = t223;

    // 0x14103e05e: mov rdx, rbx
    rdx = v7405;

    // 0x14103e061: mov r12, r11
    r12 = v7401;

    // 0x14103e067: sub rdx, rcx
    rdx = t224;

    // 0x14103e074: add rsi, rdx
    rsi = t225;

    // 0x14103e077: imul rsi, r9
    rsi = t226;

    // 0x14103e085: xor rdx, r10
    rdx = t227;

    // 0x14103e088: sub rdx, rcx
    rdx = t228;

    // 0x14103e08b: sub rdx, rsi
    rdx = t229;

    // 0x14103e098: add rdi, rdx
    rdi = t230;

    // 0x14103e09b: add rcx, r11
    rcx = t231;

    // 0x14103e09e: add rcx, rsi
    rcx = t232;

    // 0x14103e0a1: imul rdi, r14
    rdi = t233;

    // 0x14103e0a5: add rcx, rdi
    rcx = t234;

    // 0x14103e0b2: mov r13, qword ptr [rdx + rcx]
    r13 = v7595;

    // 0x14103e0c0: mov r9, r10
    r9 = v7403;

    // 0x14103e0c3: xor rcx, r10
    rcx = t235;

    // 0x14103e0d0: add rdx, rcx
    rdx = t236;

    // 0x14103e0dd: xor rsi, r10
    rsi = t237;

    // 0x14103e0fb: add rcx, rsi
    rcx = t238;

    // 0x14103e0fe: mov rsi, rcx
    rsi = v7926;

    // 0x14103e101: sub rsi, rbx
    rsi = t239;

    // 0x14103e104: imul rsi, r14
    rsi = t240;

    // 0x14103e116: xor rdx, r10
    rdx = t241;

    // 0x14103e119: mov rsi, rax
    rsi = v7652;

    // 0x14103e11f: add rsi, rdx
    rsi = t242;

    // 0x14103e12c: add rdx, rsi
    rdx = t243;

    // 0x14103e12f: imul rdx, r14
    rdx = t244;

    // 0x14103e141: xor rax, r10
    rax = t245;

    // 0x14103e14e: lea rdx, [r12 + rax]
    rdx = t246;

    // 0x14103e15c: add rdx, rax
    rdx = t247;

    // 0x14103e15f: imul rdx, r14
    rdx = t248;

    // 0x14103e163: mov esi, r9d
    rsi = t249;

    // 0x14103e166: xor esi, 0xaeb702c9
    rsi = t250;

    // 0x14103e16c: add esi, 0x81e66694
    rsi = t251;

    // 0x14103e17f: xor rsi, r10
    rsi = t252;

    // 0x14103e182: add rsi, r12
    rsi = t253;

    // 0x14103e18f: add rax, rsi
    rax = t254;

    // 0x14103e192: mov rsi, rax
    rsi = v8101;

    // 0x14103e19f: xor rdi, r10
    rdi = t255;

    // 0x14103e1ac: add rax, rdi
    rax = t256;

    // 0x14103e1bd: xor rdi, r10
    rdi = t257;

    // 0x14103e1c0: add rdi, r12
    rdi = t258;

    // 0x14103e1cd: add rdx, rdi
    rdx = t259;

    // 0x14103e1d5: mov edi, r13d
    rdi = t260;

    // 0x14103e1d8: and edi, ebx
    rdi = t261;

    // 0x14103e1da: shl edi, 7
    rdi = t262;

    // 0x14103e1dd: mov r8d, r13d
    r8 = t263;

    // 0x14103e1e0: and r8d, 0x7ff80000
    r8 = t264;

    // 0x14103e1e7: shl r8, 7
    r8 = t265;

    // 0x14103e1eb: or r8, rdi
    r8 = t266;

    // 0x14103e1ee: mov r15, r8
    r15 = v8207;

    // 0x14103e1f1: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7639;

    // 0x14103e1f5: and r15, rcx
    r15 = t267;

    // 0x14103e1f8: lea r10, [r8 + rcx]
    r10 = t268;

    // 0x14103e1fc: mov r11, r10
    r11 = v8225;

    // 0x14103e1ff: sub r10, r15
    r10 = t269;

    // 0x14103e202: mov rax, r13
    rax = v7862;

    // 0x14103e209: shr r13, 0x26
    r13 = t270;

    // 0x14103e20d: and r13d, ebx
    r13 = t271;

    // 0x14103e210: mov rbx, rax
    rbx = v8237;

    // 0x14103e213: shr rbx, 0x1f
    rbx = t272;

    // 0x14103e217: and ebx, 0x7f
    rbx = t273;

    // 0x14103e21a: shl r13d, 7
    r13 = t274;

    // 0x14103e21e: or r13d, ebx
    r13 = t275;

    // 0x14103e221: imul rsi, r14
    rsi = t276;

    // 0x14103e229: imul rdx, r14
    rdx = t277;

    // 0x14103e22d: mov rsi, r14
    rsi = v7481;

    // 0x14103e23e: and r11, rax
    r11 = t278;

    // 0x14103e241: shr rcx, 0x26
    rcx = t279;

    // 0x14103e248: adc r13d, 0
    r13 = t280;

    // 0x14103e24c: mov edi, r13d
    rdi = t280;

    // 0x14103e24f: and edi, ecx
    rdi = t281;

    // 0x14103e254: adc r13d, ecx
    r13 = t282;

    // 0x14103e257: and r10, rax
    r10 = t283;

    // 0x14103e25d: sbb r13d, edi
    r13 = t284;

    // 0x14103e260: shl r13, 0x26
    r13 = t285;

    // 0x14103e264: or r13, r10
    r13 = t286;

    // 0x14103e271: xor rdi, r9
    rdi = t287;

    // 0x14103e274: add rdi, r12
    rdi = t288;

    // 0x14103e281: add r12, rdi
    r12 = t289;

    // 0x14103e28e: xor rcx, r9
    rcx = t290;

    // 0x14103e29f: add r11, rcx
    r11 = t291;

    // 0x14103e2ac: mov r14, qword ptr [rbp - 0x20]
    r14 = v7704;

    // 0x14103e2b0: mov rbx, r14
    rbx = v8484;

    // 0x14103e2b3: xor rbx, r8
    rbx = t292;

    // 0x14103e2b6: imul rbx, r8
    rbx = t293;

    // 0x14103e2ba: mov rcx, rbx
    rcx = v8495;

    // 0x14103e2bd: shr rcx, 0x3c
    rcx = t294;

    // 0x14103e2c1: mov r10, rbx
    r10 = v8495;

    // 0x14103e2c4: shr r10, 0x20
    r10 = t295;

    // 0x14103e2c8: shr r10, cl
    r10 = t296;

    // 0x14103e2d5: mov rdi, r14
    rdi = v8484;

    // 0x14103e2d8: xor rdi, r15
    rdi = t297;

    // 0x14103e2db: imul rdi, r15
    rdi = t298;

    // 0x14103e2df: mov rcx, rdi
    rcx = v8535;

    // 0x14103e2e2: shr rcx, 0x3c
    rcx = t299;

    // 0x14103e2e6: mov rax, rdi
    rax = v8535;

    // 0x14103e2e9: shr rax, 0x20
    rax = t300;

    // 0x14103e2ed: shr rax, cl
    rax = t301;

    // 0x14103e2f0: xor r10, rbx
    r10 = t302;

    // 0x14103e2f3: imul r10, r8
    r10 = t303;

    // 0x14103e2f7: xor rax, rdi
    rax = t304;

    // 0x14103e2fa: imul rax, r15
    rax = t305;

    // 0x14103e2fe: xor r10, rax
    r10 = t306;

    // 0x14103e30b: add r8, r10
    r8 = t307;

    // 0x14103e318: mov r10, r14
    r10 = v8484;

    // 0x14103e31b: xor r10, rdi
    r10 = t308;

    // 0x14103e31e: imul r10, rdi
    r10 = t309;

    // 0x14103e322: mov rcx, r10
    rcx = v8614;

    // 0x14103e325: shr rcx, 0x3c
    rcx = t310;

    // 0x14103e329: mov rbx, r10
    rbx = v8614;

    // 0x14103e32c: shr rbx, 0x20
    rbx = t311;

    // 0x14103e330: shr rbx, cl
    rbx = t312;

    // 0x14103e333: xor rbx, r10
    rbx = t313;

    // 0x14103e336: imul rbx, rdi
    rbx = t314;

    // 0x14103e33a: xor rbx, rax
    rbx = t315;

    // 0x14103e347: xor rdi, rbx
    rdi = t316;

    // 0x14103e354: mov rbx, r14
    rbx = v8484;

    // 0x14103e357: xor rbx, r10
    rbx = t317;

    // 0x14103e35a: imul rbx, r10
    rbx = t318;

    // 0x14103e35e: mov rcx, rbx
    rcx = v8681;

    // 0x14103e361: shr rcx, 0x3c
    rcx = t319;

    // 0x14103e365: mov r15, rbx
    r15 = v8681;

    // 0x14103e368: shr r15, 0x20
    r15 = t320;

    // 0x14103e36c: shr r15, cl
    r15 = t321;

    // 0x14103e36f: xor r15, rbx
    r15 = t322;

    // 0x14103e372: imul r15, r10
    r15 = t323;

    // 0x14103e376: xor r15, rax
    r15 = t324;

    // 0x14103e383: xor rcx, r15
    rcx = t325;

    // 0x14103e386: imul r12, rsi
    r12 = t326;

    // 0x14103e38c: or rcx, rdi
    rcx = t327;

    // 0x14103e38f: sete bl
    rbx = t328;

    // 0x14103e39c: xor r14, rdi
    r14 = t329;

    // 0x14103e39f: imul r14, rdi
    r14 = t330;

    // 0x14103e3a3: mov rcx, r14
    rcx = v8766;

    // 0x14103e3a6: shr rcx, 0x3c
    rcx = t331;

    // 0x14103e3aa: mov r10, r14
    r10 = v8766;

    // 0x14103e3ad: shr r10, 0x20
    r10 = t332;

    // 0x14103e3b1: shr r10, cl
    r10 = t333;

    // 0x14103e3bb: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8122;

    // 0x14103e3bf: mov r15, qword ptr [rbp - 0x10]
    r15 = v8298;

    // 0x14103e3cb: mov r13, rcx
    r13 = v8795;

    // 0x14103e3ce: xor r10, r14
    r10 = t334;

    // 0x14103e3d1: imul r10, rdi
    r10 = t335;

    // 0x14103e3d5: xor r10, rax
    r10 = t336;

    // 0x14103e3ea: sete al
    rax = t337;

    // 0x14103e3ed: and eax, ebx
    rax = t338;

    // 0x14103e3ef: imul rax, r8
    rax = t339;

    // 0x14103e3f3: mov rbx, rax
    rbx = v8865;

    // 0x14103e400: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7717;

    // 0x14103e404: mov rax, rdx
    rax = v8873;

    // 0x14103e407: xor rax, rdi
    rax = t340;

    // 0x14103e40a: imul rax, rdi
    rax = t341;

    // 0x14103e40e: mov rcx, rax
    rcx = v8884;

    // 0x14103e411: shr rcx, 0x3c
    rcx = t342;

    // 0x14103e415: mov rsi, rax
    rsi = v8884;

    // 0x14103e418: shr rsi, 0x20
    rsi = t343;

    // 0x14103e41c: shr rsi, cl
    rsi = t344;

    // 0x14103e41f: xor rsi, rax
    rsi = t345;

    // 0x14103e42c: mov r8, rdx
    r8 = v8873;

    // 0x14103e42f: mov r10, rdx
    r10 = v8873;

    // 0x14103e432: xor r8, rax
    r8 = t346;

    // 0x14103e435: imul r8, rax
    r8 = t347;

    // 0x14103e439: mov rcx, r8
    rcx = v8933;

    // 0x14103e43c: shr rcx, 0x3c
    rcx = t348;

    // 0x14103e440: mov rdx, r8
    rdx = v8933;

    // 0x14103e443: shr rdx, 0x20
    rdx = t349;

    // 0x14103e447: shr rdx, cl
    rdx = t350;

    // 0x14103e44a: imul rsi, rdi
    rsi = t351;

    // 0x14103e44e: xor rdx, r8
    rdx = t352;

    // 0x14103e451: imul rdx, rax
    rdx = t353;

    // 0x14103e455: xor rsi, rdx
    rsi = t354;

    // 0x14103e462: mov rdi, r10
    rdi = v8924;

    // 0x14103e465: mov r15, r10
    r15 = v8924;

    // 0x14103e468: xor rdi, rax
    rdi = t355;

    // 0x14103e46b: imul rdi, rax
    rdi = t356;

    // 0x14103e46f: mov rcx, rdi
    rcx = v8997;

    // 0x14103e472: shr rcx, 0x3c
    rcx = t357;

    // 0x14103e476: mov r8, rdi
    r8 = v8997;

    // 0x14103e479: shr r8, 0x20
    r8 = t358;

    // 0x14103e47d: shr r8, cl
    r8 = t359;

    // 0x14103e48a: xor rcx, rsi
    rcx = t360;

    // 0x14103e48d: xor r8, rdi
    r8 = t361;

    // 0x14103e490: imul r8, rax
    r8 = t362;

    // 0x14103e494: xor r8, rdx
    r8 = t363;

    // 0x14103e4a1: xor rax, r8
    rax = t364;

    // 0x14103e4a4: mov r10, r9
    r10 = v7866;

    // 0x14103e4a7: mov esi, r10d
    rsi = t365;

    // 0x14103e4aa: mov r14, qword ptr [rbp - 8]
    r14 = v7445;

    // 0x14103e4ae: and esi, r14d
    rsi = t366;

    // 0x14103e4bf: sub rdi, rbx
    rdi = t367;

    // 0x14103e4c6: imul rdi, rsi
    rdi = t368;

    // 0x14103e4ca: or rax, rcx
    rax = t369;

    // 0x14103e4cd: sete al
    rax = t370;

    // 0x14103e4da: mov r8, r15
    r8 = v8988;

    // 0x14103e4dd: xor r8, rsi
    r8 = t371;

    // 0x14103e4e0: imul r8, rsi
    r8 = t372;

    // 0x14103e4e4: mov rcx, r8
    rcx = v9133;

    // 0x14103e4e7: shr rcx, 0x3c
    rcx = t373;

    // 0x14103e4eb: mov r9, r8
    r9 = v9133;

    // 0x14103e4ee: shr r9, 0x20
    r9 = t374;

    // 0x14103e4f2: shr r9, cl
    r9 = t375;

    // 0x14103e4f5: xor r9, r8
    r9 = t376;

    // 0x14103e4f8: imul r9, rsi
    r9 = t377;

    // 0x14103e4fc: mov rsi, r14
    rsi = v9067;

    // 0x14103e4ff: and sil, al
    rsi = t378;

    // 0x14103e502: xor r9, rdx
    r9 = t379;

    // 0x14103e514: sete cl
    rcx = t380;

    // 0x14103e517: mov r9, rcx
    r9 = v9206;

    // 0x14103e51a: movzx eax, sil
    rax = t381;

    // 0x14103e528: mov r8, r15
    r8 = v8988;

    // 0x14103e52b: xor r8, rsi
    r8 = t382;

    // 0x14103e52e: imul r8, rsi
    r8 = t383;

    // 0x14103e532: mov rcx, r8
    rcx = v9225;

    // 0x14103e535: shr rcx, 0x3c
    rcx = t384;

    // 0x14103e539: mov r14, r8
    r14 = v9225;

    // 0x14103e53c: shr r14, 0x20
    r14 = t385;

    // 0x14103e540: shr r14, cl
    r14 = t386;

    // 0x14103e543: and r9d, eax
    r9 = t387;

    // 0x14103e54a: xor r14, r8
    r14 = t388;

    // 0x14103e54d: imul r14, rsi
    r14 = t389;

    // 0x14103e551: xor r14, rdx
    r14 = t390;

    // 0x14103e558: add rdi, rbx
    rdi = t391;

    // 0x14103e55b: mov rax, r14
    rax = v9284;

    // 0x14103e55e: sub rax, rdi
    rax = t392;

    // 0x14103e56b: add r14, rax
    r14 = t393;

    // 0x14103e56e: imul r14, r9
    r14 = t394;

    // 0x14103e581: mov r15, r10
    r15 = v9062;

    // 0x14103e584: seta dl
    rdx = t395;

    // 0x14103e587: add r14, rdi
    r14 = t396;

    // 0x14103e594: mov r10, qword ptr [rbp - 0x30]
    r10 = v7730;

    // 0x14103e598: mov rdi, r10
    rdi = v9365;

    // 0x14103e59b: xor rdi, rsi
    rdi = v9363;

    // 0x14103e5a2: mov rcx, rdi
    rcx = v9376;

    // 0x14103e5a9: mov rax, rdi
    rax = v9376;

    // 0x14103e5b0: shr rax, cl
    rax = v9391;

    // 0x14103e5bd: mov r9, r10
    r9 = v9365;

    // 0x14103e5c0: xor r9, r8
    r9 = v9405;

    // 0x14103e5c7: mov rcx, r9
    rcx = v9416;

    // 0x14103e5ce: mov rbx, r9
    rbx = v9416;

    // 0x14103e600: mov r8, r10
    r8 = v9365;

    // 0x14103e603: xor r8, rdi
    r8 = v9483;

    // 0x14103e60a: mov rcx, r8
    rcx = v9494;

    // 0x14103e611: mov r9, r8
    r9 = v9494;

    // 0x14103e632: mov edi, r15d
    rdi = t397;

    // 0x14103e635: mov rbx, r15
    rbx = v9351;

    // 0x14103e63c: and edi, edx
    rdi = t398;

    // 0x14103e63e: movzx edi, dil
    rdi = t399;

    // 0x14103e650: sub r15, r14
    r15 = t400;

    // 0x14103e653: imul r15, rdi
    r15 = t401;

    // 0x14103e668: mov r8, r10
    r8 = v9365;

    // 0x14103e66b: xor r8, rdi
    r8 = v9612;

    // 0x14103e672: mov rcx, r8
    rcx = v9623;

    // 0x14103e679: mov r9, r8
    r9 = v9623;

    // 0x14103e6af: mov r11, rsi
    r11 = v9704;

    // 0x14103e6c0: mov rdi, r10
    rdi = v9365;

    // 0x14103e6c3: xor rdi, rsi
    rdi = v9724;

    // 0x14103e6ca: mov rcx, rdi
    rcx = v9735;

    // 0x14103e6d1: mov rdx, rdi
    rdx = v9735;

    // 0x14103e6e5: sub rdx, r14
    rdx = t402;

    // 0x14103e6e8: sub rdx, r15
    rdx = t403;

    // 0x14103e6f5: mov r13, qword ptr [rbp - 0x78]
    r13 = v7614;

    // 0x14103e6f9: mov rdi, r13
    rdi = v9800;

    // 0x14103e6fc: xor rdi, rsi
    rdi = t404;

    // 0x14103e6ff: imul rdi, rsi
    rdi = t405;

    // 0x14103e703: mov rcx, rdi
    rcx = v9811;

    // 0x14103e706: shr rcx, 0x3c
    rcx = t406;

    // 0x14103e70a: mov rax, rdi
    rax = v9811;

    // 0x14103e70d: shr rax, 0x20
    rax = t407;

    // 0x14103e711: shr rax, cl
    rax = t408;

    // 0x14103e71e: add r10, rdx
    r10 = t409;

    // 0x14103e721: xor rax, rdi
    rax = t410;

    // 0x14103e724: imul rax, rsi
    rax = t411;

    // 0x14103e732: mov rdi, r13
    rdi = v9800;

    // 0x14103e735: xor rdi, rdx
    rdi = t412;

    // 0x14103e738: imul rdi, rdx
    rdi = t413;

    // 0x14103e73c: mov rcx, rdi
    rcx = v9872;

    // 0x14103e73f: shr rcx, 0x3c
    rcx = t414;

    // 0x14103e743: mov r8, rdi
    r8 = v9872;

    // 0x14103e746: shr r8, 0x20
    r8 = t415;

    // 0x14103e74a: shr r8, cl
    r8 = t416;

    // 0x14103e74d: xor r8, rdi
    r8 = t417;

    // 0x14103e750: imul r8, rdx
    r8 = t418;

    // 0x14103e754: xor rax, r8
    rax = t419;

    // 0x14103e761: mov rdi, r13
    rdi = v9800;

    // 0x14103e764: xor rdi, rdx
    rdi = t420;

    // 0x14103e767: imul rdi, rdx
    rdi = t421;

    // 0x14103e76b: mov rcx, rdi
    rcx = v9930;

    // 0x14103e76e: shr rcx, 0x3c
    rcx = t422;

    // 0x14103e772: mov r9, rdi
    r9 = v9930;

    // 0x14103e775: shr r9, 0x20
    r9 = t423;

    // 0x14103e779: shr r9, cl
    r9 = t424;

    // 0x14103e786: xor rcx, rax
    rcx = t425;

    // 0x14103e789: xor r9, rdi
    r9 = t426;

    // 0x14103e78c: imul r9, rdx
    r9 = t427;

    // 0x14103e790: xor r9, r8
    r9 = t428;

    // 0x14103e79d: xor rax, r9
    rax = t429;

    // 0x14103e7a0: or rax, rcx
    rax = t430;

    // 0x14103e7ad: mov rdi, r13
    rdi = v9800;

    // 0x14103e7b0: xor rdi, rdx
    rdi = t431;

    // 0x14103e7b3: imul rdi, rdx
    rdi = t432;

    // 0x14103e7b7: mov rcx, rdi
    rcx = v10013;

    // 0x14103e7ba: shr rcx, 0x3c
    rcx = t433;

    // 0x14103e7be: mov r9, rdi
    r9 = v10013;

    // 0x14103e7c1: shr r9, 0x20
    r9 = t434;

    // 0x14103e7c5: shr r9, cl
    r9 = t435;

    // 0x14103e7c8: xor r9, rdi
    r9 = t436;

    // 0x14103e7cb: imul r9, rdx
    r9 = t437;

    // 0x14103e7cf: xor r9, r8
    r9 = t438;

    // 0x14103e7dc: xor rcx, r9
    rcx = t439;

    // 0x14103e7e3: mov r12, qword ptr [rbp - 0x60]
    r12 = v7481;

    // 0x14103e7e7: mov r9d, r12d
    r9 = t440;

    // 0x14103e7ea: and r9b, bl
    r9 = t441;

    // 0x14103e7ed: lea rsi, [r15 + r10]
    rsi = v9599;

    // 0x14103e7f1: add rsi, r14
    rsi = t442;

    // 0x14103e7fe: sub rdi, rsi
    rdi = t443;

    // 0x14103e801: movzx ebx, r9b
    rbx = t444;

    // 0x14103e805: imul rdi, rbx
    rdi = t445;

    // 0x14103e80c: or rcx, rax
    rcx = t446;

    // 0x14103e80f: sete r11b
    r11 = t447;

    // 0x14103e81d: mov rdx, r13
    rdx = v9800;

    // 0x14103e820: xor rdx, r9
    rdx = t448;

    // 0x14103e823: imul rdx, r9
    rdx = t449;

    // 0x14103e827: mov rcx, rdx
    rcx = v10140;

    // 0x14103e82a: shr rcx, 0x3c
    rcx = t450;

    // 0x14103e82e: mov rax, rdx
    rax = v10140;

    // 0x14103e831: shr rax, 0x20
    rax = t451;

    // 0x14103e835: shr rax, cl
    rax = t452;

    // 0x14103e838: and r11d, r12d
    r11 = t453;

    // 0x14103e83b: xor rax, rdx
    rax = t454;

    // 0x14103e83e: imul rax, r9
    rax = t455;

    // 0x14103e842: xor rax, r8
    rax = t456;

    // 0x14103e845: sub rax, r14
    rax = t457;

    // 0x14103e848: sub rax, r15
    rax = t458;

    // 0x14103e84b: sub rax, r10
    rax = v10203;

    // 0x14103e84e: sub rax, rdi
    rax = t459;

    // 0x14103e85b: add rcx, rax
    rcx = t460;

    // 0x14103e85e: add rsi, qword ptr [rbp - 0x48]
    rsi = t461;

    // 0x14103e862: add rsi, rdi
    rsi = t462;

    // 0x14103e86f: add r12, rsi
    r12 = t463;

    // 0x14103e872: imul rcx, r11
    rcx = t464;

    // 0x14103e876: add r12, rcx
    r12 = t465;

    // 0x14103e879: or r11, rbx
    r11 = t466;

    // 0x14103e886: mov r15, qword ptr [rbp - 0x28]
    r15 = v7717;

    // 0x14103e88a: mov rcx, r15
    rcx = v10284;

    // 0x14103e88d: and rcx, rdx
    rcx = t467;

    // 0x14103e890: add rcx, rcx
    rcx = t468;

    // 0x14103e893: add rdx, r15
    rdx = t469;

    // 0x14103e896: mov rax, rdx
    rax = v10303;

    // 0x14103e899: sub rdx, rcx
    rdx = t470;

    // 0x14103e89c: mov rsi, r15
    rsi = v10284;

    // 0x14103e8a9: and rsi, rcx
    rsi = t471;

    // 0x14103e8ac: and rax, rcx
    rax = t472;

    // 0x14103e8af: and rdx, rcx
    rdx = t473;

    // 0x14103e8b2: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v7665;

    // 0x14103e8b9: mov ecx, edi
    rcx = t474;

    // 0x14103e8bb: mov r8, rcx
    r8 = v10349;

    // 0x14103e8be: sub r8, r13
    r8 = t475;

    // 0x14103e8c1: imul r8, r11
    r8 = t476;

    // 0x14103e8c5: add r8, r13
    r8 = t477;

    // 0x14103e8c8: mov r14, r13
    r14 = v9800;

    // 0x14103e8cb: mov r9, r15
    r9 = v10284;

    // 0x14103e8ce: shr r9, 0x26
    r9 = t478;

    // 0x14103e8d2: mov r10, r15
    r10 = v10284;

    // 0x14103e8d5: shr r10, 0x25
    r10 = t479;

    // 0x14103e8d9: and r10d, 0x134e5a
    r10 = t480;

    // 0x14103e8e5: seta bl
    rbx = t481;

    // 0x14103e8e8: or ebx, r10d
    rbx = t482;

    // 0x14103e8ee: mov r13, qword ptr [rbp - 0x68]
    r13 = v7294;

    // 0x14103e8fa: adc r9d, 0
    r9 = t483;

    // 0x14103e8fe: sub r9d, ebx
    r9 = t484;

    // 0x14103e901: add r9d, 0x9a72d
    r9 = t485;

    // 0x14103e908: shl r9, 0x26
    r9 = t486;

    // 0x14103e90c: mov rax, qword ptr [rbp - 0x38]
    rax = v7639;

    // 0x14103e910: sub rdx, rax
    rdx = t487;

    // 0x14103e913: add rdx, r9
    rdx = t488;

    // 0x14103e916: imul rdx, r11
    rdx = t489;

    // 0x14103e91a: add rdx, rax
    rdx = t490;

    // 0x14103e921: mov r8, qword ptr [rbp - 8]
    r8 = v9704;

    // 0x14103e925: or r8, qword ptr [rbp - 0x58]
    r8 = v9576;

    // 0x14103e92d: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7887;

    // 0x14103e934: add rsi, qword ptr [rbp - 0xb8]
    rsi = t491;

    // 0x14103e93b: mov rax, qword ptr [rbp - 0xa8]
    rax = v7399;

    // 0x14103e942: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7730;

    // 0x14103e946: sub rdx, rax
    rdx = t492;

    // 0x14103e949: imul rdx, r8
    rdx = t493;

    // 0x14103e94d: add rax, rdx
    rax = t494;

    // 0x14103e950: sub rsi, rdx
    rsi = t495;

    // 0x14103e95d: add rsi, rdx
    rsi = t496;

    // 0x14103e960: imul rsi, r11
    rsi = t497;

    // 0x14103e964: add rsi, rax
    rsi = t498;

    // 0x14103e96e: mov rax, qword ptr [rbp - 0x88]
    rax = v7401;

    // 0x14103e975: sub rax, rdi
    rax = t499;

    // 0x14103e978: add rax, qword ptr [rbp - 0x90]
    rax = t500;

    // 0x14103e989: add rax, rsi
    rax = t501;

    // 0x14103e98c: imul rax, r11
    rax = t502;

    // 0x14103e990: add rax, rdi
    rax = t503;

    // 0x14103e99a: mov eax, r14d
    rax = t504;

    // 0x14103e99d: mov rdx, rax
    rdx = v10680;

    // 0x14103e9a0: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7678;

    // 0x14103e9a7: sub rdx, rsi
    rdx = v10682;

    // 0x14103e9aa: imul rdx, r11
    rdx = t505;

    // 0x14103e9ae: add rdx, rsi
    rdx = v10694;

    // 0x14103e9b8: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7691;

    // 0x14103e9bf: sub rcx, rdx
    rcx = v10349;

    // 0x14103e9c2: imul rcx, r11
    rcx = t506;

    // 0x14103e9c6: add rcx, rdx
    rcx = v10727;

    // 0x14103e9d0: sub rax, r15
    rax = t507;

    // 0x14103e9d3: imul rax, r11
    rax = t508;

    // 0x14103e9d7: add rax, r15
    rax = t509;

    // 0x14103e9eb: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9351;

    // 0x14103e9ef: xor rax, rdx
    rax = t510;

    // 0x14103e9f2: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7862;

    // 0x14103e9f6: sub rax, rdi
    rax = t511;

    // 0x14103ea03: add rcx, rax
    rcx = t512;

    // 0x14103ea10: xor rax, rdx
    rax = t513;

    // 0x14103ea13: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7578;

    // 0x14103ea17: mov r10, qword ptr [rbp - 0x40]
    r10 = v7652;

    // 0x14103ea1b: add rsi, r10
    rsi = t514;

    // 0x14103ea28: add rdx, rsi
    rdx = t515;

    // 0x14103ea2b: sub rsi, rax
    rsi = t516;

    // 0x14103ea38: add r8, rsi
    r8 = t517;

    // 0x14103ea3b: add rsi, qword ptr [rbp - 0x10]
    rsi = t518;

    // 0x14103ea3f: mov rbx, qword ptr [rbp - 0x20]
    rbx = v9070;

    // 0x14103ea43: imul r8, rbx
    r8 = t519;

    // 0x14103ea47: sub rsi, r8
    rsi = t520;

    // 0x14103ea54: add r9, rsi
    r9 = t521;

    // 0x14103ea57: mov rsi, qword ptr [rbp - 0x70]
    rsi = v9255;

    // 0x14103ea5b: imul r9, rsi
    r9 = t522;

    // 0x14103ea5f: or rsi, rbx
    rsi = t523;

    // 0x14103ea62: imul rcx, rsi
    rcx = t524;

    // 0x14103ea66: add rcx, rdi
    rcx = t525;

    // 0x14103ea70: add r8, rax
    r8 = t526;

    // 0x14103ea7d: add rax, r8
    rax = t527;

    // 0x14103ea80: add rax, r9
    rax = t528;

    // 0x14103ea8a: add rdx, qword ptr [rbp - 0x18]
    rdx = t529;

    // 0x14103ea9f: imul rax, rsi
    rax = t530;

    // 0x14103eab4: imul rdx, rsi
    rdx = t531;

    // 0x14103eac2: add rcx, rdx
    rcx = t532;

    // 0x14103eac5: imul rcx, qword ptr [rbp - 8]
    rcx = t533;

    // 0x14103eaca: sub rdx, rcx
    rdx = t534;

    // 0x14103eacd: mov rsi, rdx
    rsi = v11019;

    // 0x14103eada: add rdx, rsi
    rdx = t535;

    // 0x14103eadd: imul rdx, r11
    rdx = t536;

    // 0x14103eae1: add rax, r10
    rax = t537;

    // 0x14103eae4: add rax, rcx
    rax = t538;

    // 0x14103eae7: add rax, rdx
    rax = t539;

    // 0x14103eaf4: add rcx, rax
    rcx = t540;

    // 0x14103eaf7: add rcx, r12
    rcx = t541;

    // 0x14103eafa: mov r12, r13
    r12 = v10434;

    // 0x14103eb04: pop rbp
    rbp = v6473;

    // 0x140396682: mov rsp, r12
    rsp = v11085;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10365;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10514;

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
    rsi = v10609;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10660;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10698;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10731;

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
    rdx = v10762;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140396692: ret
    rsp = 0x7fff001ff070;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t542;
    *(uint8_t*)0x7fff001fee4e = t543;
    *(uint8_t*)0x7fff001fee4d = t544;
    *(uint8_t*)0x7fff001fee4c = t545;
    *(uint8_t*)0x7fff001fee4b = t546;
    *(uint8_t*)0x7fff001fee4a = t547;
    *(uint8_t*)0x7fff001fee49 = t548;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t549;
    *(uint8_t*)0x7fff001fee76 = t550;
    *(uint8_t*)0x7fff001fee75 = t551;
    *(uint8_t*)0x7fff001fee74 = t552;
    *(uint8_t*)0x7fff001fee73 = t553;
    *(uint8_t*)0x7fff001fee72 = t554;
    *(uint8_t*)0x7fff001fee71 = t555;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t556;
    *(uint8_t*)0x7fff001fee96 = t557;
    *(uint8_t*)0x7fff001fee95 = t558;
    *(uint8_t*)0x7fff001fee94 = t559;
    *(uint8_t*)0x7fff001fee93 = t560;
    *(uint8_t*)0x7fff001fee92 = t561;
    *(uint8_t*)0x7fff001fee91 = t562;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t563;
    *(uint8_t*)0x7fff001feece = t564;
    *(uint8_t*)0x7fff001feecd = t565;
    *(uint8_t*)0x7fff001feecc = t566;
    *(uint8_t*)0x7fff001feecb = t567;
    *(uint8_t*)0x7fff001feeca = t568;
    *(uint8_t*)0x7fff001feec9 = t569;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t570;
    *(uint8_t*)0x7fff001fee26 = t571;
    *(uint8_t*)0x7fff001fee25 = t572;
    *(uint8_t*)0x7fff001fee24 = t573;
    *(uint8_t*)0x7fff001fee23 = t574;
    *(uint8_t*)0x7fff001fee22 = t575;
    *(uint8_t*)0x7fff001fee21 = t576;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t577;
    *(uint8_t*)0x7fff001fef2e = t578;
    *(uint8_t*)0x7fff001fef2d = t579;
    *(uint8_t*)0x7fff001fef2c = t580;
    *(uint8_t*)0x7fff001fef2b = t581;
    *(uint8_t*)0x7fff001fef2a = t582;
    *(uint8_t*)0x7fff001fef29 = t583;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t584;
    *(uint8_t*)0x7fff001fef3e = t585;
    *(uint8_t*)0x7fff001fef3d = t586;
    *(uint8_t*)0x7fff001fef3c = t587;
    *(uint8_t*)0x7fff001fef3b = t588;
    *(uint8_t*)0x7fff001fef3a = t589;
    *(uint8_t*)0x7fff001fef39 = t590;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t591;
    *(uint8_t*)0x7fff001fef46 = t592;
    *(uint8_t*)0x7fff001fef45 = t593;
    *(uint8_t*)0x7fff001fef44 = t594;
    *(uint8_t*)0x7fff001fef43 = t595;
    *(uint8_t*)0x7fff001fef42 = t596;
    *(uint8_t*)0x7fff001fef41 = t597;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t598;
    *(uint8_t*)0x7fff001fef66 = t599;
    *(uint8_t*)0x7fff001fef65 = t600;
    *(uint8_t*)0x7fff001fef64 = t601;
    *(uint8_t*)0x7fff001fef63 = t602;
    *(uint8_t*)0x7fff001fef62 = t603;
    *(uint8_t*)0x7fff001fef61 = t604;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t605;
    *(uint8_t*)0x7fff001fef96 = t606;
    *(uint8_t*)0x7fff001fef95 = t607;
    *(uint8_t*)0x7fff001fef94 = t608;
    *(uint8_t*)0x7fff001fef93 = t609;
    *(uint8_t*)0x7fff001fef92 = t610;
    *(uint8_t*)0x7fff001fef91 = t611;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t612;
    *(uint8_t*)0x7fff001fef9e = t613;
    *(uint8_t*)0x7fff001fef9d = t614;
    *(uint8_t*)0x7fff001fef9c = t615;
    *(uint8_t*)0x7fff001fef9b = t616;
    *(uint8_t*)0x7fff001fef9a = t617;
    *(uint8_t*)0x7fff001fef99 = t618;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t619;
    *(uint8_t*)0x7fff001fefb6 = t620;
    *(uint8_t*)0x7fff001fefb5 = t621;
    *(uint8_t*)0x7fff001fefb4 = t622;
    *(uint8_t*)0x7fff001fefb3 = t623;
    *(uint8_t*)0x7fff001fefb2 = t624;
    *(uint8_t*)0x7fff001fefb1 = t625;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140489047: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f4af8e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f4af9c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141f4afb1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14103df01: push rbp
    *(uint8_t*)0x7fff001fee37 = t598;
    *(uint8_t*)0x7fff001fee36 = t599;
    *(uint8_t*)0x7fff001fee35 = t600;
    *(uint8_t*)0x7fff001fee34 = t601;
    *(uint8_t*)0x7fff001fee33 = t602;
    *(uint8_t*)0x7fff001fee32 = t603;
    *(uint8_t*)0x7fff001fee31 = t604;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14103df31: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t626;
    *(uint8_t*)0x7fff001fed8e = t627;
    *(uint8_t*)0x7fff001fed8d = t628;
    *(uint8_t*)0x7fff001fed8c = t629;
    *(uint8_t*)0x7fff001fed8b = t630;
    *(uint8_t*)0x7fff001fed8a = t631;
    *(uint8_t*)0x7fff001fed89 = t632;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x14103df44: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xf17068b4cf71d870;

    // 0x14103df52: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2851;

    // 0x14103df63: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x4bb3893c92d911c2;

    // 0x14103df70: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t633;
    *(uint8_t*)0x7fff001fed7e = t634;
    *(uint8_t*)0x7fff001fed7d = t635;
    *(uint8_t*)0x7fff001fed7c = t636;
    *(uint8_t*)0x7fff001fed7b = t637;
    *(uint8_t*)0x7fff001fed7a = t638;
    *(uint8_t*)0x7fff001fed79 = t639;
    *(uint64_t*)0x7fff001fed78 = v2891;

    // 0x14103dfc8: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2984;

    // 0x14103dfd3: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x14103dfdc: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t640;
    *(uint8_t*)0x7fff001fedbe = t641;
    *(uint8_t*)0x7fff001fedbd = t642;
    *(uint8_t*)0x7fff001fedbc = t643;
    *(uint8_t*)0x7fff001fedbb = t644;
    *(uint8_t*)0x7fff001fedba = t645;
    *(uint8_t*)0x7fff001fedb9 = t646;
    *(uint64_t*)0x7fff001fedb8 = v3020;

    // 0x14103dfec: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t647;
    *(uint8_t*)0x7fff001fedfe = t648;
    *(uint8_t*)0x7fff001fedfd = t649;
    *(uint8_t*)0x7fff001fedfc = t650;
    *(uint8_t*)0x7fff001fedfb = t651;
    *(uint8_t*)0x7fff001fedfa = t652;
    *(uint8_t*)0x7fff001fedf9 = t653;
    *(uint64_t*)0x7fff001fedf8 = v3045;

    // 0x14103dff8: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3058;

    // 0x14103e004: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t654;
    *(uint8_t*)0x7fff001fed96 = t655;
    *(uint8_t*)0x7fff001fed95 = t656;
    *(uint8_t*)0x7fff001fed94 = t657;
    *(uint8_t*)0x7fff001fed93 = t658;
    *(uint8_t*)0x7fff001fed92 = t659;
    *(uint8_t*)0x7fff001fed91 = t660;
    *(uint64_t*)0x7fff001fed90 = v3071;

    // 0x14103e013: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3084;

    // 0x14103e022: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3097;

    // 0x14103e031: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t661;
    *(uint8_t*)0x7fff001fee16 = t662;
    *(uint8_t*)0x7fff001fee15 = t663;
    *(uint8_t*)0x7fff001fee14 = t664;
    *(uint8_t*)0x7fff001fee13 = t665;
    *(uint8_t*)0x7fff001fee12 = t666;
    *(uint8_t*)0x7fff001fee11 = t667;
    *(uint64_t*)0x7fff001fee10 = v3110;

    // 0x14103e03d: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t668;
    *(uint8_t*)0x7fff001fee0e = t669;
    *(uint8_t*)0x7fff001fee0d = t670;
    *(uint8_t*)0x7fff001fee0c = t671;
    *(uint8_t*)0x7fff001fee0b = t672;
    *(uint8_t*)0x7fff001fee0a = t673;
    *(uint8_t*)0x7fff001fee09 = t674;
    *(uint64_t*)0x7fff001fee08 = v3123;

    // 0x14103e049: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3136;

    // 0x14103e04d: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v3001;

    // 0x14103e0e0: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x54;
    *(uint8_t*)0x7fff001fed9e = 0x4c;
    *(uint8_t*)0x7fff001fed9d = 0xe2;
    *(uint8_t*)0x7fff001fed9c = 0xa7;
    *(uint8_t*)0x7fff001fed9b = 0x18;
    *(uint8_t*)0x7fff001fed9a = 0x85;
    *(uint8_t*)0x7fff001fed99 = 0x83;
    *(uint64_t*)0x7fff001fed98 = v3293;

    // 0x14103e0f1: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v2807;

    // 0x14103e108: mov qword ptr [rsi + rbx], rdx
    *(uint64_t*)0x7fff001fed68 = v3283;

    // 0x14103e133: mov qword ptr [rdx + rbx], rcx
    *(uint64_t*)0x7fff001fed68 = v3332;

    // 0x14103e144: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x47;
    *(uint8_t*)0x7fff001feda6 = 0x2c;
    *(uint8_t*)0x7fff001feda5 = 0x1e;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x48;
    *(uint8_t*)0x7fff001feda2 = 0x83;
    *(uint8_t*)0x7fff001feda1 = 0x41;
    *(uint64_t*)0x7fff001feda0 = v3419;

    // 0x14103e172: mov dword ptr [rdx + rbx], esi
    *(uint32_t*)0x7fff001fed68 = 0x43f4babe;

    // 0x14103e1af: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3525;

    // 0x14103e205: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3268;

    // 0x14103e225: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3692;

    // 0x14103e230: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v2887;

    // 0x14103e245: cmp r8, rdi
    *(bytes<0>*)<sym> = v3605;

    // 0x14103e251: cmp r11, r8
    *(bytes<0>*)<sym> = v3726;

    // 0x14103e254: adc r13d, ecx
    *(bytes<0>*)<sym> = t675;

    // 0x14103e25a: cmp r11, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14103e3c3: mov qword ptr [r15 + rcx], rsi
    *(uint64_t*)0x7fff001fed68 = v4188;

    // 0x14103e3c7: mov qword ptr [rdx + rcx], r13
    *(uint8_t*)0x7fff001fed6f = t676;
    *(uint8_t*)0x7fff001fed6e = t677;
    *(uint8_t*)0x7fff001fed6d = t678;
    *(uint8_t*)0x7fff001fed6c = t679;
    *(uint8_t*)0x7fff001fed6b = t680;
    *(uint8_t*)0x7fff001fed6a = t681;
    *(uint8_t*)0x7fff001fed69 = t682;
    *(uint64_t*)0x7fff001fed68 = v3812;

    // 0x14103e3e2: cmp r10, rax
    *(bytes<0>*)<sym> = t683;

    // 0x14103e3ed: and eax, ebx
    *(bytes<0>*)<sym> = t684;

    // 0x14103e4b1: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4459;

    // 0x14103e4c2: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t685;
    *(uint8_t*)0x7fff001fee1e = t686;
    *(uint8_t*)0x7fff001fee1d = t687;
    *(uint8_t*)0x7fff001fee1c = t688;
    *(uint8_t*)0x7fff001fee1b = t689;
    *(uint8_t*)0x7fff001fee1a = t690;
    *(uint8_t*)0x7fff001fee19 = t691;
    *(uint64_t*)0x7fff001fee18 = v4260;

    // 0x14103e511: cmp r9, rax
    *(bytes<0>*)<sym> = t692;

    // 0x14103e546: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4641;

    // 0x14103e554: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t693;
    *(uint8_t*)0x7fff001fee26 = t694;
    *(uint8_t*)0x7fff001fee25 = t695;
    *(uint8_t*)0x7fff001fee24 = t696;
    *(uint8_t*)0x7fff001fee23 = t697;
    *(uint8_t*)0x7fff001fee22 = t698;
    *(uint8_t*)0x7fff001fee21 = t699;
    *(uint64_t*)0x7fff001fee20 = v4670;

    // 0x14103e57e: cmp r10, rax
    *(bytes<0>*)<sym> = 0xaf30c244b658d2fc;

    // 0x14103e638: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v4737;

    // 0x14103e642: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v4958;

    // 0x14103e683: mov qword ptr [r12 + r13], r11
    *(uint8_t*)0x7fff001fed6f = 0xe4;
    *(uint8_t*)0x7fff001fed6e = 0x72;
    *(uint8_t*)0x7fff001fed6d = 0x33;
    *(uint8_t*)0x7fff001fed6c = 0x93;
    *(uint8_t*)0x7fff001fed6b = 0xbc;
    *(uint8_t*)0x7fff001fed6a = 0xc;
    *(uint8_t*)0x7fff001fed69 = 0xe1;
    *(uint64_t*)0x7fff001fed68 = v3865;

    // 0x14103e69e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdf3cfda08b5c600a;

    // 0x14103e6b2: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v5086;

    // 0x14103e8b9: mov ecx, edi
    *(bytes<0>*)<sym> = t700;

    // 0x14103e8d9: and r10d, 0x134e5a
    *(bytes<0>*)<sym> = t701;

    // 0x14103e8e2: cmp rdx, rax
    *(bytes<0>*)<sym> = t702;

    // 0x14103e8e8: or ebx, r10d
    *(bytes<0>*)<sym> = t703;

    // 0x14103e8eb: cmp rax, rsi
    *(bytes<0>*)<sym> = t704;

    // 0x14103e8f2: mov qword ptr [r13], r12
    *(uint8_t*)0x7fff001fee47 = t705;
    *(uint8_t*)0x7fff001fee46 = t706;
    *(uint8_t*)0x7fff001fee45 = t707;
    *(uint8_t*)0x7fff001fee44 = t708;
    *(uint8_t*)0x7fff001fee43 = t709;
    *(uint8_t*)0x7fff001fee42 = t710;
    *(uint8_t*)0x7fff001fee41 = t711;
    *(uint64_t*)0x7fff001fee40 = v5645;

    // 0x14103e8f6: mov qword ptr [r13 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t712;
    *(uint8_t*)0x7fff001fee4e = t713;
    *(uint8_t*)0x7fff001fee4d = t714;
    *(uint8_t*)0x7fff001fee4c = t715;
    *(uint8_t*)0x7fff001fee4b = t716;
    *(uint8_t*)0x7fff001fee4a = t717;
    *(uint8_t*)0x7fff001fee49 = t718;
    *(uint64_t*)0x7fff001fee48 = v5743;

    // 0x14103e8fa: adc r9d, 0
    *(bytes<0>*)<sym> = t719;

    // 0x14103e8fe: sub r9d, ebx
    *(bytes<0>*)<sym> = t720;

    // 0x14103e901: add r9d, 0x9a72d
    *(bytes<0>*)<sym> = t721;

    // 0x14103e91d: mov qword ptr [r13 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t722;
    *(uint8_t*)0x7fff001fee76 = t723;
    *(uint8_t*)0x7fff001fee75 = t724;
    *(uint8_t*)0x7fff001fee74 = t725;
    *(uint8_t*)0x7fff001fee73 = t726;
    *(uint8_t*)0x7fff001fee72 = t727;
    *(uint8_t*)0x7fff001fee71 = t728;
    *(uint64_t*)0x7fff001fee70 = v5892;

    // 0x14103e929: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v5913;

    // 0x14103e967: mov qword ptr [r13 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t729;
    *(uint8_t*)0x7fff001feece = t730;
    *(uint8_t*)0x7fff001feecd = t731;
    *(uint8_t*)0x7fff001feecc = t732;
    *(uint8_t*)0x7fff001feecb = t733;
    *(uint8_t*)0x7fff001feeca = t734;
    *(uint8_t*)0x7fff001feec9 = t735;
    *(uint64_t*)0x7fff001feec8 = v5987;

    // 0x14103e993: mov qword ptr [r13 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t736;
    *(uint8_t*)0x7fff001fef2e = t737;
    *(uint8_t*)0x7fff001fef2d = t738;
    *(uint8_t*)0x7fff001fef2c = t739;
    *(uint8_t*)0x7fff001fef2b = t740;
    *(uint8_t*)0x7fff001fef2a = t741;
    *(uint8_t*)0x7fff001fef29 = t742;
    *(uint64_t*)0x7fff001fef28 = v6038;

    // 0x14103e99a: mov eax, r14d
    *(bytes<0>*)<sym> = t743;

    // 0x14103e9b1: mov qword ptr [r13 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v6076;

    // 0x14103e9c9: mov qword ptr [r13 + 0x128], rcx
    *(uint64_t*)0x7fff001fef68 = v6109;

    // 0x14103e9da: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t744;
    *(uint8_t*)0x7fff001fefb6 = t745;
    *(uint8_t*)0x7fff001fefb5 = t746;
    *(uint8_t*)0x7fff001fefb4 = t747;
    *(uint8_t*)0x7fff001fefb3 = t748;
    *(uint8_t*)0x7fff001fefb2 = t749;
    *(uint8_t*)0x7fff001fefb1 = t750;
    *(uint64_t*)0x7fff001fefb0 = v6140;

    // 0x14103ea69: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6288;

    // 0x14103ea83: mov qword ptr [r13 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6325;

    // 0x14103ea8e: mov qword ptr [r13 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t751;
    *(uint8_t*)0x7fff001fefee = t752;
    *(uint8_t*)0x7fff001fefed = t753;
    *(uint8_t*)0x7fff001fefec = t754;
    *(uint8_t*)0x7fff001fefeb = t755;
    *(uint8_t*)0x7fff001fefea = t756;
    *(uint8_t*)0x7fff001fefe9 = t757;
    *(uint64_t*)0x7fff001fefe8 = v6344;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v6477;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t758;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v2644;
    *(uint8_t*)0x7fff001ff026 = v2645;
    *(uint8_t*)0x7fff001ff025 = v2646;
    *(uint8_t*)0x7fff001ff024 = v2647;
    *(uint8_t*)0x7fff001ff023 = v2648;
    *(uint8_t*)0x7fff001ff022 = v2649;
    *(uint8_t*)0x7fff001ff021 = v2650;
    *(uint8_t*)0x7fff001ff020 = v2651;
    *(uint8_t*)0x7fff001ff01f = v6149;
    *(uint8_t*)0x7fff001ff01e = v6150;
    *(uint8_t*)0x7fff001ff01d = v6151;
    *(uint8_t*)0x7fff001ff01c = v6152;
    *(uint8_t*)0x7fff001ff01b = v6153;
    *(uint8_t*)0x7fff001ff01a = v6154;
    *(uint8_t*)0x7fff001ff019 = v6155;
    *(uint128_t*)0x7fff001ff018 = v6563;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t759;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2595;
    *(uint8_t*)0x7fff001ff006 = v2596;
    *(uint8_t*)0x7fff001ff005 = v2597;
    *(uint8_t*)0x7fff001ff004 = v2598;
    *(uint8_t*)0x7fff001ff003 = v2599;
    *(uint8_t*)0x7fff001ff002 = v2600;
    *(uint8_t*)0x7fff001ff001 = v2601;
    *(uint8_t*)0x7fff001ff000 = v2602;
    *(uint8_t*)0x7fff001fefff = v2584;
    *(uint8_t*)0x7fff001feffe = v2585;
    *(uint8_t*)0x7fff001feffd = v2586;
    *(uint8_t*)0x7fff001feffc = v2587;
    *(uint8_t*)0x7fff001feffb = v2588;
    *(uint8_t*)0x7fff001feffa = v2589;
    *(uint8_t*)0x7fff001feff9 = v2590;
    *(uint128_t*)0x7fff001feff8 = v6624;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t760;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v6118;
    *(uint8_t*)0x7fff001fefd6 = v6119;
    *(uint8_t*)0x7fff001fefd5 = v6120;
    *(uint8_t*)0x7fff001fefd4 = v6121;
    *(uint8_t*)0x7fff001fefd3 = v6122;
    *(uint8_t*)0x7fff001fefd2 = v6123;
    *(uint8_t*)0x7fff001fefd1 = v6124;
    *(uint8_t*)0x7fff001fefcf = v2524;
    *(uint8_t*)0x7fff001fefce = v2525;
    *(uint8_t*)0x7fff001fefcd = v2526;
    *(uint8_t*)0x7fff001fefcc = v2527;
    *(uint8_t*)0x7fff001fefcb = v2528;
    *(uint8_t*)0x7fff001fefca = v2529;
    *(uint8_t*)0x7fff001fefc9 = v2530;
    *(uint128_t*)0x7fff001fefc8 = v6715;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t761;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2494;
    *(uint8_t*)0x7fff001fefb6 = v2495;
    *(uint8_t*)0x7fff001fefb5 = v2496;
    *(uint8_t*)0x7fff001fefb4 = v2497;
    *(uint8_t*)0x7fff001fefb3 = v2498;
    *(uint8_t*)0x7fff001fefb2 = v2499;
    *(uint8_t*)0x7fff001fefb1 = v2500;
    *(uint8_t*)0x7fff001fefaf = v2483;
    *(uint8_t*)0x7fff001fefae = v2484;
    *(uint8_t*)0x7fff001fefad = v2485;
    *(uint8_t*)0x7fff001fefac = v2486;
    *(uint8_t*)0x7fff001fefab = v2487;
    *(uint8_t*)0x7fff001fefaa = v2488;
    *(uint8_t*)0x7fff001fefa9 = v2489;
    *(uint128_t*)0x7fff001fefa8 = v6776;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t762;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2472;
    *(uint8_t*)0x7fff001fefa6 = v2473;
    *(uint8_t*)0x7fff001fefa5 = v2474;
    *(uint8_t*)0x7fff001fefa4 = v2475;
    *(uint8_t*)0x7fff001fefa3 = v2476;
    *(uint8_t*)0x7fff001fefa2 = v2477;
    *(uint8_t*)0x7fff001fefa1 = v2478;
    *(uint8_t*)0x7fff001fef9f = v6085;
    *(uint8_t*)0x7fff001fef9e = v6086;
    *(uint8_t*)0x7fff001fef9d = v6087;
    *(uint8_t*)0x7fff001fef9c = v6088;
    *(uint8_t*)0x7fff001fef9b = v6089;
    *(uint8_t*)0x7fff001fef9a = v6090;
    *(uint8_t*)0x7fff001fef99 = v6091;
    *(uint128_t*)0x7fff001fef98 = v6807;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t763;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v6047;
    *(uint8_t*)0x7fff001fef96 = v6048;
    *(uint8_t*)0x7fff001fef95 = v6049;
    *(uint8_t*)0x7fff001fef94 = v6050;
    *(uint8_t*)0x7fff001fef93 = v6051;
    *(uint8_t*)0x7fff001fef92 = v6052;
    *(uint8_t*)0x7fff001fef91 = v6053;
    *(uint8_t*)0x7fff001fef8f = v2431;
    *(uint8_t*)0x7fff001fef8e = v2432;
    *(uint8_t*)0x7fff001fef8d = v2433;
    *(uint8_t*)0x7fff001fef8c = v2434;
    *(uint8_t*)0x7fff001fef8b = v2435;
    *(uint8_t*)0x7fff001fef8a = v2436;
    *(uint8_t*)0x7fff001fef89 = v2437;
    *(uint128_t*)0x7fff001fef88 = v6838;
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
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x3d;
    *(uint128_t*)0x7fff001fef68 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001fef55 = 0x7f;
    *(uint8_t*)0x7fff001fef54 = 0xff;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x1f;
    *(uint8_t*)0x7fff001fef51 = 0xf0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t764;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v5996;
    *(uint8_t*)0x7fff001fef36 = v5997;
    *(uint8_t*)0x7fff001fef35 = v5998;
    *(uint8_t*)0x7fff001fef34 = v5999;
    *(uint8_t*)0x7fff001fef33 = v6000;
    *(uint8_t*)0x7fff001fef32 = v6001;
    *(uint8_t*)0x7fff001fef31 = v6002;
    *(uint8_t*)0x7fff001fef2f = v2214;
    *(uint8_t*)0x7fff001fef2e = v2215;
    *(uint8_t*)0x7fff001fef2d = v2216;
    *(uint8_t*)0x7fff001fef2c = v2217;
    *(uint8_t*)0x7fff001fef2b = v2218;
    *(uint8_t*)0x7fff001fef2a = v2219;
    *(uint8_t*)0x7fff001fef29 = v2220;
    *(uint128_t*)0x7fff001fef28 = v7019;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t765;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2184;
    *(uint8_t*)0x7fff001fef06 = v2185;
    *(uint8_t*)0x7fff001fef05 = v2186;
    *(uint8_t*)0x7fff001fef04 = v2187;
    *(uint8_t*)0x7fff001fef03 = v2188;
    *(uint8_t*)0x7fff001fef02 = v2189;
    *(uint8_t*)0x7fff001fef01 = v2190;
    *(uint8_t*)0x7fff001feeff = v2165;
    *(uint8_t*)0x7fff001feefe = v2166;
    *(uint8_t*)0x7fff001feefd = v2167;
    *(uint8_t*)0x7fff001feefc = v2168;
    *(uint8_t*)0x7fff001feefb = v2169;
    *(uint8_t*)0x7fff001feefa = v2170;
    *(uint8_t*)0x7fff001feef9 = v2171;
    *(uint128_t*)0x7fff001feef8 = v7110;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x60;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x4;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t766;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feee7 = v2143;
    *(uint8_t*)0x7fff001feee6 = v2144;
    *(uint8_t*)0x7fff001feee5 = v2145;
    *(uint8_t*)0x7fff001feee4 = v2146;
    *(uint8_t*)0x7fff001feee3 = v2147;
    *(uint8_t*)0x7fff001feee2 = v2148;
    *(uint8_t*)0x7fff001feee1 = v2149;
    *(uint8_t*)0x7fff001feee0 = v2150;
    *(uint8_t*)0x7fff001feedf = v5901;
    *(uint8_t*)0x7fff001feede = v5902;
    *(uint8_t*)0x7fff001feedd = v5903;
    *(uint8_t*)0x7fff001feedc = v5904;
    *(uint8_t*)0x7fff001feedb = v5905;
    *(uint8_t*)0x7fff001feeda = v5906;
    *(uint8_t*)0x7fff001feed9 = v5907;
    *(uint128_t*)0x7fff001feed8 = v7171;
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
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t767;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v5826;
    *(uint8_t*)0x7fff001feeb6 = v5827;
    *(uint8_t*)0x7fff001feeb5 = v5828;
    *(uint8_t*)0x7fff001feeb4 = v5829;
    *(uint8_t*)0x7fff001feeb3 = v5830;
    *(uint8_t*)0x7fff001feeb2 = v5831;
    *(uint8_t*)0x7fff001feeb1 = v5832;
    *(uint8_t*)0x7fff001feeaf = v5815;
    *(uint8_t*)0x7fff001feeae = v5816;
    *(uint8_t*)0x7fff001feead = v5817;
    *(uint8_t*)0x7fff001feeac = v5818;
    *(uint8_t*)0x7fff001feeab = v5819;
    *(uint8_t*)0x7fff001feeaa = v5820;
    *(uint8_t*)0x7fff001feea9 = v5821;
    *(uint128_t*)0x7fff001feea8 = v7262;

    // 0x1423b9281: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feeaf = t768;
    *(uint8_t*)0x7fff001feeae = t769;
    *(uint8_t*)0x7fff001feead = t770;
    *(uint8_t*)0x7fff001feeac = t771;
    *(uint8_t*)0x7fff001feeab = t772;
    *(uint8_t*)0x7fff001feeaa = t773;
    *(uint8_t*)0x7fff001feea9 = t774;
    *(uint64_t*)0x7fff001feea8 = v7317;

    // 0x1423b9292: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff04f = t775;
    *(uint8_t*)0x7fff001ff04e = t776;
    *(uint8_t*)0x7fff001ff04d = t777;
    *(uint8_t*)0x7fff001ff04c = t778;
    *(uint8_t*)0x7fff001ff04b = t779;
    *(uint8_t*)0x7fff001ff04a = t780;
    *(uint8_t*)0x7fff001ff049 = t781;
    *(uint64_t*)0x7fff001ff048 = v7338;

    // 0x14103df01: push rbp
    *(uint8_t*)0x7fff001fee97 = t782;
    *(uint8_t*)0x7fff001fee96 = t783;
    *(uint8_t*)0x7fff001fee95 = t784;
    *(uint8_t*)0x7fff001fee94 = t785;
    *(uint8_t*)0x7fff001fee93 = t786;
    *(uint8_t*)0x7fff001fee92 = t787;
    *(uint8_t*)0x7fff001fee91 = t788;
    *(uint64_t*)0x7fff001fee90 = v6473;

    // 0x14103df31: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fedef = t789;
    *(uint8_t*)0x7fff001fedee = t790;
    *(uint8_t*)0x7fff001feded = t791;
    *(uint8_t*)0x7fff001fedec = t792;
    *(uint8_t*)0x7fff001fedeb = t793;
    *(uint8_t*)0x7fff001fedea = t794;
    *(uint8_t*)0x7fff001fede9 = t795;
    *(uint64_t*)0x7fff001fede8 = v7399;

    // 0x14103df44: cmp r10, rdx
    *(bytes<0>*)<sym> = t796;

    // 0x14103df52: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee88 = v7445;

    // 0x14103df63: cmp r10, rdx
    *(bytes<0>*)<sym> = t797;

    // 0x14103df70: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001feddf = t798;
    *(uint8_t*)0x7fff001fedde = t799;
    *(uint8_t*)0x7fff001feddd = t800;
    *(uint8_t*)0x7fff001feddc = t801;
    *(uint8_t*)0x7fff001feddb = t802;
    *(uint8_t*)0x7fff001fedda = t803;
    *(uint8_t*)0x7fff001fedd9 = t804;
    *(uint64_t*)0x7fff001fedd8 = v7485;

    // 0x14103dfc8: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fee4f = t805;
    *(uint8_t*)0x7fff001fee4e = t806;
    *(uint8_t*)0x7fff001fee4d = t807;
    *(uint8_t*)0x7fff001fee4c = t808;
    *(uint8_t*)0x7fff001fee4b = t809;
    *(uint8_t*)0x7fff001fee4a = t810;
    *(uint8_t*)0x7fff001fee49 = t811;
    *(uint64_t*)0x7fff001fee48 = v7578;

    // 0x14103dfd3: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x7f;
    *(uint8_t*)0x7fff001fee2c = 0xff;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x1f;
    *(uint8_t*)0x7fff001fee29 = 0xee;
    *(uint64_t*)0x7fff001fee28 = v7294;

    // 0x14103dfdc: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fee1f = t812;
    *(uint8_t*)0x7fff001fee1e = t813;
    *(uint8_t*)0x7fff001fee1d = t814;
    *(uint8_t*)0x7fff001fee1c = t815;
    *(uint8_t*)0x7fff001fee1b = t816;
    *(uint8_t*)0x7fff001fee1a = t817;
    *(uint8_t*)0x7fff001fee19 = t818;
    *(uint64_t*)0x7fff001fee18 = v7614;

    // 0x14103dfec: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fee5f = t819;
    *(uint8_t*)0x7fff001fee5e = t820;
    *(uint8_t*)0x7fff001fee5d = t821;
    *(uint8_t*)0x7fff001fee5c = t822;
    *(uint8_t*)0x7fff001fee5b = t823;
    *(uint8_t*)0x7fff001fee5a = t824;
    *(uint8_t*)0x7fff001fee59 = t825;
    *(uint64_t*)0x7fff001fee58 = v7639;

    // 0x14103dff8: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x1;
    *(uint8_t*)0x7fff001fee53 = 0x40;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x3d;
    *(uint64_t*)0x7fff001fee50 = v7652;

    // 0x14103e004: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fedf7 = t826;
    *(uint8_t*)0x7fff001fedf6 = t827;
    *(uint8_t*)0x7fff001fedf5 = t828;
    *(uint8_t*)0x7fff001fedf4 = t829;
    *(uint8_t*)0x7fff001fedf3 = t830;
    *(uint8_t*)0x7fff001fedf2 = t831;
    *(uint8_t*)0x7fff001fedf1 = t832;
    *(uint64_t*)0x7fff001fedf0 = v7665;

    // 0x14103e013: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7678;

    // 0x14103e022: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7691;

    // 0x14103e031: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee77 = t833;
    *(uint8_t*)0x7fff001fee76 = t834;
    *(uint8_t*)0x7fff001fee75 = t835;
    *(uint8_t*)0x7fff001fee74 = t836;
    *(uint8_t*)0x7fff001fee73 = t837;
    *(uint8_t*)0x7fff001fee72 = t838;
    *(uint8_t*)0x7fff001fee71 = t839;
    *(uint64_t*)0x7fff001fee70 = v7704;

    // 0x14103e03d: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee6f = t840;
    *(uint8_t*)0x7fff001fee6e = t841;
    *(uint8_t*)0x7fff001fee6d = t842;
    *(uint8_t*)0x7fff001fee6c = t843;
    *(uint8_t*)0x7fff001fee6b = t844;
    *(uint8_t*)0x7fff001fee6a = t845;
    *(uint8_t*)0x7fff001fee69 = t846;
    *(uint64_t*)0x7fff001fee68 = v7717;

    // 0x14103e049: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v7730;

    // 0x14103e04d: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001fedcf = t847;
    *(uint8_t*)0x7fff001fedce = t848;
    *(uint8_t*)0x7fff001fedcd = t849;
    *(uint8_t*)0x7fff001fedcc = t850;
    *(uint8_t*)0x7fff001fedcb = t851;
    *(uint8_t*)0x7fff001fedca = t852;
    *(uint8_t*)0x7fff001fedc9 = t853;
    *(uint64_t*)0x7fff001fedc8 = v7595;

    // 0x14103e0e0: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fedff = t854;
    *(uint8_t*)0x7fff001fedfe = t855;
    *(uint8_t*)0x7fff001fedfd = t856;
    *(uint8_t*)0x7fff001fedfc = t857;
    *(uint8_t*)0x7fff001fedfb = t858;
    *(uint8_t*)0x7fff001fedfa = t859;
    *(uint8_t*)0x7fff001fedf9 = t860;
    *(uint64_t*)0x7fff001fedf8 = v7887;

    // 0x14103e0f1: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xf0;
    *(uint64_t*)0x7fff001fee08 = v7401;

    // 0x14103e108: mov qword ptr [rsi + rbx], rdx
    *(uint8_t*)0x7fff001fedcf = t861;
    *(uint8_t*)0x7fff001fedce = t862;
    *(uint8_t*)0x7fff001fedcd = t863;
    *(uint8_t*)0x7fff001fedcc = t864;
    *(uint8_t*)0x7fff001fedcb = t865;
    *(uint8_t*)0x7fff001fedca = t866;
    *(uint8_t*)0x7fff001fedc9 = t867;
    *(uint64_t*)0x7fff001fedc8 = v7877;

    // 0x14103e133: mov qword ptr [rdx + rbx], rcx
    *(uint8_t*)0x7fff001fedcf = t868;
    *(uint8_t*)0x7fff001fedce = t869;
    *(uint8_t*)0x7fff001fedcd = t870;
    *(uint8_t*)0x7fff001fedcc = t871;
    *(uint8_t*)0x7fff001fedcb = t872;
    *(uint8_t*)0x7fff001fedca = t873;
    *(uint8_t*)0x7fff001fedc9 = t874;
    *(uint64_t*)0x7fff001fedc8 = v7926;

    // 0x14103e144: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001fee07 = t875;
    *(uint8_t*)0x7fff001fee06 = t876;
    *(uint8_t*)0x7fff001fee05 = t877;
    *(uint8_t*)0x7fff001fee04 = t878;
    *(uint8_t*)0x7fff001fee03 = t879;
    *(uint8_t*)0x7fff001fee02 = t880;
    *(uint8_t*)0x7fff001fee01 = t881;
    *(uint64_t*)0x7fff001fee00 = v8013;

    // 0x14103e163: mov esi, r9d
    *(bytes<0>*)<sym> = t882;

    // 0x14103e166: xor esi, 0xaeb702c9
    *(bytes<0>*)<sym> = t883;

    // 0x14103e16c: add esi, 0x81e66694
    *(bytes<0>*)<sym> = t884;

    // 0x14103e172: mov dword ptr [rdx + rbx], esi
    *(uint8_t*)0x7fff001fedcb = t885;
    *(uint8_t*)0x7fff001fedca = t886;
    *(uint8_t*)0x7fff001fedc9 = t887;
    *(uint32_t*)0x7fff001fedc8 = v8066;

    // 0x14103e1af: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee7f = t888;
    *(uint8_t*)0x7fff001fee7e = t889;
    *(uint8_t*)0x7fff001fee7d = t890;
    *(uint8_t*)0x7fff001fee7c = t891;
    *(uint8_t*)0x7fff001fee7b = t892;
    *(uint8_t*)0x7fff001fee7a = t893;
    *(uint8_t*)0x7fff001fee79 = t894;
    *(uint64_t*)0x7fff001fee78 = v8122;

    // 0x14103e1d5: mov edi, r13d
    *(bytes<0>*)<sym> = t895;

    // 0x14103e1d8: and edi, ebx
    *(bytes<0>*)<sym> = t896;

    // 0x14103e1da: shl edi, 7
    *(bytes<0>*)<sym> = t897;

    // 0x14103e1dd: mov r8d, r13d
    *(bytes<0>*)<sym> = t895;

    // 0x14103e1e0: and r8d, 0x7ff80000
    *(bytes<0>*)<sym> = t898;

    // 0x14103e205: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fee17 = t899;
    *(uint8_t*)0x7fff001fee16 = t900;
    *(uint8_t*)0x7fff001fee15 = t901;
    *(uint8_t*)0x7fff001fee14 = t902;
    *(uint8_t*)0x7fff001fee13 = t903;
    *(uint8_t*)0x7fff001fee12 = t904;
    *(uint8_t*)0x7fff001fee11 = t905;
    *(uint64_t*)0x7fff001fee10 = v7862;

    // 0x14103e20d: and r13d, ebx
    *(bytes<0>*)<sym> = t906;

    // 0x14103e217: and ebx, 0x7f
    *(bytes<0>*)<sym> = t907;

    // 0x14103e21a: shl r13d, 7
    *(bytes<0>*)<sym> = t908;

    // 0x14103e21e: or r13d, ebx
    *(bytes<0>*)<sym> = t909;

    // 0x14103e225: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee87 = t910;
    *(uint8_t*)0x7fff001fee86 = t911;
    *(uint8_t*)0x7fff001fee85 = t912;
    *(uint8_t*)0x7fff001fee84 = t913;
    *(uint8_t*)0x7fff001fee83 = t914;
    *(uint8_t*)0x7fff001fee82 = t915;
    *(uint8_t*)0x7fff001fee81 = t916;
    *(uint64_t*)0x7fff001fee80 = v8298;

    // 0x14103e230: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v7481;

    // 0x14103e245: cmp r8, rdi
    *(bytes<0>*)<sym> = t917;

    // 0x14103e248: adc r13d, 0
    *(bytes<0>*)<sym> = t918;

    // 0x14103e24f: and edi, ecx
    *(bytes<0>*)<sym> = t919;

    // 0x14103e251: cmp r11, r8
    *(bytes<0>*)<sym> = t920;

    // 0x14103e254: adc r13d, ecx
    *(bytes<0>*)<sym> = t921;

    // 0x14103e25a: cmp r11, r10
    *(bytes<0>*)<sym> = t922;

    // 0x14103e25d: sbb r13d, edi
    *(bytes<0>*)<sym> = t923;

    // 0x14103e3c3: mov qword ptr [r15 + rcx], rsi
    *(uint8_t*)0x7fff001fedcf = t924;
    *(uint8_t*)0x7fff001fedce = t925;
    *(uint8_t*)0x7fff001fedcd = t926;
    *(uint8_t*)0x7fff001fedcc = t927;
    *(uint8_t*)0x7fff001fedcb = t928;
    *(uint8_t*)0x7fff001fedca = t929;
    *(uint8_t*)0x7fff001fedc9 = t930;
    *(uint64_t*)0x7fff001fedc8 = v8797;

    // 0x14103e3c7: mov qword ptr [rdx + rcx], r13
    *(uint8_t*)0x7fff001fedcf = t931;
    *(uint8_t*)0x7fff001fedce = t932;
    *(uint8_t*)0x7fff001fedcd = t933;
    *(uint8_t*)0x7fff001fedcc = t934;
    *(uint8_t*)0x7fff001fedcb = t935;
    *(uint8_t*)0x7fff001fedca = t936;
    *(uint8_t*)0x7fff001fedc9 = t937;
    *(uint64_t*)0x7fff001fedc8 = v8421;

    // 0x14103e3e2: cmp r10, rax
    *(bytes<0>*)<sym> = t938;

    // 0x14103e3ed: and eax, ebx
    *(bytes<0>*)<sym> = t939;

    // 0x14103e4a7: mov esi, r10d
    *(bytes<0>*)<sym> = t940;

    // 0x14103e4ae: and esi, r14d
    *(bytes<0>*)<sym> = t941;

    // 0x14103e4b1: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee77 = t942;
    *(uint8_t*)0x7fff001fee76 = t943;
    *(uint8_t*)0x7fff001fee75 = t944;
    *(uint8_t*)0x7fff001fee74 = t945;
    *(uint8_t*)0x7fff001fee73 = t946;
    *(uint8_t*)0x7fff001fee72 = t947;
    *(uint8_t*)0x7fff001fee71 = t948;
    *(uint64_t*)0x7fff001fee70 = v9070;

    // 0x14103e4c2: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee7f = t949;
    *(uint8_t*)0x7fff001fee7e = t950;
    *(uint8_t*)0x7fff001fee7d = t951;
    *(uint8_t*)0x7fff001fee7c = t952;
    *(uint8_t*)0x7fff001fee7b = t953;
    *(uint8_t*)0x7fff001fee7a = t954;
    *(uint8_t*)0x7fff001fee79 = t955;
    *(uint64_t*)0x7fff001fee78 = v8869;

    // 0x14103e511: cmp r9, rax
    *(bytes<0>*)<sym> = t956;

    // 0x14103e51a: movzx eax, sil
    *(bytes<0>*)<sym> = t957;
    *(bytes<0>*)<sym> = t958;

    // 0x14103e543: and r9d, eax
    *(bytes<0>*)<sym> = t959;

    // 0x14103e546: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fee27 = t960;
    *(uint8_t*)0x7fff001fee26 = t961;
    *(uint8_t*)0x7fff001fee25 = t962;
    *(uint8_t*)0x7fff001fee24 = t963;
    *(uint8_t*)0x7fff001fee23 = t964;
    *(uint8_t*)0x7fff001fee22 = t965;
    *(uint8_t*)0x7fff001fee21 = t966;
    *(uint64_t*)0x7fff001fee20 = v9255;

    // 0x14103e554: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee87 = t967;
    *(uint8_t*)0x7fff001fee86 = t968;
    *(uint8_t*)0x7fff001fee85 = t969;
    *(uint8_t*)0x7fff001fee84 = t970;
    *(uint8_t*)0x7fff001fee83 = t971;
    *(uint8_t*)0x7fff001fee82 = t972;
    *(uint8_t*)0x7fff001fee81 = t973;
    *(uint64_t*)0x7fff001fee80 = v9284;

    // 0x14103e57e: cmp r10, rax
    *(bytes<0>*)<sym> = t974;

    // 0x14103e632: mov edi, r15d
    *(bytes<0>*)<sym> = t975;

    // 0x14103e638: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fee47 = t976;
    *(uint8_t*)0x7fff001fee46 = t977;
    *(uint8_t*)0x7fff001fee45 = t978;
    *(uint8_t*)0x7fff001fee44 = t979;
    *(uint8_t*)0x7fff001fee43 = t980;
    *(uint8_t*)0x7fff001fee42 = t981;
    *(uint8_t*)0x7fff001fee41 = t982;
    *(uint64_t*)0x7fff001fee40 = v9351;

    // 0x14103e63c: and edi, edx
    *(bytes<0>*)<sym> = t983;

    // 0x14103e63e: movzx edi, dil
    *(bytes<0>*)<sym> = t984;
    *(bytes<0>*)<sym> = t985;

    // 0x14103e642: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001fee3f = t986;
    *(uint8_t*)0x7fff001fee3e = t987;
    *(uint8_t*)0x7fff001fee3d = t988;
    *(uint8_t*)0x7fff001fee3c = t989;
    *(uint8_t*)0x7fff001fee3b = t990;
    *(uint8_t*)0x7fff001fee3a = t991;
    *(uint8_t*)0x7fff001fee39 = t992;
    *(uint64_t*)0x7fff001fee38 = v9576;

    // 0x14103e683: mov qword ptr [r12 + r13], r11
    *(uint8_t*)0x7fff001fedcf = t993;
    *(uint8_t*)0x7fff001fedce = t994;
    *(uint8_t*)0x7fff001fedcd = t995;
    *(uint8_t*)0x7fff001fedcc = t996;
    *(uint8_t*)0x7fff001fedcb = t997;
    *(uint8_t*)0x7fff001fedca = t998;
    *(uint8_t*)0x7fff001fedc9 = t999;
    *(uint64_t*)0x7fff001fedc8 = v8474;

    // 0x14103e69e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe8ee3a3df1d3c8c2;

    // 0x14103e6b2: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee88 = v9704;

    // 0x14103e7e7: mov r9d, r12d
    *(bytes<0>*)<sym> = t1000;

    // 0x14103e801: movzx ebx, r9b
    *(bytes<0>*)<sym> = t1001;
    *(bytes<0>*)<sym> = t1002;

    // 0x14103e838: and r11d, r12d
    *(bytes<0>*)<sym> = t1003;

    // 0x14103e8b9: mov ecx, edi
    *(bytes<0>*)<sym> = t1004;

    // 0x14103e8d9: and r10d, 0x134e5a
    *(bytes<0>*)<sym> = t1005;

    // 0x14103e8e2: cmp rdx, rax
    *(bytes<0>*)<sym> = t1006;

    // 0x14103e8e8: or ebx, r10d
    *(bytes<0>*)<sym> = t1007;

    // 0x14103e8eb: cmp rax, rsi
    *(bytes<0>*)<sym> = t1008;

    // 0x14103e8f2: mov qword ptr [r13], r12
    *(uint8_t*)0x7fff001feeaf = t1009;
    *(uint8_t*)0x7fff001feeae = t1010;
    *(uint8_t*)0x7fff001feead = t1011;
    *(uint8_t*)0x7fff001feeac = t1012;
    *(uint8_t*)0x7fff001feeab = t1013;
    *(uint8_t*)0x7fff001feeaa = t1014;
    *(uint8_t*)0x7fff001feea9 = t1015;
    *(uint64_t*)0x7fff001feea8 = v10267;

    // 0x14103e8f6: mov qword ptr [r13 + 8], r8
    *(uint8_t*)0x7fff001feeb7 = t1016;
    *(uint8_t*)0x7fff001feeb6 = t1017;
    *(uint8_t*)0x7fff001feeb5 = t1018;
    *(uint8_t*)0x7fff001feeb4 = t1019;
    *(uint8_t*)0x7fff001feeb3 = t1020;
    *(uint8_t*)0x7fff001feeb2 = t1021;
    *(uint8_t*)0x7fff001feeb1 = t1022;
    *(uint64_t*)0x7fff001feeb0 = v10365;

    // 0x14103e8fa: adc r9d, 0
    *(bytes<0>*)<sym> = t1023;

    // 0x14103e8fe: sub r9d, ebx
    *(bytes<0>*)<sym> = t1024;

    // 0x14103e901: add r9d, 0x9a72d
    *(bytes<0>*)<sym> = t1025;

    // 0x14103e91d: mov qword ptr [r13 + 0x30], rdx
    *(uint8_t*)0x7fff001feedf = t1026;
    *(uint8_t*)0x7fff001feede = t1027;
    *(uint8_t*)0x7fff001feedd = t1028;
    *(uint8_t*)0x7fff001feedc = t1029;
    *(uint8_t*)0x7fff001feedb = t1030;
    *(uint8_t*)0x7fff001feeda = t1031;
    *(uint8_t*)0x7fff001feed9 = t1032;
    *(uint64_t*)0x7fff001feed8 = v10514;

    // 0x14103e929: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee8f = t1033;
    *(uint8_t*)0x7fff001fee8e = t1034;
    *(uint8_t*)0x7fff001fee8d = t1035;
    *(uint8_t*)0x7fff001fee8c = t1036;
    *(uint8_t*)0x7fff001fee8b = t990;
    *(uint8_t*)0x7fff001fee8a = t991;
    *(uint8_t*)0x7fff001fee89 = t992;
    *(uint64_t*)0x7fff001fee88 = v10535;

    // 0x14103e967: mov qword ptr [r13 + 0x88], rsi
    *(uint8_t*)0x7fff001fef37 = t1037;
    *(uint8_t*)0x7fff001fef36 = t1038;
    *(uint8_t*)0x7fff001fef35 = t1039;
    *(uint8_t*)0x7fff001fef34 = t1040;
    *(uint8_t*)0x7fff001fef33 = t1041;
    *(uint8_t*)0x7fff001fef32 = t1042;
    *(uint8_t*)0x7fff001fef31 = t1043;
    *(uint64_t*)0x7fff001fef30 = v10609;

    // 0x14103e993: mov qword ptr [r13 + 0xe8], rax
    *(uint8_t*)0x7fff001fef97 = t1044;
    *(uint8_t*)0x7fff001fef96 = t1045;
    *(uint8_t*)0x7fff001fef95 = t1046;
    *(uint8_t*)0x7fff001fef94 = t1047;
    *(uint8_t*)0x7fff001fef93 = t1048;
    *(uint8_t*)0x7fff001fef92 = t1049;
    *(uint8_t*)0x7fff001fef91 = t1050;
    *(uint64_t*)0x7fff001fef90 = v10660;

    // 0x14103e99a: mov eax, r14d
    *(bytes<0>*)<sym> = t1051;

    // 0x14103e9b1: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef9f = t1052;
    *(uint8_t*)0x7fff001fef9e = t1053;
    *(uint8_t*)0x7fff001fef9d = t1054;
    *(uint8_t*)0x7fff001fef9c = t1055;
    *(uint8_t*)0x7fff001fef9b = t1056;
    *(uint8_t*)0x7fff001fef9a = t1057;
    *(uint8_t*)0x7fff001fef99 = t1058;
    *(uint64_t*)0x7fff001fef98 = v10698;

    // 0x14103e9c9: mov qword ptr [r13 + 0x128], rcx
    *(uint8_t*)0x7fff001fefd7 = t1059;
    *(uint8_t*)0x7fff001fefd6 = t1060;
    *(uint8_t*)0x7fff001fefd5 = t1061;
    *(uint8_t*)0x7fff001fefd4 = t1062;
    *(uint8_t*)0x7fff001fefd3 = t1063;
    *(uint8_t*)0x7fff001fefd2 = t1064;
    *(uint8_t*)0x7fff001fefd1 = t1065;
    *(uint64_t*)0x7fff001fefd0 = v10731;

    // 0x14103e9da: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001ff01f = t1066;
    *(uint8_t*)0x7fff001ff01e = t1067;
    *(uint8_t*)0x7fff001ff01d = t1068;
    *(uint8_t*)0x7fff001ff01c = t1069;
    *(uint8_t*)0x7fff001ff01b = t1070;
    *(uint8_t*)0x7fff001ff01a = t1071;
    *(uint8_t*)0x7fff001ff019 = t1072;
    *(uint64_t*)0x7fff001ff018 = v10762;

    // 0x14103ea69: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001ff047 = t1073;
    *(uint8_t*)0x7fff001ff046 = t1074;
    *(uint8_t*)0x7fff001ff045 = t1075;
    *(uint8_t*)0x7fff001ff044 = t1076;
    *(uint8_t*)0x7fff001ff043 = t1077;
    *(uint8_t*)0x7fff001ff042 = t1078;
    *(uint8_t*)0x7fff001ff041 = t1079;
    *(uint64_t*)0x7fff001ff040 = v10910;

    // 0x14103ea83: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff04f = t1080;
    *(uint8_t*)0x7fff001ff04e = t1081;
    *(uint8_t*)0x7fff001ff04d = t1082;
    *(uint8_t*)0x7fff001ff04c = t1083;
    *(uint8_t*)0x7fff001ff04b = t1084;
    *(uint8_t*)0x7fff001ff04a = t1085;
    *(uint8_t*)0x7fff001ff049 = t1086;
    *(uint64_t*)0x7fff001ff048 = v10947;

    // 0x14103ea8e: mov qword ptr [r13 + 0x1a8], rdx
    *(uint8_t*)0x7fff001ff057 = t1087;
    *(uint8_t*)0x7fff001ff056 = t1088;
    *(uint8_t*)0x7fff001ff055 = t1089;
    *(uint8_t*)0x7fff001ff054 = t1090;
    *(uint8_t*)0x7fff001ff053 = t1091;
    *(uint8_t*)0x7fff001ff052 = t1092;
    *(uint8_t*)0x7fff001ff051 = t1093;
    *(uint64_t*)0x7fff001ff050 = v10966;

    // 0x140396685: call 0x14038d18e
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x1;
    *(uint8_t*)0x7fff001feea3 = 0x40;
    *(uint8_t*)0x7fff001feea2 = 0x39;
    *(uint8_t*)0x7fff001feea1 = 0x66;
    *(uint64_t*)0x7fff001feea0 = 0x14039668a;
```
