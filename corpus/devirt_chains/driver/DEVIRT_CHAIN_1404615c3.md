# Devirtualized pseudocode — chain driver_1404615c3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404615c3` |
| seed | `0xca4ea2464bbb92ed` |
| insns_emulated | `1495` |
| expected_insns | `4059` |
| halt_reason | `cpu_fault=3 (disasm='rdmsr' va=0x14042a033)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14042a033` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1239 |
| raw mem_writes | 2182 |
| stmts after lifting | 3421 |
| constant-only writes before fold | 1550 |
| constant-only writes after fold  | 1550 |
| byte-stores coalesced | 228 |
| stmts killed by DCE | 1100 |
| CSE duplicate RHS avoided | 88 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x94854225d1ac7ce4
   rcx = 0xc0000080
   rdx = 0x9485422491ac3f21
   r12 = 0x7fff001fed28
   r13 = 0x0
   rsp = 0x7fff001fed18
   rip = 0x14042a033
```

## CSE common sub-expressions

```
    t1 = (v2979 ^ v2977)
    t2 = (v2981 * v2977)
    t3 = (v2992 >> 0x3c)
    t4 = (v3001 >> 0x20)
    t5 = (v3003 >> (zext<64>(extract<7:0>(v2994)) & 0x3f))
    t6 = (v3010 ^ v2988)
    t7 = (v3038 * v2977)
    t8 = (v3051 ^ v3049)
    t9 = (v3053 * v3049)
   t10 = (v3064 >> 0x3c)
   t11 = (v3073 >> 0x20)
   t12 = (v3075 >> (zext<64>(extract<7:0>(v3066)) & 0x3f))
   t13 = (v3082 ^ v3060)
   t14 = (v3089 * v3049)
   t15 = (v3045 ^ v3096)
   t16 = (v3111 ^ v3109)
   t17 = (v3124 * v3109)
   t18 = (v3135 >> 0x3c)
   t19 = (v3144 >> 0x20)
   t20 = (v3146 >> (zext<64>(extract<7:0>(v3137)) & 0x3f))
   t21 = (v3160 ^ v3100)
   t22 = (v3153 ^ v3131)
   t23 = (v3180 * v3109)
   t24 = (v3187 ^ v3107)
   t25 = (v3211 ^ v3209)
   t26 = (v3213 * v3209)
   t27 = (v3224 >> 0x3c)
   t28 = (v3233 >> 0x20)
   t29 = (v3235 >> (zext<64>(extract<7:0>(v3226)) & 0x3f))
   t30 = (v3249 ^ v3191)
   t31 = (v3242 ^ v3220)
   t32 = (v3269 * v3209)
   t33 = (v3276 ^ v3107)
   t34 = (v3287 ^ v3280)
   t35 = (v3696 | v3289)
   t36 = (v3698 | v3162)
   t37 = concat(extract<63:8>(v3705), ((v3710 == 0) ? 0x1 : 0x0))
   t38 = concat(extract<63:8>(v3705), (((v3710 == 0) ? 0x1 : 0x0) | 0x1))
   t39 = concat(extract<63:8>(v3705), ((((v3710 == 0) ? 0x1 : 0x0) | 0x1) & 0x45))
   t40 = zext<?>(v3729)
   t41 = (v3750 * v3732)
   t42 = (v3756 + v3752)
   t43 = (v4252 ^ v4250)
   t44 = (v4254 * v4250)
   t45 = (v4265 >> 0x3c)
   t46 = (v4274 >> 0x20)
   t47 = (v4276 >> (zext<64>(extract<7:0>(v4267)) & 0x3f))
   t48 = (v4283 ^ v4261)
   t49 = (v4299 ^ v4297)
   t50 = (v4301 * v4297)
   t51 = (v4312 >> 0x3c)
   t52 = (v4321 >> 0x20)
   t53 = (v4323 >> (zext<64>(extract<7:0>(v4314)) & 0x3f))
   t54 = (v4290 * v4250)
   t55 = (v4330 ^ v4308)
   t56 = (v4341 * v4297)
   t57 = (v4348 ^ v4337)
   t58 = (v4361 ^ v4359)
   t59 = (v4363 * v4359)
   t60 = (v4374 >> 0x3c)
   t61 = (v4383 >> 0x20)
   t62 = (v4385 >> (zext<64>(extract<7:0>(v4376)) & 0x3f))
   t63 = (v4399 + v4352)
   t64 = (v4392 ^ v4370)
   t65 = (v4409 * v4359)
   t66 = (v4416 ^ v4337)
   t67 = (v4427 ^ v4420)
   t68 = (v4438 ^ v4436)
   t69 = (v4440 * v4436)
   t70 = (v4451 >> 0x3c)
   t71 = (v4460 >> 0x20)
   t72 = (v4462 >> (zext<64>(extract<7:0>(v4453)) & 0x3f))
   t73 = (v4469 ^ v4447)
   t74 = (v4476 * v4436)
   t75 = (v4483 ^ v4337)
   t76 = (v4494 ^ v4487)
   t77 = (v3766 * v2049)
   t78 = (v4496 | v4429)
   t79 = concat(0x0, ((v4530 == 1) ? 0x1 : 0x0))
   t80 = (v4248 ^ v4534)
   t81 = (v4536 * v4534)
   t82 = (v4547 >> 0x3c)
   t83 = (v4556 >> 0x20)
   t84 = (v4558 >> (zext<64>(extract<7:0>(v4549)) & 0x3f))
   t85 = (v4565 ^ v4543)
   t86 = (v4572 * v4534)
   t87 = (v4579 ^ v4337)
   t88 = concat(0x0, ((v4598 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v4604)
   t90 = (v4605 * v4401)
   t91 = -(v4888)
   t92 = (v4909 - v4616)
   t93 = (v4911 + 0x95b3c)
   t94 = (v5282 | v3162)
   t95 = (v5274 + v5293)
   t96 = (v5332 + v5324)
   t97 = (v5284 | v3289)
   t98 = concat(0x0, ((v5371 == 1) ? 0x1 : 0x0))
   t99 = (v5496 ^ v5494)
  t100 = (v5498 * v5494)
  t101 = (v5509 >> 0x3c)
  t102 = (v5518 >> 0x20)
  t103 = (v5520 >> (zext<64>(extract<7:0>(v5511)) & 0x3f))
  t104 = (v5527 ^ v5505)
  t105 = (v5552 * v5494)
  t106 = (v5559 ^ v3107)
  t107 = (v5324 + v5563)
  t108 = (v5580 + v5572)
  t109 = (v5646 + v5598)
  t110 = (v5324 + v5667)
  t111 = (v5710 + v5702)
  t112 = (v5720 + v5722)
  t113 = (v5764 + v5756)
  t114 = (v5801 * v5809)
  t115 = (v5811 + v5799)
  t116 = (v5834 - v5836)
  t117 = (v5838 * v5809)
  t118 = (v5846 + v5836)
  t119 = (v5869 - v5871)
  t120 = (v5873 * v5809)
  t121 = (v5881 + v5871)
  t122 = zext<?>(v5906)
  t123 = -(v5907)
  t124 = (v5911 * v5809)
  t125 = (v5919 + v5907)
  t126 = (v5931 - v5933)
  t127 = (v5935 * v5809)
  t128 = (v5943 + v5933)
  t129 = (v5957 - v5955)
  t130 = concat(extract<63:8>(v5947), 0x1)
  t131 = (v6110 + v5955)
  t132 = (v5904 - v6133)
  t133 = (v6135 * v5809)
  t134 = (v6143 + v6133)
  t135 = (v6166 - v6168)
  t136 = (v6170 * v5809)
  t137 = (v6178 + v6168)
  t138 = (v6201 - v6203)
  t139 = (v6205 * v5809)
  t140 = (v6213 + v6203)
  t141 = (v6426 - v6418)
  t142 = (v6406 + v6428)
  t143 = (v6448 + v6418)
  t144 = (v6466 + v6468)
  t145 = (v6470 + 0x18810)
  t146 = (v6497 + v5563)
  t147 = (v6649 + v5778)
  t148 = zext<?>(v6710)
  t149 = zext<?>(v6825)
  t150 = zext<?>(v6864)
  t151 = zext<?>(v6903)
  t152 = zext<?>(v7018)
  t153 = zext<?>(v7247)
  t154 = zext<?>(v7286)
  t155 = zext<?>(v7325)
  t156 = zext<?>(v7402)
  t157 = zext<?>(v7517)
  t158 = zext<?>(v7594)
  t159 = (v7730 + v7728)
  t160 = (v7751 + v7728)
  t161 = (v7732 + 0x140003dc3)
  t162 = (v7780 + v7772)
  t163 = (v7848 ^ v7846)
  t164 = concat(0x0, (((~(v7882) & ~(v7886)) == 1) ? 0x1 : 0x0))
  t165 = (v7904 - v7850)
  t166 = (v7914 + v7906)
  t167 = (v7916 * v7890)
  t168 = (v7850 + v7842)
  t169 = (v7941 + v7937)
  t170 = (v8093 ^ v7846)
  t171 = (v8102 - v8095)
  t172 = (v8112 + v8104)
  t173 = (v8114 * v7890)
  t174 = (v8095 + v7842)
  t175 = (v8126 + v8122)
  t176 = (v8155 ^ v7846)
  t177 = (v8164 - v8157)
  t178 = (v8174 + v8166)
  t179 = (v8176 * v7890)
  t180 = (v8157 + v7842)
  t181 = (v8188 + v8184)
  t182 = (v8217 ^ v7846)
  t183 = (v8226 - v8219)
  t184 = (v8236 + v8228)
  t185 = (v8238 * v7890)
  t186 = (v8219 + v7842)
  t187 = (v8250 + v8246)
  t188 = (v8279 ^ v7846)
  t189 = (v8288 - v8281)
  t190 = (v8298 + v8290)
  t191 = (v8300 * v7890)
  t192 = (v8281 + v7842)
  t193 = (v8312 + v8308)
  t194 = (v8341 ^ v7846)
  t195 = (v8350 - v8343)
  t196 = (v8360 + v8352)
  t197 = (v8362 * v7890)
  t198 = (v8343 + v7842)
  t199 = (v8374 + v8370)
  t200 = (v8403 ^ v7846)
  t201 = (v8412 - v8405)
  t202 = (v8422 + v8414)
  t203 = (v8424 * v7890)
  t204 = (v8405 + v7842)
  t205 = (v8436 + v8432)
  t206 = (v8467 ^ v7846)
  t207 = (v8476 - v8469)
  t208 = (v8486 + v8478)
  t209 = (v8488 * v7890)
  t210 = (v8469 + v7842)
  t211 = (v8500 + v8496)
  t212 = (v8531 ^ v7846)
  t213 = (v8540 - v8533)
  t214 = (v8550 + v8542)
  t215 = (v8562 + v8533)
  t216 = (v8578 ^ v7846)
  t217 = (v8587 + v8580)
  t218 = (v8552 * v7890)
  t219 = (v8612 ^ v7846)
  t220 = (v8614 + v7983)
  t221 = (v7892 - v8621)
  t222 = (v8637 + v8629)
  t223 = (v8639 * v7890)
  t224 = (v8647 + v8621)
  t225 = (v8672 ^ v7846)
  t226 = (v8681 - v8674)
  t227 = (v8691 + v8683)
  t228 = (v8693 * v7890)
  t229 = (v8674 + v7842)
  t230 = (v8705 + v8701)
  t231 = (v8721 ^ v7846)
  t232 = (v8748 + v8723)
  t233 = (0xffffffffffffffff + zext<?>(v8752))
  t234 = zext<?>(v8788)
  t235 = zext<?>(v8791)
  t236 = zext<?>(v8794)
  t237 = (v8818 ^ v7846)
  t238 = (v8827 - v8820)
  t239 = (v8837 + v8829)
  t240 = (v8839 * v7890)
  t241 = (v8820 + v7842)
  t242 = (v8851 + v8847)
  t243 = (v8888 ^ v7846)
  t244 = (v8897 - v8890)
  t245 = (v8907 + v8899)
  t246 = (v8909 * v7890)
  t247 = (v8890 + v7842)
  t248 = (v8921 + v8917)
  t249 = (v8958 ^ v7846)
  t250 = (v8967 - v8960)
  t251 = (v9001 + v8960)
  t252 = (v8969 + v7896)
  t253 = (v9028 * v7890)
  t254 = (v9053 ^ v7846)
  t255 = (v7896 - v9055)
  t256 = (v9070 + v9062)
  t257 = (v9072 * v7890)
  t258 = (v9055 + v7842)
  t259 = (v9084 + v9080)
  t260 = (v9100 ^ v7846)
  t261 = (v9109 + v9102)
  t262 = (v9136 ^ v9132)
  t263 = (v9138 * v9132)
  t264 = (v9149 >> 0x3c)
  t265 = (v9158 >> 0x20)
  t266 = (v9160 >> (zext<64>(extract<7:0>(v9151)) & 0x3f))
  t267 = (v9167 ^ v9145)
  t268 = (v9183 ^ v9181)
  t269 = (v9185 * v9181)
  t270 = (v9196 >> 0x3c)
  t271 = (v9205 >> 0x20)
  t272 = (v9207 >> (zext<64>(extract<7:0>(v9198)) & 0x3f))
  t273 = (v9174 * v9132)
  t274 = (v9214 ^ v9192)
  t275 = (v9225 * v9181)
  t276 = (v9221 ^ v9232)
  t277 = (v9247 ^ v9243)
  t278 = (v9249 * v9243)
  t279 = (v9260 >> 0x3c)
  t280 = (v9269 >> 0x20)
  t281 = (v9271 >> (zext<64>(extract<7:0>(v9262)) & 0x3f))
  t282 = (v9285 + v9236)
  t283 = (v9278 ^ v9256)
  t284 = (v9295 * v9243)
  t285 = (v9302 ^ v9232)
  t286 = concat(extract<63:8>(v8246), ((v9321 == 1) ? 0x1 : 0x0))
  t287 = (v9331 ^ v9329)
  t288 = (v9333 * v9329)
  t289 = (v9344 >> 0x3c)
  t290 = (v9353 >> 0x20)
  t291 = (v9355 >> (zext<64>(extract<7:0>(v9346)) & 0x3f))
  t292 = (v9362 ^ v9340)
  t293 = (v9369 * v9329)
  t294 = (v9376 ^ v9232)
  t295 = concat(0x0, ((v9402 == 1) ? 0x1 : 0x0))
  t296 = zext<?>(v9406)
  t297 = (v9418 ^ v9416)
  t298 = (v9420 * v9416)
  t299 = (v9431 >> 0x3c)
  t300 = (v9440 >> 0x20)
  t301 = (v9442 >> (zext<64>(extract<7:0>(v9433)) & 0x3f))
  t302 = (v9449 ^ v9427)
  t303 = (v9456 * v9416)
  t304 = (v9463 ^ v9232)
  t305 = concat(extract<63:8>(v9474), (((v9402 == 1) ? 0x1 : 0x0) & ((v9321 == 1) ? 0x1 : 0x0)))
  t306 = concat(0x0, ((v9498 == 1) ? 0x1 : 0x0))
  t307 = zext<?>(v9502)
  t308 = (v9516 ^ v9512)
  t309 = (v9518 * v9512)
  t310 = (v9529 >> 0x3c)
  t311 = (v9538 >> 0x20)
  t312 = (v9540 >> (zext<64>(extract<7:0>(v9531)) & 0x3f))
  t313 = (v9556 ^ v9554)
  t314 = (v9558 * v9554)
  t315 = (v9569 >> 0x3c)
  t316 = (v9578 >> 0x20)
  t317 = (v9580 >> (zext<64>(extract<7:0>(v9571)) & 0x3f))
  t318 = (v9547 ^ v9525)
  t319 = (v9594 * v9512)
  t320 = (v9587 ^ v9565)
  t321 = (v9605 * v9554)
  t322 = (v9612 ^ v9601)
  t323 = (v9623 ^ v9616)
  t324 = (v9634 ^ v9632)
  t325 = (v9636 * v9632)
  t326 = (v9647 >> 0x3c)
  t327 = (v9656 >> 0x20)
  t328 = (v9658 >> (zext<64>(extract<7:0>(v9649)) & 0x3f))
  t329 = (v9665 ^ v9643)
  t330 = (v9672 * v9632)
  t331 = (v9679 ^ v9601)
  t332 = (v9690 ^ v9683)
  t333 = (v9701 ^ v9699)
  t334 = (v9703 * v9699)
  t335 = (v9714 >> 0x3c)
  t336 = (v9723 >> 0x20)
  t337 = (v9725 >> (zext<64>(extract<7:0>(v9716)) & 0x3f))
  t338 = (v9692 | v9625)
  t339 = (v9732 ^ v9710)
  t340 = (v9746 * v9699)
  t341 = (v9753 ^ v9601)
  t342 = (v9764 ^ v9757)
  t343 = zext<?>(v9774)
  t344 = zext<?>(v9777)
  t345 = (v9287 * v9778)
  t346 = zext<?>(v9800)
  t347 = zext<?>(v9816)
  t348 = (v9824 - v9796)
  t349 = (v9826 * v9817)
  t350 = (v9766 | v9739)
  t351 = zext<?>(v9852)
  t352 = concat(extract<63:8>(v9853), ~(extract<7:0>(v7846)))
  t353 = concat(0x0, ((v9850 == 1) ? 0x1 : 0x0))
  t354 = concat(extract<63:8>(v9853), (~(extract<7:0>(v7846)) | ((v7861 == 1) ? 0x1 : 0x0)))
  t355 = zext<?>(v9866)
  t356 = zext<?>(v9869)
  t357 = zext<?>(v9878)
  t358 = zext<?>(v9881)
  t359 = (v9882 | v9870)
  t360 = (v9896 * v9889)
  t361 = (v9904 ^ v9902)
  t362 = (v9906 * v9902)
  t363 = (v9917 >> 0x3c)
  t364 = (v9926 >> 0x20)
  t365 = (v9928 >> (zext<64>(extract<7:0>(v9919)) & 0x3f))
  t366 = (v9942 + v9898)
  t367 = (v9944 * v9514)
  t368 = (v9935 ^ v9913)
  t369 = (v9956 * v9902)
  t370 = (v9963 ^ v9601)
  t371 = (v9967 - v9796)
  t372 = (v9974 - v9834)
  t373 = (v9990 + v9982)
  t374 = (v9796 + v7814)
  t375 = (v10000 + v9834)
  t376 = (v10016 + v10008)
  t377 = (v9992 * v9870)
  t378 = (v10018 + v10026)
  t379 = (v10038 ^ v7846)
  t380 = (v10047 | v9778)
  t381 = (v10049 | v9870)
  t382 = (v10065 - v10063)
  t383 = (v10067 * v10056)
  t384 = (v10075 + v10063)
  t385 = (v10063 - v10040)
  t386 = (v10095 + v10087)
  t387 = (v10105 + v10040)
  t388 = (v10097 * v10056)
  t389 = (v10107 + v10115)
  t390 = (v10162 - v10164)
  t391 = (v10166 * v10056)
  t392 = (v10174 + v10164)
  t393 = (v10199 ^ v7846)
  t394 = (v10208 - v10201)
  t395 = (v10201 + v10218)
  t396 = (v10228 + v10220)
  t397 = (v10210 * v10056)
  t398 = (v10230 + v10238)
  t399 = (v10261 - v10218)
  t400 = (v10263 + v8026)
  t401 = (v10271 * v10056)
  t402 = (v10279 + v9009)
  t403 = -(v8723)
  t404 = -((v10301 + zext<?>(v10295)))
  t405 = (v10313 + v10293)
  t406 = ((v10305 + v10301) + zext<?>(v10317))
  t407 = zext<?>(v10342)
  t408 = concat(extract<63:8>(v10343), (((v9498 == 1) ? 0x1 : 0x0) & ((v9321 == 1) ? 0x1 : 0x0)))
  t409 = zext<?>(v10353)
  t410 = zext<?>(v10356)
  t411 = zext<?>(v10359)
  t412 = zext<?>(v10367)
  t413 = zext<?>(v10375)
  t414 = zext<?>(v10383)
  t415 = (v10323 * v10384)
  t416 = (v10315 * v10384)
  t417 = (v10395 + v8750)
  t418 = ((v10391 + v8769) + zext<?>(v10401))
  t419 = zext<?>(v10448)
  t420 = (v10456 + v10458)
  t421 = zext<?>(v10468)
  t422 = zext<?>(v10471)
  t423 = zext<?>(v10480)
  t424 = zext<?>(v10489)
  t425 = zext<?>(v10494)
  t426 = zext<?>(v10503)
  t427 = (v10458 + v10519)
  t428 = (v10529 + v10521)
  t429 = (v10460 >> 0x20)
  t430 = zext<?>(v10546)
  t431 = zext<?>(v10555)
  t432 = zext<?>(v10560)
  t433 = (v10531 >> 0x20)
  t434 = (v10590 * v10592)
  t435 = (v10598 * v10592)
  t436 = (v10604 + v10600)
  t437 = (v10606 * v9817)
  t438 = (v10600 - v10614)
  t439 = (v10626 + v10618)
  t440 = (v10628 * v9870)
  t441 = (v10594 + v10519)
  t442 = (v10640 + v10614)
  t443 = (v10648 + v10636)
  t444 = (v10656 + v10030)
  t445 = (v10672 + v10664)
  t446 = concat(v10584, v10585, v10586, v10587, v10570, v10571, v10572, v10573)
  t447 = extract<63:56>(v2048)
  t448 = extract<55:48>(v2048)
  t449 = extract<47:40>(v2048)
  t450 = extract<39:32>(v2048)
  t451 = extract<31:24>(v2048)
  t452 = extract<23:16>(v2048)
  t453 = extract<15:8>(v2048)
  t454 = extract<63:56>(v2050)
  t455 = extract<55:48>(v2050)
  t456 = extract<47:40>(v2050)
  t457 = extract<39:32>(v2050)
  t458 = extract<31:24>(v2050)
  t459 = extract<23:16>(v2050)
  t460 = extract<15:8>(v2050)
  t461 = extract<63:56>(v2054)
  t462 = extract<55:48>(v2054)
  t463 = extract<47:40>(v2054)
  t464 = extract<39:32>(v2054)
  t465 = extract<31:24>(v2054)
  t466 = extract<23:16>(v2054)
  t467 = extract<15:8>(v2054)
  t468 = extract<63:56>(v2058)
  t469 = extract<55:48>(v2058)
  t470 = extract<47:40>(v2058)
  t471 = extract<39:32>(v2058)
  t472 = extract<31:24>(v2058)
  t473 = extract<23:16>(v2058)
  t474 = extract<15:8>(v2058)
  t475 = extract<63:56>(v2056)
  t476 = extract<55:48>(v2056)
  t477 = extract<47:40>(v2056)
  t478 = extract<39:32>(v2056)
  t479 = extract<31:24>(v2056)
  t480 = extract<23:16>(v2056)
  t481 = extract<15:8>(v2056)
  t482 = extract<63:56>(v2051)
  t483 = extract<55:48>(v2051)
  t484 = extract<47:40>(v2051)
  t485 = extract<39:32>(v2051)
  t486 = extract<31:24>(v2051)
  t487 = extract<23:16>(v2051)
  t488 = extract<15:8>(v2051)
  t489 = extract<63:56>(v2053)
  t490 = extract<55:48>(v2053)
  t491 = extract<47:40>(v2053)
  t492 = extract<39:32>(v2053)
  t493 = extract<31:24>(v2053)
  t494 = extract<23:16>(v2053)
  t495 = extract<15:8>(v2053)
  t496 = extract<63:56>(v2055)
  t497 = extract<55:48>(v2055)
  t498 = extract<47:40>(v2055)
  t499 = extract<39:32>(v2055)
  t500 = extract<31:24>(v2055)
  t501 = extract<23:16>(v2055)
  t502 = extract<15:8>(v2055)
  t503 = extract<63:56>(v2057)
  t504 = extract<55:48>(v2057)
  t505 = extract<47:40>(v2057)
  t506 = extract<39:32>(v2057)
  t507 = extract<31:24>(v2057)
  t508 = extract<23:16>(v2057)
  t509 = extract<15:8>(v2057)
  t510 = extract<63:56>(v2403)
  t511 = extract<55:48>(v2403)
  t512 = extract<47:40>(v2403)
  t513 = extract<39:32>(v2403)
  t514 = extract<31:24>(v2403)
  t515 = extract<23:16>(v2403)
  t516 = extract<15:8>(v2403)
  t517 = extract<63:56>(v2059)
  t518 = extract<55:48>(v2059)
  t519 = extract<47:40>(v2059)
  t520 = extract<39:32>(v2059)
  t521 = extract<31:24>(v2059)
  t522 = extract<23:16>(v2059)
  t523 = extract<15:8>(v2059)
  t524 = extract<63:56>(v2049)
  t525 = extract<55:48>(v2049)
  t526 = extract<47:40>(v2049)
  t527 = extract<39:32>(v2049)
  t528 = extract<31:24>(v2049)
  t529 = extract<23:16>(v2049)
  t530 = extract<15:8>(v2049)
  t531 = extract<63:56>(v2897)
  t532 = extract<55:48>(v2897)
  t533 = extract<47:40>(v2897)
  t534 = extract<39:32>(v2897)
  t535 = extract<31:24>(v2897)
  t536 = extract<23:16>(v2897)
  t537 = extract<15:8>(v2897)
  t538 = extract<63:56>(v3162)
  t539 = extract<55:48>(v3162)
  t540 = extract<47:40>(v3162)
  t541 = extract<39:32>(v3162)
  t542 = extract<31:24>(v3162)
  t543 = extract<23:16>(v3162)
  t544 = extract<15:8>(v3162)
  t545 = extract<63:56>(v3107)
  t546 = extract<55:48>(v3107)
  t547 = extract<47:40>(v3107)
  t548 = extract<39:32>(v3107)
  t549 = extract<31:24>(v3107)
  t550 = extract<23:16>(v3107)
  t551 = extract<15:8>(v3107)
  t552 = extract<63:56>(v3251)
  t553 = extract<55:48>(v3251)
  t554 = extract<47:40>(v3251)
  t555 = extract<39:32>(v3251)
  t556 = extract<31:24>(v3251)
  t557 = extract<23:16>(v3251)
  t558 = extract<15:8>(v3251)
  t559 = extract<63:56>(v3289)
  t560 = extract<55:48>(v3289)
  t561 = extract<47:40>(v3289)
  t562 = extract<39:32>(v3289)
  t563 = extract<31:24>(v3289)
  t564 = extract<23:16>(v3289)
  t565 = extract<15:8>(v3289)
  t566 = ((((v3710 == 0) ? 0x1 : 0x0) | 0x1) & 0x45)
  t567 = zext<?>(v3728)
  t568 = extract<63:56>(v3732)
  t569 = extract<55:48>(v3732)
  t570 = extract<47:40>(v3732)
  t571 = extract<39:32>(v3732)
  t572 = extract<31:24>(v3729)
  t573 = extract<23:16>(v3729)
  t574 = extract<15:8>(v3729)
  t575 = extract<63:56>(v4503)
  t576 = extract<55:48>(v4503)
  t577 = extract<47:40>(v4503)
  t578 = extract<39:32>(v4503)
  t579 = extract<31:24>(v4503)
  t580 = extract<23:16>(v4503)
  t581 = extract<15:8>(v4503)
  t582 = (v4583 - v4590)
  t583 = (extract<31:0>(v4602) & extract<31:0>(v4532))
  t584 = extract<63:56>(v4616)
  t585 = extract<55:48>(v4616)
  t586 = extract<47:40>(v4616)
  t587 = extract<39:32>(v4616)
  t588 = extract<31:24>(v4616)
  t589 = extract<23:16>(v4616)
  t590 = extract<15:8>(v4616)
  t591 = extract<63:56>(v4890)
  t592 = extract<55:48>(v4890)
  t593 = extract<47:40>(v4890)
  t594 = extract<39:32>(v4890)
  t595 = extract<31:24>(v4890)
  t596 = extract<23:16>(v4890)
  t597 = extract<15:8>(v4890)
  t598 = extract<63:56>(v5017)
  t599 = extract<55:48>(v5017)
  t600 = extract<47:40>(v5017)
  t601 = extract<39:32>(v5017)
  t602 = extract<31:24>(v5017)
  t603 = extract<23:16>(v5017)
  t604 = extract<15:8>(v5017)
  t605 = extract<63:56>(v5030)
  t606 = extract<55:48>(v5030)
  t607 = extract<47:40>(v5030)
  t608 = extract<39:32>(v5030)
  t609 = extract<31:24>(v5030)
  t610 = extract<23:16>(v5030)
  t611 = extract<15:8>(v5030)
  t612 = extract<63:56>(v5069)
  t613 = extract<55:48>(v5069)
  t614 = extract<47:40>(v5069)
  t615 = extract<39:32>(v5069)
  t616 = extract<31:24>(v5069)
  t617 = extract<23:16>(v5069)
  t618 = extract<15:8>(v5069)
  t619 = extract<63:56>(v5082)
  t620 = extract<55:48>(v5082)
  t621 = extract<47:40>(v5082)
  t622 = extract<39:32>(v5082)
  t623 = extract<31:24>(v5082)
  t624 = extract<23:16>(v5082)
  t625 = extract<15:8>(v5082)
  t626 = extract<63:56>(v5095)
  t627 = extract<55:48>(v5095)
  t628 = extract<47:40>(v5095)
  t629 = extract<39:32>(v5095)
  t630 = extract<31:24>(v5095)
  t631 = extract<23:16>(v5095)
  t632 = extract<15:8>(v5095)
  t633 = extract<63:56>(v5108)
  t634 = extract<55:48>(v5108)
  t635 = extract<47:40>(v5108)
  t636 = extract<39:32>(v5108)
  t637 = extract<31:24>(v5108)
  t638 = extract<23:16>(v5108)
  t639 = extract<15:8>(v5108)
  t640 = extract<63:56>(v5121)
  t641 = extract<55:48>(v5121)
  t642 = extract<47:40>(v5121)
  t643 = extract<39:32>(v5121)
  t644 = extract<31:24>(v5121)
  t645 = extract<23:16>(v5121)
  t646 = extract<15:8>(v5121)
  t647 = extract<63:56>(v5778)
  t648 = extract<55:48>(v5778)
  t649 = extract<47:40>(v5778)
  t650 = extract<39:32>(v5778)
  t651 = extract<31:24>(v5778)
  t652 = extract<23:16>(v5778)
  t653 = extract<15:8>(v5778)
  t654 = extract<63:56>(v5815)
  t655 = extract<55:48>(v5815)
  t656 = extract<47:40>(v5815)
  t657 = extract<39:32>(v5815)
  t658 = extract<31:24>(v5815)
  t659 = extract<23:16>(v5815)
  t660 = extract<15:8>(v5815)
  t661 = extract<63:56>(v5850)
  t662 = extract<55:48>(v5850)
  t663 = extract<47:40>(v5850)
  t664 = extract<39:32>(v5850)
  t665 = extract<31:24>(v5850)
  t666 = extract<23:16>(v5850)
  t667 = extract<15:8>(v5850)
  t668 = extract<63:56>(v5885)
  t669 = extract<55:48>(v5885)
  t670 = extract<47:40>(v5885)
  t671 = extract<39:32>(v5885)
  t672 = extract<31:24>(v5885)
  t673 = extract<23:16>(v5885)
  t674 = extract<15:8>(v5885)
  t675 = extract<31:0>(v5904)
  t676 = extract<63:56>(v5993)
  t677 = extract<55:48>(v5993)
  t678 = extract<47:40>(v5993)
  t679 = extract<39:32>(v5993)
  t680 = extract<31:24>(v5993)
  t681 = extract<23:16>(v5993)
  t682 = extract<15:8>(v5993)
  t683 = extract<63:56>(v6006)
  t684 = extract<55:48>(v6006)
  t685 = extract<47:40>(v6006)
  t686 = extract<39:32>(v6006)
  t687 = extract<31:24>(v6006)
  t688 = extract<23:16>(v6006)
  t689 = extract<15:8>(v6006)
  t690 = extract<63:56>(v6019)
  t691 = extract<55:48>(v6019)
  t692 = extract<47:40>(v6019)
  t693 = extract<39:32>(v6019)
  t694 = extract<31:24>(v6019)
  t695 = extract<23:16>(v6019)
  t696 = extract<15:8>(v6019)
  t697 = extract<63:56>(v6032)
  t698 = extract<55:48>(v6032)
  t699 = extract<47:40>(v6032)
  t700 = extract<39:32>(v6032)
  t701 = extract<31:24>(v6032)
  t702 = extract<23:16>(v6032)
  t703 = extract<15:8>(v6032)
  t704 = extract<63:56>(v5923)
  t705 = extract<55:48>(v5923)
  t706 = extract<47:40>(v5923)
  t707 = extract<39:32>(v5923)
  t708 = extract<31:24>(v5923)
  t709 = extract<23:16>(v5923)
  t710 = extract<15:8>(v5923)
  t711 = extract<63:56>(v5947)
  t712 = extract<55:48>(v5947)
  t713 = extract<47:40>(v5947)
  t714 = extract<39:32>(v5947)
  t715 = extract<31:24>(v5947)
  t716 = extract<23:16>(v5947)
  t717 = extract<15:8>(v5947)
  t718 = extract<63:56>(v6114)
  t719 = extract<55:48>(v6114)
  t720 = extract<47:40>(v6114)
  t721 = extract<39:32>(v6114)
  t722 = extract<31:24>(v6114)
  t723 = extract<23:16>(v6114)
  t724 = extract<15:8>(v6114)
  t725 = extract<63:56>(v6147)
  t726 = extract<55:48>(v6147)
  t727 = extract<47:40>(v6147)
  t728 = extract<39:32>(v6147)
  t729 = extract<31:24>(v6147)
  t730 = extract<23:16>(v6147)
  t731 = extract<15:8>(v6147)
  t732 = extract<63:56>(v6182)
  t733 = extract<55:48>(v6182)
  t734 = extract<47:40>(v6182)
  t735 = extract<39:32>(v6182)
  t736 = extract<31:24>(v6182)
  t737 = extract<23:16>(v6182)
  t738 = extract<15:8>(v6182)
  t739 = extract<63:56>(v6217)
  t740 = extract<55:48>(v6217)
  t741 = extract<47:40>(v6217)
  t742 = extract<39:32>(v6217)
  t743 = extract<31:24>(v6217)
  t744 = extract<23:16>(v6217)
  t745 = extract<15:8>(v6217)
  t746 = extract<63:56>(v6236)
  t747 = extract<55:48>(v6236)
  t748 = extract<47:40>(v6236)
  t749 = extract<39:32>(v6236)
  t750 = extract<31:24>(v6236)
  t751 = extract<23:16>(v6236)
  t752 = extract<15:8>(v6236)
  t753 = extract<63:56>(v6478)
  t754 = extract<55:48>(v6478)
  t755 = extract<47:40>(v6478)
  t756 = extract<39:32>(v6478)
  t757 = extract<31:24>(v6478)
  t758 = extract<23:16>(v6478)
  t759 = extract<15:8>(v6478)
  t760 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v5996, v5997, v5998, v5999, v6000, v6001, v6002, v6003)
  t761 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t762 = concat(v6009, v6010, v6011, v6012, v6013, v6014, v6015, v6016, v2135, v2136, v2137, v2138, v2139, v2140, v2141, v2142)
  t763 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v6022, v6023, v6024, v6025, v6026, v6027, v6028, v6029)
  t764 = concat(v6035, v6036, v6037, v6038, v6039, v6040, v6041, v6042, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t765 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t766 = concat(v6057, v6058, v6059, v6060, v6061, v6062, v6063, v6064, v6046, v6047, v6048, v6049, v6050, v6051, v6052, v6053)
  t767 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v6123, v6124, v6125, v6126, v6127, v6128, v6129, v6130)
  t768 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v6156, v6157, v6158, v6159, v6160, v6161, v6162, v6163)
  t769 = concat(v6226, v6227, v6228, v6229, v6230, v6231, v6232, v6233, v6191, v6192, v6193, v6194, v6195, v6196, v6197, v6198)
  t770 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v6239, v6240, v6241, v6242, v6243, v6244, v6245, v6246)
  t771 = extract<63:56>(v7732)
  t772 = extract<55:48>(v7732)
  t773 = extract<47:40>(v7732)
  t774 = extract<39:32>(v7732)
  t775 = extract<31:24>(v7732)
  t776 = extract<23:16>(v7732)
  t777 = extract<15:8>(v7732)
  t778 = extract<63:56>(v7753)
  t779 = extract<55:48>(v7753)
  t780 = extract<47:40>(v7753)
  t781 = extract<39:32>(v7753)
  t782 = extract<31:24>(v7753)
  t783 = extract<23:16>(v7753)
  t784 = extract<15:8>(v7753)
  t785 = extract<63:56>(v6673)
  t786 = extract<55:48>(v6673)
  t787 = extract<47:40>(v6673)
  t788 = extract<39:32>(v6673)
  t789 = extract<31:24>(v6673)
  t790 = extract<23:16>(v6673)
  t791 = extract<15:8>(v6673)
  t792 = extract<63:56>(v7814)
  t793 = extract<55:48>(v7814)
  t794 = extract<47:40>(v7814)
  t795 = extract<39:32>(v7814)
  t796 = extract<31:24>(v7814)
  t797 = extract<23:16>(v7814)
  t798 = extract<15:8>(v7814)
  t799 = extract<63:56>(v7827)
  t800 = extract<55:48>(v7827)
  t801 = extract<47:40>(v7827)
  t802 = extract<39:32>(v7827)
  t803 = extract<31:24>(v7827)
  t804 = extract<23:16>(v7827)
  t805 = extract<15:8>(v7827)
  t806 = (v7846 - v7857)
  t807 = ((v7861 == 1) ? 0x1 : 0x0)
  t808 = (v7846 - v7871)
  t809 = extract<63:56>(v7924)
  t810 = extract<55:48>(v7924)
  t811 = extract<47:40>(v7924)
  t812 = extract<39:32>(v7924)
  t813 = extract<31:24>(v7924)
  t814 = extract<23:16>(v7924)
  t815 = extract<15:8>(v7924)
  t816 = extract<63:56>(v7970)
  t817 = extract<55:48>(v7970)
  t818 = extract<47:40>(v7970)
  t819 = extract<39:32>(v7970)
  t820 = extract<31:24>(v7970)
  t821 = extract<23:16>(v7970)
  t822 = extract<15:8>(v7970)
  t823 = extract<63:56>(v7996)
  t824 = extract<55:48>(v7996)
  t825 = extract<47:40>(v7996)
  t826 = extract<39:32>(v7996)
  t827 = extract<31:24>(v7996)
  t828 = extract<23:16>(v7996)
  t829 = extract<15:8>(v7996)
  t830 = extract<63:56>(v8013)
  t831 = extract<55:48>(v8013)
  t832 = extract<47:40>(v8013)
  t833 = extract<39:32>(v8013)
  t834 = extract<31:24>(v8013)
  t835 = extract<23:16>(v8013)
  t836 = extract<15:8>(v8013)
  t837 = extract<63:56>(v8026)
  t838 = extract<55:48>(v8026)
  t839 = extract<47:40>(v8026)
  t840 = extract<39:32>(v8026)
  t841 = extract<31:24>(v8026)
  t842 = extract<23:16>(v8026)
  t843 = extract<15:8>(v8026)
  t844 = extract<63:56>(v8067)
  t845 = extract<55:48>(v8067)
  t846 = extract<47:40>(v8067)
  t847 = extract<39:32>(v8067)
  t848 = extract<31:24>(v8067)
  t849 = extract<23:16>(v8067)
  t850 = extract<15:8>(v8067)
  t851 = extract<63:56>(v8011)
  t852 = extract<55:48>(v8011)
  t853 = extract<47:40>(v8011)
  t854 = extract<39:32>(v8011)
  t855 = extract<31:24>(v8011)
  t856 = extract<23:16>(v8011)
  t857 = extract<15:8>(v8011)
  t858 = extract<63:56>(v8009)
  t859 = extract<55:48>(v8009)
  t860 = extract<47:40>(v8009)
  t861 = extract<39:32>(v8009)
  t862 = extract<31:24>(v8009)
  t863 = extract<23:16>(v8009)
  t864 = extract<15:8>(v8009)
  t865 = extract<63:56>(v7840)
  t866 = extract<55:48>(v7840)
  t867 = extract<47:40>(v7840)
  t868 = extract<39:32>(v7840)
  t869 = extract<31:24>(v7840)
  t870 = extract<23:16>(v7840)
  t871 = extract<15:8>(v7840)
  t872 = extract<63:56>(v8039)
  t873 = extract<55:48>(v8039)
  t874 = extract<47:40>(v8039)
  t875 = extract<39:32>(v8039)
  t876 = extract<31:24>(v8039)
  t877 = extract<23:16>(v8039)
  t878 = extract<15:8>(v8039)
  t879 = extract<63:56>(v8454)
  t880 = extract<55:48>(v8454)
  t881 = extract<47:40>(v8454)
  t882 = extract<39:32>(v8454)
  t883 = extract<31:24>(v8454)
  t884 = extract<23:16>(v8454)
  t885 = extract<15:8>(v8454)
  t886 = extract<63:56>(v8518)
  t887 = extract<55:48>(v8518)
  t888 = extract<47:40>(v8518)
  t889 = extract<39:32>(v8518)
  t890 = extract<31:24>(v8518)
  t891 = extract<23:16>(v8518)
  t892 = extract<15:8>(v8518)
  t893 = extract<63:56>(v8589)
  t894 = extract<55:48>(v8589)
  t895 = extract<47:40>(v8589)
  t896 = extract<39:32>(v8589)
  t897 = extract<31:24>(v8589)
  t898 = extract<23:16>(v8589)
  t899 = extract<15:8>(v8589)
  t900 = extract<63:56>(v8570)
  t901 = extract<55:48>(v8570)
  t902 = extract<47:40>(v8570)
  t903 = extract<39:32>(v8570)
  t904 = extract<31:24>(v8570)
  t905 = extract<23:16>(v8570)
  t906 = extract<15:8>(v8570)
  t907 = extract<63:56>(v8723)
  t908 = extract<55:48>(v8723)
  t909 = extract<47:40>(v8723)
  t910 = extract<39:32>(v8723)
  t911 = extract<31:24>(v8723)
  t912 = extract<23:16>(v8723)
  t913 = extract<15:8>(v8723)
  t914 = extract<63:56>(v8750)
  t915 = extract<55:48>(v8750)
  t916 = extract<47:40>(v8750)
  t917 = extract<39:32>(v8750)
  t918 = extract<31:24>(v8750)
  t919 = extract<23:16>(v8750)
  t920 = extract<15:8>(v8750)
  t921 = extract<63:56>(v8769)
  t922 = extract<55:48>(v8769)
  t923 = extract<47:40>(v8769)
  t924 = extract<39:32>(v8769)
  t925 = extract<31:24>(v8769)
  t926 = extract<23:16>(v8769)
  t927 = extract<15:8>(v8769)
  t928 = zext<?>(v8750)
  t929 = zext<?>(v8769)
  t930 = concat(v8769, v8750)
  t931 = extract<63:56>(v8969)
  t932 = extract<55:48>(v8969)
  t933 = extract<47:40>(v8969)
  t934 = extract<39:32>(v8969)
  t935 = extract<31:24>(v8969)
  t936 = extract<23:16>(v8969)
  t937 = extract<15:8>(v8969)
  t938 = extract<63:56>(v9009)
  t939 = extract<55:48>(v9009)
  t940 = extract<47:40>(v9009)
  t941 = extract<39:32>(v9009)
  t942 = extract<31:24>(v9009)
  t943 = extract<23:16>(v9009)
  t944 = extract<15:8>(v9009)
  t945 = extract<63:56>(v9111)
  t946 = extract<55:48>(v9111)
  t947 = extract<47:40>(v9111)
  t948 = extract<39:32>(v9111)
  t949 = extract<31:24>(v9111)
  t950 = extract<23:16>(v9111)
  t951 = extract<15:8>(v9111)
  t952 = (v9306 - v9313)
  t953 = ((v9321 == 1) ? 0x1 : 0x0)
  t954 = (v9380 - v9387)
  t955 = extract<31:0>(v9404)
  t956 = (v9467 - v9483)
  t957 = extract<31:0>(v9500)
  t958 = ((v9498 == 1) ? 0x1 : 0x0)
  t959 = (((v9402 == 1) ? 0x1 : 0x0) & ((v9321 == 1) ? 0x1 : 0x0))
  t960 = zext<?>(v9773)
  t961 = (v9774 & v9502)
  t962 = extract<63:56>(v9778)
  t963 = extract<55:48>(v9778)
  t964 = extract<47:40>(v9778)
  t965 = extract<39:32>(v9778)
  t966 = extract<31:24>(v9777)
  t967 = extract<23:16>(v9777)
  t968 = extract<15:8>(v9777)
  t969 = extract<31:0>(v7846)
  t970 = (v9800 & extract<31:0>(v9803))
  t971 = extract<31:0>(v9857)
  t972 = (v9866 & extract<31:0>(v9803))
  t973 = (~(extract<7:0>(v7846)) | ((v7861 == 1) ? 0x1 : 0x0))
  t974 = zext<?>(v9877)
  t975 = (v9878 & 0x1)
  t976 = extract<63:56>(v10030)
  t977 = extract<55:48>(v10030)
  t978 = extract<47:40>(v10030)
  t979 = extract<39:32>(v10030)
  t980 = extract<31:24>(v10030)
  t981 = extract<23:16>(v10030)
  t982 = extract<15:8>(v10030)
  t983 = extract<63:56>(v10119)
  t984 = extract<55:48>(v10119)
  t985 = extract<47:40>(v10119)
  t986 = extract<39:32>(v10119)
  t987 = extract<31:24>(v10119)
  t988 = extract<23:16>(v10119)
  t989 = extract<15:8>(v10119)
  t990 = extract<63:56>(v9952)
  t991 = extract<55:48>(v9952)
  t992 = extract<47:40>(v9952)
  t993 = extract<39:32>(v9952)
  t994 = extract<31:24>(v9952)
  t995 = extract<23:16>(v9952)
  t996 = extract<15:8>(v9952)
  t997 = extract<63:56>(v10178)
  t998 = extract<55:48>(v10178)
  t999 = extract<47:40>(v10178)
  t1000 = extract<39:32>(v10178)
  t1001 = extract<31:24>(v10178)
  t1002 = extract<23:16>(v10178)
  t1003 = extract<15:8>(v10178)
  t1004 = extract<63:56>(v10242)
  t1005 = extract<55:48>(v10242)
  t1006 = extract<47:40>(v10242)
  t1007 = extract<39:32>(v10242)
  t1008 = extract<31:24>(v10242)
  t1009 = extract<23:16>(v10242)
  t1010 = extract<15:8>(v10242)
  t1011 = extract<63:56>(v10079)
  t1012 = extract<55:48>(v10079)
  t1013 = extract<47:40>(v10079)
  t1014 = extract<39:32>(v10079)
  t1015 = extract<31:24>(v10079)
  t1016 = extract<23:16>(v10079)
  t1017 = extract<15:8>(v10079)
  t1018 = (((v9498 == 1) ? 0x1 : 0x0) & ((v9321 == 1) ? 0x1 : 0x0))
  t1019 = zext<?>(v10352)
  t1020 = (v10356 & v10353)
  t1021 = (extract<31:0>(v9857) | extract<31:0>(v7846))
  t1022 = (v10367 & concat(v9810, v9811, v9812, v9813))
  t1023 = (v10375 | v10359)
  t1024 = extract<63:56>(v10283)
  t1025 = extract<55:48>(v10283)
  t1026 = extract<47:40>(v10283)
  t1027 = extract<39:32>(v10283)
  t1028 = extract<31:24>(v10283)
  t1029 = extract<23:16>(v10283)
  t1030 = extract<15:8>(v10283)
  t1031 = extract<63:56>(v10407)
  t1032 = extract<55:48>(v10407)
  t1033 = extract<47:40>(v10407)
  t1034 = extract<39:32>(v10407)
  t1035 = extract<31:24>(v10407)
  t1036 = extract<23:16>(v10407)
  t1037 = extract<15:8>(v10407)
  t1038 = extract<63:56>(v10399)
  t1039 = extract<55:48>(v10399)
  t1040 = extract<47:40>(v10399)
  t1041 = extract<39:32>(v10399)
  t1042 = extract<31:24>(v10399)
  t1043 = extract<23:16>(v10399)
  t1044 = extract<15:8>(v10399)
  t1045 = (extract<31:0>(v7846) ^ 0xc1d7313c)
  t1046 = extract<31:0>(v10460)
  t1047 = (v10468 - v10448)
  t1048 = (v10471 + 0x7f741995)
  t1049 = (v10480 * v9816)
  t1050 = (v10489 + v10448)
  t1051 = (v10494 + 0x808be66b)
  t1052 = extract<31:24>(v10503)
  t1053 = extract<23:16>(v10503)
  t1054 = extract<15:8>(v10503)
  t1055 = (extract<31:0>(v10539) - extract<31:0>(v10531))
  t1056 = (v10546 * v9816)
  t1057 = (v10555 + extract<31:0>(v10531))
  t1058 = extract<31:24>(v10560)
  t1059 = extract<23:16>(v10560)
  t1060 = extract<15:8>(v10560)
  t1061 = extract<7:0>(v10560)
  t1062 = extract<31:24>(v10576)
  t1063 = extract<23:16>(v10576)
  t1064 = extract<15:8>(v10576)
  t1065 = extract<31:0>(v10576)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14230d893: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14293ba7b: mov rbp, rsp
    rbp = v2783;

    // 0x14293ba85: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x14293ba8d: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x14293baac: mov rcx, rsi
    rcx = v2820;

    // 0x14293bae9: mov r11, qword ptr [r12 + 0x30]
    r11 = v2050;

    // 0x14293baee: mov rdx, r12
    rdx = v2673;

    // 0x14293bb12: imul rdi, r15
    rdi = v2840;

    // 0x14293bb37: mov r10, r11
    r10 = v2897;

    // 0x14293bb3a: xor r10, r9
    r10 = t1;

    // 0x14293bb3d: imul r10, r9
    r10 = t2;

    // 0x14293bb41: mov rcx, r10
    rcx = v2988;

    // 0x14293bb44: shr rcx, 0x3c
    rcx = t3;

    // 0x14293bb48: mov rdi, r10
    rdi = v2988;

    // 0x14293bb4b: shr rdi, 0x20
    rdi = t4;

    // 0x14293bb4f: shr rdi, cl
    rdi = t5;

    // 0x14293bb63: xor rdi, r10
    rdi = t6;

    // 0x14293bb66: imul rdi, r9
    rdi = t7;

    // 0x14293bb74: mov r9, r11
    r9 = v2897;

    // 0x14293bb77: xor r9, r8
    r9 = t8;

    // 0x14293bb7a: imul r9, r8
    r9 = t9;

    // 0x14293bb7e: mov rcx, r9
    rcx = v3060;

    // 0x14293bb81: shr rcx, 0x3c
    rcx = t10;

    // 0x14293bb85: mov r10, r9
    r10 = v3060;

    // 0x14293bb88: shr r10, 0x20
    r10 = t11;

    // 0x14293bb8c: shr r10, cl
    r10 = t12;

    // 0x14293bb8f: xor r10, r9
    r10 = t13;

    // 0x14293bb92: imul r10, r8
    r10 = t14;

    // 0x14293bb96: xor rdi, r10
    rdi = t15;

    // 0x14293bb99: mov rax, r10
    rax = v3096;

    // 0x14293bba6: mov r10, r11
    r10 = v2897;

    // 0x14293bbb0: xor r10, r9
    r10 = t16;

    // 0x14293bbb3: imul r10, r9
    r10 = t17;

    // 0x14293bbb7: mov rcx, r10
    rcx = v3131;

    // 0x14293bbba: shr rcx, 0x3c
    rcx = t18;

    // 0x14293bbbe: mov r8, r10
    r8 = v3131;

    // 0x14293bbc1: shr r8, 0x20
    r8 = t19;

    // 0x14293bbc5: shr r8, cl
    r8 = t20;

    // 0x14293bbd2: xor rcx, rdi
    rcx = t21;

    // 0x14293bbd9: xor r8, r10
    r8 = t22;

    // 0x14293bbdc: imul r8, r9
    r8 = t23;

    // 0x14293bbe0: xor r8, rax
    r8 = t24;

    // 0x14293bbf4: mov r9, r11
    r9 = v2897;

    // 0x14293bbf7: xor r9, rdi
    r9 = t25;

    // 0x14293bbfa: imul r9, rdi
    r9 = t26;

    // 0x14293bbfe: mov rcx, r9
    rcx = v3220;

    // 0x14293bc01: shr rcx, 0x3c
    rcx = t27;

    // 0x14293bc05: mov r10, r9
    r10 = v3220;

    // 0x14293bc08: shr r10, 0x20
    r10 = t28;

    // 0x14293bc0c: shr r10, cl
    r10 = t29;

    // 0x14293bc19: xor rcx, r8
    rcx = t30;

    // 0x14293bc20: xor r10, r9
    r10 = t31;

    // 0x14293bc23: imul r10, rdi
    r10 = t32;

    // 0x14293bc27: xor r10, rax
    r10 = t33;

    // 0x14293bc34: xor r12, r10
    r12 = t34;

    // 0x14293bc49: mov r9, rdx
    r9 = v3307;

    // 0x14293bc53: mov rcx, r9
    rcx = v3320;

    // 0x14293bc5a: mov r8, r9
    r8 = v3320;

    // 0x14293bc6e: mov rax, rdx
    rax = v3307;

    // 0x14293bc78: mov rcx, rax
    rcx = v3360;

    // 0x14293bc7f: mov r11, rax
    r11 = v3360;

    // 0x14293bcb5: mov r9, rdx
    r9 = v3307;

    // 0x14293bcbf: mov rcx, r9
    rcx = v3449;

    // 0x14293bcc6: mov r10, r9
    r10 = v3449;

    // 0x14293bcda: mov rax, r11
    rax = v3407;

    // 0x14293bd02: mov rcx, rdx
    rcx = v3527;

    // 0x14293bd09: mov r11, rdx
    r11 = v3527;

    // 0x14293bd3e: mov r11, r13
    r11 = v2807;

    // 0x14293bd60: mov rax, r14
    rax = v3632;

    // 0x14293bd63: or rax, rcx
    rax = v3650;

    // 0x14293bd66: mov rdx, rax
    rdx = v3665;

    // 0x14293bd78: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3251;

    // 0x14293bd7c: or rdi, r12
    rdi = t35;

    // 0x14293bd7f: or rdi, qword ptr [rbp - 0x10]
    rdi = t36;

    // 0x14293bd83: setne dil
    rdi = t37;

    // 0x14293bd87: or dil, al
    rdi = t38;

    // 0x14293bd8a: and dil, cl
    rdi = t39;

    // 0x14293bd8d: movzx eax, dil
    rax = t40;

    // 0x14293bd91: or rax, rdx
    rax = v3730;

    // 0x14293bda5: imul rcx, rax
    rcx = t41;

    // 0x14293bdb3: add rax, rcx
    rax = t42;

    // 0x14293bdb6: mov r14, rax
    r14 = v3758;

    // 0x14293bdc6: mov rcx, rsi
    rcx = v2820;

    // 0x14293bdd9: imul rdi, r15
    rdi = v3789;

    // 0x14293bdf4: mov rcx, rsi
    rcx = v2820;

    // 0x14293be07: imul rdi, r15
    rdi = v3849;

    // 0x14293be22: mov rcx, rsi
    rcx = v2820;

    // 0x14293be35: imul rdi, r15
    rdi = v3909;

    // 0x14293be50: mov rcx, rsi
    rcx = v2820;

    // 0x14293be63: imul rdi, r15
    rdi = v3969;

    // 0x14293be7e: mov rcx, rsi
    rcx = v2820;

    // 0x14293be91: imul rdi, r15
    rdi = v4029;

    // 0x14293beaf: mov rcx, rsi
    rcx = v2820;

    // 0x14293bec2: imul rdi, r15
    rdi = v4089;

    // 0x14293bee0: mov rcx, rsi
    rcx = v2820;

    // 0x14293bef3: imul rdi, r15
    rdi = v4149;

    // 0x14293bf21: imul rcx, r15
    rcx = v4207;

    // 0x14293bf32: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x14293bf39: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14293bf48: mov rdi, rax
    rdi = v4248;

    // 0x14293bf4b: xor rdi, rsi
    rdi = t43;

    // 0x14293bf4e: imul rdi, rsi
    rdi = t44;

    // 0x14293bf52: mov rcx, rdi
    rcx = v4261;

    // 0x14293bf55: shr rcx, 0x3c
    rcx = t45;

    // 0x14293bf59: mov rdx, rdi
    rdx = v4261;

    // 0x14293bf5c: shr rdx, 0x20
    rdx = t46;

    // 0x14293bf60: shr rdx, cl
    rdx = t47;

    // 0x14293bf63: xor rdx, rdi
    rdx = t48;

    // 0x14293bf70: mov r9, rax
    r9 = v4248;

    // 0x14293bf73: xor r9, r8
    r9 = t49;

    // 0x14293bf76: imul r9, r8
    r9 = t50;

    // 0x14293bf7a: mov rcx, r9
    rcx = v4308;

    // 0x14293bf7d: shr rcx, 0x3c
    rcx = t51;

    // 0x14293bf81: mov rdi, r9
    rdi = v4308;

    // 0x14293bf84: shr rdi, 0x20
    rdi = t52;

    // 0x14293bf88: shr rdi, cl
    rdi = t53;

    // 0x14293bf8b: imul rdx, rsi
    rdx = t54;

    // 0x14293bf8f: xor rdi, r9
    rdi = t55;

    // 0x14293bf92: imul rdi, r8
    rdi = t56;

    // 0x14293bf96: xor rdi, rdx
    rdi = t57;

    // 0x14293bfa3: mov r9, rax
    r9 = v4248;

    // 0x14293bfa6: xor r9, r8
    r9 = t58;

    // 0x14293bfa9: imul r9, r8
    r9 = t59;

    // 0x14293bfad: mov rcx, r9
    rcx = v4370;

    // 0x14293bfb0: shr rcx, 0x3c
    rcx = t60;

    // 0x14293bfb4: mov r10, r9
    r10 = v4370;

    // 0x14293bfb7: shr r10, 0x20
    r10 = t61;

    // 0x14293bfbb: shr r10, cl
    r10 = t62;

    // 0x14293bfc8: add rsi, rdi
    rsi = t63;

    // 0x14293bfcb: xor r10, r9
    r10 = t64;

    // 0x14293bfce: imul r10, r8
    r10 = t65;

    // 0x14293bfd2: xor r10, rdx
    r10 = t66;

    // 0x14293bfdf: xor r8, r10
    r8 = t67;

    // 0x14293bfec: mov r9, rax
    r9 = v4248;

    // 0x14293bfef: xor r9, rdi
    r9 = t68;

    // 0x14293bff2: imul r9, rdi
    r9 = t69;

    // 0x14293bff6: mov rcx, r9
    rcx = v4447;

    // 0x14293bff9: shr rcx, 0x3c
    rcx = t70;

    // 0x14293bffd: mov r10, r9
    r10 = v4447;

    // 0x14293c000: shr r10, 0x20
    r10 = t71;

    // 0x14293c004: shr r10, cl
    r10 = t72;

    // 0x14293c007: xor r10, r9
    r10 = t73;

    // 0x14293c00a: imul r10, rdi
    r10 = t74;

    // 0x14293c00e: xor r10, rdx
    r10 = t75;

    // 0x14293c01b: xor rcx, r10
    rcx = t76;

    // 0x14293c01e: imul r14, qword ptr [r12 + 0x170]
    r14 = t77;

    // 0x14293c030: or rcx, r8
    rcx = t78;

    // 0x14293c033: sete dil
    rdi = t79;

    // 0x14293c041: xor rax, r8
    rax = t80;

    // 0x14293c044: imul rax, r8
    rax = t81;

    // 0x14293c048: mov rcx, rax
    rcx = v4543;

    // 0x14293c04b: shr rcx, 0x3c
    rcx = t82;

    // 0x14293c04f: mov r9, rax
    r9 = v4543;

    // 0x14293c052: shr r9, 0x20
    r9 = t83;

    // 0x14293c056: shr r9, cl
    r9 = t84;

    // 0x14293c059: xor r9, rax
    r9 = t85;

    // 0x14293c05c: imul r9, r8
    r9 = t86;

    // 0x14293c060: xor r9, rdx
    r9 = t87;

    // 0x14293c075: sete al
    rax = t88;

    // 0x14293c078: and eax, edi
    rax = t89;

    // 0x14293c07a: imul rax, rsi
    rax = t90;

    // 0x14293c07e: mov rbx, rax
    rbx = v4612;

    // 0x14293c0a9: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x14293c0bb: mov rsi, rax
    rsi = v4662;

    // 0x14293c0be: mov r10, rax
    r10 = v4662;

    // 0x14293c0c8: mov rcx, rsi
    rcx = v4677;

    // 0x14293c0cf: mov rax, rsi
    rax = v4677;

    // 0x14293c0e3: mov r9, r10
    r9 = v4668;

    // 0x14293c0e6: mov r14, r10
    r14 = v4668;

    // 0x14293c0f0: mov rcx, r9
    rcx = v4719;

    // 0x14293c0f7: mov r10, r9
    r10 = v4719;

    // 0x14293c129: mov r8, r14
    r8 = v4710;

    // 0x14293c133: mov rcx, r8
    rcx = v4797;

    // 0x14293c13a: mov r9, r8
    r9 = v4797;

    // 0x14293c15b: mov r8, rcx
    r8 = v4846;

    // 0x14293c174: mov r13, rbx
    r13 = v4616;

    // 0x14293c177: neg r13
    r13 = t91;

    // 0x14293c18b: sub r10, rbx
    r10 = t92;

    // 0x14293c18e: add r10, 0x95b3c
    r10 = t93;

    // 0x14293c1b1: mov r9, r14
    r9 = v4710;

    // 0x14293c1b4: mov r8, r14
    r8 = v4710;

    // 0x14293c1c5: mov rcx, r9
    rcx = v4975;

    // 0x14293c1cc: mov r11, r9
    r11 = v4975;

    // 0x14293c1d6: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14293c1de: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14293c1e7: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14293c1f3: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14293c202: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14293c211: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x14293c220: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14293c22f: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14293c23e: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14293c24d: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14293c266: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2949;

    // 0x14293c26a: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3019;

    // 0x14293c2a8: mov rdi, r8
    rdi = v4955;

    // 0x14293c2b2: mov rcx, rdi
    rcx = v5225;

    // 0x14293c2b9: mov r8, rdi
    r8 = v5225;

    // 0x14293c2da: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3251;

    // 0x14293c2de: or rsi, qword ptr [rbp - 0x10]
    rsi = t94;

    // 0x14293c2e2: mov rax, r13
    rax = v4890;

    // 0x14293c2e5: sub rax, r10
    rax = v5291;

    // 0x14293c2e8: add r11, rax
    r11 = t95;

    // 0x14293c2ef: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2807;

    // 0x14293c2f3: mov r8, qword ptr [rbp - 0x30]
    r8 = v2884;

    // 0x14293c2fa: sub rax, r11
    rax = v5293;

    // 0x14293c307: add r9, rax
    r9 = t96;

    // 0x14293c31a: or rsi, qword ptr [rbp - 0x58]
    rsi = t97;

    // 0x14293c328: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3809;

    // 0x14293c32c: mov rcx, qword ptr [rcx + rsi]
    rcx = v5138;

    // 0x14293c33e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3869;

    // 0x14293c342: mov rcx, qword ptr [rcx + rsi]
    rcx = v5138;

    // 0x14293c354: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3929;

    // 0x14293c358: mov rcx, qword ptr [rcx + rsi]
    rcx = v5138;

    // 0x14293c36a: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3989;

    // 0x14293c36e: mov rcx, qword ptr [rcx + rsi]
    rcx = v5138;

    // 0x14293c380: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4049;

    // 0x14293c387: mov rcx, qword ptr [rcx + rsi]
    rcx = v5138;

    // 0x14293c399: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4109;

    // 0x14293c3a0: mov rcx, qword ptr [rcx + rsi]
    rcx = v5138;

    // 0x14293c3b2: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4169;

    // 0x14293c3b9: mov rcx, qword ptr [rcx + rsi]
    rcx = v5138;

    // 0x14293c3c1: sete dl
    rdx = t98;

    // 0x14293c3ce: mov rsi, qword ptr [rbp - 0x150]
    rsi = v2897;

    // 0x14293c3d5: xor rsi, rdi
    rsi = t99;

    // 0x14293c3d8: imul rsi, rdi
    rsi = t100;

    // 0x14293c3dc: mov rcx, rsi
    rcx = v5505;

    // 0x14293c3df: shr rcx, 0x3c
    rcx = t101;

    // 0x14293c3e3: mov r13, rsi
    r13 = v5505;

    // 0x14293c3e6: shr r13, 0x20
    r13 = t102;

    // 0x14293c3ea: shr r13, cl
    r13 = t103;

    // 0x14293c3f4: xor r13, rsi
    r13 = t104;

    // 0x14293c3f7: imul r13, rdi
    r13 = t105;

    // 0x14293c3fb: xor r13, qword ptr [rbp - 0x140]
    r13 = t106;

    // 0x14293c402: lea rcx, [rax + r13]
    rcx = t107;

    // 0x14293c406: sub rcx, r9
    rcx = v5570;

    // 0x14293c413: add rdx, rcx
    rdx = t108;

    // 0x14293c41e: mov rsi, rax
    rsi = v5324;

    // 0x14293c421: sub rsi, r15
    rsi = v5596;

    // 0x14293c42e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3307;

    // 0x14293c439: mov rcx, rdi
    rcx = v5617;

    // 0x14293c440: mov r8, rdi
    r8 = v5617;

    // 0x14293c447: shr r8, cl
    r8 = v5632;

    // 0x14293c454: add rcx, rsi
    rcx = t109;

    // 0x14293c465: add rax, r8
    rax = t110;

    // 0x14293c468: sub rax, r9
    rax = v5674;

    // 0x14293c46b: sub rax, rdx
    rax = v5682;

    // 0x14293c476: sub rax, rcx
    rax = v5690;

    // 0x14293c483: add rdx, rax
    rdx = t111;

    // 0x14293c486: mov rax, qword ptr [rbp - 0x88]
    rax = v4616;

    // 0x14293c48d: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5004;

    // 0x14293c491: add rax, rsi
    rax = t112;

    // 0x14293c494: add r10, rax
    r10 = v5724;

    // 0x14293c497: add r10, r11
    r10 = v5732;

    // 0x14293c49a: add r10, r15
    r10 = v5740;

    // 0x14293c49d: add r10, rcx
    r10 = v5748;

    // 0x14293c4aa: add rcx, r10
    rcx = t113;

    // 0x14293c4b5: add rcx, rdx
    rcx = v5766;

    // 0x14293c4bc: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3307;

    // 0x14293c4c0: mov rax, qword ptr [rbp - 0x38]
    rax = v5445;

    // 0x14293c4c7: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3732;

    // 0x14293c4ce: imul rcx, rdi
    rcx = t114;

    // 0x14293c4d2: add rcx, rax
    rcx = t115;

    // 0x14293c4d9: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5017;

    // 0x14293c4dd: mov rax, qword ptr [rbp - 0x40]
    rax = v5479;

    // 0x14293c4e1: sub rcx, rax
    rcx = t116;

    // 0x14293c4e4: imul rcx, rdi
    rcx = t117;

    // 0x14293c4e8: add rcx, rax
    rcx = t118;

    // 0x14293c4ef: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5030;

    // 0x14293c4f3: mov rax, qword ptr [rbp - 0x48]
    rax = v5428;

    // 0x14293c4f7: sub rcx, rax
    rcx = t119;

    // 0x14293c4fa: imul rcx, rdi
    rcx = t120;

    // 0x14293c4fe: add rcx, rax
    rcx = t121;

    // 0x14293c505: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5095;

    // 0x14293c50c: mov eax, ebx
    rax = t122;

    // 0x14293c50e: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5056;

    // 0x14293c515: sub r9, rax
    r9 = t123;

    // 0x14293c518: imul r9, rdi
    r9 = t124;

    // 0x14293c51c: add r9, rax
    r9 = t125;

    // 0x14293c51f: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5069;

    // 0x14293c526: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5462;

    // 0x14293c52a: sub rdx, rcx
    rdx = t126;

    // 0x14293c52d: imul rdx, rdi
    rdx = t127;

    // 0x14293c531: add rdx, rcx
    rdx = t128;

    // 0x14293c534: mov r15, qword ptr [rbp - 0xa8]
    r15 = v4710;

    // 0x14293c53b: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5082;

    // 0x14293c542: sub rcx, r15
    rcx = t129;

    // 0x14293c550: mov rax, qword ptr [rbp - 0x68]
    rax = v5185;

    // 0x14293c565: mov r10, qword ptr [rbp - 0x128]
    r10 = v4227;

    // 0x14293c56c: mov rax, qword ptr [rax + r10]
    rax = v5138;

    // 0x14293c570: mov r10, qword ptr [rbp - 0x10]
    r10 = v5778;

    // 0x14293c578: mov r10, qword ptr [rbp - 0x28]
    r10 = v5815;

    // 0x14293c581: mov r10, qword ptr [rbp - 0x70]
    r10 = v5850;

    // 0x14293c58a: mov r10, qword ptr [rbp - 0x18]
    r10 = v5885;

    // 0x14293c5a6: setne dl
    rdx = t130;

    // 0x14293c5a9: or dl, r11b
    rdx = t130;

    // 0x14293c5ac: and dl, sil
    rdx = t130;

    // 0x14293c5af: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5342;

    // 0x14293c5b6: or r9, qword ptr [rbp - 0x30]
    r9 = v5534;

    // 0x14293c5ba: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3665;

    // 0x14293c5c1: or rsi, r9
    rsi = v6085;

    // 0x14293c5c7: or rsi, rdx
    rsi = v6101;

    // 0x14293c5ca: imul rsi, rcx
    rsi = v5959;

    // 0x14293c5ce: add rsi, r15
    rsi = t131;

    // 0x14293c5d9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5394;

    // 0x14293c5dd: sub rbx, rcx
    rbx = t132;

    // 0x14293c5e0: imul rbx, rdi
    rbx = t133;

    // 0x14293c5e4: add rbx, rcx
    rbx = t134;

    // 0x14293c5ef: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5108;

    // 0x14293c5f6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5377;

    // 0x14293c5fa: sub rdx, rcx
    rdx = t135;

    // 0x14293c5fd: imul rdx, rdi
    rdx = t136;

    // 0x14293c601: add rdx, rcx
    rdx = t137;

    // 0x14293c60c: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5121;

    // 0x14293c613: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5411;

    // 0x14293c617: sub rdx, rcx
    rdx = t138;

    // 0x14293c61a: imul rdx, rdi
    rdx = t139;

    // 0x14293c61e: add rdx, rcx
    rdx = t140;

    // 0x14293c629: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4503;

    // 0x14293c642: mov r11, qword ptr [rbp - 0x80]
    r11 = v2807;

    // 0x14293c65d: mov r15, qword ptr [rbp - 0x78]
    r15 = v5004;

    // 0x14293c661: mov rax, r15
    rax = v6282;

    // 0x14293c667: sub rax, rsi
    rax = v6286;

    // 0x14293c67a: mov r10, qword ptr [rbp - 0x90]
    r10 = v3650;

    // 0x14293c685: sub rax, rdi
    rax = v6312;

    // 0x14293c695: add rsi, rdx
    rsi = v6253;

    // 0x14293c698: add rsi, rdi
    rsi = v6344;

    // 0x14293c6a8: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3632;

    // 0x14293c6b3: add rax, r8
    rax = v6362;

    // 0x14293c6d8: mov r8, qword ptr [rbp - 0x100]
    r8 = v5043;

    // 0x14293c6df: mov rsi, r15
    rsi = v6282;

    // 0x14293c6e5: mov rax, qword ptr [rbp - 0xf0]
    rax = v4890;

    // 0x14293c6ec: sub rax, rsi
    rax = t141;

    // 0x14293c6ef: add rdx, rax
    rdx = t142;

    // 0x14293c6f6: mov rax, qword ptr [rbp - 0x88]
    rax = v4616;

    // 0x14293c6fd: add rax, rsi
    rax = t143;

    // 0x14293c700: add rax, rdx
    rax = v6450;

    // 0x14293c703: mov rdx, rax
    rdx = v6458;

    // 0x14293c710: add rdx, rax
    rdx = t144;

    // 0x14293c713: add rdx, 0x18810
    rdx = t145;

    // 0x14293c72c: add rdx, r13
    rdx = t146;

    // 0x14293c737: add rsi, rdx
    rsi = v6511;

    // 0x14293c742: or r14, qword ptr [rbp - 0x110]
    r14 = v4864;

    // 0x14293c76f: add rdx, r14
    rdx = v6557;

    // 0x14293c776: sub r14, rdx
    r14 = v6553;

    // 0x14293c783: add rsi, r14
    rsi = v6579;

    // 0x14293c78a: sub r14, rsi
    r14 = v6571;

    // 0x14293c797: add rdi, r14
    rdi = v6601;

    // 0x14293c79e: add rax, r8
    rax = v6414;

    // 0x14293c7a1: add rax, rdx
    rax = v6615;

    // 0x14293c7a4: add rax, rsi
    rax = v6623;

    // 0x14293c7a7: add rax, rdi
    rax = v6631;

    // 0x14293c7b7: add rdx, qword ptr [rbp - 0x10]
    rdx = t147;

    // 0x14293c7c2: pop rbp
    rbp = v2057;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v6376;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v6478;

    // 0x14038d534: mov rsp, r12
    rsp = v4246;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t148;
    zmm0 = t149;
    zmm0 = t150;
    zmm0 = t151;
    zmm0 = t152;
    zmm0 = t153;
    zmm0 = t154;
    zmm0 = t155;
    zmm0 = t156;
    zmm0 = t157;
    zmm0 = t158;

    // 0x14038d56b: mov r12, rsp
    r12 = v6695;

    // 0x142313f1c: mov rax, qword ptr [r12]
    rax = v5993;

    // 0x142313f2a: add rcx, rax
    rcx = t159;

    // 0x142313f3b: add rdx, rax
    rdx = t160;

    // 0x142313f46: add rcx, qword ptr [r12 + 0xc0]
    rcx = t161;

    // 0x142313f58: add rax, rcx
    rax = t162;

    // 0x14271b277: mov rbp, rsp
    rbp = v7792;

    // 0x14271b281: mov rax, qword ptr [r12]
    rax = v7732;

    // 0x14271b289: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14271b295: mov rdx, qword ptr [r12 + 0x48]
    rdx = v6006;

    // 0x14271b2a2: mov r8, r12
    r8 = v7709;

    // 0x14271b2a5: mov r12, qword ptr [r12 + 0x198]
    r12 = v7753;

    // 0x14271b2b7: xor r9, r12
    r9 = t163;

    // 0x14271b2da: seta cl
    rcx = t164;

    // 0x14271b2dd: mov r15, rcx
    r15 = v7888;

    // 0x14271b2e7: mov rax, r10
    rax = v7892;

    // 0x14271b2ed: mov rsi, rax
    rsi = v7896;

    // 0x14271b2f0: sub rsi, r9
    rsi = t165;

    // 0x14271b2fd: add rdi, rsi
    rdi = t166;

    // 0x14271b300: mov rcx, qword ptr [r8 + 0x50]
    rcx = v6019;

    // 0x14271b308: imul rdi, r15
    rdi = t167;

    // 0x14271b30c: add r9, r13
    r9 = t168;

    // 0x14271b30f: add r9, rdi
    r9 = t169;

    // 0x14271b312: mov r11, r8
    r11 = v7844;

    // 0x14271b319: mov rdi, qword ptr [r8 + 0x88]
    rdi = v6032;

    // 0x14271b332: mov rsi, qword ptr [r8 + 0xe8]
    rsi = v2051;

    // 0x14271b340: mov rsi, qword ptr [r8 + 0xf8]
    rsi = v5947;

    // 0x14271b347: mov rbx, qword ptr [r8 + 0x100]
    rbx = v6114;

    // 0x14271b34e: mov r8, qword ptr [r8 + 0x120]
    r8 = v6147;

    // 0x14271b359: mov r8, qword ptr [r11 + 0x150]
    r8 = v6182;

    // 0x14271b364: mov r8, qword ptr [r11 + 0x158]
    r8 = v6217;

    // 0x14271b387: mov r14, qword ptr [r11 + 0x170]
    r14 = v6236;

    // 0x14271b3aa: xor r9, r12
    r9 = t170;

    // 0x14271b3ad: mov rbx, rax
    rbx = v7896;

    // 0x14271b3b0: sub rbx, r9
    rbx = t171;

    // 0x14271b3bd: add r14, rbx
    r14 = t172;

    // 0x14271b3c0: imul r14, r15
    r14 = t173;

    // 0x14271b3c4: add r9, r13
    r9 = t174;

    // 0x14271b3c7: add r9, r14
    r9 = t175;

    // 0x14271b3e2: xor r9, r12
    r9 = t176;

    // 0x14271b3e5: mov rbx, rax
    rbx = v7896;

    // 0x14271b3e8: sub rbx, r9
    rbx = t177;

    // 0x14271b3f5: add r14, rbx
    r14 = t178;

    // 0x14271b3f8: imul r14, r15
    r14 = t179;

    // 0x14271b3fc: add r9, r13
    r9 = t180;

    // 0x14271b3ff: add r9, r14
    r9 = t181;

    // 0x14271b41a: xor rsi, r12
    rsi = t182;

    // 0x14271b41d: mov r9, rax
    r9 = v7896;

    // 0x14271b420: sub r9, rsi
    r9 = t183;

    // 0x14271b42d: add rbx, r9
    rbx = t184;

    // 0x14271b430: imul rbx, r15
    rbx = t185;

    // 0x14271b434: add rsi, r13
    rsi = t186;

    // 0x14271b437: add rsi, rbx
    rsi = t187;

    // 0x14271b452: xor rdx, r12
    rdx = t188;

    // 0x14271b455: mov rsi, rax
    rsi = v7896;

    // 0x14271b458: sub rsi, rdx
    rsi = t189;

    // 0x14271b465: add r9, rsi
    r9 = t190;

    // 0x14271b468: imul r9, r15
    r9 = t191;

    // 0x14271b46c: add rdx, r13
    rdx = t192;

    // 0x14271b46f: add rdx, r9
    rdx = t193;

    // 0x14271b48a: xor rdx, r12
    rdx = t194;

    // 0x14271b48d: mov rsi, rax
    rsi = v7896;

    // 0x14271b490: sub rsi, rdx
    rsi = t195;

    // 0x14271b49d: add r9, rsi
    r9 = t196;

    // 0x14271b4a0: imul r9, r15
    r9 = t197;

    // 0x14271b4a4: add rdx, r13
    rdx = t198;

    // 0x14271b4a7: add rdx, r9
    rdx = t199;

    // 0x14271b4c2: xor rdx, r12
    rdx = t200;

    // 0x14271b4c5: mov rsi, rax
    rsi = v7896;

    // 0x14271b4c8: sub rsi, rdx
    rsi = t201;

    // 0x14271b4d5: add r8, rsi
    r8 = t202;

    // 0x14271b4d8: imul r8, r15
    r8 = t203;

    // 0x14271b4dc: add rdx, r13
    rdx = t204;

    // 0x14271b4df: add rdx, r8
    rdx = t205;

    // 0x14271b4ec: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8013;

    // 0x14271b4fe: xor rdx, r12
    rdx = t206;

    // 0x14271b501: mov rsi, rax
    rsi = v7896;

    // 0x14271b504: sub rsi, rdx
    rsi = t207;

    // 0x14271b511: add rdi, rsi
    rdi = t208;

    // 0x14271b514: imul rdi, r15
    rdi = t209;

    // 0x14271b518: add rdx, r13
    rdx = t210;

    // 0x14271b51b: add rdx, rdi
    rdx = t211;

    // 0x14271b528: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8026;

    // 0x14271b53a: xor rdx, r12
    rdx = t212;

    // 0x14271b53d: mov rsi, rax
    rsi = v7896;

    // 0x14271b540: sub rsi, rdx
    rsi = t213;

    // 0x14271b54d: add rdi, rsi
    rdi = t214;

    // 0x14271b55d: add rsi, rdx
    rsi = t215;

    // 0x14271b56a: xor rdx, r12
    rdx = t216;

    // 0x14271b577: add r8, rdx
    r8 = t217;

    // 0x14271b57a: imul rdi, r15
    rdi = t218;

    // 0x14271b58c: xor rdx, r12
    rdx = t219;

    // 0x14271b58f: add rdx, qword ptr [rbp - 0x38]
    rdx = t220;

    // 0x14271b593: sub r10, rdx
    r10 = t221;

    // 0x14271b5a0: add rdi, r10
    rdi = t222;

    // 0x14271b5a3: imul rdi, r15
    rdi = t223;

    // 0x14271b5a7: add rdi, rdx
    rdi = t224;

    // 0x14271b5c2: xor rcx, r12
    rcx = t225;

    // 0x14271b5c5: mov rdx, rax
    rdx = v7896;

    // 0x14271b5c8: sub rdx, rcx
    rdx = t226;

    // 0x14271b5d5: add rsi, rdx
    rsi = t227;

    // 0x14271b5d8: imul rsi, r15
    rsi = t228;

    // 0x14271b5dc: add rcx, r13
    rcx = t229;

    // 0x14271b5df: add rcx, rsi
    rcx = t230;

    // 0x14271b5ec: xor rdi, r12
    rdi = t231;

    // 0x14271b5ff: add rsi, rdi
    rsi = t232;

    // 0x14271b606: adc rdx, -1
    rdx = t233;

    // 0x14271b60e: movq xmm0, rsi
    zmm0 = t234;

    // 0x14271b613: movq xmm1, rdx
    zmm1 = t235;

    // 0x14271b618: punpcklqdq xmm0, xmm1
    zmm0 = t236;

    // 0x14271b635: xor rcx, r12
    rcx = t237;

    // 0x14271b638: mov rdx, rax
    rdx = v7896;

    // 0x14271b63b: sub rdx, rcx
    rdx = t238;

    // 0x14271b648: add rsi, rdx
    rsi = t239;

    // 0x14271b64b: imul rsi, r15
    rsi = t240;

    // 0x14271b64f: add rcx, r13
    rcx = t241;

    // 0x14271b652: add rcx, rsi
    rcx = t242;

    // 0x14271b66e: xor rcx, r12
    rcx = t243;

    // 0x14271b671: mov rdx, rax
    rdx = v7896;

    // 0x14271b674: sub rdx, rcx
    rdx = t244;

    // 0x14271b681: add rsi, rdx
    rsi = t245;

    // 0x14271b684: imul rsi, r15
    rsi = t246;

    // 0x14271b688: add rcx, r13
    rcx = t247;

    // 0x14271b68b: add rcx, rsi
    rcx = t248;

    // 0x14271b6a7: xor rcx, r12
    rcx = t249;

    // 0x14271b6b4: sub rsi, rcx
    rsi = t250;

    // 0x14271b6cc: add rdx, rcx
    rdx = t251;

    // 0x14271b6d3: lea rcx, [rsi + rax]
    rcx = t252;

    // 0x14271b6d7: imul rcx, r15
    rcx = t253;

    // 0x14271b6ea: xor rcx, r12
    rcx = t254;

    // 0x14271b6ed: sub rax, rcx
    rax = t255;

    // 0x14271b6fa: add rdx, rax
    rdx = t256;

    // 0x14271b6fd: imul rdx, r15
    rdx = t257;

    // 0x14271b701: add rcx, r13
    rcx = t258;

    // 0x14271b704: add rcx, rdx
    rcx = t259;

    // 0x14271b711: xor rax, r12
    rax = t260;

    // 0x14271b71e: add rdx, rax
    rdx = t261;

    // 0x14271b739: mov r9, qword ptr [rbp - 0x20]
    r9 = v8067;

    // 0x14271b73d: mov rax, r9
    rax = v9134;

    // 0x14271b740: xor rax, rsi
    rax = t262;

    // 0x14271b743: imul rax, rsi
    rax = t263;

    // 0x14271b747: mov rcx, rax
    rcx = v9145;

    // 0x14271b74a: shr rcx, 0x3c
    rcx = t264;

    // 0x14271b74e: mov rdx, rax
    rdx = v9145;

    // 0x14271b751: shr rdx, 0x20
    rdx = t265;

    // 0x14271b755: shr rdx, cl
    rdx = t266;

    // 0x14271b758: xor rdx, rax
    rdx = t267;

    // 0x14271b765: mov r8, r9
    r8 = v9134;

    // 0x14271b768: xor r8, rdi
    r8 = t268;

    // 0x14271b76b: imul r8, rdi
    r8 = t269;

    // 0x14271b76f: mov rcx, r8
    rcx = v9192;

    // 0x14271b772: shr rcx, 0x3c
    rcx = t270;

    // 0x14271b776: mov rax, r8
    rax = v9192;

    // 0x14271b779: shr rax, 0x20
    rax = t271;

    // 0x14271b77d: shr rax, cl
    rax = t272;

    // 0x14271b780: imul rdx, rsi
    rdx = t273;

    // 0x14271b784: xor rax, r8
    rax = t274;

    // 0x14271b787: imul rax, rdi
    rax = t275;

    // 0x14271b78b: xor rdx, rax
    rdx = t276;

    // 0x14271b798: mov r8, r9
    r8 = v9134;

    // 0x14271b79b: mov rdi, r9
    rdi = v9134;

    // 0x14271b79e: xor rdi, rsi
    rdi = t277;

    // 0x14271b7a1: imul rdi, rsi
    rdi = t278;

    // 0x14271b7a5: mov rcx, rdi
    rcx = v9256;

    // 0x14271b7a8: shr rcx, 0x3c
    rcx = t279;

    // 0x14271b7ac: mov r9, rdi
    r9 = v9256;

    // 0x14271b7af: shr r9, 0x20
    r9 = t280;

    // 0x14271b7b3: shr r9, cl
    r9 = t281;

    // 0x14271b7c0: add r14, rdx
    r14 = t282;

    // 0x14271b7c3: xor r9, rdi
    r9 = t283;

    // 0x14271b7c6: imul r9, rsi
    r9 = t284;

    // 0x14271b7ca: xor r9, rax
    r9 = t285;

    // 0x14271b7da: sete bl
    rbx = t286;

    // 0x14271b7ea: mov rsi, r8
    rsi = v9245;

    // 0x14271b7ed: xor rsi, rdx
    rsi = t287;

    // 0x14271b7f0: imul rsi, rdx
    rsi = t288;

    // 0x14271b7f4: mov rcx, rsi
    rcx = v9340;

    // 0x14271b7f7: shr rcx, 0x3c
    rcx = t289;

    // 0x14271b7fb: mov rdi, rsi
    rdi = v9340;

    // 0x14271b7fe: shr rdi, 0x20
    rdi = t290;

    // 0x14271b802: shr rdi, cl
    rdi = t291;

    // 0x14271b805: xor rdi, rsi
    rdi = t292;

    // 0x14271b808: imul rdi, rdx
    rdi = t293;

    // 0x14271b80c: xor rdi, rax
    rdi = t294;

    // 0x14271b81e: sete dl
    rdx = t295;

    // 0x14271b821: mov edi, edx
    rdi = t296;

    // 0x14271b830: mov rsi, r8
    rsi = v9245;

    // 0x14271b833: xor rsi, rdx
    rsi = t297;

    // 0x14271b836: imul rsi, rdx
    rsi = t298;

    // 0x14271b83a: mov rcx, rsi
    rcx = v9427;

    // 0x14271b83d: shr rcx, 0x3c
    rcx = t299;

    // 0x14271b841: mov r9, rsi
    r9 = v9427;

    // 0x14271b844: shr r9, 0x20
    r9 = t300;

    // 0x14271b848: shr r9, cl
    r9 = t301;

    // 0x14271b84b: xor r9, rsi
    r9 = t302;

    // 0x14271b84e: imul r9, rdx
    r9 = t303;

    // 0x14271b852: xor r9, rax
    r9 = t304;

    // 0x14271b855: mov edx, edi
    rdx = t296;

    // 0x14271b857: and dl, bl
    rdx = t305;

    // 0x14271b868: sete cl
    rcx = t306;

    // 0x14271b86b: mov r10d, ecx
    r10 = t307;

    // 0x14271b87b: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7924;

    // 0x14271b87f: mov rsi, rdi
    rsi = v9514;

    // 0x14271b882: xor rsi, rax
    rsi = t308;

    // 0x14271b885: imul rsi, rax
    rsi = t309;

    // 0x14271b889: mov rcx, rsi
    rcx = v9525;

    // 0x14271b88c: shr rcx, 0x3c
    rcx = t310;

    // 0x14271b890: mov r8, rsi
    r8 = v9525;

    // 0x14271b893: shr r8, 0x20
    r8 = t311;

    // 0x14271b897: shr r8, cl
    r8 = t312;

    // 0x14271b8a4: mov rbx, rdi
    rbx = v9514;

    // 0x14271b8a7: xor rbx, r9
    rbx = t313;

    // 0x14271b8aa: imul rbx, r9
    rbx = t314;

    // 0x14271b8ae: mov rcx, rbx
    rcx = v9565;

    // 0x14271b8b1: shr rcx, 0x3c
    rcx = t315;

    // 0x14271b8b5: mov r13, rbx
    r13 = v9565;

    // 0x14271b8b8: shr r13, 0x20
    r13 = t316;

    // 0x14271b8bc: shr r13, cl
    r13 = t317;

    // 0x14271b8bf: xor r8, rsi
    r8 = t318;

    // 0x14271b8c2: imul r8, rax
    r8 = t319;

    // 0x14271b8c6: xor r13, rbx
    r13 = t320;

    // 0x14271b8c9: imul r13, r9
    r13 = t321;

    // 0x14271b8cd: xor r13, r8
    r13 = t322;

    // 0x14271b8da: xor rax, r13
    rax = t323;

    // 0x14271b8e7: mov r9, rdi
    r9 = v9514;

    // 0x14271b8ea: xor r9, rsi
    r9 = t324;

    // 0x14271b8ed: imul r9, rsi
    r9 = t325;

    // 0x14271b8f1: mov rcx, r9
    rcx = v9643;

    // 0x14271b8f4: shr rcx, 0x3c
    rcx = t326;

    // 0x14271b8f8: mov rbx, r9
    rbx = v9643;

    // 0x14271b8fb: shr rbx, 0x20
    rbx = t327;

    // 0x14271b8ff: shr rbx, cl
    rbx = t328;

    // 0x14271b902: xor rbx, r9
    rbx = t329;

    // 0x14271b905: imul rbx, rsi
    rbx = t330;

    // 0x14271b909: xor rbx, r8
    rbx = t331;

    // 0x14271b916: xor r9, rbx
    r9 = t332;

    // 0x14271b923: mov rbx, rdi
    rbx = v9514;

    // 0x14271b926: xor rbx, rsi
    rbx = t333;

    // 0x14271b929: imul rbx, rsi
    rbx = t334;

    // 0x14271b92d: mov rcx, rbx
    rcx = v9710;

    // 0x14271b930: shr rcx, 0x3c
    rcx = t335;

    // 0x14271b934: mov r13, rbx
    r13 = v9710;

    // 0x14271b937: shr r13, 0x20
    r13 = t336;

    // 0x14271b93b: shr r13, cl
    r13 = t337;

    // 0x14271b93e: or r9, rax
    r9 = t338;

    // 0x14271b941: xor r13, rbx
    r13 = t339;

    // 0x14271b944: imul r13, rsi
    r13 = t340;

    // 0x14271b948: xor r13, r8
    r13 = t341;

    // 0x14271b955: xor rax, r13
    rax = t342;

    // 0x14271b958: movzx ecx, dl
    rcx = t343;

    // 0x14271b95b: and ecx, r10d
    rcx = t344;

    // 0x14271b962: imul r14, rcx
    r14 = t345;

    // 0x14271b966: mov r13d, r12d
    r13 = t346;

    // 0x14271b969: mov rdx, r15
    rdx = v7890;

    // 0x14271b970: and r13d, edx
    r13 = t347;

    // 0x14271b97d: sub r10, r14
    r10 = t348;

    // 0x14271b980: imul r10, r13
    r10 = t349;

    // 0x14271b986: or rax, r9
    rax = t350;

    // 0x14271b989: mov ecx, r12d
    rcx = t351;

    // 0x14271b98c: not cl
    rcx = t352;

    // 0x14271b98e: sete bl
    rbx = t353;

    // 0x14271b991: or cl, byte ptr [rbp - 2]
    rcx = t354;

    // 0x14271b994: mov r15d, ebx
    r15 = t355;

    // 0x14271b997: and r15d, edx
    r15 = t356;

    // 0x14271b99a: movzx eax, cl
    rax = t357;

    // 0x14271b99d: and eax, 1
    rax = t358;

    // 0x14271b9a0: or rax, r15
    rax = t359;

    // 0x14271b9ad: imul rsi, rax
    rsi = t360;

    // 0x14271b9b1: movabs r11, 0x3b89b652c72e374b
    r11 = 0x3b89b652c72e374b;

    // 0x14271b9bb: mov rdx, rdi
    rdx = v9514;

    // 0x14271b9be: xor rdx, r11
    rdx = t361;

    // 0x14271b9c1: imul rdx, r11
    rdx = t362;

    // 0x14271b9c5: mov rcx, rdx
    rcx = v9913;

    // 0x14271b9c8: shr rcx, 0x3c
    rcx = t363;

    // 0x14271b9cc: mov rax, rdx
    rax = v9913;

    // 0x14271b9cf: shr rax, 0x20
    rax = t364;

    // 0x14271b9d3: shr rax, cl
    rax = t365;

    // 0x14271b9e0: add r9, rsi
    r9 = t366;

    // 0x14271b9e3: imul r9, rdi
    r9 = t367;

    // 0x14271b9e7: xor rax, rdx
    rax = t368;

    // 0x14271b9ea: imul rax, r11
    rax = t369;

    // 0x14271b9ee: xor rax, r8
    rax = t370;

    // 0x14271b9f1: sub rax, r14
    rax = t371;

    // 0x14271b9f4: sub rax, r10
    rax = t372;

    // 0x14271ba01: add rcx, rax
    rcx = t373;

    // 0x14271ba04: add r14, qword ptr [rbp - 0x28]
    r14 = t374;

    // 0x14271ba08: add r14, r10
    r14 = t375;

    // 0x14271ba15: add rdx, r14
    rdx = t376;

    // 0x14271ba18: imul rcx, r15
    rcx = t377;

    // 0x14271ba1c: add rdx, rcx
    rdx = t378;

    // 0x14271ba29: xor rsi, r12
    rsi = t379;

    // 0x14271ba2c: mov rcx, r13
    rcx = v9817;

    // 0x14271ba2f: or rcx, qword ptr [rbp - 0x10]
    rcx = t380;

    // 0x14271ba33: or rcx, r15
    rcx = t381;

    // 0x14271ba36: mov rax, qword ptr [rbp - 0xa8]
    rax = v7827;

    // 0x14271ba3d: mov r10, qword ptr [rbp - 0x90]
    r10 = v7996;

    // 0x14271ba44: sub r10, rax
    r10 = t382;

    // 0x14271ba47: imul r10, rcx
    r10 = t383;

    // 0x14271ba4b: add r10, rax
    r10 = t384;

    // 0x14271ba4e: sub rax, rsi
    rax = t385;

    // 0x14271ba5b: add r8, rax
    r8 = t386;

    // 0x14271ba68: add rax, rsi
    rax = t387;

    // 0x14271ba6b: imul r8, rcx
    r8 = t388;

    // 0x14271ba6f: add rax, r8
    rax = t389;

    // 0x14271ba72: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7844;

    // 0x14271ba81: mov rax, qword ptr [rbp - 0x88]
    rax = v7970;

    // 0x14271ba88: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8067;

    // 0x14271ba8c: sub rax, rsi
    rax = t390;

    // 0x14271ba8f: imul rax, rcx
    rax = t391;

    // 0x14271ba93: add rax, rsi
    rax = t392;

    // 0x14271ba9d: mov r9, rdi
    r9 = v10127;

    // 0x14271baaa: xor rax, r12
    rax = t393;

    // 0x14271bab7: sub rsi, rax
    rsi = t394;

    // 0x14271baba: mov r14, qword ptr [rbp - 0x58]
    r14 = v7842;

    // 0x14271babe: add rax, r14
    rax = t395;

    // 0x14271bacb: add rdi, rax
    rdi = t396;

    // 0x14271bace: imul rsi, rcx
    rsi = t397;

    // 0x14271bad2: add rdi, rsi
    rdi = t398;

    // 0x14271badc: mov r8, qword ptr [rbp - 0x60]
    r8 = v8969;

    // 0x14271bae0: sub r8, r14
    r8 = t399;

    // 0x14271bae3: add r8, qword ptr [rbp - 0x30]
    r8 = t400;

    // 0x14271bae7: imul r8, rcx
    r8 = t401;

    // 0x14271baeb: add r8, qword ptr [rbp - 0x68]
    r8 = t402;

    // 0x14271baef: mov rdi, qword ptr [rbp - 0x98]
    rdi = v8054;

    // 0x14271baf6: sub rdi, qword ptr [rbp - 0x70]
    rdi = t403;

    // 0x14271bb04: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8041;

    // 0x14271bb0b: sbb rsi, rcx
    rsi = t404;

    // 0x14271bb18: add rax, rdi
    rax = t405;

    // 0x14271bb1b: adc rsi, rcx
    rsi = t406;

    // 0x14271bb25: mov ecx, dword ptr [rbp - 0x14]
    rcx = t407;

    // 0x14271bb28: and cl, byte ptr [rbp - 1]
    rcx = t408;

    // 0x14271bb2b: movzx ecx, cl
    rcx = t409;

    // 0x14271bb2e: mov edi, dword ptr [rbp - 0x18]
    rdi = t410;

    // 0x14271bb31: and edi, ecx
    rdi = t411;

    // 0x14271bb33: or ebx, r12d
    rbx = t412;

    // 0x14271bb36: and ebx, dword ptr [rbp - 0x48]
    rbx = t413;

    // 0x14271bb39: or ebx, edi
    rbx = t414;

    // 0x14271bb3b: imul rsi, rbx
    rsi = t415;

    // 0x14271bb3f: imul rax, rbx
    rax = t416;

    // 0x14271bb43: add rax, qword ptr [rbp - 0x78]
    rax = t417;

    // 0x14271bb47: adc rsi, qword ptr [rbp - 0x80]
    rsi = t418;

    // 0x14271bb60: xor r12d, 0xc1d7313c
    r12 = t419;

    // 0x14271bb71: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7814;

    // 0x14271bb75: add rax, rsi
    rax = t420;

    // 0x14271bb78: mov ecx, eax
    rcx = t421;

    // 0x14271bb7a: sub ecx, r12d
    rcx = t422;

    // 0x14271bb7d: add ecx, 0x7f741995
    rcx = t423;

    // 0x14271bb83: imul ecx, r13d
    rcx = t424;

    // 0x14271bb87: add ecx, r12d
    rcx = t425;

    // 0x14271bb8a: add ecx, 0x808be66b
    rcx = t426;

    // 0x14271bb97: mov r8, qword ptr [rbp - 0x38]
    r8 = v7983;

    // 0x14271bb9b: add rsi, r8
    rsi = t427;

    // 0x14271bba8: add rcx, rsi
    rcx = t428;

    // 0x14271bbab: shr rax, 0x20
    rax = t429;

    // 0x14271bbaf: sub eax, ecx
    rax = t430;

    // 0x14271bbb1: imul eax, r13d
    rax = t431;

    // 0x14271bbb5: add eax, ecx
    rax = t432;

    // 0x14271bbbe: shr rcx, 0x20
    rcx = t433;

    // 0x14271bbd3: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9778;

    // 0x14271bbd7: imul rax, rsi
    rax = t434;

    // 0x14271bbe5: imul rcx, rsi
    rcx = t435;

    // 0x14271bbf3: add rsi, rcx
    rsi = t436;

    // 0x14271bbf6: imul rsi, r13
    rsi = t437;

    // 0x14271bbfa: sub rcx, rsi
    rcx = t438;

    // 0x14271bc07: add rdi, rcx
    rdi = t439;

    // 0x14271bc0a: imul rdi, r15
    rdi = t440;

    // 0x14271bc0e: add rax, r8
    rax = t441;

    // 0x14271bc11: add rax, rsi
    rax = t442;

    // 0x14271bc14: add rax, rdi
    rax = t443;

    // 0x14271bc17: add rax, rdx
    rax = t444;

    // 0x14271bc24: add rcx, rax
    rcx = t445;

    // 0x14271bc27: mov r12, r9
    r12 = v10197;

    // 0x14271bc31: pop rbp
    rbp = v6673;
    rsp = 0x7fff001fed18;

    // 0x14042a023: mov rbp, qword ptr [r12 + 0x19c]
    rbp = t446;

    // 0x14042a02b: mov ecx, dword ptr [r12 + 0x198]
    rcx = t426;

    // 0x1404615cb: call 0x14038d063
    *(uint64_t*)0x7fff001fee38 = 0x1404615d0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t447;
    *(uint8_t*)0x7fff001fee4e = t448;
    *(uint8_t*)0x7fff001fee4d = t449;
    *(uint8_t*)0x7fff001fee4c = t450;
    *(uint8_t*)0x7fff001fee4b = t451;
    *(uint8_t*)0x7fff001fee4a = t452;
    *(uint8_t*)0x7fff001fee49 = t453;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t454;
    *(uint8_t*)0x7fff001fee76 = t455;
    *(uint8_t*)0x7fff001fee75 = t456;
    *(uint8_t*)0x7fff001fee74 = t457;
    *(uint8_t*)0x7fff001fee73 = t458;
    *(uint8_t*)0x7fff001fee72 = t459;
    *(uint8_t*)0x7fff001fee71 = t460;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t461;
    *(uint8_t*)0x7fff001fee96 = t462;
    *(uint8_t*)0x7fff001fee95 = t463;
    *(uint8_t*)0x7fff001fee94 = t464;
    *(uint8_t*)0x7fff001fee93 = t465;
    *(uint8_t*)0x7fff001fee92 = t466;
    *(uint8_t*)0x7fff001fee91 = t467;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t468;
    *(uint8_t*)0x7fff001feece = t469;
    *(uint8_t*)0x7fff001feecd = t470;
    *(uint8_t*)0x7fff001feecc = t471;
    *(uint8_t*)0x7fff001feecb = t472;
    *(uint8_t*)0x7fff001feeca = t473;
    *(uint8_t*)0x7fff001feec9 = t474;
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
    *(uint8_t*)0x7fff001fee27 = t475;
    *(uint8_t*)0x7fff001fee26 = t476;
    *(uint8_t*)0x7fff001fee25 = t477;
    *(uint8_t*)0x7fff001fee24 = t478;
    *(uint8_t*)0x7fff001fee23 = t479;
    *(uint8_t*)0x7fff001fee22 = t480;
    *(uint8_t*)0x7fff001fee21 = t481;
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
    *(uint8_t*)0x7fff001fef2f = t482;
    *(uint8_t*)0x7fff001fef2e = t483;
    *(uint8_t*)0x7fff001fef2d = t484;
    *(uint8_t*)0x7fff001fef2c = t485;
    *(uint8_t*)0x7fff001fef2b = t486;
    *(uint8_t*)0x7fff001fef2a = t487;
    *(uint8_t*)0x7fff001fef29 = t488;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t489;
    *(uint8_t*)0x7fff001fef3e = t490;
    *(uint8_t*)0x7fff001fef3d = t491;
    *(uint8_t*)0x7fff001fef3c = t492;
    *(uint8_t*)0x7fff001fef3b = t493;
    *(uint8_t*)0x7fff001fef3a = t494;
    *(uint8_t*)0x7fff001fef39 = t495;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t496;
    *(uint8_t*)0x7fff001fef46 = t497;
    *(uint8_t*)0x7fff001fef45 = t498;
    *(uint8_t*)0x7fff001fef44 = t499;
    *(uint8_t*)0x7fff001fef43 = t500;
    *(uint8_t*)0x7fff001fef42 = t501;
    *(uint8_t*)0x7fff001fef41 = t502;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t503;
    *(uint8_t*)0x7fff001fef66 = t504;
    *(uint8_t*)0x7fff001fef65 = t505;
    *(uint8_t*)0x7fff001fef64 = t506;
    *(uint8_t*)0x7fff001fef63 = t507;
    *(uint8_t*)0x7fff001fef62 = t508;
    *(uint8_t*)0x7fff001fef61 = t509;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t510;
    *(uint8_t*)0x7fff001fef96 = t511;
    *(uint8_t*)0x7fff001fef95 = t512;
    *(uint8_t*)0x7fff001fef94 = t513;
    *(uint8_t*)0x7fff001fef93 = t514;
    *(uint8_t*)0x7fff001fef92 = t515;
    *(uint8_t*)0x7fff001fef91 = t516;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t517;
    *(uint8_t*)0x7fff001fef9e = t518;
    *(uint8_t*)0x7fff001fef9d = t519;
    *(uint8_t*)0x7fff001fef9c = t520;
    *(uint8_t*)0x7fff001fef9b = t521;
    *(uint8_t*)0x7fff001fef9a = t522;
    *(uint8_t*)0x7fff001fef99 = t523;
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
    *(uint8_t*)0x7fff001fefb7 = t524;
    *(uint8_t*)0x7fff001fefb6 = t525;
    *(uint8_t*)0x7fff001fefb5 = t526;
    *(uint8_t*)0x7fff001fefb4 = t527;
    *(uint8_t*)0x7fff001fefb3 = t528;
    *(uint8_t*)0x7fff001fefb2 = t529;
    *(uint8_t*)0x7fff001fefb1 = t530;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404615da: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14230d8a4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14230d8b2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14230d8c7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14293ba7a: push rbp
    *(uint8_t*)0x7fff001fee37 = t503;
    *(uint8_t*)0x7fff001fee36 = t504;
    *(uint8_t*)0x7fff001fee35 = t505;
    *(uint8_t*)0x7fff001fee34 = t506;
    *(uint8_t*)0x7fff001fee33 = t507;
    *(uint8_t*)0x7fff001fee32 = t508;
    *(uint8_t*)0x7fff001fee31 = t509;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14293bacc: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x40bb7b53ca9f38b0;

    // 0x14293badf: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7713e326fca3882c;

    // 0x14293bae5: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2884;

    // 0x14293baf1: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x14293bb02: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7713e326fca3882b;

    // 0x14293bb1c: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v2949;

    // 0x14293bb5f: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3019;

    // 0x14293bba9: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = t531;
    *(uint8_t*)0x7fff001fece6 = t532;
    *(uint8_t*)0x7fff001fece5 = t533;
    *(uint8_t*)0x7fff001fece4 = t534;
    *(uint8_t*)0x7fff001fece3 = t535;
    *(uint8_t*)0x7fff001fece2 = t536;
    *(uint8_t*)0x7fff001fece1 = t537;
    *(uint64_t*)0x7fff001fece0 = v2897;

    // 0x14293bbd5: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t538;
    *(uint8_t*)0x7fff001fee26 = t539;
    *(uint8_t*)0x7fff001fee25 = t540;
    *(uint8_t*)0x7fff001fee24 = t541;
    *(uint8_t*)0x7fff001fee23 = t542;
    *(uint8_t*)0x7fff001fee22 = t543;
    *(uint8_t*)0x7fff001fee21 = t544;
    *(uint64_t*)0x7fff001fee20 = v3162;

    // 0x14293bbe3: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t545;
    *(uint8_t*)0x7fff001fecf6 = t546;
    *(uint8_t*)0x7fff001fecf5 = t547;
    *(uint8_t*)0x7fff001fecf4 = t548;
    *(uint8_t*)0x7fff001fecf3 = t549;
    *(uint8_t*)0x7fff001fecf2 = t550;
    *(uint8_t*)0x7fff001fecf1 = t551;
    *(uint64_t*)0x7fff001fecf0 = v3107;

    // 0x14293bc1c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t552;
    *(uint8_t*)0x7fff001fee16 = t553;
    *(uint8_t*)0x7fff001fee15 = t554;
    *(uint8_t*)0x7fff001fee14 = t555;
    *(uint8_t*)0x7fff001fee13 = t556;
    *(uint8_t*)0x7fff001fee12 = t557;
    *(uint8_t*)0x7fff001fee11 = t558;
    *(uint64_t*)0x7fff001fee10 = v3251;

    // 0x14293bc37: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = t559;
    *(uint8_t*)0x7fff001fedde = t560;
    *(uint8_t*)0x7fff001feddd = t561;
    *(uint8_t*)0x7fff001feddc = t562;
    *(uint8_t*)0x7fff001feddb = t563;
    *(uint8_t*)0x7fff001fedda = t564;
    *(uint8_t*)0x7fff001fedd9 = t565;
    *(uint64_t*)0x7fff001fedd8 = v3289;

    // 0x14293bcb1: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3307;

    // 0x14293bcdd: mov qword ptr [rbp - 0x138], r11
    *(uint64_t*)0x7fff001fecf8 = v3407;

    // 0x14293bd4e: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v3632;

    // 0x14293bd59: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3650;

    // 0x14293bd69: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v3665;

    // 0x14293bd8d: movzx eax, dil
    *(bytes<0>*)<sym> = t566;
    *(bytes<0>*)<sym> = t567;

    // 0x14293bd94: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t568;
    *(uint8_t*)0x7fff001fed06 = t569;
    *(uint8_t*)0x7fff001fed05 = t570;
    *(uint8_t*)0x7fff001fed04 = t571;
    *(uint8_t*)0x7fff001fed03 = t572;
    *(uint8_t*)0x7fff001fed02 = t573;
    *(uint8_t*)0x7fff001fed01 = t574;
    *(uint64_t*)0x7fff001fed00 = v3732;

    // 0x14293bde3: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3809;

    // 0x14293be11: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3869;

    // 0x14293be3f: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3929;

    // 0x14293be6d: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3989;

    // 0x14293be9b: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x87;
    *(uint8_t*)0x7fff001fed1e = 0x40;
    *(uint8_t*)0x7fff001fed1d = 0x90;
    *(uint8_t*)0x7fff001fed1c = 0xc4;
    *(uint8_t*)0x7fff001fed1b = 0x8;
    *(uint8_t*)0x7fff001fed1a = 0x92;
    *(uint8_t*)0x7fff001fed19 = 0x1f;
    *(uint64_t*)0x7fff001fed18 = v4049;

    // 0x14293becc: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v4109;

    // 0x14293befd: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4169;

    // 0x14293bf2b: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0d = 0xda;
    *(uint8_t*)0x7fff001fed0c = 0xf2;
    *(uint8_t*)0x7fff001fed0b = 0x82;
    *(uint8_t*)0x7fff001fed0a = 0x74;
    *(uint8_t*)0x7fff001fed09 = 0x70;
    *(uint64_t*)0x7fff001fed08 = v4227;

    // 0x14293c027: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = t575;
    *(uint8_t*)0x7fff001fed16 = t576;
    *(uint8_t*)0x7fff001fed15 = t577;
    *(uint8_t*)0x7fff001fed14 = t578;
    *(uint8_t*)0x7fff001fed13 = t579;
    *(uint8_t*)0x7fff001fed12 = t580;
    *(uint8_t*)0x7fff001fed11 = t581;
    *(uint64_t*)0x7fff001fed10 = v4503;

    // 0x14293c06d: cmp r9, rax
    *(bytes<0>*)<sym> = t582;

    // 0x14293c078: and eax, edi
    *(bytes<0>*)<sym> = t583;

    // 0x14293c08b: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe46dba654b979bd1;

    // 0x14293c09e: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe46dba654b979bd2;

    // 0x14293c0a1: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v2807;

    // 0x14293c166: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4864;

    // 0x14293c16d: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t584;
    *(uint8_t*)0x7fff001fedae = t585;
    *(uint8_t*)0x7fff001fedad = t586;
    *(uint8_t*)0x7fff001fedac = t587;
    *(uint8_t*)0x7fff001fedab = t588;
    *(uint8_t*)0x7fff001fedaa = t589;
    *(uint8_t*)0x7fff001feda9 = t590;
    *(uint64_t*)0x7fff001feda8 = v4616;

    // 0x14293c17a: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = t591;
    *(uint8_t*)0x7fff001fed46 = t592;
    *(uint8_t*)0x7fff001fed45 = t593;
    *(uint8_t*)0x7fff001fed44 = t594;
    *(uint8_t*)0x7fff001fed43 = t595;
    *(uint8_t*)0x7fff001fed42 = t596;
    *(uint8_t*)0x7fff001fed41 = t597;
    *(uint64_t*)0x7fff001fed40 = v4890;

    // 0x14293c19c: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v4931;

    // 0x14293c1b7: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v4710;

    // 0x14293c1da: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v5004;

    // 0x14293c1e3: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t598;
    *(uint8_t*)0x7fff001fedc6 = t599;
    *(uint8_t*)0x7fff001fedc5 = t600;
    *(uint8_t*)0x7fff001fedc4 = t601;
    *(uint8_t*)0x7fff001fedc3 = t602;
    *(uint8_t*)0x7fff001fedc2 = t603;
    *(uint8_t*)0x7fff001fedc1 = t604;
    *(uint64_t*)0x7fff001fedc0 = v5017;

    // 0x14293c1ef: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t605;
    *(uint8_t*)0x7fff001fee1e = t606;
    *(uint8_t*)0x7fff001fee1d = t607;
    *(uint8_t*)0x7fff001fee1c = t608;
    *(uint8_t*)0x7fff001fee1b = t609;
    *(uint8_t*)0x7fff001fee1a = t610;
    *(uint8_t*)0x7fff001fee19 = t611;
    *(uint64_t*)0x7fff001fee18 = v5030;

    // 0x14293c1fb: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v5043;

    // 0x14293c20a: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v5056;

    // 0x14293c219: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t612;
    *(uint8_t*)0x7fff001fed76 = t613;
    *(uint8_t*)0x7fff001fed75 = t614;
    *(uint8_t*)0x7fff001fed74 = t615;
    *(uint8_t*)0x7fff001fed73 = t616;
    *(uint8_t*)0x7fff001fed72 = t617;
    *(uint8_t*)0x7fff001fed71 = t618;
    *(uint64_t*)0x7fff001fed70 = v5069;

    // 0x14293c228: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t619;
    *(uint8_t*)0x7fff001fed6e = t620;
    *(uint8_t*)0x7fff001fed6d = t621;
    *(uint8_t*)0x7fff001fed6c = t622;
    *(uint8_t*)0x7fff001fed6b = t623;
    *(uint8_t*)0x7fff001fed6a = t624;
    *(uint8_t*)0x7fff001fed69 = t625;
    *(uint64_t*)0x7fff001fed68 = v5082;

    // 0x14293c237: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t626;
    *(uint8_t*)0x7fff001fed86 = t627;
    *(uint8_t*)0x7fff001fed85 = t628;
    *(uint8_t*)0x7fff001fed84 = t629;
    *(uint8_t*)0x7fff001fed83 = t630;
    *(uint8_t*)0x7fff001fed82 = t631;
    *(uint8_t*)0x7fff001fed81 = t632;
    *(uint64_t*)0x7fff001fed80 = v5095;

    // 0x14293c246: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t633;
    *(uint8_t*)0x7fff001fed4e = t634;
    *(uint8_t*)0x7fff001fed4d = t635;
    *(uint8_t*)0x7fff001fed4c = t636;
    *(uint8_t*)0x7fff001fed4b = t637;
    *(uint8_t*)0x7fff001fed4a = t638;
    *(uint8_t*)0x7fff001fed49 = t639;
    *(uint64_t*)0x7fff001fed48 = v5108;

    // 0x14293c255: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t640;
    *(uint8_t*)0x7fff001fed3e = t641;
    *(uint8_t*)0x7fff001fed3d = t642;
    *(uint8_t*)0x7fff001fed3c = t643;
    *(uint8_t*)0x7fff001fed3b = t644;
    *(uint8_t*)0x7fff001fed3a = t645;
    *(uint8_t*)0x7fff001fed39 = t646;
    *(uint64_t*)0x7fff001fed38 = v5121;

    // 0x14293c26e: mov qword ptr [rcx + rsi], rbx
    *(uint64_t*)0x7fff001fecd8 = v5138;

    // 0x14293c28f: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5185;

    // 0x14293c30d: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v5342;

    // 0x14293c330: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5377;

    // 0x14293c346: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5394;

    // 0x14293c35c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5411;

    // 0x14293c372: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5428;

    // 0x14293c38b: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5445;

    // 0x14293c3a4: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5462;

    // 0x14293c3bd: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5479;

    // 0x14293c3f0: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v5534;

    // 0x14293c4b8: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t647;
    *(uint8_t*)0x7fff001fee26 = t648;
    *(uint8_t*)0x7fff001fee25 = t649;
    *(uint8_t*)0x7fff001fee24 = t650;
    *(uint8_t*)0x7fff001fee23 = t651;
    *(uint8_t*)0x7fff001fee22 = t652;
    *(uint8_t*)0x7fff001fee21 = t653;
    *(uint64_t*)0x7fff001fee20 = v5778;

    // 0x14293c4d5: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t654;
    *(uint8_t*)0x7fff001fee0e = t655;
    *(uint8_t*)0x7fff001fee0d = t656;
    *(uint8_t*)0x7fff001fee0c = t657;
    *(uint8_t*)0x7fff001fee0b = t658;
    *(uint8_t*)0x7fff001fee0a = t659;
    *(uint8_t*)0x7fff001fee09 = t660;
    *(uint64_t*)0x7fff001fee08 = v5815;

    // 0x14293c4eb: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t661;
    *(uint8_t*)0x7fff001fedc6 = t662;
    *(uint8_t*)0x7fff001fedc5 = t663;
    *(uint8_t*)0x7fff001fedc4 = t664;
    *(uint8_t*)0x7fff001fedc3 = t665;
    *(uint8_t*)0x7fff001fedc2 = t666;
    *(uint8_t*)0x7fff001fedc1 = t667;
    *(uint64_t*)0x7fff001fedc0 = v5850;

    // 0x14293c501: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t668;
    *(uint8_t*)0x7fff001fee1e = t669;
    *(uint8_t*)0x7fff001fee1d = t670;
    *(uint8_t*)0x7fff001fee1c = t671;
    *(uint8_t*)0x7fff001fee1b = t672;
    *(uint8_t*)0x7fff001fee1a = t673;
    *(uint8_t*)0x7fff001fee19 = t674;
    *(uint64_t*)0x7fff001fee18 = v5885;

    // 0x14293c50c: mov eax, ebx
    *(bytes<0>*)<sym> = t675;

    // 0x14293c574: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t676;
    *(uint8_t*)0x7fff001fee46 = t677;
    *(uint8_t*)0x7fff001fee45 = t678;
    *(uint8_t*)0x7fff001fee44 = t679;
    *(uint8_t*)0x7fff001fee43 = t680;
    *(uint8_t*)0x7fff001fee42 = t681;
    *(uint8_t*)0x7fff001fee41 = t682;
    *(uint64_t*)0x7fff001fee40 = v5993;

    // 0x14293c57c: mov qword ptr [r12 + 0x48], r10
    *(uint8_t*)0x7fff001fee8f = t683;
    *(uint8_t*)0x7fff001fee8e = t684;
    *(uint8_t*)0x7fff001fee8d = t685;
    *(uint8_t*)0x7fff001fee8c = t686;
    *(uint8_t*)0x7fff001fee8b = t687;
    *(uint8_t*)0x7fff001fee8a = t688;
    *(uint8_t*)0x7fff001fee89 = t689;
    *(uint64_t*)0x7fff001fee88 = v6006;

    // 0x14293c585: mov qword ptr [r12 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t690;
    *(uint8_t*)0x7fff001fee96 = t691;
    *(uint8_t*)0x7fff001fee95 = t692;
    *(uint8_t*)0x7fff001fee94 = t693;
    *(uint8_t*)0x7fff001fee93 = t694;
    *(uint8_t*)0x7fff001fee92 = t695;
    *(uint8_t*)0x7fff001fee91 = t696;
    *(uint64_t*)0x7fff001fee90 = v6019;

    // 0x14293c58e: mov qword ptr [r12 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t697;
    *(uint8_t*)0x7fff001feece = t698;
    *(uint8_t*)0x7fff001feecd = t699;
    *(uint8_t*)0x7fff001feecc = t700;
    *(uint8_t*)0x7fff001feecb = t701;
    *(uint8_t*)0x7fff001feeca = t702;
    *(uint8_t*)0x7fff001feec9 = t703;
    *(uint64_t*)0x7fff001feec8 = v6032;

    // 0x14293c596: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t704;
    *(uint8_t*)0x7fff001fef36 = t705;
    *(uint8_t*)0x7fff001fef35 = t706;
    *(uint8_t*)0x7fff001fef34 = t707;
    *(uint8_t*)0x7fff001fef33 = t708;
    *(uint8_t*)0x7fff001fef32 = t709;
    *(uint8_t*)0x7fff001fef31 = t710;
    *(uint64_t*)0x7fff001fef30 = v5923;

    // 0x14293c59e: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t711;
    *(uint8_t*)0x7fff001fef3e = t712;
    *(uint8_t*)0x7fff001fef3d = t713;
    *(uint8_t*)0x7fff001fef3c = t714;
    *(uint8_t*)0x7fff001fef3b = t715;
    *(uint8_t*)0x7fff001fef3a = t716;
    *(uint8_t*)0x7fff001fef39 = t717;
    *(uint64_t*)0x7fff001fef38 = v5947;

    // 0x14293c5d1: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t718;
    *(uint8_t*)0x7fff001fef46 = t719;
    *(uint8_t*)0x7fff001fef45 = t720;
    *(uint8_t*)0x7fff001fef44 = t721;
    *(uint8_t*)0x7fff001fef43 = t722;
    *(uint8_t*)0x7fff001fef42 = t723;
    *(uint8_t*)0x7fff001fef41 = t724;
    *(uint64_t*)0x7fff001fef40 = v6114;

    // 0x14293c5e7: mov qword ptr [r12 + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t725;
    *(uint8_t*)0x7fff001fef66 = t726;
    *(uint8_t*)0x7fff001fef65 = t727;
    *(uint8_t*)0x7fff001fef64 = t728;
    *(uint8_t*)0x7fff001fef63 = t729;
    *(uint8_t*)0x7fff001fef62 = t730;
    *(uint8_t*)0x7fff001fef61 = t731;
    *(uint64_t*)0x7fff001fef60 = v6147;

    // 0x14293c604: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t732;
    *(uint8_t*)0x7fff001fef96 = t733;
    *(uint8_t*)0x7fff001fef95 = t734;
    *(uint8_t*)0x7fff001fef94 = t735;
    *(uint8_t*)0x7fff001fef93 = t736;
    *(uint8_t*)0x7fff001fef92 = t737;
    *(uint8_t*)0x7fff001fef91 = t738;
    *(uint64_t*)0x7fff001fef90 = v6182;

    // 0x14293c621: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t739;
    *(uint8_t*)0x7fff001fef9e = t740;
    *(uint8_t*)0x7fff001fef9d = t741;
    *(uint8_t*)0x7fff001fef9c = t742;
    *(uint8_t*)0x7fff001fef9b = t743;
    *(uint8_t*)0x7fff001fef9a = t744;
    *(uint8_t*)0x7fff001fef99 = t745;
    *(uint64_t*)0x7fff001fef98 = v6217;

    // 0x14293c630: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t746;
    *(uint8_t*)0x7fff001fefb6 = t747;
    *(uint8_t*)0x7fff001fefb5 = t748;
    *(uint8_t*)0x7fff001fefb4 = t749;
    *(uint8_t*)0x7fff001fefb3 = t750;
    *(uint8_t*)0x7fff001fefb2 = t751;
    *(uint8_t*)0x7fff001fefb1 = t752;
    *(uint64_t*)0x7fff001fefb0 = v6236;

    // 0x14293c6b6: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6376;

    // 0x14293c71a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t753;
    *(uint8_t*)0x7fff001fefe6 = t754;
    *(uint8_t*)0x7fff001fefe5 = t755;
    *(uint8_t*)0x7fff001fefe4 = t756;
    *(uint8_t*)0x7fff001fefe3 = t757;
    *(uint8_t*)0x7fff001fefe2 = t758;
    *(uint8_t*)0x7fff001fefe1 = t759;
    *(uint64_t*)0x7fff001fefe0 = v6478;

    // 0x14293c73a: mov qword ptr [r12 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v6519;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v6677;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t760;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed37 = v2075;
    *(uint8_t*)0x7fff001fed36 = v2076;
    *(uint8_t*)0x7fff001fed35 = v2077;
    *(uint8_t*)0x7fff001fed34 = v2078;
    *(uint8_t*)0x7fff001fed33 = v2079;
    *(uint8_t*)0x7fff001fed32 = v2080;
    *(uint8_t*)0x7fff001fed31 = v2081;
    *(uint8_t*)0x7fff001fed2f = v5996;
    *(uint8_t*)0x7fff001fed2e = v5997;
    *(uint8_t*)0x7fff001fed2d = v5998;
    *(uint8_t*)0x7fff001fed2c = v5999;
    *(uint8_t*)0x7fff001fed2b = v6000;
    *(uint8_t*)0x7fff001fed2a = v6001;
    *(uint8_t*)0x7fff001fed29 = v6002;
    *(uint128_t*)0x7fff001fed28 = v6710;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint128_t*)0x7fff001fed38 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint128_t*)0x7fff001fed48 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t761;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed67 = v2143;
    *(uint8_t*)0x7fff001fed66 = v2144;
    *(uint8_t*)0x7fff001fed65 = v2145;
    *(uint8_t*)0x7fff001fed64 = v2146;
    *(uint8_t*)0x7fff001fed63 = v2147;
    *(uint8_t*)0x7fff001fed62 = v2148;
    *(uint8_t*)0x7fff001fed61 = v2149;
    *(uint8_t*)0x7fff001fed5f = v2124;
    *(uint8_t*)0x7fff001fed5e = v2125;
    *(uint8_t*)0x7fff001fed5d = v2126;
    *(uint8_t*)0x7fff001fed5c = v2127;
    *(uint8_t*)0x7fff001fed5b = v2128;
    *(uint8_t*)0x7fff001fed5a = v2129;
    *(uint8_t*)0x7fff001fed59 = v2130;
    *(uint128_t*)0x7fff001fed58 = v6825;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t762;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed77 = v6009;
    *(uint8_t*)0x7fff001fed76 = v6010;
    *(uint8_t*)0x7fff001fed75 = v6011;
    *(uint8_t*)0x7fff001fed74 = v6012;
    *(uint8_t*)0x7fff001fed73 = v6013;
    *(uint8_t*)0x7fff001fed72 = v6014;
    *(uint8_t*)0x7fff001fed71 = v6015;
    *(uint8_t*)0x7fff001fed6f = v2135;
    *(uint8_t*)0x7fff001fed6e = v2136;
    *(uint8_t*)0x7fff001fed6d = v2137;
    *(uint8_t*)0x7fff001fed6c = v2138;
    *(uint8_t*)0x7fff001fed6b = v2139;
    *(uint8_t*)0x7fff001fed6a = v2140;
    *(uint8_t*)0x7fff001fed69 = v2141;
    *(uint128_t*)0x7fff001fed68 = v6864;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t763;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed87 = v2184;
    *(uint8_t*)0x7fff001fed86 = v2185;
    *(uint8_t*)0x7fff001fed85 = v2186;
    *(uint8_t*)0x7fff001fed84 = v2187;
    *(uint8_t*)0x7fff001fed83 = v2188;
    *(uint8_t*)0x7fff001fed82 = v2189;
    *(uint8_t*)0x7fff001fed81 = v2190;
    *(uint8_t*)0x7fff001fed7f = v6022;
    *(uint8_t*)0x7fff001fed7e = v6023;
    *(uint8_t*)0x7fff001fed7d = v6024;
    *(uint8_t*)0x7fff001fed7c = v6025;
    *(uint8_t*)0x7fff001fed7b = v6026;
    *(uint8_t*)0x7fff001fed7a = v6027;
    *(uint8_t*)0x7fff001fed79 = v6028;
    *(uint128_t*)0x7fff001fed78 = v6903;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint128_t*)0x7fff001fed88 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint128_t*)0x7fff001fed98 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t764;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedb7 = v6035;
    *(uint8_t*)0x7fff001fedb6 = v6036;
    *(uint8_t*)0x7fff001fedb5 = v6037;
    *(uint8_t*)0x7fff001fedb4 = v6038;
    *(uint8_t*)0x7fff001fedb3 = v6039;
    *(uint8_t*)0x7fff001fedb2 = v6040;
    *(uint8_t*)0x7fff001fedb1 = v6041;
    *(uint8_t*)0x7fff001fedaf = v2214;
    *(uint8_t*)0x7fff001fedae = v2215;
    *(uint8_t*)0x7fff001fedad = v2216;
    *(uint8_t*)0x7fff001fedac = v2217;
    *(uint8_t*)0x7fff001fedab = v2218;
    *(uint8_t*)0x7fff001fedaa = v2219;
    *(uint8_t*)0x7fff001feda9 = v2220;
    *(uint128_t*)0x7fff001feda8 = v7018;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint128_t*)0x7fff001fedb8 = 0x2;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint128_t*)0x7fff001fedc8 = 0x7fff001ff0000000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint128_t*)0x7fff001fedd8 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint128_t*)0x7fff001fede8 = 0x140003dc3;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint128_t*)0x7fff001fedf8 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t765;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee17 = v2450;
    *(uint8_t*)0x7fff001fee16 = v2451;
    *(uint8_t*)0x7fff001fee15 = v2452;
    *(uint8_t*)0x7fff001fee14 = v2453;
    *(uint8_t*)0x7fff001fee13 = v2454;
    *(uint8_t*)0x7fff001fee12 = v2455;
    *(uint8_t*)0x7fff001fee11 = v2456;
    *(uint8_t*)0x7fff001fee0f = v2431;
    *(uint8_t*)0x7fff001fee0e = v2432;
    *(uint8_t*)0x7fff001fee0d = v2433;
    *(uint8_t*)0x7fff001fee0c = v2434;
    *(uint8_t*)0x7fff001fee0b = v2435;
    *(uint8_t*)0x7fff001fee0a = v2436;
    *(uint8_t*)0x7fff001fee09 = v2437;
    *(uint128_t*)0x7fff001fee08 = v7247;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t766;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee27 = v6057;
    *(uint8_t*)0x7fff001fee26 = v6058;
    *(uint8_t*)0x7fff001fee25 = v6059;
    *(uint8_t*)0x7fff001fee24 = v6060;
    *(uint8_t*)0x7fff001fee23 = v6061;
    *(uint8_t*)0x7fff001fee22 = v6062;
    *(uint8_t*)0x7fff001fee21 = v6063;
    *(uint8_t*)0x7fff001fee1f = v6046;
    *(uint8_t*)0x7fff001fee1e = v6047;
    *(uint8_t*)0x7fff001fee1d = v6048;
    *(uint8_t*)0x7fff001fee1c = v6049;
    *(uint8_t*)0x7fff001fee1b = v6050;
    *(uint8_t*)0x7fff001fee1a = v6051;
    *(uint8_t*)0x7fff001fee19 = v6052;
    *(uint128_t*)0x7fff001fee18 = v7286;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t767;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee37 = v2494;
    *(uint8_t*)0x7fff001fee36 = v2495;
    *(uint8_t*)0x7fff001fee35 = v2496;
    *(uint8_t*)0x7fff001fee34 = v2497;
    *(uint8_t*)0x7fff001fee33 = v2498;
    *(uint8_t*)0x7fff001fee32 = v2499;
    *(uint8_t*)0x7fff001fee31 = v2500;
    *(uint8_t*)0x7fff001fee2f = v6123;
    *(uint8_t*)0x7fff001fee2e = v6124;
    *(uint8_t*)0x7fff001fee2d = v6125;
    *(uint8_t*)0x7fff001fee2c = v6126;
    *(uint8_t*)0x7fff001fee2b = v6127;
    *(uint8_t*)0x7fff001fee2a = v6128;
    *(uint8_t*)0x7fff001fee29 = v6129;
    *(uint128_t*)0x7fff001fee28 = v7325;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint128_t*)0x7fff001fee38 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t768;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee57 = v2535;
    *(uint8_t*)0x7fff001fee56 = v2536;
    *(uint8_t*)0x7fff001fee55 = v2537;
    *(uint8_t*)0x7fff001fee54 = v2538;
    *(uint8_t*)0x7fff001fee53 = v2539;
    *(uint8_t*)0x7fff001fee52 = v2540;
    *(uint8_t*)0x7fff001fee51 = v2541;
    *(uint8_t*)0x7fff001fee4f = v6156;
    *(uint8_t*)0x7fff001fee4e = v6157;
    *(uint8_t*)0x7fff001fee4d = v6158;
    *(uint8_t*)0x7fff001fee4c = v6159;
    *(uint8_t*)0x7fff001fee4b = v6160;
    *(uint8_t*)0x7fff001fee4a = v6161;
    *(uint8_t*)0x7fff001fee49 = v6162;
    *(uint128_t*)0x7fff001fee48 = v7402;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t769;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee87 = v6226;
    *(uint8_t*)0x7fff001fee86 = v6227;
    *(uint8_t*)0x7fff001fee85 = v6228;
    *(uint8_t*)0x7fff001fee84 = v6229;
    *(uint8_t*)0x7fff001fee83 = v6230;
    *(uint8_t*)0x7fff001fee82 = v6231;
    *(uint8_t*)0x7fff001fee81 = v6232;
    *(uint8_t*)0x7fff001fee80 = v6233;
    *(uint8_t*)0x7fff001fee7f = v6191;
    *(uint8_t*)0x7fff001fee7e = v6192;
    *(uint8_t*)0x7fff001fee7d = v6193;
    *(uint8_t*)0x7fff001fee7c = v6194;
    *(uint8_t*)0x7fff001fee7b = v6195;
    *(uint8_t*)0x7fff001fee7a = v6196;
    *(uint8_t*)0x7fff001fee79 = v6197;
    *(uint128_t*)0x7fff001fee78 = v7517;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t770;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feea7 = v2644;
    *(uint8_t*)0x7fff001feea6 = v2645;
    *(uint8_t*)0x7fff001feea5 = v2646;
    *(uint8_t*)0x7fff001feea4 = v2647;
    *(uint8_t*)0x7fff001feea3 = v2648;
    *(uint8_t*)0x7fff001feea2 = v2649;
    *(uint8_t*)0x7fff001feea1 = v2650;
    *(uint8_t*)0x7fff001feea0 = v2651;
    *(uint8_t*)0x7fff001fee9f = v6239;
    *(uint8_t*)0x7fff001fee9e = v6240;
    *(uint8_t*)0x7fff001fee9d = v6241;
    *(uint8_t*)0x7fff001fee9c = v6242;
    *(uint8_t*)0x7fff001fee9b = v6243;
    *(uint8_t*)0x7fff001fee9a = v6244;
    *(uint8_t*)0x7fff001fee99 = v6245;
    *(uint128_t*)0x7fff001fee98 = v7594;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0xfffffffffffffee80000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142313f2d: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fed2f = t771;
    *(uint8_t*)0x7fff001fed2e = t772;
    *(uint8_t*)0x7fff001fed2d = t773;
    *(uint8_t*)0x7fff001fed2c = t774;
    *(uint8_t*)0x7fff001fed2b = t775;
    *(uint8_t*)0x7fff001fed2a = t776;
    *(uint8_t*)0x7fff001fed29 = t777;
    *(uint64_t*)0x7fff001fed28 = v7732;

    // 0x142313f3e: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001feec7 = t778;
    *(uint8_t*)0x7fff001feec6 = t779;
    *(uint8_t*)0x7fff001feec5 = t780;
    *(uint8_t*)0x7fff001feec4 = t781;
    *(uint8_t*)0x7fff001feec3 = t782;
    *(uint8_t*)0x7fff001feec2 = t783;
    *(uint8_t*)0x7fff001feec1 = t784;
    *(uint64_t*)0x7fff001feec0 = v7753;

    // 0x14271b276: push rbp
    *(uint8_t*)0x7fff001fed17 = t785;
    *(uint8_t*)0x7fff001fed16 = t786;
    *(uint8_t*)0x7fff001fed15 = t787;
    *(uint8_t*)0x7fff001fed14 = t788;
    *(uint8_t*)0x7fff001fed13 = t789;
    *(uint8_t*)0x7fff001fed12 = t790;
    *(uint8_t*)0x7fff001fed11 = t791;
    *(uint64_t*)0x7fff001fed10 = v6673;

    // 0x14271b285: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fecef = t792;
    *(uint8_t*)0x7fff001fecee = t793;
    *(uint8_t*)0x7fff001feced = t794;
    *(uint8_t*)0x7fff001fecec = t795;
    *(uint8_t*)0x7fff001feceb = t796;
    *(uint8_t*)0x7fff001fecea = t797;
    *(uint8_t*)0x7fff001fece9 = t798;
    *(uint64_t*)0x7fff001fece8 = v7814;

    // 0x14271b28e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fec6f = t799;
    *(uint8_t*)0x7fff001fec6e = t800;
    *(uint8_t*)0x7fff001fec6d = t801;
    *(uint8_t*)0x7fff001fec6c = t802;
    *(uint8_t*)0x7fff001fec6b = t803;
    *(uint8_t*)0x7fff001fec6a = t804;
    *(uint8_t*)0x7fff001fec69 = t805;
    *(uint64_t*)0x7fff001fec68 = v7827;

    // 0x14271b2c4: cmp r12, rax
    *(bytes<0>*)<sym> = t806;

    // 0x14271b2c7: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fed0e = t807;
    *(uint8_t*)0x7fff001fed0e = t807;

    // 0x14271b2d7: cmp r12, rax
    *(bytes<0>*)<sym> = t808;

    // 0x14271b304: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fecc7 = t809;
    *(uint8_t*)0x7fff001fecc6 = t810;
    *(uint8_t*)0x7fff001fecc5 = t811;
    *(uint8_t*)0x7fff001fecc4 = t812;
    *(uint8_t*)0x7fff001fecc3 = t813;
    *(uint8_t*)0x7fff001fecc2 = t814;
    *(uint8_t*)0x7fff001fecc1 = t815;
    *(uint64_t*)0x7fff001fecc0 = v7924;

    // 0x14271b315: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xed;
    *(uint64_t*)0x7fff001fecd0 = v7844;

    // 0x14271b320: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fec8f = t816;
    *(uint8_t*)0x7fff001fec8e = t817;
    *(uint8_t*)0x7fff001fec8d = t818;
    *(uint8_t*)0x7fff001fec8c = t819;
    *(uint8_t*)0x7fff001fec8b = t820;
    *(uint8_t*)0x7fff001fec8a = t821;
    *(uint8_t*)0x7fff001fec89 = t822;
    *(uint64_t*)0x7fff001fec88 = v7970;

    // 0x14271b32e: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x3d;
    *(uint64_t*)0x7fff001fecd8 = v7983;

    // 0x14271b339: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001fec87 = t823;
    *(uint8_t*)0x7fff001fec86 = t824;
    *(uint8_t*)0x7fff001fec85 = t825;
    *(uint8_t*)0x7fff001fec84 = t826;
    *(uint8_t*)0x7fff001fec83 = t827;
    *(uint8_t*)0x7fff001fec82 = t828;
    *(uint8_t*)0x7fff001fec81 = t829;
    *(uint64_t*)0x7fff001fec80 = v7996;

    // 0x14271b355: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fed07 = t830;
    *(uint8_t*)0x7fff001fed06 = t831;
    *(uint8_t*)0x7fff001fed05 = t832;
    *(uint8_t*)0x7fff001fed04 = t833;
    *(uint8_t*)0x7fff001fed03 = t834;
    *(uint8_t*)0x7fff001fed02 = t835;
    *(uint8_t*)0x7fff001fed01 = t836;
    *(uint64_t*)0x7fff001fed00 = v8013;

    // 0x14271b360: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fece7 = t837;
    *(uint8_t*)0x7fff001fece6 = t838;
    *(uint8_t*)0x7fff001fece5 = t839;
    *(uint8_t*)0x7fff001fece4 = t840;
    *(uint8_t*)0x7fff001fece3 = t841;
    *(uint8_t*)0x7fff001fece2 = t842;
    *(uint8_t*)0x7fff001fece1 = t843;
    *(uint64_t*)0x7fff001fece0 = v8026;

    // 0x14271b372: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v8041;

    // 0x14271b380: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v8054;

    // 0x14271b38e: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fecf7 = t844;
    *(uint8_t*)0x7fff001fecf6 = t845;
    *(uint8_t*)0x7fff001fecf5 = t846;
    *(uint8_t*)0x7fff001fecf4 = t847;
    *(uint8_t*)0x7fff001fecf3 = t848;
    *(uint8_t*)0x7fff001fecf2 = t849;
    *(uint8_t*)0x7fff001fecf1 = t850;
    *(uint64_t*)0x7fff001fecf0 = v8067;

    // 0x14271b39c: mov qword ptr [r14 + r9], rbx
    *(uint8_t*)0x7fff001fefff = t851;
    *(uint8_t*)0x7fff001feffe = t852;
    *(uint8_t*)0x7fff001feffd = t853;
    *(uint8_t*)0x7fff001feffc = t854;
    *(uint8_t*)0x7fff001feffb = t855;
    *(uint8_t*)0x7fff001feffa = t856;
    *(uint8_t*)0x7fff001feff9 = t857;
    *(uint64_t*)0x7fff001feff8 = v8011;

    // 0x14271b3d4: mov qword ptr [rbx + r9], rcx
    *(uint8_t*)0x7fff001feff7 = t809;
    *(uint8_t*)0x7fff001feff6 = t810;
    *(uint8_t*)0x7fff001feff5 = t811;
    *(uint8_t*)0x7fff001feff4 = t812;
    *(uint8_t*)0x7fff001feff3 = t813;
    *(uint8_t*)0x7fff001feff2 = t814;
    *(uint8_t*)0x7fff001feff1 = t815;
    *(uint64_t*)0x7fff001feff0 = v7924;

    // 0x14271b40c: mov qword ptr [rbx + r9], rsi
    *(uint8_t*)0x7fff001fefef = t858;
    *(uint8_t*)0x7fff001fefee = t859;
    *(uint8_t*)0x7fff001fefed = t860;
    *(uint8_t*)0x7fff001fefec = t861;
    *(uint8_t*)0x7fff001fefeb = t862;
    *(uint8_t*)0x7fff001fefea = t863;
    *(uint8_t*)0x7fff001fefe9 = t864;
    *(uint64_t*)0x7fff001fefe8 = v8009;

    // 0x14271b444: mov qword ptr [r9 + rsi], rdx
    *(uint8_t*)0x7fff001fefe7 = t865;
    *(uint8_t*)0x7fff001fefe6 = t866;
    *(uint8_t*)0x7fff001fefe5 = t867;
    *(uint8_t*)0x7fff001fefe4 = t868;
    *(uint8_t*)0x7fff001fefe3 = t869;
    *(uint8_t*)0x7fff001fefe2 = t870;
    *(uint8_t*)0x7fff001fefe1 = t871;
    *(uint64_t*)0x7fff001fefe0 = v7840;

    // 0x14271b47c: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001fefdf = t816;
    *(uint8_t*)0x7fff001fefde = t817;
    *(uint8_t*)0x7fff001fefdd = t818;
    *(uint8_t*)0x7fff001fefdc = t819;
    *(uint8_t*)0x7fff001fefdb = t820;
    *(uint8_t*)0x7fff001fefda = t821;
    *(uint8_t*)0x7fff001fefd9 = t822;
    *(uint64_t*)0x7fff001fefd8 = v7970;

    // 0x14271b4b4: mov qword ptr [rsi + rdx], r8
    *(uint8_t*)0x7fff001fefd7 = t872;
    *(uint8_t*)0x7fff001fefd6 = t873;
    *(uint8_t*)0x7fff001fefd5 = t874;
    *(uint8_t*)0x7fff001fefd4 = t875;
    *(uint8_t*)0x7fff001fefd3 = t876;
    *(uint8_t*)0x7fff001fefd2 = t877;
    *(uint8_t*)0x7fff001fefd1 = t878;
    *(uint64_t*)0x7fff001fefd0 = v8039;

    // 0x14271b4f0: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001fefcf = t879;
    *(uint8_t*)0x7fff001fefce = t880;
    *(uint8_t*)0x7fff001fefcd = t881;
    *(uint8_t*)0x7fff001fefcc = t882;
    *(uint8_t*)0x7fff001fefcb = t883;
    *(uint8_t*)0x7fff001fefca = t884;
    *(uint8_t*)0x7fff001fefc9 = t885;
    *(uint64_t*)0x7fff001fefc8 = v8454;

    // 0x14271b52c: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001fefc7 = t886;
    *(uint8_t*)0x7fff001fefc6 = t887;
    *(uint8_t*)0x7fff001fefc5 = t888;
    *(uint8_t*)0x7fff001fefc4 = t889;
    *(uint8_t*)0x7fff001fefc3 = t890;
    *(uint8_t*)0x7fff001fefc2 = t891;
    *(uint8_t*)0x7fff001fefc1 = t892;
    *(uint64_t*)0x7fff001fefc0 = v8518;

    // 0x14271b57e: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fefbf = t893;
    *(uint8_t*)0x7fff001fefbe = t894;
    *(uint8_t*)0x7fff001fefbd = t895;
    *(uint8_t*)0x7fff001fefbc = t896;
    *(uint8_t*)0x7fff001fefbb = t897;
    *(uint8_t*)0x7fff001fefba = t898;
    *(uint8_t*)0x7fff001fefb9 = t899;
    *(uint64_t*)0x7fff001fefb8 = v8589;

    // 0x14271b5b4: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x140377d1f = t900;
    *(uint8_t*)0x140377d1e = t901;
    *(uint8_t*)0x140377d1d = t902;
    *(uint8_t*)0x140377d1c = t903;
    *(uint8_t*)0x140377d1b = t904;
    *(uint8_t*)0x140377d1a = t905;
    *(uint8_t*)0x140377d19 = t906;
    *(uint64_t*)0x140377d18 = v8570;

    // 0x14271b5ef: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001feca7 = t907;
    *(uint8_t*)0x7fff001feca6 = t908;
    *(uint8_t*)0x7fff001feca5 = t909;
    *(uint8_t*)0x7fff001feca4 = t910;
    *(uint8_t*)0x7fff001feca3 = t911;
    *(uint8_t*)0x7fff001feca2 = t912;
    *(uint8_t*)0x7fff001feca1 = t913;
    *(uint64_t*)0x7fff001feca0 = v8723;

    // 0x14271b602: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fec9f = t914;
    *(uint8_t*)0x7fff001fec9e = t915;
    *(uint8_t*)0x7fff001fec9d = t916;
    *(uint8_t*)0x7fff001fec9c = t917;
    *(uint8_t*)0x7fff001fec9b = t918;
    *(uint8_t*)0x7fff001fec9a = t919;
    *(uint8_t*)0x7fff001fec99 = t920;
    *(uint64_t*)0x7fff001fec98 = v8750;

    // 0x14271b60a: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fec97 = t921;
    *(uint8_t*)0x7fff001fec96 = t922;
    *(uint8_t*)0x7fff001fec95 = t923;
    *(uint8_t*)0x7fff001fec94 = t924;
    *(uint8_t*)0x7fff001fec93 = t925;
    *(uint8_t*)0x7fff001fec92 = t926;
    *(uint8_t*)0x7fff001fec91 = t927;
    *(uint64_t*)0x7fff001fec90 = v8769;

    // 0x14271b60e: movq xmm0, rsi
    *(bytes<0>*)<sym> = t928;

    // 0x14271b613: movq xmm1, rdx
    *(bytes<0>*)<sym> = t929;

    // 0x14271b618: punpcklqdq xmm0, xmm1
    *(bytes<0>*)<sym> = t930;

    // 0x14271b626: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = t921;
    *(uint8_t*)0x7fff001fef86 = t922;
    *(uint8_t*)0x7fff001fef85 = t923;
    *(uint8_t*)0x7fff001fef84 = t924;
    *(uint8_t*)0x7fff001fef83 = t925;
    *(uint8_t*)0x7fff001fef82 = t926;
    *(uint8_t*)0x7fff001fef81 = t927;
    *(uint8_t*)0x7fff001fef7f = t914;
    *(uint8_t*)0x7fff001fef7e = t915;
    *(uint8_t*)0x7fff001fef7d = t916;
    *(uint8_t*)0x7fff001fef7c = t917;
    *(uint8_t*)0x7fff001fef7b = t918;
    *(uint8_t*)0x7fff001fef7a = t919;
    *(uint8_t*)0x7fff001fef79 = t920;
    *(uint128_t*)0x7fff001fef78 = v8794;

    // 0x14271b65f: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = t921;
    *(uint8_t*)0x7fff001fef76 = t922;
    *(uint8_t*)0x7fff001fef75 = t923;
    *(uint8_t*)0x7fff001fef74 = t924;
    *(uint8_t*)0x7fff001fef73 = t925;
    *(uint8_t*)0x7fff001fef72 = t926;
    *(uint8_t*)0x7fff001fef71 = t927;
    *(uint8_t*)0x7fff001fef6f = t914;
    *(uint8_t*)0x7fff001fef6e = t915;
    *(uint8_t*)0x7fff001fef6d = t916;
    *(uint8_t*)0x7fff001fef6c = t917;
    *(uint8_t*)0x7fff001fef6b = t918;
    *(uint8_t*)0x7fff001fef6a = t919;
    *(uint8_t*)0x7fff001fef69 = t920;
    *(uint128_t*)0x7fff001fef68 = v8794;

    // 0x14271b698: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = t921;
    *(uint8_t*)0x7fff001fef66 = t922;
    *(uint8_t*)0x7fff001fef65 = t923;
    *(uint8_t*)0x7fff001fef64 = t924;
    *(uint8_t*)0x7fff001fef63 = t925;
    *(uint8_t*)0x7fff001fef62 = t926;
    *(uint8_t*)0x7fff001fef61 = t927;
    *(uint8_t*)0x7fff001fef5f = t914;
    *(uint8_t*)0x7fff001fef5e = t915;
    *(uint8_t*)0x7fff001fef5d = t916;
    *(uint8_t*)0x7fff001fef5c = t917;
    *(uint8_t*)0x7fff001fef5b = t918;
    *(uint8_t*)0x7fff001fef5a = t919;
    *(uint8_t*)0x7fff001fef59 = t920;
    *(uint128_t*)0x7fff001fef58 = v8794;

    // 0x14271b6b7: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fecb7 = t931;
    *(uint8_t*)0x7fff001fecb6 = t932;
    *(uint8_t*)0x7fff001fecb5 = t933;
    *(uint8_t*)0x7fff001fecb4 = t934;
    *(uint8_t*)0x7fff001fecb3 = t935;
    *(uint8_t*)0x7fff001fecb2 = t936;
    *(uint8_t*)0x7fff001fecb1 = t937;
    *(uint64_t*)0x7fff001fecb0 = v8969;

    // 0x14271b6c5: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xf0;
    *(uint64_t*)0x7fff001fecb8 = v7842;

    // 0x14271b6cf: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fecaf = t938;
    *(uint8_t*)0x7fff001fecae = t939;
    *(uint8_t*)0x7fff001fecad = t940;
    *(uint8_t*)0x7fff001fecac = t941;
    *(uint8_t*)0x7fff001fecab = t942;
    *(uint8_t*)0x7fff001fecaa = t943;
    *(uint8_t*)0x7fff001feca9 = t944;
    *(uint64_t*)0x7fff001feca8 = v9009;

    // 0x14271b6db: movdqu xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001fef57 = t921;
    *(uint8_t*)0x7fff001fef56 = t922;
    *(uint8_t*)0x7fff001fef55 = t923;
    *(uint8_t*)0x7fff001fef54 = t924;
    *(uint8_t*)0x7fff001fef53 = t925;
    *(uint8_t*)0x7fff001fef52 = t926;
    *(uint8_t*)0x7fff001fef51 = t927;
    *(uint8_t*)0x7fff001fef4f = t914;
    *(uint8_t*)0x7fff001fef4e = t915;
    *(uint8_t*)0x7fff001fef4d = t916;
    *(uint8_t*)0x7fff001fef4c = t917;
    *(uint8_t*)0x7fff001fef4b = t918;
    *(uint8_t*)0x7fff001fef4a = t919;
    *(uint8_t*)0x7fff001fef49 = t920;
    *(uint128_t*)0x7fff001fef48 = v8794;

    // 0x14271b72b: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001fef8f = t945;
    *(uint8_t*)0x7fff001fef8e = t946;
    *(uint8_t*)0x7fff001fef8d = t947;
    *(uint8_t*)0x7fff001fef8c = t948;
    *(uint8_t*)0x7fff001fef8b = t949;
    *(uint8_t*)0x7fff001fef8a = t950;
    *(uint8_t*)0x7fff001fef89 = t951;
    *(uint64_t*)0x7fff001fef88 = v9111;

    // 0x14271b7d7: cmp r9, rcx
    *(bytes<0>*)<sym> = t952;

    // 0x14271b7dd: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fed0f = t953;
    *(uint8_t*)0x7fff001fed0f = t953;

    // 0x14271b81b: cmp rdi, rcx
    *(bytes<0>*)<sym> = t954;

    // 0x14271b821: mov edi, edx
    *(bytes<0>*)<sym> = t955;

    // 0x14271b823: mov dword ptr [rbp - 0x18], edx
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = t955;

    // 0x14271b865: cmp r9, rax
    *(bytes<0>*)<sym> = t956;

    // 0x14271b86b: mov r10d, ecx
    *(bytes<0>*)<sym> = t957;

    // 0x14271b86e: mov dword ptr [rbp - 0x14], ecx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = t958;
    *(uint32_t*)0x7fff001fecfc = t957;

    // 0x14271b958: movzx ecx, dl
    *(bytes<0>*)<sym> = t959;
    *(bytes<0>*)<sym> = t960;

    // 0x14271b95b: and ecx, r10d
    *(bytes<0>*)<sym> = t961;

    // 0x14271b95e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fed07 = t962;
    *(uint8_t*)0x7fff001fed06 = t963;
    *(uint8_t*)0x7fff001fed05 = t964;
    *(uint8_t*)0x7fff001fed04 = t965;
    *(uint8_t*)0x7fff001fed03 = t966;
    *(uint8_t*)0x7fff001fed02 = t967;
    *(uint8_t*)0x7fff001fed01 = t968;
    *(uint64_t*)0x7fff001fed00 = v9778;

    // 0x14271b966: mov r13d, r12d
    *(bytes<0>*)<sym> = t969;

    // 0x14271b96c: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v7890;

    // 0x14271b970: and r13d, edx
    *(bytes<0>*)<sym> = t970;

    // 0x14271b989: mov ecx, r12d
    *(bytes<0>*)<sym> = t969;

    // 0x14271b994: mov r15d, ebx
    *(bytes<0>*)<sym> = t971;

    // 0x14271b997: and r15d, edx
    *(bytes<0>*)<sym> = t972;

    // 0x14271b99a: movzx eax, cl
    *(bytes<0>*)<sym> = t973;
    *(bytes<0>*)<sym> = t974;

    // 0x14271b99d: and eax, 1
    *(bytes<0>*)<sym> = t975;

    // 0x14271ba76: mov qword ptr [rdi], rdx
    *(uint8_t*)0x7fff001fed2f = t976;
    *(uint8_t*)0x7fff001fed2e = t977;
    *(uint8_t*)0x7fff001fed2d = t978;
    *(uint8_t*)0x7fff001fed2c = t979;
    *(uint8_t*)0x7fff001fed2b = t980;
    *(uint8_t*)0x7fff001fed2a = t981;
    *(uint8_t*)0x7fff001fed29 = t982;
    *(uint64_t*)0x7fff001fed28 = v10030;

    // 0x14271ba79: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fed37 = t983;
    *(uint8_t*)0x7fff001fed36 = t984;
    *(uint8_t*)0x7fff001fed35 = t985;
    *(uint8_t*)0x7fff001fed34 = t986;
    *(uint8_t*)0x7fff001fed33 = t987;
    *(uint8_t*)0x7fff001fed32 = t988;
    *(uint8_t*)0x7fff001fed31 = t989;
    *(uint64_t*)0x7fff001fed30 = v10119;

    // 0x14271ba7d: mov qword ptr [rdi + 0x50], r9
    *(uint8_t*)0x7fff001fed7f = t990;
    *(uint8_t*)0x7fff001fed7e = t991;
    *(uint8_t*)0x7fff001fed7d = t992;
    *(uint8_t*)0x7fff001fed7c = t993;
    *(uint8_t*)0x7fff001fed7b = t994;
    *(uint8_t*)0x7fff001fed7a = t995;
    *(uint8_t*)0x7fff001fed79 = t996;
    *(uint64_t*)0x7fff001fed78 = v9952;

    // 0x14271ba96: mov qword ptr [rdi + 0x88], rax
    *(uint8_t*)0x7fff001fedb7 = t997;
    *(uint8_t*)0x7fff001fedb6 = t998;
    *(uint8_t*)0x7fff001fedb5 = t999;
    *(uint8_t*)0x7fff001fedb4 = t1000;
    *(uint8_t*)0x7fff001fedb3 = t1001;
    *(uint8_t*)0x7fff001fedb2 = t1002;
    *(uint8_t*)0x7fff001fedb1 = t1003;
    *(uint64_t*)0x7fff001fedb0 = v10178;

    // 0x14271bad5: mov qword ptr [r9 + 0xa8], rdi
    *(uint8_t*)0x7fff001fedd7 = t1004;
    *(uint8_t*)0x7fff001fedd6 = t1005;
    *(uint8_t*)0x7fff001fedd5 = t1006;
    *(uint8_t*)0x7fff001fedd4 = t1007;
    *(uint8_t*)0x7fff001fedd3 = t1008;
    *(uint8_t*)0x7fff001fedd2 = t1009;
    *(uint8_t*)0x7fff001fedd1 = t1010;
    *(uint64_t*)0x7fff001fedd0 = v10242;

    // 0x14271bb1e: mov qword ptr [r9 + 0xe8], r10
    *(uint8_t*)0x7fff001fee17 = t1011;
    *(uint8_t*)0x7fff001fee16 = t1012;
    *(uint8_t*)0x7fff001fee15 = t1013;
    *(uint8_t*)0x7fff001fee14 = t1014;
    *(uint8_t*)0x7fff001fee13 = t1015;
    *(uint8_t*)0x7fff001fee12 = t1016;
    *(uint8_t*)0x7fff001fee11 = t1017;
    *(uint64_t*)0x7fff001fee10 = v10079;

    // 0x14271bb25: mov ecx, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t957;

    // 0x14271bb2b: movzx ecx, cl
    *(bytes<0>*)<sym> = t1018;
    *(bytes<0>*)<sym> = t1019;

    // 0x14271bb2e: mov edi, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t955;

    // 0x14271bb31: and edi, ecx
    *(bytes<0>*)<sym> = t1020;

    // 0x14271bb33: or ebx, r12d
    *(bytes<0>*)<sym> = t1021;

    // 0x14271bb36: and ebx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t1022;

    // 0x14271bb39: or ebx, edi
    *(bytes<0>*)<sym> = t1023;

    // 0x14271bb4b: mov qword ptr [r9 + 0x150], r8
    *(uint8_t*)0x7fff001fee7f = t1024;
    *(uint8_t*)0x7fff001fee7e = t1025;
    *(uint8_t*)0x7fff001fee7d = t1026;
    *(uint8_t*)0x7fff001fee7c = t1027;
    *(uint8_t*)0x7fff001fee7b = t1028;
    *(uint8_t*)0x7fff001fee7a = t1029;
    *(uint8_t*)0x7fff001fee79 = t1030;
    *(uint64_t*)0x7fff001fee78 = v10283;

    // 0x14271bb52: mov qword ptr [r9 + 0x168], rsi
    *(uint8_t*)0x7fff001fee97 = t1031;
    *(uint8_t*)0x7fff001fee96 = t1032;
    *(uint8_t*)0x7fff001fee95 = t1033;
    *(uint8_t*)0x7fff001fee94 = t1034;
    *(uint8_t*)0x7fff001fee93 = t1035;
    *(uint8_t*)0x7fff001fee92 = t1036;
    *(uint8_t*)0x7fff001fee91 = t1037;
    *(uint64_t*)0x7fff001fee90 = v10407;

    // 0x14271bb59: mov qword ptr [r9 + 0x160], rax
    *(uint8_t*)0x7fff001fee8f = t1038;
    *(uint8_t*)0x7fff001fee8e = t1039;
    *(uint8_t*)0x7fff001fee8d = t1040;
    *(uint8_t*)0x7fff001fee8c = t1041;
    *(uint8_t*)0x7fff001fee8b = t1042;
    *(uint8_t*)0x7fff001fee8a = t1043;
    *(uint8_t*)0x7fff001fee89 = t1044;
    *(uint64_t*)0x7fff001fee88 = v10399;

    // 0x14271bb60: xor r12d, 0xc1d7313c
    *(bytes<0>*)<sym> = t1045;

    // 0x14271bb78: mov ecx, eax
    *(bytes<0>*)<sym> = t1046;

    // 0x14271bb7a: sub ecx, r12d
    *(bytes<0>*)<sym> = t1047;

    // 0x14271bb7d: add ecx, 0x7f741995
    *(bytes<0>*)<sym> = t1048;

    // 0x14271bb83: imul ecx, r13d
    *(bytes<0>*)<sym> = t1049;

    // 0x14271bb87: add ecx, r12d
    *(bytes<0>*)<sym> = t1050;

    // 0x14271bb8a: add ecx, 0x808be66b
    *(bytes<0>*)<sym> = t1051;

    // 0x14271bb90: mov dword ptr [r9 + 0x198], ecx
    *(uint8_t*)0x7fff001feec3 = t1052;
    *(uint8_t*)0x7fff001feec2 = t1053;
    *(uint8_t*)0x7fff001feec1 = t1054;
    *(uint32_t*)0x7fff001feec0 = v10503;

    // 0x14271bbaf: sub eax, ecx
    *(bytes<0>*)<sym> = t1055;

    // 0x14271bbb1: imul eax, r13d
    *(bytes<0>*)<sym> = t1056;

    // 0x14271bbb5: add eax, ecx
    *(bytes<0>*)<sym> = t1057;

    // 0x14271bbb7: mov dword ptr [r9 + 0x19c], eax
    *(uint8_t*)0x7fff001feec7 = t1058;
    *(uint8_t*)0x7fff001feec6 = t1059;
    *(uint8_t*)0x7fff001feec5 = t1060;
    *(uint8_t*)0x7fff001feec4 = t1061;
    *(uint32_t*)0x7fff001feec4 = v10560;

    // 0x14271bbc2: mov dword ptr [r9 + 0x1a0], ecx
    *(uint8_t*)0x7fff001feecb = t1062;
    *(uint8_t*)0x7fff001feeca = t1063;
    *(uint8_t*)0x7fff001feec9 = t1064;
    *(uint32_t*)0x7fff001feec8 = t1065;
```
