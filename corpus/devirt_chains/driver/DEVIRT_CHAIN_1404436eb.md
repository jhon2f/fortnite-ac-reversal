# Devirtualized pseudocode — chain driver_1404436eb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404436eb` |
| seed | `0xd2cb6fb57b4a254c` |
| insns_emulated | `4000` |
| expected_insns | `1873` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd255ea` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1743 |
| raw mem_writes | 6049 |
| stmts after lifting | 3815 |
| constant-only writes before fold | 1907 |
| constant-only writes after fold  | 1907 |
| byte-stores coalesced | 199 |
| stmts killed by DCE | 1082 |
| CSE duplicate RHS avoided | 81 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.74 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x14032d4d0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd255ec
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2807)
    t2 = zext<?>(v2812)
    t3 = (v2820 >> 0x1c)
    t4 = concat(0x0, ((v2851 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v2859)
    t6 = (v2868 << 0x1c)
    t7 = (v2813 | v2870)
    t8 = (v2884 >> 0x38)
    t9 = concat(extract<63:8>(v2860), ((v2920 == 1) ? 0x1 : 0x0))
   t10 = concat(0x0, (((v2851 == 1) ? 0x1 : 0x0) & ((v2920 == 1) ? 0x1 : 0x0)))
   t11 = concat(0x0, ((((v2851 == 1) ? 0x1 : 0x0) & ((v2920 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2897)))
   t12 = zext<?>(v2940)
   t13 = (v2941 << 0x38)
   t14 = (v2877 & v2950)
   t15 = (v2952 | v2943)
   t16 = (v3017 - v2959)
   t17 = (v3249 - v3247)
   t18 = (v3239 * v3161)
   t19 = zext<?>(v3274)
   t20 = zext<?>(v3277)
   t21 = (v3305 >> 0x1c)
   t22 = concat(0x0, (((~(v3323) & ~(v3327)) == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v3331)
   t24 = (v3340 << 0x1c)
   t25 = (v3278 | v3350)
   t26 = (v3259 >> 0x38)
   t27 = zext<?>(v3386)
   t28 = concat(0x0, (((~(v3396) & ~(v3400)) == 1) ? 0x1 : 0x0))
   t29 = concat(0x0, ((v3409 == 1) ? 0x1 : 0x0))
   t30 = concat(0x0, ((((~(v3323) & ~(v3327)) == 1) ? 0x1 : 0x0) & ((v3409 == 1) ? 0x1 : 0x0)))
   t31 = concat(0x0, (((((~(v3323) & ~(v3327)) == 1) ? 0x1 : 0x0) & ((v3409 == 1) ? 0x1 : 0x0)) | (((~(v3396) & ~(v3400)) == 1) ? 0x1 : 0x0)))
   t32 = concat(0x0, ((((((~(v3323) & ~(v3327)) == 1) ? 0x1 : 0x0) & ((v3409 == 1) ? 0x1 : 0x0)) | (((~(v3396) & ~(v3400)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3378)))
   t33 = zext<?>(v3436)
   t34 = (v3437 << 0x38)
   t35 = (v3446 & v2950)
   t36 = (v3448 | v3439)
   t37 = (v3464 ^ v3462)
   t38 = (v3468 * v3462)
   t39 = (v3479 >> 0x3c)
   t40 = (v3488 >> 0x20)
   t41 = (v3490 >> (zext<64>(extract<7:0>(v3481)) & 0x3f))
   t42 = (v3497 ^ v3475)
   t43 = (v3515 ^ v3513)
   t44 = (v3519 * v3513)
   t45 = (v3530 >> 0x3c)
   t46 = (v3539 >> 0x20)
   t47 = (v3541 >> (zext<64>(extract<7:0>(v3532)) & 0x3f))
   t48 = (v3511 * v3462)
   t49 = (v3548 ^ v3526)
   t50 = (v3559 * v3513)
   t51 = (v3566 ^ v3555)
   t52 = (v3577 ^ v3570)
   t53 = concat(0x0, ((v3591 == 1) ? 0x1 : 0x0))
   t54 = (v3619 ^ v3606)
   t55 = (v3621 * v3606)
   t56 = (v3632 >> 0x3c)
   t57 = (v3641 >> 0x20)
   t58 = (v3643 >> (zext<64>(extract<7:0>(v3634)) & 0x3f))
   t59 = (v3650 ^ v3628)
   t60 = (v3657 * v3606)
   t61 = (v3664 ^ v3555)
   t62 = (v3686 ^ v3668)
   t63 = concat(0x0, ((v3693 == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v3710)
   t65 = (v3729 ^ v3727)
   t66 = (v3731 * v3727)
   t67 = (v3742 >> 0x3c)
   t68 = (v3751 >> 0x20)
   t69 = (v3753 >> (zext<64>(extract<7:0>(v3744)) & 0x3f))
   t70 = (v3760 ^ v3738)
   t71 = (v3767 * v3727)
   t72 = (v3774 ^ v3555)
   t73 = (v3785 ^ v3778)
   t74 = concat(0x0, ((v3792 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v3818)
   t76 = (v3251 * v3819)
   t77 = (v3855 - v3826)
   t78 = (v3826 + v3845)
   t79 = (v4158 * v3830)
   t80 = (v3847 - v4166)
   t81 = (v4166 + v3845)
   t82 = zext<?>(v5696)
   t83 = zext<?>(v5705)
   t84 = zext<?>(v5708)
   t85 = zext<?>(v5717)
   t86 = concat(0x0, (((~(v5763) & ~(v5767)) == 1) ? 0x1 : 0x0))
   t87 = concat(0x0, ((v5783 == 0) ? 0x1 : 0x0))
   t88 = zext<?>(v5789)
   t89 = zext<?>(v5798)
   t90 = zext<?>(v5801)
   t91 = zext<?>(v5818)
   t92 = (v5810 << 0x1c)
   t93 = (v5718 | v5826)
   t94 = zext<?>(v5840)
   t95 = concat(extract<63:8>(v5841), ((v5863 == 0) ? 0x1 : 0x0))
   t96 = concat(0x7ffdc01fae, ((v5863 == 1) ? 0x1 : 0x0))
   t97 = concat(0x0, (((v5783 == 0) ? 0x1 : 0x0) & ((v5863 == 1) ? 0x1 : 0x0)))
   t98 = concat(0x0, ((((v5783 == 0) ? 0x1 : 0x0) & ((v5863 == 1) ? 0x1 : 0x0)) | ((v5863 == 0) ? 0x1 : 0x0)))
   t99 = concat(extract<63:8>(v5819), (((~(v5885) & ~(v5889)) == 1) ? 0x1 : 0x0))
  t100 = concat(extract<63:8>(v5802), ((v5898 == 1) ? 0x1 : 0x0))
  t101 = concat(0x0, (((((v5783 == 0) ? 0x1 : 0x0) & ((v5863 == 1) ? 0x1 : 0x0)) | ((v5863 == 0) ? 0x1 : 0x0)) + v2912))
  t102 = concat(0x0, -((((((v5783 == 0) ? 0x1 : 0x0) & ((v5863 == 1) ? 0x1 : 0x0)) | ((v5863 == 0) ? 0x1 : 0x0)) + v2912)))
  t103 = concat(0x0, ((((~(v5763) & ~(v5767)) == 1) ? 0x1 : 0x0) & ((v5898 == 1) ? 0x1 : 0x0)))
  t104 = concat(0x0, (((((~(v5763) & ~(v5767)) == 1) ? 0x1 : 0x0) & ((v5898 == 1) ? 0x1 : 0x0)) | (((~(v5885) & ~(v5889)) == 1) ? 0x1 : 0x0)))
  t105 = concat(0x0, (-((((((v5783 == 0) ? 0x1 : 0x0) & ((v5863 == 1) ? 0x1 : 0x0)) | ((v5863 == 0) ? 0x1 : 0x0)) + v2912)) + (((((~(v5763) & ~(v5767)) == 1) ? 0x1 : 0x0) & ((v5898 == 1) ? 0x1 : 0x0)) | (((~(v5885) & ~(v5889)) == 1) ? 0x1 : 0x0))))
  t106 = (v5833 & v5940)
  t107 = zext<?>(v5950)
  t108 = (v5951 << 0x38)
  t109 = (v5942 | v5953)
  t110 = (v5969 ^ v5967)
  t111 = (v5971 * v5967)
  t112 = (v5982 >> 0x3c)
  t113 = (v5991 >> 0x20)
  t114 = (v5993 >> (zext<64>(extract<7:0>(v5984)) & 0x3f))
  t115 = (v6000 ^ v5978)
  t116 = (v6016 ^ v6014)
  t117 = (v6018 * v6014)
  t118 = (v6029 >> 0x3c)
  t119 = (v6038 >> 0x20)
  t120 = (v6040 >> (zext<64>(extract<7:0>(v6031)) & 0x3f))
  t121 = (v6007 * v5967)
  t122 = (v6047 ^ v6025)
  t123 = (v6058 * v6014)
  t124 = (v6065 ^ v6054)
  t125 = (v6076 ^ v6069)
  t126 = concat(0x0, ((v6090 == 1) ? 0x1 : 0x0))
  t127 = (v6107 ^ v6105)
  t128 = (v6109 * v6105)
  t129 = (v6120 >> 0x3c)
  t130 = (v6129 >> 0x20)
  t131 = (v6131 >> (zext<64>(extract<7:0>(v6122)) & 0x3f))
  t132 = (v6138 ^ v6116)
  t133 = (v6145 * v6105)
  t134 = (v6152 ^ v6054)
  t135 = (v6174 ^ v6156)
  t136 = concat(0x0, ((v6188 == 1) ? 0x1 : 0x0))
  t137 = (v6201 ^ v6199)
  t138 = (v6203 * v6199)
  t139 = (v6214 >> 0x3c)
  t140 = (v6223 >> 0x20)
  t141 = (v6225 >> (zext<64>(extract<7:0>(v6216)) & 0x3f))
  t142 = (v6232 ^ v6210)
  t143 = (v6239 * v6199)
  t144 = (v6246 ^ v6054)
  t145 = (v6257 ^ v6250)
  t146 = concat(0x0, ((v6271 == 1) ? 0x1 : 0x0))
  t147 = (v6183 | v6085)
  t148 = (v6266 | v3787)
  t149 = (v6289 | v6282)
  t150 = (v6296 | v3586)
  t151 = (v6303 | v3688)
  t152 = concat(0x0, ((v6322 == 0) ? 0x1 : 0x0))
  t153 = (v5632 * v6324)
  t154 = (v6359 + v5611)
  t155 = (v6330 - v6374)
  t156 = (v6390 + v6398)
  t157 = (v6422 - v6374)
  t158 = (v6429 - v6416)
  t159 = (v6445 + v6437)
  t160 = (v6374 + v6455)
  t161 = (v6457 + v6416)
  t162 = (v6649 * v6324)
  t163 = (v6671 - v6657)
  t164 = (v6687 + v6679)
  t165 = (v6647 + v6657)
  t166 = (v6706 - v6657)
  t167 = (v6714 + v6732)
  t168 = (v6722 - v6732)
  t169 = (v6763 + v6755)
  t170 = -(v6784)
  t171 = (v6555 - v6784)
  t172 = (v6798 - v6794)
  t173 = (v6794 + v6784)
  t174 = (v7158 * v6324)
  t175 = (v7166 + v7125)
  t176 = (v7172 - v7197)
  t177 = (v7211 + v7219)
  t178 = (v7243 - v7197)
  t179 = (v7250 - v7237)
  t180 = (v7266 + v7258)
  t181 = (v7197 + v7132)
  t182 = (v7276 + v7237)
  t183 = (v7853 ^ v7851)
  t184 = (v7855 * v7851)
  t185 = (v7866 >> 0x3c)
  t186 = (v7875 >> 0x20)
  t187 = (v7877 >> (zext<64>(extract<7:0>(v7868)) & 0x3f))
  t188 = (v7884 ^ v7862)
  t189 = (v7895 * v7851)
  t190 = (v7902 ^ v3555)
  t191 = zext<?>(v7924)
  t192 = zext<?>(v7927)
  t193 = zext<?>(v7937)
  t194 = zext<?>(v7945)
  t195 = zext<?>(v7953)
  t196 = (v5960 ^ v7972)
  t197 = (v7974 * v7972)
  t198 = (v7985 >> 0x3c)
  t199 = (v7994 >> 0x20)
  t200 = (v7996 >> (zext<64>(extract<7:0>(v7987)) & 0x3f))
  t201 = (v8003 ^ v7981)
  t202 = (v8010 * v7972)
  t203 = (v8017 ^ v6054)
  t204 = (v8038 + v8030)
  t205 = (v8030 + v8050)
  t206 = (v8052 * v3819)
  t207 = (v8042 - v8054)
  t208 = (v8066 + v8058)
  t209 = (v8068 * v7954)
  t210 = (v8076 + v8084)
  t211 = (v8250 - v8088)
  t212 = (v8597 - v8088)
  t213 = (v8599 - v8260)
  t214 = (v8615 + v8607)
  t215 = (v8669 + v8088)
  t216 = (v8690 - v8682)
  t217 = (v8712 - v8704)
  t218 = (v8726 ^ v8722)
  t219 = (v8728 * v8722)
  t220 = (v8739 >> 0x3c)
  t221 = (v8748 >> 0x20)
  t222 = (v8750 >> (zext<64>(extract<7:0>(v8741)) & 0x3f))
  t223 = (v8766 ^ v8764)
  t224 = (v8768 * v8764)
  t225 = (v8779 >> 0x3c)
  t226 = (v8788 >> 0x20)
  t227 = (v8790 >> (zext<64>(extract<7:0>(v8781)) & 0x3f))
  t228 = (v8757 ^ v8735)
  t229 = (v8804 * v8722)
  t230 = (v8797 ^ v8775)
  t231 = (v8815 * v8764)
  t232 = (v8822 ^ v8811)
  t233 = (v8877 ^ v8873)
  t234 = (v8879 * v8873)
  t235 = (v8890 >> 0x3c)
  t236 = (v8899 >> 0x20)
  t237 = (v8901 >> (zext<64>(extract<7:0>(v8892)) & 0x3f))
  t238 = (v8908 ^ v8886)
  t239 = (v8945 * v8873)
  t240 = (v8952 ^ v8811)
  t241 = concat(0x0, ((v8971 == 1) ? 0x1 : 0x0))
  t242 = (v8981 ^ v8979)
  t243 = (v8983 * v8979)
  t244 = (v8994 >> 0x3c)
  t245 = (v9003 >> 0x20)
  t246 = (v9005 >> (zext<64>(extract<7:0>(v8996)) & 0x3f))
  t247 = (v9012 ^ v8990)
  t248 = (v9036 * v8979)
  t249 = (v9043 ^ v8811)
  t250 = concat(extract<63:8>(v9047), ((v9062 == 1) ? 0x1 : 0x0))
  t251 = (v9072 ^ v9070)
  t252 = (v9074 * v9070)
  t253 = (v9085 >> 0x3c)
  t254 = (v9094 >> 0x20)
  t255 = (v9096 >> (zext<64>(extract<7:0>(v9087)) & 0x3f))
  t256 = (v9103 ^ v9081)
  t257 = (v9150 * v9070)
  t258 = (v9157 ^ v8811)
  t259 = (v9179 - v8088)
  t260 = (v9181 - v8260)
  t261 = (v9221 + v9213)
  t262 = (v8088 + v2792)
  t263 = (v9231 + v8669)
  t264 = (v9263 + v9255)
  t265 = zext<?>(v9273)
  t266 = concat(extract<63:8>(v9274), (((v8971 == 1) ? 0x1 : 0x0) & ((v8867 == 1) ? 0x1 : 0x0)))
  t267 = concat(extract<63:8>(v9274), ((((v8971 == 1) ? 0x1 : 0x0) & ((v8867 == 1) ? 0x1 : 0x0)) & ((v9062 == 1) ? 0x1 : 0x0)))
  t268 = zext<?>(v9291)
  t269 = (v9356 * v9358)
  t270 = (v9366 * v9364)
  t271 = (v9348 + v9370)
  t272 = (v9399 | v3819)
  t273 = (v9374 * v9401)
  t274 = (v9425 * v9432)
  t275 = (v9449 - v9419)
  t276 = (v9451 + v9434)
  t277 = (v9459 * v7954)
  t278 = (v9467 + v9419)
  t279 = (v9360 + v9471)
  t280 = (v9370 - v9471)
  t281 = (v9538 + v9588)
  t282 = (v9600 * v9368)
  t283 = (v9607 - v9471)
  t284 = (v9611 - v9588)
  t285 = (v9720 * v9368)
  t286 = (v9722 - v9471)
  t287 = (v9572 - v9588)
  t288 = (v9726 - v9588)
  t289 = (v9750 + v9432)
  t290 = (v9855 - v9857)
  t291 = zext<?>(v9949)
  t292 = zext<?>(v9954)
  t293 = zext<?>(v9964)
  t294 = zext<?>(v9967)
  t295 = zext<?>(v9975)
  t296 = zext<?>(v9984)
  t297 = zext<?>(v9987)
  t298 = zext<?>(v9996)
  t299 = zext<?>(v10005)
  t300 = (v10015 >> 0x1a)
  t301 = zext<?>(v10024)
  t302 = zext<?>(v10027)
  t303 = (v10042 >> 0x19)
  t304 = zext<?>(v10051)
  t305 = zext<?>(v10070)
  t306 = zext<?>(v10079)
  t307 = zext<?>(v10097)
  t308 = zext<?>(v10117)
  t309 = zext<?>(v10126)
  t310 = zext<?>(v10135)
  t311 = zext<?>(v10138)
  t312 = zext<?>(v10149)
  t313 = concat(0x0, ((v10170 == 0) ? 0x1 : 0x0))
  t314 = concat(0x0, (((~(v10187) & ~(v10191)) == 1) ? 0x1 : 0x0))
  t315 = concat(0x0, (((~(v10197) & ~(v10201)) == 1) ? 0x1 : 0x0))
  t316 = zext<?>(v10218)
  t317 = zext<?>(v10221)
  t318 = zext<?>(v10230)
  t319 = zext<?>(v10242)
  t320 = zext<?>(v10253)
  t321 = zext<?>(v10272)
  t322 = zext<?>(v10280)
  t323 = zext<?>(v10291)
  t324 = zext<?>(v10299)
  t325 = zext<?>(v10310)
  t326 = zext<?>(v10318)
  t327 = zext<?>(v10327)
  t328 = zext<?>(v10338)
  t329 = (v10328 << 0x1a)
  t330 = (v10346 | v10183)
  t331 = concat(0x0, ((v10369 == 1) ? 0x1 : 0x0))
  t332 = concat(0x0, ((v10390 == 1) ? 0x1 : 0x0))
  t333 = zext<?>(v10394)
  t334 = zext<?>(v10402)
  t335 = zext<?>(v10410)
  t336 = zext<?>(v10419)
  t337 = concat(0x0, ((v10440 == 1) ? 0x1 : 0x0))
  t338 = zext<?>(v10444)
  t339 = concat(0x0, (((~(v10461) & ~(v10465)) == 1) ? 0x1 : 0x0))
  t340 = zext<?>(v10469)
  t341 = zext<?>(v10477)
  t342 = (v10478 << 0x34)
  t343 = (v10353 & v10493)
  t344 = (v10495 - v9857)
  t345 = (v10502 + v10486)
  t346 = zext<?>(v10653)
  t347 = zext<?>(v10661)
  t348 = zext<?>(v10689)
  t349 = zext<?>(v10694)
  t350 = zext<?>(v10702)
  t351 = (v10726 >> 0x1a)
  t352 = zext<?>(v10735)
  t353 = zext<?>(v10738)
  t354 = zext<?>(v10746)
  t355 = zext<?>(v10749)
  t356 = concat(0x0, (((~(v10783) & ~(v10787)) == 1) ? 0x1 : 0x0))
  t357 = zext<?>(v10809)
  t358 = (v10810 << 0x1a)
  t359 = zext<?>(v10834)
  t360 = zext<?>(v10842)
  t361 = (v10651 >> 0x34)
  t362 = zext<?>(v10866)
  t363 = concat(0x0, (((~(v10938) & ~(v10942)) == 1) ? 0x1 : 0x0))
  t364 = zext<?>(v10963)
  t365 = zext<?>(v10972)
  t366 = concat(0x0, ((v10993 == 1) ? 0x1 : 0x0))
  t367 = zext<?>(v10997)
  t368 = zext<?>(v11005)
  t369 = zext<?>(v11013)
  t370 = zext<?>(v11022)
  t371 = zext<?>(v11039)
  t372 = (v11040 << 0x34)
  t373 = (v10827 & v11055)
  t374 = (v11057 | v11048)
  t375 = (v11087 - v11064)
  t376 = (v11149 | v3819)
  t377 = (v11407 + v3135)
  t378 = (v11446 - v6500)
  t379 = (v11456 + v11448)
  t380 = (v11480 + v3161)
  t381 = (v11548 * v11544)
  t382 = (v11550 + v9434)
  t383 = (v11562 * v11542)
  t384 = (v11544 * v11568)
  t385 = (v11570 + v11564)
  t386 = concat(0x684148a930825d, ((v9062 == 1) ? 0x1 : 0x0))
  t387 = concat(0x684148a930825d, (((v9062 == 1) ? 0x1 : 0x0) & ((v8971 == 1) ? 0x1 : 0x0)))
  t388 = concat(0x684148a930825d, ((((v9062 == 1) ? 0x1 : 0x0) & ((v8971 == 1) ? 0x1 : 0x0)) & ((v8867 == 1) ? 0x1 : 0x0)))
  t389 = zext<?>(v11667)
  t390 = zext<?>(v11684)
  t391 = (v10243 << 0x1a)
  t392 = (v11825 + v10013)
  t393 = zext<?>(v11844)
  t394 = zext<?>(v11855)
  t395 = (v11933 >> 0x34)
  t396 = (v11931 >> 0x33)
  t397 = zext<?>(v11949)
  t398 = zext<?>(v11961)
  t399 = zext<?>(v11964)
  t400 = zext<?>(v11972)
  t401 = concat(0x0, ((v11995 == 1) ? 0x1 : 0x0))
  t402 = zext<?>(v11999)
  t403 = concat(0x0, (((~(v12016) & ~(v12020)) == 1) ? 0x1 : 0x0))
  t404 = zext<?>(v12024)
  t405 = zext<?>(v12032)
  t406 = concat(extract<63:16>(v11935), (extract<15:0>(v11935) + zext<?>(v12043)))
  t407 = zext<?>(v12194)
  t408 = (v11832 & v12203)
  t409 = zext<?>(v12212)
  t410 = (v12213 << 0x34)
  t411 = (v12205 | v12221)
  t412 = (v12228 >> 0x1)
  t413 = (v12354 + v12356)
  t414 = (v12358 * v3819)
  t415 = (v12370 + v12366)
  t416 = (v12374 - v12372)
  t417 = (v12384 + v12376)
  t418 = (v12372 + v12400)
  t419 = (v12412 - v12404)
  t420 = (v12422 - v12372)
  t421 = (v12454 + v12446)
  t422 = (v12366 + v12400)
  t423 = (v12464 + v12370)
  t424 = (v12496 + v12488)
  t425 = (v12550 * v12552)
  t426 = (v12558 * v12552)
  t427 = (v12564 + v12560)
  t428 = (v12566 * v7954)
  t429 = (v12560 - v12574)
  t430 = (v12586 + v12578)
  t431 = (v12578 - v12596)
  t432 = (v12608 + v12600)
  t433 = (v12630 + v12622)
  t434 = (v12652 + v12644)
  t435 = (v12674 + v12666)
  t436 = (v12554 + v12370)
  t437 = (v12688 + v12574)
  t438 = (v12696 + v12596)
  t439 = (v12744 + v12736)
  t440 = (v12746 + v12051)
  t441 = (v12928 * v12926)
  t442 = (v12934 >> 0x20)
  t443 = (v12943 >> 0x3c)
  t444 = (v12936 >> (zext<64>(extract<7:0>(v12945)) & 0x3f))
  t445 = (v12952 ^ v12930)
  t446 = (v12961 * v12926)
  t447 = (v12968 ^ v12922)
  t448 = (v12924 << 0x30)
  t449 = (v12979 | v12818)
  t450 = (v12993 * v12972)
  t451 = -(v12995)
  t452 = (v13011 * v12972)
  t453 = (v13017 ^ v12922)
  t454 = (v13019 ^ v13013)
  t455 = (v13033 * v12972)
  t456 = (v13039 - v13035)
  t457 = extract<63:56>(v2048)
  t458 = extract<55:48>(v2048)
  t459 = extract<47:40>(v2048)
  t460 = extract<39:32>(v2048)
  t461 = extract<31:24>(v2048)
  t462 = extract<23:16>(v2048)
  t463 = extract<15:8>(v2048)
  t464 = extract<63:56>(v2050)
  t465 = extract<55:48>(v2050)
  t466 = extract<47:40>(v2050)
  t467 = extract<39:32>(v2050)
  t468 = extract<31:24>(v2050)
  t469 = extract<23:16>(v2050)
  t470 = extract<15:8>(v2050)
  t471 = extract<63:56>(v2054)
  t472 = extract<55:48>(v2054)
  t473 = extract<47:40>(v2054)
  t474 = extract<39:32>(v2054)
  t475 = extract<31:24>(v2054)
  t476 = extract<23:16>(v2054)
  t477 = extract<15:8>(v2054)
  t478 = extract<63:56>(v2058)
  t479 = extract<55:48>(v2058)
  t480 = extract<47:40>(v2058)
  t481 = extract<39:32>(v2058)
  t482 = extract<31:24>(v2058)
  t483 = extract<23:16>(v2058)
  t484 = extract<15:8>(v2058)
  t485 = extract<63:56>(v2056)
  t486 = extract<55:48>(v2056)
  t487 = extract<47:40>(v2056)
  t488 = extract<39:32>(v2056)
  t489 = extract<31:24>(v2056)
  t490 = extract<23:16>(v2056)
  t491 = extract<15:8>(v2056)
  t492 = extract<63:56>(v2051)
  t493 = extract<55:48>(v2051)
  t494 = extract<47:40>(v2051)
  t495 = extract<39:32>(v2051)
  t496 = extract<31:24>(v2051)
  t497 = extract<23:16>(v2051)
  t498 = extract<15:8>(v2051)
  t499 = extract<63:56>(v2053)
  t500 = extract<55:48>(v2053)
  t501 = extract<47:40>(v2053)
  t502 = extract<39:32>(v2053)
  t503 = extract<31:24>(v2053)
  t504 = extract<23:16>(v2053)
  t505 = extract<15:8>(v2053)
  t506 = extract<63:56>(v2055)
  t507 = extract<55:48>(v2055)
  t508 = extract<47:40>(v2055)
  t509 = extract<39:32>(v2055)
  t510 = extract<31:24>(v2055)
  t511 = extract<23:16>(v2055)
  t512 = extract<15:8>(v2055)
  t513 = extract<63:56>(v2057)
  t514 = extract<55:48>(v2057)
  t515 = extract<47:40>(v2057)
  t516 = extract<39:32>(v2057)
  t517 = extract<31:24>(v2057)
  t518 = extract<23:16>(v2057)
  t519 = extract<15:8>(v2057)
  t520 = extract<63:56>(v2403)
  t521 = extract<55:48>(v2403)
  t522 = extract<47:40>(v2403)
  t523 = extract<39:32>(v2403)
  t524 = extract<31:24>(v2403)
  t525 = extract<23:16>(v2403)
  t526 = extract<15:8>(v2403)
  t527 = extract<63:56>(v2059)
  t528 = extract<55:48>(v2059)
  t529 = extract<47:40>(v2059)
  t530 = extract<39:32>(v2059)
  t531 = extract<31:24>(v2059)
  t532 = extract<23:16>(v2059)
  t533 = extract<15:8>(v2059)
  t534 = extract<63:56>(v2049)
  t535 = extract<55:48>(v2049)
  t536 = extract<47:40>(v2049)
  t537 = extract<39:32>(v2049)
  t538 = extract<31:24>(v2049)
  t539 = extract<23:16>(v2049)
  t540 = extract<15:8>(v2049)
  t541 = extract<31:0>((0x8 + v2805))
  t542 = (v2807 & 0xfffffff)
  t543 = extract<63:56>(v2824)
  t544 = extract<55:48>(v2824)
  t545 = extract<47:40>(v2824)
  t546 = extract<39:32>(v2824)
  t547 = extract<31:24>(v2824)
  t548 = extract<23:16>(v2824)
  t549 = extract<15:8>(v2824)
  t550 = (v2812 - 0x8)
  t551 = (extract<31:0>(v2824) + extract<31:0>(v2857))
  t552 = extract<63:56>(v2822)
  t553 = extract<55:48>(v2822)
  t554 = extract<47:40>(v2822)
  t555 = extract<39:32>(v2822)
  t556 = extract<31:24>(v2822)
  t557 = extract<23:16>(v2822)
  t558 = extract<15:8>(v2822)
  t559 = extract<63:56>(v2897)
  t560 = extract<55:48>(v2897)
  t561 = extract<47:40>(v2897)
  t562 = extract<39:32>(v2897)
  t563 = extract<31:24>(v2897)
  t564 = extract<23:16>(v2897)
  t565 = extract<15:8>(v2897)
  t566 = (v2859 & 0xfffffff)
  t567 = ((((v2851 == 1) ? 0x1 : 0x0) & ((v2920 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2897))
  t568 = zext<?>(v2939)
  t569 = extract<63:56>(v3031)
  t570 = extract<55:48>(v3031)
  t571 = extract<47:40>(v3031)
  t572 = extract<39:32>(v3031)
  t573 = extract<31:24>(v3031)
  t574 = extract<23:16>(v3031)
  t575 = extract<15:8>(v3031)
  t576 = extract<63:56>(v3044)
  t577 = extract<55:48>(v3044)
  t578 = extract<47:40>(v3044)
  t579 = extract<39:32>(v3044)
  t580 = extract<31:24>(v3044)
  t581 = extract<23:16>(v3044)
  t582 = extract<15:8>(v3044)
  t583 = extract<63:56>(v3057)
  t584 = extract<55:48>(v3057)
  t585 = extract<47:40>(v3057)
  t586 = extract<39:32>(v3057)
  t587 = extract<31:24>(v3057)
  t588 = extract<23:16>(v3057)
  t589 = extract<15:8>(v3057)
  t590 = extract<63:56>(v3070)
  t591 = extract<55:48>(v3070)
  t592 = extract<47:40>(v3070)
  t593 = extract<39:32>(v3070)
  t594 = extract<31:24>(v3070)
  t595 = extract<23:16>(v3070)
  t596 = extract<15:8>(v3070)
  t597 = extract<63:56>(v3109)
  t598 = extract<55:48>(v3109)
  t599 = extract<47:40>(v3109)
  t600 = extract<39:32>(v3109)
  t601 = extract<31:24>(v3109)
  t602 = extract<23:16>(v3109)
  t603 = extract<15:8>(v3109)
  t604 = extract<63:56>(v3135)
  t605 = extract<55:48>(v3135)
  t606 = extract<47:40>(v3135)
  t607 = extract<39:32>(v3135)
  t608 = extract<31:24>(v3135)
  t609 = extract<23:16>(v3135)
  t610 = extract<15:8>(v3135)
  t611 = extract<63:56>(v3148)
  t612 = extract<55:48>(v3148)
  t613 = extract<47:40>(v3148)
  t614 = extract<39:32>(v3148)
  t615 = extract<31:24>(v3148)
  t616 = extract<23:16>(v3148)
  t617 = extract<15:8>(v3148)
  t618 = extract<63:56>(v3161)
  t619 = extract<55:48>(v3161)
  t620 = extract<47:40>(v3161)
  t621 = extract<39:32>(v3161)
  t622 = extract<31:24>(v3161)
  t623 = extract<23:16>(v3161)
  t624 = extract<15:8>(v3161)
  t625 = extract<63:56>(v3174)
  t626 = extract<55:48>(v3174)
  t627 = extract<47:40>(v3174)
  t628 = extract<39:32>(v3174)
  t629 = extract<31:24>(v3174)
  t630 = extract<23:16>(v3174)
  t631 = extract<15:8>(v3174)
  t632 = extract<63:56>(v3187)
  t633 = extract<55:48>(v3187)
  t634 = extract<47:40>(v3187)
  t635 = extract<39:32>(v3187)
  t636 = extract<31:24>(v3187)
  t637 = extract<23:16>(v3187)
  t638 = extract<15:8>(v3187)
  t639 = extract<31:0>(v3259)
  t640 = (v3274 & 0xfffffff)
  t641 = -(v3277)
  t642 = (extract<31:0>(v3307) + extract<31:0>(v3329))
  t643 = (v3331 & 0xfffffff)
  t644 = -(v3386)
  t645 = ((((((~(v3323) & ~(v3327)) == 1) ? 0x1 : 0x0) & ((v3409 == 1) ? 0x1 : 0x0)) | (((~(v3396) & ~(v3400)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3378))
  t646 = zext<?>(v3435)
  t647 = extract<63:56>(v3586)
  t648 = extract<55:48>(v3586)
  t649 = extract<47:40>(v3586)
  t650 = extract<39:32>(v3586)
  t651 = extract<31:24>(v3586)
  t652 = extract<23:16>(v3586)
  t653 = extract<15:8>(v3586)
  t654 = extract<63:56>(v3517)
  t655 = extract<55:48>(v3517)
  t656 = extract<47:40>(v3517)
  t657 = extract<39:32>(v3517)
  t658 = extract<31:24>(v3517)
  t659 = extract<23:16>(v3517)
  t660 = extract<15:8>(v3517)
  t661 = extract<63:56>(v3555)
  t662 = extract<55:48>(v3555)
  t663 = extract<47:40>(v3555)
  t664 = extract<39:32>(v3555)
  t665 = extract<31:24>(v3555)
  t666 = extract<23:16>(v3555)
  t667 = extract<15:8>(v3555)
  t668 = extract<63:56>(v3688)
  t669 = extract<55:48>(v3688)
  t670 = extract<47:40>(v3688)
  t671 = extract<39:32>(v3688)
  t672 = extract<31:24>(v3688)
  t673 = extract<23:16>(v3688)
  t674 = extract<15:8>(v3688)
  t675 = (extract<31:0>(v3708) & extract<31:0>(v3604))
  t676 = extract<31:24>(v3710)
  t677 = extract<23:16>(v3710)
  t678 = extract<15:8>(v3710)
  t679 = extract<63:56>(v3787)
  t680 = extract<55:48>(v3787)
  t681 = extract<47:40>(v3787)
  t682 = extract<39:32>(v3787)
  t683 = extract<31:24>(v3787)
  t684 = extract<23:16>(v3787)
  t685 = extract<15:8>(v3787)
  t686 = extract<31:0>(v3807)
  t687 = (v3710 & extract<31:0>(v3807))
  t688 = extract<63:56>(v3819)
  t689 = extract<55:48>(v3819)
  t690 = extract<47:40>(v3819)
  t691 = extract<39:32>(v3819)
  t692 = extract<31:24>(v3818)
  t693 = extract<23:16>(v3818)
  t694 = extract<15:8>(v3818)
  t695 = -(extract<31:0>(v5694))
  t696 = extract<31:0>(v5694)
  t697 = -(v5705)
  t698 = (v5696 & 0xfffffff)
  t699 = -(v5717)
  t700 = (v5708 & 0xfffffff)
  t701 = (extract<31:0>(v5787) + extract<31:0>(v5785))
  t702 = extract<31:0>(v5769)
  t703 = (v5798 - v5789)
  t704 = (0xfffffff & v5801)
  t705 = -(v5789)
  t706 = (v5840 & 0xfffffff)
  t707 = -(v5818)
  t708 = (v5801 & 0xfffffff)
  t709 = (-((((((v5783 == 0) ? 0x1 : 0x0) & ((v5863 == 1) ? 0x1 : 0x0)) | ((v5863 == 0) ? 0x1 : 0x0)) + v2912)) + (((((~(v5763) & ~(v5767)) == 1) ? 0x1 : 0x0) & ((v5898 == 1) ? 0x1 : 0x0)) | (((~(v5885) & ~(v5889)) == 1) ? 0x1 : 0x0)))
  t710 = zext<?>(v5949)
  t711 = extract<63:56>(v6054)
  t712 = extract<55:48>(v6054)
  t713 = extract<47:40>(v6054)
  t714 = extract<39:32>(v6054)
  t715 = extract<31:24>(v6054)
  t716 = extract<23:16>(v6054)
  t717 = extract<15:8>(v6054)
  t718 = extract<31:0>(v6190)
  t719 = extract<31:0>(v6273)
  t720 = extract<63:56>(v6479)
  t721 = extract<55:48>(v6479)
  t722 = extract<47:40>(v6479)
  t723 = extract<39:32>(v6479)
  t724 = extract<31:24>(v6479)
  t725 = extract<23:16>(v6479)
  t726 = extract<15:8>(v6479)
  t727 = extract<63:56>(v6736)
  t728 = extract<55:48>(v6736)
  t729 = extract<47:40>(v6736)
  t730 = extract<39:32>(v6736)
  t731 = extract<31:24>(v6736)
  t732 = extract<23:16>(v6736)
  t733 = extract<15:8>(v6736)
  t734 = extract<63:56>(v6765)
  t735 = extract<55:48>(v6765)
  t736 = extract<47:40>(v6765)
  t737 = extract<39:32>(v6765)
  t738 = extract<31:24>(v6765)
  t739 = extract<23:16>(v6765)
  t740 = extract<15:8>(v6765)
  t741 = extract<63:56>(v6826)
  t742 = extract<55:48>(v6826)
  t743 = extract<47:40>(v6826)
  t744 = extract<39:32>(v6826)
  t745 = extract<31:24>(v6826)
  t746 = extract<23:16>(v6826)
  t747 = extract<15:8>(v6826)
  t748 = extract<63:56>(v7296)
  t749 = extract<55:48>(v7296)
  t750 = extract<47:40>(v7296)
  t751 = extract<39:32>(v7296)
  t752 = extract<31:24>(v7296)
  t753 = extract<23:16>(v7296)
  t754 = extract<15:8>(v7296)
  t755 = extract<63:56>(v7906)
  t756 = extract<55:48>(v7906)
  t757 = extract<47:40>(v7906)
  t758 = extract<39:32>(v7906)
  t759 = extract<31:24>(v7906)
  t760 = extract<23:16>(v7906)
  t761 = extract<15:8>(v7906)
  t762 = (v7924 & v3710)
  t763 = (extract<31:0>(v7935) & extract<31:0>(v6190))
  t764 = (v7937 & v7927)
  t765 = (v7945 & extract<31:0>(v3807))
  t766 = extract<63:56>(v7954)
  t767 = extract<55:48>(v7954)
  t768 = extract<47:40>(v7954)
  t769 = extract<39:32>(v7954)
  t770 = extract<31:24>(v7953)
  t771 = extract<23:16>(v7953)
  t772 = extract<15:8>(v7953)
  t773 = extract<63:56>(v8669)
  t774 = extract<55:48>(v8669)
  t775 = extract<47:40>(v8669)
  t776 = extract<39:32>(v8669)
  t777 = extract<31:24>(v8669)
  t778 = extract<23:16>(v8669)
  t779 = extract<15:8>(v8669)
  t780 = (v8852 - v8859)
  t781 = extract<63:56>(v8915)
  t782 = extract<55:48>(v8915)
  t783 = extract<47:40>(v8915)
  t784 = extract<39:32>(v8915)
  t785 = extract<31:24>(v8915)
  t786 = extract<23:16>(v8915)
  t787 = extract<15:8>(v8915)
  t788 = (v8956 - v8963)
  t789 = (v9047 - v9054)
  t790 = extract<63:56>(v9114)
  t791 = extract<55:48>(v9114)
  t792 = extract<47:40>(v9114)
  t793 = extract<39:32>(v9114)
  t794 = extract<31:24>(v9114)
  t795 = extract<23:16>(v9114)
  t796 = extract<15:8>(v9114)
  t797 = extract<63:56>(v9161)
  t798 = extract<55:48>(v9161)
  t799 = extract<47:40>(v9161)
  t800 = extract<39:32>(v9161)
  t801 = extract<31:24>(v9161)
  t802 = extract<23:16>(v9161)
  t803 = extract<15:8>(v9161)
  t804 = extract<31:0>(v8973)
  t805 = ((((v8971 == 1) ? 0x1 : 0x0) & ((v8867 == 1) ? 0x1 : 0x0)) & ((v9062 == 1) ? 0x1 : 0x0))
  t806 = zext<?>(v9290)
  t807 = extract<63:56>(v9316)
  t808 = extract<55:48>(v9316)
  t809 = extract<47:40>(v9316)
  t810 = extract<39:32>(v9316)
  t811 = extract<31:24>(v9316)
  t812 = extract<23:16>(v9316)
  t813 = extract<15:8>(v9316)
  t814 = extract<63:56>(v9401)
  t815 = extract<55:48>(v9401)
  t816 = extract<47:40>(v9401)
  t817 = extract<39:32>(v9401)
  t818 = extract<31:24>(v9401)
  t819 = extract<23:16>(v9401)
  t820 = extract<15:8>(v9401)
  t821 = extract<63:56>(v9434)
  t822 = extract<55:48>(v9434)
  t823 = extract<47:40>(v9434)
  t824 = extract<39:32>(v9434)
  t825 = extract<31:24>(v9434)
  t826 = extract<23:16>(v9434)
  t827 = extract<15:8>(v9434)
  t828 = extract<63:56>(v9836)
  t829 = extract<55:48>(v9836)
  t830 = extract<47:40>(v9836)
  t831 = extract<39:32>(v9836)
  t832 = extract<31:24>(v9836)
  t833 = extract<23:16>(v9836)
  t834 = extract<15:8>(v9836)
  t835 = extract<63:56>(v9859)
  t836 = extract<55:48>(v9859)
  t837 = extract<47:40>(v9859)
  t838 = extract<39:32>(v9859)
  t839 = extract<31:24>(v9859)
  t840 = extract<23:16>(v9859)
  t841 = extract<15:8>(v9859)
  t842 = extract<31:0>(v9947)
  t843 = (v9949 & 0x3ffffff)
  t844 = (v9964 & 0xe1278a)
  t845 = (v9967 + v9967)
  t846 = (v9984 - v9975)
  t847 = (v9987 + 0xe1278a)
  t848 = (v9996 & 0x3ffffff)
  t849 = extract<31:0>(v10017)
  t850 = (v10024 & 0x3ffffff)
  t851 = extract<31:24>(v10027)
  t852 = extract<23:16>(v10027)
  t853 = extract<15:8>(v10027)
  t854 = (extract<31:0>(v10044) & 0x3b28120)
  t855 = extract<63:56>(v10052)
  t856 = extract<55:48>(v10052)
  t857 = extract<47:40>(v10052)
  t858 = extract<39:32>(v10052)
  t859 = extract<31:24>(v10051)
  t860 = extract<23:16>(v10051)
  t861 = extract<15:8>(v10051)
  t862 = (0xe1278a + extract<31:0>(v9947))
  t863 = (v10070 & 0x3ffffff)
  t864 = (v10079 - v9954)
  t865 = (extract<31:0>(v10095) + zext<?>(v10089))
  t866 = extract<63:56>(v10098)
  t867 = extract<55:48>(v10098)
  t868 = extract<47:40>(v10098)
  t869 = extract<39:32>(v10098)
  t870 = extract<31:24>(v10097)
  t871 = extract<23:16>(v10097)
  t872 = extract<15:8>(v10097)
  t873 = (v10097 - v10051)
  t874 = -(v9975)
  t875 = extract<31:0>((v9947 + v10127))
  t876 = (v10135 + 0xe12789)
  t877 = (v10138 & 0x3ffffff)
  t878 = (v10149 - 0x3ffffff)
  t879 = (v10005 - v10149)
  t880 = (v10005 - v10079)
  t881 = extract<63:56>(v10013)
  t882 = extract<55:48>(v10013)
  t883 = extract<47:40>(v10013)
  t884 = extract<39:32>(v10013)
  t885 = extract<31:24>(v10005)
  t886 = extract<23:16>(v10005)
  t887 = extract<15:8>(v10005)
  t888 = extract<31:0>((v10174 + v10118))
  t889 = (v10117 - extract<31:0>(v10216))
  t890 = extract<31:0>(v10216)
  t891 = (v10221 + 0x3d94090)
  t892 = (v10242 & 0x3ffffff)
  t893 = extract<31:24>(v10253)
  t894 = extract<23:16>(v10253)
  t895 = extract<15:8>(v10253)
  t896 = (v10242 | 0x1ffffff)
  t897 = (v10218 - v10230)
  t898 = (v10280 & 0x3ffffff)
  t899 = (v10280 + 0x1d9408f)
  t900 = (v10299 & 0x3ffffff)
  t901 = (v10299 - extract<31:0>(v10193))
  t902 = (v10318 - v10272)
  t903 = (v10327 & 0x3ffffff)
  t904 = (v10310 - 0x1ffffff)
  t905 = (v10291 - 0x26bf70)
  t906 = (extract<31:0>(v10392) & extract<31:0>(v10174))
  t907 = (v10394 | extract<31:0>(v10375))
  t908 = (v10272 + extract<31:0>(v10193))
  t909 = -(v10410)
  t910 = (v10419 & 0x3ffffff)
  t911 = (extract<31:0>(v10442) & extract<31:0>(v10193))
  t912 = (v10338 - v10310)
  t913 = (extract<31:0>(v10467) | v10444)
  t914 = (v10402 - v10469)
  t915 = extract<63:56>(v10566)
  t916 = extract<55:48>(v10566)
  t917 = extract<47:40>(v10566)
  t918 = extract<39:32>(v10566)
  t919 = extract<31:24>(v10566)
  t920 = extract<23:16>(v10566)
  t921 = extract<15:8>(v10566)
  t922 = extract<31:0>(v10651)
  t923 = extract<63:56>(v10674)
  t924 = extract<55:48>(v10674)
  t925 = extract<47:40>(v10674)
  t926 = extract<39:32>(v10674)
  t927 = extract<31:24>(v10674)
  t928 = extract<23:16>(v10674)
  t929 = extract<15:8>(v10674)
  t930 = (v10689 & 0x3ffffff)
  t931 = (v10661 & 0x3ffffff)
  t932 = extract<31:0>(v10728)
  t933 = (v10735 & 0x3ffffff)
  t934 = -(v10702)
  t935 = -(extract<31:0>(v10789))
  t936 = (v10746 & 0x3ffffff)
  t937 = (v10809 & 0x3ffffff)
  t938 = extract<31:0>(v10857)
  t939 = (v10842 - v10834)
  t940 = (v10749 + extract<31:0>(v10789))
  t941 = -(v10963)
  t942 = (v10972 & 0x3ffffff)
  t943 = (extract<31:0>(v10995) & extract<31:0>(v10789))
  t944 = (v10997 | extract<31:0>(v10944))
  t945 = (v11005 + v10866)
  t946 = (v11022 - v11013)
  t947 = extract<63:56>(v11110)
  t948 = extract<55:48>(v11110)
  t949 = extract<47:40>(v11110)
  t950 = extract<39:32>(v11110)
  t951 = extract<31:24>(v11110)
  t952 = extract<23:16>(v11110)
  t953 = extract<15:8>(v11110)
  t954 = extract<31:0>(v11660)
  t955 = ((((v9062 == 1) ? 0x1 : 0x0) & ((v8971 == 1) ? 0x1 : 0x0)) & ((v8867 == 1) ? 0x1 : 0x0))
  t956 = zext<?>(v11683)
  t957 = (v10097 + 0x3d94090)
  t958 = (v11844 & 0x3ffffff)
  t959 = extract<63:56>(v11867)
  t960 = extract<55:48>(v11867)
  t961 = extract<47:40>(v11867)
  t962 = extract<39:32>(v11867)
  t963 = extract<31:24>(v11867)
  t964 = extract<23:16>(v11867)
  t965 = extract<15:8>(v11867)
  t966 = (extract<31:0>(v11942) & 0x667)
  t967 = (v10051 | v11961)
  t968 = -(v11964)
  t969 = (v11972 & 0x3ffffff)
  t970 = (extract<31:0>(v11997) & v11961)
  t971 = (v10253 - v11855)
  t972 = (extract<31:0>(v12022) | v11999)
  t973 = (v12024 + v11949)
  t974 = (v11855 - v10027)
  t975 = extract<63:56>(v12051)
  t976 = extract<55:48>(v12051)
  t977 = extract<47:40>(v12051)
  t978 = extract<39:32>(v12051)
  t979 = extract<31:24>(v12051)
  t980 = extract<23:16>(v12051)
  t981 = extract<15:8>(v12051)
  t982 = extract<63:56>(v12064)
  t983 = extract<55:48>(v12064)
  t984 = extract<47:40>(v12064)
  t985 = extract<39:32>(v12064)
  t986 = extract<31:24>(v12064)
  t987 = extract<23:16>(v12064)
  t988 = extract<15:8>(v12064)
  t989 = extract<63:56>(v12077)
  t990 = extract<55:48>(v12077)
  t991 = extract<47:40>(v12077)
  t992 = extract<39:32>(v12077)
  t993 = extract<31:24>(v12077)
  t994 = extract<23:16>(v12077)
  t995 = extract<15:8>(v12077)
  t996 = extract<63:56>(v12090)
  t997 = extract<55:48>(v12090)
  t998 = extract<47:40>(v12090)
  t999 = extract<39:32>(v12090)
  t1000 = extract<31:24>(v12090)
  t1001 = extract<23:16>(v12090)
  t1002 = extract<15:8>(v12090)
  t1003 = extract<63:56>(v12103)
  t1004 = extract<55:48>(v12103)
  t1005 = extract<47:40>(v12103)
  t1006 = extract<39:32>(v12103)
  t1007 = extract<31:24>(v12103)
  t1008 = extract<23:16>(v12103)
  t1009 = extract<15:8>(v12103)
  t1010 = extract<63:56>(v11586)
  t1011 = extract<55:48>(v11586)
  t1012 = extract<47:40>(v11586)
  t1013 = extract<39:32>(v11586)
  t1014 = extract<31:24>(v11586)
  t1015 = extract<23:16>(v11586)
  t1016 = extract<15:8>(v11586)
  t1017 = (extract<31:0>(v12186) - v12032)
  t1018 = (v12194 + 0xb33)
  t1019 = extract<63:56>(v12510)
  t1020 = extract<55:48>(v12510)
  t1021 = extract<47:40>(v12510)
  t1022 = extract<39:32>(v12510)
  t1023 = extract<31:24>(v12510)
  t1024 = extract<23:16>(v12510)
  t1025 = extract<15:8>(v12510)
  t1026 = extract<63:56>(v12800)
  t1027 = extract<55:48>(v12800)
  t1028 = extract<47:40>(v12800)
  t1029 = extract<39:32>(v12800)
  t1030 = extract<31:24>(v12800)
  t1031 = extract<23:16>(v12800)
  t1032 = extract<15:8>(v12800)
  t1033 = extract<63:56>(v12808)
  t1034 = extract<55:48>(v12808)
  t1035 = extract<47:40>(v12808)
  t1036 = extract<39:32>(v12808)
  t1037 = extract<31:24>(v12808)
  t1038 = extract<23:16>(v12808)
  t1039 = extract<15:8>(v12808)
  t1040 = extract<63:56>(v12840)
  t1041 = extract<55:48>(v12840)
  t1042 = extract<47:40>(v12840)
  t1043 = extract<39:32>(v12840)
  t1044 = extract<31:24>(v12840)
  t1045 = extract<23:16>(v12840)
  t1046 = extract<15:8>(v12840)
  t1047 = extract<63:56>(v12838)
  t1048 = extract<55:48>(v12838)
  t1049 = extract<47:40>(v12838)
  t1050 = extract<39:32>(v12838)
  t1051 = extract<31:24>(v12838)
  t1052 = extract<23:16>(v12838)
  t1053 = extract<15:8>(v12838)
  t1054 = extract<7:0>(v12986)
  t1055 = (0x2 * extract<7:0>(v12986))
  t1056 = (0x3 * extract<7:0>(v12986))
  t1057 = (0x4 * extract<7:0>(v12986))
  t1058 = (0x5 * extract<7:0>(v12986))
  t1059 = (0x6 * extract<7:0>(v12986))
  t1060 = (0x7 * extract<7:0>(v12986))
  t1061 = (0x8 * extract<7:0>(v12986))
  t1062 = (0x9 * extract<7:0>(v12986))
  t1063 = (0xa * extract<7:0>(v12986))
  t1064 = (0xb * extract<7:0>(v12986))
  t1065 = (0xc * extract<7:0>(v12986))
  t1066 = (0xd * extract<7:0>(v12986))
  t1067 = (0xe * extract<7:0>(v12986))
  t1068 = (0xf * extract<7:0>(v12986))
  t1069 = (0x10 * extract<7:0>(v12986))
  t1070 = (0x11 * extract<7:0>(v12986))
  t1071 = (0x12 * extract<7:0>(v12986))
  t1072 = (0x13 * extract<7:0>(v12986))
  t1073 = (0x14 * extract<7:0>(v12986))
  t1074 = (0x15 * extract<7:0>(v12986))
  t1075 = (0x16 * extract<7:0>(v12986))
  t1076 = (0x17 * extract<7:0>(v12986))
  t1077 = (0x18 * extract<7:0>(v12986))
  t1078 = (0x19 * extract<7:0>(v12986))
  t1079 = (0x1a * extract<7:0>(v12986))
  t1080 = (0x1b * extract<7:0>(v12986))
  t1081 = (0x1c * extract<7:0>(v12986))
  t1082 = (0x1d * extract<7:0>(v12986))
  t1083 = (0x1e * extract<7:0>(v12986))
  t1084 = (0x1f * extract<7:0>(v12986))
  t1085 = (0x20 * extract<7:0>(v12986))
  t1086 = (0x21 * extract<7:0>(v12986))
  t1087 = (0x22 * extract<7:0>(v12986))
  t1088 = (0x23 * extract<7:0>(v12986))
  t1089 = (0x24 * extract<7:0>(v12986))
  t1090 = (0x25 * extract<7:0>(v12986))
  t1091 = (0x26 * extract<7:0>(v12986))
  t1092 = (0x27 * extract<7:0>(v12986))
  t1093 = (0x28 * extract<7:0>(v12986))
  t1094 = (0x29 * extract<7:0>(v12986))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b5547b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141aa572b: mov rbp, rsp
    rbp = v2770;

    // 0x141aa5735: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141aa5740: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141aa5748: lea eax, [rcx + 8]
    rax = t1;

    // 0x141aa5750: and eax, edx
    rax = t2;

    // 0x141aa5752: mov rdx, rcx
    rdx = v2805;

    // 0x141aa5755: mov rdi, rcx
    rdi = v2805;

    // 0x141aa5758: shr rdx, 0x1c
    rdx = t3;

    // 0x141aa5765: setb cl
    rcx = t4;

    // 0x141aa5768: add edx, ecx
    rdx = t5;

    // 0x141aa576a: mov rsi, rdx
    rsi = v2860;

    // 0x141aa576d: shl rsi, 0x1c
    rsi = t6;

    // 0x141aa5771: or rax, rsi
    rax = t7;

    // 0x141aa5774: mov rsi, rdi
    rsi = v2822;

    // 0x141aa577e: shr rsi, 0x38
    rsi = t8;

    // 0x141aa578c: sete dl
    rdx = t9;

    // 0x141aa578f: and cl, dl
    rcx = t10;

    // 0x141aa5791: add cl, sil
    rcx = t11;

    // 0x141aa5794: movzx ecx, cl
    rcx = t12;

    // 0x141aa5797: shl rcx, 0x38
    rcx = t13;

    // 0x141aa57a5: and rax, r15
    rax = t14;

    // 0x141aa57a8: or rax, rcx
    rax = t15;

    // 0x141aa57ab: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141aa57e7: sub rcx, rax
    rcx = t16;

    // 0x141aa57ea: imul rcx, r13
    rcx = v3019;

    // 0x141aa57ee: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141aa57fa: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141aa5803: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141aa580f: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141aa581e: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141aa582d: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141aa5839: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141aa5848: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141aa5857: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x141aa5866: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141aa5875: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x141aa5884: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141aa5893: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141aa58e5: mov rdx, rdi
    rdx = v2822;

    // 0x141aa58e8: sub rdx, r8
    rdx = t17;

    // 0x141aa58eb: imul rax, rsi
    rax = t18;

    // 0x141aa58fa: lea r11d, [rax + rcx]
    r11 = t19;

    // 0x141aa58fe: and r11d, esi
    r11 = t20;

    // 0x141aa5901: mov r10, rcx
    r10 = v3226;

    // 0x141aa5912: mov r8, rax
    r8 = v3259;

    // 0x141aa5915: shr r8, 0x1c
    r8 = t21;

    // 0x141aa591e: seta sil
    rsi = t22;

    // 0x141aa5922: add r8d, esi
    r8 = t23;

    // 0x141aa5925: add r10d, r8d
    r10 = t23;

    // 0x141aa5928: mov r9d, r10d
    r9 = t23;

    // 0x141aa592b: shl r10, 0x1c
    r10 = t24;

    // 0x141aa592f: or r11, r10
    r11 = t25;

    // 0x141aa5936: shr rax, 0x38
    rax = t26;

    // 0x141aa593a: add al, cl
    rax = v3371;

    // 0x141aa593c: and r9d, ebx
    r9 = t27;

    // 0x141aa5942: seta cl
    rcx = t28;

    // 0x141aa594c: sete dil
    rdi = t29;

    // 0x141aa5950: and sil, dil
    rsi = t30;

    // 0x141aa5953: or sil, cl
    rsi = t31;

    // 0x141aa5956: add sil, al
    rsi = t32;

    // 0x141aa5959: movzx eax, sil
    rax = t33;

    // 0x141aa595d: shl rax, 0x38
    rax = t34;

    // 0x141aa5961: mov rcx, r11
    rcx = v3357;

    // 0x141aa5964: and rcx, r15
    rcx = t35;

    // 0x141aa5967: or rcx, rax
    rcx = t36;

    // 0x141aa5974: mov rsi, rcx
    rsi = v3455;

    // 0x141aa5977: mov r8, rcx
    r8 = v3455;

    // 0x141aa597a: xor rsi, rax
    rsi = t37;

    // 0x141aa597d: imul rsi, rax
    rsi = t38;

    // 0x141aa5981: mov rcx, rsi
    rcx = v3475;

    // 0x141aa5984: shr rcx, 0x3c
    rcx = t39;

    // 0x141aa5988: mov rdi, rsi
    rdi = v3475;

    // 0x141aa598b: shr rdi, 0x20
    rdi = t40;

    // 0x141aa598f: shr rdi, cl
    rdi = t41;

    // 0x141aa5992: xor rdi, rsi
    rdi = t42;

    // 0x141aa5995: mov r9, rdi
    r9 = v3504;

    // 0x141aa59a2: mov rdi, r8
    rdi = v3466;

    // 0x141aa59a5: mov r10, r8
    r10 = v3466;

    // 0x141aa59a8: xor rdi, rsi
    rdi = t43;

    // 0x141aa59ab: imul rdi, rsi
    rdi = t44;

    // 0x141aa59af: mov rcx, rdi
    rcx = v3526;

    // 0x141aa59b2: shr rcx, 0x3c
    rcx = t45;

    // 0x141aa59b6: mov r8, rdi
    r8 = v3526;

    // 0x141aa59b9: shr r8, 0x20
    r8 = t46;

    // 0x141aa59bd: shr r8, cl
    r8 = t47;

    // 0x141aa59c0: imul r9, rax
    r9 = t48;

    // 0x141aa59c4: xor r8, rdi
    r8 = t49;

    // 0x141aa59c7: imul r8, rsi
    r8 = t50;

    // 0x141aa59cb: xor r8, r9
    r8 = t51;

    // 0x141aa59da: xor rcx, r8
    rcx = t52;

    // 0x141aa59e1: sete al
    rax = t53;

    // 0x141aa59f5: mov rdi, r10
    rdi = v3517;

    // 0x141aa59f8: xor rdi, rsi
    rdi = t54;

    // 0x141aa59fb: imul rdi, rsi
    rdi = t55;

    // 0x141aa59ff: mov rcx, rdi
    rcx = v3628;

    // 0x141aa5a02: shr rcx, 0x3c
    rcx = t56;

    // 0x141aa5a06: mov r8, rdi
    r8 = v3628;

    // 0x141aa5a09: shr r8, 0x20
    r8 = t57;

    // 0x141aa5a0d: shr r8, cl
    r8 = t58;

    // 0x141aa5a10: xor r8, rdi
    r8 = t59;

    // 0x141aa5a13: imul r8, rsi
    r8 = t60;

    // 0x141aa5a17: xor r8, r9
    r8 = t61;

    // 0x141aa5a2b: xor rcx, r8
    rcx = t62;

    // 0x141aa5a3a: sete cl
    rcx = t63;

    // 0x141aa5a3d: and ecx, eax
    rcx = t64;

    // 0x141aa5a3f: mov r8d, ecx
    r8 = t64;

    // 0x141aa5a4f: mov rsi, r10
    rsi = v3517;

    // 0x141aa5a52: xor rsi, rax
    rsi = t65;

    // 0x141aa5a55: imul rsi, rax
    rsi = t66;

    // 0x141aa5a59: mov rcx, rsi
    rcx = v3738;

    // 0x141aa5a5c: shr rcx, 0x3c
    rcx = t67;

    // 0x141aa5a60: mov rdi, rsi
    rdi = v3738;

    // 0x141aa5a63: shr rdi, 0x20
    rdi = t68;

    // 0x141aa5a67: shr rdi, cl
    rdi = t69;

    // 0x141aa5a6a: xor rdi, rsi
    rdi = t70;

    // 0x141aa5a6d: imul rdi, rax
    rdi = t71;

    // 0x141aa5a71: xor rdi, r9
    rdi = t72;

    // 0x141aa5a7e: xor rax, rdi
    rax = t73;

    // 0x141aa5a8d: sete cl
    rcx = t74;

    // 0x141aa5a93: mov eax, r8d
    rax = t64;

    // 0x141aa5a96: and eax, ecx
    rax = t75;

    // 0x141aa5a98: imul rdx, rax
    rdx = t76;

    // 0x141aa5a9c: mov rdi, rax
    rdi = v3819;

    // 0x141aa5ab7: mov rax, rbx
    rax = v3847;

    // 0x141aa5aba: sub rax, rdx
    rax = t77;

    // 0x141aa5abd: add rdx, r11
    rdx = t78;

    // 0x141aa5ac4: imul rax, r13
    rax = v3857;

    // 0x141aa5ad6: mov rax, rcx
    rax = v3888;

    // 0x141aa5ad9: mov r8, rcx
    r8 = v3888;

    // 0x141aa5af1: mov rdx, rax
    rdx = v3940;

    // 0x141aa5af8: or rsi, rdx
    rsi = v3894;

    // 0x141aa5afb: mov rdx, r8
    rdx = v3903;

    // 0x141aa5b22: or rsi, rax
    rsi = v4008;

    // 0x141aa5b25: mov r9, rsi
    r9 = v4015;

    // 0x141aa5b34: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3122;

    // 0x141aa5b3b: mov rax, rdx
    rax = v4037;

    // 0x141aa5b41: mov rsi, rdx
    rsi = v4037;

    // 0x141aa5b44: mov r10, rdx
    r10 = v4037;

    // 0x141aa5b5c: add r8, rcx
    r8 = v4066;

    // 0x141aa5b66: mov rdx, rcx
    rdx = v4082;

    // 0x141aa5b78: add r10, rcx
    r10 = v4088;

    // 0x141aa5b7b: add r10, r8
    r10 = v4074;

    // 0x141aa5b85: mov r8, rcx
    r8 = v4122;

    // 0x141aa5b8c: add rcx, r10
    rcx = v4114;

    // 0x141aa5b96: mov r12, r9
    r12 = v4022;

    // 0x141aa5b99: mov rsi, r11
    rsi = v3845;

    // 0x141aa5b9f: imul r12, rdi
    r12 = t79;

    // 0x141aa5ba3: sub rbx, r12
    rbx = t80;

    // 0x141aa5ba6: add r12, r11
    r12 = t81;

    // 0x141aa5ba9: imul rbx, r13
    rbx = v4170;

    // 0x141aa5bc1: mov r11, qword ptr [rbp - 0x70]
    r11 = v3096;

    // 0x141aa5beb: add rdx, rax
    rdx = v4252;

    // 0x141aa5bf2: add r8, rdx
    r8 = v4263;

    // 0x141aa5c19: mov rax, r8
    rax = v4338;

    // 0x141aa5c35: mov rax, rdi
    rax = v4366;

    // 0x141aa5c38: xor rax, r13
    rax = v4368;

    // 0x141aa5c3f: mov rcx, rax
    rcx = v4379;

    // 0x141aa5c46: mov rdx, rax
    rdx = v4379;

    // 0x141aa5c5a: mov r15, rdi
    r15 = v4366;

    // 0x141aa5c5d: xor r15, r9
    r15 = v4408;

    // 0x141aa5c64: mov rcx, r15
    rcx = v4419;

    // 0x141aa5c6b: mov rsi, r15
    rsi = v4419;

    // 0x141aa5ca8: mov rdx, rdi
    rdx = v4366;

    // 0x141aa5cab: xor rdx, rax
    rdx = v4500;

    // 0x141aa5cb2: mov rcx, rdx
    rcx = v4511;

    // 0x141aa5cb9: mov r9, rdx
    r9 = v4511;

    // 0x141aa5cef: xor rdi, rax
    rdi = v4574;

    // 0x141aa5cf6: mov rcx, rdi
    rcx = v4583;

    // 0x141aa5cfd: mov rdx, rdi
    rdx = v4583;

    // 0x141aa5d8e: mov rcx, r9
    rcx = v4735;

    // 0x141aa5dab: mov rax, qword ptr [rbp - 0x50]
    rax = v4278;

    // 0x141aa5db7: mov rdx, rcx
    rdx = v4763;

    // 0x141aa5e32: mov rsi, rax
    rsi = v4995;

    // 0x141aa5e3c: mov rcx, rsi
    rcx = v5013;

    // 0x141aa5e43: mov rdx, rsi
    rdx = v5013;

    // 0x141aa5e5a: mov rdi, rax
    rdi = v4995;

    // 0x141aa5e64: mov rcx, rdi
    rcx = v5060;

    // 0x141aa5e6b: mov r8, rdi
    r8 = v5060;

    // 0x141aa5ea2: mov rsi, rax
    rsi = v4995;

    // 0x141aa5eac: mov rcx, rsi
    rcx = v5138;

    // 0x141aa5eb3: mov rdi, rsi
    rdi = v5138;

    // 0x141aa5eed: mov rcx, rax
    rcx = v5210;

    // 0x141aa5ef4: mov rsi, rax
    rsi = v5210;

    // 0x141aa5f3c: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4233;

    // 0x141aa5f43: mov r11, qword ptr [rbp - 0x20]
    r11 = v4212;

    // 0x141aa5f6c: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3096;

    // 0x141aa5f81: mov r15, qword ptr [rbp - 0xd0]
    r15 = v2985;

    // 0x141aa5f88: or r15, rsi
    r15 = v5354;

    // 0x141aa5f99: mov r10, rdx
    r10 = v5407;

    // 0x141aa5fa7: sub rax, r9
    rax = v5430;

    // 0x141aa5fb5: add r9, rdi
    r9 = v5368;

    // 0x141aa5ff1: mov rax, rbx
    rax = v5358;

    // 0x141aa6014: mov rdi, rdx
    rdi = v5570;

    // 0x141aa6034: mov rcx, rax
    rcx = v5599;

    // 0x141aa6044: mov r15, r14
    r15 = v2966;

    // 0x141aa6047: mov rax, r11
    rax = v5329;

    // 0x141aa6084: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2822;

    // 0x141aa608b: sub r14d, ecx
    r14 = t82;

    // 0x141aa608e: mov edi, ecx
    rdi = t83;

    // 0x141aa6090: neg edi
    rdi = t84;

    // 0x141aa6092: and r14d, ebx
    r14 = t85;

    // 0x141aa6095: mov r13, r8
    r13 = v5276;

    // 0x141aa60ae: seta cl
    rcx = t86;

    // 0x141aa60b9: setne sil
    rsi = t87;

    // 0x141aa60bd: mov r9, qword ptr [rbp - 0x10]
    r9 = v2824;

    // 0x141aa60c1: add r9d, esi
    r9 = t88;

    // 0x141aa60c4: mov edi, ecx
    rdi = t89;

    // 0x141aa60c6: sub edi, r9d
    rdi = t90;

    // 0x141aa60c9: add r13d, edi
    r13 = t90;

    // 0x141aa60cc: and ebx, r13d
    rbx = t91;

    // 0x141aa60cf: shl r13, 0x1c
    r13 = t92;

    // 0x141aa60d3: or r14, r13
    r14 = t93;

    // 0x141aa60d6: neg r9d
    r9 = t94;

    // 0x141aa60d9: mov r13, r8
    r13 = v5276;

    // 0x141aa60e7: setne r9b
    r9 = t95;

    // 0x141aa60eb: sete r11b
    r11 = t96;

    // 0x141aa60ef: and sil, r11b
    rsi = t97;

    // 0x141aa60f2: or sil, r9b
    rsi = t98;

    // 0x141aa60f8: seta bl
    rbx = t99;

    // 0x141aa6101: sete dil
    rdi = t100;

    // 0x141aa6105: add sil, byte ptr [rbp - 0x30]
    rsi = t101;

    // 0x141aa6109: sub r13b, sil
    r13 = t102;

    // 0x141aa610c: and cl, dil
    rcx = t103;

    // 0x141aa610f: or cl, bl
    rcx = t104;

    // 0x141aa6111: add r13b, cl
    r13 = t105;

    // 0x141aa611e: and r14, rcx
    r14 = t106;

    // 0x141aa6121: movzx ecx, r13b
    rcx = t107;

    // 0x141aa6125: shl rcx, 0x38
    rcx = t108;

    // 0x141aa6129: or r14, rcx
    r14 = t109;

    // 0x141aa6136: mov rdi, r14
    rdi = v5960;

    // 0x141aa6139: xor rdi, rbx
    rdi = t110;

    // 0x141aa613c: imul rdi, rbx
    rdi = t111;

    // 0x141aa6140: mov rcx, rdi
    rcx = v5978;

    // 0x141aa6143: shr rcx, 0x3c
    rcx = t112;

    // 0x141aa6147: mov rsi, rdi
    rsi = v5978;

    // 0x141aa614a: shr rsi, 0x20
    rsi = t113;

    // 0x141aa614e: shr rsi, cl
    rsi = t114;

    // 0x141aa6151: xor rsi, rdi
    rsi = t115;

    // 0x141aa615e: mov r9, r14
    r9 = v5960;

    // 0x141aa6161: xor r9, rdi
    r9 = t116;

    // 0x141aa6164: imul r9, rdi
    r9 = t117;

    // 0x141aa6168: mov rcx, r9
    rcx = v6025;

    // 0x141aa616b: shr rcx, 0x3c
    rcx = t118;

    // 0x141aa616f: mov r11, r9
    r11 = v6025;

    // 0x141aa6172: shr r11, 0x20
    r11 = t119;

    // 0x141aa6176: shr r11, cl
    r11 = t120;

    // 0x141aa6179: imul rsi, rbx
    rsi = t121;

    // 0x141aa617d: xor r11, r9
    r11 = t122;

    // 0x141aa6180: imul r11, rdi
    r11 = t123;

    // 0x141aa6184: xor r11, rsi
    r11 = t124;

    // 0x141aa6193: xor rbx, r11
    rbx = t125;

    // 0x141aa6196: sete cl
    rcx = t126;

    // 0x141aa61a7: mov r9, r14
    r9 = v5960;

    // 0x141aa61aa: xor r9, rdi
    r9 = t127;

    // 0x141aa61ad: imul r9, rdi
    r9 = t128;

    // 0x141aa61b1: mov rcx, r9
    rcx = v6116;

    // 0x141aa61b4: shr rcx, 0x3c
    rcx = t129;

    // 0x141aa61b8: mov r11, r9
    r11 = v6116;

    // 0x141aa61bb: shr r11, 0x20
    r11 = t130;

    // 0x141aa61bf: shr r11, cl
    r11 = t131;

    // 0x141aa61c2: xor r11, r9
    r11 = t132;

    // 0x141aa61c5: imul r11, rdi
    r11 = t133;

    // 0x141aa61c9: xor r11, rsi
    r11 = t134;

    // 0x141aa61df: xor r12, r11
    r12 = t135;

    // 0x141aa61e2: sete cl
    rcx = t136;

    // 0x141aa61f5: mov r9, r14
    r9 = v5960;

    // 0x141aa61f8: xor r9, rdi
    r9 = t137;

    // 0x141aa61fb: imul r9, rdi
    r9 = t138;

    // 0x141aa61ff: mov rcx, r9
    rcx = v6210;

    // 0x141aa6202: shr rcx, 0x3c
    rcx = t139;

    // 0x141aa6206: mov r11, r9
    r11 = v6210;

    // 0x141aa6209: shr r11, 0x20
    r11 = t140;

    // 0x141aa620d: shr r11, cl
    r11 = t141;

    // 0x141aa6210: xor r11, r9
    r11 = t142;

    // 0x141aa6213: imul r11, rdi
    r11 = t143;

    // 0x141aa6217: xor r11, rsi
    r11 = t144;

    // 0x141aa6226: xor rdi, r11
    rdi = t145;

    // 0x141aa6229: sete cl
    rcx = t146;

    // 0x141aa6232: or r12, rbx
    r12 = t147;

    // 0x141aa6235: or rdi, qword ptr [rbp - 0x170]
    rdi = t148;

    // 0x141aa623c: or rdi, r12
    rdi = t149;

    // 0x141aa623f: or rdi, qword ptr [rbp - 0x68]
    rdi = t150;

    // 0x141aa6246: or rdi, qword ptr [rbp - 0x90]
    rdi = t151;

    // 0x141aa624d: setne r13b
    r13 = t152;

    // 0x141aa625b: mov rsi, r15
    rsi = v5618;

    // 0x141aa6261: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4212;

    // 0x141aa6265: mov r9, rcx
    r9 = v6337;

    // 0x141aa6278: imul rdx, r13
    rdx = t153;

    // 0x141aa6280: add rdx, r10
    rdx = t154;

    // 0x141aa6283: mov r8, qword ptr [rbp - 0x18]
    r8 = v5309;

    // 0x141aa6295: add r9, r11
    r9 = v6388;

    // 0x141aa6298: sub rdi, rdx
    rdi = t155;

    // 0x141aa629b: add r9, rdi
    r9 = t156;

    // 0x141aa629e: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3015;

    // 0x141aa62a2: imul r9, rbx
    r9 = v6406;

    // 0x141aa62b3: sub rdi, rdx
    rdi = t157;

    // 0x141aa62b6: sub rdi, r9
    rdi = t158;

    // 0x141aa62c3: add r10, rdi
    r10 = t159;

    // 0x141aa62c6: mov rax, qword ptr [rbp - 0x70]
    rax = v3096;

    // 0x141aa62ca: add rdx, rax
    rdx = t160;

    // 0x141aa62cd: add rdx, r9
    rdx = t161;

    // 0x141aa62d0: mov r12, qword ptr [rbp - 0xa8]
    r12 = v5354;

    // 0x141aa62db: add rdx, r10
    rdx = v6465;

    // 0x141aa6306: mov rdi, r15
    rdi = v6520;

    // 0x141aa6310: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v3888;

    // 0x141aa6317: sub rdi, r9
    rdi = v6528;

    // 0x141aa631e: mov rbx, qword ptr [rbp - 0x1c0]
    rbx = v3135;

    // 0x141aa6325: mov rdx, rbx
    rdx = v6555;

    // 0x141aa6328: sub rdx, r9
    rdx = v6557;

    // 0x141aa632b: sub rdx, rdi
    rdx = v6559;

    // 0x141aa632e: add rdi, r9
    rdi = v6541;

    // 0x141aa6335: add rdx, rdi
    rdx = v6575;

    // 0x141aa6360: add r10, rdi
    r10 = v6608;

    // 0x141aa636a: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4015;

    // 0x141aa6374: imul rdi, r13
    rdi = t162;

    // 0x141aa6378: mov r9, rax
    r9 = v6455;

    // 0x141aa6381: sub r10, rdi
    r10 = t163;

    // 0x141aa638e: add r11, r10
    r11 = t164;

    // 0x141aa63a1: add rdx, rdi
    rdx = t165;

    // 0x141aa63a4: sub r10, rdi
    r10 = t166;

    // 0x141aa63a7: mov r9, qword ptr [rbp - 0x28]
    r9 = v3015;

    // 0x141aa63ab: imul r11, r9
    r11 = v6689;

    // 0x141aa63af: add rdx, r11
    rdx = t167;

    // 0x141aa63b9: sub r10, r11
    r10 = t168;

    // 0x141aa63c6: add rdx, r10
    rdx = t169;

    // 0x141aa63cd: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3161;

    // 0x141aa63d4: sub r15, rcx
    r15 = t170;

    // 0x141aa63d7: imul r15, r9
    r15 = v6786;

    // 0x141aa63db: sub rbx, rcx
    rbx = t171;

    // 0x141aa63de: sub rbx, r15
    rbx = t172;

    // 0x141aa63e1: add r15, rcx
    r15 = t173;

    // 0x141aa63e8: add rbx, r15
    rbx = v6814;

    // 0x141aa643d: mov r11, qword ptr [rbp - 0x20]
    r11 = v4212;

    // 0x141aa6445: mov rdx, r8
    rdx = v6382;

    // 0x141aa644c: mov r13, qword ptr [rbp - 0x40]
    r13 = v5411;

    // 0x141aa6453: sub rdi, r9
    rdi = v6924;

    // 0x141aa6459: mov r10, rax
    r10 = v6455;

    // 0x141aa645c: add rbx, r9
    rbx = v6940;

    // 0x141aa645f: mov rax, qword ptr [rbp - 0x140]
    rax = v5389;

    // 0x141aa646a: add rbx, rdi
    rbx = v6950;

    // 0x141aa6480: mov r8, rdi
    r8 = v6996;

    // 0x141aa64a6: sub rcx, r8
    rcx = v7037;

    // 0x141aa64a9: mov r13, r8
    r13 = v7000;

    // 0x141aa64b8: mov rbx, rdx
    rbx = v6916;

    // 0x141aa64bb: sub rdi, r11
    rdi = v7029;

    // 0x141aa64c5: add r9, r11
    r9 = v7088;

    // 0x141aa64c8: add r9, rdi
    r9 = v7096;

    // 0x141aa64df: mov r11, qword ptr [rbp - 0x158]
    r11 = v3083;

    // 0x141aa64f0: mov r8, rcx
    r8 = v7136;

    // 0x141aa64f3: mov rdx, rcx
    rdx = v7136;

    // 0x141aa6506: imul r9, qword ptr [rbp - 0x38]
    r9 = t174;

    // 0x141aa6528: add r9, rdi
    r9 = t175;

    // 0x141aa6539: add rdi, r8
    rdi = v7209;

    // 0x141aa653c: sub rcx, r9
    rcx = t176;

    // 0x141aa653f: add rdi, rcx
    rdi = t177;

    // 0x141aa6542: mov rax, qword ptr [rbp - 0x28]
    rax = v3015;

    // 0x141aa6546: imul rdi, rax
    rdi = v7227;

    // 0x141aa6557: sub rcx, r9
    rcx = t178;

    // 0x141aa655a: sub rcx, rdi
    rcx = t179;

    // 0x141aa6567: add r8, rcx
    r8 = t180;

    // 0x141aa656a: add r9, r11
    r9 = t181;

    // 0x141aa656d: add r9, rdi
    r9 = t182;

    // 0x141aa6574: add r9, r8
    r9 = v7284;

    // 0x141aa6598: mov r15, rsi
    r15 = v6328;

    // 0x141aa65ab: imul r8, rax
    r8 = v7345;

    // 0x141aa65e6: add rdx, r9
    rdx = v7410;

    // 0x141aa65fa: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5276;

    // 0x141aa6601: mov r9, rdx
    r9 = v7443;

    // 0x141aa6604: xor r9, rdi
    r9 = v7441;

    // 0x141aa660b: mov rcx, r9
    rcx = v7454;

    // 0x141aa6612: mov r8, r9
    r8 = v7454;

    // 0x141aa6629: mov r10, rdx
    r10 = v7443;

    // 0x141aa662c: xor r10, r9
    r10 = v7490;

    // 0x141aa6633: mov rcx, r10
    rcx = v7501;

    // 0x141aa663a: mov r11, r10
    r11 = v7501;

    // 0x141aa6641: shr r11, cl
    r11 = v7516;

    // 0x141aa665c: mov r9, rdx
    r9 = v7443;

    // 0x141aa665f: xor r9, rdi
    r9 = v7552;

    // 0x141aa6666: mov rcx, r9
    rcx = v7563;

    // 0x141aa666d: mov rbx, r9
    rbx = v7563;

    // 0x141aa66a5: mov r11, rdx
    r11 = v7443;

    // 0x141aa66a8: xor r11, rdi
    r11 = v7629;

    // 0x141aa66af: mov rcx, r11
    rcx = v7640;

    // 0x141aa66b6: mov rbx, r11
    rbx = v7640;

    // 0x141aa66bd: shr rbx, cl
    rbx = v7655;

    // 0x141aa66d7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6765;

    // 0x141aa66e3: add r13, qword ptr [rbp - 0x90]
    r13 = v6874;

    // 0x141aa6708: xor rdx, r9
    rdx = v7759;

    // 0x141aa670f: mov rcx, rdx
    rcx = v7768;

    // 0x141aa6716: mov rbx, rdx
    rbx = v7768;

    // 0x141aa674f: mov r8, qword ptr [rbp - 0x148]
    r8 = v3517;

    // 0x141aa6756: xor r8, rdi
    r8 = t183;

    // 0x141aa6759: imul r8, rdi
    r8 = t184;

    // 0x141aa675d: mov rcx, r8
    rcx = v7862;

    // 0x141aa6760: shr rcx, 0x3c
    rcx = t185;

    // 0x141aa6764: mov r9, r8
    r9 = v7862;

    // 0x141aa6767: shr r9, 0x20
    r9 = t186;

    // 0x141aa676b: shr r9, cl
    r9 = t187;

    // 0x141aa6772: xor r9, r8
    r9 = t188;

    // 0x141aa6775: imul r9, rdi
    r9 = t189;

    // 0x141aa6779: xor r9, qword ptr [rbp - 0x88]
    r9 = t190;

    // 0x141aa6787: mov ecx, dword ptr [rbp - 0xe8]
    rcx = t191;

    // 0x141aa678d: and ecx, dword ptr [rbp - 0x58]
    rcx = t192;

    // 0x141aa6790: mov r13, qword ptr [rbp - 0x30]
    r13 = v6092;

    // 0x141aa6794: and r13d, dword ptr [rbp - 0xf0]
    r13 = t193;

    // 0x141aa679b: and r13d, ecx
    r13 = t194;

    // 0x141aa679e: and r13d, dword ptr [rbp - 0x60]
    r13 = t195;

    // 0x141aa67b0: xor r14, rdi
    r14 = t196;

    // 0x141aa67b3: imul r14, rdi
    r14 = t197;

    // 0x141aa67b7: mov rcx, r14
    rcx = v7981;

    // 0x141aa67ba: shr rcx, 0x3c
    rcx = t198;

    // 0x141aa67be: mov r8, r14
    r8 = v7981;

    // 0x141aa67c1: shr r8, 0x20
    r8 = t199;

    // 0x141aa67c5: shr r8, cl
    r8 = t200;

    // 0x141aa67c8: xor r8, r14
    r8 = t201;

    // 0x141aa67cb: imul r8, rdi
    r8 = t202;

    // 0x141aa67cf: xor r8, qword ptr [rbp - 0x100]
    r8 = t203;

    // 0x141aa67d6: mov rax, r9
    rax = v7906;

    // 0x141aa67d9: sub rax, rdx
    rax = v8028;

    // 0x141aa67df: add r8, rax
    r8 = t204;

    // 0x141aa67ec: lea rsi, [rax + rcx]
    rsi = t205;

    // 0x141aa67f0: imul rsi, qword ptr [rbp - 0xc8]
    rsi = t206;

    // 0x141aa67f8: sub r8, rsi
    r8 = t207;

    // 0x141aa6805: add rax, r8
    rax = t208;

    // 0x141aa6808: add rsi, rdx
    rsi = v8054;

    // 0x141aa680b: imul rax, r13
    rax = t209;

    // 0x141aa680f: add rsi, rax
    rsi = t210;

    // 0x141aa681c: mov r10, qword ptr [rbp - 0x198]
    r10 = v3122;

    // 0x141aa6823: mov rdi, r10
    rdi = v8098;

    // 0x141aa6826: xor rdi, rax
    rdi = v8096;

    // 0x141aa682d: mov rcx, rdi
    rcx = v8109;

    // 0x141aa6834: mov rdx, rdi
    rdx = v8109;

    // 0x141aa6848: mov r9, r10
    r9 = v8098;

    // 0x141aa684b: mov rbx, r10
    rbx = v8098;

    // 0x141aa684e: xor r9, r8
    r9 = v8138;

    // 0x141aa6855: mov rcx, r9
    rcx = v8151;

    // 0x141aa685c: mov r10, r9
    r10 = v8151;

    // 0x141aa6874: mov rcx, r15
    rcx = v7333;

    // 0x141aa688a: mov r15, qword ptr [rbp - 0x28]
    r15 = v3015;

    // 0x141aa689f: sub r11, rsi
    r11 = t211;

    // 0x141aa68a2: imul r11, rax
    r11 = v8252;

    // 0x141aa68cc: mov r8, rbx
    r8 = v8142;

    // 0x141aa68cf: mov r9, rbx
    r9 = v8142;

    // 0x141aa68d2: xor r9, rdi
    r9 = v8300;

    // 0x141aa68d9: mov rcx, r9
    rcx = v8313;

    // 0x141aa68e0: mov rbx, r9
    rbx = v8313;

    // 0x141aa68e7: shr rbx, cl
    rbx = v8328;

    // 0x141aa6917: mov rbx, r8
    rbx = v8302;

    // 0x141aa691a: xor rbx, r9
    rbx = v8389;

    // 0x141aa6921: mov rcx, rbx
    rcx = v8400;

    // 0x141aa6928: mov r14, rbx
    r14 = v8400;

    // 0x141aa6981: mov rdi, r8
    rdi = v8302;

    // 0x141aa6984: xor rdi, rax
    rdi = v8505;

    // 0x141aa698b: mov rcx, rdi
    rcx = v8516;

    // 0x141aa6992: mov r8, rdi
    r8 = v8516;

    // 0x141aa699c: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5440;

    // 0x141aa69a3: mov r10, qword ptr [rbp - 0x48]
    r10 = v5455;

    // 0x141aa69bd: mov rax, r8
    rax = v8579;

    // 0x141aa69c0: sub rax, rsi
    rax = t212;

    // 0x141aa69c3: sub rax, r11
    rax = t213;

    // 0x141aa69d0: add r8, rax
    r8 = t214;

    // 0x141aa69d3: mov rax, r15
    rax = v8230;

    // 0x141aa69e1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5309;

    // 0x141aa69eb: lea rax, [r11 + r8]
    rax = v8260;

    // 0x141aa69f3: add rax, rsi
    rax = t215;

    // 0x141aa6a00: sub r14, rax
    r14 = t216;

    // 0x141aa6a07: add rax, r14
    rax = v8682;

    // 0x141aa6a14: sub rdi, rax
    rdi = t217;

    // 0x141aa6a21: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3070;

    // 0x141aa6a28: mov r9, r10
    r9 = v8724;

    // 0x141aa6a2b: xor r9, r15
    r9 = t218;

    // 0x141aa6a2e: imul r9, r15
    r9 = t219;

    // 0x141aa6a32: mov rcx, r9
    rcx = v8735;

    // 0x141aa6a35: shr rcx, 0x3c
    rcx = t220;

    // 0x141aa6a39: mov rdx, r9
    rdx = v8735;

    // 0x141aa6a3c: shr rdx, 0x20
    rdx = t221;

    // 0x141aa6a40: shr rdx, cl
    rdx = t222;

    // 0x141aa6a4d: mov rax, r10
    rax = v8724;

    // 0x141aa6a50: xor rax, r12
    rax = t223;

    // 0x141aa6a53: imul rax, r12
    rax = t224;

    // 0x141aa6a57: mov rcx, rax
    rcx = v8775;

    // 0x141aa6a5a: shr rcx, 0x3c
    rcx = t225;

    // 0x141aa6a5e: mov r13, rax
    r13 = v8775;

    // 0x141aa6a61: shr r13, 0x20
    r13 = t226;

    // 0x141aa6a65: shr r13, cl
    r13 = t227;

    // 0x141aa6a68: xor rdx, r9
    rdx = t228;

    // 0x141aa6a6b: imul rdx, r15
    rdx = t229;

    // 0x141aa6a6f: xor r13, rax
    r13 = t230;

    // 0x141aa6a72: imul r13, r12
    r13 = t231;

    // 0x141aa6a76: mov rax, qword ptr [rbp - 0xa8]
    rax = v5354;

    // 0x141aa6a8e: xor r13, rdx
    r13 = t232;

    // 0x141aa6aaf: mov r12, r10
    r12 = v8724;

    // 0x141aa6ab2: mov r9, r10
    r9 = v8724;

    // 0x141aa6ab5: xor r9, rax
    r9 = t233;

    // 0x141aa6ab8: imul r9, rax
    r9 = t234;

    // 0x141aa6abc: mov rcx, r9
    rcx = v8886;

    // 0x141aa6abf: shr rcx, 0x3c
    rcx = t235;

    // 0x141aa6ac3: mov r15, r9
    r15 = v8886;

    // 0x141aa6ac6: shr r15, 0x20
    r15 = t236;

    // 0x141aa6aca: shr r15, cl
    r15 = t237;

    // 0x141aa6acd: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3161;

    // 0x141aa6adb: mov r13, qword ptr [rbp - 0x130]
    r13 = v5651;

    // 0x141aa6ae7: mov r13, qword ptr [rbp - 0x128]
    r13 = v5666;

    // 0x141aa6af3: xor r15, r9
    r15 = t238;

    // 0x141aa6af6: imul r15, rax
    r15 = t239;

    // 0x141aa6afa: xor r15, rdx
    r15 = t240;

    // 0x141aa6b0a: sete r13b
    r13 = t241;

    // 0x141aa6b1f: mov r9, r12
    r9 = v8875;

    // 0x141aa6b22: xor r9, rax
    r9 = t242;

    // 0x141aa6b25: imul r9, rax
    r9 = t243;

    // 0x141aa6b29: mov rcx, r9
    rcx = v8990;

    // 0x141aa6b2c: shr rcx, 0x3c
    rcx = t244;

    // 0x141aa6b30: mov r15, r9
    r15 = v8990;

    // 0x141aa6b33: shr r15, 0x20
    r15 = t245;

    // 0x141aa6b37: shr r15, cl
    r15 = t246;

    // 0x141aa6b44: mov r10, qword ptr [rbp - 0x120]
    r10 = v6479;

    // 0x141aa6b4b: mov rbx, qword ptr [rbp - 0x118]
    rbx = v6587;

    // 0x141aa6b56: xor r15, r9
    r15 = t247;

    // 0x141aa6b59: imul r15, rax
    r15 = t248;

    // 0x141aa6b5d: xor r15, rdx
    r15 = t249;

    // 0x141aa6b6d: sete r15b
    r15 = t250;

    // 0x141aa6b82: mov r9, r12
    r9 = v8875;

    // 0x141aa6b85: xor r9, rax
    r9 = t251;

    // 0x141aa6b88: imul r9, rax
    r9 = t252;

    // 0x141aa6b8c: mov rcx, r9
    rcx = v9081;

    // 0x141aa6b8f: shr rcx, 0x3c
    rcx = t253;

    // 0x141aa6b93: mov r10, r9
    r10 = v9081;

    // 0x141aa6b96: shr r10, 0x20
    r10 = t254;

    // 0x141aa6b9a: shr r10, cl
    r10 = t255;

    // 0x141aa6b9d: mov rcx, qword ptr [rbp - 0x108]
    rcx = v6736;

    // 0x141aa6ba4: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7698;

    // 0x141aa6ba8: mov r12, qword ptr [rbp - 0xf8]
    r12 = v6826;

    // 0x141aa6bb3: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7055;

    // 0x141aa6bb7: mov rbx, qword ptr [rbp - 0x208]
    rbx = v7713;

    // 0x141aa6bc2: xor r10, r9
    r10 = t256;

    // 0x141aa6bc5: imul r10, rax
    r10 = t257;

    // 0x141aa6bc9: xor r10, rdx
    r10 = t258;

    // 0x141aa6bd3: mov rax, r10
    rax = v9161;

    // 0x141aa6bd6: sub rax, rsi
    rax = t259;

    // 0x141aa6bd9: sub rax, r11
    rax = t260;

    // 0x141aa6bdc: sub rax, r8
    rax = v9189;

    // 0x141aa6bdf: sub rax, r14
    rax = v9197;

    // 0x141aa6be2: sub rax, rdi
    rax = v9205;

    // 0x141aa6bef: add rcx, rax
    rcx = t261;

    // 0x141aa6bf2: add rsi, qword ptr [rbp - 0x1d8]
    rsi = t262;

    // 0x141aa6bf9: add rsi, qword ptr [rbp - 0x48]
    rsi = t263;

    // 0x141aa6bfd: add rsi, r14
    rsi = v9239;

    // 0x141aa6c00: add rsi, rdi
    rsi = v9247;

    // 0x141aa6c0d: add rdx, rsi
    rdx = t264;

    // 0x141aa6c10: mov eax, r13d
    rax = t265;

    // 0x141aa6c13: and al, byte ptr [rbp - 0x88]
    rax = t266;

    // 0x141aa6c19: and al, r15b
    rax = t267;

    // 0x141aa6c1c: movzx eax, al
    rax = t268;

    // 0x141aa6c2d: add rdx, rcx
    rdx = v9265;

    // 0x141aa6c3e: mov r14, qword ptr [rbp - 0xa0]
    r14 = v7333;

    // 0x141aa6c5f: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3031;

    // 0x141aa6c66: imul rax, rdx
    rax = t269;

    // 0x141aa6c74: mov r9, rdx
    r9 = v9358;

    // 0x141aa6c77: mov r11, rdx
    r11 = v9358;

    // 0x141aa6c7a: imul r9, rsi
    r9 = t270;

    // 0x141aa6c7e: add rcx, r9
    rcx = t271;

    // 0x141aa6c81: mov rdx, qword ptr [rbp - 0x210]
    rdx = v7824;

    // 0x141aa6c96: mov rdi, qword ptr [rbp - 0x110]
    rdi = v6964;

    // 0x141aa6ca9: or rdx, qword ptr [rbp - 0xc8]
    rdx = t272;

    // 0x141aa6cb7: imul rcx, rdx
    rcx = t273;

    // 0x141aa6cc8: mov r10, qword ptr [rbp - 0x1c8]
    r10 = v3187;

    // 0x141aa6ccf: imul rdx, r10
    rdx = t274;

    // 0x141aa6cda: mov rdi, r9
    rdi = v9370;

    // 0x141aa6cdd: sub rdi, rcx
    rdi = t275;

    // 0x141aa6ce0: add rdi, rdx
    rdi = t276;

    // 0x141aa6ce3: imul rdi, qword ptr [rbp - 0x30]
    rdi = t277;

    // 0x141aa6ce8: add rdi, rcx
    rdi = t278;

    // 0x141aa6ceb: mov rdx, qword ptr [rbp - 0x160]
    rdx = v4487;

    // 0x141aa6cfb: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v5289;

    // 0x141aa6d0b: mov rbx, rdx
    rbx = v9506;

    // 0x141aa6d0e: mov r15, rcx
    r15 = v9497;

    // 0x141aa6d1d: add rax, rdi
    rax = t279;

    // 0x141aa6d29: mov rbx, r12
    rbx = v9395;

    // 0x141aa6d2f: sub r9, rdi
    r9 = t280;

    // 0x141aa6d32: add rbx, r9
    rbx = v9572;

    // 0x141aa6d35: imul rbx, qword ptr [rbp - 0x60]
    rbx = v9580;

    // 0x141aa6d3a: add rax, rbx
    rax = t281;

    // 0x141aa6d40: imul rsi, r11
    rsi = t282;

    // 0x141aa6d44: sub rsi, rdi
    rsi = t283;

    // 0x141aa6d47: sub rsi, rbx
    rsi = t284;

    // 0x141aa6d4a: mov r13, qword ptr [rbp - 0x58]
    r13 = v8627;

    // 0x141aa6d52: add rax, rsi
    rax = v9592;

    // 0x141aa6d7a: or rdx, r8
    rdx = v9669;

    // 0x141aa6d7d: add rdx, qword ptr [rbp - 0x178]
    rdx = v4348;

    // 0x141aa6d9c: imul r8, r11
    r8 = t285;

    // 0x141aa6da0: sub r8, rdi
    r8 = t286;

    // 0x141aa6da3: sub r9, rbx
    r9 = t287;

    // 0x141aa6da6: sub r8, rbx
    r8 = t288;

    // 0x141aa6da9: sub r9, rsi
    r9 = v9734;

    // 0x141aa6dac: sub r8, rsi
    r8 = v9742;

    // 0x141aa6daf: add rcx, r9
    rcx = v9750;

    // 0x141aa6db2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8651;

    // 0x141aa6dba: add rax, rcx
    rax = v9633;

    // 0x141aa6dbd: add r9, r10
    r9 = t289;

    // 0x141aa6dc0: sub r9, rcx
    r9 = v9788;

    // 0x141aa6dc3: sub r8, rcx
    r8 = v9758;

    // 0x141aa6dcb: add rax, r9
    rax = v9780;

    // 0x141aa6dce: sub r8, r9
    r8 = v9804;

    // 0x141aa6dd6: add r8, rax
    r8 = v9816;

    // 0x141aa6de0: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3044;

    // 0x141aa6de4: mov r15, qword ptr [rbp - 0x188]
    r15 = v3057;

    // 0x141aa6deb: sub rcx, r15
    rcx = t290;

    // 0x141aa6e03: or rax, r13
    rax = v9627;

    // 0x141aa6e0d: or rax, qword ptr [rbp - 0xd0]
    rax = v2985;

    // 0x141aa6e1b: mov r10, rdx
    r10 = v9774;

    // 0x141aa6e1e: or r10, rax
    r10 = v9916;

    // 0x141aa6e25: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3070;

    // 0x141aa6e2c: mov esi, edx
    rsi = t291;

    // 0x141aa6e33: and esi, edi
    rsi = t292;

    // 0x141aa6e3a: mov eax, edx
    rax = t293;

    // 0x141aa6e3c: and eax, ecx
    rax = t294;

    // 0x141aa6e3e: add eax, eax
    rax = t295;

    // 0x141aa6e40: mov r8d, edx
    r8 = t296;

    // 0x141aa6e43: sub r8d, eax
    r8 = t297;

    // 0x141aa6e46: add r8d, ecx
    r8 = t298;

    // 0x141aa6e49: and r8d, edi
    r8 = t299;

    // 0x141aa6e4c: mov r11, r8
    r11 = v10006;

    // 0x141aa6e4f: mov r8, rdx
    r8 = v9947;

    // 0x141aa6e52: shr r8, 0x1a
    r8 = t300;

    // 0x141aa6e56: mov ebx, r8d
    rbx = t301;

    // 0x141aa6e59: and ebx, edi
    rbx = t302;

    // 0x141aa6e61: mov r9, rdx
    r9 = v9947;

    // 0x141aa6e64: shr r9, 0x19
    r9 = t303;

    // 0x141aa6e68: and r9d, 0x3b28120
    r9 = t304;

    // 0x141aa6e76: add ecx, edx
    rcx = t305;

    // 0x141aa6e78: and ecx, edi
    rcx = t306;

    // 0x141aa6e7c: mov r13, r8
    r13 = v10017;

    // 0x141aa6e7f: adc r13d, 0
    r13 = t307;

    // 0x141aa6e8a: sub r13d, r9d
    r13 = t308;

    // 0x141aa6e8d: neg eax
    rax = t309;

    // 0x141aa6e8f: lea esi, [rdx + rax]
    rsi = t310;

    // 0x141aa6e92: add esi, 0xe12789
    rsi = t311;

    // 0x141aa6e9d: and esi, eax
    rsi = t312;

    // 0x141aa6ea9: setne dl
    rdx = t313;

    // 0x141aa6eae: mov rax, r11
    rax = v10013;

    // 0x141aa6eb3: seta dil
    rdi = t314;

    // 0x141aa6ec2: seta sil
    rsi = t315;

    // 0x141aa6ec6: lea ecx, [rdx + r13]
    rcx = t316;

    // 0x141aa6eca: sub r13d, esi
    r13 = t317;

    // 0x141aa6ecd: mov ebx, esi
    rbx = t318;

    // 0x141aa6ed7: add r13d, esi
    r13 = t319;

    // 0x141aa6eda: mov esi, r13d
    rsi = t319;

    // 0x141aa6edd: and esi, r8d
    rsi = t320;

    // 0x141aa6eec: mov esi, r13d
    rsi = t319;

    // 0x141aa6eef: or esi, r14d
    rsi = t321;

    // 0x141aa6ef2: sub ecx, ebx
    rcx = t322;

    // 0x141aa6ef4: mov r11d, ecx
    r11 = t322;

    // 0x141aa6ef7: and r11d, r8d
    r11 = t323;

    // 0x141aa6efa: add ecx, 0x1d9408f
    rcx = t324;

    // 0x141aa6f00: mov ebx, ecx
    rbx = t324;

    // 0x141aa6f02: and ebx, r8d
    rbx = t325;

    // 0x141aa6f05: sub ecx, edi
    rcx = t326;

    // 0x141aa6f07: sub ecx, esi
    rcx = t327;

    // 0x141aa6f09: mov r9d, ecx
    r9 = t327;

    // 0x141aa6f0c: and r9d, r8d
    r9 = t328;

    // 0x141aa6f0f: shl rcx, 0x1a
    rcx = t329;

    // 0x141aa6f13: or rcx, rax
    rcx = t330;

    // 0x141aa6f1b: setb al
    rax = t331;

    // 0x141aa6f28: sete r8b
    r8 = t332;

    // 0x141aa6f2c: and r8d, edx
    r8 = t333;

    // 0x141aa6f2f: or r8d, eax
    r8 = t334;

    // 0x141aa6f32: add esi, edi
    rsi = t335;

    // 0x141aa6f34: neg esi
    rsi = t336;

    // 0x141aa6f3e: sete al
    rax = t337;

    // 0x141aa6f41: and eax, edi
    rax = t338;

    // 0x141aa6f48: seta dl
    rdx = t339;

    // 0x141aa6f4b: or edx, eax
    rdx = t340;

    // 0x141aa6f4d: sub r8d, edx
    r8 = t341;

    // 0x141aa6f50: shl r8, 0x34
    r8 = t342;

    // 0x141aa6f5e: and rcx, rax
    rcx = t343;

    // 0x141aa6f61: sub rcx, r15
    rcx = t344;

    // 0x141aa6f64: add rcx, r8
    rcx = t345;

    // 0x141aa6f67: lea rax, [r10 + r15]
    rax = v9857;

    // 0x141aa6f6b: sub rcx, r10
    rcx = v10510;

    // 0x141aa6f6e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v9859;

    // 0x141aa6f72: sub rdx, r10
    rdx = v10528;

    // 0x141aa6f75: mov r15, qword ptr [rbp - 0x20]
    r15 = v8835;

    // 0x141aa6f7d: add rax, rcx
    rax = v10518;

    // 0x141aa6f80: sub rdx, rcx
    rdx = v10530;

    // 0x141aa6f83: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9294;

    // 0x141aa6f8b: add rdx, rax
    rdx = v10544;

    // 0x141aa6f92: or r15, qword ptr [rbp - 0xd0]
    r15 = v2985;

    // 0x141aa6f99: mov rax, qword ptr [rbp - 0xe8]
    rax = v8376;

    // 0x141aa6fa0: or rax, r15
    rax = v10592;

    // 0x141aa6faa: or rax, qword ptr [rbp - 0xf0]
    rax = v10601;

    // 0x141aa6fb1: or rax, rcx
    rax = v10608;

    // 0x141aa6fb4: or rax, qword ptr [rbp - 0x18]
    rax = v10615;

    // 0x141aa6fb8: mov rcx, rax
    rcx = v10622;

    // 0x141aa6fc5: imul rax, rcx
    rax = v10631;

    // 0x141aa6fd6: mov rdx, rcx
    rdx = v10639;

    // 0x141aa6fdc: mov r14, qword ptr [rbp - 0x240]
    r14 = v3174;

    // 0x141aa6fe3: or eax, r14d
    rax = t346;

    // 0x141aa6fe6: lea ecx, [r12 + r14]
    rcx = t347;

    // 0x141aa6fea: mov esi, ecx
    rsi = t347;

    // 0x141aa6fee: imul rdx, qword ptr [rbp - 0xb0]
    rdx = v3070;

    // 0x141aa6ffd: mov ebx, r14d
    rbx = t348;

    // 0x141aa7005: and ebx, eax
    rbx = t349;

    // 0x141aa7007: and esi, eax
    rsi = t350;

    // 0x141aa700b: mov rdx, r12
    rdx = v9395;

    // 0x141aa7012: mov rdi, r14
    rdi = v10651;

    // 0x141aa7015: shr rdi, 0x1a
    rdi = t351;

    // 0x141aa7019: mov r9d, edi
    r9 = t352;

    // 0x141aa701c: and r9d, eax
    r9 = t353;

    // 0x141aa701f: lea r8d, [rdx + rdi]
    r8 = t354;

    // 0x141aa7023: or edi, edx
    rdi = t355;

    // 0x141aa7033: seta r11b
    r11 = t356;

    // 0x141aa7037: add r8d, r10d
    r8 = t354;

    // 0x141aa703a: mov esi, r8d
    rsi = t354;

    // 0x141aa7040: sub r8d, r11d
    r8 = t357;

    // 0x141aa7043: mov ebx, r8d
    rbx = t357;

    // 0x141aa7046: shl r8, 0x1a
    r8 = t358;

    // 0x141aa704a: or rcx, r8
    rcx = v10820;

    // 0x141aa704d: and esi, eax
    rsi = t359;

    // 0x141aa704f: and ebx, eax
    rbx = t360;

    // 0x141aa7055: shr r14, 0x34
    r14 = t361;

    // 0x141aa705c: or r8d, r14d
    r8 = t362;

    // 0x141aa7081: seta al
    rax = t363;

    // 0x141aa708e: mov rsi, qword ptr [rbp - 0x140]
    rsi = v7104;

    // 0x141aa709d: add edi, r11d
    rdi = t364;

    // 0x141aa70a0: neg edi
    rdi = t365;

    // 0x141aa70aa: sete dl
    rdx = t366;

    // 0x141aa70ad: and edx, r11d
    rdx = t367;

    // 0x141aa70b0: or edx, eax
    rdx = t368;

    // 0x141aa70b2: add edx, r8d
    rdx = t369;

    // 0x141aa70b5: add r12d, r14d
    r12 = t370;

    // 0x141aa70b8: add r12d, r9d
    r12 = t370;

    // 0x141aa70bb: sub r12d, edx
    r12 = t371;

    // 0x141aa70be: shl r12, 0x34
    r12 = t372;

    // 0x141aa70cc: and rcx, rax
    rcx = t373;

    // 0x141aa70cf: or rcx, r12
    rcx = t374;

    // 0x141aa70d2: mov r11, qword ptr [rbp - 0x10]
    r11 = v9294;

    // 0x141aa70d6: or r15, r11
    r15 = v11071;

    // 0x141aa70d9: or r15, qword ptr [rbp - 0xd8]
    r15 = v9898;

    // 0x141aa70e0: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3109;

    // 0x141aa70e7: sub rax, rcx
    rax = t375;

    // 0x141aa70ea: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8651;

    // 0x141aa70ee: or r15, rbx
    r15 = v11097;

    // 0x141aa70f5: add rax, rcx
    rax = v11064;

    // 0x141aa7109: mov r9, qword ptr [rbp - 0x198]
    r9 = v3122;

    // 0x141aa7110: mov rdx, r9
    rdx = v11131;

    // 0x141aa7117: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v3888;

    // 0x141aa711e: add rsi, rdx
    rsi = v11135;

    // 0x141aa7121: mov rax, qword ptr [rbp - 0x30]
    rax = v7954;

    // 0x141aa7125: or rax, qword ptr [rbp - 0xc8]
    rax = t376;

    // 0x141aa714e: mov rsi, qword ptr [rbp - 0x230]
    rsi = v4735;

    // 0x141aa7160: mov rdi, rsi
    rdi = v11197;

    // 0x141aa716a: add rsi, rdi
    rsi = v11204;

    // 0x141aa716d: mov rdi, rdx
    rdi = v11135;

    // 0x141aa7170: sub rdi, rax
    rdi = v11216;

    // 0x141aa7173: add rsi, rdi
    rsi = v11208;

    // 0x141aa7176: mov r14, qword ptr [rbp - 0x60]
    r14 = v8232;

    // 0x141aa717a: imul rsi, r14
    rsi = v11226;

    // 0x141aa717e: mov r10, qword ptr [rbp - 0x218]
    r10 = v6520;

    // 0x141aa7185: add rdx, r10
    rdx = v11240;

    // 0x141aa7188: sub rdx, rax
    rdx = v11242;

    // 0x141aa718b: lea r8, [rax + rsi]
    r8 = v11236;

    // 0x141aa71a0: add rax, r8
    rax = v11258;

    // 0x141aa71ad: mov rsi, rcx
    rsi = v11293;

    // 0x141aa71b0: mov r12, qword ptr [rbp - 0x58]
    r12 = v8627;

    // 0x141aa71b8: sub rdx, rsi
    rdx = v11260;

    // 0x141aa71c3: add rax, rdi
    rax = v11274;

    // 0x141aa71c6: sub rcx, rdi
    rcx = v11293;

    // 0x141aa71da: sub rdi, rsi
    rdi = v11345;

    // 0x141aa71dd: sub rdi, rdx
    rdi = v11353;

    // 0x141aa71e0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8835;

    // 0x141aa71e8: add rax, rcx
    rax = v11323;

    // 0x141aa71eb: sub rdi, rcx
    rdi = v11361;

    // 0x141aa71f2: add rdi, rax
    rdi = v11375;

    // 0x141aa71f5: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3096;

    // 0x141aa71f9: mov rax, qword ptr [rbp - 0x68]
    rax = v6856;

    // 0x141aa7200: add rax, qword ptr [rbp - 0x1c0]
    rax = t377;

    // 0x141aa720b: add rax, qword ptr [rbp - 0x90]
    rax = v6874;

    // 0x141aa7216: mov rax, qword ptr [rbp - 0x250]
    rax = v3148;

    // 0x141aa721d: sub rax, qword ptr [rbp - 0x170]
    rax = t378;

    // 0x141aa722e: add rbx, rax
    rbx = t379;

    // 0x141aa7235: add rbx, r10
    rbx = v11240;

    // 0x141aa7238: mov rax, qword ptr [rbp - 0xb8]
    rax = v4233;

    // 0x141aa7242: add rax, qword ptr [rbp - 0x190]
    rax = t380;

    // 0x141aa724d: add rax, qword ptr [rbp - 0x220]
    rax = v5368;

    // 0x141aa725b: mov r10, r12
    r10 = v11303;

    // 0x141aa725e: or r10, rdx
    r10 = v11369;

    // 0x141aa7261: or r10, r14
    r10 = v11234;

    // 0x141aa7264: or r10, qword ptr [rbp - 0x18]
    r10 = v11528;

    // 0x141aa7268: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v3187;

    // 0x141aa726f: imul r10, rcx
    r10 = v11542;

    // 0x141aa727d: imul rax, r10
    rax = t381;

    // 0x141aa7281: add rax, qword ptr [rbp - 0x118]
    rax = t382;

    // 0x141aa7292: imul rdx, rcx
    rdx = t383;

    // 0x141aa72a0: imul r10, rcx
    r10 = t384;

    // 0x141aa72a4: add r10, rdx
    r10 = t385;

    // 0x141aa72ab: add r10, rax
    r10 = v11554;

    // 0x141aa72ae: mov rsi, qword ptr [rbp - 0x258]
    rsi = v3213;

    // 0x141aa72c6: mov rcx, qword ptr [rbp - 0x260]
    rcx = v3200;

    // 0x141aa72ea: mov rsi, qword ptr [rbp - 0x158]
    rsi = v7296;

    // 0x141aa72f1: mov r8, qword ptr [rbp - 0x150]
    r8 = v7422;

    // 0x141aa72fc: mov al, byte ptr [rbp - 0x120]
    rax = t386;

    // 0x141aa7302: and al, byte ptr [rbp - 0x100]
    rax = t387;

    // 0x141aa7308: and al, byte ptr [rbp - 0x88]
    rax = t388;

    // 0x141aa730e: mov esi, eax
    rsi = t389;

    // 0x141aa7310: mov r14, qword ptr [rbp - 0xa0]
    r14 = v7333;

    // 0x141aa731a: mov rax, qword ptr [rbp - 0xa8]
    rax = v5354;

    // 0x141aa7324: movzx esi, sil
    rsi = t390;

    // 0x141aa734a: mov rax, qword ptr [rbp - 0xf8]
    rax = v9878;

    // 0x141aa735d: or rax, r8
    rax = v11676;

    // 0x141aa7360: or rax, r12
    rax = v11303;

    // 0x141aa7363: or rax, rsi
    rax = v11687;

    // 0x141aa7366: or rax, r9
    rax = v11728;

    // 0x141aa7370: add rdx, rcx
    rdx = v11781;

    // 0x141aa7373: add rax, qword ptr [rbp - 0x98]
    rax = v5503;

    // 0x141aa7385: shl r13, 0x1a
    r13 = t391;

    // 0x141aa7389: add r13, qword ptr [rbp - 0x38]
    r13 = t392;

    // 0x141aa738d: mov r12, qword ptr [rbp - 0x110]
    r12 = v10098;

    // 0x141aa7399: add r12d, eax
    r12 = t393;

    // 0x141aa73a1: and r12d, eax
    r12 = t394;

    // 0x141aa73a4: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2822;

    // 0x141aa73ab: mov rax, qword ptr [rbp - 0x50]
    rax = v10950;

    // 0x141aa73af: sub rsi, rax
    rsi = v11863;

    // 0x141aa73b9: mov r11, qword ptr [rbp - 0x168]
    r11 = v9916;

    // 0x141aa73c4: mov r15, qword ptr [rbp - 0x238]
    r15 = v4697;

    // 0x141aa73cb: sub r15, rax
    r15 = v11892;

    // 0x141aa73ce: sub r15, r11
    r15 = v11894;

    // 0x141aa73d6: mov rcx, r14
    rcx = v11670;

    // 0x141aa73df: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3070;

    // 0x141aa73e6: mov r8, rsi
    r8 = v11931;

    // 0x141aa73e9: shr r8, 0x34
    r8 = t395;

    // 0x141aa73ed: shr rsi, 0x33
    rsi = t396;

    // 0x141aa73f1: and esi, 0x667
    rsi = t397;

    // 0x141aa73f7: mov r14, rsi
    r14 = v11950;

    // 0x141aa73fa: mov rsi, qword ptr [rbp - 0x160]
    rsi = v10052;

    // 0x141aa7401: mov eax, dword ptr [rbp - 0x40]
    rax = t398;

    // 0x141aa7404: or esi, eax
    rsi = t399;

    // 0x141aa7406: neg esi
    rsi = t400;

    // 0x141aa7408: mov r9, rsi
    r9 = v11973;

    // 0x141aa7414: sete sil
    rsi = t401;

    // 0x141aa7418: and esi, eax
    rsi = t402;

    // 0x141aa7424: seta r9b
    r9 = t403;

    // 0x141aa7428: or r9d, esi
    r9 = t404;

    // 0x141aa742b: add r9d, r14d
    r9 = t405;

    // 0x141aa7435: mov r12, qword ptr [rbp - 0x248]
    r12 = v2673;

    // 0x141aa743c: mov r14, qword ptr [rbp - 0x48]
    r14 = v9316;

    // 0x141aa7444: mov rsi, qword ptr [rbp - 0x180]
    rsi = v9836;

    // 0x141aa7450: mov rax, qword ptr [rbp - 0x78]
    rax = v10566;

    // 0x141aa7459: mov rax, qword ptr [rbp - 0x188]
    rax = v10674;

    // 0x141aa7468: mov rax, qword ptr [rbp - 0x1a8]
    rax = v11110;

    // 0x141aa747f: mov rax, qword ptr [rbp - 0x68]
    rax = v11427;

    // 0x141aa7493: mov rax, qword ptr [rbp - 0xb8]
    rax = v11500;

    // 0x141aa74b2: adc r8w, 0
    r8 = t406;

    // 0x141aa74b7: sub r8d, r9d
    r8 = t407;

    // 0x141aa74c4: and r13, rdx
    r13 = t408;

    // 0x141aa74c7: add r8d, 0xb33
    r8 = t409;

    // 0x141aa74ce: shl r8, 0x34
    r8 = t410;

    // 0x141aa74d2: or r13, r8
    r13 = t411;

    // 0x141aa74d5: shr r13, cl
    r13 = t412;

    // 0x141aa74d8: mov rax, qword ptr [rbp - 0x28]
    rax = v11798;

    // 0x141aa74e4: mov rax, qword ptr [rbp - 0x50]
    rax = v10950;

    // 0x141aa74e8: add rax, r11
    rax = v11888;

    // 0x141aa74eb: sub r13, rax
    r13 = v12235;

    // 0x141aa74ee: add rax, r15
    rax = v11910;

    // 0x141aa74f1: sub r13, r15
    r13 = v12265;

    // 0x141aa74f4: add r15, r11
    r15 = v11888;

    // 0x141aa74f7: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v11867;

    // 0x141aa74fe: sub rcx, r15
    rcx = v12297;

    // 0x141aa7501: mov r10, qword ptr [rbp - 0x20]
    r10 = v8835;

    // 0x141aa7509: add rax, r13
    rax = v12309;

    // 0x141aa750c: sub rcx, r13
    rcx = v12299;

    // 0x141aa750f: mov r11, qword ptr [rbp - 0x10]
    r11 = v9294;

    // 0x141aa7517: add rcx, rax
    rcx = v12313;

    // 0x141aa7522: mov r8, qword ptr [rbp - 0x148]
    r8 = v7906;

    // 0x141aa7533: add r8, rax
    r8 = t413;

    // 0x141aa7536: imul r8, qword ptr [rbp - 0xc8]
    r8 = t414;

    // 0x141aa753e: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3096;

    // 0x141aa7542: lea rcx, [rbx + r8]
    rcx = t415;

    // 0x141aa7546: mov rdx, qword ptr [rbp - 0x138]
    rdx = v8579;

    // 0x141aa754d: sub rdx, rcx
    rdx = t416;

    // 0x141aa755a: add rax, rdx
    rax = t417;

    // 0x141aa755d: mov r15, qword ptr [rbp - 0x58]
    r15 = v8627;

    // 0x141aa7565: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v2792;

    // 0x141aa756c: lea rdx, [rcx + rdi]
    rdx = t418;

    // 0x141aa7570: add rdx, rax
    rdx = v12402;

    // 0x141aa757d: sub rsi, rdx
    rsi = t419;

    // 0x141aa7580: mov rdx, qword ptr [rbp - 0x130]
    rdx = v9161;

    // 0x141aa7587: sub rdx, rcx
    rdx = t420;

    // 0x141aa758a: mov r9, qword ptr [rbp - 0x18]
    r9 = v8651;

    // 0x141aa7592: sub rdx, rax
    rdx = v12424;

    // 0x141aa7595: sub rdx, rsi
    rdx = v12438;

    // 0x141aa75a2: add rcx, rdx
    rcx = t421;

    // 0x141aa75a5: add r8, rdi
    r8 = t422;

    // 0x141aa75a8: add r8, rbx
    r8 = t423;

    // 0x141aa75ab: add r8, rax
    r8 = v12472;

    // 0x141aa75ae: add r8, rsi
    r8 = v12480;

    // 0x141aa75bb: add rax, r8
    rax = t424;

    // 0x141aa75c2: add rax, rcx
    rax = v12498;

    // 0x141aa75ec: mov rcx, qword ptr [rbp - 0x128]
    rcx = v9401;

    // 0x141aa75f3: imul rax, rcx
    rax = t425;

    // 0x141aa7601: imul rdx, rcx
    rdx = t426;

    // 0x141aa760f: add rcx, rdx
    rcx = t427;

    // 0x141aa7612: imul rcx, qword ptr [rbp - 0x30]
    rcx = t428;

    // 0x141aa7617: sub rdx, rcx
    rdx = t429;

    // 0x141aa7624: add rsi, rdx
    rsi = t430;

    // 0x141aa7627: imul rsi, qword ptr [rbp - 0x60]
    rsi = v12588;

    // 0x141aa762c: sub rdx, rsi
    rdx = t431;

    // 0x141aa7639: add rdi, rdx
    rdi = t432;

    // 0x141aa7640: sub rdx, rdi
    rdx = v12600;

    // 0x141aa764d: add r8, rdx
    r8 = t433;

    // 0x141aa7654: sub rdx, r8
    rdx = v12622;

    // 0x141aa7661: add r9, rdx
    r9 = t434;

    // 0x141aa7668: sub rdx, r9
    rdx = v12644;

    // 0x141aa7675: add r10, rdx
    r10 = t435;

    // 0x141aa767c: add rax, rbx
    rax = t436;

    // 0x141aa767f: add rax, rcx
    rax = t437;

    // 0x141aa7682: add rax, rsi
    rax = t438;

    // 0x141aa7685: add rax, rdi
    rax = v12704;

    // 0x141aa7688: add rax, r8
    rax = v12712;

    // 0x141aa768b: add rax, r9
    rax = v12720;

    // 0x141aa768e: add rax, r10
    rax = v12728;

    // 0x141aa769b: add rcx, rax
    rcx = t439;

    // 0x141aa769e: add rcx, r14
    rcx = t440;

    // 0x141aa76a8: pop rbp
    rbp = v2057;

    // 0x1403c29f3: mov rsp, r12
    rsp = v12049;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12064;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12077;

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
    rsi = v12090;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12103;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11395;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12127;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11470;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12151;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11586;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12335;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12794;

    // 0x14014ff7b: mov rax, rcx
    rax = v12788;

    // 0x14014ff88: mov r10, rsi
    r10 = v12922;

    // 0x14014ff8b: imul r10, r8
    r10 = t441;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12930;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t442;

    // 0x14014ff96: mov rcx, r10
    rcx = v12930;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t443;

    // 0x14014ff9d: shr rbx, cl
    rbx = t444;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12844;

    // 0x14014ffa3: xor rbx, r10
    rbx = t445;

    // 0x14014ffa6: imul rbx, r8
    rbx = t446;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t447;

    // 0x14014ffad: shl rax, 0x30
    rax = t448;

    // 0x14014ffb1: or rax, r9
    rax = t449;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t450;

    // 0x14014ffc9: neg rcx
    rcx = t451;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t452;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t453;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t454;

    // 0x14014fff8: imul rdx, rbx
    rdx = t455;

    // 0x140150003: sub r9, rdx
    r9 = t456;

    // 0x140150006: mov rdx, rax
    rdx = v12986;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t457;
    *(uint8_t*)0x7fff001fee4e = t458;
    *(uint8_t*)0x7fff001fee4d = t459;
    *(uint8_t*)0x7fff001fee4c = t460;
    *(uint8_t*)0x7fff001fee4b = t461;
    *(uint8_t*)0x7fff001fee4a = t462;
    *(uint8_t*)0x7fff001fee49 = t463;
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
    *(uint8_t*)0x7fff001fee77 = t464;
    *(uint8_t*)0x7fff001fee76 = t465;
    *(uint8_t*)0x7fff001fee75 = t466;
    *(uint8_t*)0x7fff001fee74 = t467;
    *(uint8_t*)0x7fff001fee73 = t468;
    *(uint8_t*)0x7fff001fee72 = t469;
    *(uint8_t*)0x7fff001fee71 = t470;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t471;
    *(uint8_t*)0x7fff001fee96 = t472;
    *(uint8_t*)0x7fff001fee95 = t473;
    *(uint8_t*)0x7fff001fee94 = t474;
    *(uint8_t*)0x7fff001fee93 = t475;
    *(uint8_t*)0x7fff001fee92 = t476;
    *(uint8_t*)0x7fff001fee91 = t477;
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
    *(uint8_t*)0x7fff001feecf = t478;
    *(uint8_t*)0x7fff001feece = t479;
    *(uint8_t*)0x7fff001feecd = t480;
    *(uint8_t*)0x7fff001feecc = t481;
    *(uint8_t*)0x7fff001feecb = t482;
    *(uint8_t*)0x7fff001feeca = t483;
    *(uint8_t*)0x7fff001feec9 = t484;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t485;
    *(uint8_t*)0x7fff001fee26 = t486;
    *(uint8_t*)0x7fff001fee25 = t487;
    *(uint8_t*)0x7fff001fee24 = t488;
    *(uint8_t*)0x7fff001fee23 = t489;
    *(uint8_t*)0x7fff001fee22 = t490;
    *(uint8_t*)0x7fff001fee21 = t491;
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
    *(uint8_t*)0x7fff001fef2f = t492;
    *(uint8_t*)0x7fff001fef2e = t493;
    *(uint8_t*)0x7fff001fef2d = t494;
    *(uint8_t*)0x7fff001fef2c = t495;
    *(uint8_t*)0x7fff001fef2b = t496;
    *(uint8_t*)0x7fff001fef2a = t497;
    *(uint8_t*)0x7fff001fef29 = t498;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t499;
    *(uint8_t*)0x7fff001fef3e = t500;
    *(uint8_t*)0x7fff001fef3d = t501;
    *(uint8_t*)0x7fff001fef3c = t502;
    *(uint8_t*)0x7fff001fef3b = t503;
    *(uint8_t*)0x7fff001fef3a = t504;
    *(uint8_t*)0x7fff001fef39 = t505;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t506;
    *(uint8_t*)0x7fff001fef46 = t507;
    *(uint8_t*)0x7fff001fef45 = t508;
    *(uint8_t*)0x7fff001fef44 = t509;
    *(uint8_t*)0x7fff001fef43 = t510;
    *(uint8_t*)0x7fff001fef42 = t511;
    *(uint8_t*)0x7fff001fef41 = t512;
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
    *(uint8_t*)0x7fff001fef67 = t513;
    *(uint8_t*)0x7fff001fef66 = t514;
    *(uint8_t*)0x7fff001fef65 = t515;
    *(uint8_t*)0x7fff001fef64 = t516;
    *(uint8_t*)0x7fff001fef63 = t517;
    *(uint8_t*)0x7fff001fef62 = t518;
    *(uint8_t*)0x7fff001fef61 = t519;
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
    *(uint8_t*)0x7fff001fef97 = t520;
    *(uint8_t*)0x7fff001fef96 = t521;
    *(uint8_t*)0x7fff001fef95 = t522;
    *(uint8_t*)0x7fff001fef94 = t523;
    *(uint8_t*)0x7fff001fef93 = t524;
    *(uint8_t*)0x7fff001fef92 = t525;
    *(uint8_t*)0x7fff001fef91 = t526;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t527;
    *(uint8_t*)0x7fff001fef9e = t528;
    *(uint8_t*)0x7fff001fef9d = t529;
    *(uint8_t*)0x7fff001fef9c = t530;
    *(uint8_t*)0x7fff001fef9b = t531;
    *(uint8_t*)0x7fff001fef9a = t532;
    *(uint8_t*)0x7fff001fef99 = t533;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t534;
    *(uint8_t*)0x7fff001fefb6 = t535;
    *(uint8_t*)0x7fff001fefb5 = t536;
    *(uint8_t*)0x7fff001fefb4 = t537;
    *(uint8_t*)0x7fff001fefb3 = t538;
    *(uint8_t*)0x7fff001fefb2 = t539;
    *(uint8_t*)0x7fff001fefb1 = t540;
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
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140443702: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b5548c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b5549d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141aa572a: push rbp
    *(uint8_t*)0x7fff001fee37 = t513;
    *(uint8_t*)0x7fff001fee36 = t514;
    *(uint8_t*)0x7fff001fee35 = t515;
    *(uint8_t*)0x7fff001fee34 = t516;
    *(uint8_t*)0x7fff001fee33 = t517;
    *(uint8_t*)0x7fff001fee32 = t518;
    *(uint8_t*)0x7fff001fee31 = t519;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141aa5739: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x90;
    *(uint8_t*)0x7fff001fec5e = 0x5f;
    *(uint8_t*)0x7fff001fec5d = 0x65;
    *(uint8_t*)0x7fff001fec5c = 0x56;
    *(uint8_t*)0x7fff001fec5b = 0x77;
    *(uint8_t*)0x7fff001fec5a = 0x9e;
    *(uint8_t*)0x7fff001fec59 = 0xb3;
    *(uint64_t*)0x7fff001fec58 = v2792;

    // 0x141aa5748: lea eax, [rcx + 8]
    *(bytes<0>*)<sym> = t541;

    // 0x141aa5750: and eax, edx
    *(bytes<0>*)<sym> = t542;

    // 0x141aa575c: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t543;
    *(uint8_t*)0x7fff001fee26 = t544;
    *(uint8_t*)0x7fff001fee25 = t545;
    *(uint8_t*)0x7fff001fee24 = t546;
    *(uint8_t*)0x7fff001fee23 = t547;
    *(uint8_t*)0x7fff001fee22 = t548;
    *(uint8_t*)0x7fff001fee21 = t549;
    *(uint64_t*)0x7fff001fee20 = v2824;

    // 0x141aa5762: cmp eax, 8
    *(bytes<0>*)<sym> = t550;

    // 0x141aa5768: add edx, ecx
    *(bytes<0>*)<sym> = t551;

    // 0x141aa5777: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t552;
    *(uint8_t*)0x7fff001fed76 = t553;
    *(uint8_t*)0x7fff001fed75 = t554;
    *(uint8_t*)0x7fff001fed74 = t555;
    *(uint8_t*)0x7fff001fed73 = t556;
    *(uint8_t*)0x7fff001fed72 = t557;
    *(uint8_t*)0x7fff001fed71 = t558;
    *(uint64_t*)0x7fff001fed70 = v2822;

    // 0x141aa5782: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t559;
    *(uint8_t*)0x7fff001fee06 = t560;
    *(uint8_t*)0x7fff001fee05 = t561;
    *(uint8_t*)0x7fff001fee04 = t562;
    *(uint8_t*)0x7fff001fee03 = t563;
    *(uint8_t*)0x7fff001fee02 = t564;
    *(uint8_t*)0x7fff001fee01 = t565;
    *(uint64_t*)0x7fff001fee00 = v2897;

    // 0x141aa5786: test edx, 0xfffffff
    *(bytes<0>*)<sym> = t566;

    // 0x141aa5794: movzx ecx, cl
    *(bytes<0>*)<sym> = t567;
    *(bytes<0>*)<sym> = t568;

    // 0x141aa57bf: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5a221495c93d927;

    // 0x141aa57c5: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2985;

    // 0x141aa57d9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5a221495c93d928;

    // 0x141aa57f3: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t569;
    *(uint8_t*)0x7fff001fecb6 = t570;
    *(uint8_t*)0x7fff001fecb5 = t571;
    *(uint8_t*)0x7fff001fecb4 = t572;
    *(uint8_t*)0x7fff001fecb3 = t573;
    *(uint8_t*)0x7fff001fecb2 = t574;
    *(uint8_t*)0x7fff001fecb1 = t575;
    *(uint64_t*)0x7fff001fecb0 = v3031;

    // 0x141aa57ff: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t576;
    *(uint8_t*)0x7fff001fedbe = t577;
    *(uint8_t*)0x7fff001fedbd = t578;
    *(uint8_t*)0x7fff001fedbc = t579;
    *(uint8_t*)0x7fff001fedbb = t580;
    *(uint8_t*)0x7fff001fedba = t581;
    *(uint8_t*)0x7fff001fedb9 = t582;
    *(uint64_t*)0x7fff001fedb8 = v3044;

    // 0x141aa5808: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t583;
    *(uint8_t*)0x7fff001fecae = t584;
    *(uint8_t*)0x7fff001fecad = t585;
    *(uint8_t*)0x7fff001fecac = t586;
    *(uint8_t*)0x7fff001fecab = t587;
    *(uint8_t*)0x7fff001fecaa = t588;
    *(uint8_t*)0x7fff001feca9 = t589;
    *(uint64_t*)0x7fff001feca8 = v3057;

    // 0x141aa5817: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t590;
    *(uint8_t*)0x7fff001fed86 = t591;
    *(uint8_t*)0x7fff001fed85 = t592;
    *(uint8_t*)0x7fff001fed84 = t593;
    *(uint8_t*)0x7fff001fed83 = t594;
    *(uint8_t*)0x7fff001fed82 = t595;
    *(uint8_t*)0x7fff001fed81 = t596;
    *(uint64_t*)0x7fff001fed80 = v3070;

    // 0x141aa5826: mov qword ptr [rbp - 0x158], rdx
    *(uint64_t*)0x7fff001fecd8 = v3083;

    // 0x141aa5835: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v3096;

    // 0x141aa5841: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t597;
    *(uint8_t*)0x7fff001fec8e = t598;
    *(uint8_t*)0x7fff001fec8d = t599;
    *(uint8_t*)0x7fff001fec8c = t600;
    *(uint8_t*)0x7fff001fec8b = t601;
    *(uint8_t*)0x7fff001fec8a = t602;
    *(uint8_t*)0x7fff001fec89 = t603;
    *(uint64_t*)0x7fff001fec88 = v3109;

    // 0x141aa5850: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3122;

    // 0x141aa585f: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = t604;
    *(uint8_t*)0x7fff001fec76 = t605;
    *(uint8_t*)0x7fff001fec75 = t606;
    *(uint8_t*)0x7fff001fec74 = t607;
    *(uint8_t*)0x7fff001fec73 = t608;
    *(uint8_t*)0x7fff001fec72 = t609;
    *(uint8_t*)0x7fff001fec71 = t610;
    *(uint64_t*)0x7fff001fec70 = v3135;

    // 0x141aa586e: mov qword ptr [rbp - 0x250], rdx
    *(uint8_t*)0x7fff001febe7 = t611;
    *(uint8_t*)0x7fff001febe6 = t612;
    *(uint8_t*)0x7fff001febe5 = t613;
    *(uint8_t*)0x7fff001febe4 = t614;
    *(uint8_t*)0x7fff001febe3 = t615;
    *(uint8_t*)0x7fff001febe2 = t616;
    *(uint8_t*)0x7fff001febe1 = t617;
    *(uint64_t*)0x7fff001febe0 = v3148;

    // 0x141aa587d: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t618;
    *(uint8_t*)0x7fff001feca6 = t619;
    *(uint8_t*)0x7fff001feca5 = t620;
    *(uint8_t*)0x7fff001feca4 = t621;
    *(uint8_t*)0x7fff001feca3 = t622;
    *(uint8_t*)0x7fff001feca2 = t623;
    *(uint8_t*)0x7fff001feca1 = t624;
    *(uint64_t*)0x7fff001feca0 = v3161;

    // 0x141aa588c: mov qword ptr [rbp - 0x240], rdx
    *(uint8_t*)0x7fff001febf7 = t625;
    *(uint8_t*)0x7fff001febf6 = t626;
    *(uint8_t*)0x7fff001febf5 = t627;
    *(uint8_t*)0x7fff001febf4 = t628;
    *(uint8_t*)0x7fff001febf3 = t629;
    *(uint8_t*)0x7fff001febf2 = t630;
    *(uint8_t*)0x7fff001febf1 = t631;
    *(uint64_t*)0x7fff001febf0 = v3174;

    // 0x141aa589b: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = t632;
    *(uint8_t*)0x7fff001fec6e = t633;
    *(uint8_t*)0x7fff001fec6d = t634;
    *(uint8_t*)0x7fff001fec6c = t635;
    *(uint8_t*)0x7fff001fec6b = t636;
    *(uint8_t*)0x7fff001fec6a = t637;
    *(uint8_t*)0x7fff001fec69 = t638;
    *(uint64_t*)0x7fff001fec68 = v3187;

    // 0x141aa58aa: mov qword ptr [rbp - 0x260], rdx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v3200;

    // 0x141aa58b9: mov qword ptr [rbp - 0x258], rdx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v3213;

    // 0x141aa58fa: lea r11d, [rax + rcx]
    *(bytes<0>*)<sym> = t639;

    // 0x141aa58fe: and r11d, esi
    *(bytes<0>*)<sym> = t640;

    // 0x141aa591b: cmp r9d, r11d
    *(bytes<0>*)<sym> = t641;

    // 0x141aa5922: add r8d, esi
    *(bytes<0>*)<sym> = t642;

    // 0x141aa593c: and r9d, ebx
    *(bytes<0>*)<sym> = t643;

    // 0x141aa593f: cmp edi, r9d
    *(bytes<0>*)<sym> = t644;

    // 0x141aa5945: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = t643;

    // 0x141aa5959: movzx eax, sil
    *(bytes<0>*)<sym> = t645;
    *(bytes<0>*)<sym> = t646;

    // 0x141aa59dd: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t647;
    *(uint8_t*)0x7fff001fedce = t648;
    *(uint8_t*)0x7fff001fedcd = t649;
    *(uint8_t*)0x7fff001fedcc = t650;
    *(uint8_t*)0x7fff001fedcb = t651;
    *(uint8_t*)0x7fff001fedca = t652;
    *(uint8_t*)0x7fff001fedc9 = t653;
    *(uint64_t*)0x7fff001fedc8 = v3586;

    // 0x141aa59ee: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t654;
    *(uint8_t*)0x7fff001fecee = t655;
    *(uint8_t*)0x7fff001feced = t656;
    *(uint8_t*)0x7fff001fecec = t657;
    *(uint8_t*)0x7fff001feceb = t658;
    *(uint8_t*)0x7fff001fecea = t659;
    *(uint8_t*)0x7fff001fece9 = t660;
    *(uint64_t*)0x7fff001fece8 = v3517;

    // 0x141aa5a1a: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t661;
    *(uint8_t*)0x7fff001fedae = t662;
    *(uint8_t*)0x7fff001fedad = t663;
    *(uint8_t*)0x7fff001fedac = t664;
    *(uint8_t*)0x7fff001fedab = t665;
    *(uint8_t*)0x7fff001fedaa = t666;
    *(uint8_t*)0x7fff001feda9 = t667;
    *(uint64_t*)0x7fff001feda8 = v3555;

    // 0x141aa5a2e: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t668;
    *(uint8_t*)0x7fff001feda6 = t669;
    *(uint8_t*)0x7fff001feda5 = t670;
    *(uint8_t*)0x7fff001feda4 = t671;
    *(uint8_t*)0x7fff001feda3 = t672;
    *(uint8_t*)0x7fff001feda2 = t673;
    *(uint8_t*)0x7fff001feda1 = t674;
    *(uint64_t*)0x7fff001feda0 = v3688;

    // 0x141aa5a3d: and ecx, eax
    *(bytes<0>*)<sym> = t675;

    // 0x141aa5a42: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = t676;
    *(uint8_t*)0x7fff001fedda = t677;
    *(uint8_t*)0x7fff001fedd9 = t678;
    *(uint32_t*)0x7fff001fedd8 = v3710;

    // 0x141aa5a81: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t679;
    *(uint8_t*)0x7fff001fecc6 = t680;
    *(uint8_t*)0x7fff001fecc5 = t681;
    *(uint8_t*)0x7fff001fecc4 = t682;
    *(uint8_t*)0x7fff001fecc3 = t683;
    *(uint8_t*)0x7fff001fecc2 = t684;
    *(uint8_t*)0x7fff001fecc1 = t685;
    *(uint64_t*)0x7fff001fecc0 = v3787;

    // 0x141aa5a90: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = t686;

    // 0x141aa5a96: and eax, ecx
    *(bytes<0>*)<sym> = t687;

    // 0x141aa5a9f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t688;
    *(uint8_t*)0x7fff001fed6e = t689;
    *(uint8_t*)0x7fff001fed6d = t690;
    *(uint8_t*)0x7fff001fed6c = t691;
    *(uint8_t*)0x7fff001fed6b = t692;
    *(uint8_t*)0x7fff001fed6a = t693;
    *(uint8_t*)0x7fff001fed69 = t694;
    *(uint64_t*)0x7fff001fed68 = v3819;

    // 0x141aa5ac0: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3015;

    // 0x141aa5adc: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3888;

    // 0x141aa5ae9: cmp esi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141aa5b02: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141aa5b28: mov qword ptr [rbp - 0x150], rsi
    *(uint64_t*)0x7fff001fece0 = v4015;

    // 0x141aa5b8f: mov qword ptr [rbp - 0x248], r12
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x7f;
    *(uint8_t*)0x7fff001febec = 0xff;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x1f;
    *(uint8_t*)0x7fff001febe9 = 0xee;
    *(uint64_t*)0x7fff001febe8 = v2673;

    // 0x141aa5bba: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v4192;

    // 0x141aa5bc8: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4212;

    // 0x141aa5bd9: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v4233;

    // 0x141aa5bf5: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4278;

    // 0x141aa5c0c: cmp rax, rdx
    *(bytes<0>*)<sym> = v4252;

    // 0x141aa5c13: cmp r10, rdx
    *(bytes<0>*)<sym> = v4306;

    // 0x141aa5c20: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4348;

    // 0x141aa5c90: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x260b3b9586ca38cd;

    // 0x141aa5c97: mov qword ptr [rbp - 0x160], r15
    *(uint64_t*)0x7fff001fecd0 = v4487;

    // 0x141aa5cd7: cmp r9, rax
    *(bytes<0>*)<sym> = 0x9d14365481d58fa2;

    // 0x141aa5d23: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x74b44b1ef6e07c00;

    // 0x141aa5d2c: mov dword ptr [rbp - 0x80], esi
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x141aa5d63: mov qword ptr [rbp - 0x238], rsi
    *(uint8_t*)0x7fff001febff = 0xfc;
    *(uint8_t*)0x7fff001febfe = 0xf3;
    *(uint8_t*)0x7fff001febfd = 0x99;
    *(uint8_t*)0x7fff001febfc = 0x6a;
    *(uint8_t*)0x7fff001febfb = 0x15;
    *(uint8_t*)0x7fff001febfa = 0x43;
    *(uint8_t*)0x7fff001febf9 = 0x29;
    *(uint64_t*)0x7fff001febf8 = v4697;

    // 0x141aa5d87: mov qword ptr [rbp - 0x230], r9
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x1;
    *(uint8_t*)0x7fff001fec03 = 0x40;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x58;
    *(uint64_t*)0x7fff001fec00 = v4735;

    // 0x141aa5d9c: mov dword ptr [rbp - 0x1ac], r15d
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint32_t*)0x7fff001fec84 = 0x0;

    // 0x141aa5dc1: cmp esi, eax
    *(bytes<0>*)<sym> = 0xfd437125;

    // 0x141aa5dfb: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x319a52a;

    // 0x141aa5e09: cmp r10d, edi
    *(bytes<0>*)<sym> = 0xfce65ad6;

    // 0x141aa5e8d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xbc074d9e778e272d;

    // 0x141aa5e94: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141aa5ed1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb13aabccd53424a0;

    // 0x141aa5ed8: mov byte ptr [rbp - 2], dil
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141aa5f17: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x9bdd2b00dfa58b92;

    // 0x141aa5f26: mov dword ptr [rbp - 0x7c], ecx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x141aa5f2c: mov qword ptr [rbp - 0x1a0], rax
    *(uint64_t*)0x7fff001fec90 = v5289;

    // 0x141aa5f38: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5309;

    // 0x141aa5f5b: cmp r14, rax
    *(bytes<0>*)<sym> = 0xdf8f906e1ce57f20;

    // 0x141aa5f7a: mov qword ptr [rbp - 0x220], rdi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x1;
    *(uint8_t*)0x7fff001fec13 = 0x40;
    *(uint8_t*)0x7fff001fec12 = 0x32;
    *(uint8_t*)0x7fff001fec11 = 0xd4;
    *(uint64_t*)0x7fff001fec10 = v5368;

    // 0x141aa5f8b: mov qword ptr [rbp - 0x140], r15
    *(uint64_t*)0x7fff001fecf0 = v5389;

    // 0x141aa5f9f: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v5411;

    // 0x141aa5fae: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v5440;

    // 0x141aa5fb8: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v5455;

    // 0x141aa5fc9: mov qword ptr [rbp - 0x228], rdi
    *(uint8_t*)0x7fff001fec0f = 0x55;
    *(uint8_t*)0x7fff001fec0e = 0xb7;
    *(uint8_t*)0x7fff001fec0d = 0xfc;
    *(uint8_t*)0x7fff001fec0c = 0x34;
    *(uint8_t*)0x7fff001fec0b = 0x4e;
    *(uint8_t*)0x7fff001fec0a = 0x5;
    *(uint8_t*)0x7fff001fec09 = 0x96;
    *(uint64_t*)0x7fff001fec08 = v5476;

    // 0x141aa5fdf: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5503;

    // 0x141aa5fea: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v5522;

    // 0x141aa605a: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5354;

    // 0x141aa6065: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v5651;

    // 0x141aa6070: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v5666;

    // 0x141aa608b: sub r14d, ecx
    *(bytes<0>*)<sym> = t695;

    // 0x141aa608e: mov edi, ecx
    *(bytes<0>*)<sym> = t696;

    // 0x141aa6090: neg edi
    *(bytes<0>*)<sym> = t697;

    // 0x141aa6092: and r14d, ebx
    *(bytes<0>*)<sym> = t698;

    // 0x141aa6098: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v5276;

    // 0x141aa60ab: cmp esi, r14d
    *(bytes<0>*)<sym> = t699;

    // 0x141aa60b3: test edi, 0xfffffff
    *(bytes<0>*)<sym> = t700;

    // 0x141aa60c1: add r9d, esi
    *(bytes<0>*)<sym> = t701;

    // 0x141aa60c4: mov edi, ecx
    *(bytes<0>*)<sym> = t702;

    // 0x141aa60c6: sub edi, r9d
    *(bytes<0>*)<sym> = t703;

    // 0x141aa60cc: and ebx, r13d
    *(bytes<0>*)<sym> = t704;

    // 0x141aa60d6: neg r9d
    *(bytes<0>*)<sym> = t705;

    // 0x141aa60e0: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = t706;

    // 0x141aa60f5: cmp r12d, ebx
    *(bytes<0>*)<sym> = t707;

    // 0x141aa60fb: test edi, 0xfffffff
    *(bytes<0>*)<sym> = t708;

    // 0x141aa6121: movzx ecx, r13b
    *(bytes<0>*)<sym> = t709;
    *(bytes<0>*)<sym> = t710;

    // 0x141aa6199: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6092;

    // 0x141aa61cc: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t711;
    *(uint8_t*)0x7fff001fed36 = t712;
    *(uint8_t*)0x7fff001fed35 = t713;
    *(uint8_t*)0x7fff001fed34 = t714;
    *(uint8_t*)0x7fff001fed33 = t715;
    *(uint8_t*)0x7fff001fed32 = t716;
    *(uint8_t*)0x7fff001fed31 = t717;
    *(uint64_t*)0x7fff001fed30 = v6054;

    // 0x141aa61e5: mov dword ptr [rbp - 0xf0], ecx
    *(uint32_t*)0x7fff001fed40 = t718;

    // 0x141aa622c: mov dword ptr [rbp - 0xe8], ecx
    *(uint32_t*)0x7fff001fed48 = t719;

    // 0x141aa627c: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v6324;

    // 0x141aa62de: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t720;
    *(uint8_t*)0x7fff001fed16 = t721;
    *(uint8_t*)0x7fff001fed15 = t722;
    *(uint8_t*)0x7fff001fed14 = t723;
    *(uint8_t*)0x7fff001fed13 = t724;
    *(uint8_t*)0x7fff001fed12 = t725;
    *(uint8_t*)0x7fff001fed11 = t726;
    *(uint64_t*)0x7fff001fed10 = v6479;

    // 0x141aa62f2: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x65;
    *(uint8_t*)0x7fff001fecc6 = 0x59;
    *(uint8_t*)0x7fff001fecc5 = 0xff;
    *(uint8_t*)0x7fff001fecc4 = 0xf7;
    *(uint8_t*)0x7fff001fecc3 = 0x20;
    *(uint8_t*)0x7fff001fecc2 = 0x89;
    *(uint8_t*)0x7fff001fecc1 = 0x7b;
    *(uint64_t*)0x7fff001fecc0 = v6500;

    // 0x141aa6309: mov qword ptr [rbp - 0x218], r15
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v6520;

    // 0x141aa6338: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v6587;

    // 0x141aa63b2: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t727;
    *(uint8_t*)0x7fff001fed2e = t728;
    *(uint8_t*)0x7fff001fed2d = t729;
    *(uint8_t*)0x7fff001fed2c = t730;
    *(uint8_t*)0x7fff001fed2b = t731;
    *(uint8_t*)0x7fff001fed2a = t732;
    *(uint8_t*)0x7fff001fed29 = t733;
    *(uint64_t*)0x7fff001fed28 = v6736;

    // 0x141aa63c9: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t734;
    *(uint8_t*)0x7fff001fee26 = t735;
    *(uint8_t*)0x7fff001fee25 = t736;
    *(uint8_t*)0x7fff001fee24 = t737;
    *(uint8_t*)0x7fff001fee23 = t738;
    *(uint8_t*)0x7fff001fee22 = t739;
    *(uint8_t*)0x7fff001fee21 = t740;
    *(uint64_t*)0x7fff001fee20 = v6765;

    // 0x141aa63eb: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t741;
    *(uint8_t*)0x7fff001fed3e = t742;
    *(uint8_t*)0x7fff001fed3d = t743;
    *(uint8_t*)0x7fff001fed3c = t744;
    *(uint8_t*)0x7fff001fed3b = t745;
    *(uint8_t*)0x7fff001fed3a = t746;
    *(uint8_t*)0x7fff001fed39 = t747;
    *(uint64_t*)0x7fff001fed38 = v6826;

    // 0x141aa641c: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x32;
    *(uint8_t*)0x7fff001feda1 = 0xd4;
    *(uint64_t*)0x7fff001feda0 = v6874;

    // 0x141aa646d: mov qword ptr [rbp - 0x110], rbx
    *(uint64_t*)0x7fff001fed20 = v6964;

    // 0x141aa6474: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v6856;

    // 0x141aa64b0: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7055;

    // 0x141aa64cb: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x1c;
    *(uint8_t*)0x7fff001fecf6 = 0x35;
    *(uint8_t*)0x7fff001fecf5 = 0xe1;
    *(uint8_t*)0x7fff001fecf4 = 0x4e;
    *(uint8_t*)0x7fff001fecf3 = 0xa2;
    *(uint8_t*)0x7fff001fecf2 = 0x16;
    *(uint8_t*)0x7fff001fecf1 = 0xa6;
    *(uint64_t*)0x7fff001fecf0 = v7104;

    // 0x141aa6577: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t748;
    *(uint8_t*)0x7fff001fecde = t749;
    *(uint8_t*)0x7fff001fecdd = t750;
    *(uint8_t*)0x7fff001fecdc = t751;
    *(uint8_t*)0x7fff001fecdb = t752;
    *(uint8_t*)0x7fff001fecda = t753;
    *(uint8_t*)0x7fff001fecd9 = t754;
    *(uint64_t*)0x7fff001fecd8 = v7296;

    // 0x141aa65e9: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x14;
    *(uint8_t*)0x7fff001fece1 = 0xff;
    *(uint64_t*)0x7fff001fece0 = v7422;

    // 0x141aa66df: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7698;

    // 0x141aa66ea: mov qword ptr [rbp - 0x208], r13
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x1;
    *(uint8_t*)0x7fff001fec2b = 0x40;
    *(uint8_t*)0x7fff001fec2a = 0x32;
    *(uint8_t*)0x7fff001fec29 = 0xd4;
    *(uint64_t*)0x7fff001fec28 = v7713;

    // 0x141aa66f6: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v7739;

    // 0x141aa6739: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x16;
    *(uint8_t*)0x7fff001fec26 = 0x28;
    *(uint8_t*)0x7fff001fec25 = 0x7a;
    *(uint8_t*)0x7fff001fec24 = 0x6d;
    *(uint8_t*)0x7fff001fec23 = 0x3;
    *(uint8_t*)0x7fff001fec22 = 0xa4;
    *(uint8_t*)0x7fff001fec21 = 0xe3;
    *(uint64_t*)0x7fff001fec20 = v7824;

    // 0x141aa6780: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t755;
    *(uint8_t*)0x7fff001fecee = t756;
    *(uint8_t*)0x7fff001feced = t757;
    *(uint8_t*)0x7fff001fecec = t758;
    *(uint8_t*)0x7fff001feceb = t759;
    *(uint8_t*)0x7fff001fecea = t760;
    *(uint8_t*)0x7fff001fece9 = t761;
    *(uint64_t*)0x7fff001fece8 = v7906;

    // 0x141aa6787: mov ecx, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t719;

    // 0x141aa678d: and ecx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t762;

    // 0x141aa6794: and r13d, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = t763;

    // 0x141aa679b: and r13d, ecx
    *(bytes<0>*)<sym> = t764;

    // 0x141aa679e: and r13d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t765;

    // 0x141aa67a2: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t766;
    *(uint8_t*)0x7fff001fee06 = t767;
    *(uint8_t*)0x7fff001fee05 = t768;
    *(uint8_t*)0x7fff001fee04 = t769;
    *(uint8_t*)0x7fff001fee03 = t770;
    *(uint8_t*)0x7fff001fee02 = t771;
    *(uint8_t*)0x7fff001fee01 = t772;
    *(uint64_t*)0x7fff001fee00 = v7954;

    // 0x141aa6877: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0xba;
    *(uint8_t*)0x7fff001fed96 = 0x32;
    *(uint8_t*)0x7fff001fed95 = 0x98;
    *(uint8_t*)0x7fff001fed94 = 0xe7;
    *(uint8_t*)0x7fff001fed93 = 0xc4;
    *(uint8_t*)0x7fff001fed92 = 0x5;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v7333;

    // 0x141aa6891: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8232;

    // 0x141aa68bb: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8287;

    // 0x141aa6906: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8376;

    // 0x141aa6950: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8463;

    // 0x141aa69a7: movups xmmword ptr [rcx + r10], xmm0
    *(uint8_t*)0x14032d4f7 = 0x0;
    *(uint8_t*)0x14032d4f6 = 0x0;
    *(uint8_t*)0x14032d4f5 = 0x0;
    *(uint8_t*)0x14032d4f4 = 0x0;
    *(uint8_t*)0x14032d4f3 = 0x0;
    *(uint8_t*)0x14032d4f2 = 0x0;
    *(uint8_t*)0x14032d4f1 = 0x0;
    *(uint8_t*)0x14032d4f0 = 0x0;
    *(uint8_t*)0x14032d4ef = 0x0;
    *(uint8_t*)0x14032d4ee = 0x0;
    *(uint8_t*)0x14032d4ed = 0x0;
    *(uint8_t*)0x14032d4ec = 0x0;
    *(uint8_t*)0x14032d4eb = 0x0;
    *(uint8_t*)0x14032d4ea = 0x0;
    *(uint8_t*)0x14032d4e9 = 0x0;
    *(uint128_t*)0x14032d4e8 = 0x0;

    // 0x141aa69b6: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0xe;
    *(uint8_t*)0x7fff001fecfe = 0xdc;
    *(uint8_t*)0x7fff001fecfd = 0xf0;
    *(uint8_t*)0x7fff001fecfc = 0xd2;
    *(uint8_t*)0x7fff001fecfb = 0xd4;
    *(uint8_t*)0x7fff001fecfa = 0xa6;
    *(uint8_t*)0x7fff001fecf9 = 0x40;
    *(uint64_t*)0x7fff001fecf8 = v8579;

    // 0x141aa69d9: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8627;

    // 0x141aa69e7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8651;

    // 0x141aa69ef: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t773;
    *(uint8_t*)0x7fff001fedee = t774;
    *(uint8_t*)0x7fff001feded = t775;
    *(uint8_t*)0x7fff001fedec = t776;
    *(uint8_t*)0x7fff001fedeb = t777;
    *(uint8_t*)0x7fff001fedea = t778;
    *(uint8_t*)0x7fff001fede9 = t779;
    *(uint64_t*)0x7fff001fede8 = v8669;

    // 0x141aa6a86: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8835;

    // 0x141aa6a9b: cmp r13, rax
    *(bytes<0>*)<sym> = t780;

    // 0x141aa6ae2: mov qword ptr [r13 + r10], rcx
    *(uint8_t*)0x7fff001fec37 = t781;
    *(uint8_t*)0x7fff001fec36 = t782;
    *(uint8_t*)0x7fff001fec35 = t783;
    *(uint8_t*)0x7fff001fec34 = t784;
    *(uint8_t*)0x7fff001fec33 = t785;
    *(uint8_t*)0x7fff001fec32 = t786;
    *(uint8_t*)0x7fff001fec31 = t787;
    *(uint64_t*)0x7fff001fec30 = v8915;

    // 0x141aa6aee: mov qword ptr [r13 + r10], rcx
    *(uint8_t*)0x7fff001fec37 = t781;
    *(uint8_t*)0x7fff001fec36 = t782;
    *(uint8_t*)0x7fff001fec35 = t783;
    *(uint8_t*)0x7fff001fec34 = t784;
    *(uint8_t*)0x7fff001fec33 = t785;
    *(uint8_t*)0x7fff001fec32 = t786;
    *(uint8_t*)0x7fff001fec31 = t787;
    *(uint64_t*)0x7fff001fec30 = v8915;

    // 0x141aa6b07: cmp r15, rax
    *(bytes<0>*)<sym> = t788;

    // 0x141aa6b52: mov qword ptr [rcx + r10], rbx
    *(uint8_t*)0x14032d4ff = 0x0;
    *(uint8_t*)0x14032d4fe = 0x0;
    *(uint8_t*)0x14032d4fd = 0x0;
    *(uint8_t*)0x14032d4fc = 0x0;
    *(uint8_t*)0x14032d4fb = 0x0;
    *(uint8_t*)0x14032d4fa = 0x0;
    *(uint8_t*)0x14032d4f9 = 0x0;
    *(uint64_t*)0x14032d4f8 = v9023;

    // 0x141aa6b6a: cmp r15, rax
    *(bytes<0>*)<sym> = t789;

    // 0x141aa6baf: mov qword ptr [rbx + rcx], r12
    *(uint8_t*)0x14032d4e7 = t790;
    *(uint8_t*)0x14032d4e6 = t791;
    *(uint8_t*)0x14032d4e5 = t792;
    *(uint8_t*)0x14032d4e4 = t793;
    *(uint8_t*)0x14032d4e3 = t794;
    *(uint8_t*)0x14032d4e2 = t795;
    *(uint8_t*)0x14032d4e1 = t796;
    *(uint64_t*)0x14032d4e0 = v9114;

    // 0x141aa6bbe: movups xmmword ptr [rcx + rbx], xmm0
    *(uint8_t*)0x14032d4df = 0x0;
    *(uint8_t*)0x14032d4de = 0x0;
    *(uint8_t*)0x14032d4dd = 0x0;
    *(uint8_t*)0x14032d4dc = 0x0;
    *(uint8_t*)0x14032d4db = 0x0;
    *(uint8_t*)0x14032d4da = 0x0;
    *(uint8_t*)0x14032d4d9 = 0x0;
    *(uint8_t*)0x14032d4d8 = 0x0;
    *(uint8_t*)0x14032d4d7 = 0x0;
    *(uint8_t*)0x14032d4d6 = 0x0;
    *(uint8_t*)0x14032d4d5 = 0x0;
    *(uint8_t*)0x14032d4d4 = 0x0;
    *(uint8_t*)0x14032d4d3 = 0x0;
    *(uint8_t*)0x14032d4d2 = 0x0;
    *(uint8_t*)0x14032d4d1 = 0x0;
    *(uint128_t*)0x14032d4d0 = 0x0;

    // 0x141aa6bcc: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t797;
    *(uint8_t*)0x7fff001fed06 = t798;
    *(uint8_t*)0x7fff001fed05 = t799;
    *(uint8_t*)0x7fff001fed04 = t800;
    *(uint8_t*)0x7fff001fed03 = t801;
    *(uint8_t*)0x7fff001fed02 = t802;
    *(uint8_t*)0x7fff001fed01 = t803;
    *(uint64_t*)0x7fff001fed00 = v9161;

    // 0x141aa6c10: mov eax, r13d
    *(bytes<0>*)<sym> = t804;

    // 0x141aa6c1c: movzx eax, al
    *(bytes<0>*)<sym> = t805;
    *(bytes<0>*)<sym> = t806;

    // 0x141aa6c25: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9294;

    // 0x141aa6c30: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t807;
    *(uint8_t*)0x7fff001fedee = t808;
    *(uint8_t*)0x7fff001feded = t809;
    *(uint8_t*)0x7fff001fedec = t810;
    *(uint8_t*)0x7fff001fedeb = t811;
    *(uint8_t*)0x7fff001fedea = t812;
    *(uint8_t*)0x7fff001fede9 = t813;
    *(uint64_t*)0x7fff001fede8 = v9316;

    // 0x141aa6cb0: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t814;
    *(uint8_t*)0x7fff001fed0e = t815;
    *(uint8_t*)0x7fff001fed0d = t816;
    *(uint8_t*)0x7fff001fed0c = t817;
    *(uint8_t*)0x7fff001fed0b = t818;
    *(uint8_t*)0x7fff001fed0a = t819;
    *(uint8_t*)0x7fff001fed09 = t820;
    *(uint64_t*)0x7fff001fed08 = v9401;

    // 0x141aa6cd3: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t821;
    *(uint8_t*)0x7fff001fed1e = t822;
    *(uint8_t*)0x7fff001fed1d = t823;
    *(uint8_t*)0x7fff001fed1c = t824;
    *(uint8_t*)0x7fff001fed1b = t825;
    *(uint8_t*)0x7fff001fed1a = t826;
    *(uint8_t*)0x7fff001fed19 = t827;
    *(uint64_t*)0x7fff001fed18 = v9434;

    // 0x141aa6d11: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v9497;

    // 0x141aa6d55: cmp r15b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141aa6d5b: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141aa6dd9: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = t828;
    *(uint8_t*)0x7fff001fecb6 = t829;
    *(uint8_t*)0x7fff001fecb5 = t830;
    *(uint8_t*)0x7fff001fecb4 = t831;
    *(uint8_t*)0x7fff001fecb3 = t832;
    *(uint8_t*)0x7fff001fecb2 = t833;
    *(uint8_t*)0x7fff001fecb1 = t834;
    *(uint64_t*)0x7fff001fecb0 = v9836;

    // 0x141aa6dee: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t835;
    *(uint8_t*)0x7fff001fedbe = t836;
    *(uint8_t*)0x7fff001fedbd = t837;
    *(uint8_t*)0x7fff001fedbc = t838;
    *(uint8_t*)0x7fff001fedbb = t839;
    *(uint8_t*)0x7fff001fedba = t840;
    *(uint8_t*)0x7fff001fedb9 = t841;
    *(uint64_t*)0x7fff001fedb8 = v9859;

    // 0x141aa6df9: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9878;

    // 0x141aa6e06: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9898;

    // 0x141aa6e14: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v9916;

    // 0x141aa6e2c: mov esi, edx
    *(bytes<0>*)<sym> = t842;

    // 0x141aa6e33: and esi, edi
    *(bytes<0>*)<sym> = t843;

    // 0x141aa6e3a: mov eax, edx
    *(bytes<0>*)<sym> = t842;

    // 0x141aa6e3c: and eax, ecx
    *(bytes<0>*)<sym> = t844;

    // 0x141aa6e3e: add eax, eax
    *(bytes<0>*)<sym> = t845;

    // 0x141aa6e40: mov r8d, edx
    *(bytes<0>*)<sym> = t842;

    // 0x141aa6e43: sub r8d, eax
    *(bytes<0>*)<sym> = t846;

    // 0x141aa6e46: add r8d, ecx
    *(bytes<0>*)<sym> = t847;

    // 0x141aa6e49: and r8d, edi
    *(bytes<0>*)<sym> = t848;

    // 0x141aa6e56: mov ebx, r8d
    *(bytes<0>*)<sym> = t849;

    // 0x141aa6e59: and ebx, edi
    *(bytes<0>*)<sym> = t850;

    // 0x141aa6e5b: mov dword ptr [rbp - 0x178], ebx
    *(uint8_t*)0x7fff001fecbb = t851;
    *(uint8_t*)0x7fff001fecba = t852;
    *(uint8_t*)0x7fff001fecb9 = t853;
    *(uint32_t*)0x7fff001fecb8 = v10027;

    // 0x141aa6e68: and r9d, 0x3b28120
    *(bytes<0>*)<sym> = t854;

    // 0x141aa6e6f: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t855;
    *(uint8_t*)0x7fff001fecd6 = t856;
    *(uint8_t*)0x7fff001fecd5 = t857;
    *(uint8_t*)0x7fff001fecd4 = t858;
    *(uint8_t*)0x7fff001fecd3 = t859;
    *(uint8_t*)0x7fff001fecd2 = t860;
    *(uint8_t*)0x7fff001fecd1 = t861;
    *(uint64_t*)0x7fff001fecd0 = v10052;

    // 0x141aa6e76: add ecx, edx
    *(bytes<0>*)<sym> = t862;

    // 0x141aa6e78: and ecx, edi
    *(bytes<0>*)<sym> = t863;

    // 0x141aa6e7a: cmp ecx, esi
    *(bytes<0>*)<sym> = t864;

    // 0x141aa6e7f: adc r13d, 0
    *(bytes<0>*)<sym> = t865;

    // 0x141aa6e83: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = t866;
    *(uint8_t*)0x7fff001fed26 = t867;
    *(uint8_t*)0x7fff001fed25 = t868;
    *(uint8_t*)0x7fff001fed24 = t869;
    *(uint8_t*)0x7fff001fed23 = t870;
    *(uint8_t*)0x7fff001fed22 = t871;
    *(uint8_t*)0x7fff001fed21 = t872;
    *(uint64_t*)0x7fff001fed20 = v10098;

    // 0x141aa6e8a: sub r13d, r9d
    *(bytes<0>*)<sym> = t873;

    // 0x141aa6e8d: neg eax
    *(bytes<0>*)<sym> = t874;

    // 0x141aa6e8f: lea esi, [rdx + rax]
    *(bytes<0>*)<sym> = t875;

    // 0x141aa6e92: add esi, 0xe12789
    *(bytes<0>*)<sym> = t876;

    // 0x141aa6e9d: and esi, eax
    *(bytes<0>*)<sym> = t877;

    // 0x141aa6ea1: cmp esi, eax
    *(bytes<0>*)<sym> = t878;

    // 0x141aa6eb1: cmp eax, esi
    *(bytes<0>*)<sym> = t879;

    // 0x141aa6eb7: cmp eax, ecx
    *(bytes<0>*)<sym> = t880;

    // 0x141aa6eb9: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t881;
    *(uint8_t*)0x7fff001fedfe = t882;
    *(uint8_t*)0x7fff001fedfd = t883;
    *(uint8_t*)0x7fff001fedfc = t884;
    *(uint8_t*)0x7fff001fedfb = t885;
    *(uint8_t*)0x7fff001fedfa = t886;
    *(uint8_t*)0x7fff001fedf9 = t887;
    *(uint64_t*)0x7fff001fedf8 = v10013;

    // 0x141aa6ec6: lea ecx, [rdx + r13]
    *(bytes<0>*)<sym> = t888;

    // 0x141aa6eca: sub r13d, esi
    *(bytes<0>*)<sym> = t889;

    // 0x141aa6ecd: mov ebx, esi
    *(bytes<0>*)<sym> = t890;

    // 0x141aa6ecf: mov dword ptr [rbp - 0x40], esi
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = t890;

    // 0x141aa6ed7: add r13d, esi
    *(bytes<0>*)<sym> = t891;

    // 0x141aa6edd: and esi, r8d
    *(bytes<0>*)<sym> = t892;

    // 0x141aa6ee0: mov dword ptr [rbp - 0x108], esi
    *(uint8_t*)0x7fff001fed2b = t893;
    *(uint8_t*)0x7fff001fed2a = t894;
    *(uint8_t*)0x7fff001fed29 = t895;
    *(uint32_t*)0x7fff001fed28 = v10253;

    // 0x141aa6eef: or esi, r14d
    *(bytes<0>*)<sym> = t896;

    // 0x141aa6ef2: sub ecx, ebx
    *(bytes<0>*)<sym> = t897;

    // 0x141aa6ef7: and r11d, r8d
    *(bytes<0>*)<sym> = t898;

    // 0x141aa6efa: add ecx, 0x1d9408f
    *(bytes<0>*)<sym> = t899;

    // 0x141aa6f02: and ebx, r8d
    *(bytes<0>*)<sym> = t900;

    // 0x141aa6f05: sub ecx, edi
    *(bytes<0>*)<sym> = t901;

    // 0x141aa6f07: sub ecx, esi
    *(bytes<0>*)<sym> = t902;

    // 0x141aa6f0c: and r9d, r8d
    *(bytes<0>*)<sym> = t903;

    // 0x141aa6f18: cmp ebx, r14d
    *(bytes<0>*)<sym> = t904;

    // 0x141aa6f21: cmp r11d, 0x26bf70
    *(bytes<0>*)<sym> = t905;

    // 0x141aa6f2c: and r8d, edx
    *(bytes<0>*)<sym> = t906;

    // 0x141aa6f2f: or r8d, eax
    *(bytes<0>*)<sym> = t907;

    // 0x141aa6f32: add esi, edi
    *(bytes<0>*)<sym> = t908;

    // 0x141aa6f34: neg esi
    *(bytes<0>*)<sym> = t909;

    // 0x141aa6f38: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = t910;

    // 0x141aa6f41: and eax, edi
    *(bytes<0>*)<sym> = t911;

    // 0x141aa6f45: cmp r9d, ebx
    *(bytes<0>*)<sym> = t912;

    // 0x141aa6f4b: or edx, eax
    *(bytes<0>*)<sym> = t913;

    // 0x141aa6f4d: sub r8d, edx
    *(bytes<0>*)<sym> = t914;

    // 0x141aa6f8e: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t915;
    *(uint8_t*)0x7fff001fedbe = t916;
    *(uint8_t*)0x7fff001fedbd = t917;
    *(uint8_t*)0x7fff001fedbc = t918;
    *(uint8_t*)0x7fff001fedbb = t919;
    *(uint8_t*)0x7fff001fedba = t920;
    *(uint8_t*)0x7fff001fedb9 = t921;
    *(uint64_t*)0x7fff001fedb8 = v10566;

    // 0x141aa6fe3: or eax, r14d
    *(bytes<0>*)<sym> = t922;

    // 0x141aa6fe6: lea ecx, [r12 + r14]
    *(bytes<0>*)<sym> = t922;

    // 0x141aa6ff6: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t923;
    *(uint8_t*)0x7fff001fecae = t924;
    *(uint8_t*)0x7fff001fecad = t925;
    *(uint8_t*)0x7fff001fecac = t926;
    *(uint8_t*)0x7fff001fecab = t927;
    *(uint8_t*)0x7fff001fecaa = t928;
    *(uint8_t*)0x7fff001feca9 = t929;
    *(uint64_t*)0x7fff001feca8 = v10674;

    // 0x141aa6ffd: mov ebx, r14d
    *(bytes<0>*)<sym> = t922;

    // 0x141aa7005: and ebx, eax
    *(bytes<0>*)<sym> = t930;

    // 0x141aa7007: and esi, eax
    *(bytes<0>*)<sym> = t931;

    // 0x141aa7019: mov r9d, edi
    *(bytes<0>*)<sym> = t932;

    // 0x141aa701c: and r9d, eax
    *(bytes<0>*)<sym> = t933;

    // 0x141aa701f: lea r8d, [rdx + rdi]
    *(bytes<0>*)<sym> = t932;

    // 0x141aa7023: or edi, edx
    *(bytes<0>*)<sym> = t932;

    // 0x141aa7028: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141aa7031: cmp ecx, esi
    *(bytes<0>*)<sym> = t934;

    // 0x141aa7040: sub r8d, r11d
    *(bytes<0>*)<sym> = t935;

    // 0x141aa704d: and esi, eax
    *(bytes<0>*)<sym> = t936;

    // 0x141aa704f: and ebx, eax
    *(bytes<0>*)<sym> = t937;

    // 0x141aa705c: or r8d, r14d
    *(bytes<0>*)<sym> = t938;

    // 0x141aa7061: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141aa706d: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141aa707f: cmp ebx, esi
    *(bytes<0>*)<sym> = t939;

    // 0x141aa7099: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10950;

    // 0x141aa709d: add edi, r11d
    *(bytes<0>*)<sym> = t940;

    // 0x141aa70a0: neg edi
    *(bytes<0>*)<sym> = t941;

    // 0x141aa70a4: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = t942;

    // 0x141aa70ad: and edx, r11d
    *(bytes<0>*)<sym> = t943;

    // 0x141aa70b0: or edx, eax
    *(bytes<0>*)<sym> = t944;

    // 0x141aa70b2: add edx, r8d
    *(bytes<0>*)<sym> = t945;

    // 0x141aa70b5: add r12d, r14d
    *(bytes<0>*)<sym> = t938;

    // 0x141aa70bb: sub r12d, edx
    *(bytes<0>*)<sym> = t946;

    // 0x141aa70f8: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t947;
    *(uint8_t*)0x7fff001fec8e = t948;
    *(uint8_t*)0x7fff001fec8d = t949;
    *(uint8_t*)0x7fff001fec8c = t950;
    *(uint8_t*)0x7fff001fec8b = t951;
    *(uint8_t*)0x7fff001fec8a = t952;
    *(uint8_t*)0x7fff001fec89 = t953;
    *(uint64_t*)0x7fff001fec88 = v11110;

    // 0x141aa7212: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x32;
    *(uint8_t*)0x7fff001fedc9 = 0xd4;
    *(uint64_t*)0x7fff001fedc8 = v11427;

    // 0x141aa7254: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x32;
    *(uint8_t*)0x7fff001fed79 = 0xd4;
    *(uint64_t*)0x7fff001fed78 = v11500;

    // 0x141aa72f8: mov qword ptr [rax + rsi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11638;

    // 0x141aa730e: mov esi, eax
    *(bytes<0>*)<sym> = t954;

    // 0x141aa7324: movzx esi, sil
    *(bytes<0>*)<sym> = t955;
    *(bytes<0>*)<sym> = t956;

    // 0x141aa737a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11798;

    // 0x141aa7399: add r12d, eax
    *(bytes<0>*)<sym> = t957;

    // 0x141aa73a1: and r12d, eax
    *(bytes<0>*)<sym> = t958;

    // 0x141aa73b2: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t959;
    *(uint8_t*)0x7fff001fed76 = t960;
    *(uint8_t*)0x7fff001fed75 = t961;
    *(uint8_t*)0x7fff001fed74 = t962;
    *(uint8_t*)0x7fff001fed73 = t963;
    *(uint8_t*)0x7fff001fed72 = t964;
    *(uint8_t*)0x7fff001fed71 = t965;
    *(uint64_t*)0x7fff001fed70 = v11867;

    // 0x141aa73f1: and esi, 0x667
    *(bytes<0>*)<sym> = t966;

    // 0x141aa7401: mov eax, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t890;

    // 0x141aa7404: or esi, eax
    *(bytes<0>*)<sym> = t967;

    // 0x141aa7406: neg esi
    *(bytes<0>*)<sym> = t968;

    // 0x141aa740d: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t969;

    // 0x141aa7418: and esi, eax
    *(bytes<0>*)<sym> = t970;

    // 0x141aa741d: cmp dword ptr [rbp - 0x108], r12d
    *(bytes<0>*)<sym> = t971;

    // 0x141aa7428: or r9d, esi
    *(bytes<0>*)<sym> = t972;

    // 0x141aa742b: add r9d, r14d
    *(bytes<0>*)<sym> = t973;

    // 0x141aa742e: cmp r12d, dword ptr [rbp - 0x178]
    *(bytes<0>*)<sym> = t974;

    // 0x141aa7440: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t975;
    *(uint8_t*)0x7fff001fee46 = t976;
    *(uint8_t*)0x7fff001fee45 = t977;
    *(uint8_t*)0x7fff001fee44 = t978;
    *(uint8_t*)0x7fff001fee43 = t979;
    *(uint8_t*)0x7fff001fee42 = t980;
    *(uint8_t*)0x7fff001fee41 = t981;
    *(uint64_t*)0x7fff001fee40 = v12051;

    // 0x141aa744b: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t982;
    *(uint8_t*)0x7fff001fee4e = t983;
    *(uint8_t*)0x7fff001fee4d = t984;
    *(uint8_t*)0x7fff001fee4c = t985;
    *(uint8_t*)0x7fff001fee4b = t986;
    *(uint8_t*)0x7fff001fee4a = t987;
    *(uint8_t*)0x7fff001fee49 = t988;
    *(uint64_t*)0x7fff001fee48 = v12064;

    // 0x141aa7454: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t989;
    *(uint8_t*)0x7fff001fee76 = t990;
    *(uint8_t*)0x7fff001fee75 = t991;
    *(uint8_t*)0x7fff001fee74 = t992;
    *(uint8_t*)0x7fff001fee73 = t993;
    *(uint8_t*)0x7fff001fee72 = t994;
    *(uint8_t*)0x7fff001fee71 = t995;
    *(uint64_t*)0x7fff001fee70 = v12077;

    // 0x141aa7460: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t996;
    *(uint8_t*)0x7fff001feece = t997;
    *(uint8_t*)0x7fff001feecd = t998;
    *(uint8_t*)0x7fff001feecc = t999;
    *(uint8_t*)0x7fff001feecb = t1000;
    *(uint8_t*)0x7fff001feeca = t1001;
    *(uint8_t*)0x7fff001feec9 = t1002;
    *(uint64_t*)0x7fff001feec8 = v12090;

    // 0x141aa746f: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t1003;
    *(uint8_t*)0x7fff001fef2e = t1004;
    *(uint8_t*)0x7fff001fef2d = t1005;
    *(uint8_t*)0x7fff001fef2c = t1006;
    *(uint8_t*)0x7fff001fef2b = t1007;
    *(uint8_t*)0x7fff001fef2a = t1008;
    *(uint8_t*)0x7fff001fef29 = t1009;
    *(uint64_t*)0x7fff001fef28 = v12103;

    // 0x141aa7477: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0xfc;
    *(uint8_t*)0x7fff001fef36 = 0xf3;
    *(uint8_t*)0x7fff001fef35 = 0x99;
    *(uint8_t*)0x7fff001fef34 = 0x6b;
    *(uint8_t*)0x7fff001fef33 = 0x55;
    *(uint8_t*)0x7fff001fef32 = 0x43;
    *(uint8_t*)0x7fff001fef31 = 0x71;
    *(uint64_t*)0x7fff001fef30 = v11395;

    // 0x141aa7483: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x32;
    *(uint8_t*)0x7fff001fef39 = 0xd4;
    *(uint64_t*)0x7fff001fef38 = v12127;

    // 0x141aa748b: mov qword ptr [r12 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v11470;

    // 0x141aa749a: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x1;
    *(uint8_t*)0x7fff001fef63 = 0x40;
    *(uint8_t*)0x7fff001fef62 = 0x32;
    *(uint8_t*)0x7fff001fef61 = 0xd4;
    *(uint64_t*)0x7fff001fef60 = v12151;

    // 0x141aa74a2: mov qword ptr [r12 + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t1010;
    *(uint8_t*)0x7fff001fef9e = t1011;
    *(uint8_t*)0x7fff001fef9d = t1012;
    *(uint8_t*)0x7fff001fef9c = t1013;
    *(uint8_t*)0x7fff001fef9b = t1014;
    *(uint8_t*)0x7fff001fef9a = t1015;
    *(uint8_t*)0x7fff001fef99 = t1016;
    *(uint64_t*)0x7fff001fef98 = v11586;

    // 0x141aa74aa: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v11817;

    // 0x141aa74b7: sub r8d, r9d
    *(bytes<0>*)<sym> = t1017;

    // 0x141aa74c7: add r8d, 0xb33
    *(bytes<0>*)<sym> = t1018;

    // 0x141aa74dc: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v12242;

    // 0x141aa751a: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12335;

    // 0x141aa75c5: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1019;
    *(uint8_t*)0x7fff001fefde = t1020;
    *(uint8_t*)0x7fff001fefdd = t1021;
    *(uint8_t*)0x7fff001fefdc = t1022;
    *(uint8_t*)0x7fff001fefdb = t1023;
    *(uint8_t*)0x7fff001fefda = t1024;
    *(uint8_t*)0x7fff001fefd9 = t1025;
    *(uint64_t*)0x7fff001fefd8 = v12510;

    // 0x141aa75da: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v12531;

    // 0x1403c29f6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x29;
    *(uint64_t*)0x7fff001fee38 = 0x1403c29fb;

    // 0x1403c2a03: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x2a;
    *(uint64_t*)0x7fff001feff8 = 0x1403c2a07;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1026;
    *(uint8_t*)0x7fff001feff6 = t1027;
    *(uint8_t*)0x7fff001feff5 = t1028;
    *(uint8_t*)0x7fff001feff4 = t1029;
    *(uint8_t*)0x7fff001feff3 = t1030;
    *(uint8_t*)0x7fff001feff2 = t1031;
    *(uint8_t*)0x7fff001feff1 = t1032;
    *(uint64_t*)0x7fff001feff0 = v12800;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1033;
    *(uint8_t*)0x7fff001fefee = t1034;
    *(uint8_t*)0x7fff001fefed = t1035;
    *(uint8_t*)0x7fff001fefec = t1036;
    *(uint8_t*)0x7fff001fefeb = t1037;
    *(uint8_t*)0x7fff001fefea = t1038;
    *(uint8_t*)0x7fff001fefe9 = t1039;
    *(uint64_t*)0x7fff001fefe8 = v12808;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1040;
    *(uint8_t*)0x7fff001fefe6 = t1041;
    *(uint8_t*)0x7fff001fefe5 = t1042;
    *(uint8_t*)0x7fff001fefe4 = t1043;
    *(uint8_t*)0x7fff001fefe3 = t1044;
    *(uint8_t*)0x7fff001fefe2 = t1045;
    *(uint8_t*)0x7fff001fefe1 = t1046;
    *(uint64_t*)0x7fff001fefe0 = v12840;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1047;
    *(uint8_t*)0x7fff001fefde = t1048;
    *(uint8_t*)0x7fff001fefdd = t1049;
    *(uint8_t*)0x7fff001fefdc = t1050;
    *(uint8_t*)0x7fff001fefdb = t1051;
    *(uint8_t*)0x7fff001fefda = t1052;
    *(uint8_t*)0x7fff001fefd9 = t1053;
    *(uint64_t*)0x7fff001fefd8 = v12838;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1054;
    *(uint8_t*)0x0 = t1054;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1055;
    *(uint8_t*)0x0 = t1055;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1056;
    *(uint8_t*)0x0 = t1056;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1057;
    *(uint8_t*)0x0 = t1057;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1058;
    *(uint8_t*)0x0 = t1058;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1059;
    *(uint8_t*)0x0 = t1059;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1060;
    *(uint8_t*)0x0 = t1060;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1061;
    *(uint8_t*)0x0 = t1061;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1062;
    *(uint8_t*)0x0 = t1062;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1063;
    *(uint8_t*)0x0 = t1063;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1064;
    *(uint8_t*)0x0 = t1064;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1065;
    *(uint8_t*)0x0 = t1065;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1066;
    *(uint8_t*)0x0 = t1066;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1067;
    *(uint8_t*)0x0 = t1067;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1068;
    *(uint8_t*)0x0 = t1068;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1069;
    *(uint8_t*)0x0 = t1069;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1070;
    *(uint8_t*)0x0 = t1070;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1071;
    *(uint8_t*)0x0 = t1071;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1072;
    *(uint8_t*)0x0 = t1072;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1073;
    *(uint8_t*)0x0 = t1073;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1074;
    *(uint8_t*)0x0 = t1074;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1075;
    *(uint8_t*)0x0 = t1075;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1076;
    *(uint8_t*)0x0 = t1076;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1077;
    *(uint8_t*)0x0 = t1077;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1078;
    *(uint8_t*)0x0 = t1078;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1079;
    *(uint8_t*)0x0 = t1079;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1080;
    *(uint8_t*)0x0 = t1080;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1081;
    *(uint8_t*)0x0 = t1081;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1083;
    *(uint8_t*)0x0 = t1083;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1084;
    *(uint8_t*)0x0 = t1084;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1085;
    *(uint8_t*)0x0 = t1085;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1086;
    *(uint8_t*)0x0 = t1086;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1087;
    *(uint8_t*)0x0 = t1087;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1088;
    *(uint8_t*)0x0 = t1088;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1089;
    *(uint8_t*)0x0 = t1089;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1090;
    *(uint8_t*)0x0 = t1090;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1091;
    *(uint8_t*)0x0 = t1091;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1092;
    *(uint8_t*)0x0 = t1092;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1093;
    *(uint8_t*)0x0 = t1093;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1094;
    *(uint8_t*)0x0 = t1094;
```
