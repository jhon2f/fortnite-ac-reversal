# Devirtualized pseudocode — chain driver_14042c930

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042c930` |
| seed | `0x5a919228170e2dec` |
| insns_emulated | `4000` |
| expected_insns | `1551` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe05382b7319b0b6d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1468 |
| raw mem_writes | 6192 |
| stmts after lifting | 3014 |
| constant-only writes before fold | 1455 |
| constant-only writes after fold  | 1455 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 931 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.10 |

## Final register state (meta.final_regs)

```
   rax = 0x502f5d5772a6abb8
   rcx = 0x5fa61ed0fc3bd3a1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe05382b7319b0b6f
```

## CSE common sub-expressions

```
    t1 = (v3477 ^ v3475)
    t2 = (v3479 * v3475)
    t3 = (v3490 >> 0x3c)
    t4 = (v3499 >> 0x20)
    t5 = (v3501 >> (zext<64>(extract<7:0>(v3492)) & 0x3f))
    t6 = (v3517 ^ v3515)
    t7 = (v3519 * v3515)
    t8 = (v3530 >> 0x3c)
    t9 = (v3539 >> 0x20)
   t10 = (v3541 >> (zext<64>(extract<7:0>(v3532)) & 0x3f))
   t11 = (v3508 ^ v3486)
   t12 = (v3555 * v3475)
   t13 = (v3548 ^ v3526)
   t14 = (v3566 * v3515)
   t15 = (v3562 ^ v3573)
   t16 = (v3584 ^ v3136)
   t17 = (v3586 * v3136)
   t18 = (v3597 >> 0x3c)
   t19 = (v3606 >> 0x20)
   t20 = (v3608 >> (zext<64>(extract<7:0>(v3599)) & 0x3f))
   t21 = (v3622 + v3577)
   t22 = (v3615 ^ v3593)
   t23 = (v3632 * v3136)
   t24 = (v3639 ^ v3573)
   t25 = (v3650 ^ v3643)
   t26 = (v3661 ^ v3659)
   t27 = (v3674 * v3659)
   t28 = (v3685 >> 0x3c)
   t29 = (v3694 >> 0x20)
   t30 = (v3696 >> (zext<64>(extract<7:0>(v3687)) & 0x3f))
   t31 = (v3703 ^ v3681)
   t32 = (v3710 * v3659)
   t33 = (v3717 ^ v3573)
   t34 = (v3728 ^ v3721)
   t35 = (v3730 | v3652)
   t36 = concat(0x0, ((v3764 == 1) ? 0x1 : 0x0))
   t37 = (v3770 ^ v3768)
   t38 = (v3772 * v3768)
   t39 = (v3783 >> 0x3c)
   t40 = (v3792 >> 0x20)
   t41 = (v3794 >> (zext<64>(extract<7:0>(v3785)) & 0x3f))
   t42 = (v3801 ^ v3779)
   t43 = (v3808 * v3768)
   t44 = (v3815 ^ v3573)
   t45 = concat(0x0, ((v3834 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3840)
   t47 = (v3624 * v3841)
   t48 = (v3902 ^ v3900)
   t49 = (v3904 * v3900)
   t50 = (v3915 >> 0x3c)
   t51 = (v3924 >> 0x20)
   t52 = (v3926 >> (zext<64>(extract<7:0>(v3917)) & 0x3f))
   t53 = (v3942 ^ v3940)
   t54 = (v3944 * v3940)
   t55 = (v3955 >> 0x3c)
   t56 = (v3964 >> 0x20)
   t57 = (v3966 >> (zext<64>(extract<7:0>(v3957)) & 0x3f))
   t58 = (v3933 ^ v3911)
   t59 = (v3980 * v3900)
   t60 = (v3973 ^ v3951)
   t61 = (v3991 * v3940)
   t62 = (v3998 ^ v3987)
   t63 = (v4009 ^ v4002)
   t64 = (v4022 ^ v4018)
   t65 = (v4024 * v4018)
   t66 = (v4035 >> 0x3c)
   t67 = (v4044 >> 0x20)
   t68 = (v4046 >> (zext<64>(extract<7:0>(v4037)) & 0x3f))
   t69 = (v4053 ^ v4031)
   t70 = (v4060 * v4018)
   t71 = (v4067 ^ v3987)
   t72 = (v4078 ^ v4071)
   t73 = (v4109 - v3859)
   t74 = (v4080 | v4011)
   t75 = concat(extract<63:8>(v4011), ((v4128 == 1) ? 0x1 : 0x0))
   t76 = (v4145 ^ v4143)
   t77 = (v4160 * v4143)
   t78 = (v4171 >> 0x3c)
   t79 = (v4180 >> 0x20)
   t80 = (v4182 >> (zext<64>(extract<7:0>(v4173)) & 0x3f))
   t81 = (v4189 ^ v4167)
   t82 = (v4196 * v4143)
   t83 = (v4203 ^ v3987)
   t84 = (v4221 ^ v4214)
   t85 = concat(0x0, ((v4228 == 1) ? 0x1 : 0x0))
   t86 = (v4269 ^ v4267)
   t87 = (v4271 * v4267)
   t88 = (v4282 >> 0x3c)
   t89 = (v4291 >> 0x20)
   t90 = (v4293 >> (zext<64>(extract<7:0>(v4284)) & 0x3f))
   t91 = (v4300 ^ v4278)
   t92 = (v4307 * v4267)
   t93 = (v4314 ^ v3987)
   t94 = (v4318 - v4325)
   t95 = (v4341 + v4333)
   t96 = (v4659 - v4355)
   t97 = (v4802 - v4661)
   t98 = (v4879 + v4825)
   t99 = (v5059 - v5040)
  t100 = (v5040 + v5069)
  t101 = concat(extract<63:8>(v4214), 0x0)
  t102 = (v5363 - v4661)
  t103 = (v5402 + v5394)
  t104 = (v5448 & v5450)
  t105 = (v5452 + v5452)
  t106 = (v5450 + v5467)
  t107 = (v5469 - v5459)
  t108 = (v5471 & v5481)
  t109 = (v5490 >> 0x24)
  t110 = (v5499 >> 0x23)
  t111 = zext<?>(v5508)
  t112 = zext<?>(v5524)
  t113 = (v5473 & v5481)
  t114 = zext<?>(v5548)
  t115 = zext<?>(v5557)
  t116 = (v5558 << 0x24)
  t117 = (v5566 | v5533)
  t118 = (v5598 - v5573)
  t119 = zext<?>(v5639)
  t120 = zext<?>(v5642)
  t121 = zext<?>(v5650)
  t122 = zext<?>(v5659)
  t123 = zext<?>(v5664)
  t124 = zext<?>(v5672)
  t125 = zext<?>(v5681)
  t126 = zext<?>(v5690)
  t127 = zext<?>(v5699)
  t128 = (v5707 >> 0x1e)
  t129 = (v5716 >> 0x1d)
  t130 = zext<?>(v5725)
  t131 = concat(0x0, ((v5742 == 1) ? 0x1 : 0x0))
  t132 = concat(0x0, (((~(v5759) & ~(v5763)) == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v5767)
  t134 = zext<?>(v5778)
  t135 = zext<?>(v5783)
  t136 = zext<?>(v5791)
  t137 = zext<?>(v5800)
  t138 = zext<?>(v5809)
  t139 = (v5801 << 0x1e)
  t140 = (v5700 | v5817)
  t141 = (v5450 >> 0x3c)
  t142 = concat(extract<63:8>(v5817), ((v5843 == 1) ? 0x1 : 0x0))
  t143 = concat(0x0, (((v5742 == 1) ? 0x1 : 0x0) & ((v5843 == 1) ? 0x1 : 0x0)))
  t144 = concat(extract<63:8>(v5768), ((v5856 == 1) ? 0x1 : 0x0))
  t145 = concat(extract<63:8>(v5768), (((v5856 == 1) ? 0x1 : 0x0) | (((v5742 == 1) ? 0x1 : 0x0) & ((v5843 == 1) ? 0x1 : 0x0))))
  t146 = concat(extract<63:8>(v5817), (((~(v5873) & ~(v5877)) == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v5881)
  t148 = zext<?>(v5889)
  t149 = concat(extract<63:8>(v5784), ((v5903 == 1) ? 0x1 : 0x0))
  t150 = concat(extract<63:8>(v5768), ((((v5856 == 1) ? 0x1 : 0x0) | (((v5742 == 1) ? 0x1 : 0x0) & ((v5843 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5831)))
  t151 = concat(0x0, ((((~(v5759) & ~(v5763)) == 1) ? 0x1 : 0x0) & ((v5903 == 1) ? 0x1 : 0x0)))
  t152 = concat(0x0, (((((~(v5759) & ~(v5763)) == 1) ? 0x1 : 0x0) & ((v5903 == 1) ? 0x1 : 0x0)) | (((~(v5873) & ~(v5877)) == 1) ? 0x1 : 0x0)))
  t153 = concat(extract<63:8>(v5768), (((((v5856 == 1) ? 0x1 : 0x0) | (((v5742 == 1) ? 0x1 : 0x0) & ((v5843 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5831)) - (((((~(v5759) & ~(v5763)) == 1) ? 0x1 : 0x0) & ((v5903 == 1) ? 0x1 : 0x0)) | (((~(v5873) & ~(v5877)) == 1) ? 0x1 : 0x0))))
  t154 = (v5937 & v5824)
  t155 = concat(extract<63:8>(v5768), ((((((v5856 == 1) ? 0x1 : 0x0) | (((v5742 == 1) ? 0x1 : 0x0) & ((v5843 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5831)) - (((((~(v5759) & ~(v5763)) == 1) ? 0x1 : 0x0) & ((v5903 == 1) ? 0x1 : 0x0)) | (((~(v5873) & ~(v5877)) == 1) ? 0x1 : 0x0))) + 0x8))
  t156 = zext<?>(v5955)
  t157 = (v5956 << 0x3c)
  t158 = (v5939 - v5573)
  t159 = (v5965 + v5958)
  t160 = (v5973 - v5981)
  t161 = (v5981 + v5573)
  t162 = (v6022 & v5216)
  t163 = (v6030 - v6037)
  t164 = (v6151 - v5229)
  t165 = (v6170 | v4123)
  t166 = concat(extract<63:8>(v6003), ((v6177 == 0) ? 0x1 : 0x0))
  t167 = concat(extract<63:8>(v6003), (((v6177 == 0) ? 0x1 : 0x0) | 0x1))
  t168 = concat(extract<63:8>(v6003), ((((v6177 == 0) ? 0x1 : 0x0) | 0x1) & 0x15))
  t169 = (v6254 * v6262)
  t170 = (v6268 + v6264)
  t171 = (v6290 + v6282)
  t172 = zext<?>(v6316)
  t173 = (v6326 * v6153)
  t174 = (v6333 + v5229)
  t175 = (v6384 >> 0x3)
  t176 = (v6403 + v6395)
  t177 = (v6395 + v6386)
  t178 = (v6386 - v6382)
  t179 = (v6413 - v6433)
  t180 = (v6456 - v5573)
  t181 = (v6466 + v5573)
  t182 = (v6433 + v6360)
  t183 = (v6516 + v6508)
  t184 = (v6619 + v6611)
  t185 = (v6635 * v6633)
  t186 = (v6633 + v6641)
  t187 = (v6669 + v6661)
  t188 = (v6637 + v3406)
  t189 = (v6731 + v6723)
  t190 = (v6733 + v5429)
  t191 = (v7456 ^ v7454)
  t192 = (v7458 * v7454)
  t193 = (v7469 >> 0x3c)
  t194 = (v7478 >> 0x20)
  t195 = (v7480 >> (zext<64>(extract<7:0>(v7471)) & 0x3f))
  t196 = (v7496 ^ v7494)
  t197 = (v7498 * v7494)
  t198 = (v7509 >> 0x3c)
  t199 = (v7518 >> 0x20)
  t200 = (v7520 >> (zext<64>(extract<7:0>(v7511)) & 0x3f))
  t201 = (v7487 ^ v7465)
  t202 = (v7534 * v7454)
  t203 = (v7527 ^ v7505)
  t204 = (v7545 * v7494)
  t205 = (v7541 ^ v7552)
  t206 = (v7563 ^ v7115)
  t207 = (v7565 * v7115)
  t208 = (v7576 >> 0x3c)
  t209 = (v7585 >> 0x20)
  t210 = (v7587 >> (zext<64>(extract<7:0>(v7578)) & 0x3f))
  t211 = (v7601 + v7556)
  t212 = (v7594 ^ v7572)
  t213 = (v7611 * v7115)
  t214 = (v7618 ^ v7552)
  t215 = (v7629 ^ v7622)
  t216 = (v7640 ^ v7638)
  t217 = (v7653 * v7638)
  t218 = (v7664 >> 0x3c)
  t219 = (v7673 >> 0x20)
  t220 = (v7675 >> (zext<64>(extract<7:0>(v7666)) & 0x3f))
  t221 = (v7682 ^ v7660)
  t222 = (v7689 * v7638)
  t223 = (v7696 ^ v7552)
  t224 = (v7707 ^ v7700)
  t225 = (v7709 | v7631)
  t226 = concat(0x0, ((v7743 == 1) ? 0x1 : 0x0))
  t227 = (v7749 ^ v7747)
  t228 = (v7751 * v7747)
  t229 = (v7762 >> 0x3c)
  t230 = (v7771 >> 0x20)
  t231 = (v7773 >> (zext<64>(extract<7:0>(v7764)) & 0x3f))
  t232 = (v7780 ^ v7758)
  t233 = (v7787 * v7747)
  t234 = (v7794 ^ v7552)
  t235 = concat(0x0, ((v7813 == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v7819)
  t237 = (v7603 * v7820)
  t238 = (v7881 ^ v7879)
  t239 = (v7883 * v7879)
  t240 = (v7894 >> 0x3c)
  t241 = (v7903 >> 0x20)
  t242 = (v7905 >> (zext<64>(extract<7:0>(v7896)) & 0x3f))
  t243 = (v7921 ^ v7919)
  t244 = (v7923 * v7919)
  t245 = (v7934 >> 0x3c)
  t246 = (v7943 >> 0x20)
  t247 = (v7945 >> (zext<64>(extract<7:0>(v7936)) & 0x3f))
  t248 = (v7912 ^ v7890)
  t249 = (v7959 * v7879)
  t250 = (v7952 ^ v7930)
  t251 = (v7970 * v7919)
  t252 = (v7977 ^ v7966)
  t253 = (v7988 ^ v7981)
  t254 = (v8001 ^ v7997)
  t255 = (v8003 * v7997)
  t256 = (v8014 >> 0x3c)
  t257 = (v8023 >> 0x20)
  t258 = (v8025 >> (zext<64>(extract<7:0>(v8016)) & 0x3f))
  t259 = (v8032 ^ v8010)
  t260 = (v8039 * v7997)
  t261 = (v8046 ^ v7966)
  t262 = (v8057 ^ v8050)
  t263 = (v8088 - v7838)
  t264 = (v8059 | v7990)
  t265 = concat(extract<63:8>(v7990), ((v8107 == 1) ? 0x1 : 0x0))
  t266 = (v8124 ^ v8122)
  t267 = (v8139 * v8122)
  t268 = (v8150 >> 0x3c)
  t269 = (v8159 >> 0x20)
  t270 = (v8161 >> (zext<64>(extract<7:0>(v8152)) & 0x3f))
  t271 = (v8168 ^ v8146)
  t272 = (v8175 * v8122)
  t273 = concat(0x0, (0x1 & ((v8107 == 1) ? 0x1 : 0x0)))
  t274 = (v8182 ^ v7966)
  t275 = (v8200 ^ v8193)
  t276 = concat(0x0, ((v8207 == 1) ? 0x1 : 0x0))
  t277 = zext<?>(v8225)
  t278 = zext<?>(v8228)
  t279 = (v8251 ^ v8249)
  t280 = (v8253 * v8249)
  t281 = (v8264 >> 0x3c)
  t282 = (v8273 >> 0x20)
  t283 = (v8275 >> (zext<64>(extract<7:0>(v8266)) & 0x3f))
  t284 = (v8282 ^ v8260)
  t285 = (v8289 * v8249)
  t286 = (v8296 ^ v7966)
  t287 = (v8098 + v7838)
  t288 = (v8300 - v8307)
  t289 = (v8323 + v8315)
  t290 = (v8325 * v8236)
  t291 = (v8333 + v8307)
  t292 = (v8641 - v8337)
  t293 = (v8784 - v8643)
  t294 = (v8786 - v8666)
  t295 = (v8861 + v8807)
  t296 = (v8666 + v9016)
  t297 = (v9020 + v8794)
  t298 = (v9041 - v9022)
  t299 = (v9022 + v9051)
  t300 = (v9064 + v9085)
  t301 = concat(extract<63:8>(v8193), 0x0)
  t302 = (v9345 - v8643)
  t303 = (v9352 - v8666)
  t304 = (v9360 - v9016)
  t305 = (v9368 - v9085)
  t306 = (v9384 + v9376)
  t307 = (v9430 & v9432)
  t308 = (v9434 + v9434)
  t309 = (v9432 + v9449)
  t310 = (v9451 - v9441)
  t311 = (v9453 & v9463)
  t312 = (v9472 >> 0x24)
  t313 = (v9481 >> 0x23)
  t314 = zext<?>(v9490)
  t315 = zext<?>(v9506)
  t316 = (v9455 & v9463)
  t317 = zext<?>(v9530)
  t318 = zext<?>(v9539)
  t319 = (v9540 << 0x24)
  t320 = (v9548 | v9515)
  t321 = (v9580 - v9555)
  t322 = zext<?>(v9621)
  t323 = zext<?>(v9624)
  t324 = zext<?>(v9632)
  t325 = zext<?>(v9641)
  t326 = zext<?>(v9646)
  t327 = zext<?>(v9654)
  t328 = zext<?>(v9663)
  t329 = zext<?>(v9672)
  t330 = zext<?>(v9681)
  t331 = (v9689 >> 0x1e)
  t332 = (v9698 >> 0x1d)
  t333 = zext<?>(v9707)
  t334 = concat(0x0, ((v9724 == 1) ? 0x1 : 0x0))
  t335 = concat(0x0, (((~(v9741) & ~(v9745)) == 1) ? 0x1 : 0x0))
  t336 = zext<?>(v9749)
  t337 = zext<?>(v9760)
  t338 = zext<?>(v9765)
  t339 = zext<?>(v9773)
  t340 = zext<?>(v9782)
  t341 = zext<?>(v9791)
  t342 = (v9783 << 0x1e)
  t343 = (v9682 | v9799)
  t344 = (v9432 >> 0x3c)
  t345 = concat(extract<63:8>(v9799), ((v9825 == 1) ? 0x1 : 0x0))
  t346 = concat(0x0, (((v9724 == 1) ? 0x1 : 0x0) & ((v9825 == 1) ? 0x1 : 0x0)))
  t347 = concat(extract<63:8>(v9750), ((v9838 == 1) ? 0x1 : 0x0))
  t348 = concat(extract<63:8>(v9750), (((v9838 == 1) ? 0x1 : 0x0) | (((v9724 == 1) ? 0x1 : 0x0) & ((v9825 == 1) ? 0x1 : 0x0))))
  t349 = concat(extract<63:8>(v9799), (((~(v9855) & ~(v9859)) == 1) ? 0x1 : 0x0))
  t350 = zext<?>(v9863)
  t351 = zext<?>(v9871)
  t352 = concat(extract<63:8>(v9766), ((v9885 == 1) ? 0x1 : 0x0))
  t353 = concat(extract<63:8>(v9750), ((((v9838 == 1) ? 0x1 : 0x0) | (((v9724 == 1) ? 0x1 : 0x0) & ((v9825 == 1) ? 0x1 : 0x0))) + extract<7:0>(v9813)))
  t354 = concat(0x0, ((((~(v9741) & ~(v9745)) == 1) ? 0x1 : 0x0) & ((v9885 == 1) ? 0x1 : 0x0)))
  t355 = concat(0x0, (((((~(v9741) & ~(v9745)) == 1) ? 0x1 : 0x0) & ((v9885 == 1) ? 0x1 : 0x0)) | (((~(v9855) & ~(v9859)) == 1) ? 0x1 : 0x0)))
  t356 = concat(extract<63:8>(v9750), (((((v9838 == 1) ? 0x1 : 0x0) | (((v9724 == 1) ? 0x1 : 0x0) & ((v9825 == 1) ? 0x1 : 0x0))) + extract<7:0>(v9813)) - (((((~(v9741) & ~(v9745)) == 1) ? 0x1 : 0x0) & ((v9885 == 1) ? 0x1 : 0x0)) | (((~(v9855) & ~(v9859)) == 1) ? 0x1 : 0x0))))
  t357 = (v9919 & v9806)
  t358 = concat(extract<63:8>(v9750), ((((((v9838 == 1) ? 0x1 : 0x0) | (((v9724 == 1) ? 0x1 : 0x0) & ((v9825 == 1) ? 0x1 : 0x0))) + extract<7:0>(v9813)) - (((((~(v9741) & ~(v9745)) == 1) ? 0x1 : 0x0) & ((v9885 == 1) ? 0x1 : 0x0)) | (((~(v9855) & ~(v9859)) == 1) ? 0x1 : 0x0))) + 0x8))
  t359 = zext<?>(v9937)
  t360 = (v9938 << 0x3c)
  t361 = (v9921 - v9555)
  t362 = (v9947 + v9940)
  t363 = (v9955 - v9963)
  t364 = (v9963 + v9555)
  t365 = (v9981 + v9973)
  t366 = (v10004 & v9198)
  t367 = (v10012 - v10019)
  t368 = (v10029 + v10019)
  t369 = (v10051 | v7820)
  t370 = (v10053 | v10060)
  t371 = (v10062 | v8697)
  t372 = (v10069 | v10076)
  t373 = (v10133 - v9211)
  t374 = (v10152 | v8102)
  t375 = concat(extract<63:8>(v9985), ((v10159 == 0) ? 0x1 : 0x0))
  t376 = concat(extract<63:8>(v9985), (((v10159 == 0) ? 0x1 : 0x0) & 0x1c))
  t377 = (v10225 | v10060)
  t378 = (v10236 * v10244)
  t379 = (v10250 + v10246)
  t380 = (v10252 * v10227)
  t381 = (v10246 - v10260)
  t382 = (v10272 + v10264)
  t383 = zext<?>(v10298)
  t384 = (v10290 | v10299)
  t385 = (v10301 | v9612)
  t386 = (v10308 * v10135)
  t387 = (v10315 + v9211)
  t388 = (v10366 >> 0x3b)
  t389 = (v10385 + v10377)
  t390 = (v10377 + v10368)
  t391 = (v10368 - v10364)
  t392 = (v10395 - v10415)
  t393 = (v10438 - v9555)
  t394 = (v10448 + v9555)
  t395 = (v10411 + v10364)
  t396 = (v10415 + v10342)
  t397 = (v10498 + v10490)
  t398 = (v10500 + v10427)
  t399 = (v10527 + v10529)
  t400 = (v10531 + v8766)
  t401 = (v10551 + v10547)
  t402 = (v10572 + v10529)
  t403 = (v10264 - v10284)
  t404 = (v10601 + v10593)
  t405 = (v10617 * v10615)
  t406 = (v10593 - v10611)
  t407 = (v10615 + v10623)
  t408 = (v10623 - v10639)
  t409 = (v10651 + v10643)
  t410 = (v10619 + v7385)
  t411 = (v10665 + v10260)
  t412 = (v10673 + v10284)
  t413 = (v10681 + v10611)
  t414 = (v10689 + v10639)
  t415 = (v10713 + v10705)
  t416 = (v10715 + v9411)
  t417 = (v10839 * v10837)
  t418 = (v10845 >> 0x20)
  t419 = (v10854 >> 0x3c)
  t420 = (v10847 >> (zext<64>(extract<7:0>(v10856)) & 0x3f))
  t421 = (v10863 ^ v10841)
  t422 = (v10870 * v10837)
  t423 = (v10877 ^ v10835)
  t424 = (v10813 << 0x3b)
  t425 = (v10888 | v10763)
  t426 = (v10902 * v10881)
  t427 = (v10908 ^ v10835)
  t428 = (v10910 ^ v10904)
  t429 = (v10924 * v10881)
  t430 = (v10930 - v10926)
  t431 = extract<63:56>(v2048)
  t432 = extract<55:48>(v2048)
  t433 = extract<47:40>(v2048)
  t434 = extract<39:32>(v2048)
  t435 = extract<31:24>(v2048)
  t436 = extract<23:16>(v2048)
  t437 = extract<15:8>(v2048)
  t438 = extract<63:56>(v2050)
  t439 = extract<55:48>(v2050)
  t440 = extract<47:40>(v2050)
  t441 = extract<39:32>(v2050)
  t442 = extract<31:24>(v2050)
  t443 = extract<23:16>(v2050)
  t444 = extract<15:8>(v2050)
  t445 = extract<63:56>(v2054)
  t446 = extract<55:48>(v2054)
  t447 = extract<47:40>(v2054)
  t448 = extract<39:32>(v2054)
  t449 = extract<31:24>(v2054)
  t450 = extract<23:16>(v2054)
  t451 = extract<15:8>(v2054)
  t452 = extract<63:56>(v2058)
  t453 = extract<55:48>(v2058)
  t454 = extract<47:40>(v2058)
  t455 = extract<39:32>(v2058)
  t456 = extract<31:24>(v2058)
  t457 = extract<23:16>(v2058)
  t458 = extract<15:8>(v2058)
  t459 = extract<63:56>(v2056)
  t460 = extract<55:48>(v2056)
  t461 = extract<47:40>(v2056)
  t462 = extract<39:32>(v2056)
  t463 = extract<31:24>(v2056)
  t464 = extract<23:16>(v2056)
  t465 = extract<15:8>(v2056)
  t466 = extract<63:56>(v2051)
  t467 = extract<55:48>(v2051)
  t468 = extract<47:40>(v2051)
  t469 = extract<39:32>(v2051)
  t470 = extract<31:24>(v2051)
  t471 = extract<23:16>(v2051)
  t472 = extract<15:8>(v2051)
  t473 = extract<63:56>(v2053)
  t474 = extract<55:48>(v2053)
  t475 = extract<47:40>(v2053)
  t476 = extract<39:32>(v2053)
  t477 = extract<31:24>(v2053)
  t478 = extract<23:16>(v2053)
  t479 = extract<15:8>(v2053)
  t480 = extract<63:56>(v2055)
  t481 = extract<55:48>(v2055)
  t482 = extract<47:40>(v2055)
  t483 = extract<39:32>(v2055)
  t484 = extract<31:24>(v2055)
  t485 = extract<23:16>(v2055)
  t486 = extract<15:8>(v2055)
  t487 = extract<63:56>(v2057)
  t488 = extract<55:48>(v2057)
  t489 = extract<47:40>(v2057)
  t490 = extract<39:32>(v2057)
  t491 = extract<31:24>(v2057)
  t492 = extract<23:16>(v2057)
  t493 = extract<15:8>(v2057)
  t494 = extract<63:56>(v2403)
  t495 = extract<55:48>(v2403)
  t496 = extract<47:40>(v2403)
  t497 = extract<39:32>(v2403)
  t498 = extract<31:24>(v2403)
  t499 = extract<23:16>(v2403)
  t500 = extract<15:8>(v2403)
  t501 = extract<63:56>(v2059)
  t502 = extract<55:48>(v2059)
  t503 = extract<47:40>(v2059)
  t504 = extract<39:32>(v2059)
  t505 = extract<31:24>(v2059)
  t506 = extract<23:16>(v2059)
  t507 = extract<15:8>(v2059)
  t508 = extract<63:56>(v2049)
  t509 = extract<55:48>(v2049)
  t510 = extract<47:40>(v2049)
  t511 = extract<39:32>(v2049)
  t512 = extract<31:24>(v2049)
  t513 = extract<23:16>(v2049)
  t514 = extract<15:8>(v2049)
  t515 = extract<63:56>(v3473)
  t516 = extract<55:48>(v3473)
  t517 = extract<47:40>(v3473)
  t518 = extract<39:32>(v3473)
  t519 = extract<31:24>(v3473)
  t520 = extract<23:16>(v3473)
  t521 = extract<15:8>(v3473)
  t522 = (v3819 - v3826)
  t523 = (extract<31:0>(v3838) & extract<31:0>(v3766))
  t524 = extract<63:56>(v3841)
  t525 = extract<55:48>(v3841)
  t526 = extract<47:40>(v3841)
  t527 = extract<39:32>(v3841)
  t528 = extract<31:24>(v3840)
  t529 = extract<23:16>(v3840)
  t530 = extract<15:8>(v3840)
  t531 = extract<63:56>(v4123)
  t532 = extract<55:48>(v4123)
  t533 = extract<47:40>(v4123)
  t534 = extract<39:32>(v4123)
  t535 = extract<31:24>(v4123)
  t536 = extract<23:16>(v4123)
  t537 = extract<15:8>(v4123)
  t538 = extract<63:56>(v4020)
  t539 = extract<55:48>(v4020)
  t540 = extract<47:40>(v4020)
  t541 = extract<39:32>(v4020)
  t542 = extract<31:24>(v4020)
  t543 = extract<23:16>(v4020)
  t544 = extract<15:8>(v4020)
  t545 = extract<63:56>(v4223)
  t546 = extract<55:48>(v4223)
  t547 = extract<47:40>(v4223)
  t548 = extract<39:32>(v4223)
  t549 = extract<31:24>(v4223)
  t550 = extract<23:16>(v4223)
  t551 = extract<15:8>(v4223)
  t552 = extract<63:56>(v4661)
  t553 = extract<55:48>(v4661)
  t554 = extract<47:40>(v4661)
  t555 = extract<39:32>(v4661)
  t556 = extract<31:24>(v4661)
  t557 = extract<23:16>(v4661)
  t558 = extract<15:8>(v4661)
  t559 = extract<63:56>(v5164)
  t560 = extract<55:48>(v5164)
  t561 = extract<47:40>(v5164)
  t562 = extract<39:32>(v5164)
  t563 = extract<31:24>(v5164)
  t564 = extract<23:16>(v5164)
  t565 = extract<15:8>(v5164)
  t566 = extract<63:56>(v5177)
  t567 = extract<55:48>(v5177)
  t568 = extract<47:40>(v5177)
  t569 = extract<39:32>(v5177)
  t570 = extract<31:24>(v5177)
  t571 = extract<23:16>(v5177)
  t572 = extract<15:8>(v5177)
  t573 = extract<63:56>(v5190)
  t574 = extract<55:48>(v5190)
  t575 = extract<47:40>(v5190)
  t576 = extract<39:32>(v5190)
  t577 = extract<31:24>(v5190)
  t578 = extract<23:16>(v5190)
  t579 = extract<15:8>(v5190)
  t580 = extract<63:56>(v5203)
  t581 = extract<55:48>(v5203)
  t582 = extract<47:40>(v5203)
  t583 = extract<39:32>(v5203)
  t584 = extract<31:24>(v5203)
  t585 = extract<23:16>(v5203)
  t586 = extract<15:8>(v5203)
  t587 = extract<63:56>(v5216)
  t588 = extract<55:48>(v5216)
  t589 = extract<47:40>(v5216)
  t590 = extract<39:32>(v5216)
  t591 = extract<31:24>(v5216)
  t592 = extract<23:16>(v5216)
  t593 = extract<15:8>(v5216)
  t594 = extract<63:56>(v5429)
  t595 = extract<55:48>(v5429)
  t596 = extract<47:40>(v5429)
  t597 = extract<39:32>(v5429)
  t598 = extract<31:24>(v5429)
  t599 = extract<23:16>(v5429)
  t600 = extract<15:8>(v5429)
  t601 = (extract<31:0>(v5501) & 0xa5dc75b)
  t602 = (v5483 - v5467)
  t603 = (extract<31:0>(v5492) + zext<?>(v5518))
  t604 = (v5483 - v5533)
  t605 = (v5524 - (v5508 + zext<?>(v5542)))
  t606 = (v5548 + 0x52ee3ad)
  t607 = extract<63:56>(v5615)
  t608 = extract<55:48>(v5615)
  t609 = extract<47:40>(v5615)
  t610 = extract<39:32>(v5615)
  t611 = extract<31:24>(v5615)
  t612 = extract<23:16>(v5615)
  t613 = extract<15:8>(v5615)
  t614 = extract<31:0>(v5450)
  t615 = (v5639 & 0x42ecbeb)
  t616 = (v5642 + v5642)
  t617 = extract<31:0>((v5450 + v5637))
  t618 = (v5659 & 0x3fffffff)
  t619 = -(v5650)
  t620 = (v5672 + extract<31:0>(v5450))
  t621 = (v5681 + 0x42ecbeb)
  t622 = (v5690 & 0x3fffffff)
  t623 = (extract<31:0>(v5718) & 0x1ceff830)
  t624 = (v5664 - 0x42ecbeb)
  t625 = (v5699 - v5664)
  t626 = (extract<31:0>(v5709) + extract<31:0>(v5748))
  t627 = extract<31:0>((v5768 + v5776))
  t628 = (v5778 & 0x3fffffff)
  t629 = (v5778 - v5725)
  t630 = (v5791 - extract<31:0>(v5765))
  t631 = (0x3fffffff & v5800)
  t632 = (v5767 & 0x3fffffff)
  t633 = (v5783 - 0xe77fc18)
  t634 = (v5809 - v5783)
  t635 = (v5725 | extract<31:0>(v5765))
  t636 = -(v5881)
  t637 = (v5889 & 0x3fffffff)
  t638 = ((((((v5856 == 1) ? 0x1 : 0x0) | (((v5742 == 1) ? 0x1 : 0x0) & ((v5843 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5831)) - (((((~(v5759) & ~(v5763)) == 1) ? 0x1 : 0x0) & ((v5903 == 1) ? 0x1 : 0x0)) | (((~(v5873) & ~(v5877)) == 1) ? 0x1 : 0x0))) + 0x8)
  t639 = zext<?>(v5954)
  t640 = extract<63:56>(v6181)
  t641 = extract<55:48>(v6181)
  t642 = extract<47:40>(v6181)
  t643 = extract<39:32>(v6181)
  t644 = extract<31:24>(v6181)
  t645 = extract<23:16>(v6181)
  t646 = extract<15:8>(v6181)
  t647 = extract<63:56>(v6003)
  t648 = extract<55:48>(v6003)
  t649 = extract<47:40>(v6003)
  t650 = extract<39:32>(v6003)
  t651 = extract<31:24>(v6003)
  t652 = extract<23:16>(v6003)
  t653 = extract<15:8>(v6003)
  t654 = extract<63:56>(v6051)
  t655 = extract<55:48>(v6051)
  t656 = extract<47:40>(v6051)
  t657 = extract<39:32>(v6051)
  t658 = extract<31:24>(v6051)
  t659 = extract<23:16>(v6051)
  t660 = extract<15:8>(v6051)
  t661 = ((((v6177 == 0) ? 0x1 : 0x0) | 0x1) & 0x15)
  t662 = zext<?>(v6315)
  t663 = extract<63:56>(v6337)
  t664 = extract<55:48>(v6337)
  t665 = extract<47:40>(v6337)
  t666 = extract<39:32>(v6337)
  t667 = extract<31:24>(v6337)
  t668 = extract<23:16>(v6337)
  t669 = extract<15:8>(v6337)
  t670 = extract<63:56>(v6470)
  t671 = extract<55:48>(v6470)
  t672 = extract<47:40>(v6470)
  t673 = extract<39:32>(v6470)
  t674 = extract<31:24>(v6470)
  t675 = extract<23:16>(v6470)
  t676 = extract<15:8>(v6470)
  t677 = extract<63:56>(v6489)
  t678 = extract<55:48>(v6489)
  t679 = extract<47:40>(v6489)
  t680 = extract<39:32>(v6489)
  t681 = extract<31:24>(v6489)
  t682 = extract<23:16>(v6489)
  t683 = extract<15:8>(v6489)
  t684 = extract<63:56>(v6526)
  t685 = extract<55:48>(v6526)
  t686 = extract<47:40>(v6526)
  t687 = extract<39:32>(v6526)
  t688 = extract<31:24>(v6526)
  t689 = extract<23:16>(v6526)
  t690 = extract<15:8>(v6526)
  t691 = extract<63:56>(v6757)
  t692 = extract<55:48>(v6757)
  t693 = extract<47:40>(v6757)
  t694 = extract<39:32>(v6757)
  t695 = extract<31:24>(v6757)
  t696 = extract<23:16>(v6757)
  t697 = extract<15:8>(v6757)
  t698 = extract<63:56>(v7452)
  t699 = extract<55:48>(v7452)
  t700 = extract<47:40>(v7452)
  t701 = extract<39:32>(v7452)
  t702 = extract<31:24>(v7452)
  t703 = extract<23:16>(v7452)
  t704 = extract<15:8>(v7452)
  t705 = (v7798 - v7805)
  t706 = (extract<31:0>(v7817) & extract<31:0>(v7745))
  t707 = extract<63:56>(v7820)
  t708 = extract<55:48>(v7820)
  t709 = extract<47:40>(v7820)
  t710 = extract<39:32>(v7820)
  t711 = extract<31:24>(v7819)
  t712 = extract<23:16>(v7819)
  t713 = extract<15:8>(v7819)
  t714 = extract<63:56>(v8102)
  t715 = extract<55:48>(v8102)
  t716 = extract<47:40>(v8102)
  t717 = extract<39:32>(v8102)
  t718 = extract<31:24>(v8102)
  t719 = extract<23:16>(v8102)
  t720 = extract<15:8>(v8102)
  t721 = extract<63:56>(v7999)
  t722 = extract<55:48>(v7999)
  t723 = extract<47:40>(v7999)
  t724 = extract<39:32>(v7999)
  t725 = extract<31:24>(v7999)
  t726 = extract<23:16>(v7999)
  t727 = extract<15:8>(v7999)
  t728 = extract<63:56>(v8202)
  t729 = extract<55:48>(v8202)
  t730 = extract<47:40>(v8202)
  t731 = extract<39:32>(v8202)
  t732 = extract<31:24>(v8202)
  t733 = extract<23:16>(v8202)
  t734 = extract<15:8>(v8202)
  t735 = (0x1 & ((v8107 == 1) ? 0x1 : 0x0))
  t736 = zext<?>(v8224)
  t737 = (extract<31:0>(v8222) & v8225)
  t738 = extract<63:56>(v8229)
  t739 = extract<55:48>(v8229)
  t740 = extract<47:40>(v8229)
  t741 = extract<39:32>(v8229)
  t742 = extract<31:24>(v8228)
  t743 = extract<23:16>(v8228)
  t744 = extract<15:8>(v8228)
  t745 = extract<63:56>(v8643)
  t746 = extract<55:48>(v8643)
  t747 = extract<47:40>(v8643)
  t748 = extract<39:32>(v8643)
  t749 = extract<31:24>(v8643)
  t750 = extract<23:16>(v8643)
  t751 = extract<15:8>(v8643)
  t752 = extract<63:56>(v9051)
  t753 = extract<55:48>(v9051)
  t754 = extract<47:40>(v9051)
  t755 = extract<39:32>(v9051)
  t756 = extract<31:24>(v9051)
  t757 = extract<23:16>(v9051)
  t758 = extract<15:8>(v9051)
  t759 = extract<63:56>(v9146)
  t760 = extract<55:48>(v9146)
  t761 = extract<47:40>(v9146)
  t762 = extract<39:32>(v9146)
  t763 = extract<31:24>(v9146)
  t764 = extract<23:16>(v9146)
  t765 = extract<15:8>(v9146)
  t766 = extract<63:56>(v9159)
  t767 = extract<55:48>(v9159)
  t768 = extract<47:40>(v9159)
  t769 = extract<39:32>(v9159)
  t770 = extract<31:24>(v9159)
  t771 = extract<23:16>(v9159)
  t772 = extract<15:8>(v9159)
  t773 = extract<63:56>(v9172)
  t774 = extract<55:48>(v9172)
  t775 = extract<47:40>(v9172)
  t776 = extract<39:32>(v9172)
  t777 = extract<31:24>(v9172)
  t778 = extract<23:16>(v9172)
  t779 = extract<15:8>(v9172)
  t780 = extract<63:56>(v9185)
  t781 = extract<55:48>(v9185)
  t782 = extract<47:40>(v9185)
  t783 = extract<39:32>(v9185)
  t784 = extract<31:24>(v9185)
  t785 = extract<23:16>(v9185)
  t786 = extract<15:8>(v9185)
  t787 = extract<63:56>(v9198)
  t788 = extract<55:48>(v9198)
  t789 = extract<47:40>(v9198)
  t790 = extract<39:32>(v9198)
  t791 = extract<31:24>(v9198)
  t792 = extract<23:16>(v9198)
  t793 = extract<15:8>(v9198)
  t794 = extract<63:56>(v9411)
  t795 = extract<55:48>(v9411)
  t796 = extract<47:40>(v9411)
  t797 = extract<39:32>(v9411)
  t798 = extract<31:24>(v9411)
  t799 = extract<23:16>(v9411)
  t800 = extract<15:8>(v9411)
  t801 = (extract<31:0>(v9483) & 0xa5dc75b)
  t802 = (v9465 - v9449)
  t803 = (extract<31:0>(v9474) + zext<?>(v9500))
  t804 = (v9465 - v9515)
  t805 = (v9506 - (v9490 + zext<?>(v9524)))
  t806 = (v9530 + 0x52ee3ad)
  t807 = extract<63:56>(v9597)
  t808 = extract<55:48>(v9597)
  t809 = extract<47:40>(v9597)
  t810 = extract<39:32>(v9597)
  t811 = extract<31:24>(v9597)
  t812 = extract<23:16>(v9597)
  t813 = extract<15:8>(v9597)
  t814 = extract<31:0>(v9432)
  t815 = (v9621 & 0x42ecbeb)
  t816 = (v9624 + v9624)
  t817 = extract<31:0>((v9432 + v9619))
  t818 = (v9641 & 0x3fffffff)
  t819 = -(v9632)
  t820 = (v9654 + extract<31:0>(v9432))
  t821 = (v9663 + 0x42ecbeb)
  t822 = (v9672 & 0x3fffffff)
  t823 = (extract<31:0>(v9700) & 0x1ceff830)
  t824 = (v9646 - 0x42ecbeb)
  t825 = (v9681 - v9646)
  t826 = (extract<31:0>(v9691) + extract<31:0>(v9730))
  t827 = extract<31:0>((v9750 + v9758))
  t828 = (v9760 & 0x3fffffff)
  t829 = (v9760 - v9707)
  t830 = (v9773 - extract<31:0>(v9747))
  t831 = (0x3fffffff & v9782)
  t832 = (v9749 & 0x3fffffff)
  t833 = (v9765 - 0xe77fc18)
  t834 = (v9791 - v9765)
  t835 = (v9707 | extract<31:0>(v9747))
  t836 = -(v9863)
  t837 = (v9871 & 0x3fffffff)
  t838 = ((((((v9838 == 1) ? 0x1 : 0x0) | (((v9724 == 1) ? 0x1 : 0x0) & ((v9825 == 1) ? 0x1 : 0x0))) + extract<7:0>(v9813)) - (((((~(v9741) & ~(v9745)) == 1) ? 0x1 : 0x0) & ((v9885 == 1) ? 0x1 : 0x0)) | (((~(v9855) & ~(v9859)) == 1) ? 0x1 : 0x0))) + 0x8)
  t839 = zext<?>(v9936)
  t840 = extract<63:56>(v10163)
  t841 = extract<55:48>(v10163)
  t842 = extract<47:40>(v10163)
  t843 = extract<39:32>(v10163)
  t844 = extract<31:24>(v10163)
  t845 = extract<23:16>(v10163)
  t846 = extract<15:8>(v10163)
  t847 = extract<63:56>(v9985)
  t848 = extract<55:48>(v9985)
  t849 = extract<47:40>(v9985)
  t850 = extract<39:32>(v9985)
  t851 = extract<31:24>(v9985)
  t852 = extract<23:16>(v9985)
  t853 = extract<15:8>(v9985)
  t854 = extract<63:56>(v10033)
  t855 = extract<55:48>(v10033)
  t856 = extract<47:40>(v10033)
  t857 = extract<39:32>(v10033)
  t858 = extract<31:24>(v10033)
  t859 = extract<23:16>(v10033)
  t860 = extract<15:8>(v10033)
  t861 = (((v10159 == 0) ? 0x1 : 0x0) & 0x1c)
  t862 = zext<?>(v10297)
  t863 = extract<63:56>(v10319)
  t864 = extract<55:48>(v10319)
  t865 = extract<47:40>(v10319)
  t866 = extract<39:32>(v10319)
  t867 = extract<31:24>(v10319)
  t868 = extract<23:16>(v10319)
  t869 = extract<15:8>(v10319)
  t870 = extract<63:56>(v10452)
  t871 = extract<55:48>(v10452)
  t872 = extract<47:40>(v10452)
  t873 = extract<39:32>(v10452)
  t874 = extract<31:24>(v10452)
  t875 = extract<23:16>(v10452)
  t876 = extract<15:8>(v10452)
  t877 = extract<63:56>(v10471)
  t878 = extract<55:48>(v10471)
  t879 = extract<47:40>(v10471)
  t880 = extract<39:32>(v10471)
  t881 = extract<31:24>(v10471)
  t882 = extract<23:16>(v10471)
  t883 = extract<15:8>(v10471)
  t884 = extract<63:56>(v10508)
  t885 = extract<55:48>(v10508)
  t886 = extract<47:40>(v10508)
  t887 = extract<39:32>(v10508)
  t888 = extract<31:24>(v10508)
  t889 = extract<23:16>(v10508)
  t890 = extract<15:8>(v10508)
  t891 = extract<63:56>(v10553)
  t892 = extract<55:48>(v10553)
  t893 = extract<47:40>(v10553)
  t894 = extract<39:32>(v10553)
  t895 = extract<31:24>(v10553)
  t896 = extract<23:16>(v10553)
  t897 = extract<15:8>(v10553)
  t898 = extract<63:56>(v10574)
  t899 = extract<55:48>(v10574)
  t900 = extract<47:40>(v10574)
  t901 = extract<39:32>(v10574)
  t902 = extract<31:24>(v10574)
  t903 = extract<23:16>(v10574)
  t904 = extract<15:8>(v10574)
  t905 = extract<7:0>(v10926)
  t906 = (0x2 * extract<7:0>(v10926))
  t907 = (0x3 * extract<7:0>(v10926))
  t908 = (0x4 * extract<7:0>(v10926))
  t909 = (0x5 * extract<7:0>(v10926))
  t910 = (0x6 * extract<7:0>(v10926))
  t911 = (0x7 * extract<7:0>(v10926))
  t912 = (0x8 * extract<7:0>(v10926))
  t913 = (0x9 * extract<7:0>(v10926))
  t914 = (0xa * extract<7:0>(v10926))
  t915 = (0xb * extract<7:0>(v10926))
  t916 = (0xc * extract<7:0>(v10926))
  t917 = (0xd * extract<7:0>(v10926))
  t918 = (0xe * extract<7:0>(v10926))
  t919 = (0xf * extract<7:0>(v10926))
  t920 = (0x10 * extract<7:0>(v10926))
  t921 = (0x11 * extract<7:0>(v10926))
  t922 = (0x12 * extract<7:0>(v10926))
  t923 = (0x13 * extract<7:0>(v10926))
  t924 = (0x14 * extract<7:0>(v10926))
  t925 = (0x15 * extract<7:0>(v10926))
  t926 = (0x16 * extract<7:0>(v10926))
  t927 = (0x17 * extract<7:0>(v10926))
  t928 = (0x18 * extract<7:0>(v10926))
  t929 = (0x19 * extract<7:0>(v10926))
  t930 = (0x1a * extract<7:0>(v10926))
  t931 = (0x1b * extract<7:0>(v10926))
  t932 = (0x1c * extract<7:0>(v10926))
  t933 = (0x1d * extract<7:0>(v10926))
  t934 = (0x1e * extract<7:0>(v10926))
  t935 = (0x1f * extract<7:0>(v10926))
  t936 = (0x20 * extract<7:0>(v10926))
  t937 = (0x21 * extract<7:0>(v10926))
  t938 = (0x22 * extract<7:0>(v10926))
  t939 = (0x23 * extract<7:0>(v10926))
  t940 = (0x24 * extract<7:0>(v10926))
  t941 = (0x25 * extract<7:0>(v10926))
  t942 = (0x26 * extract<7:0>(v10926))
  t943 = (0x27 * extract<7:0>(v10926))
  t944 = (0x28 * extract<7:0>(v10926))
  t945 = (0x29 * extract<7:0>(v10926))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1416720bd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e12e6e: mov rbp, rsp
    rbp = v2783;

    // 0x140e12e78: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140e12e80: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140e12e8c: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x140e12ebf: mov r13, rcx
    r13 = v2869;

    // 0x140e12efe: mov rax, r15
    rax = v2929;

    // 0x140e12f01: xor rax, r8
    rax = v2931;

    // 0x140e12f08: mov rcx, rax
    rcx = v2942;

    // 0x140e12f0f: mov rsi, rax
    rsi = v2942;

    // 0x140e12f16: shr rsi, cl
    rsi = v2957;

    // 0x140e12f26: mov r14, r15
    r14 = v2929;

    // 0x140e12f29: xor r14, r11
    r14 = v2978;

    // 0x140e12f30: mov rcx, r14
    rcx = v2989;

    // 0x140e12f37: mov rbx, r14
    rbx = v2989;

    // 0x140e12f6d: mov r11, r15
    r11 = v2929;

    // 0x140e12f70: xor r11, rsi
    r11 = v3059;

    // 0x140e12f77: mov rcx, r11
    rcx = v3070;

    // 0x140e12f7e: mov r14, r11
    r14 = v3070;

    // 0x140e12fae: mov r11, r15
    r11 = v2929;

    // 0x140e12fb1: xor r11, rsi
    r11 = v3136;

    // 0x140e12fb8: mov rcx, r11
    rcx = v3147;

    // 0x140e12fbf: mov r14, r11
    r14 = v3147;

    // 0x140e12ff9: imul rcx, r9
    rcx = v2921;

    // 0x140e1301e: add rax, r8
    rax = v3242;

    // 0x140e13047: sub rcx, r8
    rcx = v3329;

    // 0x140e13057: mov r13, rdx
    r13 = v3347;

    // 0x140e13084: mov r8, r12
    r8 = v2673;

    // 0x140e1308b: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140e130ae: mov r12, rax
    r12 = v3318;

    // 0x140e130b5: add rdx, rdi
    rdx = v3429;

    // 0x140e130bc: mov rax, qword ptr [r8 + 0x88]
    rax = v2058;

    // 0x140e130cd: mov r9, rax
    r9 = v3473;

    // 0x140e130d0: xor r9, rdx
    r9 = t1;

    // 0x140e130d3: imul r9, rdx
    r9 = t2;

    // 0x140e130d7: mov rcx, r9
    rcx = v3486;

    // 0x140e130da: shr rcx, 0x3c
    rcx = t3;

    // 0x140e130de: mov r8, r9
    r8 = v3486;

    // 0x140e130e1: shr r8, 0x20
    r8 = t4;

    // 0x140e130e5: shr r8, cl
    r8 = t5;

    // 0x140e130f2: mov r14, rax
    r14 = v3473;

    // 0x140e130f5: xor r14, r11
    r14 = t6;

    // 0x140e130f8: imul r14, r11
    r14 = t7;

    // 0x140e130fc: mov rcx, r14
    rcx = v3526;

    // 0x140e130ff: shr rcx, 0x3c
    rcx = t8;

    // 0x140e13103: mov rdi, r14
    rdi = v3526;

    // 0x140e13106: shr rdi, 0x20
    rdi = t9;

    // 0x140e1310a: shr rdi, cl
    rdi = t10;

    // 0x140e1310d: xor r8, r9
    r8 = t11;

    // 0x140e13110: imul r8, rdx
    r8 = t12;

    // 0x140e13114: xor rdi, r14
    rdi = t13;

    // 0x140e13117: imul rdi, r11
    rdi = t14;

    // 0x140e1311b: xor r8, rdi
    r8 = t15;

    // 0x140e1311e: mov r9, rax
    r9 = v3473;

    // 0x140e13121: xor r9, rsi
    r9 = t16;

    // 0x140e13124: imul r9, rsi
    r9 = t17;

    // 0x140e13128: mov rcx, r9
    rcx = v3593;

    // 0x140e1312b: shr rcx, 0x3c
    rcx = t18;

    // 0x140e1312f: mov r11, r9
    r11 = v3593;

    // 0x140e13132: shr r11, 0x20
    r11 = t19;

    // 0x140e13136: shr r11, cl
    r11 = t20;

    // 0x140e13143: add rdx, r8
    rdx = t21;

    // 0x140e13146: xor r11, r9
    r11 = t22;

    // 0x140e13149: imul r11, rsi
    r11 = t23;

    // 0x140e1314d: xor r11, rdi
    r11 = t24;

    // 0x140e1315a: xor r8, r11
    r8 = t25;

    // 0x140e13167: mov r9, rax
    r9 = v3473;

    // 0x140e13171: xor r9, rsi
    r9 = t26;

    // 0x140e13174: imul r9, rsi
    r9 = t27;

    // 0x140e13178: mov rcx, r9
    rcx = v3681;

    // 0x140e1317b: shr rcx, 0x3c
    rcx = t28;

    // 0x140e1317f: mov r11, r9
    r11 = v3681;

    // 0x140e13182: shr r11, 0x20
    r11 = t29;

    // 0x140e13186: shr r11, cl
    r11 = t30;

    // 0x140e13189: xor r11, r9
    r11 = t31;

    // 0x140e1318c: imul r11, rsi
    r11 = t32;

    // 0x140e13190: xor r11, rdi
    r11 = t33;

    // 0x140e1319d: xor rcx, r11
    rcx = t34;

    // 0x140e131ad: or rcx, r8
    rcx = t35;

    // 0x140e131b0: sete sil
    rsi = t36;

    // 0x140e131be: mov r9, rax
    r9 = v3473;

    // 0x140e131c1: xor r9, r8
    r9 = t37;

    // 0x140e131c4: imul r9, r8
    r9 = t38;

    // 0x140e131c8: mov rcx, r9
    rcx = v3779;

    // 0x140e131cb: shr rcx, 0x3c
    rcx = t39;

    // 0x140e131cf: mov r11, r9
    r11 = v3779;

    // 0x140e131d2: shr r11, 0x20
    r11 = t40;

    // 0x140e131d6: shr r11, cl
    r11 = t41;

    // 0x140e131d9: xor r11, r9
    r11 = t42;

    // 0x140e131dc: imul r11, r8
    r11 = t43;

    // 0x140e131e0: xor r11, rdi
    r11 = t44;

    // 0x140e131f5: sete al
    rax = t45;

    // 0x140e131f8: and eax, esi
    rax = t46;

    // 0x140e131fe: imul rdx, rax
    rdx = t47;

    // 0x140e13226: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x140e1322a: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140e1323c: mov r9, rax
    r9 = v3898;

    // 0x140e1323f: xor r9, r8
    r9 = t48;

    // 0x140e13242: imul r9, r8
    r9 = t49;

    // 0x140e13246: mov rcx, r9
    rcx = v3911;

    // 0x140e13249: shr rcx, 0x3c
    rcx = t50;

    // 0x140e1324d: mov rdi, r9
    rdi = v3911;

    // 0x140e13250: shr rdi, 0x20
    rdi = t51;

    // 0x140e13254: shr rdi, cl
    rdi = t52;

    // 0x140e13261: mov r14, rax
    r14 = v3898;

    // 0x140e13264: xor r14, r11
    r14 = t53;

    // 0x140e13267: imul r14, r11
    r14 = t54;

    // 0x140e1326b: mov rcx, r14
    rcx = v3951;

    // 0x140e1326e: shr rcx, 0x3c
    rcx = t55;

    // 0x140e13272: mov r13, r14
    r13 = v3951;

    // 0x140e13275: shr r13, 0x20
    r13 = t56;

    // 0x140e13279: shr r13, cl
    r13 = t57;

    // 0x140e1327c: xor rdi, r9
    rdi = t58;

    // 0x140e1327f: imul rdi, r8
    rdi = t59;

    // 0x140e13283: xor r13, r14
    r13 = t60;

    // 0x140e13286: imul r13, r11
    r13 = t61;

    // 0x140e1328a: xor r13, rdi
    r13 = t62;

    // 0x140e13297: xor r8, r13
    r8 = t63;

    // 0x140e132a4: mov r13, rax
    r13 = v3898;

    // 0x140e132a7: mov r11, rax
    r11 = v3898;

    // 0x140e132aa: xor r11, r9
    r11 = t64;

    // 0x140e132ad: imul r11, r9
    r11 = t65;

    // 0x140e132b1: mov rcx, r11
    rcx = v4031;

    // 0x140e132b4: shr rcx, 0x3c
    rcx = t66;

    // 0x140e132b8: mov r14, r11
    r14 = v4031;

    // 0x140e132bb: shr r14, 0x20
    r14 = t67;

    // 0x140e132bf: shr r14, cl
    r14 = t68;

    // 0x140e132c2: xor r14, r11
    r14 = t69;

    // 0x140e132c5: imul r14, r9
    r14 = t70;

    // 0x140e132c9: xor r14, rdi
    r14 = t71;

    // 0x140e132d6: xor r11, r14
    r11 = t72;

    // 0x140e132f2: sub r9, rdx
    r9 = t73;

    // 0x140e132f9: or r11, r8
    r11 = t74;

    // 0x140e13303: sete r8b
    r8 = t75;

    // 0x140e13311: mov r14, r13
    r14 = v4020;

    // 0x140e13314: mov rax, r13
    rax = v4020;

    // 0x140e1331e: xor r14, r11
    r14 = t76;

    // 0x140e13321: imul r14, r11
    r14 = t77;

    // 0x140e13325: mov rcx, r14
    rcx = v4167;

    // 0x140e13328: shr rcx, 0x3c
    rcx = t78;

    // 0x140e1332c: mov r13, r14
    r13 = v4167;

    // 0x140e1332f: shr r13, 0x20
    r13 = t79;

    // 0x140e13333: shr r13, cl
    r13 = t80;

    // 0x140e13336: xor r13, r14
    r13 = t81;

    // 0x140e13339: imul r13, r11
    r13 = t82;

    // 0x140e13340: xor r13, rdi
    r13 = t83;

    // 0x140e1334d: xor rcx, r13
    rcx = t84;

    // 0x140e1335d: sete r8b
    r8 = t85;

    // 0x140e13368: mov r14, r8
    r14 = v4247;

    // 0x140e1337c: mov r8, rax
    r8 = v4147;

    // 0x140e1337f: xor r8, rsi
    r8 = t86;

    // 0x140e13382: imul r8, rsi
    r8 = t87;

    // 0x140e13386: mov rcx, r8
    rcx = v4278;

    // 0x140e13389: shr rcx, 0x3c
    rcx = t88;

    // 0x140e1338d: mov r11, r8
    r11 = v4278;

    // 0x140e13390: shr r11, 0x20
    r11 = t89;

    // 0x140e13394: shr r11, cl
    r11 = t90;

    // 0x140e13397: xor r11, r8
    r11 = t91;

    // 0x140e1339a: imul r11, rsi
    r11 = t92;

    // 0x140e1339e: xor r11, rdi
    r11 = t93;

    // 0x140e133a1: add r9, rdx
    r9 = v3859;

    // 0x140e133a4: sub r11, r9
    r11 = t94;

    // 0x140e133b1: add rax, r11
    rax = t95;

    // 0x140e133b8: add rax, r9
    rax = v4325;

    // 0x140e133c5: mov r8, qword ptr [rbp - 0x58]
    r8 = v2807;

    // 0x140e133c9: mov rdi, r8
    rdi = v4365;

    // 0x140e133cc: xor rdi, rsi
    rdi = v4363;

    // 0x140e133d3: mov rcx, rdi
    rcx = v4376;

    // 0x140e133da: mov rdx, rdi
    rdx = v4376;

    // 0x140e133ee: mov r11, r8
    r11 = v4365;

    // 0x140e133f1: xor r11, r9
    r11 = v4405;

    // 0x140e133f8: mov rcx, r11
    rcx = v4416;

    // 0x140e133ff: mov r14, r11
    r14 = v4416;

    // 0x140e13431: mov r9, r8
    r9 = v4365;

    // 0x140e13434: xor r9, rdi
    r9 = v4483;

    // 0x140e1343b: mov rcx, r9
    rcx = v4494;

    // 0x140e13442: mov r11, r9
    r11 = v4494;

    // 0x140e1346d: mov r11, r8
    r11 = v4365;

    // 0x140e13470: xor r11, r9
    r11 = v4550;

    // 0x140e13477: mov rcx, r11
    rcx = v4561;

    // 0x140e1347e: mov r14, r11
    r14 = v4561;

    // 0x140e134ab: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2869;

    // 0x140e134c2: mov r9, rax
    r9 = v4355;

    // 0x140e134c5: sub r11, rax
    r11 = t96;

    // 0x140e134de: mov rcx, rsi
    rcx = v4637;

    // 0x140e134e9: mov r14, rax
    r14 = v4715;

    // 0x140e134fa: xor r15, rdx
    r15 = v4735;

    // 0x140e13501: mov rcx, r15
    rcx = v4744;

    // 0x140e13508: mov rax, r15
    rax = v4744;

    // 0x140e13523: mov rdx, rax
    rdx = v4784;

    // 0x140e13526: sub rdx, r9
    rdx = t97;

    // 0x140e13529: mov rax, r9
    rax = v4661;

    // 0x140e13530: sub rdx, r11
    rdx = v4804;

    // 0x140e1354b: mov r9, rsi
    r9 = v4835;

    // 0x140e1354e: xor r9, rdi
    r9 = v4839;

    // 0x140e13555: mov rcx, r9
    rcx = v4850;

    // 0x140e1355c: mov r8, r9
    r8 = v4850;

    // 0x140e13570: add r15, rdx
    r15 = t98;

    // 0x140e13584: mov rdi, rsi
    rdi = v4835;

    // 0x140e13587: xor rdi, rdx
    rdi = v4900;

    // 0x140e1358e: mov rcx, rdi
    rcx = v4911;

    // 0x140e13595: mov r9, rdi
    r9 = v4911;

    // 0x140e135c0: mov rdi, rsi
    rdi = v4835;

    // 0x140e135c3: xor rdi, rdx
    rdi = v4967;

    // 0x140e135ca: mov rcx, rdi
    rcx = v4978;

    // 0x140e135d1: mov r9, rdi
    r9 = v4978;

    // 0x140e135fa: add rdx, rax
    rdx = v4812;

    // 0x140e13600: mov r9, qword ptr [rbp - 0x80]
    r9 = v3318;

    // 0x140e13611: sub rdi, rdx
    rdi = t99;

    // 0x140e13614: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140e1361f: add rdx, rax
    rdx = t100;

    // 0x140e1362e: add rdx, rdi
    rdx = v5082;

    // 0x140e13634: sete r13b
    r13 = t101;

    // 0x140e13642: mov rax, rsi
    rax = v4835;

    // 0x140e13645: xor rax, r14
    rax = v5124;

    // 0x140e1364c: mov rcx, rax
    rcx = v5135;

    // 0x140e13653: mov r10, rax
    r10 = v5135;

    // 0x140e1365d: mov rbx, qword ptr [r12 + 8]
    rbx = v2048;

    // 0x140e13666: mov rbx, qword ptr [r12 + 0x30]
    rbx = v2050;

    // 0x140e1366f: mov rbx, qword ptr [r12 + 0x100]
    rbx = v2055;

    // 0x140e1367e: mov rbx, qword ptr [r12 + 0x150]
    rbx = v2403;

    // 0x140e1368d: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x140e13699: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2729;

    // 0x140e136a5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3282;

    // 0x140e136a9: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3454;

    // 0x140e136ad: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3737;

    // 0x140e136b8: and r13b, r9b
    r13 = t101;

    // 0x140e136d7: mov r9, rcx
    r9 = v5301;

    // 0x140e136e4: xor rsi, rax
    rsi = v5305;

    // 0x140e136eb: mov rcx, rsi
    rcx = v5314;

    // 0x140e136f2: mov r10, rsi
    r10 = v5314;

    // 0x140e1370d: sub r10, qword ptr [rbp - 0x70]
    r10 = t102;

    // 0x140e13711: sub r10, r11
    r10 = v5370;

    // 0x140e13714: sub r10, r15
    r10 = v5378;

    // 0x140e13717: sub r10, rdi
    r10 = v5386;

    // 0x140e13724: add rax, r10
    rax = t103;

    // 0x140e1372b: mov r11, r9
    r11 = v5345;

    // 0x140e13732: add rax, rdx
    rax = v5107;

    // 0x140e13743: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3473;

    // 0x140e1374a: and rcx, r9
    rcx = t104;

    // 0x140e1374d: add rcx, rcx
    rcx = t105;

    // 0x140e1375a: lea rax, [r9 + rdx]
    rax = t106;

    // 0x140e1375e: mov rsi, rax
    rsi = v5469;

    // 0x140e13761: sub rax, rcx
    rax = t107;

    // 0x140e1376e: and rsi, rcx
    rsi = t108;

    // 0x140e13771: mov r10, r9
    r10 = v5450;

    // 0x140e13774: shr r10, 0x24
    r10 = t109;

    // 0x140e13778: mov rdi, r9
    rdi = v5450;

    // 0x140e1377b: shr rdi, 0x23
    rdi = t110;

    // 0x140e1377f: and edi, 0xa5dc75b
    rdi = t111;

    // 0x140e13788: adc r10d, 0
    r10 = t112;

    // 0x140e1378c: and rax, rcx
    rax = t113;

    // 0x140e13792: sbb r10d, edi
    r10 = t114;

    // 0x140e13795: add r10d, 0x52ee3ad
    r10 = t115;

    // 0x140e1379c: shl r10, 0x24
    r10 = t116;

    // 0x140e137a0: or r10, rax
    r10 = t117;

    // 0x140e137ae: or rbx, qword ptr [rbp - 0xe0]
    rbx = v2839;

    // 0x140e137b5: mov rax, qword ptr [rbp - 0x10]
    rax = v5164;

    // 0x140e137b9: sub rax, r10
    rax = t118;

    // 0x140e137bc: or rbx, qword ptr [rbp - 0x18]
    rbx = v5591;

    // 0x140e137c0: imul rax, rbx
    rax = v5600;

    // 0x140e137c8: or r11, qword ptr [rbp - 0x28]
    r11 = v5090;

    // 0x140e137d1: mov edx, r9d
    rdx = t119;

    // 0x140e137d4: and edx, edi
    rdx = t120;

    // 0x140e137d6: add edx, edx
    rdx = t121;

    // 0x140e137d8: lea r12d, [r9 + rdi]
    r12 = t122;

    // 0x140e137e1: and r12d, esi
    r12 = t123;

    // 0x140e137e4: neg edx
    rdx = t124;

    // 0x140e137e6: add edx, r9d
    rdx = t125;

    // 0x140e137e9: add edx, 0x42ecbeb
    rdx = t126;

    // 0x140e137ef: and edx, esi
    rdx = t127;

    // 0x140e137f1: mov r14, r9
    r14 = v5450;

    // 0x140e137f4: shr r14, 0x1e
    r14 = t128;

    // 0x140e137f8: mov r8, r9
    r8 = v5450;

    // 0x140e137fb: shr r8, 0x1d
    r8 = t129;

    // 0x140e137ff: and r8d, 0x1ceff830
    r8 = t130;

    // 0x140e1380c: setb r13b
    r13 = t131;

    // 0x140e13815: seta dil
    rdi = t132;

    // 0x140e13819: add r14d, r13d
    r14 = t133;

    // 0x140e13822: lea eax, [r14 + r12]
    rax = t134;

    // 0x140e13826: mov ecx, eax
    rcx = t134;

    // 0x140e13828: and ecx, esi
    rcx = t135;

    // 0x140e1382a: sub eax, r8d
    rax = t136;

    // 0x140e1382d: sub eax, edi
    rax = t137;

    // 0x140e1382f: and esi, eax
    rsi = t138;

    // 0x140e13831: shl rax, 0x1e
    rax = t139;

    // 0x140e13835: or rdx, rax
    rdx = t140;

    // 0x140e13838: shr r9, 0x3c
    r9 = t141;

    // 0x140e13843: sete al
    rax = t142;

    // 0x140e13846: and r13b, al
    r13 = t143;

    // 0x140e1384c: setb r14b
    r14 = t144;

    // 0x140e13850: or r14b, r13b
    r14 = t145;

    // 0x140e13855: seta al
    rax = t146;

    // 0x140e13858: or r8d, edi
    r8 = t147;

    // 0x140e1385b: neg r8d
    r8 = t148;

    // 0x140e13865: sete cl
    rcx = t149;

    // 0x140e13868: add r14b, r9b
    r14 = t150;

    // 0x140e1386b: and dil, cl
    rdi = t151;

    // 0x140e1386e: or dil, al
    rdi = t152;

    // 0x140e13871: sub r14b, dil
    r14 = t153;

    // 0x140e1387e: and rsi, rdx
    rsi = t154;

    // 0x140e13881: add r14b, 8
    r14 = t155;

    // 0x140e13885: movzx eax, r14b
    rax = t156;

    // 0x140e13889: shl rax, 0x3c
    rax = t157;

    // 0x140e1388d: sub rsi, r10
    rsi = t158;

    // 0x140e13890: add rsi, rax
    rsi = t159;

    // 0x140e13893: mov rax, qword ptr [rbp - 0x10]
    rax = v5615;

    // 0x140e13897: sub rsi, rax
    rsi = t160;

    // 0x140e1389a: add rax, r10
    rax = t161;

    // 0x140e138a1: add rsi, rax
    rsi = v5991;

    // 0x140e138bf: and rdx, qword ptr [rbp - 0x48]
    rdx = t162;

    // 0x140e138c3: mov rax, qword ptr [rbp - 0x78]
    rax = v5177;

    // 0x140e138c7: sub rdx, rax
    rdx = t163;

    // 0x140e138ce: add rdx, rax
    rdx = v6037;

    // 0x140e138df: mov r14, qword ptr [rbp - 0x58]
    r14 = v2807;

    // 0x140e138e7: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4671;

    // 0x140e138eb: or rdi, qword ptr [rbp - 0x68]
    rdi = v3841;

    // 0x140e138ef: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4096;

    // 0x140e138f6: or rdi, r9
    rdi = v6071;

    // 0x140e138f9: or rdi, qword ptr [rbp - 0x18]
    rdi = v6080;

    // 0x140e138fd: mov r13, qword ptr [rbp - 0xb0]
    r13 = v4247;

    // 0x140e13904: or rdi, r13
    rdi = v6087;

    // 0x140e13919: add r8, rcx
    r8 = v6065;

    // 0x140e1392e: add rdi, rcx
    rdi = v6123;

    // 0x140e13935: add rdi, r8
    rdi = v6113;

    // 0x140e13938: mov r14, qword ptr [rbp - 0x88]
    r14 = v5190;

    // 0x140e1393f: sub r14, qword ptr [rbp - 0x40]
    r14 = t164;

    // 0x140e13949: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4223;

    // 0x140e13950: or rcx, qword ptr [rbp - 0xd0]
    rcx = t165;

    // 0x140e13957: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x140e1395b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5429;

    // 0x140e13975: setne sil
    rsi = t166;

    // 0x140e13979: or sil, al
    rsi = t167;

    // 0x140e1397c: and sil, r15b
    rsi = t168;

    // 0x140e1397f: mov rax, r13
    rax = v6094;

    // 0x140e13982: or rax, r9
    rax = v6078;

    // 0x140e13996: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3841;

    // 0x140e1399a: imul r15, rdi
    r15 = t169;

    // 0x140e139a8: add rdx, r15
    rdx = t170;

    // 0x140e139af: sub r15, rdx
    r15 = v6264;

    // 0x140e139bc: add r8, r15
    r8 = t171;

    // 0x140e139bf: mov rax, qword ptr [rbp - 0x60]
    rax = v4671;

    // 0x140e139c7: mov r9, qword ptr [rbp - 0x18]
    r9 = v4715;

    // 0x140e139cb: or rax, r9
    rax = v6306;

    // 0x140e139ce: movzx ecx, sil
    rcx = t172;

    // 0x140e139d2: or rax, rcx
    rax = v6317;

    // 0x140e139d5: or rax, r11
    rax = v6319;

    // 0x140e139d8: imul rax, r14
    rax = t173;

    // 0x140e139dc: add rax, qword ptr [rbp - 0x40]
    rax = t174;

    // 0x140e139f2: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2820;

    // 0x140e139ff: mov r13, qword ptr [rbp - 0x48]
    r13 = v5216;

    // 0x140e13a03: mov rsi, r13
    rsi = v6382;

    // 0x140e13a06: shr rsi, cl
    rsi = t175;

    // 0x140e13a16: mov r14, qword ptr [rbp - 0xd8]
    r14 = v4020;

    // 0x140e13a1d: add r14, rcx
    r14 = t176;

    // 0x140e13a20: add rcx, rsi
    rcx = t177;

    // 0x140e13a23: sub rsi, r13
    rsi = t178;

    // 0x140e13a2a: imul r14, rbx
    r14 = v6405;

    // 0x140e13a2e: sub rcx, r14
    rcx = t179;

    // 0x140e13a35: or r11, rbx
    r11 = v5608;

    // 0x140e13a38: mov rbx, qword ptr [rbp - 0x90]
    rbx = v5203;

    // 0x140e13a3f: sub rbx, r10
    rbx = t180;

    // 0x140e13a42: imul r11, rbx
    r11 = v6458;

    // 0x140e13a46: add r11, r10
    r11 = t181;

    // 0x140e13a51: add rsi, r13
    rsi = v6382;

    // 0x140e13a5c: add r14, rax
    r14 = t182;

    // 0x140e13a69: add rax, r14
    rax = t183;

    // 0x140e13a6c: add rax, rcx
    rax = v6518;

    // 0x140e13a81: mov r10, qword ptr [rbp - 0x98]
    r10 = v5069;

    // 0x140e13aa0: add rcx, rax
    rcx = v6569;

    // 0x140e13ac0: sub r15, r8
    r15 = v6282;

    // 0x140e13acd: add rcx, r15
    rcx = t184;

    // 0x140e13ade: mov rax, rdi
    rax = v6262;

    // 0x140e13ae1: imul rax, rsi
    rax = t185;

    // 0x140e13ae5: sub r15, rcx
    r15 = v6611;

    // 0x140e13ae8: add rsi, r15
    rsi = t186;

    // 0x140e13af0: sub r15, rsi
    r15 = v6641;

    // 0x140e13afd: add rdi, r15
    rdi = t187;

    // 0x140e13b05: add rax, qword ptr [rbp - 0xe8]
    rax = t188;

    // 0x140e13b0c: add rax, rdx
    rax = v6683;

    // 0x140e13b0f: add rax, r8
    rax = v6691;

    // 0x140e13b12: add rax, rcx
    rax = v6699;

    // 0x140e13b15: add rax, rsi
    rax = v6707;

    // 0x140e13b18: add rax, rdi
    rax = v6715;

    // 0x140e13b25: add rcx, rax
    rcx = t189;

    // 0x140e13b28: add rcx, qword ptr [rbp - 0x20]
    rcx = t190;

    // 0x140e13b33: pop rbp
    rbp = v2057;

    // 0x140e12e6e: mov rbp, rsp
    rbp = v6762;

    // 0x140e12e78: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140e12e80: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v6143;

    // 0x140e12e8c: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v6592;

    // 0x140e12ebf: mov r13, rcx
    r13 = v6848;

    // 0x140e12efe: mov rax, r15
    rax = v6908;

    // 0x140e12f01: xor rax, r8
    rax = v6910;

    // 0x140e12f08: mov rcx, rax
    rcx = v6921;

    // 0x140e12f0f: mov rsi, rax
    rsi = v6921;

    // 0x140e12f16: shr rsi, cl
    rsi = v6936;

    // 0x140e12f26: mov r14, r15
    r14 = v6908;

    // 0x140e12f29: xor r14, r11
    r14 = v6957;

    // 0x140e12f30: mov rcx, r14
    rcx = v6968;

    // 0x140e12f37: mov rbx, r14
    rbx = v6968;

    // 0x140e12f6d: mov r11, r15
    r11 = v6908;

    // 0x140e12f70: xor r11, rsi
    r11 = v7038;

    // 0x140e12f77: mov rcx, r11
    rcx = v7049;

    // 0x140e12f7e: mov r14, r11
    r14 = v7049;

    // 0x140e12fae: mov r11, r15
    r11 = v6908;

    // 0x140e12fb1: xor r11, rsi
    r11 = v7115;

    // 0x140e12fb8: mov rcx, r11
    rcx = v7126;

    // 0x140e12fbf: mov r14, r11
    r14 = v7126;

    // 0x140e12ff9: imul rcx, r9
    rcx = v6900;

    // 0x140e1301a: imul r8, r13
    r8 = v7249;

    // 0x140e13057: mov r13, rdx
    r13 = v7326;

    // 0x140e13084: mov r8, r12
    r8 = v6179;

    // 0x140e1308b: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140e130aa: imul rdi, rax
    rdi = v7364;

    // 0x140e130ae: mov r12, rax
    r12 = v7297;

    // 0x140e130bc: mov rax, qword ptr [r8 + 0x88]
    rax = v2058;

    // 0x140e130cd: mov r9, rax
    r9 = v7452;

    // 0x140e130d0: xor r9, rdx
    r9 = t191;

    // 0x140e130d3: imul r9, rdx
    r9 = t192;

    // 0x140e130d7: mov rcx, r9
    rcx = v7465;

    // 0x140e130da: shr rcx, 0x3c
    rcx = t193;

    // 0x140e130de: mov r8, r9
    r8 = v7465;

    // 0x140e130e1: shr r8, 0x20
    r8 = t194;

    // 0x140e130e5: shr r8, cl
    r8 = t195;

    // 0x140e130f2: mov r14, rax
    r14 = v7452;

    // 0x140e130f5: xor r14, r11
    r14 = t196;

    // 0x140e130f8: imul r14, r11
    r14 = t197;

    // 0x140e130fc: mov rcx, r14
    rcx = v7505;

    // 0x140e130ff: shr rcx, 0x3c
    rcx = t198;

    // 0x140e13103: mov rdi, r14
    rdi = v7505;

    // 0x140e13106: shr rdi, 0x20
    rdi = t199;

    // 0x140e1310a: shr rdi, cl
    rdi = t200;

    // 0x140e1310d: xor r8, r9
    r8 = t201;

    // 0x140e13110: imul r8, rdx
    r8 = t202;

    // 0x140e13114: xor rdi, r14
    rdi = t203;

    // 0x140e13117: imul rdi, r11
    rdi = t204;

    // 0x140e1311b: xor r8, rdi
    r8 = t205;

    // 0x140e1311e: mov r9, rax
    r9 = v7452;

    // 0x140e13121: xor r9, rsi
    r9 = t206;

    // 0x140e13124: imul r9, rsi
    r9 = t207;

    // 0x140e13128: mov rcx, r9
    rcx = v7572;

    // 0x140e1312b: shr rcx, 0x3c
    rcx = t208;

    // 0x140e1312f: mov r11, r9
    r11 = v7572;

    // 0x140e13132: shr r11, 0x20
    r11 = t209;

    // 0x140e13136: shr r11, cl
    r11 = t210;

    // 0x140e13143: add rdx, r8
    rdx = t211;

    // 0x140e13146: xor r11, r9
    r11 = t212;

    // 0x140e13149: imul r11, rsi
    r11 = t213;

    // 0x140e1314d: xor r11, rdi
    r11 = t214;

    // 0x140e1315a: xor r8, r11
    r8 = t215;

    // 0x140e13167: mov r9, rax
    r9 = v7452;

    // 0x140e13171: xor r9, rsi
    r9 = t216;

    // 0x140e13174: imul r9, rsi
    r9 = t217;

    // 0x140e13178: mov rcx, r9
    rcx = v7660;

    // 0x140e1317b: shr rcx, 0x3c
    rcx = t218;

    // 0x140e1317f: mov r11, r9
    r11 = v7660;

    // 0x140e13182: shr r11, 0x20
    r11 = t219;

    // 0x140e13186: shr r11, cl
    r11 = t220;

    // 0x140e13189: xor r11, r9
    r11 = t221;

    // 0x140e1318c: imul r11, rsi
    r11 = t222;

    // 0x140e13190: xor r11, rdi
    r11 = t223;

    // 0x140e1319d: xor rcx, r11
    rcx = t224;

    // 0x140e131a0: imul r13, r12
    r13 = v7334;

    // 0x140e131ad: or rcx, r8
    rcx = t225;

    // 0x140e131b0: sete sil
    rsi = t226;

    // 0x140e131be: mov r9, rax
    r9 = v7452;

    // 0x140e131c1: xor r9, r8
    r9 = t227;

    // 0x140e131c4: imul r9, r8
    r9 = t228;

    // 0x140e131c8: mov rcx, r9
    rcx = v7758;

    // 0x140e131cb: shr rcx, 0x3c
    rcx = t229;

    // 0x140e131cf: mov r11, r9
    r11 = v7758;

    // 0x140e131d2: shr r11, 0x20
    r11 = t230;

    // 0x140e131d6: shr r11, cl
    r11 = t231;

    // 0x140e131d9: xor r11, r9
    r11 = t232;

    // 0x140e131dc: imul r11, r8
    r11 = t233;

    // 0x140e131e0: xor r11, rdi
    r11 = t234;

    // 0x140e131f5: sete al
    rax = t235;

    // 0x140e131f8: and eax, esi
    rax = t236;

    // 0x140e131fe: imul rdx, rax
    rdx = t237;

    // 0x140e13226: mov r12, qword ptr [rbp - 0x38]
    r12 = v6179;

    // 0x140e1322a: mov rax, qword ptr [r12 + 0x170]
    rax = v6526;

    // 0x140e1323c: mov r9, rax
    r9 = v7877;

    // 0x140e1323f: xor r9, r8
    r9 = t238;

    // 0x140e13242: imul r9, r8
    r9 = t239;

    // 0x140e13246: mov rcx, r9
    rcx = v7890;

    // 0x140e13249: shr rcx, 0x3c
    rcx = t240;

    // 0x140e1324d: mov rdi, r9
    rdi = v7890;

    // 0x140e13250: shr rdi, 0x20
    rdi = t241;

    // 0x140e13254: shr rdi, cl
    rdi = t242;

    // 0x140e13261: mov r14, rax
    r14 = v7877;

    // 0x140e13264: xor r14, r11
    r14 = t243;

    // 0x140e13267: imul r14, r11
    r14 = t244;

    // 0x140e1326b: mov rcx, r14
    rcx = v7930;

    // 0x140e1326e: shr rcx, 0x3c
    rcx = t245;

    // 0x140e13272: mov r13, r14
    r13 = v7930;

    // 0x140e13275: shr r13, 0x20
    r13 = t246;

    // 0x140e13279: shr r13, cl
    r13 = t247;

    // 0x140e1327c: xor rdi, r9
    rdi = t248;

    // 0x140e1327f: imul rdi, r8
    rdi = t249;

    // 0x140e13283: xor r13, r14
    r13 = t250;

    // 0x140e13286: imul r13, r11
    r13 = t251;

    // 0x140e1328a: xor r13, rdi
    r13 = t252;

    // 0x140e13297: xor r8, r13
    r8 = t253;

    // 0x140e132a4: mov r13, rax
    r13 = v7877;

    // 0x140e132a7: mov r11, rax
    r11 = v7877;

    // 0x140e132aa: xor r11, r9
    r11 = t254;

    // 0x140e132ad: imul r11, r9
    r11 = t255;

    // 0x140e132b1: mov rcx, r11
    rcx = v8010;

    // 0x140e132b4: shr rcx, 0x3c
    rcx = t256;

    // 0x140e132b8: mov r14, r11
    r14 = v8010;

    // 0x140e132bb: shr r14, 0x20
    r14 = t257;

    // 0x140e132bf: shr r14, cl
    r14 = t258;

    // 0x140e132c2: xor r14, r11
    r14 = t259;

    // 0x140e132c5: imul r14, r9
    r14 = t260;

    // 0x140e132c9: xor r14, rdi
    r14 = t261;

    // 0x140e132d6: xor r11, r14
    r11 = t262;

    // 0x140e132f2: sub r9, rdx
    r9 = t263;

    // 0x140e132f5: imul r9, rax
    r9 = v8090;

    // 0x140e132f9: or r11, r8
    r11 = t264;

    // 0x140e13303: sete r8b
    r8 = t265;

    // 0x140e13311: mov r14, r13
    r14 = v7999;

    // 0x140e13314: mov rax, r13
    rax = v7999;

    // 0x140e1331e: xor r14, r11
    r14 = t266;

    // 0x140e13321: imul r14, r11
    r14 = t267;

    // 0x140e13325: mov rcx, r14
    rcx = v8146;

    // 0x140e13328: shr rcx, 0x3c
    rcx = t268;

    // 0x140e1332c: mov r13, r14
    r13 = v8146;

    // 0x140e1332f: shr r13, 0x20
    r13 = t269;

    // 0x140e13333: shr r13, cl
    r13 = t270;

    // 0x140e13336: xor r13, r14
    r13 = t271;

    // 0x140e13339: imul r13, r11
    r13 = t272;

    // 0x140e1333d: and sil, r8b
    rsi = t273;

    // 0x140e13340: xor r13, rdi
    r13 = t274;

    // 0x140e1334d: xor rcx, r13
    rcx = t275;

    // 0x140e1335d: sete r8b
    r8 = t276;

    // 0x140e13361: movzx ecx, sil
    rcx = t277;

    // 0x140e13365: and r8d, ecx
    r8 = t278;

    // 0x140e13368: mov r14, r8
    r14 = v8229;

    // 0x140e1337c: mov r8, rax
    r8 = v8126;

    // 0x140e1337f: xor r8, rsi
    r8 = t279;

    // 0x140e13382: imul r8, rsi
    r8 = t280;

    // 0x140e13386: mov rcx, r8
    rcx = v8260;

    // 0x140e13389: shr rcx, 0x3c
    rcx = t281;

    // 0x140e1338d: mov r11, r8
    r11 = v8260;

    // 0x140e13390: shr r11, 0x20
    r11 = t282;

    // 0x140e13394: shr r11, cl
    r11 = t283;

    // 0x140e13397: xor r11, r8
    r11 = t284;

    // 0x140e1339a: imul r11, rsi
    r11 = t285;

    // 0x140e1339e: xor r11, rdi
    r11 = t286;

    // 0x140e133a1: add r9, rdx
    r9 = t287;

    // 0x140e133a4: sub r11, r9
    r11 = t288;

    // 0x140e133b1: add rax, r11
    rax = t289;

    // 0x140e133b4: imul rax, r14
    rax = t290;

    // 0x140e133b8: add rax, r9
    rax = t291;

    // 0x140e133c5: mov r8, qword ptr [rbp - 0x58]
    r8 = v6786;

    // 0x140e133c9: mov rdi, r8
    rdi = v8347;

    // 0x140e133cc: xor rdi, rsi
    rdi = v8345;

    // 0x140e133d3: mov rcx, rdi
    rcx = v8358;

    // 0x140e133da: mov rdx, rdi
    rdx = v8358;

    // 0x140e133ee: mov r11, r8
    r11 = v8347;

    // 0x140e133f1: xor r11, r9
    r11 = v8387;

    // 0x140e133f8: mov rcx, r11
    rcx = v8398;

    // 0x140e133ff: mov r14, r11
    r14 = v8398;

    // 0x140e13431: mov r9, r8
    r9 = v8347;

    // 0x140e13434: xor r9, rdi
    r9 = v8465;

    // 0x140e1343b: mov rcx, r9
    rcx = v8476;

    // 0x140e13442: mov r11, r9
    r11 = v8476;

    // 0x140e1346d: mov r11, r8
    r11 = v8347;

    // 0x140e13470: xor r11, r9
    r11 = v8532;

    // 0x140e13477: mov rcx, r11
    rcx = v8543;

    // 0x140e1347e: mov r14, r11
    r14 = v8543;

    // 0x140e134ab: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6848;

    // 0x140e134c2: mov r9, rax
    r9 = v8337;

    // 0x140e134c5: sub r11, rax
    r11 = t292;

    // 0x140e134cf: imul r11, rax
    r11 = v8645;

    // 0x140e134de: mov rcx, rsi
    rcx = v8619;

    // 0x140e134e9: mov r14, rax
    r14 = v8697;

    // 0x140e134fa: xor r15, rdx
    r15 = v8717;

    // 0x140e13501: mov rcx, r15
    rcx = v8726;

    // 0x140e13508: mov rax, r15
    rax = v8726;

    // 0x140e13523: mov rdx, rax
    rdx = v8766;

    // 0x140e13526: sub rdx, r9
    rdx = t293;

    // 0x140e13529: mov rax, r9
    rax = v8643;

    // 0x140e13530: sub rdx, r11
    rdx = t294;

    // 0x140e1354b: mov r9, rsi
    r9 = v8817;

    // 0x140e1354e: xor r9, rdi
    r9 = v8821;

    // 0x140e13555: mov rcx, r9
    rcx = v8832;

    // 0x140e1355c: mov r8, r9
    r8 = v8832;

    // 0x140e13570: add r15, rdx
    r15 = t295;

    // 0x140e13584: mov rdi, rsi
    rdi = v8817;

    // 0x140e13587: xor rdi, rdx
    rdi = v8882;

    // 0x140e1358e: mov rcx, rdi
    rcx = v8893;

    // 0x140e13595: mov r9, rdi
    r9 = v8893;

    // 0x140e135c0: mov rdi, rsi
    rdi = v8817;

    // 0x140e135c3: xor rdi, rdx
    rdi = v8949;

    // 0x140e135ca: mov rcx, rdi
    rcx = v8960;

    // 0x140e135d1: mov r9, rdi
    r9 = v8960;

    // 0x140e135f2: imul r15, r14
    r15 = v8863;

    // 0x140e135f6: lea rdx, [r11 + r15]
    rdx = t296;

    // 0x140e135fa: add rdx, rax
    rdx = t297;

    // 0x140e13600: mov r9, qword ptr [rbp - 0x80]
    r9 = v7297;

    // 0x140e13611: sub rdi, rdx
    rdi = t298;

    // 0x140e13614: mov rax, qword ptr [r12]
    rax = v6181;

    // 0x140e1361f: add rdx, rax
    rdx = t299;

    // 0x140e1362a: imul rdi, rax
    rdi = v9043;

    // 0x140e1362e: add rdx, rdi
    rdx = t300;

    // 0x140e13634: sete r13b
    r13 = t301;

    // 0x140e13642: mov rax, rsi
    rax = v8817;

    // 0x140e13645: xor rax, r14
    rax = v9106;

    // 0x140e1364c: mov rcx, rax
    rcx = v9117;

    // 0x140e13653: mov r10, rax
    r10 = v9117;

    // 0x140e1365d: mov rbx, qword ptr [r12 + 8]
    rbx = v6003;

    // 0x140e13666: mov rbx, qword ptr [r12 + 0x30]
    rbx = v6051;

    // 0x140e1366f: mov rbx, qword ptr [r12 + 0x100]
    rbx = v6337;

    // 0x140e1367e: mov rbx, qword ptr [r12 + 0x150]
    rbx = v6470;

    // 0x140e1368d: mov rbx, qword ptr [r12 + 0x158]
    rbx = v6489;

    // 0x140e13699: mov rbx, qword ptr [r12 + 0x198]
    rbx = v6571;

    // 0x140e136a5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7261;

    // 0x140e136a9: mov rbx, qword ptr [rbp - 0x30]
    rbx = v7433;

    // 0x140e136ad: mov r12, qword ptr [rbp - 0xa0]
    r12 = v7716;

    // 0x140e136b8: and r13b, r9b
    r13 = t301;

    // 0x140e136d7: mov r9, rcx
    r9 = v9283;

    // 0x140e136e4: xor rsi, rax
    rsi = v9287;

    // 0x140e136eb: mov rcx, rsi
    rcx = v9296;

    // 0x140e136f2: mov r10, rsi
    r10 = v9296;

    // 0x140e1370d: sub r10, qword ptr [rbp - 0x70]
    r10 = t302;

    // 0x140e13711: sub r10, r11
    r10 = t303;

    // 0x140e13714: sub r10, r15
    r10 = t304;

    // 0x140e13717: sub r10, rdi
    r10 = t305;

    // 0x140e13724: add rax, r10
    rax = t306;

    // 0x140e1372b: mov r11, r9
    r11 = v9327;

    // 0x140e13732: add rax, rdx
    rax = v9089;

    // 0x140e13743: mov r9, qword ptr [rbp - 0xa8]
    r9 = v7452;

    // 0x140e1374a: and rcx, r9
    rcx = t307;

    // 0x140e1374d: add rcx, rcx
    rcx = t308;

    // 0x140e1375a: lea rax, [r9 + rdx]
    rax = t309;

    // 0x140e1375e: mov rsi, rax
    rsi = v9451;

    // 0x140e13761: sub rax, rcx
    rax = t310;

    // 0x140e1376e: and rsi, rcx
    rsi = t311;

    // 0x140e13771: mov r10, r9
    r10 = v9432;

    // 0x140e13774: shr r10, 0x24
    r10 = t312;

    // 0x140e13778: mov rdi, r9
    rdi = v9432;

    // 0x140e1377b: shr rdi, 0x23
    rdi = t313;

    // 0x140e1377f: and edi, 0xa5dc75b
    rdi = t314;

    // 0x140e13788: adc r10d, 0
    r10 = t315;

    // 0x140e1378c: and rax, rcx
    rax = t316;

    // 0x140e13792: sbb r10d, edi
    r10 = t317;

    // 0x140e13795: add r10d, 0x52ee3ad
    r10 = t318;

    // 0x140e1379c: shl r10, 0x24
    r10 = t319;

    // 0x140e137a0: or r10, rax
    r10 = t320;

    // 0x140e137ae: or rbx, qword ptr [rbp - 0xe0]
    rbx = v6818;

    // 0x140e137b5: mov rax, qword ptr [rbp - 0x10]
    rax = v9146;

    // 0x140e137b9: sub rax, r10
    rax = t321;

    // 0x140e137bc: or rbx, qword ptr [rbp - 0x18]
    rbx = v8697;

    // 0x140e137c0: imul rax, rbx
    rax = v9582;

    // 0x140e137c8: or r11, qword ptr [rbp - 0x28]
    r11 = v9072;

    // 0x140e137d1: mov edx, r9d
    rdx = t322;

    // 0x140e137d4: and edx, edi
    rdx = t323;

    // 0x140e137d6: add edx, edx
    rdx = t324;

    // 0x140e137d8: lea r12d, [r9 + rdi]
    r12 = t325;

    // 0x140e137e1: and r12d, esi
    r12 = t326;

    // 0x140e137e4: neg edx
    rdx = t327;

    // 0x140e137e6: add edx, r9d
    rdx = t328;

    // 0x140e137e9: add edx, 0x42ecbeb
    rdx = t329;

    // 0x140e137ef: and edx, esi
    rdx = t330;

    // 0x140e137f1: mov r14, r9
    r14 = v9432;

    // 0x140e137f4: shr r14, 0x1e
    r14 = t331;

    // 0x140e137f8: mov r8, r9
    r8 = v9432;

    // 0x140e137fb: shr r8, 0x1d
    r8 = t332;

    // 0x140e137ff: and r8d, 0x1ceff830
    r8 = t333;

    // 0x140e1380c: setb r13b
    r13 = t334;

    // 0x140e13815: seta dil
    rdi = t335;

    // 0x140e13819: add r14d, r13d
    r14 = t336;

    // 0x140e13822: lea eax, [r14 + r12]
    rax = t337;

    // 0x140e13826: mov ecx, eax
    rcx = t337;

    // 0x140e13828: and ecx, esi
    rcx = t338;

    // 0x140e1382a: sub eax, r8d
    rax = t339;

    // 0x140e1382d: sub eax, edi
    rax = t340;

    // 0x140e1382f: and esi, eax
    rsi = t341;

    // 0x140e13831: shl rax, 0x1e
    rax = t342;

    // 0x140e13835: or rdx, rax
    rdx = t343;

    // 0x140e13838: shr r9, 0x3c
    r9 = t344;

    // 0x140e13843: sete al
    rax = t345;

    // 0x140e13846: and r13b, al
    r13 = t346;

    // 0x140e1384c: setb r14b
    r14 = t347;

    // 0x140e13850: or r14b, r13b
    r14 = t348;

    // 0x140e13855: seta al
    rax = t349;

    // 0x140e13858: or r8d, edi
    r8 = t350;

    // 0x140e1385b: neg r8d
    r8 = t351;

    // 0x140e13865: sete cl
    rcx = t352;

    // 0x140e13868: add r14b, r9b
    r14 = t353;

    // 0x140e1386b: and dil, cl
    rdi = t354;

    // 0x140e1386e: or dil, al
    rdi = t355;

    // 0x140e13871: sub r14b, dil
    r14 = t356;

    // 0x140e1387e: and rsi, rdx
    rsi = t357;

    // 0x140e13881: add r14b, 8
    r14 = t358;

    // 0x140e13885: movzx eax, r14b
    rax = t359;

    // 0x140e13889: shl rax, 0x3c
    rax = t360;

    // 0x140e1388d: sub rsi, r10
    rsi = t361;

    // 0x140e13890: add rsi, rax
    rsi = t362;

    // 0x140e13893: mov rax, qword ptr [rbp - 0x10]
    rax = v9597;

    // 0x140e13897: sub rsi, rax
    rsi = t363;

    // 0x140e1389a: add rax, r10
    rax = t364;

    // 0x140e1389d: imul rsi, r11
    rsi = v9965;

    // 0x140e138a1: add rsi, rax
    rsi = t365;

    // 0x140e138bf: and rdx, qword ptr [rbp - 0x48]
    rdx = t366;

    // 0x140e138c3: mov rax, qword ptr [rbp - 0x78]
    rax = v9159;

    // 0x140e138c7: sub rdx, rax
    rdx = t367;

    // 0x140e138ca: imul rdx, r11
    rdx = v10021;

    // 0x140e138ce: add rdx, rax
    rdx = t368;

    // 0x140e138df: mov r14, qword ptr [rbp - 0x58]
    r14 = v6786;

    // 0x140e138e7: mov rdi, qword ptr [rbp - 0x60]
    rdi = v8653;

    // 0x140e138eb: or rdi, qword ptr [rbp - 0x68]
    rdi = t369;

    // 0x140e138ef: mov r9, qword ptr [rbp - 0xc0]
    r9 = v8075;

    // 0x140e138f6: or rdi, r9
    rdi = t370;

    // 0x140e138f9: or rdi, qword ptr [rbp - 0x18]
    rdi = t371;

    // 0x140e138fd: mov r13, qword ptr [rbp - 0xb0]
    r13 = v8229;

    // 0x140e13904: or rdi, r13
    rdi = t372;

    // 0x140e13919: add r8, rcx
    r8 = v10047;

    // 0x140e1392e: add rdi, rcx
    rdi = v10105;

    // 0x140e13935: add rdi, r8
    rdi = v10095;

    // 0x140e13938: mov r14, qword ptr [rbp - 0x88]
    r14 = v9172;

    // 0x140e1393f: sub r14, qword ptr [rbp - 0x40]
    r14 = t373;

    // 0x140e13949: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8202;

    // 0x140e13950: or rcx, qword ptr [rbp - 0xd0]
    rcx = t374;

    // 0x140e13957: mov r12, qword ptr [rbp - 0x38]
    r12 = v6179;

    // 0x140e1395b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9411;

    // 0x140e13975: setne sil
    rsi = t375;

    // 0x140e13979: or sil, al
    rsi = t375;

    // 0x140e1397c: and sil, r15b
    rsi = t376;

    // 0x140e1397f: mov rax, r13
    rax = v10076;

    // 0x140e13982: or rax, r9
    rax = t377;

    // 0x140e13996: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7820;

    // 0x140e1399a: imul r15, rdi
    r15 = t378;

    // 0x140e139a8: add rdx, r15
    rdx = t379;

    // 0x140e139ab: imul rdx, rax
    rdx = t380;

    // 0x140e139af: sub r15, rdx
    r15 = t381;

    // 0x140e139bc: add r8, r15
    r8 = t382;

    // 0x140e139bf: mov rax, qword ptr [rbp - 0x60]
    rax = v8653;

    // 0x140e139c3: imul r8, rax
    r8 = v10274;

    // 0x140e139c7: mov r9, qword ptr [rbp - 0x18]
    r9 = v8697;

    // 0x140e139cb: or rax, r9
    rax = v10282;

    // 0x140e139ce: movzx ecx, sil
    rcx = t383;

    // 0x140e139d2: or rax, rcx
    rax = t384;

    // 0x140e139d5: or rax, r11
    rax = t385;

    // 0x140e139d8: imul rax, r14
    rax = t386;

    // 0x140e139dc: add rax, qword ptr [rbp - 0x40]
    rax = t387;

    // 0x140e139f2: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6799;

    // 0x140e139ff: mov r13, qword ptr [rbp - 0x48]
    r13 = v9198;

    // 0x140e13a03: mov rsi, r13
    rsi = v10364;

    // 0x140e13a06: shr rsi, cl
    rsi = t388;

    // 0x140e13a16: mov r14, qword ptr [rbp - 0xd8]
    r14 = v7999;

    // 0x140e13a1d: add r14, rcx
    r14 = t389;

    // 0x140e13a20: add rcx, rsi
    rcx = t390;

    // 0x140e13a23: sub rsi, r13
    rsi = t391;

    // 0x140e13a26: imul rsi, r11
    rsi = v10403;

    // 0x140e13a2a: imul r14, rbx
    r14 = v10387;

    // 0x140e13a2e: sub rcx, r14
    rcx = t392;

    // 0x140e13a31: imul rcx, r11
    rcx = v10419;

    // 0x140e13a35: or r11, rbx
    r11 = v9612;

    // 0x140e13a38: mov rbx, qword ptr [rbp - 0x90]
    rbx = v9185;

    // 0x140e13a3f: sub rbx, r10
    rbx = t393;

    // 0x140e13a42: imul r11, rbx
    r11 = v10440;

    // 0x140e13a46: add r11, r10
    r11 = t394;

    // 0x140e13a51: add rsi, r13
    rsi = t395;

    // 0x140e13a5c: add r14, rax
    r14 = t396;

    // 0x140e13a69: add rax, r14
    rax = t397;

    // 0x140e13a6c: add rax, rcx
    rax = t398;

    // 0x140e13a81: mov r10, qword ptr [rbp - 0x98]
    r10 = v9051;

    // 0x140e13a88: add rax, r10
    rax = t399;

    // 0x140e13a8b: add rax, qword ptr [rbp - 0xb8]
    rax = t400;

    // 0x140e13a92: imul rax, r9
    rax = v10539;

    // 0x140e13aa0: add rcx, rax
    rcx = t401;

    // 0x140e13ab5: add rax, r10
    rax = t402;

    // 0x140e13ac0: sub r15, r8
    r15 = t403;

    // 0x140e13acd: add rcx, r15
    rcx = t404;

    // 0x140e13ad0: imul rcx, r9
    rcx = v10603;

    // 0x140e13ade: mov rax, rdi
    rax = v10244;

    // 0x140e13ae1: imul rax, rsi
    rax = t405;

    // 0x140e13ae5: sub r15, rcx
    r15 = t406;

    // 0x140e13ae8: add rsi, r15
    rsi = t407;

    // 0x140e13aeb: imul rsi, qword ptr [rbp - 0x28]
    rsi = v10631;

    // 0x140e13af0: sub r15, rsi
    r15 = t408;

    // 0x140e13afd: add rdi, r15
    rdi = t409;

    // 0x140e13b05: add rax, qword ptr [rbp - 0xe8]
    rax = t410;

    // 0x140e13b0c: add rax, rdx
    rax = t411;

    // 0x140e13b0f: add rax, r8
    rax = t412;

    // 0x140e13b12: add rax, rcx
    rax = t413;

    // 0x140e13b15: add rax, rsi
    rax = t414;

    // 0x140e13b18: add rax, rdi
    rax = v10697;

    // 0x140e13b25: add rcx, rax
    rcx = t415;

    // 0x140e13b28: add rcx, qword ptr [rbp - 0x20]
    rcx = t416;

    // 0x140e13b33: pop rbp
    rbp = v6757;

    // 0x140391608: mov rsp, r12
    rsp = v10161;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9985;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10033;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10125;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10319;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10452;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10471;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10508;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140391618: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14001833f: mov rax, rcx
    rax = v10757;

    // 0x140018342: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14001834c: mov r10, rcx
    r10 = v10757;

    // 0x14001834f: imul r10, r9
    r10 = t417;

    // 0x140018353: mov r11, r10
    r11 = v10841;

    // 0x140018356: shr r11, 0x20
    r11 = t418;

    // 0x14001835a: mov rcx, r10
    rcx = v10841;

    // 0x14001835d: shr rcx, 0x3c
    rcx = t419;

    // 0x140018361: shr r11, cl
    r11 = t420;

    // 0x140018364: xor r11, r10
    r11 = t421;

    // 0x140018367: imul r11, r9
    r11 = t422;

    // 0x14001836b: xor r11, rax
    r11 = t423;

    // 0x14001836e: shl rdx, 0x3b
    rdx = t424;

    // 0x140018372: or rdx, r8
    rdx = t425;

    // 0x14001837f: imul r8, r11
    r8 = t426;

    // 0x14001838d: xor rcx, rax
    rcx = t427;

    // 0x140018390: xor rcx, r8
    rcx = t428;

    // 0x14001839d: imul rax, r11
    rax = t429;

    // 0x1400183a8: sub r8, rax
    r8 = t430;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t431;
    *(uint8_t*)0x7fff001fee4e = t432;
    *(uint8_t*)0x7fff001fee4d = t433;
    *(uint8_t*)0x7fff001fee4c = t434;
    *(uint8_t*)0x7fff001fee4b = t435;
    *(uint8_t*)0x7fff001fee4a = t436;
    *(uint8_t*)0x7fff001fee49 = t437;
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
    *(uint8_t*)0x7fff001fee77 = t438;
    *(uint8_t*)0x7fff001fee76 = t439;
    *(uint8_t*)0x7fff001fee75 = t440;
    *(uint8_t*)0x7fff001fee74 = t441;
    *(uint8_t*)0x7fff001fee73 = t442;
    *(uint8_t*)0x7fff001fee72 = t443;
    *(uint8_t*)0x7fff001fee71 = t444;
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
    *(uint8_t*)0x7fff001fee97 = t445;
    *(uint8_t*)0x7fff001fee96 = t446;
    *(uint8_t*)0x7fff001fee95 = t447;
    *(uint8_t*)0x7fff001fee94 = t448;
    *(uint8_t*)0x7fff001fee93 = t449;
    *(uint8_t*)0x7fff001fee92 = t450;
    *(uint8_t*)0x7fff001fee91 = t451;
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
    *(uint8_t*)0x7fff001feecf = t452;
    *(uint8_t*)0x7fff001feece = t453;
    *(uint8_t*)0x7fff001feecd = t454;
    *(uint8_t*)0x7fff001feecc = t455;
    *(uint8_t*)0x7fff001feecb = t456;
    *(uint8_t*)0x7fff001feeca = t457;
    *(uint8_t*)0x7fff001feec9 = t458;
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
    *(uint8_t*)0x7fff001fee27 = t459;
    *(uint8_t*)0x7fff001fee26 = t460;
    *(uint8_t*)0x7fff001fee25 = t461;
    *(uint8_t*)0x7fff001fee24 = t462;
    *(uint8_t*)0x7fff001fee23 = t463;
    *(uint8_t*)0x7fff001fee22 = t464;
    *(uint8_t*)0x7fff001fee21 = t465;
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
    *(uint8_t*)0x7fff001fef2f = t466;
    *(uint8_t*)0x7fff001fef2e = t467;
    *(uint8_t*)0x7fff001fef2d = t468;
    *(uint8_t*)0x7fff001fef2c = t469;
    *(uint8_t*)0x7fff001fef2b = t470;
    *(uint8_t*)0x7fff001fef2a = t471;
    *(uint8_t*)0x7fff001fef29 = t472;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t473;
    *(uint8_t*)0x7fff001fef3e = t474;
    *(uint8_t*)0x7fff001fef3d = t475;
    *(uint8_t*)0x7fff001fef3c = t476;
    *(uint8_t*)0x7fff001fef3b = t477;
    *(uint8_t*)0x7fff001fef3a = t478;
    *(uint8_t*)0x7fff001fef39 = t479;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t480;
    *(uint8_t*)0x7fff001fef46 = t481;
    *(uint8_t*)0x7fff001fef45 = t482;
    *(uint8_t*)0x7fff001fef44 = t483;
    *(uint8_t*)0x7fff001fef43 = t484;
    *(uint8_t*)0x7fff001fef42 = t485;
    *(uint8_t*)0x7fff001fef41 = t486;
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
    *(uint8_t*)0x7fff001fef67 = t487;
    *(uint8_t*)0x7fff001fef66 = t488;
    *(uint8_t*)0x7fff001fef65 = t489;
    *(uint8_t*)0x7fff001fef64 = t490;
    *(uint8_t*)0x7fff001fef63 = t491;
    *(uint8_t*)0x7fff001fef62 = t492;
    *(uint8_t*)0x7fff001fef61 = t493;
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
    *(uint8_t*)0x7fff001fef97 = t494;
    *(uint8_t*)0x7fff001fef96 = t495;
    *(uint8_t*)0x7fff001fef95 = t496;
    *(uint8_t*)0x7fff001fef94 = t497;
    *(uint8_t*)0x7fff001fef93 = t498;
    *(uint8_t*)0x7fff001fef92 = t499;
    *(uint8_t*)0x7fff001fef91 = t500;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t501;
    *(uint8_t*)0x7fff001fef9e = t502;
    *(uint8_t*)0x7fff001fef9d = t503;
    *(uint8_t*)0x7fff001fef9c = t504;
    *(uint8_t*)0x7fff001fef9b = t505;
    *(uint8_t*)0x7fff001fef9a = t506;
    *(uint8_t*)0x7fff001fef99 = t507;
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
    *(uint8_t*)0x7fff001fefb7 = t508;
    *(uint8_t*)0x7fff001fefb6 = t509;
    *(uint8_t*)0x7fff001fefb5 = t510;
    *(uint8_t*)0x7fff001fefb4 = t511;
    *(uint8_t*)0x7fff001fefb3 = t512;
    *(uint8_t*)0x7fff001fefb2 = t513;
    *(uint8_t*)0x7fff001fefb1 = t514;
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

    // 0x14042c947: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1416720ce: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1416720dc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1416720f1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140e12e6d: push rbp
    *(uint8_t*)0x7fff001fee37 = t487;
    *(uint8_t*)0x7fff001fee36 = t488;
    *(uint8_t*)0x7fff001fee35 = t489;
    *(uint8_t*)0x7fff001fee34 = t490;
    *(uint8_t*)0x7fff001fee33 = t491;
    *(uint8_t*)0x7fff001fee32 = t492;
    *(uint8_t*)0x7fff001fee31 = t493;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e12e88: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v2807;

    // 0x140e12ea0: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa15b22c8d811ecbb;

    // 0x140e12ea6: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v2839;

    // 0x140e12eb9: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa15b22c8d811ecbc;

    // 0x140e12ec2: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2869;

    // 0x140e12f5c: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e12f9e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e12fe3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e13021: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3282;

    // 0x140e13031: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7f94c9131a1a9ffa;

    // 0x140e13087: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x140e13093: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v3406;

    // 0x140e130b1: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3318;

    // 0x140e130b8: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3454;

    // 0x140e1316a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t515;
    *(uint8_t*)0x7fff001fed8e = t516;
    *(uint8_t*)0x7fff001fed8d = t517;
    *(uint8_t*)0x7fff001fed8c = t518;
    *(uint8_t*)0x7fff001fed8b = t519;
    *(uint8_t*)0x7fff001fed8a = t520;
    *(uint8_t*)0x7fff001fed89 = t521;
    *(uint64_t*)0x7fff001fed88 = v3473;

    // 0x140e131a4: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v3737;

    // 0x140e131ed: cmp r11, rcx
    *(bytes<0>*)<sym> = t522;

    // 0x140e131f8: and eax, esi
    *(bytes<0>*)<sym> = t523;

    // 0x140e131fa: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t524;
    *(uint8_t*)0x7fff001fedce = t525;
    *(uint8_t*)0x7fff001fedcd = t526;
    *(uint8_t*)0x7fff001fedcc = t527;
    *(uint8_t*)0x7fff001fedcb = t528;
    *(uint8_t*)0x7fff001fedca = t529;
    *(uint8_t*)0x7fff001fedc9 = t530;
    *(uint64_t*)0x7fff001fedc8 = v3841;

    // 0x140e1320c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb3f0d0853f485d17;

    // 0x140e1321f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb3f0d0853f485d18;

    // 0x140e132e1: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v4096;

    // 0x140e132fc: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t531;
    *(uint8_t*)0x7fff001fed66 = t532;
    *(uint8_t*)0x7fff001fed65 = t533;
    *(uint8_t*)0x7fff001fed64 = t534;
    *(uint8_t*)0x7fff001fed63 = t535;
    *(uint8_t*)0x7fff001fed62 = t536;
    *(uint8_t*)0x7fff001fed61 = t537;
    *(uint64_t*)0x7fff001fed60 = v4123;

    // 0x140e13317: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = t538;
    *(uint8_t*)0x7fff001fed5e = t539;
    *(uint8_t*)0x7fff001fed5d = t540;
    *(uint8_t*)0x7fff001fed5c = t541;
    *(uint8_t*)0x7fff001fed5b = t542;
    *(uint8_t*)0x7fff001fed5a = t543;
    *(uint8_t*)0x7fff001fed59 = t544;
    *(uint64_t*)0x7fff001fed58 = v4020;

    // 0x140e13350: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t545;
    *(uint8_t*)0x7fff001fed6e = t546;
    *(uint8_t*)0x7fff001fed6d = t547;
    *(uint8_t*)0x7fff001fed6c = t548;
    *(uint8_t*)0x7fff001fed6b = t549;
    *(uint8_t*)0x7fff001fed6a = t550;
    *(uint8_t*)0x7fff001fed69 = t551;
    *(uint64_t*)0x7fff001fed68 = v4223;

    // 0x140e1336b: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v4247;

    // 0x140e134b4: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v2820;

    // 0x140e134cb: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4671;

    // 0x140e134ec: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4715;

    // 0x140e1351c: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4784;

    // 0x140e1352c: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t552;
    *(uint8_t*)0x7fff001fedc6 = t553;
    *(uint8_t*)0x7fff001fedc5 = t554;
    *(uint8_t*)0x7fff001fedc4 = t555;
    *(uint8_t*)0x7fff001fedc3 = t556;
    *(uint8_t*)0x7fff001fedc2 = t557;
    *(uint8_t*)0x7fff001fedc1 = t558;
    *(uint64_t*)0x7fff001fedc0 = v4661;

    // 0x140e13618: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v5069;

    // 0x140e13626: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5090;

    // 0x140e13662: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t559;
    *(uint8_t*)0x7fff001fee26 = t560;
    *(uint8_t*)0x7fff001fee25 = t561;
    *(uint8_t*)0x7fff001fee24 = t562;
    *(uint8_t*)0x7fff001fee23 = t563;
    *(uint8_t*)0x7fff001fee22 = t564;
    *(uint8_t*)0x7fff001fee21 = t565;
    *(uint64_t*)0x7fff001fee20 = v5164;

    // 0x140e1366b: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t566;
    *(uint8_t*)0x7fff001fedbe = t567;
    *(uint8_t*)0x7fff001fedbd = t568;
    *(uint8_t*)0x7fff001fedbc = t569;
    *(uint8_t*)0x7fff001fedbb = t570;
    *(uint8_t*)0x7fff001fedba = t571;
    *(uint8_t*)0x7fff001fedb9 = t572;
    *(uint64_t*)0x7fff001fedb8 = v5177;

    // 0x140e13677: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t573;
    *(uint8_t*)0x7fff001fedae = t574;
    *(uint8_t*)0x7fff001fedad = t575;
    *(uint8_t*)0x7fff001fedac = t576;
    *(uint8_t*)0x7fff001fedab = t577;
    *(uint8_t*)0x7fff001fedaa = t578;
    *(uint8_t*)0x7fff001feda9 = t579;
    *(uint64_t*)0x7fff001feda8 = v5190;

    // 0x140e13686: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t580;
    *(uint8_t*)0x7fff001feda6 = t581;
    *(uint8_t*)0x7fff001feda5 = t582;
    *(uint8_t*)0x7fff001feda4 = t583;
    *(uint8_t*)0x7fff001feda3 = t584;
    *(uint8_t*)0x7fff001feda2 = t585;
    *(uint8_t*)0x7fff001feda1 = t586;
    *(uint64_t*)0x7fff001feda0 = v5203;

    // 0x140e13695: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t587;
    *(uint8_t*)0x7fff001fedee = t588;
    *(uint8_t*)0x7fff001feded = t589;
    *(uint8_t*)0x7fff001fedec = t590;
    *(uint8_t*)0x7fff001fedeb = t591;
    *(uint8_t*)0x7fff001fedea = t592;
    *(uint8_t*)0x7fff001fede9 = t593;
    *(uint64_t*)0x7fff001fede8 = v5216;

    // 0x140e136a1: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v5229;

    // 0x140e136b4: mov qword ptr [r12 + rcx], rbx
    *(uint8_t*)0x7fff001fed3f = 0x99;
    *(uint8_t*)0x7fff001fed3e = 0xb9;
    *(uint8_t*)0x7fff001fed3d = 0xe;
    *(uint8_t*)0x7fff001fed3c = 0xa4;
    *(uint8_t*)0x7fff001fed3b = 0x2a;
    *(uint8_t*)0x7fff001fed3a = 0x9a;
    *(uint8_t*)0x7fff001fed39 = 0xc;
    *(uint64_t*)0x7fff001fed38 = v5244;

    // 0x140e136d1: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5e19569ead9834df;

    // 0x140e1372e: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v5345;

    // 0x140e13735: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t594;
    *(uint8_t*)0x7fff001fee16 = t595;
    *(uint8_t*)0x7fff001fee15 = t596;
    *(uint8_t*)0x7fff001fee14 = t597;
    *(uint8_t*)0x7fff001fee13 = t598;
    *(uint8_t*)0x7fff001fee12 = t599;
    *(uint8_t*)0x7fff001fee11 = t600;
    *(uint64_t*)0x7fff001fee10 = v5429;

    // 0x140e1377f: and edi, 0xa5dc75b
    *(bytes<0>*)<sym> = t601;

    // 0x140e13785: cmp rsi, rdx
    *(bytes<0>*)<sym> = t602;

    // 0x140e13788: adc r10d, 0
    *(bytes<0>*)<sym> = t603;

    // 0x140e1378f: cmp rsi, rax
    *(bytes<0>*)<sym> = t604;

    // 0x140e13792: sbb r10d, edi
    *(bytes<0>*)<sym> = t605;

    // 0x140e13795: add r10d, 0x52ee3ad
    *(bytes<0>*)<sym> = t606;

    // 0x140e137c4: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t607;
    *(uint8_t*)0x7fff001fee26 = t608;
    *(uint8_t*)0x7fff001fee25 = t609;
    *(uint8_t*)0x7fff001fee24 = t610;
    *(uint8_t*)0x7fff001fee23 = t611;
    *(uint8_t*)0x7fff001fee22 = t612;
    *(uint8_t*)0x7fff001fee21 = t613;
    *(uint64_t*)0x7fff001fee20 = v5615;

    // 0x140e137d1: mov edx, r9d
    *(bytes<0>*)<sym> = t614;

    // 0x140e137d4: and edx, edi
    *(bytes<0>*)<sym> = t615;

    // 0x140e137d6: add edx, edx
    *(bytes<0>*)<sym> = t616;

    // 0x140e137d8: lea r12d, [r9 + rdi]
    *(bytes<0>*)<sym> = t617;

    // 0x140e137e1: and r12d, esi
    *(bytes<0>*)<sym> = t618;

    // 0x140e137e4: neg edx
    *(bytes<0>*)<sym> = t619;

    // 0x140e137e6: add edx, r9d
    *(bytes<0>*)<sym> = t620;

    // 0x140e137e9: add edx, 0x42ecbeb
    *(bytes<0>*)<sym> = t621;

    // 0x140e137ef: and edx, esi
    *(bytes<0>*)<sym> = t622;

    // 0x140e137ff: and r8d, 0x1ceff830
    *(bytes<0>*)<sym> = t623;

    // 0x140e13809: cmp r12d, edi
    *(bytes<0>*)<sym> = t624;

    // 0x140e13812: cmp edx, r12d
    *(bytes<0>*)<sym> = t625;

    // 0x140e13819: add r14d, r13d
    *(bytes<0>*)<sym> = t626;

    // 0x140e13822: lea eax, [r14 + r12]
    *(bytes<0>*)<sym> = t627;

    // 0x140e13828: and ecx, esi
    *(bytes<0>*)<sym> = t628;

    // 0x140e1382a: sub eax, r8d
    *(bytes<0>*)<sym> = t629;

    // 0x140e1382d: sub eax, edi
    *(bytes<0>*)<sym> = t630;

    // 0x140e1382f: and esi, eax
    *(bytes<0>*)<sym> = t631;

    // 0x140e1383c: test r14d, 0x3fffffff
    *(bytes<0>*)<sym> = t632;

    // 0x140e13849: cmp ecx, r12d
    *(bytes<0>*)<sym> = t633;

    // 0x140e13853: cmp esi, ecx
    *(bytes<0>*)<sym> = t634;

    // 0x140e13858: or r8d, edi
    *(bytes<0>*)<sym> = t635;

    // 0x140e1385b: neg r8d
    *(bytes<0>*)<sym> = t636;

    // 0x140e1385e: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t637;

    // 0x140e13885: movzx eax, r14b
    *(bytes<0>*)<sym> = t638;
    *(bytes<0>*)<sym> = t639;

    // 0x140e1395f: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t640;
    *(uint8_t*)0x7fff001fee46 = t641;
    *(uint8_t*)0x7fff001fee45 = t642;
    *(uint8_t*)0x7fff001fee44 = t643;
    *(uint8_t*)0x7fff001fee43 = t644;
    *(uint8_t*)0x7fff001fee42 = t645;
    *(uint8_t*)0x7fff001fee41 = t646;
    *(uint64_t*)0x7fff001fee40 = v6181;

    // 0x140e13963: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t647;
    *(uint8_t*)0x7fff001fee4e = t648;
    *(uint8_t*)0x7fff001fee4d = t649;
    *(uint8_t*)0x7fff001fee4c = t650;
    *(uint8_t*)0x7fff001fee4b = t651;
    *(uint8_t*)0x7fff001fee4a = t652;
    *(uint8_t*)0x7fff001fee49 = t653;
    *(uint64_t*)0x7fff001fee48 = v6003;

    // 0x140e13968: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t654;
    *(uint8_t*)0x7fff001fee76 = t655;
    *(uint8_t*)0x7fff001fee75 = t656;
    *(uint8_t*)0x7fff001fee74 = t657;
    *(uint8_t*)0x7fff001fee73 = t658;
    *(uint8_t*)0x7fff001fee72 = t659;
    *(uint8_t*)0x7fff001fee71 = t660;
    *(uint64_t*)0x7fff001fee70 = v6051;

    // 0x140e1396d: mov qword ptr [r12 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v6143;

    // 0x140e139ce: movzx ecx, sil
    *(bytes<0>*)<sym> = t661;
    *(bytes<0>*)<sym> = t662;

    // 0x140e139e0: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t663;
    *(uint8_t*)0x7fff001fef46 = t664;
    *(uint8_t*)0x7fff001fef45 = t665;
    *(uint8_t*)0x7fff001fef44 = t666;
    *(uint8_t*)0x7fff001fef43 = t667;
    *(uint8_t*)0x7fff001fef42 = t668;
    *(uint8_t*)0x7fff001fef41 = t669;
    *(uint64_t*)0x7fff001fef40 = v6337;

    // 0x140e13a49: mov qword ptr [r12 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t670;
    *(uint8_t*)0x7fff001fef96 = t671;
    *(uint8_t*)0x7fff001fef95 = t672;
    *(uint8_t*)0x7fff001fef94 = t673;
    *(uint8_t*)0x7fff001fef93 = t674;
    *(uint8_t*)0x7fff001fef92 = t675;
    *(uint8_t*)0x7fff001fef91 = t676;
    *(uint64_t*)0x7fff001fef90 = v6470;

    // 0x140e13a54: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t677;
    *(uint8_t*)0x7fff001fef9e = t678;
    *(uint8_t*)0x7fff001fef9d = t679;
    *(uint8_t*)0x7fff001fef9c = t680;
    *(uint8_t*)0x7fff001fef9b = t681;
    *(uint8_t*)0x7fff001fef9a = t682;
    *(uint8_t*)0x7fff001fef99 = t683;
    *(uint64_t*)0x7fff001fef98 = v6489;

    // 0x140e13a6f: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t684;
    *(uint8_t*)0x7fff001fefb6 = t685;
    *(uint8_t*)0x7fff001fefb5 = t686;
    *(uint8_t*)0x7fff001fefb4 = t687;
    *(uint8_t*)0x7fff001fefb3 = t688;
    *(uint8_t*)0x7fff001fefb2 = t689;
    *(uint8_t*)0x7fff001fefb1 = t690;
    *(uint64_t*)0x7fff001fefb0 = v6526;

    // 0x140e13aa3: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6571;

    // 0x140e13ab8: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6592;

    // 0x140e12e6d: push rbp
    *(uint8_t*)0x7fff001fee37 = t691;
    *(uint8_t*)0x7fff001fee36 = t692;
    *(uint8_t*)0x7fff001fee35 = t693;
    *(uint8_t*)0x7fff001fee34 = t694;
    *(uint8_t*)0x7fff001fee33 = t695;
    *(uint8_t*)0x7fff001fee32 = t696;
    *(uint8_t*)0x7fff001fee31 = t697;
    *(uint64_t*)0x7fff001fee30 = v6757;

    // 0x140e12e88: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6786;

    // 0x140e12ea0: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4574a430435a15c3;

    // 0x140e12ea6: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6818;

    // 0x140e12eb9: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4574a430435a15c4;

    // 0x140e12ec2: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6848;

    // 0x140e12f5c: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e12f9e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e12fcc: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x140e12fe3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e12ff0: mov dword ptr [rbp - 0x10], r8d
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x140e13021: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7261;

    // 0x140e13031: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x23ae4a7a8562c902;

    // 0x140e13087: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v6179;

    // 0x140e13093: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v7385;

    // 0x140e130b1: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7297;

    // 0x140e130b8: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v7433;

    // 0x140e1316a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t698;
    *(uint8_t*)0x7fff001fed8e = t699;
    *(uint8_t*)0x7fff001fed8d = t700;
    *(uint8_t*)0x7fff001fed8c = t701;
    *(uint8_t*)0x7fff001fed8b = t702;
    *(uint8_t*)0x7fff001fed8a = t703;
    *(uint8_t*)0x7fff001fed89 = t704;
    *(uint64_t*)0x7fff001fed88 = v7452;

    // 0x140e131a4: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x2;
    *(uint64_t*)0x7fff001fed90 = v7716;

    // 0x140e131ed: cmp r11, rcx
    *(bytes<0>*)<sym> = t705;

    // 0x140e131f8: and eax, esi
    *(bytes<0>*)<sym> = t706;

    // 0x140e131fa: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t707;
    *(uint8_t*)0x7fff001fedce = t708;
    *(uint8_t*)0x7fff001fedcd = t709;
    *(uint8_t*)0x7fff001fedcc = t710;
    *(uint8_t*)0x7fff001fedcb = t711;
    *(uint8_t*)0x7fff001fedca = t712;
    *(uint8_t*)0x7fff001fedc9 = t713;
    *(uint64_t*)0x7fff001fedc8 = v7820;

    // 0x140e1320c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x580a51ecaa90861f;

    // 0x140e1320f: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140e1321f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x580a51ecaa908620;

    // 0x140e132e1: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8075;

    // 0x140e132fc: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t714;
    *(uint8_t*)0x7fff001fed66 = t715;
    *(uint8_t*)0x7fff001fed65 = t716;
    *(uint8_t*)0x7fff001fed64 = t717;
    *(uint8_t*)0x7fff001fed63 = t718;
    *(uint8_t*)0x7fff001fed62 = t719;
    *(uint8_t*)0x7fff001fed61 = t720;
    *(uint64_t*)0x7fff001fed60 = v8102;

    // 0x140e13317: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = t721;
    *(uint8_t*)0x7fff001fed5e = t722;
    *(uint8_t*)0x7fff001fed5d = t723;
    *(uint8_t*)0x7fff001fed5c = t724;
    *(uint8_t*)0x7fff001fed5b = t725;
    *(uint8_t*)0x7fff001fed5a = t726;
    *(uint8_t*)0x7fff001fed59 = t727;
    *(uint64_t*)0x7fff001fed58 = v7999;

    // 0x140e13350: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t728;
    *(uint8_t*)0x7fff001fed6e = t729;
    *(uint8_t*)0x7fff001fed6d = t730;
    *(uint8_t*)0x7fff001fed6c = t731;
    *(uint8_t*)0x7fff001fed6b = t732;
    *(uint8_t*)0x7fff001fed6a = t733;
    *(uint8_t*)0x7fff001fed69 = t734;
    *(uint64_t*)0x7fff001fed68 = v8202;

    // 0x140e13361: movzx ecx, sil
    *(bytes<0>*)<sym> = t735;
    *(bytes<0>*)<sym> = t736;

    // 0x140e13365: and r8d, ecx
    *(bytes<0>*)<sym> = t737;

    // 0x140e1336b: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t738;
    *(uint8_t*)0x7fff001fed86 = t739;
    *(uint8_t*)0x7fff001fed85 = t740;
    *(uint8_t*)0x7fff001fed84 = t741;
    *(uint8_t*)0x7fff001fed83 = t742;
    *(uint8_t*)0x7fff001fed82 = t743;
    *(uint8_t*)0x7fff001fed81 = t744;
    *(uint64_t*)0x7fff001fed80 = v8229;

    // 0x140e134a8: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x1c;

    // 0x140e134b4: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0xde;
    *(uint8_t*)0x7fff001fede6 = 0xfd;
    *(uint8_t*)0x7fff001fede5 = 0x22;
    *(uint8_t*)0x7fff001fede4 = 0xa3;
    *(uint8_t*)0x7fff001fede3 = 0x73;
    *(uint8_t*)0x7fff001fede2 = 0xde;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6799;

    // 0x140e134cb: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8653;

    // 0x140e134ec: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8697;

    // 0x140e1351c: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x7f;
    *(uint8_t*)0x7fff001fed7e = 0x4;
    *(uint8_t*)0x7fff001fed7d = 0xcf;
    *(uint8_t*)0x7fff001fed7c = 0x45;
    *(uint8_t*)0x7fff001fed7b = 0xea;
    *(uint8_t*)0x7fff001fed7a = 0x57;
    *(uint8_t*)0x7fff001fed79 = 0x51;
    *(uint64_t*)0x7fff001fed78 = v8766;

    // 0x140e1352c: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t745;
    *(uint8_t*)0x7fff001fedc6 = t746;
    *(uint8_t*)0x7fff001fedc5 = t747;
    *(uint8_t*)0x7fff001fedc4 = t748;
    *(uint8_t*)0x7fff001fedc3 = t749;
    *(uint8_t*)0x7fff001fedc2 = t750;
    *(uint8_t*)0x7fff001fedc1 = t751;
    *(uint64_t*)0x7fff001fedc0 = v8643;

    // 0x140e13618: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t752;
    *(uint8_t*)0x7fff001fed9e = t753;
    *(uint8_t*)0x7fff001fed9d = t754;
    *(uint8_t*)0x7fff001fed9c = t755;
    *(uint8_t*)0x7fff001fed9b = t756;
    *(uint8_t*)0x7fff001fed9a = t757;
    *(uint8_t*)0x7fff001fed99 = t758;
    *(uint64_t*)0x7fff001fed98 = v9051;

    // 0x140e13626: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9072;

    // 0x140e13662: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t759;
    *(uint8_t*)0x7fff001fee26 = t760;
    *(uint8_t*)0x7fff001fee25 = t761;
    *(uint8_t*)0x7fff001fee24 = t762;
    *(uint8_t*)0x7fff001fee23 = t763;
    *(uint8_t*)0x7fff001fee22 = t764;
    *(uint8_t*)0x7fff001fee21 = t765;
    *(uint64_t*)0x7fff001fee20 = v9146;

    // 0x140e1366b: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t766;
    *(uint8_t*)0x7fff001fedbe = t767;
    *(uint8_t*)0x7fff001fedbd = t768;
    *(uint8_t*)0x7fff001fedbc = t769;
    *(uint8_t*)0x7fff001fedbb = t770;
    *(uint8_t*)0x7fff001fedba = t771;
    *(uint8_t*)0x7fff001fedb9 = t772;
    *(uint64_t*)0x7fff001fedb8 = v9159;

    // 0x140e13677: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t773;
    *(uint8_t*)0x7fff001fedae = t774;
    *(uint8_t*)0x7fff001fedad = t775;
    *(uint8_t*)0x7fff001fedac = t776;
    *(uint8_t*)0x7fff001fedab = t777;
    *(uint8_t*)0x7fff001fedaa = t778;
    *(uint8_t*)0x7fff001feda9 = t779;
    *(uint64_t*)0x7fff001feda8 = v9172;

    // 0x140e13686: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t780;
    *(uint8_t*)0x7fff001feda6 = t781;
    *(uint8_t*)0x7fff001feda5 = t782;
    *(uint8_t*)0x7fff001feda4 = t783;
    *(uint8_t*)0x7fff001feda3 = t784;
    *(uint8_t*)0x7fff001feda2 = t785;
    *(uint8_t*)0x7fff001feda1 = t786;
    *(uint64_t*)0x7fff001feda0 = v9185;

    // 0x140e13695: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t787;
    *(uint8_t*)0x7fff001fedee = t788;
    *(uint8_t*)0x7fff001feded = t789;
    *(uint8_t*)0x7fff001fedec = t790;
    *(uint8_t*)0x7fff001fedeb = t791;
    *(uint8_t*)0x7fff001fedea = t792;
    *(uint8_t*)0x7fff001fede9 = t793;
    *(uint64_t*)0x7fff001fede8 = v9198;

    // 0x140e136a1: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0xcc;
    *(uint8_t*)0x7fff001fedf6 = 0x3c;
    *(uint8_t*)0x7fff001fedf5 = 0xfd;
    *(uint8_t*)0x7fff001fedf4 = 0x68;
    *(uint8_t*)0x7fff001fedf3 = 0x7d;
    *(uint8_t*)0x7fff001fedf2 = 0xab;
    *(uint8_t*)0x7fff001fedf1 = 0xa1;
    *(uint64_t*)0x7fff001fedf0 = v9211;

    // 0x140e136b4: mov qword ptr [r12 + rcx], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x83;
    *(uint64_t*)0x7fff001ff008 = v9226;

    // 0x140e136d1: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5e19569ead9834df;

    // 0x140e1372e: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9327;

    // 0x140e13735: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t794;
    *(uint8_t*)0x7fff001fee16 = t795;
    *(uint8_t*)0x7fff001fee15 = t796;
    *(uint8_t*)0x7fff001fee14 = t797;
    *(uint8_t*)0x7fff001fee13 = t798;
    *(uint8_t*)0x7fff001fee12 = t799;
    *(uint8_t*)0x7fff001fee11 = t800;
    *(uint64_t*)0x7fff001fee10 = v9411;

    // 0x140e1377f: and edi, 0xa5dc75b
    *(bytes<0>*)<sym> = t801;

    // 0x140e13785: cmp rsi, rdx
    *(bytes<0>*)<sym> = t802;

    // 0x140e13788: adc r10d, 0
    *(bytes<0>*)<sym> = t803;

    // 0x140e1378f: cmp rsi, rax
    *(bytes<0>*)<sym> = t804;

    // 0x140e13792: sbb r10d, edi
    *(bytes<0>*)<sym> = t805;

    // 0x140e13795: add r10d, 0x52ee3ad
    *(bytes<0>*)<sym> = t806;

    // 0x140e137c4: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t807;
    *(uint8_t*)0x7fff001fee26 = t808;
    *(uint8_t*)0x7fff001fee25 = t809;
    *(uint8_t*)0x7fff001fee24 = t810;
    *(uint8_t*)0x7fff001fee23 = t811;
    *(uint8_t*)0x7fff001fee22 = t812;
    *(uint8_t*)0x7fff001fee21 = t813;
    *(uint64_t*)0x7fff001fee20 = v9597;

    // 0x140e137d1: mov edx, r9d
    *(bytes<0>*)<sym> = t814;

    // 0x140e137d4: and edx, edi
    *(bytes<0>*)<sym> = t815;

    // 0x140e137d6: add edx, edx
    *(bytes<0>*)<sym> = t816;

    // 0x140e137d8: lea r12d, [r9 + rdi]
    *(bytes<0>*)<sym> = t817;

    // 0x140e137e1: and r12d, esi
    *(bytes<0>*)<sym> = t818;

    // 0x140e137e4: neg edx
    *(bytes<0>*)<sym> = t819;

    // 0x140e137e6: add edx, r9d
    *(bytes<0>*)<sym> = t820;

    // 0x140e137e9: add edx, 0x42ecbeb
    *(bytes<0>*)<sym> = t821;

    // 0x140e137ef: and edx, esi
    *(bytes<0>*)<sym> = t822;

    // 0x140e137ff: and r8d, 0x1ceff830
    *(bytes<0>*)<sym> = t823;

    // 0x140e13809: cmp r12d, edi
    *(bytes<0>*)<sym> = t824;

    // 0x140e13812: cmp edx, r12d
    *(bytes<0>*)<sym> = t825;

    // 0x140e13819: add r14d, r13d
    *(bytes<0>*)<sym> = t826;

    // 0x140e13822: lea eax, [r14 + r12]
    *(bytes<0>*)<sym> = t827;

    // 0x140e13828: and ecx, esi
    *(bytes<0>*)<sym> = t828;

    // 0x140e1382a: sub eax, r8d
    *(bytes<0>*)<sym> = t829;

    // 0x140e1382d: sub eax, edi
    *(bytes<0>*)<sym> = t830;

    // 0x140e1382f: and esi, eax
    *(bytes<0>*)<sym> = t831;

    // 0x140e1383c: test r14d, 0x3fffffff
    *(bytes<0>*)<sym> = t832;

    // 0x140e13849: cmp ecx, r12d
    *(bytes<0>*)<sym> = t833;

    // 0x140e13853: cmp esi, ecx
    *(bytes<0>*)<sym> = t834;

    // 0x140e13858: or r8d, edi
    *(bytes<0>*)<sym> = t835;

    // 0x140e1385b: neg r8d
    *(bytes<0>*)<sym> = t836;

    // 0x140e1385e: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t837;

    // 0x140e13885: movzx eax, r14b
    *(bytes<0>*)<sym> = t838;
    *(bytes<0>*)<sym> = t839;

    // 0x140e1395f: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t840;
    *(uint8_t*)0x7fff001fee46 = t841;
    *(uint8_t*)0x7fff001fee45 = t842;
    *(uint8_t*)0x7fff001fee44 = t843;
    *(uint8_t*)0x7fff001fee43 = t844;
    *(uint8_t*)0x7fff001fee42 = t845;
    *(uint8_t*)0x7fff001fee41 = t846;
    *(uint64_t*)0x7fff001fee40 = v10163;

    // 0x140e13963: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t847;
    *(uint8_t*)0x7fff001fee4e = t848;
    *(uint8_t*)0x7fff001fee4d = t849;
    *(uint8_t*)0x7fff001fee4c = t850;
    *(uint8_t*)0x7fff001fee4b = t851;
    *(uint8_t*)0x7fff001fee4a = t852;
    *(uint8_t*)0x7fff001fee49 = t853;
    *(uint64_t*)0x7fff001fee48 = v9985;

    // 0x140e13968: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t854;
    *(uint8_t*)0x7fff001fee76 = t855;
    *(uint8_t*)0x7fff001fee75 = t856;
    *(uint8_t*)0x7fff001fee74 = t857;
    *(uint8_t*)0x7fff001fee73 = t858;
    *(uint8_t*)0x7fff001fee72 = t859;
    *(uint8_t*)0x7fff001fee71 = t860;
    *(uint64_t*)0x7fff001fee70 = v10033;

    // 0x140e1396d: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10125;

    // 0x140e139ce: movzx ecx, sil
    *(bytes<0>*)<sym> = t861;
    *(bytes<0>*)<sym> = t862;

    // 0x140e139e0: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t863;
    *(uint8_t*)0x7fff001fef46 = t864;
    *(uint8_t*)0x7fff001fef45 = t865;
    *(uint8_t*)0x7fff001fef44 = t866;
    *(uint8_t*)0x7fff001fef43 = t867;
    *(uint8_t*)0x7fff001fef42 = t868;
    *(uint8_t*)0x7fff001fef41 = t869;
    *(uint64_t*)0x7fff001fef40 = v10319;

    // 0x140e13a49: mov qword ptr [r12 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t870;
    *(uint8_t*)0x7fff001fef96 = t871;
    *(uint8_t*)0x7fff001fef95 = t872;
    *(uint8_t*)0x7fff001fef94 = t873;
    *(uint8_t*)0x7fff001fef93 = t874;
    *(uint8_t*)0x7fff001fef92 = t875;
    *(uint8_t*)0x7fff001fef91 = t876;
    *(uint64_t*)0x7fff001fef90 = v10452;

    // 0x140e13a54: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t877;
    *(uint8_t*)0x7fff001fef9e = t878;
    *(uint8_t*)0x7fff001fef9d = t879;
    *(uint8_t*)0x7fff001fef9c = t880;
    *(uint8_t*)0x7fff001fef9b = t881;
    *(uint8_t*)0x7fff001fef9a = t882;
    *(uint8_t*)0x7fff001fef99 = t883;
    *(uint64_t*)0x7fff001fef98 = v10471;

    // 0x140e13a6f: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t884;
    *(uint8_t*)0x7fff001fefb6 = t885;
    *(uint8_t*)0x7fff001fefb5 = t886;
    *(uint8_t*)0x7fff001fefb4 = t887;
    *(uint8_t*)0x7fff001fefb3 = t888;
    *(uint8_t*)0x7fff001fefb2 = t889;
    *(uint8_t*)0x7fff001fefb1 = t890;
    *(uint64_t*)0x7fff001fefb0 = v10508;

    // 0x140e13aa3: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t891;
    *(uint8_t*)0x7fff001fefde = t892;
    *(uint8_t*)0x7fff001fefdd = t893;
    *(uint8_t*)0x7fff001fefdc = t894;
    *(uint8_t*)0x7fff001fefdb = t895;
    *(uint8_t*)0x7fff001fefda = t896;
    *(uint8_t*)0x7fff001fefd9 = t897;
    *(uint64_t*)0x7fff001fefd8 = v10553;

    // 0x140e13ab8: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t898;
    *(uint8_t*)0x7fff001fefe6 = t899;
    *(uint8_t*)0x7fff001fefe5 = t900;
    *(uint8_t*)0x7fff001fefe4 = t901;
    *(uint8_t*)0x7fff001fefe3 = t902;
    *(uint8_t*)0x7fff001fefe2 = t903;
    *(uint8_t*)0x7fff001fefe1 = t904;
    *(uint64_t*)0x7fff001fefe0 = v10574;

    // 0x14039160b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x16;
    *(uint64_t*)0x7fff001fee38 = 0x140391610;

    // 0x140391618: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x16;
    *(uint64_t*)0x7fff001feff8 = 0x14039161c;

    // 0xe05382b7319af8f7: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t905;
    *(uint8_t*)0x502f5d5772a6abb8 = t905;

    // 0xe05382b7319af8f9: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t906;
    *(uint8_t*)0x502f5d5772a6abb8 = t906;

    // 0xe05382b7319af8fb: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t907;
    *(uint8_t*)0x502f5d5772a6abb8 = t907;

    // 0xe05382b7319af8fd: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t908;
    *(uint8_t*)0x502f5d5772a6abb8 = t908;

    // 0xe05382b7319af8ff: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t909;
    *(uint8_t*)0x502f5d5772a6abb8 = t909;

    // 0xe05382b7319af901: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t910;
    *(uint8_t*)0x502f5d5772a6abb8 = t910;

    // 0xe05382b7319af903: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t911;
    *(uint8_t*)0x502f5d5772a6abb8 = t911;

    // 0xe05382b7319af905: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t912;
    *(uint8_t*)0x502f5d5772a6abb8 = t912;

    // 0xe05382b7319af907: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t913;
    *(uint8_t*)0x502f5d5772a6abb8 = t913;

    // 0xe05382b7319af909: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t914;
    *(uint8_t*)0x502f5d5772a6abb8 = t914;

    // 0xe05382b7319af90b: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t915;
    *(uint8_t*)0x502f5d5772a6abb8 = t915;

    // 0xe05382b7319af90d: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t916;
    *(uint8_t*)0x502f5d5772a6abb8 = t916;

    // 0xe05382b7319af90f: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t917;
    *(uint8_t*)0x502f5d5772a6abb8 = t917;

    // 0xe05382b7319af911: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t918;
    *(uint8_t*)0x502f5d5772a6abb8 = t918;

    // 0xe05382b7319af913: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t919;
    *(uint8_t*)0x502f5d5772a6abb8 = t919;

    // 0xe05382b7319af915: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t920;
    *(uint8_t*)0x502f5d5772a6abb8 = t920;

    // 0xe05382b7319af917: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t921;
    *(uint8_t*)0x502f5d5772a6abb8 = t921;

    // 0xe05382b7319af919: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t922;
    *(uint8_t*)0x502f5d5772a6abb8 = t922;

    // 0xe05382b7319af91b: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t923;
    *(uint8_t*)0x502f5d5772a6abb8 = t923;

    // 0xe05382b7319af91d: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t924;
    *(uint8_t*)0x502f5d5772a6abb8 = t924;

    // 0xe05382b7319af91f: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t925;
    *(uint8_t*)0x502f5d5772a6abb8 = t925;

    // 0xe05382b7319af921: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t926;
    *(uint8_t*)0x502f5d5772a6abb8 = t926;

    // 0xe05382b7319af923: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t927;
    *(uint8_t*)0x502f5d5772a6abb8 = t927;

    // 0xe05382b7319af925: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t928;
    *(uint8_t*)0x502f5d5772a6abb8 = t928;

    // 0xe05382b7319af927: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t929;
    *(uint8_t*)0x502f5d5772a6abb8 = t929;

    // 0xe05382b7319af929: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t930;
    *(uint8_t*)0x502f5d5772a6abb8 = t930;

    // 0xe05382b7319af92b: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t931;
    *(uint8_t*)0x502f5d5772a6abb8 = t931;

    // 0xe05382b7319af92d: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t932;
    *(uint8_t*)0x502f5d5772a6abb8 = t932;

    // 0xe05382b7319af92f: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t933;
    *(uint8_t*)0x502f5d5772a6abb8 = t933;

    // 0xe05382b7319af931: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t934;
    *(uint8_t*)0x502f5d5772a6abb8 = t934;

    // 0xe05382b7319af933: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t935;
    *(uint8_t*)0x502f5d5772a6abb8 = t935;

    // 0xe05382b7319af935: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t936;
    *(uint8_t*)0x502f5d5772a6abb8 = t936;

    // 0xe05382b7319af937: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t937;
    *(uint8_t*)0x502f5d5772a6abb8 = t937;

    // 0xe05382b7319af939: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t938;
    *(uint8_t*)0x502f5d5772a6abb8 = t938;

    // 0xe05382b7319af93b: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t939;
    *(uint8_t*)0x502f5d5772a6abb8 = t939;

    // 0xe05382b7319af93d: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t940;
    *(uint8_t*)0x502f5d5772a6abb8 = t940;

    // 0xe05382b7319af93f: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t941;
    *(uint8_t*)0x502f5d5772a6abb8 = t941;

    // 0xe05382b7319af941: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t942;
    *(uint8_t*)0x502f5d5772a6abb8 = t942;

    // 0xe05382b7319af943: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t943;
    *(uint8_t*)0x502f5d5772a6abb8 = t943;

    // 0xe05382b7319af945: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t944;
    *(uint8_t*)0x502f5d5772a6abb8 = t944;

    // 0xe05382b7319af947: add byte ptr [rax], al
    *(uint8_t*)0x502f5d5772a6abb8 = t945;
    *(uint8_t*)0x502f5d5772a6abb8 = t945;
```
