# Devirtualized pseudocode — chain driver_1403a9305

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a9305` |
| seed | `0xb633bdb875cff16a` |
| insns_emulated | `4000` |
| expected_insns | `2559` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2508e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2379 |
| raw mem_writes | 4641 |
| stmts after lifting | 4416 |
| constant-only writes before fold | 2771 |
| constant-only writes after fold  | 2771 |
| byte-stores coalesced | 190 |
| stmts killed by DCE | 1919 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.08 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25090
```

## CSE common sub-expressions

```
    t1 = (v2859 * v2846)
    t2 = (v2984 * v2846)
    t3 = (v2986 + v2821)
    t4 = (v2998 + 0xfffffffffffffeb0)
    t5 = (v3006 - v2990)
    t6 = (v3022 + v3014)
    t7 = (v2990 + v2861)
    t8 = (v3036 + v3032)
    t9 = zext<?>(v3067)
   t10 = zext<?>(v3070)
   t11 = zext<?>(v3078)
   t12 = zext<?>(v3081)
   t13 = (v3089 >> 0x1c)
   t14 = zext<?>(v3109)
   t15 = zext<?>(v3112)
   t16 = (v3120 >> 0x1c)
   t17 = concat(0x0, (((~(v3138) & ~(v3142)) == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v3146)
   t19 = zext<?>(v3155)
   t20 = (v3156 << 0x1c)
   t21 = (v3082 | v3166)
   t22 = (v3180 >> 0x38)
   t23 = (v2861 >> 0x38)
   t24 = concat(extract<63:8>(v3189), (extract<7:0>(v3189) + extract<7:0>(v3182)))
   t25 = zext<?>(v3204)
   t26 = concat(extract<63:8>(v3205), (((~(v3214) & ~(v3218)) == 1) ? 0x1 : 0x0))
   t27 = concat(extract<63:8>(v3113), ((v3227 == 1) ? 0x1 : 0x0))
   t28 = concat(0x0, ((((~(v3138) & ~(v3142)) == 1) ? 0x1 : 0x0) & ((v3227 == 1) ? 0x1 : 0x0)))
   t29 = concat(0x0, (((((~(v3138) & ~(v3142)) == 1) ? 0x1 : 0x0) & ((v3227 == 1) ? 0x1 : 0x0)) | (((~(v3214) & ~(v3218)) == 1) ? 0x1 : 0x0)))
   t30 = concat(0x0, ((((((~(v3138) & ~(v3142)) == 1) ? 0x1 : 0x0) & ((v3227 == 1) ? 0x1 : 0x0)) | (((~(v3214) & ~(v3218)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3189) + extract<7:0>(v3182))))
   t31 = zext<?>(v3254)
   t32 = (v3255 << 0x38)
   t33 = (v3173 & v3264)
   t34 = (v3266 | v3257)
   t35 = (v3291 - v3273)
   t36 = concat(extract<63:8>(v5038), 0x0)
   t37 = zext<?>(v5051)
   t38 = concat(extract<63:8>(v5052), extract<7:0>((v4858 + v5040)))
   t39 = concat(extract<63:8>(v5054), (extract<7:0>((v4858 + v5040)) & 0x1f))
   t40 = concat(0xa49063, (0x4 + zext<?>(v5105)))
   t41 = concat(extract<63:8>(v5052), (extract<7:0>((v4858 + v5040)) & 0x1f))
   t42 = concat(0xa49063, ((0x4 + zext<?>(v5105)) << 0x5))
   t43 = concat(0xa49063, (((0x4 + zext<?>(v5105)) << 0x5) | (extract<7:0>((v4858 + v5040)) & 0x1f)))
   t44 = (v5719 - v5701)
   t45 = (v6668 - v6613)
   t46 = (v7559 ^ v7555)
   t47 = (v7561 * v7555)
   t48 = (v7572 >> 0x3c)
   t49 = (v7581 >> 0x20)
   t50 = (v7583 >> (zext<64>(extract<7:0>(v7574)) & 0x3f))
   t51 = (v7590 ^ v7568)
   t52 = (v7622 * v7555)
   t53 = (v7635 ^ v7633)
   t54 = (v7637 * v7633)
   t55 = (v7648 >> 0x3c)
   t56 = (v7657 >> 0x20)
   t57 = (v7659 >> (zext<64>(extract<7:0>(v7650)) & 0x3f))
   t58 = (v7666 ^ v7644)
   t59 = (v7673 * v7633)
   t60 = (v7680 ^ v7629)
   t61 = (v7693 ^ v7691)
   t62 = (v7695 * v7691)
   t63 = (v7706 >> 0x3c)
   t64 = (v7715 >> 0x20)
   t65 = (v7717 >> (zext<64>(extract<7:0>(v7708)) & 0x3f))
   t66 = (v7731 ^ v7684)
   t67 = (v7724 ^ v7702)
   t68 = (v7740 * v7691)
   t69 = (v7747 ^ v7629)
   t70 = (v7760 ^ v7758)
   t71 = (v7762 * v7758)
   t72 = (v7773 >> 0x3c)
   t73 = (v7782 >> 0x20)
   t74 = (v7784 >> (zext<64>(extract<7:0>(v7775)) & 0x3f))
   t75 = (v7798 ^ v7751)
   t76 = (v7800 | v7733)
   t77 = (v7791 ^ v7769)
   t78 = (v7814 * v7758)
   t79 = (v7821 ^ v7629)
   t80 = (v7832 ^ v7825)
   t81 = (v7834 | v7807)
   t82 = concat(0x0, ((v7949 == 0) ? 0x1 : 0x0))
   t83 = zext<?>(v8086)
   t84 = (v8107 * v8105)
   t85 = (v8150 * v8087)
   t86 = (v8156 + v8152)
   t87 = (v8437 ^ v8433)
   t88 = (v8439 * v8433)
   t89 = (v8450 >> 0x3c)
   t90 = (v8459 >> 0x20)
   t91 = (v8461 >> (zext<64>(extract<7:0>(v8452)) & 0x3f))
   t92 = (v8468 ^ v8446)
   t93 = (v8485 * v8433)
   t94 = (v8498 ^ v8496)
   t95 = (v8500 * v8496)
   t96 = (v8511 >> 0x3c)
   t97 = (v8520 >> 0x20)
   t98 = (v8522 >> (zext<64>(extract<7:0>(v8513)) & 0x3f))
   t99 = (v8529 ^ v8507)
  t100 = (v8536 * v8496)
  t101 = (v8492 ^ v8543)
  t102 = (v8556 ^ v8554)
  t103 = (v8558 * v8554)
  t104 = (v8569 >> 0x3c)
  t105 = (v8578 >> 0x20)
  t106 = (v8580 >> (zext<64>(extract<7:0>(v8571)) & 0x3f))
  t107 = (v8594 ^ v8547)
  t108 = (v8587 ^ v8565)
  t109 = (v8616 * v8554)
  t110 = (v8623 ^ v8543)
  t111 = (v8634 ^ v8627)
  t112 = concat(0x0, ((v8648 == 1) ? 0x1 : 0x0))
  t113 = (v8665 ^ v8663)
  t114 = (v8667 * v8663)
  t115 = (v8678 >> 0x3c)
  t116 = (v8687 >> 0x20)
  t117 = (v8689 >> (zext<64>(extract<7:0>(v8680)) & 0x3f))
  t118 = zext<?>(v8708)
  t119 = (v8696 ^ v8674)
  t120 = (v8737 * v8663)
  t121 = (v8744 ^ v8543)
  t122 = (v8755 ^ v8748)
  t123 = (v8643 | v8603)
  t124 = (v8775 | v8757)
  t125 = concat(extract<63:8>(v8757), ((v8787 == 0) ? 0x1 : 0x0))
  t126 = concat(0x0, (0x1 & ((v8787 == 0) ? 0x1 : 0x0)))
  t127 = (v8883 ^ v8881)
  t128 = (v8885 * v8881)
  t129 = (v8896 >> 0x3c)
  t130 = (v8905 >> 0x20)
  t131 = (v8907 >> (zext<64>(extract<7:0>(v8898)) & 0x3f))
  t132 = (v8914 ^ v8892)
  t133 = (v8945 * v8881)
  t134 = (v8958 ^ v8956)
  t135 = (v8960 * v8956)
  t136 = (v8971 >> 0x3c)
  t137 = (v8980 >> 0x20)
  t138 = (v8982 >> (zext<64>(extract<7:0>(v8973)) & 0x3f))
  t139 = (v8989 ^ v8967)
  t140 = (v8996 * v8956)
  t141 = (v9003 ^ v8952)
  t142 = (v9016 ^ v9014)
  t143 = (v9018 * v9014)
  t144 = (v9029 >> 0x3c)
  t145 = (v9038 >> 0x20)
  t146 = (v9040 >> (zext<64>(extract<7:0>(v9031)) & 0x3f))
  t147 = (v9054 ^ v9007)
  t148 = (v9047 ^ v9025)
  t149 = (v9063 * v9014)
  t150 = (v9070 ^ v8952)
  t151 = (v9081 ^ v9074)
  t152 = (v9083 | v9056)
  t153 = (v9099 ^ v9097)
  t154 = (v9101 * v9097)
  t155 = (v9112 >> 0x3c)
  t156 = (v9121 >> 0x20)
  t157 = (v9123 >> (zext<64>(extract<7:0>(v9114)) & 0x3f))
  t158 = (v9130 ^ v9108)
  t159 = (v9137 * v9097)
  t160 = (v9144 ^ v8952)
  t161 = (v9155 ^ v9148)
  t162 = (v8152 - v8166)
  t163 = (v9174 + v9164)
  t164 = (v9215 + v9207)
  t165 = (v9157 | v9090)
  t166 = concat(0x0, ((v9247 == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v9253)
  t168 = (v9276 ^ v9274)
  t169 = (v9278 * v9274)
  t170 = (v9289 >> 0x3c)
  t171 = (v9298 >> 0x20)
  t172 = (v9300 >> (zext<64>(extract<7:0>(v9291)) & 0x3f))
  t173 = (v9307 ^ v9285)
  t174 = (v9314 * v9274)
  t175 = (v9321 ^ v8952)
  t176 = (v9207 + v9325)
  t177 = (v9343 - v9238)
  t178 = (v9345 + v9353)
  t179 = (v9355 * v9261)
  t180 = (v9238 + v9363)
  t181 = (v9380 - v9367)
  t182 = (v9392 ^ v9390)
  t183 = (v9394 * v9390)
  t184 = (v9405 >> 0x3c)
  t185 = (v9414 >> 0x20)
  t186 = (v9416 >> (zext<64>(extract<7:0>(v9407)) & 0x3f))
  t187 = (v9430 + v9382)
  t188 = (v9423 ^ v9401)
  t189 = (v9440 * v9390)
  t190 = (v9453 ^ v9451)
  t191 = (v9455 * v9451)
  t192 = (v9466 >> 0x3c)
  t193 = (v9475 >> 0x20)
  t194 = (v9477 >> (zext<64>(extract<7:0>(v9468)) & 0x3f))
  t195 = (v9484 ^ v9462)
  t196 = (v9491 * v9451)
  t197 = (v9447 ^ v9498)
  t198 = (v9509 ^ v9502)
  t199 = (v9520 ^ v9518)
  t200 = (v9522 * v9518)
  t201 = (v9533 >> 0x3c)
  t202 = (v9542 >> 0x20)
  t203 = (v9544 >> (zext<64>(extract<7:0>(v9535)) & 0x3f))
  t204 = (v9551 ^ v9529)
  t205 = (v9558 * v9518)
  t206 = (v9565 ^ v9498)
  t207 = (v9578 ^ v9576)
  t208 = (v9580 * v9576)
  t209 = (v9591 >> 0x3c)
  t210 = (v9600 >> 0x20)
  t211 = (v9602 >> (zext<64>(extract<7:0>(v9593)) & 0x3f))
  t212 = (v9616 ^ v9569)
  t213 = (v9618 | v9511)
  t214 = (v9609 ^ v9587)
  t215 = (v9632 * v9576)
  t216 = (v9639 ^ v9498)
  t217 = (v9650 ^ v9643)
  t218 = (v9652 | v9625)
  t219 = concat(0x0, ((v9694 == 1) ? 0x1 : 0x0))
  t220 = (v8435 ^ v9726)
  t221 = (v9728 * v9726)
  t222 = (v9739 >> 0x3c)
  t223 = (v9748 >> 0x20)
  t224 = (v9750 >> (zext<64>(extract<7:0>(v9741)) & 0x3f))
  t225 = (v9757 ^ v9735)
  t226 = (v9764 * v9726)
  t227 = (v9771 ^ v9498)
  t228 = (v9775 + v9207)
  t229 = (v9782 - v9238)
  t230 = (v9790 - v9363)
  t231 = (v9814 + v9806)
  t232 = (v9824 + v4867)
  t233 = (v9826 + v8166)
  t234 = (v9842 + v9367)
  t235 = (v9858 + v9870)
  t236 = (v9903 * v9899)
  t237 = (v9909 | v8128)
  t238 = (v9925 * v9901)
  t239 = (v9933 * v9927)
  t240 = (v9927 * v9939)
  t241 = (v9941 + v9905)
  t242 = (v9979 * v9931)
  t243 = (v9981 + v9935)
  t244 = (v9931 * v9939)
  t245 = (v9935 - v10049)
  t246 = (v10053 + v10043)
  t247 = (v10027 - v10049)
  t248 = (v10035 - v10049)
  t249 = (v10049 + v9945)
  t250 = (v10069 * v10093)
  t251 = (v10077 - v10095)
  t252 = (v10061 - v10095)
  t253 = (v10085 + v10095)
  t254 = (v10179 - v10172)
  t255 = (v10181 + v10189)
  t256 = (v9918 * v10191)
  t257 = (v10203 - v10199)
  t258 = (v10205 - v10172)
  t259 = (v10213 + v10189)
  t260 = (v10249 | v10231)
  t261 = (v10221 * v10251)
  t262 = (v10191 - v10269)
  t263 = (v10273 - v10199)
  t264 = (v10199 + v10172)
  t265 = (v10289 + v10269)
  t266 = (v10305 + v10297)
  t267 = zext<?>(v10342)
  t268 = zext<?>(v10350)
  t269 = zext<?>(v10374)
  t270 = (v10391 >> 0x1e)
  t271 = zext<?>(v10425)
  t272 = zext<?>(v10428)
  t273 = concat(0x0, (((~(v10445) & ~(v10449)) == 1) ? 0x1 : 0x0))
  t274 = concat(0x0, (((~(v10462) & ~(v10466)) == 1) ? 0x1 : 0x0))
  t275 = zext<?>(v10470)
  t276 = zext<?>(v10481)
  t277 = zext<?>(v10489)
  t278 = zext<?>(v10498)
  t279 = zext<?>(v10507)
  t280 = (v10499 << 0x1e)
  t281 = (v10529 >> 0x3c)
  t282 = concat(0x0, extract<7:0>(v10531))
  t283 = concat(extract<63:8>(v10375), (((~(v10558) & ~(v10562)) == 1) ? 0x1 : 0x0))
  t284 = zext<?>(v10566)
  t285 = concat(extract<63:8>(v10567), ((v10580 == 1) ? 0x1 : 0x0))
  t286 = concat(0x0, ((((~(v10445) & ~(v10449)) == 1) ? 0x1 : 0x0) & ((v10580 == 1) ? 0x1 : 0x0)))
  t287 = concat(0x0, (((((~(v10445) & ~(v10449)) == 1) ? 0x1 : 0x0) & ((v10580 == 1) ? 0x1 : 0x0)) | (((~(v10558) & ~(v10562)) == 1) ? 0x1 : 0x0)))
  t288 = concat(extract<63:8>(v10508), (((~(v10600) & ~(v10604)) == 1) ? 0x1 : 0x0))
  t289 = zext<?>(v10608)
  t290 = zext<?>(v10617)
  t291 = concat(extract<63:8>(v10618), ((v10631 == 1) ? 0x1 : 0x0))
  t292 = concat(0x0, (extract<7:0>(v10531) + (((((~(v10445) & ~(v10449)) == 1) ? 0x1 : 0x0) & ((v10580 == 1) ? 0x1 : 0x0)) | (((~(v10558) & ~(v10562)) == 1) ? 0x1 : 0x0))))
  t293 = concat(0x0, ((((~(v10462) & ~(v10466)) == 1) ? 0x1 : 0x0) & ((v10631 == 1) ? 0x1 : 0x0)))
  t294 = concat(0x0, (((((~(v10462) & ~(v10466)) == 1) ? 0x1 : 0x0) & ((v10631 == 1) ? 0x1 : 0x0)) | (((~(v10600) & ~(v10604)) == 1) ? 0x1 : 0x0)))
  t295 = concat(0x0, ((((((~(v10462) & ~(v10466)) == 1) ? 0x1 : 0x0) & ((v10631 == 1) ? 0x1 : 0x0)) | (((~(v10600) & ~(v10604)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10531)))
  t296 = concat(0x0, ((extract<7:0>(v10531) + (((((~(v10445) & ~(v10449)) == 1) ? 0x1 : 0x0) & ((v10580 == 1) ? 0x1 : 0x0)) | (((~(v10558) & ~(v10562)) == 1) ? 0x1 : 0x0))) - ((((((~(v10462) & ~(v10466)) == 1) ? 0x1 : 0x0) & ((v10631 == 1) ? 0x1 : 0x0)) | (((~(v10600) & ~(v10604)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10531))))
  t297 = (v10522 & v10681)
  t298 = zext<?>(v10691)
  t299 = (v10692 << 0x3c)
  t300 = (v10683 | v10694)
  t301 = (v10737 - v10701)
  t302 = (v10751 + v10701)
  t303 = (v10815 & v10817)
  t304 = (v10764 & v10817)
  t305 = (v10340 >> 0x24)
  t306 = zext<?>(v10849)
  t307 = zext<?>(v10865)
  t308 = zext<?>(v10889)
  t309 = -(v10795)
  t310 = (v10890 << 0x24)
  t311 = (v10921 + v10906)
  t312 = (v10807 + v10937)
  t313 = -(v10937)
  t314 = (v10906 - v10937)
  t315 = (v10957 + v10701)
  t316 = (v10973 * v9254)
  t317 = (v10941 + v10975)
  t318 = (v10965 - v10975)
  t319 = (v10949 - v10975)
  t320 = zext<?>(v11112)
  t321 = zext<?>(v11123)
  t322 = zext<?>(v11131)
  t323 = zext<?>(v11144)
  t324 = zext<?>(v11191)
  t325 = zext<?>(v11199)
  t326 = zext<?>(v11231)
  t327 = zext<?>(v11248)
  t328 = (v11249 << 0x1c)
  t329 = (v11200 | v11257)
  t330 = (v11264 & v11282)
  t331 = (v11298 * v11291)
  t332 = -(v11545)
  t333 = zext<?>(v14598)
  t334 = zext<?>(v14601)
  t335 = zext<?>(v14610)
  t336 = zext<?>(v14620)
  t337 = zext<?>(v14631)
  t338 = zext<?>(v14642)
  t339 = zext<?>(v14650)
  t340 = concat(0x0, (((~(v14681) & ~(v14685)) == 1) ? 0x1 : 0x0))
  t341 = zext<?>(v14706)
  t342 = zext<?>(v14725)
  t343 = (v14734 << 0x1c)
  t344 = (v14651 | v14736)
  t345 = concat(extract<63:8>(v14621), ((v14755 == 1) ? 0x1 : 0x0))
  t346 = concat(0x0, ((((~(v14681) & ~(v14685)) == 1) ? 0x1 : 0x0) & ((v14755 == 1) ? 0x1 : 0x0)))
  t347 = concat(0x0, (((((~(v14681) & ~(v14685)) == 1) ? 0x1 : 0x0) & ((v14755 == 1) ? 0x1 : 0x0)) - zext<?>(v14768)))
  t348 = (v14743 & v14782)
  t349 = zext<?>(v14792)
  t350 = (v14793 << 0x38)
  t351 = (v14784 | v14795)
  t352 = (v14809 * v14802)
  t353 = (v14811 + v14825)
  t354 = (v14825 + v14835)
  t355 = (v14841 + v14825)
  t356 = (v14817 + v14825)
  t357 = -(v14891)
  t358 = (v14875 - v14949)
  t359 = (v14883 - v14949)
  t360 = (v14969 - v14949)
  t361 = (v14941 + v14949)
  t362 = (v14953 * v14987)
  t363 = (v14993 - v14989)
  t364 = (v14971 - v14989)
  t365 = (v14979 + v14989)
  t366 = (v15140 * v15150)
  t367 = (v15157 + v15132)
  t368 = (v15176 | v8596)
  t369 = concat(0x0, ((v15183 == 1) ? 0x1 : 0x0))
  t370 = zext<?>(v15278)
  t371 = (v15297 | v15279)
  t372 = (v15304 | v8205)
  t373 = (v15311 | v15288)
  t374 = (v15327 | v15318)
  t375 = (v15388 + v4984)
  t376 = (v15392 * v15336)
  t377 = (v15400 + v15382)
  t378 = (v15425 - v15427)
  t379 = (v15437 + v15427)
  t380 = (v15437 * v15443)
  t381 = (v15449 + v15445)
  t382 = (v15476 * v15423)
  t383 = (v15478 + v15453)
  t384 = (v15482 + v15472)
  t385 = (v15498 * v15441)
  t386 = (v15500 * v15504)
  t387 = (v15453 + v15423)
  t388 = (v15510 - v15506)
  t389 = (v15520 + v15512)
  t390 = (v15490 - v15506)
  t391 = (v15534 - v15530)
  t392 = (v15550 + v15542)
  t393 = (v15560 - v15506)
  t394 = (v15582 - v15530)
  t395 = (v15568 - v15506)
  t396 = (v15606 - v15530)
  t397 = (v15622 - v15640)
  t398 = (v15644 * v15334)
  t399 = (v15512 - v15630)
  t400 = (v15658 - v15640)
  t401 = (v15640 + v15654)
  t402 = (v15666 - v15654)
  t403 = (v15441 * v15562)
  t404 = (v15690 + v15506)
  t405 = (v15694 + v15630)
  t406 = (v15598 - v15674)
  t407 = (v15702 + v15674)
  t408 = (v15775 * v15504)
  t409 = (v15787 - v15783)
  t410 = (v15783 + v15773)
  t411 = (v15805 - v15797)
  t412 = (v15797 + v15817)
  t413 = (v15789 - v15817)
  t414 = (v15837 - v15821)
  t415 = (v15851 + v15859)
  t416 = (v15877 + v15869)
  t417 = (v15861 * v15652)
  t418 = (v15879 + v15887)
  t419 = (v16103 * v15504)
  t420 = (v16095 * v15504)
  t421 = (v16113 + v16109)
  t422 = (v16115 + 0x41730)
  t423 = (v16109 - v16131)
  t424 = (v16143 + v16135)
  t425 = (v16165 + v16157)
  t426 = (v16157 - v16175)
  t427 = (v15652 * v16179)
  t428 = (v16179 - v16187)
  t429 = (v16199 + v16191)
  t430 = (v16223 + v16221)
  t431 = (v16237 + v4932)
  t432 = (v16239 + v16131)
  t433 = (v16255 + v16175)
  t434 = (v16263 + v16187)
  t435 = (v16295 + v16287)
  t436 = (v16297 + v9880)
  t437 = (v16479 * v16477)
  t438 = (v16485 >> 0x20)
  t439 = (v16494 >> 0x3c)
  t440 = (v16487 >> (zext<64>(extract<7:0>(v16496)) & 0x3f))
  t441 = (v16503 ^ v16481)
  t442 = (v16512 * v16477)
  t443 = (v16519 ^ v16473)
  t444 = (v16475 << 0x30)
  t445 = (v16530 | v16369)
  t446 = (v16544 * v16523)
  t447 = -(v16546)
  t448 = (v16562 * v16523)
  t449 = (v16568 ^ v16473)
  t450 = (v16570 ^ v16564)
  t451 = (v16584 * v16523)
  t452 = (v16590 - v16586)
  t453 = extract<63:56>(v2048)
  t454 = extract<55:48>(v2048)
  t455 = extract<47:40>(v2048)
  t456 = extract<39:32>(v2048)
  t457 = extract<31:24>(v2048)
  t458 = extract<23:16>(v2048)
  t459 = extract<15:8>(v2048)
  t460 = extract<63:56>(v2050)
  t461 = extract<55:48>(v2050)
  t462 = extract<47:40>(v2050)
  t463 = extract<39:32>(v2050)
  t464 = extract<31:24>(v2050)
  t465 = extract<23:16>(v2050)
  t466 = extract<15:8>(v2050)
  t467 = extract<63:56>(v2054)
  t468 = extract<55:48>(v2054)
  t469 = extract<47:40>(v2054)
  t470 = extract<39:32>(v2054)
  t471 = extract<31:24>(v2054)
  t472 = extract<23:16>(v2054)
  t473 = extract<15:8>(v2054)
  t474 = extract<63:56>(v2058)
  t475 = extract<55:48>(v2058)
  t476 = extract<47:40>(v2058)
  t477 = extract<39:32>(v2058)
  t478 = extract<31:24>(v2058)
  t479 = extract<23:16>(v2058)
  t480 = extract<15:8>(v2058)
  t481 = extract<63:56>(v2056)
  t482 = extract<55:48>(v2056)
  t483 = extract<47:40>(v2056)
  t484 = extract<39:32>(v2056)
  t485 = extract<31:24>(v2056)
  t486 = extract<23:16>(v2056)
  t487 = extract<15:8>(v2056)
  t488 = extract<63:56>(v2051)
  t489 = extract<55:48>(v2051)
  t490 = extract<47:40>(v2051)
  t491 = extract<39:32>(v2051)
  t492 = extract<31:24>(v2051)
  t493 = extract<23:16>(v2051)
  t494 = extract<15:8>(v2051)
  t495 = extract<63:56>(v2053)
  t496 = extract<55:48>(v2053)
  t497 = extract<47:40>(v2053)
  t498 = extract<39:32>(v2053)
  t499 = extract<31:24>(v2053)
  t500 = extract<23:16>(v2053)
  t501 = extract<15:8>(v2053)
  t502 = extract<63:56>(v2055)
  t503 = extract<55:48>(v2055)
  t504 = extract<47:40>(v2055)
  t505 = extract<39:32>(v2055)
  t506 = extract<31:24>(v2055)
  t507 = extract<23:16>(v2055)
  t508 = extract<15:8>(v2055)
  t509 = extract<63:56>(v2057)
  t510 = extract<55:48>(v2057)
  t511 = extract<47:40>(v2057)
  t512 = extract<39:32>(v2057)
  t513 = extract<31:24>(v2057)
  t514 = extract<23:16>(v2057)
  t515 = extract<15:8>(v2057)
  t516 = extract<63:56>(v2403)
  t517 = extract<55:48>(v2403)
  t518 = extract<47:40>(v2403)
  t519 = extract<39:32>(v2403)
  t520 = extract<31:24>(v2403)
  t521 = extract<23:16>(v2403)
  t522 = extract<15:8>(v2403)
  t523 = extract<63:56>(v2059)
  t524 = extract<55:48>(v2059)
  t525 = extract<47:40>(v2059)
  t526 = extract<39:32>(v2059)
  t527 = extract<31:24>(v2059)
  t528 = extract<23:16>(v2059)
  t529 = extract<15:8>(v2059)
  t530 = extract<63:56>(v2049)
  t531 = extract<55:48>(v2049)
  t532 = extract<47:40>(v2049)
  t533 = extract<39:32>(v2049)
  t534 = extract<31:24>(v2049)
  t535 = extract<23:16>(v2049)
  t536 = extract<15:8>(v2049)
  t537 = extract<63:56>(v2846)
  t538 = extract<55:48>(v2846)
  t539 = extract<47:40>(v2846)
  t540 = extract<39:32>(v2846)
  t541 = extract<31:24>(v2846)
  t542 = extract<23:16>(v2846)
  t543 = extract<15:8>(v2846)
  t544 = extract<63:56>(v3044)
  t545 = extract<55:48>(v3044)
  t546 = extract<47:40>(v3044)
  t547 = extract<39:32>(v3044)
  t548 = extract<31:24>(v3044)
  t549 = extract<23:16>(v3044)
  t550 = extract<15:8>(v3044)
  t551 = extract<31:0>(v3065)
  t552 = (v3067 & 0xfffffff)
  t553 = extract<31:0>((v2861 + v2844))
  t554 = (v3078 & 0xfffffff)
  t555 = extract<63:56>(v2844)
  t556 = extract<55:48>(v2844)
  t557 = extract<47:40>(v2844)
  t558 = extract<39:32>(v2844)
  t559 = extract<31:24>(v2844)
  t560 = extract<23:16>(v2844)
  t561 = extract<15:8>(v2844)
  t562 = extract<31:0>(v3102)
  t563 = (v3109 & 0xfffffff)
  t564 = (v3070 - v3081)
  t565 = (extract<31:0>(v3122) + extract<31:0>(v3144))
  t566 = (extract<31:0>(v3102) + v3146)
  t567 = (v3155 & 0xfffffff)
  t568 = (v3112 - v3204)
  t569 = (v3146 & 0xfffffff)
  t570 = ((((((~(v3138) & ~(v3142)) == 1) ? 0x1 : 0x0) & ((v3227 == 1) ? 0x1 : 0x0)) | (((~(v3214) & ~(v3218)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3189) + extract<7:0>(v3182)))
  t571 = zext<?>(v3253)
  t572 = extract<63:56>(v3273)
  t573 = extract<55:48>(v3273)
  t574 = extract<47:40>(v3273)
  t575 = extract<39:32>(v3273)
  t576 = extract<31:24>(v3273)
  t577 = extract<23:16>(v3273)
  t578 = extract<15:8>(v3273)
  t579 = extract<63:56>(v3301)
  t580 = extract<55:48>(v3301)
  t581 = extract<47:40>(v3301)
  t582 = extract<39:32>(v3301)
  t583 = extract<31:24>(v3301)
  t584 = extract<23:16>(v3301)
  t585 = extract<15:8>(v3301)
  t586 = extract<63:56>(v4880)
  t587 = extract<55:48>(v4880)
  t588 = extract<47:40>(v4880)
  t589 = extract<39:32>(v4880)
  t590 = extract<31:24>(v4880)
  t591 = extract<23:16>(v4880)
  t592 = extract<15:8>(v4880)
  t593 = extract<63:56>(v4893)
  t594 = extract<55:48>(v4893)
  t595 = extract<47:40>(v4893)
  t596 = extract<39:32>(v4893)
  t597 = extract<31:24>(v4893)
  t598 = extract<23:16>(v4893)
  t599 = extract<15:8>(v4893)
  t600 = extract<63:56>(v4906)
  t601 = extract<55:48>(v4906)
  t602 = extract<47:40>(v4906)
  t603 = extract<39:32>(v4906)
  t604 = extract<31:24>(v4906)
  t605 = extract<23:16>(v4906)
  t606 = extract<15:8>(v4906)
  t607 = extract<63:56>(v4919)
  t608 = extract<55:48>(v4919)
  t609 = extract<47:40>(v4919)
  t610 = extract<39:32>(v4919)
  t611 = extract<31:24>(v4919)
  t612 = extract<23:16>(v4919)
  t613 = extract<15:8>(v4919)
  t614 = extract<63:56>(v4945)
  t615 = extract<55:48>(v4945)
  t616 = extract<47:40>(v4945)
  t617 = extract<39:32>(v4945)
  t618 = extract<31:24>(v4945)
  t619 = extract<23:16>(v4945)
  t620 = extract<15:8>(v4945)
  t621 = extract<63:56>(v4958)
  t622 = extract<55:48>(v4958)
  t623 = extract<47:40>(v4958)
  t624 = extract<39:32>(v4958)
  t625 = extract<31:24>(v4958)
  t626 = extract<23:16>(v4958)
  t627 = extract<15:8>(v4958)
  t628 = extract<63:56>(v4984)
  t629 = extract<55:48>(v4984)
  t630 = extract<47:40>(v4984)
  t631 = extract<39:32>(v4984)
  t632 = extract<31:24>(v4984)
  t633 = extract<23:16>(v4984)
  t634 = extract<15:8>(v4984)
  t635 = extract<31:0>((v4858 + v5040))
  t636 = (extract<7:0>((v4858 + v5040)) & 0x1f)
  t637 = (extract<31:0>(v7951) & 0x1)
  t638 = extract<63:56>(v8087)
  t639 = extract<55:48>(v8087)
  t640 = extract<47:40>(v8087)
  t641 = extract<39:32>(v8087)
  t642 = extract<31:24>(v8086)
  t643 = extract<23:16>(v8086)
  t644 = extract<15:8>(v8086)
  t645 = extract<63:56>(v8109)
  t646 = extract<55:48>(v8109)
  t647 = extract<47:40>(v8109)
  t648 = extract<39:32>(v8109)
  t649 = extract<31:24>(v8109)
  t650 = extract<23:16>(v8109)
  t651 = extract<15:8>(v8109)
  t652 = extract<63:56>(v8166)
  t653 = extract<55:48>(v8166)
  t654 = extract<47:40>(v8166)
  t655 = extract<39:32>(v8166)
  t656 = extract<31:24>(v8166)
  t657 = extract<23:16>(v8166)
  t658 = extract<15:8>(v8166)
  t659 = (((0x4 + zext<?>(v5105)) << 0x5) | (extract<7:0>((v4858 + v5040)) & 0x1f))
  t660 = extract<63:56>(v8596)
  t661 = extract<55:48>(v8596)
  t662 = extract<47:40>(v8596)
  t663 = extract<39:32>(v8596)
  t664 = extract<31:24>(v8596)
  t665 = extract<23:16>(v8596)
  t666 = extract<15:8>(v8596)
  t667 = zext<?>(v8707)
  t668 = extract<63:56>(v8709)
  t669 = extract<55:48>(v8709)
  t670 = extract<47:40>(v8709)
  t671 = extract<39:32>(v8709)
  t672 = extract<31:24>(v8708)
  t673 = extract<23:16>(v8708)
  t674 = extract<15:8>(v8708)
  t675 = extract<63:56>(v8757)
  t676 = extract<55:48>(v8757)
  t677 = extract<47:40>(v8757)
  t678 = extract<39:32>(v8757)
  t679 = extract<31:24>(v8757)
  t680 = extract<23:16>(v8757)
  t681 = extract<15:8>(v8757)
  t682 = (extract<31:0>(v9251) & 0x1)
  t683 = extract<63:56>(v9254)
  t684 = extract<55:48>(v9254)
  t685 = extract<47:40>(v9254)
  t686 = extract<39:32>(v9254)
  t687 = extract<31:24>(v9253)
  t688 = extract<23:16>(v9253)
  t689 = extract<15:8>(v9253)
  t690 = extract<63:56>(v9325)
  t691 = extract<55:48>(v9325)
  t692 = extract<47:40>(v9325)
  t693 = extract<39:32>(v9325)
  t694 = extract<31:24>(v9325)
  t695 = extract<23:16>(v9325)
  t696 = extract<15:8>(v9325)
  t697 = extract<63:56>(v9367)
  t698 = extract<55:48>(v9367)
  t699 = extract<47:40>(v9367)
  t700 = extract<39:32>(v9367)
  t701 = extract<31:24>(v9367)
  t702 = extract<23:16>(v9367)
  t703 = extract<15:8>(v9367)
  t704 = extract<63:56>(v9880)
  t705 = extract<55:48>(v9880)
  t706 = extract<47:40>(v9880)
  t707 = extract<39:32>(v9880)
  t708 = extract<31:24>(v9880)
  t709 = extract<23:16>(v9880)
  t710 = extract<15:8>(v9880)
  t711 = extract<63:56>(v10151)
  t712 = extract<55:48>(v10151)
  t713 = extract<47:40>(v10151)
  t714 = extract<39:32>(v10151)
  t715 = extract<31:24>(v10151)
  t716 = extract<23:16>(v10151)
  t717 = extract<15:8>(v10151)
  t718 = extract<63:56>(v10251)
  t719 = extract<55:48>(v10251)
  t720 = extract<47:40>(v10251)
  t721 = extract<39:32>(v10251)
  t722 = extract<31:24>(v10251)
  t723 = extract<23:16>(v10251)
  t724 = extract<15:8>(v10251)
  t725 = extract<63:56>(v10319)
  t726 = extract<55:48>(v10319)
  t727 = extract<47:40>(v10319)
  t728 = extract<39:32>(v10319)
  t729 = extract<31:24>(v10319)
  t730 = extract<23:16>(v10319)
  t731 = extract<15:8>(v10319)
  t732 = extract<31:0>(v10340)
  t733 = (v10350 & 0x3fffffff)
  t734 = extract<31:0>(v10393)
  t735 = -(v10374)
  t736 = (v10425 + extract<31:0>(v10451))
  t737 = (v10470 & 0x3fffffff)
  t738 = (v10470 - v10428)
  t739 = (v10489 - extract<31:0>(v10468))
  t740 = (0x3fffffff & v10498)
  t741 = -(v10481)
  t742 = (extract<31:0>(v10393) + extract<31:0>(v10451))
  t743 = (v10566 & 0x3fffffff)
  t744 = (v10507 - v10481)
  t745 = (v10428 + extract<31:0>(v10468))
  t746 = -(v10608)
  t747 = (v10617 & 0x3fffffff)
  t748 = ((extract<7:0>(v10531) + (((((~(v10445) & ~(v10449)) == 1) ? 0x1 : 0x0) & ((v10580 == 1) ? 0x1 : 0x0)) | (((~(v10558) & ~(v10562)) == 1) ? 0x1 : 0x0))) - ((((((~(v10462) & ~(v10466)) == 1) ? 0x1 : 0x0) & ((v10631 == 1) ? 0x1 : 0x0)) | (((~(v10600) & ~(v10604)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10531)))
  t749 = zext<?>(v10690)
  t750 = extract<63:56>(v10774)
  t751 = extract<55:48>(v10774)
  t752 = extract<47:40>(v10774)
  t753 = extract<39:32>(v10774)
  t754 = extract<31:24>(v10774)
  t755 = extract<23:16>(v10774)
  t756 = extract<15:8>(v10774)
  t757 = extract<31:0>(v10833)
  t758 = (v10826 - v10819)
  t759 = (extract<31:0>(v10833) + zext<?>(v10859))
  t760 = (v10865 - (v10849 + zext<?>(v10883)))
  t761 = extract<63:56>(v11027)
  t762 = extract<55:48>(v11027)
  t763 = extract<47:40>(v11027)
  t764 = extract<39:32>(v11027)
  t765 = extract<31:24>(v11027)
  t766 = extract<23:16>(v11027)
  t767 = extract<15:8>(v11027)
  t768 = (0xa4906380 + v8708)
  t769 = (0x20906380 & v8708)
  t770 = (v11123 + v11123)
  t771 = (v11112 - v11131)
  t772 = (v11112 & 0xfffffff)
  t773 = (v11144 & 0xfffffff)
  t774 = (v11191 - 0x4906380)
  t775 = (0xa + zext<?>(v11225))
  t776 = (v11191 - v11199)
  t777 = (v11231 - zext<?>(v11242))
  t778 = extract<63:56>(v11545)
  t779 = extract<55:48>(v11545)
  t780 = extract<47:40>(v11545)
  t781 = extract<39:32>(v11545)
  t782 = extract<31:24>(v11545)
  t783 = extract<23:16>(v11545)
  t784 = extract<15:8>(v11545)
  t785 = extract<63:56>(v11560)
  t786 = extract<55:48>(v11560)
  t787 = extract<47:40>(v11560)
  t788 = extract<39:32>(v11560)
  t789 = extract<31:24>(v11560)
  t790 = extract<23:16>(v11560)
  t791 = extract<15:8>(v11560)
  t792 = extract<31:0>((v14536 + v14596))
  t793 = (v14598 + 0x83a00000)
  t794 = (0x83b9fcae & v8708)
  t795 = (v14610 + v14610)
  t796 = (v14601 - v14620)
  t797 = (v14601 & 0xfffffff)
  t798 = (v14631 & 0xfffffff)
  t799 = (v8708 - v14642)
  t800 = (0x8 + extract<31:0>(v14687))
  t801 = (v14642 - v14650)
  t802 = (v14706 - zext<?>(v14717))
  t803 = (v14706 - v14725)
  t804 = (((((~(v14681) & ~(v14685)) == 1) ? 0x1 : 0x0) & ((v14755 == 1) ? 0x1 : 0x0)) - zext<?>(v14768))
  t805 = zext<?>(v14791)
  t806 = extract<63:56>(v15187)
  t807 = extract<55:48>(v15187)
  t808 = extract<47:40>(v15187)
  t809 = extract<39:32>(v15187)
  t810 = extract<31:24>(v15187)
  t811 = extract<23:16>(v15187)
  t812 = extract<15:8>(v15187)
  t813 = extract<63:56>(v15200)
  t814 = extract<55:48>(v15200)
  t815 = extract<47:40>(v15200)
  t816 = extract<39:32>(v15200)
  t817 = extract<31:24>(v15200)
  t818 = extract<23:16>(v15200)
  t819 = extract<15:8>(v15200)
  t820 = extract<63:56>(v15213)
  t821 = extract<55:48>(v15213)
  t822 = extract<47:40>(v15213)
  t823 = extract<39:32>(v15213)
  t824 = extract<31:24>(v15213)
  t825 = extract<23:16>(v15213)
  t826 = extract<15:8>(v15213)
  t827 = extract<63:56>(v15226)
  t828 = extract<55:48>(v15226)
  t829 = extract<47:40>(v15226)
  t830 = extract<39:32>(v15226)
  t831 = extract<31:24>(v15226)
  t832 = extract<23:16>(v15226)
  t833 = extract<15:8>(v15226)
  t834 = extract<63:56>(v15239)
  t835 = extract<55:48>(v15239)
  t836 = extract<47:40>(v15239)
  t837 = extract<39:32>(v15239)
  t838 = extract<31:24>(v15239)
  t839 = extract<23:16>(v15239)
  t840 = extract<15:8>(v15239)
  t841 = extract<63:56>(v15053)
  t842 = extract<55:48>(v15053)
  t843 = extract<47:40>(v15053)
  t844 = extract<39:32>(v15053)
  t845 = extract<31:24>(v15053)
  t846 = extract<23:16>(v15053)
  t847 = extract<15:8>(v15053)
  t848 = extract<63:56>(v15161)
  t849 = extract<55:48>(v15161)
  t850 = extract<47:40>(v15161)
  t851 = extract<39:32>(v15161)
  t852 = extract<31:24>(v15161)
  t853 = extract<23:16>(v15161)
  t854 = extract<15:8>(v15161)
  t855 = (extract<31:0>(v15276) & extract<31:0>(v15274))
  t856 = extract<63:56>(v15404)
  t857 = extract<55:48>(v15404)
  t858 = extract<47:40>(v15404)
  t859 = extract<39:32>(v15404)
  t860 = extract<31:24>(v15404)
  t861 = extract<23:16>(v15404)
  t862 = extract<15:8>(v15404)
  t863 = extract<63:56>(v15752)
  t864 = extract<55:48>(v15752)
  t865 = extract<47:40>(v15752)
  t866 = extract<39:32>(v15752)
  t867 = extract<31:24>(v15752)
  t868 = extract<23:16>(v15752)
  t869 = extract<15:8>(v15752)
  t870 = extract<63:56>(v15891)
  t871 = extract<55:48>(v15891)
  t872 = extract<47:40>(v15891)
  t873 = extract<39:32>(v15891)
  t874 = extract<31:24>(v15891)
  t875 = extract<23:16>(v15891)
  t876 = extract<15:8>(v15891)
  t877 = extract<63:56>(v16351)
  t878 = extract<55:48>(v16351)
  t879 = extract<47:40>(v16351)
  t880 = extract<39:32>(v16351)
  t881 = extract<31:24>(v16351)
  t882 = extract<23:16>(v16351)
  t883 = extract<15:8>(v16351)
  t884 = extract<63:56>(v16359)
  t885 = extract<55:48>(v16359)
  t886 = extract<47:40>(v16359)
  t887 = extract<39:32>(v16359)
  t888 = extract<31:24>(v16359)
  t889 = extract<23:16>(v16359)
  t890 = extract<15:8>(v16359)
  t891 = extract<63:56>(v16391)
  t892 = extract<55:48>(v16391)
  t893 = extract<47:40>(v16391)
  t894 = extract<39:32>(v16391)
  t895 = extract<31:24>(v16391)
  t896 = extract<23:16>(v16391)
  t897 = extract<15:8>(v16391)
  t898 = extract<63:56>(v16389)
  t899 = extract<55:48>(v16389)
  t900 = extract<47:40>(v16389)
  t901 = extract<39:32>(v16389)
  t902 = extract<31:24>(v16389)
  t903 = extract<23:16>(v16389)
  t904 = extract<15:8>(v16389)
  t905 = extract<7:0>(v16537)
  t906 = (0x2 * extract<7:0>(v16537))
  t907 = (0x3 * extract<7:0>(v16537))
  t908 = (0x4 * extract<7:0>(v16537))
  t909 = (0x5 * extract<7:0>(v16537))
  t910 = (0x6 * extract<7:0>(v16537))
  t911 = (0x7 * extract<7:0>(v16537))
  t912 = (0x8 * extract<7:0>(v16537))
  t913 = (0x9 * extract<7:0>(v16537))
  t914 = (0xa * extract<7:0>(v16537))
  t915 = (0xb * extract<7:0>(v16537))
  t916 = (0xc * extract<7:0>(v16537))
  t917 = (0xd * extract<7:0>(v16537))
  t918 = (0xe * extract<7:0>(v16537))
  t919 = (0xf * extract<7:0>(v16537))
  t920 = (0x10 * extract<7:0>(v16537))
  t921 = (0x11 * extract<7:0>(v16537))
  t922 = (0x12 * extract<7:0>(v16537))
  t923 = (0x13 * extract<7:0>(v16537))
  t924 = (0x14 * extract<7:0>(v16537))
  t925 = (0x15 * extract<7:0>(v16537))
  t926 = (0x16 * extract<7:0>(v16537))
  t927 = (0x17 * extract<7:0>(v16537))
  t928 = (0x18 * extract<7:0>(v16537))
  t929 = (0x19 * extract<7:0>(v16537))
  t930 = (0x1a * extract<7:0>(v16537))
  t931 = (0x1b * extract<7:0>(v16537))
  t932 = (0x1c * extract<7:0>(v16537))
  t933 = (0x1d * extract<7:0>(v16537))
  t934 = (0x1e * extract<7:0>(v16537))
  t935 = (0x1f * extract<7:0>(v16537))
  t936 = (0x20 * extract<7:0>(v16537))
  t937 = (0x21 * extract<7:0>(v16537))
  t938 = (0x22 * extract<7:0>(v16537))
  t939 = (0x23 * extract<7:0>(v16537))
  t940 = (0x24 * extract<7:0>(v16537))
  t941 = (0x25 * extract<7:0>(v16537))
  t942 = (0x26 * extract<7:0>(v16537))
  t943 = (0x27 * extract<7:0>(v16537))
  t944 = (0x28 * extract<7:0>(v16537))
  t945 = (0x29 * extract<7:0>(v16537))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141fbcddf: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1423af2eb: mov rbp, rsp
    rbp = v2809;

    // 0x1423af2f5: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1423af301: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x1423af309: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1423af311: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v2770;

    // 0x1423af330: imul rax, rsi
    rax = t1;

    // 0x1423af34d: mov r8, rdx
    r8 = v2893;

    // 0x1423af389: mov rcx, rdx
    rcx = v2962;

    // 0x1423af38c: or rcx, r8
    rcx = v2895;

    // 0x1423af399: imul rdx, rsi
    rdx = t2;

    // 0x1423af3a0: add rdx, rbp
    rdx = t3;

    // 0x1423af3a3: add rdx, -0x150
    rdx = t4;

    // 0x1423af3aa: sub rdx, r9
    rdx = t5;

    // 0x1423af3b7: add rsi, rdx
    rsi = t6;

    // 0x1423af3ba: imul rsi, rcx
    rsi = v3024;

    // 0x1423af3be: add r9, rax
    r9 = t7;

    // 0x1423af3c1: add r9, rsi
    r9 = t8;

    // 0x1423af3ce: mov rdx, r10
    rdx = v2844;

    // 0x1423af3d1: mov ebx, edx
    rbx = t9;

    // 0x1423af3d3: and ebx, r11d
    rbx = t10;

    // 0x1423af3d6: lea r9d, [rax + r10]
    r9 = t11;

    // 0x1423af3da: and r9d, r11d
    r9 = t12;

    // 0x1423af3dd: mov r8, r10
    r8 = v2844;

    // 0x1423af3e7: shr r8, 0x1c
    r8 = t13;

    // 0x1423af3eb: mov esi, r8d
    rsi = t14;

    // 0x1423af3ee: and esi, r11d
    rsi = t15;

    // 0x1423af3f1: mov rdi, rax
    rdi = v2861;

    // 0x1423af3f4: shr rdi, 0x1c
    rdi = t16;

    // 0x1423af3fd: seta dl
    rdx = t17;

    // 0x1423af400: add edi, edx
    rdi = t18;

    // 0x1423af402: add r8d, edi
    r8 = t19;

    // 0x1423af405: mov ebx, r8d
    rbx = t19;

    // 0x1423af408: shl r8, 0x1c
    r8 = t20;

    // 0x1423af40c: or r9, r8
    r9 = t21;

    // 0x1423af40f: mov r8, r10
    r8 = v2844;

    // 0x1423af412: shr r8, 0x38
    r8 = t22;

    // 0x1423af416: shr rax, 0x38
    rax = t23;

    // 0x1423af41a: add al, r8b
    rax = t24;

    // 0x1423af41d: and ebx, r11d
    rbx = t25;

    // 0x1423af422: seta bl
    rbx = t26;

    // 0x1423af42b: sete sil
    rsi = t27;

    // 0x1423af42f: and dl, sil
    rdx = t28;

    // 0x1423af432: or dl, bl
    rdx = t29;

    // 0x1423af434: add dl, al
    rdx = t30;

    // 0x1423af436: movzx eax, dl
    rax = t31;

    // 0x1423af439: shl rax, 0x38
    rax = t32;

    // 0x1423af447: and r9, rdx
    r9 = t33;

    // 0x1423af44a: or r9, rax
    r9 = t34;

    // 0x1423af45b: sub rdx, r9
    rdx = t35;

    // 0x1423af45e: imul rdx, rcx
    rdx = v3293;

    // 0x1423af489: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1423af4b6: mov r8, rcx
    r8 = v3376;

    // 0x1423af620: mov rax, qword ptr [rbp - 0x30]
    rax = v3823;

    // 0x1423af7bd: mov r14, r9
    r14 = v4620;

    // 0x1423af836: mov rax, qword ptr [rbp - 0x180]
    rax = v2673;

    // 0x1423af83d: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1423af847: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x1423af852: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x1423af85d: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x1423af868: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x1423af876: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x1423af884: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x1423af892: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x1423af8ab: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x1423af8b9: mov rcx, qword ptr [rax + 0x198]
    rcx = v2729;

    // 0x1423af8c7: mov rcx, qword ptr [rax + 0x1a0]
    rcx = v2742;

    // 0x1423af8e9: mov rax, qword ptr [rbp - 0x50]
    rax = v3044;

    // 0x1423af8ed: mov al, byte ptr [rcx + rax]
    rax = t36;

    // 0x1423af8f4: lea edx, [rdi + rax]
    rdx = t37;

    // 0x1423af8f7: mov ebx, edx
    rbx = t37;

    // 0x1423af8fc: sub dl, sil
    rdx = t38;

    // 0x1423af905: and bl, 0x1f
    rbx = t39;

    // 0x1423af908: shr al, 5
    rax = t36;

    // 0x1423af915: adc dil, al
    rdi = t40;

    // 0x1423af918: and dl, 0x1f
    rdx = t41;

    // 0x1423af91d: sbb dil, cl
    rdi = t40;

    // 0x1423af920: shl dil, 5
    rdi = t42;

    // 0x1423af924: or dil, dl
    rdi = t43;

    // 0x1423af92e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2831;

    // 0x1423af946: mov r13, qword ptr [rbp - 0x10]
    r13 = v2848;

    // 0x1423af950: mov rdi, rdx
    rdi = v5171;

    // 0x1423af964: imul rdx, qword ptr [rbp - 0x48]
    rdx = v5213;

    // 0x1423af969: mov rsi, rdx
    rsi = v5221;

    // 0x1423af996: mov r12, rdx
    r12 = v5269;

    // 0x1423af9bd: mov r15, rcx
    r15 = v5311;

    // 0x1423af9c5: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3361;

    // 0x1423af9cc: mov rcx, r8
    rcx = v5323;

    // 0x1423af9d2: mov r10, r8
    r10 = v5323;

    // 0x1423af9ea: mov rcx, rsi
    rcx = v5354;

    // 0x1423af9f8: mov rdx, rax
    rdx = v5367;

    // 0x1423af9ff: add rdx, r14
    rdx = v5350;

    // 0x1423afa02: mov r9, rdx
    r9 = v5380;

    // 0x1423afa05: add rdx, rcx
    rdx = v5360;

    // 0x1423afa12: mov r11, rdx
    r11 = v5390;

    // 0x1423afa18: add r11, r11
    r11 = v5402;

    // 0x1423afa1b: add rcx, rdx
    rcx = v5398;

    // 0x1423afa1e: mov rdi, rcx
    rdi = v5417;

    // 0x1423afa21: sub rcx, r11
    rcx = v5417;

    // 0x1423afa6b: mov r10, rdx
    r10 = v5390;

    // 0x1423afa74: mov rax, r11
    rax = v5512;

    // 0x1423afaa5: mov rsi, rcx
    rsi = v5427;

    // 0x1423afacf: mov rdi, rax
    rdi = v5684;

    // 0x1423afadd: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4958;

    // 0x1423afae1: sub rdx, rdi
    rdx = t44;

    // 0x1423afb0d: mov rdi, r10
    rdi = v5778;

    // 0x1423afb17: mov rcx, rdi
    rcx = v5796;

    // 0x1423afb1e: mov rsi, rdi
    rsi = v5796;

    // 0x1423afb39: mov r8, r10
    r8 = v5778;

    // 0x1423afb43: mov rcx, r8
    rcx = v5847;

    // 0x1423afb4a: mov rax, r8
    rax = v5847;

    // 0x1423afb68: mov r8, r10
    r8 = v5778;

    // 0x1423afb72: mov rcx, r8
    rcx = v5905;

    // 0x1423afb79: mov r9, r8
    r9 = v5905;

    // 0x1423afbc1: mov rcx, r10
    rcx = v5995;

    // 0x1423afbc8: mov r8, r10
    r8 = v5995;

    // 0x1423afc00: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3361;

    // 0x1423afc07: mov rdx, r9
    rdx = v6080;

    // 0x1423afc0d: mov rax, r9
    rax = v6080;

    // 0x1423afc1e: mov r8, rdi
    r8 = v6107;

    // 0x1423afc2c: add r8, r13
    r8 = v6120;

    // 0x1423afc36: mov r10, rcx
    r10 = v6132;

    // 0x1423afc3d: add r10, r8
    r10 = v6124;

    // 0x1423afcb4: mov rdx, rsi
    rdx = v6162;

    // 0x1423afd00: mov rbx, r14
    rbx = v6457;

    // 0x1423afd47: mov rax, r12
    rax = v6593;

    // 0x1423afd80: mov r13, r10
    r13 = v6613;

    // 0x1423afd87: sub r13, qword ptr [rbp - 0x30]
    r13 = v6652;

    // 0x1423afd8b: mov r9, qword ptr [rbp - 0x40]
    r9 = v4958;

    // 0x1423afd8f: sub r9, r10
    r9 = t45;

    // 0x1423afd92: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4932;

    // 0x1423afda8: mov r8, rax
    r8 = v6680;

    // 0x1423afe14: mov rsi, r15
    rsi = v6880;

    // 0x1423afe1e: mov rcx, rsi
    rcx = v6898;

    // 0x1423afe25: mov rdx, rsi
    rdx = v6898;

    // 0x1423afe40: mov rdi, r15
    rdi = v6880;

    // 0x1423afe4a: mov rcx, rdi
    rcx = v6949;

    // 0x1423afe51: mov rax, rdi
    rax = v6949;

    // 0x1423afe6f: mov rdi, r15
    rdi = v6880;

    // 0x1423afe79: mov rcx, rdi
    rcx = v7007;

    // 0x1423afe80: mov r8, rdi
    r8 = v7007;

    // 0x1423afec7: mov rcx, r15
    rcx = v7097;

    // 0x1423afece: mov rdi, r15
    rdi = v7097;

    // 0x1423afeef: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5701;

    // 0x1423afef3: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6063;

    // 0x1423afef7: lea rcx, [rdx + rcx]
    rcx = v7154;

    // 0x1423aff10: mov r11, rcx
    r11 = v7182;

    // 0x1423aff1a: mov rsi, r10
    rsi = v6678;

    // 0x1423aff1d: mov rax, r10
    rax = v6678;

    // 0x1423aff34: mov r8, qword ptr [rbp - 0x10]
    r8 = v2848;

    // 0x1423aff4b: mov r15, qword ptr [rbp - 0x48]
    r15 = v2893;

    // 0x1423aff4f: imul r9, r15
    r9 = v7234;

    // 0x1423affa0: imul rdi, r15
    rdi = v7302;

    // 0x1423affb4: mov r14, rax
    r14 = v7341;

    // 0x1423affc4: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5171;

    // 0x1423affe8: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5221;

    // 0x1423b0007: imul rcx, r15
    rcx = v7372;

    // 0x1423b0025: mov rbx, rcx
    rbx = v7489;

    // 0x1423b0062: mov r8, rcx
    r8 = v7545;

    // 0x1423b006f: mov r15, qword ptr [rbp - 0x98]
    r15 = v2844;

    // 0x1423b0076: mov rdi, r15
    rdi = v7557;

    // 0x1423b0079: xor rdi, rsi
    rdi = t46;

    // 0x1423b007c: imul rdi, rsi
    rdi = t47;

    // 0x1423b0080: mov rcx, rdi
    rcx = v7568;

    // 0x1423b0083: shr rcx, 0x3c
    rcx = t48;

    // 0x1423b0087: mov rax, rdi
    rax = v7568;

    // 0x1423b008a: shr rax, 0x20
    rax = t49;

    // 0x1423b008e: shr rax, cl
    rax = t50;

    // 0x1423b0091: mov r12, qword ptr [rbp - 0x78]
    r12 = v5269;

    // 0x1423b0099: add r8, rdx
    r8 = v7553;

    // 0x1423b00a3: xor rax, rdi
    rax = t51;

    // 0x1423b00a6: imul rax, rsi
    rax = t52;

    // 0x1423b00b4: mov rdi, r15
    rdi = v7557;

    // 0x1423b00b7: xor rdi, rdx
    rdi = t53;

    // 0x1423b00ba: imul rdi, rdx
    rdi = t54;

    // 0x1423b00be: mov rcx, rdi
    rcx = v7644;

    // 0x1423b00c1: shr rcx, 0x3c
    rcx = t55;

    // 0x1423b00c5: mov rsi, rdi
    rsi = v7644;

    // 0x1423b00c8: shr rsi, 0x20
    rsi = t56;

    // 0x1423b00cc: shr rsi, cl
    rsi = t57;

    // 0x1423b00cf: xor rsi, rdi
    rsi = t58;

    // 0x1423b00d2: imul rsi, rdx
    rsi = t59;

    // 0x1423b00d6: xor rsi, rax
    rsi = t60;

    // 0x1423b00e3: mov r8, r15
    r8 = v7557;

    // 0x1423b00e6: xor r8, rdi
    r8 = t61;

    // 0x1423b00e9: imul r8, rdi
    r8 = t62;

    // 0x1423b00ed: mov rcx, r8
    rcx = v7702;

    // 0x1423b00f0: shr rcx, 0x3c
    rcx = t63;

    // 0x1423b00f4: mov rdx, r8
    rdx = v7702;

    // 0x1423b00f7: shr rdx, 0x20
    rdx = t64;

    // 0x1423b00fb: shr rdx, cl
    rdx = t65;

    // 0x1423b0108: xor r9, rsi
    r9 = t66;

    // 0x1423b010b: xor rdx, r8
    rdx = t67;

    // 0x1423b010e: imul rdx, rdi
    rdx = t68;

    // 0x1423b0112: xor rdx, rax
    rdx = t69;

    // 0x1423b011f: mov r8, r15
    r8 = v7557;

    // 0x1423b0122: xor r8, rsi
    r8 = t70;

    // 0x1423b0125: imul r8, rsi
    r8 = t71;

    // 0x1423b0129: mov rcx, r8
    rcx = v7769;

    // 0x1423b012c: shr rcx, 0x3c
    rcx = t72;

    // 0x1423b0130: mov rdi, r8
    rdi = v7769;

    // 0x1423b0133: shr rdi, 0x20
    rdi = t73;

    // 0x1423b0137: shr rdi, cl
    rdi = t74;

    // 0x1423b0144: xor rcx, rdx
    rcx = t75;

    // 0x1423b0147: or rcx, r9
    rcx = t76;

    // 0x1423b014a: xor rdi, r8
    rdi = t77;

    // 0x1423b014d: imul rdi, rsi
    rdi = t78;

    // 0x1423b0151: xor rdi, rax
    rdi = t79;

    // 0x1423b015e: xor rax, rdi
    rax = t80;

    // 0x1423b0161: add r13, r11
    r13 = v6660;

    // 0x1423b0168: add r13, qword ptr [rbp - 0x178]
    r13 = v7158;

    // 0x1423b0190: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5023;

    // 0x1423b019e: mov rbx, rdx
    rbx = v7917;

    // 0x1423b01a8: or rax, rcx
    rax = t81;

    // 0x1423b01ab: setne r10b
    r10 = t82;

    // 0x1423b01da: add r14, rax
    r14 = v7955;

    // 0x1423b01e7: mov rdi, r14
    rdi = v7976;

    // 0x1423b01ea: xor rdi, rsi
    rdi = v7984;

    // 0x1423b01f1: mov rcx, rdi
    rcx = v7995;

    // 0x1423b01f8: mov rdx, rdi
    rdx = v7995;

    // 0x1423b020c: mov r11, r14
    r11 = v7976;

    // 0x1423b020f: xor r11, r8
    r11 = v8024;

    // 0x1423b0216: mov rcx, r11
    rcx = v8035;

    // 0x1423b021d: mov r9, r11
    r9 = v8035;

    // 0x1423b0235: and r10d, ebx
    r10 = t83;

    // 0x1423b0249: mov rax, r10
    rax = v8087;

    // 0x1423b024c: imul rax, rcx
    rax = t84;

    // 0x1423b0254: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2848;

    // 0x1423b0277: imul r12, r10
    r12 = t85;

    // 0x1423b0285: add rax, r12
    rax = t86;

    // 0x1423b0288: imul rax, rdi
    rax = v8158;

    // 0x1423b02bd: mov rsi, r14
    rsi = v7976;

    // 0x1423b02c0: xor rsi, rdx
    rsi = v8222;

    // 0x1423b02c7: mov rcx, rsi
    rcx = v8233;

    // 0x1423b02ce: mov r8, rsi
    r8 = v8233;

    // 0x1423b0309: mov r8, r14
    r8 = v7976;

    // 0x1423b0313: xor r8, rsi
    r8 = v8314;

    // 0x1423b031a: mov rcx, r8
    rcx = v8336;

    // 0x1423b0321: mov r11, r8
    r11 = v8336;

    // 0x1423b0361: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4919;

    // 0x1423b0368: mov r11, r10
    r11 = v8435;

    // 0x1423b036b: xor r11, rsi
    r11 = t87;

    // 0x1423b036e: imul r11, rsi
    r11 = t88;

    // 0x1423b0372: mov rcx, r11
    rcx = v8446;

    // 0x1423b0375: shr rcx, 0x3c
    rcx = t89;

    // 0x1423b0379: mov r8, r11
    r8 = v8446;

    // 0x1423b037c: shr r8, 0x20
    r8 = t90;

    // 0x1423b0380: shr r8, cl
    r8 = t91;

    // 0x1423b0383: mov rax, qword ptr [rbp - 0xa8]
    rax = v3273;

    // 0x1423b038a: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3301;

    // 0x1423b0391: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5149;

    // 0x1423b039b: xor r8, r11
    r8 = t92;

    // 0x1423b039e: imul r8, rsi
    r8 = t93;

    // 0x1423b03ac: mov rsi, r10
    rsi = v8435;

    // 0x1423b03af: xor rsi, r11
    rsi = t94;

    // 0x1423b03b2: imul rsi, r11
    rsi = t95;

    // 0x1423b03b6: mov rcx, rsi
    rcx = v8507;

    // 0x1423b03b9: shr rcx, 0x3c
    rcx = t96;

    // 0x1423b03bd: mov rdx, rsi
    rdx = v8507;

    // 0x1423b03c0: shr rdx, 0x20
    rdx = t97;

    // 0x1423b03c4: shr rdx, cl
    rdx = t98;

    // 0x1423b03c7: xor rdx, rsi
    rdx = t99;

    // 0x1423b03ca: imul rdx, r11
    rdx = t100;

    // 0x1423b03ce: xor r8, rdx
    r8 = t101;

    // 0x1423b03db: mov rax, r10
    rax = v8435;

    // 0x1423b03de: xor rax, rsi
    rax = t102;

    // 0x1423b03e1: imul rax, rsi
    rax = t103;

    // 0x1423b03e5: mov rcx, rax
    rcx = v8565;

    // 0x1423b03e8: shr rcx, 0x3c
    rcx = t104;

    // 0x1423b03ec: mov r11, rax
    r11 = v8565;

    // 0x1423b03ef: shr r11, 0x20
    r11 = t105;

    // 0x1423b03f3: shr r11, cl
    r11 = t106;

    // 0x1423b0400: xor rcx, r8
    rcx = t107;

    // 0x1423b0403: mov rdi, rcx
    rdi = v8596;

    // 0x1423b040d: xor r11, rax
    r11 = t108;

    // 0x1423b0410: imul r11, rsi
    r11 = t109;

    // 0x1423b0414: xor r11, rdx
    r11 = t110;

    // 0x1423b0423: xor r8, r11
    r8 = t111;

    // 0x1423b0426: sete al
    rax = t112;

    // 0x1423b043a: mov rsi, r10
    rsi = v8435;

    // 0x1423b043d: xor rsi, rax
    rsi = t113;

    // 0x1423b0440: imul rsi, rax
    rsi = t114;

    // 0x1423b0444: mov rcx, rsi
    rcx = v8674;

    // 0x1423b0447: shr rcx, 0x3c
    rcx = t115;

    // 0x1423b044b: mov r11, rsi
    r11 = v8674;

    // 0x1423b044e: shr r11, 0x20
    r11 = t116;

    // 0x1423b0452: shr r11, cl
    r11 = t117;

    // 0x1423b0455: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3044;

    // 0x1423b0463: movzx ecx, byte ptr [r15 + rcx]
    rcx = t118;

    // 0x1423b046f: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5488;

    // 0x1423b0476: mov r15, qword ptr [rbp - 0x40]
    r15 = v7399;

    // 0x1423b047e: xor r11, rsi
    r11 = t119;

    // 0x1423b0481: imul r11, rax
    r11 = t120;

    // 0x1423b0485: xor r11, rdx
    r11 = t121;

    // 0x1423b0492: xor rax, r11
    rax = t122;

    // 0x1423b049c: or r8, rdi
    r8 = t123;

    // 0x1423b049f: or r8, rax
    r8 = t124;

    // 0x1423b04a2: setne al
    rax = t125;

    // 0x1423b04a5: and bl, al
    rbx = t126;

    // 0x1423b04b3: mov rbx, qword ptr [rbp - 0x28]
    rbx = v8420;

    // 0x1423b04c7: xor r14, rdx
    r14 = v8834;

    // 0x1423b04ce: mov rcx, r14
    rcx = v8843;

    // 0x1423b04d5: mov rsi, r14
    rsi = v8843;

    // 0x1423b04e2: mov rdi, rsi
    rdi = v8872;

    // 0x1423b04ef: mov rsi, r10
    rsi = v8435;

    // 0x1423b04f2: xor rsi, rax
    rsi = t127;

    // 0x1423b04f5: imul rsi, rax
    rsi = t128;

    // 0x1423b04f9: mov rcx, rsi
    rcx = v8892;

    // 0x1423b04fc: shr rcx, 0x3c
    rcx = t129;

    // 0x1423b0500: mov r8, rsi
    r8 = v8892;

    // 0x1423b0503: shr r8, 0x20
    r8 = t130;

    // 0x1423b0507: shr r8, cl
    r8 = t131;

    // 0x1423b0511: mov r11, rdi
    r11 = v8925;

    // 0x1423b051b: xor r8, rsi
    r8 = t132;

    // 0x1423b051e: imul r8, rax
    r8 = t133;

    // 0x1423b052c: mov rsi, r10
    rsi = v8435;

    // 0x1423b052f: xor rsi, rdx
    rsi = t134;

    // 0x1423b0532: imul rsi, rdx
    rsi = t135;

    // 0x1423b0536: mov rcx, rsi
    rcx = v8967;

    // 0x1423b0539: shr rcx, 0x3c
    rcx = t136;

    // 0x1423b053d: mov rax, rsi
    rax = v8967;

    // 0x1423b0540: shr rax, 0x20
    rax = t137;

    // 0x1423b0544: shr rax, cl
    rax = t138;

    // 0x1423b0547: xor rax, rsi
    rax = t139;

    // 0x1423b054a: imul rax, rdx
    rax = t140;

    // 0x1423b054e: xor rax, r8
    rax = t141;

    // 0x1423b055b: mov rsi, r10
    rsi = v8435;

    // 0x1423b055e: xor rsi, rdx
    rsi = t142;

    // 0x1423b0561: imul rsi, rdx
    rsi = t143;

    // 0x1423b0565: mov rcx, rsi
    rcx = v9025;

    // 0x1423b0568: shr rcx, 0x3c
    rcx = t144;

    // 0x1423b056c: mov r9, rsi
    r9 = v9025;

    // 0x1423b056f: shr r9, 0x20
    r9 = t145;

    // 0x1423b0573: shr r9, cl
    r9 = t146;

    // 0x1423b0580: xor rcx, rax
    rcx = t147;

    // 0x1423b0583: xor r9, rsi
    r9 = t148;

    // 0x1423b0586: imul r9, rdx
    r9 = t149;

    // 0x1423b058a: xor r9, r8
    r9 = t150;

    // 0x1423b0597: xor rax, r9
    rax = t151;

    // 0x1423b059a: or rax, rcx
    rax = t152;

    // 0x1423b05a7: mov rsi, r10
    rsi = v8435;

    // 0x1423b05aa: xor rsi, rdx
    rsi = t153;

    // 0x1423b05ad: imul rsi, rdx
    rsi = t154;

    // 0x1423b05b1: mov rcx, rsi
    rcx = v9108;

    // 0x1423b05b4: shr rcx, 0x3c
    rcx = t155;

    // 0x1423b05b8: mov r9, rsi
    r9 = v9108;

    // 0x1423b05bb: shr r9, 0x20
    r9 = t156;

    // 0x1423b05bf: shr r9, cl
    r9 = t157;

    // 0x1423b05c2: xor r9, rsi
    r9 = t158;

    // 0x1423b05c5: imul r9, rdx
    r9 = t159;

    // 0x1423b05c9: xor r9, r8
    r9 = t160;

    // 0x1423b05d6: xor rcx, r9
    rcx = t161;

    // 0x1423b05d9: sub r12, qword ptr [rbp - 0x18]
    r12 = t162;

    // 0x1423b05ea: add rdi, r12
    rdi = t163;

    // 0x1423b05f1: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2893;

    // 0x1423b05f7: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2848;

    // 0x1423b05fd: sub r12, rdi
    r12 = v9164;

    // 0x1423b060a: add r15, r12
    r15 = t164;

    // 0x1423b0614: imul r15, rdx
    r15 = v9217;

    // 0x1423b0618: or rcx, rax
    rcx = t165;

    // 0x1423b0620: sete al
    rax = t166;

    // 0x1423b0623: and eax, esi
    rax = t167;

    // 0x1423b0625: mov r9, rax
    r9 = v9254;

    // 0x1423b0636: mov rdx, r10
    rdx = v8435;

    // 0x1423b0639: xor rdx, rax
    rdx = t168;

    // 0x1423b063c: imul rdx, rax
    rdx = t169;

    // 0x1423b0640: mov rcx, rdx
    rcx = v9285;

    // 0x1423b0643: shr rcx, 0x3c
    rcx = t170;

    // 0x1423b0647: mov rsi, rdx
    rsi = v9285;

    // 0x1423b064a: shr rsi, 0x20
    rsi = t171;

    // 0x1423b064e: shr rsi, cl
    rsi = t172;

    // 0x1423b0651: xor rsi, rdx
    rsi = t173;

    // 0x1423b0654: imul rsi, rax
    rsi = t174;

    // 0x1423b0658: xor rsi, r8
    rsi = t175;

    // 0x1423b0662: lea r13, [r12 + rsi]
    r13 = t176;

    // 0x1423b0666: sub r13, r15
    r13 = t177;

    // 0x1423b0673: add r13, rax
    r13 = t178;

    // 0x1423b0676: imul r13, r9
    r13 = t179;

    // 0x1423b067a: lea rcx, [r15 + r13]
    rcx = t180;

    // 0x1423b0685: mov rax, r12
    rax = v9207;

    // 0x1423b0688: sub rax, rcx
    rax = t181;

    // 0x1423b0695: mov r9, r10
    r9 = v8435;

    // 0x1423b0698: xor r9, r8
    r9 = t182;

    // 0x1423b069b: imul r9, r8
    r9 = t183;

    // 0x1423b069f: mov rcx, r9
    rcx = v9401;

    // 0x1423b06a2: shr rcx, 0x3c
    rcx = t184;

    // 0x1423b06a6: mov r11, r9
    r11 = v9401;

    // 0x1423b06a9: shr r11, 0x20
    r11 = t185;

    // 0x1423b06ad: shr r11, cl
    r11 = t186;

    // 0x1423b06ba: add rsi, rax
    rsi = t187;

    // 0x1423b06bd: xor r11, r9
    r11 = t188;

    // 0x1423b06c0: imul r11, r8
    r11 = t189;

    // 0x1423b06ce: mov r9, r10
    r9 = v8435;

    // 0x1423b06d1: xor r9, r8
    r9 = t190;

    // 0x1423b06d4: imul r9, r8
    r9 = t191;

    // 0x1423b06d8: mov rcx, r9
    rcx = v9462;

    // 0x1423b06db: shr rcx, 0x3c
    rcx = t192;

    // 0x1423b06df: mov rdx, r9
    rdx = v9462;

    // 0x1423b06e2: shr rdx, 0x20
    rdx = t193;

    // 0x1423b06e6: shr rdx, cl
    rdx = t194;

    // 0x1423b06e9: xor rdx, r9
    rdx = t195;

    // 0x1423b06ec: imul rdx, r8
    rdx = t196;

    // 0x1423b06f0: xor r11, rdx
    r11 = t197;

    // 0x1423b06fd: xor r8, r11
    r8 = t198;

    // 0x1423b070a: mov r14, r10
    r14 = v8435;

    // 0x1423b070d: xor r14, r9
    r14 = t199;

    // 0x1423b0710: imul r14, r9
    r14 = t200;

    // 0x1423b0714: mov rcx, r14
    rcx = v9529;

    // 0x1423b0717: shr rcx, 0x3c
    rcx = t201;

    // 0x1423b071b: mov r11, r14
    r11 = v9529;

    // 0x1423b071e: shr r11, 0x20
    r11 = t202;

    // 0x1423b0722: shr r11, cl
    r11 = t203;

    // 0x1423b0725: xor r11, r14
    r11 = t204;

    // 0x1423b0728: imul r11, r9
    r11 = t205;

    // 0x1423b072c: xor r11, rdx
    r11 = t206;

    // 0x1423b0739: mov rax, r10
    rax = v8435;

    // 0x1423b073c: xor rax, r9
    rax = t207;

    // 0x1423b073f: imul rax, r9
    rax = t208;

    // 0x1423b0743: mov rcx, rax
    rcx = v9587;

    // 0x1423b0746: shr rcx, 0x3c
    rcx = t209;

    // 0x1423b074a: mov r14, rax
    r14 = v9587;

    // 0x1423b074d: shr r14, 0x20
    r14 = t210;

    // 0x1423b0751: shr r14, cl
    r14 = t211;

    // 0x1423b075e: xor rcx, r11
    rcx = t212;

    // 0x1423b0761: or rcx, r8
    rcx = t213;

    // 0x1423b0764: xor r14, rax
    r14 = t214;

    // 0x1423b0767: imul r14, r9
    r14 = t215;

    // 0x1423b076b: xor r14, rdx
    r14 = t216;

    // 0x1423b0778: xor rax, r14
    rax = t217;

    // 0x1423b077b: mov r9, qword ptr [rbp - 0x78]
    r9 = v5269;

    // 0x1423b0782: mov r14, rbx
    r14 = v9198;

    // 0x1423b0794: or rax, rcx
    rax = t218;

    // 0x1423b0797: mov rax, qword ptr [rbp - 0xd0]
    rax = v7418;

    // 0x1423b079e: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7861;

    // 0x1423b07ae: sete al
    rax = t219;

    // 0x1423b07b4: mov rbx, rax
    rbx = v9706;

    // 0x1423b07c5: xor r10, rax
    r10 = t220;

    // 0x1423b07c8: imul r10, rax
    r10 = t221;

    // 0x1423b07cc: mov rcx, r10
    rcx = v9735;

    // 0x1423b07cf: shr rcx, 0x3c
    rcx = t222;

    // 0x1423b07d3: mov r9, r10
    r9 = v9735;

    // 0x1423b07d6: shr r9, 0x20
    r9 = t223;

    // 0x1423b07da: shr r9, cl
    r9 = t224;

    // 0x1423b07dd: xor r9, r10
    r9 = t225;

    // 0x1423b07e0: imul r9, rax
    r9 = t226;

    // 0x1423b07e4: xor r9, rdx
    r9 = t227;

    // 0x1423b07e7: add r9, r12
    r9 = t228;

    // 0x1423b07ea: sub r9, r15
    r9 = t229;

    // 0x1423b07ed: sub r9, r13
    r9 = t230;

    // 0x1423b07f0: sub r9, rsi
    r9 = v9798;

    // 0x1423b07fd: add rax, r9
    rax = t231;

    // 0x1423b0800: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8109;

    // 0x1423b0804: add rcx, qword ptr [rbp - 0x198]
    rcx = t232;

    // 0x1423b080b: add rcx, qword ptr [rbp - 0x18]
    rcx = t233;

    // 0x1423b080f: add rcx, rdi
    rcx = v9834;

    // 0x1423b0812: add rcx, qword ptr [rbp - 0x88]
    rcx = t234;

    // 0x1423b0819: add rcx, rsi
    rcx = v9850;

    // 0x1423b082a: add rcx, rdx
    rcx = t235;

    // 0x1423b082d: add rcx, rax
    rcx = v9872;

    // 0x1423b083e: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4880;

    // 0x1423b0845: mov rcx, rdx
    rcx = v9901;

    // 0x1423b0848: imul rcx, r11
    rcx = t236;

    // 0x1423b084c: mov rax, qword ptr [rbp - 0x98]
    rax = v8087;

    // 0x1423b0853: or rax, qword ptr [rbp - 0x38]
    rax = t237;

    // 0x1423b0857: or rax, qword ptr [rbp - 0x28]
    rax = v9911;

    // 0x1423b085b: mov rsi, rax
    rsi = v9918;

    // 0x1423b085e: imul rsi, rdx
    rsi = t238;

    // 0x1423b0862: mov r10, rdx
    r10 = v9901;

    // 0x1423b0869: imul rdx, rsi
    rdx = t239;

    // 0x1423b0877: imul rsi, rbx
    rsi = t240;

    // 0x1423b087b: add rsi, rcx
    rsi = t241;

    // 0x1423b0887: mov rdi, r8
    rdi = v9700;

    // 0x1423b0891: imul r9, r10
    r9 = t242;

    // 0x1423b0895: add r9, rdx
    r9 = t243;

    // 0x1423b0898: lea r15, [r9 + rdi]
    r15 = v9985;

    // 0x1423b08a3: mov r13, r14
    r13 = v9663;

    // 0x1423b08ac: mov r11, r8
    r11 = v9700;

    // 0x1423b08b2: add rdi, r9
    rdi = v9985;

    // 0x1423b08b5: add r11, r9
    r11 = v9985;

    // 0x1423b08b8: imul r10, rbx
    r10 = t244;

    // 0x1423b08bc: mov r9, qword ptr [rbp - 0x50]
    r9 = v9225;

    // 0x1423b08c0: imul r15, r9
    r15 = v9993;

    // 0x1423b08c4: sub rdx, r15
    rdx = t245;

    // 0x1423b08c7: add rdx, r10
    rdx = t246;

    // 0x1423b08ca: sub rdi, r15
    rdi = t247;

    // 0x1423b08cd: sub r11, r15
    r11 = t248;

    // 0x1423b08d0: add r15, rsi
    r15 = t249;

    // 0x1423b08d3: mov r10, qword ptr [rbp - 0x40]
    r10 = v9254;

    // 0x1423b08d7: imul rdi, r10
    rdi = t250;

    // 0x1423b08db: sub r11, rdi
    r11 = t251;

    // 0x1423b08de: sub rdx, rdi
    rdx = t252;

    // 0x1423b08e1: add r15, rdi
    r15 = t253;

    // 0x1423b08e4: mov r14, qword ptr [rbp - 0x48]
    r14 = v9672;

    // 0x1423b08ec: sub rdx, r11
    rdx = v10107;

    // 0x1423b08ef: add r15, r11
    r15 = v10115;

    // 0x1423b08f2: mov r11, qword ptr [rbp - 0x78]
    r11 = v9706;

    // 0x1423b08fa: add r15, rdx
    r15 = v10137;

    // 0x1423b0911: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4893;

    // 0x1423b0918: sub rdi, rcx
    rdi = t254;

    // 0x1423b0925: add rdi, rdx
    rdi = t255;

    // 0x1423b0928: imul rax, rdi
    rax = t256;

    // 0x1423b092c: mov rsi, qword ptr [rbp - 0x190]
    rsi = v4984;

    // 0x1423b0933: sub rsi, rax
    rsi = t257;

    // 0x1423b0936: sub rsi, rcx
    rsi = t258;

    // 0x1423b0939: add rsi, rdx
    rsi = t259;

    // 0x1423b093c: mov rdx, r9
    rdx = v10047;

    // 0x1423b093f: or rdx, r14
    rdx = v10229;

    // 0x1423b0949: mov r9, r10
    r9 = v10093;

    // 0x1423b094c: or r9, rdx
    r9 = t260;

    // 0x1423b0956: imul rsi, r9
    rsi = t261;

    // 0x1423b095a: sub rdi, rsi
    rdi = t262;

    // 0x1423b095d: sub rdi, rax
    rdi = t263;

    // 0x1423b0960: add rax, rcx
    rax = t264;

    // 0x1423b0963: add rax, rsi
    rax = t265;

    // 0x1423b0970: add rcx, rax
    rcx = t266;

    // 0x1423b0977: add rcx, rdi
    rcx = v10307;

    // 0x1423b0984: mov r13, qword ptr [rbp - 0xf0]
    r13 = v4906;

    // 0x1423b098b: or ecx, r13d
    rcx = t267;

    // 0x1423b098e: lea eax, [r8 + r13]
    rax = t268;

    // 0x1423b0992: mov r9d, eax
    r9 = t268;

    // 0x1423b09a1: and r9d, ecx
    r9 = t269;

    // 0x1423b09ab: mov rdi, r13
    rdi = v10340;

    // 0x1423b09ae: shr rdi, 0x1e
    rdi = t270;

    // 0x1423b09b2: mov rsi, r8
    rsi = v9700;

    // 0x1423b09c0: lea r10d, [rsi + rdi]
    r10 = t271;

    // 0x1423b09c4: or esi, edi
    rsi = t272;

    // 0x1423b09cb: seta cl
    rcx = t273;

    // 0x1423b09d3: seta dl
    rdx = t274;

    // 0x1423b09d6: add r10d, ecx
    r10 = t275;

    // 0x1423b09d9: mov r12d, r10d
    r12 = t275;

    // 0x1423b09dc: and r12d, ebx
    r12 = t276;

    // 0x1423b09df: sub r10d, esi
    r10 = t277;

    // 0x1423b09e2: sub r10d, edx
    r10 = t278;

    // 0x1423b09e5: and ebx, r10d
    rbx = t279;

    // 0x1423b09e8: shl r10, 0x1e
    r10 = t280;

    // 0x1423b09ec: or rax, r10
    rax = v10515;

    // 0x1423b09ef: mov r14, r13
    r14 = v10340;

    // 0x1423b09f2: shr r14, 0x3c
    r14 = t281;

    // 0x1423b09f6: mov r11, r8
    r11 = v9700;

    // 0x1423b0a00: or r15b, r14b
    r15 = t282;

    // 0x1423b0a07: seta r9b
    r9 = t283;

    // 0x1423b0a0b: add edi, ecx
    rdi = t284;

    // 0x1423b0a13: sete dil
    rdi = t285;

    // 0x1423b0a17: and cl, dil
    rcx = t286;

    // 0x1423b0a1a: or cl, r9b
    rcx = t287;

    // 0x1423b0a20: seta bl
    rbx = t288;

    // 0x1423b0a23: add esi, edx
    rsi = t289;

    // 0x1423b0a25: neg esi
    rsi = t290;

    // 0x1423b0a2d: sete sil
    rsi = t291;

    // 0x1423b0a31: add r11b, r14b
    r11 = t282;

    // 0x1423b0a34: add r11b, cl
    r11 = t292;

    // 0x1423b0a37: and dl, sil
    rdx = t293;

    // 0x1423b0a3a: or dl, bl
    rdx = t294;

    // 0x1423b0a3c: add dl, r15b
    rdx = t295;

    // 0x1423b0a3f: sub r11b, dl
    r11 = t296;

    // 0x1423b0a4c: and rax, rcx
    rax = t297;

    // 0x1423b0a4f: movzx ecx, r11b
    rcx = t298;

    // 0x1423b0a53: shl rcx, 0x3c
    rcx = t299;

    // 0x1423b0a57: or rax, rcx
    rax = t300;

    // 0x1423b0a5a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2848;

    // 0x1423b0a6c: mov r14, qword ptr [rbp - 0x78]
    r14 = v9706;

    // 0x1423b0a70: or rcx, r14
    rcx = v10721;

    // 0x1423b0a73: mov rdx, r13
    rdx = v10340;

    // 0x1423b0a76: sub rdx, rax
    rdx = t301;

    // 0x1423b0a79: imul rdx, rcx
    rdx = v10739;

    // 0x1423b0a7d: mov rsi, rdx
    rsi = v10747;

    // 0x1423b0a80: mov rcx, r8
    rcx = v9700;

    // 0x1423b0a83: or rcx, r13
    rcx = v10340;

    // 0x1423b0a86: lea rdx, [r8 + r13]
    rdx = v10340;

    // 0x1423b0a8a: mov rdi, rdx
    rdi = v10762;

    // 0x1423b0a90: add rsi, rax
    rsi = t302;

    // 0x1423b0a9a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8816;

    // 0x1423b0a9e: mov r10, qword ptr [rbp - 0x100]
    r10 = v4945;

    // 0x1423b0ab7: add rcx, r10
    rcx = v10795;

    // 0x1423b0aba: mov r9, r13
    r9 = v10340;

    // 0x1423b0ac7: and r9, r11
    r9 = t303;

    // 0x1423b0aca: and rdi, r11
    rdi = t304;

    // 0x1423b0acd: shr r13, 0x24
    r13 = t305;

    // 0x1423b0ad8: or ebx, r13d
    rbx = t306;

    // 0x1423b0ade: adc r8d, r13d
    r8 = t307;

    // 0x1423b0ae7: sbb r8d, ebx
    r8 = t308;

    // 0x1423b0af8: mov rsi, rdi
    rsi = v10900;

    // 0x1423b0afb: sub rsi, r10
    rsi = t309;

    // 0x1423b0afe: shl r8, 0x24
    r8 = t310;

    // 0x1423b0b02: add r8, rdx
    r8 = v10914;

    // 0x1423b0b05: add r8, rsi
    r8 = t311;

    // 0x1423b0b08: imul r8, qword ptr [rbp - 0x50]
    r8 = v10929;

    // 0x1423b0b0d: add rcx, r8
    rcx = t312;

    // 0x1423b0b10: sub rdi, r8
    rdi = t313;

    // 0x1423b0b13: sub rsi, r8
    rsi = t314;

    // 0x1423b0b16: add rsi, rax
    rsi = t315;

    // 0x1423b0b19: mov rax, rdi
    rax = v10949;

    // 0x1423b0b1c: imul rax, qword ptr [rbp - 0x40]
    rax = t316;

    // 0x1423b0b21: add rcx, rax
    rcx = t317;

    // 0x1423b0b24: sub rsi, rax
    rsi = t318;

    // 0x1423b0b27: sub rdi, rax
    rdi = t319;

    // 0x1423b0b2f: add rcx, rsi
    rcx = v10979;

    // 0x1423b0b32: sub rdi, rsi
    rdi = v10995;

    // 0x1423b0b39: add rdi, rcx
    rdi = v11007;

    // 0x1423b0b43: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3361;

    // 0x1423b0b4a: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4997;

    // 0x1423b0b54: imul rdx, qword ptr [rbp - 0x80]
    rdx = v11050;

    // 0x1423b0b79: mov r8, rdx
    r8 = v11085;

    // 0x1423b0b83: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4836;

    // 0x1423b0b8c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v8709;

    // 0x1423b0b93: add esi, edx
    rsi = t320;

    // 0x1423b0b9b: and ecx, edx
    rcx = t321;

    // 0x1423b0b9d: add ecx, ecx
    rcx = t322;

    // 0x1423b0b9f: mov edx, ecx
    rdx = t322;

    // 0x1423b0ba1: mov ecx, esi
    rcx = t320;

    // 0x1423b0ba3: sub esi, edx
    rsi = t323;

    // 0x1423b0bc2: sub r8, r9
    r8 = v11093;

    // 0x1423b0bcc: and ecx, edx
    rcx = t324;

    // 0x1423b0bce: and esi, edx
    rsi = t325;

    // 0x1423b0bd0: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4620;

    // 0x1423b0bdf: adc edx, 0
    rdx = t326;

    // 0x1423b0be4: sbb edx, 0
    rdx = t327;

    // 0x1423b0be7: shl rdx, 0x1c
    rdx = t328;

    // 0x1423b0beb: or rsi, rdx
    rsi = t329;

    // 0x1423b0bf8: mov r12, qword ptr [rbp - 0x90]
    r12 = v3376;

    // 0x1423b0c0c: and rsi, rcx
    rsi = t330;

    // 0x1423b0c0f: or rsi, rax
    rsi = v11284;

    // 0x1423b0c1c: imul r10, rsi
    r10 = t331;

    // 0x1423b0c2a: mov r11, qword ptr [rbp - 0xc8]
    r11 = v7976;

    // 0x1423b0c31: mov rsi, r11
    rsi = v11306;

    // 0x1423b0c34: xor rsi, rdx
    rsi = v11304;

    // 0x1423b0c3b: mov rcx, rsi
    rcx = v11317;

    // 0x1423b0c42: mov rax, rsi
    rax = v11317;

    // 0x1423b0c59: xor r11, rsi
    r11 = v11353;

    // 0x1423b0c60: mov rcx, r11
    rcx = v11362;

    // 0x1423b0c67: mov rdi, r11
    rdi = v11362;

    // 0x1423b0cd0: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3413;

    // 0x1423b0ce2: mov rdi, rsi
    rdi = v11518;

    // 0x1423b0cea: add r10, r8
    r10 = v11300;

    // 0x1423b0ced: imul r10, qword ptr [rbp - 0x38]
    r10 = v11537;

    // 0x1423b0cf9: sub r8, r10
    r8 = t332;

    // 0x1423b0e5c: mov rax, qword ptr [rbp - 0x10]
    rax = v11676;

    // 0x1423b0f76: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v11463;

    // 0x1423b0fa3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11676;

    // 0x1423b104a: mov rax, qword ptr [rbp - 0x1a8]
    rax = v12334;

    // 0x1423b1080: mov r8, r9
    r8 = v12886;

    // 0x1423b1180: mov rax, qword ptr [rbp - 0x58]
    rax = v12886;

    // 0x1423b1257: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v11444;

    // 0x1423b1265: mov r10, rdx
    r10 = v13739;

    // 0x1423b12cc: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v11602;

    // 0x1423b13e3: mov rax, qword ptr [rbp - 0x10]
    rax = v13940;

    // 0x1423b1452: mov r8, rax
    r8 = v14521;

    // 0x1423b1460: mov rax, qword ptr [rbp - 0x1f8]
    rax = v7437;

    // 0x1423b1467: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v7876;

    // 0x1423b147d: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v8709;

    // 0x1423b1484: lea edi, [r8 + rdx]
    rdi = t333;

    // 0x1423b1488: add edi, ecx
    rdi = t334;

    // 0x1423b148a: and ebx, edx
    rbx = t335;

    // 0x1423b148c: mov r9, rdx
    r9 = v14596;

    // 0x1423b148f: add ebx, ebx
    rbx = t336;

    // 0x1423b1491: mov r8d, edi
    r8 = t334;

    // 0x1423b1494: sub edi, ebx
    rdi = t337;

    // 0x1423b149b: and r8d, edx
    r8 = t338;

    // 0x1423b149e: and edi, edx
    rdi = t339;

    // 0x1423b14ab: seta dl
    rdx = t340;

    // 0x1423b14ae: mov r9, qword ptr [rbp - 0x200]
    r9 = v7460;

    // 0x1423b14b5: mov r10, qword ptr [rbp - 0x1e8]
    r10 = v7603;

    // 0x1423b14bc: mov r11, qword ptr [rbp - 0x1c8]
    r11 = v7891;

    // 0x1423b14c7: add esi, edx
    rsi = t341;

    // 0x1423b14cc: mov r8d, esi
    r8 = t341;

    // 0x1423b14cf: sbb r8d, 0
    r8 = t342;

    // 0x1423b14d3: mov r9, r8
    r9 = v14726;

    // 0x1423b14d6: shl r9, 0x1c
    r9 = t343;

    // 0x1423b14da: or rdi, r9
    rdi = t344;

    // 0x1423b14df: sete bl
    rbx = t345;

    // 0x1423b14e2: and dl, bl
    rdx = t346;

    // 0x1423b14e7: sbb dl, 0
    rdx = t347;

    // 0x1423b14f4: and rdi, rsi
    rdi = t348;

    // 0x1423b14f7: movzx edx, dl
    rdx = t349;

    // 0x1423b14fa: shl rdx, 0x38
    rdx = t350;

    // 0x1423b14fe: or rdi, rdx
    rdi = t351;

    // 0x1423b150b: imul rdx, rdi
    rdx = t352;

    // 0x1423b150f: mov r10, qword ptr [rbp - 0x1d8]
    r10 = v7182;

    // 0x1423b1516: add r10, qword ptr [rbp - 0x210]
    r10 = v6613;

    // 0x1423b151d: mov r8, qword ptr [rbp - 0x110]
    r8 = v11560;

    // 0x1423b1524: add rdx, r8
    rdx = t353;

    // 0x1423b1527: mov r9, qword ptr [rbp - 0x178]
    r9 = v7158;

    // 0x1423b152e: lea rsi, [r8 + r9]
    rsi = t354;

    // 0x1423b1540: add r9, r8
    r9 = t355;

    // 0x1423b1543: add r10, r8
    r10 = t356;

    // 0x1423b1546: mov r15, qword ptr [rbp - 0x28]
    r15 = v8816;

    // 0x1423b154e: sub rsi, rdx
    rsi = v14837;

    // 0x1423b1551: sub r9, rdx
    r9 = v14845;

    // 0x1423b1554: sub r10, rdx
    r10 = v14853;

    // 0x1423b1557: add rdx, qword ptr [rbp - 0x148]
    rdx = v11545;

    // 0x1423b155e: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3361;

    // 0x1423b1565: sub r8, rdx
    r8 = t357;

    // 0x1423b1568: add r8, qword ptr [rbp - 0x108]
    r8 = v14901;

    // 0x1423b156f: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v11062;

    // 0x1423b157a: mov rdi, qword ptr [rbp - 0x118]
    rdi = v11159;

    // 0x1423b1581: sub r8, rdi
    r8 = v14909;

    // 0x1423b1584: add rbx, rdi
    rbx = v14923;

    // 0x1423b1587: add rbx, rdx
    rbx = v14891;

    // 0x1423b158a: imul rsi, qword ptr [rbp - 0x50]
    rsi = v14867;

    // 0x1423b158f: sub r9, rsi
    r9 = t358;

    // 0x1423b1592: sub r10, rsi
    r10 = t359;

    // 0x1423b1595: mov rdx, r8
    rdx = v14925;

    // 0x1423b1598: sub rdx, rsi
    rdx = t360;

    // 0x1423b159b: add rbx, rsi
    rbx = t361;

    // 0x1423b159e: mov r11, qword ptr [rbp - 0x40]
    r11 = v9254;

    // 0x1423b15a2: imul r9, r11
    r9 = t362;

    // 0x1423b15a6: mov rsi, r10
    rsi = v14961;

    // 0x1423b15a9: sub rsi, r9
    rsi = t363;

    // 0x1423b15ac: sub rdx, r9
    rdx = t364;

    // 0x1423b15af: add rbx, r9
    rbx = t365;

    // 0x1423b15b7: sub rdx, rsi
    rdx = v15003;

    // 0x1423b15ba: add rbx, rsi
    rbx = v15011;

    // 0x1423b15bd: mov r13, qword ptr [rbp - 0x78]
    r13 = v9706;

    // 0x1423b15c5: add rbx, rdx
    rbx = v15031;

    // 0x1423b15c8: mov r10, rbx
    r10 = v15045;

    // 0x1423b15d5: mov r14, qword ptr [rbp - 0x38]
    r14 = v8128;

    // 0x1423b15d9: imul rdx, r14
    rdx = v15055;

    // 0x1423b15dd: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3333;

    // 0x1423b15e4: add rdx, rsi
    rdx = v15059;

    // 0x1423b15ff: mov rbx, qword ptr [rbp - 0x120]
    rbx = v11415;

    // 0x1423b1621: imul rsi, r14
    rsi = v15096;

    // 0x1423b1625: add rdi, rsi
    rdi = v15098;

    // 0x1423b163c: add rdx, r9
    rdx = v15065;

    // 0x1423b163f: sub rsi, r9
    rsi = v15098;

    // 0x1423b1642: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v10251;

    // 0x1423b1649: or rdi, r13
    rdi = v15148;

    // 0x1423b164c: imul rsi, rdi
    rsi = t366;

    // 0x1423b1650: add rsi, rdx
    rsi = t367;

    // 0x1423b1655: mov rdi, qword ptr [rbp - 0x128]
    rdi = v8757;

    // 0x1423b165c: or rdi, qword ptr [rbp - 0x1b8]
    rdi = t368;

    // 0x1423b1663: mov r12, qword ptr [rbp - 0x180]
    r12 = v2673;

    // 0x1423b166a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v9880;

    // 0x1423b1672: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v10151;

    // 0x1423b167e: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v10319;

    // 0x1423b168a: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v10774;

    // 0x1423b1696: mov rdi, qword ptr [rbp - 0x100]
    rdi = v11027;

    // 0x1423b16b5: sete dl
    rdx = t369;

    // 0x1423b16b8: mov rsi, qword ptr [rbp - 0x138]
    rsi = v8650;

    // 0x1423b16bf: and esi, edx
    rsi = t370;

    // 0x1423b16c1: mov rdx, qword ptr [rbp - 0x1d0]
    rdx = v8407;

    // 0x1423b16cf: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v10231;

    // 0x1423b16d6: or rdi, qword ptr [rbp - 0x220]
    rdi = v15295;

    // 0x1423b16dd: or rdi, rsi
    rdi = t371;

    // 0x1423b16e0: or rdi, qword ptr [rbp - 0x1f0]
    rdi = t372;

    // 0x1423b16e7: or rdi, rdx
    rdi = t373;

    // 0x1423b16ea: mov rdx, r13
    rdx = v15039;

    // 0x1423b16ed: or rdx, r11
    rdx = v14987;

    // 0x1423b16f0: mov r15, r11
    r15 = v14987;

    // 0x1423b16f3: or rdx, rdi
    rdx = t374;

    // 0x1423b170c: add rsi, qword ptr [rbp - 0x208]
    rsi = v7955;

    // 0x1423b173a: add rdi, qword ptr [rbp - 0x190]
    rdi = t375;

    // 0x1423b1741: imul rdi, rdx
    rdi = t376;

    // 0x1423b1745: add rdi, rsi
    rdi = t377;

    // 0x1423b1750: mov r9, qword ptr [rbp - 0x228]
    r9 = v2846;

    // 0x1423b1757: mov rsi, r9
    rsi = v15423;

    // 0x1423b175a: mov rdi, qword ptr [rbp - 0x218]
    rdi = v5010;

    // 0x1423b1761: sub rsi, rdi
    rsi = t378;

    // 0x1423b1764: imul rsi, qword ptr [rbp - 0x80]
    rsi = v15429;

    // 0x1423b1769: lea rcx, [rsi + rdi]
    rcx = t379;

    // 0x1423b177b: imul rsi, rdx
    rsi = t380;

    // 0x1423b177f: add rsi, rdi
    rsi = t381;

    // 0x1423b17a7: imul r8, r9
    r8 = t382;

    // 0x1423b17ab: add r8, rsi
    r8 = t383;

    // 0x1423b17ae: add r8, rdi
    r8 = t384;

    // 0x1423b17bb: imul rdi, rcx
    rdi = t385;

    // 0x1423b17bf: mov rbx, qword ptr [rbp - 0x98]
    rbx = v8087;

    // 0x1423b17c6: imul rdi, rbx
    rdi = t386;

    // 0x1423b17ca: lea rdx, [rsi + r9]
    rdx = t387;

    // 0x1423b17ce: sub rdx, rdi
    rdx = t388;

    // 0x1423b17db: add r10, rdx
    r10 = t389;

    // 0x1423b17de: imul r10, r14
    r10 = v15522;

    // 0x1423b17e2: sub r8, rdi
    r8 = t390;

    // 0x1423b17e5: sub r8, r10
    r8 = t391;

    // 0x1423b17f2: add r9, r8
    r9 = t392;

    // 0x1423b17f5: lea r8, [rsi + rax]
    r8 = v15453;

    // 0x1423b1807: add rax, rsi
    rax = v15453;

    // 0x1423b180a: mov r11, qword ptr [rbp - 0x28]
    r11 = v8816;

    // 0x1423b1812: sub r8, rdi
    r8 = t393;

    // 0x1423b1815: sub r8, r10
    r8 = t394;

    // 0x1423b1818: sub r8, r9
    r8 = v15590;

    // 0x1423b181b: sub rax, rdi
    rax = t395;

    // 0x1423b181e: sub rax, r10
    rax = t396;

    // 0x1423b1821: sub rax, r9
    rax = v15614;

    // 0x1423b1824: add r9, r10
    r9 = v15530;

    // 0x1423b1827: mov rsi, r8
    rsi = v15598;

    // 0x1423b182a: imul rsi, qword ptr [rbp - 0x50]
    rsi = v15638;

    // 0x1423b182f: sub rax, rsi
    rax = t397;

    // 0x1423b1832: mov r10, r15
    r10 = v15334;

    // 0x1423b1835: imul rax, r15
    rax = t398;

    // 0x1423b1839: sub rdx, r9
    rdx = t399;

    // 0x1423b183c: sub rdx, rsi
    rdx = t400;

    // 0x1423b183f: add rsi, rax
    rsi = t401;

    // 0x1423b1842: sub rdx, rax
    rdx = t402;

    // 0x1423b1845: imul rcx, r14
    rcx = t403;

    // 0x1423b1849: add rcx, rdi
    rcx = t404;

    // 0x1423b184c: add rcx, r9
    rcx = t405;

    // 0x1423b184f: sub r8, rsi
    r8 = t406;

    // 0x1423b1852: add rcx, rsi
    rcx = t407;

    // 0x1423b1855: mov r15, qword ptr [rbp - 0x48]
    r15 = v9672;

    // 0x1423b185d: sub rdx, r8
    rdx = v15682;

    // 0x1423b1860: add rcx, r8
    rcx = v15718;

    // 0x1423b1867: add rcx, rdx
    rcx = v15740;

    // 0x1423b187c: mov rsi, qword ptr [rbp - 0x198]
    rsi = v4867;

    // 0x1423b1886: imul rax, rbx
    rax = t408;

    // 0x1423b188a: mov rdx, qword ptr [rbp - 0x130]
    rdx = v9325;

    // 0x1423b1891: sub rdx, rax
    rdx = t409;

    // 0x1423b1894: add rax, rsi
    rax = t410;

    // 0x1423b18a1: sub rcx, rax
    rcx = t411;

    // 0x1423b18a4: mov r8, qword ptr [rbp - 0x38]
    r8 = v8128;

    // 0x1423b18a8: imul rcx, r8
    rcx = v15807;

    // 0x1423b18ac: add rax, rcx
    rax = t412;

    // 0x1423b18af: sub rdx, rcx
    rdx = t413;

    // 0x1423b18bc: sub rcx, rax
    rcx = t414;

    // 0x1423b18c3: sub rdx, rcx
    rdx = v15829;

    // 0x1423b18d0: add rdx, rdi
    rdx = t415;

    // 0x1423b18d3: add rcx, rax
    rcx = v15821;

    // 0x1423b18e0: add rax, rcx
    rax = t416;

    // 0x1423b18e3: imul rdx, r10
    rdx = t417;

    // 0x1423b18e7: add rax, rdx
    rax = t418;

    // 0x1423b18fc: imul rax, r8
    rax = v15910;

    // 0x1423b1917: imul rax, r8
    rax = v15926;

    // 0x1423b192c: add rdx, rcx
    rdx = v15934;

    // 0x1423b1941: imul rax, r8
    rax = v15965;

    // 0x1423b195c: imul rax, r8
    rax = v15981;

    // 0x1423b1971: add rdx, rcx
    rdx = v15989;

    // 0x1423b1986: imul rax, r8
    rax = v16020;

    // 0x1423b19a8: imul rax, r8
    rax = v16044;

    // 0x1423b19c0: add rdx, rcx
    rdx = v16060;

    // 0x1423b19e7: imul r9, rbx
    r9 = t419;

    // 0x1423b19eb: imul rdi, rbx
    rdi = t420;

    // 0x1423b19f9: add rax, rdi
    rax = t421;

    // 0x1423b19fc: add rax, 0x41730
    rax = t422;

    // 0x1423b1a02: imul rax, r8
    rax = v16123;

    // 0x1423b1a06: sub rdi, rax
    rdi = t423;

    // 0x1423b1a13: add rcx, rdi
    rcx = t424;

    // 0x1423b1a1a: sub rdi, rcx
    rdi = v16135;

    // 0x1423b1a27: add rdx, rdi
    rdx = t425;

    // 0x1423b1a2a: imul rdx, qword ptr [rbp - 0x50]
    rdx = v16167;

    // 0x1423b1a2f: sub rdi, rdx
    rdi = t426;

    // 0x1423b1a32: imul r10, rdi
    r10 = t427;

    // 0x1423b1a36: sub rdi, r10
    rdi = t428;

    // 0x1423b1a43: add rsi, rdi
    rsi = t429;

    // 0x1423b1a4a: sub rdi, rsi
    rdi = v16191;

    // 0x1423b1a4d: mov r8, rdi
    r8 = v16213;

    // 0x1423b1a5a: add rdi, r8
    rdi = t430;

    // 0x1423b1a61: mov r8, r9
    r8 = v16105;

    // 0x1423b1a64: add r8, qword ptr [rbp - 0xa0]
    r8 = t431;

    // 0x1423b1a6b: add r8, rax
    r8 = t432;

    // 0x1423b1a6e: add r8, rcx
    r8 = v16247;

    // 0x1423b1a71: add r8, rdx
    r8 = t433;

    // 0x1423b1a74: add r8, r10
    r8 = t434;

    // 0x1423b1a77: add r8, rsi
    r8 = v16271;

    // 0x1423b1a7a: add r8, rdi
    r8 = v16279;

    // 0x1423b1a87: add rax, r8
    rax = t435;

    // 0x1423b1a8a: add rax, qword ptr [rbp - 0x30]
    rax = t436;

    // 0x1423b1a95: pop rbp
    rbp = v2057;

    // 0x1403ec527: mov rsp, r12
    rsp = v15185;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v15200;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v15213;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v15226;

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
    r9 = v15239;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15053;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v15161;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v15353;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v15404;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v15752;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v16345;

    // 0x14014ff7b: mov rax, rcx
    rax = v16339;

    // 0x14014ff88: mov r10, rsi
    r10 = v16473;

    // 0x14014ff8b: imul r10, r8
    r10 = t437;

    // 0x14014ff8f: mov rbx, r10
    rbx = v16481;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t438;

    // 0x14014ff96: mov rcx, r10
    rcx = v16481;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t439;

    // 0x14014ff9d: shr rbx, cl
    rbx = t440;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v16395;

    // 0x14014ffa3: xor rbx, r10
    rbx = t441;

    // 0x14014ffa6: imul rbx, r8
    rbx = t442;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t443;

    // 0x14014ffad: shl rax, 0x30
    rax = t444;

    // 0x14014ffb1: or rax, r9
    rax = t445;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t446;

    // 0x14014ffc9: neg rcx
    rcx = t447;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t448;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t449;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t450;

    // 0x14014fff8: imul rdx, rbx
    rdx = t451;

    // 0x140150003: sub r9, rdx
    r9 = t452;

    // 0x140150006: mov rdx, rax
    rdx = v16537;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t453;
    *(uint8_t*)0x7fff001fee4e = t454;
    *(uint8_t*)0x7fff001fee4d = t455;
    *(uint8_t*)0x7fff001fee4c = t456;
    *(uint8_t*)0x7fff001fee4b = t457;
    *(uint8_t*)0x7fff001fee4a = t458;
    *(uint8_t*)0x7fff001fee49 = t459;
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
    *(uint8_t*)0x7fff001fee77 = t460;
    *(uint8_t*)0x7fff001fee76 = t461;
    *(uint8_t*)0x7fff001fee75 = t462;
    *(uint8_t*)0x7fff001fee74 = t463;
    *(uint8_t*)0x7fff001fee73 = t464;
    *(uint8_t*)0x7fff001fee72 = t465;
    *(uint8_t*)0x7fff001fee71 = t466;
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
    *(uint8_t*)0x7fff001fee97 = t467;
    *(uint8_t*)0x7fff001fee96 = t468;
    *(uint8_t*)0x7fff001fee95 = t469;
    *(uint8_t*)0x7fff001fee94 = t470;
    *(uint8_t*)0x7fff001fee93 = t471;
    *(uint8_t*)0x7fff001fee92 = t472;
    *(uint8_t*)0x7fff001fee91 = t473;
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
    *(uint8_t*)0x7fff001feecf = t474;
    *(uint8_t*)0x7fff001feece = t475;
    *(uint8_t*)0x7fff001feecd = t476;
    *(uint8_t*)0x7fff001feecc = t477;
    *(uint8_t*)0x7fff001feecb = t478;
    *(uint8_t*)0x7fff001feeca = t479;
    *(uint8_t*)0x7fff001feec9 = t480;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t481;
    *(uint8_t*)0x7fff001fee26 = t482;
    *(uint8_t*)0x7fff001fee25 = t483;
    *(uint8_t*)0x7fff001fee24 = t484;
    *(uint8_t*)0x7fff001fee23 = t485;
    *(uint8_t*)0x7fff001fee22 = t486;
    *(uint8_t*)0x7fff001fee21 = t487;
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
    *(uint8_t*)0x7fff001fef2f = t488;
    *(uint8_t*)0x7fff001fef2e = t489;
    *(uint8_t*)0x7fff001fef2d = t490;
    *(uint8_t*)0x7fff001fef2c = t491;
    *(uint8_t*)0x7fff001fef2b = t492;
    *(uint8_t*)0x7fff001fef2a = t493;
    *(uint8_t*)0x7fff001fef29 = t494;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t495;
    *(uint8_t*)0x7fff001fef3e = t496;
    *(uint8_t*)0x7fff001fef3d = t497;
    *(uint8_t*)0x7fff001fef3c = t498;
    *(uint8_t*)0x7fff001fef3b = t499;
    *(uint8_t*)0x7fff001fef3a = t500;
    *(uint8_t*)0x7fff001fef39 = t501;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t502;
    *(uint8_t*)0x7fff001fef46 = t503;
    *(uint8_t*)0x7fff001fef45 = t504;
    *(uint8_t*)0x7fff001fef44 = t505;
    *(uint8_t*)0x7fff001fef43 = t506;
    *(uint8_t*)0x7fff001fef42 = t507;
    *(uint8_t*)0x7fff001fef41 = t508;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t509;
    *(uint8_t*)0x7fff001fef66 = t510;
    *(uint8_t*)0x7fff001fef65 = t511;
    *(uint8_t*)0x7fff001fef64 = t512;
    *(uint8_t*)0x7fff001fef63 = t513;
    *(uint8_t*)0x7fff001fef62 = t514;
    *(uint8_t*)0x7fff001fef61 = t515;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t516;
    *(uint8_t*)0x7fff001fef96 = t517;
    *(uint8_t*)0x7fff001fef95 = t518;
    *(uint8_t*)0x7fff001fef94 = t519;
    *(uint8_t*)0x7fff001fef93 = t520;
    *(uint8_t*)0x7fff001fef92 = t521;
    *(uint8_t*)0x7fff001fef91 = t522;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t523;
    *(uint8_t*)0x7fff001fef9e = t524;
    *(uint8_t*)0x7fff001fef9d = t525;
    *(uint8_t*)0x7fff001fef9c = t526;
    *(uint8_t*)0x7fff001fef9b = t527;
    *(uint8_t*)0x7fff001fef9a = t528;
    *(uint8_t*)0x7fff001fef99 = t529;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t530;
    *(uint8_t*)0x7fff001fefb6 = t531;
    *(uint8_t*)0x7fff001fefb5 = t532;
    *(uint8_t*)0x7fff001fefb4 = t533;
    *(uint8_t*)0x7fff001fefb3 = t534;
    *(uint8_t*)0x7fff001fefb2 = t535;
    *(uint8_t*)0x7fff001fefb1 = t536;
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

    // 0x1403a931c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141fbcdf0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141fbcdfe: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141fbce10: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141fbce22: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x141fbce37: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1423af2ea: push rbp
    *(uint8_t*)0x7fff001fee37 = t509;
    *(uint8_t*)0x7fff001fee36 = t510;
    *(uint8_t*)0x7fff001fee35 = t511;
    *(uint8_t*)0x7fff001fee34 = t512;
    *(uint8_t*)0x7fff001fee33 = t513;
    *(uint8_t*)0x7fff001fee32 = t514;
    *(uint8_t*)0x7fff001fee31 = t515;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1423af2fd: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2831;

    // 0x1423af334: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = t537;
    *(uint8_t*)0x7fff001fec0e = t538;
    *(uint8_t*)0x7fff001fec0d = t539;
    *(uint8_t*)0x7fff001fec0c = t540;
    *(uint8_t*)0x7fff001fec0b = t541;
    *(uint8_t*)0x7fff001fec0a = t542;
    *(uint8_t*)0x7fff001fec09 = t543;
    *(uint64_t*)0x7fff001fec08 = v2846;

    // 0x1423af347: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3644b75ba7763102;

    // 0x1423af350: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2893;

    // 0x1423af360: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x669f1fc4788a7f64;

    // 0x1423af366: mov dword ptr [rbp - 0x140], edx
    *(uint32_t*)0x7fff001fecf0 = 0x1;

    // 0x1423af378: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x669f1fc4788a7f63;

    // 0x1423af37b: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2848;

    // 0x1423af382: mov qword ptr [rbp - 0x220], rdx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v2962;

    // 0x1423af3c4: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t544;
    *(uint8_t*)0x7fff001fede6 = t545;
    *(uint8_t*)0x7fff001fede5 = t546;
    *(uint8_t*)0x7fff001fede4 = t547;
    *(uint8_t*)0x7fff001fede3 = t548;
    *(uint8_t*)0x7fff001fede2 = t549;
    *(uint8_t*)0x7fff001fede1 = t550;
    *(uint64_t*)0x7fff001fede0 = v3044;

    // 0x1423af3d1: mov ebx, edx
    *(bytes<0>*)<sym> = t551;

    // 0x1423af3d3: and ebx, r11d
    *(bytes<0>*)<sym> = t552;

    // 0x1423af3d6: lea r9d, [rax + r10]
    *(bytes<0>*)<sym> = t553;

    // 0x1423af3da: and r9d, r11d
    *(bytes<0>*)<sym> = t554;

    // 0x1423af3e0: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t555;
    *(uint8_t*)0x7fff001fed9e = t556;
    *(uint8_t*)0x7fff001fed9d = t557;
    *(uint8_t*)0x7fff001fed9c = t558;
    *(uint8_t*)0x7fff001fed9b = t559;
    *(uint8_t*)0x7fff001fed9a = t560;
    *(uint8_t*)0x7fff001fed99 = t561;
    *(uint64_t*)0x7fff001fed98 = v2844;

    // 0x1423af3eb: mov esi, r8d
    *(bytes<0>*)<sym> = t562;

    // 0x1423af3ee: and esi, r11d
    *(bytes<0>*)<sym> = t563;

    // 0x1423af3fa: cmp ebx, r9d
    *(bytes<0>*)<sym> = t564;

    // 0x1423af400: add edi, edx
    *(bytes<0>*)<sym> = t565;

    // 0x1423af402: add r8d, edi
    *(bytes<0>*)<sym> = t566;

    // 0x1423af41d: and ebx, r11d
    *(bytes<0>*)<sym> = t567;

    // 0x1423af420: cmp esi, ebx
    *(bytes<0>*)<sym> = t568;

    // 0x1423af425: test edi, 0xfffffff
    *(bytes<0>*)<sym> = t569;

    // 0x1423af436: movzx eax, dl
    *(bytes<0>*)<sym> = t570;
    *(bytes<0>*)<sym> = t571;

    // 0x1423af44d: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t572;
    *(uint8_t*)0x7fff001fed8e = t573;
    *(uint8_t*)0x7fff001fed8d = t574;
    *(uint8_t*)0x7fff001fed8c = t575;
    *(uint8_t*)0x7fff001fed8b = t576;
    *(uint8_t*)0x7fff001fed8a = t577;
    *(uint8_t*)0x7fff001fed89 = t578;
    *(uint64_t*)0x7fff001fed88 = v3273;

    // 0x1423af462: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t579;
    *(uint8_t*)0x7fff001fecfe = t580;
    *(uint8_t*)0x7fff001fecfd = t581;
    *(uint8_t*)0x7fff001fecfc = t582;
    *(uint8_t*)0x7fff001fecfb = t583;
    *(uint8_t*)0x7fff001fecfa = t584;
    *(uint8_t*)0x7fff001fecf9 = t585;
    *(uint64_t*)0x7fff001fecf8 = v3301;

    // 0x1423af47a: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3333;

    // 0x1423af491: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3361;

    // 0x1423af4b9: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3376;

    // 0x1423af4c3: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v3413;

    // 0x1423af4cd: cmp al, dl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1423af517: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423af51d: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423af533: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v2673;

    // 0x1423af560: mov dword ptr [rbp - 0xa0], eax
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1423af595: mov dword ptr [rbp - 0x38], ecx
    *(uint32_t*)0x7fff001fedf8 = 0xfff80000;

    // 0x1423af5c1: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3823;

    // 0x1423af5e9: cmp dword ptr [rbp - 0xa0], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423af602: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423af609: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x40733;

    // 0x1423af673: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x80000;

    // 0x1423af679: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x40733;

    // 0x1423af6e9: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x8804;

    // 0x1423af6f1: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x9c4ce;

    // 0x1423af729: cmp edi, esi
    *(bytes<0>*)<sym> = 0xfff40000;

    // 0x1423af730: cmp edi, ebx
    *(bytes<0>*)<sym> = 0xffeba3fd;

    // 0x1423af7c0: mov qword ptr [rbp - 0x120], r9
    *(uint64_t*)0x7fff001fed10 = v4620;

    // 0x1423af7e1: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xfbf88000;

    // 0x1423af7e7: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x3ba8000;

    // 0x1423af7f0: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xfffaeb67;

    // 0x1423af80a: mov dword ptr [rbp - 0x118], ecx
    *(uint32_t*)0x7fff001fed18 = 0x20906380;

    // 0x1423af828: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v4836;

    // 0x1423af840: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x47;
    *(uint8_t*)0x7fff001fec9e = 0x82;
    *(uint8_t*)0x7fff001fec9d = 0x4e;
    *(uint8_t*)0x7fff001fec9c = 0xd7;
    *(uint8_t*)0x7fff001fec9b = 0x5f;
    *(uint8_t*)0x7fff001fec9a = 0x5;
    *(uint8_t*)0x7fff001fec99 = 0xcc;
    *(uint64_t*)0x7fff001fec98 = v4867;

    // 0x1423af84b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t586;
    *(uint8_t*)0x7fff001fed56 = t587;
    *(uint8_t*)0x7fff001fed55 = t588;
    *(uint8_t*)0x7fff001fed54 = t589;
    *(uint8_t*)0x7fff001fed53 = t590;
    *(uint8_t*)0x7fff001fed52 = t591;
    *(uint8_t*)0x7fff001fed51 = t592;
    *(uint64_t*)0x7fff001fed50 = v4880;

    // 0x1423af856: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t593;
    *(uint8_t*)0x7fff001fed4e = t594;
    *(uint8_t*)0x7fff001fed4d = t595;
    *(uint8_t*)0x7fff001fed4c = t596;
    *(uint8_t*)0x7fff001fed4b = t597;
    *(uint8_t*)0x7fff001fed4a = t598;
    *(uint8_t*)0x7fff001fed49 = t599;
    *(uint64_t*)0x7fff001fed48 = v4893;

    // 0x1423af861: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t600;
    *(uint8_t*)0x7fff001fed46 = t601;
    *(uint8_t*)0x7fff001fed45 = t602;
    *(uint8_t*)0x7fff001fed44 = t603;
    *(uint8_t*)0x7fff001fed43 = t604;
    *(uint8_t*)0x7fff001fed42 = t605;
    *(uint8_t*)0x7fff001fed41 = t606;
    *(uint64_t*)0x7fff001fed40 = v4906;

    // 0x1423af86f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t607;
    *(uint8_t*)0x7fff001fed5e = t608;
    *(uint8_t*)0x7fff001fed5d = t609;
    *(uint8_t*)0x7fff001fed5c = t610;
    *(uint8_t*)0x7fff001fed5b = t611;
    *(uint8_t*)0x7fff001fed5a = t612;
    *(uint8_t*)0x7fff001fed59 = t613;
    *(uint64_t*)0x7fff001fed58 = v4919;

    // 0x1423af87d: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v4932;

    // 0x1423af88b: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t614;
    *(uint8_t*)0x7fff001fed36 = t615;
    *(uint8_t*)0x7fff001fed35 = t616;
    *(uint8_t*)0x7fff001fed34 = t617;
    *(uint8_t*)0x7fff001fed33 = t618;
    *(uint8_t*)0x7fff001fed32 = t619;
    *(uint8_t*)0x7fff001fed31 = t620;
    *(uint64_t*)0x7fff001fed30 = v4945;

    // 0x1423af899: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t621;
    *(uint8_t*)0x7fff001fedf6 = t622;
    *(uint8_t*)0x7fff001fedf5 = t623;
    *(uint8_t*)0x7fff001fedf4 = t624;
    *(uint8_t*)0x7fff001fedf3 = t625;
    *(uint8_t*)0x7fff001fedf2 = t626;
    *(uint8_t*)0x7fff001fedf1 = t627;
    *(uint64_t*)0x7fff001fedf0 = v4958;

    // 0x1423af8a4: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4971;

    // 0x1423af8b2: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t628;
    *(uint8_t*)0x7fff001feca6 = t629;
    *(uint8_t*)0x7fff001feca5 = t630;
    *(uint8_t*)0x7fff001feca4 = t631;
    *(uint8_t*)0x7fff001feca3 = t632;
    *(uint8_t*)0x7fff001feca2 = t633;
    *(uint8_t*)0x7fff001feca1 = t634;
    *(uint64_t*)0x7fff001feca0 = v4984;

    // 0x1423af8c0: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v4997;

    // 0x1423af8ce: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x22;
    *(uint8_t*)0x7fff001fec1e = 0xdd;
    *(uint8_t*)0x7fff001fec1d = 0xbc;
    *(uint8_t*)0x7fff001fec1c = 0x74;
    *(uint8_t*)0x7fff001fec1b = 0x40;
    *(uint8_t*)0x7fff001fec1a = 0x60;
    *(uint8_t*)0x7fff001fec19 = 0xd8;
    *(uint64_t*)0x7fff001fec18 = v5010;

    // 0x1423af8db: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5023;

    // 0x1423af8f4: lea edx, [rdi + rax]
    *(bytes<0>*)<sym> = t635;

    // 0x1423af912: cmp bl, sil
    *(bytes<0>*)<sym> = t636;

    // 0x1423af91b: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423af927: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v5149;

    // 0x1423af953: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5171;

    // 0x1423af96c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5221;

    // 0x1423af97a: cmp r13, rax
    *(bytes<0>*)<sym> = 0xeed1de547ba8e24b;

    // 0x1423af990: cmp r13, rax
    *(bytes<0>*)<sym> = 0xeed1de547ba8e24c;

    // 0x1423af999: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v5269;

    // 0x1423afa4a: mov qword ptr [rbp - 0x128], r15
    *(uint64_t*)0x7fff001fed08 = v5488;

    // 0x1423afa7d: cmp r14, r9
    *(bytes<0>*)<sym> = v5350;

    // 0x1423afa87: cmp r9, r11
    *(bytes<0>*)<sym> = v5505;

    // 0x1423afa9f: cmp rdi, r10
    *(bytes<0>*)<sym> = v5530;

    // 0x1423afaab: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423afad9: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5701;

    // 0x1423afaf6: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0xfffffffebfffc23d;

    // 0x1423afbe6: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5e52c472baac4999;

    // 0x1423afbf7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6063;

    // 0x1423afc86: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423afcbd: cmp r13, r8
    *(bytes<0>*)<sym> = v6120;

    // 0x1423afcc3: cmp rsi, r8
    *(bytes<0>*)<sym> = v6162;

    // 0x1423afcee: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x16b41ec9;

    // 0x1423afd1e: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423afd25: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423afd38: cmp edi, eax
    *(bytes<0>*)<sym> = 0x1d4096a8;

    // 0x1423afd79: mov qword ptr [rbp - 0x210], r10
    *(uint8_t*)0x7fff001fec27 = 0xb7;
    *(uint8_t*)0x7fff001fec26 = 0x50;
    *(uint8_t*)0x7fff001fec25 = 0x25;
    *(uint8_t*)0x7fff001fec24 = 0xaa;
    *(uint8_t*)0x7fff001fec23 = 0x16;
    *(uint8_t*)0x7fff001fec22 = 0xb4;
    *(uint8_t*)0x7fff001fec21 = 0x1e;
    *(uint64_t*)0x7fff001fec20 = v6613;

    // 0x1423afdb7: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x294be137;

    // 0x1423afdd4: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x22bf6957;

    // 0x1423afde0: cmp edx, 0x22bf6958
    *(bytes<0>*)<sym> = 0xdd4096a9;

    // 0x1423afeec: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x4a1b7b056c37dc36;

    // 0x1423afefb: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x32;
    *(uint8_t*)0x7fff001fecbe = 0x9;
    *(uint8_t*)0x7fff001fecbd = 0x87;
    *(uint8_t*)0x7fff001fecbc = 0x23;
    *(uint8_t*)0x7fff001fecbb = 0xa2;
    *(uint8_t*)0x7fff001fecba = 0xe3;
    *(uint8_t*)0x7fff001fecb9 = 0x13;
    *(uint64_t*)0x7fff001fecb8 = v7158;

    // 0x1423aff13: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v7182;

    // 0x1423affef: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v7399;

    // 0x1423afff6: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v7418;

    // 0x1423b0000: mov qword ptr [rbp - 0x1f8], rdi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x1;
    *(uint8_t*)0x7fff001fec3b = 0x40;
    *(uint8_t*)0x7fff001fec3a = 0x32;
    *(uint8_t*)0x7fff001fec39 = 0xe8;
    *(uint64_t*)0x7fff001fec38 = v7437;

    // 0x1423b000e: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x7f;
    *(uint8_t*)0x7fff001fec34 = 0xff;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x1f;
    *(uint8_t*)0x7fff001fec31 = 0xf0;
    *(uint64_t*)0x7fff001fec30 = v7460;

    // 0x1423b009c: mov qword ptr [rbp - 0x1e8], r8
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x1;
    *(uint8_t*)0x7fff001fec4b = 0x40;
    *(uint8_t*)0x7fff001fec4a = 0x14;
    *(uint8_t*)0x7fff001fec49 = 0xff;
    *(uint64_t*)0x7fff001fec48 = v7603;

    // 0x1423b0173: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v7861;

    // 0x1423b017e: mov qword ptr [rbp - 0x1c0], r14
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v7876;

    // 0x1423b0189: mov qword ptr [rbp - 0x1c8], rbx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v7891;

    // 0x1423b01a1: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7917;

    // 0x1423b01c1: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v7955;

    // 0x1423b0235: and r10d, ebx
    *(bytes<0>*)<sym> = t637;

    // 0x1423b0238: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t638;
    *(uint8_t*)0x7fff001fed9e = t639;
    *(uint8_t*)0x7fff001fed9d = t640;
    *(uint8_t*)0x7fff001fed9c = t641;
    *(uint8_t*)0x7fff001fed9b = t642;
    *(uint8_t*)0x7fff001fed9a = t643;
    *(uint8_t*)0x7fff001fed99 = t644;
    *(uint64_t*)0x7fff001fed98 = v8087;

    // 0x1423b0250: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t645;
    *(uint8_t*)0x7fff001fee06 = t646;
    *(uint8_t*)0x7fff001fee05 = t647;
    *(uint8_t*)0x7fff001fee04 = t648;
    *(uint8_t*)0x7fff001fee03 = t649;
    *(uint8_t*)0x7fff001fee02 = t650;
    *(uint8_t*)0x7fff001fee01 = t651;
    *(uint64_t*)0x7fff001fee00 = v8109;

    // 0x1423b0260: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8128;

    // 0x1423b028c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t652;
    *(uint8_t*)0x7fff001fee1e = t653;
    *(uint8_t*)0x7fff001fee1d = t654;
    *(uint8_t*)0x7fff001fee1c = t655;
    *(uint8_t*)0x7fff001fee1b = t656;
    *(uint8_t*)0x7fff001fee1a = t657;
    *(uint8_t*)0x7fff001fee19 = t658;
    *(uint64_t*)0x7fff001fee18 = v8166;

    // 0x1423b029f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xb605738f41d76eeb;

    // 0x1423b02a5: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v8205;

    // 0x1423b02ee: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x466a6fa8324bcd0b;

    // 0x1423b02f4: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v8297;

    // 0x1423b030c: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7976;

    // 0x1423b0343: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6ebe24fa8eb013a1;

    // 0x1423b0349: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v8407;

    // 0x1423b0353: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8420;

    // 0x1423b0398: mov byte ptr [rcx + rax], dl
    *(uint8_t*)0x7fff001fece0 = t659;
    *(uint8_t*)0x7fff001fece0 = t659;

    // 0x1423b0406: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t660;
    *(uint8_t*)0x7fff001fec7e = t661;
    *(uint8_t*)0x7fff001fec7d = t662;
    *(uint8_t*)0x7fff001fec7c = t663;
    *(uint8_t*)0x7fff001fec7b = t664;
    *(uint8_t*)0x7fff001fec7a = t665;
    *(uint8_t*)0x7fff001fec79 = t666;
    *(uint64_t*)0x7fff001fec78 = v8596;

    // 0x1423b0429: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8650;

    // 0x1423b0463: movzx ecx, byte ptr [r15 + rcx]
    *(bytes<0>*)<sym> = t659;
    *(bytes<0>*)<sym> = t667;

    // 0x1423b0468: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t668;
    *(uint8_t*)0x7fff001fed8e = t669;
    *(uint8_t*)0x7fff001fed8d = t670;
    *(uint8_t*)0x7fff001fed8c = t671;
    *(uint8_t*)0x7fff001fed8b = t672;
    *(uint8_t*)0x7fff001fed8a = t673;
    *(uint8_t*)0x7fff001fed89 = t674;
    *(uint64_t*)0x7fff001fed88 = v8709;

    // 0x1423b047a: mov qword ptr [rcx + r15], r13
    *(uint8_t*)0x7fff001ff087 = 0x32;
    *(uint8_t*)0x7fff001ff086 = 0x9;
    *(uint8_t*)0x7fff001ff085 = 0x87;
    *(uint8_t*)0x7fff001ff084 = 0x23;
    *(uint8_t*)0x7fff001ff083 = 0xa2;
    *(uint8_t*)0x7fff001ff082 = 0xe3;
    *(uint8_t*)0x7fff001ff081 = 0x13;
    *(uint64_t*)0x7fff001ff080 = v7853;

    // 0x1423b0495: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t675;
    *(uint8_t*)0x7fff001fed0e = t676;
    *(uint8_t*)0x7fff001fed0d = t677;
    *(uint8_t*)0x7fff001fed0c = t678;
    *(uint8_t*)0x7fff001fed0b = t679;
    *(uint8_t*)0x7fff001fed0a = t680;
    *(uint8_t*)0x7fff001fed09 = t681;
    *(uint64_t*)0x7fff001fed08 = v8757;

    // 0x1423b04b9: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8816;

    // 0x1423b0514: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x47;
    *(uint8_t*)0x7fff001fecf6 = 0x55;
    *(uint8_t*)0x7fff001fecf5 = 0x81;
    *(uint8_t*)0x7fff001fecf4 = 0x82;
    *(uint8_t*)0x7fff001fecf3 = 0x50;
    *(uint8_t*)0x7fff001fecf2 = 0xb4;
    *(uint8_t*)0x7fff001fecf1 = 0xa1;
    *(uint64_t*)0x7fff001fecf0 = v8925;

    // 0x1423b0610: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9225;

    // 0x1423b0623: and eax, esi
    *(bytes<0>*)<sym> = t682;

    // 0x1423b0628: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t683;
    *(uint8_t*)0x7fff001fedf6 = t684;
    *(uint8_t*)0x7fff001fedf5 = t685;
    *(uint8_t*)0x7fff001fedf4 = t686;
    *(uint8_t*)0x7fff001fedf3 = t687;
    *(uint8_t*)0x7fff001fedf2 = t688;
    *(uint8_t*)0x7fff001fedf1 = t689;
    *(uint64_t*)0x7fff001fedf0 = v9254;

    // 0x1423b065b: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t690;
    *(uint8_t*)0x7fff001fed06 = t691;
    *(uint8_t*)0x7fff001fed05 = t692;
    *(uint8_t*)0x7fff001fed04 = t693;
    *(uint8_t*)0x7fff001fed03 = t694;
    *(uint8_t*)0x7fff001fed02 = t695;
    *(uint8_t*)0x7fff001fed01 = t696;
    *(uint64_t*)0x7fff001fed00 = v9325;

    // 0x1423b067e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t697;
    *(uint8_t*)0x7fff001fedae = t698;
    *(uint8_t*)0x7fff001fedad = t699;
    *(uint8_t*)0x7fff001fedac = t700;
    *(uint8_t*)0x7fff001fedab = t701;
    *(uint8_t*)0x7fff001fedaa = t702;
    *(uint8_t*)0x7fff001feda9 = t703;
    *(uint64_t*)0x7fff001feda8 = v9367;

    // 0x1423b078c: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9672;

    // 0x1423b07b7: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9706;

    // 0x1423b0830: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t704;
    *(uint8_t*)0x7fff001fee06 = t705;
    *(uint8_t*)0x7fff001fee05 = t706;
    *(uint8_t*)0x7fff001fee04 = t707;
    *(uint8_t*)0x7fff001fee03 = t708;
    *(uint8_t*)0x7fff001fee02 = t709;
    *(uint8_t*)0x7fff001fee01 = t710;
    *(uint64_t*)0x7fff001fee00 = v9880;

    // 0x1423b08fd: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t711;
    *(uint8_t*)0x7fff001fed56 = t712;
    *(uint8_t*)0x7fff001fed55 = t713;
    *(uint8_t*)0x7fff001fed54 = t714;
    *(uint8_t*)0x7fff001fed53 = t715;
    *(uint8_t*)0x7fff001fed52 = t716;
    *(uint8_t*)0x7fff001fed51 = t717;
    *(uint64_t*)0x7fff001fed50 = v10151;

    // 0x1423b0942: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v10231;

    // 0x1423b094f: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t718;
    *(uint8_t*)0x7fff001fed5e = t719;
    *(uint8_t*)0x7fff001fed5d = t720;
    *(uint8_t*)0x7fff001fed5c = t721;
    *(uint8_t*)0x7fff001fed5b = t722;
    *(uint8_t*)0x7fff001fed5a = t723;
    *(uint8_t*)0x7fff001fed59 = t724;
    *(uint64_t*)0x7fff001fed58 = v10251;

    // 0x1423b097a: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t725;
    *(uint8_t*)0x7fff001fed66 = t726;
    *(uint8_t*)0x7fff001fed65 = t727;
    *(uint8_t*)0x7fff001fed64 = t728;
    *(uint8_t*)0x7fff001fed63 = t729;
    *(uint8_t*)0x7fff001fed62 = t730;
    *(uint8_t*)0x7fff001fed61 = t731;
    *(uint64_t*)0x7fff001fed60 = v10319;

    // 0x1423b098b: or ecx, r13d
    *(bytes<0>*)<sym> = t732;

    // 0x1423b098e: lea eax, [r8 + r13]
    *(bytes<0>*)<sym> = t732;

    // 0x1423b09a1: and r9d, ecx
    *(bytes<0>*)<sym> = t733;

    // 0x1423b09c0: lea r10d, [rsi + rdi]
    *(bytes<0>*)<sym> = t734;

    // 0x1423b09c4: or esi, edi
    *(bytes<0>*)<sym> = t734;

    // 0x1423b09c8: cmp edx, r9d
    *(bytes<0>*)<sym> = t735;

    // 0x1423b09d0: cmp eax, r9d
    *(bytes<0>*)<sym> = t735;

    // 0x1423b09d6: add r10d, ecx
    *(bytes<0>*)<sym> = t736;

    // 0x1423b09dc: and r12d, ebx
    *(bytes<0>*)<sym> = t737;

    // 0x1423b09df: sub r10d, esi
    *(bytes<0>*)<sym> = t738;

    // 0x1423b09e2: sub r10d, edx
    *(bytes<0>*)<sym> = t739;

    // 0x1423b09e5: and ebx, r10d
    *(bytes<0>*)<sym> = t740;

    // 0x1423b0a03: cmp dword ptr [rbp - 0x18], r12d
    *(bytes<0>*)<sym> = t741;

    // 0x1423b0a0b: add edi, ecx
    *(bytes<0>*)<sym> = t742;

    // 0x1423b0a0d: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t743;

    // 0x1423b0a1d: cmp ebx, r12d
    *(bytes<0>*)<sym> = t744;

    // 0x1423b0a23: add esi, edx
    *(bytes<0>*)<sym> = t745;

    // 0x1423b0a25: neg esi
    *(bytes<0>*)<sym> = t746;

    // 0x1423b0a27: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t747;

    // 0x1423b0a4f: movzx ecx, r11b
    *(bytes<0>*)<sym> = t748;
    *(bytes<0>*)<sym> = t749;

    // 0x1423b0a93: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t750;
    *(uint8_t*)0x7fff001fed3e = t751;
    *(uint8_t*)0x7fff001fed3d = t752;
    *(uint8_t*)0x7fff001fed3c = t753;
    *(uint8_t*)0x7fff001fed3b = t754;
    *(uint8_t*)0x7fff001fed3a = t755;
    *(uint8_t*)0x7fff001fed39 = t756;
    *(uint64_t*)0x7fff001fed38 = v10774;

    // 0x1423b0ad8: or ebx, r13d
    *(bytes<0>*)<sym> = t757;

    // 0x1423b0adb: cmp rdi, r9
    *(bytes<0>*)<sym> = t758;

    // 0x1423b0ade: adc r8d, r13d
    *(bytes<0>*)<sym> = t759;

    // 0x1423b0ae4: cmp rdi, rdx
    *(bytes<0>*)<sym> = v10826;

    // 0x1423b0ae7: sbb r8d, ebx
    *(bytes<0>*)<sym> = t760;

    // 0x1423b0b3c: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t761;
    *(uint8_t*)0x7fff001fed36 = t762;
    *(uint8_t*)0x7fff001fed35 = t763;
    *(uint8_t*)0x7fff001fed34 = t764;
    *(uint8_t*)0x7fff001fed33 = t765;
    *(uint8_t*)0x7fff001fed32 = t766;
    *(uint8_t*)0x7fff001fed31 = t767;
    *(uint64_t*)0x7fff001fed30 = v11027;

    // 0x1423b0b5d: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v11062;

    // 0x1423b0b7c: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v11085;

    // 0x1423b0b93: add esi, edx
    *(bytes<0>*)<sym> = t768;

    // 0x1423b0b9b: and ecx, edx
    *(bytes<0>*)<sym> = t769;

    // 0x1423b0b9d: add ecx, ecx
    *(bytes<0>*)<sym> = t770;

    // 0x1423b0ba3: sub esi, edx
    *(bytes<0>*)<sym> = t771;

    // 0x1423b0bbb: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v11159;

    // 0x1423b0bcc: and ecx, edx
    *(bytes<0>*)<sym> = t772;

    // 0x1423b0bce: and esi, edx
    *(bytes<0>*)<sym> = t773;

    // 0x1423b0bdd: cmp ecx, eax
    *(bytes<0>*)<sym> = t774;

    // 0x1423b0bdf: adc edx, 0
    *(bytes<0>*)<sym> = t775;

    // 0x1423b0be2: cmp ecx, esi
    *(bytes<0>*)<sym> = t776;

    // 0x1423b0be4: sbb edx, 0
    *(bytes<0>*)<sym> = t777;

    // 0x1423b0c92: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x75;
    *(uint8_t*)0x7fff001fed16 = 0x5c;
    *(uint8_t*)0x7fff001fed15 = 0x7d;
    *(uint8_t*)0x7fff001fed14 = 0xce;
    *(uint8_t*)0x7fff001fed13 = 0x98;
    *(uint8_t*)0x7fff001fed12 = 0x9d;
    *(uint8_t*)0x7fff001fed11 = 0xb0;
    *(uint64_t*)0x7fff001fed10 = v11415;

    // 0x1423b0cf2: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t778;
    *(uint8_t*)0x7fff001fecee = t779;
    *(uint8_t*)0x7fff001feced = t780;
    *(uint8_t*)0x7fff001fecec = t781;
    *(uint8_t*)0x7fff001feceb = t782;
    *(uint8_t*)0x7fff001fecea = t783;
    *(uint8_t*)0x7fff001fece9 = t784;
    *(uint64_t*)0x7fff001fece8 = v11545;

    // 0x1423b0cfc: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t785;
    *(uint8_t*)0x7fff001fed26 = t786;
    *(uint8_t*)0x7fff001fed25 = t787;
    *(uint8_t*)0x7fff001fed24 = t788;
    *(uint8_t*)0x7fff001fed23 = t789;
    *(uint8_t*)0x7fff001fed22 = t790;
    *(uint8_t*)0x7fff001fed21 = t791;
    *(uint64_t*)0x7fff001fed20 = v11560;

    // 0x1423b0d1e: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x5c;
    *(uint8_t*)0x7fff001fed72 = 0x8b;
    *(uint8_t*)0x7fff001fed71 = 0xae;
    *(uint64_t*)0x7fff001fed70 = v11602;

    // 0x1423b0d25: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = 0xfd;
    *(uint8_t*)0x7fff001fec86 = 0xb6;
    *(uint8_t*)0x7fff001fec85 = 0x1c;
    *(uint8_t*)0x7fff001fec84 = 0x25;
    *(uint8_t*)0x7fff001fec83 = 0x3;
    *(uint8_t*)0x7fff001fec82 = 0x5b;
    *(uint8_t*)0x7fff001fec81 = 0xfe;
    *(uint64_t*)0x7fff001fec80 = v11444;

    // 0x1423b0d37: mov dword ptr [rbp - 0x88], r8d
    *(uint8_t*)0x7fff001fedab = 0x3;
    *(uint8_t*)0x7fff001fedaa = 0x5b;
    *(uint8_t*)0x7fff001feda9 = 0xc0;
    *(uint32_t*)0x7fff001feda8 = 0x35bc000;

    // 0x1423b0d4a: mov dword ptr [rbp - 0x6c], r10d
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x3e;
    *(uint8_t*)0x7fff001fedc4 = 0xf5;
    *(uint32_t*)0x7fff001fedc4 = 0x3ef5;

    // 0x1423b0d5c: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v11676;

    // 0x1423b0d60: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x6;
    *(uint8_t*)0x7fff001fed7e = 0xc6;
    *(uint8_t*)0x7fff001fed7d = 0x5d;
    *(uint8_t*)0x7fff001fed7c = 0x24;
    *(uint64_t*)0x7fff001fed78 = v11463;

    // 0x1423b0d93: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b0d9d: cmp sil, dil
    *(bytes<0>*)<sym> = 0xff;

    // 0x1423b0da5: cmp sil, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x1423b0dd9: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b0ddf: cmp esi, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b0e1d: mov dword ptr [rbp - 0x16c], eax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint32_t*)0x7fff001fecc4 = 0x0;

    // 0x1423b0e9f: mov dword ptr [rbp - 0x168], edx
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x1423b0eae: mov dword ptr [rbp - 0x164], edi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x8;
    *(uint32_t*)0x7fff001feccc = 0x8;

    // 0x1423b0ee3: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0xe1;
    *(uint8_t*)0x7fff001fec8a = 0xc4;
    *(uint8_t*)0x7fff001fec89 = 0x89;
    *(uint64_t*)0x7fff001fec88 = v12334;

    // 0x1423b0f06: mov dword ptr [rbp - 0x154], eax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint32_t*)0x7fff001fecdc = 0x0;

    // 0x1423b0f0f: mov dword ptr [rbp - 0x170], r8d
    *(uint8_t*)0x7fff001fecc3 = 0xe2;
    *(uint8_t*)0x7fff001fecc2 = 0x5d;
    *(uint8_t*)0x7fff001fecc1 = 0x99;
    *(uint8_t*)0x7fff001fecc0 = 0x19;
    *(uint32_t*)0x7fff001fecc0 = 0xe25d9919;

    // 0x1423b0f29: mov dword ptr [rbp - 0x5c], ecx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0xc;
    *(uint8_t*)0x7fff001fedd5 = 0xc8;
    *(uint8_t*)0x7fff001fedd4 = 0xc8;
    *(uint32_t*)0x7fff001fedd4 = 0xcc8c8;

    // 0x1423b0f30: mov dword ptr [rbp - 0x160], r13d
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint8_t*)0x7fff001fecd0 = 0x0;
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x1423b0f3a: mov dword ptr [rbp - 0x158], edx
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x1423b0f43: mov dword ptr [rbp - 0x15c], edi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x6;
    *(uint32_t*)0x7fff001fecd4 = 0x6;

    // 0x1423b0f58: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b0fc1: cmp dword ptr [rbp - 0x58], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b0fc9: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b0fd3: cmp eax, dword ptr [rbp - 0x154]
    *(bytes<0>*)<sym> = 0x1d9919;

    // 0x1423b1033: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0xcc000;

    // 0x1423b107d: cmp edx, r9d
    *(bytes<0>*)<sym> = 0xfff91010;

    // 0x1423b1083: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12886;

    // 0x1423b108b: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xfffd9919;

    // 0x1423b10f2: mov dword ptr [rbp - 0x1c], edx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x1423b10fa: mov dword ptr [rbp - 0x68], esi
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1423b1140: and dword ptr [rbp - 0x10], edx
    *(uint32_t*)0x7fff001fee20 = 0x115956;

    // 0x1423b1143: mov dword ptr [rbp - 0x90], r10d
    *(uint8_t*)0x7fff001feda3 = 0xf4;
    *(uint8_t*)0x7fff001feda2 = 0xb1;
    *(uint8_t*)0x7fff001feda1 = 0x56;
    *(uint32_t*)0x7fff001feda0 = 0xf4b15654;

    // 0x1423b1159: mov dword ptr [rbp - 0x64], r11d
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x2;
    *(uint8_t*)0x7fff001fedcd = 0xa0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x2a000;

    // 0x1423b1178: cmp eax, esi
    *(bytes<0>*)<sym> = 0xfffd6000;

    // 0x1423b117d: mov dword ptr [rbp - 0x60], edx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1423b1195: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x11;
    *(uint8_t*)0x7fff001fed79 = 0x56;
    *(uint32_t*)0x7fff001fed78 = 0x115654;

    // 0x1423b11a7: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x302;

    // 0x1423b11ae: cmp eax, edi
    *(bytes<0>*)<sym> = 0x1151d1;

    // 0x1423b11ff: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b122c: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b1233: cmp edx, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = 0xfff2a000;

    // 0x1423b1305: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x1e94000;

    // 0x1423b130b: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0xf49b0000;

    // 0x1423b1315: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v13940;

    // 0x1423b1319: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0xfff95d95;

    // 0x1423b135e: mov dword ptr [rbp - 4], r9d
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x80;
    *(uint32_t*)0x7fff001fee2c = 0x80;

    // 0x1423b1385: mov dword ptr [rbp - 0x58], r12d
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x80;

    // 0x1423b13cd: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x2e;

    // 0x1423b13dd: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0xfff80000;

    // 0x1423b141f: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b1450: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b1455: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x19;
    *(uint8_t*)0x7fff001fee21 = 0xfc;
    *(uint64_t*)0x7fff001fee20 = v14521;

    // 0x1423b145d: cmp ecx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x19fc80;

    // 0x1423b1484: lea edi, [r8 + rdx]
    *(bytes<0>*)<sym> = t792;

    // 0x1423b1488: add edi, ecx
    *(bytes<0>*)<sym> = t793;

    // 0x1423b148a: and ebx, edx
    *(bytes<0>*)<sym> = t794;

    // 0x1423b148f: add ebx, ebx
    *(bytes<0>*)<sym> = t795;

    // 0x1423b1494: sub edi, ebx
    *(bytes<0>*)<sym> = t796;

    // 0x1423b149b: and r8d, edx
    *(bytes<0>*)<sym> = t797;

    // 0x1423b149e: and edi, edx
    *(bytes<0>*)<sym> = t798;

    // 0x1423b14a8: cmp r9d, r8d
    *(bytes<0>*)<sym> = t799;

    // 0x1423b14c3: mov qword ptr [r11 + r9], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v14691;

    // 0x1423b14c7: add esi, edx
    *(bytes<0>*)<sym> = t800;

    // 0x1423b14c9: cmp r8d, edi
    *(bytes<0>*)<sym> = t801;

    // 0x1423b14cf: sbb r8d, 0
    *(bytes<0>*)<sym> = t802;

    // 0x1423b14dd: test esi, esi
    *(bytes<0>*)<sym> = v14706;

    // 0x1423b14e4: cmp esi, r8d
    *(bytes<0>*)<sym> = t803;

    // 0x1423b14f7: movzx edx, dl
    *(bytes<0>*)<sym> = t804;
    *(bytes<0>*)<sym> = t805;

    // 0x1423b166e: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t806;
    *(uint8_t*)0x7fff001fee46 = t807;
    *(uint8_t*)0x7fff001fee45 = t808;
    *(uint8_t*)0x7fff001fee44 = t809;
    *(uint8_t*)0x7fff001fee43 = t810;
    *(uint8_t*)0x7fff001fee42 = t811;
    *(uint8_t*)0x7fff001fee41 = t812;
    *(uint64_t*)0x7fff001fee40 = v15187;

    // 0x1423b1679: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t813;
    *(uint8_t*)0x7fff001fee4e = t814;
    *(uint8_t*)0x7fff001fee4d = t815;
    *(uint8_t*)0x7fff001fee4c = t816;
    *(uint8_t*)0x7fff001fee4b = t817;
    *(uint8_t*)0x7fff001fee4a = t818;
    *(uint8_t*)0x7fff001fee49 = t819;
    *(uint64_t*)0x7fff001fee48 = v15200;

    // 0x1423b1685: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t820;
    *(uint8_t*)0x7fff001fee76 = t821;
    *(uint8_t*)0x7fff001fee75 = t822;
    *(uint8_t*)0x7fff001fee74 = t823;
    *(uint8_t*)0x7fff001fee73 = t824;
    *(uint8_t*)0x7fff001fee72 = t825;
    *(uint8_t*)0x7fff001fee71 = t826;
    *(uint64_t*)0x7fff001fee70 = v15213;

    // 0x1423b1691: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t827;
    *(uint8_t*)0x7fff001fee96 = t828;
    *(uint8_t*)0x7fff001fee95 = t829;
    *(uint8_t*)0x7fff001fee94 = t830;
    *(uint8_t*)0x7fff001fee93 = t831;
    *(uint8_t*)0x7fff001fee92 = t832;
    *(uint8_t*)0x7fff001fee91 = t833;
    *(uint64_t*)0x7fff001fee90 = v15226;

    // 0x1423b169d: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t834;
    *(uint8_t*)0x7fff001fef2e = t835;
    *(uint8_t*)0x7fff001fef2d = t836;
    *(uint8_t*)0x7fff001fef2c = t837;
    *(uint8_t*)0x7fff001fef2b = t838;
    *(uint8_t*)0x7fff001fef2a = t839;
    *(uint8_t*)0x7fff001fef29 = t840;
    *(uint64_t*)0x7fff001fef28 = v15239;

    // 0x1423b16a5: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t841;
    *(uint8_t*)0x7fff001fef36 = t842;
    *(uint8_t*)0x7fff001fef35 = t843;
    *(uint8_t*)0x7fff001fef34 = t844;
    *(uint8_t*)0x7fff001fef33 = t845;
    *(uint8_t*)0x7fff001fef32 = t846;
    *(uint8_t*)0x7fff001fef31 = t847;
    *(uint64_t*)0x7fff001fef30 = v15053;

    // 0x1423b16ad: mov qword ptr [r12 + 0x108], rsi
    *(uint8_t*)0x7fff001fef4f = t848;
    *(uint8_t*)0x7fff001fef4e = t849;
    *(uint8_t*)0x7fff001fef4d = t850;
    *(uint8_t*)0x7fff001fef4c = t851;
    *(uint8_t*)0x7fff001fef4b = t852;
    *(uint8_t*)0x7fff001fef4a = t853;
    *(uint8_t*)0x7fff001fef49 = t854;
    *(uint64_t*)0x7fff001fef48 = v15161;

    // 0x1423b16bf: and esi, edx
    *(bytes<0>*)<sym> = t855;

    // 0x1423b1713: mov qword ptr [r12 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v15353;

    // 0x1423b1748: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t856;
    *(uint8_t*)0x7fff001fef96 = t857;
    *(uint8_t*)0x7fff001fef95 = t858;
    *(uint8_t*)0x7fff001fef94 = t859;
    *(uint8_t*)0x7fff001fef93 = t860;
    *(uint8_t*)0x7fff001fef92 = t861;
    *(uint8_t*)0x7fff001fef91 = t862;
    *(uint64_t*)0x7fff001fef90 = v15404;

    // 0x1423b186a: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t863;
    *(uint8_t*)0x7fff001fefb6 = t864;
    *(uint8_t*)0x7fff001fefb5 = t865;
    *(uint8_t*)0x7fff001fefb4 = t866;
    *(uint8_t*)0x7fff001fefb3 = t867;
    *(uint8_t*)0x7fff001fefb2 = t868;
    *(uint8_t*)0x7fff001fefb1 = t869;
    *(uint64_t*)0x7fff001fefb0 = v15752;

    // 0x1423b18ea: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t870;
    *(uint8_t*)0x7fff001fefde = t871;
    *(uint8_t*)0x7fff001fefdd = t872;
    *(uint8_t*)0x7fff001fefdc = t873;
    *(uint8_t*)0x7fff001fefdb = t874;
    *(uint8_t*)0x7fff001fefda = t875;
    *(uint8_t*)0x7fff001fefd9 = t876;
    *(uint64_t*)0x7fff001fefd8 = v15891;

    // 0x1423b192f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v15946;

    // 0x1423b1974: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v16001;

    // 0x1423b19c3: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v16072;

    // 0x1403ec52a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xc5;
    *(uint64_t*)0x7fff001fee38 = 0x1403ec52f;

    // 0x1403ec537: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xc5;
    *(uint64_t*)0x7fff001feff8 = 0x1403ec53b;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t877;
    *(uint8_t*)0x7fff001feff6 = t878;
    *(uint8_t*)0x7fff001feff5 = t879;
    *(uint8_t*)0x7fff001feff4 = t880;
    *(uint8_t*)0x7fff001feff3 = t881;
    *(uint8_t*)0x7fff001feff2 = t882;
    *(uint8_t*)0x7fff001feff1 = t883;
    *(uint64_t*)0x7fff001feff0 = v16351;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t884;
    *(uint8_t*)0x7fff001fefee = t885;
    *(uint8_t*)0x7fff001fefed = t886;
    *(uint8_t*)0x7fff001fefec = t887;
    *(uint8_t*)0x7fff001fefeb = t888;
    *(uint8_t*)0x7fff001fefea = t889;
    *(uint8_t*)0x7fff001fefe9 = t890;
    *(uint64_t*)0x7fff001fefe8 = v16359;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t891;
    *(uint8_t*)0x7fff001fefe6 = t892;
    *(uint8_t*)0x7fff001fefe5 = t893;
    *(uint8_t*)0x7fff001fefe4 = t894;
    *(uint8_t*)0x7fff001fefe3 = t895;
    *(uint8_t*)0x7fff001fefe2 = t896;
    *(uint8_t*)0x7fff001fefe1 = t897;
    *(uint64_t*)0x7fff001fefe0 = v16391;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t898;
    *(uint8_t*)0x7fff001fefde = t899;
    *(uint8_t*)0x7fff001fefdd = t900;
    *(uint8_t*)0x7fff001fefdc = t901;
    *(uint8_t*)0x7fff001fefdb = t902;
    *(uint8_t*)0x7fff001fefda = t903;
    *(uint8_t*)0x7fff001fefd9 = t904;
    *(uint64_t*)0x7fff001fefd8 = v16389;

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
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t910;
    *(uint8_t*)0x0 = t910;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t911;
    *(uint8_t*)0x0 = t911;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t912;
    *(uint8_t*)0x0 = t912;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t913;
    *(uint8_t*)0x0 = t913;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t914;
    *(uint8_t*)0x0 = t914;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t915;
    *(uint8_t*)0x0 = t915;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t916;
    *(uint8_t*)0x0 = t916;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t917;
    *(uint8_t*)0x0 = t917;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t918;
    *(uint8_t*)0x0 = t918;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t919;
    *(uint8_t*)0x0 = t919;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t920;
    *(uint8_t*)0x0 = t920;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t921;
    *(uint8_t*)0x0 = t921;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t922;
    *(uint8_t*)0x0 = t922;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t923;
    *(uint8_t*)0x0 = t923;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t924;
    *(uint8_t*)0x0 = t924;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t925;
    *(uint8_t*)0x0 = t925;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t926;
    *(uint8_t*)0x0 = t926;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t934;
    *(uint8_t*)0x0 = t934;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t939;
    *(uint8_t*)0x0 = t939;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t940;
    *(uint8_t*)0x0 = t940;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t941;
    *(uint8_t*)0x0 = t941;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;
```
