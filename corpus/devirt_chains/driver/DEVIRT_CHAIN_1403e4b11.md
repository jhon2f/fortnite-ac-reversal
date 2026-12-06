# Devirtualized pseudocode — chain driver_1403e4b11

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e4b11` |
| seed | `0xfb2e557f08c8605d` |
| insns_emulated | `3112` |
| expected_insns | `906` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2819 |
| raw mem_writes | 2987 |
| stmts after lifting | 5806 |
| constant-only writes before fold | 3483 |
| constant-only writes after fold  | 3483 |
| byte-stores coalesced | 304 |
| stmts killed by DCE | 2776 |
| CSE duplicate RHS avoided | 39 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x6e0ef6515c7010d0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v3011 ^ v3009)
    t2 = (v3015 * v3009)
    t3 = (v3026 >> 0x3c)
    t4 = (v3035 >> 0x20)
    t5 = (v3037 >> (zext<64>(extract<7:0>(v3028)) & 0x3f))
    t6 = (v3053 ^ v3051)
    t7 = (v3055 * v3051)
    t8 = (v3066 >> 0x3c)
    t9 = (v3075 >> 0x20)
   t10 = (v3077 >> (zext<64>(extract<7:0>(v3068)) & 0x3f))
   t11 = (v3044 ^ v3022)
   t12 = (v3091 * v3009)
   t13 = (v3084 ^ v3062)
   t14 = (v3102 * v3051)
   t15 = (v3109 ^ v3098)
   t16 = (v3120 ^ v3113)
   t17 = (v3142 ^ v3129)
   t18 = (v3144 * v3129)
   t19 = (v3155 >> 0x3c)
   t20 = (v3164 >> 0x20)
   t21 = (v3166 >> (zext<64>(extract<7:0>(v3157)) & 0x3f))
   t22 = (v3173 ^ v3151)
   t23 = (v3180 * v3129)
   t24 = (v3187 ^ v3098)
   t25 = (v3209 ^ v3202)
   t26 = (v3211 | v3122)
   t27 = concat(0x0, ((v3230 == 1) ? 0x1 : 0x0))
   t28 = (v3236 ^ v3234)
   t29 = (v3238 * v3234)
   t30 = (v3249 >> 0x3c)
   t31 = (v3258 >> 0x20)
   t32 = (v3260 >> (zext<64>(extract<7:0>(v3251)) & 0x3f))
   t33 = (v3267 ^ v3245)
   t34 = (v3274 * v3234)
   t35 = (v3281 ^ v3098)
   t36 = concat(0x0, ((v3300 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3306)
   t38 = (v3761 ^ v3759)
   t39 = (v3763 * v3759)
   t40 = (v3774 >> 0x3c)
   t41 = (v3783 >> 0x20)
   t42 = (v3785 >> (zext<64>(extract<7:0>(v3776)) & 0x3f))
   t43 = (v3801 ^ v3799)
   t44 = (v3803 * v3799)
   t45 = (v3814 >> 0x3c)
   t46 = (v3823 >> 0x20)
   t47 = (v3825 >> (zext<64>(extract<7:0>(v3816)) & 0x3f))
   t48 = (v3792 ^ v3770)
   t49 = (v3839 * v3759)
   t50 = (v3832 ^ v3810)
   t51 = (v3850 * v3799)
   t52 = (v3846 ^ v3857)
   t53 = concat(0x0, ((v3911 == 1) ? 0x1 : 0x0))
   t54 = (v3932 ^ v3919)
   t55 = (v3934 * v3919)
   t56 = (v3945 >> 0x3c)
   t57 = (v3954 >> 0x20)
   t58 = (v3956 >> (zext<64>(extract<7:0>(v3947)) & 0x3f))
   t59 = (v3963 ^ v3941)
   t60 = (v3970 * v3919)
   t61 = (v3977 ^ v3857)
   t62 = concat(extract<63:8>(v3857), ((v4009 == 1) ? 0x1 : 0x0))
   t63 = (v4019 ^ v4017)
   t64 = (v4021 * v4017)
   t65 = (v4032 >> 0x3c)
   t66 = (v4041 >> 0x20)
   t67 = (v4043 >> (zext<64>(extract<7:0>(v4034)) & 0x3f))
   t68 = (v4050 ^ v4028)
   t69 = (v4057 * v4017)
   t70 = (v4064 ^ v3988)
   t71 = concat(extract<63:8>(v3746), ((v4083 == 1) ? 0x1 : 0x0))
   t72 = (v4095 ^ v4093)
   t73 = (v4097 * v4093)
   t74 = (v4108 >> 0x3c)
   t75 = (v4117 >> 0x20)
   t76 = (v4119 >> (zext<64>(extract<7:0>(v4110)) & 0x3f))
   t77 = (v4135 ^ v4133)
   t78 = (v4137 * v4133)
   t79 = (v4148 >> 0x3c)
   t80 = (v4157 >> 0x20)
   t81 = (v4159 >> (zext<64>(extract<7:0>(v4150)) & 0x3f))
   t82 = (v4126 ^ v4104)
   t83 = (v4173 * v4093)
   t84 = (v4166 ^ v4144)
   t85 = (v4184 * v4133)
   t86 = concat(extract<63:8>(v3857), (((v4009 == 1) ? 0x1 : 0x0) & ((v3911 == 1) ? 0x1 : 0x0)))
   t87 = concat(extract<63:8>(v3857), ((((v4009 == 1) ? 0x1 : 0x0) & ((v3911 == 1) ? 0x1 : 0x0)) & ((v4083 == 1) ? 0x1 : 0x0)))
   t88 = zext<?>(v4210)
   t89 = concat(extract<63:8>(v4144), 0x0)
   t90 = zext<?>(v4235)
   t91 = concat(extract<63:8>(v4236), 0x0)
   t92 = (v4191 ^ v4180)
   t93 = concat(0x0, ((v4267 == 1) ? 0x1 : 0x0))
   t94 = (v4291 ^ v4278)
   t95 = (v4293 * v4278)
   t96 = (v4304 >> 0x3c)
   t97 = (v4313 >> 0x20)
   t98 = (v4315 >> (zext<64>(extract<7:0>(v4306)) & 0x3f))
   t99 = (v4322 ^ v4300)
  t100 = (v4329 * v4278)
  t101 = (v4336 ^ v4180)
  t102 = concat(0x6e6b916bbbb2c5, ((v4366 == 1) ? 0x1 : 0x0))
  t103 = (v4091 ^ v4374)
  t104 = (v4376 * v4374)
  t105 = (v4387 >> 0x3c)
  t106 = (v4396 >> 0x20)
  t107 = (v4398 >> (zext<64>(extract<7:0>(v4389)) & 0x3f))
  t108 = (v4405 ^ v4383)
  t109 = (v4412 * v4374)
  t110 = zext<?>(v4423)
  t111 = concat(extract<63:8>(v4424), (((v4267 == 1) ? 0x1 : 0x0) & ((v4366 == 1) ? 0x1 : 0x0)))
  t112 = concat(extract<63:8>(v4424), 0x0)
  t113 = (v4419 ^ v4180)
  t114 = concat(0x0, ((v4455 == 1) ? 0x1 : 0x0))
  t115 = (v4611 | v3307)
  t116 = (v4636 * v4629)
  t117 = (v4642 + v4638)
  t118 = (v4722 - v4691)
  t119 = (v4724 + v4711)
  t120 = (v4652 * v2053)
  t121 = (v4732 - v4772)
  t122 = (v4787 + v4779)
  t123 = (v4817 - v4797)
  t124 = (v4833 + v4825)
  t125 = (v4843 + v4797)
  t126 = (v4956 - v4720)
  t127 = (v5291 + v5281)
  t128 = (v5298 - v5274)
  t129 = (v5314 + v5306)
  t130 = (v5330 - v4720)
  t131 = (v5340 - v5274)
  t132 = (v5342 - v5324)
  t133 = (v5358 + v5350)
  t134 = (v5274 + v4720)
  t135 = (v5368 + v5324)
  t136 = (v5485 + v5281)
  t137 = (v5492 - v5502)
  t138 = (v5517 + v5509)
  t139 = (v5531 - v5502)
  t140 = (v5533 - v5527)
  t141 = (v5549 + v5541)
  t142 = (v5502 + v4720)
  t143 = (v5559 + v5527)
  t144 = (v5658 - v5651)
  t145 = (v5668 + v5660)
  t146 = concat(extract<63:8>(v5660), 0x1)
  t147 = (v5651 + v4720)
  t148 = (v5693 + v5689)
  t149 = (v5332 - v5745)
  t150 = (v5760 + v5752)
  t151 = (v5745 + v4720)
  t152 = (v5774 + v5770)
  t153 = (v5809 ^ v5807)
  t154 = (v5811 * v5807)
  t155 = (v5822 >> 0x3c)
  t156 = (v5831 >> 0x20)
  t157 = (v5833 >> (zext<64>(extract<7:0>(v5824)) & 0x3f))
  t158 = (v5840 ^ v5818)
  t159 = (v5856 * v5807)
  t160 = (v5863 ^ v3098)
  t161 = (v5930 + v5867)
  t162 = (v5932 * v3307)
  t163 = (v5944 - v5940)
  t164 = (v5956 + v5940)
  t165 = (v5923 - v5960)
  t166 = (v5976 + v5968)
  t167 = (v5992 + v5994)
  t168 = (v5994 ^ v6004)
  t169 = (v6006 * v6004)
  t170 = (v6017 >> 0x3c)
  t171 = (v6026 >> 0x20)
  t172 = (v6028 >> (zext<64>(extract<7:0>(v6019)) & 0x3f))
  t173 = (v6035 ^ v6013)
  t174 = (v6050 * v6004)
  t175 = (v6057 ^ v3857)
  t176 = (v6068 - v6042)
  t177 = (v6082 - v6042)
  t178 = (v6100 + v6092)
  t179 = (v6112 ^ v6110)
  t180 = (v6114 * v6110)
  t181 = (v6125 >> 0x3c)
  t182 = (v6134 >> 0x20)
  t183 = zext<?>(v6143)
  t184 = (v6136 >> (zext<64>(extract<7:0>(v6127)) & 0x3f))
  t185 = (v6146 ^ v6121)
  t186 = (v6153 * v6110)
  t187 = (v6160 ^ v4180)
  t188 = (v6164 - v6042)
  t189 = (v6209 - v6177)
  t190 = (v6231 + v6223)
  t191 = (v6177 + v4930)
  t192 = (v6257 + v6249)
  t193 = (v6292 * v5996)
  t194 = (v6302 - v6294)
  t195 = (v6317 + v6309)
  t196 = (v5996 - v6294)
  t197 = (v6347 - v6334)
  t198 = (v6334 + v6294)
  t199 = (v6371 + v6363)
  t200 = (v6404 - v6406)
  t201 = concat(extract<63:8>(v6223), 0x72)
  t202 = concat(extract<63:8>(v6387), 0x1)
  t203 = concat(extract<63:8>(v6387), 0x0)
  t204 = (v6532 - v6523)
  t205 = (v6542 + v6534)
  t206 = (v6605 * v6290)
  t207 = (v6617 - v6625)
  t208 = (v6639 + v6631)
  t209 = (v6625 + v6655)
  t210 = (v6669 + v6661)
  t211 = (v6671 + v6649)
  t212 = zext<?>(v6751)
  t213 = concat(extract<63:8>(v6752), (((v4455 == 1) ? 0x1 : 0x0) & ((v4366 == 1) ? 0x1 : 0x0)))
  t214 = concat(extract<63:8>(v6271), 0x0)
  t215 = concat(extract<63:8>(v6752), 0x0)
  t216 = zext<?>(v6772)
  t217 = concat(0x0, ((v4083 == 1) ? 0x1 : 0x0))
  t218 = concat(0x0, (((v4083 == 1) ? 0x1 : 0x0) & ((v4009 == 1) ? 0x1 : 0x0)))
  t219 = concat(0x0, ((((v4083 == 1) ? 0x1 : 0x0) & ((v4009 == 1) ? 0x1 : 0x0)) & ((v3911 == 1) ? 0x1 : 0x0)))
  t220 = zext<?>(v6799)
  t221 = (v6950 - v6943)
  t222 = (v6960 + v6952)
  t223 = (v7003 + v5867)
  t224 = (v7005 * v6629)
  t225 = (v7017 - v7013)
  t226 = (v6061 - v7033)
  t227 = (v7049 + v7041)
  t228 = (v7073 - v7065)
  t229 = (v7065 + v4930)
  t230 = (v7091 + v7083)
  t231 = (v7126 * v6629)
  t232 = (v7132 * v6629)
  t233 = (v7138 + v7134)
  t234 = (v7134 - v7148)
  t235 = (v7160 + v7152)
  t236 = (v7182 + v7174)
  t237 = (v7204 + v7196)
  t238 = (v7226 + v7218)
  t239 = (v7248 + v7240)
  t240 = (v7128 + v6659)
  t241 = (v7262 + v7148)
  t242 = (v7318 + v7310)
  t243 = (v7320 + v6271)
  t244 = zext<?>(v7548)
  t245 = (v8439 - v8393)
  t246 = (v8441 - v8399)
  t247 = (v8468 + v8460)
  t248 = (v8399 + v8393)
  t249 = (v8848 - v8393)
  t250 = (v8860 + v8850)
  t251 = (v8860 + v8441)
  t252 = (v8991 - v8987)
  t253 = (v8987 + v8841)
  t254 = (v9060 - v9032)
  t255 = (v9078 + v9070)
  t256 = (v9032 + v8393)
  t257 = (v9131 - v9042)
  t258 = (v9141 + v9133)
  t259 = (v9459 - v9461)
  t260 = (v9463 + v9042)
  t261 = (v9479 + v9471)
  t262 = (v9481 + v9489)
  t263 = (v9533 - v9509)
  t264 = (v9594 + v9509)
  t265 = (v9602 + v9573)
  t266 = (v9610 - v9620)
  t267 = (v9753 - v9746)
  t268 = (v9763 + v9755)
  t269 = (v9777 - v9537)
  t270 = (v9746 + v9790)
  t271 = (v9798 - v9711)
  t272 = (v9806 + v9773)
  t273 = (v9814 - v9822)
  t274 = (v9856 + v9848)
  t275 = (v9930 - v9932)
  t276 = (v10124 + v9790)
  t277 = (v10131 - v10141)
  t278 = (v10156 + v10148)
  t279 = (v10198 + v9934)
  t280 = (v10213 + v10205)
  t281 = (v10236 - v10223)
  t282 = (v10252 + v10244)
  t283 = (v10276 + v9934)
  t284 = (v10291 + v10283)
  t285 = (v10886 - v10266)
  t286 = (v10266 + v8381)
  t287 = (v10898 + 0xffffffffffffffa8)
  t288 = (v10926 + v9934)
  t289 = (v10941 + v10933)
  t290 = (v10960 - v10970)
  t291 = (v10982 + v10974)
  t292 = (v11006 + v9934)
  t293 = (v11021 + v11013)
  t294 = (v11031 - v10996)
  t295 = (v10996 + v8381)
  t296 = (v11138 + 0xffffffffffffffa8)
  t297 = (v11174 - v11167)
  t298 = (v11184 + v11176)
  t299 = concat(extract<63:8>(v11176), 0x1)
  t300 = (v11167 + v9457)
  t301 = (v11209 + v11205)
  t302 = (v12503 ^ v12499)
  t303 = (v12505 * v12499)
  t304 = (v12516 >> 0x3c)
  t305 = (v12525 >> 0x20)
  t306 = (v12527 >> (zext<64>(extract<7:0>(v12518)) & 0x3f))
  t307 = (v12534 ^ v12512)
  t308 = (v12551 * v12499)
  t309 = (v12564 ^ v12562)
  t310 = (v12566 * v12562)
  t311 = (v12577 >> 0x3c)
  t312 = (v12586 >> 0x20)
  t313 = (v12588 >> (zext<64>(extract<7:0>(v12579)) & 0x3f))
  t314 = (v12595 ^ v12573)
  t315 = (v12602 * v12562)
  t316 = (v12558 ^ v12609)
  t317 = (v12620 ^ v12613)
  t318 = (v12631 ^ v12629)
  t319 = (v12633 * v12629)
  t320 = (v12644 >> 0x3c)
  t321 = (v12653 >> 0x20)
  t322 = (v12655 >> (zext<64>(extract<7:0>(v12646)) & 0x3f))
  t323 = (v12662 ^ v12640)
  t324 = (v12669 * v12629)
  t325 = (v12676 ^ v12609)
  t326 = (v12687 ^ v12680)
  t327 = (v12501 ^ v12696)
  t328 = (v12698 * v12696)
  t329 = (v12709 >> 0x3c)
  t330 = (v12718 >> 0x20)
  t331 = (v12720 >> (zext<64>(extract<7:0>(v12711)) & 0x3f))
  t332 = (v12689 | v12622)
  t333 = (v12727 ^ v12705)
  t334 = (v12741 * v12696)
  t335 = (v12748 ^ v12609)
  t336 = (v12759 ^ v12752)
  t337 = (v12761 | v12734)
  t338 = concat(0x0, ((v12777 == 0) ? 0x1 : 0x0))
  t339 = (v13228 - v13220)
  t340 = (v13341 - v13334)
  t341 = (v13351 + v13343)
  t342 = (v13369 + v9457)
  t343 = (v13376 - v13334)
  t344 = (v13384 - v13363)
  t345 = (v13400 + v13392)
  t346 = (v13353 - v13363)
  t347 = (v13363 + v13334)
  t348 = (v13455 + v13447)
  t349 = (v13493 - v13224)
  t350 = concat(extract<63:8>(v13447), 0x1)
  t351 = (v13585 + v13224)
  t352 = (v14213 + v14232)
  t353 = (v14234 & v14223)
  t354 = (v14232 >> 0x23)
  t355 = zext<?>(v14289)
  t356 = (v14290 << 0x23)
  t357 = (v14298 + v14236)
  t358 = (v14305 + v14259)
  t359 = (v14321 + v14313)
  t360 = (v15131 + v15119)
  t361 = (v15119 + v7648)
  t362 = (v16510 ^ v16508)
  t363 = (v16514 * v16508)
  t364 = (v16525 >> 0x3c)
  t365 = (v16534 >> 0x20)
  t366 = (v16536 >> (zext<64>(extract<7:0>(v16527)) & 0x3f))
  t367 = (v16552 ^ v16550)
  t368 = (v16556 * v16550)
  t369 = (v16567 >> 0x3c)
  t370 = (v16576 >> 0x20)
  t371 = (v16578 >> (zext<64>(extract<7:0>(v16569)) & 0x3f))
  t372 = (v16543 ^ v16521)
  t373 = (v16592 * v16508)
  t374 = (v16585 ^ v16563)
  t375 = (v16603 * v16550)
  t376 = (v16610 ^ v16599)
  t377 = (v16621 ^ v16614)
  t378 = (v16632 ^ v16630)
  t379 = (v16634 * v16630)
  t380 = (v16645 >> 0x3c)
  t381 = (v16654 >> 0x20)
  t382 = (v16656 >> (zext<64>(extract<7:0>(v16647)) & 0x3f))
  t383 = (v16663 ^ v16641)
  t384 = (v16670 * v16630)
  t385 = (v16677 ^ v16599)
  t386 = (v16688 ^ v16681)
  t387 = (v16690 | v16623)
  t388 = concat(extract<63:8>(v16623), ((v16740 == 1) ? 0x1 : 0x0))
  t389 = (v16757 ^ v16744)
  t390 = (v16759 * v16744)
  t391 = (v16770 >> 0x3c)
  t392 = (v16779 >> 0x20)
  t393 = (v16781 >> (zext<64>(extract<7:0>(v16772)) & 0x3f))
  t394 = concat(extract<63:8>(v16623), (((v16740 == 1) ? 0x1 : 0x0) & 0x1))
  t395 = (v16788 ^ v16766)
  t396 = (v16802 * v16744)
  t397 = (v16809 ^ v16599)
  t398 = concat(0x0, ((v16828 == 1) ? 0x1 : 0x0))
  t399 = zext<?>(v16835)
  t400 = zext<?>(v16838)
  t401 = (v16861 ^ v16859)
  t402 = (v16863 * v16859)
  t403 = (v16874 >> 0x3c)
  t404 = (v16883 >> 0x20)
  t405 = (v16885 >> (zext<64>(extract<7:0>(v16876)) & 0x3f))
  t406 = (v16892 ^ v16870)
  t407 = (v16899 * v16859)
  t408 = (v16906 ^ v16599)
  t409 = (v16910 - v16504)
  t410 = (v16917 - v16733)
  t411 = (v16959 + v16938)
  t412 = (v16973 ^ v16971)
  t413 = (v16975 * v16971)
  t414 = (v16986 >> 0x3c)
  t415 = (v16995 >> 0x20)
  t416 = (v16997 >> (zext<64>(extract<7:0>(v16988)) & 0x3f))
  t417 = (v17004 ^ v16982)
  t418 = (v17020 ^ v17018)
  t419 = (v17022 * v17018)
  t420 = (v17033 >> 0x3c)
  t421 = (v17042 >> 0x20)
  t422 = (v17044 >> (zext<64>(extract<7:0>(v17035)) & 0x3f))
  t423 = (v17011 * v16971)
  t424 = (v17051 ^ v17029)
  t425 = (v17062 * v17018)
  t426 = (v17069 ^ v17058)
  t427 = (v17082 ^ v17080)
  t428 = (v17084 * v17080)
  t429 = (v17095 >> 0x3c)
  t430 = (v17104 >> 0x20)
  t431 = (v17106 >> (zext<64>(extract<7:0>(v17097)) & 0x3f))
  t432 = (v17120 ^ v17073)
  t433 = (v17113 ^ v17091)
  t434 = (v17129 * v17080)
  t435 = (v17136 ^ v17058)
  t436 = (v17147 ^ v17140)
  t437 = (v17149 | v17122)
  t438 = (v17165 ^ v17163)
  t439 = (v17167 * v17163)
  t440 = (v17178 >> 0x3c)
  t441 = (v17187 >> 0x20)
  t442 = (v17189 >> (zext<64>(extract<7:0>(v17180)) & 0x3f))
  t443 = (v17196 ^ v17174)
  t444 = (v17203 * v17163)
  t445 = (v17210 ^ v17058)
  t446 = (v17221 ^ v17214)
  t447 = (v16961 * v16846)
  t448 = (v16946 + v17230)
  t449 = (v17276 + v16925)
  t450 = (v17286 - v17278)
  t451 = (v17223 | v17156)
  t452 = concat(0x0, ((v17325 == 1) ? 0x1 : 0x0))
  t453 = (v16969 ^ v17441)
  t454 = (v17443 * v17441)
  t455 = (v17454 >> 0x3c)
  t456 = (v17463 >> 0x20)
  t457 = (v17465 >> (zext<64>(extract<7:0>(v17456)) & 0x3f))
  t458 = (v17472 ^ v17450)
  t459 = (v17503 * v17441)
  t460 = (v17510 ^ v17058)
  t461 = (v17521 - v16504)
  t462 = (v17523 - v16733)
  t463 = (v17531 - v17230)
  t464 = (v17555 + v17547)
  t465 = (v17278 + v17338)
  t466 = (v17581 + v17573)
  t467 = (v17351 - v17638)
  t468 = -(v17638)
  t469 = (v17722 + v17730)
  t470 = (v17714 - v17730)
  t471 = (v17742 * v17763)
  t472 = (v17770 + v17734)
  t473 = (v17844 * v17837)
  t474 = (v17846 + v17822)
  t475 = (v17974 * v17837)
  t476 = (v18023 | v17761)
  t477 = (v18041 * v18030)
  t478 = (v18049 + v18039)
  t479 = (v18072 * v17837)
  t480 = (v18074 + v17822)
  t481 = (v18106 - v18099)
  t482 = (v18116 + v18108)
  t483 = (v18118 * v17837)
  t484 = (v18128 + v18136)
  t485 = (v18159 * v18161)
  t486 = (v18192 * v18194)
  t487 = (v18308 + v18300)
  t488 = (v18502 * v17761)
  t489 = (v18492 - v18510)
  t490 = (v18522 + v18514)
  t491 = (v18544 + v18536)
  t492 = (v18582 + v18510)
  t493 = (v18614 + v18606)
  t494 = (v18616 + v17606)
  t495 = (v18798 * v18796)
  t496 = (v18804 >> 0x20)
  t497 = (v18813 >> 0x3c)
  t498 = (v18806 >> (zext<64>(extract<7:0>(v18815)) & 0x3f))
  t499 = (v18822 ^ v18800)
  t500 = (v18831 * v18796)
  t501 = (v18838 ^ v18792)
  t502 = (v18794 << 0x30)
  t503 = (v18849 | v18688)
  t504 = (v18863 * v18842)
  t505 = -(v18865)
  t506 = (v18881 * v18842)
  t507 = (v18887 ^ v18792)
  t508 = (v18889 ^ v18883)
  t509 = (v18903 * v18842)
  t510 = (v18909 - v18905)
  t511 = (v18975 * v18973)
  t512 = (v18981 >> 0x20)
  t513 = (v18990 >> 0x3c)
  t514 = (v18983 >> (zext<64>(extract<7:0>(v18992)) & 0x3f))
  t515 = (v18999 ^ v18977)
  t516 = (v19006 * v18973)
  t517 = (v19013 ^ v18971)
  t518 = (v19024 * v19017)
  t519 = (v19030 ^ v19026)
  t520 = (v19039 * v19017)
  t521 = (v19045 ^ v19041)
  t522 = (v19054 * v19017)
  t523 = (v19060 ^ v19056)
  t524 = (v19079 * v18969)
  t525 = extract<127:64>((zext<?>(v19079) * zext<?>(v18969)))
  t526 = extract<63:0>(bvudiv(concat(v19082, v19081), 0x0))
  t527 = extract<63:0>(bvurem(concat(v19082, v19081), 0x0))
  t528 = extract<63:56>(v2048)
  t529 = extract<55:48>(v2048)
  t530 = extract<47:40>(v2048)
  t531 = extract<39:32>(v2048)
  t532 = extract<31:24>(v2048)
  t533 = extract<23:16>(v2048)
  t534 = extract<15:8>(v2048)
  t535 = extract<63:56>(v2050)
  t536 = extract<55:48>(v2050)
  t537 = extract<47:40>(v2050)
  t538 = extract<39:32>(v2050)
  t539 = extract<31:24>(v2050)
  t540 = extract<23:16>(v2050)
  t541 = extract<15:8>(v2050)
  t542 = extract<63:56>(v2054)
  t543 = extract<55:48>(v2054)
  t544 = extract<47:40>(v2054)
  t545 = extract<39:32>(v2054)
  t546 = extract<31:24>(v2054)
  t547 = extract<23:16>(v2054)
  t548 = extract<15:8>(v2054)
  t549 = extract<63:56>(v2058)
  t550 = extract<55:48>(v2058)
  t551 = extract<47:40>(v2058)
  t552 = extract<39:32>(v2058)
  t553 = extract<31:24>(v2058)
  t554 = extract<23:16>(v2058)
  t555 = extract<15:8>(v2058)
  t556 = extract<63:56>(v2056)
  t557 = extract<55:48>(v2056)
  t558 = extract<47:40>(v2056)
  t559 = extract<39:32>(v2056)
  t560 = extract<31:24>(v2056)
  t561 = extract<23:16>(v2056)
  t562 = extract<15:8>(v2056)
  t563 = extract<63:56>(v2051)
  t564 = extract<55:48>(v2051)
  t565 = extract<47:40>(v2051)
  t566 = extract<39:32>(v2051)
  t567 = extract<31:24>(v2051)
  t568 = extract<23:16>(v2051)
  t569 = extract<15:8>(v2051)
  t570 = extract<63:56>(v2053)
  t571 = extract<55:48>(v2053)
  t572 = extract<47:40>(v2053)
  t573 = extract<39:32>(v2053)
  t574 = extract<31:24>(v2053)
  t575 = extract<23:16>(v2053)
  t576 = extract<15:8>(v2053)
  t577 = extract<63:56>(v2055)
  t578 = extract<55:48>(v2055)
  t579 = extract<47:40>(v2055)
  t580 = extract<39:32>(v2055)
  t581 = extract<31:24>(v2055)
  t582 = extract<23:16>(v2055)
  t583 = extract<15:8>(v2055)
  t584 = extract<63:56>(v2057)
  t585 = extract<55:48>(v2057)
  t586 = extract<47:40>(v2057)
  t587 = extract<39:32>(v2057)
  t588 = extract<31:24>(v2057)
  t589 = extract<23:16>(v2057)
  t590 = extract<15:8>(v2057)
  t591 = extract<63:56>(v2403)
  t592 = extract<55:48>(v2403)
  t593 = extract<47:40>(v2403)
  t594 = extract<39:32>(v2403)
  t595 = extract<31:24>(v2403)
  t596 = extract<23:16>(v2403)
  t597 = extract<15:8>(v2403)
  t598 = extract<63:56>(v2059)
  t599 = extract<55:48>(v2059)
  t600 = extract<47:40>(v2059)
  t601 = extract<39:32>(v2059)
  t602 = extract<31:24>(v2059)
  t603 = extract<23:16>(v2059)
  t604 = extract<15:8>(v2059)
  t605 = extract<63:56>(v2049)
  t606 = extract<55:48>(v2049)
  t607 = extract<47:40>(v2049)
  t608 = extract<39:32>(v2049)
  t609 = extract<31:24>(v2049)
  t610 = extract<23:16>(v2049)
  t611 = extract<15:8>(v2049)
  t612 = extract<63:56>(v3013)
  t613 = extract<55:48>(v3013)
  t614 = extract<47:40>(v3013)
  t615 = extract<39:32>(v3013)
  t616 = extract<31:24>(v3013)
  t617 = extract<23:16>(v3013)
  t618 = extract<15:8>(v3013)
  t619 = extract<63:56>(v3098)
  t620 = extract<55:48>(v3098)
  t621 = extract<47:40>(v3098)
  t622 = extract<39:32>(v3098)
  t623 = extract<31:24>(v3098)
  t624 = extract<23:16>(v3098)
  t625 = extract<15:8>(v3098)
  t626 = (v3285 - v3292)
  t627 = (extract<31:0>(v3304) & extract<31:0>(v3232))
  t628 = extract<63:56>(v3307)
  t629 = extract<55:48>(v3307)
  t630 = extract<47:40>(v3307)
  t631 = extract<39:32>(v3307)
  t632 = extract<31:24>(v3306)
  t633 = extract<23:16>(v3306)
  t634 = extract<15:8>(v3306)
  t635 = (v3896 - v3903)
  t636 = ((v3911 == 1) ? 0x1 : 0x0)
  t637 = extract<63:56>(v3746)
  t638 = extract<55:48>(v3746)
  t639 = extract<47:40>(v3746)
  t640 = extract<39:32>(v3746)
  t641 = extract<31:24>(v3746)
  t642 = extract<23:16>(v3746)
  t643 = extract<15:8>(v3746)
  t644 = extract<63:56>(v3857)
  t645 = extract<55:48>(v3857)
  t646 = extract<47:40>(v3857)
  t647 = extract<39:32>(v3857)
  t648 = extract<31:24>(v3857)
  t649 = extract<23:16>(v3857)
  t650 = extract<15:8>(v3857)
  t651 = (v3981 - v4001)
  t652 = ((v4009 == 1) ? 0x1 : 0x0)
  t653 = (v4068 - v4075)
  t654 = ((v4083 == 1) ? 0x1 : 0x0)
  t655 = ((((v4009 == 1) ? 0x1 : 0x0) & ((v3911 == 1) ? 0x1 : 0x0)) & ((v4083 == 1) ? 0x1 : 0x0))
  t656 = zext<?>(v4209)
  t657 = extract<31:0>(v4233)
  t658 = (v4245 - v4252)
  t659 = extract<31:0>(v4269)
  t660 = extract<63:56>(v4091)
  t661 = extract<55:48>(v4091)
  t662 = extract<47:40>(v4091)
  t663 = extract<39:32>(v4091)
  t664 = extract<31:24>(v4091)
  t665 = extract<23:16>(v4091)
  t666 = extract<15:8>(v4091)
  t667 = extract<63:56>(v4180)
  t668 = extract<55:48>(v4180)
  t669 = extract<47:40>(v4180)
  t670 = extract<39:32>(v4180)
  t671 = extract<31:24>(v4180)
  t672 = extract<23:16>(v4180)
  t673 = extract<15:8>(v4180)
  t674 = (v4340 - v4358)
  t675 = ((v4366 == 1) ? 0x1 : 0x0)
  t676 = (v4440 - v4447)
  t677 = ((v4455 == 1) ? 0x1 : 0x0)
  t678 = extract<31:0>(v4459)
  t679 = extract<63:56>(v4740)
  t680 = extract<55:48>(v4740)
  t681 = extract<47:40>(v4740)
  t682 = extract<39:32>(v4740)
  t683 = extract<31:24>(v4740)
  t684 = extract<23:16>(v4740)
  t685 = extract<15:8>(v4740)
  t686 = extract<63:56>(v4755)
  t687 = extract<55:48>(v4755)
  t688 = extract<47:40>(v4755)
  t689 = extract<39:32>(v4755)
  t690 = extract<31:24>(v4755)
  t691 = extract<23:16>(v4755)
  t692 = extract<15:8>(v4755)
  t693 = extract<63:56>(v4943)
  t694 = extract<55:48>(v4943)
  t695 = extract<47:40>(v4943)
  t696 = extract<39:32>(v4943)
  t697 = extract<31:24>(v4943)
  t698 = extract<23:16>(v4943)
  t699 = extract<15:8>(v4943)
  t700 = extract<63:56>(v4971)
  t701 = extract<55:48>(v4971)
  t702 = extract<47:40>(v4971)
  t703 = extract<39:32>(v4971)
  t704 = extract<31:24>(v4971)
  t705 = extract<23:16>(v4971)
  t706 = extract<15:8>(v4971)
  t707 = extract<63:56>(v4984)
  t708 = extract<55:48>(v4984)
  t709 = extract<47:40>(v4984)
  t710 = extract<39:32>(v4984)
  t711 = extract<31:24>(v4984)
  t712 = extract<23:16>(v4984)
  t713 = extract<15:8>(v4984)
  t714 = extract<63:56>(v5023)
  t715 = extract<55:48>(v5023)
  t716 = extract<47:40>(v5023)
  t717 = extract<39:32>(v5023)
  t718 = extract<31:24>(v5023)
  t719 = extract<23:16>(v5023)
  t720 = extract<15:8>(v5023)
  t721 = extract<31:0>(v6127)
  t722 = extract<63:56>(v6271)
  t723 = extract<55:48>(v6271)
  t724 = extract<47:40>(v6271)
  t725 = extract<39:32>(v6271)
  t726 = extract<31:24>(v6271)
  t727 = extract<23:16>(v6271)
  t728 = extract<15:8>(v6271)
  t729 = extract<63:56>(v6387)
  t730 = extract<55:48>(v6387)
  t731 = extract<47:40>(v6387)
  t732 = extract<39:32>(v6387)
  t733 = extract<31:24>(v6387)
  t734 = extract<23:16>(v6387)
  t735 = extract<15:8>(v6387)
  t736 = extract<63:56>(v6489)
  t737 = extract<55:48>(v6489)
  t738 = extract<47:40>(v6489)
  t739 = extract<39:32>(v6489)
  t740 = extract<31:24>(v6489)
  t741 = extract<23:16>(v6489)
  t742 = extract<15:8>(v6489)
  t743 = extract<63:56>(v6508)
  t744 = extract<55:48>(v6508)
  t745 = extract<47:40>(v6508)
  t746 = extract<39:32>(v6508)
  t747 = extract<31:24>(v6508)
  t748 = extract<23:16>(v6508)
  t749 = extract<15:8>(v6508)
  t750 = extract<63:56>(v6679)
  t751 = extract<55:48>(v6679)
  t752 = extract<47:40>(v6679)
  t753 = extract<39:32>(v6679)
  t754 = extract<31:24>(v6679)
  t755 = extract<23:16>(v6679)
  t756 = extract<15:8>(v6679)
  t757 = extract<63:56>(v6698)
  t758 = extract<55:48>(v6698)
  t759 = extract<47:40>(v6698)
  t760 = extract<39:32>(v6698)
  t761 = extract<31:24>(v6698)
  t762 = extract<23:16>(v6698)
  t763 = extract<15:8>(v6698)
  t764 = ((((v4083 == 1) ? 0x1 : 0x0) & ((v4009 == 1) ? 0x1 : 0x0)) & ((v3911 == 1) ? 0x1 : 0x0))
  t765 = zext<?>(v6798)
  t766 = extract<63:56>(v7107)
  t767 = extract<55:48>(v7107)
  t768 = extract<47:40>(v7107)
  t769 = extract<39:32>(v7107)
  t770 = extract<31:24>(v7107)
  t771 = extract<23:16>(v7107)
  t772 = extract<15:8>(v7107)
  t773 = extract<63:56>(v7398)
  t774 = extract<55:48>(v7398)
  t775 = extract<47:40>(v7398)
  t776 = extract<39:32>(v7398)
  t777 = extract<31:24>(v7398)
  t778 = extract<23:16>(v7398)
  t779 = extract<15:8>(v7398)
  t780 = extract<63:56>(v7374)
  t781 = extract<55:48>(v7374)
  t782 = extract<47:40>(v7374)
  t783 = extract<39:32>(v7374)
  t784 = extract<31:24>(v7374)
  t785 = extract<23:16>(v7374)
  t786 = extract<15:8>(v7374)
  t787 = extract<63:56>(v7396)
  t788 = extract<55:48>(v7396)
  t789 = extract<47:40>(v7396)
  t790 = extract<39:32>(v7396)
  t791 = extract<31:24>(v7396)
  t792 = extract<23:16>(v7396)
  t793 = extract<15:8>(v7396)
  t794 = extract<63:56>(v7382)
  t795 = extract<55:48>(v7382)
  t796 = extract<47:40>(v7382)
  t797 = extract<39:32>(v7382)
  t798 = extract<31:24>(v7382)
  t799 = extract<23:16>(v7382)
  t800 = extract<15:8>(v7382)
  t801 = extract<63:56>(v7414)
  t802 = extract<55:48>(v7414)
  t803 = extract<47:40>(v7414)
  t804 = extract<39:32>(v7414)
  t805 = extract<31:24>(v7414)
  t806 = extract<23:16>(v7414)
  t807 = extract<15:8>(v7414)
  t808 = extract<63:56>(v7404)
  t809 = extract<55:48>(v7404)
  t810 = extract<47:40>(v7404)
  t811 = extract<39:32>(v7404)
  t812 = extract<31:24>(v7404)
  t813 = extract<23:16>(v7404)
  t814 = extract<15:8>(v7404)
  t815 = extract<63:56>(v7412)
  t816 = extract<55:48>(v7412)
  t817 = extract<47:40>(v7412)
  t818 = extract<39:32>(v7412)
  t819 = extract<31:24>(v7412)
  t820 = extract<23:16>(v7412)
  t821 = extract<15:8>(v7412)
  t822 = extract<31:0>(v7362)
  t823 = extract<63:56>(v7368)
  t824 = extract<55:48>(v7368)
  t825 = extract<47:40>(v7368)
  t826 = extract<39:32>(v7368)
  t827 = extract<31:24>(v7368)
  t828 = extract<23:16>(v7368)
  t829 = extract<15:8>(v7368)
  t830 = extract<63:56>(v7651)
  t831 = extract<55:48>(v7651)
  t832 = extract<47:40>(v7651)
  t833 = extract<39:32>(v7651)
  t834 = extract<31:24>(v7651)
  t835 = extract<23:16>(v7651)
  t836 = extract<15:8>(v7651)
  t837 = extract<63:56>(v7642)
  t838 = extract<55:48>(v7642)
  t839 = extract<47:40>(v7642)
  t840 = extract<39:32>(v7642)
  t841 = extract<31:24>(v7642)
  t842 = extract<23:16>(v7642)
  t843 = extract<15:8>(v7642)
  t844 = extract<63:56>(v7633)
  t845 = extract<55:48>(v7633)
  t846 = extract<47:40>(v7633)
  t847 = extract<39:32>(v7633)
  t848 = extract<31:24>(v7633)
  t849 = extract<23:16>(v7633)
  t850 = extract<15:8>(v7633)
  t851 = extract<63:56>(v7648)
  t852 = extract<55:48>(v7648)
  t853 = extract<47:40>(v7648)
  t854 = extract<39:32>(v7648)
  t855 = extract<31:24>(v7648)
  t856 = extract<23:16>(v7648)
  t857 = extract<15:8>(v7648)
  t858 = extract<63:56>(v7654)
  t859 = extract<55:48>(v7654)
  t860 = extract<47:40>(v7654)
  t861 = extract<39:32>(v7654)
  t862 = extract<31:24>(v7654)
  t863 = extract<23:16>(v7654)
  t864 = extract<15:8>(v7654)
  t865 = extract<63:56>(v7636)
  t866 = extract<55:48>(v7636)
  t867 = extract<47:40>(v7636)
  t868 = extract<39:32>(v7636)
  t869 = extract<31:24>(v7636)
  t870 = extract<23:16>(v7636)
  t871 = extract<15:8>(v7636)
  t872 = extract<63:56>(v8002)
  t873 = extract<55:48>(v8002)
  t874 = extract<47:40>(v8002)
  t875 = extract<39:32>(v8002)
  t876 = extract<31:24>(v8002)
  t877 = extract<23:16>(v8002)
  t878 = extract<15:8>(v8002)
  t879 = extract<63:56>(v7639)
  t880 = extract<55:48>(v7639)
  t881 = extract<47:40>(v7639)
  t882 = extract<39:32>(v7639)
  t883 = extract<31:24>(v7639)
  t884 = extract<23:16>(v7639)
  t885 = extract<15:8>(v7639)
  t886 = extract<63:56>(v8441)
  t887 = extract<55:48>(v8441)
  t888 = extract<47:40>(v8441)
  t889 = extract<39:32>(v8441)
  t890 = extract<31:24>(v8441)
  t891 = extract<23:16>(v8441)
  t892 = extract<15:8>(v8441)
  t893 = extract<63:56>(v8586)
  t894 = extract<55:48>(v8586)
  t895 = extract<47:40>(v8586)
  t896 = extract<39:32>(v8586)
  t897 = extract<31:24>(v8586)
  t898 = extract<23:16>(v8586)
  t899 = extract<15:8>(v8586)
  t900 = extract<63:56>(v8599)
  t901 = extract<55:48>(v8599)
  t902 = extract<47:40>(v8599)
  t903 = extract<39:32>(v8599)
  t904 = extract<31:24>(v8599)
  t905 = extract<23:16>(v8599)
  t906 = extract<15:8>(v8599)
  t907 = extract<63:56>(v8850)
  t908 = extract<55:48>(v8850)
  t909 = extract<47:40>(v8850)
  t910 = extract<39:32>(v8850)
  t911 = extract<31:24>(v8850)
  t912 = extract<23:16>(v8850)
  t913 = extract<15:8>(v8850)
  t914 = extract<63:56>(v9509)
  t915 = extract<55:48>(v9509)
  t916 = extract<47:40>(v9509)
  t917 = extract<39:32>(v9509)
  t918 = extract<31:24>(v9509)
  t919 = extract<23:16>(v9509)
  t920 = extract<15:8>(v9509)
  t921 = extract<63:56>(v9457)
  t922 = extract<55:48>(v9457)
  t923 = extract<47:40>(v9457)
  t924 = extract<39:32>(v9457)
  t925 = extract<31:24>(v9457)
  t926 = extract<23:16>(v9457)
  t927 = extract<15:8>(v9457)
  t928 = extract<63:56>(v11809)
  t929 = extract<55:48>(v11809)
  t930 = extract<47:40>(v11809)
  t931 = extract<39:32>(v11809)
  t932 = extract<31:24>(v11809)
  t933 = extract<23:16>(v11809)
  t934 = extract<15:8>(v11809)
  t935 = extract<63:56>(v13476)
  t936 = extract<55:48>(v13476)
  t937 = extract<47:40>(v13476)
  t938 = extract<39:32>(v13476)
  t939 = extract<31:24>(v13476)
  t940 = extract<23:16>(v13476)
  t941 = extract<15:8>(v13476)
  t942 = extract<63:56>(v13589)
  t943 = extract<55:48>(v13589)
  t944 = extract<47:40>(v13589)
  t945 = extract<39:32>(v13589)
  t946 = extract<31:24>(v13589)
  t947 = extract<23:16>(v13589)
  t948 = extract<15:8>(v13589)
  t949 = (v14236 - v14225)
  t950 = (extract<31:0>(v14267) + zext<?>(v14283))
  t951 = extract<63:56>(v14873)
  t952 = extract<55:48>(v14873)
  t953 = extract<47:40>(v14873)
  t954 = extract<39:32>(v14873)
  t955 = extract<31:24>(v14873)
  t956 = extract<23:16>(v14873)
  t957 = extract<15:8>(v14873)
  t958 = extract<63:56>(v15133)
  t959 = extract<55:48>(v15133)
  t960 = extract<47:40>(v15133)
  t961 = extract<39:32>(v15133)
  t962 = extract<31:24>(v15133)
  t963 = extract<23:16>(v15133)
  t964 = extract<15:8>(v15133)
  t965 = extract<63:56>(v15152)
  t966 = extract<55:48>(v15152)
  t967 = extract<47:40>(v15152)
  t968 = extract<39:32>(v15152)
  t969 = extract<31:24>(v15152)
  t970 = extract<23:16>(v15152)
  t971 = extract<15:8>(v15152)
  t972 = extract<63:56>(v16554)
  t973 = extract<55:48>(v16554)
  t974 = extract<47:40>(v16554)
  t975 = extract<39:32>(v16554)
  t976 = extract<31:24>(v16554)
  t977 = extract<23:16>(v16554)
  t978 = extract<15:8>(v16554)
  t979 = (v16813 - v16820)
  t980 = (((v16740 == 1) ? 0x1 : 0x0) & 0x1)
  t981 = zext<?>(v16834)
  t982 = (extract<31:0>(v16832) & v16835)
  t983 = extract<63:56>(v16839)
  t984 = extract<55:48>(v16839)
  t985 = extract<47:40>(v16839)
  t986 = extract<39:32>(v16839)
  t987 = extract<31:24>(v16838)
  t988 = extract<23:16>(v16838)
  t989 = extract<15:8>(v16838)
  t990 = extract<63:56>(v17230)
  t991 = extract<55:48>(v17230)
  t992 = extract<47:40>(v17230)
  t993 = extract<39:32>(v17230)
  t994 = extract<31:24>(v17230)
  t995 = extract<23:16>(v17230)
  t996 = extract<15:8>(v17230)
  t997 = extract<63:56>(v17366)
  t998 = extract<55:48>(v17366)
  t999 = extract<47:40>(v17366)
  t1000 = extract<39:32>(v17366)
  t1001 = extract<31:24>(v17366)
  t1002 = extract<23:16>(v17366)
  t1003 = extract<15:8>(v17366)
  t1004 = extract<63:56>(v17379)
  t1005 = extract<55:48>(v17379)
  t1006 = extract<47:40>(v17379)
  t1007 = extract<39:32>(v17379)
  t1008 = extract<31:24>(v17379)
  t1009 = extract<23:16>(v17379)
  t1010 = extract<15:8>(v17379)
  t1011 = extract<63:56>(v17606)
  t1012 = extract<55:48>(v17606)
  t1013 = extract<47:40>(v17606)
  t1014 = extract<39:32>(v17606)
  t1015 = extract<31:24>(v17606)
  t1016 = extract<23:16>(v17606)
  t1017 = extract<15:8>(v17606)
  t1018 = extract<63:56>(v17614)
  t1019 = extract<55:48>(v17614)
  t1020 = extract<47:40>(v17614)
  t1021 = extract<39:32>(v17614)
  t1022 = extract<31:24>(v17614)
  t1023 = extract<23:16>(v17614)
  t1024 = extract<15:8>(v17614)
  t1025 = extract<63:56>(v17774)
  t1026 = extract<55:48>(v17774)
  t1027 = extract<47:40>(v17774)
  t1028 = extract<39:32>(v17774)
  t1029 = extract<31:24>(v17774)
  t1030 = extract<23:16>(v17774)
  t1031 = extract<15:8>(v17774)
  t1032 = extract<63:56>(v17850)
  t1033 = extract<55:48>(v17850)
  t1034 = extract<47:40>(v17850)
  t1035 = extract<39:32>(v17850)
  t1036 = extract<31:24>(v17850)
  t1037 = extract<23:16>(v17850)
  t1038 = extract<15:8>(v17850)
  t1039 = extract<63:56>(v17986)
  t1040 = extract<55:48>(v17986)
  t1041 = extract<47:40>(v17986)
  t1042 = extract<39:32>(v17986)
  t1043 = extract<31:24>(v17986)
  t1044 = extract<23:16>(v17986)
  t1045 = extract<15:8>(v17986)
  t1046 = extract<63:56>(v18053)
  t1047 = extract<55:48>(v18053)
  t1048 = extract<47:40>(v18053)
  t1049 = extract<39:32>(v18053)
  t1050 = extract<31:24>(v18053)
  t1051 = extract<23:16>(v18053)
  t1052 = extract<15:8>(v18053)
  t1053 = extract<63:56>(v18078)
  t1054 = extract<55:48>(v18078)
  t1055 = extract<47:40>(v18078)
  t1056 = extract<39:32>(v18078)
  t1057 = extract<31:24>(v18078)
  t1058 = extract<23:16>(v18078)
  t1059 = extract<15:8>(v18078)
  t1060 = extract<63:56>(v18140)
  t1061 = extract<55:48>(v18140)
  t1062 = extract<47:40>(v18140)
  t1063 = extract<39:32>(v18140)
  t1064 = extract<31:24>(v18140)
  t1065 = extract<23:16>(v18140)
  t1066 = extract<15:8>(v18140)
  t1067 = extract<63:56>(v18173)
  t1068 = extract<55:48>(v18173)
  t1069 = extract<47:40>(v18173)
  t1070 = extract<39:32>(v18173)
  t1071 = extract<31:24>(v18173)
  t1072 = extract<23:16>(v18173)
  t1073 = extract<15:8>(v18173)
  t1074 = extract<63:56>(v18204)
  t1075 = extract<55:48>(v18204)
  t1076 = extract<47:40>(v18204)
  t1077 = extract<39:32>(v18204)
  t1078 = extract<31:24>(v18204)
  t1079 = extract<23:16>(v18204)
  t1080 = extract<15:8>(v18204)
  t1081 = extract<63:56>(v18670)
  t1082 = extract<55:48>(v18670)
  t1083 = extract<47:40>(v18670)
  t1084 = extract<39:32>(v18670)
  t1085 = extract<31:24>(v18670)
  t1086 = extract<23:16>(v18670)
  t1087 = extract<15:8>(v18670)
  t1088 = extract<63:56>(v18678)
  t1089 = extract<55:48>(v18678)
  t1090 = extract<47:40>(v18678)
  t1091 = extract<39:32>(v18678)
  t1092 = extract<31:24>(v18678)
  t1093 = extract<23:16>(v18678)
  t1094 = extract<15:8>(v18678)
  t1095 = extract<63:56>(v18710)
  t1096 = extract<55:48>(v18710)
  t1097 = extract<47:40>(v18710)
  t1098 = extract<39:32>(v18710)
  t1099 = extract<31:24>(v18710)
  t1100 = extract<23:16>(v18710)
  t1101 = extract<15:8>(v18710)
  t1102 = extract<63:56>(v18708)
  t1103 = extract<55:48>(v18708)
  t1104 = extract<47:40>(v18708)
  t1105 = extract<39:32>(v18708)
  t1106 = extract<31:24>(v18708)
  t1107 = extract<23:16>(v18708)
  t1108 = extract<15:8>(v18708)
  t1109 = extract<63:56>(v18792)
  t1110 = extract<55:48>(v18792)
  t1111 = extract<47:40>(v18792)
  t1112 = extract<39:32>(v18792)
  t1113 = extract<31:24>(v18792)
  t1114 = extract<23:16>(v18792)
  t1115 = extract<15:8>(v18792)
  t1116 = extract<63:56>(v18842)
  t1117 = extract<55:48>(v18842)
  t1118 = extract<47:40>(v18842)
  t1119 = extract<39:32>(v18842)
  t1120 = extract<31:24>(v18842)
  t1121 = extract<23:16>(v18842)
  t1122 = extract<15:8>(v18842)
  t1123 = (v19047 & v19032)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142bc4600: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14114acdc: mov rbp, rsp
    rbp = v2770;

    // 0x14114acf2: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x14114ad2e: mov rax, rcx
    rax = v2838;

    // 0x14114ad31: mov r10, rcx
    r10 = v2838;

    // 0x14114ad34: imul rax, r14
    rax = v2842;

    // 0x14114ada5: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14114adaa: mov r14, r12
    r14 = v2673;

    // 0x14114adbb: mov rsi, rax
    rsi = v3001;

    // 0x14114adbe: mov r11, rax
    r11 = v3001;

    // 0x14114adc1: xor rsi, rdx
    rsi = t1;

    // 0x14114adc4: imul rsi, rdx
    rsi = t2;

    // 0x14114adc8: mov rcx, rsi
    rcx = v3022;

    // 0x14114adcb: shr rcx, 0x3c
    rcx = t3;

    // 0x14114adcf: mov rax, rsi
    rax = v3022;

    // 0x14114add2: shr rax, 0x20
    rax = t4;

    // 0x14114add6: shr rax, cl
    rax = t5;

    // 0x14114ade3: mov r8, r11
    r8 = v3013;

    // 0x14114ade6: xor r8, rdi
    r8 = t6;

    // 0x14114ade9: imul r8, rdi
    r8 = t7;

    // 0x14114aded: mov rcx, r8
    rcx = v3062;

    // 0x14114adf0: shr rcx, 0x3c
    rcx = t8;

    // 0x14114adf4: mov r9, r8
    r9 = v3062;

    // 0x14114adf7: shr r9, 0x20
    r9 = t9;

    // 0x14114adfb: shr r9, cl
    r9 = t10;

    // 0x14114adfe: xor rax, rsi
    rax = t11;

    // 0x14114ae01: imul rax, rdx
    rax = t12;

    // 0x14114ae05: xor r9, r8
    r9 = t13;

    // 0x14114ae08: imul r9, rdi
    r9 = t14;

    // 0x14114ae0c: xor r9, rax
    r9 = t15;

    // 0x14114ae19: xor rsi, r9
    rsi = t16;

    // 0x14114ae2d: mov rdi, r11
    rdi = v3013;

    // 0x14114ae30: xor rdi, rdx
    rdi = t17;

    // 0x14114ae33: imul rdi, rdx
    rdi = t18;

    // 0x14114ae37: mov rcx, rdi
    rcx = v3151;

    // 0x14114ae3a: shr rcx, 0x3c
    rcx = t19;

    // 0x14114ae3e: mov r8, rdi
    r8 = v3151;

    // 0x14114ae41: shr r8, 0x20
    r8 = t20;

    // 0x14114ae45: shr r8, cl
    r8 = t21;

    // 0x14114ae48: xor r8, rdi
    r8 = t22;

    // 0x14114ae4b: imul r8, rdx
    r8 = t23;

    // 0x14114ae53: xor r8, rax
    r8 = t24;

    // 0x14114ae60: xor rcx, r8
    rcx = t25;

    // 0x14114ae65: or rcx, rsi
    rcx = t26;

    // 0x14114ae68: sete dl
    rdx = t27;

    // 0x14114ae75: mov rdi, r11
    rdi = v3013;

    // 0x14114ae78: xor rdi, rsi
    rdi = t28;

    // 0x14114ae7b: imul rdi, rsi
    rdi = t29;

    // 0x14114ae7f: mov rcx, rdi
    rcx = v3245;

    // 0x14114ae82: shr rcx, 0x3c
    rcx = t30;

    // 0x14114ae86: mov r8, rdi
    r8 = v3245;

    // 0x14114ae89: shr r8, 0x20
    r8 = t31;

    // 0x14114ae8d: shr r8, cl
    r8 = t32;

    // 0x14114ae90: xor r8, rdi
    r8 = t33;

    // 0x14114ae93: imul r8, rsi
    r8 = t34;

    // 0x14114ae97: xor r8, rax
    r8 = t35;

    // 0x14114aeac: sete cl
    rcx = t36;

    // 0x14114aeaf: and ecx, edx
    rcx = t37;

    // 0x14114aeb5: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14114aec7: mov rsi, rcx
    rsi = v3325;

    // 0x14114aeca: mov r11, rcx
    r11 = v3325;

    // 0x14114aecd: xor rsi, rdx
    rsi = v3327;

    // 0x14114aed4: mov rcx, rsi
    rcx = v3340;

    // 0x14114aedb: mov rax, rsi
    rax = v3340;

    // 0x14114aeef: mov r9, r11
    r9 = v3331;

    // 0x14114aef2: mov r15, r11
    r15 = v3331;

    // 0x14114aef5: xor r9, rdi
    r9 = v3369;

    // 0x14114aefc: mov rcx, r9
    rcx = v3382;

    // 0x14114af03: mov r11, r9
    r11 = v3382;

    // 0x14114af14: mov rdx, rax
    rdx = v3418;

    // 0x14114af27: mov r12, rbx
    r12 = v2805;

    // 0x14114af38: mov r8, rdx
    r8 = v3422;

    // 0x14114af63: mov rsi, r15
    rsi = v3373;

    // 0x14114af66: xor rsi, rdx
    rsi = v3516;

    // 0x14114af6d: mov rcx, rsi
    rcx = v3538;

    // 0x14114af74: mov rdi, rsi
    rdi = v3538;

    // 0x14114afb8: mov rsi, r15
    rsi = v3373;

    // 0x14114afbb: xor rsi, rdx
    rsi = v3634;

    // 0x14114afc2: mov rcx, rsi
    rcx = v3645;

    // 0x14114afc9: mov rdi, rsi
    rdi = v3645;

    // 0x14114b004: mov rax, qword ptr [r14 + 8]
    rax = v2048;

    // 0x14114b016: mov r9, rax
    r9 = v3746;

    // 0x14114b019: xor r9, rsi
    r9 = t38;

    // 0x14114b01c: imul r9, rsi
    r9 = t39;

    // 0x14114b020: mov rcx, r9
    rcx = v3770;

    // 0x14114b023: shr rcx, 0x3c
    rcx = t40;

    // 0x14114b027: mov rdi, r9
    rdi = v3770;

    // 0x14114b02a: shr rdi, 0x20
    rdi = t41;

    // 0x14114b02e: shr rdi, cl
    rdi = t42;

    // 0x14114b03b: mov r15, rax
    r15 = v3746;

    // 0x14114b03e: xor r15, r11
    r15 = t43;

    // 0x14114b041: imul r15, r11
    r15 = t44;

    // 0x14114b045: mov rcx, r15
    rcx = v3810;

    // 0x14114b048: shr rcx, 0x3c
    rcx = t45;

    // 0x14114b04c: mov rbx, r15
    rbx = v3810;

    // 0x14114b04f: shr rbx, 0x20
    rbx = t46;

    // 0x14114b053: shr rbx, cl
    rbx = t47;

    // 0x14114b056: xor rdi, r9
    rdi = t48;

    // 0x14114b059: imul rdi, rsi
    rdi = t49;

    // 0x14114b05d: xor rbx, r15
    rbx = t50;

    // 0x14114b060: imul rbx, r11
    rbx = t51;

    // 0x14114b06e: mov r8, qword ptr [rbp - 0x28]
    r8 = v2964;

    // 0x14114b07b: xor rdi, rbx
    rdi = t52;

    // 0x14114b08b: sete r10b
    r10 = t53;

    // 0x14114b0a4: mov rdi, rax
    rdi = v3746;

    // 0x14114b0a7: xor rdi, rdx
    rdi = t54;

    // 0x14114b0aa: imul rdi, rdx
    rdi = t55;

    // 0x14114b0ae: mov rcx, rdi
    rcx = v3941;

    // 0x14114b0b1: shr rcx, 0x3c
    rcx = t56;

    // 0x14114b0b5: mov r9, rdi
    r9 = v3941;

    // 0x14114b0b8: shr r9, 0x20
    r9 = t57;

    // 0x14114b0bc: shr r9, cl
    r9 = t58;

    // 0x14114b0bf: xor r9, rdi
    r9 = t59;

    // 0x14114b0c2: imul r9, rdx
    r9 = t60;

    // 0x14114b0c6: xor r9, rbx
    r9 = t61;

    // 0x14114b0c9: mov r11, rbx
    r11 = v3857;

    // 0x14114b0e0: sete bl
    rbx = t62;

    // 0x14114b0f0: mov rdi, rax
    rdi = v3746;

    // 0x14114b0f3: xor rdi, rdx
    rdi = t63;

    // 0x14114b0f6: imul rdi, rdx
    rdi = t64;

    // 0x14114b0fa: mov rcx, rdi
    rcx = v4028;

    // 0x14114b0fd: shr rcx, 0x3c
    rcx = t65;

    // 0x14114b101: mov r9, rdi
    r9 = v4028;

    // 0x14114b104: shr r9, 0x20
    r9 = t66;

    // 0x14114b108: shr r9, cl
    r9 = t67;

    // 0x14114b10b: xor r9, rdi
    r9 = t68;

    // 0x14114b10e: imul r9, rdx
    r9 = t69;

    // 0x14114b112: xor r9, r11
    r9 = t70;

    // 0x14114b122: sete al
    rax = t71;

    // 0x14114b128: mov rdx, qword ptr [r14 + 0x158]
    rdx = v2059;

    // 0x14114b139: mov rdi, rdx
    rdi = v4091;

    // 0x14114b13c: xor rdi, rsi
    rdi = t72;

    // 0x14114b13f: imul rdi, rsi
    rdi = t73;

    // 0x14114b143: mov rcx, rdi
    rcx = v4104;

    // 0x14114b146: shr rcx, 0x3c
    rcx = t74;

    // 0x14114b14a: mov r11, rdi
    r11 = v4104;

    // 0x14114b14d: shr r11, 0x20
    r11 = t75;

    // 0x14114b151: shr r11, cl
    r11 = t76;

    // 0x14114b15e: mov r13, rdx
    r13 = v4091;

    // 0x14114b161: xor r13, r9
    r13 = t77;

    // 0x14114b164: imul r13, r9
    r13 = t78;

    // 0x14114b168: mov rcx, r13
    rcx = v4144;

    // 0x14114b16b: shr rcx, 0x3c
    rcx = t79;

    // 0x14114b16f: mov r15, r13
    r15 = v4144;

    // 0x14114b172: shr r15, 0x20
    r15 = t80;

    // 0x14114b176: shr r15, cl
    r15 = t81;

    // 0x14114b179: xor r11, rdi
    r11 = t82;

    // 0x14114b17c: imul r11, rsi
    r11 = t83;

    // 0x14114b180: xor r15, r13
    r15 = t84;

    // 0x14114b183: imul r15, r9
    r15 = t85;

    // 0x14114b187: and bl, r10b
    rbx = t86;

    // 0x14114b18a: and bl, al
    rbx = t87;

    // 0x14114b18c: movzx ecx, bl
    rcx = t88;

    // 0x14114b192: mov rbx, rcx
    rbx = v4213;

    // 0x14114b19c: mov r13b, byte ptr [rbp - 1]
    r13 = t89;

    // 0x14114b1a0: mov r8d, r13d
    r8 = t90;

    // 0x14114b1a3: and r8b, r12b
    r8 = t91;

    // 0x14114b1a6: xor r15, r11
    r15 = t92;

    // 0x14114b1b8: sete al
    rax = t93;

    // 0x14114b1cf: mov r9, rdx
    r9 = v4091;

    // 0x14114b1d2: xor r9, rdi
    r9 = t94;

    // 0x14114b1d5: imul r9, rdi
    r9 = t95;

    // 0x14114b1d9: mov rcx, r9
    rcx = v4300;

    // 0x14114b1dc: shr rcx, 0x3c
    rcx = t96;

    // 0x14114b1e0: mov r15, r9
    r15 = v4300;

    // 0x14114b1e3: shr r15, 0x20
    r15 = t97;

    // 0x14114b1e7: shr r15, cl
    r15 = t98;

    // 0x14114b1ea: xor r15, r9
    r15 = t99;

    // 0x14114b1ed: imul r15, rdi
    r15 = t100;

    // 0x14114b1f1: xor r15, r11
    r15 = t101;

    // 0x14114b208: sete sil
    rsi = t102;

    // 0x14114b21a: xor rdx, rdi
    rdx = t103;

    // 0x14114b21d: imul rdx, rdi
    rdx = t104;

    // 0x14114b221: mov rcx, rdx
    rcx = v4383;

    // 0x14114b224: shr rcx, 0x3c
    rcx = t105;

    // 0x14114b228: mov r15, rdx
    r15 = v4383;

    // 0x14114b22b: shr r15, 0x20
    r15 = t106;

    // 0x14114b22f: shr r15, cl
    r15 = t107;

    // 0x14114b232: xor r15, rdx
    r15 = t108;

    // 0x14114b235: imul r15, rdi
    r15 = t109;

    // 0x14114b239: mov ecx, eax
    rcx = t110;

    // 0x14114b23b: and cl, sil
    rcx = t111;

    // 0x14114b23e: and cl, r13b
    rcx = t112;

    // 0x14114b241: xor r15, r11
    r15 = t113;

    // 0x14114b256: sete sil
    rsi = t114;

    // 0x14114b262: mov rsi, rax
    rsi = v4470;

    // 0x14114b278: or rax, rsi
    rax = v4501;

    // 0x14114b285: imul rcx, rax
    rcx = v4515;

    // 0x14114b296: mov r9, rax
    r9 = v4523;

    // 0x14114b2a9: or rcx, rax
    rcx = v4546;

    // 0x14114b2b3: or rsi, rbx
    rsi = v4220;

    // 0x14114b2bd: mov rax, rcx
    rax = v4559;

    // 0x14114b2c0: or rax, qword ptr [rbp - 0x48]
    rax = v3463;

    // 0x14114b2c4: or rax, qword ptr [rbp - 0x40]
    rax = v4597;

    // 0x14114b2c8: or rax, rsi
    rax = v4604;

    // 0x14114b2d2: or rax, qword ptr [rbp - 0x50]
    rax = t115;

    // 0x14114b2e0: imul rcx, rax
    rcx = t116;

    // 0x14114b2ee: add rax, rcx
    rax = t117;

    // 0x14114b2f1: mov rdi, rax
    rdi = v4644;

    // 0x14114b301: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2842;

    // 0x14114b308: mov rax, r14
    rax = v4663;

    // 0x14114b31b: mov r11, qword ptr [rbp - 0x78]
    r11 = v2863;

    // 0x14114b31f: imul rdx, r11
    rdx = v4677;

    // 0x14114b323: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v2792;

    // 0x14114b33d: mov r8, qword ptr [rbp - 0x80]
    r8 = v3003;

    // 0x14114b341: mov rsi, qword ptr [r8 + 0x120]
    rsi = v2057;

    // 0x14114b348: mov rdx, rsi
    rdx = v4720;

    // 0x14114b34b: sub rdx, rbx
    rdx = t118;

    // 0x14114b34e: add rdx, rax
    rdx = t119;

    // 0x14114b351: imul r9, qword ptr [r8 + 0x88]
    r9 = v2058;

    // 0x14114b360: imul rdi, qword ptr [r8 + 0xf8]
    rdi = t120;

    // 0x14114b37c: sub rdx, rax
    rdx = t121;

    // 0x14114b389: add rdi, rdx
    rdi = t122;

    // 0x14114b38c: imul rdi, r11
    rdi = v4789;

    // 0x14114b3a1: mov rdx, r14
    rdx = v4663;

    // 0x14114b3a7: sub rdx, rdi
    rdx = t123;

    // 0x14114b3b4: add r15, rdx
    r15 = t124;

    // 0x14114b3ba: add rax, rdi
    rax = t125;

    // 0x14114b3c2: add rax, r15
    rax = v4851;

    // 0x14114b3d2: mov r9, qword ptr [rbp - 0x68]
    r9 = v3373;

    // 0x14114b3d6: mov rdi, r9
    rdi = v4880;

    // 0x14114b3f6: imul r15, r11
    r15 = v4894;

    // 0x14114b410: mov rdx, qword ptr [r8]
    rdx = v2710;

    // 0x14114b41a: mov rdx, qword ptr [r8 + 0x30]
    rdx = v2050;

    // 0x14114b425: mov rdx, qword ptr [r8 + 0xa8]
    rdx = v2315;

    // 0x14114b42c: mov rdi, qword ptr [r8 + 0xc0]
    rdi = v2390;

    // 0x14114b437: mov rdi, qword ptr [r8 + 0xe8]
    rdi = v2051;

    // 0x14114b445: mov rdi, qword ptr [r8 + 0x150]
    rdi = v2403;

    // 0x14114b46f: mov rdi, qword ptr [r8 + 0x170]
    rdi = v2049;

    // 0x14114b47d: mov r8, qword ptr [rbp - 0x30]
    r8 = v2865;

    // 0x14114b4af: mov r10, r14
    r10 = v4663;

    // 0x14114b4b2: mov r15, r14
    r15 = v4663;

    // 0x14114b4c5: imul r13, r11
    r13 = v5114;

    // 0x14114b50d: imul r15, r11
    r15 = v5185;

    // 0x14114b53c: sub rdx, rsi
    rdx = t126;

    // 0x14114b54c: add rcx, rdx
    rcx = t127;

    // 0x14114b54f: sub rcx, rax
    rcx = t128;

    // 0x14114b55c: add rdi, rcx
    rdi = t129;

    // 0x14114b55f: imul rdi, r11
    rdi = v5316;

    // 0x14114b563: mov r10, r11
    r10 = v4685;

    // 0x14114b56d: sub r8, rsi
    r8 = t130;

    // 0x14114b570: mov rcx, r8
    rcx = v5332;

    // 0x14114b573: sub rcx, rax
    rcx = t131;

    // 0x14114b576: sub rcx, rdi
    rcx = t132;

    // 0x14114b583: add r14, rcx
    r14 = t133;

    // 0x14114b586: add rax, rsi
    rax = t134;

    // 0x14114b589: add rax, rdi
    rax = t135;

    // 0x14114b58c: mov r13, qword ptr [rbp - 0x28]
    r13 = v2964;

    // 0x14114b594: add rax, r14
    rax = v5376;

    // 0x14114b5a8: mov r11, qword ptr [rbp - 0x70]
    r11 = v4958;

    // 0x14114b5af: mov rdi, r9
    rdi = v4880;

    // 0x14114b5cf: imul r14, r10
    r14 = v5440;

    // 0x14114b5f1: add rcx, rdx
    rcx = t136;

    // 0x14114b601: sub rcx, rax
    rcx = t137;

    // 0x14114b60e: add rdx, rcx
    rdx = t138;

    // 0x14114b611: imul rdx, r10
    rdx = v5519;

    // 0x14114b615: mov rcx, r8
    rcx = v5332;

    // 0x14114b618: sub rcx, rax
    rcx = t139;

    // 0x14114b61b: sub rcx, rdx
    rcx = t140;

    // 0x14114b628: add rdi, rcx
    rdi = t141;

    // 0x14114b62b: add rax, rsi
    rax = t142;

    // 0x14114b62e: add rax, rdx
    rax = t143;

    // 0x14114b635: add rax, rdi
    rax = v5567;

    // 0x14114b645: mov rdx, r11
    rdx = v5418;

    // 0x14114b65b: imul rcx, r10
    rcx = v5616;

    // 0x14114b67d: mov rcx, r8
    rcx = v5332;

    // 0x14114b680: sub rcx, rax
    rcx = t144;

    // 0x14114b68d: add rdx, rcx
    rdx = t145;

    // 0x14114b690: mov cl, byte ptr [rbp - 3]
    rcx = t146;

    // 0x14114b693: or cl, byte ptr [rbp - 1]
    rcx = t146;

    // 0x14114b699: imul rdx, rcx
    rdx = v5670;

    // 0x14114b69d: add rax, rsi
    rax = t147;

    // 0x14114b6a0: add rax, rdx
    rax = t148;

    // 0x14114b6cd: sub r8, rax
    r8 = t149;

    // 0x14114b6da: add rdx, r8
    rdx = t150;

    // 0x14114b6dd: imul rdx, rcx
    rdx = v5762;

    // 0x14114b6e1: add rax, rsi
    rax = t151;

    // 0x14114b6e4: add rax, rdx
    rax = t152;

    // 0x14114b700: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3013;

    // 0x14114b707: xor rdi, rsi
    rdi = t153;

    // 0x14114b70a: imul rdi, rsi
    rdi = t154;

    // 0x14114b70e: mov rcx, rdi
    rcx = v5818;

    // 0x14114b711: shr rcx, 0x3c
    rcx = t155;

    // 0x14114b715: mov r13, rdi
    r13 = v5818;

    // 0x14114b718: shr r13, 0x20
    r13 = t156;

    // 0x14114b71c: shr r13, cl
    r13 = t157;

    // 0x14114b72c: xor r13, rdi
    r13 = t158;

    // 0x14114b72f: imul r13, rsi
    r13 = t159;

    // 0x14114b733: xor r13, qword ptr [rbp - 0x38]
    r13 = t160;

    // 0x14114b741: xor r9, rax
    r9 = v5874;

    // 0x14114b748: mov rcx, r9
    rcx = v5883;

    // 0x14114b74f: mov rsi, r9
    rsi = v5883;

    // 0x14114b771: add rcx, r13
    rcx = t161;

    // 0x14114b774: imul rcx, qword ptr [rbp - 0x50]
    rcx = t162;

    // 0x14114b783: sub rax, rcx
    rax = t163;

    // 0x14114b786: mov r12, qword ptr [rbp - 0x48]
    r12 = v3463;

    // 0x14114b78a: imul rax, r12
    rax = v5946;

    // 0x14114b78e: add rax, rcx
    rax = t164;

    // 0x14114b791: sub rsi, rax
    rsi = t165;

    // 0x14114b79e: add r9, rsi
    r9 = t166;

    // 0x14114b7a1: mov r15, qword ptr [rbp - 0x40]
    r15 = v3863;

    // 0x14114b7b3: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3746;

    // 0x14114b7ba: add r8, rsi
    r8 = t167;

    // 0x14114b7c7: xor rsi, rdi
    rsi = t168;

    // 0x14114b7ca: imul rsi, rdi
    rsi = t169;

    // 0x14114b7ce: mov rcx, rsi
    rcx = v6013;

    // 0x14114b7d1: shr rcx, 0x3c
    rcx = t170;

    // 0x14114b7d5: mov r11, rsi
    r11 = v6013;

    // 0x14114b7d8: shr r11, 0x20
    r11 = t171;

    // 0x14114b7dc: shr r11, cl
    r11 = t172;

    // 0x14114b7df: add r9, rax
    r9 = v5960;

    // 0x14114b7e2: xor r11, rsi
    r11 = t173;

    // 0x14114b7e5: imul r11, rdi
    r11 = t174;

    // 0x14114b7e9: xor r11, qword ptr [rbp - 0x138]
    r11 = t175;

    // 0x14114b7fa: sub rax, r9
    rax = t176;

    // 0x14114b802: mov rcx, r11
    rcx = v6061;

    // 0x14114b805: sub rcx, r9
    rcx = t177;

    // 0x14114b808: sub rcx, rax
    rcx = v6084;

    // 0x14114b815: add rsi, rcx
    rsi = t178;

    // 0x14114b822: mov rdi, qword ptr [rbp - 0x110]
    rdi = v4091;

    // 0x14114b829: xor rdi, r10
    rdi = t179;

    // 0x14114b82c: imul rdi, r10
    rdi = t180;

    // 0x14114b830: mov rdx, rdi
    rdx = v6121;

    // 0x14114b833: shr rdx, 0x3c
    rdx = t181;

    // 0x14114b837: mov rbx, rdi
    rbx = v6121;

    // 0x14114b83a: shr rbx, 0x20
    rbx = t182;

    // 0x14114b83e: mov ecx, edx
    rcx = t183;

    // 0x14114b840: shr rbx, cl
    rbx = t184;

    // 0x14114b843: xor rbx, rdi
    rbx = t185;

    // 0x14114b846: imul rbx, r10
    rbx = t186;

    // 0x14114b84a: xor rbx, qword ptr [rbp - 0x100]
    rbx = t187;

    // 0x14114b85d: add rdi, r9
    rdi = v6042;

    // 0x14114b860: sub rbx, r9
    rbx = t188;

    // 0x14114b863: sub rbx, rax
    rbx = v6185;

    // 0x14114b866: sub rbx, rsi
    rbx = v6193;

    // 0x14114b873: sub rax, rdi
    rax = t189;

    // 0x14114b87b: sub rbx, rax
    rbx = v6201;

    // 0x14114b888: add rsi, rbx
    rsi = t190;

    // 0x14114b88b: add rdi, qword ptr [rbp - 0x88]
    rdi = t191;

    // 0x14114b892: add rdi, rax
    rdi = v6241;

    // 0x14114b89f: add r9, rdi
    r9 = t192;

    // 0x14114b8aa: add r9, rsi
    r9 = v6259;

    // 0x14114b8b1: mov r14, qword ptr [rbp - 0x50]
    r14 = v3307;

    // 0x14114b8b5: mov rax, r14
    rax = v6290;

    // 0x14114b8b8: imul rax, r8
    rax = t193;

    // 0x14114b8c6: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3450;

    // 0x14114b8d0: sub rsi, rax
    rsi = t194;

    // 0x14114b8dd: add rdi, rsi
    rdi = t195;

    // 0x14114b8e0: or r15, r12
    r15 = v5954;

    // 0x14114b8e3: imul rdi, r15
    rdi = v6319;

    // 0x14114b8e7: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4577;

    // 0x14114b8ee: or rdx, qword ptr [rbp - 0xf8]
    rdx = v4559;

    // 0x14114b8f5: sub r8, rax
    r8 = t196;

    // 0x14114b8f8: sub r8, rdi
    r8 = t197;

    // 0x14114b8fb: add rdi, rax
    rdi = t198;

    // 0x14114b908: add rax, rdi
    rax = t199;

    // 0x14114b90f: mov r15, rdx
    r15 = v6340;

    // 0x14114b912: add rax, r8
    rax = v6373;

    // 0x14114b915: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3717;

    // 0x14114b923: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4943;

    // 0x14114b92a: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4984;

    // 0x14114b931: sub r8, r10
    r8 = t200;

    // 0x14114b937: mov bl, byte ptr [rbp - 2]
    rbx = t201;

    // 0x14114b93a: or bl, dl
    rbx = t201;

    // 0x14114b943: mov r12, qword ptr [rbp - 0x80]
    r12 = v3003;

    // 0x14114b950: setne al
    rax = t202;

    // 0x14114b953: or al, dl
    rax = t202;

    // 0x14114b955: and al, bl
    rax = t203;

    // 0x14114b95a: or rdi, r15
    rdi = v6385;

    // 0x14114b95d: mov rax, r8
    rax = v6408;

    // 0x14114b964: add rax, r10
    rax = v6406;

    // 0x14114b96c: mov rax, qword ptr [rbp - 0xe8]
    rax = v4740;

    // 0x14114b988: mov r8, rcx
    r8 = v6300;

    // 0x14114b98b: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4971;

    // 0x14114b992: sub rsi, rax
    rsi = t204;

    // 0x14114b99f: add rdx, rsi
    rdx = t205;

    // 0x14114b9b3: add rsi, rdx
    rsi = v6554;

    // 0x14114b9da: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4958;

    // 0x14114b9e9: add rdx, qword ptr [rbp - 0x68]
    rdx = v6613;

    // 0x14114b9ed: imul rax, r14
    rax = t206;

    // 0x14114b9f1: mov r15, r14
    r15 = v6290;

    // 0x14114b9f4: sub rdx, rax
    rdx = t207;

    // 0x14114ba01: add rsi, rdx
    rsi = t208;

    // 0x14114ba04: imul rsi, qword ptr [rbp - 0x128]
    rsi = v6641;

    // 0x14114ba1a: mov r14, rcx
    r14 = v6599;

    // 0x14114ba1d: add rax, rdx
    rax = t209;

    // 0x14114ba2a: add rdx, rax
    rdx = t210;

    // 0x14114ba2d: add rdx, rsi
    rdx = t211;

    // 0x14114ba38: mov rax, qword ptr [rbp - 0x118]
    rax = v4755;

    // 0x14114ba47: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5010;

    // 0x14114ba5f: mov r10, qword ptr [rbp - 0x108]
    r10 = v4997;

    // 0x14114ba79: mov eax, dword ptr [rbp - 0x54]
    rax = t212;

    // 0x14114ba7c: and al, byte ptr [rbp - 4]
    rax = t213;

    // 0x14114ba7f: mov r9b, byte ptr [rbp - 1]
    r9 = t214;

    // 0x14114ba83: and al, r9b
    rax = t215;

    // 0x14114ba89: mov ecx, dword ptr [rbp - 0x58]
    rcx = t216;

    // 0x14114ba8e: mov al, byte ptr [rbp - 5]
    rax = t217;

    // 0x14114ba91: and al, byte ptr [rbp - 6]
    rax = t218;

    // 0x14114ba94: and al, byte ptr [rbp - 7]
    rax = t219;

    // 0x14114ba97: movzx eax, al
    rax = t220;

    // 0x14114ba9a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2964;

    // 0x14114baa5: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2863;

    // 0x14114bad0: imul r10, rax
    r10 = v6743;

    // 0x14114bad4: mul rdx
    rax = v6735;

    // 0x14114bad7: add rdx, r10
    rdx = v6886;

    // 0x14114bb05: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5023;

    // 0x14114bb0c: sub rcx, rax
    rcx = t221;

    // 0x14114bb19: add rdx, rcx
    rdx = t222;

    // 0x14114bb2d: add rsi, rdx
    rsi = v6976;

    // 0x14114bb42: add rax, r13
    rax = t223;

    // 0x14114bb45: imul rax, r15
    rax = t224;

    // 0x14114bb53: sub rdx, rax
    rdx = t225;

    // 0x14114bb56: mov r9, qword ptr [rbp - 0x18]
    r9 = v4533;

    // 0x14114bb5e: add rdx, rax
    rdx = v7013;

    // 0x14114bb61: sub r11, rdx
    r11 = t226;

    // 0x14114bb6e: add rax, r11
    rax = t227;

    // 0x14114bb71: mov r10, qword ptr [rbp - 0x90]
    r10 = v4213;

    // 0x14114bb7c: add rax, rdx
    rax = v7033;

    // 0x14114bb89: sub rdx, rax
    rdx = t228;

    // 0x14114bb8c: add rax, qword ptr [rbp - 0x88]
    rax = t229;

    // 0x14114bb9d: add rsi, rax
    rsi = t230;

    // 0x14114bba0: mov r11, qword ptr [rbp - 0x20]
    r11 = v4546;

    // 0x14114bba8: add rsi, rdx
    rsi = v7093;

    // 0x14114bbbd: imul rax, r15
    rax = t231;

    // 0x14114bbcb: imul rsi, r15
    rsi = t232;

    // 0x14114bbd9: add rdx, rsi
    rdx = t233;

    // 0x14114bbdc: imul rdx, qword ptr [rbp - 0x48]
    rdx = v7140;

    // 0x14114bbe1: sub rsi, rdx
    rsi = t234;

    // 0x14114bbee: add rdi, rsi
    rdi = t235;

    // 0x14114bbf6: sub rsi, rdi
    rsi = v7152;

    // 0x14114bc03: add r8, rsi
    r8 = t236;

    // 0x14114bc0a: sub rsi, r8
    rsi = v7174;

    // 0x14114bc17: add r9, rsi
    r9 = t237;

    // 0x14114bc1e: sub rsi, r9
    rsi = v7196;

    // 0x14114bc2b: add r10, rsi
    r10 = t238;

    // 0x14114bc32: sub rsi, r10
    rsi = v7218;

    // 0x14114bc3f: add r11, rsi
    r11 = t239;

    // 0x14114bc4a: add rax, r14
    rax = t240;

    // 0x14114bc4d: add rax, rdx
    rax = t241;

    // 0x14114bc50: add rax, rdi
    rax = v7270;

    // 0x14114bc53: add rax, r8
    rax = v7278;

    // 0x14114bc56: add rax, r9
    rax = v7286;

    // 0x14114bc59: add rax, r10
    rax = v7294;

    // 0x14114bc5c: add rax, r11
    rax = v7302;

    // 0x14114bc69: add rdx, rax
    rdx = t242;

    // 0x14114bc6c: add rdx, qword ptr [rbp - 0x38]
    rdx = t243;

    // 0x14114bc77: pop rbp
    rbp = v2057;

    // 0x14044c4c3: mov rsp, r12
    rsp = v6434;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6387;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6489;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6508;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6566;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6679;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6698;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6984;

    // 0x1401bcc58: mov rsi, r9
    rsi = v7392;

    // 0x1401bcc5b: mov rax, rdx
    rax = v7418;

    // 0x1401bcc5e: mov ebp, ecx
    rbp = t244;

    // 0x1401bcc6a: mov r13, rsi
    r13 = v7544;

    // 0x1401bcc71: mov r10, r13
    r10 = v7555;

    // 0x1401bcc78: mov rcx, r13
    rcx = v7555;

    // 0x1401bcc82: mov rdx, qword ptr [rsp + 0xc0]
    rdx = v5462;

    // 0x1401bcfd4: mov rax, r15
    rax = v7616;

    // 0x1401bcfdb: pop rbx
    rbx = v7412;

    // 0x1401bcfdc: pop rbp
    rbp = v7404;

    // 0x1401bcfdd: pop rdi
    rdi = v7414;

    // 0x1401bcfde: pop rsi
    rsi = v7382;

    // 0x1401bcfdf: pop r12
    r12 = v7372;

    // 0x1401bcfe1: pop r13
    r13 = v7396;

    // 0x1401bcfe3: pop r14
    r14 = v7374;

    // 0x1401bcfe5: pop r15
    r15 = v7398;

    // 0x14038d0ae: pop rax
    rax = v7623;

    // 0x14038d0c9: pop rax
    rax = v7880;

    // 0x14038d18b: pop rbx
    rbx = v7633;

    // 0x14038d18c: pop rax
    rax = v7927;

    // 0x1401ff9ee: mov rax, qword ptr [r12]
    rax = v8276;

    // 0x1429b4a66: mov rbp, rsp
    rbp = v8369;

    // 0x1429b4a70: mov r15, qword ptr [r12 + 0xf0]
    r15 = v8005;

    // 0x1429b4a78: mov rdi, qword ptr [r12 + 0x120]
    rdi = v7636;

    // 0x1429b4a80: mov r11, qword ptr [r12 + 0x198]
    r11 = v8330;

    // 0x1429b4ac1: sub rcx, rdi
    rcx = t245;

    // 0x1429b4ac8: sub rcx, rax
    rcx = t246;

    // 0x1429b4ad5: add rdx, rcx
    rdx = t247;

    // 0x1429b4ae0: add rax, rdi
    rax = t248;

    // 0x1429b4ae3: add rax, rdx
    rax = v8493;

    // 0x1429b4af0: mov rsi, r15
    rsi = v8391;

    // 0x1429b4af3: xor rsi, rdx
    rsi = v8509;

    // 0x1429b4afa: mov rcx, rsi
    rcx = v8520;

    // 0x1429b4b01: mov r8, rsi
    r8 = v8520;

    // 0x1429b4b12: mov rcx, qword ptr [r12]
    rcx = v8309;

    // 0x1429b4b1d: mov rcx, qword ptr [r12 + 8]
    rcx = v7570;

    // 0x1429b4b29: mov rcx, qword ptr [r12 + 0x30]
    rcx = v7368;

    // 0x1429b4b35: mov rcx, qword ptr [r12 + 0x88]
    rcx = v7642;

    // 0x1429b4b44: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v7914;

    // 0x1429b4b50: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v7989;

    // 0x1429b4b5f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v7551;

    // 0x1429b4b6e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7584;

    // 0x1429b4b9c: mov rsi, r15
    rsi = v8391;

    // 0x1429b4b9f: xor rsi, rdx
    rsi = v8688;

    // 0x1429b4ba6: mov rcx, rsi
    rcx = v8699;

    // 0x1429b4bad: mov rax, rsi
    rax = v8699;

    // 0x1429b4bc1: mov r9, r8
    r9 = v8684;

    // 0x1429b4bce: mov rsi, r15
    rsi = v8391;

    // 0x1429b4bd1: xor rsi, rdx
    rsi = v8748;

    // 0x1429b4bd8: mov rcx, rsi
    rcx = v8759;

    // 0x1429b4bdf: mov r8, rsi
    r8 = v8759;

    // 0x1429b4c00: mov rdx, r9
    rdx = v8746;

    // 0x1429b4c1e: mov r12, r11
    r12 = v8395;

    // 0x1429b4c28: sub r11, rdi
    r11 = t249;

    // 0x1429b4c3a: or r9, rcx
    r9 = v8790;

    // 0x1429b4c4a: mov r10, r15
    r10 = v8391;

    // 0x1429b4c4d: xor r10, r9
    r10 = v8884;

    // 0x1429b4c54: mov rcx, r10
    rcx = v8895;

    // 0x1429b4c5b: mov r14, r10
    r14 = v8895;

    // 0x1429b4c8e: lea rcx, [rsi + r11]
    rcx = t250;

    // 0x1429b4c92: imul rcx, rdx
    rcx = v8985;

    // 0x1429b4c96: add rsi, qword ptr [rbp - 0x18]
    rsi = t251;

    // 0x1429b4c9a: sub rsi, rcx
    rsi = t252;

    // 0x1429b4cb3: mov rbx, rdx
    rbx = v9028;

    // 0x1429b4cb6: add rcx, rax
    rcx = t253;

    // 0x1429b4ccd: mov r9, rdx
    r9 = v9042;

    // 0x1429b4cd0: sub r9, rcx
    r9 = t254;

    // 0x1429b4cd3: sub r9, rsi
    r9 = v9062;

    // 0x1429b4ce0: add r10, r9
    r10 = t255;

    // 0x1429b4ce3: add rcx, rdi
    rcx = t256;

    // 0x1429b4ce6: add rcx, rsi
    rcx = v9088;

    // 0x1429b4ced: mov r8, rbx
    r8 = v9030;

    // 0x1429b4cf0: add rcx, r10
    rcx = v9096;

    // 0x1429b4d01: mov rcx, r11
    rcx = v8850;

    // 0x1429b4d04: sub rcx, rdx
    rcx = t257;

    // 0x1429b4d11: add rsi, rcx
    rsi = t258;

    // 0x1429b4d1e: mov rbx, r15
    rbx = v8391;

    // 0x1429b4d21: mov r13, r15
    r13 = v8391;

    // 0x1429b4d24: xor rbx, r10
    rbx = v9151;

    // 0x1429b4d2b: mov rcx, rbx
    rcx = v9164;

    // 0x1429b4d32: mov r9, rbx
    r9 = v9164;

    // 0x1429b4d46: mov rax, r15
    rax = v8391;

    // 0x1429b4d49: xor rax, r14
    rax = v9193;

    // 0x1429b4d50: mov rcx, rax
    rcx = v9204;

    // 0x1429b4d57: mov r15, rax
    r15 = v9204;

    // 0x1429b4d8d: mov rbx, r13
    rbx = v9155;

    // 0x1429b4d90: xor rbx, r9
    rbx = v9271;

    // 0x1429b4d97: mov rcx, rbx
    rcx = v9293;

    // 0x1429b4d9e: mov r14, rbx
    r14 = v9293;

    // 0x1429b4dc5: or rcx, r10
    rcx = v9264;

    // 0x1429b4dd5: mov r10, r13
    r10 = v9155;

    // 0x1429b4dd8: xor r10, r9
    r10 = v9376;

    // 0x1429b4ddf: mov rcx, r10
    rcx = v9387;

    // 0x1429b4de6: mov r14, r10
    r14 = v9387;

    // 0x1429b4e11: mov r9, rcx
    r9 = v9448;

    // 0x1429b4e14: mov r15, rdi
    r15 = v8393;

    // 0x1429b4e17: mov rcx, rdi
    rcx = v8393;

    // 0x1429b4e21: sub rcx, rdi
    rcx = t259;

    // 0x1429b4e24: add rcx, rdx
    rcx = t260;

    // 0x1429b4e31: add rax, rcx
    rax = t261;

    // 0x1429b4e34: imul rsi, r9
    rsi = v9143;

    // 0x1429b4e38: mov rdx, r9
    rdx = v9455;

    // 0x1429b4e3b: add rax, rsi
    rax = t262;

    // 0x1429b4e42: mov r11, r8
    r11 = v9108;

    // 0x1429b4e45: mov r13, qword ptr [rax + rdi]
    r13 = v4984;

    // 0x1429b4e49: mov rcx, rdi
    rcx = v9461;

    // 0x1429b4e61: mov rax, r10
    rax = v9533;

    // 0x1429b4e64: mov rdi, qword ptr [rbp - 0x98]
    rdi = v8625;

    // 0x1429b4e7e: sub r10, r13
    r10 = t263;

    // 0x1429b4e81: imul r10, rdx
    r10 = v9565;

    // 0x1429b4e85: mov r8, rdx
    r8 = v9493;

    // 0x1429b4e97: add r9, r13
    r9 = t264;

    // 0x1429b4e9a: add r9, r10
    r9 = t265;

    // 0x1429b4e9d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8956;

    // 0x1429b4ea1: imul rbx, rdx
    rbx = v9590;

    // 0x1429b4ea8: sub r9, rbx
    r9 = t266;

    // 0x1429b4eb1: mov r12, qword ptr [rbp - 0x10]
    r12 = v8437;

    // 0x1429b4eb9: sub r9, r14
    r9 = v9632;

    // 0x1429b4ebc: add rsi, r14
    rsi = v9648;

    // 0x1429b4ebf: mov r13, r11
    r13 = v9507;

    // 0x1429b4ec6: add rsi, r9
    rsi = v9670;

    // 0x1429b4ed3: mov rsi, qword ptr [r9 + rsi]
    rsi = v8391;

    // 0x1429b4ee5: mov r11, qword ptr [rbp - 0x88]
    r11 = v8839;

    // 0x1429b4f0f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8850;

    // 0x1429b4f13: sub rcx, r10
    rcx = t267;

    // 0x1429b4f20: add rbx, rcx
    rbx = t268;

    // 0x1429b4f23: imul rbx, r8
    rbx = v9765;

    // 0x1429b4f27: mov rcx, r15
    rcx = v9457;

    // 0x1429b4f31: sub rcx, rdi
    rcx = t269;

    // 0x1429b4f34: add r10, rcx
    r10 = t270;

    // 0x1429b4f37: sub r10, rsi
    r10 = t271;

    // 0x1429b4f3a: add r10, rbx
    r10 = t272;

    // 0x1429b4f3d: imul rax, rdx
    rax = v9728;

    // 0x1429b4f41: mov rbx, rdx
    rbx = v9618;

    // 0x1429b4f4b: sub r10, rax
    r10 = t273;

    // 0x1429b4f4e: sub r10, r9
    r10 = v9840;

    // 0x1429b4f5b: add r8, r10
    r8 = t274;

    // 0x1429b4f64: add rsi, r9
    rsi = v9874;

    // 0x1429b4f6b: mov r12, r13
    r12 = v9678;

    // 0x1429b4f72: add rsi, r8
    rsi = v9882;

    // 0x1429b4f7f: mov rax, qword ptr [rax + rsi]
    rax = v8391;

    // 0x1429b4f8a: mov r13, r15
    r13 = v9457;

    // 0x1429b4f91: sub r13, rax
    r13 = t275;

    // 0x1429b4f94: mov r15, qword ptr [rbp - 0x20]
    r15 = v8612;

    // 0x1429b4f98: mov r14, r15
    r14 = v9942;

    // 0x1429b4fc3: mov rax, rbx
    rax = v9826;

    // 0x1429b4fc6: imul rdx, rbx
    rdx = v9986;

    // 0x1429b4fea: mov r9, qword ptr [rbp - 0x10]
    r9 = v8437;

    // 0x1429b5003: sub rsi, rbx
    rsi = v10062;

    // 0x1429b500f: add rdi, rbx
    rdi = v10094;

    // 0x1429b5016: add rdi, rsi
    rdi = v10102;

    // 0x1429b5026: add rdx, rcx
    rdx = t276;

    // 0x1429b5036: sub rdx, rcx
    rdx = t277;

    // 0x1429b5043: add r10, rdx
    r10 = t278;

    // 0x1429b505e: add rsi, r10
    rsi = v10176;

    // 0x1429b506e: add rcx, r13
    rcx = t279;

    // 0x1429b507b: add rdx, rcx
    rdx = t280;

    // 0x1429b507e: imul rdx, rax
    rdx = v10215;

    // 0x1429b5092: sub rcx, rdx
    rcx = t281;

    // 0x1429b509f: add r12, rcx
    r12 = t282;

    // 0x1429b50a6: add r12, rdx
    r12 = v10223;

    // 0x1429b50b6: add rcx, r13
    rcx = t283;

    // 0x1429b50c3: add r8, rcx
    r8 = t284;

    // 0x1429b50c6: mov rax, qword ptr [rbp - 0xa8]
    rax = v9917;

    // 0x1429b50cd: mov rcx, rax
    rcx = v10301;

    // 0x1429b50e0: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9694;

    // 0x1429b50e4: mov r10, rdx
    r10 = v10322;

    // 0x1429b50e7: sub r10, rax
    r10 = v10324;

    // 0x1429b50ea: mov r15, rdx
    r15 = v10322;

    // 0x1429b50f1: mov rbx, rax
    rbx = v10301;

    // 0x1429b5111: or r15, r10
    r15 = v10352;

    // 0x1429b511e: mov rbx, r15
    rbx = v10406;

    // 0x1429b5121: xor rbx, r10
    rbx = v10413;

    // 0x1429b5128: mov rcx, rbx
    rcx = v10424;

    // 0x1429b512f: mov rdx, rbx
    rdx = v10424;

    // 0x1429b5136: shr rdx, cl
    rdx = v10439;

    // 0x1429b5140: mov r14, rdx
    r14 = v10460;

    // 0x1429b514d: mov rdx, r15
    rdx = v10406;

    // 0x1429b5150: xor r15, r10
    r15 = v10466;

    // 0x1429b5157: mov rcx, r15
    rcx = v10477;

    // 0x1429b515e: mov rbx, r15
    rbx = v10477;

    // 0x1429b5197: mov rax, rdx
    rax = v10468;

    // 0x1429b51a1: xor rax, rbx
    rax = v10553;

    // 0x1429b51a8: mov rcx, rax
    rcx = v10575;

    // 0x1429b51af: mov r15, rax
    r15 = v10575;

    // 0x1429b51b6: shr r15, cl
    r15 = v10590;

    // 0x1429b51ce: or r10, qword ptr [rbp - 0x50]
    r10 = v9493;

    // 0x1429b5202: xor rdx, rsi
    rdx = v10692;

    // 0x1429b5209: mov rcx, rdx
    rcx = v10701;

    // 0x1429b5210: mov rbx, rdx
    rbx = v10701;

    // 0x1429b523e: or rsi, rax
    rsi = v10690;

    // 0x1429b5241: or rsi, r10
    rsi = v10628;

    // 0x1429b526b: mov r15, qword ptr [rbp - 0x38]
    r15 = v9678;

    // 0x1429b5275: imul r8, rsi
    r8 = v10293;

    // 0x1429b5279: sub r8, r12
    r8 = t285;

    // 0x1429b527c: lea rax, [r12 + rbp]
    rax = t286;

    // 0x1429b5280: add rax, -0x58
    rax = t287;

    // 0x1429b529d: add rax, r13
    rax = t288;

    // 0x1429b52aa: add rcx, rax
    rcx = t289;

    // 0x1429b52be: mov rbx, qword ptr [rbp - 0x48]
    rbx = v8956;

    // 0x1429b52c2: imul rcx, rbx
    rcx = v10943;

    // 0x1429b52c6: sub rdx, rcx
    rdx = t290;

    // 0x1429b52d3: add rax, rdx
    rax = t291;

    // 0x1429b52da: add rax, rcx
    rax = v10970;

    // 0x1429b52ea: add rdx, r13
    rdx = t292;

    // 0x1429b52f7: add rcx, rdx
    rcx = t293;

    // 0x1429b52fa: imul rcx, rsi
    rcx = v11023;

    // 0x1429b5331: mov r13, r15
    r13 = v10872;

    // 0x1429b5341: sub rcx, rax
    rcx = t294;

    // 0x1429b5344: add rax, rbp
    rax = t295;

    // 0x1429b5347: add rax, -0x58
    rax = t296;

    // 0x1429b535f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8441;

    // 0x1429b5363: sub rcx, r8
    rcx = t297;

    // 0x1429b5370: add rax, rcx
    rax = t298;

    // 0x1429b5373: mov cl, byte ptr [rbp - 1]
    rcx = t299;

    // 0x1429b5376: or cl, r13b
    rcx = t299;

    // 0x1429b537c: imul rax, rcx
    rax = v11186;

    // 0x1429b5380: add r8, qword ptr [rbp - 0x90]
    r8 = t300;

    // 0x1429b5387: add r8, rax
    r8 = t301;

    // 0x1429b5397: mov rax, qword ptr [rbp - 0x68]
    rax = v10043;

    // 0x1429b53ab: imul rdi, rcx
    rdi = v11246;

    // 0x1429b53b3: mov r11, qword ptr [rbp - 0x80]
    r11 = v9155;

    // 0x1429b53b7: mov rsi, r11
    rsi = v11266;

    // 0x1429b53c8: mov rax, rsi
    rax = v11270;

    // 0x1429b53ce: mov rcx, rax
    rcx = v11281;

    // 0x1429b53f2: mov r15, r11
    r15 = v11266;

    // 0x1429b5404: add rax, rcx
    rax = v11286;

    // 0x1429b5411: add rdi, rdi
    rdi = v11369;

    // 0x1429b5419: lea rcx, [rax + rsi]
    rcx = v11384;

    // 0x1429b541d: mov r10, rcx
    r10 = v11386;

    // 0x1429b5420: sub rcx, rdi
    rcx = v11386;

    // 0x1429b5426: mov r14, rax
    r14 = v11351;

    // 0x1429b5475: mov rdx, r11
    rdx = v11266;

    // 0x1429b5478: xor rdx, rax
    rdx = v11521;

    // 0x1429b547f: mov rcx, rdx
    rcx = v11532;

    // 0x1429b5486: mov rsi, rdx
    rsi = v11532;

    // 0x1429b548d: shr rsi, cl
    rsi = v11547;

    // 0x1429b549b: mov r13, rsi
    r13 = v11572;

    // 0x1429b54ac: mov r9, qword ptr [rbp - 0x40]
    r9 = v9694;

    // 0x1429b54b0: mov rax, r9
    rax = v11594;

    // 0x1429b54b3: xor rax, rsi
    rax = v11592;

    // 0x1429b54ba: mov rcx, rax
    rcx = v11605;

    // 0x1429b54c1: mov rdx, rax
    rdx = v11605;

    // 0x1429b54d8: mov r10, r9
    r10 = v11594;

    // 0x1429b54db: xor r10, rdi
    r10 = v11641;

    // 0x1429b54e2: mov rcx, r10
    rcx = v11652;

    // 0x1429b54e9: mov rax, r10
    rax = v11652;

    // 0x1429b550b: mov rdi, r9
    rdi = v11594;

    // 0x1429b550e: xor rdi, rsi
    rdi = v11703;

    // 0x1429b5515: mov rcx, rdi
    rcx = v11714;

    // 0x1429b551c: mov r10, rdi
    r10 = v11714;

    // 0x1429b5557: imul rdi, rbx
    rdi = v11781;

    // 0x1429b556a: mov rcx, qword ptr [rcx + r8]
    rcx = v4984;

    // 0x1429b5582: mov r8, r9
    r8 = v11594;

    // 0x1429b5585: mov r11, r9
    r11 = v11594;

    // 0x1429b5588: xor r8, rsi
    r8 = v11824;

    // 0x1429b558f: mov rcx, r8
    rcx = v11837;

    // 0x1429b5596: mov r10, r8
    r10 = v11837;

    // 0x1429b55cb: mov r9, rsi
    r9 = v11914;

    // 0x1429b55d8: mov r8, r11
    r8 = v11828;

    // 0x1429b55db: xor r8, rsi
    r8 = v11918;

    // 0x1429b55e2: mov rcx, r8
    rcx = v11929;

    // 0x1429b55e9: mov r10, r8
    r10 = v11929;

    // 0x1429b5608: mov rax, r10
    rax = v11987;

    // 0x1429b5625: mov rsi, r15
    rsi = v11334;

    // 0x1429b5628: xor rsi, rax
    rsi = v12025;

    // 0x1429b562f: mov rcx, rsi
    rcx = v12036;

    // 0x1429b5636: mov rdx, rsi
    rdx = v12036;

    // 0x1429b5644: add r8, rdi
    r8 = v11789;

    // 0x1429b5658: mov rsi, r15
    rsi = v11334;

    // 0x1429b565b: xor rsi, rax
    rsi = v12088;

    // 0x1429b5662: mov rcx, rsi
    rcx = v12099;

    // 0x1429b5669: mov rdi, rsi
    rdi = v12099;

    // 0x1429b567a: mov rax, qword ptr [rbp - 0x88]
    rax = v8839;

    // 0x1429b5681: mov r9, qword ptr [rbp - 0x10]
    r9 = v8437;

    // 0x1429b56c3: mov rdi, r15
    rdi = v11334;

    // 0x1429b56c6: xor rdi, rsi
    rdi = v12211;

    // 0x1429b56cd: mov rcx, rdi
    rcx = v12222;

    // 0x1429b56d4: mov rbx, rdi
    rbx = v12222;

    // 0x1429b570f: mov rbx, r15
    rbx = v11334;

    // 0x1429b5712: mov r11, r15
    r11 = v11334;

    // 0x1429b5715: xor rbx, rsi
    rbx = v12305;

    // 0x1429b571c: mov rcx, rbx
    rcx = v12318;

    // 0x1429b5723: mov r15, rbx
    r15 = v12318;

    // 0x1429b5755: mov r9, rcx
    r9 = v12389;

    // 0x1429b5762: mov rdi, r11
    rdi = v12309;

    // 0x1429b5765: xor rdi, rsi
    rdi = v12398;

    // 0x1429b576c: mov rcx, rdi
    rcx = v12409;

    // 0x1429b5773: mov r11, rdi
    r11 = v12409;

    // 0x1429b5780: mov r12, r9
    r12 = v12438;

    // 0x1429b5798: lea rbx, [r8 + r10]
    rbx = v12069;

    // 0x1429b579c: mov rdx, r11
    rdx = v12469;

    // 0x1429b57ac: mov rdi, qword ptr [rbp - 0x70]
    rdi = v9509;

    // 0x1429b57b0: mov r15, rdi
    r15 = v12501;

    // 0x1429b57b3: xor r15, rsi
    r15 = t302;

    // 0x1429b57b6: imul r15, rsi
    r15 = t303;

    // 0x1429b57ba: mov rcx, r15
    rcx = v12512;

    // 0x1429b57bd: shr rcx, 0x3c
    rcx = t304;

    // 0x1429b57c1: mov rax, r15
    rax = v12512;

    // 0x1429b57c4: shr rax, 0x20
    rax = t305;

    // 0x1429b57c8: shr rax, cl
    rax = t306;

    // 0x1429b57d8: xor rax, r15
    rax = t307;

    // 0x1429b57db: imul rax, rsi
    rax = t308;

    // 0x1429b57e9: mov r15, rdi
    r15 = v12501;

    // 0x1429b57ec: xor r15, rsi
    r15 = t309;

    // 0x1429b57ef: imul r15, rsi
    r15 = t310;

    // 0x1429b57f3: mov rcx, r15
    rcx = v12573;

    // 0x1429b57f6: shr rcx, 0x3c
    rcx = t311;

    // 0x1429b57fa: mov rdx, r15
    rdx = v12573;

    // 0x1429b57fd: shr rdx, 0x20
    rdx = t312;

    // 0x1429b5801: shr rdx, cl
    rdx = t313;

    // 0x1429b5804: xor rdx, r15
    rdx = t314;

    // 0x1429b5807: imul rdx, rsi
    rdx = t315;

    // 0x1429b580b: xor rax, rdx
    rax = t316;

    // 0x1429b5818: xor rsi, rax
    rsi = t317;

    // 0x1429b5825: mov r15, rdi
    r15 = v12501;

    // 0x1429b5828: xor r15, rax
    r15 = t318;

    // 0x1429b582b: imul r15, rax
    r15 = t319;

    // 0x1429b582f: mov rcx, r15
    rcx = v12640;

    // 0x1429b5832: shr rcx, 0x3c
    rcx = t320;

    // 0x1429b5836: mov r13, r15
    r13 = v12640;

    // 0x1429b5839: shr r13, 0x20
    r13 = t321;

    // 0x1429b583d: shr r13, cl
    r13 = t322;

    // 0x1429b5840: xor r13, r15
    r13 = t323;

    // 0x1429b5843: imul r13, rax
    r13 = t324;

    // 0x1429b5847: xor r13, rdx
    r13 = t325;

    // 0x1429b5854: xor rax, r13
    rax = t326;

    // 0x1429b5861: xor rdi, r15
    rdi = t327;

    // 0x1429b5864: imul rdi, r15
    rdi = t328;

    // 0x1429b5868: mov rcx, rdi
    rcx = v12705;

    // 0x1429b586b: shr rcx, 0x3c
    rcx = t329;

    // 0x1429b586f: mov r13, rdi
    r13 = v12705;

    // 0x1429b5872: shr r13, 0x20
    r13 = t330;

    // 0x1429b5876: shr r13, cl
    r13 = t331;

    // 0x1429b5879: or rax, rsi
    rax = t332;

    // 0x1429b587c: xor r13, rdi
    r13 = t333;

    // 0x1429b587f: imul r13, r15
    r13 = t334;

    // 0x1429b5883: xor r13, rdx
    r13 = t335;

    // 0x1429b5890: xor rcx, r13
    rcx = t336;

    // 0x1429b5897: or rcx, rax
    rcx = t337;

    // 0x1429b589f: setne cl
    rcx = t338;

    // 0x1429b58a2: add r10, r9
    r10 = v12768;

    // 0x1429b58af: sub rdx, r10
    rdx = v12791;

    // 0x1429b58b5: mov r11, qword ptr [rbp - 0x38]
    r11 = v9678;

    // 0x1429b58c4: mov rax, qword ptr [rbp - 0xf0]
    rax = v10757;

    // 0x1429b58cb: or rax, qword ptr [rbp - 0xf8]
    rax = v10533;

    // 0x1429b58e2: mov r15, qword ptr [rbp - 0xa0]
    r15 = v10468;

    // 0x1429b58e9: xor r15, rsi
    r15 = v12851;

    // 0x1429b58f0: mov rcx, r15
    rcx = v12862;

    // 0x1429b58f7: mov rdi, r15
    rdi = v12862;

    // 0x1429b5904: mov r12, qword ptr [rbp - 0x28]
    r12 = v10677;

    // 0x1429b591d: mov rcx, rdi
    rcx = v12913;

    // 0x1429b5923: sub rcx, r9
    rcx = v12933;

    // 0x1429b5926: sub rcx, rdx
    rcx = v12941;

    // 0x1429b5936: mov rdi, qword ptr [rbp - 0x50]
    rdi = v9493;

    // 0x1429b5947: mov r15, qword ptr [rbp - 0x80]
    r15 = v9155;

    // 0x1429b594b: xor r15, rsi
    r15 = v12976;

    // 0x1429b5952: mov rcx, r15
    rcx = v12987;

    // 0x1429b5959: mov r11, r15
    r11 = v12987;

    // 0x1429b5972: mov rcx, r11
    rcx = v13027;

    // 0x1429b5978: sub rcx, r9
    rcx = v13047;

    // 0x1429b597f: mov rbx, r12
    rbx = v12895;

    // 0x1429b5982: sub rcx, rdx
    rcx = v13055;

    // 0x1429b5985: sub rcx, rax
    rcx = v13069;

    // 0x1429b599c: add r8, r10
    r8 = v13095;

    // 0x1429b599f: add r8, rdx
    r8 = v13103;

    // 0x1429b59a2: add r8, rax
    r8 = v13111;

    // 0x1429b59b2: mov r9, qword ptr [rbp - 0x88]
    r9 = v8839;

    // 0x1429b59c2: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9694;

    // 0x1429b59d1: add rax, rsi
    rax = v13129;

    // 0x1429b59d8: mov r8, qword ptr [rbp - 0x108]
    r8 = v8573;

    // 0x1429b59df: sub r8, rdx
    r8 = v13199;

    // 0x1429b59e2: mov r11, qword ptr [rbp - 0x18]
    r11 = v11958;

    // 0x1429b59e6: or r11, qword ptr [rbp - 0x48]
    r11 = v8956;

    // 0x1429b59ea: mov rcx, r11
    rcx = v13211;

    // 0x1429b59ed: imul rcx, r8
    rcx = v13201;

    // 0x1429b59f1: mov r13, qword ptr [rbp - 0xd8]
    r13 = v11809;

    // 0x1429b59f8: mov rsi, r13
    rsi = v13224;

    // 0x1429b59fb: sub rsi, rdx
    rsi = v13226;

    // 0x1429b59fe: add rdx, rcx
    rdx = v13220;

    // 0x1429b5a01: sub rsi, rcx
    rsi = t339;

    // 0x1429b5a07: mov r12, qword ptr [rbp - 0x20]
    r12 = v12143;

    // 0x1429b5a0f: add rdx, rsi
    rdx = v13236;

    // 0x1429b5a12: sub r8, rsi
    r8 = v13252;

    // 0x1429b5a15: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12811;

    // 0x1429b5a19: or rcx, rdi
    rcx = v12969;

    // 0x1429b5a1c: mov rsi, rcx
    rsi = v13284;

    // 0x1429b5a1f: mov rax, qword ptr [rbp - 0x30]
    rax = v12438;

    // 0x1429b5a23: or rsi, rax
    rsi = v13293;

    // 0x1429b5a26: or rsi, rbx
    rsi = v13067;

    // 0x1429b5a31: add rsi, rdx
    rsi = v13266;

    // 0x1429b5a41: mov r8, qword ptr [rbp - 0x110]
    r8 = v8586;

    // 0x1429b5a48: sub r8, rdx
    r8 = t340;

    // 0x1429b5a55: add rdi, r8
    rdi = t341;

    // 0x1429b5a58: mov r8, r11
    r8 = v13211;

    // 0x1429b5a5b: imul r8, rdi
    r8 = v13353;

    // 0x1429b5a6c: add r10, qword ptr [rbp - 0x90]
    r10 = t342;

    // 0x1429b5a73: sub r10, rdx
    r10 = t343;

    // 0x1429b5a76: sub r10, r8
    r10 = t344;

    // 0x1429b5a83: add r15, r10
    r15 = t345;

    // 0x1429b5a86: sub rdi, r8
    rdi = t346;

    // 0x1429b5a89: add r8, rdx
    r8 = t347;

    // 0x1429b5a8c: mov rdx, rax
    rdx = v13293;

    // 0x1429b5a8f: or rdx, r12
    rdx = v13260;

    // 0x1429b5a96: sub rdi, r15
    rdi = v13410;

    // 0x1429b5a99: add r8, r15
    r8 = v13418;

    // 0x1429b5aa6: add r10, r8
    r10 = t348;

    // 0x1429b5aa9: or rcx, rbx
    rcx = v13067;

    // 0x1429b5ab0: add r10, rdi
    r10 = v13457;

    // 0x1429b5ab3: mov r12, qword ptr [rbp - 0xc8]
    r12 = v12285;

    // 0x1429b5ac1: mov r15, qword ptr [rbp - 0x118]
    r15 = v8599;

    // 0x1429b5ac8: sub r15, r13
    r15 = t349;

    // 0x1429b5ad1: mov r8b, byte ptr [rbp - 1]
    r8 = t350;

    // 0x1429b5adf: mov r12, qword ptr [rbp - 0x100]
    r12 = v8272;

    // 0x1429b5ae6: mov rbx, qword ptr [rbp - 0x78]
    rbx = v13180;

    // 0x1429b5b06: or rsi, rcx
    rsi = v13576;

    // 0x1429b5b09: imul rsi, r15
    rsi = v13495;

    // 0x1429b5b0d: add rsi, r13
    rsi = t351;

    // 0x1429b5b22: mov rdi, qword ptr [rbp - 0x40]
    rdi = v9694;

    // 0x1429b5b43: or rsi, rdi
    rsi = v13653;

    // 0x1429b5b46: mov r15, qword ptr [rbp - 0x120]
    r15 = v8638;

    // 0x1429b5b4d: sub r15, rsi
    r15 = v13667;

    // 0x1429b5b50: mov rdi, r11
    rdi = v13211;

    // 0x1429b5b53: imul rdi, r15
    rdi = v13669;

    // 0x1429b5b64: sub r8, rsi
    r8 = v13685;

    // 0x1429b5b77: add rsi, rdi
    rsi = v13679;

    // 0x1429b5b7a: mov r8, r15
    r8 = v13669;

    // 0x1429b5b84: add rsi, r10
    rsi = v13718;

    // 0x1429b5b87: sub r8, r10
    r8 = v13728;

    // 0x1429b5b8e: add r8, rsi
    r8 = v13740;

    // 0x1429b5ba6: mov r10, qword ptr [rbp - 0x80]
    r10 = v9155;

    // 0x1429b5bba: mov r8, r11
    r8 = v13211;

    // 0x1429b5bbd: imul r8, r10
    r8 = v13800;

    // 0x1429b5bd1: sub r10, r14
    r10 = v13838;

    // 0x1429b5bd4: add r14, rsi
    r14 = v13814;

    // 0x1429b5be8: add rsi, r10
    rsi = v13876;

    // 0x1429b5c00: mov r8, qword ptr [rbp - 0x128]
    r8 = v8651;

    // 0x1429b5c07: mov r9, qword ptr [rbp - 0xa8]
    r9 = v9917;

    // 0x1429b5c0e: sub r8, r9
    r8 = v13908;

    // 0x1429b5c15: sub rsi, r9
    rsi = v13901;

    // 0x1429b5c18: sub rsi, r11
    rsi = v13924;

    // 0x1429b5c30: mov rsi, r8
    rsi = v13912;

    // 0x1429b5c33: sub rsi, r11
    rsi = v13956;

    // 0x1429b5c36: add rdx, rdi
    rdx = v13950;

    // 0x1429b5c39: sub rsi, rdi
    rsi = v13958;

    // 0x1429b5c40: add rsi, rdx
    rsi = v13966;

    // 0x1429b5c4b: mov r15, qword ptr [rbp - 0xb0]
    r15 = v8560;

    // 0x1429b5c52: mov rax, r15
    rax = v14005;

    // 0x1429b5c58: mov rsi, rax
    rsi = v14009;

    // 0x1429b5c5b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v11572;

    // 0x1429b5c74: sub rsi, rdx
    rsi = v14021;

    // 0x1429b5c77: add rdx, rcx
    rdx = v14019;

    // 0x1429b5c87: mov r13, qword ptr [rbp - 0x30]
    r13 = v12438;

    // 0x1429b5c99: mov r11, qword ptr [rbp - 0xa0]
    r11 = v10468;

    // 0x1429b5ca0: mov r10, r11
    r10 = v14077;

    // 0x1429b5ca3: xor r10, r9
    r10 = v14075;

    // 0x1429b5caa: mov rcx, r10
    rcx = v14088;

    // 0x1429b5cb1: mov rdi, r10
    rdi = v14088;

    // 0x1429b5cbb: add rdx, r8
    rdx = v14051;

    // 0x1429b5cbe: sub rsi, r8
    rsi = v14043;

    // 0x1429b5cd2: mov r10, r11
    r10 = v14077;

    // 0x1429b5cd5: xor r10, r8
    r10 = v14144;

    // 0x1429b5cdc: mov rcx, r10
    rcx = v14155;

    // 0x1429b5ce3: mov r9, r10
    r9 = v14155;

    // 0x1429b5d11: mov r8, rdi
    r8 = v14213;

    // 0x1429b5d21: mov r10, qword ptr [rbp - 0x90]
    r10 = v9457;

    // 0x1429b5d28: lea r9, [rdi + r10]
    r9 = t352;

    // 0x1429b5d2c: and r9, rcx
    r9 = t353;

    // 0x1429b5d3c: mov r14, qword ptr [rbp - 0x10]
    r14 = v12811;

    // 0x1429b5d44: sub rsi, rcx
    rsi = v14125;

    // 0x1429b5d47: shr r10, 0x23
    r10 = t354;

    // 0x1429b5d52: adc edi, r10d
    rdi = t355;

    // 0x1429b5d55: shl rdi, 0x23
    rdi = t356;

    // 0x1429b5d59: add rdi, r9
    rdi = t357;

    // 0x1429b5d5c: add rdi, rsi
    rdi = t358;

    // 0x1429b5d69: add r8, rdi
    r8 = t359;

    // 0x1429b5d6c: mov r10, qword ptr [rbp - 0x28]
    r10 = v13067;

    // 0x1429b5d74: sub rsi, r8
    rsi = v14259;

    // 0x1429b5d84: mov rsi, r15
    rsi = v14005;

    // 0x1429b5d8a: add rdx, rcx
    rdx = v14357;

    // 0x1429b5d8d: add rdx, r8
    rdx = v14365;

    // 0x1429b5d9d: mov r15, qword ptr [rbp - 0x50]
    r15 = v12969;

    // 0x1429b5da5: add rcx, rdi
    rcx = v14383;

    // 0x1429b5dbe: mov r11, qword ptr [rbp - 0x98]
    r11 = v8625;

    // 0x1429b5dc9: mov rdi, rsi
    rdi = v14355;

    // 0x1429b5dcc: add rdx, rcx
    rdx = v14424;

    // 0x1429b5de4: sub rcx, rsi
    rcx = v14418;

    // 0x1429b5df1: add rdx, rcx
    rdx = v14466;

    // 0x1429b5e02: add rsi, rcx
    rsi = v14478;

    // 0x1429b5e0f: add rcx, rsi
    rcx = v14490;

    // 0x1429b5e16: add rcx, rdx
    rcx = v14492;

    // 0x1429b5e21: mov rsi, qword ptr [rbp - 0x68]
    rsi = v11987;

    // 0x1429b5e25: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v12469;

    // 0x1429b5e43: sub rax, rcx
    rax = v14549;

    // 0x1429b5e56: add rsi, rcx
    rsi = v14575;

    // 0x1429b5e6a: add rax, rdx
    rax = v14593;

    // 0x1429b5e98: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8956;

    // 0x1429b5e9c: imul rax, rcx
    rax = v14653;

    // 0x1429b5eaa: imul rdx, rcx
    rdx = v14661;

    // 0x1429b5ec0: sub rdx, rcx
    rdx = v14663;

    // 0x1429b5ed5: sub rdx, rsi
    rdx = v14681;

    // 0x1429b5ee9: sub rdx, rdi
    rdx = v14703;

    // 0x1429b5efd: sub rdx, r8
    rdx = v14725;

    // 0x1429b5f11: sub rdx, r9
    rdx = v14747;

    // 0x1429b5f28: add rax, rcx
    rax = v14791;

    // 0x1429b5f2b: add rax, rsi
    rax = v14799;

    // 0x1429b5f2e: add rax, rdi
    rax = v14807;

    // 0x1429b5f31: add rax, r8
    rax = v14815;

    // 0x1429b5f34: add rax, r9
    rax = v14823;

    // 0x1429b5f37: add rax, r10
    rax = v14831;

    // 0x1429b5f51: pop rbp
    rbp = v7636;

    // 0x1423b6ea4: mov rbp, rsp
    rbp = v14878;

    // 0x1423b6eae: mov r13, qword ptr [r12 + 0x198]
    r13 = v14397;

    // 0x1423b6ed5: mov rsi, rdx
    rsi = v14928;

    // 0x1423b6ed8: mov r9, qword ptr [r12 + 0xc0]
    r9 = v7989;

    // 0x1423b6f0d: mov rcx, rdx
    rcx = v14970;

    // 0x1423b6f10: or rcx, rsi
    rcx = v14930;

    // 0x1423b6f13: mov rbx, rsi
    rbx = v14930;

    // 0x1423b6f24: mov rdx, rax
    rdx = v15005;

    // 0x1423b6f2a: mov rsi, rdx
    rsi = v15009;

    // 0x1423b6f44: add r10, rdi
    r10 = v15041;

    // 0x1423b6f58: mov rdi, rsi
    rdi = v15070;

    // 0x1423b6f90: mov rcx, qword ptr [r12 + 0x30]
    rcx = v13476;

    // 0x1423b6f95: add rcx, rdx
    rcx = t360;

    // 0x1423b6f9f: add rdx, qword ptr [r12 + 0xf8]
    rdx = t361;

    // 0x1423b6fb1: mov r10, r9
    r10 = v14932;

    // 0x1423b6fbb: add r11, rsi
    r11 = v15171;

    // 0x1423b6fe6: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v7914;

    // 0x1423b701e: imul r9, rdi
    r9 = v15273;

    // 0x1423b7032: imul r14, r8
    r14 = v15312;

    // 0x1423b7036: mov r11, qword ptr [r12 + 0xf0]
    r11 = v13880;

    // 0x1423b703e: mov rcx, r11
    rcx = v15324;

    // 0x1423b704f: mov rax, rcx
    rax = v15328;

    // 0x1423b7055: mov rsi, rax
    rsi = v15339;

    // 0x1423b7096: add rax, rsi
    rax = v15344;

    // 0x1423b709b: mov rcx, rax
    rcx = v15426;

    // 0x1423b70af: add rcx, rcx
    rcx = v15467;

    // 0x1423b70b8: lea rsi, [rax + r14]
    rsi = v15482;

    // 0x1423b70cc: add rcx, rax
    rcx = v15426;

    // 0x1423b7114: mov rbx, rdx
    rbx = v15603;

    // 0x1423b7128: mov r9, r11
    r9 = v15324;

    // 0x1423b712b: xor r9, rsi
    r9 = v15648;

    // 0x1423b7132: mov rcx, r9
    rcx = v15659;

    // 0x1423b7139: mov rdx, r9
    rdx = v15659;

    // 0x1423b7161: mov rsi, r11
    rsi = v15324;

    // 0x1423b7164: mov r14, r11
    r14 = v15324;

    // 0x1423b7167: xor rsi, rax
    rsi = v15709;

    // 0x1423b716e: mov rcx, rsi
    rcx = v15722;

    // 0x1423b7175: mov r9, rsi
    r9 = v15722;

    // 0x1423b7182: mov r11, r9
    r11 = v15751;

    // 0x1423b718f: mov r10, r14
    r10 = v15713;

    // 0x1423b7192: xor r10, r9
    r10 = v15760;

    // 0x1423b7199: mov rcx, r10
    rcx = v15771;

    // 0x1423b71a0: mov rsi, r10
    rsi = v15771;

    // 0x1423b71c2: mov r9, r14
    r9 = v15713;

    // 0x1423b71c5: xor r9, rax
    r9 = v15822;

    // 0x1423b71cc: mov rcx, r9
    rcx = v15833;

    // 0x1423b71d3: mov r10, r9
    r10 = v15833;

    // 0x1423b7201: imul r15, r8
    r15 = v15690;

    // 0x1423b7239: mov r10, r14
    r10 = v15713;

    // 0x1423b723c: xor r10, r9
    r10 = v15965;

    // 0x1423b7243: mov rcx, r10
    rcx = v15976;

    // 0x1423b724a: mov r11, r10
    r11 = v15976;

    // 0x1423b7275: mov rbx, rcx
    rbx = v16037;

    // 0x1423b7289: mov r9, r14
    r9 = v15713;

    // 0x1423b728c: xor r9, rsi
    r9 = v16057;

    // 0x1423b7293: mov rcx, r9
    rcx = v16068;

    // 0x1423b729a: mov rdx, r9
    rdx = v16068;

    // 0x1423b72b1: mov r11, r14
    r11 = v15713;

    // 0x1423b72b4: xor r11, r10
    r11 = v16104;

    // 0x1423b72bb: mov rcx, r11
    rcx = v16115;

    // 0x1423b72c2: mov r9, r11
    r9 = v16115;

    // 0x1423b72e4: mov r10, r14
    r10 = v15713;

    // 0x1423b72e7: xor r10, rsi
    r10 = v16166;

    // 0x1423b72ee: mov rcx, r10
    rcx = v16177;

    // 0x1423b72f5: mov r11, r10
    r11 = v16177;

    // 0x1423b72fc: shr r11, cl
    r11 = v16192;

    // 0x1423b7336: sub rsi, rax
    rsi = v16255;

    // 0x1423b7344: imul rsi, r10
    rsi = v16257;

    // 0x1423b7358: mov r10, r14
    r10 = v15713;

    // 0x1423b7362: xor r10, r9
    r10 = v16291;

    // 0x1423b7369: mov rcx, r10
    rcx = v16313;

    // 0x1423b7370: mov r11, r10
    r11 = v16313;

    // 0x1423b739a: mov r11, rdi
    r11 = v16384;

    // 0x1423b73a7: mov r9, r14
    r9 = v15713;

    // 0x1423b73aa: xor r9, rdi
    r9 = v16388;

    // 0x1423b73b1: mov rcx, r9
    rcx = v16399;

    // 0x1423b73b8: mov r10, r9
    r10 = v16399;

    // 0x1423b73bf: shr r10, cl
    r10 = v16414;

    // 0x1423b73d6: add rsi, rax
    rsi = v16278;

    // 0x1423b73ed: add rax, rsi
    rax = v16466;

    // 0x1423b73f0: mov r14, rax
    r14 = v16496;

    // 0x1423b73f3: mov rax, qword ptr [r12 + 0x158]
    rax = v7639;

    // 0x1423b7405: mov rsi, rax
    rsi = v16506;

    // 0x1423b7408: mov r10, rax
    r10 = v16506;

    // 0x1423b740b: xor rsi, rdx
    rsi = t362;

    // 0x1423b740e: imul rsi, rdx
    rsi = t363;

    // 0x1423b7412: mov rcx, rsi
    rcx = v16521;

    // 0x1423b7415: shr rcx, 0x3c
    rcx = t364;

    // 0x1423b7419: mov rax, rsi
    rax = v16521;

    // 0x1423b741c: shr rax, 0x20
    rax = t365;

    // 0x1423b7420: shr rax, cl
    rax = t366;

    // 0x1423b742d: mov r9, r10
    r9 = v16512;

    // 0x1423b7430: mov r11, r10
    r11 = v16512;

    // 0x1423b7433: xor r9, rdi
    r9 = t367;

    // 0x1423b7436: imul r9, rdi
    r9 = t368;

    // 0x1423b743a: mov rcx, r9
    rcx = v16563;

    // 0x1423b743d: shr rcx, 0x3c
    rcx = t369;

    // 0x1423b7441: mov r10, r9
    r10 = v16563;

    // 0x1423b7444: shr r10, 0x20
    r10 = t370;

    // 0x1423b7448: shr r10, cl
    r10 = t371;

    // 0x1423b744b: xor rax, rsi
    rax = t372;

    // 0x1423b744e: imul rax, rdx
    rax = t373;

    // 0x1423b7452: xor r10, r9
    r10 = t374;

    // 0x1423b7455: imul r10, rdi
    r10 = t375;

    // 0x1423b7459: xor r10, rax
    r10 = t376;

    // 0x1423b7466: xor rdx, r10
    rdx = t377;

    // 0x1423b7473: mov rdi, r11
    rdi = v16554;

    // 0x1423b7476: xor rdi, rsi
    rdi = t378;

    // 0x1423b7479: imul rdi, rsi
    rdi = t379;

    // 0x1423b747d: mov rcx, rdi
    rcx = v16641;

    // 0x1423b7480: shr rcx, 0x3c
    rcx = t380;

    // 0x1423b7484: mov r9, rdi
    r9 = v16641;

    // 0x1423b7487: shr r9, 0x20
    r9 = t381;

    // 0x1423b748b: shr r9, cl
    r9 = t382;

    // 0x1423b748e: xor r9, rdi
    r9 = t383;

    // 0x1423b7491: imul r9, rsi
    r9 = t384;

    // 0x1423b7495: xor r9, rax
    r9 = t385;

    // 0x1423b74a2: xor rcx, r9
    rcx = t386;

    // 0x1423b74bf: imul rdi, rsi
    rdi = v16708;

    // 0x1423b74c3: mov r10, rdi
    r10 = v16729;

    // 0x1423b74c6: or rcx, rdx
    rcx = t387;

    // 0x1423b74c9: sete dl
    rdx = t388;

    // 0x1423b74dd: mov rdi, r11
    rdi = v16554;

    // 0x1423b74e0: xor rdi, rsi
    rdi = t389;

    // 0x1423b74e3: imul rdi, rsi
    rdi = t390;

    // 0x1423b74e7: mov rcx, rdi
    rcx = v16766;

    // 0x1423b74ea: shr rcx, 0x3c
    rcx = t391;

    // 0x1423b74ee: mov r9, rdi
    r9 = v16766;

    // 0x1423b74f1: shr r9, 0x20
    r9 = t392;

    // 0x1423b74f5: shr r9, cl
    r9 = t393;

    // 0x1423b74f8: and dl, r8b
    rdx = t394;

    // 0x1423b74fb: xor r9, rdi
    r9 = t395;

    // 0x1423b74fe: imul r9, rsi
    r9 = t396;

    // 0x1423b7502: xor r9, rax
    r9 = t397;

    // 0x1423b7517: sete sil
    rsi = t398;

    // 0x1423b751b: movzx ecx, dl
    rcx = t399;

    // 0x1423b751e: and esi, ecx
    rsi = t400;

    // 0x1423b7520: mov rdi, rsi
    rdi = v16839;

    // 0x1423b7531: mov rsi, r11
    rsi = v16554;

    // 0x1423b7534: xor rsi, rdx
    rsi = t401;

    // 0x1423b7537: imul rsi, rdx
    rsi = t402;

    // 0x1423b753b: mov rcx, rsi
    rcx = v16870;

    // 0x1423b753e: shr rcx, 0x3c
    rcx = t403;

    // 0x1423b7542: mov r8, rsi
    r8 = v16870;

    // 0x1423b7545: shr r8, 0x20
    r8 = t404;

    // 0x1423b7549: shr r8, cl
    r8 = t405;

    // 0x1423b754c: xor r8, rsi
    r8 = t406;

    // 0x1423b754f: imul r8, rdx
    r8 = t407;

    // 0x1423b7553: xor r8, rax
    r8 = t408;

    // 0x1423b7556: sub r8, r14
    r8 = t409;

    // 0x1423b7559: mov rbx, r14
    rbx = v16504;

    // 0x1423b7560: sub r8, r10
    r8 = t410;

    // 0x1423b7563: mov r15, r10
    r15 = v16733;

    // 0x1423b7574: add r11, r8
    r11 = t411;

    // 0x1423b7577: mov r8, qword ptr [r12 + 0x50]
    r8 = v7651;

    // 0x1423b7586: mov rsi, r8
    rsi = v16969;

    // 0x1423b7589: xor rsi, rax
    rsi = t412;

    // 0x1423b758c: imul rsi, rax
    rsi = t413;

    // 0x1423b7590: mov rcx, rsi
    rcx = v16982;

    // 0x1423b7593: shr rcx, 0x3c
    rcx = t414;

    // 0x1423b7597: mov rdx, rsi
    rdx = v16982;

    // 0x1423b759a: shr rdx, 0x20
    rdx = t415;

    // 0x1423b759e: shr rdx, cl
    rdx = t416;

    // 0x1423b75a1: xor rdx, rsi
    rdx = t417;

    // 0x1423b75ae: mov r10, r8
    r10 = v16969;

    // 0x1423b75b1: xor r10, r9
    r10 = t418;

    // 0x1423b75b4: imul r10, r9
    r10 = t419;

    // 0x1423b75b8: mov rcx, r10
    rcx = v17029;

    // 0x1423b75bb: shr rcx, 0x3c
    rcx = t420;

    // 0x1423b75bf: mov rsi, r10
    rsi = v17029;

    // 0x1423b75c2: shr rsi, 0x20
    rsi = t421;

    // 0x1423b75c6: shr rsi, cl
    rsi = t422;

    // 0x1423b75c9: imul rdx, rax
    rdx = t423;

    // 0x1423b75cd: xor rsi, r10
    rsi = t424;

    // 0x1423b75d0: imul rsi, r9
    rsi = t425;

    // 0x1423b75d4: xor rsi, rdx
    rsi = t426;

    // 0x1423b75e1: mov r9, r8
    r9 = v16969;

    // 0x1423b75e4: xor r9, rax
    r9 = t427;

    // 0x1423b75e7: imul r9, rax
    r9 = t428;

    // 0x1423b75eb: mov rcx, r9
    rcx = v17091;

    // 0x1423b75ee: shr rcx, 0x3c
    rcx = t429;

    // 0x1423b75f2: mov r10, r9
    r10 = v17091;

    // 0x1423b75f5: shr r10, 0x20
    r10 = t430;

    // 0x1423b75f9: shr r10, cl
    r10 = t431;

    // 0x1423b7606: xor rcx, rsi
    rcx = t432;

    // 0x1423b7609: xor r10, r9
    r10 = t433;

    // 0x1423b760c: imul r10, rax
    r10 = t434;

    // 0x1423b7610: xor r10, rdx
    r10 = t435;

    // 0x1423b761d: xor rax, r10
    rax = t436;

    // 0x1423b7620: or rax, rcx
    rax = t437;

    // 0x1423b762d: mov r9, r8
    r9 = v16969;

    // 0x1423b7630: xor r9, rsi
    r9 = t438;

    // 0x1423b7633: imul r9, rsi
    r9 = t439;

    // 0x1423b7637: mov rcx, r9
    rcx = v17174;

    // 0x1423b763a: shr rcx, 0x3c
    rcx = t440;

    // 0x1423b763e: mov r10, r9
    r10 = v17174;

    // 0x1423b7641: shr r10, 0x20
    r10 = t441;

    // 0x1423b7645: shr r10, cl
    r10 = t442;

    // 0x1423b7648: xor r10, r9
    r10 = t443;

    // 0x1423b764b: imul r10, rsi
    r10 = t444;

    // 0x1423b764f: xor r10, rdx
    r10 = t445;

    // 0x1423b765c: xor rcx, r10
    rcx = t446;

    // 0x1423b765f: imul r11, rdi
    r11 = t447;

    // 0x1423b7672: mov r10, qword ptr [rbp - 0xc8]
    r10 = v14930;

    // 0x1423b767f: lea r13, [r15 + r11]
    r13 = t448;

    // 0x1423b7683: add r13, rbx
    r13 = t449;

    // 0x1423b7690: sub rsi, r13
    rsi = t450;

    // 0x1423b76a2: or rcx, rax
    rcx = t451;

    // 0x1423b76a9: mov rbx, qword ptr [r12]
    rbx = v13525;

    // 0x1423b76b4: mov rax, qword ptr [r12 + 8]
    rax = v13324;

    // 0x1423b76b9: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v13760;

    // 0x1423b76c5: mov rcx, qword ptr [r12 + 0x100]
    rcx = v7654;

    // 0x1423b76d4: mov rcx, qword ptr [r12 + 0x150]
    rcx = v8002;

    // 0x1423b76e0: mov rcx, qword ptr [r12 + 0x170]
    rcx = v13986;

    // 0x1423b76f9: mov rdi, qword ptr [rbp - 0x20]
    rdi = v15049;

    // 0x1423b770f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v15192;

    // 0x1423b771b: sete r11b
    r11 = t452;

    // 0x1423b7729: xor r8, rdi
    r8 = t453;

    // 0x1423b772c: imul r8, rdi
    r8 = t454;

    // 0x1423b7730: mov rcx, r8
    rcx = v17450;

    // 0x1423b7733: shr rcx, 0x3c
    rcx = t455;

    // 0x1423b7737: mov r9, r8
    r9 = v17450;

    // 0x1423b773a: shr r9, 0x20
    r9 = t456;

    // 0x1423b773e: shr r9, cl
    r9 = t457;

    // 0x1423b7741: mov rcx, qword ptr [rbp - 0x10]
    rcx = v15368;

    // 0x1423b7745: mov r12, qword ptr [rbp - 0xd8]
    r12 = v15395;

    // 0x1423b774c: mov r15, qword ptr [rbp - 0xb0]
    r15 = v15902;

    // 0x1423b775a: xor r9, r8
    r9 = t458;

    // 0x1423b775d: imul r9, rdi
    r9 = t459;

    // 0x1423b7761: xor r9, rdx
    r9 = t460;

    // 0x1423b7764: mov rcx, r9
    rcx = v17514;

    // 0x1423b7767: sub rcx, qword ptr [rbp - 0x50]
    rcx = t461;

    // 0x1423b776b: sub rcx, qword ptr [rbp - 0x58]
    rcx = t462;

    // 0x1423b776f: sub rcx, qword ptr [rbp - 0x60]
    rcx = t463;

    // 0x1423b7773: sub rcx, rsi
    rcx = v17539;

    // 0x1423b7780: add rdi, rcx
    rdi = t464;

    // 0x1423b7783: add r13, rbx
    r13 = t465;

    // 0x1423b7786: add r13, rsi
    r13 = v17565;

    // 0x1423b7793: add rcx, r13
    rcx = t466;

    // 0x1423b779e: add rcx, rdi
    rcx = v17583;

    // 0x1423b77a1: mov rdx, rcx
    rdx = v17606;

    // 0x1423b77b1: mov r14, qword ptr [rbp - 0x28]
    r14 = v17379;

    // 0x1423b77b5: sub rax, r14
    rax = t467;

    // 0x1423b77be: mov r8, qword ptr [rbp - 0x48]
    r8 = v16430;

    // 0x1423b77c2: or r8, rsi
    r8 = v17650;

    // 0x1423b77c9: mov rcx, qword ptr [rbp - 0x30]
    rcx = v14900;

    // 0x1423b77d3: mov r10, qword ptr [rbp - 0x68]
    r10 = v17409;

    // 0x1423b77d7: mov rbx, r10
    rbx = v17687;

    // 0x1423b77dd: sub rbx, r14
    rbx = t468;

    // 0x1423b77e0: sub rbx, r8
    rbx = v17698;

    // 0x1423b77e3: sub rax, r8
    rax = v17640;

    // 0x1423b77e6: add r8, r14
    r8 = v17638;

    // 0x1423b77e9: imul rbx, qword ptr [rbp - 0x40]
    rbx = v17706;

    // 0x1423b77ee: add r8, rbx
    r8 = t469;

    // 0x1423b77f1: sub rax, rbx
    rax = t470;

    // 0x1423b77f4: mov rcx, r11
    rcx = v17496;

    // 0x1423b77f7: or rcx, qword ptr [rbp - 0x38]
    rcx = v17296;

    // 0x1423b77fb: mov rbx, rcx
    rbx = v17752;

    // 0x1423b77fe: mov r11, qword ptr [rbp - 0x78]
    r11 = v16839;

    // 0x1423b7802: or rbx, r11
    rbx = v17761;

    // 0x1423b7805: imul rax, rbx
    rax = t471;

    // 0x1423b7809: add rax, r8
    rax = t472;

    // 0x1423b780c: mov r12, qword ptr [rbp - 0x70]
    r12 = v13523;

    // 0x1423b781c: or rdi, qword ptr [rbp - 0xf8]
    rdi = v14970;

    // 0x1423b7834: or rdi, r11
    rdi = v17761;

    // 0x1423b7837: or rdi, rcx
    rdi = v17830;

    // 0x1423b783a: mov r8, qword ptr [rbp - 0xe8]
    r8 = v15133;

    // 0x1423b7841: imul r8, rdi
    r8 = t473;

    // 0x1423b7845: add r8, rax
    r8 = t474;

    // 0x1423b784d: mov rdx, r10
    rdx = v17687;

    // 0x1423b7850: mov r8, r10
    r8 = v17687;

    // 0x1423b7870: and r15, r10
    r15 = v17893;

    // 0x1423b7890: or r13, rdx
    r13 = v17927;

    // 0x1423b7893: mov rdx, qword ptr [rbp - 0x80]
    rdx = v17353;

    // 0x1423b7897: sub rdx, r13
    rdx = v17972;

    // 0x1423b789a: imul rdx, rdi
    rdx = t475;

    // 0x1423b789e: add rdx, r13
    rdx = v17982;

    // 0x1423b78a9: mov r14, qword ptr [rbp - 0x40]
    r14 = v16716;

    // 0x1423b78ad: or rsi, r14
    rsi = v18005;

    // 0x1423b78b0: mov r10, qword ptr [rbp - 0x48]
    r10 = v16430;

    // 0x1423b78b4: or rsi, r10
    rsi = v18007;

    // 0x1423b78b7: or rsi, rcx
    rsi = v18016;

    // 0x1423b78ba: or rsi, r11
    rsi = t476;

    // 0x1423b78bd: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v15713;

    // 0x1423b78c4: mov r8, qword ptr [rbp - 0xd0]
    r8 = v15603;

    // 0x1423b78ce: imul rcx, rsi
    rcx = t477;

    // 0x1423b78d2: add rcx, r8
    rcx = t478;

    // 0x1423b78dd: mov rcx, qword ptr [rbp - 0x108]
    rcx = v15152;

    // 0x1423b78e4: imul rcx, rdi
    rcx = t479;

    // 0x1423b78e8: add rcx, rax
    rcx = t480;

    // 0x1423b7901: mov rdx, qword ptr [rbp - 0x90]
    rdx = v17366;

    // 0x1423b7908: sub rdx, rax
    rdx = t481;

    // 0x1423b7915: add rcx, rdx
    rcx = t482;

    // 0x1423b7925: imul rcx, rdi
    rcx = t483;

    // 0x1423b7929: add rsi, rcx
    rsi = t484;

    // 0x1423b793e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v17379;

    // 0x1423b7942: imul rax, rcx
    rax = t485;

    // 0x1423b7946: mov rdx, qword ptr [rbp - 0x10]
    rdx = v17496;

    // 0x1423b794e: add rax, rcx
    rax = v18161;

    // 0x1423b7963: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v16554;

    // 0x1423b796a: imul rax, rcx
    rax = t486;

    // 0x1423b7972: add rax, rcx
    rax = v18194;

    // 0x1423b797d: mov rax, qword ptr [rbp - 0x98]
    rax = v17392;

    // 0x1423b7984: mov rcx, qword ptr [rbp - 0x20]
    rcx = v17426;

    // 0x1423b7988: sub rax, rcx
    rax = v18223;

    // 0x1423b798f: add rax, rcx
    rax = v18225;

    // 0x1423b79a4: mov r8, qword ptr [rbp - 0x88]
    r8 = v17338;

    // 0x1423b79ae: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v16037;

    // 0x1423b79c3: sub rcx, rax
    rcx = v18276;

    // 0x1423b79c6: mov rbx, qword ptr [rbp - 0x38]
    rbx = v17296;

    // 0x1423b79ce: sub r9, rax
    r9 = v17514;

    // 0x1423b79d1: sub r9, rcx
    r9 = v18292;

    // 0x1423b79de: add rsi, r9
    rsi = t487;

    // 0x1423b79e1: add rax, r8
    rax = v18260;

    // 0x1423b79e4: add rax, rcx
    rax = v18318;

    // 0x1423b79f8: add rcx, rsi
    rcx = v18336;

    // 0x1423b7a69: add rcx, rsi
    rcx = v18434;

    // 0x1423b7a6c: imul rcx, qword ptr [rbp - 0xc0]
    rcx = v18436;

    // 0x1423b7a88: sub rsi, rdi
    rsi = v18448;

    // 0x1423b7a98: imul r8, r14
    r8 = v18480;

    // 0x1423b7aac: imul r9, r11
    r9 = t488;

    // 0x1423b7ab0: sub rsi, r9
    rsi = t489;

    // 0x1423b7abd: add r10, rsi
    r10 = t490;

    // 0x1423b7ac4: sub rsi, r10
    rsi = v18514;

    // 0x1423b7ad1: add r11, rsi
    r11 = t491;

    // 0x1423b7ad8: add rax, qword ptr [rbp - 0x100]
    rax = v14932;

    // 0x1423b7ae2: add rax, rdi
    rax = v18566;

    // 0x1423b7ae8: add rax, r9
    rax = t492;

    // 0x1423b7aeb: add rax, r10
    rax = v18590;

    // 0x1423b7aee: add rax, r11
    rax = v18598;

    // 0x1423b7afb: add rcx, rax
    rcx = t493;

    // 0x1423b7afe: add rcx, qword ptr [rbp - 0x18]
    rcx = t494;

    // 0x1423b7b09: pop rbp
    rbp = v14873;

    // 0x140411b44: mov rsp, r12
    rsp = v17782;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v17774;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v17850;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7645;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7651;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v13589;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v17986;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v18053;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v18078;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v18140;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7400;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7636;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7577;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v18173;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v18204;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v18239;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v18664;

    // 0x14014ff7b: mov rax, rcx
    rax = v18658;

    // 0x14014ff88: mov r10, rsi
    r10 = v18792;

    // 0x14014ff8b: imul r10, r8
    r10 = t495;

    // 0x14014ff8f: mov rbx, r10
    rbx = v18800;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t496;

    // 0x14014ff96: mov rcx, r10
    rcx = v18800;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t497;

    // 0x14014ff9d: shr rbx, cl
    rbx = t498;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v18714;

    // 0x14014ffa3: xor rbx, r10
    rbx = t499;

    // 0x14014ffa6: imul rbx, r8
    rbx = t500;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t501;

    // 0x14014ffad: shl rax, 0x30
    rax = t502;

    // 0x14014ffb1: or rax, r9
    rax = t503;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t504;

    // 0x14014ffc9: neg rcx
    rcx = t505;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t506;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t507;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t508;

    // 0x14014fff8: imul rdx, rbx
    rdx = t509;

    // 0x140150003: sub r9, rdx
    r9 = t510;

    // 0x140150006: mov rdx, rax
    rdx = v18856;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v18919;

    // 0x140097d94: mov rax, rcx
    rax = v18896;

    // 0x140097da1: mov r10, rcx
    r10 = v18896;

    // 0x140097da4: imul r10, rdx
    r10 = t511;

    // 0x140097da8: mov rsi, r10
    rsi = v18977;

    // 0x140097dab: shr rsi, 0x20
    rsi = t512;

    // 0x140097daf: mov rcx, r10
    rcx = v18977;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t513;

    // 0x140097db6: shr rsi, cl
    rsi = t514;

    // 0x140097db9: xor rsi, r10
    rsi = t515;

    // 0x140097dbc: imul rsi, rdx
    rsi = t516;

    // 0x140097dc0: xor rsi, rax
    rsi = t517;

    // 0x140097dcd: imul rax, rsi
    rax = t518;

    // 0x140097ddb: xor rcx, rax
    rcx = t519;

    // 0x140097de8: imul rax, rsi
    rax = t520;

    // 0x140097df6: xor r11, rax
    r11 = t521;

    // 0x140097e03: imul rax, rsi
    rax = t522;

    // 0x140097e11: xor rsi, rax
    rsi = t523;

    // 0x140097e14: mov r10, rcx
    r10 = v19032;

    // 0x140097e1c: mov rax, r10
    rax = v19069;

    // 0x140097e1f: mul r9
    rax = t524;
    rdx = t525;

    // 0x140097e22: div r8
    rax = t526;
    rdx = t527;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t528;
    *(uint8_t*)0x7fff001fee4e = t529;
    *(uint8_t*)0x7fff001fee4d = t530;
    *(uint8_t*)0x7fff001fee4c = t531;
    *(uint8_t*)0x7fff001fee4b = t532;
    *(uint8_t*)0x7fff001fee4a = t533;
    *(uint8_t*)0x7fff001fee49 = t534;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t535;
    *(uint8_t*)0x7fff001fee76 = t536;
    *(uint8_t*)0x7fff001fee75 = t537;
    *(uint8_t*)0x7fff001fee74 = t538;
    *(uint8_t*)0x7fff001fee73 = t539;
    *(uint8_t*)0x7fff001fee72 = t540;
    *(uint8_t*)0x7fff001fee71 = t541;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t542;
    *(uint8_t*)0x7fff001fee96 = t543;
    *(uint8_t*)0x7fff001fee95 = t544;
    *(uint8_t*)0x7fff001fee94 = t545;
    *(uint8_t*)0x7fff001fee93 = t546;
    *(uint8_t*)0x7fff001fee92 = t547;
    *(uint8_t*)0x7fff001fee91 = t548;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t549;
    *(uint8_t*)0x7fff001feece = t550;
    *(uint8_t*)0x7fff001feecd = t551;
    *(uint8_t*)0x7fff001feecc = t552;
    *(uint8_t*)0x7fff001feecb = t553;
    *(uint8_t*)0x7fff001feeca = t554;
    *(uint8_t*)0x7fff001feec9 = t555;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t556;
    *(uint8_t*)0x7fff001fee26 = t557;
    *(uint8_t*)0x7fff001fee25 = t558;
    *(uint8_t*)0x7fff001fee24 = t559;
    *(uint8_t*)0x7fff001fee23 = t560;
    *(uint8_t*)0x7fff001fee22 = t561;
    *(uint8_t*)0x7fff001fee21 = t562;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t563;
    *(uint8_t*)0x7fff001fef2e = t564;
    *(uint8_t*)0x7fff001fef2d = t565;
    *(uint8_t*)0x7fff001fef2c = t566;
    *(uint8_t*)0x7fff001fef2b = t567;
    *(uint8_t*)0x7fff001fef2a = t568;
    *(uint8_t*)0x7fff001fef29 = t569;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t570;
    *(uint8_t*)0x7fff001fef3e = t571;
    *(uint8_t*)0x7fff001fef3d = t572;
    *(uint8_t*)0x7fff001fef3c = t573;
    *(uint8_t*)0x7fff001fef3b = t574;
    *(uint8_t*)0x7fff001fef3a = t575;
    *(uint8_t*)0x7fff001fef39 = t576;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t577;
    *(uint8_t*)0x7fff001fef46 = t578;
    *(uint8_t*)0x7fff001fef45 = t579;
    *(uint8_t*)0x7fff001fef44 = t580;
    *(uint8_t*)0x7fff001fef43 = t581;
    *(uint8_t*)0x7fff001fef42 = t582;
    *(uint8_t*)0x7fff001fef41 = t583;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t584;
    *(uint8_t*)0x7fff001fef66 = t585;
    *(uint8_t*)0x7fff001fef65 = t586;
    *(uint8_t*)0x7fff001fef64 = t587;
    *(uint8_t*)0x7fff001fef63 = t588;
    *(uint8_t*)0x7fff001fef62 = t589;
    *(uint8_t*)0x7fff001fef61 = t590;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t591;
    *(uint8_t*)0x7fff001fef96 = t592;
    *(uint8_t*)0x7fff001fef95 = t593;
    *(uint8_t*)0x7fff001fef94 = t594;
    *(uint8_t*)0x7fff001fef93 = t595;
    *(uint8_t*)0x7fff001fef92 = t596;
    *(uint8_t*)0x7fff001fef91 = t597;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t598;
    *(uint8_t*)0x7fff001fef9e = t599;
    *(uint8_t*)0x7fff001fef9d = t600;
    *(uint8_t*)0x7fff001fef9c = t601;
    *(uint8_t*)0x7fff001fef9b = t602;
    *(uint8_t*)0x7fff001fef9a = t603;
    *(uint8_t*)0x7fff001fef99 = t604;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t605;
    *(uint8_t*)0x7fff001fefb6 = t606;
    *(uint8_t*)0x7fff001fefb5 = t607;
    *(uint8_t*)0x7fff001fefb4 = t608;
    *(uint8_t*)0x7fff001fefb3 = t609;
    *(uint8_t*)0x7fff001fefb2 = t610;
    *(uint8_t*)0x7fff001fefb1 = t611;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403e4b28: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142bc4611: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142bc4622: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14114acdb: push rbp
    *(uint8_t*)0x7fff001fee37 = t584;
    *(uint8_t*)0x7fff001fee36 = t585;
    *(uint8_t*)0x7fff001fee35 = t586;
    *(uint8_t*)0x7fff001fee34 = t587;
    *(uint8_t*)0x7fff001fee33 = t588;
    *(uint8_t*)0x7fff001fee32 = t589;
    *(uint8_t*)0x7fff001fee31 = t590;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14114aceb: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x14114ad04: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x25461e4fb048dfcb;

    // 0x14114ad17: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x25461e4fb048dfcc;

    // 0x14114ad27: mov qword ptr [rbp - 0xd0], r14
    *(uint64_t*)0x7fff001fed60 = v2842;

    // 0x14114ad38: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2865;

    // 0x14114ad49: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x4c;
    *(uint8_t*)0x7fff001fecce = 0x2;
    *(uint8_t*)0x7fff001feccd = 0x9a;
    *(uint8_t*)0x7fff001feccc = 0xfd;
    *(uint8_t*)0x7fff001feccb = 0xa8;
    *(uint8_t*)0x7fff001fecca = 0xab;
    *(uint8_t*)0x7fff001fecc9 = 0x40;
    *(uint64_t*)0x7fff001fecc8 = v2882;

    // 0x14114ad5f: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v2909;

    // 0x14114ad6a: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v2928;

    // 0x14114ad7d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xfbf375c6fed958bc;

    // 0x14114ad83: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2964;

    // 0x14114ad91: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xb8320658b242bde1;

    // 0x14114ada2: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb8320658b242bde2;

    // 0x14114ae26: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = t612;
    *(uint8_t*)0x7fff001fecee = t613;
    *(uint8_t*)0x7fff001feced = t614;
    *(uint8_t*)0x7fff001fecec = t615;
    *(uint8_t*)0x7fff001feceb = t616;
    *(uint8_t*)0x7fff001fecea = t617;
    *(uint8_t*)0x7fff001fece9 = t618;
    *(uint64_t*)0x7fff001fece8 = v3013;

    // 0x14114ae4f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t619;
    *(uint8_t*)0x7fff001fedfe = t620;
    *(uint8_t*)0x7fff001fedfd = t621;
    *(uint8_t*)0x7fff001fedfc = t622;
    *(uint8_t*)0x7fff001fedfb = t623;
    *(uint8_t*)0x7fff001fedfa = t624;
    *(uint8_t*)0x7fff001fedf9 = t625;
    *(uint64_t*)0x7fff001fedf8 = v3098;

    // 0x14114aea4: cmp r8, rcx
    *(bytes<0>*)<sym> = t626;

    // 0x14114aeaf: and ecx, edx
    *(bytes<0>*)<sym> = t627;

    // 0x14114aeb1: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t628;
    *(uint8_t*)0x7fff001fede6 = t629;
    *(uint8_t*)0x7fff001fede5 = t630;
    *(uint8_t*)0x7fff001fede4 = t631;
    *(uint8_t*)0x7fff001fede3 = t632;
    *(uint8_t*)0x7fff001fede2 = t633;
    *(uint8_t*)0x7fff001fede1 = t634;
    *(uint64_t*)0x7fff001fede0 = v3307;

    // 0x14114af2a: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v2863;

    // 0x14114af31: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3463;

    // 0x14114af48: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x25;
    *(uint8_t*)0x7fff001fecd6 = 0x46;
    *(uint8_t*)0x7fff001fecd5 = 0x8b;
    *(uint8_t*)0x7fff001fecd4 = 0xb1;
    *(uint8_t*)0x7fff001fecd3 = 0x5f;
    *(uint8_t*)0x7fff001fecd2 = 0x9d;
    *(uint8_t*)0x7fff001fecd1 = 0xb0;
    *(uint64_t*)0x7fff001fecd0 = v3492;

    // 0x14114af5f: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v3373;

    // 0x14114af88: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x45;
    *(uint8_t*)0x7fff001fed06 = 0x5a;
    *(uint8_t*)0x7fff001fed05 = 0x46;
    *(uint8_t*)0x7fff001fed04 = 0x91;
    *(uint8_t*)0x7fff001fed03 = 0xe1;
    *(uint8_t*)0x7fff001fed02 = 0x9e;
    *(uint8_t*)0x7fff001fed01 = 0xa6;
    *(uint64_t*)0x7fff001fed00 = v3488;

    // 0x14114af9e: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x26;
    *(uint8_t*)0x7fff001fecde = 0x50;
    *(uint8_t*)0x7fff001fecdd = 0x46;
    *(uint8_t*)0x7fff001fecdc = 0x66;
    *(uint8_t*)0x7fff001fecdb = 0xcc;
    *(uint8_t*)0x7fff001fecda = 0x80;
    *(uint8_t*)0x7fff001fecd9 = 0x4d;
    *(uint64_t*)0x7fff001fecd8 = v3605;

    // 0x14114afab: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x14114aff4: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x53;
    *(uint8_t*)0x7fff001fece6 = 0xef;
    *(uint8_t*)0x7fff001fece5 = 0xa;
    *(uint8_t*)0x7fff001fece4 = 0x2a;
    *(uint8_t*)0x7fff001fece3 = 0xa6;
    *(uint8_t*)0x7fff001fece2 = 0x7f;
    *(uint8_t*)0x7fff001fece1 = 0xbe;
    *(uint64_t*)0x7fff001fece0 = v3717;

    // 0x14114b001: mov dword ptr [rbp - 0x5c], ecx
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x14114b008: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v3003;

    // 0x14114b06a: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3863;

    // 0x14114b088: cmp rdi, rcx
    *(bytes<0>*)<sym> = t635;

    // 0x14114b08f: mov byte ptr [rbp - 7], r10b
    *(uint8_t*)0x7fff001fee29 = t636;
    *(uint8_t*)0x7fff001fee29 = t636;

    // 0x14114b09d: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t637;
    *(uint8_t*)0x7fff001fecf6 = t638;
    *(uint8_t*)0x7fff001fecf5 = t639;
    *(uint8_t*)0x7fff001fecf4 = t640;
    *(uint8_t*)0x7fff001fecf3 = t641;
    *(uint8_t*)0x7fff001fecf2 = t642;
    *(uint8_t*)0x7fff001fecf1 = t643;
    *(uint64_t*)0x7fff001fecf0 = v3746;

    // 0x14114b0cc: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = t644;
    *(uint8_t*)0x7fff001fecfe = t645;
    *(uint8_t*)0x7fff001fecfd = t646;
    *(uint8_t*)0x7fff001fecfc = t647;
    *(uint8_t*)0x7fff001fecfb = t648;
    *(uint8_t*)0x7fff001fecfa = t649;
    *(uint8_t*)0x7fff001fecf9 = t650;
    *(uint64_t*)0x7fff001fecf8 = v3857;

    // 0x14114b0dd: cmp r9, rcx
    *(bytes<0>*)<sym> = t651;

    // 0x14114b0e3: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = t652;
    *(uint8_t*)0x7fff001fee2a = t652;

    // 0x14114b11f: cmp r9, rcx
    *(bytes<0>*)<sym> = t653;

    // 0x14114b125: mov byte ptr [rbp - 5], al
    *(uint8_t*)0x7fff001fee2b = t654;
    *(uint8_t*)0x7fff001fee2b = t654;

    // 0x14114b18c: movzx ecx, bl
    *(bytes<0>*)<sym> = t655;
    *(bytes<0>*)<sym> = t656;

    // 0x14114b195: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4213;

    // 0x14114b1a0: mov r8d, r13d
    *(bytes<0>*)<sym> = t657;

    // 0x14114b1b5: cmp r15, rcx
    *(bytes<0>*)<sym> = t658;

    // 0x14114b1bb: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = t659;

    // 0x14114b1c8: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t660;
    *(uint8_t*)0x7fff001fed26 = t661;
    *(uint8_t*)0x7fff001fed25 = t662;
    *(uint8_t*)0x7fff001fed24 = t663;
    *(uint8_t*)0x7fff001fed23 = t664;
    *(uint8_t*)0x7fff001fed22 = t665;
    *(uint8_t*)0x7fff001fed21 = t666;
    *(uint64_t*)0x7fff001fed20 = v4091;

    // 0x14114b1f4: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t667;
    *(uint8_t*)0x7fff001fed36 = t668;
    *(uint8_t*)0x7fff001fed35 = t669;
    *(uint8_t*)0x7fff001fed34 = t670;
    *(uint8_t*)0x7fff001fed33 = t671;
    *(uint8_t*)0x7fff001fed32 = t672;
    *(uint8_t*)0x7fff001fed31 = t673;
    *(uint64_t*)0x7fff001fed30 = v4180;

    // 0x14114b205: cmp r15, rcx
    *(bytes<0>*)<sym> = t674;

    // 0x14114b20c: mov byte ptr [rbp - 4], sil
    *(uint8_t*)0x7fff001fee2c = t675;
    *(uint8_t*)0x7fff001fee2c = t675;

    // 0x14114b239: mov ecx, eax
    *(bytes<0>*)<sym> = t659;

    // 0x14114b24e: cmp r15, rdi
    *(bytes<0>*)<sym> = t676;

    // 0x14114b25a: mov dword ptr [rbp - 0x54], esi
    *(uint8_t*)0x7fff001feddc = t677;
    *(uint32_t*)0x7fff001feddc = t678;

    // 0x14114b265: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4470;

    // 0x14114b29d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4533;

    // 0x14114b2a5: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4546;

    // 0x14114b2ac: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v4559;

    // 0x14114b2b6: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v4577;

    // 0x14114b2cb: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v4611;

    // 0x14114b359: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t679;
    *(uint8_t*)0x7fff001fed4e = t680;
    *(uint8_t*)0x7fff001fed4d = t681;
    *(uint8_t*)0x7fff001fed4c = t682;
    *(uint8_t*)0x7fff001fed4b = t683;
    *(uint8_t*)0x7fff001fed4a = t684;
    *(uint8_t*)0x7fff001fed49 = t685;
    *(uint64_t*)0x7fff001fed48 = v4740;

    // 0x14114b368: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t686;
    *(uint8_t*)0x7fff001fed1e = t687;
    *(uint8_t*)0x7fff001fed1d = t688;
    *(uint8_t*)0x7fff001fed1c = t689;
    *(uint8_t*)0x7fff001fed1b = t690;
    *(uint8_t*)0x7fff001fed1a = t691;
    *(uint8_t*)0x7fff001fed19 = t692;
    *(uint64_t*)0x7fff001fed18 = v4755;

    // 0x14114b39a: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xfbf375c6fed958bb;

    // 0x14114b413: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4930;

    // 0x14114b41e: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t693;
    *(uint8_t*)0x7fff001fed76 = t694;
    *(uint8_t*)0x7fff001fed75 = t695;
    *(uint8_t*)0x7fff001fed74 = t696;
    *(uint8_t*)0x7fff001fed73 = t697;
    *(uint8_t*)0x7fff001fed72 = t698;
    *(uint8_t*)0x7fff001fed71 = t699;
    *(uint64_t*)0x7fff001fed70 = v4943;

    // 0x14114b433: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v4958;

    // 0x14114b43e: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t700;
    *(uint8_t*)0x7fff001fed6e = t701;
    *(uint8_t*)0x7fff001fed6d = t702;
    *(uint8_t*)0x7fff001fed6c = t703;
    *(uint8_t*)0x7fff001fed6b = t704;
    *(uint8_t*)0x7fff001fed6a = t705;
    *(uint8_t*)0x7fff001fed69 = t706;
    *(uint64_t*)0x7fff001fed68 = v4971;

    // 0x14114b44c: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t707;
    *(uint8_t*)0x7fff001fed7e = t708;
    *(uint8_t*)0x7fff001fed7d = t709;
    *(uint8_t*)0x7fff001fed7c = t710;
    *(uint8_t*)0x7fff001fed7b = t711;
    *(uint8_t*)0x7fff001fed7a = t712;
    *(uint8_t*)0x7fff001fed79 = t713;
    *(uint64_t*)0x7fff001fed78 = v4984;

    // 0x14114b45a: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v4997;

    // 0x14114b468: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v5010;

    // 0x14114b476: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t714;
    *(uint8_t*)0x7fff001fed16 = t715;
    *(uint8_t*)0x7fff001fed15 = t716;
    *(uint8_t*)0x7fff001fed14 = t717;
    *(uint8_t*)0x7fff001fed13 = t718;
    *(uint8_t*)0x7fff001fed12 = t719;
    *(uint8_t*)0x7fff001fed11 = t720;
    *(uint64_t*)0x7fff001fed10 = v5023;

    // 0x14114b49e: mov qword ptr [r15 + rax], r13
    *(uint8_t*)0x137 = 0x0;
    *(uint8_t*)0x136 = 0x0;
    *(uint8_t*)0x135 = 0x0;
    *(uint8_t*)0x134 = 0x0;
    *(uint8_t*)0x133 = 0x0;
    *(uint8_t*)0x132 = 0x0;
    *(uint8_t*)0x131 = 0x0;
    *(uint64_t*)0x130 = v4916;

    // 0x14114b4ea: mov word ptr [r13 + rax], r15w
    *(uint16_t*)0x7fff001fecb0 = 0x6f84;

    // 0x14114b52a: movups xmmword ptr [r8 + rbx], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x31;
    *(uint8_t*)0x7fff001fecb6 = 0x30;
    *(uint8_t*)0x7fff001fecb5 = 0x56;
    *(uint8_t*)0x7fff001fecb4 = 0x63;
    *(uint128_t*)0x7fff001fecb0 = 0x31305663781e4c8c;

    // 0x14114b5a4: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5400;

    // 0x14114b5e0: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5462;

    // 0x14114b66c: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001ff008 = v5628;

    // 0x14114b6c3: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v3450;

    // 0x14114b729: mov dword ptr [rcx + rax], edx
    *(uint8_t*)0x7fff001fecb3 = 0x54;
    *(uint8_t*)0x7fff001fecb2 = 0xd3;
    *(uint8_t*)0x7fff001fecb1 = 0x5f;
    *(uint32_t*)0x7fff001fecb0 = 0x54d35f71;

    // 0x14114b83e: mov ecx, edx
    *(bytes<0>*)<sym> = t721;

    // 0x14114b8ad: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t722;
    *(uint8_t*)0x7fff001fedfe = t723;
    *(uint8_t*)0x7fff001fedfd = t724;
    *(uint8_t*)0x7fff001fedfc = t725;
    *(uint8_t*)0x7fff001fedfb = t726;
    *(uint8_t*)0x7fff001fedfa = t727;
    *(uint8_t*)0x7fff001fedf9 = t728;
    *(uint64_t*)0x7fff001fedf8 = v6271;

    // 0x14114b947: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t722;
    *(uint8_t*)0x7fff001fee46 = t723;
    *(uint8_t*)0x7fff001fee45 = t724;
    *(uint8_t*)0x7fff001fee44 = t725;
    *(uint8_t*)0x7fff001fee43 = t726;
    *(uint8_t*)0x7fff001fee42 = t727;
    *(uint8_t*)0x7fff001fee41 = t728;
    *(uint64_t*)0x7fff001fee40 = v6271;

    // 0x14114b94b: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t729;
    *(uint8_t*)0x7fff001fee4e = t730;
    *(uint8_t*)0x7fff001fee4d = t731;
    *(uint8_t*)0x7fff001fee4c = t732;
    *(uint8_t*)0x7fff001fee4b = t733;
    *(uint8_t*)0x7fff001fee4a = t734;
    *(uint8_t*)0x7fff001fee49 = t735;
    *(uint64_t*)0x7fff001fee48 = v6387;

    // 0x14114b967: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t736;
    *(uint8_t*)0x7fff001fee76 = t737;
    *(uint8_t*)0x7fff001fee75 = t738;
    *(uint8_t*)0x7fff001fee74 = t739;
    *(uint8_t*)0x7fff001fee73 = t740;
    *(uint8_t*)0x7fff001fee72 = t741;
    *(uint8_t*)0x7fff001fee71 = t742;
    *(uint64_t*)0x7fff001fee70 = v6489;

    // 0x14114b973: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t743;
    *(uint8_t*)0x7fff001feece = t744;
    *(uint8_t*)0x7fff001feecd = t745;
    *(uint8_t*)0x7fff001feecc = t746;
    *(uint8_t*)0x7fff001feecb = t747;
    *(uint8_t*)0x7fff001feeca = t748;
    *(uint8_t*)0x7fff001feec9 = t749;
    *(uint64_t*)0x7fff001feec8 = v6508;

    // 0x14114b9b6: mov qword ptr [r12 + 0xe8], rsi
    *(uint64_t*)0x7fff001fef28 = v6566;

    // 0x14114ba30: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t750;
    *(uint8_t*)0x7fff001fef36 = t751;
    *(uint8_t*)0x7fff001fef35 = t752;
    *(uint8_t*)0x7fff001fef34 = t753;
    *(uint8_t*)0x7fff001fef33 = t754;
    *(uint8_t*)0x7fff001fef32 = t755;
    *(uint8_t*)0x7fff001fef31 = t756;
    *(uint64_t*)0x7fff001fef30 = v6679;

    // 0x14114ba3f: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t757;
    *(uint8_t*)0x7fff001fef3e = t758;
    *(uint8_t*)0x7fff001fef3d = t759;
    *(uint8_t*)0x7fff001fef3c = t760;
    *(uint8_t*)0x7fff001fef3b = t761;
    *(uint8_t*)0x7fff001fef3a = t762;
    *(uint8_t*)0x7fff001fef39 = t763;
    *(uint64_t*)0x7fff001fef38 = v6698;

    // 0x14114ba79: mov eax, dword ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = t678;

    // 0x14114ba89: mov ecx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t659;

    // 0x14114ba97: movzx eax, al
    *(bytes<0>*)<sym> = t764;
    *(bytes<0>*)<sym> = t765;

    // 0x14114bae8: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v6911;

    // 0x14114baf0: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v6903;

    // 0x14114bb30: mov qword ptr [r12 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v6984;

    // 0x14114bbab: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t766;
    *(uint8_t*)0x7fff001fefde = t767;
    *(uint8_t*)0x7fff001fefdd = t768;
    *(uint8_t*)0x7fff001fefdc = t769;
    *(uint8_t*)0x7fff001fefdb = t770;
    *(uint8_t*)0x7fff001fefda = t771;
    *(uint8_t*)0x7fff001fefd9 = t772;
    *(uint64_t*)0x7fff001fefd8 = v7107;

    // 0x1401bcc48: push r15
    *(uint8_t*)0x7fff001feff7 = t773;
    *(uint8_t*)0x7fff001feff6 = t774;
    *(uint8_t*)0x7fff001feff5 = t775;
    *(uint8_t*)0x7fff001feff4 = t776;
    *(uint8_t*)0x7fff001feff3 = t777;
    *(uint8_t*)0x7fff001feff2 = t778;
    *(uint8_t*)0x7fff001feff1 = t779;
    *(uint64_t*)0x7fff001feff0 = v7398;

    // 0x1401bcc4a: push r14
    *(uint8_t*)0x7fff001fefef = t780;
    *(uint8_t*)0x7fff001fefee = t781;
    *(uint8_t*)0x7fff001fefed = t782;
    *(uint8_t*)0x7fff001fefec = t783;
    *(uint8_t*)0x7fff001fefeb = t784;
    *(uint8_t*)0x7fff001fefea = t785;
    *(uint8_t*)0x7fff001fefe9 = t786;
    *(uint64_t*)0x7fff001fefe8 = v7374;

    // 0x1401bcc4c: push r13
    *(uint8_t*)0x7fff001fefe7 = t787;
    *(uint8_t*)0x7fff001fefe6 = t788;
    *(uint8_t*)0x7fff001fefe5 = t789;
    *(uint8_t*)0x7fff001fefe4 = t790;
    *(uint8_t*)0x7fff001fefe3 = t791;
    *(uint8_t*)0x7fff001fefe2 = t792;
    *(uint8_t*)0x7fff001fefe1 = t793;
    *(uint64_t*)0x7fff001fefe0 = v7396;

    // 0x1401bcc4e: push r12
    *(uint64_t*)0x7fff001fefd8 = v7372;

    // 0x1401bcc50: push rsi
    *(uint8_t*)0x7fff001fefd7 = t794;
    *(uint8_t*)0x7fff001fefd6 = t795;
    *(uint8_t*)0x7fff001fefd5 = t796;
    *(uint8_t*)0x7fff001fefd4 = t797;
    *(uint8_t*)0x7fff001fefd3 = t798;
    *(uint8_t*)0x7fff001fefd2 = t799;
    *(uint8_t*)0x7fff001fefd1 = t800;
    *(uint64_t*)0x7fff001fefd0 = v7382;

    // 0x1401bcc51: push rdi
    *(uint8_t*)0x7fff001fefcf = t801;
    *(uint8_t*)0x7fff001fefce = t802;
    *(uint8_t*)0x7fff001fefcd = t803;
    *(uint8_t*)0x7fff001fefcc = t804;
    *(uint8_t*)0x7fff001fefcb = t805;
    *(uint8_t*)0x7fff001fefca = t806;
    *(uint8_t*)0x7fff001fefc9 = t807;
    *(uint64_t*)0x7fff001fefc8 = v7414;

    // 0x1401bcc52: push rbp
    *(uint8_t*)0x7fff001fefc7 = t808;
    *(uint8_t*)0x7fff001fefc6 = t809;
    *(uint8_t*)0x7fff001fefc5 = t810;
    *(uint8_t*)0x7fff001fefc4 = t811;
    *(uint8_t*)0x7fff001fefc3 = t812;
    *(uint8_t*)0x7fff001fefc2 = t813;
    *(uint8_t*)0x7fff001fefc1 = t814;
    *(uint64_t*)0x7fff001fefc0 = v7404;

    // 0x1401bcc53: push rbx
    *(uint8_t*)0x7fff001fefbf = t815;
    *(uint8_t*)0x7fff001fefbe = t816;
    *(uint8_t*)0x7fff001fefbd = t817;
    *(uint8_t*)0x7fff001fefbc = t818;
    *(uint8_t*)0x7fff001fefbb = t819;
    *(uint8_t*)0x7fff001fefba = t820;
    *(uint8_t*)0x7fff001fefb9 = t821;
    *(uint64_t*)0x7fff001fefb8 = v7412;

    // 0x1401bcc5e: mov ebp, ecx
    *(bytes<0>*)<sym> = t822;

    // 0x1401bcc8a: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fef9f = t823;
    *(uint8_t*)0x7fff001fef9e = t824;
    *(uint8_t*)0x7fff001fef9d = t825;
    *(uint8_t*)0x7fff001fef9c = t826;
    *(uint8_t*)0x7fff001fef9b = t827;
    *(uint8_t*)0x7fff001fef9a = t828;
    *(uint8_t*)0x7fff001fef99 = t829;
    *(uint64_t*)0x7fff001fef98 = v7368;

    // 0x1401bcc8f: mov qword ptr [rsp + 0x40], rax
    *(uint64_t*)0x7fff001fefa0 = v7546;

    // 0x1401bcc94: test rdx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee48 = v7570;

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
    *(uint8_t*)0x7fff001fee77 = t823;
    *(uint8_t*)0x7fff001fee76 = t824;
    *(uint8_t*)0x7fff001fee75 = t825;
    *(uint8_t*)0x7fff001fee74 = t826;
    *(uint8_t*)0x7fff001fee73 = t827;
    *(uint8_t*)0x7fff001fee72 = t828;
    *(uint8_t*)0x7fff001fee71 = t829;
    *(uint64_t*)0x7fff001fee70 = v7368;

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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7645;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t830;
    *(uint8_t*)0x7fff001fee96 = t831;
    *(uint8_t*)0x7fff001fee95 = t832;
    *(uint8_t*)0x7fff001fee94 = t833;
    *(uint8_t*)0x7fff001fee93 = t834;
    *(uint8_t*)0x7fff001fee92 = t835;
    *(uint8_t*)0x7fff001fee91 = t836;
    *(uint64_t*)0x7fff001fee90 = v7651;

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
    *(uint8_t*)0x7fff001feecf = t837;
    *(uint8_t*)0x7fff001feece = t838;
    *(uint8_t*)0x7fff001feecd = t839;
    *(uint8_t*)0x7fff001feecc = t840;
    *(uint8_t*)0x7fff001feecb = t841;
    *(uint8_t*)0x7fff001feeca = t842;
    *(uint8_t*)0x7fff001feec9 = t843;
    *(uint64_t*)0x7fff001feec8 = v7642;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v7623;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v7866;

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
    *(uint64_t*)0x7fff001fee30 = v7880;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7914;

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
    *(uint64_t*)0x7fff001fee28 = v7927;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t844;
    *(uint8_t*)0x7fff001fee26 = t845;
    *(uint8_t*)0x7fff001fee25 = t846;
    *(uint8_t*)0x7fff001fee24 = t847;
    *(uint8_t*)0x7fff001fee23 = t848;
    *(uint8_t*)0x7fff001fee22 = t849;
    *(uint8_t*)0x7fff001fee21 = t850;
    *(uint64_t*)0x7fff001fee20 = v7633;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v7989;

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
    *(uint64_t*)0x7fff001fef28 = v7551;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v8005;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t851;
    *(uint8_t*)0x7fff001fef3e = t852;
    *(uint8_t*)0x7fff001fef3d = t853;
    *(uint8_t*)0x7fff001fef3c = t854;
    *(uint8_t*)0x7fff001fef3b = t855;
    *(uint8_t*)0x7fff001fef3a = t856;
    *(uint8_t*)0x7fff001fef39 = t857;
    *(uint64_t*)0x7fff001fef38 = v7648;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t858;
    *(uint8_t*)0x7fff001fef46 = t859;
    *(uint8_t*)0x7fff001fef45 = t860;
    *(uint8_t*)0x7fff001fef44 = t861;
    *(uint8_t*)0x7fff001fef43 = t862;
    *(uint8_t*)0x7fff001fef42 = t863;
    *(uint8_t*)0x7fff001fef41 = t864;
    *(uint64_t*)0x7fff001fef40 = v7654;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7400;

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
    *(uint8_t*)0x7fff001fef67 = t865;
    *(uint8_t*)0x7fff001fef66 = t866;
    *(uint8_t*)0x7fff001fef65 = t867;
    *(uint8_t*)0x7fff001fef64 = t868;
    *(uint8_t*)0x7fff001fef63 = t869;
    *(uint8_t*)0x7fff001fef62 = t870;
    *(uint8_t*)0x7fff001fef61 = t871;
    *(uint64_t*)0x7fff001fef60 = v7636;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x2a;
    *(uint8_t*)0x7fff001fef69 = 0x8d;
    *(uint64_t*)0x7fff001fef68 = v7577;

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
    *(uint8_t*)0x7fff001fef97 = t872;
    *(uint8_t*)0x7fff001fef96 = t873;
    *(uint8_t*)0x7fff001fef95 = t874;
    *(uint8_t*)0x7fff001fef94 = t875;
    *(uint8_t*)0x7fff001fef93 = t876;
    *(uint8_t*)0x7fff001fef92 = t877;
    *(uint8_t*)0x7fff001fef91 = t878;
    *(uint64_t*)0x7fff001fef90 = v8002;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t879;
    *(uint8_t*)0x7fff001fef9e = t880;
    *(uint8_t*)0x7fff001fef9d = t881;
    *(uint8_t*)0x7fff001fef9c = t882;
    *(uint8_t*)0x7fff001fef9b = t883;
    *(uint8_t*)0x7fff001fef9a = t884;
    *(uint8_t*)0x7fff001fef99 = t885;
    *(uint64_t*)0x7fff001fef98 = v7639;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint64_t*)0x7fff001fefb0 = v7584;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14044c4ee: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8276;

    // 0x1401ff9ff: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8309;

    // 0x1401ffa10: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8330;

    // 0x1429b4a65: push rbp
    *(uint8_t*)0x7fff001fee37 = t865;
    *(uint8_t*)0x7fff001fee36 = t866;
    *(uint8_t*)0x7fff001fee35 = t867;
    *(uint8_t*)0x7fff001fee34 = t868;
    *(uint8_t*)0x7fff001fee33 = t869;
    *(uint8_t*)0x7fff001fee32 = t870;
    *(uint8_t*)0x7fff001fee31 = t871;
    *(uint64_t*)0x7fff001fee30 = v7636;

    // 0x1429b4a9f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd7ee73ce8e34f6bf;

    // 0x1429b4ab3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd7ee73ce8e34f6c0;

    // 0x1429b4ac4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t886;
    *(uint8_t*)0x7fff001fee1e = t887;
    *(uint8_t*)0x7fff001fee1d = t888;
    *(uint8_t*)0x7fff001fee1c = t889;
    *(uint8_t*)0x7fff001fee1b = t890;
    *(uint8_t*)0x7fff001fee1a = t891;
    *(uint8_t*)0x7fff001fee19 = t892;
    *(uint64_t*)0x7fff001fee18 = v8441;

    // 0x1429b4adc: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v8437;

    // 0x1429b4b0b: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed30 = v8272;

    // 0x1429b4b16: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v8560;

    // 0x1429b4b22: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v8573;

    // 0x1429b4b2e: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t893;
    *(uint8_t*)0x7fff001fed26 = t894;
    *(uint8_t*)0x7fff001fed25 = t895;
    *(uint8_t*)0x7fff001fed24 = t896;
    *(uint8_t*)0x7fff001fed23 = t897;
    *(uint8_t*)0x7fff001fed22 = t898;
    *(uint8_t*)0x7fff001fed21 = t899;
    *(uint64_t*)0x7fff001fed20 = v8586;

    // 0x1429b4b3d: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t900;
    *(uint8_t*)0x7fff001fed1e = t901;
    *(uint8_t*)0x7fff001fed1d = t902;
    *(uint8_t*)0x7fff001fed1c = t903;
    *(uint8_t*)0x7fff001fed1b = t904;
    *(uint8_t*)0x7fff001fed1a = t905;
    *(uint8_t*)0x7fff001fed19 = t906;
    *(uint64_t*)0x7fff001fed18 = v8599;

    // 0x1429b4b4c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8612;

    // 0x1429b4b58: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v8625;

    // 0x1429b4b67: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xff;
    *(uint8_t*)0x7fff001fed16 = 0x51;
    *(uint8_t*)0x7fff001fed15 = 0xaf;
    *(uint8_t*)0x7fff001fed14 = 0xd7;
    *(uint8_t*)0x7fff001fed13 = 0xed;
    *(uint8_t*)0x7fff001fed12 = 0x55;
    *(uint8_t*)0x7fff001fed11 = 0x8c;
    *(uint64_t*)0x7fff001fed10 = v8638;

    // 0x1429b4b76: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8651;

    // 0x1429b4b87: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x1a7 = 0x0;
    *(uint8_t*)0x1a6 = 0x0;
    *(uint8_t*)0x1a5 = 0x0;
    *(uint8_t*)0x1a4 = 0x0;
    *(uint8_t*)0x1a3 = 0x0;
    *(uint8_t*)0x1a2 = 0x0;
    *(uint8_t*)0x1a1 = 0x0;
    *(uint64_t*)0x1a0 = v8391;

    // 0x1429b4c03: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v8746;

    // 0x1429b4c79: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429b4c86: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v8956;

    // 0x1429b4c8a: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t907;
    *(uint8_t*)0x7fff001fee0e = t908;
    *(uint8_t*)0x7fff001fee0d = t909;
    *(uint8_t*)0x7fff001fee0c = t910;
    *(uint8_t*)0x7fff001fee0b = t911;
    *(uint8_t*)0x7fff001fee0a = t912;
    *(uint8_t*)0x7fff001fee09 = t913;
    *(uint64_t*)0x7fff001fee08 = v8850;

    // 0x1429b4cad: cmp r12, r9
    *(bytes<0>*)<sym> = 0x689cb4fc43575b60;

    // 0x1429b4cc6: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v8839;

    // 0x1429b4cfd: mov qword ptr [rsi + rcx], r15
    *(uint64_t*)0x7fff001fedd8 = v8391;

    // 0x1429b4d89: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v9155;

    // 0x1429b4db2: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v9251;

    // 0x1429b4e04: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429b4e4c: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t914;
    *(uint8_t*)0x7fff001fedc6 = t915;
    *(uint8_t*)0x7fff001fedc5 = t916;
    *(uint8_t*)0x7fff001fedc4 = t917;
    *(uint8_t*)0x7fff001fedc3 = t918;
    *(uint8_t*)0x7fff001fedc2 = t919;
    *(uint8_t*)0x7fff001fedc1 = t920;
    *(uint64_t*)0x7fff001fedc0 = v9509;

    // 0x1429b4e88: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v9493;

    // 0x1429b4ed7: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v9694;

    // 0x1429b4f2a: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t921;
    *(uint8_t*)0x7fff001feda6 = t922;
    *(uint8_t*)0x7fff001feda5 = t923;
    *(uint8_t*)0x7fff001feda4 = t924;
    *(uint8_t*)0x7fff001feda3 = t925;
    *(uint8_t*)0x7fff001feda2 = t926;
    *(uint8_t*)0x7fff001feda1 = t927;
    *(uint64_t*)0x7fff001feda0 = v9457;

    // 0x1429b4f6e: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v9678;

    // 0x1429b4f83: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v9917;

    // 0x1429b4f9e: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v9946;

    // 0x1429b4ffc: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v10043;

    // 0x1429b50fb: cmp r10, rcx
    *(bytes<0>*)<sym> = v10352;

    // 0x1429b5102: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1429b5182: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v10533;

    // 0x1429b519a: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v10468;

    // 0x1429b51c3: mov qword ptr [rcx + rdi], rsi
    *(uint64_t*)0x7fff001fedd8 = v10188;

    // 0x1429b51d5: mov qword ptr [rbp - 0xe8], r14
    *(uint64_t*)0x7fff001fed48 = v10464;

    // 0x1429b51ea: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429b51f1: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v10677;

    // 0x1429b5233: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v10757;

    // 0x1429b528c: mov byte ptr [r8 + rax], r10b
    *(uint8_t*)0x1af = 0x0;

    // 0x1429b534f: mov dword ptr [rcx + rax], edx
    *(uint8_t*)0x1ab = 0x0;
    *(uint8_t*)0x1aa = 0x0;
    *(uint8_t*)0x1a9 = 0x0;
    *(uint8_t*)0x1a8 = 0x1;
    *(uint32_t*)0x1a8 = 0x1;

    // 0x1429b544b: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429b5453: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429b549e: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v11572;

    // 0x1429b556e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t928;
    *(uint8_t*)0x7fff001fed5e = t929;
    *(uint8_t*)0x7fff001fed5d = t930;
    *(uint8_t*)0x7fff001fed5c = t931;
    *(uint8_t*)0x7fff001fed5b = t932;
    *(uint8_t*)0x7fff001fed5a = t933;
    *(uint8_t*)0x7fff001fed59 = t934;
    *(uint64_t*)0x7fff001fed58 = v11809;

    // 0x1429b55aa: mov qword ptr [rcx + r12], r14
    *(uint64_t*)0x7fff001fed78 = v11514;

    // 0x1429b55c4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa3139721d3a177e5;

    // 0x1429b55f6: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v11958;

    // 0x1429b5604: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v11987;

    // 0x1429b5688: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v12143;

    // 0x1429b56af: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v12191;

    // 0x1429b56fa: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v12285;

    // 0x1429b5744: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v12367;

    // 0x1429b5783: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v12438;

    // 0x1429b5791: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v12469;

    // 0x1429b58bc: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v12811;

    // 0x1429b5919: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v12913;

    // 0x1429b596e: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v13027;

    // 0x1429b59c9: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v12969;

    // 0x1429b59d4: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v13180;

    // 0x1429b5a29: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v13067;

    // 0x1429b5aea: mov qword ptr [r12], rbx
    *(uint64_t*)0x7fff001fee40 = v13525;

    // 0x1429b5aee: mov qword ptr [r12 + 8], rsi
    *(uint64_t*)0x7fff001fee48 = v13324;

    // 0x1429b5af3: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t935;
    *(uint8_t*)0x7fff001fee76 = t936;
    *(uint8_t*)0x7fff001fee75 = t937;
    *(uint8_t*)0x7fff001fee74 = t938;
    *(uint8_t*)0x7fff001fee73 = t939;
    *(uint8_t*)0x7fff001fee72 = t940;
    *(uint8_t*)0x7fff001fee71 = t941;
    *(uint64_t*)0x7fff001fee70 = v13476;

    // 0x1429b5b10: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t942;
    *(uint8_t*)0x7fff001feece = t943;
    *(uint8_t*)0x7fff001feecd = t944;
    *(uint8_t*)0x7fff001feecc = t945;
    *(uint8_t*)0x7fff001feecb = t946;
    *(uint8_t*)0x7fff001feeca = t947;
    *(uint8_t*)0x7fff001feec9 = t948;
    *(uint64_t*)0x7fff001feec8 = v13589;

    // 0x1429b5b91: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fef28 = v13760;

    // 0x1429b5beb: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v13880;

    // 0x1429b5c43: mov qword ptr [r12 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v13986;

    // 0x1429b5d4f: cmp r9, r8
    *(bytes<0>*)<sym> = t949;

    // 0x1429b5d52: adc edi, r10d
    *(bytes<0>*)<sym> = t950;

    // 0x1429b5da8: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v14397;

    // 0x1429b5e19: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v14504;

    // 0x1429b5e6d: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v14605;

    // 0x1429b5e86: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v14634;

    // 0x1423b6ea3: push rbp
    *(uint8_t*)0x7fff001fee37 = t951;
    *(uint8_t*)0x7fff001fee36 = t952;
    *(uint8_t*)0x7fff001fee35 = t953;
    *(uint8_t*)0x7fff001fee34 = t954;
    *(uint8_t*)0x7fff001fee33 = t955;
    *(uint8_t*)0x7fff001fee32 = t956;
    *(uint8_t*)0x7fff001fee31 = t957;
    *(uint64_t*)0x7fff001fee30 = v14873;

    // 0x1423b6ecf: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe62eed4cbe2d1272;

    // 0x1423b6eed: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7059337cdba6d00;

    // 0x1423b6f00: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7059337cdba6cff;

    // 0x1423b6f06: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v14970;

    // 0x1423b6f16: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v14930;

    // 0x1423b6f47: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v15049;

    // 0x1423b6f5b: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x37;
    *(uint8_t*)0x7fff001fed46 = 0x8a;
    *(uint8_t*)0x7fff001fed45 = 0x38;
    *(uint8_t*)0x7fff001fed44 = 0x50;
    *(uint8_t*)0x7fff001fed43 = 0x57;
    *(uint8_t*)0x7fff001fed42 = 0xf1;
    *(uint8_t*)0x7fff001fed41 = 0x98;
    *(uint64_t*)0x7fff001fed40 = v15070;

    // 0x1423b6f98: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t958;
    *(uint8_t*)0x7fff001fed4e = t959;
    *(uint8_t*)0x7fff001fed4d = t960;
    *(uint8_t*)0x7fff001fed4c = t961;
    *(uint8_t*)0x7fff001fed4b = t962;
    *(uint8_t*)0x7fff001fed4a = t963;
    *(uint8_t*)0x7fff001fed49 = t964;
    *(uint64_t*)0x7fff001fed48 = v15133;

    // 0x1423b6fa7: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t965;
    *(uint8_t*)0x7fff001fed2e = t966;
    *(uint8_t*)0x7fff001fed2d = t967;
    *(uint8_t*)0x7fff001fed2c = t968;
    *(uint8_t*)0x7fff001fed2b = t969;
    *(uint8_t*)0x7fff001fed2a = t970;
    *(uint8_t*)0x7fff001fed29 = t971;
    *(uint64_t*)0x7fff001fed28 = v15152;

    // 0x1423b6fb4: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v14932;

    // 0x1423b6fbe: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v15192;

    // 0x1423b6fcc: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4898800992346853;

    // 0x1423b6fcf: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1423b6fdf: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4898800992346854;

    // 0x1423b706a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v15368;

    // 0x1423b7075: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v15395;

    // 0x1423b70e4: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b70ec: cmp rsi, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b7117: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xc8;
    *(uint8_t*)0x7fff001fed66 = 0xe7;
    *(uint8_t*)0x7fff001fed65 = 0x6a;
    *(uint8_t*)0x7fff001fed64 = 0x46;
    *(uint8_t*)0x7fff001fed63 = 0x38;
    *(uint8_t*)0x7fff001fed62 = 0xf9;
    *(uint8_t*)0x7fff001fed61 = 0xbe;
    *(uint64_t*)0x7fff001fed60 = v15603;

    // 0x1423b7208: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x14;
    *(uint8_t*)0x7fff001fed81 = 0xff;
    *(uint64_t*)0x7fff001fed80 = v15902;

    // 0x1423b7212: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0xec;
    *(uint8_t*)0x7fff001fed56 = 0x16;
    *(uint8_t*)0x7fff001fed55 = 0x43;
    *(uint8_t*)0x7fff001fed54 = 0xc9;
    *(uint8_t*)0x7fff001fed53 = 0xa0;
    *(uint8_t*)0x7fff001fed52 = 0xb6;
    *(uint8_t*)0x7fff001fed51 = 0x9a;
    *(uint64_t*)0x7fff001fed50 = v15921;

    // 0x1423b7268: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x90ae00e4585c9b18;

    // 0x1423b7278: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v16037;

    // 0x1423b733d: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v16265;

    // 0x1423b735b: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v15713;

    // 0x1423b7393: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd42620e5affb12cd;

    // 0x1423b73c8: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v16430;

    // 0x1423b74bb: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v16716;

    // 0x1423b74d6: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t972;
    *(uint8_t*)0x7fff001fed96 = t973;
    *(uint8_t*)0x7fff001fed95 = t974;
    *(uint8_t*)0x7fff001fed94 = t975;
    *(uint8_t*)0x7fff001fed93 = t976;
    *(uint8_t*)0x7fff001fed92 = t977;
    *(uint8_t*)0x7fff001fed91 = t978;
    *(uint64_t*)0x7fff001fed90 = v16554;

    // 0x1423b750f: cmp r9, rcx
    *(bytes<0>*)<sym> = t979;

    // 0x1423b751b: movzx ecx, dl
    *(bytes<0>*)<sym> = t980;
    *(bytes<0>*)<sym> = t981;

    // 0x1423b751e: and esi, ecx
    *(bytes<0>*)<sym> = t982;

    // 0x1423b7523: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t983;
    *(uint8_t*)0x7fff001fedbe = t984;
    *(uint8_t*)0x7fff001fedbd = t985;
    *(uint8_t*)0x7fff001fedbc = t986;
    *(uint8_t*)0x7fff001fedbb = t987;
    *(uint8_t*)0x7fff001fedba = t988;
    *(uint8_t*)0x7fff001fedb9 = t989;
    *(uint64_t*)0x7fff001fedb8 = v16839;

    // 0x1423b755c: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x8a;
    *(uint8_t*)0x7fff001fede6 = 0xe0;
    *(uint8_t*)0x7fff001fede5 = 0x28;
    *(uint8_t*)0x7fff001fede4 = 0x7f;
    *(uint8_t*)0x7fff001fede3 = 0xee;
    *(uint8_t*)0x7fff001fede2 = 0xa;
    *(uint8_t*)0x7fff001fede1 = 0xa1;
    *(uint64_t*)0x7fff001fede0 = v16504;

    // 0x1423b7566: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x3b;
    *(uint8_t*)0x7fff001fedde = 0xde;
    *(uint8_t*)0x7fff001feddd = 0x87;
    *(uint8_t*)0x7fff001feddc = 0xd7;
    *(uint8_t*)0x7fff001feddb = 0x36;
    *(uint8_t*)0x7fff001fedda = 0x8e;
    *(uint8_t*)0x7fff001fedd9 = 0x1d;
    *(uint64_t*)0x7fff001fedd8 = v16733;

    // 0x1423b7663: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t990;
    *(uint8_t*)0x7fff001fedd6 = t991;
    *(uint8_t*)0x7fff001fedd5 = t992;
    *(uint8_t*)0x7fff001fedd4 = t993;
    *(uint8_t*)0x7fff001fedd3 = t994;
    *(uint8_t*)0x7fff001fedd2 = t995;
    *(uint8_t*)0x7fff001fedd1 = t996;
    *(uint64_t*)0x7fff001fedd0 = v17230;

    // 0x1423b7667: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0xa1;
    *(uint8_t*)0x7fff001fee06 = 0x78;
    *(uint8_t*)0x7fff001fee05 = 0x2b;
    *(uint8_t*)0x7fff001fee04 = 0xd8;
    *(uint8_t*)0x7fff001fee03 = 0xb8;
    *(uint8_t*)0x7fff001fee02 = 0xd9;
    *(uint8_t*)0x7fff001fee01 = 0x79;
    *(uint64_t*)0x7fff001fee00 = v14900;

    // 0x1423b7697: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v17296;

    // 0x1423b76a5: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v13523;

    // 0x1423b76ad: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x4e;
    *(uint8_t*)0x7fff001fedae = 0x66;
    *(uint8_t*)0x7fff001fedad = 0xaa;
    *(uint8_t*)0x7fff001fedac = 0xb3;
    *(uint8_t*)0x7fff001fedab = 0xa5;
    *(uint8_t*)0x7fff001fedaa = 0x59;
    *(uint8_t*)0x7fff001feda9 = 0x26;
    *(uint64_t*)0x7fff001feda8 = v17338;

    // 0x1423b76c1: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xff;
    *(uint8_t*)0x7fff001fedb6 = 0x51;
    *(uint8_t*)0x7fff001fedb5 = 0xaf;
    *(uint8_t*)0x7fff001fedb4 = 0xd7;
    *(uint8_t*)0x7fff001fedb3 = 0xed;
    *(uint8_t*)0x7fff001fedb2 = 0x55;
    *(uint8_t*)0x7fff001fedb1 = 0x8c;
    *(uint64_t*)0x7fff001fedb0 = v17353;

    // 0x1423b76cd: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t997;
    *(uint8_t*)0x7fff001feda6 = t998;
    *(uint8_t*)0x7fff001feda5 = t999;
    *(uint8_t*)0x7fff001feda4 = t1000;
    *(uint8_t*)0x7fff001feda3 = t1001;
    *(uint8_t*)0x7fff001feda2 = t1002;
    *(uint8_t*)0x7fff001feda1 = t1003;
    *(uint64_t*)0x7fff001feda0 = v17366;

    // 0x1423b76dc: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t1004;
    *(uint8_t*)0x7fff001fee0e = t1005;
    *(uint8_t*)0x7fff001fee0d = t1006;
    *(uint8_t*)0x7fff001fee0c = t1007;
    *(uint8_t*)0x7fff001fee0b = t1008;
    *(uint8_t*)0x7fff001fee0a = t1009;
    *(uint8_t*)0x7fff001fee09 = t1010;
    *(uint64_t*)0x7fff001fee08 = v17379;

    // 0x1423b76e8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v17392;

    // 0x1423b7701: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v17409;

    // 0x1423b7717: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v17426;

    // 0x1423b7753: mov qword ptr [r12 + rcx], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v17483;

    // 0x1423b779a: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v17496;

    // 0x1423b77a4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t1011;
    *(uint8_t*)0x7fff001fee1e = t1012;
    *(uint8_t*)0x7fff001fee1d = t1013;
    *(uint8_t*)0x7fff001fee1c = t1014;
    *(uint8_t*)0x7fff001fee1b = t1015;
    *(uint8_t*)0x7fff001fee1a = t1016;
    *(uint8_t*)0x7fff001fee19 = t1017;
    *(uint64_t*)0x7fff001fee18 = v17606;

    // 0x1423b7810: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t1018;
    *(uint8_t*)0x7fff001fee46 = t1019;
    *(uint8_t*)0x7fff001fee45 = t1020;
    *(uint8_t*)0x7fff001fee44 = t1021;
    *(uint8_t*)0x7fff001fee43 = t1022;
    *(uint8_t*)0x7fff001fee42 = t1023;
    *(uint8_t*)0x7fff001fee41 = t1024;
    *(uint64_t*)0x7fff001fee40 = v17614;

    // 0x1423b7814: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t1025;
    *(uint8_t*)0x7fff001fee4e = t1026;
    *(uint8_t*)0x7fff001fee4d = t1027;
    *(uint8_t*)0x7fff001fee4c = t1028;
    *(uint8_t*)0x7fff001fee4b = t1029;
    *(uint8_t*)0x7fff001fee4a = t1030;
    *(uint8_t*)0x7fff001fee49 = t1031;
    *(uint64_t*)0x7fff001fee48 = v17774;

    // 0x1423b7848: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t1032;
    *(uint8_t*)0x7fff001fee76 = t1033;
    *(uint8_t*)0x7fff001fee75 = t1034;
    *(uint8_t*)0x7fff001fee74 = t1035;
    *(uint8_t*)0x7fff001fee73 = t1036;
    *(uint8_t*)0x7fff001fee72 = t1037;
    *(uint8_t*)0x7fff001fee71 = t1038;
    *(uint64_t*)0x7fff001fee70 = v17850;

    // 0x1423b7876: cmp r15, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b7883: cmp r15, rdx
    *(bytes<0>*)<sym> = v17895;

    // 0x1423b78a1: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t1039;
    *(uint8_t*)0x7fff001fef2e = t1040;
    *(uint8_t*)0x7fff001fef2d = t1041;
    *(uint8_t*)0x7fff001fef2c = t1042;
    *(uint8_t*)0x7fff001fef2b = t1043;
    *(uint8_t*)0x7fff001fef2a = t1044;
    *(uint8_t*)0x7fff001fef29 = t1045;
    *(uint64_t*)0x7fff001fef28 = v17986;

    // 0x1423b78d5: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t1046;
    *(uint8_t*)0x7fff001fef36 = t1047;
    *(uint8_t*)0x7fff001fef35 = t1048;
    *(uint8_t*)0x7fff001fef34 = t1049;
    *(uint8_t*)0x7fff001fef33 = t1050;
    *(uint8_t*)0x7fff001fef32 = t1051;
    *(uint8_t*)0x7fff001fef31 = t1052;
    *(uint64_t*)0x7fff001fef30 = v18053;

    // 0x1423b78eb: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t1053;
    *(uint8_t*)0x7fff001fef3e = t1054;
    *(uint8_t*)0x7fff001fef3d = t1055;
    *(uint8_t*)0x7fff001fef3c = t1056;
    *(uint8_t*)0x7fff001fef3b = t1057;
    *(uint8_t*)0x7fff001fef3a = t1058;
    *(uint8_t*)0x7fff001fef39 = t1059;
    *(uint64_t*)0x7fff001fef38 = v18078;

    // 0x1423b792c: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t1060;
    *(uint8_t*)0x7fff001fef46 = t1061;
    *(uint8_t*)0x7fff001fef45 = t1062;
    *(uint8_t*)0x7fff001fef44 = t1063;
    *(uint8_t*)0x7fff001fef43 = t1064;
    *(uint8_t*)0x7fff001fef42 = t1065;
    *(uint8_t*)0x7fff001fef41 = t1066;
    *(uint64_t*)0x7fff001fef40 = v18140;

    // 0x1423b7951: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t1067;
    *(uint8_t*)0x7fff001fef96 = t1068;
    *(uint8_t*)0x7fff001fef95 = t1069;
    *(uint8_t*)0x7fff001fef94 = t1070;
    *(uint8_t*)0x7fff001fef93 = t1071;
    *(uint8_t*)0x7fff001fef92 = t1072;
    *(uint8_t*)0x7fff001fef91 = t1073;
    *(uint64_t*)0x7fff001fef90 = v18173;

    // 0x1423b7975: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t1074;
    *(uint8_t*)0x7fff001fef9e = t1075;
    *(uint8_t*)0x7fff001fef9d = t1076;
    *(uint8_t*)0x7fff001fef9c = t1077;
    *(uint8_t*)0x7fff001fef9b = t1078;
    *(uint8_t*)0x7fff001fef9a = t1079;
    *(uint8_t*)0x7fff001fef99 = t1080;
    *(uint64_t*)0x7fff001fef98 = v18204;

    // 0x1423b7992: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v18239;

    // 0x1423b79fb: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v18348;

    // 0x1423b7a0d: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v18367;

    // 0x1423b7a1f: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v18380;

    // 0x1423b7a3b: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v18403;

    // 0x140411b47: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x1b;
    *(uint64_t*)0x7fff001fee38 = 0x140411b4c;

    // 0x140411b54: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x1b;
    *(uint64_t*)0x7fff001feff8 = 0x140411b58;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1081;
    *(uint8_t*)0x7fff001feff6 = t1082;
    *(uint8_t*)0x7fff001feff5 = t1083;
    *(uint8_t*)0x7fff001feff4 = t1084;
    *(uint8_t*)0x7fff001feff3 = t1085;
    *(uint8_t*)0x7fff001feff2 = t1086;
    *(uint8_t*)0x7fff001feff1 = t1087;
    *(uint64_t*)0x7fff001feff0 = v18670;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1088;
    *(uint8_t*)0x7fff001fefee = t1089;
    *(uint8_t*)0x7fff001fefed = t1090;
    *(uint8_t*)0x7fff001fefec = t1091;
    *(uint8_t*)0x7fff001fefeb = t1092;
    *(uint8_t*)0x7fff001fefea = t1093;
    *(uint8_t*)0x7fff001fefe9 = t1094;
    *(uint64_t*)0x7fff001fefe8 = v18678;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1095;
    *(uint8_t*)0x7fff001fefe6 = t1096;
    *(uint8_t*)0x7fff001fefe5 = t1097;
    *(uint8_t*)0x7fff001fefe4 = t1098;
    *(uint8_t*)0x7fff001fefe3 = t1099;
    *(uint8_t*)0x7fff001fefe2 = t1100;
    *(uint8_t*)0x7fff001fefe1 = t1101;
    *(uint64_t*)0x7fff001fefe0 = v18710;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1102;
    *(uint8_t*)0x7fff001fefde = t1103;
    *(uint8_t*)0x7fff001fefdd = t1104;
    *(uint8_t*)0x7fff001fefdc = t1105;
    *(uint8_t*)0x7fff001fefdb = t1106;
    *(uint8_t*)0x7fff001fefda = t1107;
    *(uint8_t*)0x7fff001fefd9 = t1108;
    *(uint64_t*)0x7fff001fefd8 = v18708;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t1109;
    *(uint8_t*)0x7fff001fefa6 = t1110;
    *(uint8_t*)0x7fff001fefa5 = t1111;
    *(uint8_t*)0x7fff001fefa4 = t1112;
    *(uint8_t*)0x7fff001fefa3 = t1113;
    *(uint8_t*)0x7fff001fefa2 = t1114;
    *(uint8_t*)0x7fff001fefa1 = t1115;
    *(uint64_t*)0x7fff001fefa0 = v18792;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v18829;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t1116;
    *(uint8_t*)0x7fff001fef96 = t1117;
    *(uint8_t*)0x7fff001fef95 = t1118;
    *(uint8_t*)0x7fff001fef94 = t1119;
    *(uint8_t*)0x7fff001fef93 = t1120;
    *(uint8_t*)0x7fff001fef92 = t1121;
    *(uint8_t*)0x7fff001fef91 = t1122;
    *(uint64_t*)0x7fff001fef90 = v18842;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t1123;
```
