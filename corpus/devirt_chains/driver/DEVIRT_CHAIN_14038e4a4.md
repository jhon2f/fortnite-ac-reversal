# Devirtualized pseudocode — chain driver_14038e4a4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038e4a4` |
| seed | `0x1b097b95d5fe3f5` |
| insns_emulated | `1623` |
| expected_insns | `1436` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1480 |
| raw mem_writes | 1527 |
| stmts after lifting | 3007 |
| constant-only writes before fold | 1624 |
| constant-only writes after fold  | 1624 |
| byte-stores coalesced | 158 |
| stmts killed by DCE | 1131 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xc7ac1462e6ef78ba
   r13 = 0x8681c1b2370bded3
   rsp = 0x7fff001fee70
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v4123 ^ v4121)
    t2 = (v4125 * v4121)
    t3 = (v4136 >> 0x3c)
    t4 = (v4145 >> 0x20)
    t5 = (v4147 >> (zext<64>(extract<7:0>(v4138)) & 0x3f))
    t6 = (v4154 ^ v4132)
    t7 = (v4170 ^ v4168)
    t8 = (v4172 * v4168)
    t9 = (v4183 >> 0x3c)
   t10 = (v4192 >> 0x20)
   t11 = (v4194 >> (zext<64>(extract<7:0>(v4185)) & 0x3f))
   t12 = (v4161 * v4121)
   t13 = (v4201 ^ v4179)
   t14 = (v4212 * v4168)
   t15 = (v4219 ^ v4208)
   t16 = (v4232 ^ v4230)
   t17 = (v4234 * v4230)
   t18 = (v4245 >> 0x3c)
   t19 = (v4254 >> 0x20)
   t20 = (v4256 >> (zext<64>(extract<7:0>(v4247)) & 0x3f))
   t21 = (v4270 ^ v4223)
   t22 = (v4263 ^ v4241)
   t23 = (v4279 * v4230)
   t24 = (v4286 ^ v4208)
   t25 = (v4297 ^ v4290)
   t26 = (v4299 | v4272)
   t27 = concat(0x0, ((v4357 == 1) ? 0x1 : 0x0))
   t28 = (v4363 ^ v4361)
   t29 = (v4365 * v4361)
   t30 = (v4376 >> 0x3c)
   t31 = (v4385 >> 0x20)
   t32 = (v4387 >> (zext<64>(extract<7:0>(v4378)) & 0x3f))
   t33 = (v4394 ^ v4372)
   t34 = (v4401 * v4361)
   t35 = (v4408 ^ v4208)
   t36 = concat(0x0, ((v4427 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v4433)
   t38 = (v4456 ^ v4454)
   t39 = (v4458 * v4454)
   t40 = (v4469 >> 0x3c)
   t41 = (v4478 >> 0x20)
   t42 = (v4480 >> (zext<64>(extract<7:0>(v4471)) & 0x3f))
   t43 = (v4487 ^ v4465)
   t44 = (v4494 * v4454)
   t45 = (v4501 ^ v4208)
   t46 = (v4512 + v4505)
   t47 = (v4524 ^ v4522)
   t48 = (v4526 * v4522)
   t49 = (v4537 >> 0x3c)
   t50 = (v4546 >> 0x20)
   t51 = (v4548 >> (zext<64>(extract<7:0>(v4539)) & 0x3f))
   t52 = (v4564 ^ v4562)
   t53 = (v4566 * v4562)
   t54 = (v4577 >> 0x3c)
   t55 = (v4586 >> 0x20)
   t56 = (v4588 >> (zext<64>(extract<7:0>(v4579)) & 0x3f))
   t57 = (v4555 ^ v4533)
   t58 = (v4602 * v4522)
   t59 = (v4595 ^ v4573)
   t60 = (v4613 * v4562)
   t61 = (v4620 ^ v4609)
   t62 = (v4631 ^ v4624)
   t63 = (v4655 ^ v4653)
   t64 = (v4657 * v4653)
   t65 = (v4668 >> 0x3c)
   t66 = (v4677 >> 0x20)
   t67 = (v4679 >> (zext<64>(extract<7:0>(v4670)) & 0x3f))
   t68 = (v4686 ^ v4664)
   t69 = (v4693 * v4653)
   t70 = (v4700 ^ v4609)
   t71 = (v4711 ^ v4704)
   t72 = (v4743 * v4441)
   t73 = -(v4751)
   t74 = (v4796 + v4788)
   t75 = (v4810 | v4720)
   t76 = concat(0x361, ((v4817 == 1) ? 0x1 : 0x0))
   t77 = (v4823 ^ v4821)
   t78 = (v4825 * v4821)
   t79 = (v4836 >> 0x3c)
   t80 = (v4845 >> 0x20)
   t81 = (v4847 >> (zext<64>(extract<7:0>(v4838)) & 0x3f))
   t82 = (v4854 ^ v4832)
   t83 = (v4861 * v4821)
   t84 = (v4868 ^ v4609)
   t85 = (v4886 ^ v4879)
   t86 = concat(0x0, ((v4900 == 1) ? 0x1 : 0x0))
   t87 = (v4921 ^ v4919)
   t88 = (v4923 * v4919)
   t89 = (v4934 >> 0x3c)
   t90 = (v4943 >> 0x20)
   t91 = (v4945 >> (zext<64>(extract<7:0>(v4936)) & 0x3f))
   t92 = (v4952 ^ v4930)
   t93 = (v4977 * v4919)
   t94 = (v4984 ^ v4609)
   t95 = (v4788 + v4988)
   t96 = (v5016 + v5008)
   t97 = (v5028 ^ v5026)
   t98 = (v5030 * v5026)
   t99 = (v5041 >> 0x3c)
  t100 = (v5050 >> 0x20)
  t101 = (v5052 >> (zext<64>(extract<7:0>(v5043)) & 0x3f))
  t102 = (v5068 ^ v5066)
  t103 = (v5070 * v5066)
  t104 = (v5081 >> 0x3c)
  t105 = (v5090 >> 0x20)
  t106 = (v5092 >> (zext<64>(extract<7:0>(v5083)) & 0x3f))
  t107 = (v5059 ^ v5037)
  t108 = (v5106 * v5026)
  t109 = (v5099 ^ v5077)
  t110 = (v5117 * v5066)
  t111 = (v5124 ^ v5113)
  t112 = (v5135 ^ v5128)
  t113 = (v5146 ^ v5144)
  t114 = (v5148 * v5144)
  t115 = (v5159 >> 0x3c)
  t116 = (v5168 >> 0x20)
  t117 = (v5170 >> (zext<64>(extract<7:0>(v5161)) & 0x3f))
  t118 = (v5177 ^ v5155)
  t119 = (v5184 * v5144)
  t120 = (v5191 ^ v5113)
  t121 = (v5202 ^ v5195)
  t122 = (v5241 + v5249)
  t123 = (v5204 | v5137)
  t124 = concat(extract<63:8>(v5137), ((v5281 == 1) ? 0x1 : 0x0))
  t125 = (v5287 ^ v5285)
  t126 = (v5289 * v5285)
  t127 = (v5300 >> 0x3c)
  t128 = (v5309 >> 0x20)
  t129 = (v5311 >> (zext<64>(extract<7:0>(v5302)) & 0x3f))
  t130 = (v5318 ^ v5296)
  t131 = (v5325 * v5285)
  t132 = concat(extract<63:8>(v5137), 0x0)
  t133 = (v5332 ^ v5113)
  t134 = concat(0x0, ((v5365 == 1) ? 0x1 : 0x0))
  t135 = (v3309 ^ v5386)
  t136 = (v5388 * v5386)
  t137 = (v5399 >> 0x3c)
  t138 = (v5408 >> 0x20)
  t139 = (v5410 >> (zext<64>(extract<7:0>(v5401)) & 0x3f))
  t140 = (v5417 ^ v5395)
  t141 = (v5433 * v5386)
  t142 = (v5440 ^ v5113)
  t143 = (v4788 + v5444)
  t144 = (v5477 + v5469)
  t145 = (v5547 + v4788)
  t146 = (v5611 + v5603)
  t147 = (v5641 + v4751)
  t148 = (v5699 - v5706)
  t149 = (v5716 + v5708)
  t150 = (v5749 | v4713)
  t151 = (v5760 - v5762)
  t152 = (v5751 | v4633)
  t153 = concat(extract<63:8>(v5741), ((v5808 == 0) ? 0x1 : 0x0))
  t154 = concat(extract<63:8>(v5741), (((v5808 == 0) ? 0x1 : 0x0) | 0x1))
  t155 = concat(extract<63:8>(v5741), ((((v5808 == 0) ? 0x1 : 0x0) | 0x1) & 0xa3))
  t156 = zext<?>(v5857)
  t157 = (v5867 * v5764)
  t158 = (v5874 + v5762)
  t159 = (v5992 + v5984)
  t160 = (v6091 + v4988)
  t161 = (v6162 * v4434)
  t162 = -(v6170)
  t163 = (v6182 + v6174)
  t164 = (v6198 + v6204)
  t165 = (v6232 + v6224)
  t166 = (v6246 + v6170)
  t167 = (v6286 + v6278)
  t168 = (v6288 + v5687)
  t169 = (v6461 + v6453)
  t170 = (v6453 + v5878)
  t171 = (v7824 ^ v7820)
  t172 = (v7826 * v7820)
  t173 = (v7837 >> 0x3c)
  t174 = (v7846 >> 0x20)
  t175 = (v7848 >> (zext<64>(extract<7:0>(v7839)) & 0x3f))
  t176 = (v7855 ^ v7833)
  t177 = (v7881 * v7820)
  t178 = (v7894 ^ v7892)
  t179 = (v7896 * v7892)
  t180 = (v7907 >> 0x3c)
  t181 = (v7916 >> 0x20)
  t182 = (v7918 >> (zext<64>(extract<7:0>(v7909)) & 0x3f))
  t183 = (v7925 ^ v7903)
  t184 = (v7932 * v7892)
  t185 = (v7888 ^ v7939)
  t186 = (v7950 ^ v7943)
  t187 = (v7961 ^ v7959)
  t188 = (v7963 * v7959)
  t189 = (v7974 >> 0x3c)
  t190 = (v7983 >> 0x20)
  t191 = (v7985 >> (zext<64>(extract<7:0>(v7976)) & 0x3f))
  t192 = (v7992 ^ v7970)
  t193 = (v7999 * v7959)
  t194 = (v8006 ^ v7939)
  t195 = (v8017 ^ v8010)
  t196 = (v8019 | v7952)
  t197 = concat(0x0, ((v8078 == 1) ? 0x1 : 0x0))
  t198 = (v8095 ^ v8093)
  t199 = (v8097 * v8093)
  t200 = (v8108 >> 0x3c)
  t201 = (v8117 >> 0x20)
  t202 = (v8119 >> (zext<64>(extract<7:0>(v8110)) & 0x3f))
  t203 = (v8126 ^ v8104)
  t204 = (v8145 * v8093)
  t205 = (v8152 ^ v7939)
  t206 = (v8163 ^ v8156)
  t207 = concat(0x0, ((v8177 == 1) ? 0x1 : 0x0))
  t208 = (v8196 ^ v8194)
  t209 = (v8198 * v8194)
  t210 = (v8209 >> 0x3c)
  t211 = (v8218 >> 0x20)
  t212 = (v8220 >> (zext<64>(extract<7:0>(v8211)) & 0x3f))
  t213 = zext<?>(v8243)
  t214 = (v8227 ^ v8205)
  t215 = (v8262 * v8194)
  t216 = (v8275 ^ v8273)
  t217 = (v8277 * v8273)
  t218 = (v8288 >> 0x3c)
  t219 = (v8297 >> 0x20)
  t220 = (v8299 >> (zext<64>(extract<7:0>(v8290)) & 0x3f))
  t221 = (v8269 ^ v7939)
  t222 = (v8306 ^ v8284)
  t223 = (v8331 * v8273)
  t224 = (v8344 ^ v8342)
  t225 = (v8346 * v8342)
  t226 = (v8357 >> 0x3c)
  t227 = (v8366 >> 0x20)
  t228 = (v8368 >> (zext<64>(extract<7:0>(v8359)) & 0x3f))
  t229 = (v8375 ^ v8353)
  t230 = (v8382 * v8342)
  t231 = (v8389 ^ v8338)
  t232 = (v8400 ^ v8393)
  t233 = (v8411 ^ v8409)
  t234 = (v8413 * v8409)
  t235 = (v8424 >> 0x3c)
  t236 = (v8433 >> 0x20)
  t237 = (v8435 >> (zext<64>(extract<7:0>(v8426)) & 0x3f))
  t238 = (v8442 ^ v8420)
  t239 = (v8449 * v8409)
  t240 = (v8456 ^ v8338)
  t241 = (v8467 ^ v8460)
  t242 = (v8484 + v8313)
  t243 = (v8486 + v8480)
  t244 = (v8494 * v8244)
  t245 = (v8480 - v8502)
  t246 = (v8547 + v8539)
  t247 = (v8469 | v8402)
  t248 = concat(extract<63:8>(v8402), ((v8568 == 1) ? 0x1 : 0x0))
  t249 = (v8574 ^ v8572)
  t250 = (v8576 * v8572)
  t251 = (v8587 >> 0x3c)
  t252 = (v8596 >> 0x20)
  t253 = (v8598 >> (zext<64>(extract<7:0>(v8589)) & 0x3f))
  t254 = (v8605 ^ v8583)
  t255 = (v8612 * v8572)
  t256 = concat(0x0, (0x1 & ((v8568 == 1) ? 0x1 : 0x0)))
  t257 = (v8619 ^ v8338)
  t258 = concat(0x0, ((v8652 == 1) ? 0x1 : 0x0))
  t259 = (v8660 ^ v8658)
  t260 = (v8662 * v8658)
  t261 = (v8673 >> 0x3c)
  t262 = (v8682 >> 0x20)
  t263 = (v8684 >> (zext<64>(extract<7:0>(v8675)) & 0x3f))
  t264 = zext<?>(v8699)
  t265 = zext<?>(v8702)
  t266 = (v8691 ^ v8669)
  t267 = (v8721 * v8658)
  t268 = (v8728 ^ v8338)
  t269 = (v8539 + v8732)
  t270 = (v8739 - v8561)
  t271 = (v8762 + v8754)
  t272 = (v8764 * v8703)
  t273 = (v8741 + v8772)
  t274 = (v8789 - v8776)
  t275 = (v8799 + v8791)
  t276 = (v8811 ^ v8809)
  t277 = (v8813 * v8809)
  t278 = (v8824 >> 0x3c)
  t279 = (v8833 >> 0x20)
  t280 = (v8835 >> (zext<64>(extract<7:0>(v8826)) & 0x3f))
  t281 = (v8842 ^ v8820)
  t282 = (v8858 ^ v8856)
  t283 = (v8860 * v8856)
  t284 = (v8871 >> 0x3c)
  t285 = (v8880 >> 0x20)
  t286 = (v8882 >> (zext<64>(extract<7:0>(v8873)) & 0x3f))
  t287 = (v8849 * v8809)
  t288 = (v8889 ^ v8867)
  t289 = (v8900 * v8856)
  t290 = (v8907 ^ v8896)
  t291 = concat(0x0, ((v8961 == 1) ? 0x1 : 0x0))
  t292 = (v8967 ^ v8965)
  t293 = (v8969 * v8965)
  t294 = (v8980 >> 0x3c)
  t295 = (v8989 >> 0x20)
  t296 = (v8991 >> (zext<64>(extract<7:0>(v8982)) & 0x3f))
  t297 = zext<?>(v9005)
  t298 = (v8998 ^ v8976)
  t299 = (v9013 * v8965)
  t300 = (v9020 ^ v8896)
  t301 = concat(0x0, ((v9046 == 1) ? 0x1 : 0x0))
  t302 = (v9052 ^ v9050)
  t303 = (v9056 * v9050)
  t304 = (v9067 >> 0x3c)
  t305 = (v9076 >> 0x20)
  t306 = (v9078 >> (zext<64>(extract<7:0>(v9069)) & 0x3f))
  t307 = (v9085 ^ v9063)
  t308 = (v9109 * v9050)
  t309 = (v9116 ^ v8896)
  t310 = concat(0x0, ((v9142 == 1) ? 0x1 : 0x0))
  t311 = zext<?>(v9146)
  t312 = zext<?>(v9154)
  t313 = (v9054 ^ v9162)
  t314 = (v9164 * v9162)
  t315 = (v9175 >> 0x3c)
  t316 = (v9184 >> 0x20)
  t317 = (v9186 >> (zext<64>(extract<7:0>(v9177)) & 0x3f))
  t318 = (v9193 ^ v9171)
  t319 = (v9200 * v9162)
  t320 = (v9207 ^ v8896)
  t321 = (v8539 + v9211)
  t322 = (v9218 - v8561)
  t323 = (v9226 - v8772)
  t324 = (v9234 - v8935)
  t325 = (v9250 + v9242)
  t326 = (v9262 + v9260)
  t327 = (v9264 + v8502)
  t328 = (v9272 + v8776)
  t329 = (v9280 + v8935)
  t330 = (v9252 * v9155)
  t331 = (v9288 + v9300)
  t332 = (v9302 + v9296)
  t333 = (v9329 | v9331)
  t334 = (v9347 | v8073)
  t335 = concat(0x0, ((v9354 == 0) ? 0x1 : 0x0))
  t336 = (v9358 - v9260)
  t337 = (v9378 * v9380)
  t338 = (v9380 * v9360)
  t339 = (v9390 - v9386)
  t340 = (v9386 + v9400)
  t341 = (v8732 - v9404)
  t342 = (v9414 + v9406)
  t343 = (v9416 * v8703)
  t344 = (v9360 - v9386)
  t345 = (v9428 - v9400)
  t346 = (v9211 - v8313)
  t347 = (v9452 + v9444)
  t348 = zext<?>(v9462)
  t349 = (v9463 | v9333)
  t350 = (v9372 - v9382)
  t351 = (v9485 + v9477)
  t352 = (v9487 * v9333)
  t353 = (v9477 - v9495)
  t354 = (v9507 + v9499)
  t355 = (v9499 - v9519)
  t356 = (v9523 + v9376)
  t357 = (v9436 - v9424)
  t358 = (v9539 * v9155)
  t359 = (v9454 * v9155)
  t360 = (v9531 * v9155)
  t361 = (v9155 | v9517)
  t362 = (v9577 * v9470)
  t363 = (v9583 - v9579)
  t364 = (v9579 + v6433)
  t365 = (v9603 + v9601)
  t366 = (v9585 * v9570)
  t367 = (v9605 + v9613)
  t368 = (v9678 - v9699)
  t369 = (v9701 + v9671)
  t370 = (v9717 + v9709)
  t371 = (v9719 * v9570)
  t372 = (v9727 + v9699)
  t373 = (v9752 - v9759)
  t374 = (v9769 + v9761)
  t375 = (v9771 * v9570)
  t376 = (v9779 + v9759)
  t377 = (v9806 * v9470)
  t378 = (v9804 + v9814)
  t379 = (v9820 - v9814)
  t380 = (v9836 * v9570)
  t381 = (v9844 + v9828)
  t382 = (v9867 - v9869)
  t383 = (v9871 * v9570)
  t384 = (v9879 + v9869)
  t385 = (v9404 + v9902)
  t386 = (v9904 + v9424)
  t387 = (v9920 + v9912)
  t388 = (v9922 + v9547)
  t389 = (v9949 + v9902)
  t390 = (v9959 + v9951)
  t391 = (v9961 + v9551)
  t392 = (v9988 + v9382)
  t393 = (v9990 + v9495)
  t394 = (v9998 + v9519)
  t395 = (v10006 + v9555)
  t396 = (v10024 + v10022)
  t397 = (v10026 + v9310)
  t398 = extract<63:56>(v2048)
  t399 = extract<55:48>(v2048)
  t400 = extract<47:40>(v2048)
  t401 = extract<39:32>(v2048)
  t402 = extract<31:24>(v2048)
  t403 = extract<23:16>(v2048)
  t404 = extract<15:8>(v2048)
  t405 = extract<63:56>(v2050)
  t406 = extract<55:48>(v2050)
  t407 = extract<47:40>(v2050)
  t408 = extract<39:32>(v2050)
  t409 = extract<31:24>(v2050)
  t410 = extract<23:16>(v2050)
  t411 = extract<15:8>(v2050)
  t412 = extract<63:56>(v2054)
  t413 = extract<55:48>(v2054)
  t414 = extract<47:40>(v2054)
  t415 = extract<39:32>(v2054)
  t416 = extract<31:24>(v2054)
  t417 = extract<23:16>(v2054)
  t418 = extract<15:8>(v2054)
  t419 = extract<63:56>(v2058)
  t420 = extract<55:48>(v2058)
  t421 = extract<47:40>(v2058)
  t422 = extract<39:32>(v2058)
  t423 = extract<31:24>(v2058)
  t424 = extract<23:16>(v2058)
  t425 = extract<15:8>(v2058)
  t426 = extract<63:56>(v2056)
  t427 = extract<55:48>(v2056)
  t428 = extract<47:40>(v2056)
  t429 = extract<39:32>(v2056)
  t430 = extract<31:24>(v2056)
  t431 = extract<23:16>(v2056)
  t432 = extract<15:8>(v2056)
  t433 = extract<63:56>(v2051)
  t434 = extract<55:48>(v2051)
  t435 = extract<47:40>(v2051)
  t436 = extract<39:32>(v2051)
  t437 = extract<31:24>(v2051)
  t438 = extract<23:16>(v2051)
  t439 = extract<15:8>(v2051)
  t440 = extract<63:56>(v2053)
  t441 = extract<55:48>(v2053)
  t442 = extract<47:40>(v2053)
  t443 = extract<39:32>(v2053)
  t444 = extract<31:24>(v2053)
  t445 = extract<23:16>(v2053)
  t446 = extract<15:8>(v2053)
  t447 = extract<63:56>(v2055)
  t448 = extract<55:48>(v2055)
  t449 = extract<47:40>(v2055)
  t450 = extract<39:32>(v2055)
  t451 = extract<31:24>(v2055)
  t452 = extract<23:16>(v2055)
  t453 = extract<15:8>(v2055)
  t454 = extract<63:56>(v2057)
  t455 = extract<55:48>(v2057)
  t456 = extract<47:40>(v2057)
  t457 = extract<39:32>(v2057)
  t458 = extract<31:24>(v2057)
  t459 = extract<23:16>(v2057)
  t460 = extract<15:8>(v2057)
  t461 = extract<63:56>(v2403)
  t462 = extract<55:48>(v2403)
  t463 = extract<47:40>(v2403)
  t464 = extract<39:32>(v2403)
  t465 = extract<31:24>(v2403)
  t466 = extract<23:16>(v2403)
  t467 = extract<15:8>(v2403)
  t468 = extract<63:56>(v2059)
  t469 = extract<55:48>(v2059)
  t470 = extract<47:40>(v2059)
  t471 = extract<39:32>(v2059)
  t472 = extract<31:24>(v2059)
  t473 = extract<23:16>(v2059)
  t474 = extract<15:8>(v2059)
  t475 = extract<63:56>(v2049)
  t476 = extract<55:48>(v2049)
  t477 = extract<47:40>(v2049)
  t478 = extract<39:32>(v2049)
  t479 = extract<31:24>(v2049)
  t480 = extract<23:16>(v2049)
  t481 = extract<15:8>(v2049)
  t482 = extract<63:56>(v3296)
  t483 = extract<55:48>(v3296)
  t484 = extract<47:40>(v3296)
  t485 = extract<39:32>(v3296)
  t486 = extract<31:24>(v3296)
  t487 = extract<23:16>(v3296)
  t488 = extract<15:8>(v3296)
  t489 = extract<63:56>(v3313)
  t490 = extract<55:48>(v3313)
  t491 = extract<47:40>(v3313)
  t492 = extract<39:32>(v3313)
  t493 = extract<31:24>(v3313)
  t494 = extract<23:16>(v3313)
  t495 = extract<15:8>(v3313)
  t496 = (v4412 - v4419)
  t497 = (extract<31:0>(v4431) & extract<31:0>(v4359))
  t498 = extract<63:56>(v4434)
  t499 = extract<55:48>(v4434)
  t500 = extract<47:40>(v4434)
  t501 = extract<39:32>(v4434)
  t502 = extract<31:24>(v4433)
  t503 = extract<23:16>(v4433)
  t504 = extract<15:8>(v4433)
  t505 = extract<63:56>(v4633)
  t506 = extract<55:48>(v4633)
  t507 = extract<47:40>(v4633)
  t508 = extract<39:32>(v4633)
  t509 = extract<31:24>(v4633)
  t510 = extract<23:16>(v4633)
  t511 = extract<15:8>(v4633)
  t512 = extract<63:56>(v4713)
  t513 = extract<55:48>(v4713)
  t514 = extract<47:40>(v4713)
  t515 = extract<39:32>(v4713)
  t516 = extract<31:24>(v4713)
  t517 = extract<23:16>(v4713)
  t518 = extract<15:8>(v4713)
  t519 = extract<63:56>(v4751)
  t520 = extract<55:48>(v4751)
  t521 = extract<47:40>(v4751)
  t522 = extract<39:32>(v4751)
  t523 = extract<31:24>(v4751)
  t524 = extract<23:16>(v4751)
  t525 = extract<15:8>(v4751)
  t526 = extract<63:56>(v4895)
  t527 = extract<55:48>(v4895)
  t528 = extract<47:40>(v4895)
  t529 = extract<39:32>(v4895)
  t530 = extract<31:24>(v4895)
  t531 = extract<23:16>(v4895)
  t532 = extract<15:8>(v4895)
  t533 = extract<63:56>(v4988)
  t534 = extract<55:48>(v4988)
  t535 = extract<47:40>(v4988)
  t536 = extract<39:32>(v4988)
  t537 = extract<31:24>(v4988)
  t538 = extract<23:16>(v4988)
  t539 = extract<15:8>(v4988)
  t540 = (v5343 - v5350)
  t541 = extract<63:56>(v5687)
  t542 = extract<55:48>(v5687)
  t543 = extract<47:40>(v5687)
  t544 = extract<39:32>(v5687)
  t545 = extract<31:24>(v5687)
  t546 = extract<23:16>(v5687)
  t547 = extract<15:8>(v5687)
  t548 = extract<63:56>(v5741)
  t549 = extract<55:48>(v5741)
  t550 = extract<47:40>(v5741)
  t551 = extract<39:32>(v5741)
  t552 = extract<31:24>(v5741)
  t553 = extract<23:16>(v5741)
  t554 = extract<15:8>(v5741)
  t555 = ((((v5808 == 0) ? 0x1 : 0x0) | 0x1) & 0xa3)
  t556 = zext<?>(v5856)
  t557 = extract<63:56>(v5878)
  t558 = extract<55:48>(v5878)
  t559 = extract<47:40>(v5878)
  t560 = extract<39:32>(v5878)
  t561 = extract<31:24>(v5878)
  t562 = extract<23:16>(v5878)
  t563 = extract<15:8>(v5878)
  t564 = extract<63:56>(v6314)
  t565 = extract<55:48>(v6314)
  t566 = extract<47:40>(v6314)
  t567 = extract<39:32>(v6314)
  t568 = extract<31:24>(v6314)
  t569 = extract<23:16>(v6314)
  t570 = extract<15:8>(v6314)
  t571 = extract<63:56>(v6463)
  t572 = extract<55:48>(v6463)
  t573 = extract<47:40>(v6463)
  t574 = extract<39:32>(v6463)
  t575 = extract<31:24>(v6463)
  t576 = extract<23:16>(v6463)
  t577 = extract<15:8>(v6463)
  t578 = extract<63:56>(v6482)
  t579 = extract<55:48>(v6482)
  t580 = extract<47:40>(v6482)
  t581 = extract<39:32>(v6482)
  t582 = extract<31:24>(v6482)
  t583 = extract<23:16>(v6482)
  t584 = extract<15:8>(v6482)
  t585 = extract<63:56>(v6599)
  t586 = extract<55:48>(v6599)
  t587 = extract<47:40>(v6599)
  t588 = extract<39:32>(v6599)
  t589 = extract<31:24>(v6599)
  t590 = extract<23:16>(v6599)
  t591 = extract<15:8>(v6599)
  t592 = extract<63:56>(v6612)
  t593 = extract<55:48>(v6612)
  t594 = extract<47:40>(v6612)
  t595 = extract<39:32>(v6612)
  t596 = extract<31:24>(v6612)
  t597 = extract<23:16>(v6612)
  t598 = extract<15:8>(v6612)
  t599 = extract<63:56>(v6625)
  t600 = extract<55:48>(v6625)
  t601 = extract<47:40>(v6625)
  t602 = extract<39:32>(v6625)
  t603 = extract<31:24>(v6625)
  t604 = extract<23:16>(v6625)
  t605 = extract<15:8>(v6625)
  t606 = extract<63:56>(v6638)
  t607 = extract<55:48>(v6638)
  t608 = extract<47:40>(v6638)
  t609 = extract<39:32>(v6638)
  t610 = extract<31:24>(v6638)
  t611 = extract<23:16>(v6638)
  t612 = extract<15:8>(v6638)
  t613 = extract<63:56>(v6664)
  t614 = extract<55:48>(v6664)
  t615 = extract<47:40>(v6664)
  t616 = extract<39:32>(v6664)
  t617 = extract<31:24>(v6664)
  t618 = extract<23:16>(v6664)
  t619 = extract<15:8>(v6664)
  t620 = extract<63:56>(v8073)
  t621 = extract<55:48>(v8073)
  t622 = extract<47:40>(v8073)
  t623 = extract<39:32>(v8073)
  t624 = extract<31:24>(v8073)
  t625 = extract<23:16>(v8073)
  t626 = extract<15:8>(v8073)
  t627 = extract<63:56>(v8172)
  t628 = extract<55:48>(v8172)
  t629 = extract<47:40>(v8172)
  t630 = extract<39:32>(v8172)
  t631 = extract<31:24>(v8172)
  t632 = extract<23:16>(v8172)
  t633 = extract<15:8>(v8172)
  t634 = (extract<31:0>(v8192) & extract<31:0>(v8091))
  t635 = extract<63:56>(v8244)
  t636 = extract<55:48>(v8244)
  t637 = extract<47:40>(v8244)
  t638 = extract<39:32>(v8244)
  t639 = extract<31:24>(v8243)
  t640 = extract<23:16>(v8243)
  t641 = extract<15:8>(v8243)
  t642 = extract<63:56>(v8313)
  t643 = extract<55:48>(v8313)
  t644 = extract<47:40>(v8313)
  t645 = extract<39:32>(v8313)
  t646 = extract<31:24>(v8313)
  t647 = extract<23:16>(v8313)
  t648 = extract<15:8>(v8313)
  t649 = extract<63:56>(v8502)
  t650 = extract<55:48>(v8502)
  t651 = extract<47:40>(v8502)
  t652 = extract<39:32>(v8502)
  t653 = extract<31:24>(v8502)
  t654 = extract<23:16>(v8502)
  t655 = extract<15:8>(v8502)
  t656 = (v8630 - v8637)
  t657 = (0x1 & ((v8568 == 1) ? 0x1 : 0x0))
  t658 = zext<?>(v8698)
  t659 = (extract<31:0>(v8656) & v8699)
  t660 = extract<63:56>(v8703)
  t661 = extract<55:48>(v8703)
  t662 = extract<47:40>(v8703)
  t663 = extract<39:32>(v8703)
  t664 = extract<31:24>(v8702)
  t665 = extract<23:16>(v8702)
  t666 = extract<15:8>(v8702)
  t667 = extract<63:56>(v8561)
  t668 = extract<55:48>(v8561)
  t669 = extract<47:40>(v8561)
  t670 = extract<39:32>(v8561)
  t671 = extract<31:24>(v8561)
  t672 = extract<23:16>(v8561)
  t673 = extract<15:8>(v8561)
  t674 = extract<63:56>(v8776)
  t675 = extract<55:48>(v8776)
  t676 = extract<47:40>(v8776)
  t677 = extract<39:32>(v8776)
  t678 = extract<31:24>(v8776)
  t679 = extract<23:16>(v8776)
  t680 = extract<15:8>(v8776)
  t681 = (v8939 - v8946)
  t682 = (extract<31:0>(v8963) & 0x1)
  t683 = (v9024 - v9031)
  t684 = (v9120 - v9127)
  t685 = (extract<31:0>(v9144) & extract<31:0>(v9048))
  t686 = (v9146 & v9005)
  t687 = extract<63:56>(v9310)
  t688 = extract<55:48>(v9310)
  t689 = extract<47:40>(v9310)
  t690 = extract<39:32>(v9310)
  t691 = extract<31:24>(v9310)
  t692 = extract<23:16>(v9310)
  t693 = extract<15:8>(v9310)
  t694 = (extract<31:0>(v9356) & 0x1)
  t695 = extract<63:56>(v9555)
  t696 = extract<55:48>(v9555)
  t697 = extract<47:40>(v9555)
  t698 = extract<39:32>(v9555)
  t699 = extract<31:24>(v9555)
  t700 = extract<23:16>(v9555)
  t701 = extract<15:8>(v9555)
  t702 = extract<63:56>(v9627)
  t703 = extract<55:48>(v9627)
  t704 = extract<47:40>(v9627)
  t705 = extract<39:32>(v9627)
  t706 = extract<31:24>(v9627)
  t707 = extract<23:16>(v9627)
  t708 = extract<15:8>(v9627)
  t709 = extract<63:56>(v9617)
  t710 = extract<55:48>(v9617)
  t711 = extract<47:40>(v9617)
  t712 = extract<39:32>(v9617)
  t713 = extract<31:24>(v9617)
  t714 = extract<23:16>(v9617)
  t715 = extract<15:8>(v9617)
  t716 = extract<63:56>(v9731)
  t717 = extract<55:48>(v9731)
  t718 = extract<47:40>(v9731)
  t719 = extract<39:32>(v9731)
  t720 = extract<31:24>(v9731)
  t721 = extract<23:16>(v9731)
  t722 = extract<15:8>(v9731)
  t723 = extract<63:56>(v9783)
  t724 = extract<55:48>(v9783)
  t725 = extract<47:40>(v9783)
  t726 = extract<39:32>(v9783)
  t727 = extract<31:24>(v9783)
  t728 = extract<23:16>(v9783)
  t729 = extract<15:8>(v9783)
  t730 = extract<63:56>(v9848)
  t731 = extract<55:48>(v9848)
  t732 = extract<47:40>(v9848)
  t733 = extract<39:32>(v9848)
  t734 = extract<31:24>(v9848)
  t735 = extract<23:16>(v9848)
  t736 = extract<15:8>(v9848)
  t737 = extract<63:56>(v9883)
  t738 = extract<55:48>(v9883)
  t739 = extract<47:40>(v9883)
  t740 = extract<39:32>(v9883)
  t741 = extract<31:24>(v9883)
  t742 = extract<23:16>(v9883)
  t743 = extract<15:8>(v9883)
  t744 = extract<63:56>(v9930)
  t745 = extract<55:48>(v9930)
  t746 = extract<47:40>(v9930)
  t747 = extract<39:32>(v9930)
  t748 = extract<31:24>(v9930)
  t749 = extract<23:16>(v9930)
  t750 = extract<15:8>(v9930)
  t751 = extract<63:56>(v9969)
  t752 = extract<55:48>(v9969)
  t753 = extract<47:40>(v9969)
  t754 = extract<39:32>(v9969)
  t755 = extract<31:24>(v9969)
  t756 = extract<23:16>(v9969)
  t757 = extract<15:8>(v9969)
  t758 = extract<63:56>(v10104)
  t759 = extract<55:48>(v10104)
  t760 = extract<47:40>(v10104)
  t761 = extract<39:32>(v10104)
  t762 = extract<31:24>(v10104)
  t763 = extract<23:16>(v10104)
  t764 = extract<15:8>(v10104)
  t765 = extract<63:56>(v10080)
  t766 = extract<55:48>(v10080)
  t767 = extract<47:40>(v10080)
  t768 = extract<39:32>(v10080)
  t769 = extract<31:24>(v10080)
  t770 = extract<23:16>(v10080)
  t771 = extract<15:8>(v10080)
  t772 = extract<63:56>(v10102)
  t773 = extract<55:48>(v10102)
  t774 = extract<47:40>(v10102)
  t775 = extract<39:32>(v10102)
  t776 = extract<31:24>(v10102)
  t777 = extract<23:16>(v10102)
  t778 = extract<15:8>(v10102)
  t779 = extract<63:56>(v10088)
  t780 = extract<55:48>(v10088)
  t781 = extract<47:40>(v10088)
  t782 = extract<39:32>(v10088)
  t783 = extract<31:24>(v10088)
  t784 = extract<23:16>(v10088)
  t785 = extract<15:8>(v10088)
  t786 = extract<63:56>(v10120)
  t787 = extract<55:48>(v10120)
  t788 = extract<47:40>(v10120)
  t789 = extract<39:32>(v10120)
  t790 = extract<31:24>(v10120)
  t791 = extract<23:16>(v10120)
  t792 = extract<15:8>(v10120)
  t793 = extract<63:56>(v10110)
  t794 = extract<55:48>(v10110)
  t795 = extract<47:40>(v10110)
  t796 = extract<39:32>(v10110)
  t797 = extract<31:24>(v10110)
  t798 = extract<23:16>(v10110)
  t799 = extract<15:8>(v10110)
  t800 = extract<63:56>(v10118)
  t801 = extract<55:48>(v10118)
  t802 = extract<47:40>(v10118)
  t803 = extract<39:32>(v10118)
  t804 = extract<31:24>(v10118)
  t805 = extract<23:16>(v10118)
  t806 = extract<15:8>(v10118)
  t807 = extract<63:56>(v10124)
  t808 = extract<55:48>(v10124)
  t809 = extract<47:40>(v10124)
  t810 = extract<39:32>(v10124)
  t811 = extract<31:24>(v10124)
  t812 = extract<23:16>(v10124)
  t813 = extract<15:8>(v10124)
  t814 = extract<63:56>(v10252)
  t815 = extract<55:48>(v10252)
  t816 = extract<47:40>(v10252)
  t817 = extract<39:32>(v10252)
  t818 = extract<31:24>(v10252)
  t819 = extract<23:16>(v10252)
  t820 = extract<15:8>(v10252)
  t821 = extract<63:56>(v10250)
  t822 = extract<55:48>(v10250)
  t823 = extract<47:40>(v10250)
  t824 = extract<39:32>(v10250)
  t825 = extract<31:24>(v10250)
  t826 = extract<23:16>(v10250)
  t827 = extract<15:8>(v10250)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1416eefe3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c9687d: mov rbp, rsp
    rbp = v2770;

    // 0x140c96887: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140c96898: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140c968e3: mov rsi, rax
    rsi = v2870;

    // 0x140c968fa: add rdx, rcx
    rdx = v2851;

    // 0x140c96945: mov r10, r13
    r10 = v2794;

    // 0x140c96948: xor r10, r9
    r10 = v2971;

    // 0x140c9694f: mov rcx, r10
    rcx = v2982;

    // 0x140c96956: mov r8, r10
    r8 = v2982;

    // 0x140c9696d: mov r11, r13
    r11 = v2794;

    // 0x140c96970: xor r11, r10
    r11 = v3018;

    // 0x140c96977: mov rcx, r11
    rcx = v3029;

    // 0x140c9697e: mov rbx, r11
    rbx = v3029;

    // 0x140c969a0: mov r10, r13
    r10 = v2794;

    // 0x140c969aa: xor r10, r9
    r10 = v3080;

    // 0x140c969b1: mov rcx, r10
    rcx = v3102;

    // 0x140c969b8: mov r11, r10
    r11 = v3102;

    // 0x140c969d6: mov r14, rbx
    r14 = v3069;

    // 0x140c969f0: mov r8, rsi
    r8 = v2934;

    // 0x140c969f8: or r9, rcx
    r9 = v3133;

    // 0x140c96a08: xor r13, r9
    r13 = v3206;

    // 0x140c96a0f: mov rcx, r13
    rcx = v3215;

    // 0x140c96a16: mov r11, r13
    r11 = v3215;

    // 0x140c96a3e: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140c96a49: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140c96a55: mov r14, qword ptr [r12 + 0x88]
    r14 = v2058;

    // 0x140c96a5d: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140c96a65: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x140c96a8f: imul rdi, r9
    rdi = v2963;

    // 0x140c96a93: mov r10, r9
    r10 = v3334;

    // 0x140c96a9d: mov r12, qword ptr [rbp - 0x10]
    r12 = v2921;

    // 0x140c96abe: mov r9, rcx
    r9 = v3311;

    // 0x140c96ad4: mov r9, rcx
    r9 = v3311;

    // 0x140c96af7: mov r13, qword ptr [rbp - 0x18]
    r13 = v2838;

    // 0x140c96aff: sub r8, rdi
    r8 = v3182;

    // 0x140c96b02: imul rsi, r10
    rsi = v3459;

    // 0x140c96b48: add r9, r10
    r9 = v3539;

    // 0x140c96b4b: add rdi, rax
    rdi = v2870;

    // 0x140c96b6a: mov rsi, rax
    rsi = v3582;

    // 0x140c96b73: mov r8, rdi
    r8 = v3620;

    // 0x140c96b9f: imul rcx, rsi
    rcx = v3657;

    // 0x140c96bb7: imul rcx, rsi
    rcx = v3701;

    // 0x140c96c02: mov r8, rdx
    r8 = v3328;

    // 0x140c96c05: xor r8, rdi
    r8 = v3830;

    // 0x140c96c0c: mov rcx, r8
    rcx = v3841;

    // 0x140c96c13: mov rsi, r8
    rsi = v3841;

    // 0x140c96c2a: mov r10, rdx
    r10 = v3328;

    // 0x140c96c2d: xor r10, r9
    r10 = v3877;

    // 0x140c96c34: mov rcx, r10
    rcx = v3888;

    // 0x140c96c3b: mov r8, r10
    r8 = v3888;

    // 0x140c96c5d: mov r9, rdx
    r9 = v3328;

    // 0x140c96c60: xor r9, rdi
    r9 = v3939;

    // 0x140c96c67: mov rcx, r9
    rcx = v3950;

    // 0x140c96c6e: mov r10, r9
    r10 = v3950;

    // 0x140c96ca9: xor rdx, r8
    rdx = v4022;

    // 0x140c96cb0: mov rcx, rdx
    rcx = v4031;

    // 0x140c96cb7: mov r9, rdx
    r9 = v4031;

    // 0x140c96cf2: mov rdi, r14
    rdi = v3309;

    // 0x140c96cf5: xor rdi, rsi
    rdi = t1;

    // 0x140c96cf8: imul rdi, rsi
    rdi = t2;

    // 0x140c96cfc: mov rcx, rdi
    rcx = v4132;

    // 0x140c96cff: shr rcx, 0x3c
    rcx = t3;

    // 0x140c96d03: mov rax, rdi
    rax = v4132;

    // 0x140c96d06: shr rax, 0x20
    rax = t4;

    // 0x140c96d0a: shr rax, cl
    rax = t5;

    // 0x140c96d0d: xor rax, rdi
    rax = t6;

    // 0x140c96d1a: mov r9, r14
    r9 = v3309;

    // 0x140c96d1d: xor r9, r8
    r9 = t7;

    // 0x140c96d20: imul r9, r8
    r9 = t8;

    // 0x140c96d24: mov rcx, r9
    rcx = v4179;

    // 0x140c96d27: shr rcx, 0x3c
    rcx = t9;

    // 0x140c96d2b: mov rdi, r9
    rdi = v4179;

    // 0x140c96d2e: shr rdi, 0x20
    rdi = t10;

    // 0x140c96d32: shr rdi, cl
    rdi = t11;

    // 0x140c96d35: imul rax, rsi
    rax = t12;

    // 0x140c96d39: xor rdi, r9
    rdi = t13;

    // 0x140c96d3c: imul rdi, r8
    rdi = t14;

    // 0x140c96d40: xor rdi, rax
    rdi = t15;

    // 0x140c96d4d: mov r8, r14
    r8 = v3309;

    // 0x140c96d50: xor r8, rsi
    r8 = t16;

    // 0x140c96d53: imul r8, rsi
    r8 = t17;

    // 0x140c96d57: mov rcx, r8
    rcx = v4241;

    // 0x140c96d5a: shr rcx, 0x3c
    rcx = t18;

    // 0x140c96d5e: mov r9, r8
    r9 = v4241;

    // 0x140c96d61: shr r9, 0x20
    r9 = t19;

    // 0x140c96d65: shr r9, cl
    r9 = t20;

    // 0x140c96d72: xor rcx, rdi
    rcx = t21;

    // 0x140c96d75: xor r9, r8
    r9 = t22;

    // 0x140c96d78: imul r9, rsi
    r9 = t23;

    // 0x140c96d7c: xor r9, rax
    r9 = t24;

    // 0x140c96d89: xor rsi, r9
    rsi = t25;

    // 0x140c96d9c: mov r8, r15
    r8 = v4313;

    // 0x140c96db3: or rsi, rcx
    rsi = t26;

    // 0x140c96db6: sete dl
    rdx = t27;

    // 0x140c96dc3: mov rdi, r14
    rdi = v3309;

    // 0x140c96dc6: xor rdi, rsi
    rdi = t28;

    // 0x140c96dc9: imul rdi, rsi
    rdi = t29;

    // 0x140c96dcd: mov rcx, rdi
    rcx = v4372;

    // 0x140c96dd0: shr rcx, 0x3c
    rcx = t30;

    // 0x140c96dd4: mov r8, rdi
    r8 = v4372;

    // 0x140c96dd7: shr r8, 0x20
    r8 = t31;

    // 0x140c96ddb: shr r8, cl
    r8 = t32;

    // 0x140c96dde: xor r8, rdi
    r8 = t33;

    // 0x140c96de1: imul r8, rsi
    r8 = t34;

    // 0x140c96de5: xor r8, rax
    r8 = t35;

    // 0x140c96dfa: sete cl
    rcx = t36;

    // 0x140c96dfd: and ecx, edx
    rcx = t37;

    // 0x140c96dff: mov rbx, rcx
    rbx = v4434;

    // 0x140c96e13: mov rsi, r14
    rsi = v3309;

    // 0x140c96e16: xor rsi, rdx
    rsi = t38;

    // 0x140c96e19: imul rsi, rdx
    rsi = t39;

    // 0x140c96e1d: mov rcx, rsi
    rcx = v4465;

    // 0x140c96e20: shr rcx, 0x3c
    rcx = t40;

    // 0x140c96e24: mov rdi, rsi
    rdi = v4465;

    // 0x140c96e27: shr rdi, 0x20
    rdi = t41;

    // 0x140c96e2b: shr rdi, cl
    rdi = t42;

    // 0x140c96e2e: xor rdi, rsi
    rdi = t43;

    // 0x140c96e31: imul rdi, rdx
    rdi = t44;

    // 0x140c96e35: xor rdi, rax
    rdi = t45;

    // 0x140c96e42: add r11, rdi
    r11 = t46;

    // 0x140c96e4f: mov rsi, r14
    rsi = v3309;

    // 0x140c96e52: xor rsi, rdx
    rsi = t47;

    // 0x140c96e55: imul rsi, rdx
    rsi = t48;

    // 0x140c96e59: mov rcx, rsi
    rcx = v4533;

    // 0x140c96e5c: shr rcx, 0x3c
    rcx = t49;

    // 0x140c96e60: mov rax, rsi
    rax = v4533;

    // 0x140c96e63: shr rax, 0x20
    rax = t50;

    // 0x140c96e67: shr rax, cl
    rax = t51;

    // 0x140c96e74: mov r8, r14
    r8 = v3309;

    // 0x140c96e77: xor r8, rdi
    r8 = t52;

    // 0x140c96e7a: imul r8, rdi
    r8 = t53;

    // 0x140c96e7e: mov rcx, r8
    rcx = v4573;

    // 0x140c96e81: shr rcx, 0x3c
    rcx = t54;

    // 0x140c96e85: mov r9, r8
    r9 = v4573;

    // 0x140c96e88: shr r9, 0x20
    r9 = t55;

    // 0x140c96e8c: shr r9, cl
    r9 = t56;

    // 0x140c96e8f: xor rax, rsi
    rax = t57;

    // 0x140c96e92: imul rax, rdx
    rax = t58;

    // 0x140c96e96: xor r9, r8
    r9 = t59;

    // 0x140c96e99: imul r9, rdi
    r9 = t60;

    // 0x140c96e9d: xor r9, rax
    r9 = t61;

    // 0x140c96eaa: xor rcx, r9
    rcx = t62;

    // 0x140c96ead: mov r8, rcx
    r8 = v4633;

    // 0x140c96ebe: mov rsi, r14
    rsi = v3309;

    // 0x140c96ec1: xor rsi, rdx
    rsi = t63;

    // 0x140c96ec4: imul rsi, rdx
    rsi = t64;

    // 0x140c96ec8: mov rcx, rsi
    rcx = v4664;

    // 0x140c96ecb: shr rcx, 0x3c
    rcx = t65;

    // 0x140c96ecf: mov rdi, rsi
    rdi = v4664;

    // 0x140c96ed2: shr rdi, 0x20
    rdi = t66;

    // 0x140c96ed6: shr rdi, cl
    rdi = t67;

    // 0x140c96ed9: xor rdi, rsi
    rdi = t68;

    // 0x140c96edc: imul rdi, rdx
    rdi = t69;

    // 0x140c96ee0: xor rdi, rax
    rdi = t70;

    // 0x140c96eed: xor rcx, rdi
    rcx = t71;

    // 0x140c96ef0: mov rsi, rcx
    rsi = v4713;

    // 0x140c96f0e: add r11, r10
    r11 = v4514;

    // 0x140c96f11: imul r11, rbx
    r11 = t72;

    // 0x140c96f19: mov r12, qword ptr [rbp - 0x28]
    r12 = v2796;

    // 0x140c96f27: sub r10, r11
    r10 = t73;

    // 0x140c96f34: add rbx, r10
    rbx = t74;

    // 0x140c96f3b: mov rcx, r8
    rcx = v4640;

    // 0x140c96f3e: or rcx, rsi
    rcx = t75;

    // 0x140c96f41: sete dl
    rdx = t76;

    // 0x140c96f4e: mov r8, r14
    r8 = v3309;

    // 0x140c96f51: xor r8, rdi
    r8 = t77;

    // 0x140c96f54: imul r8, rdi
    r8 = t78;

    // 0x140c96f58: mov rcx, r8
    rcx = v4832;

    // 0x140c96f5b: shr rcx, 0x3c
    rcx = t79;

    // 0x140c96f5f: mov r9, r8
    r9 = v4832;

    // 0x140c96f62: shr r9, 0x20
    r9 = t80;

    // 0x140c96f66: shr r9, cl
    r9 = t81;

    // 0x140c96f69: xor r9, r8
    r9 = t82;

    // 0x140c96f6c: imul r9, rdi
    r9 = t83;

    // 0x140c96f73: xor r9, rax
    r9 = t84;

    // 0x140c96f82: xor rsi, r9
    rsi = t85;

    // 0x140c96f89: sete dl
    rdx = t86;

    // 0x140c96f8c: mov rsi, rdx
    rsi = v4913;

    // 0x140c96f9d: mov r8, r14
    r8 = v3309;

    // 0x140c96fa0: xor r8, rdi
    r8 = t87;

    // 0x140c96fa3: imul r8, rdi
    r8 = t88;

    // 0x140c96fa7: mov rcx, r8
    rcx = v4930;

    // 0x140c96faa: shr rcx, 0x3c
    rcx = t89;

    // 0x140c96fae: mov r9, r8
    r9 = v4930;

    // 0x140c96fb1: shr r9, 0x20
    r9 = t90;

    // 0x140c96fb5: shr r9, cl
    r9 = t91;

    // 0x140c96fbe: xor r9, r8
    r9 = t92;

    // 0x140c96fc1: imul r9, rdi
    r9 = t93;

    // 0x140c96fc5: xor r9, rax
    r9 = t94;

    // 0x140c96fcc: lea rax, [r10 + r9]
    rax = t95;

    // 0x140c96fd0: sub rax, rbx
    rax = v5006;

    // 0x140c96fdd: add r8, rax
    r8 = t96;

    // 0x140c96fea: mov rdi, r14
    rdi = v3309;

    // 0x140c96fed: xor rdi, rdx
    rdi = t97;

    // 0x140c96ff0: imul rdi, rdx
    rdi = t98;

    // 0x140c96ff4: mov rcx, rdi
    rcx = v5037;

    // 0x140c96ff7: shr rcx, 0x3c
    rcx = t99;

    // 0x140c96ffb: mov rax, rdi
    rax = v5037;

    // 0x140c96ffe: shr rax, 0x20
    rax = t100;

    // 0x140c97002: shr rax, cl
    rax = t101;

    // 0x140c9700f: mov r11, r14
    r11 = v3309;

    // 0x140c97012: xor r11, r15
    r11 = t102;

    // 0x140c97015: imul r11, r15
    r11 = t103;

    // 0x140c97019: mov rcx, r11
    rcx = v5077;

    // 0x140c9701c: shr rcx, 0x3c
    rcx = t104;

    // 0x140c97020: mov r13, r11
    r13 = v5077;

    // 0x140c97023: shr r13, 0x20
    r13 = t105;

    // 0x140c97027: shr r13, cl
    r13 = t106;

    // 0x140c9702a: xor rax, rdi
    rax = t107;

    // 0x140c9702d: imul rax, rdx
    rax = t108;

    // 0x140c97031: xor r13, r11
    r13 = t109;

    // 0x140c97034: imul r13, r15
    r13 = t110;

    // 0x140c97038: xor r13, rax
    r13 = t111;

    // 0x140c97045: xor rdx, r13
    rdx = t112;

    // 0x140c97052: mov r11, r14
    r11 = v3309;

    // 0x140c97055: xor r11, rdi
    r11 = t113;

    // 0x140c97058: imul r11, rdi
    r11 = t114;

    // 0x140c9705c: mov rcx, r11
    rcx = v5155;

    // 0x140c9705f: shr rcx, 0x3c
    rcx = t115;

    // 0x140c97063: mov r15, r11
    r15 = v5155;

    // 0x140c97066: shr r15, 0x20
    r15 = t116;

    // 0x140c9706a: shr r15, cl
    r15 = t117;

    // 0x140c9706d: xor r15, r11
    r15 = t118;

    // 0x140c97070: imul r15, rdi
    r15 = t119;

    // 0x140c97074: xor r15, rax
    r15 = t120;

    // 0x140c97081: xor rcx, r15
    rcx = t121;

    // 0x140c9708b: mov r12, qword ptr [rbp - 0x10]
    r12 = v2921;

    // 0x140c9709a: mov r13, r10
    r13 = v4788;

    // 0x140c9709d: sub r13, rsi
    r13 = v5239;

    // 0x140c970aa: add r13, rsi
    r13 = t122;

    // 0x140c970b9: or rcx, rdx
    rcx = t123;

    // 0x140c970bc: sete dl
    rdx = t124;

    // 0x140c970c9: mov r11, r14
    r11 = v3309;

    // 0x140c970cc: xor r11, rdi
    r11 = t125;

    // 0x140c970cf: imul r11, rdi
    r11 = t126;

    // 0x140c970d3: mov rcx, r11
    rcx = v5296;

    // 0x140c970d6: shr rcx, 0x3c
    rcx = t127;

    // 0x140c970da: mov r15, r11
    r15 = v5296;

    // 0x140c970dd: shr r15, 0x20
    r15 = t128;

    // 0x140c970e1: shr r15, cl
    r15 = t129;

    // 0x140c970e4: xor r15, r11
    r15 = t130;

    // 0x140c970e7: imul r15, rdi
    r15 = t131;

    // 0x140c970eb: and dl, r12b
    rdx = t132;

    // 0x140c970ee: xor r15, rax
    r15 = t133;

    // 0x140c9710a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3680;

    // 0x140c9710e: mov rcx, qword ptr [rcx + rsi]
    rcx = v3551;

    // 0x140c97116: sete dil
    rdi = t134;

    // 0x140c97124: xor r14, r11
    r14 = t135;

    // 0x140c97127: imul r14, r11
    r14 = t136;

    // 0x140c9712b: mov rcx, r14
    rcx = v5395;

    // 0x140c9712e: shr rcx, 0x3c
    rcx = t137;

    // 0x140c97132: mov r15, r14
    r15 = v5395;

    // 0x140c97135: shr r15, 0x20
    r15 = t138;

    // 0x140c97139: shr r15, cl
    r15 = t139;

    // 0x140c97141: xor r15, r14
    r15 = t140;

    // 0x140c97144: imul r15, r11
    r15 = t141;

    // 0x140c97148: xor r15, rax
    r15 = t142;

    // 0x140c9714b: lea rcx, [r10 + r15]
    rcx = t143;

    // 0x140c9714f: sub rcx, rbx
    rcx = v5451;

    // 0x140c97152: sub rcx, r8
    rcx = v5453;

    // 0x140c97155: sub rcx, r13
    rcx = v5461;

    // 0x140c97162: add rax, rcx
    rax = t144;

    // 0x140c97165: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3334;

    // 0x140c97176: mov r14, qword ptr [rbp - 0xb8]
    r14 = v2794;

    // 0x140c9717d: xor r14, rdx
    r14 = v5496;

    // 0x140c97184: mov rcx, r14
    rcx = v5507;

    // 0x140c9718b: mov r11, r14
    r11 = v5507;

    // 0x140c971a3: add r11, r10
    r11 = t145;

    // 0x140c971a6: sub r11, rbx
    r11 = v5554;

    // 0x140c971a9: sub r11, r8
    r11 = v5562;

    // 0x140c971ac: mov r10, rdi
    r10 = v5426;

    // 0x140c971b7: sub r11, r13
    r11 = v5570;

    // 0x140c971ba: sub r11, rax
    r11 = v5595;

    // 0x140c971c7: add rdx, r11
    rdx = t146;

    // 0x140c971ca: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3283;

    // 0x140c971e5: add rcx, qword ptr [rbp - 0xa0]
    rcx = v5633;

    // 0x140c971ec: add rcx, qword ptr [rbp - 0x68]
    rcx = t147;

    // 0x140c971f0: add rcx, qword ptr [rbp - 0x48]
    rcx = v5649;

    // 0x140c971f4: add rcx, r13
    rcx = v5657;

    // 0x140c971f7: add rcx, rax
    rcx = v5665;

    // 0x140c971fa: mov rdi, rsi
    rdi = v5489;

    // 0x140c97201: add rcx, rdx
    rcx = v5673;

    // 0x140c9720e: mov r8, qword ptr [rbp - 0x28]
    r8 = v2796;

    // 0x140c97215: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3296;

    // 0x140c9721c: sub rax, rdx
    rax = t148;

    // 0x140c97229: add rsi, rax
    rsi = t149;

    // 0x140c97234: add rsi, rdx
    rsi = v5706;

    // 0x140c97237: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4895;

    // 0x140c9723b: or rdx, qword ptr [rbp - 0x70]
    rdx = t150;

    // 0x140c97242: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3313;

    // 0x140c97249: mov r13, qword ptr [rbp - 0x20]
    r13 = v5371;

    // 0x140c9724d: sub r12, r13
    r12 = t151;

    // 0x140c97250: mov rax, r10
    rax = v5578;

    // 0x140c97253: mov r9, qword ptr [rbp - 0x50]
    r9 = v5259;

    // 0x140c97257: or rax, r9
    rax = v5774;

    // 0x140c97265: or rdx, qword ptr [rbp - 0x78]
    rdx = t152;

    // 0x140c97273: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3713;

    // 0x140c9727a: mov rdx, qword ptr [rdx + rbx]
    rdx = v3551;

    // 0x140c9727e: mov r14, qword ptr [rbp - 0x90]
    r14 = v2673;

    // 0x140c9728c: setne sil
    rsi = t153;

    // 0x140c97290: or sil, r10b
    rsi = t154;

    // 0x140c97293: and sil, r8b
    rsi = t155;

    // 0x140c97296: movzx esi, sil
    rsi = t156;

    // 0x140c9729a: or rsi, rax
    rsi = v5858;

    // 0x140c9729d: or rsi, rdi
    rsi = v5860;

    // 0x140c972a0: imul rsi, r12
    rsi = t157;

    // 0x140c972a4: add rsi, r13
    rsi = t158;

    // 0x140c972ae: mov r12, r11
    r12 = v5621;

    // 0x140c972cb: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4313;

    // 0x140c972e0: mov rdx, rbx
    rdx = v5919;

    // 0x140c972e7: mov r13, qword ptr [rbp - 0x80]
    r13 = v4770;

    // 0x140c972eb: mov rax, qword ptr [rbp - 0x58]
    rax = v4959;

    // 0x140c972ef: or r13, rax
    r13 = v5935;

    // 0x140c972f2: add rsi, r8
    rsi = v5909;

    // 0x140c972f9: sub r8, rsi
    r8 = v5921;

    // 0x140c972fc: add r10, r8
    r10 = v5925;

    // 0x140c97303: add r8, r15
    r8 = v5444;

    // 0x140c97306: sub r8, r10
    r8 = v5976;

    // 0x140c97313: add r11, r8
    r11 = t159;

    // 0x140c9731b: add rdx, r12
    rdx = v5897;

    // 0x140c9731e: mov rdi, r12
    rdi = v5897;

    // 0x140c97321: add rdx, rsi
    rdx = v6006;

    // 0x140c97324: add rdx, r10
    rdx = v6016;

    // 0x140c97334: add rsi, r11
    rsi = v6034;

    // 0x140c9736a: add rdx, qword ptr [rbp - 0x60]
    rdx = t160;

    // 0x140c97372: mov r8, qword ptr [rbp - 0x38]
    r8 = v2792;

    // 0x140c97386: add rsi, rdx
    rsi = v6117;

    // 0x140c973b0: add rdx, r9
    rdx = v6160;

    // 0x140c973b3: imul rdx, qword ptr [rbp - 0x98]
    rdx = t161;

    // 0x140c973bb: sub r9, rdx
    r9 = t162;

    // 0x140c973c8: add rsi, r9
    rsi = t163;

    // 0x140c973cf: mov rdi, rbx
    rdi = v5919;

    // 0x140c973e0: sub r9, rsi
    r9 = v6174;

    // 0x140c973e3: add r10, r9
    r10 = t164;

    // 0x140c973eb: sub r9, r10
    r9 = v6204;

    // 0x140c973f8: add rax, r9
    rax = t165;

    // 0x140c97400: add rdi, r8
    rdi = v6105;

    // 0x140c97403: add rdi, rdx
    rdi = t166;

    // 0x140c97406: add rdi, rsi
    rdi = v6254;

    // 0x140c97409: add rdi, r10
    rdi = v6262;

    // 0x140c9740c: add rdi, rax
    rdi = v6270;

    // 0x140c97419: add rax, rdi
    rax = t167;

    // 0x140c9741c: add rax, rcx
    rax = t168;

    // 0x140c9741f: mov r12, r14
    r12 = v5816;

    // 0x140c97429: pop rbp
    rbp = v2057;

    // 0x1413d596f: mov rbp, rsp
    rbp = v6319;

    // 0x1413d5979: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1413d5981: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1413d598d: mov r15, qword ptr [r12 + 0x198]
    r15 = v6042;

    // 0x1413d59b7: mov rdi, rdx
    rdi = v6392;

    // 0x1413d59c5: mov rdx, rcx
    rdx = v6407;

    // 0x1413d59c8: mov r10, rcx
    r10 = v6407;

    // 0x1413d59fc: mov rsi, qword ptr [r12 + 8]
    rsi = v5741;

    // 0x1413d5a01: add rsi, rdx
    rsi = t169;

    // 0x1413d5a0b: add rdx, qword ptr [r12 + 0x158]
    rdx = t170;

    // 0x1413d5a1a: imul rcx, rdi
    rcx = v6423;

    // 0x1413d5a3f: mov rdx, r8
    rdx = v6341;

    // 0x1413d5a42: mov r11, r8
    r11 = v6341;

    // 0x1413d5a4c: mov rbx, r10
    rbx = v6411;

    // 0x1413d5a79: imul rdi, r9
    rdi = v6568;

    // 0x1413d5a7d: mov rsi, qword ptr [r12]
    rsi = v5687;

    // 0x1413d5a85: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1413d5a91: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1413d5a9d: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1413d5aac: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1413d5abb: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1413d5b3c: mov rdx, r11
    rdx = v6535;

    // 0x1413d5b66: imul rsi, r9
    rsi = v6724;

    // 0x1413d5b6e: imul r10, r9
    r10 = v6781;

    // 0x1413d5b72: imul rax, r9
    rax = v6826;

    // 0x1413d5baa: mov rsi, rax
    rsi = v6946;

    // 0x1413d5bc8: mov rdi, rsi
    rdi = v6953;

    // 0x1413d5be4: mov r12, r8
    r12 = v6692;

    // 0x1413d5be7: xor r12, r14
    r12 = v7014;

    // 0x1413d5bee: mov rcx, r12
    rcx = v7036;

    // 0x1413d5bf5: mov rdx, r12
    rdx = v7036;

    // 0x1413d5c09: mov rsi, r8
    rsi = v6692;

    // 0x1413d5c0c: xor rsi, r13
    rsi = v7065;

    // 0x1413d5c13: mov rcx, rsi
    rcx = v7076;

    // 0x1413d5c1a: mov r9, rsi
    r9 = v7076;

    // 0x1413d5c4c: mov r9, r8
    r9 = v6692;

    // 0x1413d5c4f: xor r9, rsi
    r9 = v7143;

    // 0x1413d5c56: mov rcx, r9
    rcx = v7154;

    // 0x1413d5c5d: mov r12, r9
    r12 = v7154;

    // 0x1413d5c88: mov r9, r8
    r9 = v6692;

    // 0x1413d5c8b: xor r9, rsi
    r9 = v7210;

    // 0x1413d5c92: mov rcx, r9
    rcx = v7221;

    // 0x1413d5c99: mov r12, r9
    r12 = v7221;

    // 0x1413d5d0e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6743;

    // 0x1413d5d19: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6845;

    // 0x1413d5db4: imul r14, rax
    r14 = v7379;

    // 0x1413d5db8: mov r10, rax
    r10 = v7644;

    // 0x1413d5dc4: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6392;

    // 0x1413d5dc8: imul rcx, rbx
    rcx = v7660;

    // 0x1413d5dd6: mov r12, qword ptr [rbp - 0x38]
    r12 = v6356;

    // 0x1413d5df7: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6522;

    // 0x1413d5dfb: imul rsi, rdi
    rsi = v7711;

    // 0x1413d5e41: mov r9, rsi
    r9 = v7806;

    // 0x1413d5e44: imul rax, rdi
    rax = v7788;

    // 0x1413d5e52: mov r14, qword ptr [rbp - 0x40]
    r14 = v6625;

    // 0x1413d5e56: mov r8, r14
    r8 = v7822;

    // 0x1413d5e59: xor r8, rdi
    r8 = t171;

    // 0x1413d5e5c: imul r8, rdi
    r8 = t172;

    // 0x1413d5e60: mov rcx, r8
    rcx = v7833;

    // 0x1413d5e63: shr rcx, 0x3c
    rcx = t173;

    // 0x1413d5e67: mov rsi, r8
    rsi = v7833;

    // 0x1413d5e6a: shr rsi, 0x20
    rsi = t174;

    // 0x1413d5e6e: shr rsi, cl
    rsi = t175;

    // 0x1413d5e7b: xor rsi, r8
    rsi = t176;

    // 0x1413d5e7e: imul rsi, rdi
    rsi = t177;

    // 0x1413d5e8c: mov r8, r14
    r8 = v7822;

    // 0x1413d5e8f: xor r8, rdi
    r8 = t178;

    // 0x1413d5e92: imul r8, rdi
    r8 = t179;

    // 0x1413d5e96: mov rcx, r8
    rcx = v7903;

    // 0x1413d5e99: shr rcx, 0x3c
    rcx = t180;

    // 0x1413d5e9d: mov rax, r8
    rax = v7903;

    // 0x1413d5ea0: shr rax, 0x20
    rax = t181;

    // 0x1413d5ea4: shr rax, cl
    rax = t182;

    // 0x1413d5ea7: xor rax, r8
    rax = t183;

    // 0x1413d5eaa: imul rax, rdi
    rax = t184;

    // 0x1413d5eae: xor rsi, rax
    rsi = t185;

    // 0x1413d5ebb: xor r8, rsi
    r8 = t186;

    // 0x1413d5ec8: mov rdi, r14
    rdi = v7822;

    // 0x1413d5ecb: xor rdi, rsi
    rdi = t187;

    // 0x1413d5ece: imul rdi, rsi
    rdi = t188;

    // 0x1413d5ed2: mov rcx, rdi
    rcx = v7970;

    // 0x1413d5ed5: shr rcx, 0x3c
    rcx = t189;

    // 0x1413d5ed9: mov r9, rdi
    r9 = v7970;

    // 0x1413d5edc: shr r9, 0x20
    r9 = t190;

    // 0x1413d5ee0: shr r9, cl
    r9 = t191;

    // 0x1413d5ee3: xor r9, rdi
    r9 = t192;

    // 0x1413d5ee6: imul r9, rsi
    r9 = t193;

    // 0x1413d5eea: xor r9, rax
    r9 = t194;

    // 0x1413d5ef7: xor rdi, r9
    rdi = t195;

    // 0x1413d5f0c: imul rcx, r10
    rcx = v8030;

    // 0x1413d5f14: mov r15, r10
    r15 = v7650;

    // 0x1413d5f20: or rdi, r8
    rdi = t196;

    // 0x1413d5f2a: sete sil
    rsi = t197;

    // 0x1413d5f38: mov r9, r14
    r9 = v7822;

    // 0x1413d5f3b: xor r9, rdi
    r9 = t198;

    // 0x1413d5f3e: imul r9, rdi
    r9 = t199;

    // 0x1413d5f42: mov rcx, r9
    rcx = v8104;

    // 0x1413d5f45: shr rcx, 0x3c
    rcx = t200;

    // 0x1413d5f49: mov r10, r9
    r10 = v8104;

    // 0x1413d5f4c: shr r10, 0x20
    r10 = t201;

    // 0x1413d5f50: shr r10, cl
    r10 = t202;

    // 0x1413d5f5d: mov r8, qword ptr [rbp - 0x20]
    r8 = v6677;

    // 0x1413d5f64: xor r10, r9
    r10 = t203;

    // 0x1413d5f67: imul r10, rdi
    r10 = t204;

    // 0x1413d5f6b: xor r10, rax
    r10 = t205;

    // 0x1413d5f7a: xor rdi, r10
    rdi = t206;

    // 0x1413d5f81: sete cl
    rcx = t207;

    // 0x1413d5f84: mov r13, rcx
    r13 = v8190;

    // 0x1413d5f91: mov r9, r14
    r9 = v7822;

    // 0x1413d5f94: xor r9, rdi
    r9 = t208;

    // 0x1413d5f97: imul r9, rdi
    r9 = t209;

    // 0x1413d5f9b: mov rcx, r9
    rcx = v8205;

    // 0x1413d5f9e: shr rcx, 0x3c
    rcx = t210;

    // 0x1413d5fa2: mov r10, r9
    r10 = v8205;

    // 0x1413d5fa5: shr r10, 0x20
    r10 = t211;

    // 0x1413d5fa9: shr r10, cl
    r10 = t212;

    // 0x1413d5fac: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6864;

    // 0x1413d5fb4: and r13d, esi
    r13 = t213;

    // 0x1413d5fbe: xor r10, r9
    r10 = t214;

    // 0x1413d5fc1: imul r10, rdi
    r10 = t215;

    // 0x1413d5fcf: mov rdi, r14
    rdi = v7822;

    // 0x1413d5fd2: xor rdi, rsi
    rdi = t216;

    // 0x1413d5fd5: imul rdi, rsi
    rdi = t217;

    // 0x1413d5fd9: mov rcx, rdi
    rcx = v8284;

    // 0x1413d5fdc: shr rcx, 0x3c
    rcx = t218;

    // 0x1413d5fe0: mov rdx, rdi
    rdx = v8284;

    // 0x1413d5fe3: shr rdx, 0x20
    rdx = t219;

    // 0x1413d5fe7: shr rdx, cl
    rdx = t220;

    // 0x1413d5fea: xor r10, rax
    r10 = t221;

    // 0x1413d5ff1: xor rdx, rdi
    rdx = t222;

    // 0x1413d5ff4: imul rdx, rsi
    rdx = t223;

    // 0x1413d6002: mov rsi, r14
    rsi = v7822;

    // 0x1413d6005: xor rsi, rax
    rsi = t224;

    // 0x1413d6008: imul rsi, rax
    rsi = t225;

    // 0x1413d600c: mov rcx, rsi
    rcx = v8353;

    // 0x1413d600f: shr rcx, 0x3c
    rcx = t226;

    // 0x1413d6013: mov rdi, rsi
    rdi = v8353;

    // 0x1413d6016: shr rdi, 0x20
    rdi = t227;

    // 0x1413d601a: shr rdi, cl
    rdi = t228;

    // 0x1413d601d: xor rdi, rsi
    rdi = t229;

    // 0x1413d6020: imul rdi, rax
    rdi = t230;

    // 0x1413d6024: xor rdi, rdx
    rdi = t231;

    // 0x1413d6031: xor rax, rdi
    rax = t232;

    // 0x1413d603e: mov rdi, r14
    rdi = v7822;

    // 0x1413d6041: xor rdi, rsi
    rdi = t233;

    // 0x1413d6044: imul rdi, rsi
    rdi = t234;

    // 0x1413d6048: mov rcx, rdi
    rcx = v8420;

    // 0x1413d604b: shr rcx, 0x3c
    rcx = t235;

    // 0x1413d604f: mov r8, rdi
    r8 = v8420;

    // 0x1413d6052: shr r8, 0x20
    r8 = t236;

    // 0x1413d6056: shr r8, cl
    r8 = t237;

    // 0x1413d6059: xor r8, rdi
    r8 = t238;

    // 0x1413d605c: imul r8, rsi
    r8 = t239;

    // 0x1413d6060: xor r8, rdx
    r8 = t240;

    // 0x1413d606d: xor rcx, r8
    rcx = t241;

    // 0x1413d607a: mov r9, r15
    r9 = v8053;

    // 0x1413d607d: imul r9, rsi
    r9 = v8476;

    // 0x1413d608b: add r8, r10
    r8 = t242;

    // 0x1413d608e: add r8, r9
    r8 = t243;

    // 0x1413d6091: imul r8, r13
    r8 = t244;

    // 0x1413d609c: mov rsi, rbx
    rsi = v7676;

    // 0x1413d60a5: sub r9, r8
    r9 = t245;

    // 0x1413d60b2: add r8, r9
    r8 = t246;

    // 0x1413d60b5: imul r8, rdi
    r8 = v8549;

    // 0x1413d60b9: mov r11, r8
    r11 = v8557;

    // 0x1413d60bc: or rcx, rax
    rcx = t247;

    // 0x1413d60bf: sete al
    rax = t248;

    // 0x1413d60cc: mov r8, r14
    r8 = v7822;

    // 0x1413d60cf: xor r8, rdi
    r8 = t249;

    // 0x1413d60d2: imul r8, rdi
    r8 = t250;

    // 0x1413d60d6: mov rcx, r8
    rcx = v8583;

    // 0x1413d60d9: shr rcx, 0x3c
    rcx = t251;

    // 0x1413d60dd: mov r10, r8
    r10 = v8583;

    // 0x1413d60e0: shr r10, 0x20
    r10 = t252;

    // 0x1413d60e4: shr r10, cl
    r10 = t253;

    // 0x1413d60e7: xor r10, r8
    r10 = t254;

    // 0x1413d60ea: imul r10, rdi
    r10 = t255;

    // 0x1413d60ee: and sil, al
    rsi = t256;

    // 0x1413d60f1: xor r10, rdx
    r10 = t257;

    // 0x1413d6103: sete cl
    rcx = t258;

    // 0x1413d6106: mov r8, rcx
    r8 = v8654;

    // 0x1413d6113: mov rdi, r14
    rdi = v7822;

    // 0x1413d6116: xor rdi, rax
    rdi = t259;

    // 0x1413d6119: imul rdi, rax
    rdi = t260;

    // 0x1413d611d: mov rcx, rdi
    rcx = v8669;

    // 0x1413d6120: shr rcx, 0x3c
    rcx = t261;

    // 0x1413d6124: mov r13, rdi
    r13 = v8669;

    // 0x1413d6127: shr r13, 0x20
    r13 = t262;

    // 0x1413d612b: shr r13, cl
    r13 = t263;

    // 0x1413d612e: movzx ecx, sil
    rcx = t264;

    // 0x1413d6132: and r8d, ecx
    r8 = t265;

    // 0x1413d6139: xor r13, rdi
    r13 = t266;

    // 0x1413d613c: imul r13, rax
    r13 = t267;

    // 0x1413d6140: xor r13, rdx
    r13 = t268;

    // 0x1413d6143: lea rax, [r9 + r13]
    rax = t269;

    // 0x1413d6147: mov rcx, r11
    rcx = v8561;

    // 0x1413d614e: sub rax, r11
    rax = t270;

    // 0x1413d615b: add r11, rax
    r11 = t271;

    // 0x1413d615e: imul r11, r8
    r11 = t272;

    // 0x1413d6162: lea rdx, [rcx + r11]
    rdx = t273;

    // 0x1413d616a: mov rax, r9
    rax = v8539;

    // 0x1413d616d: sub rax, rdx
    rax = t274;

    // 0x1413d617a: add r15, rax
    r15 = t275;

    // 0x1413d6187: mov rdi, r14
    rdi = v7822;

    // 0x1413d618a: xor rdi, rbx
    rdi = t276;

    // 0x1413d618d: imul rdi, rbx
    rdi = t277;

    // 0x1413d6191: mov rcx, rdi
    rcx = v8820;

    // 0x1413d6194: shr rcx, 0x3c
    rcx = t278;

    // 0x1413d6198: mov rsi, rdi
    rsi = v8820;

    // 0x1413d619b: shr rsi, 0x20
    rsi = t279;

    // 0x1413d619f: shr rsi, cl
    rsi = t280;

    // 0x1413d61a2: xor rsi, rdi
    rsi = t281;

    // 0x1413d61af: mov rdx, r14
    rdx = v7822;

    // 0x1413d61b2: xor rdx, rdi
    rdx = t282;

    // 0x1413d61b5: imul rdx, rdi
    rdx = t283;

    // 0x1413d61b9: mov rcx, rdx
    rcx = v8867;

    // 0x1413d61bc: shr rcx, 0x3c
    rcx = t284;

    // 0x1413d61c0: mov rax, rdx
    rax = v8867;

    // 0x1413d61c3: shr rax, 0x20
    rax = t285;

    // 0x1413d61c7: shr rax, cl
    rax = t286;

    // 0x1413d61ca: imul rsi, rbx
    rsi = t287;

    // 0x1413d61ce: xor rax, rdx
    rax = t288;

    // 0x1413d61d1: imul rax, rdi
    rax = t289;

    // 0x1413d61d5: mov r8, qword ptr [rbp - 0x18]
    r8 = v6522;

    // 0x1413d61e6: imul r15, rcx
    r15 = v8801;

    // 0x1413d61ea: xor rax, rsi
    rax = t290;

    // 0x1413d61fc: sete dil
    rdi = t291;

    // 0x1413d620a: mov rdx, r14
    rdx = v7822;

    // 0x1413d620d: xor rdx, rax
    rdx = t292;

    // 0x1413d6210: imul rdx, rax
    rdx = t293;

    // 0x1413d6214: mov rcx, rdx
    rcx = v8976;

    // 0x1413d6217: shr rcx, 0x3c
    rcx = t294;

    // 0x1413d621b: mov rbx, rdx
    rbx = v8976;

    // 0x1413d621e: shr rbx, 0x20
    rbx = t295;

    // 0x1413d6222: shr rbx, cl
    rbx = t296;

    // 0x1413d6225: and edi, r8d
    rdi = t297;

    // 0x1413d6228: xor rbx, rdx
    rbx = t298;

    // 0x1413d622b: imul rbx, rax
    rbx = t299;

    // 0x1413d622f: xor rbx, rsi
    rbx = t300;

    // 0x1413d6241: sete dl
    rdx = t301;

    // 0x1413d624e: mov rax, r14
    rax = v7822;

    // 0x1413d6251: mov r8, r14
    r8 = v7822;

    // 0x1413d6254: xor rax, r10
    rax = t302;

    // 0x1413d6257: imul rax, r10
    rax = t303;

    // 0x1413d625b: mov rcx, rax
    rcx = v9063;

    // 0x1413d625e: shr rcx, 0x3c
    rcx = t304;

    // 0x1413d6262: mov rbx, rax
    rbx = v9063;

    // 0x1413d6265: shr rbx, 0x20
    rbx = t305;

    // 0x1413d6269: shr rbx, cl
    rbx = t306;

    // 0x1413d6276: mov r14, qword ptr [rbp - 0x30]
    r14 = v7741;

    // 0x1413d627a: mov r12, qword ptr [rbp - 0x88]
    r12 = v7862;

    // 0x1413d6285: xor rbx, rax
    rbx = t307;

    // 0x1413d6288: imul rbx, r10
    rbx = t308;

    // 0x1413d628c: xor rbx, rsi
    rbx = t309;

    // 0x1413d629f: sete r14b
    r14 = t310;

    // 0x1413d62a3: and r14d, edx
    r14 = t311;

    // 0x1413d62a6: and r14d, edi
    r14 = t312;

    // 0x1413d62b3: xor r8, rdx
    r8 = t313;

    // 0x1413d62b6: imul r8, rdx
    r8 = t314;

    // 0x1413d62ba: mov rcx, r8
    rcx = v9171;

    // 0x1413d62bd: shr rcx, 0x3c
    rcx = t315;

    // 0x1413d62c1: mov rax, r8
    rax = v9171;

    // 0x1413d62c4: shr rax, 0x20
    rax = t316;

    // 0x1413d62c8: shr rax, cl
    rax = t317;

    // 0x1413d62cb: xor rax, r8
    rax = t318;

    // 0x1413d62ce: imul rax, rdx
    rax = t319;

    // 0x1413d62d2: xor rax, rsi
    rax = t320;

    // 0x1413d62d5: add r9, rax
    r9 = t321;

    // 0x1413d62d8: sub r9, qword ptr [rbp - 0x60]
    r9 = t322;

    // 0x1413d62dc: sub r9, r11
    r9 = t323;

    // 0x1413d62df: sub r9, r15
    r9 = t324;

    // 0x1413d62ec: add rcx, r9
    rcx = t325;

    // 0x1413d62ef: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6599;

    // 0x1413d62f3: mov rdi, qword ptr [rbp - 8]
    rdi = v8038;

    // 0x1413d62f7: add rdi, rdx
    rdi = t326;

    // 0x1413d62fa: add rdi, qword ptr [rbp - 0x70]
    rdi = t327;

    // 0x1413d62fe: add rdi, qword ptr [rbp - 0x68]
    rdi = t328;

    // 0x1413d6302: add rdi, r15
    rdi = t329;

    // 0x1413d6305: imul rcx, r14
    rcx = t330;

    // 0x1413d6313: add rdi, rsi
    rdi = t331;

    // 0x1413d6316: add rdi, rcx
    rdi = t332;

    // 0x1413d631d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8703;

    // 0x1413d6321: mov r9, qword ptr [rbp - 0x78]
    r9 = v8521;

    // 0x1413d6325: or rcx, r9
    rcx = t333;

    // 0x1413d632a: mov rsi, qword ptr [rbp - 0x80]
    rsi = v8172;

    // 0x1413d632e: or rsi, qword ptr [rbp - 0xa0]
    rsi = t334;

    // 0x1413d6335: setne bl
    rbx = t335;

    // 0x1413d6342: sub r8, rdx
    r8 = t336;

    // 0x1413d6345: mov r15, qword ptr [rbp - 0x98]
    r15 = v7650;

    // 0x1413d6356: imul r12, r15
    r12 = v9370;

    // 0x1413d6368: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8244;

    // 0x1413d636f: imul rsi, rdx
    rsi = t337;

    // 0x1413d6373: imul rdx, r8
    rdx = t338;

    // 0x1413d6381: sub rdi, rdx
    rdi = t339;

    // 0x1413d6384: imul rdi, r9
    rdi = v9392;

    // 0x1413d6388: lea r9, [rdx + rdi]
    r9 = t340;

    // 0x1413d638c: sub r13, r9
    r13 = t341;

    // 0x1413d6399: add r11, r13
    r11 = t342;

    // 0x1413d639c: imul r11, qword ptr [rbp - 0x10]
    r11 = t343;

    // 0x1413d63a1: sub r8, rdx
    r8 = t344;

    // 0x1413d63a4: sub r8, rdi
    r8 = t345;

    // 0x1413d63a7: sub rax, qword ptr [rbp - 0x20]
    rax = t346;

    // 0x1413d63b5: add rdi, rax
    rdi = t347;

    // 0x1413d63b8: and ebx, r15d
    rbx = t348;

    // 0x1413d63bb: or rbx, rcx
    rbx = t349;

    // 0x1413d63be: sub r12, rsi
    r12 = t350;

    // 0x1413d63cb: add rdx, r12
    rdx = t351;

    // 0x1413d63ce: imul rdx, rcx
    rdx = t352;

    // 0x1413d63d2: sub r12, rdx
    r12 = t353;

    // 0x1413d63df: add rcx, r12
    rcx = t354;

    // 0x1413d63e2: mov rax, qword ptr [rbp - 0x28]
    rax = v8922;

    // 0x1413d63e6: imul rcx, rax
    rcx = v9509;

    // 0x1413d63ea: sub r12, rcx
    r12 = t355;

    // 0x1413d63ed: add r12, r10
    r12 = t356;

    // 0x1413d63f0: sub r8, r11
    r8 = t357;

    // 0x1413d63f3: imul r8, r14
    r8 = t358;

    // 0x1413d63f7: imul rdi, r14
    rdi = t359;

    // 0x1413d63fb: imul r12, r14
    r12 = t360;

    // 0x1413d6403: or r14, rax
    r14 = t361;

    // 0x1413d6406: mov rax, qword ptr [rbp - 0xd8]
    rax = v6463;

    // 0x1413d640d: imul rax, rbx
    rax = t362;

    // 0x1413d6411: mov r13, qword ptr [rbp - 0xd0]
    r13 = v6482;

    // 0x1413d6418: sub r13, rax
    r13 = t363;

    // 0x1413d641b: add rax, qword ptr [rbp - 0xe8]
    rax = t364;

    // 0x1413d6422: mov r10, rax
    r10 = v9593;

    // 0x1413d642f: add rax, r10
    rax = t365;

    // 0x1413d6432: imul r13, r14
    r13 = t366;

    // 0x1413d6436: add rax, r13
    rax = t367;

    // 0x1413d6439: mov r12, qword ptr [rbp - 0xb0]
    r12 = v6304;

    // 0x1413d6440: mov r10, qword ptr [rbp - 8]
    r10 = v9310;

    // 0x1413d645f: imul r13, r15
    r13 = v9655;

    // 0x1413d646d: mov r15, qword ptr [rbp - 0x38]
    r15 = v6356;

    // 0x1413d6474: mov r10, qword ptr [rbp - 0x58]
    r10 = v6343;

    // 0x1413d647f: mov r13, qword ptr [rbp - 0xb8]
    r13 = v6612;

    // 0x1413d6486: sub r10, r13
    r10 = t368;

    // 0x1413d6489: add r10, rax
    r10 = t369;

    // 0x1413d6496: add rax, r10
    rax = t370;

    // 0x1413d6499: imul rax, r14
    rax = t371;

    // 0x1413d649d: add rax, r13
    rax = t372;

    // 0x1413d64b2: mov r13, qword ptr [rbp - 0xc0]
    r13 = v6638;

    // 0x1413d64b9: sub rax, r13
    rax = t373;

    // 0x1413d64c6: add r10, rax
    r10 = t374;

    // 0x1413d64c9: imul r10, r14
    r10 = t375;

    // 0x1413d64cd: add r10, r13
    r10 = t376;

    // 0x1413d64d8: mov r10, qword ptr [rbp - 0xc8]
    r10 = v6651;

    // 0x1413d64df: mov rax, qword ptr [rbp - 0xa8]
    rax = v7007;

    // 0x1413d64e9: imul r10, rbx
    r10 = t377;

    // 0x1413d64ed: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6743;

    // 0x1413d64f4: add rax, r10
    rax = t378;

    // 0x1413d64f7: sub rbx, r10
    rbx = t379;

    // 0x1413d64fa: imul rbx, r14
    rbx = t380;

    // 0x1413d64fe: add rbx, rax
    rbx = t381;

    // 0x1413d6509: mov rax, qword ptr [rbp - 0x40]
    rax = v6625;

    // 0x1413d650d: mov r10, qword ptr [rbp - 0xe0]
    r10 = v6664;

    // 0x1413d6514: sub rax, r10
    rax = t382;

    // 0x1413d6517: imul rax, r14
    rax = t383;

    // 0x1413d651b: add rax, r10
    rax = t384;

    // 0x1413d6526: mov r10, qword ptr [rbp - 0x48]
    r10 = v6599;

    // 0x1413d652a: add r9, r10
    r9 = t385;

    // 0x1413d652d: add r9, r11
    r9 = t386;

    // 0x1413d653a: add rax, r9
    rax = t387;

    // 0x1413d653d: add rax, r8
    rax = t388;

    // 0x1413d6548: mov r8, qword ptr [rbp - 0x20]
    r8 = v8313;

    // 0x1413d654c: add r8, r10
    r8 = t389;

    // 0x1413d6559: add rax, r8
    rax = t390;

    // 0x1413d655c: add rax, rdi
    rax = t391;

    // 0x1413d6567: mov rax, qword ptr [rbp - 0x10]
    rax = v9680;

    // 0x1413d656b: add rax, rsi
    rax = t392;

    // 0x1413d656e: add rax, rdx
    rax = t393;

    // 0x1413d6571: add rax, rcx
    rax = t394;

    // 0x1413d6574: add rax, qword ptr [rbp - 0x18]
    rax = t395;

    // 0x1413d6578: mov rcx, rax
    rcx = v10014;

    // 0x1413d6585: add rax, rcx
    rax = t396;

    // 0x1413d6588: add rax, qword ptr [rbp - 8]
    rax = t397;

    // 0x1413d6593: pop rbp
    rbp = v6314;

    // 0x1403a1193: mov rsp, r12
    rsp = v9625;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9617;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9731;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    r9 = v9783;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9848;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v5878;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9883;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v10098;

    // 0x1401c07ec: mov rsi, r8
    rsi = v10074;

    // 0x1401c07f4: mov r15, rcx
    r15 = v10068;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6587;

    // 0x1401c0824: mov r8, rbx
    r8 = v10269;

    // 0x1401c082b: mov r13, r8
    r13 = v10279;

    // 0x1401c0832: mov rcx, r8
    rcx = v10279;

    // 0x1401c0843: xor r13, rbx
    r13 = 0x8681c1b2370bded3;

    // 0x1401c0861: imul r14, rax
    r14 = 0x23c34600;

    // 0x1401c08b8: xor rbp, rax
    rbp = 0x6e0ef6515c7010d0;

    // 0x1401c08bb: mov r9, rcx
    r9 = v10361;

    // 0x1401c08c5: imul r12, r13
    r12 = 0xc7ac1462e6ef78ba;

    // 0x1401c08d3: mov r8, rbp
    r8 = v10396;

    // 0x14014ff78: mov rsi, r8
    rsi = v10433;

    // 0x14014ff7b: mov rax, rcx
    rax = v10412;

    // 0x14014ff88: mov r10, rsi
    r10 = v10503;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10511;

    // 0x14014ff96: mov rcx, r10
    rcx = v10511;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10379;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v10405;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v10567;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fee70;

    // 0x140097d91: mov r9, rdx
    r9 = v10630;

    // 0x140097d94: mov rax, rcx
    rax = v10607;

    // 0x140097da1: mov r10, rcx
    r10 = v10607;

    // 0x140097da8: mov rsi, r10
    rsi = v10688;

    // 0x140097daf: mov rcx, r10
    rcx = v10688;

    // 0x140097db6: shr rsi, cl
    rsi = v10694;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v10743;

    // 0x140097e1c: mov rax, r10
    rax = v10780;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t398;
    *(uint8_t*)0x7fff001fee4e = t399;
    *(uint8_t*)0x7fff001fee4d = t400;
    *(uint8_t*)0x7fff001fee4c = t401;
    *(uint8_t*)0x7fff001fee4b = t402;
    *(uint8_t*)0x7fff001fee4a = t403;
    *(uint8_t*)0x7fff001fee49 = t404;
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
    *(uint8_t*)0x7fff001fee77 = t405;
    *(uint8_t*)0x7fff001fee76 = t406;
    *(uint8_t*)0x7fff001fee75 = t407;
    *(uint8_t*)0x7fff001fee74 = t408;
    *(uint8_t*)0x7fff001fee73 = t409;
    *(uint8_t*)0x7fff001fee72 = t410;
    *(uint8_t*)0x7fff001fee71 = t411;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t412;
    *(uint8_t*)0x7fff001fee96 = t413;
    *(uint8_t*)0x7fff001fee95 = t414;
    *(uint8_t*)0x7fff001fee94 = t415;
    *(uint8_t*)0x7fff001fee93 = t416;
    *(uint8_t*)0x7fff001fee92 = t417;
    *(uint8_t*)0x7fff001fee91 = t418;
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t419;
    *(uint8_t*)0x7fff001feece = t420;
    *(uint8_t*)0x7fff001feecd = t421;
    *(uint8_t*)0x7fff001feecc = t422;
    *(uint8_t*)0x7fff001feecb = t423;
    *(uint8_t*)0x7fff001feeca = t424;
    *(uint8_t*)0x7fff001feec9 = t425;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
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
    *(uint8_t*)0x7fff001fee27 = t426;
    *(uint8_t*)0x7fff001fee26 = t427;
    *(uint8_t*)0x7fff001fee25 = t428;
    *(uint8_t*)0x7fff001fee24 = t429;
    *(uint8_t*)0x7fff001fee23 = t430;
    *(uint8_t*)0x7fff001fee22 = t431;
    *(uint8_t*)0x7fff001fee21 = t432;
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
    *(uint8_t*)0x7fff001fef2f = t433;
    *(uint8_t*)0x7fff001fef2e = t434;
    *(uint8_t*)0x7fff001fef2d = t435;
    *(uint8_t*)0x7fff001fef2c = t436;
    *(uint8_t*)0x7fff001fef2b = t437;
    *(uint8_t*)0x7fff001fef2a = t438;
    *(uint8_t*)0x7fff001fef29 = t439;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t440;
    *(uint8_t*)0x7fff001fef3e = t441;
    *(uint8_t*)0x7fff001fef3d = t442;
    *(uint8_t*)0x7fff001fef3c = t443;
    *(uint8_t*)0x7fff001fef3b = t444;
    *(uint8_t*)0x7fff001fef3a = t445;
    *(uint8_t*)0x7fff001fef39 = t446;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t447;
    *(uint8_t*)0x7fff001fef46 = t448;
    *(uint8_t*)0x7fff001fef45 = t449;
    *(uint8_t*)0x7fff001fef44 = t450;
    *(uint8_t*)0x7fff001fef43 = t451;
    *(uint8_t*)0x7fff001fef42 = t452;
    *(uint8_t*)0x7fff001fef41 = t453;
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
    *(uint8_t*)0x7fff001fef67 = t454;
    *(uint8_t*)0x7fff001fef66 = t455;
    *(uint8_t*)0x7fff001fef65 = t456;
    *(uint8_t*)0x7fff001fef64 = t457;
    *(uint8_t*)0x7fff001fef63 = t458;
    *(uint8_t*)0x7fff001fef62 = t459;
    *(uint8_t*)0x7fff001fef61 = t460;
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
    *(uint8_t*)0x7fff001fef97 = t461;
    *(uint8_t*)0x7fff001fef96 = t462;
    *(uint8_t*)0x7fff001fef95 = t463;
    *(uint8_t*)0x7fff001fef94 = t464;
    *(uint8_t*)0x7fff001fef93 = t465;
    *(uint8_t*)0x7fff001fef92 = t466;
    *(uint8_t*)0x7fff001fef91 = t467;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t468;
    *(uint8_t*)0x7fff001fef9e = t469;
    *(uint8_t*)0x7fff001fef9d = t470;
    *(uint8_t*)0x7fff001fef9c = t471;
    *(uint8_t*)0x7fff001fef9b = t472;
    *(uint8_t*)0x7fff001fef9a = t473;
    *(uint8_t*)0x7fff001fef99 = t474;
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
    *(uint8_t*)0x7fff001fefb7 = t475;
    *(uint8_t*)0x7fff001fefb6 = t476;
    *(uint8_t*)0x7fff001fefb5 = t477;
    *(uint8_t*)0x7fff001fefb4 = t478;
    *(uint8_t*)0x7fff001fefb3 = t479;
    *(uint8_t*)0x7fff001fefb2 = t480;
    *(uint8_t*)0x7fff001fefb1 = t481;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14038e4bb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1416eeff4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1416ef005: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c9687c: push rbp
    *(uint8_t*)0x7fff001fee37 = t454;
    *(uint8_t*)0x7fff001fee36 = t455;
    *(uint8_t*)0x7fff001fee35 = t456;
    *(uint8_t*)0x7fff001fee34 = t457;
    *(uint8_t*)0x7fff001fee33 = t458;
    *(uint8_t*)0x7fff001fee32 = t459;
    *(uint8_t*)0x7fff001fee31 = t460;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c968b7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x96ccf72b318612eb;

    // 0x140c968ca: cmp r15, rax
    *(bytes<0>*)<sym> = 0x96ccf72b318612ec;

    // 0x140c968d1: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2838;

    // 0x140c968d8: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x140c96909: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x46735cb183e2b9ae;

    // 0x140c96910: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2921;

    // 0x140c969a3: mov qword ptr [rbp - 0xb8], r13
    *(uint64_t*)0x7fff001fed78 = v2794;

    // 0x140c969d9: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v3069;

    // 0x140c96a34: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c96a37: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x140c96a42: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3283;

    // 0x140c96a4e: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t482;
    *(uint8_t*)0x7fff001fed6e = t483;
    *(uint8_t*)0x7fff001fed6d = t484;
    *(uint8_t*)0x7fff001fed6c = t485;
    *(uint8_t*)0x7fff001fed6b = t486;
    *(uint8_t*)0x7fff001fed6a = t487;
    *(uint8_t*)0x7fff001fed69 = t488;
    *(uint64_t*)0x7fff001fed68 = v3296;

    // 0x140c96a6d: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t489;
    *(uint8_t*)0x7fff001fed66 = t490;
    *(uint8_t*)0x7fff001fed65 = t491;
    *(uint8_t*)0x7fff001fed64 = t492;
    *(uint8_t*)0x7fff001fed63 = t493;
    *(uint8_t*)0x7fff001fed62 = t494;
    *(uint8_t*)0x7fff001fed61 = t495;
    *(uint64_t*)0x7fff001fed60 = v3313;

    // 0x140c96a96: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3334;

    // 0x140c96b52: mov qword ptr [rsi + rdi], r9
    *(uint64_t*)0x7fff001fed50 = v3551;

    // 0x140c96b63: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2796;

    // 0x140c96ba6: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3680;

    // 0x140c96bbe: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v3713;

    // 0x140c96bdb: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x1ffffe;

    // 0x140c96d9f: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v4313;

    // 0x140c96daa: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v4330;

    // 0x140c96df2: cmp r8, rcx
    *(bytes<0>*)<sym> = t496;

    // 0x140c96dfd: and ecx, edx
    *(bytes<0>*)<sym> = t497;

    // 0x140c96e02: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t498;
    *(uint8_t*)0x7fff001fed9e = t499;
    *(uint8_t*)0x7fff001fed9d = t500;
    *(uint8_t*)0x7fff001fed9c = t501;
    *(uint8_t*)0x7fff001fed9b = t502;
    *(uint8_t*)0x7fff001fed9a = t503;
    *(uint8_t*)0x7fff001fed99 = t504;
    *(uint64_t*)0x7fff001fed98 = v4434;

    // 0x140c96eb0: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t505;
    *(uint8_t*)0x7fff001fedbe = t506;
    *(uint8_t*)0x7fff001fedbd = t507;
    *(uint8_t*)0x7fff001fedbc = t508;
    *(uint8_t*)0x7fff001fedbb = t509;
    *(uint8_t*)0x7fff001fedba = t510;
    *(uint8_t*)0x7fff001fedb9 = t511;
    *(uint64_t*)0x7fff001fedb8 = v4633;

    // 0x140c96ef3: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t512;
    *(uint8_t*)0x7fff001fedc6 = t513;
    *(uint8_t*)0x7fff001fedc5 = t514;
    *(uint8_t*)0x7fff001fedc4 = t515;
    *(uint8_t*)0x7fff001fedc3 = t516;
    *(uint8_t*)0x7fff001fedc2 = t517;
    *(uint8_t*)0x7fff001fedc1 = t518;
    *(uint64_t*)0x7fff001fedc0 = v4713;

    // 0x140c96f15: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t519;
    *(uint8_t*)0x7fff001fedce = t520;
    *(uint8_t*)0x7fff001fedcd = t521;
    *(uint8_t*)0x7fff001fedcc = t522;
    *(uint8_t*)0x7fff001fedcb = t523;
    *(uint8_t*)0x7fff001fedca = t524;
    *(uint8_t*)0x7fff001fedc9 = t525;
    *(uint64_t*)0x7fff001fedc8 = v4751;

    // 0x140c96f23: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4770;

    // 0x140c96f85: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t526;
    *(uint8_t*)0x7fff001fee1e = t527;
    *(uint8_t*)0x7fff001fee1d = t528;
    *(uint8_t*)0x7fff001fee1c = t529;
    *(uint8_t*)0x7fff001fee1b = t530;
    *(uint8_t*)0x7fff001fee1a = t531;
    *(uint8_t*)0x7fff001fee19 = t532;
    *(uint64_t*)0x7fff001fee18 = v4895;

    // 0x140c96fba: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4959;

    // 0x140c96fc8: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t533;
    *(uint8_t*)0x7fff001fedd6 = t534;
    *(uint8_t*)0x7fff001fedd5 = t535;
    *(uint8_t*)0x7fff001fedd4 = t536;
    *(uint8_t*)0x7fff001fedd3 = t537;
    *(uint8_t*)0x7fff001fedd2 = t538;
    *(uint8_t*)0x7fff001fedd1 = t539;
    *(uint64_t*)0x7fff001fedd0 = v4988;

    // 0x140c97096: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v5226;

    // 0x140c970b1: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v5259;

    // 0x140c970fd: cmp r15, rcx
    *(bytes<0>*)<sym> = t540;

    // 0x140c97112: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5371;

    // 0x140c971af: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v5426;

    // 0x140c97230: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v5681;

    // 0x140c9725a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5776;

    // 0x140c97285: mov qword ptr [r14], rcx
    *(uint8_t*)0x7fff001fee47 = t541;
    *(uint8_t*)0x7fff001fee46 = t542;
    *(uint8_t*)0x7fff001fee45 = t543;
    *(uint8_t*)0x7fff001fee44 = t544;
    *(uint8_t*)0x7fff001fee43 = t545;
    *(uint8_t*)0x7fff001fee42 = t546;
    *(uint8_t*)0x7fff001fee41 = t547;
    *(uint64_t*)0x7fff001fee40 = v5687;

    // 0x140c97288: mov qword ptr [r14 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t548;
    *(uint8_t*)0x7fff001fee4e = t549;
    *(uint8_t*)0x7fff001fee4d = t550;
    *(uint8_t*)0x7fff001fee4c = t551;
    *(uint8_t*)0x7fff001fee4b = t552;
    *(uint8_t*)0x7fff001fee4a = t553;
    *(uint8_t*)0x7fff001fee49 = t554;
    *(uint64_t*)0x7fff001fee48 = v5741;

    // 0x140c97296: movzx esi, sil
    *(bytes<0>*)<sym> = t555;
    *(bytes<0>*)<sym> = t556;

    // 0x140c972a7: mov qword ptr [r14 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t557;
    *(uint8_t*)0x7fff001fef9e = t558;
    *(uint8_t*)0x7fff001fef9d = t559;
    *(uint8_t*)0x7fff001fef9c = t560;
    *(uint8_t*)0x7fff001fef9b = t561;
    *(uint8_t*)0x7fff001fef9a = t562;
    *(uint8_t*)0x7fff001fef99 = t563;
    *(uint64_t*)0x7fff001fef98 = v5878;

    // 0x140c97337: mov qword ptr [r14 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v6042;

    // 0x140c97359: mov qword ptr [r14 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v6072;

    // 0x140c9739f: mov qword ptr [r14 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v6125;

    // 0x1413d596e: push rbp
    *(uint8_t*)0x7fff001fee37 = t564;
    *(uint8_t*)0x7fff001fee36 = t565;
    *(uint8_t*)0x7fff001fee35 = t566;
    *(uint8_t*)0x7fff001fee34 = t567;
    *(uint8_t*)0x7fff001fee33 = t568;
    *(uint8_t*)0x7fff001fee32 = t569;
    *(uint8_t*)0x7fff001fee31 = t570;
    *(uint64_t*)0x7fff001fee30 = v6314;

    // 0x1413d5989: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v6343;

    // 0x1413d59b1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x48896240e4816b7e;

    // 0x1413d59ba: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v6392;

    // 0x1413d59e8: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0xe;
    *(uint8_t*)0x7fff001fed4e = 0xfb;
    *(uint8_t*)0x7fff001fed4d = 0xc2;
    *(uint8_t*)0x7fff001fed4c = 0x75;
    *(uint8_t*)0x7fff001fed4b = 0x2c;
    *(uint8_t*)0x7fff001fed4a = 0xeb;
    *(uint8_t*)0x7fff001fed49 = 0x68;
    *(uint64_t*)0x7fff001fed48 = v6433;

    // 0x1413d5a04: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t571;
    *(uint8_t*)0x7fff001fed5e = t572;
    *(uint8_t*)0x7fff001fed5d = t573;
    *(uint8_t*)0x7fff001fed5c = t574;
    *(uint8_t*)0x7fff001fed5b = t575;
    *(uint8_t*)0x7fff001fed5a = t576;
    *(uint8_t*)0x7fff001fed59 = t577;
    *(uint64_t*)0x7fff001fed58 = v6463;

    // 0x1413d5a13: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t578;
    *(uint8_t*)0x7fff001fed66 = t579;
    *(uint8_t*)0x7fff001fed65 = t580;
    *(uint8_t*)0x7fff001fed64 = t581;
    *(uint8_t*)0x7fff001fed63 = t582;
    *(uint8_t*)0x7fff001fed62 = t583;
    *(uint8_t*)0x7fff001fed61 = t584;
    *(uint64_t*)0x7fff001fed60 = v6482;

    // 0x1413d5a2b: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x26125d510bced92e;

    // 0x1413d5a45: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v6341;

    // 0x1413d5a81: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t585;
    *(uint8_t*)0x7fff001fedee = t586;
    *(uint8_t*)0x7fff001feded = t587;
    *(uint8_t*)0x7fff001fedec = t588;
    *(uint8_t*)0x7fff001fedeb = t589;
    *(uint8_t*)0x7fff001fedea = t590;
    *(uint8_t*)0x7fff001fede9 = t591;
    *(uint64_t*)0x7fff001fede8 = v6599;

    // 0x1413d5a8a: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t592;
    *(uint8_t*)0x7fff001fed7e = t593;
    *(uint8_t*)0x7fff001fed7d = t594;
    *(uint8_t*)0x7fff001fed7c = t595;
    *(uint8_t*)0x7fff001fed7b = t596;
    *(uint8_t*)0x7fff001fed7a = t597;
    *(uint8_t*)0x7fff001fed79 = t598;
    *(uint64_t*)0x7fff001fed78 = v6612;

    // 0x1413d5a99: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t599;
    *(uint8_t*)0x7fff001fedf6 = t600;
    *(uint8_t*)0x7fff001fedf5 = t601;
    *(uint8_t*)0x7fff001fedf4 = t602;
    *(uint8_t*)0x7fff001fedf3 = t603;
    *(uint8_t*)0x7fff001fedf2 = t604;
    *(uint8_t*)0x7fff001fedf1 = t605;
    *(uint64_t*)0x7fff001fedf0 = v6625;

    // 0x1413d5aa5: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t606;
    *(uint8_t*)0x7fff001fed76 = t607;
    *(uint8_t*)0x7fff001fed75 = t608;
    *(uint8_t*)0x7fff001fed74 = t609;
    *(uint8_t*)0x7fff001fed73 = t610;
    *(uint8_t*)0x7fff001fed72 = t611;
    *(uint8_t*)0x7fff001fed71 = t612;
    *(uint64_t*)0x7fff001fed70 = v6638;

    // 0x1413d5ab4: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6651;

    // 0x1413d5ac3: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t613;
    *(uint8_t*)0x7fff001fed56 = t614;
    *(uint8_t*)0x7fff001fed55 = t615;
    *(uint8_t*)0x7fff001fed54 = t616;
    *(uint8_t*)0x7fff001fed53 = t617;
    *(uint8_t*)0x7fff001fed52 = t618;
    *(uint8_t*)0x7fff001fed51 = t619;
    *(uint64_t*)0x7fff001fed50 = v6664;

    // 0x1413d5ace: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6677;

    // 0x1413d5ae0: mov qword ptr [rdi + rbx], r10
    *(uint8_t*)0x7fff001ff03f = 0xc;
    *(uint8_t*)0x7fff001ff03e = 0x3c;
    *(uint8_t*)0x7fff001ff03d = 0xf7;
    *(uint8_t*)0x7fff001ff03c = 0xb1;
    *(uint8_t*)0x7fff001ff03b = 0x36;
    *(uint8_t*)0x7fff001ff03a = 0x9b;
    *(uint8_t*)0x7fff001ff039 = 0xd7;
    *(uint64_t*)0x7fff001ff038 = v6587;

    // 0x1413d5b1b: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6743;

    // 0x1413d5b62: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v6522;

    // 0x1413d5b6a: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v6845;

    // 0x1413d5b76: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6864;

    // 0x1413d5b99: cmp cx, ax
    *(bytes<0>*)<sym> = 0x1;

    // 0x1413d5bb6: cmp r11w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413d5bdd: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v6304;

    // 0x1413d5cc1: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0xe3;
    *(uint8_t*)0x7fff001fedfe = 0x4d;
    *(uint8_t*)0x7fff001fedfd = 0xd0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0xa9;
    *(uint8_t*)0x7fff001fedfa = 0xf6;
    *(uint8_t*)0x7fff001fedf9 = 0x5b;
    *(uint64_t*)0x7fff001fedf8 = v6356;

    // 0x1413d5cce: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7007;

    // 0x1413d5d1d: mov qword ptr [rdi + r13], rsi
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v7394;

    // 0x1413d5d21: mov qword ptr [r10 + r13], rsi
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v7394;

    // 0x1413d5d32: test r9d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413d5d58: cmp r15w, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413d5d67: test r8d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413d5d74: test edi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413d5e02: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0xaf;
    *(uint8_t*)0x7fff001fee06 = 0xf4;
    *(uint8_t*)0x7fff001fee05 = 0xbe;
    *(uint8_t*)0x7fff001fee04 = 0x50;
    *(uint8_t*)0x7fff001fee03 = 0x99;
    *(uint8_t*)0x7fff001fee02 = 0xbb;
    *(uint8_t*)0x7fff001fee01 = 0xbe;
    *(uint64_t*)0x7fff001fee00 = v7741;

    // 0x1413d5e74: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x1c;
    *(uint8_t*)0x7fff001feda9 = 0x7;
    *(uint64_t*)0x7fff001feda8 = v7862;

    // 0x1413d5f10: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v8038;

    // 0x1413d5f17: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7650;

    // 0x1413d5f23: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t620;
    *(uint8_t*)0x7fff001fed96 = t621;
    *(uint8_t*)0x7fff001fed95 = t622;
    *(uint8_t*)0x7fff001fed94 = t623;
    *(uint8_t*)0x7fff001fed93 = t624;
    *(uint8_t*)0x7fff001fed92 = t625;
    *(uint8_t*)0x7fff001fed91 = t626;
    *(uint64_t*)0x7fff001fed90 = v8073;

    // 0x1413d5f7d: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t627;
    *(uint8_t*)0x7fff001fedb6 = t628;
    *(uint8_t*)0x7fff001fedb5 = t629;
    *(uint8_t*)0x7fff001fedb4 = t630;
    *(uint8_t*)0x7fff001fedb3 = t631;
    *(uint8_t*)0x7fff001fedb2 = t632;
    *(uint8_t*)0x7fff001fedb1 = t633;
    *(uint64_t*)0x7fff001fedb0 = v8172;

    // 0x1413d5fb0: mov dword ptr [rcx + r8], edx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0xea;
    *(uint8_t*)0x7fff001ff020 = 0x60;
    *(uint32_t*)0x7fff001ff020 = 0xea60;

    // 0x1413d5fb4: and r13d, esi
    *(bytes<0>*)<sym> = t634;

    // 0x1413d5fb7: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t635;
    *(uint8_t*)0x7fff001feda6 = t636;
    *(uint8_t*)0x7fff001feda5 = t637;
    *(uint8_t*)0x7fff001feda4 = t638;
    *(uint8_t*)0x7fff001feda3 = t639;
    *(uint8_t*)0x7fff001feda2 = t640;
    *(uint8_t*)0x7fff001feda1 = t641;
    *(uint64_t*)0x7fff001feda0 = v8244;

    // 0x1413d5fed: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t642;
    *(uint8_t*)0x7fff001fee16 = t643;
    *(uint8_t*)0x7fff001fee15 = t644;
    *(uint8_t*)0x7fff001fee14 = t645;
    *(uint8_t*)0x7fff001fee13 = t646;
    *(uint8_t*)0x7fff001fee12 = t647;
    *(uint8_t*)0x7fff001fee11 = t648;
    *(uint64_t*)0x7fff001fee10 = v8313;

    // 0x1413d6095: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t649;
    *(uint8_t*)0x7fff001fedc6 = t650;
    *(uint8_t*)0x7fff001fedc5 = t651;
    *(uint8_t*)0x7fff001fedc4 = t652;
    *(uint8_t*)0x7fff001fedc3 = t653;
    *(uint8_t*)0x7fff001fedc2 = t654;
    *(uint8_t*)0x7fff001fedc1 = t655;
    *(uint64_t*)0x7fff001fedc0 = v8502;

    // 0x1413d60a1: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8521;

    // 0x1413d6100: cmp r10, rax
    *(bytes<0>*)<sym> = t656;

    // 0x1413d612e: movzx ecx, sil
    *(bytes<0>*)<sym> = t657;
    *(bytes<0>*)<sym> = t658;

    // 0x1413d6132: and r8d, ecx
    *(bytes<0>*)<sym> = t659;

    // 0x1413d6135: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t660;
    *(uint8_t*)0x7fff001fee26 = t661;
    *(uint8_t*)0x7fff001fee25 = t662;
    *(uint8_t*)0x7fff001fee24 = t663;
    *(uint8_t*)0x7fff001fee23 = t664;
    *(uint8_t*)0x7fff001fee22 = t665;
    *(uint8_t*)0x7fff001fee21 = t666;
    *(uint64_t*)0x7fff001fee20 = v8703;

    // 0x1413d614a: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t667;
    *(uint8_t*)0x7fff001fedd6 = t668;
    *(uint8_t*)0x7fff001fedd5 = t669;
    *(uint8_t*)0x7fff001fedd4 = t670;
    *(uint8_t*)0x7fff001fedd3 = t671;
    *(uint8_t*)0x7fff001fedd2 = t672;
    *(uint8_t*)0x7fff001fedd1 = t673;
    *(uint64_t*)0x7fff001fedd0 = v8561;

    // 0x1413d6166: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t674;
    *(uint8_t*)0x7fff001fedce = t675;
    *(uint8_t*)0x7fff001fedcd = t676;
    *(uint8_t*)0x7fff001fedcc = t677;
    *(uint8_t*)0x7fff001fedcb = t678;
    *(uint8_t*)0x7fff001fedca = t679;
    *(uint8_t*)0x7fff001fedc9 = t680;
    *(uint64_t*)0x7fff001fedc8 = v8776;

    // 0x1413d61e2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8922;

    // 0x1413d61f9: cmp rax, rcx
    *(bytes<0>*)<sym> = t681;

    // 0x1413d6225: and edi, r8d
    *(bytes<0>*)<sym> = t682;

    // 0x1413d623e: cmp rbx, rcx
    *(bytes<0>*)<sym> = t683;

    // 0x1413d6281: mov qword ptr [rcx + r14], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v9096;

    // 0x1413d629c: cmp rbx, rax
    *(bytes<0>*)<sym> = t684;

    // 0x1413d62a3: and r14d, edx
    *(bytes<0>*)<sym> = t685;

    // 0x1413d62a6: and r14d, edi
    *(bytes<0>*)<sym> = t686;

    // 0x1413d6319: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t687;
    *(uint8_t*)0x7fff001fee2e = t688;
    *(uint8_t*)0x7fff001fee2d = t689;
    *(uint8_t*)0x7fff001fee2c = t690;
    *(uint8_t*)0x7fff001fee2b = t691;
    *(uint8_t*)0x7fff001fee2a = t692;
    *(uint8_t*)0x7fff001fee29 = t693;
    *(uint64_t*)0x7fff001fee28 = v9310;

    // 0x1413d63b8: and ebx, r15d
    *(bytes<0>*)<sym> = t694;

    // 0x1413d63ff: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t695;
    *(uint8_t*)0x7fff001fee1e = t696;
    *(uint8_t*)0x7fff001fee1d = t697;
    *(uint8_t*)0x7fff001fee1c = t698;
    *(uint8_t*)0x7fff001fee1b = t699;
    *(uint8_t*)0x7fff001fee1a = t700;
    *(uint8_t*)0x7fff001fee19 = t701;
    *(uint64_t*)0x7fff001fee18 = v9555;

    // 0x1413d6444: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t702;
    *(uint8_t*)0x7fff001fee46 = t703;
    *(uint8_t*)0x7fff001fee45 = t704;
    *(uint8_t*)0x7fff001fee44 = t705;
    *(uint8_t*)0x7fff001fee43 = t706;
    *(uint8_t*)0x7fff001fee42 = t707;
    *(uint8_t*)0x7fff001fee41 = t708;
    *(uint64_t*)0x7fff001fee40 = v9627;

    // 0x1413d6448: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t709;
    *(uint8_t*)0x7fff001fee4e = t710;
    *(uint8_t*)0x7fff001fee4d = t711;
    *(uint8_t*)0x7fff001fee4c = t712;
    *(uint8_t*)0x7fff001fee4b = t713;
    *(uint8_t*)0x7fff001fee4a = t714;
    *(uint8_t*)0x7fff001fee49 = t715;
    *(uint64_t*)0x7fff001fee48 = v9617;

    // 0x1413d647b: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x7d;
    *(uint8_t*)0x7fff001fee26 = 0x57;
    *(uint8_t*)0x7fff001fee25 = 0x52;
    *(uint8_t*)0x7fff001fee24 = 0xa2;
    *(uint8_t*)0x7fff001fee23 = 0x62;
    *(uint8_t*)0x7fff001fee22 = 0x67;
    *(uint8_t*)0x7fff001fee21 = 0x68;
    *(uint64_t*)0x7fff001fee20 = v9680;

    // 0x1413d64a0: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t716;
    *(uint8_t*)0x7fff001fee76 = t717;
    *(uint8_t*)0x7fff001fee75 = t718;
    *(uint8_t*)0x7fff001fee74 = t719;
    *(uint8_t*)0x7fff001fee73 = t720;
    *(uint8_t*)0x7fff001fee72 = t721;
    *(uint8_t*)0x7fff001fee71 = t722;
    *(uint64_t*)0x7fff001fee70 = v9731;

    // 0x1413d64d0: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t723;
    *(uint8_t*)0x7fff001fef2e = t724;
    *(uint8_t*)0x7fff001fef2d = t725;
    *(uint8_t*)0x7fff001fef2c = t726;
    *(uint8_t*)0x7fff001fef2b = t727;
    *(uint8_t*)0x7fff001fef2a = t728;
    *(uint8_t*)0x7fff001fef29 = t729;
    *(uint64_t*)0x7fff001fef28 = v9783;

    // 0x1413d6501: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t730;
    *(uint8_t*)0x7fff001fef36 = t731;
    *(uint8_t*)0x7fff001fef35 = t732;
    *(uint8_t*)0x7fff001fef34 = t733;
    *(uint8_t*)0x7fff001fef33 = t734;
    *(uint8_t*)0x7fff001fef32 = t735;
    *(uint8_t*)0x7fff001fef31 = t736;
    *(uint64_t*)0x7fff001fef30 = v9848;

    // 0x1413d651e: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t737;
    *(uint8_t*)0x7fff001fefb6 = t738;
    *(uint8_t*)0x7fff001fefb5 = t739;
    *(uint8_t*)0x7fff001fefb4 = t740;
    *(uint8_t*)0x7fff001fefb3 = t741;
    *(uint8_t*)0x7fff001fefb2 = t742;
    *(uint8_t*)0x7fff001fefb1 = t743;
    *(uint64_t*)0x7fff001fefb0 = v9883;

    // 0x1413d6540: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t744;
    *(uint8_t*)0x7fff001fefde = t745;
    *(uint8_t*)0x7fff001fefdd = t746;
    *(uint8_t*)0x7fff001fefdc = t747;
    *(uint8_t*)0x7fff001fefdb = t748;
    *(uint8_t*)0x7fff001fefda = t749;
    *(uint8_t*)0x7fff001fefd9 = t750;
    *(uint64_t*)0x7fff001fefd8 = v9930;

    // 0x1413d655f: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t751;
    *(uint8_t*)0x7fff001fefe6 = t752;
    *(uint8_t*)0x7fff001fefe5 = t753;
    *(uint8_t*)0x7fff001fefe4 = t754;
    *(uint8_t*)0x7fff001fefe3 = t755;
    *(uint8_t*)0x7fff001fefe2 = t756;
    *(uint8_t*)0x7fff001fefe1 = t757;
    *(uint64_t*)0x7fff001fefe0 = v9969;

    // 0x1403a1196: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x11;
    *(uint64_t*)0x7fff001fee38 = 0x1403a119b;

    // 0x1403a11a3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x11;
    *(uint64_t*)0x7fff001feff8 = 0x1403a11a7;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t758;
    *(uint8_t*)0x7fff001feff6 = t759;
    *(uint8_t*)0x7fff001feff5 = t760;
    *(uint8_t*)0x7fff001feff4 = t761;
    *(uint8_t*)0x7fff001feff3 = t762;
    *(uint8_t*)0x7fff001feff2 = t763;
    *(uint8_t*)0x7fff001feff1 = t764;
    *(uint64_t*)0x7fff001feff0 = v10104;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t765;
    *(uint8_t*)0x7fff001fefee = t766;
    *(uint8_t*)0x7fff001fefed = t767;
    *(uint8_t*)0x7fff001fefec = t768;
    *(uint8_t*)0x7fff001fefeb = t769;
    *(uint8_t*)0x7fff001fefea = t770;
    *(uint8_t*)0x7fff001fefe9 = t771;
    *(uint64_t*)0x7fff001fefe8 = v10080;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t772;
    *(uint8_t*)0x7fff001fefe6 = t773;
    *(uint8_t*)0x7fff001fefe5 = t774;
    *(uint8_t*)0x7fff001fefe4 = t775;
    *(uint8_t*)0x7fff001fefe3 = t776;
    *(uint8_t*)0x7fff001fefe2 = t777;
    *(uint8_t*)0x7fff001fefe1 = t778;
    *(uint64_t*)0x7fff001fefe0 = v10102;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10078;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t779;
    *(uint8_t*)0x7fff001fefd6 = t780;
    *(uint8_t*)0x7fff001fefd5 = t781;
    *(uint8_t*)0x7fff001fefd4 = t782;
    *(uint8_t*)0x7fff001fefd3 = t783;
    *(uint8_t*)0x7fff001fefd2 = t784;
    *(uint8_t*)0x7fff001fefd1 = t785;
    *(uint64_t*)0x7fff001fefd0 = v10088;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t786;
    *(uint8_t*)0x7fff001fefce = t787;
    *(uint8_t*)0x7fff001fefcd = t788;
    *(uint8_t*)0x7fff001fefcc = t789;
    *(uint8_t*)0x7fff001fefcb = t790;
    *(uint8_t*)0x7fff001fefca = t791;
    *(uint8_t*)0x7fff001fefc9 = t792;
    *(uint64_t*)0x7fff001fefc8 = v10120;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t793;
    *(uint8_t*)0x7fff001fefc6 = t794;
    *(uint8_t*)0x7fff001fefc5 = t795;
    *(uint8_t*)0x7fff001fefc4 = t796;
    *(uint8_t*)0x7fff001fefc3 = t797;
    *(uint8_t*)0x7fff001fefc2 = t798;
    *(uint8_t*)0x7fff001fefc1 = t799;
    *(uint64_t*)0x7fff001fefc0 = v10110;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t800;
    *(uint8_t*)0x7fff001fefbe = t801;
    *(uint8_t*)0x7fff001fefbd = t802;
    *(uint8_t*)0x7fff001fefbc = t803;
    *(uint8_t*)0x7fff001fefbb = t804;
    *(uint8_t*)0x7fff001fefba = t805;
    *(uint8_t*)0x7fff001fefb9 = t806;
    *(uint64_t*)0x7fff001fefb8 = v10118;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t807;
    *(uint8_t*)0x7fff001fef16 = t808;
    *(uint8_t*)0x7fff001fef15 = t809;
    *(uint8_t*)0x7fff001fef14 = t810;
    *(uint8_t*)0x7fff001fef13 = t811;
    *(uint8_t*)0x7fff001fef12 = t812;
    *(uint8_t*)0x7fff001fef11 = t813;
    *(uint64_t*)0x7fff001fef10 = v10124;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x23;
    *(uint8_t*)0x7fff001feed2 = 0xc3;
    *(uint8_t*)0x7fff001feed1 = 0x46;
    *(uint64_t*)0x7fff001feed0 = v10341;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001feecf = t814;
    *(uint8_t*)0x7fff001feece = t815;
    *(uint8_t*)0x7fff001feecd = t816;
    *(uint8_t*)0x7fff001feecc = t817;
    *(uint8_t*)0x7fff001feecb = t818;
    *(uint8_t*)0x7fff001feeca = t819;
    *(uint8_t*)0x7fff001feec9 = t820;
    *(uint64_t*)0x7fff001feec8 = v10252;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feec7 = t821;
    *(uint8_t*)0x7fff001feec6 = t822;
    *(uint8_t*)0x7fff001feec5 = t823;
    *(uint8_t*)0x7fff001feec4 = t824;
    *(uint8_t*)0x7fff001feec3 = t825;
    *(uint8_t*)0x7fff001feec2 = t826;
    *(uint8_t*)0x7fff001feec1 = t827;
    *(uint64_t*)0x7fff001feec0 = v10250;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feebf = 0xc;
    *(uint8_t*)0x7fff001feebe = 0x3c;
    *(uint8_t*)0x7fff001feebd = 0xf7;
    *(uint8_t*)0x7fff001feebc = 0xb1;
    *(uint8_t*)0x7fff001feebb = 0x36;
    *(uint8_t*)0x7fff001feeba = 0x9b;
    *(uint8_t*)0x7fff001feeb9 = 0xd7;
    *(uint64_t*)0x7fff001feeb8 = v10269;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x15;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fee87 = 0x6e;
    *(uint8_t*)0x7fff001fee86 = 0xe;
    *(uint8_t*)0x7fff001fee85 = 0xf6;
    *(uint8_t*)0x7fff001fee84 = 0x51;
    *(uint8_t*)0x7fff001fee83 = 0x5c;
    *(uint8_t*)0x7fff001fee82 = 0x70;
    *(uint8_t*)0x7fff001fee81 = 0x10;
    *(uint64_t*)0x7fff001fee80 = v10503;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v10540;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fee77 = 0x16;
    *(uint8_t*)0x7fff001fee76 = 0xe1;
    *(uint8_t*)0x7fff001fee75 = 0x72;
    *(uint8_t*)0x7fff001fee74 = 0x3a;
    *(uint8_t*)0x7fff001fee73 = 0xc;
    *(uint8_t*)0x7fff001fee72 = 0x47;
    *(uint8_t*)0x7fff001fee71 = 0x6b;
    *(uint64_t*)0x7fff001fee70 = v10553;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
